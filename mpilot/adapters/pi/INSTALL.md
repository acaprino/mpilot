# MPilot on pi

Install this complete adapter directory as the host's native plugin/package, including its manifest and entrypoint. `skills/mpilot` holds the standalone runtime, catalog, license notices and offline `GUIDE.html`. Install the discovery entries `skills/mpilot-office`, `skills/mpilot-engineering`, `skills/mpilot-papers`, `skills/mpilot-token-economy`, `skills/mpilot-design-docs`, `skills/mpilot-implementation`, `skills/mpilot-code-review` beside it, in the same skills folder: each holds only a SKILL.md that runs the runtime of `skills/mpilot`. Open `skills/mpilot/GUIDE.html` for this release's illustrated decision graph and commands. The universal fallback is `python muro.py` inside that folder. See README.md in the source project for current verification limits.

This package absorbs these skills or plugins: `genoffice`, `paper-search`, `tokeneconomizer`, `i-have-adhd`, `egm`, `egm-brainstorm`, `egm-draft`, `egm-review`, `egm-review-loop`, `egm-resolve`, `egm-bootstrap`, `egm-drift-report`, `writing-plans`, `executing-plans`, `subagent-driven-development`, `systematic-debugging`, `egm-lite`, `egm-in-chat`, `pragmatic-programmer`, `pragmatic-review`. If any is installed on this host, switch it off: hosts pick a skill by its description, and an installed original competes with this coordinator for the same requests.

`policy.md`, the Muro system section and then the declared policy, registers automatically through the native `before_agent_start` extension, adding a named system-prompt section on each run, including after compaction and session changes. Requires Pi's structured `systemPromptOptions.sections` API. Install or load the complete adapter as a native plugin/package; copying only its skills does not load the policy. The factory never edits host configuration or changes permissions.

This release's source command hooks target other hosts and do not run here.

**Commands.** Typed by the user; the model is not offered them. Each hands its request, with the words typed after it, to the `mpilot` skill.

- `/mpilot-pragmatic-programmer`: Set pragmatic mode, change its default, or enable it for a coding task.
- `/mpilot-pragmatic-review`: Review a change against the pragmatic rules without changing files.

Read in Pi's bundled documentation and code at 1.4.0; not run live. Pi splits and rejoins arguments, removing grouping quotes and normalizing separators.

Command names share a menu with other installed commands on this host. Keep the full names distinct.

## Install

```sh
pi install <path of this folder>
```

Add `-l` to install for the current project only. Everything this release declares is active from the next run: there is no further step.
