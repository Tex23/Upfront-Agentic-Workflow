# Master Brief (client-neutral)

## How to fill
- This is the standing brief every page task starts from. Copy it once per client, then replace each {{TOKEN}} below with the value from the client's Style Sheet or client file. If a value cannot be sourced, write "not in file" and add it to the owner's decision list. Never guess.
- Do not edit the rule text. Rules that only apply to one client go in that client's own rules file, and where that file is stricter, it wins.
- Start every new page or major task in a fresh conversation that holds only this brief and the page brief.
- Tokens used in this file:
  - {{PFX}}: the client's 2–3 letter class prefix (for example "ab"). Every class is written {{PFX}}-<role>.
  - {{HOURS}}: the hours string, exactly as the client file gives it.
  - {{COMPLIANCE_CLASS}}: medical, legal, financial or none.
  - {{DISCLAIMERS}}: the client's approved disclaimer lines (blank means the default for the class, see the page prompt template).
  - {{BANNED_TERMS}}: the client's banned words and their approved swaps.
  - {{FRAME_STYLE}}: arch, rect, rounded, circle or none (unset means rect).
  - {{GAP_SCALE}}: the client's spacing scale. Blank means the Default scale in section 6.
  - {{HERO_TABLET_WIDTH}}: hero photo width on tablet. Default 100% of the content column, no max-width cap.
  - {{HERO_PHONE_WIDTH}}: hero photo width on phone. Default 86%, max-width 420px, centred.
  - {{COPYRIGHT_LINE}}: the results or copyright line in every footer.
  - {{PRIVACY_URL}}: the Privacy Policy page link.
  - {{MEDICAL_REVIEWER}}: the person who reviews medical claims, if the client has one, or "not in file".
  - {{REFERENCE_PAGE}}: the approved, fixed sourced page whose depth new sourced pages match, with its build file name and checksum.
  - {{LEAK_LIST}}: the values of every other client (colours, fonts, logo media ids, name, address and phone, booking links, menu ids, class prefixes, copy) that must never appear in this client's build.

## 1. How pages get built
- Claude builds every Elementor page JSON from one prompt. The team writes prompts only.
- Finished pages are never rebuilt unless the owner asks. Aim for one Claude round per page.
- Only the owner publishes.

## 2. Step order (every client)
0. Keywords: the client's keyword map and page list (Board), with page types, exist before any structure brief; each page's main and secondary keywords come from that map.
1. Structure writer: two intake files (Content Intake and Kit Source), then Outline, Picture Brief, CSS Plan, Keyword and Internal Link, plus a flow check, merged into ONE structure brief (see STRUCTURE_BRIEF_TEMPLATE.md). Its receipt checks every CSS value against the Style Sheet tokens, the em at every heading level, the tel: links, and that every media URL returns 200.
2. The prompt builder: builds the page prompt from the brief and CLAUDE_PAGE_PROMPT_TEMPLATE.md. A rules check confirms the required rules are present and flags any value that is not in the brief. One revision pass is allowed; any structure change goes back to the structure writer.
3. Structure checker and visual checker, before the build: a structure and tokens check, a visual hierarchy check and a compliance check (see CHECK_REVIEW_REQUEST_TEMPLATE.md). More than 3 material deviations stops the page. At most 3 passes, then escalate.
4. Manager review: a quick check of brief match and required rules, then the prompt goes to the owner.
5. The owner builds in Claude and imports the page.
6. Structure checker and visual checker, after import: the post-import check on the owner's JSON, including a grep of the built-JSON text against the prompt text for new terms (any word, phrase, acronym expansion or parenthetical not in the prompt); any hit is a FAIL.
7. Guide keeper: proposes guide updates. General lessons go into the general guide; client-only lessons go into the client guide.
8. Usage tracker: logs the page total.
9. Board: only the reviewer moves a page to Done, after the built page passes its visual check.
- Each step sends one short receipt.

