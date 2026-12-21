"""Exercise the registered Plan check against real temporary Git revisions."""
import json
from pathlib import Path
import subprocess
import sys
import unittest

from signalr_fixture import GRAPH, HANDOFF, PACKET, PIN, SCHEMA, records, write_plan
import test_ci


class SignalRPlan(unittest.TestCase):
    def setUp(self):
        self.f = test_ci.DocumentCI(methodName="test_ci_edit_revalidates_current_content_and_runs_self_test")
        self.f.setUp()
        self.addCleanup(self.f.doCleanups)
        write_plan(self.f)
        self.f.base = self.f.commit("SignalR graph")

    def test_one_signalr_check_for_every_input_type(self):
        for path in (GRAPH, SCHEMA, PACKET, HANDOFF, "docs/signalr/README.md",
                     "docs/signalr/reviews/review.md", "docs/signalr/acceptance/build.md"):
            with self.subTest(path=path):
                before = self.f.git("rev-parse", "HEAD")
                target = self.f.root / path
                target.write_text(target.read_text() + "\n")
                self.f.commit("change one type")
                self.assertEqual(self.f.selected(base=before)["checks"], ["signalr-plan"])
        self.assertEqual(self.f.execute(event="push").stdout.count("PASS signalr-plan"), 1)

    def test_graph_errors(self):
        for reason, mutate in (
            ("cycle", lambda g: g["nodes"][0].update(acceptance_dependencies=["SR-CORE"])),
            ("unknown dependencies", lambda g: g["nodes"][1].update(start_dependencies=["SR-WRONG"])),
            ("Duplicate task", lambda g: g["nodes"].append(g["nodes"][0])),
            ("wrong packet", lambda g: g["nodes"][0].update(packet=PACKET)),
            ("unknown contract", lambda g: g["nodes"][0].update(contracts=["SR-BAD"])),
            ("unknown acceptance", lambda g: g["nodes"][1].update(validation=["SR-Z99"])),
            ("conflicts", lambda g: g["nodes"][0].update(write_scopes=["modules/core/src/A.java"])),
            ("unsafe write scope", lambda g: g["nodes"][0].update(write_scopes=["../elsewhere"])),
            ("unsafe write scope", lambda g: g["nodes"][0].update(write_scopes=["modules/*/src/"])),
            ("Duplicate contract", lambda g: g["design"]["contracts"].append(g["design"]["contracts"][0])),
            ("contract ID or path", lambda g: g["design"]["contracts"].pop()),
            ("design.commit", lambda g: g["design"].update(commit="1234")),
            ("sha256", lambda g: g["design"]["contracts"][0].update(sha256="f" * 63)),
            ("implementation_authorized", lambda g: g.update(implementation_authorized=True)),
        ):
            with self.subTest(reason=reason):
                self.f.git("reset", "--hard", self.f.base)
                self.f.mutate(GRAPH, mutate)
                self.f.commit("graph error")
                self.assertIn(reason, self.f.execute(expected=1).stderr)

    def test_packet_handoff_and_reference_drift(self):
        for path, old, new, reason in (
            (PACKET, "# SR-CORE", "# SR-BUILD", "heading"),
            (PACKET, "Design commit `" + PIN, "Design commit `" + "2" * 40, "Design commit"),
            (PACKET, "/blob/" + PIN, "/blob/SignalR", "Design link"),
            (PACKET, "revision 1", "revision 2", "contract revisions"),
            (PACKET, "contracts/wire.md", "contracts/other.md", "contract revisions"),
            (PACKET, "Start dependencies `SR-BUILD`", "Start dependencies `none`", "Start dependencies"),
            (PACKET, "Acceptance dependencies `none`", "Acceptance dependencies `SR-BUILD`", "Acceptance dependencies"),
            (PACKET, "modules/core/src/", "modules/other/src/", "Write scopes"),
            (PACKET, "SR-B01", "SR-C99", "Validation"),
            (PACKET, "acceptance/build.md", "acceptance/runtime.md", "acceptance links"),
            (PACKET, "[SR-B01](../acceptance/build.md)", "", "acceptance links"),
            (HANDOFF, PIN, "0" * 40, "Design commit"),
            ("docs/signalr/reviews/review.md", "build.md", "missing.md", "broken link"),
            ("docs/signalr/reviews/review.md", "../acceptance/build.md", "%2Fetc/document.md", "unsafe link"),
            ("docs/signalr/acceptance/build.md", "SR-B01", "SR-B02", "unknown acceptance"),
            ("docs/signalr/acceptance/build.md", "Verify", "Verify\n## SR-B01 · Duplicate", "duplicate acceptance"),
        ):
            with self.subTest(path=path, old=old):
                self.f.git("reset", "--hard", self.f.base)
                target = self.f.root / path
                target.write_text(target.read_text().replace(old, new))
                self.f.commit("document drift")
                self.assertIn(reason, self.f.execute(expected=1).stderr)

    def test_incomplete_qualification_with_consistent_packets(self):
        """Keep graph, declarations and links consistent while weakening the verdict."""
        for change, reason in (
            ("drop mandatory case", "coverage differs"),
            ("unowned case", "coverage differs"),
            ("drop CI", "misses mandatory"),
            ("start only", "misses mandatory"),
            ("optional blocks JVM", "optional SR-NATIVE"),
            ("mandatory owner of optional case", "belongs only"),
            ("remove verdict", "Missing SR-ACCEPT"),
        ):
            with self.subTest(change=change):
                self.f.git("reset", "--hard", self.f.base)
                graph = json.loads((self.f.root / GRAPH).read_text())
                nodes = {n["id"]: n for n in graph["nodes"]}
                node = nodes["SR-ACCEPT"]
                packet = self.f.root / node["packet"]
                text = packet.read_text()
                if change == "drop mandatory case":
                    node["validation"].remove("SR-C06")
                    text = text.replace(", SR-C06", "").replace("[SR-C06](../acceptance/runtime.md)", "")
                elif change == "unowned case":
                    self.f.write("docs/signalr/acceptance/new.md", "## SR-B04 · New control\n")
                elif change in ("drop CI", "start only"):
                    node["acceptance_dependencies"].remove("SR-CI")
                    text = text.replace(", SR-CI", "")
                    if change == "start only":
                        node["start_dependencies"].append("SR-CI")
                        text = text.replace("Start dependencies `none`", "Start dependencies `SR-CI`")
                elif change == "optional blocks JVM":
                    node["start_dependencies"].append("SR-NATIVE")
                    text = text.replace("Start dependencies `none`", "Start dependencies `SR-NATIVE`")
                elif change == "mandatory owner of optional case":
                    nodes["SR-CORE"]["validation"].append("SR-S03")
                    core = self.f.root / PACKET
                    core.write_text(core.read_text().replace("Validation `SR-B01`", "Validation `SR-B01, SR-S03`")
                                    + "[SR-S03](../acceptance/spring.md)\n")
                elif change == "remove verdict":
                    graph["nodes"].remove(node)
                    packet.unlink()
                if packet.exists():
                    packet.write_text(text)
                self.f.write(GRAPH, json.dumps(graph))
                self.f.commit(change)
                self.assertIn(reason, self.f.execute(expected=1).stderr)

    def test_deleted_or_renamed_inputs(self):
        for path in (GRAPH, SCHEMA, HANDOFF, PACKET):
            with self.subTest(path=path):
                self.f.git("reset", "--hard", self.f.base)
                (self.f.root / path).unlink()
                self.f.commit("missing input")
                self.assertIn("FAIL signalr-plan", self.f.execute(expected=1).stdout)
        self.f.git("reset", "--hard", self.f.base)
        self.f.git("mv", PACKET, "docs/signalr/tasks/SR-MOVED.md")
        self.f.commit("move packet")
        self.assertIn("orphan", self.f.execute(expected=1).stderr)

    def test_immutable_design_ancestry_revision_and_hash(self):
        design = Path(self.f.temp.name) / "design"
        design.mkdir()

        def git(*args):
            return subprocess.check_output(["git", "-C", str(design), *args], text=True).strip()

        def verify(*options, expected=0):
            result = subprocess.run([sys.executable, "eng/ci/signalr.py", "--design", str(design), *options],
                                    cwd=self.f.root, text=True, capture_output=True, timeout=15)
            self.assertEqual(result.returncode, expected, result.stdout + result.stderr)
            return result

        git("init", "-q", "-b", "SignalR")
        git("config", "user.name", "Design fixture")
        git("config", "user.email", "design@example.invalid")
        git("config", "commit.gpgsign", "false")
        git("commit", "--allow-empty", "-qm", "base")
        git("update-ref", "refs/remotes/origin/SignalR", "HEAD")
        rows = records()
        for row in rows:
            path = design / row["spec_path"]
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(row["id"].encode("ascii"))
            row["status"] = "candidate"
        index = design / "docs/signalr/contracts/index.json"
        index.write_text(json.dumps(dict(schema_version=1, implementation_authorized=False, contracts=rows)))
        git("add", ".")
        git("commit", "-qm", "candidate")
        pin = git("rev-parse", "HEAD")
        write_plan(self.f, pin)
        index.write_text("{}")
        path.write_text("dirty checkout")
        verify()
        self.assertIn("ancestor", verify("--require-integrated", expected=1).stderr)
        self.f.mutate(GRAPH, lambda g: g["design"].update(state="integrated"))
        self.assertIn("ancestor", verify(expected=1).stderr)
        git("commit", "--allow-empty", "-qm", "later integration")
        git("update-ref", "refs/remotes/origin/SignalR", "HEAD")
        verify()
        verify("--require-integrated")
        self.f.mutate(GRAPH, lambda g: g["design"]["contracts"][0].update(sha256="0" * 64))
        self.assertIn("SHA-256", verify(expected=1).stderr)
        write_plan(self.f, pin)
        self.f.mutate(GRAPH, lambda g: g["design"]["contracts"][0].update(revision=2))
        for packet in (self.f.root / "docs/signalr/tasks").glob("*.md"):
            packet.write_text(packet.read_text().replace("SR-ARCH revision 1", "SR-ARCH revision 2"))
        self.assertIn("metadata mismatch", verify(expected=1).stderr)
