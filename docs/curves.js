/* Brachistochrone, parabola, lower circular arc and catenary between two points:
 * the parabola, the arc and the catenary with the length of the brachistochrone
 * and, on request, those with the shortest descent time in their own family.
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
  // Below this horizontal/drop ratio the curves cannot be told apart from
  // the vertical segment, and solving for them loses precision.
  const VERTICAL_RATIO = 1e-3;
  const MIN_CHORD = 1e-9;

  /** Zero of an increasing function between low and high. */
  function bisect(f, low, high) {
    for (let i = 0; i < 100; i++) {
      const mid = (low + high) / 2;
      if (mid <= low || mid >= high) break;
      if (f(mid) < 0) low = mid;
      else high = mid;
    }
    return (low + high) / 2;
  }

  /** Calls visit(x, weight) at every node of Simpson's rule on [a, b]. */
  function eachNode(a, b, n, visit) {
    const h = (b - a) / n;
    for (let i = 0; i <= n; i++) {
      visit(a + i * h, ((i === 0 || i === n ? 1 : i % 2 ? 4 : 2) * h) / 3);
    }
  }

  function simpson(f, a, b, n = 400) {
    let sum = 0;
    eachNode(a, b, n, (x, weight) => { sum += weight * f(x); });
    return sum;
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

  // sinh(z) / z for z >= 0.
  function sinhc(z) {
    return z < 1e-4 ? 1 + (z * z) / 6 : Math.sinh(z) / z;
  }

  // d ln(sinhc(z)) / dz = coth(z) - 1 / z for z >= 0, by series where the
  // subtraction would cancel.
  function sinhcLogSlope(z) {
    if (z < 0.1) return (z / 3) * (1 - ((z * z) / 15) * (1 - (2 * z * z) / 21));
    return 1 / Math.tanh(z) - 1 / z;
  }

  // Integrand of the time of the catenary, with q = x0 / a (see catenary()).
  function catenaryIntegrand(q, psi) {
    const lower = q * Math.sin(psi / 2) ** 2;
    const upper = q * Math.cos(psi / 2) ** 2;
    return Math.cosh(q * Math.cos(psi)) / Math.sqrt(sinhc(lower) * sinhc(upper));
  }

  // Catenary through the origin and (run, -drop), with scale a (the radius of
  // curvature at its lowest point):
  // y = -2a sinh(x / 2a) sinh((2 x0 - x) / 2a),
  // where x0 > 0 is the abscissa of the lowest point. It lies under the chord.
  function catenary(run, drop, a) {
    const half = run / (2 * a);
    const x0 = run / 2 + a * Math.asinh(drop / (2 * a * Math.sinh(half)));
    const psiEnd = 2 * Math.asin(Math.min(1, Math.sqrt(run / (2 * x0))));
    const q = x0 / a;

    // x = 2 x0 sin^2(psi / 2) removes the singularities of the time integral, at
    // the start and, for level endpoints, at the arrival.
    return {
      scale: a,
      length: () => Math.hypot(drop, 2 * a * Math.sinh(half)),
      time: () => Math.sqrt(a / G) * simpson((psi) => catenaryIntegrand(q, psi), 0, psiEnd),
      point: (w) => {
        const psi = w * psiEnd;
        const lower = q * Math.sin(psi / 2) ** 2;
        const upper = q * Math.cos(psi / 2) ** 2;
        return {
          x: 2 * x0 * Math.sin(psi / 2) ** 2,
          y: -2 * a * Math.sinh(lower) * Math.sinh(upper),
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

  // Length of the catenary: sqrt(drop^2 + (2a sinh(run / 2a))^2). With
  // s = run / 2a, sinh(s) / s grows strictly from 1 to infinity, so for any length
  // above the chord there is exactly one s. The excess over the chord is
  // computed as a product, to keep its digits when the chord is nearly vertical.
  function catenaryOfLength(run, drop, length) {
    const chord = Math.hypot(run, drop);
    const ratio = Math.sqrt(1 + ((length - chord) * (length + chord)) / (run * run));
    let high = 1;
    while (sinhc(high) < ratio) high *= 2;
    const half = bisect((s) => sinhc(s) - ratio, 0, high);
    return catenary(run, drop, run / (2 * half));
  }

  // The fastest curve of each family is found as a zero of the derivative of the
  // logarithm of its descent time, which is negative below the minimum and
  // positive above it. Comparing times instead would lose digits of the
  // parameter where the minimum is very flat, as for steep chords. Only the
  // ratio mu = drop / run matters.

  // Time of the parabola: kappa^-1/2 times the integral of
  // sqrt(1 + ((kappa + mu) cos psi)^2) from 0 to 2 atan(sqrt(kappa / mu)).
  function parabolaTimeSlope(mu, kappa) {
    const q = kappa + mu;
    const end = 2 * Math.atan2(Math.sqrt(kappa), Math.sqrt(mu));
    let integral = 0;
    let derivative = (Math.sqrt(1 + (kappa - mu) ** 2) * Math.sqrt(mu / kappa)) / q;
    // The flatness of steep minima calls for more intervals than elsewhere.
    eachNode(0, end, mu > 10 ? 2000 : 400, (psi, weight) => {
      const c = q * Math.cos(psi);
      const speed = Math.sqrt(1 + c * c);
      integral += weight * speed;
      derivative += (weight * c * c) / (q * speed);
    });
    return derivative / integral - 0.5 / kappa;
  }

  // Time of the arc: sqrt(radius) times the integral of 1 / sqrt(1 - (m sin psi)^2)
  // from -pi/2 to the end value of psi, with the notation of circle().
  function circleTimeSlope(mu, alpha) {
    const gamma = Math.atan(mu);
    const m = Math.sin((gamma + alpha) / 2);
    const end = Math.atan2(Math.sin((alpha - gamma) / 2), Math.sqrt(Math.sin(alpha) * Math.sin(gamma)));
    let integral = 0;
    let inside = 0;
    eachNode(-Math.PI / 2, end, 400, (psi, weight) => {
      const s = Math.sin(psi);
      const squared = 1 - m * m * s * s;
      const root = Math.sqrt(squared);
      integral += weight / root;
      inside += (weight * s * s) / (squared * root);
    });
    const derivative = ((m * Math.cos((gamma + alpha) / 2)) / 2) * inside
      + Math.sqrt(Math.sin(gamma) / Math.sin(alpha)) / (2 * m * Math.cos((alpha - gamma) / 2));
    return derivative / integral - 0.5 / Math.tan(alpha);
  }

  // Time of the catenary: s^-1/2 times the integral of catenaryIntegrand(q, psi)
  // from 0 to the end value of psi, where s = run / 2a,
  // q = s + asinh(mu s / sinh s) and sin^2(end / 2) = s / q.
  function catenaryTimeSlope(mu, s) {
    const k = mu / sinhc(s);
    const rise = Math.asinh(k); // q - s
    const riseSlope = (-k * sinhcLogSlope(s)) / Math.hypot(1, k);
    const q = s + rise;
    const end = 2 * Math.atan2(Math.sqrt(s), Math.sqrt(rise));
    let integral = 0;
    let derivative = 0;
    eachNode(0, end, mu > 10 ? 2000 : 400, (psi, weight) => {
      const sin2 = Math.sin(psi / 2) ** 2;
      const cos2 = Math.cos(psi / 2) ** 2;
      const value = weight * catenaryIntegrand(q, psi);
      const logSlope = Math.cos(psi) * Math.tanh(q * Math.cos(psi))
        - (sin2 * sinhcLogSlope(q * sin2) + cos2 * sinhcLogSlope(q * cos2)) / 2;
      integral += value;
      derivative += value * logSlope * (1 + riseSlope);
    });
    // The end of the interval moves with s, except for level endpoints.
    if (mu > 0) {
      derivative += (catenaryIntegrand(q, end) * (rise - s * riseSlope)) / (q * Math.sqrt(s * rise));
    }
    return derivative / integral - 0.5 / s;
  }

  function fastestParabola(run, drop) {
    const slope = (k) => parabolaTimeSlope(drop / run, k);
    let high = 1;
    while (slope(high) < 0) high *= 2;
    return parabola(run, drop, bisect(slope, 0, high));
  }

  // Searched among the arcs up to a semicircle (alpha <= pi/2), where exactly one
  // arc is the fastest: the logarithm of the time is strictly convex in alpha.
  function fastestCircle(run, drop) {
    return circle(run, drop, bisect((a) => circleTimeSlope(drop / run, a), 0, Math.PI / 2));
  }

  function fastestCatenary(run, drop) {
    const slope = (s) => catenaryTimeSlope(drop / run, s);
    let high = 1;
    while (slope(high) < 0) high *= 2;
    return catenary(run, drop, run / (2 * bisect(slope, 0, high)));
  }

  /**
   * Solves the curves between points a and b, each given as { x, y }.
   *
   * Returns { kind: 'point' } when the points coincide, { kind: 'vertical' } when
   * the curves reduce to a segment, and { kind: 'curves' } otherwise. With
   * options.fastest the result also holds the parabola, the circular arc and the
   * catenary of shortest descent time, in result.fastest.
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
        curves: { brachistochrone: segment, parabola: segment, circle: segment, catenary: segment },
        ...(options.fastest
          && { fastest: { parabola: segment, circle: segment, catenary: segment } }),
      };
    }

    const cycloid = brachistochrone(run, drop);
    const par = parabolaOfLength(run, drop, cycloid.length);
    const arc = circleOfLength(run, drop, cycloid.length);
    const chain = catenaryOfLength(run, drop, cycloid.length);
    const result = {
      ...base,
      kind: 'curves',
      length: cycloid.length,
      kappa: par.kappa,
      alpha: arc.alpha,
      radius: arc.radius,
      catenaryScale: chain.scale,
      curves: {
        brachistochrone: toWorld(cycloid, cycloid.time, cycloid.length),
        parabola: measured(par),
        circle: measured(arc),
        catenary: measured(chain),
      },
    };
    if (options.fastest) {
      const quickPar = fastestParabola(run, drop);
      const quickArc = fastestCircle(run, drop);
      const quickChain = fastestCatenary(run, drop);
      result.fastest = {
        parabola: { ...measured(quickPar), kappa: quickPar.kappa },
        circle: { ...measured(quickArc), alpha: quickArc.alpha },
        catenary: { ...measured(quickChain), scale: quickChain.scale },
      };
    }
    return result;
  }

  const api = { G, solve, parabola, circle, catenary };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  else root.Curves = api;
})(this);
