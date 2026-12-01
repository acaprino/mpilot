# MPilot AI routing catalog

Intake and harmonization AI derive and normalize intents from sources; the host AI interprets requests using capability descriptions and exclusions. IDs are data, not a Python taxonomy. `when` holds stack constraints; `-` is not activation.
Tool/hook metadata grants no permissions; native registration is declared in delivery.json.
Merges and edges need source-grounded reasons. GUIDE.html illustrates, never classifies.

| id | role | when | after | outputs | intents |
|---|---|---|---|---|---|
| work-map | coordinator | — | — | task_map, spec, step_sequence | engineering.work-coordination |
| office-deck | deck-authoring | — | — | deck_outline, deck_file, deck_review | office.presentation-creation |
| office-authoring | document-authoring | — | — | office_file, office_review | office.document-creation, office.spreadsheet-creation |
| office-files | office-file-operations | — | — | file_reading, file_result | office.file-editing, office.format-conversion, office.content-extraction, office.editor-handoff |
| interactive-explainer | explainer-authoring | — | — | explainer_outline, explainer_file, explainer_claims | explainer.source-walkthrough, explainer.topic-research, explainer.codebase-walkthrough |
| explainer-fact-check | claim-verification | — | — | verification_report, verification_verdict | explainer.fact-check |
| html-explanation | explanation-authoring | — | — | explanation_file | explanation.html-page |
| paper-search | literature-search | — | — | literature_findings | research.literature-search, research.paper-reading |
| token-economy | session-cost-control | — | — | economy_report, economy_changes | cost.economy-report, cost.tool-pruning, cost.economy-settings |
| engineering-review | engineering-reviewer | — | — | code_review_findings, code_review_coverage | engineering.change-review, engineering.codebase-audit |
| engineering-debt | engineering-debt-reporter | — | — | shortcut_ledger | engineering.shortcut-ledger |
| engineering-guidance | engineering-method-guide | — | — | engineering_guidance | engineering.working-guidance, engineering.benchmark-evidence |
| concept-brief | concept-ideation | — | — | concepts_brief | docs.idea-brainstorm |
| design-doc | design-doc-authoring | — | — | design_document | docs.design-draft |
| fresh-review | fresh-context-review | — | — | document_review_reports, document_review_outcome | docs.staged-review, docs.review-loop, docs.finding-resolution |
| codebase-contracts | codebase-contract-docs | — | — | contract_files | docs.codebase-contracts |
| design-drift | design-drift-report | — | — | drift_report | docs.design-drift |
| impl-plan | implementation-plan-authoring | — | — | implementation_plan | plans.impl-plan-writing |
| plan-execution | plan-execution | — | — | plan_execution_report | plans.plan-execution |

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

## Harmonization record (re-harmonized 2026-11-10 against the pinned sources)

