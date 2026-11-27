---
name: weekly-report
description: Produce the weekly marketing performance report and learnings for the travel agency from stats the owner shares and the sales pipeline. Use when the owner shares analytics/exports, asks "how did we do", or invokes /weekly-report.
---

# Weekly report

1. Determine the week (`date +%G-W%V`, or the one the owner names).
2. Collect data: anything the owner pasted/attached, plus
   `marketing/analytics/metrics.csv`, `marketing/sales/pipeline.csv`,
   `marketing/content/publish-log.md`. If key numbers are missing, ask once
   with a precise checklist per channel (where to find each number).
3. Run the **growth-analyst** subagent with the week and data locations.
4. Show the owner the scoreboard, top/bottom pieces, and the Keep/Kill/Test
   decisions. Offer to publish the report as a shareable page.
