"""leak_scan.py - secret, size and client-data scan (client-neutral copy for a public repo).
Python 3 standard library only. Run from the repo root.
Default: reads the STAGED content (what would be committed); run AFTER `git add -A`.
--tracked: reads every tracked file instead (for CI, where nothing is staged). Never prints a secret value:
it prints file, line number and rule name only.
Exit 0 = PASS (the commit may go ahead). Exit 1 = FAIL (do not commit).
Exit 2 = ERROR (a git command failed, so nothing was checked: do not commit).
Allow a reviewed false positive: put the text  secretscan:allow  on that line,
or add  path|md5  (forward slashes, md5 of the staged file) to tools/scan_allowlist.txt.
The exemption ends by itself when the file changes.
Client data: a csv/tsv/json/jsonl file with 3+ different emails, 3+ different phone numbers,
any SSN or any card number FAILS the scan. The same in md/txt/html/xml/yaml is a PII-WARN line only.
"""
import hashlib
import os
import re
import subprocess
import sys

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

WARN_BYTES = 50 * 1024 * 1024    # GitHub warns at 50 MB
BLOCK_BYTES = 95 * 1024 * 1024   # GitHub refuses at 100 MB

# ---- by file name (checked on the file name) ----
NAME_RULES = [
    ("env-file", re.compile(r"^\.env(\..*)?$|\.env$", re.I)),
    ("key-file", re.compile(r"\.(pem|key|pfx|p12|kdbx|ppk)$", re.I)),
    ("ssh-key", re.compile(r"^id_(rsa|ed25519|ecdsa|dsa)", re.I)),
    ("netrc", re.compile(r"^[._]netrc$", re.I)),
    ("secret-name", re.compile(r"(^|[-_ .])(secrets?|credentials?)\.[A-Za-z0-9]+$|^client[-_ ]?secrets?|app[-_ ]?password", re.I)),
    ("service-account", re.compile(r"service[-_ ]?account.*\.json$|-adminsdk-.*\.json$", re.I)),
    ("wp-config", re.compile(r"^wp-config.*\.php$", re.I)),
    ("browser-profile-file", re.compile(
        r"^(cookies|cookies-journal|login data|login data for account|local state|web data|cookies\.txt|cookies\.sqlite|key[34]\.db|logins\.json)$", re.I)),
    ("credentials-file", re.compile(r"^(credentials|\.htpasswd|\.pypirc|\.git-credentials|session\.json|storage_state\.json|token\.json|tokens\.json)$", re.I)),
    ("keystore", re.compile(r"\.(jks|keystore)$|^terraform\.(tfvars|tfstate)", re.I)),
    ("unscannable-type", re.compile(r"\.(xlsx|xls|docx|doc|pptx|pdf|zip|7z|rar|gz|tgz|iso|sqlite|db)$", re.I)),
]
# ---- by folder name (checked on every folder in the path) ----
DIR_RULES = [("browser-profile-folder", re.compile(r"^(user data|browser-cdp)$", re.I)),
             ("credential-folder", re.compile(r"^(\.aws|\.kube|\.ssh|\.gnupg)$", re.I))]

