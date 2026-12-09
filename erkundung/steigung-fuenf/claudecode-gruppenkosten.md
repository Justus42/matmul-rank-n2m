Außerhalb der Stufen, ungeprüft, kein Status.

# Gruppen nach dem A-Faktor und ihre kleinste Inzidenzsumme

**übernommen (Quelle: eigene Rechnung)** — Auftrag: `erkundung/steigung-fuenf/auftrag-claudecode-gruppenkosten.md`. Skript: `erkundung/steigung-fuenf/claudecode-gruppenkosten.py`. Gelesener Stand von `main`: Commit `dde414b9059b47580b07bb3ebfea61c430ec1d8c`.
- **Aufruf** aus der Wurzel des Repos: `python3 -I -B erkundung/steigung-fuenf/claudecode-gruppenkosten.py`. Mit `--voll` kommen alle Gruppen einzeln dazu, mit `--kontrolle` eine Gegenrechnung durch Suche (§4.4).
- **Laufzeit:** 12,7 s für den Lauf im Anhang, 18,1 s mit `--kontrolle` (Python 3.13). Ein Rechenblock, weit unter 30 Minuten.
- **Arithmetik:** exakt über ℚ (`fractions.Fraction`), nur Standardbibliothek. Kein Zufall.
- **Daten:** Das Skript lädt `claudecode-hk-inzidenzen.py` und damit dieselben Verfahren wie dort: die 24 Verfahren mit Δ_A = 0, die fünf mit Δ_A > 0 und die drei b₂-Varianten. Dazu baut es ChatGPTs Beispiel nach, mit zwei und mit drei Kopien von hk3.

## Auf einen Blick

**übernommen (Quelle: eigene Rechnung)** — Die Schritte 1 bis 4 sind vollständig gelaufen, Schritt 5 ebenfalls.
- **Gruppen:** Bei Δ_A = 0 und r = 5m haben die Gruppen ein bis drei Glieder. Zwei (V2)-Partner liegen nie in derselben Gruppe.
- **Kleinste Kosten:** In allen 24 Verfahren mit Δ_A = 0 und b₂ = 0 ist die vorhandene Darstellung schon die kleinste. Die Summe ist 6ℓ, also genau die untere Schranke.
- **Eindeutigkeit:** In den 16 Verfahren mit r = 5m ist die kleinste Basis jeder Gruppe bis auf Skalare eindeutig. Sie ist die vorhandene. Die I_M der Glieder einer Gruppe sind dort paarweise disjunkt.
- **Mittelwert:** genau 3/2 bei r = 5m (dort ℓ = m), sonst darunter.
- **Gegenproben:** ChatGPTs Beispiel und die drei b₂-Varianten erhöhen die Summe um 2, 4 und 1, 2, 2. Die kleinste Basis gibt jeweils den alten Wert und die alte Basis zurück, mit Rang-eins-B und exakten Brent-Gleichungen.
- **Rang-eins-Bedingung:** Sie bindet in keinem der 34 Verfahren. Die kleinste Summe ist mit und ohne sie gleich.
- **Δ_A > 0:** Bei s422a sinkt die Summe von 123 auf 97, bei s422a+hk3 von 141 auf 115. In den drei dual-Verfahren bleibt sie, und sie liegt dort unter 6ℓ.

## 1. Daten und Konventionen

**übernommen (Quelle: eigene Rechnung)** — Konventionen wie in `claudecode-hk-inzidenzen.py`: A_t (3×2), B_t (2×m), C_t (m×3). Ω sind die Terme mit Rang A_t = 2, ℓ = |Ω|. Die übrigen Terme heißen Rang-eins-Terme, |Y| ist ihre Zahl. M_{s,u} = B_u C_s A_u, I_M(s) = {u ∈ Ω : M_{s,u} ≠ 0}.
- **Klassen** wie dort: D0opt (Δ_A = 0, r = 5m, 16 Verfahren), D0sub (Δ_A = 0, r > 5m, 8), D+ (Δ_A > 0, 5), b₂ = 1 (3 Varianten).
- **ChatGPTs Beispiel:** direkte Summe von zwei Kopien hk3. Ein Term mit |I_M| = 2 der ersten Kopie (Produkt 1) wird mit seiner Kopie gemischt: (A, B₁, C₁), (A, B₂, C₂) ↦ (A, B₁, C₁ + C₂), (A, B₂ − B₁, C₂).
  - Das Ergebnis erfüllt die Brent-Gleichungen exakt mit Δ_A = Δ_B = 0. Der markierte Term hat |I_M| = 4 und |I_B| = 2, wie in `chatgpt-inzidenzlemma.md` §1.4 angegeben.
  - Die Variante mit drei Kopien mischt C₁ + C₂ + C₃ und ersetzt B_j durch B_j − B₁ für j = 2, 3. Dort ist |I_M| = 6 am markierten Term.

## 2. Rechenweg

### 2.1 Gruppen und Basiswechsel

**hergeleitet (Prosa)** — Eine Gruppe G besteht aus den Rang-eins-Termen, deren A-Faktoren bis auf Skalar gleich sind. Man schreibt A_s = a_s A_G und zieht a_s in B_s. Die Gruppe trägt A_G ⊗ Σ_{s∈G} B_s ⊗ C_s bei.
- Sind die B_s und die C_s der Gruppe jeweils linear unabhängig, so hat Σ B_s ⊗ C_s den Rang |G|. Dann ist jede Schreibweise mit |G| Termen ein Basiswechsel C'_j = Σ_s Λ_{sj} C_s, B'_j = Σ_s (Λ⁻¹)_{js} B_s.
- Die Ω-Terme und alle A-Faktoren bleiben dabei unverändert, also auch Δ_A und die Blockgleichungen.
- Die Unabhängigkeit gilt in allen Gruppen aller 34 Verfahren (Zeile „B und C je Gruppe unabhängig“ der Rohausgabe).

### 2.2 Kleinste Kosten exakt

**hergeleitet (Prosa)** — In Koordinaten λ ∈ K^G ist c = Σ λ_s C_s. Es ist K_u = {λ : Σ λ_s M_{s,u} = 0}, und c kostet |{u : λ ∉ K_u}|. Für einen Unterraum Z seien R die u mit Z ⊄ K_u, n = |R|, L_S = Z ∩ ⋂_{u∈S} K_u und V_k = Σ_{|S| ≥ n−k} L_S.
- Ein Vektor kostet höchstens k genau dann, wenn er in einem L_S mit |S| ≥ n − k liegt. Jede Basis von Z hat also höchstens dim V_k Vektoren mit Kosten ≤ k.
- Die Kosten einer Basis sind Σ_{k=0}^{n−1} (dim Z − Zahl ihrer Vektoren mit Kosten ≤ k). Daraus folgt die Schranke Σ_{k=0}^{n−1} (dim Z − dim V_k).
- Die gierige Basis, die Stufe für Stufe aus den L_S ergänzt, erreicht dim V_k für jedes k zugleich. Also gilt **kleinste Kosten = Σ_{k=0}^{n−1} (dim Z − dim V_k)**.
- Die L_S sind über ℚ definiert, und Dimensionen von Summen und Schnitten ändern sich bei Körpererweiterung nicht. Der Wert gilt deshalb über jedem Erweiterungskörper von ℚ. Eine Aufzählung über einem großen Körper ist nicht nötig.
- **Eindeutigkeit bis auf Skalare und Reihenfolge:** Sie liegt genau dann vor, wenn auf jeder Stufe k die L_S mit |S| = n − k, die nicht in V_{k−1} liegen, Geraden sind, und zwar genau dim V_k − dim V_{k−1} viele. Ein solches L_S der Dimension ≥ 2 liefert über einem unendlichen Körper unendlich viele Wahlen.

**übernommen (Quelle: eigene Rechnung)** — Das Skript berechnet alle L_S, die V_k, die kleinsten Kosten und eine gierige Basis. Es prüft, dass die direkt gezählten Kosten dieser Basis den Wert der Formel ergeben.

### 2.3 Rang-eins-Bedingung auf der B-Seite

