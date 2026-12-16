# Starting a new client

Rule ids written as #76xx or NEW-<n> point to a private client RULES file that public readers cannot open; each playbook states the rule text itself.

This playbook takes a new client from the owner's go-ahead to its first page. Follow the steps in order. A blank required value blocks the build.

Sources: General Master Guide (§How to start a new client, §Owner calls), Kit Rules (§1, §4, §6, §7, §9, §11, §12), the general prompt template (§9 self-check), and the client RULES file (NEW-3, written there as a rule for every client).

## Steps

| # | Step | Who | Done when |
|---|---|---|---|
| 1 | Get the go-ahead and open the client | The owner says go through the owner's relay; the manager opens a board tab and a client rules file (RULES.md) in the client's folder | Board tab and RULES.md exist |
| 1b | **Create the client's master guide from the template** | Guide keeper copies [CLIENT_MASTER_GUIDE_TEMPLATE](../guides/CLIENT_MASTER_GUIDE_TEMPLATE.md) into a new Notion page "<Client> Master Guide" (Notion is the source of truth) | The Notion page exists and links the client's RULES file. Every new client gets one (owner decision; rule staged for the rules relay) |
| 2 | Collect the Style Sheet | The client Style Sheet intake goes out; the owner or the client fills every token | Every token is filled or marked "not in file"; every gap is on the owner's call list |
| 3 | Set the identity and check the blocking values | Manager and structure writer | {{PFX}} is set; {{NAV_MENU_ID}}, {{LOGO_MEDIA_ID}} and {{BOOKING_URL}} are confirmed on the client site; the blocking nav tokens are filled |
| 4 | Build the header and footer kit | Built from Kit Rules §6–§7 with the tokens; the owner imports it once | The quality manager has checked it at 1280 / 1024 / 768 / 390 |
| 5 | Make the keyword map and page list | Structure writer, on the board | Every page has a page type from the page-type list |
| 6 | Fill the client master guide | Guide keeper | Every slot in the {{CLIENT}} section is filled or marked "not in file"; the guide holds only this client's values and lessons; the General Master Guide stays the base |
| 7 | Run the first page | The whole team, in the standard order | All of the owner's calls are collected in one batch before the prompt |

## Step 2 in detail: the tokens

Every brand value is a {{TOKEN}} from the client's Style Sheet. A missing value is "not in file", never a guess. The groups (Kit Rules §1):

| Group | Tokens (examples) |
|---|---|
| Identity | {{CLIENT_NAME}}, {{CLIENT_SLUG}}, {{PFX}}, {{DOMAIN}}, {{LIVE_SITE_URL}}, {{CITY_STATE}}, {{STATE}} |
| Colours | {{C_INK}}, {{C_BODY}}, {{C_BG}}, {{C_BG_ALT}}, {{C_CARD}}, {{C_ACCENT}}, {{C_ACCENT_ON_DARK}}, {{C_PHONE_ON_DARK}}, {{C_DARK_BAND}}, {{C_HEADING_ON_DARK}}, {{C_TEXT_ON_DARK}}, {{C_BORDER}}, {{C_BORDER_STRONG}}, {{C_FRAME}}, {{C_SHADOW}} |
| Type | {{F_HEADING}}, {{F_HEADING_WEIGHT}}, {{F_BODY}}, {{EM_STYLE}}, {{T_H1}} to {{T_H4}}, {{T_LEAD}}, {{T_BODY}}, {{T_NAV}} (each desktop / tablet / phone) |
| Logo | {{LOGO_MEDIA_ID}}, {{LOGO_URL}}, {{LOGO_ALT}} |
| Layout | {{CONTENT_WIDTH}}, {{SPACE_SECTION}}, {{SPACE_SIDES}}, {{GAP_SCALE}}, {{RADIUS}}, {{FRAME_STYLE}}, {{FRAME_OFFSETS}} |
| Buttons | {{BTN_PRIMARY}}, {{BTN_SECONDARY}}, {{BTN_ON_DARK}}, {{BTN_HOVER_RULE}} |
| Nav | {{NAV_MENU_ID}}, {{NAV_DROPDOWN_BG}}, {{NAV_DROPDOWN_BORDER}}, {{NAV_DROPDOWN_SHADOW}}, plus the dropdown link colours |
| Business | {{ADDRESS}}, {{PHONE_DISPLAY}}, {{PHONE_TEL}}, {{EMAIL}}, {{HOURS}}, {{BOOKING_URL}}, {{PRIMARY_CTA_LABEL}}, {{SOCIAL_LINKS}}, {{REVIEWS_SOURCE}}, {{FORM_RECIPIENT}} |
| Content | {{TONE}}, {{BANNED_TERMS}}, {{EXCLUDED_SERVICES}}, {{COMPLIANCE_CLASS}}, {{DISCLAIMERS}}, {{ORIGINAL_SHARE_MIN}}, {{SOURCES_TRIGGER}}, {{KEYWORD_MAP}}, {{BOARD_SHEET}} |

