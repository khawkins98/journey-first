# Methods, tools and sources

Reviewed 17 November 2026. These sources inform the independently written protocol.
They are linked and credited, not vendored or relicensed. No author endorsement
is implied. Publication dates and versions identify research; mutable tool links
are references rather than pinned dependencies.

| Source and credit | Relationship and use |
| --- | --- |
| Wharton, Rieman, Lewis and Polson, [The Cognitive Walkthrough Method: A Practitioner's Guide](https://www.colorado.edu/ics/sites/default/files/attached-files/93-07.pdf), 1994 | Method foundation. Action-level questions inform expert judgments of learnability. The protocol is our expression, not a copy of the guide. |
| K. Anders Ericsson and Herbert A. Simon, [Protocol Analysis: Verbal Reports as Data](https://mitpress.mit.edu/9780262050470/protocol-analysis/), revised edition, 1993 | Foundation for verbal-report methods. An agent's narrated expectations are synthetic outputs and are not human verbal-report data. |
| Jakob Nielsen, [Thinking Aloud: The #1 Usability Tool](https://www.nngroup.com/articles/thinking-aloud-the-1-usability-tool/), 2012 | Practical background on people performing tasks and verbalizing thoughts. Inspires concise observation, not claims of human validity for agents. |
| Yuxuan Lu and colleagues, [UXAgent](https://arxiv.org/abs/2504.09407), revision 3, 19 September 2025 | Research reference for persona and browser simulation. Its stated aim includes rehearsing study designs before human studies. We require neither its framework nor its personas. |
| Vercel Labs, [agent-browser dogfood skill](https://github.com/vercel-labs/agent-browser/blob/main/skill-data/dogfood/SKILL.md) | Tool reference for exploratory testing with reproducible evidence. No instructions or scripts copied. Use the controller available in the target environment. |
| Anthropic, [webapp-testing skill](https://github.com/anthropics/skills/blob/main/skills/webapp-testing/SKILL.md) | Browser verification reference. Interaction capability does not itself define a user-research protocol. No skill content copied. |
| Microsoft, [Playwright Test Agents](https://playwright.dev/docs/test-agents) | Engineering reference for planning, test generation and repair. Useful after findings are verified; generated tests still need review. |

Task and state maps are representations of the work. Cognitive walkthroughs are
expert inspections. Visual agent sessions exercise implementation. Reproductions
and output comparisons establish particular defects. Human sessions provide
evidence about the participating users. Keep these claims distinct in reports.

Our contribution is the practical separation of briefings, evidence and diagnosis,
with bounded visual attempts and outcome-based retesting. Packaging it as a skill
makes it reusable; it is not a new scientific validation of simulated participants.
