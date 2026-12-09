"""Grandezze ricavate dalla sola geometria delle curve e dalla conservazione
dell'energia, senza usare le formule del generatore: servono da confronto."""
import math

G = 9.81
LUNGHEZZA = 8 / math.pi


def bisezione(funzione, basso, alto):
    """Zero di una funzione crescente."""
    for _ in range(80):
        medio = (basso + alto) / 2
        if funzione(medio) < 0:
            basso = medio
        else:
            alto = medio
    return (basso + alto) / 2


def simpson(funzione, a, b, n=4000):
    h = (b - a) / n
    interni = sum((4 if i % 2 else 2) * funzione(a + i * h) for i in range(1, n))
    return h / 3 * (funzione(a) + funzione(b) + interni)


KAPPA = bisezione(lambda k: math.sqrt(1 + k * k) + math.asinh(k) / k - 8 / math.pi, 1, 2)
ALFA = bisezione(lambda a: a / math.sin(a) - 4 / math.pi, 0.5, 1.5)
RAGGIO = 1 / math.sin(ALFA)

def cicloide(p):
    s, c = math.sin(p), math.cos(p)
    return (((-1 + (p - s) / math.pi), -2 * math.sin(p / 2) ** 2 / math.pi),
            ((1 - c) / math.pi, -s / math.pi),
            (s / math.pi, -c / math.pi),
            (c / math.pi, s / math.pi))


def parabola_di(k):
    """Parabola con coefficiente k: punto e prime tre derivate rispetto a x."""
    return lambda x: ((x, k * (x * x - 1) / 2), (1.0, k * x), (0.0, k), (0.0, 0.0))


def cerchio_di(alfa):
    """Arco di semiangolo alfa e raggio 1 / sin(alfa): punto e derivate rispetto all'angolo."""
    raggio = 1 / math.sin(alfa)

    def cerchio(b):
        s, c = math.sin(b), math.cos(b)
        quota = -2 * raggio * math.sin((alfa + b) / 2) * math.sin((alfa - b) / 2)
        return ((raggio * s, quota), (raggio * c, raggio * s),
                (-raggio * s, raggio * c), (-raggio * c, -raggio * s))
    return cerchio


parabola = parabola_di(KAPPA)
cerchio = cerchio_di(ALFA)


# Per ogni curva: punto e prime tre derivate rispetto al parametro, e dominio.
CURVE = {
    'cicloide': (cicloide, 0.0, 2 * math.pi),
    'parabola': (parabola, -1.0, 1.0),
    'cerchio': (cerchio, -ALFA, ALFA),
}


def prodotto(a, b):
    return a[0] * b[0] + a[1] * b[1]


def grandezze(curva, p):
    """Velocità, accelerazioni e strappi in un punto interno della curva."""
    punto, d1, d2, d3 = CURVE[curva][0](p)
    # Conservazione dell'energia: (dp/dt)^2 = N/D, funzione del solo parametro.
    n, n1, n2 = (-2 * G * q for q in (punto[1], d1[1], d2[1]))
    d = prodotto(d1, d1)
    e1 = 2 * prodotto(d1, d2)
    e2 = 2 * (prodotto(d2, d2) + prodotto(d1, d3))
    f = n / d
    f1 = (n1 - f * e1) / d
    f2 = (n2 - 2 * f1 * e1 - f * e2) / d
    w = math.sqrt(f)
    w1, w2 = f1 / 2, f2 * w / 2
    a = [d2[i] * f + d1[i] * w1 for i in (0, 1)]
    j = [d3[i] * w ** 3 + 3 * d2[i] * w * w1 + d1[i] * w2 for i in (0, 1)]
    modulo = math.sqrt(d)
    tangente = (d1[0] / modulo, d1[1] / modulo)
    normale = (-tangente[1], tangente[0])
    curvatura = (d1[0] * d2[1] - d1[1] * d2[0]) / modulo ** 3
    v = w * modulo
    at, an = prodotto(a, tangente), prodotto(a, normale)
    jt, jn = prodotto(j, tangente), prodotto(j, normale)
    # I versori ruotano con velocità angolare curvatura * v.
    return {'v': v, 'at': at, 'an': an, 'js': jt + an * curvatura * v,
            'jt': jt, 'jn': jn, 'qn': jn - at * curvatura * v}


