"""The curves computed by the web page (docs/curves.js), checked from their points.

Needs Node.js; skipped when it is not installed.
"""
import json
import math
import shutil
import subprocess
import unittest
from pathlib import Path

import riferimento

SCRIPT = Path(__file__).resolve().parents[1] / 'docs' / 'curves.js'
NODE = shutil.which('node')
NAMES = ('brachistochrone', 'parabola', 'circle')
SAMPLES = 4000

RUNNER = """
const { solve, parabola, circle } = require(process.argv[1]);
const { cases, samples } = JSON.parse(require('fs').readFileSync(0, 'utf8'));
const output = cases.map(([a, b]) => {
  const result = solve({ x: a[0], y: a[1] }, { x: b[0], y: b[1] }, { fastest: true });
  if (result.kind === 'curves') {
    // Descent times with the parameter of the fastest curves slightly changed.
    const { run, drop, fastest } = result;
    result.neighbours = {
      parabola: [0.999, 1.001].map((f) => parabola(run, drop, f * fastest.parabola.kappa).time()),
      circle: [0.999, 1.001].map((f) => circle(run, drop, f * fastest.circle.alpha).time()),
    };
  }
  for (const curve of [...Object.values(result.curves || {}), ...Object.values(result.fastest || {})]) {
    curve.points = Array.from({ length: samples + 1 }, (_, i) => {
      const p = curve.point(i / samples);
      return [p.x, p.y];
    });
  }
  return result;
});
process.stdout.write(JSON.stringify(output));
"""

LEVEL = [((-1, 0), (1, 0)), ((-1.8, -1), (1.8, -1)), ((0.5, 0.3), (0.51, 0.3))]
GENERAL = [
    ((-1, 0), (1, -0.5)),    # B lower, to the right
    ((-1, -0.5), (1, 0)),    # B higher: the bead starts from B
    ((1, 0.6), (-1.5, -1)),  # B lower, to the left
    ((-1, 0), (1, -0.01)),   # almost level
    ((0, 0.6), (0.01, -1)),  # almost vertical
    ((-1.8, 0.6), (1.8, -1)),
    ((-0.2, 0.6), (0.2, -1)),
]


def solve(cases):
    run = subprocess.run([NODE, '-e', RUNNER, str(SCRIPT)], capture_output=True, text=True,
                         input=json.dumps({'cases': cases, 'samples': SAMPLES}), check=True)
    return json.loads(run.stdout)


def length_and_time(points):
    """Length of the polyline and time to slide along it from rest.

    On each straight piece the acceleration is constant, so its time is the length
    divided by the mean of the two speeds given by energy conservation.
    """
    top = points[0][1]
    speed = lambda p: math.sqrt(2 * riferimento.G * max(top - p[1], 0.0))
    pieces = [(math.dist(a, b), speed(a) + speed(b)) for a, b in zip(points, points[1:])]
    return (math.fsum(piece for piece, _ in pieces),
            math.fsum(2 * piece / total for piece, total in pieces))


