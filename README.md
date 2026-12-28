# Journey First

An agent skill for reviewing user journeys, testing the interface and verifying
improvements.

I made this because individual screen fixes kept arriving before we had checked
whether someone could complete the whole task. Journey First brings task analysis,
cognitive walkthroughs and visual agent sessions into a repeatable process.

It adapts two established methods. In think-aloud usability testing, a person
works through a task and says what they expect and see. In a cognitive
walkthrough, a reviewer checks each step for whether the user would notice the
action, connect it to their goal and recognize progress. Here a blinded agent
stands in for the participant, so its narration suggests problems to reproduce
rather than measuring what people think.

The foundations belong to their authors. This project contributes the evaluation
protocol, agent briefings and evidence templates. See the [sources](SOURCES.md).

## Install and use

The installable package is `skills/evaluate-user-journeys`. It works as an
instruction-based skill in Claude Code, Codex and Antigravity. Installation
carries the protocol, templates and licence notices. The repository's evaluation records
support development; you do not need to load them for an ordinary task.

Use a signed-in Claude Code, Codex or Antigravity that supports skills. The manual commands
use Git and a macOS/Linux shell. On Windows, copy the same complete folders with
your file manager or equivalent shell commands. Only the optional Skills CLI
route needs Node.js.

### Install the complete folder

1. Reuse a local Journey First checkout, or clone the private repository with
   authenticated Git access:

   ```sh
   git clone https://github.com/khawkins98/journey-first.git
   ```

