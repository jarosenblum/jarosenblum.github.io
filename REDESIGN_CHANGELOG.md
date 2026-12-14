# Website redesign change log

Review date: December 14, 2026
Baseline: `634843426d273b5317eb2edfa73bab85e221747f`
Review branch: `redesign/ai-strategy-2026-12`

## Implemented

1. **Positioning and homepage.** Human-centered AI strategy, systems design, and learning; three expertise pillars; four featured projects; credentials; speaking feature; consulting invitation.
2. **Shared design.** Navy/cobalt/teal palette, responsive cards, meaningful spacing, existing locally hosted Atkinson Hyperlegible fonts, keyboard-accessible mobile navigation with Escape and outside-click handling.
3. **Portrait.** Uses the supplied `Jason_Rosenblum3_profile.webp` unchanged at 1363 × 2048 and about 64 KB. CSS presents a reversible 4:5 crop; no facial alterations or recompression. The uploaded asset takes precedence over the older portrait spec's separate PNG reference. Visual crop acceptance remains part of preview review.
4. **Expertise and contact.** Potential deliverables, five-step methodology, service-specific inquiry links, legacy service-name mapping, speaking/advisory categories, LinkedIn link. FormSubmit endpoint, POST, honeypot, required fields, privacy text, and success route retained.
5. **Portfolio.** SQL Coach has a standalone case with its existing developer screenshot and two explicitly labeled conceptual diagrams. Its old Work-page anchor remains. Four flagship projects are promoted; historical work remains accessible. Category, capability, status, and inquiry metadata added.
6. **Evidence.** Retained original assessment-engine diagrams and four instructor checkpoints. Added limitations distinguishing implemented functionality, deployment, and measured outcomes. Omitted unverified 900-student claim from redesigned copy. SpeedGrader remains identified as a pilot.
7. **FasTutor.** Concise advisory entry on Expertise and Selected Work, plus an About mention. Product-name link: https://www.fastutorai.com/. Describes the commissioned multipage learning/AI architectural assessment, not a review or endorsement of the released version. No screenshots, private report, funding details, or business intelligence.
8. **About and Insights.** Executive biography with roles/education retained; speaking topics and scheduled Insight Jam panel; direct Springer chapter link. Springer identifies the foreword's first online publication as January 2, 2026, superseding the specification's 2025 label: https://link.springer.com/chapter/10.1007/978-981-95-0950-8_1.
9. **Metadata and governance.** Page descriptions/titles, canonical URLs, Person structured data, sitemap, robots file, refreshed social card, AI-development disclosure, affiliation/independent-consulting statement, and student privacy statement.
10. **Validation tooling.** Added `scripts/check_site.py` to check rendered local links, fragment targets, image alt attributes, duplicate IDs, canonical links, and single H1 headings.

## Validation

- Jekyll 4.3.1 build succeeded locally. GitHub Pages' deployed runtime still requires its own build check.
- Existing strict Ruby case gate passed, including all 8 cases.
- Rendered local-reference checks passed across 15 pages. The unchanged 18 MB SpeedGrader binary was not downloaded locally; its existing repository path was checked against the source tree rather than treated as a missing new asset.
- Original HTML routes and fragment IDs compared with the baseline build; legacy homepage, portfolio, and research anchors retained.
- The original orchestration architecture image contains valid visual content; gallery presentation now uses contain rather than cropping diagrams.
- Browser-based visual, axe accessibility, and interaction checks could not run: the local runtime prohibits browser socket creation, and the cloud browser disallows local-file URLs. These checks are **not claimed as passed**.
- No test inquiry was submitted. End-to-end form delivery was not re-tested.
- No analytics, DNS changes, or new public testimonials/metrics added.

## Before production

Review the preview at 320, 375, 768, 1024, and 1440 px, including portrait crop, keyboard menu, forms, galleries, and long pages. Run browser accessibility/performance checks and GitHub Pages build. Confirm portrait appearance and public-facing copy. Merge/deploy only after the preview review is accepted.

The optional custom domain, additional CV/publication assets, new speaking recordings, and measured outcomes remain conditional additions; no placeholders were published for these.

## StatWiseAI publication hold — December 14, 2026
- Replaced the detailed case with a brief researcher-learning mention, preserving its URL.
- Removed its gallery, technical metadata, thumbnail and walkthrough badge.
- Excluded StatWiseAI screenshot assets from generated website output. Existing Git history is unchanged.
- Added a restricted publication-hold validation path; ordinary cases still require 3–5 screenshots.
- Detailed source and four screenshots preserved privately in the saved release archive. NeedIQ remains pending permission.
