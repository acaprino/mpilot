# MPilot on codex

Install this complete adapter directory as the host's native plugin/package, including its manifest and entrypoint. `skills/mpilot` holds the standalone runtime, catalog, license notices and offline `GUIDE.html`. Install the discovery entries `skills/mpilot-office`, `skills/mpilot-engineering`, `skills/mpilot-papers`, `skills/mpilot-token-economy`, `skills/mpilot-design-docs`, `skills/mpilot-implementation`, `skills/mpilot-code-review` beside it, in the same skills folder: each holds only a SKILL.md that runs the runtime of `skills/mpilot`. Open `skills/mpilot/GUIDE.html` for this release's illustrated decision graph and commands. The universal fallback is `python muro.py` inside that folder. See README.md in the source project for current verification limits.

This package absorbs these skills or plugins: `genoffice`, `paper-search`, `tokeneconomizer`, `i-have-adhd`, `egm`, `egm-brainstorm`, `egm-draft`, `egm-review`, `egm-review-loop`, `egm-resolve`, `egm-bootstrap`, `egm-drift-report`, `writing-plans`, `executing-plans`, `subagent-driven-development`, `systematic-debugging`, `egm-lite`, `egm-in-chat`, `pragmatic-programmer`, `pragmatic-review`. If any is installed on this host, switch it off: hosts pick a skill by its description, and an installed original competes with this coordinator for the same requests.

`policy.md`, the Muro system section and then the declared policy, registers automatically through `SessionStart` and `SubagentStart` in `hooks/hooks.json`, which the root `plugin.json` declares in its `com.openai` extension (Codex 0.175.0 or later: see Install), adding developer instructions on startup, resume, clear, compaction, fork and subagent creation. Codex's own hook trust review and feature policy still apply. Install or load the complete adapter as a native plugin/package; copying only its skills does not load the policy. The factory never edits host configuration or changes permissions.

The source command hooks declared for this host also register through `hooks/hooks.json`; other hosts' wirings do not run here. Arguments are literal argv. Windows `.cmd`/`.bat` programs are rejected; declare the underlying executable and script directly.

**Commands.** Typed by the user; the model is not offered them. Each hands its request, with the words typed after it, to the `mpilot` skill.

- `$mpilot:mpilot-pragmatic-programmer`: Set pragmatic mode, change its default, or enable it for a coding task.
- `$mpilot:mpilot-pragmatic-review`: Review a change against the pragmatic rules without changing files.

Type it as shown, or pick it in `/skills`. Codex does not offer it to the model (`agents/openai.yaml`, `allow_implicit_invocation: false`), which does not lock the model out. Read in Codex's source at 0.174.0; not run live.

## Install

```sh
codex plugin marketplace add <path of this folder>
codex plugin add mpilot@mpilot
```

Then open `/hooks` in Codex, trust this plugin's hooks and start a new thread. Codex skips every plugin's hooks until its user reviews them, and asks again when a release changes them, so what this release declares is not active on Codex until that review. No package can skip it. The hooks are declared in the `com.openai` extension of the root `plugin.json` (discovered live on Codex CLI 0.177.3, where they were listed for review in `/hooks`; not trusted or run there). Codex releases before 0.175.0 load no hooks from a plugin with a root manifest (read in the Codex source), so they need Codex 0.175.0 or later.
