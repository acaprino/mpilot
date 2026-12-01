# MPilot

MPilot is one multidomain skill package built with
[Muro](https://github.com/acaprino/muro), as an example of what Muro produces.

This repository is a plugin store. Its only source is one file, **`mpilot.mp`**,
MPilot's Muro project: the package, its inputs at their pinned commits, the
records, the history and the built plugin. Everything else here is generated from
that file at each release:

- `mpilot/` is the plugin as the file carries it: one native adapter per host
  under `mpilot/adapters/` (Claude Code, Codex, OpenCode, Pi, Hermes), the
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
tag it names, which validates the package, checks every source at its pin,
builds it and runs `tests/` on the file, then writes `mpilot/`, the
marketplaces and the notes from it and publishes the tag `mpilot-v<version>`
with `mpilot.mp`, `mpilot-<version>.zip` and the SHA-256 of each. A
version is released once: another file under a published version is refused.
Muro's [project-store.md](https://github.com/acaprino/muro/blob/main/docs/project-store.md)
describes the workflow and its rules.

Do not edit `mpilot/`, `releases/` or the marketplaces by hand: the next
release replaces them.

## The tests

`tests/` holds this repository's own tests of the package. They run on the
unpacked file, against a checkout of Muro (`MURO` below is its path):

```sh
PYTHONPATH=$MURO python -m muro project unpack mpilot.mp --out <folder>
MURO_ROOT=$MURO MURO_PROJECT=<folder> python -m pytest -q tests
```

Without both variables none is collected. Some of them read the pinned sources
from their Git remotes.

Some paths of `mpilot/` are longer than Windows allows by default: clone
with `git clone -c core.longpaths=true`.
