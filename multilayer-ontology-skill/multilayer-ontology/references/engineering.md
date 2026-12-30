# Engineering, projects and research

## Layer design

Choose layers by the behaviors the ontology must support, not by a fixed checklist. Where relevant:
- Requirements, constraints, stakeholder intent, assumptions, acceptance criteria; distinguish goal from method and success metric.
- Physical or digital assets, resources, materials, interfaces, topology; components have stable IDs independent of display names.
- Process: typed flows of material, information, energy, money, authority; P&ID/BPMN/control diagrams are views with explicit flow units and direction, not proof of runtime behavior.
- Dependencies, configuration, deployment, environment, versions; distinguish declared dependency from actual use.
- Runtime transitions, event clocks, agent handoffs, signals, failures, retry/compensation and responsibility.
- Work packages, milestones, resources, capabilities, observed duration and dependencies; distinguish scheduled vs actual, resource contention vs logical dependency, owner vs executing agent.
- Evidence: requirements → design → implementation artifact/version → test case/result → source. Maintain evidence provenance and verification status; requirement satisfaction is distinct from merely having a test.
- Risks: failure mode → trigger → violated invariant → impact → detection → mitigation → recovery. Include anti-goals and adversarial interpretations.

## Matrix, not a pipeline

Model the same subsystem from multiple methodological viewpoints. An ontology node can integrate a control diagram and its observable behavior, constraints, formal properties and tests; cross-layer edges encode actual evidence, dependencies and mutual checks. Use horizontal projections across methods, vertical decomposition (system → subsystem → component → operation), and cross-scale edges. Method A supporting B and method B constraining A is valid only if the support has independent grounds; don't make circular validation self-certifying.

For a bridge-like dependency network, model what each support connects, load direction and failure conditions, then derive the view. A drawing or analogy is not a proof of mechanics. For a physical model, label coordinate frames, dimensional units, limits, reference pose and simulation validity. For a software project, derive behavior from source, runtime evidence and tests, never directory or function names alone.

## Assurance and mutation

For a task whose stakes justify formal checks, encode hard constraints in appropriate tools (SHACL for graph shapes, Z3 for satisfiability and counterexamples, Lean for precise mathematical theorems, model checker for state exploration and liveness). Record what maps to each property, assumptions, scope, result, and independent evidence. Mutation tests should inject meaningful violations: missing coverage, incompatible units, orphan critical entity, swapped relation, conflicting time, false causal assumption, wrong root requirement. Logical fallacy injection tests the correctness of interpretation of the original task independently of implementation correctness. If verification finds a counterexample, repair the semantic or implementation candidate and repeat only necessary checks, retaining mandatory invariants.

## Example competency questions

- Which source, governing requirement, component, check and observed evidence support a particular accepted result?
- What stops a failure spreading through a feedback path? Which path is compensation rather than prevention?
- If an interface or source changes, what artifacts, tests and claims must be reconsidered?
- Which blockers prevent a milestone, and which resources constrain independent work?
- Which result is observed, explicitly derived, or only intended? What would falsify it?

Prefer a graph that answers these to one that merely visualizes thousands of nodes.
