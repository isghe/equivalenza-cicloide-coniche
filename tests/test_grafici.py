"""I grafici salvati coincidono con quelli prodotti dal generatore."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import genera_grafici as g


class Grafici(unittest.TestCase):
    def test_file_aggiornati(self):
        prodotti = dict(g.grafici(g.data_series(), g.data_series(g.K_MIN, g.ALPHA_MIN)))
        self.assertEqual(sorted(prodotti), sorted(p.name for p in g.CARTELLA.glob('*.svg')))
        for nome, testo in prodotti.items():
            salvato = (g.CARTELLA / nome).read_bytes().replace(b'\r\n', b'\n')
            with self.subTest(grafico=nome):
                self.assertTrue(salvato == testo.encode('utf-8'),
                                f'{nome} non coincide: eseguire il generatore')


if __name__ == '__main__':
    unittest.main()
