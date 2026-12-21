"""Validate the SignalR plan locally and optionally compare immutable Design objects."""
import argparse
from graphlib import TopologicalSorter
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys
from urllib.parse import unquote, urlsplit

from jsonschema import Draft202012Validator

from design_inputs import require


AREA = Path("docs/signalr")
HANDOFF = Path("ledger/evidence/batches/SignalR-Java-01/handoff.md")
SCHEMA = Path("schemas/signalr-plan-v1.schema.json")
SPECS = {
    "SR-ARCH": "contracts/architecture.md",
    "SR-WIRE": "contracts/wire.md",
    "SR-RUN": "contracts/runtime.md",
    "SR-ACK": "contracts/reconnect.md",
    "SR-HTTP": "contracts/transports.md",
    "SR-SPRING": "contracts/spring.md",
    "SR-LAB": "contracts/lab.md",
    "SR-API": "api/java.md",
}
FIELDS = {"Start dependencies": "start_dependencies", "Acceptance dependencies": "acceptance_dependencies",
          "Write scopes": "write_scopes", "Validation": "validation"}
LINK = re.compile(r"\[[^\]\n]*\]\(([^\s)]+)|^ {0,3}\[[^\]\n]+\]:\s+(\S+)", re.M)
DESIGN_LINK = re.compile(r"https://github\.com/IzuLoom/Korda-Design/(?:blob|tree)/([^/\s)]+)")
CASE_LINK = re.compile(r"\[(SR-[A-Z]+[0-9]+)\]\(([^)\n]+)\)")


def read(root, path):
    target = (root / path).resolve()
    require(target.is_relative_to(root) and target.is_file(), f"Missing or unsafe file {path}")
    return target.read_text(encoding="utf-8")


def keyed(rows, label):
    result = {row["id"]: row for row in rows}
    require(len(rows) == len(result), f"Duplicate {label} ID")
    return result


def declaration(path, text, label, expected):
    lines = re.findall(rf"^{re.escape(label)}[ \t]+(.*)$", text, re.M)
    require([line.strip() for line in lines] == [f"`{expected}`"],
            f"{path}: expected one {label} declaration matching {expected!r}")


def validate_links(root, path, text, commit):
    for revision in DESIGN_LINK.findall(text):
        require(revision == commit, f"{path}: unexpected Design link revision {revision!r}")
    for inline, definition in LINK.findall(text):
        href = (inline or definition).strip("<>")
        url = urlsplit(href)
        if url.scheme in ("https", "http", "mailto"):
            continue
        name = unquote(url.path)
        require(not url.scheme and not url.netloc and not name.startswith("/") and "\\" not in name,
                f"{path}: unsafe link {href!r}")
        if name:
            target = (root / path.parent / name).resolve()
            require(target.is_relative_to(root) and target.exists(), f"{path}: broken link {href!r}")


def packet(node, text, commit, contracts, cases):
    name, path = node["id"], node["packet"]
    require(text.startswith(f"# {name} · "), f"{path}: wrong task heading")
    declaration(path, text, "Design commit", commit)
    for label, key in FIELDS.items():
        declaration(path, text, label, ", ".join(node[key]) or "none")
    prefix = "https://github.com/IzuLoom/Korda-Design/blob/" + commit + "/"
    expected = [f"- [{key} revision {contracts[key]['revision']}]({prefix}{contracts[key]['spec_path']})"
                for key in node["contracts"]]
    found = [line.rstrip() for line in text.splitlines() if line.startswith("- [SR-") and " revision " in line]
    require(sorted(found) == sorted(expected), f"{path}: contract revisions or links differ from graph")
    expected_cases = [(case, "../" + cases[case].relative_to(AREA).as_posix()) for case in node["validation"]]
    require(sorted(CASE_LINK.findall(text)) == sorted(expected_cases),
            f"{path}: acceptance links must match each validation ID and its defining document")


def qualification(nodes, cases):
    """Require complete mandatory sign-off, independent of the optional native trial."""
    require({"SR-ACCEPT", "SR-NATIVE"} <= nodes.keys(), "Missing SR-ACCEPT or SR-NATIVE packet")
    mandatory = set(cases) - {"SR-S03"}
    difference = mandatory ^ set(nodes["SR-ACCEPT"]["validation"])
    require(not difference, f"SR-ACCEPT coverage differs from mandatory cases: {sorted(difference)}")
    require(nodes["SR-NATIVE"]["validation"] == ["SR-S03"], "SR-NATIVE requires exactly SR-S03")
    for name, node in nodes.items():
        if name != "SR-NATIVE":
            require("SR-S03" not in node["validation"], f"{name}: SR-S03 belongs only to SR-NATIVE")
            require("SR-NATIVE" not in node["start_dependencies"] + node["acceptance_dependencies"],
                    f"{name}: optional SR-NATIVE must not block JVM qualification")
    # A start edge allows work to begin. Only acceptance edges require integrated results.
    pending, reached = ["SR-ACCEPT"], set()
    while pending:
        name = pending.pop()
        if name not in reached:
            reached.add(name)
            pending.extend(nodes[name]["acceptance_dependencies"])
    missing = nodes.keys() - reached - {"SR-NATIVE"}
    require(not missing, f"SR-ACCEPT misses mandatory acceptance dependencies: {sorted(missing)}")


