---
id: pragmatic-review
role: code-review
when: —
after: []
reads: ["step_sequence","debugging_report","plan_execution_report","lite_phase"]
outputs: ["review_verdict"]
checks: ["scope", "findings", "verdict"]
intents: [{"id":"engineering.review","description":"Give a one-shot, evidence-based review of files, a diff, a branch, a commit or a PR, even with pragmatic mode off. An unspecified target means pending changes or the last commit.","excludes":["An implementation request without an independent review.","Turning the mode on or off."]}]
tools: [{"name":"project-read","purpose":"Read the change and related callers, dependencies and tests.","required":true},{"name":"shell","purpose":"Inspect local Git changes and run checks only where network calls and writes outside a temporary directory are unnecessary.","required":false}]
hooks: []
conflicts: []
---
<!-- Modified by Mukade; see LICENSES and NOTICE.md. -->

# Pragmatic review

## Behavior
The packaged original wins within code review. A document or plan review belongs to fresh-review, in-chat proposal critique to chat-critique. Keep mandatory plan and slice reviews inside their owners. A specific stack reviewer can supply evidence without issuing a second verdict. Distinguish a reported failure requiring investigation from an independent review.
Use recorded step_sequence, debugging_report, lite_phase or plan_execution_report only if they still describe the current change. Inspect the requested files and current diff directly, even with no prior handoff.
Apply Scope, Procedure and Output in <package_root>/scripts/pragmatic-programmer/skills/pragmatic-review/SKILL.source.md. Use `<package_root>/scripts/pragmatic-programmer/skills/pragmatic-review/references/rules.md` if the rules are absent from context. Review the requested target. Otherwise prefer pending changes and fall back to the last commit.
Review without modifying code unless asked. Read callers, callees and tests. Check defensive behavior, concurrency, intended behavior, risky test gaps, design, names and comments in the specified order. Support every finding with a failing input or precise lines. Drop guesses and unenforced preferences. Observe the source restrictions on test execution.
Use the original verdict, severity order, per-line location, rule ID and fix format. Include verification limits and missing tests as appropriate. For a clean result use the original no-findings form. For requested changes, hand a specified edit to work-map or a failure requiring investigation to systematic-debugging. Do not start a repair on the strength of a review request alone.

## Output handoff
Return review_verdict as a JSON string with target, verdict, findings, verified, unverified and missing_tests. Read earlier material only from current recorded_outputs. In a map use step or record with map_id and capability. Never edit <state_dir>/map.md or <state_dir>/state.json.

## Checks
- scope — Identify the reviewed revision or files and state whether project files were untouched.
- findings — Give concrete evidence, severity, file, line, rule and fix for each finding or explicitly record none.
- verdict — Check the verdict and verification lines against the source, including its no-findings case.

## Sources
- Source: pragmatic-programmer@4ba3a50dd2e5e3b4978ebd1996ed43b53732c5ce (static, NOASSERTION). All paths selected. skills/pragmatic-review/SKILL.md and references/rules.md → engineering.review.
- Relations: independent of pragmatic-mode as README.md specifies. Complementary to work-map and systematic-debugging on an explicit second pass. Its verdict can inform later requested changes, with no automatic edit.
- Changes for coexistence (ADR-0017): the factory renames the original skill to avoid duplicate discovery. Only review owns the independent code verdict. ADHD shapes surrounding communication without removing the verdict, findings or verification lines.
