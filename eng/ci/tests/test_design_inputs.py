"""Real Design Git commits test exact pins and the complete source/API/task map."""
from pathlib import Path
import copy
import importlib.util
import json
import shutil
import subprocess
import tempfile
import unittest


SOURCE = Path(__file__).resolve().parents[3]
SPEC = importlib.util.spec_from_file_location("design_input_checks", SOURCE / "eng/ci/design_inputs.py")
checks = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(checks)


class DesignInputBindings(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="mxc-design-input-test-")
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / "plan"
        self.design = Path(self.temp.name) / "design"
        self.root.mkdir()
        self.design.mkdir()
        (self.root / "schemas").mkdir()
        shutil.copy2(SOURCE / checks.SCHEMA, self.root / checks.SCHEMA)
        self.git("init", "-q", "-b", "mxc")
        self.git("config", "user.name", "Design CI fixture")
        self.git("config", "user.email", "fixture@example.invalid")
        self.git("config", "commit.gpgsign", "false")
        self.upstream = "a" * 40  # Synthetic source identity; never fetched or presented as real evidence.
        self.sources = [checks.FILES[role][0] for role in ("source_api", "source_schema", "native_abi")]
        for path in self.sources:
            self.write(self.design, path, {"upstream": {"commit": self.upstream},
                                         "entries": [{"id": "source-fixture", "kind": "fixture"}]})
        self.symbol = {
            "id": "Fixture", "implementation_tasks": ["MXC-API"], "test_families": ["mxc-api"],
            "origin": "upstream_mapped", "origin_rationale": "Synthetic fixture mapping only.",
            "source_ids": [{"manifest": path, "id": "source-fixture"} for path in self.sources],
        }
        self.write(self.design, checks.FILES["public_api"][0], {
            "schema_version": 1, "implementation_authorized": False, "upstream_commit": self.upstream,
            "symbols": [self.symbol],
        })
        self.write(self.design, checks.FILES["coverage_links"][0], {
            "schema_version": 1, "implementation_authorized": False, "upstream_commit": self.upstream,
            "public_api": checks.FILES["public_api"][0],
            "sources": [{"manifest": path, "count": 1} for path in self.sources],
            "entries": [{"source_manifest": path, "source_id": "source-fixture", "disposition": "public_api",
                         "java_symbols": ["Fixture"], "implementation_tasks": ["MXC-API"],
                         "test_families": ["mxc-api"], "rationale": "Synthetic mapping, not product behavior."}
                        for path in self.sources],
        })
        self.write(self.design, checks.FILES["contracts"][0], {
            "schema_version": 1, "implementation_authorized": False,
            "contracts": [{"id": "MXC-C01", "version": 1,
                           "spec_path": "docs/mxc/contracts/MXC-C01-fixture.md"}],
        })
        pin = self.commit()
        self.graph = {
            "schema_version": "1.0.0", "direction": "Korda-Mxc-01", "task_prefix": "MXC-",
            "implementation_authorized": False,
            "design": {"repository": "IzuLoom/Korda-Design", "branch": "mxc", "state": "integrated",
                       "commit": pin, "contracts": ["MXC-C01"]},
            "nodes": [{"id": task, "title": "Fixture", "status": "planned_candidate", "track": "primary",
                       "owner_role": "fixture", "start_dependencies": [], "acceptance_dependencies": [],
                       "contracts": ["MXC-C01"], "packet": f"docs/mxc/tasks/{task}.md",
                       "write_scopes": [], "validation": ["fixture"]} for task in ("MXC-API", "MXC-FOUNDATION")],
        }
        self.write(self.root, checks.GRAPH, self.graph)

    def git(self, *args):
        return subprocess.check_output(["git", "-C", str(self.design), *args],
                                       stderr=subprocess.PIPE, text=True).strip()

    def write(self, root, path, value):
        file = root / path
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text(json.dumps(value, indent=2) + "\n")

    def commit(self):
        self.git("add", "-A")
        self.git("commit", "-qm", "Design input fixture")
        return self.git("rev-parse", "HEAD")

    def mutate(self, role, operation, *, commit=True):
        path = checks.FILES[role][0]
        data = checks.read(self.design / path)
        operation(data)
        self.write(self.design, path, data)
        if commit:
            self.graph["design"]["commit"] = self.commit()
            self.write(self.root, checks.GRAPH, self.graph)

    def binding(self):
        return checks.build_binding(self.root, self.design, "mxc")

    def test_complete_exact_mapping_and_local_binding(self):
        data = self.binding()
        self.write(self.root, checks.BINDING, data)
        self.assertEqual(checks.validate_local(self.root), data)
        api = next(row for row in data["tasks"] if row["task_id"] == "MXC-API")
        self.assertEqual(api["coverage_entries"], 3)
        self.assertEqual(api["public_symbols"], ["Fixture"])
        self.assertEqual(data["contract_inputs"], [{"id": "MXC-C01", "revision": 1,
                                                  "spec_path": "docs/mxc/contracts/MXC-C01-fixture.md"}])

    def test_contract_revision_comes_from_the_pinned_design_commit(self):
        before = self.binding()
        self.mutate("contracts", lambda data: data["contracts"][0].update(version=2), commit=False)
        self.assertEqual(self.binding(), before)
        self.graph["design"]["commit"] = self.commit()
        self.write(self.root, checks.GRAPH, self.graph)
        after = self.binding()
        self.assertEqual(after["contract_inputs"][0]["revision"], 2)
        self.assertNotEqual(after["files"], before["files"])

    def test_missing_or_misidentified_contract_inputs_are_rejected(self):
        self.mutate("contracts", lambda data: data["contracts"][0].pop("version"))
        with self.assertRaisesRegex(ValueError, "contract revision"):
            self.binding()
        self.mutate("contracts", lambda data: data["contracts"][0].update(
            version=1, spec_path="docs/mxc/contracts/MXC-C02-wrong-contract.md"))
        with self.assertRaisesRegex(ValueError, "specification path"):
            self.binding()

    def test_working_tree_changes_do_not_change_pinned_git_inputs(self):
        before = self.binding()
        self.mutate("public_api", lambda data: data.update(symbols=[]), commit=False)
        self.assertEqual(self.binding(), before)

    def test_unmerged_design_task_commit_is_rejected(self):
        self.git("checkout", "-qb", "task/unmerged")
        self.mutate("public_api", lambda data: data.update(note="Unmerged fixture"))
        with self.assertRaisesRegex(ValueError, "not reachable"):
            self.binding()

    def test_missing_coverage_row_is_rejected(self):
        self.mutate("coverage_links", lambda data: data["entries"].pop())
        with self.assertRaisesRegex(ValueError, "Unmapped source"):
            self.binding()

    def test_duplicate_source_coverage_row_is_rejected(self):
        self.mutate("coverage_links", lambda data: data["entries"].append(copy.deepcopy(data["entries"][0])))
        with self.assertRaisesRegex(ValueError, "Duplicate source coverage"):
            self.binding()

    def test_unknown_public_symbol_is_rejected(self):
        self.mutate("coverage_links", lambda data: data["entries"][0].update(java_symbols=["Imaginary"]))
        with self.assertRaisesRegex(ValueError, "unknown reference"):
            self.binding()

    def test_public_api_disposition_requires_exact_symbol(self):
        self.mutate("coverage_links", lambda data: data["entries"][0].update(java_symbols=[]))
        with self.assertRaisesRegex(ValueError, "empty references"):
            self.binding()

    def test_unknown_task_and_test_family_are_rejected(self):
        for field, value in (("implementation_tasks", "MXC-NOT-A-TASK"), ("test_families", "mxc-not-a-gate")):
            with self.subTest(field=field):
                self.mutate("coverage_links", lambda data: data["entries"][0].update({field: [value]}))
                with self.assertRaisesRegex(ValueError, "unknown reference"):
                    self.binding()
                self.mutate("coverage_links", lambda data: data["entries"][0].update({field: ["MXC-API" if field == "implementation_tasks" else "mxc-api"]}))

    def test_product_implementation_claim_is_rejected(self):
        self.mutate("coverage_links", lambda data: data["entries"][0].update(disposition="implemented"))
        with self.assertRaisesRegex(ValueError, "implementation-claim"):
            self.binding()

    def test_source_count_mismatch_is_rejected(self):
        self.mutate("coverage_links", lambda data: data["sources"][0].update(count=99))
        with self.assertRaisesRegex(ValueError, "source counts"):
            self.binding()

    def test_source_baseline_mismatch_is_rejected(self):
        self.mutate("source_schema", lambda data: data["upstream"].update(commit="b" * 40))
        with self.assertRaisesRegex(ValueError, "upstream pin mismatch"):
            self.binding()

    def test_symbol_source_origin_must_be_linked_back_from_coverage(self):
        self.mutate("coverage_links", lambda data: data["entries"][0].update(
            disposition="binding_only", java_symbols=[]))
        with self.assertRaisesRegex(ValueError, "reciprocal"):
            self.binding()

    def test_coverage_link_must_be_declared_in_symbol_origin(self):
        self.mutate("public_api", lambda data: data["symbols"][0]["source_ids"].pop())
        with self.assertRaisesRegex(ValueError, "reciprocal"):
            self.binding()

    def test_sdk_owned_symbol_has_explicit_task_and_rationale_without_fake_source(self):
        helper = dict(self.symbol, id="SdkOwned", origin="sdk_owned", source_ids=[],
                      origin_rationale="Added by the synthetic Java design contract.")
        self.mutate("public_api", lambda data: data["symbols"].append(helper))
        api = next(row for row in self.binding()["tasks"] if row["task_id"] == "MXC-API")
        self.assertEqual(api["public_symbols"], ["Fixture", "SdkOwned"])

    def test_missing_symbol_owner_or_invented_source_is_rejected(self):
        self.mutate("public_api", lambda data: data["symbols"][0].update(implementation_tasks=[]))
        with self.assertRaisesRegex(ValueError, "empty references"):
            self.binding()
        self.mutate("public_api", lambda data: data["symbols"][0].update(
            implementation_tasks=["MXC-API"], source_ids=[{"manifest": self.sources[0], "id": "missing"}]))
        with self.assertRaisesRegex(ValueError, "nonexistent source origin"):
            self.binding()

    def test_integrated_plan_cannot_lose_its_binding(self):
        with self.assertRaisesRegex(ValueError, "requires docs/mxc/design-inputs"):
            checks.validate_local(self.root)

    def test_foundation_has_no_false_integrated_claim(self):
        self.graph["design"]["state"] = "foundation_only"
        self.write(self.root, checks.GRAPH, self.graph)
        self.assertIsNone(checks.validate_local(self.root))

    def test_local_binding_pin_and_task_set_must_match_graph(self):
        data = self.binding()
        data["design"]["commit"] = "c" * 40
        self.write(self.root, checks.BINDING, data)
        with self.assertRaisesRegex(ValueError, "pin does not match"):
            checks.validate_local(self.root)
        data = self.binding()
        data["tasks"].pop()
        self.write(self.root, checks.BINDING, data)
        with self.assertRaisesRegex(ValueError, "all current graph"):
            checks.validate_local(self.root)

    def test_local_binding_source_counts_are_cross_checked(self):
        data = self.binding()
        next(row for row in data["files"] if row["role"] == "coverage_links")["entry_count"] = 9
        self.write(self.root, checks.BINDING, data)
        with self.assertRaisesRegex(ValueError, "link count"):
            checks.validate_local(self.root)

    def test_input_schema_is_validated_even_before_catalogs_exist(self):
        from jsonschema.exceptions import SchemaError
        self.graph["design"]["state"] = "foundation_only"
        self.write(self.root, checks.GRAPH, self.graph)
        schema = checks.read(self.root / checks.SCHEMA)
        schema["type"] = "invalid-json-schema-type"
        self.write(self.root, checks.SCHEMA, schema)
        with self.assertRaises(SchemaError):
            checks.validate_local(self.root)


if __name__ == "__main__":
    unittest.main()
