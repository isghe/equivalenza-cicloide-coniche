# Costante di equivalenza parabolico-cicloidale

*Nota matematica — 5 dicembre 2026. Denominazione provvisoria.*

## 1. Problema

Siano $A=(x_0,h)$ e $B=(x_0+d,h)$, con $d>0$. Determinare la parabola ad asse verticale, concava verso l'alto, passante per A e B e avente la stessa lunghezza d'arco della brachistocrona tra A e B, in assenza di attrito e con partenza da fermo.

![geometria.svg](grafici-coerenti\geometria.svg)

## 2. Brachistocrona

La brachistocrona è un arco completo di cicloide, parametrizzato da

$$x=x_0+r(\theta-\sin\theta),\qquad y=h-r(1-\cos\theta),\quad 0\leq\theta\leq2\pi.$$

Poiché $d=2\pi r$, la lunghezza è

$$L_c=8r=\frac{4d}{\pi}.$$

## 3. Parabola equivalente

Scriviamo

$$y=h+\frac{\kappa}{d}(x-x_0)(x-x_0-d),\qquad \kappa>0.$$

Il parametro adimensionale $\kappa$ coincide con il valore assoluto della pendenza agli estremi. Con $u=2(x-x_0)/d-1$, la lunghezza diventa

$$L_p=d\int_0^1\sqrt{1+\kappa^2u^2}\,du
=\frac d2\left(\sqrt{1+\kappa^2}+\frac{\operatorname{arsinh}\kappa}{\kappa}\right).$$

## 4. Definizione esatta della costante

Imponendo $L_p=L_c$ si ottiene

$$\boxed{\sqrt{1+\kappa^2}+\frac{\operatorname{arsinh}\kappa}{\kappa}=\frac8\pi}.$$

Definiamo la **costante di equivalenza parabolico-cicloidale** come l'unica radice positiva di questa equazione.

La funzione integrale $F(k)=\int_0^1\sqrt{1+k^2u^2}\,du$ è continua, strettamente crescente per $k>0$, vale 1 in zero e diverge all'infinito. Poiché $4/\pi>1$, la soluzione esiste ed è unica.

La costante è indipendente da $x_0$, $h$ e $d$.

## 5. Valore numerico

Calcolo numerico ad alta precisione:

$$\kappa\approx1.42024002658388143161997877563228876296418618371895667739729.$$

Per $A=(-1,0)$ e $B=(1,0)$, con $d=2$:

$$y=\frac{\kappa}{2}(x^2-1),\qquad -1\leq x\leq1.$$

Il coefficiente quadratico è circa 0.71012001329194072; il vertice è $(0,-\kappa/2)$, a quota circa -0.71012001329194072. Entrambe le curve hanno lunghezza esatta $8/\pi$.

## 6. Stato della questione

La definizione implicita è esatta; soltanto la rappresentazione decimale è approssimata. Non è stata individuata una forma esplicita mediante costanti note e funzioni elementari, né dimostrata la sua impossibilità. Non è stata accertata l'originalità della costante nella letteratura matematica. Il nome e la normalizzazione adottati sono provvisori.

La telemetria analitica è disponibile in due documenti:

- [Telemetria analitica nel tempo](telemetria-tempo.md).
- [Telemetria analitica nello spazio percorso](telemetria-spazio.md).
