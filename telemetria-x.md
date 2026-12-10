## 13. Telemetria analitica in funzione della coordinata orizzontale

Consideriamo ancora $A=(-1,0)$ e $B=(1,0)$, con coordinate in metri, partenza da fermo e assenza di attrito, e il valore di $g$ dichiarato nel [README](README.md). Le telemetrie [nel tempo](telemetria-tempo.md) e [nello spazio percorso](telemetria-spazio.md) usano come variabile indipendente il tempo $t$ e lo spazio percorso $s$. Qui la variabile è la coordinata orizzontale $x$ del punto, con $-1\leq x\leq1$: non va confusa con $s$, che è la lunghezza d'arco misurata da A.

Velocità, accelerazione e strappo mantengono le loro definizioni come derivate rispetto al tempo: cambia soltanto la variabile con cui si rappresentano. Le curve sono la brachistocrona; la parabola e l'arco inferiore di circonferenza che hanno la sua stessa lunghezza $L=8/\pi$ (sezioni 2 e 3 del README); la catenaria della stessa lunghezza (sezione 7 del README); la parabola e l'arco di tempo di discesa minimo (sezione 4.4 del README e [telemetria delle curve di tempo minimo](telemetria-tempo-minimo.md)). Gli indici $c$, $p$, $a$ e $k$ identificano la brachistocrona, la parabola, l'arco e la catenaria; l'indice $\min$ distingue le curve di tempo minimo. La catenaria di tempo minimo non è trattata in questo documento.

**Indice**

