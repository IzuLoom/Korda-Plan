"""Real-Git integration tests adapted from the pinned IzuSharp Plan workflow."""
from __future__ import annotations
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
SOURCE = Path(__file__).resolve().parents[3]
MXC_GRAPH = "docs/mxc/implementation-graph.json"
MXC_SCHEMA = "schemas/independent-graph-v1.schema.json"
MXC_CHECKS = ["mxc-graph-schema", "mxc-task-links", "mxc-version-bindings"]
ALL_CHECKS = ["ci-self-test", "library-graph", *MXC_CHECKS]

class DocumentCI(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="plan-ci-test-")
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / "repository"
        self.root.mkdir()
        (self.root / ".gitignore").write_text("__pycache__/\n*.py[cod]\n.self-test-ran\n")
        shutil.copytree(SOURCE / "schemas", self.root / "schemas")
        shutil.copytree(SOURCE / "docs/libraries", self.root / "docs/libraries")
        self.write("eng/ci/libraries.py", (SOURCE / "eng/ci/libraries.py").read_text())
        shutil.copytree(SOURCE / "ledger/libraries", self.root / "ledger/libraries")
        # A small independent fixture isolates routing tests from live task count
        # and in-progress authoring. This pin is synthetic; CI does not fetch it.
        independent = {
            "schema_version": "1.0.0", "direction": "Korda-Mxc-01", "task_prefix": "MXC-",
            "implementation_authorized": False,
            "design": {"repository": "IzuLoom/Korda-Design", "commit": "1" * 40,
                       "branch": "mxc", "state": "foundation_only",
                       "contracts": [f"MXC-C{i:02}" for i in range(1, 7)]},
            "nodes": [],
        }
        for task, dependencies in (("MXC-FOUNDATION", []), ("MXC-TYPES", ["MXC-FOUNDATION"])):
            packet = f"docs/mxc/tasks/{task}.md"
            independent["nodes"].append({
                "id": task, "title": task + " fixture", "status": "planned_candidate",
                "track": "primary", "owner_role": "fixture-owner",
                "start_dependencies": dependencies, "acceptance_dependencies": dependencies,
                "contracts": ["MXC-C01"], "packet": packet,
                "write_scopes": ["modules/fixture/**"], "validation": ["Native consumer fixture"],
            })
            self.write(packet, f"# {task}: Fixture\n\nStatus: planned_candidate.\n")
        self.write(MXC_GRAPH, json.dumps(independent, indent=2) + "\n")
        (self.root / "eng/ci/tests").mkdir(parents=True)
        for filename in ("run.py", "registry.py", "checks.py", "design_inputs.py", "requirements.txt"):
            shutil.copy2(SOURCE / "eng/ci" / filename, self.root / "eng/ci" / filename)
        # A fixture self-test writes a sentinel, avoiding recursive test discovery.
        (self.root / "eng/ci/tests/test_fixture.py").write_text(
            "import unittest\nfrom pathlib import Path\n"
            "class Fixture(unittest.TestCase):\n"
            " def test_run(self): Path('.self-test-ran').write_text('ok')\n")
        self.git("init", "-q", "-b", "mxc")
        self.git("config", "user.name", "CI fixture")
        self.git("config", "user.email", "fixture@example.invalid")
        self.git("config", "commit.gpgsign", "false")
        self.base = self.commit("valid current graph fixture")


    def git(self, *args):
        return subprocess.check_output(["git", "-C", str(self.root), *args], text=True,
                                       stderr=subprocess.PIPE).strip()


    def commit(self, message):
        self.git("add", "-A")
        self.git("commit", "-q", "-m", message)
        return self.git("rev-parse", "HEAD")


    def write(self, path, text):
        target = self.root / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text)


    def mutate(self, filename, operation):
        path = self.root / filename
        value = json.loads(path.read_text())
        operation(value)
        path.write_text(json.dumps(value, indent=2) + "\n")


    def command(self, *args, expected=0, env=None):
        environment = os.environ.copy()
        for name in ("GITHUB_EVENT_NAME", "GITHUB_EVENT_PATH", "GITHUB_STEP_SUMMARY"):
            environment.pop(name, None)
        if env:
            environment.update(env)
        result = subprocess.run([sys.executable, "eng/ci/run.py", *args], cwd=self.root,
                                text=True, capture_output=True, env=environment, timeout=30)
        self.assertEqual(result.returncode, expected, result.stdout + result.stderr)
        return result


    def selected(self, event="pull_request", base=None, head="HEAD"):
        result = self.command("--event", event, "--base", base or self.base,
                              "--head", head, "--list", "--json")
        return json.loads(result.stdout)


    def execute(self, expected=0, event="pull_request", base=None, extra=()):
        return self.command("--event", event, "--base", base or self.base,
                            "--head", "HEAD", *extra, expected=expected)


    def event(self, kind, before, after, branch="mxc"):
        payload = {"before": before, "after": after, "ref": "refs/heads/" + branch} if kind == "push" else {
            "pull_request": {"base": {"sha": before, "ref": branch}, "head": {"sha": after}}}
        path = Path(self.temp.name) / "event.json"
        path.write_text(json.dumps(payload))
        return {"GITHUB_EVENT_NAME": kind, "GITHUB_EVENT_PATH": str(path)}


    def integrated_fixture(self):
        """An explicit synthetic binding tests packet routing in real Git commits."""
        graph = json.loads((self.root / MXC_GRAPH).read_text())
        graph["design"]["state"] = "integrated"
        graph["nodes"][1]["acceptance_dependencies"].append("MXC-CI")
        ci = dict(graph["nodes"][0], id="MXC-CI", title="CI fixture",
                  packet="docs/mxc/tasks/MXC-CI.md", start_dependencies=["MXC-FOUNDATION"])
        graph["nodes"].append(ci)
        contracts = [{"id": name, "revision": 1, "spec_path": f"docs/mxc/contracts/{name}-fixture.md"}
                     for name in graph["design"]["contracts"]]
        file_counts = (("public_api", "docs/mxc/api/public-api.json", 1),
                       ("coverage_links", "docs/mxc/api/coverage-links.json", 3),
                       ("source_api", "docs/mxc/manifests/api-coverage.json", 1),
                       ("source_schema", "docs/mxc/manifests/schema-coverage.json", 1),
                       ("native_abi", "docs/mxc/manifests/native-abi.json", 1),
                       ("contracts", "docs/mxc/contracts/index.json", len(contracts)))
        binding = {
            "schema_version": 1, "implementation_authorized": False,
            "design": {key: graph["design"][key] for key in ("repository", "branch", "commit")},
            "upstream_commit": "a" * 40, "contract_inputs": contracts,
            "files": [{"role": role, "path": path, "sha256": "0" * 64, "entry_count": count}
                      for role, path, count in file_counts],
            "tasks": [{"task_id": node["id"], "public_symbols": [], "coverage_entries": 0,
                       "test_families": []} for node in graph["nodes"]],
        }
        prefix = "https://github.com/IzuLoom/Korda-Design/blob/" + graph["design"]["commit"] + "/"
        for node in graph["nodes"]:
            declarations = "\n".join(
                f"- [{name} revision 1: Fixture]({prefix}docs/mxc/contracts/{name}-fixture.md)."
                for name in node["contracts"])
            dependencies = lambda key: ", ".join(f"`{name}`" for name in node[key]) or "None"
            self.write(node["packet"], f"# {node['id']}: Fixture\n\n"
                       "Status: `planned_candidate`; `implementation_authorized: false`.\n\n"
                       f"## Inputs\n\nRead Design commit `{graph['design']['commit']}`, the\n"
                       f"[complete public declaration catalog]({prefix}docs/mxc/api/public-api.json)\n\n"
                       f"{declarations}\n\n## Dependencies\n\n"
                       f"**Start dependencies:** {dependencies('start_dependencies')}.\n"
                       f"**Acceptance dependencies:** {dependencies('acceptance_dependencies')}.\n")
        self.write(MXC_GRAPH, json.dumps(graph, indent=2) + "\n")
        self.write("docs/mxc/design-inputs.json", json.dumps(binding, indent=2) + "\n")
        self.base = self.commit("integrated synthetic packet inputs")


    def test_integrated_packet_only_change_checks_inputs_without_network(self):
        self.integrated_fixture()
        with (self.root / "docs/mxc/tasks/MXC-TYPES.md").open("a") as stream:
            stream.write("\nClarified maintained task instructions.\n")
        self.commit("packet prose refinement")
        self.assertEqual(self.selected()["checks"], ["mxc-task-links"])
        self.execute(extra=("--install-dependencies",))


    def test_integrated_packet_stale_or_missing_design_pin_is_rejected(self):
        self.integrated_fixture()
        packet = self.root / "docs/mxc/tasks/MXC-TYPES.md"
        original = packet.read_text()
        for text in (original.replace("Read Design commit `" + "1" * 40, "Read Design commit `" + "2" * 40),
                     original.replace("Read Design commit", "Missing authoritative input")):
            with self.subTest(text=text[:80]):
                self.git("reset", "--hard", self.base)
                packet.write_text(text)
                self.commit("invalid packet Design pin")
                self.assertIn("packet Design commit", self.execute(expected=1).stderr)


    def test_integrated_packet_design_links_cannot_follow_a_branch(self):
        self.integrated_fixture()
        packet = self.root / "docs/mxc/tasks/MXC-TYPES.md"
        packet.write_text(packet.read_text().replace("/blob/" + "1" * 40 + "/", "/blob/mxc/"))
        self.commit("moving Design link")
        self.assertIn("every packet Design link", self.execute(expected=1).stderr)


    def test_integrated_packet_contract_revision_and_path_are_exact(self):
        self.integrated_fixture()
        packet = self.root / "docs/mxc/tasks/MXC-TYPES.md"
        original = packet.read_text()
        for text in (original.replace("MXC-C01 revision 1", "MXC-C01 revision 2"),
                     original.replace("MXC-C01-fixture.md", "MXC-C01-wrong.md")):
            with self.subTest(text=text[-100:]):
                self.git("reset", "--hard", self.base)
                packet.write_text(text)
                self.commit("contract input drift")
                self.assertIn("contract revision/link", self.execute(expected=1).stderr)


    def test_integrated_packet_missing_or_extra_contract_is_rejected(self):
        self.integrated_fixture()
        packet = self.root / "docs/mxc/tasks/MXC-TYPES.md"
        original = packet.read_text()
        for text in (original.replace("- [MXC-C01 revision", "Removed [MXC-C01 revision"),
                     original.replace("MXC-C01", "MXC-C02")):
            with self.subTest(text=text[-100:]):
                self.git("reset", "--hard", self.base)
                packet.write_text(text)
                self.commit("packet contract membership drift")
                self.assertIn("contract references", self.execute(expected=1).stderr)


    def test_integrated_packet_both_dependency_declarations_match_graph(self):
        self.integrated_fixture()
        packet = self.root / "docs/mxc/tasks/MXC-TYPES.md"
        original = packet.read_text()
        for label, before, after in (
            ("start_dependencies", "**Start dependencies:** `MXC-FOUNDATION`.", "**Start dependencies:** None."),
            ("acceptance_dependencies", "**Acceptance dependencies:** `MXC-FOUNDATION`, `MXC-CI`.",
             "**Acceptance dependencies:** `MXC-FOUNDATION`."),
            ("start_dependencies", "**Start dependencies:** `MXC-FOUNDATION`.",
             "**Start dependencies:** `MXC-FOUNDATION`, `MXC-FOUNDATION`."),
        ):
            with self.subTest(label=label, after=after):
                self.git("reset", "--hard", self.base)
                packet.write_text(original.replace(before, after))
                self.commit("packet dependency drift")
                self.assertIn(label, self.execute(expected=1).stderr)


    def test_integrated_packet_cannot_claim_product_authorization(self):
        self.integrated_fixture()
        packet = self.root / "docs/mxc/tasks/MXC-TYPES.md"
        packet.write_text(packet.read_text().replace("implementation_authorized: false", "implementation_authorized: true"))
        self.commit("unauthorized packet claim")
        self.assertIn("packet status and implementation authority", self.execute(expected=1).stderr)


    def test_integrated_common_runner_has_an_explicit_acceptance_dependency(self):
        self.integrated_fixture()
        self.mutate(MXC_GRAPH, lambda data: data["nodes"][1]["acceptance_dependencies"].remove("MXC-CI"))
        self.commit("remove required CI acceptance input")
        self.assertIn("common-runner acceptance requires MXC-CI", self.execute(expected=1).stderr)


    def test_integrated_binding_revision_change_revalidates_packet_consumers(self):
        self.integrated_fixture()
        self.mutate("docs/mxc/design-inputs.json", lambda data: data["contract_inputs"][0].update(revision=2))
        self.commit("change bound contract revision without packets")
        self.assertEqual(self.selected()["checks"], ["mxc-task-links", "mxc-version-bindings"])
        self.assertIn("contract revision/link", self.execute(expected=1).stderr)


    def test_plain_directory_article_selects_zero_and_installs_nothing(self):
        self.write("docs/new-article.md", "# Ordinary documentation\n")
        self.commit("ordinary article")
        self.assertEqual(self.selected()["checks"], [])
        result = self.execute(extra=("--install-dependencies",))
        self.assertIn("Completed 0 checks", result.stdout)


    def test_plain_rename_and_delete_select_zero(self):
        self.write("docs/old.md", "# Plain\n")
        base = self.commit("article")
        self.git("mv", "docs/old.md", "docs/new.md")
        self.commit("rename article")
        self.assertEqual(self.selected(base=base)["checks"], [])
        base = self.git("rev-parse", "HEAD")
        (self.root / "docs/new.md").unlink()
        self.commit("delete article")
        self.assertEqual(self.selected(base=base)["checks"], [])


    def test_rename_unknown_destination_fails(self):
        self.write("docs/article.md", "# Plain\n")
        base = self.commit("article")
        self.git("mv", "docs/article.md", "unregistered.json")
        self.commit("unknown structured destination")
        self.assertIn("Unregistered path", self.execute(expected=1, base=base).stderr)


    def test_unknown_unicode_tab_and_newline_paths_fail(self):
        # Build real Git trees without materializing POSIX-only names on Windows.
        git = ["git", "-C", str(self.root)]
        base_entries = subprocess.check_output([*git, "ls-tree", "-z", self.base])
        blob = self.git("rev-parse", f"{self.base}:.gitignore")
        for basename in ("数据.json", "tab\tname.json", "line\nname.json"):
            with self.subTest(basename=basename):
                entry = f"100644 blob {blob}\t{basename}\0".encode("utf-8")
                directory = subprocess.check_output([*git, "mktree", "-z"], input=entry).strip()
                entries = base_entries + b"040000 tree " + directory + b"\tunregistered\0"
                tree = subprocess.check_output([*git, "mktree", "-z"], input=entries).decode("ascii").strip()
                head = self.git("commit-tree", tree, "-p", self.base, "-m", "unregistered path")
                self.git("update-ref", "HEAD", head)
                self.assertIn(f"Unregistered path unregistered/{basename}", self.execute(expected=1).stderr)


    def test_divergent_pr_excludes_target_only_changes(self):
        self.git("checkout", "-q", "-b", "feature")
        self.write("docs/feature.md", "# Feature\n")
        head = self.commit("feature prose")
        self.git("checkout", "-q", "mxc")
        self.mutate("docs/mxc/implementation-graph.json", lambda value: value["nodes"][0].update(title="Target-only change"))
        target = self.commit("target graph")
        self.git("checkout", "-q", "feature")
        self.assertEqual(self.selected(base=target, head=head)["checks"], [])
        result = self.command(env=self.event("pull_request", target, head))
        self.assertIn("Completed 0 checks", result.stdout)


    def test_merge_to_mxc_uses_actual_push_before_after(self):
        self.git("checkout", "-q", "-b", "feature")
        self.mutate("docs/mxc/implementation-graph.json", lambda value: value["nodes"][0].update(title="Feature graph"))
        self.commit("structured change")
        self.write("docs/last.md", "# Last feature commit is prose\n")
        self.commit("prose followup")
        self.git("checkout", "-q", "mxc")
        before = self.git("rev-parse", "HEAD")
        self.git("merge", "-q", "--no-ff", "feature", "-m", "Merge feature")
        head = self.git("rev-parse", "HEAD")
        self.assertEqual(self.selected(event="push", base=before)["checks"], MXC_CHECKS)
        result = self.command(env=self.event("push", before, head))
        self.assertIn("PASS mxc-graph-schema", result.stdout)
        self.assertIn("PASS mxc-task-links", result.stdout)


    def test_multi_commit_push_not_just_last_commit(self):
        self.mutate("docs/mxc/implementation-graph.json", lambda value: value["nodes"][0].update(title="First pushed commit"))
        self.commit("graph")
        self.write("docs/last.md", "# Last commit\n")
        self.commit("prose")
        self.assertEqual(self.selected(event="push")["checks"], MXC_CHECKS)


    def test_first_push_compares_empty_tree(self):
        result = self.command("--list", "--json", env=self.event("push", "0" * 40, self.base))
        self.assertEqual(json.loads(result.stdout)["checks"], ALL_CHECKS)


    def test_shallow_event_fetches_merge_base_from_local_origin(self):
        self.git("checkout", "-q", "-b", "feature")
        self.write("docs/feature.md", "# Feature\n")
        head = self.commit("feature")
        self.git("checkout", "-q", "mxc")
        self.write("docs/target.md", "# Target\n")
        target = self.commit("target")
        self.git("config", "uploadpack.allowFilter", "true")
        origin = self.root
        clone = Path(self.temp.name) / "shallow"
        subprocess.run(["git", "clone", "-q", "--filter=blob:none", "--depth=1", "--branch", "feature",
                        origin.as_uri(), str(clone)], check=True, capture_output=True)
        self.root = clone
        self.assertEqual(self.git("rev-parse", "--is-shallow-repository"), "true")
        result = self.command(env=self.event("pull_request", target, head))
        self.assertIn("Completed 0 checks", result.stdout)
        # A missing before commit in a shallow clone also works for push events.
        result = self.command("--list", "--json", env=self.event("push", self.base, head))
        self.assertEqual(json.loads(result.stdout)["checks"], [])


    def test_checkout_mismatch_fails_before_checkers(self):
        self.write("docs/new.md", "# New\n")
        head = self.commit("new")
        self.assertIn("checked-out HEAD", self.command("--event", "push", "--base", self.base,
                      "--head", self.base, expected=1).stderr)
        self.assertIn("Checkout HEAD", self.command(env=self.event("push", self.base, self.base), expected=1).stderr)
        self.assertNotEqual(head, self.base)

    def test_branch_events_accept_any_base_or_push_branch(self):
        path = "docs/prose.md"
        self.write(path, "# Changed prose\n")
        head = self.commit("change prose")
        for branch in ("main", "feature/docs"):
            for kind in ("pull_request", "push"):
                with self.subTest(branch=branch, kind=kind):
                    env = self.event(kind, self.base, head, branch)
                    result = self.command("--list", "--json", env=env)
                    self.assertEqual(json.loads(result.stdout)["changed_paths"], [path])

    def test_tag_push_is_rejected(self):
        env = self.event("push", self.base, self.base)
        path = Path(env["GITHUB_EVENT_PATH"])
        payload = json.loads(path.read_text())
        payload["ref"] = "refs/tags/v1"
        path.write_text(json.dumps(payload))
        self.assertIn("Expected a branch push", self.command(env=env, expected=1).stderr)

    def test_branch_deletion_is_rejected(self):
        env = self.event("push", self.base, "0" * 40)
        self.assertIn("Deleting a branch", self.command(env=env, expected=1).stderr)

    def test_dependency_registration_change_revalidates_existing_users(self):
        path = self.root / "eng/ci/registry.py"
        text = path.read_text().replace(
            'Registration((graph.packet_directory + "/*.md",), (packets_type,)),',
            '# Task packet routing removed by this change.')
        path.write_text(text)
        (self.root / "docs/mxc/tasks/MXC-TYPES.md").unlink()
        self.commit("remove routing and a referenced packet together")
        self.assertIn("mxc-task-links", self.selected()["checks"])
        self.assertIn("task packet", self.execute(expected=1).stderr)

    def test_missing_schema_is_rejected_by_its_surviving_graph(self):
        (self.root / MXC_SCHEMA).unlink()
        self.commit("delete current graph schema")
        self.assertEqual(self.selected()["checks"], MXC_CHECKS)
        self.assertIn("No such file", self.execute(expected=1).stderr)


    def test_ci_edit_revalidates_current_content_and_runs_self_test(self):
        for filename in ("eng/ci/registry.py", "eng/ci/run.py"):
            with (self.root / filename).open("a") as stream:
                stream.write("\n# CI maintenance\n")
        self.commit("CI changes")
        self.assertEqual(self.selected()["checks"], ALL_CHECKS)
        self.execute()
        self.assertEqual((self.root / ".self-test-ran").read_text(), "ok")


    def test_new_type_and_check_need_no_dispatcher_or_yaml_change(self):
        path = self.root / "eng/ci/registry.py"
        with path.open("a") as stream:
            stream.write('\nCHECKS["example"] = Check(("python3", "-c", "print(123)"))\n'
                         'TYPES["example"] = DocumentType(("example",))\n'
                         'REGISTRATIONS += (Registration(("examples/*.json",), ("example",)),)\n')
        base = self.commit("register a new type")
        self.write("examples/item.json", "{}\n")
        self.commit("new type document")
        self.assertEqual(self.selected(base=base)["checks"], ["example"])
        self.assertIn("PASS example", self.execute(base=base).stdout)


    def test_independent_prose_selects_zero(self):
        self.write("docs/mxc/notes.md", "# Maintained research conclusion\n")
        self.commit("independent prose")
        self.assertEqual(self.selected()["checks"], [])
        self.assertIn("Completed 0 checks", self.execute(extra=("--install-dependencies",)).stdout)


    def test_independent_graph_selects_only_its_schema_and_links(self):
        self.mutate(MXC_GRAPH, lambda value: value["nodes"][0].update(title="Clarified foundation"))
        self.commit("independent graph")
        self.assertEqual(self.selected()["checks"], MXC_CHECKS)
        result = self.execute()
        for check in MXC_CHECKS:
            self.assertEqual(result.stdout.count("PASS " + check), 1)
        self.assertNotIn("PASS graph-schema", result.stdout)
        self.assertNotIn("PASS task-links", result.stdout)


    def test_independent_packet_selects_only_its_links(self):
        self.write("docs/mxc/tasks/MXC-TYPES.md", "# MXC-TYPES — Updated packet\n")
        self.commit("independent packet")
        self.assertEqual(self.selected()["checks"], ["mxc-task-links"])
        self.execute()


    def test_independent_schema_revalidates_only_its_users(self):
        self.mutate(MXC_SCHEMA, lambda value: value["required"].append("new_required_field"))
        self.commit("independent schema requirement")
        self.assertEqual(self.selected()["checks"], MXC_CHECKS)
        self.assertIn("new_required_field", self.execute(expected=1).stderr)


    def test_independent_schema_is_validated_by_standard_validator(self):
        self.mutate(MXC_SCHEMA, lambda value: value.update(type="not-a-type"))
        self.commit("invalid independent schema")
        self.execute(expected=1)


    def test_independent_missing_required_field_and_invalid_pin(self):
        for operation, fragment in (
            (lambda value: value["nodes"][0].pop("owner_role"), "owner_role"),
            (lambda value: value["design"].update(commit="mxc"), "commit"),
        ):
            with self.subTest(fragment=fragment):
                self.git("reset", "--hard", self.base)
                self.mutate(MXC_GRAPH, operation)
                self.commit("invalid independent shape")
                self.assertIn(fragment, self.execute(expected=1).stderr)


    def test_independent_duplicate_id_is_rejected(self):
        self.mutate(MXC_GRAPH, lambda value: value["nodes"].append(dict(value["nodes"][0], title="Duplicate ID")))
        self.commit("duplicate independent ID")
        self.assertIn("Duplicate independent task ID", self.execute(expected=1).stderr)


    def test_independent_duplicate_dependencies_and_contracts(self):
        cases = (
            lambda value: value["nodes"][1]["start_dependencies"].append("MXC-FOUNDATION"),
            lambda value: value["nodes"][1]["acceptance_dependencies"].append("MXC-FOUNDATION"),
            lambda value: value["nodes"][1]["contracts"].append("MXC-C01"),
            lambda value: value["design"]["contracts"].append("MXC-C01"),
        )
        for operation in cases:
            with self.subTest(operation=operation):
                self.git("reset", "--hard", self.base)
                self.mutate(MXC_GRAPH, operation)
                self.commit("duplicate independent reference")
                self.assertIn("non-unique", self.execute(expected=1).stderr)


    def test_independent_missing_and_foreign_references(self):
        for reference, message in (("MXC-MISSING", "missing task"), ("R01", "foreign task reference")):
            with self.subTest(reference=reference):
                self.git("reset", "--hard", self.base)
                self.mutate(MXC_GRAPH, lambda value: value["nodes"][1].update(start_dependencies=[reference]))
                self.commit("bad independent reference")
                self.assertIn(message, self.execute(expected=1).stderr)
        self.git("reset", "--hard", self.base)
        self.mutate(MXC_GRAPH, lambda value: value["nodes"][1].update(contracts=["MXC-C99"]))
        self.commit("unknown contract")
        self.assertIn("unknown contract", self.execute(expected=1).stderr)


    def test_independent_direction_prefix_and_foreign_ids(self):
        for operation, message in (
            (lambda value: value.update(direction="Another-01"), "direction"),
            (lambda value: value.update(task_prefix="OTHER-"), "task_prefix"),
            (lambda value: value["nodes"][1].update(id="OTHER-TYPES"), "foreign task ID"),
            (lambda value: value["design"].update(contracts=["OTHER-C01"]), "foreign design contract"),
        ):
            with self.subTest(message=message):
                self.git("reset", "--hard", self.base)
                self.mutate(MXC_GRAPH, operation)
                self.commit("foreign independent direction")
                self.assertIn(message, self.execute(expected=1).stderr)


    def test_independent_union_of_start_and_acceptance_edges_is_acyclic(self):
        # TYPES already starts after FOUNDATION. Adding only the opposite
        # acceptance edge must still be detected as a scheduling cycle.
        self.mutate(MXC_GRAPH, lambda value: value["nodes"][0].update(acceptance_dependencies=["MXC-TYPES"]))
        self.commit("mixed gate cycle")
        self.assertIn("dependency cycle", self.execute(expected=1).stderr)


    def test_independent_authorization_and_status_are_not_coerced(self):
        for operation in (
            lambda value: value.update(implementation_authorized="false"),
            lambda value: value["nodes"][1].update(status="accepted"),
            lambda value: value["nodes"][1].update(status="completed"),
            lambda value: value["nodes"][1].update(status="in_progress"),
        ):
            with self.subTest(operation=operation):
                self.git("reset", "--hard", self.base)
                self.mutate(MXC_GRAPH, operation)
                self.commit("invalid authorization state")
                self.execute(expected=1)


    def test_independent_deleted_packet_invalidates_its_graph_only(self):
        (self.root / "docs/mxc/tasks/MXC-TYPES.md").unlink()
        self.commit("delete independent packet")
        self.assertEqual(self.selected()["checks"], ["mxc-task-links"])
        self.assertIn("task packet", self.execute(expected=1).stderr)


    def test_independent_packet_rename_routes_old_and_new_paths(self):
        self.git("mv", "docs/mxc/tasks/MXC-TYPES.md", "docs/mxc/archived-types.md")
        self.commit("move independent packet into prose")
        plan = self.selected()
        self.assertEqual(plan["checks"], ["mxc-task-links"])
        self.assertIn("docs/mxc/tasks/MXC-TYPES.md", plan["changed_paths"])
        self.assertIn("docs/mxc/archived-types.md", plan["changed_paths"])
        self.execute(expected=1)


    def test_independent_multi_commit_push_includes_earlier_graph_change(self):
        self.mutate(MXC_GRAPH, lambda value: value["nodes"][0].update(title="First pushed change"))
        self.commit("independent graph first")
        self.write("docs/mxc/last.md", "# Last pushed change is prose\n")
        head = self.commit("prose last")
        self.assertEqual(self.selected(event="push")["checks"], MXC_CHECKS)
        result = self.command(env=self.event("push", self.base, head))
        self.assertIn("PASS mxc-graph-schema", result.stdout)
        self.assertNotIn("PASS graph-schema", result.stdout)


    def test_independent_orphan_packet_is_rejected(self):
        self.write("docs/mxc/tasks/MXC-ORPHAN.md", "# MXC-ORPHAN: Unregistered task\n")
        self.commit("independent orphan")
        self.assertEqual(self.selected()["checks"], ["mxc-task-links"])
        self.assertIn("orphan task packet", self.execute(expected=1).stderr)


    def test_independent_node_and_packet_can_be_removed_together(self):
        self.mutate(MXC_GRAPH, lambda value: value["nodes"].pop())
        (self.root / "docs/mxc/tasks/MXC-TYPES.md").unlink()
        self.commit("remove independent leaf and packet")
        self.assertEqual(self.selected()["checks"], MXC_CHECKS)
        self.execute()


    def test_independent_registered_graph_cannot_disappear(self):
        (self.root / MXC_GRAPH).unlink()
        self.commit("remove graph without retiring registration")
        self.assertEqual(self.selected()["checks"], MXC_CHECKS)
        self.assertIn("Missing registered independent graph", self.execute(expected=1).stderr)


    def test_independent_unsafe_packet_paths_are_rejected(self):
        for packet in ("../outside.md", "/tmp/outside.md", "docs/mxc/tasks/../MXC-TYPES.md",
                       "docs/mxc/tasks/MXC-FOUNDATION.md"):
            with self.subTest(packet=packet):
                self.git("reset", "--hard", self.base)
                self.mutate(MXC_GRAPH, lambda value: value["nodes"][1].update(packet=packet))
                self.commit("unsafe packet")
                self.assertIn("unsafe task packet", self.execute(expected=1).stderr)


    def test_independent_packet_symlink_cannot_escape_repository(self):
        outside = Path(self.temp.name) / "outside.md"
        outside.write_text("# MXC-TYPES: Outside packet\n")
        packet = self.root / "docs/mxc/tasks/MXC-TYPES.md"
        packet.unlink()
        try:
            packet.symlink_to(outside)
        except OSError as exc:
            if getattr(exc, "winerror", None) != 1314:
                raise
            self.skipTest("Windows requires symbolic-link privilege for this fixture")
        self.commit("packet symlink escape")
        self.assertIn("unsafe task packet", self.execute(expected=1).stderr)


    def test_independent_packet_heading_has_exact_id(self):
        for heading in ("# MXC-TYPES-OTHER: Wrong ID", "# MXC-FOUNDATION: Wrong owner", "No heading"):
            with self.subTest(heading=heading):
                self.git("reset", "--hard", self.base)
                self.write("docs/mxc/tasks/MXC-TYPES.md", heading + "\n")
                self.commit("invalid packet heading")
                self.assertEqual(self.selected()["checks"], ["mxc-task-links"])
                self.assertIn("first heading", self.execute(expected=1).stderr)


if __name__ == "__main__":
    unittest.main()
