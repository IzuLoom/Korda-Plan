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


def name_fingerprint(names):
    return digest(("\n".join(sorted(names)) + "\n").encode("ascii"))


def assignments(nodes, docs):
    """Parse only the five-column case bindings. A type can have multiple obligations."""
    results = {key: {} for key in nodes}
    locations = {}
    for packet, text in docs.items():
        refs = {}
        for number, line in enumerate(text.splitlines(), 1):
            if line.startswith("| DEC-"):
                continue
            for label in set(re.findall(r"(?<![a-zA-Z0-9-])[A-Z][A-Z0-9-]*(?![a-zA-Z0-9-])", line)):
                refs.setdefault(label, []).append(number)
        locations[packet] = refs
    for packet, text in docs.items():
        require(text.count("\n## Execution and verification\n") == 1, f"{packet}: missing work order")
        for number, line in enumerate(text.splitlines(), 1):
            if not line.startswith("| DEC-"):
                continue
            at = f"{packet}:{number}"
            fields = [s.strip() for s in re.split(r"(?<!\\)\|", line)[1:-1]]
            require(len(fields) == 5 and line.endswith("|") and all(fields), f"{at}: broken case")
            tag, owners, path, cases, assertion = fields
            key = tag[4:]
            require(key in nodes and nodes[key]["api"] and packet in nodes[key]["packets"],
                    f"{at}: wrong artifact {key}")
            require(path.startswith("src/") and ".." not in path and "\\" not in path
                    and len(assertion) >= 16 and re.search(r"[A-Z]+[\w.-]*\d|[A-Z]+-[A-Z]", cases),
                    f"{at}: expected case ID, owned source and assertion")
            names = [name.strip() for name in owners.split(",")]
            require(len(names) == len(set(names)), f"{at}: repeated type")
            case_refs = {}
            for case in cases.split(","):
                case = case.strip()
                require(case not in case_refs, f"{at}: repeated case {case}")
                case_refs[case] = {k: locations[k][case] for k in nodes[key]["packets"]
                                   if case in locations[k]}
                require(case_refs[case], f"{at}: no external test reference for {case}")
            for name in names:
                require(re.fullmatch(r"[A-Za-z_$][\w$]*", name, re.ASCII), f"{at}: invalid type {name}")
                entry = {"packet": packet, "file": path, "caseLines": case_refs, "assertion": assertion}
                rows = results[key].setdefault(name, [])
                require(entry not in rows, f"{at}: duplicate assignment")
                rows.append(entry)
    for key, node in nodes.items():
        if node["api"]:
            owners = results[key]
            require(len(owners) == node["api"]["types"]
                    and name_fingerprint(owners) == node["api"]["ownerSha256"],
                    f"{key}: public type assignments incomplete or stale")
    return results


def member_items(node, mapping, raw):
    """Read the byte-exact normalized listing emitted by the Design compiler check."""
    key = node["id"]
    api = node["api"]
    require(api is not None and digest(raw) == api["abiSha256"], f"{key}: changed ABI listing")
    owner = None
    seen = set()
    records = []
    names = set()
    lines = raw.decode("utf-8").splitlines()
    for i, line in enumerate(lines):
        if line.endswith(" {"):
            found = re.search(r"\b(?:class|interface) ([.\w$]+)", line)
            require(found is not None and owner is None, f"{key}: invalid javap class")
            owner = found[1]
            outer = owner.partition("$")[0]
            simple = outer.rsplit(".", 1)[1]
            names.add(simple)
            require(simple in mapping, f"{owner}: no assigned case")
        elif line == "}":
            owner = None
        elif line.startswith("descriptor: "):
            require(owner is not None and i > 0, f"{key}: unowned descriptor")
            descriptor = line.split(" ", 1)[1]
            declaration = lines[i - 1]
            member = declaration.partition(" = ")[0].partition("(")[0].rstrip(";").split()[-1]
            if member == owner:
                member = "<init>"
            identity = (owner, member, descriptor)
            require(identity not in seen, f"repeated signature {identity}")
            seen.add(identity)
            path = outer.replace(".", "/")
            records.append({
                "owner": owner, "member": member, "descriptor": descriptor,
                "declaration": declaration, "binding": simple,
                "source": node["owner"] + "src/main/java/" + path + ".java",
                "test": node["owner"] + "src/test/java/" + path + "ContractTest.java",
            })
    require(owner is None and len(records) == api["descriptors"] and names == set(mapping),
            f"{key}: incomplete compiled inventory")
    return records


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
        api = row["api"]
        if name == "bom":
            require(api is None, "the platform has no Java signatures")
        else:
            require(api and api["path"] == f"docs/api/{name}.md", f"{name}: bad signature path")
            link = f"https://github.com/IzuLoom/Korda-Design/blob/{pin}/{api['path']}"
            require(api["types"] > 0 and api["descriptors"] >= api["types"], f"{name}: empty inventory")
            for packet in row["packets"]:
                require(packet in docs and f"[{name} declarations]({link})" in docs[packet],
                        f"{name}: signature link missing in {packet}")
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
    require(f"API inventory `{data['apiIndexSha256']}`" in handoff, "handoff API mismatch")
    waves({k: v["acceptPublic"] for k, v in nodes.items()}, external)
    mapping = assignments(nodes, docs)
    suites = supplemental(nodes, docs)
    check_scenarios(docs, mapping, suites)
    for key in nodes:
        candidate_cases(key, mapping, suites)
    return data


