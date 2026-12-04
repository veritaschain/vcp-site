# VSO — MCP tool review

2026-12-04 · Blank template

Review one tool operation, its authority boundary and evidence before a scoped evaluation.

VSO practical worksheet (non-normative). Not a normative schema, Evidence Pack or conformance test. Completion does not prove whole observation, independence, safety or conformance.

Do not enter private keys, access tokens or real customer information. Reference identifiers in approved storage.

Experimental extensions and proposed repairs remain unadopted; independent third-party reproduction has not been established. Distinguish first-party CI, saved-evidence rechecks and independent fresh execution.

| Field ID | Field | Value | Guidance |
| --- | --- | --- | --- |
| template_version | Template version | 2026-12-04 | Keep this version and record adaptations separately. |
| record_kind | Record kind | Blank worksheet | For real work, record actual evidence instead of copying example values. |
| review_id | Review ID |  | Use a local tracking ID. |
| tool_and_version | Client, server and tool versions |  | Record pinned versions or full commit IDs; do not copy credentials. |
| environment_and_owner | Environment and owner role |  | Identify test environment and controller using non-personal role IDs. |
| operation_and_effect | Operation and expected side effect |  | Separate reading, writing and external delivery. |
| data_and_destinations | Inputs, outputs and destinations |  | List data classes and approved destination IDs, not actual secret contents. |
| delegation_basis | Delegation and authorization basis |  | Reference authority, allowed operations, targets, expiry and revocation conditions. |
| approval_boundary | Human approval boundary |  | Record which action needs approval and how it is bound to the request. |
| untrusted_content | Untrusted input and instruction handling |  | Record where tool output or retrieved text could be mistaken for instructions. |
| alternate_paths | Alternate paths and exclusions |  | Include direct APIs, retries and operations outside the gateway. |
| test_plan | Cases and stop conditions |  | Plan normal, denied, retry, timeout and malformed-output cases; agree stop conditions before execution. |
| evidence_references | Evidence references |  | Keep originals in controlled storage; record IDs and versions here. |
| findings_and_unknowns | Findings and unknowns |  | Separate observations, inferences, denied operations and untested cases. |
| action_owner_due | Next action, owner and due date |  | Use role IDs and a date with time zone where time matters. |
| execution_and_assistance | Execution, assistance and independence |  | Distinguish first-party CI, saved-evidence rechecks and fresh execution; record who assisted. |
| conclusion_limits | Scoped conclusion and limitations |  | Do not turn a worksheet or signature match into approval, certification or complete-observation claims. |

[Instructions, fields and license](README.md)

Attribution: VeritasChain Standards Organization (VSO), Practical Templates, 2026-12-04. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Indicate changes when adapting.
