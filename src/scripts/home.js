import { gsap } from 'gsap';
import { ScrollTrigger } from 'gsap/ScrollTrigger';
gsap.registerPlugin(ScrollTrigger);
const $ = (s) => document.querySelector(s), $$ = (s) => gsap.utils.toArray(s);
const COUNT = 80, film = $('.film'), stage = $('.stage');

function play() {
  document.documentElement.classList.add('play'); film.classList.add('on');
  const dir = innerWidth / innerHeight < 1 ? 'm' : 'd', cv = document.createElement('canvas'), g = cv.getContext('2d');
  cv.setAttribute('aria-hidden', 'true'); stage.prepend(cv); stage.querySelector('picture').after(cv);
  const fr = Array(COUNT), S = { f: 0 }; let shown = '';
  const near = (i) => { for (let d = 0; d < COUNT; d++) { if (fr[i - d]) return i - d; if (fr[i + d]) return i + d; } return -1; };
  function draw(force) {
    const a = Math.floor(S.f), t = S.f - a, i = near(a), j = fr[a] && fr[a + 1] ? a + 1 : -1, key = i + '|' + j + '|' + t.toFixed(2);
    if (i < 0 || (key === shown && !force)) return; shown = key;
    const im = fr[i], s = Math.max(cv.width / im.width, cv.height / im.height), w = im.width * s, h = im.height * s, x = (cv.width - w) / 2, y = (cv.height - h) / 2;
    g.globalAlpha = 1; g.drawImage(im, x, y, w, h); if (j > 0 && t > .02) { g.globalAlpha = t; g.drawImage(fr[j], x, y, w, h); }
  }
  const size = () => { const r = Math.min(devicePixelRatio, 1.5); cv.width = stage.clientWidth * r; cv.height = stage.clientHeight * r; draw(true); };
  new ResizeObserver(size).observe(stage);
  // Coarse frames first, so the film can be scrubbed long before everything has arrived.
  const order = []; for (const st of [16, 8, 4, 2, 1]) for (let i = 0; i < COUNT; i += st) if (!order.includes(i)) order.push(i);
  order.splice(1, 0, ...order.splice(order.indexOf(COUNT - 1), 1));
  const next = async () => { const i = order.shift(); if (i === undefined) return; try { const im = new Image(); im.src = `/film/${dir}/${String(i).padStart(2, '0')}.webp`; await im.decode(); fr[i] = im; draw(true); } catch {} next(); };
  for (let k = 0; k < 6; k++) next();

  const [l1, l2] = $$('.line');
  const tl = gsap.timeline({ defaults: { ease: 'none' }, scrollTrigger: { trigger: film, start: 'top top', end: 'bottom bottom', scrub: .8 } });
  tl.to(S, { f: COUNT - 1, duration: 100, onUpdate: () => draw() }, 0).to('.bar-t', { scaleX: 1, duration: 100 }, 0)
    .to('.title', { autoAlpha: 0, yPercent: -14, duration: 10, ease: 'power1.in' }, 5)
    // Each line arrives fast, drifts while it is read, and leaves on the next move of the camera.
    .fromTo(l1, { autoAlpha: 0, y: 34 }, { autoAlpha: 1, y: 6, duration: 5, ease: 'expo.out' }, 18).to(l1, { y: -6, duration: 10 }, 23).to(l1, { autoAlpha: 0, y: -26, duration: 4, ease: 'power2.in' }, 33)
    .fromTo(l2, { autoAlpha: 0, y: 34 }, { autoAlpha: 1, y: 6, duration: 5, ease: 'expo.out' }, 43).to(l2, { y: -6, duration: 11 }, 48).to(l2, { autoAlpha: 0, y: -26, duration: 4, ease: 'power2.in' }, 59)
    .fromTo('.end', { autoAlpha: 0, y: 34 }, { autoAlpha: 1, y: 0, duration: 7, ease: 'expo.out' }, 88);
  gsap.from('.title h1', { autoAlpha: 0, y: 24, duration: 1.8, ease: 'expo.out', delay: .15 });
  gsap.from('.title .under', { autoAlpha: 0, duration: 1.4, delay: 1 });

}
gsap.matchMedia().add('(prefers-reduced-motion:no-preference)', play);

// Opening a practice area brings its scene onto the desk.
const bg = $$('.scenes .bg img');
$$('.matters details').forEach((d, i) => d.addEventListener('toggle', () => { if (d.open) bg.forEach((b, j) => b.classList.toggle('on', i === j)); }));
