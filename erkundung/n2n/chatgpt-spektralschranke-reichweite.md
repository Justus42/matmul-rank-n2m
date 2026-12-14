Außerhalb der Stufen, ungeprüft, kein Status.

# Reichweite der Spektralschranke: Konsistenztest n=3 und allgemeines n

**[übernommen (Quelle)]** Lesestand: `Justus42/matmul-rank-n2m`, `main`, fixiert auf [`9f8064535a33cfa23b5c96734ab65466dd0b285b`](https://github.com/Justus42/matmul-rank-n2m/commit/9f8064535a33cfa23b5c96734ab65466dd0b285b), Merge PR #1145. Gelesen: [Vorarbeit n=6](https://github.com/Justus42/matmul-rank-n2m/blob/9f8064535a33cfa23b5c96734ab65466dd0b285b/erkundung/n2n/chatgpt-n6-steigung-kernstabilitaet.md), insbesondere §§1, 3–4; [allgemeiner gemeinsamer Kern](https://github.com/Justus42/matmul-rank-n2m/blob/9f8064535a33cfa23b5c96734ab65466dd0b285b/erkundung/n2n/chatgpt-allgemeiner-gemeinsamer-kern.md), §1; [ChallengePappus.lean](https://github.com/Justus42/matmul-rank-n2m/blob/9f8064535a33cfa23b5c96734ab65466dd0b285b/lean/MatMulRank/ChallengePappus.lean), `upper_floor16`, Z. 121–123; [STATUS.md](https://github.com/Justus42/matmul-rank-n2m/blob/9f8064535a33cfa23b5c96734ab65466dd0b285b/STATUS.md), B-043. Externe Quellen: Jason Yang, [arXiv:2609.14393v3](https://arxiv.org/html/2609.14393v3) vom 12.10.2026, Satz 1–2, Lemmata 6–15 und Gl. (1)–(2), Abruf 14.12.2026; Alexandre Sedoglavic, [Lille-Katalog](https://fmm.univ-lille.fr/), Abruf 14.12.2026, angezeigte Version `afc644b3ee31a680591277ce5afd55a1a233f1bb`.

**[hergeleitet] Ergebnis (ungeprüfter Beweisvorschlag).** Für jeden festen endlichen Körper F_q und m ≥ n ≥ 4 ergibt sich

\[
 R_{\mathbb F_q}(\langle n,2,m\rangle)\ge
 \left\lceil(n+2+\varepsilon_{n,q})m\right\rceil,
 \qquad
 \varepsilon_{n,q}=\begin{cases}
 \dfrac{2}{18q^3+19},&n=4,\\[3pt]
 \dfrac{n-3}{(n-1)q^3},&n\ge5.
 \end{cases}
\]

**[hergeleitet]** Für n≥5 ist dies unmittelbar die Kette der Vorarbeit, mit unverändertem Spektrallemma und unveränderter Zählung. Für n=4 trägt die direkte Kette nicht; der obige Wert folgt aus einer zusätzlichen quantitativen Variante von Yangs Direktheitsargument (Lemma 15), kombiniert mit demselben Spektrallemma. Diese Erweiterung ist neu in diesem Bericht. Keine optimale Konstante behauptet. Für n=3 scheitert die positive Steigungsfolge eindeutig; kein Widerspruch zu B-043. Die n=6-Konstante 3/(5q³) bleibt unverändert. Kein Übergang auf beliebige Erweiterungskörper.

## 1. Konsistenztest n=3

### 1.1 Gemeinsame Notation und gültige Ungleichungen

**[übernommen (Quelle)]** Yangs Satz 2 gilt für m≥n≥4, mit Untergrenze (n+2)m+n−3. Für n=3 ist stattdessen Satz 1 einschlägig: r≥⌈(24m+2)/5⌉. Der in der Vorarbeit verwendete Ansatz r=(n+2)m+n−3+b mit b≥0 darf bei n=3 daher nicht übernommen werden. Das ist der erste nicht zulässige Schritt, wenn man die Vorarbeit wörtlich überträgt. Die Normalisierung selbst (Lemma 6, Korollar 7) gilt aber auch für n=3.

**[hergeleitet]** Sei K ein Körper, eine minimale Zerlegung der Länge r gegeben, F=K(z), X=F^n, Y=F^m, p=(1,z), v=(-z,1)^T. Schreibe a_t(x)=α_t(xp), B_t(y)=β_t(vy^T), Ψ(x,y)=a(x)⊙B(y), W(c)=Σ c_t C_t. (B bezeichnet hier die Auswertungsabbildung, nicht den Defekt.) W ist surjektiv auf F^{n×m}; WΨ=0, und die starke Normalisierung liefert Ψ(x,y)≠0 für x,y≠0. Sie gilt über F selbst: für jeden Träger der β-Auswertungen eines nichtnull B-Eingangs existiert ein nichtnull n×n-Minor in der variablen inneren Zeile; er ist homogen über K und bleibt bei (1,z) nichtnull. Dieses Argument gilt gleichzeitig für alle Träger. Jede a_t ist nichtnull (Minimalität). Daher kann man x₀ mit allen a_t(x₀)≠0 wählen und zur Basis ergänzen. Dies erhält Yangs Normalform wie in §1.1 der Vorarbeit.

**[hergeleitet]** Setze e=r−(n+2)m, zunächst ohne Vorzeichenannahme; J=Ψ(x₀,Y), Q=ker W/J, F_i=Ψ(x_i,·) mod J für 1≤i≤n−1. L ist die Summenabbildung der F_i, H ihre alternierende Augmentation; l=rk L, h=rk H, ρ=max rk Σ γ_i F_i. Es gilt dim J=m, dim Q=m+e, l≤m+e, l≥ρ, ρ≤m. Lemma 10 gibt für alle n≥3 ohne Gleichheitsannahme

\[
 (n-1)m+h\le l+(n-1)(m+e),\qquad (n-1)e\ge h-l.\tag{1}
\]

**[hergeleitet]** Die Wahl der übrigen Basisvektoren mit rk F₁=ρ ist möglich über F. Sei I=im F₁, N=ker F₁ und δ=dim Σ_{i≥2}F_i(N) (in Q, nicht Q/I). Auf dem Stern mit freien Einträgen c_{1j}=u_j und c_{j1}=−u_j ist das Bild H(Γ) durch (Σ_{j≥2} F_j u_j,−F₁u₂,…,−F₁u_{n−1}) gegeben. Die letzten n−2 Komponenten haben Rang (n−2)ρ, ihr Kern im Sternbild hat Dimension δ. Nach Projektion der letzten Komponenten modulo I ist das verbleibende H-Bild die alternierende Augmentation der Restabbildungen; deren Summenrang ist l−ρ. Lemma 11 auf n−2 Komponenten liefert mindestens (n−3)(l−ρ)/2 Dimensionen. Für n=3 hat der Rest nur eine Komponente und seine Augmentation ist null, genau wie der Faktor n−3. Somit auch bei n=3:

\[
 h-l\ge (n-3)\rho+\delta+\frac{n-5}{2}(l-\rho).\tag{2}
\]

**[hergeleitet]** Dies ist die korrigierte Sternformel des Kernberichts, nicht die wörtlich fehlerhafte Sternraumdefinition in Yangs Lemma 13. Lemma 11 ist eine Ungleichung ganzer Dimensionen und gilt einschließlich Charakteristik 2 (Nulldiagonale). Zur Kontrolle: Die Abbildung aus zwei alternierenden k×k-Matrizen auf die k−1 Zeilen C_i+C'_{i+1} hat gleichen Dimensionsbetrag auf beiden Seiten; im Kern verschwinden wegen der Nulldiagonale benachbarte Einträge, und Alternierung liefert c_ij=c_{i+1,j−1}, so induktiv alle Einträge. Sie ist surjektiv; Anwendung von L zeilenweise ergibt 2 rk H≥(k−1)rk L. Für k=1 sind beide Räume null.

**[hergeleitet]** Lemma 14s Koordinatenargument ρ≥n−1 gilt ebenfalls bei n=3, m≥3: projiziere J surjektiv auf n−1 Koordinaten und wähle x≠0, dessen a(x) dort verschwindet. Ψ(x,Y) ist m-dimensional und liegt im Projektionskern, sodass die Summe mit J mindestens m+n−1 Dimensionen hat.

### 1.2 Genau die fehlende Implikation

**[hergeleitet]** Für n=3 gilt H(y)=(F₂(y),−F₁(y)) bis auf gemeinsame Vorzeichenwahl; h=ρ+δ exakt (der Stern ist bereits das ganze H). (1)–(2) werden zu

\[
 2e\ge h-l=\rho+\delta-l=\delta-(l-\rho).\tag{3}
\]

**[hergeleitet]** Der entscheidende Vorzeichenwechsel liegt im Faktor (n−5)/2, hier −1; zusätzlich ist der Koeffizient n−3 von ρ null. Man kann l−ρ nicht als nichtnegative Verbesserung weglassen. Schon die implizite Annahme e≥0 ist unzulässig. Folglich ergibt sich aus der Spektralkette trotz einer linearen Untergrenze für ρ keine positive Untergrenze für e. Bei n=3 ist die korrekte Defektbilanz gegenüber 5m eine Bilanz mit vorzeichenbehaftetem Term, keine Summe nichtnegativer Defekte. Zum numerischen Vergleich liefert Yangs Lemma 11 h≥l/2 und l≤m+e genau 2e≥−(m+e)/2, also e≥−m/5, entsprechend 24m/5; Yang verschärft dies in §4.1 additiv.

**[übernommen (Quelle)]** B-043 ist laut STATUS.md als geprüft verzeichnet. Der Satz `upper_floor16` in ChallengePappus.lean formuliert für jeden Körper und m≥3 die Obergrenze 5m−⌊m/16⌋. Die gelesene Challenge-Datei enthält an der Stelle einen `sorry`-Platzhalter (Aussagendatei); der Status verweist auf den geprüften Schlusslauf. In diesem Auftrag wurde der Lean-Beweis nicht erneut ausgeführt oder gegengelesen. Für den verlangten Konsistenztest wird die geprüfte Aussage als gegeben benutzt.

**[hergeleitet]** Damit gilt für m≥16 bei minimalem r tatsächlich e≤−⌊m/16⌋<0. Dies ist mit (3) verträglich, erzwingt vielmehr l−ρ≥δ+2⌊m/16⌋. Der generische Minorenübergang, das Spektralkettenlemma und die Zählung bleiben gültig (Beweise in §2.1), doch die zu (13) der Vorarbeit analoge positive Proportionalität zwischen e und ρ fehlt. Kein Fehler in der n=6-Spektralfolgerung an dieser Stelle. Teilfrage 1 ist eindeutig geschlossen; Teilfrage 2 ist zulässig.

## 2. Allgemeines n, Konstanten und Katalogabgleich

### 2.1 Unveränderte Spektralkette und Minorenübergang

**[hergeleitet]** Das Spektralkettenlemma (12) aus der Vorarbeit: Sei T diagonal über F, mit höchstens s verschiedenen Eigenwerten, V ein Unterraum ohne nichtnull Eigenvektor von T, k=dim(V+TV)−dim V. Dann dim V≤(s−1)k. Denn V_j={w∈V:T^i w∈V für 0≤i≤j} hat Dimension mindestens dim V−jk, da der nächste Schnitt über die Abbildung T^{j−1} in V/V₁ höchstens k Dimensionen kostet. Wenn dim V>(s−1)k, existiert w≠0 mit allen Potenzen bis s−1 in V. Das Minimalpolynom von T spaltet in höchstens s verschiedene Linearfaktoren, also enthält der dadurch erzeugte zyklische Raum einen nichtnull invarianten Unterraum in V. Eine polynomiale Spektralprojektion liefert daraus einen Eigenvektor über F. Widerspruch. Dies gilt auch für singuläres T und in Charakteristik 2. V=0 ist trivial.

**[hergeleitet]** Für jedes unabhängige Paar u₀,u₁∈X sei S die Vereinigung der Träger a(u₀),a(u₁). Wähle τ∈F mit a(u_*)_t≠0 auf S, u_*=u₀+τu₁. Für jeden Unterraum U'⊆Y setze V=Ψ(u_*,U')|_S und T=diag(a(u₁)_t/a(u_*)_t:t∈S). Dann TV=Ψ(u₁,U')|_S und dim V=dim U' durch starke Normalisierung. Ein Eigenvektor würde Ψ(u₁−λu_*,y)=0 für y≠0 bedeuten, was unmöglich ist. Der Basiswechsel des Paars erhält die Summendimension. Das Spektrallemma liefert folglich

\[
 \dim U'\le(s-1)\bigl(\dim(\Psi(u_0,U')+\Psi(u_1,U'))-\dim U'\bigr).\tag{4}
\]

