"""Measure a visible evaluated mesh in the current Blender view layer without saving."""

import argparse
import json
import math
import sys

import bpy


def measure(name, mm_per_unit, spans):
    if not math.isfinite(mm_per_unit) or mm_per_unit <= 0:
        raise ValueError("supply a verified positive millimetres-per-unit conversion")
    ctx = bpy.context
    matches = [obj for obj in ctx.view_layer.objects if obj.name == name]
    if len(matches) != 1 or matches[0].type != 'MESH' or matches[0].mode != 'OBJECT':
        raise ValueError("expected one unambiguous mesh object in Object Mode")
    obj = matches[0]
    # A linked duplicate can remain in Object Mode while its shared mesh is edited.
    if obj.data.is_editmode:
        raise ValueError("shared mesh is in Edit Mode, evaluated geometry may be stale")
    graph = ctx.evaluated_depsgraph_get()
    # A transform-only dependency can mark a hidden object evaluated while
    # leaving its mesh at the unmodified source state.
    if not obj.visible_get(view_layer=ctx.view_layer):
        raise ValueError("mesh is hidden in the current view layer, modifier evaluation is uncertain")
    evaluated = obj.evaluated_get(graph)
    if not evaluated.is_evaluated:
        raise ValueError("object is not evaluated in the current graph")
    mesh = evaluated.to_mesh()
    if mesh is None:
        raise ValueError("mesh unavailable")
    try:
        if not mesh.vertices:
            raise ValueError("empty mesh")
        matrix = evaluated.matrix_world.copy()
        # Adding a large translation in a Blender Vector can erase small features.
        # Keep the linear transform in Python floats and translate only the bounds.
        linear = tuple(tuple(row[:3]) for row in matrix[:3])
        translation = tuple(matrix.translation)
        if not all(math.isfinite(value) for value in translation):
            raise ValueError("nonfinite translation")

        def transform(x, y, z):
            return tuple(math.fsum((a * x, b * y, c * z)) for a, b, c in linear)

        lower, upper = [math.inf] * 3, [-math.inf] * 3
        for vertex in mesh.vertices:
            for axis, value in enumerate(transform(*vertex.co)):
                if not math.isfinite(value):
                    raise ValueError("nonfinite vertex")
                lower[axis] = min(lower[axis], value)
                upper[axis] = max(upper[axis], value)
        uses = [0] * len(mesh.edges)
        for loop in mesh.loops:
            uses[loop.edge_index] += 1
        distances = []
        for a, b in spans:
            if min(a, b) < 0 or max(a, b) >= len(mesh.vertices) or a == b:
                raise ValueError("span needs two distinct evaluated vertex indices in range")
            start, end = mesh.vertices[a].co, mesh.vertices[b].co
            delta = transform(*(y - x for x, y in zip(start, end)))
            distances.append({"indices": [a, b], "distance_mm": math.hypot(*delta) * mm_per_unit})
        return {
            "build": bpy.app.version_string, "file": bpy.data.filepath,
            "dirty": bpy.data.is_dirty, "scene": ctx.scene.name,
            "view_layer": ctx.view_layer.name, "frame": ctx.scene.frame_current,
            "subframe": ctx.scene.frame_subframe, "evaluation": graph.mode,
            "object": obj.name, "scope": "single evaluated mesh component, excluding instances",
            "mm_per_unit": mm_per_unit, "vertices": len(mesh.vertices), "faces": len(mesh.polygons),
            "world_min_mm": [(v + t) * mm_per_unit for v, t in zip(lower, translation)],
            "world_max_mm": [(v + t) * mm_per_unit for v, t in zip(upper, translation)],
            "world_size_mm": [(hi - lo) * mm_per_unit for lo, hi in zip(lower, upper)],
            "loose_edges": uses.count(0), "boundary_edges": uses.count(1),
            "edges_over_two_uses": sum(count > 2 for count in uses), "spans": distances,
        }
    finally:
        evaluated.to_mesh_clear()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--object", required=True)
    parser.add_argument("--mm-per-unit", required=True, type=float)
    parser.add_argument("--span", action="append", type=int, nargs=2, default=[])
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:])
    report = measure(args.object, args.mm_per_unit, args.span)
    print("MEASUREMENT " + json.dumps(report, allow_nan=False))
