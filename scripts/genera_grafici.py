"""Genera i grafici SVG di grafici-coerenti/ e stampa i valori numerici.

Uso, dalla radice del progetto (richiede soltanto la libreria standard):

    python scripts/genera_grafici.py             riscrive gli SVG e stampa i valori
    python scripts/genera_grafici.py --verifica  confronta senza scrivere nulla

Le ultime cifre dipendono dalla libreria matematica della piattaforma.
"""
import math
import sys
import xml.etree.ElementTree as ET
from decimal import Decimal, localcontext
from pathlib import Path

CARTELLA = Path(__file__).resolve().parents[1] / 'grafici-coerenti'
G = 9.81
L = 8 / math.pi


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


KAPPA_CIFRE = kappa_decimale()
K = float(KAPPA_CIFRE)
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


def _rapporto_integrali(coppia, estremo, n=2000):
    """Integrale della seconda funzione di coppia diviso per quello della prima, da 0 a estremo."""
    h = estremo / n
    primo = secondo = 0.0
    for i in range(n + 1):
        peso = 1 if i in (0, n) else (4 if i % 2 else 2)
        f, g = coppia(i * h)
        primo += peso * f
        secondo += peso * g
    return secondo / primo


def parabola_derivata_log_tempo(k):
    """Derivata di ln t rispetto a k: negativa sotto il minimo e positiva sopra."""
    # t è proporzionale a k^(-1/2) per l'integrale da 0 a pi di sqrt(1 + k^2 cos^2(phi)).
    def coppia(phi):
        coseno_quadro = math.cos(phi) ** 2
        f = math.sqrt(1 + k * k * coseno_quadro)
        return f, k * coseno_quadro / f

    return -1 / (2 * k) + _rapporto_integrali(coppia, math.pi)


def circonferenza_derivata_log_tempo(alfa):
    """Derivata di ln t rispetto ad alfa: negativa sotto il minimo e positiva sopra."""
    # t è proporzionale a sin(alfa)^(-1/2) per l'integrale da 0 a pi/2 di
    # (1 - m sin^2(u))^(-1/2), con m = sin^2(alfa/2) e dm/dalfa = sin(alfa)/2.
    m = math.sin(alfa / 2) ** 2

    def coppia(u):
        seno_quadro = math.sin(u) ** 2
        f = 1 / math.sqrt(1 - m * seno_quadro)
        return f, math.sin(alfa) / 4 * seno_quadro * f ** 3

    return -1 / (2 * math.tan(alfa)) + _rapporto_integrali(coppia, math.pi / 2)


def _zero_crescente(funzione, basso, alto):
    """Zero per bisezione di una funzione negativa in basso e positiva in alto."""
    assert funzione(basso) < 0 < funzione(alto), (basso, alto)
    for _ in range(60):
        medio = (basso + alto) / 2
        valore = funzione(medio)
        assert math.isfinite(valore), medio
        if valore < 0:
            basso = medio
        else:
            alto = medio
    return (basso + alto) / 2


# Parametri di tempo minimo nelle due famiglie, a parità di estremi.
K_MIN = _zero_crescente(parabola_derivata_log_tempo, 0.5, 4)
ALPHA_MIN = _zero_crescente(circonferenza_derivata_log_tempo, 0.3, 1.5)
NS = {'s': 'http://www.w3.org/2000/svg'}


# Le leggi dipendono dai soli parametri della parabola (k) e dell'arco (alpha, con
# raggio 1/sin(alpha)): le stesse formule valgono per le curve di pari lunghezza
# (K, ALPHA) e per quelle di tempo minimo (K_MIN, ALPHA_MIN).
def arc_parabola(x, k=K):
    return .5 * (x * math.sqrt(1 + k*k*x*x) + math.asinh(k*x)/k
                 + math.sqrt(1+k*k) + math.asinh(k)/k)


def delta_circle(beta, alpha=ALPHA):
    return max(0.0, 2 * math.sin((alpha+beta)/2) * math.sin((alpha-beta)/2))


def circle_values(beta, alpha=ALPHA):
    raggio = 1 / math.sin(alpha)
    delta = delta_circle(beta, alpha)
    v = math.sqrt(2*G*raggio*delta)
    return [raggio*(beta+alpha), v, -G*math.sin(beta), 2*G*delta,
            -G*math.cos(beta)*v/raggio, -G*v/raggio*(3*math.cos(beta)-2*math.cos(alpha)),
            -3*G*math.sin(beta)*v/raggio, -2*G*math.sin(beta)*v/raggio]


def values(curve, phi, k=K, alpha=ALPHA):
    c, q = math.cos(phi), math.sin(phi)
    if curve == 0:
        return [4/math.pi*(1-c), 2*math.sqrt(G/math.pi)*q, G*c, G*q,
                -G*math.sqrt(math.pi*G)/2*q, -G*math.sqrt(math.pi*G)*q,
                G*math.sqrt(math.pi*G)*c, G*math.sqrt(math.pi*G)/2*c]
    if curve == 1:
        d = 1+k*k*c*c
        return [arc_parabola(-c, k), math.sqrt(G*k)*q, G*k*c/math.sqrt(d),
                G*k*k*q*q/d**1.5, -(G*k)**1.5*q/d**2,
                -(G*k)**1.5*(1+k*k)*q/d**3,
                3*G*k*k*math.sqrt(G*k)*(1+k*k)*q*c/d**3,
                G*k*k*math.sqrt(G*k)*q*c*(2+k*k*(3-c*c))/d**3]
    return circle_values(-alpha*c, alpha)


def dt_dphi(curve, phi, k=K, alpha=ALPHA):
    if curve == 0:
        return 2/math.sqrt(math.pi*G)
    if curve == 1:
        return math.sqrt(1+k*k*math.cos(phi)**2)/math.sqrt(G*k)
    raggio = 1 / math.sin(alpha)
    if phi == 0 or phi == math.pi:
        return raggio*math.sqrt(alpha/G)
    # La fattorizzazione evita la cancellazione in cos(beta)-cos(alpha).
    delta = 2 * math.sin(alpha*math.sin(phi/2)**2) * math.sin(alpha*math.cos(phi/2)**2)
    return raggio*alpha*math.sin(phi)/math.sqrt(2*G*raggio*delta)


def simpson_time(curve, n, k=K, alpha=ALPHA):
    h = math.pi/n
    return h/3*(dt_dphi(curve, 0, k, alpha)+dt_dphi(curve, math.pi, k, alpha)
                + sum((4 if i % 2 else 2)*dt_dphi(curve, i*h, k, alpha) for i in range(1, n)))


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
    verifica_leggi(K, ALPHA, (L, L, L))
    # Curve di tempo minimo: la brachistocrona ha ancora la lunghezza L; parabola e arco,
    # più lunghe, hanno le lunghezze che seguono dai loro parametri.
    lunghezza_parabola = math.sqrt(1+K_MIN**2) + math.asinh(K_MIN)/K_MIN
    verifica_leggi(K_MIN, ALPHA_MIN, (L, lunghezza_parabola, 2*ALPHA_MIN/math.sin(ALPHA_MIN)))


