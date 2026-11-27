---
name: onboard-brand
description: Interview the travel agency owner and fill in brand/brand-brief.md (agency, offers, prices, personas, voice, channels, competitors, goals, compliance). Use on first setup, when the brief has TODOs, or when the owner says their offers/prices/positioning changed.
---

# Onboard the brand

Goal: replace every `TODO` in `brand/brand-brief.md` with real answers, with
as little owner effort as possible.

1. Read `brand/brand-brief.md`; list which sections are still TODO.
2. **Do homework first.** If the owner gives a website or social handles,
   fetch them (WebFetch / Wix `GetSiteContext` if it's their Wix site; Canva
   `list-brand-kits` for visual identity) and pre-fill what you can: offers,
   prices shown, tone of existing copy, USPs, accreditation badges. Mark
   anything inferred with `(inferred — confirm)`.
3. Ask the rest in **3 short rounds max**, using AskUserQuestion for choices
   and plain questions for free text:
   - Round 1: agency basics, top 3–5 offers with "from" prices, booking path,
     price disclaimer.
   - Round 2: 2–3 personas (offer a draft based on their offers for them to
     correct), voice (offer 3 tone options with sample sentences), banned
     words.
   - Round 3: channels & handles, competitors, quarterly goal, budget,
     compliance statements, who approves.
4. Write the brief. Keep the owner's exact wording for prices, disclaimers
   and legal statements.
5. Show a 10-line summary and the remaining gaps. Tell them the team is ready:
   run `/marketing-loop`.

Never make up prices, accreditations or proof points to fill gaps — leave
them as TODO.
