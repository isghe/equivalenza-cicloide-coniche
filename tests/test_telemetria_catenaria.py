"""Telemetria della catenaria: leggi, lunghezze, tempo minimo, grafici e numeri dei documenti.

I riferimenti vengono dalla sola geometria e dalla conservazione dell'energia
(riferimento.py e riferimento_catenaria.py): il documento telemetria-catenaria.md, la sezione
7.4 del README e il generatore dei grafici si confrontano con quelli. Il tempo di discesa si
ricontrolla anche con l'integrale in coordinate cartesiane di test_catenaria.py.
"""
import functools
import math
import re
import sys
import unittest
from pathlib import Path

import riferimento as r
import riferimento_catenaria as c
from test_catenaria import ascissa_minimo, tempo as tempo_cartesiano
from test_disegni import NOMI as GRANDEZZE
from test_disegni import (CARTELLA, asse, colori_dei_tracciati, distanza_cicloide, etichette, leggi,
                          tracciati, voci_di_legenda)
from test_telemetria_tempo_minimo import Formula, confronta, numeri, righe_di_tabella

RADICE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RADICE / 'scripts'))
import genera_grafici as g

DOCUMENTO = 'telemetria-catenaria.md'
NOMI = ('v', 'at', 'an', 'js', 'jt', 'jn', 'qn')
CURVE = (('catenaria', c.B_CAT), ('catenaria-minima', c.B_MIN))
COLORI = {'cicloide': '#1f77b4', 'catenaria': '#9467bd', 'catenaria-minima': '#d62728'}
LEGENDA = {'cicloide': 'Brachistocrona', 'catenaria': 'Catenaria',
           'catenaria-minima': 'Catenaria di tempo minimo'}
PREFISSO = 'catenaria-'


@functools.lru_cache(maxsize=None)
def serie_del_generatore():
    """Le tre serie del generatore (brachistocrona e le due catenarie), calcolate una volta sola."""
    return g.data_series_catenaria()


def testo():
    return (RADICE / DOCUMENTO).read_text(encoding='utf-8')


def sezione(titolo):
    """Testo di una sezione di livello 3, dal titolo al titolo successivo."""
    corpo = testo()
    inizio = corpo.index(f'### {titolo}')
    seguente = re.search(r'^#{1,3} ', corpo[inizio + 4:], re.M)
    return corpo[inizio:inizio + 4 + seguente.start()] if seguente else corpo[inizio:]


# --- Valutatore delle formule delle tabelle: aggiunge le funzioni iperboliche ---------------

class FormulaIperbolica(Formula):
    FUNZIONI = {'\\cosh': math.cosh, '\\sinh': math.sinh, '\\tanh': math.tanh}

    def atomo(self, senza_potenza=False):
        if self.guarda() in self.FUNZIONI:
            return self.FUNZIONI[self.prendi()](self.argomento())
        return super().atomo(senza_potenza)


def valuta(cella, variabili):
    interno = re.fullmatch(r'\$(.+)\$', cella)
    assert interno, cella
    return FormulaIperbolica(interno.group(1), variabili).valore


def formule_delle_tabelle(titolo):
    """Per ogni riga: (formula della catenaria, sezione citata)."""
    righe = righe_di_tabella(sezione(titolo))
    assert len(righe) == len(NOMI), titolo
    assert all(len(riga) == 3 for riga in righe)
    return [(riga[1], riga[2]) for riga in righe]


class Parametri(unittest.TestCase):
    def test_costanti_del_generatore(self):
        self.assertAlmostEqual(g.B_CAT, c.B_CAT, delta=1e-12)
        self.assertAlmostEqual(g.B_MIN, c.B_MIN, delta=1e-10)

    def test_lunghezza_della_catenaria_di_pari_lunghezza(self):
        self.assertAlmostEqual(c.lunghezza(c.B_CAT), r.LUNGHEZZA, delta=1e-12)
        self.assertAlmostEqual(c.B_CAT, 1.2328, delta=5e-5)


