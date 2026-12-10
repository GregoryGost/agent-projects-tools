"""Static contract tests for the shared layout and role generation."""
import json
from pathlib import Path
import sys
import tempfile
import tomllib
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from sync_roles import ROOT, render, synchronize  # noqa: E402
from validate_materials import explicit_dependencies, graph_issues, legacy_issues  # noqa: E402


class RoleTests(unittest.TestCase):
    def setUp(self):
        self.role = {
            "id": "test_role", "description": 'Review a "quoted" change',
            "codex": {"model": "verified-model", "effort": "high",
                      "disable_request_permissions_tool": True},
            "kimi": {"name": "test-role"},
        }

    def test_native_round_trip(self):
        body = 'Read AGENTS.md.\nPreserve "quotes" and C:\\path.\nThree quotes: """\n'
        definitions = render(self.role, body)
        codex = tomllib.loads(definitions[Path(".codex/agents/test_role.toml")])
        self.assertEqual(codex["developer_instructions"], body)
        self.assertFalse(codex["features"]["request_permissions_tool"])
        kimi = definitions[Path(".kimi-code/agents/test-role.md")]
        self.assertTrue(kimi.startswith("---\nname: test-role\n"))
        self.assertIn("$" + "{base_prompt}", kimi)
        self.assertIn("subagents: []", kimi)
        self.assertTrue(kimi.endswith(body))

    def test_bad_mapping(self):
        self.role["kimi"]["name"] = "test_role"
        with self.assertRaises(ValueError):
            render(self.role, "Body\n")

    def test_drift_detected_without_writes(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            canonical = root / ".agents/roles"
            canonical.mkdir(parents=True)
            (canonical / "test_role.md").write_text("Body\n", encoding="utf-8")
            (canonical / "manifest.json").write_text(json.dumps({
                "schema_version": 1, "roles": [self.role],
            }), encoding="utf-8")
            self.assertEqual(synchronize(root, check=False), [])
            target = root / ".kimi-code/agents/test-role.md"
            target.write_text("changed\n", encoding="utf-8")
            self.assertTrue(synchronize(root, check=True))
            self.assertEqual(target.read_text(encoding="utf-8"), "changed\n")
            self.assertEqual(synchronize(root, check=False), [])
            self.assertEqual(synchronize(root, check=True), [])

    def test_repository_role_consistency(self):
        self.assertEqual(synchronize(ROOT, check=True), [])


class MaterialTests(unittest.TestCase):
    def test_exact_dependencies_and_optional_coordination(self):
        self.assertEqual(explicit_dependencies(
            "## Required Dependencies\n\n- skill-one\n- \x60.agents/rules/foo.md\x60\n"
            "## Optional\n- skill-two\n"), {"skill-one", ".agents/rules/foo.md"})

    def test_missing_and_self_dependencies(self):
        errors = graph_issues({"skill-one": "## Required Dependencies\n- skill-two\n- skill-one\n"})
        self.assertTrue(any("missing" in x for x in errors))
        self.assertTrue(any("self-dependency" in x for x in errors))

    def test_mutual_rule_skill_allowed(self):
        self.assertEqual(graph_issues({
            "skill-one": "## Required Dependencies\n- .agents/rules/foo.md\n",
            ".agents/rules/foo.md": "## Required skills\n- skill-one\n",
        }), [])

    def test_undocumented_cycle_rejected(self):
        self.assertTrue(graph_issues({
            "skill-one": "## Required Dependencies\n- skill-two\n",
            "skill-two": "## Required Dependencies\n- skill-one\n",
        }))

    def test_migration_legacy_reference_detection(self):
        self.assertTrue(legacy_issues(Path(".agents/skills/foo/SKILL.md"),
                                      "Read CODEX_PROJECT.md."))
        self.assertTrue(legacy_issues(Path(".agents/rules/foo.md"),
                                      "Use .codex/rules/bar.md."))
        self.assertEqual(legacy_issues(Path("README.md"),
                         "## Миграция с прежнего Codex-only формата (major)\n"
                         "Replace CODEX_PROJECT.md and .codex/rules/.\n"), [])
        self.assertTrue(legacy_issues(Path("README.md"),
                        "## Миграция с прежнего Codex-only формата (major)\n"
                        "Replace CODEX_PROJECT.md.\n## New setup\nRead CODEX_PROJECT.md."))


if __name__ == "__main__":
    unittest.main()