@unittest.skipUnless(NODE, 'Node.js is not installed')
class Site(unittest.TestCase):
    def test_level_endpoints_match_the_note(self):
        expected = riferimento.tempi()
        keys = {'brachistochrone': 'cicloide', 'parabola': 'parabola', 'circle': 'cerchio'}
        for (a, b), result in zip(LEVEL, solve(LEVEL)):
            with self.subTest(a=a, b=b):
                d = b[0] - a[0]
                self.assertAlmostEqual(result['length'], 4 * d / math.pi, delta=1e-12 * d)
                self.assertAlmostEqual(result['kappa'], riferimento.KAPPA, delta=1e-9)
                self.assertAlmostEqual(result['alpha'], riferimento.ALFA, delta=1e-9)
                for name in NAMES:
                    self.assertAlmostEqual(result['curves'][name]['time'],
                                           expected[keys[name]] * math.sqrt(d / 2), delta=1e-9)

    def test_curves_from_their_points(self):
        for (a, b), result in zip(LEVEL + GENERAL, solve(LEVEL + GENERAL)):
            start, end = (b, a) if b[1] > a[1] else (a, b)
            self.assertEqual(result['kind'], 'curves')
            self.assertEqual(result['startName'], 'B' if b[1] > a[1] else 'A')
            curves = [(name, result['curves'][name]) for name in NAMES]
            curves += [('fastest ' + name, curve) for name, curve in result['fastest'].items()]
            for name in NAMES:
                self.assertAlmostEqual(result['curves'][name]['length'] / result['length'], 1,
                                       delta=1e-9)
            for name, curve in curves:
                with self.subTest(a=a, b=b, curve=name):
                    points = curve['points']
                    self.assertLess(math.dist(points[0], start), 1e-9)
                    self.assertLess(math.dist(points[-1], end), 1e-9)
                    self.assertLessEqual(max(y for _, y in points), start[1] + 1e-12)
                    length, time = length_and_time(points)
                    self.assertAlmostEqual(length / curve['length'], 1, delta=1e-6)
                    self.assertAlmostEqual(time / curve['time'], 1, delta=2e-4)
            # The brachistochrone is the fastest curve between the two points.
            times = [result['curves'][name]['time'] for name in NAMES]
            self.assertLess(times[0], min(times[1:]))

    def test_fastest_level_curves_match_the_note(self):
        expected = {'parabola': ('kappa', riferimento.KAPPA_MIN, riferimento.tempo_parabola),
                    'circle': ('alpha', riferimento.ALFA_MIN, riferimento.tempo_cerchio)}
        for (a, b), result in zip(LEVEL, solve(LEVEL)):
            scale = math.sqrt((b[0] - a[0]) / 2)
            for name, (key, parameter, time) in expected.items():
                with self.subTest(a=a, b=b, curve=name):
                    curve = result['fastest'][name]
                    self.assertAlmostEqual(curve[key], parameter, delta=1e-6)
                    self.assertAlmostEqual(curve['time'], time(parameter) * scale, delta=1e-9)

    def test_fastest_curves_are_minima(self):
        for (a, b), result in zip(LEVEL + GENERAL, solve(LEVEL + GENERAL)):
            for name in ('parabola', 'circle'):
                with self.subTest(a=a, b=b, curve=name):
                    time = result['fastest'][name]['time']
                    self.assertLess(time, min(result['neighbours'][name]))
                    self.assertLessEqual(time, result['curves'][name]['time'])
                    self.assertGreater(time, result['curves']['brachistochrone']['time'])

    def test_shapes(self):
        for (a, b), result in zip(GENERAL, solve(GENERAL)):
            run, rise = b[0] - a[0], b[1] - a[1]
            with self.subTest(a=a, b=b, curve='parabola'):
                for x, y in result['curves']['parabola']['points'][::200]:
                    chord = a[1] + rise * (x - a[0]) / run
                    sag = result['kappa'] / abs(run) * (x - a[0]) * (x - b[0])
                    self.assertAlmostEqual(y, chord + sag, delta=1e-9 * (1 + abs(rise / run)))
            with self.subTest(a=a, b=b, curve='circle'):
                # Centre on the perpendicular bisector of AB, above the chord.
                middle = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
                normal = (-rise, run) if run > 0 else (rise, -run)
                offset = result['radius'] * math.cos(result['alpha']) / result['chord']
                centre = (middle[0] + offset * normal[0], middle[1] + offset * normal[1])
                for point in result['curves']['circle']['points'][::200]:
                    self.assertAlmostEqual(math.dist(point, centre), result['radius'],
                                           delta=1e-9 * result['radius'])

    def test_degenerate_endpoints(self):
        vertical, coincident = solve([((0.5, -1), (0.5, 0.6)), ((0.2, 0.1), (0.2, 0.1))])
        self.assertEqual(vertical['kind'], 'vertical')
        self.assertEqual(vertical['startName'], 'B')
        for name in NAMES:
            self.assertAlmostEqual(vertical['curves'][name]['time'],
                                   math.sqrt(2 * 1.6 / riferimento.G), delta=1e-12)
        for curve in vertical['fastest'].values():
            self.assertEqual(curve['time'], vertical['curves']['parabola']['time'])
        self.assertEqual(coincident['kind'], 'point')


if __name__ == '__main__':
    unittest.main()
