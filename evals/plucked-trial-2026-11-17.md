# Plucked native-app trial

17 November 2026. Skill baseline: `fa653e267c4070755a4760050fbffcc4973b96ac`.
Application baseline: `7638410143e2b0b3bf422f6e049fe8f565b0d5c0`.
These results precede the protocol clarifications added with this record.

This was an agent-simulated, review-only evaluation of an isolated native macOS
Settings preview. A coordinator used the skill and delegated a fresh-context
participant. The participant received a neutral task and safety scope, without
source, operator documentation, expected routes or predicted defects. The author
reviewed the resulting artifacts. This was not a controlled comparison, a human
study or a complete evaluation of the app.

## Task and permitted access

The task was to understand and configure idle/unplug protection, identify what was
needed before relying on it and return to the initial controls. Actual protection,
credential saving, permissions, login settings, locks and challenges were excluded.
The selected preview used isolated models. Native menu-bar coverage was excluded
because the available controller reported no support for that surface.

The coordinator built an explicit candidate bundle outside tracked files. Both
coordinator and participant used the environment's native controller and its guide.
The existing real app instance was left untouched. No app files were changed.

## Observed outcomes

| Attempt | Observed result | Evidence and limits |
| --- | --- | --- |
| Initial handoff | Preview process had exited; no UI observed | Participant reported `app_not_found` and did not target the real instance. Coordinator relaunched and supplied a corrected process identity. |
| Visual task after setup assistance | Participant visited Setup, Protection and About, identified prerequisites and limits, and returned to Setup | Original notes and five inspected screenshots preserved. No navigation hints were supplied. One foreground window recovery was needed. |
| Configuration | No choices changed | Fresh preview had no PIN; saving one was excluded by the study scope. The configuration goal remained unmet. |
| Popup interaction | Participant's click and fallback did not change the option | The initial mechanism differed from controller guidance. Coordinator's post-freeze supported `set-value` also failed with `value_not_settable`. Cause remained unresolved. |

The participant correctly described that idle protection starts a challenge on
the next interaction after the idle period and that the curtain leaves macOS
unlocked. This is a result from one simulated participant, not evidence of human
learnability, hardware behaviour or security effectiveness. No product defect was
established. Configuration was blocked by the study's chosen state and permissions,
not by a demonstrated application fault.

## How the skill was used

The coordinator read the entrypoint, protocol and five output templates. It did
not need the methods/tool source reference. The study brief, participant brief
and session notes were most useful. Findings and report fields were combined
into one prose report rather than copied into multiple repetitive tables. YAML,
diagrams and a full test suite were omitted as disproportionate to this trial.

The first pass was preserved before source inspection. Post-freeze diagnosis used
limited code inspection and a separate popup attempt. The original failure,
interventions and unmet outcome remained in the record. At cleanup, only the owned
preview process was terminated and the real instance was confirmed still running.

## Lessons and resulting changes

1. Evidence boundaries were useful. The report did not invent product defects to
   explain controller errors or declare configuration complete after reading screens.
   It retained the original attempt and distinguished setup assistance from task hints.
2. Handoff preparation needed improvement. The process exited before the first
   read, and the fresh fixture could not support configuration within the chosen
   no-credential scope. Those were execution mistakes, not mandatory skill rules.
   The protocol and brief now explicitly ask for a live entry point and a feasible
   fixture/action scope before dispatch. Existing success and permission fields
   had allowed this check, but did not prompt it directly.
3. Native-controller procedure mattered. The protocol now asks diagnosis to check
   whether the supported action mechanism was used before assigning responsibility.
   This complements the controller guide rather than replacing it.
4. Output templates worked better as field checklists than required documents.
   The report template now explicitly allows one compact report linked to original
   notes, with setup recorded once.

The author raised the preflight hypotheses during the coordinator's post-session
assessment. These recommendations are therefore informed synthesis, not an
independent replication. The original participant's visual attempt remained
separate from that discussion.

## Evidence and next check

Raw notes, process log, screenshots and the local build remain in ignored
`.eval-work/plucked-2026-11-17/`. They are not distributed with the skill. This
record includes no application code, source delivery, user settings or transcript
copy. Local artifact names include `report.md`, `study-brief.md`, `process-log.md`
and `participant/session-notes.md`.

Structural and platform checks cover the clarified skill; these instructions
have not yet been visually retried. The next useful run should choose an authorized
fixture whose prerequisites permit the intended configuration task. It should
exercise an actual change and observable outcome, keeping any no-longer-fresh
participant clearly labelled. This trial supports the protocol's usefulness for
honest partial findings; it does not establish broad effectiveness or defect recall.
