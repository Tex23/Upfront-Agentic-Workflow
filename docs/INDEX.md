# Workflow playbooks: index

Rule ids written as #76xx or NEW-<n> point to a private client RULES file that public readers cannot open; each playbook states the rule text itself.

**What this system is.** The process creates prompts. Each prompt is given to Claude, and Claude builds the page. Main flow: brief → structure → prompt → Claude builds → check → publish → lessons back into rules.

**New here? Read [../START-HERE.md](../START-HERE.md) first.** It gives the order to read things in and what to do next.

These playbooks describe a client-neutral way to build web pages with AI agents, from a keyword list to a published page. Each playbook stands on its own. Read the one you need; the links below only help you move between them.

| Playbook | Use it when you need to know |
|---|---|
| [Page pipeline](01-page-pipeline.md) | The seven stages of one page, from brief to publish and back into the rules, with the input, who does it, output and gate for each stage |
| [Roles and separation of duties](02-roles-and-separation.md) | Who does what, and why the builder never grades its own work |
| [Quality gates](03-quality-gates.md) | What each check verifies and the PASS / FAIL test the source files give for it |
| [Starting a new client](04-new-client-setup.md) | The steps and the blocking values before a new client's first page |
| [Rules relay](05-rules-relay.md) | How a rule moves from the owner's words to the live rule files, and how quotes are labelled |
| [Self-improvement loop](06-self-improvement-loop.md) | How every mistake becomes a logged lesson, a rule and a script check, and how a wave proves it improved; includes the rule-change steps (backup, stage, check, apply) |
| [Lessons ledger template](templates/LESSONS_LEDGER_TEMPLATE.csv) | A blank lessons ledger: header plus one row marked EXAMPLE |

## Related material kept elsewhere

- The repository README, at the repository root, is maintained by the marketing desk.
- How to log a lesson or propose a rule change: [../CONTRIBUTING.md](../CONTRIBUTING.md). What changed: [../CHANGELOG.md](../CHANGELOG.md).
- The prompt templates and the master brief are maintained by the prompt builder: [MASTER_BRIEF](../prompts/MASTER_BRIEF.md), [CLAUDE_PAGE_PROMPT_TEMPLATE](../prompts/CLAUDE_PAGE_PROMPT_TEMPLATE.md), [STRUCTURE_BRIEF_TEMPLATE](../prompts/STRUCTURE_BRIEF_TEMPLATE.md), [PICTURE_BRIEF_TEMPLATE](../prompts/PICTURE_BRIEF_TEMPLATE.md), [CHECK_REVIEW_REQUEST_TEMPLATE](../prompts/CHECK_REVIEW_REQUEST_TEMPLATE.md).
- The CI scripts are in [../tools/](../tools/): `check_structure.py` (repository layout check), `check_links.py` (Markdown link check), `check_banned_terms.py` (client-neutral content check), `check_agent_names.py` (fails on internal agent names), `check_current_only.py` (the repository describes only how the work is done now), `leak_scan.py` (secret, size and client-data scan) and `run_tests.py` (runs every negative test of the CI checks and prints PASS or FAIL per case).
- The master guides live in Notion, which is the source of truth. Markdown exports are in [../guides/](../guides/).

These playbooks link to that material and do not repeat it.

## Where the content comes from

Every rule here is copied, shortened or reworded for plain language from five source files. They are named by file name only:

- `Upfront_General_Master_Guide.md` (the General Master Guide)
- `00_Upfront_General_Kit_Rules.md` (the Kit Rules)
- The structure checker's checklist
- `Claude_Prompt_TEMPLATE_General.md` (the general prompt template; the template itself is maintained by the prompt builder)
- the client `RULES.md` file, only for rules written there as applying to every client
- for the self-improvement loop only: the lessons ledger, the defects-per-page baseline, the ledger proposals and the staged-rule files (named in that playbook)

The "Upfront" file names are kept on purpose: the public docs are published under Upfront Digital Co.

Where a playbook needs a fact these files do not hold, it says **not in file** at that spot. Each playbook ends with its own "not in file" list.

## Words used in every playbook

| Term | Meaning |
|---|---|
| {{TOKEN}} | A client value (colour, phone, booking link and so on) taken from the client's Style Sheet. A blank token is "not in file", never a guess. |
| Brief | The single merged structure brief the structure writer writes for one page. |
| Page prompt | The build instructions sent to the builder model for one page. |
| Built JSON | The importable page file that comes back from the build. |
| Blocker / Material / Minor | Severity of a check finding. Minor never fails a check. |
| PASS / FAIL | The result of a check against a written test. "not in file" is not a PASS. |
| Lessons ledger | The append-only file where every lesson, the rule and check it produced, and whether the mistake came back, are logged. |
| Wave | One batch of improvements, judged by whether the must-fix and should-fix counts drop. |
| Fast lane | A small fix (5 items or fewer, no new copy, no rule change) that skips the full checks. |
