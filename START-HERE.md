# Start here

This repository is the agentic page-building workflow of Upfront Digital Co. Read these steps in order. It takes about five minutes.

## What this system is

The process creates prompts. Each prompt is given to Claude, and Claude builds the page. Agents write the brief, the structure and the prompt, then check what Claude built. The owner runs Claude, imports the page and publishes it. Every mistake goes back into the rules, so the next page starts better.

**Main flow:** brief → structure → prompt → Claude builds → check → publish → lessons back into rules. New client: create the client's master guide from the template first.

**Live master guide:** the Upfront General Master Guide, in Notion (source of truth); export at [guides/UPFRONT_GENERAL_MASTER_GUIDE.md](guides/UPFRONT_GENERAL_MASTER_GUIDE.md). Every client gets its own master guide from [guides/CLIENT_MASTER_GUIDE_TEMPLATE.md](guides/CLIENT_MASTER_GUIDE_TEMPLATE.md).

## Seven steps

1. **Know what this is.** A set of playbooks and prompt templates for building web pages with Claude, one page at a time, with separate roles for writing and for checking. The builder never grades its own work. The overview is in [README.md](README.md).
2. **Know what is live.** The master guides live in Notion, and Notion is the source of truth. The Markdown export of the general master guide is in [guides/](guides/UPFRONT_GENERAL_MASTER_GUIDE.md). Each page also reads the general Kit Rules and the client's own RULES file. Everything reads from one rule source; see [docs/06-self-improvement-loop.md](docs/06-self-improvement-loop.md) §5. The files in this repository are copies for reading, not the live rules.
3. **Run a page start to finish.** Follow [docs/01-page-pipeline.md](docs/01-page-pipeline.md), stage by stage. Open every handoff with the master brief, [prompts/MASTER_BRIEF.md](prompts/MASTER_BRIEF.md). The structure brief and picture brief use [prompts/STRUCTURE_BRIEF_TEMPLATE.md](prompts/STRUCTURE_BRIEF_TEMPLATE.md) and [prompts/PICTURE_BRIEF_TEMPLATE.md](prompts/PICTURE_BRIEF_TEMPLATE.md). The prompt for Claude comes from [prompts/CLAUDE_PAGE_PROMPT_TEMPLATE.md](prompts/CLAUDE_PAGE_PROMPT_TEMPLATE.md).
4. **Check it.** The checks and their PASS/FAIL tests are in [docs/03-quality-gates.md](docs/03-quality-gates.md). Who does what is in [docs/02-roles-and-separation.md](docs/02-roles-and-separation.md). Ask for a check with [prompts/CHECK_REVIEW_REQUEST_TEMPLATE.md](prompts/CHECK_REVIEW_REQUEST_TEMPLATE.md).
5. **Log a lesson.** Every hand fix becomes one row in the append-only lessons ledger, a rule and a script check, in the same wave. Use [docs/templates/LESSONS_LEDGER_TEMPLATE.csv](docs/templates/LESSONS_LEDGER_TEMPLATE.csv) and [docs/06-self-improvement-loop.md](docs/06-self-improvement-loop.md). How to file it: [CONTRIBUTING.md](CONTRIBUTING.md).
6. **Change a rule.** Back up, stage, check, apply: [docs/06-self-improvement-loop.md](docs/06-self-improvement-loop.md) §6. Who may approve what: [docs/05-rules-relay.md](docs/05-rules-relay.md).
7. **Start a new client, or read next.** New client: first create the client's master guide from [guides/CLIENT_MASTER_GUIDE_TEMPLATE.md](guides/CLIENT_MASTER_GUIDE_TEMPLATE.md) in a new Notion page, then follow [docs/04-new-client-setup.md](docs/04-new-client-setup.md). Full reading list: [docs/INDEX.md](docs/INDEX.md). Project board: [docs/PROJECT_BOARD_SETUP.md](docs/PROJECT_BOARD_SETUP.md). What changed: [CHANGELOG.md](CHANGELOG.md).

## Layout map

| Item | What it is |
|---|---|
| START-HERE.md | This page. |
| README.md | Repository front page: what the system is, the pipeline, the repo structure and the quality gates. See [README.md](README.md). |
| CONTRIBUTING.md | How to log a lesson and propose a rule change. See [CONTRIBUTING.md](CONTRIBUTING.md). |
| CHANGELOG.md | What changed, by release. See [CHANGELOG.md](CHANGELOG.md). |
| ABOUT.md, LICENSE | About text ([ABOUT.md](ABOUT.md)); the MIT license ([LICENSE](LICENSE)). |
| docs/ | The playbooks (01–06), the [playbook index](docs/INDEX.md) and the lessons ledger template. |
| docs/PROJECT_BOARD_SETUP.md | How to set up the [Projects board](docs/PROJECT_BOARD_SETUP.md). |
| prompts/ | Master brief and prompt templates: [`MASTER_BRIEF.md`](prompts/MASTER_BRIEF.md), [`CLAUDE_PAGE_PROMPT_TEMPLATE.md`](prompts/CLAUDE_PAGE_PROMPT_TEMPLATE.md), [`STRUCTURE_BRIEF_TEMPLATE.md`](prompts/STRUCTURE_BRIEF_TEMPLATE.md), [`PICTURE_BRIEF_TEMPLATE.md`](prompts/PICTURE_BRIEF_TEMPLATE.md), [`CHECK_REVIEW_REQUEST_TEMPLATE.md`](prompts/CHECK_REVIEW_REQUEST_TEMPLATE.md). |
| guides/ | Markdown export of the [general master guide](guides/UPFRONT_GENERAL_MASTER_GUIDE.md) from Notion and the [client master guide template](guides/CLIENT_MASTER_GUIDE_TEMPLATE.md); Notion is the source of truth. |
| .github/ | Issue templates (`ISSUE_TEMPLATE/lesson.yml`, `rule-change.yml`) and CI. |
| tools/ | CI check scripts: `check_structure.py`, `check_links.py`, `check_banned_terms.py`, `check_agent_names.py`, `check_current_only.py`, `leak_scan.py`, `run_tests.py`. See [tools/README.md](tools/README.md). |
