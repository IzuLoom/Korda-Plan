"""Route a real Git change and exercise negative H1 cases in isolated trees."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

from jsonschema import ValidationError

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "eng/ci"))
import libraries as lib


class Libraries(unittest.TestCase):
    def setUp(self):
        area = tempfile.TemporaryDirectory()
        self.addCleanup(area.cleanup)
        self.base = Path(area.name).resolve()
        for path in ("eng/ci", lib.AREA, "schemas", "ledger/libraries"):
            if (ROOT / path).is_dir():
                shutil.copytree(ROOT / path, self.base / path, ignore=shutil.ignore_patterns("__pycache__"))
        self.index = self.base / lib.AREA / (lib.KIND + ".json")
        self.data = lib.validate(self.base)
        self.rows = lib.by_id(self.data["nodes"])

    def reject(self):
        self.index.write_text(json.dumps(self.data))
        with self.assertRaises((ValueError, ValidationError)):
            lib.validate(self.base)

    def test_unknown_and_cycle(self):
        with self.assertRaises(ValueError):
            lib.waves({"a": ["missing"]})
        self.rows["workspace"]["acceptPublic"] = ["execution-api"]
        self.reject()

    def test_no_hidden_native_exemption(self):
        self.rows["workspace"]["profile"] = "ai-jvm"
        self.reject()

    def test_authority(self):
        self.data["implementationAuthorized"] = True
        self.reject()

    def test_duplicate(self):
        self.data["nodes"].append(self.rows["workspace"])
        self.reject()

    def test_deleted_and_changed(self):
        page = self.base / lib.AREA / "device.md"
        page.write_text(page.read_text() + "\nChanged\n")
        with self.assertRaises(ValueError):
            lib.validate(self.base)
        page.unlink()
        with self.assertRaises(ValueError):
            lib.validate(self.base)

    def test_real_git_rename(self):
        def git(*args):
            return subprocess.check_output(["git", *args], cwd=self.base, text=True)

        git("init", "-q", "-b", "next")
        git("config", "user.name", "Test")
        git("config", "user.email", "ci@example.invalid")
        git("config", "commit.gpgsign", "false")
        git("add", ".")
        git("commit", "-qm", "original")
        git("mv", "docs/libraries/workspace.md", "docs/libraries/moved.md")
        git("commit", "-qm", "rename")
        command = [sys.executable, "eng/ci/run.py", "--event", "pull_request", "--base", "HEAD^"]
        plan = subprocess.check_output(command + ["--list", "--json"], cwd=self.base, text=True)
        self.assertEqual(json.loads(plan)["checks"], ["library-graph"])
        failed = subprocess.run(command, cwd=self.base, capture_output=True, text=True)
        self.assertNotEqual(failed.returncode, 0)
        self.assertIn("unclassified or missing", failed.stderr)

    def test_lost_gate_and_owner(self):
        row = self.rows["sandbox"]
        row["acceptPublic"] = []
        self.reject()
        row["acceptPublic"] = ["workspace"]
        row["owner"] = "modules/workspace/"
        self.reject()

    def test_immutable_pin(self):
        self.data["designPin"] = "a1" * 20
        self.reject()

    def test_parallel_frontier(self):
        ready = lib.dispatch(self.data, {"mxc", "workspace"}, False)
        for key in ("execution-api", "sandbox", "mcp-core"):
            self.assertEqual(ready[key]["compileMissing"], [])
        self.assertIn("sandbox-mxc", ready["execution-sandbox"]["acceptMissing"])
        self.assertNotIn("documents-api", ready)
        self.assertNotIn("mxc", ready)

    def test_examples(self):
        with self.assertRaises(ValueError):
            lib.strict_samples('```json\n{"x":1,"x":2}\n```', "fixture")
        with self.assertRaises(ValueError):
            lib.strict_samples("| a | b |\n| - | - |\n| one | two | three |", "fixture")

    def test_signature_path(self):
        self.rows["workspace"]["api"]["path"] = "docs/api/sandbox.md"
        self.reject()

    def test_handoff_cannot_point_at_another_inventory(self):
        self.data["apiIndexSha256"] = "ab" * 32
        self.reject()

    def test_minimal_task_prints_only_its_own_targets(self):
        command = [sys.executable, "eng/ci/libraries.py", "--task", "execution-sandbox",
                   "--public", "mxc,workspace,sandbox,execution-api"]
        result = json.loads(subprocess.check_output(command, cwd=self.base, text=True))
        self.assertEqual(result["availability"], {"compileMissing": [], "acceptMissing": ["sandbox-mxc"]})
        self.assertIn(":execution-sandbox:nativeTest", result["gradleSelectors"])
        self.assertIn(result["designPin"], result["apiUrl"])

    def test_unmapped_or_renamed_owner_after_hash_update(self):
        file = self.base / lib.AREA / "workspace.md"
        src = file.read_text()
        binding = next(line for line in src.splitlines() if line.startswith("| DEC-workspace "))
        for bad in ("", binding.replace("TargetRef", "OtherRef"), binding + "\n" + binding,
                    binding.replace("DEC-workspace", "DEC-device-contracts"),
                    binding.replace("WS-A", "WS-MISSING99"),
                    binding.replace("src/", "../src/"), binding.rsplit("|", 2)[0] + "|  |"):
            self.assertNotEqual(bad, binding)
            file.write_text(src.replace(binding, bad))
            self.data["inputs"]["workspace"]["packetSha256"] = lib.digest(file.read_bytes())
            self.reject()

    def test_member_work_items(self):
        raw = (b"public final class example.A {\npublic example.A();\ndescriptor: ()V\n"
               b"public int x();\ndescriptor: ()I\npublic int x(int);\ndescriptor: (I)I\n}\n"
               b"public final class example.A$B {\npublic int y();\ndescriptor: ()I\n}\n")
        node = {"id": "a", "owner": "modules/a/",
                "api": {"abiSha256": lib.digest(raw), "descriptors": 4}}
        got = lib.member_items(node, {"A": [1]}, raw)
        self.assertEqual([row["member"] for row in got], ["<init>", "x", "x", "y"])
        self.assertEqual(got[0]["source"], got[3]["source"])
        self.assertNotEqual(got[1]["descriptor"], got[2]["descriptor"])
        self.assertEqual(got[3]["owner"], "example.A$B")
        with self.assertRaises(ValueError):
            lib.member_items(node, {"A": [1]}, raw + b" ")
        with self.assertRaises(ValueError):
            lib.member_items(node, {"B": [1]}, raw)
        node["api"]["descriptors"] = 3
        with self.assertRaises(ValueError):
            lib.member_items(node, {"A": [1]}, raw)

    def test_java_only_members(self):
        command = [sys.executable, "eng/ci/libraries.py", "--members", str(self.base), "--task", "bom"]
        proc = subprocess.run(command, cwd=self.base, text=True, capture_output=True)
        self.assertNotEqual(0, proc.returncode)
        self.assertIn("requires a Java artifact", proc.stderr)

    def test_transitive_and_acceptance_only(self):
        direct = set(self.rows["execution-device"]["acceptPublic"])
        self.assertEqual(lib.dispatch(self.data, direct, False)["execution-device"],
                         {"compileMissing": [], "acceptMissing": ["mxc", "sandbox"]})
        complete = direct | {"mxc", "sandbox"}
        self.assertEqual(lib.dispatch(self.data, complete, False)["execution-device"]["acceptMissing"], [])
        self.assertEqual(lib.dispatch(self.data, complete - {"workspace"}, False)["execution-device"],
                         {"compileMissing": ["workspace"], "acceptMissing": ["workspace"]})
        self.assertEqual(lib.inputs(self.rows, self.rows["release-gradle-plugin"], "startPublic"),
                         {"release-verification"})
        self.assertEqual(lib.inputs(self.rows, self.rows["sandbox-mxc"], "startPublic"),
                         {"workspace", "sandbox", "mxc"})
        # A host's own acceptance gate is not part of the consumer closure.
        self.rows["sandbox-mxc"]["acceptPublic"].append("skills")
        self.assertNotIn("skills", lib.inputs(self.rows, self.rows["execution-device"], "acceptPublic"))

    def test_rehearsal(self):
        docs = {k: (self.base / lib.AREA / (k + ".md")).read_text() for k in self.data["inputs"]}
        cases = lib.assignments(self.rows, docs)
        for optional, size in [(False, 26), (True, 35)]:
            suites = lib.supplemental(self.rows, docs)
            report = lib.rehearse(self.data, optional, cases, suites)
            self.assertEqual(report["evidenceControls"], 516 if optional else 396)
            self.assertEqual(report["missingInputControls"], 74 if optional else 62)
            self.assertEqual(report["publicConsumerCount"], 8 if optional else 7)
            self.assertEqual([sorted(r["publicConsumers"]) for r in report["rounds"]],
                             [[], [], (["knowledge"] if optional else []) + ["local", "promotion"],
                              ["isolated"], ["model", "remote", "tools"], ["job"]])
            self.assertEqual(sum(len(row["cases"]) for r in report["rounds"]
                                 for row in r["hypotheticalReadback"]), 593 if optional else 447)
            self.assertEqual(report["count"], size)
            self.assertFalse(report["productExecuted"] or report["releaseAuthorized"])
            self.assertEqual(len(report["rounds"]), 6)
            self.assertGreater(report["missingInputControls"], 0)
            groups = report["rounds"]
            self.assertIn("execution-device", groups[2]["start"])
            self.assertIn("execution-device", groups[3]["awaitHosts"])
            self.assertIn("execution-device", [r["id"] for r in groups[4]["hypotheticalReadback"]])
            all_ids = [r["id"] for g in groups for r in g["hypotheticalReadback"]]
            self.assertEqual(len(set(all_ids)), size)
            self.assertEqual("bom" in all_ids, optional)
        cases["workspace"] = {}
        with self.assertRaises(ValueError):
            lib.rehearse(self.data, True, cases, suites)

    def test_reject_duplicate_inputs(self):
        for value in ("workspace,workspace", "workspace,", ",mxc", " mxc"):
            with self.assertRaises(ValueError):
                lib.public_ids(value)

    def test_suite_ownership(self):
        docs = {k: (self.base / lib.AREA / (k + ".md")).read_text() for k in self.data["inputs"]}
        suites = lib.supplemental(self.rows, docs)
        mapping = lib.assignments(self.rows, docs)
        self.assertEqual(set(lib.candidate_cases("release-gradle-plugin", mapping, suites)),
                         {"R16", "R17", "R18", "R19", "R20", "R30", "R31", "R32", "R33", "R38"})
        self.assertNotIn("MX04", lib.candidate_cases("mcp-client", mapping, suites))
        self.assertIn("MX04", suites["mcp-client"]["public"])
        for key, src, dest in [("qualification", "| RUN-mcp-core", "| RUN-mcp-client"),
                               ("qualification", "| public | MB02", "| candidate | MB02"),
                               ("qualification", "R19, R20, R33", "R19, R20"),
                               ("search", "S-P3", "S-INVALID")]:
            broken = dict(docs)
            broken[key] = broken[key].replace(src, dest)
            with self.subTest(key=key, src=src):
                with self.assertRaises(ValueError):
                    lib.supplemental(self.rows, broken)
        suites["workspace"]["candidate"]["MB03"] = {}
        with self.assertRaises(ValueError):
            lib.candidate_cases("workspace", mapping, suites)

    def test_evidence_priority(self):
        expected = {"a", "b"}
        a = ("a", "PASS", "C")
        b = ("b", "PASS", "C")
        self.assertEqual(lib.verdict(expected, [a, b], "C", "CLEAN", "C"), "SIMULATED")
        self.assertEqual(lib.verdict(expected, [b, b], "C", "CLEAN", "C"), "FAIL")
        self.assertEqual(lib.verdict(expected, [a], "C", "FAILED", None), "FAIL")
        self.assertEqual(lib.verdict(expected, [a], "C", "PENDING", None), "INCOMPLETE")
        self.assertEqual(lib.verdict(expected, [a, b], "C", "CLEAN", "D"), "FAIL")
        with self.assertRaises(ValueError):
            lib.exercise_gate(["a", "a"], "case")

    def test_future_unassigned_cases(self):
        for label in ("| WS-Z | New lease check |", "1. **US-T12 · Missing.**", "* **MX06, omitted.**"):
            with self.subTest(label=label):
                with self.assertRaisesRegex(ValueError, "unassigned scenario"):
                    lib.check_scenarios({"fixture": label}, {}, {})

    def test_full_roster_binding(self):
        listing = self.base / "sample.abi"
        raw = b"public final class example.A {\npublic int x();\ndescriptor: ()I\n}\n"
        listing.write_bytes(raw)
        node = {"id": "sample", "owner": "sample/", "api": {"abiSha256": lib.digest(raw), "descriptors": 1}}
        cases = {"A": [{"caseLines": {"R01": {}, "R02": {}}}]}
        before = lib.member_roster(node, cases, self.base)
        self.assertEqual((before["members"], before["memberCasePairs"]), (1, 2))
        cases["A"][0]["caseLines"].pop("R01")
        self.assertNotEqual(before["bindingSha256"], lib.member_roster(node, cases, self.base)["bindingSha256"])
        cases["A"][0]["caseLines"].clear()
        with self.assertRaisesRegex(ValueError, "empty member"):
            lib.member_roster(node, cases, self.base)
        listing.write_bytes(raw + b" ")
        with self.assertRaisesRegex(ValueError, "changed ABI"):
            lib.member_roster(node, cases, self.base)
