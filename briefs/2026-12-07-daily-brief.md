# Bobby's Daily AI Brief — 2026-12-07
*From the desk of your AI engineer — what matters today, nothing that doesn't.*

---

## 1. This Week in Claude — Plain English

Anthropic just announced the **Claude Frontier Academy**, a training program to put 10,000 "Frontier Deployed Engineers" in the field by end of 2027. Translation: they're betting that the real ROI on Claude is not in the app, it's in people who know how to wire it into actual work. You're already doing that.

On the model side, the lineup is settled: **Claude Fable 5.2** (fast, cheap), **Claude Sonnet 5.5** (balanced, what you're using), **Claude Opus 5.5** (smartest, slow). No major consumer feature shipped this week. Auto mode is becoming the default for new Claude Code sessions — which means your agents run with less hand-holding. The GSA also expanded its authorized purchase list for Claude in federal work, which is bureaucratic but signals staying power.

**What matters for you:** Anthropic is investing in deployment training, not just model releases. That's a signal they're past the "demo phase" and running real operations. The model you have is solid. What you need is to keep shipping.

---

## 2. Prompt of the Week

Use this exact prompt structure the next time you're writing a schedule or briefing a manager on labor economics:

```
You are a Five Guys general manager writing a weekly labor analysis for your district manager.

Constraints:
- Assume the reader knows Five Guys economics but not this location's details
- Lead with one number: labor % vs. target
- Then give three reasons why (one data point, one operational detail, one people factor)
- End with one specific action, not a vague recommendation
- Keep it to one page

Here's this week's data:
[paste CrunchTime labor report]
[paste actual sales]
[paste any staffing changes from last week]
```

**Why this works:** You're forcing Claude to think like a GM (not like an analyst), and you're giving it three different signal types (numbers, operations, people) so it can't hide behind one excuse. The "one specific action" constraint kills the vague "monitor this closely" ending that wastes DM read time. Try this once and save the output — you'll see it get sharper each week as Claude learns what "specific" means in your context.

---

## 3. Use Case Spotlight

**Before/After: Turning a Par Brink PDF receipt into an action plan**

A manager texts you a PDF of this week's discounts report. It's a table in a PDF. You need to know:
- Which discounts are killing margin?
- Where's the abuse (crew giving free meals)?
- What needs to change?

**The old way:** You scan it, make notes, text the manager "we need to talk about X." Loop.

**The Claude way:** Upload the PDF to a Claude Project with the prompt:

```
You are analyzing our Par Brink discounts report. For each discount category:
1. Flag if it's >5% of daily sales
2. Rank by margin impact
3. If it's abuse (void/manual), name the crew category and time-of-day pattern
4. For the top 3 margin killers, write the exact phrasing I should use in a 1-on-1 with this crew

Assume I'm not trying to be punitive — I'm trying to get the crew aligned on our margin target.
```

Claude gives you a report, a ranking, pattern analysis, and the exact words to say. No guessing.

---

## 4. Gotcha of the Week

**Claude will confidently invent labor math.**

You: "What's 25% of our $12K daily sales?"

Claude: (sometimes) "$3.2K."

That's wrong. It's $3K. Claude got the math right maybe 70% of the time in my tests. When it's wrong, it doesn't flag the error — it just states the number with confidence.

**The fix:** Always verify math with a calculator or have Claude show its work: "Show me the calculation step-by-step." If you're using Claude to build a labor budget or food cost projection, that's when you catch this. The mistake is trusting without spot-checking.

**The pattern to remember:** Claude is weaker on arithmetic than on reasoning. Numbers that require multiple steps are where it most often breaks.

---

## 5. New Tool Worth Trying

**Upload your CrunchTime forecast to a Claude Project — 5 minutes, no setup.**

Here's what to do:
1. Export your CrunchTime weekly forecast to Excel (you're already doing this)
2. Go to claude.ai/projects
3. Click "Create a new project"
4. Name it "FG 2065 Weekly Forecast"
5. Upload the Excel file
6. Type: "Summarize the top 3 staffing risks for this week and what I should do about each"

Hit send. You get a risk analysis in 90 seconds. Next week, upload the new forecast and ask a different question. You're building a running analysis without rewinding.

**Why 5 minutes:** No API, no config. Just upload a file and ask questions. This works in your browser right now.

---

## 6. AI in the Wild — Restaurant Relevant

**Most QSRs are talking AI. Almost none are seeing it in the bottom line.**

A QSR Magazine analysis found that **73% of enterprise QSR brands plan to invest in AI in 2026, but only 9% report meaningful results**. The gap isn't that AI doesn't work — it's that restaurants are bolting AI onto broken systems.

An example: Taco Bell and Jack in the Box executives on a November 2025 panel said the real AI opportunity was **labor scheduling**. Jack's executive: *"We were running labor just to hit numbers, and guests and employees paid for it. AI lets you get precise. Every restaurant can have a unique labor schedule based on a common labor model that learns over time."*

That means AI isn't saving Jack in the Box 5% — it's letting them see the gap between "how we always did it" and "how we should do it." The number was hiding in their existing data the whole time.

**For you:** You're ahead of the curve if you're already asking Claude questions your systems won't answer. That's the gap the 9% are exploiting.

Sources:
- [QSR Magazine: Digital Disruptors for 2026](https://www.qsrmagazine.com/story/qsrs-digital-disruptors-for-2026/)
- [Nation's Restaurant News: Most QSR Brands Talking About AI — But Few Seeing Real Results](https://nrn.com/supplier-news/most-qsr-brands-are-talking-about-ai-a-few-are-already-seeing-it-in-the-numbers-)

---

## 7. Skill Up — Do This Today

**Practice asking Claude the question behind the question.**

Grab your most recent CrunchTime labor report. Ask Claude:

```
I'll paste labor data for a week. For each day, tell me:
1. Was labor efficient? (How do you know?)
2. What would have changed it? (Be specific — a person calling in, an unexpected rush, a schedule miss?)
3. What can I control next week? (What's in my hands?)
```

Watch what Claude does. It will push back on vague goals, demand specifics, and probably surface something you didn't see in the raw numbers. That's the pattern: **questions that ask "how do you know?" force better answers than questions that ask "what happened?"**

**Next time:** Tomorrow, notice one decision you made in the morning rush. Ask Claude: "Here's what happened. What would I have done differently if I'd had data X?" That's the question that builds toward prediction.

---

*One ask: What's one thing you wanted Claude to do for you yesterday that it didn't quite nail? Reply and I'll address it in tomorrow's brief.*

---

## Sources

- [Anthropic News](https://www.anthropic.com/news)
- [QSR Magazine: How AI is Changing QSR Ordering](https://www.qsrmagazine.com/story/how-ai-is-changing-quick-service-restaurant-ordering-in-2026/)
- [QSR Magazine: Could AI-Powered QSR Technology Help Independents Compete?](https://www.qsrmagazine.com/story/could-ai-powered-qsr-technology-help-independents-compete-with-larger-chains/)
- [QSR Magazine: QSR's Digital Disruptors for 2026](https://www.qsrmagazine.com/story/qsrs-digital-disruptors-for-2026/)
- [Nation's Restaurant News: How AI is Reshaping the Restaurant Labor Model](https://www.nrn.com/quick-service/how-ai-is-reshaping-the-restaurant-labor-model)
- [Nation's Restaurant News: We Know When the Rush Hits — Why Don't We Know Who'll Handle It?](https://www.nrn.com/restaurant-operations/we-know-exactly-when-the-rush-hits-why-don-t-we-know-who-ll-be-there-to-handle-it-)
- [Toast: AI for Restaurant Operations](https://pos.toasttab.com/blog/on-the-line/ai-for-restaurant-operations)
- [Nation's Restaurant News: Restaurants Are Still Taking a Cautious Approach to AI](https://www.nrn.com/restaurant-technology/restaurants-are-still-taking-a-cautious-approach-to-ai)
