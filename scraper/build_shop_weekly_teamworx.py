#!/usr/bin/env python3
"""
Weekly Thursday Teamworx shop post — data builder (Bobby, 2026-12-20).

Collects every secret shop dated in the last N days (default 7) and, for each:
score, meal period, SQC section scores, who was on shift (CrunchTime Employee
Time Detail via shop_onshift_2026.json, per shop-names-from-crunchtime.md), and
the exact questions where points were missed (KnowledgeForce assignment view:
each question ends "(earned / possible)").

Output JSON is consumed by the `teamworx-shop-thursday` scheduled task, which
writes the English + Spanish post and sends it in Teamworx with no review step.

Usage:
  python scraper/build_shop_weekly_teamworx.py [--days 7] [--out path.json]
"""
from __future__ import annotations

import argparse
import html
import json
import os
import re
import sys
import urllib.parse as up
from datetime import date, timedelta
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scraper"))
import scrape_visit_time as kf  # login() + ASSIGNMENT_VIEW

STORE_DIR = ROOT / "data" / "raw" / "marketforce" / "2065"
EXCLUDE = {"Robert Cline"}  # Bobby signs the post


def load_env() -> None:
    p = ROOT / ".env"
    if p.exists():
        for line in p.read_text().splitlines():
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                k, _, v = line.partition("=")
                os.environ.setdefault(k.strip(), v.strip())


def latest_shops() -> list[dict]:
    dirs = sorted(d for d in STORE_DIR.iterdir() if d.is_dir() and (d / "shops.json").exists())
    return json.loads((dirs[-1] / "shops.json").read_text(encoding="utf-8"))["shops"]


def parse_assignment(t: str) -> tuple[list[dict], dict]:
    missed = []
    for m in re.finditer(r'<div class="question">(.*?)</div>\s*<div class="question-choices">(.*?)</div>', t, re.S):
        q = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", m.group(1)))).strip()
        a = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", m.group(2)))).strip()
        p = re.search(r"\((\d+(?:\.\d+)?)\s*/\s*(\d+(?:\.\d+)?)\)\s*$", q)
        if p and float(p.group(1)) < float(p.group(2)):
            missed.append({
                "question": q[: p.start()].strip(),
                "answer": a,
                "earned": float(p.group(1)),
                "possible": float(p.group(2)),
            })
    sections = {k.strip(): v.strip() for k, v in re.findall(
        r'score-bar-header">([^<]+)<.*?progress-bar-text">\s*([^<]+?)\s*<', t, re.S)}
    return missed, sections


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--days", type=int, default=7)
    ap.add_argument("--out", default="")
    args = ap.parse_args()
    load_env()

    today = date.today()
    start = today - timedelta(days=args.days)
    shops = [s for s in latest_shops() if start.isoformat() <= s["date"] < today.isoformat()]
    shops.sort(key=lambda s: s["date"])
    onshift = json.loads((STORE_DIR / "shop_onshift_2026.json").read_text(encoding="utf-8"))

    s = requests.Session()
    logged_in = kf.login(s, os.environ.get("KNOWLEDGEFORCE_USERNAME", ""),
                         os.environ.get("KNOWLEDGEFORCE_PASSWORD", ""))
    out = []
    for sh in shops:
        rec = onshift.get(str(sh["job_id"]))
        names = [p["name"] for p in (rec or {}).get("on_shift", []) if p["name"] not in EXCLUDE]
        missed, sections = [], {}
        if logged_in and sh.get("period2"):
            ds = up.quote(json.dumps({"jid": int(sh["job_id"]), "period2": [int(sh["period2"])]}))
            r = s.get(kf.ASSIGNMENT_VIEW.format(dataset=ds), timeout=60)
            if r.ok:
                missed, sections = parse_assignment(r.text)
        out.append({
            "job_id": sh["job_id"], "date": sh["date"], "meal_period": sh.get("meal_period"),
            "score": sh["score"], "sections": sections, "on_shift": names,
            "on_shift_missing": rec is None, "missed": missed,
        })

    payload = {"generated": today.isoformat(), "window_start": start.isoformat(),
               "kf_login": logged_in, "shops": out}
    txt = json.dumps(payload, indent=2, ensure_ascii=False)
    if args.out:
        Path(args.out).write_text(txt, encoding="utf-8")
    print(txt)
    return 0


if __name__ == "__main__":
    sys.exit(main())
