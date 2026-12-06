"""Collegamenti, immagini e ancore dei documenti."""
import re
import unittest
from pathlib import Path

RADICE = Path(__file__).resolve().parents[1]
DOCUMENTI = ('README.md', 'telemetria-tempo.md', 'telemetria-spazio.md')


def ancora(titolo):
    return ''.join(c for c in titolo.lower() if c.isalnum() or c in ' -_').replace(' ', '-')


def contenuto(nome):
    return (RADICE / nome).read_text(encoding='utf-8')


def collegamenti(testo):
    """Destinazioni in linea, anche fra parentesi angolari, e per riferimento."""
    in_linea = re.findall(r'\]\(\s*(<[^>\n]*>|[^)\s]+)', testo)
    per_riferimento = re.findall(r'^ {0,3}\[[^\]^]+\]:\s*(<[^>\n]*>|\S+)', testo, re.M)
    return [d.strip('<>') for d in in_linea + per_riferimento]


class Collegamenti(unittest.TestCase):
    def test_destinazioni(self):
        for nome in DOCUMENTI:
            testo = contenuto(nome)
            ancore = {ancora(t) for t in re.findall(r'^#{1,6} (.+)$', testo, re.M)}
            for destinazione in collegamenti(testo):
                with self.subTest(documento=nome, destinazione=destinazione):
                    self.assertNotIn('\\', destinazione)
                    if destinazione.startswith('#'):
                        self.assertIn(destinazione[1:], ancore)
                    elif not destinazione.startswith(('http:', 'https:')):
                        self.assertTrue((RADICE / destinazione).is_file())

    def test_indice_del_readme(self):
        # L'indice elenca, nell'ordine e al livello giusto, tutte le sezioni e le sottosezioni.
        testo = contenuto('README.md')
        attesi = [(len(livello), titolo, ancora(titolo))
                  for livello, titolo in re.findall(r'^(#{2,3}) (.+)$', testo, re.M)]
        inizio = testo.index('**Indice**')
        fine = testo.index('\n## ', inizio)
        trovate = [(3 if rientro else 2, titolo, destinazione)
                   for rientro, titolo, destinazione in
                   re.findall(r'^( *)- \[([^\]]+)\]\(#([^)]+)\)$', testo[inizio:fine], re.M)]
        self.assertEqual(trovate, attesi)

    def test_ogni_grafico_e_citato(self):
        citati = {d for nome in DOCUMENTI for d in collegamenti(contenuto(nome))}
        for grafico in (RADICE / 'grafici-coerenti').glob('*.svg'):
            with self.subTest(grafico=grafico.name):
                self.assertIn('grafici-coerenti/' + grafico.name, citati)


if __name__ == '__main__':
    unittest.main()
