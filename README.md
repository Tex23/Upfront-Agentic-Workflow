# Upfront Agentic Workflow

A client-neutral, step-by-step workflow for building web pages with AI agents and checking the result before anyone publishes it. Written and maintained by Novy Vela, Upfront Digital Co., a small web agency.

**New here? Read [START-HERE.md](START-HERE.md) first.** It gives the order to read things in, with links to every file.

## What this system is

The process does not build pages itself. It creates prompts. Each prompt is given to Claude, and Claude builds the page. Agents write the brief, the structure and the prompt, then check what Claude built. The owner runs Claude, imports the page and publishes it. Every mistake goes back into the rules as a lesson, so the next page starts better.

The builder never grades its own work. A different role checks each page against written PASS / FAIL tests.

## Who it's for

- Small teams and agencies that build many similar pages and want the process written down.
- Builders who use AI agents for structure and prompts, and want a repeatable way to catch mistakes.
- Reviewers who need clear pass or fail criteria instead of a general impression.

The repo holds playbooks, guides, prompt templates and the check scripts that CI runs on the repo itself.

## How the pipeline works

**Main flow:** brief → structure → prompt → Claude builds → check → publish → lessons back into rules.

```mermaid
flowchart LR
    A[Brief and keywords] --> B[Structure and picture brief]
    B --> C[Page prompt]
    C --> D[Claude builds]
    D --> E{Check}
    E -- pass --> F[The owner publishes]
    F --> G[Lessons back into rules]
```

1. **Brief and keywords.** The structure writer takes the page request, the main and secondary keywords from the client's keyword map, and the title and meta source. Keywords come from the keyword map, and the title and meta are approved by the client or the owner.
2. **Structure, with the picture brief.** The structure writer writes one merged structure brief: outline, picture brief, CSS plan, keywords and internal links, plus a flow check. The picture brief lists each image slot, what the picture shows, a caption and alt text. The brief is complete and frozen before the prompt starts.
3. **Page prompt.** The prompt builder builds one Claude prompt for the page from the frozen brief and the page prompt template. The quality manager runs a pre-build check before the prompt goes to the owner.
4. **Claude builds.** The owner gives the prompt to Claude and imports the page it returns: one page JSON, built in one round from the prompt only.
5. **Check.** The quality manager and its checkers run the post-import check on the built page. The builder never grades its own work.
6. **Publish.** Only the owner publishes, after the ship checklist passes on the live page.
7. **Lessons back into rules.** Every hand fix becomes a row in the lessons ledger, a rule and a script check, so the next page is checked by script, not by memory.

If a check fails, the work goes back with the reviewer's notes, is fixed, and is checked again.

For a new client, first create the client's master guide from the template, then follow [docs/04-new-client-setup.md](docs/04-new-client-setup.md). Full stage-by-stage detail: [docs/01-page-pipeline.md](docs/01-page-pipeline.md).

## Repo structure

```text
Upfront-Agentic-Workflow/
├── README.md, START-HERE.md, ABOUT.md, CONTRIBUTING.md, CHANGELOG.md, LICENSE
├── .github/                   # issue templates and CI
├── docs/                      # playbooks
│   ├── 01-page-pipeline.md
│   ├── 02-roles-and-separation.md
│   ├── 03-quality-gates.md
│   ├── 04-new-client-setup.md
│   ├── 05-rules-relay.md
│   ├── 06-self-improvement-loop.md
│   ├── INDEX.md
│   ├── PROJECT_BOARD_SETUP.md
│   └── templates/LESSONS_LEDGER_TEMPLATE.csv
├── guides/                    # master guides
│   ├── CLIENT_MASTER_GUIDE_TEMPLATE.md
│   └── UPFRONT_GENERAL_MASTER_GUIDE.md
├── prompts/                   # master brief and prompt templates
│   ├── MASTER_BRIEF.md
│   ├── CLAUDE_PAGE_PROMPT_TEMPLATE.md
│   ├── STRUCTURE_BRIEF_TEMPLATE.md
│   ├── PICTURE_BRIEF_TEMPLATE.md
│   └── CHECK_REVIEW_REQUEST_TEMPLATE.md
└── tools/                     # checks run by CI
```

