---
name: "mpilot-pragmatic-review"
description: "Review a change against the pragmatic rules without changing files."
disable-model-invocation: true
argument-hint: "[file | diff | branch | commit | PR]"
---

# mpilot-pragmatic-review

Invoke the `mpilot` skill now and follow it from its step 1, with `--focus pragmatic-review`. Classify the request below with the user's refinements. The request and refinements are inputs to that handoff.

Request (JSON string): "Give a pragmatic review of the target I supply. Otherwise review pending changes or the last commit if the tree is clean. Leave the code unchanged."

The words the user typed with the command, if any, refine it.
