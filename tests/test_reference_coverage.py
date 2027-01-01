"""Exercise the documented coverage format and CLI independently of Blender."""

import json
from pathlib import Path
import subprocess
import sys
import unittest


SKILL = Path(__file__).resolve().parents[1] / ".agents/skills/reference-reconstruction"


class CoverageTests(unittest.TestCase):
    def setUp(self):
        self.obs = dict(id="o", property="rib.presence", origin="front/1", use="check")
        self.feature = dict(id="f", property="rib.presence")
        self.link = dict(observation="o", feature="f", result="match", revision="B")
        self.data = dict(revision="B", observations=[self.obs], features=[self.feature],
                         links=[self.link], exceptions=[])

    def check(self, status, data=None):
        data = self.data if data is None else data
        payload = data if isinstance(data, str) else json.dumps(data, ensure_ascii=False)
        result = subprocess.run(
            [sys.executable, "scripts/reference_coverage.py"], cwd=SKILL,
            input=payload.encode("utf-8"), capture_output=True, check=False,
        )
        self.assertEqual(result.returncode, status, result.stderr or result.stdout)
        if status == 2:
            self.assertEqual(result.stdout, b"")
            self.assertIn(b"Invalid coverage input", result.stderr)
            return
        report = json.loads(result.stdout)
        self.assertEqual(bool(report["issues"]), bool(status))
        return report

    def issues(self):
        return [row["issue"] for row in self.check(1)["issues"]]

    def test_published_example_preserves_unverified_property(self):
        doc = (SKILL / "references/feature-coverage.md").read_text(encoding="utf-8")
        example = doc.split("```json\n", 1)[1].split("```", 1)[0]
        report = self.check(0, example)
        self.assertEqual(report["unknown_observations"], ["c"])
        self.assertEqual(report["exceptions"], json.loads(example)["exceptions"])

    def source_example(self):
        doc = (SKILL / "references/source-lineage.md").read_text(encoding="utf-8")
        self.data = json.loads(doc.split("```json\n", 1)[1].split("```", 1)[0])
        return self.data["provenance"]

    def test_joint_prediction_reuses_a_different_origin_in_either_order(self):
        provenance = self.source_example()
        for _ in range(2):
            self.assertEqual(self.check(1)["issues"], [
                dict(issue="shared_fit_source", origin="B/pad", sources=["B"]),
                dict(issue="fit_only", feature="f"),
            ])
            self.data["observations"].reverse()
        provenance["origins"]["depth-A"]["sources"] = ["A"]
        self.check(0)
        provenance["fit_inputs"].append("B")
        self.assertEqual(self.issues(), ["shared_fit_source", "fit_only"])

    def test_predictions_and_virtual_observations_cannot_validate_depth(self):
        provenance = self.source_example()
        self.data["observations"].append(dict(id="hidden", property="pad.offset",
                                               origin="rear", use="unknown"))
        self.data["links"].append(dict(self.data["links"][0], observation="hidden",
                                        result="unresolved"))
        provenance["origins"]["rear"] = dict(kind="observed", sources=["D"])
        for kind in ("predicted", "virtual", "synthetic"):
            provenance["origins"]["B/pad"] = dict(kind=kind, sources=["C"])
            self.assertEqual(self.issues(), ["indirect_check", "unverified_observation", "fit_only"])
        provenance["origins"]["B/pad"] = dict(kind="observed", sources=["B"])
        self.data["links"][1]["result"] = "mismatch"
        self.assertEqual(self.issues(), ["shared_fit_source", "mismatch",
                                         "unverified_observation", "fit_only"])

    def test_shared_fit_on_another_property_even_without_a_current_link(self):
        self.source_example()
        self.data["observations"][0]["property"] = "pose.anchor"
        self.data["links"].pop(0)
        self.assertEqual(self.issues(), ["shared_fit_source", "unmatched_observation"])

    def test_provenance_requires_complete_and_unambiguous_declarations(self):
        for patch in (dict(origins={}), dict(origins=[]), dict(fit_inputs=None),
                      dict(fit_inputs=["A", "A"]), dict(extra=1)):
            self.source_example().update(patch)
            self.check(2)
        for patch in (dict(sources=[]), dict(sources="A"), dict(sources=["A", "A"]),
                      dict(sources=[[]]), dict(sources=[" "]), dict(kind="render"), dict(extra=1)):
            self.source_example()["origins"]["depth-A"].update(patch)
            self.check(2)

    def test_known_derivatives_cannot_hide_shared_roots(self):
        for kind in ("predicted", "virtual", "synthetic"):
            for position in ("depth-A", "B/pad", "fit_inputs"):
                with self.subTest(kind=kind, position=position):
                    provenance = self.source_example()
                    provenance["origins"]["depth-A"]["kind"] = kind
                    if position == "fit_inputs":
                        provenance["fit_inputs"].append("depth-A")
                    else:
                        provenance["origins"][position]["sources"] = ["depth-A"]
                    self.data["observations"].reverse()
                    self.check(2)

    def test_direct_measurement_can_use_its_own_original_id(self):
        provenance = self.source_example()
        self.data["observations"][1]["origin"] = "gauge-3"
        del provenance["origins"]["B/pad"]
        provenance["origins"]["gauge-3"] = dict(kind="observed", sources=["gauge-3"])
        self.check(0)

    def test_missing_root_and_new_bridge_are_distinct(self):
        self.data["observations"].append(dict(self.obs, id="root", property="rib.root",
                                               origin="section/2"))
        self.data["features"].append(dict(id="bridge", property="gap.closure"))
        self.assertEqual(self.check(1)["issues"], [
            {"issue": "unmatched_observation", "observation": "root"},
            {"issue": "unsupported_feature", "feature": "bridge"},
        ])

    def test_one_sided_inventories(self):
        self.data["links"] = []
        self.data["features"] = []
        self.assertEqual(self.issues(), ["unmatched_observation"])
        self.data.update(features=[self.feature], observations=[])
        self.assertEqual(self.issues(), ["unsupported_feature"])

    def test_presence_cannot_validate_root(self):
        self.feature["property"] = "rib.root"
        self.assertEqual(self.issues(), ["different_property"])

    def test_repeated_origin_under_new_id_is_not_independent(self):
        self.data["observations"].append(dict(self.obs, id="crop", use="fit"))
        self.data["links"].append(dict(self.link, observation="crop"))
        self.assertEqual(self.issues(), ["reused_origin", "fit_only"])

    def test_one_withheld_corner_can_check_two_properties_but_not_fit_and_check(self):
        self.obs["property"] = self.feature["property"] = "corner.x"
        self.data["observations"].append(dict(self.obs, id="y", property="corner.y"))
        self.data["features"].append(dict(id="fy", property="corner.y"))
        self.data["links"].append(dict(self.link, observation="y", feature="fy"))
        self.check(0)
        self.obs["use"] = "fit"
        self.assertEqual(self.issues(), ["reused_origin", "fit_only"])

    def test_duplicate_check_does_not_count_twice(self):
        self.data["observations"].append(dict(self.obs, id="mirror"))
        self.data["links"].append(dict(self.link, observation="mirror"))
        self.assertEqual(self.issues(), ["reused_origin"])

    def test_independent_checks_are_per_feature_and_allow_multiple_links(self):
        self.obs["use"] = "fit"
        self.data["observations"].append(dict(self.obs, id="b", origin="side/2", use="check"))
        self.data["features"].append(dict(self.feature, id="second"))
        self.data["links"].extend([dict(self.link, observation="b"),
                                   dict(self.link, feature="second")])
        self.assertEqual(self.check(1)["issues"], [{"issue": "fit_only", "feature": "second"}])
        self.data["links"].append(dict(self.link, observation="b", feature="second"))
        self.check(0)

    def test_matching_view_does_not_override_conflict_or_uncertainty(self):
        self.data["observations"].append(dict(self.obs, id="b", origin="side/2"))
        for state in ("mismatch", "unresolved"):
            self.data["links"] = [self.link, dict(self.link, observation="b", result=state)]
            self.assertEqual(self.issues(), [state])

    def test_contradictory_check_is_not_missing(self):
        self.obs["use"] = "fit"
        self.data["observations"].append(dict(self.obs, id="b", origin="side/2", use="check"))
        self.data["links"].append(dict(self.link, observation="b", result="mismatch"))
        self.assertEqual(self.issues(), ["mismatch"])

    def test_unknown_never_confirms_or_disproves_a_feature(self):
        self.obs["use"] = "unknown"
        for state in ("match", "mismatch"):
            self.link["result"] = state
            self.assertEqual(self.issues(), ["unverified_observation"])
        self.data.update(links=[], features=[])
        self.assertEqual(self.issues(), ["unverified_observation"])

    def test_occluded_view_and_confirming_section_in_either_order(self):
        self.obs["use"] = "unknown"
        self.link["result"] = "unresolved"
        self.data["observations"].append(dict(self.obs, id="s", origin="section/1", use="check"))
        self.data["links"].append(dict(self.link, observation="s", result="match"))
        for _ in range(2):
            report = self.check(0)
            self.assertEqual(report["unknown_observations"], ["o"])
            self.data["links"].reverse()
        for state in ("match", "mismatch"):
            self.link["result"] = state
            self.assertEqual(self.issues(), ["unverified_observation"])

    def test_occlusion_requires_a_current_independent_match_to_that_feature(self):
        self.obs["use"] = "unknown"
        self.link["result"] = "unresolved"
        for use, change in (("fit", {}), ("check", {"revision": "A"}),
                            ("check", {"result": "mismatch"}), ("check", {"result": "unresolved"}),
                            ("check", {"feature": "another"})):
            with self.subTest(use=use, change=change):
                self.data["observations"] = [self.obs, dict(self.obs, id="s", origin="section/2", use=use)]
                section = dict(observation="s", feature="f", revision="B", result="match")
                section.update(change)
                self.data["links"] = [self.link, section]
                self.data["features"] = [self.feature]
                if "feature" in change:
                    self.data["features"].append(dict(self.feature, id="another"))
                self.assertIn("unverified_observation", self.issues())

    def test_approved_feature_stays_separate_and_can_expire(self):
        self.data["features"].append(dict(id="стык", property="joint"))
        decision = dict(side="feature", id="стык", revision="B", decision="LOD brief §3",
                        reason="One-piece proxy at long range")
        self.data["exceptions"].append(decision)
        self.assertEqual(self.check(0)["exceptions"], [decision])
        self.data["revision"] = "C"
        report = self.check(1)
        self.assertEqual(report["exceptions"], [])
        self.assertEqual([x["issue"] for x in report["issues"]], ["stale_link", "stale_exception"])

    def test_stale_check_cannot_validate_a_fit(self):
        self.obs["use"] = "fit"
        self.data["observations"].append(dict(self.obs, id="b", origin="side/2", use="check"))
        self.data["links"].append(dict(self.link, observation="b", revision="A"))
        self.assertEqual(self.issues(), ["stale_link", "fit_only"])

    def test_ambiguous_malformed_or_dangling_data(self):
        exception = dict(side="feature", id="f", revision="B", decision="brief", reason="proxy")
        for change in (
            dict(revision=" "), dict(extra=True), dict(links={}),
            dict(observations=[], features=[], links=[]),
            dict(observations=[self.obs, self.obs]), dict(features=[self.feature, self.feature]),
            dict(observations=[dict(self.obs, use="guess")]),
            dict(observations=[dict(self.obs, origin=None)]),
            dict(features=[dict(self.feature, id=1)]),
            dict(links=[self.link, self.link]), dict(links=[dict(self.link, feature="missing")]),
            dict(links=[dict(self.link, result="pass")]),
            dict(exceptions=[exception]), dict(links=[], exceptions=[exception, exception]),
            dict(links=[], exceptions=[dict(exception, decision="")]),
            dict(links=[], exceptions=[dict(exception, reason="  ")]),
            dict(exceptions=[dict(exception, id="absent")]),
        ):
            with self.subTest(change=change):
                self.check(2, {**self.data, **change})
        self.check(2, json.dumps(self.data).replace('"id": "o"', '"id": "o", "id": "alias"'))
