# PDF repair and recipient retest

17 November 2026. Journey First baseline: `917d3ef`.
PDF Signal Check repair base: `340d16c`; reviewed repair: `b96f382`.
Product change: [pull request 19](https://github.com/PreventionWeb/pdf-signal-check/pull/19).

The [original trial](pdf-signal-trial-2026-11-17.md) found that a readable concise
fix-list PDF lost the concrete reading-order comparison its recipient needed.
The owner confirmed [issue 16](https://github.com/PreventionWeb/pdf-signal-check/issues/16)
as a real problem, then authorized autonomous repair, simulated users, review and
landing. This record closes that repair and retest loop. The original evidence
and failed handoff remain unchanged.

## Repair and verification

The concise Check item now carries the affected source page, tag sequence and
drawing sequence from the same matched-heading evidence as the interface. The
bounded excerpt states when evidence is unavailable or omitted. It preserves
uncertainty about intended reading order and excludes a misleading single-region
crop. Classification, engine acceptance and fixed export snapshots are unchanged.

An implementation agent added regressions for the bundled sample, snapshot
isolation, unavailable comparisons and bounded excerpts. An independent code
reviewer found no functional blocker or new unused code. The reviewer caught one
wording overclaim: complete recovered text was promised in both the full PDF and
JSON, although the full PDF also has caps. The correction identifies JSON as the
complete record and the full PDF as additional bounded evidence.

The coordinator used the current local app and Standard checks to download the
actual three-page concise PDF, rendered and viewed all three pages, and compared
the detailed JSON with the preserved original input fingerprint. The source bytes
match the original sample. Page 2 of the exported fix list visibly retains source
page 2, tagged steps 3, 4, 1, 2 and drawn steps 1, 2, 3, 4, with the caveat and next
action together. No overlap or clipping affected the added comparison.

The setup used normal preview access. An initial coordinator toggle mistake
re-enabled optional AI and entered the speed-test setup; an attempted cancel
returned a stale reference and the app returned to its notice screen during
implementation. No document result from that attempt is counted. The coordinator
restarted the sample with both optional AI choices off and verified the completed
report states Standard checks. This deviation is preserved separately from the
recipient task. No AI accuracy or model-download avoidance claim is made for the
whole setup sequence.

The full application suite passed 580 tests across 71 files and the production
build passed with its existing large-chunk warning. Focused export checks passed
after the final wording correction. These checks do not establish human
comprehension or PDF accessibility certification.

## Fresh recipient

A fresh agent received only the actual concise PDF in a separate neutral folder
and a task to prepare a practical handoff for the source editor. The briefing did
not identify the defect, expected sequences, previous attempt, issue or repair.
It asked the recipient to view the pages and distinguish actionable instructions
from missing information. No app, source code, original artifact or expected
answer was supplied. The exact sent brief and first response were retained.

The recipient rendered and actually viewed all three pages, with extraction for
precise wording. Without coaching or a retry, the response identified the source
file, source page 2 and both sequences accurately. It asked the editor to compare
the full page and source, confirm the intended flow, adjust source order or tags
as needed, re-export and return an updated PDF with changes and open questions.
It did not treat drawing order as proof or claim a repair happened.

The recipient also identified legitimate prerequisites: the matching original and
editable source, approved publication metadata, chart context and intended flow.
These are not facts the application or evaluator should invent. It noticed the
preexisting chart crop's partly clipped caption and asked for full context. That
crop was already clipped in the original export; it is outside this sequence fix.

## What this establishes

This is a useful product discovery followed by a repair and successful synthetic
recipient regression check. The application main branch advanced since the
original trial at `80ed642`, although the input sample bytes match. It is not an
identical-base controlled comparison or evidence that the skill outperforms an
ordinary review. The original analyst was informed; the independent original
recipient exposed evidence loss. Other original findings came from policy and
metadata inspection, not three separate recipient discoveries.

The specific diagnostic-handoff guidance was added after that discovery. This
retest demonstrates its application on one concrete task, not its isolated causal
benefit or human usability. No human editor, source repair/re-export, assistive
technology, native upload or representative real-publication study occurred.
Issues 17 and 18 remain separate; their presence prevents a claim that the entire
report is now free of problems.

Raw artifacts, renders, exact briefs and original responses stay private in
ignored `.eval-work/pdf-handoff-retest-2026-11-17/`. The fresh recipient inspected
the same bytes as the coordinator. No transcript, PDF or application source is
redistributed in this skill repository. The preexisting untracked guide in the
application repository was left unread and untouched.

## Guidance decision and next question

Astra's final review recommended finishing the guidance and pausing new protocol
rules. The findings template now distinguishes a confirmed product defect from a
repair; its existing change/retest field records the latter. No extra phase,
controller dependency or template was added.

Further unrelated repository trials are not the next priority. If an intended
source editor is available, observe them using the revised report with the source
materials they normally receive. Check which passage they inspect, what action
they take or defer, and what clarification they need. That proposed human session
has not happened and is not a prerequisite silently represented as complete.
Future agent trials should answer a specific unresolved decision.
