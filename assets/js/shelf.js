// The bent wood shelf. It is drawn in code instead of loaded from a file, so the wood can really bend.
// Sizes are in metres and follow the proportions of the CAD renders in the SCP presentation.
const T = 0.01, D = 0.12;                              // thickness, depth from the wall
const RUN = 0.394, R = 0.052, ARC = R * Math.PI / 2, LEG = 0.1, LEN = RUN + ARC + LEG;
const GAP = 0.082, PEG = RUN + R - 0.205;               // height between the two shelves, distance between the two legs
const FREE = -PEG / 2 - 0.205;                          // where the free end of a shelf sits
const SLOTS = [0.205, RUN + ARC + GAP - R];             // where the other half crosses, measured along the wood

const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
const ease = t => (t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2);
const mix = (a, b, t) => a + (b - a) * t;

// a point on the wood: s along it, n out from its middle, b = how far it is bent (0 flat, 1 done)
function at(s, n, b) {
  const k = (Math.PI / 2) * b;
  let x = FREE + Math.min(s, RUN), y = GAP / 2, a = 0;
  if (s > RUN) {
    const u = Math.min(s - RUN, ARC); a = (k * u) / ARC;
    if (k > 1e-4) { const r = ARC / k; x += r * Math.sin(a); y -= r * (1 - Math.cos(a)); } else x += u;
    const rest = Math.max(0, s - RUN - ARC); x += rest * Math.cos(a); y -= rest * Math.sin(a);
  }
  return [x + n * Math.sin(a), y + n * Math.cos(a), a];
}

// a strip of wood between z0 and z1, n0 and n1, with slots cut half way in from one edge ('front', 'back' or '')
class Strip {
  constructor(G, wood, edge, z0, z1, n0, n1, side) {
    const zm = (z0 + z1) / 2, S = [0, LEN];
    for (let s = 0.03; s < LEN; s += 0.03) if (s < RUN || s > RUN + ARC) S.push(s);
    for (let i = 0; i <= 14; i++) S.push(RUN + (ARC * i) / 14);
    if (side) SLOTS.forEach(c => S.push(c - T / 2, c + T / 2));
    S.sort((a, b) => a - b);
    const s = S.filter((v, i) => !i || v - S[i - 1] > 1e-6), z = [z0, zm, z1];
    const cut = (i, j) => { const m = (s[i] + s[i + 1]) / 2; return !!side && SLOTS.some(c => Math.abs(m - c) < T / 2) && j === (side === 'front' ? 1 : 0); };
    const solid = (i, j) => i >= 0 && j >= 0 && i < s.length - 1 && j < 2 && !cut(i, j);
    this.v = []; const uv = [], idx = [[], []];
    const quad = (m, pts, dir) => { // pts: [s, n, z], dir: [along, out, z] direction the face looks in
      const o = this.v.length; pts.forEach(p => { this.v.push([...p, dir]); uv.push(...(m ? [p[0] * 6, dir[1] ? 0 : (p[1] - n0) / (n1 - n0)] : [p[0] * 1.7 + (side === 'back' ? 0.37 : 0), p[2] * 4 + (p[1] > 0 ? 0 : 0.31)])); });
      idx[m].push(o, o + 1, o + 2, o, o + 2, o + 3);
    };
    for (let i = 0; i < s.length - 1; i++) for (let j = 0; j < 2; j++) if (solid(i, j)) {
      const [a, b, c, d] = [s[i], s[i + 1], z[j], z[j + 1]];
      quad(0, [[a, n1, d], [b, n1, d], [b, n1, c], [a, n1, c]], [0, 1, 0]);
      quad(0, [[a, n0, c], [b, n0, c], [b, n0, d], [a, n0, d]], [0, -1, 0]);
      if (!solid(i, j + 1)) quad(1, [[a, n0, d], [b, n0, d], [b, n1, d], [a, n1, d]], [0, 0, 1]);
      if (!solid(i, j - 1)) quad(1, [[b, n0, c], [a, n0, c], [a, n1, c], [b, n1, c]], [0, 0, -1]);
      if (!solid(i + 1, j)) quad(1, [[b, n0, d], [b, n0, c], [b, n1, c], [b, n1, d]], [1, 0, 0]);
      if (!solid(i - 1, j)) quad(1, [[a, n0, c], [a, n0, d], [a, n1, d], [a, n1, c]], [-1, 0, 0]);
    }
    const g = this.geo = new G.BufferGeometry();
    g.setAttribute('position', new G.BufferAttribute(new Float32Array(this.v.length * 3), 3));
    g.setAttribute('normal', new G.BufferAttribute(new Float32Array(this.v.length * 3), 3));
    g.setAttribute('uv', new G.BufferAttribute(new Float32Array(uv), 2));
    g.setIndex([...idx[0], ...idx[1]]); g.addGroup(0, idx[0].length, 0); g.addGroup(idx[0].length, idx[1].length, 1);
    this.mesh = new G.Group();
    // one mesh per material, so the colours can be changed like on every other object
    [wood, edge].forEach((m, k) => { const h = g.clone(); h.clearGroups(); h.setIndex(idx[k]); h.attributes = g.attributes; this.mesh.add(new G.Mesh(h, m)); });
    this.bend(1);
  }
  bend(b) {
    if (this.b === b) return; this.b = b;
    const { position: p, normal: q } = this.geo.attributes;
    this.v.forEach(([s, n, z, [t, o, w]], i) => {
      const [x, y, a] = at(s, n, b), c = Math.cos(a), k = Math.sin(a);
      p.setXYZ(i, x, y, z); q.setXYZ(i, t * c + o * k, -t * k + o * c, w);
    });
    p.needsUpdate = q.needsUpdate = true;
  }
}

