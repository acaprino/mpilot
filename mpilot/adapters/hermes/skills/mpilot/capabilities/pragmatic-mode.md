---
id: pragmatic-mode
role: session-control
when: —
after: []
outputs: ["mode_update"]
checks: ["scope", "effect"]
intents: [{"id":"session.mode","description":"Turn pragmatic programming on or off, enable it for a supplied task, or change the default for new sessions. An exit request must stand alone.","excludes":["Discussing, quoting or testing a command as content.","Requesting a one-shot review or an ordinary task without a mode change."]}]
tools: [{"name":"node","purpose":"Run local Node.js hooks with host event input. Reads the rules, environment and preferences and writes local project state or the default configuration. No credentials or network.","required":false}]
hooks: [{"event":"SessionStart","action":"Set default mode or retain state after compaction and provide rules when on.","tools":["node"],"policy":"active"},{"event":"UserPromptSubmit","action":"Apply a recognized mode command and emit the appropriate notice.","tools":["node"],"policy":"active"},{"event":"SubagentStart","action":"Provide rules to the new agent when enabled.","tools":["node"],"policy":"active"}]
conflicts: []
---
<!-- Modified by Mukade; see LICENSES and NOTICE.md. -->

# Pragmatic mode

## Behavior
The packaged original wins subject to the coexistence changes below. Treat the MPilot-prefixed mode command as the original mode command. This does not control ADHD, scholarly sources or TokenEconomizer.
Apply Commands in <package_root>/scripts/pragmatic-programmer/SKILL.source.md and the event semantics in <package_root>/scripts/pragmatic-programmer/hooks/runtime.js. Distinguish a real command from a mention. A bare invocation or a task submitted with the mode turns it on. An off command or the standalone exit phrase suspends the mode. Default changes affect new sessions only.
Use the event result when the host already handled a command. Never duplicate the transition. On a host without events use the skill for this conversation and disclose unavailable persistence. For a combined request, let systematic-debugging own an observed failure, work-map a specified change or engineering-estimate a range. When enabling, apply Precedence, Work loop and Rules for the rest of the session. A review does not change mode.

## Output handoff
Return mode_update as a JSON string containing scope, state and evidence. Use only recorded_outputs for earlier results. For a mapped step use step or record with map_id and capability. Never edit <state_dir>/map.md or <state_dir>/state.json.

## Specifics
Node.js 18+ is required for hooks. Check node --version. The source supplies no Node installer. Session activation uses the environment override, then the saved default, then on. Startup, resume and clear reset state. Compaction retains it. Concurrent sessions in a project share state. Check local host event and trust support before claiming activation. The tracker writes defaults only for the corresponding command.

## Checks
- scope — Identify session or default scope and account for any environment override.
- effect — Report the observed effect or the missing event support. Do not promise persistent state without evidence.

## Sources
- Source: pragmatic-programmer@4ba3a50dd2e5e3b4978ebd1996ed43b53732c5ce (static, NOASSERTION). All paths selected. skills/pragmatic-programmer/SKILL.md Commands, hooks/{activate,mode-tracker,subagent,runtime}.js, hooks/hooks.json → session.mode.
- Relations: precedes the appropriate engineering owner only for an explicit combined mode and task request. No prerequisite on pragmatic-review, which functions independently.
- Changes for coexistence (ADR-0017): the hook loader points rules() at SKILL.source.md because a live SKILL.md would compete with discovery. Preserve timeout, original handler and storage. Normalize the namespaced command to avoid a second mode store. Preserve the active workflow and the independent reply policy. Factory adapters without matching events cannot register these hooks. Native Copilot CLI has its own startup format, distinct from VS Code Copilot. No credentials are needed.
