Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung der Dualspaltschranke (DS) aus dem Moonshot ⟨4,2,10⟩

## 0. Urteil

**Urteil: trägt.** (KW), (AK), (DS) und (SB) gelten für jede Zerlegung von $\langle4,2,m\rangle$ der Länge $6m+e$ ohne Nullfaktor links, also für jede Zerlegung, bei der jede Zeile $a_t$ als lineares Pencil nicht null ist. Die Zweitschnitt-Aussage (ZS) in §4.3 gilt ebenfalls, einschließlich des Schlusses „$\ker M_z$ ist über dem Konstantenkörper definiert“ bei $\upsilon=0$. Einen Fehler, der (DS) oder (ZS) kippt, habe ich nicht gefunden. Die Abbruchregel kam daher nicht zur Anwendung. Ich schlage nur drei Präzisierungen vor (§5). Keine von ihnen ändert eine Aussage.

**übernommen (Quelle: Git).** Lesestand ist `69c327eb3faceb4a2572340234a99ac2e75bcd0e` („Begleitchat Ablage A10 und Moonshot 4x2x10, drei Aufträge“). Das ist der erste Commit auf `main`, der `erkundung/n2n/auftrag-opus-gegenlesung-ds.md` enthält. Die gelesenen Dateien sind dort und auf dem Stand `49c7ea5e6f354e6403be5f8c05f1c579399d9716` (Spitze von `main` beim Start dieser Lesung) zeichengleich. Gelesen habe ich `CLAUDE.md`, `erkundung/n2n/chatgpt-moonshot-4210.md` §§0–6 (Schwerpunkt §§2–5), `erkundung/n2n/chatgpt-laenge-6m2-m10.md` §§0–3.2, `erkundung/n2n/grad-zwei-astra/bericht.md` §§1–2 und `erkundung/n2n/chatgpt-zweite-familie.md` §§0–4. Für die Kontrollrechnung kam `verfahren/4x2x4-r26-s001.json` dazu. Die n4-Beweisfassung habe ich nur über ihren Titel und die Zitate in der Vorarbeit benutzt. Die Normalform und (B4) übernehme ich aus der Vorarbeit §1 und habe sie numerisch an zwei Zerlegungen bestätigt (§4).

**offen.** Eine unabhängige formale Prüfung im Sinne von Abschnitt 5 des Protokolls ist diese Lesung nicht. Die Profilzählung in Moonshot §5 (238 Profile, Schlupfverteilung) habe ich nicht nachgeprüft. Sie war nicht Gegenstand des Auftrags.

## 1. Normalform: was vorausgesetzt wird

**übernommen (Quelle: Vorarbeit §1, Moonshot §2).** $F=k(z)$ mit unendlichem $k\supseteq K$. $X=F^4$, $Y=F^m$, Pencils $a(x)_t=\alpha_t(x(1,z))$, $b(y)_t=\beta_t((-z,1)^Ty^T)$. Konstantes $W$ mit (B4). Konstantes $x_0$ mit $u=a(x_0)$ koordinatenweise invertierbar. $q_x=a(x)/u$, $A=q_X$, $\mathcal B=b(Y)$, $\widehat W=W\operatorname{diag}(u)$, $\mathcal K=\ker\widehat W$, $P=A\mathcal B$.

**hergeleitet.** Für die Dimensionen genügt (B4).
- $\widehat W(c_xb(y))=W(\dot a(x)b(y))=x\otimes y$. Also ist $\widehat W$ surjektiv und $\dim\mathcal K=r-4m=2m+e$.
- $\widehat W(q_xb(y))=W(a(x)b(y))=0$ gibt $P\subseteq\mathcal K$. Wegen $q_{x_0}=1$ ist $\mathcal B\subseteq P$.
- $b$ ist injektiv, weil $\widehat W(c_xb(y))=x\otimes y\ne0$ für $y\ne0$. Ebenso ist $a$ injektiv, weil $\widehat W(q_xd_y)=-x\otimes y$. Also gilt $\dim A=4$ und $\dim\mathcal B=m$.
- $L=P/\mathcal B=\sum_i\operatorname{im}f_i$, also $\dim P=m+l$ und $\lambda=\dim\mathcal K/P=m+e-l$.

