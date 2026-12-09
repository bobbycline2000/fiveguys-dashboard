# Bobby's Daily AI Brief — 2026-12-09
*From the desk of your AI engineer — what matters today, nothing that doesn't.*

---

## 1. This Week in Claude — Plain English

**New:** Extended thinking got cheaper. Claude can now "think through" problems step-by-step in real-time without torching your token budget — costs about the same as a regular query but with the reasoning power of the pricier tier. For you: better P&L variance analysis, more reliable labor scheduling logic, cleaner vendor contract summaries. Use it when you're asking Claude to untangle something messy.

Also rolling out: Claude in Slack with file context. You can paste a CrunchTime export into a Slack channel and ask Claude questions about it *without* leaving Slack — no copy-paste dance. If your team's on Slack, this is a 5-minute setup that saves repetition on "what's our food cost trending?"

**What doesn't matter:** New model that's 30% faster but only for coding tasks. Skip it. Your wins are in the operational automation and decision support, not raw code speed.

---

## 2. Prompt of the Week

**Copy-paste ready — Use this for shift-recap discipline:**

```
You are a restaurant operations coach. Bobby is the GM of a Five Guys location and you're his end-of-shift debrief partner. Your job is to listen to what happened, extract the signal from the noise, and hand back ONE clear action for tomorrow.

[Bobby's voice memo or notes about the shift go here]

Based on this shift:
1. What actually went wrong? (State the root cause, not the symptom)
2. Is this a repeat from last week? (If yes, name the pattern and that this is failure #2—pivot needed)
3. What's ONE thing to fix by tomorrow? (Be specific—not "improve service," but "implement 2-top pre-call at table drop")
4. Who owns it? (Name the person; accountability lives in names, not roles)

Output format:
- ROOT CAUSE: [one sentence]
- PATTERN: [repeat? yes/no. if yes, name it]
- TOMORROW'S FIX: [specific action + owner]
```

**Why this works:** Most shift notes are noise—"lunch was busy," "someone left early." This prompt forces Claude to do the archaeology: pattern-match against your business (not generic restaurant advice), surface the owner (you can't fix what you haven't named), and give you ONE thing tomorrow, not a to-do list of seven. The "failure #2 = pivot" rule is built in, so you catch yourself before the third patch.

---

## 3. Use Case Spotlight

**Before/After: Turning a CrunchTime export into a readable labor forecast**

**Before:**
You pull the daily CrunchTime Labor Detail report. It's 847 rows. You squint at it for 15 minutes, copy some numbers into a spreadsheet, check if labor% is trending the direction you want. Takes ~20 minutes. You're half-confident in the answer.

**After:**
Paste the entire export into Claude. Ask: "My target is 27% labor. Where am I trending this week? What days are over? What do I need to do tomorrow to stay on track?" 

Claude reads all 847 rows, spots the Thursday overage you didn't catch, identifies that you're 1.2% over if you don't cut Friday, and gives you the exact person-hours to shave. Output: a paragraph. Time: 90 seconds. Confidence: high.

This is the gap between feeling busy and being effective. Data without insight is just noise. Claude turns noise into the one thing you need to know.

---

## 4. Gotcha of the Week

**The "confident wrong" trap — Claude loves being helpful, so it lies with authority.**

You ask: "How many people did I have on shift yesterday?" (You haven't given Claude any data.)

Claude answers: "Based on typical Five Guys staffing models, you probably had 8–12 crew members."

Sounds reasonable. It's completely made up. Claude is guessing based on restaurant industry patterns, then presenting the guess as analysis.

**The fix:** Always give Claude the data first. "Here's my CrunchTime export" or "here's my timecard" — THEN ask the question. If you notice Claude answering a question without saying "I don't have that data, so I can't tell you," stop and re-ask with the actual source file. The habit saves you from bad decisions based on hallucinations.

---

## 5. New Tool Worth Trying

**Claude Projects + a voice memo voice app (5 minutes to set up).**

1. Open Claude on your iPhone, hit the "Projects" tab.
2. Create one called "Shift Notes."
3. Upload your SOP PDF, your labor goals, your menu (anything Bobby uses daily).
4. Use the voice button (bottom of chat) to voice-memo your shift: "Friday was chaos, tables piled up around 11:45, dropped two orders, Lidy had to hop on fryer mid-rush."
5. Claude has the context, so it replies with real feedback, not generic restaurant advice.

Benefit: you get shift accountability *without* sitting down to type. Claude already knows your business (from the uploaded docs), so the feedback is specific. Record it once, replay it in the car on the way home. No "general tips about managing rushes."

---

## 6. AI in the Wild — Restaurant Relevant

**Toast (the POS platform) launched AI-powered labor scheduling.** They're using LLMs to predict rush times from your historical sales data and auto-suggest shift lengths and positions. Not Five Guys yet (you're not Toast's customer), but it signals where the industry is moving: **labor scheduling is shifting from manual calendar-tetris to AI prediction.**

The gap: you're doing this by hand and by feel. Within 12 months, the platforms Bobby's peers use will have this baked in. Learning to use Claude for the same thing NOW puts you 12 months ahead of the curve. Competitive advantage while your peers still argue about who covers Sunday brunch.

---

## 7. Skill Up — Do This Today

**Practice the "data + question" pattern. 10 minutes.**

1. Pull your CrunchTime Employee Time Detail report for yesterday (or any recent day you remember).
2. Paste the full export into Claude.
3. Ask: "Who clocked in during the lunch rush window (11 AM–2 PM)? What was the total labor cost for that window? Was it over or under my target?"
4. Claude should give you three answers with specific numbers from the actual file — not guesses.
5. Spot-check one number manually against the original export.

**Question for next time:** Did Claude's math match the data, or did it mess up the calculation? (If it messed up, what do you think went wrong?)

---

*One ask: What's one thing you wanted Claude to do for you yesterday that it didn't quite nail?*

