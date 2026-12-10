"""Le curve disegnate negli SVG, riportate in grandezze fisiche tramite gli
assi, soddisfano la geometria e la cinematica. Non usa il generatore."""
import math
import re
import unittest
from pathlib import Path

import riferimento as r

CARTELLA = Path(__file__).resolve().parents[1] / 'grafici-coerenti'
CURVE = ('cicloide', 'parabola', 'cerchio')
CURVE_MINIMO = ('cicloide', 'parabola-minima', 'cerchio-minimo')
# Prefisso dei file di telemetria delle curve di tempo minimo.
MINIMO = 'tempo-minimo-'
# Prefisso dei file della catenaria: li controlla test_telemetria_catenaria.py.
CATENARIA = 'catenaria-'
NOMI = {'velocita': 'v', 'accelerazione': 'at', 'accelerazione-normale': 'an',
        'strappo-tangenziale': 'js', 'strappo-vettoriale-tangenziale': 'jt',
        'strappo-normale': 'jn', 'derivata-accelerazione-normale': 'qn'}


# I grafici in funzione di x hanno questo prefisso e sono controllati da test_telemetria_x.py.
PREFISSO_X = 'x-'
# Le due figure di geometria, controllate da `Geometria`: ogni altro file è di telemetria.
GEOMETRIE = {'geometria.svg', 'geometria-tempo-minimo.svg'}
COLORI = {'cicloide': '#1f77b4', 'parabola': '#ff7f0e', 'cerchio': '#2ca02c'}
LEGENDA = {'cicloide': 'Brachistocrona', 'parabola': 'Parabola', 'cerchio': 'Circonferenza'}


def leggi(nome):
    return (CARTELLA / nome).read_text(encoding='utf-8')


def colori_dei_tracciati(svg):
    return re.findall(r'<path d="[^"]+" fill="none" stroke="(#\w+)"', svg)


def voci_di_legenda(svg):
    """Coppie (colore, nome) della legenda, nell'ordine in cui compaiono."""
    return re.findall(r'<line [^>]*stroke="(#\w+)" stroke-width="2" />\s*<text[^>]*>([^<]+)</text>', svg)


def tracciati(svg):
    return [[(float(x), float(y)) for x, y in re.findall(r'[ML] ([\d.]+) ([\d.]+)', d)]
            for d in re.findall(r'<path d="([^"]+)"', svg)]


def etichette(svg, ancora):
    """Posizione e valore delle etichette numeriche con un dato allineamento."""
    trovate = re.findall(
        r'<text x="([\d.]+)" y="([\d.]+)" text-anchor="%s" font-size="11" ?>(−?[\d.]+)<' % ancora,
        svg)
    return [(float(x), float(y), float(v.replace('−', '-'))) for x, y, v in trovate]


def asse(coppie):
    """Trasformazione lineare da pixel a valore, ricavata dalle tacche."""
    (p0, v0), (p1, v1) = min(coppie), max(coppie)
    for p, v in coppie:
        assert abs(v0 + (p - p0) * (v1 - v0) / (p1 - p0) - v) < 1e-3, 'tacche non allineate'
    return lambda p: v0 + (p - p0) * (v1 - v0) / (p1 - p0)


def distanza_cicloide(punto):
    def distanza(a):
        return math.dist(punto, r.cicloide(a)[0])

    passo = 2 * math.pi / 400
    migliore = min((i * passo for i in range(401)), key=distanza)
    a, b = max(0, migliore - passo), min(2 * math.pi, migliore + passo)
    for _ in range(60):
        c, d = a + (b - a) / 3, b - (b - a) / 3
        if distanza(c) < distanza(d):
            b = d
        else:
            a = c
    return distanza((a + b) / 2)


