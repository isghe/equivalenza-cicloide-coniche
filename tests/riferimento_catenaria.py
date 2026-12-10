"""Riferimenti per le catenarie ricavati dalla sola geometria e dalla conservazione dell'energia,
senza usare le formule del generatore: servono da confronto.

La catenaria y = (cosh(b x) - cosh(b)) / b passa per A=(-1,0) e B=(1,0); la scala è a = 1/b.
Le curve si registrano in riferimento.CURVE con lo stesso schema delle altre: punto e prime tre
derivate rispetto a x, e dominio.
"""
import math

import riferimento as r

G = r.G


def catenaria_di(b):
    """Punto e prime tre derivate rispetto a x della catenaria di parametro b."""
    a = 1 / b

    def curva(x):
        return ((x, a * (math.cosh(x / a) - math.cosh(1 / a))), (1.0, math.sinh(x / a)),
                (0.0, math.cosh(x / a) / a), (0.0, math.sinh(x / a) / a ** 2))
    return curva


def lunghezza(b):
    """Lunghezza dell'arco: integrale di cosh(b x) per x da -1 a 1."""
    return 2 * math.sinh(b) / b


# Con la lunghezza della brachistocrona: sinh(b) / b = 4 / pi.
B_CAT = r.bisezione(lambda b: math.sinh(b) / b - 4 / math.pi, 0.5, 3)


def _integrando(b, u):
    """Integrando del tempo con x = -cos(u): tolta la singolarità alla partenza e all'arrivo."""
    def seno_cardinale(z):
        return 1.0 if z == 0 else math.sinh(z) / z

    corto, lungo = math.sin(u / 2) ** 2, math.cos(u / 2) ** 2
    return math.cosh(b * math.cos(u)) / math.sqrt(seno_cardinale(b * corto) * seno_cardinale(b * lungo))


def tempo(b, n=4000):
    """Tempo di discesa dell'arco, con la regola di Simpson."""
    return math.sqrt(1 / (b * G)) * r.simpson(lambda u: _integrando(b, u), 0, math.pi, n)


def derivata_log_tempo(b, h=1e-5, n=4000):
    """d ln t / d b, derivando sotto il segno di integrale con una differenza centrata."""
    totale = r.simpson(lambda u: _integrando(b, u), 0, math.pi, n)
    derivata = r.simpson(
        lambda u: (_integrando(b + h, u) - _integrando(b - h, u)) / (2 * h), 0, math.pi, n)
    return -1 / (2 * b) + derivata / totale


# Tempo minimo: la derivata di ln t è negativa sotto il minimo e positiva sopra.
B_MIN = r.bisezione(derivata_log_tempo, 0.8, 2.5)

r.CURVE['catenaria'] = (catenaria_di(B_CAT), -1.0, 1.0)
r.CURVE['catenaria-minima'] = (catenaria_di(B_MIN), -1.0, 1.0)


def campioni(curva, n=800):
    """Tempo, lunghezza percorsa e x in n+1 istanti equispaziati in phi, con x = -cos(phi)."""
    def ds(f):
        return math.hypot(*r.CURVE[curva][0](-math.cos(f))[1]) * math.sin(f)

    def dt(f):
        return ds(f) / r.grandezze(curva, -math.cos(f))['v']

    passo = math.pi / n
    tempo_trascorso = percorso = 0.0
    righe = [(0.0, 0.0, -1.0)]
    for i in range(n):
        a, b = i * passo, (i + 1) * passo
        # Ai due estremi dt/dphi ha un limite finito: si valuta poco all'interno.
        interno = lambda f: dt(min(max(f, 1e-4), math.pi - 1e-4))
        tempo_trascorso += r.simpson(interno, a, b, 4)
        percorso += r.simpson(ds, a, b, 4)
        righe.append((tempo_trascorso, percorso, -math.cos(b)))
    return righe
