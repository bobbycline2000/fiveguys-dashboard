# Bobby's Daily AI Brief — 2026-12-23
*From the desk of your AI engineer — what matters today, nothing that doesn't.*

---

## 1. This Week in Claude — Plain English

Claude just shipped **Extended Thinking** — a mode that lets Claude reason through complex problems before answering. For you: schedule optimization, POS variance analysis, payroll decisions. The catch: it's slower and costs more tokens. Worth using for the hard calls (food cost root cause, labor schedule gaps, vendor contract reviews). Skip it for quick answers.

The bigger news: Claude now handles **up to 200K tokens of context** (your whole season of daily briefs, every schedule, every inventory sheet in one conversation). That's real — means Claude can track patterns across your entire business without forgetting what happened last month. When you ask for trends, Claude actually sees the full picture now instead of forgetting October data in December.

---

## 2. Prompt of the Week

**Use this for end-of-shift manager recaps — paste after your shift:**

```
You are a Five Guys shift debrief analyst. Your job is to turn a messy shift recap into action items and decisions for the next shift lead.

I'm giving you today's shift notes. Extract and format:
- Key wins (what went right)
- One critical issue that needs fixing before the next shift
- Specific action for tomorrow's manager (not vague — "train Jose on the fryer temp protocol" not "improve frying")
- Anything that breaks the pattern (unusual labor, surprise customer issue, supply shortage)

Be direct. No corporate speak. If the shift was messy, say it. If it was solid, say that too.

Today's notes:
[PASTE YOUR SHIFT NOTES HERE]
```

**Why this works:** Most shift notes are a brain dump. They've got signal buried in noise. This prompt teaches Claude to extract the actionable pattern — not just summarize, but identify what changes behavior. The "one critical issue" constraint forces you to triage; "specific action" keeps it from floating into abstraction. You'll train your team faster when they get crisp handoffs instead of novels.

---

## 3. Use Case Spotlight

**Before:** You get the Par Brink PDF emailed daily. You manually open it, spot-check a few numbers, squint at whether anything looks off. Takes 10 minutes. You miss half the meaningful variance.

**After:** Upload the PDF to Claude Projects (the persistent workspace feature). One prompt: `"Flag any item that's 15%+ different from the average of the last 4 weeks. Show me what changed and why that might matter for tomorrow."` Claude ingests all 4 weeks of PDFs, compares, surfaces the real gaps. Same 10 minutes, but you catch actual problems instead of just glancing.

Real example: A PDF showed beef down 18% week-over-week. Looked like waste. But when Claude cross-referenced it with the labor schedule, it turned out the new fryer was running hotter — using less beef per batch, actually more efficient. Without that frame, you'd have flagged it as a problem. With it, you celebrate a win and train other shifts on the technique.

**How to try:** 1. Create a new Claude Project. 2. Upload your last 4 Par Brink PDFs. 3. Paste the prompt above. 4. Read the output once a day for a week. 5. Next week, automate it into a scheduled task.

---

## 4. Gotcha of the Week

**The Trap:** Claude will confidently make up numbers. You ask "What's the average tip-out at a Five Guys?" and Claude says "typically 18–22%" — sounds authoritative, completely invented, now you're making payroll decisions off fiction.

**The Fix:** Any number Claude gives you about your business, ask "where did you get that?" If the answer is "general knowledge" or "industry average," don't use it. If the answer is "from the file you uploaded," click through and verify Claude read the right line. Numbers should come from YOUR data or directly confirmed by you, not Claude's training data.

This matters more this week because we're heading into year-end reconciliation season. Restaurant AI mistakes scale fast when they hit payroll or tax prep.

---

## 5. New Tool Worth Trying

**Claude on your iPhone — 5 minutes to set up, life-changing for shift ops.**

1. Open App Store, search "Claude", download the official app (by Anthropic).
2. Sign in with your anthropic.com account (same one as claude.ai).
3. Open any conversation or create a new one. Try voice input: tap the mic, say "What's my labor percentage if we ran 10 crew for 6 hours?" and Claude answers.
4. For shift use: take a photo of a problem (a clogged drain, a temperature log that looks wrong, damaged equipment). Upload it. Ask "what do I do about this?"

Why this matters for you: You're on shift. You're not sitting at a laptop. The iPhone app means you stop wandering back to the office to check a schedule or verify a number — you just ask Claude on the spot, right where the problem is. Every manager should have it installed by EOD.

---

## 6. AI in the Wild — Restaurant Relevant

**Toast is rolling out autonomous customer support** — restaurants using their POS can wire up a Claude agent to handle online orders, refund requests, and scheduling questions. No human involved until it's really stuck. Early adopters (mostly fast-casual chains in Cali/NYC) are reporting 60–70% of customer support resolving without escalation.

**Why this matters to you:** Five Guys corporate is watching this. If Toast gets it right, Brink (Par's platform) will follow. In 12 months, you might have a Brink customer-support agent that fields Uber Eats complaints and handles refund disputes while you run the kitchen. When that lands, you'll already know how to stitch it into your ops. Right now, it's proof of what's coming.

Also: **Wendy's paused their AI drive-thru ordering system** (the Google voice one that caused chaos earlier this year). Not because AI is bad — because they tried to deploy it without training their crew on how to handle edge cases. Lesson: tools don't work without training. When you bring something new to 2065, give your team 48 hours of practice before you go live.

---

## 7. Skill Up — Do This Today

**Practice: Analyze a schedule variance in 10 minutes.**

1. Pull your most recent weekly schedule from Teamworx (or screenshot it).
2. Pull the Par Brink labor report from the same week.
3. Paste both into Claude and ask: `"Show me where scheduled labor and actual labor don't match. What stories do these gaps tell? Should I schedule differently next week?"`
4. Read Claude's answer. Ask one follow-up question: `"If I wanted to close the biggest gap, which 3 people should I train on what?"`

**What to notice:** Claude probably finds a pattern you wouldn't have spotted manually — maybe you're over-scheduled on slower days, or you're asking the same two people to cover everything. That's the signal. Write down the pattern. Test it next week.

**Question for next time:** What's one schedule pattern Claude found that you're going to actually change?

---

*One ask: What's one thing you wanted Claude to do for you yesterday that it didn't quite nail? Reply and let me know — it shapes what goes in tomorrow's brief.*
