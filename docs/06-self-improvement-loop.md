# Self-improvement loop

Rule ids written as #76xx or NEW-<n> point to a private client RULES file that public readers cannot open; this playbook states the rule text itself.

This playbook explains how the workflow gets better on its own. Every mistake is logged once, turned into a rule and a script check, and then measured: a wave of improvements only counts if the defect counts go down. All rules are read from one rule source, so a lesson learned on one page reaches every later page.

Sources: the live lessons ledger (read-only copy, 100 data rows, 13 columns), the ledger seed and its column list, the metrics baseline, the client-agnostic audit, the staged new-rules files and their changelogs, plus the General Master Guide and the structure checker's checklist. No client data from the ledger is copied here.

## 1. The loop in one picture

```
mistake found (check, review or a hand fix by the owner)
   -> 1. log one ledger row (append only)
   -> 2. write the rule (with a TEST line) into the one rule source
   -> 3. write the script check the TEST names; prove it FAILS before the fix and PASSES after
   -> 4. run the check on every page; count must-fix and should-fix items
   -> 5. the wave counts only if both counts dropped under the same scoring rules
   -> 6. if the mistake comes back, add a new ledger row; the recurrence shows the check missed it
```

## 2. The lessons ledger (append-only)

**Append only.** A later run only appends. It hashes the file before the append and re-reads it afterwards to confirm every earlier row is byte-identical. Old rows are never rewritten; a correction is a new row that names the row it replaces in `supersedes`.

**One row = one lesson, one rule id.** A lesson that produced two rules is two rows. Every field the files do not name is written `not in file`; nothing is invented for a rule id or a script.

### Columns

All 13 columns below come from the live ledger header. No column was added for this template.

