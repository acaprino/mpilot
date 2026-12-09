"""Facts of the real MPilot package (core engineering, docs, plans, Office, papers, costs)."""
import json
import re
import shutil
from pathlib import Path

import pytest

from muro import RouterRow, parse_capabilities, parse_router, validate_capabilities_and_router
from muro.adapters import _skill
from muro.delivery import validate_delivery
from muro.entries import validate_entries
from muro.runtime import Coordinator
from routing_helpers import ROOT, copy_delivery, copy_prompts, proposed
from test_audit_host import INLINE_LIMIT, run

from project_dir import PACKAGE as MPILOT  # the project file, unpacked
PACKAGE = MPILOT


def frontmatter_description(text):
    front = text.split("---")[1]
    raw = next(line for line in front.splitlines() if line.startswith("description:")).split(":", 1)[1].strip()
    return json.loads(raw) if raw.startswith('"') else raw


def test_marionette_records_a_decision_for_every_source():
    manifest = json.loads((MPILOT / "sources.json").read_text(encoding="utf-8"))
    document = json.loads((MPILOT / "delivery.json").read_text(encoding="utf-8"))
    capabilities = parse_capabilities(MPILOT / "capabilities")
    assert validate_delivery(document, capabilities, {s["id"] for s in manifest["sources"]}) == []
    assert {d["source"] for d in document["decisions"]} == ({s["id"] for s in manifest["sources"]}
                                                            | set(document["custom_instructions"]["files"]))


def test_marionette_entries_cover_everything_its_intake_absorbed():
    caps = parse_capabilities(MPILOT / "capabilities")
    plugin = json.loads((MPILOT / "sources.json").read_text(encoding="utf-8"))["plugin"]
    data = json.loads((MPILOT / "entries.json").read_text(encoding="utf-8"))
    assert set(data) == {"entries"} and validate_entries(data, caps, plugin) == []
    assert {c for e in data["entries"] for c in e["capabilities"]} == {c.id for c in caps}


def test_every_marionette_skill_description_is_a_loadable_yaml_scalar(tmp_path):
    caps = parse_capabilities(MPILOT / "capabilities")
    plugin = json.loads((MPILOT / "sources.json").read_text(encoding="utf-8"))["plugin"]
    entries = json.loads((MPILOT / "entries.json").read_text(encoding="utf-8"))["entries"]
    for entry in [None, *entries]:
        front = _skill(plugin, "claude-code", capabilities=caps, entry=entry).split("---", 2)[1]
        value = next(l for l in front.splitlines() if l.startswith("description:"))[len("description: "):]
        assert value.startswith('"') or (": " not in value and " #" not in value and not value.endswith(":")), value


def test_marionette_entries_name_every_absorbed_original_except_its_session_policy():
    manifest = json.loads((MPILOT / "sources.json").read_text(encoding="utf-8"))
    entries = json.loads((MPILOT / "entries.json").read_text(encoding="utf-8"))["entries"]
    claimed = [name for item in entries for name in item.get("absorbs", [])]
    assert len(claimed) == len(set(claimed))
    # i-have-adhd became session policy only (delivery.json), so no entry stands in for it.
    assert sorted(set(manifest["plugin"]["replaces"]) - set(claimed)) == ["i-have-adhd"]
    caps = parse_capabilities(MPILOT / "capabilities")
    assert validate_entries({"entries": entries}, caps, manifest["plugin"]) == []


def test_the_built_skills_name_the_originals_and_keep_the_umbrella_text_whole(tmp_path):
    manifest = json.loads((MPILOT / "sources.json").read_text(encoding="utf-8"))
    entries = json.loads((MPILOT / "entries.json").read_text(encoding="utf-8"))["entries"]
    caps = parse_capabilities(MPILOT / "capabilities")
    umbrella = frontmatter_description(_skill(manifest["plugin"], "claude-code", capabilities=caps, entries=entries))
    assert len(umbrella) <= 1024
    assert manifest["plugin"]["description"].removeprefix("Use when ").replace(":", ";").rstrip(".") in umbrella
    assert umbrella.endswith("Never invoke a skill it absorbs; its entries name them.")
    docs = next(item for item in entries if item["name"] == "mpilot-design-docs")
    text = _skill(manifest["plugin"], "claude-code", capabilities=caps, entry=docs, entries=entries)
    description = frontmatter_description(text)
    assert description.startswith(docs["description"])
    assert "egm-draft" in description and "also when the user names one of them" in description
    assert len(description) <= 1024
    assert re.search(r"^user-invocable: false$", text, re.M)


