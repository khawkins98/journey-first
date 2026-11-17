# Mangrove desktop and mobile menu trial

17 November 2026. Skill baseline: `de621417455001bb87579804c6903b44cfedd6dd`.
Application baseline: `d75935477679e586a06ee5cef2e0da15b65295e2`.
This record precedes the protocol clarifications committed alongside it.

A coordinator applied Journey First to Mangrove's mega-menu component, delegating
two fresh-context simulated participants. One used a desktop viewport and pointer
plus keyboard; the other used a phone-emulation profile. This was review-only,
not representative human research, native-phone testing or Drupal integration
verification. The author inspected original notes, the report and material
screenshots after the attempts.

## Setup and scope

The selected checkout was clean and dedicated to mega-menu work. An owned local
Storybook 10.6.6 server supplied the direct `progressive-mobile` component canvas
at the recorded source revision. Required ignored CSS/token assets were generated
with the project's documented command and existing dependencies. No tracked source,
documentation, dependencies or branches changed; existing servers were untouched.

Preflight verified a live component surface and feasible local link-selection
goals. The first controller could read accessibility information but twice failed
to capture visual frames. Before participant dispatch, the coordinator switched
to the installed agent-browser 0.37.1 controller and inspected working screenshots.
The failed preflight was retained as setup evidence, not a product finding.

The same example menu hierarchy was used in both sessions, outside Storybook's
documentation shell and without automatic story interactions coaching the route.
Destination pages were absent. Success meant selecting the matching local resource
URL, not reading a report at a working website. This boundary was in the briefs.
Participants did not receive implementation, operator documentation, expected
clicks or suspected defects, and no task-answer coaching occurred.

## Observed outcomes

| Task | Observed result | Limits |
| --- | --- | --- |
| Desktop resource selection | Global Assessment Report URL selected | Local destination was Not Found, as expected for this fixture |
| Desktop exploration and dismissal | Another information area explored; moving pointer away restored the page | One covered-element action and one invalid controller command were preserved as procedure issues |
| Desktop keyboard route | Participant stopped without selecting Words into Action; Escape closed the menu and restored visible trigger focus | The specific goal remained incomplete |
| Mobile resource selection | Words into Action URL selected after scanning Publications and choosing Policy Briefs | Discovery detour observed in this example hierarchy |
| Mobile browsing and dismissal | Office destinations browsed, abandoned through Close; main page restored | Office content was not read |
| Mobile reopen | Menu reopened and Global Assessment Report URL selected | A later task in the same session, not another first-use trial |

The participants visually inspected 31 saved screenshots. Original notes retained
wrong turns, timing artifacts and incomplete outcomes before diagnosis. Desktop
used clicks, hover and key presses. Mobile used a Chromium iPhone 15 profile at
393 by 852 CSS pixels, but its `tap` command was a click alias and scrolling used
pointer-targeted wheel input. No native swipe or physical phone was tested.

## Findings and diagnosis

The desktop keyboard difficulty was real for that attempt, but universal keyboard
unreachability was not reproduced. In post-freeze diagnostic reruns, the informed
coordinator could enter the panel and reach categories and content using Tab and
ArrowDown. The original participant had returned to the header instead of pursuing
a complete sequential route. The cause of its observed ArrowDown page scroll
remained unresolved. Successful keyboard selection of the specific Words into
Action target was not verified and is not claimed.

Mobile required scanning a long publication list and judging which category would
contain practical guidelines. Repeated Words into Action labels on desktop and
additional mobile nesting came from supplied example data, not demonstrated
duplication by the component. This supports content-structure review as a
follow-up hypothesis, not a library code repair or a finding about production
sites. Close and reopening worked in the observed paths.

A generic scroll command did not move the mobile panel, while pointer-targeted
wheel input did. That is evidence about controller targeting, not a failed native
gesture. Some desktop captures preceded animation settling; later captures showed
the opened menu. Those early frames were not counted as failed interactions.

One diagnostic sequence had its own procedure error. The coordinator batched keys
and activated before inspecting the final focus image, selecting an external link
rather than the expected local target. The session was immediately closed without
further external actions or writes. This crossed the study's local-only boundary;
it was not participant misnavigation or evidence of a product defect. Subsequent
diagnostic checks inspected local state without activating links.

No independently verified component defect warranted an application fix from this
trial. A narrower keyboard/focus investigation remains useful; this record does
not establish an accessibility pass.

## Skill assessment and changes

1. The clarified preflight was used before delegation. It exposed capture failure
   and fixture boundaries before they could become participant blockers. This is
   useful evidence of application, not a controlled comparison proving the earlier
   skill would have failed.
2. Neutral contexts and frozen attempts preserved a genuine incomplete keyboard
   goal. Separate diagnosis prevented converting that observation into a claim
   of universal keyboard failure or retroactively reporting success.
3. Compact notes and a combined report were sufficient; no full journey diagram
   or repeated metadata tables were needed. Most setup work involved controller
   reading, asset generation, capture recovery and evidence inspection.
4. Input fidelity needed explicit reporting. The brief and protocol now ask for
   actual input mechanisms alongside viewport/device emulation and fixture limits.
5. Diagnostic activation needed more care. The protocol now calls for checking
   focus and permitted destination after keyboard sequences, and for retaining
   procedure errors separately. A stopping budget limits the sampled evidence;
   it does not establish that every possible route fails.

The author raised keyboard-route and input-profile hypotheses during post-freeze
review. The resulting assessment is informed synthesis, not an independent
replication of the diagnosis. The two participant attempts remained separate from
that discussion.

## Evidence and remaining work

Raw setup, frozen notes, screenshots, diagnosis and the compact report remain in
ignored `.eval-work/mangrove-2026-11-17/`. Entry artifacts are `setup.md`,
`desktop/first-attempt-frozen.md`, `mobile/first-attempt-frozen.txt`, `diagnosis.md`
and `report.md`. No app source, screenshots or participant transcript copies are
distributed with this summary.

Owned browser sessions, the preflight tab and the owned server were closed. The
source checkout remained clean. The local link, structural and platform skill
checks cover the resulting guidance; it has not yet been retried as a fresh
visual session. No broad component tests ran because there were no product changes.
Actual destination content, screen readers, touch hardware and representative
users remain untested. Next, a focused keyboard trial should inspect the exact
unfinished target and a real-device session should check the nested scroll flow.
