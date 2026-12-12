Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenprüfung: Verfahren mit weniger als 5m Produkten für ⟨3,2,15⟩ und ⟨3,2,16⟩ (Pappus-Schlupfkopplung)

Begleitchat (Claude Opus 5.5), 12.12.2026. Lesestand `main` @ `00eb1d0` und später. Keine Prüfung nach Abschnitt 5 des Protokolls.

Geprüft wurden zwei voneinander unabhängig entstandene Funde:

- **ChatGPT:** Übergabe `chatgpt-uebergabe-pappus-79.md` mit Zertifikat `3x2x16-r79-pappus.json`.
- **Codex:** PR #971, `codex-schlupfsuche.md` und `.py`, Zweig `codex/schlupfsuche`, mit den Verfahren aus seinem `--dump`-Lauf.

## 1. Ergebnis

**gerechnet (Programm)** — Mit zwei eigenen Prüfern, die weder Generator noch Prüfer von ChatGPT oder Codex benutzen:

| Verfahren | Körper | m | r | 5m − r | Matrixeinheitenpaare | Zufallstests | Typen | Δ_A, Δ_B |
|---|---|---:|---:|---:|---|---|---|---|
| ChatGPT-JSON (SHA-256 `4fce675b…7d95461`) | GF(3) | 16 | 79 | 1 | 192, 0 Fehler | 200, 0 Fehler | (1,1)·62, (2,2)·17 | 0, 0 |
| Codex `linked` | GF(3) | 16 | 79 | 1 | 192, 0 Fehler | 100, 0 Fehler | (1,1)·62, (2,2)·17 | 0, 0 |
| Codex `linked` | GF(4) | 16 | 79 | 1 | 192, 0 Fehler | 100, 0 Fehler | (1,1)·62, (2,2)·17 | 0, 0 |
| Codex `compact` | GF(3) | 15 | 74 | 1 | 180, 0 Fehler | 100, 0 Fehler | (1,1)·58, (2,2)·16 | 0, 0 |
| Codex `compact` | GF(4) | 15 | 74 | 1 | 180, 0 Fehler | 100, 0 Fehler | (1,1)·58, (2,2)·16 | 0, 0 |

Der Hash der übergebenen JSON stimmt mit dem in der Übergabe genannten überein.

**Feldkonvention.** Die Prüfer lesen jedes Verfahren wörtlich als Algorithmus: Für X ∈ K^{3×2} und Y ∈ K^{2×m} gilt Z[k][l] = Σ_t w_t[k][l]·⟨u_t, X⟩·⟨v_t, Y⟩. Geprüft wird Z = XY:

- auf allen Paaren von Matrixeinheiten, was wegen Bilinearität die volle Identität ist;
- zusätzlich auf Zufallsmatrizen.

Es gibt also keine Transpositionsfrage. Das ist genau der Rangbegriff von `ergebnisse/schranken-32m.md`: A·B = Σ_t α_t(A)·β_t(B)·C_t.

GF(4) ist als {0, 1, X, X+1} mit X² = X + 1 umgesetzt (Addition XOR, Multiplikation über Logarithmen). Ränge der Faktoren über 2×2-Minoren.

## 2. Exakte Ränge

**übernommen (Quelle)** — Claim A aus `ergebnisse/schranken-32m.md`, Status geprüft (B-040), Lean-Satz `MatMulRank.yang_plus_one_from_twelve`: Für jeden Körper K und m ≥ 12 gilt 24m + 7 ≤ 5·R_K(⟨3,2,m⟩).

**hergeleitet (Prosa)** — Die Untergrenzen aus Claim A:

| m | (24m + 7)/5 | Untergrenze |
|---:|---:|---:|
| 15 | 73,4 | R ≥ 74 |
| 16 | 78,2 | R ≥ 79 |

Mit den geprüften Verfahren folgt, vorbehaltlich einer Prüfung nach Abschnitt 5:

- **R_K(⟨3,2,15⟩) = 74 und R_K(⟨3,2,16⟩) = 79** für jeden Körper K der Charakteristik 3;
- ebenso für jeden Körper, der F₄ enthält.

Die Koeffizienten liegen in F₃ bzw. F₄, die Identitäten gelten also unverändert in jedem Oberkörper.

**hergeleitet (Prosa)** — Folgerungen:

- **Die Hopcroft–Kerr-Grenze 5m ist für n = 3 nicht in allen Körpern der Rang.** Für m = 15 und 16 liegt sie in Charakteristik 3 und über F₄ um eins zu hoch.
- **Obergrenze der Steigung:** Direkte Summen entlang m geben R(⟨3,2,15k⟩) ≤ 74k, also lim sup R/m ≤ 74/15 ≈ 4,9333 in diesen Körpern. Codex' `compact*k` sind genau diese Summen, mit r − 5m = −k.
- **Die Steigung 5 ist dort widerlegt.** Das Zwischenziel „Untergrenze über 4,9“ ist dort nur noch bis 74/15 möglich.
- **Über F₂ folgt nichts.** Hopcroft–Kerr 1971 gilt dort, und die Pappus-Konfiguration lässt sich über F₂ nicht einbetten (Codex C7).
- **Über Charakteristik 0 und andere Körper folgt nichts.** Das ist die wichtigste offene Frage.
- **Nicht berührt sind:**
  - die charakteristikfreien Untergrenzen (63/13 in Lean, 354/73 in der Erkundung);
  - der Starrheitssatz für m = 9 in Charakteristik 2.

  Beim zweiten ist zu beachten: Bei m = 15 gibt es über F₄ ein kürzeres Verfahren. Eine Verallgemeinerung von m = 9 auf alle m in Charakteristik 2 ist damit ausgeschlossen, jedenfalls für Körper, die F₄ enthalten.

