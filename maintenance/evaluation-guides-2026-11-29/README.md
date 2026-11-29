# Evaluation and recovery guide links — 29 November 2026

Adds links to three bilingual guides on the English/Japanese VAP home, code and research pages: external reproduction and reporting, VCP SDK troubleshooting and recovery, and synthetic-data pilot planning. The six article bodies remain canonical on veritaschain.org. This is navigation, not a normative revision or a new research validation.

## Deployment scope

Exactly seven files: six HTML pages and `tools/build.py`. The source helper `evaluation_guides(lang)` is wired into all six page-generation paths. The six sitemap entries already have the same-day update date; sitemap.xml remains unchanged. No announcement is added, removed or rewritten.

Match every before SHA-256 in `xserver-manifest.json`, save an out-of-public-root backup, apply `xserver.patch` with zero fuzz, and check all after SHA-256 values. Publish these seven files only after all six canonical main-site destinations are live. Perform browser checks separately. Preparation does not constitute publication; deployment results and private backup records belong in task outputs.

## Preservation and verification

Each HTML change inserts one section after the existing research reading guide section. Removing the new section restores every original byte. The generator changes are limited to one helper and its three call sites. `notice_rows(lang)` and generated English/Japanese update archives compare identically before and after. The new section and its exact main-site URLs regenerate once on each affected page.

Preparation uses the downloaded current generator and unchanged support modules retained in the 28 November task outputs. Before/after rendering runs in isolated Python processes; regenerated HTML is saved only in the task verification directory. Deployment HTML is produced by byte-preserving insertion, not by replacing the existing pages with a full rebuild.

The zero-fuzz patch was applied to a separate copy and all seven after hashes matched; reversing it restored all ten baseline files. Requirements, operations, test criteria, historical announcements, source hashes, signed bytes, fixed distributions, K3 and previous test records are unchanged. Proposals and experimental extensions remain unadopted; independent third-party reproduction is not established. First-party CI and document checks are distinct from independent fresh execution.
