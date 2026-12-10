#!/usr/bin/env python3
"""Static checks for source materials; not a target-project activation validator."""
from __future__ import annotations

from pathlib import Path
import re
import sys
from sync_roles import ROOT, synchronize

RULE_ROOT = Path(".agents/rules")
SKILL_ROOT = Path(".agents/skills")
LEGACY = re.compile(r"CODEX_PROJECT\.md|\.codex/rules/|\.codex/project\.template\.md")
RULE_REF = re.compile(r"\.agents/rules/[a-zA-Z0-9_-]+\.md")
SKILL_REF = re.compile(r"\.agents/skills/[a-zA-Z0-9_-]+/SKILL\.md")
REQUIRED_SECTION = re.compile(
    r"(?mi)^#{2,6}\s+Required (?:Dependencies|skills)\s*$"
)
EXACT_BULLET = re.compile(
    r"^\s*[-*]\s+"  # only exact artifact identifiers, not prose
    r"\x60?(\.agents/rules/[a-zA-Z0-9_-]+\.md|[a-z][a-z0-9-]+(?:\.md)?)\x60?\.?\s*$"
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


def validate(root: Path) -> list[str]:
    errors = []
    mandatory = (
        "AGENTS.md", "README.md", ".agents/project.template.md",
        ".agents/rules/request_routing.md", ".agents/rules/material_dependencies.md",
        ".agents/rules/subagent_coordination.md", ".codex/runtime.md", ".kimi-code/runtime.md",
    )
    for path in mandatory:
        if not (root / path).is_file():
            errors.append(f"Missing required source material: {path}")
    for old in ("CODEX_PROJECT.md", "AGENT_PROJECT.md", ".codex/rules", ".codex/project.template.md"):
        if (root / old).exists():
            errors.append(f"Unexpected legacy or target-only artifact in template: {old}")

    materials = {}
    for path in sorted((root / RULE_ROOT).glob("*.md")):
        materials[path.relative_to(root).as_posix()] = path.read_text(encoding="utf-8")
    for package in sorted((root / SKILL_ROOT).iterdir()):
        if not package.is_dir():
            continue
        entry = package / "SKILL.md"
        if not entry.is_file():
            errors.append(f"Missing skill entrypoint: {package.relative_to(root)}")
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
    for folder in (".agents/rules", ".agents/skills", ".agents/roles",
                   ".codex/agents", ".kimi-code/agents"):
        source_paths.extend(p for p in (root / folder).rglob("*")
                            if p.is_file() and p.suffix in {".md", ".yaml", ".yml", ".toml", ".json", ".mjs", ".py"})
    source_paths.extend([root / ".codex/runtime.md", root / ".kimi-code/runtime.md"])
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
        errors.extend(synchronize(root, check=True))
    except (OSError, ValueError, KeyError, TypeError) as error:
        errors.append(f"Role validation: {error}")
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
