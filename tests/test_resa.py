"""Costrutti delle formule che GitHub non rende come sono scritti."""
import re
import unittest
from pathlib import Path

RADICE = Path(__file__).resolve().parents[1]
DOCUMENTI = ('README.md', 'telemetria-tempo.md', 'telemetria-spazio.md',
             'telemetria-tempo-minimo.md', 'telemetria-catenaria.md',
             'telemetria-x.md')


class Resa(unittest.TestCase):
    def test_nessun_costrutto_vietato(self):
        for nome in DOCUMENTI:
            testo = (RADICE / nome).read_text(encoding='utf-8')
            with self.subTest(documento=nome):
                # La macro è rifiutata e la formula resta testo grezzo.
                self.assertNotIn(r'\operatorname', testo)
                # La barra inversa davanti a un segno viene tolta dal Markdown.
                self.assertEqual(re.findall(r'\\[!-/:-@\[-`{-~]', testo), [])


if __name__ == '__main__':
    unittest.main()