**[hergeleitet]** Für K=F_q und zwei feste verschiedene Standardbasisvektoren u₀,u₁ des ursprünglichen K^n sind a_t(u₀),a_t(u₁) Polynome vom Grad höchstens 1 in z über K. Proportionale Paare einschließlich Nullpolynomen haben q+1 mögliche projektive Quotienten. Unabhängige Paare werden von invertierbaren 2×2-Koeffizientenmatrizen beschrieben, bis auf gemeinsamen Nichtnullskalar; höchstens |GL₂(F_q)|/(q−1)=q(q²−1). Insgesamt höchstens q³+1. Der τ-Basiswechsel ist eine injektive projektive Transformation, deren Nenner auf S nicht null ist. Deshalb s−1≤q³. Wichtig: Die Standardbasis bezieht sich auf die ursprünglichen K-Koeffizienten, nicht auf die nach Normalisierung rationalen Koeffizienten. Kein Versuch, über F direkt endlich viele Formen zu zählen.

**[hergeleitet]** Wähle U'=Y, k_pair=dim(Ψ(u₀,Y)+Ψ(u₁,Y))−m. (4) ergibt k_pair≥m/q³. Ein (m+k_pair)-Minor der Matrix [Ψ(x,Y)|Ψ(u₁,Y)] ist bei x=u₀ nichtnull. Das Produkt dieses Minorpolynoms mit allen nichtnull a_t(x) ist über dem unendlichen F nicht identisch null und besitzt einen Nichtnullwert. Wähle x₀ dort, dann ist x₀ voll getragen und der Paarquotientenrang modulo J mindestens k_pair; also ρ≥k_pair. Die Basisergänzung zur Maximalrangform ändert diese Aussage nicht. Damit steht für jedes n≥3 die Folgerung ρ≥m/q³ zur Verfügung. Dies ist der generische Minorenübergang aus §3.3 der Vorarbeit; die algebraische Vorstufe von deren (13) trägt in jeder Dimension, die letzte Umrechnung in e nicht automatisch.