## 3. Bau (Gegenlesung)

**hergeleitet (Prosa)**

- Der Mechanismus ist bei ChatGPT und Codex derselbe, unabhängig gefunden:
  - zwei Kopien eines Pappus-Kerns mit ε = σ = 1 (C7);
  - dazu entweder ein Verbindungsterm (ℓ = 17, m′ = 16) oder eine Zeilenidentifikation (ℓ = 16, m′ = 15).
  - Das Ergebnis ist jeweils ε = 2, σ = 0 bei direkter Summe P₁ ⊕ P₂ ⊕ P₃ ⊕ Q. Nach ℓ = m′ + (ε − σ)/2 folgt ℓ = m′ + 1.
- Die Ergänzung zum Verfahren (Fable §4, Codex C5) ist durch die Vollprüfung der fertigen Verfahren abgedeckt. Für die konkreten Instanzen kommt es auf die allgemeine Herleitung nicht an.
- Die Konsequenz aus der Blockwiederholung (direkte Summe) ist elementar.
- ChatGPTs Identität A M B = tr(M)·q + (M₀₁ − M₁₁)·w₁ + (M₁₀ + M₁₁)·w₂ − M₁₁·w₃ habe ich nachgerechnet:
  - A = [g h], B = [ρ; σ];
  - A M B = M₀₀·g⊗ρ + M₀₁·g⊗σ + M₁₀·h⊗ρ + M₁₁·h⊗σ;
  - einsetzen mit w₃ = (g+h)⊗(ρ−σ).
- Die Repo-Prüfer, nach denen die Übergabe fragt, gibt es so nicht. Unter `verfahren/` liegen nur Berichte, keine Prüfprogramme. Ersatz sind die beiden eigenen Prüfer hier.

## 4. Empfehlung

1. **Formale Absicherung.** Ein Lean-Satz, der die Identität für F₃ und F₄ prüft, durch Rechnung über `ZMod 3` und `GaloisField 2 2` bzw. eine explizite F₄-Struktur, ohne `native_decide`, wenn möglich. Zusammen mit Claim A ergibt das die exakten Ränge 74 und 79.
2. **Andere Körper.** Codex soll denselben Bau über F₅, F₇, F₉, F₁₀₁ und über Q bzw. Z[1/N] versuchen: Pappus-Einbettung, Direktheit, Verbindung oder Identifikation. Ein Fund in Charakteristik 0 würde die Hopcroft–Kerr-Vermutung für n = 3 auch dort widerlegen.
3. **Kleinste Breite.** Gibt es Verfahren mit weniger als 5m Produkten für m ≤ 14? Für m ≤ 8 sind die Ränge bekannt (Programmfehler ausschließen). Interessant sind m = 9 bis 14, für m = 9 nur außerhalb von Charakteristik 2.
4. **Neuheit und Literatur** vor jeder Außenwirkung prüfen.
5. **Eine Prüfung nach Abschnitt 5** entscheidet Justus. Ohne sie gilt hier nichts als geprüft.

## 5. Prüfprotokoll (unveränderte Ausgaben)

```text
$ sha256sum 3x2x16-r79-pappus.json
4fce675b2327a812310552b36a24eb1c83ab1636860f272c0751ef0f67d95461  3x2x16-r79-pappus.json
$ python3 begleitchat-pruefung-json.py 3x2x16-r79-pappus.json 3
file 3x2x16-r79-pappus.json sha256 4fce675b2327a812310552b36a24eb1c83ab1636860f272c0751ef0f67d95461
n,k,m,r,p 3 2 16 79 3  zero terms 0
unit-pair checks 192 failed 0  random checks 200 failed 0
types [((1, 1), 62), ((2, 2), 17)]  Delta_A 0  Delta_B 0  5m - r = 1
$ python3 -B codex-schlupfsuche.py --dump > dump.txt   (Codex-Programm aus PR #971, unverändert)
$ python3 begleitchat-pruefung-dump.py dump.txt compact 3 15 74
GF(3) m=15 r=74 5m-r=1 unit-pair checks 180 failed 0 random failed 0 types [((1, 1), 58), ((2, 2), 16)] Delta_A 0 Delta_B 0
$ python3 begleitchat-pruefung-dump.py dump.txt compact 4 15 74
GF(4) m=15 r=74 5m-r=1 unit-pair checks 180 failed 0 random failed 0 types [((1, 1), 58), ((2, 2), 16)] Delta_A 0 Delta_B 0
$ python3 begleitchat-pruefung-dump.py dump.txt linked 4 16 79
GF(4) m=16 r=79 5m-r=1 unit-pair checks 192 failed 0 random failed 0 types [((1, 1), 62), ((2, 2), 17)] Delta_A 0 Delta_B 0
$ python3 begleitchat-pruefung-dump.py dump.txt linked 3 16 79
GF(3) m=16 r=79 5m-r=1 unit-pair checks 192 failed 0 random failed 0 types [((1, 1), 62), ((2, 2), 17)] Delta_A 0 Delta_B 0
```

Die Codex-Verfahren werden bei jedem Lauf des Programms aus PR #971 neu erzeugt. Sie liegen nicht als Datei im Repo.
