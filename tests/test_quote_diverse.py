"""Estremi a quote diverse: le affermazioni della sezione 6 del README.

I controlli numerici verificano i conti; test_testo_della_sezione verifica che nel
README siano scritte le stesse formule e le stesse cifre.
"""
import math
import re
import unittest
from pathlib import Path

import riferimento as r


def sviluppo(mu):
    c = r.COEFFICIENTE_QUOTE
    return r.KAPPA - c * mu + 8 * c / (3 * math.sqrt(math.pi)) * mu ** 1.5


def sezione_6():
    """Testo visibile della sezione 6, senza spazi né a capo."""
    readme = Path(__file__).resolve().parents[1] / 'README.md'
    testo = re.sub(r'<!--.*?-->', '', readme.read_text(encoding='utf-8'), flags=re.S)
    inizio = testo.index('## 6. ')
    return ''.join(testo[inizio:testo.index('## 7. ', inizio)].split())


def rapporto_con_la_corda(mu):
    return r.lunghezza_cicloide(mu) / math.hypot(1, mu)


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
        attesi = [
            r'\frac{1-\cos\theta_B}{\theta_B-\sin\theta_B}=\mu',
            r'F(\kappa,\mu)=\frac12\int_{-1}^1\sqrt{1+(\kappau-\mu)^2}',
            r'\lambda(\mu)=\frac4\pi-\mu+\frac{8}{3\sqrt\pi}\mu^{3/2}+O(\mu^2)',
            r'\kappa(\mu)=\kappa_0-C\mu+\frac{8C}{3\sqrt\pi}\mu^{3/2}+O(\mu^2)',
            r'C=\frac{\kappa_0}{\sqrt{1+\kappa_0^2}-4/\pi}\approx'
            + f'{r.COEFFICIENTE_QUOTE:.6f}',
            r'Ilterminein$\mu^{3/2}$',
            f'circa{sbaglio(0.01):.4f}per' + r'$\mu=0.01$' + f'ecirca{sbaglio(0.1):.2f}per'
            + r'$\mu=0.1$',
            f'valecirca{2 * (1 - math.cos(critico)) / critico:.2f}.',
            r'\frac{\mathrm{artanh}\thinspaceq}{q}=\frac98,\qquadq\approx'
            + f'{r.LIMITE_VERTICALE:.6f}',
            r'\frac{L_c}{\overline{AB}}=1+\frac1{16\mu^2}+O(\mu^{-4})',
            r'=1+\frac1{2\mu^2}\left(\frac{\mathrm{artanh}\thinspacek}{k}-1\right)+O(\mu^{-4})',
            'vale$1/16$per$k=q$',
            f'circa{minimo:.2f},per' + r'$\mu$' + f'vicinoa{dove:.1f},',
        ]
        testo = sezione_6()
        for frammento in attesi:
            with self.subTest(frammento=frammento):
                self.assertIn(frammento, testo)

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