**hergeleitet (Prosa)** — Gesucht sind Basen, bei denen alle B'_j Rang eins haben. Es sei W_B = span{B_s}.
- **Fall 1, alle B_s = u_s b_sᵀ vom Rang eins, b_s unabhängig:** Σ μ_s B_s = [μ_s u_s]·[b_sᵀ] hat den Rang der 2×|G|-Matrix [μ_s u_s]. Er ist eins genau dann, wenn die Glieder mit μ_s ≠ 0 dieselbe Spalte u_s bis auf Skalar haben. Die Rang-eins-Matrizen in W_B bilden also die Vereinigung der Unterräume W_c = span{B_s : s in Spaltenklasse c}.
- **Fall 2, |G| = 2 mit einem Rang-zwei-B:** Die 2×2-Minoren von μ₁B₁ + μ₂B₂ sind binäre quadratische Formen. Ihre gemeinsamen rationalen Nullstellen sind die Rang-eins-Punkte. Bei den b₂-Varianten sind es genau zwei Punkte, nämlich die alten B_s und B_t vor der Mischung.
- **Folgerung:** Ist W_B die direkte Summe der W_c und enthält es keine weiteren Rang-eins-Matrizen, so ist jede Rang-eins-Basis eine Vereinigung von Basen der W_c. Die dualen C'-Basen sind dann genau die Vereinigungen von Basen der Z_c = Ann(Σ_{c'≠c} W_{c'}). Die kleinsten Kosten mit Rang-eins-B' sind Σ_c (kleinste Kosten von Z_c).
- Bei einer einzigen Spaltenklasse ist ganz W_B vom Rang eins, und die Bedingung schränkt nichts ein.

### 2.4 Untere Schranke und Gleichheit

**hergeleitet (Prosa)** — Nach `chatgpt-inzidenzlemma.md` §1.2 gilt bei Δ_A = 0 für jede Darstellung Σ_s |I_M(s)| ≥ 6ℓ, auch mit Rang-zwei-B_s. Ein Basiswechsel in einer Gruppe lässt Ω und Δ_A unverändert, also gilt die Schranke auch für jede Wahl der Gruppenbasen. Die Gruppen sind disjunkt, und die Kosten addieren sich. Ist die vorhandene Summe gleich 6ℓ, so ist darum jede Gruppe schon für sich kleinst. Die Rechnung bestätigt das unabhängig davon.

### 2.5 Disjunkte Inzidenzen erzwingen die vorhandene Basis

**hergeleitet (Prosa)** — Es seien die I_M(s), s ∈ G, paarweise disjunkt. Dann sieht jedes u höchstens ein Glied, und λ kostet Σ_{s : λ_s ≠ 0} |I_M(s)|.
- Für eine Basis Λ gibt es nach der Leibniz-Formel eine Permutation π mit Λ_{π(j),j} ≠ 0 für alle j. Also kostet die Basis mindestens Σ_j |I_M(π(j))| = Σ_s |I_M(s)|, und die vorhandene Basis ist kleinst.
- Haben alle Glieder |I_M(s)| ≥ 1, so herrscht Gleichheit nur, wenn jede Spalte von Λ ein Vielfaches eines Einheitsvektors ist. Die vorhandene Basis ist dann die einzige kleinste, bis auf Skalare und Reihenfolge.
- Das gilt über jedem Körper. Ein Glied mit |I_M| = 0 hebt die Eindeutigkeit auf. Das ist der Fall der nicht eindeutigen Gruppen in D0sub.

## 3. Schritt 1: Gruppen

**übernommen (Quelle: eigene Rechnung)** — Gruppengrößen in der Form Größe:Anzahl stehen in der Tabelle in §5. Zusammengefasst nach Klasse:

| Klasse | Verfahren | Gruppen mit \|G\| ≥ 2 | Größen | I_M der Glieder paarweise disjunkt |
|---|---|---|---|---|
| D0opt | 16 | 102 | 2 und 3 | 102 von 102 |
| D0sub | 8 | 33 | 2 bis 8 | 33 von 33 |
| D+ | 5 | 30 | 2 bis 4 | 8 von 30 |
| b₂ = 1 | 3 | 17 | 2 und 3 | 14 von 17 |
| ChatGPT-Beispiel | 2 | 24 | 2 und 3 | 22 von 24 |

**übernommen (Quelle: eigene Rechnung)** — Einzelheiten zu D0opt:
- **Ohne mehrgliedrige Gruppen:** HK5, nf5, hk5-bw und hk3. Dort hat jeder Rang-eins-Term einen eigenen A-Faktor.
- **Nur Zweiergruppen:** HK6 (12) und hk5+hk5 (20). **Nur Dreiergruppen:** hk45 (12).
- **Gemischt:** In HK7, HK8, s422e und den Summen kommen Gruppen der Größen 1, 2 und 3 nebeneinander vor.
- **Spalten u_s:** In 68 der 102 Gruppen haben alle Glieder dieselbe Spalte u_s bis auf Skalar. Dann ist ganz W_B vom Rang eins. In 34 Gruppen sind die Spalten alle verschieden. Die Zeilen b_s sind in jeder Gruppe verschieden.

**übernommen (Quelle: eigene Rechnung)** — Zusammenhang mit den (V2)-Paaren in D0opt. (V2)-Partner sind die beiden Rang-eins-Terme einer Eingabelinie: dasselbe x und dasselbe b, verschiedenes y.
- **Kein Paar in einer Gruppe:** Zwei (V2)-Partner liegen in keinem Verfahren in derselben Gruppe. Das folgt schon aus dem verschiedenen y.
- **Partner einer Gruppe:** Bei 66 der 102 Gruppen mit |G| ≥ 2 bilden die Partner der Glieder wieder genau eine Gruppe derselben Größe. Bei 36 verteilen sie sich auf mehrere Gruppen.
- **Spaltenklassen:** Bilden die Partner genau eine Gruppe, so hat die Gruppe immer nur eine Spaltenklasse (66 von 66). Umgekehrt haben 68 Gruppen nur eine Spaltenklasse, davon 2 mit verteilten Partnern (je eine in s422e+hk3 und hk7+hk3).
- **Größe eins:** Von 223 Einzeltermen hat bei 166 auch der Partner eine eigene Gruppe. Bei 57 liegt der Partner in einer Gruppe mit |G| ≥ 2.

## 4. Schritt 2: kleinste Kosten je Gruppe

### 4.1 Zweiergruppen auf P¹

**übernommen (Quelle: eigene Rechnung)** — Bei |G| = 2 ist der Spann der C_s eine Ebene, also P¹. Jedes relevante K_u ist entweder 0 oder ein Punkt. Ein Punkt p mit Vielfachheit μ(p), der Zahl der u mit K_u = p, kostet N − μ(p), wobei N die Zahl der relevanten u ist.
- **D0opt:** Kein K_u ist 0. Es gibt genau zwei Punkte, und die beiden vorhandenen C_s liegen genau auf ihnen. Die Vielfachheiten sind (1,1), (2,2) oder (2,1).
- **Folge:** Jeder andere Punkt kostet N, mehr als jeder der beiden. Die vorhandene Basis ist die einzige kleinste. Das ist der Fall |G| = 2 von §2.5: K_u = Punkt des anderen Glieds heißt u ∈ I_M nur eines Glieds.
- **ChatGPT-Beispiel:** Die gemischte Gruppe hat dieselben zwei Punkte mit Vielfachheit (2,2). C₁ + C₂ liegt aber auf keinem und kostet 4 statt 2.
- **b₂-Varianten:** In der gemischten Gruppe liegt ein vorhandener C-Vektor auf keinem der beiden Punkte. Signatur (1,1;1,0) bei s422e-b2, (2,2;2,0) bei HK7-b2 und HK8-b2.
- **D+ (s422a):** Zwei u mit K_u = 0, dazu ein Punkt der Vielfachheit 3 und einer der Vielfachheit 1. Die vorhandenen C_s liegen oft nicht auf diesen Punkten.

### 4.2 Vergleich mit der vorhandenen Darstellung

**übernommen (Quelle: eigene Rechnung)** — Je Gruppe: vorhandene Kosten Σ_{s∈G} |I_M(s)|, kleinste Kosten ohne Nebenbedingung und kleinste Kosten mit Rang-eins-B'.

| Klasse | Gruppen mit \|G\| ≥ 2 | vorhanden = kleinste | kleinste ohne = mit Rang-eins-B' | kleinste Basis eindeutig (ohne / mit Bedingung) |
|---|---|---|---|---|
| D0opt | 102 | 102 | 102 | 102 / 102 |
| D0sub | 33 | 33 | 33 | 8 / 13 |
| D+ | 30 | 8 | 30 | 26 / 26 |
| b₂ = 1 | 17 | 14 | 17 | 17 / 17 |
| ChatGPT-Beispiel | 24 | 22 | 24 | 24 / 24 |

**übernommen (Quelle: eigene Rechnung)** — Einzelheiten:
- **D0sub:** Die nicht eindeutigen Gruppen enthalten ein Glied mit |I_M| = 0 (naiv, schul-8, strassen+4, hk3+sb1, hk5+sb1, st+st, hk3+st). Seine Richtung ist frei, solange sie nicht in die übrigen Glieder fällt. Mit Rang-eins-Bedingung werden in hk3+sb1 und hk5+sb1 fünf davon eindeutig, weil die Spaltenklassen die Wahl festlegen.
- **D+:** In s422a sinken 8 von 11 Gruppen, etwa eine Zweiergruppe von 11 auf 8 und eine Dreiergruppe von 18 auf 11. In s422a+hk3 sinken ebenfalls 8 von 13. Die kleinste Basis kann rationale Einträge wie 5/3 haben.
- **D+, Eindeutigkeit:** Die kleinste Basis ist in 26 der 30 Gruppen eindeutig, mit und ohne Bedingung.
- **Rang-eins-Bedingung:** In allen 34 Verfahren gleich der kleinsten Summe ohne Bedingung.

### 4.3 Neubau mit der kleinsten Basis

**übernommen (Quelle: eigene Rechnung)** — Für jedes Verfahren baut das Skript zwei neue Darstellungen: alle Gruppen durch ihre gierige kleinste Basis ersetzt, einmal ohne und einmal mit Rang-eins-Bedingung.
- **Brent-Gleichungen:** In beiden Fällen in allen 34 Verfahren exakt erfüllt.
- **B-Ränge:** Kein B'_j hat Rang zwei. Das gilt auch ohne Nebenbedingung, weil die gierige Basis dort zufällig Rang-eins-Basen trifft.
- **Δ_A, Δ_B:** Δ_A ist unverändert. Bei den b₂-Varianten fällt Δ_B von 1 auf 0, sonst ist es unverändert.
- **Gegenzählung:** Die Inzidenzsumme wurde am neuen Verfahren mit `claudecode-hk-inzidenzen.py` neu gezählt. Sie ist gleich der Summe der kleinsten Gruppenkosten.

### 4.4 Gegenrechnung durch Suche

**übernommen (Quelle: eigene Rechnung)** — Mit `--kontrolle` sucht das Skript für alle Gruppen der Größen 2 und 3 die billigste Basis aus kleinen ganzzahligen Vektoren: Einträge in [−2, 2] bei |G| = 2, in [−1, 1] bei |G| = 3. Die Suche kann nur eine obere Schranke liefern.
- **Gleich:** in 174 von 179 Gruppen.
- **Höher:** in 5 Gruppen von s422a und s422a+hk3. Dort hat die kleinste Basis Einträge außerhalb des Suchkastens, etwa (1, −3, 5/3) oder (1, 3).
- **Niedriger:** in keiner Gruppe.

## 5. Schritt 3: Summen

**übernommen (Quelle: eigene Rechnung)** — Spalten: Zahl der Rang-eins-Terme |Y|, Gruppengrößen als Größe:Anzahl, vorhandene und kleinste Inzidenzsumme, untere Schranke 6ℓ. Die kleinste Summe ist mit und ohne Rang-eins-Bedingung gleich. Mittelwert = kleinste Summe / |Y|.

| Verfahren | Klasse | m | ℓ | r | \|Y\| | Gruppengrößen | vorhanden | kleinste | 6ℓ | Mittelwert |
|---|---|---|---|---|---|---|---|---|---|---|
| HK5 | D0opt | 5 | 5 | 25 | 20 | 1:20 | 30 | 30 | 30 | 3/2 |
| HK6 | D0opt | 6 | 6 | 30 | 24 | 2:12 | 36 | 36 | 36 | 3/2 |
| HK7 | D0opt | 7 | 7 | 35 | 28 | 1:20 2:4 | 42 | 42 | 42 | 3/2 |
| HK8 | D0opt | 8 | 8 | 40 | 32 | 1:12 2:7 3:2 | 48 | 48 | 48 | 3/2 |
| s422e | D0opt | 5 | 5 | 25 | 20 | 1:12 2:4 | 30 | 30 | 30 | 3/2 |
| nf5 | D0opt | 5 | 5 | 25 | 20 | 1:20 | 30 | 30 | 30 | 3/2 |
| nf7 | D0opt | 7 | 7 | 35 | 28 | 1:20 2:4 | 42 | 42 | 42 | 3/2 |
| hk45 | D0opt | 9 | 9 | 45 | 36 | 3:12 | 54 | 54 | 54 | 3/2 |
| hk3 | D0opt | 3 | 3 | 15 | 12 | 1:12 | 18 | 18 | 18 | 3/2 |
| hk5+hk3 | D0opt | 8 | 8 | 40 | 32 | 1:14 2:9 | 48 | 48 | 48 | 3/2 |
| s422e+hk3 | D0opt | 8 | 8 | 40 | 32 | 1:17 2:6 3:1 | 48 | 48 | 48 | 3/2 |
| hk5+hk5 | D0opt | 10 | 10 | 50 | 40 | 2:20 | 60 | 60 | 60 | 3/2 |
| hk5+s422e | D0opt | 10 | 10 | 50 | 40 | 1:23 2:7 3:1 | 60 | 60 | 60 | 3/2 |
| hk7+hk3 | D0opt | 10 | 10 | 50 | 40 | 1:21 2:8 3:1 | 60 | 60 | 60 | 3/2 |
| hk5-bw | D0opt | 5 | 5 | 25 | 20 | 1:20 | 30 | 30 | 30 | 3/2 |
| s422e-bw | D0opt | 5 | 5 | 25 | 20 | 1:12 2:4 | 30 | 30 | 30 | 3/2 |
| naiv | D0sub | 5 | 0 | 30 | 30 | 5:6 | 0 | 0 | 0 | 0 |
| strassen+4 | D0sub | 2 | 1 | 11 | 10 | 1:6 2:2 | 6 | 6 | 6 | 3/5 |
| schul-1 | D0sub | 1 | 0 | 6 | 6 | 1:6 | 0 | 0 | 0 | 0 |
| hk3+st | D0sub | 5 | 4 | 26 | 22 | 1:12 2:2 3:2 | 24 | 24 | 24 | 12/11 |
| st+st | D0sub | 4 | 2 | 22 | 20 | 2:6 4:2 | 12 | 12 | 12 | 3/5 |
| hk3+sb1 | D0sub | 4 | 3 | 21 | 18 | 1:10 2:4 | 18 | 18 | 18 | 1 |
| hk5+sb1 | D0sub | 6 | 5 | 31 | 26 | 1:20 2:3 | 30 | 30 | 30 | 15/13 |
| schul-8 | D0sub | 8 | 0 | 48 | 48 | 8:6 | 0 | 0 | 0 | 0 |
| s422e-b2 | b₂ = 1 | 5 | 5 | 25 | 20 | 1:12 2:4 | 31 | 30 | 30 | 3/2 |
| HK7-b2 | b₂ = 1 | 7 | 7 | 35 | 28 | 1:20 2:4 | 44 | 42 | 42 | 3/2 |
| HK8-b2 | b₂ = 1 | 8 | 8 | 40 | 32 | 1:12 2:7 3:2 | 50 | 48 | 48 | 3/2 |
| hk3+hk3 gemischt | ChatGPT | 6 | 6 | 30 | 24 | 2:12 | 38 | 36 | 36 | 3/2 |
| hk3+hk3+hk3 gemischt | ChatGPT | 9 | 9 | 45 | 36 | 3:12 | 58 | 54 | 54 | 3/2 |
| s422a | D+ | 7 | 8 | 35 | 27 | 1:2 2:8 3:3 | 123 | 97 | 48 | 97/27 |
| dual-321 | D+ | 1 | 2 | 6 | 4 | 1:4 | 6 | 6 | 12 | 3/2 |
| hk5+dual | D+ | 6 | 7 | 31 | 24 | 1:16 2:4 | 36 | 36 | 42 | 3/2 |
| hk3+dual | D+ | 4 | 5 | 21 | 16 | 1:12 2:2 | 24 | 24 | 30 | 3/2 |
| s422a+hk3 | D+ | 10 | 11 | 50 | 39 | 1:7 2:8 3:4 4:1 | 141 | 115 | 66 | 115/39 |

**übernommen (Quelle: eigene Rechnung)** — Vergleich mit 3/2 und mit 6ℓ:
- **Δ_A = 0 (24 Verfahren):** kleinste Summe = vorhandene = 6ℓ. Der Mittelwert ist 6ℓ/(6m − 2ℓ). Er ist 3/2 genau bei ℓ = m, also in allen 16 D0opt-Verfahren, und kleiner in allen 8 D0sub-Verfahren.
- **b₂-Varianten und ChatGPT-Beispiel:** Die vorhandene Summe liegt über 6ℓ. Die kleinste Summe fällt auf 6ℓ, der Mittelwert auf 3/2.
- **D+:** Bei s422a und s422a+hk3 bleibt der Mittelwert weit über 3/2, die kleinste Summe über 6ℓ. Bei den drei dual-Verfahren liegt die Summe unter 6ℓ. Die Schranke setzt die Blockgleichungen voraus, die am dual-Block verletzt sind (`claudecode-hk-inzidenzen.md` §5).

## 6. Schritt 4: Gegenproben

**übernommen (Quelle: eigene Rechnung)** — ChatGPTs Beispiel (§1):
- **Zwei Kopien:** Die gemischte Gruppe kostet 4 + 2 = 6 statt 2 + 2. Kleinste Kosten 4, mit Rang-eins-B' ebenfalls 4, eindeutig. Gesamt 38 → 36 = Wert von hk3+hk3.
- **Drei Kopien:** gemischte Gruppe 6 + 2 + 2 = 10 → 6. Gesamt 58 → 54 = Wert von hk3+hk3+hk3.
- **Rang eins:** Die Glieder der gemischten Gruppe haben dieselbe Spalte v (eine Spaltenklasse). Ganz W_B ist also vom Rang eins, und die Bedingung schränkt nicht ein.
- **Rückkehr:** Die kleinste Basis ist eindeutig. Weil die alte Basis die Kosten 4 bzw. 6 hat, ist sie diese Basis. Die kleinsten Kosten geben also den alten Wert und die alte Darstellung zurück.

**übernommen (Quelle: eigene Rechnung)** — Die drei b₂-Varianten:

| Variante | gemischte Gruppe (Produkte) | vorhanden | kleinste | W_B | Gesamt vorhanden → kleinste |
|---|---|---|---|---|---|
| s422e-b2 | 2, 13 | 1 + 2 = 3 | 2 | zwei Rang-eins-Punkte | 31 → 30 |
| HK7-b2 | 5, 14 | 2 + 4 = 6 | 4 | zwei Rang-eins-Punkte | 44 → 42 |
| HK8-b2 | 2, 8 | 2 + 4 = 6 | 4 | zwei Rang-eins-Punkte | 50 → 48 |

- **Rang-eins-Punkte:** In W_B = span{B_s + B_t, B_t} gibt es genau zwei, B_s und B_t. Die einzige Rang-eins-Basis ist also die alte vor der Mischung, und sie ist kleinst.
- **Ergebnis:** Der Neubau hat Δ_B = 0 und die Inzidenzsumme 6ℓ von s422e, HK7 und HK8.

**übernommen (Quelle: eigene Rechnung)** — Die fünf Verfahren mit Δ_A > 0, nur zum Vergleich:
- **s422a:** 11 Gruppen mit |G| ≥ 2, alle mit einer Spaltenklasse. Keine hat disjunkte I_M, und nur 3 sind schon kleinst. Summe 123 → 97, Mittelwert 97/27.
- **s422a+hk3:** Summe 141 → 115, also dieselbe Senkung um 26 wie bei s422a.
- **dual-321, hk5+dual, hk3+dual:** Die vorhandene Darstellung ist kleinst, mit Summe 6, 36 und 24, jeweils unter 6ℓ.

## 7. Schritt 5: gleiche B- oder C-Faktoren

**hergeleitet (Prosa)** — Gruppen mit gleichem C bis auf Skalar ändern die Kosten nie. M_{s,u} hängt nur von C_s ab, und ein Wechsel der (A, B)-Paare lässt das gemeinsame C stehen. Gruppen mit gleichem B erlauben einen Wechsel der C bei dualem Wechsel der A. Die A' bleiben genau dann alle vom Rang eins, wenn die A-Faktoren ein gemeinsames x oder ein gemeinsames y haben („kombinierbar“).

**übernommen (Quelle: eigene Rechnung)** — Ergebnisse:
- **D0opt, b₂-Varianten, ChatGPT-Beispiel:** Es gibt keine Terme mit gleichem B oder gleichem C.
- **D0sub:** kombinierbare B-Gruppen in naiv, schul-1, schul-8, hk3+sb1 und hk5+sb1. Nicht kombinierbare B-Gruppen gibt es in strassen+4, hk3+st und st+st. Senkung: keine. Bei ℓ = 0 sind alle Kosten null, sonst liegt die Summe schon auf 6ℓ.
- **D+:** je eine kombinierbare B-Gruppe der Größe 2 in s422a, s422a+hk3, dual-321, hk5+dual und hk3+dual. In s422a und s422a+hk3 senkt sie die vorhandene Summe um 2.
- **Nach den Gruppenminima:** Ersetzt man zuerst die A-Gruppen durch ihre kleinste Basis, so senkt die B-Gruppe nichts mehr. Schritt 5 senkt die Kosten in keinem Verfahren unter die Summe der kleinsten A-Gruppenkosten.

## 8. Beobachtete Muster

**übernommen (Quelle: eigene Rechnung)** —
1. **Schranke erreicht:** Bei Δ_A = 0 und b₂ = 0 ist die vorhandene Darstellung kleinst. Die kleinste Inzidenzsumme ist genau 6ℓ (24 von 24 Verfahren). Der Mittelwert ist 3/2 genau bei r = 5m, darunter bei r > 5m.
2. **Starrheit bei r = 5m:** In allen 102 Gruppen mit |G| ≥ 2 der 16 D0opt-Verfahren sind die I_M der Glieder paarweise disjunkt. Nach §2.5 ist die vorhandene Basis dann die einzige kleinste. Zwei (V2)-Partner liegen nie in einer Gruppe.
3. **Mischung wird rückgängig gemacht:** ChatGPTs Beispiel und die drei b₂-Varianten erhöhen die Summe nur in der gemischten Gruppe. Dort, und nur dort, sind die I_M nicht disjunkt. Die kleinste Basis ist die alte, mit Rang-eins-B und Δ_B = 0.
4. **Rang-eins-Bedingung ohne Wirkung:** In allen 34 Verfahren ist die kleinste Summe mit Rang-eins-B' gleich der ohne. W_B ist entweder ganz vom Rang eins (eine Spaltenklasse) oder zerfällt in Spaltenklassen.
5. **Δ_A > 0:** In s422a und s422a+hk3 ist die vorhandene Darstellung weit von der kleinsten entfernt (Senkung um 26). Die kleinste Summe bleibt dort über 6ℓ, der Mittelwert über 3/2. In den dual-Verfahren liegt die Summe unter 6ℓ.

## 9. Einordnung und Grenzen

**hergeleitet (Prosa)** — K₀ in der Fassung des Auftrags verlangt kleinste Summe ≤ (3/2)·|Y|. Mit der unteren Schranke 6ℓ und |Y| = 6m − 2ℓ folgt daraus ℓ ≤ m. An den Daten fällt die kleinste Summe bei Δ_A = 0 immer mit 6ℓ zusammen. Damit ist die Fassung dort gleichwertig zu ℓ ≤ m selbst, und das gilt in allen Daten. Die Daten können die Fassung also nicht von K₀ trennen.

**hergeleitet (Prosa)** — Die Gruppenrechnung erfasst nur Basiswechsel innerhalb einer A-Gruppe, dazu in Schritt 5 innerhalb einer B-Gruppe. Bei Δ_A = 0 ist das trotzdem das Minimum über alle Darstellungen mit derselben Zahl ℓ, weil die Daten die allgemeine Schranke 6ℓ erreichen. Bei D+ ist das nicht so: Andere Umformungen könnten dort tiefer kommen.

**offen** — Folgende Fragen bleiben:
- **Disjunktheit:** Ob die Disjunktheit der I_M in den A-Gruppen aus Δ_A = 0, r = 5m und der Rahmenbedingung folgt, habe ich nicht untersucht. Sie ergäbe mit §2.5 die Eindeutigkeit.
- **Summe:** Ob die kleinste Summe bei Δ_A = 0 stets 6ℓ ist, habe ich ebenfalls nicht untersucht. Das ist die Frage nach Gleichheit in der Schranke von §2.4, wenn man nur Gruppenwechsel erlaubt.
- **Verfahren mit ℓ > m:** Ein Verfahren mit Δ_A = 0 und ℓ > m liegt nicht vor. Für den Kern 24 gibt es keinen Rahmen. Nur dort könnte die Rechnung K₀ prüfen.

**offen** — Grenzen der Daten:
- **Unabhängigkeit:** Wie in `claudecode-hk-inzidenzen.md` §7 sind die unabhängigen D0opt-Quellen im Wesentlichen HK5 bis HK8 und s422e. Die Summen und Basiswechsel sind daraus gebaut.
- **Körper:** Rechnung über ℚ. Die Werte gelten über jedem Erweiterungskörper von ℚ (§2.2). Charakteristik p ist nicht untersucht.
- **Rang-eins-Analyse:** Sie deckt nur die beiden Fälle von §2.3 ab. Beide treten in allen Gruppen der Daten ein; einen anderen Fall meldet das Skript als „nicht behandelt“, und er kommt nicht vor.

## Lesebasis

**übernommen (Quelle: eigene Rechnung)** — Gelesen:
- `CLAUDE.md` und der Auftrag.
- `erkundung/steigung-fuenf/chatgpt-inzidenzlemma.md` ganz.
- `erkundung/steigung-fuenf/claudecode-hk-inzidenzen.py` ganz, `claudecode-hk-inzidenzen.md` bis zum Anfang der Rohausgabe.
- Aus `erkundung/claudecode-traeger-deltaA0.md` die Aussagen V1 bis V3. Aus `erkundung/claudecode-traeger-deltaA0.py` Kopf, Hilfsfunktionen, `Scheme` bis `dual_basis_321` und `main`.
- `erkundung/steigung-fuenf/claude/fable-gemeinsame-groesse.md` §§0, 1, 5 und den Anfang von §2.
- Unter `versuche/` die Dateinamen und eine Suche nach „Inzidenz“. Kein Eintrag betrifft Gruppenkosten. Einen gescheiterten Ansatz lege ich nicht ab, weil die Rechnung lief.

Aus dem Projektgedächtnis wurde nichts eingeblendet. Keine Subagenten, keine Fremdmodelle.

## Anhang: Rohausgabe

`python3 -I -B erkundung/steigung-fuenf/claudecode-gruppenkosten.py`, vollständig. Produktnummern und Kernindizes zählen ab 1. Bei den b₂-Varianten und den ChatGPT-Beispielen stehen die mehrgliedrigen Gruppen einzeln.

```
=== 3x2x5-r25-hk71  Klasse D0opt  m=5 r=25 l=5 |Y|=20  Delta_A=0 Delta_B=0  Brent verletzt 0 von 900
  Schritt 1: Gruppengroessen 1:20   B und C je Gruppe unabhaengig: 20 von 20
    Rang-eins-Punkte von W_B (|G|, Art, Zahl der Klassen): 
    (V2)-Partner (gleiche Eingabelinie) der Gruppenglieder: |G|=1, 1 Spaltenklasse: Partner bilden genau eine Gruppe:20
    I_M der Glieder paarweise disjunkt: 0 von 0 Gruppen mit |G| >= 2; Gruppen mit einem Glied |I_M| = 0: 0
    Gruppen mit |G| >= 2: 0; kleinste Basis eindeutig bis auf Skalare: ohne Nebenbedingung 0, mit Rang-eins-B' 0; vorhandene Basis ist eine kleinste: 0
    Gruppen (|G|, vorhanden, kleinste, kleinste mit Rang-eins-B'): 1,1,1,1:10  1,2,2,2:10
    kleinste Basis ohne Nebenbedingung, neu gebaut: Brent verletzt 0, Delta_A=0, Delta_B=0, Inzidenzsumme neu gezaehlt 30, Rang-zwei-B' 0
    kleinste Basis mit Rang-eins-B', neu gebaut: Brent verletzt 0, Delta_A=0, Delta_B=0, Inzidenzsumme neu gezaehlt 30, Rang-zwei-B' 0
  Schritt 3: Inzidenzsumme vorhanden 30, kleinste 30, kleinste mit Rang-eins-B' 30; 6l = 30; |Y| = 20; Mittelwert kleinste/|Y| = 3/2 (3/2 = 3/2)
  Schritt 5: keine Gruppen mit gleichem B oder C; Senkung durch kombinierbare B-Gruppen: 0, nach Ersetzen der A-Gruppen durch ihre kleinste Basis mit Rang-eins-B': 0

=== 3x2x6-r30-hk71  Klasse D0opt  m=6 r=30 l=6 |Y|=24  Delta_A=0 Delta_B=0  Brent verletzt 0 von 1296
  Schritt 1: Gruppengroessen 2:12   B und C je Gruppe unabhaengig: 12 von 12
    Rang-eins-Punkte von W_B (|G|, Art, Zahl der Klassen): 2|Spalten|1:12
    (V2)-Partner (gleiche Eingabelinie) der Gruppenglieder: |G|=2, 1 Spaltenklasse: Partner bilden genau eine Gruppe:12
  Schritt 2, |G| = 2, Lage auf P^1 (u mit K_u = 0, Vielfachheiten der Punkte K_u, Vielfachheiten der beiden vorhandenen Punkte): 0;(1, 1);(1, 1):6  0;(2, 2);(2, 2):6
    I_M der Glieder paarweise disjunkt: 12 von 12 Gruppen mit |G| >= 2; Gruppen mit einem Glied |I_M| = 0: 0
    Gruppen mit |G| >= 2: 12; kleinste Basis eindeutig bis auf Skalare: ohne Nebenbedingung 12, mit Rang-eins-B' 12; vorhandene Basis ist eine kleinste: 12
    Gruppen (|G|, vorhanden, kleinste, kleinste mit Rang-eins-B'): 2,2,2,2:6  2,4,4,4:6
    kleinste Basis ohne Nebenbedingung, neu gebaut: Brent verletzt 0, Delta_A=0, Delta_B=0, Inzidenzsumme neu gezaehlt 36, Rang-zwei-B' 0
    kleinste Basis mit Rang-eins-B', neu gebaut: Brent verletzt 0, Delta_A=0, Delta_B=0, Inzidenzsumme neu gezaehlt 36, Rang-zwei-B' 0
  Schritt 3: Inzidenzsumme vorhanden 36, kleinste 36, kleinste mit Rang-eins-B' 36; 6l = 36; |Y| = 24; Mittelwert kleinste/|Y| = 3/2 (3/2 = 3/2)
  Schritt 5: keine Gruppen mit gleichem B oder C; Senkung durch kombinierbare B-Gruppen: 0, nach Ersetzen der A-Gruppen durch ihre kleinste Basis mit Rang-eins-B': 0

=== 3x2x7-r35-hk71  Klasse D0opt  m=7 r=35 l=7 |Y|=28  Delta_A=0 Delta_B=0  Brent verletzt 0 von 1764
  Schritt 1: Gruppengroessen 1:20 2:4   B und C je Gruppe unabhaengig: 24 von 24
    Rang-eins-Punkte von W_B (|G|, Art, Zahl der Klassen): 2|Spalten|2:4
    (V2)-Partner (gleiche Eingabelinie) der Gruppenglieder: |G|=1, 1 Spaltenklasse: Partner bilden genau eine Gruppe:12  |G|=1, 1 Spaltenklasse: Partner verteilt:8  |G|=2, 2 Spaltenklassen: Partner verteilt:4
  Schritt 2, |G| = 2, Lage auf P^1 (u mit K_u = 0, Vielfachheiten der Punkte K_u, Vielfachheiten der beiden vorhandenen Punkte): 0;(2, 1);(1, 2):3  0;(2, 2);(2, 2):1
    I_M der Glieder paarweise disjunkt: 4 von 4 Gruppen mit |G| >= 2; Gruppen mit einem Glied |I_M| = 0: 0
    Gruppen mit |G| >= 2: 4; kleinste Basis eindeutig bis auf Skalare: ohne Nebenbedingung 4, mit Rang-eins-B' 4; vorhandene Basis ist eine kleinste: 4
    Gruppen (|G|, vorhanden, kleinste, kleinste mit Rang-eins-B'): 1,1,1,1:11  1,2,2,2:9  2,3,3,3:3  2,4,4,4:1
    kleinste Basis ohne Nebenbedingung, neu gebaut: Brent verletzt 0, Delta_A=0, Delta_B=0, Inzidenzsumme neu gezaehlt 42, Rang-zwei-B' 0
    kleinste Basis mit Rang-eins-B', neu gebaut: Brent verletzt 0, Delta_A=0, Delta_B=0, Inzidenzsumme neu gezaehlt 42, Rang-zwei-B' 0
  Schritt 3: Inzidenzsumme vorhanden 42, kleinste 42, kleinste mit Rang-eins-B' 42; 6l = 42; |Y| = 28; Mittelwert kleinste/|Y| = 3/2 (3/2 = 3/2)
  Schritt 5: keine Gruppen mit gleichem B oder C; Senkung durch kombinierbare B-Gruppen: 0, nach Ersetzen der A-Gruppen durch ihre kleinste Basis mit Rang-eins-B': 0

=== 3x2x8-r40-hk71  Klasse D0opt  m=8 r=40 l=8 |Y|=32  Delta_A=0 Delta_B=0  Brent verletzt 0 von 2304
  Schritt 1: Gruppengroessen 1:12 2:7 3:2   B und C je Gruppe unabhaengig: 21 von 21
    Rang-eins-Punkte von W_B (|G|, Art, Zahl der Klassen): 2|Spalten|1:2  2|Spalten|2:5  3|Spalten|1:2
    (V2)-Partner (gleiche Eingabelinie) der Gruppenglieder: |G|=1, 1 Spaltenklasse: Partner bilden genau eine Gruppe:8  |G|=1, 1 Spaltenklasse: Partner verteilt:4  |G|=2, 1 Spaltenklasse: Partner bilden genau eine Gruppe:2  |G|=2, 2 Spaltenklassen: Partner verteilt:5  |G|=3, 1 Spaltenklasse: Partner bilden genau eine Gruppe:2
  Schritt 2, |G| = 2, Lage auf P^1 (u mit K_u = 0, Vielfachheiten der Punkte K_u, Vielfachheiten der beiden vorhandenen Punkte): 0;(1, 1);(1, 1):2  0;(2, 1);(1, 2):2  0;(2, 2);(2, 2):3
    I_M der Glieder paarweise disjunkt: 9 von 9 Gruppen mit |G| >= 2; Gruppen mit einem Glied |I_M| = 0: 0
    Gruppen mit |G| >= 2: 9; kleinste Basis eindeutig bis auf Skalare: ohne Nebenbedingung 9, mit Rang-eins-B' 9; vorhandene Basis ist eine kleinste: 9
    Gruppen (|G|, vorhanden, kleinste, kleinste mit Rang-eins-B'): 1,1,1,1:4  1,2,2,2:8  2,2,2,2:2  2,3,3,3:2  2,4,4,4:3  3,3,3,3:2
    kleinste Basis ohne Nebenbedingung, neu gebaut: Brent verletzt 0, Delta_A=0, Delta_B=0, Inzidenzsumme neu gezaehlt 48, Rang-zwei-B' 0
    kleinste Basis mit Rang-eins-B', neu gebaut: Brent verletzt 0, Delta_A=0, Delta_B=0, Inzidenzsumme neu gezaehlt 48, Rang-zwei-B' 0
  Schritt 3: Inzidenzsumme vorhanden 48, kleinste 48, kleinste mit Rang-eins-B' 48; 6l = 48; |Y| = 32; Mittelwert kleinste/|Y| = 3/2 (3/2 = 3/2)
  Schritt 5: keine Gruppen mit gleichem B oder C; Senkung durch kombinierbare B-Gruppen: 0, nach Ersetzen der A-Gruppen durch ihre kleinste Basis mit Rang-eins-B': 0

=== 3x2x5-r25-s422e  Klasse D0opt  m=5 r=25 l=5 |Y|=20  Delta_A=0 Delta_B=0  Brent verletzt 0 von 900
  Schritt 1: Gruppengroessen 1:12 2:4   B und C je Gruppe unabhaengig: 16 von 16
    Rang-eins-Punkte von W_B (|G|, Art, Zahl der Klassen): 2|Spalten|1:2  2|Spalten|2:2
    (V2)-Partner (gleiche Eingabelinie) der Gruppenglieder: |G|=1, 1 Spaltenklasse: Partner bilden genau eine Gruppe:8  |G|=1, 1 Spaltenklasse: Partner verteilt:4  |G|=2, 1 Spaltenklasse: Partner bilden genau eine Gruppe:2  |G|=2, 2 Spaltenklassen: Partner verteilt:2
  Schritt 2, |G| = 2, Lage auf P^1 (u mit K_u = 0, Vielfachheiten der Punkte K_u, Vielfachheiten der beiden vorhandenen Punkte): 0;(1, 1);(1, 1):1  0;(2, 1);(1, 2):2  0;(2, 1);(2, 1):1
    I_M der Glieder paarweise disjunkt: 4 von 4 Gruppen mit |G| >= 2; Gruppen mit einem Glied |I_M| = 0: 0
    Gruppen mit |G| >= 2: 4; kleinste Basis eindeutig bis auf Skalare: ohne Nebenbedingung 4, mit Rang-eins-B' 4; vorhandene Basis ist eine kleinste: 4
    Gruppen (|G|, vorhanden, kleinste, kleinste mit Rang-eins-B'): 1,1,1,1:5  1,2,2,2:7  2,2,2,2:1  2,3,3,3:3
    kleinste Basis ohne Nebenbedingung, neu gebaut: Brent verletzt 0, Delta_A=0, Delta_B=0, Inzidenzsumme neu gezaehlt 30, Rang-zwei-B' 0
    kleinste Basis mit Rang-eins-B', neu gebaut: Brent verletzt 0, Delta_A=0, Delta_B=0, Inzidenzsumme neu gezaehlt 30, Rang-zwei-B' 0
  Schritt 3: Inzidenzsumme vorhanden 30, kleinste 30, kleinste mit Rang-eins-B' 30; 6l = 30; |Y| = 20; Mittelwert kleinste/|Y| = 3/2 (3/2 = 3/2)
  Schritt 5: keine Gruppen mit gleichem B oder C; Senkung durch kombinierbare B-Gruppen: 0, nach Ersetzen der A-Gruppen durch ihre kleinste Basis mit Rang-eins-B': 0

=== 3x2x7-r35-s422a  Klasse D+  m=7 r=35 l=8 |Y|=27  Delta_A=1 Delta_B=1  Brent verletzt 0 von 1764
  Schritt 1: Gruppengroessen 1:2 2:8 3:3   B und C je Gruppe unabhaengig: 13 von 13
    Rang-eins-Punkte von W_B (|G|, Art, Zahl der Klassen): 2|Spalten|1:8  3|Spalten|1:3
  Schritt 2, |G| = 2, Lage auf P^1 (u mit K_u = 0, Vielfachheiten der Punkte K_u, Vielfachheiten der beiden vorhandenen Punkte): 2;(3, 1);(0, 1):3  2;(3, 1);(0, 3):1  2;(3, 1);(1, 0):1  2;(3, 1);(1, 3):1  2;(3, 1);(3, 1):2
    I_M der Glieder paarweise disjunkt: 0 von 11 Gruppen mit |G| >= 2; Gruppen mit einem Glied |I_M| = 0: 0
    Gruppen mit |G| >= 2: 11; kleinste Basis eindeutig bis auf Skalare: ohne Nebenbedingung 9, mit Rang-eins-B' 9; vorhandene Basis ist eine kleinste: 3
    Gruppen (|G|, vorhanden, kleinste, kleinste mit Rang-eins-B'): 1,2,2,2:1  1,4,4,4:1  2,11,8,8:4  2,8,8,8:3  2,9,8,8:1  3,10,8,8:1  3,12,8,8:1  3,18,11,11:1
    kleinste Basis ohne Nebenbedingung, neu gebaut: Brent verletzt 0, Delta_A=1, Delta_B=1, Inzidenzsumme neu gezaehlt 97, Rang-zwei-B' 0
    kleinste Basis mit Rang-eins-B', neu gebaut: Brent verletzt 0, Delta_A=1, Delta_B=1, Inzidenzsumme neu gezaehlt 97, Rang-zwei-B' 0
  Schritt 3: Inzidenzsumme vorhanden 123, kleinste 97, kleinste mit Rang-eins-B' 97; 6l = 48; |Y| = 27; Mittelwert kleinste/|Y| = 97/27 (3/2 = 3/2)
  Schritt 5: B-Gruppe|G|=2 kombinierbar:1; Senkung durch kombinierbare B-Gruppen: 2, nach Ersetzen der A-Gruppen durch ihre kleinste Basis mit Rang-eins-B': 0

=== 3x2x5-r25-nf-hk71  Klasse D0opt  m=5 r=25 l=5 |Y|=20  Delta_A=0 Delta_B=0  Brent verletzt 0 von 900
  Schritt 1: Gruppengroessen 1:20   B und C je Gruppe unabhaengig: 20 von 20
    Rang-eins-Punkte von W_B (|G|, Art, Zahl der Klassen): 
    (V2)-Partner (gleiche Eingabelinie) der Gruppenglieder: |G|=1, 1 Spaltenklasse: Partner bilden genau eine Gruppe:20
    I_M der Glieder paarweise disjunkt: 0 von 0 Gruppen mit |G| >= 2; Gruppen mit einem Glied |I_M| = 0: 0
    Gruppen mit |G| >= 2: 0; kleinste Basis eindeutig bis auf Skalare: ohne Nebenbedingung 0, mit Rang-eins-B' 0; vorhandene Basis ist eine kleinste: 0
    Gruppen (|G|, vorhanden, kleinste, kleinste mit Rang-eins-B'): 1,1,1,1:10  1,2,2,2:10
    kleinste Basis ohne Nebenbedingung, neu gebaut: Brent verletzt 0, Delta_A=0, Delta_B=0, Inzidenzsumme neu gezaehlt 30, Rang-zwei-B' 0
    kleinste Basis mit Rang-eins-B', neu gebaut: Brent verletzt 0, Delta_A=0, Delta_B=0, Inzidenzsumme neu gezaehlt 30, Rang-zwei-B' 0
  Schritt 3: Inzidenzsumme vorhanden 30, kleinste 30, kleinste mit Rang-eins-B' 30; 6l = 30; |Y| = 20; Mittelwert kleinste/|Y| = 3/2 (3/2 = 3/2)
  Schritt 5: keine Gruppen mit gleichem B oder C; Senkung durch kombinierbare B-Gruppen: 0, nach Ersetzen der A-Gruppen durch ihre kleinste Basis mit Rang-eins-B': 0

=== 3x2x7-r35-nf-hk71  Klasse D0opt  m=7 r=35 l=7 |Y|=28  Delta_A=0 Delta_B=0  Brent verletzt 0 von 1764
  Schritt 1: Gruppengroessen 1:20 2:4   B und C je Gruppe unabhaengig: 24 von 24
    Rang-eins-Punkte von W_B (|G|, Art, Zahl der Klassen): 2|Spalten|2:4
    (V2)-Partner (gleiche Eingabelinie) der Gruppenglieder: |G|=1, 1 Spaltenklasse: Partner bilden genau eine Gruppe:12  |G|=1, 1 Spaltenklasse: Partner verteilt:8  |G|=2, 2 Spaltenklassen: Partner verteilt:4
  Schritt 2, |G| = 2, Lage auf P^1 (u mit K_u = 0, Vielfachheiten der Punkte K_u, Vielfachheiten der beiden vorhandenen Punkte): 0;(2, 1);(1, 2):3  0;(2, 2);(2, 2):1
    I_M der Glieder paarweise disjunkt: 4 von 4 Gruppen mit |G| >= 2; Gruppen mit einem Glied |I_M| = 0: 0
    Gruppen mit |G| >= 2: 4; kleinste Basis eindeutig bis auf Skalare: ohne Nebenbedingung 4, mit Rang-eins-B' 4; vorhandene Basis ist eine kleinste: 4
    Gruppen (|G|, vorhanden, kleinste, kleinste mit Rang-eins-B'): 1,1,1,1:11  1,2,2,2:9  2,3,3,3:3  2,4,4,4:1
    kleinste Basis ohne Nebenbedingung, neu gebaut: Brent verletzt 0, Delta_A=0, Delta_B=0, Inzidenzsumme neu gezaehlt 42, Rang-zwei-B' 0
    kleinste Basis mit Rang-eins-B', neu gebaut: Brent verletzt 0, Delta_A=0, Delta_B=0, Inzidenzsumme neu gezaehlt 42, Rang-zwei-B' 0
  Schritt 3: Inzidenzsumme vorhanden 42, kleinste 42, kleinste mit Rang-eins-B' 42; 6l = 42; |Y| = 28; Mittelwert kleinste/|Y| = 3/2 (3/2 = 3/2)
  Schritt 5: keine Gruppen mit gleichem B oder C; Senkung durch kombinierbare B-Gruppen: 0, nach Ersetzen der A-Gruppen durch ihre kleinste Basis mit Rang-eins-B': 0

=== hk45  Klasse D0opt  m=9 r=45 l=9 |Y|=36  Delta_A=0 Delta_B=0  Brent verletzt 0 von 2916
  Schritt 1: Gruppengroessen 3:12   B und C je Gruppe unabhaengig: 12 von 12
    Rang-eins-Punkte von W_B (|G|, Art, Zahl der Klassen): 3|Spalten|1:12
    (V2)-Partner (gleiche Eingabelinie) der Gruppenglieder: |G|=3, 1 Spaltenklasse: Partner bilden genau eine Gruppe:12
    I_M der Glieder paarweise disjunkt: 12 von 12 Gruppen mit |G| >= 2; Gruppen mit einem Glied |I_M| = 0: 0
    Gruppen mit |G| >= 2: 12; kleinste Basis eindeutig bis auf Skalare: ohne Nebenbedingung 12, mit Rang-eins-B' 12; vorhandene Basis ist eine kleinste: 12
    Gruppen (|G|, vorhanden, kleinste, kleinste mit Rang-eins-B'): 3,3,3,3:6  3,6,6,6:6
    kleinste Basis ohne Nebenbedingung, neu gebaut: Brent verletzt 0, Delta_A=0, Delta_B=0, Inzidenzsumme neu gezaehlt 54, Rang-zwei-B' 0
    kleinste Basis mit Rang-eins-B', neu gebaut: Brent verletzt 0, Delta_A=0, Delta_B=0, Inzidenzsumme neu gezaehlt 54, Rang-zwei-B' 0
  Schritt 3: Inzidenzsumme vorhanden 54, kleinste 54, kleinste mit Rang-eins-B' 54; 6l = 54; |Y| = 36; Mittelwert kleinste/|Y| = 3/2 (3/2 = 3/2)
  Schritt 5: keine Gruppen mit gleichem B oder C; Senkung durch kombinierbare B-Gruppen: 0, nach Ersetzen der A-Gruppen durch ihre kleinste Basis mit Rang-eins-B': 0

=== 3x2x5-r30-naiv  Klasse D0sub  m=5 r=30 l=0 |Y|=30  Delta_A=0 Delta_B=0  Brent verletzt 0 von 900
  Schritt 1: Gruppengroessen 5:6   B und C je Gruppe unabhaengig: 6 von 6
    Rang-eins-Punkte von W_B (|G|, Art, Zahl der Klassen): 5|Spalten|1:6
    I_M der Glieder paarweise disjunkt: 6 von 6 Gruppen mit |G| >= 2; Gruppen mit einem Glied |I_M| = 0: 6
    Gruppen mit |G| >= 2: 6; kleinste Basis eindeutig bis auf Skalare: ohne Nebenbedingung 0, mit Rang-eins-B' 0; vorhandene Basis ist eine kleinste: 6
    Gruppen (|G|, vorhanden, kleinste, kleinste mit Rang-eins-B'): 5,0,0,0:6
    kleinste Basis ohne Nebenbedingung, neu gebaut: Brent verletzt 0, Delta_A=0, Delta_B=0, Inzidenzsumme neu gezaehlt 0, Rang-zwei-B' 0
    kleinste Basis mit Rang-eins-B', neu gebaut: Brent verletzt 0, Delta_A=0, Delta_B=0, Inzidenzsumme neu gezaehlt 0, Rang-zwei-B' 0
  Schritt 3: Inzidenzsumme vorhanden 0, kleinste 0, kleinste mit Rang-eins-B' 0; 6l = 0; |Y| = 30; Mittelwert kleinste/|Y| = 0 (3/2 = 3/2)
  Schritt 5: B-Gruppe|G|=3 kombinierbar:10  C-Gruppe|G|=2 kombinierbar:15; Senkung durch kombinierbare B-Gruppen: 0, nach Ersetzen der A-Gruppen durch ihre kleinste Basis mit Rang-eins-B': 0

=== hk3  Klasse D0opt  m=3 r=15 l=3 |Y|=12  Delta_A=0 Delta_B=0  Brent verletzt 0 von 324
  Schritt 1: Gruppengroessen 1:12   B und C je Gruppe unabhaengig: 12 von 12
    Rang-eins-Punkte von W_B (|G|, Art, Zahl der Klassen): 
    (V2)-Partner (gleiche Eingabelinie) der Gruppenglieder: |G|=1, 1 Spaltenklasse: Partner bilden genau eine Gruppe:12
    I_M der Glieder paarweise disjunkt: 0 von 0 Gruppen mit |G| >= 2; Gruppen mit einem Glied |I_M| = 0: 0
    Gruppen mit |G| >= 2: 0; kleinste Basis eindeutig bis auf Skalare: ohne Nebenbedingung 0, mit Rang-eins-B' 0; vorhandene Basis ist eine kleinste: 0
    Gruppen (|G|, vorhanden, kleinste, kleinste mit Rang-eins-B'): 1,1,1,1:6  1,2,2,2:6
    kleinste Basis ohne Nebenbedingung, neu gebaut: Brent verletzt 0, Delta_A=0, Delta_B=0, Inzidenzsumme neu gezaehlt 18, Rang-zwei-B' 0
    kleinste Basis mit Rang-eins-B', neu gebaut: Brent verletzt 0, Delta_A=0, Delta_B=0, Inzidenzsumme neu gezaehlt 18, Rang-zwei-B' 0
  Schritt 3: Inzidenzsumme vorhanden 18, kleinste 18, kleinste mit Rang-eins-B' 18; 6l = 18; |Y| = 12; Mittelwert kleinste/|Y| = 3/2 (3/2 = 3/2)
  Schritt 5: keine Gruppen mit gleichem B oder C; Senkung durch kombinierbare B-Gruppen: 0, nach Ersetzen der A-Gruppen durch ihre kleinste Basis mit Rang-eins-B': 0

=== strassen+4  Klasse D0sub  m=2 r=11 l=1 |Y|=10  Delta_A=0 Delta_B=0  Brent verletzt 0 von 144
  Schritt 1: Gruppengroessen 1:6 2:2   B und C je Gruppe unabhaengig: 8 von 8
    Rang-eins-Punkte von W_B (|G|, Art, Zahl der Klassen): 2|Spalten|1:2
  Schritt 2, |G| = 2, Lage auf P^1 (u mit K_u = 0, Vielfachheiten der Punkte K_u, Vielfachheiten der beiden vorhandenen Punkte): 0;();(0, 0):2
    I_M der Glieder paarweise disjunkt: 2 von 2 Gruppen mit |G| >= 2; Gruppen mit einem Glied |I_M| = 0: 2
    Gruppen mit |G| >= 2: 2; kleinste Basis eindeutig bis auf Skalare: ohne Nebenbedingung 0, mit Rang-eins-B' 0; vorhandene Basis ist eine kleinste: 2
    Gruppen (|G|, vorhanden, kleinste, kleinste mit Rang-eins-B'): 1,1,1,1:6  2,0,0,0:2
    kleinste Basis ohne Nebenbedingung, neu gebaut: Brent verletzt 0, Delta_A=0, Delta_B=0, Inzidenzsumme neu gezaehlt 6, Rang-zwei-B' 0
    kleinste Basis mit Rang-eins-B', neu gebaut: Brent verletzt 0, Delta_A=0, Delta_B=0, Inzidenzsumme neu gezaehlt 6, Rang-zwei-B' 0
  Schritt 3: Inzidenzsumme vorhanden 6, kleinste 6, kleinste mit Rang-eins-B' 6; 6l = 6; |Y| = 10; Mittelwert kleinste/|Y| = 3/5 (3/2 = 3/2)
  Schritt 5: B-Gruppe|G|=2:2  C-Gruppe|G|=2 kombinierbar:2; Senkung durch kombinierbare B-Gruppen: 0, nach Ersetzen der A-Gruppen durch ihre kleinste Basis mit Rang-eins-B': 0

=== schul-1  Klasse D0sub  m=1 r=6 l=0 |Y|=6  Delta_A=0 Delta_B=0  Brent verletzt 0 von 36
  Schritt 1: Gruppengroessen 1:6   B und C je Gruppe unabhaengig: 6 von 6
    Rang-eins-Punkte von W_B (|G|, Art, Zahl der Klassen): 
    I_M der Glieder paarweise disjunkt: 0 von 0 Gruppen mit |G| >= 2; Gruppen mit einem Glied |I_M| = 0: 0
    Gruppen mit |G| >= 2: 0; kleinste Basis eindeutig bis auf Skalare: ohne Nebenbedingung 0, mit Rang-eins-B' 0; vorhandene Basis ist eine kleinste: 0
    Gruppen (|G|, vorhanden, kleinste, kleinste mit Rang-eins-B'): 1,0,0,0:6
    kleinste Basis ohne Nebenbedingung, neu gebaut: Brent verletzt 0, Delta_A=0, Delta_B=0, Inzidenzsumme neu gezaehlt 0, Rang-zwei-B' 0
    kleinste Basis mit Rang-eins-B', neu gebaut: Brent verletzt 0, Delta_A=0, Delta_B=0, Inzidenzsumme neu gezaehlt 0, Rang-zwei-B' 0
  Schritt 3: Inzidenzsumme vorhanden 0, kleinste 0, kleinste mit Rang-eins-B' 0; 6l = 0; |Y| = 6; Mittelwert kleinste/|Y| = 0 (3/2 = 3/2)
  Schritt 5: B-Gruppe|G|=3 kombinierbar:2  C-Gruppe|G|=2 kombinierbar:3; Senkung durch kombinierbare B-Gruppen: 0, nach Ersetzen der A-Gruppen durch ihre kleinste Basis mit Rang-eins-B': 0

=== dual-321  Klasse D+  m=1 r=6 l=2 |Y|=4  Delta_A=2 Delta_B=0  Brent verletzt 0 von 36
  Schritt 1: Gruppengroessen 1:4   B und C je Gruppe unabhaengig: 4 von 4
    Rang-eins-Punkte von W_B (|G|, Art, Zahl der Klassen): 
    I_M der Glieder paarweise disjunkt: 0 von 0 Gruppen mit |G| >= 2; Gruppen mit einem Glied |I_M| = 0: 0
    Gruppen mit |G| >= 2: 0; kleinste Basis eindeutig bis auf Skalare: ohne Nebenbedingung 0, mit Rang-eins-B' 0; vorhandene Basis ist eine kleinste: 0
    Gruppen (|G|, vorhanden, kleinste, kleinste mit Rang-eins-B'): 1,1,1,1:2  1,2,2,2:2
    kleinste Basis ohne Nebenbedingung, neu gebaut: Brent verletzt 0, Delta_A=2, Delta_B=0, Inzidenzsumme neu gezaehlt 6, Rang-zwei-B' 0
    kleinste Basis mit Rang-eins-B', neu gebaut: Brent verletzt 0, Delta_A=2, Delta_B=0, Inzidenzsumme neu gezaehlt 6, Rang-zwei-B' 0
  Schritt 3: Inzidenzsumme vorhanden 6, kleinste 6, kleinste mit Rang-eins-B' 6; 6l = 12; |Y| = 4; Mittelwert kleinste/|Y| = 3/2 (3/2 = 3/2)
  Schritt 5: B-Gruppe|G|=2 kombinierbar:1; Senkung durch kombinierbare B-Gruppen: 0, nach Ersetzen der A-Gruppen durch ihre kleinste Basis mit Rang-eins-B': 0

=== hk3+st  Klasse D0sub  m=5 r=26 l=4 |Y|=22  Delta_A=0 Delta_B=0  Brent verletzt 0 von 900
  Schritt 1: Gruppengroessen 1:12 2:2 3:2   B und C je Gruppe unabhaengig: 16 von 16
    Rang-eins-Punkte von W_B (|G|, Art, Zahl der Klassen): 2|Spalten|1:2  3|Spalten|1:2
  Schritt 2, |G| = 2, Lage auf P^1 (u mit K_u = 0, Vielfachheiten der Punkte K_u, Vielfachheiten der beiden vorhandenen Punkte): 0;(1, 1);(1, 1):2
    I_M der Glieder paarweise disjunkt: 4 von 4 Gruppen mit |G| >= 2; Gruppen mit einem Glied |I_M| = 0: 2
    Gruppen mit |G| >= 2: 4; kleinste Basis eindeutig bis auf Skalare: ohne Nebenbedingung 2, mit Rang-eins-B' 2; vorhandene Basis ist eine kleinste: 4
    Gruppen (|G|, vorhanden, kleinste, kleinste mit Rang-eins-B'): 1,1,1,1:8  1,2,2,2:4  2,2,2,2:2  3,2,2,2:2
    kleinste Basis ohne Nebenbedingung, neu gebaut: Brent verletzt 0, Delta_A=0, Delta_B=0, Inzidenzsumme neu gezaehlt 24, Rang-zwei-B' 0
    kleinste Basis mit Rang-eins-B', neu gebaut: Brent verletzt 0, Delta_A=0, Delta_B=0, Inzidenzsumme neu gezaehlt 24, Rang-zwei-B' 0
  Schritt 3: Inzidenzsumme vorhanden 24, kleinste 24, kleinste mit Rang-eins-B' 24; 6l = 24; |Y| = 22; Mittelwert kleinste/|Y| = 12/11 (3/2 = 3/2)
  Schritt 5: B-Gruppe|G|=2:2  C-Gruppe|G|=2 kombinierbar:2; Senkung durch kombinierbare B-Gruppen: 0, nach Ersetzen der A-Gruppen durch ihre kleinste Basis mit Rang-eins-B': 0

=== st+st  Klasse D0sub  m=4 r=22 l=2 |Y|=20  Delta_A=0 Delta_B=0  Brent verletzt 0 von 576
  Schritt 1: Gruppengroessen 2:6 4:2   B und C je Gruppe unabhaengig: 8 von 8
    Rang-eins-Punkte von W_B (|G|, Art, Zahl der Klassen): 2|Spalten|1:6  4|Spalten|1:2
  Schritt 2, |G| = 2, Lage auf P^1 (u mit K_u = 0, Vielfachheiten der Punkte K_u, Vielfachheiten der beiden vorhandenen Punkte): 0;(1, 1);(1, 1):6
    I_M der Glieder paarweise disjunkt: 8 von 8 Gruppen mit |G| >= 2; Gruppen mit einem Glied |I_M| = 0: 2
    Gruppen mit |G| >= 2: 8; kleinste Basis eindeutig bis auf Skalare: ohne Nebenbedingung 6, mit Rang-eins-B' 6; vorhandene Basis ist eine kleinste: 8
    Gruppen (|G|, vorhanden, kleinste, kleinste mit Rang-eins-B'): 2,2,2,2:6  4,0,0,0:2
    kleinste Basis ohne Nebenbedingung, neu gebaut: Brent verletzt 0, Delta_A=0, Delta_B=0, Inzidenzsumme neu gezaehlt 12, Rang-zwei-B' 0
    kleinste Basis mit Rang-eins-B', neu gebaut: Brent verletzt 0, Delta_A=0, Delta_B=0, Inzidenzsumme neu gezaehlt 12, Rang-zwei-B' 0
  Schritt 3: Inzidenzsumme vorhanden 12, kleinste 12, kleinste mit Rang-eins-B' 12; 6l = 12; |Y| = 20; Mittelwert kleinste/|Y| = 3/5 (3/2 = 3/2)
  Schritt 5: B-Gruppe|G|=2:4  C-Gruppe|G|=2 kombinierbar:4; Senkung durch kombinierbare B-Gruppen: 0, nach Ersetzen der A-Gruppen durch ihre kleinste Basis mit Rang-eins-B': 0

=== hk3+sb1  Klasse D0sub  m=4 r=21 l=3 |Y|=18  Delta_A=0 Delta_B=0  Brent verletzt 0 von 576
  Schritt 1: Gruppengroessen 1:10 2:4   B und C je Gruppe unabhaengig: 14 von 14
    Rang-eins-Punkte von W_B (|G|, Art, Zahl der Klassen): 2|Spalten|1:2  2|Spalten|2:2
  Schritt 2, |G| = 2, Lage auf P^1 (u mit K_u = 0, Vielfachheiten der Punkte K_u, Vielfachheiten der beiden vorhandenen Punkte): 0;(2,);(0, 2):4
    I_M der Glieder paarweise disjunkt: 4 von 4 Gruppen mit |G| >= 2; Gruppen mit einem Glied |I_M| = 0: 4
    Gruppen mit |G| >= 2: 4; kleinste Basis eindeutig bis auf Skalare: ohne Nebenbedingung 0, mit Rang-eins-B' 2; vorhandene Basis ist eine kleinste: 4
    Gruppen (|G|, vorhanden, kleinste, kleinste mit Rang-eins-B'): 1,0,0,0:2  1,1,1,1:6  1,2,2,2:2  2,2,2,2:4
    kleinste Basis ohne Nebenbedingung, neu gebaut: Brent verletzt 0, Delta_A=0, Delta_B=0, Inzidenzsumme neu gezaehlt 18, Rang-zwei-B' 0
    kleinste Basis mit Rang-eins-B', neu gebaut: Brent verletzt 0, Delta_A=0, Delta_B=0, Inzidenzsumme neu gezaehlt 18, Rang-zwei-B' 0
  Schritt 3: Inzidenzsumme vorhanden 18, kleinste 18, kleinste mit Rang-eins-B' 18; 6l = 18; |Y| = 18; Mittelwert kleinste/|Y| = 1 (3/2 = 3/2)
  Schritt 5: B-Gruppe|G|=3 kombinierbar:2  C-Gruppe|G|=2 kombinierbar:3; Senkung durch kombinierbare B-Gruppen: 0, nach Ersetzen der A-Gruppen durch ihre kleinste Basis mit Rang-eins-B': 0

=== hk5+hk3  Klasse D0opt  m=8 r=40 l=8 |Y|=32  Delta_A=0 Delta_B=0  Brent verletzt 0 von 2304
  Schritt 1: Gruppengroessen 1:14 2:9   B und C je Gruppe unabhaengig: 23 von 23
    Rang-eins-Punkte von W_B (|G|, Art, Zahl der Klassen): 2|Spalten|1:6  2|Spalten|2:3
    (V2)-Partner (gleiche Eingabelinie) der Gruppenglieder: |G|=1, 1 Spaltenklasse: Partner bilden genau eine Gruppe:8  |G|=1, 1 Spaltenklasse: Partner verteilt:6  |G|=2, 1 Spaltenklasse: Partner bilden genau eine Gruppe:6  |G|=2, 2 Spaltenklassen: Partner verteilt:3
  Schritt 2, |G| = 2, Lage auf P^1 (u mit K_u = 0, Vielfachheiten der Punkte K_u, Vielfachheiten der beiden vorhandenen Punkte): 0;(1, 1);(1, 1):4  0;(2, 2);(2, 2):5
    I_M der Glieder paarweise disjunkt: 9 von 9 Gruppen mit |G| >= 2; Gruppen mit einem Glied |I_M| = 0: 0
    Gruppen mit |G| >= 2: 9; kleinste Basis eindeutig bis auf Skalare: ohne Nebenbedingung 9, mit Rang-eins-B' 9; vorhandene Basis ist eine kleinste: 9
    Gruppen (|G|, vorhanden, kleinste, kleinste mit Rang-eins-B'): 1,1,1,1:8  1,2,2,2:6  2,2,2,2:4  2,4,4,4:5
    kleinste Basis ohne Nebenbedingung, neu gebaut: Brent verletzt 0, Delta_A=0, Delta_B=0, Inzidenzsumme neu gezaehlt 48, Rang-zwei-B' 0
    kleinste Basis mit Rang-eins-B', neu gebaut: Brent verletzt 0, Delta_A=0, Delta_B=0, Inzidenzsumme neu gezaehlt 48, Rang-zwei-B' 0
  Schritt 3: Inzidenzsumme vorhanden 48, kleinste 48, kleinste mit Rang-eins-B' 48; 6l = 48; |Y| = 32; Mittelwert kleinste/|Y| = 3/2 (3/2 = 3/2)
  Schritt 5: keine Gruppen mit gleichem B oder C; Senkung durch kombinierbare B-Gruppen: 0, nach Ersetzen der A-Gruppen durch ihre kleinste Basis mit Rang-eins-B': 0

=== s422e+hk3  Klasse D0opt  m=8 r=40 l=8 |Y|=32  Delta_A=0 Delta_B=0  Brent verletzt 0 von 2304
  Schritt 1: Gruppengroessen 1:17 2:6 3:1   B und C je Gruppe unabhaengig: 24 von 24
    Rang-eins-Punkte von W_B (|G|, Art, Zahl der Klassen): 2|Spalten|1:3  2|Spalten|2:3  3|Spalten|2:1
    (V2)-Partner (gleiche Eingabelinie) der Gruppenglieder: |G|=1, 1 Spaltenklasse: Partner bilden genau eine Gruppe:12  |G|=1, 1 Spaltenklasse: Partner verteilt:5  |G|=2, 1 Spaltenklasse: Partner bilden genau eine Gruppe:2  |G|=2, 1 Spaltenklasse: Partner verteilt:1  |G|=2, 2 Spaltenklassen: Partner verteilt:3  |G|=3, 2 Spaltenklassen: Partner verteilt:1
  Schritt 2, |G| = 2, Lage auf P^1 (u mit K_u = 0, Vielfachheiten der Punkte K_u, Vielfachheiten der beiden vorhandenen Punkte): 0;(1, 1);(1, 1):1  0;(2, 1);(1, 2):1  0;(2, 1);(2, 1):3  0;(2, 2);(2, 2):1
    I_M der Glieder paarweise disjunkt: 7 von 7 Gruppen mit |G| >= 2; Gruppen mit einem Glied |I_M| = 0: 0
    Gruppen mit |G| >= 2: 7; kleinste Basis eindeutig bis auf Skalare: ohne Nebenbedingung 7, mit Rang-eins-B' 7; vorhandene Basis ist eine kleinste: 7
    Gruppen (|G|, vorhanden, kleinste, kleinste mit Rang-eins-B'): 1,1,1,1:9  1,2,2,2:8  2,2,2,2:1  2,3,3,3:4  2,4,4,4:1  3,5,5,5:1
    kleinste Basis ohne Nebenbedingung, neu gebaut: Brent verletzt 0, Delta_A=0, Delta_B=0, Inzidenzsumme neu gezaehlt 48, Rang-zwei-B' 0
    kleinste Basis mit Rang-eins-B', neu gebaut: Brent verletzt 0, Delta_A=0, Delta_B=0, Inzidenzsumme neu gezaehlt 48, Rang-zwei-B' 0
  Schritt 3: Inzidenzsumme vorhanden 48, kleinste 48, kleinste mit Rang-eins-B' 48; 6l = 48; |Y| = 32; Mittelwert kleinste/|Y| = 3/2 (3/2 = 3/2)
  Schritt 5: keine Gruppen mit gleichem B oder C; Senkung durch kombinierbare B-Gruppen: 0, nach Ersetzen der A-Gruppen durch ihre kleinste Basis mit Rang-eins-B': 0

=== hk5+sb1  Klasse D0sub  m=6 r=31 l=5 |Y|=26  Delta_A=0 Delta_B=0  Brent verletzt 0 von 1296
  Schritt 1: Gruppengroessen 1:20 2:3   B und C je Gruppe unabhaengig: 23 von 23
    Rang-eins-Punkte von W_B (|G|, Art, Zahl der Klassen): 2|Spalten|2:3
  Schritt 2, |G| = 2, Lage auf P^1 (u mit K_u = 0, Vielfachheiten der Punkte K_u, Vielfachheiten der beiden vorhandenen Punkte): 0;(2,);(0, 2):3
    I_M der Glieder paarweise disjunkt: 3 von 3 Gruppen mit |G| >= 2; Gruppen mit einem Glied |I_M| = 0: 3
    Gruppen mit |G| >= 2: 3; kleinste Basis eindeutig bis auf Skalare: ohne Nebenbedingung 0, mit Rang-eins-B' 3; vorhandene Basis ist eine kleinste: 3
    Gruppen (|G|, vorhanden, kleinste, kleinste mit Rang-eins-B'): 1,0,0,0:3  1,1,1,1:10  1,2,2,2:7  2,2,2,2:3
    kleinste Basis ohne Nebenbedingung, neu gebaut: Brent verletzt 0, Delta_A=0, Delta_B=0, Inzidenzsumme neu gezaehlt 30, Rang-zwei-B' 0
    kleinste Basis mit Rang-eins-B', neu gebaut: Brent verletzt 0, Delta_A=0, Delta_B=0, Inzidenzsumme neu gezaehlt 30, Rang-zwei-B' 0
  Schritt 3: Inzidenzsumme vorhanden 30, kleinste 30, kleinste mit Rang-eins-B' 30; 6l = 30; |Y| = 26; Mittelwert kleinste/|Y| = 15/13 (3/2 = 3/2)
  Schritt 5: B-Gruppe|G|=3 kombinierbar:2  C-Gruppe|G|=2 kombinierbar:3; Senkung durch kombinierbare B-Gruppen: 0, nach Ersetzen der A-Gruppen durch ihre kleinste Basis mit Rang-eins-B': 0

=== hk5+dual  Klasse D+  m=6 r=31 l=7 |Y|=24  Delta_A=2 Delta_B=0  Brent verletzt 0 von 1296
  Schritt 1: Gruppengroessen 1:16 2:4   B und C je Gruppe unabhaengig: 20 von 20
    Rang-eins-Punkte von W_B (|G|, Art, Zahl der Klassen): 2|Spalten|1:3  2|Spalten|2:1
  Schritt 2, |G| = 2, Lage auf P^1 (u mit K_u = 0, Vielfachheiten der Punkte K_u, Vielfachheiten der beiden vorhandenen Punkte): 0;(1, 1);(1, 1):2  0;(2, 2);(2, 2):2
    I_M der Glieder paarweise disjunkt: 4 von 4 Gruppen mit |G| >= 2; Gruppen mit einem Glied |I_M| = 0: 0
    Gruppen mit |G| >= 2: 4; kleinste Basis eindeutig bis auf Skalare: ohne Nebenbedingung 4, mit Rang-eins-B' 4; vorhandene Basis ist eine kleinste: 4
    Gruppen (|G|, vorhanden, kleinste, kleinste mit Rang-eins-B'): 1,1,1,1:8  1,2,2,2:8  2,2,2,2:2  2,4,4,4:2
    kleinste Basis ohne Nebenbedingung, neu gebaut: Brent verletzt 0, Delta_A=2, Delta_B=0, Inzidenzsumme neu gezaehlt 36, Rang-zwei-B' 0
    kleinste Basis mit Rang-eins-B', neu gebaut: Brent verletzt 0, Delta_A=2, Delta_B=0, Inzidenzsumme neu gezaehlt 36, Rang-zwei-B' 0
  Schritt 3: Inzidenzsumme vorhanden 36, kleinste 36, kleinste mit Rang-eins-B' 36; 6l = 42; |Y| = 24; Mittelwert kleinste/|Y| = 3/2 (3/2 = 3/2)
  Schritt 5: B-Gruppe|G|=2 kombinierbar:1; Senkung durch kombinierbare B-Gruppen: 0, nach Ersetzen der A-Gruppen durch ihre kleinste Basis mit Rang-eins-B': 0

=== hk3+dual  Klasse D+  m=4 r=21 l=5 |Y|=16  Delta_A=2 Delta_B=0  Brent verletzt 0 von 576
  Schritt 1: Gruppengroessen 1:12 2:2   B und C je Gruppe unabhaengig: 14 von 14
    Rang-eins-Punkte von W_B (|G|, Art, Zahl der Klassen): 2|Spalten|2:2
  Schritt 2, |G| = 2, Lage auf P^1 (u mit K_u = 0, Vielfachheiten der Punkte K_u, Vielfachheiten der beiden vorhandenen Punkte): 0;(1, 1);(1, 1):1  0;(2, 2);(2, 2):1
    I_M der Glieder paarweise disjunkt: 2 von 2 Gruppen mit |G| >= 2; Gruppen mit einem Glied |I_M| = 0: 0
    Gruppen mit |G| >= 2: 2; kleinste Basis eindeutig bis auf Skalare: ohne Nebenbedingung 2, mit Rang-eins-B' 2; vorhandene Basis ist eine kleinste: 2
    Gruppen (|G|, vorhanden, kleinste, kleinste mit Rang-eins-B'): 1,1,1,1:6  1,2,2,2:6  2,2,2,2:1  2,4,4,4:1
    kleinste Basis ohne Nebenbedingung, neu gebaut: Brent verletzt 0, Delta_A=2, Delta_B=0, Inzidenzsumme neu gezaehlt 24, Rang-zwei-B' 0
    kleinste Basis mit Rang-eins-B', neu gebaut: Brent verletzt 0, Delta_A=2, Delta_B=0, Inzidenzsumme neu gezaehlt 24, Rang-zwei-B' 0
  Schritt 3: Inzidenzsumme vorhanden 24, kleinste 24, kleinste mit Rang-eins-B' 24; 6l = 30; |Y| = 16; Mittelwert kleinste/|Y| = 3/2 (3/2 = 3/2)
  Schritt 5: B-Gruppe|G|=2 kombinierbar:1; Senkung durch kombinierbare B-Gruppen: 0, nach Ersetzen der A-Gruppen durch ihre kleinste Basis mit Rang-eins-B': 0

=== schul-8  Klasse D0sub  m=8 r=48 l=0 |Y|=48  Delta_A=0 Delta_B=0  Brent verletzt 0 von 2304
  Schritt 1: Gruppengroessen 8:6   B und C je Gruppe unabhaengig: 6 von 6
    Rang-eins-Punkte von W_B (|G|, Art, Zahl der Klassen): 8|Spalten|1:6
    I_M der Glieder paarweise disjunkt: 6 von 6 Gruppen mit |G| >= 2; Gruppen mit einem Glied |I_M| = 0: 6
    Gruppen mit |G| >= 2: 6; kleinste Basis eindeutig bis auf Skalare: ohne Nebenbedingung 0, mit Rang-eins-B' 0; vorhandene Basis ist eine kleinste: 6
    Gruppen (|G|, vorhanden, kleinste, kleinste mit Rang-eins-B'): 8,0,0,0:6
    kleinste Basis ohne Nebenbedingung, neu gebaut: Brent verletzt 0, Delta_A=0, Delta_B=0, Inzidenzsumme neu gezaehlt 0, Rang-zwei-B' 0
    kleinste Basis mit Rang-eins-B', neu gebaut: Brent verletzt 0, Delta_A=0, Delta_B=0, Inzidenzsumme neu gezaehlt 0, Rang-zwei-B' 0
  Schritt 3: Inzidenzsumme vorhanden 0, kleinste 0, kleinste mit Rang-eins-B' 0; 6l = 0; |Y| = 48; Mittelwert kleinste/|Y| = 0 (3/2 = 3/2)
  Schritt 5: B-Gruppe|G|=3 kombinierbar:16  C-Gruppe|G|=2 kombinierbar:24; Senkung durch kombinierbare B-Gruppen: 0, nach Ersetzen der A-Gruppen durch ihre kleinste Basis mit Rang-eins-B': 0

=== hk5+hk5  Klasse D0opt  m=10 r=50 l=10 |Y|=40  Delta_A=0 Delta_B=0  Brent verletzt 0 von 3600
  Schritt 1: Gruppengroessen 2:20   B und C je Gruppe unabhaengig: 20 von 20
    Rang-eins-Punkte von W_B (|G|, Art, Zahl der Klassen): 2|Spalten|1:20
    (V2)-Partner (gleiche Eingabelinie) der Gruppenglieder: |G|=2, 1 Spaltenklasse: Partner bilden genau eine Gruppe:20
  Schritt 2, |G| = 2, Lage auf P^1 (u mit K_u = 0, Vielfachheiten der Punkte K_u, Vielfachheiten der beiden vorhandenen Punkte): 0;(1, 1);(1, 1):10  0;(2, 2);(2, 2):10
    I_M der Glieder paarweise disjunkt: 20 von 20 Gruppen mit |G| >= 2; Gruppen mit einem Glied |I_M| = 0: 0
    Gruppen mit |G| >= 2: 20; kleinste Basis eindeutig bis auf Skalare: ohne Nebenbedingung 20, mit Rang-eins-B' 20; vorhandene Basis ist eine kleinste: 20
    Gruppen (|G|, vorhanden, kleinste, kleinste mit Rang-eins-B'): 2,2,2,2:10  2,4,4,4:10
    kleinste Basis ohne Nebenbedingung, neu gebaut: Brent verletzt 0, Delta_A=0, Delta_B=0, Inzidenzsumme neu gezaehlt 60, Rang-zwei-B' 0
    kleinste Basis mit Rang-eins-B', neu gebaut: Brent verletzt 0, Delta_A=0, Delta_B=0, Inzidenzsumme neu gezaehlt 60, Rang-zwei-B' 0
  Schritt 3: Inzidenzsumme vorhanden 60, kleinste 60, kleinste mit Rang-eins-B' 60; 6l = 60; |Y| = 40; Mittelwert kleinste/|Y| = 3/2 (3/2 = 3/2)
  Schritt 5: keine Gruppen mit gleichem B oder C; Senkung durch kombinierbare B-Gruppen: 0, nach Ersetzen der A-Gruppen durch ihre kleinste Basis mit Rang-eins-B': 0

=== hk5+s422e  Klasse D0opt  m=10 r=50 l=10 |Y|=40  Delta_A=0 Delta_B=0  Brent verletzt 0 von 3600
  Schritt 1: Gruppengroessen 1:23 2:7 3:1   B und C je Gruppe unabhaengig: 31 von 31
    Rang-eins-Punkte von W_B (|G|, Art, Zahl der Klassen): 2|Spalten|1:2  2|Spalten|2:5  3|Spalten|3:1
    (V2)-Partner (gleiche Eingabelinie) der Gruppenglieder: |G|=1, 1 Spaltenklasse: Partner bilden genau eine Gruppe:12  |G|=1, 1 Spaltenklasse: Partner verteilt:11  |G|=2, 1 Spaltenklasse: Partner bilden genau eine Gruppe:2  |G|=2, 2 Spaltenklassen: Partner verteilt:5  |G|=3, 3 Spaltenklassen: Partner verteilt:1
  Schritt 2, |G| = 2, Lage auf P^1 (u mit K_u = 0, Vielfachheiten der Punkte K_u, Vielfachheiten der beiden vorhandenen Punkte): 0;(1, 1);(1, 1):1  0;(2, 1);(1, 2):3  0;(2, 1);(2, 1):1  0;(2, 2);(2, 2):2
    I_M der Glieder paarweise disjunkt: 8 von 8 Gruppen mit |G| >= 2; Gruppen mit einem Glied |I_M| = 0: 0
    Gruppen mit |G| >= 2: 8; kleinste Basis eindeutig bis auf Skalare: ohne Nebenbedingung 8, mit Rang-eins-B' 8; vorhandene Basis ist eine kleinste: 8
    Gruppen (|G|, vorhanden, kleinste, kleinste mit Rang-eins-B'): 1,1,1,1:13  1,2,2,2:10  2,2,2,2:1  2,3,3,3:4  2,4,4,4:2  3,5,5,5:1
    kleinste Basis ohne Nebenbedingung, neu gebaut: Brent verletzt 0, Delta_A=0, Delta_B=0, Inzidenzsumme neu gezaehlt 60, Rang-zwei-B' 0
    kleinste Basis mit Rang-eins-B', neu gebaut: Brent verletzt 0, Delta_A=0, Delta_B=0, Inzidenzsumme neu gezaehlt 60, Rang-zwei-B' 0
  Schritt 3: Inzidenzsumme vorhanden 60, kleinste 60, kleinste mit Rang-eins-B' 60; 6l = 60; |Y| = 40; Mittelwert kleinste/|Y| = 3/2 (3/2 = 3/2)
  Schritt 5: keine Gruppen mit gleichem B oder C; Senkung durch kombinierbare B-Gruppen: 0, nach Ersetzen der A-Gruppen durch ihre kleinste Basis mit Rang-eins-B': 0

=== hk7+hk3  Klasse D0opt  m=10 r=50 l=10 |Y|=40  Delta_A=0 Delta_B=0  Brent verletzt 0 von 3600
  Schritt 1: Gruppengroessen 1:21 2:8 3:1   B und C je Gruppe unabhaengig: 30 von 30
    Rang-eins-Punkte von W_B (|G|, Art, Zahl der Klassen): 2|Spalten|1:5  2|Spalten|2:3  3|Spalten|2:1
    (V2)-Partner (gleiche Eingabelinie) der Gruppenglieder: |G|=1, 1 Spaltenklasse: Partner bilden genau eine Gruppe:14  |G|=1, 1 Spaltenklasse: Partner verteilt:7  |G|=2, 1 Spaltenklasse: Partner bilden genau eine Gruppe:4  |G|=2, 1 Spaltenklasse: Partner verteilt:1  |G|=2, 2 Spaltenklassen: Partner verteilt:3  |G|=3, 2 Spaltenklassen: Partner verteilt:1
  Schritt 2, |G| = 2, Lage auf P^1 (u mit K_u = 0, Vielfachheiten der Punkte K_u, Vielfachheiten der beiden vorhandenen Punkte): 0;(2, 1);(1, 2):3  0;(2, 2);(2, 2):5
    I_M der Glieder paarweise disjunkt: 9 von 9 Gruppen mit |G| >= 2; Gruppen mit einem Glied |I_M| = 0: 0
    Gruppen mit |G| >= 2: 9; kleinste Basis eindeutig bis auf Skalare: ohne Nebenbedingung 9, mit Rang-eins-B' 9; vorhandene Basis ist eine kleinste: 9
    Gruppen (|G|, vorhanden, kleinste, kleinste mit Rang-eins-B'): 1,1,1,1:17  1,2,2,2:4  2,3,3,3:3  2,4,4,4:5  3,6,6,6:1
    kleinste Basis ohne Nebenbedingung, neu gebaut: Brent verletzt 0, Delta_A=0, Delta_B=0, Inzidenzsumme neu gezaehlt 60, Rang-zwei-B' 0
    kleinste Basis mit Rang-eins-B', neu gebaut: Brent verletzt 0, Delta_A=0, Delta_B=0, Inzidenzsumme neu gezaehlt 60, Rang-zwei-B' 0
  Schritt 3: Inzidenzsumme vorhanden 60, kleinste 60, kleinste mit Rang-eins-B' 60; 6l = 60; |Y| = 40; Mittelwert kleinste/|Y| = 3/2 (3/2 = 3/2)
  Schritt 5: keine Gruppen mit gleichem B oder C; Senkung durch kombinierbare B-Gruppen: 0, nach Ersetzen der A-Gruppen durch ihre kleinste Basis mit Rang-eins-B': 0

=== s422a+hk3  Klasse D+  m=10 r=50 l=11 |Y|=39  Delta_A=1 Delta_B=1  Brent verletzt 0 von 3600
  Schritt 1: Gruppengroessen 1:7 2:8 3:4 4:1   B und C je Gruppe unabhaengig: 20 von 20
    Rang-eins-Punkte von W_B (|G|, Art, Zahl der Klassen): 2|Spalten|1:7  2|Spalten|2:1  3|Spalten|1:2  3|Spalten|2:2  4|Spalten|2:1
  Schritt 2, |G| = 2, Lage auf P^1 (u mit K_u = 0, Vielfachheiten der Punkte K_u, Vielfachheiten der beiden vorhandenen Punkte): 0;(2, 1);(1, 2):1  0;(4, 2);(2, 4):1  2;(3, 1);(0, 1):2  2;(3, 1);(1, 0):1  2;(3, 1);(1, 3):1  2;(3, 1);(3, 1):2
    I_M der Glieder paarweise disjunkt: 2 von 13 Gruppen mit |G| >= 2; Gruppen mit einem Glied |I_M| = 0: 0
    Gruppen mit |G| >= 2: 13; kleinste Basis eindeutig bis auf Skalare: ohne Nebenbedingung 11, mit Rang-eins-B' 11; vorhandene Basis ist eine kleinste: 5
    Gruppen (|G|, vorhanden, kleinste, kleinste mit Rang-eins-B'): 1,1,1,1:4  1,2,2,2:3  2,11,8,8:3  2,3,3,3:1  2,6,6,6:1  2,8,8,8:3  3,10,8,8:1  3,11,10,10:1  3,12,9,9:1  3,18,11,11:1  4,14,10,10:1
    kleinste Basis ohne Nebenbedingung, neu gebaut: Brent verletzt 0, Delta_A=1, Delta_B=1, Inzidenzsumme neu gezaehlt 115, Rang-zwei-B' 0
    kleinste Basis mit Rang-eins-B', neu gebaut: Brent verletzt 0, Delta_A=1, Delta_B=1, Inzidenzsumme neu gezaehlt 115, Rang-zwei-B' 0
  Schritt 3: Inzidenzsumme vorhanden 141, kleinste 115, kleinste mit Rang-eins-B' 115; 6l = 66; |Y| = 39; Mittelwert kleinste/|Y| = 115/39 (3/2 = 3/2)
  Schritt 5: B-Gruppe|G|=2 kombinierbar:1; Senkung durch kombinierbare B-Gruppen: 2, nach Ersetzen der A-Gruppen durch ihre kleinste Basis mit Rang-eins-B': 0

=== hk5-bw  Klasse D0opt  m=5 r=25 l=5 |Y|=20  Delta_A=0 Delta_B=0  Brent verletzt 0 von 900
  Schritt 1: Gruppengroessen 1:20   B und C je Gruppe unabhaengig: 20 von 20
    Rang-eins-Punkte von W_B (|G|, Art, Zahl der Klassen): 
    (V2)-Partner (gleiche Eingabelinie) der Gruppenglieder: |G|=1, 1 Spaltenklasse: Partner bilden genau eine Gruppe:20
    I_M der Glieder paarweise disjunkt: 0 von 0 Gruppen mit |G| >= 2; Gruppen mit einem Glied |I_M| = 0: 0
    Gruppen mit |G| >= 2: 0; kleinste Basis eindeutig bis auf Skalare: ohne Nebenbedingung 0, mit Rang-eins-B' 0; vorhandene Basis ist eine kleinste: 0
    Gruppen (|G|, vorhanden, kleinste, kleinste mit Rang-eins-B'): 1,1,1,1:10  1,2,2,2:10
    kleinste Basis ohne Nebenbedingung, neu gebaut: Brent verletzt 0, Delta_A=0, Delta_B=0, Inzidenzsumme neu gezaehlt 30, Rang-zwei-B' 0
    kleinste Basis mit Rang-eins-B', neu gebaut: Brent verletzt 0, Delta_A=0, Delta_B=0, Inzidenzsumme neu gezaehlt 30, Rang-zwei-B' 0
  Schritt 3: Inzidenzsumme vorhanden 30, kleinste 30, kleinste mit Rang-eins-B' 30; 6l = 30; |Y| = 20; Mittelwert kleinste/|Y| = 3/2 (3/2 = 3/2)
  Schritt 5: keine Gruppen mit gleichem B oder C; Senkung durch kombinierbare B-Gruppen: 0, nach Ersetzen der A-Gruppen durch ihre kleinste Basis mit Rang-eins-B': 0

=== s422e-bw  Klasse D0opt  m=5 r=25 l=5 |Y|=20  Delta_A=0 Delta_B=0  Brent verletzt 0 von 900
  Schritt 1: Gruppengroessen 1:12 2:4   B und C je Gruppe unabhaengig: 16 von 16
    Rang-eins-Punkte von W_B (|G|, Art, Zahl der Klassen): 2|Spalten|1:2  2|Spalten|2:2
    (V2)-Partner (gleiche Eingabelinie) der Gruppenglieder: |G|=1, 1 Spaltenklasse: Partner bilden genau eine Gruppe:8  |G|=1, 1 Spaltenklasse: Partner verteilt:4  |G|=2, 1 Spaltenklasse: Partner bilden genau eine Gruppe:2  |G|=2, 2 Spaltenklassen: Partner verteilt:2
  Schritt 2, |G| = 2, Lage auf P^1 (u mit K_u = 0, Vielfachheiten der Punkte K_u, Vielfachheiten der beiden vorhandenen Punkte): 0;(1, 1);(1, 1):1  0;(2, 1);(1, 2):2  0;(2, 1);(2, 1):1
    I_M der Glieder paarweise disjunkt: 4 von 4 Gruppen mit |G| >= 2; Gruppen mit einem Glied |I_M| = 0: 0
    Gruppen mit |G| >= 2: 4; kleinste Basis eindeutig bis auf Skalare: ohne Nebenbedingung 4, mit Rang-eins-B' 4; vorhandene Basis ist eine kleinste: 4
    Gruppen (|G|, vorhanden, kleinste, kleinste mit Rang-eins-B'): 1,1,1,1:5  1,2,2,2:7  2,2,2,2:1  2,3,3,3:3
    kleinste Basis ohne Nebenbedingung, neu gebaut: Brent verletzt 0, Delta_A=0, Delta_B=0, Inzidenzsumme neu gezaehlt 30, Rang-zwei-B' 0
    kleinste Basis mit Rang-eins-B', neu gebaut: Brent verletzt 0, Delta_A=0, Delta_B=0, Inzidenzsumme neu gezaehlt 30, Rang-zwei-B' 0
  Schritt 3: Inzidenzsumme vorhanden 30, kleinste 30, kleinste mit Rang-eins-B' 30; 6l = 30; |Y| = 20; Mittelwert kleinste/|Y| = 3/2 (3/2 = 3/2)
  Schritt 5: keine Gruppen mit gleichem B oder C; Senkung durch kombinierbare B-Gruppen: 0, nach Ersetzen der A-Gruppen durch ihre kleinste Basis mit Rang-eins-B': 0

=== 3x2x5-r25-s422e-b2  Klasse b2  m=5 r=25 l=5 |Y|=20  Delta_A=0 Delta_B=1  Brent verletzt 0 von 900
  Schritt 1: Gruppengroessen 1:12 2:4   B und C je Gruppe unabhaengig: 16 von 16
    Rang-eins-Punkte von W_B (|G|, Art, Zahl der Klassen): 2|Spalten|1:2  2|Spalten|2:1  2|zwei Punkte|2:1
    (V2)-Partner (gleiche Eingabelinie) der Gruppenglieder: ohne Partner:2  |G|=1, 1 Spaltenklasse: Partner bilden genau eine Gruppe:8  |G|=1, 1 Spaltenklasse: Partner verteilt:3  |G|=2, 1 Spaltenklasse: Partner bilden genau eine Gruppe:2  |G|=2, 2 Spaltenklassen: Partner verteilt:1
  Schritt 2, |G| = 2, Lage auf P^1 (u mit K_u = 0, Vielfachheiten der Punkte K_u, Vielfachheiten der beiden vorhandenen Punkte): 0;(1, 1);(1, 0):1  0;(2, 1);(1, 2):2  0;(2, 1);(2, 1):1
    I_M der Glieder paarweise disjunkt: 3 von 4 Gruppen mit |G| >= 2; Gruppen mit einem Glied |I_M| = 0: 0
    Gruppen mit |G| >= 2: 4; kleinste Basis eindeutig bis auf Skalare: ohne Nebenbedingung 4, mit Rang-eins-B' 4; vorhandene Basis ist eine kleinste: 3
    Gruppen (|G|, vorhanden, kleinste, kleinste mit Rang-eins-B'): 1,1,1,1:5  1,2,2,2:7  2,3,2,2:1  2,3,3,3:3
      G=[2, 13] vorhanden [1, 2] kleinste 2 (Kosten [1, 1]) mit Rang-eins-B' 2 (Kosten [1, 1]) eindeutig True/True W_B: zwei Punkte; relevante u [14, 25]; dim V_k [0, 2, 2]
      G=[3, 22] vorhanden [1, 2] kleinste 3 (Kosten [1, 2]) mit Rang-eins-B' 3 (Kosten [1, 2]) eindeutig True/True W_B: Spalten; relevante u [14, 16, 19]; dim V_k [0, 1, 2, 2]
      G=[9, 20] vorhanden [2, 1] kleinste 3 (Kosten [1, 2]) mit Rang-eins-B' 3 (Kosten [2, 1]) eindeutig True/True W_B: Spalten; relevante u [5, 19, 25]; dim V_k [0, 1, 2, 2]
      G=[10, 24] vorhanden [2, 1] kleinste 3 (Kosten [1, 2]) mit Rang-eins-B' 3 (Kosten [1, 2]) eindeutig True/True W_B: Spalten; relevante u [14, 16, 19]; dim V_k [0, 1, 2, 2]
    kleinste Basis ohne Nebenbedingung, neu gebaut: Brent verletzt 0, Delta_A=0, Delta_B=0, Inzidenzsumme neu gezaehlt 30, Rang-zwei-B' 0
    kleinste Basis mit Rang-eins-B', neu gebaut: Brent verletzt 0, Delta_A=0, Delta_B=0, Inzidenzsumme neu gezaehlt 30, Rang-zwei-B' 0
  Schritt 3: Inzidenzsumme vorhanden 31, kleinste 30, kleinste mit Rang-eins-B' 30; 6l = 30; |Y| = 20; Mittelwert kleinste/|Y| = 3/2 (3/2 = 3/2)
  Schritt 5: keine Gruppen mit gleichem B oder C; Senkung durch kombinierbare B-Gruppen: 0, nach Ersetzen der A-Gruppen durch ihre kleinste Basis mit Rang-eins-B': 0

=== 3x2x7-r35-hk71-b2  Klasse b2  m=7 r=35 l=7 |Y|=28  Delta_A=0 Delta_B=1  Brent verletzt 0 von 1764
  Schritt 1: Gruppengroessen 1:20 2:4   B und C je Gruppe unabhaengig: 24 von 24
    Rang-eins-Punkte von W_B (|G|, Art, Zahl der Klassen): 2|Spalten|2:3  2|zwei Punkte|2:1
    (V2)-Partner (gleiche Eingabelinie) der Gruppenglieder: ohne Partner:2  |G|=1, 1 Spaltenklasse: Partner bilden genau eine Gruppe:12  |G|=1, 1 Spaltenklasse: Partner verteilt:7  |G|=2, 2 Spaltenklassen: Partner verteilt:3
  Schritt 2, |G| = 2, Lage auf P^1 (u mit K_u = 0, Vielfachheiten der Punkte K_u, Vielfachheiten der beiden vorhandenen Punkte): 0;(2, 1);(1, 2):3  0;(2, 2);(2, 0):1
    I_M der Glieder paarweise disjunkt: 3 von 4 Gruppen mit |G| >= 2; Gruppen mit einem Glied |I_M| = 0: 0
    Gruppen mit |G| >= 2: 4; kleinste Basis eindeutig bis auf Skalare: ohne Nebenbedingung 4, mit Rang-eins-B' 4; vorhandene Basis ist eine kleinste: 3
    Gruppen (|G|, vorhanden, kleinste, kleinste mit Rang-eins-B'): 1,1,1,1:11  1,2,2,2:9  2,3,3,3:3  2,6,4,4:1
      G=[5, 14] vorhanden [2, 4] kleinste 4 (Kosten [2, 2]) mit Rang-eins-B' 4 (Kosten [2, 2]) eindeutig True/True W_B: zwei Punkte; relevante u [19, 22, 31, 34]; dim V_k [0, 0, 2, 2, 2]
      G=[7, 15] vorhanden [2, 1] kleinste 3 (Kosten [1, 2]) mit Rang-eins-B' 3 (Kosten [2, 1]) eindeutig True/True W_B: Spalten; relevante u [16, 22, 25]; dim V_k [0, 1, 2, 2]
      G=[9, 20] vorhanden [2, 1] kleinste 3 (Kosten [1, 2]) mit Rang-eins-B' 3 (Kosten [2, 1]) eindeutig True/True W_B: Spalten; relevante u [19, 25, 28]; dim V_k [0, 1, 2, 2]
      G=[11, 21] vorhanden [2, 1] kleinste 3 (Kosten [1, 2]) mit Rang-eins-B' 3 (Kosten [2, 1]) eindeutig True/True W_B: Spalten; relevante u [22, 28, 31]; dim V_k [0, 1, 2, 2]
    kleinste Basis ohne Nebenbedingung, neu gebaut: Brent verletzt 0, Delta_A=0, Delta_B=0, Inzidenzsumme neu gezaehlt 42, Rang-zwei-B' 0
    kleinste Basis mit Rang-eins-B', neu gebaut: Brent verletzt 0, Delta_A=0, Delta_B=0, Inzidenzsumme neu gezaehlt 42, Rang-zwei-B' 0
  Schritt 3: Inzidenzsumme vorhanden 44, kleinste 42, kleinste mit Rang-eins-B' 42; 6l = 42; |Y| = 28; Mittelwert kleinste/|Y| = 3/2 (3/2 = 3/2)
  Schritt 5: keine Gruppen mit gleichem B oder C; Senkung durch kombinierbare B-Gruppen: 0, nach Ersetzen der A-Gruppen durch ihre kleinste Basis mit Rang-eins-B': 0

=== 3x2x8-r40-hk71-b2  Klasse b2  m=8 r=40 l=8 |Y|=32  Delta_A=0 Delta_B=1  Brent verletzt 0 von 2304
  Schritt 1: Gruppengroessen 1:12 2:7 3:2   B und C je Gruppe unabhaengig: 21 von 21
    Rang-eins-Punkte von W_B (|G|, Art, Zahl der Klassen): 2|Spalten|1:2  2|Spalten|2:4  2|zwei Punkte|2:1  3|Spalten|1:2
    (V2)-Partner (gleiche Eingabelinie) der Gruppenglieder: ohne Partner:2  |G|=1, 1 Spaltenklasse: Partner bilden genau eine Gruppe:8  |G|=1, 1 Spaltenklasse: Partner verteilt:3  |G|=2, 1 Spaltenklasse: Partner bilden genau eine Gruppe:2  |G|=2, 2 Spaltenklassen: Partner verteilt:4  |G|=3, 1 Spaltenklasse: Partner bilden genau eine Gruppe:2
  Schritt 2, |G| = 2, Lage auf P^1 (u mit K_u = 0, Vielfachheiten der Punkte K_u, Vielfachheiten der beiden vorhandenen Punkte): 0;(1, 1);(1, 1):2  0;(2, 1);(1, 2):2  0;(2, 2);(2, 0):1  0;(2, 2);(2, 2):2
    I_M der Glieder paarweise disjunkt: 8 von 9 Gruppen mit |G| >= 2; Gruppen mit einem Glied |I_M| = 0: 0
    Gruppen mit |G| >= 2: 9; kleinste Basis eindeutig bis auf Skalare: ohne Nebenbedingung 9, mit Rang-eins-B' 9; vorhandene Basis ist eine kleinste: 8
    Gruppen (|G|, vorhanden, kleinste, kleinste mit Rang-eins-B'): 1,1,1,1:4  1,2,2,2:8  2,2,2,2:2  2,3,3,3:2  2,4,4,4:2  2,6,4,4:1  3,3,3,3:2
      G=[2, 8] vorhanden [2, 4] kleinste 4 (Kosten [2, 2]) mit Rang-eins-B' 4 (Kosten [2, 2]) eindeutig True/True W_B: zwei Punkte; relevante u [17, 23, 28, 40]; dim V_k [0, 0, 2, 2, 2]
      G=[4, 10] vorhanden [2, 2] kleinste 4 (Kosten [2, 2]) mit Rang-eins-B' 4 (Kosten [2, 2]) eindeutig True/True W_B: Spalten; relevante u [17, 22, 28, 29]; dim V_k [0, 0, 2, 2, 2]
      G=[5, 38] vorhanden [2, 1] kleinste 3 (Kosten [1, 2]) mit Rang-eins-B' 3 (Kosten [2, 1]) eindeutig True/True W_B: Spalten; relevante u [22, 23, 40]; dim V_k [0, 1, 2, 2]
      G=[6, 12] vorhanden [2, 2] kleinste 4 (Kosten [2, 2]) mit Rang-eins-B' 4 (Kosten [2, 2]) eindeutig True/True W_B: Spalten; relevante u [22, 23, 29, 34]; dim V_k [0, 0, 2, 2, 2]
      G=[11, 39] vorhanden [2, 1] kleinste 3 (Kosten [1, 2]) mit Rang-eins-B' 3 (Kosten [2, 1]) eindeutig True/True W_B: Spalten; relevante u [29, 34, 40]; dim V_k [0, 1, 2, 2]
      G=[18, 26] vorhanden [1, 1] kleinste 2 (Kosten [1, 1]) mit Rang-eins-B' 2 (Kosten [1, 1]) eindeutig True/True W_B: Spalten; relevante u [17, 28]; dim V_k [0, 2, 2]
      G=[19, 27] vorhanden [1, 1] kleinste 2 (Kosten [1, 1]) mit Rang-eins-B' 2 (Kosten [1, 1]) eindeutig True/True W_B: Spalten; relevante u [17, 28]; dim V_k [0, 2, 2]
      G=[20, 30, 36] vorhanden [1, 1, 1] kleinste 3 (Kosten [1, 1, 1]) mit Rang-eins-B' 3 (Kosten [1, 1, 1]) eindeutig True/True W_B: Spalten; relevante u [22, 29, 35]; dim V_k [0, 3, 3, 3]
      G=[21, 31, 37] vorhanden [1, 1, 1] kleinste 3 (Kosten [1, 1, 1]) mit Rang-eins-B' 3 (Kosten [1, 1, 1]) eindeutig True/True W_B: Spalten; relevante u [22, 29, 35]; dim V_k [0, 3, 3, 3]
    kleinste Basis ohne Nebenbedingung, neu gebaut: Brent verletzt 0, Delta_A=0, Delta_B=0, Inzidenzsumme neu gezaehlt 48, Rang-zwei-B' 0
    kleinste Basis mit Rang-eins-B', neu gebaut: Brent verletzt 0, Delta_A=0, Delta_B=0, Inzidenzsumme neu gezaehlt 48, Rang-zwei-B' 0
  Schritt 3: Inzidenzsumme vorhanden 50, kleinste 48, kleinste mit Rang-eins-B' 48; 6l = 48; |Y| = 32; Mittelwert kleinste/|Y| = 3/2 (3/2 = 3/2)
  Schritt 5: keine Gruppen mit gleichem B oder C; Senkung durch kombinierbare B-Gruppen: 0, nach Ersetzen der A-Gruppen durch ihre kleinste Basis mit Rang-eins-B': 0

# chatgpt-2x-hk3: Ausgangssumme hk3+hk3: Inzidenzsumme 36; markierter Term 1: |I_M| = 4, |I_B| = 2
=== chatgpt-2x-hk3  Klasse ChatGPT-Beispiel  m=6 r=30 l=6 |Y|=24  Delta_A=0 Delta_B=0  Brent verletzt 0 von 1296
  Schritt 1: Gruppengroessen 2:12   B und C je Gruppe unabhaengig: 12 von 12
    Rang-eins-Punkte von W_B (|G|, Art, Zahl der Klassen): 2|Spalten|1:12
    (V2)-Partner (gleiche Eingabelinie) der Gruppenglieder: ohne Partner:2  |G|=2, 1 Spaltenklasse: Partner bilden genau eine Gruppe:10
  Schritt 2, |G| = 2, Lage auf P^1 (u mit K_u = 0, Vielfachheiten der Punkte K_u, Vielfachheiten der beiden vorhandenen Punkte): 0;(1, 1);(1, 1):6  0;(2, 2);(0, 2):1  0;(2, 2);(2, 2):5
    I_M der Glieder paarweise disjunkt: 11 von 12 Gruppen mit |G| >= 2; Gruppen mit einem Glied |I_M| = 0: 0
    Gruppen mit |G| >= 2: 12; kleinste Basis eindeutig bis auf Skalare: ohne Nebenbedingung 12, mit Rang-eins-B' 12; vorhandene Basis ist eine kleinste: 11
    Gruppen (|G|, vorhanden, kleinste, kleinste mit Rang-eins-B'): 2,2,2,2:6  2,4,4,4:5  2,6,4,4:1
      G=[1, 16] vorhanden [4, 2] kleinste 4 (Kosten [2, 2]) mit Rang-eins-B' 4 (Kosten [2, 2]) eindeutig True/True W_B: Spalten; relevante u [7, 15, 22, 30]; dim V_k [0, 0, 2, 2, 2]
      G=[2, 17] vorhanden [2, 2] kleinste 4 (Kosten [2, 2]) mit Rang-eins-B' 4 (Kosten [2, 2]) eindeutig True/True W_B: Spalten; relevante u [7, 15, 22, 30]; dim V_k [0, 0, 2, 2, 2]
      G=[3, 18] vorhanden [2, 2] kleinste 4 (Kosten [2, 2]) mit Rang-eins-B' 4 (Kosten [2, 2]) eindeutig True/True W_B: Spalten; relevante u [7, 12, 22, 27]; dim V_k [0, 0, 2, 2, 2]
      G=[4, 19] vorhanden [2, 2] kleinste 4 (Kosten [2, 2]) mit Rang-eins-B' 4 (Kosten [2, 2]) eindeutig True/True W_B: Spalten; relevante u [7, 12, 22, 27]; dim V_k [0, 0, 2, 2, 2]
      G=[5, 20] vorhanden [2, 2] kleinste 4 (Kosten [2, 2]) mit Rang-eins-B' 4 (Kosten [2, 2]) eindeutig True/True W_B: Spalten; relevante u [12, 15, 27, 30]; dim V_k [0, 0, 2, 2, 2]
      G=[6, 21] vorhanden [2, 2] kleinste 4 (Kosten [2, 2]) mit Rang-eins-B' 4 (Kosten [2, 2]) eindeutig True/True W_B: Spalten; relevante u [12, 15, 27, 30]; dim V_k [0, 0, 2, 2, 2]
      G=[8, 23] vorhanden [1, 1] kleinste 2 (Kosten [1, 1]) mit Rang-eins-B' 2 (Kosten [1, 1]) eindeutig True/True W_B: Spalten; relevante u [7, 22]; dim V_k [0, 2, 2]
      G=[9, 24] vorhanden [1, 1] kleinste 2 (Kosten [1, 1]) mit Rang-eins-B' 2 (Kosten [1, 1]) eindeutig True/True W_B: Spalten; relevante u [7, 22]; dim V_k [0, 2, 2]
      G=[10, 25] vorhanden [1, 1] kleinste 2 (Kosten [1, 1]) mit Rang-eins-B' 2 (Kosten [1, 1]) eindeutig True/True W_B: Spalten; relevante u [12, 27]; dim V_k [0, 2, 2]
      G=[11, 26] vorhanden [1, 1] kleinste 2 (Kosten [1, 1]) mit Rang-eins-B' 2 (Kosten [1, 1]) eindeutig True/True W_B: Spalten; relevante u [12, 27]; dim V_k [0, 2, 2]
      G=[13, 28] vorhanden [1, 1] kleinste 2 (Kosten [1, 1]) mit Rang-eins-B' 2 (Kosten [1, 1]) eindeutig True/True W_B: Spalten; relevante u [15, 30]; dim V_k [0, 2, 2]
      G=[14, 29] vorhanden [1, 1] kleinste 2 (Kosten [1, 1]) mit Rang-eins-B' 2 (Kosten [1, 1]) eindeutig True/True W_B: Spalten; relevante u [15, 30]; dim V_k [0, 2, 2]
    kleinste Basis ohne Nebenbedingung, neu gebaut: Brent verletzt 0, Delta_A=0, Delta_B=0, Inzidenzsumme neu gezaehlt 36, Rang-zwei-B' 0
    kleinste Basis mit Rang-eins-B', neu gebaut: Brent verletzt 0, Delta_A=0, Delta_B=0, Inzidenzsumme neu gezaehlt 36, Rang-zwei-B' 0
  Schritt 3: Inzidenzsumme vorhanden 38, kleinste 36, kleinste mit Rang-eins-B' 36; 6l = 36; |Y| = 24; Mittelwert kleinste/|Y| = 3/2 (3/2 = 3/2)
  Schritt 5: keine Gruppen mit gleichem B oder C; Senkung durch kombinierbare B-Gruppen: 0, nach Ersetzen der A-Gruppen durch ihre kleinste Basis mit Rang-eins-B': 0

# chatgpt-3x-hk3: Ausgangssumme hk3+hk3+hk3: Inzidenzsumme 54; markierter Term 1: |I_M| = 6, |I_B| = 2
=== chatgpt-3x-hk3  Klasse ChatGPT-Beispiel  m=9 r=45 l=9 |Y|=36  Delta_A=0 Delta_B=0  Brent verletzt 0 von 2916
  Schritt 1: Gruppengroessen 3:12   B und C je Gruppe unabhaengig: 12 von 12
    Rang-eins-Punkte von W_B (|G|, Art, Zahl der Klassen): 3|Spalten|1:12
    (V2)-Partner (gleiche Eingabelinie) der Gruppenglieder: ohne Partner:2  |G|=3, 1 Spaltenklasse: Partner bilden genau eine Gruppe:10
    I_M der Glieder paarweise disjunkt: 11 von 12 Gruppen mit |G| >= 2; Gruppen mit einem Glied |I_M| = 0: 0
    Gruppen mit |G| >= 2: 12; kleinste Basis eindeutig bis auf Skalare: ohne Nebenbedingung 12, mit Rang-eins-B' 12; vorhandene Basis ist eine kleinste: 11
    Gruppen (|G|, vorhanden, kleinste, kleinste mit Rang-eins-B'): 3,10,6,6:1  3,3,3,3:6  3,6,6,6:5
      G=[1, 16, 31] vorhanden [6, 2, 2] kleinste 6 (Kosten [2, 2, 2]) mit Rang-eins-B' 6 (Kosten [2, 2, 2]) eindeutig True/True W_B: Spalten; relevante u [7, 15, 22, 30, 37, 45]; dim V_k [0, 0, 3, 3, 3, 3, 3]
      G=[2, 17, 32] vorhanden [2, 2, 2] kleinste 6 (Kosten [2, 2, 2]) mit Rang-eins-B' 6 (Kosten [2, 2, 2]) eindeutig True/True W_B: Spalten; relevante u [7, 15, 22, 30, 37, 45]; dim V_k [0, 0, 3, 3, 3, 3, 3]
      G=[3, 18, 33] vorhanden [2, 2, 2] kleinste 6 (Kosten [2, 2, 2]) mit Rang-eins-B' 6 (Kosten [2, 2, 2]) eindeutig True/True W_B: Spalten; relevante u [7, 12, 22, 27, 37, 42]; dim V_k [0, 0, 3, 3, 3, 3, 3]
      G=[4, 19, 34] vorhanden [2, 2, 2] kleinste 6 (Kosten [2, 2, 2]) mit Rang-eins-B' 6 (Kosten [2, 2, 2]) eindeutig True/True W_B: Spalten; relevante u [7, 12, 22, 27, 37, 42]; dim V_k [0, 0, 3, 3, 3, 3, 3]
      G=[5, 20, 35] vorhanden [2, 2, 2] kleinste 6 (Kosten [2, 2, 2]) mit Rang-eins-B' 6 (Kosten [2, 2, 2]) eindeutig True/True W_B: Spalten; relevante u [12, 15, 27, 30, 42, 45]; dim V_k [0, 0, 3, 3, 3, 3, 3]
      G=[6, 21, 36] vorhanden [2, 2, 2] kleinste 6 (Kosten [2, 2, 2]) mit Rang-eins-B' 6 (Kosten [2, 2, 2]) eindeutig True/True W_B: Spalten; relevante u [12, 15, 27, 30, 42, 45]; dim V_k [0, 0, 3, 3, 3, 3, 3]
      G=[8, 23, 38] vorhanden [1, 1, 1] kleinste 3 (Kosten [1, 1, 1]) mit Rang-eins-B' 3 (Kosten [1, 1, 1]) eindeutig True/True W_B: Spalten; relevante u [7, 22, 37]; dim V_k [0, 3, 3, 3]
      G=[9, 24, 39] vorhanden [1, 1, 1] kleinste 3 (Kosten [1, 1, 1]) mit Rang-eins-B' 3 (Kosten [1, 1, 1]) eindeutig True/True W_B: Spalten; relevante u [7, 22, 37]; dim V_k [0, 3, 3, 3]
      G=[10, 25, 40] vorhanden [1, 1, 1] kleinste 3 (Kosten [1, 1, 1]) mit Rang-eins-B' 3 (Kosten [1, 1, 1]) eindeutig True/True W_B: Spalten; relevante u [12, 27, 42]; dim V_k [0, 3, 3, 3]
      G=[11, 26, 41] vorhanden [1, 1, 1] kleinste 3 (Kosten [1, 1, 1]) mit Rang-eins-B' 3 (Kosten [1, 1, 1]) eindeutig True/True W_B: Spalten; relevante u [12, 27, 42]; dim V_k [0, 3, 3, 3]
      G=[13, 28, 43] vorhanden [1, 1, 1] kleinste 3 (Kosten [1, 1, 1]) mit Rang-eins-B' 3 (Kosten [1, 1, 1]) eindeutig True/True W_B: Spalten; relevante u [15, 30, 45]; dim V_k [0, 3, 3, 3]
      G=[14, 29, 44] vorhanden [1, 1, 1] kleinste 3 (Kosten [1, 1, 1]) mit Rang-eins-B' 3 (Kosten [1, 1, 1]) eindeutig True/True W_B: Spalten; relevante u [15, 30, 45]; dim V_k [0, 3, 3, 3]
    kleinste Basis ohne Nebenbedingung, neu gebaut: Brent verletzt 0, Delta_A=0, Delta_B=0, Inzidenzsumme neu gezaehlt 54, Rang-zwei-B' 0
    kleinste Basis mit Rang-eins-B', neu gebaut: Brent verletzt 0, Delta_A=0, Delta_B=0, Inzidenzsumme neu gezaehlt 54, Rang-zwei-B' 0
  Schritt 3: Inzidenzsumme vorhanden 58, kleinste 54, kleinste mit Rang-eins-B' 54; 6l = 54; |Y| = 36; Mittelwert kleinste/|Y| = 3/2 (3/2 = 3/2)
  Schritt 5: keine Gruppen mit gleichem B oder C; Senkung durch kombinierbare B-Gruppen: 0, nach Ersetzen der A-Gruppen durch ihre kleinste Basis mit Rang-eins-B': 0

=== Uebersicht: Name | Klasse | m | l | r | |Y| | Gruppengroessen | vorhanden | kleinste | kleinste mit Rang-eins-B' | 6l | Mittelwert | Brent (frei/Rang eins) verletzt | Gruppen >= 2 (eindeutig frei/Rang eins)
  3x2x5-r25-hk71 | D0opt | 5 | 5 | 25 | 20 | 1:20 | 30 | 30 | 30 | 30 | 3/2 | 0/0 | 0 (0/0)
  3x2x6-r30-hk71 | D0opt | 6 | 6 | 30 | 24 | 2:12 | 36 | 36 | 36 | 36 | 3/2 | 0/0 | 12 (12/12)
  3x2x7-r35-hk71 | D0opt | 7 | 7 | 35 | 28 | 1:20 2:4 | 42 | 42 | 42 | 42 | 3/2 | 0/0 | 4 (4/4)
  3x2x8-r40-hk71 | D0opt | 8 | 8 | 40 | 32 | 1:12 2:7 3:2 | 48 | 48 | 48 | 48 | 3/2 | 0/0 | 9 (9/9)
  3x2x5-r25-s422e | D0opt | 5 | 5 | 25 | 20 | 1:12 2:4 | 30 | 30 | 30 | 30 | 3/2 | 0/0 | 4 (4/4)
  3x2x7-r35-s422a | D+ | 7 | 8 | 35 | 27 | 1:2 2:8 3:3 | 123 | 97 | 97 | 48 | 97/27 | 0/0 | 11 (9/9)
  3x2x5-r25-nf-hk71 | D0opt | 5 | 5 | 25 | 20 | 1:20 | 30 | 30 | 30 | 30 | 3/2 | 0/0 | 0 (0/0)
  3x2x7-r35-nf-hk71 | D0opt | 7 | 7 | 35 | 28 | 1:20 2:4 | 42 | 42 | 42 | 42 | 3/2 | 0/0 | 4 (4/4)
  hk45 | D0opt | 9 | 9 | 45 | 36 | 3:12 | 54 | 54 | 54 | 54 | 3/2 | 0/0 | 12 (12/12)
  3x2x5-r30-naiv | D0sub | 5 | 0 | 30 | 30 | 5:6 | 0 | 0 | 0 | 0 | 0 | 0/0 | 6 (0/0)
  hk3 | D0opt | 3 | 3 | 15 | 12 | 1:12 | 18 | 18 | 18 | 18 | 3/2 | 0/0 | 0 (0/0)
  strassen+4 | D0sub | 2 | 1 | 11 | 10 | 1:6 2:2 | 6 | 6 | 6 | 6 | 3/5 | 0/0 | 2 (0/0)
  schul-1 | D0sub | 1 | 0 | 6 | 6 | 1:6 | 0 | 0 | 0 | 0 | 0 | 0/0 | 0 (0/0)
  dual-321 | D+ | 1 | 2 | 6 | 4 | 1:4 | 6 | 6 | 6 | 12 | 3/2 | 0/0 | 0 (0/0)
  hk3+st | D0sub | 5 | 4 | 26 | 22 | 1:12 2:2 3:2 | 24 | 24 | 24 | 24 | 12/11 | 0/0 | 4 (2/2)
  st+st | D0sub | 4 | 2 | 22 | 20 | 2:6 4:2 | 12 | 12 | 12 | 12 | 3/5 | 0/0 | 8 (6/6)
  hk3+sb1 | D0sub | 4 | 3 | 21 | 18 | 1:10 2:4 | 18 | 18 | 18 | 18 | 1 | 0/0 | 4 (0/2)
  hk5+hk3 | D0opt | 8 | 8 | 40 | 32 | 1:14 2:9 | 48 | 48 | 48 | 48 | 3/2 | 0/0 | 9 (9/9)
  s422e+hk3 | D0opt | 8 | 8 | 40 | 32 | 1:17 2:6 3:1 | 48 | 48 | 48 | 48 | 3/2 | 0/0 | 7 (7/7)
  hk5+sb1 | D0sub | 6 | 5 | 31 | 26 | 1:20 2:3 | 30 | 30 | 30 | 30 | 15/13 | 0/0 | 3 (0/3)
  hk5+dual | D+ | 6 | 7 | 31 | 24 | 1:16 2:4 | 36 | 36 | 36 | 42 | 3/2 | 0/0 | 4 (4/4)
  hk3+dual | D+ | 4 | 5 | 21 | 16 | 1:12 2:2 | 24 | 24 | 24 | 30 | 3/2 | 0/0 | 2 (2/2)
  schul-8 | D0sub | 8 | 0 | 48 | 48 | 8:6 | 0 | 0 | 0 | 0 | 0 | 0/0 | 6 (0/0)
  hk5+hk5 | D0opt | 10 | 10 | 50 | 40 | 2:20 | 60 | 60 | 60 | 60 | 3/2 | 0/0 | 20 (20/20)
  hk5+s422e | D0opt | 10 | 10 | 50 | 40 | 1:23 2:7 3:1 | 60 | 60 | 60 | 60 | 3/2 | 0/0 | 8 (8/8)
  hk7+hk3 | D0opt | 10 | 10 | 50 | 40 | 1:21 2:8 3:1 | 60 | 60 | 60 | 60 | 3/2 | 0/0 | 9 (9/9)
  s422a+hk3 | D+ | 10 | 11 | 50 | 39 | 1:7 2:8 3:4 4:1 | 141 | 115 | 115 | 66 | 115/39 | 0/0 | 13 (11/11)
  hk5-bw | D0opt | 5 | 5 | 25 | 20 | 1:20 | 30 | 30 | 30 | 30 | 3/2 | 0/0 | 0 (0/0)
  s422e-bw | D0opt | 5 | 5 | 25 | 20 | 1:12 2:4 | 30 | 30 | 30 | 30 | 3/2 | 0/0 | 4 (4/4)
  3x2x5-r25-s422e-b2 | b2 | 5 | 5 | 25 | 20 | 1:12 2:4 | 31 | 30 | 30 | 30 | 3/2 | 0/0 | 4 (4/4)
  3x2x7-r35-hk71-b2 | b2 | 7 | 7 | 35 | 28 | 1:20 2:4 | 44 | 42 | 42 | 42 | 3/2 | 0/0 | 4 (4/4)
  3x2x8-r40-hk71-b2 | b2 | 8 | 8 | 40 | 32 | 1:12 2:7 3:2 | 50 | 48 | 48 | 48 | 3/2 | 0/0 | 9 (9/9)
  chatgpt-2x-hk3 | ChatGPT-Beispiel | 6 | 6 | 30 | 24 | 2:12 | 38 | 36 | 36 | 36 | 3/2 | 0/0 | 12 (12/12)
  chatgpt-3x-hk3 | ChatGPT-Beispiel | 9 | 9 | 45 | 36 | 3:12 | 58 | 54 | 54 | 54 | 3/2 | 0/0 | 12 (12/12)
=== Summen je Klasse: Verfahren | Gruppen >= 2 | I_M disjunkt | eindeutig (frei/Rang eins) | vorhanden = kleinste | kleinste = 6l
  D0opt | 16 | 102 | 102 | 102/102 | 16 | 16
  D+ | 5 | 30 | 8 | 26/26 | 3 | 0
  D0sub | 8 | 33 | 33 | 8/13 | 8 | 8
  b2 | 3 | 17 | 14 | 17/17 | 0 | 3
  ChatGPT-Beispiel | 2 | 24 | 22 | 24/24 | 0 | 2
Laufzeit: 12.7 s
```
