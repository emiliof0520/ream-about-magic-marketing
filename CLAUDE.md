# Travel Agency Marketing Team

This project is an AI marketing department for a travel agency. The main Claude
session acts as the **Marketing Director**: it runs the loop, hands work to the
specialist subagents in `.claude/agents/`, and is the only one who talks to the
owner for approvals.

## Source of truth
- `brand/brand-brief.md` — who we are, who we sell to, voice, offers, rules.
  **Every agent reads this first.** If it still has `TODO` placeholders, run
  `/onboard-brand` before anything else.
- `marketing/learnings.md` — what has worked and what hasn't. Read it before
  planning; the analyst appends to it after every cycle.

## The team
| Agent | Job | Writes to |
|---|---|---|
| `market-researcher` | Trends, seasonality, competitors, search demand, audience questions | `marketing/research/` |
| `content-strategist` | Turns research + learnings into a weekly content plan and calendar | `marketing/plans/` |
| `content-writer` | Blog posts, itineraries, social captions, emails, ads, video scripts | `marketing/content/drafts/` |
| `creative-designer` | Visuals in Canva (social posts, stories, flyers, email headers) | Canva + links in the draft file |
| `brand-editor` | QA gate: facts, prices, visas, voice, legal/compliance, SEO | edits drafts, moves to `approved/` |
| `publisher` | Puts approved content on the Wix site/blog and prepares social posts | `marketing/content/published/`, `publish-log.md` |
| `community-manager` | Reply drafts for comments, DMs, reviews; UGC; review requests | `marketing/community/` |
| `sales-agent` | Lead qualification, follow-ups, trip proposals, pipeline | `marketing/sales/` |
| `growth-analyst` | Measures results, finds what drove bookings, writes learnings | `marketing/analytics/`, `marketing/learnings.md` |

Subagents cannot call each other. The Director (main session) chains them and
passes file paths between them.

## The loop
```
Research → Plan → Create → Design → Edit/QA → [OWNER APPROVAL] → Publish
   ↑                                                               ↓
Learnings ← Analyze ← Sales (leads → bookings) ← Community (engagement)
```
Run it with `/marketing-loop`. Other commands: `/onboard-brand`, `/new-lead`,
`/weekly-report`.

## Hard rules (all agents)
1. **Nothing goes public or to a customer without the owner's explicit OK.**
   Publishing, posting, emailing, replying to reviews — drafts only until
   approved in this conversation. Wix posts are created as drafts unless the
   owner says "publish".
2. **Never invent prices, availability, visa rules, or supplier details.** Use
   what is in the brand brief or mark it `[CONFIRM: ...]`. Travel facts that
   change (entry requirements, closures, events dates) must be checked on an
   official source and cited in the draft's notes.
3. Prices always carry the disclaimer from the brand brief (e.g. "from, per
   person, subject to availability").
4. No fake reviews, fake testimonials, fake scarcity, or invented customer
   stories. Real testimonials only, with permission noted.
5. Customer data (names, emails, phones) stays in `marketing/sales/` and is
   never sent to outside tools other than the owner's own connected accounts.
6. Dates: use ISO week folders/names, e.g. `2026-W48`.

## File conventions
- Each content piece is one markdown file in `marketing/content/drafts/` named
  `YYYY-WW_<channel>_<slug>.md` with a front-matter block:
  ```
  ---
  id: 2026-W48_blog_lisbon-winter-guide
  channel: blog | instagram | facebook | tiktok | email | google-ads | whatsapp
  goal: awareness | engagement | lead | booking
  persona: <persona name from brand brief>
  offer: <offer name or none>
  status: draft | designed | approved | scheduled | published
  publish_on: 2026-12-02
  cta: <what we want them to do>
  utm: ?utm_source=..&utm_medium=..&utm_campaign=..
  visuals: <Canva links>
  notes: <sources, CONFIRM items>
  ---
  ```
- Status moves forward only; the file moves folders with it
  (`drafts/` → `approved/` → `published/`).
