# Design

**Idea:** the layout and look the client asked for on 23 December 2026: close to advocateakashchikate.com in section order, menu, navy, gold and cream, and high-contrast serif titles with italic gold words.

- **What must stay our own:** every sentence, photograph, picture, name mark, icon and line of code. That advocate lists an office on the same floor of the same building, so visitors must never mistake one site for the other. Do not copy their text, seal, section sign, office badge, area pages or counters.
- **Our own parts:** scales emblem, case file, section finder, cheque date calculator, enquiry form that opens WhatsApp, Marathi page, navy desk scenes.
- **Colour:** night `#07112a`, navy `#0d1b3e`, gold `#cfa335` for actions, bronze `#80590c` for gold words on light grounds, cream `#f9f6f0`, sand `#f0ebe0`.
- **Type:** Playfair Display for titles, Inter for text, Anek Devanagari for Marathi. All open licence, served from the site. Numerals in titles are lining.
- **Hero:** still, by the client's choice. No entrance motion, particles or film. Earlier trials: 0d4ff99 (doors), edfdf05 (gold dust), cc49124 (film), 1108a42 (green and brass design).
- **Desk scenes:** `public/img/desk/<practice slug>.webp` with a small `-s` copy, made in 3D by `film/desk/`. Illustrations, not real papers.
- **Photographs:** supplied by the advocate. Do not caption the desk pictures as the real office.
- **Floating buttons** stay round so that they sit in the margin and never cover text.
- **Avoid:** superlatives, results, testimonials, counts of cases, awards, offers.

## Structure

- `/` portrait, six situations, courts, the advocate, how he works, topics, steps, case file, articles, questions, section finder, enquiry form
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

## Law notes
Arrest rights follow Mihir Rajesh Shah v. State of Maharashtra (2025): written grounds, in a language the person understands. An article changed after publishing carries an `updated` date.