def test_repository_capabilities_and_router_are_valid():
    from muro import parse_capability
    cap_dir = PACKAGE / "capabilities"
    capabilities = [parse_capability(f) for f in sorted(cap_dir.glob("*.md"))]
    text = (PACKAGE / "ROUTER.md").read_text(encoding="utf-8")
    router_rows = []
    for ln in text.splitlines():
        ln = ln.strip()
        if ln.startswith("|") and ln.endswith("|"):
            parts = [p.strip() for p in ln.split("|")[1:-1]]
            if all(all(c in "- " for c in p) for p in parts):
                continue
            if parts and parts[0].lower() == "id":
                continue
            if len(parts) >= 5:
                router_rows.append(RouterRow(
                    id=parts[0], role=parts[1], when=parts[2],
                    after=parts[3], outputs=parts[4], intents=parts[5]
                ))
    assert validate_capabilities_and_router(capabilities, router_rows) == []


def test_repository_capabilities_and_router_are_valid_through_muro_build():
    from muro_build import validate_capabilities_and_router
    assert validate_capabilities_and_router(PACKAGE / "capabilities", PACKAGE / "ROUTER.md") == []


def test_manifest_declares_a_mode_for_every_source():
    sources = json.loads((PACKAGE / "sources.json").read_text(encoding="utf-8"))["sources"]
    modes = {src["id"]: (src.get("pin"), src.get("release")) for src in sources}
    assert modes == {
        "open-paper-skills": ("static", None),
        "tokeneconomizer": ("release", "v0.1.0"),
        "wayfinder": ("release", "v1.3.2"),
        "genoffice": ("release", "v0.12.852"),
        "i-have-adhd": ("release", "v0.4.1"),
        "egm": ("release", "v0.1.1"),
        "superpowers": ("release", "v7.0.2"),
    }


def test_the_guide_documents_at_least_ten_examples():
    examples = json.loads((PACKAGE / "guide-examples.json").read_text(encoding="utf-8"))["examples"]
    assert len(examples) >= 10


CAPS = {cap.id: cap for cap in parse_capabilities(PACKAGE / "capabilities")}


def test_work_map_follows_wayfinder_and_checks_the_work():
    cap = CAPS["work-map"]
    assert cap.outputs == ["task_map", "spec", "step_sequence"]
    assert "map_structure_valid" not in cap.checks
    for phrase in ("EX-002", "INV-002", "resolve_selection"):
        assert phrase not in cap.body, phrase
    assert "Problem Statement, Solution, User Stories" in cap.body
    assert "no issue tracker" in cap.body


def test_pdf_of_existing_file_has_one_owner():
    assert "A PDF of a file the user already has is a format conversion" in CAPS["office-authoring"].body
    assert any(i["id"] == "office.format-conversion" for i in CAPS["office-files"].intents)


def test_reads_declares_the_data_flow_of_the_package():
    assert CAPS["office-files"].reads == [] and all(cap.after == [] for cap in CAPS.values())
    assert "spec" in CAPS["impl-plan"].reads
    assert "implementation_plan" in CAPS["fresh-review"].reads
    assert validate_capabilities_and_router(list(CAPS.values()), parse_router(PACKAGE / "ROUTER.md")) == []


@pytest.fixture
def package(tmp_path):
    root = tmp_path / "package"
    root.mkdir()
    shutil.copytree(PACKAGE / "capabilities", root / "capabilities")
    shutil.copy2(PACKAGE / "ROUTER.md", root / "ROUTER.md")
    copy_prompts(root)
    copy_delivery(root, PACKAGE)
    return root


def test_ordinary_engineering_task_is_one_coordinator_step(package, tmp_path):
    result = proposed(Coordinator(package, tmp_path / "consumer"), "rinomina questa funzione", ["work-map"])
    assert result["mode"] == "direct"
    assert result["capability"] == "work-map"
    assert "Size the route first" in result["instructions"]
    assert "no map" in result["instructions"]


