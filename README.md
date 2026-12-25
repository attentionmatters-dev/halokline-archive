# Halokline

**Local Intelligence & LLM Engineering**

Applied research into language models, inference, model adaptation, evaluation and production-oriented AI architectures.

## Mission
Explore how language models can be selected, operated, adapted, evaluated and integrated through reproducible experiments and professional engineering. Start with existing Apple Silicon hardware (M1, 16 GB unified memory). The first research project examines how a domain-specific AI assistant is designed, evaluated and operated on an existing knowledge base, with WuffChat as the case ([#18](https://github.com/kemperfekt/halokline/issues/18)).

## Delivery
Short, outcome-oriented increments without a fixed cadence; a continuously prioritized GitHub issue backlog; review of objectives and constraints. Research, engineering and knowledge transfer progress together. Adopt the shared engineering baseline from [fruehlux](https://github.com/kemperfekt/fruehlux/blob/main/docs/factory.md), with research-specific quality goals. All subsequent file changes require branches and pull requests with owner approval before merge.

## Status
Governance and the shared CI baseline are in place (commit hygiene, pull request titles, action pins, file size, secret scan; `tools/check.sh`). The first research project is selected and starts with an audit of the existing WuffChat knowledge base and evaluation. No experiment has run yet; checks for code and evaluations follow with the first code (#2). No benchmark or production-readiness claims are made.

## Working documents
- [Agent instructions](CLAUDE.md)
- [Delivery workflow](CONTRIBUTING.md)
- [Factory baseline](docs/factory.md)
- [Quality strategy](docs/quality.md)
- [Research agenda](docs/research-agenda.md)
- [Hypotheses](docs/hypotheses.md)

## License
MIT, see [LICENSE](LICENSE).
