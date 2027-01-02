#!/usr/bin/env python3
"""Static checks for source materials; not a target-project activation validator."""
from __future__ import annotations

import json
from pathlib import Path
import re
import sys
import tomllib
from sync_roles import KILO_DIRS, KILO_ROOT, ROOT, synchronize

RULE_ROOT = Path(".agents/rules")
SKILL_ROOT = Path(".agents/skills")
LEGACY = re.compile(r"CODEX_PROJECT\.md|\.codex/rules(?![\w-])|\.codex/project\.template\.md")
RULE_REF = re.compile(r"\.agents/rules/[a-zA-Z0-9_-]+\.md")
SKILL_REF = re.compile(r"\.agents/skills/[a-zA-Z0-9_-]+/SKILL\.md")
REQUIRED_SECTION = re.compile(
    r"(?mi)^#{2,6}\s+Required (?:Dependencies|skills)\s*$"
)
EXACT_BULLET = re.compile(
    r"^\s*[-*]\s+"  # only exact artifact identifiers, not prose
    r"\x60?(\.agents/rules/[a-zA-Z0-9_-]+\.md|[a-z][a-z0-9_-]+\.md|[a-z][a-z0-9-]+)\x60?\.?\s*$"
)
SKILL_NAME = re.compile(r"(?m)^name:\s*['\"]?([a-z][a-z0-9-]*)['\"]?\s*$")
DESCRIPTION = re.compile(r"(?m)^description:\s*\S.*$")


def legacy_issues(path: Path, text: str) -> list[str]:
    """Allow explicit migration warnings only, never legacy active material paths."""
    errors = []
    migration_section = False
    for number, line in enumerate(text.splitlines(), 1):
        if line.startswith("## "):
            migration_section = line.startswith("## Миграция с прежнего Codex-only формата")
        if not LEGACY.search(line):
            continue
        if path == Path("README.md") and migration_section:
            continue
        if path == Path("AGENTS.md") and (
                "incomplete major-version migration" in line or
                "or legacy " in line and "create" in line):
            continue
        if path == Path(".agents/project.template.md") and "For migration, see README:" in line:
            continue
        errors.append(f"{path}:{number}: obsolete active path/profile")
    return errors


def explicit_dependencies(text: str) -> set[str]:
    """Collect exact structured entries. Legacy prose remains subject to manual review."""
    deps = set()
    for match in REQUIRED_SECTION.finditer(text):
        section = text[match.end():]
        heading = re.search(r"(?m)^#{1,6}\s+", section)
        if heading:
            section = section[:heading.start()]
        for line in section.splitlines():
            item = EXACT_BULLET.fullmatch(line)
            if not item:
                continue
            name = item.group(1)
            if name == "none":
                continue
            if name.endswith(".md") and not name.startswith(".agents/rules/"):
                name = ".agents/rules/" + name
            deps.add(name)
    return deps


def graph_issues(materials: dict[str, str]) -> list[str]:
    """Check exact structured edges, including permitted explicit mutual rule/skill pairs."""
    edges = {name: explicit_dependencies(text) for name, text in materials.items()}
    errors = []
    for name, deps in edges.items():
        for dep in sorted(deps):
            if dep not in materials:
                errors.append(f"{name}: missing structured dependency {dep}")
            elif dep == name:
                errors.append(f"{name}: self-dependency")
    # Tarjan strongly connected components; intentional pairs do not recurse forever.
    index = {}
    low = {}
    stack = []
    active = set()

    def visit(name: str) -> None:
        index[name] = low[name] = len(index)
        stack.append(name)
        active.add(name)
        for dep in sorted(edges[name] & materials.keys()):
            if dep not in index:
                visit(dep)
                low[name] = min(low[name], low[dep])
            elif dep in active:
                low[name] = min(low[name], index[dep])
        if low[name] != index[name]:
            return
        component = set()
        while True:
            node = stack.pop()
            active.remove(node)
            component.add(node)
            if node == name:
                break
        if len(component) < 2:
            return
        if len(component) == 2 and sum(x.startswith(".agents/rules/") for x in component) == 1:
            return  # Both exact edges are present in this explicit mutual pair.
        if all(re.search(r"intentional (?:dependency )?cycle", materials[x], re.I)
               and all(y == x or y in materials[x] for y in component)
               for x in component):
            return
        errors.append("Undocumented dependency cycle: " + ", ".join(sorted(component)))

    for name in sorted(materials):
        if name not in index:
            visit(name)
    return errors



