#!/usr/bin/env python3
"""Validate exact Design inputs and source/API/task coverage without network IO.

Ordinary document CI validates the maintained local binding. The integrator uses
--design-root for the stronger check against objects at the exact pinned commit.
--write creates the reviewed Plan input index from those same immutable objects.
No source checkout, native build, generated binding or experiment is copied here.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys


GRAPH = "docs/mxc/implementation-graph.json"
BINDING = "docs/mxc/design-inputs.json"
SCHEMA = "schemas/design-inputs-v1.schema.json"
FILES = {
    "public_api": ("docs/mxc/api/public-api.json", "symbols"),
    "coverage_links": ("docs/mxc/api/coverage-links.json", "entries"),
    "source_api": ("docs/mxc/manifests/api-coverage.json", "entries"),
    "source_schema": ("docs/mxc/manifests/schema-coverage.json", "entries"),
    "native_abi": ("docs/mxc/manifests/native-abi.json", "entries"),
    "contracts": ("docs/mxc/contracts/index.json", "contracts"),
}
DISPOSITIONS = {
    "public_api", "binding_only", "unsupported_linux", "excluded_platform",
    "compatibility_only", "language_specific",
}


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def read(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def gate(task: str) -> str:
    return "mxc-" + task.removeprefix("MXC-").lower()


def validate_local(root: Path) -> dict | None:
    """Cheap current-tree validation; it deliberately does not fetch Design."""
    from jsonschema import Draft202012Validator
    graph = read(root / GRAPH)
    schema = read(root / SCHEMA)
    Draft202012Validator.check_schema(schema)
    path = root / BINDING
    if not path.is_file():
        require(graph["design"]["state"] != "integrated",
                "Integrated Design pin requires docs/mxc/design-inputs.json")
        print("Design inputs: foundation state; no integrated coverage claim")
        return None
    data = read(path)
    errors = sorted(Draft202012Validator(schema).iter_errors(data), key=lambda e: str(e.absolute_path))
    require(not errors, f"Design inputs schema: {errors[0].message if errors else ''}")
    expected_design = {key: graph["design"][key] for key in ("repository", "branch", "commit")}
    require(data["design"] == expected_design, "Design input pin does not match the task graph")
    require(graph["design"]["state"] == "integrated", "A Design input binding requires integrated state")
    files = data["files"]
    by_role = {row["role"]: row for row in files}
    require(len(by_role) == len(files) and set(by_role) == set(FILES), "Missing or duplicate Design input role")
    for role, (expected_path, _) in FILES.items():
        require(by_role[role]["path"] == expected_path, f"Wrong Design path for {role}")
    contracts = data["contract_inputs"]
    ids = [item["id"] for item in contracts]
    require(len(ids) == len(set(ids)) and set(ids) == set(graph["design"]["contracts"]),
            "Design contract input IDs must match the graph exactly")
    require(len(contracts) == by_role["contracts"]["entry_count"], "Design contract input count differs from its source")
    for item in contracts:
        require(item["spec_path"].startswith("docs/mxc/contracts/" + item["id"] + "-"),
                f"{item['id']}: Design contract input path must identify the same contract")
    source_count = sum(by_role[role]["entry_count"] for role in ("source_api", "source_schema", "native_abi"))
    require(by_role["coverage_links"]["entry_count"] == source_count,
            "Coverage link count must equal all source API, Schema and ABI entries")
    tasks = {node["id"] for node in graph["nodes"]}
    bindings = data["tasks"]
    names = [row["task_id"] for row in bindings]
    require(len(names) == len(set(names)) and set(names) == tasks,
            "Design input task bindings must match all current graph task IDs exactly")
    known_gates = {gate(task) for task in tasks}
    for row in bindings:
        require(set(row["test_families"]) <= known_gates, f"{row['task_id']}: unknown product test family")
    print(f"Design inputs: fixed pin and {len(tasks)} task bindings valid; cross-repository verification is separate")
    return data


def git_bytes(design_root: Path, *args: str) -> bytes:
    return subprocess.check_output(["git", "-C", str(design_root), *args], stderr=subprocess.PIPE)


def unique_ids(rows: list[dict], label: str) -> set[str]:
    ids = [row.get("id") for row in rows]
    require(all(isinstance(value, str) and value for value in ids), f"{label}: missing string ID")
    require(len(ids) == len(set(ids)), f"{label}: duplicate ID")
    return set(ids)


def refs(value: object, known: set[str], context: str, *, nonempty: bool = True) -> list[str]:
    require(isinstance(value, list) and all(isinstance(x, str) for x in value), f"{context}: expected string list")
    require(not nonempty or bool(value), f"{context}: empty references")
    require(len(value) == len(set(value)), f"{context}: duplicate references")
    require(set(value) <= known, f"{context}: unknown reference {sorted(set(value) - known)[:3]}")
    return value


def build_binding(root: Path, design_root: Path, integration_ref: str = "origin/mxc") -> dict:
    """Read immutable Git objects and verify the complete cross-language mapping."""
    graph = read(root / GRAPH)
    design = graph["design"]
    pin = design["commit"]
    require(re.fullmatch(r"[0-9a-f]{40}", pin) is not None, "Design pin must be a full lowercase SHA")
    require(design["repository"] == "IzuLoom/Korda-Design" and design["branch"] == "mxc",
            "Unexpected Design repository or integration branch")
    require(graph["implementation_authorized"] is False, "Product implementation must remain unauthorized")
    require(design["state"] == "integrated", "Deep Design input verification requires integrated state")
    ancestry = subprocess.run(["git", "-C", str(design_root), "merge-base", "--is-ancestor", pin, integration_ref],
                              stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    require(ancestry.returncode == 0, f"Pinned Design commit is not reachable from {integration_ref}")
    documents, descriptions = {}, []
    for role, (path, collection) in FILES.items():
        content = git_bytes(design_root, "show", f"{pin}:{path}")
        data = json.loads(content)
        require(isinstance(data.get(collection), list), f"{path}: missing {collection} array")
        documents[role] = data
        descriptions.append({"role": role, "path": path, "sha256": hashlib.sha256(content).hexdigest(),
                             "entry_count": len(data[collection])})

    catalog = documents["public_api"]
    links = documents["coverage_links"]
    require(catalog.get("implementation_authorized") is False and links.get("implementation_authorized") is False,
            "Design API and coverage cannot authorize implementation")
    upstream = catalog.get("upstream_commit")
    require(isinstance(upstream, str) and re.fullmatch(r"[0-9a-f]{40}", upstream) is not None,
            "Public API requires a full upstream SHA")
    require(links.get("upstream_commit") == upstream, "Coverage and API upstream pins differ")
    require(links.get("public_api") == FILES["public_api"][0], "Coverage points at another public API catalog")
    symbols = unique_ids(catalog["symbols"], "Public API")
    contract_ids = unique_ids(documents["contracts"]["contracts"], "Contracts")
    require(set(design["contracts"]) == contract_ids, "Plan contract inputs must match pinned Design exactly")
    contract_inputs = []
    for item in documents["contracts"]["contracts"]:
        version, path = item.get("version"), item.get("spec_path")
        require(type(version) is int and version > 0, f"{item['id']}: invalid Design contract revision")
        require(isinstance(path, str) and re.fullmatch(
            re.escape("docs/mxc/contracts/" + item["id"] + "-") + r"[a-z0-9-]+\.md", path) is not None,
            f"{item['id']}: invalid Design contract specification path")
        contract_inputs.append({"id": item["id"], "revision": version, "spec_path": path})
    tasks = {node["id"] for node in graph["nodes"]}
    known_gates = {gate(task) for task in tasks}
    aggregates = {task: {"symbols": set(), "families": set(), "coverage_entries": 0} for task in tasks}

    source_declarations = []
    for symbol in catalog["symbols"]:
        name = symbol["id"]
        owners = refs(symbol.get("implementation_tasks"), tasks, f"{name}.implementation_tasks")
        families = refs(symbol.get("test_families"), known_gates, f"{name}.test_families")
        require(symbol.get("origin") in ("upstream_mapped", "sdk_owned"), f"{name}: unknown symbol origin")
        require(isinstance(symbol.get("origin_rationale"), str) and symbol["origin_rationale"].strip(),
                f"{name}: missing symbol origin rationale")
        source_ids = symbol.get("source_ids")
        require(isinstance(source_ids, list), f"{name}: source_ids must be explicit")
        require(symbol["origin"] != "upstream_mapped" or bool(source_ids), f"{name}: upstream symbol needs a source ID")
        declared_keys = []
        for source in source_ids:
            require(isinstance(source, dict), f"{name}: invalid source reference")
            declared_keys.append((source.get("manifest"), source.get("id")))
        require(len(declared_keys) == len(set(declared_keys)), f"{name}: duplicate source reference")
        source_declarations.extend((name, key) for key in declared_keys)
        for owner in owners:
            aggregates[owner]["symbols"].add(name)
            aggregates[owner]["families"].update(families)

    expected, source_counts = set(), {}
    for role in ("source_api", "source_schema", "native_abi"):
        path = FILES[role][0]
        data = documents[role]
        require(data.get("upstream", {}).get("commit") == upstream, f"{path}: upstream pin mismatch")
        names = unique_ids(data["entries"], path)
        expected.update((path, name) for name in names)
        source_counts[path] = len(names)
    for name, key in source_declarations:
        require(key in expected, f"{name}: nonexistent source origin {key}")
    declared = links.get("sources")
    require(isinstance(declared, list), "Coverage lacks its source declaration")
    declared_counts = {item.get("manifest"): item.get("count") for item in declared}
    require(len(declared_counts) == len(declared) and declared_counts == source_counts,
            "Coverage source counts/paths do not match pinned manifests")
    seen = set()
    coverage_pairs = set()
    for row in links["entries"]:
        key = (row.get("source_manifest"), row.get("source_id"))
        require(key in expected, f"Unknown source coverage key {key}")
        require(key not in seen, f"Duplicate source coverage key {key}")
        seen.add(key)
        disposition = row.get("disposition")
        require(disposition in DISPOSITIONS, f"{key}: unknown or implementation-claim disposition")
        require(isinstance(row.get("rationale"), str) and row["rationale"].strip(), f"{key}: missing disposition rationale")
        mapped = refs(row.get("java_symbols"), symbols, f"{key}.java_symbols", nonempty=disposition == "public_api")
        coverage_pairs.update((symbol, key) for symbol in mapped)
        owners = refs(row.get("implementation_tasks"), tasks, f"{key}.implementation_tasks")
        families = refs(row.get("test_families"), known_gates, f"{key}.test_families")
        for owner in owners:
            aggregates[owner]["symbols"].update(mapped)
            aggregates[owner]["families"].update(families)
            aggregates[owner]["coverage_entries"] += 1
    require(seen == expected, f"Unmapped source coverage entries: {sorted(expected - seen)[:5]}")
    require(set(source_declarations) == coverage_pairs,
            "Public symbol source origins and source coverage links must be reciprocal")

    return {
        "schema_version": 1, "implementation_authorized": False,
        "design": {key: design[key] for key in ("repository", "branch", "commit")},
        "upstream_commit": upstream, "files": descriptions,
        "contract_inputs": sorted(contract_inputs, key=lambda item: item["id"]),
        "tasks": [{"task_id": task, "public_symbols": sorted(aggregates[task]["symbols"]),
                   "coverage_entries": aggregates[task]["coverage_entries"],
                   "test_families": sorted(aggregates[task]["families"])} for task in sorted(tasks)],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--design-root", required=True, type=Path)
    parser.add_argument("--integration-ref", default="origin/mxc",
                        help="Verified Design integration ref; tests may use their real local mxc fixture")
    parser.add_argument("--write", action="store_true", help="Write the validated Plan binding from pinned Git objects")
    args = parser.parse_args()
    root = Path(subprocess.check_output(["git", "rev-parse", "--show-toplevel"], text=True).strip())
    expected = build_binding(root, args.design_root, args.integration_ref)
    if args.write:
        (root / BINDING).write_text(json.dumps(expected, indent=2) + "\n", encoding="utf-8")
    actual = validate_local(root)
    require(actual == expected, "Maintained Design input hashes, counts or task mappings differ from pinned Git objects")
    print(f"Pinned Design coverage verified: {len(expected['tasks'])} tasks; exact source, Java symbol and gate references")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (ValueError, OSError, KeyError, TypeError, subprocess.CalledProcessError) as error:
        print(f"Design input check failed: {error}", file=sys.stderr)
        raise SystemExit(1)
