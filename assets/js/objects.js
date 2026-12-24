// The 3D objects on the site: which file, how each one moves, and its colours.
// To add or change a colourway, edit the `ways` list of that object.
//   made: true   = this is how the real object was made
//   made: false  = an idea, shown on the site as "Colour idea"

const CODES = ['S1', 'G2', 'C3', 'H4', 'A5', 'B6'];
const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
const ease = t => (t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2);
// part i of n starts later than part i-1
const stagger = (t, i, n, overlap = 0.55) => {
  const len = 1 / (1 + (n - 1) * (1 - overlap));
  return ease(clamp((t - i * len * (1 - overlap)) / len));
};

const steel = { color: '#cfd1d2', metal: 1, rough: 0.32 };
const paint = (color, rough = 0.5) => ({ color, metal: 0, rough });

export const OBJECTS = {
  saar: {
    file: 'saar.glb',
    name: 'SAAR spice tray',
    yaw: -0.62, pitch: 0.42, zoom: 1,
    state: { fold: 0, open: 0 },
    sliders: [
      { id: 'fold', label: 'Fold the handle' },
      { id: 'open', label: 'Lift the lids' },
    ],
    setup(o) {
      // one lid material each, so every lid can have its own colour
      CODES.forEach(c => o.ownMaterial('lid_' + c, 'steel_lid', 'lid_' + c));
    },
    pose(o, s) {
      o.node('handle').rotation.z = 1.36 * ease(clamp(s.fold)) * (1 - clamp(s.open * 4));
      CODES.forEach((c, i) => {
        const e = stagger(clamp(s.open), i, 6);
        o.lift('lid_' + c, e * 0.07);
        o.lift('tag_' + c, e * 0.047);
        o.lift('gasket_' + c, e * 0.026);
      });
    },
    ways: [
      { id: 'steel', label: 'Brushed steel', made: true, swatch: ['#cfd1d2', '#8f9396'], mats: {} },
      { id: 'grey', label: 'Grey prototype', made: true, swatch: ['#77787c', '#cfd1d2'],
        mats: { body: paint('#77787c', 0.8), lids: paint('#77787c', 0.8), engrave: paint('#3b3c40', 0.9) } },
      { id: 'walnut', label: 'Walnut lids', swatch: ['#6b4229', '#cfd1d2'], mats: { lids: paint('#6b4229', 0.55), engrave: paint('#23140b', 0.8) } },
      { id: 'spice', label: 'A colour per spice', swatch: ['#c99a4b', '#8b5a2b', '#e6a100', '#b3261e', '#4c6b3c', '#5b2e3c'],
        mats: { lids: ['#c99a4b', '#8b5a2b', '#e6a100', '#b3261e', '#4c6b3c', '#5b2e3c'].map(c => paint(c, 0.42)), engrave: paint('#1c1512', 0.7) } },
    ],
    colour(o, m) {
      CODES.forEach((c, i) => {
        o.tint('lid_' + c, Array.isArray(m.lids) ? m.lids[i] : m.lids);
        o.tintNode('body_' + c, 'steel', m.body);
      });
      o.tint('engrave', m.engrave);
    },
  },

  table: {
    file: 'coffee-table.glb',
    name: 'Lift-top coffee table',
    yaw: 0.5, pitch: 0.2, zoom: 1.02,
    state: { lift: 0, draw: 0 },
    sliders: [
      { id: 'lift', label: 'Lift the top' },
      { id: 'draw', label: 'Open the drawers' },
    ],
    pose(o, s) {
      const L = 0.212, a0 = 2.88705, a1 = 1.28469;
      const a = a0 + (a1 - a0) * ease(clamp(s.lift));
      o.node('arms_a').rotation.x = o.node('arms_b').rotation.x = a - a0;
      o.shift('top', 0, L * (Math.sin(a) - Math.sin(a0)), -L * (Math.cos(a) - Math.cos(a0)));
      const psi = x => Math.atan2(0.04 * Math.sin(x), 0.11 + 0.04 * Math.cos(x));
      const q = psi(a) - psi(a0);
      o.node('strut_rod').rotation.x = q;
      o.node('strut_barrel').rotation.x = q - (a - a0);
      const d = 0.225 * ease(clamp(s.draw));
      o.shift('drawer_left', -d, 0, 0);
      o.shift('drawer_right', d, 0, 0);
    },
    ways: [
      { id: 'made', label: 'Birch and sapele', made: true, swatch: ['#e3c79b', '#6d3520', '#c8201c', '#1f3fae'], mats: {} },
      { id: 'yellow', label: 'Yellow and black', swatch: ['#e3c79b', '#2a2624', '#f0b400'],
        mats: { sapele: paint('#5a5450', 0.6), red: paint('#f0b400', 0.25), blue: paint('#15161a', 0.25) } },
      { id: 'green', label: 'Green on oak', swatch: ['#c79a63', '#1d5a43', '#f2b8b0'],
        mats: { birch: paint('#dcb98a', 0.6), sapele: paint('#c98f62', 0.6), red: paint('#1d5a43', 0.25), blue: paint('#f2b8b0', 0.25), black: paint('#26312c', 0.25) } },
      { id: 'ebony', label: 'Black stain', swatch: ['#2c2a29', '#e3c79b', '#d2301c'],
        mats: { birch: paint('#4a4541', 0.6), ply_edge: paint('#7d6c58', 0.7), sapele: paint('#f3dfc0', 0.6), red: paint('#e23a1f', 0.25), black: paint('#f4f1ea', 0.25), blue: paint('#2f62d8', 0.25) } },
    ],
  },

  cup: {
    file: 'cup.glb',
    name: 'Espresso cup',
    yaw: 0.42, pitch: 0.24, zoom: 0.96,
    state: { stack: 0 },
    sliders: [{ id: 'stack', label: 'Stack the cups' }],
    setup(o) {
      ['body', 'foot', 'sphere', 'cone'].forEach(k => o.base_(k, paint('#e9e7e1', 0.14)));
      o.copies('cup', 2);
    },
    pose(o, s) {
      o.copy.forEach((g, i) => {
        const e = stagger(clamp(s.stack), i, 2, 0.3);
        g.visible = e > 0.002;
        g.position.y = (i + 1) * 0.0412 + (1 - e) * 0.045;
        g.rotation.y = (i + 1) * -0.42 * e;
        g.traverse(m => { if (m.isMesh) m.castShadow = e > 0.6; });
      });
      o.frameHeight = 0.0497 + 0.0824 * ease(clamp(s.stack));
    },
    ways: [
      { id: 'white', label: 'White glaze', made: true, swatch: ['#f4f3ee'], mats: {} },
      { id: 'primary', label: 'Red, yellow, blue', swatch: ['#f4f3ee', '#d2301c', '#1f4fc8', '#f2b200'],
        mats: { sphere: paint('#d2301c', 0.18), cone: paint('#1f4fc8', 0.18), foot: paint('#f2b200', 0.18) } },
      { id: 'black', label: 'Black and yellow', swatch: ['#1b1c1f', '#f2b200'],
        mats: { body: paint('#1b1c1f', 0.2), foot: paint('#1b1c1f', 0.2), sphere: paint('#f2b200', 0.18), cone: paint('#1b1c1f', 0.2) } },
      { id: 'blue', label: 'All blue', swatch: ['#2453c9'],
        mats: { body: paint('#2453c9', 0.2), foot: paint('#2453c9', 0.2), sphere: paint('#2453c9', 0.2), cone: paint('#2453c9', 0.2) } },
    ],
  },

  iterations: {
    file: 'cup-iterations.glb',
    name: 'Five handle ideas for the espresso cup',
    yaw: 0.35, pitch: 0.2, zoom: 1,
    state: { spread: 1 },
    sliders: [],
    pose(o, s) {
      for (let i = 1; i <= 5; i++) o.shift('iter' + i, (i - 3) * 0.058 * ease(clamp(s.spread)), 0, 0);
    },
    ways: [{ id: 'red', label: 'Handles in red', made: false, swatch: ['#d2301c'], mats: { handle: paint('#d2301c', 0.3) } }],
  },

  lamp: {
    file: 'sconce.glb',
    name: 'Nine-disc lamp',
    yaw: 0.5, pitch: 0.12, zoom: 0.98,
    state: { turn: 0, on: 0 },
    sliders: [
      { id: 'turn', label: 'Turn it round' },
      { id: 'on', label: 'Switch it on' },
    ],
    setup(o) { o.base_('metal_back', { color: '#a9abab', metal: 1, rough: 0.42 }); },
    pose(o, s) {
      o.root.rotation.y = s.turn * Math.PI * 2;
      o.glow(clamp(s.on));
    },
    ways: [
      { id: 'painted', label: 'Blue, green, yellow', made: true, swatch: ['#1f56a8', '#1d7a4a', '#dfa21a'], mats: {} },
      { id: 'greens', label: 'Four greens', swatch: ['#1f3d2b', '#3f6b45', '#8aa46a', '#c9d3a6'],
        mats: { discs: ['#1f3d2b', '#8aa46a', '#3f6b45', '#8aa46a', '#3f6b45', '#c9d3a6', '#c9d3a6', '#1f3d2b', '#8aa46a'] } },
      { id: 'warm', label: 'Red, pink, orange', swatch: ['#c8271b', '#f2b3ac', '#f07a22'],
        mats: { discs: ['#f07a22', '#c8271b', '#f2b3ac', '#c8271b', '#f2b3ac', '#f07a22', '#f2b3ac', '#f07a22', '#c8271b'] } },
      { id: 'mono', label: 'Black and white', swatch: ['#1b1c1f', '#f1f0ec'],
        mats: { discs: ['#f1f0ec', '#1b1c1f', '#f1f0ec', '#1b1c1f', '#f1f0ec', '#1b1c1f', '#f1f0ec', '#1b1c1f', '#f1f0ec'] } },
    ],
    colour(o, m) {
      ['l1', 'l2', 'l3', 'f1', 'f2', 'f3', 'r1', 'r2', 'r3'].forEach((k, i) => o.tint('disc_' + k, m.discs && paint(m.discs[i], 0.5)));
    },
  },

  tree: {
    file: 'daily-tree.glb',
    name: 'Daily Tree coat stand',
    yaw: 0.45, pitch: 0.1, zoom: 0.98, wood: true,
    state: { build: 1, lean: 0 },
    sliders: [
      { id: 'build', label: 'Fix the hooks' },
      { id: 'lean', label: 'Lean it on the wall' },
    ],
    pose(o, s) {
      for (let i = 1; i <= 7; i++) {
        const n = o.node('hook_' + i), b = o.rest('hook_' + i);
        const e = stagger(clamp(s.build), i - 1, 7, 0.6);
        const side = Math.sign(b.z) || 1;
        n.position.set(b.x, b.y, b.z + side * (1 - e) * 0.22);
        n.visible = e > 0.002;
      }
      o.root.rotation.x = -0.11 * ease(clamp(s.lean));
    },
    ways: [
      { id: 'raw', label: 'Bare timber', made: true, swatch: ['#d9b98c'], mats: {} },
      { id: 'red', label: 'Red hooks', swatch: ['#d9b98c', '#d2301c'], mats: { hooks: paint('#d8442f', 0.55) } },
      { id: 'black', label: 'Black hooks', swatch: ['#d9b98c', '#222326'], mats: { hooks: paint('#33343a', 0.6) } },
      { id: 'mix', label: 'One of each', swatch: ['#d2301c', '#f2b200', '#1f4fc8', '#f2b8b0'], mats: { each: ['#d8442f', '#f2b200', '#2a5bd0', '#f2b8b0', '#1d7a57', '#f07a22', '#f4f1ea'] } },
    ],
    setup(o) { for (let i = 1; i <= 7; i++) o.ownMaterial('hook_' + i, 'hooks', 'hook_' + i); },
    colour(o, m) {
      for (let i = 1; i <= 7; i++) o.tint('hook_' + i, m.each ? paint(m.each[i - 1], 0.55) : m.hooks);
    },
  },
};

export { clamp, ease, steel };
