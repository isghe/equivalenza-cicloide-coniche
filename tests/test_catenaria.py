"""La catenaria con la lunghezza della brachistocrona: le affermazioni della sezione 7 del README.

I valori di riferimento sono ricalcolati qui, con la sola libreria standard, senza le formule
di docs/curves.js: la scala della catenaria dalla condizione di lunghezza, l'ascissa del punto
più basso dal passaggio per gli estremi e il tempo da un integrale con un'altra sostituzione.
Le curve di docs/curves.js si leggono con Node.js; senza, quei controlli si saltano.
test_testo_della_sezione verifica soltanto che nel README compaiano le formule e le cifre
elencate lì, non il resto della sezione né la sua resa.
"""
import math
import re
import unittest
from pathlib import Path

import riferimento as r
from test_site import GENERAL, LEVEL, NODE, solve

RADICE = Path(__file__).resolve().parents[1]
PASSI = 200000


def scala(corsa, dislivello, lunghezza):
    """Scala a della catenaria: la lunghezza vale sqrt(dislivello^2 + (2a sinh(corsa/2a))^2)."""
    return r.bisezione(
        lambda a: lunghezza ** 2 - dislivello ** 2 - (2 * a * math.sinh(corsa / (2 * a))) ** 2,
        corsa / 50, 1000 * corsa)


def ascissa_minimo(corsa, dislivello, a):
    """Ascissa del punto più basso, con y(0) = 0 e y(corsa) = -dislivello."""
    def scarto(x0):
        return -(a * (math.cosh((corsa - x0) / a) - math.cosh(x0 / a)) + dislivello)
    return r.bisezione(scarto, 0, corsa + 50 * a)


def quota(x, a, x0):
    return a * (math.cosh((x - x0) / a) - math.cosh(x0 / a))


def tempo(corsa, dislivello, a, x0):
    """Integrale di ds / sqrt(2 g h), con la regola del punto medio.

    Con x = corsa v^2 si toglie la singolarità alla partenza; a quota uguale anche quella
    all'arrivo, con x = corsa sin^2(f). Il punto medio non valuta mai gli estremi.
    """
    livello = dislivello == 0
    somma = 0.0
    for i in range(PASSI):
        u = (i + 0.5) / PASSI
        if livello:
            f = u * math.pi / 2
            x, dx = corsa * math.sin(f) ** 2, corsa * math.sin(2 * f) * math.pi / 2
        else:
            x, dx = corsa * u * u, 2 * corsa * u
        somma += dx * math.cosh((x - x0) / a) / math.sqrt(-2 * r.G * quota(x, a, x0))
    return somma / PASSI


def descrizione(a, b):
    """Corsa, dislivello e direzione, con il punto di partenza più in alto."""
    partenza, arrivo = (b, a) if b[1] > a[1] else (a, b)
    return (partenza, abs(arrivo[0] - partenza[0]), partenza[1] - arrivo[1],
            -1 if arrivo[0] < partenza[0] else 1)


