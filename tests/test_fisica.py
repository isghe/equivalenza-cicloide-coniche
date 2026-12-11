"""Le leggi del generatore concordano con quelle ricavate dalla geometria."""
import math
import sys
import unittest
from pathlib import Path

import riferimento as r

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import genera_grafici as g

NOMI = ('v', 'at', 'an', 'js', 'jt', 'jn', 'qn')
# Indice nel generatore, curva di riferimento, parametro geometrico da phi.
CASI = [(0, 'cicloide', lambda f: 2 * f),
        (1, 'parabola', lambda f: -math.cos(f)),
        (2, 'cerchio', lambda f: -r.ALFA * math.cos(f))]


class LeggiFisiche(unittest.TestCase):
    def test_costanti(self):
        self.assertAlmostEqual(g.K, r.KAPPA, delta=1e-14)
        self.assertAlmostEqual(g.ALPHA, r.ALFA, delta=1e-14)
        self.assertEqual(g.G, r.G)

    def test_bisezione_rifiuta_i_casi_non_validi(self):
        self.assertAlmostEqual(g._zero_crescente(lambda x: x - 1, 0, 3), 1, delta=1e-15)
        casi = [('zero oltre l’intervallo', lambda x: x - 5),
                ('zero prima dell’intervallo', lambda x: x + 5),
                ('segni invertiti', lambda x: 1 - x),
                ('valore non finito', lambda x: math.nan if 0 < x < 3 else x - 1)]
        for nome, funzione in casi:
            with self.subTest(caso=nome), self.assertRaises(AssertionError):
                g._zero_crescente(funzione, 0, 3)

    def test_lunghezza_comune(self):
        for _, curva, _ in CASI:
            punto, a, b = r.CURVE[curva]
            passo = (b - a) / 20000
            punti = [punto(a + i * passo)[0] for i in range(20001)]
            lunghezza = sum(math.dist(p, q) for p, q in zip(punti, punti[1:]))
            with self.subTest(curva=curva):
                self.assertAlmostEqual(lunghezza, r.LUNGHEZZA, delta=1e-7)

    def test_leggi(self):
        for indice, curva, parametro in CASI:
            for passo in range(2, 29):
                phi = math.pi * passo / 30
                attesi = r.grandezze(curva, parametro(phi))
                calcolati = dict(zip(NOMI, g.values(indice, phi)[1:]))
                for nome in NOMI:
                    with self.subTest(curva=curva, grandezza=nome, phi=round(phi, 3)):
                        self.assertAlmostEqual(
                            calcolati[nome], attesi[nome],
                            delta=1e-9 * max(1, abs(attesi[nome])))

    def test_tempi_e_percorso_intermedi(self):
        for (indice, curva, _), righe in zip(CASI, g.data_series()):
            attesi = r.campioni(curva)
            self.assertEqual(len(righe), len(attesi))
            for passo, ((tempo, valori), (t, s, _)) in enumerate(zip(righe, attesi)):
                with self.subTest(curva=curva, passo=passo):
                    self.assertAlmostEqual(tempo, t, delta=1e-7)
                    self.assertAlmostEqual(valori[0], s, delta=1e-7)

    def test_tempi_di_arrivo(self):
        attesi = r.tempi()
        for (indice, curva, _), righe in zip(CASI, g.data_series()):
            with self.subTest(curva=curva):
                self.assertAlmostEqual(righe[-1][0], attesi[curva], delta=1e-9)


if __name__ == '__main__':
    unittest.main()
