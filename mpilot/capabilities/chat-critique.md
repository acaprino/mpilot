---
id: chat-critique
role: chat-critique
when: "—"
after: []
outputs: ["chat_assessment"]
checks: ["claims_grounded", "review_scope_stated"]
intents: [{"id": "docs.chat-critique", "description": "Explore an idea, shape a plan or critique a pasted or attached proposal in this chat with no independent reviewer.", "excludes": ["Independent review, repository inspection, code changes or exporting a file.", "Simple summaries or translations."]}]
tools: []
hooks: []
conflicts: []
---
<!-- Modified by Mukade; see LICENSES and NOTICE.md. -->

# Chat Critique

Use `<package_root>/scripts/egm/openai/skills/egm-in-chat/SKILL.source.md` sections Boundaries, First response and Workflow. Work with supplied material and ask before using sensitive or unrelated data. Recalculate relevant figures, distinguish a real blocker from a fix while proceeding, and report a decision with evidence and the smallest next step. End the critique with "Same-context review, not independent." Never pass this off as a Goldfish review or silently substitute it for one. A requested independent document review belongs to fresh-review.

The packaged original wins for the current phase, subject to the coexistence rule below.

## Output handoff

Return `chat_assessment` with the decision, supporting evidence, completed steps and remaining limits. Record only observed work through the coordinator. Never edit `<state_dir>/map.md` or the state file directly.

## Checks

- **claims_grounded**: Preserve units, quantities, caveats and the origin of each claim.
- **review_scope_stated**: Identify the context used and the limits of the critique.

## Sources

- Source: egm (95a088f4348798a1e0053d026d27d9b4b81ec613, release v0.2.0, Apache-2.0) — `openai/skills/egm-in-chat/SKILL.md`.
- AI mapping: egm-in-chat → docs.chat-critique.
- Changes for coexistence (ADR-0017): the coordinator owns discovery and bookkeeping. The original host registration is omitted. Explicit invocation and approval boundaries still apply.
