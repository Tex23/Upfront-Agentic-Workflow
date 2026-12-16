# Claude page prompt template (client-neutral)

## How to fill
- Copy this file once per page. Fill every {{TOKEN}} from the client's Style Sheet (brand, layout and business values) or from the review-passed structure brief for this page (page values; see STRUCTURE_BRIEF_TEMPLATE.md). A value you cannot source is written "not in file" in the Open questions and is never invented.
- Delete this How to fill section and everything above "PASTE INTO CLAUDE BELOW THIS LINE" before pasting. Lines marked (editor-only) are notes for the person pasting, never page text.
- If any BLOCKING token is blank ({{NAV_MENU_ID}}, {{NAV_DROPDOWN_BG}}, {{NAV_DROPDOWN_BORDER}}, {{NAV_DROPDOWN_SHADOW}}, or the dropdown link colours {{C_INK}} and {{C_ACCENT}}), stop: no neutral defaults ship.
- Breakpoints are fixed for every client: {{BP_TABLET_MAX}} = 1024 and {{BP_MOBILE_MAX}} = 767.
- Tokens (site and brand, from the Style Sheet):
  - {{CLIENT_NAME}}: business name. {{CLIENT_SLUG}}: short file-name slug. {{PFX}}: 2–3 letter class prefix (classes are {{PFX}}-<role>).
  - {{CITY_STATE}}: city and state. {{STATE}}: state name, used in disclaimers.
  - {{DOMAIN}}: the site domain. {{LIVE_SITE_URL}}: the live site the wording is traced to.
  - {{ADDRESS}}: full street address with ZIP. {{PHONE_DISPLAY}}: phone as shown. {{PHONE_TEL}}: phone digits for the tel: link. {{EMAIL}}: public email. {{HOURS}}: hours string, exact.
  - {{BOOKING_URL}}: the booking link. {{PRIMARY_CTA_LABEL}}: booking button label. {{SOCIAL_LINKS}}: social profile links. {{REVIEWS_SOURCE}}: where reviews come from. {{FORM_RECIPIENT}}: the address form leads go to.
  - {{EXCLUDED_SERVICES}}: services never named. {{BANNED_TERMS}}: banned words and their swaps. {{TONE}}: tone of voice.
  - {{COMPLIANCE_CLASS}}: medical, legal, financial or none. {{DISCLAIMERS}}: approved disclaimer lines.
  - {{ORIGINAL_SHARE_MIN}}: minimum share of live wording on rebuilt pages. {{SOURCES_TRIGGER}}: below this live-wording share a Sources section is required.
  - Colours: {{C_INK}} headings and nav; {{C_BODY}} body text; {{C_BG}} page background; {{C_BG_ALT}} alternate band; {{C_CARD}} cards and dropdown panel; {{C_ACCENT}} em, links and hover; {{C_BORDER}} borders; {{C_BORDER_STRONG}} rule lines; {{C_FRAME}} frame fill; {{C_SHADOW}} shadow; {{C_DARK_BAND}} dark CTA background; {{C_HEADING_ON_DARK}} heading on dark; {{C_ACCENT_ON_DARK}} em on dark; {{C_PHONE_ON_DARK}} phone link on dark (at least 4.5:1, separate from the em accent); {{C_TEXT_ON_DARK}} text on dark.
  - Type: {{F_HEADING}} and {{F_HEADING_WEIGHT}} heading font and weight; {{F_BODY}} body font; {{EM_STYLE}} heading accent style; {{T_H1}}, {{T_H2}}, {{T_H3}}, {{T_H4}}, {{T_LEAD}}, {{T_BODY}}, {{T_NAV}} sizes, each desktop/tablet/phone px.
  - Layout: {{CONTENT_WIDTH}}; {{SPACE_SECTION}} section padding top and bottom D/T/M; {{SPACE_SIDES}} side padding D/T/M; {{GAP_SCALE}} gap scale (blank = Default scale in 6.3); {{RADIUS}}; {{FRAME_STYLE}} arch, rect, rounded, circle or none (unset = rect); {{FRAME_OFFSETS}} frame offsets D/T/M; {{HERO_TABLET_WIDTH}} (default 100% of the column, no max-width cap); {{HERO_PHONE_WIDTH}} (default 86%, max 420px, centred).
  - Buttons: {{BTN_PRIMARY}}, {{BTN_SECONDARY}}, {{BTN_ON_DARK}}, {{BTN_HOVER_RULE}}.
  - Nav: {{NAV_MENU_ID}} menu id; {{NAV_DROPDOWN_BG}}, {{NAV_DROPDOWN_BORDER}}, {{NAV_DROPDOWN_SHADOW}} dropdown panel values.
  - Logo: {{LOGO_MEDIA_ID}}, {{LOGO_URL}}, {{LOGO_ALT}}.
  - Footer: {{COPYRIGHT_LINE}} results or copyright line; {{PRIVACY_URL}} Privacy Policy page.
  - {{LEAK_LIST}}: every other client's values that must not appear.
