// Project pages: the object at the top that you can turn, move and recolour,
// smaller 3D views, and the before/after picture.
import { View, wake, calm } from './stage.js';
import { OBJECTS } from './objects.js';

const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
const small = matchMedia('(max-width: 47.99rem), (max-aspect-ratio: 1/1)'); // phones, and tablets held upright
const short = matchMedia('(max-height: 46rem)'); // small phones, or the browser's own bars showing
const flat = calm || innerHeight < 560; // no pinned sections on a phone held sideways

function drag(v) {
  let on = null;
  const c = v.canvas;
  c.addEventListener('pointerdown', e => { on = [e.clientX, e.clientY]; c.setPointerCapture(e.pointerId); });
  c.addEventListener('pointermove', e => { if (!on) return; v.turn(-(e.clientX - on[0]) * 0.008, e.pointerType === 'mouse' ? (e.clientY - on[1]) * 0.005 : 0); on = [e.clientX, e.clientY]; });
  const off = () => (on = null);
  c.addEventListener('pointerup', off); c.addEventListener('pointercancel', off);
  c.addEventListener('keydown', e => {
    const k = { ArrowLeft: [-0.25, 0], ArrowRight: [0.25, 0], ArrowUp: [0, 0.12], ArrowDown: [0, -0.12] }[e.key];
    if (k) { e.preventDefault(); v.turn(...k); }
  });
}

const open = $('.open[data-obj]');
if (open) {
  const id = open.dataset.obj, d = OBJECTS[id];
  const low = () => innerHeight <= (id === 'tree' ? 820 : 680); // short laptop windows: lift the model clear of the sliders
  const place = () => (small.matches ? { x: 0, y: +(open.dataset.sy || 0.045), size: +(open.dataset.small || 0.94), cap: short.matches ? 0.37 : 0.45 } : { cap: 1, x: +(open.dataset.x || 0.2), y: +(open.dataset.y || (innerHeight < 544 ? -0.08 : low() ? -0.05 : -0.02)), size: +(open.dataset.size || 0.72) * Math.min(1, innerWidth / innerHeight / 1.5) * (innerHeight < 544 ? (id === 'saar' || id === 'table' ? 0.9 : 0.78) : low() ? 0.9 : 1) });
  const v = new View($('.stage', open), id, place());
  small.addEventListener('change', () => { Object.assign(v.opts, place()); v.dirty = true; wake(); });
  drag(v);
  open.addEventListener('night', e => $('.bar').classList.toggle('lit', e.detail));

  const box = $('.dials', open);
  const say = w => `<b>${w.label}</b>, ${w.note || (w.made ? 'as made' : 'colour idea')}`;
  box.innerHTML =
    `<fieldset><legend aria-live="polite">${say(d.ways[0])}</legend><div class="sw">` +
    d.ways.map((w, i) => `<label><input type="radio" name="way" value="${w.id}" ${i ? '' : 'checked'}><i>${w.swatch.map(c => `<b style="background:${c}"></b>`).join('')}</i><span class="hide">${w.label}</span></label>`).join('') +
    `</div></fieldset><div class="sl">` +
    d.sliders.map(s => s.flip
      ? `<label class="flip">${s.label}<input type="checkbox" role="switch" data-k="${s.id}" ${d.state[s.id] ? 'checked' : ''}></label>`
      : `<label>${s.label}<input type="range" min="0" max="1" step="0.01" value="${d.state[s.id]}" style="--v:${d.state[s.id]}" data-k="${s.id}"></label>`).join('') + `</div>`;
  let touched = false;
  const slide = (t, x) => { t.value = x; t.style.setProperty('--v', x); v.set(t.dataset.k, x); };
  box.addEventListener('input', e => {
    const t = e.target; touched = true;
    if (t.name === 'way') { v.way(t.value); const w = d.ways.find(w => w.id === t.value); $('legend', box).innerHTML = say(w); if (w.field) { open.style.setProperty('--field', w.field); for (const e of [open, $('.bar')]) e.style.setProperty('--on', w.on || ''); } }
    else if (t.type === 'checkbox') v.set(t.dataset.k, +t.checked);
    else {
      slide(t, +t.value);
      if (id === 'shelf') { // only bent wood fits the box, so the two sliders move together
        const bend = $('[data-k=bend]', box), pack = $('[data-k=pack]', box);
        if (t === pack) slide(bend, Math.max(+bend.value, Math.min(1, t.value * 3)));
        else slide(pack, bend.value < 1 ? Math.min(+pack.value, bend.value / 3) : +pack.value);
      }
    }
  });
  // show once what it does, then hand over
  if (!calm) v.canvas.addEventListener('ready', () => {
    const s = d.sliders[0], inp = $(`[data-k=${s.id}]`, box), from = d.state[s.id], to = from ? 0 : 1; const t0 = performance.now();
    (function demo(t) {
      if (touched) return;
      const p = Math.min(1, (t - t0 - 500) / 2600), q = p < 0 ? 0 : Math.sin(p * Math.PI);
      const val = from + (to - from) * q; slide(inp, val);
      if (p < 1) requestAnimationFrame(demo);
      else if (d.night) { v.set('on', 1); $('[data-k=on]', box).checked = true; } // the lamp ends switched on
    })(t0);
  }, { once: true });
}

