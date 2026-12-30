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

## Installation

Choose your agent. Each section is complete on its own. You need Git, Python 3 and the chosen agent. No other agent is required.

Each install command copies the whole skill, including its references and validator. If the repository is already cloned, use your existing checkout. If the destination exists, compare it before updating; the copy command intentionally does not overwrite it.

### Codex

```sh
git clone https://github.com/mb-mal/tsingular-skills.git
cd tsingular-skills
python -c "from pathlib import Path; from shutil import copytree; copytree('multilayer-ontology-skill/multilayer-ontology', Path.home() / '.agents/skills/multilayer-ontology')"
```

Open a new session and select `$multilayer-ontology`.

[Documentation](https://developers.openai.com/codex/skills/). Installation command checked; model invocation not tested in this repository's compatibility test.

### OpenCode

```sh
git clone https://github.com/mb-mal/tsingular-skills.git
cd tsingular-skills
python -c "from pathlib import Path; from shutil import copytree; copytree('multilayer-ontology-skill/multilayer-ontology', Path.home() / '.config/opencode/skills/multilayer-ontology')"
opencode api skill.list | python -c "import json,sys; print([s['id'] for s in json.load(sys.stdin)['data'] if s['id']=='multilayer-ontology'])"
```

Expect `['multilayer-ontology']`. In a new session, mention `@multilayer-ontology` and ask the agent to load it.

[Documentation](https://opencode.ai/docs/skills/). Tested on OpenCode 2.6.7 with a local Qwen model.

### Hermes Agent

```sh
git clone https://github.com/mb-mal/tsingular-skills.git
cd tsingular-skills
python -c "import os; from pathlib import Path; from shutil import copytree; copytree('multilayer-ontology-skill/multilayer-ontology', Path(os.environ.get('HERMES_HOME') or Path.home() / '.hermes') / 'skills/multilayer-ontology')"
hermes skills list
```

Expect `multilayer-ontology` to be enabled. Start a new session using `/multilayer-ontology`, or run `hermes chat -s multilayer-ontology`. For a named profile, set `HERMES_HOME` to that profile's directory before installing.

[Documentation](https://hermesagent.com/docs/user-guide/features/skills). Tested on Hermes Agent 1.1.2 using an isolated profile and a local Qwen model.

### Claude Code

```sh
git clone https://github.com/mb-mal/tsingular-skills.git
cd tsingular-skills
python -c "from pathlib import Path; from shutil import copytree; copytree('multilayer-ontology-skill/multilayer-ontology', Path.home() / '.claude/skills/multilayer-ontology')"
```

Open a new session and type `/multilayer-ontology`.

[Documentation](https://code.claude.com/docs/en/skills). Instructions based on documentation; runtime not tested.

### Cursor

```sh
git clone https://github.com/mb-mal/tsingular-skills.git
cd tsingular-skills
python -c "from pathlib import Path; from shutil import copytree; copytree('multilayer-ontology-skill/multilayer-ontology', Path.home() / '.cursor/skills/multilayer-ontology')"
```

In Agent chat, type `/` and select `multilayer-ontology`.

[Documentation](https://cursor.com/docs/context/skills). Instructions based on documentation; runtime not tested.

### Other compatible agents

Clone the repository and copy the directory `multilayer-ontology-skill/multilayer-ontology/` intact to your agent's skills directory. Load the skill according to that agent's documentation. The package follows the [Agent Skills specification](https://agentskills.io/specification).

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
