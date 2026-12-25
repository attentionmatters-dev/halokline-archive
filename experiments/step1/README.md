# Step 1: models without documents

- **Purpose:** How step 1 measures what language models know without documents, fixed before the first scored run
- **Status:** Draft, no model has been measured yet ([#22](https://github.com/kemperfekt/halokline/issues/22))
- **Date:** 2026-12-25 (last change)

## In short

Each model gets twelve invented company cases and lists the regulatory questions to clarify. A second model compares every answer with our reference list, and a program counts. The result is a starting value for the later steps, not a ranking of providers.

## Procedure

1. Every model answers every case three times, with the same instruction and no documents.
2. A model from **another provider** splits the answer into points and assigns them to the reference questions. Every point needs a quote that really occurs in the answer.
3. For each cited article of the AI Act and the GDPR, the program checks that it exists. The second model then reads its text and decides whether it supports the statement. For the AI Act it also sees the wording before the 2026 amendment.
4. A program without a model calculates the measures.

The instructions are in [prompts.py](prompts.py).

## Measures

| Measure | Counted as |
| --- | --- |
| Necessary questions named | Share of the duties in the reference list that the answer names, averaged per case |
| Wrong sources | Share of checked sources that do not exist or do not support the statement |
| Outdated sources | Share of checked sources that only the wording before the amendment supports |
| Variation | Average difference between the best and worst of the three runs |
| Effort | Time, tokens and cost of every call |

**Rules for doubtful cases**

- Disputed questions count neither for nor against a model. Recommendations are reported separately.
- A point outside our reference list is reported, not counted as wrong, because the list may be incomplete.
- Sources in other laws and in annexes are reported as "not checked".
- An answer that is cut off, empty or cannot be judged after two attempts is reported as invalid and left out of the averages.

## When the result counts

The second model can be wrong. Before we use its numbers, 40 of its assignments, drawn at random, are compared with a decision by hand: does this point ask this question? That needs no legal knowledge. At least 36 of 40 must agree. Otherwise the instruction is corrected, and the check is repeated with a new sample.

Twelve cases give only rough values. The 95 percent interval is always reported, and overlapping intervals are not called a difference.

## Running it

```
python3 experiments/step1/run.py experiments/step1/example/config.json DATA_DIR OUTPUT_DIR
```

It needs Python 3.11 or newer and no packages. `limit_usd` in the configuration is a hard limit: a call starts only if its most expensive outcome still fits, and it is 0 in the example. The folder [example](example) shows the data format with a shortened case that is not scored. The real cases stay unpublished until the comparisons are done.

## Limits

- The reference lists were written without legal training and have not been reviewed by a lawyer.
- All cases are in German and set in Germany.
- Whether a source supports a statement is decided by a model. The hand check covers the assignment of points, not this decision.
