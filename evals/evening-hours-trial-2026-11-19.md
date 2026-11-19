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
| Render drops | PDF text layer |
| Withheld by design | Presenter narration, the source outline and the SVG sources |
| Participant | Fresh Claude general-purpose subagent, Opus 5.5 |
| Participant access | Page images copied to a session scratchpad outside the checkout; told not to search the filesystem or open other files; it made three image reads and no other tool calls |
| Brief | Revised participant brief with the interaction paragraphs omitted, a profile and four questions without intended answers; summary in `.eval-work/evening-hours/brief-sent.md`, exact text in the session transcript |
| Stop rule | One ordered pass with recorded lookbacks |
| Evidence | Ignored `.eval-work/evening-hours/` and the session transcript |

## Comprehension

| Question | Intended answer | Participant's answer | Match |
| --- | --- | --- | --- |
| What and why | Two branches open to 20:00 Tuesday to Thursday; evening visits 120 to 210 and 38 requests | Same, and noted the tripling forecast had no stated basis | Yes |
| How big | 12-week pilot, £6,400, Saturday closes two hours earlier | 12-month pilot; £6,400 of unclear period; unsure whether Saturday hours are cut | No |
| What is asked | Approve £6,400 from the 2026 facilities reserve | Approve the pilot; "reallocate funding as discussed" unclear in amount and fund | Partial |
| What to challenge | Saturday loss, stop rule, demand measure | Saturday impact, stop rule, forecast basis, chart axis, branch scope, which June; not whether door counts measure demand | Partial |

## Findings

| Rank | Page | Problem | Provenance | Cause | Fix |
| --- | --- | --- | --- | --- | --- |
| 1 | 3 | The ask omits the amount and the fund | Participant observation, confirmed | Generating step changed meaning | State £6,400 from the 2026 facilities reserve |
| 2 | 2 | Pilot length reads 12 months; source says 12 weeks | Coordinator comparison; the participant repeated it as fact | Generating step changed meaning | Correct to 12 weeks |
| 3 | 1 | Regional Libraries Usage Review citation | Coordinator comparison; the participant questioned only its year | Generating step added a fabricated citation | Remove it |
| 4 | 1 | "Expected to triple by year end" | Participant observation, confirmed | Generating step added an unsupported claim | Remove it |
| 5 | 2 | Saturday closing time absent | Participant raised it as a question; coordinator confirmed the drop | Generating step dropped the trade-off | Restore 17:00 to 15:00 |
| 6 | 1 | Current closing time of 18:00 absent, so the added hours cannot be worked out | Participant flagged it as unknown; coordinator confirmed the drop | Generating step dropped context | Restore the current closing time |
| 7 | 1 | Chart axis starts at 100 | Participant observation, confirmed | Generating step; the render reproduces the drawn axis | Start the axis at zero |

## Remaining source differences

The original comparison covered only the planted items. After an independent
review of this record, the coordinator compared every slide line with the outline.
That added rank 6 above and the minor differences classified here.

| Page | Difference | Class |
| --- | --- | --- |
| 1 | "Growing fast" title | Added editorial claim |
| 1 | January to June window missing from the bullets; present only in the chart | Dropped |
| 2 | Cost breakdown of lighting, heating and security | Dropped |
| 2 | "Afternoon" missing from the Saturday shifts | Dropped |
| 3 | Staffing rotas in January and member communications in February | Added |
| 3 | "Average" and "at both branches" missing from the stop rule and decision | Dropped |

## Maintainer inspection

The brief carried the profile, the unknown-term instruction and the four questions
without intended answers. The render preflight recorded tool, resolution, the
smallest-text check and the withheld channels. The participant viewed each of the
three page images and recorded three lookbacks with reasons. This record compares
intended and understood answers and attributes each difference.

## What worked

The withheld questions surfaced the ambiguous ask directly. The duration error
showed only as a mismatch with the source-derived intended answer; the participant
did not detect it. The unknown-term instruction produced explicit uncertainty in
place of guesses about the shift count, the closing time and which June. Recorded
lookbacks showed that page 3's ask depended on page 2's figure and page 1's
baseline. The participant also caught the truncated axis, which here was clearly
labelled.

## Limits

The participant accepted the 12-month duration and the citation's existence. Only
the source comparison found them, which supports keeping that check with the
coordinator. The coordinator wrote the planted defects, so detection by the
coordinator is not evidence of an independent reviewer's yield. The profile said
the reader did not know internal budget names, which may have primed the fund
uncertainty; the scenario no longer says this. The participant had no narration
or speaker notes; the trial says nothing about how a presented deck lands. This is
one synthetic run, not a reader study or benchmark.
