"""Exercise the documented camera and contour diagnostics as stand-alone programs."""

import json
import math
import os
from pathlib import Path
import re
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / ".agents/skills"
CAMERA = SKILLS / "camera-geometry"
FITTING = SKILLS / "image-based-model-fitting"
PROJECT = CAMERA / "scripts/project_landmarks.py"
CONTOURS = FITTING / "scripts/contour_comparison.py"
COMPARE = SKILLS / "reference-reconstruction/scripts/reference_comparison.py"


def example(path):
    text = path.read_text(encoding="utf-8")
    return json.loads(re.search(r"```json\n(.*?)\n```", text, re.S)[1])


class Diagnostic(unittest.TestCase):
    def invoke(self, script, data, status=0):
        payload = data if isinstance(data, str) else json.dumps(data, ensure_ascii=False)
        result = subprocess.run(
            [sys.executable, str(script)], input=payload.encode("utf-8"), capture_output=True,
            env={**os.environ, "PYTHONIOENCODING": "cp1251"}, timeout=10,
        )
        self.assertEqual(result.returncode, status, result.stderr)
        if status == 2:
            self.assertFalse(result.stdout)
            self.assertNotIn(b"Traceback", result.stderr)
            return
        return json.loads(result.stdout)


class ProjectionTests(Diagnostic):
    def setUp(self):
        self.data = example(CAMERA / "references/image-coordinates.md")
        self.cam = self.data["camera"]
        self.fit, self.check = self.data["landmarks"]

    def test_documented_example_feeds_unmodified_reference_comparison(self):
        self.check["id"] = "кромка"
        result = self.invoke(PROJECT, self.data)
        self.assertEqual(result["camera_revision"], "pose4")
        self.assertEqual(result["skipped"], [])
        errors = self.invoke(COMPARE, result["pairs"])["front"]
        self.assertEqual(errors["fit"]["rms_px"], 0)
        self.assertEqual(errors["check"]["rms_px"], 5)
        self.assertEqual(errors["check"]["points"][0]["id"], "кромка")

    def test_world_to_camera_with_rotation_offset_and_distinct_focal_lengths(self):
        self.cam.update(R=[[0, -1, 0], [1, 0, 0], [0, 0, 1]], t=[5, -4, 500], fy=750)
        self.check["xyz"] = [12, 9, 100]
        result = self.invoke(PROJECT, self.data)
        x, y = result["pairs"][1]["projected"]
        self.assertAlmostEqual(x, 400 - 1000 * 4 / 600)
        self.assertAlmostEqual(y, 310)

    def test_two_depths_match_only_in_the_frontal_view(self):
        self.cam.update(fx=1600, fy=1600)
        self.fit["xyz"] = [60, 0, 60]
        self.check["xyz"] = [60 * 1000 / 1060, 0, 0]
        for baseline in (0, 240, -120):
            self.cam["t"][0] = -baseline
            a, b = self.invoke(PROJECT, self.data)["pairs"]
            self.assertAlmostEqual(a["projected"][0] - b["projected"][0],
                                   1600 * baseline * (1 / 1000 - 1 / 1060))

    def test_disparity_sensitivity_depends_on_baseline(self):
        self.cam.update(fx=1500)
        for baseline, expected in ((20, (983.61, 1016.95)), (200, (998.34, 1001.67))):
            self.cam["t"][0] = -baseline
            shifted = self.invoke(PROJECT, self.data)["pairs"][0]["projected"][0]
            disparity = self.cam["cx"] - shifted
            for error, limit in zip((0.5, -0.5), expected):
                self.assertAlmostEqual(1500 * baseline / (disparity + error), limit, places=2)

    def test_inclined_circle_center_is_not_the_ellipse_center(self):
        self.cam.update(fx=1600, t=[0, 0, 600])
        for item, sign in zip(self.data["landmarks"], (1, -1)):
            item["xyz"] = [sign * 25, 0, sign * 25 * math.sqrt(3)]
        left, right = self.invoke(PROJECT, self.data)["pairs"]
        ellipse_x = (left["projected"][0] + right["projected"][0]) / 2
        self.assertAlmostEqual(ellipse_x - self.cam["cx"], -4.836, places=3)

    def test_half_open_frame_bounds_in_both_pixel_conventions(self):
        for convention, start in (("center-0", -0.5), ("center-0.5", 0)):
            self.cam.update(pixels=convention, cx=start)
            self.fit["observed"] = [start, 0]
            self.check["xyz"] = [800, 0, 0]
            result = self.invoke(PROJECT, self.data, 1)
            self.assertEqual(result["pairs"][0]["projected"][0], start)
            skipped, = result["skipped"]
            self.assertEqual(skipped["reasons"], ["projection_outside"])
            self.assertEqual(skipped["projected"][0], 800 + start)

    def test_no_visible_pairs_and_no_fake_zeroes(self):
        self.fit.update(xyz=[0, 0, -1000], observed=None, visibility="unknown")
        self.check.update(xyz=[0, 0, -2000], observed=[-1, 0], visibility="occluded")
        result = self.invoke(PROJECT, self.data, 1)
        self.assertIsNone(result["pairs"])
        a, b = result["skipped"]
        self.assertIsNone(a["projected"])
        self.assertEqual(a["reasons"], ["unknown", "missing_observation", "nonpositive_depth"])
        self.assertEqual(b["reasons"], ["occluded", "observation_outside", "nonpositive_depth"])

    def test_incompatible_camera_or_invalid_parameters(self):
        for patch in (dict(R=[[-1, 0, 0], [0, 1, 0], [0, 0, 1]]),
                      dict(R=[[1, 0, 0], [0, 1, 0], [0, 1, 0]]), dict(R=[[1]]),
                      dict(size=[800, False]), dict(units="m"), dict(grid="resized"),
                      dict(revision="earlier"), dict(fx=0), dict(fy=True), dict(skew=1),
                      dict(projection="raw"), dict(pixels="other"), dict(t=[0, 0, math.inf])):
            with self.subTest(patch=patch):
                self.invoke(PROJECT, dict(self.data, camera={**self.cam, **patch}), 2)

    def test_duplicate_identity_and_invalid_observations(self):
        for patch in (dict(id=self.fit["id"]), dict(observed=[math.nan, 0]),
                      dict(visibility=True), dict(group="maybe"), dict(xyz=[1, 2])):
            items = [self.fit, {**self.check, **patch}]
            self.invoke(PROJECT, dict(self.data, landmarks=items), 2)
        payload = json.dumps(self.data).replace('"group": "fit"', '"group":"fit","group":"check"')
        self.invoke(PROJECT, payload, 2)


