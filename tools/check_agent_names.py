#!/usr/bin/env python3
"""check_agent_names.py (v3) - fails on internal agent (desk) names anywhere in the public repo.
Python 3.11+, standard library only.

The names are stored hashed in tools/agent_names.sha256 (one line per name:
<class>:<length>:<sha256 of the exact capitalized name>), so this public repo never spells
them out. Two classes:
  S  distinctive name: any capitalized whole-word use is a finding.
  C  name that is also an ordinary English word: a finding only in agent context:
       "<Name>:"  "<Name> -"/"<Name> —"/"<Name> –"  "@<Name>"  "<Name> ("  "(<Name>)"
       "<Name>'s"  "<Name> desk|agent|check|says|owns|signs|..."  or next to another agent
       name (joined by a comma, slash, arrow, "and", "or", "to", "then").
Matching is case-sensitive on whole words, so "write a prompt" or "see notes" pass.
Rule ids of the form NEW-<name>-<n> are findings when <name> is any agent name (any case).
File paths are checked too (S names, and NEW-<name>- ids).
Exempt: files under tools/tests/ and tools/fixtures/ (test fixtures), and the exact files
in EXEMPT_FILES. Prints file, line, column and rule; never the matched name.

Usage:  python3 -B tools/check_agent_names.py [--root DIR] [--list-hits]
        python3 -B tools/check_agent_names.py --hash NAME --cls S|C   (print the line to add)
Exit 0 = PASS, 1 = FAIL, 2 = ERROR. Writes nothing.
"""
import argparse
import hashlib
import re
import sys
from pathlib import Path

NAMES_FILE = "tools/agent_names.sha256"
EXEMPT_PREFIXES = ("tools/tests/", "tools/fixtures/")
# Exact files exempt from this check: the current-only check spells two old names in its
# own pattern on purpose (its job is to keep them out of every other file).
EXEMPT_FILES = {"tools/check_current_only.py"}
SKIP_TOP = {".git"}
# Real binaries are recognised by extension AND magic bytes; a text file renamed .png is scanned.
MAGIC = {".png": (b"\x89PNG",), ".jpg": (b"\xff\xd8\xff",), ".jpeg": (b"\xff\xd8\xff",), ".gif": (b"GIF87a", b"GIF89a"),
         ".webp": (b"RIFF",), ".ico": (b"\x00\x00\x01\x00",), ".pdf": (b"%PDF-",), ".zip": (b"PK\x03\x04", b"PK\x05\x06"),
         ".woff": (b"wOFF",), ".woff2": (b"wOF2",)}
# Zero-width characters are removed before matching, so they cannot split a name.
ZERO_WIDTH = re.compile("[\u200b\u200c\u200d\u2060\ufeff]")


def is_real_binary(path, data):
    sigs = MAGIC.get(path.suffix.lower())
    if not sigs or not data.startswith(sigs):
        return False
    return path.suffix.lower() != ".webp" or data[8:12] == b"WEBP"
TEXT_EXT_SKIP = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico", ".pdf", ".zip", ".woff", ".woff2"}
WORD = re.compile(r"(?<![A-Za-z0-9_])[A-Z][a-z]+(?![A-Za-z0-9_])")
RULE_ID = re.compile(r"NEW-([A-Za-z]+)-")
AFTER_CTX = re.compile(r"^(?::|\s*[\u2014\u2013]|\s+-\s|\s*\(|['\u2019]s\b|\)|\s+(?:desk|desks|agent|agents|check|checks|says|said|owns|owned|signs|signed|ruled|rules|relays|relayed|writes|wrote|decided|decides|confirmed|confirms|asked|flagged|approved|reports|builds)\b)")
GAP_JOIN = re.compile(r"^\s*(?:,|/|\u2192|->|&|\+|and|or|to|then)?\s*$")