2. Choose the agent and scope. Project scope makes the skill available in that
   repository; personal scope makes it available across your projects. These are
   the native locations in the [Codex documentation](https://learn.chatgpt.com/docs/build-skills)
   and [Claude Code documentation](https://code.claude.com/docs/en/skills#choose-where-skills-load).

   | Agent | Project directory | Personal directory |
   | --- | --- | --- |
   | Codex | `.agents/skills` | `~/.agents/skills` |
   | Claude Code | `.claude/skills` | `~/.claude/skills` |
   | Antigravity (`agy`) | `.agents/skills` | `~/.gemini/config/skills` |

   Antigravity documents these locations in its built-in `agy-customizations`
   skill rather than a public page.

3. From the repository you want to evaluate, copy the complete folder. Replace
   both absolute paths. Change `skills_dir` for Claude Code or personal scope;
   for example, use `"$HOME/.claude/skills"` for personal Claude Code skills.

   ```sh
   journey_first_checkout="/absolute/path/to/journey-first"
   skills_dir=".agents/skills"
   cd "/absolute/path/to/target-repository" &&
     mkdir -p "$skills_dir" &&
     test ! -e "$skills_dir/evaluate-user-journeys" &&
     test ! -L "$skills_dir/evaluate-user-journeys" &&
     cp -R "$journey_first_checkout/skills/evaluate-user-journeys" "$skills_dir/evaluate-user-journeys"
   ```

   The copy stops if the target directory is missing or that installation already
   exists. Inspect it before replacing it. Keep the references, templates and
   licence texts together; copying only
   `SKILL.md` loses required resources.

### Pin and record the installed version

For a reproducible installation, select a reviewed commit in a separate, clean
tool checkout before copying. Replace the path and revision below; the revision
is the full commit hash you have reviewed.

```sh
reviewed_revision="replace-with-reviewed-full-commit"
git -C "/absolute/path/to/journey-first" checkout --detach "$reviewed_revision" &&
  git -C "/absolute/path/to/journey-first" rev-parse HEAD
```

Keep a local installation receipt with the repository URL, printed commit hash,
skill name, destination, scope, agent version and verification date. Note any local
package edits or extra files; a commit alone identifies only the tracked source.
Record discovery and task execution as separate results. Keep the receipt with
your own notes; it describes your machine rather than the package. The
[installation checks](evals/installation-2026-11-18.md) record what was verified
for the documented commands.

### Verify and start a task

Start a new session in the target repository and invoke the skill at the start
of your message.

| Agent | Invocation |
| --- | --- |
| Claude Code | `/evaluate-user-journeys` |
| Antigravity (`agy`) | `/evaluate-user-journeys` |
| Codex | `$evaluate-user-journeys` |

Typing `$` in Codex or `/` in Claude Code lists available skills. If the skill
is missing, check that the chosen scope contains `evaluate-user-journeys/SKILL.md`,
then restart. Check for duplicate project and
personal installations if the wrong copy appears.

Check the loaded `SKILL.md` path against the destination and scope you selected,
using the host's skill details where available. Check its enabled state if the
host exposes that setting. In the first task, inspect which skill and supporting
files actually load. If a model, account or tool limit prevents a task run, record
execution as unverified even when discovery succeeded.

Copy a prompt and keep the invocation for your agent. In Claude Code and
Antigravity, keep `/evaluate-user-journeys` at the very start of the message and
add your task details after the prompt. In Codex, keep `$evaluate-user-journeys`
and add details before or after the prompt. Useful details are the entry point or
material, the intended user and what success looks like.

**Review a proposed flow**

```text
/evaluate-user-journeys $evaluate-user-journeys Walk through the proposed flow I described using the supplied material. Flag where a user might get stuck or need a way back. Review only.
```

**Test a live flow**

```text
/evaluate-user-journeys $evaluate-user-journeys Try the task I described in the visible app. Show evidence of what worked and where you got stuck. Leave the app unchanged.
```

**Fix and retest a flow**

```text
/evaluate-user-journeys $evaluate-user-journeys Reproduce the issue I described and save evidence of the first attempt. Fix it and verify the original task from start to finish. Keep the changes local.
```

**Read a document, deck or PDF as its audience would**

```text
/evaluate-user-journeys $evaluate-user-journeys Have a fresh participant read the supplied document as the reader I described, then say what it asks and what they would challenge. Compare that with the intended answers I give you separately, and check its figures and citations against the source.
```

Supply the app entry point and materials for your actual task. Check that the
agent loads the skill before assessing the result. A visual test needs an
available browser or application controller. An independent simulated participant
needs a fresh agent context and authorization to delegate. When those are absent,
the skill can still support a labelled flow review or informed check. It does not
install tools, upload application data or promise a human usability study.

To try from a checkout without installing, name the complete path in your prompt:
“Use the skill at `/absolute/path/to/journey-first/skills/evaluate-user-journeys/SKILL.md`
to review this flow.” This is explicit reference use, rather than installed
discovery.

### Update or remove

For a pinned detached checkout, select the next reviewed commit explicitly. For a
branch checkout, review upstream changes and update it, for example with
`git pull --ff-only` from that checkout. Back up local edits in the installed
copy, remove only the selected skill folder, then repeat the complete copy.
Updating the checkout alone does not update a copied installation. Update the
receipt after copying and rechecking discovery and task execution.

For personal copies with no local edits, this loop refreshes all three agents
from an updated checkout. It replaces each installed folder without inspecting
it, so compare any copy you may have edited first, and remove directories for
agents you do not use.

```sh
journey_first_checkout="/absolute/path/to/journey-first"
for skills_dir in "$HOME/.claude/skills" "$HOME/.agents/skills" "$HOME/.gemini/config/skills"; do
  rm -rf "$skills_dir/evaluate-user-journeys" &&
    cp -R "$journey_first_checkout/skills/evaluate-user-journeys" "$skills_dir/evaluate-user-journeys"
done &&
  git -C "$journey_first_checkout" rev-parse HEAD
```

Start a new session in each agent afterwards so it loads the new copy.

To uninstall, remove only `evaluate-user-journeys` from the project or personal
skills directory you chose, then start a new agent session. Leave other skills
intact. If it still appears, check the other scope for another copy.

### Optional: Skills CLI

With Node.js 22.20 or later, the [Skills CLI](https://github.com/vercel-labs/skills)
can install the package from your authenticated checkout. Run this from the target
repository and select your agent; add `-g` for personal scope:

```sh
npx skills@1.12.2 add /absolute/path/to/journey-first --skill evaluate-user-journeys
```

For a local-path CLI installation, review and update the checkout, back up any
installed edits, then repeat the same `add` command to refresh the package. The
CLI's update checker does not track updates for local sources. Use
`npx skills@1.12.2 remove evaluate-user-journeys` to remove its CLI-managed
installation. Match the original project or personal scope and review the selected
installation before changing it. Manual copies are managed separately. See the
[CLI reference](https://github.com/vercel-labs/skills/blob/main/docs/commands.md)
for scope options.

## What it does

1. Establish the user's goal, starting state and observable success.
2. Review the relevant decisions, state changes and recovery paths.
3. Give a fresh agent a neutral task and have it operate the visible application.
4. Preserve observations, reproduce material findings and check their causes.
5. When fixes are requested, retest the journey and inspect the actual outcome.

Decks, documents and exported PDFs use the same steps. Pages act as screens and
the outcome is comprehension or a decision the reader can act on.

Choose the parts the task needs. A quick flow review need not launch a browser;
a small interaction fix need not trigger a whole-product study. Use the project's
existing controller and respect its instructions and the user's authorization.

Agent sessions establish what happened in those sessions. Their narration suggests
possible user difficulties; it does not establish human feelings, comprehension
or success rates. The skill has been exercised on several applications, including a confirmed
export defect followed by a [repair and fresh recipient retest](evals/pdf-handoff-retest-2026-11-17.md). This is evidence
of practical use, not general effectiveness. The [evaluation index](evals/README.md)
distinguishes completed checks from proposed dogfooding.

## Companion project

Reader First has skills for improving repository documentation and preparing
commit messages and pull requests.

https://github.com/khawkins98/reader-first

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