### 2.2 n≥5: direkte Formel

**[hergeleitet]** Für n≥5, m≥n setze e=n−3+b (b≥0 nach Satz 2). Mit u=(n−1)e−(h−l)≥0 und w=h−l−(n−3)ρ−δ−(n−5)(l−ρ)/2≥0 ergibt (1)–(2) die exakte Bilanz

\[
 (n-1)b=(n-3)(\rho-(n-1))+\delta+
 \frac{n-5}{2}(l-\rho)+u+w.\tag{5}
\]

**[hergeleitet]** Alle Summanden sind nichtnegativ; bei n=5 ist der Koeffizient von l−ρ null, was nicht stört. Insbesondere (n−1)e≥(n−3)ρ. Einsetzen von ρ≥m/q³ liefert

\[
 \boxed{\varepsilon_{n,q}=\frac{n-3}{(n-1)q^3}\quad(n\ge5).}\tag{6}
\]

**[hergeleitet]** Äquivalent kann man (5) direkt nach b auflösen; die additive Konstante n−3 kürzt sich gegen den Mindestwert n−1 von ρ. Die beiden Untergrenzen (n+2)m+n−3 und die spektrale dürfen als Maximum, nicht als Summe, kombiniert werden. Für n=6 ergibt (6) exakt den Wert der Vorarbeit.