$$('.view[data-obj]').forEach(el => {
  const v = new View($('.stage', el), el.dataset.obj, { x: 0, y: -0.02, size: +(small.matches ? el.dataset.small || 0.8 : el.dataset.size || 0.8) });
  drag(v);
  if (el.dataset.way) v.way(el.dataset.way);
  if (!calm && el.dataset.obj === 'iterations') {
    const move = () => { const r = el.getBoundingClientRect(); v.set('spread', Math.min(1, Math.max(0.55, (innerHeight - r.top) / innerHeight * 1.5 - 0.35))); };
    addEventListener('scroll', move, { passive: true }); move();
  }
});

// "watch it go together": scrolling adds one part after another
$$('.scene').forEach(el => {
  const id = el.dataset.obj, items = $$('li', el), n = items.length;
  const place = () => (small.matches ? { x: 0, y: -0.12, size: +(el.dataset.small || 1), cap: 0.56 } : { cap: 1, x: flat ? (id === 'shelf' ? 0.3 : 0.27) : 0.17, y: -0.01, size: +(el.dataset.size || 0.86) * (flat ? (id === 'shelf' ? 0.42 : 0.66) : 1) });
  const v = new View($('.stage', el), id, place());
  small.addEventListener('change', () => { Object.assign(v.opts, place()); v.dirty = true; wake(); });
  if (flat) return;
  el.classList.add('runs'); v.target.make = 1;
  const move = () => {
    const r = el.getBoundingClientRect(), h = innerHeight; if (r.bottom < -h || r.top > h * 1.5) return;
    const m = Math.min(n, Math.max(0, -r.top / (r.height - h) * (n - 0.6) + 0.6));
    v.set('make', Math.max(0.99, m)); v.tyaw = -0.35 + m / n * 0.7;
    if (id === 'table') { v.set('lift', m > 3.9 && m < 5.8 ? 1 : 0); v.tpitch = 0.22; }
    if (id === 'shelf') v.set('pack', m > 5.25 ? 1 : 0);
    if (id === 'lamp') v.set('on', m > 3.9 ? 1 : 0);
    items.forEach((li, i) => li.classList.toggle('on', i === Math.min(n - 1, Math.floor(m))));
  };
  addEventListener('scroll', move, { passive: true }); addEventListener('resize', move); move();
});

$$('.swap input').forEach(i => { const f = () => i.parentElement.style.setProperty('--cut', i.value + '%'); i.addEventListener('input', f); f(); });
document.addEventListener('no3d', e => { e.target.parentElement.classList.add('no3d'); e.target.closest('.scene')?.classList.remove('runs'); });
