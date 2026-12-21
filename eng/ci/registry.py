"""One additive path -> document type -> check registry for independent plans."""
from dataclasses import dataclass


@dataclass(frozen=True)
class DocumentType:
    checks: tuple[str, ...] = ()
    affects: tuple[str, ...] = ()


@dataclass(frozen=True)
class Registration:
    paths: tuple[str, ...]
    types: tuple[str, ...]


@dataclass(frozen=True)
class Check:
    command: tuple[str, ...]
    requirements: tuple[str, ...] = ()


@dataclass(frozen=True)
class IndependentGraph:
    key: str
    path: str
    direction: str
    task_prefix: str
    packet_directory: str
    schema: str = "schemas/independent-graph-v1.schema.json"


INDEPENDENT_GRAPHS = (
    IndependentGraph("mxc", "docs/mxc/implementation-graph.json",
                     "Korda-Mxc-01", "MXC-", "docs/mxc/tasks"),
)

CHECKS = {
    "signalr-plan": Check(("python3", "eng/ci/signalr.py"), ("jsonschema==4.23.0",)),
    "mxc-version-bindings": Check(("python3", "eng/ci/checks.py", "design-inputs"),
                                  ("jsonschema==4.23.0",)),
    "ci-self-test": Check(("python3", "-m", "unittest", "discover", "-s", "eng/ci/tests", "-v"),
                         ("jsonschema==4.23.0",)),
}
TYPES = {
    "prose": DocumentType(),
    "repository-metadata": DocumentType(),
    "design-inputs": DocumentType(("mxc-version-bindings",)),
    "design-input-schema": DocumentType((), ("design-inputs",)),
    "signalr-graph": DocumentType(("signalr-plan",)),
    "signalr-schema": DocumentType(affects=("signalr-graph",)),
    "signalr-roadmap": DocumentType(affects=("signalr-graph",)),
    "signalr-task": DocumentType(affects=("signalr-graph",)),
    "signalr-acceptance": DocumentType(affects=("signalr-graph",)),
    "signalr-review": DocumentType(affects=("signalr-graph",)),
    "signalr-handoff": DocumentType(affects=("signalr-graph",)),
    "ci-tooling": DocumentType(("ci-self-test",), ("signalr-graph",)),
}
REGISTRATIONS = (
    Registration(("docs/signalr/implementation-graph.json",), ("signalr-graph",)),
    Registration(("schemas/signalr-plan-v1.schema.json",), ("signalr-schema",)),
    Registration(("docs/signalr/README.md",), ("signalr-roadmap",)),
    Registration(("docs/signalr/tasks/*.md",), ("signalr-task",)),
    Registration(("docs/signalr/acceptance/*.md",), ("signalr-acceptance",)),
    Registration(("docs/signalr/reviews/*.md",), ("signalr-review",)),
    Registration(("ledger/evidence/batches/SignalR-Java-01/handoff.md",), ("signalr-handoff",)),
    Registration(("docs/mxc/design-inputs.json",), ("design-inputs",)),
    Registration(("schemas/design-inputs-v1.schema.json",), ("design-input-schema",)),
    Registration(("README.md", "AGENTS.md", "CURRENT-PHASE.md", "documentation-policy.md", "docs/*.md",
                  "ledger/*.md", "templates/*.md", "eng/ci/*.md"), ("prose",)),
    Registration(("LICENSE", ".gitignore", ".gitattributes"), ("repository-metadata",)),
    Registration(("eng/ci/*.py", "eng/ci/requirements.txt", "eng/ci/merge-ruleset.json",
                  ".github/workflows/*.yml"), ("ci-tooling",)),
)

for graph in INDEPENDENT_GRAPHS:
    schema_check = f"{graph.key}-graph-schema"
    links_check = f"{graph.key}-task-links"
    nodes_type = f"{graph.key}-task-nodes"
    links_type = f"{graph.key}-task-dependencies"
    packets_type = f"{graph.key}-task-packets"
    schema_type = f"{graph.key}-graph-schema"
    CHECKS[schema_check] = Check(("python3", "eng/ci/checks.py", "independent-schema", graph.key),
                                ("jsonschema==4.23.0",))
    CHECKS[links_check] = Check(("python3", "eng/ci/checks.py", "independent-links", graph.key))
    TYPES[nodes_type] = DocumentType((schema_check,), (links_type, "design-inputs"))
    TYPES[links_type] = DocumentType((links_check,))
    TYPES[packets_type] = DocumentType((), (links_type,))
    TYPES[schema_type] = DocumentType((), (nodes_type,))
    REGISTRATIONS += (
        Registration((graph.path,), (nodes_type, links_type)),
        Registration((graph.packet_directory + "/*.md",), (packets_type,)),
        Registration((graph.schema,), (schema_type,)),
    )
    binding = TYPES["design-inputs"]
    TYPES["design-inputs"] = DocumentType(binding.checks, binding.affects + (links_type,))
    tooling = TYPES["ci-tooling"]
    TYPES["ci-tooling"] = DocumentType(tooling.checks, tooling.affects + (nodes_type,))
