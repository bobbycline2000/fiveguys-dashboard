#!/usr/bin/env python3
"""
Monday PLAN OF ACTION for red synopsis items: Jeff Reiss email + Teamworx post.

Bobby, 2026-12-30: every red item on the synopsis needs a plan of action each week,
sent to Jeff and to the shift leaders in Teamworx, Monday morning AFTER the synopsis.

    python scraper/build_synopsis_poa.py 01/03/2027                      # build + print, sends nothing
    python scraper/build_synopsis_poa.py 01/03/2027 --values vals.json   # synopsis was filled in Chrome
    python scraper/build_synopsis_poa.py 01/03/2027 --send-jeff          # email Jeff (Outlook REST)
    python scraper/build_synopsis_poa.py 01/03/2027 --mark teamworx      # log a send made in the browser

What counts as red = fill_synopsis_action_plan.red_items (one source of truth).
Values come from data/synopsis_action_plan_history.json (saved by
fill_synopsis_action_plan.py --write) or from --values, shaped:
    {"values": {"9": 26150.05, "12": 0.2576, ...FG2065 rows 8-39...},
     "ot": [["First Last", 2.5]], "top_items": ["Shake Mix"], "missed": ["Greeting"]}
Only "values" is required. Percents are decimals, as the sheet stores them.

The Teamworx post never shows labor numbers, sales, or who had overtime: hourly % next to
all-in % would let a reader work out the GM salary. Jeff's email has the full numbers.
"""
from __future__ import annotations

import argparse
import datetime as dt
import html
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scraper"))
import fill_synopsis_action_plan as AP  # noqa: E402

HIST = AP.HIST
JEFF = "jreiss@estep-co.com"
OUT = Path.home() / "OneDrive" / "BobbyWorkspace" / "_drafts"
TW_LIMIT = 4000
AUDIT_ROWS = {26, 27}       # Steritech / criticals: blank unless there was an audit