**hergeleitet.** Weil $q_{x_0}\mathcal B=\mathcal B$, hängt $f_x$ nur von $x\bmod x_0$ ab. $H$ ist der Koszul-Operator der drei Abbildungen $f_1,f_2,f_3$ auf $X/Fx_0$. Sein Rang $h$ ist unter $GL_3$ invariant. Damit ist es zulässig, $A=\langle1,q_{x_1},q_{x_2},q_{x_3}\rangle$ mit denselben $x_i$ zu schreiben, mit denen $h$ gemessen wird. Man braucht nur, dass $x_0,\dots,x_3$ eine Basis bilden, und das gilt generisch.

**hergeleitet (Präzisierung, keine Lücke).** Die Normierung braucht $a_t\ne0$ für jedes $t$. Ein Term mit $a_t=0$ trägt nichts bei und kann gestrichen werden. Die verkürzte Zerlegung hat dann $e-1$ statt $e$. Der Bericht sagt „echte Zerlegung“. So verstanden ist „jede Zerlegung“ richtig.

## 2. §3: (KW), (AK), (N), (DS), (SB)

### 2.1 Wohldefiniertheit von Θ und im H ⊆ ker Θ

**hergeleitet.** Zwei Hebungen $\tilde v,\tilde v'\in P$ von $v\in L=P/\mathcal B$ unterscheiden sich um ein Element von $\mathcal B$. Wegen $q_{x_i}\mathcal B\subseteq A\mathcal B=P$ ist $q_{x_i}\tilde v-q_{x_i}\tilde v'\in P$. Also ist $\Theta$ modulo $P$ wohldefiniert und $F$-linear.

**hergeleitet.** $\Theta$ ist surjektiv. $AP$ wird von $1\cdot P$ und $q_{x_i}P$ aufgespannt. Für $p\in P$ mit Klasse $v\in L$ gilt $q_{x_i}p\equiv\Theta(\dots,v\text{ an Stelle }i,\dots)\pmod P$.

**hergeleitet.** Für $v_i=[y_i]$ ist $f_jv_i$ die Klasse von $q_jb(y_i)$. Als Hebung der ersten Komponente von $H(v_1,v_2,v_3)$ dient $q_2b(y_1)+q_3b(y_2)$, und entsprechend für die anderen. Die sechs Terme in Moonshot §3.1 heben sich paarweise weg, und zwar exakt in $F^r$, nicht nur modulo $P$. Gebraucht wird dafür nur die Kommutativität der komponentenweisen Multiplikation, keine Division und keine Charakteristikannahme. $H$ nimmt Werte in $L^3$ an, weil $\operatorname{im}f_i\subseteq L$. Daher gilt $\operatorname{im}H\subseteq\ker\Theta$, und daraus folgt $\dim AP/P\le3l-h$. Mit $AP=A^2\mathcal B$ und $\dim P=m+l$ folgt (KW).

### 2.2 Surjektivität von A ⊗ (𝒦/P) → A𝒦/AP und (AK)

**hergeleitet.** Die Abbildung $a\otimes[\kappa]\mapsto[a\kappa]$ ist wohldefiniert, weil $aP\subseteq AP$. Sie ist surjektiv, weil $A\mathcal K$ von den Produkten $a\kappa$ aufgespannt wird und $AP\subseteq A\mathcal K$ wegen $P\subseteq\mathcal K$. Also gilt $\dim A\mathcal K/AP\le4\lambda$. Zusammen mit (KW) folgt $\dim A\mathcal K\le m+4l-h+4(m+e-l)=5m+4e-h$. Die Rechnung stimmt, und sie braucht weder $D_0=0$ noch (V) noch Minimalität. Probe: $m=10,e=2$ gibt $58-h$. Mit $l=10,h=15$ ergibt das 43.

### 2.3 Das Nennerargument (N)