class TempoMinimo(unittest.TestCase):
    def test_tempo_in_coordinate_cartesiane(self):
        # Un'altra sostituzione e un altro integrale: il punto medio in x = 2 sin^2(f).
        for b in (c.B_CAT, c.B_MIN):
            a = 1 / b
            with self.subTest(b=b):
                self.assertAlmostEqual(c.tempo(b), tempo_cartesiano(2, 0, a, ascissa_minimo(2, 0, a)),
                                       delta=1e-8)

    def test_derivata_nulla_con_il_tempo_cartesiano(self):
        def logaritmo(b):
            a = 1 / b
            return math.log(tempo_cartesiano(2, 0, a, ascissa_minimo(2, 0, a)))

        h = 2e-3
        derivata = (logaritmo(c.B_MIN + h) - logaritmo(c.B_MIN - h)) / (2 * h)
        self.assertLess(abs(derivata), 1e-5)
        for scarto in (-0.01, 0.01):
            self.assertLess(c.tempo(c.B_MIN), c.tempo(c.B_MIN + scarto))

    def test_un_solo_cambio_di_segno_sulla_griglia(self):
        # La griglia della sezione 7.4 del README: 2001 punti in progressione geometrica.
        punti = [0.05 * (40 / 0.05) ** (i / 2000) for i in range(2001)]
        positivi = [c.derivata_log_tempo(s, n=200) > 0 for s in punti]
        cambi = sum(1 for p, q in zip(positivi, positivi[1:]) if p != q)
        self.assertEqual(len(punti), 2001)
        self.assertEqual(cambi, 1)
        self.assertFalse(positivi[0])
        self.assertTrue(positivi[-1])

    def test_il_minimo_e_piu_lungo_e_piu_veloce(self):
        lunghezza_minima = c.lunghezza(c.B_MIN)
        self.assertGreater(lunghezza_minima, r.LUNGHEZZA)
        self.assertLess(c.tempo(c.B_MIN), c.tempo(c.B_CAT))
        self.assertGreater(c.tempo(c.B_MIN), r.tempi()['cicloide'])


class LeggiNelGeneratore(unittest.TestCase):
    def test_lunghezze(self):
        for curva, b in CURVE:
            punto, a, z = r.CURVE[curva]
            passo = (z - a) / 20000
            punti = [punto(a + i * passo)[0] for i in range(20001)]
            lunghezza = sum(math.dist(p, q) for p, q in zip(punti, punti[1:]))
            with self.subTest(curva=curva):
                self.assertAlmostEqual(lunghezza, c.lunghezza(b), delta=1e-7)

    def test_leggi(self):
        for curva, b in CURVE:
            for passo in range(2, 29):
                phi = math.pi * passo / 30
                attesi = r.grandezze(curva, -math.cos(phi))
                calcolati = dict(zip(NOMI, g.catenaria_valori(phi, b)[1:]))
                for nome in NOMI:
                    with self.subTest(curva=curva, grandezza=nome, phi=round(phi, 3)):
                        self.assertAlmostEqual(calcolati[nome], attesi[nome],
                                               delta=1e-9 * max(1, abs(attesi[nome])))

    def test_tempi_e_percorso_intermedi(self):
        serie = serie_del_generatore()
        confronti = [('cicloide', serie[0], r.campioni('cicloide'))]
        confronti += [(curva, righe, c.campioni(curva)) for (curva, _), righe in zip(CURVE, serie[1:])]
        for curva, righe, attesi in confronti:
            self.assertEqual(len(righe), len(attesi))
            for passo, ((tempo, valori), (t, s, _)) in enumerate(zip(righe, attesi)):
                with self.subTest(curva=curva, passo=passo):
                    self.assertAlmostEqual(tempo, t, delta=1e-7)
                    self.assertAlmostEqual(valori[0], s, delta=1e-7)

    def test_spazio_percorso_in_forma_chiusa(self):
        # s = a [sinh(x/a) + sinh b] e, invertendo, x = a arsinh(s/a - sinh b).
        for curva, b in CURVE:
            a = 1 / b
            for _, s, x in c.campioni(curva)[::40]:
                with self.subTest(curva=curva, x=round(x, 3)):
                    self.assertAlmostEqual(s, a * (math.sinh(x / a) + math.sinh(b)), delta=1e-7)
                    self.assertAlmostEqual(a * math.asinh(s / a - math.sinh(b)), x, delta=1e-7)

    def test_tempi_di_arrivo(self):
        serie = serie_del_generatore()
        attesi = {'cicloide': r.tempi()['cicloide'], 'catenaria': c.tempo(c.B_CAT),
                  'catenaria-minima': c.tempo(c.B_MIN)}
        for curva, righe in zip(('cicloide', 'catenaria', 'catenaria-minima'), serie):
            with self.subTest(curva=curva):
                self.assertAlmostEqual(righe[-1][0], attesi[curva], delta=1e-9)
        # L'ordine di arrivo dichiarato nella sezione 7.4 del README.
        t_arco_minimo, t_parabola_minima = r.tempo_cerchio(r.ALFA_MIN), r.tempo_parabola(r.KAPPA_MIN)
        self.assertLess(attesi['cicloide'], t_arco_minimo)
        self.assertLess(t_arco_minimo, attesi['catenaria-minima'])
        self.assertLess(attesi['catenaria-minima'], t_parabola_minima)
        self.assertLess(attesi['catenaria-minima'], attesi['catenaria'])

    def test_lunghezze_finali_del_percorso(self):
        serie = serie_del_generatore()
        self.assertAlmostEqual(serie[0][-1][1][0], r.LUNGHEZZA, delta=1e-12)
        self.assertAlmostEqual(serie[1][-1][1][0], r.LUNGHEZZA, delta=1e-12)
        self.assertAlmostEqual(serie[2][-1][1][0], c.lunghezza(c.B_MIN), delta=1e-10)


