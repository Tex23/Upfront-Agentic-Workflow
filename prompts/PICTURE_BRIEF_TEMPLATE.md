# Picture Brief Template (client-neutral)

## How to fill
- Write one picture brief per page. Part A goes to the client as its own shared document in the client's folder (a file in the repo alone is not enough). Part B stays with the team and feeds the page prompt and the photo pack.
- Part A is client-facing: plain, friendly language, with no internal notes, rule numbers, team names, file paths or slot ids. Part B may use slot ids and class names.
- Fill every {{TOKEN}}. A value you cannot source is written "not in file"; never invent what a photo shows, a caption or a claim.
- The team inserts no real photos unless they were prepared through this brief. Every image spot is a framed Elementor Image widget with a clean, swappable placeholder until the real photo is chosen.
- Tokens used in this file:
  - {{CLIENT_NAME}}: the client's business name. {{PAGE_NAME}}: the page. {{BRIEF_DATE}}: date written.
  - {{SEND_PHOTOS_TO}}: how the client sends photos back (for example "reply to this email").
  - {{FRAME_STYLE}}: arch, rect, rounded, circle or none (unset = rect).
  - {{PHOTO_MAX_KB}}: the client's maximum photo file size, or "not in file".
  - {{HERO_LOADING}}: the client's loading rule for the hero (first) image, or "not in file" (see Part B notes).
  - {{CAPTION_RULE}}: whether this page type shows captions (service pages and hubs: yes; blogs: no when the client approves).

---

## Part A — for the client
Picture brief — {{CLIENT_NAME}} — {{PAGE_NAME}} — {{BRIEF_DATE}}

| # | Page / section | What the picture shows, specifically | Short, friendly caption | Alt text | Priority (Must-have / Nice-to-have) |
|---|---|---|---|---|---|
| 1 | Hero | | | | Must-have |
| 2 | | | | | Must-have |

Client notes:
- How to shoot each photo: orientation (portrait for the hero and portrait frames, landscape for wide frames), simple lighting tips, and what to keep out of the shot.
- Any client or patient photo needs that person's consent before it is used.
- How to send the photos: {{SEND_PHOTOS_TO}}.

---

## Part B — for the team (slots, files and the photo pack)

| Slot id (IMG-<section>-<n>) | Page, section and widget (Navigator name) | Photo frame class | Photo ratio | SEO file name | Alt text | Media Title | Media Description | Caption (only if it shows) | Loading | Image to select |
|---|---|---|---|---|---|---|---|---|---|---|
| IMG-hero-1 | {{PAGE_NAME}} / Hero / Hero - Photo | | 3/4 | | | | | | {{HERO_LOADING}} | not in file |

Rules for Part B:
- Placement names the page, the section and the widget title shown in the Elementor Navigator. An element id may follow in brackets, but never stands alone.
- Every page except legal pages has at least 2 framed photo slots: the hero plus one body section (a split text and image section or a framed band, never a full-width 16:9 stage). Do not add unused extra slots; keep more only when the structure needs them (for example a results gallery or a before/after).
- Every photo frame in the page has one row, with its frame id and the image name or media id to select. A frame with no image yet is listed as "not in file", never left out.
- Photo frame style {{FRAME_STYLE}}. Ratios are set with aspect-ratio only, never a fixed height: hero 3/4 (0.70–0.80 allowed); section portrait 0.75–0.80; wide frame 1.25–1.60 (16:9 only for video or a graphic); card and slider thumbnails 4/3; before/after pairs 1:1; video 16:9. The frame crops with object-fit cover and one object-position value at every width (default 50% 50%; nudge it only so nothing important is clipped).
- Before/after: a tabs pattern, one tab per category; pairs stack before above after on phone; one unique frame class per pair; slots IMG-<page>-BA-<tab>-<n>-before / -after stay empty until consented photos arrive.
- Where a slot should be a video, say so; video uses a real poster image and a play button, never a placeholder.
- Files: photos are uploaded as WebP (or JPG) at about 2 times the largest width they are shown at, within {{PHOTO_MAX_KB}}. PNG only for graphics that need transparency, such as logos and icons.
- Every uploaded image has alt text, an SEO file name (never a camera or screenshot name), a Media Title and a Media Description. It has a Caption only if the caption shows on the page ({{CAPTION_RULE}}). Captions are short and client-friendly, not alt-style, and sit below the frame.
- Alt text describes the picture; it carries no build notes, rule numbers or team names.
- Loading: the general sources set no lazy or eager rule; use the client's rule in {{HERO_LOADING}}, or write "not in file".
