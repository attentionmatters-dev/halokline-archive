# Project plan: questions to clarify for an AI platform

- **Status:** Current, approved by the owner on 2026-12-25 ([#20](https://github.com/kemperfekt/halokline/issues/20))
- **Date:** 2026-12-25 (last change)

## In short

An IT manager wants to introduce AI and needs to know which regulatory questions to answer first. We build a dialogue that creates this list and names the source for every point. In five steps we measure which language model technique does this best: a plain model, RAG, our own model or fine-tuning. The need for guidance is documented, the need for this tool still has to be tested.

## How it works

1. The dialogue asks a few general questions, such as what the AI is used for and whether it decides about people.
2. It lists what to clarify, why, from when it applies and where it is written.
3. For some technical points it hands out automated checks. The company runs them itself and shares nothing with us.

It starts with the AI Act, the General Data Protection Regulation and the BSI requirements (Grundschutz++). The list applies to any platform, the checks start with Kubernetes.

## Five steps

After each step, the owner decides whether and how to continue. All steps use the same invented example cases.

| Step | Result | We measure |
| --- | --- | --- |
| 1. Models without documents | Example cases and starting values | Necessary questions named, invented statements |
| 2. RAG and full text | First usable dialogue with sources | Gain over step 1, correct sources |
| 3. Our own model, local and rented | The same dialogue with an open model | Quality, time and cost against step 2 |
| 4. Fine-tuning | A small model that writes checks | Tests passed before and after |
| 5. Checks to take away | Check package, dialogue with limited access | Faults found, false alarms, user feedback |

A model from another provider cross-checks the answers. The owner reviews samples and disputed cases. After step 2, about five IT managers try the dialogue.

## Why we think it is worth it

- **Need:** 34 percent of 603 companies are checking whether the AI Act affects them ([Bitkom, September 2026](https://www.bitkom.org/Presse/Presseinformation/Erstmals-nutzt-die-Mehrheit-der-Unternehmen-KI)).
- **What exists:** the [Austrian AI Service Desk](https://www.rtr.at/rtr/service/ki-servicestelle/chat/technical-documentation.en.html) already runs a free chatbot for the AI Act. We found no tool that combines several sets of rules, checks and a published error rate. The Austrian chatbot serves as a comparison.
- **Feasibility:** in a first trial, eight of ten randomly drawn BSI requirements could be turned into a check, four of them only in part. Claude preselected the 42 candidates and rated the result, without independent review.

## Limits

- **Errors:** a source makes an answer verifiable, not automatically correct. We publish the error rate.
- **No legal advice:** the dialogue never says that something is allowed. A lawyer reviews it before it becomes public.
- **Few automatic checks:** we expect them for about 34 of 1,014 BSI requirements (range 19 to 41). The rest gets an answer with a source.
- **Fair comparison:** our own test tasks stay unpublished until the comparisons are done.
- **Licenses:** BSI texts (CC BY-SA 4.0) are kept apart from the MIT-licensed code.
- **Cost:** paid model calls and rented machines need the owner's approval before each step. Public access gets a fixed daily budget.
