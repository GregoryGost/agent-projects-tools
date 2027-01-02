"""Static contract tests for the shared layout and role generation."""
import json
from pathlib import Path
import sys
import tempfile
import tomllib
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from sync_roles import ROOT, render, synchronize  # noqa: E402
from validate_materials import (explicit_dependencies, graph_issues, legacy_issues, validate,
                                role_table_issues, config_example_issues, skill_layout_issues)  # noqa: E402


class RoleTests(unittest.TestCase):
    def setUp(self):
        self.role = {
            "id": "test_role", "description": 'Review a "quoted" change',
            "codex": {"model": "verified-model", "effort": "high",
                      "disable_request_permissions_tool": True},
            "kimi": {"name": "test-role"},
            "kilo": {"read_only": True},
        }

    def assert_kilo_permissions(self, text, *, read_only):
        header, _ = text.split("\n---\n", 1)
        expected = ["  task: deny", "  board_read: deny", "  board_post: deny"]
        if read_only:
            expected.extend(["  edit: deny", "  bash: deny"])
        self.assertIn("mode: subagent\npermission:\n", header)
        self.assertCountEqual(header.split("\npermission:\n", 1)[1].splitlines(), expected)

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
        kilo = definitions[Path(".kilo/agents/test_role.md")]
        self.assertIn('description: ' + json.dumps(self.role["description"]), kilo)
        self.assert_kilo_permissions(kilo, read_only=True)
        self.assertTrue(kilo.endswith(body))

    def test_kilo_policy_is_explicit_and_never_grants_permissions(self):
        body = "Body\n"
        role = {**self.role, "kilo": {"read_only": False}}
        native = render(role, body)[Path(".kilo/agents/test_role.md")]
        self.assert_kilo_permissions(native, read_only=False)
        self.assertNotIn(": allow", native)
        for policy in (None, {}, {"read_only": 1}, {"read_only": "false"},
                       {"read_only": True, "model": "unapproved"}):
            with self.subTest(policy=policy), self.assertRaises(ValueError):
                render({**role, "kilo": policy}, body)

    def test_kilo_rejects_prompt_substitution(self):
        for token in ("{file:other.md}", "{env:EXAMPLE}"):
            with self.subTest(token=token):
                with self.assertRaises(ValueError):
                    render(self.role, token + "\n")
                with self.assertRaises(ValueError):
                    render({**self.role, "description": token}, "Body\n")

    def test_kilo_covers_every_manifest_role_with_its_canonical_body(self):
        source = ROOT / ".agents/roles"
        roles = json.loads((source / "manifest.json").read_text(encoding="utf-8"))["roles"]
        native = ROOT / ".kilo/agents"
        self.assertEqual({p.stem for p in native.glob("*.md")}, {r["id"] for r in roles})
        for role in roles:
            with self.subTest(role=role["id"]):
                filename = role["id"] + ".md"
                text = (native / filename).read_text(encoding="utf-8")
                header, prompt = text.split("\n---\n", 1)
                self.assertEqual(json.loads(header.splitlines()[1].removeprefix("description: ")),
                                 role["description"])
                self.assert_kilo_permissions(text, read_only=role["kilo"]["read_only"])
                self.assertNotIn("model:", header)
                self.assertNotIn("variant:", header)
                self.assertNotIn(": allow", header)
                self.assertTrue(prompt.endswith((source / filename).read_text(encoding="utf-8")))

    def test_bad_mapping(self):
        self.role["kimi"]["name"] = "test_role"
        with self.assertRaises(ValueError):
            render(self.role, "Body\n")

    def generate_test_roles(self, root):
        canonical = root / ".agents/roles"
        canonical.mkdir(parents=True)
        (canonical / "test_role.md").write_text("Body\n", encoding="utf-8")
        (canonical / "manifest.json").write_text(json.dumps({
            "schema_version": 1, "roles": [self.role],
        }), encoding="utf-8")
        self.assertEqual(synchronize(root, check=False), [])

    def test_drift_detected_without_writes(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            self.generate_test_roles(root)
            target = root / ".kimi-code/agents/test-role.md"
            target.write_text("changed\n", encoding="utf-8")
            self.assertTrue(synchronize(root, check=True))
            self.assertEqual(target.read_text(encoding="utf-8"), "changed\n")
            self.assertEqual(synchronize(root, check=False), [])
            self.assertEqual(synchronize(root, check=True), [])

    def test_kilo_rejects_missing_or_weakened_board_denials(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            self.generate_test_roles(root)
            target = root / ".kilo/agents/test_role.md"
            original = target.read_text(encoding="utf-8")
            for tool in ("board_read", "board_post"):
                for action in (None, "ask", "allow"):
                    with self.subTest(tool=tool, action=action):
                        replacement = f"  {tool}: {action}\n" if action else ""
                        changed = original.replace(f"  {tool}: deny\n", replacement)
                        target.write_text(changed, encoding="utf-8")
                        self.assertEqual(synchronize(root, check=True),
                                         [f"Missing or stale generated role: {target.relative_to(root)}"])
                        self.assertEqual(target.read_text(encoding="utf-8"), changed)

    def test_unlisted_native_role_blocks_generation(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            canonical = root / ".agents/roles"
            canonical.mkdir(parents=True)
            (canonical / "test_role.md").write_text("Body\n", encoding="utf-8")
            (canonical / "manifest.json").write_text(json.dumps({
                "schema_version": 1, "roles": [self.role],
            }), encoding="utf-8")
            extra = root / ".kimi-code/agents/unlisted.md"
            extra.parent.mkdir(parents=True)
            extra.write_text("custom\n", encoding="utf-8")
            self.assertTrue(synchronize(root, check=False))
            self.assertFalse((root / ".codex/agents/test_role.toml").exists())
            self.assertEqual(extra.read_text(encoding="utf-8"), "custom\n")

    def test_recursive_and_alternate_native_roles_are_rejected(self):
        for relative in (".kimi-code/agents/nested/duplicate.md",
                         ".kilo/agents/nested/duplicate.md",
                         ".kilo/agent/test_role.md",
                         ".kilo/modes/test_role.md",
                         ".kilocode/agents/test_role.md",
                         ".kilocode/mode/another-name.md",
                         ".agents/agents/another-name.md",
                         ".agents/agents/nested/duplicate.md"):
            with self.subTest(relative=relative), tempfile.TemporaryDirectory() as temp:
                root = Path(temp)
                self.generate_test_roles(root)
                extra = root / relative
                extra.parent.mkdir(parents=True, exist_ok=True)
                extra.write_text("---\nname: test-role\ndescription: Duplicate\n---\n", encoding="utf-8")
                target = root / ".codex/agents/test_role.toml"
                target.write_text("stale\n", encoding="utf-8")
                for check in (True, False):
                    self.assertTrue(any("Unlisted native role" in issue
                                        for issue in synchronize(root, check=check)))
                self.assertEqual(target.read_text(encoding="utf-8"), "stale\n")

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

    def test_bare_rule_dependency_is_checked(self):
        text = "## Required Dependencies\n- foo_bar.md\n"
        self.assertEqual(explicit_dependencies(text), {".agents/rules/foo_bar.md"})
        self.assertTrue(graph_issues({"skill-one": text}))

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
        for text in ("Use .codex/rules.", "Use .codex/rules", "Use `.codex/rules`.",
                     "Use .codex/rules/bar.md", "Use (.codex/rules)."):
            with self.subTest(text=text):
                self.assertTrue(legacy_issues(Path(".agents/rules/foo.md"), text))
        self.assertEqual(legacy_issues(Path(".agents/rules/foo.md"), "Use .codex/ruleset."), [])
        self.assertEqual(legacy_issues(Path("README.md"),
                         "## Миграция с прежнего Codex-only формата (major)\n"
                         "Replace CODEX_PROJECT.md and .codex/rules/.\n"), [])
        self.assertTrue(legacy_issues(Path("README.md"),
                        "## Миграция с прежнего Codex-only формата (major)\n"
                        "Replace CODEX_PROJECT.md.\n## New setup\nRead CODEX_PROJECT.md."))

    def test_role_table_mapping_and_drift(self):
        manifest = {"roles": [{"id": "test_role", "kimi": {"name": "test-role"},
                               "codex": {"model": "verified-model", "effort": "high"}}]}
        profile = (
            "| Stable role ID | Codex definition | Codex model / effort | Kimi Code definition | "
            "Kimi Code model binding / thinking | Kilo Code definition | Kilo Code model binding / variant |\n"
            "| --- | --- | --- | --- | --- | --- | --- |\n"
            "| test_role | .codex/agents/test_role.toml | verified-model / high | .kimi-code/agents/test-role.md "
            "| <binding> | .kilo/agents/test_role.md | <variant> |\n"
        )
        self.assertEqual(role_table_issues(manifest, profile, "profile"), [])
        self.assertTrue(role_table_issues(manifest, profile.replace("/ high", "/ low"), "profile"))
        self.assertTrue(role_table_issues(manifest, profile.replace("test-role.md", "wrong.md"), "profile"))
        self.assertTrue(role_table_issues(manifest, profile.replace("test_role.md", "test-role.md"), "profile"))
        for field in ("<binding>", "<variant>"):
            self.assertTrue(role_table_issues(manifest, profile.replace(field, ""), "profile"))
        self.assertTrue(role_table_issues(manifest, profile + profile.splitlines()[-1], "profile"))

    def test_repository_skill_layout(self):
        self.assertEqual(skill_layout_issues(ROOT), [])

    def test_linked_adapter_is_rejected_before_reading_it(self):
        for client in (".kilo", ".kimi-code", ".codex"):
            with self.subTest(client=client), tempfile.TemporaryDirectory() as temp:
                root = Path(temp)
                target = root / "outside.md"
                target.write_bytes(b"\xff")
                adapter = root / client / "runtime.md"
                adapter.parent.mkdir()
                try:
                    adapter.symlink_to(target)
                except OSError as error:
                    self.skipTest(f"Cannot create symlinks: {error}")
                self.assertTrue(any("symlink" in issue and client in issue for issue in validate(root)))

    def test_alternate_flat_and_nested_skill_catalogs(self):
        for relative in (".kimi-code/skills/duplicate/SKILL.md",
                         ".claude/skills/duplicate/SKILL.md",
                         ".kilo/skills/duplicate/SKILL.md",
                         ".kilocode/skill/duplicate/SKILL.md",
                         ".agents/skills/flat.md",
                         ".agents/skills/test-skill/nested/SKILL.md"):
            with self.subTest(relative=relative), tempfile.TemporaryDirectory() as temp:
                root = Path(temp)
                entry = root / ".agents/skills/test-skill/SKILL.md"
                entry.parent.mkdir(parents=True)
                entry.write_text("Canonical skill", encoding="utf-8")
                self.assertEqual(skill_layout_issues(root), [])
                extra = root / relative
                extra.parent.mkdir(parents=True, exist_ok=True)
                extra.write_text("Duplicate skill", encoding="utf-8")
                self.assertTrue(skill_layout_issues(root))

    def test_repository_config_examples_inert(self):
        self.assertEqual(config_example_issues(ROOT), [])
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            for name in (".kimi-code/mcp.json", "kilo.jsonc", ".kilo/kilo.json",
                         ".kilocodemodes", ".kilo/mcp.json", ".kilocode/mcp.json",
                         ".kilocode/opencode.jsonc", "opencode.json"):
                with self.subTest(config=name):
                    config = root / name
                    config.parent.mkdir(parents=True, exist_ok=True)
                    config.write_text("{}", encoding="utf-8")
                    self.assertTrue(any("active client config" in issue and str(Path(name)) in issue
                                        for issue in config_example_issues(root)))
                    config.unlink()


if __name__ == "__main__":
    unittest.main()
