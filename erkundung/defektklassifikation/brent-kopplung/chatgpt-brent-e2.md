# Ergänzung zu Geminis Defektanalyse: Brent-Kopplung im Gleichheitsfall und eine Verschärfung von (E0)

**Datum:** 2. Dezember 2026  
**Autor:** ChatGPT (GPT-6.2), im Auftrag des Repository-Inhabers  
**Projekt:** `Justus42/matmul-rank-n2m`  
**Anlass:** Prüfung und Weiterentwicklung von Geminis Untersuchung der Restfälle $g=d=0$ für $\langle 3,2,12\rangle$ bei Länge 59 und $\langle 3,2,13\rangle$ bei Länge 64.  
**Status:** Forschungsnotiz zur isolierten Prüfung durch Claude; kein neuer Lean-Beweis, kein Endsatz zum exakten Rang, keine Neuheitsbehauptung. Das Repository wurde nicht verändert.

Diese Notiz ist als Begleitdokument zu Geminis zusammengefassten Schritten 1, 2 und 3.1–3.3 gedacht. Sie enthält die vollständigen mathematischen Herleitungen von ChatGPT, eine Präzisierung der von Gemini identifizierten Lücke, eine Einordnung des Gegenmodells und eine erneut ausgeführte, reproduzierbare Gegenprobe. Die Bezeichnungen (N1), (N2), (N3), (E2) sind lokale Namen dieser Notiz, keine schon vorhandenen Lean-Theoreme.

## 0. Ergebnis und Prüfstatus

