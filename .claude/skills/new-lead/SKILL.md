---
name: new-lead
description: Fast path for a new travel enquiry - the owner pastes an email, DM, form submission or call notes and gets the lead logged, scored, a first-reply draft, and (if qualified) a proposal draft. Use when the owner pastes an enquiry or says "new lead" or invokes /new-lead.
---

# New lead

1. Take the pasted enquiry (from args or the owner's message). If none, ask
   for it.
2. Run the **sales-agent** subagent with the enquiry text and instructions:
   log it in `marketing/sales/pipeline.csv`, score it, draft the first reply,
   and create a proposal in `marketing/sales/proposals/` if score ≥ 60.
3. Show the owner: score + why, missing info, the reply ready to copy, and
   the proposal path. Remind them of the brand's response-time promise.
4. Ask: "Sent it?" — on yes, update the stage to `contacted` and set the
   next follow-up date.
