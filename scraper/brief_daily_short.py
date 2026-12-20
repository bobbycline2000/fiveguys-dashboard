"""Short daily brief (Tue-Sun). Monday keeps the full long brief.

Bobby, 2026-11-21: "I need email brief short and sweet except for on Mondays...
less info but more pertinent info. List of employees working, sales and labor,
deposits, count sheets safe, shop averages, shop focus, pillars, training new
hires, sales calendar, Steritech is a big one... my 20 point checklist."

Every section reads a data file the daily CI run already produces. A section
whose data is missing or stale says so in one line instead of disappearing, so
a broken feed is visible.
"""
from __future__ import annotations

import json
import re
from datetime import date, datetime, timedelta
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
DATA = REPO / "data"
SITE = "https://bobbycline2000.github.io/fiveguys-dashboard"

# Steritech Morning Manager Walk (Steritech-Morning-Manager-Walk.docx), all 21 items.
STERITECH_WALK = [
    "Salad station: no expired product",
    "Milkshake station: no expired product",
    "Walk-in: no expired product",
    "Milkshake machine + cabinet fully wiped down",
    "No milkshake splatter on walls / baseboards",
    "Every trash can cleaned inside and out",
    "Stainless clean: fryers, grill, bread cart, salad + fry station, expo table, hot shelf",
    "Hood, walls behind grill/fryers, and the backs of them clean",
    "Drain under the hot table clean",
    "Drain under the wash sink clean",
    "Mop sink clean",
    "Dishes staggered, no wet stacking",
    "Clean dishes",
    "Fry scoops + skimmer clean and in good repair",
    "Walk-in floor + corners clean",
    "No condensation leaking from walk-in pipe by the fan",
    "Bug guard by back door clean",
    "Dumpster doors closed, no trash around dumpster",
    "Spatulas, patty press, fry baskets checked",
    "ALL BLADES clean + in repair: knives, tomato slicers, potato block",
    "All walls + floors clean (white walls too)",
]


def _load(name: str):
    try:
        return json.loads((DATA / name).read_text(encoding="utf-8"))
    except Exception:
        return None


def _money(v) -> str:
    return f"${v:,.0f}" if isinstance(v, (int, float)) else "—"


def _hhmm(t: str) -> str:
    try:
        return datetime.strptime(t, "%H:%M").strftime("%I:%M").lstrip("0")
    except Exception:
        return t


