# Contributing

How to log a lesson and how to propose a rule change in this repository.

## Two rules that never bend

- **The builder never grades its own work.** Whoever wrote a brief, prompt or page does not check it; the quality manager and its checkers do. See [docs/02-roles-and-separation.md](docs/02-roles-and-separation.md).
- **CI must pass** before any change is merged. The CI workflow is [.github/workflows/checks.yml](.github/workflows/checks.yml); it runs on every push and pull request, and its checks are (a) leak scan, (b) structure, (c) Markdown links, (d) banned terms, (e) agent names, (f) current only and (g) self-tests. What each script does: [tools/README.md](tools/README.md).

## Log a lesson

1. Open an issue with the lesson template: [.github/ISSUE_TEMPLATE/lesson.yml](.github/ISSUE_TEMPLATE/lesson.yml).
2. Say what went wrong, which pages it touched, and the hand fix.
3. The guide keeper appends one row to the lessons ledger (append-only; never edit or delete a row). Columns and an example row: [docs/templates/LESSONS_LEDGER_TEMPLATE.csv](docs/templates/LESSONS_LEDGER_TEMPLATE.csv).
4. In the same wave the lesson becomes a rule with a TEST line and a script check that FAILs before the fix and PASSes after. See [docs/06-self-improvement-loop.md](docs/06-self-improvement-loop.md) §3.

## Propose a rule change

1. Open an issue with the rule-change template: [.github/ISSUE_TEMPLATE/rule-change.yml](.github/ISSUE_TEMPLATE/rule-change.yml).
2. Quote the source exactly and label it: an owner quote, or an owner decision made under delegation. See [docs/05-rules-relay.md](docs/05-rules-relay.md).
3. Relay steps, in order: **back up → stage → check → apply.** Full method: [docs/06-self-improvement-loop.md](docs/06-self-improvement-loop.md) §6. Changes are additive: never edit a live or owner-sourced line in place.
4. The change goes live only after the check passes and CI passes. Log it in [CHANGELOG.md](CHANGELOG.md).

## What not to edit here

README.md, ABOUT.md, LICENSE, prompts/, .github/, tools/ and docs/PROJECT_BOARD_SETUP.md, guides/.
