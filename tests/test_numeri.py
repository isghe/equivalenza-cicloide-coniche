"""I numeri scritti nei documenti coincidono con quelli ricalcolati."""
import math
import re
import unittest
from pathlib import Path

import riferimento as r

RADICE = Path(__file__).resolve().parents[1]


def pubblicati(nome):
    """Tutti i numeri con almeno cinque decimali, nell'ordine del testo."""
    testo = (RADICE / nome).read_text(encoding='utf-8')
    return re.findall(r'-?\d+\.\d{5,}', testo)


class NumeriPubblicati(unittest.TestCase):
    def confronta(self, nome, attesi):
        trovati = pubblicati(nome)
        self.assertEqual(len(trovati), len(attesi), f'{nome}: {trovati}')
        for posizione, (scritto, valore) in enumerate(zip(trovati, attesi), 1):
            decimali = len(scritto.split('.')[1])
            # Un'unità sull'ultima cifra, fino alla precisione dei numeri macchina.
            tolleranza = 10 ** -min(decimali, 14)
            if decimali <= 5:
                # I massimi cercati numericamente hanno un errore relativo.
                tolleranza += 2e-7 * abs(valore)
            with self.subTest(documento=nome, posizione=posizione, scritto=scritto):
                self.assertLessEqual(abs(float(scritto) - valore), tolleranza)

    def test_readme(self):
        t = r.tempi()
        profondita = -r.KAPPA / 2
        self.confronta('README.md', [
            r.KAPPA, r.ALFA, r.KAPPA / 2, profondita, r.RAGGIO,
            r.RAGGIO * math.cos(r.ALFA), r.RAGGIO * (math.cos(r.ALFA) - 1), r.LUNGHEZZA,
            t['cicloide'], t['cerchio'], t['parabola']])

    def valori_telemetria(self):
        g, k = r.G, r.KAPPA
        basso = {'cicloide': math.pi, 'parabola': 0.0, 'cerchio': 0.0}
        nel_punto_basso = {c: r.grandezze(c, p) for c, p in basso.items()}
        ordine = ('cicloide', 'cerchio', 'parabola')
        velocita = [nel_punto_basso[c]['v'] for c in ordine]
        tangenziale = [g * math.sin(r.ALFA), g * k / math.sqrt(1 + k * k)]
        normale = [nel_punto_basso[c]['an'] for c in ('cerchio', 'parabola')]
        scalare = [nel_punto_basso[c]['js'] for c in ordine]
        vettoriale = [nel_punto_basso[c]['jt'] for c in ordine]
        # Sulla cicloide i massimi di j_n e q_n sono limiti alla cuspide.
        jn = [g * math.sqrt(math.pi * g), r.massimo('cerchio', 'jn'), r.massimo('parabola', 'jn')]
        qn = [jn[0] / 2, r.massimo('cerchio', 'qn'), r.massimo('parabola', 'qn')]
        return velocita + tangenziale + normale + scalare + vettoriale + jn + qn

    def test_telemetrie(self):
        t = r.tempi()
        attesi = [t['cicloide'], t['cerchio'], t['parabola']] + self.valori_telemetria()
        for nome in ('telemetria-tempo.md', 'telemetria-spazio.md'):
            self.confronta(nome, attesi)


if __name__ == '__main__':
    unittest.main()
