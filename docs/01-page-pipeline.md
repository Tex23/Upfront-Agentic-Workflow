# Page pipeline: brief to publish

Rule ids written as #76xx or NEW-<n> point to a private client RULES file that public readers cannot open; each playbook states the rule text itself.

**What this system is.** The process does not build pages itself. It creates prompts. Each prompt is given to Claude, and Claude builds the page. Agents write the brief, the structure and the prompt, and check the result. The owner runs Claude, imports the page and publishes it. Every mistake goes back into the rules as a lesson.

**Main flow:** brief → structure → prompt → Claude builds → check → publish → lessons back into rules. For a new client, the brief starts with creating the client's master guide from the template ([CLIENT_MASTER_GUIDE_TEMPLATE](../guides/CLIENT_MASTER_GUIDE_TEMPLATE.md)).

This playbook walks one page through those seven stages, in that order. Each stage lists its input, who does it, what it produces and the gate it must pass before the next stage starts. Build one page at a time. The master guides live in Notion, which is the source of truth; Markdown exports are in [../guides/](../guides/).

Sources: General Master Guide (§Process: step order, §Fresh-context usage rules, §Page-type modules, §Ship checklist), Kit Rules (§2–§10, §13), the structure checker's checklist, and the general prompt template.

## The stages at a glance

| # | Stage | Done by | Output | Gate |
|---|---|---|---|---|
| 1 | Brief and keywords | Structure writer, data pull on request on call | Page request, main and secondary keywords, title and meta source | Keywords come from the keyword map; title and meta approved by the client or the owner |
| 2 | Structure (with the picture brief) | Structure writer | One merged, frozen structure brief, plus the picture brief and photo-frame pack | Brief complete and frozen before the prompt starts; picture brief reaches the owner with the page |
| 3 | Page prompt | prompt builder | One Claude prompt for the page | Quality manager's pre-build PASS |
| 4 | Claude builds | The owner runs Claude and imports the page | The built page JSON | One build round from the prompt only |
| 5 | Check | Quality manager with its checkers; guide keeper; usage tracker | Post-import check, guide updates, usage log, board row Done (the quality manager only) | Built-page checks pass; every step logged |
| 6 | Publish | The owner only | Live page | Ship checklist passes |
| 7 | Lessons back into rules | Guide keeper, checked by the quality manager | Lessons-ledger rows, new rules with TEST lines, new script checks | The next wave's defect counts drop |

The source step order (General Master Guide, §Process) is: structure writer → prompt builder → quality manager pre-build → manager review → the owner builds and imports → quality manager post-import check → guide keeper → usage tracker → board Done. The seven stages above group those nine steps and add the lessons step from [Self-improvement loop](06-self-improvement-loop.md).

## The prompt files used in this pipeline (maintained by the prompt builder)

| File | Used in |
|---|---|
| [MASTER_BRIEF](../prompts/MASTER_BRIEF.md) | Every handoff (the master brief) |
| [STRUCTURE_BRIEF_TEMPLATE](../prompts/STRUCTURE_BRIEF_TEMPLATE.md) | Stage 2 |
| [PICTURE_BRIEF_TEMPLATE](../prompts/PICTURE_BRIEF_TEMPLATE.md) | Stage 2 (picture brief) |
| [CLAUDE_PAGE_PROMPT_TEMPLATE](../prompts/CLAUDE_PAGE_PROMPT_TEMPLATE.md) | Stage 3 |
| [CHECK_REVIEW_REQUEST_TEMPLATE](../prompts/CHECK_REVIEW_REQUEST_TEMPLATE.md) | Stages 3 and 5 (asking the quality manager for a check) |

## Before any stage: working rules

