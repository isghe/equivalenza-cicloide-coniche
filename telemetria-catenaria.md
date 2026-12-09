## 12. Telemetria analitica della catenaria

Consideriamo ancora $A=(-1,0)$ e $B=(1,0)$, con coordinate in metri, partenza da fermo e assenza di attrito, e il valore di $g$ dichiarato nel [README](README.md). Le telemetrie [nel tempo](telemetria-tempo.md) e [nello spazio percorso](telemetria-spazio.md) confrontano la brachistocrona con la parabola e con l'arco di circonferenza di pari lunghezza. Qui si sviluppano le stesse grandezze per la catenaria con la lunghezza della brachistocrona (sezione 7 del README) e per la catenaria di tempo di discesa minimo (sezione 7.4 del README). La catenaria non è una conica: il confronto è fuori dal quadro delle sezioni 3 e 4.

Con $d=2$ la catenaria della famiglia della sezione 7.1 del README è

$$y=a\left[\cosh\frac xa-\cosh\frac1a\right],\qquad -1\leq x\leq1,$$

e indichiamo con $b=1/a$ il parametro adimensionale: è la $s=d/(2a)$ del README, rinominata perché qui $s$ è lo spazio percorso. Gli indici $c$ e $k$ identificano la brachistocrona e la catenaria di pari lunghezza, e $k,\min$ la catenaria di tempo minimo.

**Indice**