| Folder | What it holds |
| --- | --- |
| [docs/](docs/INDEX.md) | The playbooks (01–06), the playbook index, the project board setup and the lessons ledger template. |
| [guides/](guides/UPFRONT_GENERAL_MASTER_GUIDE.md) | The export of the Upfront General Master Guide and the client master guide template. |
| [prompts/](prompts/MASTER_BRIEF.md) | The master brief and the prompt templates. |
| [tools/](tools/README.md) | The CI check scripts. |

## Quick start

```bash
git clone https://github.com/Tex23/Upfront-Agentic-Workflow.git
cd Upfront-Agentic-Workflow
```

1. Read [START-HERE.md](START-HERE.md), then open every page handoff with the master brief, [prompts/MASTER_BRIEF.md](prompts/MASTER_BRIEF.md).
2. For a new client, create the client's master guide from [guides/CLIENT_MASTER_GUIDE_TEMPLATE.md](guides/CLIENT_MASTER_GUIDE_TEMPLATE.md) and follow [docs/04-new-client-setup.md](docs/04-new-client-setup.md).
3. Write the brief and structure with [prompts/STRUCTURE_BRIEF_TEMPLATE.md](prompts/STRUCTURE_BRIEF_TEMPLATE.md) and [prompts/PICTURE_BRIEF_TEMPLATE.md](prompts/PICTURE_BRIEF_TEMPLATE.md), following [docs/01-page-pipeline.md](docs/01-page-pipeline.md).
4. Build the page prompt from the frozen brief with [prompts/CLAUDE_PAGE_PROMPT_TEMPLATE.md](prompts/CLAUDE_PAGE_PROMPT_TEMPLATE.md).
5. Ask for the pre-build check with [prompts/CHECK_REVIEW_REQUEST_TEMPLATE.md](prompts/CHECK_REVIEW_REQUEST_TEMPLATE.md). If it fails, return the work with the notes and repeat.
6. The owner gives the prompt that passed to Claude and imports the page; the quality manager runs the post-import check; the owner publishes when the ship checklist passes.

## Quality gates

The quality manager owns every gate and sends the work to its checkers. Each gate has a written PASS / FAIL test in [docs/03-quality-gates.md](docs/03-quality-gates.md).

| Gate | What it checks |
| --- | --- |
| Structure and tokens | Headings, CSS scope, colours and fonts from the palette, header and footer against the kit, valid page JSON, and no wording added beyond the prompt. |
| Visual hierarchy | The rendered layout at 1280 / 1024 / 768 / 390: hierarchy, contrast on dark bands, photo frame ratios, and no overflow, overlap or clipping. |
| Compliance | Accents on headings, no visible placeholders, no invented facts, no banned terms or absolute claims, and the client's compliance rules. |
| Previous-client leak check | In a build for a new client, no value left over from an earlier client, such as its colours, fonts, logo, name or copy. |
| Ship checklist | On the live page: links, schema, hours, banned terms and no build or process notes in visible text. |

The pre-build check runs on the full prompt before the build. The post-import check runs on the owner's built page.

### The core rule: builders never grade their own work

Whoever writes a brief, a prompt or a page does not check it. A separate reviewer checks it against written tests, and a checker never writes to a file it checks. A failed gate sends the work back with notes. Passing every gate does not publish anything: only the owner publishes. See [docs/02-roles-and-separation.md](docs/02-roles-and-separation.md).

## Why this works

- **Decisions are made in order.** Keywords, structure and images are settled in one frozen brief before the prompt is written, so the build is not guessing.
- **Every stage has a written input and output.** Handoffs are explicit, and a problem can be traced to the stage where it began.
- **Checks are separate from building.** Someone who built the page tends to see what they meant to write. A reviewer sees what is on the page.
- **Pass or fail is written down.** Reviewers apply criteria, not taste, so a rebuild has clear notes to work from.
- **Mistakes become rules.** Every hand fix turns into a lesson, a rule and a script check, so the next page starts better. See [docs/06-self-improvement-loop.md](docs/06-self-improvement-loop.md).
- **The owner has the last word.** Agents draft and check; the owner decides what goes live.

## License

Released under the MIT License. See [LICENSE](LICENSE) for the full text.

Copyright (c) 2026 Novy Vela, Upfront Digital Co.