class LeggiNelDocumento(unittest.TestCase):
    """Le formule scritte nelle tabelle, valutate, coincidono con i riferimenti."""

    def test_leggi_nel_tempo(self):
        formule = formule_delle_tabelle('12.2.')
        for curva, b in CURVE:
            for phi in (0.6, 1.4, 2.0, 2.7):
                attese = r.grandezze(curva, -math.cos(phi))
                ambiente = {'a': 1 / b, 'b': b, 'g': r.G, 'phi': phi, 'C': math.cosh(b * math.cos(phi))}
                ambiente['v'] = valuta(formule[0][0], ambiente)
                for nome, (cella, _) in zip(NOMI, formule):
                    with self.subTest(curva=curva, grandezza=nome, phi=phi):
                        self.assertAlmostEqual(valuta(cella, ambiente), attese[nome],
                                               delta=1e-9 * max(1, abs(attese[nome])))

    def test_leggi_nello_spazio(self):
        formule = formule_delle_tabelle('12.3.')
        for curva, b in CURVE:
            for x in (-0.8, -0.3, 0.2, 0.7):
                attese = r.grandezze(curva, x)
                sigma = math.sinh(b * x)
                ambiente = {'a': 1 / b, 'b': b, 'g': r.G, 'C': math.sqrt(1 + sigma ** 2),
                            '\\sigma': sigma}
                ambiente['v'] = valuta(formule[0][0], ambiente)
                for nome, (cella, _) in zip(NOMI, formule):
                    with self.subTest(curva=curva, grandezza=nome, x=x):
                        self.assertAlmostEqual(valuta(cella, ambiente), attese[nome],
                                               delta=1e-9 * max(1, abs(attese[nome])))

    def test_sezioni_citate_esistono(self):
        titoli = {}
        for nome in ('telemetria-tempo.md', 'telemetria-spazio.md'):
            corpo = (RADICE / nome).read_text(encoding='utf-8')
            titoli[nome] = set(re.findall(r'^#{3,6} (\d+(?:\.\d+)+)\.', corpo, re.M))
        for titolo, nome in (('12.2.', 'telemetria-tempo.md'), ('12.3.', 'telemetria-spazio.md')):
            for _, citata in formule_delle_tabelle(titolo):
                with self.subTest(sezione=citata):
                    self.assertIn(citata, titoli[nome])


def estremi(curva):
    """v, at, an, js, jt, jn, qn estremi di una curva, dal riferimento."""
    basso = r.grandezze(curva, 0.0)
    _, a, _ = r.CURVE[curva]
    # at massimo in A: sulla curva è la proiezione della gravità sulla tangente iniziale.
    pendenza = r.CURVE[curva][0](a)[1]
    at = r.G * abs(pendenza[1]) / math.hypot(*pendenza)
    return [basso['v'], at, basso['an'], basso['js'], basso['jt'],
            r.massimo(curva, 'jn'), r.massimo(curva, 'qn')]


