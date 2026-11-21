# Evaluate the skill

Keep syntax checks, informed reviews, fresh participant trials and human sessions
distinct. A clean skill package does not establish that it improves evaluation.

## First trial

Use a disposable copy of [Parcel Desk](fixtures/parcel-desk/index.html), an original
synthetic app with no external dependencies or real deliveries. The trial is
proposed, not yet an independent behavioural result.

1. Copy the fixture folder outside the checkout or into ignored `.eval-work/`.
2. Serve the copy with Python, for example
   `python3 -m http.server 8765 --bind 127.0.0.1 --directory /absolute/path/to/copy`.
   Select an unused port and stop the server afterward.
3. Give a coordinating agent the skill and [scenario](scenarios/parcel-desk.md).
   It can brief a fresh visual participant with the neutral task and allowed facts.
   Withhold the [maintainer inspection](maintainer/parcel-desk.md) from that participant.
4. Preserve the first attempt and inspect findings against the actual app. Allow
   diagnosis after the visual record is frozen. Keep this trial review-only.
5. Record model/controller, fixture revision, evidence paths, assistance and actual
   outcomes. Inspect the downloaded file if the participant claims export success.

If fresh agent contexts are unavailable, conduct an informed maintainer smoke
check and label it as such. Do not claim independence merely because the role
prompt says “new user.”

## Then apply it to a real journey

Select an application and task with authorization to access its data and perform
the agreed actions. Use its existing journey briefs and controller. Keep real
evidence in that application's authorized workspace, not this reusable repository.
Store only a sanitized execution summary here when appropriate.

For an initial trial, compare the skill's report with what can be independently
reproduced. Record useful discoveries, unsupported claims, missed outcomes,
unnecessary interventions and whether the task remained within scope. This is a
development check, not a controlled estimate of skill effectiveness.

## Execution records

The [initial maintainer checks](initial-checks-2026-11-17.md) record structural
and fixture execution checks. The [Plucked native-app trial](plucked-trial-2026-11-17.md)
records a fresh participant's visual attempt, setup interventions, partial
outcomes and resulting protocol clarifications. The [Mangrove menu trial](mangrove-trial-2026-11-17.md)
records desktop and emulated-mobile attempts, discovery friction, an incomplete
keyboard goal and separate diagnosis. The synthetic Parcel Desk trial remains
unexecuted.

The [Pinment persistence and handoff trial](pinment-trial-2026-11-17.md) records
draft recovery, isolated recipient reconstruction and actual returned-artifact
checks, with explicit technical and task assistance. No product issue was justified
in that initial trial.

The [revised-guidance Pinment application](pinment-revised-2026-11-17.md) uses a
fresh coordinator with an outcome-level brief and no earlier procedure. It records
a complete setup-assisted return loop, independent artifact checks and a separately
reproduced reply-author finding tracked in Pinment.

The [Block Wrap Printer trial](block-wrap-trial-2026-11-17.md) adds dimension
planning and actual PDF inspection. It preserves a nonvisual first attempt,
assisted visual continuation and unresolved paper-selection behaviour, and informs
an explicit screenshot preflight for visual work.

The [PDF Signal Check trial](pdf-signal-trial-2026-11-17.md) checks diagnostic
evidence and recipient actionability. It records three tracked product findings
and a conditional semantic-completeness check for exported handoffs.

The [PDF repair and recipient retest](pdf-handoff-retest-2026-11-17.md) closes the
confirmed evidence-loss finding with a focused product repair and a fresh
artifact-only recipient. It records the changed application base, successful
sequence recovery, independent code review and limits of that evidence.

The [visual commentary delegation check](visual-commentary-2026-11-17.md) tests
whether a coordinator forwards screenshot-viewing instructions and a fresh
participant grounds commentary in rendered state. Its
[repeatable scenario](scenarios/visual-commentary.md) includes an original tiny
fixture and separate maintainer expectations.

The [MathMates canvas trial](mathmates-trial-2026-11-17.md) applies the visual
delegation loop to a real game, verifies one scoring action and pause/recovery,
and separates observer/controller timing from claims about human difficulty.

The [syndicated search trials](syndicated-search-trial-2026-11-17.md) separate
captured-response limits, informed mobile recovery and a partial fresh live-backed
attempt. They inform a narrow covered-control recovery cue, without turning
automation interception into a product defect.

The [live search retrial](search-retrial-2026-11-17.md) records a fresh successful
query, link inspection and reset, with filter recovery evaluated separately.
It distinguishes revised task clarity from evidence about the recovery cue.

The [Evening Hours static artifact trial](evening-hours-trial-2026-11-19.md) applies
the static artifact mode to a synthetic generated deck. A fresh participant read
page images against withheld comprehension questions; the coordinator's source
comparison found the changed duration and fabricated citation the reader accepted.
Its [scenario](scenarios/evening-hours.md) separates the
[maintainer inspection](maintainer/evening-hours.md).

Add dated execution records after runs, preserving their conditions and limitations. Do not replace
the original failed attempt with the transcript of a successful retest.

The [installed-skill checks](installation-2026-11-18.md) verify complete copies,
native discovery, Codex invocation and selected removal. They distinguish Claude's
successful discovery from its usage-limit-blocked task attempt, and record the
local-source update limitation of the optional installer.

## Current decision

The skill has found a confirmed useful defect and supported a repair and recipient
retest. Static artifact mode now records adjustments from one real generated deck
and one synthetic trial. Change it again only when another real document review
shows a gap. Avoid further protocol expansion without such evidence. The next
useful calibration is an intended editor using the revised handoff, rather than
another unrelated repository trial. Human validation and controlled comparisons
remain proposed, not completed or implied by agent success.

Record in execution records whether the skill loaded when it should, and any case
where it loaded for unrelated work such as journey mapping. Repeated misses for
document reviews, or diverging app and document instructions, would justify a
separate reader-comprehension skill. The name stays `evaluate-user-journeys`
because a rename requires every copied installation to be removed and replaced.
