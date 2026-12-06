"""Parabola e arco con il tempo di discesa minimo fra gli stessi estremi."""
import math
import unittest
from pathlib import Path

import riferimento as r

RADICE = Path(__file__).resolve().parents[1]


def minimo_per_sezione_aurea(funzione, basso, alto):
    """Minimo di una funzione con un solo minimo, senza usare derivate."""
    s = (math.sqrt(5) - 1) / 2
    for _ in range(200):
        c, d = alto - s * (alto - basso), basso + s * (alto - basso)
        if funzione(c) < funzione(d):
            alto = d
        else:
            basso = c
    return (basso + alto) / 2


class TempoMigliore(unittest.TestCase):
    def test_forma_ellittica_come_integrale(self):
        # Gli integrali ellittici riproducono quelli dei tempi usati altrove.
        t = r.tempi()
        self.assertAlmostEqual(r.tempo_parabola(r.KAPPA), t['parabola'], delta=1e-12)
        self.assertAlmostEqual(r.tempo_cerchio(r.ALFA), t['cerchio'], delta=1e-12)

    def test_integrali_ellittici_noti(self):
        self.assertAlmostEqual(r.ellittico_k(0.5), 1.8540746773013719, delta=1e-14)
        self.assertAlmostEqual(r.ellittico_e(0.5), 1.3506438810476755, delta=1e-14)

    def test_minimo_senza_derivate(self):
        # La sezione aurea sul tempo trova gli stessi parametri della derivata.
        k = minimo_per_sezione_aurea(r.tempo_parabola, 0.5, 4)
        a = minimo_per_sezione_aurea(r.tempo_cerchio, 0.3, 1.5)
        self.assertAlmostEqual(k, r.KAPPA_MIN, delta=1e-6)
        self.assertAlmostEqual(a, r.ALFA_MIN, delta=1e-6)

    def test_un_solo_minimo_su_una_griglia(self):
        for tempo, minimo, basso, alto in ((r.tempo_parabola, r.KAPPA_MIN, 0.05, 20),
                                          (r.tempo_cerchio, r.ALFA_MIN, 0.02, math.pi / 2)):
            punti = [basso + (alto - basso) * i / 2000 for i in range(2001)]
            valori = [tempo(p) for p in punti]
            with self.subTest(minimo=minimo):
                for p, v, q, w in zip(punti, valori, punti[1:], valori[1:]):
                    if q <= minimo:
                        self.assertGreater(v, w)
                    elif p >= minimo:
                        self.assertLess(v, w)
                self.assertLess(tempo(minimo), min(valori))

    def test_scala_con_la_corda(self):
        # Parabola con corda d = 2s: il tempo, dalla definizione, vale sqrt(s) volte quello con s = 1.
        s, k = 3.7, r.KAPPA_MIN

        def dt(f):
            f = min(max(f, 1e-4), math.pi - 1e-4)
            x = -s * math.cos(f)
            quota = k * (x * x - s * s) / (2 * s)
            pendenza = k * x / s
            return math.sqrt(1 + pendenza ** 2) * s * math.sin(f) / math.sqrt(-2 * r.G * quota)

        self.assertAlmostEqual(r.simpson(dt, 0, math.pi), math.sqrt(s) * r.tempo_parabola(k), delta=1e-6)

    def test_nessuna_curva_batte_la_brachistocrona(self):
        t = r.tempi()
        self.assertLess(t['cicloide'], r.tempo_cerchio(r.ALFA_MIN))
        self.assertLess(r.tempo_cerchio(r.ALFA_MIN), r.tempo_parabola(r.KAPPA_MIN))

    def test_le_curve_veloci_sono_piu_lunghe_ma_poco_piu_veloci(self):
        t = r.tempi()
        lc = 4 / math.pi
        self.assertGreater(r.lunghezza_relativa_parabola(r.KAPPA_MIN), lc)
        self.assertGreater(r.ALFA_MIN / math.sin(r.ALFA_MIN), lc)
        self.assertLess(r.tempo_parabola(r.KAPPA_MIN), t['parabola'])
        self.assertLess(r.tempo_cerchio(r.ALFA_MIN), t['cerchio'])
        # Le curve di tempo minimo appartengono alle famiglie di lunghezza diversa.
        self.assertGreater(r.KAPPA_MIN, r.KAPPA)
        self.assertGreater(r.ALFA_MIN, r.ALFA)

    def test_percentuali_nel_readme(self):
        testo = (RADICE / 'README.md').read_text(encoding='utf-8')
        t = r.tempi()
        lc = 4 / math.pi
        tp, ta = r.tempo_parabola(r.KAPPA_MIN), r.tempo_cerchio(r.ALFA_MIN)
        percentuali = [
            (r.lunghezza_relativa_parabola(r.KAPPA_MIN) / lc - 1) * 100,
            (r.ALFA_MIN / math.sin(r.ALFA_MIN) / lc - 1) * 100,
            (1 - tp / t['parabola']) * 100,
            (1 - ta / t['cerchio']) * 100,
            (tp / t['cicloide'] - 1) * 100,
            (ta / t['cicloide'] - 1) * 100,
        ]
        for valore in percentuali:
            with self.subTest(valore=valore):
                self.assertIn(f'{valore:.2f}%', testo)


if __name__ == '__main__':
    unittest.main()
