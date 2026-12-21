---
name: "mpilot-pragmatic-review"
description: "Review a change against the pragmatic rules without changing files."
disable-model-invocation: true
argument-hint: "[file | diff | branch | commit | PR]"
allowed-tools: Bash(python ${CLAUDE_PLUGIN_ROOT}/skills/mpilot/mukade.py *) Bash(python "${CLAUDE_PLUGIN_ROOT}/skills/mpilot/mukade.py" *) PowerShell(python ${CLAUDE_PLUGIN_ROOT}/skills/mpilot/mukade.py *) PowerShell(python "${CLAUDE_PLUGIN_ROOT}/skills/mpilot/mukade.py" *) Read(${CLAUDE_PLUGIN_ROOT}/**) Read(/${CLAUDE_PLUGIN_ROOT}/**)
---

# mpilot-pragmatic-review

Invoke the `mpilot:mpilot` skill now and follow it from its step 1, with `--focus pragmatic-review`. Classify the request below with the user's refinements. The request and refinements are inputs to that handoff.

Request (JSON string): "Give a pragmatic review of the target I supply. Otherwise review pending changes or the last commit if the tree is clean. Leave the code unchanged."

What the user typed after the command, if anything, refines it: $ARGUMENTS
