"""Optional Blender background check on factory data only, without saving a scene."""

import math
from pathlib import Path
import runpy

import bmesh
import bpy


if bpy.data.filepath or not bpy.app.background:
    raise RuntimeError("run in a disposable factory-startup background process")

script = Path(__file__).resolve().parents[1] / ".agents/skills/blender-core/scripts/measure_geometry.py"
measure = runpy.run_path(str(script))["measure"]
cube = bpy.data.objects["Cube"]
cube.location = (10, 4, 3)
cube.scale = (2, 1, 0.5)
cube.rotation_euler.z = math.pi / 2
array = cube.modifiers.new("Repeat", "ARRAY")
array.count = 2
array.use_relative_offset = False
array.use_constant_offset = True
array.constant_offset_displace = (3, 0, 0)
bpy.context.view_layer.update()
before = (len(bpy.data.meshes), len(cube.data.vertices), cube.matrix_world.copy())
result = measure(cube.name, 10, [])
assert result["vertices"] == 16 and result["faces"] == 12, result
assert result["boundary_edges"] == 0 and result["edges_over_two_uses"] == 0, result
for actual, expected in zip(result["world_size_mm"], (20, 100, 10)):
    assert math.isclose(actual, expected, abs_tol=0.001), result
for actual, expected in zip(result["world_min_mm"], (90, 20, 25)):
    assert math.isclose(actual, expected, abs_tol=0.001), result
for factor, spans in ((0, []), (1, [(-1, 0)]), (1, [(0, 16)])):
    try:
        measure(cube.name, factor, spans)
    except ValueError:
        pass
    else:
        raise AssertionError("invalid input accepted")
assert before == (len(bpy.data.meshes), len(cube.data.vertices), cube.matrix_world.copy())

# A camera can depend on a hidden object's transform without evaluating its Array.
camera = bpy.context.scene.camera
constraint = camera.constraints.new('COPY_LOCATION')
constraint.target = cube
cube.hide_viewport = True
try:
    bpy.context.view_layer.update()
    try:
        measure(cube.name, 10, [])
    except ValueError as error:
        assert "hidden" in str(error), error
    else:
        raise AssertionError("accepted potentially unevaluated geometry on a hidden object")
    assert cube.hide_viewport
finally:
    cube.hide_viewport = False
    camera.constraints.remove(constraint)
bpy.context.view_layer.update()
assert measure(cube.name, 10, [])["vertices"] == 16

# A second object may expose stale modifier output while the first edits their mesh.
linked = cube.copy()
bpy.context.scene.collection.objects.link(linked)
linked.select_set(False)
bpy.context.view_layer.objects.active = cube
cube.select_set(True)
bpy.ops.object.mode_set(mode="EDIT")
try:
    bpy.context.view_layer.update()
    assert linked.mode == 'OBJECT' and linked.data.is_editmode
    edit_mesh = bmesh.from_edit_mesh(cube.data)
    edit_mesh.verts.ensure_lookup_table()
    edit_mesh.verts[0].co.x = 6.0
    try:
        measure(linked.name, 10, [])
    except ValueError as error:
        assert "shared mesh" in str(error), error
    else:
        raise AssertionError("accepted a mesh being edited through another object")
    assert cube.mode == 'EDIT' and linked.data.is_editmode
    bmesh.update_edit_mesh(cube.data)
finally:
    bpy.ops.object.mode_set(mode="OBJECT")
bpy.context.view_layer.update()
result = measure(linked.name, 10, [])
assert math.isclose(result["world_size_mm"][1], 200, abs_tol=0.001), result

mesh = bpy.data.meshes.new("Triangle")
mesh.from_pydata([(0, 0, 0), (3, 4, 0), (0, 4, 0)], [], [(0, 1, 2)])
obj = bpy.data.objects.new("Triangle", mesh)
bpy.context.scene.collection.objects.link(obj)
bpy.context.view_layer.update()
result = measure(obj.name, 10, [(0, 1)])
assert result["boundary_edges"] == 3 and result["spans"][0]["distance_mm"] == 50, result

# A 0.02 mm feature must survive translation even when world coordinates dwarf it.
mesh.vertices[1].co = (0.00002, 0, 0)
mesh.update()
for offset in (0, 1000, -1000):
    obj.location.x = offset
    bpy.context.view_layer.update()
    result = measure(obj.name, 1000, [(0, 1)])
    assert math.isclose(result["world_size_mm"][0], 0.02, abs_tol=1e-8), result
    assert math.isclose(result["spans"][0]["distance_mm"], 0.02, abs_tol=1e-8), result
    assert math.isclose(result["world_min_mm"][0], offset * 1000, abs_tol=1e-8), result
    assert math.isclose(result["world_max_mm"][0], offset * 1000 + 0.02, abs_tol=1e-8), result
print("Evaluated mesh smoke check passed", bpy.app.version_string)
