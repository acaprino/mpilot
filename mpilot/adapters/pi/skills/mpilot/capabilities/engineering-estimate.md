---
id: engineering-estimate
role: effort-estimation
when: —
after: []
reads: ["spec","implementation_plan","debugging_report","mode_update"]
outputs: ["effort_estimate"]
checks: ["range_supported","uncertainty_named"]
intents: [{"id":"engineering.estimate","description":"Estimate engineering effort for a software change, investigation or migration. Give a range, units, assumptions and factors that could change the estimate.","excludes":["Pricing model tokens or managing the session budget.","Implementing a change or writing a full plan without a requested estimate.","Incidental timing guidance in an ordinary reply."]}]
tools: [{"name":"file-access","purpose":"Read available scope, plans, code and tests to ground the estimate.","required":false}]
hooks: []
conflicts: []
---
<!-- Modified by Mukade; see LICENSES and NOTICE.md. -->

# Estimate engineering effort

## Behavior
The packaged original wins. Use `<package_root>/scripts/pragmatic-programmer/SKILL.source.md`, Rules PLAN-1, PLAN-2, PLAN-5 and OWN-2. Use current scope, constraints, code and relevant recorded evidence. Respect mode_update without changing it. Separate facts from assumptions. Break effort into parts and give a range with units matching the precision of the evidence. Explain what would change it. Name missing prerequisites instead of inventing numbers. An estimate alone authorizes no edit.

## Output handoff
Return effort_estimate as a JSON string containing scope, parts, range, units, assumptions and unknowns. Read earlier outputs only via recorded_outputs. In a map use step or record with map_id and capability. Never edit <state_dir>/map.md or <state_dir>/state.json.

## Checks
- range_supported — Show the basis for the parts and bounds or identify the information needed before estimating.
- uncertainty_named — State the scope assumptions and material sources of uncertainty.

## Sources
- Source: pragmatic-programmer (malwarebo/pragmatic-programmer@4ba3a50dd2e5e3b4978ebd1996ed43b53732c5ce, static, NOASSERTION). `skills/pragmatic-programmer/SKILL.md` Rules PLAN-5 → engineering.estimate.
- Relations: an estimate can read a current spec, implementation_plan or debugging_report and inform a later work-map step. It never requires or initiates those operations. TokenEconomizer addresses session consumption and settings.
- Changes for coexistence (ADR-0017): the separate deliverable keeps a request for effort from starting an implementation. The ADHD policy still handles incidental timing in replies.
