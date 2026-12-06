"""Parabola e arco con il tempo di discesa minimo fra gli stessi estremi."""
import math
import unittest
from pathlib import Path

import riferimento as r

RADICE = Path(__file__).resolve().parents[1]
GRIGLIA_PUNTI = 2001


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


def tempo_parabola_integrale(k):
    return r.simpson(lambda f: math.sqrt((1 + k ** 2 * math.cos(f) ** 2) / (r.G * k)), 0, math.pi)


def tempo_cerchio_integrale(a):
    def integrando(f):
        if f < 1e-6 or math.pi - f < 1e-6:
            return a / math.sqrt(a * math.sin(a) / 2)
        beta = -a * math.cos(f)
        return a * math.sin(f) / math.sqrt(math.cos(beta) - math.cos(a))
    return math.sqrt(1 / math.sin(a) / (2 * r.G)) * r.simpson(integrando, 0, math.pi)


class TempoMigliore(unittest.TestCase):
    def test_forma_ellittica_come_integrale(self):
        # Gli integrali ellittici riproducono quelli dei tempi usati altrove.
        t = r.tempi()
        self.assertAlmostEqual(r.tempo_parabola(r.KAPPA), t['parabola'], delta=1e-12)
        self.assertAlmostEqual(r.tempo_cerchio(r.ALFA), t['cerchio'], delta=1e-12)

    def test_forma_ellittica_su_altri_parametri(self):
        for k in (0.3, 1.0, 2.5, 7.0):
            with self.subTest(kappa=k):
                self.assertAlmostEqual(r.tempo_parabola(k), tempo_parabola_integrale(k), delta=1e-9)
        for a in (0.2, 0.7, 1.2, 1.5):
            with self.subTest(alfa=a):
                self.assertAlmostEqual(r.tempo_cerchio(a), tempo_cerchio_integrale(a), delta=1e-9)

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
            punti = [basso + (alto - basso) * i / (GRIGLIA_PUNTI - 1) for i in range(GRIGLIA_PUNTI)]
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

    def test_scala_della_circonferenza(self):
        # Arco con corda d = 2s e raggio R = s / sin(alfa): il tempo vale sqrt(s) volte quello con s = 1.
        s, a = 3.7, r.ALFA_MIN
        raggio = s / math.sin(a)

        def dt(f):
            f = min(max(f, 1e-4), math.pi - 1e-4)
            beta = -a * math.cos(f)
            dislivello = raggio * 2 * math.sin((a + beta) / 2) * math.sin((a - beta) / 2)
            return raggio * a * math.sin(f) / math.sqrt(2 * r.G * dislivello)

        self.assertAlmostEqual(r.simpson(dt, 0, math.pi), math.sqrt(s) * r.tempo_cerchio(a), delta=1e-6)

    def test_ordine_dei_tre_tempi(self):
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

    def righe_della_sezione(self):
        """Righe delle tabelle della sezione 4.4, per etichetta della prima cella."""
        testo = (RADICE / 'README.md').read_text(encoding='utf-8')
        inizio = testo.index('### 4.4.')
        sezione = testo[inizio:testo.index('\n## ', inizio)]
        righe = {}
        for riga in sezione.splitlines():
            if riga.startswith('|'):
                celle = [c.strip() for c in riga.strip('|').split('|')]
                righe[celle[0]] = celle[1:]
        return sezione, righe

    def test_tabella_dei_parametri_nel_readme(self):
        _, righe = self.righe_della_sezione()
        k, a = r.KAPPA_MIN, r.ALFA_MIN
        attesi = {
            'Parabola': (r'\kappa_{\min}', k, r.lunghezza_relativa_parabola(k), r.tempo_parabola(k)),
            'Arco di circonferenza': (r'\alpha_{\min}', a, a / math.sin(a), r.tempo_cerchio(a)),
        }
        for curva, (simbolo, parametro, rapporto, tempo) in attesi.items():
            with self.subTest(curva=curva):
                celle = righe[curva]
                self.assertIn(simbolo, celle[0])
                self.assertIn(f'{parametro:.6f}', celle[0])
                self.assertEqual(celle[1], f'{rapporto:.6f}')
                self.assertEqual(celle[2], f'{tempo:.9f}')

    def test_percentuali_nel_readme(self):
        _, righe = self.righe_della_sezione()
        t = r.tempi()
        lc = 4 / math.pi
        k, a = r.KAPPA_MIN, r.ALFA_MIN
        tp, ta = r.tempo_parabola(k), r.tempo_cerchio(a)
        attese = {
            'Lunghezza in più rispetto alla brachistocrona': (
                (r.lunghezza_relativa_parabola(k) / lc - 1) * 100, (a / math.sin(a) / lc - 1) * 100),
            'Tempo in meno rispetto alla curva di pari lunghezza': (
                (1 - tp / t['parabola']) * 100, (1 - ta / t['cerchio']) * 100),
            'Tempo in più rispetto alla brachistocrona': (
                (tp / t['cicloide'] - 1) * 100, (ta / t['cicloide'] - 1) * 100),
        }
        for etichetta, (parabola, cerchio) in attese.items():
            with self.subTest(riga=etichetta):
                self.assertEqual(righe[etichetta], [f'{parabola:.2f}%', f'{cerchio:.2f}%'])

    def test_intervalli_della_griglia_nel_readme(self):
        sezione, _ = self.righe_della_sezione()
        self.assertIn(f'{GRIGLIA_PUNTI} punti', sezione)
        self.assertIn(r'fra 0.05 e 20', sezione)
        self.assertIn(r'fra 0.02 e $\pi/2$', sezione)


if __name__ == '__main__':
    unittest.main()
