# Evening Hours static artifact trial

19 November 2026. Base revision `bf56e12`, with the static artifact guidance from
this change applied. One fresh participant read a synthetic three-slide deck. The
coordinator was the maintainer who wrote the fixture, so coordination was informed
rather than independent.

## Why this was checked

A real application of the skill to a generated management deck needed several
improvised adjustments: page images as screens, withheld comprehension answers, a
reader persona, a render legibility check and a comparison of the deck with the
outline it was generated from. This change writes those adjustments into the skill.
The trial checks that the revised participant brief and static mode produce the
same kind of evidence on an original fixture.

## Setup

| Field | Value |
| --- | --- |
| Fixture | [Evening Hours](fixtures/evening-hours/source-outline.md), three SVG slides and a source outline |
| Render | librsvg 2.63.0 to PDF, Poppler `pdftoppm` 26.07.0 to PNG |
| Render preflight | 72 dpi left the 9 to 10 px footers marginal; rendered again at 144 dpi and viewed pages 1 to 3 |
| Dropped channels | Presenter narration, the source outline, the PDF text layer and the SVG sources |
| Participant | Fresh Claude subagent, Opus 5.5, with only the three page images |
| Brief | The revised participant brief: profile, reading paragraph, four questions, no intended answers |
| Stop rule | One ordered pass with recorded lookbacks |
| Evidence | Ignored `.eval-work/evening-hours/` and the session transcript |

## Comprehension

| Question | Intended answer | Participant's answer | Match |
| --- | --- | --- | --- |
| What and why | Two branches open to 20:00 Tuesday to Thursday; evening visits 120 to 210 and 38 requests | Same, and noted the tripling forecast had no stated basis | Yes |
| How big | 12-week pilot, £6,400, Saturday closes two hours earlier | 12-month pilot; £6,400 of unclear period; unsure whether Saturday hours are cut | No |
| What is asked | Approve £6,400 from the 2026 facilities reserve | Approve the pilot; "reallocate funding as discussed" unclear in amount and fund | Partial |
| What to challenge | Saturday loss, stop rule, demand measure | Saturday impact, stop rule, forecast basis, chart axis, branch scope, which June | Yes |

## Findings

| Rank | Page | Problem | Provenance | Cause | Fix |
| --- | --- | --- | --- | --- | --- |
| 1 | 3 | The ask omits the amount and the fund | Participant observation, confirmed | Generating step changed meaning | State £6,400 from the 2026 facilities reserve |
| 2 | 2 | Pilot length reads 12 months; source says 12 weeks | Coordinator comparison; the participant repeated it as fact | Generating step changed meaning | Correct to 12 weeks |
| 3 | 1 | Regional Libraries Usage Review citation | Coordinator comparison; the participant questioned only its year | Generating step added a fabricated citation | Remove it |
| 4 | 1 | "Expected to triple by year end" | Participant observation, confirmed | Generating step added an unsupported claim | Remove it |
| 5 | 2 | Saturday closing time absent | Participant raised it as a question; coordinator confirmed the drop | Generating step dropped the trade-off | Restore 17:00 to 15:00 |
| 6 | 1 | Chart axis starts at 100 | Participant observation, confirmed | Render choice | Start the axis at zero |

## What worked

The withheld questions surfaced the ambiguous ask and the duration error directly,
even though the participant never saw the source. The unknown-term instruction
produced explicit uncertainty in place of guesses about the fund, the shift count
and which June. Recorded lookbacks showed that page 3's ask depended on page 2's
figure and page 1's baseline. The participant also caught the truncated axis,
which in the earlier real trial only the coordinator found.

## Limits

The participant accepted the 12-month duration and the citation's existence. Only
the source comparison found them, which supports keeping that check with the
coordinator. The coordinator wrote the planted defects, so detection by the
coordinator is not evidence of an independent reviewer's yield. The participant
had no narration or speaker notes; the trial says nothing about how a presented
deck lands. This is one synthetic run, not a reader study or benchmark.