## Step 3 in detail: fixed and blocking values

These are the owner's calls and apply to every client (General Master Guide, §Owner calls; Kit Rules §12):

1. **Breakpoints are fixed:** tablet up to 1024, phone up to 767 (the page builder's defaults). They are constants, not Style Sheet tokens.
2. **Class prefix:** the client's 2–3 letter code plus a dash (for example `ab-`).
3. **Nav tokens are required before the first build.** {{NAV_MENU_ID}}, {{NAV_DROPDOWN_BG}}, {{NAV_DROPDOWN_BORDER}}, {{NAV_DROPDOWN_SHADOW}} and the dropdown link colours must be filled. No neutral defaults ship. The prompt's self-check repeats this as a blocking item.
4. **Default spacing scale** for clients with no style guide: Kit Rules §4. Any blank spacing token uses it.
5. **Landing pages keep the main nav.**
6. **Live-wording floor and Sources trigger** ({{ORIGINAL_SHARE_MIN}}, {{SOURCES_TRIGGER}}) are set per client in the Style Sheet.
7. **Default disclaimers** for the legal and financial classes are in Kit Rules §9, keeping {{STATE}}. The medical class is unchanged.

**Photo frame style.** Every client has a frame_style token: arch, rect, rounded, circle or none. Unset or unknown means rect (arch off). The arch is one client's style choice, never a default. Read every arch rule as "when frame_style is arch". (Client RULES, NEW-3, written as a rule for every client.)

## Step 4 in detail: the kit

- Header nav uses the free navigation menu widget with {{NAV_MENU_ID}}, a hamburger button, and a click-only dropdown with a chevron arrow and ARIA state. Never hover-open. The exact CSS block is in Kit Rules §6; paste it unchanged.
- The final dark CTA band order is in Kit Rules §7, without the address line: no address line appears in any page CTA (General Master Guide, #76dx). The order is H2, text, booking button, phone, then hours if present. The footer keeps the full NAP. (owner decision: the address line is dropped from these docs; the prompt builder is fixing the template.)
- The quality manager checks the kit at 1280 / 1024 / 768 / 390 before the first page.

## Step 6 in detail: what goes in which guide

A lesson that applies to every client goes in the General Master Guide, written with {{TOKENS}} and no client values. A lesson that applies only to this client stays in the client's own guide. (General Master Guide, §Maintenance.) The guide keeper proposes each change; the quality manager checks it before it lands. See [Rules relay](05-rules-relay.md).

**Lessons from the first pages.** Start a lessons ledger for the client from the template, or add rows to the shared ledger with this client in the client column. See [Self-improvement loop](06-self-improvement-loop.md).

## Before the first page: checklist

- [ ] Board tab and client RULES.md exist.
- [ ] Every Style Sheet token is filled or listed as "not in file" on the owner's call list.
- [ ] {{PFX}} set; {{NAV_MENU_ID}}, {{LOGO_MEDIA_ID}}, {{BOOKING_URL}} confirmed on the client site.
- [ ] All nav tokens filled (blocking).
- [ ] frame_style set (or rect by default).
- [ ] Header and footer kit imported once and checked at four widths.
- [ ] Keyword map and page list with page types.
- [ ] Client Master Guide started.
- [ ] Lessons ledger ready (template in [templates/](templates/LESSONS_LEDGER_TEMPLATE.csv)) and a defects-per-page baseline planned.
- [ ] The owner's calls for the first page collected in one batch.
- [ ] Previous-client leak check planned for every build (Kit Rules §11).

## Not in file (this playbook)

- The client Style Sheet intake form itself (fields and wording): not in file in the five sources (it is a separate intake document).
- A first-call or meeting script with the client: not in file in the five sources.
- A client template folder layout: not in file in the five sources.
- Who confirms {{NAV_MENU_ID}}, {{LOGO_MEDIA_ID}} and {{BOOKING_URL}} on the client site (step 3 names the check, not the role): not in file.
- The live Kit Rules §7 and the prompt template still show the CTA address line; these docs follow #76dx and drop it (ruling above). The template fix belongs to the prompt builder.
