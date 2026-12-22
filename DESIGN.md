# Design

**Idea:** the walk to court, as one film shot. Scrolling moves the camera down a dark Gothic corridor cut by low sun, through opening doors, to brass scales standing in window light. The visitor then prepares their own file under a lamp.

- **Film:** 80 ray-traced frames in `public/film/d` (wide) and `public/film/m` (phone), played by `src/scripts/home.js`. The set is imagined; it does not depict a real court and must not be described as one. Rebuild it with `film/scene.py`, `film/grade.py` and `film/pack.py`.
- **Colour:** night `#0c0806`, umber `#2a1c12`, ivory `#f6ead6`, sun `#f3ab4c`, paper `#f1e4cc`. All taken from the footage. The only light surfaces are sheets of paper.
- **Type:** Rozha One for titles in English and Marathi. Anek Latin and Anek Devanagari for text.
- **Photographs:** real photos of the advocate, colour graded only. His face and the places in the pictures are not altered. The portrait stands in front of a blurred frame of the set.
- **Motion:** the film, the case file rising into view, the "Ready" stamp, and slow camera pushes on photos. With reduced motion the page shows still pictures.
- **Avoid:** cards in rows, small labels above headings, gradient text, gavels, superlatives, results, testimonials and offers.

## Where to edit

- `src/data/site.js`: phone, address, links, enrolment, qualifications, hours (blank fields stay hidden)
- `src/data/matters.js`: practice pages
- `src/data/codes.js`: IPC to BNS and CrPC to BNSS list
- Set `SITE_URL` when building anywhere other than Vercel, so search tags use the real domain.
