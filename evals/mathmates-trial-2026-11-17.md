# MathMates canvas and timed-interaction trial

17 November 2026. Skill baseline: `7716827`.
Application baseline: `d7173bee53374cd3c6c92a3571668dd38c9fc12d`.
This record and the small timing clarification were added after the attempt.

The task was to understand the first available mission, attempt a valid play
action, find pause/resume and recover or restart if needed. The coordinator used
the skill to delegate a fresh adult-agent participant on a current local build.
Earlier evaluations, source, README controls and expected routes were withheld
from the participant. It did not pretend to be a child.

## Setup and visible evidence

The clean checkout ran through existing dependencies on an owned loopback Vite
5.4.21 server. The isolated agent-browser session used a 1280 by 577 viewport and
ordinary keyboard input, with no injected progress, speed adjustment or hidden
game-state inspection. Source was unchanged and no installation was needed.

The coordinator captured and inspected the starting frame before delegation.
Its exact sent brief included the capture/view/commentary loop and was retained
with the original notes. An initial accessibility snapshot supplied no interactive
elements, so the participant relied on viewed canvas images and visible keyboard
instructions. Thirteen captures, including coordinator preflight, remain local.

| Task | Observed unaided result | Limit |
| --- | --- | --- |
| Mission selection | Chose the first unlocked mission, Counting On, and Crew mode | Other stages and locked modes were not exercised |
| Understand goal | Read Add to 5 and the instruction to find sums equal to 5 | No curriculum or child-comprehension claim |
| Valid action | Ate the starting 0+5 cell; explicit correct feedback, score 10 and progress 1/8 appeared | No movement or full mission completion |
| Pause/resume | Escape opened pause; its visible Space instruction resumed play; another Escape paused again | Escape initially came from adult keyboard convention |
| Recovery route | Pause menu's Backspace instruction returned to stage selection | No failure recovery, restart or saved-progress restoration tested |

The participant opened each listed image and connected observations to actions
and subsequent frames. Four immediate captures showed animated doors; settled
captures showed the intended destination without repeated activation. No image
was silently treated as a failed interaction because it caught a transition.

The coordinator inspected material captures and read limited source only after
the attempt was frozen. The parent separately viewed scoring feedback, the paused
state and returned stage-selection screen. No navigation or gameplay hint was
supplied during the attempt.

## Findings and tracker decision

No blocking product defect was observed. The first-use task succeeded through
visible guidance and ordinary input, with no wrong turn or repeated failed action.

Pause discoverability remains a hypothesis: the adult agent guessed Escape rather
than learning a pause binding from the immediately preceding briefing. The pause
overlay itself clearly showed resume and stage-selection controls. This successful
adult shortcut use does not establish what a child would discover. Existing
[MathMates accessibility audit issue 13](https://github.com/khawkins98/MathMates/issues/13)
is relevant context; this trial neither resolves that audit nor justifies a
duplicate defect report. No new issue or product fix was made.

## Skill use and timing refinement

The strengthened delegation loop held on a real canvas interface, following the
earlier tiny protocol probe. The coordinator used the protocol and brief/session
templates, preserved its actual delegation, and independently checked the images.
No blocking missing resource or protocol failure emerged.

The task brief explicitly warned that controller and screenshot latency differ
from continuously reacting human play. Captures were quick, but image viewing and
interpretation consumed additional wall time; ordinary product pause was used
for inspection. The protocol now carries that small conditional reminder for
time-dependent interfaces. It asks for observation-delay/pause context and limits
pacing claims, without prescribing game strategy, fixed frame rates or clock hacks.
This timing clarification has not yet been retried separately.

## Evidence and limits

Raw `study-brief.md`, `participant-notes.md`, `report.md` and numbered images remain
in ignored `.eval-work/mathmates-2026-11-17/`. The participant notes include the
exact original brief and frozen action/evidence table. No artwork, source code or
transcript copies are distributed here. Only owned browser/server resources were
closed; the source checkout stayed clean.

No movement, wrong answer, life loss, impostor encounter, air depletion, mission
completion, unlock, persistence, restart, mobile/touch or broad accessibility
coverage was performed. No product tests ran because no source changed. Structural,
link and platform checks cover the skill clarification. This is one adult-agent
observation, not representative human research, child usability, age-appropriate
maths validation or evidence about gameplay difficulty and fairness.
