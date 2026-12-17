Außerhalb der Stufen, ungeprüft, kein Status.

# Binäres \(\langle3,3,4\rangle\): Null-Defekt-Zweig mit Rang-3-Faktor ausgeschlossen

**Autor:** OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert).  
**Datum:** 17.12.2026. **Belegart:** vollständiger Prosabeweisvorschlag für einen Teilfall; exakte Rechnung für zwei Kontrollen. Keine Repo-Änderung, kein Lean und keine unabhängige Gegenlese.

**Aussage.** Eine bilineare 28-Produkt-Zerlegung von \(\langle3,3,4\rangle\) über \(\mathbb F_2\) kann in ihrer \(3\times3\)-Faktorliste nicht gleichzeitig
\[
   \sum_{s=1}^{28}\operatorname{rk} A_s=36
   \quad\text{und}\quad \max_s\operatorname{rk} A_s=3
\]
haben. Die erste Bedingung heißt hier **Null-Defekt in der \(A\)-Position**. Kein Ausschluss aller 28er und keine neue allgemeine Untergrenze.

**Ausgangslage.** [Sun](https://github.com/Lotus-in-Igne/rank334-f2#readme) beweist die binäre Untergrenze 28; der veröffentlichte 29er ist die obere Kontrolle. Benutzt werden [Tomars Split-Flattening, Lemma 3.1](https://hexagonmath.org/pdf/2611.00372v2#page=3) und die Null-Defekt-Idee aus dem 425-Pilot. Suns Codebedingungen werden für den nachfolgenden Teilfallausschluss **nicht** als Eingang verwendet.

## 1. Gram-Gleichungen im Null-Defekt-Fall (Prosa)

Schreibe die Zerlegung des Spur-Tensors mit
\(A_s\in\mathbb F_2^{3\times3}\), \(B_s\in\mathbb F_2^{3\times4}\),
\(C_s\in\mathbb F_2^{4\times3}\). Die Indizes der Zielterme sind \((i,j),(j,k),(k,i)\). Setze \(d_s=\operatorname{rk} A_s\) und wähle Rangfaktorisierungen \(A_s=L_s R_s^\top\) mit \(L_s,R_s\in\mathbb F_2^{3\times d_s}\) von vollem Spaltenrang. Kein Term ist null, da sonst die bewiesene Untergrenze 28 verletzt wäre.

Im Split-Flattening ist der Zieloperator eine Permutation \(P\) auf 36 Koordinaten. Mit Spalten \((s,\alpha)\) erhält man \(XY^\top=P\), wobei
\[
 X_{(i,(j,k)),(s,\alpha)}=(L_s)_{i,\alpha}(B_s)_{j,k},\qquad
 Y_{(j,(k,i)),(s,\alpha)}=(R_s)_{j,\alpha}(C_s)_{k,i}.
\]
Bei \(\sum_s d_s=36\) sind \(X,Y\) quadratisch und invertierbar. Der \((t,s)\)-Block von \(Y^\top P^{-1}X=I\) lautet
\[
 R_t^\top B_s C_t L_s=
 \begin{cases}
 I_{d_t},&t=s,\\
 0,&t\ne s.
 \end{cases} \tag{G}
\]
Insbesondere haben \(B_s,C_s\) jeweils Rang mindestens \(d_s\). In den folgenden Rechnungen bezeichnet \(L_s\) stets den linken Rangfaktor und \(\ell_s\) die dazugehörige Normalenform.

## 2. Einen Rang-3-Term normieren (Prosa)

Bezeichne den ausgezeichneten Rang-3-Term mit \(0\). Durch gemeinsame Basiswechsel in den drei inneren Indizes, die den Matrixmultiplikationstensor erhalten, kann man
\[
 A_0=L_0=R_0=I_3,\qquad
 B_0=[I_3\ \ 0],\qquad C_0=[I_3\ \ 0]^\top
\]
erreichen: Zuerst \(A_0=I_3\); dann liefert (G) \(B_0C_0=I_3\). Für den Viererraum wähle die von \(C_0\) gelieferte Dreierbasis und einen Erzeuger von \(\ker B_0\). Explizit sind die erlaubten Änderungen von der Form \((A,B,C)\mapsto(UA V^{-1},VBW^{-1},WCU^{-1})\).

Für \(s\ne0\) schreibe \(B_s=[B_s'\ \ b_s]\) und \(C_s=[C_s'; c_s]\), also \(B_s',C_s'\) je \(3\times3\), \(b_s\) eine Spalte und \(c_s\) eine Zeile. Aus den beiden mit Term 0 gekoppelten Gleichungen folgt
\[
 B_s' L_s=0,\qquad R_s^\top C_s'=0. \tag{0}
\]
Gäbe es einen zweiten Rang-3-Term, wäre \(B_s'=0\) und damit \(\operatorname{rk}B_s\le1\), im Widerspruch zu (G). Somit hätten die 28 Terme die Verteilung **21× Rang 1, 6× Rang 2, 1× Rang 3**: Gegenüber 28 ist der Rangzuwachs 8, wovon Term 0 genau 2 liefert.

Für einen der sechs Rang-2-Terme definiere die nichtnullige Form \(\ell_s\) mit \(\ker\ell_s=\operatorname{im}L_s\) und den nichtnulligen Vektor \(r_s\) mit \(\mathbb F_2r_s=\ker R_s^\top\). Nach (0) ist
\[
 B_s'=b_s'\ell_s,\qquad C_s'=r_s c_s'.
\]
Dabei sind \(b_s',c_s'\) ungleich null: Sonst hätte \(B_s\) oder \(C_s\) Rang höchstens 1. Die Diagonale von (G) lautet
\[
 I_2=\ell_s(r_s)(R_s^\top b'_s)(c'_s L_s)+(R_s^\top b_s)(c_sL_s).
\]
Da beide Summanden Rang höchstens eins haben, gilt \(\ell_s(r_s)=1\), und jeweils die beiden Spalten \(R_s^\top b'_s,R_s^\top b_s\) bzw. die beiden Zeilen \(c'_sL_s,c_sL_s\) sind unabhängig. Äquivalent: \(b'_s,b_s\) sind unabhängig modulo \(\mathbb F_2 r_s\), und \(c'_s,c_s\) sind unabhängig modulo \(\mathbb F_2\ell_s\). Insbesondere enthält die Ebene \(E_s=\langle b'_s,b_s\rangle\) den Vektor \(r_s\) nicht.

## 3. Kopplung zwischen den sechs Rang-2-Termen (Prosa)

Für verschiedene Rang-2-Terme \(t,s\) ist der vollständige Off-Diagonalblock aus (G)
\[
 \ell_s(r_t)(R_t^\top b'_s)(c'_t L_s)
       +(R_t^\top b_s)(c_t L_s)=0. \tag{*}
\]
Daraus folgen drei Aussagen:

1. **Die \(r_s\) sind paarweise verschieden.** Wenn \(r_s=r_t\), ist \(\ell_s(r_t)=1\); die beiden Spalten in (*) sind unabhängig, weil dieselbe Kernlinie quotientiert wird wie in der \(s\)-Diagonale. Beide Zeilen müssten dann null sein. Das ist unmöglich: Zwei unabhängige Kovektoren \(c'_t,c_t\) können nicht beide in der eindimensionalen Annullatorlinie \(\mathbb F_2\ell_s\) liegen.
2. **Die \(\ell_s\) sind paarweise verschieden.** Wenn \(\ell_s=\ell_t\), ist \(\ell_s(r_t)=1\); die beiden Zeilen in (*) sind dann unabhängig, wie in der \(t\)-Diagonale. Beide Spalten müssten null sein, obwohl \(b'_s,b_s\) nicht beide auf der Linie \(\mathbb F_2r_t\) liegen können.
3. **Wenn \(\ell_s(r_t)=1\), muss \(r_t\in E_s\) gelten.** Andernfalls bleiben \(b'_s,b_s\) im Quotienten nach \(\mathbb F_2r_t\) unabhängig. Wieder müssten beide Zeilen in (*) null sein, was wie in Punkt 1 unmöglich ist.

Unter den sieben nichtnulligen Vektoren in \(\mathbb F_2^3\) gibt es genau einen, der keiner der sechs verschiedenen \(r_s\) ist; nenne ihn \(r_*\). Für jeden festen Term \(s\) nimmt \(\ell_s\) auf genau vier der sieben Vektoren den Wert 1 an. Unter den sechs benutzten Vektoren sind es aber höchstens drei: \(r_s\) selbst, und nach Punkt 3 höchstens zwei andere in \(E_s\), denn eine Linearform auf einer binären Ebene ist höchstens auf zwei Vektoren gleich 1. Folglich \(\ell_s(r_*)=1\) für **alle sechs** verschiedenen \(\ell_s\). Für einen festen Nichtnullvektor gibt es jedoch nur vier solche Linearformen. Widerspruch.

## 4. Kontrollen, Reichweite und nächster Schritt

- **Rechnung, 29er:** [Öffentliches Koeffizientenzertifikat](https://github.com/daniel-munro/leaps-in-bounds/blob/main/certificates/matmul-rank/matmul-rank-3-3-4-upper-29.yml), dort Smirnov 2013 zugeschrieben. Alle \(9\cdot12\cdot12=1296\) Tensorkoeffizienten mod 2 nachgerechnet, mit \(C\) in zyklischer Form \(4\times3\). Ranghistogramme für Ränge \(1,2,3\): \(A:(21,7,1)\), \(B:(14,13,2)\), \(C:(14,13,2)\). Rangsummen \(38,46,46\), Defekte \(2,10,10\). Die drei Gram-Matrizen haben je Rang 36; ihre Komplemente zum Identitätsoperator die Ränge \(2,10,10\).
- **Rechnung, Null-Defekt-Kontrolle:** Der gewöhnliche 36-Produkt-Tensor aus Matrixeinheiten liefert in jeder Orientierung Defekt 0 und die Identitäts-Gram-Matrix. Der 29er ist keine Null-Defekt-Kontrolle.
- **Offen bei Länge 28:** In der \(A\)-Position Null-Defekt **ohne** Rang-3-Term (dann genau acht Rang-2- und zwanzig Rang-1-Terme) sowie alle positiven Defekte. Der Beweis überträgt sich nicht unverändert auf die beiden rechteckigen Faktorpositionen.
- **Gegenlese:** Zuerst Indexordnung und Blockidentität (G), dann die gemeinsame Normierung von Term 0 und die drei Schlüsse aus (*). Erst danach den verbleibenden Null-Defekt-Zweig mit Suns Codebedingungen koppeln. Keine Vollsuche und keine Aussage, dass Rang 28 oder 29 bereits entschieden wäre.

