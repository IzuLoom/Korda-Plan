#!/usr/bin/env python3
"""Validate independent product plans; documentation checks grant no authority."""
from __future__ import annotations
import json
from pathlib import Path
import re
import sys
from registry import INDEPENDENT_GRAPHS, IndependentGraph


def packet_inputs(task: str, node: dict, design: dict, text: str,
                  contract_inputs: dict[str, dict]) -> None:
    """Keep executable task instructions consistent with their structured inputs."""
    revision = design["commit"]
    pins = re.findall(r"^Read Design commit `([0-9a-f]{40})`", text, re.MULTILINE)
    if pins != [revision]:
        raise ValueError(f"{task}: packet Design commit must match the graph pin exactly once")
    if re.findall(r"^Status: (.+)$", text, re.MULTILINE) != [
            "`planned_candidate`; `implementation_authorized: false`."]:
        raise ValueError(f"{task}: packet status and implementation authority must match the research phase")
    base = "https://github.com/IzuLoom/Korda-Design/blob/" + revision + "/"
    linked_refs = re.findall(r"https://github\.com/IzuLoom/Korda-Design/(?:blob|tree)/([^/\s)]+)", text)
    if any(ref != revision for ref in linked_refs):
        raise ValueError(f"{task}: every packet Design link must use the graph's full pin")
    public_api = base + "docs/mxc/api/public-api.json"
    if text.count("(" + public_api + ")") != 1:
        raise ValueError(f"{task}: packet needs one exact public API input link")
    inputs = re.findall(r"^## Inputs\n(.*?)(?=^## |\Z)", text, re.MULTILINE | re.DOTALL)
    if len(inputs) != 1:
        raise ValueError(f"{task}: packet must contain one Inputs section")
    declarations = re.findall(r"^- \[(MXC-C\d{2,}) revision ([1-9]\d*): [^\]\n]+\]\(([^)\s]+)\)\.$",
                              inputs[0], re.MULTILINE)
    ids = [row[0] for row in declarations]
    if len(ids) != len(set(ids)) or set(ids) != set(node["contracts"]):
        raise ValueError(f"{task}: packet contract references must match its graph contracts exactly")
    for contract, version, link in declarations:
        expected = contract_inputs[contract]
        if int(version) != expected["revision"] or link != base + expected["spec_path"]:
            raise ValueError(f"{task}: packet contract revision/link differs from bound Design input {contract}")
    for label, field in (("Start", "start_dependencies"), ("Acceptance", "acceptance_dependencies")):
        lines = re.findall(r"^\*\*" + label + r" dependencies:\*\* (.*)$", text, re.MULTILINE)
        if len(lines) != 1:
            raise ValueError(f"{task}: packet requires exactly one {label.lower()} dependency declaration")
        references = re.findall(r"\bMXC-[A-Z0-9]+(?:-[A-Z0-9]+)*\b", lines[0])
        if len(references) != len(set(references)) or set(references) != set(node[field]):
            raise ValueError(f"{task}: packet {field} differ from the graph")

def independent_graph(root: Path, key: str) -> tuple[IndependentGraph, dict]:
    matches = [item for item in INDEPENDENT_GRAPHS if item.key == key]
    if len(matches) != 1:
        raise ValueError(f"Unknown or duplicate independent graph registration {key!r}")
    registration = matches[0]
    path = root / registration.path
    if not path.is_file():
        raise ValueError(f"Missing registered independent graph {registration.path}")
    graph = json.loads(path.read_text())
    if not isinstance(graph, dict):
        raise ValueError(f"{registration.path}: graph must be an object")
    for field in ("direction", "task_prefix"):
        if graph.get(field) != getattr(registration, field):
            raise ValueError(f"{registration.path}: {field} does not match its registration")
    return registration, graph


def independent_schema(root: Path, key: str) -> None:
    from jsonschema import Draft202012Validator
    registration, graph = independent_graph(root, key)
    specification = json.loads((root / registration.schema).read_text())
    Draft202012Validator.check_schema(specification)
    errors = list(Draft202012Validator(specification).iter_errors(graph))
    if errors:
        first = errors[0]
        raise ValueError(f"{registration.path}:{'/'.join(map(str, first.absolute_path))}: {first.message}")
    print(f"Independent graph schema: {registration.direction} valid")


