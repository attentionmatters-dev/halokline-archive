# Project plan: questions to clarify for an AI platform

- **Purpose:** What Halokline builds, for whom, in which steps and how each step is measured.
- **Status:** Current, approved by the owner on 2026-12-25 ([#20](https://github.com/kemperfekt/halokline/issues/20))
- **Date:** 2026-12-25 (last change)

Halokline builds a dialogue that shows IT managers which regulatory questions they have to clarify before introducing AI, each with its source. Along the way it measures which language model technique does which part of the work best.

## For whom and how

**The case:** the IT manager of a mid-sized company wants to introduce AI on the company's own platform. They have read about the regulation, but lack a list of the questions they have to answer.

1. **The dialogue asks a few general questions:** what the AI is used for, who develops and who uses it, whether it decides about people, where it runs. It needs neither a company name nor technical details.
2. **It creates the list of questions:** what to clarify, why, from when it applies and where it is written.
3. **It hands out checks for technical points.** The company's own team runs them, and the results stay in the company.

The list applies to any platform. Only the automated checks start with Kubernetes, because they can be tested well there.

The rules are not part of the model but kept in a collection next to it. The collection starts with the AI Act, the General Data Protection Regulation and the BSI requirements (Grundschutz++). NIS-2 and the Data Act can follow.

## Is there a need?

**For guidance yes, for this tool it is not proven yet.** In a [Bitkom survey of September 2026](https://www.bitkom.org/Presse/Presseinformation/Erstmals-nutzt-die-Mehrheit-der-Unternehmen-KI) of 603 companies in Germany with 20 or more employees, 34 percent are checking whether the AI Act affects them. Of the companies that are affected or checking, 89 percent expect high effort. Among companies that do not use AI, 66 percent name legal hurdles and uncertainty as an obstacle. The survey does not ask whether they would use a tool like this one.

| Free offer | What it does | What we did not find there |
| --- | --- | --- |
| [Chatbot of the Austrian AI Service Desk](https://www.rtr.at/rtr/service/ki-servicestelle/chat/technical-documentation.en.html) | Answers questions about the AI Act with RAG and an open model on its own hardware, open source | BSI requirements, technical checks, a published error rate |
| [KI-Compliance Kompass of the Bundesnetzagentur](https://www.ihk.de/hannover/hauptnavigation/innovation/innovation/technologien-trends/industrie-4-0-und-ki2/ki-verordnung-bundesnetzagentur-bietet-tool-zur-orientierung-6798440) | Estimates whether the AI Act applies and which risk class fits | Data protection, BSI requirements, technical checks |
| [Compliance Checker of the European Commission](https://ai-act-service-desk.ec.europa.eu/en/eu-ai-act-compliance-checker) | Leads to the articles that probably apply (beta version) | Other sets of rules, [guidance on how to comply](https://www.zwillgen.com/artificial-intelligence/the-eus-ai-act-compliance-checker-explorer-whats-useful-today-whats-still-come/) |

A chatbot for the AI Act alone would be nothing new. The contribution here is to combine several sets of rules into a personal list of questions, with checks to take away and an openly measured error rate. Our search on 2026-12-25 found no such combination, which does not rule one out. The Austrian chatbot serves as a comparison.

## The five steps

Each step ends with a result that can be shown and with the owner's decision whether and how to continue. All steps use the same invented example cases, such as a customer chatbot and software that screens job applications.

| Step | What we learn | Result | Measure |
| --- | --- | --- | --- |
| 1. Ask models without documents | Measuring quality, comparing models | Example cases with reference lists, starting values for several models | Share of necessary questions that are named, share of wrong or invented statements |
| 2. Connect the documents | RAG, and when the full text in the context is enough | First usable version of the dialogue with sources | Gain over step 1, correct passage, time and cost per answer |
| 3. Run our own model | Operating a model locally and on a rented machine | The same dialogue with an open model | Distance to the best model of step 2, time and cost per answer |
| 4. Fine-tune a small model | Fine-tuning and its limits | A model that writes checks | Tests passed before and after training, on tasks the model has never seen |
| 5. Hand out checks and let people try it | Policy as code | Checks to run yourself and a dialogue with limited access | Built-in faults found, false alarms, feedback from test users |

**Who checks the results:** a test system checks the rules, and a model from another provider cross-checks the answers. The owner reviews samples and the cases where the two disagree.

**Checking the need further:** after step 2, the owner shows the dialogue to about five IT managers.

## Feasibility trial

On 2026-12-25 we tried the automated checks on ten BSI requirements, drawn at random from 42 candidates that Claude had selected as relevant for Kubernetes. The limit for dropping the idea was fewer than six usable ones.

- **Result:** eight of ten can be turned into a sensible check, four of these only in part. This rating has not been reviewed independently.
- **Tests:** 29 of 30 cases behaved as expected in the first run. The remaining one exposed a gap in a rule. After the correction, all 31 cases passed. They ran against a Kubernetes API server and a policy engine, not a complete cluster, so they show which configurations are accepted, not how they behave in operation.
- **AI Act:** only a few duties can be checked on a configuration, above all logging and keeping logs for at least six months, which apply to high-risk systems. Most duties get an answer with a source.

The rules and tests stay unpublished until the comparisons are done, because they belong to the tasks no model should have seen.

## Limits and how we handle them

| Limit | Handling |
| --- | --- |
| A source makes an answer verifiable, not automatically correct. | We measure the error rate and publish it. |
| The tool must not give legal advice, and a notice alone may not be enough. | It names questions and passages, but never says that something is allowed. A lawyer reviews it before it becomes public. |
| We write the reference lists ourselves, without legal training. | Only what the wording states is assessed. Disputed points are marked. |
| Only a small part can be checked automatically: by extrapolation about 34 of 1,014 BSI requirements, with a wide range (19 to 41). | The dialogue covers the rest with sources. For fine-tuning, tasks from open rule collections are added. |
| Models probably know the open rule collections from their training. | Our own tasks stay unpublished until the comparisons are done. |
| A public dialogue costs money and can be abused. | Access is limited: few conversations per person, a limited number of messages and a fixed daily budget. |
| BSI texts may only be passed on under the same conditions (CC BY-SA 4.0), while this repository is under MIT. | BSI texts and material derived from them get their own folder with their own license. |

Paid model calls and rented machines need the owner's approval before each step.