def own_scope(owners, name, scope):
    literal = scope.removesuffix("/**")
    path = PurePosixPath(literal)
    require(path.parts and not path.is_absolute() and ".." not in path.parts
            and not re.search(r"[:\\,\s`*?\[\]]", literal) and scope in (str(path), f"{path}/", f"{path}/**"),
            f"{name}: unsafe write scope {scope!r}")
    for other, owner in owners.items():
        require(not path.is_relative_to(other) and not other.is_relative_to(path),
                f"{name}: write scope {path} conflicts with {owner} at {other}")
    owners[path] = name


def validate(root):
    """Check the complete current plan without fetching Design or running product code."""
    schema = json.loads(read(root, SCHEMA))
    Draft202012Validator.check_schema(schema)
    graph = json.loads(read(root, AREA / "implementation-graph.json"))
    error = next(Draft202012Validator(schema).iter_errors(graph), None)
    if error:
        raise ValueError(f"{error.json_path}: {error.message}")
    design = graph["design"]
    commit = design["commit"]
    contracts = keyed(design["contracts"], "contract")
    expected = {key: f"docs/signalr/{path}" for key, path in SPECS.items()}
    require({k: row["spec_path"] for k, row in contracts.items()} == expected,
            "Design contract ID or path mismatch")
    nodes = keyed(graph["nodes"], "task")
    edges, owners = {}, {}
    for name, node in nodes.items():
        edges[name] = set(node["start_dependencies"] + node["acceptance_dependencies"])
        require(edges[name] <= nodes.keys(), f"{name}: unknown dependencies {edges[name] - nodes.keys()}")
        require(set(node["contracts"]) <= contracts.keys(), f"{name}: unknown contract")
        require(node["packet"] == f"docs/signalr/tasks/{name}.md", f"{name}: wrong packet path")
        for scope in node["write_scopes"]:
            own_scope(owners, name, scope)
    TopologicalSorter(edges).prepare()

    paths = {p.relative_to(root) for p in (root / AREA).rglob("*.md")}
    packets = {p.as_posix() for p in paths if p.is_relative_to(AREA / "tasks")}
    require(packets == {node["packet"] for node in nodes.values()}, "Missing or orphan task packet")
    paths.update((AREA / "README.md", AREA / "acceptance/README.md", HANDOFF))
    docs = {p: read(root, p) for p in sorted(paths)}
    cases = {}
    for path, text in docs.items():
        validate_links(root, path, text, commit)
        if path.is_relative_to(AREA / "acceptance"):
            for case in re.findall(r"^## (SR-[A-Z]+[0-9]+)\b", text, re.M):
                require(case not in cases, f"{path}: duplicate acceptance ID {case}")
                cases[case] = path
    declaration(HANDOFF, docs[HANDOFF], "Design commit", commit)
    for name, node in nodes.items():
        missing = set(node["validation"]) - cases.keys()
        require(not missing, f"{name}: unknown acceptance cases {missing}")
        packet(node, docs[Path(node["packet"])], commit, contracts, cases)
    qualification(nodes, cases)
    print(f"SignalR plan: {len(nodes)} packets, {len(contracts)} contracts, {len(cases)} cases, "
          f"{design['state']} Design {commit}")
    return design


def verify_design(folder, design, require_integrated):
    """Compare only bytes read from the pinned commit, never the Design worktree."""
    def git(*args):
        return subprocess.check_output(["git", "--no-replace-objects", "-C", str(folder), *args])

    pin = design["commit"]
    require(git("cat-file", "-t", pin).strip() == b"commit", "Expected a Design commit")
    if require_integrated or design["state"] == "integrated":
        try:
            git("merge-base", "--is-ancestor", pin, "refs/remotes/origin/SignalR")
        except subprocess.CalledProcessError as exc:
            raise ValueError(f"Cannot verify {pin} as an ancestor of local origin/SignalR") from exc
        print("Verified origin/SignalR ancestry")
    index = json.loads(git("cat-file", "blob", f"{pin}:docs/signalr/contracts/index.json"))
    require(index["schema_version"] == 1 and index["implementation_authorized"] is False,
            "Invalid Design contract index")
    sources = keyed(index["contracts"], "Design contract")
    require(sources.keys() == SPECS.keys(), "Design contract inventory mismatch")
    for row in design["contracts"]:
        name = row["id"]
        source = sources[name]
        require(source["revision"] == row["revision"] and source["spec_path"] == row["spec_path"]
                and source["status"] == "candidate", f"{name}: Design contract metadata mismatch")
        contents = git("cat-file", "blob", f"{pin}:{row['spec_path']}")
        require(hashlib.sha256(contents).hexdigest() == row["sha256"], f"{name}: Design SHA-256 mismatch")
    print(f"Verified {len(sources)} immutable Design contracts at {pin}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--design", type=Path, help="local Korda-Design checkout with the pinned commit")
    parser.add_argument("--require-integrated", action="store_true", help="verify origin/SignalR ancestry")
    args = parser.parse_args()
    if args.require_integrated and not args.design:
        parser.error("--require-integrated requires --design")
    try:
        binding = validate(Path.cwd())
        if args.design:
            verify_design(args.design, binding, args.require_integrated)
    except (ValueError, TypeError, OSError, KeyError, subprocess.CalledProcessError) as exc:
        print(f"SignalR plan failed: {exc}", file=sys.stderr)
        raise SystemExit(1)
