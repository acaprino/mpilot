---
id: systematic-debugging
reads: ["mode_update","review_verdict"]
role: software-debugging
when: —
after: []
outputs: ["debugging_report"]
checks: ["diagnosis_evidenced", "fix_verified"]
intents: [{"id":"engineering.diagnose","description":"Investigate a concrete software failure or unexpected behavior. Reproduce it, isolate and test its cause, and report the evidence and any gaps. Use when the requested outcome is understanding the problem. Starts also from a bare symptom (a crash, a hang, a slowdown, a wrong result, something that used to work) when the user asks why.","excludes":["Applying a corrective change requested by the user belongs to engineering.debug-fix.","Investigation requested as part of running an approved implementation plan follows plan-execution's debugging handoff.","General code reviews, speculative audits, and investigations for a design decision without an observed software failure."]},{"id":"engineering.debug-fix","description":"Diagnose and correct a software defect, including build, runtime, performance, integration, or test failures. Test the cause, reproduce the failure before the fix, and verify the smallest correction. Starts also from a bare symptom (a crash, a hang, a slowdown, a wrong result, a test that fails only sometimes) when the user wants it working again.","excludes":["A diagnosis-only request belongs to engineering.diagnose.","An already specified edit with no diagnosis requested, or broad engineering change coordination, belongs to work-map.","Failures encountered as part of executing an approved implementation plan follow plan-execution's own debugging handoff."]}]
intent_checks: {"engineering.diagnose":["diagnosis_evidenced"],"engineering.debug-fix":["diagnosis_evidenced","fix_verified"]}
tools: [{"name":"file-access","purpose":"Read relevant source, configuration, logs and tests, and edit only for the authorized scope of the operation.","required":true},{"name":"shell","purpose":"Reproduce a failure, test a hypothesis, or verify a correction where the relevant environment and commands are available.","required":false}]
hooks: []
conflicts: []
---
<!-- Modified by Mukade; see LICENSES and NOTICE.md. -->
# Systematic Debugging

**Required first action:** Open the packaged [Systematic Debugging procedure](../scripts/superpowers/skills/systematic-debugging/SKILL.source.md) with the file-reading tool before inspecting or editing project files. All file links here resolve from this capability file inside the active adapter. In a coordinated step, open `<package_root>/scripts/superpowers/skills/systematic-debugging/SKILL.source.md`. Follow **When to Use**, **The Iron Law** and Phases 1–3 of **The Four Phases**.

The original wins within the selected phase, subject to the coexistence decisions below.

## Behavior

1. Follow those phases in order. Reuse earlier observations only when they still apply to this failure and environment. If the cause remains unverified, record the attempts and remaining evidence gaps.
2. Read the original's **Supporting Techniques** as relevant. Under `<package_root>/scripts/superpowers/skills/systematic-debugging/`, use `root-cause-tracing.md` for deep call chains (including `find-polluter.sh` for the case it describes), `condition-based-waiting.md` and `condition-based-waiting-example.ts` for asynchronous timing, and `defense-in-depth.md` after tracing the defect. Apply the original's **Red Flags - STOP and Follow Process** if an investigation turns into a sequence of guesses.
3. For `engineering.diagnose`, hand over the reproduction, observations, and supported cause or remaining hypotheses. Use diagnostic actions within the requested scope. If source or configuration edits are out of scope, use external probes, existing traces, or an authorized isolated reproduction. Leave corrective changes for a request to apply them.
4. For `engineering.debug-fix`, follow Phase 4 using the evidence gathered in this run or still-valid evidence from an earlier diagnosis. Before editing, open [Test-Driven Development](../scripts/superpowers/skills/test-driven-development/SKILL.source.md) at `<package_root>/scripts/superpowers/skills/test-driven-development/SKILL.source.md` and observe the failing case. Make one correction. For verification, open [Verification Before Completion](../scripts/superpowers/skills/verification-before-completion/SKILL.source.md) at `<package_root>/scripts/superpowers/skills/verification-before-completion/SKILL.source.md` and rerun the reproduction and relevant checks. Follow Phase 4's retry and architecture discussion rules before another attempt. If the issue is environmental, timing-dependent or external, apply the original's **When Process Reveals "No Root Cause"** with the same evidence and requested scope.

