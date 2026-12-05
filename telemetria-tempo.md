## 7. Telemetria analitica nel tempo

Consideriamo l'esempio $A=(-1,0)$, $B=(1,0)$, con coordinate in metri, partenza da fermo e assenza di attrito. Indichiamo con $g>0$ l'accelerazione di gravità (nei grafici $g=9.81\,\mathrm{m/s^2}$). Le formule seguenti sono espresse in unità SI. Lo spazio $s(t)$ è la lunghezza d'arco percorsa da A, non la coordinata orizzontale $x(t)$; poniamo $t=0$ alla partenza e consideriamo il moto fino al primo arrivo in B.

**Indice**

- [7.1. Spazio percorso nel tempo sulla brachistocrona](#71-spazio-percorso-nel-tempo-sulla-brachistocrona)
- [7.2. Spazio percorso nel tempo sulla parabola](#72-spazio-percorso-nel-tempo-sulla-parabola)

### 7.1. Spazio percorso nel tempo sulla brachistocrona

Il raggio della cicloide è $r=1/\pi$. Dalla conservazione dell'energia e dalla lunghezza d'arco elementare si ricava

$$v_c(\theta)=2\sqrt{gr}\sin\frac\theta2,\qquad
\frac{ds_c}{d\theta}=2r\sin\frac\theta2,\qquad
t=\sqrt{\frac rg}\,\theta.$$

Integrando da $\theta=0$ e sostituendo $\theta=\sqrt{\pi g}\,t$, otteniamo

$$\boxed{s_c(t)=\frac4\pi\left[1-\cos\left(\frac{\sqrt{\pi g}}2\,t\right)\right]},\qquad
0\leq t\leq t_c=2\sqrt{\frac\pi g}.$$

### 7.2. Spazio percorso nel tempo sulla parabola

Per la parabola $y=\kappa(x^2-1)/2$, la conservazione dell'energia fornisce

$$v_p(x)=\sqrt{g\kappa(1-x^2)},\qquad
\frac{ds_p}{dx}=\sqrt{1+\kappa^2x^2}.$$

Introduciamo il parametro $\varphi\in[0,\pi]$ mediante $x=-\cos\varphi$ e definiamo la funzione tempo

$$T(\varphi)=\frac1{\sqrt{g\kappa}}\int_0^\varphi\sqrt{1+\kappa^2\cos^2 u}\,du.$$

Poiché $T$ è strettamente crescente, esiste l'inversa $\varphi(t)=T^{-1}(t)$. La seconda legge dello spazio percorso è quindi

$$\boxed{s_p(t)=\frac12\left[
\sqrt{1+\kappa^2}+\frac{\operatorname{arsinh}\kappa}{\kappa}
-\cos\varphi(t)\sqrt{1+\kappa^2\cos^2\varphi(t)}
-\frac{\operatorname{arsinh}(\kappa\cos\varphi(t))}{\kappa}
\right]},\qquad 0\leq t\leq t_p=T(\pi).$$

Questa è una rappresentazione esatta tramite l'inversa di un integrale ellittico. Per calcolarla numericamente, si risolve $T(\varphi)=t$ nell'intervallo $[0,\pi]$ e si sostituisce il risultato nella formula di $s_p(t)$.

Entrambe le funzioni partono da zero e raggiungono la stessa lunghezza: $s_c(t_c)=s_p(t_p)=8/\pi$. I tempi di arrivo sono diversi, con $t_c<t_p$.

![spazio-tempo.svg](grafici-coerenti\spazio-tempo.svg)
