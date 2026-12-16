"""Verify the H1 graph and its direct consumers. No network or product code."""
from __future__ import annotations

import argparse
import hashlib
import json
from graphlib import TopologicalSorter
from pathlib import Path
import re
import subprocess

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[2]
AREA = Path("docs/libraries")
KIND = "graph"
PROFILES = {
    "device-spring-boot-starter": "spring-native",
    "harness-adk": "ai-jvm",
    "harness-spring-boot-starter": "ai-jvm",
    "release-verification-junit": "junit-native",
    "release-gradle-plugin": "gradle-host",
    "bom": "platform",
}
# Removing an entire family must require an explicit scope change.
EXPECTED = frozenset("""
workspace sandbox sandbox-mxc execution-api execution-local execution-sandbox
device-contracts device-client-jdk device-spring-boot-starter execution-device mcp-core
mcp-client mcp-server mcp-device mcp-execution skills harness-api harness-adk
harness-mcp harness-execution harness-spring-boot-starter ci-executor ci-gitlab
release-verification release-verification-junit release-gradle-plugin documents-api
documents-html documents-pdf documents-tika search-api search-sqlite search-lucene
search-pgvector bom
""".split())


def require(condition, message):
    if not condition:
        raise ValueError(message)


def unique(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, f"duplicate property {key}")
        result[key] = value
    return result


def digest(data):
    return hashlib.sha256(data).hexdigest()


def read(root, path):
    target = root / path
    require(target.is_file() and target.resolve() == target.absolute(), f"missing or linked {path}")
    return target.read_bytes()


def by_id(rows):
    result = {item["id"]: item for item in rows}
    require(len(result) == len(rows), "duplicate ID")
    return result


def waves(graph, external=()):
    keys = set(graph)
    for owner, deps in graph.items():
        missing = set(deps) - keys - set(external)
        require(not missing, f"{owner}: unknown inputs {sorted(missing)}")
    sorter = TopologicalSorter({k: set(v) & keys for k, v in graph.items()})
    sorter.prepare()
    result = []
    while sorter.is_active():
        batch = sorted(sorter.get_ready())
        result.append(batch)
        sorter.done(*batch)
    return result


def strict_samples(text, key):
    """Reject invalid machine examples and malformed Markdown tables."""
    block = None
    width = None
    for line in text.splitlines():
        if line.startswith("```"):
            if block is None:
                block, buffer = line[3:], []
            else:
                if block in {"json", "jsonl"}:
                    for sample in (buffer if block == "jsonl" else ["\n".join(buffer)]):
                        json.loads(sample, object_pairs_hook=unique)
                block = None
            width = None
        elif block is not None:
            buffer.append(line)
        elif line.startswith("|"):
            count = len(re.findall(r"(?<!\\)\|", line))
            if width is None:
                width = count
            require(count == width, f"{key}: malformed table")
        else:
            width = None
    require(block is None, f"{key}: unclosed example")


def check_docs(root, expected):
    folder = root / AREA
    paths = {p.name for p in folder.iterdir()}
    required = {"README.md", KIND + ".json"} | {k + ".md" for k in expected}
    require(paths == required, f"unclassified or missing packet files {paths ^ required}")
    index = read(root, AREA / "README.md").decode()
    result = {}
    for key, wanted in expected.items():
        data = read(root, AREA / (key + ".md"))
        require(digest(data) == wanted, f"{key}: stale content digest")
        text = data.decode()
        require(text.startswith("# ") and text.count("\n```") % 2 == 0,
                f"{key}: missing heading or unclosed fence")
        require(f"]({key}.md)" in index, f"missing index link for {key}")
        strict_samples(text, key)
        result[key] = text
    for page in [index, *result.values()]:
        for link in re.findall(r"\]\(([^\s)]+)\)", page):
            if link.startswith(("https://", "http://", "#", "mailto:")):
                continue
            path = (folder / link.partition("#")[0]).resolve()
            require(path.is_relative_to(root) and path.exists(), f"broken local link {link}")
    return result


