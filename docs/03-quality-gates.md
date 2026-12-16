# Quality gates

Rule ids written as #76xx or NEW-<n> point to a private client RULES file that public readers cannot open; each playbook states the rule text itself.

This playbook lists every check a page passes, what each check verifies, and the PASS / FAIL test as the source files state it. The quality manager owns all gates and sends the work to its checkers. The builder never grades its own work (see [Roles and separation of duties](02-roles-and-separation.md)).

Sources: General Master Guide (§Process, #76cj, §Quality manager section, §Arch and image-frame proportions, #76dv, #76dw, #76dx, #76dz, §Build lessons, §Sourced medical, med spa and health pages, §Ship checklist), Kit Rules (§4, §5, §8, §11, §13–§15), the structure checker's checklist.

## When each gate runs

| Gate | When | Who | Pass bar |
|---|---|---|---|
| Pre-build check | On the full prompt, before the build | Quality manager, with the structure checker, the visual checker and the compliance check | No more than 3 material deviations; at most 3 passes, then escalate. A new-page PASS needs both the structure checker list and the visual checker list, and the receipt names both verdicts (#76cj) |
| Post-import check | On the owner's built JSON | Quality manager; the visual checker checks each built page before Done (#76cj amend) | As for the pre-build check |
| Fast lane | Small fixes only: 5 items or fewer, no new copy, no rule change | Quality manager, diff only | The structure checker and the visual checker are skipped; only the flagged lines are diffed |
| Guide and closeout changes | Every guide update | Quality manager checks the guide keeper's change | Same checks as pages |
| Ship checklist | On the live page | The owner | All 8 items hold |

**Severity.** Each finding is Blocker, Material or Minor; Minor never fails a check. "not in file" is not a pass and is not an invented value. (the structure checker's checklist.)

## Gate 1: Structure and tokens

The structure checker reads the page JSON (or the prompt, on a pre-build pass), the foundation file, the client RULES file and the locked skeleton pin. Each item is PASS, FAIL or "not in file". Pass bar: **0 Blocker and 0 Material**. (the structure checker's checklist.)

| # | Verifies | PASS when |
|---|---|---|
| G1 | Heading tags | One H1; no skipped level; every heading widget sets its heading level explicitly |
| G2 | Body copy and labels | No body prose in a bare div or span; no eyebrow or label set as a heading |
| G3 | CSS scope | Every page rule starts from the page wrapper class {{PAGE_CLASS}}; no unscoped html, body or :root |
| G4 | Colours and fonts | Every hex in the JSON is in {{PALETTE_FILE}}; if that file is missing, record "not in file" and invent no list |
| G5 | Container names | Every container has a title or custom name |
| G6 | Photo frame shape in CSS (when frame_style is arch) | No fixed pixel height and no height variable on an arch or portrait frame; aspect-ratio only |
| G7 | Photo frame ratios and widths in CSS (when frame_style is arch) | CSS values match the arch rule: hero 3/4; section arch 0.75–0.80; wide frame 1.25–1.60; an arch is never shorter than 1.25× its width. Hero width: desktop column 45%; tablet (1024 to 768): hero 100%, other frames 86%/420 (owner decision); phone hero 86%, max 420px, centred. Measured sizes belong to the visual checker |
| G8 | Underlines | Every underline is a 5px offset with skip-ink auto, or a padded border-bottom or background underline |
| G9 | Booking explanation | When the client has deposit terms, the page uses only the client's {{DEPOSIT_TERMS}} slot, with no other amounts or terms. There is no standard deposit sentence for all clients |
| G10 | NAP, hours and prices | Every phone, address, hours and price string equals its foundation token, or is marked not in file |
| G11 | Valid page JSON | The file parses and its content is a non-empty element list |
| G12 | Pinned rule files | The rule files and the locked skeleton match their pinned checksums; a missing file is a Blocker |
| G13 | Header and footer | Header and footer JSON match the kit pin, or "not in file" |
| G14 | No dead space beside a photo frame | Facts and spec cards sit in a full-width container above the text + photo row; the row is align-items center at about 57% / 40% on desktop; tablet and phone stacked; a render at 1280/1024/768/390 shows no empty band beside the frame |
| G15 | Step and card grids | Capped columns repeat(n, minmax(0, 460px)) with justify-content center and align-items stretch; equal card heights; complete-looking with held steps removed; one centred CTA under the grid; one column on phone |
| G16 | No added wording | 0 new words, phrases or acronym expansions in the built copy that are not in the prompt (grep, including every acronym and parenthetical), and 0 hits for the client's banned terms |
| G17 | Photo-frame pack | One pack row per photo frame in the JSON, each with a frame id and an image name or media id (or "not in file") |

Severity notes for G14–G17 (the structure checker's checklist): added wording (G16) on a landing, ad or funnel page is a Blocker and Material on a service page or blog; a missing pack row (G17) is Material at prompt stage and Minor at built stage when the owner picked the photo; G15 section-heading centring is not a finding.

The checklist marks G1–G4, G11 and G12 as scriptable now. Its summary lists G5–G10 and G13 as "script missing"; the G14–G17 rows also say "script missing".

**Two pass bars.** the structure checker bar (0 Blocker and 0 Material on its own list) and the page bar (stop at more than 3 material deviations on the merged list) are written separately in the sources; how they combine is not in file.

**Loop.** Every FAIL fixed by hand is logged in the lessons ledger and gets a rule plus a script check in the same wave; a new check is added to this table as a new G number. See [Self-improvement loop](06-self-improvement-loop.md).

## Gate 2: Visual hierarchy

The visual checker renders the page and judges it. (General Master Guide, §Quality manager section; Kit Rules §11.)

- Hero weight compared with earlier pages, section density, CTA consistency, supporting content around the map and FAQ.
- Every text colour on every dark band is checked in pass 1, each with a token or rule source.
- Renders at 1280 / 1024 / 768 / 390, reports width, height and ratio for each frame, and **fails any frame outside its ratio range**.
- Underlines never cut into letters, checked at 1280 / 768 / 390.
- No horizontal overflow, overlap or clipping; hero text above the fold at 1280×800 and 390×844 (Kit Rules §4).

### Photo frame ratios the visual checker measures (when frame_style is arch)

| Photo frame | Allowed ratio |
|---|---|
| Hero arch | Photo 0.70–0.80 at every width; never wider than tall |
| Section arch or portrait | Photo 0.75–0.80; whole frame box 0.70–0.82 |
| Wide frame | Photo 1.25–1.60; whole frame box 1.15–1.75; 16:9 only for video or a graphic |
| Tall-arch floor | Never shorter than 1.25× its own width; an arch wider than 600px that is under 800px tall is a violation |

**Hero width (settled).** The tablet ruling covers the tablet **hero** image only.

- Tablet (1024 to 768): hero 100%, other frames 86%/420 (owner decision). The hero has no max-width cap.
- Section and other image frames: stay 86%, max 420px.
- Phone hero: 86%, max 420px, centred.
- Desktop hero column: 45%.

(the structure checker's checklist, G7; owner decision.)

Exempt from the width cap: rows of three arches (photo ratio 1.00 or lower), card and slider thumbnails (4/3), before/after pairs (1:1) and video (16:9). (General Master Guide, §Arch and image-frame proportions.)

## Gate 3: Compliance

(General Master Guide, §Quality manager section; Kit Rules §5, §9, §11.)

- Each H1–H3, Sources included, has an accent on 1–2 meaningful words; never a pronoun or filler.
- Sources section directly above the footer whenever anything is researched.
- No visible placeholders (brackets, TBD, "not in file") once the owner asks for copy.
- Live-wording share on rebuilt pages is at least {{ORIGINAL_SHARE_MIN}}; report the headline share, the share without headings and the share without guide lines, with the arithmetic. Below the floor: say so and list it for the owner; never rewrite frozen copy to reach it.
- No invented NAP, prices, stats, reviews, results, timelines or credentials. No {{BANNED_TERMS}}, no absolutes ("guaranteed", "proven", "exclusive").
- {{COMPLIANCE_CLASS}} rules: medical adds {{DISCLAIMERS}} and results only with consent; legal and financial use the default disclaimers in Kit Rules §9 when {{DISCLAIMERS}} is blank.
- Fix requests are checked against the owner's logged calls.

## Gate 4: Previous-client leak check

In any build for a new client, the checkers flag as MATERIAL any value that belongs to the first client the kit was built from: its colours, fonts, logo media IDs, name, phone, address, domain, booking links, nav menu ID, class prefix or copy. The full list is in Kit Rules §11 and is not repeated here because it is client detail.

## Standing page tests (each a PASS / FAIL line in the General Master Guide)

| Rule | TEST |
|---|---|
| Dark CTA padding (#76dw) | Every dark CTA band uses 16/14/12 top/bottom and 60/36/20 sides |
| No address in page CTAs (#76dx) | No page CTA contains an address line; the footer still has the full NAP with ZIP |
| Photo slots (#76dz) | Every page has 2 or more visible framed photo slots (hero plus 1 other section), placeholders allowed, none unused beyond 2; more only when the structure needs them |
| Inner-page hero (#76dv) | Compact contact-page framing: same padding as the live contact hero, no min-height; the home hero is home-only. No TEST line is written for this rule in the source; this row is a summary |
| Heading sizes (Kit Rules §5) | H1 at least 2.2× the hero lead; each heading level at least 1.15× smaller than the level above, at every breakpoint |
| Accessibility (Kit Rules §8) | Body text 4.5:1, large text and UI borders 3:1; tap targets 44×44px at tablet and below, 24×24px on desktop; visible focus outline on every link and button |

## Sourced medical, med spa and health pages

Applies to every new sourced medical, med spa or health service page and blog. "New" means any page or blog not live yet. Pages already live are exempt and are never reworked under this rule. (General Master Guide, §Sourced medical, med spa and health pages; Kit Rules §15.)

The client RULES file names a benchmark page (its approved build file and checksum) and its counts: numbered Sources entries, source-type mix, inline citation count and format, in-copy internal links and distinct target pages, FAQ count and how many answers cite. The counts are a benchmark, not a hard floor; narrower topics can go lower.

- **PASS** = a count run on the built JSON (not by eye) shows the page matches the benchmark depth, or states why the topic is narrower; every Sources entry is a real URL and is cited at least once; each cite links to its entry; every FAQ answer that makes a sourced claim cites; the depth check names the approved benchmark build file and checksum from the client RULES.
- **FAIL** = any count below its benchmark with no caveat saying why the topic is narrower; an uncited or non-real source; a stated count that does not match the count run; an FAQ answer making a sourced claim with no cite; a live page reworked under this rule; or a check that uses an earlier build or no named file.
- If a client RULES file names no benchmark page, ask the owner before building.

## Ship checklist

Run on the live page by the owner. The eight items are listed in [Page pipeline, Stage 6](01-page-pipeline.md#stage-6-publish) and in Kit Rules §13.

## Not in file (this playbook)

- A TEST line for the inner-page hero rule (#76dv): not in file.
- A written pass bar for the visual checker as a count (the checklist gives one only for the structure checker): not in file.
- A written checklist file for the compliance check, like the structure checker's checklist: not in file.
- Scripts for G5–G10, G13 and G14–G17: not in file (the checklist marks them as missing).
- How the structure checker bar and the page bar combine: not in file.
