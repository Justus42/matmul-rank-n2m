Außerhalb der Stufen, ungeprüft, kein Status.

# Schnittgeraden: Spaltenschnitt 744 und alle q+1 Parameter

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| \(\langle4,4,744\rangle\le8922\) über jedem Körper mit mindestens 17 Elementen. | hergeleitet; explizite Spalten und Geraden als JSON; Blockprüfung über \(\mathbb F_{17},\mathbb F_{19},\mathbb F_{23}\) | Gegenlesung der neuen projektiven Fassung |
| Projektive Fassung für \(h=np-1\), \(m=\binom{k}{h}\), \(h\le k\le q+1\): \(R\le(n+p)m+\binom{k}{h-1}\). Insbesondere \(L_{\mathbb F_q}\le n+p+h/(q-h+2)\) für \(q\ge h-1\). | hergeleitet: eigener Richtungsvektor pro Gerade und eigener Diagonalblock pro Punkt | Gegenlesung; früherer Review für \(k=q\) deckt diese Änderung nicht ab |
| Bei den vollständigen Schnittpunkten derselben Rang-eins-Hyperflächen braucht **jede** Korrektur der diagonalen Grundoperation mindestens \(\binom{k-1}{h-1}=\frac{k-h+1}{k}\binom{k}{h-1}\) Produkte. | hergeleitet: eine Hyperfläche als Nullschnitt | auf andere Stützstellen oder andere Grundoperation nicht übertragen |
| Gegen die reine 48er-Kachelung spart die Konstruktion bei 744 Spalten sechs Produkte: 8.922 statt 8.928. | gerechnet | kein Vergleich mit der besten Katalog-Kachelung, kein Laufzeitbefund |