## 3. Fresh-context operating rule (everyone)
- Every page-step handoff opens with exactly: "Restart from your latest skill summary only. Ignore prior chat history. Use only the master brief + the current task."
- Every new page or major task starts in a fresh conversation, carrying only this brief plus the page brief. If it does not, flag it to the manager before starting.
- One page per Claude chat. Never build two sister pages in one chat, so the usage per page is accurate.
- Stop after 2–3 full revisions and restart with a 5-line summary.
- Revisions quote only the broken section, never the full JSON or the history.
- Send links instead of files. Send screenshots only when the visual is the question.
- Answer small conflicts yourself within the rules. Escalate only real decisions to the owner.
- Collect ALL of the owner's style, legal and content calls in ONE list before the prompt builder starts. A reviewer's ruling never overrides a default the owner approved.

## 4. Usage rules
1. Lock rules first. Before the prompt builder starts, freeze the rule list and collect the owner's calls. No rule changes after a PASS unless the owner asks.
2. The structure writer pre-flights every brief before handoff: working file IDs and links, contrast, the gap scale, overlap with the live page, meta at most 155 characters, and conflicts inside the brief.
3. After a FAIL, fix and recheck only the failed lines. No full rerun and no full guide reread. Cite guide sections instead of restating them.
4. The prompt builder fills the reusable skeleton and never rewrites its rule block.
5. Every PASS gets a priority ping to the usage tracker.
6. The prompt builder assembles only. Schema and banned-term swaps come from the structure brief. Hours, footer and kit strings come from the guide keeper's kit sheet. The quality manager checks all of them.

## 5. Lanes
- Normal lane: new pages, more than 5 fix items, any new copy, or any rule change. Every NEW page (full prompt, before its first PASS) gets both the structure and tokens check and the visual check at 1280, 768 and 390. The PASS receipt names both verdicts; a new-page PASS without both is invalid. Each BUILT page also gets a visual check on its JSON or render before the row is marked Done.
- Fast lane: a fix of 5 items or fewer, with no new copy and no rule change (CSS, layout, spacing, size or order on a page the owner already built). The prompt builder writes a short same-chat fix prompt straight from the owner's notes (no master brief or rules reread, no structure writer, no skeleton). The quality manager checks only those lines, diff-only, in one round. No per-fix usage or notes wake; any new standard from a fix is held for the next handoff unless the owner says it is urgent.
- Batches: work in batches of 5. The owner gets one decision card per batch, and those calls lock before the structure writer starts. A failed page gets a diff-only fix without holding the batch. Re-prompts after the owner's review get a diff-only check before import. {{MEDICAL_REVIEWER}} receives medical and blog pages in one weekly bundle.