When pragmatic mode is active, use `<package_root>/scripts/pragmatic-programmer/SKILL.source.md`, sections Precedence, Work loop and Rules (DBG, TEST, CODE, OWN and DEL). Use DBG to reproduce and isolate the cause. After two failed attempts at one approach, pause and change approach as CODE-2 requires. Count attempts across approaches for the original Phase 4 stop rule. For an authorized repair, demonstrate the failing regression first, retain it, check related sites and explain escaped defects, prior harm and remedies in Report. A diagnosis-only request still ends before corrective edits. Check earlier review_verdict evidence against the current target.

## Output handoff

Record `debugging_report` before replying, including for a diagnosis without a fix. The report is JSON with `reproduction` (steps, environment and observed result), `evidence` (observations and their sources), `cause` (supported explanation or null), `open_hypotheses` (untested or unresolved hypotheses and blockers), and `repair` (null for diagnosis, otherwise applied change or blocker and actual verification results). For a mapped step, submit the output and applicable checks using the coordinator's returned arguments. For direct use, call `coordinate` with action `record`, `direct: true`, capability `systematic-debugging`, the absolute project directory and `debugging_report` as a JSON string in the output payload, or use the skill's equivalent launcher command. Then deliver the findings to the user.

## Checks

- **diagnosis_evidenced** — Show the actual reproduction or attempted reproduction, the evidence discriminating between hypotheses and any remaining gap. A cause requires evidence connecting the trigger to the observed failure.
- **fix_verified** — Show the equivalent reproduction failing before the change and passing afterward, with the actual results of available regression checks. If verification or repair was blocked, record the blocker and mark the check `not-tested`. Report a failing regression as unresolved.

## Sources

- Source: superpowers (obra/superpowers@522986dabe61efd8bee711a6ffe30df679cf6195, release v7.1.0, MIT). `skills/systematic-debugging/SKILL.md`, its helper and references, `skills/test-driven-development/SKILL.md` and `skills/verification-before-completion/SKILL.md` supply the method and checks of `engineering.diagnose` and `engineering.debug-fix`.
- Changes for coexistence (ADR-0017): replace standalone upstream activation and its Skill calls with MPilot discovery and reads of the packaged originals. Respect a diagnostic-only request by returning Phases 1–3 at the evidence handoff. Phase 4, including implementation guidance for environmental problems, applies when a correction is requested. Diagnostic instrumentation follows the user's scope and existing permissions. The marked line under the session policy's debug spiral rule gives the selected procedure ownership of the investigation and its stop conditions.
- Relations: complementary with `work-map` when an investigation informs wider engineering work. The diagnosis goes first; `work-map` reads `debugging_report` when available. Alternatives for a single change: this capability owns a defect requiring causal investigation; `work-map` owns already specified changes or wider implementation. Subordinate to `plan-execution` for a failure in a running plan: its debugging step opens the same packaged method in place without starting a second workflow.
- Source: pragmatic-programmer (malwarebo/pragmatic-programmer@4ba3a50dd2e5e3b4978ebd1996ed43b53732c5ce, static, NOASSERTION). `skills/pragmatic-programmer/SKILL.md` contributes its engineering rules while enabled.
- Relations: Pragmatic DBG and TEST support the existing phases in place. A separate requested review reads debugging_report and the new diff. A verified finding can be the starting evidence for a requested fix.
- Changes for coexistence (ADR-0017): keep the current procedure as the sole owner of its outputs. The mode adds engineering checks within the authorized scope. Its off switch leaves the existing procedure intact.
