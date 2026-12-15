# 7 December 2026: VAP draft revision -04 on vap.veritaschain.org

**Status: not applied; overtaken by a host update.** Nothing in this package
was placed on the XServer host. On 6 December 2026 between 15:47 and 15:48 UTC
(7 December, 00:47–00:48 JST) the host was updated by other means. Every file
this package would have changed now differs from both its `before_sha256` and
its `after_sha256`, so the patches no longer apply and should not be used.

## Host state observed on 7 December 2026

Recorded from the public site on 7 December 2026 at 04:28 UTC (13:28 JST), by
HTTPS retrieval only. Digests, sizes and `Last-Modified` times are in
[`host-observation-2026-12-07.json`](host-observation-2026-12-07.json).

- The eight files of this package (`/`, `/ja/`, `/specification/`,
  `/ja/specification/`, `sitemap.xml` and the three generator sources) carry
  `Last-Modified` times from 15:47:24 to 15:48:26 UTC on 6 December. None
  equals `before_sha256` or `after_sha256`.
- `/profiles/` and `/ja/profiles/` were modified in the same minute. This
  package had no change for them.
- The label this package was written to correct is corrected. The four pages
  show `draft-kamimura-vap-framework-04`. None of the 30 sitemap pages, and
  not `/llms.txt`, contains `draft-kamimura-vap-framework-03` or a superseded
  revision label of the other four drafts. All 30 sitemap URLs returned
  HTTP 200.
- The wording is not this package's. The sentence above the list now says
  that the 24 November check recorded `-03`, that `-04` was posted on
  5 December, and that the 6 December check confirmed the other four
  revisions. The list item reads "The VAP framework event and anchoring
  model. §4.3.2 Long-Term Evidence Preservation (LTEP)".
- The generator sources changed with the pages. `tools/content_en.py` lists
  `-04`, and its `ietf_list()` builds the framework list item with the
  revision-specific link. As read, this removes the list-item difference
  described under "A difference the patch does not remove" below. The other
  half of that section still holds: the 5 December news entry on `/` and
  `/ja/` (`id="vap-ietf-ltep-20261205"`) has no counterpart in the three
  generator sources as now served. The generator was not run for this record.
- The five revision labels on the pages equal the IETF Datatracker as checked
  on 7 December 2026 at 04:29 UTC (framework `-04`, posted
  2026-12-05T12:03:25Z).

Not established: who made the host update and from which source files;
whether the previous files were backed up; whether the two profile pages
changed for the same reason; how the pages render in a browser. No record of
the update was found on this repository's `main` or on its branches on
7 December 2026.

The sections below are the preparation record and keep their original
wording. Where they say what the host "shows" or "still" reads, they describe
6 December 2026 at 15:22 UTC.

## Preparation record

The package was built from the live pages and generator sources fetched on
6 December 2026 at 15:22 UTC (7 December, 00:22 JST).

It follows `maintenance/xserver-vap-ietf-revisions-2026-11-24/`. It does not
replace that record; the host has changed since then, and every
`before_sha256` here is the file as served on 6 December.

## Why

`draft-kamimura-vap-framework-04` was posted on 5 December 2026 at 12:03 UTC
(IETF Datatracker, checked 6 December 2026 at 15:23 UTC). The host shows it
only in part:

| Page | Served on 6 December 2026 |
| --- | --- |
| `/`, `/ja/` | The list item reads `-04`, but the sentence above the list still says the revisions were checked on 24 November and that the framework draft `-03` was posted on 15 November. |
| `/specification/`, `/ja/specification/` | The list item still reads `draft-kamimura-vap-framework-03`. |
| `tools/content_en.py`, `tools/content_ja.py` | Still `-03`, in the list and in both sentences. A rebuild from these sources would put `-03` back on all four pages. |

The other four revisions on the list (`draft-kamimura-scitt-vcp-07`,
`draft-kamimura-rats-behavioral-evidence-03`,
`draft-kamimura-scitt-refusal-events-04`, `draft-vso-cpp-core-04`) equal the
Datatracker and are not touched. All five remain individual submissions. None
has been adopted by an IETF Working Group and none has IETF standing.

