# Evaluation protocol

Read the phases relevant to the request. A small interaction change may need one
task and one recovery path; a new workflow may need a broader task model. Leave
unaffected journeys alone unless evidence reveals a shared problem. For decks,
documents and exported PDFs, apply these phases with the adjustments in
[static artifacts](static-artifacts.md).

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
surface is reachable. For a visual trial, capture and inspect a starting screenshot
before dispatch; a readable accessibility tree alone does not establish visual
access. If capture fails, use a documented available fallback or label the attempt
nonvisual and report its narrower coverage.

Check capture fidelity before dispatch, because a capture can misrepresent a page
that renders correctly in a browser. Confirm that the controller shows lazy-loaded
images after they load, shows content revealed on scroll, and renders a narrow
target viewport at its true width. Measure the rendered width, for example the
document's `scrollWidth` against `clientWidth`, rather than trusting a window-size
flag; headless browsers can enforce a minimum window width. Record any limit as an
automation boundary in the study brief.

Check whether the fixture and permitted actions can support
the selected goal. If a prerequisite is excluded, prepare an authorized simulated
state or narrow the task and record the coverage gap. Do not send a participant
through an impossible task merely to satisfy the brief. Keep setup checks separate
from rehearsing the expected navigation with the participant.

When testing responsive interfaces, record actual input as well as the device
profile. A phone viewport with click and wheel input does not establish native
touch behaviour. If a component fixture lacks destination pages, distinguish
selecting the correct link from completing the task on its destination.

For time-dependent interfaces, record observation delays and any ordinary pause
used where relevant. Distinguish inspecting a paused state from exercising live
interaction; agent/controller waiting alone does not establish poor pacing or
human difficulty.

The planner may inspect implementation and expected paths. Record predicted
learnability problems separately from the neutral participant brief. Do not give
the participant maintainer checklists or answers hidden in fixture instructions.

## Handoffs and recovery

When a task crosses roles, define what the sender produces, what the recipient
legitimately knows, and what they must recover or return. Give the recipient the
actual generated artifact, not a maintainer-recreated equivalent. Preserve the
original alongside later revisions and compare contents against the task facts.

Separate application-state isolation from agent-context isolation. Use a fresh
browser/profile or verify that the receiving context has no sender draft or cached
review data. Legitimate prerequisites, such as an already installed tool, may be
prepared if they fit the task. Record them rather than making every handoff an
installation test. The recipient must not inherit the state whose transfer is
being evaluated.

Treat sender draft recovery and recipient reconstruction as separate checks. Keep
the target fixture and required local services stable through both roles and any
returned artifact verification. Inspect the received and returned content, status
and associations; generating a link or showing a success message is insufficient.
Record environment dependencies, such as a localhost page that another machine
cannot reach. Do not claim general portability from same-machine success.

For advice or diagnostic handoffs, check whether the recipient can locate the
affected source/passage, see the observed condition or comparison, distinguish
correction from investigation, and identify the next action and return criteria.
Trace a material finding from the app into the actual artifact. Concise outputs
may omit technical detail, but should retain the evidence needed to act. Allow
legitimate prerequisites such as the original document and authoritative business
facts; do not invent them or classify their absence as export data loss.

If an alternative artifact or route is needed, freeze the original attempt first.
Supplying a different file/link or naming the recovery control is task assistance.
Report which exchange path was actually tested and which remains unverified.

## Visual first attempt

Start the participant at the agreed entry point. Supply legitimate task knowledge
and authenticated access as setup, without placing credentials in evidence. Do not
coach navigation. A participant can use help available in the product; record it.

For delegated visual work, include the screenshot/view/commentary loop in the
actual participant briefing, not just the coordinator's plan. Preserve the brief
sent with the evidence, excluding credentials. The participant should view images
at entry, meaningful transitions and unexpected results, ground its short
observations in those images, and identify accessibility-only observations as such.

Use screenshots to observe layout and feedback. Accessibility labels can support
interaction, but hidden DOM state and backend access must not provide task answers.
After an intercepted/covered-control action, inspect the foreground layer before
choosing another background reference. Reference availability is not proof of
current visual reachability; preserve any unsuccessful recovery.
Record the controller and whether visual evidence was actually inspected. If a
controller cannot operate a native dialog, treat that as an automation boundary
until reproduced as a product issue.

A returned image can be inspected directly; a saved path needs an image viewer.
Capture success alone does not establish that the participant saw it. Check that
the notes identify viewed images and describe the corresponding visible state.
Inspect material captures yourself before accepting visual findings. If a capture
precedes animation settling, obtain the resulting state before treating an
unchanged image as a failed action. Do not coach the participant toward expected
controls while making this evidence check.

If browser chrome or a native chooser is unavailable, preserve that boundary.
Within the existing authorization, a labelled technical launch of the product's
normal entrypoint may support a later functional check. It does not establish
unassisted installation or onboarding. Keep technical setup assistance distinct
from hints about the task route, and do not count injected application state as
evidence that the product successfully imported or recovered it.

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
failure a product defect without checking. Reproduce a visual finding in a real
browser measurement before accepting it; unloaded lazy images, unrevealed scroll
content and a wider-than-requested viewport are capture artifacts until shown
otherwise. Keep a ruled-out finding in the report as a controller artifact.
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
