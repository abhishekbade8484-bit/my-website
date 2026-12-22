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
    .fromTo(l1, { autoAlpha: 0, y: 60 }, { autoAlpha: 1, y: 0, duration: 7 }, 18).to(l1, { autoAlpha: 0, y: -40, duration: 6 }, 32)
    .fromTo(l2, { autoAlpha: 0, y: 60 }, { autoAlpha: 1, y: 0, duration: 7 }, 42).to(l2, { autoAlpha: 0, y: -40, duration: 6 }, 58)
    .fromTo('.end', { autoAlpha: 0, y: 40 }, { autoAlpha: 1, y: 0, duration: 7 }, 88);
  gsap.from('.title h1', { autoAlpha: 0, scale: 1.08, letterSpacing: '.03em', transformOrigin: '0 100%', duration: 2.2, ease: 'expo.out', delay: .15 });
  gsap.from('.title .under', { autoAlpha: 0, duration: 1.4, delay: 1 });

  gsap.from('.docket', { rotateX: 38, rotateZ: -4, y: 160, scale: .9, transformOrigin: '50% 100%', ease: 'none', scrollTrigger: { trigger: '.file', start: 'top 80%', end: 'top 5%', scrub: .6 } });
  $$('.office figure img,.poster>img').forEach((im) => gsap.fromTo(im, { scale: 1.16 }, { scale: 1, ease: 'none', scrollTrigger: { trigger: im.parentElement, start: 'top bottom', end: 'bottom top', scrub: .6 } }));
  $$('.matters li').forEach((li) => gsap.from(li, { autoAlpha: 0, x: -50, ease: 'none', scrollTrigger: { trigger: li, start: 'top 98%', end: 'top 78%', scrub: .5 } }));
}
gsap.matchMedia().add('(prefers-reduced-motion:no-preference)', play);

const bg = $$('.scenes .bg img');
$$('.matters a').forEach((a, i) => { const on = () => bg.forEach((b, j) => b.classList.toggle('on', i === j)); a.addEventListener('pointerenter', on); a.addEventListener('focus', on);
  if (matchMedia('(hover:none)').matches) new IntersectionObserver(([e]) => e.isIntersecting && on(), { rootMargin: '-45% 0px -45% 0px' }).observe(a); });
