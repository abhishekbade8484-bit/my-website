// The portrait as gold dust: it gathers from the floor on arrival, and blows away as the film starts.
// Drawn with WebGL; where graphics acceleration is off, a lighter canvas version runs the same motion.
const VS = `attribute vec3 a;attribute vec4 r;uniform vec4 box;uniform vec2 res;uniform float t,s,k,cell;varying vec3 c;varying float al;
void main(){
  vec2 to=box.xy+a.xy*box.zw;float w=box.z,h=box.w;
  float p=clamp((t-(1.-a.y)*.7-r.x*.4)/1.15,0.,1.),e=1.-pow(1.-p,3.);
  vec2 from=vec2(box.x+w*.5+(r.y-.5)*w*2.3,box.y+h*(1.02+r.z*.14));
  float g=r.w*6.283+e*4.5;vec2 pos=mix(from,to,e)+vec2(cos(g),sin(g)*.6)*sin(e*3.1416)*w*(.12+.34*r.y);
  float gone=smoothstep(2.05+r.z*.5,2.75+r.z*.6,t);
  pos.y-=gone*gone*h*.05*r.y;
  float q=clamp(s*1.75-a.x*.6-r.x*.15,0.,1.),q2=q*q;
  pos+=vec2(-w*(.35+1.5*r.y)*q2,-h*(r.z*.75-.2)*q2)+vec2(sin(q*6.+r.w*6.283),cos(q*5.+r.w*6.283))*w*.09*q;
  float intro=smoothstep(0.,.18,p)*(1.-gone),out_=step(.0001,s)*smoothstep(0.,.05,q)*(1.-smoothstep(.45+r.y*.3,1.,q));
  float fly=max(1.-e,q);al=max(intro,out_)*mix(.96,.6,fly);
  float l=a.z;c=mix(vec3(.30,.15,.05),vec3(.87,.60,.26),smoothstep(.05,.5,l));c=mix(c,vec3(1.,.95,.80),smoothstep(.5,.95,l));c=mix(c,vec3(1.,.76,.36),fly*.6);
  gl_Position=vec4(pos.x/res.x*2.-1.,1.-pos.y/res.y*2.,0.,1.);gl_PointSize=k*cell*mix(.75+l*.95,.7+r.w*1.3,fly);
}`;
const FS = `precision mediump float;varying vec3 c;varying float al;void main(){float d=length(gl_PointCoord-.5);float a=al*smoothstep(.5,.3,d);gl_FragColor=vec4(c*a,a*.75);}`;

const clamp = (v) => Math.min(1, Math.max(0, v)), ss = (a, b, v) => { const q = clamp((v - a) / (b - a)); return q * q * (3 - 2 * q); };