## 6. Build standards (full wording is in CLAUDE_PAGE_PROMPT_TEMPLATE.md)
- Header and footer: copied exactly from the client kit JSON, placeholders filled. Navigation uses the free Elementor Navigation Menu widget (wp-widget-nav_menu) with a hamburger toggle and a click-only sub-page dropdown with a chevron arrow. Never the WordPress Menu, Mega Menu, Pro Nav Menu or Icon List widgets for navigation. Menu buttons open by click with arrows, never on hover.
- Code placement: every HTML, CSS and schema widget sits in ONE top container ({{PFX}}-css, 0 spacing) before the visible header. The header starts with zero top margin.
- CSS: every rule is scoped under the page wrapper class or a kit block class, with no global selectors. Every decorative frame and offset gets its own unique, commented class with its own desktop, tablet and phone rules; nothing is shared. Every styled element gets its own class name in kebab-case ({{PFX}}-<page>-<role>), typed in the element's CSS Classes field. Never style by an Elementor element id.
- Headings: exactly one H1, containing the main keyword. H2 to H4 in order, no skipped levels, every heading tag set explicitly. Each H1 to H3, Sources included, has an em accent on 1–2 meaningful words. The H1 is at least 2.2 times the hero lead, and each level is at least 1.15 times smaller than the level above.
- Body copy, intro lines, hero lines and legal text are paragraph elements (a p tag inside the text widget).
- Breakpoints: desktop above 1024, tablet 768 to 1024, phone 767 and below. Every spacing and type value is set per device. Check at 1280, 1024, 768 and 390: no horizontal overflow, overlap or clipping, and hero text above the fold.
- Default spacing scale (used when {{GAP_SCALE}} is blank), px desktop/tablet/phone: section padding top and bottom 24/24/20, sides 60/36/20; heading to next 6/6/6; text to next 4/4/4; button row 16/16/16; inner blocks 12/14/12 (16/16/14 directly above a form, FAQ or map); column gap 28/24/20; slider card gap 24/24/16; card body padding 12; grid gap 24/24/20. No negative margins and no widget margins.
- Dark CTA padding: 16/14/12 top and bottom, sides 60/36/20, on every dark CTA. No address line in any page CTA; the footer keeps the full address with ZIP.
- Underlines: the line never cuts into or overlaps the letters. Use text-underline-offset: 5px (fixed) with text-decoration-skip-ink: auto, or a padded border-bottom or background underline. Checked at 1280, 768 and 390 on every page.
- Frames: the frame style comes from {{FRAME_STYLE}} (arch only when the client's style is arch). Shapes are set with aspect-ratio only, never a fixed pixel height. Hero photo 3/4 at every width, desktop column 45% (36–45% allowed), tablet {{HERO_TABLET_WIDTH}}, phone {{HERO_PHONE_WIDTH}}, text first and photo below on tablet and phone, object-fit cover, one object-position value at every width.
- Photo slots: at least 2 framed photo slots on every page except legal pages: the hero plus one body section. Placeholders are fine. No unused extra slots.
- Inner-page heroes: compact Contact-page framing, never Home-page framing; no min-height.
- Text and photo sections: facts and spec cards go full width ABOVE the text and photo columns. The columns row is align-items center on desktop, about 57% text and 40% photo, stacked on tablet and phone.
- Step and card grids: a centred grid with capped columns, repeat(n, minmax(0, 460px)), justify-content center, align-items stretch, one centred CTA under the grid, one column on phone.
- Accordion and tabs: use only the newer (nested) Accordion and Tabs widgets.
- No added wording (hard rule): every prompt carries this line verbatim: "Do not expand acronyms or add any words, terms or claims that are not in this prompt."
- Fix prompts match every container by its Navigator name. If a name is not found, Claude stops, reports the name it could not find, and outputs no JSON. Everything not named in the fix stays exactly as built.

## 7. Copy and facts
- Copy comes from the client's live site or verified sources only, and keeps wording close to the original. Anything not sourced is written "not in file".
- Never invent the name, address, phone, prices, stats, reviews, results, timelines or credentials. No absolutes ("guaranteed", "proven", "exclusive"). No {{BANNED_TERMS}}.
- {{COMPLIANCE_CLASS}} rules apply, with {{DISCLAIMERS}}. Medical: results only with consent, no outcome promises.
- Sourced pages: write fresh copy, cite every claim to a verified source, list the sources in a Sources section directly above the footer, and link to the matching service page. A new sourced medical, med spa or health page or blog matches the research, sourcing and internal-linking depth of {{REFERENCE_PAGE}}. Narrower topics may go lower when the page states why. Pages already live are not reworked under this rule.
- Every footer keeps {{COPYRIGHT_LINE}} and a "Privacy Policy" link to {{PRIVACY_URL}}.
- Hours read {{HOURS}} everywhere: visible text, footer, schema and the SEO plugin.
- No visible build or process notes anywhere on the page or in schema (for example "not in file", keyword notes, rule numbers, team or file names).

## 8. Leak check
In this client's build, any value on {{LEAK_LIST}} is a MATERIAL finding.
