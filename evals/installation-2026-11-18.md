# Installed-skill checks

18 November 2026. Journey First skill baseline: `0d60d30`.
The package was unchanged; this follow-up improves installation and first use.
The [README](../README.md#install-and-use) owns the maintained instructions.

## Setup and outcomes

Testing used disposable Git projects outside the source repositories. Complete
skill folders were copied into `.agents/skills` for Codex and `.claude/skills`
for Claude Code. No personal skill installation or credential changes were made.
Normal authenticated CLI access was reused only for the model task attempts.
The fixture was a fictional Python text-preview tool, with no real app data.

| Check | Actual outcome |
| --- | --- |
| Native README copy commands | Executed for both agent directories; all files and licence notices matched the source package byte for byte |
| Existing installation guard | A second copy refused without overwriting or creating a nested skill folder |
| Codex 0.167.0 discovery | Isolated app-server `skills/list` listed evaluate-user-journeys enabled at repository scope, with no package loader errors |
| Codex explicit invocation | A separate read-only CLI session invoked `$evaluate-user-journeys`, read the installed skill and supporting resources, and completed a static task-flow review |
| Claude Code 2.1.322 discovery | Startup registered evaluate-user-journeys as a skill and slash command from the temporary project |
| Claude explicit invocation | The request stopped at the account's weekly usage limit, so successful task execution is unverified |
| Skills CLI 1.9.0 local install | Installed complete copies for both agents; package bytes matched the source |
| Local-source refresh | After a disposable installed edit, repeating `add` restored the source package; local sources were skipped by `check` and `update` |
| Removal | Named CLI removal cleared this skill from both agent directories while preserving the two separately installed Reader First packages; native Codex rescan after removing only this folder likewise preserved them |

The native discovery process used a temporary Codex configuration directory and
no model call. The model task used the existing account with user configuration
ignored and the read-only sandbox. Claude used project settings, no MCP servers,
restricted read/skill tools and no persistent session. Its discovery is verified
through startup metadata, not a visually inspected interactive command menu.
The rate-limit response is not counted as a completed skill task.

## Scope and decision

The package already travelled intact. The missing maintained guidance was how to
install it, choose scope, invoke it, refresh a copy and remove it. The README now
provides those paths and distinguishes installed discovery from naming a checkout
path in a prompt. It also identifies the browser/controller and fresh-context
prerequisites without promising those tools come with the skill.

No protocol or skill-body changes were justified. No application was visually
tested in this installation check. Personal-scope installs, implicit triggering,
interactive selectors, successful Claude task execution and a private GitHub
remote install were not exercised. Authenticated private checkout access is a
prerequisite; the local-checkout route was tested. The fixture review does not
establish human usability or general evaluation quality.

Raw CLI outputs and the disposable fixture remain in local untracked test
storage. No credentials or transcripts are distributed here. Companion checks
covered Reader First's two packages; each repository records its relevant result.
Structural and platform validation supplement these runtime observations, rather
than replacing them.

## Red-team follow-up

A fresh reviewer reproduced a failed-target-directory case in the original copy
example: after `cd` failed, the remaining commands installed into the caller's
current directory and returned success. The example now chains directory change,
directory creation, destination guards and copy, and quotes the target path.
A failed directory change stops installation. The original positive checks above
did not cover this case; this follow-up records the added coverage.

The revised README blocks were executed for all three companion packages in both
agent directories, using disposable source and target paths containing spaces.
Complete package bytes matched; repeated copies, existing files, broken symlinks
and directory symlinks were refused without altering their contents or targets.
Missing target directories returned failure and wrote no installation in the
caller's directory. No personal installations or model calls were needed for
these command checks. No additional correctness blocker was identified.

## Antigravity check

On 21 November 2026, a complete copy was placed in Antigravity's documented
personal directory, `~/.gemini/config/skills`. A fresh `agy` session listed the
skill with its current description, and typing `/evaluate-user-journeys` loaded
its instructions. No evaluation task was run in Antigravity.

Personal installation receipts are kept locally, not in this repository.