class Valori(unittest.TestCase):
    def test_forme_chiuse(self):
        for curva, b in CURVE:
            a, g_ = 1 / b, r.G
            v = math.sqrt(2 * g_ * a * (math.cosh(b) - 1))
            attesi = [v, g_ * math.tanh(b), 2 * g_ * (math.cosh(b) - 1), -g_ * v / a,
                      -g_ * v / a - v ** 3 / a ** 2]
            for nome, atteso, trovato in zip(NOMI, attesi, estremi(curva)):
                with self.subTest(curva=curva, grandezza=nome):
                    self.assertAlmostEqual(trovato, atteso, delta=1e-9 * max(1, abs(atteso)))

    def test_estremi_dove_dichiarato(self):
        # v e an massimi, js e jt minimi nel punto più basso; at massima in A.
        for curva, _ in CURVE:
            passi = 2000
            ascisse = [-1 + 2 * i / passi for i in range(1, passi)]
            valori = [r.grandezze(curva, x) for x in ascisse]
            centro = passi // 2 - 1
            with self.subTest(curva=curva):
                for nome, scelta in (('v', max), ('an', max), ('js', min), ('jt', min)):
                    migliore = scelta(range(len(valori)), key=lambda i: valori[i][nome])
                    self.assertEqual(migliore, centro, nome)
                self.assertEqual(max(range(len(valori)), key=lambda i: valori[i]['at']), 0)

    def test_confronti_dichiarati_nel_documento(self):
        parabola, pari, minima = estremi('parabola'), estremi('catenaria'), estremi('catenaria-minima')
        for indice, nome in enumerate(NOMI):
            with self.subTest(grandezza=nome):
                # Rispetto alla parabola: moduli minori, tranne l'accelerazione tangenziale.
                if nome == 'at':
                    self.assertGreater(pari[indice], parabola[indice])
                else:
                    self.assertLess(abs(pari[indice]), abs(parabola[indice]))
                # La catenaria di tempo minimo ha moduli maggiori in tutte le grandezze.
                self.assertGreater(abs(minima[indice]), abs(pari[indice]))

    def test_massimi_di_jn_e_qn_sono_interni(self):
        for curva, _ in CURVE:
            _, a, z = r.CURVE[curva]
            passi = 2000
            parametri = [a + (z - a) * i / passi for i in range(10, passi - 9)]
            for nome in ('jn', 'qn'):
                valori = [r.grandezze(curva, p)[nome] for p in parametri]
                migliore = max(range(len(valori)), key=valori.__getitem__)
                with self.subTest(curva=curva, grandezza=nome):
                    self.assertGreater(valori[migliore], valori[0])
                    self.assertLess(parametri[migliore], 0)
                    self.assertGreater(parametri[migliore], a)