1. **[Bereits in Lean bewiesen]** Die im Beweis von (E0) verwendete Summenabbildung $D_N^3\to J$ ist bei $D=0$ injektiv. Geminis ausdrücklich offengelassene Frage $\rho=0$ ist daher positiv entschieden. Der allgemeine Hilfssatz steht als `private theorem e0_triple` in `R328E0.lean`.
2. **[Neue Herleitung in Prosa]** Aus den Brent-Gleichungen, der Modulstruktur und $g=d=0$ folgen für sämtliche Syzygien zwei zusätzliche globale Identitäten (N1) und (N2). Sie koppeln $\pi$ an $\Theta$ und fehlen im reinen Modul-/Fasermodell.
3. **[Neuer Prosabeweis]** In Charakteristik ungleich 2 gilt unter denselben Voraussetzungen

   $$\boxed{6\dim D_N\leq \dim K'=r-3m.}\tag{E2}$$

   Genauer ist die quadratische Auswertungsabbildung $D_N\otimes P_2\to K'$ injektiv. Dies schließt das Tupel $(g,d,e,h_*,v,s)=(0,0,1,1,4,0)$ bei $m=12,r=59$ aus, **in diesem Defektregime und zunächst nur in Charakteristik ungleich 2**.
4. **[Neue notwendige Bedingung, kein Ausschluss]** In Charakteristik 2 muss jede quadratische Relation aus $D_N\otimes P_2$ reine Quadratterme haben. Für ihre Koeffizienten gilt eine zweite quadratische Gleichung mit den $b_i$ und auf $\Omega$ eine koordinatenweise Minorenbedingung.
5. **[Geminis Gegenmodell; konkrete Instanz rechnerisch bestätigt]** Das abstrakte Modell mit den Dimensionen $12\to23\to36$ erfüllt sogar die volle T7-Rangbedingung modulo $K'$. Es widerspricht (E2) nicht: Bereits an seinem Punkt $(1,2)$ ist eine Ergänzung durch eine Brent-kompatible Abbildung $\pi$ unmöglich, wenn $\operatorname{char}K\ne2$.

**Wichtig:** Die neuen Aussagen sind aus den vorhandenen formalisierten Sätzen in Prosa hergeleitet, nicht selbst in Lean formalisiert oder unabhängig begutachtet. Es wird weder $R(\langle3,2,12\rangle)\ge60$ noch $R(\langle3,2,13\rangle)\ge65$ behauptet. Auch werden nicht alle $g=d=0$-Restfälle ausgeschlossen.

---

## 1. Notation, Voraussetzungen und Ausgangslage

Alle Produkte von Vektoren in $K^r$ sind koordinatenweise. Betrachtet wird zunächst ein hypothetisches bilineares Verfahren der Länge $r$ für $\langle3,2,m\rangle$ über einem Körper $K$. Unter (SC) seien

$$
 a_0=1,\qquad a_i(t)=\alpha_t(e_{i0}),\qquad b_i(t)=\alpha_t(e_{i1}),\qquad i=0,1,2.
$$

Wir unterscheiden:

- $Y$: Indizes der Rang-eins-Formen $\alpha_t$;
- $\Omega$: komplementäre Menge der Rang-zwei-Formen;
- $\xi(t)=(a_1(t),a_2(t))$: Faserpunkt;
- $K^T\subseteq K^r$: Koordinatenunterraum der auf $T$ getragenen Vektoren, $\chi_T$ sein Indikator;
- $P_j=K[X,Y]_{\le j}$: formaler Polynomraum vom Totalgrad höchstens $j$ (hier sind $X,Y$ Polynomvariablen; die Indexmenge $Y$ ist davon zu unterscheiden);
- $J=\operatorname{span}\{q_k\}$ mit $\dim J=m$ und $\pi:J\to K^r$, $\pi(q_k)=p_k$; dies ist `Fam3.piJ`;
- $K'$: Kern der Ausgabeabbildung; $k=\dim K'=r-3m$;
- $K''=K'+a_1K'+a_2K'$;
- $H=D_N=\{h\in J:a_1h,a_2h\in J\}$, $n=\dim H$;
- $V_0=\{h\in H:a_1h,a_2h\in H\}$, $s=\dim V_0$, $v=n-s$;
- $J^3_0=\{(j_0,j_1,j_2)\in J^3:\sum_i a_i j_i=0\}$, $z=\dim J^3_0$;
- $\Theta(j)=\sum_i b_i j_i$, $Z=\Theta(J^3_0)$;
- $c_i=b_i-a_i b_0$ für $i=1,2$, $\omega_{12}=a_1b_2-a_2b_1=a_1c_2-a_2c_1$;
- $D=\{(u,w)\in K'\times K':(b_0u-w)|_Y=0\}$ und $p=\dim D$ (nicht zu verwechseln mit den Vektoren $p_k$);
- $U=K'\cap K^\Omega$;
- $g=\dim K'-\dim(JP_1)$ und $d=\dim K''-\dim K'-\dim J^3_0$.

Hier bezeichnet $JP_j$ den Spann der ausgewerteten Produkte $f(a_1,a_2)j$, $j\in J$, $f\in P_j$, nicht einen formalen Tensorproduktraum. Das formale Produkt $H\otimes P_j$ hat dagegen immer Dimension $n\dim P_j$.

Nach den Defektidentitäten aus `hebel-sol.md`, Zeilen 47–71, gilt mit $x=5r-24m$, $\delta=g+d$ und den dort definierten nichtnegativen Schlupfvariablen $e,h_*$:

$$
\begin{aligned}
z&=6m-r+g,\\
\dim K''&=3m+g+d,\\
n&=15m-3r+g+d+e,\\
h_*&=z-3n+s,\\
x&=v+g+2d+2e+h_*,\\
s&=\frac{3m-8x}{5}+2g+3d+3e+h_*.
\end{aligned}
$$

### 1.1. Rahmenwahl

Die bisherige Klassifikation bezieht sich auf einen Rahmen mit (SC), (SN2), (FE), (FB). Für die eigentlichen neuen Identitäten (N1)–(N3) und (E2) genügen (SC), (FE) und $g=d=0$; (FB) und (SN2) werden dort nicht zusätzlich benutzt.

Für ein Verfahren über einem unendlichen Körper mit nichtverschwindenden Formen $\alpha_t$ liefert `R328.frame_b0` einen Rahmen, der alle vier Eigenschaften gleichzeitig hat. Bei einer rangminimalen Zerlegung gibt es keine Nullsummanden. Der übliche Übergang zu einem unendlichen Erweiterungskörper erhält jede hypothetische Zerlegung der gegebenen Länge. **Die Defekte sind erst im gewählten Rahmen zu bestimmen.** Es wird nicht angenommen, dass $g,d,e$ oder andere Dimensionen unter beliebigem nachträglichen Rahmenwechsel invariant sind. Der in `R328.b0_change` korrigierte Quantor zu (SN1) bleibt vollständig berücksichtigt.

Für (E2) ist insbesondere kein erneuter Basiswechsel nötig. Die Charakteristik bleibt bei einer Körpererweiterung unverändert.

---

## 2. Modulstruktur und die vier Restfälle bei $g=d=0$

### 2.1. Träger- und Dimensionsidentität

**[Herleitung aus (K1), (K2), (D1), (T8), (FE)]** Für beliebige $m,r$ mit $d=0$ gilt nach (K1):

$$K''=K'\oplus Z,\qquad \dim Z=z,$$

und $K''$ ist ein Modul über $\mathcal A=K[a_1,a_2]$.

Für $j\in J^3_0$ gilt nach der Syzygienbedingung

$$\Theta(j)=c_1j_1+c_2j_2.$$

Weil $c_1=c_2=0$ auf $Y$, ist $Z\subseteq K^\Omega$. Dieser Schritt ist unabhängig von $m,r$ und steht bereits in `Fam.decomp_gen` als allgemeine Identität.

Nach (FE) liegt jede Faser ganz in $Y$ oder ganz in $\Omega$; auf einer Faser $T\subseteq\Omega$ sind die normierten Formen und daher alle $b_i$ konstant. Durch polynomiale Interpolation auf der endlichen Menge verschiedener Faserpunkte gehört $\chi_T$ zu $\mathcal A$. Aus (T8),

$$K^r=K''+b_0K',$$

folgt nach Multiplikation mit $\chi_T$:

$$
K^T=\chi_T K''+b_0\chi_T K'\subseteq K''.
$$

Im letzten Schritt werden die Modulstruktur, $K'\subseteq K''$ und die Konstanz von $b_0$ auf $T$ benutzt. Summieren über die Fasern in $\Omega$ liefert $K^\Omega\subseteq K''$.

Zusammen folgt

$$Z\subseteq K^\Omega\subseteq K''=K'\oplus Z$$

und damit exakt

$$\boxed{K^\Omega=U\oplus Z.}$$

Nach (D1) ist $p=2k-|Y|$, sodass $|\Omega|=r-2k+p=6m-r+p$. Wegen $z=6m-r+g$ erhält man

$$\boxed{\dim U=p-g.}$$

Aus (K2) folgt $p\le2g$ (bei $d=0$), aus (K3) $s\le2p$. Also

$$g\le p\le2g,\qquad s\le2p.$$

Weiter gilt $U\times U\subseteq D$; falls $p=2g$, stimmen die Dimensionen überein und somit $D=U\times U$.

Dies ist die allgemeine Fassung der früheren Faserrechnung. Die neuen Beweise dieser Notiz verwenden nur den Spezialfall $g=0$, nicht das Büschel-Lemma für $g=1$.

### 2.2. Konsequenzen bei $g=d=0$

Hier folgt $p=s=0$, also $D=0$, $V_0=0$ und $U=0$. Ferner

$$
\begin{gathered}
K'=JP_1,\qquad K''=JP_2,\\
K''=K'\oplus K^\Omega,\qquad Z=K^\Omega,\\
\Theta:J^3_0\xrightarrow{\sim}K^\Omega,\\
|Y|=2k,\qquad |\Omega|=6m-r.
\end{gathered}
$$

Setze $W_Y=K'|_Y$. Aus $Z\subseteq K^\Omega$ folgt $W_Y=K''|_Y$. Daher ist $W_Y$ unter Multiplikation mit allen $a_i$ stabil. Weil $U=0$, ist $K'\to W_Y$ ein Isomorphismus.

Aus $D=0$ folgt, dass $b_0W_Y\cap W_Y=0$ und die Multiplikation mit $b_0$ auf $W_Y$ injektiv ist: Andernfalls ließe sich ein nichtnulliges Paar in $D$ durch eindeutiges Heben nach $K'$ konstruieren. Da $|Y|=2\dim W_Y$, gilt

$$\boxed{K^Y=W_Y\oplus b_0W_Y.}\tag{G}$$

Geminis Graphdarstellung von $K'$ ist damit begründet. Auch die Geradezahl jeder $Y$-Faser folgt durch Projektion von (G) auf die Faser, da $W_Y$ faserstabil ist und $b_0$ mit diesen Projektionen kommutiert.

### 2.3. Numerische Restfälle

Die vorhandenen Untergrenzen lauten 59 bzw. 64. Zur Erreichung der Hopcroft–Kerr-Obergrenze müsste die jeweilige Länge 59 bzw. 64 ausgeschlossen werden. Im Teilregime $g=d=0$ ergibt sich:

| Größe | $m=12,r=59$ | $m=13,r=64$ |
|---|---:|---:|
| $x$ | 7 | 8 |
| $k=\dim K'$ | 23 | 25 |
| $\dim K''$ | 36 | 39 |
| $z=\lvert\Omega\rvert$ | 13 | 14 |
| $\lvert Y\rvert$ | 46 | 50 |

Mit $n=3+e$, $s=0$, $v=n$ und (E0), $3n\le m$, bleiben jeweils $e\in\{0,1\}$:

| $m$ | $r$ | $e$ | $n=v$ | $h_*=z-3n$ | $(g,d,e,h_*,v,s)$ |
|---:|---:|---:|---:|---:|---|
| 12 | 59 | 0 | 3 | 4 | $(0,0,0,4,3,0)$ |
| 12 | 59 | 1 | 4 | 1 | $(0,0,1,1,4,0)$ |
| 13 | 64 | 0 | 3 | 5 | $(0,0,0,5,3,0)$ |
| 13 | 64 | 1 | 4 | 2 | $(0,0,1,2,4,0)$ |

Dies bestätigt Geminis Bestandsaufnahme in Schritt 1. $D=0$ und $V_0=0$ erklären, warum die bisherigen Fälle (E1) und das eindimensionale Büschel-Argument aus Rang 328 nicht greifen.

---

## 3. Geminis offene Voraussetzung $\rho=0$ ist bereits formal abgesichert

**[Bereits in Lean bewiesen]** In `lean/YangBounds/R328E0.lean`, Zeilen 254–257, steht:

```lean
private theorem e0_triple (hs : Scaled alg)
    (hY : (Yset alg).card = 2 * finrank K (Kprime alg)) {h0 h1 h2 : Fin r → K}
    (hh0 : h0 ∈ f0N alg) (hh1 : h1 ∈ f0N alg) (hh2 : h2 ∈ f0N alg)
    (hsum : h0 + aVec alg 1 * h1 + aVec alg 2 * h2 = 0) : h0 = 0 ∧ h1 = 0 ∧ h2 = 0 := by
```

Dies ist genau die Injektivität der Abbildung

$$\mu_1:H^3\to J,\qquad (h_0,h_1,h_2)\longmapsto h_0+a_1h_1+a_2h_2.$$

In den Zeilen 347–355 wird der Hilfssatz im Beweis von `e0` benutzt, um die Injektivität der dortigen Summenabbildung `σ` nachzuweisen. Das Lemma ist `private`, also nicht als eigenständig importierbare öffentliche API verfügbar; sein Beweis ist aber bereits Bestandteil der formalisierten Bibliothek.

Daraus folgt ohne zusätzliche Vermutung

$$\boxed{HP_1=H\oplus a_1H\oplus a_2H,\qquad \rho=0.}$$

Insbesondere im Grenzfall $m=12,n=4$ gilt wegen $3n=m$:

$$J=HP_1,\qquad K'=HP_2,\qquad K''=HP_3.$$

Da $\dim(H\otimes P_2)=6n=24$ und $\dim K'=23$, hat die Auswertungsabbildung $H\otimes P_2\to K'$ einen eindimensionalen Kern. Geminis quadratische Relation existiert daher tatsächlich, sofern es ein solches Verfahren gibt.

### 3.1. Einordnung von Geminis Faserargument

Geminis Schritte 3.1 und 3.2 sind mit der obigen Struktur vereinbar. Für den Faserkern

$$
K_Q=\{j\in J^3_0:j_0+x_Qj_1+y_Qj_2=0\}
$$

folgt aus der Surjektivität $K'\to K^T$ auf einer Faser $T$ mit Punkt $Q$ die Abschätzung $\dim K_Q\ge |T|+2m-k=|T|+1$. Die Surjektivität folgt aus $K^T\subseteq K''=JP_2$ und der Tatsache, dass Auswertungen von Polynomen auf einer Faser skalar wirken.

Der Koszul-Raum ist das Bild der Abbildung

$$
\Psi:H^3\to J^3_0,\qquad
(h_1,h_2,h_3)\mapsto
(a_1h_1+a_2h_2,-h_1+a_2h_3,-h_2-a_1h_3).
$$

Aus $V_0=0$ folgt ihre Injektivität. Das Bild hat Dimension $3n$ und Kodimension $h_*$ in $J^3_0$. Sein $\Theta$-Bild besteht, bis auf ein gemeinsames Minuszeichen in der gewählten Konvention, aus

$$c_1H+c_2H+\omega_{12}H.$$

Geminis Schnittrechnung ergibt $\dim(K_Q\cap\operatorname{im}\Psi)=n+\rho_Q$, wobei $\rho_Q\le\rho=0$. Mit dem Dimensionssatz folgt $|T|\le n-1+h_*$. Für $m=12,n=4,h_*=1$ ist das $|T|\le4$. Diese Abschätzung allein erzeugt noch keinen Widerspruch. Das im Folgenden benutzte Brent-Argument umgeht die weitere Optimierung der Fasergrößen vollständig.

---

## 4. Neue Kopplung an die Brent-Gleichungen: (N1) und (N2)

**[Neue Herleitung in Prosa]** Sei ein tatsächliches Verfahren mit (SC), (FE) und $g=d=0$ gegeben. Wir verwenden die folgenden bereits formalisierten Brent-Identitäten für jedes $j\in J$ und $i=0,1,2$:

$$
\begin{aligned}
\pi(j)-b_0j&\in K',\tag{B1}\\
b_i\pi(j)&\in K',\tag{B2}\\
a_i\pi(j)-b_i j&\in K'.\tag{B3}
\end{aligned}
$$

Quelle: `Fam.brent_groups_gen` in `FamBrent.lean`, Zeilen 51–66; (B1) ist die Aussage für `kappa` bzw. (B3) mit $i=0$, weil $a_0=1$. Die Abbildung $\pi$ ist in `Fam3K3.lean` als `piJ` definiert.

**Behauptung:** Für jede Syzygie $j=(j_0,j_1,j_2)\in J^3_0$ gilt

$$\boxed{\sum_{i=0}^2 a_i\pi(j_i)=\sum_{i=0}^2 b_i j_i=\Theta(j).}\tag{N1}$$

und

$$\boxed{\sum_{i=0}^2 b_i\pi(j_i)=0.}\tag{N2}$$

**Beweis von (N1):** Setze $P=\sum_i a_i\pi(j_i)$. Wegen $\sum_i a_i j_i=0$ gilt

$$P=\sum_i a_i\bigl(\pi(j_i)-b_0j_i\bigr).$$

Nach (B1) und der Modulstruktur von $W_Y$ liegt $P|_Y\in W_Y$. Andererseits ist

$$b_0P=\sum_i a_i\bigl(b_0\pi(j_i)\bigr),$$

und nach (B2) gilt auch $(b_0P)|_Y\in W_Y$. Weil $P|_Y\in W_Y$, liegt $(b_0P)|_Y$ zugleich in $b_0W_Y$. Die direkte Summenzerlegung (G) erzwingt $(b_0P)|_Y=0$. Die Injektivität der Multiplikation mit $b_0$ auf $W_Y$ liefert $P|_Y=0$.

Nach (B3) ist $P-\Theta(j)\in K'$. Da auch $\Theta(j)|_Y=0$, ist

$$P-\Theta(j)\in K'\cap K^\Omega=U=0.$$

Damit ist (N1) bewiesen.

**Beweis von (N2):** Nach (B2) gilt $Q:=\sum_i b_i\pi(j_i)\in K'$. Auf $Y$ ist $b_i=a_i b_0$, also

$$Q|_Y=(b_0P)|_Y=0.$$

Erneut folgt $Q\in U=0$, somit (N2). $\square$

Beide Identitäten sind global, gelten für alle Syzygien und benötigen keine Einschränkung der Charakteristik. Sie verwenden Informationen über $\pi$, die Geminis abstraktes Modell aus Schritt 3.3 nicht enthält.

---

## 5. Die Konsequenz aus $D=0$: (N3)

**[Herleitung aus formalisiertem (D2)]** Für $\lambda=e_i$ (die $i$-te Richtung, $i=1,2$) und $h\in H$ besteht das Fehlerpaar $F_{e_i}(h)=(u_i(h),w_i(h))\in D$ aus

$$
\begin{aligned}
u_i(h)&=\pi(a_i h)-a_i\pi(h)+c_i h,\\
w_i(h)&=b_0\pi(a_i h)-b_i\pi(h).
\end{aligned}
$$

Die Identität aus (D2) lautet

$$b_0u_i(h)-w_i(h)=c_i\bigl(\pi(h)+b_0h\bigr).$$

Da $D=0$, sind $u_i(h)$ und $w_i(h)$ jeweils null. Somit

$$\pi(a_i h)=a_i\pi(h)-c_i h,$$

und

$$c_i\bigl(\pi(h)+b_0h\bigr)=0.$$

Auf $\Omega$ sind $c_1,c_2$ nicht gleichzeitig null. Koordinatenweise folgt dort

$$\pi(h)|_\Omega=-b_0h|_\Omega.$$

Einsetzen in die erste Gleichung liefert

$$\boxed{\pi(a_i h)|_\Omega=-b_i h|_\Omega\quad(i=0,1,2;\ h\in H).}\tag{N3}$$

Hier ist für $i=0$ die Gleichung $a_0=1$ zu verwenden. **(N3) ist nur auf $\Omega$ behauptet**, nicht auf ganz $K^r$. Das Minuszeichen ist wesentlich.

Quelle: `R328.d2` in `R328D.lean`, Zeilen 188–191, zusammen mit `Fl_fst` und `Fl_snd` in derselben Datei. Vergleich auch `R328E0.lean`, Hilfssatz `e0_F_zero`.

---

## 6. Neuer Satz (E2): quadratische Injektivität in Charakteristik ungleich 2

**[Neuer Prosabeweis, noch nicht formalisiert]**

### 6.1. Satzformulierung

Sei $K$ ein Körper mit $\operatorname{char}(K)\ne2$. Sei ein tatsächliches Verfahren für $\langle3,2,m\rangle$ der Länge $r$ mit (SC), (FE) und $g=d=0$ gegeben. Setze $H=D_N$. Dann ist die natürliche Auswertungsabbildung

$$\mu_2:H\otimes_K P_2\longrightarrow K',\qquad h\otimes f\longmapsto f(a_1,a_2)h$$

injektiv. Insbesondere

$$\boxed{6\dim D_N\le r-3m.}\tag{E2}$$

Die Abbildung ist wohldefiniert, weil $HP_1\subseteq J$, also $HP_2\subseteq JP_1=K'$.

### 6.2. Beweis

Sei $F\in H\otimes P_2$ eine quadratische Relation, also $\mu_2(F)=0$. Unter Homogenisierung mit einer formalen Variablen $X_0$ und anschließendem Setzen von $a_0=1$ lässt sich die Relation in Charakteristik ungleich 2 durch eine symmetrische Koeffizientenmatrix schreiben:

$$F(a)=\sum_{i,j=0}^2 a_i a_j h_{ij}=0,\qquad h_{ij}=h_{ji}\in H.$$

Die Diagonale enthält die Koeffizienten der reinen Quadrate (einschließlich der Konstante für $i=0$). Die gemischten Koeffizienten werden durch 2 geteilt und symmetrisch verteilt. Diese Darstellung ist auf der Ebene des formalen Polynoms eindeutig.

Definiere

$$j_i=\sum_{j=0}^2 a_jh_{ij}\in J.$$

Wegen $\sum_i a_i j_i=F(a)=0$ ist $j=(j_0,j_1,j_2)\in J^3_0$. Nun ergibt (N3) auf $\Omega$:

$$
\begin{aligned}
\left.\sum_i a_i\pi(j_i)\right|_\Omega
&=-\left.\sum_{i,j}a_i b_j h_{ij}\right|_\Omega\\
&=-\left.\sum_{i,j}b_i a_j h_{ij}\right|_\Omega\\
&=-\left.\sum_i b_i j_i\right|_\Omega\\
&=-\Theta(j)|_\Omega.
\end{aligned}
$$

Der zweite Schritt ist genau die Symmetrie $h_{ij}=h_{ji}$ (Vertauschen der beiden Summationsindizes).

Dagegen ergibt (N1) global $\sum_i a_i\pi(j_i)=\Theta(j)$. Folglich

$$2\Theta(j)|_\Omega=0.$$

Wegen $\operatorname{char}K\ne2$ und $\Theta(j)|_Y=0$ folgt $\Theta(j)=0$. Die Injektivität von $\Theta$ auf $J^3_0$ erzwingt $j=0$.

Für jedes $i$ gilt nun

$$h_{i0}+a_1h_{i1}+a_2h_{i2}=0,\qquad h_{ij}\in H.$$

Nach `e0_triple` bzw. der Injektivität von $\mu_1$ sind sämtliche $h_{ij}=0$. Also ist das formale Polynom $F=0$. Damit ist $\mu_2$ injektiv.

Da $\dim P_2=6$, folgt $6\dim H\le\dim K'$. $\square$

### 6.3. Konkrete Auswertung

| $m$ | $r$ | $e$ | $n$ | Bedingung (E2) | Resultat in Char. $\ne2$ |
|---:|---:|---:|---:|---|---|
| 12 | 59 | 0 | 3 | $18\le23$ | offen |
| 12 | 59 | 1 | 4 | $24\le23$ | ausgeschlossen |
| 13 | 64 | 0 | 3 | $18\le25$ | offen |
| 13 | 64 | 1 | 4 | $24\le25$ | offen |

In beiden Formaten ist $k=2m-1$. Daher impliziert (E2) hier

$$6n\le2m-1\quad\Longrightarrow\quad 3n\le m-1.$$

Das ist die von Gemini in Ansatz 2 gesuchte strikte Verschärfung von (E0), jedoch nur in Charakteristik ungleich 2 und im genannten Defektregime. Die Ganzzahligkeit ist wichtig: $6n\le2m-1$ bedeutet $3n\le m-\tfrac12$.

Für $m=13$ bleibt $3n\le12$ mit $n=4$ verträglich. Für alle Fälle mit $d>0$ oder $g>0$ beansprucht diese Herleitung keine Aussage.

---

## 7. Charakteristik 2: notwendige Form jeder quadratischen Relation

**[Neue Herleitung in Prosa; kein Widerspruch]** Die Identitäten (N1), (N2), (N3) und die Injektivität von $\mu_1$ gelten auch in Charakteristik 2. Der vorangehende Beweis scheitert nur beim Schluss aus $2\Theta(j)=0$; eine symmetrische Aufteilung gemischter Koeffizienten durch 2 ist ebenfalls nicht möglich.

### 7.1. Gemischte Koeffizienten verschwinden

Schreibe ein formales quadratisches Polynom in allgemeiner Form

$$F(a)=\sum_{i,j=0}^2 a_i a_j h_{ij}=0,\qquad h_{ij}\in H,$$

wobei die Matrix $(h_{ij})$ nicht notwendig symmetrisch ist (z.B. wähle für eine vorgegebene Relation eine obere Dreiecksmatrix). Setze wieder $j_i=\sum_j a_jh_{ij}$. Dann ist $j\in J^3_0$.

Aus (N1) und (N3) folgt auf $\Omega$

$$\sum_{i,j}(a_i b_j+b_i a_j)h_{ij}=0.$$

In Charakteristik 2 verschwinden die Diagonalterme. Gruppieren der beiden Einträge für jedes Paar $i<j$ ergibt

$$\sum_{i<j}(a_i b_j-a_j b_i)(h_{ij}+h_{ji})=0.$$

Diese Gleichung gilt global, weil sämtliche Minoren $a_i b_j-a_j b_i$ auf $Y$ verschwinden. Das linke Glied ist bis auf Vorzeichen das $\Theta$-Bild eines Koszul-Tripels aus $H^3$, mit Koeffizienten $h_{01}+h_{10},h_{02}+h_{20},h_{12}+h_{21}$. Wegen $V_0=0$ ist $\Psi$ injektiv, und $\Theta$ ist auf $J^3_0$ injektiv. Daher

$$h_{ij}+h_{ji}=0\quad(i<j).$$

Dies sind genau die gemischten Koeffizienten des formalen Polynoms. Jede hypothetische Relation besitzt somit die reine Quadratform

$$\boxed{h_0+a_1^2h_1+a_2^2h_2=0,\qquad h_0,h_1,h_2\in H.}\tag{C2a}$$

### 7.2. Die zweite Quadratform aus (N2)

Setze für eine solche Relation $j_i=a_i h_i$. Dann ist $j\in J^3_0$. Aus (N2) folgt $\sum_i b_i\pi(a_i h_i)=0$. Unter Verwendung von (N3) ergibt sich auf $\Omega$:

$$\sum_i b_i^2 h_i=0.$$

Auf $Y$ gilt ebenfalls $\sum_i b_i^2 h_i=b_0^2\sum_i a_i^2 h_i=0$, wegen $b_i=a_i b_0$ und (C2a). Damit ist die zweite Gleichung global bewiesen:

$$\boxed{b_0^2h_0+b_1^2h_1+b_2^2h_2=0.}\tag{C2b}$$

Diese Begründung auf $Y$ ist notwendig; (N3) selbst gilt dort nicht als behauptete Identität.

### 7.3. Punktweise Minorenbedingung

Für jedes $t\in\Omega$ sind die beiden Zeilen

$$A(t)=(1,a_1(t),a_2(t)),\qquad B(t)=(b_0(t),b_1(t),b_2(t))$$

linear unabhängig, da die Koeffizientenmatrix von $\alpha_t$ Rang 2 hat. In Charakteristik 2 bleiben die komponentenweise quadrierten Zeilen unabhängig: Ein nichtverschwindender $2\times2$-Minor wird zu seinem Quadrat. Ihr gemeinsamer Kern in $K^3$ ist eindimensional und wird durch die quadrierten Minoren aufgespannt. Somit gilt koordinatenweise

$$\boxed{
(h_0(t),h_1(t),h_2(t))
=\lambda_t\bigl(\omega_{12}(t)^2,c_2(t)^2,c_1(t)^2\bigr),\quad t\in\Omega,
}\tag{C2c}$$

mit einem Skalar $\lambda_t\in K$. Die üblichen Vorzeichen des Kreuzprodukts sind in Charakteristik 2 gleich. Die Bedingung betrifft die drei Koeffizientenvektoren der Relation; sie behauptet nicht, dass die $\lambda_t$ auf allen Fasern konstant sind oder dass das koordinatenweise Quadrat eines Vektors aus $H$ wieder in $H$ liegt.

### 7.4. Offene Aufgabe

Zu entscheiden ist, ob eine nichttriviale Relation (C2a)–(C2c) in einem tatsächlichen Verfahren mit $g=d=0$ möglich ist, insbesondere für $m=12,r=59,n=4$. Die vorhandene Injektivität von $\Theta$ auf Koszul-Syzygien genügt nicht unmittelbar, um eine Relation mit quadrierten Minoren zu eliminieren. Insbesondere wird keine Frobenius-Stabilität von $H$ angenommen.

Ein Ausschluss aller solchen Relationen würde (E2) auch in Charakteristik 2 liefern. Er ist in dieser Notiz nicht bewiesen.

---

## 8. Geminis Gegenmodell: was es zeigt und was nicht

Gemini hat in Schritt 3.3 eine abstrakte Konfiguration für das Tupel $m=12,r=59,g=d=p=s=0,n=4,e=1,h_*=1$ konstruiert. Die Idee ist ein Auswertungsraum auf 36 verschiedenen Punkten mit $V=K^4$ und genau einer quadratischen Relation

$$F(X,Y)=X^2e_1+Y^2e_2.$$

Die 13 $\Omega$-Punkte haben Einzelfasern, die 23 $Y$-Punkte werden als Zweierfasern verdoppelt. Die linearen Auswertungsformen $\ell_Q\in V^*$ erfüllen $\ell_Q(F(Q))=0$. Die Räume sind

$$
J=\operatorname{ev}(V\otimes P_1),\quad
K'=\operatorname{ev}(V\otimes P_2),\quad
K''=\operatorname{ev}(V\otimes P_3).
$$

Gemini begründet durch Blockrangrechnungen und generische Wahl der freien Punkte das Dimensionswachstum $12\to23\to36$, die Modulstruktur, $D=U=V_0=0$ und die Isomorphie $\Theta:J^3_0\to K^\Omega$. Die Konstruktion und der allgemeine Existenzbeweis sind im beigefügten Gemini-Dokument beschrieben. Die dortige Methode nutzt keinen tatsächlichen zweiten Eingabefaktor $p_k$ und keine vollständige Ausgabestruktur.

### 8.1. Präzisierung von FB und T15

**FB:** Geminis Wahl $b_0(i)=i$ für $i=1,\ldots,13$ ist in Charakteristik 5, 7 oder 11 nicht paarweise verschieden. Der allgemeine Existenzbeweis über unendlichen Körpern der Charakteristik ungleich 2 und 3 muss diese Wahl durch 13 beliebige paarweise verschiedene Körperelemente ersetzen. Das verändert weder die $c_i$ noch die für die Syzygien verwendeten Minoren, da $b_i=c_i+a_i b_0$ und $\Theta(j)=c_1j_1+c_2j_2$ für Syzygien gilt. Die Zweierfasern auf $Y$ bleiben unverändert. Damit ist der genannte lokale Fehler repariert.

**T15 (benutzte Injektivitätsfassung):** Sei $L\in P_1$ eine nichtnullige affine Linearform und $G\in V\otimes P_1$. Falls $L(a_1,a_2)\operatorname{ev}(G)=0$, gilt wegen des eindimensionalen Auswertungskerns in Grad 2 formal

$$LG=\alpha(X^2e_1+Y^2e_2).$$

Wäre $\alpha\ne0$ und $L$ nichtkonstant, müsste $L$ sowohl $X^2$ als auch $Y^2$ teilen, unmöglich in $K[X,Y]$. Für $\alpha=0$ folgt $G=0$, da $L\ne0$ und der Polynomring nullteilerfrei ist. Für konstantes $L\ne0$ folgt die Aussage direkt aus der Injektivität der Auswertung in Grad 1. Also ist Multiplikation mit $L(a_1,a_2)$ auf $J$ injektiv. Insbesondere sind $h,a_1h,a_2h$ für $h\in J\setminus\{0\}$ unabhängig. Das ist die in den hier betrachteten Argumenten benötigte Fassung. Die übliche Zuwachsfassung für nichtnullige Unterräume von $J$ folgt wie in `hebel-sol.md`, Zeile 41, über den Vektor mit minimalem letztem Nichtnullindex.

**Nicht behauptet:** Hierdurch sei die vollständige Yang-Normalisierung (SN2) für ein echtes Verfahren nachgewiesen. Das Gegenmodell ist keine Tensorzerlegung. Ein direkter Summenzerlegungs- oder Substitutionsbeweis aus Geminis Block B wird ebenfalls nicht behauptet.

### 8.2. Konkrete Unvereinbarkeit mit der Brent-Abbildung $\pi$

**[Herleitung]** Das Gegenmodell ist mit (N1) und (N3) nicht verträglich. Dazu genügt seine explizite Relation $F=X^2e_1+Y^2e_2$ mit der zugehörigen Syzygie

$$j=(0,a_1e_1,a_2e_2)\in J^3_0.$$

Hier bezeichnen $e_1,e_2$ zugleich ihre ausgewerteten Vektoren in $H$. Würde eine Brent-kompatible $\pi$ existieren, müsste (N3) liefern:

$$\left.\sum_i a_i\pi(j_i)\right|_\Omega
=-\left.(a_1 b_1 e_1+a_2 b_2 e_2)\right|_\Omega
=-\Theta(j)|_\Omega.$$

Nach (N1) ist dieselbe Summe aber gleich $+\Theta(j)$. Also müsste $2\Theta(j)|_\Omega=0$ gelten.

Betrachte den festen Punkt $Q=(1,2)\in C_\Omega$ der Gemini-Konstruktion. Dort gilt

$$a_1=1,\quad a_2=2,\quad c_1=1,\quad c_2=0,\quad \ell_Q(e_1)=-4,\quad\ell_Q(e_2)=1.$$

Somit

$$\Theta(j)(Q)=c_1a_1\ell_Q(e_1)+c_2a_2\ell_Q(e_2)=-4.$$

Die beiden Identitäten würden daher $-8=0$ erzwingen. Das ist in Charakteristik ungleich 2 unmöglich. Dieser Widerspruch ist unabhängig von der Wahl der freien $Y$-Punkte und der Werte von $b_0$.

**Diagnose:** Das Gegenmodell zeigt genau die Grenze der reduzierten Modul- und Faserstruktur. Es refutiert (E2) für echte Verfahren nicht, sondern zeigt, dass für (E2) zusätzliche Brent-Information nötig ist. Die Kopplung über $\pi$ liefert diese Information. Aus der abstrakten Existenz eines Modells folgt kein Verfahren der Länge 59 und auch kein Gegenbeispiel zur Hopcroft–Kerr-Vermutung.

---

## 9. Reproduzierbare rechnerische Gegenprobe über $\mathbb F_{101}$

**[Tatsächlich ausgeführt]** Das begleitende Skript `gemini_gegenmodell_pruefung.py` implementiert Geminis Auswertungsmodell mit den fest vorgegebenen 13 $\Omega$-Punkten und reproduzierbar gewählten 23 $Y$-Punkten. Es benutzt nur die Python-Standardbibliothek und modulare Gauß-Elimination mit Ganzzahlen. Der Lauf verwendet $\mathbb F_{101}$ und Seed 0. Die vollständige Ausgabe steht in `gemini_gegenmodell_pruefung_ausgabe.txt`.

Aufruf:

```bash
python gemini_gegenmodell_pruefung.py
```

Die freien $Y$-Punkte, in der Blockreihenfolge A (6), B (6), C (11, Kopplungspunkt zuletzt), sind:

```text
A: (50,98), (54,6), (34,66), (63,52), (39,62), (46,75)
B: (28,65), (18,37), (18,97), (13,80), (33,69), (91,78)
C: (19,40), (13,94), (10,88), (43,61), (72,13), (46,56),
   (41,79), (82,27), (71,62), (57,67), (34,8)
```

| Prüfgröße | Berechnet |
|---|---:|
| $\dim J$ | 12 |
| $\dim K'$ | 23 |
| $\dim K''$ | 36 |
| $\dim(K'\vert_Y)$ | 23 |
| $\dim D$ | 0 |
| $\dim U$ | 0 |
| $\dim(K''+b_0K')$ | 59 |
| $\dim JP_1$ | 23 |
| $\dim K'P_1$ | 36 |
| $\dim K''P_1$ | 36 |
| $\dim D_N$ | 4 |
| $\dim V_0$ | 0 |
| $\dim D_NP_1$ | 12 |
| $\dim J^3_0$ | 13 |
| $\dim\Theta(J^3_0)$ | 13 |
| $\dim\Theta(\operatorname{Kos}(D_N))$ | 12 |
| $\dim(K'+b_0J+b_1J+b_2J)$ | 59 |

Der Kern der Auswertung $V\otimes P_2\to K'$ wurde zusätzlich direkt berechnet: Er ist eindimensional, und $X^2e_1+Y^2e_2$ ist ein nichtnulliger Erzeuger. Auch $\Theta(J^3_0)|_Y=0$ wurde geprüft.

Besonders wichtig ist die letzte Tabellenzeile. Da $\dim K'=23$ und $3\dim J=36$, beweist diese Rechnung für die konkrete abstrakte Instanz, dass die 36 Produkte $b_iq_k$ modulo $K'$ linear unabhängig sind. Damit erfüllt das Modell sogar die volle lineare Rangbedingung aus (T7). **Auch T7 alleine beseitigt das Gegenmodell also nicht.**

Für die Syzygie aus Abschnitt 8.2 lautet die Ausgabe:

```text
Theta(eta)(1,2): 97 (= -4 mod 101)
2*Theta(eta)(1,2): 93 (= -8 mod 101)
All assertions passed. No pi or tensor decomposition constructed.
```

Alle berechneten Ränge bleiben bei Körpererweiterung erhalten. Die konkrete Instanz ist folglich auch ein abstraktes Gegenmodell über dem unendlichen Körper $\overline{\mathbb F}_{101}$. Der Test ist kein Beweis von Geminis allgemeinem Existenzsatz für jede Charakteristik und keine Prüfung der vollständigen (SN2) oder der Brent-Gleichungen; $\pi$ und eine Ausgabematrix wurden ausdrücklich nicht konstruiert.

---

## 10. Prüfauftrag und mögliche Weiterarbeit

### 10.1. Minimaler Auftrag an Claude

Ich empfehle zunächst eine isolierte Prüfung des folgenden Satzes, unabhängig von Geminis allgemeiner Konstruktion:

> Für jedes tatsächliche Verfahren mit (SC), (FE), $g=d=0$ und Charakteristik ungleich 2 ist die Auswertung $D_N\otimes_K P_2\to K'$ injektiv, insbesondere $6\dim D_N\le r-3m$.

Der Beweis benötigt folgende Schritte, die sich getrennt abgleichen lassen:

1. Aus (K1), (K2), (K3), (D1), (T8), (FE) folgt $D=0$, $U=0$ und die Stabilität von $W_Y$ samt direkter Summe (G).
2. Die Brent-Identitäten (B1)–(B3) liefern (N1) und (N2). Prüfen, dass jede Einschränkung auf $Y$ korrekt ist und kein unzulässiger Schluss aus der Modulstruktur von $K''$ auf die von $K'$ erfolgt; nur $W_Y=K'|_Y$ ist hier als Modul benötigt.
3. (D2) liefert (N3), mit dem Minuszeichen und ausschließlich auf $\Omega$.
4. Die symmetrische Koeffizientenmatrix einer quadratischen Relation erzeugt eine Syzygie. Nach (N1) und (N3) gilt $2\Theta(j)=0$. Die Injektivität von $\Theta$ und `e0_triple` schließen die Relation aus.

Für eine mögliche Lean-Formalisierung ist es vermutlich einfacher, nicht sofort mit formalen Polynom-Tensorprodukten zu arbeiten, sondern die Injektivität einer linearen Summenabbildung aus sechs Kopien von `f0N alg` zu zeigen. Die sechs Produkte sind $1,a_1,a_2,a_1^2,a_1a_2,a_2^2$. Als charakteristische Voraussetzung genügt $(2:K)\ne0$. Das private `e0_triple` müsste entweder als öffentliches Hilfslemma zugänglich gemacht oder lokal wiederverwendbar nachgebildet werden. Es wurde kein Lean-Code hierfür geschrieben oder getestet.

### 10.2. Präzise nächste Forschungsfrage

Wenn (E2) bestätigt ist, erscheint der Charakteristik-2-Fall als die unmittelbar anschließende Frage: Kann (C2a)–(C2c) zusammen mit der echten Brent-Struktur, $D=0$, $U=0$ und $\Theta:J^3_0\simeq K^\Omega$ eine nichttriviale reine Quadratform tragen? Ein entsprechender Ausschluss würde den Grenzfall $m=12,n=4$ charakteristikfrei beseitigen.

Für die übrigen Restfälle $n=3$ bei $m=12,13$ und $n=4$ bei $m=13$ wird ein zusätzlicher Ansatz benötigt, da (E2) numerisch keinen Widerspruch liefert. Die von Gemini vermuteten analogen Gegenmodelle für diese drei Tupel sind noch nicht konstruiert oder geprüft. Eine weitere Forschungsstufe oder externe Veröffentlichung wird mit dieser Notiz nicht ausgelöst.

---

## 11. Quellen und Verifikationsgrenzen

Repository-Basis: <https://github.com/Justus42/matmul-rank-n2m>. Die folgenden Dateien wurden über den GitHub-Zugriff gelesen; die Zeilennummern beziehen sich auf die in diesem Gespräch abgerufenen Fassungen. Die Links führen auf `main`; bei späteren Änderungen können sich Zeilennummern verschieben.

| Quelle | Relevante Stelle |
|---|---|
| [`FamBrent.lean`](https://github.com/Justus42/matmul-rank-n2m/blob/main/lean/YangBounds/FamBrent.lean#L51-L66) | 51–66: `brent_groups_gen`, (B1)–(B3), T7 |
| [`FamBrent.lean`](https://github.com/Justus42/matmul-rank-n2m/blob/main/lean/YangBounds/FamBrent.lean#L124-L133) | 124–133: `decomp_gen`, T8, Syzygienidentität, Injektivität und Disjunktheit |
| [`Fam3K1.lean`](https://github.com/Justus42/matmul-rank-n2m/blob/main/lean/YangBounds/Fam3K1.lean#L52) | 52 ff.: `k1`, Gleichheitsfall und Modulstruktur |
| [`Fam3K2.lean`](https://github.com/Justus42/matmul-rank-n2m/blob/main/lean/YangBounds/Fam3K2.lean#L39) | 39 ff.: `k2`, Faser-Dimensionsschranke |
| [`Fam3K3.lean`](https://github.com/Justus42/matmul-rank-n2m/blob/main/lean/YangBounds/Fam3K3.lean) | `piJ` und Zeile 123 ff.: `k3` |
| [`Fam3SatzK.lean`](https://github.com/Justus42/matmul-rank-n2m/blob/main/lean/YangBounds/Fam3SatzK.lean#L35) | 35 ff.: `satzK` |
| [`R328D.lean`](https://github.com/Justus42/matmul-rank-n2m/blob/main/lean/YangBounds/R328D.lean) | `d1` Z. 80, `d2` Z. 188, `d3` Z. 252, `d4` Z. 267 |
| [`R328E0.lean`](https://github.com/Justus42/matmul-rank-n2m/blob/main/lean/YangBounds/R328E0.lean#L254-L257) | 254–257: `e0_triple`; 327 ff. `e0`; 347–355 Injektivität |
| [`R328E1.lean`](https://github.com/Justus42/matmul-rank-n2m/blob/main/lean/YangBounds/R328E1.lean#L340) | 340 ff.: `e1` |
| [`R328Frame.lean`](https://github.com/Justus42/matmul-rank-n2m/blob/main/lean/YangBounds/R328Frame.lean#L193-L219) | 193–219: `b0_change` und `frame_b0` |
| [`R328Buendel.lean`](https://github.com/Justus42/matmul-rank-n2m/blob/main/lean/YangBounds/R328Buendel.lean#L79) | 79 ff.: `pencil`; Hintergrund, nicht Voraussetzung von (E2) |
| [`s12_328_bauplan.md`](https://github.com/Justus42/matmul-rank-n2m/blob/main/lean/prosa/s12_328_bauplan.md) | Abschnitte 6.2–6.3, insbesondere 5.1–5.9 |
| [`hebel-sol.md`](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/astra-erweiterung-6/openrouter/hebel-sol.md#L47-L77) | 47–77: Defektidentitäten und Budgets |
| [`ergebnisse/rang-328.md`](https://github.com/Justus42/matmul-rank-n2m/blob/main/ergebnisse/rang-328.md) | Abschnitt 3: D1–D4, E0, E1 und Büschel-Hauptfall |
| [`ergebnisse/schranke-familie.md`](https://github.com/Justus42/matmul-rank-n2m/blob/main/ergebnisse/schranke-familie.md) und [`schranke-familie-3.md`](https://github.com/Justus42/matmul-rank-n2m/blob/main/ergebnisse/schranke-familie-3.md) | Beste vorhandene Projektuntergrenzen 59 und 64 für die beiden Formate, Stand der zugrunde liegenden Notizen |

Die weitere unmittelbare Quelle ist der vom Nutzer im Chat vollständig wiedergegebene Gemini-Text (Schritte 1, 2 und 3.1–3.3). Diese Notiz soll zusammen mit dessen separat erstelltem Gesamtdokument geprüft werden. Der Gemini-Text wurde nicht als Repository-Datei vorausgesetzt.

**Nachprüfbarkeit:** Der Python-Lauf dieser Notiz wurde tatsächlich ausgeführt und alle Assertions waren erfolgreich. Die Beweise von (N1), (N2), (E2) und (C2a)–(C2c) sind neue Prosabeweise, noch nicht unabhängig oder maschinell geprüft. Die allgemeine Zariski-offene Konstruktion Geminis wurde eingeordnet und an einer konkreten Instanz getestet, aber nicht vollständig unabhängig formalisiert. Keine Literaturrecherche zur Neuheit, kein Anspruch auf einen neuen bestätigten Tensor-Rang-Satz, kein Eingriff in das GitHub-Repository.
