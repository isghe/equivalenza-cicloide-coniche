"""Telemetria in funzione di x: leggi, tempi, numeri del documento e grafici.

I riferimenti vengono dalla sola geometria e dalla conservazione dell'energia
(riferimento.py) e da integrali calcolati qui: il documento, il generatore dei grafici e i
grafici si confrontano con quelli.
"""
import math
import re
import sys
import unittest
from pathlib import Path

import riferimento as r
import test_disegni as d
import test_telemetria_tempo_minimo as base

RADICE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RADICE / 'scripts'))
import genera_grafici as g

DOCUMENTO = 'telemetria-x.md'
G = r.G
NOMI = ('v', 'at', 'an', 'js', 'jt', 'jn', 'qn')
PASSI = 400  # intervalli di phi dei grafici: 401 righe, con x = -cos(phi)

# Catenaria con A=(-1,0), B=(1,0) e lunghezza 8/pi: a sinh(1/a) = 4/pi (zero di una funzione crescente).
A_CAT = r.bisezione(lambda t: 4 / math.pi - t * math.sinh(1 / t), 0.3, 3)


def catenaria_di(a):
    """Catenaria di scala a: punto e prime tre derivate rispetto a x."""
    ch = math.cosh(1 / a)

    def curva(x):
        s, c = math.sinh(x / a), math.cosh(x / a)
        return ((x, a * (c - ch)), (1.0, s), (0.0, c / a), (0.0, s / a ** 2))
    return curva


# Registrata con un nome proprio nel modulo di riferimento, che serve soltanto da tabella.
r.CURVE['catenaria-x'] = (catenaria_di(A_CAT), -1.0, 1.0)


def theta_da_x(x):
    return r.bisezione(lambda t: (t - math.sin(t)) - math.pi * (x + 1), 0, 2 * math.pi)


def parametro_arco(alfa):
    return lambda x: math.asin(x * math.sin(alfa))


# Curva di riferimento, indice e parametro del generatore, parametro geometrico a partire da x.
CASI = {
    'cicloide': (r.CURVE['cicloide'], 0, None, theta_da_x),
    'parabola': (r.CURVE['parabola'], 1, r.KAPPA, lambda x: x),
    'cerchio': (r.CURVE['cerchio'], 2, r.ALFA, parametro_arco(r.ALFA)),
    'catenaria-x': (r.CURVE['catenaria-x'], 3, A_CAT, lambda x: x),
    'parabola-minima': (r.CURVE['parabola-minima'], 1, r.KAPPA_MIN, lambda x: x),
    'cerchio-minimo': (r.CURVE['cerchio-minimo'], 2, r.ALFA_MIN, parametro_arco(r.ALFA_MIN)),
}
PARI_LUNGHEZZA = ('cicloide', 'parabola', 'cerchio', 'catenaria-x')
TEMPO_MINIMO = ('cicloide', 'parabola-minima', 'cerchio-minimo')


def spazio_di_riferimento(curva, x):
    """Lunghezza d'arco da A fino all'ascissa x, integrando il modulo della velocità geometrica."""
    punto, inizio, _ = r.CURVE[curva]
    fine = CASI[curva][3](x)
    return r.simpson(lambda p: math.hypot(*punto(p)[1]), inizio, fine, 600)


NODI = ((0.0, 128 / 225), (0.5384693101056831, 0.47862867049936647),
        (-0.5384693101056831, 0.47862867049936647), (0.9061798459386640, 0.23692688505618908),
        (-0.9061798459386640, 0.23692688505618908))


def gauss(funzione, a, b, pannelli=200):
    """Quadratura di Gauss-Legendre a cinque nodi su pannelli uguali: non valuta gli estremi."""
    h = (b - a) / pannelli
    totale = 0.0
    for i in range(pannelli):
        centro = a + (i + 0.5) * h
        totale += sum(peso * funzione(centro + nodo * h / 2) for nodo, peso in NODI)
    return totale * h / 2