class ContourTests(Diagnostic):
    def setUp(self):
        self.data = example(FITTING / "references/feature-residuals.md")
        self.row, = self.data["intervals"]

    def test_documented_example_measures_segments_and_ignores_vertex_density(self):
        result = self.invoke(CONTOURS, self.data)["pairs"][0]
        self.assertEqual(result["ordered_max_px"], 3)
        self.assertEqual(result["length_delta_px"], 0)
        self.assertEqual(result["projected_path"], {"status": "simple"})
        for key in ("observed_to_projected", "projected_to_observed"):
            stats = result[key]
            self.assertEqual(stats["samples"], 9)
            self.assertEqual(stats["length_px"], 8)
            for name in ("median_px", "p95_px", "max_px"):
                self.assertEqual(stats[name], 3)

    def test_extra_extension_and_corresponding_endpoints(self):
        self.row.update(observed=[[0, 0], [1, 0]], projected=[[0, 0], [19, 0]])
        row, = self.invoke(CONTOURS, self.data)["pairs"]
        self.assertEqual(row["observed_to_projected"]["max_px"], 0)
        stats = row["projected_to_observed"]
        self.assertEqual(stats["at_px"], [19, 0])
        self.assertEqual(stats["max_px"], 18)
        self.assertEqual(stats["p95_px"], 17)
        self.assertEqual(stats["median_px"], 8.5)
        self.assertEqual(row["start_error_px"], 0)
        self.assertEqual(row["end_error_px"], 18)

    def test_do_not_bridge_open_intervals(self):
        self.row.update(observed=[[0, 0], [1, 0], [1, 1]], projected=[[0, 0], [0.5, 0.5]])
        result = self.invoke(CONTOURS, self.data)["pairs"][0]
        self.assertAlmostEqual(result["projected_to_observed"]["max_px"], 0.5)

    def test_closed_contour_checks_the_seam_once_and_a_local_displacement(self):
        square = [[0, 0], [10, 0], [10, 10], [0, 10]]
        self.row.update(closed=True, observed=square, projected=square[2:] + square[:2])
        self.data["intervals"].append(dict(self.row, property="hole",
                                           projected=[[x + 10, y] for x, y in square]))
        outer, hole = self.invoke(CONTOURS, self.data)["pairs"]
        self.assertEqual(outer["observed_to_projected"]["samples"], 40)
        self.assertEqual(outer["observed_to_projected"]["max_px"], 0)
        self.assertNotIn("start_error_px", outer)
        self.assertNotIn("ordered_max_px", outer)
        self.assertEqual(outer["projected_path"]["status"], "simple")
        self.assertEqual(hole["projected_to_observed"]["max_px"], 10)

    def test_retraced_segment_is_invisible_to_nearest_distance_in_both_directions(self):
        self.row.update(observed=[[0, 0], [100, 0]],
                        projected=[[0, 0], [80, 0], [20, 0], [100, 0]])
        for step in (1, 500):
            self.data["step_px"] = step
            row, = self.invoke(CONTOURS, self.data)["pairs"]
            for name in ("observed_to_projected", "projected_to_observed"):
                self.assertAlmostEqual(row[name]["max_px"], 0)
            self.assertEqual(row["length_delta_px"], 120)
            self.assertEqual(row["projected_path"], dict(status="retrace", segments=[0, 1]))
            self.assertAlmostEqual(row["ordered_max_px"], 80 - 100 * 80 / 220)

    def test_open_order_is_symmetric_and_does_not_depend_on_vertex_density(self):
        a = [[0, 0], [4, 0], [4, 3]]
        b = [[0, 0], [2, 0], [4, 0], [4, 2], [4, 3]]
        for obs, pred, error in ((a, b, 0), (b, a, 0), (a, b[::-1], 5)):
            self.row.update(observed=obs, projected=pred)
            pair, = self.invoke(CONTOURS, self.data)["pairs"]
            self.assertAlmostEqual(pair["ordered_max_px"], error)
            self.assertEqual(pair["projected_path"]["status"], "simple")

    def test_crossing_touch_and_retrace_at_loop_seam(self):
        for closed, points, status in (
            (True, [[0, 0], [2, 2], [0, 2], [2, 0]], "self_contact"),
            (False, [[0, 0], [2, 0], [2, 2], [1, 0]], "self_contact"),
            (True, [[0, 0], [2, 0], [2, 2], [1, 0]], "retrace"),
            (False, [[0, 0], [2, 0], [1, 0.001], [0, 0.001]], "simple"),
            (False, [[0, 0], [1, 0], [2, 0], [3, 0]], "simple"),
        ):
            self.row.update(closed=closed, observed=points, projected=points[::-1])
            pair, = self.invoke(CONTOURS, self.data)["pairs"]
            for side in ("observed_path", "projected_path"):
                self.assertEqual(pair[side]["status"], status)

    def test_large_unequal_paths_keep_linear_diagnostics_without_claiming_simplicity(self):
        self.data["step_px"] = 2000
        self.row.update(observed=[[x, 0] for x in range(1501)], projected=[[0, 0], [1500, 0]])
        pair, = self.invoke(CONTOURS, self.data)["pairs"]
        self.assertEqual(pair["observed_path"]["status"], "nonadjacent_unchecked")
        self.assertAlmostEqual(pair["ordered_max_px"], 0)

    def test_short_excursion_between_uniform_samples(self):
        self.row.update(observed=[[0, 0], [4, 0]], projected=[[0, 0], [2, 1], [4, 0]])
        for step in (10, 5, 2.5):
            self.data["step_px"] = step
            stats = self.invoke(CONTOURS, self.data)["pairs"][0]["projected_to_observed"]
            self.assertAlmostEqual(stats["max_px"], 1)
            self.assertEqual(stats["at_px"], [2, 1])
            self.assertGreaterEqual(stats["upper_bound_px"], 1)
            if step >= 5:
                self.assertEqual(stats["uniform_max_px"], 0)
                self.assertEqual(stats["p95_px"], 0)

    def test_collapsed_loops_are_not_valid_closed_boundaries(self):
        for loop in ([[0, 0], [1, 0], [2, 0]], [[0, 0], [1, 0], [2, 1], [1, 0]]):
            self.row.update(closed=True, observed=loop, projected=loop)
            self.invoke(CONTOURS, self.data, 2)

    def test_missing_segments_and_uncertain_visibility(self):
        self.data["intervals"] += [dict(self.row, arc="end", projected="missing"),
                                   dict(self.row, arc="extra", observed="missing"),
                                   dict(self.row, arc="back", observed="unknown")]
        report = self.invoke(CONTOURS, self.data, 1)
        self.assertEqual(len(report["pairs"]), 1)
        missing, extra, hidden = report["gaps"]
        self.assertEqual(missing["projected"], "missing")
        self.assertEqual(extra["observed"], "missing")
        self.assertEqual(hidden["observed"], "unknown")
        self.data["intervals"].pop(0)
        self.assertIsNone(self.invoke(CONTOURS, self.data, 1)["pairs"])

    def test_reject_ambiguous_intervals_and_incompatible_grids(self):
        for patch in (dict(step_px=False), dict(step_px=0), dict(step_px=1e-10),
                      dict(projected_grid="elsewhere"), dict(projected_revision="stale"),
                      dict(intervals=[]), dict(intervals=[self.row, dict(self.row, group="fit")])):
            self.invoke(CONTOURS, {**self.data, **patch}, 2)
        for patch in (dict(closed=1), dict(closed=True), dict(projected=[[1, 0], [1, 0]]),
                      dict(observed=[[0, 0], [1, 1], [1, 1]]), dict(observed=[[1, 0], [1, math.nan]]),
                      dict(observed=None), dict(side=""), dict(unknown=1)):
            self.invoke(CONTOURS, dict(self.data, intervals=[{**self.row, **patch}]), 2)
        payload = json.dumps(self.data).replace('"step_px": 1', '"step_px":1,"step_px":2')
        self.invoke(CONTOURS, payload, 2)
