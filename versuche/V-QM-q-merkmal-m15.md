Außerhalb der Stufen, ungeprüft, kein Status.

# V-QM: Q-Merkmal bei ⟨3,2,15⟩, k_H = 15, die Wege, die nicht trugen

- **Ziel (übernommen aus `erkundung/char2-allgemein/auftrag-fable-m15-q-merkmal.md`):** die sieben Qp-Zeilen der Klasse {15.9, 15.10} über F₂ ausschließen, mit einer Bedingung aus der Quadrik Q. Was trägt, steht in `erkundung/char2-allgemein/fable-m15-q-merkmal.md`. Hier stehen die Wege, die nicht trugen.

## 1. Polarrang drei als Filter für die Formklassen

- **Idee (hergeleitet):** Bei den Tafeln mit B* = 28 ist Q modulo P₁T eine binäre Quadrik q₉. Die drei Polarkoeffizienten von Q sind unabhängig (`chatgpt-m15-theta.md` §1.2). Die von P₁T liegen in T_Σ ⊗ F, und H(v) schneidet T_Σ ⊗ F nur in einer Geraden. Also müssen die Polarkoeffizienten von q₉ modulo T_Σ mindestens Rang zwei haben.
- **Woran es scheiterte (an einem Modell nachgesehen, Wegwerfskript, nicht im Ordner; daher vermutet):** Alle 227 Klassen, die beim c = 4-Modell den Formtest bestehen, haben dort Rang zwei oder drei. Der Filter schneidet nichts weg.
- **Was man daraus lernt:** Der Polarrang ist nicht der Hebel. Die Wirkung von Q kommt aus der Lage seiner Auswertung in U_r.

## 2. Brent, kontrahiert mit dem Rang-eins-Transporter

- **Idee (hergeleitet):** Für G = e_j ⊗ φ ist die Kontraktion des Tensors mit φ ein ⟨3,2,1⟩ vom Rang 6. Die Stellen mit φ(B_t) ≠ 0 sind bekannt (zwei Klassen von χ = 1-Stellen und Y-Stellen am Punkt e_j). Vielleicht gibt das neue Relationen in U_r.
- **Woran es scheiterte (hergeleitet):** Modulo e_j erhält man Σ_I C_t ā′_t = Σ_II C_t ā′_t = e_i^* ⊗ φ. Die Summe beider Seiten ist genau eine K₀-Zeile. Neu ist nur, dass p_λ zwei verschiedene binäre Nullstellen hat und dass die K₀-Zeilen Rang zwei haben. Das steht jetzt in §2.1 des Berichts und bestimmt U_r, schließt aber nichts aus.
- **Was man daraus lernt:** Kontraktionen mit einzelnen Transportern liefern nur alternierende Formen. Eine neue Zeile braucht eine Form mit Quadrikanteil außerhalb von P₁T.

## 3. Zählungen mit Lemma S auf Labelräumen

- **Idee (hergeleitet):** Lemma S (`erkundung/a10-a12/fable-beweisarchitektur.md` §3) mit (IH_15) gibt dim(𝓡 ∩ (M ⊗ F² ⊗ U′)) ≤ 5j − 1 für jeden j-dimensionalen Teilraum U′ ⊂ X. Angewandt auf U′ = p ⊗ N_p, auf (A ⊗ Λ) ∩ X′ für Labelräume Λ und auf die Zerlegung X = A ⊗ H₀^* ⊕ (beweglicher Teil).
- **Woran es scheiterte (von Hand skizziert, nicht ausgeschrieben; daher vermutet):** Es folgt y_p ≤ 3·dim N_p − 1, höchstens fünf Punkte je reinem Label, höchstens 23 Graphpaare mit Label in H₀^* und mindestens 15 Stellen mit beweglichem Labelanteil. Alle vier Schranken sind mit 27 Graphpaaren und 20 Ω-Stellen verträglich.
- **Was man daraus lernt:** Die Vielfachheiten allein reichen nicht. Sie müssten mit der Farbzerlegung P = ⊕ P^{(v)} zusammen in ein Programm.

## 4. Die Formklasse bei B* = 28 aus der Theorie bestimmen

- **Idee:** Bei B* = 27 ist die neue Formklasse durch das Modell festgelegt. Vielleicht legt eine weitere Identität sie auch bei B* = 28 fest.
- **Woran es scheiterte:** P ist dort eine Hyperebene des Potentialraums, und ich habe keine Bedingung gefunden, die sie auswählt. Die antisymmetrische Dekodierung Σ_Ω C_t(w) N_t ⊗ η_t = w^∧ und die Gleichung Φ = Σ_Ω Φ(a_{t,0}, b_{t,0}) C_t für Φ ∈ 𝒵 sind Folgen des Zielspanns und geben nichts Neues. Es blieb beim Register: 227 von 544 und 3045 von 4678 Klassen bestehen.
- **Was man daraus lernt:** Ein universeller Spanntest kann aus U_r nicht mehr ziehen als die Formen in 𝒵. Der Rest hängt an Farben und Vielfachheiten (H1′ im Bericht).

## 5. Fehler in der ersten Fassung des Tests (behoben)

- **Was passierte (nachgerechnet):** Die erste Fassung reduzierte Vektoren modulo des χ = 0-Spanns nur bis zum ersten Leitbit ohne Pivot. Das ist keine lineare Abbildung. Der Test verwarf damit alles, auch das c = 4-Modell mit allen 544 Kandidaten. Die Probe mit der Nullform (sie muss für n = 0 alle 45 Zielrichtungen geben) zeigte 41 statt 45.
- **Was man daraus lernt:** Ein Test, der ausschließt, braucht eine Positivprobe mit Daten, die bestehen müssen. Sie steht jetzt als V1 in `check/verify.py`.

## 6. Nicht begonnen

- u = 3 für die 54 Modelle mit Rang-eins-Transporter und u = 4: Dort ist U_r größer als der Spann der K₀-Zeilen, die dritte bzw. vierte Zeile ist unbekannt. Der Test bräuchte eine Aufzählung der Merkmalsräume wie in `chatgpt-m15-theta-drei.md` §5.
- dim K₀ ≥ 2 (H3).

- **Runde und Datum:** außerhalb der Stufen, fable-m15-q-merkmal, 25.12.2026.
