#!/usr/bin/env python3
"""check_structure.py (v7) - repository layout check, in two scopes. Python 3.11+, stdlib only.

STRICT scope (a finding fails CI): STRICT_SCOPE below. In this repo that is every path.
  - required strict files present; START-HERE.md has its "## Layout map" table and every
    strict top-level item has a row in it
  - no temp, draft, backup or _vN-named file outside the allowed folders; no earlier version
    beside a newer one
  - every client folder (CLIENTS_DIR/<name>/, folder name matched case-insensitively; only the
    exact names in SKIP_CLIENTS are skipped) has guides/<NAME>_MASTER_GUIDE.md, with the folder
    name upper-cased, of at least MIN_GUIDE_BYTES bytes and with at least one markdown heading of any level (a stub fails)
REPORT scope (never fails): everything else (legacy working tree). The same checks run, and
the findings are printed as WARN lines and written to a Markdown report (--report). An
existing report file is never overwritten: a numbered name (_2, _3 ...) is used instead.

Usage:  python3 -B tools/check_structure.py [--root DIR] [--paths-from FILE] [--report FILE]
  --root DIR         repository root (default: the folder above tools/)
  --paths-from FILE  check a path listing (one repo-relative path per line) instead of
                     walking --root (dry runs against a remote tree listing; the layout-map
                     table is not read in this mode)
  --report FILE      report file (default: legacy_structure_report.md in the current folder)
Exit 0 = PASS (strict scope clean; report warnings allowed), 1 = FAIL (strict finding),
2 = ERROR (nothing was checked). Writes only the report file.
"""
import argparse
import fnmatch
import re
import sys
from pathlib import Path, PurePosixPath

# ======================= CONFIG (filled for this repo) =======================
# Public repo. Paths are repo-relative with forward slashes; '*' stays in one folder, '**' spans.
REQUIRED = [
    "START-HERE.md", "CONTRIBUTING.md", "CHANGELOG.md", "README.md", "LICENSE",
    "docs/INDEX.md", "docs/PROJECT_BOARD_SETUP.md",
    "prompts/MASTER_BRIEF*.md", "prompts/CLAUDE_PAGE_PROMPT_TEMPLATE*.md",
    "prompts/STRUCTURE_BRIEF_TEMPLATE*.md", "prompts/PICTURE_BRIEF_TEMPLATE*.md",
    "prompts/CHECK_REVIEW_REQUEST_TEMPLATE*.md",
    ".github/workflows/checks.yml", ".github/ISSUE_TEMPLATE/lesson.yml",
    ".github/ISSUE_TEMPLATE/rule-change.yml", ".github/ISSUE_TEMPLATE/config.yml",
    "tools/README.md", "tools/leak_scan.py", "tools/scan_allowlist.txt",
    "tools/check_structure.py", "tools/check_links.py", "tools/check_banned_terms.py",
    "tools/banned_terms.sha256",
    "guides/CLIENT_MASTER_GUIDE_TEMPLATE.md", "guides/UPFRONT_GENERAL_MASTER_GUIDE.md",
]
CLIENTS_DIR = "clients"
# Folders that may hold temp, draft, backup and old-version files (globs on folder paths).
ALLOWED_FOLDERS = ["_archive", "archive", "*/archive", "draft", "*/draft", "drafts", "*/drafts"]
# Folders where a _vN name is allowed (an earlier version beside a newer one is still a finding).
VERSIONED_OK = ["prompts", "prompts/*", "guides", "guides/*"]
STRICT_SCOPE = ["**"]   # public repo: everything is strict (it has no legacy tree)
TEMP_PATTERNS = [            # checked on the file name, case-insensitive
    "*_draft*", "*-draft*", "*.tmp", "~*", "*~", ".DS_Store", "Thumbs.db", "desktop.ini",
    "*.swp", "*.orig", "*.bak", "*.bak[-_.]*", "*.pre-*", "*.live-bak*", "*.pyc", "*.pyo",
]
TEMP_FOLDERS = {"__pycache__"}  # any file under a folder with this name is a temp file
LAYOUT_MAP_HEADING = "## Layout map"
GUIDE_PATH = "guides/{NAME}_MASTER_GUIDE.md"   # {NAME} = client folder name, upper-cased
SKIP_CLIENTS = set()                          # exact folder names only; none in this repo
MIN_GUIDE_BYTES = 1024                        # a real guide is longer than this; an empty stub fails
SKIP_TOP = {".git"}
# =============================================================================

