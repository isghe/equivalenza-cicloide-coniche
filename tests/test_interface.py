"""The web page: its scripts run against a simulated document built from index.html.

The document keeps the type of each element and runs every script where it
stands, so that it only finds what precedes it. Covers drawing, check boxes,
keyboard, dragging and reset. It does not replace a browser: appearance, touch and
real pointer handling are not checked.

Needs Node.js; skipped when it is not installed.
"""
import json
import math
import re
import shutil
import subprocess
import unittest
from html.parser import HTMLParser
from pathlib import Path

SITE = Path(__file__).resolve().parents[1] / 'docs'
NODE = shutil.which('node')

# A document with just what app.js uses. A point (X, Y) in metres is at
# ((X + 2) * 200, (0.8 - Y) * 200) in drawing units, and on the simulated screen at
# those units times SCALE plus an offset.
RUNNER = """
const fs = require('fs');
const vm = require('vm');
const { site, elements, scripts, steps, scale } = JSON.parse(fs.readFileSync(0, 'utf8'));
const offset = { x: 30, y: 70 };

class Element {
  constructor(tag, attributes = {}) {
    this.tag = tag;
    this.attributes = { ...attributes };
    this.children = [];
    this.listeners = {};
    this.options = {};
    this.textContent = '';
    this.hidden = 'hidden' in attributes;
    this.checked = 'checked' in attributes;
    this.properties = {};
    this.style = { setProperty: (name, value) => { this.properties[name] = value; } };
    if (tag === 'svg') {
      this.getScreenCTM = () => ({
        inverse: () => (p) => ({ x: (p.x - offset.x) / scale, y: (p.y - offset.y) / scale }),
      });
    }
  }
  setAttribute(name, value) { this.attributes[name] = String(value); }
  appendChild(child) { this.children.push(child); return child; }
  addEventListener(type, listener, options) {
    (this.listeners[type] ||= []).push(listener);
    this.options[type] = options;
  }
  fire(type, event = {}) {
    for (const listener of this.listeners[type] || []) listener({ preventDefault() {}, ...event });
  }
  hasClass(name) { return (this.attributes.class || '').split(' ').includes(name); }
  getBoundingClientRect() { return { width: 800 * scale }; }
  setPointerCapture() {}
  focus() { this.focused = (this.focused || 0) + 1; }
}

const nodes = elements.map(({ tag, attributes }) => new Element(tag, attributes));
const byId = Object.fromEntries(nodes.filter((n) => n.attributes.id).map((n) => [n.attributes.id, n]));
let parsed = 0; // how many elements the document holds so far
const present = () => nodes.slice(0, parsed);
const context = {
  document: {
    getElementById: (id) => present().find((n) => n.attributes.id === id) || null,
    createElementNS: (namespace, tag) => new Element(tag),
    querySelectorAll: (selector) => present().filter((n) => n.hasClass(selector.slice(1))),
  },
  DOMPoint: class { constructor(x, y) { this.x = x; this.y = y; } matrixTransform(m) { return m(this); } },
  ResizeObserver: class { constructor(callback) { this.callback = callback; } observe() { this.callback(); } },
};
vm.createContext(context);
for (const { src, after, deferred } of scripts) {
  parsed = deferred ? nodes.length : after;
  vm.runInContext(fs.readFileSync(`${site}/${src}`, 'utf8'), context);
}
parsed = nodes.length;

const plot = byId.plot;
const handles = () => plot.children.filter((c) => c.hasClass('handle'));
const snapshot = () => ({
  text: Object.fromEntries(Object.entries(byId).map(([id, n]) => [id, n.textContent])),
  paths: Object.fromEntries(plot.children.filter((c) => c.hasClass('curve') && c.attributes.d)
    .map((c) => [c.attributes.class.replace('curve ', ''), c.attributes.d])),
  handles: handles().map((h) => h.attributes.transform),
  cancelled,
  focused: handles().map((h) => h.focused || 0),
  zoom: plot.properties['--zoom'],
  hidden: Object.fromEntries(Object.entries(byId).map(([id, n]) => [id, n.hidden])),
});

// The screen position of a point given in metres.
const at = ([x, y]) => ({
  clientX: (x + 2) * 200 * scale + offset.x,
  clientY: (0.8 - y) * 200 * scale + offset.y,
  pointerId: 1,
});
let cancelled = []; // for each touch event of the last finger drag

const output = [snapshot()];
for (const [action, ...values] of steps) {
  if (action === 'check') {
    byId[values[0]].checked = values[1];
    byId[values[0]].fire('change');
  } else if (action === 'key') {
    handles()[values[0]].fire('keydown', { key: values[1], shiftKey: values[2] });
  } else if (action === 'drag') {
    const [index, from, to] = values;
    const handle = handles()[index];
    handle.fire('pointerdown', at(from));
    handle.fire('pointermove', at(to));
    handle.fire('pointerup', at(to));
  } else if (action === 'finger') {
    // Touch events along the way, with the pointer events a phone sends beside
    // them, the loss of the capture included; one more move after lifting.
    const [index, from, ...way] = values;
    const handle = handles()[index];
    cancelled = [];
    const touch = (type, point) => {
      let prevented = false;
      handle.fire(type, { targetTouches: [at(point)], preventDefault() { prevented = true; } });
      cancelled.push(prevented && handle.options[type].passive === false);
    };
    const pointer = (type, point) => handle.fire(type, { ...at(point), pointerType: 'touch' });
    pointer('pointerdown', from);
    touch('touchstart', from);
    for (const point of way) {
      pointer('lostpointercapture', point);
      pointer('pointercancel', point);
      pointer('pointermove', from);
      touch('touchmove', point);
    }
    handle.fire('touchend');
    handle.fire('touchmove', { targetTouches: [at(from)] });
  } else if (action === 'click') {
    byId[values[0]].fire('click');
  }
  output.push(snapshot());
}
process.stdout.write(JSON.stringify(output));
"""

