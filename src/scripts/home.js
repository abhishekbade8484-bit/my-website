import { gsap } from 'gsap';
import { ScrollTrigger } from 'gsap/ScrollTrigger';
import { gold } from './gold.js';
gsap.registerPlugin(ScrollTrigger);
const $ = (s) => document.querySelector(s), $$ = (s) => gsap.utils.toArray(s);
const dust = gold($('.stage'), $('.arch'));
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

  const [l1, l2] = $$('.line'), G = { s: 0 }; let grains; dust.then((r) => { grains = r; r?.set(G.s); r?.arrive(); });
  const tl = gsap.timeline({ defaults: { ease: 'none' }, scrollTrigger: { trigger: film, start: 'top top', end: 'bottom bottom', scrub: .8 } });
  tl.to(S, { f: COUNT - 1, duration: 100, onUpdate: () => draw() }, 0).to('.bar-t', { scaleX: 1, duration: 100 }, 0)
    .to('.title .txt', { autoAlpha: 0, y: -40, duration: 7, ease: 'power1.in' }, 3).to(G, { s: 1, duration: 13, onUpdate: () => grains?.set(G.s) }, 3).set('.title', { autoAlpha: 0 }, 16).fromTo('.stage', { '--veil': 1 }, { '--veil': 0, duration: 12 }, 4)
    // Each line arrives fast, drifts while it is read, and leaves on the next move of the camera.
    .fromTo(l1, { autoAlpha: 0, y: 34 }, { autoAlpha: 1, y: 6, duration: 5, ease: 'expo.out' }, 18).to(l1, { y: -6, duration: 10 }, 23).to(l1, { autoAlpha: 0, y: -26, duration: 4, ease: 'power2.in' }, 33)
    .fromTo(l2, { autoAlpha: 0, y: 34 }, { autoAlpha: 1, y: 6, duration: 5, ease: 'expo.out' }, 43).to(l2, { y: -6, duration: 11 }, 48).to(l2, { autoAlpha: 0, y: -26, duration: 4, ease: 'power2.in' }, 59)
    .fromTo('.end', { autoAlpha: 0, y: 34 }, { autoAlpha: 1, y: 0, duration: 7, ease: 'expo.out' }, 88);

  hero(tl);
}

// First screen only: dust in the light, and a lantern and slight tilt that follow the pointer.
function hero(tl) {
  const cv = $('.dust'), g = cv.getContext('2d'), arch = $('.arch'), born = performance.now(); let w, h, raf = 0, last = 0, ax, ay, aw;
  const size = () => { const r = Math.min(devicePixelRatio, 1.5), s = stage.getBoundingClientRect(), a = arch.getBoundingClientRect(); w = s.width; h = s.height; cv.width = w * r; cv.height = h * r; g.setTransform(r, 0, 0, r, 0, 0); ax = a.left + a.width / 2; ay = a.top - s.top + a.height * .5; aw = a.width; };
  size(); new ResizeObserver(size).observe(stage);
  const dot = document.createElement('canvas'); dot.width = dot.height = 32; const d = dot.getContext('2d'), gr = d.createRadialGradient(16, 16, 0, 16, 16, 16); gr.addColorStop(0, 'rgba(255,226,170,1)'); gr.addColorStop(.35, 'rgba(255,205,130,.45)'); gr.addColorStop(1, 'rgba(255,190,110,0)'); d.fillStyle = gr; d.fillRect(0, 0, 32, 32);
  const R = Math.random, n = w < 861 ? 34 : 80;
  // Half the dust hangs in the hall, half is stirred up around the arch.
  const P = Array.from({ length: n }, (_, i) => { const burst = i % 2, z = .35 + R() * .9; return { burst, z, x: burst ? ax + (R() - .5) * aw * .8 : R() * w, y: burst ? ay + (R() - .5) * aw * 1.1 : R() * h, vx: burst ? (R() - .5) * 190 : 0, vy: burst ? (R() - .6) * 90 : 0, p: R() * 6.3 }; });
  const m = { x: 0, y: 0, tx: 0, ty: 0 };
  const tick = (now) => {
    raf = requestAnimationFrame(tick); const dt = Math.min((now - last) / 1000, .05), age = (now - born) / 1000; last = now; g.clearRect(0, 0, w, h); g.globalCompositeOperation = 'lighter';
    for (const q of P) {
      if (q.burst && age < .7) continue;
      q.vx *= 1 - dt * .9; q.vy *= 1 - dt * .9; q.x += (q.vx + Math.sin(age * .35 + q.p) * 7 * q.z + 3) * dt; q.y += (q.vy - 5 * q.z + Math.cos(age * .3 + q.p) * 4) * dt;
      if (q.y < -10) q.y = h + 8; if (q.x > w + 10) q.x = -8; if (q.x < -10) q.x = w + 8;
      const near = Math.max(0, 1 - Math.hypot(q.x - ax, q.y - ay) / (aw * 1.5)), s = (3 + q.z * 5) * (1 + near * .3);
      g.globalAlpha = Math.min(1, (q.burst ? age - .7 : age) * 1.2) * (.16 + near * .5) * (.6 + .4 * Math.sin(age * .9 + q.p)); g.drawImage(dot, q.x - m.x * 16 * q.z - s / 2, q.y - m.y * 10 * q.z - s / 2, s, s);
    }
    m.x += (m.tx - m.x) * Math.min(1, dt * 5); m.y += (m.ty - m.y) * Math.min(1, dt * 5);
    if (Math.abs(m.tx - m.x) + Math.abs(m.ty - m.y) > .002) { const on = Math.min(1, Math.max(0, age - 3.5)); arch.style.setProperty('--px', (m.x * on).toFixed(3)); arch.style.setProperty('--py', (m.y * on).toFixed(3)); stage.style.setProperty('--lx', (m.x * 50 + 50).toFixed(2)); stage.style.setProperty('--ly', (m.y * 50 + 50).toFixed(2)); }
  };
  if (matchMedia('(hover:hover) and (pointer:fine)').matches) stage.addEventListener('pointermove', (e) => { m.tx = e.clientX / w * 2 - 1; m.ty = e.clientY / h * 2 - 1; }, { passive: true });
  // Nothing runs once the film has started.
  const run = () => { const on = tl.scrollTrigger.progress < .14 && !document.hidden; if (on && !raf) { last = performance.now(); raf = requestAnimationFrame(tick); } else if (!on && raf) { cancelAnimationFrame(raf); raf = 0; } cv.style.opacity = on ? 1 : 0; };
  addEventListener('scroll', run, { passive: true }); document.addEventListener('visibilitychange', run); run();
}
gsap.matchMedia().add('(prefers-reduced-motion:no-preference)', play);


// Asking for the opening always plays it, also where animations are turned off on the device.
for (const el of [$('.again'), $('.face')]) el.addEventListener('click', () => dust.then((r) => r?.replay()));
