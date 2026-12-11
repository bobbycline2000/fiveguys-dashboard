# Bobby's Daily AI Brief — 2026-12-11
*From the desk of your AI engineer — what matters today, nothing that doesn't.*

---

## 1. This Week in Claude — Plain English

Claude just got three new power models this fall, and they matter in different ways. **Fable 5.2** is the speed runner for high-volume work — summarizing PDFs, batch parsing CSVs, running repetitive tasks where accuracy matters but complexity doesn't. **Opus 5.5** is the agentic workhorse; it's cheaper than the old Opus and better at the kind of reasoning chains you use when troubleshooting a margin problem or mapping out a process from scratch. **Haiku 5.5** is the new baseline — it's fastest, so it's what runs subagents (the multi-step tasks that farm out work). 

For you: nothing broke, nothing you need to change. But if you're asking Claude to summarize a 40-page operations manual or parse a year of labor reports, you're getting faster turns and paying less. The bigger shift is happening at the science end — Anthropic and OpenAI just published a joint statement on cryptography, which is code for "we're watching AI security very carefully." Not a consumer problem, but it means the platforms you're betting on are thinking ahead about the hard stuff.

---

## 2. Prompt of the Week

**Use this for documenting your GM playbook.** Paste this into Claude, then feed it one process you do weekly (tip entry, schedule review, inventory count, closing walkthrough):

```
You are a restaurant operations trainer writing a standard operating procedure. Your job is to take a messy description and turn it into a playbook a new GM can follow in the dark.

For the following process, extract:
1. GOAL — what are we trying to achieve in one sentence
2. PREP — what data/tools/people do we need beforehand
3. STEPS — numbered walkthrough (assume the reader has never done this)
4. CHECKPOINTS — what should we see at each stage that tells us it worked
5. GOTCHAS — what breaks, and how to fix it fast
6. TIME — how long this actually takes in reality

Then format as a markdown checklist the first-time GM can print and use.

Here's the process:
[PASTE YOUR MESSY DESCRIPTION HERE]

Assume I'm training someone who's competent but new. Use clear language. No jargon without definition.
```

**Why this works:** The constraint — "assume the reader is new" — forces Claude to be specific instead of vague. The checklist format is something a person can actually use. And the GOTCHAS section is where the real knowledge lives. Most playbooks skip that and wonder why new people mess up. This one doesn't.

---

## 3. Use Case Spotlight

**Catching a margin problem before the official count.**

Here's the before: You get the daily numbers on your synopsis sheet (Brink + labor + CT forecast). You scan them, they look fine, you move on. Two days later Brad's bonus sheet shows you hemorrhaged 3% that day and you have no idea why.

Here's the after: Paste the day's numbers into Claude with a one-line prompt:

```
I'm a Five Guys GM. These are today's numbers: [paste sales, labor hours, labor %, food cost %, discounts, comps]. 
What jumped? What should I investigate first?
```

Claude will spot the pattern before you see it. "Your labor % is 2.1 points above trend. Sales are soft. Did you over-staff?" Or "Your discount rate spiked 40% — did we run a promotion I don't see on the sales line?" 

Takes 30 seconds, saves you from walking in blind to a conversation with your DM. Try it tomorrow on today's numbers.

---

## 4. Gotcha of the Week

**Denny's just got sued for allegedly using an AI tool to fix prices.**

This is a real lawsuit filed December 9. The allegation: they used an AI system to coordinate pricing across franchisees in ways that might suppress competition. The system likely didn't decide anything on its own — humans entered the numbers — but the tool automated coordination in a way the courts say broke antitrust law.

**The trap:** You can use Claude to analyze pricing. You can use Claude to suggest pricing. What you CANNOT do is use a tool (AI or otherwise) to automatically push the same prices across multiple locations in a coordinated way, especially if franchisees claim they had no input. That's price-fixing, full stop.

**The fix:** If you ever coordinate pricing across stores — which you probably shouldn't, since each location is independent — keep all the decisions in human hands. No auto-sync. No "Claude says set it to X across the board." You decide the price for each store, each time.

---

## 5. New Tool Worth Trying

**Upload your CrunchTime daily export to Claude Projects.**

Here's the five-minute version:
1. Export your CrunchTime daily report as PDF or Excel (you do this already).
2. Go to claude.ai/projects on any device.
3. Click "Create Project," name it "CrunchTime Daily" or "5G Daily 2065."
4. Click the upload button, drag in today's file.
5. Click the plus (+) button to start a new chat inside the project.
6. Type: "What jumped today compared to yesterday?"

Claude now has the file open and will refer to it in context. You can ask it questions about the data without pasting it in every time. Next time you export, upload the new file to the same project. Claude learns the pattern.

No setup, no API keys, no technical lift. Try it today with yesterday's export.

---

## 6. AI in the Wild — Restaurant Relevant

Toast, the iPad POS provider, just announced they're integrating Flytrex drone delivery. 

Translation: When a Toast customer gets an online delivery order, they can now offer drone delivery as an option directly from the POS, and Toast handles the coordination with Flytrex. The economics: Flytrex charges restaurants per delivery, not per distance (so it pencils out for smaller zones), and it eliminates the middleman fees that come with delivery apps.

This matters because delivery margin is brutal. DoorDash takes 30%. Flytrex is cheaper. And it's baked into a tool Toast users already use, so it's one-click rather than "sign up for another platform." You're not a Toast user at Five Guys, but watch this — if Brink or other POS systems announce the same thing, they're chasing Toast's move. Delivery automation is the next frontier QSR is fighting over.

---

## 7. Skill Up — Do This Today

**Write a 30-second crew note using Claude's voice mode.**

Here's the exercise:
1. Grab your phone, open claude.ai (or use the Claude app).
2. Hit the microphone icon (voice mode).
3. Say out loud: "I'm wrapping the shift. Here's what happened: [quick 20-second summary of the day — rush time, labor, any issues, wins]."
4. When you stop, Claude will transcribe and write a one-paragraph shift summary you can drop into your team notes.

The question for next time: **What's faster — dictating the note to Claude, or typing it?**

---

*One ask: What's one thing you wanted Claude to do for you yesterday that it didn't quite nail?*

---

**Brief saved and ready to push.**
