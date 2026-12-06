"""Genera i grafici SVG di grafici-coerenti/ e stampa i valori numerici.

Uso, dalla radice del progetto (richiede soltanto la libreria standard):

    python scripts/genera_grafici.py             riscrive i 18 SVG e stampa i valori
    python scripts/genera_grafici.py --verifica  confronta senza scrivere nulla

Le ultime cifre dipendono dalla libreria matematica della piattaforma.
"""
import math
import sys
import xml.etree.ElementTree as ET
from decimal import Decimal, localcontext
from pathlib import Path

CARTELLA = Path(__file__).resolve().parents[1] / 'grafici-coerenti'
K = 1.42024002658388143162
G = 9.81
L = 8 / math.pi
lo, hi = 0.0, math.pi / 2
for _ in range(80):
    midpoint = (lo + hi) / 2
    if midpoint / math.sin(midpoint) < 4 / math.pi:
        lo = midpoint
    else:
        hi = midpoint
ALPHA = (lo + hi) / 2
R = 1 / math.sin(ALPHA)
CA = math.cos(ALPHA)
# Parametri di tempo minimo nelle due famiglie, a parità di estremi (tests/riferimento.py li ricava).
K_MIN = 1.532366944047892
ALPHA_MIN = 1.243324375156368
NS = {'s': 'http://www.w3.org/2000/svg'}


def arc_parabola(x):
    return .5 * (x * math.sqrt(1 + K*K*x*x) + math.asinh(K*x)/K
                 + math.sqrt(1+K*K) + math.asinh(K)/K)


def delta_circle(beta):
    return max(0.0, 2 * math.sin((ALPHA+beta)/2) * math.sin((ALPHA-beta)/2))


def circle_values(beta):
    delta = delta_circle(beta)
    v = math.sqrt(2*G*R*delta)
    return [R*(beta+ALPHA), v, -G*math.sin(beta), 2*G*delta,
            -G*math.cos(beta)*v/R, -G*v/R*(3*math.cos(beta)-2*CA),
            -3*G*math.sin(beta)*v/R, -2*G*math.sin(beta)*v/R]


def values(curve, phi):
    c, q = math.cos(phi), math.sin(phi)
    if curve == 0:
        return [4/math.pi*(1-c), 2*math.sqrt(G/math.pi)*q, G*c, G*q,
                -G*math.sqrt(math.pi*G)/2*q, -G*math.sqrt(math.pi*G)*q,
                G*math.sqrt(math.pi*G)*c, G*math.sqrt(math.pi*G)/2*c]
    if curve == 1:
        d = 1+K*K*c*c
        return [arc_parabola(-c), math.sqrt(G*K)*q, G*K*c/math.sqrt(d),
                G*K*K*q*q/d**1.5, -(G*K)**1.5*q/d**2,
                -(G*K)**1.5*(1+K*K)*q/d**3,
                3*G*K*K*math.sqrt(G*K)*(1+K*K)*q*c/d**3,
                G*K*K*math.sqrt(G*K)*q*c*(2+K*K*(3-c*c))/d**3]
    return circle_values(-ALPHA*c)


def dt_dphi(curve, phi):
    if curve == 0:
        return 2/math.sqrt(math.pi*G)
    if curve == 1:
        return math.sqrt(1+K*K*math.cos(phi)**2)/math.sqrt(G*K)
    if phi == 0 or phi == math.pi:
        return R*math.sqrt(ALPHA/G)
    # La fattorizzazione evita la cancellazione in cos(beta)-cos(alpha).
    delta = 2 * math.sin(ALPHA*math.sin(phi/2)**2) * math.sin(ALPHA*math.cos(phi/2)**2)
    return R*ALPHA*math.sin(phi)/math.sqrt(2*G*R*delta)


def simpson_time(curve, n):
    h = math.pi/n
    return h/3*(dt_dphi(curve, 0)+dt_dphi(curve, math.pi)
                + sum((4 if i % 2 else 2)*dt_dphi(curve, i*h) for i in range(1, n)))


