# Status

- **Purpose:** Where the project stands, what is decided and what is open
- **Status:** Current
- **Date:** 2026-12-25 (last change)

## In short

The project is defined and approved. Step 1 of the [project plan](project-plan.md) is being prepared: the example cases are drafted, and the measuring program with its scoring rules is ready. No language model has been measured yet, and no money has been approved.

## Decided

- **Topic:** a dialogue that shows an IT manager which regulatory questions to clarify before introducing AI, each with its source ([#20](https://github.com/kemperfekt/halokline/issues/20)).
- **Plan:** the five steps in the [project plan](project-plan.md) apply unchanged.
- **Boundaries:** no legal advice, and users never have to share their configuration.

## Done

- **First trial of the checks:** ten BSI requirements were drawn at random from 42 preselected candidates. Eight could be turned into a check, four of them only in part. After one faulty rule was corrected, all 31 test cases passed. They ran against a Kubernetes API server and a policy engine, not a full cluster. Claude selected the candidates and rated the result, without independent review.
- **Material for step 1** ([#22](https://github.com/kemperfekt/halokline/issues/22)): twelve invented company cases and a catalogue of 34 questions are drafted. The questions were compared with published checklists from German data protection authorities and chambers of commerce. That comparison added seven questions missing from the first list. Nine of the 34 rest only on the legal text or the BSI requirements so far.
- **Measuring program for step 1:** the [scoring rules](../experiments/step1/README.md) are written down before the first run. The program is tested with canned replies only, not with a real model.

The cases and the catalogue stay unpublished until the comparisons are done. Otherwise models could learn the answers.

## Open

- **Completeness:** nobody with legal training has reviewed the questions. Industry-specific law is missing, and German laws are cited but not yet part of the text collection.
- **Review:** the owner judges whether the lists are useful and clear, not whether they are legally complete. A model from another provider will cross-check them; this has not happened yet.
- **Legal review before publication:** planned, no one is engaged yet.
- **Demand:** the need for guidance is documented, the need for this tool is not. About five IT managers try it after step 2.
- **Cost:** no budget is approved for model calls or rented machines.

## Next

Choose the models for step 1 and estimate the cost. The first measurement with paid models needs the owner's approval of the amount.
