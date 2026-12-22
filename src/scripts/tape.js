// The red cotton tape used on Indian case files: a knot around the portrait that is pulled straight by scrolling.
import { Scene, OrthographicCamera, WebGLRenderer, BufferGeometry, BufferAttribute, Mesh, MeshStandardMaterial, MeshBasicMaterial, PlaneGeometry, TextureLoader, CanvasTexture, DirectionalLight, HemisphereLight, CatmullRomCurve3, Vector3, DoubleSide, RepeatWrapping, SRGBColorSpace, AlwaysStencilFunc, EqualStencilFunc, ReplaceStencilOp } from 'three';

const N = 420;
// x, y, z in portrait heights, origin at the portrait centre. z < 0 passes behind him.
const KNOT = [
  [-.86,1.7,-.3],[-.8,1.0,-.3],[-.66,.56,-.3],[-.38,.3,-.32],[0,.24,-.36],[.44,.13,-.3],[.57,-.1,-.1],[.36,-.27,.14],[-.02,-.31,.2],[-.36,-.24,.14],[-.57,-.04,-.05],
  [-.5,.24,-.25],[-.14,.4,-.35],[.3,.37,-.35],[.62,.16,-.05],[.6,-.18,.34],[.28,-.42,.46],[-.1,-.45,.46],[-.44,-.4,.36],[-.64,-.2,.2],[-.62,.08,-.1],[-.2,.12,-.5],[.3,.0,-.5],[.7,-.02,-.3],[1.05,.12,.0],[1.8,.3,.0],
].map((p) => new Vector3(...p));

function weave() {
  const c = document.createElement('canvas'); c.width = c.height = 64; const g = c.getContext('2d');
  g.fillStyle = '#d3242b'; g.fillRect(0, 0, 64, 64);
  for (let y = 0; y < 64; y += 4) for (let x = 0; x < 64; x += 4) { g.fillStyle = (x + y) % 8 ? 'rgba(255,255,255,.10)' : 'rgba(70,0,0,.16)'; g.fillRect(x, y, 4, 3); }
  g.fillStyle = 'rgba(90,0,5,.45)'; g.fillRect(0, 0, 64, 5); g.fillRect(0, 59, 64, 5);
  const t = new CanvasTexture(c); t.wrapS = t.wrapT = RepeatWrapping; t.colorSpace = SRGBColorSpace; t.anisotropy = 8; return t;
}