# ---- by content, one line at a time ----
LINE_RULES = [
    ("notion-token", re.compile(r"\bntn_[A-Za-z0-9]{30,}|\bsecret_[A-Za-z0-9]{40,}")),
    ("github-token", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{30,}|\bgithub_pat_[A-Za-z0-9_]{40,}")),
    ("api-key-sk", re.compile(r"\bsk-[A-Za-z0-9_-]{20,}")),
    ("xai-key", re.compile(r"\bxai-[A-Za-z0-9]{30,}")),
    ("google-key", re.compile(r"\bAIza[0-9A-Za-z_-]{35}")),
    ("google-oauth-secret", re.compile(r"\bGOCSPX-[A-Za-z0-9_-]{20,}")),
    ("aws-key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("stripe-key", re.compile(r"\b[sr]k_(live|test)_[A-Za-z0-9]{16,}")),
    ("slack-token", re.compile(r"\bxox[abprs]-[A-Za-z0-9-]{10,}")),
    ("slack-webhook", re.compile(r"hooks\.slack\.com/(services|workflows|triggers)/[A-Za-z0-9]+/[A-Za-z0-9]+/\w+")),
    ("sendgrid-key", re.compile(r"\bSG\.[A-Za-z0-9_-]{16,}\.[A-Za-z0-9_-]{16,}")),
    ("twilio-key", re.compile(r"\b(SK|AC)[0-9a-fA-F]{32}\b")),
    ("jwt", re.compile(r"\beyJ[A-Za-z0-9_-]{10,}\.eyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}")),
    ("private-key", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("service-account-json", re.compile(r"""["']type["']\s*:\s*["']service_account["']""")),
    ("url-password", re.compile(r"""\b[A-Za-z][A-Za-z0-9+.-]{1,20}://[^/\s:@"'<>,]+:[^/\s@"'<>,]+@""")),
    ("netrc-entry", re.compile(r"(?i)\bmachine\s+\S+\s+login\s+\S+\s+password\s+\S+")),
    ("basic-auth-header", re.compile(r"(?i)\bbasic\s+[A-Za-z0-9+/]{20,}={0,2}")),
    ("bearer-token", re.compile(r"(?i)\bbearer\s+[A-Za-z0-9._~+/=-]{20,}")),
    ("mailgun-key", re.compile(r"\bkey-[0-9a-f]{32}\b")),
    ("telegram-bot-token", re.compile(r"\b\d{8,10}:[A-Za-z0-9_-]{35}\b")),
    ("npm-token", re.compile(r"\bnpm_[A-Za-z0-9]{36}\b")),
    ("huggingface-token", re.compile(r"\bhf_[A-Za-z0-9]{30,}")),
    ("shopify-token", re.compile(r"\bshp(at|ca|pa|ss)_[0-9a-f]{32}\b")),
    ("stripe-webhook-secret", re.compile(r"\bwhsec_[A-Za-z0-9]{20,}")),
    ("slack-app-token", re.compile(r"\bxapp-\d-[A-Za-z0-9-]{10,}")),
    ("google-access-token", re.compile(r"\bya29\.[A-Za-z0-9_-]{30,}")),
    ("google-refresh-token", re.compile(r"(?<![A-Za-z0-9/])1//[A-Za-z0-9_-]{30,}")),
    ("empty-user-url-password", re.compile(r"""\b[A-Za-z][A-Za-z0-9+.-]{1,20}://:[^/\s@"'<>,]+@""")),
    ("curl-user-password", re.compile(r"(?i)\bcurl\b.*\s(-u|--user)\s+[^\s:]+:\S{4,}")),
    ("php-define-secret", re.compile(r"""(?i)define\(\s*['"][A-Z_]*(PASSWORD|KEY|SALT|SECRET)['"]\s*,\s*['"][^'"]{12,}""")),
]

# WordPress application password: six groups of four letters/digits (space, %20 or + between groups).
WP_GROUPS = re.compile(r"(?<![A-Za-z0-9])[A-Za-z0-9]{4}(?:(?: |%20|\+)[A-Za-z0-9]{4}){5}(?![A-Za-z0-9])")
WP_CONTEXT = re.compile(r"(?i)pass|wp[_-]?app|application|auth")

GENERIC = re.compile(
    r"""(?i)["']?(api[_-]?key|apikey|secret|token|passwd|password|pwd|client[_-]secret|access[_-]key)["']?"""
    r"""\s*[:=]\s*["']?([A-Za-z0-9_\-+/=.]{16,})["']?""")
PLACEHOLDER = re.compile(r"(?i)example|your|xxxx|placeholder|changeme|<|\{\{|\$\{|redacted|not in file")

# Client data (PII). FAIL in csv/tsv/json/jsonl, WARN in the other text types.
PII_FAIL_EXT = re.compile(r"\.(csv|tsv|json|jsonl)$", re.I)
PII_WARN_EXT = re.compile(r"\.(txt|md|html|htm|xml|yaml|yml)$", re.I)
TEXT_EXT = re.compile(r"\.(md|txt|json|jsonl|ps1|py|csv|tsv|html|htm|xml|yaml|yml|js|css|php|ini|cfg|toml)$", re.I)
# Every pattern below is linear on a long line: bounded repeats and look-behinds, no nested loops.
EMAIL = re.compile(r"(?<![A-Za-z0-9._%+-])[A-Za-z0-9._%+-]{1,64}@[A-Za-z0-9.-]{1,255}\.[A-Za-z]{2,}")
PHONE = re.compile(r"(?<!\d)(?:\+?1[ .-]?)?\(?\d{3}\)?[ .-]\d{3}[ .-]\d{4}(?!\d)")
SSN = re.compile(r"(?<!\d)\d{3}-\d{2}-\d{4}(?!\d)")
CARD = re.compile(r"(?<![\d/=_.-])[3-6]\d{3}(?:[ -]?\d{4}){2}[ -]?\d{1,7}(?![\d/=_-])")   # not inside a URL or id


def show(path):
    """File names can hold odd characters; keep each report on one line."""
    return re.sub(r"[\r\n]", "?", path)


def fail_git(args, r):
    print("SECRET-SCAN ERROR  git %s failed (exit %d). Nothing was checked." % (args[0], r.returncode))
    sys.exit(2)


def git(*args):
    try:
        r = subprocess.run(["git", *args], capture_output=True)
    except OSError as e:
        print("SECRET-SCAN ERROR  cannot run git (%s). Nothing was checked." % e.__class__.__name__)
        sys.exit(2)
    if r.returncode != 0:
        fail_git(args, r)
    return r.stdout


def looks_like_secret(value):
    return (any(c.isdigit() for c in value) and any(c.isalpha() for c in value)
            and not PLACEHOLDER.search(value))


def luhn_ok(digits):
    s, alt = 0, False
    for ch in reversed(digits):
        d = int(ch)
        if alt:
            d *= 2
            if d > 9:
                d -= 9
        s += d
        alt = not alt
    return s % 10 == 0


def wp_password_like(group_text, context_on_line):
    if not re.search(r"[A-Z0-9]", group_text):
        return False                      # plain lowercase words
    has_digit = bool(re.search(r"[0-9]", group_text))
    has_upper = bool(re.search(r"[A-Z]", group_text))
    has_lower = bool(re.search(r"[a-z]", group_text))
    inner_upper = any(re.search(r"[A-Za-z0-9][A-Z]", g) for g in re.split(r" |%20|\+", group_text))
    if context_on_line:
        return has_digit or inner_upper
    return has_digit and has_upper and has_lower     # no context word: be stricter


def load_allowlist():
    allow = {}
    p = "tools/scan_allowlist.txt"
    if os.path.isfile(p):
        with open(p, encoding="utf-8") as f:
            for ln in f:
                ln = ln.strip()
                if not ln or ln.startswith("#"):
                    continue
                if "|" in ln:
                    path, md5 = ln.rsplit("|", 1)
                    allow[path.strip()] = md5.strip().lower()
                else:
                    print("WARN  scan_allowlist.txt line ignored (needs path|md5): %s" % ln)
    return allow


def pii_counts(text):
    emails = set(EMAIL.findall(text))
    phones = set(PHONE.findall(text))
    ssn = set(SSN.findall(text))
    cards = set()
    for m in CARD.finditer(text):
        digits = re.sub(r"\D", "", m.group(0))
        if 13 <= len(digits) <= 19 and len(set(digits)) > 1 and luhn_ok(digits):
            cards.add(digits)
    return len(emails), len(phones), len(ssn), len(cards)


def main():
    git("rev-parse", "--is-inside-work-tree")
    if "--tracked" in sys.argv[1:]:
        raw = git("ls-files", "-z").decode("utf-8", "replace")
    else:
        raw = git("diff", "--cached", "--name-only", "--diff-filter=ACMR", "-z").decode("utf-8", "replace")
    names = [n for n in raw.split("\0") if n]
    allow = load_allowlist()
    findings, warns, pii, hints, total = [], [], [], {}, 0
    for path in names:
        spec = ":./" + path          # ':./' keeps names like 0:zero.md from being read as 'stage 0'
        base = path.rsplit("/", 1)[-1]
        size_txt = git("cat-file", "-s", spec).decode().strip()
        size = int(size_txt) if size_txt.isdigit() else -1
        if size < 0:
            print("SECRET-SCAN ERROR  cannot read the size of a staged file. Nothing was checked.")
            return 2
        total += size
        file_findings = []
        for rule, rx in NAME_RULES:
            if rx.search(base):
                file_findings.append((path, 0, "filename:" + rule))
        for comp in path.split("/")[:-1]:
            for rule, rx in DIR_RULES:
                if rx.search(comp):
                    file_findings.append((path, 0, "folder:" + rule))
        if size >= BLOCK_BYTES:
            file_findings.append((path, 0, "size>=95MB"))
            data = b""
        else:
            if size >= WARN_BYTES:
                warns.append((path, size))
            data = git("show", spec)
        digest = hashlib.md5(data).hexdigest() if data else ""
        if data[:2] in (b"\xff\xfe", b"\xfe\xff"):
            data = data.decode("utf-16", "replace").encode("utf-8")   # PowerShell 5.1 / Notepad "Unicode" files
        if data and b"\0" in data[:8192] and TEXT_EXT.search(base):
            warns.append((path, -1))          # text-type file with a NUL byte: skipped, so say so
        if data and b"\0" not in data[:8192]:
            text = data.decode("utf-8", "replace")
            for i, line in enumerate(text.splitlines(), 1):
                if "secretscan:allow" in line:
                    continue
                for rule, rx in LINE_RULES:
                    if rx.search(line):
                        file_findings.append((path, i, rule))
                ctx = bool(WP_CONTEXT.search(line))
                for m in WP_GROUPS.finditer(line):
                    if wp_password_like(m.group(0), ctx):
                        file_findings.append((path, i, "wp-app-password"))
                        break
                for m in GENERIC.finditer(line):
                    if re.search(r"--[\w-]*$", line[:m.start()]):
                        continue                              # CSS custom property such as --auth-token
                    if looks_like_secret(m.group(2)):
                        file_findings.append((path, i, "generic-" + m.group(1).lower()))
            is_fail = bool(PII_FAIL_EXT.search(base))
            if is_fail or PII_WARN_EXT.search(base):
                e, p, sn, c = pii_counts(text)
                if e >= 3 or p >= 3 or sn >= 1 or c >= 1:
                    if is_fail:
                        file_findings.append((path, 0, "pii-client-data emails=%d phones=%d ssn=%d cards=%d" % (e, p, sn, c)))
                    else:
                        pii.append((path, e, p, sn, c))
        if file_findings:
            if allow.get(path) and digest and allow[path] == digest:
                continue                                      # reviewed, and the file is unchanged
            findings.extend(file_findings)
            hints[path] = digest
    for path, size in warns:
        if size < 0:
            print("WARN  %s  contains a NUL byte, so its text was NOT scanned (UTF-16 without BOM, UTF-32 or a binary saved as text)" % show(path))
        else:
            print("WARN  %s  %.1f MB (GitHub warns over 50 MB)" % (show(path), size / 1048576))
    for path, e, p, s, c in pii:
        print("PII-WARN  %s  emails=%d phones=%d ssn=%d cards=%d  (looks like client data; it IS being backed up, check it belongs there)" % (show(path), e, p, s, c))
    if findings:
        for path, line, rule in findings:
            print("FOUND %s:%s  %s" % (show(path), line or "-", rule))
        for path, digest in hints.items():
            if digest:
                print("ALLOW-HINT (only after you have reviewed it)  %s|%s" % (show(path), digest))
        print("SECRET-SCAN FAIL  %d finding(s) in %d file(s). Do not commit." % (len(findings), len(names)))
        return 1
    print("SECRET-SCAN PASS  %d file(s), %.1f MB" % (len(names), total / 1048576))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except SystemExit:
        raise
    except Exception as e:
        print("SECRET-SCAN ERROR  %s. Nothing was checked." % e.__class__.__name__)
        sys.exit(2)
