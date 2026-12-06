## 7. Telemetria analitica nel tempo

Consideriamo l'esempio $A=(-1,0)$, $B=(1,0)$, con coordinate in metri, partenza da fermo e assenza di attrito. Indichiamo con $g>0$ l'accelerazione di gravità. Le formule seguenti sono espresse in unità SI. Lo spazio $s(t)$ è la lunghezza d'arco percorsa da A, non la coordinata orizzontale $x(t)$; poniamo $t=0$ alla partenza e consideriamo il moto fino al primo arrivo in B.

Confrontiamo la brachistocrona con i due archi di pari lunghezza $L=8/\pi$ definiti nel [README](README.md): la parabola e l'arco inferiore di circonferenza. Gli indici $c$, $p$ e $a$ identificano rispettivamente le grandezze delle tre curve; la condizione di lunghezza comune definisce $\kappa$ per la parabola, $\alpha$ e $R$ per la circonferenza.

**Indice**

- [7.1. Spazio percorso nel tempo sulla brachistocrona](#71-spazio-percorso-nel-tempo-sulla-brachistocrona)
- [7.2. Spazio percorso nel tempo su parabola e circonferenza](#72-spazio-percorso-nel-tempo-su-parabola-e-circonferenza)
  - [7.2.1. Parabola](#721-parabola)
  - [7.2.2. Arco di circonferenza](#722-arco-di-circonferenza)
  - [7.2.3. Lunghezza comune e tempi di arrivo](#723-lunghezza-comune-e-tempi-di-arrivo)
- [7.3. Velocità nel tempo](#73-velocità-nel-tempo)
  - [7.3.1. Brachistocrona](#731-brachistocrona)
  - [7.3.2. Parabola](#732-parabola)
  - [7.3.3. Arco di circonferenza](#733-arco-di-circonferenza)
  - [7.3.4. Velocità massime](#734-velocità-massime)
- [7.4. Accelerazione nel tempo](#74-accelerazione-nel-tempo)
  - [7.4.1. Accelerazione tangenziale nel tempo](#741-accelerazione-tangenziale-nel-tempo)
    - [7.4.1.1. Brachistocrona](#7411-brachistocrona)
    - [7.4.1.2. Parabola](#7412-parabola)
    - [7.4.1.3. Arco di circonferenza](#7413-arco-di-circonferenza)
    - [7.4.1.4. Valori massimi e minimi](#7414-valori-massimi-e-minimi)
  - [7.4.2. Accelerazione normale nel tempo](#742-accelerazione-normale-nel-tempo)
    - [7.4.2.1. Brachistocrona](#7421-brachistocrona)
    - [7.4.2.2. Parabola](#7422-parabola)
    - [7.4.2.3. Arco di circonferenza](#7423-arco-di-circonferenza)
    - [7.4.2.4. Accelerazioni normali massime](#7424-accelerazioni-normali-massime)
- [7.5. Strappo nel tempo](#75-strappo-nel-tempo)
  - [7.5.1. Strappo scalare nel tempo](#751-strappo-scalare-nel-tempo)
    - [7.5.1.1. Brachistocrona](#7511-brachistocrona)
    - [7.5.1.2. Parabola](#7512-parabola)
    - [7.5.1.3. Arco di circonferenza](#7513-arco-di-circonferenza)
    - [7.5.1.4. Valori minimi](#7514-valori-minimi)
  - [7.5.2. Componente tangenziale dello strappo vettoriale](#752-componente-tangenziale-dello-strappo-vettoriale)
    - [7.5.2.1. Brachistocrona](#7521-brachistocrona)
    - [7.5.2.2. Parabola](#7522-parabola)
    - [7.5.2.3. Arco di circonferenza](#7523-arco-di-circonferenza)
    - [7.5.2.4. Valori minimi](#7524-valori-minimi)
  - [7.5.3. Componente normale dello strappo vettoriale](#753-componente-normale-dello-strappo-vettoriale)
    - [7.5.3.1. Brachistocrona](#7531-brachistocrona)
    - [7.5.3.2. Parabola](#7532-parabola)
    - [7.5.3.3. Arco di circonferenza](#7533-arco-di-circonferenza)
    - [7.5.3.4. Valori massimi e minimi](#7534-valori-massimi-e-minimi)
  - [7.5.4. Derivata del modulo dell'accelerazione normale](#754-derivata-del-modulo-dellaccelerazione-normale)
    - [7.5.4.1. Brachistocrona](#7541-brachistocrona)
    - [7.5.4.2. Parabola](#7542-parabola)
    - [7.5.4.3. Arco di circonferenza](#7543-arco-di-circonferenza)
    - [7.5.4.4. Valori massimi e minimi](#7544-valori-massimi-e-minimi)

### 7.1. Spazio percorso nel tempo sulla brachistocrona

Il raggio della cicloide è $r=1/\pi$. Dalla conservazione dell'energia e dalla lunghezza d'arco elementare si ricava

$$v_c(\theta)=2\sqrt{gr}\sin\frac\theta2,\qquad
\frac{ds_c}{d\theta}=2r\sin\frac\theta2,\qquad
t=\sqrt{\frac rg}\thinspace\theta.$$

Integrando da $\theta=0$ e sostituendo $\theta=\sqrt{\pi g}\thinspace t$, otteniamo

$$\boxed{s_c(t)=\frac4\pi\left[1-\cos\left(\frac{\sqrt{\pi g}}2\thinspace t\right)\right]},\qquad
0\leq t\leq t_c=2\sqrt{\frac\pi g}.$$

### 7.2. Spazio percorso nel tempo su parabola e circonferenza

#### 7.2.1. Parabola

Per la parabola $y=\kappa(x^2-1)/2$, la conservazione dell'energia fornisce

$$v_p(x)=\sqrt{g\kappa(1-x^2)},\qquad
\frac{ds_p}{dx}=\sqrt{1+\kappa^2x^2}.$$

Introduciamo il parametro $\varphi\in[0,\pi]$ mediante $x=-\cos\varphi$ e definiamo la funzione tempo

$$T(\varphi)=\frac1{\sqrt{g\kappa}}\int_0^\varphi\sqrt{1+\kappa^2\cos^2 u}\thinspace du.$$

Poiché $T$ è strettamente crescente, esiste l'inversa $\varphi(t)=T^{-1}(t)$. La seconda legge dello spazio percorso è quindi

$$\boxed{s_p(t)=\frac12\left[
\sqrt{1+\kappa^2}+\frac{\mathrm{arsinh}\thinspace\kappa}{\kappa}
-\cos\varphi(t)\sqrt{1+\kappa^2\cos^2\varphi(t)}
-\frac{\mathrm{arsinh}(\kappa\cos\varphi(t))}{\kappa}
\right]},$$

$$0\leq t\leq t_p=T(\pi).$$

Questa è una rappresentazione esatta tramite l'inversa di un integrale ellittico. Per calcolarla numericamente, si risolve $T(\varphi)=t$ nell'intervallo $[0,\pi]$ e si sostituisce il risultato nella formula di $s_p(t)$.

#### 7.2.2. Arco di circonferenza

Usiamo il semiangolo $\alpha$ e il raggio $R$ definiti nel [README](README.md), con $\alpha/\sin\alpha=4/\pi$ e $R=1/\sin\alpha$. Il parametro angolare $\beta$ cresce da $-\alpha$ in A a $\alpha$ in B; la lunghezza percorsa è $s=R(\beta+\alpha)$.

Dalla conservazione dell'energia definiamo la funzione tempo

$$H(\beta)=\sqrt{\frac{R}{2g}}\int_{-\alpha}^{\beta}\frac{du}{\sqrt{\cos u-\cos\alpha}}.$$

Le singolarità agli estremi sono integrabili. La funzione $H$ è continua e strettamente crescente su $[-\alpha,\alpha]$, quindi ammette l'inversa $\beta(t)=H^{-1}(t)$. La terza legge dello spazio percorso è

$$\boxed{s_a(t)=R\left[\alpha+\beta(t)\right]},\qquad
0\leq t\leq t_a=H(\alpha).$$

La rappresentazione è esatta e usa l'inversa di un integrale ellittico. Per il calcolo numerico si può porre $\beta=-\alpha\cos\psi$, con $0\leq\psi\leq\pi$, eliminando le singolarità dell'integrando con i rispettivi limiti finiti.

#### 7.2.3. Lunghezza comune e tempi di arrivo

Le tre leggi dello spazio percorso partono da zero e raggiungono la stessa lunghezza:

$$s_c(0)=s_p(0)=s_a(0)=0,\qquad s_c(t_c)=s_a(t_a)=s_p(t_p)=\frac8\pi.$$

- **Brachistocrona:** $t_c=2\sqrt{\pi/g}\approx1.131801925\thinspace\mathrm{s}$.
- **Arco di circonferenza:** $t_a=H(\alpha)\approx1.142180878\thinspace\mathrm{s}$.
- **Parabola:** $t_p=T(\pi)\approx1.172769223\thinspace\mathrm{s}$.

I tempi di arrivo sono ordinati come $t_c<t_a<t_p$.

![spazio-tempo.svg](grafici-coerenti/spazio-tempo.svg)

### 7.3. Velocità nel tempo

La velocità scalare è $v(t)=ds/dt$. Le tre velocità sono nulle alla partenza e all'arrivo. Per simmetria, ciascuna raggiunge il massimo nel punto più basso, a metà del proprio tempo di percorrenza: $t_c/2$, $t_p/2$ e $t_a/2$.

#### 7.3.1. Brachistocrona

Derivando la legge dello spazio percorso sulla brachistocrona, otteniamo

$$\boxed{v_c(t)=2\sqrt{\frac g\pi}\sin\left(\frac{\sqrt{\pi g}}2\thinspace t\right)},\qquad
0\leq t\leq t_c=2\sqrt{\frac\pi g}.$$

#### 7.3.2. Parabola

Per la parabola, usando $x(t)=-\cos\varphi(t)$ e $\varphi(t)=T^{-1}(t)$ definiti nella sezione 7.2.1, risulta

$$\boxed{v_p(t)=\sqrt{g\kappa}\sin\varphi(t)
=\sqrt{g\kappa}\sin\bigl(T^{-1}(t)\bigr)},\qquad
0\leq t\leq t_p=T(\pi).$$

#### 7.3.3. Arco di circonferenza

Con $\beta(t)=H^{-1}(t)$, definita nella sezione 7.2.2, la conservazione dell'energia fornisce

$$\boxed{v_a(t)=\sqrt{2gR\left[\cos\beta(t)-\cos\alpha\right]}},\qquad 0\leq t\leq t_a.$$

#### 7.3.4. Velocità massime

- **Brachistocrona:** $v_{c,\max}=v_c(t_c/2)=2\sqrt{g/\pi}\approx3.53419\thinspace\mathrm{m/s}$.
- **Parabola:** $v_{p,\max}=v_p(t_p/2)=\sqrt{g\kappa}\approx3.73263\thinspace\mathrm{m/s}$.
- **Arco di circonferenza:** $v_{a,\max}=v_a(t_a/2)=\sqrt{2gR(1-\cos\alpha)}\approx3.61391\thinspace\mathrm{m/s}$.

![velocita-tempo.svg](grafici-coerenti/velocita-tempo.svg)

### 7.4. Accelerazione nel tempo

#### 7.4.1. Accelerazione tangenziale nel tempo

Derivando la velocità scalare otteniamo l'accelerazione tangenziale $a_{\tau}(t)=dv/dt=d^2s/dt^2$, positiva quando la velocità aumenta e negativa quando diminuisce. L'accelerazione vettoriale totale comprende anche una componente normale, dovuta alla curvatura della traiettoria.

Per tutte e tre le traiettorie, l'accelerazione tangenziale è positiva nella discesa, nulla nel punto più basso (rispettivamente a $t_c/2$, $t_p/2$ e $t_a/2$) e negativa nella risalita.

##### 7.4.1.1. Brachistocrona

Per la brachistocrona risulta

$$\boxed{a_{\tau,c}(t)=g\cos\left(\frac{\sqrt{\pi g}}2\thinspace t\right)},\qquad
0\leq t\leq t_c=2\sqrt{\frac\pi g}.$$

##### 7.4.1.2. Parabola

Per la parabola, dalla definizione di $T$ ricaviamo

$$\frac{d\varphi}{dt}=\frac{\sqrt{g\kappa}}{\sqrt{1+\kappa^2\cos^2\varphi(t)}}.$$

Derivando $v_p(t)=\sqrt{g\kappa}\sin\varphi(t)$, con $\varphi(t)=T^{-1}(t)$, otteniamo

$$\boxed{a_{\tau,p}(t)=\frac{g\kappa\cos\varphi(t)}{\sqrt{1+\kappa^2\cos^2\varphi(t)}}},\qquad
0\leq t\leq t_p=T(\pi).$$

##### 7.4.1.3. Arco di circonferenza

La tangente orientata da A a B è $(\cos\beta,\sin\beta)$ e $d\beta/dt=v_a/R$. La proiezione della gravità lungo la tangente dà

$$\boxed{a_{\tau,a}(t)=-g\sin\beta(t)},\qquad 0\leq t\leq t_a.$$

##### 7.4.1.4. Valori massimi e minimi

Per ciascuna traiettoria il massimo si raggiunge in A e il minimo in B, con valori opposti. I massimi sono:

- **Brachistocrona:** $a_{\tau,c,\max}=g$.
- **Parabola:** $a_{\tau,p,\max}=g\kappa/\sqrt{1+\kappa^2}\approx8.02116\thinspace\mathrm{m/s^2}$.
- **Arco di circonferenza:** $a_{\tau,a,\max}=g\sin\alpha\approx9.05014\thinspace\mathrm{m/s^2}$.

I minimi sono i rispettivi valori negativi. Agli estremi si intendono le derivate unilaterali relative al tratto da A a B.

![accelerazione-tempo.svg](grafici-coerenti/accelerazione-tempo.svg)

#### 7.4.2. Accelerazione normale nel tempo

L'accelerazione normale è diretta verso il centro di curvatura della traiettoria. Il suo modulo è

$$a_n(t)=\frac{v(t)^2}{\rho(t)},$$

dove $\rho$ è il raggio di curvatura. Insieme all'accelerazione tangenziale determina l'accelerazione vettoriale totale: $\mathbf a=a_\tau\mathbf t+a_n\mathbf n$, con $\mathbf t$ versore tangente orientato da A a B e $\mathbf n$ versore normale principale.

Per tutte e tre le traiettorie, il modulo è non negativo, nullo agli estremi e massimo nel punto più basso, a metà del rispettivo tempo di percorrenza. Alle cuspidi della cicloide si intendono i limiti dall'interno.

##### 7.4.2.1. Brachistocrona

Per la brachistocrona, il raggio di curvatura nei punti interni è $\rho_c(\theta)=4r\sin(\theta/2)$. Usando $r=1/\pi$ e $\theta(t)=\sqrt{\pi g}\thinspace t$, si ottiene

$$\boxed{a_{n,c}(t)=g\sin\left(\frac{\sqrt{\pi g}}2\thinspace t\right)},\qquad
0\leq t\leq t_c=2\sqrt{\frac\pi g}.$$

Alle cuspidi A e B il raggio di curvatura si annulla: i valori $a_{n,c}(0)=a_{n,c}(t_c)=0$ indicano i limiti dall'interno dell'arco.

##### 7.4.2.2. Parabola

Per la parabola $y=\kappa(x^2-1)/2$, il raggio di curvatura è

$$\rho_p(x)=\frac{(1+\kappa^2x^2)^{3/2}}{\kappa}.$$

Sostituendo $x(t)=-\cos\varphi(t)$ e $v_p(t)^2=g\kappa\sin^2\varphi(t)$, con $\varphi(t)=T^{-1}(t)$ definita nella sezione 7.2.1, risulta

$$\boxed{a_{n,p}(t)=\frac{g\kappa^2\sin^2\varphi(t)}{\left(1+\kappa^2\cos^2\varphi(t)\right)^{3/2}}},\qquad
0\leq t\leq t_p=T(\pi).$$

##### 7.4.2.3. Arco di circonferenza

Il raggio di curvatura è costante e uguale a $R$. Ne segue

$$\boxed{a_{n,a}(t)=\frac{v_a(t)^2}{R}=2g\left[\cos\beta(t)-\cos\alpha\right]},\qquad 0\leq t\leq t_a.$$

##### 7.4.2.4. Accelerazioni normali massime

I massimi si raggiungono nel punto più basso di ciascuna traiettoria:

- **Brachistocrona:** $a_{n,c,\max}=g$.
- **Parabola:** $a_{n,p,\max}=g\kappa^2\approx19.78757\thinspace\mathrm{m/s^2}$.
- **Arco di circonferenza:** $a_{n,a,\max}=2g(1-\cos\alpha)\approx12.04872\thinspace\mathrm{m/s^2}$.

Il minimo comune è zero, raggiunto agli estremi.

![accelerazione-normale-tempo.svg](grafici-coerenti/accelerazione-normale-tempo.svg)

### 7.5. Strappo nel tempo

#### 7.5.1. Strappo scalare nel tempo

Proseguendo la telemetria scalare, definiamo lo strappo scalare lungo la traiettoria come la derivata temporale dell'accelerazione tangenziale:

$$j_s(t)=\frac{da_\tau}{dt}=\frac{d^3s}{dt^3}.$$

Questa grandezza si misura in $\mathrm{m/s^3}$. Su una traiettoria curva va distinta dalla componente tangenziale dello strappo vettoriale $\mathbf j=d\mathbf a/dt$, riportata sotto.

Per tutte e tre le traiettorie, lo strappo scalare è negativo nell'intervallo interno: l'accelerazione tangenziale diminuisce durante tutto il percorso. È nullo agli estremi (con derivate unilaterali) e minimo nel punto più basso.

##### 7.5.1.1. Brachistocrona

Derivando la formula della sezione 7.4.1, per la brachistocrona otteniamo

$$\boxed{j_{s,c}(t)=-\frac{g\sqrt{\pi g}}2\sin\left(\frac{\sqrt{\pi g}}2\thinspace t\right)},\qquad
0\leq t\leq t_c=2\sqrt{\frac\pi g}.$$

##### 7.5.1.2. Parabola

Per la parabola, usando $\varphi(t)=T^{-1}(t)$ e la sua derivata già definita, risulta

$$\boxed{j_{s,p}(t)=-\frac{(g\kappa)^{3/2}\sin\varphi(t)}{\left(1+\kappa^2\cos^2\varphi(t)\right)^2}},\qquad
0\leq t\leq t_p=T(\pi).$$

##### 7.5.1.3. Arco di circonferenza

Derivando $a_{\tau,a}=-g\sin\beta$ e usando $d\beta/dt=v_a/R$, otteniamo

$$\boxed{j_{s,a}(t)=-\frac{g}{R}\thinspace v_a(t)\cos\beta(t)},\qquad 0\leq t\leq t_a.$$

##### 7.5.1.4. Valori minimi

I minimi si raggiungono nel punto più basso di ciascuna traiettoria:

- **Brachistocrona:** $j_{s,c,\min}=-g\sqrt{\pi g}/2\approx-27.23005\thinspace\mathrm{m/s^3}$.
- **Parabola:** $j_{s,p,\min}=-(g\kappa)^{3/2}\approx-52.00512\thinspace\mathrm{m/s^3}$.
- **Arco di circonferenza:** $j_{s,a,\min}=-g v_{a,\max}/R\approx-32.70638\thinspace\mathrm{m/s^3}$.

Il massimo comune è zero, raggiunto agli estremi. Il simbolo $v_{a,\max}$ è definito nella sezione 7.3.4.

![strappo-tangenziale-tempo.svg](grafici-coerenti/strappo-tangenziale-tempo.svg)

#### 7.5.2. Componente tangenziale dello strappo vettoriale

Poiché la tangente ruota durante il moto, la proiezione $j_\tau=\mathbf j\cdot\mathbf t$ contiene anche un termine dovuto alla curvatura:

$$j_\tau=\frac{da_\tau}{dt}-\frac{v^3}{\rho^2}.$$

##### 7.5.2.1. Brachistocrona

Per la brachistocrona risulta

$$\boxed{j_{\tau,c}(t)=-g\sqrt{\pi g}\sin\left(\frac{\sqrt{\pi g}}2\thinspace t\right)}.$$

Il dominio è quello della legge scalare; agli estremi si intendono i limiti dall'interno.

##### 7.5.2.2. Parabola

Per la parabola si ottiene

$$\boxed{j_{\tau,p}(t)=-\frac{(g\kappa)^{3/2}(1+\kappa^2)\sin\varphi(t)}{\left(1+\kappa^2\cos^2\varphi(t)\right)^3}}.$$

Il dominio è quello della legge scalare.

##### 7.5.2.3. Arco di circonferenza

Applicando $j_\tau=j_s-v^3/R^2$ e la legge dell'energia, ricaviamo

$$\boxed{j_{\tau,a}(t)=-\frac{g\thinspace v_a(t)}{R}\left[3\cos\beta(t)-2\cos\alpha\right]},\qquad 0\leq t\leq t_a.$$

##### 7.5.2.4. Valori minimi

I minimi si raggiungono nel punto più basso di ciascuna traiettoria:

- **Brachistocrona:** $j_{\tau,c,\min}=-g\sqrt{\pi g}\approx-54.46010\thinspace\mathrm{m/s^3}$.
- **Parabola:** $j_{\tau,p,\min}=-(g\kappa)^{3/2}(1+\kappa^2)\approx-156.90371\thinspace\mathrm{m/s^3}$.
- **Arco di circonferenza:** $j_{\tau,a,\min}=-(g v_{a,\max}/R)(3-2\cos\alpha)\approx-72.87660\thinspace\mathrm{m/s^3}$.

Il massimo comune è zero, raggiunto agli estremi. Il grafico seguente rappresenta la componente $j_\tau$; quello della sezione 7.5.1 rappresenta invece $j_s=da_\tau/dt$.

![strappo-vettoriale-tangenziale-tempo.svg](grafici-coerenti/strappo-vettoriale-tangenziale-tempo.svg)

#### 7.5.3. Componente normale dello strappo vettoriale

Lo strappo normale è la componente $j_n=\mathbf j\cdot\mathbf n$ dello strappo vettoriale lungo la normale principale. Derivando $\mathbf a=a_\tau\mathbf t+a_n\mathbf n$ e tenendo conto della rotazione dei versori si ottiene

$$j_n(t)=\frac{da_n}{dt}+\frac{v(t)a_\tau(t)}{\rho(t)}.$$

Si misura in $\mathrm{m/s^3}$ e può avere entrambi i segni, poiché è una componente orientata, non un modulo. Per tutte e tre le traiettorie è positiva nella discesa, nulla nel punto più basso e negativa nella risalita, ed è antisimmetrica rispetto a metà del rispettivo tempo di percorrenza. Per parabola e circonferenza è nulla anche agli estremi.

##### 7.5.3.1. Brachistocrona

Per la brachistocrona risulta

$$\boxed{j_{n,c}(t)=g\sqrt{\pi g}\cos\left(\frac{\sqrt{\pi g}}2\thinspace t\right)},\qquad
0\leq t\leq t_c=2\sqrt{\frac\pi g}.$$

##### 7.5.3.2. Parabola

Per la parabola, usando $\varphi(t)=T^{-1}(t)$ definita nella sezione 7.2.1, otteniamo

$$\boxed{j_{n,p}(t)=\frac{3g\kappa^2\sqrt{g\kappa}(1+\kappa^2)\sin\varphi(t)\cos\varphi(t)}{\left(1+\kappa^2\cos^2\varphi(t)\right)^3}},\qquad
0\leq t\leq t_p=T(\pi).$$

##### 7.5.3.3. Arco di circonferenza

La normale principale è $(-\sin\beta,\cos\beta)$. Poiché $\rho=R$, la relazione $j_n=da_n/dt+v a_\tau/R$ dà

$$\boxed{j_{n,a}(t)=-\frac{3g}{R}\thinspace v_a(t)\sin\beta(t)},\qquad 0\leq t\leq t_a.$$

##### 7.5.3.4. Valori massimi e minimi

Per ciascuna traiettoria il minimo è l'opposto del massimo. I massimi sono:

- **Brachistocrona:** $j_{n,c,\max}=g\sqrt{\pi g}\approx54.46010\thinspace\mathrm{m/s^3}$.
- **Parabola:** $j_{n,p,\max}\approx116.00289\thinspace\mathrm{m/s^3}$.
- **Arco di circonferenza:** $j_{n,a,\max}\approx50.22464\thinspace\mathrm{m/s^3}$.

Per la cicloide gli estremi sono limiti alle cuspidi: massimo in A e minimo in B. Per parabola e circonferenza i valori sono ottenuti numericamente dalle leggi precedenti e si raggiungono in punti interni, prima e dopo il punto più basso rispettivamente.

![strappo-normale-tempo.svg](grafici-coerenti/strappo-normale-tempo.svg)

#### 7.5.4. Derivata del modulo dell'accelerazione normale

In continuità con la distinzione della sezione 7.5, indichiamo separatamente $q_n=da_n/dt$. Questa grandezza non include il termine $va_\tau/\rho$ e quindi differisce dallo strappo normale vettoriale.

##### 7.5.4.1. Brachistocrona

Per la brachistocrona risulta

$$\boxed{q_{n,c}(t)=\frac{g\sqrt{\pi g}}2\cos\left(\frac{\sqrt{\pi g}}2\thinspace t\right)}.$$

Il dominio è quello della componente vettoriale, con derivate unilaterali agli estremi.

##### 7.5.4.2. Parabola

Per la parabola si ottiene

$$\boxed{q_{n,p}(t)=\frac{g\kappa^2\sqrt{g\kappa}\sin\varphi(t)\cos\varphi(t)\left[2+\kappa^2\left(3-\cos^2\varphi(t)\right)\right]}{\left(1+\kappa^2\cos^2\varphi(t)\right)^3}}.$$

Il dominio è quello della componente vettoriale, con derivate unilaterali agli estremi.

##### 7.5.4.3. Arco di circonferenza

La derivata del modulo dell'accelerazione normale è

$$\boxed{q_{n,a}(t)=-\frac{2g}{R}\thinspace v_a(t)\sin\beta(t)},\qquad 0\leq t\leq t_a.$$

È nulla agli estremi e nel punto più basso, positiva nella discesa e negativa nella risalita. Per la circonferenza vale $j_{n,a}=\tfrac32 q_{n,a}$: il fattore aggiuntivo deriva dalla rotazione dei versori.

##### 7.5.4.4. Valori massimi e minimi

Per ciascuna traiettoria il minimo è l'opposto del massimo. I massimi sono:

- **Brachistocrona:** $q_{n,c,\max}=g\sqrt{\pi g}/2\approx27.23005\thinspace\mathrm{m/s^3}$.
- **Parabola:** $q_{n,p,\max}\approx100.97064\thinspace\mathrm{m/s^3}$.
- **Arco di circonferenza:** $q_{n,a,\max}\approx33.48309\thinspace\mathrm{m/s^3}$.

Per la cicloide si intendono i limiti alle cuspidi. Per parabola e circonferenza gli estremi sono interni e i valori sono ottenuti numericamente dalle leggi precedenti.

![derivata-accelerazione-normale-tempo.svg](grafici-coerenti/derivata-accelerazione-normale-tempo.svg)