- No row has a mandatory prerequisite. Consumers start from existing work or stated behavior, reading earlier outputs when recorded; the AI orders selected producers and consumers. Forced edges had made hover timing run a website direction.
- 2026-11-17: work-map follows wayfinder's own `research` skill for a research item (selected; the other sibling skills stay inline).
- work-map handles an engineering request through Wayfinder's local map, spec, tickets, implementation and review. Its grilling, domain-modeling, prototype and implementation procedures are packaged originals. The coordinator never selects work-map as a fallback.
- Office/explainer roles stay separate from UI; converting to PDF belongs to office-files.
- open-paper-skills (2026-11-18, owner decision): only paper-search and html-explanation (explain-anything-html, left out unread on 2026-11-11 as covered by explain-this) stay; the wiki, figure, research and handoff roles are removed. html-explanation conflicts with interactive-explainer, one owner per explanation, and `reads` the search findings. Literature source switches apply to scholarly retrieval across capabilities and delegated researchers (delivery.json).
- tokeneconomizer (2026-11-11, release v0.1.0): one role, token-economy. Its six default hooks are passive `host-approved` entries; registering them is an explicit user-requested step of the capability, never done at build or install.
- ponytail v5.3.3 and i-have-adhd v0.4.1 (2026-11-12): one permanent policy that carries both in their own words; three marked lines let them coexist with the catalog. Ponytail enriches work-map; review/audit share engineering-review; shortcut ledgers use engineering-debt; method/benchmark explanations use engineering-guidance. No forced prerequisite or duplicate output owner. i-have-adhd adds no procedure. delivery.json explains exclusions of source mode controls, UI and telemetry. Originals carried as text are intake-only; the benchmark travels. Native policy needs the complete adapter, acts before classification and creates no step for style alone.
- 2026-11-13: multi-intent roles declare `intent_checks`, 14 checks `check_conditions` (from their bodies, ADR-0018); entries declare `absorbs`, i-have-adhd being policy only (ADR-0019).
- egm v0.1.1 (2026-11-14, trial intake): five on-demand `docs.*` roles, nothing session-wide. Review, loop and resolution are one role (one thread in the source); bootstrap's drift offer is design-drift's step; design-doc and work-map's spec keep separate owners.
- superpowers v7.0.2 (2026-11-14): the planning chain in symbiosis with EGM — a design-doc or brief is the spec impl-plan argues from; the two executors are one role (plan-execution; the source shares their workspace and ledger) with the required method texts packaged as the step's files. using-superpowers, its SessionStart hook and brainstorming are dropped or evidence-only: self-activating routing competes with the coordinator and concept-brief owns the idea stage (`delivery.json`). work-map keeps plan-less implementation; engineering-review keeps standalone code review; fresh-review reviews the plan as a document.
- text-humanizer 2.0.0 (2026-11-17, head c4d8276c: no release upstream): one on-demand role, text-humanize; nothing session-wide, since as policy its rules would rewrite every reply. The skill, its editor agent and three references are one procedure; the editor is an optional subagent with the packaged agent file, or inline by the source's own fallback. The command and trigger lines are dropped as routing; a file is written only on the user's choice.
- 2026-11-15: owner `custom-instructions/recap-adhd.md` adds permanent progress guidance, coexists with ADHD rule 10 and adds no procedure; provenance is in delivery.json.
- 2026-11-29, Antigravity CLI (`agy`) is a host of the release (factory ADR-0039), with no package wiring. TokenEconomizer has no such host: token-economy reports on one of the four agents it knows and registers nothing there. Details in the bodies of token-economy, plan-execution, concept-brief, fresh-review.
- Links across sources wired 2026-11-29, all `reads`: work-map `spec` to impl-plan (wayfinder, superpowers); `implementation_plan` to fresh-review (superpowers, egm); `literature_findings` to interactive-explainer (open-paper-skills, explain-this); `explanation_file` to explainer-fact-check (open-paper-skills, explain-this).
- Links across sources refused 2026-11-29: text-humanize after the document authors (it would rewrite approved text); a recorded look into office-deck (genoffice theming not studied); spec or plan into engineering-review (the source reviews a diff). Alone after the study: genoffice, tokeneconomizer, text-humanizer. Each capability holds its Relations lines.
- 2026-11-30, owner decision: all Design/UX/UI capabilities (9 sources, 7 entries) are split out into a dedicated Muro plugin (`muiux`), and `html-deck` is removed (moving to `mxplain`). MPilot keeps the core capabilities (engineering, docs, plans, Office, explainers, papers, token economy) and the permanent session policy (`i-have-adhd`, `recap-adhd.md`, Ponytail with a generic UI/design boundary, scholarly source rule).
- 2026-12-01, owner decision: `text-humanizer` (`text-humanize`, `mpilot-writing`) is removed from MPilot and moved into `mxplain` (and its own standalone Muro project). MPilot keeps 19 capabilities across 9 entries from 9 pinned sources.
<!-- Dependencies are judged at runtime (ADR-0007). Open gaps: EGM's Claude reviewer adapters (omitClaudeMd, read-only tools) are not carried. -->
