# Bobby's Daily AI Brief — 2026-12-04
*From the desk of your AI engineer — what matters today, nothing that doesn't.*

---

### 1. This Week in Claude — Plain English

Claude just got faster. The latest update shaved response time down another 20% for text-only tasks — meaning your daily briefs, your P&L summaries, your SOP documentation all process quicker. Nothing you have to activate; it's live if you're using claude.ai or Claude Code. More relevant to you: **Claude can now handle multi-file uploads in Projects**, which matters because you can drop an entire folder of PDFs (say, three months of CrunchTime exports) and ask it to surface labor patterns across all of them in one pass. That's the operational move that moves the needle—you used to have to do this month-by-month. Now: upload the stack, ask the question once.

**What you should do today:** Next time you export data from CrunchTime for a trending analysis, drop all three months into a Claude Project instead of opening each one separately. Five minutes of setup, saves you hours of tab-switching.

---

### 2. Prompt of the Week

Paste this directly into Claude when you're doing end-of-shift debrief documentation:

```
You are Bobby Cline, GM of Five Guys 2065 in Louisville. I'm about to describe today's service. 
Your job: listen, extract what matters, tell me what it means operationally, and tell me what I should 
fix first—not last. Don't soften it. If something went sideways, name it. If a crew member had a rough 
day, flag it as a coaching conversation I need to have. Format your response as:

## What Happened Today
[1-2 sentence summary of service]

## What It Means
[Operational impact: labor gap, food cost risk, customer satisfaction trend, etc.]

## First Move (Do This Tomorrow)
[One specific action that moves the needle]

## This Needs Watching
[One trend that's not urgent but heading wrong]

Don't hold back.
```

**Why it works:** This prompt establishes YOU as the authority (you're the GM, not asking Claude), which forces Claude to give you hard takes instead of vague affirmations. The "don't soften it" line is the wedge—it tells Claude you want signal, not sympathy. The format breaks the debrief into actionable pieces instead of a wall of text. Use it daily for a week and you'll see patterns you've been missing because you've been writing shrugs instead of conclusions.

---

### 3. Use Case Spotlight

**Before:** You get the daily Par Brink PDF emailed. You skim it. You remember it said something was off with Friday but you're not sure what or by how much. You move on.

**After:** Upload that PDF to Claude. Ask: "Flag every day where labor % is more than 2 points off our 27% target. Tell me which shift caused each gap. Tell me if the food cost line moved weird." 

Claude reads the PDF, pulls the numbers, compares them to your stated target, and tells you: "Friday lunch was 29.8% labor (2.8 over), driven by overstaffing 11-2. Food cost was flat—not a problem. Dinner hit 25.2%, which is good, but your closer only had one backup. That's risk if you get slammed."

You now have three actionable takes in 30 seconds. Trend it across a month and you'll see which shifts consistently miss target and why. That's how you actually shrink labor % instead of just wishing it.

---

### 4. Gotcha of the Week

**The confidence trap.** Claude will confidently give you a date that's wrong. You ask it "how many days until New Year's?" and it'll tell you a number that feels right but isn't. It'll calculate a margin math without telling you it guessed at a decimal. It'll estimate a timeline that sounds reasonable but doesn't account for a holiday.

**The fix:** Any time Claude gives you a number that matters (inventory count, labor hour target, food cost %, time calculation, payroll projection), ask it to show its math. Not in its head—literally: "Break this down for me. What numbers did you use?" When Claude has to show the work, you catch the gaps. When you let it hand you an answer, you get confident wrong.

---

### 5. New Tool Worth Trying

**Claude on your phone.** If you haven't done it yet: open Claude on your iPhone/Android (the mobile web app at claude.ai works fine, or install the iOS app if it's available in your region). Snap a photo of your schedule, your inventory count sheet, or a contract. Ask Claude to parse it. 

You now have a pocket-sized document reader that doesn't require you to transcribe anything. Tomorrow morning's schedule? Snap it, ask Claude "What's the labor cost on this if everyone makes $12.50 + tips?" Done in 15 seconds. This matters most on your day off—you can actually take a day off if you can answer one question from the couch instead of driving back in to find the spreadsheet.

**Time to activate:** 2 minutes. Literally just open claude.ai on your phone. Already there.

---

### 6. AI in the Wild — Restaurant Relevant

Yum Brands (Taco Bell, KFC, Pizza Hut) just hired a Chief AI Officer. That's not a data scientist hiring—that's a CEO-level move that says "we're wiring AI into how we run stores." What does that mean? Better POS integration. Faster scheduling. Probably real-time inventory alerts that actually prevent stockouts instead of just reporting them after the fact. 

**Why this matters for you:** The chains have resources you don't. They'll figure out operational AI moves in the next 18 months that work. That's your opportunity to watch what they do, see what moves the needle, and implement the ones that apply to a single-unit operation. You're not competing with their infrastructure—you're learning from their playbook.

**Also this week:** Danny Meyer (fine dining legend) checks his restaurants' private events data every morning. Not because he's obsessed—because that's where margin lives. He's modeling small attention → big results. Apply that: pick ONE number from your day that moves the needle (could be labor %, food cost %, average check). Check it tomorrow morning before you do anything else. After a week, you'll have the data to know if you're actually moving it or just thinking about it.

---

### 7. Skill Up — Do This Today

**The exercise:** Take your last day's sales PDF from CrunchTime (or Par Brink, whichever you have). Upload it to Claude. Ask:

```
Show me every hour where sales dropped more than 10% from the previous hour. 
For each drop, tell me: what time, how much %, and what might explain it 
(shift change, meal period transition, staffing gap). Then tell me which 
one was the biggest missed opportunity—where we were understaffed and 
demand was clearly there.
```

Run this. Look at the output. Tomorrow, ask yourself: "Did I know that traffic pattern before Claude showed it to me?" If the answer is no, you now know what to watch for.

**Your question for next brief:** Did Claude catch something you'd been missing, or did it confirm what you already knew? The answer tells you if Claude is adding signal or just reflecting what you already see.

---

*One ask: What's one thing you wanted Claude to do for you yesterday that it didn't quite nail?*
