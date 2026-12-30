#!/usr/bin/env python3
"""Small deterministic checker for the documented multilayer JSON-LD profile."""
import argparse
import copy
import json
import math
import sys

STATUSES = {"observed", "asserted", "derived", "hypothetical", "planned", "fictional", "unknown"}
EVIDENCE_TYPES = {"Evidence", "Source"}

def rid(value):
    if isinstance(value, str):
        return value
    if isinstance(value, dict):
        return value.get("@id")
    return None

def types(node):
    value = node.get("@type", [])
    return {value} if isinstance(value, str) else set(value) if isinstance(value, list) and all(isinstance(x, str) for x in value) else set()

def list_ids(v):
    return [rid(x) for x in v] if isinstance(v, list) else None

def number(x):
    return isinstance(x, (float, int)) and not isinstance(x, bool) and math.isfinite(x)

def find_cycle(adj):
    # Iterative DFS: large dependency chains do not overflow the Python stack.
    seen, active = set(), set()
    for start in adj:
        if start in seen:
            continue
        seen.add(start)
        active.add(start)
        stack = [(start, iter(adj.get(start, ())))]
        while stack:
            u, it = stack[-1]
            v = next(it, None)
            if v is None:
                active.remove(u)
                stack.pop()
            elif v in active:
                return True
            elif v not in seen:
                seen.add(v)
                active.add(v)
                stack.append((v, iter(adj.get(v, ()))))
    return False

def check(doc, contract):
    errors, warnings = [], []
    def error(code, where):
        errors.append({"code": code, "where": where})
    def warn(code, where):
        warnings.append({"code": code, "where": where})
    if not isinstance(doc, dict) or not isinstance(doc.get("@graph"), list) or not isinstance(contract, dict):
        raise ValueError("Expected JSON-LD @graph array and contract object")
    if "@context" not in doc:
        error("missing-context", "document")
    layers = contract.get("layers", [])
    predicates = contract.get("relations", {})
    reqs = contract.get("requiredOutgoing", [])
    if not isinstance(layers, list) or not all(isinstance(x, str) for x in layers) or not isinstance(predicates, dict) or not all(isinstance(v, dict) for v in predicates.values()) or not isinstance(reqs, list):
        raise ValueError("Invalid contract structure")
    nodes, edges, indexed, times, counts = {}, [], {}, {}, {}
    for n in doc["@graph"]:
        if not isinstance(n, dict):
            error("record-not-object", "graph")
            continue
        ident = n.get("@id")
        if not isinstance(ident, str) or not ident.strip():
            error("missing-id", "graph")
            continue
        if ident in indexed:
            error("duplicate-id", ident)
            continue
        indexed[ident] = n
        ts = types(n)
        if not ts:
            error("missing-type", ident)
        if "Relationship" in ts:
            edges.append(n)
        else:
            nodes[ident] = n
        ls = n.get("layers", [])
        if not isinstance(ls, list) or not all(isinstance(x, str) and x in layers for x in ls):
            error("unknown-layer", ident)
        if "status" in n and (not isinstance(n["status"], str) or n["status"] not in STATUSES):
            error("unknown-status", ident)
        if "times" in n and not isinstance(n["times"], list):
            error("invalid-time-array", ident)
        for t in n.get("times", []) if isinstance(n.get("times", []), list) else []:
            if not isinstance(t, dict) or not isinstance(t.get("axis"), str) or not isinstance(t.get("unit"), str):
                error("invalid-time", ident)
                continue
            key = (ident, t["axis"])
            if key in times:
                error("duplicate-time-axis", ident)
                continue
            times[key] = t
            for k in ("start", "end"):
                if k in t and not number(t[k]):
                    error("invalid-time-bound", ident)
            if number(t.get("start")) and number(t.get("end")) and t["start"] > t["end"]:
                error("inverted-interval", ident)
    provenance = {}
    for ident, n in indexed.items():
        status = n.get("status")
        ev = list_ids(n.get("evidence", []))
        premises = list_ids(n.get("premises", []))
        if ev is None or premises is None:
            error("invalid-provenance-list", ident)
            continue
        for e in ev:
            if not isinstance(e, str) or e not in nodes or not (types(nodes[e]) & EVIDENCE_TYPES):
                error("invalid-evidence", ident)
        for p in premises:
            if not isinstance(p, str) or p not in indexed or p == ident:
                error("invalid-premise", ident)
            else:
                provenance.setdefault(ident, []).append(p)
        if contract.get("requireEvidence") and status in ("observed", "asserted", "derived"):
            if not ev and (status != "derived" or not premises):
                error("missing-evidence", ident)
    if find_cycle(provenance):
        error("circular-justification", "premises")

    adj = {}
    for e in edges:
        ident = e["@id"]
        a, p, b = (rid(e.get(k)) for k in ("subject", "predicate", "object"))
        if not all(isinstance(x, str) for x in (a, p, b)):
            error("invalid-relationship", ident)
            continue
        if a not in nodes or b not in nodes:
            error("dangling-endpoint", ident)
            continue
        if p not in predicates:
            error("unknown-predicate", ident)
            continue
        rule = predicates[p]
        domain, range_ = rule.get("domain", []), rule.get("range", [])
        if not isinstance(domain, list) or not isinstance(range_, list) or not all(isinstance(t, str) for t in domain + range_):
            raise ValueError("domain/range must be lists of type strings")
        if domain and not (types(nodes[a]) & set(domain)):
            error("domain", ident)
        if range_ and not (types(nodes[b]) & set(range_)):
            error("range", ident)
        counts[(a, p)] = counts.get((a, p), 0) + 1
        if rule.get("acyclic"):
            adj.setdefault(p, {}).setdefault(a, []).append(b)
        if rule.get("sameScenario"):
            sa, sb = nodes[a].get("scenario"), nodes[b].get("scenario")
            if sa and sb and sa != sb:
                error("scenario-crossing", ident)
        if rule.get("temporalOrder"):
            tr = rule["temporalOrder"]
            if not isinstance(tr, dict) or not isinstance(tr.get("axis"), str) or tr.get("mode") != "end-before-start":
                raise ValueError("Unsupported temporalOrder rule")
            ta, tb = times.get((a, tr["axis"])), times.get((b, tr["axis"]))
            if not ta or not tb or not number(ta.get("end")) or not number(tb.get("start")):
                warn("temporal-order-unknown", ident)
            elif ta["unit"] != tb["unit"]:
                warn("incomparable-time-units", ident)
            elif ta["end"] > tb["start"]:
                error("temporal-order", ident)
    for p, graph in adj.items():
        if find_cycle(graph):
            error("forbidden-cycle", p)
    for req in reqs:
        if not isinstance(req, dict) or not isinstance(req.get("type"), str) or req.get("predicate") not in predicates:
            raise ValueError("Invalid requiredOutgoing entry")
        minimum, maximum = req.get("min", 0), req.get("max")
        if not isinstance(minimum, int) or minimum < 0 or maximum is not None and (not isinstance(maximum, int) or maximum < minimum):
            raise ValueError("Invalid cardinality")
        for ident, n in nodes.items():
            if req["type"] in types(n):
                c = counts.get((ident, req["predicate"]), 0)
                if c < minimum or maximum is not None and c > maximum:
                    error("cardinality", ident + " " + req["predicate"])
    return {"nodes": len(nodes), "relationships": len(edges), "errors": errors, "warnings": warnings}