VERSION_RX = re.compile(r"^(?P<stem>.+?)_v(?P<num>\d+)(?P<suf>[a-z]?)(?P<ext>\.[^.]+)?$")
TICK = chr(96)


def glob_match(path, pattern):
    """'*' stays inside one folder, '**' spans folders."""
    rx, i = "", 0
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


def is_strict(path):
    return any(glob_match(path, g) for g in STRICT_SCOPE)


def in_folders(path, globs):
    """True when one of the path's folders matches a glob."""
    parts = PurePosixPath(path).parts
    return any(fnmatch.fnmatchcase("/".join(parts[:i]), g) for g in globs for i in range(1, len(parts)))


def list_paths(root, paths_from, skip):
    if paths_from:
        lines = Path(paths_from).read_text(encoding="utf-8").splitlines()
        return sorted({ln.strip().replace("\\", "/") for ln in lines if ln.strip()} - skip)
    out = []
    for p in root.rglob("*"):
        rel = p.relative_to(root).as_posix()
        if rel.split("/")[0] in SKIP_TOP or rel in skip:
            continue
        if p.is_file() or p.is_symlink():
            out.append(rel)
    return sorted(out)


def layout_map_entries(text):
    lines = text.splitlines()
    try:
        start = next(i for i, ln in enumerate(lines) if ln.strip() == LAYOUT_MAP_HEADING)
    except StopIteration:
        return None
    names, seen = [], False
    for ln in lines[start + 1:]:
        s = ln.strip()
        if s.startswith("#"):
            break
        if not s.startswith("|"):
            if seen:
                break
            continue
        seen = True
        cell = s.strip("|").split("|")[0].strip()
        if not cell or set(cell) <= set("-: ") or cell.lower() in ("item", "path", "file", "folder"):
            continue
        for part in cell.split(","):
            part = part.strip().lstrip("\u21b3").strip().strip("*").strip(TICK + " ").rstrip("/")
            if part:
                names.append(part)
    return names