def tempo_minimo_parabola(k, n=2000):
    h = math.pi/n
    f = lambda phi: math.sqrt((1+k*k*math.cos(phi)**2)/(G*k))
    return h/3*(f(0)+f(math.pi)+sum((4 if i % 2 else 2)*f(i*h) for i in range(1, n)))


def tempo_minimo_circonferenza(alfa, n=2000):
    h = math.pi/n

    def f(phi):
        if phi == 0 or phi == math.pi:
            return alfa/math.sqrt(alfa*math.sin(alfa)/2)
        delta = 2 * math.sin(alfa*math.sin(phi/2)**2) * math.sin(alfa*math.cos(phi/2)**2)
        return alfa*math.sin(phi)/math.sqrt(delta)

    return math.sqrt(1/math.sin(alfa)/(2*G))*h/3*(
        f(0)+f(math.pi)+sum((4 if i % 2 else 2)*f(i*h) for i in range(1, n)))


def validate_math():
    # I parametri di tempo minimo sono un minimo locale del tempo di discesa e lo rendono
    # stazionario: la derivata (differenza centrata) è nulla entro 1e-7, cioè il parametro
    # è esatto entro circa 1e-6.
    for tempo, centro in ((tempo_minimo_parabola, K_MIN), (tempo_minimo_circonferenza, ALPHA_MIN)):
        assert tempo(centro) < tempo(centro-1e-3) and tempo(centro) < tempo(centro+1e-3)
        assert abs((tempo(centro+1e-4)-tempo(centro-1e-4))/2e-4) < 1e-7
    assert math.isclose(2*R*ALPHA, L, rel_tol=1e-14)
    for curve in range(3):
        first, last = values(curve, 0), values(curve, math.pi)
        assert abs(first[0]) < 1e-13 and abs(last[0]-L) < 1e-13
        assert abs(first[1]) < 1e-13 and abs(last[1]) < 1e-13
        for phi in [.2, .6, 1.3, 1.8, 2.4, 2.9]:
            current = values(curve, phi)
            h = 1e-6
            plus, minus = values(curve, phi+h), values(curve, phi-h)
            time_rate = dt_dphi(curve, phi)
            for index, expected in [(0, current[1]), (1, current[2]), (2, current[4]), (3, current[7])]:
                derivative = (plus[index]-minus[index])/(2*h*time_rate)
                assert math.isclose(derivative, expected, rel_tol=2e-8, abs_tol=2e-8), (curve, index, phi)
            v, at = current[1:3]
            rho = [4/math.pi*math.sin(phi), (1+K*K*math.cos(phi)**2)**1.5/K, R][curve]
            assert math.isclose(current[5], current[4]-v**3/rho**2, rel_tol=1e-12)
            assert math.isclose(current[6], current[7]+v*at/rho, rel_tol=1e-12, abs_tol=1e-10)
            reflected = values(curve, math.pi-phi)
            assert math.isclose(reflected[0], L-current[0], abs_tol=1e-13)
            for index in range(1, 8):
                sign = -1 if index in [2, 6, 7] else 1
                assert math.isclose(reflected[index], sign*current[index], abs_tol=1e-10)
        assert math.isclose(simpson_time(curve, 4000), simpson_time(curve, 8000), abs_tol=2e-12)
    # Controllo dello strappo circolare tramite derivate cartesiane.
    for beta in [-.9, -.4, .3, .8]:
        def acceleration(b):
            row = circle_values(b)
            at, an = row[2:4]
            return (at*math.cos(b)-an*math.sin(b), at*math.sin(b)+an*math.cos(b))
        h = 1e-6
        plus, minus = acceleration(beta+h), acceleration(beta-h)
        row = circle_values(beta)
        jerk = [(plus[i]-minus[i])/(2*h)*row[1]/R for i in range(2)]
        tangent = jerk[0]*math.cos(beta)+jerk[1]*math.sin(beta)
        normal = -jerk[0]*math.sin(beta)+jerk[1]*math.cos(beta)
        assert math.isclose(tangent, row[5], rel_tol=1e-8)
        assert math.isclose(normal, row[6], rel_tol=1e-8)