All 30 sitemap URLs and `/llms.txt` were fetched on 6 December. Apart from the
two specification pages, none contains `draft-kamimura-vap-framework-03` or an
older revision label of the other drafts.

## What the patch changes

- `index.html`, `ja/index.html`: one sentence. "checked … on 24 November 2026:
  the framework draft -03 was posted on 15 November" becomes "checked … on
  6 December 2026: the framework draft -04 was posted on 5 December". The
  Japanese sentence changes the same way and marks the check date as UTC. The
  list items on these two pages are not changed.
- `specification/index.html`, `ja/specification/index.html`: the first list
  item, from `-03` "The VAP framework event and anchoring model" to `-04`
  "The VAP event and anchoring model, including long-term evidence
  preservation".
- `sitemap.xml`: `lastmod` of those four pages becomes 2026-12-07 (`/` and
  `/ja/` from 2026-12-05, the two specification pages from 2026-11-24).

No other wording, announcement, specification reference or digest changes.

## Generator source

`generator.patch` makes the same replacements in the three sources served
under `/tools/`:

- `tools/content_en.py`: the `IETF_DRAFTS` entry for the framework draft, and
  the English sentence above `{ietf_list()}`.
- `tools/content_ja.py`: the Japanese sentence above `{ietf_list()}`.
- `tools/build.py`: one added line that sets the sitemap date of `/`, `/ja/`,
  `/specification/` and `/ja/specification/` to 2026-12-07.

What was checked: each replaced string occurs exactly once; the patched files
parse as Python; the list markup returned by the patched `ietf_list()` appears
byte for byte in the two patched specification pages; both patches apply to a
copy of the fetched files and produce the `after_sha256` values. **The
generator was not run.**

### A difference the patch does not remove

The `-04` list item now served on `/` and `/ja/` is not what `ietf_list()`
produces, with or without this patch:

| | Served on `/` and `/ja/` | `ietf_list()` after this patch |
| --- | --- | --- |
| Link | `https://datatracker.ietf.org/doc/html/draft-kamimura-vap-framework-04` | `https://datatracker.ietf.org/doc/draft-kamimura-vap-framework/` |
| Description on `/ja/` | Japanese | English, as for the other four items |

The 5 December news entry on those two pages also has no counterpart in the
fetched `tools/build.py`. Either the pages were edited directly on the host on
5 December or the generator has sources that were not fetched; this package
does not establish which. Until that is settled, a rebuild can change those
bytes on `/` and `/ja/`. With this patch it would no longer restore `-03`.

## Applying it

1. Back up the eight files (five served files and three generator sources).
2. Compare each file's SHA-256 with `before_sha256` in
   `xserver-manifest.json` (`files` and `generator_files`). Stop if any
   differs; the host has moved and the patches must be rebuilt.
3. Apply `xserver.patch` and `generator.patch` (`patch -p1` from the site
   root) and compare with `after_sha256`.
4. If the files are placed on a day other than 7 December 2026 (JST), the
   sitemap date and the `build.py` line should carry that day instead.

## Related change on veritaschain.org

The same label on `/standardization/` and `/vap/` (English, Japanese and
Chinese) is handled separately in pull request #351.

## Sources

- https://datatracker.ietf.org/doc/draft-kamimura-vap-framework/
- https://datatracker.ietf.org/api/v1/doc/document/draft-kamimura-vap-framework/?format=json
  (`rev` 04, `time` 2026-12-05T12:03:25Z)
- https://www.ietf.org/archive/id/draft-kamimura-vap-framework-04.txt

## Limits

- First-party and AI-assisted. No one else has reviewed the patches.
- The pages were compared as text. They were not opened in a browser at
  desktop or mobile width.
- No corrections-log entry is proposed. The change updates revision labels
  that had gone stale; whether that needs an entry is the owner's call.

## Deployment record

Not deployed, and not to be deployed. The host was updated by other means
before this package was placed; see "Host state observed on 7 December 2026"
at the top. That section is an observation of the public site. It is not a
record of who placed the files or how.