def verify_design(data, folder, integrated=False):
    """Read the pinned commit without executing or importing anything from it."""
    def git(*args):
        return subprocess.check_output(["git", "-C", str(folder), *args])

    sha = data["designPin"]
    require(git("rev-parse", "--verify", sha + "^{commit}").decode().strip() == sha, "bad commit")
    if integrated:
        try:
            git("merge-base", "--is-ancestor", sha, "refs/remotes/origin/next")
        except subprocess.CalledProcessError as error:
            if error.returncode != 1:
                raise
            raise SystemExit("Implementation blocked: pinned Design is not an ancestor of origin/next. "
                             "Check full history and fetch origin/next. Review the pin after integration.") from None
    raw = git("show", f"{sha}:{AREA}/catalog.json")
    require(digest(raw) == data["catalogSha256"], "catalog fingerprint mismatch")
    catalog = json.loads(raw, object_pairs_hook=unique)
    require(catalog["existing"] == data["existing"], "existing input drift")
    index_blob = git("show", f"{sha}:docs/api/index.json")
    require(digest(index_blob) == catalog["apiIndexSha256"] == data["apiIndexSha256"],
            "signature manifest drift")
    api = {a["artifact"]: a for a in json.loads(index_blob, object_pairs_hook=unique)["artifacts"]}
    require(set(api) == {n["id"] for n in data["nodes"]} - {"bom"}, "missing API")
    for record in data["nodes"]:
        name = record["id"]
        if name == "bom":
            continue
        row = api[name]
        blob = git("show", f"{sha}:docs/api/{name}.md")
        require(digest(blob) == row["sha256"] == record["api"]["sha256"]
                and row["abiSha256"] == record["api"]["abiSha256"]
                and row["revision"] == record["api"]["revision"]
                and len(row["topLevel"]) == record["api"]["types"]
                and name_fingerprint(n.rsplit(".", 1)[-1] for n in row["topLevel"])
                == record["api"]["ownerSha256"]
                and row["publicMemberCount"] == record["api"]["descriptors"],
                f"{name}: signature drift")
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


def inputs(nodes, row, phase):
    """Only the first hop can introduce an acceptance-only host."""
    found = set()
    queue = list(row[phase])
    while queue:
        item = queue.pop()
        require(item != row["id"], f"recursive input {item}")
        if item not in found:
            found.add(item)
            if item in nodes:
                queue.extend(nodes[item]["startPublic"])
    return found


def execution_order(node):
    name = node["id"]
    before = {"checkBoundaries", "check", "javadoc"}
    return {
        "beforeStage": [f":{name}:{t}" for t in node["validation"] if t in before],
        "stageOnce": f":{name}:stageMaven",
        "sealedReaders": [f":{name}:{t}" for t in node["validation"] if t not in before],
        "protectedOnly": [":harness-adk:cloudSmoke"] if name == "harness-adk" else [],
    }


def public_ids(value):
    if not value:
        return set()
    items = value.split(",")
    require(len(items) == len(set(items)) and all(x and x == x.strip() for x in items),
            "expected distinct comma-separated public IDs")
    return set(items)


def dispatch(data, known, optional):
    """A supplied direct GAV cannot stand in for its transitive runtime inputs."""
    nodes = by_id(data["nodes"])
    require(set(known) <= set(nodes) | set(data["existing"]), "unknown public input")
    readiness = {}
    for name, row in sorted(nodes.items()):
        if name in known or (not optional and row["activation"] == "on-demand"):
            continue
        readiness[name] = {
            "compileMissing": sorted(inputs(nodes, row, "startPublic") - known),
            "acceptMissing": sorted(inputs(nodes, row, "acceptPublic") - known),
        }
    return readiness