### 2.3 n=4: direkte Kette scheitert, quantitative Reparatur

**[übernommen (Quelle)]** Yang behandelt n=4 in §4.2.1 gesondert (Lemma 15): l≤3ρ, und Gleichheit erzwingt l=3m. Dafür nutzt er die Direktheit der Bilder und die kommutierenden Diagonalmultiplikatoren auf dem gemeinsamen Kern. Die folgende quantitative Variante benutzt dieselbe Kommutativität und das bereits bewiesene Spektrallemma, aber nicht die Gleichheitsaussage als quantitative Schwarzbox.

**[hergeleitet]** Bei n=4 liefert (2) nur h−l≥(3ρ−l)/2+δ, nicht h−l≥ρ. Definiere t=3ρ−l≥0. Mit e=r−6m=1+b gilt

\[
 3e\ge h-l\ge t/2+\delta,\qquad t+2\delta\le6e.\tag{7}
\]

**[hergeleitet]** Die direkte Methode könnte deshalb höchstens den Direktheitsdefekt t und δ beschränken, nicht ρ durch e. Lemma 15 schließt t=0 für kleine e aus, gibt aber wörtlich keine lineare Schranke für t. Zur Reparatur nutzen wir (4) auf dem tatsächlichen gemeinsamen Kern.

