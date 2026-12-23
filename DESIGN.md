# Design

**Idea:** one advocate's desk. The film walks in from the corridor; after it, every kind of case is an object on the same green leather desk under the same window light. The page around those pictures stays quiet.

- **Film:** 80 ray-traced frames in `public/film/d` (wide) and `public/film/m` (phone), played by `src/scripts/home.js`. The set is imagined; never describe it as a real court. Rebuild it with `film/scene.py`, `film/grade.py` and `film/pack.py`.
- **Desk scenes:** `public/img/desk/<practice slug>.webp`, with a small `-s` copy. Made in 3D by `film/desk/` and used through `src/components/Scene.astro`. They are illustrations, not evidence or real papers.
- **Colour:** leather green `#12352a` for headers, meeting and contact; white and `#eef1ec` for reading; ink `#14201b`; link green `#17583f`. Amber `#f3ab4c` is only for actions and step numbers.
- **Type:** Bade Sans, a trimmed and renamed Mona Sans (see `src/fonts`), slightly wide and medium weight for headings, normal width for text. Anek Devanagari for Marathi. No serif titles, no very heavy or oversized type.
- **Photographs:** portraits supplied by the advocate, colour graded to match the film. Do not caption the desk pictures as the real office.
- **Motion:** answers what a person does. Menus grow from their button, answers unfold, the topic marker slides, questions step sideways, a wrong date shakes, and a chosen scene travels into the page it opens. Three durations in `:root`: 150, 250 and 400 ms. No section fades in on scroll. Nothing moves with reduced motion.
- **Avoid:** boxed cards in rows, small labels above headings, gradient text, arrows on links, gavels, superlatives, results, testimonials and offers.

## Structure

- `/` film, practice areas, case file, first meeting, section finder, articles, questions
- `/practice/` and six practice pages, each linked to its articles, tools and papers
- `/blog/` and articles, each linked to its practice page, sources and related articles
- `/tools/`, `/ipc-to-bns/`, `/cheque-bounce-calculator/`
- `/about/`, `/contact/`, `/disclaimer/`, `/mr/`

Menu, footer, sitemap, RSS and `llms.txt` are built from the same data, so new pages link themselves.

## Where to edit

- `src/content/blog/*.md`: articles. Copy one to start a new one; `draft: true` hides it.
- `src/data/site.js`: phone, address, links, enrolment, qualifications, hours (blank fields stay hidden)
- `src/data/matters.js`: practice pages
- `src/data/codes.js`: IPC to BNS and CrPC to BNSS list
- Set `SITE_URL` when building anywhere other than Vercel, so search tags use the real domain.
