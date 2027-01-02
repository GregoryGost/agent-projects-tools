"""Check the published contracts. Client dispatch and engine behavior require live trials."""

import json
from pathlib import Path
import re
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from validate_materials import explicit_dependencies  # noqa: E402


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


PROFILE = read(".agents/project.template.md")
README = read("README.md")
COORDINATION = read(".agents/rules/subagent_coordination.md")
ROUTING = read(".agents/rules/request_routing.md")
GAME = {"game-design", "game-economy", "game-level-design", "game-playtesting",
        "game-accessibility", "game-audio", "game-vfx"}
SPECIALIZATIONS = {"simulation-validation", "vehicle-dynamics", "tire-dynamics",
                   "powertrain-simulation", "terrain-simulation"}
REVIEWERS = {"simulation_reviewer", "gameplay_reviewer"}
INTEGRATOR = "game_asset_integrator"


def section(text, heading):
    start = re.search(rf"(?m)^(#+) {re.escape(heading)}\s*$", text)
    if start is None:
        raise AssertionError(f"Missing section {heading}")
    return re.split(r"(?m)^#{1,%d} " % len(start[1]), text[start.end():], maxsplit=1)[0]


def table(text, first_column):
    """Read one Markdown contract table, rejecting duplicate or malformed rows."""
    lines = text.splitlines()
    start, = (i for i, line in enumerate(lines) if line.startswith(f"| {first_column} |"))
    columns = lines[start].count("|") - 1
    rows = {}
    for line in lines[start + 2:]:
        if not line.startswith("|"):
            break
        cells = [re.sub(r"^`([^`]+)`$", r"\1", c.strip())
                 for c in line.strip("|").split("|")]
        if len(cells) != columns or cells[0] in rows:
            raise AssertionError(f"Invalid table row {line}")
        rows[cells[0]] = cells[1:]
    return rows


class GameProfiles(unittest.TestCase):
    def test_exact_pairs_dependencies_and_selection(self):
        stack = section(PROFILE, "Active Stack Profiles")
        rules = section(PROFILE, "Active Rules")
        skills = section(PROFILE, "Active Skills")
        for key in GAME | SPECIALIZATIONS | {"simulation-core"}:
            with self.subTest(key=key):
                filename = key.replace("-", "_") + ".md"
                rule = f".agents/rules/{filename}"
                skill = f".agents/skills/{key}/SKILL.md"
                base = ({"simulation-core", ".agents/rules/simulation_core.md"}
                        if key in SPECIALIZATIONS else set())
                self.assertEqual(explicit_dependencies(read(rule)), base | {key})
                self.assertEqual(explicit_dependencies(read(skill)), base | {rule})
                self.assertIn(f"- `{key}`\n", stack)
                self.assertIn(filename, rules)
                self.assertIn(key, skills)
                self.assertEqual(PROFILE.count(f"Active rule/skill: `{filename} + {key}`"), 1)
                self.assertIn(f"({rule})", README)
                self.assertIn(f"({skill})", README)

    def test_metadata_and_worked_cases(self):
        for key in GAME | SPECIALIZATIONS | {"simulation-core"}:
            with self.subTest(key=key):
                package = Path(".agents/skills") / key
                metadata = read(package / "agents/openai.yaml")
                self.assertIn(f"Use ${key} ", metadata)
                self.assertIn("(references/verification.md)", read(package / "SKILL.md"))
                case = read(package / "references/verification.md")
                self.assertIn("https://", section(case, "Further reading"))

    def test_engine_extensions_do_not_activate_game_profiles(self):
        for key in ("unreal-editor", "unity-editor", "unreal-rendering", "unreal-animation",
                    "unreal-physics", "unreal-gameplay", "unreal-world", "unreal-testing",
                    "unreal-performance", "unreal-ui", "blender-unreal", "blender-unity"):
            with self.subTest(key=key):
                for path in (f".agents/skills/{key}/SKILL.md",
                             f".agents/rules/{key.replace('-', '_')}.md"):
                    dependencies = explicit_dependencies(read(path))
                    for name in GAME | SPECIALIZATIONS | {"simulation-core"}:
                        self.assertNotIn(name, dependencies)
                        self.assertNotIn(f".agents/rules/{name.replace('-', '_')}.md",
                                         dependencies)


