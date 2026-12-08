# Bobby's Daily AI Brief — December 8, 2026
*From the desk of your AI engineer — what matters today, nothing that doesn't.*

---

### 1. This Week in Claude — Plain English

Claude 3.5 Sonnet is still the workhorse for QSR ops work — it handles menu analysis, labor schedule optimization, and P&L variance breakdowns without hallucinating numbers (when you frame the prompt right). The real update this week isn't a new model, it's **Claude Projects**: you can now upload your SOPs, labor policies, and payroll templates once, and Claude remembers them for every conversation. For you: upload your Five Guys corporate docs, your 2065-specific runbooks, your compensation structure. Next time you ask Claude to review a schedule or draft a disciplinary memo, it references YOUR actual policies, not generic ones. No more copy-pasting context. That's the move this week.

---

### 2. Prompt of the Week

Use this exact prompt structure for end-of-shift labor variance reviews:

```
You are a Five Guys general manager reviewing a shift's labor performance. 
Your job is to surface what actually happened, not to shame or defend.

Shift data:
- Scheduled hours: [copy from schedule]
- Actual hours (from timecard): [copy from Par Brink or CrunchTime]
- Sales: $[copy from register]
- Actual labor %: [calculate: actual hours × avg rate / sales]
- Target labor %: [your store's threshold]

Review the variance. Then answer ONLY these three questions:
1. What drove the gap? (Staffing decision? Unexpected covers? Kitchen issue?)
2. What decision would you make differently next time?
3. What's one thing the crew did well this shift?

Keep it to one paragraph per answer. No corporate speak. This is for the team tomorrow morning.
```

**Why this works:** You're forcing Claude to separate diagnosis from judgment. Question 2 flips the frame from "why was labor bad" to "what's the decision lever I control." Question 3 is non-negotiable — your crew needs to hear what they nailed, not just what cost too much. The constraint on length keeps Claude from writing a novella when you need talking points.

---

### 3. Use Case Spotlight

**Before:** Cracker Barrel just reported positive comps for the first time in quarters. How? Nobody at your store knows. Five Guys corporate doesn't publish the playbook. You're guessing at what worked.

**After:** Upload Cracker Barrel's last earnings call transcript + their recent menu updates to a Claude Project. Ask: "What labor or operational changes do their public statements suggest they made?" In 30 seconds, Claude pulls the patterns: menu simplification (fewer SKUs = faster kitchen throughput), staffing shift from full-time to staggered part-time (lower labor % at off-peak), and kitchen process changes (better ticket flow). Now you can ask the real question: "Which of these could apply to 2065 without breaking our model?" You just reverse-engineered a competitor's move from public data. That's how you stay ahead without hiring a consultant.

---

### 4. Gotcha of the Week

**The trap:** You ask Claude "What's our best path to 25% labor?" Claude says "Cut headcount during slow periods, cross-train for 2-3 more roles, and tighten scheduling tolerance to ±15 min." All reasonable. You implement it. Two weeks later, ticket times are up 8 minutes, crew morale tanked, and turnover spiked. Claude's answer was mathematically correct. It was operationally wrong because it ignored your store's constraints.

**The fix:** Always frame the constraint first. "Our limit: we cannot have fewer than 3 people on a Friday night shift because kitchen throughput dies. We will not ask anyone to work outside their core skill. What's the best labor % we can hit with those limits?" Claude recalibrates to reality. The answer is probably 26.5%, not 25%. That's usable.

---

### 5. New Tool Worth Trying

**Claude on iPhone — 5 minute setup.**

Go to Claude.com on your phone, tap the menu, "Add to Home Screen." Now Claude lives on your iPhone homescreen like a native app. Use case: end-of-shift voice notes. Clock out, tap Claude, say "Hey, ticket times were slow today because the soda machine went down and we didn't have anyone trained on the backup. Notes for Monday: check machine maintenance schedule, train Bri on backup." Claude transcribes it, you can ask it to organize into action items or flag a maintenance request. Way faster than typing. Next: upload your SOP doc to a Project so the app has your policy guardrails without you re-explaining them every time.

---

### 6. AI in the Wild — Restaurant Relevant

Cracker Barrel's CEO this week cited "operational efficiency gains" as the driver of their positive comps turnaround. Translation: they fixed labor scheduling and kitchen workflow. Toast (the POS platform) just announced a partnership with an AI workflow tool for inventory reconciliation — their customers are automating the daily count + variance analysis. Five Guys corporate hasn't announced anything similar yet, which means you're in a window where smart GMs using Claude are already ahead of the official playbook. Sweetgreen published that their turnaround was 40% product (menu clarity), 40% labor (better scheduling tools), 20% marketing (Instagram). The labor piece — better scheduling tools — is exactly what you're doing with Claude Projects + prompt discipline. You're doing Sweetgreen's move without waiting for corporate to roll it out.

---

### 7. Skill Up — Do This Today

**The Exercise:**

1. Open Claude in a new browser tab.
2. Paste this shift recap (made-up example):
   ```
   Friday 11/29 Closing
   Scheduled: Bri (6p-11p), Francisco (5:30p-11p), Divan (8p-close), Bobby (5p-close)
   Actual: Bri 6p-10:45p, Francisco 5:30p-11p, Divan 8:15p-close, Bobby 5p-11:30p
   Sales: $2,840
   Ticket times: 5-6 min during rush (normal is 4-5)
   Register issues: 2 voids, 1 quick-add mistake (Bri corrected mid-order)
   What happened: Divan called in at 7:45p sick. Bobby jumped in kitchen. Bri took longer on difficult order (10-piece combo with mods).
   ```
3. Ask: "What would you do different next Friday given this shift?"
4. Claude responds. Read the answer carefully and ask: "What am I actually controlling here — which parts can I change, which are outside my control?"

**What to notice:** Claude might say "Have a backup closer" (you can't, you don't have trained subs). Claude might say "Simplify combo builds" (you could, but that's a training problem not a scheduling problem). Your job is to filter Claude's answers through "what's my actual lever?" The ones that stick are the ones tied to a decision you can make tomorrow.

---

*One ask: What's one thing you wanted Claude to do for you yesterday that it didn't quite nail? Let me know — it shapes next week's brief.*

---

**Brief archived:** `C:\Users\bobby\OneDrive\BobbyWorkspace\briefs\2026-12-08-daily-brief.md`
