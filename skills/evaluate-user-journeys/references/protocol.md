# Evaluation protocol

Read the phases relevant to the request. A small interaction change may need one
task and one recovery path; a new workflow may need a broader task model. Leave
unaffected journeys alone unless evidence reveals a shared problem.

## Prepare

Record the revision and actual running build, environment, controller, fixture,
starting state and evidence location. Confirm the selected workspace and scope of
permitted effects. Prefer disposable data for writes; respect existing review,
ownership and confirmation controls. A synthetic workspace does not justify
bypassing those controls.

Define outcomes before testing. A saved draft, exported report, applied update and
inspected output are separate states. Identify what must survive, such as prior
decisions or unrelated records. Avoid filling unknown rights, approvals or business
facts with plausible inventions.

Before handoff, verify that the intended instance is still running and its starting
surface is reachable. Check whether the fixture and permitted actions can support
the selected goal. If a prerequisite is excluded, prepare an authorized simulated
state or narrow the task and record the coverage gap. Do not send a participant
through an impossible task merely to satisfy the brief. Keep setup checks separate
from rehearsing the expected navigation with the participant.

When testing responsive interfaces, record actual input as well as the device
profile. A phone viewport with click and wheel input does not establish native
touch behaviour. If a component fixture lacks destination pages, distinguish
selecting the correct link from completing the task on its destination.

The planner may inspect implementation and expected paths. Record predicted
learnability problems separately from the neutral participant brief. Do not give
the participant maintainer checklists or answers hidden in fixture instructions.

## Visual first attempt

Start the participant at the agreed entry point. Supply legitimate task knowledge
and authenticated access as setup, without placing credentials in evidence. Do not
coach navigation. A participant can use help available in the product; record it.

Use screenshots to observe layout and feedback. Accessibility labels can support
interaction, but hidden DOM state and backend access must not provide task answers.
Record the controller and whether visual evidence was actually inspected. If a
controller cannot operate a native dialog, treat that as an automation boundary
until reproduced as a product issue.

At meaningful decisions, capture a brief expectation, chosen action, visible
result and evidence reference. Record missed controls, wrong turns, repeated
attempts and help sought without fabricating emotions. Screenshots should explain
a decision or finding, not satisfy a fixed quota. Preserve the unassisted record
before fixes or resets; mark subsequent assistance and changed starting conditions.

Set a practical stopping budget in advance. For example, stop after two repetitions
of the same failure without new information, or after the agreed task time. This
is an operational default, not a scientific usability threshold. Record the unmet
goal and allow a separately labelled assisted attempt when useful and authorized.

Stop before unexpected destructive effects, writes outside scope or actions whose
destination cannot be reviewed. Do not disable product protections to finish.
Escalate unavailable facts or technical blockers to diagnosis. The session itself
must not send stakeholder messages or publish outputs without authorization.

## Diagnose and prioritize

Freeze the session evidence. A reviewer with access to code and diagnostic
artifacts can now reproduce material findings. Separate product behaviour, setup
failure, automation limitation and untested hypothesis. Do not call an automation
failure a product defect without checking.
Check that a failed action used the controller's supported mechanism before
assigning a cause. Record procedural mistakes; a later corrected attempt is
follow-up evidence, not a replacement for the original action.

During diagnostic reruns, inspect current focus and the allowed destination before
activating a link after a keyboard sequence. Changed menu state can make a formerly
expected target stale. Preserve any procedural deviation separately from product
evidence. An incomplete sampled route is not proof that all routes are blocked.

Inspect the relevant pipeline before attributing responsibility: input, extracted
or converted data, stored state, app representation and final output. For example,
a missing caption might be absent in the source, dropped by conversion or hidden
by the renderer. Keep the cause unresolved until evidence identifies it.

Prioritize inability to reach a goal, loss of work, wrong output and misleading
feedback before cosmetic friction. Review repeated problems across the affected
flow, such as validation arriving too late or missing recovery. Do not weaken an
intentional write safeguard merely because the participant finds it inconvenient.

## Improve and retest

When changes are in scope, implement confirmed fixes and supported UX improvements.
Separate speculative design proposals from repairs with reproduced causes. Repeat
the original task from a known starting state and relevant failure or resume paths.
Record whether retesting was independent or implementer-led. Use a fresh context
for renewed first-use claims; reuse of the same participant tests learned behaviour.

For changed interactions, inspect keyboard operation, visible focus, focus movement
after dialogs or failures and return to the interrupted task. This limited check
is not a full accessibility audit.

Inspect actual outputs. A completed export job does not prove the report has usable
content; a saved form does not prove downstream output changed. Compare intended
content and state preservation with the source and success criteria. Follow project
checks and add regression coverage where it protects material behaviour. Review
generated tests and repairs so defects do not become accepted expectations.

Report attempts and end states, assistance, evidence, causes and uncertainty,
changes, retest conditions and coverage gaps. Do not generalize synthetic outcomes
to representative humans. If human learnability is consequential, recommend an
appropriately scoped session with intended users and use those observations to
calibrate future agent trials.
