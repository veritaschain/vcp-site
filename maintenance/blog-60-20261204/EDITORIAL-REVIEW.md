# Editorial preparation — 4 December 2026

This queue contains 60 finished Japanese practical articles and 60 original 1200 × 630 WebP cover diagrams. The planned release window is 5 December 2026 through 2 February 2027, one release process starting at 08:00 Asia/Tokyo each day. This record does not mean that the articles have already been deployed or indexed.

The editorial plan was informed by Google Trends and the site's GA4/Search Console observations. Private analytics, queries, account details and raw exports are intentionally retained outside the public repository. Trends indices are relative interest, not absolute search volume. Small analytics samples do not establish customer demand or conversion performance.

## Distinct reader tasks

The review compared the plan against the site's existing 72 blog topics and wider public-page inventory. Each article addresses a concrete task using an original worked example, table or checklist. Adjacent guides are linked instead of being copied. Text-similarity checks were used only as review aids, alongside reading the topics and bodies; they are not proof that semantic overlap is impossible.

| Articles | Subject |
|---|---|
| 001–010 | Agent tools, delegated authority, approvals, credentials and stopping work |
| 011–020 | Receiving, identifying, redacting and requesting evidence |
| 021–030 | JSON types, time units, bytes, signatures, keys and trace identifiers |
| 031–040 | Order, market-data and trading-operation records; no investment advice |
| 041–050 | Photo intake, metadata, copies, coverage and business triage |
| 051–060 | Test outcomes, fixed versions, reproduction conditions and review closure |

Primary references and VSO's proposals are identified separately. Examples are synthetic. The articles do not claim that proposed controls are already implemented in a VSO product, guarantee legal compliance or insurance acceptance, or prove the truth of recorded real-world events. AI-assisted production is disclosed in the rendered article template.

## Internal validation

- All 60 article records and cover hashes are checked against `manifest.json`.
- The rendered pages retain unadopted experimental status, the absence of established independent third-party reproduction, and the distinction between first-party CI, independent reproduction, main and fixed distributions.
- The local responsive review covered all 60 pages at 1440, 390 and 360 CSS pixels, with representative visual inspection. Covers and HTML metadata were also checked.
- Publication is tested in copies of the repository. Future articles remain excluded from the deployed site, blog listing and sitemap until their release is prepared.
- Scheduler review found and corrected partial-write recovery and backdated-clock paths. The final local suite passes 72 Python tests (39 scheduler and 33 existing). These are internal development checks, not external independent reproduction.
- In a disposable repository copy, all 60 publication pages, images and discovery entries pass existing SEO, CSP, analytics and legacy-URL checks, 68 Node tests, and locked asset/CSS build checks. No generated future page from that rehearsal is committed here. GitHub CI and actual public delivery remain separate steps.

The primary-source link correction for article 028 is recorded in `editorial-corrections.json`; it changes the URL to the same NIST edition's DOI and records the before/after article hashes. Schedules and image bytes are unchanged.

No current normative requirements, implementations, signed evidence, fixed distributions, K3 inputs or historical test records are modified by this queue.
