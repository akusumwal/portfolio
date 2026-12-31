// Draws the 3D objects. One WebGL renderer is shared by every canvas on the page:
// each canvas on the page is a plain 2D canvas that receives a finished frame.
import * as T from '../vendor/three.bundle.js';
import { OBJECTS } from './objects.js';

const MODELS = new URL('../models/', import.meta.url).href;
export const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;

let gl = null, env = null, failed = false;
const views = new Set();
let probe;

function renderer() {
  if (gl || failed) return gl;
  try {
    gl = new T.WebGLRenderer({ antialias: true, alpha: true, preserveDrawingBuffer: true, powerPreference: 'high-performance' });
  } catch (e) { failed = true; return null; }
  gl.toneMapping = T.NeutralToneMapping;
  gl.toneMappingExposure = 1.02;
  gl.shadowMap.enabled = true;
  gl.shadowMap.type = T.PCFShadowMap;
  gl.setClearColor(0x000000, 0);
  env = studio(gl);
  // phones can take the graphics memory back; rebuild the light when they return it
  gl.domElement.addEventListener('webglcontextlost', e => e.preventDefault());
  gl.domElement.addEventListener('webglcontextrestored', () => { env = studio(gl); views.forEach(v => { v.scene.environment = env; v.dirty = true; }); wake(); });
  return gl;
}

// A photo studio made of boxes: soft light above and to both sides, dark gaps between.
function studio(r) {
  const s = new T.Scene();
  const box = (w, h, d, x, y, z, v) => {
    const m = new T.Mesh(new T.BoxGeometry(w, h, d), new T.MeshBasicMaterial({ color: new T.Color(v, v, v * 1.0), side: T.DoubleSide }));
    m.position.set(x, y, z); s.add(m); return m;
  };
  box(20, 12, 20, 0, 2, 0, 0.3);
  box(8, 0.1, 5, 0, 7.6, 0.5, 7);
  // tall lights and dark flags all the way round, so round steel gets stripes
  const ring = [[0.35, 1.5, 4.5], [0.95, 0.7, 0.04], [1.6, 1.1, 5], [2.4, 0.8, 0.05], [3.0, 1.2, 3], [3.75, 0.7, 0.04], [4.5, 1.2, 5.5], [5.3, 0.9, 0.05], [5.9, 0.5, 2.6]];
  for (const [a, w, v] of ring) { const m = box(w * 2.6, 9, 0.1, Math.sin(a) * 8.8, 1.8, Math.cos(a) * 8.8, v); m.lookAt(0, 1.8, 0); }
  box(20, 0.1, 20, 0, -3.6, 0, 0.55);
  const p = new T.PMREMGenerator(r);
  const t = p.fromScene(s, 0.035).texture;
  p.dispose();
  return t;
}

function grain() {
  const c = document.createElement('canvas'); c.width = 512; c.height = 256;
  const g = c.getContext('2d');
  g.fillStyle = '#dcbd92'; g.fillRect(0, 0, 512, 256);
  let seed = 7; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
  for (let i = 0; i < 90; i++) {
    const y = rnd() * 256, a = 1 + rnd() * 4, f = 1 + Math.floor(rnd() * 2), ph = rnd() * 6.28;
    g.strokeStyle = `rgba(${120 + rnd() * 40},${78 + rnd() * 30},${40 + rnd() * 20},${0.05 + rnd() * 0.16})`;
    g.lineWidth = 0.5 + rnd() * 2.2; g.beginPath();
    for (let x = 0; x <= 512; x += 16) g.lineTo(x, y + Math.sin((x / 512) * 6.283 * f + ph) * a);
    g.stroke();
  }
  const t = new T.CanvasTexture(c);
  t.colorSpace = T.SRGBColorSpace; t.wrapS = t.wrapT = T.RepeatWrapping; t.anisotropy = 8;
  return t;
}

const loader = new T.GLTFLoader().setMeshoptDecoder(T.MeshoptDecoder);
const files = {};
const load = f => (files[f] ||= loader.loadAsync(MODELS + f));
const fetch3d = d => (d.build ? { scene: d.build(T) } : load(d.file)); // most objects are files, the shelf is drawn in code

