---
name: "mpilot-pragmatic-programmer"
description: "Set pragmatic mode, change its default, or enable it for a coding task."
disable-model-invocation: true
argument-hint: "[on | off | default on | default off | task]"
allowed-tools: Bash(python ${CLAUDE_PLUGIN_ROOT}/skills/mpilot/mukade.py *) Bash(python "${CLAUDE_PLUGIN_ROOT}/skills/mpilot/mukade.py" *) PowerShell(python ${CLAUDE_PLUGIN_ROOT}/skills/mpilot/mukade.py *) PowerShell(python "${CLAUDE_PLUGIN_ROOT}/skills/mpilot/mukade.py" *) Read(${CLAUDE_PLUGIN_ROOT}/**) Read(/${CLAUDE_PLUGIN_ROOT}/**)
---

# mpilot-pragmatic-programmer

Invoke the `mpilot:mpilot` skill now and follow it from its step 1, with `--focus pragmatic-mode,work-map,systematic-debugging,engineering-estimate`. Classify the request below with the user's refinements. The request and refinements are inputs to that handoff.

Request (JSON string): "Set Pragmatic Programmer mode using my arguments. With no arguments turn it on. For a supplied task turn it on and perform the requested work. A default change affects new sessions only."

What the user typed after the command, if anything, refines it: $ARGUMENTS
