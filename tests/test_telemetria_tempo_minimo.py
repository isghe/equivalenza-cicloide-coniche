"""Telemetria delle curve di tempo minimo: leggi, lunghezze e numeri del documento.

I riferimenti vengono dalla sola geometria e dalla conservazione dell'energia
(riferimento.py): il documento e il generatore dei grafici si confrontano con quelli.
"""
import math
import re
import sys
import unittest
from pathlib import Path

import riferimento as r

RADICE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RADICE / 'scripts'))
import genera_grafici as g

DOCUMENTO = 'telemetria-tempo-minimo.md'
K, A = r.KAPPA_MIN, r.ALFA_MIN
RAGGIO = 1 / math.sin(A)
NOMI = ('v', 'at', 'an', 'js', 'jt', 'jn', 'qn')
# Indice nel generatore, curva di riferimento, parametro geometrico da phi.
CASI = [(1, 'parabola-minima', lambda f: -math.cos(f)),
        (2, 'cerchio-minimo', lambda f: -A * math.cos(f))]


def testo():
    return (RADICE / DOCUMENTO).read_text(encoding='utf-8')


def sezione(titolo):
    """Testo di una sezione di livello 3, dal titolo al titolo successivo."""
    corpo = testo()
    inizio = corpo.index(f'### {titolo}')
    seguente = re.search(r'^#{1,3} ', corpo[inizio + 4:], re.M)
    return corpo[inizio:inizio + 4 + seguente.start()] if seguente else corpo[inizio:]


def righe_di_tabella(parte):
    """Righe di tabella come elenchi di celle, senza intestazione e separatore."""
    righe = [[c.strip() for c in riga.strip().strip('|').split('|')]
             for riga in parte.splitlines() if riga.startswith('|')]
    return righe[2:]


# --- Piccolo valutatore dei soli costrutti LaTeX usati nelle tabelle delle leggi ---------

TOKEN = re.compile(r'\\[a-zA-Z]+|\d+(?:\.\d+)?|[a-zA-Z]|[\^{}()\[\]+\-*/]')
SIMBOLI = {'\\kappa': 'kappa', '\\varphi': 'phi', '\\beta': 'beta', '\\alpha': 'alpha',
           '\\Delta': 'Delta'}
IGNORATI = {'\\thinspace', '\\left', '\\right'}


class Formula:
    """Valuta una formula con frazioni, radici, seno e coseno, potenze e prodotti impliciti."""

    def __init__(self, sorgente, variabili):
        self.token = [t for t in TOKEN.findall(sorgente) if t not in IGNORATI]
        assert ''.join(TOKEN.findall(sorgente)) == re.sub(r'\s+', '', sorgente), sorgente
        self.posizione = 0
        self.variabili = variabili
        self.valore = self.espressione()
        assert self.posizione == len(self.token), (sorgente, self.token[self.posizione:])

    def guarda(self):
        return self.token[self.posizione] if self.posizione < len(self.token) else None

    def prendi(self):
        self.posizione += 1
        return self.token[self.posizione - 1]

    def espressione(self):
        valore = self.termine()
        while self.guarda() in ('+', '-'):
            segno = self.prendi()
            altro = self.termine()
            valore = valore + altro if segno == '+' else valore - altro
        return valore

    def termine(self):
        valore = self.fattore()
        while self.guarda() is not None and (self.guarda() == '/' or self.inizia_fattore()):
            if self.guarda() == '/':
                self.prendi()
                valore /= self.fattore()
            else:
                valore *= self.fattore()
        return valore

    def inizia_fattore(self):
        t = self.guarda()
        return t not in (')', ']', '}', '+', '-', '/', '^')

    def fattore(self):
        if self.guarda() == '-':
            self.prendi()
            return -self.fattore()
        base = self.atomo()
        while self.guarda() == '^':
            self.prendi()
            base = base ** self.argomento()
        return base

    def argomento(self):
        """Un gruppo fra graffe oppure un solo simbolo o numero."""
        if self.guarda() == '{':
            self.prendi()
            valore = self.espressione()
            assert self.prendi() == '}'
            return valore
        return self.atomo(senza_potenza=True)

    def atomo(self, senza_potenza=False):
        t = self.prendi()
        if t in ('(', '['):
            valore = self.espressione()
            assert self.prendi() in (')', ']')
            return valore
        if t == '{':
            self.posizione -= 1
            return self.argomento()
        if t in ('\\frac', '\\dfrac'):
            numeratore = self.argomento()
            return numeratore / self.argomento()
        if t == '\\sqrt':
            return math.sqrt(self.argomento())
        if t in ('\\sin', '\\cos'):
            funzione = math.sin if t == '\\sin' else math.cos
            esponente = 1
            if self.guarda() == '^':
                self.prendi()
                esponente = self.argomento()
            return funzione(self.argomento()) ** esponente
        if re.fullmatch(r'\d+(?:\.\d+)?', t):
            return float(t)
        return self.variabili[SIMBOLI.get(t, t)]


