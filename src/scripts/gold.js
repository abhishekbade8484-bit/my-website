// The portrait as gold dust: it gathers from the floor on arrival, and blows away as the film starts.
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

export async function gold(stage, arch) {
  const cv = stage.querySelector('.gold'), img = arch.querySelector('img'), face = arch.querySelector('.face');
  const gl = cv.getContext('webgl', { alpha: true, premultipliedAlpha: true, antialias: false }); if (!gl) return null;
  try { await img.decode(); } catch { return null; }
  const prog = gl.createProgram(); for (const [type, src] of [[gl.VERTEX_SHADER, VS], [gl.FRAGMENT_SHADER, FS]]) { const o = gl.createShader(type); gl.shaderSource(o, src); gl.compileShader(o); gl.attachShader(prog, o); }
  gl.linkProgram(prog); if (!gl.getProgramParameter(prog, gl.LINK_STATUS)) return null; gl.useProgram(prog);
  // One grain for each cell of the portrait. Plain dark areas get fewer, so the face reads as light.
  const W = innerWidth < 861 ? 112 : 168, H = Math.round(W / .717), o = document.createElement('canvas'); o.width = W; o.height = H;
  const x = o.getContext('2d'); x.beginPath(); x.moveTo(0, H); x.lineTo(0, H * .36); x.bezierCurveTo(0, H * .2, W * .24, H * .07, W / 2, 0); x.bezierCurveTo(W * .76, H * .07, W, H * .2, W, H * .36); x.lineTo(W, H); x.clip(); x.drawImage(img, 0, 0, W, H);
  const px = x.getImageData(0, 0, W, H).data, d = [], R = Math.random;
  for (let j = 0; j < H; j++) for (let i = 0; i < W; i++) { const n = (j * W + i) * 4; if (px[n + 3] < 128) continue; const l = (px[n] * .3 + px[n + 1] * .59 + px[n + 2] * .11) / 255; if (l < .3 && R() > .22 + l * 1.4) continue; d.push((i + .5 + (R() - .5) * .5) / W, (j + .5 + (R() - .5) * .5) / H, l, R(), R(), R(), R()); }
  gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(d), gl.STATIC_DRAW);
  [['a', 3, 0], ['r', 4, 12]].forEach(([n, c, off]) => { const q = gl.getAttribLocation(prog, n); gl.enableVertexAttribArray(q); gl.vertexAttribPointer(q, c, gl.FLOAT, false, 28, off); });
  gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA);
  const u = (n) => gl.getUniformLocation(prog, n), U = { box: u('box'), res: u('res'), t: u('t'), s: u('s'), k: u('k'), cell: u('cell') };
  const END = 3.5, me = { s: 0, draw }; let k = 1, clean = false;
  const size = () => { k = Math.min(devicePixelRatio, 1.5); const a = arch.getBoundingClientRect(), b = stage.getBoundingClientRect(); cv.width = b.width * k; cv.height = b.height * k; gl.viewport(0, 0, cv.width, cv.height); gl.uniform4f(U.box, a.left - b.left, a.top - b.top, a.width, a.height); gl.uniform2f(U.res, b.width, b.height); gl.uniform1f(U.k, k); gl.uniform1f(U.cell, a.width / W); clean = false; draw(); };
  // The photo's own fade-in is the clock, so grains and photo cannot drift apart. A late arrival skips the gathering.
  const clock = img.getAnimations()[0]; if (clock && clock.playState !== 'finished' && clock.currentTime < 1500) { clock.currentTime = 0; face.querySelector('figcaption').getAnimations().forEach((c) => { c.currentTime = 0; }); }
  const time = () => { if (!clock || clock.playState === 'finished' || clock.playState === 'idle') return END; return clock.currentTime / 1000; };
  function draw() {
    const t = time(), idle = t >= END && me.s <= 0; if (idle && clean) return;
    gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT); clean = idle; if (idle) return;
    gl.uniform1f(U.t, t); gl.uniform1f(U.s, me.s); gl.drawArrays(gl.POINTS, 0, d.length / 7);
  }
  me.set = (s) => { me.s = s; const edge = (s * 1.75 - .08) / .6 * 100; face.style.maskImage = s > 0 ? `linear-gradient(90deg,transparent ${edge - 14}%,#000 ${edge + 6}%)` : ''; arch.style.setProperty('--s', s); draw(); };
  me.busy = () => time() < END;
  const loop = () => { draw(); if (me.busy()) requestAnimationFrame(loop); else draw(); };
  new ResizeObserver(size).observe(stage); size(); loop(); return me;
}
