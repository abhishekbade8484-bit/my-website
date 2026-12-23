# Design

**Idea:** the advocate first, then his desk. The first screen shows his portrait in a pointed arch, what he does, the courts, the office and a way to call. Below it, every kind of case is an object on the same green leather desk.

- **Reference:** the client admires advocateakashchikate.com (portrait first, clear situations, section numbers, dark and gold, serif titles). That advocate appears to share the building, so keep this site clearly different: green not navy, pointed arch not round, our own 3D scenes and words. Do not add counters of cases or awards.
- **Hero:** still and plain by the client's choice (23 Dec 2026): portrait in the arch, headline, courts, office, call and WhatsApp, over a dark still of the hall. No entrance motion, particles, glow or pointer effects. Earlier trials are in commits 0d4ff99 (doors) and edfdf05 (gold dust).
- **Hall pictures:** `public/img/hall.webp`, `hall-m.webp` and `public/img/film/` are stills of an imagined set; never describe it as a real court. The scroll film they come from was removed at the client's request and is in commit cc49124; its source is `film/scene.py`.
- **Desk scenes:** `public/img/desk/<practice slug>.webp`, with a small `-s` copy. Made in 3D by `film/desk/` and used through `src/components/Scene.astro`. They are illustrations, not evidence or real papers.
- **Colour:** deep leather green `#0e2a21`, brass `#dfb15f` for actions, rules and section numbers, white and `#eef1ec` for reading, ink `#14201b`, link green `#17583f`. No cream.
- **Type:** Bade Serif (trimmed Source Serif 4) for titles; Bade Sans (trimmed Mona Sans) for text, buttons and labels; Anek Devanagari for Marathi. See `src/fonts`.
- **Photographs:** portraits supplied by the advocate, colour graded to match the hall pictures. Do not caption the desk pictures as the real office.
- **Motion:** answers what a person does. Menus grow from their button, answers unfold, the topic marker slides, questions step sideways, a wrong date shakes, and a chosen scene travels into the page it opens. Three durations in `:root`: 150, 250 and 400 ms. No section fades in on scroll. Nothing moves with reduced motion.
- **Avoid:** boxed cards in rows, small labels above headings, gradient text, arrows on links, gavels, superlatives, results, testimonials and offers.

## Structure

- `/` portrait, six situations, about, how a matter moves, case file, topic index, section finder, articles, questions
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

## Audit, 23 December 2026
Related article lists are text only (`look="plain"`), because the six desk pictures repeated side by side. Table captions use the serif. Arrest rights follow Mihir Rajesh Shah v. State of Maharashtra (2025): written grounds, in a language the person understands. An article changed after publishing carries an `updated` date.
