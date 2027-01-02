"""Regression tests for material selection and the opt-in geometry diagnostics."""

import json
import os
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / ".agents/skills"
sys.path.insert(0, str(ROOT / "scripts"))
from validate_materials import explicit_dependencies  # noqa: E402


class ProfileTests(unittest.TestCase):
    def test_exact_dependencies_and_profile_pairs(self):
        template = (ROOT / ".agents/project.template.md").read_text(encoding="utf-8")
        for key, base in {
            "mechanical-geometry": None,
            "reference-reconstruction": "mechanical-geometry",
            "camera-geometry": "reference-reconstruction",
            "photogrammetric-meshing": "camera-geometry",
            "image-based-model-fitting": "camera-geometry",
            "mechanical-cad": "mechanical-geometry",
            "mechanical-assemblies": "mechanical-geometry",
            "eskd-drawings": None,
            "blender-core": None,
            "blender-modeling": "blender-core",
            "blender-hard-surface": "blender-modeling",
            "blender-materials-texturing": "blender-core",
            "blender-mcp": None,
        }.items():
            with self.subTest(key=key):
                rule = ".agents/rules/" + key.replace("-", "_") + ".md"
                common = {base, ".agents/rules/" + base.replace("-", "_") + ".md"} if base else set()
                skill_text = (SKILLS / key / "SKILL.md").read_text(encoding="utf-8")
                rule_text = (ROOT / rule).read_text(encoding="utf-8")
                self.assertEqual(explicit_dependencies(skill_text), common | {rule})
                self.assertEqual(explicit_dependencies(rule_text), common | {key})
                self.assertIn(f"{Path(rule).name} + {key}", template)
                self.assertIn(f"- `{key}`\n", template)
                meta = (SKILLS / key / "agents/openai.yaml").read_text(encoding="utf-8")
                self.assertIn(f"Use ${key} ", meta)

    def test_photo_profiles_are_selectable_and_documented(self):
        template = (ROOT / ".agents/project.template.md").read_text(encoding="utf-8")
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        rules, = (line for line in template.splitlines() if line.startswith("- Mechanical and drawing rules:"))
        skills, = (line for line in template.splitlines() if line.startswith("- Mechanical and drawing skills:"))
        for key in ("camera-geometry", "photogrammetric-meshing", "image-based-model-fitting"):
            with self.subTest(key=key):
                rule = key.replace("-", "_") + ".md"
                self.assertIn(rule, rules.split(" / "))
                self.assertIn(key, skills.split(" / "))
                self.assertIn(f"(.agents/rules/{rule})", readme)
                self.assertIn(f"(.agents/skills/{key}/SKILL.md)", readme)

    def test_role_bindings_and_domain_table(self):
        roles = json.loads((ROOT / ".agents/roles/manifest.json").read_text(encoding="utf-8"))
        definitions = {r["id"]: r for r in roles["roles"]}
        policy = (ROOT / ".agents/rules/subagent_coordination.md").read_text(encoding="utf-8")
        for domain, reviewers in {
            "3d-assets": {"model_reviewer_3d", "mechanical_reviewer"},
            "mechanical-cad": {"model_reviewer_3d", "mechanical_reviewer"},
            "engineering-drawings": {"eskd_reviewer"},
        }.items():
            row, = [line for line in policy.splitlines() if line.startswith(f"| `{domain}` |")]
            expected = reviewers | {"modeler_3d", "reference_analyst"}
            self.assertEqual({key for key in definitions if f"`{key}`" in row}, expected)
            for key in expected:
                self.assertEqual(definitions[key]["codex"]["disable_request_permissions_tool"],
                                 key != "modeler_3d")
                self.assertEqual(definitions[key]["kimi"]["name"], key.replace("_", "-"))
                self.assertEqual(definitions[key]["kilo"]["read_only"], key != "modeler_3d")


def run_helper(skill, script, data, encoding="utf-8"):
    payload = data if isinstance(data, str) else json.dumps(data)
    return subprocess.run(
        [sys.executable, str(SKILLS / skill / "scripts" / script)],
        input=payload.encode("utf-8"), env={**os.environ, "PYTHONIOENCODING": encoding},
        capture_output=True, check=False,
    )


