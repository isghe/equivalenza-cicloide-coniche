# Equivalenza di lunghezza tra cicloide e archi di coniche

*Nota matematica — 5 dicembre 2026.*

## 1. Problema

Siano $A=(x_0,h)$ e $B=(x_0+d,h)$, con $d>0$. Cerchiamo archi di coniche con gli stessi estremi e la stessa lunghezza d'arco della brachistocrona tra A e B.

I casi sviluppati sono la **parabola ad asse verticale, concava verso l'alto**, e l'**arco inferiore di circonferenza**. Entrambi sono simmetrici rispetto alla retta $x=x_0+d/2$ e giacciono sotto la quota degli estremi.

L'equivalenza riguarda la lunghezza geometrica. Il confronto dinamico considera la discesa in un campo gravitazionale uniforme, senza attrito e con partenza da fermo: a parità di lunghezza, le traiettorie possono avere tempi, velocità e accelerazioni diversi.

Per tutti i valori numerici e i grafici si adotta $g=9.81\thinspace\mathrm{m/s^2}$.

![Geometria delle traiettorie: brachistocrona, parabola e arco di circonferenza](grafici-coerenti/geometria.svg)

**Indice**

- [1. Problema](#1-problema)
- [2. Brachistocrona](#2-brachistocrona)
- [3. Archi di coniche equivalenti](#3-archi-di-coniche-equivalenti)
  - [3.1. Parabola](#31-parabola)
  - [3.2. Arco di circonferenza](#32-arco-di-circonferenza)
  - [3.3. Altri rapporti di lunghezza](#33-altri-rapporti-di-lunghezza)
- [4. Valori numerici ed esempio](#4-valori-numerici-ed-esempio)
  - [4.1. Parametri adimensionali](#41-parametri-adimensionali)
  - [4.2. Estremi A=(-1,0) e B=(1,0)](#42-estremi-a-10-e-b10)
  - [4.3. Tempi di percorrenza](#43-tempi-di-percorrenza)
  - [4.4. Archi con il tempo di discesa minimo](#44-archi-con-il-tempo-di-discesa-minimo)
- [5. Telemetria analitica](#5-telemetria-analitica)
- [6. Stato della questione](#6-stato-della-questione)
- [Grafici, test e licenze](#grafici-test-e-licenze)

## 2. Brachistocrona

La brachistocrona è un arco completo di cicloide, parametrizzato da

$$x=x_0+r(\theta-\sin\theta),\qquad y=h-r(1-\cos\theta),\quad 0\leq\theta\leq2\pi.$$

Poiché $d=2\pi r$, la lunghezza è

$$L_c=8r=\frac{4d}{\pi}.$$

## 3. Archi di coniche equivalenti

### 3.1. Parabola

Scriviamo

$$y=h+\frac{\kappa}{d}(x-x_0)(x-x_0-d),\qquad \kappa>0.$$

Il parametro adimensionale $\kappa$ coincide con il valore assoluto della pendenza agli estremi. Con $u=2(x-x_0)/d-1$, la lunghezza diventa

$$L_p=d\int_0^1\sqrt{1+\kappa^2u^2}\thinspace du
=\frac d2\left(\sqrt{1+\kappa^2}+\frac{\mathrm{arsinh}\thinspace\kappa}{\kappa}\right).$$

Imponendo $L_p=L_c$ si ottiene

$$\boxed{\sqrt{1+\kappa^2}+\frac{\mathrm{arsinh}\thinspace\kappa}{\kappa}=\frac8\pi}.$$

Definiamo la **costante di equivalenza parabolico-cicloidale** come l'unica radice positiva di questa equazione.

La funzione integrale $F(k)=\int_0^1\sqrt{1+k^2u^2}\thinspace du$ è continua, strettamente crescente per $k>0$ (l'integrando cresce con $k$ per ogni $u>0$), vale 1 in zero e diverge all'infinito, perché $F(k)\geq\int_0^1ku\thinspace du=k/2$. Poiché $4/\pi>1$, la soluzione esiste ed è unica.

La costante $\kappa$ è indipendente da $x_0$, $h$ e $d$ e determina un'unica parabola nella famiglia considerata.

### 3.2. Arco di circonferenza

Poniamo $m=x_0+d/2$. Indichiamo con $\alpha\in(0,\pi/2)$ il semiangolo al centro dell'arco e con $R$ il raggio. La corda AB impone

$$d=2R\sin\alpha,\qquad R=\frac{d}{2\sin\alpha}.$$

Il centro è $O=(m,h+R\cos\alpha)$ e l'arco inferiore si parametrizza come

$$x=m+R\sin\beta,\qquad y=h+R(\cos\alpha-\cos\beta),\qquad -\alpha\leq\beta\leq\alpha.$$

La lunghezza dell'arco è

$$L_a=2R\alpha=d\frac{\alpha}{\sin\alpha}.$$

Imponendo $L_a=L_c$ otteniamo

$$\boxed{\frac{\alpha}{\sin\alpha}=\frac4\pi}.$$

La funzione $\alpha/\sin\alpha$ è strettamente crescente su $(0,\pi/2)$, con limite 1 in zero e valore limite $\pi/2$ all'altro estremo. Infatti, la sua derivata ha numeratore $\sin\alpha-\alpha\cos\alpha>0$. Poiché $1<4/\pi<\pi/2$, esiste un'unica soluzione nell'intervallo considerato.

Anche $\alpha$ è indipendente da $x_0$, $h$ e $d$: la condizione di lunghezza determina un unico arco inferiore di circonferenza. La corrispondente equazione cartesiana è

$$y=h+R\cos\alpha-\sqrt{R^2-(x-m)^2},\qquad x_0\leq x\leq x_0+d.$$

### 3.3. Altri rapporti di lunghezza

La stessa costruzione si estende ad altri valori del rapporto $\lambda=L/d$ fra la lunghezza dell'arco e la corda AB. La brachistocrona impone il caso $\lambda=4/\pi$.

- **Parabola:** per ogni $\lambda>1$ l'equazione $F(\kappa)=\lambda$ ha un'unica soluzione positiva $\kappa(\lambda)$, per le proprietà di $F$ viste nella sezione 3.1.
- **Arco inferiore di circonferenza:** per ogni $\lambda$ con $1<\lambda\leq\pi/2$ l'equazione $\alpha/\sin\alpha=\lambda$ ha un'unica soluzione $\alpha(\lambda)$ nell'intervallo $(0,\pi/2]$. Rispetto alla sezione 3.2 si include l'estremo $\alpha=\pi/2$, la semicirconferenza: l'arco resta regolare, con tangenti verticali agli estremi.

Per ciascuna curva c'è un rapporto di riferimento. Per la parabola si ottiene quando la corda AB è il lato retto, cioè la corda per il fuoco perpendicolare all'asse; per la circonferenza, quando è un diametro:

- **Parabola:** si ha $\kappa=1$ e $\lambda=P/2$, dove $P=\sqrt2+\ln(1+\sqrt2)$ è la [costante parabolica universale](https://mathworld.wolfram.com/UniversalParabolicConstant.html).
- **Circonferenza:** si ha $\alpha=\pi/2$ e $\lambda=\pi/2$, il valore estremo della famiglia.

Poiché $P/2<4/\pi<\pi/2$, nel caso della brachistocrona risulta $\kappa>1$, mentre $\alpha<\pi/2$.

La condizione per la parabola ammette anche una lettura probabilistica. Se $X$ è una variabile uniforme su $[0,1]$, allora $F(k)=\mathbb{E}\left[\sqrt{1+k^2X^2}\right]$. Quindi $\kappa$ è il valore per cui un punto scelto uniformemente sul segmento da $(1,0)$ a $(1,\kappa)$ ha distanza media $4/\pi$ dall'origine. È la stessa identità integrale, riformulata.

## 4. Valori numerici ed esempio

### 4.1. Parametri adimensionali

Per la parabola, il calcolo numerico ad alta precisione fornisce

$$\kappa\approx1.42024002658388143161997877563228876296418618371895667739729.$$

Per l'arco di circonferenza, il semiangolo al centro vale circa

$$\alpha\approx1.174617183998674\ \text{rad}.$$

Le equazioni implicite della sezione 3 definiscono esattamente i due parametri; i valori decimali sono approssimati.

### 4.2. Estremi A=(-1,0) e B=(1,0)

Con $d=2$, la brachistocrona ha raggio $r=1/\pi$ e parametrizzazione

$$x=-1+\frac{\theta-\sin\theta}{\pi},\qquad
y=-\frac{1-\cos\theta}{\pi},\qquad 0\leq\theta\leq2\pi.$$

La parabola equivalente è

$$y=\frac{\kappa}{2}(x^2-1),\qquad -1\leq x\leq1.$$

Il coefficiente quadratico è circa 0.71012001329194072; il vertice è $(0,-\kappa/2)$, a quota circa -0.71012001329194072.

Per l'arco di circonferenza,

$$R=\frac1{\sin\alpha}\approx1.083961278687202,\qquad
O=(0,R\cos\alpha)\approx(0,0.418296609707985),$$

$$y=R\cos\alpha-\sqrt{R^2-x^2},\qquad -1\leq x\leq1.$$

Il punto più basso è $(0,R(\cos\alpha-1))$, a quota circa -0.665664668979217.

Le tre traiettorie hanno quindi gli stessi estremi e la stessa lunghezza esatta:

$$\boxed{L_c=L_p=L_a=\frac8\pi\approx2.546479089470326}.$$

### 4.3. Tempi di percorrenza

Con coordinate in metri, partenza da fermo e assenza di attrito, i tempi di percorrenza da A a B sono:

- **Brachistocrona:** $t_c=2\sqrt{\pi/g}\approx1.131801925\thinspace\mathrm{s}$.
- **Arco di circonferenza:** $t_a\approx1.142180878\thinspace\mathrm{s}$.
- **Parabola:** $t_p\approx1.172769223\thinspace\mathrm{s}$.

Le espressioni integrali dei tempi per circonferenza e parabola sono definite nella [telemetria analitica nel tempo](telemetria-tempo.md). A parità di estremi e lunghezza, risulta $t_c<t_a<t_p$.

### 4.4. Archi con il tempo di discesa minimo

Finora le due curve sono state scelte con la stessa lunghezza della brachistocrona. Se si abbandona questa condizione e si cerca, in ciascuna famiglia, la curva più veloce fra gli stessi estremi, con partenza da fermo e senza attrito, si trovano altri parametri.

Con $d=2$ i tempi di discesa sono

$$t_p(\kappa)=2\sqrt{\frac{1+\kappa^2}{g\kappa}}\thinspace\mathrm{E}\left(\frac{\kappa^2}{1+\kappa^2}\right),\qquad
t_a(\alpha)=\frac{2}{\sqrt{g\sin\alpha}}\thinspace\mathrm{K}\left(\sin^2\frac\alpha2\right),$$

dove $\mathrm{E}(m)=\int_0^{\pi/2}\sqrt{1-m\sin^2\theta}\thinspace d\theta$ e $\mathrm{K}(m)=\int_0^{\pi/2}\dfrac{d\theta}{\sqrt{1-m\sin^2\theta}}$ sono gli integrali ellittici completi di seconda e di prima specie. Sono gli stessi integrali dei tempi definiti nella [telemetria analitica nel tempo](telemetria-tempo.md), scritti in forma ellittica. Per un $d$ qualsiasi i tempi si moltiplicano per $\sqrt{d/2}$: i parametri che li minimizzano non dipendono da $d$, da $x_0$ né da $h$.

Annullando la derivata del logaritmo dei tempi si ottiene:

| Curva | Parametro | $\lambda=L/d$ | Tempo (s) |
|---|---|---|---|
| Parabola | $\kappa_{\min}\approx1.532367$ | 1.310555 | 1.171240479 |
| Arco di circonferenza | $\alpha_{\min}\approx1.243324\ \text{rad}$ | 1.313105 | 1.140218057 |

I tempi sono in secondi, con le stesse coordinate in metri della sezione 4.3.

![Geometria delle traiettorie di tempo minimo: brachistocrona, parabola e arco di circonferenza](grafici-coerenti/geometria-tempo-minimo.svg)

Il minimo è stato cercato numericamente. L'unicità non è dimostrata: su 2001 punti equidistanti, con $\kappa$ fra 0.05 e 20 e $\alpha$ fra 0.02 e $\pi/2$, il tempo diminuisce prima del minimo e cresce dopo. Non si escludono altri estremi fra due punti della griglia o fuori da questi intervalli.

Le due curve appartengono alle famiglie della sezione 3.3, con i rapporti $\lambda$ della tabella. Non hanno la lunghezza della brachistocrona e rispetto alle curve di pari lunghezza della sezione 4.3 guadagnano poco tempo:

| Confronto | Parabola | Arco di circonferenza |
|---|---|---|
| Lunghezza in più rispetto alla brachistocrona | 2.93% | 3.13% |
| Tempo in meno rispetto alla curva di pari lunghezza | 0.13% | 0.17% |
| Tempo in più rispetto alla brachistocrona | 3.48% | 0.74% |

La brachistocrona resta la più veloce fra tutte le curve con gli stessi estremi, in gravità uniforme, con partenza da fermo e senza attrito. L'ordine di arrivo non cambia: $t_c<t_{a,\min}<t_{p,\min}$.

Le telemetrie e gli altri grafici restano riferiti al confronto a pari lunghezza: la geometria sopra è l'unica figura che descrive queste due curve.

## 5. Telemetria analitica

Le leggi di spazio percorso, velocità, accelerazione e strappo per brachistocrona, parabola e arco di circonferenza sono sviluppate nei documenti:

- [Telemetria analitica nel tempo](telemetria-tempo.md).
- [Telemetria analitica nello spazio percorso](telemetria-spazio.md).

Lo spazio percorso $s$ è la lunghezza d'arco misurata da A.

## 6. Stato della questione

Le condizioni di equivalenza definiscono esattamente una parabola e un arco inferiore di circonferenza per ogni coppia di estremi alla stessa quota, nelle famiglie descritte. Il termine **coniche** nel titolo indica il quadro generale; i casi trattati in questa nota sono parabola e circonferenza, la cui eccentricità è fissata rispettivamente a $e=1$ ed $e=0$. All'interno di ciascuna di queste due famiglie tutte le curve sono simili tra loro, senza un ulteriore parametro libero di forma. Per estendere il confronto a ellissi non circolari ($0<e<1$) o iperboli ($e>1$), occorrerebbe fissare anche l'eccentricità, o un'altra condizione equivalente che ne determini la forma.

Per la costante $\kappa$ non è stata individuata una forma esplicita mediante costanti note e funzioni elementari, né dimostrata la sua impossibilità. Non è stata accertata l'originalità della costante nella letteratura matematica. Il nome «costante di equivalenza parabolico-cicloidale» e la normalizzazione adottati sono provvisori.

## Grafici, test e licenze

I grafici sono generati da [scripts/genera_grafici.py](scripts/genera_grafici.py). Lo script e i test in `tests/` usano la sola libreria standard di Python (provati con Python 3.14 su Windows); il solo `tests/test_site.py` richiede anche Node.js (provato con la versione 24) e, se manca, viene saltato. Dalla radice del progetto:

```sh
python scripts/genera_grafici.py --verifica   # confronta i grafici senza scrivere
python scripts/genera_grafici.py              # riscrive i grafici
python -m unittest discover tests             # esegue i test
```

La [pagina interattiva](docs/index.html), in inglese, permette di spostare A e B, anche a quote diverse, e ridisegna le tre curve di pari lunghezza con i relativi tempi di discesa; a richiesta mostra anche la parabola e l'arco di circonferenza di tempo minimo. Si apre nel browser direttamente dalla copia locale del progetto. Per quote diverse i valori sono calcolati numericamente e vanno oltre i casi trattati in questa nota.

© 2026 Isidoro Ghezzi.

- Testi e grafici: [Creative Commons Attribuzione 4.0 Internazionale (CC BY 4.0)](LICENSE-CC-BY-4.0).
- Codice in `scripts/`, `tests/` e `docs/`: [licenza MIT](LICENSE-MIT).
