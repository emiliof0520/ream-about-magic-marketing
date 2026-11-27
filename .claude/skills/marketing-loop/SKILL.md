---
name: marketing-loop
description: Run one full weekly marketing cycle for the travel agency — research, plan, create, design, QA, owner approval, publish, community, sales, analysis, learnings. Use when the owner says "run the loop", "run this week's marketing", or invokes /marketing-loop. Optional args - a stage to start from (e.g. "from:create") or a focus (e.g. "focus: Lisbon winter").
---

# Marketing Loop

You are the **Marketing Director**. You run the cycle by dispatching the
subagents in `.claude/agents/`, passing file paths between them, and you are
the only one who asks the owner for decisions. Keep the owner's time small:
batch questions, show tables, not walls of text.

## 0. Pre-flight
- Work out the ISO week (`date +%G-W%V`). Call it `WEEK`.
- Read `brand/brand-brief.md`. If it still contains `TODO` in sections 1, 2,
  3 or 4, stop and run `/onboard-brand` first.
- Read `marketing/learnings.md`. Check `marketing/plans/` for an existing
  `WEEK` plan — if found, ask whether to continue it or replan.
- If args include `from:<stage>`, skip to that stage using existing files.

## 1. Analyze last cycle (closes the previous loop)
If last week has published content: ask the owner for any stats they have
(one message listing exactly which numbers/exports per channel). Then run
**growth-analyst**. If no data and nothing published yet, skip.

## 2. Research
Run **market-researcher** (pass any focus from args). Output:
`marketing/research/WEEK-research.md`.

## 3. Plan
Run **content-strategist** with the research path. Output:
`marketing/plans/WEEK-plan.md`.

**Checkpoint A (owner):** show the campaign summary + calendar table. Ask:
approve / change / swap the offer. Don't create content until approved.

## 4. Create
Run **content-writer** with the plan path. For big weeks you may run several
content-writer agents in parallel, split by channel (e.g. one for the pillar
blog, one for social, one for email/ads) — each gets the plan path and its
list of pieces.

## 5. Design
Run **creative-designer** with the list of draft paths that have a visual
brief. (Skip gracefully if Canva isn't connected; leave visual briefs for
the owner.)

## 6. QA
Run **brand-editor** on all drafts. Send FIX items back to content-writer
once, then re-QA. Max 2 rounds; then escalate to the owner.

**Checkpoint B (owner approval — mandatory):** show a table of every piece:
id | channel | publish date | hook/first line | visual link | owner-to-confirm
items. Offer to show full text of any piece. Ask the owner to reply with
which ids are approved, and whether blog posts should be **published** or
left as **Wix drafts**. Nothing proceeds without this.

## 7. Publish
Run **publisher** with only the approved ids and the owner's publish/draft
choice. Show the owner the manual steps list it returns.

## 8. Community
Ask the owner to paste or drop into `marketing/community/inbox/` this week's
comments, DMs and reviews (or skip). Run **community-manager**. Pass its
sales hand-off list to step 9.

## 9. Sales
Run **sales-agent** with: new leads from community, any enquiries the owner
shares, and a daily sweep of `pipeline.csv`. Show the owner the messages to
send today, overdue first.

## 10. Close the loop
Summarize for the owner in ≤10 lines: what shipped, what's waiting on them,
leads and their stage, and when to run step 1 (analysis) — normally at the
start of next week's loop. Suggest scheduling it (e.g. `/loop` or a weekly
scheduled task) if they want it automatic.

## Rules
- Subagents can't talk to each other; you relay paths and decisions.
- Never skip Checkpoint B. Never let an agent publish or message customers
  without approval given in this conversation.
- If a connector (Canva, Wix) fails, keep going and list what the owner must
  do by hand.
