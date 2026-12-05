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

CURVE = {
    'cicloide': (lambda p: (-1 + (p - math.sin(p)) / math.pi, -(1 - math.cos(p)) / math.pi),
                 0.0, 2 * math.pi),
    'parabola': (lambda x: (x, KAPPA * (x * x - 1) / 2), -1.0, 1.0),
    'cerchio': (lambda b: (RAGGIO * math.sin(b), RAGGIO * (math.cos(ALFA) - math.cos(b))),
                -ALFA, ALFA),
}
# Passo di minimo errore complessivo (troncamento e arrotondamento).
H = 4e-3


def derivata(f, p):
    """Derivata a cinque punti di una funzione a valori in una tupla."""
    campioni = [f(p + k * H) for k in (-2, -1, 1, 2)]
    return tuple((a - 8 * b + 8 * c - d) / (12 * H) for a, b, c, d in zip(*campioni))


def stato(curva, p):
    punto = CURVE[curva][0]
    d1 = derivata(punto, p)
    d2 = derivata(lambda q: derivata(punto, q), p)
    modulo = math.hypot(*d1)
    tangente = (d1[0] / modulo, d1[1] / modulo)
    normale = (-tangente[1], tangente[0])
    curvatura = (d1[0] * d2[1] - d1[1] * d2[0]) / modulo ** 3
    v = math.sqrt(-2 * G * punto(p)[1])
    return v, -G * tangente[1], v * v * curvatura, tangente, normale, modulo


def grandezze(curva, p):
    """Velocità, accelerazioni e strappi in un punto interno della curva."""
    v, at, an, tangente, normale, modulo = stato(curva, p)

    def vettori(q):
        _, a_t, a_n, t, n, _ = stato(curva, q)
        return (a_t * t[0] + a_n * n[0], a_t * t[1] + a_n * n[1], a_t, a_n)

    jx, jy, js, qn = (d * v / modulo for d in derivata(vettori, p))
    return {'v': v, 'at': at, 'an': an, 'js': js,
            'jt': jx * tangente[0] + jy * tangente[1],
            'jn': jx * normale[0] + jy * normale[1], 'qn': qn}


def massimo(curva, nome):
    """Massimo di una grandezza all'interno della curva (sezione aurea)."""
    _, a, b = CURVE[curva]
    margine = 5 * H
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
