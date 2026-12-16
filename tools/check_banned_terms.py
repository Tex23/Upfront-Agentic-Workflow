#!/usr/bin/env python3
"""check_banned_terms.py (v3) - client-neutral content check for the public repo.
Python 3.11+, standard library only.

Fails on any of these in any text file of the repo:
  banned-term    a private name or handle (the list is stored hashed in
                 tools/banned_terms.sha256, so this public repo never spells them out)
  phone          a North American phone number pattern
  email          an e-mail address pattern
  internal-path  a private machine path (Linux work or home folders, Windows drive paths)
  uuid           a 36-character id (agent or record ids)
  unscannable-binary  a file that cannot be read as text (NUL bytes or not valid UTF-8,
                 and no UTF-16 BOM), unless its extension is in BINARY_EXT or its exact
                 path is in BINARY_PATHS. A UTF-16 file with a BOM is decoded and scanned.
File paths are checked for banned terms too (banned-term-in-path).
One exception, by design: the repo's own clone URL (see SELF_URL) is allowed in README.md
only. The same URL anywhere else is still a finding.
Every file is scanned, this one included. A narrow ALLOWLIST (one exact file, one rule and
one exact matched string per entry) lets the check's own pattern strings stand in the one
file that defines them; nothing else is exempt. Prints file, line, column and rule; never
the matched text.

Usage:  python3 -B tools/check_banned_terms.py [--root DIR]
        python3 -B tools/check_banned_terms.py --hash WORD   (print the line to add for WORD)
Exit 0 = PASS, 1 = FAIL (one or more findings), 2 = ERROR (nothing was checked).
Writes nothing.
"""
import argparse
import hashlib
import re
import sys
from pathlib import Path

