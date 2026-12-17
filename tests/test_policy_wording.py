"""Absorbed content is not altered, except for harmonization and coexistence (owner, 2026-11-12).

MPilot carries i-have-adhd v0.5.0 and open-paper-skills' scholarly-source rule in
their own words (Ponytail moved to MCoder on 2026-12-01). Every difference must be
a line marked `[MPilot]` and explained in `delivery.json`.
"""
import json

import pytest

from muro.delivery import always_on_limit
from muro.sources import _blob, source_repository

from project_dir import PACKAGE  # the project file, unpacked
MARK = "[MPilot]"


def read_json(name):
    return json.loads((PACKAGE / name).read_text(encoding="utf-8"))


@pytest.fixture(scope="module")
def originals():
    wanted = {"i-have-adhd": "skills/i-have-adhd/SKILL.md",
              "open-paper-skills": "skills/paper-search/SKILL.md"}
    texts = {}
    for src in read_json("sources.json")["sources"]:
        if src["id"] in wanted:
            with source_repository(src, PACKAGE) as repo:
                texts[src["id"]] = _blob(repo, src["commit"], wanted[src["id"]]).decode("utf-8").replace("\r\n", "\n")
    assert set(texts) == set(wanted)
    texts["i-have-adhd"] = texts["i-have-adhd"].split("\n---\n", 1)[1]
    texts["open-paper-skills"] = texts["open-paper-skills"].split(
        "A source that is off is off on every route.", 1)[1].split("\n\n", 1)[0]
    texts["open-paper-skills"] = "A source that is off is off on every route." + texts["open-paper-skills"]
    return texts


@pytest.fixture(scope="module")
def policy():
    return read_json("delivery.json")["always_on"]


def lines(text):
    return [line for line in text.split("\n") if line.strip()]


def test_every_line_of_both_originals_is_in_the_policy_unchanged(originals, policy):
    carried = set(lines(policy))
    for line in lines(originals["i-have-adhd"]):
        assert line in carried, line
    for line in lines(originals["open-paper-skills"]):
        assert line in carried, line
    assert "Ponytail" not in policy


def test_the_originals_keep_their_order_and_their_strict_rules(originals, policy):
    carried = lines(policy)
    for name in originals:
        cursor = 0
        for line in lines(originals[name]):
            assert line in carried[cursor:], (name, line)
            cursor = carried.index(line, cursor) + 1
    for strict in ("The reader has ADHD.", "### 5. Restate state every turn", "### 9. Cap lists to 5 items",
                   "name ONE thing the reader can do in under two minutes",
                   'Turn them off only when the reader says "stop adhd mode" or "normal mode".'):
        assert strict in policy, strict


def test_everything_else_in_the_policy_is_marked_as_marionettes(originals, policy):
    source_lines = {line for text in originals.values() for line in lines(text)}
    for name in ("recap-adhd.md", "adhd-sempre-attivo.md"):
        owner = (PACKAGE / "custom-instructions" / name).read_text(encoding="utf-8")
        assert owner.strip() in policy, name
        source_lines.update(lines(owner))
    own = [line for line in lines(policy) if line not in source_lines]
    header = own[:2]
    assert header[0] == "# MPilot session policy" and "each in its own words" in header[1]
    assert all(MARK in line for line in own[2:]), own[2:]
    # Header (2), ADHD scope and two boundaries, scholarly heading/binding (2), always-on scope line, recap line.
    assert len(own) == 9


def test_an_explanation_request_defers_neutrally_to_any_active_explainer_skill(policy):
    carried = lines(policy)
    marked = [line for line in carried if MARK in line and "active explainer skill" in line]
    assert len(marked) == 1
    assert "mpilot-explainer" not in policy
    assert "stay in the reply" in marked[0]
    assert carried[carried.index(marked[0]) - 1].startswith('1. User asks to "explain" or "walk me through." Explain fully.')
    reason = next(item["reason"] for item in read_json("delivery.json")["decisions"]
                  if item["source"] == "i-have-adhd" and item["form"] == "always-on")
    assert "Changes for coexistence" in reason


def test_debug_spiral_defers_to_the_debugging_method_during_an_investigation(policy):
    carried = lines(policy)
    index = next(i for i, line in enumerate(carried) if line.startswith("3. Debug spiral."))
    boundary = carried[index + 1]
    assert MARK in boundary and "mpilot-engineering" in boundary
    assert "stop conditions" in boundary


def test_each_change_is_explained_as_coexistence_in_the_delivery_decisions(policy):
    document = read_json("delivery.json")
    assert len(policy) <= always_on_limit(document)
    reasons = {item["source"]: item for item in document["decisions"] if item["form"] == "always-on"}
    assert set(reasons) == {"i-have-adhd", "open-paper-skills", "custom-instructions/recap-adhd.md",
                            "custom-instructions/adhd-sempre-attivo.md"}
    # Owner, 2026-12-17: always on. The standalone original is opt-in, and the record says so.
    assert "opt-in" in reasons["i-have-adhd"]["reason"] and ".i-have-adhd-always" in reasons["i-have-adhd"]["reason"]
    assert "loads in every session" not in reasons["i-have-adhd"]["reason"]
    assert "does not widen the rules" in reasons["custom-instructions/adhd-sempre-attivo.md"]["reason"]
    assert "not altered except for harmonization and coexistence" in reasons["i-have-adhd"]["reason"]
    assert MARK in reasons["i-have-adhd"]["reason"] and "coexistence" in reasons["i-have-adhd"]["reason"]
    assert "artifact" in reasons["i-have-adhd"]["reason"]
    assert "rule 10" in reasons["custom-instructions/recap-adhd.md"]["reason"]
    assert "scholarly literature retrieval" in reasons["open-paper-skills"]["reason"]
    assert "[MPilot]" in reasons["open-paper-skills"]["reason"]
    dropped = [item["content"] for item in document["decisions"]
               if item["source"] == "i-have-adhd" and item["form"] == "dropped"]
    assert not any("diagnostic opening" in content or "five-item" in content for content in dropped)


def test_reply_rules_apply_without_invocation_in_antigravity(policy):
    """An added scope line can override every preserved line of the source."""
    import hashlib
    from pathlib import Path

    assert "[MPilot] These rules shape your replies to the user." in policy
    assert "Applica le regole i-have-adhd dal primo turno di ogni sessione" in policy
    approved = json.loads((Path(__file__).parents[1] / ".github/context-cases.json").read_text(encoding="utf-8"))
    assert hashlib.sha256(policy.encode()).hexdigest() == approved["policy_sha256"]
    rules = PACKAGE / "release/mpilot/adapters/antigravity/rules/AGENTS.md"
    assert rules.read_text(encoding="utf-8").endswith(policy)