def tempo_di_riferimento(curva, x):
    """Tempo da A all'ascissa x: integrale di ds/v, con p = inizio + w^2 contro la singolarità."""
    punto, inizio, _ = r.CURVE[curva]
    fine = CASI[curva][3](x)

    def integrando(w):
        p = inizio + w * w
        return 2 * w * math.hypot(*punto(p)[1]) / r.grandezze(curva, p)['v']
    return gauss(integrando, 0, math.sqrt(fine - inizio))


def tempo_catenaria_in_B():
    """Tempo totale: due volte quello fino a x = 0, con x = -1 + w^2 e il limite in w = 0."""
    a = A_CAT
    ch, sh = math.cosh(1 / a), math.sinh(1 / a)

    def integrando(w):
        if w == 0:
            return 2 * ch / math.sqrt(2 * G * sh)
        x = -1 + w * w
        return 2 * w * math.cosh(x / a) / math.sqrt(2 * G * a * (ch - math.cosh(x / a)))
    return 2 * r.simpson(integrando, 0, 1, 4000)


def testo():
    return (RADICE / DOCUMENTO).read_text(encoding='utf-8')


def sezione(titolo):
    """Testo di una sezione di livello 3, dal titolo al titolo successivo di livello 1-3."""
    corpo = testo()
    inizio = corpo.index(f'### {titolo}')
    seguente = re.search(r'^#{1,3} ', corpo[inizio + 4:], re.M)
    return corpo[inizio:inizio + 4 + seguente.start()] if seguente else corpo[inizio:]


def valuta(cella, variabili):
    interno = re.fullmatch(r'\$(.+)\$', cella)
    assert interno, cella
    return base.Formula(interno.group(1), variabili).valore


def tabelle(parte):
    """Le tabelle di un testo, ciascuna come elenco di righe di celle senza intestazione e separatore."""
    blocchi, corrente = [], []
    for riga in parte.splitlines() + ['']:
        if riga.startswith('|'):
            corrente.append([c.strip() for c in riga.strip().strip('|').split('|')])
        elif corrente:
            blocchi.append(corrente[2:])
            corrente = []
    return blocchi


def numero(cella):
    """Valore di una cella numerica con o senza dollari; il simbolo g vale G."""
    pulita = cella.strip().strip('$').replace('−', '-')
    if pulita == 'g':
        return G
    assert re.fullmatch(r'-?\d+(?:\.\d+)?', pulita), cella
    return float(pulita)


def ascissa_massimo(curva, nome):
    """Ascissa x < 0 in cui la grandezza raggiunge il massimo (sezione aurea)."""
    punto, inizio, _ = r.CURVE[curva]
    fine = (inizio + r.CURVE[curva][2]) / 2
    valore = lambda p: r.grandezze(curva, p)[nome]
    griglia = [inizio + (fine - inizio) * i / 4000 for i in range(1, 4000)]
    migliore = max(range(len(griglia)), key=lambda i: valore(griglia[i]))
    a, b = griglia[max(migliore - 1, 0)], griglia[min(migliore + 1, len(griglia) - 1)]
    sezione_aurea = (math.sqrt(5) - 1) / 2
    for _ in range(80):
        c, e = b - sezione_aurea * (b - a), a + sezione_aurea * (b - a)
        if valore(c) > valore(e):
            b = e
        else:
            a = c
    p = (a + b) / 2
    # Dal parametro geometrico all'ascissa: x, oppure sin(beta) / sin(alfa) per l'arco.
    return {'cerchio': math.sin(p) / math.sin(r.ALFA),
            'cerchio-minimo': math.sin(p) / math.sin(r.ALFA_MIN)}.get(curva, p)