- [12.1. Parametri, lunghezze e tempi di arrivo](#121-parametri-lunghezze-e-tempi-di-arrivo)
- [12.2. Leggi nel tempo](#122-leggi-nel-tempo)
- [12.3. Leggi nello spazio percorso](#123-leggi-nello-spazio-percorso)
- [12.4. Valori caratteristici](#124-valori-caratteristici)
- [12.5. Grafici nel tempo](#125-grafici-nel-tempo)
- [12.6. Grafici nello spazio percorso](#126-grafici-nello-spazio-percorso)

### 12.1. Parametri, lunghezze e tempi di arrivo

La lunghezza dell'arco è $L_k=2a\sinh b=2\sinh b/b$. La catenaria di pari lunghezza è l'unica con $\sinh b/b=4/\pi$. Quella di tempo minimo annulla la derivata di $\ln t_k$ rispetto a $b$, dove $t_k$ è il tempo di discesa della sezione 7.3 del README, e vale quanto detto nella sezione 7.4 sull'unicità del minimo.

| Curva | Parametri | Lunghezza (m) | Tempo di arrivo (s) |
|---|---|---|---|
| Brachistocrona | $r=1/\pi$ | 2.546479 | 1.131801925 |
| Catenaria di pari lunghezza | $b\approx1.232759$, $a\approx0.811188\thinspace\mathrm{m}$ | 2.546479 | 1.163463177 |
| Catenaria di tempo minimo | $b_{\min}\approx1.312685$, $a_{\min}\approx0.761797\thinspace\mathrm{m}$ | 2.625947 | 1.161710064 |

La catenaria di tempo minimo è più lunga del 3.12% della brachistocrona e arriva in B con lo 0.15% di tempo in meno rispetto alla catenaria di pari lunghezza. I tempi di arrivo sono ordinati come $t_c<t_{k,\min}<t_k$.

![Geometria delle traiettorie: brachistocrona e catenarie](grafici-coerenti/catenaria-geometria.svg)

### 12.2. Leggi nel tempo

Poniamo $x=-\cos\varphi$, con $0\leq\varphi\leq\pi$. Dalla conservazione dell'energia, la velocità è $v=\sqrt{2g(-y)}$ e, per la formula di prostaferesi,

$$v^2=2ga\left[\cosh b-\cosh(b\cos\varphi)\right]=4ga\sinh\left(b\sin^2\frac\varphi2\right)\sinh\left(b\cos^2\frac\varphi2\right).$$

La forma fattorizzata evita la cancellazione agli estremi. La lunghezza d'arco elementare è $ds=\cosh(b\cos\varphi)\sin\varphi\thinspace d\varphi$. Con $S(z)=\sinh z/z$ si ha quindi $dt=ds/v$ con integrando regolare, e definiamo la funzione tempo

$$T(\varphi)=\sqrt{\frac ag}\int_0^\varphi\frac{\cosh(b\cos u)\thinspace du}{\sqrt{S\left(b\sin^2\frac u2\right)S\left(b\cos^2\frac u2\right)}},\qquad
\varphi(t)=T^{-1}(t),\qquad C(t)=\cosh(b\cos\varphi(t)),$$

per $0\leq t\leq t_k=T(\pi)$. L'inversa $\varphi(t)$ è numerica, come per la parabola e per l'arco. Lo spazio percorso, in forma chiusa nella sola $\varphi$, è

$$s_k(t)=a\left[\sinh b-\sinh\left(b\cos\varphi(t)\right)\right].$$

Le formule valgono per entrambe le catenarie, con $b$ e $a=1/b$ della tabella della sezione 12.1. Le altre grandezze sono quelle delle sezioni 9.3, 9.4 e 9.5; la velocità $v$ che compare nelle righe seguenti è quella della prima riga.

| Grandezza | Catenaria | Sezione |
|---|---|---|
| Velocità $v$ | $\sqrt{2ga\left[\cosh b-\cosh(b\cos\varphi)\right]}$ | 9.3 |
| Accelerazione tangenziale $a_\tau$ | $g\tanh(b\cos\varphi)$ | 9.4.1 |
| Accelerazione normale $a_n$ | $\dfrac{v^2}{aC^2}$ | 9.4.2 |
| Strappo scalare $j_s$ | $-\dfrac{gv}{aC^3}$ | 9.5.1 |
| Strappo tangenziale $j_\tau$ | $-\dfrac{gv}{aC^3}-\dfrac{v^3}{a^2C^4}$ | 9.5.2 |
| Strappo normale $j_n$ | $\dfrac{3gv\tanh(b\cos\varphi)}{aC^2}+\dfrac{2v^3\sinh(b\cos\varphi)}{a^2C^4}$ | 9.5.3 |
| Derivata di $a_n$, $q_n$ | $\dfrac{2gv\tanh(b\cos\varphi)}{aC^2}+\dfrac{2v^3\sinh(b\cos\varphi)}{a^2C^4}$ | 9.5.4 |

Derivano dalle relazioni delle sezioni 9.4 e 9.5, $j_s=da_\tau/dt$, $j_\tau=j_s-v^3/\rho^2$, $q_n=da_n/dt$ e $j_n=q_n+va_\tau/\rho$, con $a_\tau=-g\sin\theta=-g\tanh(x/a)$, dove $\theta$ è l'inclinazione della tangente, il raggio di curvatura $\rho=aC^2$ e $d\rho/ds=2\sinh(x/a)=-2\sinh(b\cos\varphi)$. Nelle formule $\varphi=\varphi(t)$, $C=C(t)$ e $v=v_k(t)$. Valgono le proprietà di simmetria e di segno già viste: velocità, accelerazione normale, strappo scalare e strappo tangenziale sono simmetrici rispetto a metà del tempo di percorrenza; accelerazione tangenziale, strappo normale e $q_n$ sono antisimmetrici.

### 12.3. Leggi nello spazio percorso

Il dominio è $0\leq s\leq L_k$ per la catenaria di pari lunghezza e $0\leq s\leq L_{k,\min}$ per quella di tempo minimo. Dalla lunghezza d'arco $s=a\left[\sinh(x/a)+\sinh b\right]$ si ricava la coordinata orizzontale in forma chiusa, a differenza della parabola: posto

$$\sigma(s)=\frac sa-\sinh b,\qquad -\sinh b\leq\sigma\leq\sinh b,$$

si ha $x(s)=a\thinspace\mathrm{arsinh}\thinspace\sigma(s)$ e $C(s)=\cosh(x/a)=\sqrt{1+\sigma(s)^2}$. Il tempo trascorso resta l'integrale della sezione 12.2, calcolato fino a $\Phi(s)=\arccos\left[-a\thinspace\mathrm{arsinh}\thinspace\sigma(s)\right]$:

$$t_k(s)=\sqrt{\frac ag}\int_0^{\Phi(s)}\frac{\cosh(b\cos u)\thinspace du}{\sqrt{S\left(b\sin^2\frac u2\right)S\left(b\cos^2\frac u2\right)}}.$$

Questo integrale è l'unica parte numerica. Le altre grandezze sono quelle delle sezioni 10.3, 10.4 e 10.5:

| Grandezza | Catenaria | Sezione |
|---|---|---|
| Velocità $v$ | $\sqrt{2ga\left(\cosh b-C\right)}$ | 10.3 |
| Accelerazione tangenziale $a_\tau$ | $-\dfrac{g\sigma}{C}$ | 10.4.1 |
| Accelerazione normale $a_n$ | $\dfrac{v^2}{aC^2}$ | 10.4.2 |
| Strappo scalare $j_s$ | $-\dfrac{gv}{aC^3}$ | 10.5.1 |
| Strappo tangenziale $j_\tau$ | $-\dfrac{gv}{aC^3}-\dfrac{v^3}{a^2C^4}$ | 10.5.2 |
| Strappo normale $j_n$ | $-\dfrac{3g\sigma v}{aC^3}-\dfrac{2\sigma v^3}{a^2C^4}$ | 10.5.3 |
| Derivata di $a_n$, $q_n$ | $-\dfrac{2g\sigma v}{aC^3}-\dfrac{2\sigma v^3}{a^2C^4}$ | 10.5.4 |

Nelle formule $\sigma=\sigma(s)$, $C=C(s)$ e $v=v_k(s)$. Valgono le simmetrie rispetto a metà percorso già viste nella sezione 10, perché $\sigma(L_k-s)=-\sigma(s)$.

### 12.4. Valori caratteristici

I valori seguenti sono riferiti alla brachistocrona, alla parabola di pari lunghezza (sezioni 9 e 10) e alle due catenarie, con $g$ come nel README. Sia $v_{\max}$ la velocità nel punto più basso, dove $C=1$. Le espressioni in forma chiusa sono:

- $v_{\max}=\sqrt{2ga(\cosh b-1)}$, nel punto più basso;
- $a_{\tau,\max}=g\tanh b$, in A;
- $a_{n,\max}=2g(\cosh b-1)$, nel punto più basso, perché $a_n=2g(\cosh b-C)/C^2$ decresce al crescere di $C\leq\cosh b$;
- $j_{s,\min}=-gv_{\max}/a$ e $j_{\tau,\min}=-gv_{\max}/a-v_{\max}^3/a^2$, nel punto più basso, perché in valore assoluto i termini di $j_s$ e di $j_\tau$ decrescono al crescere di $C$.

I massimi di $j_n$ e di $q_n$ sono stati ottenuti numericamente e si raggiungono in punti interni, fra A e il punto più basso. Per l'accelerazione tangenziale, $j_n$ e $q_n$ è riportato il massimo e il minimo è il suo opposto; per lo strappo scalare e per quello tangenziale è riportato il minimo e il massimo è zero.

| Grandezza | Brachistocrona | Parabola, pari lunghezza | Catenaria, pari lunghezza | Catenaria, tempo minimo |
|---|---|---|---|---|
| Velocità massima (m/s) | 3.53419 | 3.73263 | 3.70197 | 3.85177 |
| Accelerazione tangenziale massima (m/s²) | $g$ | 8.02116 | 8.27354 | 8.48519 |
| Accelerazione normale massima (m/s²) | $g$ | 19.78757 | 16.89449 | 19.47515 |
| Strappo scalare minimo (m/s³) | $-27.23005$ | $-52.00512$ | $-44.76935$ | $-49.60091$ |
| Strappo tangenziale minimo (m/s³) | $-54.46010$ | $-156.90371$ | $-121.86979$ | $-148.07031$ |
| Strappo normale massimo (m/s³) | 54.46010 | 116.00289 | 84.19640 | 102.14181 |
| Derivata di $a_n$ massima (m/s³) | 27.23005 | 100.97064 | 69.33866 | 85.43614 |

Rispetto alla parabola di pari lunghezza, la catenaria ha valori estremi di modulo minore in tutte le grandezze della tabella, tranne l'accelerazione tangenziale, che è maggiore. La catenaria di tempo minimo, più profonda, ha valori estremi di modulo maggiore di quella di pari lunghezza in tutte le grandezze. Per la brachistocrona i valori sono quelli delle sezioni 9 e 10.

### 12.5. Grafici nel tempo

Le curve sono la brachistocrona, la catenaria di pari lunghezza e la catenaria di tempo minimo, con le lunghezze della sezione 12.1: lo spazio percorso della catenaria di tempo minimo supera $8/\pi$.

![Spazio percorso nel tempo, catenarie](grafici-coerenti/catenaria-spazio-tempo.svg)

![Velocità nel tempo, catenarie](grafici-coerenti/catenaria-velocita-tempo.svg)

![Accelerazione tangenziale nel tempo, catenarie](grafici-coerenti/catenaria-accelerazione-tempo.svg)

![Accelerazione normale nel tempo, catenarie](grafici-coerenti/catenaria-accelerazione-normale-tempo.svg)

![Strappo scalare nel tempo, catenarie](grafici-coerenti/catenaria-strappo-tangenziale-tempo.svg)

![Strappo vettoriale tangenziale nel tempo, catenarie](grafici-coerenti/catenaria-strappo-vettoriale-tangenziale-tempo.svg)

![Strappo normale nel tempo, catenarie](grafici-coerenti/catenaria-strappo-normale-tempo.svg)

![Derivata dell'accelerazione normale nel tempo, catenarie](grafici-coerenti/catenaria-derivata-accelerazione-normale-tempo.svg)

### 12.6. Grafici nello spazio percorso

Lo spazio percorso è la lunghezza d'arco da A, non la coordinata orizzontale. Le curve terminano a lunghezze diverse: la brachistocrona e la catenaria di pari lunghezza in $8/\pi$, la catenaria di tempo minimo oltre quel valore.

![Tempo trascorso nello spazio percorso, catenarie](grafici-coerenti/catenaria-tempo-spazio.svg)

![Velocità nello spazio percorso, catenarie](grafici-coerenti/catenaria-velocita-spazio.svg)

![Accelerazione tangenziale nello spazio percorso, catenarie](grafici-coerenti/catenaria-accelerazione-spazio.svg)

![Accelerazione normale nello spazio percorso, catenarie](grafici-coerenti/catenaria-accelerazione-normale-spazio.svg)

![Strappo scalare nello spazio percorso, catenarie](grafici-coerenti/catenaria-strappo-tangenziale-spazio.svg)

![Strappo vettoriale tangenziale nello spazio percorso, catenarie](grafici-coerenti/catenaria-strappo-vettoriale-tangenziale-spazio.svg)

![Strappo normale nello spazio percorso, catenarie](grafici-coerenti/catenaria-strappo-normale-spazio.svg)

![Derivata dell'accelerazione normale nello spazio percorso, catenarie](grafici-coerenti/catenaria-derivata-accelerazione-normale-spazio.svg)
