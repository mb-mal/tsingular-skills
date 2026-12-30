# Lightweight JSON-LD validation profile

If the project's graph already has an ontology schema, prefer that schema and its validator. JSON-LD is a serialization, not itself an ontology or proof language. The companion script offers deterministic checks for a small explicit profile when starting a new graph. Use standard RDF/OWL/SHACL where appropriate. Do not introduce the profile just to use the script.

Use a JSON-LD document with a local `@context` mapping the property names for graph consumers and an `@graph` array. A separate versioned contract defines the allowed layers and relation semantics; graph data stays canonical. Use explicit `@id` values (absolute IRIs or compact IRIs with context prefixes). Nodes can have `@type` as a string/list, `label`, `layers` array, `status` (observed, asserted, derived, hypothetical, planned, fictional, unknown; optional for non-claims), `evidence` and `premises` arrays of ID references, and `times` intervals. For a reified relation use `@type: "Relationship"`, `subject`, `predicate`, `object`; these can be ID strings or {"@id": "…"}; define predicate in the contract. Same relation endpoints and predicate can occur in different times or scenarios, but duplicate claims within the same context deserve audit.

Sample graph:
```json
{
  "@context": {
    "ex": "https://example.org/graph/",
    "@vocab": "https://example.org/vocabulary/",
    "subject": {"@type": "@id"},
    "object": {"@type": "@id"},
    "predicate": {"@type": "@id"},
    "evidence": {"@type": "@id"},
    "premises": {"@type": "@id"}
  },
  "@graph": [
    {"@id":"ex:r1","@type":"Requirement","label":"Report verified result","layers":["intent"]},
    {"@id":"ex:t1","@type":"Test","label":"Result has evidence","layers":["assurance"]},
    {"@id":"ex:source1","@type":"Evidence","label":"Requirement specification §4","layers":["evidence"]},
    {"@id":"ex:rel1","@type":"Relationship","subject":"ex:r1","predicate":"ex:verifiedBy","object":"ex:t1","status":"asserted","evidence":["ex:source1"]}
  ]
}
```
Contract:
```json
{
  "layers": ["intent","assurance","evidence"],
  "relations": {
    "ex:verifiedBy": {"domain":["Requirement"],"range":["Test"],"acyclic":true}
  },
  "requiredOutgoing": [
    {"type":"Requirement","predicate":"ex:verifiedBy","min":1}
  ],
  "requireEvidence": true
}
```

A temporal assertion may declare `times: [{"axis":"story","unit":"s","start":4,"end":8}]`. Numeric intervals must be finite and ordered; omit undetermined endpoints rather than fabricating a value. A relation rule `"temporalOrder": {"axis":"story","mode":"end-before-start"}` validates order only when both bounds are known and units agree; report unresolved values as warnings, not as passes. A strict gate can separately require complete temporal knowledge. For mixed scenario memberships, use both `scenario` and explicit world/scenario node if needed; the small checker flags cross-scenario relation only when an explicit predicate rule has `"sameScenario":true` and both endpoints have different nonempty contexts. Relation acyclicity and required outgoing checks can be applied only where logically needed (never to ordinary feedback).

Run:
```sh
python scripts/check_graph.py graph.jsonld contract.json
python scripts/check_graph.py --self-test
```

Exit 0 means the structural checks passed, even if uncertainty warnings remain (use --strict to fail on warnings); exit 1 means check violations; exit 2 means malformed input or invocation. Reports include checks and unknowns. The self-test deliberately mutates a valid graph (dangling endpoint, inverted domain/range, missing coverage, prerequisite cycle, temporal contradiction and missing evidence). No inference engine, ontology expansion, truth checking, general SHACL or formal verification is performed. Treat all successful structural checks as only part of the assurance report.
