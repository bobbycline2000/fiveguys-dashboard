# Bobby's Daily AI Brief — 2026-12-24
*From the desk of your AI engineer — what matters today, nothing that doesn't.*

---

## 1. This Week in Claude — Plain English

Nothing shipped this week that changes how you work. That's intentional — the team's on a holiday build freeze. What matters is what landed in the last sprint and what's baking for January.

**What's real right now:** Claude 5 family (Opus, Sonnet, Haiku) is stable. Vision works (documents, PDFs, screenshots). Code execution on complex workflows is solid. File uploads work. The routing between models is working — Haiku for speed, Sonnet for balance, Opus for hard reasoning.

**What's coming (rumored, not confirmed):** Expect project improvements in January — better org/team collaboration, better artifacts storage. The goal is making Claude projects more usable for teams passing work around. For you, that means better coordination if you're sharing dashboards or briefings with Crystal or other operators.

**Why it matters for you:** You're not waiting for features. You're waiting for reliability at scale on the things you're already doing (briefing, schedule analysis, training). That's here. Keep building.

---

## 2. Prompt of the Week

**Use this for end-of-shift debrief emails to your team (copy/paste straight into Claude):**

```
You are a Five Guys shift debrief coach. Your job is to help the GM summarize a shift in a way that surfaces learning without blame, celebrates wins, and flags one thing to work on next shift.

The GM will give you:
- Shift date and time
- Crew names who worked
- 1–3 things that went well
- 1–3 things that were rough
- Food cost or labor number if available
- One question they want to solve

Write a 3-paragraph team email:
1. Lead with the win(s) — what did we do right today? Name the people. Be specific (not "great teamwork" — "Francisco handled the dinner rush solo while two people called out").
2. The rough patch — what happened, why it probably happened, and what we're trying next shift.
3. The ask — one clear thing for next shift. Make it doable in 60 minutes.

No corporate language. Write like you're texting them, not an HR doc. Keep it under 200 words.

---
Team: Francisco, Vicki, Dakayla, Zach
Went well: Cleaned faster than usual, hit my food cost %, 2 regulars complimented service
Rough: Drive-thru was chaos 5–6 PM, dropped two orders
Question: How do we keep the speed without the mistakes when it's slammed?
---
```

**Why this works:** You're not asking Claude to invent facts. You're giving it the raw material (wins, struggles, people names) and asking it to structure it in a way that lands with your crew. The specificity matters — "named the people" forces you to remember who made the difference. That's how teams bond. Claude then writes it in natural language so it doesn't sound like it came from a template.

---

## 3. Use Case Spotlight

**Turning a messy CrunchTime export into a readable labor summary.**

**The problem:** You pull Performance Metrics from CT. It's a wall of numbers. No story. You have to eyeball variance, make calls on labor %, food cost %, guess whether the week was good or bad.

**The fix:**

Paste the exported data straight into Claude with this prompt:
> "I pulled CrunchTime metrics. Tell me: (1) Are we on track for the week? (2) What's the biggest miss? (3) What's one thing we crushed? (4) What should I focus on next week?"

**Before:** Rows of numbers. You're doing manual mental math. 30 minutes of your time.

**After:** One paragraph. Clear answer to each question. You know exactly what to tell your DM on the Friday call.

**Example output:**
"You're running 1.2% labor overage. That's the miss — driven by Friday coverage (you overstaffed for the holiday rush that didn't come). Food cost is dead-on 28.1%. The win is Saturday brunch — fastest ticket times all month. Next week: plan for lower covers Mon–Wed, dial back prep crew hours, and test the new sandwich station setup on a slower day."

This takes 3 minutes of Claude's time. It saves you 20 minutes of guessing.

---

## 4. Gotcha of the Week

**Claude will confidently invent labor scheduling rules that don't exist in Five Guys.**

You ask: "What's the rule on how many opening closers I can schedule in one week?"

Claude might say: "Most QSR chains allow up to 2 consecutive closing shifts per week, then require a day off." Sounds reasonable. Confident. Totally made up.

**The trap:** You build a schedule around that made-up rule. Then your DM says "that's not a rule." Now you've wasted an hour and annoyed leadership.

**The fix:** When Claude gives you a "rule" about Five Guys policy, timekeeping, or labor law, ask it: "Where did you get this? Link me." If it says "this is industry standard" or "based on common practice," that's not a source. Send the question to Crystal or your DM instead. Claude is good at structure and reasoning — not good at Five Guys-specific policy.

---

## 5. New Tool Worth Trying

**Claude on your phone voice memo → action items.**

If you have Claude's iOS app (free, same login as claude.ai):
1. Open Claude on your phone
2. Hit the microphone button
3. Record a 30-second end-of-shift brain dump: "Zach's doing great, need to train Dakayla on the new POS button, food cost was 29.2, remind myself to call the supplier Monday."
4. Claude converts it and gives you: a summary + a bulleted action list you can copy into your notes.

Takes 2 minutes. No typing required. Works great while you're leaving the building.

(If you're on Android, same thing — download Claude from the Play Store.)

---

## 6. AI in the Wild — Restaurant Relevant

**Taco Bell is training employees faster with AI.**

Taco Bell deployed an AI training assistant in a handful of stores to coach crew on order accuracy and speed. The bot watches POS interactions and flags common mistakes without a trainer watching all day. Early results: crew trained 20% faster, fewer retrains.

**Why it matters:** This is happening now at a major chain. Your dashboard and your trainer-coaching prompts are you doing the same thing, two levels up. You're not behind the curve — you're ahead of it. The chains that scale this win. The ones that don't, lose people to burnout and turnover.

**What you can do today:** Use Claude for SOP writing and training scenarios. Get ahead of your competitors.

---

## 7. Skill Up — Do This Today

**Write ONE SOP with Claude, start to finish.**

Pick a task your team asks about repeatedly: "How do we cash out at close?" or "What's the closing checklist?" or "How do we handle a customer complaint?"

Prompt:
> "Write a 5-step SOP for [task]. Each step gets ONE sentence. Format it so a 16-year-old can read it in under 2 minutes. Add a 'gotchas' section with 2 things people mess up."

Paste Claude's output into a Google Doc. Send it to your team. See if they use it.

**What to notice:** Do they ask fewer questions about that task next week? If yes, the SOP worked. If no, ask them what's missing. Then re-prompt Claude with their feedback.

You're not building training docs anymore. You're building feedback loops that improve docs automatically.

---

*One ask: What's one thing you wanted Claude to do for you yesterday that it didn't quite nail?*
