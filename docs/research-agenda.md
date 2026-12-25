# Research agenda

- **Purpose:** The current research direction, the order of work and what is deferred.
- **Status:** Current
- **Date:** 2026-12-25 (last change)

## Current direction

**Domain-specific LLM engineering with WuffChat** ([#18](https://github.com/kemperfekt/halokline/issues/18), selected by the owner on 2026-12-25). How is an AI assistant designed, evaluated and operated on an existing knowledge base, and which trade-offs in quality, grounding, latency, cost and data control follow from the architecture?

The issue is the project brief. This page only gives the order of work:

1. **Audit:** knowledge base, runtime contract and evaluation of WuffChat at a fixed commit, with data rights and access limits.
2. **Baseline and protocol:** a small, reproducible baseline, a held-out set and the decision rule, agreed before any comparison.
3. **Knowledge access:** full context compared with retrieval-augmented generation (RAG) on the same corpus and model.
4. **Model operation:** a self-hosted open-weight model compared on the same task (#4).
5. **Adaptation:** fine-tuning only if a measured gap in behaviour justifies it.

Each step starts only when the result of the previous one supports it. Knowledge access and model behaviour are never changed in the same comparison.

## Boundaries

- The WuffChat source repository [kemperfekt/dogbot](https://github.com/kemperfekt/dogbot) is read-only.
- Other corpora are separate and need the owner's approval of purpose, rights and access before use.
- No model, runtime, provider or paid resource is committed. Work starts on the existing M1 hardware.

## Method

CRISP-DM (Cross-Industry Standard Process for Data Mining), applied iteratively and in proportion. Compare alternatives on common tasks, disclose limitations and record unsuccessful experiments.

## Deferred

- **Intelligent job matching with klarflux** ([#3](https://github.com/kemperfekt/halokline/issues/3)): the data audit of 2026-12-25 found the existing data insufficient for a trustworthy model comparison. The findings stay in the issue.
- **Metric-driven prompt optimization with DSPy** (#7): useful once a baseline and a metric exist.