function paper(w, h, draw) { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h); return c; }

export function build(G) {
  let seed = 11; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
  const tex = (c, f = G.SRGBColorSpace) => { const t = new G.CanvasTexture(c); t.colorSpace = f; t.wrapS = t.wrapT = G.RepeatWrapping; t.anisotropy = 8; return t; };
  // grey grain, so one picture works for walnut and for ash: the material's colour does the rest
  const grain = tex(paper(1024, 512, (g, w, h) => {
    g.fillStyle = '#d8d8d8'; g.fillRect(0, 0, w, h);
    for (let i = 0; i < 260; i++) {
      const y = rnd() * h, a = 2 + rnd() * 7, f = 1 + Math.floor(rnd() * 2), ph = rnd() * 6.28, d = rnd();
      g.strokeStyle = d < 0.7 ? `rgba(40,30,24,${0.05 + rnd() * 0.2})` : `rgba(255,250,240,${0.08 + rnd() * 0.2})`; g.lineWidth = 0.6 + rnd() * (d < 0.7 ? 3 : 6); g.beginPath();
      for (let x = 0; x <= w; x += 16) g.lineTo(x, y + Math.sin((x / w) * 6.283 * f + ph) * a);
      g.stroke();
    }
    for (let i = 0; i < 1400; i++) { g.fillStyle = `rgba(25,16,10,${0.1 + rnd() * 0.25})`; g.fillRect(rnd() * w, rnd() * h, 6 + rnd() * 22, 1); }
  }));
  // the edge shows the thin layers glued together
  const plies = tex(paper(8, 140, (g, w, h) => { for (let i = 0; i < 7; i++) { g.fillStyle = i % 2 ? '#a9a19a' : '#e4ddd6'; g.fillRect(0, (i * h) / 7, w, h / 7); g.fillStyle = 'rgba(30,18,10,.45)'; g.fillRect(0, (i * h) / 7, w, 2); } }));
  const wood = new G.MeshStandardMaterial({ name: 'wood', map: grain, color: '#7d4c2c', roughness: 0.62 });
  const edge = new G.MeshStandardMaterial({ name: 'edge', map: plies, color: '#94623c', roughness: 0.75 });
  const card = new G.MeshStandardMaterial({ name: 'card', color: '#c79a67', roughness: 0.95, side: G.DoubleSide });
  const white = new G.MeshStandardMaterial({ name: 'packet', color: '#f3f1ec', roughness: 0.8 });

  const root = new G.Group(), tip = new G.Group(); tip.name = 'tip'; root.add(tip);
  const named = (n, m, p = tip) => { m.name = n; p.add(m); return m; };
  const a = new Strip(G, wood, edge, 0, D, -T / 2, T / 2, 'front'), b = new Strip(G, wood, edge, 0, D, -T / 2, T / 2, 'back');
  named('half_a', a.mesh); named('half_b', b.mesh);
  const veneers = [];
  for (let i = 0; i < 5; i++) { const v = new Strip(G, wood, edge, 0, 2 * D, -T / 2 + (i * T) / 5, -T / 2 + ((i + 1) * T) / 5, ''); named('veneer_' + i, v.mesh); veneers.push(v); }
  const box = new G.Group(); named('box', box, root);
  const W = 0.482, B = 0.178, H = D + 0.012, w = 0.004;
  const wall = (x, y, z, px, py, pz, rx = 0, rz = 0) => { const m = new G.Mesh(new G.BoxGeometry(x, y, z), card); m.position.set(px, py, pz); m.rotation.set(rx, 0, rz); box.add(m); return m; };
  wall(W, w, B, 0, w / 2, 0); wall(W, H, w, 0, H / 2, -B / 2); wall(W, H, w, 0, H / 2, B / 2); wall(w, H, B, -W / 2, H / 2, 0); wall(w, H, B, W / 2, H / 2, 0);
  const F = 0.086, q = 0.6; // open flaps
  wall(W, F, 0.003, 0, H + F / 2 * Math.cos(1.15), B / 2 + F / 2 * Math.sin(1.15), 1.15); wall(W, F, 0.003, 0, H + F / 2 * Math.cos(q), -B / 2 - F / 2 * Math.sin(q), -q);
  wall(0.003, F, B - 0.006, -W / 2 - F / 2 * Math.sin(1), H + F / 2 * Math.cos(1), 0, 0, 1); wall(0.003, F, B - 0.006, W / 2 + F / 2 * Math.sin(1), H + F / 2 * Math.cos(1), 0, 0, -1);
  const packet = named('packet', new G.Mesh(new G.BoxGeometry(0.21, 0.018, 0.078), white), root); packet.position.set(0, 0.014, 0);
  root.strips = { a, b, veneers };
  return root;
}

