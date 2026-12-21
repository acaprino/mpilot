"""Pragmatic Programmer inside MPilot, including the original local event handlers."""
import json
import os
import shutil
import subprocess
from pathlib import Path

import pytest

from project_dir import PACKAGE
from store_project import CAPABILITIES

SOURCE = "pragmatic-programmer"
PIN = "4ba3a50dd2e5e3b4978ebd1996ed43b53732c5ce"


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def test_pragmatic_input_is_pinned_and_ships_only_runtime_material(release):
    source = next(s for s in read(PACKAGE / "sources.json")["sources"] if s["id"] == SOURCE)
    assert source["repo_url"] == "https://github.com/malwarebo/pragmatic-programmer.git"
    assert (source["pin"], source["commit"], source["license"]) == ("static", PIN, "NOASSERTION")
    original = PACKAGE / "inputs" / SOURCE
    helpers = release / "scripts" / SOURCE
    assert not (original / "LICENSE").exists()
    assert not (release / "LICENSES" / f"{SOURCE}.txt").exists()
    assert f"{SOURCE} — No license declared" in (release / "NOTICE.md").read_text(encoding="utf-8")
    for path in ("hooks/runtime.js", "hooks/activate.js", "hooks/mode-tracker.js", "hooks/subagent.js",
                 "skills/pragmatic-review/references/rules.md", "skills/pragmatic-review/SKILL.md",
                 "skills/pragmatic-programmer/SKILL.md"):
        target = path.removeprefix("skills/pragmatic-programmer/").replace("SKILL.md", "SKILL.source.md")
        assert (original / path).read_bytes() == (helpers / target).read_bytes()
    assert not list(helpers.rglob("SKILL.md"))
    for name in ("evals", "tests", "AGENTS.md", ".cursor", ".claude-plugin", ".codex-plugin"):
        assert (original / name).exists() and not (helpers / name).exists()


def test_mode_estimate_and_review_have_independent_outputs_and_consumers():
    caps = CAPABILITIES
    assert "pragmatic-work" not in caps
    for name, output in (("pragmatic-mode", "mode_update"), ("pragmatic-review", "review_verdict"),
                         ("engineering-estimate", "effort_estimate")):
        assert caps[name].outputs == [output] and not caps[name].after and not caps[name].needs
        assert output in caps["work-map"].reads
    assert "review_verdict" in caps["systematic-debugging"].reads
    assert "debugging_report" in caps["pragmatic-review"].reads
    assert "mode_update" not in caps["pragmatic-review"].reads
    delivery = read(PACKAGE / "delivery.json")
    commands = {c["name"]: c["capabilities"] for c in delivery["commands"]}
    assert commands["mpilot-pragmatic-review"] == ["pragmatic-review"]
    assert {"pragmatic-mode", "work-map", "systematic-debugging"} <= set(commands["mpilot-pragmatic-programmer"])
    assert {w["host"] for w in delivery["hooks"] if w["capability"] == "pragmatic-mode"} == {"codex", "claude-code"}


@pytest.mark.parametrize("host,prefix", [("codex", "$"), ("claude-code", "/")])
def test_packaged_mode_hooks_share_state_and_leave_other_commands_alone(release, tmp_path, host, prefix):
    if not shutil.which("node"):
        pytest.skip("Node.js is required for the source hooks")
    base = release / "adapters" / host / "skills" / "mpilot"
    doc = read(base / "delivery.json")
    events = {w["event"]: w for w in doc["hooks"] if w["host"] == host and w["capability"] == "pragmatic-mode"}
    assert set(events) == {"SessionStart", "SubagentStart", "UserPromptSubmit"}
    env = dict(PATH=os.environ["PATH"], HOME=str(tmp_path), XDG_CONFIG_HOME=str(tmp_path / "config"),
               PLUGIN_DATA=str(tmp_path / "state"))
    if os.name == "nt":
        env["SystemRoot"] = os.environ["SystemRoot"]

    def fire(event, **payload):
        wiring = events[event]
        assert wiring["timeout"] == 10 and wiring["run"][0] == "node"
        argv = [part.replace("<package_root>", str(base)) for part in wiring["run"]]
        result = subprocess.run(argv, input=json.dumps(dict(payload, cwd=str(tmp_path))), cwd=tmp_path, env=env,
                                check=True, capture_output=True, encoding="utf-8", timeout=10)
        assert not result.stderr
        if not result.stdout:
            return ""
        response = json.loads(result.stdout)["hookSpecificOutput"]
        assert response["hookEventName"] == event
        return response["additionalContext"]

    mode = prefix + "mpilot:mpilot-pragmatic-programmer"
    startup = fire("SessionStart", source="startup")
    assert "MODE: ON" in startup and "TEST-2" in startup and "DBG-8" in startup and len(startup) < 10000
    assert not fire("UserPromptSubmit", prompt="Test the phrase exit pragmatic mode")
    assert not fire("UserPromptSubmit", prompt="normal mode")
    assert fire("SubagentStart") == startup
    assert "MODE: OFF" in fire("UserPromptSubmit", prompt=mode + " off")
    assert not fire("UserPromptSubmit", prompt=prefix + "mpilot:mpilot-pragmatic-review")
    assert not fire("SessionStart", source="compact")
    assert not fire("SubagentStart")
    assert fire("SessionStart", source="resume") == startup
    assert "current session is unchanged" in fire("UserPromptSubmit", prompt=mode + " default off")
    assert fire("SessionStart", source="compact") == startup
    assert not fire("SessionStart", source="clear")
    assert "MODE: ON" in fire("UserPromptSubmit", prompt=mode + " fix the parser")
    assert fire("SubagentStart") == startup
    assert "MODE: OFF" in fire("UserPromptSubmit", prompt="exit pragmatic mode")