def h(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def load(root):
    p = root / NAMES_FILE
    if not p.is_file():
        return None
    out = {}
    for ln in p.read_text(encoding="utf-8").splitlines():
        ln = ln.strip()
        if not ln or ln.startswith("#"):
            continue
        cls, n, dig = ln.split(":")
        out[(int(n), dig)] = cls
    return out


def cls_of(names, word):
    return names.get((len(word), h(word)))


def decode(b):
    for bom, enc in ((b"\xef\xbb\xbf", "utf-8-sig"), (b"\xff\xfe", "utf-16"), (b"\xfe\xff", "utf-16")):
        if b.startswith(bom):
            return b.decode(enc, "replace")
    if b"\x00" in b:
        return None
    try:
        return b.decode("utf-8")
    except UnicodeDecodeError:
        return None


def scan_line(names, line):
    """Return [(col, rule)] for one line."""
    toks = [(m.start(), m.end(), m.group(0), cls_of(names, m.group(0))) for m in WORD.finditer(line)]
    agents = [t for t in toks if t[3]]
    hits = []
    for i, (s, e, w, c) in enumerate(agents):
        if c == "S":
            hits.append((s + 1, "agent-name"))
            continue
        before, after = line[:s], line[e:]
        ctx = bool(AFTER_CTX.match(after)) or before.endswith("@") or (before.endswith("(") and after.startswith(")"))
        if not ctx:
            for j in (i - 1, i + 1):
                if 0 <= j < len(agents):
                    a, b = (agents[j], agents[i]) if j < i else (agents[i], agents[j])
                    if GAP_JOIN.match(line[a[1]:b[0]]):
                        ctx = True
        if ctx:
            hits.append((s + 1, "agent-name-in-context"))
    for m in RULE_ID.finditer(line):
        if cls_of(names, m.group(1).capitalize()):
            hits.append((m.start() + 1, "agent-name-in-rule-id"))
    return hits


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--list-hits", action="store_true", help="also print the line text (local use only)")
    ap.add_argument("--hash")
    ap.add_argument("--cls", choices=["S", "C"], default="S")
    a = ap.parse_args()
    if a.hash:
        print("%s:%d:%s" % (a.cls, len(a.hash), h(a.hash)))
        return 0
    root = Path(a.root).resolve()
    names = load(root)
    if not names:
        print("ERROR  %s missing or empty" % NAMES_FILE)
        return 2
    findings, n = [], 0
    for p in sorted(root.rglob("*")):
        if not p.is_file():
            continue
        rel = p.relative_to(root).as_posix()
        if rel.split("/")[0] in SKIP_TOP or rel.startswith(EXEMPT_PREFIXES) or rel in EXEMPT_FILES:
            continue
        for seg in re.split(r"[/._\- ]", rel):
            if WORD.fullmatch(seg) and cls_of(names, seg) == "S":
                findings.append((rel, "-", "-", "agent-name-in-path", ""))
        if RULE_ID.search(rel) and cls_of(names, RULE_ID.search(rel).group(1).capitalize()):
            findings.append((rel, "-", "-", "agent-name-in-path", ""))
        data = p.read_bytes()
        if p.suffix.lower() in TEXT_EXT_SKIP:
            if is_real_binary(p, data):
                continue
            findings.append((rel, "-", "-", "binary-extension-mismatch", ""))
        text = decode(data)
        if text is None:
            continue
        text = ZERO_WIDTH.sub("", text)
        n += 1
        for i, line in enumerate(text.splitlines(), 1):
            for col, rule in scan_line(names, line):
                findings.append((rel, i, col, rule, line))
    for rel, i, col, rule, line in findings:
        print("FOUND %s:%s:%s  %s" % (rel, i, col, rule) + (("  | " + line.strip()) if a.list_hits and line else ""))
    if findings:
        print("AGENT-NAMES FAIL  %d finding(s) in %d text file(s)" % (len(findings), n))
        return 1
    print("AGENT-NAMES PASS  %d text file(s) scanned" % n)
    return 0


if __name__ == "__main__":
    sys.exit(main())
