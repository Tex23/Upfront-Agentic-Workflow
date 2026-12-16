# Structure Brief Template (client-neutral)

## How to fill
- The structure writer fills this brief for ONE page before any page prompt is written. The prompt builder copies its values word for word into CLAUDE_PAGE_PROMPT_TEMPLATE.md and makes no structure, heading, em-word or keyword decisions of its own; anything missing comes back to you.
- Replace every {{TOKEN}}. Fill every table row. A value you cannot source is written "not in file" and listed in section 12. Never invent a fact, price, stat, review, result, timeline or credential.
- Until the quality manager passes the brief, its first line says "pre-brief draft".
- Copy is written in plain ASCII notation; only page copy may use the client's listed special characters. Headings are written with literal em tags.
- Tokens used in this file:
  - {{CLIENT_NAME}}: the client's business name. {{PFX}}: the client's 2–3 letter class prefix.
  - {{PAGE_NAME}}: page name. {{PAGE_SLUG}}: the page slug from the keyword map. {{PAGE_TYPE}}: home, service, landing, about, contact, FAQ, blog index or legal. {{LIVE_PAGE_URL}}: the live URL, or "new page".
  - {{BRIEF_VERSION}}: this brief's version. {{BRIEF_DATE}}: date written, with time zone.
  - {{SOURCED}}: yes or no (yes when the page cites outside sources). {{COMPLIANCE_CLASS}}: medical, legal, financial or none. {{FRAME_STYLE}}: arch, rect, rounded, circle or none. {{SCHEMA_MODE}}: none or jsonld.
  - {{MAIN_KEYWORD}}: the one main keyword. {{H1}}: the H1 text with its em tags (contains {{MAIN_KEYWORD}}).
  - {{SEO_TITLE}}: the new SEO title (contains {{MAIN_KEYWORD}}; about 60 characters). {{META_DESCRIPTION}}: the new meta (contains the main and a secondary keyword; 155 characters or fewer).
  - {{ORIGINAL_SHARE_MIN}}: the client's minimum share of live wording on rebuilt pages. {{SOURCES_TRIGGER}}: below this share a Sources section is required.
  - {{REFERENCE_PAGE}}: the approved, fixed sourced page whose depth a new sourced medical, med spa or health page matches, with its build file name and checksum, or "not in file".
  - {{PICTURE_BRIEF_LINK}}: the page picture brief (its own document in the client's folder).

---

{{BRIEF_VERSION}} · {{BRIEF_DATE}} · {{CLIENT_NAME}} · {{PAGE_NAME}}

## 1. Fields
| Field | Value |
|---|---|
| Page name | {{PAGE_NAME}} |
| Page type | {{PAGE_TYPE}} |
| Slug | {{PAGE_SLUG}} |
| Live URL | {{LIVE_PAGE_URL}} |
| Page wrapper class | {{PFX}}-page-{{PAGE_SLUG}} |
| Section class prefix | {{PFX}}-{{PAGE_SLUG}}- |
| Sourced | {{SOURCED}} |
| Compliance class | {{COMPLIANCE_CLASS}} |
| Photo frame style | {{FRAME_STYLE}} |
| Schema | {{SCHEMA_MODE}} (written out in section 7) |
| Picture brief | {{PICTURE_BRIEF_LINK}} |

### 1.1 H1
- H1: {{H1}}
- Main keyword: {{MAIN_KEYWORD}}. Exactly one H1 on the page, and it contains the main keyword naturally.

### 1.2 Outline (build order)
Block 0 is the client header kit and the last block is the client footer kit. Use the page-type module for {{PAGE_TYPE}} from the general guide as the starting outline.

| # | Container (Navigator name) | Heading level | Heading text with em (1–2 meaningful words, never a pronoun or filler) | Layout pattern and why | CTA label and target |
|---|---|---|---|---|---|
| 1 | Hero | H1 | | | |
| 2 | | H2 | | | |
| n | Final CTA (dark band) | H2 | | dark band: H2, text line, button, tel: phone, hours | |
| n+1 | Sources (only if {{SOURCED}} = yes) | H2 | Sources heading with an em | directly above the footer | none |

Rules for the outline:
- H2 to H4 in order, no skipped levels, no H5 or H6. Every heading tag is set explicitly. Eyebrows, tab titles and labels are divs, never headings, and carry no em.
- Card titles are H3 in real widgets with real links.
- Choose slider, tabs or a static grid per multi-card section and say why. No two adjacent sections share a layout. Sliders with more than 4 cards get arrows and a progress bar.
- Text and photo sections: facts and spec cards go full width ABOVE the columns row (columns about 57% text / 40% photo, centred on desktop, stacked on tablet and phone).
- Step and card grids: centred, capped columns repeat(n, minmax(0, 460px)), one centred CTA under the grid.
- A booking button sits between the hero and the dark CTA. The hero has at least two buttons: the primary booking button plus a secondary outline button to an anchored section.
- At least 2 framed photo slots (hero plus one body section) except on legal pages; every image slot has a home in the outline.
- Landing pages: a single goal and a single CTA repeated in the hero and the final CTA; the main nav stays; no outbound links except the CTA.

### 1.3 Copy (word for word, per section)
For every line, give its tag. Split mixed lines into spans.
| # | Section | Line (exact page text) | Tag | Source (live URL or numbered source) |
|---|---|---|---|---|
| C1 | | | LIVE / LIVE (UNVERIFIED) / REWORDED / GUIDE / NEW | |

Tags: LIVE = word for word from the live page, with its URL. LIVE (UNVERIFIED) = fallback when the live site cannot be opened. REWORDED = changed wording, listed in section 9, needs approval. GUIDE = kit or guide wording already sourced. NEW = new wording, needs approval.

## 2. Image slots
One row per slot, matching the picture brief (see PICTURE_BRIEF_TEMPLATE.md). Slot ids are IMG-<section>-<n>.
| Slot id | Container (Navigator name) | Photo frame class | Photo ratio | Caption | Alt |
|---|---|---|---|---|---|

## 3. CSS plan
### 3.1 Classes
Every decorative frame and offset has its own unique, commented class with desktop, tablet and phone rules. Every styled element has its own class ({{PFX}}-{{PAGE_SLUG}}-<role>); never an element id.
| Container (outline name) | Class | Plain CSS comment label | Width / position (desktop / tablet / phone) | Comments |
|---|---|---|---|---|

### 3.2 Token table
Every CSS value traces to a Style Sheet token or the Default scale.
| Value | Used for | Token / rule | Result |
|---|---|---|---|

### 3.3 Contrast (every dark band)
| Band | Element | Colour | Token | Ratio | PASS/FAIL |
|---|---|---|---|---|---|
Body text 4.5:1 or better; large text and UI borders 3:1 or better.

## 4. Keyword map
| Keyword | Type | Where it sits (one named spot each) |
|---|---|---|
| {{MAIN_KEYWORD}} | main | H1 |
| | secondary | at least one H2 and the body copy |
- Do not target (sibling pages' main keywords; link to them instead):
- Cannibalization check:
- SEO title: {{SEO_TITLE}}
- Meta description: {{META_DESCRIPTION}}
- No keyword stuffing. Titles and metas are approved by the client or the owner.

## 5. Internal links
3–5 internal links. A sourced page also links to its matching service page.
| # | Anchor text | Target URL (live page, returns 200) | Section |
|---|---|---|---|

## 6. FAQ
At least 5 Q&As, direct and quotable first-sentence answers, one stacked column.
| # | Question | Answer (word for word) | Keyword note | Cite (if sourced) |
|---|---|---|---|---|

## 7. Schema
- Mode: {{SCHEMA_MODE}}.
- If jsonld, write the block out in full. Page JSON carries only page-specific types (for example Service or FAQPage); never a business type, Organization, WebSite, BreadcrumbList or a WebPage-family type; no hours. FAQPage matches the visible FAQ one to one, word for word, in order. Every schema fact is visible on the page. Pretty-printed, 2-space indent, straight double quotes.

## 8. Sources (only if {{SOURCED}} = yes)
- Write fresh copy from the sources; cite every claim; the client's own pages are not sources; a cited source does not make a line LIVE.
| # | Source title | Real URL | Type (journal paper / regulator or government / maker or primary / clinical reference) | Claims it supports |
|---|---|---|---|---|
- Depth against {{REFERENCE_PAGE}} (counted, not by eye): numbered Sources entries; source-type mix (described, no minimum per type); inline citation count and format; in-copy internal links and distinct target pages; FAQ count and how many answers cite. Any count below the reference page states why the topic is narrower. Never pad with invented or non-real sources.

## 9. Live wording
- Reworded lines: R1..Rn | live line | page line | live URL.
- Live-wording count: characters of visible page text (no schema or CSS; collapsed accordion and inactive tab text included). Report the headline share, the share without headings and the share without GUIDE lines, with the arithmetic, against {{ORIGINAL_SHARE_MIN}}. Below {{SOURCES_TRIGGER}} a Sources section is required. Never rewrite frozen copy to reach the floor; list the shortfall for the owner.

## 10. Locked and kit values
- Header and footer kit (copied exactly), booking link and label, name, address, phone and hours as the client file gives them, button classes by section, booking button count.

## 11. Owner calls
| # | Question | Default used until the owner answers |
|---|---|---|

## 12. Not in file
| Item | Where it is needed |
|---|---|

## 13. Pre-flight (tick before handoff)
| Check | PASS/FAIL | Note |
|---|---|---|
| Working file IDs and links; media URLs return 200 | | |
| Every CSS value traces to a token (section 3.2) | | |
| Em at every heading level, Sources included | | |
| tel: links correct | | |
| Contrast on every dark band (section 3.3) | | |
| Gaps follow the client scale or the Default scale | | |
| Sentence overlap with the live page (sourced pages keep it minimal) | | |
| Meta 155 characters or fewer | | |
| No conflicts inside the brief | | |
| Flow: no two adjacent sections share a layout; a booking button between hero and dark CTA; every image slot has a home | | |
| Owner calls collected in one list (section 11) | | |