// bend: 0 two flat planks, 1 bent and slotted together.  pack: 0 on the wall, 1 in the box.
// make: 1 layers, 2 bent, 3 cut in two, 4 slotted, 5 on the wall, after that `pack` takes over.
export function pose(o, s) {
  const { a, b, veneers } = o.strips, m = s.make, k = i => ease(clamp((m - i) / 0.8));
  const making = m < 5.05, sheet = making && m < 3;
  const pack = making ? 0 : clamp(s.pack), curve = making ? 1 : ease(clamp(s.bend / 0.62)), join = making ? k(3.05) : ease(clamp((s.bend - 0.55) / 0.45));
  const out = Math.max(1 - join, ease(clamp(pack / 0.32))), go = ease(clamp((pack - 0.22) / 0.6)), drop = ease(clamp((pack - 0.5) / 0.5));
  const A = o.node('half_a'), B = o.node('half_b'), tip = o.node('tip'), box = o.node('box');
  const layers = making ? k(0) : 1, form = making ? k(1) : 1, split = making ? k(2) * (1 - join) : 0;

  A.visible = B.visible = !sheet;
  veneers.forEach((v, i) => { v.mesh.visible = sheet; if (sheet) { v.bend(form); v.mesh.position.set(0, (i - 2) * 0.03 * (1 - layers), -D); } });
  if (!sheet) { a.bend(curve); b.bend(curve); }
  // while it is being cut the two halves lie side by side, as in the sheet; then one turns over to meet the other
  const turn = making ? join : 1;
  B.rotation.z = Math.PI * turn;
  A.position.set(mix(0, (RUN + R) / 2 + 0.005 - PEG / 2, go), mix(0, 0.032, go), making ? -D * (1 - join) - 0.03 * split : 0);
  B.position.set(-A.position.x, -A.position.y, making ? 0.05 * split + 0.14 * Math.sin(Math.PI * Math.min(1, join * 1.0)) : out * 0.15 * (1 - drop));
  tip.rotation.x = -Math.PI / 2 * go;
  tip.position.y = mix(MID, 0.005 + 0.1 * (1 - drop), go);
  box.visible = go > 0.02; box.scale.set(1, Math.max(0.001, ease(clamp(go * 1.6 - 0.3))), 1);
  const pk = o.node('packet'); pk.visible = drop > 0.02; pk.position.y = 0.014 + 0.12 * (1 - drop);
  const hung = making ? k(4) : (1 - go) * join;
  o.wall = making ? hung : 1 - go; o.floor = making ? 0 : go;
  o.frameHeight = mix(MID * 2, 0.16, go); o.tilt = 0.34 * go; // look down into the box
}
export const MID = GAP / 2 + LEG + R - GAP + 0.004;
