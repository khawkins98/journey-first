#!/usr/bin/env python3
"""Check local documentation links and the installable skill's basic contract.

Uses only the standard library. This is not a complete YAML validator or a
behavioural evaluation of the skill. Run a platform validator separately.
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / 'skills' / 'evaluate-user-journeys'


def check():
    errors = []
    required = [
        'SKILL.md', 'agents/openai.yaml', 'LICENSE', 'LICENSE-MIT', 'LICENSING.md',
        'references/protocol.md', 'references/methods-and-tools.md',
        'references/static-artifacts.md',
        'assets/study-brief.md', 'assets/participant-brief.md',
        'assets/session-notes.md', 'assets/findings.md', 'assets/report.md',
    ]
    for name in required:
        if not (SKILL / name).is_file():
            errors.append(f'Missing skill resource: {name}')
    entry = SKILL / 'SKILL.md'
    text = entry.read_text() if entry.exists() else ''
    front = re.match(r'\A---\n(.*?)\n---\n', text, re.S)
    if not front:
        errors.append('Missing skill frontmatter')
    else:
        fields = dict(re.findall(r'^(name|description): (.+)$', front[1], re.M))
        if fields.get('name') != SKILL.name or not fields.get('description'):
            errors.append('Missing or inconsistent skill discovery fields')
    count = 0
    files = [p for p in ROOT.rglob('*.md') if not any(
        part.startswith('.') or part == 'node_modules'
        for part in p.relative_to(ROOT).parts
    )]
    for path in files:
        text = path.read_text()
        # Ignore fenced examples when checking prose links and punctuation.
        prose = re.sub(r'^```.*?^```[^\n]*$', '', text, flags=re.M | re.S)
        if '\u2014' in prose or '\u2022' in prose:
            errors.append(f'{path.relative_to(ROOT)}: prohibited prose punctuation')
        if re.search(r'^\s*[-*+]\s+\S', prose, re.M):
            errors.append(f'{path.relative_to(ROOT)}: unordered prose list')
        for target in re.findall(r'\]\(([^)]+)\)', prose):
            if re.match(r'[a-z]+:', target):
                continue
            count += 1
            dest, _, anchor = target.partition('#')
            resolved = (path.parent / dest).resolve() if dest else path
            if not resolved.exists():
                errors.append(f'{path.relative_to(ROOT)}: missing {target}')
                continue
            if path.is_relative_to(SKILL) and not resolved.is_relative_to(SKILL):
                errors.append(f'{path.relative_to(ROOT)}: link escapes skill: {target}')
            if anchor and resolved.suffix == '.md':
                headings = re.findall(r'^#+\s+(.+)$', resolved.read_text(), re.M)
                anchors = [re.sub(r'[^\w\- ]', '', h.lower()).replace(' ', '-') for h in headings]
                if anchor not in anchors:
                    errors.append(f'{path.relative_to(ROOT)}: missing anchor {target}')
    for name in ['LICENSE', 'LICENSE-MIT']:
        if (ROOT / name).exists() and (SKILL / name).exists():
            if (ROOT / name).read_bytes() != (SKILL / name).read_bytes():
                errors.append(f'Skill {name} differs from root legal text')
    if errors:
        print('\n'.join(errors), file=sys.stderr)
        return 1
    print(f'Checked {len(files)} Markdown files, {count} local links and skill resources.')
    print('Structural checks passed. Behaviour and full YAML syntax require separate checks.')
    return 0


if __name__ == '__main__':
    raise SystemExit(check())
