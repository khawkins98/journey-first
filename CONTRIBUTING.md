# Contributing

Keep changes tied to a demonstrated evaluation problem or useful capability. Make
the entrypoint short; put phase-specific instructions and templates in the skill's
references and assets. Do not turn a single application's constraint into a rule
for every product.

Use Conventional Commit titles for commits and PRs. Explain the problem, resulting
behaviour, checks and limitations. Do not add unsolicited co-author trailers, AI
signatures or tool branding. Preserve credits and licence notices. A draft PR is
not permission to merge or release.

## Documentation ownership

README owns orientation and first use. The skill owns the reusable evaluation
protocol; references own phase-specific detail. Templates support actual outputs.
The evaluation index owns scenario selection and links to dated execution records.
Keep expected findings out of participant briefs. Record proposed work as proposed.

Use plain punctuation and sentences, numbered lists or tables. Avoid em dashes,
bullet separators and unordered prose lists in original documentation. Preserve
third-party legal text and syntax where exact characters matter.

## Check a change

1. Run `python3 scripts/check.py` for local links, required skill assets, notices
   and basic discovery fields. This uses only the Python standard library and does
   not validate all YAML or prove behavioural quality.
   The pull-request workflow runs the same structural check without dependencies.
2. Run your agent platform's skill validator when available and record the tool
   used. Check that the description selects journey evaluation without pulling
   ordinary implementation work into scope.
3. For protocol changes, execute a relevant scenario in an isolated workspace.
   Give an independent participant the skill's participant briefing and raw task
   materials, without expected findings or implementation discussions. If no fresh
   context is available, report an informed trial instead.
4. Inspect generated evidence and the outcome, including intervention and causal
   uncertainty. A plausible report does not prove that a task was attempted.
5. When installation or packaging changes, inspect the selected skill folder as an
   independent artifact. All linked resources and required notices must travel.

Broaden validation when a failure or a changed claim requires it. Do not impose
full-product testing for a prose correction. Report skipped and blocked checks.

## Sources and reuse

Write the synthesis in our own words. Credit established methods and tool authors
in the skill's source reference and root source index. Link external manuals rather
than vendoring them. Before adapting or copying third-party expression, check its
terms and preserve required attribution, notices and modification records inside
the skill that distributes it. Unknown terms mean link and credit only.

Original contributions use the split in [LICENSING](LICENSING.md). This does not
relicense target projects, evaluation inputs or third-party material. Do not copy
private application code, real deliveries, credentials, participant transcripts or
unrelated repository history into examples or PRs.
