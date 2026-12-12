"""Checks of tools/known_causes.py on a small fixture repository."""

import copy
import contextlib
import io
import json
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest import mock

import known_causes
import suite_results

REVIEW = {"status": "ai", "reviewer": None, "reviewed_at": None}


def text(en="Fixture note.", ja="検査用の説明。"):
    return {"en": en, "ja": ja}


class KnownCauses(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        for module in (known_causes, suite_results):
            patch = mock.patch.object(module, "ROOT", self.root)
            patch.start()
            self.addCleanup(patch.stop)
        (self.root / "tools").mkdir()
        (self.root / "coverage").mkdir()
        (self.root / "tools/clauses_1800_2.txt").write_text("# fixture\n5\n5.1\n5.2\n6.1\n")
        (self.root / "third_party/uvm/9.9/src/base").mkdir(parents=True)
        (self.root / "third_party/uvm.lock").write_text(json.dumps({"version": "9.9"}))
        (self.root / "third_party/uvm/9.9/src/base/fixture.svh").write_text(
            "virtual class fixture_base;\nendclass\n")
        self.make("u05/test_tagged", "spec verilator@5.054")
        self.make("u05/test_runtime", "spec")
        self.make("u05/test_illegal", "spec", extra=":should_fail_because: fixture\n")
        self.make("u06/test_hdl", "spec", extra=":uvm_hdl_backend: vpi\n:uvm_dpi: yes\n")
        self.make("u06/test_fourstate", "spec", fourstate="yes")
        self.data = {
            "schema_version": 3, "standard": "1800.2-2020", "library": "9.9",
            "simulator": "verilator@5.054", "status": "partial",
            "reproducers": {"fixture-repro": {
                "clauses_1800_2023": ["8.21"],
                "source": ["module fixture_repro;", "endmodule"],
                "conforming": "rejects", "verilator": "accepts",
                "explanation": text()}},
            "causes": [
                self.entry("u05/test_illegal", "accepted-illegal", "simulator",
                           {"reproducer": "fixture-repro"}),
                self.entry("u05/test_runtime", "runtime", "library",
                           {"clauses": ["5.1"],
                            "library": [{"file": "src/base/fixture.svh",
                                         "text": "virtual class fixture_base;"}]}),
                self.entry("u06/test_hdl", "build", "condition", {}, condition="hdl"),
            ]}

    def make(self, name, oracle, *, fourstate="no", extra=""):
        path = self.root / "tests" / (name + ".sv")
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(f"/*\n:oracle: {oracle}\n:fourstate: {fourstate}\n{extra}*/\n"
                        f"module {path.stem}; endmodule\n")
        return path

    def entry(self, name, kind, cause, evidence, *, condition=None):
        path = self.root / "tests" / (name + ".sv")
        entry = {"test": name, "inputs_sha256": suite_results.input_digest(path), "kind": kind,
                 "cause": cause, "evidence": evidence,
                 "note": None if cause == "unassigned" else text(), "review": dict(REVIEW)}
        if condition:
            entry["condition"] = condition
        return entry

    def validate(self, data):
        known_causes.validate(data, self.root)

    def rejects(self, data, message):
        with self.assertRaisesRegex(known_causes.CauseError, message):
            self.validate(data)

    def test_a_complete_record_is_accepted(self):
        data = copy.deepcopy(self.data)
        data["status"] = "complete"
        self.validate(data)

    def test_status_follows_unassigned_entries(self):
        self.rejects(self.data, "status must be partial")
        data = copy.deepcopy(self.data)
        data["causes"][1] = self.entry("u05/test_runtime", "runtime", "unassigned", {})
        self.validate(data)
        data["status"] = "complete"
        self.rejects(data, "status must be partial")

    def test_every_known_difference_needs_one_entry(self):
        data = copy.deepcopy(self.data)
        data["status"] = "complete"
        del data["causes"][1]
        self.rejects(data, "1 known differences have no entry")
        data = copy.deepcopy(self.data)
        data["causes"].insert(1, copy.deepcopy(data["causes"][1]))
        self.rejects(data, "sorted by test, without repeats")

    def test_a_tagged_test_has_no_entry(self):
        data = copy.deepcopy(self.data)
        data["status"] = "complete"
        data["causes"].append(self.entry("u05/test_tagged", "runtime", "library",
                                         data["causes"][1]["evidence"]))
        data["causes"].sort(key=lambda e: e["test"])
        self.rejects(data, "the test is recorded with verilator@5.054")

    def test_a_four_state_test_may_have_a_static_entry(self):
        data = copy.deepcopy(self.data)
        data["status"] = "complete"
        evidence = data["causes"][1]["evidence"]
        data["causes"].append(self.entry("u06/test_fourstate", "static", "library", evidence))
        data["causes"].sort(key=lambda e: e["test"])
        self.validate(data)
        s = known_causes.summary(data, self.root)
        self.assertEqual((s["known"], s["four_state_blocked_by_pinned_library"]), (3, 1))
        self.assertEqual(s["kirimasim_targets"], {"measurable": 3,
                                                  "blocked_by_pinned_library": 2,
                                                  "not_yet_classified": 0})
        entry = next(e for e in data["causes"] if e["test"] == "u06/test_fourstate")
        entry["kind"] = "runtime"
        self.rejects(data, "kind static is for a four-state test")
        entry.update(kind="static", cause="unassigned", evidence={}, note=None)
        self.rejects(data, "a static entry has the cause library or interpretation")
        data = copy.deepcopy(self.data)
        data["status"] = "complete"
        data["causes"][1]["kind"] = "static"
        self.rejects(data, "kind static is for a four-state test")

    def test_a_changed_input_needs_a_new_diagnosis(self):
        data = copy.deepcopy(self.data)
        data["status"] = "complete"
        path = self.root / "tests/u05/test_runtime.sv"
        path.write_text(path.read_text() + "// changed\n")
        self.rejects(data, "inputs changed after the diagnosis")

    def test_library_evidence_must_be_in_the_pinned_library(self):
        data = copy.deepcopy(self.data)
        data["status"] = "complete"
        data["causes"][1]["evidence"]["library"][0]["text"] = "class missing;"
        self.rejects(data, "does not contain")
        data["causes"][1]["evidence"]["library"][0] = {"file": "src/base/none.svh", "text": "x"}
        self.rejects(data, "not a file of the pinned library")
        data = copy.deepcopy(self.data)
        data["status"] = "complete"
        data["causes"][1]["evidence"]["clauses"] = ["9.9"]
        self.rejects(data, "is not an IEEE 1800.2-2020 clause")

    def test_an_interpretation_has_exactly_two_readings(self):
        data = copy.deepcopy(self.data)
        data["status"] = "complete"
        data["causes"][1]["cause"] = "interpretation"
        data["causes"][1]["evidence"] = {"clauses": ["5.2"], "readings": [text()],
                                         "basis": "ambiguity"}
        self.rejects(data, "the test's reading and one other")
        data["causes"][1]["evidence"]["readings"].append(text())
        self.validate(data)

    def test_an_interpretation_names_the_basis_of_its_readings(self):
        data = copy.deepcopy(self.data)
        data["status"] = "complete"
        data["causes"][1]["cause"] = "interpretation"
        data["causes"][1]["evidence"] = {"clauses": ["5.2"], "readings": [text(), text()]}
        self.rejects(data, "expected fields basis, clauses, readings")
        data["causes"][1]["evidence"]["basis"] = "misprint"
        self.rejects(data, "basis must be one of printed, printed-by-library, ambiguity")
        for basis in known_causes.BASES:
            data["causes"][1]["evidence"]["basis"] = basis
            self.validate(data)
        s = known_causes.summary(data, self.root)
        self.assertEqual(s["interpretation_by_basis"],
                         {"printed": 0, "printed-by-library": 0, "ambiguity": 1})

    def test_simulator_evidence_names_a_used_reproducer(self):
        data = copy.deepcopy(self.data)
        data["status"] = "complete"
        data["causes"][0]["evidence"]["reproducer"] = "other"
        self.rejects(data, "reproducer 'other' is not defined")
        data = copy.deepcopy(self.data)
        data["status"] = "complete"
        data["reproducers"]["spare-repro"] = copy.deepcopy(data["reproducers"]["fixture-repro"])
        data["reproducers"]["spare-repro"]["source"] = ["module spare_repro;", "endmodule"]
        self.rejects(data, "reproducers not used by any entry: spare-repro")

    def test_a_verilator_match_names_a_reproducer_of_a_library_blocked_runtime_entry(self):
        data = copy.deepcopy(self.data)
        data["status"] = "complete"
        data["reproducers"]["match-repro"] = copy.deepcopy(data["reproducers"]["fixture-repro"])
        data["reproducers"]["match-repro"]["source"] = ["module match_repro;", "endmodule"]
        self.rejects(data, "reproducers not used by any entry: match-repro")
        data["causes"][1]["verilator_match"] = "match-repro"
        self.validate(data)
        data["causes"][1]["cause"] = "interpretation"
        data["causes"][1]["evidence"] = {"clauses": ["5.2"], "readings": [text(), text()],
                                         "basis": "ambiguity"}
        self.validate(data)
        data["causes"][1]["verilator_match"] = "other"
        self.rejects(data, "reproducer 'other' is not defined")
        data = copy.deepcopy(self.data)
        data["status"] = "complete"
        data["causes"][0]["verilator_match"] = "fixture-repro"
        self.rejects(data, "only a runtime entry with the cause library or interpretation")
        data = copy.deepcopy(self.data)
        data["status"] = "complete"
        data["causes"][1].update(cause="unassigned", evidence={}, note=None,
                                 verilator_match="fixture-repro")
        data["status"] = "partial"
        self.rejects(data, "only a runtime entry with the cause library or interpretation")

    def test_a_reproducer_is_one_module_without_uvm(self):
        for source, message in ((["module other;", "endmodule"], "one module named"),
                                (["import uvm_pkg::*;", "module fixture_repro;", "endmodule"],
                                 "must not use UVM")):
            data = copy.deepcopy(self.data)
            data["status"] = "complete"
            data["reproducers"]["fixture-repro"]["source"] = source
            self.rejects(data, message)
        data = copy.deepcopy(self.data)
        data["reproducers"]["fixture-repro"]["verilator"] = "rejects"
        self.rejects(data, "must be different values")

    def test_a_rejecting_reproducer_must_name_its_stage_and_diagnostic(self):
        reproducers = self.data["reproducers"]
        entry = reproducers["fixture-repro"]
        entry.update(conforming="accepts", verilator="rejects")
        self.rejects(self.data, "rejection")
        entry["rejection"] = {"stage": "run", "diagnostic": "["}
        self.rejects(self.data, "invalid rejection diagnostic")
        entry["rejection"]["diagnostic"] = "%Fatal: expected mismatch"
        self.data["status"] = "complete"
        self.validate(self.data)

    def test_reproducing_a_runtime_difference_requires_the_right_stage_and_fatal(self):
        entry = self.data["reproducers"]["fixture-repro"]
        entry.update(conforming="accepts", verilator="rejects",
                     rejection={"stage": "run", "diagnostic": "%Fatal: expected mismatch"})
        passed = subprocess.CompletedProcess([], 0, "", "")
        failed = subprocess.CompletedProcess([], 1, "", "%Fatal: expected mismatch")
        crashed = subprocess.CompletedProcess([], -9, "", "%Fatal: expected mismatch")
        other = subprocess.CompletedProcess([], 1, "", "compiler toolchain unavailable")
        for returned, expected in (([passed, failed], []), ([failed], ["fixture-repro"]),
                                   ([other], ["fixture-repro"]), ([passed, crashed], ["fixture-repro"]),
                                   ([passed, other], ["fixture-repro"])):
            with (self.subTest(returned=returned),
                  mock.patch.object(known_causes.subprocess, "run", side_effect=returned),
                  contextlib.redirect_stdout(io.StringIO())):
                self.assertEqual(known_causes.reproduce(self.data, "verilator"), expected)

    def test_a_reproducer_requires_an_explicit_matching_compiler_segfault(self):
        entry = self.data["reproducers"]["fixture-repro"]
        rejection = {"stage": "run", "diagnostic": "^%Error: expected internal error$",
                     "segfault_diagnostic": "^%Error: expected internal fault$"}
        entry.update(conforming="accepts", verilator="rejects", rejection=rejection)
        self.data["status"] = "complete"
        self.rejects(self.data, "segfault diagnostic requires the build stage")
        rejection["stage"] = "build"
        self.validate(self.data)
        for code, diagnostic, matches in (
            (1, "%Error: expected internal error", True),
            (139, "%Error: expected internal fault", True),
            (-known_causes.SIGSEGV, "%Error: expected internal fault", True),
            (1, "%Error: expected internal fault", False),
            (139, "%Error: expected internal error", False),
            (139, "%Error: unrelated compiler failure", False),
            (137, "%Error: expected internal fault", False),
        ):
            outcome = subprocess.CompletedProcess([], code, "", diagnostic)
            with (self.subTest(code=code, diagnostic=diagnostic),
                  mock.patch.object(known_causes.subprocess, "run", return_value=outcome),
                  contextlib.redirect_stdout(io.StringIO())):
                self.assertEqual(known_causes.reproduce(self.data, "verilator"),
                                 [] if matches else ["fixture-repro"])
        del rejection["segfault_diagnostic"]
        outcome = subprocess.CompletedProcess([], 139, "", "%Error: expected internal error")
        with (mock.patch.object(known_causes.subprocess, "run", return_value=outcome),
              contextlib.redirect_stdout(io.StringIO())):
            self.assertEqual(known_causes.reproduce(self.data, "verilator"), ["fixture-repro"])

    def test_conditions_follow_the_test_header(self):
        data = copy.deepcopy(self.data)
        data["status"] = "complete"
        del data["causes"][2]["condition"]
        self.rejects(data, "condition must be hdl")
        data = copy.deepcopy(self.data)
        data["status"] = "complete"
        data["causes"][1].update(cause="condition", evidence={})
        self.rejects(data, "the test selects no DPI condition|only a test that selects")

    def test_kinds_follow_should_fail_because(self):
        data = copy.deepcopy(self.data)
        data["status"] = "complete"
        data["causes"][1]["kind"] = "accepted-illegal"
        self.rejects(data, "does not fit :should_fail_because:")
        data = copy.deepcopy(self.data)
        data["status"] = "complete"
        data["causes"][0]["kind"] = "runtime"
        self.rejects(data, "does not fit :should_fail_because:")

    def test_controls_must_be_tagged_tests(self):
        data = copy.deepcopy(self.data)
        data["status"] = "complete"
        data["causes"][1]["evidence"]["controls"] = ["u05/test_tagged"]
        self.validate(data)
        data["causes"][1]["evidence"]["controls"] = ["u05/test_illegal"]
        self.rejects(data, "is not recorded with verilator@5.054")

    def test_human_review_needs_a_reviewer_and_date(self):
        data = copy.deepcopy(self.data)
        data["status"] = "complete"
        data["causes"][1]["review"] = {"status": "human", "reviewer": None, "reviewed_at": None}
        self.rejects(data, "identified reviewer")
        data["causes"][1]["review"] = {"status": "human", "reviewer": "fixture",
                                       "reviewed_at": "2026-11-09"}
        self.validate(data)

    def test_results_must_match_the_entries(self):
        data = copy.deepcopy(self.data)
        data["status"] = "complete"
        self.validate(data)
        records = {e["test"]: {"status": "known", "inputs_sha256": e["inputs_sha256"],
                               "reason": reason}
                   for e, reason in zip(data["causes"],
                                        ("the design was accepted, but it is illegal",
                                         "seed 1: output differs: line 1 is 'a', expected 'b'",
                                         "build failed: linker command failed"))}
        records["u05/test_tagged"] = {"status": "pass", "inputs_sha256": "0" * 64}
        path = self.root / "results.json"

        def write(tests):
            path.write_text(json.dumps({"simulator": "verilator", "name": "Verilator",
                                        "version": "Verilator 5.054", "tests": tests}))
        write(records)
        self.assertEqual(known_causes.check_results(data, path), 3)
        static = copy.deepcopy(data)
        static["causes"].append(self.entry("u06/test_fourstate", "static", "library",
                                           data["causes"][1]["evidence"]))
        self.assertEqual(known_causes.check_results(static, path), 3)
        changed = copy.deepcopy(records)
        changed["u05/test_runtime"]["reason"] = "build failed: x"
        write(changed)
        with self.assertRaisesRegex(known_causes.CauseError, "not a runtime difference"):
            known_causes.check_results(data, path)
        changed = copy.deepcopy(records)
        changed["u06/test_hdl"]["status"] = "pass"
        write(changed)
        with self.assertRaisesRegex(known_causes.CauseError, "1 entries that are not known"):
            known_causes.check_results(data, path)
        matched = copy.deepcopy(data)
        matched["causes"][1]["verilator_match"] = "fixture-repro"
        self.validate(matched)
        write(records)
        with self.assertRaisesRegex(known_causes.CauseError, "1 known records without an entry"):
            known_causes.check_results(matched, path)
        passed = copy.deepcopy(records)
        passed["u05/test_runtime"] = {"status": "pass",
                                      "inputs_sha256": records["u05/test_runtime"]["inputs_sha256"]}
        write(passed)
        self.assertEqual(known_causes.check_results(matched, path), 3)
        passed["u05/test_runtime"]["inputs_sha256"] = "0" * 64
        write(passed)
        with self.assertRaisesRegex(known_causes.CauseError, "measured with other inputs"):
            known_causes.check_results(matched, path)
        del passed["u05/test_runtime"]
        write(passed)
        with self.assertRaisesRegex(known_causes.CauseError, "records a Verilator match, but the "
                                                             "record is missing"):
            known_causes.check_results(matched, path)

    def test_summary_separates_the_kirimasim_targets(self):
        data = copy.deepcopy(self.data)
        data["causes"].append(self.entry("u05/test_tagged", "runtime", "unassigned", {}))
        s = known_causes.summary(data, self.root)
        self.assertEqual((s["tests"], s["verilator_tagged"], s["known"],
                          s["four_state_without_verilator_record"]), (5, 1, 4, 1))
        self.assertEqual(s["kirimasim_targets"], {"measurable": 3,
                                                  "blocked_by_pinned_library": 1,
                                                  "not_yet_classified": 1})
        self.assertEqual(s["with_condition"], 1)
        self.assertEqual(s["verilator_match"], 0)
        data["causes"][1]["verilator_match"] = "fixture-repro"
        self.assertEqual(known_causes.summary(data, self.root)["verilator_match"], 1)

    def test_candidates_list_interpretation_then_library_then_simulator(self):
        data = copy.deepcopy(self.data)
        data["causes"][2].update(cause="interpretation",
                                 evidence={"clauses": ["5.1"], "readings": [text(), text()],
                                           "basis": "printed"})
        rows = known_causes.candidates(data)
        self.assertEqual([r["basis"] for r in rows], ["printed", None, None])
        self.assertEqual([(r["test"], r["cause"]) for r in rows],
                         [("u06/test_hdl", "interpretation"), ("u05/test_runtime", "library"),
                          ("u05/test_illegal", "simulator")])
        data["causes"][1]["review"] = {"status": "human", "reviewer": "fixture",
                                       "reviewed_at": "2026-11-09"}
        self.assertEqual(len(known_causes.candidates(data)), 2)


if __name__ == "__main__":
    unittest.main()
