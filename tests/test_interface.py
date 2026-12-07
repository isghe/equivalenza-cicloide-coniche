"""The web page: its scripts run against a simulated document built from index.html.

Covers drawing, check boxes, keyboard, dragging and reset. It does not replace a
browser: appearance, touch and real pointer handling are not checked.

Needs Node.js; skipped when it is not installed.
"""
import json
import shutil
import subprocess
import unittest
from html.parser import HTMLParser
from pathlib import Path

SITE = Path(__file__).resolve().parents[1] / 'docs'
NODE = shutil.which('node')

# A document with just what app.js uses. The screen coordinates are the drawing
# units: x = (X + 2) * 200, y = (0.8 - Y) * 200 for a point (X, Y) in metres.
RUNNER = """
const fs = require('fs');
const vm = require('vm');
const { site, elements, scripts, steps } = JSON.parse(fs.readFileSync(0, 'utf8'));

class Element {
  constructor(attributes = {}) {
    this.attributes = { ...attributes };
    this.children = [];
    this.listeners = {};
    this.textContent = '';
    this.hidden = 'hidden' in attributes;
    this.checked = 'checked' in attributes;
    this.style = { setProperty() {} };
  }
  setAttribute(name, value) { this.attributes[name] = String(value); }
  appendChild(child) { this.children.push(child); return child; }
  addEventListener(type, listener) { (this.listeners[type] ||= []).push(listener); }
  fire(type, event = {}) {
    for (const listener of this.listeners[type] || []) listener({ preventDefault() {}, ...event });
  }
  hasClass(name) { return (this.attributes.class || '').split(' ').includes(name); }
  getBoundingClientRect() { return { width: 800 }; }
  getScreenCTM() { return { inverse: () => null }; }
  setPointerCapture() {}
  focus() {}
}

const nodes = elements.map((attributes) => new Element(attributes));
const byId = Object.fromEntries(nodes.filter((n) => n.attributes.id).map((n) => [n.attributes.id, n]));
const context = {
  document: {
    getElementById: (id) => byId[id] || null,
    createElementNS: () => new Element(),
    querySelectorAll: (selector) => nodes.filter((n) => n.hasClass(selector.slice(1))),
  },
  DOMPoint: class { constructor(x, y) { this.x = x; this.y = y; } matrixTransform() { return this; } },
  ResizeObserver: class { constructor(callback) { this.callback = callback; } observe() { this.callback(); } },
};
vm.createContext(context);
for (const script of scripts) vm.runInContext(fs.readFileSync(`${site}/${script}`, 'utf8'), context);

const plot = byId.plot;
const handles = () => plot.children.filter((c) => c.hasClass('handle'));
const snapshot = () => ({
  text: Object.fromEntries(Object.entries(byId).map(([id, n]) => [id, n.textContent])),
  curves: plot.children.filter((c) => c.hasClass('curve') && c.attributes.d)
    .map((c) => c.attributes.class.replace('curve ', '')),
  equalHidden: nodes.filter((n) => n.hasClass('equal')).map((n) => n.hidden),
  fastestHidden: byId['fastest-table'].hidden,
});

const output = [snapshot()];
for (const [action, ...values] of steps) {
  if (action === 'check') {
    byId[values[0]].checked = values[1];
    byId[values[0]].fire('change');
  } else if (action === 'key') {
    handles()[values[0]].fire('keydown', { key: values[1], shiftKey: values[2] });
  } else if (action === 'drag') {
    const [index, from, to] = values;
    const at = ([x, y]) => ({ clientX: (x + 2) * 200, clientY: (0.8 - y) * 200, pointerId: 1 });
    const handle = handles()[index];
    handle.fire('pointerdown', at(from));
    handle.fire('pointermove', at(to));
    handle.fire('pointerup', at(to));
  } else if (action === 'click') {
    byId[values[0]].fire('click');
  }
  output.push(snapshot());
}
process.stdout.write(JSON.stringify(output));
"""

