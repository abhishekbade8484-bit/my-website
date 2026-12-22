import { gsap } from 'gsap';
import { ScrollTrigger } from 'gsap/ScrollTrigger';
gsap.registerPlugin(ScrollTrigger);
const mm = gsap.matchMedia(), stick = document.querySelector('.hero-stick'), img = document.querySelector('.face');
const bow = () => { const k = document.getElementById('docket'), t = gsap.timeline({ paused: true });
  gsap.set('.bow .t1,.bow .t2', { strokeDasharray: 1, strokeDashoffset: 1 }); gsap.set('.bow rect', { scale: 0, transformOrigin: '50% 50%' });
  t.to('.bow .t1', { strokeDashoffset: 0, duration: .6, stagger: .12, ease: 'power3.inOut' }).to('.bow rect', { scale: 1, duration: .3, ease: 'power3.out' }, '-=.25').to('.bow .t2', { strokeDashoffset: 0, duration: .35, ease: 'power2.out' }, '-=.15');
  k.addEventListener('tie', (e) => (e.detail ? t.play() : t.reverse())); if (k.classList.contains('done')) t.play(); };

async function hero(still) {
  if (!img.complete) await new Promise((ok) => img.addEventListener('load', ok, { once: true }));
  const { mountTape } = await import('./tape.js'); const k = mountTape(stick, img, still); if (!k) return;
  if (still) return k.draw();
  const { S, draw } = k; let live = true, last = 0;
  new IntersectionObserver(([e]) => (live = e.isIntersecting)).observe(stick);
  gsap.to(S, { drawn: 1, duration: 2.1, ease: 'power2.inOut' });
  const desk = innerWidth > 860;
  gsap.to(S, { pull: 1, ease: 'none', scrollTrigger: { trigger: '.hero', start: desk ? 'top top' : 'top -8%', end: desk ? 'bottom bottom' : 'bottom 45%', scrub: .6 } });
  if (matchMedia('(hover:hover)').matches) { const x = gsap.quickTo(S, 'mx', { duration: .9, ease: 'power3' }), y = gsap.quickTo(S, 'my', { duration: .9, ease: 'power3' }); stick.addEventListener('pointermove', (e) => { x(e.clientX / innerWidth * 2 - 1); y(1 - e.clientY / innerHeight * 2); }); }
  gsap.ticker.add((t) => { if (!live || document.hidden || t - last < 1 / 61) return; last = t; S.t = t; draw(); });
}
const idle = window.requestIdleCallback || ((f) => setTimeout(f, 200));
mm.add('(prefers-reduced-motion:reduce)', () => { idle(() => hero(true)); });
mm.add('(prefers-reduced-motion:no-preference)', () => {
  idle(() => hero(false)); bow();
  gsap.from('.docket', { rotate: -3, y: 70, ease: 'none', scrollTrigger: { trigger: '.file', start: 'top 85%', end: 'top 15%', scrub: .5 } });
  gsap.fromTo('.office figure', { clipPath: 'inset(14% 18% 14% 18%)' }, { clipPath: 'inset(0% 0% 0% 0%)', ease: 'none', scrollTrigger: { trigger: '.office', start: 'top 95%', end: 'top 25%', scrub: .5 } });
  gsap.fromTo('.office img', { scale: 1.18 }, { scale: 1, ease: 'none', scrollTrigger: { trigger: '.office', start: 'top bottom', end: 'bottom top', scrub: .5 } });
  gsap.utils.toArray('.tape').forEach((t) => gsap.from(t, { scaleX: 0, ease: 'none', scrollTrigger: { trigger: t, start: 'top 98%', end: 'top 45%', scrub: .4 } }));
});