class NumeriDelDocumento(unittest.TestCase):
    def test_tabella_dei_parametri(self):
        attesi = [r.LUNGHEZZA, r.tempi()['cicloide'],
                  c.B_CAT, 1 / c.B_CAT, c.lunghezza(c.B_CAT), c.tempo(c.B_CAT),
                  c.B_MIN, 1 / c.B_MIN, c.lunghezza(c.B_MIN), c.tempo(c.B_MIN)]
        confronta(self, numeri(sezione('12.1.')), attesi)

    def test_percentuali_del_documento(self):
        parte = ''.join(sezione('12.1.').split())
        for valore in (c.lunghezza(c.B_MIN) / r.LUNGHEZZA - 1, 1 - c.tempo(c.B_MIN) / c.tempo(c.B_CAT)):
            self.assertIn(f'{100 * valore:.2f}%', parte)

    def test_tabella_dei_valori(self):
        brachistocrona = r.grandezze('cicloide', math.pi)
        cuspide = r.G * math.sqrt(math.pi * r.G)
        b = [brachistocrona['v'], None, None, brachistocrona['js'], brachistocrona['jt'],
             cuspide, cuspide / 2]
        parabola, pari, minima = estremi('parabola'), estremi('catenaria'), estremi('catenaria-minima')
        attesi = []
        for i in range(7):
            if b[i] is not None:
                attesi.append(b[i])
            attesi += [parabola[i], pari[i], minima[i]]
        confronta(self, numeri(sezione('12.4.')), attesi)

    def test_righe_della_tabella_nell_ordine(self):
        etichette_attese = [riga[0] for riga in righe_di_tabella(sezione('12.4.'))]
        self.assertEqual(etichette_attese, [
            'Velocità massima (m/s)', 'Accelerazione tangenziale massima (m/s²)',
            'Accelerazione normale massima (m/s²)', 'Strappo scalare minimo (m/s³)',
            'Strappo tangenziale minimo (m/s³)', 'Strappo normale massimo (m/s³)',
            'Derivata di $a_n$ massima (m/s³)'])

    def test_nessun_altro_numero_nel_documento(self):
        # Tutti i numeri con almeno cinque decimali stanno nelle due tabelle verificate sopra.
        self.assertEqual(numeri(testo()), numeri(sezione('12.1.')) + numeri(sezione('12.4.')))

    def test_g_non_e_ripetuto(self):
        # Il valore di g è dichiarato solo nel README.
        self.assertEqual(re.findall(r'g\s*=\s*\d', testo()), [])
        self.assertNotIn('9.81', testo())
        self.assertNotIn('9,81', testo())


class SezioneDelReadme(unittest.TestCase):
    def sezione_7_4(self):
        corpo = (RADICE / 'README.md').read_text(encoding='utf-8')
        inizio = corpo.index('### 7.4. ')
        return corpo[inizio:corpo.index('\n## 8. ', inizio)]

    def test_numeri_della_sezione(self):
        parte = ''.join(self.sezione_7_4().split())
        attesi = [f'{c.B_CAT:.4f}', f'{4 / math.pi:.4f}', f'{c.tempo(c.B_CAT):.4f}',
                  f'{c.B_MIN:.4f}', f'{c.lunghezza(c.B_MIN) / 2:.4f}', f'{c.tempo(c.B_MIN):.4f}',
                  f'{1 / c.B_MIN:.4f}',
                  f'{100 * (c.lunghezza(c.B_MIN) / r.LUNGHEZZA - 1):.2f}%',
                  f'{100 * (1 - c.tempo(c.B_MIN) / c.tempo(c.B_CAT)):.2f}%',
                  f'{100 * (c.tempo(c.B_MIN) / r.tempi()["cicloide"] - 1):.2f}%']
        for atteso in attesi:
            with self.subTest(atteso=atteso):
                self.assertIn(atteso, parte)

    def test_affermazioni_sulla_griglia(self):
        # Il test sulla griglia è in TempoMinimo: qui il testo dice gli stessi numeri.
        parte = ''.join(self.sezione_7_4().split())
        for atteso in ('Su2001punti', 'fra0.05e40', 'cambiasegnounasolavolta',
                       'unicitànonèdimostrata'):
            with self.subTest(atteso=atteso):
                self.assertIn(atteso, parte)

    def test_nessun_numero_con_cinque_decimali(self):
        # I numeri con cinque decimali o più del README sono elencati in test_numeri.py.
        self.assertEqual(numeri(self.sezione_7_4()), [])

    def test_rimando_alla_telemetria(self):
        corpo = (RADICE / 'README.md').read_text(encoding='utf-8')
        self.assertGreaterEqual(corpo.count('](telemetria-catenaria.md)'), 2)


# --- Grafici ----------------------------------------------------------------------------------

