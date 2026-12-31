// Home page: the sentence swaps the object, and scrolling makes each object do its thing.
import { View, wake, preload, calm } from './stage.js';

const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
const small = matchMedia('(max-width: 47.99rem), (max-aspect-ratio: 1/1)'); // phones, and tablets held upright
const short = matchMedia('(max-height: 46rem)'); // small phones, or the browser's own bars showing

const ACT = { saar: 'fold', table: 'lift', cup: 'stack', lamp: 'glow', shelf: 'bend', tree: 'lean' };
const FIT = { table: 0.6, saar: 0.68, tree: 0.68, cup: 0.58, lamp: 0.72, shelf: 0.66 }; // wide objects get a little less room beside the sentence
const hero = $('.hero'), verbs = $$('.hero h1 a[data-obj]'), play = $('.play'), first = $('.poster img'), bar = $('.bar');

if (hero) {
  let now = hero.dataset.field; // which object is first is set in build/pages.py
  const place = () => (small.matches ? { x: 0, y: short.matches ? -0.245 : -0.23, size: 0.94, cap: short.matches ? 0.37 : 0.44 } : { cap: 1, x: 0.24, y: -0.06, size: FIT[now] });
  const v = new View($('.stage', hero), now, place());
  for (const m of [small, short]) m.addEventListener('change', () => { Object.assign(v.opts, place()); v.dirty = true; wake(); });
  hero.addEventListener('night', e => bar.classList.toggle('lit', e.detail));
  let timer = 0, clock = 0, running = !calm, paused = false;

  let want = now;
  // the still picture behind the 3D follows the sentence whenever the 3D isn't showing
  const still = id => { first.src = first.src.replace(/\w+(?=\.webp)/, id); first.parentElement.style.setProperty('--s', FIT[id]); };
  verbs.find(a => a.dataset.obj === now).classList.add('on');
  const pick = async id => {
    want = id;
    verbs.forEach(a => a.classList.toggle('on', a.dataset.obj === id));
    if (v.ready) { await preload(id).catch(() => {}); if (want !== id) return; } // colour and object change together
    if (!v.shown) still(id);
    now = id; hero.dataset.field = bar.dataset.field = id;
    if (!small.matches) v.opts.size = FIT[id];
    v.target = {}; v.id = id; v.reset(); v.show(id); clock = 0;
  };
  // each object repeats its own movement, slowly
  if (!calm) v.onframe = (t, dt) => {
    if (paused) return;
    clock += dt;
    const w = 0.5 - 0.5 * Math.cos(Math.min(clock, 60) * 1.15);
    if (now === 'lamp') { v.target.turn = Math.min(1, clock / 5); v.target.on = clock > 1.2 ? 1 : 0; }
    else if (now === 'tree') { v.target.build = Math.min(1, 0.25 + clock / 1.6); v.target.lean = clock > 1.9 ? 1 : 0; }
    else if (now === 'shelf') { v.target.bend = Math.min(1, clock / 2.4); v.target.pack = 0; }
    else v.target[ACT[now]] = w;
  };
  const after = id => verbs[(verbs.findIndex(a => a.dataset.obj === id) + 1) % verbs.length].dataset.obj;
  const next = () => { pick(after(now)); preload(after(now)); };
  const run = on => {
    running = on; clearInterval(timer);
    if (on) timer = setInterval(() => { if (v.ready && v.visible && !document.hidden) next(); }, 5200);
    $('span', play).textContent = on ? 'Pause' : 'Play';
    $('path', play).setAttribute('d', on ? 'M7 5v14M17 5v14' : 'M7 4l13 8-13 8z');
  };
  play.addEventListener('click', () => { paused = running; run(!running); wake(); });
  verbs.forEach(a => {
    const go = () => { if (want !== a.dataset.obj) { run(false); paused = false; pick(a.dataset.obj); } };
    a.addEventListener('pointerenter', e => { if (e.pointerType === 'mouse') go(); });
    a.addEventListener('focus', () => { if (a.matches(':focus-visible')) go(); });
  });
  v.canvas.addEventListener('contextlost', () => still(now));
  v.canvas.addEventListener('no3d', () => run(false)); // no 3D, no tour: its pause button is hidden too
  if (calm) play.hidden = true; else v.canvas.addEventListener('ready', () => { if (running) run(true); }, { once: true }); // the tour starts once there is something to see
  hero.addEventListener('pointermove', e => { if (e.pointerType === 'mouse') { v.tyaw = (e.clientX / innerWidth - 0.5) * 0.5; v.tpitch = (e.clientY / innerHeight - 0.5) * 0.2; } });
  v.canvas.addEventListener('ready', () => setTimeout(() => { if (!navigator.connection?.saveData) preload(after(now)); }, 1200), { once: true });
}

