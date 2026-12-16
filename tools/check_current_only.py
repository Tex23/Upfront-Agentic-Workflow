#!/usr/bin/env python3
"""check_current_only.py (v3) - the public repo describes only how the work is done now.
Python 3.11+, standard library only.

Rules (each line of each text file, and file paths):
  old-tool          n8n (any case)
  seat-name         the internal seat names, case-sensitive whole words (lowercase generic
                    words such as "prompt", "notes" or "frame" pass)
  old-practice      parked, superseded, supersede, deprecated, retired, amends, older,
                    "old General" (any case, whole words; "supersedes" passes)
  old-version       _v<digit> and V<digit> references
  draft-status      "(draft)", "Draft", "coming from", "pending owner numbering"
  dated-decision    "owner decision <M>/<D>" (the undated "owner decision" passes)
  handoff-note      "Original wording from the handoff", "Character count:"
  placeholder-note  "generic placeholders", "once those land"
  changelog-multiple-releases  CHANGELOG.md with more than one "## " release heading
ALLOW holds narrow exceptions: exact file, rule and exact matched text.
Exempt: tools/tests/, tools/fixtures/ and this file (its own patterns).
Usage:  python3 -B tools/check_current_only.py [--root DIR] [--list-hits]
Exit 0 = PASS, 1 = FAIL, 2 = ERROR. Writes nothing.
"""
import argparse
import re
import sys
from pathlib import Path

SELF = "tools/check_current_only.py"
EXEMPT_PREFIXES = ("tools/tests/", "tools/fixtures/")
SKIP_TOP = {".git"}
BINARY_EXT = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico", ".pdf", ".zip", ".woff", ".woff2"}
SEATS = "Shape|Research|Prompt|Notes|Reel|Meter|Gauge|Weight|Bench|Frame|Lander|Bay|Helm|Anvil"
RULES = [
    ("old-tool", re.compile(r"(?i)\bn8n\b")),
    ("seat-name", re.compile(r"\b(?:%s)\b" % SEATS)),
    ("old-practice", re.compile(r"(?i)\b(?:parked|superseded|supersede|deprecated|retired|amends|older|old General)\b")),
    ("old-version", re.compile(r"_v[0-9]|\bV[0-9]\b")),
    ("draft-status", re.compile(r"\(draft\)|\bDraft\b|(?i:\bcoming from\b)|(?i:pending owner numbering)")),
    ("dated-decision", re.compile(r"(?i)owner decision \d+/\d+")),
    ("handoff-note", re.compile(r"Original wording from the handoff|Character count:")),
    ("placeholder-note", re.compile(r"(?i)generic placeholders|once those land")),
]
# Narrow exceptions: (exact file, rule, exact matched text). None are needed now.
ALLOW = set()
RELEASE_HEADING = re.compile(r"^## ")


def scan(rel, line):
    out = []
    for rule, rx in RULES:
        for m in rx.finditer(line):
            if (rel, rule, m.group(0)) not in ALLOW:
                out.append(rule)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--list-hits", action="store_true", help="also print the line text (local use only)")
    a = ap.parse_args()
    root = Path(a.root).resolve()
    if not root.is_dir():
        print("ERROR  no such folder")
        return 2
    findings, n = [], 0
    for p in sorted(root.rglob("*")):
        if not p.is_file():
            continue
        rel = p.relative_to(root).as_posix()
        if rel.split("/")[0] in SKIP_TOP or rel.startswith(EXEMPT_PREFIXES) or rel == SELF:
            continue
        for rule in scan(rel, rel):
            findings.append((rel, "-", rule + "-in-path", ""))
        if p.suffix.lower() in BINARY_EXT:
            continue
        b = p.read_bytes()
        try:
            text = b.decode("utf-16") if b.startswith((b"\xff\xfe", b"\xfe\xff")) else b.decode("utf-8-sig")
        except UnicodeDecodeError:
            continue
        text = re.sub("[\u200b\u200c\u200d\u2060\ufeff]", "", text)
        n += 1
        lines = text.splitlines()
        for i, line in enumerate(lines, 1):
            for rule in dict.fromkeys(scan(rel, line)):
                findings.append((rel, i, rule, line))
        if rel == "CHANGELOG.md":
            heads = [i for i, ln in enumerate(lines, 1) if RELEASE_HEADING.match(ln)]
            if len(heads) > 1:
                findings.append((rel, heads[1], "changelog-multiple-releases", lines[heads[1] - 1]))
    for rel, i, rule, line in findings:
        print("FOUND %s:%s  %s" % (rel, i, rule) + (("  | " + line.strip()) if a.list_hits and line else ""))
    if findings:
        print("CURRENT-ONLY FAIL  %d finding(s) in %d text file(s)" % (len(findings), n))
        return 1
    print("CURRENT-ONLY PASS  %d text file(s) scanned" % n)
    return 0


if __name__ == "__main__":
    sys.exit(main())