def massimo(curva, nome):
    """Massimo di una grandezza all'interno della curva (sezione aurea)."""
    _, a, b = CURVE[curva]
    margine = 1e-3 * (b - a)
    a, b = a + margine, b - margine
    valore = lambda p: grandezze(curva, p)[nome]
    griglia = [a + (b - a) * i / 400 for i in range(401)]
    migliore = max(range(401), key=lambda i: valore(griglia[i]))
    a, b = griglia[max(migliore - 1, 0)], griglia[min(migliore + 1, 400)]
    r = (math.sqrt(5) - 1) / 2
    for _ in range(50):
        c, d = b - r * (b - a), a + r * (b - a)
        if valore(c) > valore(d):
            b = d
        else:
            a = c
    return valore((a + b) / 2)


def tempi():
    cicloide = 2 * math.sqrt(math.pi / G)
    # x = -cos(phi) elimina le singolarità agli estremi.
    parabola = simpson(lambda f: math.sqrt((1 + KAPPA ** 2 * math.cos(f) ** 2) / (G * KAPPA)),
                       0, math.pi)

    def integrando(f):
        # beta = -alfa cos(phi); ai bordi si usa il limite.
        if f < 1e-6 or math.pi - f < 1e-6:
            return ALFA / math.sqrt(ALFA * math.sin(ALFA) / 2)
        beta = -ALFA * math.cos(f)
        return ALFA * math.sin(f) / math.sqrt(math.cos(beta) - math.cos(ALFA))

    cerchio = math.sqrt(RAGGIO / (2 * G)) * simpson(integrando, 0, math.pi)
    return {'cicloide': cicloide, 'parabola': parabola, 'cerchio': cerchio}


def media_aritmetico_geometrica(a, b):
    while abs(a - b) > 1e-15 * a:
        a, b = (a + b) / 2, math.sqrt(a * b)
    return a


def ellittico_k(m):
    """Integrale ellittico completo di prima specie, di parametro m = k^2."""
    return math.pi / (2 * media_aritmetico_geometrica(1, math.sqrt(1 - m)))


def ellittico_e(m):
    """Integrale ellittico completo di seconda specie (serie di Gauss)."""
    a, b = 1.0, math.sqrt(1 - m)
    somma, peso = m / 2, 1.0
    while abs(a - b) > 1e-15 * a:
        a, b, c = (a + b) / 2, math.sqrt(a * b), (a - b) / 2
        peso *= 2
        somma += peso * c * c / 2
    return ellittico_k(m) * (1 - somma)


def tempo_parabola(k):
    """Tempo di discesa sulla parabola di coefficiente k, con A=(-1,0) e B=(1,0)."""
    return 2 * math.sqrt((1 + k * k) / (G * k)) * ellittico_e(k * k / (1 + k * k))


def tempo_cerchio(a):
    """Tempo di discesa sull'arco di semiangolo a, con A=(-1,0) e B=(1,0)."""
    return 2 / math.sqrt(G * math.sin(a)) * ellittico_k(math.sin(a / 2) ** 2)


def lunghezza_relativa_parabola(k):
    """Rapporto fra la lunghezza dell'arco di parabola e la corda."""
    return simpson(lambda u: math.sqrt(1 + (k * u) ** 2), 0, 1)


def _derivata_log_parabola(k):
    m = k * k / (1 + k * k)
    e, kk = ellittico_e(m), ellittico_k(m)
    return (k / (1 + k * k) - 1 / (2 * k)
            + (e - kk) / (2 * m * e) * 2 * k / (1 + k * k) ** 2)


