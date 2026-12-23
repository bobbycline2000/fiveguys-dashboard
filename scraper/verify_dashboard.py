"""
Backup safety-net for the dashboard pipeline.

Runs AFTER wire_dashboard.py. Cross-checks that dashboard.html actually contains
the fresh values from data/latest.json. If the dashboard is stale (e.g., wire
silently failed, or a class name changed, or the scrape landed data but the HTML
didn't update), this script:

  1. Writes a human-readable diagnosis to data/debug-log.txt
     (Bobby's SESSION START PROTOCOL reads this and auto-fixes at next session).
  2. Creates a GitHub issue if `gh` is available (for CI visibility).
  3. Exits with non-zero status so the GitHub Action step fails loudly.

Usage:
    python scraper/verify_dashboard.py
Exit codes:
    0 — dashboard reflects latest.json
    1 — dashboard is stale / checks failed
"""
import json
import os
import subprocess
import sys
from datetime import datetime, date
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')

ROOT = Path(__file__).resolve().parents[1]
DASH = ROOT / "dashboard.html"
LATEST = ROOT / "data" / "latest.json"
DEBUG_LOG = ROOT / "data" / "debug-log.txt"

def write_debug(messages):
    DEBUG_LOG.parent.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with DEBUG_LOG.open("a", encoding="utf-8") as f:
        f.write(f"\n[{stamp}] Dashboard freshness check FAILED\n")
        for m in messages:
            f.write(f"  - {m}\n")
        f.write("  Fix: run `python scraper/wire_dashboard.py` locally and inspect MISS list.\n")
        f.write("  If fields are missing, a class name or label may have changed in dashboard.html.\n")

def try_open_github_issue(title, body):
    """Create a GH issue via gh CLI if available. No-op if gh isn't installed."""
    if not os.environ.get("GITHUB_ACTIONS"):
        return
    try:
        subprocess.run(
            ["gh", "issue", "create", "--title", title, "--body", body, "--label", "dashboard-stale"],
            check=False, capture_output=True, text=True, timeout=20,
        )
    except (FileNotFoundError, subprocess.TimeoutExpired):
        pass

def _load_latest_parbrink(report: str):
    """Return the most-recent Par Brink JSON for store 2065, or None."""
    base = ROOT / "data" / "raw" / "parbrink" / "2065"
    if not base.exists():
        return None
    for d in sorted([x for x in base.iterdir() if x.is_dir()], reverse=True):
        cand = d / report
        if cand.exists():
            try:
                return json.loads(cand.read_text(encoding="utf-8"))
            except Exception:
                continue
    return None


def _pb_is_current(pb_data, ct_report_date: str) -> bool:
    """True if Par Brink report_date is newer than, or within 1 day of, CrunchTime's."""
    if not pb_data or not ct_report_date:
        return False
    try:
        pb_d = date.fromisoformat(pb_data.get("meta", {}).get("report_date", ""))
        ct_d = date.fromisoformat(ct_report_date)
        return (pb_d - ct_d).days >= -1
    except (ValueError, TypeError):
        return False


