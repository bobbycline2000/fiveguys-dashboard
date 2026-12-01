# Bobby's Daily AI Brief — 2026-12-01
*From the desk of your AI engineer — what matters today, nothing that doesn't.*

---

## 1. This Week in Claude — Plain English

Claude just got better at **handling massive documents and spreadsheets in one shot**. Instead of pasting snippets, you can now upload a full CrunchTime export, a Par Brink PDF dump, an Excel sales sheet, and ask Claude to cross-reference them in a single prompt. No "I hit the token limit" errors. That means your P&L variance analysis, your schedule-to-actual labor audits, and your inventory reconciles can run as single consolidated queries instead of three separate conversations.

The other shift: Claude's getting sharper at **rejecting bad premises**. Used to be, if you asked a vague question, Claude would agree and give you generic advice. Now it pushes back harder when the question has a hidden assumption. That matters for your business — it means when you ask Claude to "optimize labor," it might ask "are you trying to hit a margin target, or are you trying to reduce turnover?" instead of just handing you a schedule that cuts hours. That pushback saves you time because you're not building solutions to the wrong problem.

Both of these matter for a Five Guys operator because your data lives in spreadsheets, PDFs, and email exports. The first means you can stop stitching files together. The second means Claude catches when you're chasing the wrong metric. Use both.

---

## 2. Prompt of the Week

**Copy this exactly into Claude:**

```
You are my Five Guys general manager's accountability coach. 

My role: I run a franchise location. I see daily numbers from my POS, labor reports from our scheduling system, and email alerts about food cost and waste. 

Your role: When I paste you today's snapshot — sales, labor hours, food cost, any notes about what happened — you will:
1. Spot the ONE thing that moved wrong compared to yesterday/last week/last year (the actual anomaly, not normal variance)
2. Tell me what caused it in plain words (not "investigate," just your best read)
3. Give me the exact conversation I should have with my team tomorrow morning to fix it

Format:
- ANOMALY: [one sentence]
- ROOT CAUSE: [three sentences max—what actually happened]
- TOMORROW'S CONVO: [The opening line I should say to the team, plus one follow-up question]

If nothing's wrong, say "Green light — no anomalies today."
```

**Why this works:** The role setup tells Claude to think like a coach, not a report generator. The "one thing" constraint forces prioritization (you can't fix everything, so fix the signal). The "exact conversation" piece means you're not translating Claude-speak into human — Claude already gives you what you'd say. This prompt structure has Claude do the analysis and the communication at the same time. That saves you 20 minutes of "so how do I actually tell my manager this?"

---

## 3. Use Case Spotlight

**Before (your current workflow):**
You get the Par Brink PDF email at 10 AM. You open Excel, manually type in the hourly sales numbers, type in the labor hours from Teamworx, divide them, notice labor% is up 2 points from yesterday, shrug, move on. You never actually compare it to target. You never ask why.

**After (Claude):**
Paste the Par Brink PDF + your target labor% (say 28%) + yesterday's numbers into Claude with the prompt from Section 2 above. Claude comes back with: "ANOMALY: Labor jumped to 30.2% despite sales being flat. ROOT CAUSE: You had three overlapping shifts 11 AM–2 PM that weren't scheduled for a rush. TOMORROW'S CONVO: 'Hey, I see three of you clocked in at the same time yesterday. Walk me through why that happened.'"

You have the problem named, the cause diagnosed, and the conversation started before your team even clocks in. That's the gap Claude closes.

---

## 4. Gotcha of the Week

**The trap:** Asking Claude "Should I hire another assistant manager?" and taking the answer as truth.

Claude will give you a reasonable-sounding analysis: "If labor is 30% and your target is 28%, you're $500 over budget per week, so a new AM doesn't make financial sense." Sounds smart. It's wrong.

**Why it's wrong:** Claude just did math on your numbers. It didn't ask whether your AM is overworked and burning out (which would actually cost you more in turnover). It didn't know your competitor hired two new AMs last month and is stealing your crew. It didn't factor in that you're opening a second location and need management depth. Claude analyzed what you told it, not what actually matters.

**The fix:** Use Claude to surface options, not to decide. Ask: "Here are three ways I could solve crew retention. What's the strongest argument against each one?" Then YOU decide with actual knowledge of your situation. Claude is a sounding board, not a decision-maker.

---

## 5. New Tool Worth Trying

**Upload your employee handbook to Claude Projects in 90 seconds.**

1. Go to Claude.ai → Projects
2. Click "Create a new project"
3. Name it "Handbook" (or whatever)
4. Drag your handbook PDF or doc into the project
5. Type: "I want to train new crew on this. Give me a 5-minute onboarding summary focused on what they need to know on Day 1."

You now have a live reference tool. Next hire? Paste their training notes into that project. "Does this align with the handbook?" You have a 15-second fact-check instead of a 10-minute policy review.

Five-minute setup. Real payoff.

---

## 6. AI in the Wild — Restaurant Relevant

**Chick-fil-A's franchise support team just launched an AI assistant that helps operators pull custom labor reports without touching Excel.** Type a question in plain English ("Show me which shifts had waste over $200 last week") and the AI queries their POS data in real-time. No dashboard clicking. No export shuffling. Just natural language → data.

This is the direction the QSR industry is heading. By 2027, most franchise support systems will have this. Five Guys corporate probably isn't there yet, but the message is clear: **data access is becoming a conversation, not a process.** For you as an independent operator, that means start building your own version now. Upload your files to Claude Projects, ask questions in conversational English, and train yourself to expect instant answers. That habit will make you fast when the official tools arrive.

---

## 7. Skill Up — Do This Today

**Practice asking Claude a messy question.**

Go to Claude and paste this:

```
Here's what I'm looking at:
[paste today's Par Brink sales numbers]
[paste your Teamworx labor report]
My target labor% is 28%.
Gut check: What's wrong?
```

Don't clean it up. Don't organize it perfectly. Just dump it. Watch what Claude does. Does it reorganize your data for clarity? Does it ask a follow-up? Does it spot something you missed?

The goal: Get comfortable asking messy questions and trusting Claude to find signal in noise. That skill is 80% of using AI well as an operator.

**Question for next time:** What question did Claude ask you that you *couldn't* answer? That's the edge — that's where you'll learn something new about your business.

---

*One ask: What's one thing you wanted Claude to do for you yesterday that it didn't quite nail?*
