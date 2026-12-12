Außerhalb der Stufen, ungeprüft, kein Status.

# Pappus M7 – Warum Rang 38 statt 39?

**Ergebnis (hergeleitet und an einem Zeugen nachgerechnet, 12.12.2026):** Die Barriere in der abgegrenzten Zwei-Keim-Klasse hat eine symbolische Ursache. Die Bedingung $D_w=17$ erzwingt einen gemeinsamen vollständigen Zweierfächer und proportionale Gewichte auf den beiden identifizierten Termen. Jeder Keim stellt dann denselben Kreuztensor der gemeinsamen Zeilenpaare durch seine Q- und W-Erzeuger dar. Die Differenz dieser Darstellungen liefert eine nichttriviale Relation modulo W, mit sechs von null verschiedenen Q-Koeffizienten je Keim außerhalb der Überlappung. Das Argument benötigt keine Charakteristikannahme außer der Existenz der nicht entarteten Keime. Es erklärt beide in M7 geprüften Überlappungsmuster, nicht bloß die endlichen Messungen.

**Lesestand:** `Justus42/matmul-rank-n2m`, `main`, Commit [`1f70c57416761029d34a83b50acaeb0560bab826`](https://github.com/Justus42/matmul-rank-n2m/commit/1f70c57416761029d34a83b50acaeb0560bab826). Gelesen auf diesem Commit:

- [chatgpt-pappus-m7-r64.md](https://github.com/Justus42/matmul-rank-n2m/blob/1f70c57416761029d34a83b50acaeb0560bab826/erkundung/steigung-fuenf/pappus/chatgpt-pappus-m7-r64.md), §§2–4, ergänzend die Funktionen `local`, `block`, `cases` und die Rohausgabe;
- [claude/fable-pappus-mechanismus.md](https://github.com/Justus42/matmul-rank-n2m/blob/1f70c57416761029d34a83b50acaeb0560bab826/erkundung/steigung-fuenf/pappus/claude/fable-pappus-mechanismus.md), §§1–2 (insbesondere Satz 1–3 und die Vertreter der Familie);
- [codex-pappus-m7-symbolisch.md](https://github.com/Justus42/matmul-rank-n2m/blob/1f70c57416761029d34a83b50acaeb0560bab826/erkundung/steigung-fuenf/pappus/codex-pappus-m7-symbolisch.md), „Kopplung und Ergänzung“.

Nur Lesezugriff. Kein neuer Suchlauf, kein Lean, keine Repo-Änderung. Der konkrete Zeuge unten ist gezielt aus zwei Parametersätzen rekonstruiert, nicht aus einer gespeicherten Einzelzeugenliste entnommen.

## Hergeleitet

### 1. Was $D_w=17$ strukturell bedeutet

Schreibe $D_w$ für die Summe der Dimensionen der von den beiden vorgegebenen Gewichten erzwungenen lokalen Fächerrelationen (M7, §2.2); $D$ bleibt Fables tatsächliche Fächerdimension. Jeder Pappus-Achttermer besitzt neun farbige Punkte, darunter drei Punkte vom Grad zwei, und trägt ein überall auf seinem Träger nichtverschwindendes Gewicht. Vor der Identifikation gibt es insgesamt 18 lokale Gewichtsrestriktionen. An einem farbigen Punkt, der in beiden Keimen vorkommt, sinkt der Beitrag von 2 auf 1 genau dann, wenn die beiden dortigen Restriktionen proportional sind.

Eine solche Proportionalität verlangt Gleichheit der lokalen **formalen** Träger. Bei genau zwei gemeinsam identifizierten Termen $a,b$ und Mindestgrad zwei bedeutet das: Beide Keime haben dort genau den Fächer $\{a,b\}$; der Punkt hat in beiden Grad zwei. Die zwei Koeffizientenverhältnisse stimmen überein. Zwei verschiedene Terme eines nicht entarteten Keims haben höchstens einen gemeinsamen farbigen Punkt (sonst lägen ihre beiden Geraden auf derselben Geraden). Also kann höchstens ein solcher Abzug auftreten.

Folglich gilt in dieser Klasse

$$D_w=17\quad\Longleftrightarrow\quad\text{gemeinsamer vollständiger Zweierfächer mit proportionalen lokalen Gewichten}.\tag{1}$$

Das gilt auch bei geometrischem Schnitt drei, sofern der dritte Term in zwei getrennten formalen Zeilenpaaren geführt wird: Er kann nicht zum gemeinsamen formalen Träger beitragen. Es ist wichtig, nicht geometrische und formale Terme gleichzusetzen.

Normiere die zwei Gewichte durch je eine globale Skalierung und skaliere die rechten Zeilenpaare individuell, so dass jedes Gewicht auf seinem Träger den Wert 1 hat. Auf den beiden gemeinsamen Termen ist dies genau wegen der Proportionalität möglich. Es geht kein Fall durch die Normierung verloren. Im normierten M7-Code bedeutet dies $r=1$ für das relative Gewichtsverhältnis. Die Bezeichnung $r_t$ unten meint dagegen die erste rechte Zeile eines Terms.

### 2. Die symbolische Kreuztensor-Identität eines einzigen Keims

Wir stellen den gemeinsamen Zweierfächer zunächst in Farbe A an $A_2$ dar, mit den beiden Termen 20 und 21. Alle Indizes sind modulo 3, Term 22 fehlt. Sei $t,v\notin\{0,1\}$, $d=v-1$. Wir benutzen Fables Rahmen (Satz 3), hier vollständig ausgeschrieben. $g,h$ sind linke Spalten, $r,s$ rechte Zeilen; Tensorprodukte können als äußere Produkte gelesen werden.

| Term | $g$ | $h$ |
|---|---|---|
|00|$(1,0,0)$|$(0,1,0)$|
|01|$(-1,0,0)$|$(1,t,1)$|
|02|$(v(1-t),0,0)$|$(tv,tv,1)$|
|10|$(0,0,1)$|$(0,t,0)$|
|11|$(0,0,1-v)$|$(v,tv,v)$|
|12|$(0,0,-1)$|$(tv,tv,1)$|
|20|$(v,t+v-1,1)$|$(0,(t-1)(v-1),0)$|
|21|$(v,t+v-1,1)$|$(-1,-t,-1)$|

**Vorzeichen:** $q=g\otimes r$, $w_1=g\otimes s$, $w_2=h\otimes r$, $w_3=(g+h)\otimes(r-s)$, wie im M7-Code `block`. Die signierte zweite Eckzeile in Fable ist $-r$; das ändert den Fächerraum nicht, aber die W-Koeffizienten hier beziehen sich auf das positive $w_2$.

Die neun Zeilenrelationen sind

$$\sum_j s_{ij}=0,\qquad \sum_i r_{ij}=0,\qquad \sum_{i+j=k}(r_{ij}-s_{ij})=0,$$

jeweils nur über die vorhandenen acht Terme. Wähle im formalen Zeilenquotienten die acht freien Zeilen

$$ (x_1,\ldots,x_8)=(r_{10},r_{11},s_{11},r_{12},s_{12},r_{20},r_{21},s_{21}). $$

Auflösen der neun Fächerrelationen ergibt die folgende Tabelle. Sie ist zugleich ein elementarer Nachweis der Quotientendimension 8; jede Wahl der acht freien Zeilen erfüllt die neun Relationen, und alle übrigen Zeilen sind eindeutig bestimmt. Es ist keine Division nötig.

| Term | $r$ | $s$ |
|---|---|---|
|00|$-x_1-x_6$|$-x_1+x_4-x_5-x_6+x_7-x_8$|
|01|$-x_2-x_7$|$x_1-x_2+x_3+x_5-x_7$|
|02|$-x_4$|$x_2-x_3-x_4+x_6+x_8$|
|10|$x_1$|$-x_3-x_5$|
|11|$x_2$|$x_3$|
|12|$x_4$|$x_5$|
|20|$x_6$|$-x_8$|
|21|$x_7$|$x_8$|

Setze

$$X=h_{21}\otimes r_{20}-h_{20}\otimes r_{21}.\tag{2}$$

Insbesondere liegt X im Tensorraum der drei gemeinsamen freien Zeilen $x_6,x_7,x_8$. Es ist nicht einer der vier Erzeuger eines einzelnen Terms. Es gilt die folgende **explizite Identität** im Quotienten:

$$X=\sum_{k\in L_8}\bigl(a_k q_k+b_{k1}w_{k1}+b_{k2}w_{k2}+b_{k3}w_{k3}\bigr).\tag{3}$$

| Term | $a_k$ | $b_{k1}$ | $b_{k2}$ | $b_{k3}$ |
|---|---:|---:|---:|---:|
|00|$-td$|$(t-1)d$|$-td$|$(t-1)d$|
|01|$-d$|$d$|0|$d$|
|02|$-d/v$|0|$-d/v$|1|
|10|$d$|$-d$|0|0|
|11|$d/v$|$1/v$|$d/v$|$1/v$|
|12|$d/v$|0|0|$-d/(tv)$|
|20|0|$-1$|0|0|
|21|0|0|0|0|

**Kurze Nachrechnung ohne Suchcode.** Schreibe die rechte Seite als $\sum_k (G_k\otimes r_k+H_k\otimes s_k)$ mit

$$G_k=(a_k+b_{k3})g_k+(b_{k2}+b_{k3})h_k,\qquad H_k=(b_{k1}-b_{k3})g_k-b_{k3}h_k.$$

Setze die obige Zeilentabelle ein und sammle nach $x_1,\ldots,x_8$. Die acht linken Koeffizienten sind der Reihe nach

$$(-G_{00}-H_{00}+H_{01}+G_{10},\;-G_{01}-H_{01}+H_{02}+G_{11},\;H_{01}-H_{02}-H_{10}+H_{11},\;H_{00}-G_{02}-H_{02}+G_{12},$$
$$-H_{00}+H_{01}-H_{10}+H_{12},\;-G_{00}-H_{00}+H_{02}+G_{20},\;H_{00}-G_{01}-H_{01}+G_{21},\;-H_{00}+H_{02}-H_{20}+H_{21}).$$

Mit der Koeffiziententabelle und den Rahmen werden daraus

$$ (0,0,0,0,0,\;(-1,-t,-1),\;(0,-(t-1)d,0),\;0). $$

Dies ist genau $h_{21}\otimes x_6-h_{20}\otimes x_7$. Die Identität (3) ist damit eine Rechnung im universellen Ring $\mathbb Z[t,v,1/(tv)]$; ihre sechs exklusiven Q-Koeffizienten sind über jedem zulässigen Körper ungleich null. Ein RREF über rationale Funktionen wurde nur zum Auffinden der Tabelle verwendet, nicht als Spezialisierungsargument. Die direkte Identität vermeidet insbesondere das Problem, dass ein über $\mathbb Q(t,v)$ gewählter Pivot in Charakteristik zwei verschwinden könnte.

### 3. Lokales Ausschlusslemma

**Lemma (Zweierfächer-Kreuzrelation).** Sei K ein beliebiger Körper. Zwei nicht entartete Pappus-Achttermer der oben beschriebenen Familie (auch nach Umfärbung und projektiver Abbildung) tragen jeweils ein Gewicht mit vollem Träger. Sie besitzen genau zwei gemeinsame formale Terme a,b. Diese bilden einen vollständigen Zweierfächer an demselben farbigen Punkt in beiden Keimen. Die beiden Gewichte sind auf a,b proportional. Die gemeinsamen Terme verwenden dieselben linken Rahmen und rechten Zeilenpaare. Alle übrigen Terme der beiden Träger sind formal verschieden. Dann sind die Q-Erzeuger der Vereinigung modulo W linear abhängig, unabhängig von zusätzlichen rechten Zeilenrelationen und von weiteren Termen, die W vergrößern.

**Beweis für Farbe A.** Nach der Gewichtsnormalisierung gelten die neun Summenrelationen je Keim. In beiden Keimen kann man den Grad-zwei-Punkt als $A_2$ und die beiden Terme als 20,21 bezeichnen. Die drei Vektoren $g_{20}=g_{21},h_{20},h_{21}$ sind eine Basis des linken Raumes (die beiden Geraden sind verschieden). Wähle die beiden Projektivitäten bzw. die gemeinsamen Skalierungen der Rahmen so, dass die beiden gemeinsamen Rahmen in beiden Keimen buchstäblich dieselben sind und $g_{20}=g_{21}$ gilt. Die exklusiven linken Rahmen darf man für die Rechnung einzeln umskalieren: Das multipliziert alle vier Erzeuger des betreffenden Terms mit demselben Nichtnullskalar, ohne ihre Spannräume oder die Q-Unabhängigkeit zu ändern. Die gemeinsame Umstellung wird auf identifizierten Termen nur einmal vorgenommen.

Wende (3) in beiden Keimen an, mit ihren jeweiligen Parametern $(t_1,v_1)$ und $(t_2,v_2)$. Die beiden linken Seiten sind derselbe Kreuztensor X. Subtraktion liefert

$$\sum_{k\in L_8^{(1)}\setminus\{a,b\}} a_k(t_1,v_1)q_k^{(1)}-\sum_{k\in L_8^{(2)}\setminus\{a,b\}}a_k(t_2,v_2)q_k^{(2)}\in W.\tag{4}$$

Die gemeinsamen Q-Koeffizienten sind null, die zwölf übrigen ungleich null. Weil diese zwölf Terme paarweise formal verschieden sind, ist (4) eine nichttriviale Koeffizientenrelation. Jede weitere Quotientenbildung auf der rechten Seite erhält sie. Ebenso bleibt sie gültig, wenn W durch weitere Terme vergrößert wird. In Charakteristik zwei ist die Subtraktion eine Addition; keine der zwölf Koordinaten verschwindet dadurch. ∎

**Warum Umfärbung und andere Grad-zwei-Punkte erlaubt sind.** Nach Verschiebung der drei Indexmengen um die fehlende Zelle und einem Vorzeichenwechsel im C-Index ist die Inzidenzgleichung $i+j+k=0$ in $\mathbb Z/3$; die entfernte Kante ist $(0,0,0)$. Permutationen der drei Rollen und ein gleichzeitiger Vorzeichenwechsel der Indexmengen sind Automorphismen des abstrakten Achttermers. Sie ermöglichen die Wahl des gemeinsamen Punktes als $A_2$ und die gewünschte Reihenfolge der beiden Kanten. Dabei wird die signierte Dreierfamilie $(s,-r,r-s)$ je Term entsprechend permutiert. Aus ihren ersten beiden Komponenten lassen sich neue Zeilen $(r',s')$ durch eine invertierbare Zweiertransformation zurückgewinnen. Die linken Vertreter können durch Vorzeichen so gewählt werden, dass wieder $g'+h'$ der dritte Punkt ist. Die drei Eckelemente ändern dabei nur ihre Ordnung und Nichtnullfaktoren. Innerhalb des vierdimensionalen formalen Blockraums ist $q'$ wieder ein Komplement zu den drei Eckelementen, also modulo diesen ein Nichtnullvielfaches von q. Folglich ist (4) eine nichttriviale Relation auch in der ursprünglichen Farbkonvention. Diese Umstellung respektiert die identifizierten Terme und die beiden Gewichte.

Zur Vollständigkeit der Normalform nach einer solchen Umbenennung: Wähle $A_0=e_1,A_1=e_3,B_0=e_2$ (nicht kollinear, sonst würden 00 und 10 auf derselben Geraden liegen) und $C_0=e_1+e_2$. Die restliche Diagonalskalierung setzt $B_1=(1,t,1)$; der Schnitt der Geraden 01 und 10 ist $C_1=(0,t,1)$. Die verschiedenen Punkte und Geraden erzwingen $t\ne 0,1$. Aus 11 folgt $C_2=(v,tv,1)$, wobei die dritte Koordinate nicht null sein kann (sonst wäre 02 dieselbe Gerade wie 00). Verschiedenheit erzwingt $v\ne0,1$. Aus 02 und 12 folgt $B_2=(tv,tv,1)$, aus 20 und 21 folgt $A_2=(v,t+v-1,1)$. Damit erhält man genau die Familie aus §2, auch für eine umgefärbte Einbettung. Kein Schritt verwendet eine Division durch 2 oder 3. Die Indexarithmetik modulo 3 ist rein kombinatorisch.

### 4. Warum es exakt 38 ist (nicht nur höchstens 38)

Aus (1) gibt es 17 unabhängige erzwungene Fächerrelationen in dem 42-dimensionalen Koeffizientenraum der W-Erzeuger: lokale Restriktionen verschiedener farbiger Punkte haben disjunkte Koordinaten in diesem Koeffizientenraum, die beiden Restriktionen am gemeinsamen Zweierfächer zählen einmal. Also $\dim W\le42-17=25$. Aus (4) folgt $\dim(W+Q)\le25+13=38$.

Für die umgekehrte Ungleichung betrachten wir die reine Zweikeimkopplung mit rechtem Quotienten der vollen Dimension 13. Jeder einzelne Keim hat den formalen Zeilenquotienten $V_i$ der Dimension 8 aus §2. Der gemeinsame Unterraum $S_i\subset V_i$ der Zeilenpaare 20,21 hat Dimension 3: genau $s_{20}+s_{21}=0$, sonst sind $r_{20},r_{21},s_{21}$ frei. Der gesamte Quotient ist der Pushout

$$ V=(V_1\oplus V_2)/\{(s,-s):s\in S\},\qquad \dim V=8+8-3=13,$$

wobei $S$ die identifizierten $S_i$ bezeichnet. Dies folgt unmittelbar aus der Konstruktion mit den beiden Familien von Fächerrelationen und der Identifikation; eine weitere Zeilenrelation würde die Dimension unter 13 senken.

Setze $H=K^3$. Für einen einzelnen Keim ist $U_i=W_i+Q_i\subset H\otimes V_i$ eine Hyperebene der Dimension 23. Hier genügt der folgende Teil des Arguments von Fables Satz 3, den man direkt prüfen kann: Neun voneinander unabhängige Eckrelationen geben $\dim U_i\le23$. Eine Schlupfform $\Lambda$ muss die signierten Eckzeilen auf Vielfache der jeweiligen Geradennormalen abbilden. Am Grad-zwei-Punkt erzwingen zwei unabhängige Normalen den Wert null. An jedem Grad-drei-Punkt gibt es genau eine Normalenrelation bis auf Skalar, mit drei von null verschiedenen Koeffizienten. Die sechs Geraden mit je einem Grad-zwei-Punkt koppeln die sechs verbleibenden Skalare längs des zusammenhängenden Kreises $C_2-B_0-A_1-C_0-B_1-A_0-C_2$. Somit hat der Schlupfformraum Dimension höchstens 1, und eine nichttriviale Schlupfform ist an jedem Grad-drei-Fächer nicht null, sogar auf jeder seiner Eckzeilen. Zusammen mit $\dim U_i\le23$ folgt $\dim U_i=23$. Insbesondere ist $\Lambda_i$ auf $S_i$ nicht null: $r_{20}$ ist (bis auf Vorzeichen) eine Eckzeile am Grad-drei-Punkt $B_0$.

Der Kern der Abbildung $H\otimes(V_1\oplus V_2)\to H\otimes V$ hat Dimension 9 und besteht aus den Diagonaltensoren $(z,-z)$ über S. Er liegt nicht vollständig in $U_1\oplus U_2$, da $\Lambda_1$ auf $S_1$ nicht null ist. Sein Schnitt mit $U_1\oplus U_2$ hat daher Dimension höchstens 8. Also

$$\dim U\ge23+23-8=38.$$

Mit der oberen Schranke folgt $\dim U=38$. Aus der Q-Relation und $\dim W\le25$ folgt zugleich $\dim W=25$ und $\dim(U/W)=13$. Es gibt daher genau eine Q-Relation modulo W bis auf Skalierung, und (4) erzeugt sie. Auch ohne den Hyperebenen-Nachweis reicht (4) als Ausschluss eines zulässigen Kerns.

Der formale Wert $\sigma_{\rm formal}=3m-\dim W-\ell=0$ misst hier gerade **nicht** die tatsächliche Schlupfdimension. Richtig ist $\dim U^\perp=39-38=1$. Fables Satz 2 setzt für die Identifikation dieser beiden Größen die Q-Unabhängigkeit voraus; diese Voraussetzung versagt hier. Der Dimensionsverlust ist kein zusätzliches Gewicht, keine zweite Fächerrelation und kein Charakteristikphänomen, sondern die Kreuzrelation zwischen den beiden Darstellungen von X.

### 5. Positivkontrolle 69er und Vorabtest für vier Keime

**69er:** Codex identifiziert genau einen Term, 00 des ersten mit 01 des zweiten, mittels $T(x,y,z)=(x-z,-z,y-tz)$. Es gibt keinen gemeinsamen vollständigen Zweierfächer; die lokale Trägergleichheit aus (1) ist unmöglich. Daher bleiben 18 lokale Gewichtsrestriktionen (Rang 16 im formalen Zeilenraum), $\ell=15,m=14$. Die Kreuztensor-Konstruktion benötigt zwei gemeinsame Terme und ist nicht anwendbar. Die Positivkontrolle ist konsistent: Codex berichtet $\dim Q=15$, Farbränge 9,9,9 und Gesamtrang 42, symbolisch über $\mathbb Z[1/2]$ und $\mathbb F_2[t,1/(t(t+1))]$. Daraus folgt nicht, dass jede Ein-Term-Kopplung funktioniert; der Ausschluss ist nur bei seinem spezifischen Zweierfächer-Muster zwingend.

**Vorabtest (sicher unter expliziten Annahmen):** Vor einem Blockrangtest für vier Gewichte mit Pappus-Achtterm-Trägern jedes der sechs ungeordneten Gewichtspaare prüfen:

1. Haben die beiden Träger genau zwei gemeinsame **formale** Terme a,b?
2. Bilden a,b in beiden Trägern denselben vollständigen Zweierfächer an einem farbigen Punkt?
3. Gilt $\mu_a\nu_b-\mu_b\nu_a=0$, wobei beide Gewichte auf ihren jeweiligen Achtterm-Trägern überall nicht null sind?

Wenn alle drei Bedingungen erfüllt sind und die Keime nicht entartet sind, Kandidat verwerfen, bevor der Zeilenquotient oder der volle U-Rang gebildet wird. Die zwölf exklusiven Q-Koeffizienten in (4) bleiben als Koeffizienten über der globalen formalen Termmenge ungleich null. Ein drittes oder viertes Gewicht, zusätzliche Zeilenrelationen oder zusätzliche Terme können die Relation nicht beseitigen. Das gilt auch, wenn einige dieser zwölf Terme von weiteren Keimen mitbenutzt werden; ausgeschlossen ist nur, dass sie untereinander zusätzlich identifiziert werden und damit die Voraussetzungen des Tests ändern. Bei genau 29 Termen und gefordertem $\dim W=52$ (für $m=27$, $\sigma_{\rm formal}=0$) ergibt die Relation etwa $\dim U\le52+28=80<81$. Allgemeiner genügt die Q-Abhängigkeit, da die hier angestrebte Ergänzung Q-Unabhängigkeit verlangt.

Pseudocode (keine neue Suche ausgeführt):

```text
for every unordered pair (mu, nu) of retained Pappus weights:
    common = support(mu) intersect support(nu)
    if len(common) != 2: continue
    a, b = common
    for colored point c shared by a and b:
        if incident(c, support(mu)) == incident(c, support(nu)) == {a,b}:
            if mu[a]*nu[b] == mu[b]*nu[a]:
                reject("two-seed cross-tensor relation")
```

Das ist ein hinreichender, kein notwendiger Ausschluss. Der Test betrifft die **vorgegebenen** Gewichtsträger; er darf nicht allein aufgrund einer geometrischen Überlappung ohne die Gewichtsbedingung ausgelöst werden.

## Nachgerechnet

### 6. Repräsentativer Rang-38-Zeuge über GF(5)

Erster Keim $(t,v)=(2,2)$, zweiter Keim $(t,v)=(2,3)$, beide in der Tabelle aus §2. Auf den zweiten Keim wirkt über GF(5) die invertierbare Matrix

$$T=\begin{pmatrix}3&0&3\\0&3&1\\0&0&1\end{pmatrix}.$$

Die beiden Rahmen 20 und 21 stimmen danach exakt überein: $g_{20}=g_{21}=(2,3,1)$, $h_{20}=(0,1,0)$, $h_{21}=(4,3,4)$. Das geometrisch ebenfalls übereinstimmende Tripel 00 wird **nicht** identifiziert: seine zwei formalen Zeilenpaare bleiben getrennt. Dies ist die in M7 §2 zugelassene geometrische Schnitt-3-Klasse mit zwei tatsächlichen Identifikationen. Die drei geometrisch gemeinsamen normierten Tripel sind

```text
((1,4,3),(0,1,0),(1,2,3))   = 20
((1,4,3),(1,2,1),(1,1,0))   = 21
((1,0,0),(0,1,0),(1,1,0))   = 00 (getrennt)
```

Die Gewichte sind die beiden Achttermer-Indikatoren. Benutze die folgende Termreihenfolge (0-basiert):

```text
0 1 2 3 4 5 6 7 | 8  9  10 11 12 13
00 01 02 10 11 12 20 21 | 00' 01' 02' 10' 11' 12'
```

Die zweite Kopie benutzt 8,9,10,11,12,13,6,7. Die Rahmen des Zeugen (Restklassen modulo 5) lauten:

|Nr.|g|h|
|---:|---|---|
|0|1,0,0|0,1,0|
|1|4,0,0|1,2,1|
|2|3,0,0|4,4,1|
|3|0,0,1|0,2,0|
|4|0,0,4|2,4,2|
|5|0,0,4|4,4,1|
|6|2,3,1|0,1,0|
|7|2,3,1|4,3,4|
|8|3,0,0|0,3,0|
|9|2,0,0|1,2,1|
|10|1,0,0|1,4,1|
|11|3,1,1|0,1,0|
|12|4,3,3|3,1,3|
|13|2,4,4|1,4,1|

Die Rahmen sind nicht auf den ersten Nichtnulleintrag von g normiert, anders als in `block` des Suchcodes. Dies ist eine harmlose Umparametrisierung jedes Terms durch einen gemeinsamen Nichtnullfaktor von g,h; rechts verwenden wir dieselben formalen Zeilen. Sie ergibt dieselben Ränge. Die Tabelle ermöglicht die direkte Nachrechnung in meiner Konvention, ohne diese Faktoren zurückzurechnen.

Der konkrete nichttriviale Q-Koeffizientenvektor aus (4) ist

$$\boxed{(3,4,2,1,3,3,0,0,4,2,4,3,1,1)}\qquad\text{in }\mathbb F_5^{14}.$$

Die vollständige Relation ist $\sum a_k q_k+\sum_{i=1}^3\sum_k b_{ik}w_{ki}=0$ mit

```text
b1 = 1 1 0 4 3 0 0 0 3 3 0 2 3 0
b2 = 3 0 2 0 3 0 0 0 4 0 4 0 1 0
b3 = 1 1 1 0 3 1 0 0 3 3 4 0 3 2
```

Insbesondere $\sum a_k q_k=-\sum b_{ik}w_{ki}\in W$. Diese Zahlen sind einfach die Differenz der zwei Tabellen aus (3). Die kurze Rechnung im Zeilenquotienten ist: Setze in die Zeilentabelle aus §2 für Kopie 1 und 2 die jeweiligen freien Variablen ein, mit denselben drei gemeinsamen Variablen $x_6,x_7,x_8$. Nach (3) ergeben beide Seiten vor der Differenz denselben Vektor $(4,3,4)\otimes x_6-(0,1,0)\otimes x_7$. Die gemeinsame W-Koordinate für Term 20 hebt sich ebenfalls auf. Die Differenz ist null. Die sechs übrigen Q-Koeffizienten je Kopie sind nicht null, so dass die Relation nicht bloß eine Fächerrelation ist.

### 7. Gezielte rechnerische Kontrolle

Es wurde ausschließlich die obige Instanz (kein Durchlaufen weiterer Paare) mit exakter GF(5)-Arithmetik geprüft. Außerdem wurde die Identität (3) durch symbolisches Einsetzen in die universelle Zeilentabelle mit SymPy kontrolliert. Für die GF(5)-Instanz wurde die 18×28-Matrix der beiden Familien von Fächerrelationen aufgebaut, ein Quotientenkoordinatensystem gewählt und geprüft, dass die Matrix dieses annihiliert. Danach wurden die lokalen Fächerdimensionen, die Gewichtsrestriktionen und der Blockrang mit Gaußelimination modulo 5 bestimmt. Ergebnis:

```text
symbolic residual: 24 zeros; free rows [6, 8, 9, 10, 11, 12, 14, 15]
relation matrix rank 15 quotient check (28, 13) True
color ranks [9, 8, 8] W 25 U 38
a Matrix([[3, 4, 2, 1, 3, 3, 0, 0, 4, 2, 4, 3, 1, 1]]) b (Q+W=0) Matrix([[1, 1, 0, 4, 3, 0, 0, 0, 3, 3, 0, 2, 3, 0], [3, 0, 2, 0, 3, 0, 0, 0, 4, 0, 4, 0, 1, 0], [1, 1, 1, 0, 3, 1, 0, 0, 3, 3, 4, 0, 3, 2]])
concrete residual: 39 zeros
D_w 17 D_actual 17 dim M 2 min row pair rank 2
overlap {((1, 4, 3), (0, 1, 0), (1, 2, 3)), ((1, 4, 3), (1, 2, 1), (1, 1, 0)), ((1, 0, 0), (0, 1, 0), (1, 1, 0))}
```

Die konkreten Q- und W-Koeffizienten wurden im 39-dimensionalen Zielraum überprüft; alle 39 Residuen sind exakt null. Es ist damit ein Zeuge mit genau dem M7-Rangprofil $(14,13,17,17,2,2,1,9,8,8,25,38,2)$. Die oben verwendete Quotientenbasis kann auch ohne RREF erzeugt werden: fünf freie exklusive Zeilen je Keim und drei gemeinsame Zeilen gemäß der Tabelle in §2. Es wird keine neue Vollsuche oder neue Matrixmultiplikationszerlegung behauptet.

## Offen

### 8. Abdeckung und Grenzen

- **Charakteristiken:** Die Kreuzrelation und der Rangbeweis gelten über jedem Körper, in dem die beiden vorausgesetzten nicht entarteten Pappus-Keime existieren, insbesondere Charakteristik 0, 2, 3, 5, 7 sowie jede andere Charakteristik. Die Parameter brauchen $t,v\ne0,1$. Der symbolische Nachweis verwendet nur Nenner t und v in (3) und die nicht entarteten Rahmen; er ist nicht auf die gemessenen vier Körper beschränkt. Über GF(2) existiert diese Keimfamilie nicht; daraus folgt nichts über andere GF(2)-Kerne.
- **Überlappungsmuster:** Das Lemma umfasst genau zwei gemeinsame formale Terme mit gemeinsamem vollständigem Zweierfächer und proportionalen Gewichten. Damit sind sowohl geometrischer Schnitt 2 als auch geometrischer Schnitt 3 mit einem doppelt geführten Term abgedeckt, soweit $D_w=17$ gilt. Die reine Zweikeimkopplung hat unter der zusätzlichen Voraussetzung $m=13$ exakt Rang 38. Die 5.832 gemessenen Fälle sind eine Kontrolle, keine Grundlage für die universelle Aussage.
- **Nicht abgedeckt:** Gewichtsverhältnisse, die am gemeinsamen Zweierfächer nicht proportional sind; mehr als zwei identifizierte Terme; geänderte Gewichtsbasen, die nicht beide Pappus-Träger erhalten; andere Kernfamilien; und Vierkeim-Kandidaten ohne das ausgeschlossene Paarmuster. Insbesondere wird die separat behandelte Klasse „drei identifiziert plus ein freier Term“ aus M7 §5 nicht durch dieses Lemma analysiert. Ebenso wird nicht behauptet, dass sich aus dem Vorabtest ein vollständiger Ausschluss für vier Gewichte oder 29 Terme ergibt.
- **Status:** Die allgemeine Kreuztensor-Identität ist ausgeschrieben und symbolisch geprüft, der Rang-38-Zeuge exakt kontrolliert. Der Text ist noch unabhängig gegenzulesen, besonders die Normalisierungen beim Farbwechsel und die Verwendung des lokalen Tests in einer globalen Gewichtsbasis. Keine Lean-Formalisation. Keine Aussage, dass Rang 64 für $\langle3,2,13\rangle$ unmöglich wäre.

**Abbruch:** Ziel erreicht, keine zweite Suchstrategie und keine weitere Rechnung. Der direkte symbolische Ansatz liefert die gesuchte Relation und das lokale Lemma.
