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

Add a dated record after each run, preserving its conditions and limitations. Do
not replace an original failed attempt with the transcript of a successful
retest. The synthetic Parcel Desk trial remains unexecuted.

| Record | What it checked | Main result |
| --- | --- | --- |
| [Initial maintainer checks](initial-checks-2026-11-17.md) | Structure, validator and a stubbed fixture run | Passed; no visual or participant session |
| [Plucked native app](plucked-trial-2026-11-17.md) | Fresh visual participant on a native app | Partial outcomes and setup interventions; protocol clarifications |
| [Mangrove menu](mangrove-trial-2026-11-17.md) | Desktop and emulated-mobile menu navigation | Discovery friction and an incomplete keyboard goal, diagnosed separately |
| [Pinment handoff](pinment-trial-2026-11-17.md) | Draft recovery, recipient reconstruction and returned artifact | Assisted same-machine exchange with content preserved; no product issue justified |
| [Pinment revised guidance](pinment-revised-2026-11-17.md) | Fresh coordinator with an outcome-level brief | Complete setup-assisted return loop; reply-author finding tracked in Pinment |
| [Block Wrap Printer](block-wrap-trial-2026-11-17.md) | Dimension planning and actual PDF output | Nonvisual first attempt, unresolved paper selection; led to the screenshot preflight |
| [PDF Signal Check](pdf-signal-trial-2026-11-17.md) | Diagnostic evidence and recipient actionability | Three tracked product findings; semantic-completeness check for exports |
| [PDF repair and retest](pdf-handoff-retest-2026-11-17.md) | Repair of a confirmed evidence-loss finding | Fresh recipient recovered the sequence; independent code review |
| [Visual commentary](visual-commentary-2026-11-17.md) | Whether screenshot-viewing instructions reach the participant | Commentary grounded in viewed images; [repeatable scenario](scenarios/visual-commentary.md) |
| [MathMates canvas game](mathmates-trial-2026-11-17.md) | Visual delegation on a real game | One scoring action and pause recovery; controller timing kept apart from human difficulty |
| [Syndicated search](syndicated-search-trial-2026-11-17.md) | Captured and live-backed search, mobile recovery | Covered-control recovery cue; interception not treated as a product defect |
| [Live search retrial](search-retrial-2026-11-17.md) | Fresh query, link inspection and reset | Success; filter recovery evaluated separately |
| [Evening Hours deck](evening-hours-trial-2026-11-19.md) | Static artifact mode on a synthetic generated deck | Reader missed the changed duration and fabricated citation; the source comparison found them; [scenario](scenarios/evening-hours.md) |
| [Installed-skill checks](installation-2026-11-18.md) | Copy, discovery, invocation and removal | Commands verified; Claude task execution blocked by a usage limit |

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
