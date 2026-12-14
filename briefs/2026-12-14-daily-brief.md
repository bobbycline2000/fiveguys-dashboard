# Bobby's Daily AI Brief — 2026-12-14
*From the desk of your AI engineer — what matters today, nothing that doesn't.*

---

## 1. This Week in Claude — Plain English

Claude's latest reasoning model (Opus) is hitting harder on multi-step problems—which matters for you because it can now untangle a messy CrunchTime export in one pass. Pulling labor variance, food cost gaps, and schedule conflicts used to need three separate prompts. Now it's one shot. 

Voice mode is also live across iOS and web—meaning you can dictate end-of-shift recaps and have Claude turn them into action items while you're locking up. No typing. That's worth trying today.

The practical win: less prompt engineering, faster answers on operational questions. You're not hunting for the right angle anymore; Claude finds it.

---

## 2. Prompt of the Week

**Use this for end-of-shift recaps:**

```
You are Bobby Cline, GM of Five Guys Store 2065 in Louisville. 
I'm going to give you a voice memo or note of things that happened today.

Your job: Extract three things.
1. What went right (be specific—names, numbers, behavior)
2. What broke or needs fixing (root cause, not just the symptom)
3. One action for tomorrow (who does what, by when)

Format as a team note I could post on Teamworx or email to Crystal.
Keep it under 100 words. No fluff. Use first names only for crew.

Here's today's recap:
[paste your note or transcript here]
```

**Why this works:** It gives Claude your voice and your context upfront, so it doesn't have to guess at what matters to a Five Guys GM. The three-part structure forces you to separate signal (what matters) from noise (what everyone vents about). And the 100-word cap keeps it actionable—long recaps don't get read.

---

## 3. Use Case Spotlight

**Before:** You get a CrunchTime Excel export with 47 rows of labor data. Hours are in one column, actual vs. theoretical in another, and the variance explanation lives in someone's email from 3 days ago.

**After:** You paste the export + the email into Claude and ask: *"Which days are red flags and why? What's the story I should tell Crystal?"* 

Claude gives you 4-5 bullet points with the narrative already threaded together—no cross-referencing, no detective work. You print it, walk into the meeting, and you're the person who actually understands the numbers instead of the person drowning in them.

---

## 4. Gotcha of the Week

**The Trap:** Asking Claude "What should I do about labor?" and getting a generic answer because you gave it nothing to work with.

**Why it happens:** Claude can't read your mind. If you give it no context, it defaults to textbook answers (hire better, train harder, reduce hours—all correct, all useless to your specific situation).

**The Fix:** Always lead with YOUR situation. *"My labor % is 28.6%, target is 27%, and we're up $3k in sales week-over-week. Where's the variance coming from and what's the one move?"* Now Claude has actual numbers to reason about. Now it tells you something you don't already know.

---

## 5. New Tool Worth Trying

**Claude Projects + Your Safety Manual**

You have an employee safety manual somewhere. Find it (SOP doc, PDF, whatever). 

1. Go to https://claude.ai/projects
2. Click "Create project" and name it "2065 Ops"
3. Click the + button and upload your manual (PDF or word doc, doesn't matter)
4. Ask: *"I have a crew member hurt their hand at the slicer. Walk me through the incident response steps from the manual."*

Claude reads your manual and gives you the exact steps. Try it right now—takes 3 minutes, and you'll see why this beats hunting through a binder.

---

## 6. AI in the Wild — Restaurant Relevant

**Toast (the POS company) announced their AI assistant for QSR managers.** It watches your day—orders, labor, discounts, comps—and surfaces anomalies. Five Guys doesn't use Toast, but the pattern is real: every major POS is moving toward "alerts when something is weird" instead of "you dig through reports and hope you spot it."

The win for independent operators like you: Claude already does this for free if you feed it the data. You don't need a Toast license to get Toast-level smarts. You just need to ask the right questions of the exports you already have.

---

## 7. Skill Up — Do This Today

**Your exact task:** 

Pull your most recent CrunchTime labor report (the one with actual vs. theoretical, hourly breakdown). Open Claude and paste this exact prompt:

```
Here's last week's labor data for Store 2065:

[paste the data]

Which day had the biggest variance from target and why? 
Give me one sentence and then one specific action I can take this week.
```

Then ask the follow-up: *"If I wanted to hit 27% next week, what hour of day do I need to focus on?"*

**What to notice:** Claude will probably point to something you didn't see in the report. That's the signal. Jot down what it was. Tomorrow I'll ask you what you found—you're building a data instinct that way.

---

**One ask:** What's one thing you wanted Claude to do for you yesterday that it didn't quite nail? (Reply here or drop it in the team note.)