def _section_yesterday(today: date) -> list[str]:
    y = today - timedelta(days=1)
    out = [f"## 📊 Yesterday ({y.strftime('%a %m/%d')})", ""]
    dn = _load("daily_numbers.json") or {}
    row = next((r for r in dn.get("rows", []) if r.get("date") == y.isoformat() and not r.get("empty")), None)
    # daily_numbers.json is rebuilt at 8 AM, after this brief; its row for yesterday is a mid-day
    # snapshot (cash O/S taken before deposits). Use the overnight Par Brink Sales Summary instead,
    # and never print the mid-day cash O/S as a final number (audit 2026-11-24, 2nd occurrence).
    brink = _load(f"raw/parbrink/2065/{y.isoformat()}/sales_summary.json") or {}
    if brink.get("net_sales") == 0 and not (row and row.get("net_sales")):
        # Closed day (holiday): don't print "$0 · Labor 🟢 0.0%" (audit 2026-11-27).
        out.append("_Store closed. No sales or labor._")
        row = None
    elif (not row or row.get("net_sales") is None) and brink.get("net_sales") is not None:
        lab = brink.get("labor_percent")
        lab_flag = "🟢" if isinstance(lab, (int, float)) and lab <= 20 else "🔴"
        out.append(f"**Sales {_money(brink.get('net_sales'))}** · **Labor {lab_flag} {lab}%** (goal 20%) · "
                   f"Guests {brink.get('guest_count', '—')} · Cash O/S: not final yet, "
                   "**confirm yesterday's deposit is entered in CrunchTime.**")
        row = None
    elif row and row.get("net_sales") is None:
        # Partial row (cash posted, DSR not yet): never print "None%" (audit 2026-11-22).
        os_ = row.get("cash_os")
        os_txt = "" if os_ is None else (" Cash O/S so far: EVEN." if abs(os_) < 1 else f" Cash O/S so far: 🔴 {_money(abs(os_))} OFF.")
        out.append("_Sales/labor for yesterday not posted yet. Check CrunchTime before the lunch rush._" + os_txt)
    elif row:
        lab = row.get("labor_pct")
        lab_flag = "🟢" if isinstance(lab, (int, float)) and lab <= 20 else "🔴"
        os_ = row.get("cash_os")
        os_txt = "EVEN" if not os_ or abs(os_) < 1 else f"🔴 {_money(abs(os_))} OFF"
        out.append(f"**Sales {_money(row.get('net_sales'))}** · **Labor {lab_flag} {lab}%** (goal 20%) · "
                   f"Guests {row.get('guests', '—')} · Cash O/S {os_txt}")
    else:
        out.append("_Sales/labor for yesterday not posted yet._")
    out.append("")

    ar = _load("active_roster.json") or {}
    crew = ar.get("yesterday") if ar.get("yesterday_date") == y.isoformat() else None
    if crew:
        mgr = [c for c in crew if "leader" in c["position"].lower() or "manager" in c["position"].lower()]
        rest = [c for c in crew if c not in mgr]
        fmt = lambda c: f"{c['name']} ({_hhmm(c['shifts'][0].split('-')[0])}–{_hhmm(c['shifts'][-1].split('-')[-1])}, {c['hours']:.1f}h)"
        out.append(f"**Managers:** " + "; ".join(fmt(c) for c in mgr))
        out.append("")
        out.append(f"**Crew:** " + "; ".join(fmt(c) for c in rest))
        out.append("")
        # Punch problems: overlapping punches (double clock-in), >10h days, missing clock-out.
        flags = []
        for c in crew:
            spans = []
            for s in c["shifts"]:
                a, _, b = s.partition("-")
                spans.append((a, b))
            spans.sort()
            for (a1, b1), (a2, b2) in zip(spans, spans[1:]):
                if a2 < b1:
                    flags.append(f"**{c['name']}** double clock-in ({a1}–{b1} and {a2}–{b2}): fix in CrunchTime")
                    break
            if any(b in ("on", "?") for _, b in spans):
                flags.append(f"**{c['name']}** missing clock-out")
            if c["hours"] > 10:
                flags.append(f"**{c['name']}** worked {c['hours']:.1f}h: check breaks / overtime")
        if flags:
            out.append("⚠️ **Fix these punches:** " + " · ".join(flags))
            out.append("")
    else:
        out.append("_Crew punches for yesterday not pulled yet._")
        out.append("")
    return out


