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

Use Git and Python 3. Clone once, then run the copy command for your client
from the checkout root. Each command copies all seven files and stops if the
destination exists. If you already have the skill, compare the copies before
updating. Avoid multiple copies with the same name in one client's search path.

```sh
git clone https://github.com/mb-mal/tsingular-skills.git
cd tsingular-skills
```

The outer folder groups the collection entry. The inner folder matches
the [Agent Skills name](https://agentskills.io/specification). For any other
compatible client, copy that inner directory intact into its skills directory.

### OpenCode

Install in the default [OpenCode skills directory](https://opencode.ai/docs/skills/).
If you already installed the Codex copy below, check discovery first.
OpenCode can also read `~/.agents/skills`.

```sh
python -c "from pathlib import Path; from shutil import copytree; copytree('multilayer-ontology-skill/multilayer-ontology', Path.home() / '.config/opencode/skills/multilayer-ontology')"
```

In OpenCode 2.6.7, check discovery from a terminal with the following command.
If the service has just started, give it a moment and repeat the check.

```sh
opencode api skill.list | python -c "import json,sys; print([s['id'] for s in json.load(sys.stdin)['data'] if s['id']=='multilayer-ontology'])"
```

Expect `['multilayer-ontology']`. In a new chat, mention
`@multilayer-ontology` and ask the agent to load the skill. Look for a
completed `skill` tool call with that ID. Agent permissions can restrict loading.

### Hermes Agent

Use the [Hermes skills directory](https://hermesagent.com/docs/user-guide/features/skills)
for the intended profile. Run this in a shell where `HERMES_HOME` points
to that profile. If unset, the command assumes the default `~/.hermes`.
Check the location first, especially on Windows or with named profiles.

```sh
python -c "import os; from pathlib import Path; from shutil import copytree; copytree('multilayer-ontology-skill/multilayer-ontology', Path(os.environ.get('HERMES_HOME') or Path.home() / '.hermes') / 'skills/multilayer-ontology')"
hermes skills list
```

Look for `multilayer-ontology` with status `enabled`. Start a fresh
session and type `/multilayer-ontology` followed by your request, or preload
the instructions with `hermes chat -s multilayer-ontology`.

### Verify with a small example

After loading the skill, ask the following using your configured model.
Model calls may incur charges.

> What is the title of workflow step 2? Requirement R has a test T scheduled
> for Friday. Show two typed links. Is there evidence that R passed?

Look for "Define the semantic spine", a link between R and T and a schedule
for T. A planned test leaves the outcome unknown. This checks that the
agent can use the instructions. Run the separate checker below to validate
a graph file.

On Windows, OpenCode 2.6.7 and Hermes Agent 1.1.2 both loaded the skill
and answered this example with a local Qwen model. Hermes used an isolated
test profile with the same seven files. The Codex copy command was checked
separately without running a Codex model session.

### Codex

Install in the [personal skills directory](https://developers.openai.com/codex/skills/).

```sh
python -c "from pathlib import Path; from shutil import copytree; copytree('multilayer-ontology-skill/multilayer-ontology', Path.home() / '.agents/skills/multilayer-ontology')"
```

Select `$multilayer-ontology` in Codex. If it does not appear, restart Codex.

### Other clients

These locations and invocation methods come from the client documentation.
They have not been tested here.

| Client | Copy the inner folder to | Invoke |
| --- | --- | --- |
| [Claude Code](https://code.claude.com/docs/en/skills) | `~/.claude/skills/multilayer-ontology/` | `/multilayer-ontology` |
| [Cursor local agent](https://cursor.com/docs/context/skills) | `~/.cursor/skills/multilayer-ontology/` | Type `/` and search for the skill in Agent chat |

## Try it

These prompts use the Codex prefix. In other clients, use the invocation
method above and keep the rest of the prompt.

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
