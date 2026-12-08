#!/usr/bin/env python3
"""Copy instruction folders to an explicit destination; default dry-run."""
import argparse
from pathlib import Path
import shutil
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('destination',type=Path)
p.add_argument('--apply',action='store_true')
a=p.parse_args()
source=Path(__file__).resolve().parents[1]/'skills'
dest=a.destination.expanduser().resolve()
if dest==source or source in dest.parents:
    p.error('Choose a destination outside the source skills directory')
for skill in sorted(source.iterdir()):
    if not (skill/'SKILL.md').is_file(): continue
    target=dest/skill.name
    if target.exists() or target.is_symlink():
        print('SKIP existing:',target); continue
    print('COPY' if a.apply else 'WOULD COPY',target)
    if a.apply:
        dest.mkdir(parents=True,exist_ok=True)
        shutil.copytree(skill,target)
