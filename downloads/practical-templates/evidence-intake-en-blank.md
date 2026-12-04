# VSO — Evidence intake

2026-12-04 · Blank template

Track one received or requested artifact, its custody and checks, separately from business decisions.

VSO practical worksheet (non-normative). Not a normative schema, Evidence Pack or conformance test. Completion does not prove whole observation, independence, safety or conformance.

Do not enter private keys, access tokens or real customer information. Reference identifiers in approved storage.

Experimental extensions and proposed repairs remain unadopted; independent third-party reproduction has not been established. Distinguish first-party CI, saved-evidence rechecks and independent fresh execution.

| Field ID | Field | Value | Guidance |
| --- | --- | --- | --- |
| template_version | Template version | 2026-12-04 | Keep this version and record adaptations separately. |
| record_kind | Record kind | Blank worksheet | For real work, record actual evidence instead of copying example values. |
| intake_id | Intake ID and purpose |  | Use one worksheet per artifact or clearly enumerated set. |
| receipt | Receipt time, channel and handler role |  | Include time zone and an approved channel reference; no access tokens. |
| sender_statement | Sender statement, separately attributed |  | Keep claimed event, time and identity separate from verified facts. |
| artifact_inventory | Artifact names, types and receipt state |  | List original image, proof, logs or archive separately; absence stays explicit. |
| original_storage | Original and working-copy storage IDs |  | Preserve original bytes and restrict access; do not paste private storage URLs. |
| bytes_and_digest | Byte count and receipt SHA-256 |  | Calculate from actual original bytes; use not computed if unavailable. |
| tool_environment | Verifier revision and environment |  | Record full commit, distribution digest and dependency record when used. |
| trust_configuration | Key, trust and enrollment references |  | Record policy IDs and provenance; no private keys or credentials. |
| inputs_and_outputs | Actual inputs and raw output references |  | Include whether media was provided, exit code, stderr and result location. |
| per_check_results | Per-check results and unperformed checks |  | Preserve actual names, codes, warnings, skipped and info; do not translate them into a universal pass. |
| missing_requests | Missing or unavailable material and request |  | Record reason and evidence; do not infer fraud from missing material. |
| technical_conclusion | Technical conclusion and limits |  | State the performed scope and unresolved checks. |
| business_decision | Separate business decision |  | Reference the decision owner and evidence; verification alone does not establish an incident or payment obligation. |
| sharing_and_retention | Sharing permission, access and retention |  | Confirm recipients, publication permission and retention using organizational policy. |
| changes_and_assistance | Changes, reruns and assistance |  | Keep earlier records; distinguish first-party CI, saved rechecks and fresh runs. |

[Instructions, fields and license](README.md)

Attribution: VeritasChain Standards Organization (VSO), Practical Templates, 2026-12-04. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Indicate changes when adapting.
