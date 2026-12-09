## 11. Telemetria analitica delle curve di tempo minimo

Consideriamo ancora $A=(-1,0)$ e $B=(1,0)$, con coordinate in metri, partenza da fermo e assenza di attrito, e il valore di $g$ dichiarato nel [README](README.md). Le telemetrie [nel tempo](telemetria-tempo.md) e [nello spazio percorso](telemetria-spazio.md) confrontano la brachistocrona con la parabola e l'arco inferiore di circonferenza che hanno la sua stessa lunghezza. Qui si sviluppano le stesse grandezze per la parabola e per l'arco che, nelle rispettive famiglie, hanno il tempo di discesa minimo (sezione 4.4 del README), sempre a confronto con la brachistocrona e con le curve di pari lunghezza.

Gli indici $c$, $p$ e $a$ identificano ancora la brachistocrona, la parabola e l'arco; l'indice $\min$ distingue le due curve di tempo minimo ($p,\min$ e $a,\min$). Le formule delle sezioni 9 e 10 dipendono dalla parabola solo per mezzo di $\kappa$ e dall'arco solo per mezzo di $\alpha$ e $R=1/\sin\alpha$: restano valide per le curve di tempo minimo, con $\kappa=\kappa_{\min}$ e $\alpha=\alpha_{\min}$. Cambia soltanto la lunghezza percorsa, che non è più $8/\pi$, e di conseguenza cambiano i domini e i tempi di arrivo.

**Indice**