class Geometria(unittest.TestCase):
    def test_curve_estremi_e_scala(self):
        self.verifica('geometria.svg', r.KAPPA, r.ALFA, (r.LUNGHEZZA, r.LUNGHEZZA, r.LUNGHEZZA))

    def test_curve_di_tempo_minimo(self):
        k, a = r.KAPPA_MIN, r.ALFA_MIN
        self.verifica('geometria-tempo-minimo.svg', k, a,
                      (r.LUNGHEZZA, 2 * r.lunghezza_relativa_parabola(k), 2 * a / math.sin(a)))

    def verifica(self, nome, kappa, alfa, lunghezze):
        svg = leggi(nome)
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

        raggio = 1 / math.sin(alfa)
        raggio_y = raggio * math.cos(alfa)
        errori = {
            'cicloide': distanza_cicloide,
            'parabola': lambda p: abs(p[1] - kappa * (p[0] ** 2 - 1) / 2),
            'cerchio': lambda p: abs(math.hypot(p[0], p[1] - raggio_y) - raggio),
        }
        curve = tracciati(svg)
        self.assertEqual(len(curve), 3)
        # Colore di ogni tracciato e legenda: la curva geometrica è quella con il nome e il colore giusti.
        self.assertEqual(colori_dei_tracciati(svg), [COLORI[c] for c in CURVE])
        self.assertEqual(voci_di_legenda(svg), [(COLORI[c], LEGENDA[c]) for c in CURVE])
        for curva, pixel, lunghezza_attesa in zip(CURVE, curve, lunghezze):
            punti = [fisico(p) for p in pixel]
            with self.subTest(grafico=nome, curva=curva):
                for estremo, atteso in ((punti[0], (-1, 0)), (punti[-1], (1, 0))):
                    self.assertLess(math.dist(estremo, atteso), 2e-6)
                self.assertLess(max(errori[curva](p) for p in punti), 3e-6)
                lunghezza = sum(math.dist(p, q) for p, q in zip(punti, punti[1:]))
                self.assertAlmostEqual(lunghezza, lunghezza_attesa, delta=1e-5)


class Telemetria(unittest.TestCase):
    def test_punti_dei_grafici(self):
        file = sorted(p.name for p in CARTELLA.glob('*.svg')
                      if p.name not in GEOMETRIE and not p.name.startswith((MINIMO, CATENARIA, PREFISSO_X)))
        self.verifica(file, CURVE, '')

    def test_punti_dei_grafici_di_tempo_minimo(self):
        file = sorted(p.name for p in CARTELLA.glob(MINIMO + '*.svg'))
        self.verifica(file, CURVE_MINIMO, MINIMO)
        # Stessi colori e stessa legenda dei grafici a pari lunghezza, con il piede che dice di che curve si tratta.
        for nome in file:
            svg = leggi(nome)
            with self.subTest(grafico=nome):
                self.assertEqual(colori_dei_tracciati(svg), [COLORI[c] for c in CURVE])
                self.assertEqual(voci_di_legenda(svg), [(COLORI[c], LEGENDA[c]) for c in CURVE])
                self.assertIn('>Parabola e circonferenza di tempo minimo<', svg)
                self.assertNotIn('Lunghezza comune', svg)

    def verifica(self, file, curve_attese, prefisso):
        campioni = {c: r.campioni(c) for c in curve_attese}
        self.assertEqual(len(file), 16)
        for nome in file:
            svg = leggi(nome)
            grandezza, variabile = nome[len(prefisso):-4].rsplit('-', 1)
            asse_x = asse([(x, v) for x, y, v in etichette(svg, 'middle') if y > 270])
            asse_y = asse([(y - 4.18, v) for _, y, v in etichette(svg, 'end')])
            curve = tracciati(svg)
            self.assertEqual(len(curve), 3)
            for curva, pixel in zip(curve_attese, curve):
                righe = campioni[curva]
                self.assertEqual(len(pixel), len(righe))
                for passo, ((px, py), (tempo, percorso, p)) in enumerate(zip(pixel, righe)):
                    x = tempo if variabile == 'tempo' else percorso
                    if grandezza == 'spazio':
                        y = percorso
                    elif grandezza == 'tempo':
                        y = tempo
                    elif 20 <= passo <= len(righe) - 21:
                        y = r.grandezze(curva, p)[NOMI[grandezza]]
                    else:
                        y = None  # vicino agli estremi si controlla solo l'ascissa
                    scala_y = abs(asse_y(0) - asse_y(1))
                    with self.subTest(grafico=nome, curva=curva, passo=passo):
                        self.assertAlmostEqual(asse_x(px), x, delta=2e-3 * abs(asse_x(1) - asse_x(0)))
                        if y is not None:
                            self.assertAlmostEqual(asse_y(py), y, delta=2e-3 * scala_y)


if __name__ == '__main__':
    unittest.main()
