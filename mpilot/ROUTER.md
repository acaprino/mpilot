# MPilot AI routing catalog

Intake and harmonization AI derive and normalize intents from sources; the host AI interprets requests using capability descriptions and exclusions. IDs are data, not a Python taxonomy. `when` holds stack constraints; `-` is not activation.
Tool/hook metadata grants no permissions; native registration is declared in delivery.json.
Merges and edges need source-grounded reasons. GUIDE.html illustrates, never classifies.

| id | role | when | after | outputs | intents |
|---|---|---|---|---|---|
| pragmatic-mode | session-control | — | — | mode_update | session.mode |
| engineering-estimate | effort-estimation | — | — | effort_estimate | engineering.estimate |
| pragmatic-review | code-review | — | — | review_verdict | engineering.review |
| work-map | coordinator | — | — | task_map, spec, step_sequence | engineering.work-coordination |
| systematic-debugging | software-debugging | — | — | debugging_report | engineering.diagnose, engineering.debug-fix |
| slide-prompt | slide-prompt-inspection | — | — | slide_prompt_sample | office.slide-prompt |
| office-deck | deck-authoring | — | — | deck_outline, deck_file, deck_review | office.presentation-creation |
| office-authoring | document-authoring | — | — | office_file, office_review | office.document-creation, office.spreadsheet-creation |
| office-files | office-file-operations | — | — | file_reading, file_result | office.file-editing, office.format-conversion, office.content-extraction, office.editor-handoff |
| paper-search | literature-search | — | — | literature_findings | research.literature-search, research.paper-reading |
| token-economy | session-cost-control | — | — | economy_report, economy_changes | cost.economy-report, cost.tool-pruning, cost.economy-settings |
| concept-brief | concept-ideation | — | — | concepts_brief | docs.idea-brainstorm |
| design-doc | design-doc-authoring | — | — | design_document | docs.design-draft |
| fresh-review | fresh-context-review | — | — | document_review_reports, document_review_outcome | docs.staged-review, docs.review-loop, docs.finding-resolution |
| codebase-contracts | codebase-contract-docs | — | — | contract_files | docs.codebase-contracts |
| design-drift | design-drift-report | — | — | drift_report | docs.design-drift |
| impl-plan | implementation-plan-authoring | — | — | implementation_plan | plans.impl-plan-writing |
| plan-execution | plan-execution | — | — | plan_execution_report | plans.plan-execution |
| chat-critique | chat-critique | — | — | chat_assessment | docs.chat-critique |
| egm-lite-phase | egm-lite-phase | — | — | lite_phase | engineering.egm-lite |

## Runtime contract

1. `plan` returns `classification-required`, the compact catalog and
   `prompts/classify.md`. The host AI supplies a reasoned classification.
2. The AI selects capability/intent pairs in execution order, or returns
   `no_match` or `needs_clarification`; Python never infers intent or falls back.
3. Python validates the decision against the task, catalog digest and stack,
   rejects incompatible/conflicting variants and orders explicit prerequisites.
4. Run one capability per step, skip prerequisites only when all their outputs
   are recorded, and execute the used capabilities' checks with real evidence.
5. Outputs and check results are submitted with the step's `map_id` and
   `capability`; Python rejects evidence for a replaced map or another step.
   Only the coordinator writes the map; helpers resolve under `<package_root>`.

## Harmonization record

- No row has a mandatory prerequisite. Consumers start from existing work or stated behavior, reading earlier outputs when recorded; the AI orders selected producers and consumers.
- `wayfinder` (`v1.3.2`): `work-map` handles local map, decisions, spec, vertical slices, implementation and review; never selected as a fallback.
- `genoffice` (`v0.12.852`): `office-deck`, `office-authoring`, `office-files`. Office authors can read paper findings and approved designs. Conversion accepts an existing design file.
- `open-paper-skills` (head `ece1b294`): `paper-search` only; cross-route source switches travel in `always_on` (`delivery.json`).
- `tokeneconomizer` (`v0.1.0`): `token-economy` with 6 passive `host-approved` hooks; works alone.
- `i-have-adhd` (`v0.5.0`) + `custom-instructions/recap-adhd.md` + `custom-instructions/adhd-sempre-attivo.md` (owner, 2026-12-17: active from the first turn of every session): verbatim permanent communication policy in `always_on`; adds no capability or hook.
- `egm` (`v0.1.1`): 5 on-demand `docs.*` capabilities (`concept-brief`, `design-doc`, `fresh-review`, `codebase-contracts`, `design-drift`); nothing session-wide.
- `superpowers` (`v7.0.2`): `impl-plan` and `plan-execution` in symbiosis with EGM (`impl-plan` reads `design_document`, `concepts_brief`, and `work-map` `spec`; `fresh-review` reads `implementation_plan`; `plan-execution` `needs` `impl-plan` only when no plan exists).
- `systematic-debugging` is discovered through `mpilot-engineering` for direct diagnosis and defect repair. `work-map` reads the report for separate engineering work, while a running `plan-execution` step opens the same original in place for failures in that plan.
- 2026-11-30 & 2026-12-01 portfolio splits (owner decisions): Design/UX/UI moved to `muiux`; `text-humanizer` moved to its standalone plugin; `explain-this` + `explain-anything-html` removed from MPilot (HTML explainers owned exclusively by `mxplain`, break-rule 1 coexistence line neutralized); `ponytail` moved to `mcoder` (policy + 3 capabilities removed from MPilot); `html-deck` permanently closed as removed.
- 2026-12-01 ADR-0041/0042 pass: added explicit JSON output handoff shapes across all 13 capabilities, trimmed intents >280 chars, and added `trigger-eval-cases.json`.
<!-- Dependencies are judged at runtime (ADR-0007). Open gaps: EGM's Claude reviewer adapters (omitClaudeMd, read-only tools) are not carried. -->

## Pragmatic Programmer integration

- pragmatic-programmer at 4ba3a50dd2e5e3b4978ebd1996ed43b53732c5ce (static, NOASSERTION). Keep mode changes separate from ordinary work. An explicit mode command with a task precedes that task. An engineering estimate can stand alone.
- Use work-map for specified changes and systematic-debugging for investigating a failure or repairing its cause. Reuse the current engineering owner for the 61 rules when enabled. Keep plan execution and Lite approvals inside their original workflows.
- A separate code verdict belongs to pragmatic-review, including with mode off. Read the actual target after any requested change. A later request to implement a supported finding goes to the appropriate engineering owner. Document review, in-chat critique, plan-internal review and a standalone repository audit remain distinct.
- The ADHD communication rules and the scholarly source switches retain their own scope. Never change them as a side effect of a Pragmatic command.