**hergeleitet.** Sei $\zeta=\sum_ix_i\otimes y_i\in\mathcal L=\ker M$, also $\sum_iq_{x_i}b(y_i)=0$. Sei $v\in X$ mit $q_v$ koordinatenweise invertierbar.
- Die Klammer $c_vb(y_i)+q_vd_{y_i}$ liegt in $\mathcal K$. Die zweite Gleichung von (B4) gibt $+v\otimes y_i$, die dritte gibt $-v\otimes y_i$. **Beide gemischten Gleichungen gehen ein.**
- Ausmultipliziert ist $\sum_i(q_{x_i}/q_v)(c_vb(y_i)+q_vd_{y_i})=(c_v/q_v)\sum_iq_{x_i}b(y_i)+\sum_iq_{x_i}d_{y_i}$. Der erste Summand verschwindet wegen $\zeta\in\mathcal L$.
- Der Vektor $g_\zeta=\sum_iq_{x_i}d_{y_i}$ liegt also in $q_v^{-1}A\mathcal K$. Die dritte Gleichung gibt $\widehat W g_\zeta=-\zeta$.
- Weil $\widehat W$ surjektiv ist, gilt $\ker(M\widehat W)=\widehat W^{-1}(\mathcal L)=\mathcal K+\{g_\zeta\}$. Außerdem gilt $\mathcal K\subseteq q_v^{-1}A\mathcal K$, weil $q_v\in A$.
- Für die Koordinatenpaarung gilt $(q_v^{-1}S)^\perp=q_vS^\perp$. Daraus folgt $q_vD^\vee\subseteq\operatorname{row}(M\widehat W)=H^\vee$.
- Die zulässigen $v$ bilden eine nichtleere Zariski-offene Menge, denn $x_0$ gehört dazu, und $F$ ist unendlich. Sie spannen also $X$ auf. Da $q_v$ linear in $v$ ist, folgt $AD^\vee\subseteq H^\vee$. Wegen $1\in A$ gilt auch $D^\vee\subseteq AD^\vee$.

Die vierte Gleichung wird nicht gebraucht, wie im Bericht angegeben.

**hergeleitet.** Es gilt $\dim H^\vee=\operatorname{rk}(M\widehat W)=\operatorname{rk}M=\dim P=m+l$, weil $\widehat W$ surjektiv ist. Die Zeilen sind $\psi M\widehat W$. Die Menge $\{\psi M\}$ ist genau $\mathcal L^\perp=R$, und $\phi\mapsto\phi\widehat W$ ist injektiv. Das rechtfertigt auch die Identifikation $H^\vee\cong R$ in §4.1.

### 2.4 Bilanz (SB) und (DS)

**hergeleitet.** Es ist $\dim A\mathcal K=\dim P+\dim AP/P+\dim A\mathcal K/AP=(m+l)+(3l-h-\eta_1)+(4\lambda-\eta_2)=5m+4e-h-\eta_1-\eta_2$. Mit $\dim D^\vee=r-\dim A\mathcal K$ wird $\Delta=m+l-6m-e+\dim A\mathcal K=3e+l-h-\eta_1-\eta_2$. Es gilt $\eta_1\ge0$ nach §2.1, $\eta_2\ge0$ nach §2.2 und $\Delta\ge0$ nach (N). Damit gelten (SB) und (DS). Die Folgerungen in Moonshot §3.2 sind richtig:
- Bei $\upsilon=0$ ist $D^\vee=H^\vee$, also ist $H^\vee$ wegen $AD^\vee\subseteq H^\vee$ unter $A$ stabil.
- Bei $\upsilon=1$ ist genau einer der drei Defekte gleich eins.

## 3. §4.1–4.3: (ZS)

### 3.1 Punktklassen und das Lemma in §4.1