class Grafici(unittest.TestCase):
    def test_geometria(self):
        svg = leggi(PREFISSO + 'geometria.svg')
        cerchi = [(float(x), float(y)) for x, y in
                  re.findall(r'<circle cx="([\d.]+)" cy="([\d.]+)"', svg)]
        (ax, ay), (bx, by) = cerchi
        self.assertEqual(ay, by)
        scala = (bx - ax) / 2
        centro = (ax + bx) / 2

        def fisico(p):
            return (p[0] - centro) / scala, (ay - p[1]) / scala

        # Stessa scala sui due assi: le tacche coincidono con i loro valori.
        for _, y, valore in etichette(svg, 'end'):
            if valore < 0 and y > ay + 20:
                self.assertAlmostEqual(fisico((0, y - 4))[1], valore, delta=1e-5)
        for x, _, valore in etichette(svg, 'middle'):
            self.assertAlmostEqual(fisico((x, 0))[0], valore, delta=1e-5)

        errori = {
            'cicloide': distanza_cicloide,
            'catenaria': lambda p: abs(p[1] - (math.cosh(c.B_CAT * p[0]) - math.cosh(c.B_CAT)) / c.B_CAT),
            'catenaria-minima': lambda p: abs(p[1] - (math.cosh(c.B_MIN * p[0]) - math.cosh(c.B_MIN)) / c.B_MIN),
        }
        lunghezze = {'cicloide': r.LUNGHEZZA, 'catenaria': c.lunghezza(c.B_CAT),
                     'catenaria-minima': c.lunghezza(c.B_MIN)}
        ordine = list(COLORI)
        curve = tracciati(svg)
        self.assertEqual(len(curve), 3)
        self.assertEqual(colori_dei_tracciati(svg), [COLORI[n] for n in ordine])
        self.assertEqual(voci_di_legenda(svg), [(COLORI[n], LEGENDA[n]) for n in ordine])
        for nome, pixel in zip(ordine, curve):
            punti = [fisico(p) for p in pixel]
            with self.subTest(curva=nome):
                for estremo, atteso in ((punti[0], (-1, 0)), (punti[-1], (1, 0))):
                    self.assertLess(math.dist(estremo, atteso), 2e-6)
                self.assertLess(max(errori[nome](p) for p in punti), 3e-6)
                lunghezza = sum(math.dist(p, q) for p, q in zip(punti, punti[1:]))
                self.assertAlmostEqual(lunghezza, lunghezze[nome], delta=1e-5)

    def test_punti_dei_grafici(self):
        file = sorted(p.name for p in CARTELLA.glob(PREFISSO + '*.svg')
                      if p.name != PREFISSO + 'geometria.svg')
        self.assertEqual(len(file), 16)
        campioni = {'cicloide': r.campioni('cicloide'), 'catenaria': c.campioni('catenaria'),
                    'catenaria-minima': c.campioni('catenaria-minima')}
        for nome in file:
            svg = leggi(nome)
            grandezza, variabile = nome[len(PREFISSO):-4].rsplit('-', 1)
            asse_x = asse([(x, v) for x, y, v in etichette(svg, 'middle') if y > 270])
            asse_y = asse([(y - 4.18, v) for _, y, v in etichette(svg, 'end')])
            curve = tracciati(svg)
            self.assertEqual(len(curve), 3)
            with self.subTest(grafico=nome):
                self.assertEqual(colori_dei_tracciati(svg), [COLORI[n] for n in COLORI])
                self.assertEqual(voci_di_legenda(svg), [(COLORI[n], LEGENDA[n]) for n in COLORI])
                self.assertIn('>Brachistocrona e catenaria: lunghezza comune 8/π m<', svg)
            for curva, pixel in zip(COLORI, curve):
                righe = campioni[curva]
                self.assertEqual(len(pixel), len(righe))
                for passo, ((px, py), (tempo, percorso, p)) in enumerate(zip(pixel, righe)):
                    x = tempo if variabile == 'tempo' else percorso
                    if grandezza == 'spazio':
                        y = percorso
                    elif grandezza == 'tempo':
                        y = tempo
                    elif 20 <= passo <= len(righe) - 21:
                        y = r.grandezze(curva, p)[GRANDEZZE[grandezza]]
                    else:
                        y = None  # vicino agli estremi si controlla solo l'ascissa
                    scala_y = abs(asse_y(0) - asse_y(1))
                    with self.subTest(grafico=nome, curva=curva, passo=passo):
                        self.assertAlmostEqual(asse_x(px), x, delta=2e-3 * abs(asse_x(1) - asse_x(0)))
                        if y is not None:
                            self.assertAlmostEqual(asse_y(py), y, delta=2e-3 * scala_y)


if __name__ == '__main__':
    unittest.main()
