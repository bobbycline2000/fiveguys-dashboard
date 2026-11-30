#!/usr/bin/env python3
"""
Weekly Secret Shop Averages board sheet — one printable page for the store's
communications board, emailed to fg2065@estep-co.com every Monday.

Bobby's standard (2026-11-28): every employee's shop average is tracked; below
87% = fewer hours. Averages are posted on the board and updated weekly.

Source of truth:
  - On-shift rosters: data/raw/marketforce/2065/shop_onshift_2026.json
    (CrunchTime Employee Time Detail, built by build_shop_onshift.py, already
    honors onshift_exclusions.json + the GM <=90% rule)
  - Active roster: EMPLOYEES in scripts/build_employee_directory.py
    (Shift Leader + Crew; "Starting" hires are listed with no shops yet)
  - GM (Robert Cline) is not listed — the board is for crew + shift leaders.

Output: data/shop-averages/shop_averages_board_<YYYY-MM-DD>.pdf
        data/shop-averages/shop_averages_board_latest.pdf

Usage:
  python scraper/build_shop_averages_board.py            # build PDF only
  python scraper/build_shop_averages_board.py --email    # build + email (Mondays ET only)
  python scraper/build_shop_averages_board.py --email --force   # email any day
"""
from __future__ import annotations

import argparse
import base64
import datetime as dt
import importlib.util
import json
import os
import sys
from pathlib import Path
from zoneinfo import ZoneInfo

import requests
from reportlab.lib import colors
from reportlab.lib.pagesizes import LETTER
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

ROOT = Path(__file__).resolve().parent.parent
ONSHIFT = ROOT / "data" / "raw" / "marketforce" / "2065" / "shop_onshift_2026.json"
DIRECTORY = ROOT / "scripts" / "build_employee_directory.py"
OUT_DIR = ROOT / "data" / "shop-averages"
STANDARD = 87.0
GM_NAME = "Robert Cline"
TO_ADDR = "fg2065@estep-co.com"
RED, NAVY = colors.HexColor("#DA291C"), colors.HexColor("#002855")


def active_roster() -> list[tuple[str, str]]:
    spec = importlib.util.spec_from_file_location("empdir", DIRECTORY)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)  # module only defines data + functions; build runs under __main__
    return [(n, s) for n, _ph, s in mod.EMPLOYEES if n != GM_NAME]


def compute(today: dt.date) -> list[dict]:
    shops = json.loads(ONSHIFT.read_text(encoding="utf-8"))
    cutoff_90 = (today - dt.timedelta(days=90)).isoformat()
    rows = []
    for name, status in active_roster():
        mine = sorted((v for v in shops.values()
                       if v.get("score") is not None
                       and any(p["name"] == name for p in v["on_shift"])),
                      key=lambda v: v["date"])
        scores = [v["score"] for v in mine]
        recent = [v["score"] for v in mine if v["date"] >= cutoff_90]
        rows.append({
            "name": name, "status": status, "shops": len(scores),
            "avg": round(sum(scores) / len(scores), 1) if scores else None,
            "avg90": round(sum(recent) / len(recent), 1) if recent else None,
            "perfect": sum(1 for s in scores if s == 100.0),
            "last": f"{mine[-1]['date'][5:].replace('-', '/')} ({mine[-1]['score']:.0f}%)" if mine else "—",
        })
    rows.sort(key=lambda r: (r["avg"] is None, -(r["avg"] or 0), r["name"]))
    return rows


