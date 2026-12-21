## Markdown documentation

Do not add, run, or require automated checks of the repository's Markdown documentation, including its formatting, links, contents, and consistency with code. Review documentation changes by reading them. Test executable behavior, including Markdown input or output where the product supports it.

## Verifying MPilot

Edit the project through `mpilot.mp`. The plugin and marketplaces are generated.
Keep the workflow call and `mukade_ref` on the same Mukade commit. Before a release
make sure the commit is available upstream. Follow `factory/docs/project-store.md#store-lab`
in that checkout. After intake or harmonization, trace each changed output to
its consumer and check a nearby request that should take a different path.

From this store, set `MUKADE_ROOT` to the absolute path of `factory/` in that Mukade checkout and `work` to a new temporary directory.

```sh
export MUKADE_ROOT PYTHONPATH="$MUKADE_ROOT" MUKADE_PROJECT="$work/project"
export STORE_PROJECT_SHA256="$(sha256sum "mpilot.mp" | cut -d' ' -f1)"
python -m mukade project verify mpilot.mp --build-info
python -m mukade project unpack mpilot.mp --out "$MUKADE_PROJECT"
python -m mukade.store_lab "$MUKADE_PROJECT" --store . --report "$work/lab.json"
```

Keep the native routes in `native-workflows.json` separate from the packaged coordinator. Resolve the references in `native-sources.json` against the installed profile by skill name and original content. Leave the entire route pending if a step is missing. Never run commands or hooks during preview.

This replays the carried release. CI also compares a new packaged build and
sets `MURO_BUILD` for store tests. Review `uncovered_intents` and `graph_only`.
Author each intent, repeated step and conditional need. Keep replay, blind
selection, activation and live-host evidence separate.

Distinguish diagnosis from a requested fix. Separate document drafting, fresh review, conversion and editing. For two operations on one file, preserve both step IDs and check what the second receives.

## Check context and intent boundaries

Use the unpacked project and the pinned Mukade factory.
Keep the store's pinned build and its result separate until the workflow is
updated. From this store, with its `factory/` on PYTHONPATH, run

```sh
python -m mukade eval design --manifest "$MUKADE_PROJECT/sources.json" --cases .github/context-cases.json
python -m mukade eval check --manifest "$MUKADE_PROJECT/sources.json" --cases .github/context-cases.json
python -m mukade eval prepare --context --manifest "$MUKADE_PROJECT/sources.json" --cases .github/context-cases.json
python -m mukade review --adversarial --manifest "$MUKADE_PROJECT/sources.json"
```

Record what the standalone host requires to activate the original ADHD
instructions. Test both a fresh installation and the explicitly enabled
reference. MPilot deliberately starts its reply guidance with the session.
Check turns without a skill, a topic change, artifact formatting, stop behavior,
the owner's progress recap and the independent scholarly-source constraint.
A recap alone cannot prove every communication rule was loaded. Re-read every
marked line before changing the reviewed policy hash.

Run the paired trials once alone and once beside MCoder with both folded
and unfolded skills. Verify actual IDE loading and actions separately from
CLI adapter registration and offline replay.
