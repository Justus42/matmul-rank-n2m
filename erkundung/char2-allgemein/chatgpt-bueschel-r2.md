Außerhalb der Stufen, ungeprüft, kein Status.

# R2 von 14.7: der gemeinsame Koeffizientenspann und sein alternierender Kern

Dot (ChatGPT), 23.12.2026. **Lesestand:** [d03b1ee50f1d00ce594278bcc947d9393911bae9](https://github.com/Justus42/matmul-rank-n2m/commit/d03b1ee50f1d00ce594278bcc947d9393911bae9), Merge #2005 auf main. Die Auftragsdatei `erkundung/char2-allgemein/auftrag-chatgpt-bueschel-r2.md` ist dort vorhanden (Blob 4fa54339867c92a1da75a4eb365ea2f67685f198); beim vorangehenden Merge #2001, 492d74db4c730d4fd9676aae23e61bb8adbb775d, fehlt sie. Nur gelesen; keine Repo-Änderung, kein Lean-Lauf.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| R2, c=3, Indizes (0,0,0,1,1): ausgeschlossen | hergeleitet, kleiner Test nachgerechnet, §§1–3 | gesamtes Muster, beliebiger Grad und Träger von ξ |
| R2, c=4, Indizes (0,0,0,0,1): ausgeschlossen | hergeleitet, kleiner Test nachgerechnet, §§1–3 | auch verschachtelter Träger und bewegliches ξ |
| R2, c=4, Indizes (0,0,0,0,2): ausgeschlossen | hergeleitet, §§1, 3–5 | auch bei drei unabhängigen Bewegungskoeffizienten |
| **Der Rang-drei-Rest R2 fällt vollständig.** | hergeleitet und nachgerechnet, unter den übernommenen Eingängen | 14.7; zusammen mit dem vorigen Bericht alle vier Reste R1a–c, R2 |
| Die ganze 14.7 hat damit einen Ausschlussweg; Gegenlesung der beiden Büschelberichte noch nötig. | hergeleitet aus übernommenen Profil- und Restlisten | kein Ausschluss anderer Profile von m=14 |

**Kern:** Nicht die Starrheit der einzelnen H-Räume ist nötig. Man betrachtet den gemeinsamen binären Koeffizientenspann V. Die Normalendecodierung legt sämtliche alternierenden Kontraktionen von V in denselben 17-dimensionalen Ausgaberaum. Ein zusätzlicher alternierender Kernvektor liefert damit Zeilenrelationen mit Rang höchstens zwei. Bei sechs Koeffizientengeneratoren schließt der Preis der 25 Graphpaare die einzige Ausnahme (einen Transporter vom Rang eins) aus. Bei sieben Koeffizientengeneratoren erzwingt die Dimensionsbilanz zwei verschiedene solche Ausnahme-Transporter, während der gemeinsame quadratische Fehlerkanal höchstens eine Ausnahmegerade zulässt. Keine Fallanalyse nach Grad oder Träger von ξ ist mehr nötig.

## 0. Eingänge, Reichweite und Notation

**Übernommen, nicht neu gegengelesen:** alle nachstehenden Quellen unter `erkundung/char2-allgemein/`, soweit kein anderer Pfad ausdrücklich angegeben ist.

- `chatgpt-14-7-ziel-b.md` §§0, 2.1–2.2, 3.2: R2 hat m=14, r=69, n=5, g=h*=s=0, d=1, k_H=14, u=2, d_Ω=q_Ω=1, ℓ₀=0, 19 Ω- und 50 Y-Stellen, 25 unabhängige Graphpaare (β=25). Der rohe Ω-Ausgabekern U_r hat Dimension 2, ℒ=U nach Normierung; der lineare Syzygienraum j hat Dimension höchstens eins bei Rang R=3.
- `chatgpt-bueschel-14-7.md` (B) §0 und §2.1: rohe Normalendecodierung (2.2) aus Brent, insbesondere gemeinsamer Ausgabespann W=span{C_t:t∈Ω} von Dimension 17. B §2.3: fester Fehlerraum D, W_G(z), konstante Syzygien K₀ und lineare Syzygien K₁, dim K₁≤j+dim K₀≤2. B §§2.3,5: die drei Gradmuster; B §3.2: Rang-zwei-Zweig von R2 ausgeschlossen. B §4.4 sowie `erkundung/moonshots/3213-fanokern/fable-beweisarchitektur-m13.md` §4 (H2): zu den reinen Pfaden gehören binäre Paarvektoren p⊗y, die für jeden generischen Farbparameter den Transporterbedingungen genügen. Ihre Spannzahl ist β=25. Die Binarität folgt in der ursprünglichen binären Paarbasis; es wird nicht angenommen, dass ein über einem Erweiterungskörper gewählter H-Rahmen schon binär ist.
- `chatgpt-f2-architektur.md` §1.2 (G3) und `opus-gegenlesung-f2-architektur.md` Prüfpunkt 2: k_H=m und die einzige lineare Relation im generischen H. Der Rang dieser Relation wird in dieser Notiz als drei vorausgesetzt, da der Rang-zwei-Zweig nach B entfällt. Es wird keine exakte Ranguntergrenze bei m=11,12,13 als neuer Eingang benutzt.

**Hergeleitet, Notation:** A=F₂³, X=F₂¹⁴. Wir benutzen die ursprünglichen Faktoren A_t∈F₂^{3×2}, B_t∈F₂^{2×14}, C_t∈F₂^{3×14}. Dabei ℓ_t(z)=A_t z, ρ_t(z)=B_t^T J₂z, J₂ vertauscht die beiden Koordinaten; N_t=A_{t,0}×A_{t,1}. Die Ω-Stellen haben Rang zwei links. H(v) ist der generische fünfdimensionale Raum der G:X→A mit ℓ_t(v)×Gρ_t(v)=0. F sei der Funktionenkörper F₂(v₁/v₀), bei Bedarf mit algebraischem Abschluss. Alle Rangrechnungen im generischen H können in F erfolgen; eine Erweiterung hiervon ändert sie nicht. Der generische H-Zeilenoperator H(v)⊗A*→X* hat Rang 14 (Kern eine Gerade, deren Erzeuger Rang drei besitzt).

Mit V bezeichne ich den F₂-Spann der Koeffizienten sämtlicher Generatoren einer minimalen homogenen polynomialen H-Basis. Er enthält H(v) nach Skalarerweiterung. Statt eine spezielle minimal reduzierte Basis als zusätzliches Eingangslemma zu benötigen, kann man die in B §2.3 konstruierte konstante Hebung einer Kernbasis benutzen; nur die dortigen Gradobergrenzen werden gebraucht. V besteht aus konstanten Abbildungen; H₀⊂V. Setze h=dim V.

**Kennzeichnung:** Alle mathematischen Absätze der §§1–5 sind *hergeleitet*, sofern eine abweichende Belegart angegeben ist. Die Rechnertabelle in §2.2 ist *nachgerechnet*. Die Belege setzen den vorigen, noch nicht gegengelesenen Bericht B voraus.

## 1. Gemeinsamer alternierender Kern (erster Ansatz)

### 1.1 Koeffizienten und Normalen

Für jedes a∈A und G∈V bezeichne a×G die Abbildung X→A, y↦a×G(y). Definiere

    Λ: A⊗V → Hom(X,A),   a⊗G ↦ a×G.
    S_alt = ker Λ.

Die Normalendecodierung aus B §2.1 lautet für G∈H(v):

    (e_i×G)_{j,*} = Σ_{t∈Ω} N_{t,i} η_t(G) (C_t)_{j,*}.

Insbesondere e_i×G∈W⊗F (W ist als Ausgaberaum von 3×14-Matrizen notiert). Das ist eine binär definierte lineare Bedingung auf G. Erfüllt ein Generatorpolynom sie identisch, erfüllen sie sämtliche Koeffizienten. Also

    im Λ ⊆ W,    dim im Λ ≤ 17,    dim S_alt ≥ 3h−17.       (1)

Der gemeinsame Zeilenoperator E: X→A⊗V*, y↦(G(y))_{G∈einer Basis von V} ist injektiv, da der generische H-Zeilenoperator schon Rang 14 hat. Seine Relationen sind

    T = ker(A*⊗V → X*),   dim T = 3h−14.

Für jedes U=Σ_i u_i⊗G_i∈S_alt und p∈A_F liefert

    p×U = Σ_i (p×u_i)⊗G_i ∈ T_F,                        (2)

weil p·Σ_i(u_i×G_i)=0. Wir identifizieren Kreuzprodukt-Koeffizienten über der ursprünglichen Koordinatenbasis mit Kovektoren; alle Vorzeichen verschwinden in Charakteristik zwei. Die Rangzahl dieses Relationentensors ist höchstens zwei, denn sämtliche p×u_i liegen in p^⊥. Wichtig: (2) gilt für jede Linearkombination U der alternierenden Syzygien, nicht nur für einen der ursprünglichen Generatoren.

Schreibe H(v)=ker(q₁,…,q_{h−5})⊂V_F mit unabhängigen q_i∈V_F*. Dann liegt p×U in A*⊗H(v), sobald

    p×U(q_i)=0 für alle i,    U(q_i)=Σ_j q_i(G_j)u_j.     (3)

Jede nichtnullige Relation in (3) widerspricht dem übernommenen Rang drei der einzigen generischen H-Relation. Dieser Hebel braucht keine Aussage über ξ.

### 1.2 Möglichkeiten für h

h≥6: bei h=5 wäre H(v)=V_F konstant, im Widerspruch c≤4. Für c=3 mit zwei linearen beweglichen Generatoren liefert B §2.3 K₀=⟨k⟩, K₁=P₁ k und W_G(z)∈P₂(z)k für alle Koeffizienten. Der Koeffizientenspann hat modulo H₀ daher Dimension höchstens drei, also h=6. Für c=4 und einen linearen Generator gilt ebenfalls h=6 (vier Konstanten und höchstens zwei weitere Koeffizienten). Bei einem quadratischen Generator gilt h∈{6,7}. Insbesondere wird c=4, Index 2 mit nur zwei unabhängigen Koeffizienten nicht übersehen.

## 2. Sechs Koeffizientengeneratoren: der Preis der 25 Paare (zweiter Ansatz)

### 2.1 Jede verbleibende alternierende Syzygie müsste Rang eins haben

Jetzt h=6. Nach (1) gibt es U≠0 in S_alt. H(v) ist die Hyperbene ker q in V_F. Hätte U als Tensor A⊗V Rang mindestens zwei, dann gäbe es p≠0 mit p×U(q)=0 und p×U≠0: bei U(q)≠0 wähle p=U(q), andernfalls irgendein p, gegen das U nicht ganz parallel ist. Das widerspricht (2)–(3). Dies gilt insbesondere für einen über F₂ gewählten nichtnulligen U.

Also U=a⊗G_* mit a∈A\{0}, G_*∈V\{0} binär und G_*(X)⊂⟨a⟩. Da G_*≠0, schreibe G_*=a y_* mit einer nichtnulligen binären Rechtsform y_*. Es gilt q(G_*)≠0. Sonst liefert ein p nicht parallel zu a die verbotene Relation (p×a)⊗G_* in H(v).

Wir zeigen, dass dieser Fall mit β=25 nicht vereinbar ist.

### 2.2 Ein kleiner universeller Quotiententest

Sei X₀=ker y_* (Dimension 13) und in der V-Basis sei der erste Generator G_*. Für einen reinen Pfad p⊗y gilt G_*(y)∈⟨p⟩. Somit haben alle reinen Pfade mit p≠a den V-Labelwert am ersten Generator null. Der Beitrag aller reinen Pfade modulo A⊗X₀ hat Dimension höchstens eins, und er kann nur am Punkt a auftreten.

Genauer: Der Spann der reinen Pfade, geschnitten mit A⊗X₀, ist aus reinen Pfaden in X₀ erzeugt. Denn Beiträge mit y_*(y)≠0 können nur bei p=a vorkommen; jede Summe dieser Beiträge mit Gesamtwert null ist wieder a⊗y mit y∈X₀ und derselben Reinheitsbedingung. Folglich müssen die reinen Pfade in X₀ einen Spann der Dimension mindestens 24 erzeugen.

Die gemeinsamen fünf restlichen V-Labels betten X₀ injektiv in A⊗F₂⁵ ein. Das Bild ist 13-dimensional, hat also einen zweidimensionalen Relationsraum T'. Dieser ist genau das Bild von T nach Vergessen der G_*-Spalte: T hat Dimension vier, und T∩(A*⊗⟨G_*⟩)=a^⊥⊗G_* hat Dimension zwei. Schreibe zwei unabhängige binäre Relationsmatrizen von T' als L,M∈A*⊗F₂⁵. Setze

    r_p = rank{L(p), M(p)}   (p∈F₂³\{0}),
    D_p = ker L(p) ∩ ker M(p) ⊂ F₂⁵,
    d' = rank aller sechs Zeilen von L und M.

Der maximale reine Pfadspann im gemeinsamen Labelbild ist der Spann aller p⊗p⊗l, l∈D_p. Die sieben Fano-Quadriken p⊗p haben Rang sechs und genau die Relation, in der alle sieben Koeffizienten eins sind. Daher

    B₀ = Σ_p dim D_p − dim ∩_p D_p
       = 30 − Σ_p r_p + d'.                            (4)

Unser notwendiger Test ist B₀≥24. Dies ist ein Test auf einem zweidimensionalen Relationsraum, nicht auf 69 Faktoren.

**Nachgerechnet (vollständig):** Jede Anordnung L,M mit sechs binären Zeilen in fünf Labelkoordinaten ist bis zu einer invertierbaren Änderung der Labelkoordinaten durch den Kern der linearen Abbildung F₂⁶→F₂⁵ beschrieben. Das Programm zählt alle 2825 Unterräume von F₂⁶ in reduzierter Zeilenstufenform, verwirft d'>5 und abhängige L,M, und prüft (4). Zusätzlich wird bei allen 2778 verbleibenden Paaren der Spann direkt mit allen p und l∈F₂⁵ berechnet; das Ergebnis stimmt jedes Mal mit (4) überein.

Die vollständige Tabelle für B₀≥24, geordnet nach der Dimension des gemeinsamen Zeilenspanns und den drei Rängen von L,M,L+M:

| d' | B₀ | sortierte Ränge | sortierte r_p | Zahl der Relationskerne |
|---:|---:|---|---|---:|
| 1 | 25 | (1,1,1) | (0,1,1,1,1,1,1) | 42 |
| 2 | 24 | (1,1,1) | (0,0,0,2,2,2,2) | 7 |
| 2 | 24 | (1,1,2) | (0,1,1,1,1,2,2) | 126 |

Diese Zahlen sind Zählungen der Kerne bei geordneten Relationskoordinaten, keine Isomorphiezahlen vollständiger Verfahren.

### 2.3 Herleitung des Widerspruchs für alle drei Zeilen

In beiden Zeilen mit Rangmuster (1,1,1) gilt: Zwei unabhängige Rang-eins-Tensoren, deren Summe wieder Rang eins hat, besitzen einen gemeinsamen linken oder rechten Faktor. Andernfalls wäre ihre Summe Rang zwei. Damit hat jede Linearkombination der zwei Matrizen auch über F Rang höchstens eins. Jede Relation in T_F hat nach Entfernen ihrer G_*-Spalte einen solchen Rang-eins-Tensor und somit insgesamt Rang höchstens zwei. Das widerspricht der generischen H-Relation vom Rang drei.

In der verbleibenden Tabellenzeile (1,1,2) besteht T' aus zwei unabhängigen Rang-eins-Erzeugern, deren Summe Rang zwei hat. Schreibe sie a₁⊗L₁ und a₂⊗L₂ mit sowohl a₁,a₂∈A* als auch L₁,L₂ in den restlichen fünf Generatoren unabhängig. Weil B₀=24 und β=25, gibt es mindestens einen reinen Pfad a⊗y mit y_*(y)=1. Hebe die beiden Erzeuger von T' nach T:

    a_i⊗L_i + b_i⊗G_*,   i=1,2.

Auswertung an y ergibt

    a_i(a) l_i + b_i(a)=0,

wobei L_i(y)=l_i a. Falls a_i(a)=0, muss b_i(a)=0 sein, d.h. b_i⊗G_*∈a^⊥⊗G_*⊂T. Falls a_i(a)=1, ändere L_i in L_i + b_i(a) G_*; der neue G_*-Koeffizient liegt wieder in a^⊥. Durch Abzug dieser Relation erhält man in beiden Fällen

    a_i⊗L'_i ∈ T.

Damit besitzt T die Darstellung

    T = (a^⊥⊗G_*) + ⟨a₁⊗L'_1, a₂⊗L'_2⟩.

Eine Relation in A*⊗H(v) hat folglich die Form

    λ a₁⊗L'_1 + μ a₂⊗L'_2 + w⊗G_*,
    λ q(L'_1) a₁ + μ q(L'_2) a₂ + q(G_*) w = 0.

Da q(G_*)≠0, liegt w in span_F{a₁,a₂}. Also hat auch diese Relation Rang höchstens zwei. Wieder Widerspruch.

**Ergebnis:** h=6 ist vollständig ausgeschlossen, und zwar ohne irgendeinen Test auf Träger oder Grad von ξ. Das schließt die ersten beiden Gradmuster ganz aus und den h=6-Teil des dritten. Insbesondere ist der im vorigen Bericht §4.6 nicht entschiedene verschachtelte Träger kein Sonderfall mehr.

## 3. Sieben Koeffizientengeneratoren: was noch zu zeigen ist

Nur c=4, Index zwei und h=7 bleibt. H(v) ist jetzt ker(q₁,q₂)⊂V_F. Aus (1):

    dim_F S_alt⊗F ≥ 4.                                 (5)

Für i=1,2 betrachte S_i = {U∈S_alt⊗F : U(q_i)=0}. Beide haben Dimension mindestens eins, da U(q_i)∈A_F (Dimension drei). Ihre Schnittmenge ist null: ein nichtnulliges U darin würde für geeignetes p die Relation (2) liefern, die nach (3) in A*⊗H(v) liegt. Außerdem besteht jedes S_i ausschließlich aus Tensoren vom Rang höchstens eins. Denn wäre U∈S_i von Rang ≥2, wähle p parallel zum anderen U(q_j), falls dieses nichtnullig ist, sonst beliebig. Dann p×U≠0 und (3) gilt, wiederum Widerspruch.

Es gibt also mindestens zwei linear unabhängige Rang-eins-Syzygien, eine aus jedem S_i. Jeder solche Tensor ist a⊗G mit rang-eins-Transporter G in V_F und Bild ⟨a⟩. Der Widerspruch wird folgen, wenn die Gesamtheit dieser Rang-eins-Syzygien höchstens eine Gerade ist.

Die Normalendecodierung allein liefert diese letzte Aussage noch nicht. Sie benötigt die quadratischen Fehler und beide rohen U-Relationen. Das ist der Inhalt des nächsten Abschnitts.

## 4. Der gemeinsame quadratische Fehler erlaubt höchstens eine Rang-eins-Gerade (dritter Ansatz)

### 4.1 Der Fehlervektor ist binär fest

**Übernommen aus B §2.3:** Für allgemeines G im dortigen festen D ist

    W_G(z) = (ℓ_t(z)×Gρ_t(z))_t ∈ U_r³⊗P₂(z),
    ker W = H₀.

H(v)/H₀ wird durch (v×z)K₁ beschrieben, wobei K₁ der lineare polynomiale Syzygienraum von ℓ(z) auf U_r ist. dim K₁≤j+dim K₀≤2.

**Hergeleitet:** Im Index-zwei-Fall muss dim K₁=2 sein; bei dim K₁≤1 ließe sich der generische nichtnullige Kern der in B §2.3 angegebenen linearen Abbildung schon durch einen konstanten T∈K₁ erzeugen. Seine Hebung (v×z)T hätte Grad eins. Da j≤1, folgt dim K₀=1 und K₁=P₁(z)k mit einem festen nichtnulligen binären k∈U_r³. Daher

    W_G(z)=k p_G(z)     für alle G∈V,                 (6)

mit einer linearen Abbildung p:V→P₂ und Ker p=H₀. (Die Koeffizienten der H-Generatorpolynome erfüllen dieselbe konstant-lineare Bedingung wie die Generatoren.) Hier h=7, c=4; folglich ist p surjektiv auf die dreidimensionale P₂. Insbesondere trägt keine nichtnullige Abbildung vom Rang eins in V_F den Fehler null: jeder nichtnullige G aus H₀⊗F hat Rang drei, denn die 3c konstanten Zeilenformen waren nach B §0 unabhängig.

Für t∈Ω schreiben wir k_t∈F₂³. Da k_t beide Spalten A_t annihilliert (konstante Syzygie), ist k_t entweder null oder N_t. Auf Y ist k_t=0, weil U_r dort null ist. Bezeichne I={t:k_t≠0}. Weil jede der drei Koordinaten von k in U_r liegt,

    Σ_{t∈I} N_{t,i} C_t = 0     für i=0,1,2.          (7)

Zugleich liegen die N_t auf I in einem binären Unterraum von Dimension höchstens zwei: die drei Zeilen k_i gehören dem zweidimensionalen U_r an. Dies ist die hier benutzte gemeinsame Trägergeschichte. Es ist nicht erforderlich, die drei Nichtnullvektoren des U_r nach verschachtelten Trägern aufzuteilen.

### 4.2 Gemeinsame Zweiermatrix und erweiterte Normalendecodierung

Für t∉I und t∈Ω ist W_G(z)=0. Da A_t Injektivität hat, folgt

    G B_t^T J₂ = a_t(G) A_t,

mit einem skalaren, linear von G abhängigen a_t: die beiden Spalten werden mit demselben Faktor multipliziert, weil die Proportionalität für jede Kombination z gilt.

Für t∈I und allgemeines G∈V_F gilt aus (6)

    ℓ_t(z)×Gρ_t(z)=N_t p_G(z).

Das Bild von G B_t^T J₂ liegt in im A_t. Zum Nachweis: für generisches z ist ℓ_t(z)≠0; ein Vektor außerhalb dieser Ebene hätte ein Kreuzprodukt mit ℓ_t(z), das nicht proportional zu N_t ist. Also liegen alle Auswertungen von G B_t^T J₂ in der Ebene, damit auch beide Spalten. Es gibt eine eindeutige 2×2-Matrix M_t(G) mit G B_t^T J₂=A_t M_t(G).

Schreibe det(z,M_t z)=m₂₁ z₀²+(m₁₁+m₂₂)z₀z₁+m₁₂ z₁². Diese surjektive lineare Abbildung Mat₂→P₂ hat Kern genau die Skalarmatrizen. Wegen (6) haben alle M_t(G) auf I denselben Wert p_G. Wähle eine feste binäre lineare Sektion M:P₂→Mat₂. Mit M(G):=M(p_G) folgt

    G B_t^T J₂ = A_t (a_t(G) I₂ + M(G))  (t∈I),      (8)

wobei alle a_t linear und binär definiert sind. Auf Ω\I gilt dieselbe Formel ohne M(G).

Für G∈H(v) sendet M(G) den Vektor v in die eigene Richtung v, also M(G)v=μv. Auf I gilt dann η_t(G)=a_t(G)+μ, außerhalb η_t(G)=a_t(G). In der Normalendecodierung verschwindet die gemeinsame μ-Korrektur durch (7). Deshalb gilt für alle G∈H(v)

    e_i×G = Σ_{t∈Ω} N_{t,i} a_t(G) C_t.

Beide Seiten hängen konstant-linear über F₂ von G ab. Daher gilt die Gleichung auch für sämtliche Koeffizienten der H-Generatoren, also auf ganz V und nach Erweiterung auf V_F:

    e_i×G = Σ_{t∈Ω} N_{t,i} a_t(G) C_t   (G∈V_F).  (9)

Hier ist der eigentliche neue Gebrauch der Normalendecodierung: (9) setzt nicht voraus, dass G bei einer Farbe ein Transporter ist. Die beiden gemeinsamen Fehlerkanäle sorgen gerade dafür, dass sich die skalare Korrektur vollständig weghebt.

### 4.3 Rang eins zwingt einen festen binären Außenpunkt

Sei 0≠G=a y vom Rang eins in V_F. Dann p_G≠0, also M(G) nicht skalar. Außerhalb I ist a_t(G)=0: eine nichtnullige Skalarmultiplikation von A_t hätte Rang zwei, während G B_t^T J₂ Rang höchstens eins hat. Auf I ist M(G)+a_t I₂ nicht null und muss Rang eins haben. Somit ist a_t(G) eine Nullstelle des charakteristischen Polynoms von M(G).

Die drei Matrixwerte e_i×G spannen (als Ausgabematrizen) genau einen zweidimensionalen Raum, weil die Abbildung b↦(b×a)y Rang zwei hat. Aus (9) folgt, dass der Spann der N_t auf I mindestens zweidimensional sein muss: wäre seine Dimension 0 oder 1, so hätten auch die drei Werte der rechten Seite Spann höchstens eins. Nach §4.1 ist der Spann der N_t höchstens zweidimensional. Also ist er genau zweidimensional.

Auf I hat G B_t^T J₂ nach (8) Bild ⟨a⟩, denn es ist nicht null und hat Rang eins. Dieses Bild liegt in jeder im A_t, d.h. in sämtlichen N_t^⊥. Die Schnittmenge dieser Ebenen ist eine fest bestimmte **binäre Gerade** ⟨a₀⟩, nämlich der Annullator des zweidimensionalen binären Normalenspanns. Folglich liegt das Bild jedes Rang-eins-G in V_F auf derselben Gerade ⟨a₀⟩. Dies gilt auch über dem Funktionenkörper und seinem algebraischen Abschluss.

### 4.4 Zwei verschiedene Eigenwerte, also nur drei Fehlergeraden

Käme auf I nur ein einziger Wert a_t(G)=λ vor, so würde (9) zusammen mit (7) und a_t(G)=0 außerhalb I sämtliche e_i×G zu null machen. Das ist für G≠0 unmöglich. Daher hat M(G) zwei verschiedene Eigenwerte λ,μ, und beide Werte kommen unter den a_t auf I vor.

In Charakteristik zwei ist das Bild der Rang-eins-Matrix M(G)+λI die Eigenlinie zum anderen Eigenwert μ, und umgekehrt. Bei einem t mit a_t=λ muss A_t diese Bildlinie auf die binäre Gerade ⟨a₀⟩ schicken. A_t ist binär und injektiv; die Urbildgerade dieser binären Richtung ist binär. Dasselbe gilt in der zweiten Klasse. Somit sind beide unterschiedlichen Eigenlinien im inneren F₂² binär.

Die quadratische Form p_G(z)=det(z,M(G)z) verschwindet genau auf den beiden Eigenlinien. Daraus folgt

    p_G ∈ F×·z₀z₁  oder
    p_G ∈ F×·z₀(z₀+z₁)  oder
    p_G ∈ F×·z₁(z₀+z₁).                             (10)

Die drei Linien sind verschieden. Insbesondere ist eine quadratische Form mit nur einer (doppelten) Wurzel unmöglich, ebenso eine Form mit nichtbinären Wurzeln.

Betrachte nun den linearen Raum V_a={G∈V_F: im G⊂⟨a₀⟩}. Jedes nichtnullige Element hat Rang eins. Die Abbildung p ist auf V_a injektiv, da ihr Kern H₀⊗F keine nichtnulligen Rang-eins-Abbildungen enthält. Nach (10) liegt p(V_a) in der Vereinigung dreier fester Geraden. Über dem unendlichen generischen Körper kann ein linearer Raum der Dimension mindestens zwei nicht in einer endlichen Vereinigung eindimensionaler Räume liegen: die Vektoren x+λy für unabhängige x,y liefern unendlich viele verschiedene projektive Punkte. Also

    dim_F V_a ≤ 1.

Jede Rang-eins-Syzygie U=a⊗G in S_alt⊗F hat G(X)⊂⟨a⟩; nach §4.3 ist a parallel a₀ und G∈V_a. Deshalb liegen **alle** Rang-eins-Syzygien auf höchstens einer Geraden in A_F⊗V_F.

## 5. Der Widerspruch bei h=7 und das gesamte Register

Aus §3 gibt es in S₁ und S₂ je einen Nichtnullvektor vom Rang eins; sie müssen unabhängig sein, da S₁∩S₂=0. §4.4 lässt dagegen höchstens eine solche Gerade zu. Widerspruch.

Es bleiben somit keine der drei Gradzeilen:

| Gradmuster | h | Schluss |
|---|---:|---|
| c=3, (0,0,0,1,1) | 6 | §2: zwei Relationsmatrizen im 13-dimensionalen Schnitt; 25 Paare widersprechen Rang drei |
| c=4, (0,0,0,0,1) | 6 | derselbe Schluss, ohne Annahme an ξ |
| c=4, (0,0,0,0,2) | 6 | derselbe Schluss |
| c=4, (0,0,0,0,2) | 7 | §§3–4: zwei Rang-eins-Syzygien gegen höchstens eine |

**Hergeleitet unter den übernommenen Rahmen- und Restbedingungen:** Alle R2-Typen fallen; zusammen mit B sind auch R1a, R1b und R1c sowie der Rang-zwei-Zweig von R2 ausgeschlossen. Dies schließt das Profil 14.7 unter diesen Eingängen aus, nicht die anderen Profile bei m=14. Kein exakter Rang für die ganze Breite 14 wird daraus allein gefolgert.

**Vermutet (für die spätere Gegenlesung besonders wichtig):** Der übergeordnete Hebel ist (2)–(3), nicht die spezifische Gradrechnung. Er ist rein lineare Algebra über F₂ bzw. dem generischen Körper; er sollte sich als eigener kurzer Lemmateil formalisieren lassen. Die einzige endliche Tabelle des neuen Berichts betrifft Unterräume von F₂⁶, ohne Suche nach Brent-Faktoren. Die drei Gradmuster und die Normalendecodierung sind Eingänge aus B und brauchen mit dieser Notiz eine gemeinsame Gegenlesung; die bisherige Gegenlese der Architektur ersetzt diese nicht.

## 6. Reproduktion

**Nachgerechnet:** Das neu geschriebene test.py erzeugt sämtliche 2825 Unterräume von F₂⁶ über Pivotmengen und alle freien Nichtpivotpositionen in reduzierter Zeilenstufenform. Es erzeugt daraus die zwei 3×5-Relationsmatrizen bis zu einem gemeinsamen Labelbasiswechsel. Für sämtliche 2778 unabhängigen Paare mit gemeinsamer Zeilenspannweite ≤5 berechnet es B₀ arithmetisch mittels (4) und zusätzlich direkt als binären Spann der 45-Koordinaten-Tensoren p⊗p⊗l. Dazu kontrolliert es den Rang sechs der Fano-Quadriken und zählt die drei quadratischen Formen mit zwei verschiedenen binären Nullpunkten. Keine Zufallsfilter, kein MILP-Negativresultat. Die neuen generischen Argumente der §§1, 2.1, 2.3, 3–5 werden durch diesen Prüfer nicht ersetzt.

Im ZIP: test.py, ref.txt und run.sh. Voller Lauf:

    PYTHONSAFEPATH=1 ./run.sh

Rückgabecode 0; Laufzeit ca. 0,65 Sekunden, Referenzvergleich zeichengenau. Der Prüfer ist Python-Standardbibliothek, ohne Importlokalitätsannahme. Keine Programme aus B erneut gelaufen; keine Lean-Formalisierung. Nach den drei Ansätzen (gemeinsamer alternierender Kern, 25-Paar-Schnitt, gemeinsame quadratische Fehler) ist die verlangte Registerbearbeitung beendet.
