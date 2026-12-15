# Actions, Slots, NLA, Shape Keys, And Baking

## Actions and Slots

For both supported versions, identify the following before editing curves.

- Action;
- Action Slot;
- animated ID type/data-block;
- F-Curves/keyframes belonging to that slot.

Do not rely on old snippets that only assign `animation_data.action` and then assume every curve relationship is resolved.

Check the actual assignment API on the selected build. In 5.3 inspect `convert_rotation_mode` on the target Object or PoseBone and the `bpy.ops.anim.rotation_mode_convert` operator when converting keyed rotation. Changing `rotation_mode` alone cannot guarantee equivalent motion. Preserve the original curves and compare evaluated rotations at keys and between keys. On 5.2 use a verified project conversion or bake workflow.

## NLA

Inspect tracks, strips, action/slot relationship, strip timing/scale/repeat, blend mode/influence, and muted/solo state.

Do not flatten NLA merely to simplify code unless the target requires baking.

## Shape Keys

All keys share mesh topology.

Before topology changes, detect Shape Keys and determine whether topology is allowed to change.

Review Basis, relative/absolute mode, values/ranges, drivers, animation, and deformation/normals.

In 5.3 Duplicate acts on all selected Shape Keys. Check the selection before invoking it, then compare the created keys and their relative references with the intended set.

## Baking

Before bake/export, establish FPS, frame range, channels, object/armature/root ownership, constraint/driver evaluation, and interpolation/sampling policy.

Keep source control animation separate from baked runtime copies when practical.
