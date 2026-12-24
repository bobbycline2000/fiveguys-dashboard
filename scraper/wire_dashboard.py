"""
Wire live data into dashboard.html.

Idempotent: uses regex with structural anchors (class + adjacent label) rather
than exact old values, so it works correctly on any run — even after the
dashboard has already been wired once. This fixes the class of bug where the
dashboard silently stopped updating after the first successful run.
"""
import json
import re
import sys
from datetime import datetime, date
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')

ROOT = Path(__file__).resolve().parents[1]
DASH = ROOT / "dashboard.html"
STORE_ID = "2065"
RAW = ROOT / "data" / "raw"

# ── critical fields — failures here flag the dashboard as stale ─────────
CRITICAL_LABELS = {
    "date-chip",
    "last-updated time",
    "Daily Sales value",
    "Daily Sales sub",
    "Sales / Guest value",
    "Compliance value",
    "footer timestamp",
}

def load(rel):
    return json.loads((ROOT / rel).read_text(encoding="utf-8"))

def _folder_effective_date(p):
    # YYYY-MM-DD/ → that date; week-ending-YYYY-MM-DD/ → that date.
    # Anything else sorts last (epoch).
    import re as _re
    m = _re.match(r'^(?:week-ending-)?(\d{4}-\d{2}-\d{2})$', p.name)
    return m.group(1) if m else "0000-00-00"

def _closed_day(d):
    # Closed day (e.g. Thanksgiving): Par Brink sales_summary shows $0 net.
    try:
        ss_ = json.loads((d / "sales_summary.json").read_text(encoding="utf-8"))
        return float(ss_.get("net_sales") or 0) == 0.0
    except Exception:
        return False

def load_latest(source, report, skip_closed=False):
    base = RAW / source / STORE_ID
    if base.exists():
        dirs = [x for x in base.iterdir() if x.is_dir()]
        for d in sorted(dirs, key=_folder_effective_date, reverse=True):
            if skip_closed and _closed_day(d):
                continue
            cand = d / report
            if cand.exists():
                return json.loads(cand.read_text(encoding="utf-8")), cand
    return None, None

# ── data ────────────────────────────────────────────────────────────────
latest, _ = load_latest("crunchtime", "perf_metrics.json")
# A raw crunchtime pull can be a same-day "(cached)" fallback the scraper wrote
# when CT had no real data yet for that dated folder — its report_date can be
# DAYS behind the folder name itself (confirmed 2026-08-03: folder 2026-08-02
# contained report_date 2026-07-31 "(cached)"). Trusting the folder name over
# the content silently regressed the date-chip/labor card past data/latest.json,
# which already held a genuinely fresher (non-cached) pull. Skip cached content
# and fall back to data/latest.json instead of wiring in stale numbers.
if latest is not None and str(latest.get("meta", {}).get("generated", "")).strip().endswith("(cached)"):
    print(f"  [CT-CACHED-SKIP] crunchtime perf_metrics.json report_date="
          f"{latest.get('meta', {}).get('report_date')} is a stale (cached) fallback "
          f"— using data/latest.json instead")
    latest = None
# Closed-day / wrong-week guard (2026-11-27, Thanksgiving): CT's grid showed the
# period-to-date total ($13,572) as the daily value for a day Par Brink reports at
# $0 (store closed). If the CT daily net disagrees wildly with Par Brink's net for
# the same report_date, the CT number is a period total - discard it and fall back
# to data/latest.json (last real operating day).
if latest is not None:
    try:
        _rd = latest.get("meta", {}).get("report_date")
        _ctn = (latest.get("sales") or {}).get("net")
        _bp = ROOT / "data" / "raw" / "parbrink" / "2065" / str(_rd) / "sales_summary.json"
        if _rd and _ctn is not None and _bp.exists():
            _bn = json.loads(_bp.read_text(encoding="utf-8")).get("net_sales")
            if _bn is not None and abs(float(_ctn) - float(_bn)) > max(500.0, 0.5 * float(_bn)):
                print(f"  [CT-MISMATCH-SKIP] CT net ${_ctn} vs Par Brink ${_bn} for {_rd} "
                      f"- CT value is a period total; using data/latest.json")
                latest = None
    except Exception as _e:
        print(f"  [CT-MISMATCH-WARN] {_e}")
if latest is None:
    latest = load("data/latest.json")

cm, _ = load_latest("compliancemate", "compliance.json")
if cm is None:
    cm, _ = load_latest("compliancemate", "lists.json")  # legacy filename
if cm is None:
    cm = load("data/compliancemate.json")

ss, _ = load_latest("marketforce", "shops.json")
if ss is None:
    try:
        ss = load("data/secret_shops.json")
    except FileNotFoundError:
        ss = None

cogs, _ = load_latest("crunchtime", "cogs_variance.json")
if cogs is None:
    try:
        cogs = load("data/cogs_variance.json")
    except FileNotFoundError:
        cogs = None

# ── Food cost plan fallback (when cogs_pct_week is unavailable from cogs scraper) ──
# data/food_cost_plan.json is generated daily by build_food_cost_plan.py and is
# committed to git (not gitignored). It preserves the most recent valid cogs_pct_week
# even when read_cogs_email.py (Graph API) or scrape_cogs.py (Playwright) fail to
# retrieve a fresh value. Used as a fallback for the ctrl-card big % only.
_fcp_path = ROOT / "data" / "food_cost_plan.json"
_food_cost_plan = None
if _fcp_path.exists():
    try:
        _food_cost_plan = json.loads(_fcp_path.read_text(encoding="utf-8"))
    except Exception:
        pass

discounts, _ = load_latest("parbrink", "discount_summary.json", skip_closed=True)
sales_summary, _ = load_latest("parbrink", "sales_summary.json", skip_closed=True)
# Par Brink hourly PDF — kept as fallback only; CT API is now the primary labor source
hourly_labor, _ = load_latest("parbrink", "hourly_sales_labor.json", skip_closed=True)

# ── CrunchTime Labor API (primary labor source, replaces Par Brink hourly PDF) ──
# scrape_labor_ct.py writes data/labor_today.json with the same day's business data
# from /resource/dashboard/performance/metrics + /resource/labor/todays/operatingMetrics.
# Falls back to hourly_labor (Par Brink) if absent.
_ct_labor_path = ROOT / "data" / "labor_today.json"
ct_labor = None
if _ct_labor_path.exists():
    try:
        ct_labor = json.loads(_ct_labor_path.read_text(encoding="utf-8"))
        # Staleness guard: if labor_today.json is from > 1 day ago, treat as absent
        _clt_date_str = ct_labor.get("date")
        if _clt_date_str:
            _clt_date = date.fromisoformat(_clt_date_str)
            if (date.today() - _clt_date).days > 1:
                print(f"  [CT-LABOR-STALE] labor_today.json dated {_clt_date} — falling back to Par Brink")
                ct_labor = None
    except Exception as _e:
        print(f"  [CT-LABOR-WARN] could not load labor_today.json: {_e}")
        ct_labor = None

# CrunchTime staleness check — Par Brink is the authoritative source.
# If CrunchTime report_date is more than 1 day behind today, treat its
# LY/Forecast/WTD fields as unavailable (show "—"). Never discard Par Brink.
_ct_report_date = latest.get("meta", {}).get("report_date")
_ct_stale = False
if _ct_report_date:
    try:
        _ct_date = date.fromisoformat(_ct_report_date)
        if (date.today() - _ct_date).days > 1:
            _ct_stale = True
            print(f"  [CT-STALE] CrunchTime data is from {_ct_date} — LY/Forecast/WTD will show '—'")
    except (ValueError, TypeError):
        pass

# ── period rollups (Week / Month / Quarter aggregates) ─────────────────
try:
    rollups = json.loads((ROOT / "data" / "period_rollups.json").read_text(encoding="utf-8"))
except FileNotFoundError:
    rollups = None

try:
    cm_rollups = json.loads((ROOT / "data" / "compliance_rollups.json").read_text(encoding="utf-8"))
except FileNotFoundError:
    cm_rollups = None

# ── Food Cost % period aggregation (Week / Month / Quarter) ────────────
# Aggregates cogs_variance.json snapshots from data/raw/crunchtime/2065/<date>/
# Each snapshot has cogs_pct_week (FP% for that week's date range) and
# meta.week_end (YYYY-MM-DD). We weight-average by net_sales from period_rollups
# for a rough M/Q estimate. Falls back to "—" gracefully if data is absent.
# Food Cost % readings older than this are never used to populate the
# dashboard as if current — they're stale, not a live reading, regardless of
# which aggregation window (week/month/quarter) would otherwise include them.
# Added 2026-07-15: the only cogs_pct_week ever successfully extracted by
# scrape_cogs.py's P&L scrape (week_end 2026-05-03) was being carried forward
# into the "Quarter" box and the top Food Cost % value every day since, with
# no staleness indicator — see handoff 2026-07-13-0801-dashboard-blocked-foodcost.md.
COGS_STALE_CUTOFF_DAYS = 21