**hergeleitet.** Für $t,t'$ in derselben Klasse gilt $a_{t'}=(u_{t'}/u_t)a_t$ über $F$. Ist die Klasse bewegt, sind die Koeffizienten $\alpha^0_t,\alpha^1_t$ linear unabhängig. Sonst wäre $a_t$ ein Polynom mal eine konstante Zeile, und $p_t$ wäre konstant. Wähle konstante $x,x'$ mit $a_t(x)=1$ und $a_t(x')=z$. Dann sind $f$ und $zf$ Polynome vom Grad höchstens eins, also ist $f\in k^\times$. Daraus folgt $\dot a_{t'}=f\dot a_t$ und $u_{t'}=fu_t$, also ist $c_x$ auf der Klasse konstant. Mit $\mathcal B\subseteq\mathcal K\perp h^\vee$ ergibt (F) dann $\phi=0$. Das ist richtig.

**hergeleitet.** Im statischen Fall gilt $a_t(x)=u_t\,p_C(x)$ für konstantes $x$. Daraus folgt $c_x(t)=(\dot u_t/u_t)p_C(x)=c_{x_0}(t)p_C(x)$. Diese Identität ist $F$-linear in $x$, weil $c_x=\dot a(x)/u$ das Argument nicht ableitet. Das Lemma $\phi=p_C\otimes\xi$ stimmt.

**hergeleitet.** Der stabile Teil von §4.2 ist richtig. Ein generisches $x$ trennt die endlich vielen verschiedenen Werte $p_t(x)$. Lagrange-Interpolation in $q_x$ liefert dann die Klassenprojektoren im stabilen Raum. Die Summanden liegen in $H^\vee$, weil $D^\vee\subseteq H^\vee$, und sind nach dem Lemma statisch getragen. Für (ZS) wird nur dieser stabile Teil gebraucht, nicht der Ausnahmefall mit $B_*$.

### 3.2 Beweis von (ZS)

**hergeleitet.**
- Die Indexmengen der Klassen und die Eigenschaft „statisch“ bleiben bei der Körperumbenennung $k(z)\to k(w)$ erhalten. Gleichheit von $p_t$ als rationale Vektoren ist eine Identität über $k$. Statisch heißt: die konstanten Koeffizienten haben Rang höchstens eins.
- $\widehat W_z C_z\zeta=\zeta$ folgt bilinear aus (B4), für jedes $\zeta$.
- Auf einer statischen Klasse ist $(C_z\zeta)|_C=c_{x_0}(z)(M_z\zeta)|_C$. Für $\zeta\in\ker M_z$ ist das null.
- **Konstanz von $W$:** $\widehat W_z=W\operatorname{diag}(u(z))=\widehat W_w\operatorname{diag}(u(z)/u(w))$. Das gilt nur, weil in beiden Schnitten dasselbe $W$ steht. Daraus folgt $\phi_w(\zeta)=\phi_w\widehat W_zC_z\zeta=\langle h_w,\operatorname{diag}(u(z)/u(w))C_z\zeta\rangle$. Der Diagonalfaktor ändert keinen Träger. Für $h_w$, das auf einer statischen Klasse getragen ist, ist das Ergebnis null.
- Die Funktionale $\phi_w$ mit $\phi_w\widehat W_w\in S_w$ bilden einen Unterraum von $R_w\cong(\operatorname{im}M_w)^*$ der Dimension $\dim S_w\in\{\dim H^\vee_w-\Delta,\dim H^\vee_w\}$. Sie verschwinden auf $\ker M_z$. Also gilt $\operatorname{rk}(M_w|_{\ker M_z})\le(m+l)-\dim S_w\le\Delta$. Ist $H^\vee$ stabil, ist der Rang null.

**hergeleitet (über $k$ definiert).** Bei Rang null gilt $\ker M_z\otimes k(z,w)\subseteq\ker M_w\otimes k(z,w)$. Beide Räume haben dieselbe Dimension, weil die Körperumbenennung sie ineinander überführt. Also sind sie gleich. Die reduzierte Zeilenstufenform ist eindeutig und ändert sich unter Grundkörpererweiterung nicht. Ihre Einträge liegen daher in $k(z)\cap k(w)=k$. Dabei ist wichtig, dass die Koordinaten von $X\otimes Y$ konstant sind. Das ist so, weil $x_0$ konstant ist und $X=F^4$, $Y=F^m$ in der Standardbasis stehen. Das Argument dafür, dass $D$ und $E_y$ über $k$ definiert sind, stimmt ebenfalls: $D$ ist die Projektion des $k$-definierten Lösungsraums von $x_i\otimes y-x_0\otimes y_i'\in\mathcal L$ bei konstanter Basis $x_i$, und $y_i'$ ist eindeutig, weil $b$ injektiv ist.

## 4. Kontrollrechnung

**hergeleitet.** Ein Rechenblock mit Python 3 über $\mathbb F_p$, $p=2^{31}-1$. Für $z,w,x_0,\dots,x_3$ habe ich Zufallswerte eingesetzt. Ränge über $\mathbb F_p$ an zufälligen Stellen sind höchstens die generischen Ränge über $k(z)$. Sie stimmen mit hoher Wahrscheinlichkeit überein, aber das ist kein Beweis. Laufzeit unter einer Sekunde. Getestet habe ich zwei Zerlegungen von $\langle4,2,4\rangle$ der Länge 26, also $m=4,e=2$:
- (a) `verfahren/4x2x4-r26-s001.json`;
- (b) die Formel aus `chatgpt-zweite-familie.md` §2 mit $n=4$. Sie wurde mit einem kleinen Hilfsskript in dasselbe JSON-Format übertragen.

Geprüft wurden (B4) an allen Basispaaren, $\Theta\circ H=0$ exakt, die Bilanz und die Inklusionen. Ausgaben für die Samen 1 und 2, wortgleich bis auf die jeweils letzte Zeile. Diese fasst die ausgegebenen Klassenzeilen zusammen. Bei (a) ergab der Samen 3 dieselben Zahlen für die Bilanz und für (ZS).

```text
(a) {'m': 4, 'e': 2, 'dimK': 10, 'dimP': 10, 'l': 6, 'h': 11, 'dimAP': 17, 'KW': 17, 'dimAK': 17, 'AKbound': 17, 'eta1': 0, 'eta2': 0, 'dimHv': 10, 'm_plus_l': 10, 'dimDv': 9, 'Delta': 1, 'ups': 1}
SB holds: True  Dv<=Hv: True  A*Dv<=Hv: True
Dv A-stable: False  Hv A-stable: False
Theta(H)=0 exactly: True
rows static: 20 of 26  classes: 17
dim ker M_z: 6  rk(M_w | ker M_z): 0  Delta: 1
dim A*Dv: 10  = dim Hv: True
8 single classes with Hv∩F^C ≠ 0, all static

(b) {'m': 4, 'e': 2, 'dimK': 10, 'dimP': 10, 'l': 6, 'h': 8, 'dimAP': 16, 'KW': 20, 'dimAK': 16, 'AKbound': 20, 'eta1': 4, 'eta2': 0, 'dimHv': 10, 'm_plus_l': 10, 'dimDv': 10, 'Delta': 0, 'ups': 4}
SB holds: True  Dv<=Hv: True  A*Dv<=Hv: True
Dv A-stable: True  Hv A-stable: True
Theta(H)=0 exactly: True
rows static: 20 of 26  classes: 16
dim ker M_z: 6  rk(M_w | ker M_z): 0  Delta: 0
10 single classes with Hv∩F^C ≠ 0 (each dim 1), all static
```

**hergeleitet.** Auswertung der beiden Beispiele:
- (a) ist eng: (KW) und (AK) werden mit Gleichheit erreicht, $\upsilon=\Delta=1$. Beide Dualräume sind nicht stabil, also liegt der Ausnahmefall aus §4.2 vor. Wie dort hergeleitet, gilt $H^\vee=AD^\vee$. (ZS) wird von dem Satz in diesem Fall nicht erfasst. Gemessen wurde trotzdem Rang 0.
- (b) reproduziert das Profil $(\rho,l,h,s)=(3,6,8,1)$ aus der zweiten Familie. Hier ist $\Delta=0$, aber $\eta_1=4$. $H^\vee$ ist stabil und zerfällt in zehn eindimensionale statische Einzelklassen, wie §4.1–4.2 vorhersagen. (ZS) liefert Rang 0.

**offen.** Keines der Beispiele hat $\upsilon=0$. Den Fall „$\upsilon=0$ ⇒ $\ker M$ ist konstant“ zeigt die Rechnung nur über (b), wo $H^\vee$ stabil ist. Das ist die Voraussetzung, die der Beweis wirklich benutzt. Ein Gegenbeispiel zu (DS) oder (ZS) hat die Rechnung nicht ergeben. Nach Lage des Beweises war auch keines zu erwarten.

Skript (`ds_modp.py`, Aufruf `python3 ds_modp.py <json> <seed>`):

```python
# Kontrollrechnung fuer (KW),(AK),(N),(SB),(ZS) an einer Zerlegung von <4,2,m>, generischer Schnitt z mod p
import json, sys, random
p=2**31-1
random.seed(int(sys.argv[2]) if len(sys.argv)>2 else 1)
d=json.load(open(sys.argv[1])); n,m,r=d['n'],d['m'],d['rank']; e=r-6*m
def fr(s):
    s=str(s); 
    if '/' in s: a,b=s.split('/'); return int(a)*pow(int(b),p-2,p)%p
    return int(s)%p
U=[[[fr(c) for c in row] for row in P['u']] for P in d['products']]
V=[[[fr(c) for c in row] for row in P['v']] for P in d['products']]
Wt=[[[fr(c) for c in row] for row in P['w']] for P in d['products']]
inv=lambda a: pow(a,p-2,p)
def rank(vecs):
    rows=[list(v) for v in vecs]; rk=0; ncol=len(rows[0]) if rows else 0
    for c in range(ncol):
        piv=next((i for i in range(rk,len(rows)) if rows[i][c]%p),None)
        if piv is None: continue
        rows[rk],rows[piv]=rows[piv],rows[rk]; iv=inv(rows[rk][c])
        rows[rk]=[x*iv%p for x in rows[rk]]
        for i in range(len(rows)):
            if i!=rk and rows[i][c]:
                f=rows[i][c]; rows[i]=[(x-f*y)%p for x,y in zip(rows[i],rows[rk])]
        rk+=1
    return rk
def basis(vecs):
    out=[]; 
    for v in vecs:
        if rank(out+[v])>len(out): out.append(v)
    return out
def nullspace(Mrows,ncol):
    # kernel of matrix given by rows (each length ncol)
    rows=[list(v) for v in Mrows]; piv=[]; rk=0
    for c in range(ncol):
        pr=next((i for i in range(rk,len(rows)) if rows[i][c]%p),None)
        if pr is None: continue
        rows[rk],rows[pr]=rows[pr],rows[rk]; iv=inv(rows[rk][c]); rows[rk]=[x*iv%p for x in rows[rk]]
        for i in range(len(rows)):
            if i!=rk and rows[i][c]:
                f=rows[i][c]; rows[i]=[(x-f*y)%p for x,y in zip(rows[i],rows[rk])]
        piv.append(c); rk+=1
    free=[c for c in range(ncol) if c not in piv]; ker=[]
    for fcol in free:
        v=[0]*ncol; v[fcol]=1
        for i,pc in enumerate(piv): v[pc]=(-rows[i][fcol])%p
        ker.append(v)
    return ker
mul=lambda x,y:[a*b%p for a,b in zip(x,y)]
def a_of(z,x): return [sum(x[i]*(U[t][i][0]+z*U[t][i][1]) for i in range(n))%p for t in range(r)]
def adot(x): return [sum(x[i]*U[t][i][1] for i in range(n))%p for t in range(r)]
def b_of(z,y): return [sum(y[j]*(-z*V[t][0][j]+V[t][1][j]) for j in range(m))%p for t in range(r)]
def bdot(y): return [sum(-y[j]*V[t][0][j] for j in range(m))%p for t in range(r)]
E=lambda N,i:[1 if k==i else 0 for k in range(N)]
def Wapply(c,tr):
    out=[0]*(n*m)
    for t in range(r):
        if c[t]:
            for i in range(n):
                for j in range(m):
                    out[i*m+j]=(out[i*m+j]+c[t]*(Wt[t][j][i] if tr else Wt[t][i][j]))%p
    return out
rnd=lambda: random.randrange(1,p)
z0=rnd()
for tr in (False,True):
    if all(Wapply(mul(adot(E(n,i)),b_of(z0,E(m,j))),tr)==E(n*m,i*m+j) for i in range(n) for j in range(m)): break
else: sys.exit('no W orientation')
x0=[rnd() for _ in range(n)]; xs=[x0]+[[rnd() for _ in range(n)] for _ in range(n-1)]
def setup(z):
    u=a_of(z,x0); assert all(u); ui=[inv(v) for v in u]
    q=lambda x: mul(a_of(z,x),ui); c=lambda x: mul(adot(x),ui)
    Wh=lambda v: Wapply(mul(v,u),tr)
    for i in range(n):
        for j in range(m):
            ex,ey=E(n,i),E(m,j)
            assert Wh(mul(q(ex),b_of(z,ey)))==[0]*(n*m)
            assert Wh(mul(c(ex),b_of(z,ey)))==E(n*m,i*m+j)
            assert Wh(mul(q(ex),bdot(ey)))==[(-v)%p for v in E(n*m,i*m+j)]
    Mcols=[mul(q(E(n,i)),b_of(z,E(m,j))) for i in range(n) for j in range(m)]
    return dict(u=u,q=q,c=c,Wh=Wh,Mcols=Mcols)
S=setup(z0); q=S['q']
Whrows=[[S['Wh'](E(r,t))[k] for t in range(r)] for k in range(n*m)]
K=nullspace(Whrows,r); assert len(K)==r-n*m
B=[b_of(z0,E(m,j)) for j in range(m)]; assert rank(B)==m
qs=[q(x) for x in xs]
P=basis([mul(a,bb) for a in qs for bb in B]); l=len(P)-m
def blk(v,i): out=[0]*(3*r); out[i*r:(i+1)*r]=v; return out
add=lambda x,y:[(a+b)%p for a,b in zip(x,y)]; neg=lambda x:[(-a)%p for a in x]
Hc=[]
for bj in B:
    Hc.append(add(blk(mul(qs[2],bj),0),neg(blk(mul(qs[1],bj),1))))
    Hc.append(add(blk(mul(qs[3],bj),0),neg(blk(mul(qs[1],bj),2))))
    Hc.append(add(blk(mul(qs[3],bj),1),neg(blk(mul(qs[2],bj),2))))
h=rank(Hc+[blk(v,i) for i in range(3) for v in B])-3*m
AP=basis([mul(a,v) for a in qs for v in P]); AK=basis([mul(a,v) for a in qs for v in K])
lam=len(K)-len(P); eta1=3*l-h-(len(AP)-len(P)); eta2=4*lam-(len(AK)-len(AP))
Dv=nullspace(AK,r)
MWh=[[sum(S['Mcols'][ij][s]*Whrows[ij][t] for ij in range(n*m))%p for t in range(r)] for s in range(r)]
Hv=basis(MWh)
Delta=len(Hv)-len(Dv); ups=3*e+l-h
inside=lambda vs,Sp: rank(Sp+vs)==rank(Sp)
res=dict(m=m,e=e,dimK=len(K),dimP=len(P),l=l,h=h,dimAP=len(AP),KW=m+4*l-h,dimAK=len(AK),AKbound=5*m+4*e-h,
         eta1=eta1,eta2=eta2,dimHv=len(Hv),m_plus_l=m+l,dimDv=len(Dv),Delta=Delta,ups=ups)
print(res)
print('SB holds:',Delta==ups-eta1-eta2,' Dv<=Hv:',inside(Dv,Hv),' A*Dv<=Hv:',inside([mul(a,v) for a in qs for v in Dv],Hv))
print('Dv A-stable:',inside([mul(a,v) for a in qs for v in Dv],Dv),' Hv A-stable:',inside([mul(a,v) for a in qs for v in Hv],Hv))
# Theta∘H == 0 exactly (not only mod P)
th=[0]*r
ok=all( add(add(mul(qs[1],v[0:r]),mul(qs[2],v[r:2*r])),mul(qs[3],v[2*r:3*r]))==[0]*r for v in Hc)
print('Theta(H)=0 exactly:',ok)
static=[rank([[U[t][i][0] for i in range(n)],[U[t][i][1] for i in range(n)]])<=1 for t in range(r)]
cls={}
for t in range(r):
    pt=tuple(mul(a_of(z0,E(n,i)),[inv(v) for v in S['u']])[t] for i in range(n)); cls.setdefault(pt,[]).append(t)
print('rows static:',sum(static),'of',r,' classes:',len(cls),' class sizes:',sorted(len(v) for v in cls.values()))
# Lemma 4.1 check: every Hv vector with support in one class -> class static. Test projections when stable
w0=rnd(); T=setup(w0)
Lz=nullspace([[S['Mcols'][ij][s] for ij in range(n*m)] for s in range(r)],n*m)
img=[[sum(T['Mcols'][ij][s]*v[ij] for ij in range(n*m))%p for s in range(r)] for v in Lz]
print('dim ker M_z:',len(Lz),' rk(M_w | ker M_z):',rank(img) if img else 0,' Delta:',Delta)
ADv=basis([mul(a,v) for a in qs for v in Dv]); print('dim A*Dv:',len(ADv),' = dim Hv:',len(ADv)==len(Hv))
# Lemma 4.1: dim(Hv ∩ F^C) per class, with static flag (static class iff its rows static)
for key,C in cls.items():
    ext=[E(r,t) for t in C]; dimint=len(Hv)+len(C)-rank(Hv+ext)
    if dimint: print('class',C,'static' if all(static[t] for t in C) else 'MOVING','dim(Hv∩F^C)=',dimint)
```

Hilfsskript für (b) (`zf.py`, schreibt `zf4.json`):

```python
import json
from fractions import Fraction as Fr
n=4; c=[i for i in range(n)]; f=lambda i:(1,c[i]); h=(0,1)
def L(fv,uvec):  # 4x2
    return [[uvec[k]*fv[0],uvec[k]*fv[1]] for k in range(n)]
def R(gv,uvec):  # 2x4
    return [[-uvec[k]*gv[1] for k in range(n)],[uvec[k]*gv[0] for k in range(n)]]
E=lambda i:[1 if k==i else 0 for k in range(n)]
addm=lambda A,B:[[a+b for a,b in zip(ra,rb)] for ra,rb in zip(A,B)]
prods=[];names=[]
for i in range(n):
    prods.append((L(f(i),E(i)),R(h,E(i))));names.append(('P',i))
    prods.append((L(h,E(i)),R(f(i),E(i))));names.append(('Q',i))
for i in range(n):
  for j in range(i+1,n):
    ee=[a+b for a,b in zip(E(i),E(j))]
    prods.append((L(f(i),ee),R(f(j),ee)));names.append(('E',i,j))
    prods.append((L(f(j),ee),R(f(i),ee)));names.append(('F',i,j))
    prods.append((addm(L(f(i),E(i)),L(f(j),E(j))),addm(R(f(i),E(i)),R(f(j),E(j)))));names.append(('M',i,j))
r=len(prods); idx={nm:t for t,nm in enumerate(names)}
Wt=[[[Fr(0)]*n for _ in range(n)] for _ in range(r)]
for i in range(n):
    Wt[idx[('Q',i)]][i][i]+=1; Wt[idx[('P',i)]][i][i]-=1
for i in range(n):
  for j in range(i+1,n):
    D=Fr(c[j]-c[i])
    Wt[idx[('F',i,j)]][i][j]+=1/D; Wt[idx[('M',i,j)]][i][j]-=1/D; Wt[idx[('Q',i)]][i][j]-=1; Wt[idx[('P',j)]][i][j]+=1
    Wt[idx[('M',i,j)]][j][i]+=1/D; Wt[idx[('E',i,j)]][j][i]-=1/D; Wt[idx[('P',i)]][j][i]+=1; Wt[idx[('Q',j)]][j][i]-=1
out=dict(n=4,k=2,m=4,rank=r,products=[dict(u=[[str(x) for x in row] for row in u],v=[[str(x) for x in row] for row in v],w=[[str(x) for x in row] for row in w]) for (u,v),w in zip(prods,Wt)])
json.dump(out,open('zf4.json','w'))
```

## 5. Präzisierungen (keine Reparatur nötig)

**hergeleitet.**
1. Die Voraussetzung „keine Zeile $a_t=0$“ sollte ausdrücklich zu „jede Zerlegung“ dazugeschrieben werden (§1).
2. Moonshot §4.2, Satz „Ist nur $D^\vee$ stabil, gibt es mindestens $\dim H^\vee-1$ Dimensionen …“: Allgemein ist es $\dim H^\vee-\Delta$. Die Zahl $-1$ gilt nur unter der Überschrift $\Delta\le1$. In (ZS) steht richtig $\Delta$.
3. Moonshot §4.3 beruft sich auf „§§4.1–4.2“. Gebraucht werden nur §4.1 und der stabile Teil von §4.2, nicht die Ausnahmefaser $C_*$.

**offen.** Nicht gegengelesen habe ich: Moonshot §2 (RG), den nichtstabilen Teil von §4.2 samt linker Richtung, §4.3 ab „Weitere notwendige Konsequenz“ (bewegte Ausgabefaktoren, $\gamma_t$), §4.4 (ZS2) und die Profilzählung in §5. Diese Teile stehen nicht in der Zielfrage des Auftrags.