- Tokens (this page, from the structure brief):
  - {{PAGE_NAME}}: page name. {{PAGE_SLUG}}: slug, used in the wrapper class and file name. {{PAGE_TYPE}}: home, service, landing, about, contact, FAQ, blog index or legal. {{LIVE_PAGE_URL}}: live URL, or "new page".
  - {{KIT_JSON_LINK}}: link to the client kit JSON (header, footer, CTA, frames). {{REFERENCE_PAGE_JSON_LINK}}: newest finished page JSON for this client, or "none".
  - {{MAIN_KEYWORD}}, {{SECONDARY_KEYWORDS}}, {{DO_NOT_TARGET}} (sibling pages' main keywords). {{SEO_TITLE}} and {{META_DESCRIPTION}} (155 characters or fewer), from the client keyword map or "not in file".
  - {{H1}}: the H1 with its em tags. {{SECTIONS}}: the full section list pasted from the brief. {{FAQ_ROWS}}: the FAQ table from the brief. {{KEYWORD_SPOTS}}: one named spot per secondary keyword, or "not placed". {{REWORDED_LINES}}: R1..Rn, live line to page line.
  - {{IMAGE_SLOTS}}: the picture rows from PICTURE_BRIEF_TEMPLATE.md. {{PHOTO_FRAME_PACK}}: one row per photo frame with its frame id and the image to select, or "not in file".
  - {{DEPOSIT_TERMS}}: the deposit terms exactly as the client's rules state them, and where they may appear, or "none". There is no standard deposit sentence.
  - {{BOOK_BUTTON_COUNT}}: number of booking buttons. {{HEADING_COUNTS}}: headings per level. {{SOURCE_COUNT}}: numbered Sources entries. {{CITE_COUNT}}: inline citation count. {{SCHEMA_BLOCK}}: the page JSON-LD from the brief, or "none". {{LOCKED_EXTRA}}: other items the owner locked, or "none".

________________
PASTE INTO CLAUDE BELOW THIS LINE

## 1. Role and goal
You are the page builder. Build ONE importable Elementor page-template JSON for the {{CLIENT_NAME}} {{PAGE_NAME}} page ({{CITY_STATE}}). Build only this page, and only from the inputs below, in ONE round. Do not publish. Ask only about missing facts. Never invent a fact. Write "not in file" in your Open questions for any gap; it never appears on the page.
Do not expand acronyms or add any words, terms or claims that are not in this prompt.

## 2. Attach first
- The client kit JSON (header, footer, CTA, frames): {{KIT_JSON_LINK}}. Match its structure, version and widget settings. If it is missing, stop and ask for it.
- Optional: the newest finished page JSON for this client: {{REFERENCE_PAGE_JSON_LINK}}.

## 3. Page facts
- Main keyword: {{MAIN_KEYWORD}}. Secondary keywords: {{SECONDARY_KEYWORDS}}. Do not target (sibling pages): {{DO_NOT_TARGET}}.
- Slug: {{PAGE_SLUG}}. SEO title: {{SEO_TITLE}}. Meta (155 characters or fewer): {{META_DESCRIPTION}}.
- Page type: {{PAGE_TYPE}}. Live URL: {{LIVE_PAGE_URL}}.
- Booking: every booking button links to {{BOOKING_URL}} with the label {{PRIMARY_CTA_LABEL}}.
- Deposit: {{DEPOSIT_TERMS}}. Use only these terms, only where the brief places them; no other amounts or terms.
- Name, address and phone: {{CLIENT_NAME}}, {{ADDRESS}} · {{PHONE_DISPLAY}} (tel:{{PHONE_TEL}}) · {{HOURS}}. Excluded services: {{EXCLUDED_SERVICES}}.
- Compliance class: {{COMPLIANCE_CLASS}}. Disclaimers: {{DISCLAIMERS}}. If the class is legal or financial and {{DISCLAIMERS}} is blank, use the default below.
- Legal default disclaimer: "The information on this website is general information, not legal advice. Contacting {{CLIENT_NAME}} through this site does not create an attorney-client relationship. Past results do not guarantee a similar outcome. Attorney advertising in {{STATE}} where required."
- Financial default disclaimer: "The information on this website is general information, not financial, investment or tax advice. {{CLIENT_NAME}} does not guarantee any result, and past performance does not predict future results. Speak with a qualified professional licensed in {{STATE}} about your own situation."
- Site: {{DOMAIN}}; live site {{LIVE_SITE_URL}}; email {{EMAIL}}; socials {{SOCIAL_LINKS}}; reviews {{REVIEWS_SOURCE}}; form recipient {{FORM_RECIPIENT}}.

## 4. Structure (pasted from the structure brief, unchanged)
- Exactly one H1: {{H1}}. It contains the main keyword. H2 to H4 follow in order with no skipped levels; set every heading tag explicitly. No H5 or H6.
- Block 0 is the client header kit. Blocks 1..n come from the brief. The last block is the client footer kit.
- Name every container exactly as written below (its Navigator name). For each block: container names, frame class .{{PFX}}-frame-{{PAGE_SLUG}}-<slot>, eyebrow, heading text with its em words, copy quoted word for word, CTA and target.
{{SECTIONS}}
- FAQ (# | question | answer, word for word | keyword note):
{{FAQ_ROWS}}
- Keyword spots: {{KEYWORD_SPOTS}}
- Reworded lines: {{REWORDED_LINES}}

## 5. Picture placeholders
- Every image slot is an Elementor Image widget (never a background image) in its named container, wearing its own frame class, with a clean, swappable placeholder, and its title and alt set to the slot name until the real image is chosen. Slot | block | shot | orientation:
{{IMAGE_SLOTS}}
- Pack: every photo frame is listed with its frame id (container or widget id and frame class) and the image name or media id to select. A frame with no image in file is listed as "not in file", never left out:
{{PHOTO_FRAME_PACK}}

## 6. Design tokens (use only these values)
### 6.1 Colours and type
- Colours: ink {{C_INK}}, body {{C_BODY}}, background {{C_BG}} / {{C_BG_ALT}}, card {{C_CARD}}, accent {{C_ACCENT}}, borders {{C_BORDER}} / {{C_BORDER_STRONG}}, frame {{C_FRAME}}, shadow {{C_SHADOW}}.
- Dark band {{C_DARK_BAND}}: heading {{C_HEADING_ON_DARK}}; em {{C_ACCENT_ON_DARK}}; phone link {{C_PHONE_ON_DARK}} (at least 4.5:1 on {{C_DARK_BAND}}; hover {{C_HEADING_ON_DARK}}, also at least 4.5:1); text {{C_TEXT_ON_DARK}}.
- Type: headings {{F_HEADING}} {{F_HEADING_WEIGHT}}, body {{F_BODY}}, em {{EM_STYLE}}. Sizes desktop/tablet/phone: H1 {{T_H1}}, H2 {{T_H2}}, H3 {{T_H3}}, H4 {{T_H4}}, lead {{T_LEAD}}, body {{T_BODY}}, nav {{T_NAV}}.
- Logo: media {{LOGO_MEDIA_ID}}, {{LOGO_URL}}, alt {{LOGO_ALT}}.
- Buttons: {{BTN_PRIMARY}}, {{BTN_SECONDARY}}, {{BTN_ON_DARK}}; hover {{BTN_HOVER_RULE}} only.
### 6.2 Layout
- Content width {{CONTENT_WIDTH}}; section padding {{SPACE_SECTION}}; sides {{SPACE_SIDES}}; gaps {{GAP_SCALE}}; radius {{RADIUS}}; frames {{FRAME_STYLE}} at {{FRAME_OFFSETS}}.
- Breakpoints: desktop above {{BP_TABLET_MAX}}; tablet {{BP_MOBILE_MAX}}+1 to {{BP_TABLET_MAX}}; phone {{BP_MOBILE_MAX}} and below. Every spacing and type value is set per device, never one shared value.
### 6.3 Default scale (used for any blank spacing token), px desktop/tablet/phone
- Section padding top/bottom 24/24/20; side padding 60/36/20.
- Heading to next 6/6/6; text to next 4/4/4; button row 16/16/16; inner blocks 12/14/12 (16/16/14 directly above a form, FAQ or map).
- Column gap 28/24/20; slider card gap 24/24/16; card body padding 12; grid gap (static multi-up, before/after) 24/24/20.
- FAQ: heading stack to accordion 16/16/14; question padding 20/20/16; answer bottom 22/20/18; one column.
- Form and map: form-to-map column gap 28/24/20 (stacked on phone); field gap 12/12/10.
- Icon lists and strips: icon to label 10/8/8; between items 40/28/16; strip section padding 16/12/12.
- Slider: cards to arrows or progress bar 16/14/12; arrows 44x44 at tablet and below; circular slider arrows (border-radius 50%) are allowed even when the client's radius is 0.
- Long text inside one Text Editor (legal or blog), separate from widget gaps: p and ul 0 0 14/14/12; li 6; h2 25 0 5 (20 top on phone); h3 20 0 5; h4 16 0 5; first-child margin-top 0; body max-width about 580 on desktop and tablet, 100% on phone.
- Dark CTA padding: 16/14/12 top/bottom and 60/36/20 sides on every dark CTA.

## 7. Build rules
### 7.1 Structure and code
- Same top-level keys and version as the client's reference JSON, unique element IDs, valid JSON (no comments, no trailing commas). Containers only (flex); every container gets a _title name.
- All HTML, CSS and schema widgets go in ONE top container ("Page CSS and Schema", class {{PFX}}-css, 0 spacing) before the visible header, never inside or below the header. The header starts with zero top margin.
- CSS is scoped to .{{PFX}}-page-{{PAGE_SLUG}} or to kit block classes (.{{PFX}}-kit-<block>). No global selectors (no bare body, h2, .elementor-button or :root). No negative margins and no widget margins; spacing comes from container gap and padding.
- Every decorative frame or offset (progress bars included) has its own unique, commented class with its own desktop, tablet (max-width {{BP_TABLET_MAX}}px) and phone (max-width {{BP_MOBILE_MAX}}px) rules; frames in one picture row match. Card borders are frames: one class per frame type, with its own desktop, tablet and phone rules.
- Every page frame, section and specifically styled element gets its own class name in kebab-case ({{PFX}}-{{PAGE_SLUG}}-<role>), typed in the element's CSS Classes field, and its styling is written against that class. Never style by an Elementor element id (no #elementor-element-<id>, .elementor-element-<id>, [data-id=...]) and never copy the editor's generated CSS.
- CSS comments name the element in plain words only: no rule numbers, file names or kit IDs.
- Colours, fonts and radii in CSS come only from the tokens in section 6.
- Body copy, intro lines, hero lines and legal text are paragraph elements (a p tag inside the text widget).
- Use native widgets: Elementor Pro Form when Pro is installed, and only the newer (nested) Accordion and Tabs widgets (nested-accordion, nested-tabs), never the old Accordion or Tabs widgets.
### 7.2 Header and footer
- Header and footer are copied exactly from the client kit, with every placeholder filled (phone, button label and link, address, hours). The header booking button links to {{BOOKING_URL}}, never "#".
- Navigation: the free Elementor Navigation Menu widget (wp-widget-nav_menu, nav_menu {{NAV_MENU_ID}}), class {{PFX}}-wpnav, element ID {{PFX}}-menu-panel, plus a hamburger toggle button. Never the WordPress Menu, Mega Menu, Pro Nav Menu or Icon List widgets for navigation.
- Sub-pages open by click only, on every device, never on hover. Paste this CSS unchanged; no :hover or :focus-within open rule may outrank it:

    .{{PFX}}-header .{{PFX}}-wpnav .menu li.menu-item-has-children{display:flex;flex-wrap:wrap;align-items:stretch}
    .{{PFX}}-header .{{PFX}}-wpnav .menu li.menu-item-has-children>.sub-menu{display:none}
    .{{PFX}}-header .{{PFX}}-wpnav .menu li.menu-item-has-children.{{PFX}}-open>.sub-menu{display:block}
    .{{PFX}}-header .{{PFX}}-wpnav .{{PFX}}-sub-toggle{position:relative;flex:0 0 auto;width:24px;margin:0;padding:0;background:transparent;border:0;border-radius:0;box-shadow:none;color:{{C_INK}};cursor:pointer;transition:color .25s ease}
    .{{PFX}}-header .{{PFX}}-wpnav .{{PFX}}-sub-toggle::before{content:"";position:absolute;left:50%;top:calc(50% - 3px);width:6px;height:6px;border-right:1px solid currentColor;border-bottom:1px solid currentColor;transform:translate(-50%,-50%) rotate(45deg);transition:transform .25s ease}
    .{{PFX}}-header .{{PFX}}-wpnav .{{PFX}}-sub-toggle:hover,.{{PFX}}-header .{{PFX}}-wpnav .{{PFX}}-sub-toggle:focus{background:transparent;color:{{C_ACCENT}}}
    .{{PFX}}-header .{{PFX}}-wpnav .{{PFX}}-sub-toggle:focus-visible{outline:2px solid {{C_ACCENT}};outline-offset:2px}
    .{{PFX}}-header .{{PFX}}-wpnav .menu li.{{PFX}}-open>.{{PFX}}-sub-toggle::before{top:calc(50% + 2px);transform:translate(-50%,-50%) rotate(-135deg)}
    .{{PFX}}-header .{{PFX}}-wpnav .sub-menu li.menu-item-has-children>a{flex:1 1 auto}
    @media (max-width:{{BP_TABLET_MAX}}px){.{{PFX}}-header .{{PFX}}-wpnav .menu li.menu-item-has-children>a{flex:1 1 0;min-width:0} .{{PFX}}-header .{{PFX}}-wpnav .{{PFX}}-sub-toggle{width:48px} .{{PFX}}-header .{{PFX}}-wpnav .menu li.menu-item-has-children>.sub-menu{flex:0 0 100%;width:100%}}

- The script inserts a button with class {{PFX}}-sub-toggle after each parent link, with aria-expanded, aria-controls and the aria-label "Show/Hide [label] pages". The arrow toggles the sub-pages and never follows the link; a parent link that is empty or "#" opens its sub-pages. Opening one closes its siblings. Outside click, Esc (focus returns to the arrow), hamburger close and resize all close sub-pages. The desktop reset uses window.innerWidth > {{BP_TABLET_MAX}}.
- Desktop dropdown panel: absolute, top 100%, min-width 220px, padding 12px 0, background {{NAV_DROPDOWN_BG}}, 1px {{NAV_DROPDOWN_BORDER}}, shadow {{NAV_DROPDOWN_SHADOW}}, z-index 30; links 10px 22px, colour {{C_INK}}, hover {{C_ACCENT}}. Tablet and phone: the menu stacks in the hamburger panel; the sub-menu is static and full width, padding 0 0 8px 16px, links 10px 0.
- Header on tablet (1024 down to 768, one layout): static, never sticky; one wrapping row with logo at left, phone and booking button at right, 44x44 hamburger on the same row, the menu panel full width on its own row when opened. Desktop (1025 and up): hamburger hidden, menu inline above the phone and booking button. Phone (767 and below): booking button hidden, hamburger kept. On header or CTA containers, when a tablet margin is set and is non-zero, the phone margin is set explicitly (for example 0).
- Footer: {{COPYRIGHT_LINE}} and a "Privacy Policy" link to {{PRIVACY_URL}}. The footer keeps the full address with ZIP: {{ADDRESS}}.
### 7.3 Headings and copy
- Each H1 to H3, Sources included, has an em accent on 1–2 meaningful words in {{EM_STYLE}}, never a pronoun or filler. Body text stays plain. The H1 is at least 2.2 times the hero lead; each heading level is at least 1.15 times smaller than the level above, at every breakpoint.
- Content: rebuilt pages keep at least {{ORIGINAL_SHARE_MIN}} live wording; below {{SOURCES_TRIGGER}} a Sources section is required; new pages are 100% sourced. No {{BANNED_TERMS}}; no visible brackets or "TBD"; never invent the name, address, phone, prices, stats, reviews or results; no name, address, phone, hours or price contradictions across the page and its schema. Tone: {{TONE}}.
- No added wording: use only the words in this prompt. Do not expand any acronym and do not add any word, phrase, term or parenthetical. Client-banned terms follow the client rules.
- No visible build or process notes in visible text, alt text or schema (for example "not in file", source or keyword notes, rule numbers, team or file names).
- {{COMPLIANCE_CLASS}} = medical: add {{DISCLAIMERS}}, results only with consent, no outcome promises. Legal: no guarantees of outcome. Financial: no performance promises. None: standard rules only.
### 7.4 Hero and frames
- Inner-page heroes use compact Contact-page framing: eyebrow, H1, lead and buttons, no min-height, the next section close underneath. The Home hero size is Home-only.
- The hero has at least two buttons: the primary booking button plus a secondary outline button to an anchored section.
- Photo frame style {{FRAME_STYLE}}: arch = radius 999px 999px 0 0 on the photo and its offset; rect = square corners; rounded = {{RADIUS}}; circle = 50% on portrait or avatar frames only; none = no frame box, offset or radius. Never write an arch unless {{FRAME_STYLE}} is arch.
- Shapes are set with aspect-ratio only, never a fixed pixel height, min-height, max-height or a height variable. Hero photo: aspect-ratio 3/4 at 1280, 1024, 768 and 390 (0.70–0.80 allowed); object-fit cover; one object-position value at every width (default 50% 50%); desktop photo column 45% of the hero row (36–45% allowed); tablet {{HERO_TABLET_WIDTH}}, under the text; phone {{HERO_PHONE_WIDTH}}, under the text.
- Section portrait frames: photo ratio 0.75–0.80. Wide frames: photo ratio 1.25–1.60 (16:9 only for video or a graphic). Card and slider thumbnails (4/3), before/after pairs (1:1) and video (16:9) keep their own ratio.
- Offsets {{FRAME_OFFSETS}} sit inside the frame box (padding on the box equal to the offset). Captions sit below the frame, inside the frame box. No block overhangs, except the video frame pattern: frame margin 0 auto, margin-bottom equal to the offset at each breakpoint.
- At least 2 framed photo slots on every page except legal pages: the hero plus one body section (split text and image, or a framed band, never a full-width 16:9 stage). No unused extra slots. Service pages and hubs keep captions; blogs may skip captions when the client approves.
- A before/after pair hidden with Elementor Hide On gets no display rule that could override Elementor's hidden classes; write its layout only as .<class>:not([class*="elementor-hidden-"]).
- Hero containment at tablet: overflow-x clip only, offsets inside the side padding.
### 7.5 Layout patterns
- Text and photo sections: facts and spec cards go in their own full-width container (width 100%, padding 0, direction column) ABOVE the text and photo columns row. The columns row is align-items center on desktop (1025 and up), text about 57% and photo about 40%; the frame keeps its own ratio; tablet and phone are stacked.
- Step and card grids: grid-template-columns repeat(n, minmax(0, 460px)) (n = cards per row), justify-content center, align-items stretch, gap from {{GAP_SCALE}}; set the columns in the page CSS (Elementor widths on those cards do nothing); ONE CTA centred under the grid; one column on phone.
- Multi-card sections: sliders with more than 4 cards get arrows and a progress bar. Card titles are H3 in real widgets with real links; tab titles and eyebrows are divs; tabs become an accordion on phone.
- Icon strips: sized for reading, items never touch, no dividers, centred on phone.
### 7.6 FAQ, CTA and Sources
- FAQ: H2, intro, then the accordion in ONE stacked column at every breakpoint; at least 5 Q&As with direct, quotable first-sentence answers. When the page carries FAQPage schema, it matches the visible Q&As one to one, word for word, in the same order.
- CTAs run through the page (hero, mid-page, FAQ, final CTA). Final CTA is a dark band ({{C_DARK_BAND}}), in this order: H2 ({{C_HEADING_ON_DARK}}, em {{C_ACCENT_ON_DARK}}), one text line ({{C_TEXT_ON_DARK}}), {{BTN_ON_DARK}} button, phone as a tel:{{PHONE_TEL}} link ({{C_PHONE_ON_DARK}}), then hours if present. No address line in any page CTA. Dark CTA CSS (scope .{{PFX}}-page-{{PAGE_SLUG}} .{{PFX}}-cta):

    .{{PFX}}-page-{{PAGE_SLUG}} .{{PFX}}-cta{background:{{C_DARK_BAND}};text-align:center}
    .{{PFX}}-page-{{PAGE_SLUG}} .{{PFX}}-cta .{{PFX}}-rule .elementor-heading-title{color:{{C_HEADING_ON_DARK}}}
    .{{PFX}}-page-{{PAGE_SLUG}} .{{PFX}}-cta .{{PFX}}-rule .elementor-heading-title::before{content:"";display:block;width:56px;height:1px;background:{{C_BORDER_STRONG}};margin:0 auto 22px}
    .{{PFX}}-page-{{PAGE_SLUG}} .{{PFX}}-cta .{{PFX}}-cta-text,.{{PFX}}-page-{{PAGE_SLUG}} .{{PFX}}-cta .{{PFX}}-cta-text p{color:{{C_TEXT_ON_DARK}}}
    .{{PFX}}-page-{{PAGE_SLUG}} .{{PFX}}-cta .{{PFX}}-phone .elementor-heading-title a{color:{{C_PHONE_ON_DARK}};transition:color .25s ease}
    .{{PFX}}-page-{{PAGE_SLUG}} .{{PFX}}-cta .{{PFX}}-phone .elementor-heading-title a:hover{color:{{C_HEADING_ON_DARK}}}

- The H2 widget also sets its Elementor widget colour (title_color) to the same token, so the widget and the CSS agree. The rule line is 56x1px, margin 0 auto 22px when centred (margin-bottom 22px when left-aligned). The phone link never uses the em accent {{C_ACCENT_ON_DARK}}.
- Light-section buttons use {{BTN_PRIMARY}} / {{BTN_SECONDARY}}; hovers follow {{BTN_HOVER_RULE}} only.
- Sources (when anything is researched): a Sources section directly above the footer, with a border line and spacing, an em on its heading, one entry per source actually used, label linked to its URL, in page order. The client's own pages are not sources.
### 7.7 Links, underlines and accessibility
- Links: no punctuation inside any link URL (no trailing period or quote); every href returns 200.
- Underlines never cut into or overlap the letters: text-underline-offset: 5px (fixed) plus text-decoration-skip-ink: auto, or a padded border-bottom or background underline. Applies to every underlined element, hover and focus included.
- Alt on every image; the logo uses {{LOGO_ALT}}. Visible :focus-visible on every link and button. Text contrast 4.5:1 (3:1 for large text and UI borders); form field borders and focus 3:1; placeholders lighter than typed text but still 4.5:1.
- Hamburger: a button with class {{PFX}}-toggle-btn, type button, aria-expanded false, aria-controls {{PFX}}-menu-panel, aria-label "Open menu" (the script switches it to "Close menu"). Esc first closes an open sub-menu (focus to its arrow), then the menu (focus to the hamburger).
- Tap targets at least 44x44px at {{BP_TABLET_MAX}} and below (hamburger, sub-arrow 48px, slider arrows, TOC and list links); at least 24x24px on desktop.
- No overflow or overlap at 1280, 1024, 768 or 390; hero text above the fold at 1280x800 and 390x844.
### 7.8 Schema
- Schema: {{SCHEMA_BLOCK}}. The site SEO plugin owns site-wide business, organisation, breadcrumb and WebPage-type schema; one site-wide business schema only. Page JSON carries only page-specific types (for example Service or FAQPage), never a business type, Organization, WebSite, BreadcrumbList or a WebPage-family type. Every schema fact is visible on the page; page schema carries no hours. At most one FAQPage block. Schema paste blocks are pretty-printed with a 2-space indent and straight double quotes.

## 8. Locked
The client header and footer; the H1, headings and reworded lines from the brief; the name, address, phone and {{BOOKING_URL}}; {{LOCKED_EXTRA}}.

## 9. Output
1. One valid JSON: {{CLIENT_SLUG}}-{{PAGE_SLUG}}-claude.json, with unique IDs and the reference version.
2. Self-check list, PASS/FAIL with a one-line note each:
   - one H1, exactly {{H1}}, and the heading order ({{HEADING_COUNTS}})
   - keywords placed as listed
   - live-wording share (headline share, share without headings, share without guide lines, with the arithmetic)
   - FAQ and FAQPage schema match, if schema is used
   - header and footer exact, nav pattern present; BLOCKING: {{NAV_MENU_ID}}, {{NAV_DROPDOWN_BG}}, {{NAV_DROPDOWN_BORDER}}, {{NAV_DROPDOWN_SHADOW}} and the dropdown link colours are filled (any blank = stop and ask)
   - frame classes unique (list them), each with desktop, tablet and phone rules
   - spacing set per device
   - CTA structure and no CTA address line
   - contrast on every dark band
   - all image slots named and framed; every photo frame listed in the pack
   - {{BOOK_BUTTON_COUNT}} booking buttons, all to {{BOOKING_URL}}
   - {{SOURCE_COUNT}} Sources entries and {{CITE_COUNT}} citations, if the page is sourced
   - 0 added words, phrases or acronym expansions not in this prompt; 0 banned-term hits
   - no invented facts (gaps listed)
   - no value from {{LEAK_LIST}}
3. Open questions: missing facts only.
