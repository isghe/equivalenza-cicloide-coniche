"""Estremi a quote diverse: le affermazioni della sezione 6 del README.

I controlli numerici verificano i conti. test_testo_della_sezione verifica che nel
README compaiano le formule e le cifre elencate lì: non controlla il resto della
sezione, né la sua resa, né che non vi si aggiunga altro.
"""
import math
import re
import unittest
from pathlib import Path

import riferimento as r


def sviluppo(mu):
    c = r.COEFFICIENTE_QUOTE
    return r.KAPPA - c * mu + 8 * c / (3 * math.sqrt(math.pi)) * mu ** 1.5


def normalizza(testo):
    """Toglie spazi e a capo, salvo lo spazio che separa un comando TeX da una lettera."""
    testo = re.sub(r'(\\[A-Za-z]+)\s+(?=[A-Za-z])', '\\1\0', testo)
    return ''.join(testo.split()).replace('\0', ' ')


def sezione_6():
    """Testo visibile della sezione 6, normalizzato."""
    readme = Path(__file__).resolve().parents[1] / 'README.md'
    testo = re.sub(r'<!--.*?-->', '', readme.read_text(encoding='utf-8'), flags=re.S)
    inizio = testo.index('## 6. ')
    return normalizza(testo[inizio:testo.index('## 7. ', inizio)])


def rapporto_con_la_corda(mu):
    return r.lunghezza_cicloide(mu) / math.hypot(1, mu)


def densita(alfa, gamma, v):
    """La funzione f della sezione 6.6."""
    return alfa * v / math.sqrt(math.sin(alfa) * math.sin(alfa * v * v)
                                * math.sin(gamma + alfa * (1 - v * v)))


def tempo_arco(alfa, mu):
    """Tempo sull'arco di semiangolo alfa, con distanza orizzontale 1 e dislivello mu."""
    gamma = math.atan(mu)

    def integrando(w):
        # v = sin(w) toglie la singolarità all'arrivo quando gli estremi sono alla stessa
        # quota; nei due estremi si valuta poco all'interno.
        w = min(max(w, 1e-6), math.pi / 2 - 1e-6)
        return densita(alfa, gamma, math.sin(w)) * math.cos(w)

    corda = math.hypot(1, mu)
    return math.sqrt(2 * corda / r.G) * r.simpson(integrando, 0, math.pi / 2)


def derivata_logaritmo(alfa, mu, passo=1e-5):
    return (math.log(tempo_arco(alfa + passo, mu))
            - math.log(tempo_arco(alfa - passo, mu))) / (2 * passo)


class ArcoDiTempoMinimo(unittest.TestCase):
    def test_formula_del_tempo(self):
        # Alla stessa quota coincide con la forma ellittica (distanza 1 invece di 2).
        for alfa in (0.3, r.ALFA_MIN, math.pi / 2):
            with self.subTest(alfa=alfa):
                self.assertAlmostEqual(tempo_arco(alfa, 0), r.tempo_cerchio(alfa) / math.sqrt(2),
                                       delta=1e-6)
        # A quote diverse coincide con l'integrale ottenuto dalla sostituzione del pendolo.
        for alfa, mu in ((0.4, 0.5), (1.2, 2.0), (0.9, 0.2)):
            with self.subTest(alfa=alfa, mu=mu):
                gamma = math.atan(mu)
                raggio = math.hypot(1, mu) / (2 * math.sin(alfa))
                m = math.sin((gamma + alfa) / 2)
                fine = math.asin(math.sin((alfa - gamma) / 2) / m)
                atteso = math.sqrt(raggio / r.G) * r.simpson(
                    lambda p: 1 / math.sqrt(1 - (m * math.sin(p)) ** 2), -math.pi / 2, fine)
                self.assertAlmostEqual(tempo_arco(alfa, mu), atteso, delta=1e-8)

    def test_derivate_della_densita(self):
        passo = 1e-4
        for alfa, gamma, v in ((0.2, 0.0, 0.5), (1.0, 0.7, 0.1), (1.5, 1.4, 0.9), (0.6, 0.3, 0.99)):
            with self.subTest(alfa=alfa, gamma=gamma, v=v):
                valore = lambda a: math.log(densita(a, gamma, v))
                resto = gamma + alfa * (1 - v * v)
                prima = (1 / alfa - 0.5 / math.tan(alfa) - v * v / (2 * math.tan(alfa * v * v))
                         - (1 - v * v) / (2 * math.tan(resto)))
                seconda = (-1 / alfa ** 2 + 1 / (2 * math.sin(alfa) ** 2)
                           + v ** 4 / (2 * math.sin(alfa * v * v) ** 2)
                           + (1 - v * v) ** 2 / (2 * math.sin(resto) ** 2))
                self.assertGreater(seconda, 0)
                self.assertAlmostEqual(
                    (valore(alfa + passo) - valore(alfa - passo)) / (2 * passo), prima, delta=1e-6)
                self.assertAlmostEqual(
                    (valore(alfa + passo) - 2 * valore(alfa) + valore(alfa - passo)) / passo ** 2,
                    seconda, delta=1e-5)

    def test_un_solo_minimo_interno(self):
        for mu in (0, 0.01, 0.5, 1, 4, 30):
            with self.subTest(mu=mu):
                # Il logaritmo del tempo è convesso e cresce in pi/2.
                griglia = [math.pi / 2 * i / 100 for i in range(1, 101)]
                valori = [math.log(tempo_arco(a, mu)) for a in griglia]
                for a, b, c in zip(valori, valori[1:], valori[2:]):
                    self.assertGreater(a - 2 * b + c, 0)
                self.assertGreater(derivata_logaritmo(math.pi / 2 - 2e-5, mu), 0)

    def test_inizio_dell_intervallo(self):
        for mu in (0.5, 1, 4):
            with self.subTest(mu=mu):
                self.assertAlmostEqual(derivata_logaritmo(1e-4, mu), -1 / (3 * mu), delta=1e-3)
                corda = math.hypot(1, mu)
                segmento = corda * math.sqrt(2 / (r.G * mu))
                self.assertAlmostEqual(tempo_arco(1e-5, mu), segmento, delta=1e-4)
        self.assertGreater(tempo_arco(1e-4, 0), 10)


