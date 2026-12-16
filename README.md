# Quantico Orienteering Club: website redesign

A static redesign of www.qocweb.org in plain HTML, CSS and JavaScript, with no build step needed to view it.

## View it

- **On your computer:** open `index.html` in a browser.
- **On GitHub Pages:** push this folder to a repository, then go to Settings → Pages → Deploy from branch → `main` / root. The site appears at `https://<user>.github.io/<repo>/`.

## Pages

| File | Page |
|---|---|
| `index.html` | Home |
| `about-orienteering.html` | Orienteering: what happens at an event, your first event, course colours, e-punching, safety, group leaders |
| `events.html` | Upcoming events (filterable), times and fees |
| `event-pohick-bay.html` | Example event page (Pohick Bay, 3 Jan 2027), the template for every event |
| `results.html` | Latest results, results tools, results by year |
| `get-better.html` | Beginner technique, the five key skills, moving up, permanent courses, resources |
| `get-involved.html` | Membership, volunteering, staying in touch |
| `about-club.html` | History, leadership, venues and maps, policies |
| `contact.html` | Contact form (prototype: validates but sends nothing) and who looks after what |

## Files

- `assets/css/site.css`: every style, for all pages.
- `assets/js/site.js`: the header, contour lines, home course line, on-page course navigation, course-colour chart, event filters, contact form and in-view effects. Every animation switches off when the visitor's system is set to reduce motion.
- `assets/fonts/`: Open Sans, self-hosted (SIL Open Font License).
- `tools/build.py`: regenerates the 8 inner pages from the shared header and footer in `tools/_header.html` and `tools/_footer.html`. Run `python3 tools/build.py` from this folder after editing them. The home page (`index.html`) is edited directly.
- `DESIGN.md`: the design system (colours, type, components, motion).
- `PRODUCT.md`: who the site is for and the facts it must keep.

## Content and images

- All copy, dates, fees and names come from qocweb.org as of 14 December 2026.
- Links to individual events, full results, Route Gadget, LiveLox and the member portal point to the live site.
- Photos, map excerpts and the logo load directly from www.qocweb.org, so they appear when you view the site with an internet connection. Before launch, copy them into `assets/img/` and update the paths. QOC should also supply the logo as a high-resolution or SVG file.

## Before launch

- Connect the contact form to a real service (for example Formspree, Netlify Forms or the Drupal webform).
- Replace the hard-coded schedule and results with data from QOC's event system.
- Confirm with QOC whether walk-up registration exists: the first-event guide says no, but a recent news post mentions $33-per-person late/walk-up registration.