def valuta(cella, variabili):
    interno = re.fullmatch(r'\$(.+)\$', cella)
    assert interno, cella
    return Formula(interno.group(1), variabili).valore


def formule_delle_tabelle(titolo):
    """Per ogni riga: (formula della parabola, formula dell'arco, sezione citata)."""
    righe = righe_di_tabella(sezione(titolo))
    assert len(righe) == len(NOMI), titolo
    assert all(len(riga) == 4 for riga in righe)
    return [(riga[1], riga[2], riga[3]) for riga in righe]


class Parametri(unittest.TestCase):
    def test_costanti_del_generatore(self):
        self.assertAlmostEqual(g.K_MIN, K, delta=1e-12)
        self.assertAlmostEqual(g.ALPHA_MIN, A, delta=1e-12)


class LeggiNelGeneratore(unittest.TestCase):
    def test_lunghezze(self):
        attese = {'parabola-minima': 2 * r.lunghezza_relativa_parabola(K),
                  'cerchio-minimo': 2 * A / math.sin(A)}
        for _, curva, _ in CASI:
            punto, a, b = r.CURVE[curva]
            passo = (b - a) / 20000
            punti = [punto(a + i * passo)[0] for i in range(20001)]
            lunghezza = sum(math.dist(p, q) for p, q in zip(punti, punti[1:]))
            with self.subTest(curva=curva):
                self.assertAlmostEqual(lunghezza, attese[curva], delta=1e-7)

    def test_leggi(self):
        for indice, curva, parametro in CASI:
            for passo in range(2, 29):
                phi = math.pi * passo / 30
                attesi = r.grandezze(curva, parametro(phi))
                calcolati = dict(zip(NOMI, g.values(indice, phi, K, A)[1:]))
                for nome in NOMI:
                    with self.subTest(curva=curva, grandezza=nome, phi=round(phi, 3)):
                        self.assertAlmostEqual(calcolati[nome], attesi[nome],
                                               delta=1e-9 * max(1, abs(attesi[nome])))

    def test_tempi_e_percorso_intermedi(self):
        serie = g.data_series(K, A)
        for (indice, curva, _), righe in zip(CASI, serie[1:]):
            attesi = r.campioni(curva)
            self.assertEqual(len(righe), len(attesi))
            for passo, ((tempo, valori), (t, s, _)) in enumerate(zip(righe, attesi)):
                with self.subTest(curva=curva, passo=passo):
                    self.assertAlmostEqual(tempo, t, delta=1e-7)
                    self.assertAlmostEqual(valori[0], s, delta=1e-7)

    def test_tempi_di_arrivo(self):
        # I tempi in forma ellittica non usano la quadratura del generatore.
        serie = g.data_series(K, A)
        attesi = {'cicloide': r.tempi()['cicloide'], 'parabola-minima': r.tempo_parabola(K),
                  'cerchio-minimo': r.tempo_cerchio(A)}
        for curva, righe in zip(('cicloide', 'parabola-minima', 'cerchio-minimo'), serie):
            with self.subTest(curva=curva):
                self.assertAlmostEqual(righe[-1][0], attesi[curva], delta=1e-9)
        self.assertLess(attesi['cicloide'], attesi['cerchio-minimo'])
        self.assertLess(attesi['cerchio-minimo'], attesi['parabola-minima'])

    def test_lunghezze_finali_del_percorso(self):
        serie = g.data_series(K, A)
        self.assertAlmostEqual(serie[0][-1][1][0], r.LUNGHEZZA, delta=1e-12)
        self.assertAlmostEqual(serie[1][-1][1][0], 2 * r.lunghezza_relativa_parabola(K), delta=1e-7)
        self.assertAlmostEqual(serie[2][-1][1][0], 2 * A / math.sin(A), delta=1e-12)


