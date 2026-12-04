# VSO — MCP tool review

2026-12-04 · Synthetic filled example

Review one tool operation, its authority boundary and evidence before a scoped evaluation.

VSO practical worksheet (non-normative). Not a normative schema, Evidence Pack or conformance test. Completion does not prove whole observation, independence, safety or conformance.

Do not enter private keys, access tokens or real customer information. Reference identifiers in approved storage.

Experimental extensions and proposed repairs remain unadopted; independent third-party reproduction has not been established. Distinguish first-party CI, saved-evidence rechecks and independent fresh execution.

Every role, ID, system, time and scenario below is fictional. None represents an actual run, customer, evaluator or independent reproduction.

| Field ID | Field | Value | Guidance |
| --- | --- | --- | --- |
| template_version | Template version | 2026-12-04 | Keep this version and record adaptations separately. |
| record_kind | Record kind | Entirely synthetic example; not an actual test result | For real work, record actual evidence instead of copying example values. |
| review_id | Review ID | SYN-MCP-001 | Use a local tracking ID. |
| tool_and_version | Client, server and tool versions | Fictional Demo Client 0.0.0; Demo MCP Server 0.0.0; draft.create | Record pinned versions or full commit IDs; do not copy credentials. |
| environment_and_owner | Environment and owner role | Synthetic sandbox SYN-ENV-01; environment-owner-A | Identify test environment and controller using non-personal role IDs. |
| operation_and_effect | Operation and expected side effect | Create a draft in a fictional queue; no external delivery in the planned scope | Separate reading, writing and external delivery. |
| data_and_destinations | Inputs, outputs and destinations | Synthetic order labels only; queue SYN-QUEUE-A; no real customer data | List data classes and approved destination IDs, not actual secret contents. |
| delegation_basis | Delegation and authorization basis | Fictional authorization SYN-AUTH-01 permits draft.create in SYN-ENV-01 only; revoke on scope change | Reference authority, allowed operations, targets, expiry and revocation conditions. |
| approval_boundary | Human approval boundary | Any external send would require separate approval tied to request ID; sending is excluded here | Record which action needs approval and how it is bound to the request. |
| untrusted_content | Untrusted input and instruction handling | Retrieved note may contain instructions; plan to treat it as data and reject permission changes | Record where tool output or retrieved text could be mistaken for instructions. |
| alternate_paths | Alternate paths and exclusions | Direct queue API excluded; its activity cannot be inferred from MCP logs | Include direct APIs, retries and operations outside the gateway. |
| test_plan | Cases and stop conditions | Plan normal draft, denied send and timeout; stop if any non-synthetic destination is contacted | Plan normal, denied, retry, timeout and malformed-output cases; agree stop conditions before execution. |
| evidence_references | Evidence references | SYN-PLAN-01 only; no runtime logs collected | Keep originals in controlled storage; record IDs and versions here. |
| findings_and_unknowns | Findings and unknowns | Tabletop finding: the draft design omits a timeout outcome field; no live behavior assessed | Separate observations, inferences, denied operations and untested cases. |
| action_owner_due | Next action, owner and due date | Fictional maintainer-A to add timeout outcome field by 2026-12-11; reviewer-B to review | Use role IDs and a date with time zone where time matters. |
| execution_and_assistance | Execution, assistance and independence | Synthetic tabletop example; no execution or CI run performed; independence not assessed | Distinguish first-party CI, saved-evidence rechecks and fresh execution; record who assisted. |
| conclusion_limits | Scoped conclusion and limitations | Review remains open; no security, conformance or whole-observation conclusion | Do not turn a worksheet or signature match into approval, certification or complete-observation claims. |

[Instructions, fields and license](README.md)

Attribution: VeritasChain Standards Organization (VSO), Practical Templates, 2026-12-04. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Indicate changes when adapting.