def _section_today_schedule(today: date) -> list[str]:
    files = sorted((DATA / "raw" / "parbrink" / "2065").glob("*/weekly_schedule.json"))
    days = []
    for f in reversed(files):
        try:
            days.append(json.loads(f.read_text(encoding="utf-8")).get("schedule", {}).get(today.isoformat()))
        except Exception:
            pass
    # Teamworx roster scrape overwrites the Par Brink-parsed weekly_schedule.json in the same
    # folder with a 1-day file, so fall back to the Weekly Labor Schedule PDFs (audit 2026-11-25).
    try:
        import parbrink_parse_weekly_schedule as P
        pdfs = sorted((DATA / "raw" / "parbrink" / "2065").glob("*/Weekly Labor Schedule.pdf"),
                      key=lambda p: p.stat().st_mtime)
        for pdf in reversed(pdfs[-3:]):
            pages = P.extract_pages(pdf)
            rdt = P.parse_report_date("\n".join(pages))
            if not rdt:
                continue
            idx = (today - (rdt.date() - timedelta(days=rdt.weekday()))).days
            if not 0 <= idx < 7:
                continue
            shifts, totals = [], {}
            for pg in pages:
                by_day, tot = P.parse_shifts_from_page(pg, rdt.weekday())
                shifts += by_day.get(P.DAY_NAMES[idx], [])
                totals = totals or tot
            # The PDF parser tags everyone "Crew"; take leads from the active roster.
            mgrs = {f"{e['name'].split()[0]} {e['name'].split()[-1][0]}." for e in
                    (_load("active_roster.json") or {}).get("employees", []) if e.get("role") == "Manager"}
            for s in shifts:
                if s["name"] in mgrs or s["name"].startswith("Robert C"):
                    s["role"] = "Shift Lead"
            days.append({"shifts": shifts, "scheduled_hours": totals.get(f"_idx_{idx}", "—")})
            break
    except Exception:
        pass
    for day in days:
        if day and day.get("shifts"):
            shifts = sorted(day["shifts"], key=lambda s: datetime.strptime(s["start"], "%I:%M %p"))
            lead = [s for s in shifts if "lead" in s["role"].lower() or "manager" in s["role"].lower()]
            crew = [s for s in shifts if s not in lead]
            t_ = lambda x: x.replace(":00", "").replace(" AM", "a").replace(" PM", "p").lstrip("0")
            f_ = lambda s: f"{s['name']} {t_(s['start'])}–{t_(s['end'])}"
            return [f"## 👥 Today's Schedule ({day.get('scheduled_hours', '—')} hrs)", "",
                    "**Leads:** " + "; ".join(f_(s) for s in lead), "",
                    "**Crew:** " + "; ".join(f_(s) for s in crew), ""]
    return ["## 👥 Today's Schedule", "", "_This week's schedule isn't loaded. Check Teamworx._", ""]


def _section_cash(today: date) -> list[str]:
    out = ["## 💰 Deposits & Safe", ""]
    out.append("Banks: **Safe $700 · Drawer 1 $200 · Drawer 2 $200**. Count at open + close, deposit nightly, "
               f"log it on the [Safe & Drawer page]({SITE}/safe_drawer.html), enter it in CrunchTime.")
    log = _load("safe_drawer_log.json") or []
    y = (today - timedelta(days=1)).isoformat()
    ent = next((e for e in reversed(log) if e.get("date") == y), None)
    if ent:
        safe = ent.get("safe_close") or ent.get("safe_open")
        out.append(f"- Yesterday's counts logged by **{ent.get('mgr', '?')}**. Safe {_money(safe)}"
                   + ("" if safe in (700, None) else " 🔴 (should be $700)")
                   + (f". Note: {ent['notes']}" if ent.get("notes") else ""))
    elif (_load(f"raw/parbrink/2065/{y}/sales_summary.json") or {}).get("net_sales") == 0:
        pass  # store closed yesterday (holiday): no counts expected (audit 2026-11-27)
    else:
        out.append(f"- 🔴 **No counts logged for {y}.** Closing manager: log them today.")
    hist = _load("cash_overshort_history.json") or []
    # Prefer newer full-day recaptures (5 AM capture can predate late deposit
    # entry -- 11/20 read $646.86 over, later $0.00). 2026-11-23 audit.
    _ss = {r.get("business_date"): r for r in (_load("ct_sales_summary_history.json") or [])
           if (r.get("captured_at") or "")[:10] > (r.get("business_date") or "")}
    for h in hist:
        s = _ss.get(h.get("business_date"))
        if s and (s.get("captured_at") or "") > (h.get("captured_at") or "") \
                and s.get("over_short") is not None:
            h["over_short"] = s["over_short"]
    # Closed days (net sales $0) can't be cash-off: a late 11/27 capture stamped today's
    # running total onto closed Thanksgiving 11/26 (audit 2026-11-28).
    _closed = {r.get("date") for r in (_load("daily_numbers.json") or {}).get("rows", [])
               if r.get("net_sales") == 0}
    # Yesterday's capture is pre-deposit at brief time (12/19 read $896 off while the
    # Yesterday line said "not final yet"); the Yesterday section owns it (audit 2026-12-20).
    misses = [h for h in hist[-7:] if abs(h.get("over_short") or 0) >= 1
              and h.get("business_date") not in _closed and h.get("business_date") != y]
    if misses:
        out.append("- 🔴 Cash off in the last 7 days: " + ", ".join(
            f"{h['business_date'][5:]} {_money(abs(h['over_short']))} off"
            for h in misses) + ". Recount, find it, log it.")
    out.append("")
    return out


