## Markdown documentation

Do not add, run, or require automated checks of the repository's Markdown documentation, including its formatting, links, contents, and consistency with code. Review documentation changes by reading them. Test executable behavior, including Markdown input or output where the product supports it.

## Verifying MPilot

Edit the project through `mpilot.mp`. The plugin and marketplaces are generated.
Keep the workflow call and `muro_ref` on the same Mukade commit. Before a release
make sure the commit is available upstream. Follow `factory/docs/project-store.md#store-lab`
in that checkout. After intake or harmonization, trace each changed output to
its consumer and check a nearby request that should take a different path.

From this store, set `MURO_ROOT` to the absolute path of `factory/` in that Mukade checkout and `work` to a new temporary directory.

```sh
export MURO_ROOT PYTHONPATH="$MURO_ROOT" MURO_PROJECT="$work/project"
export STORE_PROJECT_SHA256="$(sha256sum "mpilot.mp" | cut -d' ' -f1)"
python -m muro project verify mpilot.mp --build-info
python -m muro project unpack mpilot.mp --out "$MURO_PROJECT"
python -m muro.store_lab "$MURO_PROJECT" --store . --report "$work/lab.json"
```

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
python -m muro eval design --manifest "$MURO_PROJECT/sources.json" --cases .github/context-cases.json
python -m muro eval check --manifest "$MURO_PROJECT/sources.json" --cases .github/context-cases.json
python -m muro eval prepare --context --manifest "$MURO_PROJECT/sources.json" --cases .github/context-cases.json
python -m muro review --adversarial --manifest "$MURO_PROJECT/sources.json"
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