def _load_cogs_snapshots() -> list[dict]:
    """Load all weekly cogs_variance snapshots that have a valid cogs_pct_week
    AND are recent enough (within COGS_STALE_CUTOFF_DAYS of today) to treat as
    a real signal rather than ancient carry-forward data."""
    base = RAW / "crunchtime" / STORE_ID
    snaps = []
    if not base.exists():
        return snaps
    _today = date.today()
    for d in sorted(base.iterdir()):
        if not d.is_dir():
            continue
        cv = d / "cogs_variance.json"
        if not cv.exists():
            continue
        try:
            snap = json.loads(cv.read_text(encoding="utf-8"))
            pct = snap.get("cogs_pct_week")
            week_end_str = snap.get("meta", {}).get("week_end")
            if pct is not None and week_end_str:
                week_end = date.fromisoformat(week_end_str)
                if (_today - week_end).days > COGS_STALE_CUTOFF_DAYS:
                    continue
                snaps.append({"week_end": week_end, "pct": float(pct)})
        except Exception:
            continue
    return snaps

def _weighted_avg_cogs(snaps: list[dict], anchor: date, window_days: int) -> float | None:
    """Simple average (equal-weight per week) of cogs_pct_week for weeks within window."""
    cutoff = anchor - timedelta(days=window_days)
    in_window = [s for s in snaps if cutoff <= s["week_end"] <= anchor]
    if not in_window:
        return None
    return round(sum(s["pct"] for s in in_window) / len(in_window), 1)

from datetime import timedelta
_cogs_snaps = _load_cogs_snapshots()
_anchor_date = date.today()
if rollups:
    try:
        _anchor_date = date.fromisoformat(rollups["meta"]["anchor_date"])
    except Exception:
        pass

# Food cost % for each period
fc_pct_week    = None
fc_pct_month   = None
fc_pct_quarter = None

# Week: prefer the most recent snapshot's cogs_pct_week directly
if _cogs_snaps:
    # Most recent snapshot within 10 days = this week's reading
    recent = [s for s in _cogs_snaps if (_anchor_date - s["week_end"]).days <= 10]
    if recent:
        fc_pct_week = recent[-1]["pct"]

# Month: average of all snapshots within last 30 days
fc_pct_month   = _weighted_avg_cogs(_cogs_snaps, _anchor_date, 30)
# Quarter: average of all snapshots within last 90 days
fc_pct_quarter = _weighted_avg_cogs(_cogs_snaps, _anchor_date, 90)

# If cogs_variance.json (most recent) already has cogs_pct_month, prefer it
if cogs:
    if cogs.get("cogs_pct_week") is not None:
        fc_pct_week = float(cogs["cogs_pct_week"])
    if cogs.get("cogs_pct_month") is not None:
        fc_pct_month = float(cogs["cogs_pct_month"])

print(f"  [wire] food cost %: week={fc_pct_week} month={fc_pct_month} quarter={fc_pct_quarter}")

# ── Labor % period rollups (Week / Month / Quarter) ────────────────────
# Source: data/period_rollups.json — already computed by aggregate_periods.py
# from raw daily snapshots in data/raw/crunchtime/2065/<date>/.
def _fmt_pct(v):
    return f"{v:.1f}%" if isinstance(v, (int, float)) else "—"

labor_pct_week    = None
labor_pct_month   = None
labor_pct_quarter = None
if rollups:
    labor_pct_week    = rollups.get("week",    {}).get("labor_percent")
    labor_pct_month   = rollups.get("month",   {}).get("labor_percent")
    labor_pct_quarter = rollups.get("quarter", {}).get("labor_percent")

labor_wmq_week    = _fmt_pct(labor_pct_week)
labor_wmq_month   = _fmt_pct(labor_pct_month)
labor_wmq_quarter = _fmt_pct(labor_pct_quarter)

fc_wmq_week    = _fmt_pct(fc_pct_week)
fc_wmq_month   = _fmt_pct(fc_pct_month)
fc_wmq_quarter = _fmt_pct(fc_pct_quarter)

print(f"  [wire] labor %: week={labor_wmq_week} month={labor_wmq_month} quarter={labor_wmq_quarter}")

sched, sched_path = load_latest("parbrink", "weekly_schedule.json")
if sched is None:
    legacy = sorted((ROOT / "data" / "parbrink").glob("*/weekly_schedule_2065.json"))
    if legacy:
        sched_path = legacy[-1]
        sched = json.loads(sched_path.read_text(encoding="utf-8"))

# ── derived values ──────────────────────────────────────────────────────
now = datetime.now()

# Resolve today's schedule entry — prefer the actual current date over the PDF's report_date.
# The full `schedule` dict (keyed by ISO date) covers all 7 days; fall back to `today` key.
if sched:
    _today_iso = now.strftime("%Y-%m-%d")
    _full_schedule = sched.get("schedule", {})
    if _today_iso in _full_schedule:
        sched = {**sched, "today": _full_schedule[_today_iso]}
    elif _full_schedule:
        # No data for today — treat as missing so we don't show yesterday's wrong crew.
        sched = None
    elif sched.get("shifts") and sched.get("labor_date") == _today_iso:
        # Newer 'shifts'-only Par Brink format: a top-level `shifts` list for a single
        # `labor_date`, with each shift carrying in_text/out_text. Normalize it into the
        # `today` entry the wire code expects (start/end keys + scheduled_hours).
        _norm = []
        for _s in sched["shifts"]:
            _start = _s.get("start") or _s.get("in_text")
            _end   = _s.get("end")   or _s.get("out_text")
            if not (_start and _end):
                continue
            _norm.append({**_s, "start": _start, "end": _end})
        sched = {**sched, "today": {
            "scheduled_hours": sched.get("total_hours", 0.0),
            "shifts": _norm,
        }}
    elif "today" not in sched:
        # Schedule file has neither a date-keyed map nor a 'today' entry — unusable here.
        sched = None
time_str = now.strftime("%#I:%M %p") if sys.platform == "win32" else now.strftime("%-I:%M %p")
date_display = now.strftime("%B %d %Y").replace(" 0", " ")
card_pill = now.strftime("%B %d").replace(" 0", " ")

# Header date-chip uses the REPORT date (yesterday's business day), not today
report_date_str = latest.get("meta", {}).get("report_date")
if report_date_str:
    rpt_dt = datetime.strptime(report_date_str, "%Y-%m-%d")
    header_date_chip = rpt_dt.strftime("%A, %B %d &nbsp;%Y").replace(" 0", " ")
else:
    header_date_chip = now.strftime("%A, %B %d &nbsp;%Y").replace(" 0", " ")

# Labor card values — primary: CrunchTime API (labor_today.json)
#                     fallback: Par Brink Hourly PDF (hourly_sales_labor.json)
#                     last resort: CrunchTime DOM scrape (latest.json)
if ct_labor and ct_labor.get("labor_percent") is not None:
    labor_pct         = f"{ct_labor['labor_percent']:.1f}%"
    labor_dollars_today = f"${ct_labor['labor_dollars']:,.0f}" if ct_labor.get("labor_dollars") is not None else "—"
    actual_hrs_today  = f"{ct_labor['actual_hours']:.1f}" if ct_labor.get("actual_hours") is not None else "—"
    avg_hourly_wage   = f"${ct_labor['avg_hourly_wage']:.2f}" if ct_labor.get("avg_hourly_wage") is not None else "—"
    print("  [wire] labor source: ct_labor (CrunchTime API)")
elif hourly_labor and hourly_labor.get("totals"):
    _hl_totals = hourly_labor["totals"]
    labor_pct = f"{_hl_totals['labor_percent']:.1f}%"
    labor_dollars_today = f"${_hl_totals['labor_dollars']:,.0f}"
    actual_hrs_today = f"{_hl_totals['labor_hours']:.1f}"
    avg_hourly_wage = f"${_hl_totals['avg_hourly_wage']:.2f}"
    print("  [wire] labor source: hourly_labor (Par Brink PDF fallback)")
else:
    labor_pct = f"{latest['labor']['pct']:.1f}%" if latest['labor'].get('pct') is not None else "—"
    _lc = latest['labor'].get('cost')
    _ah = latest['labor'].get('actual_hours')
    labor_dollars_today = f"${_lc:,.0f}" if _lc is not None else "—"
    actual_hrs_today = f"{_ah:.1f}" if _ah is not None else "—"
    avg_hourly_wage = f"${_lc/_ah:.2f}" if (_lc is not None and _ah) else "—"
    print("  [wire] labor source: latest.json (CT DOM scrape last resort)")
sched_hrs_today = f"{sched['today']['scheduled_hours']:.1f}" if (sched and sched.get("today")) else "—"
# Prefer Par Brink Sales Summary for net sales (more reliable than CrunchTime text scrape)
if sales_summary and sales_summary.get("net_sales"):
    _pb_net = sales_summary["net_sales"]
    sales_net = f"${_pb_net:,.0f}"
    # The date-chip must match the day the sales card shows. When CrunchTime is
    # behind (login/posting failure) Par Brink is newer, so use its date.
    _pb_date = str(sales_summary.get("meta", {}).get("report_date") or "")
    if _pb_date > str(report_date_str or ""):
        header_date_chip = datetime.strptime(_pb_date, "%Y-%m-%d").strftime("%A, %B %d &nbsp;%Y").replace(" 0", " ")
