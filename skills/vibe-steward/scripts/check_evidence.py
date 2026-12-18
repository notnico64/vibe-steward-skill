#!/usr/bin/env python3
"""Check reported verification and local evidence references without running tests."""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True
from check_memory import Audit, HEADING, visible_lines


RELAY = 'handoff/CURRENT_HANDOFF.md'
FIELD = re.compile(r'^\s*(?:[-*] +)?([^:：]{1,50})[:：]\s*(.+?)\s*$')
ALIASES = {
    '状态': 'status', '范围': 'scope', '环境': 'environment', '结果': 'result',
    '命令': 'command', '方法': 'method', '证据': 'evidence', '限制': 'limitations',
    '版本': 'revision', '验证': 'verification', '验收': 'verification',
    'task just completed': 'completed', '本轮完成': 'completed', '已完成': 'completed',
    'known problems': 'risks', '风险': 'risks', '未解决问题': 'risks',
    'recommended next task': 'next', '下一步': 'next', '基础版本': 'base revision',
    '最终版本': 'final head', '工作区': 'working tree', '未提交原因': 'if dirty, reason',
    '未提交文件': 'uncommitted file', '推送': 'remote push performed',
    '部署': 'deployment performed', '部署版本': 'deployed revision', '运行验证': 'runtime verification',
}


def key_for(label):
    key = label.strip(' *').casefold()
    return ALIASES.get(key, key)


def parse(text):
    fields, runs = {}, []
    section = ''
    target = fields
    for _, line in visible_lines(text):
        heading = HEADING.match(line)
        if heading:
            section = key_for(heading.group(2))
            target = fields
            if section == 'verification':
                target = {}
                runs.append(target)
            continue
        if not line.strip():
            continue
        if section in ('completed', 'risks', 'next', 'tests/build performed'):
            value = line.strip(' -*')
            if value and not value.upper().startswith('TODO'):
                fields.setdefault(section, []).append(value)
        match = FIELD.match(line)
        if match:
            key = key_for(match.group(1))
            value = match.group(2).strip(' `')
            if value and not value.upper().startswith('TODO'):
                target.setdefault(key, []).append(value)
    return fields, runs


def git(root, *args):
    try:
        result = subprocess.run(['git', '--no-optional-locks', '-c', 'core.fsmonitor=false',
                                 '-C', str(root), *args], capture_output=True, timeout=15)
    except (OSError, subprocess.TimeoutExpired):
        return None
    return result.stdout if result.returncode == 0 else None


def commit(root, value):
    if not re.fullmatch('[a-fA-F0-9]{7,64}', value):
        return None
    return git(root, 'rev-parse', '--verify', value + '^{commit}')


def one(fields, key):
    values = fields.get(key, [])
    return values[0] if len(values) == 1 else ''


def check_evidence(audit, path, fields, runs):
    audit.summary.append(f'runs={len(runs)}')
    if not runs:
        if one(fields, 'verification'):
            audit.summary.append('verification=brief')
        elif fields.get('tests/build performed') or not fields:
            audit.report(path, 'legacy relay; verify results manually')
        else:
            audit.report(path, 'missing verification', error=True)
    for index, run in enumerate(runs, 1):
        prefix = f'run {index}: '
        status = one(run, 'status').upper()
        if status not in ('PASSED', 'PARTIAL', 'FAILED', 'NOT_RUN'):
            audit.report(path, prefix + 'missing or invalid status', error=True)
        elif status != 'PASSED':
            audit.report(path, prefix + status)
            if not run.get('limitations'):
                audit.report(path, prefix + 'missing limitations', error=True)
        if status != 'NOT_RUN':
            for key in ('scope', 'environment', 'result'):
                if not run.get(key):
                    audit.report(path, prefix + 'missing ' + key, error=True)
            if not any(run.get(key) for key in ('method', 'command', 'evidence')):
                audit.report(path, prefix + 'missing verification method or evidence', error=True)
        result = ' '.join(run.get('result', []))
        if status == 'PASSED' and re.search(
                r'(?<!\d)[1-9]\d*\s*(?:failed|failures?|errors?|skipped|失败|跳过)|'
                r'(?:failed|failures?|errors?|skipped|失败|跳过)\s*[:=：]\s*[1-9]', result, re.I):
            audit.report(path, prefix + 'PASSED conflicts with counts', error=True)
        for value in run.get('revision', []):
            if not commit(audit.root, value):
                audit.report(path, prefix + 'unverified commit', error=True)
        for value in run.get('evidence', []):
            name = Path(value)
            file = audit.root / name
            try:
                valid = (not name.is_absolute() and '..' not in name.parts and audit.local(file)
                         and file.is_file() and file.stat().st_size > 0)
            except (OSError, ValueError):
                valid = False
            if not valid:
                audit.report(path, prefix + 'missing, empty or nonlocal evidence', error=True)


def main(extra=None):
    parser = argparse.ArgumentParser(description=extra.__doc__ if extra else __doc__)
    parser.add_argument('project_root', type=Path)
    parser.add_argument('--strict', action='store_true', help='also fail on review warnings')
    args = parser.parse_args()
    root = args.project_root.expanduser().resolve()
    if not root.is_dir():
        parser.error('project root must be a directory')
    audit = Audit(root)
    path = root / RELAY
    text = audit.read(path)
    if text is not None:
        if not text.strip():
            audit.report(path, 'empty relay', error=True)
        fields, runs = parse(text)
        check_evidence(audit, path, fields, runs)
        if extra:
            extra(audit, path, fields)
    print(*audit.summary, f'errors={audit.errors}', f'review={audit.warnings}')
    return int(bool(audit.errors or (args.strict and audit.warnings)))


if __name__ == '__main__':
    raise SystemExit(main())
