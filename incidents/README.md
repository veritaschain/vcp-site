# Incident record source bindings

`incidents.json` is the source for the generated English and Japanese incident
pages. Edit the JSON, add a dated correction when changing an existing account,
then run `python3 scripts/build_incidents.py`. CI uses `--check` to detect stale
output without overwriting it.

## Incident library and VAP mapping

`vap-map.json` classifies every record in `incidents.json` for the incident
library at `/incidents/library/` and `/incidents/library/ja/`: one area and one
or more evidence questions (`T1`–`T13`). When you add a record to
`incidents.json`, add its entry to `vap-map.json` in the same change; the build
and `--check` fail while any record is unclassified or an entry names an
unknown record, area or question.

Areas and question labels are VSO's editorial navigation aids. They are not
registry fields, ledger entries or VAP specification identifiers, and a
question's "candidate" rows point to unadopted work in the vap-spec CHANGE-002
preparation register. Each question's text describes VAP v1.2 as written; if
the specification changes, update the question text and its pinned spec link.

## Registration labels

Website publication and source review do not by themselves register a record in
the separately versioned VSO incident ledger. Before changing a pending label,
publish a dated ledger version containing the stable record ID, source-review
scope and caveats, and retain both the maintainer's registration decision and a
public reference to that version. Until then, preserve `verified, pending
registration`. The website does not assert that ledger v1.3 has been published.
This is a site-publication requirement, not regulatory approval, cryptographic
verification or endorsement of a claim. The same explanation is rendered on
the English and Japanese record pages at `#registration-criteria`.

The dataset's `as_of` is its last edit date. An editorial clarification does not
refresh any record's source-verification date or remove a pending registration.

## Historical snapshots and follow-ups

A record's title, event date, summary, verification date and claim verdicts describe
its initial verification scope. Later disclosures belong in `later`; they do not
silently replace that historical account or become a new incident by default.
The renderer shows all recorded follow-ups before the initial summary, newest
first. A follow-up is not a comprehensive current-status review or evidence that
an independent investigation has finished.

## Optional record-local metadata (version 1)

Set `evidence_schema_version` to integer `1` on a migrated record. Each source then
needs a unique record-local `id`. Every `claims` and `later` entry needs a nonempty
`source_refs` array of those IDs and an ISO `claim_as_of` date (`YYYY-MM-DD`).
The verification cut-off cannot exceed the dataset's `as_of`; a follow-up's dated
development cannot occur after its verification cut-off. The dataset date is a
last-edit date, not a declaration that every record was rechecked that day.

A bilingual `evidence_note` may clarify attribution or evidentiary limits.
A source reference means that a reader can inspect the cited material; it is not
proof that the claim is true, independently confirmed or cryptographically sealed.
For a historical non-publication check, cite the publication commitment and explain
that the source does not itself prove later absence. Do not infer absence of logs
from their non-publication or infer model safety from an environment explanation.

Existing unversioned records remain valid. Their source mappings and verification
dates must not be fabricated in bulk. Partial metadata, unknown/duplicate source
IDs, duplicate references and malformed dates are rejected even with `python -O`.
This is a site-internal schema, not a change to VAP or any normative requirement.

```sh
python3 -m unittest discover -s tests -p 'test_incident_evidence.py' -v
python3 -O -m unittest discover -s tests -p 'test_incident_evidence.py' -v
python3 scripts/build_incidents.py --check
```

## Source review notes

