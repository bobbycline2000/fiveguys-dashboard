# Bobby's Daily AI Brief — December 3, 2026
*From the desk of your AI engineer — what matters today, nothing that doesn't.*

---

## 1. This Week in Claude — Plain English

Claude Fable 5.2 and Claude Mythos 5.2 are live (announced Nov 9). Fable is the speed tier — think fast drafts, day-to-day tasks, cheap tokens. Mythos is the powerhouse — research, complex reasoning, the heavy lifting. The real consumer win: both run faster than before. If you've been using Claude for shift recaps, schedule drafts, or vendor conversations, Fable is now your play for speed — same quality, lower cost. Mythos is for when you're pulling data out of a tangled CrunchTime export or building the quarterly P&L summary. The upgrade isn't flashy, but speed + cost is how AI becomes genuinely useful for ops work. It stops being "neat tool" and starts being "this saves me 20 minutes every day."

---

## 2. Prompt of the Week

**For: Writing the weekly schedule brief to your GM or DM**

```
You are a Five Guys General Manager writing a weekly labor forecast brief to your District Manager.

Role: Confident, specific, backed by numbers. No fluff.

Constraints:
- Lead with exceptions, not normal weeks
- If labor is trending up, name the reason (holiday week, event, training cycle)
- Only surface alerts for >3% variance from plan
- End with a single recommendation, not a list

Format:
---
**Week of [DATE]**
Forecast: [X]% of sales. Plan: [Y]%. Variance: [+/-Z]%

Exception: [What's different this week]
Reason: [Why]
Impact: [What it means for the week]

Recommendation: [One specific action]
---

Your numbers: [paste last 4 weeks of labor data here]
```

**Why this works:** The constraint-first structure forces you to skip the noise and lead with signal. DMs read 50 of these a week — the ones that surface variance early + recommend action get action. You're teaching Claude that every brief he writes needs a clear decision point, not just a summary. That discipline carries into every other writing task you give him.

---

## 3. Use Case Spotlight

**Taking CrunchTime performance variance data and surfacing the actual problem.**

**Before (messy):**
You export Performance Metrics from CrunchTime. It's columns of numbers: Actual Labor, Theoretical Labor, Variance %, Food Cost Actual vs Forecast, Void %, Customer Count, Sales/Labor Hour. You stare at it. Numbers are red-flagged but you're not sure what to fix first.

**After (sharp):**
Paste that spreadsheet into Claude Projects (the files section) and ask: "What's the top 3 problems I should fix this week, ranked by impact on labor cost?"

Claude reads the variance data, finds the pattern — maybe void % jumped 2.4% and labor %'s up 1.8%, which means people are working more hours to produce the same sales. That's a training + documentation problem, not a scheduling problem. OR food cost is up 3% while customer count is flat, which means you're giving away portion size or receiving quality dropped. Claude surfaces the root-cause hypothesis in 30 seconds. You focus on the right fix, not all of them at once.

**Real example:** A Five Guys owner found that their "high labor weeks" were also high void weeks. They thought they needed more crew. Claude reading the data said "Actually, your mistake rate and waste are correlated — fixing the training/process gap probably fixes both." Labor went down. Waste went down. Same crew.

---

## 4. Gotcha of the Week

**Claude will confidently invent a number if you ask a vague question.**

You: "What percentage of Five Guys stores are franchised?"

Claude might say: "Approximately 92% of Five Guys locations are franchised" — with no hesitation. The real answer is that's close but neither of us verified it just now. And if you paste that into a report or a conversation with your DM, you've just stated fiction as fact.

**The fix:** Always ask Claude to cite his source when you need a number. "Find this number and tell me where you found it" is different from "What's the number?" The first one makes him admit he's reasoning from training data, not looking it up. For anything that goes in a report to your DM or Crystal, verify one spot-check number before trusting the rest.

---

## 5. New Tool Worth Trying

**Claude on iPhone — voice mode for end-of-shift recaps in under 2 minutes.**

**How:**
1. Download Claude app on iPhone (free)
2. Open a new chat
3. Tap the microphone icon (bottom right)
4. Say: "Here's today's shift recap. We did $4,200 in sales, had 2 call-outs, food cost was solid, but drive-thru line got backed up 3 times. Void rate looked high on burgers. What should I watch tomorrow?"
5. Claude transcribes + analyzes in real-time

Takes about 90 seconds to get a 2–3 point action list back while you're walking out the door. The speed is real. No typing, no friction. If you close out each shift with a voice memo, you're ahead of 90% of managers.

---

## 6. AI in the Wild — Restaurant Relevant

**Cracker Barrel returned to positive same-store sales this quarter — first time since the rebrand controversy.**

What matters for you: They spent 18 months fixing ops execution (consistency, speed, cleanliness, staff training). The board kept asking "when will AI help?" and the CEO's answer was blunt — "Not yet, we're fixing the basics first." Once ops is tight, then tech compounds the advantage. The lesson: don't layer AI on top of broken process. Fix the process first, then automate the measurement. Cracker Barrel proved that order works. Five Guys is in a good position for this — ops discipline is already there.

---

## 7. Skill Up — Do This Today

**Practice asking Claude to do your compliance work.**

**Exact prompt to type:**
"I need to write a one-page reminder to my crew about end-of-shift procedures. Focus on: not leaving ovens unattended, logging waste accurately, and signing off on the daily safety checklist. Tone: direct, no sugar-coating, 1-page max. Include space for signatures."

**What to watch for:** Claude will give you a template. The question for you: Is the language how YOU would say it, or does it sound like a corporate memo? If it sounds stiff, tell Claude: "Make this sound like it's coming from the GM, not HR." That's the feedback loop that teaches Claude your voice.

**Tomorrow's question:** Did your crew actually read it differently when it was in your voice vs. the template? That'll tell you how much tone matters for adoption.

---

*One ask: What's one thing you wanted Claude to do for you yesterday that it didn't quite nail?*

---
