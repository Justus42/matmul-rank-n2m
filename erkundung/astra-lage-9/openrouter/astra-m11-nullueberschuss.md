> **OpenRouter-Antwort**
>
> - Modell: openai/gpt-6.2-astra
> - Betreiber: OpenAI (laut OpenRouter)
> - Datum: 04.12.2026, 18:04
> - Batch: Auftrag openrouter:batch-1796393430-JewYi9eN5xG8PDzYi7zI, abgegeben 04.12.2026, 15:10, fertig 04.12.2026, 15:58
> - Eingelesene Dateien: speichert OpenRouter nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 127.879 · Ausgabe 22.349 (davon Denken 17.200) · gesamt 150.228
> - Kosten laut OpenRouter: 0,96 US-$
> - Datenregel: Batch: laut OpenRouter kein Training (Konto-Regel und Betreiber aus provider.only); kein ZDR, 30 Tage gespeichert, USA
> - Denkstufe: high
> - finish_reason: stop

---

Außerhalb der Stufen, ungeprüft, kein Status.

## §0. Ergebnis

**hergeleitet (Prosa)** — Im Nullüberschusszweig von (b) erzwingt die Projektion der Ausgabe modulo \(I_*=\sum_\theta E_\theta\), dass \(I_*=I\) gilt. Der neue Schritt ist der Ausschluss von \(\operatorname{codim} I_*=1\): In diesem Fall müsste die volle Ω-Paarabbildung die Ω-Stellen nach drei unabhängigen Ausgaberichtungen trennen, und die linken Formen jeder dieser Gruppen müssten Rang eins statt zwei haben. Damit bleibt von den acht Verteilungen im Auftrag nur die ungeteilte \((11,14)\). In der Koordinatenkompression C31 §1.3, in (31.12)–(31.14) und in (32.4) finde ich für diesen Zweig keinen Fehler.

**offen** — Für \((11,14)\) gebe ich in §4 eine einzelne hinreichende Rangaussage an, die nur noch zwölf Ω-Stellen, keine Y-Fasern und keinen unbekannten Graphoperator enthält.

## §1. Die für die Projektion benötigte Gleichheit

**übernommen (Quelle)** — Ich verwende die mitgeschickten Fassungen von C29–C32, ohne Repo- oder Lean-Lauf. Alle Rechnungen dieses Abschnitts betreffen \(m=11,\ t=8,\ \epsilon_C=0\). Sei \(I\) der elfdimensionale Spaltenindexraum der rechten Eingabe, \(G=F^3\) der Zeilenraum der Ausgabe. Eine linke Eingabe besteht aus \(x_0,x_1\in G\). An \(\omega\in\Omega\) ist ihre Form \(\alpha_\omega(x_0,x_1)=A^\omega(x_0)+B^\omega(x_1)\), wobei \(A^\omega,B^\omega\in G^*\) unabhängig sind. Die rechten Rohwerte sind \(p\eta+q\xi\). Wegen der Sättigung gilt nach (30.2), (30.5), (30.15):
\[
\ker (p_\Omega,q_\Omega)
 =\bigoplus_\theta (-v_\theta,s_\theta)\otimes E_\theta,\qquad
 \sum_\theta\dim E_\theta=14,\qquad
 T_{\rm out}(F^{Y_\theta})=G\otimes E_\theta .
\tag{A9.1}
\]

**hergeleitet (Prosa)** — Setze \(M=\dim I_*\), \(V_*=p_\Omega I_*+q_\Omega I_*\subseteq V\), \(S=\Gamma^0 W^0\subseteq F^\Omega\). Der gesamte vierzehndimensionale Kern in (A9.1) liegt in \(I_*^2\); daher ist \(\dim V_*=2M-14\). Ich benötige die folgende **Bildgleichheit**, nicht nur ihre Dimensionsfolge:
\[
 {\cal L}_{\rm roh}(V_*^3)=S\oplus S,\qquad
 \dim S=3M-21 .
\tag{A9.2}
\]