class Obj {
  constructor(id, gltf) {
    this.id = id; this.def = OBJECTS[id];
    this.holder = new T.Group();
    this.root = this.def.build ? gltf.scene : gltf.scene.clone(true);
    this.strips = gltf.scene.strips;
    this.holder.add(this.root);
    this.nodes = {}; this.rests = {}; this.mats = {}; this.base = {}; this.copy = [];
    const seen = new Map();
    this.root.traverse(n => {
      if (n.name && !this.nodes[n.name]) { this.nodes[n.name] = n; this.rests[n.name] = n.position.clone(); }
      if (!n.isMesh) return;
      n.castShadow = n.receiveShadow = true;
      if (!seen.has(n.material)) {
        const m = n.material.clone(); seen.set(n.material, m);
        this.mats[m.name] = m; this.keep(m.name, m);
      }
      n.material = seen.get(n.material);
    });
    if (this.def.wood) {
      const t = grain();
      ['timber', 'hooks'].forEach(k => { const m = this.mats[k]; if (m) { m.map = t; m.color.set('#ffffff'); m.roughness = 0.68; this.keep(k, m); } });
    }
    this.def.setup?.(this);
    this.state = { ...this.def.state };
    this.def.pose(this, this.state);
    this.holder.updateMatrixWorld(true);
    const b = new T.Box3().setFromObject(this.root);
    this.size = b.getSize(new T.Vector3());
    this.frameHeight = this.size.y;
    this.radius = 0.5 * Math.hypot(this.size.x, this.size.y, this.size.z);
  }
  keep(k, m) { this.base[k] = { color: m.color.clone(), metal: m.metalness, rough: m.roughness }; }
  // change how a material starts out
  base_(k, v) { const m = this.mats[k]; if (!m) return; m.color.set(v.color); m.metalness = v.metal; m.roughness = v.rough; this.keep(k, m); }
  node(n) { return this.nodes[n]; }
  rest(n) { return this.rests[n]; }
  lift(n, y) { const o = this.nodes[n]; if (o) o.position.y = this.rests[n].y + y; }
  shift(n, x, y, z) { const o = this.nodes[n], r = this.rests[n]; if (o) o.position.set(r.x + x, r.y + y, r.z + z); }
  ownMaterial(node, from, as) {
    const src = this.mats[from]; if (!src) return;
    const m = src.clone(); m.name = as;
    this.nodes[node]?.traverse(n => { if (n.isMesh && n.material === src) n.material = m; });
    this.mats[as] = m; this.keep(as, m);
  }
  copies(node, count) {
    for (let i = 0; i < count; i++) {
      const g = new T.Group(), c = this.root.clone(true);
      // turn each copy round the axis of the cup, not the centre of the whole object
      const ax = this.rests.body ? this.rests.body.x : 0;
      c.position.x = -ax; g.position.x = ax; g.add(c); this.holder.add(g); this.copy.push(g);
    }
  }
  tint(k, v) {
    const m = this.mats[k], b = this.base[k]; if (!m) return;
    if (v) { m.color.set(v.color); m.metalness = v.metal; m.roughness = v.rough; if ('anisotropy' in m) m.anisotropy = 0; }
    else { m.color.copy(b.color); m.metalness = b.metal; m.roughness = b.rough; if ('anisotropy' in m) m.anisotropy = this.aniso ?? m.anisotropy; }
  }
  tintNode(node, from, v) {
    const k = node + ':' + from;
    if (!this.mats[k]) { if (!v) return; this.ownMaterial(node, from, k); }
    this.tint(k, v);
  }
  glow(t) {
    if (!this.lamp) { this.lamp = new T.PointLight('#ffd9a0', 0, 2.2, 1.6); const b = this.nodes.bulb; if (b) { this.root.updateMatrixWorld(true); new T.Box3().setFromObject(b).getCenter(this.lamp.position); this.root.worldToLocal(this.lamp.position); } this.root.add(this.lamp); }
    this.lamp.intensity = t * 0.55;
    const m = this.mats.bulb;
    if (m) { m.emissive.set('#ffd394'); m.emissiveIntensity = 0.04 + t * 1.9; }
  }
  way(id) {
    const w = this.def.ways.find(x => x.id === id) || this.def.ways[0];
    for (const [k, m] of Object.entries(this.mats)) if ('anisotropy' in m) this.anisoOf ??= m.anisotropy;
    this.aniso = this.anisoOf;
    if (this.def.colour) this.def.colour(this, w.mats);
    else Object.keys(this.base).forEach(k => this.tint(k, w.mats[k]));
  }
}

