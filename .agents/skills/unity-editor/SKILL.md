---
name: unity-editor
description: "Use for Unity 6.3 Editor scripting: inspectors, SerializedObject, Undo, prefabs, AssetDatabase/importers, diagnostic visualization, Editor windows, and safe asset authoring."
---

# Unity Editor

Use this skill for Unity 6.3 Editor-only code and authoring automation.

## Required Dependencies

Required skills:

- `unity-core`.

Required rules:

- `.agents/rules/unity_core.md`;
- `.agents/rules/unity_editor.md`.

The mutual `unity_editor.md ↔ unity-editor` pair is intentional.

## Workflow

1. Confirm the active Unity 6000.3 profile and exact Editor patch.
2. Locate the Editor-only assembly/folder boundary.
3. Identify the data surface: serialized object, prefab, scene, import settings, asset, or Editor-local state.
4. Choose the Unity API that preserves Undo, dirty state, multi-object editing, prefab overrides, and import semantics.
5. When spatial or complex state is clearer visually than as text, choose bounded Gizmo/Inspector/EditorWindow diagnostics while preserving the runtime/Editor assembly boundary.
6. Keep runtime/domain behavior outside the Editor adapter where practical.
7. Make operations reversible and bounded.
8. Validate through Editor tests and/or active Unity CLI workflows.

Load:

- `references/patterns-and-review.md`.
- `references/review-checklist.md`.
- `references/official-sources.md`.

## Prefab and scene assembly

Resolve which layer owns a change before applying it. Compare a source prefab, a variant and an instance with an intentional override. Check the target after authorized Undo, redo and reload, leaving other instances and references intact. Avoid applying all overrides to repair one binding.

For imported assets compare subasset identity, nested prefab links, colliders, clips and material overrides after reimport. Inspect missing references and duplicated callbacks on a fresh instance where permitted. Report untested player-build behavior separately from Editor inspection.

## Guardrails

- No `UnityEditor` in runtime assemblies.
- No direct scene/prefab YAML rewriting when a safe Editor API owns the operation.
- No silent loss of Undo or prefab override information.
- No unconditional global refresh/save loops.
- No runtime `UnityEditor` dependency or persistent scene/asset mutation merely for diagnostics.
- No destructive asset operation without clear target/scope.
