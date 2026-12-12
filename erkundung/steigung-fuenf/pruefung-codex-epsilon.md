Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu Codex „ε-Kalkül, Fächerbeispiel und Suche zu Frage (Q)“ (PR #968)

Lesenotiz des Begleitchats, 12.12.2026, keine Prüfung nach Abschnitt 5. Gelesen: `codex-epsilon.md` (Hauptteil, Tabellen, Datensätze). Eigene Rechnung: `begleitchat-q-treffer.py` für den F₃-Treffer mit ℓ = 8.

## 1. Befund

**übernommen (Quelle), Codex:**

- **C5:** Fables Fächerbeispiel ist ein echtes Verfahren für ⟨3,2,5⟩ mit 27 Termen. Es besteht die Brent-Prüfung über F₂, F₃ und F₁₀₁, mit Δ_A = Δ_B = 0, s = 0 und θ = 1. (U) ist verletzt, ε = 0, σ = 4.
- **C1:**
  - Die ε/σ-Tabelle ist bestätigt.
  - Jeder Sechserkern ist als Ganzes minimal mit ε > 0, und alle sechs Terme sind total redundant.
  - Am Kern 24 hat der Zusatzterm (a, b) = (2, 0).
- **C7:**
  - Gegenbeispiele zu (Q) über F₃ und F₄: Pappus-Konfigurationen mit ℓ = 9 (R = 10, ε = 1, σ = 3) und ohne letzte Gerade mit ℓ = 8 (R = 8, ε = 1, σ = 1).
  - P₁ ⊕ P₂ ⊕ P₃ ⊕ Q ist direkt, die Blockgleichungen sind nachgerechnet, und alle Terme haben (2, 3).
  - Über F₂ kein Fund bei 16 437 Konfigurationen. Pappus lässt sich über F₂ nicht einbetten.

**gerechnet (Programm), eigene Rechnung:** Für den F₃-Treffer mit ℓ = 8 nachgerechnet:

- R = 8, W = 15, P = 5, 5, 5, Q = 8, W + Q = 23;
- ε = 1, σ = 1;
- alle acht Terme (2, 3), also total redundant.

Die Lösbarkeit der Blockgleichungen habe ich nicht selbst nachgerechnet.

## 2. Einordnung

**hergeleitet (Prosa)**

- **(Q) ist mit „ja“ beantwortet.** Total redundante Teilkerne gibt es auch bei unabhängigen W_p. Der Weg „(Q) ausschließen, dann ℓ ≤ m“ endet hier.
- **Kein Überschuss:** In allen Treffern ist σ ≥ ε, also ℓ = m′ + (ε − σ)/2 ≤ m′. Totale Redundanz allein erzeugt keinen Überschuss. Er entsteht erst, wenn der Schlupf σ aufgebraucht wird, wie beim Kern 24 durch den Zusatzterm mit (2, 0).
- **Zirkularität:** Die Frage, ob ε > σ in einem ergänzbaren Kern vorkommen kann, ist genau die Frage ℓ > m′. Der ε-Kalkül reduziert Mauer 1 also nicht weiter. Er beschreibt aber die Form möglicher Gegenbeispiele: total redundante Blöcke plus schlupfverbrauchende Zusatzterme.
- **Über F₂ passt alles zu Hopcroft–Kerr 1971:** keine Gegenbeispiele zu (Q), Pappus nicht einbettbar.

## 3. Zwischenbilanz Mauer 1 (exakter Split, n = 3)

**hergeleitet (Prosa)** — Die Kette der letzten Läufe in Kurzform:

1. Faserschranke (F) und (Z3) gelten. Die Blockfüllung braucht n = 3 und trennt von ⟨4,2,5⟩.
2. Unter (U) ist ℓ ≤ m (Satz T).
3. (U) gilt nicht allgemein. Fächer kommen auch bei Δ_A = Δ_B = 0 vor (C5) und kosten keinen B-Defekt.
4. Der Überschuss braucht total redundante Teilkerne (Satz T′). Die gibt es über F₃ und F₄ mit unabhängigen W_p (C7).
5. Ob ein Schlupfverbrauch ε > σ bei einem ergänzbaren Kern möglich ist, ist äquivalent zur Ausgangsfrage.

**Folgerung:** Der Operatorweg über Schnittgraph und Redundanz ist ausgereizt, soweit er den Überschuss strukturell ausschließen sollte. Bleibende Werte:

- die Strukturbefunde (F), (Z3), Lemma D und der ε-Kalkül;
- eine Klasse echter Testobjekte (Fächerverfahren, Pappus-Kerne);
- die Einsicht, dass ein Beweis für n = 3 die Blockfüllung mit einer globalen Zählung verbinden muss, die den Schlupf σ kontrolliert.

**offen:**

- ob die Pappus-Kerne zu Verfahren ergänzbar sind (nach Fables Drei-Punkte-Äquivalenz ja, nicht gebaut);
- ob sich ein Schlupf verbrauchender Anbau an einen ergänzbaren, total redundanten Kern finden lässt. Ein solcher Fund über F₃ oder F₄ wäre ein Kandidat für ℓ > m im exakten Split, also für r < 5m.