def independent_links(root: Path, key: str) -> None:
    registration, graph = independent_graph(root, key)
    prefix = registration.task_prefix
    task_pattern = re.compile(re.escape(prefix) + r"[A-Z0-9]+(?:-[A-Z0-9]+)*")
    contract_pattern = re.compile(re.escape(prefix) + r"C\d{2,}")

    def references(value: object, field: str) -> list[str]:
        if not isinstance(value, list) or any(not isinstance(item, str) for item in value):
            raise ValueError(f"{field}: expected reference list")
        if len(set(value)) != len(value):
            raise ValueError(f"{field}: duplicate reference")
        return value

    design = graph.get("design")
    if not isinstance(design, dict):
        raise ValueError(f"{registration.path}: missing design binding")
    revision = design.get("commit")
    if not isinstance(revision, str) or not re.fullmatch(r"[0-9a-fA-F]{40}", revision):
        raise ValueError(f"{registration.path}: design commit must be a full 40-hex pin")
    if design.get("repository") != "IzuLoom/Korda-Design" or design.get("branch") != "mxc":
        raise ValueError(f"{registration.path}: design binding must target IzuLoom/Korda-Design mxc")
    if design.get("state") not in ("bootstrap_empty", "foundation_only", "integrated"):
        raise ValueError(f"{registration.path}: unknown design integration state")
    contracts = references(design.get("contracts"), "design.contracts")
    if not contracts or any(not contract_pattern.fullmatch(item) for item in contracts):
        raise ValueError(f"{registration.path}: invalid or foreign design contract ID")
    authorized = graph.get("implementation_authorized")
    if authorized is not False:
        raise ValueError(f"{registration.path}: implementation_authorized must remain false in this research phase")
    current_nodes = graph.get("nodes")
    if not isinstance(current_nodes, list) or not current_nodes:
        raise ValueError(f"{registration.path}: nodes must be a nonempty array")
    nodes: dict[str, dict] = {}
    for node in current_nodes:
        task = node.get("id") if isinstance(node, dict) else None
        if not isinstance(task, str) or not task_pattern.fullmatch(task):
            raise ValueError(f"{registration.path}: invalid or foreign task ID {task!r}")
        if task in nodes:
            raise ValueError(f"Duplicate independent task ID {task}")
        if node.get("status") not in ("planned_candidate", "in_progress", "completed", "accepted"):
            raise ValueError(f"{task}: invalid task status")
        if not authorized and node["status"] != "planned_candidate":
            raise ValueError(f"{task}: implementation is not authorized; status must be planned_candidate")
        nodes[task] = node

    contract_inputs = None
    if design["state"] == "integrated":
        # Packet-only edits must also validate their precise inputs without
        # fetching Design or installing the Schema validator for plain links.
        binding_path = root / "docs/mxc/design-inputs.json"
        if not binding_path.is_file():
            raise ValueError("Integrated task packets require docs/mxc/design-inputs.json")
        binding = json.loads(binding_path.read_text())
        if binding.get("design") != {key: design[key] for key in ("repository", "branch", "commit")}:
            raise ValueError("Task packet input binding does not match the graph Design pin")
        items = binding.get("contract_inputs", [])
        contract_inputs = {item["id"]: item for item in items}
        if len(items) != len(contract_inputs) or set(contract_inputs) != set(contracts):
            raise ValueError("Task packet contract input IDs do not match the graph")
        if "MXC-CI" not in nodes:
            raise ValueError("Integrated product acceptance requires the MXC-CI task")

    edges: dict[str, set[str]] = {}
    packets: set[str] = set()
    packet_root = (root / registration.packet_directory).resolve()
    for task, node in nodes.items():
        edges[task] = set()
        for field in ("start_dependencies", "acceptance_dependencies"):
            for ref in references(node.get(field), f"{task}.{field}"):
                if not task_pattern.fullmatch(ref):
                    raise ValueError(f"{task}.{field}: foreign task reference {ref}")
                if ref not in nodes:
                    raise ValueError(f"{task}.{field}: missing task {ref}")
                edges[task].add(ref)
        required_contracts = references(node.get("contracts"), f"{task}.contracts")
        if not required_contracts:
            raise ValueError(f"{task}: at least one contract reference is required")
        for ref in required_contracts:
            if ref not in contracts:
                raise ValueError(f"{task}.contracts: unknown contract {ref}")
        packet = node.get("packet")
        expected = f"{registration.packet_directory}/{task}.md"
        if packet != expected:
            raise ValueError(f"{task}: missing/unsafe task packet; expected {expected!r}")
        path = (root / packet).resolve()
        if not path.is_relative_to(root.resolve()) or not path.is_relative_to(packet_root) or not path.is_file():
            raise ValueError(f"{task}: missing/unsafe task packet {packet!r}")
        text = path.read_text()
        lines = text.splitlines()
        heading = re.match(r"^#\s+([A-Z][A-Z0-9]*(?:-[A-Z0-9]+)+)(?=\s|:|$)", lines[0]) if lines else None
        if heading is None or heading[1] != task:
            raise ValueError(f"{task}: task packet first heading must identify {task}")
        if contract_inputs is not None:
            if task not in ("MXC-FOUNDATION", "MXC-CI") and "MXC-CI" not in node["acceptance_dependencies"]:
                raise ValueError(f"{task}: common-runner acceptance requires MXC-CI as an acceptance dependency")
            packet_inputs(task, node, design, text, contract_inputs)
        packets.add(packet)

    visited: set[str] = set()
    active: set[str] = set()

    def visit(task: str) -> None:
        if task in active:
            raise ValueError(f"Independent task dependency cycle involving {task}")
        if task in visited:
            return
        active.add(task)
        for ref in sorted(edges[task]):
            visit(ref)
        active.remove(task)
        visited.add(task)

    for task in nodes:
        visit(task)
    current_packets = {path.relative_to(root).as_posix()
                       for path in (root / registration.packet_directory).rglob("*.md")}
    orphaned = sorted(current_packets - packets)
    if orphaned:
        raise ValueError(f"{registration.direction}: orphan task packet {orphaned[0]}")
    print(f"Independent task links: {registration.direction}, {len(nodes)} unique IDs, valid local references and packets")


if __name__ == "__main__":
    try:
        mode = sys.argv[1]
        if mode == "design-inputs":
            from design_inputs import validate_local
            validate_local(Path.cwd())
        elif mode in ("independent-schema", "independent-links"):
            {"independent-schema": independent_schema, "independent-links": independent_links}[mode](Path.cwd(), sys.argv[2])
        else:
            raise ValueError(f"Unknown check {mode!r}")
    except (ValueError, KeyError, OSError, TypeError) as exc:
        print(f"Check failed: {exc}", file=sys.stderr)
        raise SystemExit(1)