class LeggiNelDocumento(unittest.TestCase):
    """Le formule scritte nelle tabelle, valutate, coincidono con i riferimenti."""

    def test_leggi_nel_tempo(self):
        formule = formule_delle_tabelle('11.2.')
        for phi in (0.6, 1.4, 2.0, 2.7):
            x = -math.cos(phi)
            parabola = r.grandezze('parabola-minima', x)
            ambiente = {'kappa': K, 'phi': phi, 'g': r.G, 'D': 1 + K * K * math.cos(phi) ** 2}
            for nome, (cella, _, _) in zip(NOMI, formule):
                with self.subTest(curva='parabola', grandezza=nome, phi=phi):
                    self.assertAlmostEqual(valuta(cella, ambiente), parabola[nome],
                                           delta=1e-9 * max(1, abs(parabola[nome])))
        for beta in (-0.9, -0.3, 0.4, 1.0):
            arco = r.grandezze('cerchio-minimo', beta)
            ambiente = {'alpha': A, 'beta': beta, 'g': r.G, 'R': RAGGIO}
            ambiente['v'] = valuta(formule[0][1], ambiente)
            for nome, (_, cella, _) in zip(NOMI, formule):
                with self.subTest(curva='arco', grandezza=nome, beta=beta):
                    self.assertAlmostEqual(valuta(cella, ambiente), arco[nome],
                                           delta=1e-9 * max(1, abs(arco[nome])))

    def test_leggi_nello_spazio(self):
        formule = formule_delle_tabelle('11.3.')
        for x in (-0.8, -0.3, 0.2, 0.7):
            parabola = r.grandezze('parabola-minima', x)
            ambiente = {'kappa': K, 'X': x, 'g': r.G, 'U': math.sqrt(1 - x * x), 'D': 1 + K * K * x * x}
            for nome, (cella, _, _) in zip(NOMI, formule):
                with self.subTest(curva='parabola', grandezza=nome, x=x):
                    self.assertAlmostEqual(valuta(cella, ambiente), parabola[nome],
                                           delta=1e-9 * max(1, abs(parabola[nome])))
        for beta in (-0.9, -0.3, 0.4, 1.0):
            arco = r.grandezze('cerchio-minimo', beta)
            ambiente = {'alpha': A, 'beta': beta, 'g': r.G, 'R': RAGGIO,
                        'Delta': math.cos(beta) - math.cos(A)}
            ambiente['v'] = valuta(formule[0][1], ambiente)
            for nome, (_, cella, _) in zip(NOMI, formule):
                with self.subTest(curva='arco', grandezza=nome, beta=beta):
                    self.assertAlmostEqual(valuta(cella, ambiente), arco[nome],
                                           delta=1e-9 * max(1, abs(arco[nome])))

    def test_sezioni_citate_esistono(self):
        titoli = {}
        for nome in ('telemetria-tempo.md', 'telemetria-spazio.md'):
            corpo = (RADICE / nome).read_text(encoding='utf-8')
            titoli[nome] = set(re.findall(r'^#{3,6} (\d+(?:\.\d+)+)\.', corpo, re.M))
        for titolo, nome in (('11.2.', 'telemetria-tempo.md'), ('11.3.', 'telemetria-spazio.md')):
            for _, _, citata in formule_delle_tabelle(titolo):
                with self.subTest(sezione=citata):
                    self.assertIn(citata, titoli[nome])


def estremi(curva):
    """v, at, an, js, jt, jn, qn estremi di una parabola o di un arco, dal riferimento."""
    basso = r.grandezze(curva, 0.0)
    _, a, _ = r.CURVE[curva]
    # at massimo in A: sulla curva è la proiezione della gravità sulla tangente iniziale.
    pendenza = (r.CURVE[curva][0](a)[1])
    modulo = math.hypot(*pendenza)
    at = r.G * abs(pendenza[1]) / modulo
    return [basso['v'], at, basso['an'], basso['js'], basso['jt'],
            r.massimo(curva, 'jn'), r.massimo(curva, 'qn')]