def data_series():
    n = 12000
    h = math.pi/n
    series = []
    for curve in range(3):
        elapsed = 0.0
        rows = []
        for i in range(n+1):
            phi = i*h
            if i:
                elapsed += h/6*(dt_dphi(curve, phi-h)+4*dt_dphi(curve, phi-h/2)+dt_dphi(curve, phi))
            if i % 15 == 0:
                rows.append((elapsed, values(curve, phi)))
        assert math.isclose(elapsed, simpson_time(curve, 8000), abs_tol=3e-12)
        series.append(rows)
    return series


def xml_text(x, y, value, anchor='middle', size=11, extra=''):
    return f'<text x="{x:.4f}" y="{y:.4f}" text-anchor="{anchor}" font-size="{size}" {extra}>{value}</text>'


def xml_line(x1, y1, x2, y2, color='#b0b0b0', width=.8, extra=''):
    return f'<line x1="{x1:.4f}" y1="{y1:.4f}" x2="{x2:.4f}" y2="{y2:.4f}" stroke="{color}" stroke-width="{width}" {extra}/>'


def make_svg(name, title, mode, index, series):
    points = []
    for rows in series:
        if mode == 'time':
            points.append([(t, row[index]) for t, row in rows])
        elif index == 0:
            points.append([(row[0], t) for t, row in rows])
        else:
            points.append([(row[0], row[index]) for t, row in rows])
    xmax = 1.22 if mode == 'time' else 1.05*L
    xticks = [i*.2 for i in range(7)] if mode == 'time' else [0, .5, 1, 1.5, 2, 2.5]
    if index == 0:
        ylabel = 'Spazio percorso (m)' if mode == 'time' else 'Tempo (s)'
        ymin, ymax, yticks = (-.06, 2.7, [0, .5, 1, 1.5, 2, 2.5]) if mode == 'time' else (-.03, 1.3, [0, .25, .5, .75, 1, 1.25])
    elif index == 1:
        ylabel, ymin, ymax, yticks = 'Velocità (m/s)', -.1, 4.1, [0, 1, 2, 3, 4]
    elif index == 2:
        ylabel, ymin, ymax, yticks = 'Accelerazione tangenziale (m/s²)', -10.5, 10.5, [-10, -5, 0, 5, 10]
    elif index == 3:
        ylabel, ymin, ymax, yticks = 'Accelerazione normale (m/s²)', -.5, 20.5, [0, 5, 10, 15, 20]
    elif index == 4:
        ylabel, ymin, ymax, yticks = 'Strappo scalare (m/s³)', -61.5, 1.5, [-60, -45, -30, -15, 0]
    elif index == 5:
        ylabel, ymin, ymax, yticks = 'Strappo tangenziale (m/s³)', -184.5, 4.5, [-180, -135, -90, -45, 0]
    else:
        ylabel = 'Strappo normale (m/s³)' if index == 6 else "Derivata accelerazione normale (m/s³)"
        bound = 20*math.ceil(max(abs(y) for rows in points for x, y in rows)/20)
        ymin, ymax = -1.05*bound, 1.05*bound
        yticks = [-bound, -bound/2, 0, bound/2, bound]
    X = lambda x: 92.16+426.24*x/xmax
    Y = lambda y: 270-226.8*(y-ymin)/(ymax-ymin)
    nota = '' if mode == 'time' and index else " Lo spazio è la lunghezza d'arco percorsa, non la coordinata orizzontale."
    parts = ['<?xml version="1.0" encoding="utf-8"?>', '<svg xmlns="http://www.w3.org/2000/svg" width="576pt" height="360pt" viewBox="0 0 576 360">',
             f'<title>{title}</title>',
             f'<desc>{title}. Confronto tra brachistocrona, parabola e arco inferiore di circonferenza da A=(-1,0) m a B=(1,0) m; lunghezza comune 8/pi m, g=9.81 m/s^2; partenza da fermo, senza attrito. Ogni curva termina al primo arrivo in B.{nota}</desc>',
             '<rect width="576" height="360" fill="white"/>', '<g font-family="DejaVu Sans, Arial, sans-serif" fill="black">', xml_text(305.28, 25.2, title, size=13.2)]
    for x in xticks:
        label = f'{x:.1f}' if mode == 'time' else f'{x:g}'
        parts += [xml_line(X(x), 43.2, X(x), 270, extra='opacity=".22"'), xml_line(X(x), 270, X(x), 273.5, color='black'), xml_text(X(x), 285.36, label)]
    for y in yticks:
        parts += [xml_line(92.16, Y(y), 518.4, Y(y), extra='opacity=".22"'), xml_line(88.66, Y(y), 92.16, Y(y), color='black'), xml_text(85.16, Y(y)+4.18, f'{y:g}'.replace('-', '−'), anchor='end')]
    parts += [xml_line(92.16, Y(0), 518.4, Y(0), color='#777777'), '<rect x="92.16" y="43.2" width="426.24" height="226.8" fill="none" stroke="black" stroke-width=".8"/>']
    for rows, color in zip(points, ['#1f77b4', '#ff7f0e', '#2ca02c']):
        assert all(43.2-1e-9 <= Y(y) <= 270+1e-9 and 92.16-1e-9 <= X(x) <= 518.4 for x, y in rows), name
        d = 'M '+' L '.join(f'{X(x):.4f} {Y(y):.4f}' for x, y in rows)
        parts.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="2" stroke-linejoin="round"/>')
    xlabel = 'Tempo (s)' if mode == 'time' else 'Spazio percorso s (m)'
    parts += [xml_text(305.28, 300, xlabel), xml_text(33, 156.6, ylabel, extra='transform="rotate(-90 33 156.6)"')]
    for x, label, color in [(94, 'Brachistocrona', '#1f77b4'), (247, 'Parabola', '#ff7f0e'), (361, 'Circonferenza', '#2ca02c')]:
        parts += [xml_line(x, 323, x+25, 323, color=color, width=2), xml_text(x+33, 327, label, anchor='start')]
    parts += [xml_text(288, 351, 'Lunghezza comune: 8/π m', size=10), '</g></svg>']
    svg = '\n'.join(parts)+'\n'
    root = ET.fromstring(svg)
    assert len(root.findall('.//s:path', NS)) == 3
    return svg


