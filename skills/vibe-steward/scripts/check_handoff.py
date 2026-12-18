#!/usr/bin/env python3
"""Check the current relay, Git checkpoint and verification references."""
from __future__ import annotations

import os
import sys

sys.dont_write_bytecode = True
from check_evidence import RELAY, commit, git, main, one


def check_handoff(audit, path, fields):
    """Read-only check of relay completeness, Git state and evidence."""
    for key in ('completed', 'risks', 'next'):
        if not fields.get(key):
            audit.report(path, 'review missing ' + key)
    for key in ('remote push performed', 'deployment performed'):
        if one(fields, key).upper() not in ('YES', 'NO', 'N/A'):
            audit.report(path, 'review missing or ambiguous ' + key)
    if one(fields, 'deployment performed').upper() == 'YES':
        for key in ('deployed revision', 'runtime verification'):
            if one(fields, key).upper() in ('', 'N/A', 'UNKNOWN'):
                audit.report(path, 'unconfirmed ' + key, error=True)
    root = audit.root
    if not (root / '.git').exists():
        audit.summary.append('git=not-a-repository-root')
        if fields.get('working tree') and one(fields, 'working tree').upper() != 'N/A':
            audit.report(path, 'Git state unavailable', error=True)
        return
    status = git(root, 'status', '--porcelain=v1', '-z', '--no-renames', '--untracked-files=all')
    if status is None:
        audit.report(path, 'Git status unavailable', error=True)
        return
    files = {os.fsdecode(record[3:]) for record in status.split(b'\0') if record}
    actual = 'DIRTY' if files else 'CLEAN'
    audit.summary.append(f'git={actual}/{len(files)}')
    recorded = one(fields, 'working tree').upper()
    if recorded != actual:
        audit.report(path, 'missing or mismatched working tree', error=bool(recorded))
    head = git(root, 'rev-parse', '--verify', 'HEAD^{commit}')
    for key in ('base revision', 'final head'):
        value = one(fields, key)
        if not value:
            audit.report(path, 'missing ' + key)
        elif value == 'N/A' and (key == 'base revision' or not head):
            continue
        elif value == 'SELF' and key == 'final head':
            if not head or git(root, 'show', 'HEAD:' + RELAY) != path.read_bytes():
                audit.report(path, 'relay differs from HEAD', error=True)
        else:
            found = commit(root, value)
            if not found or (key == 'final head' and found != head):
                audit.report(path, 'invalid or stale ' + key, error=True)
    if recorded == 'DIRTY':
        if one(fields, 'if dirty, reason').upper() in ('', 'N/A'):
            audit.report(path, 'missing dirty reason', error=True)
        declared = set(fields.get('uncommitted file', []))
        for listing in fields.get('uncommitted files if dirty', []):
            if listing.upper() != 'N/A':
                declared.update(item.strip(' `') for item in listing.split(','))
        if declared != files:
            audit.report(path, 'outstanding file list differs from Git', error=True)


if __name__ == '__main__':
    raise SystemExit(main(check_handoff))
