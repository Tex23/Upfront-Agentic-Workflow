> Source of truth: the Notion master guide 'Upfront General Master Guide'. Edit Notion, not this file.

MASTER copy. Drive Doc and local file are mirrors synced from here (#76aq).

**Maintenance:** this is a living guide. When a lesson from any page applies to every client, the guide keeper merges it into this General guide as well; client-only lessons stay in that client's guide. The guide keeper proposes each change and the checker checks it (structure check + visual check) before it lands. Tokens and rules: 00_Upfront_General_Kit_Rules (#76am). Edits go to the Notion master first; the Drive Doc and local copies are mirrors synced from it (#76aq).

## Process: step order (every client)

1. **The structure writer:** two intake files (Content Intake, Kit Source), then Outline > Picture Brief > CSS Plan > Keyword > Internal Link, plus a flow check, merged into ONE brief. The structure writer's receipt checks every CSS value against the Style Sheet tokens, em at every heading level, tel: links, and that media URLs return 200. Picture brief = its own Google Doc in the client's Drive folder, routed manager > relay > owner (rule #18, RULES L51); a .md alone is not enough.
2. **The prompt writer:** the prompt assembler builds the prompt from the brief + Claude_Prompt_TEMPLATE_General; the rules injector verifies the required rules and flags any value not in the brief. One revision pass; any structure change goes back to the structure writer.
3. **The checker pre-build:** structure check + visual check + Compliance. More than 3 material deviations stops the page; at most 3 passes, then escalate.
4. **The manager review:** quick check (brief match + required rules), then the prompt goes to the relay.
5. **The owner builds in Claude** and imports.
6. **The checker post-import check** on the owner's JSON.
7. **The guide keeper** proposes guide updates (general lessons here, client-only lessons in the client guide).
8. **The usage log** logs the page total.
9. **Board** marked Done.

## Fresh-context usage rules

- **#76ad restart line:** every page-step handoff opens with exactly: "Restart from your latest skill summary only. Ignore prior chat history. Use only the master brief + the current task."
- Collect ALL of the owner's style, legal and content calls in ONE list to the relay before the prompt writer starts.
- Aim for one Claude round: a complete, frozen brief before the first prompt; the checker checks the full prompt before the build; fold every FAIL into one revision.
- One page per Claude chat; never two sister pages in one chat, so per-page usage is accurate (#76cf).
- An agent's or the checker's ruling never overrides an owner-approved default; the owner's calls come only through the relay.
- Receipts are short, one per stage. Revisions quote only the broken section. Send links, not files.
- Stop after 2–3 full revisions and restart with a 5-line summary.

#76cj (owner decision, standing) — QUALITY CHAIN OWNER = THE CHECKER. (1) Every NEW page (full prompt, before its first PASS): the checker MUST send the structure check (structure + tokens) and the visual check (rendered visual hierarchy/layout at 1280/768/390); the checker PASSes only after both return, and the PASS receipt names both verdicts. (2) Fast-lane fixes (#76ch) skip structure check/visual check; the checker diff-only. (3) The data pull on request stays on call (the structure writer asks for live data only). (4) the checker is accountable that these checks happen and jobs are allocated properly; a new-page PASS without structure check+visual check is invalid.

#76cj amend (owner decision) — In addition to structure check + visual check on the prompt before first PASS, the visual check checks each BUILT page (JSON/render) after the owner builds it, before the row is marked Done. Fast-lane fixes (#76ch) still skip structure check/visual check.

## Page-type modules

- **Home:** hero (H1 + lead + primary CTA + image), trust or icon strip, services overview (a slider when there are more than 4 cards), how it works, reviews ({{REVIEWS_SOURCE}}), about teaser, FAQ, final dark CTA, Sources if researched. One site-wide business schema (#76bm(4)).
- **Service:** hero with the service keyword in the H1, what it is / who it's for, benefits, steps, results only with consent and {{DISCLAIMERS}}, FAQ (5+), internal links to sibling services and booking, final CTA, Sources. Service schema fitting {{COMPLIANCE_CLASS}}.
- **Landing page:** a single goal and a single CTA ({{BOOKING_URL}}, a form, or tel:{{PHONE_TEL}}) repeated in the hero and final CTA; short sourced proof above the fold; keeps the main nav (header kit unchanged; owner decision, #76ao); no outbound links except the CTA; form recipient {{FORM_RECIPIENT}} or a placeholder.
- **About:** story, team or credentials (sourced only), values, photo slots with consent, CTA. Person schema only with verified facts.
- **Contact:** NAP from the Style Sheet only, map + hours ({{HOURS}}), form (native, recipient {{FORM_RECIPIENT}}), {{SOCIAL_LINKS}}, FAQ, CTA. One site-wide business schema (#76bm(4)).
- **FAQ:** grouped H2s, one stacked accordion column, quotable first-sentence answers, FAQPage schema matching every visible Q&A, CTA.
- **Blog index:** H1, intro, post grid (cards: image, title, excerpt, link), categories, CTA; no invented posts or dates.
- **Legal (Privacy/Terms):** live legal wording verbatim unless the owner says otherwise; invent no policy terms; TOC from the H2s; "Last updated" date from the file; index, follow; CTA in the dark band only.

## Quality manager section

- **The structure check (structure and tokens):** header and footer exact to the client kit, including the nav + click-only dropdown pattern; one H1; heading order; scoped CSS only; per-device spacing; buttons; forms; every value traces to a Style Sheet token. The structure check fails any fixed height on an arch (CSS read). (#76ds)
- **The visual check (visual hierarchy):** hero weight, section density, CTA consistency, supporting content around map and FAQ; every dark-band text colour checked in pass 1. The visual check renders 1280/1024/768/390, reports width, height and ratio for each frame, and fails any frame outside its ratio range. (#76ds)
- **Compliance:** em accents, Sources placement, placeholders, live-wording share, no invented facts, {{COMPLIANCE_CLASS}} rules; fix requests are checked against the owner's logged calls.
- Client leak check (#76am): flag as MATERIAL any value that belongs to a different client; full list in Kit §11.

## How to start a new client

1. The owner says go; open a Board tab and a client rules file (`<client>/RULES.md`).
2. Send the Client Style Sheet intake; the owner or the client fills every token. Gaps stay "not in file" and go on the owner-call list.
3. Set {{PFX}} = the client's 2–3 letter code plus a dash (e.g. ab-), and confirm that {{NAV_MENU_ID}}, {{LOGO_MEDIA_ID}} and {{BOOKING_URL}} exist on the client site. BLOCKING: {{NAV_MENU_ID}}, {{NAV_DROPDOWN_BG}}, {{NAV_DROPDOWN_BORDER}}, {{NAV_DROPDOWN_SHADOW}} and the dropdown link colours are filled before the first build; no neutral defaults ship.
4. Build the client header and footer kit from Kit Rules §6–7 using the tokens; the owner imports it once; the checker checks it at 1280/1024/768/390.
5. Make a keyword map and page list (Board) with page types from the modules above.
6. Start a client Master Guide holding only the client's own values and lessons; this General guide stays the base.
7. Run the first page through the step order; collect all the owner calls in one batch before the prompt writer.

EVERY CLIENT HAS ITS OWN MASTER GUIDE: at intake, create the client's master guide from the client master guide template (Notion is the source); the general guide holds client-neutral rules only. TEST: PASS = the client has a master guide made from the template before its first page prompt; FAIL = none.

## Owner calls (owner decision, #76ao)

1. Breakpoints: Elementor's 1024/767 for every client; {{BP_TABLET_MAX}} and {{BP_MOBILE_MAX}} are fixed constants, not Style Sheet tokens.
2. Class prefix: the client's 2–3 letter code plus a dash (e.g. ab-).
3. Nav tokens are REQUIRED before the first build; no neutral defaults ship (blocking check in the new-client checklist and the Template self-check).
4. Default spacing scale: one generic scale for clients with no style guide (Kit Rules §4), approved by owner decision as the default for clients with no style guide (#76aq).
5. Landing pages keep the main nav.
6. Live-wording floor {{ORIGINAL_SHARE_MIN}} and Sources trigger {{SOURCES_TRIGGER}} are set per client in the Style Sheet.
7. Default disclaimers for the legal and financial classes: Kit Rules §9, approved by owner decision as drafted, keeping {{STATE}} (#76aq). Medical is unchanged.

## Merged lessons (#76ao)

- Live-wording tags: every dictated line is LIVE (verbatim, with its URL), LIVE (UNVERIFIED) (fallback when the live site can't be opened), REWORDED (listed R1..Rn, needs approval), GUIDE (kit or guide wording already sourced) or NEW (needs approval). Split mixed lines into spans.
- Live-wording count: characters of the visible page text in the final JSON (no schema or CSS; collapsed accordion and inactive tab text included). Report the headline share, the share without headings and the share without GUIDE lines, with the arithmetic. Below the floor: say so, never rewrite frozen copy to reach it, and list it for the owner.
- Recurring fixes to prevent in the prompt: loose vertical gaps and oversized section or strip padding (use the tokens or the Default scale); dividers in icon lists or strips; placeholder or CDN images; empty footer nav menus; image slots that should be video; lopsided side-by-side blocks (go full width and centred); extra kit CSS blocks or generated class names.
- Kit placeholders are filled in the build (phone, button label and link, address, hours in the client's format). The header booking button links to {{BOOKING_URL}}, never "#".
- Hero: at least two buttons (primary booking plus a secondary outline button to an anchored section).
- Icon strips are sized for reading, items never touch, no dividers, centred on phone.
- Wherever photos will go, each slot is a framed container with its own scoped class; lists of areas or services with photos use a static card grid.
- Blog posts may skip photo captions when {{CLIENT}} approves (client exception to the every-picture-gets-a-caption rule); service pages and hubs keep captions.
- No visible placeholder text (brackets, TBD, "not in file") on a built page once the owner asks for copy; written replacements are NEW lines limited to process statements, tagged and listed for approval.
- Sources: one entry per source actually used, label linked to its URL, in page order; the client's own pages are not sources, and a cited source does not make a line LIVE.
- Reviews: keep a reviews section on most pages. Video: hub pages (named per client) get one.
- Multi-card sections: choose slider, tabs or static grid per section for design and SEO, and say why in the brief; no back-to-back repeats. Sliders with more than 4 cards get arrows and a progress bar. Card titles are H3 in real widgets with real links; tab titles and eyebrows are divs; tabs become an accordion on phone.
- Before/after results: a tabs pattern, one tab per category; pairs stack Before above After on phone; one unique frame class per pair; slots IMG-[page]-BA-[tab]-[n]-before/after stay empty until consented photos arrive.
- Card rows: cards in a row are equal height (align-items: stretch), with buttons aligned at the bottom.
- Text-link buttons (standard): underlined text-link buttons use line-height 1.3 and bottom padding in em so the underline scales. (numbers: team spec)
- Underlines (#76di (RULES L262 / UPFRONT L180), standing, every future page): underlines sit cleanly below the text and never cut into or overlap the letters (text-underline-offset 5px (fixed) + text-decoration-skip-ink: auto, or a padded border-bottom/background underline) (offset fixed at 5px by #76dl, RULES L265 / UPFRONT L183, owner decision); checked on every page at 1280/768/390. (General)
- Hero containment at tablet: overflow-x clip only, offsets inside the side padding. List every radius-0 exception.
- Forms: name the widget and the recipient in the brief (or mark the recipient a placeholder); check field contrast before handoff.
- Claude cannot render: render-dependent checks are "UNVERIFIED: not rendered", never PASS; the builder never changes a frozen value to make something fit.
- Frozen is not approved. A frozen heading that breaks the em rule is built as given, reported as an exception and listed for the owner with an alternative.
- Prompts use plain ASCII notation; only page copy may use the client's listed special characters. A prompt without a checker-passed brief says "pre-brief draft" in its first line.
- The structure writer flow check also covers: no two adjacent sections share a layout, a booking button sits between the hero and the dark CTA, and every image slot has a home in the outline.
- Checkers (rules injector, the structure check, the visual check, Compliance) return lists and write nothing; checklist ticks cite a prompt line; only the main session writes to Notion or Drive, after the owner approves.
- JSON compares: exports drop default values and element IDs change on import, so match elements by title and order. The owner's finished JSON is the source of truth; the finished-JSON log always fills the Version field.
- Meta titles and descriptions are approved by the client or the owner; only the owner publishes.
- Token picks are never labelled a checker ruling; a colour change goes on the owner list.

## Arch and image-frame proportions (#76ds)

#76ds (standing). Set every frame's shape with aspect-ratio only; never a fixed pixel height or a --fr-h variable. The ratio stays the same at desktop, tablet and phone.

Hero width (#76ee, NEW-1): desktop 45%; tablet 100% of the column, no cap; phone 86%, max 420px, centred.

- #76ee (tablet hero image only): Tablet (1024–768) hero image = 100% of the content column, no max-width cap. Section and other image frames stay 86%, max 420px on tablet. Phone stays 86%, max 420px, centred; desktop stays 45% (36–45% allowed). TEST: PASS = tablet hero image 100% width with no cap, and section/other image frames still 86% max 420px; FAIL = tablet hero still 86%/420, or a section/other image frame changed from 86%/420.
- **Batch quality:** one page per chat, measure frames with aspect-ratio, never fixed heights.

| Item | Value | Width/scope |
| --- | --- | --- |
| 1. Photo frame shape | aspect-ratio only; never a fixed pixel height or --fr-h. The ratio stays the same at every width. | Every frame, every width |
| 2. Hero arch | aspect-ratio 3/4 (0.75). Allowed photo ratio 0.70 to 0.80 at every width. Never wider than tall. | Every width |
| 3. Section arch or portrait | Photo ratio 0.75 to 0.80 (3/4 or 4/5); measured on the whole frame box (offset and caption included) 0.70 to 0.82. | Every width |
| 3. Wide frame | Photo ratio 1.25 to 1.60; measured on the whole frame box 1.15 to 1.75 at every width. 16:9 only for video or a graphic. | Every width |
| 4. Tall-arch floor | An arch frame is never shorter than 1.25 times its own width (photo ratio 0.80 or lower). An arch or portrait frame wider than 600px that is under 800px tall is a violation. Never fix a short arch with a fixed height. | Every arch |
| 5. Width | Hero column 45% at desktop (36% to 45% is allowed). Tablet: hero 100% of the column, no cap; other frames 86%, max 420px, centred. Phone 86%, max 420px, centred. | Desktop / tablet / phone |
| 5. Exemptions from the cap | (a) Rows of three arches: each arch is a share of one row; its photo ratio must stay at 1.00 or lower at every width; new builds put aspect-ratio 3/4 on each arch; when arches 1 and 3 are hidden on phone the arch left must follow item 2. (b) Card and slider thumbnails (4/3), before/after pairs (1:1) and video (16:9): not arch frames, their own ratio stands. | Exempt from the 86%/420 cap |
| 6. Offset | Accent offset 22px at desktop and tablet, 14px on phone (22/22/14); radius 999px 999px 0 0 on the photo and the offset ::after. | Desktop / tablet / phone |
| 7. Caption | Below the frame, 14px desktop and tablet, 13px phone, inside the frame box; blogs exempt when {{CLIENT}} approves (#76dr). | Desktop / tablet / phone |
| 8. Spacing (targets ±12px) | Hero frame 44 / 24 / 24px above and 51 / 51 / 51px below. Section arch or portrait frame 67 / 44 / 36px above and 51 / 44 / 36px below. Wide frame 52 / 28 / 22px above and 85 / 24 / 25px below. | Desktop / tablet 1024 / phone |
| 9. Check | The structure check fails any fixed height on an arch (CSS read). The visual check renders 1280/1024/768/390, reports width, height and ratio for each frame, and fails any frame outside its ratio range. | structure check + visual check |

The structure check fails any fixed height on an arch (CSS read). The visual check renders 1280/1024/768/390, reports width, height and ratio for each frame, and fails any frame outside its ratio range.

## Inner-page hero framing (#76dv)

#76dv (RULES L276 / UPFRONT L194, standing; General; locked owner decision). Inner-page heroes use compact Contact-page framing, not Home-page framing.

- Model every inner-page hero on {{CLIENT}}'s live Contact-page hero: the same padding at desktop, tablet and phone (taken from the live Contact JSON); eyebrow, H1, lead and buttons; no min-height; the next section starts close underneath.
- The Home hero is Home-only. Never copy its size onto inner pages.
- A decorative wave or strip under the buttons may sit only as a short accent: never a bulky full-width 16:9 or Home-scale stage, and never a large empty band below the fold. The short-accent limit applies only to those decorative waves/strips, not to inner-page hero arches.
- Inner-page hero arches follow the existing arch-proportion rule (#76ds/#76dt). Compact Contact-page padding and no min-height still apply on arch pages.
- Applies to new inner pages; pages already built stay as built unless a later brief says otherwise. #76ds frame ratios still apply. (General)

## Dark CTA padding (#76dw)

#76dw (RULES L278 / UPFRONT L196, standing; General). Dark CTA padding is 16/14/12 top/bottom (desktop/tablet/phone) on every dark CTA, not a per-page exception. Sides stay 60/36/20. This is a standing exception to #76y section pad 25/25/25. TEST: every dark CTA band uses 16/14/12 top/bottom and 60/36/20 sides. (General)

## No address line in page CTAs (#76dx)

#76dx (RULES L279 / UPFRONT L197, standing; General). Changes #76v(4b) and #76ah(2): no address line appears in any page CTA. Do not use a ZIP-less short address line ({{CLIENT}} · city · street) in the CTA, and do not put a ZIP replacement there. The footer Visit (or equivalent) line keeps the full NAP with ZIP ({{ADDRESS}}). CTA order is now H2, text, Book button, phone, then hours if present; the address slot is withdrawn. The old CTA address colour no longer applies (there is no CTA address line); other CTA detail colours stand. TEST: no page CTA contains an address line; the footer still has the full NAP with ZIP. (General)

## Photo slots (#76dz, raises #76dy)

#76dz (standing; General). Every page has at least 2 framed photo slots, the hero plus one other section. Placeholders are fine (the builder swaps them) when {{CLIENT}} has not supplied photos yet. Do not add unused extra photo slots. The floor is 2; keep additional framed slots only when the structure needs them (for example a results gallery or a before/after). The hero slot keeps the #76dy/#76ds/#76dt arch (45% desktop / 100% of the column on tablet, no cap (#76ee) / 86% max 420 on phone, 3/4 ratio on the photo) inside the compact Contact-style hero (#76dv); the second slot is a framed photo in one body section (split text+image or a framed band, same frame CSS and #76ds proportions, never a full-width 16:9 stage) and is not in the hero or the CTA. Service pages and hubs keep captions; blogs stay caption-exempt (#76dr); legal pages (Privacy/Terms) are flagged to the owner rather than padded. Later pages include both slots from the start; pages already built stay as built unless a later brief says otherwise. TEST: every page has >=2 visible framed photo slots (hero + 1 other section), placeholders allowed, none unused beyond 2; keep more only when the structure needs them. (General)

## NEW: hero, header, frame style, receipts, JSON

Standing rules from owner decision. Full text lives in `RULES.md`; this guide keeps the General short form with tokens. The numbered lines above are not edited.

- NEW-1 (RULES L284; owner decision, standing; General): hero photo on tablet and phone, one spec for every client. Ratio 3/4 (0.70-0.80 allowed) at every width; no height, min-height or max-height in px, vh or --fr-h on the photo or its frame; object-fit cover; one focal point (default 50% 50%). Tablet (1024 to 768): frame 100% of the content column with no max-width cap, photo under the text. Phone (767 and below): 86% wide, max 420px, centred, photo under the text. Desktop (1025 and up): photo column 36-45% of the hero row. Override per client with blueprint/client.json key hero_mobile (ratio, tablet_width, phone_width, phone_max_width, desktop range); defaults are tablet 100% and phone 86% / 420px. The frame shape comes from {{FRAME_STYLE}} (NEW-3), never from these numbers. The tablet width replaces the tablet 86% / max 420px of #76ds item 5 and #76dt for the hero photo. Existing finals are reported against this rule, not redone; it applies to every new build and any page opened for a fix. TEST: `python check_hero_mobile.py {client} {page}`.
- NEW-2 (RULES L285; owner decision, standing; General): header on tablet (1024 to 768) is fixed and identical on every page: static, padding 16/36/16/36, one wrapping row with logo left, phone + Book CTA right, 44x44 hamburger on the same row, menu hidden until opened then full width on its own row below; logo 84px wide. Desktop 1025 and up: padding 18/60/18/60, logo 110px, hamburger hidden. Phone 767 and below: padding 14/20/14/20, logo 72px, CTA hidden, hamburger kept. No page-level or Elementor header override. TEST: `python check_header_tablet.py {client} {page}`.
- NEW-3 (RULES L286; owner decision, standing; General): the arch is not universal. Every client has a frame_style token (blueprint/client.json key frame_style; template switch {{FRAME_STYLE}}): arch, rect, rounded, circle or none. Unset or unknown = rect (arch off). arch is on only for clients whose style is arch (beauty and similar); rounded uses the client {{RADIUS}}; circle is for portrait or avatar frames only; none = no frame box, no offset ::after, no radius. Photo ratio, width, no-fixed-height and centring (NEW-1) hold for every style. Read every arch line in this guide as "when frame_style=arch". No skeleton, kit, brief or prompt names an arch for a client whose frame_style is not arch. TEST: `python check_frame_token.py {client} {page}`.
- NEW-4 (RULES L287; owner decision, standing; General): receipts are never overwritten. Every script writes a new dated receipt `Clients/<client>/receipts/<page>__<script>__YYYY-MM-DD.json` (add the time if that name exists); old undated receipts are kept as they are; readers use the newest dated receipt; a re-run is a new receipt.
- NEW-5 (RULES L283; owner decision, standing; General): source page JSON files are pretty-printed: UTF-8, 2-space indent, one setting per line, stable key order, no minified one-liners. Google reads the rendered page, not the source JSON. Minify only as an optional last step before import, never in the source file.

## Closeout lessons

- Video-frame pattern (the only allowed overhang): frame margin 0 auto; margin-bottom equals the ::before offset at each breakpoint; the next gap is measured from the offset edge; the note sits directly in the video section, with no extra container and no padding-top.

## One-shot prompt lessons (from a client hub prompt that the owner built in one Claude round; written from the prompt alone, the finished build is not in file yet)

- (1) Revise diff-only after every checker result (#76by(3)): change only the failed or newly ruled lines, keep each version's backup and md5, log the diff hunks, and say "nothing else changed" in the receipt. (General)
- (2) Put every page string in the prompt word for word: {{COPY_STRINGS}}, every heading with its em, every alt. Check them by script against the brief before the build, and tell Claude to build in ONE round from that copy only. (General)
- (3) End the prompt with a self-check that uses exact counts: headings per level, {{BOOK_BUTTON_COUNT}} booking buttons → {{BOOKING_URL}}, one schema block under the ~54-line cutoff, citation and source counts. (General)
- (4) Sync prompt Docs as plain text, never rendered markdown. Re-export after each sync and require an N/N line match, so literal `<em>`, the JSON-LD `<script>` and `<br>` survive. (General)
- (5) For a sourced page, start from a checker-passed sourced-format prompt {{SOURCED_SKELETON}}, using its format and rule wording only and none of its content (#76bw pattern). (General)

## Ship checklist (#76bm, owner decision)

- (1) Every page and fix: click Update, clear the cache, then check the live page with a cache-buster. (General)
- (2) No visible build or process notes in visible text or schema (e.g. "not in file", source or keyword notes, rule numbers, agent or file names). (General)
- (3) No punctuation inside link URLs (e.g. a trailing period or quote in the href); every href returns 200. (General)
- (4) One site-wide business schema only (LocalBusiness or the {{COMPLIANCE_CLASS}} variant, with {{ADDRESS}}, {{PHONE_DISPLAY}} and {{HOURS}}); no per-page duplicates. (General)
- (5) Hours read {{HOURS}} everywhere: visible text, footer, every schema node and the SEO plugin. (General)
- (6) No {{BANNED_TERMS}} in visible text or schema; swap them per the client's approved-wording list. (General)
- (7) Schema in an HTML widget stays under the ~54-line cutoff; otherwise use a no-cutoff method. (General)
- (8) The standard Upfront kit includes a WebP converter plus a cache plugin. (General)

## Header menu, copyright and privacy standard (#76cb, owner decision, all Upfront sites)

- (1) New websites: header menu buttons use the current header standard, arrows + click-to-open, NEVER hover-open (hover causes problems). Bottom/footer button menus are low priority: keep the current ones. (General)
- (2) The results copyright line {{COPYRIGHT_LINE}} is a cross-site standard in every footer; its wording may change after the owner checks it with the client, and until then the current placeholder stays. (General)
- (3) The "Privacy Policy" link to {{PRIVACY_URL}} is kept on every site. (General)

## Build lessons from a built-page check (all clients)

Applies to every new prompt and every build check. (General)

- (1) NO DEAD SPACE BESIDE A PHOTO FRAME: a text column next to an empty or optional photo frame leaves dead space. Facts and spec cards go in their own full-width container (width 100%, padding 0, direction column) ABOVE the text + photo columns row, never inside the text column. The columns row uses align-items center on desktop (1025 and up), with about a 57% text column and a 40% photo frame on desktop; the frame keeps its own aspect ratio. Tablet and phone stay stacked. Scope: applies to new prompts and builds; a built page changes only when the owner picks it (per client RULES); not service-overview sliders or scrollers. TEST: PASS = facts/spec cards are a full-width sibling above the columns row, the columns row is align-items center with about 57% / 40% at desktop, tablet and phone are stacked, and a render at 1280/1024/768/390 shows no empty band beside the frame. FAIL = facts inside the text column, another align-items, another desktop split, or dead space in the render. (General)
- (2) STEP AND CARD GRIDS LOOK COMPLETE AT ANY CARD COUNT, including when some steps are held: use a centred grid with capped columns, grid-template-columns repeat(n, minmax(0, 460px)) (n = cards per row), justify-content center, align-items stretch for equal heights, gap {{GAP_SCALE}}. When page CSS controls the grid, set the columns there; Elementor widths on those cards do nothing. Put ONE CTA centred under the grid. Phone is one column. The section H2 centring is optional (the owner's call); not a PASS/FAIL item. Scope: applies to new prompts and builds; a built page changes only when the owner picks it (per client RULES); not service-overview sliders or scrollers. Step grids and static card grids only. TEST: PASS = capped repeat(n, minmax(0, 460px)) with justify-content center and align-items stretch, equal card heights, complete-looking with held steps removed, one centred CTA under the grid, one column on phone. FAIL = left-aligned or full-stretch grid, unequal heights, or a left-aligned CTA. (General)
- (3) NO ADDED WORDING (HARD RULE): no acronym expansion or added terms; client-banned terms per client RULES. Claude builds only the words in the prompt: no new word, phrase, acronym expansion or parenthetical. The checker greps the built-JSON text against the prompt text. TEST: PASS = 0 new words, phrases or acronym expansions in the built-JSON copy that are not in the prompt (grep; includes every acronym and every parenthetical) and 0 hits for the client's banned terms. FAIL = any new word, phrase or expansion not in the prompt, or any banned-term hit. (General)
- (4) EVERY PACK NAMES THE IMAGE FOR EVERY PHOTO FRAME: the pack tells the owner exactly which image to select in each photo frame (frame id, image name or media id), so no frame ships blank. A frame with no image in file is listed by id as "not in file", never skipped. TEST: PASS = one pack row per photo frame in the JSON, each with a frame id and an image name or media id (or "not in file"). FAIL = a frame missing from the pack or a row without a frame id or image name/id. (General)

## Sourced medical, med spa and health pages (new pages and blogs)

"This standard" = the research, sourcing and internal-linking depth of the benchmark sourced page named in the client RULES. Applies to every new sourced medical, med spa or health service page and blog. "New" means any page or blog not live yet, including pages already queued as new and fully sourced. (General)

- (1) NEW SOURCED PAGES MATCH THE BENCHMARK PAGE: every new sourced medical, med spa or health service page and blog meets the research, sourcing and internal-linking depth of the benchmark sourced page named in the client RULES. Pages and blogs already live are exempt, stay as they are and are never reworked, re-sourced or re-linked under this entry. Supersedes nothing: the on-page Sources rules (Sources section above the footer, em heading) stay as they are. Does not authorize the word "research" on any page; the client RULES word bans govern. (General)
- (2) THE CLIENT RULES NAME THE BENCHMARK AND ITS COUNTS: the number of numbered Sources entries, the mix of source types, described only, with no minimum per type (journal papers, regulator or government sources, maker or primary pages, clinical reference pages), the inline citation count and format, the in-copy internal link count with the number of distinct target pages, and the FAQ count with how many answers cite. These counts are a benchmark, not a hard floor; narrower topics can go lower. Any count not in the file is written "not in file", never invented. If a client RULES names no benchmark page, ask the owner before building. (General)
- (3) TEST: PASS = a count run on the built JSON (not by eye) shows each new page or blog matches the benchmark depth in the client RULES, or states why the topic is narrower (owner decision): numbered Sources entries, each a real URL; source-type mix, described, with no minimum per type; inline cites, with every Sources entry cited at least once and each cite linking to its entry; in-copy internal links to at least the benchmark number of distinct existing pages; FAQ Q&As, with every answer making a sourced claim citing. A shortfall is allowed when the page caveats list it and state why the topic is narrower, and the checker notes it for the owner; never pad with invented or non-real sources. FAIL = any count below its benchmark with no caveat stating why the topic is narrower, an uncited or non-real source, a stated count that does not match the count run, an FAQ answer making a sourced claim with no cite, or a live page or blog reworked under this entry. (General)
- (4) THE BENCHMARK IS THE FIXED, APPROVED VERSION: "this standard" means the depth of the fixed benchmark page the owner picked as final; the client RULES name its built file and md5, and earlier builds of that page are not the benchmark. TEST: PASS = the depth check names the approved build file and md5 from the client RULES; FAIL = it uses an earlier build, or no named file.