def role_table_issues(manifest: dict, text: str, kind: str) -> list[str]:
    """Verify the published role mappings/model defaults against the manifest."""
    if kind == "profile":
        header = ("| Stable role ID | Codex definition | Codex model / effort | Kimi Code definition | "
                  "Kimi Code model binding / thinking | Kilo Code definition | Kilo Code model binding / variant |")
        columns = 7
    elif kind == "readme":
        header = "| Стабильная роль | Kimi Code subagent_type | Kilo Code subagent_type | Codex модель / effort | Задача |"
        columns = 5
    else:
        raise ValueError(f"Unknown role table kind: {kind}")
    lines = text.splitlines()
    if lines.count(header) != 1:
        return [f"{kind}: missing or duplicate role table"]
    start = lines.index(header)
    if start + 1 >= len(lines) or not re.fullmatch(rf"\|(?:\s*:?-+:?\s*\|){{{columns}}}", lines[start + 1]):
        return [f"{kind}: invalid role table separator"]
    expected = {}
    for role in manifest["roles"]:
        name = role["id"]
        kimi = role["kimi"]["name"]
        binding = role["codex"]["model"] + " / " + role["codex"]["effort"]
        # None marks project-specific bindings or free text, which must be nonempty.
        expected[name] = (
            [name, f".codex/agents/{name}.toml", binding, f".kimi-code/agents/{kimi}.md",
             None, f"{KILO_ROOT.as_posix()}/{name}.md", None]
            if kind == "profile" else [name, kimi, name, binding, None]
        )
    seen = set()
    errors = []
    for line in lines[start + 2:]:
        if not line.startswith("|"):
            break
        cells = [x.strip().strip("\x60") for x in line.strip("|").split("|")]
        name = cells[0] if cells else ""
        if name in seen or name not in expected:
            errors.append(f"{kind}: duplicate or unknown role row {name!r}")
            continue
        seen.add(name)
        if len(cells) != columns or any(
                not cell or (value is not None and cell != value)
                for cell, value in zip(cells, expected[name])):
            errors.append(f"{kind}: stale role binding for {name}")
    for missing in sorted(expected.keys() - seen):
        errors.append(f"{kind}: missing role row {missing}")
    return errors


def config_example_issues(root: Path) -> list[str]:
    """Ensure template examples are parseable and no live client config is shipped."""
    errors = []
    kilo_configs = [directory / f"{name}.{suffix}" for directory in (Path("."), *KILO_DIRS)
                    for name in ("kilo", "opencode") for suffix in ("json", "jsonc")]
    # Kilo also imports legacy project modes and MCP servers before merging settings.
    kilo_configs.append(Path(".kilocodemodes"))
    kilo_configs.extend(directory / "mcp.json" for directory in KILO_DIRS)
    for path in (".codex/config.toml", ".codex/hooks.json",
                 ".kimi-code/config.toml", ".kimi-code/mcp.json", *kilo_configs):
        if (root / path).exists() or (root / path).is_symlink():
            errors.append(f"Unexpected active client config: {path}")
    try:
        config = tomllib.loads((root / ".kimi-code/config.example.toml").read_text(encoding="utf-8"))
        hooks = config["hooks"]
        if not isinstance(hooks, list) or len(hooks) != 1:
            errors.append("Kimi example: expected one optional hook")
        else:
            hook = hooks[0]
            if (set(hook) != {"event", "matcher", "command", "timeout"}
                    or hook["event"] != "PreToolUse"
                    or hook["matcher"] != "^(Agent|AgentSwarm)$"
                    or "/ABSOLUTE/TRUSTED/LOCAL/PATH/" not in hook["command"]
                    or type(hook["timeout"]) is not int
                    or not 1 <= hook["timeout"] <= 600):
                errors.append("Kimi example: invalid fresh dispatch hook")
        mcp = json.loads((root / ".kimi-code/mcp.example.json").read_text(encoding="utf-8"))
        servers = mcp["mcpServers"]
        if not servers:
            errors.append("Kimi example: no MCP server example")
        for name, server in servers.items():
            if server.get("enabled") is not False:
                errors.append(f"Kimi example: server {name} must remain disabled")
            if "headers" in server or "env" in server or "command" in server:
                errors.append(f"Kimi example: server {name} must not ship credentials or executable commands")
            if "bearerTokenEnvVar" in server and not re.fullmatch(
                    r"[A-Z_][A-Z0-9_]*", server["bearerTokenEnvVar"]):
                errors.append(f"Kimi example: server {name} has invalid environment variable name")
        codex = json.loads((root / ".codex/hooks.example.json").read_text(encoding="utf-8"))
        if "PreToolUse" not in codex["hooks"]:
            errors.append("Codex example: missing PreToolUse hook")
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as error:
        errors.append(f"Client configuration example validation: {error}")
    return errors


def skill_layout_issues(root: Path) -> list[str]:
    """Enforce the template's one canonical directory-form skill catalog."""
    errors = []
    shared = root / SKILL_ROOT
    alternates = [directory / sub for directory in KILO_DIRS for sub in ("skill", "skills")]
    # Kilo's external skill scan includes .claude/skills as well as .agents/skills.
    for relative in (Path(".kimi-code/skills"), Path(".claude/skills"), *alternates):
        alternate = root / relative
        if alternate.is_symlink() or alternate.exists():
            errors.append(f"Unexpected alternate project skill catalog: {relative}")
    if shared.is_symlink() or shared.parent.is_symlink():
        errors.append(f"Unexpected symlink in canonical skill catalog: {SKILL_ROOT}")
        return errors
    if not shared.is_dir():
        errors.append(f"Missing canonical skill catalog: {SKILL_ROOT}")
        return errors
    # Kimi supports flat Markdown skills as well as directories with SKILL.md.
    for path in shared.iterdir():
        if path.is_symlink():
            errors.append(f"Unexpected symlink in skill catalog: {path.relative_to(root)}")
        elif path.is_file() and path.suffix.lower() == ".md":
            errors.append(f"Unexpected flat skill: {path.relative_to(root)}")
    for path in shared.rglob("SKILL.md"):
        if path.parent.parent != shared:
            errors.append(f"Unexpected nested skill entrypoint: {path.relative_to(root)}")
        elif path.is_symlink():
            errors.append(f"Unexpected symlink in skill catalog: {path.relative_to(root)}")
    return errors


