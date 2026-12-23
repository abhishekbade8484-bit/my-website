# Design

**Idea:** the advocate first, then his desk. The first screen shows his portrait in a pointed arch, what he does, the courts, the office and a way to call. Scrolling plays the film. After it, every kind of case is an object on the same green leather desk.

- **Reference:** the client admires advocateakashchikate.com (portrait first, clear situations, section numbers, dark and gold, serif titles). That advocate appears to share the building, so keep this site clearly different: green not navy, pointed arch not round, our own 3D scenes and words. Do not add counters of cases or awards.
- **Hero:** the portrait gathers out of gold dust, becomes the photo, and blows away as the film starts (`src/scripts/gold.js`, WebGL, no library). Without graphics acceleration a lighter canvas version runs. A round button by the arch, or a tap on the portrait, plays it again. Around it: rising headline, drifting dust, a lantern glow that follows the pointer (`hero()` in `home.js`). Reduced motion shows the plain photo until the button is pressed. An earlier version with opening doors is in commit 0d4ff99.
- **Film:** 80 ray-traced frames in `public/film/d` (wide) and `public/film/m` (phone), played by `src/scripts/home.js`. The set is imagined; never describe it as a real court. Rebuild it with `film/scene.py`, `film/grade.py` and `film/pack.py`.
- **Desk scenes:** `public/img/desk/<practice slug>.webp`, with a small `-s` copy. Made in 3D by `film/desk/` and used through `src/components/Scene.astro`. They are illustrations, not evidence or real papers.
- **Colour:** deep leather green `#0e2a21`, brass `#dfb15f` for actions, rules and section numbers, white and `#eef1ec` for reading, ink `#14201b`, link green `#17583f`. No cream.
- **Type:** Bade Serif (trimmed Source Serif 4) for titles; Bade Sans (trimmed Mona Sans) for text, buttons and labels; Anek Devanagari for Marathi. See `src/fonts`.
- **Photographs:** portraits supplied by the advocate, colour graded to match the film. Do not caption the desk pictures as the real office.
- **Motion:** answers what a person does. Menus grow from their button, answers unfold, the topic marker slides, questions step sideways, a wrong date shakes, and a chosen scene travels into the page it opens. Three durations in `:root`: 150, 250 and 400 ms. No section fades in on scroll. Nothing moves with reduced motion.
- **Avoid:** boxed cards in rows, small labels above headings, gradient text, arrows on links, gavels, superlatives, results, testimonials and offers.

## Structure

- `/` portrait and film, six situations, about, how a matter moves, case file, topic index, section finder, articles, questions
- `/practice/` and six practice pages, each linked to its articles, tools and papers
- `/blog/` and articles, each linked to its practice page, sources and related articles
- `/tools/`, `/ipc-to-bns/`, `/cheque-bounce-calculator/`
- `/about/`, `/contact/`, `/disclaimer/`, `/mr/`

Menu, footer, sitemap, RSS and `llms.txt` are built from the same data, so new pages link themselves.

## Where to edit

- `src/content/blog/*.md`: articles. Copy one to start a new one; `draft: true` hides it.
- `src/data/site.js`: phone, address, links, enrolment, qualifications, hours (blank fields stay hidden)
- `src/data/matters.js`: practice pages and the topic index
- `src/data/codes.js`: IPC to BNS and CrPC to BNSS list
- Set `SITE_URL` when building anywhere other than Vercel, so search tags use the real domain.