class QuoteDiverse(unittest.TestCase):
    def test_quota_uguale(self):
        self.assertAlmostEqual(r.angolo_finale(0), 2 * math.pi, delta=1e-12)
        self.assertAlmostEqual(r.lunghezza_cicloide(0), 4 / math.pi, delta=1e-12)
        self.assertAlmostEqual(r.kappa_quote(0), r.KAPPA, delta=1e-12)

    def test_lunghezze_dai_punti(self):
        for mu in (0.1, 0.7, 3.0):
            with self.subTest(mu=mu):
                t = r.angolo_finale(mu)
                raggio = 1 / (t - math.sin(t))
                self.assertAlmostEqual(raggio * (1 - math.cos(t)), mu, delta=1e-9)
                self.assertAlmostEqual(
                    r.simpson(lambda a: 2 * raggio * math.sin(a / 2), 0, t),
                    r.lunghezza_cicloide(mu), delta=1e-9)
                k = r.kappa_quote(mu)
                self.assertAlmostEqual(
                    r.simpson(lambda u: math.hypot(1, k * u - mu), -1, 1) / 2,
                    r.lunghezza_cicloide(mu), delta=1e-9)

    def test_rapporto_con_la_corda(self):
        # Maggiore di 1 e minore di pi/2, entro le maggiorazioni della sezione 6.3.
        for i in range(-300, 301):
            mu = 10 ** (i / 150)
            with self.subTest(mu=mu):
                mezzo = r.angolo_finale(mu) / 2
                limite = (math.sqrt(2) if mezzo <= math.pi / 2
                          else 2 * (1 - math.cos(mezzo)) / mezzo)
                self.assertGreater(rapporto_con_la_corda(mu), 1)
                self.assertLessEqual(rapporto_con_la_corda(mu), limite)
                self.assertLess(limite, math.pi / 2)
        critico = r.bisezione(lambda t: math.tan(t / 2) - t, 2, 3)
        self.assertEqual(f'{2 * (1 - math.cos(critico)) / critico:.2f}', '1.45')

    def test_sviluppo_vicino_alla_quota_uguale(self):
        for mu in (1e-2, 1e-3, 1e-4):
            with self.subTest(mu=mu):
                lunghezza = 4 / math.pi - mu + 8 / (3 * math.sqrt(math.pi)) * mu ** 1.5
                self.assertLess(abs(r.lunghezza_cicloide(mu) - lunghezza), 2 * mu * mu)
                self.assertLess(abs(r.kappa_quote(mu) - sviluppo(mu)), 6 * mu * mu)
        self.assertEqual(f'{abs(r.kappa_quote(0.01) - sviluppo(0.01)):.4f}', '0.0004')
        self.assertEqual(f'{abs(r.kappa_quote(0.1) - sviluppo(0.1)):.2f}', '0.03')

    def test_limite_verticale(self):
        for mu in (10, 30, 100):
            with self.subTest(mu=mu):
                self.assertLess(abs(rapporto_con_la_corda(mu) - 1 - 1 / (16 * mu * mu)),
                                1 / mu ** 4)
                self.assertLess(abs(r.kappa_quote(mu) / mu - r.LIMITE_VERTICALE), 1 / mu ** 2)

    def test_testo_della_sezione(self):
        # Le cifre sono ricalcolate; le formule sono quelle verificate dagli altri test.
        sbaglio = lambda mu: abs(r.kappa_quote(mu) - sviluppo(mu))
        minimo, dove = min((r.kappa_quote(i / 100), i / 100) for i in range(301))
        critico = r.bisezione(lambda t: math.tan(t / 2) - t, 2, 3)
        formule = [
            r'\frac{1-\cos\theta_B}{\theta_B-\sin\theta_B}=\mu',
            r'y=h-\mu(x-x_0)+\frac{\kappa}{d}(x-x_0)(x-x_0-d),',
            r'F(\kappa,\mu)=\frac12\int_{-1}^1\sqrt{1+(\kappa u-\mu)^2}',
            r'\frac{\alpha}{\sin\alpha}=\frac{L_c}{\overline{AB}}'
            r'=\frac{\lambda(\mu)}{\sqrt{1+\mu^2}}',
            r'$\mu=\varepsilon^2/(4\pi)+O(\varepsilon^4)$',
            r'\lambda(\mu)=\frac4\pi-\mu+\frac{8}{3\sqrt\pi}\mu^{3/2}+O(\mu^2)',
            r'\kappa(\mu)=\kappa_0-C\mu+\frac{8C}{3\sqrt\pi}\mu^{3/2}+O(\mu^2)',
            r'C=\frac{\kappa_0}{\sqrt{1+\kappa_0^2}-4/\pi}\approx'
            + f'{r.COEFFICIENTE_QUOTE:.6f}',
            r'\lim_{\mu\to\infty}\frac{\kappa(\mu)}{\mu}=q',
            r'\frac{\mathrm{artanh}\thinspace q}{q}=\frac98,\qquad q\approx'
            + f'{r.LIMITE_VERTICALE:.6f}',
            r'\frac{L_c}{\overline{AB}}=1+\frac1{16\mu^2}+O(\mu^{-4})',
            r'=1+\frac1{2\mu^2}\left(\frac{\mathrm{artanh}\thinspace k}{k}-1\right)+O(\mu^{-4})',
            f'{2 * (1 - math.cos(critico)) / critico:.2f}',
            r't_a(\alpha)=\sqrt{\frac{2\thinspace\overline{AB}}{g}}\int_0^1f(\alpha,v)\thinspace dv',
            r'f(\alpha,v)=\frac{\alpha v}{\sqrt{\sin\alpha\thinspace\sin(\alpha v^2)\thinspace'
            r'\sin\left(\gamma+\alpha(1-v^2)\right)}}',
            r'\frac{\partial^2\ln f}{\partial\alpha^2}=-\frac1{\alpha^2}+\frac1{2\sin^2\alpha}'
            r'+\frac{v^4}{2\sin^2(\alpha v^2)}'
            r'+\frac{(1-v^2)^2}{2\sin^2\left(\gamma+\alpha(1-v^2)\right)}>0',
            r'\frac{\partial\ln f}{\partial\alpha}=\frac1\alpha-\frac{\cot\alpha}2'
            r'-\frac{v^2\cot(\alpha v^2)}2-\frac{(1-v^2)\cot\left(\gamma+\alpha(1-v^2)\right)}2',
            r'$-1/(3\mu)$',
        ]
        # Cifre legate al valore a cui si riferiscono, con poche parole libere in mezzo.
        accoppiate = [
            (f'{sbaglio(0.01):.4f}', r'$\mu=0.01$'),
            (f'{sbaglio(0.1):.2f}', r'$\mu=0.1$'),
            (f'{minimo:.2f}', f'{dove:.1f}'),
            ('1/16', '$k=q$'),
        ]
        testo = sezione_6()
        for formula in formule:
            with self.subTest(formula=formula):
                self.assertIn(normalizza(formula), testo)
        for primo, secondo in accoppiate:
            with self.subTest(primo=primo, secondo=secondo):
                self.assertRegex(testo, re.escape(normalizza(primo)) + '.{0,30}?'
                                 + re.escape(normalizza(secondo)))

    def test_non_monotonia(self):
        valori = [(r.kappa_quote(i / 100), i / 100) for i in range(301)]
        minimo, dove = min(valori)
        self.assertEqual(f'{minimo:.2f}', '0.93')
        self.assertEqual(f'{dove:.1f}', '0.7')
        indice = valori.index((minimo, dove))
        self.assertTrue(all(a[0] > b[0] for a, b in zip(valori[:indice], valori[1:indice + 1])))
        self.assertTrue(all(a[0] < b[0] for a, b in zip(valori[indice:], valori[indice + 1:])))


if __name__ == '__main__':
    unittest.main()