def verifica_leggi(k, alpha, lunghezze):
    """Coerenza delle leggi della brachistocrona, di una parabola (k) e di un arco (alpha)."""
    raggio = 1 / math.sin(alpha)
    for curve in range(3):
        lunghezza = lunghezze[curve]
        first, last = values(curve, 0, k, alpha), values(curve, math.pi, k, alpha)
        assert abs(first[0]) < 1e-13 and abs(last[0]-lunghezza) < 1e-13
        assert abs(first[1]) < 1e-13 and abs(last[1]) < 1e-13
        for phi in [.2, .6, 1.3, 1.8, 2.4, 2.9]:
            current = values(curve, phi, k, alpha)
            h = 1e-6
            plus, minus = values(curve, phi+h, k, alpha), values(curve, phi-h, k, alpha)
            time_rate = dt_dphi(curve, phi, k, alpha)
            for index, expected in [(0, current[1]), (1, current[2]), (2, current[4]), (3, current[7])]:
                derivative = (plus[index]-minus[index])/(2*h*time_rate)
                assert math.isclose(derivative, expected, rel_tol=2e-8, abs_tol=2e-8), (curve, index, phi)
            v, at = current[1:3]
            rho = [4/math.pi*math.sin(phi), (1+k*k*math.cos(phi)**2)**1.5/k, raggio][curve]
            assert math.isclose(current[5], current[4]-v**3/rho**2, rel_tol=1e-12)
            assert math.isclose(current[6], current[7]+v*at/rho, rel_tol=1e-12, abs_tol=1e-10)
            reflected = values(curve, math.pi-phi, k, alpha)
            assert math.isclose(reflected[0], lunghezza-current[0], abs_tol=1e-13)
            for index in range(1, 8):
                sign = -1 if index in [2, 6, 7] else 1
                assert math.isclose(reflected[index], sign*current[index], abs_tol=1e-10)
        assert math.isclose(simpson_time(curve, 4000, k, alpha), simpson_time(curve, 8000, k, alpha),
                            abs_tol=2e-12)
    # Controllo dello strappo circolare tramite derivate cartesiane.
    for beta in [-.9, -.4, .3, .8]:
        def acceleration(b):
            row = circle_values(b, alpha)
            at, an = row[2:4]
            return (at*math.cos(b)-an*math.sin(b), at*math.sin(b)+an*math.cos(b))
        h = 1e-6
        plus, minus = acceleration(beta+h), acceleration(beta-h)
        row = circle_values(beta, alpha)
        jerk = [(plus[i]-minus[i])/(2*h)*row[1]/raggio for i in range(2)]
        tangent = jerk[0]*math.cos(beta)+jerk[1]*math.sin(beta)
        normal = -jerk[0]*math.sin(beta)+jerk[1]*math.cos(beta)
        assert math.isclose(tangent, row[5], rel_tol=1e-8)
        assert math.isclose(normal, row[6], rel_tol=1e-8)


def data_series(k=K, alpha=ALPHA):
    n = 12000
    h = math.pi/n
    series = []
    for curve in range(3):
        elapsed = 0.0
        rows = []
        for i in range(n+1):
            phi = i*h
            if i:
                elapsed += h/6*(dt_dphi(curve, phi-h, k, alpha) + 4*dt_dphi(curve, phi-h/2, k, alpha)
                                + dt_dphi(curve, phi, k, alpha))
            if i % 15 == 0:
                rows.append((elapsed, values(curve, phi, k, alpha)))
        assert math.isclose(elapsed, simpson_time(curve, 8000, k, alpha), abs_tol=3e-12)
        series.append(rows)
    return series


def xml_text(x, y, value, anchor='middle', size=11, extra=''):
    return f'<text x="{x:.4f}" y="{y:.4f}" text-anchor="{anchor}" font-size="{size}" {extra}>{value}</text>'


def xml_line(x1, y1, x2, y2, color='#b0b0b0', width=.8, extra=''):
    return f'<line x1="{x1:.4f}" y1="{y1:.4f}" x2="{x2:.4f}" y2="{y2:.4f}" stroke="{color}" stroke-width="{width}" {extra}/>'