class Valori(unittest.TestCase):
    def test_forme_chiuse_nel_punto_piu_basso(self):
        # Espressioni delle sezioni 9.3.4, 9.4.1.4, 9.4.2.4, 9.5.1.4 e 9.5.2.4 con i parametri minimi.
        g_ = r.G
        parabola = estremi('parabola-minima')
        arco = estremi('cerchio-minimo')
        v_arco = math.sqrt(2 * g_ * RAGGIO * (1 - math.cos(A)))
        attesi_parabola = [math.sqrt(g_ * K), g_ * K / math.sqrt(1 + K * K), g_ * K * K,
                           -(g_ * K) ** 1.5, -(g_ * K) ** 1.5 * (1 + K * K)]
        attesi_arco = [v_arco, g_ * math.sin(A), 2 * g_ * (1 - math.cos(A)), -g_ * v_arco / RAGGIO,
                       -(g_ * v_arco / RAGGIO) * (3 - 2 * math.cos(A))]
        for atteso, trovato in zip(attesi_parabola, parabola):
            self.assertAlmostEqual(trovato, atteso, delta=1e-9 * max(1, abs(atteso)))
        for atteso, trovato in zip(attesi_arco, arco):
            self.assertAlmostEqual(trovato, atteso, delta=1e-9 * max(1, abs(atteso)))

    def test_estremi_piu_intensi_di_quelli_a_pari_lunghezza(self):
        for minima, pari in (('parabola-minima', 'parabola'), ('cerchio-minimo', 'cerchio')):
            for nome, a_minimo, a_pari in zip(NOMI, estremi(minima), estremi(pari)):
                with self.subTest(curva=minima, grandezza=nome):
                    self.assertGreater(abs(a_minimo), abs(a_pari))

    def test_massimi_di_jn_e_qn_sono_interni(self):
        # Il massimo non è agli estremi né nel punto più basso: si trova fra A e il punto più basso.
        for curva in ('parabola-minima', 'cerchio-minimo'):
            punto, a, b = r.CURVE[curva]
            centro = (a + b) / 2
            passi = 2000
            parametri = [a + (b - a) * i / passi for i in range(10, passi - 9)]
            for nome in ('jn', 'qn'):
                valori = [r.grandezze(curva, p)[nome] for p in parametri]
                migliore = max(range(len(valori)), key=valori.__getitem__)
                with self.subTest(curva=curva, grandezza=nome):
                    self.assertGreater(valori[migliore], valori[0])
                    self.assertLess(parametri[migliore], centro)
                    self.assertGreater(parametri[migliore], a)


def numeri(parte):
    return re.findall(r'-?\d+\.\d{5,}', parte)


def confronta(caso, trovati, attesi):
    caso.assertEqual(len(trovati), len(attesi), trovati)
    for posizione, (scritto, valore) in enumerate(zip(trovati, attesi), 1):
        decimali = len(scritto.split('.')[1])
        with caso.subTest(posizione=posizione, scritto=scritto):
            if decimali <= 12:
                caso.assertEqual(scritto, f'{valore:.{decimali}f}')
            else:
                caso.assertLessEqual(abs(float(scritto) - valore), 2e-15)


class NumeriDelDocumento(unittest.TestCase):
    def test_tabella_dei_parametri(self):
        t = r.tempi()
        attesi = [
            r.LUNGHEZZA, t['cicloide'],
            K, 2 * r.lunghezza_relativa_parabola(K), r.tempo_parabola(K),
            A, RAGGIO, 2 * A / math.sin(A), r.tempo_cerchio(A),
        ]
        confronta(self, numeri(sezione('11.1.')), attesi)

    def test_tabella_dei_valori(self):
        brachistocrona = r.grandezze('cicloide', math.pi)
        cuspide = r.G * math.sqrt(math.pi * r.G)
        b = [brachistocrona['v'], None, None, brachistocrona['js'], brachistocrona['jt'],
             cuspide, cuspide / 2]
        pari_p, minimo_p = estremi('parabola'), estremi('parabola-minima')
        pari_a, minimo_a = estremi('cerchio'), estremi('cerchio-minimo')
        attesi = []
        for i in range(7):
            if b[i] is not None:
                attesi.append(b[i])
            attesi += [pari_p[i], minimo_p[i], pari_a[i], minimo_a[i]]
        confronta(self, numeri(sezione('11.4.')), attesi)

    def test_righe_della_tabella_nell_ordine(self):
        etichette = [riga[0] for riga in righe_di_tabella(sezione('11.4.'))]
        self.assertEqual(etichette, [
            'Velocità massima (m/s)', 'Accelerazione tangenziale massima (m/s²)',
            'Accelerazione normale massima (m/s²)', 'Strappo scalare minimo (m/s³)',
            'Strappo tangenziale minimo (m/s³)', 'Strappo normale massimo (m/s³)',
            'Derivata di $a_n$ massima (m/s³)'])

    def test_nessun_altro_numero_nel_documento(self):
        # Tutti i numeri con almeno cinque decimali stanno nelle due tabelle verificate sopra.
        complessivi = numeri(testo())
        parziali = numeri(sezione('11.1.')) + numeri(sezione('11.4.'))
        self.assertEqual(complessivi, parziali)

    def test_g_non_e_ripetuto(self):
        # Il valore di g è dichiarato solo nel README.
        self.assertEqual(re.findall(r'g\s*=\s*\d', testo()), [])
        self.assertNotIn('9.81', testo())
        self.assertNotIn('9,81', testo())


if __name__ == '__main__':
    unittest.main()
