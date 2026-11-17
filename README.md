# Journey First

An agent skill for reviewing user journeys, testing the interface and verifying
improvements.

I made this because individual screen fixes kept arriving before we had checked
whether someone could complete the whole task. Journey First brings task analysis,
cognitive walkthroughs and visual agent sessions into a repeatable process.

The foundations belong to their authors. This project contributes the evaluation
protocol, agent briefings and evidence templates. See the [sources](SOURCES.md).

## Use the skill

From a checkout, ask your agent:

> Use the evaluate-user-journeys skill at
> skills/evaluate-user-journeys/SKILL.md to review the checkout flow in my app.
> Start with the user task, test the visible interface and report findings with
> evidence. Do not implement changes yet.

You can also install from a local checkout using the
[Skills CLI](https://github.com/vercel-labs/skills):

```sh
npx skills add /absolute/path/to/journey-first --skill evaluate-user-journeys
```

For agents without that CLI, copy the complete `skills/evaluate-user-journeys`
folder into their supported skills directory. Keep its references, templates and
licence files together. The skill requires an available browser or application
controller for visual testing; it does not install one or upload application data.

## What it does

1. Establish the user's goal, starting state and observable success.
2. Review the relevant decisions, state changes and recovery paths.
3. Give a fresh agent a neutral task and have it operate the visible application.
4. Preserve observations, reproduce material findings and check their causes.
5. When fixes are requested, retest the journey and inspect the actual outcome.

Choose the parts the task needs. A quick flow review need not launch a browser;
a small interaction fix need not trigger a whole-product study. Use the project's
existing controller and respect its instructions and the user's authorization.

Agent sessions establish what happened in those sessions. Their narration suggests
possible user difficulties; it does not establish human feelings, comprehension
or success rates. The skill has been exercised on several applications, including a confirmed
export defect followed by a [repair and fresh recipient retest](evals/pdf-handoff-retest-2026-11-17.md). This is evidence
of practical use, not general effectiveness. The [evaluation index](evals/README.md)
distinguishes completed checks from proposed dogfooding.

## Develop and dogfood

[CONTRIBUTING](CONTRIBUTING.md) covers validation and changes. Start with the
[synthetic trial](evals/README.md#first-trial), then apply the skill to an authorized
application journey. Keep application-specific instructions in that application's
repository and real source files or participant data outside this one.

## License

Original prose uses [CC BY 4.0](LICENSE). Code, configuration and code/command
examples use [MIT](LICENSE-MIT). The [licence map](LICENSING.md) defines the split.
Each installable skill carries both full texts and its own licence map. Referenced
works retain their own terms.
