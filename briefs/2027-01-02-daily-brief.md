# Bobby's Daily AI Brief — 2027-01-02
*From the desk of your AI engineer — what matters today, nothing that doesn't.*

---

## 1. This Week in Claude — Plain English

Claude Opus 5.6 and Sonnet 5.6 landed Dec 21, 2026. Same price as before. What changed: Opus is **noticeably better at vision and 3D work** — reads dense charts, builds simulations, generates its own images and video. Sonnet got the speed bump and is now Claude's free default, so you're getting near-frontier intelligence at no cost on claude.ai.

**Why it matters for you:** Your CrunchTime exports, inventory sheets, and sales charts — Claude now reads those with *less* cleanup work on your end. The visual reasoning jump means you could theoretically dump a screen cap of a CrunchTime report and Claude would parse it faster, more accurately. Not revolutionary, but you're paying the same price for measurably smarter models.

The real signal: Anthropic's increased holiday usage limits (2x through Jan 3) — they're confident the models won't break under load. Use that window if you're sitting on automation ideas.

---

## 2. Prompt of the Week

**For: Disciplinary / Corrective Conversation Prep**

```
You are a Five Guys shift leader's coach. I'm about to have a conversation 
with a crew member about [SPECIFIC BEHAVIOR]. My goal is not to fire them—it's 
to correct the pattern and get them back on track.

Here's what happened: [DESCRIBE THE INCIDENT]
Here's the context: [WHEN, WHO SAW IT, ANY PRIOR WARNINGS]
Here's what I've tried: [WHAT YOU'VE ALREADY SAID/DONE]

Write me a 3-minute script I could actually say (not formal, not robotic). 
I need:
1. One sentence that gets straight to the issue—no small talk
2. Why this matters to the team (not corporate speak)
3. One specific thing I need them to do differently
4. What happens if it keeps happening (clear, not mean)
5. One genuine question to see if they have context I'm missing

Keep it real. Keep it short. I'm delivering this in person, not reading a memo.
```

**Why this works:** The prompt forces you to *show* Claude your actual situation, not ask for generic advice. It locks the tone to "actual conversation" instead of "HR template," and the structure (issue → context → what's been tried) gives Claude enough specificity to write something you won't cringe saying out loud. The last element — the question — keeps it two-way instead of lecture-shaped. That's where the behavior actually changes.

---

## 3. Use Case Spotlight

**Spot the Vendor Price Hike Before It Hits**

QSR Magazine ran a story this week: "One VP Caught a Vendor's Price Hike in Time to Save $58k." The operator had a spreadsheet of six months of invoices. What did Claude do? Take those invoices (CSV, PDF, screenshots), ask Claude to:

1. List every line item with unit price and total price
2. Flag anything that increased more than 3% month-over-month
3. Summarize the narrative (which vendors got aggressive, which stayed flat)

Result: They found Sysco bumped protein by 8%, nobody caught it, caught it in draft form before the negotiation happened.

**How to apply to your Five Guys:** Your CrunchTime P&L probably shows COGS by category. Upload the last 13 weeks, ask Claude to flag any percentage swings vs. LY. Takes 90 seconds, saves time spent digging through accounts emails.

---

## 4. Gotcha of the Week

**Claude Will Invent a Plausible-Sounding Number and Present It as Fact**

You ask: "What's the average cost of a Five Guys franchise?"
Claude responds: "Approximately $250,000 to $450,000 in initial capital."

It *sounds* real. It's also wrong half the time, and Claude has no way to know without current data. The franchise website says something different. You quote Claude to a consultant. Now you look sloppy.

**The fix:** Never ask Claude for a specific number you're going to act on or quote without first saying: "Check this against [source I'm about to give you]." Upload the actual PDF/page, then ask the question *with* the source in context. Claude's hallucination risk drops by 80% when the real answer is in the message.

---

## 5. New Tool Worth Trying

**Claude on iPhone — Voice Mode for Your End-of-Shift Recap** (Under 5 minutes to try)

1. Download Claude app on your phone (App Store)
2. Open a new chat
3. Tap the microphone icon at the bottom
4. Say: "I just closed the store. Here's what went wrong today..." and talk for 30 seconds
5. Claude transcribes and responds in a few seconds
6. Tap the speaker icon to hear it back

**Why:** You're tired after close. You don't want to type. Dump it into Claude, get a summary back. Next morning, you've got written notes of yesterday's problems without having written them.

---

## 6. AI in the Wild — Restaurant Relevant

**Starbucks' $6 Billion Food Problem — and Why Claude Matters**

Starbucks is aggressively growing its *food* business. They're selling more grab-and-go sandwiches, pastries, and hot foods than ever. The chain-wide challenge: **food inventory is harder to manage than beverage inventory.** Drinks stay consistent. Sandwiches have a 4-hour shelf life. Pastries expire.

This is where AI becomes real: a QSR operator using Claude to analyze the overlap — what foods sell *best* at *what times* on *which days* — can tighten inventory ordering and cut waste. Starbucks' scale means they can deploy this across thousands of stores. Your store's data is smaller, but Claude works on smaller data sets just fine.

**Takeaway:** If a $30B chain is leaning on data science for food management, your Five Guys inventory decisions should lean on Claude too. It's table stakes now.

---

## 7. Skill Up — Do This Today

**Title:** Extract Today's Biggest Issues Into an Action List

**Do this:**
1. Pick ONE thing you know is broken or inefficient at the store right now (labor scheduling, food waste, customer complaints — anything)
2. Open Claude
3. Paste this:
   ```
   I'm [shift lead / GM] at a Five Guys in Louisville. Here's what's 
   frustrating me right now: [DESCRIBE THE PROBLEM IN 2-3 SENTENCES]
   
   What's the simplest first step I could take this week—not next month, 
   this week—to start fixing this? One specific action.
   ```
4. Read Claude's response
5. Screenshot it and text it to yourself (so you don't lose it)

**What to notice:** Did Claude's first suggestion make you go "oh, I could actually do that" or "yeah, but…"? If it's the second reaction, you've just figured out the *real* constraint. Write that down.

**Your question for next brief:** What problem did you choose, and what did Claude suggest? What blocked you from doing it?

---

*One ask: What's one thing you wanted Claude to do for you yesterday that it didn't quite nail?*