@unittest.skipUnless(NODE, 'Node.js is not installed')
class Catenaria(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.casi = LEVEL + GENERAL
        cls.risultati = solve(cls.casi)

    def test_valori_a_quota_uguale(self):
        # Con d = 2: a sinh(1/a) = 4/pi, cioè sinh(s)/s = 4/pi con s = d/(2a).
        s = r.bisezione(lambda t: math.sinh(t) / t - 4 / math.pi, 0.1, 3)
        a = 1 / s
        x0 = ascissa_minimo(2, 0, a)
        self.assertAlmostEqual(x0, 1, delta=1e-12)
        valore = tempo(2, 0, a, x0)
        for (p, q), risultato in zip(self.casi[:3], self.risultati[:3]):
            d = q[0] - p[0]
            with self.subTest(a=p, b=q):
                self.assertAlmostEqual(risultato['catenaryScale'], a * d / 2, delta=1e-9 * d)
                self.assertAlmostEqual(risultato['curves']['catenary']['time'],
                                       valore * math.sqrt(d / 2), delta=1e-7 * math.sqrt(d))
        self.assertAlmostEqual(a / 2, 0.4056, delta=5e-5)
        self.assertAlmostEqual(s, 1.2328, delta=5e-5)
        self.assertAlmostEqual(valore, 1.1635, delta=5e-5)
        # Freccia in unità di d, e confronti percentuali con i tempi della sezione 4.3.
        self.assertAlmostEqual((math.cosh(s) - 1) / (2 * s), 0.3493, delta=5e-5)
        tempi = r.tempi()
        for chiave, percentuale in (('cicloide', 2.80), ('cerchio', 1.86), ('parabola', -0.79)):
            with self.subTest(confronto=chiave):
                self.assertAlmostEqual((valore / tempi[chiave] - 1) * 100, percentuale, delta=5e-3)

    def test_ordine_dei_tempi_a_quota_uguale(self):
        tempi = self.risultati[0]['curves']
        ordine = [tempi[n]['time'] for n in ('brachistochrone', 'circle', 'catenary', 'parabola')]
        self.assertEqual(ordine, sorted(ordine))

    def test_forma(self):
        # I punti disegnati stanno sulla catenaria che passa per gli estremi e ha la
        # lunghezza della brachistocrona, trovata qui con un altro procedimento.
        for (p, q), risultato in zip(self.casi, self.risultati):
            partenza, corsa, dislivello, verso = descrizione(p, q)
            a = scala(corsa, dislivello, risultato['length'])
            x0 = ascissa_minimo(corsa, dislivello, a)
            with self.subTest(a=p, b=q):
                self.assertAlmostEqual(risultato['catenaryScale'], a, delta=1e-9 * (1 + a))
                for x, y in risultato['curves']['catenary']['points'][::200]:
                    locale = verso * (x - partenza[0])
                    self.assertAlmostEqual(y - partenza[1], quota(locale, a, x0), delta=1e-9)
                # Il punto più basso della catenaria intera sta sotto l'arrivo.
                self.assertLessEqual(quota(x0, a, x0), -dislivello + 1e-12)
                # Le due formule della sezione 7.2: l'equazione di s e l'ascissa del vertice.
                s = corsa / (2 * a)
                lunghezza, mu = risultato['length'] / corsa, dislivello / corsa
                self.assertAlmostEqual(math.sinh(s) / s, math.sqrt(lunghezza ** 2 - mu ** 2),
                                       delta=1e-9)
                self.assertAlmostEqual(x0, corsa / 2 + a * math.asinh(mu * s / math.sinh(s)),
                                       delta=1e-9 * (1 + corsa))

    def test_tempo_da_integrale_indipendente(self):
        # Le corde quasi orizzontali, ma non del tutto, si escludono: all'arrivo l'integrando ha
        # un picco stretto e la regola del punto medio perde cifre.
        for (p, q), risultato in zip(self.casi, self.risultati):
            _, corsa, dislivello, _ = descrizione(p, q)
            if dislivello == 0 or dislivello > 0.2 * corsa:
                a = scala(corsa, dislivello, risultato['length'])
                valore = tempo(corsa, dislivello, a, ascissa_minimo(corsa, dislivello, a))
                with self.subTest(a=p, b=q):
                    self.assertAlmostEqual(risultato['curves']['catenary']['time'] / valore,
                                           1, delta=1e-7)

    def test_esistenza_e_unicita_della_scala(self):
        # sinh(s)/s cresce strettamente da 1 a infinito: ogni lunghezza maggiore della corda
        # dà una sola scala. Controllo su una griglia fitta.
        valori = [math.sinh(s) / s for s in (0.01 * k for k in range(1, 1000))]
        self.assertTrue(all(a < b for a, b in zip(valori, valori[1:])))
        self.assertAlmostEqual(valori[0], 1, delta=2e-5)
        # La lunghezza della brachistocrona supera sempre la corda.
        for risultato in self.risultati:
            self.assertGreater(risultato['length'], risultato['chord'])

    def test_testo_della_sezione(self):
        testo = re.sub(r'<!--.*?-->', '', (RADICE / 'README.md').read_text(encoding='utf-8'),
                       flags=re.S)
        inizio = testo.index('## 7. ')
        sezione = ''.join(testo[inizio:testo.index('## 8. ', inizio)].split())
        for atteso in (r'\frac{\sinh s}s=\frac4\pi',
                       r'\frac{\sinh s}s=\sqrt{\lambda(\mu)^2-\mu^2}',
                       r'L_k^2=(\mu d)^2+\left(2a\sinh\frac d{2a}\right)^2',
                       r'\xi=\frac d2+a\thinspace\mathrm{arsinh}\frac{\mu s}{\sinh s}',
                       '0.4056', '1.2328', '0.3493', '1.1635', '2.80%', '1.86%', '0.79%',
                       r'\kappa/4\approx0.3551\thinspace d', r'0.0079\thinspace d',
                       r'0.12\thinspace d'):
            with self.subTest(atteso=atteso):
                self.assertIn(''.join(atteso.split()), sezione)


class CatenariaEParabola(unittest.TestCase):
    """Estremi alla stessa quota, in unità di d: la distanza fra catenaria e parabola."""

    def test_distanza_massima(self):
        s = r.bisezione(lambda t: math.sinh(t) / t - 4 / math.pi, 0.1, 3)
        a = 1 / (2 * s)
        parabola = lambda u: r.KAPPA * u * (u - 1)
        catenaria = lambda u: a * math.cosh((u - 0.5) / a) - a * math.cosh(0.5 / a)
        passi = 100000
        distanze = [abs(parabola(i / passi) - catenaria(i / passi)) for i in range(passi // 2 + 1)]
        massima = max(distanze)
        posizione = distanze.index(massima) / passi
        self.assertAlmostEqual(-parabola(0.5), 0.3551, delta=5e-5)
        self.assertAlmostEqual(-catenaria(0.5), 0.3493, delta=5e-5)
        self.assertAlmostEqual(massima, 0.0079, delta=5e-5)
        self.assertAlmostEqual(posizione, 0.12, delta=5e-3)
        # Al centro la distanza è minore del massimo.
        self.assertLess(distanze[-1], massima)


if __name__ == '__main__':
    unittest.main()
