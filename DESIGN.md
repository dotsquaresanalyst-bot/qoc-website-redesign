# QOC website: design system

This document records the visual system the redesign is built on. The styles live in `assets/css/site.css`, and the brand comes from QOC's existing site.

## Idea

**The map is the product, and the page is a course.** The home hero fans out the real orienteering maps of the next five events. Down the page, a magenta course line draws itself as you scroll: a start triangle, numbered control circles beside each section, and a finish double circle before the next-event panel. Inner pages carry the same language as a "control description" sheet: a sticky section list drawn as a course, which fills in as you read.

## Colour

| Token | Value | Use |
|---|---|---|
| `--navy` | #242469 | Brand ground: header, heroes, footer, headings, primary buttons |
| `--navy-deep` | #1a1a4f | Hover state, map backdrops |
| `--navy-line` | #3a3a80 | Rules on navy |
| `--green` | #7ed957 | Wordmark and primary action buttons, **on navy or with navy text only** (fails on white) |
| `--red` | #e41837 | Logo control-flag red; dates on white cards (4.68:1) |
| `--course` | #c2187d | Orienteering overprint magenta: course lines, controls, section numbers |
| `--ink` | #2b2b3a | Body text |
| `--ink-soft` | #55566b | Secondary text (7.3:1 on white) |
| `--link` | #1f6f99 | Inline links (5.6:1) |
| `--line` | #dbdbe4 | Borders and dividers |
| `--mist` | #f2f2f7 | Alternate surface (navy-tinted) |
| `--on-navy-soft` | #c9c9e6 | Secondary text on navy (9.2:1) |
| `--c-white` … `--c-blue` | #fff, #f4cf00, #f08a00, #8a5a2b, #2f9e46, #d3262f, #1f5fbf | US course colours: data only, never decoration |

The old site's teal (#19c2c8), link blue (#2b82ac), grey #999 and the one-off #220dd9 are retired because they failed contrast or were off-brand.

## Type

Open Sans, self-hosted (400, 400 italic, 600, 700, 800).

| Role | Size | Weight |
|---|---|---|
| Home h1 | clamp(38px, 5.6vw, 68px) / 1.04 | 800 |
| Page h1 | clamp(36px, 4.8vw, 60px) / 1.04 | 800 |
| h2 | clamp(30px, 3.4vw, 42px) / 1.1 | 800 |
| h3 | 18–22px / 1.3 | 700 |
| Lead | 19px / 1.6 | 400 |
| Body | 17px / 1.6 | 400 |
| Small | 13–15.5px | 400–700 |

Headings use `text-wrap: balance`, and the headline letter-spacing is −0.025em.

## Shape and space

- Corners are 5px on cards and buttons (QOC's own radius), 3px on map cards (paper), and pills only for filter chips and format tags.
- The content width is 1200px, and the header row runs up to 1320px. Gutters are clamp(16px, 4vw, 32px), and section spacing is clamp(64px, 9vw, 112px).
- Buttons are at least 48px tall (44px in the header), and every interactive target is at least 44px.

## Components

- **Header:** navy; logo, a thin divider, the green wordmark, the navigation and a green "Find an event" button. It collapses to a Menu button whenever the full row doesn't fit (measured in script), and shrinks after 40px of scroll.
- **Map card:** a real map crop in a white "paper" frame, with a red-and-white control flag (from the logo) and a date, park and format tag.
- **Page hero:** navy with generated contour lines, breadcrumbs and an h1. An optional photo or map card sits on the right.
- **Control sheet:** sticky on-page navigation drawn as a course, with a magenta progress line. It becomes a wrapping row on narrow screens.
- **Section number:** a magenta control circle before each h2 on sheet pages.
- **Event row:** a date block (red month, large navy day), the venue and a format tag, plus a map thumbnail where one exists.
- **Close card:** the next event, as navy text beside its map.
- Also: the course ladder, the timeline, the FAQ accordion, fee tables, role cards, the board list, and form fields with inline errors.

## Motion

| Moment | What moves | Timing |
|---|---|---|
| Hero load | Contour lines unfold from the centre (clip-path circle) | 2.6s ease-out |
| Hero load | Map cards deal in, staggered | 0.9s each, 90ms apart |
| Scroll (home) | The course line draws; controls pop in when reached | Tied to scroll |
| Scroll (inner) | The sheet progress line fills; the current control fills magenta | Tied to scroll |
| In view | Ladder bars extend, steps tick off, skill routes draw | 0.5–1.6s |
| Hover | Map cards straighten and lift (the child moves, not the hit area) | 0.45s |
| Close card | The map drifts slowly, only while on screen | 26s loop |

Under `prefers-reduced-motion`, everything is shown in its final state with no movement.

## Accessibility

The site targets WCAG 2.2 AA: a skip link, visible focus rings (green on navy, navy on white), labelled navigation regions, `aria-pressed` on filter chips, `aria-live` on the event count, form errors linked with `aria-describedby`, and decorative SVGs hidden from assistive technology.