def make_svg(name, title, mode, index, series, minimo=False):
    """Un grafico di telemetria; con minimo=True le curve sono quelle di tempo minimo."""
    points = []
    for rows in series:
        if mode == 'time':
            points.append([(t, row[index]) for t, row in rows])
        elif index == 0:
            points.append([(row[0], t) for t, row in rows])
        else:
            points.append([(row[0], row[index]) for t, row in rows])
    # Le curve di tempo minimo sono più lunghe della brachistocrona: l'asse dello spazio si adatta.
    lunghezza = max(rows[-1][1][0] for rows in series) if minimo else L
    xmax = 1.22 if mode == 'time' else 1.05*lunghezza
    xticks = [i*.2 for i in range(7)] if mode == 'time' else [0, .5, 1, 1.5, 2, 2.5]
    if index == 0:
        ylabel = 'Spazio percorso (m)' if mode == 'time' else 'Tempo (s)'
        ymin, ymax, yticks = (-.06, 2.7, [0, .5, 1, 1.5, 2, 2.5]) if mode == 'time' else (-.03, 1.3, [0, .25, .5, .75, 1, 1.25])
    elif index == 1:
        ylabel, ymin, ymax, yticks = 'Velocità (m/s)', -.1, 4.1, [0, 1, 2, 3, 4]
    elif index == 2:
        ylabel, ymin, ymax, yticks = 'Accelerazione tangenziale (m/s²)', -10.5, 10.5, [-10, -5, 0, 5, 10]
    elif index == 3:
        ylabel = 'Accelerazione normale (m/s²)'
        ymin, ymax, yticks = (-.5, 25.5, [0, 5, 10, 15, 20, 25]) if minimo else (-.5, 20.5, [0, 5, 10, 15, 20])
    elif index == 4:
        ylabel, ymin, ymax, yticks = 'Strappo scalare (m/s³)', -61.5, 1.5, [-60, -45, -30, -15, 0]
    elif index == 5:
        ylabel = 'Strappo tangenziale (m/s³)'
        ymin, ymax, yticks = ((-205, 5, [-200, -150, -100, -50, 0]) if minimo
                              else (-184.5, 4.5, [-180, -135, -90, -45, 0]))
    else:
        ylabel = 'Strappo normale (m/s³)' if index == 6 else "Derivata accelerazione normale (m/s³)"
        bound = 20*math.ceil(max(abs(y) for rows in points for x, y in rows)/20)
        ymin, ymax = -1.05*bound, 1.05*bound
        yticks = [-bound, -bound/2, 0, bound/2, bound]
    X = lambda x: 92.16+426.24*x/xmax
    Y = lambda y: 270-226.8*(y-ymin)/(ymax-ymin)
    nota = '' if mode == 'time' and index else " Lo spazio è la lunghezza d'arco percorsa, non la coordinata orizzontale."
    if minimo:
        confronto = ("Confronto tra la brachistocrona (lunghezza 8/pi m) e la parabola e l'arco inferiore "
                     'di circonferenza di tempo di discesa minimo, ciascuno con la propria lunghezza, '
                     'da A=(-1,0) m a B=(1,0) m; g=9.81 m/s^2')
    else:
        confronto = ('Confronto tra brachistocrona, parabola e arco inferiore di circonferenza '
                     'da A=(-1,0) m a B=(1,0) m; lunghezza comune 8/pi m, g=9.81 m/s^2')
    parts = ['<?xml version="1.0" encoding="utf-8"?>', '<svg xmlns="http://www.w3.org/2000/svg" width="576pt" height="360pt" viewBox="0 0 576 360">',
             f'<title>{title}</title>',
             f'<desc>{title}. {confronto}; partenza da fermo, senza attrito. Ogni curva termina al primo arrivo in B.{nota}</desc>',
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
    piede = 'Parabola e circonferenza di tempo minimo' if minimo else 'Lunghezza comune: 8/π m'
    parts += [xml_text(288, 351, piede, size=10), '</g></svg>']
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


# Prefisso dei file di telemetria delle curve di tempo minimo.
PREFISSO_MINIMO = 'tempo-minimo-'


def grafici_telemetria(series, minimo=False):
    for mode, suffisso, contesto in [('time', 'tempo', 'nel tempo'),
                                     ('space', 'spazio', 'nello spazio percorso')]:
        titoli = TITOLI[mode] + [titolo + ' ' + contesto for titolo in COMUNI]
        for index, (nome, titolo) in enumerate(zip(NOMI, titoli)):
            if mode == 'space' and index == 0:
                nome = 'tempo'
            file = f'{PREFISSO_MINIMO if minimo else ""}{nome}-{suffisso}.svg'
            yield file, make_svg(file, titolo, mode, index, series, minimo)


# --- Telemetria in funzione della coordinata orizzontale x ---------------------------------
# Grafici x-*.svg e x-tempo-minimo-*.svg. La variabile indipendente è x, non lo spazio
# percorso; i punti sono presi in x = -cos(phi), con phi equispaziato, così sono più fitti
# agli estremi, dove le funzioni variano in fretta (la cicloide ha tangente verticale).
PREFISSO_X = 'x-'
COLORE_CATENARIA = '#9467bd'


def scala_catenaria():
    """Scala a della catenaria con A=(-1,0), B=(1,0) e lunghezza 8/pi: a sinh(1/a) = 4/pi."""
    basso, alto = 0.3, 3.0
    for _ in range(100):
        medio = (basso + alto) / 2
        if medio * math.sinh(1 / medio) > 4 / math.pi:  # la funzione decresce con a
            basso = medio
        else:
            alto = medio
    return (basso + alto) / 2


A_CAT = scala_catenaria()


def theta_meno_seno(t):
    # Serie dove la sottrazione perderebbe cifre.
    if t < .1:
        return t ** 3 / 6 * (1 - t * t / 20 * (1 - t * t / 42))
    return t - math.sin(t)


def theta_da_x(x):
    """Parametro theta della cicloide nel punto di ascissa x: theta - sin(theta) = pi (x + 1).

    Nella seconda metà, dove l'equazione è mal condizionata (cuspide in B), si usa la simmetria
    theta(x) = 2 pi - theta(-x).
    """
    if x > 0:
        return 2 * math.pi - theta_da_x(-x)
    obiettivo = math.pi * (x + 1)
    basso, alto = 0.0, 2 * math.pi
    for _ in range(100):
        medio = (basso + alto) / 2
        if theta_meno_seno(medio) < obiettivo:
            basso = medio
        else:
            alto = medio
    return (basso + alto) / 2


def seno_cardinale(z):
    return math.sinh(z) / z if z > 1e-6 else 1 + z * z / 6


def leggi_x(curva, x, p=None):
    """Spazio percorso, velocità, accelerazioni e strappi in funzione di x, con x tra -1 e 1.

    curva 0: cicloide; 1: parabola di coefficiente p; 2: arco di semiangolo p;
    3: catenaria di scala p. Ritorna (s, v, at, an, js, jt, jn, qn).
    """
    if curva == 0:
        theta = theta_da_x(x)
        q, c = math.sin(theta / 2), math.cos(theta / 2)
        w = G * math.sqrt(math.pi * G)
        return (8 / math.pi * math.sin(theta / 4) ** 2, 2 * math.sqrt(G / math.pi) * q,
                G * c, G * q, -w / 2 * q, -w * q, w * c, w / 2 * c)
    if curva == 1:
        k = p
        d = 1 + k * k * x * x
        u = math.sqrt((1 - x) * (1 + x))
        return (arc_parabola(x, k), math.sqrt(G * k) * u, -G * k * x / math.sqrt(d),
                G * k * k * u * u / d ** 1.5, -(G * k) ** 1.5 * u / d ** 2,
                -(G * k) ** 1.5 * (1 + k * k) * u / d ** 3,
                -3 * G * k * k * math.sqrt(G * k) * (1 + k * k) * x * u / d ** 3,
                -G * k * k * math.sqrt(G * k) * x * u * (2 + k * k * (3 - x * x)) / d ** 3)
    if curva == 2:
        sa, ca = math.sin(p), math.cos(p)
        c = math.sqrt(1 - (x * sa) ** 2)
        # cos(beta) - cos(alpha) senza la cancellazione agli estremi.
        delta = sa * sa * (1 - x) * (1 + x) / (c + ca)
        v = math.sqrt(2 * G * delta / sa)
        return ((math.asin(x * sa) + p) / sa, v, -G * x * sa, 2 * G * delta, -G * sa * v * c,
                -G * sa * v * (3 * c - 2 * ca), -3 * G * sa * sa * v * x, -2 * G * sa * sa * v * x)
    a = p
    ch, sh = math.cosh(x / a), math.sinh(x / a)
    # cosh(1/a) - cosh(x/a) senza la cancellazione agli estremi.
    gamma = 2 * math.sinh((1 - x) / (2 * a)) * math.sinh((1 + x) / (2 * a))
    v = math.sqrt(2 * G * a * gamma)
    return (a * (sh + math.sinh(1 / a)), v, -G * sh / ch, 2 * G * gamma / ch ** 2,
            -G * v / (a * ch ** 3), -G * v * (ch + 2 * gamma) / (a * ch ** 4),
            -G * v * sh * (3 * ch + 4 * gamma) / (a * ch ** 4),
            -2 * G * v * sh * (ch + 2 * gamma) / (a * ch ** 4))


def dt_dphi_x(curva, phi, p=None):
    """dt/dphi lungo la curva con x = -cos(phi); finito agli estremi (curve 1, 2 e 3)."""
    if curva == 1:
        return math.sqrt((1 + p * p * math.cos(phi) ** 2) / (G * p))
    if curva == 2:
        sa, ca = math.sin(p), math.cos(p)
        c = math.sqrt(1 - (math.cos(phi) * sa) ** 2)
        return math.sqrt(c + ca) / (c * math.sqrt(2 * G * sa))
    ch = math.cosh(math.cos(phi) / p)
    return (math.sqrt(p / G) * ch
            / math.sqrt(seno_cardinale(math.sin(phi / 2) ** 2 / p)
                        * seno_cardinale(math.cos(phi / 2) ** 2 / p)))


def serie_x(curva, p=None, n=6000, ogni=15):
    """Righe (x, tempo trascorso, leggi_x) con x = -cos(phi), phi = pi i / n, ogni `ogni` passi."""
    h = math.pi / n
    trascorso = 0.0
    righe = []
    for i in range(n + 1):
        phi = i * h
        if i and curva:
            trascorso += h / 6 * (dt_dphi_x(curva, phi - h, p) + 4 * dt_dphi_x(curva, phi - h / 2, p)
                                  + dt_dphi_x(curva, phi, p))
        if i % ogni == 0:
            x = -math.cos(phi)
            tempo = theta_da_x(x) / math.sqrt(math.pi * G) if curva == 0 else trascorso
            righe.append((x, tempo, leggi_x(curva, x, p)))
    return righe


def verifica_leggi_x():
    """Coerenza delle leggi in x: derivate numeriche, simmetrie, lunghezze e tempi di arrivo."""
    casi = [(0, None, 8 / math.pi), (1, K, None), (2, ALPHA, 8 / math.pi), (3, A_CAT, 8 / math.pi),
            (1, K_MIN, None), (2, ALPHA_MIN, None)]
    for curva, p, lunghezza in casi:
        if curva == 1:
            lunghezza = math.sqrt(1 + p * p) + math.asinh(p) / p
        if curva == 2 and p == ALPHA_MIN:
            lunghezza = 2 * p / math.sin(p)
        assert abs(leggi_x(curva, -1, p)[0]) < 1e-12
        assert abs(leggi_x(curva, 1, p)[0] - lunghezza) < 1e-12, (curva, p)
        for x in (-.9, -.55, -.2, .15, .4, .85):
            s, v, at, an, js, jt, jn, qn = leggi_x(curva, x, p)
            assert math.isclose(leggi_x(curva, -x, p)[0], lunghezza - s, abs_tol=1e-12)
            riflessa = leggi_x(curva, -x, p)
            for indice in range(1, 8):
                segno = -1 if indice in (2, 6, 7) else 1
                assert math.isclose(riflessa[indice], segno * leggi_x(curva, x, p)[indice],
                                    rel_tol=1e-7, abs_tol=1e-7), (curva, x, indice)
            h = 1e-6
            piu, meno = leggi_x(curva, x + h, p), leggi_x(curva, x - h, p)
            ds_dx = (piu[0] - meno[0]) / (2 * h)
            derivata = lambda i: (piu[i] - meno[i]) / (2 * h)
            # a_tau = v dv/ds; j_s = v da_tau/ds; q_n = v da_n/ds; ds/dt = v.
            assert math.isclose(v * derivata(1) / ds_dx, at, rel_tol=2e-6, abs_tol=2e-6), (curva, x)
            assert math.isclose(v * derivata(2) / ds_dx, js, rel_tol=2e-6, abs_tol=2e-6), (curva, x)
            assert math.isclose(v * derivata(3) / ds_dx, qn, rel_tol=2e-6, abs_tol=2e-6), (curva, x)
            # Con la curvatura kappa = a_n / v^2: j_tau = j_s - v^3 kappa^2, j_n = q_n + a_tau v kappa.
            assert math.isclose(jt, js - an * an / v, rel_tol=1e-9)
            assert math.isclose(jn, qn + at * an / v, rel_tol=1e-9, abs_tol=1e-9)
        if curva:
            # Il tempo di arrivo, da dt = ds / v, con la derivata numerica di s.
            def integrando(phi):
                x = -math.cos(phi)
                h = 1e-6
                ds_dx = (leggi_x(curva, min(x + h, 1), p)[0] - leggi_x(curva, max(x - h, -1), p)[0]) \
                    / (min(x + h, 1) - max(x - h, -1))
                return ds_dx * math.sin(phi) / leggi_x(curva, x, p)[1]
            n = 2000
            hphi = math.pi / n
            fine = 1e-4  # agli estremi l'integrando ha un limite finito: si valuta poco all'interno
            valori = [integrando(min(max(i * hphi, fine), math.pi - fine)) for i in range(n + 1)]
            tempo = hphi / 3 * (valori[0] + valori[-1]
                                + sum((4 if i % 2 else 2) * valori[i] for i in range(1, n)))
            esatto = serie_x(curva, p)[-1][1]
            assert math.isclose(tempo, esatto, rel_tol=1e-6), (curva, p, tempo, esatto)


def limiti_x(indice, minimo, punti):
    """Estremi, tacche e nome dell'asse verticale del grafico `indice` (0 = spazio, 1 = tempo, ...)."""
    if indice == 0:
        return 'Spazio percorso s (m)', -.06, 2.7, [0, .5, 1, 1.5, 2, 2.5]
    if indice == 1:
        return 'Tempo (s)', -.03, 1.3, [0, .25, .5, .75, 1, 1.25]
    if indice == 2:
        return 'Velocità (m/s)', -.1, 4.1, [0, 1, 2, 3, 4]
    if indice == 3:
        return 'Accelerazione tangenziale (m/s²)', -10.5, 10.5, [-10, -5, 0, 5, 10]
    if indice == 4:
        return (('Accelerazione normale (m/s²)', -.5, 25.5, [0, 5, 10, 15, 20, 25]) if minimo
                else ('Accelerazione normale (m/s²)', -.5, 20.5, [0, 5, 10, 15, 20]))
    if indice == 5:
        return 'Strappo scalare (m/s³)', -61.5, 1.5, [-60, -45, -30, -15, 0]
    if indice == 6:
        return (('Strappo tangenziale (m/s³)', -205, 5, [-200, -150, -100, -50, 0]) if minimo
                else ('Strappo tangenziale (m/s³)', -184.5, 4.5, [-180, -135, -90, -45, 0]))
    legenda = 'Strappo normale (m/s³)' if indice == 7 else 'Derivata accelerazione normale (m/s³)'
    limite = 20 * math.ceil(max(abs(y) for linea in punti for _, y in linea) / 20)
    return legenda, -1.05 * limite, 1.05 * limite, [-limite, -limite / 2, 0, limite / 2, limite]


def grafico_x(titolo, indice, serie, minimo):
    """Un grafico in funzione di x; `serie` ha le righe di serie_x di ogni curva."""
    # Per ogni riga: spazio, tempo, poi le altre sette grandezze.
    punti = [[(x, ([valori[0], tempo] + list(valori[1:]))[indice]) for x, tempo, valori in righe]
             for righe in serie]
    ylabel, ymin, ymax, yticks = limiti_x(indice, minimo, punti)
    xmin, xmax = -1.05, 1.05
    X = lambda x: 92.16 + 426.24 * (x - xmin) / (xmax - xmin)
    Y = lambda y: 270 - 226.8 * (y - ymin) / (ymax - ymin)
    colori = ['#1f77b4', '#ff7f0e', '#2ca02c', COLORE_CATENARIA][:len(serie)]
    if minimo:
        confronto = ("Confronto tra la brachistocrona (lunghezza 8/pi m) e la parabola e l'arco inferiore "
                     'di circonferenza di tempo di discesa minimo, ciascuno con la propria lunghezza, '
                     'da A=(-1,0) m a B=(1,0) m; g=9.81 m/s^2')
        legenda = [(94, 'Brachistocrona'), (247, 'Parabola'), (361, 'Circonferenza')]
        piede = 'Parabola e circonferenza di tempo minimo'
    else:
        confronto = ('Confronto tra brachistocrona, parabola, arco inferiore di circonferenza e catenaria '
                     'da A=(-1,0) m a B=(1,0) m; lunghezza comune 8/pi m, g=9.81 m/s^2')
        legenda = [(60, 'Brachistocrona'), (200, 'Parabola'), (300, 'Circonferenza'), (430, 'Catenaria')]
        piede = 'Lunghezza comune: 8/π m'
    parti = ['<?xml version="1.0" encoding="utf-8"?>',
             '<svg xmlns="http://www.w3.org/2000/svg" width="576pt" height="360pt" viewBox="0 0 576 360">',
             f'<title>{titolo}</title>',
             f'<desc>{titolo}. {confronto}; partenza da fermo, senza attrito. Ogni curva termina in B. '
             "La variabile è la coordinata orizzontale x, non lo spazio percorso.</desc>",
             '<rect width="576" height="360" fill="white"/>',
             '<g font-family="DejaVu Sans, Arial, sans-serif" fill="black">',
             xml_text(305.28, 25.2, titolo, size=13.2)]
    for x in (-1, -.5, 0, .5, 1):
        etichetta = f'{x:g}'.replace('-', '−')
        parti += [xml_line(X(x), 43.2, X(x), 270, extra='opacity=".22"'),
                  xml_line(X(x), 270, X(x), 273.5, color='black'), xml_text(X(x), 285.36, etichetta)]
    for y in yticks:
        parti += [xml_line(92.16, Y(y), 518.4, Y(y), extra='opacity=".22"'),
                  xml_line(88.66, Y(y), 92.16, Y(y), color='black'),
                  xml_text(85.16, Y(y) + 4.18, f'{y:g}'.replace('-', '−'), anchor='end')]
    parti += [xml_line(92.16, Y(0), 518.4, Y(0), color='#777777'),
              '<rect x="92.16" y="43.2" width="426.24" height="226.8" fill="none" stroke="black" stroke-width=".8"/>']
    for linea, colore in zip(punti, colori):
        assert all(43.2 - 1e-9 <= Y(y) <= 270 + 1e-9 and 92.16 - 1e-9 <= X(x) <= 518.4 for x, y in linea), titolo
        d = 'M ' + ' L '.join(f'{X(x):.4f} {Y(y):.4f}' for x, y in linea)
        parti.append(f'<path d="{d}" fill="none" stroke="{colore}" stroke-width="2" stroke-linejoin="round"/>')
    parti += [xml_text(305.28, 300, 'Coordinata orizzontale x (m)'),
              xml_text(33, 156.6, ylabel, extra='transform="rotate(-90 33 156.6)"')]
    for (x, nome), colore in zip(legenda, colori):
        parti += [xml_line(x, 323, x + 25, 323, color=colore, width=2), xml_text(x + 33, 327, nome, anchor='start')]
    parti += [xml_text(288, 351, piede, size=10), '</g></svg>']
    svg = '\n'.join(parti) + '\n'
    assert len(ET.fromstring(svg).findall('.//s:path', NS)) == len(serie)
    return svg


TITOLI_X = ['Spazio percorso in funzione di x', 'Tempo trascorso in funzione di x',
            'Velocità in funzione di x', 'Accelerazione tangenziale in funzione di x',
            'Accelerazione normale in funzione di x', 'Strappo scalare in funzione di x',
            'Strappo vettoriale: componente tangenziale, in funzione di x',
            'Strappo vettoriale: componente normale, in funzione di x',
            "Derivata dell'accelerazione normale in funzione di x"]
NOMI_X = ['spazio', 'tempo'] + NOMI[1:]


def grafici_x():
    verifica_leggi_x()
    uguali = [serie_x(0), serie_x(1, K), serie_x(2, ALPHA), serie_x(3, A_CAT)]
    minimo = [serie_x(0), serie_x(1, K_MIN), serie_x(2, ALPHA_MIN)]
    for prefisso, serie, e_minimo in ((PREFISSO_X, uguali, False), (PREFISSO_X + PREFISSO_MINIMO, minimo, True)):
        for indice, (nome, titolo) in enumerate(zip(NOMI_X, TITOLI_X)):
            yield f'{prefisso}{nome}.svg', grafico_x(titolo, indice, serie, e_minimo)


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


def grafici(series, series_minimo, series_catenaria=None):
    yield 'geometria.svg', geometria()
    yield 'geometria-tempo-minimo.svg', geometria_tempo_minimo()
    yield from grafici_telemetria(series)
    yield from grafici_telemetria(series_minimo, minimo=True)
    yield from grafici_catenaria(series_catenaria or data_series_catenaria())
    yield from grafici_x()


def stampa_valori(series, series_minimo):
    print('kappa  =', KAPPA_CIFRE)
    print(f'alpha  = {ALPHA:.15f} rad')
    print(f'R      = {R:.15f}')
    print(f'L      = {L:.15f}')
    for nome, rows in zip(['cicloide', 'parabola', 'circonferenza'], series):
        print(f't {nome:<13} = {rows[-1][0]:.9f} s')
    for nome, rows in zip(['parabola', 'circonferenza'], series_minimo[1:]):
        print(f't {nome} di tempo minimo = {rows[-1][0]:.9f} s, lunghezza {rows[-1][1][0]:.9f} m')


# --- Catenaria ------------------------------------------------------------------------
# Catenaria y = a (cosh(x/a) - cosh(1/a)) fra A=(-1,0) e B=(1,0). Con b = 1/a la lunghezza
# è 2 sinh(b)/b e, ponendo x = -cos(phi), il tempo di discesa è
#   t = sqrt(a/g) * integrale da 0 a pi di cosh(b cos u) / sqrt(S(b sin^2(u/2)) S(b cos^2(u/2))) du,
# con S(z) = sinh(z)/z. Due catenarie: quella con la lunghezza della brachistocrona
# (sinh(b)/b = 4/pi) e quella di tempo minimo.
PREFISSO_CATENARIA = 'catenaria-'
COLORI_CATENARIA = ['#1f77b4', '#9467bd', '#d62728']


def seno_cardinale(z):
    return 1 + z * z / 6 if abs(z) < 1e-4 else math.sinh(z) / z


def _radice_b_catenaria():
    basso, alto = 0.5, 3.0
    for _ in range(100):
        medio = (basso + alto) / 2
        if math.sinh(medio) / medio < 4 / math.pi:
            basso = medio
        else:
            alto = medio
    return (basso + alto) / 2


B_CAT = _radice_b_catenaria()


def catenaria_valori(phi, b):
    """Spazio, velocità, accelerazioni e strappi della catenaria di parametro b, con x = -cos(phi)."""
    a = 1 / b
    c = math.cos(phi)
    corto, lungo = math.sin(phi / 2) ** 2, math.cos(phi / 2) ** 2
    cosh, sinh, tanh = math.cosh(b * c), math.sinh(b * c), math.tanh(b * c)
    # cosh(b) - cosh(b cos(phi)) in forma fattorizzata: niente cancellazione agli estremi.
    v = math.sqrt(4 * G * a * math.sinh(b * corto) * math.sinh(b * lungo))
    raggio = a * cosh * cosh
    at = G * tanh
    js = -G * v / (a * cosh ** 3)
    qn = 2 * v * at / raggio + 2 * v ** 3 * sinh / raggio ** 2
    return [a * (math.sinh(b) - sinh), v, at, v * v / raggio, js, js - v ** 3 / raggio ** 2,
            qn + v * at / raggio, qn]


def catenaria_dt_dphi(phi, b):
    corto, lungo = math.sin(phi / 2) ** 2, math.cos(phi / 2) ** 2
    return math.sqrt(1 / (b * G)) * math.cosh(b * math.cos(phi)) / math.sqrt(
        seno_cardinale(b * corto) * seno_cardinale(b * lungo))


def catenaria_tempo(b, n=2000):
    h = math.pi / n
    return h / 3 * (catenaria_dt_dphi(0, b) + catenaria_dt_dphi(math.pi, b)
                    + sum((4 if i % 2 else 2) * catenaria_dt_dphi(i * h, b) for i in range(1, n)))


def _z_cotangente_iperbolica(z):
    return 1 + z * z / 3 - z ** 4 / 45 if z < 1e-3 else z / math.tanh(z)


def catenaria_derivata_log_tempo(b, n=2000):
    """Derivata di ln t rispetto a b: negativa sotto il minimo e positiva sopra."""
    h = math.pi / n
    totale = derivata = 0.0
    for i in range(n + 1):
        phi = i * h
        c = math.cos(phi)
        corto, lungo = math.sin(phi / 2) ** 2, math.cos(phi / 2) ** 2
        f = math.cosh(b * c) / math.sqrt(seno_cardinale(b * corto) * seno_cardinale(b * lungo))
        d = c * math.tanh(b * c) - ((_z_cotangente_iperbolica(b * corto)
                                     + _z_cotangente_iperbolica(b * lungo)) / b - 2 / b) / 2
        peso = 1 if i in (0, n) else (4 if i % 2 else 2)
        totale += peso * f
        derivata += peso * f * d
    return -1 / (2 * b) + derivata / totale


# Parametro b di tempo minimo.
B_MIN = _zero_crescente(catenaria_derivata_log_tempo, 0.8, 2.5)


def validate_catenaria():
    assert math.isclose(math.sinh(B_CAT) / B_CAT, 4 / math.pi, rel_tol=1e-14)
    # Controllo del residuo: B_MIN è calcolato come zero di questa stessa derivata, quindi la
    # riga non dice se la formula è giusta.
    assert abs(catenaria_derivata_log_tempo(B_MIN)) < 1e-12
    # Controlli sul solo tempo: in B_MIN è minore che ai lati, e la sua differenza centrata
    # conferma la derivata, anche in B_MIN.
    assert catenaria_tempo(B_MIN) < catenaria_tempo(B_MIN - 1e-3)
    assert catenaria_tempo(B_MIN) < catenaria_tempo(B_MIN + 1e-3)
    for b in (B_CAT, B_MIN, 2.0):
        numerica = (math.log(catenaria_tempo(b + 1e-4)) - math.log(catenaria_tempo(b - 1e-4))) / 2e-4
        assert abs(numerica - catenaria_derivata_log_tempo(b)) < 1e-7, b
    for b in (B_CAT, B_MIN):
        a = 1 / b
        lunghezza = 2 * a * math.sinh(b)
        first, last = catenaria_valori(0, b), catenaria_valori(math.pi, b)
        assert abs(first[0]) < 1e-13 and abs(last[0] - lunghezza) < 1e-13
        assert abs(first[1]) < 1e-13 and abs(last[1]) < 1e-13
        for phi in [.2, .6, 1.3, 1.8, 2.4, 2.9]:
            current = catenaria_valori(phi, b)
            h = 1e-6
            plus, minus = catenaria_valori(phi + h, b), catenaria_valori(phi - h, b)
            time_rate = catenaria_dt_dphi(phi, b)
            for index, expected in [(0, current[1]), (1, current[2]), (2, current[4]), (3, current[7])]:
                derivative = (plus[index] - minus[index]) / (2 * h * time_rate)
                assert math.isclose(derivative, expected, rel_tol=2e-8, abs_tol=2e-8), (b, index, phi)
            reflected = catenaria_valori(math.pi - phi, b)
            assert math.isclose(reflected[0], lunghezza - current[0], abs_tol=1e-13)
            for index in range(1, 8):
                sign = -1 if index in [2, 6, 7] else 1
                assert math.isclose(reflected[index], sign * current[index], abs_tol=1e-10)
            # Strappo tramite le derivate cartesiane dell'accelerazione, con i versori della curva.
            def accelerazione(f):
                riga = catenaria_valori(f, b)
                angolo = math.atan(math.sinh(-math.cos(f) * b))
                return (riga[2] * math.cos(angolo) - riga[3] * math.sin(angolo),
                        riga[2] * math.sin(angolo) + riga[3] * math.cos(angolo))
            piu, meno = accelerazione(phi + h), accelerazione(phi - h)
            strappo = [(piu[i] - meno[i]) / (2 * h * time_rate) for i in range(2)]
            angolo = math.atan(math.sinh(-math.cos(phi) * b))
            tangente = strappo[0] * math.cos(angolo) + strappo[1] * math.sin(angolo)
            normale = -strappo[0] * math.sin(angolo) + strappo[1] * math.cos(angolo)
            assert math.isclose(tangente, current[5], rel_tol=1e-7, abs_tol=1e-6), (b, phi)
            assert math.isclose(normale, current[6], rel_tol=1e-7, abs_tol=1e-6), (b, phi)
        assert math.isclose(catenaria_tempo(b, 2000), catenaria_tempo(b, 4000), abs_tol=2e-12)


def _serie_generale(valori, dt_dphi, n=12000):
    h = math.pi / n
    elapsed = 0.0
    rows = []
    for i in range(n + 1):
        phi = i * h
        if i:
            elapsed += h / 6 * (dt_dphi(phi - h) + 4 * dt_dphi(phi - h / 2) + dt_dphi(phi))
        if i % 15 == 0:
            rows.append((elapsed, valori(phi)))
    return rows


def data_series_catenaria():
    """Brachistocrona, catenaria di pari lunghezza e catenaria di tempo minimo."""
    series = [_serie_generale(lambda phi: values(0, phi), lambda phi: dt_dphi(0, phi))]
    for b in (B_CAT, B_MIN):
        rows = _serie_generale(lambda phi, b=b: catenaria_valori(phi, b),
                               lambda phi, b=b: catenaria_dt_dphi(phi, b))
        assert math.isclose(rows[-1][0], catenaria_tempo(b, 8000), abs_tol=3e-12)
        series.append(rows)
    return series


def assi_adatti(minimo, massimo):
    """Estremi dell'asse e tacche con un passo 1, 2, 2.5 o 5 per una potenza di dieci."""
    grezzo = (massimo - minimo) / 5
    potenza = 10 ** math.floor(math.log10(grezzo))
    passo = min(m * potenza for m in (1, 2, 2.5, 5, 10) if m * potenza >= grezzo - 1e-12)
    prima, ultima = math.floor(minimo / passo + 1e-9), math.ceil(massimo / passo - 1e-9)
    primo, ultimo = prima * passo, ultima * passo
    margine = .02 * (ultimo - primo)
    # Multipli interi del passo: lo zero è esatto e le etichette non portano errori di arrotondamento.
    tacche = [(prima + i) * passo for i in range(ultima - prima + 1)]
    return primo - margine, ultimo + margine, tacche


def make_svg_catenaria(title, mode, index, series):
    """Un grafico di telemetria di brachistocrona, catenaria e catenaria di tempo minimo."""
    points = []
    for rows in series:
        if mode == 'time':
            points.append([(t, row[index]) for t, row in rows])
        elif index == 0:
            points.append([(row[0], t) for t, row in rows])
        else:
            points.append([(row[0], row[index]) for t, row in rows])
    lunghezza = max(rows[-1][1][0] for rows in series)
    xmax = 1.22 if mode == 'time' else 1.05 * lunghezza
    xticks = [i * .2 for i in range(7)] if mode == 'time' else [0, .5, 1, 1.5, 2, 2.5]
    etichette_y = ['Spazio percorso (m)' if mode == 'time' else 'Tempo (s)', 'Velocità (m/s)',
                   'Accelerazione tangenziale (m/s²)', 'Accelerazione normale (m/s²)',
                   'Strappo scalare (m/s³)', 'Strappo tangenziale (m/s³)', 'Strappo normale (m/s³)',
                   'Derivata accelerazione normale (m/s³)']
    ylabel = etichette_y[index]
    valori_y = [y for rows in points for x, y in rows]
    ymin, ymax, yticks = assi_adatti(min(valori_y + [0]), max(valori_y))
    X = lambda x: 92.16 + 426.24 * x / xmax
    Y = lambda y: 270 - 226.8 * (y - ymin) / (ymax - ymin)
    nota = '' if mode == 'time' and index else " Lo spazio è la lunghezza d'arco percorsa, non la coordinata orizzontale."
    confronto = ('Confronto tra la brachistocrona, la catenaria con la sua stessa lunghezza (8/pi m) '
                 'e la catenaria di tempo di discesa minimo, con la propria lunghezza, '
                 'da A=(-1,0) m a B=(1,0) m; g=9.81 m/s^2')
    parts = ['<?xml version="1.0" encoding="utf-8"?>', '<svg xmlns="http://www.w3.org/2000/svg" width="576pt" height="360pt" viewBox="0 0 576 360">',
             f'<title>{title}</title>',
             f'<desc>{title}. {confronto}; partenza da fermo, senza attrito. Ogni curva termina al primo arrivo in B.{nota}</desc>',
             '<rect width="576" height="360" fill="white"/>', '<g font-family="DejaVu Sans, Arial, sans-serif" fill="black">', xml_text(305.28, 25.2, title, size=13.2)]
    for x in xticks:
        label = f'{x:.1f}' if mode == 'time' else f'{x:g}'
        parts += [xml_line(X(x), 43.2, X(x), 270, extra='opacity=".22"'), xml_line(X(x), 270, X(x), 273.5, color='black'), xml_text(X(x), 285.36, label)]
    for y in yticks:
        parts += [xml_line(92.16, Y(y), 518.4, Y(y), extra='opacity=".22"'), xml_line(88.66, Y(y), 92.16, Y(y), color='black'), xml_text(85.16, Y(y) + 4.18, f'{y:g}'.replace('-', '−'), anchor='end')]
    parts += [xml_line(92.16, Y(0), 518.4, Y(0), color='#777777'), '<rect x="92.16" y="43.2" width="426.24" height="226.8" fill="none" stroke="black" stroke-width=".8"/>']
    for rows, color in zip(points, COLORI_CATENARIA):
        assert all(43.2 - 1e-9 <= Y(y) <= 270 + 1e-9 and 92.16 - 1e-9 <= X(x) <= 518.4 for x, y in rows), title
        d = 'M ' + ' L '.join(f'{X(x):.4f} {Y(y):.4f}' for x, y in rows)
        parts.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="2" stroke-linejoin="round"/>')
    xlabel = 'Tempo (s)' if mode == 'time' else 'Spazio percorso s (m)'
    parts += [xml_text(305.28, 300, xlabel), xml_text(33, 156.6, ylabel, extra='transform="rotate(-90 33 156.6)"')]
    for x, label, color in [(94, 'Brachistocrona', COLORI_CATENARIA[0]), (247, 'Catenaria', COLORI_CATENARIA[1]),
                            (361, 'Catenaria di tempo minimo', COLORI_CATENARIA[2])]:
        parts += [xml_line(x, 323, x + 25, 323, color=color, width=2), xml_text(x + 33, 327, label, anchor='start')]
    parts += [xml_text(288, 351, 'Brachistocrona e catenaria: lunghezza comune 8/π m', size=10), '</g></svg>']
    svg = '\n'.join(parts) + '\n'
    assert len(ET.fromstring(svg).findall('.//s:path', NS)) == 3
    return svg


def geometria_catenaria():
    """Le tre traiettorie, con la stessa scala sui due assi."""
    scala = 426 / 2.6
    y0 = 67 + .17 * scala
    X = lambda x: 288 + scala * x
    Y = lambda y: y0 - scala * y
    alto, basso = Y(.17), Y(-.95)
    griglia = 'stroke="#b0b0b0" opacity=".22" />'

    def testo(x, y, valore, ancora='middle', corpo=11):
        return f'<text x="{x:.4f}" y="{y:.4f}" text-anchor="{ancora}" font-size="{corpo}">{valore}</text>'

    def segmento(x1, y1, x2, y2, stile):
        return f'<line x1="{x1:.4f}" y1="{y1:.4f}" x2="{x2:.4f}" y2="{y2:.4f}" {stile}'

    titolo = 'Geometria delle traiettorie con la catenaria'
    descrizione = ('Traiettorie da A=(-1, 0) a B=(1, 0): brachistocrona (blu), catenaria con la lunghezza '
                   'della brachistocrona (viola), catenaria di tempo minimo (rosso). '
                   'Parametro b=1/a, con a la scala della catenaria. Assi con la stessa scala.')
    parti = [
        "<?xml version='1.0' encoding='utf-8'?>",
        '<svg xmlns="http://www.w3.org/2000/svg" width="576pt" height="360pt" viewBox="0 0 576 360">',
        f'<title>{titolo}</title><desc>{descrizione}</desc>',
        '<rect width="576" height="360" fill="white" />',
        '<g font-family="DejaVu Sans, Arial, sans-serif" fill="#000">',
        testo(288, 31, titolo, corpo=13.2),
    ]
    for x, etichetta, scarto, ancora in [(-1, '−1', -12, 'end'), (-.5, '−0.5', 0, 'middle'),
                                         (0, '0', 0, 'middle'), (.5, '0.5', 0, 'middle'),
                                         (1, '1', 12, 'start')]:
        parti.append(segmento(X(x), basso, X(x), alto, griglia))
        parti.append(testo(X(x) + scarto, y0 + 17, etichetta, ancora))
    for y, etichetta in [(-.8, '−0.8'), (-.6, '−0.6'), (-.4, '−0.4'), (-.2, '−0.2'), (0, None)]:
        parti.append(segmento(75, Y(y), 501, Y(y), griglia))
        if etichetta:
            parti.append(testo(70, Y(y) + 4, etichetta, 'end'))
    parti.append(segmento(75, y0, 501, y0, 'stroke="black" />'))
    parti.append(segmento(288, basso, 288, alto, 'stroke="black" />'))

    cicloide = [(-1 + (a - math.sin(a)) / math.pi, -(1 - math.cos(a)) / math.pi)
                for a in (2 * math.pi * i / 800 for i in range(801))]

    def catenaria(b):
        return [(x, (math.cosh(x * b) - math.cosh(b)) / b) for x in (-1 + 2 * i / 800 for i in range(801))]

    for punti, colore in zip([cicloide, catenaria(B_CAT), catenaria(B_MIN)], COLORI_CATENARIA):
        parti.append('<path d="M ' + ' L '.join(f'{X(x):.4f} {Y(y):.4f}' for x, y in punti)
                     + f'" fill="none" stroke="{colore}" stroke-width="2" />')
    parti += [
        f'<circle cx="{X(-1):.4f}" cy="{y0:.4f}" r="3" />',
        testo(X(-1), y0 - 12, 'A (−1, 0)'),
        f'<circle cx="{X(1):.4f}" cy="{y0:.4f}" r="3" />',
        testo(X(1), y0 - 12, 'B (1, 0)'),
        testo(513, y0 + 4, 'X'),
        testo(298, 71, 'Y', 'start'),
    ]
    for x, etichetta, colore in [(94, 'Brachistocrona', COLORI_CATENARIA[0]), (247, 'Catenaria', COLORI_CATENARIA[1]),
                                 (361, 'Catenaria di tempo minimo', COLORI_CATENARIA[2])]:
        parti.append(f'<line x1="{x}" y1="315" x2="{x + 25}" y2="315" stroke="{colore}" stroke-width="2" />')
        parti.append(testo(x + 33, 319, etichetta, 'start'))
    parti += [testo(288, 351, 'Brachistocrona e catenaria: lunghezza comune 8/π m', corpo=10), '</g></svg>']
    return chr(10).join(parti)


def grafici_catenaria(series):
    yield PREFISSO_CATENARIA + 'geometria.svg', geometria_catenaria()
    for mode, suffisso, contesto in [('time', 'tempo', 'nel tempo'),
                                     ('space', 'spazio', 'nello spazio percorso')]:
        titoli = TITOLI[mode] + [titolo + ' ' + contesto for titolo in COMUNI]
        for index, (nome, titolo) in enumerate(zip(NOMI, titoli)):
            if mode == 'space' and index == 0:
                nome = 'tempo'
            yield f'{PREFISSO_CATENARIA}{nome}-{suffisso}.svg', make_svg_catenaria(titolo, mode, index, series)


def stampa_valori_catenaria(series):
    for nome, b, rows in zip(['catenaria', 'catenaria di tempo minimo'], (B_CAT, B_MIN), series[1:]):
        print(f'{nome}: b = {b:.15f}, a = {1 / b:.15f}, lunghezza {rows[-1][1][0]:.9f} m, '
              f't = {rows[-1][0]:.9f} s')


def main(argomenti):
    if argomenti not in ([], ['--verifica']):
        raise SystemExit('Uso: python scripts/genera_grafici.py [--verifica]')
    validate_math()
    validate_catenaria()
    series = data_series()
    series_minimo = data_series(K_MIN, ALPHA_MIN)
    series_catenaria = data_series_catenaria()
    diversi = 0
    totale = 0
    for file, testo in grafici(series, series_minimo, series_catenaria):
        totale += 1
        percorso = CARTELLA / file
        dati = testo.encode('utf-8')
        if not argomenti:
            percorso.write_bytes(dati)
        elif not percorso.is_file() or percorso.read_bytes().replace(bytes([13, 10]), bytes([10])) != dati:
            print('diverso:', file)
            diversi += 1
    stampa_valori(series, series_minimo)
    stampa_valori_catenaria(series_catenaria)
    print(f'grafici: {totale}, diversi: {diversi}' if argomenti else f'grafici scritti: {totale}')
    return 1 if diversi else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