**[hergeleitet]** Fixiere zwei verschiedene ursprüngliche Standardbasisvektoren u₀,u₁∈K⁴. Wähle x₀ voll getragen außerhalb ihres F-Spanns; die Bedingungen sind gleichzeitig offene Nichtleerbedingungen. Wähle x₁ außerhalb span(x₀,u₀,u₁) mit maximalem Quotientenrang ρ (ein ρ-Minor in x₁ ist ein nichtnull Polynom; sein Nichtverschwinden kann mit der Nichtzugehörigkeit zur Hyperebene kombiniert werden). Setze x₂=u₀, x₃=u₁. Dies ist eine Basis, in der F₁ den Maximalrang besitzt und das feste Paar für die q³-Zählung erhalten bleibt. Der Maximalrang ist als Maximum über alle x modulo J definiert und daher unabhängig von der Basisergänzung.

**[hergeleitet]** Sei D=ker F₁∩ker F₂∩ker F₃, N=ker F₁, d=dim D, κ=codim_N D. Weil die Abbildung N→Q², y↦(F₂y,F₃y), in einem Produkt zweier Räume der Dimension δ landet, gilt κ≤2δ. Daher

\[
 d=m-\rho-\kappa,\qquad t+\kappa\le6e.\tag{8}
\]

**[hergeleitet]** Für y∈D definiere die linearen Rückkehrabbildungen E_i:D→Y durch Ψ(x_i,y)=Ψ(x₀,E_i y), i=1,2,3. Dies ist wohldefiniert, da Ψ(x_i,y)∈J und Ψ(x₀,·) injektiv ist. Koordinatenweise gilt B(E_i y)=(a(x_i)/a(x₀))⊙B(y). Deshalb Ψ(x_j,E_i y)=Ψ(x_i,E_j y) und nach Quotientieren

\[
 F_j(E_i y)=F_i(E_j y)\quad(y\in D).\tag{9}
\]