| Column | What goes in it |
|---|---|
| date | Date of the incident or decision (YYYY-MM-DD), or `not in file` |
| source | Where the lesson came from: the owner's call and its label, a check report, or a review, with the file name |
| what_went_wrong | The lesson: the mistake in one or two plain sentences |
| rule_id | The one rule the lesson produced (#n, NEW-<n>), `none-yet`, or `not in file` |
| check_script | The script check that enforces the rule, or `not in file` |
| pages | The pages the mistake touched, or `not in file` |
| recurrence_count | How many distinct incidents (date, client) this rule has had; synthetic test fixtures are 0 so they never count as incidents |
| status | Where the lesson stands (vocabulary below) |
| client | Where the incident happened: a client name, `all` for shared tooling or process, or a fixture label |
| rule_scope | Scope of the rule: `global`, `client:<name>`, or `unknown (not in file)` |
| row_id | Stable id L001, L002 …; new rows take the next number |
| supersedes | The row_id this row replaces, or empty |
| notes | Caveats and what changed; detail goes here, not in `status` |

### Status words

`open` (no rule or check drafted yet) → `rule drafted` (rule text written, not approved or not live) → `check drafted` (script exists in draft or report-only) → `check in place` (installed and run by the gate) → `closed` (withdrawn; the row stays).

### Recurrence

`recurrence_count` counts distinct incidents (date, client) for the same rule id. A second incident is logged as a new row; it never edits the first row. A synthetic fixture row carries 0. A recurrence after the rule and its check already existed means the check missed it: fix the check, not just the page. The lesson form records this with two fields: `came_back` (y or n) and `times_seen` (previous count + 1).

## 3. Every hand fix becomes a rule plus a script check, in the same wave

When a person fixes something by hand, the same wave also produces:

1. **A ledger row** for the lesson.
2. **A rule line with a TEST.** Each staged rule names the script and the command that checks it, in the form `TEST: python <check>.py {client} {page}` (the staged new-rules files). Where part of a rule cannot be scripted, the TEST says it is "a human check".
3. **A script check, proven both ways.** The fix-to-rule step runs the check before the fix (it must FAIL) and after (it must PASS). Lessons from the ledger about that step: a crash is not a "before FAIL"; "not applicable" is not a pass; the exit code beats the summary line; an unrelated FAIL is not proof; a reused work folder or planted receipt is refused; the rule id must match the check.
4. **Client values stay out of the rule.** Rule lines carry no client names or values; client values come from the client blueprint file. (the staged new-rules files, header.)

The "same wave" timing is the module requirement as given by the manager; the source files show the pattern (rule, TEST, script and ledger row arriving together) but do not state the timing as a rule.

## 4. A wave counts only if the counts drop

- Count must-fix and should-fix items per page from a pinned fix list, and record the list's checksum. (the metrics baseline file.)
- **A later wave counts as improved only if the number drops under the same scoring rules** (same style of must-fix / should-fix lines, same page set), not under a different rubric. A new rubric or a new source list makes a new baseline, not a comparison.
- One baseline per client, from that client's own pinned list. Never mix clients in one total, and never treat one client's numbers as a site-wide score.
- Baseline file shape: `client, row_type, page, must-fix, should-fix, pages_scored, pages_with_must_fix, source_list_md5, check_versions`. `row_type` is `page` (one per scored page) or `total` (one per client). Sum the page rows or read the total row; never both.

## 5. One rule source

- Everything reads from one rule source: shared rules in the general rules file, client-only rules in the client's own RULES file, client values in the client blueprint file. Client-only rules live in the client's own RULES file, never in the shared file, so a second client never reads another client's rules.
- A drift check compares the master with the live files: rule ids, client facts in shared rules, scope, override keys and pinned checksums. It is run gated (one client) and ungated.
- Rule text still in draft never sits in the folder checks read rules from.
- Pinned checksums must match the live rule files; after any rule edit, re-pin. (the structure checker's checklist G12.)

## 6. Changing a rule: back up, stage, check, apply

These steps apply to every rule file, guide and checklist.

1. **Back up.** Copy every file that will change to a dated backup and record its checksum.
2. **Stage.** Write the changed copy in a staging folder, never in the live file, with a diff against live. Changes are additive: live lines and lines sourced from the owner are not edited.
3. **Label.** Quote the owner's words exactly with the time. Keep the label "agent-relayed, not verified yet" until the quality manager has verified the quote; then use the quality manager's exact label wording.
4. **Mirror and clean.** When a rule is general, the same added lines go into every guide that carries it; confirm the added lines are identical. A client-neutral entry has zero hits for client names, colour codes, links and addresses.
5. **Receipt.** Send one short receipt to the quality manager with the staged files, diffs and checksums taken from tool output; copy the manager.
6. **Check.** The quality manager checks the staged files (right file, right place, no existing rule dropped or contradicted) and returns PASS or a list.
7. **Apply.** After a PASS, the manager copies the staged files over the live ones, preserving file times; re-pin checksums if a pinned file changed.
8. **Confirm and log.** Confirm the live checksums match the staged ones, then append the lessons-ledger row for the change.

## 7. Where each stage feeds the loop

| Pipeline stage | What gets logged | Which check it feeds |
|---|---|---|
| Keywords | Clashes, metas sent back | Keyword and meta checks in the structure writer's receipt |
| Page structure | Values fixed by hand after the brief froze | Brief checks (flow check, token trace) |
| Picture brief | Blank frames, missing pack rows | G17 photo-frame pack |
| Page prompt and build | Every pre-build FAIL fixed by hand | A new or tightened G-number check ([Quality gates](03-quality-gates.md)) |
| Checks and closeout | Every hand fix the owner made after import | A rule with a TEST plus a script check |
| Publish | Ship-checklist misses on the live page | Live-site checks and the next wave's counts |

## 8. Lessons ledger template

File: [templates/LESSONS_LEDGER_TEMPLATE.csv](templates/LESSONS_LEDGER_TEMPLATE.csv). It holds the 13-column header and exactly one row marked EXAMPLE. Delete the example row before the first real append.

```
date,source,what_went_wrong,rule_id,check_script,pages,recurrence_count,status,client,rule_scope,row_id,supersedes,notes
2026-01-01,EXAMPLE: quality manager review of page 00-example,EXAMPLE: facts cards sat inside the text column and left dead space beside the photo frame; fixed by hand after import,NEW-0 (EXAMPLE),example_layout_check.py (EXAMPLE),00-example,1,check drafted,example-client (EXAMPLE),global,L000-EXAMPLE,,EXAMPLE ROW: delete before the first real append
```

## When sources disagree

When sources disagree, the live rules file wins; anything it doesn't cover goes to the owner.

## Not in file (this playbook)

- The "same wave" timing as a written rule: not in file (module requirement relayed by the manager).
- A later defects-per-page count to compare with the first baseline: not in file in the sources used.
- Who appends ledger rows by default (which role): not in file.
- How often a wave runs: not in file.