NOMI = ['spazio', 'velocita', 'accelerazione', 'accelerazione-normale', 'strappo-tangenziale',
        'strappo-vettoriale-tangenziale', 'strappo-normale', 'derivata-accelerazione-normale']
TITOLI = {
    'time': ['Spazio percorso nel tempo', 'Velocità nel tempo', 'Accelerazione tangenziale nel tempo',
             'Accelerazione normale nel tempo', 'Strappo scalare nel tempo'],
    'space': ['Tempo trascorso nello spazio percorso', 'Velocità nello spazio percorso',
              'Accelerazione tangenziale nello spazio percorso',
              'Accelerazione normale nello spazio percorso', 'Strappo scalare nello spazio percorso'],
}
COMUNI = ['Strappo vettoriale: componente tangenziale', 'Strappo vettoriale: componente normale',
          "Derivata dell'accelerazione normale"]


def grafici_telemetria(series):
    for mode, suffisso, contesto in [('time', 'tempo', 'nel tempo'),
                                     ('space', 'spazio', 'nello spazio percorso')]:
        titoli = TITOLI[mode] + [titolo + ' ' + contesto for titolo in COMUNI]
        for index, (nome, titolo) in enumerate(zip(NOMI, titoli)):
            if mode == 'space' and index == 0:
                nome = 'tempo'
            file = f'{nome}-{suffisso}.svg'
            yield file, make_svg(file, titolo, mode, index, series)


