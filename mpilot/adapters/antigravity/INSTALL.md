# MPilot on antigravity

Install this complete adapter directory as the host's native plugin/package, including its manifest and entrypoint. `skills/mpilot` holds the standalone runtime, catalog, license notices and offline `GUIDE.html`. Install the discovery entries `skills/mpilot-office`, `skills/mpilot-explainer`, `skills/mpilot-engineering`, `skills/mpilot-papers`, `skills/mpilot-token-economy`, `skills/mpilot-code-review`, `skills/mpilot-working-method`, `skills/mpilot-design-docs`, `skills/mpilot-implementation`, `skills/mpilot-writing` beside it, in the same skills folder: each holds only a SKILL.md that runs the runtime of `skills/mpilot`. Open `skills/mpilot/GUIDE.html` for this release's illustrated decision graph and commands. The universal fallback is `python muro.py` inside that folder. See README.md in the source project for current verification limits.

This package absorbs these skills or plugins: `genoffice`, `creating-explainers`, `explaining-codebases`, `fact-checking-explainers`, `explain-anything-html`, `paper-search`, `tokeneconomizer`, `ponytail`, `ponytail-review`, `ponytail-audit`, `ponytail-debt`, `ponytail-gain`, `ponytail-help`, `i-have-adhd`, `egm`, `egm-brainstorm`, `egm-draft`, `egm-review`, `egm-review-loop`, `egm-resolve`, `egm-bootstrap`, `egm-drift-report`, `writing-plans`, `executing-plans`, `subagent-driven-development`, `text-humanizer`, `humanize`. If any is installed on this host, switch it off: hosts pick a skill by its description, and an installed original competes with this coordinator for the same requests.

`policy.md`, the Muro system section and then the declared policy, registers automatically through the plugin's `rules/AGENTS.md`, which Antigravity merges into its rules while the plugin is enabled (run live on agy 1.5.19). Its own guide says always-on rules share a 20,000-token budget and a rule over it reaches the model as a path to read instead of its text: with large rules of your own or of other plugins, this policy may arrive that way (not run live). Install or load the complete adapter as a native plugin/package; copying only its skills does not load the policy. The factory never edits host configuration or changes permissions.

## Install

```sh
agy plugin install <path of this folder>
```

Antigravity IDE shares `~/.gemini/config` with `agy`, so plugins installed here are available to both. Everything this release declares is active from the next session: there is no further step.