# key, synopsis rows, title EN, title ES, plan for Jeff, shift-leader steps EN, ES
PLANS = [
    ("food", {12, 13, 14, 17}, "Food cost and supplies", "Costo de comida y suministros",
     "Shift leaders check portions and log waste every shift. Big Six recount Thursday, and any count that looks "
     "off gets recounted before it is posted. Every truck is checked against the invoice.",
     ["Check portions every shift and log all waste.", "Recount the Big Six on Thursday. If a count looks off, count it again.",
      "Check every truck against the invoice before you sign."],
     ["Revisen las porciones en cada turno y anoten todo el desperdicio.",
      "Vuelvan a contar los Big Six el jueves. Si un conteo se ve mal, cuenten otra vez.",
      "Comparen cada entrega con la factura antes de firmar."]),
    ("labor", {16, 19, 22}, "Labor", "Costo laboral",
     "Schedule is built to the sales forecast. Shift leaders make early cuts when sales run slow, and I check labor "
     "against sales every day.",
     ["Check sales against labor during your shift and send people home early when it is slow.",
      "No early clock-ins and no staying late without my OK."],
     ["Comparen las ventas con la labor durante su turno y manden gente a casa temprano cuando esté lento.",
      "Nadie marca entrada temprano ni se queda tarde sin mi aprobación."]),
    ("ot", {21}, "Overtime", "Horas extra",
     "Anyone who hit overtime is scheduled at 38 hours or less. I check hours Thursday and adjust the weekend. Target is zero.",
     ["Goal is zero overtime. Check hours on Thursday.", "Tell me before anyone gets close to 40 hours."],
     ["La meta es cero horas extra. Revisen las horas el jueves.", "Avísenme antes de que alguien se acerque a 40 horas."]),
    ("safety", {26, 27}, "Steritech", "Steritech",
     "Each audit finding is fixed and rechecked on the daily manager walk.",
     ["Fix every audit finding and recheck it on your walk each day."],
     ["Corrijan cada punto de la auditoría y revísenlo en su recorrido todos los días."]),
    ("cm", {28, 29, 30}, "ComplianceMate", "ComplianceMate",
     "The shift leader on duty closes every list before leaving. I review the prior day each morning.",
     ["Finish every ComplianceMate list, including temps and shake checks, before you leave."],
     ["Terminen todas las listas de ComplianceMate, con temperaturas y revisión de malteadas, antes de irse."]),
    ("lists", {31, 32}, "AM / PM and midshift checklists", "Listas AM / PM y de medio turno",
     "Opener finishes AM before the doors open, midshift is done at shift change, and the closer finishes PM. I verify daily.",
     ["AM list done before doors open, midshift at shift change, PM done by the closer."],
     ["Lista AM antes de abrir, medio turno en el cambio de turno, y PM la termina quien cierra."]),
    ("shops", {34, 35}, "Secret shops", "Compras secretas",
     "Missed points are covered in every pre-shift huddle this week, and shift leaders coach them on the floor.",
     ["Cover the missed shop points in every pre-shift huddle.", "Coach it on the floor, in the moment."],
     ["Repasen los puntos perdidos en cada reunión antes del turno.", "Corrijan en el momento, en el piso."]),
    ("prevq", {36}, "Secret shops, last quarter", "Compras secretas, trimestre pasado",
     "That quarter is closed and cannot change. The plan is to keep this quarter at 87% or better.",
     ["Last quarter is closed. Every shop this quarter needs to be 87% or better."],
     ["El trimestre pasado ya cerró. Cada compra de este trimestre debe ser 87% o más."]),
    ("fgu", {38}, "Five Guys University", "Five Guys University",
     "Overdue courses are assigned time on shift this week, and I follow up until overdue is zero.",
     ["Give anyone with overdue courses time to finish them this week."],
     ["Den tiempo esta semana a quien tenga cursos atrasados para terminarlos."]),
    ("csp", {39}, "Guest complaints (CSP)", "Quejas de clientes (CSP)",
     "I review each complaint with the shift leader who was on duty and coach the cause.",
     ["Fix guest problems before the guest leaves, and tell me the same day."],
     ["Resuelvan los problemas antes de que el cliente se vaya y avísenme el mismo día."]),
]
MES = "enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre".split()
HIDE_NUMBERS = {"labor", "ot"}
METRIC_ES = {"COGS %": "COGS %", "Variances": "Variaciones", "Supplies": "Suministros", "QTD COGS": "COGS del trimestre",
             "Steritech": "Steritech", "Criticals": "Críticos", "Cmate completion": "Cmate completado",
             "Short completions": "Listas incompletas", "Milkshake pics": "Fotos de malteadas",
             "Midshift Checklist": "Lista de medio turno", "AM / PM Checklist": "Lista AM / PM",
             "Shops — current week": "Compras, esta semana", "Shops QTD": "Compras, este trimestre",
             "Shops previous Q": "Compras, trimestre pasado", "FGU Overdue Rate": "Cursos atrasados", "CSP": "Quejas"}


def weeks_red(hist, sun, label):
    """Consecutive weeks (this one included) the item has been red."""
    n, d = 1, sun - dt.timedelta(7)
    while label in (hist.get(d.isoformat()) or {}).get("red", []):
        n, d = n + 1, d - dt.timedelta(7)
    return n


def groups(reds):
    by_row = {r[0]: r for r in reds}
    out = [(p, [by_row[r] for r in sorted(p[1]) if r in by_row]) for p in PLANS]
    out = [(p, items) for p, items in out if items]
    left = set(by_row) - {r[0] for _, items in out for r in items}
    if left:
        sys.exit(f"No plan written for red synopsis rows {sorted(left)}. Add them to PLANS.")
    return out


def detail_for(key, items, src):
    v, bits = src["values"], []
    if key == "food" and src.get("top_items"):
        bits.append("Top items over: " + ", ".join(src["top_items"]) + ".")
    net, allin = AP.num(v.get(9)), AP.num(v.get(22))
    if key == "labor" and net and allin and allin > 0.24:
        gap = (allin - 0.24) * net
        bits.append(f"All-in gap last week was about ${gap:,.0f}, or roughly {gap / 14:.0f} crew hours.")
    if key == "ot" and src.get("ot"):
        bits.append("Who: " + ", ".join(f"{n} {h:.2f}" for n, h in src["ot"]) + ".")
    if key == "shops" and src.get("missed"):
        bits.append("Missed: " + "; ".join(src["missed"]) + ".")
    return " ".join(bits)