# Independent, closed roster of module-level cases. DEC rows cover the type-specific obligations.
def series(prefix, count):
    return [f"{prefix}{i:02d}" for i in range(1, count + 1)]


PLATFORM_CASES = ["E11", "EB-05", "EB-08", "EB-09"]
SUPPLEMENTS = [
    ("release-gradle-plugin", "release", "candidate", ["R19", "R20", "R33"]),
    ("device-contracts", "device", "candidate", series("DEV-W", 5)),
    ("device-contracts", "device", "mobile", ["DEV-MOBILE"]),
    ("device-client-jdk", "device", "candidate", series("DEV-P", 5) + series("DEV-T", 4) + ["DEV-NATIVE"]),
    ("device-spring-boot-starter", "device", "candidate", series("DEV-P", 5) + series("DEV-G", 4) + ["DEV-NATIVE"]),
    ("device-client-jdk", "device", "public", ["DEV-INTEROP"]),
    ("device-spring-boot-starter", "device", "public", ["DEV-INTEROP"]),
    ("execution-device", "execution-device", "candidate", series("EXD-", 13)),
    ("mcp-core", "mcp", "candidate", ["MX01", "MX03", "MX05"]),
    ("mcp-client", "mcp", "candidate", ["MX01", "MX03", "MX05"]),
    ("mcp-server", "mcp", "candidate", ["MS06", "MX01", "MX02", "MX03", "MX05"]),
    ("mcp-client", "mcp", "public", ["MX04"]),
    ("mcp-server", "mcp", "public", ["MX04"]),
    ("mcp-device", "mcp-bridges", "candidate", ["MB01"]),
    ("mcp-device", "mcp-bridges", "public", ["MB02"]),
    ("mcp-execution", "mcp-bridges", "candidate", ["MB01"]),
    ("mcp-execution", "mcp-bridges", "public", ["MB03"]),
    ("skills", "harness", "candidate", series("SK-T", 5)),
    ("harness-api", "harness", "candidate", series("HA-T", 11)),
    ("harness-api", "usage", "candidate", series("US-T", 11)),
    ("harness-adk", "adk", "candidate", series("AD-T", 11) + series("AD-S", 8)),
    ("harness-adk", "usage", "candidate", ["UA-D01", "UA-D02"] + series("UA-T", 5)),
    ("harness-adk", "adk", "public", series("AD-S", 8)),
    ("harness-mcp", "harness-tools", "candidate", series("HM-T", 5) + ["HM-D03"]),
    ("harness-execution", "harness-tools", "candidate", series("HE-T", 7) + ["HE-D04"]),
    ("harness-spring-boot-starter", "harness-tools", "candidate", series("HB-T", 5)),
    ("documents-api", "documents", "candidate", ["DOC-A1", "DOC-A2", "DX15", "DX16"]),
    *((f"documents-{name}", "documents", "candidate", ["DX13", "DX14", "DX15", "DX16"])
      for name in ("html", "pdf", "tika")),
    ("search-api", "search", "candidate", ["S-A1", "S-A2", "S-A3"]),
    ("search-sqlite", "search", "candidate", series("S-", 8) + ["S-S1", "S-S2", "S-S3"]),
    ("search-lucene", "search", "candidate", series("S-", 8) + ["S-L1", "S-L2"]),
    ("search-pgvector", "search", "candidate", series("S-", 8) + ["S-P1", "S-P2", "S-P3"]),
    ("bom", "engineering", "candidate", PLATFORM_CASES),
]


def supplemental(nodes, docs):
    roster = {key: {"candidate": {}, "public": {}, "mobile": {}} for key in nodes}
    actual = [line for line in docs["qualification"].splitlines() if line.startswith("| RUN-")]
    expected = []
    for key, packet, phase, ids in SUPPLEMENTS:
        require(packet in nodes[key]["packets"], f"{key}: foreign suite {packet}")
        expected.append(f"| RUN-{key} | {packet} | {phase} | {', '.join(ids)} |")
        for case in ids:
            token = re.compile(r"(?<![A-Za-z0-9-])" + re.escape(case) + r"(?![A-Za-z0-9-])")
            lines = [i for i, line in enumerate(docs[packet].splitlines(), 1)
                     if not line.startswith("| DEC-") and token.search(line)]
            require(lines and case not in roster[key][phase], f"{key}: missing or repeated {case}")
            roster[key][phase][case] = {packet: lines}
    require(actual == expected, "changed RUN suite ownership, phase or cases")
    return roster


