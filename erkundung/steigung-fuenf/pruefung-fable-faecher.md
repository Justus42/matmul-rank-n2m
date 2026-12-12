Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu Fables Antwort „Fächer und B-Defekt“

Lesenotiz des Begleitchats, 12.12.2026, keine Prüfung nach Abschnitt 5. Gelesen: `claude/fable-faecher.md`, ganz. Eigene Rechnung: `begleitchat-faecherbeispiel.py` (F₁₀₁).

## 1. Kurzurteil

- **Die Vermutung „Fächer kosten B-Defekt“ ist widerlegt, aber nur im Kern.**
  - Fable gibt einen Kern mit einem Fächer an (ℓ = 3, m = 5), der sich zu einem Verfahren mit Δ_A = Δ_B = 0 ergänzen lassen soll.
  - Die Kernzahlen habe ich nachgerechnet. Die Ergänzung zum vollen Verfahren (27 Terme) nicht; sie ist Messpunkt C5.
- **Neu ist der ε-Kalkül.**
  - Mit ε = ℓ + dim R_Ω − dim W₀ und σ = 3·dim R_Ω − dim W₀ − ℓ ≥ 0 gilt ℓ = m′ + (ε − σ)/2, für n = 3.
  - Ein Term erhöht ε nur, wenn er ganz im Spann der übrigen liegt (totale Redundanz).
  - Das ist eine Umformulierung von (I). Sie lokalisiert den Überschuss aber genau.
- **Drei-Punkte-Lemma D benutzt den Y-Teil.** Im exakten A-Split mit nur drei inneren A-Punkten gilt χ ≤ F_rest.
  - Dort kostet nichts B-Defekt. Ob sich ein Kern ergänzen lässt, hängt allein an der Unabhängigkeit der drei Räume W_p.
  - Am Kern 24 ergibt sich χ = 12, also keine Ergänzung über F₂. Das passt zu PR #768.
- **Offen bleibt Frage (Q):** Gibt es bei unabhängigen W_{p₁}, W_{p₂}, W_{p₃} einen total redundanten Teilkern?

## 2. Nachgerechnet

**gerechnet (Programm)** — Fächerbeispiel §2 über F₁₀₁:

| Größe | Wert |
|---|---|
| dim R_Ω | 5 |
| dim W₀ | 8 |
| paarweise Schnitte der R_t | alle 0 |
| Fächerrelation E₁⊗(σ₁ + σ₂ + σ₃) = 0 | erfüllt |
| ε | 0 |
| σ | 4 |

Alles wie bei Fable.

**hergeleitet (Prosa)** — Tabelle in §3 aus den Codex-Zahlen nachgerechnet:

| Objekt | ε | σ | Rechnung |
|---|---:|---:|---|
| Sechserkern | 1 | 1 | 6 + 6 − 11; 18 − 11 − 6 |
| Kern 24 | 2 | 0 | 25 + 24 − 47; 72 − 47 − 25 |
| ⟨4,2,5⟩ | 1 | 0 | 8 + 5 − 12; 20 − 12 − 8 |
| HK | 0 | 0 | |

Dazu stimmen:

- die Formel ℓ′ = m′ + (ε − σ)/2;
- das Schrittlemma (b ≤ 1 bei a = 1, über W_u ∩ W_{Ω′} ⊂ H_u ⊗ (R_u ∩ R_{Ω′})).

**nicht nachgerechnet:**

- Lemma D im Einzelnen;
- Lemma B;
- die F₄-Ungleichungen am Kern 24;
- die Behauptung über die Sechserkerne über F₄ bis F₆₄.

## 3. Einordnung

**hergeleitet (Prosa)**

- Der Drei-Punkte-Fall ist im Wesentlichen der Fall über F₂, weil P¹(F₂) genau drei Punkte hat. Über F₂ ist r ≥ 5m durch Hopcroft–Kerr 1971 bekannt.
  - Ein „nein“ zu (Q) gäbe dort also vor allem einen neuen, strukturellen Beweis eines bekannten Satzes.
  - Für die charakteristikfreie Steigung, also über großen Körpern mit vielen inneren Punkten, fehlt der Ersatz für Lemma D bei mehr als drei Punkten. Fable sagt das selbst (§6).
- Die Lage von Mauer 1 ist damit:
  - n = 3 trennt über die Blockfüllung (Satz T);
  - totale Redundanz ist das einzige Hindernis (Satz T′);
  - im Drei-Punkte-Fall entscheidet (Q);
  - der allgemeine Fall braucht ein Mehrpunkt-Lemma D.
- Der Steigungsgewinn ist weiter null. Das ist ehrliche Grundlagenarbeit.

## 4. Nächste Schritte

1. **Messung (Codex):** C5 (Fächerbeispiel als volles Verfahren), C1 (ε-Kalkül, totale Redundanz an den Sechserkernen), C7 (Suche nach Gegenbeispielen zu (Q) über F₂, F₃, F₄). C2–C4 und C6 sind optional. Auftrag: `auftrag-codex-epsilon.md`.
2. **Danach**, je nach C7:
   - Ohne Gegenbeispiel zu (Q) wäre ein Prosaauftrag zum Mehrpunkt-Lemma D der nächste Schritt.
   - Mit einem Gegenbeispiel ist der Weg über (Q) erledigt.