**[hergeleitet]** Setze I_i=im F_i. Die Überlappung I₁∩(I₂+I₃) hat Dimension ρ+dim(I₂+I₃)−l≤3ρ−l=t. Mit (9) folgt

\[
 F_1(E_2D+E_3D)\subseteq I_1\cap(I_2+I_3).
\]

**[hergeleitet]** Somit liegt der Summenraum in einem Urbild unter F₁ von Dimension höchstens m−ρ+t. Da E₂,E₃ injektiv auf D sind (starke Normalisierung), hat die Paarerweiterung auf D höchstens m−ρ+t−d=t+κ Dimensionen. In ursprünglichen Koordinaten folgt genau dieselbe Summendimension, weil Ψ(x₀,·) injektiv ist:

\[
 \dim(\Psi(u_0,D)+\Psi(u_1,D))-d\le t+\kappa.\tag{10}
\]

**[hergeleitet]** Wende (4) auf U'=D und das feste ursprüngliche Paar u₀,u₁ an. Falls D=0 ist die folgende Ungleichung ohnehin wahr; andernfalls liefert der Diagonaloperator ohne Eigenvektor und mit höchstens q³+1 Eigenwerten

\[
 d\le q^3(t+\kappa).\tag{11}
\]

**[hergeleitet]** Jetzt eliminiere ρ: Aus l=3ρ−t≤dim Q=m+e folgt 3ρ≤m+e+t. Mit ρ=m−d−κ ergibt sich

\[
 \begin{aligned}
 2m&\le e+t+3d+3\kappa\\
 &\le e+t+3\kappa+3q^3(t+\kappa)\\
 &\le e+3(q^3+1)(t+\kappa)\\
 &\le(18q^3+19)e.
 \end{aligned}
\]

**[hergeleitet]** Damit

\[
 \boxed{\varepsilon_{4,q}=\frac{2}{18q^3+19}.}\tag{12}
\]

**[hergeleitet]** Die Rechnung gilt auch in Charakteristik 2. Sie setzt keine Ableitungsidentitäten, Quadriken, Brücke A* oder B* voraus. Sie ist eine quantitative Auswertung von Yangs Rückkehrkommutativität bei fast direkten F_i-Bildern, kein Angriff auf die beiden offenen Brücken. Der n=4-Fall benutzt den nichtnegativen Term t/2, der n=3 fehlt. Insbesondere wird (12) nicht aus (6) durch formales Einsetzen von n=4 gewonnen. Kein Optimalitätsanspruch.

### 2.4 Tabelle der Steigungszusätze und Lille-Kontrolle

**[hergeleitet]** Werte von ε (der eigentliche untere Steigungskoeffizient ist n+2+ε):

| n | q=2 | q=3 | q=4 |
|---:|---:|---:|---:|
| 4 | 2/163 ≈ 0,012270 | 2/505 ≈ 0,003960 | 2/1171 ≈ 0,001708 |
| 5 | 1/16 = 0,062500 | 1/54 ≈ 0,018519 | 1/128 = 0,0078125 |
| 6 | 3/40 = 0,075000 | 1/45 ≈ 0,022222 | 3/320 = 0,009375 |
| 7 | 1/12 ≈ 0,083333 | 2/81 ≈ 0,024691 | 1/96 ≈ 0,010417 |
| 8 | 5/56 ≈ 0,089286 | 5/189 ≈ 0,026455 | 5/448 ≈ 0,011161 |

