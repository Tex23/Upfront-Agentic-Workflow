# Check / Review Request Template (client-neutral)

## How to fill
- Send one request per file to the quality manager. Fill every {{TOKEN}}. Give the checksum and line count of the exact file you hand over; the reviewer checks that file and nothing else.
- Pick the scope: FULL (a new page prompt, before its first PASS: structure and tokens, visual and compliance checks), DIFF (a fix after a FAIL, or a fast-lane fix of 5 items or fewer with no new copy and no rule change: only the changed lines), or POST-IMPORT (the owner's built JSON, before the board row is marked Done).
- Tick every row in section 4 yourself first, citing the prompt line that satisfies it. Reviewers return lists and write nothing to the file.
- Tokens used in this file:
  - {{CLIENT_NAME}}: the client. {{PAGE_NAME}}: the page. {{PAGE_SLUG}}: its slug.
  - {{FILE_NAME}}: the file under review. {{FILE_MD5}}: its md5 checksum. {{FILE_LINES}}: its line count. {{FILE_VERSION}}: its version.
  - {{BRIEF_NAME}}, {{BRIEF_MD5}}, {{BRIEF_LINES}}: the structure brief the file was built from.
  - {{PREVIOUS_MD5}}: the checksum of the version before this one (DIFF scope), or "none".
  - {{SCOPE}}: FULL, DIFF or POST-IMPORT.
  - {{CHANGED_LINES}}: the line numbers changed since {{PREVIOUS_MD5}} (DIFF scope), or "all".
  - {{SENT_AT}}: date and time sent, with time zone.
  - {{RENDER_WIDTHS}}: the widths to render (default 1280, 1024, 768, 390).
  - {{OPEN_QUESTIONS}}: questions for the reviewer, or "none".

---

## 1. File
| Field | Value |
|---|---|
| Client / page | {{CLIENT_NAME}} / {{PAGE_NAME}} ({{PAGE_SLUG}}) |
| File | {{FILE_NAME}} |
| md5 | {{FILE_MD5}} |
| Lines | {{FILE_LINES}} |
| Version | {{FILE_VERSION}} |
| Built from | {{BRIEF_NAME}} (md5 {{BRIEF_MD5}}, {{BRIEF_LINES}} lines) |
| Previous version | {{PREVIOUS_MD5}} |
| Sent | {{SENT_AT}} |

## 2. Scope
- Scope: {{SCOPE}}.
- Lines to check: {{CHANGED_LINES}}. In DIFF scope, nothing else changed; say so in the receipt.
- Render widths: {{RENDER_WIDTHS}}. Checks that need a render and cannot be rendered are marked "UNVERIFIED: not rendered", never PASS.

## 3. Checks to run
- Structure and tokens: header and footer exact to the client kit, including the Navigation Menu widget (wp-widget-nav_menu) and the click-only dropdown; one H1; heading order; scoped CSS only, no global rules; spacing per device; buttons; forms; every value traces to a Style Sheet token; no fixed height on any frame.
- Visual hierarchy: hero weight, section density, CTA consistency, supporting content around map and FAQ, every dark-band text colour; width, height and ratio of every frame at each render width (any frame outside its ratio range fails).
- Compliance: em accents, Sources placement, placeholders, live-wording share, no invented facts, compliance-class rules; fix requests checked against the owner's logged calls.
- Leak check: any value from another client is MATERIAL.
- More than 3 MATERIAL deviations stops the page. At most 3 passes before escalation.

## 4. Checklist (each row cites the prompt line)
| # | Row | Line in the prompt | Sender tick | Reviewer PASS/FAIL | Severity (MATERIAL / Minor) | Note |
|---|---|---|---|---|---|---|
| 1 | Exactly one H1, contains the main keyword; H2–H4 in order, no skipped levels, every tag set | | | | | |
| 2 | Every H1–H3 (Sources included) has an em on 1–2 meaningful words; body plain | | | | | |
| 3 | Header and footer copied exactly from the kit; placeholders filled; booking button not "#" | | | | | |
| 4 | Nav = free Elementor Navigation Menu widget (wp-widget-nav_menu) + hamburger + click-only dropdown; never WordPress Menu, Mega Menu, Pro Nav Menu or Icon List; nav tokens filled | | | | | |
| 5 | All HTML, CSS and schema widgets in one top container before the header; header top margin 0 | | | | | |
| 6 | CSS scoped to the page wrapper or kit classes; no global selectors; no element-id selectors | | | | | |
| 7 | Every decorative frame and offset has its own unique, commented class with desktop, tablet and phone rules (list them) | | | | | |
| 8 | Spacing set per device from the client scale or the Default scale; no negative or widget margins | | | | | |
| 9 | Frames: aspect-ratio only, no fixed heights; hero 3/4; frame style matches the client token | | | | | |
| 10 | At least 2 framed photo slots (hero + 1 body section), except legal pages | | | | | |
| 11 | Every photo frame listed in the pack with frame id and image name or media id (or "not in file") | | | | | |
| 12 | Text and photo sections: facts full width above the columns; columns centred, about 57/40 on desktop; stacked on tablet and phone | | | | | |
| 13 | Step and card grids: repeat(n, minmax(0, 460px)), centred, equal heights, one centred CTA, one column on phone | | | | | |
| 14 | FAQ: one stacked column, at least 5 Q&As; FAQPage schema (if used) matches word for word, in order | | | | | |
| 15 | Final CTA: dark band order H2, text, button, tel: phone, hours; padding 16/14/12 and 60/36/20; no address line | | | | | |
| 16 | Contrast: 4.5:1 body text, 3:1 large text and UI, every dark band | | | | | |
| 17 | Underlines: offset 5px + skip-ink auto (or padded border/background); never touch the letters | | | | | |
| 18 | Accessibility: alt on every image, focus-visible, ARIA on toggles, tap targets 44x44 at tablet and below | | | | | |
| 19 | Hard line present verbatim: "Do not expand acronyms or add any words, terms or claims that are not in this prompt." | | | | | |
| 20 | 0 added words, phrases or acronym expansions in the built copy that are not in the prompt; 0 banned-term hits | | | | | |
| 21 | No invented facts; every gap is "not in file" in the notes only; no visible brackets, "TBD" or process notes | | | | | |
| 22 | Links: no punctuation inside URLs; every href returns 200; booking buttons all to the booking link | | | | | |
| 23 | Schema: page-specific types only, no business or WebPage-family node, no hours; every schema fact visible | | | | | |
| 24 | Sourced pages: Sources above the footer with an em heading; every entry a real URL and cited; depth vs the reference page counted | | | | | |
| 25 | Fix prompts: containers matched by Navigator name; stop with no JSON if a name is not found; everything else unchanged | | | | | |
| 26 | No value from another client (leak list) | | | | | |
| 27 | No overflow, overlap or clipping at 1280, 1024, 768 and 390; hero text above the fold | | | | | |

## 5. Questions for the reviewer
{{OPEN_QUESTIONS}}

## 6. Reviewer reply (one short receipt)
- Verdict: PASS or FAIL, with counts (MATERIAL / Minor / notes).
- One line per FAIL: row number, prompt line, what is wrong, the fix.
- The md5 of the file checked (must equal {{FILE_MD5}}).
- For a new page in FULL scope: name both the structure checker verdict and the visual verdict.