class Geometria(unittest.TestCase):
    def test_equazioni_della_sezione_13_1(self):
        for x in (-0.9, -0.2, 0.5, 0.95):
            with self.subTest(x=x):
                k = r.KAPPA
                self.assertAlmostEqual(r.parabola(x)[0][1], k * (x * x - 1) / 2, delta=1e-14)
                raggio = 1 / math.sin(r.ALFA)
                beta = math.asin(x / raggio)
                self.assertAlmostEqual(r.cerchio(beta)[0][1],
                                       raggio * math.cos(r.ALFA) - math.sqrt(raggio ** 2 - x * x),
                                       delta=1e-13)
                self.assertAlmostEqual(r.CURVE['catenaria-x'][0](x)[0][1],
                                       A_CAT * (math.cosh(x / A_CAT) - math.cosh(1 / A_CAT)), delta=1e-14)
        # La catenaria ha la lunghezza della brachistocrona: a sinh(1/a) = 4/pi.
        self.assertAlmostEqual(2 * A_CAT * math.sinh(1 / A_CAT), r.LUNGHEZZA, delta=1e-13)
        for x in (-0.99, -0.5, 0.0, 0.7):
            theta = theta_da_x(x)
            self.assertAlmostEqual(r.cicloide(theta)[0][0], x, delta=1e-12)


class LeggiNelGeneratore(unittest.TestCase):
    def test_costanti(self):
        self.assertAlmostEqual(g.A_CAT, A_CAT, delta=1e-12)
        for x in (-0.9, -0.4, 0.3, 0.8):
            self.assertAlmostEqual(g.theta_da_x(x), theta_da_x(x), delta=1e-9)

    def test_leggi(self):
        for nome, (_, indice, parametro, da_x) in CASI.items():
            for x in (-0.97, -0.8, -0.45, -0.1, 0.0, 0.2, 0.6, 0.93):
                attesi = r.grandezze(nome, da_x(x))
                calcolati = dict(zip(NOMI, g.leggi_x(indice, x, parametro)[1:]))
                for grandezza in NOMI:
                    with self.subTest(curva=nome, grandezza=grandezza, x=x):
                        self.assertAlmostEqual(calcolati[grandezza], attesi[grandezza],
                                               delta=1e-9 * max(1, abs(attesi[grandezza])))

    def test_spazio_percorso(self):
        for nome, (_, indice, parametro, _) in CASI.items():
            for x in (-0.9, -0.4, 0.1, 0.55, 0.9):
                with self.subTest(curva=nome, x=x):
                    self.assertAlmostEqual(g.leggi_x(indice, x, parametro)[0],
                                           spazio_di_riferimento(nome, x), delta=1e-9)

    def test_tempo_trascorso(self):
        serie = {nome: g.serie_x(indice, parametro) for nome, (_, indice, parametro, _) in CASI.items()}
        for nome, righe in serie.items():
            self.assertEqual(len(righe), PASSI + 1)
            for i in (40, 100, 200, 280, 360):
                x, tempo, _ = righe[i]
                self.assertAlmostEqual(x, -math.cos(math.pi * i / PASSI), delta=1e-14)
                with self.subTest(curva=nome, riga=i):
                    self.assertAlmostEqual(tempo, tempo_di_riferimento(nome, x), delta=1e-8)

    def test_tempi_di_arrivo(self):
        # I tempi in forma ellittica del README non usano la quadratura del generatore.
        attesi = dict(r.tempi())
        attesi['parabola-minima'] = r.tempo_parabola(r.KAPPA_MIN)
        attesi['cerchio-minimo'] = r.tempo_cerchio(r.ALFA_MIN)
        attesi['catenaria-x'] = tempo_catenaria_in_B()
        for nome, (_, indice, parametro, _) in CASI.items():
            with self.subTest(curva=nome):
                self.assertAlmostEqual(g.serie_x(indice, parametro)[-1][1], attesi[nome], delta=1e-9)
        self.assertAlmostEqual(attesi['catenaria-x'], 1.163463177, delta=5e-10)
        # Ordine di arrivo a pari lunghezza: t_c < t_a < t_k < t_p.
        self.assertLess(attesi['cicloide'], attesi['cerchio'])
        self.assertLess(attesi['cerchio'], attesi['catenaria-x'])
        self.assertLess(attesi['catenaria-x'], attesi['parabola'])

    def test_lunghezze_in_B(self):
        attese = {'cicloide': r.LUNGHEZZA, 'parabola': r.LUNGHEZZA, 'cerchio': r.LUNGHEZZA,
                  'catenaria-x': r.LUNGHEZZA,
                  'parabola-minima': 2 * r.lunghezza_relativa_parabola(r.KAPPA_MIN),
                  'cerchio-minimo': 2 * r.ALFA_MIN / math.sin(r.ALFA_MIN)}
        for nome, (_, indice, parametro, _) in CASI.items():
            with self.subTest(curva=nome):
                self.assertAlmostEqual(g.leggi_x(indice, 1, parametro)[0], attese[nome], delta=1e-12)
                self.assertAlmostEqual(g.leggi_x(indice, -1, parametro)[0], 0, delta=1e-12)