- Open every page-step handoff with exactly: "Restart from your latest skill summary only. Ignore prior chat history. Use only the master brief + the current task." (General Master Guide, #76ad.) The master brief is [MASTER_BRIEF](../prompts/MASTER_BRIEF.md), maintained by the prompt builder.
- Collect all of the owner's style, legal and content calls in one list, through the owner's relay, before the prompt starts.
- One page per builder chat. Never put two sister pages in one chat, so per-page usage stays accurate (#76cf).
- Receipts are short, one per stage. Revisions quote only the broken section. Send links, not files.
- Stop after 2–3 full revisions and restart with a 5-line summary.

## Stage 1: Brief and keywords

**Input.** The client's master guide (for a new client, create it first from [CLIENT_MASTER_GUIDE_TEMPLATE](../guides/CLIENT_MASTER_GUIDE_TEMPLATE.md); see [New client setup](04-new-client-setup.md) step 1b), the client keyword map ({{KEYWORD_MAP}}) and the page list on the board ({{BOARD_SHEET}}), with a page type for each page (see the page-type list in Stage 2).

**Who.** The structure writer owns keyword placement as part of its brief. The data pull on request is on call and supplies live data only when the structure writer asks.

**What to produce.**

- One main keyword. It goes in the single H1.
- Secondary keywords. Each appears in at least one H2 and in body copy, at one named spot per keyword, or is marked "not placed".
- A "do not target" list: a sibling page's main keyword is never targeted; link to that page instead.
- SEO title and meta description from {{KEYWORD_MAP}}, or "not in file". Meta descriptions are 155 characters or fewer.

**Gate.** No keyword stuffing. Meta titles and descriptions are approved by the client or the owner. (Kit Rules §9; General Master Guide, §Merged lessons.)

**Loop.** A keyword clash or a meta that the owner sends back is logged as a lessons-ledger row; its check runs at this gate next time. See [Self-improvement loop](06-self-improvement-loop.md).

**Not covered by the sources:** how keywords are first researched (tools, volume or difficulty data) is not in file.

## Stage 2: Page structure

**Input.** Two intake files (Content Intake and Kit Source), the client Style Sheet tokens, the live page if one exists, and the keywords from Stage 1.

**Who.** The structure writer. It decides section order, headings with their accent words, keyword placement, FAQ layout and copy sources. The prompt builder does not redo any of this.

**What to produce.** One brief that merges: Outline → Picture Brief → CSS Plan → Keyword → Internal Link, plus a flow check. (General Master Guide, §Process step 1.)

The flow check covers:

- no two adjacent sections share a layout;
- a booking button sits between the hero and the dark call-to-action band;
- every image slot has a home in the outline.

The structure writer's receipt checks every CSS value against the Style Sheet tokens, the accent (`<em>`) at every heading level, `tel:` links, and that media URLs return 200.

**Page types.** Pick one per page from the General Master Guide, §Page-type modules:

| Type | Must include (short form) |
|---|---|
| Home | Hero (H1, lead, primary CTA, image), trust or icon strip, services overview (slider when more than 4 cards), how it works, reviews, about teaser, FAQ, final dark CTA, Sources if researched |
| Service | Service keyword in the H1, what it is and who it is for, benefits, steps, results only with consent and {{DISCLAIMERS}}, FAQ (5+), internal links, final CTA, Sources |
| Landing | One goal and one CTA repeated in the hero and final CTA; short sourced proof above the fold; keeps the main nav; no outbound links except the CTA |
| About | Story, team or credentials (sourced only), values, photo slots with consent, CTA |
| Contact | NAP from the Style Sheet only, map and hours, native form, social links, FAQ, CTA |
| FAQ | Grouped H2s, one stacked accordion column, quotable first-sentence answers, FAQ schema matching every visible Q&A, CTA |
| Blog index | H1, intro, post grid, categories, CTA; no invented posts or dates |
| Legal | Live legal wording verbatim unless the owner says otherwise; table of contents from the H2s; "Last updated" date from the file |

Site-wide business schema is one block only, not per page (Ship checklist item 4).

**Gate.** A complete, frozen brief before the first prompt. Any value missing from the brief goes back to the structure writer. (General Master Guide, §Fresh-context usage rules.)

**Loop.** A structure value that had to be fixed by hand later becomes a ledger row and a brief check. See [Self-improvement loop](06-self-improvement-loop.md).

### Stage 2, part 2: Picture brief

**Input.** The image slots in the brief.

**Who.** The structure writer writes it; the manager sends the link to the owner's relay, who sends it to the owner with the page.

**What to produce.** One table per page, then notes for the client (Kit Rules §10):

| # | Page / section | What the picture shows, specifically | Short client-friendly caption | Alt text | Priority (Must-have / Nice-to-have) |
|---|---|---|---|---|---|

- Include notes on orientation, lighting and consent for any client or patient photo.
- Slots are named `IMG-<section>-<n>`; placeholders are clearly marked; the client supplies the real photos.
- The picture brief is its own shareable document in the client's folder. A local text file alone is not enough (Kit Rules §10, rule #18).

**Photo-slot floor.** Every page has at least 2 framed photo slots: the hero plus one body section. Placeholders are fine. Do not add unused extra slots; keep more only when the structure needs them, such as a results gallery or before/after. Service pages and hubs keep captions; blogs may skip captions when the client approves. (General Master Guide, #76dz; the blog caption exemption is #76dr.)

**Photo-frame pack.** The pack names the image for every photo frame (frame id, image name or media id). A frame with no image is listed by id as "not in file", never skipped. (General Master Guide, build lesson 4.)

**Gate.** The picture brief document reaches the owner with the page.

**Loop.** A photo frame that shipped blank or a missing pack row is logged and feeds the photo-frame pack check (G17 in [Quality gates](03-quality-gates.md)). See [Self-improvement loop](06-self-improvement-loop.md).

## Stage 3: Page prompt

**Input.** The frozen brief, the client kit JSON (header, footer, CTA, frames), the client Style Sheet tokens, and the Claude page prompt template ([CLAUDE_PAGE_PROMPT_TEMPLATE](../prompts/CLAUDE_PAGE_PROMPT_TEMPLATE.md), maintained by the prompt builder).

**Who.**

1. The prompt builder's assembler builds the prompt from the brief and the template.
2. The prompt builder's rules injector verifies the required rules and flags any value that is not in the brief.
3. One revision pass. Any structure change goes back to the structure writer.
4. The quality manager runs the pre-build check (see [Quality gates](03-quality-gates.md)); the request uses [CHECK_REVIEW_REQUEST_TEMPLATE](../prompts/CHECK_REVIEW_REQUEST_TEMPLATE.md).
5. The manager does a quick check (brief match plus required rules) and the prompt goes to the owner's relay.

**What the prompt must do** (summary of the template sections; the template is the authority):

- Build one importable page JSON, only this page, only from the inputs. Ask only about missing facts; never invent one.
- Put every page string in the prompt word for word: copy strings, every heading with its accent, every alt. Check them by script against the brief before the build, and tell the builder to build in one round from that copy only.
- Use only the words in the prompt. No new word, phrase, acronym expansion or parenthetical.
- End with a self-check that uses exact counts: headings per level, booking buttons pointing at {{BOOKING_URL}}, one schema block under the ~54-line cutoff, citation and source counts.
- Use plain ASCII notation; only page copy may use the client's special characters. A prompt without a passed brief says "pre-brief draft" in its first line.

**Output.** The Claude prompt for this one page.

**Revisions.** Revise diff-only after every check result: change only the failed or newly ruled lines, keep each version's backup and checksum, log the diff, and say "nothing else changed" in the receipt. (General Master Guide, one-shot lesson 1.)

**Gate.** The quality manager's pre-build PASS. More than 3 material deviations stops the page; at most 3 passes, then escalate. Aim for one build round.

**Loop.** Every FAIL that is fixed by hand in the prompt becomes a ledger row, a rule and a script check in the same wave. See [Self-improvement loop](06-self-improvement-loop.md).

## Stage 4: Claude builds

**Input.** The prompt that passed the pre-build check.

**Who.** the owner gives the prompt to Claude, one page per Claude chat, and imports the result.

**Output.** One valid JSON named `{{CLIENT_SLUG}}-[slug]-claude.json`, a PASS/FAIL self-check list, and open questions (missing facts only).

**Gate.** One build round from the prompt only. Claude cannot render, so render-dependent checks are written "UNVERIFIED: not rendered", never PASS, and Claude never changes a frozen value to make something fit. (General Master Guide, §Merged lessons.)

**Loop.** Anything Claude added that was not in the prompt, or got wrong, becomes a ledger row and tightens the prompt template. See [Self-improvement loop](06-self-improvement-loop.md).

## Stage 5: Check

**Input.** The built JSON the owner imported.

**Who and what.**

1. The quality manager runs the post-import check on the owner's JSON. The visual checker checks each built page before the board row is marked Done.
2. The guide keeper compares the builder's JSON with the owner's finished JSON and proposes guide updates: lessons for every client go to the General Master Guide; client-only lessons go to the client guide.
3. The usage tracker logs the page total.
4. The board row is marked Done: the quality manager is the only one who moves a row to Done (not in file).
5. Every hand fix the owner made after import is logged in the lessons ledger and turned into a rule plus a check ([Self-improvement loop](06-self-improvement-loop.md)).

**Rules for JSON compares.** Exports drop default values and element IDs change on import, so match elements by title and order. The owner's finished JSON is the source of truth. The finished-JSON log always fills its Version field.

**Gate.** The built-page checks pass and each step has its receipt and usage line. Details: [Quality gates](03-quality-gates.md).

## Stage 6: Publish

**Who.** Only the owner publishes. Meta titles and descriptions are approved by the client or the owner.

**Ship checklist** (General Master Guide and Kit Rules §13):

1. Every page and fix: click Update, clear the cache, then check the live page with a cache-buster.
2. No build or process notes in visible text or schema ("not in file", source or keyword notes, rule numbers, agent or file names).
3. No punctuation inside link URLs; every link returns 200.
4. One site-wide business schema only, with {{ADDRESS}}, {{PHONE_DISPLAY}} and {{HOURS}}; no per-page duplicates.
5. Hours read {{HOURS}} everywhere: visible text, footer, every schema node and the SEO plugin.
6. No {{BANNED_TERMS}} in visible text or schema; swap them per the client's approved-wording list.
7. Schema in an HTML widget stays under the ~54-line cutoff; otherwise use a method with no cutoff.
8. The standard kit includes a WebP converter plus a cache plugin.

**Gate.** All eight items hold on the live page.

**Loop.** A ship-checklist miss found on the live page is logged; the must-fix and should-fix counts for the next wave show whether it stayed fixed. See [Self-improvement loop](06-self-improvement-loop.md).

## Stage 7: Lessons back into rules

**Input.** Every FAIL fixed by hand, every hand fix the owner made after import, every ship-checklist miss.

**Who.** The guide keeper logs the lesson and drafts the rule; the quality manager checks it; the manager applies it.

**Output.** One lessons-ledger row per lesson, a rule with a TEST line in the one rule source, and a script check proven to FAIL before the fix and PASS after.

**Gate.** The next wave counts only if the must-fix and should-fix counts drop under the same scoring rules. Full method: [Self-improvement loop](06-self-improvement-loop.md).

## Not in file (this playbook)

- How keywords are first researched (tools, search volume, difficulty): not in file.
- Which step owns writing the Style Sheet intake answers into tokens, beyond "the owner or the client fills every token": not in file.
- Who sends the picture brief document to the client after the owner receives it: not in file.
- The publish mechanics beyond the ship checklist (who sets the URL slug, redirects, and when the client signs off): not in file.