const pieces = $$('.piece').map(el => {
  const id = el.dataset.obj, right = el.classList.contains('r');
  const place = () => (small.matches ? { x: 0, y: -0.2, size: +(el.dataset.small || 0.94), cap: 0.5 } : { cap: 1, x: right ? -0.2 : 0.17, y: -0.03, size: +(el.dataset.size || 0.74) });
  const v = new View($('.stage', el), id, place());
  small.addEventListener('change', () => { Object.assign(v.opts, place()); v.dirty = true; wake(); });
  return { el, v, id };
});

const moves = {
  saar: (v, p) => { v.set('open', Math.min(1, p * 1.25)); v.tyaw = -0.35 + p * 0.75; v.tpitch = p * 0.12; },
  table: (v, p) => { v.set('lift', Math.min(1, p * 1.7)); v.set('draw', Math.max(0, p * 2 - 1)); v.tyaw = 0.25 - p * 0.75; v.tpitch = p * 0.12; },
  cup: (v, p) => { v.set('stack', Math.min(1, p * 1.7)); v.tyaw = -0.3 + p * 0.6; },
  lamp: (v, p, q) => { v.set('turn', p); v.set('on', p > 0.35 && !q ? 1 : 0); },
  shelf: (v, p, q) => { v.set('bend', Math.min(1, p * 1.9)); v.set('pack', p > 0.7 && !q ? Math.min(1, (p - 0.7) * 4) : q ? 1 : 0); v.tyaw = -0.3 + p * 0.5; },
  tree: (v, p) => { v.set('build', Math.min(1, p * 1.4)); v.set('lean', p > 0.75 ? 1 : 0); v.tyaw = -0.5 + p * 0.6; },
};
function scroll() {
  const h = innerHeight;
  for (const { el, v, id } of pieces) {
    const r = el.getBoundingClientRect();
    if (r.bottom < -h * 0.3 || r.top > h * 1.3) continue;
    // starts a little before the section fills the screen, ends when it lets go
    const p = Math.min(1, Math.max(0, (h * 0.35 - r.top) / (r.height - h * 0.65)));
    if (calm) { moves[id](v, 0.7); wake(); continue; }
    // first the 3D does its thing, then the photo of the real one comes up over it
    const photo = $('.real', el), pic = $('img', photo); pic.loading = 'eager';
    const q = pic.complete && pic.naturalWidth ? Math.min(1, Math.max(0, (p - 0.6) / 0.22)) : 0;
    if (!pic.complete) pic.addEventListener('load', scroll, { once: true });
    moves[id](v, Math.min(1, p / 0.62), q); photo.style.setProperty('--q', q); photo.classList.toggle('in', q > 0);
    v.canvas.style.opacity = q > 0.5 ? 2 - 2 * q : ''; wake();
  }
}
addEventListener('scroll', scroll, { passive: true }); addEventListener('resize', scroll); scroll();
document.addEventListener('no3d', e => e.target.parentElement.classList.add('no3d'));