def geometria():
    """Le tre traiettorie di pari lunghezza, con la stessa scala sui due assi."""
    return disegna_geometria(
        'Geometria delle traiettorie',
        'Traiettorie da A=(-1, 0) a B=(1, 0): '
        'brachistocrona (blu), parabola (arancione), arco inferiore di circonferenza (verde). '
        'Raggio circolare R=1/sin(alpha), alpha/sin(alpha)=4/pi. Lunghezza comune esatta 8/pi. '
        'Assi con la stessa scala.',
        K, ALPHA, 'Lunghezza comune: 8/π m')


def geometria_tempo_minimo():
    """Brachistocrona e le due curve che minimizzano il tempo di discesa nelle loro famiglie."""
    return disegna_geometria(
        'Geometria delle traiettorie di tempo minimo',
        'Traiettorie da A=(-1, 0) a B=(1, 0): '
        'brachistocrona (blu), parabola di tempo minimo (arancione), '
        'arco inferiore di circonferenza di tempo minimo (verde). '
        'Raggio circolare R=1/sin(alpha). Assi con la stessa scala.',
        K_MIN, ALPHA_MIN, 'Parabola e circonferenza di tempo minimo')


def disegna_geometria(titolo, descrizione, k, alfa, piede):
    raggio = 1 / math.sin(alfa)
    ca = math.cos(alfa)
    scala = 426 / 2.6
    y0 = 67 + .17 * scala
    X = lambda x: 288 + scala * x
    Y = lambda y: y0 - scala * y
    alto, basso = Y(.17), Y(-1.02)
    griglia = 'stroke="#b0b0b0" opacity=".22" />'

    def testo(x, y, valore, ancora='middle', corpo=11):
        return f'<text x="{x:.4f}" y="{y:.4f}" text-anchor="{ancora}" font-size="{corpo}">{valore}</text>'

    def segmento(x1, y1, x2, y2, stile):
        return f'<line x1="{x1:.4f}" y1="{y1:.4f}" x2="{x2:.4f}" y2="{y2:.4f}" {stile}'

    parti = [
        "<?xml version='1.0' encoding='utf-8'?>",
        '<svg xmlns="http://www.w3.org/2000/svg" width="576pt" height="360pt" viewBox="0 0 576 360">',
        f'<title>{titolo}</title><desc>{descrizione}</desc>',
        '<rect width="576" height="360" fill="white" />',
        '<g font-family="DejaVu Sans, Arial, sans-serif" fill="#000">',
        testo(288, 31, titolo, corpo=13.2),
    ]
    # Le etichette -1 e 1 stanno all'esterno degli estremi, per non essere coperte.
    for x, etichetta, scarto, ancora in [(-1, '−1', -12, 'end'), (-.5, '−0.5', 0, 'middle'),
                                         (0, '0', 0, 'middle'), (.5, '0.5', 0, 'middle'),
                                         (1, '1', 12, 'start')]:
        parti.append(segmento(X(x), basso, X(x), alto, griglia))
        parti.append(testo(X(x) + scarto, y0 + 17, etichetta, ancora))
    for y, etichetta in [(-1, '−1'), (-.75, '−0.75'), (-.5, '−0.5'), (-.25, '−0.25'), (0, None)]:
        parti.append(segmento(75, Y(y), 501, Y(y), griglia))
        if etichetta:
            parti.append(testo(280, Y(y) + 4, etichetta, 'end'))
    parti.append(segmento(75, y0, 501, y0, 'stroke="black" />'))
    parti.append(segmento(288, basso, 288, alto, 'stroke="black" />'))

    cicloide = [(-1 + (a - math.sin(a)) / math.pi, -(1 - math.cos(a)) / math.pi)
                for a in (2 * math.pi * i / 800 for i in range(801))]
    parabola = [(x, k * (x * x - 1) / 2) for x in (-1 + 2 * i / 800 for i in range(801))]
    cerchio = [(raggio * math.sin(b), raggio * (ca - math.cos(b)))
               for b in (-alfa + 2 * alfa * i / 1200 for i in range(1201))]
    tracciati = [
        '<path d="M ' + ' L '.join(f'{X(x):.4f} {Y(y):.4f}' for x, y in punti)
        + f'" fill="none" stroke="{colore}" stroke-width="2" />'
        for punti, colore in zip([cicloide, parabola, cerchio], ['#1f77b4', '#ff7f0e', '#2ca02c'])
    ]
    parti += tracciati[:2]
    parti.append(tracciati[2] + f'<circle cx="{X(-1):.4f}" cy="{y0:.4f}" r="3" />')
    parti += [
        testo(X(-1), y0 - 12, 'A (−1, 0)'),
        f'<circle cx="{X(1):.4f}" cy="{y0:.4f}" r="3" />',
        testo(X(1), y0 - 12, 'B (1, 0)'),
        testo(513, y0 + 4, 'X'),
        testo(298, 71, 'Y', 'start'),
        '<line x1="94" y1="315" x2="119" y2="315" stroke="#1f77b4" stroke-width="2" />',
        testo(127, 319, 'Brachistocrona', 'start').replace('x="127.0000"', 'x="127"'),
        '<line x1="247" y1="315" x2="272" y2="315" stroke="#ff7f0e" stroke-width="2" />',
        testo(280, 319, 'Parabola', 'start').replace('x="280.0000"', 'x="280"'),
        '<line x1="361" y1="315" x2="386" y2="315" stroke="#2ca02c" stroke-width="2" />'
        '<text x="394" y="319" text-anchor="start" font-size="11">Circonferenza</text>'
        + testo(288, 351, piede, corpo=10),
        '</g></svg>',
    ]
    return chr(10).join(parti)