else:
    _pb_net = latest["sales"]["net"] or 0
    sales_net = f"${_pb_net:,.0f}"
sales_ly       = "—" if _ct_stale else (f"${latest['sales']['ly']:,.0f}" if latest['sales'].get('ly') else "—")
sales_forecast = "—" if _ct_stale else (f"${latest['sales']['forecast']:,.0f}" if latest['sales'].get('forecast') else "—")
per_guest      = "—" if _ct_stale else (f"${latest['sales']['per_guest']:.2f}" if latest['sales'].get('per_guest') is not None else "—")
# Compliance KPI is computed from Bobby's REQUIRED list only, not all 20 lists.
# Required source names — keep in sync with CM_REQUIRED below.
_REQUIRED_SRC = {"AM Pre-Shift Check", "11AM: Time and Temp", "Shift Change",
                 "3PM: Time and Temp", "5PM: Time and Temp", "PM Pre-Shift Check",
                 "7PM: Time and Temp", "9PM: Time and Temp", "Closing Checklist"}
_req_lists = [l for l in cm["lists"] if l["name"] in _REQUIRED_SRC]
if _req_lists:
    _overall = round(sum(l["pct"] for l in _req_lists) / len(_req_lists))
    compliance_pct = f"{_overall}%"
    compliance_sub = f"{sum(1 for l in _req_lists if l['pct']==100)}/{len(_req_lists)} required lists"
else:
    compliance_pct = f"{cm['overall_pct']}%"
    compliance_sub = f"{len([l for l in cm['lists'] if l['pct']==100])}/{len(cm['lists'])} lists at 100%"

# ── Compliance rollups (Week/Month/Quarter averages of required-only %) ───
def _cm_period(bucket):
    """Return (val, sub) strings for a compliance rollup bucket. Falls back to today."""
    if not bucket or bucket.get("required_pct_avg") is None or bucket.get("days", 0) == 0:
        return compliance_pct, compliance_sub
    val = f"{round(bucket['required_pct_avg'])}%"
    sub = f"{bucket['days']}d avg"
    return val, sub

if cm_rollups:
    compliance_pct_week, compliance_sub_week = _cm_period(cm_rollups.get("week"))
    compliance_pct_month, compliance_sub_month = _cm_period(cm_rollups.get("month"))
    compliance_pct_quarter, compliance_sub_quarter = _cm_period(cm_rollups.get("quarter"))
else:
    compliance_pct_week = compliance_pct_month = compliance_pct_quarter = compliance_pct
    compliance_sub_week = compliance_sub_month = compliance_sub_quarter = compliance_sub

if ss:
    ss_quarter = f"{ss['averages']['quarter']['score']:.0f}%"
    ss_latest = f"{ss['latest']['score']:.0f}%"
    ss_date = datetime.strptime(ss['latest']['date'], "%Y-%m-%d").strftime("%b %d").replace(" 0", " ")
    # SQC fields may be None when the API path skipped per-shop detail pages;
    # fall back to the score itself for the latest shop, or "—" if unavailable.
    def _sqc_pct(val, fallback=None):
        if val is not None:
            return f"{val}%"
        if fallback is not None:
            return f"{fallback}%"
        return "—%"
    _ls = ss['latest']
    ss_service     = _sqc_pct(_ls.get('service'))
    ss_quality     = _sqc_pct(_ls.get('quality'))
    ss_cleanliness = _sqc_pct(_ls.get('cleanliness'))
    ss_csat        = _sqc_pct(_ls.get('customer_satisfaction'))

# ── schedule classification ─────────────────────────────────────────────
def end_hour(t):
    dt = datetime.strptime(t, "%I:%M %p")
    return dt.hour + dt.minute / 60.0

def sched_hrs_of(shift):
    s = datetime.strptime(shift['start'], "%I:%M %p")
    e = datetime.strptime(shift['end'], "%I:%M %p")
    hrs = (e - s).total_seconds() / 3600.0
    return round(hrs * 2) / 2.0

def role_short(role):
    if "General Manager" in role: return "GM"
    if "Shift Lead" in role:      return "Shift Lead"
    return "Crew"

def build_shift_rows(shifts):
    rows = []
    total = 0.0
    for sh in shifts:
        hrs = sched_hrs_of(sh)
        total += hrs
        rows.append(
            f'              <tr>\n'
            f'                <td><div class="emp-name">{sh["name"]}</div><div class="emp-role">{role_short(sh["role"])}</div></td>\n'
            f'                <td>{hrs:.1f}</td><td class="pending">In progress</td><td class="pending">—</td>\n'
            f'              </tr>'
        )
    return "\n".join(rows), total

am_shifts, pm_shifts = [], []
if sched:
    for sh in sched['today']['shifts']:
        (am_shifts if end_hour(sh['end']) <= 17.0 else pm_shifts).append(sh)
am_body, am_total = build_shift_rows(am_shifts)
pm_body, pm_total = build_shift_rows(pm_shifts)

# ── load dashboard and wire ─────────────────────────────────────────────
html = DASH.read_text(encoding="utf-8")
applied = []
missed = []

def rep(pattern, replacement, label, count=1, flags=0):
    """Regex-based idempotent replacement. Counts matches, fails loudly on zero."""
    global html
    new_html, n = re.subn(pattern, replacement, html, count=count, flags=flags)
    if n == 0:
        missed.append(label)
        print(f"  [MISS] {label}")
        return False
    html = new_html
    applied.append(label)
    return True

DOTALL = re.DOTALL

# ── Header (date-chip, last-updated, greeting) ──────────────────────────
rep(r'(<div class="date-chip">)[^<]*(</div>)',
    rf'\g<1>{header_date_chip}\g<2>',
    "date-chip")

rep(r'(<div class="last-updated">Last updated <b>)[^<]*(</b>)',
    rf'\g<1>{time_str}\g<2>',
    "last-updated time")

hr = now.hour
greeting = "Good morning" if hr < 12 else "Good afternoon" if hr < 17 else "Good evening"
rep(r'(<div class="page-title">)[^<]*(</div>)',
    rf'\g<1>{greeting}, Bobby.\g<2>',
    "page-title greeting")

# ── Labor controllable (ctrl-card labor) ────────────────────────────────
# Labor % — first ctrl-value inside ctrl-card labor
rep(r'(<div class="ctrl-card labor">.*?<div class="ctrl-value">)[^<]*(</div>)',
    rf'\g<1>{labor_pct}\g<2>',
    "Labor %",
    flags=DOTALL)

# Sched Hrs today — the ctrl-stat-val preceding "Sched Hrs" label
rep(r'(<div class="ctrl-stat-val">)[^<]*(</div>\s*<div class="ctrl-stat-lbl">Sched Hrs</div>)',
    rf'\g<1>{sched_hrs_today}\g<2>',
    "Sched Hrs today",
    flags=DOTALL)

# Labor $ Today — preceding "Labor $ Today" label
rep(r'(<div class="ctrl-stat-val">)[^<]*(</div>\s*<div class="ctrl-stat-lbl">Labor \$ Today</div>)',
    rf'\g<1>{labor_dollars_today}\g<2>',
    "Labor $ Today",
    flags=DOTALL)

# Actual Hrs — preceding "Actual Hrs" label
rep(r'(<div class="ctrl-stat-val">)[^<]*(</div>\s*<div class="ctrl-stat-lbl">Actual Hrs</div>)',
    rf'\g<1>{actual_hrs_today}\g<2>',
    "Actual Hrs today",
    flags=DOTALL)

# Avg Hrly Wage — preceding "Avg Hrly Wage" label
rep(r'(<div class="ctrl-stat-val">)[^<]*(</div>\s*<div class="ctrl-stat-lbl">Avg Hrly Wage</div>)',
    rf'\g<1>{avg_hourly_wage}\g<2>',
    "Avg Hrly Wage",
    flags=DOTALL)

# WTD Labor stats — prefer CrunchTime API WTD from labor_today.json,
# then CT DOM scrape WTD, then Par Brink rollups.
_ct_wp = ct_labor.get("labor_percent_wtd") if ct_labor else None
_ct_wc = ct_labor.get("labor_dollars_wtd") if ct_labor else None
_ct_wh = ct_labor.get("actual_hours_wtd") if ct_labor else None
# Also pull CT DOM scrape WTD as secondary fallback (not stale-gated — only used
# if the API data is completely absent)
if _ct_wp is None and not _ct_stale:
    _ct_wp = latest['labor'].get('pct_week')
    _ct_wc = latest['labor'].get('cost_week')
    _ct_wh = latest['labor'].get('actual_hours_week')
if _ct_wp is not None and _ct_wc is not None:
    wtd_pct       = f"{_ct_wp:.1f}%"
    wtd_labor_dol = f"${_ct_wc:,.0f}"
    wtd_hours     = f"{_ct_wh:.1f}" if _ct_wh is not None else "—"
