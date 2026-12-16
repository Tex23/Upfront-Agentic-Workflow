# Roles and separation of duties

Rule ids written as #76xx or NEW-<n> point to a private client RULES file that public readers cannot open; each playbook states the rule text itself.

This playbook names each role in the workflow, what it owns, and what it must not do. The core rule: **the agent that builds something never grades it.** A different role checks it against written tests, and a person publishes.

Sources: General Master Guide (§Process, §Fresh-context usage rules, #76cj, §Merged lessons, §Maintenance), Kit Rules (§11), the structure checker's checklist, and the general prompt template. Persona names in parentheses are the names the source files use.

## Role list

| Role | Owns | Does not |
|---|---|---|
| Owner | Final calls on style, legal and content; builds each page with the builder model and imports it; approves metas (with the client); publishes | |
| The owner's relay | Carries the owner's calls to the team and the team's questions to the owner; receives the picture brief link and the prompt | Overrides an owner-approved default (no agent ruling does) |
| Manager | Opens client work, assigns jobs, quick-checks each prompt (brief match plus required rules) before it goes to the relay | Grades quality; quality goes to the quality manager |
| Structure writer | Keywords, section order, headings and accent words, FAQ layout, copy sources, picture brief, CSS plan, internal links, flow check; one frozen brief per page | Writes the prompt |
| Data pull on request | Live data, only when the structure writer asks | Works without a request |
| prompt builder | Assembler: builds the prompt from the brief and the template. Rules injector: verifies required rules and flags values not in the brief. Maintains the prompt templates and the master brief | Makes structure decisions; any structure change goes back to the structure writer |
| Builder (Claude, run by the owner) | Builds one page JSON from the prompt only | Changes a frozen value to make something fit; adds words not in the prompt; marks render checks PASS |
| Quality manager | Owns the quality chain: sends checks to the checkers, merges their lists, makes the final call, names every verdict in one receipt | Builds pages or writes prompts |
| Structure checker | Header and footer exact to the kit, one H1, heading order, scoped CSS, spacing, buttons, forms, every value traced to a token | Writes to any file it checks |
| Visual checker | Rendered hierarchy and layout at 1280 / 1024 / 768 / 390, frame ratios, dark-band contrast; checks every built page before Done | Writes to any file it checks |
| Compliance check (run by the quality manager) | Accents, Sources placement, placeholders, live-wording share, no invented facts, compliance-class rules | Approves its own fixes; fix requests are checked against the owner's logged calls |
| Guide keeper | Compares builder JSON with the owner's finished JSON; proposes guide updates (general lessons to the General Master Guide, client-only lessons to the client guide) | Edits JSONs or pages; grades its own guide changes |
| Usage tracker | Logs usage for each step and the page total | |

The source files also name two maintainers of material these playbooks link to: the prompt builder maintains the prompt templates and master brief ([MASTER_BRIEF](../prompts/MASTER_BRIEF.md), [CLAUDE_PAGE_PROMPT_TEMPLATE](../prompts/CLAUDE_PAGE_PROMPT_TEMPLATE.md)), and the marketing desk maintains the README at the repository root.

## The rule: builders never grade their own work

No single source line uses this wording; the rule is stated by the manager. The source files back it in these places:

1. **Checkers return lists and write nothing.** The rules injector, the structure checker, the visual checker and the compliance check return lists. Checklist ticks cite a prompt line. Only the main session writes to the shared documents, after the owner approves. (General Master Guide, §Merged lessons.)
2. **The quality manager owns the chain.** Every new page gets both a structure checker list and a visual checker list before its first PASS, and the PASS receipt names both verdicts. A new-page PASS without both is invalid. (General Master Guide, #76cj.)
3. **Built pages are checked again.** The visual checker checks each built page after the owner builds it, before the board row is Done. (#76cj amend.) Then the quality manager is the only one who moves a row to Done (not in file).
4. **The builder cannot certify what it cannot see.** The builder model cannot render, so render-dependent checks are written "UNVERIFIED: not rendered", never PASS. The builder never changes a frozen value to make something fit. (§Merged lessons.)
5. **Guide changes are checked too.** The guide keeper proposes each guide change and the quality manager checks it (structure checker plus visual hierarchy) before it lands. (General Master Guide, §Maintenance.)
6. **A checker's ruling is not an owner decision.** An agent's or the quality manager's ruling never overrides an owner-approved default. Token picks are never labelled a "quality manager ruling"; a colour change goes on the owner's list. (§Fresh-context usage rules; §Merged lessons.)
7. **The checklist does not decide for the quality manager.** The structure checker records PASS / FAIL / "not in file" per item with a severity; the quality manager merges the lists. (the structure checker's checklist, §How to run.)

8. **The first client's restructure brief says it in short form:** "Checker separate from builders".
9. **A checker finding that leads to a hand fix is logged.** It becomes a lessons-ledger row, a rule and a script check, so the next page is checked by script, not by memory. See [Self-improvement loop](06-self-improvement-loop.md).

## Handoffs

- Each stage sends one short receipt. Revisions quote only the broken section. Send links, not files.
- The owner's calls arrive only through the owner's relay.
- Each handoff opens with the restart line: "Restart from your latest skill summary only. Ignore prior chat history. Use only the master brief + the current task."

## Not in file (this playbook)

- The exact sentence "builders never grade their own work": not in file. The closest source line is the restructure brief's "Checker separate from builders" (point 8).
- A job description for the data pull on request beyond "on call, live data only when the structure writer asks": not in file.
- What the usage tracker records per step (fields, units): not in file.
- Escalation path when the quality manager and the manager disagree: not in file.
