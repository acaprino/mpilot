# MPilot on claude-code

Install this complete adapter directory as the host's native plugin/package, including its manifest and entrypoint. `skills/mpilot` holds the standalone runtime, catalog, license notices and offline `GUIDE.html`. Install the discovery entries `skills/mpilot-office`, `skills/mpilot-engineering`, `skills/mpilot-papers`, `skills/mpilot-token-economy`, `skills/mpilot-design-docs`, `skills/mpilot-implementation`, `skills/mpilot-code-review` beside it, in the same skills folder: each holds only a SKILL.md that runs the runtime of `skills/mpilot`. Open `skills/mpilot/GUIDE.html` for this release's illustrated decision graph and commands. The universal fallback is `python muro.py` inside that folder. See README.md in the source project for current verification limits.

This package absorbs these skills or plugins: `genoffice`, `paper-search`, `tokeneconomizer`, `i-have-adhd`, `egm`, `egm-brainstorm`, `egm-draft`, `egm-review`, `egm-review-loop`, `egm-resolve`, `egm-bootstrap`, `egm-drift-report`, `writing-plans`, `executing-plans`, `subagent-driven-development`, `systematic-debugging`, `egm-lite`, `egm-in-chat`, `pragmatic-programmer`, `pragmatic-review`. If any is installed on this host, switch it off: hosts pick a skill by its description, and an installed original competes with this coordinator for the same requests.

`policy.md`, the Muro system section and then the declared policy, registers automatically through a native `prompt.compose` module in `hooks/hooks.json`, adding a system-prompt section while preserving the host's other sections. Requires Claude Code mods (2.1.287+) enabled. Install or load the complete adapter as a native plugin/package; copying only its skills does not load the policy. The factory never edits host configuration or changes permissions.

The source command hooks declared for this host also register through `hooks/hooks.json`; other hosts' wirings do not run here. Arguments are literal argv. Windows `.cmd`/`.bat` programs are rejected; declare the underlying executable and script directly.

**Commands.** Typed by the user; the model is not offered them. Each hands its request, with the words typed after it, to the `mpilot` skill.

- `/mpilot:mpilot-pragmatic-programmer`: Set pragmatic mode, change its default, or enable it for a coding task.
- `/mpilot:mpilot-pragmatic-review`: Review a change against the pragmatic rules without changing files.

Run live on Claude Code 2.1.337 before the final pre-approval change. The typed command reached the package's skill with its arguments. Model visibility is documented by Claude Code.

## Install

```sh
claude plugin marketplace add <path of this folder>
claude plugin install mpilot@mpilot
```

For one session only: `claude --plugin-dir <path of this folder>`. Everything this release declares is active as soon as the plugin is enabled: there is no further step.