def _section_shops() -> list[str]:
    sp = _load("shop_performance.json") or {}
    out = ["## 🛒 Secret Shops", ""]
    ls = (sp.get("latest_shops") or [None])[0]
    if ls:
        # 1st of the month: no shops yet -> never print "None%" (audit 2026-12-01).
        _mo = sp.get("store_avg_month")
        _mo_txt = f"Month avg **{_mo}%** ({sp.get('shop_count_month', 0)})" if _mo is not None \
            else "Month avg: no shops yet this month"
        out.append(f"Latest: **{ls['date'][5:]} {ls['meal_period']} — {ls['score']:.0f}%** · {_mo_txt} · "
                   f"YTD **{sp.get('store_avg_ytd', '—')}%**")
        # Every shop lists who was on shift, any score (shop-names-in-brief rule; audit 2026-11-26).
        names = [(o.get("name") if isinstance(o, dict) else o) for o in ls.get("on_shift") or []]
        names = [n for n in names if n]
        if not names:
            for rec in (_load("raw/marketforce/2065/shop_onshift_2026.json") or {}).values():
                if rec.get("date") == ls.get("date") and rec.get("meal_period") == ls.get("meal_period"):
                    names = [n for n in ((o.get("name") if isinstance(o, dict) else o) for o in rec.get("on_shift") or []) if n]
        names = ["Bobby Cline" if n == "Robert Cline" else n for n in names]
        out.append("On shift: " + (", ".join(names) if names else
                                   "NAMES UNAVAILABLE — pull from CrunchTime Employee Time Detail"))
        out.append("")
    mg = [m for m in sp.get("managers", []) if m.get("ytd_n")]
    if mg:
        out.append("**Managers (month / YTD):** " + " · ".join(
            f"{m['name'].split()[0]} {('%.0f%%' % m['month_avg']) if m.get('month_avg') is not None else '—'} / {m['ytd_avg']:.0f}%"
            for m in sorted(mg, key=lambda m: -(m.get("ytd_avg") or 0))))
        out.append("")
    out.append("**Focus:** 4 of 6 shops are at DINNER. Tickets under 6 minutes. Offer fries, a drink AND a shake to every guest. "
               "Greet at the door, thank them on the way out.")
    out.append("")
    return out


def _section_steritech(today: date) -> list[str]:
    n = len(STERITECH_WALK)
    start = (today.toordinal() * 4) % n
    picks = [STERITECH_WALK[(start + i) % n] for i in range(4)]
    out = ["## 🧼 Steritech: Today's Walk Focus", "",
           "Do the full 21-point **Morning Manager Walk** before doors open. Today, double-check these 4:", ""]
    out += [f"- ☐ {p}" for p in picks]
    out += ["", f"[Full 21-point checklist (print)]({SITE}/Steritech-Morning-Manager-Walk.pdf) · "
                "Lids on mushrooms, onions + lettuce · Bread bags dated in 2 spots · No standing water at close", ""]
    return out


PILLARS = [
    "💰 **COGS:** portion fries + toppings, every employee meal rung in",
    "🔍 **Shops:** greet, upsell, tickets under 6 minutes, meat on early",
    "🧼 **Steritech:** walk signed before doors, cleaning items assigned",
    "⏱️ **Labor:** check hourly, cut on a lull (never the close), 30-minute breaks",
]


