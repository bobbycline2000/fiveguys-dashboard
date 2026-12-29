# Bobby's Daily AI Brief — 2026-12-29
*From the desk of your AI engineer — what matters today, nothing that doesn't.*

---

## 1. This Week in Claude — Plain English

You're at the moment where AI tooling stops being "experimental" and starts being boring infrastructure — which is good. That means it works. The latest wave isn't flashy new models; it's Claude scaling to handle longer conversations and bigger files without hiccups, and voice mode maturing enough that you can actually talk to Claude the way you talk to your team. For a franchise operator, boring is exactly what you want.

One real shift: Claude Projects are now where most people do actual work. It's not a novel feature anymore — it's just where you put your SOPs, your labor templates, your vendor contracts, and you don't have to re-explain context every session. If you're still copy-pasting the same brief template every week, you're leaving 20 hours a year on the table.

---

## 2. Prompt of the Week

**Use this for end-of-shift debrief emails to your manager. Copy-paste directly:**

```
You are a Five Guys franchise operator writing a brief to your District Manager 
at the end of a shift. Your goal is not to report every detail — it's to flag 
three things: what went well, what broke, and what needs DM attention.

Format:
✓ POSITIVE (1–2 sentences. What worked today?)
⚠ ISSUE (1–2 sentences. What broke or went sideways?)
→ DM ACTION (1 sentence. What do I need from DM or corporate to fix it?)

Keep it tight. DM reads 30 of these a week.

Actual shift details:
[PASTE YOUR NOTES HERE]

Write the brief now.
```

**Why this works:** You give Claude a role (operator writing to DM), a constraint (tight format, three things only), and you show it what good looks like (the template). That architecture teaches Claude to skip the fluff and hit signal. The DM reads it in 20 seconds instead of a wall of text.

---

## 3. Use Case Spotlight

**Before:** You get a CrunchTime export with 40 columns. Hours, labor %, food cost %, discounts, comps, void %. All noise until you know what to look for.

**After:** Paste the export into Claude. Tell it: *"Show me which metrics moved the most this week compared to last week. Flag anything that's outside the normal range for us."* Claude filters the signal, compares trends, and surfaces the two or three things actually worth investigating.

Real example: Food cost bounced 2% week-over-week. Looked scary until Claude showed you the comp rate also jumped 1.8% — which explains it. No mystery, no false alarm. Just the facts. That's what Claude is best at: filtering your data for what changes matter.

---

## 4. Gotcha of the Week

**The confidence trap:** Claude will generate numbers that sound authoritative and are completely wrong. You'll ask "What's the average tip percentage across QSR?" and Claude will tell you 18-22% with the kind of certainty that makes it feel true. But it's not measuring anything real — it's pattern-matching. You'll copy that number into a spreadsheet and pass it to your DM and suddenly you look like you didn't do homework.

**The fix:** Treat Claude as a *question-answerer*, not a *fact-teller*. Good question: "Given that my average ticket is $15 and my tip average last month was $2.14, what's my tip %?" Claude calculates that (14.3%). Bad question: "What should my tip % be?" Claude guesses.

When you need a real number, source it yourself or ask Claude to help you find the source. Don't accept its first answer as fact.

---

## 5. New Tool Worth Trying

**Upload a PDF to Claude Projects.** Here's exactly what to do:
1. Open claude.ai → new Project
2. Click "+" in the left panel → "Upload files"
3. Pick your most recent employee handbook, your POS manual, or your training checklist
4. Close it and type in the chat: *"Summarize the key responsibilities from this doc in a checklist I can use at shift close."*

Done. Claude now has your document as context and can answer questions about it every time. Five minutes. Try it on your next ops manual.

---

## 6. AI in the Wild — Restaurant Relevant

**Toast (the POS company) announced their AI receipt analyzer** — a feature that reads photos of competitor receipts and flags pricing, combo offers, and what's selling. It's part of their broader "competitor intel" push into labor scheduling and pricing. Five Guys corporate isn't publicly moving that fast, but the smart operators (and the mid-tier chains) are already using Claude to do the same thing. You take a photo of a Chick-fil-A receipt, ask Claude what you notice about their pricing and portion strategy, and you get intel in 30 seconds.

The play: Don't wait for corporate to build this. You can do it yourself with Claude and a camera phone. That's a real edge.

---

## 7. Skill Up — Do This Today

**Practice asking Claude for a decision, not just data.**

Prompt: *"I have three truck drivers interested in delivery partnerships. Driver A: 15 years experience, wants $X per route. Driver B: 3 years, wants $Y, can do 2x the volume. Driver C: 1 year, wants $Z, local only. I need one. What would you do and why?"*

Then actually read how Claude thinks through the trade-offs. What matters: cost, volume, reliability, or local knowledge? Claude will make a recommendation and show its reasoning. Your job is to notice whether it's reasoning well or missing something you care about. That's how you get better at using it.

**Question for next time:** Which driver did Claude recommend, and did you agree?

---

*One ask: What's one thing you wanted Claude to do for you yesterday that it didn't quite nail?*

---

## Save and Push

Task: Save this brief and push to origin.