def test_capabilities_reference_packaged_source_skills_by_their_packaged_name():
    caps = parse_capabilities(MPILOT / "capabilities")
    pattern = re.compile(r"<(?:package_root|[A-Z]{2})>[^\s`'\")]*SKILL\.md")
    for cap in caps:
        assert not pattern.search(cap.body), (cap.id, pattern.search(cap.body).group(0))


def test_the_manifest_declares_the_originals_the_package_replaces():
    from muro import validate_plugin_identity
    plugin = json.loads((MPILOT / "sources.json").read_text(encoding="utf-8"))["plugin"]
    assert "genoffice" in plugin["replaces"] and "egm" in plugin["replaces"]
    assert "ponytail" not in plugin["replaces"] and "explain-anything-html" not in plugin["replaces"]
    assert validate_plugin_identity(plugin) == []


def test_the_eval_gold_is_valid_with_at_least_ten_cases_and_a_no_match():
    from muro.evals import validate_cases
    cases = json.loads((MPILOT / "eval-cases.json").read_text(encoding="utf-8"))
    assert validate_cases(cases, list(CAPS.values())) == [] and len(cases["cases"]) >= 10
    assert any(c["expect"]["status"] == "no_match" for c in cases["cases"])


def test_the_router_holds_all_capabilities_and_parses_under_the_text_cap():
    text = (MPILOT / "ROUTER.md").read_text(encoding="utf-8")
    rows = [line for line in text.splitlines() if line.startswith("| ") and not line.startswith("| id ")]
    assert len(rows) == len(CAPS) == len(parse_router(MPILOT / "ROUTER.md"))


def test_no_capability_body_hardcodes_the_dot_muro_state_folder():
    caps = parse_capabilities(MPILOT / "capabilities")
    rows = parse_router(MPILOT / "ROUTER.md")
    for cap in caps:
        assert ".muro/" not in cap.body, f"{cap.id} still hardcodes .muro/"
    assert validate_capabilities_and_router(caps, rows, plugin_slug="mpilot") == []


def test_skill_md_synthesizes_domain_rich_bounded_discovery_description():
    manifest = json.loads((MPILOT / "sources.json").read_text(encoding="utf-8"))
    caps = parse_capabilities(MPILOT / "capabilities")
    entries = json.loads((MPILOT / "entries.json").read_text(encoding="utf-8"))["entries"]
    skill_text = _skill(manifest["plugin"], "opencode", capabilities=caps, entries=entries)
    fm = skill_text.split("---")[1]
    desc_line = next(line for line in fm.splitlines() if line.startswith("description:"))
    desc = desc_line.split(":", 1)[1].strip()
    if desc.startswith('"'):
        desc = json.loads(desc)
    assert len(desc) <= 1024
    assert "Use when" in desc
    for keyword in ("Office", "design", "TokenEconomizer", "paper"):
        assert keyword.lower() in desc.lower(), keyword
    assert "coordinator" in skill_text
    assert "--classification" in skill_text


def test_the_factory_prompts_name_neither_this_package_nor_one_of_its_capabilities():
    for p_name in ("intake.md", "harmonizer.md", "classify.md"):
        text = (ROOT / "prompts" / p_name).read_text(encoding="utf-8")
        assert not re.search(r"\b(?:mpilot|work-map)\b", text, re.I), f"Domain leak in prompts/{p_name}"