elif rollups and rollups["week"]["days"]:
    _wk = rollups["week"]
    wtd_pct       = f"{_wk['labor_percent']:.1f}%"
    wtd_labor_dol = f"${_wk['labor_cost']:,.0f}"
    wtd_hours     = f"{_wk['labor_hours']:.1f}"
else:
    wtd_pct = wtd_labor_dol = wtd_hours = "—"

rep(r'(<div class="period-val">)[^<]*(</div>\s*<div class="period-lbl">WTD %</div>)',
    rf'\g<1>{wtd_pct}\g<2>',
    "WTD % value",
    flags=DOTALL)
rep(r'(<div class="period-val">)[^<]*(</div>\s*<div class="period-lbl">WTD Labor \$</div>)',
    rf'\g<1>{wtd_labor_dol}\g<2>',
    "WTD Labor $ value",
    flags=DOTALL)
rep(r'(<div class="period-val">)[^<]*(</div>\s*<div class="period-lbl">WTD Hours</div>)',
    rf'\g<1>{wtd_hours}\g<2>',
    "WTD Hours value",
    flags=DOTALL)

# ── Labor % by Period (Week / Month / Quarter) ──────────────────────────
# New section added 2026-05-15 — sources from period_rollups.json.
rep(r'(<div class="period-val">)[^<]*(</div>\s*<div class="period-lbl">Labor % Week</div>)',
    rf'\g<1>{labor_wmq_week}\g<2>',
    "Labor % Week value",
    flags=DOTALL)
rep(r'(<div class="period-val">)[^<]*(</div>\s*<div class="period-lbl">Labor % Month</div>)',
    rf'\g<1>{labor_wmq_month}\g<2>',
    "Labor % Month value",
    flags=DOTALL)
rep(r'(<div class="period-val">)[^<]*(</div>\s*<div class="period-lbl">Labor % Quarter</div>)',
    rf'\g<1>{labor_wmq_quarter}\g<2>',
    "Labor % Quarter value",
    flags=DOTALL)

# ── Food Cost % by Period (Week / Month / Quarter) ──────────────────────
# New section added 2026-05-15 — sources from cogs_variance.json snapshots.
# Falls back to "—" cleanly when snapshots aren't yet populated.
rep(r'(<div class="period-val">)[^<]*(</div>\s*<div class="period-lbl">Food Cost % Week</div>)',
    rf'\g<1>{fc_wmq_week}\g<2>',
    "Food Cost % Week value",
    flags=DOTALL)
rep(r'(<div class="period-val">)[^<]*(</div>\s*<div class="period-lbl">Food Cost % Month</div>)',
    rf'\g<1>{fc_wmq_month}\g<2>',
    "Food Cost % Month value",
    flags=DOTALL)
rep(r'(<div class="period-val">)[^<]*(</div>\s*<div class="period-lbl">Food Cost % Quarter</div>)',
    rf'\g<1>{fc_wmq_quarter}\g<2>',
    "Food Cost % Quarter value",
    flags=DOTALL)

# Hourly labor bars — replace the hardcoded laborData JS array (11A–10P)
# Primary: CT API hourly_breakdown from labor_today.json
# Fallback: Par Brink hourly PDF hours list
_hourly_source = None
if ct_labor and ct_labor.get("hourly_breakdown"):
    _hourly_source = ct_labor["hourly_breakdown"]
elif hourly_labor and hourly_labor.get("hours"):
    _hourly_source = [h for h in hourly_labor["hours"] if 11 <= h["hour_24"] <= 22]

if _hourly_source:
    display_hours = [h for h in _hourly_source if 11 <= h["hour_24"] <= 22]
    js_rows = ",\n  ".join(
        f'{{ hr: \'{h["label"]}\', pct: {h["labor_percent"]:.1f} }}'
        for h in display_hours
    )
    new_array = f"const laborData = [\n  {js_rows}\n];"
    rep(r'const laborData = \[[^\]]*\];',
        new_array.replace('\\', '\\\\'),
        "hourly labor bars",
        flags=DOTALL)

# ── Food Cost Big % (cogs_pct_week from CrunchTime) ────────────────────
FOOD_COST_GOAL = 27.5
_fc_pct_raw = cogs.get("cogs_pct_week") if cogs else None
_fc_source  = "live"
# Fallback to food_cost_plan.json when scraper couldn't get pct
# (read_cogs_email.py Graph API or scrape_cogs.py Playwright both failed).
# Staleness-gated (2026-07-15): food_cost_plan.json's fallback loop walks
# backward through ALL history for the most recent non-null cogs_pct_week —
# with scrape_cogs.py's P&L scrape broken since ~2026-05-11, that fallback
# was silently carrying forward a week_end=2026-05-03 reading (2+ months
# old) as if it were today's number, with no staleness indicator. Reject
# anything older than COGS_STALE_CUTOFF_DAYS here too.
if _fc_pct_raw is None and _food_cost_plan and _food_cost_plan.get("cogs_pct_week") is not None:
    _label_date = _food_cost_plan.get("cogs_pct_week_label", "")
    _fallback_is_recent = False
    try:
        if _label_date:
            _fallback_is_recent = (date.today() - date.fromisoformat(_label_date[:10])).days <= COGS_STALE_CUTOFF_DAYS
    except Exception:
        _fallback_is_recent = False
    if _fallback_is_recent:
        _fc_pct_raw = _food_cost_plan["cogs_pct_week"]
        _fc_source  = f"last known ({_label_date[:10] if _label_date else 'prior'})"
        print(f"  [wire] food cost % from food_cost_plan fallback: {_fc_pct_raw}% (as of {_label_date})")
    else:
        print(f"  [wire] food cost % fallback REJECTED — stale ({_label_date}, >{COGS_STALE_CUTOFF_DAYS}d old)")

if _fc_pct_raw is not None:
    fc_pct = float(_fc_pct_raw)
    fc_val = f"{fc_pct:.1f}%"
    if fc_pct > FOOD_COST_GOAL + 0.5:
        fc_flag = "Over Goal"
    elif fc_pct < FOOD_COST_GOAL - 0.5:
        fc_flag = "Under Goal"
    else:
        fc_flag = "On Goal"
else:
    # No recent reading at all — show honestly rather than leaving whatever
    # value happened to be baked into the last committed dashboard.html.
    fc_val = "—"
    fc_flag = "No Recent Data"
rep(r'(<div class="ctrl-card food-cost">.*?<div class="ctrl-value">)[^<]*(</div>)',
    rf'\g<1>{fc_val}\g<2>',
    "Food Cost Big %",
    flags=DOTALL)
rep(r'(<div class="ctrl-card food-cost">.*?<div class="ctrl-flag"><i data-lucide="flag"></i> )[^<]*(</div>)',
    rf'\g<1>{fc_flag}\g<2>',
    "Food Cost goal flag",
    flags=DOTALL)

# NOTE (2026-08-04, dashboard-watchdog): the old "Food Cost period
# variance-to-goal boxes (Week / Month / QTD)" block that lived here was
# retired. It targeted <div class="period-lbl">Week</div> / Month / Last Mo
# — a card structure that no longer exists anywhere in dashboard.html (or
# district.html/synopsis.html). Commit 1edc6441 renamed QTD->Last Mo here
# but the card itself had already moved on to "Food Cost % Week/Month/
# Quarter" labels, wired correctly below (see fc_wmq_week/month/quarter,
# ~line 552) via a separate, working code path fed by
# _load_cogs_snapshots()/_weighted_avg_cogs(). This block never matched
# and only produced daily [MISS] noise — removed rather than re-patched.

# ── Food Cost top-3 variance items (if cogs data) ──────────────────────
if cogs and cogs.get("items"):
    def trim(n, maxlen=28):
        return n if len(n) <= maxlen else n[:maxlen-1].rstrip(",") + "…"
    top3 = sorted(cogs["items"], key=lambda x: x["over_dollars"], reverse=True)[:3]
    var_new_rows = "\n".join(
        f'          <div class="var-item">\n'
        f'            <span class="var-rank">{i+1}</span>\n'
        f'            <span class="var-name">{trim(it["name"])}</span>\n'
        f'            <span class="var-pct">+${it["over_dollars"]:.0f}</span>\n'
        f'          </div>'
        for i, it in enumerate(top3)
    )
    # Replace the whole var-list block (first one — food-cost card)
    rep(r'(<div class="var-list">)(.*?)(</div>\s*<div class="ctrl-divider">)',
        rf'\g<1>\n{var_new_rows}\n        \g<3>',
        "Food Cost top 3 variance items",
        flags=DOTALL)

    # Items can come from an earlier week than the headline % (inventory lag).
    _vs = cogs["meta"].get("variance_week_start") or cogs["meta"]["week_start"]
    _ve = cogs["meta"].get("variance_week_end") or cogs["meta"]["week_end"]
    week_lbl = f'{_vs[5:].replace("-","/")}–{_ve[5:].replace("-","/")}'
    rep(r'(<div class="ctrl-section-lbl"><span>Top 3 Variance Items</span><span class="goal-tag">)[^<]*(</span></div>)',
        rf'\g<1>{week_lbl}\g<2>',
        "variance week label")

