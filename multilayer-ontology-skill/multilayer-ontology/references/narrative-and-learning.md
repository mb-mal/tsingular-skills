# Narrative and learning graphs

## A. Narrative ontology and dual time

Use a Temporal Narrative Knowledge Graph (TNKG) as a design pattern, not as a claim about a standard. Keep world or story time (event occurrence, state validity) separate from discourse time (order and timing of revelation to the reader/viewer). Either can contain intervals, partial orders, uncertainty, parallel branches, flashbacks, anticipation and alternate scenarios.

Recommended layers:
- World: locations, history, objects, rules of the world, spatial relations.
- Characters: identity, roles, relationships, wants, beliefs, commitments, fears, abilities, resources, constraints and changes.
- Plot: events, participants, triggers, choices, consequences, causal evidence, conflicts and resolutions.
- Dramaturgy: arcs and subplots; setup/payoff, resistance/choice/consequence, tension, climax; distinguish scenes from events.
- Meaning: themes, questions, motifs, symbols, values, argument and changes in interpretation. A theme is not a physical object or factual assertion.
- Epistemic: who knows, believes, suspects, is misled or can infer what, when and on what evidence. Preserve differences between belief and truth, character knowledge and narrator/audience knowledge.
- Representation: scene/shot/chapter, viewpoint, delivery mode, spoken or written content, visual/audio evidence.

Model facts of the fictional world as fictional in the external context. Use an explicit unreliable narrator/POV when relevant; an assertion may be believed by one character but false in the world. For alternate endings or branches, share canon where justified and keep diverging states in their own branch.

Example: the detective finds a key at story time 3, flashback reveals its earlier owner at story time 1, audience discovers this in scene 7, suspect still does not know. The key, events, facts and revelations are separate entities connected by typed edges, not four incompatible dates on one object.

Checks: character knowledge must permit decisions or behavior; motivations can evolve but not jump without cause; continuity of location, object possession, chronology and established world rules; setup/payoff coverage when intentional; causal claims not just adjacency; narrator disclosure not confused with world occurrence. Plot holes, unresolved mysteries and deliberately ambiguous outcomes are different categories. Do not force a formulaic narrative structure or resolve intended ambiguity.

## B. Presentation, teaching, explanatory video

Adopt a narrative-temporal graph extended with epistemic and pedagogical layers. The desired state change is the audience's understanding, not mere slide or scene count.

1. Identify target learners, their plausible prior knowledge, the learning objective, and the observable result that demonstrates understanding. Treat audience assumptions as explicit and revisable.
2. Model key concepts and their prerequisites, definition/meaning, examples, misconceptions, counterexamples and evidence. A prerequisite graph differs from the causal model of the topic; both are useful.
3. Model pedagogical dependencies: concept introduced → demonstrated → applied → checked. A learner being exposed to a claim is not evidence they understand it. Add a separate knowledge-state model with expected and observed knowledge where possible.
4. Define the discourse timeline: result first when explaining news/technical work → why it matters → core mechanism → recursively reveal necessary details. Reuse the user's fractal explanatory style: decompose a node until the target audience can understand it, then rebuild the main insight. Do not expand every node merely because it is possible.
5. Bind each slide or shot to its goal, prerequisite, narration segment, visual evidence, duration and intended understanding. Narration and visuals should complement rather than merely duplicate; for video, synchronize the moment of spoken or revealed concept with the explaining visual. Distinguish the real process timeline from the video's playback timeline; accelerated time, zoom, diagrams and animation are representational rather than evidence of actual timing.
6. Test semantic coherence: no unexplained essential prerequisite, no claim without adequate evidence where factual, no causal leap, no contradictory labels or mismatched narration/visual, no redundant slide without a reason. Use recall or transfer questions as appropriate; avoid presenting a predicted learning outcome as measured.

Example: a video about memory optimization states the measured effect first; map memory bottleneck, representation, compression mechanism, constraints, benchmark setup and result, all on the underlying concept/causality graph. On the timeline reveal each when needed, depict the actual mechanism, and finish with a transfer example. Each explanatory shot must do specific work, not be generic decoration.

Useful view sets: learner prerequisite path; story/discourse timeline; cross-layer map (claim ↔ evidence ↔ explanation ↔ visual); misconception/assessment matrix. Keep slides readable and limit labels to the information a viewer can use at that moment.
