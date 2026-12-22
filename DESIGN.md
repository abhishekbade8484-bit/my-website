# Design

**Idea:** the red cotton tape tied round Indian case files. It loops round the portrait in 3D, and scrolling pulls it straight. The same tape ties the visitor's own case file and divides sections.

- **Colour:** sky `#b4dfe8`, pale sky `#e4f3f6`, sandstone `#8f3527`, tape `#cf2229`, ink `#1b1013`. The sky and sandstone come from the photos.
- **Type:** Anek Latin (wide and heavy for headings, normal width for text) and Anek Devanagari for Marathi. Self-hosted.
- **Motion:** one main moment (`src/scripts/tape.js`), a tied bow, and scroll-linked reveals in `src/scripts/home.js`. All of it is still when the visitor asks for reduced motion.
- **Layout:** ruled lists rather than cards. No labels above headings, no gradient text, no icons used as decoration.
- **Copy:** plain words, no superlatives, results, testimonials or offers, because Bar Council rules restrict advertising by advocates.

## Where to edit

- `src/data/site.js`: phone, address, links, enrolment, qualifications, hours (blank fields stay hidden)
- `src/data/matters.js`: practice pages
- `src/data/codes.js`: IPC to BNS and CrPC to BNSS list
- Set `SITE_URL` when building anywhere other than Vercel, so search tags use the real domain.
