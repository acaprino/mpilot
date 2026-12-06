---
name: mpilot-implementation
description: "Use when turning an approved spec or design document into an executable implementation plan — bite-sized tasks with exact files, signatures and failing-test-first steps — or when executing such a plan task by task without pausing, inline or with a fresh implementer and reviewer per task, under TDD with a progress ledger, a fresh whole-branch review at the end and the integration choice left to you. Not for writing the design document or brief, reviewing a document or a branch on its own, or implementation work that follows no plan document. It replaces the absorbed writing-plans, executing-plans and subagent-driven-development: use this skill instead of them, also when the user names one of them."
user-invocable: false
allowed-tools: Bash(python ${CLAUDE_PLUGIN_ROOT}/skills/mpilot/muro.py *) Bash(python "${CLAUDE_PLUGIN_ROOT}/skills/mpilot/muro.py" *) PowerShell(python ${CLAUDE_PLUGIN_ROOT}/skills/mpilot/muro.py *) PowerShell(python "${CLAUDE_PLUGIN_ROOT}/skills/mpilot/muro.py" *) Read(${CLAUDE_PLUGIN_ROOT}/**) Read(/${CLAUDE_PLUGIN_ROOT}/**)
---

# MPilot

Work in the current checkout. Reuse its dependencies and valid build outputs, and run checks scoped to the task. If the user explicitly requests an isolated checkout, use a Git worktree. For that request, reuse the worktree already assigned to this task. If a new worktree is needed, use the host's native Git worktree tool when available, or run `git worktree add` if the host has no such tool. Use one directory in system temp only when a tool needs scratch files. When the task ends or fails, remove only the scratch files you created in that directory. The coordinator's state directory is reserved for its own metadata.


## Coordinated work

Start every request in the coordinated workflow. Read [Coordinated work](../mpilot/SKILL.md#coordinated-work) in the main skill. Include `mpilot-implementation` and every other area the result needs in `--focus`. Use `${CLAUDE_PLUGIN_ROOT}/skills/mpilot/muro.py` for its CLI commands. Invoke this skill again for covered follow-ups. Speak to the user about the work.

## Classification rules

The coordinated workflow uses [the package rules](../mpilot/prompts/classify.md).