# The check boxes, show-<option>, in the order in which the curves are drawn.
OPTIONS = ['brachistochrone', 'parabola', 'circle', 'catenary', 'fastest-parabola',
           'fastest-circle', 'fastest-catenary']
EQUAL = OPTIONS[:4]  # ticked when the page opens
FASTEST = OPTIONS[4:]

STEPS = {
    'fastest parabola': ['check', 'show-fastest-parabola', True],
    'fastest too': ['check', 'show-fastest-circle', True],
    'all': ['check', 'show-fastest-catenary', True],
    'no parabola': ['check', 'show-parabola', False],
    'no circle': ['check', 'show-circle', False],
    'no catenary': ['check', 'show-catenary', False],
    'fastest only': ['check', 'show-brachistochrone', False],
    'no fastest circle': ['check', 'show-fastest-circle', False],
    'fastest catenary only': ['check', 'show-fastest-parabola', False],
    'neither': ['check', 'show-fastest-catenary', False],
    'brachistochrone again': ['check', 'show-brachistochrone', True],
    'parabola again': ['check', 'show-parabola', True],
    'circle again': ['check', 'show-circle', True],
    'equal again': ['check', 'show-catenary', True],
    'arrow': ['key', 1, 'ArrowDown', False],
    'shift arrow': ['key', 1, 'ArrowDown', True],
    'drag B': ['drag', 1, [1, -0.11], [1.3, -0.7]],
    'fastest parabola, B lower': ['check', 'show-fastest-parabola', True],
    'two, B lower': ['check', 'show-fastest-circle', True],
    'all, B lower': ['check', 'show-fastest-catenary', True],
    'drag A outside': ['drag', 0, [-1, 0], [-5, -5]],
    'reset': ['click', 'reset'],
    'near level': ['drag', 1, [1, 0], [1.2, 0.02]],
    'coincident': ['drag', 1, [1.2, 0], [-1, 0]],
    'vertical': ['drag', 1, [-1, 0], [-1, -0.8]],
    'reset again': ['click', 'reset'],
    'finger': ['finger', 1, [1, 0], [1.1, -0.3], [1.2, -0.5], [1.4, -0.9]],
}


class Page(HTMLParser):
    """Elements with an id or a class, and the scripts with their position."""

    def __init__(self):
        super().__init__()
        self.elements, self.scripts = [], []

    def handle_starttag(self, tag, attributes):
        attributes = {name: value or '' for name, value in attributes}
        if tag == 'script':
            self.scripts.append({'src': attributes['src'], 'after': len(self.elements),
                                 'deferred': 'defer' in attributes})
        elif 'id' in attributes or 'class' in attributes:
            self.elements.append({'tag': tag, 'attributes': attributes})


