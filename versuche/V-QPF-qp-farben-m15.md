Außerhalb der Stufen, ungeprüft, kein Status.

# V-QPF: Farbstruktur der Y-Stellen bei ⟨3,2,15⟩, u = 2, B* = 28 – die Wege, die nicht trugen

- **Ziel (übernommen aus `erkundung/char2-allgemein/auftrag-opus-m15-qp-farben.md`):** die 30 Modelle der Tafeln {32,1024,65536} und {16,512,32768} mit der Zerlegung P = ⊕_v P^{(v)} entscheiden. Was trägt, steht in `erkundung/char2-allgemein/opus-m15-qp-farben.md`. Hier stehen die Wege, die nicht trugen. Alle Rechnungen dieser Datei liefen mit Wegwerfprogrammen, die nicht im Ordner liegen. Ihre Zahlen sind daher **vermutet**, soweit nicht anders gesagt.

## 1. Farbtest ohne die Formbedingung

- **Idee:** Nur die Farbbedingungen benutzen: Graphpaare, P = ⊕ P^{(v)}, Γ-Bedingung Σ c_t χ_t N_t = 0. Die Formbedingung Φ(ℓ_t, ρ_t) = χ_t·n·N_t wird dabei weggelassen.
- **Woran es scheiterte:** Ohne Φ besteht schon die maximale Färbung (jedes Label in jeder Farbe), und es gibt Färbungen mit Rang 12 in Ω′, die alle 45 Zielrichtungen erreichen. Das Programm im Ordner rechnet die maximale Färbung als Gegenprobe B nach (Modus `free`). Für etwa 3,2 Mio. (c = 4) bzw. 1,7 Mio. (c = 3) zweidimensionale Annullatoren Φ von Ω′ hält die Zählschranke Σ m_p − dim ∩ S_p ≥ 27.
- **Was man daraus lernt:** Die Farbstruktur schneidet nur zusammen mit der Formklasse. Der Test muss je (θ, n) laufen.

## 2. Vollständige Suche über die Punktzerlegungen N_p = ⊕_v N_p^{(v)}

- **Idee:** Für jedes nach der Rangschranke verbliebene (θ, n) alle Zerlegungen der sieben Punkte aufzählen und je Punkt einen Defizittest anwenden.
- **Woran es scheiterte:** Je Punkt gibt es 116 bis 207 175 Möglichkeiten (Wahl von N_p ⊂ Np(θ) mit Kodimensionen, die sich zum Schlupf summieren, und Färbung). Die Tiefensuche über sieben Punkte war auch mit Defizitschranke nicht in 30 Minuten fertig. Bei Schlupf 1 und Defizit 0 schneidet die Schranke an keinem Punkt.
- **Was man daraus lernt:** Eine Suche braucht eine Schranke, die schon bei einem festgelegten Punkt greift. Die Rangschranke tut das nicht (§3).

## 3. Starke χ = 0-Bedingung als farbfreie Relaxation

- **Idee:** Eine Ω-Stelle mit χ = 0 und N_j = 1 ist ein Produkt Q_τ(η) = (a₀, a₁; a₁⊗η, a₀⊗η). Ihr ε-Bild muss einzeln in E_Y liegen. Daraus folgt eine Regenbogenbedingung: η liegt an den drei Punkten der Geraden ⟨a₀, a₁⟩ in den Farbräumen der drei Farben (genauer im Bericht, §3.4). Man maximiert die Dimension der ψ-Werte über alle Färbungen.
- **Woran es scheiterte:**
  - Die farbfreie Relaxation (jede Gerade mit ihrem besten Labelraum) erreicht 13 Dimensionen. Gebraucht werden 18 − chi1 = 11 oder 12. Das reicht nicht für einen Ausschluss.
  - Legt man einen Punkt fest und relaxiert die übrigen, sinkt die Schranke nicht.
  - Von Hand: Eine koordinatenweise Färbung der Konstantlabels macht die vier Geraden außerhalb eines Punkts zu Regenbogengeraden und erreicht 12.
- **Was man daraus lernt:** Bedingung (b) allein schließt nicht aus. Sie muss mit der Rangbedingung (a) in einer gemeinsamen Suche laufen. Das ist die Hängestelle des Berichts.

## 4. Lokale Suche auf der starken Relaxation

- **Idee:** Simuliertes Abkühlen über die Färbungen, Ziel 45 Zielrichtungen im starken relaxierten Test.
- **Woran es scheiterte:** Die beste gefundene Färbung erreicht 35 bis 39 (Ausgabe in `opus-m15-qp-farben/ref/strong.txt`, mit festem Startwert reproduzierbar). Eine erfolglose Suche ist kein Ausschluss.
- **Was man daraus lernt:** Ein Ausschluss braucht eine vollständige Aufzählung oder eine neue Schranke.

- **Runde und Datum:** außerhalb der Stufen, 25.12.2026.