# ── KPI row: Daily Sales / Sales per Guest / Compliance ────────────────
# Patterns allow extra classes (e.g. "data-swap") and any attributes after the class.
KPI_VAL_OPEN = r'<div class="kpi-val[^"]*"[^>]*>'
KPI_LBL_OPEN = r'<div class="kpi-lbl[^"]*"[^>]*>'
KPI_SUB_OPEN = r'<div class="kpi-sub[^"]*"[^>]*>'

# Null-safe: CT may return None for these when yesterday's data isn't posted yet.
# Prefer Par Brink rollups for net_week; "—" for LY/Forecast/per-guest when CT is stale or absent.
# Sanity-check: CT sometimes returns cumulative/garbage net_week (e.g., Sunday 06-28 returned
# $127,634 instead of ~$32K WTD). If CT net_week > 5x today's Par Brink net, treat as garbage.
_ct_net_week = latest['sales'].get('net_week')
_ct_net_week_sane = (
    not _ct_stale
    and _ct_net_week is not None
    and (_pb_net == 0 or _ct_net_week <= _pb_net * 14)  # max ~2 weeks of sales
    and _ct_net_week < 100_000  # hard cap: no single-store WTD should exceed $100K
)
if _ct_net_week_sane:
    sales_net_week = f"${_ct_net_week:,.0f}"
elif rollups and rollups.get("week", {}).get("net_sales"):
    sales_net_week = f"${rollups['week']['net_sales']:,.0f}"
else:
    sales_net_week = "—"
_ct_ly_week = latest['sales'].get('ly_week')
sales_ly_week = "—" if (_ct_stale or _ct_ly_week is None) else f"${_ct_ly_week:,.0f}"
_ct_fc_week = latest['sales'].get('forecast_week')
sales_forecast_week = "—" if (_ct_stale or _ct_fc_week is None) else f"${_ct_fc_week:,.0f}"
_pg_week = None if _ct_stale else latest['sales'].get('per_guest_week')
per_guest_week = f"${_pg_week:.2f}" if _pg_week is not None else "—"
# No current CrunchTime figure: compute Sales / Guest from Par Brink (net / guests).
if per_guest == "—" and sales_summary and sales_summary.get("net_sales") and sales_summary.get("guest_count"):
    per_guest = f"${sales_summary['net_sales'] / sales_summary['guest_count']:.2f}"
if per_guest_week == "—" and rollups and rollups.get("week", {}).get("sales_per_guest"):
    per_guest_week = f"${rollups['week']['sales_per_guest']:.2f}"

# Month / Quarter rollup-derived strings (data-month / data-quarter attrs)
if rollups:
    rw_, rm_, rq_ = rollups["week"], rollups["month"], rollups["quarter"]

    def _avg_per_day(r):
        return r["net_sales"] / r["days"] if r["days"] else 0.0

    sales_net_month   = f"${rm_['net_sales']:,.0f}"            if rm_["days"] else "—"
    sales_net_quarter = f"${rq_['net_sales']:,.0f}"            if rq_["days"] else "—"
    sales_sub_month   = f"{rm_['days']}d &middot; ${_avg_per_day(rm_):,.0f}/day" if rm_["days"] else "—"
    sales_sub_quarter = f"{rq_['days']}d &middot; ${_avg_per_day(rq_):,.0f}/day" if rq_["days"] else "—"

    tx_week     = f"{rw_['order_count']:,}" if rw_["days"] else "—"
    tx_month    = f"{rm_['order_count']:,}" if rm_["days"] else "—"
    tx_quarter  = f"{rq_['order_count']:,}" if rq_["days"] else "—"
    tx_sub_week    = f"{rw_['guest_count']:,} guests &middot; ${rw_['avg_ticket']:.2f} avg" if rw_["days"] else "—"
    tx_sub_month   = f"{rm_['guest_count']:,} guests &middot; ${rm_['avg_ticket']:.2f} avg" if rm_["days"] else "—"
    tx_sub_quarter = f"{rq_['guest_count']:,} guests &middot; ${rq_['avg_ticket']:.2f} avg" if rq_["days"] else "—"

    spg_month       = f"${rm_['sales_per_guest']:.2f}" if rm_["days"] else "—"
    spg_quarter     = f"${rq_['sales_per_guest']:.2f}" if rq_["days"] else "—"
    spg_sub_month   = f"{rm_['days']}d avg"            if rm_["days"] else "—"
    spg_sub_quarter = f"{rq_['days']}d avg"            if rq_["days"] else "—"
else:
    sales_net_month = sales_net_quarter = "—"
    sales_sub_month = sales_sub_quarter = "Coming soon"
    tx_week = tx_month = tx_quarter = "—"
    tx_sub_week = tx_sub_month = tx_sub_quarter = "Coming soon"
    spg_month = spg_quarter = "—"
    spg_sub_month = spg_sub_quarter = "Coming soon"

# Daily Sales value — refresh all four data-* attrs (today / week / month / quarter)
rep(rf'(<div class="kpi-val data-swap" data-today=")[^"]*(" data-week=")[^"]*(" data-month=")[^"]*(" data-quarter=")[^"]*(">)[^<]*(</div>\s*{KPI_LBL_OPEN}[^<]*Daily Sales)',
    rf'\g<1>{sales_net}\g<2>{sales_net_week}\g<3>{sales_net_month}\g<4>{sales_net_quarter}\g<5>{sales_net}\g<6>',
    "Daily Sales value",
    flags=DOTALL)

# Daily Sales sub — refresh all four data-* attrs
rep(rf'(<div class="kpi-lbl[^"]*"[^>]*>[^<]*Daily Sales[^<]*</div>\s*<div class="kpi-sub data-swap" data-today=")[^"]*(" data-week=")[^"]*(" data-month=")[^"]*(" data-quarter=")[^"]*(">)[^<]*(</div>)',
    rf'\g<1>LY {sales_ly} &nbsp;&middot;&nbsp; Fcst {sales_forecast}\g<2>LY {sales_ly_week} &nbsp;&middot;&nbsp; Fcst {sales_forecast_week}\g<3>{sales_sub_month}\g<4>{sales_sub_quarter}\g<5>LY {sales_ly} &nbsp;&middot;&nbsp; Fcst {sales_forecast}\g<6>',
    "Daily Sales sub",
    flags=DOTALL)

# Sales / Guest value — refresh all four data-* attrs
rep(rf'(<div class="kpi-val data-swap" data-today=")[^"]*(" data-week=")[^"]*(" data-month=")[^"]*(" data-quarter=")[^"]*(">)[^<]*(</div>\s*{KPI_LBL_OPEN}[^<]*Sales / Guest)',
    rf'\g<1>{per_guest}\g<2>{per_guest_week}\g<3>{spg_month}\g<4>{spg_quarter}\g<5>{per_guest}\g<6>',
    "Sales / Guest value",
    flags=DOTALL)

# Sales / Guest sub — refresh all four data-* attrs
rep(rf'(<div class="kpi-lbl[^"]*"[^>]*>[^<]*Sales / Guest[^<]*</div>\s*<div class="kpi-sub data-swap" data-today=")[^"]*(" data-week=")[^"]*(" data-month=")[^"]*(" data-quarter=")[^"]*(">)[^<]*(</div>)',
    rf'\g<1>Week avg {per_guest_week}\g<2>Day avg {per_guest}\g<3>{spg_sub_month}\g<4>{spg_sub_quarter}\g<5>Week avg {per_guest_week}\g<6>',
    "Sales / Guest sub",
    flags=DOTALL)

# Compliance value — refresh all four data-* attrs (data-swap toggled by topbar JS)
rep(rf'(<div class="kpi-val data-swap" data-today=")[^"]*(" data-week=")[^"]*(" data-month=")[^"]*(" data-quarter=")[^"]*(">)[^<]*(</div>\s*<div class="kpi-lbl[^"]*"[^>]*>[^<]*Compliance)',
    rf'\g<1>{compliance_pct}\g<2>{compliance_pct_week}\g<3>{compliance_pct_month}\g<4>{compliance_pct_quarter}\g<5>{compliance_pct}\g<6>',
    "Compliance value",
    flags=DOTALL)

# Compliance sub — refresh all four data-* attrs
rep(rf'(<div class="kpi-lbl[^"]*"[^>]*>[^<]*Compliance[^<]*</div>\s*<div class="kpi-sub data-swap" data-today=")[^"]*(" data-week=")[^"]*(" data-month=")[^"]*(" data-quarter=")[^"]*(">)[^<]*(</div>)',
    rf'\g<1>{compliance_sub}\g<2>{compliance_sub_week}\g<3>{compliance_sub_month}\g<4>{compliance_sub_quarter}\g<5>{compliance_sub}\g<6>',
    "Compliance sub",
    flags=DOTALL)