def _derivata_log_cerchio(a):
    m = math.sin(a / 2) ** 2
    e, kk = ellittico_e(m), ellittico_k(m)
    return -0.5 / math.tan(a) + (e - (1 - m) * kk) / (2 * m * (1 - m) * kk) * math.sin(a) / 2


# Tempo minimo nelle due famiglie: si annulla la derivata del logaritmo del tempo.
KAPPA_MIN = bisezione(_derivata_log_parabola, 0.5, 4)
ALFA_MIN = bisezione(_derivata_log_cerchio, 0.3, 1.5)


def angolo_finale(mu):
    """Parametro della cicloide in B, con dislivello mu volte la distanza orizzontale."""
    return bisezione(lambda t: mu - 2 * math.sin(t / 2) ** 2 / (t - math.sin(t)), 0, 2 * math.pi)


def lunghezza_cicloide(mu):
    """Rapporto fra la lunghezza della brachistocrona e la distanza orizzontale."""
    t = angolo_finale(mu)
    return 8 * math.sin(t / 4) ** 2 / (t - math.sin(t))


def lunghezza_parabola(k, mu):
    """Rapporto fra la lunghezza della parabola e la distanza orizzontale."""
    primitiva = lambda p: (p * math.hypot(1, p) + math.asinh(p)) / 2
    return (primitiva(k - mu) + primitiva(k + mu)) / (2 * k)


def kappa_quote(mu):
    """Coefficiente della parabola che ha la lunghezza della brachistocrona."""
    lunghezza = lunghezza_cicloide(mu)
    return bisezione(lambda k: lunghezza_parabola(k, mu) - lunghezza, 0, 2 + mu)


# Coefficiente dello sviluppo vicino alla quota uguale e limite di kappa/mu.
COEFFICIENTE_QUOTE = KAPPA / (math.sqrt(1 + KAPPA ** 2) - 4 / math.pi)
LIMITE_VERTICALE = bisezione(lambda q: math.atanh(q) / q - 9 / 8, 0.1, 0.9)


# Le due curve di tempo minimo, con gli stessi estremi: stesso schema di CURVE.
CURVE['parabola-minima'] = (parabola_di(KAPPA_MIN), -1.0, 1.0)
CURVE['cerchio-minimo'] = (cerchio_di(ALFA_MIN), -ALFA_MIN, ALFA_MIN)


def campioni(curva, n=800):
    """Tempo, lunghezza percorsa e parametro geometrico in n+1 istanti.

    I punti sono equispaziati in phi: theta = 2 phi sulla cicloide,
    x = -cos(phi) sulla parabola, beta = -alfa cos(phi) sulla circonferenza
    (anche per le curve di tempo minimo, con i loro parametri).
    """
    parametro, velocita_parametro = {
        'cicloide': (lambda f: 2 * f, lambda f: 2.0),
        'parabola': (lambda f: -math.cos(f), math.sin),
        'cerchio': (lambda f: -ALFA * math.cos(f), lambda f: ALFA * math.sin(f)),
        'parabola-minima': (lambda f: -math.cos(f), math.sin),
        'cerchio-minimo': (lambda f: -ALFA_MIN * math.cos(f), lambda f: ALFA_MIN * math.sin(f)),
    }[curva]

    def ds(f):
        return math.hypot(*CURVE[curva][0](parametro(f))[1]) * velocita_parametro(f)

    def dt(f):
        if curva == 'cicloide':
            return 2 / math.sqrt(math.pi * G)
        return ds(f) / grandezze(curva, parametro(f))['v']

    passo = math.pi / n
    tempo = percorso = 0.0
    righe = [(0.0, 0.0, parametro(0.0))]
    for i in range(n):
        a, b = i * passo, (i + 1) * passo
        # Ai due estremi dt/dphi ha un limite finito: si valuta poco all'interno.
        interno = lambda f: dt(min(max(f, 1e-4), math.pi - 1e-4))
        tempo += simpson(interno, a, b, 4)
        percorso += simpson(ds, a, b, 4)
        righe.append((tempo, percorso, parametro(b)))
    return righe
