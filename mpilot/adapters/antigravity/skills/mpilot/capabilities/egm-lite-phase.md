---
id: egm-lite-phase
role: egm-lite-phase
when: "—"
after: []
outputs: ["lite_phase"]
checks: ["phase_authorized", "evidence_available"]
intents: [{"id": "engineering.egm-lite", "description": "Run one explicitly requested EGM-Lite phase for a small change, or resume a current Lite task at its next authorized trigger.", "excludes": ["Generic checklist, review or bug fix outside Lite.", "Formal multi-component design and full plan execution."]}]
tools: [{"name": "file-access", "purpose": "Read requested artifacts and write only the approved phase outputs.", "required": true}, {"name": "subagent", "purpose": "Independent review phases need native fresh contexts.", "required": false}, {"name": "shell", "purpose": "Inspect the repository for operations that require it.", "required": false}]
hooks: []
conflicts: []
resumable: true
---
<!-- Modified by Mukade; see LICENSES and NOTICE.md. -->

# Egm Lite Phase

Check `<package_root>/scripts/egm/docs/codex.md` for Codex or ChatGPT, or `<package_root>/scripts/egm/docs/claude.md` for Claude Code or Cowork, before each phase. Stop if required resources are missing. Use `<package_root>/scripts/egm/skills/egm-lite/SKILL.source.md`, Operational Rules & State Machine and only the active section (1 through 5). Begin with critique. Never jump from the critique pause to execution. Checklist precedes spec review. Execution requires explicit exec or Proceed after 2A or 5. A supplied diff takes precedence for review. Without a diff or actual changes there is no diff review. Require real fresh contexts where prescribed. Do not invent an independent reviewer. Return after one phase and honor its halt or recovery advisory.

The packaged original wins for the current phase, subject to the coexistence rule below.

When pragmatic mode is active, use `<package_root>/scripts/pragmatic-programmer/SKILL.source.md`, sections Precedence, Work loop and Rules. Use the relevant rules only inside the authorized phase. Preserve each approval boundary and use Report after code changes.

## Output handoff

Return `lite_phase` with the decision, supporting evidence, completed steps and remaining limits. Record only observed work through the coordinator. Never edit `<state_dir>/map.md` or the state file directly.

## Checks

- **phase_authorized**: Only one valid transition was taken.
- **evidence_available**: State the checklist, diff or review evidence and any missing capability.

## Sources

- Source: egm (95a088f4348798a1e0053d026d27d9b4b81ec613, release v0.2.0, Apache-2.0) — `skills/egm-lite/SKILL.md`.
- AI mapping: egm-lite → engineering.egm-lite.
- Changes for coexistence (ADR-0017): the coordinator owns discovery and bookkeeping. The original host registration is omitted. Explicit invocation and approval boundaries still apply.
- Source: pragmatic-programmer (malwarebo/pragmatic-programmer@4ba3a50dd2e5e3b4978ebd1996ed43b53732c5ce, static, NOASSERTION). `skills/pragmatic-programmer/SKILL.md` contributes its engineering rules while enabled.
- Relations: Lite controls progression. A pragmatic review of a completed change may follow, with no automatic transition to a new phase.
- Changes for coexistence (ADR-0017): keep the current procedure as the sole owner of its outputs. The mode adds engineering checks within the authorized scope. Its off switch leaves the existing procedure intact.