# Optional label swap: "Avg Ticket" → "Sales / Guest" (first run only)
rep(r'(<div class="kpi-lbl">)Avg Ticket(</div>)',
    r'\g<1>Sales / Guest\g<2>',
    "Avg Ticket label swap (first run only)",
    count=0)  # unlimited — no-op after first wire

# ── Schedule card pill (in Today's Schedule header) ────────────────────
rep(r'(<div class="card-title">Today\'s Schedule</div>.*?<div class="pill pill-white">)[^<]*(</div>)',
    rf'\g<1>{card_pill}\g<2>',
    "schedule card pill",
    flags=DOTALL)

# ── Schedule AM / PM tables (structural regex replace of whole block) ──
if not sched:
    # No today's data — replace both shift tables with a "pending" placeholder
    _no_sched_row = '              <tr><td colspan="4" style="text-align:center;color:#aaa;padding:1.2rem;">Schedule not yet available for today</td></tr>'
    for _marker, _div_id, _label in [
        ("AM Shift", "shift-am", "AM Shift table body"),
        ("PM Shift", "shift-pm", "PM Shift table body"),
    ]:
        _hidden_attr = ' style="display:none"' if _div_id == "shift-pm" else ''
        _block = (
            f'        <!-- {_marker} -->\n'
            f'        <div id="{_div_id}"{_hidden_attr}>\n'
            f'          <table class="sched-table">\n'
            f'            <thead><tr><th>Employee</th><th>Sched Hrs</th><th>Actual Hrs</th><th>Variance</th></tr></thead>\n'
            f'            <tbody>\n{_no_sched_row}\n            </tbody>\n'
            f'          </table'
        )
        if _marker == "AM Shift":
            new_html, n = re.subn(
                r'        <!-- AM Shift -->.*?</div>(?=\s*\n\s*<!-- PM Shift -->)',
                _block + '>\n        </div>', html, count=1, flags=DOTALL)
            if n: html = new_html; applied.append(_label)
            else: missed.append(_label)
        else:
            new_html, n = re.subn(
                r'        <!-- PM Shift -->.*?</table>(?=\s*\n\s*</div>\s*\n(?:\s*<!-- Hourly labor alerts -->|\s*</div>))',
                _block + '>', html, count=1, flags=DOTALL)
            if n: html = new_html; applied.append(_label)
            else: missed.append(_label)

if sched:
    am_section = (
        '        <!-- AM Shift -->\n'
        '        <div id="shift-am">\n'
        '          <table class="sched-table">\n'
        '            <thead>\n'
        '              <tr>\n'
        '                <th>Employee</th>\n'
        '                <th>Sched Hrs</th>\n'
        '                <th>Actual Hrs</th>\n'
        '                <th>Variance</th>\n'
        '              </tr>\n'
        '            </thead>\n'
        '            <tbody>\n'
        f'{am_body}\n'
        '            </tbody>\n'
        '            <tfoot>\n'
        '              <tr class="total-row">\n'
        '                <td>AM Total</td>\n'
        f'                <td>{am_total:.1f} hrs</td>\n'
        '                <td class="pending">Pending</td>\n'
        '                <td class="pending">—</td>\n'
        '              </tr>\n'
        '            </tfoot>\n'
        '          </table>\n'
        '        </div>'
    )
    pm_section = (
        '        <!-- PM Shift -->\n'
        '        <div id="shift-pm" style="display:none">\n'
        '          <table class="sched-table">\n'
        '            <thead>\n'
        '              <tr>\n'
        '                <th>Employee</th>\n'
        '                <th>Sched Hrs</th>\n'
        '                <th>Actual Hrs</th>\n'
        '                <th>Variance</th>\n'
        '              </tr>\n'
        '            </thead>\n'
        '            <tbody>\n'
        f'{pm_body}\n'
        '            </tbody>\n'
        '            <tfoot>\n'
        '              <tr class="total-row">\n'
        '                <td>PM Total</td>\n'
        f'                <td>{pm_total:.1f} hrs</td>\n'
        '                <td class="pending">Pending close</td>\n'
        '                <td class="pending">—</td>\n'
        '              </tr>\n'
        '            </tfoot>\n'
        '          </table>'
    )

    # AM Shift block: from marker comment through its closing </div> before PM marker
    new_am, n_am = re.subn(
        r'        <!-- AM Shift -->.*?</div>(?=\s*\n\s*<!-- PM Shift -->)',
        lambda m: am_section,
        html, count=1, flags=DOTALL,
    )
    if n_am:
        html = new_am
        applied.append("AM Shift table body")
    else:
        missed.append("AM Shift table body")

    # PM Shift block: from marker through its closing </table> before end of schedule card
    new_pm, n_pm = re.subn(
        r'        <!-- PM Shift -->.*?</table>(?=\s*\n\s*</div>\s*\n(?:\s*<!-- Hourly labor alerts -->|\s*</div>))',
        lambda m: pm_section,
        html, count=1, flags=DOTALL,
    )
    if n_pm:
        html = new_pm
        applied.append("PM Shift table body")
    else:
        missed.append("PM Shift table body")

# ── Secret Shop card (if ss data) ──────────────────────────────────────
if ss:
    rep(r'(<div class="ss-score">)[^<]*(</div>)',
        rf'\g<1>{ss_quarter}\g<2>',
        "SS score (quarter avg)")

    rep(r'(<div class="ss-goal">).*?(</div>)',
        rf'\g<1>Latest: <b>{ss_latest}</b>\g<2>',
        "SS goal → latest",
        flags=DOTALL)

    rep(r'(<div class="ss-meta">).*?(</div>)',
        rf'\g<1>Last<b>{ss_date}</b>\g<2>',
        "SS last date",
        flags=DOTALL)

    # SS KPI bars — rewrite the full ss-kpi-list block
    def ss_kpi_html(name, pct_str):
        # pct_str may be "77%", "77.0%", or "—%" when SQC is unavailable
        raw = pct_str.rstrip('%')
        if raw == '—' or raw == '':
            return (f'          <div class="ss-kpi">\n'
                    f'            <span class="ss-kpi-name">{name}</span>\n'
                    f'            <span class="ss-kpi-bar-bg"><span class="ss-kpi-bar-fill" style="width:0%"></span></span>\n'
                    f'            <span class="ss-kpi-pct">—</span>\n'
                    f'          </div>')
        pct_num = int(round(float(raw)))
        under = ' under' if pct_num < 88 else ''
        # Re-render the displayed string as integer % so we don't show "77.0%"
        return (f'          <div class="ss-kpi">\n'
                f'            <span class="ss-kpi-name">{name}</span>\n'
                f'            <span class="ss-kpi-bar-bg"><span class="ss-kpi-bar-fill{under}" style="width:{pct_num}%"></span></span>\n'
                f'            <span class="ss-kpi-pct">{pct_num}%</span>\n'
                f'          </div>')
    new_kpi_block = "\n".join([
        ss_kpi_html("Service", ss_service),
        ss_kpi_html("Quality", ss_quality),
        ss_kpi_html("Cleanliness", ss_cleanliness),
        ss_kpi_html("Customer Satisfaction", ss_csat),
    ])
    rep(r'(<div class="ss-kpi-list">)(.*?)(</div>\s*</div>\s*<!-- Steritech)',
        rf'\g<1>\n{new_kpi_block}\n        \g<3>',
        "SS KPI list",
        flags=DOTALL)