def jeff_email(sun, grp, src, hist):
    e, d = html.escape, AP.SYN.f
    due = {"food": d(sun + dt.timedelta(7)), "ot": d(sun + dt.timedelta(4))}
    cell = "padding:8px 10px;border:1px solid #ddd;vertical-align:top"
    rows = ""
    for p, items in grp:
        res = "<br>".join(f"{e(l)}: <b>{e(x)}</b> (goal {e(t)})"
                          + (f", {w} weeks in a row" if (w := weeks_red(hist, sun, l)) > 1 else "")
                          for _, l, x, t in items)
        extra = detail_for(p[0], items, src)
        rows += (f"<tr><td style='{cell}'><b>{e(p[2])}</b></td><td style='{cell}'>{res}</td>"
                 f"<td style='{cell}'>{e(p[4])}{' ' + e(extra) if extra else ''}</td>"
                 f"<td style='{cell}'>{due.get(p[0], d(sun + dt.timedelta(7)))}</td></tr>")
    th = "padding:8px 10px;text-align:left"
    n = sum(len(i) for _, i in grp)
    body = f"""<div style="font-family:Arial,Helvetica,sans-serif;font-size:14px;color:#222">
<div style="background:#DA291C;color:#fff;padding:10px 14px;font-weight:bold">KY-2065 Dixie Highway: Plan of Action, week ending {d(sun)}</div>
<p>Jeff,</p>
<p>Here is my plan for the {n} item{'s' if n != 1 else ''} in red on this week's synopsis. I'm going over it with my shift leaders in person and by group text,
and the full version is on the 2065 Dixie Hwy tab of your action plan sheet.</p>
<table style="border-collapse:collapse;font-size:13px">
<tr style="background:#002855;color:#fff"><th style="{th}">Area</th><th style="{th}">Result</th><th style="{th}">Plan</th><th style="{th}">Due</th></tr>
{rows}</table>
<p>I own each of these. Anything still red next Monday carries over with an updated plan.</p>
<p>Bobby Cline<br>GM, Five Guys 2065 Dixie Highway</p></div>"""
    return f"2065 Plan of Action: red synopsis items, WE {sun:%m/%d}", body


def teamworx_posts(sun, grp, src):
    def side(es):
        out = []
        for i, (p, items) in enumerate(grp, 1):
            head = f"{i}. {p[3] if es else p[2]}"
            if p[0] in HIDE_NUMBERS:
                head += ": arriba de la meta" if es else ": over goal"
            else:
                head += ": " + ", ".join(
                    f"{METRIC_ES[l] if es else l.replace(' —', ',')} {x} ({'meta' if es else 'goal'} {t.replace(' or better', ' o mejor').replace('ZERO', '0') if es else t.replace('ZERO', '0')})"
                    for _, l, x, t in items)
            steps = list(p[6] if es else p[5])
            if p[0] == "food" and src.get("top_items"):
                steps.insert(0, ("Enfoque: " if es else "Focus on: ") + ", ".join(src["top_items"]) + ".")
            if p[0] == "shops" and src.get("missed"):
                steps.insert(0, ("Puntos perdidos: " if es else "Missed: ") + "; ".join(src["missed_es" if es and src.get("missed_es") else "missed"]) + ".")
            out.append(head + "\n" + "\n".join("- " + s for s in steps))
        if es:
            return (f"Líderes de turno: esto salió en rojo en el reporte de la semana que terminó el {sun.day} de {MES[sun.month - 1]}, "
                    "y este es nuestro plan.\n\n" + "\n\n".join(out) +
                    "\n\nLéanlo antes de su próximo turno. Lo repaso con ustedes en persona cuando trabajemos juntos, y pueden hacer preguntas en el grupo de texto.\n\n- Bobby")
        return (f"Shift leaders: these came up red on our synopsis for the week ending {sun.month}/{sun.day}, and this is our plan.\n\n"
                + "\n\n".join(out) +
                "\n\nRead this before your next shift. I'll go over it with you in person when we work together, and you can ask questions in the group text.\n\n- Bobby")
    en, es = side(False), side(True)
    both = en + "\n\n---\n\n" + es
    if len(both) <= TW_LIMIT:
        return [{"subject": "Our Plan This Week / Plan de la semana", "message": both}]
    return [{"subject": "Our Plan This Week - Shift Leaders", "message": en},
            {"subject": "Plan de la semana - Líderes de turno", "message": es}]


