"""Small synthetic Plan and Design records for isolated SignalR Git tests."""
import hashlib
import json


GRAPH = "docs/signalr/implementation-graph.json"
HANDOFF = "ledger/evidence/batches/SignalR-Java-01/handoff.md"
PACKET = "docs/signalr/tasks/SR-CORE.md"
SCHEMA = "schemas/signalr-plan-v1.schema.json"
PIN = "1" * 40
SPECS = {"SR-ARCH": "contracts/architecture", "SR-API": "api/java", "SR-HTTP": "contracts/transports",
         "SR-WIRE": "contracts/wire", "SR-RUN": "contracts/runtime", "SR-ACK": "contracts/reconnect",
         "SR-SPRING": "contracts/spring", "SR-LAB": "contracts/lab"}


def records():
    return [{"id": key, "revision": 1, "spec_path": f"docs/signalr/{path}.md"}
            for key, path in SPECS.items()]


def write_plan(f, pin=PIN):
    contracts = records()
    for item in contracts:
        item["sha256"] = hashlib.sha256(item["id"].encode("ascii")).hexdigest()
    design = dict(repository="IzuLoom/Korda-Design", branch="SignalR", state="candidate",
                  commit=pin, contracts=contracts)
    nodes = []
    cases = {"SR-B01": "build.md", "SR-C06": "runtime.md", "SR-S03": "spring.md"}
    for name, deps, acceptance, scope, ids, checks in (
        ("SR-BUILD", [], [], "settings.gradle.kts", ["SR-ARCH"], ["SR-B01"]),
        ("SR-CORE", ["SR-BUILD"], [], "modules/core/src/", list(SPECS), ["SR-B01"]),
        ("SR-CI", [], ["SR-BUILD"], ".github/workflows/ci.yml", ["SR-ARCH"], ["SR-B01"]),
        ("SR-ACCEPT", [], ["SR-CORE", "SR-CI"], "tests/runner/", ["SR-LAB"], ["SR-B01", "SR-C06"]),
        ("SR-NATIVE", [], ["SR-CORE"], "tests/native/", ["SR-SPRING"], ["SR-S03"]),
    ):
        path = f"docs/signalr/tasks/{name}.md"
        nodes.append(dict(id=name, title="Fixture", status="planned_candidate", packet=path,
                          start_dependencies=deps, acceptance_dependencies=acceptance, write_scopes=[scope],
                          contracts=ids, validation=checks))
        links = [f"- [{key} revision 1](https://github.com/IzuLoom/Korda-Design/blob/{pin}/docs/signalr/{SPECS[key]}.md)"
                 for key in ids]
        links.extend(f"[{case}](../acceptance/{cases[case]})" for case in checks)
        f.write(path, f"# {name} · Fixture\nDesign commit `{pin}`\n"
                f"Start dependencies `{', '.join(deps) or 'none'}`\n"
                f"Acceptance dependencies `{', '.join(acceptance) or 'none'}`\n"
                f"Write scopes `{scope}`\nValidation `{', '.join(checks)}`\n"
                + "\n".join(links) + "\n")
    f.write(GRAPH, json.dumps(dict(schema_version=1, direction="SignalR-Java-01",
                                   implementation_authorized=False, design=design, nodes=nodes)))
    f.write("docs/signalr/README.md", "[Graph](implementation-graph.json)\n")
    f.write("docs/signalr/acceptance/README.md", "[Build](build.md)\n")
    for case, filename in cases.items():
        f.write(f"docs/signalr/acceptance/{filename}", f"## {case} · Verify\n")
    f.write("docs/signalr/reviews/review.md", "[Input](../acceptance/build.md)\n")
    f.write(HANDOFF, f"# Current fixture\nDesign commit `{pin}`\n")