def grafici(series):
    yield 'geometria.svg', geometria()
    yield 'geometria-tempo-minimo.svg', geometria_tempo_minimo()
    yield from grafici_telemetria(series)


def kappa_decimale(cifre=60):
    """Radice di sqrt(1+k^2) + arsinh(k)/k = 8/pi in aritmetica decimale."""
    with localcontext() as contesto:
        contesto.prec = cifre + 20
        return _radice_kappa(cifre)


def _radice_kappa(cifre):
    def arcotangente_inverso(n):
        potenza = somma = Decimal(1) / n
        k = 1
        while abs(potenza) > Decimal(10) ** -(cifre + 15):
            potenza *= -Decimal(1) / (n * n)
            k += 2
            somma += potenza / k
        return somma

    pi = 16 * arcotangente_inverso(5) - 4 * arcotangente_inverso(239)
    basso, alto = Decimal('1.4'), Decimal('1.45')
    for _ in range(int(cifre * 3.4) + 20):
        medio = (basso + alto) / 2
        radice = (1 + medio * medio).sqrt()
        if radice + (medio + radice).ln() / medio < 8 / pi:
            basso = medio
        else:
            alto = medio
    return str(basso)[:cifre + 1]


def stampa_valori(series, kappa):
    print('kappa  =', kappa)
    print(f'alpha  = {ALPHA:.15f} rad')
    print(f'R      = {R:.15f}')
    print(f'L      = {L:.15f}')
    for nome, rows in zip(['cicloide', 'parabola', 'circonferenza'], series):
        print(f't {nome:<13} = {rows[-1][0]:.9f} s')


def main(argomenti):
    if argomenti not in ([], ['--verifica']):
        raise SystemExit('Uso: python scripts/genera_grafici.py [--verifica]')
    kappa = kappa_decimale()
    assert float(kappa) == K
    validate_math()
    series = data_series()
    diversi = 0
    totale = 0
    for file, testo in grafici(series):
        totale += 1
        percorso = CARTELLA / file
        dati = testo.encode('utf-8')
        if not argomenti:
            percorso.write_bytes(dati)
        elif not percorso.is_file() or percorso.read_bytes().replace(bytes([13, 10]), bytes([10])) != dati:
            print('diverso:', file)
            diversi += 1
    stampa_valori(series, kappa)
    print(f'grafici: {totale}, diversi: {diversi}' if argomenti else f'grafici scritti: {totale}')
    return 1 if diversi else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
