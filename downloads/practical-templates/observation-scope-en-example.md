# VSO — Observation scope

2026-12-04 · Synthetic filled example

Declare what is intended to be observed and the evidence needed to assess coverage.

VSO practical worksheet (non-normative). Not a normative schema, Evidence Pack or conformance test. Completion does not prove whole observation, independence, safety or conformance.

Do not enter private keys, access tokens or real customer information. Reference identifiers in approved storage.

Experimental extensions and proposed repairs remain unadopted; independent third-party reproduction has not been established. Distinguish first-party CI, saved-evidence rechecks and independent fresh execution.

Every role, ID, system, time and scenario below is fictional. None represents an actual run, customer, evaluator or independent reproduction.

| Field ID | Field | Value | Guidance |
| --- | --- | --- | --- |
| template_version | Template version | 2026-12-04 | Keep this version and record adaptations separately. |
| record_kind | Record kind | Entirely synthetic example; not an actual test result | For real work, record actual evidence instead of copying example values. |
| scope_id | Scope ID and revision | SYN-SCOPE-001 revision 1 | Keep earlier revisions and record changes. |
| question | Evaluation question | Can the submitted synthetic records account for each request in a fictional queue interval? | Write the narrow question the records may answer. |
| systems_and_versions | Systems, versions and environment | Fictional Demo Queue 0.0.0 in SYN-ENV-01; no deployed system | Identify each component and pinned revision; unresolved versions stay unresolved. |
| interval | Start, end and time zone | Fictional interval: 2026-12-04T09:00:00Z inclusive to 2026-12-04T09:10:00Z exclusive; simulated clock | Specify inclusive/exclusive endpoints and clock basis. |
| operations | Included operations and actors | draft.create and draft.cancel by fictional agent-A | List operation classes and role IDs without personal data. |
| collection_points | Collection points and mechanism | Planned MCP gateway request/response collector; cannot observe direct queue API | Describe what each collector can and cannot see. |
| expected_set_basis | Expected set and its basis | Fictional plan SYN-PLAN-01 expects request and outcome records for SYN-REQ-01 and SYN-REQ-02; no source closure record supplied | Reference independent source records and rules where available; received items alone do not define completeness. |
| exclusions | Exclusions and direct paths | Direct API, background jobs and external messaging excluded | State background tasks, direct APIs and devices outside the boundary. |
| gaps_and_failures | Gaps, retries and collection failures | Synthetic scenario assumes collector outage from 09:04Z to 09:05Z; retry correlation untested | Keep unknown outcomes and outages explicit. |
| unreceived_items | Undelivered items and reasons | SYN-REQ-02 outcome unavailable in fictional scenario; absence does not establish that no action occurred | Separate claimed withholding, unavailability and supported missing-item findings. |
| evidence_and_trust | Evidence references and trust assumptions | SYN-PLAN-01 narrative only; no artifacts, trusted time or signing-key evidence supplied | Reference source closure, digests, clocks and trust policy; do not attach secret keys. |
| coverage_result | Coverage assessment and unknowns | Not established: planned requests do not establish all actual operations in the interval | Distinguish declared scope from evidenced capture of the whole scope. |
| roles_and_assistance | Preparer, executor, environment owner and assistance | Fictional author-A prepared the narrative; no executor; no first-party CI or independent run | Record role separation and relevant relationships before any independence assessment. |
| next_action | Next action and decision owner | Fictional reviewer-B to request source closure record and direct-path scope decision by 2026-12-11 | Record unresolved evidence needs, owner and review date. |
| conclusion_limits | Conclusion limits | Open; whole observation and independence remain unestablished | A declaration alone proves neither full capture nor independence. |

[Instructions, fields and license](README.md)

Attribution: VeritasChain Standards Organization (VSO), Practical Templates, 2026-12-04. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Indicate changes when adapting.