class LeggiNelDocumento(unittest.TestCase):
    """Le formule scritte nelle tabelle, valutate, coincidono con i riferimenti."""

    def righe(self, titolo, colonne):
        righe = base.righe_di_tabella(sezione(titolo))
        self.assertEqual(len(righe), len(NOMI))
        self.assertTrue(all(len(riga) == colonne for riga in righe))
        return righe

    def test_parabola_arco_e_catenaria(self):
        righe = self.righe('13.4.', 5)
        for x in (-0.85, -0.4, 0.15, 0.7):
            for nome, k in (('parabola', r.KAPPA), ('parabola-minima', r.KAPPA_MIN)):
                attesi = r.grandezze(nome, x)
                ambiente = {'kappa': k, 'x': x, 'g': G, 'U': math.sqrt(1 - x * x), 'D': 1 + k * k * x * x}
                for grandezza, riga in zip(NOMI, righe):
                    with self.subTest(curva=nome, grandezza=grandezza, x=x):
                        self.assertAlmostEqual(valuta(riga[1], ambiente), attesi[grandezza],
                                               delta=1e-9 * max(1, abs(attesi[grandezza])))
            for nome, alfa in (('cerchio', r.ALFA), ('cerchio-minimo', r.ALFA_MIN)):
                raggio = 1 / math.sin(alfa)
                attesi = r.grandezze(nome, math.asin(x / raggio))
                c = math.sqrt(1 - x * x / raggio ** 2)
                ambiente = {'alpha': alfa, 'x': x, 'g': G, 'R': raggio, 'c': c, 'Delta': c - math.cos(alfa)}
                ambiente['v'] = valuta(righe[0][2], ambiente)
                for grandezza, riga in zip(NOMI, righe):
                    with self.subTest(curva=nome, grandezza=grandezza, x=x):
                        self.assertAlmostEqual(valuta(riga[2], ambiente), attesi[grandezza],
                                               delta=1e-9 * max(1, abs(attesi[grandezza])))
            attesi = r.grandezze('catenaria-x', x)
            ch = math.cosh(x / A_CAT)
            ambiente = {'a': A_CAT, 'g': G, 'C': ch, 'S': math.sinh(x / A_CAT),
                        '\\Gamma': math.cosh(1 / A_CAT) - ch}
            ambiente['v'] = valuta(righe[0][3], ambiente)
            for grandezza, riga in zip(NOMI, righe):
                with self.subTest(curva='catenaria', grandezza=grandezza, x=x):
                    self.assertAlmostEqual(valuta(riga[3], ambiente), attesi[grandezza],
                                           delta=1e-9 * max(1, abs(attesi[grandezza])))

    def test_brachistocrona(self):
        righe = self.righe('13.5.', 3)
        for x in (-0.99, -0.6, -0.2, 0.3, 0.8):
            theta = theta_da_x(x)
            attesi = r.grandezze('cicloide', theta)
            ambiente = {'g': G, '\\pi': math.pi, '\\theta': theta}
            for grandezza, riga in zip(NOMI, righe):
                with self.subTest(grandezza=grandezza, x=x):
                    self.assertAlmostEqual(valuta(riga[1], ambiente), attesi[grandezza],
                                           delta=1e-9 * max(1, abs(attesi[grandezza])))

    def test_sezioni_citate_esistono(self):
        titoli = set()
        for nome in ('telemetria-spazio.md',):
            corpo = (RADICE / nome).read_text(encoding='utf-8')
            titoli |= set(re.findall(r'^#{3,6} (\d+(?:\.\d+)+)\.', corpo, re.M))
        for titolo, colonna in (('13.4.', 4), ('13.5.', 2)):
            for riga in base.righe_di_tabella(sezione(titolo)):
                with self.subTest(sezione=riga[colonna]):
                    self.assertIn(riga[colonna], titoli)

    def test_comportamento_alle_cuspidi(self):
        # Con epsilon = x + 1 piccolo: theta ~ (6 pi epsilon)^(1/3), v ~ sqrt(g/pi) theta, a_n ~ g theta / 2.
        for epsilon in (1e-9, 1e-12):
            theta = theta_da_x(-1 + epsilon)
            self.assertAlmostEqual(theta / (6 * math.pi * epsilon) ** (1 / 3), 1, delta=1e-4)
            valori = r.grandezze('cicloide', theta)
            self.assertAlmostEqual(valori['v'] / (math.sqrt(G / math.pi) * theta), 1, delta=1e-6)
            self.assertAlmostEqual(valori['an'] / (G * theta / 2), 1, delta=1e-6)
            # I limiti si raggiungono con scarto relativo cos(theta/2) - 1, minore di theta^2 / 8.
            scarto = theta ** 2 / 8 * 1.01
            self.assertAlmostEqual(valori['at'] / G, 1, delta=scarto)
            self.assertAlmostEqual(valori['jn'] / (G * math.sqrt(math.pi * G)), 1, delta=scarto)
            self.assertAlmostEqual(valori['qn'] / (G * math.sqrt(math.pi * G) / 2), 1, delta=scarto)
            # s ~ theta^2 / (2 pi): cresce come epsilon^(2/3).
            self.assertAlmostEqual((4 / math.pi * (1 - math.cos(theta / 2))) / (theta ** 2 / (2 * math.pi)),
                                   1, delta=1e-6)


