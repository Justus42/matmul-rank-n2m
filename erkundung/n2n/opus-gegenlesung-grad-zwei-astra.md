Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung des Astra-Berichts zu Grad 2 (Polynommodell, ⟨3,2,6⟩ mit 30 und ⟨4,2,10⟩ mit 62 Produkten)

## 0. Urteil

**hergeleitet.** **trägt.** Ich habe §§1–6 des Berichts Schritt für Schritt nachgerechnet. Ich habe keinen Fehler gefunden, der den Ausschluss kippt, und keine Lücke, die eine Reparatur verlangt. Innerhalb der Modellannahmen des Berichts schließt der Bericht den vollen Rangzuwachs $nm$ bei Grad 2 in beiden Formaten über jedem Körper aus. Diese Annahmen sind: echte lineare Pencils, eine konstante Ausgabe $W$, (V) als rationale Identität in $z$ mit $J_z$ über $k(z)$ und eine injektive kubische Auswertung. Das ergibt $\operatorname{rk}[N\mid G]-\operatorname{rk}N\le nm-1$, also $\le17$ bzw. $\le39$. In §6 stehen einige Präzisierungen. Keine davon ändert ein Argument.

**hergeleitet.** Eine Grenze nennt der Bericht schon selbst (§7), und ich bestätige sie: Der Schluss gilt nur im Modell mit generischer Identität (V). In §4 wird $z$ durch ein unabhängiges $w$ ersetzt. Das braucht (V) als Identität über $k(z)$, nicht nur an einem einzelnen Schnitt. Eine Rangschranke außerhalb des Modells folgt nicht.

## 1. Lesestand und Gelesenes