def validate(root=ROOT):
    data = json.loads(read(root, AREA / (KIND + ".json")), object_pairs_hook=unique)
    schema = json.loads(read(root, "schemas/library-" + KIND + "-v1.schema.json"))
    Draft202012Validator.check_schema(schema)
    Draft202012Validator(schema).validate(data)
    external = set(data["existing"])
    pin = data["designPin"]
    require(len(set(pin)) > 1, "placeholder Design revision")
    entries = data["inputs"]
    docs = check_docs(root, {k: v["packetSha256"] for k, v in entries.items()})
    handoff = read(root, "ledger/libraries/handoff.md").decode()
    require(f"Design snapshot `{pin}`" in handoff, "stale handoff revision")
    for key, page in docs.items():
        rel = AREA / (key + ".md")
        url = f"https://github.com/IzuLoom/Korda-Design/blob/{pin}/{rel}"
        require(page.count(f"[Design input {pin}]({url})") == 1, f"{key}: stale or incorrect pin")
        require(f"../../{rel}" in handoff, f"{key}: absent from handoff")
    nodes = by_id(data["nodes"])
    require(set(nodes) == EXPECTED, f"changed artifact scope {set(nodes) ^ EXPECTED}")
    seen = {"qualification"}
    for name, row in nodes.items():
        require(row["owner"] == f"modules/{name}/", f"{name}: wrong owner")
        require(row["profile"] == PROFILES.get(name, "native"), f"{name}: wrong native policy")
        require(set(row["startPublic"]) <= set(row["acceptPublic"]), f"{name}: dropped prerequisite")
        require("bom" not in row["startPublic"], "forced BOM")
        target = {"platform": "alignmentTest", "ai-jvm": "aiJvmTest"}.get(row["profile"], "nativeTest")
        expected = {"checkBoundaries", "check", "javadoc", "checkConsumers", "checkCompatibility",
                    "checkExamples", "integrationTest", target}
        require(set(row["validation"]) == expected, f"{name}: wrong verification gates")
        for key in row["packets"]:
            require(key in docs and f"\n## {name}\n" in docs[key], f"{name}: missing packet in {key}")
            seen.add(key)
    require(seen == set(entries), "unbound packet")
    waves({k: v["acceptPublic"] for k, v in nodes.items()}, external)
    return data


def verify_design(data, folder, integrated=False):
    """Read the pinned commit without executing or importing anything from it."""
    def git(*args):
        return subprocess.check_output(["git", "-C", str(folder), *args])

    sha = data["designPin"]
    require(git("rev-parse", "--verify", sha + "^{commit}").decode().strip() == sha, "bad commit")
    if integrated:
        git("merge-base", "--is-ancestor", sha, "refs/remotes/origin/next")
    raw = git("show", f"{sha}:{AREA}/catalog.json")
    require(digest(raw) == data["catalogSha256"], "catalog fingerprint mismatch")
    catalog = json.loads(raw, object_pairs_hook=unique)
    require(catalog["existing"] == data["existing"], "existing input drift")
    refs = by_id(catalog["contracts"])
    require(refs.keys() == data["inputs"].keys(), "contract set mismatch")
    for key, info in data["inputs"].items():
        blob = git("show", f"{sha}:{AREA}/{key}.md")
        require(digest(blob) == info["designSha256"] == refs[key]["sha256"], f"{key}: content drift")
        require(info["revision"] == refs[key]["revision"], f"{key}: revision drift")
    targets = by_id(catalog["artifacts"])
    require(targets.keys() == by_id(data["nodes"]).keys(), "artifact set mismatch")
    for node in data["nodes"]:
        item = targets[node["id"]]
        require(node["startPublic"] == item["public"]
                and node["acceptPublic"] == item["public"] + item["acceptAlso"]
                and node["profile"] == item["profile"] and node["activation"] == item["activation"]
                and node["packets"] == item["contracts"], f"{node['id']}: Design edge or profile drift")
    print(f"Verified {sha} against Git objects" + (" and origin/next ancestry" if integrated else " for review"))


def dispatch(data, known, optional):
    """List exact prerequisites, without treating a computed wave as release evidence."""
    nodes = by_id(data["nodes"])
    require(set(known) <= set(nodes) | set(data["existing"]), "unknown public input")
    readiness = {}
    for name, row in sorted(nodes.items()):
        if name in known or (not optional and row["activation"] == "on-demand"):
            continue
        readiness[name] = {
            "compileMissing": sorted(set(row["startPublic"]) - known),
            "acceptMissing": sorted(set(row["acceptPublic"]) - known),
        }
    return readiness


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--design", type=Path, help="local Git checkout holding the Design pin")
    parser.add_argument("--integrated", action="store_true", help="also prove origin/next ancestry")
    parser.add_argument("--waves", action="store_true", help="theoretical publication waves")
    parser.add_argument("--public", help="comma-separated IDs already verified on Central")
    parser.add_argument("--optional", action="store_true", help="include triggered, optional work")
    args = parser.parse_args()
    result = validate()
    if args.integrated and not args.design:
        parser.error("--integrated requires --design")
    if args.design:
        verify_design(result, args.design, args.integrated)
    if args.waves:
        print(json.dumps(waves({n["id"]: n["acceptPublic"] for n in result["nodes"]
                                if args.optional or n["activation"] == "standard"}, result["existing"])))
    if args.public is not None:
        known = set(args.public.split(",")) if args.public else set()
        print(json.dumps(dispatch(result, known, args.optional), indent=2))
    elif not args.waves:
        print(f"Verified {len(result['inputs'])} packets and {len(result['nodes'])} artifact plans")
