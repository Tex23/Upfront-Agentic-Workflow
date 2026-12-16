#!/usr/bin/env python3
"""check_links.py (v2) - Markdown link check. Python 3.11+, standard library only.

Checks that every relative link and image in the Markdown files resolves to a file or
folder in the repo, and that every #anchor matches a heading (GitHub's slug rules) or an
explicit id/name in the target file. http(s) links are skipped unless --external is
given, so CI stays offline and deterministic. mailto: and tel: links are always skipped. Placeholder anchors listed in PLACEHOLDER_ANCHORS
(an exact anchor, only in files under the listed folder) are skipped and counted.

Usage:  python3 -B tools/check_links.py [--root DIR] [--all] [--external]
  --root DIR    repository root (default: the folder above tools/)
  --all         check every .md file in the repo, not only the INCLUDE list below
  --external    also request each http(s) link (HEAD, 10 s timeout); off by default
Exit 0 = PASS, 1 = FAIL (one or more broken links), 2 = ERROR (nothing was checked).
Writes nothing.
"""
import argparse
import re
import sys
import urllib.parse
import urllib.request
from pathlib import Path

# ======================= CONFIG (filled for this repo) =======================
# Public repo: every Markdown file ('*' stays in one folder, '**' spans folders).
INCLUDE = ["**"]
SKIP_TOP = {".git"}
# Placeholder anchors: (path glob, exact link). In prompt templates "#source-n" is a
# placeholder the prompt builder fills per page, not a real anchor.
PLACEHOLDER_ANCHORS = [("prompts/**", "#source-n")]
# =============================================================================

FENCE = re.compile(r"^\s*(\x60{3,}|~{3,})")
INLINE_CODE = re.compile(r"(\x60+)(?:(?!\1).)+?\1")
INLINE_LINK = re.compile(r"!?\[(?:[^\[\]]|\[[^\[\]]*\])*\]\(\s*(<[^>]*>|[^)\s]+)(?:\s+(?:\"[^\"]*\"|'[^']*'|\([^)]*\)))?\s*\)")
REF_DEF = re.compile(r"^\s{0,3}\[[^\]]+\]:\s*(<[^>]*>|\S+)")
HTML_ATTR = re.compile(r"<(?:a|img|source)\b[^>]*?\b(?:href|src)\s*=\s*[\"']([^\"']+)[\"']", re.I)
HTML_ID = re.compile(r"\b(?:id|name)\s*=\s*[\"']([^\"']+)[\"']", re.I)
HEADING = re.compile(r"^\s{0,3}(#{1,6})\s+(.*?)\s*#*\s*$")


def slugify(text):
    """GitHub heading anchor: lower case, drop punctuation, spaces to hyphens."""
    text = re.sub(r"<[^>]+>", "", text)
    text = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = text.replace("\x60", "").strip().lower()
    text = re.sub(r"[^\w\- ]", "", text, flags=re.UNICODE)
    return text.replace(" ", "-")


def glob_match(path, pattern):
    """'*' stays inside one folder, '**' spans folders."""
    rx = ""
    i = 0
    while i < len(pattern):
        if pattern.startswith("**", i):
            rx += ".*"
            i += 2
        elif pattern[i] == "*":
            rx += "[^/]*"
            i += 1
        elif pattern[i] == "?":
            rx += "[^/]"
            i += 1
        else:
            rx += re.escape(pattern[i])
            i += 1
    return re.fullmatch(rx, path) is not None


_anchor_cache = {}


def anchors_of(path):
    if path in _anchor_cache:
        return _anchor_cache[path]
    found, counts, in_fence = set(), {}, False
    try:
        lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    except OSError:
        lines = []
    for ln in lines:
        if FENCE.match(ln):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        found.update(HTML_ID.findall(ln))
        m = HEADING.match(ln)
        if m:
            base = slugify(m.group(2))
            n = counts.get(base, 0)
            counts[base] = n + 1
            found.add(base if n == 0 else "%s-%d" % (base, n))
    _anchor_cache[path] = found
    return found


def md_files(root, check_all):
    out = []
    for p in sorted(root.rglob("*.md")):
        rel = p.relative_to(root).as_posix()
        if rel.split("/")[0] in SKIP_TOP:
            continue
        if check_all or any(glob_match(rel, g) for g in INCLUDE):
            out.append(p)
    return out


def links_in(text):
    in_fence = False
    for no, ln in enumerate(text.splitlines(), 1):
        if FENCE.match(ln):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        clean = INLINE_CODE.sub("", ln)
        for m in INLINE_LINK.finditer(clean):
            yield no, m.group(1)
        m = REF_DEF.match(clean)
        if m:
            yield no, m.group(1)
        for m in HTML_ATTR.finditer(clean):
            yield no, m.group(1)


def check_external(url):
    req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": "check_links"})
    try:
        with urllib.request.urlopen(req, timeout=10) as r:
            return r.status < 400
    except Exception:
        return False


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--root", default=str(Path(__file__).resolve().parent.parent))
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--external", action="store_true")
    a = ap.parse_args()
    root = Path(a.root).resolve()
    if not root.is_dir():
        print("LINKS ERROR  root is not a folder: %s" % root)
        return 2
    files = md_files(root, a.all)
    findings, n_links, n_skipped, n_placeholder = [], 0, 0, 0
    for f in files:
        rel = f.relative_to(root).as_posix()
        for no, target in links_in(f.read_text(encoding="utf-8", errors="replace")):
            target = target.strip("<>").strip()
            if any(glob_match(rel, g) and target == t for g, t in PLACEHOLDER_ANCHORS):
                n_placeholder += 1
                continue
            if not target:
                findings.append((rel, no, target, "empty-link"))
                continue
            scheme = urllib.parse.urlsplit(target).scheme.lower()
            if scheme in ("http", "https"):
                n_skipped += 1
                if a.external:
                    n_links += 1
                    if not check_external(target):
                        findings.append((rel, no, target, "external-unreachable"))
                continue
            if scheme or target.startswith("//"):
                n_skipped += 1          # mailto:, tel:, data: and other schemes
                continue
            n_links += 1
            path_part, _, frag = target.partition("#")
            path_part = urllib.parse.unquote(path_part.split("?", 1)[0])
            if path_part:
                if path_part.startswith("/"):
                    dest = (root / path_part.lstrip("/")).resolve()
                else:
                    dest = (f.parent / path_part).resolve()
                try:
                    dest.relative_to(root)
                except ValueError:
                    findings.append((rel, no, target, "points-outside-repo"))
                    continue
                if not dest.exists():
                    findings.append((rel, no, target, "missing-target"))
                    continue
            else:
                dest = f
            if frag and dest.is_file() and dest.suffix.lower() == ".md":
                if urllib.parse.unquote(frag).lower() not in {x.lower() for x in anchors_of(dest)}:
                    findings.append((rel, no, target, "missing-anchor"))
    for rel, no, target, rule in findings:
        print("FOUND %s:%d  %s  %s" % (rel, no, rule, target))
    if findings:
        print("LINKS FAIL  %d broken link(s) in %d Markdown file(s); %d placeholder anchor(s) skipped" % (len(findings), len(files), n_placeholder))
        return 1
    print("LINKS PASS  %d link(s) checked in %d Markdown file(s); %d external/other skipped; %d placeholder anchor(s) skipped" % (n_links, len(files), n_skipped, n_placeholder))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except SystemExit:
        raise
    except Exception as e:
        print("LINKS ERROR  %s: %s. Nothing was checked." % (e.__class__.__name__, e))
        sys.exit(2)