def check_scenarios(docs, mappings, suites):
    """Reject a new standalone scenario label unless one owner actually receives it."""
    declared = re.compile(r"^(?:(?:[0-9]+\.|-|\*|\|) )?(?:\*\*)?"
                          r"([A-Z][A-Z-]*[0-9]{2,3}|(?:WS|SB|SM|XA|XL|XS)-[A-Z]+)(?=[ ,.:*])")
    contracts = {"DEV-C01", "EXD-C01", "MCP-01", "MCP-02", "HNS-01",
                 "USG-01", "ADK-01", "HBT-01", "DOC-01", "ENG-01", "INT-01"}
    assigned = {(packet, case) for typed in mappings.values() for rows in typed.values()
                for row in rows for case, refs in row["caseLines"].items() for packet in refs}
    assigned.update((packet, case) for phases in suites.values() for items in phases.values()
                    for case, refs in items.items() for packet in refs)
    for packet, text in docs.items():
        if packet in {"engineering", "qualification"}:
            continue
        for pos, line in enumerate(text.splitlines(), 1):
            found = declared.match(line)
            if found and found[1] not in contracts:
                require((packet, found[1]) in assigned,
                        f"{packet}:{pos}: unassigned scenario {found[1]}")


def member_roster(node, bindings, folder):
    """Hash the full ordered owner/member/case join, retaining no generated files."""
    raw = read(folder, Path(node["id"] + ".abi"))
    members = member_items(node, bindings, raw)
    joined = []
    for item in members:
        cases = sorted({case for row in bindings[item["binding"]] for case in row["caseLines"]})
        require(cases, f"{item['owner']}: empty member obligations")
        joined.append([item["owner"], item["member"], item["descriptor"], cases])
    canonical = json.dumps(sorted(joined), ensure_ascii=True, separators=(",", ":")).encode("ascii")
    return {"members": len(joined), "memberCasePairs": sum(len(row[-1]) for row in joined),
            "bindingSha256": digest(canonical)}


def candidate_cases(key, assignments_by_id, suites):
    cases = {case for bindings in assignments_by_id[key].values()
             for binding in bindings for case in binding["caseLines"]}
    require(cases or key == "bom", f"{key}: empty acceptance suite")
    cases.update(suites[key]["candidate"])
    require(cases and not (cases & {"MX04", "MB02", "MB03", "DEV-INTEROP", "DEV-MOBILE"}),
            f"{key}: empty or downstream candidate suite")
    return sorted(cases)


def verdict(expected, rows, identity, cleanup, readback):
    """Exercise the plan's closed-set rule. Never return a real release decision."""
    require(expected and identity, "empty assignment")
    seen = set()
    incomplete = False
    for name, state, source in rows:
        if name not in expected or name in seen or source != identity:
            return "FAIL"
        seen.add(name)
        if state in {"SKIPPED", "UNKNOWN", "INCOMPLETE"}:
            incomplete = True
        elif state != "PASS":
            return "FAIL"
    if cleanup == "FAILED" or readback not in {None, identity}:
        return "FAIL"
    if incomplete or seen != expected or cleanup != "CLEAN" or readback is None:
        return "INCOMPLETE"
    return "SIMULATED"


def exercise_gate(keys, subject):
    """Mutate synthetic evidence only. Equal counts must not mask substitution."""
    expected = set(keys)
    require(len(expected) == len(keys) and len(keys) >= 2, f"{subject}: bad roster")
    identity = digest(("fictional:" + subject).encode())
    good = [(key, "PASS", identity) for key in sorted(expected)]
    first = good[0][0]
    require(verdict(expected, good[::-1], identity, "CLEAN", identity) == "SIMULATED", subject)
    mutations = [
        (good[1:], "CLEAN", identity, "INCOMPLETE"),
        ([good[1], *good[1:]], "CLEAN", identity, "FAIL"),
        ([("unassigned", "PASS", identity), *good[1:]], "CLEAN", identity, "FAIL"),
        ([(first, "PASS", "foreign"), *good[1:]], "CLEAN", identity, "FAIL"),
        ([(first, "FAIL", identity), *good[1:]], "CLEAN", identity, "FAIL"),
        ([(first, "SKIPPED", identity), *good[1:]], "CLEAN", identity, "INCOMPLETE"),
        ([(first, "UNKNOWN", identity), *good[1:]], "CLEAN", identity, "INCOMPLETE"),
        (good, "FAILED", identity, "FAIL"),
        (good, "PENDING", identity, "INCOMPLETE"),
        (good, "CLEAN", "foreign", "FAIL"),
        (good, "CLEAN", None, "INCOMPLETE"),
        (good[1:], "FAILED", None, "FAIL"),
    ]
    for i, (rows, cleanup, observed, result) in enumerate(mutations):
        require(verdict(expected, rows, identity, cleanup, observed) == result,
                f"{subject}: incorrect response to mutation {i + 1}")
    return len(mutations)