def self_test():
    doc = {"@context": {"ex":"https://example.org/"}, "@graph": [
        {"@id":"ex:a","@type":"Task","layers":["work"],"times":[{"axis":"story","unit":"s","start":0,"end":1}]},
        {"@id":"ex:b","@type":["Task","VerificationTask"],"layers":["work"],"times":[{"axis":"story","unit":"s","start":1,"end":2}]},
        {"@id":"ex:e","@type":"Evidence","layers":["evidence"]},
        {"@id":"ex:r","@type":"Relationship","subject":"ex:a","predicate":"ex:before","object":"ex:b","status":"asserted","evidence":["ex:e"]},
        {"@id":"ex:t","@type":"Test","layers":["assurance"]},
        {"@id":"ex:r2","@type":"Relationship","subject":"ex:b","predicate":"ex:verifiedBy","object":"ex:t"}
    ]}
    contract = {"layers":["work","evidence","assurance"],
                "relations":{"ex:before":{"domain":["Task"],"range":["Task"],"acyclic":True,"temporalOrder":{"axis":"story","mode":"end-before-start"}},
                             "ex:verifiedBy":{"domain":["Task"],"range":["Test"]}},
                "requiredOutgoing":[{"type":"VerificationTask","predicate":"ex:verifiedBy","min":1}, {"type":"Test","predicate":"ex:verifiedBy","min":0,"max":0}],
                "requireEvidence":True}
    assert not check(doc, contract)["errors"]
    tests = []
    def mutation(name, expected, f):
        d, c = copy.deepcopy(doc), copy.deepcopy(contract)
        f(d, c)
        codes = {e["code"] for e in check(d,c)["errors"]}
        assert expected in codes, (name, codes)
        tests.append(name)
    mutation("dangling endpoint","dangling-endpoint",lambda d,c:d["@graph"][3].update(object="ex:missing"))
    mutation("wrong range","range",lambda d,c:d["@graph"][5].update(object="ex:a"))
    mutation("missing coverage","cardinality",lambda d,c:d["@graph"].pop())
    mutation("prerequisite cycle","forbidden-cycle",lambda d,c:d["@graph"].append({"@id":"ex:cycle","@type":"Relationship","subject":"ex:b","predicate":"ex:before","object":"ex:a"}))
    mutation("shifted time","temporal-order",lambda d,c:d["@graph"][1]["times"][0].update(start=0))
    mutation("missing evidence","missing-evidence",lambda d,c:d["@graph"][3].update(evidence=[]))
    mutation("duplicate identity","duplicate-id",lambda d,c:d["@graph"].append(copy.deepcopy(d["@graph"][0])))
    mutation("circular justification","circular-justification",lambda d,c:(d["@graph"][0].update(premises=["ex:b"]),d["@graph"][1].update(premises=["ex:a"])))
    d=copy.deepcopy(doc);d["@graph"][1].pop("times")
    r=check(d,contract)
    assert not r["errors"] and any(w["code"]=="temporal-order-unknown" for w in r["warnings"])
    print(json.dumps({"baseline":"passed","mutations_detected":tests,"unknown_temporal_warning":"passed"},indent=2))
    return 0

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("graph", nargs="?")
    p.add_argument("contract", nargs="?")
    p.add_argument("--self-test", action="store_true")
    p.add_argument("--strict", action="store_true")
    a = p.parse_args()
    if a.self_test:
        return self_test()
    if not a.graph or not a.contract:
        p.error("graph and contract are required unless --self-test")
    try:
        with open(a.graph, encoding="utf-8") as f:
            doc = json.load(f)
        with open(a.contract, encoding="utf-8") as f:
            contract = json.load(f)
        result = check(doc, contract)
    except (OSError, ValueError, TypeError, KeyError) as exc:
        print(json.dumps({"input_error": str(exc)}), file=sys.stderr)
        return 2
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return int(bool(result["errors"] or (a.strict and result["warnings"])))

if __name__ == "__main__":
    sys.exit(main())