def main():
    if not DASH.exists():
        print("FAIL: dashboard.html missing")
        return 1
    if not LATEST.exists():
        print("FAIL: data/latest.json missing — scrape never ran")
        return 1

    data = json.loads(LATEST.read_text(encoding="utf-8"))
    html = DASH.read_text(encoding="utf-8")

    ct_report_date = data.get("meta", {}).get("report_date")
    pb_sales = _load_latest_parbrink("sales_summary.json")
    use_pb = _pb_is_current(pb_sales, ct_report_date)

    failures = []

    # Check 1: the expected sales.net value appears in the dashboard.
    # wire_dashboard.py prefers Par Brink net_sales when current; falls back to CrunchTime.
    if use_pb and pb_sales.get("net_sales") is not None:
        sales_net = pb_sales["net_sales"]
        needle = f"${sales_net:,.0f}"
        source = "parbrink/sales_summary"
    else:
        sales_net = data.get("sales", {}).get("net")
        needle = f"${sales_net:,.0f}" if sales_net is not None else None
        source = "latest.json (CrunchTime)"
    if needle and needle not in html:
        failures.append(
            f"sales.net={needle} from {source} NOT found in dashboard.html — "
            f"the Daily Sales KPI is stale or wire_dashboard.py failed to update it."
        )

    # Check 2: the scraped sales.per_guest appears (CrunchTime is always the source).
    # Mirror wire_dashboard.py's staleness rule: when CrunchTime's report_date is
    # more than 1 day behind today, wire deliberately renders per_guest as "—"
    # (Par Brink is authoritative for sales; CT LY/Forecast/WTD fields go blank).
    # Without this guard the check fails every morning during normal CT posting
    # lag and writes a false "DASHBOARD STALE" entry into debug-log.txt.
    _ct_stale = False
    if ct_report_date:
        try:
            _ct_stale = (date.today() - date.fromisoformat(ct_report_date)).days > 1
        except (ValueError, TypeError):
            pass

    per_guest = data.get("sales", {}).get("per_guest")
    if per_guest is not None and not _ct_stale:
        needle = f"${per_guest:.2f}"
        if needle not in html:
            failures.append(
                f"sales.per_guest={needle} from latest.json NOT found in dashboard.html."
            )

    # Check 3: the report_date's day name is in the date-chip
    report_date = data.get("meta", {}).get("report_date")
    # Mirror wire_dashboard.py: the chip follows Par Brink when it is newer.
    pb_date = str((pb_sales or {}).get("meta", {}).get("report_date") or "")
    if report_date and (pb_sales or {}).get("net_sales") and pb_date > report_date:
        report_date = pb_date
    if report_date:
        try:
            rpt_dt = datetime.strptime(report_date, "%Y-%m-%d")
            day_name = rpt_dt.strftime("%A")
            month_day = rpt_dt.strftime("%B %d").replace(" 0", " ")
            chip_start = html.find('class="date-chip"')
            if chip_start >= 0:
                chip_end = html.find('</div>', chip_start)
                chip_html = html[chip_start:chip_end]
                if day_name not in chip_html or month_day.split()[-1] not in chip_html:
                    failures.append(
                        f"date-chip header does not match report_date={report_date} "
                        f"(expected '{day_name}, {month_day}'). chip snippet: {chip_html!r}"
                    )
            else:
                failures.append("date-chip element not found in dashboard.html")
        except ValueError:
            failures.append(f"meta.report_date malformed: {report_date!r}")

    # Check 4: dashboard.html was modified today (local timezone)
    mtime = datetime.fromtimestamp(DASH.stat().st_mtime)
    now = datetime.now()
    _dash_updated_today = (mtime.date() == now.date())
    if not _dash_updated_today:
        # Dashboard HTML is from a prior run — wire_dashboard.py hasn't fired yet
        # on this CI run (or ran but didn't change anything). Don't also flag
        # per_guest / schedule as missing — those would be false positives against
        # yesterday's committed HTML. Log just the mtime failure and stop.
        failures.append(
            f"dashboard.html mtime is {mtime.isoformat()} — not today. "
            f"The HTML was not regenerated on this run. "
            f"(Checks 1/2/6 skipped — HTML is from a prior run, value mismatches are expected.)"
        )
        write_debug(failures)
        print("DASHBOARD STALE — 1 check(s) failed (mtime only):\n")
        for f in failures:
            print("  ✗ " + f)
        title = f"Dashboard stale — {now.strftime('%Y-%m-%d')}"
        body = (
            "Automated freshness check failed (mtime only — HTML not updated today).\n\n"
            + "\n".join(f"- {f}" for f in failures)
            + "\n\nDiagnosis written to `data/debug-log.txt`."
        )
        try_open_github_issue(title, body)
        return 1

    # Check 5: <div> open/close balance.
    # Catches structural breaks like the 2026-05-02 missing-</div> bug
    # that hid the entire Today's Schedule card.
    import re as _re
    open_divs = len(_re.findall(r'<div\b', html))
    close_divs = len(_re.findall(r'</div>', html))
    if open_divs != close_divs:
        failures.append(
            f"<div> tags unbalanced: {open_divs} open vs {close_divs} close "
            f"(diff {open_divs - close_divs}). Layout is broken — a section "
            f"is likely missing or visually swallowing the next one."
        )

    # Check 6: Today's Schedule card is present AND populated.
    # The schedule section can silently disappear if the card div breaks
    # or the wire fails to inject employee rows. Assert both.
    sched_card_idx = html.find("Today's Schedule")
    if sched_card_idx < 0:
        failures.append("Today's Schedule card not found in dashboard.html.")
    else:
        # Look for at least one employee row in the schedule region
        # (next ~6000 chars after the card title, where AM+PM tables live).
        sched_region = html[sched_card_idx:sched_card_idx + 8000]
        emp_rows = _re.findall(r'<div class="emp-name">[^<]+</div>', sched_region)
        if len(emp_rows) < 1:
            failures.append(
                "Today's Schedule card has no employee rows — "
                "shift tables are empty, wire_dashboard.py likely missed them."
            )

    if failures:
        print("DASHBOARD STALE — " + str(len(failures)) + " check(s) failed:\n")
        for f in failures:
            print("  ✗ " + f)

        write_debug(failures)

        title = f"Dashboard stale — {now.strftime('%Y-%m-%d')}"
        body = (
            "Automated freshness check failed. Detail:\n\n"
            + "\n".join(f"- {f}" for f in failures)
            + "\n\nDiagnosis written to `data/debug-log.txt`. "
            + "Next Claude Code session will auto-pick-up via SESSION START PROTOCOL."
        )
        try_open_github_issue(title, body)

        return 1

    print(f"OK — dashboard reflects latest.json (sales.net=${sales_net:,.0f}, report_date={report_date})")
    return 0

if __name__ == "__main__":
    sys.exit(main())
