# Your AI Marketing Team

A full marketing department for a travel agency, built on Claude Code:
nine specialist agents, a weekly loop that runs them in order, and plain
files as the team's shared memory.

## Start here
1. **`/onboard-brand`**: Claude interviews you (≈10 min) and fills in
   `brand/brand-brief.md`. Give it your website and Instagram handle and it
   pre-fills most of it.
2. **`/marketing-loop`** runs one weekly cycle. It stops twice for you:
   to approve the plan, and to approve every piece before anything goes live.
3. **`/new-lead`**: paste any enquiry and get it scored, logged, and a reply drafted.
4. **`/weekly-report`**: share your stats and get the scoreboard plus learnings.

## The team
| Role | Agent |
|---|---|
| Research | `market-researcher` |
| Strategy & calendar | `content-strategist` |
| Copy | `content-writer` |
| Design (Canva) | `creative-designer` |
| QA / brand / compliance | `brand-editor` |
| Publishing (Wix + post packs) | `publisher` |
| Community & reviews | `community-manager` |
| Sales & pipeline | `sales-agent` |
| Analytics & learnings | `growth-analyst` |

## The loop
```
 Research ─► Plan ─► Create ─► Design ─► QA ─► YOU APPROVE ─► Publish
    ▲                                                            │
    │                                                            ▼
 Learnings ◄── Analyze ◄── Sales (leads→bookings) ◄── Community (engagement)
```
Every content piece carries a UTM tag, and every lead records where it came
from. That lets the analyst trace bookings back to the content that produced
them, and those learnings decide what gets planned next week.

## Where things live
```
brand/brand-brief.md          who we are, offers, voice, rules
marketing/research/           weekly research briefs
marketing/plans/              weekly plans + calendars
marketing/content/drafts/     → approved/ → published/
marketing/content/publish-log.md
marketing/community/          reply drafts, UGC, review requests
marketing/sales/pipeline.csv  the CRM
marketing/sales/proposals/    trip proposals per lead
marketing/analytics/metrics.csv
marketing/reports/            weekly reports
marketing/learnings.md        Keep / Kill / Test, which feeds the next cycle
```

## Guardrails
- Nothing is published, posted, or sent to a customer without your OK.
- No invented prices, visa rules, reviews, or fake urgency. Unknowns are marked `[CONFIRM]`.
- Wix blog posts are created as drafts unless you say "publish".
- Social/email/WhatsApp come as ready-to-post packs (text + exported
  visuals + best time), unless you connect a scheduling tool.