def _section_new_hires(today: date) -> list[str]:
    hires = _load("employee_hire_dates.json") or {}
    fgu = _load("fgu_training.json") or {}
    rates = {(l.get("full_name") or l.get("name")): l.get("completion_rate") for l in fgu.get("learners", [])}
    ar = _load("active_roster.json") or {}
    team = {e["name"].split()[0].lower() + " " + e["name"].split()[-1].lower() for e in ar.get("employees", [])}
    try:
        src = (REPO / "scripts" / "build_employee_directory.py").read_text(encoding="utf-8")
        for n in re.findall(r'\("([^"]+)",\s*"[^"]*",\s*"Starting"\)', src):
            team.add(n.split()[0].lower() + " " + n.split()[-1].lower())
    except Exception:
        pass
    rows = []
    for name, d in hires.items():
        if name.startswith("_") or len(name.split()) < 2:
            continue
        if team and (name.split()[0].lower() + " " + name.split()[-1].lower()) not in team:
            continue  # hired on paper but never worked / not on the team
        try:
            hd = date.fromisoformat(d)
        except Exception:
            continue
        age = (today - hd).days
        if age < 0 or age > 45:
            continue
        due = hd + timedelta(days=30)
        first = name.split()[0].lower()
        rate = next((v for k, v in rates.items() if k and k.split()[0].lower() == first), None)
        status = f"FGU {rate}%" if rate is not None else "NOT on our FGU roster yet (get them added)"
        flag = "🔴" if (due - today).days < 0 and (rate or 0) < 100 else ("🟡" if (due - today).days <= 7 else "")
        rows.append(f"- {flag} **{name}**: hired {hd.strftime('%m/%d')}, {status}, training due {due.strftime('%m/%d')}".replace("-  **", "- **"))
    out = ["## 🎓 New Hires: Training", ""]
    out += rows or ["- No one in their first 45 days."]
    out += ["", "_Pair new crew with a strong partner on the board. FGU videos on a tablet during prep._", ""]
    return out


def _section_coming_up(today: date) -> list[str]:
    try:
        txt = (DATA / "brief_coming_up.md").read_text(encoding="utf-8").strip()
    except Exception:
        txt = ""
    return (["## 📅 Coming Up", "", txt, ""] if txt else [])


