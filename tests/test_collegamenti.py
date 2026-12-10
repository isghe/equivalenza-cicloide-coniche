"""Collegamenti, immagini e ancore dei documenti."""
import re
import unittest
from pathlib import Path

RADICE = Path(__file__).resolve().parents[1]
DOCUMENTI = ('README.md', 'telemetria-tempo.md', 'telemetria-spazio.md',
             'telemetria-tempo-minimo.md', 'telemetria-catenaria.md',
             'telemetria-x.md')


def ancora(titolo):
    """Ancora di GitHub per i titoli di questi documenti.

    Non interpreta la formattazione dentro il titolo (corsivo, codice) e non assegna i
    suffissi ai titoli ripetuti: per questo i titoli devono avere ancore diverse.
    """
    return ''.join(c for c in titolo.lower() if c.isalnum() or c in ' -_').replace(' ', '-')


def contenuto(nome):
    return (RADICE / nome).read_text(encoding='utf-8')


def visibile(testo):
    """Il testo senza commenti HTML e blocchi di codice: lì i titoli non sono titoli."""
    testo = re.sub(r'<!--.*?-->', '', testo, flags=re.S)
    return re.sub(r'^ {0,3}(```|~~~).*?^ {0,3}\1[^\n]*$', '', testo, flags=re.S | re.M)


def titoli(testo, livelli='1,6'):
    """(livello, titolo) di ogni titolo visibile, nell'ordine del documento."""
    return [(len(segni), titolo)
            for segni, titolo in re.findall(r'^(#{%s}) (.+)$' % livelli, visibile(testo), re.M)]


def collegamenti(testo):
    """Destinazioni in linea, anche fra parentesi angolari, e per riferimento."""
    in_linea = re.findall(r'\]\(\s*(<[^>\n]*>|[^)\s]+)', testo)
    per_riferimento = re.findall(r'^ {0,3}\[[^\]^]+\]:\s*(<[^>\n]*>|\S+)', testo, re.M)
    return [d.strip('<>') for d in in_linea + per_riferimento]


class Collegamenti(unittest.TestCase):
    def test_destinazioni(self):
        for nome in DOCUMENTI:
            testo = contenuto(nome)
            ancore = {ancora(t) for _, t in titoli(testo)}
            for destinazione in collegamenti(testo):
                with self.subTest(documento=nome, destinazione=destinazione):
                    self.assertNotIn('\\', destinazione)
                    if destinazione.startswith('#'):
                        self.assertIn(destinazione[1:], ancore)
                    elif not destinazione.startswith(('http:', 'https:')):
                        self.assertTrue((RADICE / destinazione).is_file())

    def test_ancore_uniche(self):
        # GitHub numera i titoli ripetuti: qui si evita il caso, che `ancora` non gestisce.
        for nome in DOCUMENTI:
            ancore = [ancora(t) for _, t in titoli(contenuto(nome))]
            with self.subTest(documento=nome):
                self.assertEqual(len(ancore), len(set(ancore)))

    def test_indice_del_readme(self):
        # L'indice elenca, nell'ordine e al livello giusto, tutte le sezioni e le sottosezioni.
        testo = visibile(contenuto('README.md'))
        attesi = [(livello, t, ancora(t)) for livello, t in titoli(testo, '2,3')]
        # Un solo indice, che precede subito il secondo titolo di livello 2.
        self.assertEqual(len(re.findall(r'^\*\*Indice\*\*$', testo, re.M)), 1)
        inizio = testo.index('**Indice**')
        fine = testo.index('\n## ', inizio)
        self.assertEqual(testo[fine + 1:].splitlines()[0], '## ' + [t for l, t in titoli(testo, '2,2')][1])
        # Ogni riga del blocco è una voce con rientro di zero o due spazi: nient'altro.
        voce = re.compile(r'(  )?- \[([^\]]+)\]\(#([^)]+)\)')
        trovate = []
        for riga in testo[inizio:fine].splitlines()[1:]:
            if riga.strip():
                corrispondenza = voce.fullmatch(riga)
                self.assertIsNotNone(corrispondenza, f'riga non valida nell\'indice: {riga!r}')
                rientro, titolo, destinazione = corrispondenza.groups()
                trovate.append((3 if rientro else 2, titolo, destinazione))
        self.assertEqual(trovate, attesi)

    def test_ogni_grafico_e_citato(self):
        citati = {d for nome in DOCUMENTI for d in collegamenti(contenuto(nome))}
        for grafico in (RADICE / 'grafici-coerenti').glob('*.svg'):
            with self.subTest(grafico=grafico.name):
                self.assertIn('grafici-coerenti/' + grafico.name, citati)


if __name__ == '__main__':
    unittest.main()