**[übernommen (Quelle)]** Der [Lille-Katalog](https://fmm.univ-lille.fr/) gibt die Länge konkreter Algorithmen an, nicht notwendigerweise exakte Ränge. Die Seite kennzeichnet Daten bis 16×16×16 als aktuell, größere Formate befinden sich teilweise in Rekonstruktion. Die sichtbaren Zeilen mit sortiertem Format ⟨2,n,m⟩ für n=4…8 und n≤m≤32 wurden als Block gelesen (Abruf 14.12.2026, Version oben). Die folgende Tabelle fasst pro n nur die kleinste sichtbare Quotientenobergrenze U(m)/m zusammen, nicht eine neue Einzelrangrecherche. Bei Gleichstand ist ein Zeuge angegeben. Die Wiederholung eines Blocks ergibt per Subadditivität dieselbe asymptotische obere Steigung über den Körpern, über denen der jeweilige Algorithmus funktioniert.

| n | Zeugenbreite und Kataloglänge | kleinster sichtbarer Quotient | stärkste neue untere Steigung (q=2) |
|---:|---|---:|---:|
| 4 | m=11, U=70 (Perminov 2026) | 70/11 ≈ 6,363636 | 6,012270 |
| 5 | m=6, U=47 (AlphaEvolve 2025) | 47/6 ≈ 7,833333 | 7,062500 |
| 6 | m=6, U=56 (Kauers–Moosbauer 2023) | 28/3 ≈ 9,333333 | 8,075000 |
| 7 | m=7, U=76 (Kauers–Wood 2025) | 76/7 ≈ 10,857143 | 9,083333 |
| 8 | m=8, U=100 (Hopcroft–Kerr 1971) | 25/2 = 12,5 | 10,089286 |

**[hergeleitet]** Jede sichtbare Quotientenobergrenze liegt strikt über der neuen unteren Steigung für q=2, damit auch für q=3 und 4. Da U(m) ganzzahlig ist, folgt auch ⌈(n+2+ε)m⌉≤U(m) für jede gelesene Breite. Kein numerischer Widerspruch gefunden. Die Vergleichsrechnung ist sogar konservativ: Nicht jeder Katalogalgorithmus muss über allen drei endlichen Körpern gelten; die Körperzulässigkeit jedes einzelnen Verfahrens wurde nicht geprüft, da schon der unkonditionierte Zahlenvergleich keinen Konflikt zeigt. Die Katalogzeilen für m<n wurden nicht zur Quotientenminimierung benutzt; die Aussage und der gewünschte Vergleich betreffen m≥n. Kein Anspruch auf vollständige Literaturabdeckung oder die beste asymptotische Obergrenze außerhalb des Katalogfensters.

**[hergeleitet]** Für die dezimalen Tabelleneinträge und den Quotientenabgleich wurden nur rationale Dimensionsformeln und die sichtbaren Katalogzahlen verwendet; kein Suchen von Zerlegungen und kein Berechnen einzelner exakter Ränge. Die n=3-Konsistenz beruht auf B-043, nicht auf den dort möglicherweise veralteten Katalogobergrenzen.

### Endpunkt und unabhängige Gegenlese

**[hergeleitet]** Der erste unzulässige n=3-Schritt ist die Verwendung von Yangs Satz 2 außerhalb seiner Reichweite. Auch ohne diesen Schritt bleibt die Rangbilanz gültig, aber ihr Sternterm hat das falsche Vorzeichen, sodass (13) der Vorarbeit nicht als positive Steigungsfolge übertragbar ist. Für alle n≥5 ist die positive Steigung direkt bewiesen; für n=4 ist sie nach der zusätzlichen quantitativen Rückkehrabschätzung (7)–(12) hergeleitet. Die Spektralzählung ist dimensionsunabhängig, aber grundkörperabhängig.

**[offen]** Unabhängig gegenzulesen ist insbesondere der neue n=4-Beweis: simultane Wahl von x₀,x₁ mit festem ursprünglichem Paar, Dimensionsdefekt κ≤2δ, die Inklusion (9)–(10) und die Anwendung der Spektralkette auf den eingeschränkten rechten Raum D. Die Konstanten sind nicht optimiert; kein Anspruch auf eine körperunabhängige Steigung oder eine Priorität. Kein Lean-Lauf, keine Repo-Änderung, keine Kontaktaufnahme oder Einreichung, keine Arbeit an A* oder B*. Datei zur späteren Ablage unter `erkundung/n2n/`.