class ReferenceTests(unittest.TestCase):
    def setUp(self):
        self.fit = dict(view="front", id="a", group="fit", observed=[5, 6], projected=[5, 6])
        self.check = dict(view="front", id="b", group="check", observed=[3, 5], projected=[6, 1])

    def compare(self, rows):
        return run_helper("reference-reconstruction", "reference_comparison.py", rows)

    def test_separate_views_and_fit_from_checks(self):
        result = self.compare([self.fit, self.check, dict(self.fit, view="side")])
        self.assertEqual(result.returncode, 0, result.stderr)
        summary = json.loads(result.stdout)
        self.assertEqual(summary["front"]["fit"]["rms_px"], 0)
        self.assertEqual(summary["front"]["check"]["rms_px"], 5)
        self.assertEqual(summary["front"]["check"]["points"][0]["dy_px"], -4)
        self.assertIsNone(summary["side"]["check"]["rms_px"])

    def test_pocket_mouth_cannot_validate_an_inner_step(self):
        # Orthographic plan at 10 px/mm. Move only the inner square 3 mm right.
        def measure(name, half_width, dx):
            points = []
            for i, (u, v) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1))):
                x, y = 50 + u * half_width, 30 + v * half_width
                points.append(dict(view="plan", id=f"{name}-{i}", group="check",
                                   observed=[10 * x, 10 * y], projected=[10 * (x + dx), 10 * y]))
            result = self.compare(points)
            self.assertEqual(result.returncode, 0, result.stderr)
            return json.loads(result.stdout)["plan"]["check"]

        self.assertEqual(measure("mouth", 10, 0)["rms_px"], 0)
        step = measure("step", 5, 3)
        self.assertEqual(step["rms_px"], 30)
        self.assertEqual([p["dx_px"] for p in step["points"]], [30] * 4)

    def test_cyrillic_fit_and_escaped_duplicate_on_legacy_console(self):
        fit = json.dumps(dict(self.fit, id="ось"), ensure_ascii=False)
        check = json.dumps(dict(self.check, id="ось"))
        result = run_helper("reference-reconstruction", "reference_comparison.py",
                            f"[{fit},{check}]", encoding="cp1251")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn(b"duplicate feature", result.stderr)

    def test_ambiguous_point_cannot_be_promoted_to_check(self):
        duplicate = ('[{"view":"front","id":"a","group":"fit","group":"check",'
                     '"observed":[0,0],"projected":[0,0]}]')
        self.assertNotEqual(self.compare(duplicate).returncode, 0)
        self.assertNotEqual(self.compare([dict(self.fit, units="mm")]).returncode, 0)

    def test_reject_reused_landmarks_and_invalid_numbers(self):
        for rows in ([], [self.fit, dict(self.fit, group="check")],
                     [dict(self.fit, observed=[False, 5])],
                     [dict(self.fit, projected=[float("nan"), 5])]):
            self.assertNotEqual(self.compare(rows).returncode, 0)


class DrawingTests(unittest.TestCase):
    def setUp(self):
        self.label = dict(sheet="1", id="D1", feature="pitch", source_revision="A",
                          geometry_mm=10.05, display_mm=10, geometry_limit_mm=0, display_limit_mm=0.05)
        self.data = dict(source_revision="A", dimensions_mm={"pitch": 10.05}, annotations=[self.label])

    def run_check(self, status):
        result = run_helper("eskd-drawings", "dimension_consistency.py", self.data)
        self.assertEqual(result.returncode, status, result.stderr)
        return json.loads(result.stdout) if status != 2 else None

    def test_cyrillic_revision_on_legacy_console(self):
        self.data["source_revision"] = self.label["source_revision"] = "И1"
        result = run_helper("eskd-drawings", "dimension_consistency.py",
                            json.dumps(self.data, ensure_ascii=False), encoding="cp1251")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout)["source_revision"], "И1")

    def test_decimal_boundary_and_separate_text_override(self):
        self.assertFalse(self.run_check(0)["annotations"][0]["issues"])
        self.label.update(display_mm=9.99)
        self.assertEqual(self.run_check(1)["annotations"][0]["issues"], ["display_mismatch"])

    def test_stale_geometry_and_unknown_feature(self):
        self.label.update(geometry_mm=10.02, source_revision="B")
        issues = self.run_check(1)["annotations"][0]["issues"]
        self.assertEqual(issues, ["stale_source", "geometry_mismatch"])
        self.label.update(feature="other")
        result = self.run_check(1)
        self.assertEqual(result["unmatched_features"], ["pitch"])
        self.assertIn("unknown_feature", result["annotations"][0]["issues"])

    def test_missing_annotation_and_repeated_feature_on_second_sheet(self):
        self.data["annotations"].clear()
        self.assertEqual(self.run_check(1)["unmatched_features"], ["pitch"])
        self.data["annotations"] = [self.label, dict(self.label, sheet="2")]
        self.assertEqual(len(self.run_check(0)["annotations"]), 2)

    def test_excess_precision_cannot_round_a_mismatch_onto_the_limit(self):
        self.data["dimensions_mm"]["pitch"] = 100
        self.label.update(geometry_mm=100, display_mm=99)
        self.data = json.dumps(self.data).replace('"display_mm": 99',
                                                 '"display_mm": 100.050000000000000000000000000001')
        self.run_check(2)

    def test_reject_unit_override(self):
        self.label["units"] = "cm"
        self.run_check(2)

    def test_ambiguous_or_malformed_data(self):
        self.data["annotations"].append(self.label)
        self.run_check(2)
        self.data["annotations"].pop()
        for value in (True, -1, float("inf"), "0"):
            self.label["geometry_limit_mm"] = value
            self.run_check(2)
        self.data = '{"source_revision":"A","source_revision":"B"}'
        self.run_check(2)
