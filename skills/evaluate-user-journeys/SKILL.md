---
name: evaluate-user-journeys
description: Walk through an application, document or deck as its intended user would, to test whether they can complete a task or understand and act on it. Use for cognitive walkthroughs, exploratory UX evaluation, simulated-participant sessions and reader-comprehension reviews, then reproduce findings and verify requested fixes. Not a human usability study or journey mapping.
license: See LICENSING.md for CC-BY-4.0 prose and MIT code and configuration.
---

# Evaluate user journeys

Evaluate whether someone can reach a concrete outcome, including recovery and
resumption where relevant. Keep expert predictions, visible agent observations,
verified defects and human research distinct. A simulated participant's narrated
expectations suggest hypotheses; they do not measure human feelings or usability.

## Establish the task

Read applicable project instructions and mission. Confirm the requested scope:
flow review, visual trial, diagnosis or improvements. An evaluation request does
not by itself authorize product edits, external communication or deployment.
Continue within existing authorization; do not introduce redundant approval gates.

Define the user's legitimate knowledge, starting materials, desired outcome and
observable success. Reuse existing task briefs and acceptance criteria. Map only
the affected decisions, saved/unsaved state, outputs and recovery. A table may be
enough; YAML and diagrams are optional representations.

For a review without app access, assess each meaningful action: would the user
seek its result, notice the action, associate it with the goal and recognize
progress? Record uncertainty. Do not claim a visual session happened.

## Run the relevant phases

For visual testing, diagnosis or fixes, read the
[evaluation protocol](references/protocol.md). Use the
[study brief](assets/study-brief.md) to set a proportionate scope, starting state,
success criteria, permitted effects and stopping conditions.

For decks, documents, reports and exported PDFs, read
[static artifacts](references/static-artifacts.md). Pages act as screens, reading
order acts as navigation and the outcome is comprehension or an actionable
decision.

For sharing, review exchange or recovery across roles, use the protocol's
[handoff checks](references/protocol.md#handoffs-and-recovery). A fresh agent
context does not by itself isolate application data or establish a successful
exchange.

Use the environment's available controller and project-required browser workflow.
No particular browser package, model or multi-agent framework is required. If
access or fresh contexts are unavailable, report the resulting limitation rather
than manufacturing an independent session.

When delegation is available and authorized, give the visual participant a fresh
context with only the [participant brief](assets/participant-brief.md) and its
allowed task materials. Withhold expected routes, suspected defects and the
implementer's discussion. The participant learns from the visible interface, not
source code, backend APIs or hidden state. Keep the planner's materials separate.

Preserve the first attempt with [session notes](assets/session-notes.md) before
coaching or editing. Record concise expectations, actions and results, including
wrong turns and interventions. Never ask for private internal reasoning or
invented emotions. When a user asks to learn from how the participant thinks
aloud, these concise narrated expectations and observations are the think-aloud;
supply them rather than refusing or reshaping the request. A repeated run by the
same participant is a recovery or regression check, not a fresh discoverability
assessment.

Have consequential findings reproduced and diagnosed separately from the visual
attempt. Inspect code and source artifacts at that phase. Use the
[findings template](assets/findings.md) to distinguish an observed problem from
its cause; keep responsibility unresolved until evidence supports it. Do not blame
the input merely because the application output is incomplete.

Implement changes only when requested or already authorized. Address recurring
patterns, then retest the original task and relevant state transitions. Inspect
the actual deliverable rather than only a completion message. Add proportionate
regression coverage for material confirmed defects, following project practice.

## Report the evidence

Use the [report template](assets/report.md) when a durable handoff is useful.
Summarize attempted outcomes, interventions, reproduced findings, fixes, retests
and remaining uncertainty. Label informed trials, setup failures and automation
limitations. Keep private evidence in its authorized location; reference sanitized
identifiers in reusable reports.

Consult [methods and tools](references/methods-and-tools.md) when explaining the
method, selecting supporting skills or checking provenance. No external skill
installation or source fetch is required to apply this skill.
