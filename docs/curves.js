/* Brachistochrone, parabola and lower circular arc between two points: the
 * parabola and the arc with the length of the brachistochrone and, on request,
 * those with the shortest descent time in their own family.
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

  /** Position of the minimum of a function with a single minimum (golden section). */
  function minimise(f, low, high) {
    const ratio = (Math.sqrt(5) - 1) / 2;
    let left = high - ratio * (high - low);
    let right = low + ratio * (high - low);
    let atLeft = f(left);
    let atRight = f(right);
    for (let i = 0; i < 60; i++) {
      if (atLeft < atRight) {
        high = right;
        right = left;
        atRight = atLeft;
        left = high - ratio * (high - low);
        atLeft = f(left);
      } else {
        low = left;
        left = right;
        atLeft = atRight;
        right = low + ratio * (high - low);
        atRight = f(right);
      }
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

  // In the functions below the start is the origin, the end is (run, -drop),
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

  // Parabola with vertical axis, opening upwards:
  // y = chord line + (kappa / run) x (x - run), with kappa > 0.
  function parabola(run, drop, kappa) {
    const slope = -drop / run;
    const primitive = (p) => (p * Math.sqrt(1 + p * p) + Math.asinh(p)) / 2;

    // x = run * c * sin^2(psi/2) removes the singularity of the time integral.
    const c = 1 + drop / (kappa * run);
    const psiEnd = 2 * Math.asin(Math.sqrt(1 / c));
    const fraction = (psi) => c * Math.sin(psi / 2) ** 2;
    const speedFactor = (psi) => Math.hypot(1, slope + kappa * (2 * fraction(psi) - 1));
    return {
      kappa,
      length: () => (run * (primitive(slope + kappa) - primitive(slope - kappa))) / (2 * kappa),
      time: () => Math.sqrt(run / (2 * G * kappa)) * simpson(speedFactor, 0, psiEnd),
      point: (w) => {
        const s = fraction(w * psiEnd);
        return { x: run * s, y: -drop * s - kappa * run * s * (1 - s) };
      },
    };
  }

  // Lower arc: the tangent angle goes from -(gamma + alpha) to alpha - gamma,
  // gamma being the slope angle of the chord and alpha the half central angle.
  function circle(run, drop, alpha) {
    const gamma = Math.atan2(drop, run);
    const radius = Math.hypot(run, drop) / (2 * Math.sin(alpha));
    const start = gamma + alpha;

    // sin(phi/2) = m sin(psi): the pendulum substitution for the time integral.
    const m = Math.sin(start / 2);
    const psiEnd = Math.asin(Math.max(-1, Math.min(1, Math.sin((alpha - gamma) / 2) / m)));
    const integrand = (psi) => 1 / Math.sqrt(1 - (m * Math.sin(psi)) ** 2);
    return {
      alpha,
      radius,
      length: () => 2 * radius * alpha,
      time: () => Math.sqrt(radius / G) * simpson(integrand, -Math.PI / 2, psiEnd),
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

  function parabolaOfLength(run, drop, length) {
    const excess = (k) => parabola(run, drop, k).length() - length;
    let high = 1;
    while (excess(high) < 0) high *= 2;
    return parabola(run, drop, bisect(excess, 0, high));
  }

  function circleOfLength(run, drop, length) {
    const ratio = length / Math.hypot(run, drop);
    return circle(run, drop, bisect((a) => a / Math.sin(a) - ratio, 0, Math.PI / 2));
  }

  function fastestParabola(run, drop) {
    const time = (k) => parabola(run, drop, k).time();
    let high = 1;
    while (time(2 * high) < time(high)) high *= 2;
    return parabola(run, drop, minimise(time, 0, 2 * high));
  }

  // Searched among the arcs up to a semicircle (alpha <= pi/2).
  function fastestCircle(run, drop) {
    return circle(run, drop, minimise((a) => circle(run, drop, a).time(), 0, Math.PI / 2));
  }

  /**
   * Solves the curves between points a and b, each given as { x, y }.
   *
   * Returns { kind: 'point' } when the points coincide, { kind: 'vertical' } when
   * the curves reduce to a segment, and { kind: 'curves' } otherwise. With
   * options.fastest the result also holds the parabola and the circular arc of
   * shortest descent time, in result.fastest.
   */
  function solve(a, b, options = {}) {
    const startsAtB = b.y > a.y;
    const start = startsAtB ? b : a;
    const end = startsAtB ? a : b;
    const run = Math.abs(end.x - start.x);
    const drop = start.y - end.y;
    const chord = Math.hypot(run, drop);
    const base = { startName: startsAtB ? 'B' : 'A', run, drop, chord };
    if (chord < MIN_CHORD) return { ...base, kind: 'point' };

    const direction = end.x < start.x ? -1 : 1;
    const toWorld = (curve, time, length) => ({
      time,
      length,
      point: (w) => {
        const p = curve.point(w);
        return { x: start.x + direction * p.x, y: start.y + p.y };
      },
    });
    const measured = (curve) => toWorld(curve, curve.time(), curve.length());

    if (run <= VERTICAL_RATIO * drop) {
      const segment = toWorld(
        { point: (w) => ({ x: run * w * w, y: -drop * w * w }) },
        chord * Math.sqrt(2 / (G * drop)),
        chord,
      );
      return {
        ...base,
        kind: 'vertical',
        length: chord,
        curves: { brachistochrone: segment, parabola: segment, circle: segment },
        ...(options.fastest && { fastest: { parabola: segment, circle: segment } }),
      };
    }

    const cycloid = brachistochrone(run, drop);
    const par = parabolaOfLength(run, drop, cycloid.length);
    const arc = circleOfLength(run, drop, cycloid.length);
    const result = {
      ...base,
      kind: 'curves',
      length: cycloid.length,
      kappa: par.kappa,
      alpha: arc.alpha,
      radius: arc.radius,
      curves: {
        brachistochrone: toWorld(cycloid, cycloid.time, cycloid.length),
        parabola: measured(par),
        circle: measured(arc),
      },
    };
    if (options.fastest) {
      const quickPar = fastestParabola(run, drop);
      const quickArc = fastestCircle(run, drop);
      result.fastest = {
        parabola: { ...measured(quickPar), kappa: quickPar.kappa },
        circle: { ...measured(quickArc), alpha: quickArc.alpha },
      };
    }
    return result;
  }

  const api = { G, solve, parabola, circle };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  else root.Curves = api;
})(this);
