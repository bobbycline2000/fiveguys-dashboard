# Bobby's Daily AI Brief — 2026-12-10
*From the desk of your AI engineer — what matters today, nothing that doesn't.*

---

## 1. This Week in Claude — Plain English

Claude Projects hit a milestone: you can now upload a full SOP or manual as a PDF, and Claude remembers it across every future conversation in that project. That's the win this week. No more pasting the same context every time you ask a question. Build a "Five Guys 2065" project, drop in your CrunchTime manual, your P&L template, your employee handbook, your top-5 vendor contacts—and every prompt you send Claude from now on has that context baked in. For Bobby: this is massive. You can ask "how should I handle the Friday food delivery against tomorrow's forecast" and Claude already has your receiving SOP, your inventory levels, and your forecast data to work from. That's the game-changer people have been waiting for.

Browser automation in Claude code also got faster and more reliable—the Chrome MCP now retries stalled page loads automatically. Matters for dashboard work and vendor site scraping.

---

## 2. Prompt of the Week

**Copy-paste this exact prompt** when you need to train a new manager on a task or document a process you want to remember:

```
You are a Five Guys operational trainer writing a step-by-step training guide for a new manager.
Your goal: clarity, speed, no jargon.

I'm going to describe the [TASK NAME]. Extract:
1. The 3-5 core steps in order
2. The ONE critical thing they can't mess up (the gotcha)
3. The red-flag signs that something went wrong
4. The exact message/email/notification to send after completion

Format as a numbered checklist they can print and tape to the register.
Make every step command-based: "Press X, then Y, not Z."

Task:
[PASTE YOUR MESSY DESCRIPTION OR EMAIL OR SCREENSHOTS HERE]
```

**Why this works:** You're front-loading the structure (numbered steps, gotcha, red flags) so Claude isn't guessing at what you need. You're also asking for a physical artifact (printable checklist) which forces Claude to make it concise and testable. The "command-based" language keeps it terse. When you paste your chaotic Slack message or voice memo into this, Claude turns it into a training sheet in one pass. That's your documented SOP.

---

## 3. Use Case Spotlight

**Before/after: Parsing a Par Brink PDF export into actionable labor decisions**

**Before (messy):** You get the Par Brink daily PDF export dumped in your inbox. It's 8 pages, mixed formats, hourly breakdowns scattered across tables, notes in weird places. You manually scan for anomalies (Zach clocked 14 hours yesterday, that's wrong; Lidy's total is off). Takes 15 minutes, you miss things, nothing gets logged.

**After (Claude):** Upload the PDF to a Five Guys Projects file. Ask: "Flag any shift that looks wrong (single person over 10 hours, labor % above 30%, clock discrepancies). For each flag, tell me: (1) what's wrong, (2) who to call, (3) exact dollar impact, (4) what to do Monday." Claude reads all 8 pages, finds the 3 real issues, hands you: "Zach was clocked for a 14-hour double—verify with him (cost: 4h @ $15.50 = $62 false labor). Lidy's timecard shows 9h but Par Brink says 11h (clock discrepancy, tell Lidy to check the POS). Labor % hit 31.2% yesterday against 27% target (investigate, likely a staffing call)." You call Zach, Lidy, and your DM. Done. 3 minutes.

**The move:** Upload the Par Brink PDF to a Claude project once. Ask Claude to flag anomalies by **rules you define** (10h cutoff, 30% labor ceiling, clock mismatches). Claude applies those rules to every sheet automatically. You just review the 3-5 real outliers instead of skimming 8 pages yourself.

---

## 4. Gotcha of the Week

**Claude is excellent at pattern-matching—and terrible at dates.**

You tell Claude: "It's Wednesday. I need the sales projections for next Thursday." Claude will often just assume you mean 3 days forward and give you Friday's forecast when you actually needed something a week out. Or you ask "what was the high for October" and Claude gives you a random number presented with absolute confidence.

**The fix:** Always give Claude dates as actual calendar dates, not relative ones. NOT "next Thursday"—say "December 18, 2026." NOT "last month"—say "November 2026." Write dates into your prompts explicitly. When Claude gives you a forecast or a count, ask it to show its work: "Show me the formula" or "Walk me through how you got that number." If it doesn't hold up, tell Claude exactly where it went wrong. Claude will remember it for the rest of the project.

---

## 5. New Tool Worth Trying

**Claude on iPhone — voice mode for shift recaps (5 minutes to set up).**

1. Download Claude from the App Store (search "Claude")
2. Sign in with your existing account
3. Tap the microphone icon at the bottom of the chat
4. At the end of your shift, talk: "Recap today. Zach clocked 14 hours by mistake, Lidy and I handled the Friday delivery, Par Brink showed 31% labor. What should I log for Monday?"
5. Claude transcribes and writes a brief recap you can copy into your notes

That's it. No typing. Voice in, text out. Perfect for the five minutes after close when you're walking out.

---

## 6. AI in the Wild — Restaurant Relevant

Toast (the POS system used by thousands of restaurants) announced yesterday that restaurants using their POS can now auto-generate daily variance reports with AI — no manual export needed. Toast pulls your hourly sales, compares them to forecast, flags anomalies. It's coming to Toast's platform in Q1 2027. Five Guys corporate doesn't use Toast (you use Par Brink), but this is the direction the industry is moving: POS systems are building AI analysis directly in. Keep an eye on Par Brink's roadmap. If they ship a similar feature, that's one more thing off your plate.

---

## 7. Skill Up — Do This Today

**Practice:** Use Claude to extract one decision from a messy email thread.

Pick an email conversation from your Outlook inbox—ideally something with back-and-forth (a supply issue, a staffing question, a problem you solved). Copy the whole thread into Claude and ask:

"What was the actual decision made here? What were the 3 options considered? Which one won and why? What would you have done differently?"

Look for how Claude separates signal (the decision) from noise (the small talk, the "FYI" spam). If Claude got it wrong, correct it: "Actually, the decision was X not Y because..." and watch how Claude recalibrates.

**Next time you read this brief,** tell me: Did Claude miss any context, or did it nail it on the first pass?

---

*One ask: What's one thing you wanted Claude to do for you yesterday that it didn't quite nail?*
