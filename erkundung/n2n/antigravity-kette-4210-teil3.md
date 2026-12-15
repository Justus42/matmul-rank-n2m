Außerhalb der Stufen, ungeprüft, kein Status.

# Teil 3 — G15: Dualspalt und Sättigung

- **Lesestand:** `main`, Commit `127e4ea3b1c06f5a97aa0b94537d14dc80e5cc74`
- **Gelesene Abschnitte:** `erkundung/n2n/chatgpt-moonshot-4210.md` §§2–3 sowie §§4.1, 4.3

## Urteil

**trägt**

## Erste Lücke

keine.

## Präzisierungen

1. **Koszul-Wachstum (KW) und (AK).** Die Wohldefiniertheit und Surjektivität von $\Theta:L^3\to AP/P$ folgen aus $L=P/\mathcal B$ und $q_{x_i}\mathcal B\subset P$; die Identität $\Theta\circ H=0$ nutzt nur die Kommutativität der komponentenweisen Multiplikation und gilt unverändert in Charakteristik $2$. Mit $\dim\mathcal K=r-4m=2m+e$, $\dim P=m+l$, $\lambda=\dim(\mathcal K/P)=m+e-l$ und der Surjektivität von $A\otimes(\mathcal K/P)\to A\mathcal K/AP$ (bei $\dim A\le 4$, tatsächlich $=4$) ergibt sich $\dim A\mathcal K\le m+4l-h+4\lambda=5m+4e-h$.
2. **Nennerargument (N) und Sättigungsbilanz (SB)/(DS).** Da $F=k(z)$ über jedem Grundkörper unendlich ist und $q_{x_0}=1$ keine Nullkoordinate hat, ist $\{v\in X:q_v\text{ invertierbar}\}$ nichtleer Zariski-offen in $X=F^4$ und spannt $X$ auf. Für solches $v$ und $\zeta=\sum_i x_i\otimes y_i\in\mathcal L=\ker M$ liegt $c_v b(y_i)+q_v d_{y_i}$ nach (B4) in $\mathcal K$, sodass $w_\zeta=\sum_i(q_{x_i}/q_v)(c_v b(y_i)+q_v d_{y_i})=\sum_i q_{x_i}d_{y_i}\in(A\mathcal K)/q_v$ das Bild $\widehat W(w_\zeta)=-\zeta$ hat; zusammen mit $\mathcal K\subseteq(A\mathcal K)/q_v$ folgt $\ker(M\widehat W)\subseteq(A\mathcal K)/q_v$ und dual $q_v D^\vee\subseteq H^\vee$, also $D^\vee\subseteq AD^\vee\subseteq H^\vee$ und $\Delta=\dim H^\vee-\dim D^\vee\ge 0$. Die exakte Dimensionsbilanz $\Delta+\eta_1+\eta_2=3e+l-h=\upsilon$ liefert (SB) und $\Delta\le\upsilon$ (DS) ohne Charakteristikbeschränkung.
3. **Punktklassenlemma (§4.1).** Die Identifikation $R=\mathcal L^\perp\xrightarrow{\sim} H^\vee$, $\phi\mapsto h^\vee=\phi\widehat W$, ist wegen der Surjektivität von $M$ und $\widehat W$ ein Isomorphismus und erfüllt $\phi(x\otimes y)=\langle h^\vee,c_x b(y)\rangle$ sowie $h^\vee\perp\mathcal K$. Für eine bewegte Klasse $C$ sind die beiden Koeffizientenlinearformen $\alpha_{t,0},\alpha_{t,1}\in(k^4)^*$ linear unabhängig; $a_{t_2}=f(z)a_{t_1}$ mit $\deg f,\deg(zf)\le 1$ erzwingt $f\in k^\times$, sodass $c_x(t)=\alpha_{t,1}(x)/u_t$ auf $C$ unabhängig von $t$ ist und $\phi(x\otimes y)=\gamma_C(x)\langle h^\vee,b(y)\rangle=0$ ergibt (auch im Einpunktfall $|C|=1$). Für eine statische Klasse ist $p_C\in(k^4)^*$ konstant, sodass der Koeffizientenvergleich in $a_t(x)=u_t p_C(x)$ sofort $\dot a_t(x)=\dot a_t(x_0)p_C(x)$, also $c_x(t)=c_{x_0}(t)p_C(x)$ und $\phi=p_C\otimes\xi$ liefert — einschließlich Charakteristik $2$, da $\dot a_t=\alpha_{t,1}$ nur den $z$-Koeffizienten der linearen Form nimmt.
4. **Eigenraumzerlegung im stabilen Fall (§4.3).** Für den Beweis von (ZS) genügt bereits, dass die kommutierenden Diagonaloperatoren $\{M_{q_x}:x\in X\}$ über jedem Körper (auch Charakteristik $2$) simultan diagonalisierbar sind mit den Koordinatenräumen $F^C$ der Punktklassen als gemeinsamen Eigenräumen; jeder $A$-stabile Unterraum $S_w\subseteq H^\vee_w$ zerfällt daher als $S_w=\bigoplus_C(S_w\cap F^C)$, und nach §4.1 tragen nur statische Klassen bei. Da die Punktklassenzerlegung und die Statizität unter $z\mapsto w$ invariant sind und wegen der Konstanz von $W$ die Identität $\widehat W_z=\widehat W_w\operatorname{diag}(u(z)/u(w))$ gilt, folgt $\phi_w(\zeta)=\langle h_w,\operatorname{diag}(u(z)/u(w))C_z\zeta\rangle=0$ für $\zeta\in\ker M_z$ aus disjunkten Trägern; Dimensionsvergleich in $R_w$ gibt $\operatorname{rk}(M_w|_{\ker M_z})\le\dim H^\vee_w-\dim S_w$.
5. **Konsequenzen bei $\upsilon=0$ (§4.3, Schlussabsätze).** Die $k$-Rationalität von $\mathcal L_z$ (und damit von $D$ und $\mu_D$) folgt streng aus der Eindeutigkeit der reduzierten Zeilenstufenform und $k(z)\cap k(w)=k$ in $k(z,w)$. Bei der Divisibilitätsbemerkung $b_t(z)(y)=\gamma_t(y)u_t(z)$ für konstantes $y\in D$ und bewegtes $t$ ist eine Neuwahl von $x_0$ auf $\deg_z u_t=1$ nicht einmal nötig: Auch im Fall $\deg_z u_t=0$ erzwingt die Wahl eines $x\in k^4$ mit $\deg_z a_t(z)(x)=1$ aus $\deg_z(a_t(z)(x)b_t(z)(y)/u_t)\le 1$ direkt $\deg_z b_t(z)(y)=0$, also $b_t(z)(y)\in k\cdot u_t$.
