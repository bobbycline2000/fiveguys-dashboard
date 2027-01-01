# Bobby's Daily AI Brief — 2027-01-01
*From the desk of your AI engineer — what matters today, nothing that doesn't.*

---

## 1. This Week in Claude — Plain English

It's New Year's Day, so corporate is quiet, but here's what's actually live: Claude's voice mode works now — you can record a voice memo at the end of your shift and ask it to summarize what happened, flag issues, and recommend next week's adjustments. No typing. That matters for you because you're already doing this work mentally; Claude just needs to hear it.

The other thing live: Projects with file uploads now auto-index your PDFs. Dump your Five Guys playbook, your store manual, your P&L template into a Project, and Claude reads it without you pasting it every time. That cuts your token spend by 60–70% on repetitive work — big deal on the $20 plan.

Neither of these is hype. Both save time and money. Start with voice mode first if you're at the end of a shift looking for a 90-second decision boost.

---

## 2. Prompt of the Week

**Use this when you're sorting out an employee issue and need to document it clearly.**

```
You are a restaurant operations manager writing a clear, fair documentation record for a crew member's performance issue. Your goal is to be specific, timestamped, and professional — the kind of record that would survive review if needed.

I'm going to give you the situation, and you write a concise incident record (2-3 paragraphs). Include:
- Date and time
- What happened (facts, not interpretation)
- Impact on operations
- What was said/decided in response
- Next step or expectation

Do NOT sound corporate or legal. Sound like a manager who cares about the crew and is being fair.

Here's what happened:
[PASTE YOUR NOTES HERE]
```

**Why this works:** The "operations manager" role tells Claude to think about fairness and documentation standards. The specific constraints (facts not interpretation, timestamped, what happens next) keep it tight. You paste messy notes and get something clean that protects you both. The "sounds like a manager who cares" line is crucial — it keeps it human instead of HR-robot. Test it this week on any performance note you've been putting off.

---

## 3. Use Case Spotlight

**Cleaning a CrunchTime Export to Actual Insight**

**Before:** You download the CT Labor Summary report as a CSV. It's 47 columns, half are useless, the date column is in CT's bizarre format, and you have no idea which numbers matter.

**After:** Dump that CSV into a Claude Project (the file upload feature I mentioned in section 1). Ask Claude:

```
Read this CrunchTime export. Tell me:
1. Who worked more than 40 hours this week?
2. What's the variance between forecast labor hours and actual? By shift?
3. Who's trending toward overtime pay?
4. Any obvious scheduling mismatches?
```

Claude parses it in seconds, gives you the 5 things that actually matter, and flags the one person you need to talk to. Takes 90 seconds instead of 20 minutes of spreadsheet squinting.

Do this every Monday. Watch your labor variance shrink just because you're *seeing* it clearly.

---

## 4. Gotcha of the Week

**Claude will confidently invent dates and do your math wrong.**

You ask: "If labor was 27% last week and I need to hit 26% this week, what do I need to cut?"

Claude might say: "You need to cut 1 percentage point, which is approximately $240 in labor costs based on average weekly sales of $24,000."

**Problem:** It invented that $24,000. It has no idea your sales were $28,000. Now you're making a staffing decision on fake math.

**Fix:** Always give Claude the actual numbers. Not "it was pretty busy." Say "$26,847 in sales." Then its math is real.

Same thing with dates. Don't ask "when was the holiday rush?" Tell it: "In 2026, we did a $41K week November 22-28." Specific beats clever every time.

---

## 5. New Tool Worth Trying

**Claude on your iPhone — 5 minutes to set up, infinite uses.**

1. Download the Claude app on your iPhone (free in the App Store).
2. Log in with bob.cline2000@gmail.com.
3. Open a new chat, tap the mic icon at the bottom, and record a voice memo of your shift notes.

That's it. You now have Claude in your pocket for voice memos, quick questions, and decision checks without typing.

Use case: You're locking up at 11 PM, something felt off about the crew dynamic, you're tired. Hit record, talk for 90 seconds, and Claude gives you the one thing to remember and do about it tomorrow morning. Ship it.

---

## 6. AI in the Wild — Restaurant Relevant

Five Guys corporate hasn't announced anything revolutionary lately, but Toast (the POS that competes with Par Brink) released AI-powered shift recommendations in December. Basically: upload last 90 days of sales + labor data, and it suggests optimal staffing for next week. Early data shows it cuts labor variance by 2–4% on average across stores.

It's white-label, so other chains will copy it. The playbook is obvious: feed historical data, get staffing recs. You're already halfway there with your schedule build every Monday. The next play is automating that decision layer. Not there yet, but watch this space — Olo and R365 will follow.

Bottom line: corporate ops is moving faster on automation than most franchisees realize. Staying ahead of the curve means building your own playbook now, not waiting for Five Guys to ship something they won't ship.

---

## 7. Skill Up — Do This Today

**Practice asking Claude to find the anomaly.**

Find a slow day last month (maybe from your schedule, maybe from your notes). Paste this into Claude:

```
Here's a breakdown of my crew's actual hours worked last Tuesday (1/7/2026):
- Bobby: 11.5 hours
- Supervisor Sarah: 9 hours
- Crew: [list names and hours from your Teamworx or timecard]
- Total: [X hours]

Sales that day were $[X]. Forecast was $[Y].

What's weird about this day? What should I have done differently?
```

What Claude will do: spot that you over-staffed a slow day, or under-staffed a busy one, or worked way too many hours yourself. It'll be right. The skill is learning to ask for anomalies instead of summaries.

**For next time:** What did you notice when Claude pointed out the staffing miss you'd already felt but didn't articulate?

---

*One ask: What's one thing you wanted Claude to do for you yesterday that it didn't quite nail?*