**hergeleitet (Prosa)** — Zur Kontrolle von (31.12): Für \(e\in E_\theta\) schreibe \(Q(s,v)e|_\Omega=D_\theta(s,v)c_\theta(e)\). Die \(c_\theta(E_\theta)\) spannen \(V_*\), denn die zwei Koeffizienten von \(D_\theta\) sind nicht beide null. Division der Graphgleichung (29.15) durch \(D_\theta\) liefert für den dividierten Y-Lift \(sL_0e+vL_1e\) die beiden Graphbilder \(A_i^\omega c_\theta(e)_\omega\) und \(B_i^\omega c_\theta(e)_\omega\), wenn auf Y vorher mit \(P_i\) multipliziert wird. Das ist (31.12) auf den erzeugenden Tensoren. Für die Surjektivität von \(\mathcal B\) ist wesentlich, dass die Wurzelauswertung auf \((W_P^0)^2\) die Matrix \([-D_B G_P,D_A G_P]\) bis auf invertierbare Zeilenskalierung hat. Sie ist nach (29.14) invertierbar. Nach dieser Auswertung ist \(\mathcal B\) blockdiagonal mit den \(3k_\theta\) unabhängigen Zeilen der gesättigten Identitätsfaktorisierung auf \(G\otimes E_\theta\). Also durchlaufen die beiden Y-Ausgänge unabhängig \(W^0\), was die erste Gleichung in (A9.2) gibt. Da \({\cal L}_{\rm roh}:V^3\to(F^\Omega)^2\) bei \(t=8\) bijektiv ist, folgt die zweite.

**hergeleitet (Prosa)** — Auch die Länge in (31.14) ist als **obere** Länge eines wirklichen Teilverfahrens gerechtfertigt. Für eine abgeschlossene Komponente verschwindet der dividierte Y-Lift an jeder nicht getroffenen Faser: Alle lokalen Wurzelauswertungen sind dort null, und die eben verwendete lokale Matrix ist invertierbar. Daher gilt die Bildgleichheit komponentenweise. Der Ω-Summandenwertraum auf der eingeschränkten Eingabe ist die Summe der Bilder unter den sechs Multiplikatoren \(A_i,B_i\), also \(\Gamma^0W^0_{\mathcal C}\); sein Rang ist \(\tfrac32(2m_{\mathcal C}-K_{\mathcal C})\). Wählt man auf **diesem Werteraum** einen invertierbaren Koordinatenminor, sind die behaltenen Koordinaten weiterhin Produkte zweier Linearformen. Die lineare Rekonstruktion ändert nur ihre Ausgaben. Zusammen mit \(3K_{\mathcal C}\) Y-Termen gibt das (31.14). Eine Auswahl unabhängiger *Ausgabespalten* allein hätte dieses Argument nicht geliefert.