def read_page():
    page = Page()
    page.feed((SITE / 'index.html').read_text(encoding='utf-8'))
    return page


def run(scale, steps):
    page = read_page()
    data = {'site': SITE.as_posix(), 'elements': page.elements, 'scripts': page.scripts,
            'steps': steps, 'scale': scale}
    result = subprocess.run([NODE, '-e', RUNNER], input=json.dumps(data), capture_output=True,
                            text=True, encoding='utf-8')
    if result.returncode:
        raise AssertionError(result.stderr)
    return json.loads(result.stdout)


def numbers(text):
    return [float(n) for n in re.findall(r'-?\d+(?:\.\d+)?', text)]


class Elements(unittest.TestCase):
    def test_types(self):
        found = {e['attributes'].get('id'): (e['tag'], e['attributes'].get('type'))
                 for e in read_page().elements}
        self.assertEqual(found['plot'], ('svg', None))
        for option in OPTIONS:
            self.assertEqual(found['show-' + option], ('input', 'checkbox'))
        self.assertEqual(found['reset'], ('button', 'button'))


@unittest.skipUnless(NODE, 'Node.js is not installed')
class Interface(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.states = dict(zip(['start', *STEPS], run(1.25, list(STEPS.values()))))

    def check_view(self, name, *shown):
        """The curves drawn, and the table rows and columns, when only `shown` are ticked."""
        state = self.states[name]
        hidden = state['hidden']
        with self.subTest(state=name):
            self.assertEqual(list(state['paths']),
                             [o.replace('fastest-', 'fastest ') for o in OPTIONS if o in shown])
            # The brachistochrone row stays: it is the reference of the percentages.
            self.assertFalse(hidden['row-time-brachistochrone'])
            equal = {'parabola', 'circle', 'catenary'}
            self.assertEqual(hidden['equal-table'], not equal & set(shown))
            for curve in equal:
                self.assertEqual(hidden['row-time-' + curve], curve not in shown)
            self.assertEqual(hidden['row-kappa'], 'parabola' not in shown)
            self.assertEqual(hidden['row-alpha'], 'circle' not in shown)
            self.assertEqual(hidden['row-radius'], 'circle' not in shown)
            self.assertEqual(hidden['row-scale'], 'catenary' not in shown)
            self.assertEqual(hidden['fastest-table'], not set(FASTEST) & set(shown))
            for family in ('parabola', 'circle', 'catenary'):
                off = 'fastest-' + family not in shown
                self.assertEqual(hidden['fast-head-' + family], off)
                for row in ('parameter', 'length', 'time', 'longer', 'slower', 'saved'):
                    self.assertEqual(hidden[f'fast-{row}-{family}'], off)

    def test_initial_page(self):
        self.check_view('start', *EQUAL)
        text = self.states['start']['text']
        self.assertEqual((text['point-A'], text['point-B']), ('(-1.00, 0.00)', '(1.00, 0.00)'))
        self.assertEqual((text['kappa'], text['alpha']), ('1.420240', '1.174617 rad'))
        self.assertEqual(text['scale'], '0.8112 m')
        names = ('brachistochrone', 'parabola', 'circle', 'catenary')
        self.assertEqual([text['time-' + n] for n in names],
                         ['1.1318 s', '1.1728 s', '1.1422 s', '1.1635 s'])
        self.assertEqual(text['extra-catenary'], '+2.80%')

    def test_check_boxes(self):
        # Each box shows or hides its own curve, and the rows of the tables that follow it.
        self.check_view('fastest parabola', *EQUAL, 'fastest-parabola')
        self.check_view('fastest too', *EQUAL, 'fastest-parabola', 'fastest-circle')
        self.check_view('all', *EQUAL, *FASTEST)
        self.check_view('no parabola', 'brachistochrone', 'circle', 'catenary', *FASTEST)
        self.check_view('no circle', 'brachistochrone', 'catenary', *FASTEST)
        self.check_view('no catenary', 'brachistochrone', *FASTEST)
        self.check_view('fastest only', *FASTEST)
        self.check_view('no fastest circle', 'fastest-parabola', 'fastest-catenary')
        self.check_view('fastest catenary only', 'fastest-catenary')
        self.check_view('neither')
        self.check_view('brachistochrone again', 'brachistochrone')
        self.check_view('parabola again', 'brachistochrone', 'parabola')
        self.check_view('circle again', 'brachistochrone', 'parabola', 'circle')
        self.check_view('equal again', *EQUAL)
        self.check_view('all, B lower', *EQUAL, *FASTEST)

    def test_drawn_curves(self):
        # Every path joins the two points and is as long as the table says. Its
        # shape is checked first, as the numbers alone do not tell what is drawn:
        # a move to the first point, then only lines.
        pair = r'-?\d+\.\d+ -?\d+\.\d+'
        for name in ('start', 'all', 'drag B', 'all, B lower', 'reset'):
            state = self.states[name]
            ends = sorted(tuple(numbers(t)[:2]) for t in state['handles'])
            for curve, data in state['paths'].items():
                with self.subTest(state=name, curve=curve):
                    self.assertRegex(data, rf'\AM{pair}(?:L{pair})+\Z')
                    values = numbers(data)
                    points = list(zip(values[::2], values[1::2]))
                    self.assertGreater(len(points), 100)
                    for found, expected in zip(sorted((points[0], points[-1])), ends):
                        self.assertLess(math.dist(found, expected), 0.05)
                    if curve.startswith('fastest '):
                        length = float(state['text']['fast-length-' + curve.split()[1]])
                    else:
                        length = numbers(state['text']['length'])[0]
                    drawn = sum(math.dist(a, b) for a, b in zip(points, points[1:]))
                    self.assertAlmostEqual(drawn, length * 200, delta=0.5)

    def test_table_of_fastest_curves(self):
        # The values of sections 4.4 and 7.4 of the note.
        text = self.states['all']['text']
        rows = {'parameter': ('1.532367', '1.243324', '0.7618'),
                'longer': ('+2.93%', '+3.13%', '+3.12%'),
                'slower': ('+3.48%', '+0.74%', '+2.64%'), 'saved': ('0.13%', '0.17%', '0.15%'),
                'time': ('1.1712', '1.1402', '1.1617'), 'length': ('2.6211', '2.6262', '2.6259')}
        for row, expected in rows.items():
            with self.subTest(row=row):
                self.assertEqual(
                    tuple(text[f'fast-{row}-{n}'] for n in ('parabola', 'circle', 'catenary')),
                    expected)

    def test_moving_the_points(self):
        point = lambda state, name: self.states[state]['text']['point-' + name]
        self.assertEqual(point('arrow', 'B'), '(1.00, -0.01)')
        self.assertEqual(point('shift arrow', 'B'), '(1.00, -0.11)')
        self.assertEqual(point('drag B', 'B'), '(1.30, -0.70)')
        self.assertEqual(point('drag A outside', 'A'), '(-1.80, -2.20)')
        self.assertEqual((point('reset', 'A'), point('reset', 'B')),
                         ('(-1.00, 0.00)', '(1.00, 0.00)'))
        for id in ('kappa', 'scale'):
            self.assertNotEqual(self.states['drag B']['text'][id],
                                self.states['start']['text'][id])

    def test_dragging_with_a_finger(self):
        before, after = self.states['reset again'], self.states['finger']
        self.assertEqual(after['text']['point-B'], '(1.40, -0.90)')
        # The page does not scroll, and no point is marked as selected.
        self.assertEqual(after['cancelled'], [True] * 4)
        self.assertEqual(after['focused'], before['focused'])

    def test_dragging_near_level(self):
        self.assertEqual(self.states['near level']['text']['point-B'], '(1.20, 0.00)')

    def test_messages(self):
        self.assertEqual(self.states['reset']['text']['message'], '')
        coincident = self.states['coincident']
        self.assertIn('coincide', coincident['text']['message'])
        self.assertEqual(coincident['paths'], {})
        self.assertIn('same vertical line', self.states['vertical']['text']['message'])

    def test_points_grow_on_small_screens(self):
        # At 320 pixels the 800 units of the drawing are shown 2.5 times smaller.
        for state, zoom in ((self.states['start'], 1), (run(0.4, [])[0], 2.5)):
            with self.subTest(zoom=zoom):
                self.assertAlmostEqual(state['zoom'], zoom)
                for transform in state['handles']:
                    self.assertAlmostEqual(numbers(transform)[2], zoom)


if __name__ == '__main__':
    unittest.main()
