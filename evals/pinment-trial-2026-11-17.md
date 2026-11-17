# Pinment persistence and handoff trial

17 November 2026. Skill baseline: `40ae6753a1391960eb407d546e42f735f002e954`.
Pinment baseline: `b1156c0ebcd0dd999eae225658a4c82c7dea35aa`.
The handoff clarifications committed with this record follow the trial.

A coordinator used Journey First for a local author-and-recipient evaluation,
with separate fresh-context role agents and isolated browser storage. This tested
persistence and portable review artifacts rather than another navigation-only
flow. It was an assisted synthetic trial, not human research or an independent
measurement of the skill's effectiveness.

## Setup and task

Pinment's current Vite development build and an original synthetic event page ran
on separate loopback servers. The fixture stayed unchanged throughout the exchange
and had no CSP restrictions. Only synthetic annotations and local downloads were
permitted; real webpages, production navigation, messages and product edits were
excluded. Existing dependencies were used and the Pinment checkout stayed clean.

The coordinator verified a live app, target and runtime bundle before dispatch.
Orca could read the page but failed visual capture; an installed agent-browser
0.37.1 fallback produced inspected screenshots. Desktop headless Chromium with
click and keyboard input was used. There was no native browser chrome or physical
mobile test.

The author task was to comment on date, capacity and button copy, edit a comment,
recover the draft after reload and produce actual share and JSON artifacts. The
recipient task was to reconstruct that review, reply to the date discussion, mark
only that discussion resolved and return an updated artifact. Neither role was
given implementation details or suspected defects.

## Attempts and outcomes

| Attempt | Observed outcome | Assistance and limits |
| --- | --- | --- |
| Author initial setup | Visible help read; no annotations created before bookmarklet installation boundary | Controller could not operate browser bookmarks chrome; original attempt frozen |
| Author continuation | Three anchored comments and an edit created; reload/resume retained them; URL and JSON generated | Exact bookmarklet entrypoint from the visible product link was launched technically, including after reload |
| Recipient JSON attempt | No JSON imported through the native chooser | Isolated receiver; bookmarklet setup assisted; detached file-picker interaction unavailable to controller |
| Recipient URL continuation | Original generated URL pasted through normal local UI and all comments reconstructed | Alternate artifact and named paste route supplied after freezing the JSON attempt; task assistance, not unassisted discovery |
| Clean recipient URL repeat | Same comments reconstructed in new storage; reply and requested resolution added; updated URL and JSON generated | Same informed participant, not another fresh first-use assessment |

The generated URL used the application's canonical production host. It was not
opened on production or rewritten. The recipient used the original URL in the
local product's visible paste field. This checks its payload reconstruction, not
production-hub click-through onboarding. Local target URLs still require the
recorded local servers; no globally portable review claim follows.

The clean-repeat request arrived after the first assisted URL reconstruction and
reply had already occurred. Both attempts were preserved instead of replacing
the earlier record. App-state isolation in the repeat was independent of the
participant's now-learned route.

## Actual output verification

After first attempts were frozen, the coordinator decoded the original generated
URLs and compared them with actual downloaded JSON. The parent reviewer independently
repeated the artifact assertions and inspected material recovery/reply screenshots.

1. Both original URL payloads exactly matched their respective downloaded JSON.
2. All three original comments survived with their IDs, target selectors, offsets,
   fallback coordinates, categories, authors and edited text unchanged.
3. The recipient added the requested reply and resolved the date discussion only.
   The other two discussions remained open without replies.
4. Selectors matched the fixture's distinct date, capacity and button elements.
   Target URL and fixture content remained unchanged.

The resolved discussion does not mean the underlying webpage was corrected. This
trial verified annotation state and handoff artifacts, not source-page edits.

## Findings and tracker decision

No concrete Pinment defect justified a tracker issue. Browser bookmarklet setup
and JSON picker access were controller boundaries. Limited post-freeze source
inspection confirmed detached file-input creation, consistent with the unavailable
DOM upload path; it did not demonstrate that a normal browser's chooser is broken.

The canonical share hostname was an observed application default, not a proven
incorrect output. Its payload was correct and reconstructed through the visible
local paste route. Unassisted recipient onboarding and native JSON import remain
unverified rather than recorded as product failures. No app changes or regression
suite were required for this review-only trial.

## Skill lessons and refinement

1. Preserve different persistence claims. Author draft recovery and recipient
   reconstruction are distinct checks. A fresh agent alone cannot prove that
   sender cache or local storage was excluded from the exchange.
2. Use real artifacts. Comparing generated URLs, downloaded JSON and returned
   reply/status data produced stronger evidence than a share button or toast.
3. Separate assistance types. Technical bookmarklet activation allowed downstream
   testing but did not validate installation. Naming a paste route and supplying
   another artifact were task hints, not merely technical setup.
4. Keep handoff prerequisites proportionate. A recipient can legitimately have a
   tool installed without inheriting the review being tested. Avoid making every
   transfer test depend on re-testing unavailable browser chrome.

The skill now routes handoff tasks to a conditional protocol section, covering
real artifacts, recipient knowledge, independent application state, fixture/service
lifetime and received/returned output comparisons. The study brief includes a
handoff field. Visual-testing guidance distinguishes technical setup from task
assistance and excludes injected state from proof of actual product recovery.

These isolation and artifact requirements were explicit in the parent's trial
brief; they were not independently selected by the original skill. The refinement
makes that useful study design reusable. Templates were used as checklists and
combined into compact notes/report; a diagram and full methods review were not
needed. Tool setup and recovery remained the main sources of overhead.

## Evidence and limits

Raw reports, frozen attempts, screenshots, fixture and original artifacts remain
in ignored `.eval-work/pinment-2026-11-17/`. Entry files include `report.md`,
`setup-process.md`, `artifact-verification.json`, `author/attempt-notes.txt`,
`recipient/first-pass-notes.txt` and `recipient/assisted-continuation-notes.txt`.
Decoded verification copies are separate from original downloads. No raw payloads,
app source or transcript copies are included in this summary.

Owned browser sessions and servers were closed after verification. Structural,
link and platform checks cover the refined skill, which has not yet been retried
in a new visual study. Native import, production click-through, another recipient
reimport of the returned review, strict CSP, PDF, extensions and human learnability
remain untested. The completed claim is an assisted, same-machine URL-payload and
artifact exchange with verified content preservation.
