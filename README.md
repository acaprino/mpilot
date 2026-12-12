# MPilot

MPilot is one multidomain skill package built with
[Muro](https://github.com/acaprino/muro), as an example of what Muro produces.

This repository is a plugin store. Its only source is one file, **`mpilot.mp`**,
MPilot's Muro project: the package, its inputs at their pinned commits, the
records, the history and the built plugin. The plugin and marketplaces are generated from
that file at each release:

- `mpilot/` is the plugin as the file carries it: one native adapter per host
  under `mpilot/adapters/`, the
  offline guide `mpilot/GUIDE.html`, and the upstream works and their licences
  in `mpilot/NOTICE.md` and `mpilot/LICENSES/`.
- `.claude-plugin/marketplace.json` and `.agents/plugins/marketplace.json` are the
  marketplaces of this repository for Claude Code and Codex.
- `releases/` holds the notes of each release.

## Install

Download `mpilot-<version>.zip` and its `.sha256` from the
[releases](https://github.com/acaprino/mpilot/releases), tagged
`mpilot-v<version>`. Unzip it and follow `INSTALL.md` in the adapter folder
of your harness. For Claude Code:

```sh
claude plugin marketplace add <unzipped folder>/mpilot/adapters/claude-code
claude plugin install mpilot@mpilot
```

Each release also carries `mpilot.mp` and its `.sha256`: open it
in Muro to see or change the project.

## Changing MPilot

Nothing of the package lives unpacked here. To change it, open `mpilot.mp`
in Muro, change the project there, and release it: **Release…** in the app, or

```sh
muro project release mpilot.mp
```

which pushes the file to this repository. The push is the release:
[release.yml](.github/workflows/release.yml) calls Muro's store workflow at the
pinned commit, which validates the package, rebuilds from packaged inputs,
runs the lab and `tests/`, then writes `mpilot/`, the
marketplaces and the notes from it and publishes the tag `mpilot-v<version>`
with `mpilot.mp`, `mpilot-<version>.zip` and the SHA-256 of each. A
version is released once: another file under a published version is refused.
Muro's [project-store.md](https://github.com/acaprino/muro/blob/main/docs/project-store.md)
describes the workflow and its rules.

Do not edit `mpilot/`, `releases/` or the marketplaces by hand: the next
release replaces them.

## The tests

After running the [local lab](AGENTS.md), use the same shell and unpacked
project for a focused test of the exported plugin.

```sh
python -m pytest -q tests/test_host_route.py
```

Some paths of `mpilot/` are longer than Windows allows by default: clone
with `git clone -c core.longpaths=true`.

## Store lab

For each new version, the [release workflow](.github/workflows/release.yml) checks
the project, rebuilds from packaged inputs, replays the carried plugin and runs the
store tests before publication. The [local procedure](AGENTS.md) explains how to
inspect missing intents and ambiguous alternatives. Replay uses declared answers.
Evaluate model routing and activation separately.