const cache = {};
async function make(id) {
  if (!OBJECTS[id]) throw new Error('No object called ' + id);
  const g = await fetch3d(OBJECTS[id]);
  return new Obj(id, g);
}
export const preload = id => (cache[id] ||= Promise.resolve(OBJECTS[id].file && load(OBJECTS[id].file)));

// One picture on the page.
export class View {
  constructor(canvas, id, opts = {}) {
    this.canvas = canvas; this.ctx = canvas.getContext('2d');
    this.opts = { x: 0, y: 0, size: 0.62, shadow: 0.26, ...opts };
    this.scene = new T.Scene();
    this.cam = new T.PerspectiveCamera(24, 1, 0.01, 40);
    this.sun = new T.DirectionalLight('#ffffff', 1.5);
    this.sun.castShadow = true; this.sun.shadow.mapSize.set(1024, 1024); this.sun.shadow.radius = 5; this.sun.shadow.bias = -0.0004; this.sun.shadow.normalBias = 0.0006;
    this.floor = new T.Mesh(new T.PlaneGeometry(1, 1), new T.ShadowMaterial({ opacity: this.opts.shadow }));
    this.floor.rotation.x = -Math.PI / 2; this.floor.receiveShadow = true;
    this.back = new T.Mesh(new T.PlaneGeometry(1, 1), new T.ShadowMaterial({ opacity: 0 })); // a wall, for things that hang on one
    this.back.receiveShadow = true; this.back.position.z = -0.0005;
    this.scene.add(this.sun, this.sun.target, this.floor, this.back);
    this.objs = {}; this.dusk = 0; this.target = {}; this.yaw = 0; this.pitch = 0; this.tyaw = 0; this.tpitch = 0; this.enter = 1;
    this.visible = false; this.dirty = true; this.ready = false;
    this.io = new IntersectionObserver(e => { this.visible = e[0].isIntersecting; if (this.visible) { this.start(); wake(); } }, { rootMargin: '25% 0px' });
    this.io.observe(canvas);
    this.ro = new ResizeObserver(() => { this.dirty = true; wake(); }); this.ro.observe(canvas);
    // a device short of memory can drop the picture on this canvas: show the still picture until it can draw again
    canvas.addEventListener('contextlost', () => this.hide());
    canvas.addEventListener('contextrestored', () => { this.dirty = true; wake(); });
    this.id = id; views.add(this);
  }
  async start() {
    if (this.started) return; this.started = true;
    if (!renderer()) { this.canvas.dispatchEvent(new CustomEvent('no3d', { bubbles: true })); return; }
    this.scene.environment = env;
    await this.show(this.id, true).catch(() => this.canvas.dispatchEvent(new CustomEvent('no3d', { bubbles: true })));
  }
  async show(id, first) {
    this.id = id;
    if (!this.started || failed) return;
    if (!this.objs[id]) this.objs[id] = await make(id);
    if (this.id !== id) return;
    const o = this.objs[id];
    if (this.obj === o) return;
    // a swap can start before the last one has finished: clear everything but the object on its way out
    for (const x of Object.values(this.objs)) if (x !== this.obj) { x.holder.position.y = 0; x.holder.scale.setScalar(1); this.scene.remove(x.holder); }
    this.last = first ? null : this.obj; this.obj = o;
    this.scene.add(o.holder);
    this.enter = first || calm ? 1 : 0;
    this.yaw = this.tyaw = 0; this.dusk = 0;
    if (this.enter === 1 && this.last) { this.scene.remove(this.last.holder); this.last = null; }
    Object.assign(o.state, calm ? {} : this.target);
    this.dirty = true; this.ready = true;
    this.canvas.dispatchEvent(new CustomEvent('ready', { bubbles: true }));
    wake();
  }
  hide() { this.shown = false; this.canvas.classList.remove('is-ready'); }
  // true once something has really been drawn; some browsers block 3D and leave the canvas empty
  drawn() {
    probe ||= Object.assign(document.createElement('canvas'), { width: 32, height: 32 }).getContext('2d', { willReadFrequently: true });
    probe.clearRect(0, 0, 32, 32); probe.drawImage(this.canvas, 0, 0, 32, 32);
    return probe.getImageData(0, 0, 32, 32).data.some((v, i) => i % 4 === 3 && v);
  }
  set(k, v) { this.target[k] = v; wake(); }
  reset() { if (this.objs[this.id]) Object.assign(this.objs[this.id].state, OBJECTS[this.id].state); }
  jump(k, v) { this.target[k] = v; if (this.obj) this.obj.state[k] = v; this.dirty = true; wake(); }
  way(id) { this.wayId = id; if (this.obj) { this.obj.way(id); this.dirty = true; wake(); } else this.canvas.addEventListener('ready', () => this.way(id), { once: true }); }
  turn(dy, dp) { this.tyaw += dy; this.tpitch = Math.max(-0.5, Math.min(0.75, this.tpitch + dp)); wake(); }
  step(dt) {
    if (!this.obj) return false;
    let moving = false; const k = 1 - Math.exp(-dt * 9), s = this.obj.state;
    for (const key in this.target) {
      if (!(key in s)) continue;
      const d = this.target[key] - s[key];
      if (Math.abs(d) > 0.0004) { s[key] += d * (calm ? 1 : k); moving = true; } else s[key] = this.target[key];
    }
    for (const a of ['yaw', 'pitch']) { const d = this['t' + a] - this[a]; if (Math.abs(d) > 0.0004) { this[a] += d * k; moving = true; } }
    // a lamp that is switched on turns the room dark around it
    const night = this.night(); if (Math.abs(night - this.dusk) > 0.002) { this.dusk += (night - this.dusk) * (calm ? 1 : 1 - Math.exp(-dt * 5)); moving = true; } else this.dusk = night;
    if (this.enter < 1) { this.enter = Math.min(1, this.enter + dt / 0.85); moving = true; }
    return moving;
  }
  night() { return this.obj && this.obj.def.night && this.obj.state.on > 0.4 ? 1 : 0; }
  draw() {
    if (window.__still) this.dusk = this.night();
    if (this.obj) {
      const n = this.night(); if (n !== this.wasNight) { this.wasNight = n; this.canvas.closest('[data-field]')?.classList.toggle('lit', !!n); this.canvas.dispatchEvent(new CustomEvent('night', { bubbles: true, detail: !!n })); }
      this.sun.intensity = 1.5 * (1 - 0.8 * this.dusk); this.scene.environmentIntensity = 1 - 0.6 * this.dusk;
    }
    const c = this.canvas, w = c.clientWidth, h = c.clientHeight; if (!w || !h || !this.obj || gl.getContext().isContextLost() || this.ctx.isContextLost?.()) return;
    const dpr = Math.min(devicePixelRatio || 1, w * h > 900000 ? 1.75 : 2);
    const W = Math.round(w * dpr), H = Math.round(h * dpr);
    if (c.width !== W || c.height !== H) { c.width = W; c.height = H; }
    const o = this.obj, d = o.def, opt = this.opts;
    d.pose(o, o.state);
    const out = x => 1 - Math.pow(1 - x, 4);
    const R = o.radius;
    if (this.last) {
      const e = out(this.enter);
      this.last.holder.position.y = -e * this.last.radius * 3.4 * (this.last.radius / R > 1 ? 1 : 1);
      this.last.holder.scale.setScalar(R / this.last.radius);
      if (this.enter >= 1) { this.last.holder.position.y = 0; this.last.holder.scale.setScalar(1); this.scene.remove(this.last.holder); this.last = null; }
    }
    o.holder.scale.setScalar(1);
    o.holder.position.y = this.enter < 1 ? (1 - out(this.enter)) * R * 3.2 : 0;
    const yaw = d.yaw + this.yaw, pitch = Math.max(0.02, d.pitch + this.pitch + (o.tilt || 0));
    const mid = o.frameHeight / 2;
    // fit the object's bounding ball into `size` of the canvas's smaller side
    const r = Math.max(R, Math.hypot(o.size.x, o.frameHeight, o.size.z) / 2);
    const fov = (this.cam.fov * Math.PI) / 180, asp = W / H;
    const need = (r * (d.room ? d.room(o.state) : 1)) / (opt.size * d.zoom);
    const dist = need / Math.tan(fov / 2) / Math.min(1, asp, opt.cap || 1); // cap: the most height it may take, for upright screens
    this.cam.aspect = asp; this.cam.near = dist / 50; this.cam.far = dist * 6;
    this.cam.position.set(Math.sin(yaw) * Math.cos(pitch) * dist, mid + Math.sin(pitch) * dist, Math.cos(yaw) * Math.cos(pitch) * dist);
    this.cam.lookAt(0, mid, 0);
    this.cam.setViewOffset(W, H, -opt.x * W, -opt.y * H, W, H);
    this.cam.updateProjectionMatrix();
    this.sun.position.set(Math.sin(yaw - 0.7) * r * 3, mid + r * 4.4, Math.cos(yaw - 0.7) * r * 3); this.sun.target.position.set(0, mid * 0.5, 0);
    if (d.build) this.sun.position.set(-r * 2, mid + r * 4.2, r * 4.6); // the light stays put when the object hangs on a wall
    const sc = this.sun.shadow.camera, sr = r * (d.build ? 2.6 : 1.9); sc.left = sc.bottom = -sr; sc.right = sc.top = sr; sc.near = r * 0.5; sc.far = r * 10; sc.updateProjectionMatrix();
    this.floor.scale.setScalar(r * 14); this.floor.position.y = -0.0005; this.floor.material.opacity = opt.shadow * (1 - 0.7 * this.dusk) * (this.enter < 1 ? out(this.enter) : 1) * (o.floor ?? 1);
    this.back.visible = o.wall > 0.01 && this.enter > 0.98; if (this.back.visible) { this.back.scale.setScalar(r * 14); this.back.material.opacity = opt.shadow * 1.35 * o.wall; }
    this.floor.visible = this.floor.material.opacity > 0.005;
    const size = gl.domElement;
    if (size.width < W || size.height < H) gl.setSize(Math.max(size.width, W), Math.max(size.height, H), false);
    gl.setViewport(0, 0, W, H); gl.setScissor(0, 0, W, H); gl.setScissorTest(true);
    gl.clear();
    gl.render(this.scene, this.cam);
    this.ctx.clearRect(0, 0, W, H);
    this.ctx.drawImage(size, 0, size.height - H, W, H, 0, 0, W, H);
    if (this.dusk > 0.01) { // light on the wall behind the lamp
      const x = W * (0.5 + opt.x), y = H * (0.5 + opt.y), rad = Math.min(W, H, H * (opt.cap || 1)) * opt.size * 0.85, g = this.ctx.createRadialGradient(x, y, 0, x, y, rad);
      const a = this.dusk * o.state.on; for (let i = 0; i <= 12; i++) g.addColorStop(i / 12, `rgba(255,190,110,${(0.85 * a * (0.5 + 0.5 * Math.cos(Math.PI * i / 12)) ** 1.5).toFixed(3)})`);
      this.ctx.globalCompositeOperation = 'destination-over'; this.ctx.fillStyle = g; this.ctx.fillRect(0, 0, W, H); this.ctx.globalCompositeOperation = 'source-over';
    }
    this.dirty = false;
    if (!this.shown) { // only show the canvas when there is something to look at
      if (this.drawn()) { this.shown = true; this.blank = 0; c.classList.add('is-ready'); }
      else if ((this.blank = (this.blank || 0) + 1) < 6) { this.dirty = true; setTimeout(wake, 200); }
      else c.dispatchEvent(new CustomEvent('no3d', { bubbles: true }));
    }
  }
}

let raf = 0, prev = 0;
export function wake() { if (!raf && !window.__still) { prev = performance.now(); raf = requestAnimationFrame(tick); } }
function tick(t) {
  raf = 0; const dt = Math.min(0.25, Math.max(0.001, (t - prev) / 1000)); prev = t;
  let again = false;
  for (const v of views) {
    if (!v.visible || !v.ready) continue;
    v.onframe?.(t, dt);
    const m = v.step(dt);
    if (m || v.dirty) { v.draw(); }
    again ||= m || !!v.onframe;
  }
  if (again && !document.hidden) raf = requestAnimationFrame(tick);
}
document.addEventListener('visibilitychange', () => { if (!document.hidden) wake(); });
window.__views = views;