- [13.1. Curve e variabile x](#131-curve-e-variabile-x)
- [13.2. Relazioni generali](#132-relazioni-generali)
- [13.3. Spazio percorso e tempo trascorso](#133-spazio-percorso-e-tempo-trascorso)
- [13.4. Leggi di parabola, arco e catenaria](#134-leggi-di-parabola-arco-e-catenaria)
- [13.5. Leggi della brachistocrona](#135-leggi-della-brachistocrona)
- [13.6. Valori caratteristici](#136-valori-caratteristici)
- [13.7. Grafici](#137-grafici)

### 13.1. Curve e variabile x

Con $d=2$ le curve hanno le equazioni e i parametri seguenti.

| Curva | Equazione | Parametri |
|---|---|---|
| Parabola | $y=\kappa(x^2-1)/2$ | $\kappa\approx1.420240$; di tempo minimo $\kappa_{\min}\approx1.532367$ |
| Arco inferiore di circonferenza | $y=R\cos\alpha-\sqrt{R^2-x^2}$, con $R=1/\sin\alpha$ | $\alpha\approx1.174617\ \text{rad}$, $R\approx1.083961$; di tempo minimo $\alpha_{\min}\approx1.243324\ \text{rad}$, $R_{\min}\approx1.056124$ |
| Catenaria | $y=a\left[\cosh(x/a)-\cosh(1/a)\right]$ | $a\sinh(1/a)=4/\pi$, $a\approx0.811188$ |
| Brachistocrona | $x=-1+(\theta-\sin\theta)/\pi$, $y=-(1-\cos\theta)/\pi$ | $0\leq\theta\leq2\pi$ |

Per la parabola, l'arco e la catenaria la pendenza agli estremi è finita ($\kappa$, $\tan\alpha$ e $\sinh(1/a)$ in modulo) e a ogni $x$ corrisponde un solo punto: $x$ è una buona variabile, e $ds/dx=\sqrt{1+y'^2}$ è finita e non nulla. La velocità si annulla agli estremi, dove cresce come $\sqrt{1\pm x}$, e le grandezze proporzionali a $v$ hanno quindi tangente verticale nei grafici in $x=\pm1$.

La brachistocrona ha invece le cuspidi verticali in A e in B. Su di essa $x$ cresce strettamente con $\theta$, quindi identifica ancora il punto, ma $dx/d\theta=(1-\cos\theta)/\pi$ si annulla alle cuspidi: $x$ è una variabile poco adatta vicino agli estremi, dove le grandezze variano come potenze frazionarie di $1\pm x$ (sezione 13.5). Inoltre il parametro $\theta(x)$ si ottiene risolvendo l'equazione trascendente $\theta-\sin\theta=\pi(x+1)$, che ha una sola soluzione in $[0,2\pi]$ perché il primo membro è strettamente crescente: non se ne usa una forma esplicita. Per la simmetria della cicloide $\theta(-x)=2\pi-\theta(x)$.

### 13.2. Relazioni generali

Per una curva $y(x)$ poniamo $p=\sqrt{1+y'^2}$, con $y'=dy/dx$. Allora $ds/dx=p$ e, indicata con $\kappa_c=y''/p^3$ la curvatura, valgono $d/dt=(v/p)\thinspace d/dx$ e $a_n=v^2\kappa_c$. Dalla conservazione dell'energia segue $v=\sqrt{-2gy}$, e le altre grandezze delle sezioni 9 e 10 si scrivono, per $y''>0$ e normale rivolta verso la concavità:

$$a_\tau=-\frac{gy'}{p},\qquad a_n=-\frac{2gyy''}{p^3},\qquad j_s=\frac vp\frac{da_\tau}{dx}=-\frac{gvy''}{p^4},\qquad q_n=\frac vp\frac{da_n}{dx},$$

$$j_\tau=j_s-\frac{a_n^2}v,\qquad j_n=q_n+\frac{a_\tau a_n}v.$$

Le ultime due sono $j_\tau=j_s-v^3\kappa_c^2$ e $j_n=q_n+va_\tau\kappa_c$ delle sezioni 9 e 10, con $\kappa_c=a_n/v^2$. Le leggi della sezione 13.4 si ottengono sostituendo in queste relazioni la $y(x)$ di ciascuna curva.

### 13.3. Spazio percorso e tempo trascorso

Lo spazio percorso in funzione di $x$ è, con $D(x)=1+\kappa^2x^2$:

$$s_p(x)=\frac12\left[x\sqrt{D(x)}+\frac{\mathrm{arsinh}(\kappa x)}\kappa+\sqrt{1+\kappa^2}+\frac{\mathrm{arsinh}\thinspace\kappa}\kappa\right],\qquad
s_a(x)=R\left[\alpha+\arcsin\frac xR\right],$$

$$s_k(x)=a\left[\sinh\frac xa+\sinh\frac1a\right],\qquad
s_c(x)=\frac4\pi\left[1-\cos\frac{\theta(x)}2\right].$$

Le prime due sono le funzioni $S(x)$ della sezione 10.2.1 e $R(\alpha+\beta)$ della sezione 10.2.2, con $\sin\beta=x/R$. Il tempo trascorso si ottiene da $dt=ds/v$. La sostituzione $x=-\cos u$ elimina la singolarità integrabile agli estremi, dove $v=0$:

$$t_p(x)=\frac1{\sqrt{g\kappa}}\int_0^{\arccos(-x)}\sqrt{1+\kappa^2\cos^2u}\thinspace du,\qquad
t_a(x)=\sqrt{\frac R{2g}}\int_{-\alpha}^{\arcsin(x/R)}\frac{du}{\sqrt{\cos u-\cos\alpha}},$$

$$t_k(x)=\sqrt{\frac ag}\int_0^{\arccos(-x)}\frac{\cosh\left(\frac{\cos u}a\right)\thinspace du}{\sqrt{\sigma\left(\frac{\sin^2(u/2)}a\right)\sigma\left(\frac{\cos^2(u/2)}a\right)}},\qquad
t_c(x)=\frac{\theta(x)}{\sqrt{\pi g}},$$

dove $\sigma(z)=\sinh z/z$ e $\sigma(0)=1$. Per la parabola e l'arco sono le funzioni $T$ e $H$ della telemetria nel tempo, calcolate in $\arccos(-x)$ e in $\arcsin(x/R)$; la catenaria usa la stessa sostituzione della sezione 7.3 del README, con $\xi=d/2$. Nessuno di questi integrali è stato espresso con funzioni elementari: si valutano numericamente.

Le lunghezze e i tempi di arrivo in B ($x=1$) sono:

| Curva | Lunghezza (m) | Tempo di arrivo (s) |
|---|---|---|
| Brachistocrona | 2.546479 | 1.131801925 |
| Parabola | 2.546479 | 1.172769223 |
| Arco di circonferenza | 2.546479 | 1.142180878 |
| Catenaria | 2.546479 | 1.163463177 |
| Parabola di tempo minimo | 2.621109 | 1.171240479 |
| Arco di tempo minimo | 2.626209 | 1.140218057 |

A pari lunghezza l'ordine di arrivo è $t_c<t_a<t_k<t_p$.

### 13.4. Leggi di parabola, arco e catenaria

Per la parabola poniamo $D(x)=1+\kappa^2x^2$ e $U(x)=\sqrt{1-x^2}$: sono le funzioni della sezione 10.2.1 con $X=x$, e le leggi coincidono con quelle nello spazio percorso, che qui non richiedono più di invertire $S(x)$. Per l'arco, con $\sin\beta=x/R$, poniamo $c(x)=\cos\beta=\sqrt{1-x^2/R^2}$ e $\Delta(x)=c(x)-\cos\alpha$. Per la catenaria poniamo $C(x)=\cosh(x/a)$, $S(x)=\sinh(x/a)$ e $\Gamma(x)=\cosh(1/a)-C(x)$.

| Grandezza | Parabola | Arco | Catenaria | Sezione |
|---|---|---|---|---|
| Velocità $v$ | $\sqrt{g\kappa}\thinspace U$ | $\sqrt{2gR\Delta}$ | $\sqrt{2ga\Gamma}$ | 10.3 |
| Accelerazione tangenziale $a_\tau$ | $-\dfrac{g\kappa x}{\sqrt D}$ | $-\dfrac{gx}R$ | $-\dfrac{gS}C$ | 10.4.1 |
| Accelerazione normale $a_n$ | $\dfrac{g\kappa^2U^2}{D^{3/2}}$ | $2g\Delta$ | $\dfrac{2g\Gamma}{C^2}$ | 10.4.2 |
| Strappo scalare $j_s$ | $-\dfrac{(g\kappa)^{3/2}U}{D^2}$ | $-\dfrac gR\thinspace vc$ | $-\dfrac{gv}{aC^3}$ | 10.5.1 |
| Strappo tangenziale $j_\tau$ | $-\dfrac{(g\kappa)^{3/2}(1+\kappa^2)U}{D^3}$ | $-\dfrac gR\thinspace v\left(3c-2\cos\alpha\right)$ | $-\dfrac{gv\left(C+2\Gamma\right)}{aC^4}$ | 10.5.2 |
| Strappo normale $j_n$ | $-\dfrac{3g\kappa^2\sqrt{g\kappa}(1+\kappa^2)xU}{D^3}$ | $-\dfrac{3g}{R^2}\thinspace vx$ | $-\dfrac{gvS\left(3C+4\Gamma\right)}{aC^4}$ | 10.5.3 |
| Derivata di $a_n$, $q_n$ | $-\dfrac{g\kappa^2\sqrt{g\kappa}\thinspace xU\left[2+\kappa^2\left(3-x^2\right)\right]}{D^3}$ | $-\dfrac{2g}{R^2}\thinspace vx$ | $-\dfrac{2gvS\left(C+2\Gamma\right)}{aC^4}$ | 10.5.4 |

Nelle formule dell'arco e della catenaria $v$ è la velocità della prima riga. La colonna «Sezione» indica dove sono scritte le leggi di parabola e arco nello spazio percorso: per l'arco si passa da $\beta(s)$ a $x$ con $\sin\beta=x/R$ e $\cos\beta=c$. Le formule della catenaria si ottengono dalle relazioni della sezione 13.2 con $y=a[C-\cosh(1/a)]$, $y'=S$, $y''=C/a$ e $p=C$.

Le leggi valgono per le curve di pari lunghezza, con $\kappa$, $\alpha$ e $a$ della sezione 13.1, e per le curve di tempo minimo, con $\kappa=\kappa_{\min}$ e $\alpha=\alpha_{\min}$. Velocità, accelerazione normale, strappo scalare e strappo tangenziale sono pari in $x$; accelerazione tangenziale, strappo normale e $q_n$ sono dispari.

### 13.5. Leggi della brachistocrona

Con $\theta=\theta(x)$ definito nella sezione 13.1, $\sin(\theta/2)=Q$ e $\cos(\theta/2)=C$ della sezione 10.1, le leggi della brachistocrona sono:

| Grandezza | Brachistocrona | Sezione |
|---|---|---|
| Velocità $v$ | $2\sqrt{\dfrac g\pi}\sin(\theta/2)$ | 10.3.1 |
| Accelerazione tangenziale $a_\tau$ | $g\cos(\theta/2)$ | 10.4.1.1 |
| Accelerazione normale $a_n$ | $g\sin(\theta/2)$ | 10.4.2.1 |
| Strappo scalare $j_s$ | $-\dfrac{g\sqrt{\pi g}}2\sin(\theta/2)$ | 10.5.1.1 |
| Strappo tangenziale $j_\tau$ | $-g\sqrt{\pi g}\sin(\theta/2)$ | 10.5.2.1 |
| Strappo normale $j_n$ | $g\sqrt{\pi g}\cos(\theta/2)$ | 10.5.3.1 |
| Derivata di $a_n$, $q_n$ | $\dfrac{g\sqrt{\pi g}}2\cos(\theta/2)$ | 10.5.4.1 |

Sono le leggi nello spazio percorso con $C(s)=\cos(\theta/2)$ e $Q(s)=\sin(\theta/2)$, cioè esprimono la stessa dipendenza tramite $\theta(x)$ invece di $s$.

Vicino alla cuspide in A, con $\varepsilon=x+1$, da $\theta-\sin\theta\approx\theta^3/6$ si ha $\theta\approx(6\pi\varepsilon)^{1/3}$. Di conseguenza $s_c$ cresce come $\varepsilon^{2/3}$; $t_c$, $v$, $a_n$, $j_s$ e $j_\tau$ partono da zero e crescono in modulo come $\varepsilon^{1/3}$ (i due strappi sono negativi); $a_\tau$, $j_n$ e $q_n$ tendono invece ai limiti finiti $g$, $g\sqrt{\pi g}$ e $g\sqrt{\pi g}/2$. In B, per simmetria, valgono gli stessi andamenti in $1-x$, con $a_\tau\to-g$, $j_n\to-g\sqrt{\pi g}$ e $q_n\to-g\sqrt{\pi g}/2$. Tutte le funzioni sono continue in $x$, ma quelle che partono da zero hanno tangente verticale agli estremi, e i valori in $x=\pm1$ vanno intesi come limiti dall'interno.

### 13.6. Valori caratteristici

Il valore estremo di ciascuna grandezza non dipende dalla variabile usata: le tabelle riprendono quelli della [telemetria delle curve di tempo minimo](telemetria-tempo-minimo.md) e aggiungono la catenaria. Per l'accelerazione tangenziale, $j_n$ e $q_n$ è riportato il massimo e il minimo è il suo opposto; per lo strappo scalare e per quello tangenziale è riportato il minimo e il massimo è zero. Velocità massima, accelerazione normale massima e minimi dei due strappi si raggiungono nel punto più basso, $x=0$; il massimo dell'accelerazione tangenziale è in A ($x=-1$), con valore opposto in B.

Per la catenaria, con $a$ della sezione 13.1, i valori in forma chiusa sono $v_{k,\max}=\sqrt{2ga[\cosh(1/a)-1]}\approx3.70197\thinspace\mathrm{m/s}$, $a_{\tau,k,\max}=g\tanh(1/a)\approx8.27354\thinspace\mathrm{m/s^2}$, $a_{n,k,\max}=2g[\cosh(1/a)-1]\approx16.89449\thinspace\mathrm{m/s^2}$, $j_{s,k,\min}=-gv_{k,\max}/a\approx-44.76935\thinspace\mathrm{m/s^3}$ e $j_{\tau,k,\min}=-(gv_{k,\max}/a)[2\cosh(1/a)-1]\approx-121.86979\thinspace\mathrm{m/s^3}$. I massimi di $j_n$ e di $q_n$ sono stati ottenuti numericamente, come per le altre curve.

| Grandezza | Brachistocrona | Parabola | Arco | Catenaria | Parabola, tempo minimo | Arco, tempo minimo |
|---|---|---|---|---|---|---|
| Velocità massima (m/s) | 3.53419 | 3.73263 | 3.61391 | 3.70197 | 3.87718 | 3.74916 |
| Accelerazione tangenziale massima (m/s²) | $g$ | 8.02116 | 9.05014 | 8.27354 | 8.21541 | 9.28868 |
| Accelerazione normale massima (m/s²) | $g$ | 19.78757 | 12.04872 | 16.89449 | 23.03534 | 13.30922 |
| Strappo scalare minimo (m/s³) | $-27.23005$ | $-52.00512$ | $-32.70638$ | $-44.76935$ | $-58.28378$ | $-34.82474$ |
| Strappo tangenziale minimo (m/s³) | $-54.46010$ | $-156.90371$ | $-72.87660$ | $-121.86979$ | $-195.14273$ | $-82.07143$ |
| Strappo normale massimo (m/s³) | 54.46010 | 116.00289 | 50.22464 | 84.19640 | 145.25998 | 55.72827 |
| Derivata di $a_n$ massima (m/s³) | 27.23005 | 100.97064 | 33.48309 | 69.33866 | 128.24907 | 37.15218 |

Passando alla variabile $x$ si aggiunge un'informazione: l'ascissa in cui $j_n$ e $q_n$ raggiungono il massimo, nella discesa ($x<0$); il minimo è nel punto simmetrico, $x>0$. Per la brachistocrona il massimo è il limite alla cuspide in A.

| Ascissa del massimo | Brachistocrona | Parabola | Arco | Catenaria | Parabola, tempo minimo | Arco, tempo minimo |
|---|---|---|---|---|---|---|
| Strappo normale $j_n$ | $-1$ | $-0.2965$ | $-0.7521$ | $-0.3934$ | $-0.2771$ | $-0.7599$ |
| Derivata di $a_n$, $q_n$ | $-1$ | $-0.2892$ | $-0.7521$ | $-0.3828$ | $-0.2709$ | $-0.7599$ |

Per l'arco $j_n=\tfrac32q_n$, quindi i due massimi sono nello stesso punto. Le ascisse sono arrotondate alla quarta cifra decimale.

### 13.7. Grafici

Le curve sono tracciate in funzione di $x$ con gli stessi colori dei grafici delle sezioni 9, 10 e 11; la catenaria è viola. I punti sono presi in $x=-\cos\varphi$, con $\varphi$ equispaziato, e sono perciò più fitti agli estremi. La brachistocrona ha tangente verticale in $x=\pm1$. Le curve di pari lunghezza terminano in B con lo stesso spazio percorso $8/\pi$ e con tempi diversi.

#### 13.7.1. Curve di pari lunghezza

![Spazio percorso in funzione di x](grafici-coerenti/x-spazio.svg)

![Tempo trascorso in funzione di x](grafici-coerenti/x-tempo.svg)

![Velocità in funzione di x](grafici-coerenti/x-velocita.svg)

![Accelerazione tangenziale in funzione di x](grafici-coerenti/x-accelerazione.svg)

![Accelerazione normale in funzione di x](grafici-coerenti/x-accelerazione-normale.svg)

![Strappo scalare in funzione di x](grafici-coerenti/x-strappo-tangenziale.svg)

![Strappo vettoriale, componente tangenziale, in funzione di x](grafici-coerenti/x-strappo-vettoriale-tangenziale.svg)

![Strappo vettoriale, componente normale, in funzione di x](grafici-coerenti/x-strappo-normale.svg)

![Derivata dell'accelerazione normale in funzione di x](grafici-coerenti/x-derivata-accelerazione-normale.svg)

#### 13.7.2. Curve di tempo minimo

Qui la parabola e l'arco hanno la lunghezza che minimizza il tempo, più grande di $8/\pi$; la brachistocrona resta quella di riferimento.

![Spazio percorso in funzione di x, curve di tempo minimo](grafici-coerenti/x-tempo-minimo-spazio.svg)

![Tempo trascorso in funzione di x, curve di tempo minimo](grafici-coerenti/x-tempo-minimo-tempo.svg)

![Velocità in funzione di x, curve di tempo minimo](grafici-coerenti/x-tempo-minimo-velocita.svg)

![Accelerazione tangenziale in funzione di x, curve di tempo minimo](grafici-coerenti/x-tempo-minimo-accelerazione.svg)

![Accelerazione normale in funzione di x, curve di tempo minimo](grafici-coerenti/x-tempo-minimo-accelerazione-normale.svg)

![Strappo scalare in funzione di x, curve di tempo minimo](grafici-coerenti/x-tempo-minimo-strappo-tangenziale.svg)

![Strappo vettoriale, componente tangenziale, in funzione di x, curve di tempo minimo](grafici-coerenti/x-tempo-minimo-strappo-vettoriale-tangenziale.svg)

![Strappo vettoriale, componente normale, in funzione di x, curve di tempo minimo](grafici-coerenti/x-tempo-minimo-strappo-normale.svg)

![Derivata dell'accelerazione normale in funzione di x, curve di tempo minimo](grafici-coerenti/x-tempo-minimo-derivata-accelerazione-normale.svg)

Tutte le accelerazioni sono espresse in $\mathrm{m/s^2}$ e tutti gli strappi in $\mathrm{m/s^3}$. Le componenti vettoriali sono riferite alla tangente orientata da A a B e alla normale principale rivolta verso la concavità.