def integrations(nodes, enabled):
    isolated = {"execution-sandbox", "sandbox-mxc"}
    remote = isolated | {"execution-device", "device-client-jdk", "device-spring-boot-starter"}
    tools = remote | {"mcp-client", "mcp-server", "mcp-device", "mcp-execution"}
    roots = {
        "local": {"execution-local"},
        "isolated": isolated,
        "remote": remote,
        "tools": tools,
        "model": tools | {"skills", "harness-adk", "harness-mcp", "harness-execution",
                          "harness-spring-boot-starter"},
        "job": isolated | {"ci-gitlab"},
        "promotion": {"release-gradle-plugin", "release-verification-junit"},
    }
    active = {x for x in enabled if x.startswith(("search-", "documents-"))}
    if active:
        roots["knowledge"] = active
    return {name: sorted(inputs(nodes, {"id": "@" + name, "startPublic": ids}, "startPublic"))
            for name, ids in roots.items()}


def rehearse(data, optional, assignments_by_id, suites, listings=None):
    """Advance a fictional publication set in memory only. No repository or product I/O."""
    nodes = by_id(data["nodes"])
    enabled = {k for k, v in nodes.items() if optional or v["activation"] == "standard"}
    known = set(data["existing"])
    trace = []
    started = set()
    controls = gate_controls = 0
    inventories = {}
    joins = integrations(nodes, enabled)
    joined = set()
    while enabled - known:
        missing = dispatch(data, known, optional)
        compile_now = sorted(k for k in missing if k not in started and not missing[k]["compileMissing"])
        started.update(compile_now)
        join_now = sorted(k for k in missing if not missing[k]["acceptMissing"])
        require(join_now and set(join_now) <= started, "stalled rehearsal or premature acceptance")
        completed = []
        for key in join_now:
            row = nodes[key]
            order = execution_order(row)
            require(len(order["beforeStage"]) == 3 and len(order["sealedReaders"]) == 5,
                    f"{key}: wrong stage split")
            cases = candidate_cases(key, assignments_by_id, suites)
            if listings is not None and row["api"]:
                inventories[key] = member_roster(row, assignments_by_id[key], listings)
            tasks = order["beforeStage"] + [order["stageOnce"]] + order["sealedReaders"]
            gate_controls += exercise_gate(cases + tasks, key)
            # Remove each required input in isolation, including every transitive leaf.
            compile_set = inputs(nodes, row, "startPublic")
            accept_set = inputs(nodes, row, "acceptPublic")
            for absent in sorted(accept_set):
                trial = dispatch(data, known - {absent}, optional)[key]
                require(trial["acceptMissing"] == [absent] and
                        trial["compileMissing"] == ([absent] if absent in compile_set else []),
                        f"{key}: wrong phase for missing {absent}")
                controls += 1
            completed.append({"id": key, "profile": row["profile"], "order": order,
                              "requiredInputs": sorted(accept_set), "cases": sorted(cases)})
        # No consumer in this batch can borrow another candidate before its simulated readback.
        known.update(join_now)
        ready = {name: roots for name, roots in joins.items()
                 if name not in joined and set(roots) <= known}
        for name, roots in ready.items():
            gate_controls += exercise_gate(roots + ["@" + name], "IQ-" + name)
        joined.update(ready)
        trace.append({"round": len(trace) + 1, "start": compile_now, "publicConsumers": ready,
                      "awaitHosts": sorted(started - known - set(join_now)),
                      "hypotheticalReadback": completed})
    require(joined == set(joins), "stalled public consumers")
    require(enabled == started, "incomplete rehearsal")
    if listings is not None:
        require(set(inventories) == enabled - {"bom"}, "incomplete member rehearsal")
    return {"designPin": data["designPin"], "mode": "simulation-only",
            "memberRosters": inventories if listings is not None else None,
            "productExecuted": False, "releaseAuthorized": False,
            "initial": sorted(data["existing"]), "count": len(started),
            "missingInputControls": controls, "evidenceControls": gate_controls,
            "publicConsumerCount": len(joined), "rounds": trace}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--design", type=Path, help="local Git checkout holding the Design pin")
    parser.add_argument("--integrated", action="store_true", help="also prove origin/next ancestry")
    parser.add_argument("--waves", action="store_true", help="theoretical publication waves")
    parser.add_argument("--public", help="comma-separated IDs already verified on Central")
    parser.add_argument("--optional", action="store_true", help="include triggered, optional work")
    parser.add_argument("--task", choices=sorted(EXPECTED), help="print the packet and exact inputs")
    parser.add_argument("--members", type=Path,
                        help="use Design ABI listings for one --task or every activated Java artifact in --rehearse")
    parser.add_argument("--rehearse", action="store_true",
                        help="simulate all start, acceptance and readback steps, no publication")
    args = parser.parse_args()
    if args.rehearse and (args.waves or args.task or args.public is not None):
        parser.error("--rehearse starts with existing inputs only and needs its own JSON stream")
    if args.waves and (args.task or args.public is not None):
        parser.error("--waves needs its own JSON stream")
    if args.members and not args.rehearse and (not args.task or args.task == "bom"):
        parser.error("--members requires a Java artifact selected with --task or a full --rehearse run")
    result = validate()
    if args.integrated and not args.design:
        parser.error("--integrated requires --design")
    if args.design:
        if args.rehearse or args.task or args.waves or args.public is not None:
            import contextlib
            import sys
            with contextlib.redirect_stdout(sys.stderr):
                verify_design(result, args.design, args.integrated)
        else:
            verify_design(result, args.design, args.integrated)
    if args.rehearse:
        pages = {k: read(ROOT, AREA / (k + ".md")).decode() for k in result["inputs"]}
        mapping = assignments(by_id(result["nodes"]), pages)
        suites = supplemental(by_id(result["nodes"]), pages)
        listings = args.members.resolve() if args.members else None
        print(json.dumps(rehearse(result, args.optional, mapping, suites, listings), indent=2))
        raise SystemExit(0)
    if args.waves:
        print(json.dumps(waves({n["id"]: n["acceptPublic"] for n in result["nodes"]
                                if args.optional or n["activation"] == "standard"}, result["existing"])))
    if args.task:
        node = by_id(result["nodes"])[args.task]
        pin = result["designPin"]
        prefix = f"https://github.com/IzuLoom/Korda-Design/blob/{pin}/"
        keys = list(dict.fromkeys(["engineering", *node["packets"], "qualification"]))
        task = {"designPin": pin, **node,
                "apiUrl": prefix + node["api"]["path"] if node["api"] else None,
                "read": [{"plan": str(AREA / (k + ".md")),
                          "design": prefix + str(AREA / (k + ".md")),
                          "revision": result["inputs"][k]["revision"]} for k in keys],
                "gradleSelectors": [f":{args.task}:{t}" for t in node["validation"]]}
        packets = {k: read(ROOT, AREA / (k + ".md")).decode() for k in result["inputs"]}
        nodes = by_id(result["nodes"])
        all_bindings = assignments(nodes, packets)
        mapping = all_bindings[args.task]
        suites = supplemental(nodes, packets)
        task["supplementalCases"] = suites[args.task]
        task["candidateCases"] = candidate_cases(args.task, all_bindings, suites)
        task["typeCases"] = mapping
        task["compileClosure"] = sorted(inputs(nodes, node, "startPublic"))
        task["acceptClosure"] = sorted(inputs(nodes, node, "acceptPublic"))
        task["executionOrder"] = execution_order(node)
        task["releaseAuthorized"] = False
        if args.task == "bom":
            task["platformCases"] = PLATFORM_CASES
        if args.members:
            listing = read(args.members.resolve(), Path(args.task + ".abi"))
            task["members"] = member_items(node, mapping, listing)
        if args.public is not None:
            known = public_ids(args.public)
            task["availability"] = dispatch(result, known, True).get(args.task, "already listed")
        print(json.dumps(task, indent=2))
    elif args.public is not None:
        known = public_ids(args.public)
        print(json.dumps(dispatch(result, known, args.optional), indent=2))
    elif not args.waves:
        print(f"Verified {len(result['inputs'])} packets and {len(result['nodes'])} artifact plans")
