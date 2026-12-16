# Rules relay: from a decision to the live rules

Rule ids written as #76xx or NEW-<n> point to a private client RULES file that public readers cannot open; each playbook states the rule text itself.

This playbook explains how a rule is sourced, written, checked and made live, and how quotes are labelled so that an agent's say-so is never mistaken for the owner's approval.

Sources: General Master Guide (§Maintenance, §Fresh-context usage rules, §Merged lessons, and the source lines on its entries), Kit Rules (header and §12), the structure checker's checklist (header and G12), and the client RULES file (rule-line format, NEW-4).

## 1. Where a rule can come from

| Source | Counts as a rule? |
|---|---|
| The owner's own words, relayed by the owner's relay | Yes, once the quote is verified (see section 3) |
| The owner's pick on a question card the relay sent | Yes, quoted as "option picked, exact: …" |
| A checker's report (for example the quality manager's findings) | It supplies **facts** for a rule; the owner's words supply the authority |
| An agent's reading of what the owner meant | No. It is labelled as that agent's reading and marked "Needs owner to confirm" until the owner answers |
| A token pick by a checker | No. Never labelled a "quality manager ruling"; a colour change goes on the owner's list |

Two rules from the General Master Guide govern all of this:

- An agent's or the quality manager's ruling never overrides an owner-approved default; the owner's calls come only through the relay.
- Collect all of the owner's style, legal and content calls in one list, through the relay, before the prompt starts.

## 2. How a rule line is written

The client RULES file writes each rule as one line in this shape:

`- #<id> (<date>, <source and time>; <verification label>; number taken as the next free one after #<previous id>; supersedes <ids> or "supersedes nothing"; rows: <pages it covers>) TITLE: <rule text>. TEST: PASS = <...>; FAIL = <...>.`

- **Id.** The next free number after the last one used. A rule waiting for a number is written `NEW-<n>` with "id pending assignment".
- **Exact words.** the owner's words are quoted exactly, with the time in the owner's time zone.
- **Scope.** The rows (pages) it covers, and whether it is standing, for new pages only, or a dated one-off exception.
- **Changes are additive.** A rule that changes an existing rule lists that rule's id in its supersedes field. Nothing is deleted.
- **TEST.** Every rule ends with a PASS / FAIL test a checker can run.
- **General or client-only.** A lesson for every client goes into the General Master Guide with {{TOKENS}} and no client values, marked "(General)". A client-only lesson stays in the client's guide.

## 3. Labelling quotes

Every quote carries a label that says who saw the words, and where. Labels seen in the source files:

| Label (form) | Meaning |
|---|---|
| "agent-reported" or "agent-relayed via the relay" | An agent passed the quote on; no checker has seen the original yet |
| "verified by the quality manager in the relay's chat (time)" | The quality manager read the owner's message itself |
| "verified on the relay's answered card (time)" | The quality manager read the owner's pick on the question card |
| "verified against the relay's exact relay of the answered card (time)" | The quality manager compared the relay's copy with the card |
| "The owner's own words in the manager's chat, verified (time)" | The owner wrote it to the manager directly |
| "<agent>'s reading; Needs owner to confirm" | An interpretation, not an owner decision |

Until the quality manager has verified a quote, it keeps the "agent-relayed, not verified yet" label. Once verified, use the quality manager's exact label wording; do not shorten it. (Rule-relay steps adopted by owner decision; full steps in [Self-improvement loop](06-self-improvement-loop.md).)

## 4. Stage, check, promote

The General Master Guide (§Maintenance) sets the core order: **the guide keeper proposes each change, and the quality manager checks it before it lands.** Shared documents are written only by the main session, after the owner approves (§Merged lessons). The guides and Kit Rules keep a master copy in the shared notes workspace; edits go to the master first, and the document and local copies are mirrors synced from it (#76aq).

The step-by-step method (back up, stage, check, apply, confirm) is in [Self-improvement loop, section 6](06-self-improvement-loop.md#6-changing-a-rule-back-up-stage-check-apply). Every rule change made this way also gets a lessons-ledger row.

## 5. Keeping the evidence

- **Receipts are never overwritten.** Every script writes a new dated receipt; a re-run is a new receipt; readers use the newest. (Client RULES, NEW-4, written for every client.)
- **Pinned rule files.** The structure checker confirms that the rule files and the locked skeleton match their pinned checksums; a missing file is a Blocker (the structure checker's checklist, G12).
- **Cite only what exists.** A checklist cites a rule id only where that id exists in the pinned rules file; otherwise it uses a temporary id (the structure checker's checklist, header).
- **"not in file".** Any value the files do not hold is written "not in file", never guessed.

## Not in file (this playbook)

- Who assigns a permanent id to a `NEW-<n>` rule, and when: not in file.
- How often the mirrors are re-synced from the master copy: not in file.
