"""Rapporti di lunghezza diversi da quello della brachistocrona."""
import math
import unittest

import riferimento as r


def f(k, n=2000):
    """Integrale di sqrt(1 + k^2 u^2) fra 0 e 1, con la regola di Simpson."""
    h = 1 / n
    somma = 1 + math.sqrt(1 + k * k)
    somma += sum((4 if i % 2 else 2) * math.sqrt(1 + (k * i * h) ** 2) for i in range(1, n))
    return somma * h / 3


P = math.sqrt(2) + math.log(1 + math.sqrt(2))


class Famiglie(unittest.TestCase):
    def test_estremo_e_monotonia(self):
        self.assertEqual(f(0), 1)
        valori = [f(k / 10) for k in range(0, 101)]
        self.assertTrue(all(a < b for a, b in zip(valori, valori[1:])))

    def test_rapporti_di_riferimento(self):
        self.assertAlmostEqual(f(1), P / 2, delta=1e-12)

    def test_rapporto_circolare_crescente(self):
        angoli = [i * math.pi / 200 for i in range(1, 101)]
        rapporti = [x / math.sin(x) for x in angoli]
        self.assertTrue(all(a < b for a, b in zip(rapporti, rapporti[1:])))
        self.assertAlmostEqual(rapporti[0], 1, delta=1e-4)
        self.assertAlmostEqual(rapporti[-1], math.pi / 2, delta=1e-12)

    def test_caso_della_brachistocrona(self):
        self.assertAlmostEqual(f(r.KAPPA), 4 / math.pi, delta=1e-12)
        self.assertTrue(P / 2 < 4 / math.pi < math.pi / 2)
        self.assertGreater(r.KAPPA, 1)
        self.assertLess(r.ALFA, math.pi / 2)


if __name__ == '__main__':
    unittest.main()
