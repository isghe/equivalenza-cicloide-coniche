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
import riferimento_catenaria

SCRIPT = Path(__file__).resolve().parents[1] / 'docs' / 'curves.js'
NODE = shutil.which('node')
NAMES = ('brachistochrone', 'parabola', 'circle', 'catenary')
SAMPLES = 4000

RUNNER = """
const { solve, parabola, circle, catenary } = require(process.argv[1]);
const { cases, samples } = JSON.parse(require('fs').readFileSync(0, 'utf8'));
const output = cases.map(([a, b]) => {
  const result = solve({ x: a[0], y: a[1] }, { x: b[0], y: b[1] }, { fastest: true });
  if (result.kind === 'curves') {
    // Descent times with the parameter of the fastest curves slightly changed.
    const { run, drop, fastest } = result;
    result.neighbours = {
      parabola: [0.999, 1.001].map((f) => parabola(run, drop, f * fastest.parabola.kappa).time()),
      circle: [0.999, 1.001].map((f) => circle(run, drop, f * fastest.circle.alpha).time()),
      catenary: [0.999, 1.001].map((f) => catenary(run, drop, f * fastest.catenary.scale).time()),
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


# Independent integrals with x = start + run v^2, for chords that are not too
# close to level: there they come near a singularity at the arrival.

def parabola_time(kappa, run, drop):
    mu = drop / run
    integrand = lambda v: (math.hypot(1, kappa * (2 * v * v - 1) - mu)
                           / math.sqrt(mu + kappa * (1 - v * v)))
    return math.sqrt(2 * run / riferimento.G) * riferimento.simpson(integrand, 0, 1)


def parabola_slope(kappa, mu):
    """Derivative of the integral of parabola_time with respect to kappa."""
    def integrand(v):
        p = kappa * (2 * v * v - 1) - mu
        depth = mu + kappa * (1 - v * v)
        return (math.hypot(1, p) / math.sqrt(depth)
                * (p * (2 * v * v - 1) / (1 + p * p) - (1 - v * v) / (2 * depth)))
    return riferimento.simpson(integrand, 0, 1)


def _arc(alpha, gamma, v):
    """Weight of the arc time integral and the two angles it depends on."""
    v = max(v, 1e-6)
    first, second = alpha * v * v, gamma + alpha * (1 - v * v)
    return v / math.sqrt(math.sin(first) * math.sin(second)), v, first, second


def circle_time(alpha, run, drop):
    radius = math.hypot(run, drop) / (2 * math.sin(alpha))
    gamma = math.atan2(drop, run)
    return (2 * alpha * math.sqrt(radius / riferimento.G)
            * riferimento.simpson(lambda v: _arc(alpha, gamma, v)[0], 0, 1))


def circle_slope(alpha, mu):
    """Derivative of circle_time with respect to alpha, up to a positive factor."""
    def integrand(v):
        weight, v, first, second = _arc(alpha, math.atan(mu), v)
        return weight * (1 / alpha - 0.5 / math.tan(alpha) - 0.5 * v * v / math.tan(first)
                         - 0.5 * (1 - v * v) / math.tan(second))
    return riferimento.simpson(integrand, 0, 1)


def catenary_time(s, run, drop):
    """Time of the catenary of scale run / (2 s)."""
    a = run / (2 * s)
    x0 = run / 2 + a * math.asinh(drop / (2 * a * math.sinh(s)))

    def integrand(v):
        x = run * max(v, 1e-6) ** 2
        depth = 2 * a * math.sinh(x / (2 * a)) * math.sinh((2 * x0 - x) / (2 * a))
        return math.cosh((x - x0) / a) * math.sqrt(x / depth)
    return math.sqrt(2 * run / riferimento.G) * riferimento.simpson(integrand, 0, 1)


def catenary_slope(s, mu):
    """Derivative of catenary_time with respect to s, by a central difference."""
    return (catenary_time(s + 1e-5, 1, mu) - catenary_time(s - 1e-5, 1, mu)) / 2e-5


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
                for name in keys:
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

    def test_fastest_level_catenary_matches_the_note(self):
        b = riferimento_catenaria.B_MIN  # 1 / scale when the distance is 2
        for (start, end), result in zip(LEVEL, solve(LEVEL)):
            d = end[0] - start[0]
            with self.subTest(a=start, b=end):
                curve = result['fastest']['catenary']
                self.assertAlmostEqual(d / (2 * curve['scale']), b, delta=1e-6)
                self.assertAlmostEqual(curve['time'], riferimento_catenaria.tempo(b)
                                       * math.sqrt(d / 2), delta=1e-9)

    def test_fastest_curves_are_minima(self):
        for (a, b), result in zip(LEVEL + GENERAL, solve(LEVEL + GENERAL)):
            for name in ('parabola', 'circle', 'catenary'):
                with self.subTest(a=a, b=b, curve=name):
                    time = result['fastest'][name]['time']
                    self.assertLess(time, min(result['neighbours'][name]))
                    self.assertLessEqual(time, result['curves'][name]['time'])
                    self.assertGreater(time, result['curves']['brachistochrone']['time'])

    def test_steep_fastest_parameters(self):
        # The first case can be reached in the page: the minimum is very flat there.
        cases = [((0, 0.6), (0.01, -2.2)), ((0, 0), (0.1, -1)), ((0, 0), (0.01, -1))]
        for (a, b), result in zip(cases, solve(cases)):
            mu = (a[1] - b[1]) / (b[0] - a[0])
            for name, key, slope, tolerance in (('parabola', 'kappa', parabola_slope, 1e-6),
                                                ('circle', 'alpha', circle_slope, 1e-8)):
                with self.subTest(a=a, b=b, curve=name):
                    found = result['fastest'][name][key]
                    exact = riferimento.bisezione(lambda p: slope(p, mu), 0.9 * found, 1.1 * found)
                    self.assertAlmostEqual(found, exact, delta=tolerance)
            with self.subTest(a=a, b=b, curve='catenary'):
                found = (b[0] - a[0]) / (2 * result['fastest']['catenary']['scale'])
                exact = riferimento.bisezione(lambda s: catenary_slope(s, mu),
                                              0.9 * found, 1.1 * found)
                self.assertAlmostEqual(found, exact, delta=1e-5)

    def test_times_from_independent_integrals(self):
        cases = [(a, b) for a, b in GENERAL if abs(b[1] - a[1]) > 0.2 * abs(b[0] - a[0])]
        for (a, b), result in zip(cases, solve(cases)):
            run, drop = abs(b[0] - a[0]), abs(b[1] - a[1])
            mu = drop / run
            angle = riferimento.angolo_finale(mu)
            expected = [('brachistochrone', result['curves']['brachistochrone'],
                         angle * math.sqrt(run / (angle - math.sin(angle)) / riferimento.G))]
            for curves in (result['curves'], result['fastest']):
                length = curves['parabola']['length'] / run
                kappa = riferimento.bisezione(
                    lambda k: riferimento.lunghezza_parabola(k, mu) - length, 0, 2 + mu)
                expected.append(('parabola', curves['parabola'], parabola_time(kappa, run, drop)))
                chord = math.hypot(run, drop)
                alpha = riferimento.bisezione(
                    lambda x: x / math.sin(x) - curves['circle']['length'] / chord, 0, math.pi / 2)
                expected.append(('circle', curves['circle'], circle_time(alpha, run, drop)))
                ratio = math.sqrt(curves['catenary']['length'] ** 2 - drop ** 2) / run
                s = riferimento.bisezione(lambda z: math.sinh(z) / z - ratio, 1e-6, 20)
                expected.append(('catenary', curves['catenary'], catenary_time(s, run, drop)))
            for name, curve, time in expected:
                with self.subTest(a=a, b=b, curve=name):
                    self.assertAlmostEqual(curve['time'] / time, 1, delta=1e-8)

    def test_vertical_threshold(self):
        below, above = solve([((0, 0), (0.0009, -1)), ((0, 0), (0.0011, -1))])
        self.assertEqual((below['kind'], above['kind']), ('vertical', 'curves'))
        for name in NAMES:
            self.assertAlmostEqual(above['curves'][name]['time'] / below['curves'][name]['time'],
                                   1, delta=1e-5)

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
