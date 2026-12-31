#!/usr/bin/env python3
"""Values for one row of the FG Daily Report, from the emailed Par Brink PDFs.

Needs no CrunchTime login. Used by the daily-sharepoint-report-fill task, which
types the values into the sheet through Chrome.

    python scraper/daily_sheet_values.py 2026-12-30 [more dates]

Prints one JSON object per date. A date with no report has an "error" key.
Not included: Last Year (from last year's workbook), Cash +/- (CrunchTime) and
bread counts (from Bobby).
"""
import datetime as dt
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw" / "parbrink" / "2065"
OPENERS = {"Robert C.": "BC", "Vicki L.": "VL"}


def run(script, *args):
    p = subprocess.run([sys.executable, str(ROOT / "scraper" / script), "--store", "2065", *args],
                       cwd=ROOT, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if p.returncode:
        raise RuntimeError(f"{script}: {(p.stdout + p.stderr).strip()[-300:]}")


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def values(day):
    folder = RAW / day.isoformat()
    if not (folder / "Sales Summary.pdf").exists():
        run("parbrink_email_pickup.py", "--mode", "daily", "--date", day.isoformat())
    run("parbrink_parse_sales_summary.py", "--pdf", str(folder / "Sales Summary.pdf"))
    run("parbrink_parse_discounts.py", "--pdf", str(folder / "Discount Summary.pdf"))
    run("parbrink_parse_weekly_schedule.py", "--pdf", str(folder / "Weekly Labor Schedule.pdf"))
    sales = load(folder / "sales_summary.json")
    sched = load(folder / "weekly_schedule.json")
    shifts = [s for s in (sched.get("today") or {}).get("shifts", [])
              if s["name"] in OPENERS and s["start"].endswith("AM")]
    shifts.sort(key=lambda s: dt.datetime.strptime(s["start"], "%I:%M %p"))
    ly = day - dt.timedelta(days=357 if day.weekday() == 6 else 364)
    return {"date": day.isoformat(), "weekday": day.strftime("%A"),
            "sales": sales["net_sales"], "labor_pct": sales["labor_percent"],
            "scheduled_hours": (sched.get("totals_by_day") or {}).get(day.isoformat()),
            "actual_hours": sales["labor_hours"],
            "discounts": load(folder / "discount_summary.json")["total_amount"],
            "scheduled_opener": OPENERS[shifts[0]["name"]] if shifts else None,
            "last_year_date": ly.isoformat()}


if __name__ == "__main__":
    for arg in sys.argv[1:]:
        d = dt.date.fromisoformat(arg)
        try:
            print(json.dumps(values(d)))
        except Exception as e:
            print(json.dumps({"date": arg, "error": str(e)}))