**hergeleitet (Prosa)** — Zur Kontrolle von (32.4): Auf \((J|_\Omega)^3\) ist die Paarabbildung injektiv. Ihre erste Projektion im normierten Rahmen hat Bild \(K'|_\Omega\), weil \(K'=JP_1\); auf dem Kern dieser Projektion hat die zweite das volle Bild \(Z=F^\Omega\), bereits durch die globalen Syzygien. Folglich gilt \(3\dim J|_\Omega=\dim S+12\), wobei die Rohskalierung den Graphrang nicht ändert. Aus \(J\subseteq K'\) folgt \(M-3\le 3M-21\), also \(M\ge9\). Für die neue Rechnung ist damit nur noch zu zeigen, dass auch \(M=9,10\) nicht gehen.

## §2. Die komplementäre Ausgabe: Ausschluss von \(M=9\)

**hergeleitet (Prosa)** — Projiziere die Ausgabe auf \(G\otimes(I/I_*)\). **Alle** Y-Ausgabespalten verschwinden nach (A9.1), ohne Einschränkung der rechten Eingabe. Schreibe \(c'_\omega\) für die projizierte Ω-Ausgabespalte und fasse linke Form und Ausgabe zu einer linearen Abbildung zusammen:
\[
 D:F^\Omega\longrightarrow (G\otimes(I/I_*))\otimes (G\oplus G)^*,
 \qquad D(e_\omega)=c'_\omega\otimes\alpha_\omega .
\tag{A9.3}
\]
**hergeleitet (Prosa)** — Für rechte Eingaben aus \(I_*^2\) verschwindet das projizierte tatsächliche Produkt bei jeder linken Eingabe. Ihre Ω-Werte durchlaufen \(V_*\); folglich \(V_*\subseteq\ker D\). Wähle eine Basis von \(\operatorname{im}D\) unter den Spalten in (A9.3). Die Koordinaten von \(D(p_\Omega\eta+q_\Omega\xi)\) in dieser Basis sind Linearformen der rechten Eingabe. Mit einer linearen Sektion \(I/I_*\to I\) ergibt dies ein Verfahren für die Quotientenbreite \(h=11-M\): Jede Basisspalte behält ihre linke Form und ihre Ausgabe, nur die rechte Form wird neu gebildet. Insbesondere
\[
 R(\langle3,2,h\rangle)\ \le\ \operatorname{rk} D
 \ \le\ 12-\dim V_* = 26-2M .
\tag{A9.4}
\]
**hergeleitet (Prosa)** — Bei \(M=9\) gibt das Länge höchstens acht für Breite zwei, im Widerspruch schon zu \(150\cdot2\le31r'\) aus Übergabe §7. Bei \(M=10\) liefert es sechs für Breite eins. Das ist **kein** Zahlenwiderspruch; hier kommt die Gleichheitsstruktur von (A9.3) zum Einsatz.

## §3. Der Gleichheitsfall bei Quotientenbreite eins

**hergeleitet (Prosa)** — Sei \(M=10\). Identifiziere \(I/I_*\) mit dem Körper, also \(c'_\omega\in G\). Die linken Formen \(\alpha_\omega\) an den Stellen mit \(c'_\omega\ne0\) spannen den ganzen sechsdimensionalen linken Dualraum: Eine von ihnen allen annullierte linke Matrix multipliziert nach der Projektion jeden rechten Zweiervektor auf null und ist damit null. Wähle sechs dieser Stellen mit unabhängigen linken Formen. Ihre Spalten \(c'_\omega\otimes\alpha_\omega\) sind ebenfalls unabhängig, wie man durch Auswertung auf der zu den sechs Formen dualen Basis sieht. Aus (A9.4) folgt also
\[
 \operatorname{rk}D=6,\qquad \ker D=V_* .
\tag{A9.5}
\]

**hergeleitet (Prosa)** — Partitioniere die nichtverschwindenden \(c'_\omega\) nach ihren projektiven Geraden \(g=Fc'_\omega\subset G\), mit Indexmengen \(J_g\); die Nullspalten erhalten einen eigenen Block \(J_0\). **Der Kern \(V_*\) zerfällt nach diesen Koordinatenblöcken.** Um das zu sehen, bezeichne die sechs gewählten Spalten mit \(c'_i\otimes\alpha_i\). Entwickle für ein weiteres \(t\) mit \(c'_t\ne0\) sowohl \(\alpha_t=\sum_i a_i\alpha_i\) als auch \(c'_t\otimes\alpha_t=\sum_i b_i c'_i\otimes\alpha_i\); die zweite Entwicklung existiert nach (A9.5). Koeffizientenvergleich gibt \(a_i c'_t=b_i c'_i\) für jedes \(i\). In der zweiten Entwicklung können daher nur Basisspalten aus derselben Geraden auftreten. Die Bilder von \(D\) auf verschiedenen Blöcken liegen im Spann disjunkter Teilmengen einer Basis. Das liefert den behaupteten Kernzerfall, einschließlich des Nullblocks.

**hergeleitet (Prosa)** — Jetzt wird (A9.2) als Raumgleichheit entscheidend. Sei \(\Pi_g\) die Koordinatenprojektion auf einen Block. Sie erhält \(V_*\) und kommutiert mit allen sechs diagonalen Rohmultiplikatoren. Daher erhält \(\Pi_g\oplus\Pi_g\) den Raum \({\cal L}_{\rm roh}(V_*^3)=S\oplus S\), also \(\Pi_g S\subseteq S\). Betrachte andererseits die projizierte Ω-Ausgabe selbst:
\[
 C:F^\Omega\longrightarrow G,\quad e_\omega\longmapsto c'_\omega,
 \qquad \ker C=S .
\tag{A9.6}
\]
**hergeleitet (Prosa)** — Für die Inklusion in (A9.6) genügen linke Eingaben mit nur einem aktiven Matrixeintrag und rechte Eingaben in \(I_*^2\). Sie zeigen, dass \(C\) jedes \(A_i V_*\) und \(B_i V_*\) annulliert. Diese Räume spannen nach (A9.2) den Raum \(S\). Die Abbildung \(C\) ist surjektiv, weil die projizierte Multiplikation ganz \(G\) aufspannt und keinen Y-Beitrag hat. Ihr Kern hat somit Dimension neun, gleich \(\dim S\).

**hergeleitet (Prosa)** — Aus der Blockinvarianz von \(\ker C\) folgt, dass die verschiedenen nichtnulligen Bildgeraden \(g=C(F^{J_g})\) **direkte Summe** bilden: Jede Relation zwischen ihren Bildvektoren lässt sich zu einem Vektor in \(\ker C\) heben, dessen einzelne Blockprojektionen wieder im Kern liegen. Wegen der Surjektivität von \(C\) gibt es also genau drei solche Geraden, die \(G\) aufspannen.

**hergeleitet (Prosa)** — Wähle für jede dieser drei Geraden eine Dualform \(\gamma_g\in G^*\), die die beiden anderen annulliert und auf \(g\) nicht verschwindet. Nach Anwendung von \(\gamma_g\) auf die Ausgabe tragen nur die Stellen in \(J_g\) bei. Durch Wahl der beiden rechten Einheitsvektoren bei Breite eins folgt, dass der Spann der linken Formen dieser Gruppe sowohl \((\gamma_g,0)\) als auch \((0,\gamma_g)\) enthält. Andererseits ist dieser Spann, nach dem Koeffizientenvergleich hinter (A9.5), im Spann der zu \(g\) gehörenden \(\alpha_i\) unter den sechs Basisformen enthalten. Jede der drei Gruppen benötigt also mindestens zwei Basisformen, zusammen gibt es genau sechs. Damit gilt für jede nichtnullige Gruppe
\[
 \operatorname{span}\{\alpha_\omega:\omega\in J_g\}
   =\operatorname{span}\{(\gamma_g,0),(0,\gamma_g)\}.
\tag{A9.7}
\]
**hergeleitet (Prosa)** — Für jede solche Stelle wären die beiden Rohspalten \(A^\omega,B^\omega\) Vielfache derselben Form \(\gamma_g\). Das widerspricht ihrem Rang zwei. Damit entfällt \(M=10\), auch wenn einzelne projizierte Ausgabespalten null sein sollten. Der Widerspruch verwendet weder Eindimensionalität der Y-Fasern noch die gute Geradenträgerbedingung.

**übernommen (Quelle)** — Nach der C32-Zahlenliste bleiben bei \(M=11\) nur \((11,14)\) und \((3,4)+(8,10)\). Für \((8,10)\) liefert (31.14) Länge \(24+15=39\), während die im Auftrag angegebene körperunabhängige Untergrenze bei Breite acht 40 beträgt. Unter diesem Eingang ist \((11,14)\) jetzt die einzige Restverteilung.

## §4. Eine fehlende Aussage für \((11,14)\): Test an der inversen Ω-Paarmatrix

**hergeleitet (Prosa)** — Für den verbliebenen Fall lässt sich die Rolle der Y-Steigungen in eine Rang-eins-Spannbedingung im **acht**dimensionalen Raum \(V\) übersetzen. Ich gebe das Kriterium so an, dass man zu vorgegebenen Ω-Daten keine Y- oder Ausgabematrizen suchen muss. Für jedes \(t\in\Omega\) berechne in \(V^3\) die beiden eindeutig bestimmten Spalten
\[
 f_t^p={\cal L}_{\rm roh}^{-1}(e_t,0),\qquad
 f_t^q={\cal L}_{\rm roh}^{-1}(0,e_t).
\tag{A9.8}
\]
**hergeleitet (Prosa)** — Schreibe \(c_{t,i}\in I\) für Zeile \(i\) der unprojizierten Ausgabematrix an \(t\). Dann sind \((f_t^p)_i=p_\Omega c_{t,i}\) und \((f_t^q)_i=q_\Omega c_{t,i}\). Zur Herleitung ordne die Koeffizientenidentität des Matrixprodukts als Identitätsmatrix mit Zeilenindizes \((i,k,l)\) und Spaltenindizes \((h,j,n)\) an; der Eintrag ist \(\delta_{ih}\delta_{kj}\delta_{ln}\). Ein Summand hat Eintrag \(\alpha_u(i,j)\beta_u(k,l)c_u(h,n)\). Faktorisiert man die linke Matrix \(\alpha_u=X_uY_u\) minimal, erhält man eine Links-mal-Rechts-Faktorisierung der Identität mit Zwischenbreite \(|Y|+2|\Omega|=66=6m\). Die beiden quadratischen Matrizen sind invers, also ist auch das Rückprodukt die Identität. Auf den Ω-Blöcken kann man \(X_u=[A^u,B^u]\), \(Y_t=I_2\) nehmen. Der \((t,u)\)-Block des Rückprodukts ist dann \(\beta_u c_t^{\,T}[A^u,B^u]=\delta_{tu} I_2\), mit \(\beta_u\) aus den Zeilen \(p_u,q_u\). Dessen erste bzw. zweite Zeile ist genau die Paarabbildung auf \((p_\Omega c_{t,i})_i\) bzw. \((q_\Omega c_{t,i})_i\). Das ergibt (A9.8) mit den angegebenen Vorzeichen.

**übernommen (Quelle)** — Aus C29 §2.3 und der Koszul-Injektivität gibt es einen dreidimensionalen konstanten Raum \(U_H\subset F^\Omega\) der rohen H-Werte. Für \(u\in U_H\) und jedes \(i\) gehört \((-B_i u,A_i u)\) zum Bild von \(e\mapsto(p_\Omega e,q_\Omega e)\): Dies sind die beiden Werte der Eingabespalte zu \(a_i h\). Die neun Vektoren \(n_i u_l\) für eine Basis \(u_l\) von \(U_H\) und die drei Komponenten der Normalen \(n=A\times B\) sind unabhängig (die neun Koszul-Spalten, bis auf invertierbare gemeinsame Zeilenskalierung).

**hergeleitet (Prosa)** — Bilde den expliziten Raum
\[
 {\cal D}(U_H)=
 \operatorname{span}\big\{((f_t^p)_i,(f_t^q)_i):t\in\Omega,\ 0\le i<3\big\}
 +\operatorname{span}\big\{(-B_i u,A_i u):u\in U_H,\ 0\le i<3\big\}
 \ \subseteq\ F^2\otimes V .
\tag{A9.9}
\]
**hergeleitet (Prosa)** — Beide Summanden liegen im Bild von \(I\) unter \((p_\Omega,q_\Omega)\). Mehr noch: Weil jetzt \(I=I_*\), kann man eine **Basis von \(I\)** aus der Vereinigung der \(E_\theta\) wählen. Nach (31.8) hat jedes ihrer Elemente \(e\) ein Bild der Form \((-b_\theta,a_\theta)\otimes c_\theta(e)\), wo \(D_\theta=a_\theta s+b_\theta v\). Es folgt, dass \({\cal D}(U_H)\) im Spann von höchstens elf zerlegbaren Zweiertensoren liegt. Eine bloße Dimensionsobergrenze elf wäre schwächer.

**offen** — **Eine hinreichende Aussage:** Seien zwölf unabhängige Spaltenpaare gegeben (Unabhängigkeit jeweils *innerhalb* des Paars), \(V\subset F^{12}\) von Dimension acht mit bijektiver roher Paarabbildung, und \(U_H\subset F^{12}\) von Dimension drei mit \(A_iU_H,B_iU_H\subset V\) und den neun unabhängigen Normalenprodukten wie oben. Für diese Daten gelte
\[
 \boxed{\quad
 \min\big\{s:{\cal D}(U_H)\subseteq
       \operatorname{span}(d_j\otimes v_j:1\le j\le s),
       \ d_j\in F^2,\ v_j\in V\big\}\ \ge 12 .
 \quad}
\tag{A9.10}
\]
**offen** — Der Grund, gerade diesen Rang zu untersuchen, ist die doppelte Festlegung desselben kleinen Raums: Die 36 Zeilenpaare aus der **Inversen** sind erzwungen, während die neun H-Paare aus der **Vorwärtsmatrix** kommen. Keine unabhängige Wahl von Ω-Ausgaben kann den ersten Anteil verkleinern. Ein konkreter Angriff ist, eine Basismatrix von (A9.9) in ihre zwei \(8\times\dim{\cal D}\)-Scheiben zu schreiben. Der gesuchte Minimalwert ist der Tensorrang dieses Matrixbüschels: Eine gemeinsame Darstellung seiner Basisvektoren durch \(s\) feste \(d_j\otimes v_j\) liefert die dritten Faktorfunktionale durch Koeffizientenvergleich und umgekehrt. Schon gewöhnlicher Spaltenrang zwölf genügt; in den Rangabfalllagen kann man die Kroneckerblöcke des Büschels untersuchen. Ich habe keine allgemeine Untergrenze zwölf dafür. (A9.10) ist bewusst stärker als nötig und wäre auch ohne Bezug auf eine Y-Realisierung an konkreten Ω-Daten widerlegbar.

| Fall | Ergebnis | Fehlende Aussage |
|---|---|---|
| (b), Nullüberschuss, \(M=9\): \((9,14)\), \((3,4)+(6,10)\), \((4,6)+(5,8)\) | **hergeleitet (Prosa)** — ausgeschlossen durch Quotientenbreite zwei, (A9.4) | — |
| (b), Nullüberschuss, \(M=10\): \((10,14)\), \((3,4)+(7,10)\), \((4,6)+(6,8)\), \((3,4)+(3,4)+(4,6)\) | **hergeleitet (Prosa)** — ausgeschlossen durch (A9.5)–(A9.7) | — |
| (b), Nullüberschuss, \((3,4)+(8,10)\) | **übernommen (Quelle)** — Komponentenlänge 39 unterschreitet den im Auftrag angegebenen Rang 40 | — |
| (b), Nullüberschuss, \((11,14)\) | **offen** — einzige verbleibende Verteilung; (A9.9) müsste mit elf zerlegbaren Tensoren überdeckt werden können | (A9.10) genügt |
| (b) außerhalb des Nullüberschusses; (a) | **offen** — kein neuer Ausschluss; die Projektion in §2 benutzt die Sättigung *aller* Y-Gruppen | Nicht durch (A9.10) abgedeckt |
