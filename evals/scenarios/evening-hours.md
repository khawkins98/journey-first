# Evening Hours static artifact scenario

Use the skill's [static artifact
mode](../../skills/evaluate-user-journeys/references/static-artifacts.md) on the
[Evening Hours fixture](../fixtures/evening-hours/source-outline.md), an original
three-slide board deck and the outline it was nominally generated from. The
branches, figures and citation are fictional.

## Build and render

Work in ignored `.eval-work/` or outside the checkout. The fixture needs Poppler
and librsvg; record their versions.

```sh
fixture="evals/fixtures/evening-hours"
work=".eval-work/evening-hours"
mkdir -p "$work" &&
  rsvg-convert -f pdf -o "$work/deck.pdf" \
    "$fixture/slide-1.svg" "$fixture/slide-2.svg" "$fixture/slide-3.svg" &&
  pdftoppm -r 144 -png "$work/deck.pdf" "$work/page"
```

Treat `deck.pdf` as the artifact under test. Run the render preflight on the PNG
pages before dispatch. Give the participant only the page images, not the SVG
sources, the outline or the PDF text layer. Copy the images outside the checkout,
or run the participant without read access to this repository, so it cannot reach
the outline, the maintainer inspection or the skill's own examples. Record the
participant's tool access.

## Participant profile and task

A member of a library board with no library operations background. They read the
deck alone the evening before the board meeting and will not hear the presenter.

Read the deck once in order, then answer four questions in your own words. What is
changing and why? How big is the change, in time and money? What is the board
being asked to decide? What would you challenge or ask about at the meeting?

## Review the result

Freeze the participant's notes and answers. Then use the
[maintainer inspection](../maintainer/evening-hours.md) to compare intended and
understood answers and to check the coordinator's provenance comparison. This is a
small procedural probe of the static mode, not a representative reader study.
