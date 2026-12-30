# TSingular Skills

A collection of agent skills by Mikhail Malyshev.

## [Multilayer Ontology](multilayer-ontology-skill/multilayer-ontology/SKILL.md)

Which requirements have tests, and which have evidence that the tests passed?
Who knew about a discovery before the audience saw it? This skill helps an
agent answer questions like these by linking different views of the same
entities through stable IDs.

Give the agent source material and a decision you need to make. Ask for a
graph, a contract defining its rules, and a report separating observations,
inferences and open questions. For a simple flowchart, skip the ontology.

## Install in Codex

From a directory where you want a new checkout, run the following with Git
and Python 3. It copies the complete skill into your
[personal skills directory](https://developers.openai.com/codex/skills/).
The copy stops if the destination already exists.

```sh
git clone https://github.com/mb-mal/tsingular-skills.git
cd tsingular-skills
python -c "from pathlib import Path; from shutil import copytree; copytree('multilayer-ontology-skill/multilayer-ontology', Path.home() / '.agents/skills/multilayer-ontology')"
```

The outer folder groups the collection entry. The inner folder matches
the [Agent Skills name](https://agentskills.io/specification).
Select `$multilayer-ontology` in Codex. If it does not appear, restart Codex.

## Try it

**[Engineering](multilayer-ontology-skill/multilayer-ontology/references/engineering.md)**

> $multilayer-ontology Trace each release requirement in the attached spec to
> an implementation, a test and a recorded result. Show which requirements
> have a test but lack a recorded result. Cite each source.

**[Storytelling and learning](multilayer-ontology-skill/multilayer-ontology/references/narrative-and-learning.md)**

> $multilayer-ontology Map the events in this screenplay in story order and
> scene order. Flag decisions that depend on information a character only
> learns later. Keep audience knowledge separate.

## Check a graph

From the checkout root, run the bundled [Python checker](multilayer-ontology-skill/multilayer-ontology/scripts/check_graph.py).
It uses only the standard library. The self-test checks a valid graph, eight
deliberate violations and a warning for unknown timing.

```sh
cd multilayer-ontology-skill/multilayer-ontology
python scripts/check_graph.py --self-test
```

Save the two JSON blocks in the [validation guide](multilayer-ontology-skill/multilayer-ontology/references/jsonld-validation.md)
as `graph.jsonld` and `contract.json` in that same directory. Run

```sh
python scripts/check_graph.py graph.jsonld contract.json --strict
```

Expect three nodes, one relationship and no errors or warnings. Delete the
relationship and the checker should report a `cardinality` error because
the requirement no longer links to a test.

Exit code 0 means the configured checks passed. Code 1 signals violations
or, with `--strict`, warnings. Code 2 signals input or usage errors.
The checker works on a small JSON-LD profile. It checks IDs, references,
evidence links and configured rules such as timing and forbidden cycles.
It cannot verify source claims, expand JSON-LD, infer RDF facts or perform
general SHACL validation. Use your project's own validator for other schemas.

## License

[MIT](LICENSE) (c) 2026 Mikhail Malyshev.