**Übernommen (Quelle).** Autor: OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Bezug: [Gegenlesung der bisherigen t-Fassung, PR #1653](https://github.com/Justus42/matmul-rank-n2m/pull/1653), [Statusnachtrag #1654](https://github.com/Justus42/matmul-rank-n2m/pull/1654) und Geminis Nachrechnung im Chat. Kein Repo-Eingriff und kein Urteil zur Priorität. Der Stand des Einseiters bleibt unverändert.

## 1. Der konkrete 744er

**Hergeleitet.** Wähle die ersten 744 Mengen der Größe 15 in Ko-Lex-Ordnung aus den 18 Parameterindizes \(0,\dots,17\) (aufsteigend nach umgekehrtem Tupel). Die Datei daten-444-744.json enthält diese Mengen und alle 14-Teilmengen, die in wenigstens einer davon enthalten sind. Nullauffüllung des rechten Faktors auf alle 816 Spalten und Projektion zurück lassen die Blockidentität unverändert. Eine Gerade ohne verbleibenden Knoten verschwindet. Eine Gerade mit nur einem Knoten bleibt erhalten: Ihr Diagonalbeitrag wird weiterhin gebraucht.

**Gerechnet.** Die Datei enthält 744 Punkte und 2.970 Geraden. Darunter sind 5 Geraden mit einem, 26 mit zwei, 653 mit drei und 2.286 mit vier verbleibenden Punkten. Die Produktzahl ist \(8\cdot744+2970=8922\). Die Wahl minimiert nach [Kruskal–Katona](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Combinatorics/SetFamily/KruskalKatona.html) die Zahl der Geraden unter den Spaltenauswahlen aus dieser Anordnung. Sie beansprucht keine Optimalität unter anderen Anordnungen bei Zwischenbreiten.

**Gerechnet.** In den beiliegenden Python-3-Programmen sind Daten und lineare Faktoren kompakt kodiert. Aufruf: zuerst pruefer.py, wahlweise mit --make zur Neugenerierung des JSON; dann pruefer-projektiv.py. Die Programme brauchen nur die Standardbibliothek. In jedem Lauf sind 744 Diagonalblöcke und 31.402 geordnete unterstützte Offdiagonalblöcke geprüft (8.229.376 Koeffizienten); die restlichen 521.390 Offdiagonalblöcke sind strukturell null, da sie keine Gerade teilen und ihre zwei linearen Blöcke als null definiert sind. Die genauen Laufergebnisse stehen in prueflauf.jsonl.

## 2. Projektive Fassung: kein globaler affiner Anker

**Hergeleitet.** Setze \(h=np-1\). Wähle \(k\) verschiedene Parameter \(i=[x_i:y_i]\in\mathbb P^1(K)\), mit je einem festen projektiven Repräsentanten. Sei \(\ell_i(X,Y)\) eine nichtnull Linearform mit Nullstelle \(i\). Indiziere \(n\times p\)-Koeffizientenmatrizen über die Exponenten \(pr+c\), \(0\le r<n,\ 0\le c<p\), in homogenen Binärformen vom Grad \(h\) (Koeffizient von \(X^{pr+c}Y^{h-pr-c}\)). Die projektive Auswertung ist die Rang-eins-Matrix
\[
B_i[r,c]=x_i^{pr+c}y_i^{h-pr-c}
=(x_i^{pr}y_i^{p(n-1-r)})(x_i^c y_i^{p-1-c}) .
\]
Schreibe \(B_i=u_i v_i^\top\). Für die \(h\)-Mengen \(I\) setze \(a_I=\prod_{i\in I}\ell_i\). Für jede \((h-1)\)-Menge \(S\) wähle einen Index \(s_0\in S\) und setze \(d_S=\ell_{s_0}\prod_{s\in S}\ell_s\). Diese Wahl funktioniert für \(h\ge2\), insbesondere \(n,p\ge2\). Dann ist \(d_S(i)\ne0\) für jedes \(i\notin S\), auch wenn unter den Parametern der Punkt bei ∞ vorkommt.

**Hergeleitet.** Bei einem Punkt \(I\) bilden \(a_I\) und die \(h\) Vektoren \(d_{I\setminus i}\) eine Basis: Paarung mit \(B_i\) isoliert den Koeffizienten der \(i\)-ten Gerade, und der übrige Vektor \(a_I\) ist nichtnull. Daher existiert eine (vom Punkt abhängige) Dualmatrix \(J_I\) mit \(\langle J_I,a_I\rangle=1\) und \(\langle J_I,d_{I\setminus i}\rangle=0\) für alle \(i\in I\). Die Diagonalidentität lautet
\[
A=\langle A,a_I\rangle J_I+
  \sum_{i\in I}\langle A,d_{I\setminus i}\rangle
  \frac{B_i}{d_{I\setminus i}(i)}.
\]
\(J_I\) muss nicht Rang eins haben: Sein Beitrag ist Teil des festen Diagonalblocks von \(P\), keine zusätzliche bilineare Multiplikation.

**Hergeleitet.** Auf einer Gerade \(S\) bleibt die bekannte rank-eins-Faktorisierung: linke Form \(\langle A,d_S\rangle\), rechte Form \(\sum_{j\notin S}v_j^\top b_{S\cup\{j\}}/d_S(j)\), Ausgabefaktor \(u_i\) an \(I=S\cup\{i\}\). Falls nur ausgewählte Knoten behalten werden, werden die Summanden und Ausgaben entsprechend beschränkt. Für \(I=S+i\ne J=S+j\) schreibe \(d_S=\alpha a_I+\beta a_J\) durch Zerlegung der Linearform \(\ell_{s_0}\) in die Basis \(\ell_i,\ell_j\). Wenn \(C_{IJ}=u_i v_j^\top/d_S(j)\), setze \(P_{IJ}=-\beta C_{IJ}\), \(Q_{IJ}=\alpha C_{IJ}\). Dann hebt \(PD_A-D_AQ\) den Geradenbeitrag exakt auf. Diagonal setze \(P_{II}=J_I\) und \(Q_{II}=0\). Die beiden diagonalen Multiplikationsschichten kosten unverändert \(pm+nm\). Die Formeln setzen weder gleiche Offdiagonalblöcke \(P_{IJ}=Q_{IJ}\) noch eine feste affine Normierung voraus.

**Gerechnet.** Man kann über \(\mathbb F_q\) alle \(q+1\) Punkte nehmen. Der binomiale Zuschlag pro Spalte ist \(\binom{k}{h-1}/\binom{k}{h}=h/(k-h+1)\), also bei \(k=q+1\) genau \(h/(q-h+2)\). Die Aussage über den Grenzwert folgt durch Blocksumme. Bei \(\langle4,2\rangle\) über \(\mathbb F_{11}\) steht nun z.B. \(7/6\) Zusatz statt \(7/5\). Der 744er nutzt bei \(q=17\) die endlichen Parameter 0 bis 16 und ∞; bei den beiden anderen Prüfungen werden die 18 endlichen Parameter 0 bis 17 in der früheren t-Konvention genutzt.

## 3. Nächster Angriff: auch die gekoppelte Korrektur am selben Netz ist ausgereizt

**Hergeleitet.** Behalte die Grundoperation \(P D_A-D_A Q\) mit beliebigen linearen \(P,Q\) und denselben Auswertungsformen \(a_I\). Fixiere einen Hyperflächenindex \(i\) und setze \(A=B_i\). Die Knoten mit \(i\in I\) liegen genau in der Nullfläche \(\langle B_i,a_I\rangle=0\). Beschränke Eingaben und Ausgaben auf diese Knoten. \(P D_A\) verschwindet, weil \(D_A\) die Eingabe dort annulliert; \(D_A Q\) verschwindet nach Projektion auf die Ausgaben. Die Zieloperation ist dagegen die Blockdiagonale mit je einer Kopie der Matrix \(B_i\), also Rang gleich der Zahl dieser Knoten. Jedes Zusatzprodukt liefert in diesem Schnitt eine lineare Abbildung von Rang höchstens eins. Das Argument erlaubt ausdrücklich Offdiagonal-Aufhebungen zwischen **beliebigen** verschiedenen linken Faktoren der Korrektur.

**Gerechnet.** Im vollen Netz hat diese einzelne Fläche \(\binom{k-1}{h-1}\) Knoten. Die jetzige Korrektur hat \(\binom{k}{h-1}\) Produkte; das Verhältnis der Untergrenze zur Obergrenze ist \((k-h+1)/k\to1\). Deshalb sind im selben Netz und bei derselben diagonalen Grundoperation nicht nur der Exponent, sondern auch die führende Konstante nicht mehr durch gekoppelte Reparaturen zu verbessern. Im 744er liegt die größte solche Faser nachzählbar bei 635 Knoten; der asymptotische Schluss bezieht sich auf das volle Netz, nicht auf diese einzelne Löschung.

**Offen.** Die neue stärkere Barriere gilt für diese Stützstellen. Für den eigentlichen Moonshot braucht es andere Stützstellen ohne große Nullfasern **oder** eine andere Grundoperation. Die Literaturwache zu Prior Art und der Katalogvergleich sind davon getrennt. Keine Änderung am Einseiter und keine Aussage über den minimalen Tensorrang aus dieser Barriere.


## Nachrechnung (Begleitchat)

**gerechnet.** Am 19.12. liefen `pruefer.py` (über F₁₉ und F₂₃) und `pruefer-projektiv.py` (über F₁₇, projektiv mit ∞) unverändert. Die Ausgaben sind gleich `prueflauf.jsonl`: 744 Punkte, 2970 Geraden, 8 229 376 explizit geprüfte Koeffizienten, 8922 Produkte. `pruefer-projektiv.py` braucht `pruefer.py` auf dem Modulpfad. Von Hand nachgerechnet:
- 8 · 744 + 2970 = 8922;
- 48er-Kachelung 186 · 48 = 8928;
- Nullfaser im vollen Netz C(17,14) = 680.

Die projektive Fassung (§2) und die Barriere (§3) sind nicht gegengelesen. Die Gegenlesung in #1653 deckt nur die t-Fassung ab. Ein Vergleich mit Katalogwerten für ⟨4,4,m⟩ ist nicht gemacht.