def build_pdf(rows: list[dict], today: dt.date, path: Path) -> None:
    title = ParagraphStyle("t", fontName="Helvetica-Bold", fontSize=18, leading=22, textColor=RED, spaceAfter=6)
    sub = ParagraphStyle("s", fontName="Helvetica", fontSize=10, textColor=NAVY, spaceAfter=8)
    note = ParagraphStyle("n", fontName="Helvetica", fontSize=9, leading=12)
    data = [["#", "Name", "Role", "Shops", "2026 Avg", "Last 90 Days", "100% Shops", "Last Shop"]]
    for i, r in enumerate(rows, 1):
        data.append([str(i), r["name"], r["status"], str(r["shops"]),
                     f"{r['avg']:.1f}%" if r["avg"] is not None else "No shops yet",
                     f"{r['avg90']:.1f}%" if r["avg90"] is not None else "—",
                     str(r["perfect"]), r["last"]])
    t = Table(data, colWidths=[0.3*inch, 1.9*inch, 0.95*inch, 0.5*inch, 0.95*inch, 0.95*inch, 0.75*inch, 1.0*inch],
              repeatRows=1)
    style = [
        ("BACKGROUND", (0, 0), (-1, 0), NAVY), ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"), ("FONTSIZE", (0, 0), (-1, -1), 9),
        ("ALIGN", (3, 0), (-1, -1), "CENTER"), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#BBBBBB")),
        ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]
    for i, r in enumerate(rows, 1):
        if r["avg"] is None:
            continue
        if r["avg"] < STANDARD:
            style += [("BACKGROUND", (0, i), (-1, i), colors.HexColor("#FDE2E0")),
                      ("TEXTCOLOR", (4, i), (4, i), RED), ("FONTNAME", (4, i), (4, i), "Helvetica-Bold")]
        else:
            style += [("TEXTCOLOR", (4, i), (4, i), colors.HexColor("#1B7F3B")),
                      ("FONTNAME", (4, i), (4, i), "Helvetica-Bold")]
    t.setStyle(TableStyle(style))
    below = sum(1 for r in rows if r["avg"] is not None and r["avg"] < STANDARD)
    doc = SimpleDocTemplate(str(path), pagesize=LETTER, leftMargin=0.5*inch, rightMargin=0.5*inch,
                            topMargin=0.5*inch, bottomMargin=0.5*inch)
    doc.build([
        Paragraph("SECRET SHOP AVERAGES — KY-2065 Dixie Highway", title),
        Paragraph(f"Updated {today.strftime('%A, %B %d, %Y')} &nbsp;|&nbsp; Standard: <b>{STANDARD:.0f}% or higher</b>"
                  f" &nbsp;|&nbsp; {below} below standard", sub),
        t, Spacer(1, 10),
        Paragraph(f"<b>Red rows are below {STANDARD:.0f}%.</b> Team members at {STANDARD:.0f}% or above get first "
                  f"priority for hours. Below {STANDARD:.0f}% means fewer hours until your average comes back up. "
                  "Your average includes every 2026 secret shop you were on the clock for (from CrunchTime). "
                  "Updated every Monday.", note),
        Spacer(1, 4),
        Paragraph(f"<b>Filas en rojo están por debajo de {STANDARD:.0f}%.</b> Los que tengan {STANDARD:.0f}% o más "
                  f"tienen prioridad para recibir horas. Por debajo de {STANDARD:.0f}% significa menos horas hasta que "
                  "su promedio vuelva a subir. Su promedio incluye cada compra secreta de 2026 en la que estaba en "
                  "turno (según CrunchTime). Se actualiza cada lunes.", note),
        Spacer(1, 8),
        Paragraph("Raise your average / Suba su promedio: thank every guest at register AND pick-up &bull; "
                  "suggest fries, drink AND shake &bull; tickets under 8 minutes &bull; spotless condiments, drinks "
                  "&amp; restrooms &bull; fresh buns only.", note),
    ])


# ── Email (Outlook REST v2.0 via delegated refresh token, same as send_tip_email.py) ──
def _load_env() -> None:
    env = ROOT / ".env"
    if env.exists():
        for line in env.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                k, _, v = line.partition("=")
                os.environ.setdefault(k.strip(), v.strip())