STEPS = {
    'fastest too': ['check', 'show-fastest', True],
    'fastest only': ['check', 'show-equal', False],
    'neither': ['check', 'show-fastest', False],
    'equal again': ['check', 'show-equal', True],
    'arrow': ['key', 1, 'ArrowDown', False],
    'shift arrow': ['key', 1, 'ArrowDown', True],
    'drag B': ['drag', 1, [1, -0.11], [1.3, -0.7]],
    'drag A outside': ['drag', 0, [-1, 0], [-5, -5]],
    'reset': ['click', 'reset'],
}


class Page(HTMLParser):
    """Elements with an id or a class, and the scripts, in document order."""

    def __init__(self):
        super().__init__()
        self.elements, self.scripts = [], []

    def handle_starttag(self, tag, attributes):
        attributes = {name: value or '' for name, value in attributes}
        if tag == 'script':
            self.scripts.append(attributes['src'])
        elif 'id' in attributes or 'class' in attributes:
            self.elements.append(attributes)


@unittest.skipUnless(NODE, 'Node.js is not installed')
class Interface(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        page = Page()
        page.feed((SITE / 'index.html').read_text(encoding='utf-8'))
        data = {'site': SITE.as_posix(), 'elements': page.elements, 'scripts': page.scripts,
                'steps': list(STEPS.values())}
        run = subprocess.run([NODE, '-e', RUNNER], input=json.dumps(data), capture_output=True,
                             text=True, encoding='utf-8')
        if run.returncode:
            raise AssertionError(run.stderr)
        cls.states = dict(zip(['start', *STEPS], json.loads(run.stdout)))

    def check_view(self, name, equal, fastest):
        state = self.states[name]
        expected = ['brachistochrone']
        expected += ['parabola', 'circle'] if equal else []
        expected += ['fastest parabola', 'fastest circle'] if fastest else []
        with self.subTest(state=name):
            self.assertEqual(state['curves'], expected)
            self.assertEqual(set(state['equalHidden']), {not equal})
            self.assertEqual(state['fastestHidden'], not fastest)

    def test_initial_page(self):
        self.check_view('start', equal=True, fastest=False)
        text = self.states['start']['text']
        self.assertEqual((text['point-A'], text['point-B']), ('(-1.00, 0.00)', '(1.00, 0.00)'))
        self.assertEqual((text['kappa'], text['alpha']), ('1.420240', '1.174617 rad'))
        self.assertEqual([text['time-' + n] for n in ('brachistochrone', 'parabola', 'circle')],
                         ['1.1318 s', '1.1728 s', '1.1422 s'])

    def test_check_boxes(self):
        self.check_view('fastest too', equal=True, fastest=True)
        self.check_view('fastest only', equal=False, fastest=True)
        self.check_view('neither', equal=False, fastest=False)
        self.check_view('equal again', equal=True, fastest=False)

    def test_table_of_fastest_curves(self):
        # The values of section 4.4 of the note.
        text = self.states['fastest too']['text']
        rows = {'parameter': ('1.532367', '1.243324'), 'longer': ('+2.93%', '+3.13%'),
                'slower': ('+3.48%', '+0.74%'), 'saved': ('0.13%', '0.17%'),
                'time': ('1.1712', '1.1402'), 'length': ('2.6211', '2.6262')}
        for row, expected in rows.items():
            with self.subTest(row=row):
                self.assertEqual((text[f'fast-{row}-parabola'], text[f'fast-{row}-circle']),
                                 expected)

    def test_moving_the_points(self):
        point = lambda state, name: self.states[state]['text']['point-' + name]
        self.assertEqual(point('arrow', 'B'), '(1.00, -0.01)')
        self.assertEqual(point('shift arrow', 'B'), '(1.00, -0.11)')
        self.assertEqual(point('drag B', 'B'), '(1.30, -0.70)')
        self.assertEqual(point('drag A outside', 'A'), '(-1.80, -2.20)')
        self.assertEqual((point('reset', 'A'), point('reset', 'B')),
                         ('(-1.00, 0.00)', '(1.00, 0.00)'))
        self.assertNotEqual(self.states['drag B']['text']['kappa'],
                            self.states['start']['text']['kappa'])


if __name__ == '__main__':
    unittest.main()
