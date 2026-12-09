## 10. Telemetria analitica nello spazio percorso

Consideriamo $A=(-1,0)$ e $B=(1,0)$, con coordinate in metri, partenza da fermo e assenza di attrito. Usiamo le stesse grandezze della [telemetria nel tempo](telemetria-tempo.md), ma espresse in funzione dello spazio percorso $s$, cioè della lunghezza d'arco misurata da A. Non si tratta della coordinata orizzontale $x$.

Il dominio comune è $0\leq s\leq L=8/\pi$. Le formule sono espresse in unità SI. Velocità, accelerazione e strappo mantengono le loro definizioni come derivate rispetto al tempo: cambia soltanto la variabile con cui li rappresentiamo. Nell'interno del percorso vale la regola

$$\frac{d}{dt}=v(s)\frac{d}{ds}.$$

Confrontiamo la brachistocrona con i due archi di pari lunghezza $L=8/\pi$ definiti nel [README](README.md): la parabola e l'arco inferiore di circonferenza. Gli indici $c$, $p$ e $a$ identificano rispettivamente le grandezze delle tre curve; la condizione di lunghezza comune definisce $\kappa$ per la parabola, $\alpha$ e $R$ per la circonferenza.

**Indice**

- [10.1. Parametrizzazione per arco della brachistocrona](#101-parametrizzazione-per-arco-della-brachistocrona)
- [10.2. Parametrizzazione per arco di parabola e circonferenza](#102-parametrizzazione-per-arco-di-parabola-e-circonferenza)
  - [10.2.1. Parabola](#1021-parabola)
  - [10.2.2. Arco di circonferenza](#1022-arco-di-circonferenza)
  - [10.2.3. Lunghezza comune e tempi di arrivo](#1023-lunghezza-comune-e-tempi-di-arrivo)
- [10.3. Velocità nello spazio percorso](#103-velocità-nello-spazio-percorso)
  - [10.3.1. Brachistocrona](#1031-brachistocrona)
  - [10.3.2. Parabola](#1032-parabola)
  - [10.3.3. Arco di circonferenza](#1033-arco-di-circonferenza)
  - [10.3.4. Velocità massime](#1034-velocità-massime)
- [10.4. Accelerazione nello spazio percorso](#104-accelerazione-nello-spazio-percorso)
  - [10.4.1. Accelerazione tangenziale nello spazio percorso](#1041-accelerazione-tangenziale-nello-spazio-percorso)
    - [10.4.1.1. Brachistocrona](#10411-brachistocrona)
    - [10.4.1.2. Parabola](#10412-parabola)
    - [10.4.1.3. Arco di circonferenza](#10413-arco-di-circonferenza)
    - [10.4.1.4. Valori massimi e minimi](#10414-valori-massimi-e-minimi)
  - [10.4.2. Accelerazione normale nello spazio percorso](#1042-accelerazione-normale-nello-spazio-percorso)
    - [10.4.2.1. Brachistocrona](#10421-brachistocrona)
    - [10.4.2.2. Parabola](#10422-parabola)
    - [10.4.2.3. Arco di circonferenza](#10423-arco-di-circonferenza)
    - [10.4.2.4. Accelerazioni normali massime](#10424-accelerazioni-normali-massime)
- [10.5. Strappo nello spazio percorso](#105-strappo-nello-spazio-percorso)
  - [10.5.1. Strappo scalare nello spazio percorso](#1051-strappo-scalare-nello-spazio-percorso)
    - [10.5.1.1. Brachistocrona](#10511-brachistocrona)
    - [10.5.1.2. Parabola](#10512-parabola)
    - [10.5.1.3. Arco di circonferenza](#10513-arco-di-circonferenza)
    - [10.5.1.4. Valori minimi](#10514-valori-minimi)
  - [10.5.2. Componente tangenziale dello strappo vettoriale](#1052-componente-tangenziale-dello-strappo-vettoriale)
    - [10.5.2.1. Brachistocrona](#10521-brachistocrona)
    - [10.5.2.2. Parabola](#10522-parabola)
    - [10.5.2.3. Arco di circonferenza](#10523-arco-di-circonferenza)
    - [10.5.2.4. Valori minimi](#10524-valori-minimi)
  - [10.5.3. Componente normale dello strappo vettoriale](#1053-componente-normale-dello-strappo-vettoriale)
    - [10.5.3.1. Brachistocrona](#10531-brachistocrona)
    - [10.5.3.2. Parabola](#10532-parabola)
    - [10.5.3.3. Arco di circonferenza](#10533-arco-di-circonferenza)
    - [10.5.3.4. Valori massimi e minimi](#10534-valori-massimi-e-minimi)
  - [10.5.4. Derivata del modulo dell'accelerazione normale](#1054-derivata-del-modulo-dellaccelerazione-normale)
    - [10.5.4.1. Brachistocrona](#10541-brachistocrona)
    - [10.5.4.2. Parabola](#10542-parabola)
    - [10.5.4.3. Arco di circonferenza](#10543-arco-di-circonferenza)
    - [10.5.4.4. Valori massimi e minimi](#10544-valori-massimi-e-minimi)

### 10.1. Parametrizzazione per arco della brachistocrona

Il raggio della cicloide è $r=1/\pi$ e lo spazio percorso è $s=4r[1-\cos(\theta/2)]$. Definiamo

$$C(s)=1-\frac{\pi s}{4},\qquad Q(s)=\sqrt{1-C(s)^2}.$$

Poiché $0\leq\theta/2\leq\pi$, l'inversione è univoca:

$$\theta(s)=2\arccos C(s),\qquad
x_c(s)=-1+\frac{\theta(s)-\sin\theta(s)}\pi,\qquad
y_c(s)=-\frac{2Q(s)^2}\pi.$$

La funzione inversa della legge $s_c(t)$ dà il tempo trascorso al raggiungimento dello spazio $s$:

$$\boxed{t_c(s)=\frac{2}{\sqrt{\pi g}}\arccos C(s)}.$$

### 10.2. Parametrizzazione per arco di parabola e circonferenza

Le tre funzioni $t_c(s)$, $t_p(s)$ e $t_a(s)$ sono le inverse delle rispettive leggi dello spazio percorso nel tempo. Tutte partono da zero, hanno dominio $0\leq s\leq L=8/\pi$ e raggiungono B con tempi totali diversi, ordinati come $t_c(L)<t_a(L)<t_p(L)$.

#### 10.2.1. Parabola

Per la parabola $y=\kappa(x^2-1)/2$, definiamo la lunghezza d'arco da A fino alla coordinata $x$:

$$S(x)=\int_{-1}^{x}\sqrt{1+\kappa^2u^2}\thinspace du
=\frac12\left[x\sqrt{1+\kappa^2x^2}+\frac{\mathrm{arsinh}(\kappa x)}\kappa
+\sqrt{1+\kappa^2}+\frac{\mathrm{arsinh}\thinspace\kappa}{\kappa}\right].$$

La funzione $S$ è strettamente crescente su $[-1,1]$, con $S(-1)=0$ e $S(1)=L$. Esiste quindi l'inversa

$$X(s)=S^{-1}(s),\qquad D(s)=1+\kappa^2X(s)^2,\qquad U(s)=\sqrt{1-X(s)^2}.$$

La posizione è $x_p(s)=X(s)$, $y_p(s)=\kappa[X(s)^2-1]/2$. Per valutare le formule basta risolvere numericamente $S(X)=s$ in $[-1,1]$; per simmetria $X(L-s)=-X(s)$ e $X(L/2)=0$.

Ponendo $\Phi(s)=\arccos[-X(s)]$, il tempo trascorso è

$$\boxed{t_p(s)=\frac1{\sqrt{g\kappa}}\int_0^{\Phi(s)}\sqrt{1+\kappa^2\cos^2u}\thinspace du}.$$

#### 10.2.2. Arco di circonferenza

Usiamo $\alpha/\sin\alpha=4/\pi$ e $R=1/\sin\alpha$, definiti nel [README](README.md). Poiché la curvatura è costante, l'angolo dipende linearmente dalla lunghezza percorsa:

$$\beta(s)=\frac{s}{R}-\alpha,\qquad
\Delta(s)=\cos\beta(s)-\cos\alpha,\qquad 0\leq s\leq L=2R\alpha.$$

La posizione è quindi

$$x_a(s)=R\sin\beta(s),\qquad y_a(s)=-R\Delta(s).$$

Il tempo trascorso si ottiene integrando $dt/ds=1/v$:

$$\boxed{t_a(s)=\sqrt{\frac{R}{2g}}\int_{-\alpha}^{\beta(s)}\frac{du}{\sqrt{\cos u-\cos\alpha}}}.$$

Gli integrali impropri agli estremi convergono. È la stessa funzione $H(\beta(s))$ definita nella telemetria nel tempo, inversa della legge $s_a(t)$.

#### 10.2.3. Lunghezza comune e tempi di arrivo

La lunghezza comune è $L=8/\pi$. I tempi totali sono:

- **Brachistocrona:** $t_c(L)=2\sqrt{\pi/g}\approx1.131801925\thinspace\mathrm{s}$.
- **Arco di circonferenza:** $t_a(L)=H(\alpha)\approx1.142180878\thinspace\mathrm{s}$.
- **Parabola:** $t_p(L)=T(\pi)\approx1.172769223\thinspace\mathrm{s}$.

I tempi di arrivo sono ordinati come $t_c(L)<t_a(L)<t_p(L)$.

![tempo-spazio.svg](grafici-coerenti/tempo-spazio.svg)

### 10.3. Velocità nello spazio percorso

Dalla conservazione dell'energia, $v(s)=\sqrt{-2gy(s)}$. Le tre velocità sono nulle agli estremi e massime nel punto più basso, a $s=L/2$.

#### 10.3.1. Brachistocrona

Con $Q(s)$ definito nella sezione 10.1, risulta

$$\boxed{v_c(s)=2\sqrt{\frac g\pi}\thinspace Q(s)}.$$

#### 10.3.2. Parabola

Con $U(s)$ definito nella sezione 10.2.1, risulta

$$\boxed{v_p(s)=\sqrt{g\kappa}\thinspace U(s)}.$$

#### 10.3.3. Arco di circonferenza

Con $\beta(s)$ e $\Delta(s)$ definiti nella sezione 10.2.2, la conservazione dell'energia fornisce

$$\boxed{v_a(s)=\sqrt{2gR\Delta(s)}}.$$

#### 10.3.4. Velocità massime

- **Brachistocrona:** $v_{c,\max}=v_c(L/2)=2\sqrt{g/\pi}\approx3.53419\thinspace\mathrm{m/s}$.
- **Parabola:** $v_{p,\max}=v_p(L/2)=\sqrt{g\kappa}\approx3.73263\thinspace\mathrm{m/s}$.
- **Arco di circonferenza:** $v_{a,\max}=v_a(L/2)=\sqrt{2gR(1-\cos\alpha)}\approx3.61391\thinspace\mathrm{m/s}$.

![velocita-spazio.svg](grafici-coerenti/velocita-spazio.svg)

### 10.4. Accelerazione nello spazio percorso

#### 10.4.1. Accelerazione tangenziale nello spazio percorso

L'accelerazione tangenziale è $a_\tau(s)=v(s)\thinspace dv/ds$. Per tutte e tre le traiettorie è positiva nella discesa, nulla a $s=L/2$ e negativa nella risalita.

##### 10.4.1.1. Brachistocrona

Per la brachistocrona risulta

$$\boxed{a_{\tau,c}(s)=gC(s)}.$$

##### 10.4.1.2. Parabola

Per la parabola risulta

$$\boxed{a_{\tau,p}(s)=-\frac{g\kappa X(s)}{\sqrt{D(s)}}}.$$

##### 10.4.1.3. Arco di circonferenza

Dalla proiezione della gravità sulla tangente, oppure da $a_\tau=v\thinspace dv/ds$, otteniamo

$$\boxed{a_{\tau,a}(s)=-g\sin\beta(s)}.$$

##### 10.4.1.4. Valori massimi e minimi

Per ciascuna traiettoria il massimo si raggiunge in A e il minimo in B, con valori opposti. I massimi sono:

- **Brachistocrona:** $a_{\tau,c,\max}=g$.
- **Parabola:** $a_{\tau,p,\max}=g\kappa/\sqrt{1+\kappa^2}\approx8.02116\thinspace\mathrm{m/s^2}$.
- **Arco di circonferenza:** $a_{\tau,a,\max}=g\sin\alpha\approx9.05014\thinspace\mathrm{m/s^2}$.

I minimi sono i rispettivi valori negativi. Agli estremi si intendono le derivate unilaterali relative al tratto da A a B.

![accelerazione-spazio.svg](grafici-coerenti/accelerazione-spazio.svg)

#### 10.4.2. Accelerazione normale nello spazio percorso

Il modulo dell'accelerazione normale è $a_n=v^2/\rho$. Per tutte e tre le traiettorie è nullo agli estremi e massimo a $s=L/2$, con limiti dall'interno alle cuspidi della cicloide.

##### 10.4.2.1. Brachistocrona

Il raggio di curvatura è $\rho_c(s)=4Q(s)/\pi$, da cui

$$\boxed{a_{n,c}(s)=gQ(s)}.$$

##### 10.4.2.2. Parabola

Il raggio di curvatura è $\rho_p(s)=D(s)^{3/2}/\kappa$, da cui

$$\boxed{a_{n,p}(s)=\frac{g\kappa^2U(s)^2}{D(s)^{3/2}}}.$$

##### 10.4.2.3. Arco di circonferenza

Il raggio di curvatura è $\rho_a=R$, costante. Quindi

$$\boxed{a_{n,a}(s)=\frac{v_a(s)^2}{R}=2g\Delta(s)}.$$

##### 10.4.2.4. Accelerazioni normali massime

I massimi si raggiungono nel punto più basso di ciascuna traiettoria:

- **Brachistocrona:** $a_{n,c,\max}=g$.
- **Parabola:** $a_{n,p,\max}=g\kappa^2\approx19.78757\thinspace\mathrm{m/s^2}$.
- **Arco di circonferenza:** $a_{n,a,\max}=2g(1-\cos\alpha)\approx12.04872\thinspace\mathrm{m/s^2}$.

Il minimo comune è zero, raggiunto agli estremi.

![accelerazione-normale-spazio.svg](grafici-coerenti/accelerazione-normale-spazio.svg)

### 10.5. Strappo nello spazio percorso

#### 10.5.1. Strappo scalare nello spazio percorso

Come nella telemetria nel tempo, distinguiamo lo strappo scalare $j_s=da_\tau/dt=d^3s/dt^3$ dalle componenti dello strappo vettoriale $\mathbf j=d\mathbf a/dt$. Esprimere lo strappo in funzione di $s$ non significa sostituire la derivata temporale con una derivata spaziale: vale $j_s(s)=v(s)\thinspace da_\tau/ds$.

Per tutte e tre le traiettorie, lo strappo scalare è negativo nell'intervallo interno, nullo agli estremi e minimo a $s=L/2$.

##### 10.5.1.1. Brachistocrona

Per la brachistocrona risulta

$$\boxed{j_{s,c}(s)=-\frac{g\sqrt{\pi g}}2\thinspace Q(s)}.$$

##### 10.5.1.2. Parabola

Per la parabola risulta

$$\boxed{j_{s,p}(s)=-\frac{(g\kappa)^{3/2}U(s)}{D(s)^2}}.$$

##### 10.5.1.3. Arco di circonferenza

Applicando $j_s=v\thinspace da_\tau/ds$ e $d\beta/ds=1/R$, troviamo

$$\boxed{j_{s,a}(s)=-\frac{g}{R}\thinspace v_a(s)\cos\beta(s)}.$$

##### 10.5.1.4. Valori minimi

I minimi si raggiungono nel punto più basso di ciascuna traiettoria:

- **Brachistocrona:** $j_{s,c,\min}=-g\sqrt{\pi g}/2\approx-27.23005\thinspace\mathrm{m/s^3}$.
- **Parabola:** $j_{s,p,\min}=-(g\kappa)^{3/2}\approx-52.00512\thinspace\mathrm{m/s^3}$.
- **Arco di circonferenza:** $j_{s,a,\min}=-g v_{a,\max}/R\approx-32.70638\thinspace\mathrm{m/s^3}$.

Il massimo comune è zero, raggiunto agli estremi. Il simbolo $v_{a,\max}$ è definito nella sezione 10.3.4.

![strappo-tangenziale-spazio.svg](grafici-coerenti/strappo-tangenziale-spazio.svg)

#### 10.5.2. Componente tangenziale dello strappo vettoriale

Tenendo conto della rotazione della tangente, vale $j_\tau=j_s-v^3/\rho^2$ per tutte e tre le traiettorie.

##### 10.5.2.1. Brachistocrona

Per la brachistocrona otteniamo

$$\boxed{j_{\tau,c}(s)=-g\sqrt{\pi g}\thinspace Q(s)}.$$

##### 10.5.2.2. Parabola

Per la parabola otteniamo

$$\boxed{j_{\tau,p}(s)=-\frac{(g\kappa)^{3/2}(1+\kappa^2)U(s)}{D(s)^3}}.$$

##### 10.5.2.3. Arco di circonferenza

Dalla relazione $j_\tau=j_s-v^3/R^2$, risulta

$$\boxed{j_{\tau,a}(s)=-\frac{g\thinspace v_a(s)}{R}\left[3\cos\beta(s)-2\cos\alpha\right]}.$$

##### 10.5.2.4. Valori minimi

I minimi si raggiungono nel punto più basso di ciascuna traiettoria:

- **Brachistocrona:** $j_{\tau,c,\min}=-g\sqrt{\pi g}\approx-54.46010\thinspace\mathrm{m/s^3}$.
- **Parabola:** $j_{\tau,p,\min}=-(g\kappa)^{3/2}(1+\kappa^2)\approx-156.90371\thinspace\mathrm{m/s^3}$.
- **Arco di circonferenza:** $j_{\tau,a,\min}=-(g v_{a,\max}/R)(3-2\cos\alpha)\approx-72.87660\thinspace\mathrm{m/s^3}$.

Il massimo comune è zero, raggiunto agli estremi.

![strappo-vettoriale-tangenziale-spazio.svg](grafici-coerenti/strappo-vettoriale-tangenziale-spazio.svg)

#### 10.5.3. Componente normale dello strappo vettoriale

La relazione generale è $j_n=v\thinspace da_n/ds+va_\tau/\rho$. Per tutte e tre le traiettorie, la componente è positiva nella discesa, nulla a $s=L/2$ e negativa nella risalita. Per parabola e circonferenza è nulla anche agli estremi.

##### 10.5.3.1. Brachistocrona

Per la brachistocrona si ricava

$$\boxed{j_{n,c}(s)=g\sqrt{\pi g}\thinspace C(s)}.$$

##### 10.5.3.2. Parabola

Per la parabola si ricava

$$\boxed{j_{n,p}(s)=-\frac{3g\kappa^2\sqrt{g\kappa}(1+\kappa^2)X(s)U(s)}{D(s)^3}}.$$

##### 10.5.3.3. Arco di circonferenza

Usando $j_n=v\thinspace da_n/ds+v a_\tau/R$, si ottiene

$$\boxed{j_{n,a}(s)=-\frac{3g}{R}\thinspace v_a(s)\sin\beta(s)}.$$

La componente è positiva nella discesa e negativa nella risalita. È nulla agli estremi e a $s=L/2$, ed è antisimmetrica rispetto a metà percorso.

##### 10.5.3.4. Valori massimi e minimi

Per ciascuna traiettoria il minimo è l'opposto del massimo. I massimi sono:

- **Brachistocrona:** $j_{n,c,\max}=g\sqrt{\pi g}\approx54.46010\thinspace\mathrm{m/s^3}$.
- **Parabola:** $j_{n,p,\max}\approx116.00289\thinspace\mathrm{m/s^3}$.
- **Arco di circonferenza:** $j_{n,a,\max}\approx50.22464\thinspace\mathrm{m/s^3}$.

Per la cicloide gli estremi sono limiti alle cuspidi: massimo in A e minimo in B. Per parabola e circonferenza i valori sono ottenuti numericamente dalle leggi precedenti e si raggiungono in punti interni, prima e dopo il punto più basso rispettivamente.

![strappo-normale-spazio.svg](grafici-coerenti/strappo-normale-spazio.svg)

#### 10.5.4. Derivata del modulo dell'accelerazione normale

La grandezza distinta $q_n=da_n/dt=v\thinspace da_n/ds$ si calcola con la stessa regola su tutte e tre le traiettorie.

##### 10.5.4.1. Brachistocrona

Per la brachistocrona risulta

$$\boxed{q_{n,c}(s)=\frac{g\sqrt{\pi g}}2\thinspace C(s)}.$$

##### 10.5.4.2. Parabola

Per la parabola risulta

$$\boxed{q_{n,p}(s)=-\frac{g\kappa^2\sqrt{g\kappa}X(s)U(s)\left[2+\kappa^2\left(3-X(s)^2\right)\right]}{D(s)^3}}.$$

##### 10.5.4.3. Arco di circonferenza

La grandezza distinta $q_n=v\thinspace da_n/ds$ vale

$$\boxed{q_{n,a}(s)=-\frac{2g}{R}\thinspace v_a(s)\sin\beta(s)}.$$

Ha gli stessi zeri e lo stesso segno di $j_{n,a}$, con $j_{n,a}=\tfrac32 q_{n,a}$. Tutte le formule circolari di questa sezione valgono su $0\leq s\leq L$, con limiti dall'interno agli estremi, e conservano le unità fisiche delle corrispondenti leggi nel tempo.

##### 10.5.4.4. Valori massimi e minimi

Per ciascuna traiettoria il minimo è l'opposto del massimo. I massimi sono:

- **Brachistocrona:** $q_{n,c,\max}=g\sqrt{\pi g}/2\approx27.23005\thinspace\mathrm{m/s^3}$.
- **Parabola:** $q_{n,p,\max}\approx100.97064\thinspace\mathrm{m/s^3}$.
- **Arco di circonferenza:** $q_{n,a,\max}\approx33.48309\thinspace\mathrm{m/s^3}$.

Per la cicloide si intendono i limiti alle cuspidi. Per parabola e circonferenza gli estremi sono interni e i valori sono ottenuti numericamente dalle leggi precedenti.

![derivata-accelerazione-normale-spazio.svg](grafici-coerenti/derivata-accelerazione-normale-spazio.svg)

Tutte le accelerazioni sono espresse in $\mathrm{m/s^2}$ e tutti gli strappi in $\mathrm{m/s^3}$. Le componenti vettoriali sono riferite alla tangente orientata da A a B e alla normale principale. Le formule valgono per $0\leq s\leq L$, interpretando i valori alle cuspidi come limiti dall'interno. Le funzioni di velocità, accelerazione normale e strappo tangenziale sono simmetriche rispetto a $L/2$; l'accelerazione tangenziale, lo strappo normale e $q_n$ sono antisimmetrici.
