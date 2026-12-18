#!/usr/bin/env python3
"""Read-only checks for active project memory and optional local Markdown links."""
from __future__ import annotations

import argparse
import os
import re
from pathlib import Path
from urllib.parse import unquote


HISTORY = re.compile(
    r"^(?:prior checkpoint|histor(?:y|ical)\b|previous (?:release|handoff)|"
    r"changelog\b|archive[d]?\b|历史|归档|上一轮|旧版|过往|变更日志)", re.I
)
LINK = re.compile(r"\]\((?:<([^>\n]+)>|([^\s()]+))(?:\s+\"[^\"]*\")?\)")
HEADING = re.compile(r"^ {0,3}(#{1,6})\s+(.+?)\s*#*\s*$")


def positive(value):
    number = int(value)
    if number < 1:
        raise argparse.ArgumentTypeError("must be positive")
    return number


def visible_lines(text):
    fence = ""
    for number, line in enumerate(text.splitlines(), 1):
        if fence:
            if line.strip().startswith(fence) and not line.strip().strip(fence[0]):
                fence = ""
            continue
        marker = re.match(r"^ {0,3}(`{3,}|~{3,})", line)
        if marker:
            fence = marker.group(1)
            continue
        yield number, line


def headings(text):
    seen = set()
    for number, line in visible_lines(text):
        for anchor in re.findall(r"""<a\s+(?:id|name)=["']([^"']+)["']""", line, re.I):
            yield number, 0, "", anchor
        match = HEADING.match(line)
        if match:
            title = match.group(2).strip()
            label = re.sub(r"\[([^]]+)\]\([^)]+\)", r"\1", title)
            base = re.sub(r"[^\w -]", "", label.lower()).replace(" ", "-")
            anchor = base
            suffix = 0
            while anchor in seen:
                suffix += 1
                anchor = f"{base}-{suffix}"
            seen.add(anchor)
            yield number, len(match.group(1)), title, anchor


def markdown_files(root):
    for path in sorted(root.glob("*.md")):
        if not path.name.startswith(".") and not path.is_symlink() and path.is_file():
            yield path
    for name in ("docs", "handoff"):
        folder = root / name
        if folder.is_symlink() or not folder.is_dir():
            continue
        for directory, children, files in os.walk(folder):
            children[:] = sorted(child for child in children if not child.startswith(".")
                                 and not (Path(directory) / child).is_symlink())
            for filename in sorted(files):
                path = Path(directory) / filename
                if filename.endswith(".md") and not filename.startswith(".") and not path.is_symlink() and path.is_file():
                    yield path


class Audit:
    def __init__(self, root):
        self.root = root
        self.warnings = self.errors = self.links = 0
        self.anchors = {}
        self.summary = []

    def report(self, path, issue, *, error=False):
        self.errors += int(error)
        self.warnings += int(not error)
        if self.warnings + self.errors <= 10:
            label = "ERROR" if error else "REVIEW"
            print(f"{label} {str(path.relative_to(self.root))!r:.120} {issue}")

    def local(self, path):
        if not path.is_relative_to(self.root):
            return False
        current = self.root
        for part in path.relative_to(self.root).parts:
            current = current / part
            if current.is_symlink():
                return False
        return True

    def read(self, path):
        try:
            if self.local(path) and path.is_file():
                return path.read_text(encoding="utf-8-sig")
        except (OSError, UnicodeError):
            pass
        self.report(path, "missing, linked or unreadable document", error=True)
        return None

    def active(self, relative, characters, lines):
        path = self.root / relative
        text = self.read(path)
        if text is None:
            return
        count = len(text.splitlines())
        self.summary.append(f"{path.stem}={len(text)}c/{count}L")
        if not text.strip():
            self.report(path, "empty document", error=True)
        if len(text) > characters or count > lines:
            self.report(path, f"above {characters} characters or {lines} lines")
        titles = 0
        for number, level, title, _ in headings(text):
            if level == 1:
                titles += 1
                if titles == 2:
                    self.report(path, f"multiple top-level titles at line {number}")
            if level and HISTORY.match(title):
                self.report(path, f"possible archived section at line {number}")

    def check_links(self):
        for source in markdown_files(self.root):
            text = self.read(source)
            if text is None:
                continue
            for number, line in visible_lines(text):
                for match in LINK.finditer(re.sub(r"(`+).+?\1", "", line)):
                    link = match.group(1) or match.group(2)
                    if re.match(r"^(?:[a-zA-Z][\w+.-]*:|/)", link):
                        continue
                    location, _, fragment = link.partition("#")
                    name = unquote(location.split("?", 1)[0])
                    self.links += 1
                    if "\0" in name:
                        self.report(source, f"invalid local link, line {number}", error=True)
                        continue
                    target = Path(os.path.abspath(source.parent / name)) if name else source
                    if not self.local(target):
                        self.report(source, f"outside root or symlink, line {number}")
                    elif any(part.startswith(".") for part in target.relative_to(self.root).parts):
                        continue
                    elif not target.exists():
                        self.report(source, f"missing link target, line {number}", error=True)
                    elif fragment and target.suffix.lower() == ".md" and target.is_file():
                        if target not in self.anchors:
                            content = self.read(target) or ""
                            self.anchors[target] = {item[3] for item in headings(content)}
                        if unquote(fragment) not in self.anchors[target]:
                            self.report(source, f"check anchor, line {number}")
        self.summary.append(f"links={self.links}")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.ArgumentDefaultsHelpFormatter)
    parser.add_argument("project_root", type=Path)
    parser.add_argument("--profile", choices=["minimal", "standard", "server", "client-server"],
                        help="also check the selected scaffold's file inventory")
    parser.add_argument("--links", action="store_true", help="check local inline Markdown links")
    parser.add_argument("--roadmap", action="store_true", help="review roadmap on phase changes")
    parser.add_argument("--strict", action="store_true", help="fail on advisory warnings too")
    for name, characters, lines in [("state", 6000, 100), ("handoff", 3000, 60), ("roadmap", 8000, 120)]:
        parser.add_argument(f"--{name}-chars", type=positive, default=characters, help="character review threshold")
        parser.add_argument(f"--{name}-lines", type=positive, default=lines, help="line review threshold")
    args = parser.parse_args()
    root = args.project_root.expanduser().resolve()
    if not root.is_dir():
        parser.error("project root must be an existing directory")
    audit = Audit(root)
    audit.active("docs/CURRENT_STATE.md", args.state_chars, args.state_lines)
    audit.active("handoff/CURRENT_HANDOFF.md", args.handoff_chars, args.handoff_lines)
    if args.roadmap:
        audit.active("docs/ROADMAP.md", args.roadmap_chars, args.roadmap_lines)
    if args.profile:
        import sys
        sys.dont_write_bytecode = True
        from bootstrap_project import files_for_profile
        files = files_for_profile(args.profile)
        for relative in files:
            path = root / relative
            if not audit.local(path) or not path.is_file():
                audit.report(path, "missing or linked profile file", error=True)
        audit.summary.append(f"profile={args.profile}/{len(files)}")
    if args.links:
        audit.check_links()
    print(*audit.summary, f"errors={audit.errors}", f"review={audit.warnings}")
    return int(bool(audit.errors or (args.strict and audit.warnings)))


if __name__ == "__main__":
    raise SystemExit(main())
