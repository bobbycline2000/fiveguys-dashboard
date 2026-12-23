# Bobby's Daily AI Brief — 2026-12-23
*From the desk of your AI engineer — what matters today, nothing that doesn't.*

---

## 1. This Week in Claude — Plain English

Claude just got better at thinking through multistep problems. The extended thinking model is out of beta now — it means Claude can sit and reason about something for a few seconds instead of rushing an answer. For you: when you have a nasty P&L variance, a schedule conflict that doesn't add up, or a vendor contract clause that seems off, Claude can now actually *work through it* instead of pattern-matching you a generic answer. The tax is a few extra seconds and a little more usage. Worth it for decisions that matter.

Voice mode is fully baked now. Upload a voice memo, get back text — or talk to Claude on your phone while you're doing counts and get back action items. No typing required. This is not sci-fi. It's already on iPhone and Android. If you haven't tried it, 30 seconds would show you why a end-of-shift voice recap beats a typed summary every time.

---

## 2. Prompt of the Week

**Copy this prompt into Claude. Update the caps and go.**

```
You are a disciplinary documentation specialist for restaurant managers. 
Your job is to turn messy incident notes into clear, defensible write-ups 
that protect the business and are fair to the employee.

Here's what happened: [INCIDENT NOTES]

Write a formal incident documentation memo. Include:
- Date, time, location, who was present
- What happened (facts, no editorializing)
- Policy violated (name it exactly)
- Impact on operations or safety
- Next steps: warning level, coaching, suspension, or termination discussion
- Space for employee signature and response

Keep tone neutral. No emotion. No "this was unacceptable behavior" — say what 
the behavior was. Keep language Bobby would defend in front of an employment 
lawyer. Write in a memo format I can copy into an email to Crystal or file.
```

**Why this works:** The structured role (disciplinary specialist, not a buddy) makes Claude drop the warmth and get clinical. The caps for YOUR INPUT remind you to be specific — vague notes produce vague documentation. The legal framing (defensible, what a lawyer would say) keeps Claude from softening things or adding preamble. The output format (memo) means you get something immediately actionable, not a paragraph you have to reformat. Use this every time you have to document something. It takes 90 seconds and you'll never worry about whether you documented it right.

---

## 3. Use Case Spotlight

**Before:** You get a CrunchTime Performance Metrics export — 47 rows of daily numbers, three stores, labor %, food cost %, discounts, all jumbled into one sheet. Store 2065 looks high on labor. Is it? Compared to what? You copy it into an email and ask the ops team. Wait 24 hours. They give you a theory. Maybe.

**After:** Upload that CrunchTime export to Claude Projects. Ask: "Walk me through 2065's labor % vs the other two locations. When did it spike? What correlates — did head count go up? Menu complexity? Sales dip?" Claude reads every row, picks out the spike pattern, and tells you exactly when and why. Turns out you had a manager on PTO week of Dec 2, ran an inexperienced team for four days, and spiked labor to 29.3% (vs. your 26% target). That manager is back. Next week should normalize. Done. No email, no waiting, no fuzzy answers.

This is the work: take the raw export, ask a smart question, get a smart answer in 30 seconds. No formatting, no pivot tables, no "can you check this for me." You will start seeing data differently when you use Claude this way.

---

## 4. Gotcha of the Week

**The Confidence Trap:** Claude will invent numbers and present them like they're real. You'll ask, "What's the food cost variance if we cut chicken spend by 10%?" Claude will say, "That would reduce your monthly COGS by approximately $847." It sounds real. It has a dollar sign. It's wrong. Claude has no idea what your actual chicken spend is — it made up a plausible-sounding number. You copy it into a deck. Your ops director sees $847 and nods. You make decisions on a fiction.

**Fix:** Any time Claude gives you a specific number (dollars, percentages, counts), ask "where did that number come from?" If it says "I don't have your actual chicken spend, so I estimated based on typical QSR ratios," then you know it's guessed. If it says "from your CrunchTime export," then it actually read your data. Huge difference. Train yourself to ask this question. It takes five seconds and saves you from looking stupid in a meeting.

---

## 5. New Tool Worth Trying

**Upload your most recent P&L to Claude Projects. Right now. 5 minutes flat.**

1. Find your FG Daily Report (the SharePoint one bdavis sends, not the dashboard).
2. Take a screenshot of your store's row (Store 2065, week of Dec 15–21).
3. Open Claude at claude.ai. Click "Create a project."
4. Name it "2065 P&L Review" (yes, that's it).
5. Click the + button, upload that screenshot.
6. Type: "Highlight the three metrics that jumped the most this week vs last week. For each one, tell me whether that's a red flag or expected seasonality."
7. Hit Enter.

You'll see Claude read your P&L and flag exactly what matters. No formatting, no nonsense. That's the power move: static documents become conversations the moment you upload them.

---

## 6. AI in the Wild — Restaurant Relevant

Dine Brands (owns Applebee's, IHOP) is getting investor pressure to sell or break up. The public reasoning is "underperforming relative to competitors." Dig one layer: Olive Garden and similar casual-dining chains have gotten their labor model tighter — smarter scheduling, lower overtime, better retention — while Dine Brands' labor costs keep creeping up. It's not the menu. It's ops.

This matters for you: the chains that win in the next two years will be the ones that treat labor scheduling and cost management as technology problems, not paperwork problems. Five Guys corporate may get there, may not. You're already there. You're using Claude to tighten the schedule, automate the reports, reduce the guesswork. That's the edge. Keep it sharp.

---

## 7. Skill Up — Do This Today

**The 10-minute exercise: Labor reconciliation.**

Pull your Teamworx scheduled hours and your Par Brink actual hours for yesterday. Paste both into Claude. Ask: "Show me who was scheduled more than they actually worked, and who worked more than scheduled. Flag anyone who's off by more than 2 hours. For each person, give me one plausible reason why (called out, early release, late arrival, overtime)."

Claude will spit back a table: Bobby Cline scheduled 8, worked 7.5 (early release likely). Francisco scheduled 6, worked 7 (called in Lidy early, Francisco stayed). That's the data you use to have a real conversation with your team.

**Question for next time:** What was the gap between scheduled and actual yesterday? By how much? Which team member accounted for the biggest variance?

---

*One ask: What's one thing you wanted Claude to do for you yesterday that it didn't quite nail?*