# ── Steritech (food safety) card ────────────────────────────────────────
# Reads data/steritech.json, written by scraper/scrape_steritech.py
# (build_canonical()). Replaces the previously-hardcoded score/dates/metrics.
_st_path = ROOT / "data" / "steritech.json"
if _st_path.exists():
    try:
        st = json.loads(_st_path.read_text(encoding="utf-8"))

        st_score = st.get("latest_score")
        st_score_str = str(st_score) if st_score is not None else "—"
        rep(r'(<div class="st-score" id="st-score">)[^<]*(</div>)',
            rf'\g<1>{st_score_str}\g<2>', "Steritech score")

        # Goal line: keep the printed goal, but flip color if under goal
        goal_color = ""
        if isinstance(st_score, (int, float)):
            if st_score >= 90:
                goal_color = ""  # default white, on-goal
            else:
                goal_color = ' style="color:var(--alert-red)"'
        rep(r'(<div class="st-goal" id="st-goal")[^>]*(>Goal: <b>)[^<]*(</b></div>)',
            rf'\g<1>{goal_color}\g<2>90+ Pass\g<3>', "Steritech goal styling")

        def _fmt_audit_date(iso_date):
            # Cross-platform "Mon D" formatting (no %-d — unsupported on Windows Python)
            if not iso_date:
                return "—"
            try:
                d = datetime.strptime(iso_date, "%Y-%m-%d")
                return f"{d.strftime('%b')} {d.day}"
            except Exception:
                return iso_date

        st_last_audit = _fmt_audit_date(st.get("last_audit_date"))
        rep(r'(<div class="st-meta" id="st-meta">Last Audit<b>)[^<]*(</b></div>)',
            rf'\g<1>{st_last_audit}\g<2>', "Steritech last audit date")

        st_status = (st.get("status") or "Unknown")
        st_status_cls = {"Pass": "pass", "Fail": "fail"}.get(st_status, "warn")
        rep(r'(<span class="st-status )[^"]*(" id="st-status-overall">)[^<]*(</span>)',
            rf'\g<1>{st_status_cls}\g<2>{st_status}\g<3>', "Steritech overall status")

        st_critical = st.get("critical_violations", 0)
        st_noncritical = st.get("non_critical", 0)
        rep(r'(<span class="st-metric-val" id="st-critical-val">)[^<]*(</span>)',
            rf'\g<1>{st_critical}\g<2>', "Steritech critical count")
        rep(r'(<span class="st-metric-val" id="st-noncritical-val">)[^<]*(</span>)',
            rf'\g<1>{st_noncritical}\g<2>', "Steritech non-critical count")

        checks = st.get("line_item_checks", {})
        _check_ids = {
            "hand_wash_stations": "st-check-handwash",
            "cooler_temps": "st-check-cooler",
            "grill_hold_temps": "st-check-grill",
            "date_labels": "st-check-datelabels",
        }
        for key, dom_id in _check_ids.items():
            val = checks.get(key, "pass")
            cls = "pass" if val == "pass" else "warn"
            label = "OK" if val == "pass" else "Watch"
            rep(rf'(<span class="st-status )[^"]*(" id="{dom_id}">)[^<]*(</span>)',
                rf'\g<1>{cls}\g<2>{label}\g<3>', f"Steritech check {key}")

        st_next = st.get("next_audit_window") or "TBD"
        rep(r'(<span class="st-metric-val" id="st-next-audit">)[^<]*(</span>)',
            rf'\g<1>{st_next}\g<2>', "Steritech next audit window")
    except Exception as exc:
        print(f"  ⚠ steritech.json parse error: {exc}")

# ── ComplianceMate detail card (Bobby's required-only list) ────────────
# Source-name → display-label mapping. Checklists not in this map are ignored.
CM_REQUIRED = [
    ("AM Pre-Shift Check",   "AM Pre-Shift Check",            True),   # shift-change styled
    ("11AM: Time and Temp",  "11 AM &middot; Time and Temp",  False),
    ("Shift Change",         "Shift Change",                  True),
    ("3PM: Time and Temp",   "3 PM &middot; Time and Temp",   False),
    ("5PM: Time and Temp",   "5 PM &middot; Time and Temp",   False),
    ("PM Pre-Shift Check",   "PM Pre-Shift Check",            True),
    ("7PM: Time and Temp",   "7 PM &middot; Time and Temp",   False),
    ("9PM: Time and Temp",   "9 PM &middot; Time and Temp",   False),
    ("Closing Checklist",    "11 PM &middot; Closing Time and Temp", False),
]

if cm and cm.get("lists"):
    by_name = {l["name"]: l for l in cm["lists"]}
    pct_buckets = []
    rows = []
    for src_name, label, is_shift in CM_REQUIRED:
        item = by_name.get(src_name)
        if item is None:
            cls = "cm-pct tbd"
            pct_disp = "N/A"
        else:
            p = item["pct"]
            pct_buckets.append(p)
            if p >= 100: cls = "cm-pct good"
            elif p >= 80: cls = "cm-pct warn"
            else: cls = "cm-pct over"
            pct_disp = f"{p}%"
        item_class = "cm-item shift-change" if is_shift else "cm-item"
        rows.append(
            f'        <div class="{item_class}"><span class="cm-label">{label}</span>'
            f'<span class="{cls}">{pct_disp}</span></div>'
        )

    # Milkshake row — show on Tue/Fri only (JS handles display, but we also wire status if present)
    msk = by_name.get("Milkshake Cleaning Checklist") or by_name.get("Milkshake Cleaning")
    msk_pct = msk["pct"] if msk else None
    if msk_pct is None:
        msk_disp = "Not Today"; msk_cls = "cm-pct tbd"
    else:
        if msk_pct >= 100: msk_cls = "cm-pct good"
        elif msk_pct >= 80: msk_cls = "cm-pct warn"
        else: msk_cls = "cm-pct over"
        msk_disp = f"{msk_pct}%"
    rows.append(
        f'        <div class="cm-item" id="cm-milkshake-row" style="display:none;">'
        f'<span class="cm-label">Milkshake Cleaning Checklist '
        f'<span style="color:var(--white-60); font-weight:500;">&middot; Tue/Fri AM only</span></span>'
        f'<span class="{msk_cls}">{msk_disp}</span></div>'
    )

    new_cm_list = "\n".join(rows)
    rep(r'(<div class="cm-list">)(.*?)(</div>\s*</div>\s*<!-- ══ SECRET SHOP)',
        rf'\g<1>\n{new_cm_list}\n      \g<3>',
        "ComplianceMate required-list rows",
        flags=DOTALL)

    overall = round(sum(pct_buckets) / len(pct_buckets)) if pct_buckets else 0
    rep(r'(<div class="cm-overall-val">)[^<]*(</div>)',
        rf'\g<1>{overall}%\g<2>',
        "ComplianceMate overall %")

    if overall >= 100:
        badge_html = '<span class="cm-badge pill pill-green">On Track</span>'
    elif overall >= 90:
        badge_html = '<span class="cm-badge pill pill-yellow">Watch</span>'
    else:
        badge_html = '<span class="cm-badge pill pill-red">Behind</span>'
    rep(r'<span class="cm-badge[^"]*"[^>]*>[^<]*</span>',
        badge_html,
        "ComplianceMate status badge")

# ── Transactions KPI card (from Par Brink Sales Summary) ───────────────
if sales_summary and "order_count" in sales_summary:
    order_count = sales_summary["order_count"]
    guest_count = sales_summary.get("guest_count")
    avg_ticket = sales_summary.get("order_average")
    tx_today = f"{order_count:,}"
    sub_parts = []
    if guest_count is not None:
        sub_parts.append(f"{guest_count:,} guests")
    if avg_ticket is not None:
        sub_parts.append(f"${avg_ticket:.2f} avg ticket")
    tx_sub_today = " &middot; ".join(sub_parts) if sub_parts else "—"

    # Refresh all four data-* attrs (today / week / month / quarter)
    rep(r'(<div class="kpi-val data-swap" data-today=")[^"]*(" data-week=")[^"]*(" data-month=")[^"]*(" data-quarter=")[^"]*(">)[^<]*(</div>\s*<div class="kpi-lbl[^"]*"[^>]*>[^<]*Transactions)',
        rf'\g<1>{tx_today}\g<2>{tx_week}\g<3>{tx_month}\g<4>{tx_quarter}\g<5>{tx_today}\g<6>',
        "Transactions value",
        flags=DOTALL)

    rep(r'(<div class="kpi-lbl[^"]*"[^>]*>[^<]*Transactions[^<]*</div>\s*<div class="kpi-sub data-swap" data-today=")[^"]*(" data-week=")[^"]*(" data-month=")[^"]*(" data-quarter=")[^"]*(">)[^<]*(</div>)',
        rf'\g<1>{tx_sub_today}\g<2>{tx_sub_week}\g<3>{tx_sub_month}\g<4>{tx_sub_quarter}\g<5>{tx_sub_today}\g<6>',
        "Transactions sub",
        flags=DOTALL)

# ── Discounts & Comps card (from Par Brink Discount Summary) ───────────
if discounts:
    net_sales = _pb_net or 0
    disc_total = discounts.get('discounts_total', 0.0)
    comps_total = discounts.get('comps_total', 0.0)
    total_count = discounts.get('total_count', 0)

    disc_pct = (disc_total / net_sales * 100.0) if net_sales else 0.0
    pct_str = f"{disc_pct:.2f}% of sales"

    rep(r'(<div class="dr-val" id="dc-discounts-val">)[^<]*(</div>)',
        rf'\g<1>${disc_total:,.2f}\g<2>',
        "Discounts total value")
    rep(r'(<div class="dr-sub" id="dc-discounts-sub">)[^<]*(</div>)',
        rf'\g<1>{total_count} redemptions &middot; {pct_str}\g<2>',
        "Discounts sub-line")
    rep(r'(<div class="dr-val" id="dc-comps-val">)[^<]*(</div>)',
        rf'\g<1>${comps_total:,.2f}\g<2>',
        "Comps total value")
    comps_sub = "No item comps today" if comps_total == 0 else f"{sum(1 for it in discounts['items'] if it['type']=='Comp' and it['count']>0)} types"
    rep(r'(<div class="dr-sub" id="dc-comps-sub">)[^<]*(</div>)',
        rf'\g<1>{comps_sub}\g<2>',
        "Comps sub-line")

    used_items = [it for it in discounts['items'] if it['count'] > 0]
    if used_items:
        rows = []
        for it in used_items:
            row_pct = (it['total'] / net_sales * 100.0) if net_sales else 0.0
            rows.append(
                f'          <tr>\n'
                f'            <td>{it["name"]}</td>\n'
                f'            <td>{it["type"]}</td>\n'
                f'            <td class="num">{it["count"]}</td>\n'
                f'            <td class="num">${it["total"]:,.2f}</td>\n'
                f'            <td class="num">{row_pct:.2f}%</td>\n'
                f'          </tr>'
            )
        new_tbody = "\n".join(rows)
    else:
        new_tbody = '          <tr><td colspan="5" style="color:rgba(255,255,255,0.55);padding:14px;text-align:center">No discounts or comps today</td></tr>'
    rep(r'(<tbody id="dc-tbody">)(.*?)(</tbody>)',
        rf'\g<1>\n{new_tbody}\n        \g<3>',
        "Discounts table body",
        flags=DOTALL)

