# Halokline

**Which questions do I have to answer before my company runs AI on its own platform?**

An IT manager who introduces AI meets several sets of rules at once: the European AI Act, data protection law and the security requirements of the German Federal Office for Information Security (BSI). Reading them is possible, but it does not tell you which questions apply to your own case. Halokline builds a dialogue that creates this list, names the source for every point, and measures which language model technique suits which part of the work.

## How it works

The dialogue asks a few general questions, for example what the AI is used for and whether it decides about people. It needs neither a company name nor configuration files. The answer is a list of questions to clarify, each with the reason and the passage it comes from.

Some points can be checked technically. For these, the dialogue hands out automated checks (policy as code) that a team runs on its own systems, so the results stay there. The checks start with Kubernetes, while the list of questions applies to any platform.

One example: the BSI asks to restrict the execution of unauthorised applications. On Kubernetes, this can become a rule that only admits software from an approved source. The rule counts as working only if a test system rejects a foreign image and still admits an approved one.

## Scenarios

The same example cases run through all scenarios, so that the techniques can be compared.

| Scenario | Question | Status |
| --- | --- | --- |
| Models without documents | How much do language models already know, and how often are they wrong? | Next |
| Retrieval-augmented generation (RAG) | When does looking things up beat reading the full text? | Planned |
| Self-hosted model | What does running an open model yourself cost in quality and time? | Planned |
| Fine-tuning | Does a small model learn to write checks that pass tests it has never seen? | Planned |
| Checks to take away | Do the checks find the faults we built into the example systems? | Planned |

Each finished scenario links to its data, method and results, including what did not work. No results have been published yet.

## What this is not

Halokline is a learning and research project and gives no legal advice. It shows which questions to ask and where the rules are written, but it does not decide whether a system is allowed. Answers can be wrong, which is why every one names its source.

## How we work

I set the goals and decide, and Claude does the engineering. Every change goes through a pull request with automated checks.

- [Project plan](docs/project-plan.md) and [research agenda](docs/research-agenda.md)
- [Hypotheses](docs/hypotheses.md) and [quality goals](docs/quality.md)
- [Contribution guide](CONTRIBUTING.md), [agent instructions](CLAUDE.md) and [shared building blocks](docs/factory.md)

## License

Code is licensed under MIT, see [LICENSE](LICENSE). Texts from the BSI and material derived from them will be kept separately under CC BY-SA 4.0.
