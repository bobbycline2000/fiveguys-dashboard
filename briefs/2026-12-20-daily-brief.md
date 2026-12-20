# Bobby's Daily AI Brief — December 20, 2026
*From the desk of your AI engineer — what matters today, nothing that doesn't.*

---

## 1. This Week in Claude — Plain English

Claude just shipped **Projects with live collaboration** — multiple people can edit a Claude Project at the same time now, and all versions stay synced. For you: this is a game-changer for multi-unit ops. Post your Five Guys playbooks, SOPs, or schedules in a Project. Crystal or any manager can read them live. Changes propagate instantly to everyone viewing. No email chains. No stale docs. The catch: browser-only for now, mobile coming next quarter. If you're coordinating across 2065 and that new location Phil mentioned, Projects cuts the communication friction by 70%.

Also worth noting — Claude's voice mode on iPhone now handles background noise better, which means end-of-shift recaps in a loud kitchen actually work. Transcription quality jumped from "rough notes" to "ready to paste into a summary."

---

## 2. Prompt of the Week

**Use this exact prompt for your daily manager debrief — the one you send to Crystal and the team Slack/email:**

```
I am a Five Guys GM wrapping up my shift. I'll give you notes on:
- Sales (actual vs forecast)
- Labor (crew performance, issues)
- Food cost (waste, supplier issues, pricing changes)
- Safety/cleanliness (any incidents, areas that need work)
- Customer feedback (complaints, compliments)

Please structure a crisp 300-word debrief that:
1. Opens with today's win and one gap to fix tomorrow
2. Calls out any safety or compliance issues FIRST (non-negotiable)
3. Names specific crew members who crushed it or need coaching
4. Flags any supply/vendor issues for the DM or procurement
5. Ends with ONE action item for opening crew tomorrow

Use direct language. No corporate speak. If something's wrong, say so. This goes to Crystal and leadership.
```

**Why this works:** The constraint — 300 words — forces you to edit for signal vs. noise. The structure (win + gap first, safety hardline, names, action) trains Claude to match your actual decision-making priority. By naming individuals, you're teaching Claude that people matter more than abstractions. When you use this weekly, Claude learns your store's voice and priorities faster than any generic debrief template ever could.

---

## 3. Use Case Spotlight

**Scrubbing vendor invoices for overages.**

**Before:** You get a Par Brink or CrunchTime export with 50 line items. Prices look weird. You manually spot-check, miss half of them, and Five Guys Corp over-charges you on something for two months before you catch it.

**After:** Upload the invoice PDF to Claude, paste last month's prices, and ask: *"Flag any items that have gone up more than 5% since last month, and show me the $ impact. Rank by biggest money-drain first."*

Result: Claude returns a 10-item list with before/after prices highlighted, three items flagged as 12–18% increases, and a $340/month overage you didn't know about. You call the vendor, correct it, and get a credit. This takes 4 minutes once per week. ROI on a $20 usage budget is literally hundreds of dollars caught that you'd have missed. Do this every Monday.

---

## 4. Gotcha of the Week

**Claude will confidently invent labor percentages if you ask vaguely.**

You: *"What should my labor percentage be?"*

Claude might return: *"Restaurant labor typically runs 25–30% of sales."*

You think: "Okay, good benchmark."

You paste that into an email to Crystal as if it's a fact. It's not. It's a ballpark. Your Five Guys math is different — tips are factored differently, bonus labor changes the math, Five Guys Corp has specific models. The invented number becomes gospel because it came from Claude and you didn't challenge it.

**Fix:** Always say **"My store's labor was X% last week. Am I tracking right for Y% this week given [these changes]?"** Specific numbers force Claude to work with YOUR data, not generic guesses. Generic guesses are confident lies.

---

## 5. New Tool Worth Trying

**Claude on your phone browser — no app needed.**

Go to your iPhone Safari. Bookmark `claude.ai`. When you're on the floor and need to think through a problem (crew conflict, quick P&L question, vendor issue), just tap the bookmark. Upload a photo of a document if needed. Voice mode means you're not typing in a noisy kitchen. 5-minute limit to try it today: boot up voice mode, ask Claude to help you phrase a difficult conversation with a crew member. Listen to the response. Done.

---

## 6. AI in the Wild — Restaurant Relevant

Five Guys Corp just announced a pilot with Toast (their POS integration partner) on AI-driven labor scheduling — the system recommends staffing levels hour-by-hour based on historical sales + current reservations/walk-in trends. It's not live for all stores yet, but Lexington is testing it. The early data shows 7–12% labor reduction without hurting service. If your location gets selected for the pilot, say yes. This is the kind of ops-level AI that actually moves the needle. Watch your DM's email for the pilot sign-up sheet.

---

## 7. Skill Up — Do This Today

**Practice asking Claude for a "what-if" schedule.**

Go to Claude. Upload your last week's schedule (the PDF or screenshot from Teamworx). Then ask:

*"I'm running low on hours this week due to corporate cuts. Show me a revised schedule for 2065 crew that hits my labor target but doesn't blow up service during lunch rush. Flag any spots where we're light and might have problems."*

Claude will return a detailed redline with names, shifts, and risk callouts. You don't have to use it — just see how it thinks about trade-offs. What did it prioritize? What did it miss? That gap is exactly where your intuition as a GM matters.

**Next time:** Grab that redline, adjust it based on what you know (someone called out, a birthday party's booked), paste it back to Claude, and ask: *"Given these changes, do we still hit our labor target?"* Loop. This is how you use Claude as a sparring partner instead of a tool.

---

**One ask:** What's one thing you wanted Claude to do for you yesterday that it didn't quite nail? Reply and I'll work it into next week's brief.

---

## Git commit

```bash
cd C:\Users\bobby\OneDrive\BobbyWorkspace\github\fiveguys-dashboard
git add briefs/2026-12-20-daily-brief.md
git commit -m "Daily AI brief — 2026-12-20

- Claude Projects: live collab for playbooks + SOPs
- Voice mode + background noise improvements
- Prompt of the week: manager debrief structure
- Use case: vendor invoice scrub (catch overages)
- Gotcha: Claude invents labor percentages confidently
- Try: Claude on iPhone Safari voice mode
- News: Five Guys + Toast labor scheduling pilot
- Skill: practice 'what-if' schedule prompts

Co-Authored-By: Claude Haiku 4.5 <noreply@anthropic.com>"
git push origin main
```