def load_source(hist, sun, values_file):
    if values_file:
        src = json.loads(Path(values_file).read_text(encoding="utf-8"))
    else:
        src = hist.get(sun.isoformat()) or {}
    if not src.get("values"):
        sys.exit(f"No synopsis values saved for {sun}. Fill the synopsis first, or pass --values.")
    src["values"] = {int(k): v for k, v in src["values"].items()}
    if not src.get("top_items"):
        p = ROOT / "data" / "food_cost_plan.json"
        d = json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}
        if d.get("variance_week_end") == sun.isoformat():   # never use another week's items
            src["top_items"] = [i["name"] for i in d.get("items", [])[:3]]
    return src


def save_sent(hist, sun, what):
    hist.setdefault(sun.isoformat(), {}).setdefault("sent", {})[what] = dt.datetime.now().isoformat(timespec="minutes")
    HIST.write_text(json.dumps(hist, indent=1), encoding="utf-8")


def send_jeff(subject, body):
    import requests
    import send_tip_email as M
    r = requests.post("https://outlook.office.com/api/v2.0/me/sendmail",
                      headers={"Authorization": f"Bearer {M.get_token()}", "Content-Type": "application/json"},
                      json={"Message": {"Subject": subject, "Body": {"ContentType": "HTML", "Content": body},
                                        "ToRecipients": [{"EmailAddress": {"Address": JEFF}}]},
                            "SaveToSentItems": True}, timeout=60)
    r.raise_for_status()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("week_ending", help="Sunday MM/DD/YYYY")
    ap.add_argument("--values", help="JSON of synopsis values when the fill was done in the browser")
    ap.add_argument("--out", type=Path, default=OUT)
    ap.add_argument("--send-jeff", action="store_true")
    ap.add_argument("--mark", choices=["jeff", "teamworx"], help="record a send made in the browser")
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    sun = dt.datetime.strptime(a.week_ending, "%m/%d/%Y").date()
    if sun.weekday() != 6:
        sys.exit(f"{sun} is not a Sunday")
    hist = json.loads(HIST.read_text(encoding="utf-8")) if HIST.exists() else {}
    sent = (hist.get(sun.isoformat()) or {}).get("sent", {})
    if a.mark:
        save_sent(hist, sun, a.mark)
        print(f"Logged: {a.mark} sent for WE {sun}")
        return 0

    src = load_source(hist, sun, a.values)
    v = src["values"]
    checked = {r for p in PLANS for r in p[1]} - AUDIT_ROWS
    blank = sorted(r for r in checked if AP.num(v.get(r)) is None)
    reds = AP.red_items(v)
    print("RED:", "; ".join(f"{l} {x} vs {t}" for _, l, x, t in reds) or "none")
    if blank:
        print(f"BLANK synopsis rows, cannot tell if red: {blank}")
    if sent:
        print("ALREADY SENT:", sent)
    if not reds:
        print("Nothing red in the filled rows, but rows are blank: finish the synopsis first." if blank
              else "Nothing red: no plan to send.")
        return 2 if blank else 0
    grp = groups(reds)
    subject, body = jeff_email(sun, grp, src, hist)
    posts = teamworx_posts(sun, grp, src)
    a.out.mkdir(parents=True, exist_ok=True)
    mail_f, tw_f = a.out / f"poa-jeff-{sun}.html", a.out / f"poa-teamworx-{sun}.json"
    mail_f.write_text(f"<!doctype html><meta charset='utf-8'><title>{html.escape(subject)}</title>\n{body}", encoding="utf-8")
    tw_f.write_text(json.dumps({"send_to": ["Shift Leader-Hourly"], "posts": posts}, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"\nJEFF: {subject}\n  {mail_f}\nTEAMWORX: {tw_f}")
    for p in posts:
        print(f"\n[{p['subject']}] {len(p['message'])} chars\n{p['message']}")
    if a.send_jeff:
        if blank:
            sys.exit("NOT SENT: fill the blank synopsis rows first.")
        if "jeff" in sent:
            sys.exit(f"NOT SENT: Jeff already got this week's plan at {sent['jeff']}.")
        send_jeff(subject, body)
        save_sent(hist, sun, "jeff")
        print(f"\nSENT to {JEFF}")
    return 2 if blank else 0


if __name__ == "__main__":
    sys.exit(main())