def test_the_focused_plan_of_the_whole_catalog_fits_inline_on_the_host(tmp_path):
    pkg = PACKAGE / "release" / "mpilot" / "adapters" / "codex" / "skills" / "mpilot"
    consumer = tmp_path / "consumer"
    consumer.mkdir()
    task = "Scrivi il design document per il nuovo sistema di code e fallo revisionare."
    full = run(pkg, consumer, "plan", "--compact", "--task", task)
    out = run(pkg, consumer, "plan", "--compact", "--focus", "concept-brief,design-doc,fresh-review,codebase-contracts,design-drift", "--task", task)
    assert len(out.encode("utf-8")) < INLINE_LIMIT < 30000, len(out.encode("utf-8"))
    brief_all = run(pkg, consumer, "plan", "--compact", "--brief", "--task", task)
    assert len(brief_all.encode("utf-8")) < len(out.encode("utf-8")) < len(full.encode("utf-8"))
    data = json.loads(out)
    assert "classification_path" not in data
    assert not Path(data["state_dir"]).resolve().is_relative_to(consumer.resolve())
    entries = {e["id"]: e for e in json.loads(full)["catalog"]}
    assert set(entries) == set(CAPS)
    authored = json.loads((MPILOT / "entries.json").read_text(encoding="utf-8"))["entries"]
    groups = [e for e in data["catalog"] if "id" not in e]
    assert len(groups) == len(authored) - 1
    assert all("mpilot-" not in json.dumps(group["capabilities"]) for group in groups)
    assert not (consumer / ".mpilot").exists()


def test_every_multi_intent_capability_of_the_example_declares_its_scope():
    from muro.core import parse_capability
    for path in sorted((PACKAGE / "capabilities").glob("*.md")):
        cap = parse_capability(path)
        if len(cap.intents) > 1:
            assert set(cap.intent_checks) == {intent["id"] for intent in cap.intents}, cap.id


def test_the_file_step_scopes_the_checks_of_reading_and_of_editing_apart():
    cap = CAPS["office-files"]
    reading, editing = cap.checks_for("office.content-extraction"), cap.checks_for("office.file-editing")
    assert "conversion_loss_reported" in reading and "post_edit_check_clean" not in reading
    assert "post_edit_check_clean" in editing and "conversion_loss_reported" not in editing


def test_marionette_gold_covers_abstention_and_operation_boundaries():
    cases = json.loads((MPILOT / "eval-cases.json").read_text(encoding="utf-8"))["cases"]
    by_id = {case["id"]: case for case in cases}
    assert any(case["expect"]["status"] == "needs_clarification" for case in cases)
    assert by_id["docx-to-pdf"]["expect"]["selections"][0]["intent"] == "office.format-conversion"
    assert by_id["deep-chat-veto"]["expect"]["status"] == "no_match"
    caps = {cap.id: cap for cap in parse_capabilities(MPILOT / "capabilities")}
    for case in cases:
        if any(len(caps[name].intents) > 1 or caps[name].needs for name in case["expect"]["capabilities"]):
            assert "selections" in case["expect"], case["id"]


def test_shipped_catalog_declares_no_forced_prerequisites(package, tmp_path):
    coordinator = Coordinator(package, tmp_path / "consumer")
    assert all(not cap.after for cap in coordinator.capabilities.values())
    task = "Draft the design doc, write an implementation plan and review the plan"
    ids = ["design-doc", "impl-plan", "fresh-review"]
    result = proposed(coordinator, task, ids)
    assert result["plan"] == ids


def test_active_bodies_deliver_outputs_without_direct_managed_map_writes(package, tmp_path):
    coordinator = Coordinator(package, tmp_path / "consumer")
    for name in ("office-deck", "design-doc", "impl-plan", "paper-search", "fresh-review"):
        body = coordinator.capabilities[name].body
        assert "## Output handoff" in body, name
        assert "Do not edit" in body, name
        assert "Write outputs to `.muro/map.md" not in body, name
        assert "Write to `.muro/map.md" not in body, name


def test_mpilot_engineering_co_invokes_active_ui_or_motion_skills_on_ux_feedback_defects():
    manifest = json.loads((MPILOT / "sources.json").read_text(encoding="utf-8"))
    entries = json.loads((MPILOT / "entries.json").read_text(encoding="utf-8"))["entries"]
    caps = parse_capabilities(MPILOT / "capabilities")
    eng = next(item for item in entries if item["name"] == "mpilot-engineering")
    description = frontmatter_description(
        _skill(manifest["plugin"], "codex", capabilities=caps, entry=eng, entries=entries)
    )
    assert len(description) <= 1024
    assert "muiux" not in description.lower()
    lowered = description.lower()
    for cue in ("immediate feedback", "perceived latency", "active ui/ux or motion skills"):
        assert cue in lowered, cue
