# Design

**Idea:** a film opening, then a clear professional site. The home page starts with a walk down a sunlit corridor to brass scales. Everything after it is plain, light and easy to scan.

- **Film:** 80 ray-traced frames in `public/film/d` (wide) and `public/film/m` (phone), played by `src/scripts/home.js`. The set is imagined; never describe it as a real court. Rebuild it with `film/scene.py`, `film/grade.py` and `film/pack.py`.
- **Colour:** white and cool grey `#f3f4f6` for reading, ink `#15171b`, near-black `#0c0a09` behind film and photographs. Amber `#f3ab4c` is for actions, `#8f4a00` for text links. No cream or paper colours: they made the site feel like a book.
- **Type:** Mona Sans for English, Anek Devanagari for Marathi. No serif titles.
- **Photographs:** portraits supplied by the advocate, colour graded to match the film. Do not caption the desk pictures as the real office.
- **Motion:** the film, the "Ready" stamp, picture changes beside the practice list and slow pushes on photos. Still pictures with reduced motion.
- **Avoid:** cards in rows, small labels above headings, gradient text, gavels, superlatives, results, testimonials and offers.

## Structure

- `/` film, practice areas, case file, first meeting, section finder, profile, articles, questions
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