def _section_action(categorized: dict) -> list[str]:
    items = []
    for em in categorized.get("New Hire / Onboarding", []):
        items.append(f"🚨 **New hire / HR:** {em.get('subject', '')}")
    for label, who in (("Director's Corner", "Brad"), ("District Manager — Jeff Reiss", "Jeff"),
                       ("District Manager", "Andrew"), ("Crystal Hess (DM)", "Crystal")):
        for em in categorized.get(label, []):
            # Skip reply-all banter with no subject (e.g. "Re: :" games chatter) — audit 2026-11-25.
            if not re.sub(r"\b(re|fw|fwd)\b|[:\s]", "", em.get("subject", ""), flags=re.I):
                continue
            body = re.sub(r"\s+", " ", em.get("body", "")).strip()
            body = re.split(r"(Brad Davis|Jeff Reiss|Andrew Campbell|Crystal Hess) ", body)[0]
            body = re.sub(r"\[(image|cid:)[^\]]*\]", "", body).strip()
            # Picture-only emails render as "[original-<guid>.jpeg]" (Brad's KPIs, audit 2026-12-10).
            body = re.sub(r"\[[^\]]*\.(jpe?g|png|gif)\]", "", body, flags=re.I).strip()
            # Teams invites dumped the join link + passcode boilerplate (audit 2026-12-11).
            if re.search(r"Microsoft Teams meeting", body):
                body = "Teams meeting invite. Check the fg2065 calendar for the date and time, and join from the invite."
            # Another store's Steritech score to All Markets is a shout-out, not our action (audit 2026-12-11).
            if re.search(r"steritech", em.get("subject", ""), flags=re.I) and re.search(r"\b(?!2065)\d{3,4}\b", em.get("subject", "")):
                continue
            if not body:
                body = ("sent as a picture only. Open the email in fg2065 and read it (post KPI rankings in the office)."
                        if re.search(r"kpi", em.get("subject", ""), flags=re.I)
                        else "sent as a picture only. Open the email in fg2065 and read it.")
            # Directives (checklists) must come through whole — Brad's Thanksgiving list was
            # cut at 220 chars (audit 2026-11-25).
            # Jeff's 11/27 site-visit report (~3k chars) was cut mid-sentence at 2000 (audit 2026-11-28).
            # Jeff's 12/10-11 report (~5.5k) lost its Key Priorities at 4000 (audit 2026-12-12).
            items.append(f"**{who} — {em.get('subject', '')}:** {body[:7000]}{'…' if len(body) > 7000 else ''}")
    # HR (Jeni Moffatt / payroll / onboarding) lands in "Estep Corporate / Admin" — deadlines
    # like open enrollment were being dropped from the short brief (audit 2026-11-24).
    for em in categorized.get("Estep Corporate / Admin", []):
        who = (em.get("sender") or em.get("from") or "").lower()
        # Payroll (v.barkhimer) pay-card requests were dropped (audit 2026-11-28).
        if not re.search(r"jmoffatt|hrassistant|onboarding|payroll|barkhimer|pay card",
                         who + " " + em.get("subject", "").lower()):
            continue
        body = re.sub(r"\s+", " ", em.get("body") or em.get("snippet") or "").strip()
        body = re.split(r"\b(Thanks,|Thank you,|Thank You,|From: |HR Generalist)", body)[0].strip()
        body = re.sub(r"\[(image|cid:)[^\]]*\]", "", body).strip()
        # Jeni re-sends the same reminder to each store group: list it once (audit 2026-12-01).
        if any(body[:200] and body[:200] in i for i in items):
            continue
        items.append(f"🧑‍💼 **HR — {em.get('subject', '')}:** {body[:400]}{'…' if len(body) > 400 else ''}")
    for em in categorized.get("Finance / Deposits", []):
        items.append(f"💵 **Deposits:** {em.get('subject', '')}")
    # Corporate "ALERT:" blasts (gift card pause 12/11) were dropped from the short brief (audit 2026-12-11).
    for em in categorized.get("Corporate Announcements", []):
        subj = em.get("subject", "")
        if not re.search(r"^\s*alert\b|action required|urgent", subj, flags=re.I):
            continue
        body = re.sub(r"\s+", " ", em.get("body") or em.get("snippet") or "").strip()
        body = re.split(r"_{5,}|Confidential:", body)[0]
        body = re.sub(r"This message was sent to .*?members\.\s*", "", body)
        body = re.sub(r"<mailto:[^>]*>", "", body).strip()
        items.append(f"📣 **Corporate — {subj}:** {body[:1200]}{'…' if len(body) > 1200 else ''}")
    for em in categorized.get("Secret Shop", []):
        # Corporate weekly "Secret Shopper Winners" award blast is not a store action (audit 2026-12-01).
        # Marketforce "Scheduled Report" CSV links carry nothing for managers (audit 2026-12-11).
        if re.search(r"secret shopper winners|scheduled report", em.get("subject", "").lower()):
            continue
        subj = em.get("subject", "")
        # Office (secretshop@) asks for names for payout: subject alone told managers nothing (audit 2026-12-10).
        m = re.match(r"\s*(?:re:\s*)?secret shop,?\s*(\d{1,2})/(\d{1,2})\s*(\w+)?", subj, flags=re.I)
        if m:
            today_ = date.today()
            mo, dy = int(m.group(1)), int(m.group(2))
            iso = f"{today_.year - (1 if mo > today_.month else 0)}-{mo:02d}-{dy:02d}"
            names = []
            try:
                onshift = json.loads((DATA / "raw/marketforce/2065/shop_onshift_2026.json").read_text(encoding="utf-8"))
                for shop in onshift.values():
                    if shop.get("date") == iso and (not m.group(3) or (shop.get("meal_period") or "").lower() == m.group(3).lower()):
                        names = [p["name"] for p in shop.get("on_shift", [])]
            except Exception:
                pass
            items.append(f"🛒 **Office needs names for the {mo}/{dy} {m.group(3) or ''} shop** (reply to secretshop@estep-co.com today or the payout is held): "
                         + (", ".join(names) if names else "pull the on-shift list from CrunchTime Employee Time Detail."))
            continue
        # Marketforce L1–L4 guest-complaint cases showed the subject only (audit 2026-12-15).
        cbody = re.sub(r"\s+", " ", em.get("body") or em.get("snippet") or "").strip()
        cm = re.search(r"Report #:\s*(\w+).*?Comments:\s*(.*?)(?:Notification Recipients|Do not reply|$)", cbody)
        if cm:
            txt = cm.group(2).strip()
            items.append(f"🛒 **Guest complaint — {subj}** (case #{cm.group(1)}: open it in KnowledgeForce, call the guest, close it): "
                         f"{txt[:600]}{'…' if len(txt) > 600 else ''}")
            continue
        items.append(f"🛒 {subj}")
    # FoodLogiQ / Steritech land in other categories; managers must see them (audit 2026-11-22).
    for cat, ems in categorized.items():
        if cat.startswith("_"):
            continue
        for em in ems:
            who = (em.get("from") or em.get("sender") or "").lower()
            subj = em.get("subject", "")
            # Another store's Steritech thread (e.g. "Steritech 1959 Lafayette") is not ours (audit 2026-12-11).
            if re.search(r"\b(?!2065)\d{3,4}\b", subj) and "steritech" in subj.lower() and "steritech" not in who:
                continue
            if re.search(r"foodlogiq|steritech", who + " " + subj.lower()):
                inc = re.search(r"#\s?\d{2}-\d{4,6}", em.get("body", "") + " " + subj)
                items.append(f"🧾 **{'FoodLogiQ' if 'foodlogiq' in who + subj.lower() else 'Steritech'}"
                             f"{' ' + inc.group(0).replace(' ', '') if inc else ''}:** {subj[:140]}. "
                             + ("Closed, no action needed." if re.search(r"resolved|closed", subj.lower())
                                # Self-assessment is a finished score, not a request (audit 2026-11-28).
                                else "Done. Pull the report and fix the non-critical items it found."
                                if "self assessment" in subj.lower()
                                else "Log in and answer it today so it doesn't close against us."))
    if not items:
        return []
    return ["## ✅ Action Needed Today", ""] + [f"- {i}" for i in items] + [""]


def build_short_brief(categorized: dict, today: date) -> str:
    L = [f"# Daily Brief — {today.strftime('%A %m/%d')}", "",
         f"Short version. The full brief comes Monday. [Live dashboard]({SITE}/dashboard.html)", "", "---", ""]
    try:
        standing = (DATA / "brief_standing_orders.md").read_text(encoding="utf-8").strip()
    except Exception:
        standing = ""
    for part in (_section_action(categorized), [standing, ""] if standing else [], _section_yesterday(today), _section_today_schedule(today),
                 _section_cash(today), _section_shops(), _section_steritech(today),
                 ["## 🏛️ The Four Pillars", ""] + [f"- {p}" for p in PILLARS] + [""],
                 _section_new_hires(today), _section_coming_up(today)):
        if part:
            L += part + ["---", ""]
    L += ["**Manager on duty (sign):** ____________________   **Crew initials:** [  ] [  ] [  ] [  ] [  ]"]
    return "\n".join(L)
