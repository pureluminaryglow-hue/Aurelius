#!/usr/bin/env python3
"""Basic structural validation of this package (not behavioural testing)."""
from pathlib import Path
import re, json
root=Path(__file__).resolve().parents[1]
paths=sorted((root/'skills').glob('*/SKILL.md'))
assert len(paths)==13, f'Expected 13 skills, found {len(paths)}'
for p in paths:
    text=p.read_text(encoding='utf-8')
    parts=text.split('---\n',2)
    assert len(parts)==3 and parts[0]=='',p
    meta=dict(line.split(': ',1) for line in parts[1].strip().splitlines())
    name=meta['name']; desc=meta['description']
    assert re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*',name) and len(name)<=64,p
    assert name==p.parent.name and 0<len(desc)<=1024,p
    assert parts[2].strip() and len(text.splitlines())<=500,p
    print('PASS',name)
assert (root/'prompts/MASTER.md').is_file()
json.loads((root/'templates/knowledge-record.json').read_text())
print('PASS: 13 skills and required core artifacts (structural checks only)')