class NumeriDelDocumento(unittest.TestCase):
    def test_parametri(self):
        corpo = sezione('13.1.')
        for scritto, valore in (('1.420240', r.KAPPA), ('1.532367', r.KAPPA_MIN),
                                ('1.174617', r.ALFA), ('1.083961', r.RAGGIO),
                                ('1.243324', r.ALFA_MIN), ('1.056124', 1 / math.sin(r.ALFA_MIN)),
                                ('0.811188', A_CAT)):
            with self.subTest(parametro=scritto):
                self.assertIn(scritto, corpo)
                self.assertEqual(scritto, f'{valore:.6f}')

    def test_lunghezze_e_tempi(self):
        righe = base.righe_di_tabella(sezione('13.3.'))
        attesi = [
            ('Brachistocrona', r.LUNGHEZZA, r.tempi()['cicloide']),
            ('Parabola', r.LUNGHEZZA, r.tempi()['parabola']),
            ('Arco di circonferenza', r.LUNGHEZZA, r.tempi()['cerchio']),
            ('Catenaria', 2 * A_CAT * math.sinh(1 / A_CAT), tempo_catenaria_in_B()),
            ('Parabola di tempo minimo', 2 * r.lunghezza_relativa_parabola(r.KAPPA_MIN),
             r.tempo_parabola(r.KAPPA_MIN)),
            ('Arco di tempo minimo', 2 * r.ALFA_MIN / math.sin(r.ALFA_MIN), r.tempo_cerchio(r.ALFA_MIN)),
        ]
        self.assertEqual(len(righe), len(attesi))
        for riga, (nome, lunghezza, tempo) in zip(righe, attesi):
            with self.subTest(curva=nome):
                self.assertEqual(riga[0], nome)
                self.assertEqual(riga[1], f'{lunghezza:.6f}')
                self.assertEqual(riga[2], f'{tempo:.9f}')

    def estremi(self, nome):
        """Valori caratteristici di una curva, nell'ordine delle righe della tabella."""
        curva = {'cicloide': 'cicloide', 'parabola': 'parabola', 'cerchio': 'cerchio',
                 'catenaria': 'catenaria-x', 'parabola-minima': 'parabola-minima',
                 'cerchio-minimo': 'cerchio-minimo'}[nome]
        basso = math.pi if curva == 'cicloide' else 0.0
        fondo = r.grandezze(curva, basso)
        if curva == 'cicloide':
            # Sulla cicloide i massimi sono i limiti alla cuspide in A.
            tangenziale, jn, qn = G, G * math.sqrt(math.pi * G), G * math.sqrt(math.pi * G) / 2
        else:
            tangenziale = {'parabola': G * r.KAPPA / math.sqrt(1 + r.KAPPA ** 2),
                           'parabola-minima': G * r.KAPPA_MIN / math.sqrt(1 + r.KAPPA_MIN ** 2),
                           'cerchio': G * math.sin(r.ALFA), 'cerchio-minimo': G * math.sin(r.ALFA_MIN),
                           'catenaria-x': G * math.tanh(1 / A_CAT)}[curva]
            jn, qn = r.massimo(curva, 'jn'), r.massimo(curva, 'qn')
        return [fondo['v'], tangenziale, fondo['an'], fondo['js'], fondo['jt'], jn, qn]

    def test_valori_caratteristici(self):
        prima = tabelle(sezione('13.6.'))[0]
        self.assertEqual(len(prima), 7)
        nomi = ('cicloide', 'parabola', 'cerchio', 'catenaria', 'parabola-minima', 'cerchio-minimo')
        for colonna, nome in enumerate(nomi, 1):
            attesi = self.estremi(nome)
            for riga, atteso in zip(prima, attesi):
                scritto = numero(riga[colonna])
                with self.subTest(curva=nome, grandezza=riga[0]):
                    self.assertAlmostEqual(scritto, atteso, delta=5.1e-6)

    def test_forma_chiusa_della_catenaria(self):
        a, ch = A_CAT, math.cosh(1 / A_CAT)
        v = math.sqrt(2 * G * a * (ch - 1))
        valori = [v, G * math.tanh(1 / a), 2 * G * (ch - 1), -G * v / a, -(G * v / a) * (2 * ch - 1)]
        fondo = r.grandezze('catenaria-x', 0.0)
        for atteso, riferimento in zip((valori[0], valori[2], valori[3], valori[4]),
                                       (fondo['v'], fondo['an'], fondo['js'], fondo['jt'])):
            self.assertAlmostEqual(atteso, riferimento, delta=1e-10)
        corpo = sezione('13.6.')
        for valore in valori:
            scritto = f'{valore:.5f}'.replace('-', '')
            with self.subTest(valore=scritto):
                self.assertIn(scritto, corpo)

    def test_ascisse_dei_massimi(self):
        righe = tabelle(sezione('13.6.'))[1]
        self.assertEqual(len(righe), 2)
        nomi = ('cicloide', 'parabola', 'cerchio', 'catenaria-x', 'parabola-minima', 'cerchio-minimo')
        for riga, grandezza in zip(righe, ('jn', 'qn')):
            for colonna, curva in enumerate(nomi, 1):
                scritto = numero(riga[colonna])
                # Sulla cicloide il massimo è il limite alla cuspide in A.
                atteso = -1.0 if curva == 'cicloide' else ascissa_massimo(curva, grandezza)
                with self.subTest(curva=curva, grandezza=grandezza):
                    self.assertAlmostEqual(scritto, atteso, delta=5.1e-5)

    def test_g_non_ripetuto(self):
        self.assertNotIn('9.81', testo())