def free_name(path):
    p = Path(path)
    if not p.exists():
        return p
    n = 2
    while True:
        cand = p.with_name("%s_%d%s" % (p.stem, n, p.suffix))
        if not cand.exists():
            return cand
        n += 1


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--root", default=str(Path(__file__).resolve().parent.parent))
    ap.add_argument("--paths-from", default=None)
    ap.add_argument("--report", default="legacy_structure_report.md")
    a = ap.parse_args()
    root = Path(a.root).resolve()
    if not a.paths_from and not root.is_dir():
        print("STRUCTURE ERROR  root is not a folder: %s" % root)
        return 2
    report = free_name(Path(a.report).resolve())
    skip = set()
    for cand in (report, Path(a.report).resolve()):
        try:
            skip.add(cand.relative_to(root).as_posix())
        except ValueError:
            pass
    paths = list_paths(root, a.paths_from, skip)
    pathset = set(paths)
    strict, legacy = [], []

    def add(path, rule, scope_path=None):
        (strict if is_strict(scope_path or path) else legacy).append((path, rule))

    # 1. required files (an entry may be a glob that needs at least one match)
    for req in REQUIRED:
        hit = any(glob_match(p, req) for p in paths) if any(c in req for c in "*?[") else req in pathset
        if not hit:
            add(req, "required-missing")

    # 2. layout map
    if a.paths_from:
        print("NOTE  --paths-from: file contents not read, so the layout-map table was not checked")
    elif "START-HERE.md" in pathset:
        entries = layout_map_entries((root / "START-HERE.md").read_text(encoding="utf-8", errors="replace"))
        if entries is None:
            add("START-HERE.md", "layout-map-missing (no '%s' heading)" % LAYOUT_MAP_HEADING)
        elif not entries:
            add("START-HERE.md", "layout-map-empty")
        else:
            tops = sorted({p.split("/")[0] for p in paths if not p.startswith(".") or p.startswith(".github/")})
            for top in tops:
                if not any(e == top or e.split("/")[0] == top for e in entries):
                    probe = top if "." in top and top in pathset else top + "/x"
                    add(top, "not-in-layout-map", probe)

    # 3. temp / draft / backup / versioned files outside the allowed folders
    for p in paths:
        if any(part in TEMP_FOLDERS for part in p.split("/")[:-1]):
            add(p, "temp-or-draft-file (inside a %s folder)" % "/".join(sorted(TEMP_FOLDERS)))
            continue
        if in_folders(p, ALLOWED_FOLDERS):
            continue
        base = p.rsplit("/", 1)[-1]
        for pat in TEMP_PATTERNS:
            if fnmatch.fnmatch(base.lower(), pat.lower()):
                add(p, "temp-or-draft-file (matches %s)" % pat)
                break
        else:
            if VERSION_RX.match(base) and not in_folders(p, VERSIONED_OK):
                add(p, "versioned-file (_vN name outside the allowed folders)")

    # 4. an earlier version beside a newer one
    groups = {}
    for p in paths:
        if in_folders(p, ALLOWED_FOLDERS):
            continue
        folder, _, base = p.rpartition("/")
        m = VERSION_RX.match(base)
        if m:
            key, ver = (folder, m.group("stem"), m.group("ext") or ""), (int(m.group("num")), m.group("suf") or "")
        else:
            stem, dot, ext = base.rpartition(".")
            key, ver = (folder, stem if dot else base, ("." + ext) if dot else ""), (1, "")
        groups.setdefault(key, []).append((ver, p))
    for members in groups.values():
        if len(members) > 1 and any(VERSION_RX.match(p.rsplit("/", 1)[-1]) for _, p in members):
            members.sort()
            newest = members[-1][1].rsplit("/", 1)[-1]
            for _, p in members[:-1]:
                add(p, "earlier-version (newer: %s)" % newest)

    # 5. every client folder has guides/<NAME>_MASTER_GUIDE.md (strict: it is a guides/ file)
    clients = sorted({(p.split("/")[0], p.split("/")[1]) for p in paths
                      if p.count("/") >= 2 and p.split("/")[0].lower() == CLIENTS_DIR.lower()})
    for top, name in clients:
        if name in SKIP_CLIENTS:
            print("SKIP  %s/%s/  listed in SKIP_CLIENTS, no guide needed" % (top, name))
            continue
        guide = GUIDE_PATH.replace("{NAME}", name.upper())
        if guide not in pathset:
            strict.append((guide, "client-master-guide-missing (for %s/%s/)" % (top, name)))
            continue
        gp = root / guide
        if not gp.is_file():
            print("NOTE  %s  listed, but not on disk here: size and heading not checked" % guide)
            continue
        body = gp.read_bytes()
        if len(body) < MIN_GUIDE_BYTES:
            strict.append((guide, "client-master-guide-too-small (%d bytes, minimum %d, for %s/%s/)" % (len(body), MIN_GUIDE_BYTES, top, name)))
        elif not re.search(rb"(?m)^#{1,6} ", body):
            strict.append((guide, "client-master-guide-no-heading (no markdown heading of any level, for %s/%s/)" % (top, name)))

    for path, rule in legacy:
        print("WARN  %s  %s" % (path, rule))
    for path, rule in strict:
        print("FOUND %s  %s" % (path, rule))
    counts = {}
    for _, rule in legacy:
        k = rule.split(" ")[0]
        counts[k] = counts.get(k, 0) + 1
    lines = ["# Legacy structure report", "",
             "Written by tools/check_structure.py. REPORT scope only: these findings never fail CI.",
             "Root: %s" % ("path listing " + Path(a.paths_from).name if a.paths_from else root.name),
             "Files checked: %d. Strict findings: %d. Report findings: %d." % (len(paths), len(strict), len(legacy)), ""]
    lines += ["| Rule | Count |", "|---|---|"] + ["| %s | %d |" % kv for kv in sorted(counts.items())] + [""]
    lines += ["| Path | Finding |", "|---|---|"] + ["| %s | %s |" % (p.replace("|", "\\|"), r.replace("|", "\\|")) for p, r in legacy]
    report.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("REPORT %s  %d report finding(s)" % (report, len(legacy)))
    if strict:
        print("STRUCTURE FAIL  %d strict finding(s), %d report warning(s), %d file(s)" % (len(strict), len(legacy), len(paths)))
        return 1
    print("STRUCTURE PASS  0 strict findings, %d report warning(s), %d file(s)" % (len(legacy), len(paths)))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except SystemExit:
        raise
    except Exception as e:
        print("STRUCTURE ERROR  %s: %s. Nothing was checked." % (e.__class__.__name__, e))
        sys.exit(2)
