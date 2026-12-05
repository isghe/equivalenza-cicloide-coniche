## 8. Telemetria analitica nello spazio percorso

Consideriamo $A=(-1,0)$ e $B=(1,0)$, con coordinate in metri, partenza da fermo e assenza di attrito. Usiamo la stessa costante $\kappa$ del [README](README.md) e le stesse grandezze della [telemetria nel tempo](telemetria-tempo.md), ma espresse in funzione dello spazio percorso $s$, cioè della lunghezza d'arco misurata da A. Non si tratta della coordinata orizzontale $x$.

Il dominio comune è $0\leq s\leq L=8/\pi$. Le formule sono espresse in unità SI; nei grafici $g=9.81\,\mathrm{m/s^2}$. Velocità, accelerazione e strappo mantengono le loro definizioni come derivate rispetto al tempo: cambia soltanto la variabile con cui li rappresentiamo. Nell'interno del percorso vale la regola

$$\frac{d}{dt}=v(s)\frac{d}{ds}.$$

Nel confronto includiamo anche l'arco inferiore di circonferenza del [README](README.md). L'indice $a$ identifica le sue grandezze; i parametri $\alpha$ e $R$ sono definiti dalla condizione di lunghezza comune $L=8/\pi$.

**Indice**

- [8.1. Parametrizzazione per arco della brachistocrona](#81-parametrizzazione-per-arco-della-brachistocrona)
- [8.2. Parametrizzazione per arco di parabola e circonferenza](#82-parametrizzazione-per-arco-di-parabola-e-circonferenza)
  - [8.2.1. Parabola](#821-parabola)
  - [8.2.2. Arco di circonferenza](#822-arco-di-circonferenza)
- [8.3. Velocità nello spazio percorso](#83-velocità-nello-spazio-percorso)
  - [8.3.1. Brachistocrona e parabola](#831-brachistocrona-e-parabola)
  - [8.3.2. Arco di circonferenza](#832-arco-di-circonferenza)
- [8.4. Accelerazione nello spazio percorso](#84-accelerazione-nello-spazio-percorso)
  - [8.4.1. Accelerazione tangenziale nello spazio percorso](#841-accelerazione-tangenziale-nello-spazio-percorso)
    - [8.4.1.1. Brachistocrona e parabola](#8411-brachistocrona-e-parabola)
    - [8.4.1.2. Arco di circonferenza](#8412-arco-di-circonferenza)
  - [8.4.2. Accelerazione normale nello spazio percorso](#842-accelerazione-normale-nello-spazio-percorso)
    - [8.4.2.1. Brachistocrona e parabola](#8421-brachistocrona-e-parabola)
    - [8.4.2.2. Arco di circonferenza](#8422-arco-di-circonferenza)
- [8.5. Strappo nello spazio percorso](#85-strappo-nello-spazio-percorso)
  - [8.5.1. Strappo scalare nello spazio percorso](#851-strappo-scalare-nello-spazio-percorso)
    - [8.5.1.1. Brachistocrona e parabola](#8511-brachistocrona-e-parabola)
    - [8.5.1.2. Arco di circonferenza](#8512-arco-di-circonferenza)
  - [8.5.2. Componente tangenziale dello strappo vettoriale](#852-componente-tangenziale-dello-strappo-vettoriale)
    - [8.5.2.1. Brachistocrona e parabola](#8521-brachistocrona-e-parabola)
    - [8.5.2.2. Arco di circonferenza](#8522-arco-di-circonferenza)
  - [8.5.3. Componente normale dello strappo vettoriale](#853-componente-normale-dello-strappo-vettoriale)
    - [8.5.3.1. Brachistocrona e parabola](#8531-brachistocrona-e-parabola)
    - [8.5.3.2. Arco di circonferenza](#8532-arco-di-circonferenza)
  - [8.5.4. Derivata del modulo dell'accelerazione normale](#854-derivata-del-modulo-dellaccelerazione-normale)
    - [8.5.4.1. Brachistocrona e parabola](#8541-brachistocrona-e-parabola)
    - [8.5.4.2. Arco di circonferenza](#8542-arco-di-circonferenza)

### 8.1. Parametrizzazione per arco della brachistocrona

Il raggio della cicloide è $r=1/\pi$ e lo spazio percorso è $s=4r[1-\cos(\theta/2)]$. Definiamo

$$C(s)=1-\frac{\pi s}{4},\qquad Q(s)=\sqrt{1-C(s)^2}.$$

Poiché $0\leq\theta/2\leq\pi$, l'inversione è univoca:

$$\theta(s)=2\arccos C(s),\qquad
x_c(s)=-1+\frac{\theta(s)-\sin\theta(s)}\pi,\qquad
y_c(s)=-\frac{2Q(s)^2}\pi.$$

La funzione inversa della legge $s_c(t)$ dà il tempo trascorso al raggiungimento dello spazio $s$:

$$\boxed{t_c(s)=\frac{2}{\sqrt{\pi g}}\arccos C(s)}.$$

### 8.2. Parametrizzazione per arco di parabola e circonferenza

#### 8.2.1. Parabola

Per la parabola $y=\kappa(x^2-1)/2$, definiamo la lunghezza d'arco da A fino alla coordinata $x$:

$$S(x)=\int_{-1}^{x}\sqrt{1+\kappa^2u^2}\,du
=\frac12\left[x\sqrt{1+\kappa^2x^2}+\frac{\operatorname{arsinh}(\kappa x)}\kappa
+\sqrt{1+\kappa^2}+\frac{\operatorname{arsinh}\kappa}{\kappa}\right].$$

La funzione $S$ è strettamente crescente su $[-1,1]$, con $S(-1)=0$ e $S(1)=L$. Esiste quindi l'inversa

$$X(s)=S^{-1}(s),\qquad D(s)=1+\kappa^2X(s)^2,\qquad U(s)=\sqrt{1-X(s)^2}.$$

La posizione è $x_p(s)=X(s)$, $y_p(s)=\kappa[X(s)^2-1]/2$. Per valutare le formule basta risolvere numericamente $S(X)=s$ in $[-1,1]$; per simmetria $X(L-s)=-X(s)$ e $X(L/2)=0$.

Ponendo $\Phi(s)=\arccos[-X(s)]$, il tempo trascorso è

$$\boxed{t_p(s)=\frac1{\sqrt{g\kappa}}\int_0^{\Phi(s)}\sqrt{1+\kappa^2\cos^2u}\,du}.$$

Le funzioni $t_c(s)$ e $t_p(s)$ sono le inverse delle rispettive leggi dello spazio percorso nel tempo. I tempi totali sono $t_c(L)=2\sqrt{\pi/g}$ e $t_p(L)$, con $t_c(L)<t_p(L)$.

#### 8.2.2. Arco di circonferenza

Usiamo $\alpha/\sin\alpha=4/\pi$ e $R=1/\sin\alpha$, definiti nel [README](README.md). Poiché la curvatura è costante, l'angolo dipende linearmente dalla lunghezza percorsa:

$$\beta(s)=\frac{s}{R}-\alpha,\qquad
\Delta(s)=\cos\beta(s)-\cos\alpha,\qquad 0\leq s\leq L=2R\alpha.$$

La posizione è quindi

$$x_a(s)=R\sin\beta(s),\qquad y_a(s)=-R\Delta(s).$$

Il tempo trascorso si ottiene integrando $dt/ds=1/v$:

$$\boxed{t_a(s)=\sqrt{\frac{R}{2g}}\int_{-\alpha}^{\beta(s)}\frac{du}{\sqrt{\cos u-\cos\alpha}}}.$$

Gli integrali impropri agli estremi convergono. È la stessa funzione $H(\beta(s))$ definita nella telemetria nel tempo, inversa della legge $s_a(t)$.

Con $g=9.81\,\mathrm{m/s^2}$, $t_a(L)\approx1.142180878\,\mathrm{s}$, intermedio tra $t_c(L)\approx1.131801925\,\mathrm{s}$ e $t_p(L)\approx1.172769223\,\mathrm{s}$.

![tempo-spazio.svg](grafici-coerenti/tempo-spazio.svg)

### 8.3. Velocità nello spazio percorso

#### 8.3.1. Brachistocrona e parabola

Dalla conservazione dell'energia, $v(s)=\sqrt{-2gy(s)}$, si ricavano

$$\boxed{v_c(s)=2\sqrt{\frac g\pi}\,Q(s)},\qquad
\boxed{v_p(s)=\sqrt{g\kappa}\,U(s)}.$$

Entrambe sono nulle agli estremi e massime a $s=L/2$, con valori $2\sqrt{g/\pi}$ e $\sqrt{g\kappa}$ rispettivamente.

#### 8.3.2. Arco di circonferenza

Con $\beta(s)$ e $\Delta(s)$ definiti nella sezione 8.2.2, la conservazione dell'energia fornisce

$$\boxed{v_a(s)=\sqrt{2gR\Delta(s)}}.$$

Anche questa velocità è nulla agli estremi e massima a $s=L/2$, con valore $\sqrt{2gR(1-\cos\alpha)}\approx3.61391\,\mathrm{m/s}$ per $g=9.81\,\mathrm{m/s^2}$.

![velocita-spazio.svg](grafici-coerenti/velocita-spazio.svg)

### 8.4. Accelerazione nello spazio percorso



#### 8.4.1. Accelerazione tangenziale nello spazio percorso

##### 8.4.1.1. Brachistocrona e parabola

L'accelerazione tangenziale è $a_\tau(s)=v(s)\,dv/ds$. Per le due traiettorie risulta

$$\boxed{a_{\tau,c}(s)=gC(s)},\qquad
\boxed{a_{\tau,p}(s)=-\frac{g\kappa X(s)}{\sqrt{D(s)}}}.$$

È positiva nella discesa, nulla a $s=L/2$ e negativa nella risalita. I valori estremi sono $\pm g$ per la cicloide e $\pm g\kappa/\sqrt{1+\kappa^2}$ per la parabola, con segno positivo alla partenza. Agli estremi si usano i limiti dall'interno del percorso.

##### 8.4.1.2. Arco di circonferenza

Dalla proiezione della gravità sulla tangente, oppure da $a_\tau=v\,dv/ds$, otteniamo

$$\boxed{a_{\tau,a}(s)=-g\sin\beta(s)}.$$

I valori agli estremi sono $g\sin\alpha$ in A e $-g\sin\alpha$ in B. L'accelerazione tangenziale si annulla a $s=L/2$ ed è antisimmetrica rispetto a metà percorso.

![accelerazione-spazio.svg](grafici-coerenti/accelerazione-spazio.svg)

#### 8.4.2. Accelerazione normale nello spazio percorso

##### 8.4.2.1. Brachistocrona e parabola

Il modulo dell'accelerazione normale è $a_n=v^2/\rho$. I raggi di curvatura sono $\rho_c(s)=4Q(s)/\pi$ e $\rho_p(s)=D(s)^{3/2}/\kappa$, da cui

$$\boxed{a_{n,c}(s)=gQ(s)},\qquad
\boxed{a_{n,p}(s)=\frac{g\kappa^2U(s)^2}{D(s)^{3/2}}}.$$

I moduli sono nulli agli estremi e massimi a $s=L/2$: $g$ per la cicloide e $g\kappa^2$ per la parabola. Alle cuspidi della cicloide la formula indica il limite dall'interno, poiché $\rho_c$ si annulla.

##### 8.4.2.2. Arco di circonferenza

Il raggio di curvatura è $\rho_a=R$, costante. Quindi

$$\boxed{a_{n,a}(s)=\frac{v_a(s)^2}{R}=2g\Delta(s)}.$$

Il modulo è nullo agli estremi e massimo a $s=L/2$, con valore $2g(1-\cos\alpha)$.

![accelerazione-normale-spazio.svg](grafici-coerenti/accelerazione-normale-spazio.svg)

### 8.5. Strappo nello spazio percorso

#### 8.5.1. Strappo scalare nello spazio percorso

##### 8.5.1.1. Brachistocrona e parabola

Come nella telemetria nel tempo, distinguiamo lo strappo scalare $j_s=da_\tau/dt=d^3s/dt^3$ dalle componenti dello strappo vettoriale $\mathbf j=d\mathbf a/dt$. Esprimere lo strappo in funzione di $s$ non significa sostituire la derivata temporale con una derivata spaziale: vale $j_s(s)=v(s)\,da_\tau/ds$.

$$\boxed{j_{s,c}(s)=-\frac{g\sqrt{\pi g}}2\,Q(s)},\qquad
\boxed{j_{s,p}(s)=-\frac{(g\kappa)^{3/2}U(s)}{D(s)^2}}.$$

Entrambe le funzioni sono negative nell'intervallo interno, nulle agli estremi e minime a $s=L/2$.

##### 8.5.1.2. Arco di circonferenza

Applicando $j_s=v\,da_\tau/ds$ e $d\beta/ds=1/R$, troviamo

$$\boxed{j_{s,a}(s)=-\frac{g}{R}\,v_a(s)\cos\beta(s)}.$$

La funzione è negativa nell'intervallo interno, nulla agli estremi e minima a $s=L/2$.

![strappo-tangenziale-spazio.svg](grafici-coerenti/strappo-tangenziale-spazio.svg)

#### 8.5.2. Componente tangenziale dello strappo vettoriale

##### 8.5.2.1. Brachistocrona e parabola

Tenendo conto della rotazione della tangente, $j_\tau=j_s-v^3/\rho^2$, otteniamo

$$\boxed{j_{\tau,c}(s)=-g\sqrt{\pi g}\,Q(s)},\qquad
\boxed{j_{\tau,p}(s)=-\frac{(g\kappa)^{3/2}(1+\kappa^2)U(s)}{D(s)^3}}.$$

##### 8.5.2.2. Arco di circonferenza

Dalla relazione $j_\tau=j_s-v^3/R^2$, risulta

$$\boxed{j_{\tau,a}(s)=-\frac{g\,v_a(s)}{R}\left[3\cos\beta(s)-2\cos\alpha\right]}.$$

Anche questa componente è negativa nell'intervallo interno, nulla agli estremi e minima a $s=L/2$.

![strappo-vettoriale-tangenziale-spazio.svg](grafici-coerenti/strappo-vettoriale-tangenziale-spazio.svg)

#### 8.5.3. Componente normale dello strappo vettoriale

##### 8.5.3.1. Brachistocrona e parabola

Dalla relazione $j_n=v\,da_n/ds+va_\tau/\rho$ si ricavano

$$\boxed{j_{n,c}(s)=g\sqrt{\pi g}\,C(s)},\qquad
\boxed{j_{n,p}(s)=-\frac{3g\kappa^2\sqrt{g\kappa}(1+\kappa^2)X(s)U(s)}{D(s)^3}}.$$

Le componenti sono positive nella discesa, nulle a $s=L/2$ e negative nella risalita. Per la parabola sono nulle anche agli estremi. Per la cicloide i limiti in A e B sono rispettivamente $g\sqrt{\pi g}$ e $-g\sqrt{\pi g}$.

##### 8.5.3.2. Arco di circonferenza

Usando $j_n=v\,da_n/ds+v a_\tau/R$, si ottiene

$$\boxed{j_{n,a}(s)=-\frac{3g}{R}\,v_a(s)\sin\beta(s)}.$$

La componente è positiva nella discesa e negativa nella risalita. È nulla agli estremi e a $s=L/2$, ed è antisimmetrica rispetto a metà percorso.

![strappo-normale-spazio.svg](grafici-coerenti/strappo-normale-spazio.svg)

#### 8.5.4. Derivata del modulo dell'accelerazione normale

##### 8.5.4.1. Brachistocrona e parabola

La grandezza distinta $q_n=da_n/dt=v\,da_n/ds$ è

$$\boxed{q_{n,c}(s)=\frac{g\sqrt{\pi g}}2\,C(s)},\qquad
\boxed{q_{n,p}(s)=-\frac{g\kappa^2\sqrt{g\kappa}X(s)U(s)\left[2+\kappa^2\left(3-X(s)^2\right)\right]}{D(s)^3}}.$$

##### 8.5.4.2. Arco di circonferenza

La grandezza distinta $q_n=v\,da_n/ds$ vale

$$\boxed{q_{n,a}(s)=-\frac{2g}{R}\,v_a(s)\sin\beta(s)}.$$

Ha gli stessi zeri e lo stesso segno di $j_{n,a}$, con $j_{n,a}=\tfrac32 q_{n,a}$. Tutte le formule circolari di questa sezione valgono su $0\leq s\leq L$, con limiti dall'interno agli estremi, e conservano le unità fisiche delle corrispondenti leggi nel tempo.

![derivata-accelerazione-normale-spazio.svg](grafici-coerenti/derivata-accelerazione-normale-spazio.svg)

Tutte le accelerazioni sono espresse in $\mathrm{m/s^2}$ e tutti gli strappi in $\mathrm{m/s^3}$. Le componenti vettoriali sono riferite alla tangente orientata da A a B e alla normale principale. Le formule valgono per $0\leq s\leq L$, interpretando i valori alle cuspidi come limiti dall'interno. Le funzioni di velocità, accelerazione normale e strappo tangenziale sono simmetriche rispetto a $L/2$; l'accelerazione tangenziale, lo strappo normale e $q_n$ sono antisimmetrici.