class Grafici(unittest.TestCase):
    """I tracciati degli SVG, riportati in grandezze fisiche tramite gli assi."""

    NOMI_FILE = ['spazio', 'tempo', 'velocita', 'accelerazione', 'accelerazione-normale',
                 'strappo-tangenziale', 'strappo-vettoriale-tangenziale', 'strappo-normale',
                 'derivata-accelerazione-normale']
    GRANDEZZA = {'velocita': 'v', 'accelerazione': 'at', 'accelerazione-normale': 'an',
                 'strappo-tangenziale': 'js', 'strappo-vettoriale-tangenziale': 'jt',
                 'strappo-normale': 'jn', 'derivata-accelerazione-normale': 'qn'}
    COLORE = {**d.COLORI, 'catenaria-x': '#9467bd', 'parabola-minima': d.COLORI['parabola'],
              'cerchio-minimo': d.COLORI['cerchio']}

    @classmethod
    def setUpClass(cls):
        cls.xs = [-math.cos(math.pi * i / PASSI) for i in range(PASSI + 1)]
        cls.cache = {}
        for nome, (_, _, _, da_x) in CASI.items():
            # Le righe agli estremi hanno velocità nulla: si controllano soltanto le interne.
            cls.cache[nome] = {i: r.grandezze(nome, da_x(cls.xs[i])) for i in range(1, PASSI)}

    def test_file_presenti(self):
        trovati = sorted(p.name for p in d.CARTELLA.glob('x-*.svg'))
        attesi = sorted([f'x-{n}.svg' for n in self.NOMI_FILE]
                        + [f'x-tempo-minimo-{n}.svg' for n in self.NOMI_FILE])
        self.assertEqual(trovati, attesi)

    def verifica(self, nome, curve):
        svg = d.leggi(nome)
        asse_x = d.asse([(x, v) for x, y, v in d.etichette(svg, 'middle') if y > 270])
        asse_y = d.asse([(y - 4.18, v) for _, y, v in d.etichette(svg, 'end')])
        tracciati = d.tracciati(svg)
        self.assertEqual(len(tracciati), len(curve))
        self.assertEqual(d.colori_dei_tracciati(svg), [self.COLORE[c] for c in curve])
        nomi_legenda = {'cicloide': 'Brachistocrona', 'parabola': 'Parabola', 'parabola-minima': 'Parabola',
                        'cerchio': 'Circonferenza', 'cerchio-minimo': 'Circonferenza',
                        'catenaria-x': 'Catenaria'}
        self.assertEqual(d.voci_di_legenda(svg), [(self.COLORE[c], nomi_legenda[c]) for c in curve])
        self.assertIn('funzione di x', svg)
        self.assertIn('>Coordinata orizzontale x (m)<', svg)
        base_nome = nome[:-4].replace('x-tempo-minimo-', '').replace('x-', '', 1)
        scala_y = abs(asse_y(0) - asse_y(1))
        for curva, pixel in zip(curve, tracciati):
            _, indice, parametro, da_x = CASI[curva]
            self.assertEqual(len(pixel), PASSI + 1)
            for i, (px, py) in enumerate(pixel):
                with self.subTest(grafico=nome, curva=curva, riga=i):
                    self.assertAlmostEqual(asse_x(px), self.xs[i], delta=2e-3 * abs(asse_x(1) - asse_x(0)))
                    if base_nome == 'spazio' and i % 40 == 0:
                        atteso = spazio_di_riferimento(curva, self.xs[i]) if 0 < i < PASSI else \
                            (0.0 if i == 0 else g.leggi_x(indice, 1, parametro)[0])
                    elif base_nome == 'tempo' and i % 40 == 0 and 0 < i < PASSI:
                        atteso = tempo_di_riferimento(curva, self.xs[i])
                    elif base_nome in self.GRANDEZZA and 0 < i < PASSI:
                        atteso = self.cache[curva][i][self.GRANDEZZA[base_nome]]
                    else:
                        continue
                    self.assertAlmostEqual(asse_y(py), atteso, delta=2e-3 * scala_y)

    def test_curve_di_pari_lunghezza(self):
        for nome in self.NOMI_FILE:
            self.verifica(f'x-{nome}.svg', PARI_LUNGHEZZA)
        svg = d.leggi('x-velocita.svg')
        self.assertIn('>Lunghezza comune: 8/π m<', svg)

    def test_curve_di_tempo_minimo(self):
        for nome in self.NOMI_FILE:
            self.verifica(f'x-tempo-minimo-{nome}.svg', TEMPO_MINIMO)
        svg = d.leggi('x-tempo-minimo-velocita.svg')
        self.assertIn('>Parabola e circonferenza di tempo minimo<', svg)
        self.assertNotIn('Lunghezza comune', svg)


if __name__ == '__main__':
    unittest.main()
