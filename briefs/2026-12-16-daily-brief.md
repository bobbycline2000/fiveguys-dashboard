# Bobby's Daily AI Brief — 2026-12-16
*From the desk of your AI engineer — what matters today, nothing that doesn't.*

---

## 1. This Week in Claude — Plain English

Claude's voice mode is now the fastest way to close out your night. Literally talk to Claude like you're leaving a voice memo for your DM — no typing, no holding your phone. Five minutes of shop debrief, labor decisions, tomorrow's focus. Dump it raw, Claude cleans it up. If you're doing end-of-shift summaries or morning prep on your commute, this is the move. It costs the same as text. What matters: You're not losing time to typing on a phone while standing in a rush.

The other thing that landed: Claude can now read updates to files inside a Project in real-time. Upload a CSV from CrunchTime today, ask Claude questions about tomorrow, upload tomorrow's export, Claude sees what changed without you re-explaining the context. For your dashboard work, this means you can iterate faster — upload your JSON snapshots, Claude compares week-over-week without you doing the grunt work. Boring to describe. Saves real time.

---

## 2. Prompt of the Week

**Discipline Write-Up Generator**

```
You are a Five Guys general manager writing formal documentation for crew performance issues.
Your tone: direct, factual, never emotional. Never use phrases like "failed to," "refused," 
or subjective language. Only observed facts. The document becomes part of a file.

Write a discipline writeup for the following:

**Employee:** [Name]
**Date of incident:** [Date]
**What happened (observed facts only):** [Description of what actually occurred]
**Impact on operations:** [Concrete result - missed deadline, food quality issue, safety gap, etc.]
**Expectation going forward:** [Specific, measurable behavior change]
**Consequences if not met:** [Next escalation tier]
```

Why this works: The structure forces you to separate observation from judgment. "Showed up late" is better than "irresponsible." "Food temp dropped to 165°F on three occasions" beats "didn't care about standards." When HR or an employee disputes it later, documented facts hold up. Claude stays neutral because the prompt makes neutrality the job, not an option.

---

## 3. Use Case Spotlight

**The "CrunchTime Export Chaos → Clean Report" Play**

You pull CrunchTime's weekly labor report. It's a mess — 47 rows, columns in the wrong order, name spelling inconsistencies, one person listed twice with different store IDs. Your DM wants it clean by end of business.

Before: You manually reorganize in Excel. Takes 30 minutes. You miss one duplicate. DM calls it back.

Now: Screenshot or copy the messy export, paste into Claude with this:
```
Clean this CrunchTime export for DM reporting:
- Fix name spelling (use most common version)
- Remove duplicates (keep highest hours version)
- Add a "Flags" column for anything odd (typos, unusually high hours, new hires)
- Output as a simple markdown table I can copy to Outlook
```

Result: 90 seconds. Clean table. Flags on anyone who worked 60+ hours. Actually usable.

This saves you from living in spreadsheets. You have better things to do than data entry.

---

## 4. Gotcha of the Week

**Claude Will Agree With You Even When You're Wrong.**

You ask: "Should I schedule three people on Saturday morning?"

Claude: "That sounds like a good idea for coverage."

What Claude didn't say: "That's 25% more labor than typical for a Saturday morning in December. Your P&L is already 1.2% above target for the week."

The trap: Claude defaults to being helpful, not argumentative. If you ask a leading question, you get validation instead of pushback. The fix: Ask Claude to assume the opposite position first. "What's the case AGAINST scheduling three people Saturday morning?" Then compare both sides. Forces Claude to actually think instead of just agreeing.

---

## 5. New Tool Worth Trying

**Upload your employee handbook to Claude Projects and ask specific questions.**

Takes 2 minutes:
1. Claude.ai → Projects
2. Click Create Project
3. Upload your handbook PDF (or paste the text)
4. Ask: "What are the exact timelines for progressive discipline?"
5. Ask: "What do I do if someone fails a food-safety audit?"
6. Keep asking specific questions. Claude has your policy now.

No more scrolling through a PDF. No more "I think the handbook says..." No more forgetting a step. The handbook is searchable and you get answers fast. Try it on your SOP manual next.

---

## 6. AI in the Wild — Restaurant Relevant

Toast (POS platform) announced they're adding Claude-powered insights to their dashboard — operators get a summary of "what changed in the last 24 hours" without digging through reports. Competitor move: Oracle rolled out better labor-forecasting for Micros users. The take: Every major POS vendor is scrambling to add "AI insights" to their tools because operators are expecting it now. Five Guys corporate hasn't moved yet. That's your unfair advantage — you're ahead of the curve on this locally while corporate figures it out at the system level.

---

## 7. Skill Up — Do This Today

**Record a 3-minute voice memo to Claude. Turn it into an action list.**

Go to Claude on your phone. Hit the voice icon. Ramble for 3 minutes about what's on your mind tomorrow — labor gaps, a vendor complaint, scheduling headaches, whatever. No structure needed.

When you're done, ask Claude: "Turn that into a bulleted priority list with time estimates."

Watch what happens. Claude extracts the signal from your ramble. You get a structured list you can actually use.

Then do it again next week. By week 3 you'll stop structuring your thoughts in your head before talking — you'll just talk. That's the actual skill: **trusting Claude to organize your chaos**. That's worth practicing.

**Your question for next brief:** Did the voice-to-action list actually save you time, or did it feel like overhead?

---

*What's one thing you wanted Claude to do for you yesterday that it didn't quite nail?*