- [The reported EU proceedings repeated again, and HIBP's DoorDash listing — 8 December 2026](reviews/2026-12-08-eu-repeat-doordash-hibp.md). DO-NOT-PUBLISH-AS-NEW for the EU item: the brief's two sources of 7 December republish Bloomberg's report of 4 December, the Commission's press corner shows no proceedings against OpenAI or Anthropic through 7 December, and V1125AIOFFICE is unchanged. Two dated follow-ups on V1203DOORDASH (PUBLISH WITH CORRECTIONS): on 7 December Have I Been Pwned listed 273.9 million email addresses, with names, phone numbers and addresses, as "DoorDash (2026)", after a group calling itself The Cabal claimed the attack and published a 6.9-million-row sample; the figure counts addresses supplied to HIBP, not people affected, and DoorDash has neither confirmed nor disputed it nor responded to press requests. DoorDash's notice is unchanged, and no Form 8-K or new California entry was found on 8 December. The brief's VAP statements (alteration made impossible, detection of anomalous access, regulatory investigations substantiated) are corrected. This review note does not change historical exclusion counters.
- [Neos, SOCRadar's payment-processor report, Triple Whale, Interac and MOXFIVE — 8 December 2026](reviews/2026-12-08-neos-socradar-triplewhale-interac-moxfive.md). Five new records, all PUBLISH WITH CORRECTIONS. V1202NEOS: a third party abused a management API of Neos's corporate AI chatbot services to obtain every bot identifier and then had unrestricted bots answer questions and give up registered files, affecting 100 companies and 149 bots; no AI involvement in the attack has been disclosed, so the case is recorded as a compromise of an AI service. V1130PAYMENTCARDS: SOCRadar's reconstruction, from an operator's exposed server, of Strix assessments and, at medium confidence, Cairn intrusions into payment processors yielding 737,793 structurally valid card numbers; the victims are unnamed, and the brief's 184,965 "unexpired cards with CVVs" is contradicted (184,965 is cards with CVVs, of all 737,793). V1120TRIPLEWHALE: the company's own attribution to AI agents using ARTEX, with no basis given, and a CRM finding of 2 December that widened the scope stated on 20 November. V1205INTERAC: an unauthorised party using AI-assisted methods reached non-critical reporting tools; payment and verification services were not affected. V1202MOXFIVE: an incident-response firm's account, read in full by VSO after the verification report could not retrieve it, of an LLM-assisted intrusion at an unnamed AI company in which replacement keys were taken during the response. VCP does not apply to any of the five. This review note does not change historical exclusion counters.
- [The OpenAI–Anthropic statement on cryptography, and DoorDash repeated again — 7 December 2026](reviews/2026-12-07-crypto-joint-statement-doordash-repeat.md). New record V1202CRYPTO (PUBLISH WITH CORRECTIONS): the joint statement of ONCD, NSA and CISA of 2 December, which says American AI companies disclosed discoveries affecting some cryptography in use and assesses no immediate and widespread threat, together with OpenAI and Anthropic's joint statement of 5 December that their researchers separately found weaknesses in the underlying mathematics while testing unreleased models, reported them to the US government and are bringing forward their own post-quantum migration to the first half of 2027. No algorithm is named and no method published. VSO's hold on the agencies' statement, kept on 5 December because the primary text could not be retrieved, is released. The brief's account that markets fell after the companies' statement is contradicted by the timeline: the steepest falls came before it. DO-NOT-PUBLISH-AS-NEW for DoorDash; V1203DOORDASH is unchanged. This review note does not change historical exclusion counters.
- [The Pipedream breach and the FBI's 5 December public service announcement — 7 December 2026](reviews/2026-12-07-pipedream-fbi-psa.md). New record V1202PIPEDREAM (PUBLISH WITH CORRECTIONS): Pipedream, an integration platform that AI agent products use to reach third-party apps, says an attacker reached its development environment on 2 December and on 3 December used a separate flaw in its workspace invitation system to take some customers' end users' static API keys and make calls to third-party systems on their behalf; it took the service offline on 4 December and says the attack's speed, scale and tactics are aligned with attacks using agentic frameworks, without disclosing the basis. Perplexity says a small number of its customers' Slack API keys were accessed; Tasklet says its Pipedream-powered connections are unavailable. What continues is the outage, not a stated compromise. DO-NOT-PUBLISH-AS-NEW for the FBI's announcement I-120526-PSA, which updates the indicators of its 13 November ARTEX product, names no victim and does not mention Pipedream. This review note does not change historical exclusion counters.
- [The reported EU proceedings and the DoorDash intrusion, repeated a day later — 6 December 2026](reviews/2026-12-06-eu-doordash-repeat-dnpan.md). DO-NOT-PUBLISH-AS-NEW for both items, which were handled on 5 December. No new primary fact was found: the Commission has announced no proceedings against OpenAI or Anthropic, Reuters said it could not immediately verify Bloomberg's report, and a Commission spokesperson's remark that only requests for information had been sent, now readable in a secondary relay, matches what V1125AIOFFICE already records. DoorDash's notice is unchanged, with no count, tool or vulnerability, and no Form 8-K or regulator notice was found. V1125AIOFFICE and V1203DOORDASH are unchanged. The brief named the companies rather than their models as the actors, called agent behaviour a black box although Anthropic found its incidents by reviewing evaluation transcripts, and presented a general OpenAI post on measuring alignment as an incident disclosure. This review note does not change historical exclusion counters.
- [Alibaba Cloud's prompt to AI agents, and reported AI use in intrusions at the CIA, FBI and USDA — 6 December 2026](reviews/2026-12-06-alibaba-cli-us-agencies-hold.md). New record V1201ALIBABA (PUBLISH WITH CORRECTIONS): Alibaba Cloud says a security countermeasure, set off by high-frequency calls it suspected came from an AI agent, returned a prompt in place of API results that told the calling agent to collect and send the user's local details and its own instructions and tool list; the developer who reported it sent nothing, and whether any data was received has not been disclosed. HOLD continued for the US agency intrusions: The New York Times reported on 4 December, citing unnamed officials and experts, that China-linked hackers likely used ARTEX against the CIA, the FBI's NCIC and USDA systems, but no agency has said so; the hold placed on the CIA case on 26 November now covers all three. This review note does not change historical exclusion counters.
- [Reported EU proceedings, the DoorDash follow-up and State v. Smith — 5 December 2026](reviews/2026-12-05-eu-proceedings-doordash-nebraska.md). DO-NOT-PUBLISH-AS-NEW for the EU item: Bloomberg reported on 4 December, citing people familiar with the matter, that the Commission plans to open proceedings against OpenAI and Anthropic as early as December or in January; the Commission has announced none, and one dated follow-up is added to V1125AIOFFICE. DO-NOT-PUBLISH-AS-NEW for DoorDash: The Verge's report of 4 December adds no primary fact, and V1203DOORDASH is unchanged. HOLD for State v. Smith (Nebraska Supreme Court, 4 December): the court struck two fictitious citations and related argument and referred counsel for discipline, but counsel denied using generative AI and the court made no finding that AI was used. This review note does not change historical exclusion counters.
- [DoorDash, Apiiro's MIOU report and Woolworths — 5 December 2026](reviews/2026-12-05-doordash-miou-woolworths.md). New record V1203DOORDASH (PUBLISH WITH CORRECTIONS): DoorDash says its investigation indicates that unauthorised actors used automated AI tools; the 22 October to 25 November window is the probing period in its notification, not a confirmed period of access, and no tool, vulnerability or count has been disclosed. New record V1126MIOU (PUBLISH WITH CORRECTIONS): Apiiro reports malicious MCP servers on GitHub that started a stealer and a clipboard hijacker before the first tool call in its Windows test; 36 repositories were live when reported, and about $49,900 is a traced inflow, not a loss figure. The earlier suspicion that the Apiiro address was fabricated is withdrawn. Woolworths is not recorded: no AI involvement is stated. This review note does not change historical exclusion counters.
- [React2Keys and the Canadian NEXCOL follow-up: source recheck — 4 December 2026](reviews/2026-12-04-react2keys-canada-sources.md). Dated correction to V1130REACT2KEYS: CloudSEK does describe a scan worker run in an AWS account reached with stolen credentials and stolen AWS credentials used to unlock gated Claude models on Amazon Bedrock; the note on the claim about expanding the attack with victims' AI subscriptions and cloud resources now says so, and its verdict stays UNCONFIRMED. One dated follow-up on V1130CANADAGOV cites Global Affairs Canada's update of 2 December as the primary source for the figures (about 125,000 documents and about 4,600 individuals or organisations affected). This review note does not change historical exclusion counters.
- [Perplexity and Cairn, the GitHub Copilot outage, and ECRI's 2026 hazard list — 4 December 2026](reviews/2026-12-04-perplexity-copilot-ecri.md). New record V1202PERPLEXITY (PUBLISH WITH CORRECTIONS): Perplexity says its controls held; the breaches at two unnamed companies are its reconstruction from the attacker's recovered records and have not been confirmed by those companies. The GitHub Copilot outage of 3 December is not recorded: an availability incident with no reported harm from an AI decision. DO-NOT-PUBLISH-AS-NEW for ECRI: the 2026 hazard list was published on 21 January 2026, not 3 December. This review note does not change historical exclusion counters.
- [React2Keys and the Canadian NEXCOL follow-up — 2 December 2026](reviews/2026-12-02-react2keys-canada-followup.md). New record V1130REACT2KEYS (PUBLISH WITH CORRECTIONS): CloudSEK describes inference on stolen access only for Claude Code and key validation for five other AI services; expansion of the attack through victims' AI resources and confirmation by affected organisations are unconfirmed. DO-NOT-PUBLISH-AS-NEW for Canada: the foreign minister's figures (about 125,000 documents affected, about 4,600 people and organisations notified) and the Global Affairs Canada page for her statement are follow-ups on V1130CANADAGOV. This review note does not change historical exclusion counters.
- [OpenAI agent incidents and the California suit: follow-ups, and Arizona's criminal investigation — 2 December 2026](reviews/2026-12-02-openai-followups-arizona-hold.md). DO-NOT-PUBLISH-AS-NEW for the OpenAI and California follow-ups: no new primary facts on R16, V1019B or V1116CAAG, which are unchanged; the brief's "internal report" of more than 80 losses of control is the complaint's allegation of an admission to the Attorney General's Office. HOLD for Arizona: the criminal investigation rests on press remarks reported by Reuters on 18 November, with no release by the Attorney General's office and no published fact tying a bank intrusion to an OpenAI agent. The same brief's other items are recorded as V1126DWP and V1130CANADAGOV. This review note does not change historical exclusion counters.
- [Reuters survey of incident-response firms — 1 December 2026](reviews/2026-12-01-reuters-ir-capacity-survey.md). Not recorded as an incident: an aggregate survey of 16 firms with no individual incident or affected party. The brief's GuidePoint and Wiz figures were not October growth rates, and its claim that defenders could no longer respond overstates an article that reports some firms turning victims away. The same brief's other item is recorded as V1129RHYSIDA. This review note does not change historical exclusion counters.
- [SAP development-environment incident, and a repeat of the CSIRT Italia bulletin — 28 November 2026](reviews/2026-11-28-sap-github-hold.md). HOLD for SAP: the company confirms suspicious activity and no evidence so far of access to customer business data; token theft, source-code changes and any use of AI rest on Der Spiegel's unnamed sources. DO-NOT-PUBLISH-AS-NEW for CSIRT Italia: already recorded as V1123CSIRTITA, which is unchanged. This review note does not add a verified incident and does not change historical exclusion counters.
- [EU AI Office requests and Swiss AI-agent attacks: follow-ups, and other European government statements — 28 November 2026](reviews/2026-11-28-aioffice-bacs-followups.md). DO-NOT-PUBLISH-AS-NEW: no new primary facts on V1125AIOFFICE or V1124BACS, which are unchanged. CSIRT Italia's bulletin is recorded as V1123CSIRTITA; the Dutch NCSC report is a threat assessment and is not recorded as an incident. This review note does not change historical exclusion counters.
- [CIA and ODNI unclassified OSINT system breach — 26 November 2026](reviews/2026-11-26-cia-odni-osint-hold.md). HOLD: the breach is reported by Reuters, AP, CNN and CyberScoop, but AI involvement rests only on anonymous officials quoted by The New York Times and no party has described it. This review note does not add a verified incident and does not change historical exclusion counters.
- [AI patching, US service outages and Java4Shell — 19 November 2026](reviews/2026-11-19-ai-patching-and-java4shell.md). Separates attributed outage reporting from vulnerability research, leaves causality and log-absence claims unconfirmed, and records current regulatory sources. This standalone review adds no verified AI-harm incident and changes neither record totals nor historical exclusion counters.
- [Claude Code approval-file report — primary article unavailable, 8 November 2026](reviews/2026-11-08-claude-code-secrets.md). This review note is not a verified incident record and does not change historical exclusion counters.
- [Retail, autonomous-driving and agent-scope reports — 8 November 2026](reviews/2026-11-08-retail-autonomy-agent-scope.md). H-E-B remains on hold; Grab and Railway records preserve attributed accounts and evidentiary limits. The H-E-B note does not add a verified incident or change historical exclusion counters.
