Außerhalb der Stufen, ungeprüft, kein Status.

# Transfer vom 3×3-Defektprojektor auf ⟨3,2,m⟩

Dot (OpenAI ChatGPT; genaue Modellversion nicht verifiziert), 30.12.2026. Nur gelesen. Quelle: muse-science-researcher/tensor-geometry-333, Stand [6839fd26be](https://github.com/muse-science-researcher/tensor-geometry-333/tree/6839fd26be), [claim 191](https://github.com/muse-science-researcher/tensor-geometry-333/blob/6839fd26be/docs/m6-flag-price-annihilator.md), [claim 192](https://github.com/muse-science-researcher/tensor-geometry-333/blob/6839fd26be/docs/m6-simultaneous-subsets-rigidity.md), [claim 193](https://github.com/muse-science-researcher/tensor-geometry-333/blob/6839fd26be/docs/m6-delta-algebra-sharpness.md). Laienübersetzung der Quelle ist nicht mathematischer Eingang. [H] hergeleitet, [N] exakt nachgerechnet, [Ü] übernommen, [V] vermutet.

## Ergebnis

| Satz | Belegart | Geltungsbereich |
|---|---|---|
| **DP: ein echter Projektor mit Rang δ = R+|Ω|−6m.** | H | alle Körper, jede echte ⟨3,2,m⟩-Zerlegung |
| **SD: Slotdualitäts-Preis.** Der Kern K der *Eingabematrizierung* erzwingt eindeutige Dualfunktionale; sie müssen in einer festen inneren Farbrichtung liegen. Sobald der einzelne Kernblock K_i nicht voll ist, ist der gesamte Ausgabefaktor eindeutig aus den Eingabefaktoren rekonstruierbar. | H/N | breitenunabhängig, nicht nur F₂; ohne kleinere Ränge |
| H6 (69, m=14, 17 Ω): δ=2; nur höchstens zwei gemeinsame Defektrelationen, alle Ω mit lokalem Rang ≤1 besitzen erzwungene Ausgaben. | H/Ü | H6 unter bisheriger Rahmenbeschreibung; kein Ausschluss des ganzen Zweigs |
| Binärer 79er: δ=0; alle 79 Ausgaben aus Eingaben rekonstruiert. Zwei echte künstlich gesplittete Verfahren mit δ=1 bzw.2: 60/56 von 80/81 Ausgaben rekonstruiert. | N | echte Brent-Identitäten, inkl. drei verkürzter Verfahren und zwei Mutanten |

**Einschätzung:** Der bloße Annihilator-Rangtest von claim 192 ist allgemeine lineare Algebra. Der zusätzliche Nutzen für uns liegt darin, dass der Projektor im engen 3×2-Format von *zwei Eingaberelationen* ausgeht und die noch unbekannten Ausgabefaktoren zur Slotdualität zwingt. Die aktuelle abstrakte Fünferkernrechnung enthält jedoch nicht sämtliche physischen Eingabefaktoren; diesen Unterschied darf man nicht übergehen.

## 1. Herleitung des Projektors

[Ü] Die fremden claims 191–193 arbeiten mit der Matrizierung HJ=I₂₇ und Δ=I−JH. Sie erhalten eine gemeinsame Defektmatrix, deren rangbeschränkte Teilblöcke gemeinsame Annullatoren besitzen. Die dort verbleibenden Profile der quadratischen 3×3-Multiplikation sind nicht ausgeschlossen. Claim 193 stellt ausdrücklich abstrakte idempotente Modelle bereit, die das Defektbudget vollständig ausschöpfen, aber keine tatsächlichen Algorithmen sind.

[H] Unser Tensor hat Terme A_i⊗B_i⊗C_i, mit A_i∈Mat(3,2), B_i∈Mat(2,m), C_i∈Mat(m,3) (C in der Datei `pappus79.json` ist transponiert, als 3×m-Ausgabe). Schreibe A_i=L_i R_i mit Rang c_i∈{1,2}, L_i:F^{c_i}→F³ injektiv, R_i:F²→F^{c_i} surjektiv. Betrachte die zyklische Matrizierung auf W=Mat(2,m)⊗F³, Dimension 6m. Slotraum S=⊕_i F^{c_i}. Definiere

    H_i(w)=B_i⊗L_i w,
    J_i(T⊗l)=R_i T C_i l.

Dann HJ=I_W, direkt durch die Brent-Koeffizientenidentität. Auf Basis (b,t,a) ist die Matrix von HJ durch Σ_i B_i[b,t] A_i[a,b′] C_i[t′,a′] gegeben, gleich δ_bb′δ_tt′δ_aa′. Damit H surjektiv, J injektiv; Δ=I_S−JH idempotent, im Δ=ker H=:K, rank Δ=dim K. Da jede Ω-Stelle Breite 2 und jede Y-Stelle Breite 1 besitzt, ergibt sich

    δ = R+|Ω|−6m.                                         (DP)

Für einen hypothetischen H6-69er mit 17 Ω bei m=14 ist δ=69+17−84=2. Das ist eine exakte, vom Profilregister unabhängige Defektbeschreibung, sobald R und |Ω| feststehen. Über F₂ ist das Vorzeichen belanglos. Das ist **nicht** das θ- oder k₂-Symbol der Fünferkerngeometrie.

[H] Wähle eine Basis V:F^δ→S von K. Dann Δ=VU mit UV=I_δ, U:S→F^δ. V kann *allein aus den physischen Eingaben* A_i,B_i bestimmt werden; die Ausgaben bestimmen den komplementären Projektor U. Es gelten für alle Slotblöcke zugleich

    R_i B_j C_i L_j = δ_ij I_{c_i} − V_i U_j.              (1)

Insbesondere jedes Paar S₀,J₀ disjunkter Termgruppen hat Defizite rank Δ_{S₀J₀}, rank Δ_{J₀S₀}≤δ, und ihre Summe ≤δ+rank Δ_{S₀S₀}; dies ist die unverändert übertragene Beobachtung aus claims 191/192. Sie darf nicht pro Paar addiert werden. Sind δ unabhängige Zeilen und Spalten des Projektors verankert, bestimmen diese gemeinsam sämtliche weiteren Einträge. Man braucht keine unabhängigen Annihilatorlagen je Paar.

## 2. Der konkrete neue Slotdualitätstest (SD)

[H] Sei K_i=pr_i(K)⊆F^{c_i} das Bild des tatsächlichen Eingangskerns auf einem Termblock. Für λ∈K_i^⊥ annulliert das auf S durch null fortgesetzte Slotfunktional λ_i den gesamten K. Weil H surjektiv ist, existiert genau ein φ_{i,λ}∈W* mit φ_{i,λ}H=λ_i. Aus (1) bzw. JH=I−Δ folgt

    φ_{i,λ}=λJ_i;
    φ_{i,λ}(T⊗l)=(λR_i) T C_i l.                        (SD)

Insbesondere ist λR_i≠0, falls λ≠0. Schreibe φ als zwei Blöcke von m×3-Koeffizienten, je einen inneren Zeilenindex b. Es muss gelten: Jeder Block ist genau (λR_i)_b mal dasselbe C_i. Falls auch nur eine nichtnullige λ existiert, bestimmt sie C_i vollständig, weil man aus einem nichtverschwindenden Koeffizienten (λR_i)_b dividieren kann. Zwei unabhängige λ müssen dieselbe Ausgabe ergeben. Ein nichtpassendes φ schließt den **physischen Eingabekandidaten** ohne Suche nach C_i aus. □

Äquivalent und kürzer im binären Fall: Für η∈F₂²\{0} bilde H_η, indem jeder Slot B_j⊗L_j auf (η B_j)⊗L_j kontrahiert wird. Für Ω i liefert jede λ mit λR_i=η und λ annihiliert K_i die nötige Zeile

    λ_i ∈ rowspan(H_η)                                  (2)

(eindeutige Lösung, weil H_η surjektiv auf F^{3m} ist). Wenn K_i=0, müssen die entsprechenden Lösungen aller inneren Farben dieselbe Ausgabematrix liefern. Bei Y gilt dasselbe für die einzige innere Farbe. Der Rang von K_i kann unmittelbar aus Löschung des Termblocks gelesen werden:

    dim K_i = c_i − (rank H − rank H_{\hat i}).

Denn K_i besteht genau aus den Slotvektoren, deren Bild im Spann der übrigen Slots liegt. So wird (SD) gegebenenfalls ein kleiner Löschrangtest mit anschließender eindeutiger Dualrekonstruktion. Speziell: Wenn η B_i=0, kann (2) für ein nichtnulliges λ_i nicht erfüllt sein, da die betreffenden Spalten von H_η dann null sind. Das kann K_i bereits erzwingen, bevor ein Ausgabefaktor gewählt wird.

Bei δ=0 besitzt jede Stelle eine eindeutige vollständige Ausgabe. Bei δ=1 besitzen alle Ω (c_i=2) eine eindeutige Ausgabe, bei δ=2 alle Ω mit dim K_i≤1. Über jedem Körper ist der Rest ein lineares Problem der noch nicht bestimmten C_i mit gemeinsamem V. Dabei gilt die Brent-Identität weiterhin als Endtest; die einzelnen SD-Bedingungen werden nicht als hinreichend behauptet, sobald noch unbekannte Ausgaben bestehen.

## 3. Praktischer Pilot und Grenzen

[N] `defect.py` konstruiert H und J direkt aus dem echten binären Pappus79 und prüft HJ=I, Δ²=Δ, rank Δ=δ, im Δ=ker H. Der Slotkern und die Dualfunktionale werden anschließend *ohne* die Ausgaben berechnet, die Rekonstruktion wird erst zum Schluss gegen diese verglichen. Resultat:

| Beispiel | R | δ | rekonstruierte vollständige Ausgaben |
|---|---:|---:|---:|
| echter 79er, m=16 |79|0|79|
| Aufteilung eines Rang-eins-Terms in zwei nichtnullige rechte Faktoren (echte Identität) |80|1|60|
| nochmalige Aufteilung |81|2|56|
| freier rechter Spaltenquotient, m=15, Nullterme entfernt |79|6|62|
| m=14 |78|10|52|
| m=13 |74|12|43|

Bei δ=2 durch die Aufteilungen sind sämtliche 17 Ω weiterhin bestimmt; die konkreten Slotdimensionen stehen in der Referenzausgabe. Diese Positivmodelle sind absichtlich nicht minimal bei verkürzten Breiten. In einer ersten Negativprobe wird eine einzelne binäre B-Koordinate von Term 0 des 79ers geändert. H behält vollen Rang 96 und δ=0; dennoch scheitert die notwendige Slotdualität an acht Termen. Der Projektorrang alleine könnte diese Kandidaten nicht unterscheiden. Zweite Negativprobe: eine erzwungene C-Koordinate mutiert; das rekonstruierte eindeutige C stimmt nicht mehr. Die behauptete Neuheit ist der konkrete Transfer, nicht die Entdeckung des allgemeinen Projektorsatzes.

[H] **Grenze für Teil X und Lean:** Das bisherige Fünferkernmodell kennt insbesondere die gemeinsame Bildfaser der Eingaben in A⊗N und die mögliche Farbwahl, noch nicht alle physischen B_i. Es ist unzulässig, aus einem Bildraum allein V als den echten Eingangskern zu berechnen. Bei Quotientierung von X um k₂ wächst der formal expandierte Slotdefekt um bis zu 6k₂, falls die Originalslots mitgeführt werden. Die direkte zweidimensionale Schranke geht damit ohne Rückführung des physischen Kerns verloren. Das erklärt auch die Rekonstruktionszahlen der drei kleineren positiven Projektionen. Ein neuer Angriff müsste die beiden globalen Defektrelationen an die tatsächlichen Slot- oder Kernwahlen koppeln, anstatt an jeder Farbe einen beliebigen Projektor zu erlauben. Sobald ein konkreter Eingabelift verfügbar ist, ist SD dagegen ein einfacher, Lean-tauglicher, vollständig linearer Abschlusstest. Er ist auch für Ω-Referenzen und große m sinnvoll, wenn das Breitenbudget δ klein bleibt.

[H] Keine neue absolute Rangschranke, kein Ausschluss eines kompletten offenen H6-Profils. Keine Lean-Ausführung. Der Beweis der Projektoridentität und des SD-Tests folgt direkt aus der Brent-Identität und Rang-Nullität; die fremden 3×3-Profile sind kein Eingang. Der POSIX-Lauf im beigefügten kleinen Prüfer vergleicht exakte Referenzen und zwei Gegenproben.