class DelegatedReview(unittest.TestCase):
    def test_domain_and_role_boundaries(self):
        domains = table(COORDINATION, "Domain")
        for name, (_, assignments) in domains.items():
            with self.subTest(domain=name):
                game_roles = {role for role in REVIEWERS | {INTEGRATOR}
                              if f"`{role}`" in assignments}
                expected = {"software": REVIEWERS, "game-content": REVIEWERS | {INTEGRATOR}}
                self.assertEqual(game_roles, expected.get(name, set()))
        self.assertIn("game-content", domains)
        self.assertIn("software", domains)
        self.assertIn("An absent field preserves the software-only limit", COORDINATION)
        for text in (read("AGENTS.md"), PROFILE, ROUTING):
            self.assertIn("game-content", text)

    def test_content_cannot_own_executable_logic_or_standalone_writes(self):
        rows = table(ROUTING, "Requested operation")
        graph, = (r for action, r in rows.items() if "Blueprint" in action)
        self.assertEqual(graph[:2], ["software", "implementation"])
        content = {mode: owner for domain, mode, owner in rows.values()
                   if domain == "game-content"}
        self.assertIn(INTEGRATOR, content["implementation"])
        self.assertNotIn(INTEGRATOR, content["review-only"])
        for reviewer in REVIEWERS:
            self.assertIn(reviewer, content["review-only"])
            self.assertNotIn(reviewer, content["implementation"])
        self.assertIn("No writes or automatic corrections", COORDINATION)

    def test_native_roles_preserve_review_and_handoff_restrictions(self):
        manifest = json.loads(read(".agents/roles/manifest.json"))
        roles = {row["id"]: row for row in manifest["roles"]}
        for role in REVIEWERS | {INTEGRATOR}:
            with self.subTest(role=role):
                self.assertEqual(roles[role]["codex"]["disable_request_permissions_tool"],
                                 role in REVIEWERS)
                self.assertEqual(roles[role]["kilo"]["read_only"], role in REVIEWERS)
                source = read(f".agents/roles/{role}.md")
                for required in ("request_routing.md", "subagent_coordination.md",
                                 "task_scope_id", "assignment_id", "in-session-only",
                                 "local-ephemeral", "REQUIRED REPORT", "game-content"):
                    self.assertIn(required, source)
                if role in REVIEWERS:
                    self.assertIn("Read-only.", source)
                    self.assertIn("Report contamination and stop", source)
                    self.assertIn("Missing mandatory evidence blocks acceptance", source)
                else:
                    self.assertIn("Never approve your own output", source)

    def test_depth_and_profile_example(self):
        levels = table(COORDINATION, "Review depth")
        self.assertEqual({key: int(row[0]) for key, row in levels.items()},
                         {"standard": 1, "enhanced": 2, "critical": 2})
        self.assertIn("Each covers full scope", levels["critical"][1])
        self.assertIn("separate", levels["critical"][2])
        example = section(README, "Independent Asset Validation").split("~~~")[0]
        fields = dict(re.findall(r"(?m)^- ([^:\n]+): (.+)$", example))
        profile = section(PROFILE, "Independent Asset Validation")
        for field in fields:
            self.assertIn(f"- {field}:", profile)
        self.assertIn(fields["Review depth"], levels)
        self.assertIn(fields["Reconstruction inputs"], table(COORDINATION, "Reconstruction inputs"))
        self.assertEqual(fields["Reconstruction isolation"], "required")
        self.assertEqual(fields["Maximum critical review rounds"], "3")
        self.assertEqual(fields["Stop on clean review"], "true")

    def test_independence_across_batches(self):
        policy = section(COORDINATION, "Review depth and repeated assignments")
        for phrase in ("unique assignment", "fresh invocation", "Withhold siblings' answers",
                       "even with one slot", "Never decide by vote", "invalidate affected results",
                       "Stop on a clean round", "unreviewed changes"):
            self.assertIn(phrase, policy)
        for path in (".codex/runtime.md", ".kimi-code/runtime.md", ".kilo/runtime.md"):
            self.assertIn("isolated control builds", read(path))
            self.assertIn("Exclude prior conclusions", read(path))

    def test_control_build_checks_content_loaded_before_the_assignment(self):
        trial = section(COORDINATION, "Controlled reconstruction from delivered documentation")
        preflight = trial.split("| Reconstruction inputs |")[0]
        for marker in ("before dispatch", "`AGENTS.md`", "`AGENT_PROJECT.md`",
                       "mandatory project file", "block that claim", "Never skip"):
            self.assertIn(marker, preflight)
        self.assertIn("automatically loaded context", read(".agents/roles/modeler_3d.md"))
        self.assertIn("A-derived values", section(PROFILE, "Independent Asset Validation"))
        self.assertLess(trial.index("freeze B"), trial.index("provide the comparison criteria"))

    def test_control_build_requires_isolation_and_separate_permission(self):
        inputs = table(COORDINATION, "Reconstruction inputs")
        self.assertEqual({name: row[:3] for name, row in inputs.items()}, {
            "drawings only": ["yes", "no", "no"],
            "drawings and approved original references": ["yes", "yes", "no"],
        })
        trial = section(COORDINATION, "Controlled reconstruction from delivered documentation")
        self.assertIn("Never create B in `review-only`", trial)
        self.assertIn("If isolation is unverifiable", trial)
        self.assertIn("`BLOCKED`", trial)
        self.assertLess(trial.index("freeze B"), trial.index("compares A and B"))
        route, = (row for key, row in table(ROUTING, "Requested operation").items()
                  if "control model" in key)
        self.assertEqual(route[:2], ["`3d-assets` or `mechanical-cad`", "implementation"])
        self.assertIn("modeler_3d", route[2])
        self.assertIn("Never access model A", read(".agents/roles/modeler_3d.md"))
