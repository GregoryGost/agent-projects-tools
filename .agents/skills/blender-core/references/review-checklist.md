# Blender Core Review Checklist

## Version and scope

- [ ] Exact 5.2 LTS or 5.3 patch and relevant RNA match the selected profile.
- [ ] Live state, background inputs and standalone module state are distinguished.
- [ ] Active profile and project policy were read.
- [ ] Embedded Python and direct CLI work need no standalone `bpy` installation.

## Data ownership

- [ ] Object/data-block separation is respected.
- [ ] Shared data users were checked.
- [ ] Linked/library data ownership is explicit.
- [ ] Created Objects are linked to intended Collections.
- [ ] No broad orphan purge/delete occurred without scope.

## Context and mutation

- [ ] Mode, selection, and active Object are explicit.
- [ ] Operator context/poll requirements are satisfied.
- [ ] Edit Mode mesh changes use the edit BMesh boundary.
- [ ] Incidental UI/context state is restored when practical.

## Transforms/evaluation

- [ ] Coordinate spaces are not conflated.
- [ ] Transform application is intentional.
- [ ] Evaluated data is used when final modifier/deformation state matters.
- [ ] Owned BMesh and temporary evaluated data were released, with live edit data preserved.

## Persistence

- [ ] Save path/state is known.
- [ ] Save/overwrite is intentional.
- [ ] Undo behavior is bounded and reviewable.
- [ ] Reader compatibility, effective project paths and library dependencies were checked where relevant.
- [ ] Background jobs terminated and checks cover actual results from this run.