def validate(root: Path) -> list[str]:
    errors = []
    adapters = [Path(client) / "runtime.md" for client in (".codex", ".kimi-code", ".kilo")]
    for path in adapters:
        if (root / path.parent).is_symlink() or (root / path).is_symlink():
            return [f"Unexpected symlink in runtime adapter: {path}"]
    mandatory = (
        "AGENTS.md", "README.md", ".agents/project.template.md",
        ".agents/rules/request_routing.md", ".agents/rules/material_dependencies.md",
        ".agents/rules/subagent_coordination.md", *adapters,
    )
    for path in mandatory:
        if not (root / path).is_file():
            errors.append(f"Missing required source material: {path}")
    for old in ("CODEX_PROJECT.md", "AGENT_PROJECT.md", ".codex/rules", ".codex/project.template.md"):
        if (root / old).exists():
            errors.append(f"Unexpected legacy or target-only artifact in template: {old}")

    errors.extend(skill_layout_issues(root))

    materials = {}
    for path in sorted((root / RULE_ROOT).glob("*.md")):
        materials[path.relative_to(root).as_posix()] = path.read_text(encoding="utf-8")
    shared = root / SKILL_ROOT
    packages = sorted(shared.iterdir()) if shared.is_dir() and not shared.is_symlink() and not shared.parent.is_symlink() else []
    for package in packages:
        if package.is_symlink() or not package.is_dir():
            continue
        entry = package / "SKILL.md"
        if entry.is_symlink() or not entry.is_file():
            errors.append(f"Missing or noncanonical skill entrypoint: {package.relative_to(root)}")
            continue
        text = entry.read_text(encoding="utf-8")
        parts = text.split("\n---", 1) if text.startswith("---\n") else []
        header = parts[0][4:] if len(parts) == 2 else ""
        name = SKILL_NAME.search(header)
        if not name or name.group(1) != package.name or not DESCRIPTION.search(header):
            errors.append(f"Invalid skill name/description: {entry.relative_to(root)}")
        materials[package.name] = text
        for match in re.finditer(r"(?<![\w./-])references/[a-zA-Z0-9_./-]+\.md", text):
            if not (package / match.group()).is_file():
                errors.append(f"{entry.relative_to(root)}: missing reference {match.group()}")

    errors.extend(graph_issues(materials))
    source_paths = [root / "AGENTS.md", root / "README.md", root / ".agents/project.template.md"]
    folders = [".agents/rules", ".agents/skills", ".agents/roles"]
    # Check discovery directories and generated files before following any of their paths.
    try:
        role_errors = synchronize(root, check=True)
        errors.extend(role_errors)
        if not role_errors:
            folders.extend([".codex/agents", ".kimi-code/agents", KILO_ROOT])
    except (OSError, ValueError, KeyError, TypeError) as error:
        errors.append(f"Role validation: {error}")
    for folder in folders:
        source_paths.extend(p for p in (root / folder).rglob("*")
                            if p.is_file() and p.suffix in {".md", ".yaml", ".yml", ".toml", ".json", ".mjs", ".py"})
    source_paths.extend(root / path for path in adapters)
    for path in source_paths:
        if not path.is_file():
            continue
        rel = path.relative_to(root)
        text = path.read_text(encoding="utf-8")
        errors.extend(legacy_issues(rel, text))
        for ref in sorted(set(RULE_REF.findall(text) + SKILL_REF.findall(text))):
            if not (root / ref).is_file():
                errors.append(f"{rel}: missing material reference {ref}")
    try:
        manifest = json.loads((root / ".agents/roles/manifest.json").read_text(encoding="utf-8"))
        errors.extend(role_table_issues(manifest, (root / ".agents/project.template.md").read_text(encoding="utf-8"), "profile"))
        errors.extend(role_table_issues(manifest, (root / "README.md").read_text(encoding="utf-8"), "readme"))
    except (OSError, ValueError, KeyError, TypeError) as error:
        errors.append(f"Role validation: {error}")
    errors.extend(config_example_issues(root))
    return errors


def main() -> int:
    try:
        errors = validate(ROOT)
    except (OSError, ValueError) as error:
        errors = [str(error)]
    for error in errors:
        print(error, file=sys.stderr)
    if not errors:
        print("Static materials, structured dependencies and native role definitions verified.")
    return int(bool(errors))


if __name__ == "__main__":
    sys.exit(main())
