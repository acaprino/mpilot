# MPilot on vscode-copilot

Install this complete adapter directory as the host's native plugin/package, including its manifest and entrypoint. `skills/mpilot` holds the standalone runtime, catalog, license notices and offline `GUIDE.html`. Install the discovery entries `skills/mpilot-office`, `skills/mpilot-engineering`, `skills/mpilot-papers`, `skills/mpilot-token-economy`, `skills/mpilot-design-docs`, `skills/mpilot-implementation`, `skills/mpilot-code-review` beside it, in the same skills folder: each holds only a SKILL.md that runs the runtime of `skills/mpilot`. Open `skills/mpilot/GUIDE.html` for this release's illustrated decision graph and commands. The universal fallback is `python muro.py` inside that folder. See README.md in the source project for current verification limits.

This package absorbs these skills or plugins: `genoffice`, `paper-search`, `tokeneconomizer`, `i-have-adhd`, `egm`, `egm-brainstorm`, `egm-draft`, `egm-review`, `egm-review-loop`, `egm-resolve`, `egm-bootstrap`, `egm-drift-report`, `writing-plans`, `executing-plans`, `subagent-driven-development`, `systematic-debugging`, `egm-lite`, `egm-in-chat`, `pragmatic-programmer`, `pragmatic-review`. If any is installed on this host, switch it off: hosts pick a skill by its description, and an installed original competes with this coordinator for the same requests.

`policy.md`, the Muro system section and then the declared policy, registers automatically through `instructions/<slug>.instructions.md` (`applyTo: "**"`), copied into VS Code's user `prompts/` folder or the workspace's `.github/instructions/` folder. Install or load the complete adapter as a native plugin/package; copying only its skills does not load the policy. The factory never edits host configuration or changes permissions.

This release's source command hooks target other hosts and do not run here.

**Commands.** Typed by the user; the model is not offered them. Each hands its request, with the words typed after it, to the `mpilot` skill.

- `/mpilot-pragmatic-programmer`: Set pragmatic mode, change its default, or enable it for a coding task.
- `/mpilot-pragmatic-review`: Review a change against the pragmatic rules without changing files.

Read in VS Code's documentation and source at 1.149.0; not run live.

Command names share a menu with other installed commands on this host. Keep the full names distinct.

## Install

Copy the skill folders from `<path of this folder>/skills/` into `~/.copilot/skills/` (user-wide) or `.github/skills/` (workspace). Copy `instructions/*.instructions.md` into VS Code's user `prompts/` folder (`%APPDATA%/Code/User/prompts` on Windows, `~/Library/Application Support/Code/User/prompts` on macOS, `~/.config/Code/User/prompts` on Linux) or `.github/instructions/`. If `mcp.json` is present, merge its `servers` entries into VS Code's user `mcp.json` (replacing `<path of this folder>` with the adapter path). Everything this release declares is active from the next Copilot Chat session.