export function mountTape(host, img, still) {
  const canvas = document.createElement('canvas'); canvas.setAttribute('aria-hidden', 'true');
  let r; try { r = new WebGLRenderer({ canvas, alpha: true, antialias: true, stencil: true, powerPreference: 'low-power' }); } catch { return null; }
  r.setPixelRatio(Math.min(devicePixelRatio, 2)); host.appendChild(canvas);
  const scene = new Scene(), cam = new OrthographicCamera(0, 1, 1, 0, -4000, 4000);
  scene.add(new HemisphereLight(0xffffff, 0x9a4038, 1.5)); const sun = new DirectionalLight(0xffffff, 1.9); sun.position.set(-.5, .9, 1); scene.add(sun);
  // Invisible copy of the portrait: hides tape behind him, and marks where a shadow may fall.
  const tex = new TextureLoader().load(img.currentSrc || img.src, () => draw());
  const mask = new Mesh(new PlaneGeometry(1, 1), new MeshBasicMaterial({ map: tex, alphaTest: .5, colorWrite: false, stencilWrite: true, stencilRef: 1, stencilFunc: AlwaysStencilFunc, stencilZPass: ReplaceStencilOp })); mask.renderOrder = 0; scene.add(mask);
  const geo = new BufferGeometry(), pos = new Float32Array(N * 6), uv = new Float32Array(N * 4), idx = [];
  for (let i = 0; i < N - 1; i++) { const a = i * 2; idx.push(a, a + 1, a + 2, a + 1, a + 3, a + 2); }
  geo.setAttribute('position', new BufferAttribute(pos, 3)); geo.setAttribute('uv', new BufferAttribute(uv, 2)); geo.setIndex(idx);
  const tape = new Mesh(geo, new MeshStandardMaterial({ map: weave(), side: DoubleSide, roughness: .72, stencilWrite: true, stencilRef: 0, stencilFunc: AlwaysStencilFunc, stencilZPass: ReplaceStencilOp })); tape.frustumCulled = false; tape.renderOrder = 2;
  const shade = new Mesh(geo, new MeshBasicMaterial({ color: 0x120608, transparent: true, opacity: .3, side: DoubleSide, depthWrite: false, stencilWrite: true, stencilRef: 1, stencilFunc: EqualStencilFunc })); shade.frustumCulled = false; shade.renderOrder = 1;
  scene.add(shade, tape);
  const base = new CatmullRomCurve3(KNOT, false, 'centripetal').getSpacedPoints(N - 1);
  const S = { pull: 0, drawn: still ? 1 : 0, mx: 0, my: 0, t: 0 };
  let W = 1, H = 1, P = 1, cx = 0, cy = 0, w = 30;
  const p = Array.from({ length: N }, () => new Vector3()), T = new Vector3(), B = new Vector3(), Z = new Vector3(0, 0, 1), U = new Vector3();
  function size() {
    const h = host.getBoundingClientRect(), b = img.getBoundingClientRect(); W = h.width; H = Math.round(innerWidth > 860 ? h.height : b.bottom - h.top); canvas.style.height = H + 'px'; P = b.height; cx = b.left - h.left + b.width / 2; cy = H - (b.top - h.top + b.height / 2);
    r.setSize(W, H, false); cam.right = W; cam.top = H; cam.updateProjectionMatrix();
    mask.scale.set(b.width, b.height, 1); mask.position.set(cx, cy, 0); w = Math.max(17, P * .052); shade.position.set(w * .22, -w * .5, -w * .2); draw();
  }
  function draw() {
    const ease = (x) => x * x * (3 - 2 * x), floor = innerWidth > 860 ? 13 : cy - P / 2 + 13;
    for (let i = 0; i < N; i++) {
      const u = i / (N - 1), k = ease(Math.min(1, Math.max(0, S.pull * 1.7 - (1 - u) * .7))), b = base[i], z = b.z * P;
      const sway = Math.sin(S.t * .8 + u * 9) * P * .006 * (1 - k);
      const x0 = cx + b.x * P + sway + S.mx * z * .16, y0 = cy + b.y * P + sway * .7 + S.my * z * .16;
      const x1 = -60 + u * (W + 120), y1 = floor + Math.sin(u * 7 + S.t) * 3 * (1 - k);
      p[i].set(x0 + (x1 - x0) * k, y0 + (y1 - y0) * k, z + (60 - z) * k);
    }
    let len = 0;
    for (let i = 0; i < N; i++) {
      T.subVectors(p[Math.min(N - 1, i + 1)], p[Math.max(0, i - 1)]).normalize();
      const u = i / (N - 1), flat = S.pull; // the band leans as it turns, like cloth
      U.set(Math.sin(u * 13) * .38 * (1 - flat), Math.cos(u * 11) * .35 * (1 - flat), 1).normalize(); B.crossVectors(U, T).normalize();
      if (i) len += p[i].distanceTo(p[i - 1]);
      const a = i * 6; pos[a] = p[i].x + B.x * w / 2; pos[a + 1] = p[i].y + B.y * w / 2; pos[a + 2] = p[i].z + B.z * w / 2; pos[a + 3] = p[i].x - B.x * w / 2; pos[a + 4] = p[i].y - B.y * w / 2; pos[a + 5] = p[i].z - B.z * w / 2;
      const c = i * 4; uv[c] = uv[c + 2] = len / (w * 1.4); uv[c + 1] = 0; uv[c + 3] = 1;
    }
    geo.attributes.position.needsUpdate = geo.attributes.uv.needsUpdate = true; geo.computeVertexNormals();
    geo.setDrawRange(0, Math.floor((N - 1) * S.drawn) * 6); r.render(scene, cam);
  }
  new ResizeObserver(size).observe(host); size();
  return { S, draw, canvas };
}
