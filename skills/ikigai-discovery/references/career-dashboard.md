# Occupational synthesis and private HTML dashboard

## Completion gate

At the user's chosen end of the substantive discovery process, review the Ikigai findings first. If enough is known, offer the occupational profile. If evidence is sparse, offer a clearly marked interim version; do not press the user into a final choice. Gather only material gaps, one question at a time. The brief four-circle exercise alone does not require a complete occupational intake.

1. Review the single living record and only authorized, relevant CVs/portfolio. Reconcile conflicting dates or claims with the user. Distinguish education, exposure, AI-assisted outputs, independent skills, professional experience and externally verified credentials.
2. Prepare a concise profile: recurring interests, values, supported strengths with examples, self-reported blockers/skill gaps, helpful and unhelpful work contexts, preferences and constraints. Include counterexamples and unknowns. Preserve the Ikigai visual option separately.
3. Compare plausible career tracks without picking for the user: role families (local names and searchable titles), why each fits, relevant supporting evidence, demands of day-to-day work, gaps, practical development and a small test, near-term income versus longer-term development, and next review date. Use actual market research, when permitted and available, with dates and source links. Otherwise label demand unverified. Never assign invented fit scores.
4. Map one CV version per distinct track when justified, consolidating overlapping tracks. Read existing CVs before writing or recommending; produce truthful, role-targeted CV drafts if the user asks/approves; ask about missing dates, skills and achievements rather than inventing them. Keep factual history consistent across versions. Prefer a readable PDF and editable copy when supported. Attach each actual file/link only once created/read and verified; use "draft proposed" or "missing" when no file exists. Never insert private discovery details into public-facing CVs.
5. Ask the user to review the career synthesis and correct or approve it. Generate a private HTML file after review or mark the report preliminary if they request it earlier. The dashboard must not replace the living record.

## Connected control center

For setup and ongoing synchronization, follow `control-center-sync.md`. Prefer its connected private Site when authorized and available. The offline renderer below remains a fallback.

## Dashboard artifact contract

Create one self-contained UTF-8 HTML file per requested snapshot, using the user's language, date and profile status. The file should work offline, responsive to mobile and desktop, RTL for Hebrew and LTR for English; no third-party scripts, fonts, remote tracking, embedded secrets, raw transcripts or unnecessary identifiers. Design: calm editorial style, readable typography, high contrast, simple navigation, clear cards and comparison sections, not an analytics dashboard with invented quantitative metrics. Include a print view. Link only user-approved and verified file or HTTPS URLs; if unavailable, display a status and file name rather than a dead link.

Content:
- Executive summary and provisional purpose, four Ikigai circles, interests and values.
- Strengths with evidence; challenges, gaps and practical support conditions; evidence labels and unknowns.
- Side-by-side career-track cards: demonstrated fit and evidence, gaps, job-title keywords, practical next step and market verification status; show immediately viable steps separately from longer-term development when relevant.
- CV registry: track, intended use, exact verified filename/link and revision/status.
- Action plan with user-agreed milestones, experiments, review dates and next question.
- Companion onboarding: selected master record, knowledge center, CV registry, LinkedIn and search capabilities; distinguish verified/connected, unverified, unavailable, not requested/declined. Explain that the dashboard is a static snapshot, not itself a live agent or connected app.

Use `../assets/dashboard/example.json` as the data contract; replace all fictional values with approved user data, retaining all section keys. For missing data, use an explicit localized unknown/declined message. `../assets/dashboard/render.py` is a stdlib-only renderer: run `python render.py profile.json career-dashboard.html`. It escapes user-provided HTML, permits only HTTPS links and contains no network requests. If execution is not available, use the host's artifact support to generate equivalent standalone HTML with escaped strings and the same content. Never include raw HTML from a CV or retrieved page. If no artifact capability exists, truthfully offer complete copy-ready HTML rather than claiming a file exists. Inspect the produced file for missing or inaccurate content, bad links, correct language/direction and readable layout; report what was not tested. Save to private user-controlled storage where available and provide the actual artifact link. Only publish externally with explicit permission.

In a snapshot visible to others, omit personal identifiers, private obstacles and document links unless explicitly approved. With permission, update the same living record with the date, track choices, exact CV references, open questions and dashboard link. Then offer the optional Career Companion setup. If the user declines, stop there. Do not force ongoing coaching or job search.

