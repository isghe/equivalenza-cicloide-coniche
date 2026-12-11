# Equivalenza di lunghezza tra cicloide e archi di coniche

*Nota matematica — 5 dicembre 2026.*

## 1. Problema

Siano $A=(x_0,h)$ e $B=(x_0+d,h)$, con $d>0$. Cerchiamo archi di coniche con gli stessi estremi e la stessa lunghezza d'arco della brachistocrona tra A e B.

I casi sviluppati sono la **parabola ad asse verticale, concava verso l'alto**, e l'**arco inferiore di circonferenza**. Entrambi sono simmetrici rispetto alla retta $x=x_0+d/2$ e giacciono sotto la quota degli estremi.

La sezione 6 considera anche estremi a quote diverse. La sezione 7 aggiunge, come confronto fuori dalle coniche, la catenaria.

L'equivalenza riguarda la lunghezza geometrica. Il confronto dinamico considera la discesa in un campo gravitazionale uniforme, senza attrito e con partenza da fermo: a parità di lunghezza, le traiettorie possono avere tempi, velocità e accelerazioni diversi.

Per tutti i valori numerici e i grafici si adotta $g=9.81\thinspace\mathrm{m/s^2}$.

![Geometria delle traiettorie: brachistocrona, parabola e arco di circonferenza](grafici-coerenti/geometria.svg)