- [11.1. Parametri, lunghezze e tempi di arrivo](#111-parametri-lunghezze-e-tempi-di-arrivo)
- [11.2. Leggi nel tempo](#112-leggi-nel-tempo)
- [11.3. Leggi nello spazio percorso](#113-leggi-nello-spazio-percorso)
- [11.4. Valori caratteristici](#114-valori-caratteristici)
- [11.5. Grafici nel tempo](#115-grafici-nel-tempo)
- [11.6. Grafici nello spazio percorso](#116-grafici-nello-spazio-percorso)

### 11.1. Parametri, lunghezze e tempi di arrivo

Con $d=2$ la parabola $y=\kappa(x^2-1)/2$ ha lunghezza $\sqrt{1+\kappa^2}+\mathrm{arsinh}\thinspace\kappa/\kappa$ e l'arco di semiangolo $\alpha$ e raggio $R=1/\sin\alpha$ ha lunghezza $2R\alpha$. I tempi di arrivo sono quelli della sezione 4.4 del README.

| Curva | Parametri | Lunghezza (m) | Tempo di arrivo (s) |
|---|---|---|---|
| Brachistocrona | $r=1/\pi$ | 2.546479 | 1.131801925 |
| Parabola di tempo minimo | $\kappa_{\min}\approx1.532367$ | 2.621109 | 1.171240479 |
| Arco di tempo minimo | $\alpha_{\min}\approx1.243324\ \text{rad}$, $R_{\min}\approx1.056124$ | 2.626209 | 1.140218057 |

La lunghezza della brachistocrona è $8/\pi$. Le due curve di tempo minimo sono più lunghe e hanno tempi di arrivo ordinati come $t_c<t_{a,\min}<t_{p,\min}$.

### 11.2. Leggi nel tempo

Per la parabola, con $\kappa=\kappa_{\min}$, poniamo $x=-\cos\varphi$ e

$$T(\varphi)=\frac1{\sqrt{g\kappa}}\int_0^\varphi\sqrt{1+\kappa^2\cos^2 u}\thinspace du,\qquad
\varphi(t)=T^{-1}(t),\qquad D(t)=1+\kappa^2\cos^2\varphi(t),$$

per $0\leq t\leq t_{p,\min}=T(\pi)$. Per l'arco, con $\alpha=\alpha_{\min}$ e $R=R_{\min}$, poniamo

$$H(\beta)=\sqrt{\frac{R}{2g}}\int_{-\alpha}^{\beta}\frac{du}{\sqrt{\cos u-\cos\alpha}},\qquad
\beta(t)=H^{-1}(t),$$

per $0\leq t\leq t_{a,\min}=H(\alpha)$. Lo spazio percorso è

$$s_{p}(t)=\frac12\left[
\sqrt{1+\kappa^2}+\frac{\mathrm{arsinh}\thinspace\kappa}{\kappa}
-\cos\varphi(t)\sqrt{D(t)}
-\frac{\mathrm{arsinh}(\kappa\cos\varphi(t))}{\kappa}
\right],\qquad
s_{a}(t)=R\left[\alpha+\beta(t)\right].$$

Le altre grandezze sono quelle delle sezioni 9.3, 9.4 e 9.5. Per la brachistocrona valgono le formule già scritte, che non dipendono dalle altre curve.

| Grandezza | Parabola di tempo minimo | Arco di tempo minimo | Sezione |
|---|---|---|---|
| Velocità $v$ | $\sqrt{g\kappa}\sin\varphi$ | $\sqrt{2gR(\cos\beta-\cos\alpha)}$ | 9.3 |
| Accelerazione tangenziale $a_\tau$ | $\dfrac{g\kappa\cos\varphi}{\sqrt D}$ | $-g\sin\beta$ | 9.4.1 |
| Accelerazione normale $a_n$ | $\dfrac{g\kappa^2\sin^2\varphi}{D^{3/2}}$ | $2g(\cos\beta-\cos\alpha)$ | 9.4.2 |
| Strappo scalare $j_s$ | $-\dfrac{(g\kappa)^{3/2}\sin\varphi}{D^2}$ | $-\dfrac gR\thinspace v\cos\beta$ | 9.5.1 |
| Strappo tangenziale $j_\tau$ | $-\dfrac{(g\kappa)^{3/2}(1+\kappa^2)\sin\varphi}{D^3}$ | $-\dfrac{g}{R}\thinspace v\left(3\cos\beta-2\cos\alpha\right)$ | 9.5.2 |
| Strappo normale $j_n$ | $\dfrac{3g\kappa^2\sqrt{g\kappa}(1+\kappa^2)\sin\varphi\cos\varphi}{D^3}$ | $-\dfrac{3g}{R}\thinspace v\sin\beta$ | 9.5.3 |
| Derivata di $a_n$, $q_n$ | $\dfrac{g\kappa^2\sqrt{g\kappa}\sin\varphi\cos\varphi\left[2+\kappa^2\left(3-\cos^2\varphi\right)\right]}{D^3}$ | $-\dfrac{2g}{R}\thinspace v\sin\beta$ | 9.5.4 |

Nelle formule dell'arco $\beta=\beta(t)$ e $v=v_a(t)$; in quelle della parabola $\varphi=\varphi(t)$ e $D=D(t)$. Valgono le proprietà di simmetria e di segno già viste: velocità, accelerazione normale, strappo scalare e strappo tangenziale sono simmetrici rispetto a $t_{p,\min}/2$ e $t_{a,\min}/2$; accelerazione tangenziale, strappo normale e $q_n$ sono antisimmetrici.

### 11.3. Leggi nello spazio percorso

Il dominio è $0\leq s\leq L_{p,\min}$ per la parabola e $0\leq s\leq L_{a,\min}$ per l'arco, con le lunghezze della sezione 11.1. Per la parabola, con $\kappa=\kappa_{\min}$, indichiamo con $X(s)=S^{-1}(s)$ l'inversa della lunghezza d'arco $S(x)$ della sezione 10.2.1 e poniamo $D(s)=1+\kappa^2X(s)^2$, $U(s)=\sqrt{1-X(s)^2}$. Per l'arco, con $\alpha=\alpha_{\min}$ e $R=R_{\min}$, poniamo $\beta(s)=s/R-\alpha$ e $\Delta(s)=\cos\beta(s)-\cos\alpha$. Il tempo trascorso è

$$t_p(s)=\frac1{\sqrt{g\kappa}}\int_0^{\Phi(s)}\sqrt{1+\kappa^2\cos^2u}\thinspace du,\quad\Phi(s)=\arccos[-X(s)],\qquad
t_a(s)=\sqrt{\frac{R}{2g}}\int_{-\alpha}^{\beta(s)}\frac{du}{\sqrt{\cos u-\cos\alpha}}.$$

Le altre grandezze sono quelle delle sezioni 10.3, 10.4 e 10.5:

| Grandezza | Parabola di tempo minimo | Arco di tempo minimo | Sezione |
|---|---|---|---|
| Velocità $v$ | $\sqrt{g\kappa}\thinspace U$ | $\sqrt{2gR\Delta}$ | 10.3 |
| Accelerazione tangenziale $a_\tau$ | $-\dfrac{g\kappa X}{\sqrt D}$ | $-g\sin\beta$ | 10.4.1 |
| Accelerazione normale $a_n$ | $\dfrac{g\kappa^2U^2}{D^{3/2}}$ | $2g\Delta$ | 10.4.2 |
| Strappo scalare $j_s$ | $-\dfrac{(g\kappa)^{3/2}U}{D^2}$ | $-\dfrac gR\thinspace v\cos\beta$ | 10.5.1 |
| Strappo tangenziale $j_\tau$ | $-\dfrac{(g\kappa)^{3/2}(1+\kappa^2)U}{D^3}$ | $-\dfrac{g}{R}\thinspace v\left(3\cos\beta-2\cos\alpha\right)$ | 10.5.2 |
| Strappo normale $j_n$ | $-\dfrac{3g\kappa^2\sqrt{g\kappa}(1+\kappa^2)XU}{D^3}$ | $-\dfrac{3g}{R}\thinspace v\sin\beta$ | 10.5.3 |
| Derivata di $a_n$, $q_n$ | $-\dfrac{g\kappa^2\sqrt{g\kappa}XU\left[2+\kappa^2\left(3-X^2\right)\right]}{D^3}$ | $-\dfrac{2g}{R}\thinspace v\sin\beta$ | 10.5.4 |

Nelle formule della parabola $X=X(s)$, $U=U(s)$ e $D=D(s)$; in quelle dell'arco $\beta=\beta(s)$, $\Delta=\Delta(s)$ e $v=v_a(s)$. Valgono le simmetrie rispetto a metà percorso già viste nella sezione 10.

### 11.4. Valori caratteristici

I valori seguenti sono riferiti alla brachistocrona, alle curve di pari lunghezza (sezioni 9 e 10) e alle curve di tempo minimo, con $g$ come nel README. Le espressioni in forma chiusa sono quelle delle sezioni 9.3.4, 9.4.1.4, 9.4.2.4, 9.5.1.4 e 9.5.2.4, calcolate con i parametri di tempo minimo; i massimi di $j_n$ e di $q_n$ sono stati ottenuti numericamente, come nelle sezioni 9.5.3.4 e 9.5.4.4, e si raggiungono in punti interni. Per l'accelerazione tangenziale, $j_n$ e $q_n$ è riportato il massimo e il minimo è il suo opposto; per lo strappo scalare e per quello tangenziale è riportato il minimo e il massimo è zero.

| Grandezza | Brachistocrona | Parabola, pari lunghezza | Parabola, tempo minimo | Arco, pari lunghezza | Arco, tempo minimo |
|---|---|---|---|---|---|
| Velocità massima (m/s) | 3.53419 | 3.73263 | 3.87718 | 3.61391 | 3.74916 |
| Accelerazione tangenziale massima (m/s²) | $g$ | 8.02116 | 8.21541 | 9.05014 | 9.28868 |
| Accelerazione normale massima (m/s²) | $g$ | 19.78757 | 23.03534 | 12.04872 | 13.30922 |
| Strappo scalare minimo (m/s³) | $-27.23005$ | $-52.00512$ | $-58.28378$ | $-32.70638$ | $-34.82474$ |
| Strappo tangenziale minimo (m/s³) | $-54.46010$ | $-156.90371$ | $-195.14273$ | $-72.87660$ | $-82.07143$ |
| Strappo normale massimo (m/s³) | 54.46010 | 116.00289 | 145.25998 | 50.22464 | 55.72827 |
| Derivata di $a_n$ massima (m/s³) | 27.23005 | 100.97064 | 128.24907 | 33.48309 | 37.15218 |

Rispetto alle curve di pari lunghezza, le curve di tempo minimo hanno, in tutte le grandezze della tabella, valori estremi di modulo maggiore: sono più profonde, quindi più veloci nel punto più basso, e hanno accelerazioni e strappi più intensi. Per la brachistocrona i valori sono quelli delle sezioni 9 e 10.

### 11.5. Grafici nel tempo

Le curve di tempo minimo sono tracciate con gli stessi colori dei grafici delle sezioni 9 e 10. Le scale dell'accelerazione normale e dello strappo tangenziale sono più ampie, perché i valori sono maggiori. Lo spazio percorso della parabola e dell'arco supera $8/\pi$.

![Spazio percorso nel tempo, curve di tempo minimo](grafici-coerenti/tempo-minimo-spazio-tempo.svg)

![Velocità nel tempo, curve di tempo minimo](grafici-coerenti/tempo-minimo-velocita-tempo.svg)

![Accelerazione tangenziale nel tempo, curve di tempo minimo](grafici-coerenti/tempo-minimo-accelerazione-tempo.svg)

![Accelerazione normale nel tempo, curve di tempo minimo](grafici-coerenti/tempo-minimo-accelerazione-normale-tempo.svg)

![Strappo scalare nel tempo, curve di tempo minimo](grafici-coerenti/tempo-minimo-strappo-tangenziale-tempo.svg)

![Strappo vettoriale tangenziale nel tempo, curve di tempo minimo](grafici-coerenti/tempo-minimo-strappo-vettoriale-tangenziale-tempo.svg)

![Strappo normale nel tempo, curve di tempo minimo](grafici-coerenti/tempo-minimo-strappo-normale-tempo.svg)

![Derivata dell'accelerazione normale nel tempo, curve di tempo minimo](grafici-coerenti/tempo-minimo-derivata-accelerazione-normale-tempo.svg)

### 11.6. Grafici nello spazio percorso

Lo spazio percorso è la lunghezza d'arco da A, non la coordinata orizzontale. Le curve terminano a lunghezze diverse: la brachistocrona in $8/\pi$, la parabola e l'arco di tempo minimo oltre quel valore.

![Tempo trascorso nello spazio percorso, curve di tempo minimo](grafici-coerenti/tempo-minimo-tempo-spazio.svg)

![Velocità nello spazio percorso, curve di tempo minimo](grafici-coerenti/tempo-minimo-velocita-spazio.svg)

![Accelerazione tangenziale nello spazio percorso, curve di tempo minimo](grafici-coerenti/tempo-minimo-accelerazione-spazio.svg)

![Accelerazione normale nello spazio percorso, curve di tempo minimo](grafici-coerenti/tempo-minimo-accelerazione-normale-spazio.svg)

![Strappo scalare nello spazio percorso, curve di tempo minimo](grafici-coerenti/tempo-minimo-strappo-tangenziale-spazio.svg)

![Strappo vettoriale tangenziale nello spazio percorso, curve di tempo minimo](grafici-coerenti/tempo-minimo-strappo-vettoriale-tangenziale-spazio.svg)

![Strappo normale nello spazio percorso, curve di tempo minimo](grafici-coerenti/tempo-minimo-strappo-normale-spazio.svg)

![Derivata dell'accelerazione normale nello spazio percorso, curve di tempo minimo](grafici-coerenti/tempo-minimo-derivata-accelerazione-normale-spazio.svg)
