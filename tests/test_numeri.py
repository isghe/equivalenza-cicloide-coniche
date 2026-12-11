"""I numeri scritti nei documenti coincidono con quelli ricalcolati."""
import math
import re
import sys
import unittest
from decimal import ROUND_DOWN, ROUND_HALF_EVEN, Decimal, localcontext
from pathlib import Path

import riferimento as r

RADICE = Path(__file__).resolve().parents[1]

sys.path.insert(0, str(RADICE / 'scripts'))
import genera_grafici as g


def pubblicati(nome):
    """Tutti i numeri con almeno cinque decimali, nell'ordine del testo."""
    testo = (RADICE / nome).read_text(encoding='utf-8')
    return re.findall(r'-?\d+\.\d{5,}', testo)


def kappa_decimale():
    """Metodo delle secanti, con pi dalla formula di Eulero."""
    def arcotangente_inverso(n):
        potenza = somma = Decimal(1) / n
        k = 1
        while abs(potenza) > Decimal(10) ** -85:
            potenza *= -Decimal(1) / (n * n)
            k += 2
            somma += potenza / k
        return somma

    pi = 4 * (arcotangente_inverso(2) + arcotangente_inverso(3))

    def scarto(k):
        radice = (1 + k * k).sqrt()
        return radice + (k + radice).ln() / k - 8 / pi

    a, b = Decimal('1.4'), Decimal('1.45')
    fa, fb = scarto(a), scarto(b)
    while abs(b - a) > Decimal(10) ** -75 and fa != fb:
        a, b, fa = b, b - fb * (b - a) / (fb - fa), fb
        fb = scarto(b)
    return b


class NumeriPubblicati(unittest.TestCase):
    def confronta(self, nome, attesi):
        trovati = pubblicati(nome)
        self.assertEqual(len(trovati), len(attesi), f'{nome}: {trovati}')
        for posizione, (scritto, valore) in enumerate(zip(trovati, attesi), 1):
            decimali = len(scritto.split('.')[1])
            with self.subTest(documento=nome, posizione=posizione, scritto=scritto):
                if valore is None:
                    continue  # kappa: controllata a parte, cifra per cifra
                if decimali <= 12:
                    self.assertEqual(scritto, f'{valore:.{decimali}f}')
                else:
                    # Oltre la dodicesima cifra decide la precisione di macchina.
                    self.assertLessEqual(abs(float(scritto) - valore), 2e-15)

    def test_kappa_tutte_le_cifre(self):
        scritto = pubblicati('README.md')[0]
        with localcontext() as contesto:
            contesto.prec = 90
            atteso = kappa_decimale()
            cifre = Decimal(1).scaleb(-len(scritto.split('.')[1]))
            ammessi = {str(atteso.quantize(cifre, rounding=modo))
                       for modo in (ROUND_DOWN, ROUND_HALF_EVEN)}
        self.assertIn(scritto, ammessi)

    def test_kappa_del_generatore(self):
        with localcontext() as contesto:
            contesto.prec = 90
            # Il generatore tronca a 59 decimali.
            atteso = kappa_decimale().quantize(Decimal(1).scaleb(-59), rounding=ROUND_DOWN)
        self.assertEqual(g.KAPPA_CIFRE, str(atteso))

    def test_g_dichiarato(self):
        testo = (RADICE / 'README.md').read_text(encoding='utf-8')
        self.assertEqual(re.findall(r'g=(\d+(?:\.\d+)?)', testo), [str(r.G)])

    def test_readme(self):
        t = r.tempi()
        profondita = -r.KAPPA / 2
        self.confronta('README.md', [
            None, r.ALFA, r.KAPPA / 2, profondita, r.RAGGIO,
            r.RAGGIO * math.cos(r.ALFA), r.RAGGIO * (math.cos(r.ALFA) - 1), r.LUNGHEZZA,
            t['cicloide'], t['cerchio'], t['parabola'],
            r.KAPPA_MIN, r.lunghezza_relativa_parabola(r.KAPPA_MIN), r.tempo_parabola(r.KAPPA_MIN),
            r.ALFA_MIN, r.ALFA_MIN / math.sin(r.ALFA_MIN), r.tempo_cerchio(r.ALFA_MIN),
            r.COEFFICIENTE_QUOTE, r.LIMITE_VERTICALE])

    def valori_telemetria(self):
        g, k = r.G, r.KAPPA
        basso = {'cicloide': math.pi, 'parabola': 0.0, 'cerchio': 0.0}
        nel_punto_basso = {c: r.grandezze(c, p) for c, p in basso.items()}
        ordine = ('cicloide', 'parabola', 'cerchio')
        velocita = [nel_punto_basso[c]['v'] for c in ordine]
        tangenziale = [g * k / math.sqrt(1 + k * k), g * math.sin(r.ALFA)]
        normale = [nel_punto_basso[c]['an'] for c in ('parabola', 'cerchio')]
        scalare = [nel_punto_basso[c]['js'] for c in ordine]
        vettoriale = [nel_punto_basso[c]['jt'] for c in ordine]
        # Sulla cicloide i massimi di j_n e q_n sono limiti alla cuspide.
        jn = [g * math.sqrt(math.pi * g), r.massimo('parabola', 'jn'), r.massimo('cerchio', 'jn')]
        qn = [jn[0] / 2, r.massimo('parabola', 'qn'), r.massimo('cerchio', 'qn')]
        return velocita + tangenziale + normale + scalare + vettoriale + jn + qn

    def test_telemetrie(self):
        t = r.tempi()
        attesi = [t['cicloide'], t['cerchio'], t['parabola']] + self.valori_telemetria()
        for nome in ('telemetria-tempo.md', 'telemetria-spazio.md'):
            self.confronta(nome, attesi)


if __name__ == '__main__':
    unittest.main()
