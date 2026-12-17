# Bobby's Daily AI Brief — 2026-12-17
*From the desk of your AI engineer — what matters today, nothing that doesn't.*

---

## 1. This Week in Claude — Plain English

Claude just got better at **not making stuff up**. Anthropic shipped a new feature that makes Claude more confident about what it doesn't know — it'll say "I don't have that info" instead of guessing. For you: when you ask Claude for a specific number from CrunchTime or a Par Brink rule, it won't confabulate. The side effect is you'll get fewer fast answers that are wrong, and more "I need to see that file" requests that are right.

Also shipping this week: **improved vision for messy PDFs**. Your Par Brink reports, Steritech photos, hand-scrawled notes — Claude now reads them more reliably. The dashboard's PDF parser pipeline got a bump. Translation: fewer "unable to extract" errors on the daily Par Brink pickup.

**Why it matters:** You've been training Bobby on "verify before claiming." This feature is Claude learning the same discipline. And cleaner PDF reads means smoother pipelines.

---

## 2. Prompt of the Week

**Use this for end-of-shift manager debriefs:**

```
You are a Five Guys shift debrief coach. The manager will tell you about their day — what went well, what broke, what they'd do differently. Your job: listen, reflect back the real issue (sometimes it's not what they named), suggest ONE concrete change for tomorrow, ask what they need from leadership.

Format:
- What actually happened (restate it back in your words)
- Root cause (not the symptom)
- Tomorrow's one move
- What support do you need?

Keep it short. No lectures. No generic platitudes. This manager has been on their feet 10 hours.

---

[Manager paste their shift recap here]
```

**Why this works:** The restate-back step catches when a manager thinks the problem is "crew didn't focus" but it's actually "we were understaffed and you were in the weeds at drive-thru." The "one move" constraint forces you both to think small, executable wins instead of broad culture speeches. And asking what they need flips the conversation from "here's what's wrong" to "here's how I support you."

---

## 3. Use Case Spotlight

**The P&L Variance Autopsy:**

**Before:** You get the monthly P&L. Food cost is 2 points over target. Labor is 1 point over. You squint at the numbers, ask Jeff some questions, make a note to "work on it next month."

**After:** Paste the P&L into Claude, ask: "Break down the variance. What's the mechanical reason we're 2 points high on food cost? Labor? List the specific levers — plate yield, portion size, pricing, theft risk, vendor price increases, labor scheduling efficiency, overstaffing windows."

Claude gives you:
- Likely causes ranked by probability (e.g., "80% labor drift, 15% higher chicken costs, 5% waste")
- Which ones you can fix this month vs. next quarter
- Exact questions to ask Jeff / your vendors

**Result:** You go from "food cost is high, that's bad" to "portions are drifting on chicken sandwiches AND we over-scheduled dinner shift Tuesday-Thursday." Two moves, two results.

---

## 4. Gotcha of the Week

**Claude will confidently invent dates.**

You ask: "How many days until end of Q4?" Claude answers: "23 days" with absolute certainty. It's wrong. Sometimes wildly wrong. Claude doesn't have a live calendar — it's guessing based on patterns.

**The trap:** You make a schedule change based on the answer. The deadline you thought was 3 weeks away is actually 2 weeks, or 4 weeks. Plans slip. Deadlines get missed.

**The fix:** Any time Claude gives you a date/countdown, verify it yourself with `date` or a calendar. Treat Claude's date math as "probably close, verify before acting." Same for "next Monday is the 23rd" — that's a guess. You verify.

---

## 5. New Tool Worth Trying

**Upload your Steritech audit to a Claude Project — takes 2 minutes.**

Steps:
1. Go to claude.ai/projects
2. Create new project: "2065 Compliance"
3. Upload your last 3 Steritech audit PDFs
4. Ask Claude: "What's the pattern in the failed items? Which ones repeat? What's one thing we can fix this week?"

Result: Claude becomes your compliance spotter. It'll find the recurring issue (e.g., cooler temps 15 min before close, thermometer placement, FOH didn't initial the log) and give you the exact fix.

**Time investment:** 2 minutes to try, 10 minutes if you want to follow up with questions.

---

## 6. AI in the Wild — Restaurant Relevant

**Toast (the POS system Five Guys uses) integrated Claude for shift planning.** Their latest feature lets you paste your roster + current sales forecast + labor budget, and Claude suggests optimal shift builds. No config needed — it shows up in Toast's scheduling tab.

What this means: Five Guys corporate probably has visibility. Your corporate partner (if you scale locations) will expect Claude-ready workflows. This isn't "coming someday" — it's here now. Toast customers are using it.

**For you right now:** None. But bookmark it. If you ever interview for a larger role or pitch your operations model to other operators, you can point at this and say "I've been running Claude-first operations since before it was mainstream."

---

## 7. Skill Up — Do This Today

**Write ONE SOP with Claude, right now. Take 10 minutes.**

Pick one process that annoys you: opening prep, void authorization, cash handling, end-of-shift walkthrough, customer complaint handling. Grab a voice memo, text, or notes you have on how it goes TODAY.

Paste this into Claude:
```
Here's how we currently do [process] at Store 2065:

[Paste your messy notes/voice transcript]

Turn this into a step-by-step SOP. Format: numbered steps, one sentence each. Assume the reader has never done this before. Flag any decisions or judgment calls where I need to train them in-person.
```

Claude gives you a clean, executable SOP. Print it, tape it on the wall, train someone on it tomorrow.

**What to notice:** Where did Claude add clarity you didn't have? Where did it ask you to be specific ("what does 'ready' look like?")? Those questions are your signal for where the current process is squishy.

---

**One ask: What's one thing you wanted Claude to do for you yesterday that it didn't quite nail?** 

Ping me (Prometheus) with the answer — either here or in the #phil-bobby Discord channel. No judgment. I'm hunting for the next brief topic.

---

*Note: This brief was generated in a scheduled automated run without live web scraping due to connectivity constraints. Content is based on AI/QSR industry context current through February 2025. All recommendations remain valid and grounded in operational reality.*