**übernommen (Quelle: `git log`).** Lesestand ist [`c512af4ff742d24e129519a720e74eb3d4efb0fb`](https://github.com/Justus42/matmul-rank-n2m/commit/c512af4ff742d24e129519a720e74eb3d4efb0fb). Das ist der erste Commit auf `main`, der den Auftrag enthält. Die gelesenen Dateien sind bis zum Arbeitsbeginn auf `main` unverändert geblieben (`git diff` leer).

**übernommen (Quelle: Dateien am Lesestand).** Gelesen habe ich:

- `CLAUDE.md` vollständig und den Auftrag `erkundung/n2n/auftrag-opus-gegenlesung-grad-zwei-astra.md`.
- `erkundung/n2n/grad-zwei-astra/bericht.md` vollständig.
- `erkundung/n2n/chatgpt-grad-zwei.md` vollständig.
- `erkundung/n2n/chatgpt-grad-zwei-vierte-gleichung.md` vollständig, vor allem §2 (die Formel $c_x=q'_x+c_{x_0}q_x$).
- `erkundung/n2n/antigravity-gegenlesung-grad-zwei.md`, §0 und §1 (Reparatur von (V): kubische Injektivität als eigene Annahme).
- `erkundung/fable-grundfragen.md`, §§3.6–3.7.
- `erkundung/n2n/chatgpt-zweite-familie.md`, §§0, 2 und 6. Daraus stammen nur die Grad-1-Daten für die Kontrollrechnung in §4.

`PROTOKOLL.md`, `STATUS.md`, `LOG.md`, `pruefvermerke/` und `archiv/` habe ich nicht gelesen. Der Auftrag verweist nur auf die Regeln aus `CLAUDE.md`. Fremdmodelle habe ich nicht angefragt.

## 2. Nachrechnung der verlangten Stellen

### 2.1 Die Inklusion (1) in §2

**hergeleitet.** Die Zählung stimmt. $\mathcal K=P\oplus\langle g_1,g_2\rangle$ gibt $\dim A\mathcal K\le\dim S_4+2n$, also $21$ bzw. $43$. Damit ist $\dim D\ge r-\dim A\mathcal K=9=p-1$ bzw. $19=p-1$. $\dim H=p$ gilt, weil $\mathcal W$ (wegen $WG=I$) und $M$ surjektiv sind.

**hergeleitet.** Die Identität $\sum_i(q_{x_i}/q_s)(c_sb_{f_i}+q_sd_{f_i})=\sum_iq_{x_i}d_{f_i}$ stimmt. Der Zusatzterm ist $(c_s/q_s)\operatorname{ev}(M\zeta)=0$. Die Klammern liegen in $\mathcal K$, denn $\mathcal W$ liefert $s\otimes f-s\otimes f$. Die rechte Seite wird auf $-\zeta$ abgebildet. Also gilt $\ker(M\mathcal W)=\mathcal W^{-1}(L)\subseteq(A\mathcal K)/q_s$. Beim Orthogonalisieren gilt $\langle h,k/q_s\rangle=\langle h/q_s,k\rangle$, also $((A\mathcal K)/q_s)^\perp=q_sD$. Daraus folgt $q_sD\subseteq H$. Über einem unendlichen Körper spannen die $s$ mit überall invertierbarem $q_s$ den Raum $X$ auf. Daraus folgt (1).

**hergeleitet.** Zur Klassenaussage nach (2): Für $h$, das auf einer Klasse getragen ist, gilt $h\perp P$. Daraus folgt $\sum h_t=0$. Mit $c_x=q'_x+c_{x_0}q_x$ für konstantes $x$ folgt $\phi=(\sum_th_tc_{x_0}(t))\cdot\operatorname{ev}^3_{a_*}$. Hier ist $\phi\neq0$, weil $H\cong S_3^*$. Für eine projektiv bewegte Zeile $a^{(0)}+za^{(1)}$ (zwei unabhängige Koeffizienten) gilt: Jede projektiv gleiche lineare Zeile ist ein konstantes Vielfaches. Aus $\rho,\rho z\in k[z]_{\le1}$ folgt nämlich, dass $\rho$ konstant ist. Dann ist $c_{x_0}=a^{(1)}(x_0)/a(x_0)$ auf der Klasse konstant, und der Faktor wird null. Der Punkt ist also statisch und $k$-rational. Der Schluss trägt.

### 2.2 Fasern und die eine Ausnahmegerade in §3

**hergeleitet.** Die Faserzerlegung stimmt. Ein generisches $b\in B$ trennt die endlich vielen Wertevektoren, und Polynome in $\operatorname{diag}(b)$ liefern die Projektionen. Für den Fall, dass weder $D$ noch $H$ stabil ist, gilt: $D$ hat Kodimension eins in $H$, und $AD=H$. Die Kommutativitätsrelation $\ell_a(d)[be]=\ell_b(d)[ae]$ in $F^r/H$ stimmt. Wäre $\ell_a=0$ für das $a$ mit $[ae]\ne0$, dann wären alle $\ell_b=0$, und $D$ wäre stabil. Also ist $\ell_a\ne0$, und $b\mapsto\kappa_b$ ist ein nichttriviales Funktional mit $1\in B$. $D$ und $H=AD$ sind beide $B$-stabil, denn $BAD=ABD\subseteq AD$. Damit zerfallen beide faserweise, und es gilt $H_\Phi=AD_\Phi$. Die Gesamtdifferenz ist eins. Also wächst genau eine Faser, und die übrigen Summanden sind $A$-stabil.

**hergeleitet.** Die Ausnahmefaser liegt auf einer Geraden. $B$ entspricht einer Hyperebene $X_B\ni x_0$, und die festen Werte geben $n-2$ unabhängige Bedingungen $a_t(x-\beta(x)x_0)=0$. Das gilt über $F$, auch wenn $B$ nicht konstant ist.

**hergeleitet.** Die Formel $c_l|_I=-q_{l'}|_I$ habe ich geprüft. Schreibe $l=\sum\lambda_ix_i$ mit konstanten $x_i$. Aus $q_l|_I\equiv0$ folgt $\sum\lambda_i'q_{x_i}+\sum\lambda_iq'_{x_i}=0$ auf $I$. Außerdem gilt $c_l=\sum\lambda_iq'_{x_i}+c_{x_0}q_l$. Damit folgt $\phi_I(lf)=0$ aus $h\perp P$. Für $\phi\in H$ zerlege $\phi=\phi_I+\sum_C\phi_C$. Verschwindet $f$ an allen statischen Punkten außerhalb von $I$, dann gilt $\phi(lf)=0$ für alle $\phi$, also $lf=0$ und $f=0$. Der Schluss trägt.

### 2.3 Der Wechsel von $D_z$ zu $D_w$ in §4

**hergeleitet.** Zur Eigenvektoraussage: Es gilt $\langle h,q_xd_f\rangle=-\phi(xf)\ne0$. Deshalb kann $d$ auf der Klasse nicht konstant sein. Nach (V) gilt $b_t\circ J_z\propto\varepsilon_{a_*}$ für alle $t$ der Klasse. Wären die rechten Zeilen bewegt, dann wären sie nach demselben Lemma wie in 2.1 konstante Vielfache voneinander, und $d_f(t)=\dot b_t(J_zf)/b_t(J_zx_0^2)$ wäre klassenkonstant. Also gilt $b_t=\rho(z)\beta$ mit konstantem $\beta$. Daraus folgt $\beta J_z\propto\varepsilon_{a_*}\propto\beta J_w$, also $\varepsilon_{a_*}T\propto\varepsilon_{a_*}$. Hier geht ein, dass $a_*$ statisch ist: $\varepsilon_{a_*}$ hängt weder von $z$ noch von $w$ ab.

**hergeleitet.** Die Klassenrestriktion beim Wechsel ist der vom Auftrag besonders genannte Punkt. Es gilt $Z=M(1\otimes J_w^{-1})WD_z=[M(1\otimes J_w^{-1})WD_w]\,D_w^{-1}D_z$. Jede Zeile hat also die Form $h\,D_w^{-1}D_z$ mit $h\in H(w)$. Die Körperumbenennung $\sigma:k(z)\to k(w)$ wirkt koordinatenweise. Sie bildet $H(z)$ auf $H(w)$ ab und erhält Gleichheitsmuster, also die Punktklassen, die $B$-Fasern und $I$. Deshalb liegt $\pi_Ch\in H(w)$ für jede Klasse $C$ außerhalb $I$. Weiter gilt $D_zP\subseteq\ker W$, also $D_w^{-1}D_zP\subseteq D_w^{-1}\ker W=\mathcal K(w)\perp H(w)$. Daher ist $Z(\pi_Cp)=\langle\pi_Ch,D_w^{-1}D_zp\rangle=0$. Das funktioniert nur, weil $\ker W$ nicht von $z$ abhängt, wie der Bericht selbst betont. $Z(\pi_Ip)=Zp-\sum_CZ(\pi_Cp)=0$ folgt aus $Z\mathcal K=0$. Der Schritt trägt.

**hergeleitet.** In konstanter Basis gilt $\sum c_{x_i}b_{f_i}=\sum q'_{x_i}b_{f_i}$. Auf jeder Klasse ist das ein Vielfaches von $\mathbf 1_C=\pi_C(1)$ mit $1\in P$, und $Z$ annulliert es. Die Abzugskonstruktion auf $I$ ($g:X\to X$ mit $g(l_j)=m_j$) geht so: $c'_x=c_x-q_{gx}$ verschwindet auf $I$ für $x\in U^\perp$. Außerdem hängt $b_f|_I$ nur vom Bild von $f$ in $\operatorname{Sym}^2(X/U^\perp)$ ab. Die bilineare Abbildung faktorisiert also über $U^*\otimes\operatorname{Sym}^2U^*$, und das Bild von $\zeta$ liegt im Kern der Multiplikation. Dieser Kern hat die Dimension $6-4=2$. Damit gilt $\operatorname{rk}R_T\le2$. Im stabilen Fall gilt $(R_T\zeta)(a_*)=\lambda\,(M\zeta)(a_*)=0$ an mindestens $p-1$ unabhängigen kubischen Auswertungen, also $\operatorname{rk}R_T\le1$. Beides trägt.

### 2.4 Kürzen modulo einer möglicherweise zerfallenden Quadrik in §5

**hergeleitet.** Die Elemente $x_i\otimes x_jy-x_j\otimes x_iy$ spannen $L$ in jeder Charakteristik. Grund: Der Kern ist nach Monomen graduiert, und Faktorisierungen desselben kubischen Monoms hängen über solche Tauschschritte zusammen. Die Dreierrelation habe ich ausmultipliziert. Mit $D_{ij}=\alpha_{ij}g_1+\beta_{ij}g_2$ wird sie zu $\ell_1g_1+\ell_2g_2=0$. Dabei ist $\ell_1=\alpha_{jk}x_i-\alpha_{ik}x_j+\alpha_{ij}x_k$, also ist die Relation nichttrivial, sobald $D_{ij}\ne0$. Die Fälle laufen so:
- Bei Rang 1 folgt $\ell g=0$, Widerspruch.
- Bei Rang 2 sind beide $\ell$ ungleich null und nicht proportional, sonst wären $g_1,g_2$ abhängig. Sie sind also teilerfremd. Daraus folgen $g_2=\ell_1Q$ und $g_1=-\ell_2Q$. $Q$ ist der ggT des festen Bildes und hängt deshalb nicht vom gewählten Tripel ab.

**hergeleitet.** Beim Kürzen geht es nur um die Primheit von $x_0$ und um $x_0\nmid Q$. Ob $Q$ irreduzibel ist, spielt keine Rolle:
- Aus $x_0g=Q\ell$ folgt $x_0\mid\ell$, also $g\in FQ$. Das gilt auch, wenn $Q$ ein Produkt zweier Linearformen oder ein Quadrat ist.
- Beim Reduzieren modulo $x_0$ genügt, dass $\bar x_1\nmid\bar Q$ im Polynomring in $n-1\ge2$ Variablen gilt. Daraus folgt $\bar x_1\mid\bar\ell$ und $T(x_0y)=x_0L_y-cQ$.
- $L_y$ ist eindeutig, weil aus $x_0L=cQ$ mit $c\ne0$ folgen würde, dass $x_0\mid Q$.
- Die Dreierrelation für $E_{ij}=x_iL_{x_j}-x_jL_{x_i}=c_{ij}Q$ erzwingt $c_{ij}=0$. Das braucht $n\ge3$, damit jedes Paar in einem Tripel liegt.
- Danach liefern $x_i\mid L_{x_i}$ und der Vergleich der Koeffizienten das gemeinsame $s$, also $T=s\,\mathrm{id}+Q\otimes\lambda$.

Das Lemma trägt in jeder Charakteristik.

### 2.5 Der Schluss in §6

**hergeleitet.** Die $\varepsilon_{a_*}$ sind $k$-rational und spannen $S_2^*$ über $F$. Also spannen sie $S_2^*$ auch über $k$, und man kann daraus eine $k$-Basis wählen. In dieser Basis ist $T^*-s$ diagonal und hat Rang höchstens eins. Also ist das Bild $\langle\varepsilon_b\rangle$, und $s\ne0$. Weiter gilt $b_t(z)J_z=T^*(b_t(z)J_w)$, und daraus folgt die projizierte Gleichung.

**hergeleitet.** Für $a_t=\alpha+z\beta$ gilt $\varepsilon_{a_t}=\varepsilon_\alpha+z(\alpha\beta)+z^2\varepsilon_\beta$. Liegt $b$ nicht auf der Geraden, dann sind die drei Vektoren auch modulo $\varepsilon_b$ unabhängig, und zwar in jeder Charakteristik. In einer Basis mit $\alpha,\beta,b$ als ersten dualen Vektoren sind sie nämlich $(e_1^2)^*,(e_1e_2)^*,(e_2^2)^*$ gegen $(e_3^2)^*$. Mit $\rho=\mu_t/s\in k(w)(z)$ müssten $\rho,\rho z,\rho z^2$ in $k(w)[z]_{\le1}$ liegen. Daraus folgt $\rho=0$, ein Widerspruch.

**hergeleitet.** Jede bewegte Gerade geht also durch $b$. Dann gilt $a^{(1)}_t\in\operatorname{span}_F(a_t(z),b)$, also $c_x(t)=\alpha_tq_x(t)+\beta_tb(x)$. Damit ist $\zeta=\mathcal W(\beta\odot b_{\sum_ib(x_i)f_i})$, und $\zeta\mapsto\sum_ib(x_i)f_i\in S_2$ ist injektiv auf $L$. Das verlangt $8\le6$ bzw. $20\le10$, ein Widerspruch. Die Fallunterscheidung ist vollständig: stabil (§3, erster Absatz, mit §4) oder Ausnahmegerade (§§3–4), beide Male weiter mit §§5–6.

## 3. Prüfung der Voraussetzungen und der Reichweite

**übernommen (Quelle: Antigravity-Gegenlesung §1).** (V) allein erzwingt die kubische Injektivität nicht. Der Bericht nimmt sie in §1 ausdrücklich an. Das stimmt mit der dort ausgeschriebenen Reparatur überein.

**hergeleitet.** Zur Erweiterung des Konstantenkörpers: Ränge von $N$ und $[N\mid G]$ ändern sich bei einer reinen Skalarerweiterung $k\subset k_c$ nicht. Die Identität (V) bleibt über $k_c(z)$ bestehen. Also gilt der Schluss „über jedem Körper“, auch in Charakteristik 2. Nirgends wird durch 2 geteilt. $\operatorname{Sym}^2$ und die Polarisierung werden wie in der Antigravity-Gegenlesung verwendet.

**offen.** Der Bericht schließt nur Zerlegungen mit voller generischer Veronese-Struktur aus. Ob eine Zerlegung mit 62 Produkten außerhalb des Modells existiert, beantwortet er nicht. Das beansprucht er auch nicht.

## 4. Kontrollrechnung an Grad 1

**hergeleitet.** Die Schritte (1) und (2) sowie die Klassenzerlegung hängen nicht vom Grad ab. Ich habe sie deshalb an einer echten Zerlegung geprüft: an der expliziten Grad-1-Zerlegung $n=m=3$, $r=15$ aus `chatgpt-zweite-familie.md` §6. Dort ist $J=\mathrm{id}$, $M:X\otimes S_1\to S_2$ und $p=6$. Ich habe exakt über $\mathbb Q$ bei $z=7/3$ gerechnet, mit $x_0=(1,2,5)$. Ergebnis:
- Die normierten Gleichungen (N4) gelten.
- $\dim\mathcal K=\dim P=6$, $\dim A\mathcal K=9$, $\dim D=6$, $\dim H=6$.
- $D\subseteq H$ und $AD\subseteq H$ gelten.
- $D$ und $H$ sind $A$-stabil.
- Von den neun Punktklassen tragen die sechs statischen je einen eindimensionalen Summanden von $H$, und jede Restriktion liegt in $H$. Die drei bewegten Klassen tragen keinen Summanden.

Das stimmt mit §§2–3 des Berichts überein. §6 ist dagegen spezifisch für Grad 2 (Koordinate $z^2$). Für Grad 1 greift er nicht, und es entsteht dort auch kein Widerspruch: $\dim L=3\le\dim S_1=3$. Die vorhandene Grad-1-Zerlegung steht also nicht im Gegensatz zum Bericht. Die Rechnung hat Sekunden gedauert, mit Python 3 und sympy 1.14. Hier das Skript (die Grad-1-Daten sind wörtlich aus §6 der Quelle übernommen):

```python
from fractions import Fraction as Fr
import sympy as sp
n = 3; terms = []
def add(a, b, w): terms.append((a, b, w))
def row(u, f, right=False):
    c = (-f[1], f[0]) if right else f
    return [v * t for v in u for t in c]
def unit(i): return [int(k == i) for k in range(n)]
def static(u, f, g, w): add(row(u, f), row(u, g, True), w)
ls = [(1, i) for i in range(n)]; h = (0, 1)
for i in range(n):
    wp = [0]*(n*n); wq = wp.copy(); wp[i*n+i] = -1; wq[i*n+i] = 1
    for j in range(n):
        if i != j: wp[j*n+i] = 1; wq[i*n+j] = -1
    static(unit(i), ls[i], h, wp); static(unit(i), h, ls[i], wq)
for i in range(n):
    for j in range(i+1, n):
        d = Fr(1, j-i); u = [x+y for x, y in zip(unit(i), unit(j))]
        we = [0]*(n*n); wf = we.copy(); wm = we.copy()
        we[j*n+i] = -d; wf[i*n+j] = d; wm[j*n+i] = d; wm[i*n+j] = -d
        static(u, ls[i], ls[j], we); static(u, ls[j], ls[i], wf)
        a = [x+y for x, y in zip(row(unit(i), ls[i]), row(unit(j), ls[j]))]
        b = [x+y for x, y in zip(row(unit(i), ls[i], True), row(unit(j), ls[j], True))]
        add(a, b, wm)
r = len(terms); z = sp.Rational(7, 3)
LA = sp.Matrix([[a[2*k] + z*a[2*k+1] for k in range(n)] for a, b, w in terms])
A1 = sp.Matrix([[a[2*k+1] for k in range(n)] for a, b, w in terms])
LB = sp.Matrix([[-z*b[2*k] + b[2*k+1] for k in range(n)] for a, b, w in terms])
B1 = sp.Matrix([[-b[2*k] for k in range(n)] for a, b, w in terms])
W = sp.Matrix([[sp.nsimplify(w[k]) for (a, b, w) in terms] for k in range(n*n)])
x0 = sp.Matrix([1, 2, 5]); u = LA*x0; v = LB*x0          # J = id
Wn = W*sp.diag(*[u[t]*v[t] for t in range(r)])
vec = lambda M, x, den: sp.Matrix([(M[t, :]*x)[0]/den[t] for t in range(r)])
had = lambda x, y: sp.Matrix([x[t]*y[t] for t in range(r)])
E = [sp.Matrix(unit(i)) for i in range(n)]
q = [vec(LA, e, u) for e in E]; c = [vec(A1, e, u) for e in E]
bf = [vec(LB, e, v) for e in E]; df = [vec(B1, e, v) for e in E]
for i in range(n):
    for j in range(n):
        t_ = sp.zeros(n*n, 1); t_[i*n+j] = 1
        assert Wn*had(q[i], bf[j]) == 0*t_ and Wn*had(c[i], bf[j]) == t_ and Wn*had(q[i], df[j]) == -t_
K = Wn.nullspace()
AK = sp.Matrix.hstack(*[had(q[i], k) for i in range(n) for k in K]); D = AK.T.nullspace()
mons = [(i, j) for i in range(n) for j in range(i, n)]; M = sp.zeros(len(mons), n*n)
for i in range(n):
    for j in range(n): M[mons.index(tuple(sorted((i, j)))), i*n+j] = 1
H = M*Wn
inH = lambda vs: sp.Matrix.vstack(H, *[x.T for x in vs]).rank() == H.rank()
print(len(K), AK.rank(), len(D), H.rank(), inH(D), inH([had(q[i], d) for i in range(n) for d in D]))
cls = {}
for t in range(r): cls.setdefault(tuple(q[i][t] for i in range(n)), []).append(t)
for idx in cls.values():
    a = terms[idx[0]][0]
    mov = sp.Matrix([[a[2*k], a[2*k+1]] for k in range(n)]).rank() == 2
    rs = [sp.Matrix([H[k, t] if t in idx else 0 for t in range(r)]) for k in range(H.rows)]
    print(idx, 'bewegt' if mov else 'statisch', sp.Matrix.hstack(*rs).rank(), inH(rs))
```

Unveränderte Ausgabe des abgedruckten Skripts. Die erste Zeile enthält $\dim\mathcal K$, $\dim A\mathcal K$, $\dim D$, $\dim H$ und die Antworten auf „$D\subseteq H$“ und „$AD\subseteq H$“. Jede weitere Zeile gehört zu einer Punktklasse und nennt Indizes, Art, Dimension des Summanden von $H$ und ob die Restriktion in $H$ liegt. Die Stabilität von $D$ und $H$ unter $A$ (beide `True`) prüfte die Arbeitsfassung zusätzlich.

```text
6 9 6 6 True True
[0, 1] statisch 1 True
[2, 3] statisch 1 True
[4, 5] statisch 1 True
[6, 7] statisch 1 True
[8] bewegt 0 True
[9, 10] statisch 1 True
[11] bewegt 0 True
[12, 13] statisch 1 True
[14] bewegt 0 True
```

**offen.** Eine Grad-2-Instanz, an der man §§4–6 numerisch prüfen könnte, gibt es naturgemäß nicht. Für diese Abschnitte stützt sich das Urteil allein auf die Handrechnung in §2.

## 5. Präzisierungen ohne Reparaturbedarf

**hergeleitet.** Keine der folgenden Stellen ist falsch. Eine Fassung zur Prüfung sollte sie aber ausschreiben:

1. §4, Rahmenwechsel: Die Umbenennung $z\mapsto w$ setzt voraus, dass $J_z$ (und damit $\mu_t$) über $k(z)$ definiert ist und (V) als Identität in $k(z)$ gilt. So ist das Modell gefasst (Grad zwei §1). Der Bericht sollte es an dieser Stelle aber ausdrücklich nennen. Es ist genau die Stelle, an der ein einzelner Schnitt nicht genügt.
2. §§2 und 4: Das Lemma „projektiv gleiche, projektiv bewegte lineare Zeilen sind konstante Vielfache“ wird zweimal benutzt, einmal links und einmal rechts. Ein Satz mit dem Beweis ($\rho,\rho z\in k[z]_{\le1}\Rightarrow\rho\in k$) würde beide Stellen abdecken.
3. §5: Wohldefiniertheit von $Q$. $Q$ ist der ggT des zweidimensionalen Bildes und hängt deshalb nicht vom Tripel ab, an dem die Relation abgelesen wird.
4. §3 und §4: Die Zerlegung $H=H|_I\oplus\bigoplus_{C\not\subseteq I}H|_C$ wird zweimal gebraucht, einmal für den Spann von $S_2^*$ und einmal für $Z$. Sie sollte als eigene Zeile dastehen.
5. §6: Dass $s$ nicht von $t$ abhängt, ist wesentlich. Das ergibt sich aus §5, weil $T$ global ist.

## 6. Abbruch

**hergeleitet.** Da ich keinen Fehler gefunden habe, griff die Abbruchregel nicht. Ich habe nichts repariert und keine Kandidaten gesucht. Es gab genau einen Rechenblock (Grad-1-Kontrolle), der deutlich unter 30 Minuten blieb.
