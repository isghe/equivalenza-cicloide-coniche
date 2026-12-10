/* Drawing and interaction: the mathematics is in curves.js. */
(function () {
  'use strict';

  // Visible window and the region where A and B can be placed, in metres: the
  // whole window, less a margin that keeps the points within reach. The curves
  // sag below the lower point and may leave the window.
  const VIEW = { left: -2, right: 2, bottom: -2.4, top: 0.8 };
  const LIMITS = { left: -1.8, right: 1.8, bottom: -2.2, top: 0.6 };
  const SCALE = 200; // drawing units per metre, the same on both axes
  const STEP = 0.01;
  const BIG_STEP = 0.1;
  const LEVEL_SNAP = 0.025; // dragging this close to level makes A and B level
  const SAMPLES = 240;
  const NAMES = ['brachistochrone', 'parabola', 'circle', 'catenary'];
  const FAMILIES = ['parabola', 'circle', 'catenary'];
  // The parameter of each family: its name in the results and the decimals shown.
  const PARAMETERS = { parabola: ['kappa', 6], circle: ['alpha', 6], catenary: ['scale', 4] };
  // One check box per curve: show-<name>, or show-fastest-<family>.
  const OPTIONS = [...NAMES, ...FAMILIES.map((name) => `fastest-${name}`)];
  const FASTEST_ROWS = ['parameter', 'length', 'time', 'longer', 'slower', 'saved'];
  const DEFAULTS = { A: { x: -1, y: 0 }, B: { x: 1, y: 0 } };

  const svg = document.getElementById('plot');
  const points = { A: { ...DEFAULTS.A }, B: { ...DEFAULTS.B } };
  const handles = {};
  // Enlarges points and labels when the drawing is shown smaller than its units,
  // so that they can still be grabbed with a finger.
  let zoom = 1;

  const toX = (x) => (x - VIEW.left) * SCALE;
  const toY = (y) => (VIEW.top - y) * SCALE;

  function element(name, attributes, parent) {
    const node = document.createElementNS('http://www.w3.org/2000/svg', name);
    for (const [key, value] of Object.entries(attributes)) node.setAttribute(key, value);
    parent.appendChild(node);
    return node;
  }

  function drawGrid() {
    const grid = element('g', { class: 'grid' }, svg);
    for (let i = VIEW.left * 2; i <= VIEW.right * 2; i++) {
      const x = i / 2;
      element('line', { x1: toX(x), x2: toX(x), y1: 0, y2: toY(VIEW.bottom) }, grid);
      if (x > VIEW.left && x < VIEW.right) {
        element('text', { x: toX(x) + 4, y: toY(VIEW.bottom) - 6 }, grid).textContent = x;
      }
    }
    for (let i = Math.ceil(VIEW.bottom * 2); i <= Math.floor(VIEW.top * 2); i++) {
      const y = i / 2;
      element('line', { x1: 0, x2: toX(VIEW.right), y1: toY(y), y2: toY(y) }, grid);
      element('text', { x: 4, y: toY(y) - 4 }, grid).textContent = y;
    }
  }

  function createHandle(name) {
    const group = element('g', { class: 'handle', tabindex: 0, role: 'button' }, svg);
    element('circle', { class: 'hit', r: 24 }, group);
    element('circle', { class: 'dot', r: 8 }, group);
    element('text', { y: -16, 'text-anchor': 'middle' }, group).textContent = name;

    let grab = null; // offset between the pointer and the point, while dragging
    // Here `at` is anything with clientX and clientY: a pointer event or a touch.
    const hold = (at) => {
      const from = pointerPosition(at);
      grab = { x: points[name].x - from.x, y: points[name].y - from.y };
    };
    const follow = (at) => {
      if (!grab) return;
      const to = pointerPosition(at);
      move(name, to.x + grab.x, to.y + grab.y, true);
    };
    const release = () => { grab = null; };

    // Mouse and pen are followed through pointer events, fingers through touch
    // events: on iPhone, dragging through pointer events stopped after the first
    // few steps. A touch stays with the point where it began until it ends, and
    // cancelling it keeps the page from scrolling (Safari ignores touch-action
    // on elements inside an SVG).
    const unlessTouch = (action) => (event) => {
      if (event.pointerType !== 'touch') action(event);
    };
    group.addEventListener('pointerdown', unlessTouch((event) => {
      hold(event);
      group.setPointerCapture(event.pointerId);
      group.focus(); // so that the arrow keys can follow; not wanted for a finger
      event.preventDefault();
    }));
    group.addEventListener('pointermove', unlessTouch(follow));
    for (const type of ['pointerup', 'pointercancel', 'lostpointercapture']) {
      group.addEventListener(type, unlessTouch(release));
    }
    group.addEventListener('touchstart', (event) => {
      event.preventDefault();
      hold(event.targetTouches[0]);
    }, { passive: false });
    group.addEventListener('touchmove', (event) => {
      event.preventDefault();
      follow(event.targetTouches[0]);
    }, { passive: false });
    group.addEventListener('touchend', release);
    group.addEventListener('touchcancel', release);

    group.addEventListener('keydown', (event) => {
      const arrows = { ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowUp: [0, 1], ArrowDown: [0, -1] };
      const arrow = arrows[event.key];
      if (!arrow) return;
      const step = event.shiftKey ? BIG_STEP : STEP;
      move(name, points[name].x + arrow[0] * step, points[name].y + arrow[1] * step, false);
      event.preventDefault();
    });
    return group;
  }

  function pointerPosition(event) {
    const p = new DOMPoint(event.clientX, event.clientY).matrixTransform(svg.getScreenCTM().inverse());
    return { x: p.x / SCALE + VIEW.left, y: VIEW.top - p.y / SCALE };
  }

  function move(name, x, y, snap) {
    const other = points[name === 'A' ? 'B' : 'A'];
    if (snap && Math.abs(y - other.y) < LEVEL_SNAP) y = other.y;
    const clamp = (v, low, high) => Math.round(Math.max(low, Math.min(high, v)) / STEP) * STEP;
    points[name] = { x: clamp(x, LIMITS.left, LIMITS.right), y: clamp(y, LIMITS.bottom, LIMITS.top) };
    render();
  }

  function pathData(curve) {
    let data = '';
    for (let i = 0; i <= SAMPLES; i++) {
      const p = curve.point(i / SAMPLES);
      data += `${i ? 'L' : 'M'}${toX(p.x).toFixed(2)} ${toY(p.y).toFixed(2)}`;
    }
    return data;
  }

  function show(id, text) {
    document.getElementById(id).textContent = text;
  }

  const number = (value, digits) => (Math.abs(value) < 0.5 * 10 ** -digits ? 0 : value).toFixed(digits);
  const coordinates = (p) => `(${number(p.x, 2)}, ${number(p.y, 2)})`;
  const signedPercent = (value) => `${value <= -0.005 ? '−' : '+'}${number(Math.abs(value), 2)}%`;

  function render() {
    const shown = Object.fromEntries(
      OPTIONS.map((option) => [option, document.getElementById(`show-${option}`).checked]));
    const showFastest = FAMILIES.some((name) => shown[`fastest-${name}`]);
    const result = Curves.solve(points.A, points.B, { fastest: showFastest });
    const drawn = result.kind !== 'point';
    const full = result.kind === 'curves';
    const hide = (id, hidden) => { document.getElementById(id).hidden = hidden; };

    for (const name of NAMES) {
      const visible = drawn && shown[name];
      paths[name].setAttribute('d', visible ? pathData(result.curves[name]) : '');
      // The brachistochrone is the reference of the percentages: its row stays.
      if (name !== 'brachistochrone') hide(`row-time-${name}`, !shown[name]);
      show(`time-${name}`, drawn ? `${number(result.curves[name].time, 4)} s` : '–');
      const extra = drawn
        ? (result.curves[name].time / result.curves.brachistochrone.time - 1) * 100
        : null;
      show(`extra-${name}`, name === 'brachistochrone' || extra === null ? '' : signedPercent(extra));
    }

    hide('equal-table', !(shown.parabola || shown.circle || shown.catenary));
    hide('row-kappa', !shown.parabola);
    hide('row-alpha', !shown.circle);
    hide('row-radius', !shown.circle);
    hide('row-scale', !shown.catenary);
    hide('fastest-table', !showFastest);
    for (const name of FAMILIES) {
      const on = shown[`fastest-${name}`];
      hide(`fast-head-${name}`, !on);
      for (const row of FASTEST_ROWS) hide(`fast-${row}-${name}`, !on);
      const curve = drawn && on ? result.fastest[name] : null;
      fastestPaths[name].setAttribute('d', curve ? pathData(curve) : '');
      const [key, digits] = PARAMETERS[name];
      const ratio = (value, reference) => (value / reference - 1) * 100;
      show(`fast-parameter-${name}`, curve && full ? number(curve[key], digits) : '–');
      show(`fast-length-${name}`, curve ? number(curve.length, 4) : '–');
      show(`fast-time-${name}`, curve ? number(curve.time, 4) : '–');
      show(`fast-longer-${name}`, curve ? signedPercent(ratio(curve.length, result.length)) : '–');
      show(`fast-slower-${name}`,
        curve ? signedPercent(ratio(curve.time, result.curves.brachistochrone.time)) : '–');
      show(`fast-saved-${name}`,
        curve ? `${number(-ratio(curve.time, result.curves[name].time), 2)}%` : '–');
    }

    for (const name of ['A', 'B']) {
      const p = points[name];
      handles[name].setAttribute('transform', `translate(${toX(p.x)} ${toY(p.y)}) scale(${zoom})`);
      handles[name].setAttribute('aria-label', `Point ${name} at ${coordinates(p)}. Move with the arrow keys.`);
      show(`point-${name}`, coordinates(p));
    }

    show('start', drawn && result.drop > 0 ? result.startName : drawn ? 'A (same height)' : '–');
    show('run', `${number(result.run, 2)} m`);
    show('drop', `${number(result.drop, 2)} m`);
    show('length', drawn ? `${number(result.length, 4)} m` : '–');
    show('kappa', full ? number(result.kappa, 6) : '–');
    show('alpha', full ? `${number(result.alpha, 6)} rad` : '–');
    show('radius', full ? `${number(result.radius, 4)} m` : '–');
    show('scale', full ? `${number(result.catenaryScale, 4)} m` : '–');
    show('message', {
      point: 'A and B coincide: there is nothing to draw.',
      vertical: 'A and B are (almost) on the same vertical line: all the curves reduce to a segment.',
      curves: '',
    }[result.kind]);
  }

  drawGrid();
  const paths = {};
  for (const name of NAMES) paths[name] = element('path', { class: `curve ${name}` }, svg);
  const fastestPaths = {};
  for (const name of FAMILIES) {
    fastestPaths[name] = element('path', { class: `curve fastest ${name}` }, svg);
  }
  for (const option of OPTIONS) {
    document.getElementById(`show-${option}`).addEventListener('change', render);
  }
  svg.setAttribute('viewBox', `0 0 ${toX(VIEW.right)} ${toY(VIEW.bottom)}`);
  handles.A = createHandle('A');
  handles.B = createHandle('B');
  document.getElementById('reset').addEventListener('click', () => {
    points.A = { ...DEFAULTS.A };
    points.B = { ...DEFAULTS.B };
    render();
  });
  new ResizeObserver(() => {
    const width = svg.getBoundingClientRect().width;
    if (!width) return; // not laid out: keep the previous size
    zoom = Math.max(1, toX(VIEW.right) / width);
    svg.style.setProperty('--zoom', zoom);
    render();
  }).observe(svg);
  render();
})();
