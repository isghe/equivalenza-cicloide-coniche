## 7. Telemetria analitica nel tempo

Consideriamo l'esempio $A=(-1,0)$, $B=(1,0)$, con coordinate in metri, partenza da fermo e assenza di attrito. Indichiamo con $g>0$ l'accelerazione di gravità (nei grafici $g=9.81\,\mathrm{m/s^2}$). Le formule seguenti sono espresse in unità SI. Lo spazio $s(t)$ è la lunghezza d'arco percorsa da A, non la coordinata orizzontale $x(t)$; poniamo $t=0$ alla partenza e consideriamo il moto fino al primo arrivo in B.

Nel confronto includiamo anche l'arco inferiore di circonferenza del [README](README.md). L'indice $a$ identifica le sue grandezze; i parametri $\alpha$ e $R$ sono definiti dalla condizione di lunghezza comune $L=8/\pi$.

**Indice**

- [7.1. Spazio percorso nel tempo sulla brachistocrona](#71-spazio-percorso-nel-tempo-sulla-brachistocrona)
- [7.2. Spazio percorso nel tempo su parabola e circonferenza](#72-spazio-percorso-nel-tempo-su-parabola-e-circonferenza)
  - [7.2.1. Parabola](#721-parabola)
  - [7.2.2. Arco di circonferenza](#722-arco-di-circonferenza)
- [7.3. Velocità nel tempo](#73-velocità-nel-tempo)
  - [7.3.1. Brachistocrona e parabola](#731-brachistocrona-e-parabola)
  - [7.3.2. Arco di circonferenza](#732-arco-di-circonferenza)
- [7.4. Accelerazione nel tempo](#74-accelerazione-nel-tempo)
  - [7.4.1. Accelerazione tangenziale nel tempo](#741-accelerazione-tangenziale-nel-tempo)
    - [7.4.1.1. Brachistocrona e parabola](#7411-brachistocrona-e-parabola)
    - [7.4.1.2. Arco di circonferenza](#7412-arco-di-circonferenza)
  - [7.4.2. Accelerazione normale nel tempo](#742-accelerazione-normale-nel-tempo)
    - [7.4.2.1. Brachistocrona e parabola](#7421-brachistocrona-e-parabola)
    - [7.4.2.2. Arco di circonferenza](#7422-arco-di-circonferenza)
- [7.5. Strappo nel tempo](#75-strappo-nel-tempo)
  - [7.5.1. Strappo scalare nel tempo](#751-strappo-scalare-nel-tempo)
    - [7.5.1.1. Brachistocrona e parabola](#7511-brachistocrona-e-parabola)
    - [7.5.1.2. Arco di circonferenza](#7512-arco-di-circonferenza)
  - [7.5.2. Componente tangenziale dello strappo vettoriale](#752-componente-tangenziale-dello-strappo-vettoriale)
    - [7.5.2.1. Brachistocrona e parabola](#7521-brachistocrona-e-parabola)
    - [7.5.2.2. Arco di circonferenza](#7522-arco-di-circonferenza)
  - [7.5.3. Componente normale dello strappo vettoriale](#753-componente-normale-dello-strappo-vettoriale)
    - [7.5.3.1. Brachistocrona e parabola](#7531-brachistocrona-e-parabola)
    - [7.5.3.2. Arco di circonferenza](#7532-arco-di-circonferenza)
  - [7.5.4. Derivata del modulo dell'accelerazione normale](#754-derivata-del-modulo-dellaccelerazione-normale)
    - [7.5.4.1. Brachistocrona e parabola](#7541-brachistocrona-e-parabola)
    - [7.5.4.2. Arco di circonferenza](#7542-arco-di-circonferenza)

### 7.1. Spazio percorso nel tempo sulla brachistocrona

Il raggio della cicloide è $r=1/\pi$. Dalla conservazione dell'energia e dalla lunghezza d'arco elementare si ricava

$$v_c(\theta)=2\sqrt{gr}\sin\frac\theta2,\qquad
\frac{ds_c}{d\theta}=2r\sin\frac\theta2,\qquad
t=\sqrt{\frac rg}\,\theta.$$

Integrando da $\theta=0$ e sostituendo $\theta=\sqrt{\pi g}\,t$, otteniamo

$$\boxed{s_c(t)=\frac4\pi\left[1-\cos\left(\frac{\sqrt{\pi g}}2\,t\right)\right]},\qquad
0\leq t\leq t_c=2\sqrt{\frac\pi g}.$$

### 7.2. Spazio percorso nel tempo su parabola e circonferenza

#### 7.2.1. Parabola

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

#### 7.2.2. Arco di circonferenza

Usiamo il semiangolo $\alpha$ e il raggio $R$ definiti nel [README](README.md), con $\alpha/\sin\alpha=4/\pi$ e $R=1/\sin\alpha$. Il parametro angolare $\beta$ cresce da $-\alpha$ in A a $\alpha$ in B; la lunghezza percorsa è $s=R(\beta+\alpha)$.

Dalla conservazione dell'energia definiamo la funzione tempo

$$H(\beta)=\sqrt{\frac{R}{2g}}\int_{-\alpha}^{\beta}\frac{du}{\sqrt{\cos u-\cos\alpha}}.$$

Le singolarità agli estremi sono integrabili. La funzione $H$ è continua e strettamente crescente su $[-\alpha,\alpha]$, quindi ammette l'inversa $\beta(t)=H^{-1}(t)$. La terza legge dello spazio percorso è

$$\boxed{s_a(t)=R\left[\alpha+\beta(t)\right]},\qquad
0\leq t\leq t_a=H(\alpha).$$

La rappresentazione è esatta e usa l'inversa di un integrale ellittico. Per il calcolo numerico si può porre $\beta=-\alpha\cos\psi$, con $0\leq\psi\leq\pi$, eliminando le singolarità dell'integrando con i rispettivi limiti finiti.

Anche $s_a(0)=0$ e $s_a(t_a)=8/\pi$. Con $g=9.81\,\mathrm{m/s^2}$, i tempi totali sono circa $t_c=1.131801925\,\mathrm{s}$, $t_a=1.142180878\,\mathrm{s}$ e $t_p=1.172769223\,\mathrm{s}$: $t_c<t_a<t_p$.

![spazio-tempo.svg](grafici-coerenti\spazio-tempo.svg)

### 7.3. Velocità nel tempo

#### 7.3.1. Brachistocrona e parabola

La velocità scalare lungo ciascuna traiettoria è $v(t)=ds/dt$. Derivando le due leggi dello spazio percorso, per la brachistocrona otteniamo

$$\boxed{v_c(t)=2\sqrt{\frac g\pi}\sin\left(\frac{\sqrt{\pi g}}2\,t\right)},\qquad
0\leq t\leq t_c=2\sqrt{\frac\pi g}.$$

Per la parabola, usando $x(t)=-\cos\varphi(t)$ e $\varphi(t)=T^{-1}(t)$ definiti nella sezione 7.2.1, risulta

$$\boxed{v_p(t)=\sqrt{g\kappa}\sin\varphi(t)
=\sqrt{g\kappa}\sin\bigl(T^{-1}(t)\bigr)},\qquad
0\leq t\leq t_p=T(\pi).$$

Entrambe le velocità sono nulle alla partenza e all'arrivo. Per simmetria, raggiungono il massimo a metà del rispettivo tempo di percorrenza, nel punto più basso della traiettoria:

$$v_{c,\max}=v_c(t_c/2)=2\sqrt{\frac g\pi},\qquad
v_{p,\max}=v_p(t_p/2)=\sqrt{g\kappa}.$$

Con $g=9.81\,\mathrm{m/s^2}$, i valori massimi sono circa $3.53419\,\mathrm{m/s}$ per la brachistocrona e $3.73263\,\mathrm{m/s}$ per la parabola.

#### 7.3.2. Arco di circonferenza

Con $\beta(t)=H^{-1}(t)$, definita nella sezione 7.2.2, la conservazione dell'energia fornisce

$$\boxed{v_a(t)=\sqrt{2gR\left[\cos\beta(t)-\cos\alpha\right]}},\qquad 0\leq t\leq t_a.$$

La velocità è nulla agli estremi e massima a $t_a/2$, quando $\beta=0$:

$$v_{a,\max}=\sqrt{2gR(1-\cos\alpha)}\approx3.61391\,\mathrm{m/s}.$$

L'approssimazione numerica usa $g=9.81\,\mathrm{m/s^2}$. Anche per la circonferenza la velocità è simmetrica rispetto a metà del tempo di percorrenza.

![velocita-tempo.svg](grafici-coerenti\velocita-tempo.svg)

### 7.4. Accelerazione nel tempo



#### 7.4.1. Accelerazione tangenziale nel tempo

##### 7.4.1.1. Brachistocrona e parabola

Derivando la velocità scalare otteniamo l'accelerazione tangenziale $a_{\tau}(t)=dv/dt=d^2s/dt^2$, positiva quando la velocità aumenta e negativa quando diminuisce. L'accelerazione vettoriale totale comprende anche una componente normale, dovuta alla curvatura della traiettoria.

Per la brachistocrona risulta

$$\boxed{a_{\tau,c}(t)=g\cos\left(\frac{\sqrt{\pi g}}2\,t\right)},\qquad
0\leq t\leq t_c=2\sqrt{\frac\pi g}.$$

Per la parabola, dalla definizione di $T$ ricaviamo

$$\frac{d\varphi}{dt}=\frac{\sqrt{g\kappa}}{\sqrt{1+\kappa^2\cos^2\varphi(t)}}.$$

Derivando $v_p(t)=\sqrt{g\kappa}\sin\varphi(t)$, con $\varphi(t)=T^{-1}(t)$, otteniamo

$$\boxed{a_{\tau,p}(t)=\frac{g\kappa\cos\varphi(t)}{\sqrt{1+\kappa^2\cos^2\varphi(t)}}},\qquad
0\leq t\leq t_p=T(\pi).$$

Le accelerazioni tangenziali sono positive nella discesa, nulle nel punto più basso (rispettivamente a $t_c/2$ e $t_p/2$) e negative nella risalita. I valori agli estremi sono

$$a_{\tau,c}(0)=g,\qquad a_{\tau,c}(t_c)=-g,$$

$$a_{\tau,p}(0)=\frac{g\kappa}{\sqrt{1+\kappa^2}},\qquad
a_{\tau,p}(t_p)=-\frac{g\kappa}{\sqrt{1+\kappa^2}}.$$

Agli estremi si intendono le derivate unilaterali relative al tratto da A a B. Nel punto più basso l'accelerazione tangenziale è nulla, mentre la componente normale dell'accelerazione è diversa da zero.

##### 7.4.1.2. Arco di circonferenza

La tangente orientata da A a B è $(\cos\beta,\sin\beta)$ e $d\beta/dt=v_a/R$. La proiezione della gravità lungo la tangente dà

$$\boxed{a_{\tau,a}(t)=-g\sin\beta(t)},\qquad 0\leq t\leq t_a.$$

L'accelerazione tangenziale passa da $g\sin\alpha$ in A a $-g\sin\alpha$ in B, annullandosi nel punto più basso a $t_a/2$. Come per le altre traiettorie, è positiva nella discesa e negativa nella risalita.

![accelerazione-tempo.svg](grafici-coerenti/accelerazione-tempo.svg)

#### 7.4.2. Accelerazione normale nel tempo

##### 7.4.2.1. Brachistocrona e parabola

L'accelerazione normale è diretta verso il centro di curvatura della traiettoria. Il suo modulo è

$$a_n(t)=\frac{v(t)^2}{\rho(t)},$$

dove $\rho$ è il raggio di curvatura. Insieme all'accelerazione tangenziale determina l'accelerazione vettoriale totale: $\mathbf a=a_\tau\mathbf t+a_n\mathbf n$, con $\mathbf t$ versore tangente orientato da A a B e $\mathbf n$ versore normale principale.

Per la brachistocrona, il raggio di curvatura nei punti interni è $\rho_c(\theta)=4r\sin(\theta/2)$. Usando $r=1/\pi$ e $\theta(t)=\sqrt{\pi g}\,t$, si ottiene

$$\boxed{a_{n,c}(t)=g\sin\left(\frac{\sqrt{\pi g}}2\,t\right)},\qquad
0\leq t\leq t_c=2\sqrt{\frac\pi g}.$$

Alle cuspidi A e B il raggio di curvatura si annulla: i valori $a_{n,c}(0)=a_{n,c}(t_c)=0$ indicano i limiti dall'interno dell'arco.

Per la parabola $y=\kappa(x^2-1)/2$, il raggio di curvatura è

$$\rho_p(x)=\frac{(1+\kappa^2x^2)^{3/2}}{\kappa}.$$

Sostituendo $x(t)=-\cos\varphi(t)$ e $v_p(t)^2=g\kappa\sin^2\varphi(t)$, con $\varphi(t)=T^{-1}(t)$ definita nella sezione 7.2.1, risulta

$$\boxed{a_{n,p}(t)=\frac{g\kappa^2\sin^2\varphi(t)}{\left(1+\kappa^2\cos^2\varphi(t)\right)^{3/2}}},\qquad
0\leq t\leq t_p=T(\pi).$$

Entrambi i moduli sono non negativi, nulli agli estremi e massimi nel punto più basso, a metà del rispettivo tempo di percorrenza:

$$a_{n,c}(t_c/2)=g,\qquad a_{n,p}(t_p/2)=g\kappa^2.$$

Con $g=9.81\,\mathrm{m/s^2}$, i massimi sono $9.81\,\mathrm{m/s^2}$ per la brachistocrona e circa $19.78757\,\mathrm{m/s^2}$ per la parabola.

##### 7.4.2.2. Arco di circonferenza

Il raggio di curvatura è costante e uguale a $R$. Ne segue

$$\boxed{a_{n,a}(t)=\frac{v_a(t)^2}{R}=2g\left[\cos\beta(t)-\cos\alpha\right]},\qquad 0\leq t\leq t_a.$$

Il modulo è nullo agli estremi e raggiunge il massimo $2g(1-\cos\alpha)$ nel punto più basso, a $t_a/2$.

![accelerazione-normale-tempo.svg](grafici-coerenti/accelerazione-normale-tempo.svg)

### 7.5. Strappo nel tempo

#### 7.5.1. Strappo scalare nel tempo

##### 7.5.1.1. Brachistocrona e parabola

Proseguendo la telemetria scalare, definiamo lo strappo scalare lungo la traiettoria come la derivata temporale dell'accelerazione tangenziale:

$$j_s(t)=\frac{da_\tau}{dt}=\frac{d^3s}{dt^3}.$$

Questa grandezza si misura in $\mathrm{m/s^3}$. Su una traiettoria curva va distinta dalla componente tangenziale dello strappo vettoriale $\mathbf j=d\mathbf a/dt$, riportata sotto.

Derivando la formula della sezione 7.4.1, per la brachistocrona otteniamo

$$\boxed{j_{s,c}(t)=-\frac{g\sqrt{\pi g}}2\sin\left(\frac{\sqrt{\pi g}}2\,t\right)},\qquad
0\leq t\leq t_c=2\sqrt{\frac\pi g}.$$

Per la parabola, usando $\varphi(t)=T^{-1}(t)$ e la sua derivata già definita, risulta

$$\boxed{j_{s,p}(t)=-\frac{(g\kappa)^{3/2}\sin\varphi(t)}{\left(1+\kappa^2\cos^2\varphi(t)\right)^2}},\qquad
0\leq t\leq t_p=T(\pi).$$

Entrambe le funzioni sono negative nell'intervallo interno: l'accelerazione tangenziale diminuisce durante tutto il percorso. Sono nulle agli estremi (con derivate unilaterali) e raggiungono il minimo nel punto più basso:

$$j_{s,c}(t_c/2)=-\frac{g\sqrt{\pi g}}2,\qquad
j_{s,p}(t_p/2)=-(g\kappa)^{3/2}.$$

Con $g=9.81\,\mathrm{m/s^2}$, i minimi sono circa $-27.23005\,\mathrm{m/s^3}$ per la brachistocrona e $-52.00512\,\mathrm{m/s^3}$ per la parabola.

##### 7.5.1.2. Arco di circonferenza

Derivando $a_{\tau,a}=-g\sin\beta$ e usando $d\beta/dt=v_a/R$, otteniamo

$$\boxed{j_{s,a}(t)=-\frac{g}{R}\,v_a(t)\cos\beta(t)},\qquad 0\leq t\leq t_a.$$

Anche questa funzione è negativa durante il moto, nulla agli estremi e minima nel punto più basso, con valore $-g v_{a,\max}/R$.

![strappo-tangenziale-tempo.svg](grafici-coerenti/strappo-tangenziale-tempo.svg)

#### 7.5.2. Componente tangenziale dello strappo vettoriale

##### 7.5.2.1. Brachistocrona e parabola

Poiché la tangente ruota durante il moto, la proiezione $j_\tau=\mathbf j\cdot\mathbf t$ contiene anche un termine dovuto alla curvatura:

$$j_\tau=\frac{da_\tau}{dt}-\frac{v^3}{\rho^2}.$$

Per le due traiettorie si ottengono quindi le formule distinte

$$j_{\tau,c}(t)=-g\sqrt{\pi g}\sin\left(\frac{\sqrt{\pi g}}2\,t\right),$$

$$j_{\tau,p}(t)=-\frac{(g\kappa)^{3/2}(1+\kappa^2)\sin\varphi(t)}{\left(1+\kappa^2\cos^2\varphi(t)\right)^3}.$$

I domini temporali sono gli stessi delle rispettive leggi scalari; agli estremi della cicloide si intendono i limiti dall'interno. Il grafico precedente rappresenta $j_s=da_\tau/dt$.

Il grafico della componente tangenziale dello strappo vettoriale è invece:

##### 7.5.2.2. Arco di circonferenza

Applicando $j_\tau=j_s-v^3/R^2$ e la legge dell'energia, ricaviamo

$$\boxed{j_{\tau,a}(t)=-\frac{g\,v_a(t)}{R}\left[3\cos\beta(t)-2\cos\alpha\right]},\qquad 0\leq t\leq t_a.$$

La componente è negativa nell'intervallo interno, nulla agli estremi e minima nel punto più basso. Si distingue da $j_{s,a}$ per il contributo dovuto alla rotazione della tangente.

![strappo-vettoriale-tangenziale-tempo.svg](grafici-coerenti/strappo-vettoriale-tangenziale-tempo.svg)

#### 7.5.3. Componente normale dello strappo vettoriale

##### 7.5.3.1. Brachistocrona e parabola

Lo strappo normale è la componente $j_n=\mathbf j\cdot\mathbf n$ dello strappo vettoriale lungo la normale principale. Derivando $\mathbf a=a_\tau\mathbf t+a_n\mathbf n$ e tenendo conto della rotazione dei versori si ottiene

$$j_n(t)=\frac{da_n}{dt}+\frac{v(t)a_\tau(t)}{\rho(t)}.$$

Si misura in $\mathrm{m/s^3}$ e può avere entrambi i segni, poiché è una componente orientata, non un modulo. Per la brachistocrona risulta

$$\boxed{j_{n,c}(t)=g\sqrt{\pi g}\cos\left(\frac{\sqrt{\pi g}}2\,t\right)},\qquad
0\leq t\leq t_c=2\sqrt{\frac\pi g}.$$

Per la parabola, usando $\varphi(t)=T^{-1}(t)$ definita nella sezione 7.2.1, otteniamo

$$\boxed{j_{n,p}(t)=\frac{3g\kappa^2\sqrt{g\kappa}(1+\kappa^2)\sin\varphi(t)\cos\varphi(t)}{\left(1+\kappa^2\cos^2\varphi(t)\right)^3}},\qquad
0\leq t\leq t_p=T(\pi).$$

Entrambe le componenti sono positive durante la discesa, nulle nel punto più basso e negative durante la risalita. Sono antisimmetriche rispetto a metà del rispettivo tempo di percorrenza. Per la parabola lo strappo normale è nullo anche alla partenza e all'arrivo. Per la cicloide, alle cuspidi si intendono invece i limiti dall'interno:

$$j_{n,c}(0^+)=g\sqrt{\pi g},\qquad
j_{n,c}(t_c^-)=-g\sqrt{\pi g}.$$

Con $g=9.81\,\mathrm{m/s^2}$, tali limiti valgono circa $\pm54.46010\,\mathrm{m/s^3}$.

##### 7.5.3.2. Arco di circonferenza

La normale principale è $(-\sin\beta,\cos\beta)$. Poiché $\rho=R$, la relazione $j_n=da_n/dt+v a_\tau/R$ dà

$$\boxed{j_{n,a}(t)=-\frac{3g}{R}\,v_a(t)\sin\beta(t)},\qquad 0\leq t\leq t_a.$$

La componente è positiva nella discesa, negativa nella risalita e nulla alla partenza, nel punto più basso e all'arrivo. È antisimmetrica rispetto a $t_a/2$.

![strappo-normale-tempo.svg](grafici-coerenti/strappo-normale-tempo.svg)

#### 7.5.4. Derivata del modulo dell'accelerazione normale

##### 7.5.4.1. Brachistocrona e parabola

In continuità con la distinzione della sezione 7.5, indichiamo separatamente $q_n=da_n/dt$. Questa grandezza non include il termine $va_\tau/\rho$ e quindi differisce dallo strappo normale vettoriale:

$$q_{n,c}(t)=\frac{g\sqrt{\pi g}}2\cos\left(\frac{\sqrt{\pi g}}2\,t\right),$$

$$q_{n,p}(t)=\frac{g\kappa^2\sqrt{g\kappa}\sin\varphi(t)\cos\varphi(t)\left[2+\kappa^2\left(3-\cos^2\varphi(t)\right)\right]}{\left(1+\kappa^2\cos^2\varphi(t)\right)^3}.$$

I domini temporali sono gli stessi delle rispettive componenti vettoriali, con derivate unilaterali agli estremi.

##### 7.5.4.2. Arco di circonferenza

La derivata del modulo dell'accelerazione normale è

$$\boxed{q_{n,a}(t)=-\frac{2g}{R}\,v_a(t)\sin\beta(t)},\qquad 0\leq t\leq t_a.$$

È nulla agli estremi e nel punto più basso, positiva nella discesa e negativa nella risalita. Per la circonferenza vale $j_{n,a}=\tfrac32 q_{n,a}$: il fattore aggiuntivo deriva dalla rotazione dei versori.

![derivata-accelerazione-normale-tempo.svg](grafici-coerenti/derivata-accelerazione-normale-tempo.svg)