// One grain for each cell of the portrait. Plain dark areas get fewer, so the face reads as light.
function grains(img, W) {
  const H = Math.round(W / .717), o = document.createElement('canvas'); o.width = W; o.height = H;
  const x = o.getContext('2d'); x.beginPath(); x.moveTo(0, H); x.lineTo(0, H * .36); x.bezierCurveTo(0, H * .2, W * .24, H * .07, W / 2, 0); x.bezierCurveTo(W * .76, H * .07, W, H * .2, W, H * .36); x.lineTo(W, H); x.clip(); x.drawImage(img, 0, 0, W, H);
  const px = x.getImageData(0, 0, W, H).data, d = [], R = Math.random;
  for (let j = 0; j < H; j++) for (let i = 0; i < W; i++) { const n = (j * W + i) * 4; if (px[n + 3] < 128) continue; const l = (px[n] * .3 + px[n + 1] * .59 + px[n + 2] * .11) / 255; if (l < .3 && R() > .22 + l * 1.4) continue; d.push((i + .5 + (R() - .5) * .5) / W, (j + .5 + (R() - .5) * .5) / H, l, R(), R(), R(), R()); }
  return new Float32Array(d);
}
function withGL(cv, img) {
  const gl = cv.getContext('webgl', { alpha: true, premultipliedAlpha: true, antialias: false }); if (!gl) return null;
  const prog = gl.createProgram(); for (const [type, src] of [[gl.VERTEX_SHADER, VS], [gl.FRAGMENT_SHADER, FS]]) { const o = gl.createShader(type); gl.shaderSource(o, src); gl.compileShader(o); gl.attachShader(prog, o); }
  gl.linkProgram(prog); if (!gl.getProgramParameter(prog, gl.LINK_STATUS)) return null; gl.useProgram(prog);
  const W = innerWidth < 861 ? 112 : 168, d = grains(img, W);
  gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, d, gl.STATIC_DRAW);
  [['a', 3, 0], ['r', 4, 12]].forEach(([n, c, off]) => { const q = gl.getAttribLocation(prog, n); gl.enableVertexAttribArray(q); gl.vertexAttribPointer(q, c, gl.FLOAT, false, 28, off); });
  gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA); gl.clearColor(0, 0, 0, 0);
  const u = (n) => gl.getUniformLocation(prog, n), U = { box: u('box'), res: u('res'), t: u('t'), s: u('s'), k: u('k'), cell: u('cell') };
  return {
    size(b, w, h, k) { gl.viewport(0, 0, cv.width, cv.height); gl.uniform4f(U.box, ...b); gl.uniform2f(U.res, w, h); gl.uniform1f(U.k, k); gl.uniform1f(U.cell, b[2] / W); },
    clear() { gl.clear(gl.COLOR_BUFFER_BIT); },
    draw(t, s) { gl.clear(gl.COLOR_BUFFER_BIT); gl.uniform1f(U.t, t); gl.uniform1f(U.s, s); gl.drawArrays(gl.POINTS, 0, d.length / 7); },
  };
}
function withCanvas(old, img) {
  // A canvas that has been asked for WebGL cannot always give a 2D context, so use a fresh one.
  const cv = old.cloneNode(); old.replaceWith(cv); const g = cv.getContext('2d'), W = 78, d = grains(img, W), tones = ['#7a481b', '#b67b35', '#dba14c', '#efc070', '#f8dca0', '#fff1cf']; let b, w0, h0;
  return {
    cv, size(box, w, h, k) { b = box; w0 = w; h0 = h; g.setTransform(k, 0, 0, k, 0, 0); }, clear() { g.clearRect(0, 0, w0, h0); },
    draw(t, s) {
      g.clearRect(0, 0, w0, h0); const [X, Y, w, h] = b, cell = w / W;
      for (let n = 0; n < d.length; n += 7) {
        const u = d[n], v = d[n + 1], l = d[n + 2], r = d[n + 3], y = d[n + 4], z = d[n + 5], o = d[n + 6];
        const p = clamp((t - (1 - v) * .7 - r * .4) / 1.15), e = 1 - (1 - p) ** 3, a = o * 6.283 + e * 4.5, m = Math.sin(e * 3.1416) * w * (.12 + .34 * y), gone = ss(2.05 + z * .5, 2.75 + z * .6, t), q = clamp(s * 1.75 - u * .6 - r * .15);
        const al = Math.max(ss(0, .18, p) * (1 - gone), s > 0 ? ss(0, .05, q) * (1 - ss(.45 + y * .3, 1, q)) : 0); if (al < .02) continue;
        const fx = X + w * .5 + (y - .5) * w * 2.3, fy = Y + h * (1.02 + z * .14);
        const x = fx + (X + u * w - fx) * e + Math.cos(a) * m - w * (.35 + 1.5 * y) * q * q + Math.sin(q * 6 + o * 6.283) * w * .09 * q, yy = fy + (Y + v * h - fy) * e + Math.sin(a) * .6 * m - h * (z * .75 - .2) * q * q + Math.cos(q * 5 + o * 6.283) * w * .09 * q;
        const c = cell * (.7 + l * .5); g.globalAlpha = al; g.fillStyle = tones[Math.min(5, l * 7 | 0)]; g.fillRect(x - c / 2, yy - c / 2, c, c);
      }
    },
  };
}

export async function gold(stage, arch) {
  const cv = stage.querySelector('.gold'), img = arch.querySelector('img'), face = arch.querySelector('.face'), name = arch.querySelector('figcaption'), back = arch.querySelector('.back');
  if (!img.complete) await new Promise((r) => { img.onload = img.onerror = r; }); if (!img.naturalWidth) return null;
  const pen = withGL(cv, img) || withCanvas(cv, img), view = pen.cv || cv;
  const END = 3.5, SPEED = .82; let t = END, own = 0, film = 0, raf = 0, last = 0, mode = '', clean = false;
  function paint() {
    const s = Math.max(own, film), idle = t >= END && s <= 0, edge = (s * 1.75 - .08) / .6 * 100;
    img.style.opacity = ss(2.05, 2.85, t); name.style.opacity = ss(2.4, 3.2, t); back.style.opacity = ss(.4, 1.5, t);
    face.style.maskImage = s > 0 ? `linear-gradient(90deg,transparent ${edge - 14}%,#000 ${edge + 6}%)` : ''; arch.style.setProperty('--s', s);
    if (idle) { if (!clean) pen.clear(); clean = true; } else { pen.draw(t, s); clean = false; }
  }
  const size = () => { const k = Math.min(devicePixelRatio, 1.5), a = arch.getBoundingClientRect(), b = stage.getBoundingClientRect(); view.width = b.width * k; view.height = b.height * k; pen.size([a.left - b.left, a.top - b.top, a.width, a.height], b.width, b.height, k); clean = false; paint(); };
  const step = (now) => {
    const dt = Math.min((now - last) / 1000, .06); last = now;
    if (mode === 'out') { own += dt / 1.5; if (own >= 1) { own = 0; t = 0; mode = 'in'; } } else { t += dt * SPEED; if (t >= END) { t = END; mode = ''; } }
    paint(); raf = mode ? requestAnimationFrame(step) : 0;
  };
  const go = (m) => { if (mode) return; mode = m; if (m === 'in') t = 0; last = performance.now(); raf ||= requestAnimationFrame(step); };
  // If the photo is already on show, it scatters first and then gathers again.
  const seen = () => +getComputedStyle(img).opacity > .05, first = seen(); arch.classList.add('on');
  new ResizeObserver(size).observe(stage); size();
  return { set(s) { film = s; paint(); }, arrive() { if (film > 0) return; if (!first) { t = 0; paint(); } const f = () => { if (document.hidden) return; document.removeEventListener('visibilitychange', f); go(first ? 'out' : 'in'); }; document.addEventListener('visibilitychange', f); f(); }, replay() { if (film <= .02) go('out'); } };
}
