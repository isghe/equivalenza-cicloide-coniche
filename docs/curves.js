/* Brachistochrone, parabola and lower circular arc between two points, all three
 * with the length of the brachistochrone.
 *
 * Coordinates are in metres, y pointing up. The bead starts at rest from the
 * higher point and slides without friction.
 *
 * Each curve is returned as { time, point(w) } with w from 0 (start) to 1 (end).
 * The parameter behind w is chosen so that the travel-time integrand stays
 * finite: no singularity at the start, where the speed is zero.
 */
(function (root) {
  'use strict';

  const G = 9.81;
  // Below this horizontal/drop ratio the three curves cannot be told apart from
  // the vertical segment, and solving for them loses precision.
  const VERTICAL_RATIO = 1e-3;
  const MIN_CHORD = 1e-9;

  /** Zero of an increasing function between low and high. */
  function bisect(f, low, high) {
    for (let i = 0; i < 100; i++) {
      const mid = (low + high) / 2;
      if (f(mid) < 0) low = mid;
      else high = mid;
    }
    return (low + high) / 2;
  }

  function simpson(f, a, b, n = 400) {
    const h = (b - a) / n;
    let sum = f(a) + f(b);
    for (let i = 1; i < n; i++) sum += (i % 2 ? 4 : 2) * f(a + i * h);
    return (sum * h) / 3;
  }

  // theta - sin(theta), by series where the subtraction would cancel.
  function thetaMinusSin(t) {
    if (t < 0.1) return ((t * t * t) / 6) * (1 - ((t * t) / 20) * (1 - (t * t) / 42));
    return t - Math.sin(t);
  }

  function oneMinusCos(t) {
    const s = Math.sin(t / 2);
    return 2 * s * s;
  }

  // In the three solvers below the start is the origin, the end is (run, -drop),
  // with run > 0 and drop >= 0.

  function brachistochrone(run, drop) {
    const direction = Math.atan2(run, drop);
    const theta = drop === 0
      ? 2 * Math.PI
      : bisect((t) => Math.atan2(thetaMinusSin(t), oneMinusCos(t)) - direction, 0, 2 * Math.PI);
    const r = Math.hypot(run, drop) / Math.hypot(thetaMinusSin(theta), oneMinusCos(theta));
    const quarter = Math.sin(theta / 4);
    return {
      theta,
      r,
      length: 8 * r * quarter * quarter,
      time: theta * Math.sqrt(r / G),
      point: (w) => ({ x: r * thetaMinusSin(w * theta), y: -r * oneMinusCos(w * theta) }),
    };
  }

  // Vertical axis, opening upwards: y = chord line + (kappa / run) x (x - run).
  function parabola(run, drop, length) {
    const slope = -drop / run;
    const primitive = (p) => (p * Math.sqrt(1 + p * p) + Math.asinh(p)) / 2;
    const arcLength = (k) => (run * (primitive(slope + k) - primitive(slope - k))) / (2 * k);
    let high = 1;
    while (arcLength(high) < length) high *= 2;
    const kappa = bisect((k) => arcLength(k) - length, 0, high);

    // x = run * c * sin^2(psi/2) removes the singularity of the time integral.
    const c = 1 + drop / (kappa * run);
    const psiEnd = 2 * Math.asin(Math.sqrt(1 / c));
    const fraction = (psi) => c * Math.sin(psi / 2) ** 2;
    const speedFactor = (psi) => Math.hypot(1, slope + kappa * (2 * fraction(psi) - 1));
    return {
      kappa,
      time: Math.sqrt(run / (2 * G * kappa)) * simpson(speedFactor, 0, psiEnd),
      point: (w) => {
        const s = fraction(w * psiEnd);
        return { x: run * s, y: -drop * s - kappa * run * s * (1 - s) };
      },
    };
  }

  // Lower arc: the tangent angle goes from -(gamma + alpha) to alpha - gamma,
  // gamma being the slope angle of the chord and alpha the half central angle.
  function circle(run, drop, length) {
    const chord = Math.hypot(run, drop);
    const gamma = Math.atan2(drop, run);
    const alpha = bisect((a) => a / Math.sin(a) - length / chord, 0, Math.PI / 2);
    const radius = chord / (2 * Math.sin(alpha));
    const start = gamma + alpha;

    // sin(phi/2) = m sin(psi): the pendulum substitution for the time integral.
    const m = Math.sin(start / 2);
    const psiEnd = Math.asin(Math.max(-1, Math.min(1, Math.sin((alpha - gamma) / 2) / m)));
    const integrand = (psi) => 1 / Math.sqrt(1 - (m * Math.sin(psi)) ** 2);
    return {
      alpha,
      radius,
      time: Math.sqrt(radius / G) * simpson(integrand, -Math.PI / 2, psiEnd),
      point: (w) => {
        const psi = -Math.PI / 2 + w * (psiEnd + Math.PI / 2);
        const phi = 2 * Math.asin(m * Math.sin(psi));
        return {
          x: radius * (Math.sin(phi) + Math.sin(start)),
          y: -2 * radius * Math.sin((start + phi) / 2) * Math.sin((start - phi) / 2),
        };
      },
    };
  }

  /**
   * Solves the three curves between points a and b, each given as { x, y }.
   *
   * Returns { kind: 'point' } when the points coincide, { kind: 'vertical' } when
   * the curves reduce to a segment, and { kind: 'curves' } otherwise.
   */
  function solve(a, b) {
    const startsAtB = b.y > a.y;
    const start = startsAtB ? b : a;
    const end = startsAtB ? a : b;
    const run = Math.abs(end.x - start.x);
    const drop = start.y - end.y;
    const chord = Math.hypot(run, drop);
    const base = { startName: startsAtB ? 'B' : 'A', run, drop, chord };
    if (chord < MIN_CHORD) return { ...base, kind: 'point' };

    const direction = end.x < start.x ? -1 : 1;
    const toWorld = (curve) => ({
      time: curve.time,
      point: (w) => {
        const p = curve.point(w);
        return { x: start.x + direction * p.x, y: start.y + p.y };
      },
    });

    if (run <= VERTICAL_RATIO * drop) {
      const segment = toWorld({
        time: chord * Math.sqrt(2 / (G * drop)),
        point: (w) => ({ x: run * w * w, y: -drop * w * w }),
      });
      return {
        ...base,
        kind: 'vertical',
        length: chord,
        curves: { brachistochrone: segment, parabola: segment, circle: segment },
      };
    }

    const cycloid = brachistochrone(run, drop);
    const par = parabola(run, drop, cycloid.length);
    const arc = circle(run, drop, cycloid.length);
    return {
      ...base,
      kind: 'curves',
      length: cycloid.length,
      kappa: par.kappa,
      alpha: arc.alpha,
      radius: arc.radius,
      curves: {
        brachistochrone: toWorld(cycloid),
        parabola: toWorld(par),
        circle: toWorld(arc),
      },
    };
  }

  const api = { G, solve };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  else root.Curves = api;
})(this);
