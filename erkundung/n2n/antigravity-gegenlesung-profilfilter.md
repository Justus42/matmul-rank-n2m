Außerhalb der Stufen, ungeprüft, kein Status.

# Antigravity-Gegenlesung des Profilfilters für ⟨4,2,10⟩, Länge 62

## 0. Lesestand und Urteilsübersicht

- **Lesestand:** `main` an Commit `ebc281efa9863015f10d32df10941c7522a48815` (kurz `ebc281e`, Merge #1252).
- **Gelesene Dateien (streng nach Auftrag):**
  - `erkundung/n2n/auftrag-antigravity-gegenlesung-profilfilter.md`
  - `erkundung/n2n/chatgpt-moonshot-4210.md` (§5 sowie dort referenzierte Bezüge)
  - `erkundung/n2n/chatgpt-laenge-6m2-m10.md` (§§1–3)
  - `erkundung/n2n/opus-gegenlesung-4210-schlupf-zwei.md` (§7.2 samt Anhang-Skripten `frei2.py`/`grund.py`)
  - Keine weiteren Repo-Dateien wurden gelesen und keine anderen Dateien geändert.

### Urteile je Bedingung (in Prüfungsreihenfolge)

| Bedingung | Urteil | Gilt über jedem Körper? | Kurzbegründung |
|---|---|---|---|
| **2.** $h \le \min(3k, 4k - 10)$ | **trägt** | **Ja** (einschl. $\operatorname{char} 2, 3$ und endlicher/imperfekter Körper) | $h \le 3k$ aus $H:U^3\to Q^3$ (§2 Z. 76); $d=0$ vollständig in §3 (Z. 86–152) bewiesen; die zwei im Text nur zitierten Hilfseingänge `(HK)` und `(QS)` folgen elementar aus `(B4)`/`(SN)` (§§1–2) über jedem Körper. |
| **1.** $k \ge 5$ (mit $k = 10 - s$) | **Herkunft nicht gefunden** | **Im Lesebereich nicht prüfbar** | Verweisstelle gefunden (`chatgpt-laenge-6m2-m10.md` §2 Z. 62: `übernommen (Quelle: Beweisfassung §§3.1–3.5; Moonshot §2)`), aber die Herleitung der Mehrkernschranke ($s \ge 2 \Rightarrow p_* \ge 5, s \le 5$) fehlt im Lesebereich. Aus dem Gelesenen allein folgt nur $k \ge 4$ und für $k = 4$ zwingend $\rho = 2$. |
| **3.** $2(l - \rho) \le 3t + k - p$ | **Herkunft nicht gefunden** | **Relationsraumschritt und $s \in \{0,1,2\}$: Ja; $s \ge 3$: nicht prüfbar** | Der Relationsraumbeweis $2(l-\rho) \le 3t + k - p_*$ (§2 Z. 64–68) sowie $p_* \ge p$ für $s \in \{0,1,2\}$ tragen vollständig über jedem Körper. Für $s \ge 3$ hängt $p = 5$ jedoch an derselben nicht gelesenen Mehrkernschranke (§2 Z. 62); alle 6 Zusatzprofile in Opus §7.2, die an Bedingung 3 scheitern, haben $s \in \{3,4,5\}$ und erfordern exakt $p_* \ge 5$. |

---

## 1. Bedingung 2: $h \le \min(3k, 4k - 10)$

**Urteil: trägt.**

### 1.1 Herkunft (Datei und Stelle)

- `erkundung/n2n/chatgpt-moonshot-4210.md` §5, Z. 168 („Reproduktion des ganzzahligen Filters aus der Vorarbeit §2, mit $h \le 4k_U - 10$ für $D_0 = 0$“) und Z. 181 (`for h in range(2*rho+delta, min(l+6, 3*k, 4*k-10)+1):`), mit Verweis auf „Vorarbeit §3“ in §2 Z. 45.
- `erkundung/n2n/chatgpt-laenge-6m2-m10.md`:
  - **Teil A ($h \le 3k$):** §2, Z. 76 („Dazu $h \le 3k$ aus der Faktorisierung von $H$ durch $U^3$“).
  - **Teil B ($h \le 4k - 10 = 3k - s$):** Kombination aus
    1. Ungleichung **`(HK)`** $s - d \le 3k - h$ in §2, Z. 72 (angewandt in §3.3, Z. 152), und
    2. dem vollständigen Beweis von **$d = 0$** ($D_0 = 0$) in **§3** (§3.1 Z. 90–108, §3.2 Z. 112–134, §3.3 Z. 138–152).
- `erkundung/n2n/opus-gegenlesung-4210-schlupf-zwei.md` §7.2, Z. 181: schließt 14 der 28 filterfreien Schlupf-2-Zusatzprofile als erste scheiternde Bedingung aus (`'h<=min(3k,4k-10)': 14`).

### 1.2 Prüfung der Herleitung

#### Teil A: $h \le 3k$
In §1 Z. 35–38 ist $H: U^3 \to Q^3$ eine lineare Abbildung auf $U^3$ mit $\dim U = k = 10 - s$. Folglich gilt $h = \operatorname{rk} H \le \dim U^3 = 3k$. Vollständig und ohne Zusatzannahmen.

#### Teil B(i): `(HK)` ($s - d \le 3k - h$)
In `chatgpt-laenge-6m2-m10.md` §2 Z. 72 wird `(HK)` ohne Beweis zitiert. Sie folgt aber unmittelbar aus den in §§1–2 definierten Abbildungen:
Für $y \in D$ definiere $\Psi(y) := (G_3(y), -G_2(y), G_1(y)) \in U^3$. Wegen $f_i G_j = f_j G_i$ (§2 Z. 62; direkt aus $q_{x_i} q_{x_j} b(y) = q_{x_j} q_{x_i} b(y)$) gilt
$$H(\Psi(y)) = (f_2 G_3(y) - f_3 G_2(y),\ -f_1 G_3(y) + f_3 G_1(y),\ f_1 G_2(y) - f_2 G_1(y)) = 0,$$
also $\operatorname{im}\Psi \subseteq \ker H$. Der Kern von $\Psi$ ist $\bigcap_{i=1}^3 \ker G_i = D_0$ (Dimension $d$). Rang-Nullität liefert $s - d = \dim\operatorname{im}\Psi \le \dim\ker H = 3k - h$, also $h \le 3k - s + d = 4k - 10 + d$.

*(Präzisierung: Die in §2 Z. 72 ebenfalls zitierte Schranke `(Qshort)` ($d > 0 \Rightarrow d \le 1$) wird für $h \le 4k - 10$ gar nicht benötigt, da §3 direkt $d = 0$ beweist und $D_0 = F x_0^2$, also $d = 1$, schon aus §3.1 Z. 108 folgt.)*

#### Teil B(ii): Ausschluss von $d > 0$ (§3)

1. **Normalform, `(SN)`, `(B4)` und Nullterme (§1 Z. 27–33):**
   Nach gegebenenfalls rein transzendenter Erweiterung $k/K$ ist $k$ unendlich, sodass ein konstantes $x_0 \in k^4$ existiert mit $u_t = a_t(x_0) \in k[z]\setminus\{0\}$ für alle $t$. Die gemischten Brent-Identitäten `(B4)` gelten charakteristikfrei.
   - Auch `(SN)` ($a(x)b(y) = 0 \Rightarrow x = 0 \lor y = 0$ über $F = k(z)$) folgt direkt aus `(B4)` über jedem Körper: Auf $I_a = \{t : a_t(x) = 0\}$ ergibt Ableiten $\dot a_t(x) = -a_t(x')$, außerhalb $I_a$ ist $b_t(y) = 0$, also überall $\dot a(x)b(y) = -a(x')b(y)$; Anwendung von $W$ gibt $x \otimes y = -W(a(x')b(y)) = 0$.
   - Zum Ausschluss von Nulltermen (§1 Z. 27, benutzt in §3.1 Z. 92 für $b_t \not\equiv 0$): Er folgt einerseits aus $R_K(\langle 4,2,10\rangle) \ge 62$ (Moonshot §1 Z. 31, `N4Large.lean`, über jedem Körper $K$). Im Zweig $d > 0$ ist diese Untergrenze nicht einmal nötig: Streicht man alle Koordinaten mit $a_t \equiv 0$ oder $b_t \equiv 0$, so bleibt eine Zerlegung der Länge $r' \le 62$; wäre $r' \le 61$, lieferte dieselbe Rechnung in §§3.1–3.2 entweder $\dim\mathcal K = r' - 40 < 20 = \dim P_3$ (für $r' \le 59$) oder $\dim A\mathcal K \le 35 + 4(r' - 60)$ und damit $\dim D^\vee \ge r' - (35 + 4(r' - 60)) = 205 - 3r' \ge 22 > 20 = \dim H^\vee$ (für $r' \in \{60, 61\}$), Widerspruch zu $D^\vee \subseteq H^\vee$.

2. **Brücke $d > 0 \implies$ `(V)` und kubische Injektivität (§3.1 Z. 90–108):**
   - **Extern zitierter Eingang `(QS)` (§3.1 Z. 92):** Der Text zitiert ohne Beweis aus `Beweisfassung §3.2`, dass $S_2 = \operatorname{Sym}^2 X \to F^{62}$, $x x' \mapsto b(y) q_x q_{x'}$, für $0 \ne y \in D_0$ injektiv ist. Diese Aussage lässt sich jedoch direkt aus `(B4)` und `(SN)` über jedem Körper (für jedes $0 \ne y \in D$) beweisen:
     Sei $Q = \sum_{1 \le i \le j \le 4} c_{ij} e_i e_j \in S_2$ (in konstanter Basis $e_1,\dots,e_4$ von $X$) mit $b(y)\sum_{i\le j} c_{ij} q_{e_i} q_{e_j} = 0$. Auf $S = \operatorname{supp}(b(y))$ gilt $\sum_{i\le j} c_{ij} a_t(e_i) a_t(e_j) = 0$. Ableiten nach $z$ liefert auf $S$
     $$0 = \sum_{i\le j} c'_{ij} a_t(e_i) a_t(e_j) + \sum_{i\le j} c_{ij}\bigl(\dot a_t(e_i) a_t(e_j) + a_t(e_i) \dot a_t(e_j)\bigr).$$
     Multiplikation mit $b_t(y)/u_t$ gilt dann für alle $t$ (auf $S^c$ ist $b_t(y) = 0$); mit $y_j = E_y(e_j) \in Y$ gilt $a_t(e_j)b_t(y)/u_t = b_t(y_j)$. Anwendung von $W$ eliminiert den ersten Term (wegen $W(a(e_i)b(y_j)) = 0$) und ergibt
     $$0 = \sum_{i < j} c_{ij}(e_i \otimes y_j + e_j \otimes y_i) + \sum_{i=1}^4 2 c_{ii}(e_i \otimes y_i).$$
     Da $E_y$ nach `(SN)` injektiv ist, sind alle $e_i \otimes y_j$ linear unabhängig. Somit $c_{ij} = 0$ für alle $i < j$ (in jeder Charakteristik) und bei $\operatorname{char} K \ne 2$ auch $c_{ii} = 0$. In $\operatorname{char} K = 2$ bleibt $Q = \sum_i c_{ii} e_i^2$ mit $\sum_i c_{ii} a_t(e_i)^2 = 0$ für alle $t \in S$. Nach `(SN)` spannen $\{a_t : t \in S\}$ ganz $X^*$ (sonst gäbe es $0 \ne x \in X$ mit $a_t(x) = 0$ auf $S$, also $a(x)b(y) = 0$). Schreibt man $e_k^* = \sum_{t\in S} \lambda_t a_t$ ($\lambda_t \in F$) und quadriert in $\operatorname{char} 2$, so folgt $c_{kk} = \sum_{t\in S} \lambda_t^2 \sum_i c_{ii} a_t(e_i)^2 = 0$ (ohne Perfektheit).
   - Aus $y \in D_0$ folgt $\mathcal A^2 b(y) \subseteq \mathcal B$; wegen `(QS)` und $\dim S_2 = 10 = \dim \mathcal B$ ist $S_2 \to \mathcal B$ ein Isomorphismus, also $v_t = b_t(y) \ne 0$ für alle $t$ (da kein $b_t \equiv 0$). Damit folgen $J_z$, `(V)` und die Identitäten `(N)` (Z. 94–100) lückenlos.
   - **Kubische Injektivität $\operatorname{ev}_3: S_3 \to F^{62}$ (Z. 98–106):** Ableiten von $\operatorname{ev}_3(C) = 0$ in konstanter Basis gibt Koeffizientenableitung $\operatorname{ev}_3(C') \in \ker\mathcal W$, den wegfallenden Term $-3c_{x_0}\operatorname{ev}_3(C) = 0$ sowie nach Anwendung von $\mathcal W$ exakt $\sum_i e_i \otimes \partial_{e_i} C = 0$ (auch für Monome $e_i^2 e_k$ und $e_i^3$ in jeder Charakteristik). Bei $\operatorname{char} K \ne 3$ hat jedes Monom vom Grad 3 mindestens einen durch $\operatorname{char} K$ nicht teilbaren Exponenten (auch bei $\operatorname{char} K = 2$, da 3 ungerade ist), also $C = 0$. Bei $\operatorname{char} K = 3$ bleibt $C = \sum_i c_i e_i^3$; da die $q(t)$ wegen Injektivität von $a$ ganz $X^*$ spannen, gibt $e_k^* = \sum_t \lambda_t q(t)$ durch Kubieren $c_k = \sum_t \lambda_t^3 C(q(t)) = 0$ (ohne Perfektheit).
   - Z. 108 schließt korrekt, dass $d > 0$ nur im Profil $(6,10,15,0,4)$ möglich ist (und zeigt nebenbei $D = x_0 X$, also $D_0 = F x_0^2$, $d = 1$).

3. **Dualisierung, Punktklassen, Ausnahmefaser und $\operatorname{rk} R_T \le 2$ (§3.2 Z. 112–134):**
   - $\dim A\mathcal K \le \dim S_4 + 4\dim(\mathcal K/P_3) = 35 + 8 = 43$, daher $\dim D^\vee \ge 19$ und $\dim H^\vee = 20$. Das Nennerargument aus `(N)` (Z. 114–120) gibt $D^\vee \subseteq AD^\vee \subseteq H^\vee$ und $\dim H^\vee - \dim D^\vee \le 1$ (`(A1)`), da $F = k(z)$ unendlich ist und Richtungen mit überall invertierbarem $q_x$ ganz $X$ spannen.
   - **Einzelklassenfunktionale (Z. 122):** Für $h = \phi M\mathcal W \in H^\vee$ mit Träger in einer Punktklasse $C$ gilt $\sum_{t\in C} h_t = \langle h, 1 \rangle = 0$ (da $1 = \operatorname{ev}_3(x_0^3) \in P_3 \subseteq \mathcal K$). Für konstantes $x$ ist $c_x = q'_x + c_{x_0} q_x$, sodass $\phi(xf) = (\sum_{t\in C} h_t c_{x_0}(t))\,p_C(x) f(p_C)$. Wäre $C$ projektiv bewegt, wären alle zugehörigen linearen Zeilen $a_t(z)$ *konstante* Vielfache voneinander (weil $\lambda(z)$ und $z\lambda(z)$ beide Polynome vom Grad $\le 1$ sein müssen), also $c_{x_0} = \dot u / u$ klassenkonstant und $\sum_{t\in C} h_t c_{x_0}(t) = 0$, Widerspruch zu $\phi \ne 0$. Dieser Schluss nutzt **nicht** „$f' = 0 \Rightarrow \text{konstant}$“ und gilt in jeder Charakteristik.
   - **Stabiler Fall und Ausnahmefaser (Z. 124–128):** Im stabilen Fall liefert Interpolation mit generischem Diagonaloperator über unendlichem $F$ mindestens 19 unabhängige statische kubische Auswertungen; eine auf ihnen verschwindende Nichtnullquadrik $f$ würde die 4-dimensionale Familie $Xf \subset S_3$ annullieren ($20 - 4 = 16 < 19$). Im nichtstabilen Fall gilt $H^\vee = AD^\vee = D^\vee \oplus Fe$; Kommutativität liefert $\ell_b(d)[ae] = \ell_a(d)[be] \bmod H^\vee$, also eine Hyperebene $B = \{b \in A : \ell_b = 0\}$ mit $1 \in B$, die $D^\vee$ und $H^\vee$ stabilisiert. Genau eine $B$-Faser $I_*$ wächst; ihre Punkte liegen in einer Ebene $V_* \subset X^*$ ($\dim V_* = 2$, definiert durch zwei unabhängige Linearformen $x_i - \beta_i x_0$). Für $0 \ne l_0 \in V_*^\perp$ folgt auf $I_*$ durch Ableiten von $a_t(l_0) = 0$ genau $c_{l_0} = -q_{l_0'}$, also $\phi(l_0 f) = 0$ für auf $I_*$ getragene $h \in H^\vee$. Verschwindet $f \in S_2$ auf allen statischen Klassen außerhalb $I_*$, so verschwindet ganz $S_3^*$ auf $l_0 f$, also $f = 0$. Die statischen quadratischen Auswertungen spannen $S_2^*$ (über $k$).
   - **Rechte Statik und Eigenvektoren von $T = J_w^{-1} J_z$ (Z. 130):** Man fixiert das gewählte $0 \ne y(z) \in D_0(z)$ und setzt $y(w) := \sigma(y(z))$ unter der Körperumbenennung $\sigma: k(z) \xrightarrow{\sim} k(w)$, $z \mapsto w$, woraus $J_w = \sigma(J_z)$ und $\mathcal W_w = \sigma(\mathcal W_z)$ folgen. Auf jeder statischen linken Klasse $C$ mit nichtnull Einzelklassenfunktional erzwingt `(V)` die Projektivgleichheit $b_{t_1}(z) = (v_{t_1}/v_{t_2}) b_{t_2}(z)$ der ursprünglichen rechten Zeilen. Wären diese projektiv bewegt, wäre $v_{t_1}/v_{t_2} \in k^\times$ konstant, also $\dot b_{t_1}/v_{t_1} = \dot b_{t_2}/v_{t_2}$, somit $d_f$ klassenkonstant und $-\phi(xf) = \langle h, q_x d_f \rangle = 0$ (wegen $\sum h_t = 0$), Widerspruch. Daher sind die rechten Zeilen statisch, $b_t(z) \sim b_t(w)$, und $\epsilon_{p_t}$ ist linker Eigenvektor von $T$.
   - **Schranke $\operatorname{rk} R_T \le 2$ (Z. 132–134):** Im stabilen Fall annullieren $\ge 19$ unabhängige statische kubische Auswertungen $\operatorname{im} R_T$, also $\operatorname{rk} R_T \le 1$. Im Ausnahmefall gilt wegen Konstanz von $W$ genau $Z = M(1 \otimes T)\mathcal W_z = M\mathcal W_w D_w^{-1} D_z$. Unter $\sigma$ bleiben alle Indexmengen der Punktklassen und die Ausnahmefaser $I_*$ unverändert; außerhalb $I_*$ tragen nur statische Klassen zu $H^\vee(w)$ bei, jede solche Klassenrestriktion liegt in $H^\vee(w)$, annulliert $\mathcal K_w = D_w^{-1}\ker W$, sodass die entsprechende Restriktion von $Z$ den Raum $\mathcal K_z \supseteq P_3(z)$ annulliert; per Subtraktion gilt dies auch für $Z|_{I_*}$. Für $\zeta = \sum_i e_i \otimes f_i \in L_3$ fallen alle Klassen außerhalb $I_*$ weg ($1 \in P_3$), und auf $I_*$ stimmt $c_x$ auf $V_*^\perp$ mit $q_{g(x)}$ überein ($g(l) = -l'$ auf einer Basis von $V_*^\perp$, linear auf $X$ fortgesetzt). Nach Abzug von $q_{g(x)} \in P_3$ faktorisiert $R_T$ über $\ker(\bar X \otimes \operatorname{Sym}^2\bar X \to \operatorname{Sym}^3\bar X)$ mit $\bar X = X/V_*^\perp$ (Dimension 2); dieser Kern hat in jeder Charakteristik Dimension $2\cdot 3 - 4 = 2$.

4. **Polynomlemma und Schlusswiderspruch (§3.3 Z. 138–152):**
   - **Lemma (Z. 138):** Über dem unendlichen Körper $E = k(z,w)$ erzeugen $x_i \otimes x_j y - x_j \otimes x_i y$ den Kern $L_3$ in jeder Charakteristik. Die Dreierrelation $x_i D_{jk} - x_j D_{ik} + x_k D_{ij} = 0$ schließt $\operatorname{rk} R_T = 1$ aus und erzwingt bei $\operatorname{rk} R_T = 2$ teilerfremde Linearformen $L_1, L_2$ mit $L_1 C_1 + L_2 C_2 = 0$, also einen gemeinsamen quadratischen Faktor $Q_2$. Da $E[x_1,\dots,x_4]$ und $E[3\text{ Var.}]$ faktoriell sind, sind $x_0'$ (teilerfremd zu $Q_2$) modulo $Q_2$ und $\bar x_1'$ (teilerfremd zu $\bar Q_2 = Q_2 \bmod x_0'$) modulo $\bar Q_2$ Nichtnullteiler — auch wenn $Q_2$ reduzibel oder ein Quadrat $L^2$ ist. Reduktion, Kürzen und Symmetrie ergeben $T = s_0 \operatorname{id} + Q_2 \otimes \lambda$ (bei $\operatorname{rk} R_T = 0$ analog ohne Modulus $T = s_0 \operatorname{id}$). Keine Division durch 2.
   - **Projektion und gemeinsamer Punkt $b$ (Z. 140–144):** In der $k$-Basis statischer quadratischer Auswertungen ist $T^* - s_0 \operatorname{id}$ diagonal von Rang $\le 1$, weicht also an höchstens einem Basisvektor $\epsilon_b$ ($b \in X^*_k$) ab; wegen Invertierbarkeit von $T$ ist $s_0 \ne 0$. Mit $\pi$ modulo $E\epsilon_b$ folgt $\pi(b_t(z)J_z) = s_0 \pi(b_t(z)J_w)$. Bewegt sich eine linke Zeile $a_t(z) = A_t + z C_t$ auf einer Geraden ohne $b$, so sind $A_t, C_t, b$ über $k$ linear unabhängig; die Auswertung auf $e_1^2, e_1 e_2, e_2^2$ einer dualen Basis bleibt unter $\pi$ unberührt und liefert die Koordinaten $(1, z, z^2)$ (charakteristikfrei, ohne Faktor 2), die kein rationales Vielfaches einer in $z$ linearen Zeile über $k(w)$ sein können. Also liegt $b$ auf jeder bewegten linken Geraden.
   - **Widerspruch (Z. 146–150):** Für jede bewegte Zeile sind $a_t(z) = A_t + z C_t$ und das konstante $b$ über $k(z)$ linear unabhängig, also liegt $\dot a_t = C_t$ in ihrem Spann: $c_x(t) = \alpha_t q_x(t) + \beta_t b(x)$ (bei statischer Zeile mit $\beta_t = 0$). Auf $L_3$ folgt $\zeta = \mathcal W(\beta\,b_{\sum_i b(x_i) f_i})$, sodass die Einbettung $L_3 \hookrightarrow X \otimes S_2$ (Dimension 20) über $S_2$ (Dimension 10) faktorisiert — Widerspruch. Damit ist $d = 0$, und `(HK)` liefert $h \le 3k - s = 4k - 10$.

### 1.3 Gültigkeit über jedem Körper

**Ja.** Kein Schritt der gesamten Kette verlangt $\operatorname{char} K \ne 2$, $\operatorname{char} K \ne 3$, Perfektheit oder algebraische Abgeschlossenheit von $k$. Eine rein transzendente Erweiterung $k/K$ genügt, um ein konstantes $x_0$ mit überall invertierbarem $u = a(x_0)$ zu wählen; alle auftretenden Dimensionen ($s, k, h, d$) sind unter Körpererweiterung invariant.

---

## 2. Bedingung 1: $k \ge 5$ (mit $k = 10 - s$)

**Urteil: Herkunft nicht gefunden.**

### 2.1 Herkunft (Datei und Stelle)

- `erkundung/n2n/chatgpt-moonshot-4210.md` §5, Z. 168 („Reproduktion des ganzzahligen Filters aus der Vorarbeit §2“) und Z. 175 (`for k in range(5,11):`).
- `erkundung/n2n/chatgpt-laenge-6m2-m10.md` §2, Z. 62 und Z. 78:
  > **übernommen (Quelle: Beweisfassung §§3.1–3.5; Moonshot §2).** Die Rückkehr $E_y$ für $y \in D$ erfüllt $b(E_y x) = q_x b(y)$. Setze $G_i(y) = E_y x_i \bmod D$, $U_* = \sum_i G_i(D)$, $p_* = \dim U_*$. Die Kopplung ist $f_i G_j = f_j G_i$. Die Mehrkernschranke ergibt bei $s \ge 2$ $p_* \ge 5$ und $s \le 5$. Bei $s = 1$ ist $p_* = 3$ (Injektivität von $E_y$); bei $s = 0$ ist $p_* = 0$. Somit stets $5 \le k \le 10$.
- `erkundung/n2n/opus-gegenlesung-4210-schlupf-zwei.md` §7.2, Z. 181: weist 5 der 28 Zusatzprofile als erstes an `'k=10-s outside 5..10'` ab.

### 2.2 Prüfung der Herleitung

- Die **Verweisstelle** ist eindeutig identifiziert (`Beweisfassung §§3.1–3.5; Moonshot §2`), aber die **eigentliche Herleitung** der Mehrkernschranke ($s \ge 2 \Rightarrow p_* \ge 5$ und $s \le 5$) steht **nicht** in den vorgegebenen Dateien (`chatgpt-moonshot-4210.md` §5, `chatgpt-laenge-6m2-m10.md` §§1–3, `opus-gegenlesung-4210-schlupf-zwei.md` §7.2). Sie kann daher im vorgegebenen Lesebereich nicht geprüft werden.
- **Abgrenzung dessen, was allein aus den gelesenen Dateien folgt:**
  - Aus der oben geprüften Bedingung 2 ($h \le 4k - 10$) zusammen mit $h \ge 2\rho + \delta$ (§2 Z. 48) und $j = k - \rho \le 2\delta$ (§2 Z. 56) folgt immerhin $k \ge 4$:
    - $k \le 2$ widerspricht $0 \le h \le 4k - 10 \le -2$;
    - $k = 3$ gibt $h \le 2$, während $\rho \ge 2 \Rightarrow h \ge 4$, $\rho = 1 \Rightarrow j = 2 \Rightarrow \delta \ge 1 \Rightarrow h \ge 3$ und $\rho = 0 \Rightarrow k = 0$;
    - bei $k = 4$ ($s = 6$) fallen $\rho \in \{3, 4\}$ wegen $h \ge 7 > 6 = 4k - 10$ sowie $\rho = 1$ wegen $\dim\ker F_i \ge 9 \Rightarrow s = \dim\bigcap_i \ker F_i \ge 7 \Rightarrow k \le 3$.
  - **Offen aus dem Gelesenen bleibt der Fall $k = 4, s = 6, \rho = 2$** (da auch $3 \le \rho$ in `chatgpt-laenge-6m2-m10.md` §2 Z. 46 nicht bewiesen, sondern nur hingeschrieben wird).
  - *(Hinweis zu Opus §7.2: Die 5 in `grund.py` unter `'k=10-s outside 5..10'` gezählten Schlupf-2-Tupel `(4, l, l+4, 0, 6)` für $l \in \{4,\dots,8\}$ haben sämtlich $\rho = 4, k = 4, h \ge 8 > 6 = 4k - 10$ und fallen bereits an Bedingung 2; sie erscheinen dort nur wegen der Prüfungsreihenfolge `k` vor `h` in `grund.py` Z. 306–311.)*

### 2.3 Gültigkeit über jedem Körper

**Im vorgegebenen Lesebereich nicht prüfbar**, da der Beweis der Mehrkernschranke (`Beweisfassung §§3.1–3.5`, `Moonshot §2`) nicht gelesen wurde und daher nicht festgestellt werden kann, ob er Charakteristik- oder Körperannahmen verwendet. (Der oben abgeleitete Teilschluss $k \ge 4$ sowie der Ausschluss von $k = 4, \rho \ne 2$ gelten über jedem Körper.)

---

## 3. Bedingung 3: $2(l - \rho) \le 3t + k - p$

**Urteil: Herkunft nicht gefunden** *(für den in $p = 5$ bei $s \ge 3$ eingehenden Beweis der Mehrkernschranke; der Relationsraumbeweis $2(l - \rho) \le 3t + k - p_*$ sowie die Fälle $s \in \{0, 1, 2\}$ tragen vollständig über jedem Körper).*

### 3.1 Herkunft (Datei und Stelle)

- `erkundung/n2n/chatgpt-moonshot-4210.md` §5, Z. 168, Z. 176 (`p=5 if s>=2 else 3 if s==1 else 0`) und Z. 184 (`and 2*q<=3*t+k-p` mit `q = l - rho`).
- `erkundung/n2n/chatgpt-laenge-6m2-m10.md` §2, Z. 62–68:
  - **Relationsraumschritt:** Z. 64–68 (`(C+)`, „Moonshot-Lemma 1“: $2q \le 3t + k - p$, Beweisskizze in Z. 68).
  - **Wert von $p$ (als untere Schranke $p \le p_*$):** Z. 62 (`übernommen (Quelle: Beweisfassung §§3.1–3.5; Moonshot §2)` für $s \ge 2 \Rightarrow p_* \ge 5$; Injektivität von $E_y$ für $s = 1 \Rightarrow p_* = 3$; trivial für $s = 0 \Rightarrow p_* = 0$).
- `erkundung/n2n/opus-gegenlesung-4210-schlupf-zwei.md` §7.2, Z. 181: schließt 6 der 28 Zusatzprofile als erste scheiternde Bedingung aus (`'t: 2(l-rho)<=3t+k-p': 6`).

### 3.2 Prüfung der Herleitung

Die Bedingung zerfällt in zwei klar getrennte Schritte:

#### Schritt 3A: $2(l - \rho) \le 3t + k - p_*$ mit dem tatsächlichen $p_* = \dim U_*$ (trägt)
Die Beweisskizze in `chatgpt-laenge-6m2-m10.md` §2 Z. 68 trägt lückenlos:
- $U = Y/D$ hat Dimension $k$, $I = \operatorname{im} f_1$ hat Dimension $\rho$, und $M_* = \ker\bar f_2 \cap \ker\bar f_3 \subseteq U$ hat Kodimension $t$, also $\dim M_* = k - t$ und $\dim(U/M_*) = t$.
- Die induzierten Abbildungen $c_2, c_3 : U/M_* \to Q/I$ erfüllen $\dim(\operatorname{im} c_2 + \operatorname{im} c_3) = \dim(\operatorname{im} L / I) = l - \rho = q$.
- Der Relationsraum $R := \{(u_2, u_3) \in (U/M_*)^2 : c_3 u_2 - c_2 u_3 = 0\}$ ist der Kern von $(u_2, u_3) \mapsto c_3 u_2 - c_2 u_3$ und hat Dimension $\dim R = 2t - q$.
- Aus der Kopplung $f_i G_j = f_j G_i$ folgen $G_1(D) \subseteq M_*$ (da $\bar f_i G_1 = \overline{f_1 G_i} = 0$ für $i = 2, 3$) und $(g_2(y), g_3(y)) \in R$ für alle $y \in D$ (mit $g_i := G_i \bmod M_*$).
- Damit liegt $\overline{U_*} := (U_* + M_*)/M_* = g_2(D) + g_3(D)$ in $\pi_1(R) + \pi_2(R)$, wobei $\pi_1, \pi_2 : R \to U/M_*$ die beiden Projektionen sind.
- Einerseits gilt $\dim\overline{U_*} = \dim U_* - \dim(U_* \cap M_*) \ge p_* - \dim M_* = p_* - (k - t)$.
- Andererseits gilt $\dim(\pi_1(R) + \pi_2(R)) \le \dim\pi_1(R) + \dim\pi_2(R) \le 2\dim R = 4t - 2q$.
- Zusammen ergibt sich $p_* - (k - t) \le 4t - 2q$, also $2(l - \rho) = 2q \le 3t + k - p_*$.

#### Schritt 3B: Ersetzung von $p_*$ durch $p$ ($p_* \ge p$)
- **$s = 0$ ($p = 0$):** $p_* = 0 = p$, trivial.
- **$s = 1$ ($p = 3$):** $D = F y$; nach `(SN)` ist $E_y : X \to Y$ injektiv (§2 Z. 62), also $\dim E_y(X) = 4$ und $p_* = \dim(E_y(X)/D) = 3$. Trägt.
- **$s = 2$ ($p = 5$):** Zwar in §2 Z. 62 nicht bewiesen, aber direkt aus `(SN)` und `(QS)` nachweisbar: Für eine Basis $y_1, y_2$ von $D$ gilt $\dim(\mathcal A b(y_1) \cap \mathcal A b(y_2)) \le 1$ — denn zwei linear unabhängige Relationen $q_{x_1} b(y_1) = q_{x_2} b(y_2)$ und $q_{x'_1} b(y_1) = q_{x'_2} b(y_2)$ geben $(q_{x_1} q_{x'_2} - q_{x'_1} q_{x_2}) b(y_1) = 0$, nach `(QS)` also $x_1 x'_2 = x'_1 x_2$ in $S_2$; da $x_1, x'_1$ nach `(SN)` linear unabhängig sind, folgt $x_2 = \mu x_1$, also $q_{x_1} b(y_1 - \mu y_2) = 0$, Widerspruch zu `(SN)`. Somit $\dim V_D = \dim(\mathcal A b(y_1) + \mathcal A b(y_2)) \ge 4 + 4 - 1 = 7$ und $p_* = \dim V_D - 2 \ge 5$.
- **$s \ge 3$ ($p = 5$):** Hierfür enthält der vorgegebene Lesebereich **keinen Beweis**; `chatgpt-laenge-6m2-m10.md` §2 Z. 62 übernimmt $p_* \ge 5$ als Mehrkernschranke aus `Beweisfassung §§3.1–3.5; Moonshot §2` (nicht gelesen).
- **Relevanz für Opus §7.2:** Alle 6 Schlupf-2-Zusatzprofile, die in `opus-gegenlesung-4210-schlupf-zwei.md` §7.2 an Bedingung 3 scheitern — `(4,6,10,1,5)`, `(4,8,12,2,4)`, `(5,9,13,1,4)`, `(5,11,15,2,3)`, `(6,10,14,0,4)` und `(6,12,16,1,3)` — haben $s \in \{3, 4, 5\}$ und erfüllen jeweils $\max_t (3t + k - 2(l-\rho)) = 4$. Sie fallen also sämtlich erst durch die nicht gelesene Schranke $p_* \ge 5$ für $s \ge 3$.

### 3.3 Gültigkeit über jedem Körper

- **Schritt 3A ($2(l-\rho) \le 3t + k - p_*$) sowie $s \in \{0, 1, 2\}$:** **Ja**, über jedem Körper (reine lineare Algebra bzw. `(SN)`/`(QS)`, charakteristikfrei).
- **Schritt 3B für $s \ge 3$ ($p_* \ge 5$):** **Im vorgegebenen Lesebereich nicht prüfbar**, da die Herleitung der Mehrkernschranke (`Beweisfassung §§3.1–3.5`, `Moonshot §2`) außerhalb des Lesebereichs liegt.

---

## 4. Gesamtfazit zum 238er-Filter (bezogen auf die drei Bedingungen)

- **Bedingung 2** ($h \le \min(3k, 4k - 10)$) **trägt** vollständig und über jedem Körper (einschließlich der 14 Zusatzprofile in Opus §7.2 sowie der 5 dort unter `k=10-s outside 5..10` gelisteten Profile mit $\rho = 4, s = 6$, die ebenfalls an $h \le 4k - 10$ scheitern).
- **Bedingungen 1 und 3** hängen in genau einem gemeinsamen, im Lesebereich nicht bewiesenen Eingang zusammen: der **Mehrkernschranke** ($p_* \ge 5$ und $s \le 5$ für $s \ge 2$, insbesondere für $s \ge 3$), die in `chatgpt-laenge-6m2-m10.md` §2 Z. 62 aus `Beweisfassung §§3.1–3.5` und `Moonshot §2` übernommen wird. Um Bedingungen 1 und 3 abschließend zu prüfen, müsste als nächster Schritt gezielt diese Mehrkernschranke in `erkundung/n2n/chatgpt-n4-beweisfassung.md` §§3.1–3.5 (und `erkundung/n2n/chatgpt-moonshot-n4-alle-m.md` §2) gegengelesen werden.
