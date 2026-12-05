"""Integration contract for the open-paper-skills intake (paper-search only since 2026-12-01).

Owner decision of 2026-12-01: keep only paper-search in MPilot; explain-anything-html
was removed because HTML explainers are owned exclusively by MXplain.
"""
import json
import re
import shutil

import pytest

from muro import parse_capabilities, parse_router
from muro.entries import validate_entries
from muro.runtime import Coordinator
from routing_helpers import ROOT, copy_delivery, decision

from project_dir import PACKAGE  # the project file, unpacked
COMMIT = "ece1b2946bc406353cbbab93e74be685b281b9aa"
HELPERS = "<package_root>/scripts/open-paper-skills/skills"
KEPT = {
    "paper-search": ("literature-search", ["research.literature-search", "research.paper-reading"]),
}
REMOVED = ("html-explanation", "paper-wiki", "paper-figure", "research-practice", "research-pitch", "session-handoff")
DROPPED_SKILLS = ("explain-anything-html", "paper-wiki-manager", "drawio-paper", "codex-paper-figure-skill",
                  "research-bible", "sell-research-honestly", "session-handoff")


@pytest.fixture
def coordinator(tmp_path):
    package = tmp_path / "package"
    package.mkdir()
    for directory in ("capabilities", "prompts"):
        shutil.copytree((PACKAGE if directory == "capabilities" else ROOT) / directory, package / directory)
    shutil.copy2(PACKAGE / "ROUTER.md", package / "ROUTER.md")
    copy_delivery(package, PACKAGE)
    return Coordinator(package, tmp_path / "consumer")


def route(coordinator, task, pairs):
    answer = decision(coordinator, task, [name for name, _ in pairs], set())
    for selection, (_, intent) in zip(answer["selections"], pairs):
        selection["intent"] = intent
    return coordinator.propose(task, set(), classification=answer)


def source():
    manifest = json.loads((PACKAGE / "sources.json").read_text(encoding="utf-8"))
    return manifest, next(s for s in manifest["sources"] if s["id"] == "open-paper-skills")


def catalog():
    return {cap.id: cap for cap in parse_capabilities(PACKAGE / "capabilities")}


def test_manifest_pins_head_and_selects_only_paper_search():
    manifest, src = source()
    assert src["repo_url"] == "https://github.com/pengqianhan/open-paper-skills"
    assert src["commit"] == COMMIT and src["pin"] == "static" and "release" not in src
    assert src["license"] == "MIT" and src["copyright"] == "Copyright (c) 2026 pengqianhan"
    assert sorted(src["selected_paths"]) == ["skills/paper-search/SKILL.md",
                                             "skills/paper-search/scripts/paper_search.py"]
    assert "collected-skills/**" in src["excluded_paths"]
    assert src["intake"]["goal"] and "2026-12-01" in src["intake"]["goal"]
    assert [dep["name"] for dep in src["runtime_deps"]] == ["uv, or Python 3.11+ (standard library; optional truststore)"]
    assert all(dep["bundled"] is False for dep in src["runtime_deps"])
    replaces = manifest["plugin"]["replaces"]
    assert "paper-search" in replaces
    assert not set(DROPPED_SKILLS) & set(replaces)


def test_kept_capabilities_match_the_router_and_the_removed_ones_are_gone():
    caps = catalog()
    rows = {row.id: row for row in parse_router(PACKAGE / "ROUTER.md")}
    for name, (role, intents) in KEPT.items():
        cap = caps[name]
        assert cap.role == role and rows[name].role == role
        assert [intent["id"] for intent in cap.intents] == intents
        assert all(intent["excludes"] for intent in cap.intents)
        assert cap.when == "—" and cap.after == [] and cap.needs == [] and cap.hooks == []
        assert cap.resumable is False
        assert f"open-paper-skills (pengqianhan/open-paper-skills@{COMMIT[:8]}, static since 2026-12-04, head before)" in cap.body
        assert "## Output handoff" in cap.body and "<state_dir>/map.md" in cap.body
        assert HELPERS in cap.body
        for check in cap.checks:
            assert f"**{check}**" in cap.body
    assert caps["paper-search"].outputs == ["literature_findings"] and caps["paper-search"].conflicts == []
    for name in REMOVED:
        assert name not in caps and name not in rows
        assert [cap.id for cap in caps.values() if name in cap.body] == [], name


def test_every_helper_path_named_by_a_capability_is_a_selected_path():
    _, src = source()
    caps = catalog()
    found = 0
    for name in KEPT:
        for match in re.findall(re.escape(HELPERS) + r"/([A-Za-z0-9_./-]+\.(?:md|py|toml|html))", caps[name].body):
            found += 1
            upstream = match[: -len("SKILL.source.md")] + "SKILL.md" if match.endswith("SKILL.source.md") else match
            assert f"skills/{upstream}" in src["selected_paths"], (name, match)
    assert found >= 2


def test_paper_search_runs_alone_as_one_direct_step(coordinator):
    result = route(coordinator, "Trova il paper originale di Raft", [("paper-search", "research.literature-search")])
    assert result["mode"] == "direct" and result["capability"] == "paper-search"
    assert result["required_outputs"] == ["literature_findings"]
    assert result["package_root"] and "# " in result["instructions"]


def test_discovery_entries_cover_paper_search_without_explainer_entry():
    manifest, _ = source()
    caps = parse_capabilities(PACKAGE / "capabilities")
    document = json.loads((PACKAGE / "entries.json").read_text(encoding="utf-8"))
    assert validate_entries(document, caps, manifest["plugin"]) == []
    by_name = {entry["name"]: entry for entry in document["entries"]}
    assert by_name["mpilot-papers"]["capabilities"] == ["paper-search"]
    assert by_name["mpilot-papers"]["absorbs"] == ["paper-search"]
    assert "mpilot-explainer" not in by_name
    assert "mpilot-research" not in by_name
    assert by_name["mpilot-engineering"]["capabilities"] == ["work-map"]


def test_delivery_accounts_for_what_stays_and_what_was_removed():
    document = json.loads((PACKAGE / "delivery.json").read_text(encoding="utf-8"))
    mine = [item for item in document["decisions"] if item["source"] == "open-paper-skills"]
    kept = sorted(target for item in mine if item["form"] == "capability" for target in item["targets"])
    assert kept == ["paper-search"]
    assert {item["form"] for item in mine} == {"capability", "always-on", "dropped"}
    [policy] = [item for item in mine if item["form"] == "always-on"]
    assert "A source that is off is off on every route" in policy["content"]
    assert policy["targets"] == []
    dropped = " ".join(item["content"] for item in mine if item["form"] == "dropped")
    for skill in (*DROPPED_SKILLS, "explain-paper-html"):
        assert skill in dropped, skill
