# Research agenda

- **Purpose:** The current research direction, the order of work and what is deferred.
- **Status:** Current
- **Date:** 2026-12-25 (last change)

## Current direction

**Regulatory questions for AI platforms** ([#20](https://github.com/kemperfekt/halokline/issues/20), selected by the owner on 2026-12-25). Which language model technique suits which part of the work when a dialogue tells IT managers what they have to clarify before introducing AI?

The [project plan](project-plan.md) describes the case, the steps and the measures. The order of work:

1. **Models without documents:** example cases, reference lists and starting values.
2. **Knowledge access:** full text compared with retrieval-augmented generation (RAG).
3. **Model operation:** an open model, run locally and on a rented machine (#4).
4. **Adaptation:** a small model fine-tuned to write checks.
5. **Policy as code:** checks to take away and a dialogue with limited access.

Each step starts only after the owner has seen the result of the previous one. Knowledge access and model behaviour are never changed in the same comparison.

## Boundaries

- The dialogue gives no legal advice and never decides whether a system is allowed.
- Only invented example systems are used, no real configurations.
- No model, runtime, provider or paid resource is committed. Spending needs the owner's approval before each step.

## Method

CRISP-DM (Cross-Industry Standard Process for Data Mining), applied iteratively and in proportion. Compare alternatives on common tasks, disclose limitations and record unsuccessful experiments.

## Deferred

- **Domain-specific assistant with WuffChat** ([#18](https://github.com/kemperfekt/halokline/issues/18)): the audit is done and stays in the issue. Its knowledge base is small enough for full context, so retrieval would add little there.
- **Intelligent job matching with klarflux** ([#3](https://github.com/kemperfekt/halokline/issues/3)): the data audit of 2026-12-25 found the existing data insufficient for a trustworthy model comparison. The findings stay in the issue.
- **Metric-driven prompt optimization with DSPy** (#7): useful once a baseline and a metric exist.
