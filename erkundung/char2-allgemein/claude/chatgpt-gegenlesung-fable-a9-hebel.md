Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung von `fable-a9-einheitlicher-hebel.md`

**übernommen (Quelle)** — Repo `Justus42/matmul-rank-n2m`, gelesener Commit von `main`: [`cf1d1cde852139a25dcc5d7adaac8641435c456e`](https://github.com/Justus42/matmul-rank-n2m/commit/cf1d1cde852139a25dcc5d7adaac8641435c456e).

| Kontrollpunkt | Urteil | Korrektur oder fehlender Satz |
|---|---|---|
| 1. (FL), einschließlich (EI) | trägt | Drei markierte Linien müssen ganz $U_L$ aufspannen; $a_L$ darf kein Y-Punkt sein. $\ell_L$ hat Grad **höchstens** eins. Nullstellen von $\psi_L$ nicht mit Nullstellen des ganzen $\Psi_L$ verwechseln. |
| 2. Unabhängigkeit und Fano | trägt | Die Zählung liefert $|S|\ge7$, bei Gleichheit die Fano-Inzidenz. Kubische Unisolvenz schließt eine Fano-Teilkonfiguration der Normalen **nicht** aus; exakte Kontrolle unten. |
| 3. (GA), Tabelle §2 | teilweise trägt | Für $q_\beta=6$ außerhalb des Fano-Falls richtig, insbesondere der Nebenbefund $r\le7$ bei (1,3). Für $q_\beta=7$ fehlt die Unabhängigkeit von acht Fernvektoren auch außerhalb des Fano-Falls. (GB) benötigt die entsprechenden Vorbehalte. |
| 4. (DET) | trägt, konditional | Sieben Paare aus $\Lambda$ müssen eine Basis von $U'$ bilden, nicht bloß sieben Fernvektoren unabhängig sein. Die führenden Koeffizienten und die Normierung der Determinante erklären den monischen Faktor $\kappa$. |
| 5. (F12-pol), (FK) | trägt, konditional | Formale Polynomidentität verwenden, nicht eine Auswertung an genügend vielen Elementen des Grundkörpers voraussetzen. Bei nichttrivialer Relation mit höchstens sechs Geraden ganz in $\Lambda$ folgt $\deg\widetilde\ell=1$ und ein gemeinsamer Spektralwert. Existenz eines solchen Relationsträgers bleibt offen. |

**hergeleitet (Prosa)** — Gesamturteil: (FL), (F12-pol), (DET) unter seiner Basisannahme und (FK) unter seiner Trägerannahme tragen im übernommenen SC/FE-Rahmen. Die Begründung von (GA) für die Singletonklasse (0,1) ist nicht vollständig; die Fano-Einschränkung genügt dafür nicht als bisheriger Nachweis. Die Gegenlesung liefert keinen neuen Ausschluss und behandelt keine weiteren Profile.

## 0. Lesestand und Abgrenzung

**übernommen (Quelle)** — Leseliste am oben angegebenen Commit. Pfade relativ zu `erkundung/char2-allgemein/`, außer `CLAUDE.md`:

| Kürzel | Datei | Umfang |
|---|---|---|
| — | `CLAUDE.md` | ganz |
| Auftrag | `claude/auftrag-chatgpt-gegenlesung-fable-a9-hebel.md` | ganz |
| F | `claude/fable-a9-einheitlicher-hebel.md` | ganz, Blob `64fe6e58b71dbea7be6a18748da145b9150fd555` |
| DQ | `chatgpt-a9-uomega7-defektgerade.md` | §§3, 5, 6 |
| PR | `claude/chatgpt-a9-profile.md` | §4.1 |
| OG | `claude/opus-gegenlesung-a9-profile.md` | §4 |
| KV | `claude/chatgpt-a9-korang-vier.md` | §1 |
| OKV | `claude/opus-gegenlesung-a9-korang-vier.md` | §§1, 2 |
| SÄ | `claude/chatgpt-a9-saettigung.md` | §0 (Rahmen) |
| KD | `claude/chatgpt-a9-korang-drei.md` | §0 für Notation und Anfang von §1 für den Lokalisierungsbegriff |

**hergeleitet (Prosa)** — Nur diese Dateien wurden geöffnet. Beim ersten Abschnittsabruf von OG wurde der Anfang von §4 verfehlt und anschließend gezielt nachgelesen; ein Teil von §3 sowie §5 und der Anfang von §6 war dabei zusätzlich sichtbar, wird aber nicht als Eingang benutzt. Bei KD wurde §0 zusätzlich zur zugelassenen §1-Notation mitgelesen. Keine gesperrte Datei geöffnet, keine Repository-Änderung. Die spezielle Lieferform (Justus legt die Datei ab) hat Vorrang vor den allgemeinen Commit-/PR-Anweisungen in `CLAUDE.md`. Automatisch eingeblendete frühere Gesprächsinhalte wurden nicht als zusätzliche mathematische Eingänge verwendet. Kein Fremdmodell, kein Subagent, kein Lean und keine Computersuche; die kleine Kubikkontrolle in §2 erfolgt exakt in Prosa.

**übernommen (Quelle)** — Wir übernehmen $\dim V=17$, $V_\infty=\ker\pi_0$ von Dimension acht, $D=\ker B=Fk$, $B=(\pi_0,\pi_0T,\pi_0N)$ und $k\ne0$. Hier und unten bedeutet $F$ in Formeln den Grundkörper (Charakteristik 2), nicht das Dateikürzel. $X_P=P^2\otimes G_P$ sind die direkten Blöcke mit $P_0=1$, $1\le\dim G_P\le2$, $G_P\subseteq(P^{[2]})^\perp$. $T,N$ sind blocktreu. Für $L\in\Omega$ gelten die Rohpfadform (KV2), die Lifts (KV5)/OKV §2 und die Normierung $a_{L,0}=1$. $\Lambda$ bezeichnet die nichtdefekten regulären Ω-Geraden, $r=|\Lambda|\le9$. Die zehn Normalen sind kubisch unisolvent. Der gemeinsame Rahmen, (A2)/(A3) und die Spektralbudgets werden übernommen, nicht nochmals aus Brent hergeleitet.

## 1. Kontrollpunkt 1: (FL) und (EI)

**hergeleitet (Prosa)** — Fixiere $L\in\Lambda$, unterdrücke L im Index und setze $\nu=n^{[2]}$. Aus DQ §3, Tabelle nach (C13), folgt: Eine nichtdefekte reguläre Gerade hat genau drei markierte Punkte $P_1,P_2,P_3$. Die drei markierten Vektoren $u_j=P_j^2\otimes\nu$ sind wegen der verschiedenen Blöcke unabhängig und liegen im dreidimensionalen $U_L$; folglich bilden sie eine Basis von $U_L$. Der Satz aus DQ §3.1 über den regulären Schnitt $U_L\cap X_L$ bestätigt dies. Man braucht dabei weder die Defektwurzelargumente für $\rho=1,2$ noch die Annahme genau einer defekten Geraden aus DQ §5.1. Benötigt wird aus §5.1 insbesondere der FE-Eingang $[a_L]$ ist kein Y-Punkt.

**hergeleitet (Prosa)** — Daher haben alle drei Markierungen eindeutige endliche, verschiedene Parameter $\beta_j$, und mit $a_0=1$ gilt

\[
 P_j=\frac{\beta_j a+b}{\beta_j+b_0},\qquad \beta_j+b_0\ne0.
\]

Die zweite Nichtnullbedingung folgt aus $P_{j,0}=1$, nicht aus einer angenommenen Defektwurzel. Mit $M(x)=x^2I+xT+N$ und $K_2(x)=M(x)k$ gibt (KV2)

\[
 h_L(x)=M(x)z_L=\lambda(xa+b)^2\otimes\nu.
\]

**Charakteristik 2:** Das Tensorquadrat ist $R^2=R\otimes R$, also mit den gemischten Tensoren; es ist nicht das koordinatenweise Quadrat $R^{[2]}$. An $x=\beta_j$ ist $h_L(\beta_j)=\lambda(\beta_j+b_0)^2u_j$. Die Interpolation lautet exakt

\[
 h_L(x)=\sum_j\kappa_j(x+\beta_k)(x+\beta_l)u_j,
 \qquad \kappa_j=\frac{\lambda(\beta_j+b_0)^2}{(\beta_j+\beta_k)(\beta_j+\beta_l)},
 \quad \{j,k,l\}=\{1,2,3\}.
\]

Alle Nenner und Zähler sind nichtnullig. Damit ist $\kappa_j\ne0$ unmittelbar kontrolliert. Die beiden Vektorpolynome vom Grad höchstens zwei stimmen an drei verschiedenen Werten überein; das genügt über jedem Körper. Das ist genau Fables Lagrange-Darstellung.

**hergeleitet (Prosa)** — Wegen Blocktreue ist der Koeffizient am Leitglied $x^2$ die jeweilige Komponente von $z_L$, also $\operatorname{pr}_{P_j}z_L=\kappa_j u_j$. Vergleich der Komponenten in $M(x)z_L$ und Division durch $\kappa_j$ liefert (EI) wörtlich. Für $x=\beta_k$ und $x=\beta_l$ hat $M(x)$ einen nichtnulligen Kernvektor am Block $P_j$; damit sind alle drei Markierungsparameter tatsächliche Spektralwerte der Begleitmatrix. Für die spätere Zählung ist wichtig: Die bei $\beta_j$ lokalisierte **Bildrichtung** liegt am Punkt $P_j$, während die beiden anderen Blöcke die zugehörigen **Eigenrichtungen** tragen. Beides ist nicht dasselbe.

**hergeleitet (Prosa)** — Der Fernvektor $\omega_L=h_L(b_0)$ ist nichtnullig. Sein erster Faktor $F_L=b_0a+b$ hat nullte Koordinate null (**Charakteristik 2**). $U_L\cap V_\infty=F\omega_L$: Die Kontraktion der drei Pfadbasisvektoren hat Rang zwei, denn die ersten beiden Kontraktionsrichtungen $a$ und $b+b_0a$ sind unabhängig. Der Fernvektor gehört zum Kern. Die drei Blockkoeffizienten von $\omega_L$ in der Lagrange-Darstellung sind nichtnullig, da $b_0$ von allen $\beta_j$ verschieden ist.

**hergeleitet (Prosa)** — Jetzt die Lifts. Nach (KV5) und OKV §2 gilt bei einem Index $i\in\{1,2\}$ mit $c_i=b_i+a_ib_0\ne0$

\[
 v_L=c_i^{-1}(A_i+a_iI)z_L+e k,\qquad
 \hat z_L=z_L+b_0v_L+e'k
\]

für feste $e,e'\in F$. Solch ein Index existiert wegen der Rahmenunabhängigkeit. Durch Multiplikation mit $M(x)$, unter Nutzung der Kommutation mit $A_i$, erhält man

\[
 \Psi_L(x)=h_L(x)+(x+b_0)c_i^{-1}(A_i+a_iI)h_L(x)
       +((x+b_0)e+e')K_2(x).
\]

**Charakteristik 2:** Die Pluszeichen gelten in der Liftrechnung, und $P_{j,i}+a_i=c_i/(\beta_j+b_0)$. Somit hat der $U_L$-Anteil die Komponente

\[
 \kappa_j(x+\beta_k)(x+\beta_l)
 \left(1+\frac{x+b_0}{\beta_j+b_0}\right)u_j
 =\frac{\kappa_j\prod_h(x+\beta_h)}{\beta_j+b_0}u_j.
\]

Der gemeinsame skalare Faktor kann ausgeklammert werden. Bei $x=b_0$ ergibt der $U_L$-Anteil genau $\omega_L$, und damit

\[
 \Psi_L(x)=\frac{\prod_h(x+\beta_h)}{\prod_h(b_0+\beta_h)}\,\omega_L
                +\ell_L(x)K_2(x),\qquad \deg\ell_L\le1.
\]

Das ist (FL); zugleich liefert der Vergleich der Leitkoeffizienten $v_L\equiv\omega_L/\prod_h(b_0+\beta_h)\pmod D$. Der Nachweis setzt nicht voraus, dass $K_2(\beta)=0$ an einem Markierungswert. Die Nullstellen der **skalaren Kubik** $\psi_L$ sind genau die drei Markierungswerte. Die Spezialisierung der Vektoridentität modulo $F K_2(\beta)$ kann weitere Nullstellen haben, wenn $\omega_L$ in diesem Raum liegt; das ganze $\Psi_L(\beta)$ muss umgekehrt an einer Markierung nicht null sein. Fables Satz über die Nullstellen ist deshalb auf $\psi_L$ zu beziehen.

**hergeleitet (Prosa)** — Urteil: trägt. Die genannten Eingänge aus DQ sind ausreichend, sofern wie in KV/OKV der allgemeine Rohrahmen samt Lifts übernommen wird.

## 2. Kontrollpunkt 2: Fernvektor-Unabhängigkeit und Fano

**hergeleitet (Prosa)** — Sei $S\subseteq\Lambda$ der Träger einer nichttrivialen Relation $\sum_{L\in S}c_L\omega_L=0$. Jeder der drei markierten Blöcke pro L erhält einen nichtnulligen Beitrag. An einem beteiligten Punkt P können ein Beitrag oder zwei Beiträge verschiedener Ω-Geraden nicht verschwinden: Bei zwei wären die Richtungen $\nu_L,\nu_{L'}$ proportional, was nach Frobeniusinjektivität in Charakteristik 2 dieselbe projektive Normale und somit dieselbe Gerade bedeuten würde. Also hat jeder beteiligte Punkt einen **markierten** Inzidenzgrad $d_P(S)\ge3$. Nach der kubischen Unisolvenz sind höchstens vier Ω-Geraden durch einen Punkt möglich; $d_P(S)\in\{3,4\}$.

**hergeleitet (Prosa)** — Setze $s=|S|$. Jede Gerade trägt genau drei Punkte, daher $\sum_P d_P(S)=3s$. Jedes Geradenpaar kann an höchstens einem Punkt mitgezählt werden. Aus $\binom d2\ge d$ für $d\in\{3,4\}$ folgt exakt

\[
 3s\le\sum_P\binom{d_P(S)}2\le\binom{s}2,
 \qquad s\ge7.
\]

Bei $s=7$ herrscht beidseitig Gleichheit: alle beteiligten Punkte haben Grad drei, es gibt sieben Punkte, jedes Geradenpaar trifft sich an genau einem der sieben markierten Punkte. Die duale Paarzählung zeigt auch, dass jedes Paar dieser sieben Punkte auf einer der sieben Geraden liegt. Dies ist die Fano-Inzidenz. Folglich sind je bis zu sechs Fernvektoren unabhängig. Bei sieben Vektoren ist eine Abhängigkeit nur bei einer Fano-Teilkonfiguration möglich; eine solche Teilkonfiguration allein ist damit noch nicht hinreichend für eine konkrete Vektorrelation.

**hergeleitet (Prosa)** — Exakte Kontrolle der kubischen Unisolvenz: Die sieben Standardnormalen der Fano-Ebene sind die sieben von null verschiedenen Vektoren aus $\mathbb F_2^3$, projektiv aufgefasst. Auf ihnen stimmen die Kubikmonome $X^3,Y^3,Z^3,X^2Y,X^2Z,Y^2Z,XYZ$ mit den sieben quadratfreien Monomen der nichtleeren Teilmengen von $\{X,Y,Z\}$ überein. Ordnet man Zeilen und Spalten nach den entsprechenden Teilmengen, erhält man die Matrix der Teilmengeninklusion, dreieckig mit Diagonale eins. Ihr Rang ist sieben, auch nach Körpererweiterung. Eine projektive Koordinatentransformation oder Skalierung der Normalen ändert diesen Rang nicht.

**hergeleitet (Prosa)** — Sogar die Erweiterbarkeit zu zehn kubisch unisolventen Normalen lässt sich ohne Suche kontrollieren. Der Kern der sieben Fano-Auswertungen ist dreidimensional und hat die Basis

\[
 X^2Y+XY^2,\quad X^2Z+XZ^2,\quad Y^2Z+YZ^2.
\]

Über $\mathbb F_4$ mit $\alpha^2+\alpha+1=0$ ergänze die Normalen $(1,\alpha,0),(1,0,\alpha),(0,1,\alpha)$. Die Auswertung dieser drei Kubiken an den drei neuen Punkten ist diagonal mit Eintrag $\alpha+\alpha^2=1$. Also hat die gesamte Auswertungsmatrix der zehn Normalen Rang zehn. **Charakteristik 2:** Die drei Kernkubiken und die Rechnung über $\mathbb F_4$ verwenden die Pluszeichen ausdrücklich. Das beantwortet nur die Unisolvenzfrage; es ist kein SC/FE-Modell und realisiert keine Fernvektorrelation, keine Operatoren und keine affine Blockzerlegung.

**hergeleitet (Prosa)** — Urteil: trägt. Der Fano-Vorbehalt lässt sich nicht durch die kubische Unisolvenz der Normalen allein streichen.

## 3. Kontrollpunkt 3: (GA) für die großen Fehlerdimensionen und die Zeile (1,3)

**hergeleitet (Prosa)** — Die Identität $q_\beta=8-2\delta_\beta-\varepsilon_\beta$ folgt durch Rang-Nullität aus $\dim\operatorname{im}M(\beta)=17-m_\beta$ und $\operatorname{rk}\pi_0 M(\beta)=9-\delta_\beta$. Wenn $\beta$ kein Markierungswert von $L\in\Lambda$ ist, hat (EI) an jedem der drei markierten Blöcke einen nichtnulligen Faktor. Also liegt jede Komponente von $\omega_L$ im entsprechenden lokalen Bild von $M(\beta)$; da $\pi_0\omega_L=0$, liegt der ganze Vektor in $Q_\beta=\operatorname{im}M(\beta)\cap V_\infty$. Dieser Teil des Arguments trägt unabhängig von $\delta_\beta$.

**hergeleitet (Prosa)** — Sei $s_\beta=r-N_\beta^\Lambda$ die Zahl der Geraden aus $\Lambda$, die β nicht markieren. (GA) ist die Schranke $s_\beta\le q_\beta$. Für $q_\beta\le5$ folgt sie, denn andernfalls lägen $q_\beta+1\le6$ unabhängige Fernvektoren in einem $q_\beta$-dimensionalen Raum. Für $q_\beta=6$ genügt, dass unter diesen nichtmarkierenden Geraden keine Fano-Siebenerteilkonfiguration vorkommt; dann sind je sieben ihrer Fernvektoren unabhängig. Insbesondere trägt (GA) für (1,3) außerhalb des Fano-Falls.

**offen** — Für (0,1) ist $q_\beta=7$. Hier verlangt der gleiche Schluss die Unabhängigkeit von **acht** Fernvektoren, nicht nur sieben. Das Argument aus §2 schließt eine Relation mit minimalem Träger acht auch bei Abwesenheit einer Fano-Teilkonfiguration nicht aus. Zur Kontrolle der Reichweite der Zählung: Bei einem Träger der Größe acht hätten die Grade die Form $3a+4b=24$ und $3a+6b\le28$. Daraus folgt $b=0,a=8$; die Zahlen liefern keinen Widerspruch. Das sind nur notwendige Inzidenzzahlen, keine Existenzbehauptung. Der genau fehlende Schritt für Fables (GA) bei $q_\beta=7$ ist: Jede Auswahl von acht nichtmarkierenden Geraden aus $\Lambda$ hat unabhängige Fernvektoren, sofern keine Fano-Teilkonfiguration vorliegt (oder eine andere Herleitung von $s_\beta\le7$). Ob das im vollständigen Rahmen gilt, bleibt hier unentschieden. Für $r\le7$ ist die Schranke trivial. Die Formulierung „gilt außerhalb des Fano-Falls“ für beide Klassen ist in der jetzigen Herleitung zu beschränken.

**hergeleitet (Prosa)** — Nebenbefund (1,3): Aus der in KV §1.1 benutzten (P1)-Produktrangaussage, angewandt auf $\delta=1,m=3$, folgt, dass die drei Produktformen eine Basis bilden. Da der zweite Faktor eindimensional ist, sind ihre drei Punktrichtungen unabhängig; insbesondere liegen sie an drei verschiedenen Punkten, jeder mit lokaler β-Multiplizität eins. Nach (EI) benötigt jede bei β markierte Gerade aus $\Lambda$ zwei verschiedene β-Eigenblöcke. Jeder dieser drei Blöcke hat einen eindimensionalen β-Kern und kann höchstens eine der benötigten Geradenrichtungen aufnehmen (verschiedene quadrierte Normalen sind nicht proportional). Somit $2N_\beta^\Lambda\le3$, also $N_\beta^\Lambda\le1$. Außerhalb des Fano-Falls liefert (GA) $r-6\le N_\beta^\Lambda\le1$, daher tatsächlich $r\le7$. Dieser Schluss ist je Klasse und verwendet keine Annahme über das Referenzprofil.

**hergeleitet (Prosa)** — Konsequenz für die in F §1 angeführte Summenform (GB): Die Gleichung $\sum_\beta N_\beta^\Lambda=3r$ ist richtig, da jede Gerade aus $\Lambda$ genau drei verschiedene Spektralwerte markiert. Die Ungleichung $\sum_\beta\max(0,r-q_\beta)\le3r$ darf aber nur verwendet werden, soweit (GA) für alle Summanden gilt. Für $r\ge7$ und $q_\beta\le7$ ist die angegebenenfalls resultierende Rechnung $\sum_\beta(r-q_\beta)=23-n(8-r)$ korrekt. Der Schluss bei $r=9$ auf $n\le4$ bleibt damit an die fehlende bzw. Fano-bedingte Unabhängigkeitsaussage gebunden; er ist keine vorbehaltlose Folgerung. Kein weiterer Tabellenfall wird hier untersucht.

**hergeleitet (Prosa)** — Urteil: q=6 und die angefragte (1,3)-Zeile tragen mit dem genannten Vorbehalt; q=7 nicht aus dem vorliegenden Argument entschieden.

## 4. Kontrollpunkt 4: (DET)

**übernommen (Quelle)** — PR §4.1 und OG §4: Sind sieben Ω-Paare eine Basis von $U'$, so ist $(v_1,\ldots,v_7,k)$ eine Basis von $V_\infty$. Die zugehörige Polynommatrix $\mathrm{Dmat}=[\Psi_1,\ldots,\Psi_7,K_2]$ hat Spaltengrade $(3,\ldots,3,2)$, führende Koeffizientenmatrix I in dieser Basis, und (A3) gibt

\[
 \det\mathrm{Dmat}(x)=(x+\beta_*)\prod_\beta(x+\beta)^{2\delta_\beta}.
\]

Für die Gleichheit in (A2) wird das Aufspannen aller 18 gepaarten Y-Koordinaten wie in OG §4 benötigt; sie wird hier übernommen. **Charakteristik 2:** $x-\beta=x+\beta$.

**hergeleitet (Prosa)** — Nehme ausdrücklich an, die sieben Basispaare stammen von Geraden $L_j\in\Lambda$. Schreibe $d_j=\prod_i(b_{L_j,0}+\beta_{j,i})\ne0$ und $w_j=\omega_{L_j}/d_j$. (FL) liefert $v_j=w_j+\ell_{j,1} k$ aus dem Leitkoeffizienten; deshalb ist $(w_1,\ldots,w_7,k)$ eine Basis von $V_\infty$, und der Basiswechsel hat Determinante eins. Subtraktion der polynomialen Vielfachen $\ell_j(x)$ der letzten Spalte (in Charakteristik 2 Addition) erhält die Determinante und lässt $\prod_i(x+\beta_{j,i})w_j$ als j-te Spalte übrig. Sei $\kappa(x)$ die Koeffizientenfunktion von $K_2(x)$ im eindimensionalen Quotienten $V_\infty/\langle w_j\rangle$ bezüglich der Klasse von k. Da $K_2(x)=x^2k+xTk+Nk$, ist $\kappa$ monisch vom Grad zwei. Die Determinante ist daher genau

\[
 \kappa(x)\prod_{j=1}^7\prod_{i=1}^3(x+\beta_{j,i}).
\]

Damit trägt (DET) einschließlich der Normierung: Bei Verwendung der unskalierten $\omega_j$ ist der konstante Determinantenfaktor zu berücksichtigen; die obige Wahl von $w_j$ macht ihn eins. Die Quotienten nach $\langle w_j\rangle$ und $\langle\omega_j\rangle$ sind dieselben. Aus (A3) folgt, dass $\kappa$ vollständig über den tatsächlichen Spektralwerten zerfällt und die Anzahl der sieben Geraden, auf denen β markiert ist, $2\delta_\beta+\varepsilon_\beta-\operatorname{mult}_\kappa(\beta)$ beträgt. Jede einzelne Gerade liefert einen Wert höchstens einmal. Die Summe der Multiplizitäten von $\kappa$ ist zwei. Diese Einzelaussage ist stärker als die bloße Gesamtgradgleichung $23=23$.

**offen** — Die Basisannahme ist substanziell: $r\ge7$ ist notwendig, aber nicht hinreichend. Man braucht Rang sieben der Ω-Paare aus $\Lambda$, gleichwertig Rang sieben der entsprechenden $\omega_L$ **modulo D** (Leitkoeffizient aus FL, $Bv_L=(0,q_L,p_L)$). Sieben im ganzen $V_\infty$ unabhängige $\omega_L$ genügen nicht, wenn ihr Spann k enthält. Fable behauptet die Existenz einer solchen Basis nicht; sie folgt auch nicht aus dem Unabhängigkeitsargument für höchstens sechs Vektoren. Ohne sie liefert (DET) keinen Faktorensatz für sieben ausgewählte Geraden.

**hergeleitet (Prosa)** — Urteil: trägt unter der ausdrücklich genannten Basisannahme.

## 5. Kontrollpunkt 5: (F12-pol) und (FK)

**hergeleitet (Prosa)** — Für jede konstante Paarrelation $\sum_L c_L(q_L,p_L)=0$ gilt nach den Liftbildern $Bv_L=(0,q_L,p_L)$, $B\hat z_L=(q_L,p_L,0)$:

\[
 \sum_L c_Lv_L=d_1k,\qquad \sum_L c_L\hat z_L=d_0k
\]

für feste Skalare $d_1,d_0\in F$. Multiplikation mit dem Polynomoperator $M(x)$ ergibt (F12-pol) als Identität in $V[x]$, nicht nur als Gleichheit an den Spektralwerten. Hier wird weder eine Defektwurzel noch eine Sättigung einer einzelnen Klasse benötigt.

**hergeleitet (Prosa)** — Sei jetzt $c\ne0$, sein Träger $S\subseteq\Lambda$ und $|S|\le6$. Einsetzen von (FL) ergibt exakt

\[
 \sum_{L\in S}c_L\psi_L(x)\omega_L
  =\widetilde\ell(x)K_2(x),\qquad
 \widetilde\ell(x)=d_1x+d_0-\sum_{L\in S}c_L\ell_L(x),\quad
 \deg\widetilde\ell\le1.
\]

In Charakteristik 2 kann das Minus als Plus geschrieben werden. Nach Kontrollpunkt 2 sind die $\omega_L$ unabhängig. Links ist der Leitkoeffizient $\sum_{L\in S}(c_L/d_L)\omega_L$ mit $d_L=\prod_j(b_{L,0}+\beta_{L,j})\ne0$ nichtnullig. Die linke Seite hat also exakt Grad drei. Rechts hat $K_2$ wegen $k\ne0$ exakt Grad zwei. Daraus folgen gleichzeitig $\widetilde\ell\ne0$ und $\deg\widetilde\ell=1$; der Schritt ist korrekt, ohne Argument über eine Anzahl von Spezialisierungen.

**hergeleitet (Prosa)** — Setze $S_\omega=\langle\omega_L:L\in S\rangle$. Im Quotienten $(V/S_\omega)[x]$ ergibt die Identität $\widetilde\ell(x)\overline{K_2(x)}=0$. Multiplikation mit einem nichtnulligen Skalarpolynom ist auf einem Vektorpolynomraum injektiv (koeffizientenweise in einer Basis); daher $\overline{K_2(x)}=0$. Somit $k,Tk,Nk\in S_\omega$. Dies ersetzt den Satz in Fable §4 „für mehr als drei Werte x“ durch ein formal gültiges Argument auch über kleinen endlichen Körpern.

**hergeleitet (Prosa)** — Schreibe nun $K_2(x)=\sum_{L\in S}\theta_L(x)\omega_L$ mit $\deg\theta_L\le2$. Wegen Unabhängigkeit gilt $c_L\psi_L=\widetilde\ell\theta_L$ für jedes L im Träger. Das lineare Polynom $\widetilde\ell$ hat eine Nullstelle $\beta_0\in F$. Da $c_L\ne0$, ist $\psi_L(\beta_0)=0$ für jede dieser Geraden. Nach (FL)/(EI) ist $\beta_0$ also ein gemeinsamer Markierungsparameter und tatsächlicher Spektralwert. Vergleich der Leitkoeffizienten liefert $k=\sum_{L\in S}c'_L\omega_L$ mit $c'_L=(c_L/d_L)/\operatorname{lc}(\widetilde\ell)\ne0$. Daraus folgt die behauptete Trägerinklusion für K in die Vereinigung der markierten Blockpunkte. Gleichheit der Träger ist wegen möglicher Auslöschung nicht behauptet und nicht nötig. Insbesondere ist der gemeinsame Spektralwert nicht automatisch eine Defektwurzel von $K_2$.

**offen** — Die Herleitung benötigt eine nichttriviale Paarrelation mit Träger ganz in $\Lambda$ und höchstens sechs Elementen. Weder die Existenz einer solchen Relation noch ein Ersatz von (FL) für die anderen Geraden ist in Fable §4 vorhanden. Beides bleibt außerhalb dieser Gegenlesung.

**hergeleitet (Prosa)** — Urteil: (F12-pol) und (FK) tragen unter den jeweiligen Voraussetzungen. Die Korrektur des Auswertungsarguments ist rein formal; kein neuer geometrischer oder spektraler Ansatz wird damit eingeführt.

## 6. Bilanz und Abbruch

**hergeleitet (Prosa)** — Für den vorgesehenen Folgeauftrag sind (FL), (F12-pol) und die bedingte (FK)-Aussage verwendbar, soweit die übernommenen SC/FE-Eingänge tragen. (DET) darf nur unter der expliziten Basisannahme verwendet werden. Die Unisolvenz allein entfernt den Fano-Vorbehalt nicht; (GA) für (0,1) braucht einen zusätzlichen Nachweis und kann in (GB) nicht vorbehaltlos mitgezählt werden. Das Urteil über die Reichweite der fünf Kontrollpunkte ist keine neue Prüfung der übernommenen Hauptgrundlagen. Abbruch nach den fünf Kontrollpunkten: kein neuer Ausschluss, keine Profilarbeit, keine Weiterentwicklung, kein Angriff auf das Referenzprofil oder auf $\rho=3$, kein Statuswechsel.