# ======================= CONFIG =======================
TERMS_FILE = "tools/banned_terms.sha256"
# Narrow allowlist: (exact repo-relative file, rule, exact matched text). A finding is
# dropped only when all three match. No globs, no folders, no whole-file exemptions.
ALLOWLIST = {
    ("tools/check_banned_terms.py", "banned-term", "Tex23"),          # SELF_URL pattern below
    ("tools/check_banned_terms.py", "internal-path", "/workspace"),   # internal-path pattern below
    ("tools/check_banned_terms.py", "internal-path", "/home/"),       # internal-path pattern below
}
SKIP_TOP = {".git"}
# Real binaries that are not scanned: an exact extension list, plus exact repo-relative paths.
BINARY_EXT = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico", ".pdf", ".zip", ".woff", ".woff2"}
BINARY_PATHS = set()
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
MAX_BYTES = 5 * 1024 * 1024
# The single allowed mention: this repo's own clone URL, with or without https:// and .git,
# and only in README.md at the repo root.
SELF_URL_FILE = "README.md"
SELF_URL = re.compile(r"(?i)(?:https?://)?(?:www\.)?github\.com/Tex23/Upfront-Agentic-Workflow(?:\.git)?(?![\w.-]*\w)")
PATTERNS = [
    ("phone", re.compile(r"(?<!\d)(?:\+?1[ .-]?)?\(?\d{3}\)?[ .-]\d{3}[ .-]\d{4}(?!\d)")),
    ("email", re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")),
    ("internal-path", re.compile(r"/workspace\b|/home/|\b[CcDd]:\\")),
    ("uuid", re.compile(r"(?i)\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b")),
]
# ======================================================


def decode_text(data):
    """Text of a file, or None when it cannot be read as text.
    UTF-16 / UTF-32 with a BOM and UTF-8 (with or without BOM) are read; anything else
    with a NUL byte or invalid UTF-8 is unscannable."""
    for bom, codec in ((b"\xff\xfe\x00\x00", "utf-32"), (b"\x00\x00\xfe\xff", "utf-32"),
                       (b"\xff\xfe", "utf-16"), (b"\xfe\xff", "utf-16"), (b"\xef\xbb\xbf", "utf-8-sig")):
        if data.startswith(bom):
            try:
                return data.decode(codec)
            except UnicodeDecodeError:
                return None
    if b"\0" in data:
        return None
    try:
        return data.decode("utf-8")
    except UnicodeDecodeError:
        return None


def term_line(word):
    w = word.strip().lower()
    return "%d:%s" % (len(w), hashlib.sha256(w.encode("utf-8")).hexdigest())


def load_terms(root):
    p = root / TERMS_FILE
    if not p.is_file():
        raise FileNotFoundError("%s not found" % TERMS_FILE)
    by_len = {}
    for ln in p.read_text(encoding="utf-8").splitlines():
        ln = ln.split("#", 1)[0].strip()
        if not ln:
            continue
        n, _, h = ln.partition(":")
        by_len.setdefault(int(n), set()).add(h.strip().lower())
    if not by_len:
        raise ValueError("%s has no entries" % TERMS_FILE)
    return by_len


def term_hits(line, by_len):
    """Case-insensitive substring match against the hashed terms; yields (column, text)."""
    low = line.lower()
    for i, ch in enumerate(low):
        if not ch.isalnum():
            continue
        for n, hashes in by_len.items():
            chunk = low[i:i + n]
            if len(chunk) == n and hashlib.sha256(chunk.encode("utf-8")).hexdigest() in hashes:
                yield i + 1, line[i:i + n]
                break


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--root", default=str(Path(__file__).resolve().parent.parent))
    ap.add_argument("--hash", default=None)
    a = ap.parse_args()
    if a.hash:
        print(term_line(a.hash))
        return 0
    root = Path(a.root).resolve()
    if not root.is_dir():
        print("BANNED ERROR  root is not a folder: %s" % root)
        return 2
    by_len = load_terms(root)
    findings, n_files, allowed = [], 0, 0
    for f in sorted(root.rglob("*")):
        rel = f.relative_to(root).as_posix()
        if not f.is_file() or rel.split("/")[0] in SKIP_TOP:
            continue
        for col, hit in term_hits(rel, by_len):
            findings.append((rel, 0, col, "banned-term-in-path"))
        data = f.read_bytes()
        if rel in BINARY_PATHS or (f.suffix.lower() in BINARY_EXT and is_real_binary(f, data)):
            continue
        if f.suffix.lower() in BINARY_EXT:
            findings.append((rel, 0, 0, "binary-extension-mismatch"))
        if f.stat().st_size > MAX_BYTES:
            findings.append((rel, 0, 0, "too-large-to-scan"))
            continue
        text = decode_text(data)
        if text is None:
            findings.append((rel, 0, 0, "unscannable-binary"))
            continue
        text = ZERO_WIDTH.sub("", text)
        n_files += 1
        for no, line in enumerate(text.splitlines(), 1):
            if rel == SELF_URL_FILE:
                line = SELF_URL.sub(lambda m: " " * len(m.group(0)), line)
            for col, hit in term_hits(line, by_len):
                if (rel, "banned-term", hit) in ALLOWLIST:
                    allowed += 1
                    continue
                findings.append((rel, no, col, "banned-term"))
            for rule, rx in PATTERNS:
                for m in rx.finditer(line):
                    if (rel, rule, m.group(0)) in ALLOWLIST:
                        allowed += 1
                        continue
                    findings.append((rel, no, m.start() + 1, rule))
    for rel, no, col, rule in findings:
        print("FOUND %s:%s:%s  %s" % (rel, no or "-", col or "-", rule))
    if findings:
        print("BANNED FAIL  %d finding(s) in %d text file(s); %d allowlisted" % (len(findings), n_files, allowed))
        return 1
    print("BANNED PASS  %d text file(s) scanned; %d allowlisted" % (n_files, allowed))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except SystemExit:
        raise
    except Exception as e:
        print("BANNED ERROR  %s: %s. Nothing was checked." % (e.__class__.__name__, e))
        sys.exit(2)