def _token() -> str:
    _load_env()
    rt_out = os.environ.get("GRAPH_RT_OUT")
    rt = os.environ["GRAPH_REFRESH_TOKEN"]
    if rt_out and Path(rt_out).exists() and Path(rt_out).read_text(encoding="utf-8").strip():
        rt = Path(rt_out).read_text(encoding="utf-8").strip()   # an earlier CI step already rotated it
    r = requests.post(f"https://login.microsoftonline.com/{os.environ['GRAPH_TENANT_ID']}/oauth2/v2.0/token",
                      data={"grant_type": "refresh_token", "client_id": os.environ["GRAPH_CLIENT_ID"],
                            "refresh_token": rt,
                            "scope": "https://outlook.office.com/.default offline_access"}, timeout=30)
    r.raise_for_status()
    body = r.json()
    new_rt = body.get("refresh_token")
    if new_rt and new_rt != rt:
        if rt_out:
            Path(rt_out).write_text(new_rt, encoding="utf-8")
            print("[auth] refresh token rotated -> handed to workflow for secret update")
        elif (ROOT / ".env").exists():
            env = ROOT / ".env"
            env.write_text(env.read_text(encoding="utf-8").replace(rt, new_rt), encoding="utf-8")
            print("[auth] refresh token rotated -> .env")
    return body["access_token"]


def email(rows: list[dict], today: dt.date, pdf: Path) -> bool:
    below = [r for r in rows if r["avg"] is not None and r["avg"] < STANDARD]
    lines = "".join(f"<li>{r['name']} — {r['avg']:.1f}% ({r['shops']} shops)</li>" for r in below) or "<li>Nobody — everyone is at or above the standard.</li>"
    html = (f"<div style='font-family:Arial,sans-serif;font-size:14px'>"
            f"<div style='background:#DA291C;color:#fff;padding:10px 14px;font-weight:bold'>"
            f"Secret Shop Averages — week of {today.strftime('%m/%d/%Y')}</div>"
            f"<p>This week's board sheet is attached. Print it and post it on the communications board.</p>"
            f"<p><b>Below {STANDARD:.0f}% ({len(below)}):</b></p><ul>{lines}</ul></div>")
    payload = {"Message": {
        "Subject": f"Shop Averages Board — {today.strftime('%m/%d')} — print & post",
        "Body": {"ContentType": "HTML", "Content": html},
        "ToRecipients": [{"EmailAddress": {"Address": TO_ADDR}}],
        "Attachments": [{"@odata.type": "#Microsoft.OutlookServices.FileAttachment",
                         "Name": pdf.name, "ContentBytes": base64.b64encode(pdf.read_bytes()).decode("ascii")}],
    }, "SaveToSentItems": True}
    r = requests.post("https://outlook.office.com/api/v2.0/me/sendmail",
                      headers={"Authorization": f"Bearer {_token()}", "Content-Type": "application/json"},
                      json=payload, timeout=60)
    ok = r.status_code in (200, 202)
    print(f"[send] {'sent to ' + TO_ADDR if ok else 'FAILED'} — {r.status_code} {'' if ok else r.text[:300]}")
    return ok


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--email", action="store_true")
    ap.add_argument("--force", action="store_true", help="email even if today isn't Monday ET")
    a = ap.parse_args()
    today = dt.datetime.now(ZoneInfo("America/New_York")).date()
    rows = compute(today)
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    pdf = OUT_DIR / f"shop_averages_board_{today.isoformat()}.pdf"
    build_pdf(rows, today, pdf)
    latest = OUT_DIR / "shop_averages_board_latest.pdf"
    latest.write_bytes(pdf.read_bytes())
    print(f"Wrote {pdf}")
    for r in rows:
        print(f"  {r['name']:<28} {r['shops']:>2} shops  "
              f"{(str(r['avg']) + '%') if r['avg'] is not None else '—':>7}"
              f"{'  BELOW ' + str(int(STANDARD)) if r['avg'] is not None and r['avg'] < STANDARD else ''}")
    if a.email:
        if today.weekday() != 0 and not a.force:
            print("Not Monday ET — skipping email.")
            return 0
        return 0 if email(rows, today, pdf) else 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