**[Pagina interattiva](https://isghe.github.io/equivalenza-cicloide-coniche/)** (in inglese): spostando A e B si vedono cambiare le curve e i tempi di discesa.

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
- [6. Estremi a quote diverse](#6-estremi-a-quote-diverse)
  - [6.1. Brachistocrona](#61-brachistocrona)
  - [6.2. Parabola](#62-parabola)
  - [6.3. Arco di circonferenza](#63-arco-di-circonferenza)
  - [6.4. Vicino alla quota uguale](#64-vicino-alla-quota-uguale)
  - [6.5. Estremi quasi sulla stessa verticale](#65-estremi-quasi-sulla-stessa-verticale)
  - [6.6. Arco di tempo minimo](#66-arco-di-tempo-minimo)
- [7. Catenaria](#7-catenaria)
  - [7.1. Estremi alla stessa quota](#71-estremi-alla-stessa-quota)
  - [7.2. Estremi a quote diverse](#72-estremi-a-quote-diverse)
  - [7.3. Tempo di discesa](#73-tempo-di-discesa)
  - [7.4. Catenaria di tempo minimo](#74-catenaria-di-tempo-minimo)
- [8. Stato della questione](#8-stato-della-questione)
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

Le cifre si ottengono risolvendo per bisezione, in aritmetica decimale, l'equazione della sezione 3.1. Per ricalcolarle, dalla radice del progetto, il comando `python scripts/genera_grafici.py --verifica` stampa il valore senza modificare alcun file.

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

Il minimo è stato cercato numericamente. Per l'arco di circonferenza è unico, come mostra la sezione 6.6; per la parabola l'unicità non è dimostrata. Su 2001 punti equidistanti, con $\kappa$ fra 0.05 e 20 e $\alpha$ fra 0.02 e $\pi/2$, il tempo diminuisce prima del minimo e cresce dopo. Per la parabola non si escludono altri estremi fra due punti della griglia o fuori da questo intervallo.

Le due curve appartengono alle famiglie della sezione 3.3, con i rapporti $\lambda$ della tabella. Non hanno la lunghezza della brachistocrona e rispetto alle curve di pari lunghezza della sezione 4.3 guadagnano poco tempo:

| Confronto | Parabola | Arco di circonferenza |
|---|---|---|
| Lunghezza in più rispetto alla brachistocrona | 2.93% | 3.13% |
| Tempo in meno rispetto alla curva di pari lunghezza | 0.13% | 0.17% |
| Tempo in più rispetto alla brachistocrona | 3.48% | 0.74% |

La brachistocrona resta la più veloce fra tutte le curve con gli stessi estremi, in gravità uniforme, con partenza da fermo e senza attrito. L'ordine di arrivo non cambia: $t_c<t_{a,\min}<t_{p,\min}$.

La telemetria di queste due curve, con i relativi grafici, è sviluppata in [Telemetria analitica delle curve di tempo minimo](telemetria-tempo-minimo.md); le altre telemetrie e gli altri grafici restano riferiti al confronto a pari lunghezza.

## 5. Telemetria analitica

Le leggi di spazio percorso, velocità, accelerazione e strappo per brachistocrona, parabola e arco di circonferenza di pari lunghezza sono sviluppate nei documenti:

- [Telemetria analitica nel tempo](telemetria-tempo.md).
- [Telemetria analitica nello spazio percorso](telemetria-spazio.md).

Quelle della parabola e dell'arco di tempo minimo della sezione 4.4, nel tempo e nello spazio percorso, sono nel documento [Telemetria analitica delle curve di tempo minimo](telemetria-tempo-minimo.md).

Quelle della catenaria con la lunghezza della brachistocrona (sezione 7) e della catenaria di tempo minimo (sezione 7.4) sono nel documento [Telemetria analitica della catenaria](telemetria-catenaria.md).

Le stesse grandezze in funzione della coordinata orizzontale $x$, per le curve di pari lunghezza (catenaria compresa) e per la parabola e l'arco di tempo minimo, sono nel documento [Telemetria analitica in funzione della coordinata orizzontale](telemetria-x.md).

Lo spazio percorso $s$ è la lunghezza d'arco misurata da A.

## 6. Estremi a quote diverse

Siano $A=(x_0,h)$ e $B=(x_0+d,h-\mu d)$, con $d>0$ e $\mu\geq0$. Ora $d$ è la distanza orizzontale tra gli estremi, $\mu$ il dislivello diviso per $d$ e $\overline{AB}=d\sqrt{1+\mu^2}$. La partenza, da fermo, è in A, l'estremo più alto; se B sta a sinistra di A, si riflettono le curve rispetto alla verticale per A. Il caso $\mu=0$ è quello delle sezioni precedenti. In questa sezione $\kappa_0$ indica la costante della sezione 3.1.

### 6.1. Brachistocrona

È l'arco di cicloide con la cuspide in A:

$$x=x_0+r(\theta-\sin\theta),\qquad y=h-r(1-\cos\theta),\quad 0\leq\theta\leq\theta_B,$$

dove $\theta_B$ e $r$ sono determinati da

$$\frac{1-\cos\theta_B}{\theta_B-\sin\theta_B}=\mu,\qquad r=\frac{d}{\theta_B-\sin\theta_B}.$$

Il primo membro decresce strettamente su $(0,2\pi]$, da $+\infty$ a zero: la sua derivata ha numeratore $2\sin\frac\theta2\left(\theta\cos\frac\theta2-2\sin\frac\theta2\right)$, negativo su $(0,2\pi)$. Quindi $\theta_B$ esiste ed è unico. La lunghezza è $L_c=4r\left(1-\cos\frac{\theta_B}2\right)$ e il suo rapporto con la distanza orizzontale è

$$\lambda(\mu)=\frac{L_c}d=\frac{4\left(1-\cos(\theta_B/2)\right)}{\theta_B-\sin\theta_B}.$$

Per $\mu=0$ si ha $\theta_B=2\pi$ e $\lambda=4/\pi$.

### 6.2. Parabola

Con asse verticale e concavità verso l'alto,

$$y=h-\mu(x-x_0)+\frac{\kappa}{d}(x-x_0)(x-x_0-d),\qquad\kappa>0.$$

Con $u=2(x-x_0)/d-1$ la pendenza è $\kappa u-\mu$, e

$$\frac{L_p}d=F(\kappa,\mu)=\frac12\int_{-1}^1\sqrt{1+(\kappa u-\mu)^2}\thinspace du.$$

$F(\kappa,0)$ è la funzione $F(\kappa)$ della sezione 3.1, e $F(0,\mu)=\sqrt{1+\mu^2}$ corrisponde al segmento AB. La derivata rispetto a $\kappa$ è nulla in $\kappa=0$ e la derivata seconda è positiva, quindi $F$ cresce strettamente per $\kappa>0$; inoltre $F\geq\kappa/2$. Poiché l'arco di cicloide è più lungo della corda, cioè $\lambda(\mu)>\sqrt{1+\mu^2}$, l'equazione

$$F(\kappa,\mu)=\lambda(\mu)$$

ha un'unica soluzione positiva $\kappa(\mu)$, con $\kappa(0)=\kappa_0$. Dipende soltanto da $\mu$, non dalla posizione né dalla scala.

### 6.3. Arco di circonferenza

Per l'arco inferiore di corda AB e semiangolo al centro $\alpha$ la condizione di lunghezza è

$$\frac{\alpha}{\sin\alpha}=\frac{L_c}{\overline{AB}}=\frac{\lambda(\mu)}{\sqrt{1+\mu^2}}.$$

Il secondo membro è maggiore di 1 e minore di $\pi/2$, quindi esiste un'unica soluzione $\alpha(\mu)\in(0,\pi/2)$. Per la maggiorazione, poniamo $T=\theta_B/2$:

- se $T\leq\pi/2$, lungo la cicloide la tangente ruota di un angolo $T$: proiettando sulla direzione bisettrice si ha $\overline{AB}\geq L_c\cos(T/2)$, quindi $L_c/\overline{AB}\leq\sqrt2$;
- se $T>\pi/2$, si ha $\overline{AB}\geq d=r(2T-\sin2T)\geq2rT$, quindi $L_c/\overline{AB}\leq2(1-\cos T)/T$; il massimo di questa funzione, raggiunto dove $\tan(T/2)=T$, vale circa 1.45.

### 6.4. Vicino alla quota uguale

Non è stata individuata una forma esplicita di $\kappa(\mu)$ in funzione di $\kappa_0$, né dimostrata la sua impossibilità. Vale però uno sviluppo per $\mu\to0^+$. Posto $\theta_B=2\pi-\varepsilon$, si ha $\mu=\varepsilon^2/(4\pi)+O(\varepsilon^4)$ e

$$\lambda(\mu)=\frac4\pi-\mu+\frac{8}{3\sqrt\pi}\mu^{3/2}+O(\mu^2).$$

D'altra parte $F(\kappa,\mu)=F(\kappa)+O(\mu^2)$, uniformemente per $\kappa$ vicino a $\kappa_0$, e $F'(\kappa)=\left(\sqrt{1+\kappa^2}-F(\kappa)\right)/\kappa$. Ne segue

$$\boxed{\kappa(\mu)=\kappa_0-C\mu+\frac{8C}{3\sqrt\pi}\mu^{3/2}+O(\mu^2)},\qquad
C=\frac{\kappa_0}{\sqrt{1+\kappa_0^2}-4/\pi}\approx3.062609.$$

Il termine in $\mu^{3/2}$ mostra che $\kappa(\mu)$ non è sviluppabile in serie di potenze di $\mu$ in zero. Trascurando il resto, l'errore è circa 0.0004 per $\mu=0.01$ e circa 0.03 per $\mu=0.1$.

La parabola di tempo minimo della sezione 4.4 risponde a una condizione diversa, sul tempo: per il suo parametro non è stata individuata una relazione con $\kappa_0$.

### 6.5. Estremi quasi sulla stessa verticale

Per $\mu\to\infty$ il parametro cresce in proporzione al dislivello:

$$\boxed{\lim_{\mu\to\infty}\frac{\kappa(\mu)}{\mu}=q},\qquad\frac{\mathrm{artanh}\thinspace q}{q}=\frac98,\qquad q\approx0.551189.$$

Infatti $\theta_B\to0$ e

$$\frac{L_c}{\overline{AB}}=1+\frac1{16\mu^2}+O(\mu^{-4}).$$

Per la parabola con $\kappa=k\mu$ e $0<k<1$ la pendenza è $-\mu(1-ku)$, sempre negativa, e

$$\frac{F(k\mu,\mu)}{\sqrt{1+\mu^2}}=1+\frac1{2\mu^2}\left(\frac{\mathrm{artanh}\thinspace k}{k}-1\right)+O(\mu^{-4}).$$

Il coefficiente di $1/\mu^2$ cresce strettamente con $k$ e vale $1/16$ per $k=q$. Scelti $k_1<q<k_2$ in $(0,1)$, per $\mu$ abbastanza grande si ha quindi $F(k_1\mu,\mu)<\lambda(\mu)<F(k_2\mu,\mu)$. Poiché $F$ cresce con $\kappa$, ne segue $k_1<\kappa(\mu)/\mu<k_2$, da cui il limite.

Fra i due estremi $\kappa(\mu)$ non è monotona: nei calcoli numerici scende fino a circa 0.93, per $\mu$ vicino a 0.7, e poi cresce.

### 6.6. Arco di tempo minimo

Per ogni $\mu\geq0$, fra gli archi inferiori con $0<\alpha\leq\pi/2$ ce n'è uno solo di tempo minimo, e il suo semiangolo è minore di $\pi/2$.

Sia $\gamma=\arctan\mu$ l'inclinazione della corda. Percorrendo l'arco da A, la tangente forma con l'orizzontale l'angolo $2\alpha v^2-\alpha-\gamma$, con $0\leq v\leq1$, e la conservazione dell'energia dà

$$t_a(\alpha)=\sqrt{\frac{2\thinspace\overline{AB}}{g}}\int_0^1f(\alpha,v)\thinspace dv,\qquad
f(\alpha,v)=\frac{\alpha v}{\sqrt{\sin\alpha\thinspace\sin(\alpha v^2)\thinspace\sin\left(\gamma+\alpha(1-v^2)\right)}}.$$

Per $0<v<1$ si ha

$$\frac{\partial^2\ln f}{\partial\alpha^2}=-\frac1{\alpha^2}+\frac1{2\sin^2\alpha}+\frac{v^4}{2\sin^2(\alpha v^2)}+\frac{(1-v^2)^2}{2\sin^2\left(\gamma+\alpha(1-v^2)\right)}>0,$$

perché $\sin z<z$ per $z>0$, quindi il secondo e il terzo termine superano ciascuno $1/(2\alpha^2)$. Dunque $f$ è strettamente log-convessa in $\alpha$ e, per la disuguaglianza di Hölder, lo è anche il suo integrale: $\ln t_a$ è strettamente convesso e ha al più un punto di minimo.

Il minimo esiste e non sta agli estremi dell'intervallo. La derivata prima è

$$\frac{\partial\ln f}{\partial\alpha}=\frac1\alpha-\frac{\cot\alpha}2-\frac{v^2\cot(\alpha v^2)}2-\frac{(1-v^2)\cot\left(\gamma+\alpha(1-v^2)\right)}2.$$

Per $\alpha$ lontano da zero si può derivare sotto il segno di integrale: le derivate di $f$ rispetto ad $\alpha$ sono il prodotto di $f$ per quantità limitate, e $f$ è limitata, tranne per $\mu=0$, quando vicino a $v=1$ cresce come $(1-v^2)^{-1/2}$, che è comunque integrabile.

In $\alpha=\pi/2$ si ha $\cot\alpha=0$, mentre $v^2\cot(\alpha v^2)$ e $(1-v^2)\cot\left(\gamma+\alpha(1-v^2)\right)$ sono entrambi minori di $1/\alpha$, perché $z\cot z<1$ per $0<z<\pi$ e la cotangente decresce. La derivata è quindi positiva: alla fine dell'intervallo $t_a$ cresce.

Per $\alpha\to0^+$, se $\mu=0$ il tempo diverge. Se $\mu>0$, $t_a$ tende al tempo di discesa lungo il segmento AB e la derivata di $\ln t_a$ tende a $-1/(3\mu)$: all'inizio dell'intervallo il tempo diminuisce.

Per la parabola l'unicità del minimo non è dimostrata.

## 7. Catenaria

La catenaria è la forma di equilibrio di una catena omogenea e flessibile appesa per gli estremi in un campo gravitazionale uniforme. **Non è una conica**, e il titolo di questa nota non la comprende: la si considera qui come quarta curva di confronto, perché ha la stessa struttura della parabola e della circonferenza. È un arco che sta sotto gli estremi, simmetrico quando questi sono alla stessa quota, e la sua lunghezza si uguaglia a quella della brachistocrona con una sola condizione.

Somiglia a una parabola ma ne differisce: da $a\cosh(z/a)=a+z^2/(2a)+z^4/(24a^3)+\cdots$ si vede che la parabola che la approssima nel vertice se ne scosta dal quarto ordine in $z$.

La famiglia considerata è

$y=c+a\cosh\frac{x-x_c}a,\qquad a>0,$

con il vertice, cioè il punto più basso, in $(x_c,c+a)$. La scala $a$ è il raggio di curvatura nel vertice. A differenza di $\kappa$ e di $\alpha$, che sono numeri puri, $a$ ha le dimensioni di una lunghezza: per estremi alla stessa quota è invariante il rapporto $a/d$.

### 7.1. Estremi alla stessa quota

Per simmetria $x_c=x_0+d/2$, e il passaggio per A e per B dà

$y=h+a\cosh\frac{x-x_0-d/2}a-a\cosh\frac d{2a}.$

La lunghezza dell'arco è $L_k=\int\cosh\frac{x-x_c}a\thinspace dx=2a\sinh\frac d{2a}$. Con $s=d/(2a)$ risulta $L_k=d\thinspace\dfrac{\sinh s}s$, e imponendo $L_k=L_c=4d/\pi$ si ottiene

$\boxed{\frac{\sinh s}s=\frac4\pi}.$

La funzione $\sinh s/s$ è strettamente crescente per $s>0$, perché la sua derivata ha numeratore $s\cosh s-\sinh s>0$ (infatti $\tanh s<s$). Vale 1 in zero e diverge all'infinito. Poiché $4/\pi>1$, esiste un'unica soluzione, $s\approx1.2328$, cioè

$\frac ad=\frac1{2s}\approx0.4056.$

Come la parabola, e a differenza della circonferenza, la catenaria ammette ogni rapporto di lunghezza $\lambda=L/d>1$: per ciascuno c'è un solo arco. Anche $s$ è indipendente da $x_0$, da $h$ e da $d$. La freccia, cioè la distanza del vertice dalla corda AB, vale $a(\cosh s-1)\approx0.3493\thinspace d$.

Con la lunghezza della brachistocrona la catenaria è molto vicina alla parabola della sezione 3.1, che ha freccia $\kappa/4\approx0.3551\thinspace d$. Un calcolo numerico mostra che la distanza verticale fra le due curve, con gli stessi estremi, è al massimo $0.0079\thinspace d$: la si raggiunge a circa $0.12\thinspace d$ dagli estremi, mentre al centro è minore.

### 7.2. Estremi a quote diverse

Siano $A=(x_0,h)$ e $B=(x_0+d,h-\mu d)$ come nella sezione 6, e siano $u=x-x_0$, $w=y-h$. Indichiamo con $\xi$ l'ascissa $u$ del vertice. La catenaria per A è $w=a\cosh\frac{u-\xi}a-a\cosh\frac\xi a$, che per la formula di prostaferesi si scrive

$w=-2a\sinh\frac u{2a}\thinspace\sinh\frac{2\xi-u}{2a}.$

Il passaggio per B dà

$\sinh\frac{2\xi-d}{2a}=\frac{\mu d}{2a\sinh\frac d{2a}}.$

La lunghezza dell'arco da A a B è

$L_k=a\left[\sinh\frac{d-\xi}a+\sinh\frac\xi a\right]=2a\sinh\frac d{2a}\thinspace\cosh\frac{d-2\xi}{2a},$

e, sostituendo la condizione appena ricavata in $\cosh^2=1+\sinh^2$,

$L_k^2=(\mu d)^2+\left(2a\sinh\frac d{2a}\right)^2.$

Con $s=d/(2a)$ e $L_k=L_c=\lambda(\mu)d$, dove $\lambda(\mu)$ è il rapporto della sezione 6.1, l'equivalenza diventa

$\boxed{\frac{\sinh s}s=\sqrt{\lambda(\mu)^2-\mu^2}}.$

La brachistocrona non è il segmento AB, quindi è più lunga della corda: $\lambda^2>1+\mu^2$ e il secondo membro supera 1. Poiché $\sinh s/s$ cresce strettamente da 1 all'infinito, esiste un'unica $s>0$, dunque un'unica catenaria della famiglia con gli estremi e la lunghezza richiesti. Il vertice sta in

$\xi=\frac d2+a\thinspace\mathrm{arsinh}\frac{\mu s}{\sinh s}\geq\frac d2.$

Per $\mu=0$ si ritrova il caso della sezione 7.1. Se $\xi>d$ il vertice non appartiene all'arco: la discesa non risale mai e arriva in B con velocità non nulla.

### 7.3. Tempo di discesa

Con partenza da fermo in A e senza attrito la velocità è $\sqrt{2g(-w)}$, con $-w=2a\sinh\frac u{2a}\sinh\frac{2\xi-u}{2a}$, e l'elemento d'arco è $\cosh\frac{u-\xi}a\thinspace du$. Il tempo ha una singolarità integrabile in A e, per $\mu=0$, anche in B. La sostituzione $u=2\xi\sin^2(\psi/2)$, con $0\leq\psi\leq\psi_B$ e $\sin^2(\psi_B/2)=d/(2\xi)$, la elimina e dà

$t_k=\sqrt{\frac ag}\int_0^{\psi_B}\frac{\cosh\left(\frac\xi a\cos\psi\right)\thinspace d\psi}{\sqrt{\mathrm S\left(\frac\xi a\sin^2\frac\psi2\right)\mathrm S\left(\frac\xi a\cos^2\frac\psi2\right)}},\qquad\mathrm S(z)=\frac{\sinh z}z.$

Per $\mu=0$ si ha $\xi=d/2$ e $\psi_B=\pi$. Con le coordinate in metri della sezione 4.3 ($d=2$, $a\approx0.8112\thinspace\mathrm{m}$) il tempo è $t_k\approx1.1635\thinspace\mathrm{s}$: il 2.80% in più della brachistocrona, l'1.86% in più dell'arco di circonferenza e lo 0.79% in meno della parabola. Per estremi alla stessa quota l'ordine di arrivo è quindi $t_c<t_a<t_k<t_p$.

Per quote diverse la [pagina interattiva](https://isghe.github.io/equivalenza-cicloide-coniche/) calcola numericamente questo integrale; a richiesta mostra anche la catenaria di tempo minimo (sezione 7.4). La telemetria della catenaria è sviluppata nel documento [Telemetria analitica della catenaria](telemetria-catenaria.md).

### 7.4. Catenaria di tempo minimo

Come nella sezione 4.4, si cerca nella famiglia della sezione 7.1, con estremi alla stessa quota, la catenaria più veloce, senza imporre la lunghezza della brachistocrona. Con $d=2$ e $s=d/(2a)=1/a$ il tempo di discesa della sezione 7.3 diventa

$t_k(s)=\frac1{\sqrt{gs}}\int_0^\pi\frac{\cosh(s\cos\psi)\thinspace d\psi}{\sqrt{\mathrm S\left(s\sin^2\frac\psi2\right)\mathrm S\left(s\cos^2\frac\psi2\right)}}.$

Annullando la derivata di $\ln t_k$ rispetto a $s$ si ottiene:

| Curva | Parametro | $\lambda=L/d$ | Tempo (s) |
|---|---|---|---|
| Catenaria di pari lunghezza | $s\approx1.2328$ | 1.2732 | 1.1635 |
| Catenaria di tempo minimo | $s_{\min}\approx1.3127$ | 1.3130 | 1.1617 |

I tempi sono in secondi, con le stesse coordinate in metri della sezione 4.3. La catenaria di tempo minimo ha $a_{\min}\approx0.7618\thinspace\mathrm{m}$ ed è più lunga del 3.12% della brachistocrona; rispetto alla catenaria di pari lunghezza guadagna lo 0.15% di tempo, mentre resta più lenta della brachistocrona del 2.64%. Fra le tre famiglie l'ordine di arrivo è $t_c<t_{a,\min}<t_{k,\min}<t_{p,\min}$, con $t_{a,\min}$ e $t_{p,\min}$ della sezione 4.4.

Il minimo è stato cercato numericamente e la sua unicità non è dimostrata. Su 2001 punti con $s$ in progressione geometrica fra 0.05 e 40, la derivata di $\ln t_k$ cambia segno una sola volta, da negativa a positiva: il tempo diminuisce prima del minimo e cresce dopo. Non si escludono altri estremi fra due punti della griglia o fuori da questo intervallo.

## 8. Stato della questione

Le condizioni di equivalenza definiscono esattamente una parabola e un arco inferiore di circonferenza per ogni coppia di estremi alla stessa quota, nelle famiglie descritte; la sezione 6 estende il risultato a estremi a quote diverse, non sulla stessa verticale. La catenaria della sezione 7, che non è una conica, rispetta lo stesso schema: un solo arco per ogni coppia di estremi non sulla stessa verticale. Il termine **coniche** nel titolo indica il quadro generale; i casi trattati in questa nota sono parabola e circonferenza, la cui eccentricità è fissata rispettivamente a $e=1$ ed $e=0$. Le parabole sono tutte simili tra loro, e così le circonferenze: nessuna delle due famiglie di coniche ha un parametro libero di forma. Gli archi con la lunghezza della brachistocrona sono simili fra loro, nella stessa famiglia, quando gli estremi sono alla stessa quota; a quote diverse la loro forma dipende da $\mu$. Per estendere il confronto a ellissi non circolari ($0<e<1$) o iperboli ($e>1$), occorrerebbe fissare anche l'eccentricità, o un'altra condizione equivalente che ne determini la forma.

Per la costante $\kappa$ non è stata individuata una forma esplicita mediante costanti note e funzioni elementari, né dimostrata la sua impossibilità. Non è stata accertata l'originalità, nella letteratura matematica, della costante, di $q$ e dello sviluppo della sezione 6.4. Il nome «costante di equivalenza parabolico-cicloidale» e la normalizzazione adottati sono provvisori.

## Grafici, test e licenze

I grafici sono generati da [scripts/genera_grafici.py](scripts/genera_grafici.py). Lo script e i test in `tests/` usano la sola libreria standard di Python (provati con Python 3.14 su Windows); fanno eccezione `tests/test_site.py` e `tests/test_interface.py`, che richiedono anche Node.js (provati con la versione 24) e, se manca, vengono saltati. Dalla radice del progetto:

```sh
python scripts/genera_grafici.py --verifica   # confronta i grafici senza scrivere
python scripts/genera_grafici.py              # riscrive i grafici
python -m unittest discover tests             # esegue i test
```

La [pagina interattiva](https://isghe.github.io/equivalenza-cicloide-coniche/), in inglese, permette di spostare A e B, anche a quote diverse, e ridisegna le quattro curve di pari lunghezza (brachistocrona, parabola, arco di circonferenza e catenaria) con i relativi tempi di discesa; a richiesta mostra anche la parabola, l'arco di circonferenza e la catenaria di tempo minimo. Una casella per ciascuna delle sette curve permette di mostrarla o nasconderla, insieme alle sue righe nelle tabelle; fa eccezione la riga del tempo della brachistocrona, che resta sempre come riferimento delle percentuali. Si apre nel browser anche dalla copia locale del progetto, con [docs/index.html](docs/index.html). Per quote diverse le curve di pari lunghezza sono quelle della sezione 6 (per la catenaria, della sezione 7.2) e i valori sono calcolati numericamente; per l'arco di tempo minimo si veda la sezione 6.6, mentre la parabola e la catenaria di tempo minimo a quote diverse non sono trattate in questa nota.

© 2026 Isidoro Ghezzi.

- Testi e grafici: [Creative Commons Attribuzione 4.0 Internazionale (CC BY 4.0)](LICENSE-CC-BY-4.0).
- Codice in `scripts/`, `tests/` e `docs/`: [licenza MIT](LICENSE-MIT).
