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

## Install

Run the command for your agent in a terminal. Each installs the complete skill globally; no other agent is required.

### Codex

```sh
npx skills add mb-mal/tsingular-skills --skill multilayer-ontology -g -a codex
```

Start a new session and use `$multilayer-ontology`.

### OpenCode

```sh
npx skills add mb-mal/tsingular-skills --skill multilayer-ontology -g -a opencode
```

Start a new session and use `@multilayer-ontology`.

### Hermes Agent

```sh
hermes skills install mb-mal/tsingular-skills/multilayer-ontology-skill/multilayer-ontology
```

Start a new session and use `/multilayer-ontology`.

### Claude Code

```sh
npx skills add mb-mal/tsingular-skills --skill multilayer-ontology -g -a claude-code
```

Start a new session and use `/multilayer-ontology`.

### Cursor

```sh
npx skills add mb-mal/tsingular-skills --skill multilayer-ontology -g -a cursor
```

In a new Agent chat, type `/` and select `multilayer-ontology`.

For other agents, run `npx skills add mb-mal/tsingular-skills --skill multilayer-ontology` and choose your agent. The [skills CLI](https://github.com/vercel-labs/skills) requires Node.js 22.20 or newer.

**Verification:** The package was discovered through `npx skills add mb-mal/tsingular-skills --list`; Hermes' native `skills inspect` found all seven files. The skill was tested in OpenCode 2.6.7 and Hermes Agent 1.1.2 with a local Qwen model using the previous manual installation. Native install commands have not yet been end-to-end tested.

## Try it

Load the skill in your chosen agent, then give it a task. These prompts work independently of the client.

**[Engineering](multilayer-ontology-skill/multilayer-ontology/references/engineering.md)**

> Trace each release requirement in the attached spec to an implementation, a test and a recorded result. Show which requirements have a test but lack a recorded result. Cite each source.

**[Storytelling and learning](multilayer-ontology-skill/multilayer-ontology/references/narrative-and-learning.md)**

> Map the events in this screenplay in story order and scene order. Flag decisions that depend on information a character only learns later. Keep audience knowledge separate.

**Quick verification**

> What is the title of workflow step 2? Requirement R has a test T scheduled for Friday. Show two typed links. Is there evidence that R passed?

Expect "Define the semantic spine", a link between R and T, and a schedule for T. A planned test leaves the outcome unknown. Model calls may incur charges.

## Check a graph

From the installed skill directory, run the bundled [Python checker](multilayer-ontology-skill/multilayer-ontology/scripts/check_graph.py).
It uses only the standard library. The self-test checks a valid graph, eight
deliberate violations and a warning for unknown timing.

```sh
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