# ── Team Notes card (from daily email brief) ──────────────────────────
team_notes_path = ROOT / "data" / "team_notes.json"
if team_notes_path.exists():
    try:
        tn = json.loads(team_notes_path.read_text(encoding="utf-8"))
        notes = tn.get("notes", [])
        new_count = tn.get("new_count", len(notes))

        role_css = {"director": "from-director", "dm": "from-dm", "gm": "", "alert": ""}
        role_badge = {"director": "director", "dm": "dm", "gm": "", "alert": ""}

        items_html = ""
        for n in notes:
            css_class = role_css.get(n.get("role", ""), "")
            badge_css = role_badge.get(n.get("role", ""), "")
            badge_html = (
                f'<span class="note-role {badge_css}">{n["role_label"]}</span>'
                if badge_css else
                f'<span class="note-role">{n["role_label"]}</span>'
            )
            items_html += (
                f'\n          <div class="note-item {css_class}">'
                f'\n            <div class="note-head">'
                f'\n              <span>'
                f'\n                <span class="note-from">{n["from"]}</span>'
                f'\n                {badge_html}'
                f'\n              </span>'
                f'\n              <span class="note-time">{n["time"]}</span>'
                f'\n            </div>'
                f'\n            <div class="note-body">{n["body"]}</div>'
                f'\n          </div>'
            )

        notes_block = f'\n        <div class="notes-list">{items_html}\n        </div>'

        rep(
            r'<!-- TEAM-NOTES-START -->.*?<!-- TEAM-NOTES-END -->',
            f'<!-- TEAM-NOTES-START -->{notes_block}\n        <!-- TEAM-NOTES-END -->',
            "Team Notes card",
            flags=re.DOTALL,
        )

        # Update the "N new" pill
        rep(
            r'(<div class="pill pill-white">)\d+ new(</div>)',
            rf'\g<1>{new_count} new\g<2>',
            "Team Notes new pill",
        )
    except Exception as exc:
        print(f"  ⚠ team_notes.json parse error: {exc}")

# ── Five Guys University training card ─────────────────────────────────
_fgu_path = ROOT / "data" / "fgu_training.json"
if _fgu_path.exists():
    try:
        _fgu = json.loads(_fgu_path.read_text(encoding="utf-8"))
        _learners = _fgu.get("learners", [])
        _stats = _fgu.get("stats", {})
        _comp = _stats.get("coursesCompletionRate")
        _comp_str = f"{_comp:.0f}%" if isinstance(_comp, (int, float)) else "—"
        _behind = sorted([l for l in _learners if (l.get("completion_rate") or 0) < 100],
                         key=lambda l: l.get("completion_rate") or 0)
        _n_behind = len(_behind)
        _badge_cls = "pill-green" if _n_behind == 0 else "pill-gold" if _n_behind <= 5 else "pill-red"
        _badge_txt = "All current" if _n_behind == 0 else f"{_n_behind} below 100%"

        rep(r'(<div class="cm-overall-val" id="fgu-overall">)[^<]*(</div>)',
            rf'\g<1>{_comp_str}\g<2>', "FGU overall")
        rep(r'(<div class="card-sub" id="fgu-sub">)[^<]*(</div>)',
            rf'\g<1>Store 2065 &middot; {len(_learners)} crew &middot; {_n_behind} below 100%\g<2>',
            "FGU sub")
        rep(r'(<span class="cm-badge pill )[^"]*(" id="fgu-badge">)[^<]*(</span>)',
            rf'\g<1>{_badge_cls}\g<2>{_badge_txt}\g<3>', "FGU badge")

        # Build the crew rows: lowest completion first; not-started (<=3%) = over,
        # <80% = over (needs attention), else good.
        def _pct_cls(v):
            return "over" if v < 80 else "good"
        _rows = []
        for l in _behind:
            v = l.get("completion_rate") or 0
            nm = l.get("full_name") or l.get("name") or "—"
            flag = " &#128681;" if v <= 3 else ""   # 🚩 not started
            _rows.append(
                f'<div class="cm-item"><span class="cm-label">{nm}{flag}</span>'
                f'<span class="cm-pct {_pct_cls(v)}">{v}%</span></div>')
        if not _rows:
            _rows.append('<div class="cm-item"><span class="cm-label">'
                         'All crew at 100% &#127881;</span><span class="cm-pct good">100%</span></div>')
        _fgu_list_html = "\n        ".join(_rows)
        # NOTE: bounded by the "END FGU LIST" marker (not two trailing </div>s
        # before "END FGU") so this replace doesn't swallow the reconciliation
        # block that sits between the list and the card's closing </div>.
        rep(r'(<div class="cm-list" id="fgu-list">).*?(</div>\s*<!-- ══ END FGU LIST ══ -->)',
            rf'\g<1>\n        {_fgu_list_html}\n      \g<2>',
            "FGU list", flags=DOTALL)
    except Exception as exc:
        print(f"  ⚠ fgu_training.json parse error: {exc}")

# ── FGU roster reconciliation (termed-but-listed / active-but-missing) ─
_fgu_recon_path = ROOT / "data" / "fgu_reconciliation.json"
if _fgu_recon_path.exists():
    try:
        _recon = json.loads(_fgu_recon_path.read_text(encoding="utf-8"))
        _termed = _recon.get("fgu_not_in_directory", [])
        _missing = _recon.get("directory_missing_from_fgu", [])
        _n_termed, _n_missing = len(_termed), len(_missing)
        _recon_text = (f"Roster check: {_n_termed} FGU accounts to review (not in active directory) "
                       f"&middot; {_n_missing} active crew missing/0% in FGU")
        rep(r'(<div class="card-sub" id="fgu-reconcile-text">)[^<]*(</div>)',
            rf'\g<1>{_recon_text}\g<2>', "FGU reconcile text")
        rep(r'(<span class="cm-badge pill )[^"]*(" id="fgu-reconcile-termed">)[^<]*(</span>)',
            rf'\g<1>{"pill-gold" if _n_termed else "pill-green"}\g<2>{_n_termed} review\g<3>',
            "FGU reconcile termed badge")
        rep(r'(<span class="cm-badge pill )[^"]*(" id="fgu-reconcile-missing">)[^<]*(</span>)',
            rf'\g<1>{"pill-red" if _n_missing else "pill-green"}\g<2>{_n_missing} no FGU account\g<3>',
            "FGU reconcile missing badge")
    except Exception as exc:
        print(f"  ⚠ fgu_reconciliation.json parse error: {exc}")

# ── Footer timestamp ───────────────────────────────────────────────────
rep(r'(<span>CrunchTime Net Chef &nbsp;&middot;&nbsp; Updated <span>)[^<]*(</span> &nbsp;&middot;&nbsp; )[^<]*(</span>)',
    rf'\g<1>{time_str}\g<2>{date_display}\g<3>',
    "footer timestamp")

# ── write ──────────────────────────────────────────────────────────────
DASH.write_text(html, encoding="utf-8")

print(f"\nWired {len(applied)} sections, {len(missed)} missed.")
for r in applied:
    print(f"  ✓ {r}")
for r in missed:
    print(f"  ✗ MISS: {r}")

# ── critical-miss gate: write to debug-log so next session auto-fixes ──
critical_missed = [m for m in missed if m in CRITICAL_LABELS]
if critical_missed:
    log = ROOT / "data" / "debug-log.txt"
    log.parent.mkdir(parents=True, exist_ok=True)
    with log.open("a", encoding="utf-8") as f:
        f.write(f"\n[{now.strftime('%Y-%m-%d %H:%M:%S')}] wire_dashboard.py critical-field miss:\n")
        for m in critical_missed:
            f.write(f"  - {m}\n")
        f.write(f"  Fix: inspect dashboard.html structure; a class name or label may have changed. Re-run scraper/wire_dashboard.py after fix.\n")
    print(f"\n⚠️  {len(critical_missed)} critical fields missed — logged to data/debug-log.txt")
    sys.exit(1)

if sched:
    try:
        _today_node = sched.get('today')
        if isinstance(_today_node, dict):
            print(f"\nToday: {len(am_shifts)} AM / {len(pm_shifts)} PM shifts, {_today_node.get('scheduled_hours', 0):.1f} hrs scheduled")
        else:
            print(f"\nToday: {len(am_shifts)} AM / {len(pm_shifts)} PM shifts (sched['today'] not a dict)")
    except Exception as _e:
        print(f"\nToday: print failed ({_e})")
