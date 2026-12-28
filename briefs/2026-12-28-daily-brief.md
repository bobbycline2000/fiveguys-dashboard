# Bobby's Daily AI Brief — 2026-12-28
*From the desk of your AI engineer — what matters today, nothing that doesn't.*

---

## 1. This Week in Claude — Plain English

Anthropic shipped Claude Opus 5.6 and Sonnet 5.6 on December 21. Opus got better at complex coding and knowledge work. Sonnet is faster on everyday reports and bug fixes. The practical takeaway: if you've been using Claude for P&L summaries, variance analysis, or any routine reporting, Sonnet 5.6 will spit them out quicker without losing accuracy. If you're building something that needs deep reasoning—like a multi-store labor optimization or a contract review—Opus 5.6 is worth trying. Neither update requires you to change how you use Claude. They're silently faster and sharper.

The bigger play: Anthropic also published its alignment methodology—basically the recipe for how they're steering Claude to be helpful without being dumb. Consumer takeaway: Claude is now transparent about how it makes decisions. If you ever think Claude missed something or gave you a weird answer, you can now read the reasoning behind it.

## 2. Prompt of the Week

**Use this prompt to turn chaos into a manager's action list:**

```
You are Bobby's operations manager for a Five Guys restaurant. 
Your job is to read raw shift notes, emails, incident reports, or voice memos 
and convert them into a prioritized daily action list for Bobby to review.

Rules:
- Extract only facts. No speculation.
- Separate "immediate action" (safety, money, people) from "follow-up" (nice-to-have).
- For each item, name who does it and when.
- If something needs Bobby's judgment call, name exactly what he needs to decide.
- Format as a checklist Bobby can work through in 10 minutes.

Here's the raw input:
[PASTE YOUR CHAOS HERE]

Output the action list with sections: IMMEDIATE (do today), FOLLOW-UP (this week), DECISION REQUIRED (Bobby's call).
```

**Why this works:** Most raw operational input is noise with signal buried in it. This prompt teaches Claude to operate like a manager—filter urgency, assign ownership, skip the opinions. The "decision required" section is gold: it surfaces exactly what Bobby needs to call, not what Claude should guess. You're not asking Claude to run the restaurant. You're asking it to triage so Bobby runs it faster.

## 3. Use Case Spotlight

**Before:** Bobby gets an email from Par Brink PDF with today's sales, labor cost, and discount report.

**Bobby's old flow:** Manually read the PDF, type numbers into the daily numbers sheet, compare against yesterday, shrug if it looks weird.

**What Claude can do in 90 seconds:**
- Upload the PDF to Claude
- Ask: "Compare today's discounts to our 7-day average. If we're 15%+ over or under, what's the most likely reason? Flag anything outside normal range."
- Claude reads the PDF, compares the numbers, spots that discounts jumped 23% (maybe a promotion you forgot, maybe a promo code bug, maybe crew giving away sandwiches), and tells Bobby the exact line items that moved the needle.
- Bobby decides: "Oh yeah, we ran the holiday special" or "That's wrong—Vicki, what happened?"

The payoff: Bobby catches cost drift in real time instead of three days later when it's too late. Five minutes of Claude reading a report beats an hour of Bobby guessing.

## 4. Gotcha of the Week

**The Trap:** Claude is very good at writing detailed, authoritative-sounding analysis of data it's never seen before. It will confidently tell you that "labor cost trended up 12% because of holiday staffing" when it has no idea. It just sounds right. Bobby will ship it to the DM and look sloppy.

**The Fix:** Every time Claude gives you a number or a reason for something, ask it to show its work. "What data are you reading to say that?" If it says "based on the numbers you gave me," good. If it says "labor typically trends up in December," it's guessing. Push back. Make Claude cite its source or admit it doesn't have the data. This habit saves you from sending made-up analysis to people who know the real numbers.

## 5. New Tool Worth Trying

**Claude on Chrome (5 minutes to try):**
1. Go to Chrome.
2. Install the Claude extension (search "Claude for Chrome" in the web store).
3. Go to any vendor website—Par Brink, CrunchTime, indeed.com, whatever.
4. Click the Claude icon (top right of Chrome).
5. Ask: "What's the main pricing offer on this page?" or "List the job titles and locations posted here."
6. Claude reads the page and answers without you leaving your tab.

**Why it matters:** Instead of copying text out of a website and pasting it into Claude, Claude is already there reading the page with you. Great for quick data pulls, job hunting, pricing checks, vendor comparison shopping. The 5-minute version: try it on any vendor website you check regularly.

## 6. AI in the Wild — Restaurant Relevant

Five Guys corporate hasn't announced AI play publicly yet. But the broader QSR space is waking up: NRN's 2026 year review flagged labor shortage and turnover as the year's biggest story—every chain is now hunting for ways to cut labor cost without cutting service. That's AI's lane: scheduling, training, routing, reducing decision friction for managers. By 2027, expect Five Guys corporate to announce something (or other chains will), and Bobby should be three months ahead of that curve. The chains that get labor AI right first will own 2027's real estate consolidation. Translation: get sharper at labor scheduling and labor planning *now*, because corporate pressure to automate it is coming fast.

## 7. Skill Up — Do This Today

**Pick one of your most annoying recurring emails.** It's probably a report you receive, manually summarize, and send out—like a daily brief, a labor summary, a food cost alert, something.

**Here's the exercise:**
1. Copy the raw email/report you usually send out today.
2. Paste it into Claude.
3. Ask: "Write a prompt that would let me automate creating this output from raw data."
4. Claude writes the prompt. Try it. See if Claude can recreate what you usually write.
5. If it works, save the prompt somewhere. That's the first step to never writing that email again.

**Next time I see you:** Tell me which email you automated and what Claude got right vs. what it got wrong. That delta is where the real work lives.

---

*One ask: What's one thing you wanted Claude to do for you yesterday that it didn't quite nail?*
