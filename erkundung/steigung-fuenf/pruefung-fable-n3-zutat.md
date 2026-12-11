Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu Fables Antwort „Mauer 1: Faserschranke und Schnittgraph“

Lesenotiz des Begleitchats, 12.12.2026, keine Prüfung nach Abschnitt 5. Gelesen: `claude/fable-n3-zutat.md`, ganz.

Eigene Rechnungen:

- `begleitchat-hk-schnittgraph.py`: HK5–HK8 über F₁₀₁.
- `begleitchat-ae-schnittgraph.py`: das ⟨4,2,5⟩-Verfahren von AlphaEvolve über F₁₀₁, mit Codex' Lader aus `claudecode-reale-verfahren.py`.

## 1. Kurzurteil

- **Lemma (F)** |Ω_y| + dim X^y ≤ n ist richtig, kurz und charakteristikfrei. Ich habe den Beweis nachgerechnet. Er braucht nur die exakten Blockgleichungen B_tC_uA_t = δ_tu·I. Für n = 3 folgt (Z3).
- **Satz T** (n = 3, exakter Split, Hypothese (U)) ergibt ℓ ≤ m. Den Beweisgang habe ich gelesen und keinen Fehler gefunden, aber nicht im Einzelnen nachgerechnet.
- **Am ⟨4,2,5⟩-Verfahren gilt (U) vollständig** (gerechnet), und es gibt nur geteilte Zweifachschnitte. Fables Vermutung, die Daten würden eher gegen eine Trennung sprechen, trifft also nicht zu.
  - Der Schnittgraph ist dreiregulär: acht Terme, zwölf Kanten, Kreise mit Fortsätzen. Satz T verbietet genau das für n = 3.
  - Der einzige Schritt, der bei n = 4 bricht, ist die Blockfüllung aus (I): Σ T_Z = K^n ⊗ R_Z braucht den Faktor n = 3.
  - Damit trennt der Kandidat n = 3 von n = 4 an der richtigen Stelle.
- **Die eigentliche Lücke ist (U).** Sie lässt sich aus den Blockgleichungen allein nicht gewinnen.
  - Der hypothetische Blockkern mit m = 24 und ℓ = 25 erfüllt die Blockgleichungen und hat ℓ > m. Laut Fable muss er (U) verletzen.
  - Ein Beweis von (U) muss also den Y-Teil der Brent-Identität benutzen.

## 2. Nachgerechnet

**hergeleitet (Prosa)** — Beweis von (F):

- Für t ∈ Ω_y, y = φ_tB_t und φ_ta_t = 0 gilt yC_uA_ta_t = φ_t(B_tC_uA_t)a_t = δ_tu·φ_ta_t = 0. Also liegt A_ta_t in X^y.
- Mit φ_ta′_t = 1 ist yC_uA_ta′_t = δ_tu für u, t ∈ Ω_y. Die Zeilen yC_u sind also unabhängig.
- Folgerungen (Z3a, b) und die Knoten-Kanten-Kappe 2ℓ ≤ (n − 1)N folgen direkt.

**gerechnet (Programm), HK5–HK8:**

- Der Schnittgraph der Ω-Zeilenräume ist bei HK5 ein 5-Kreis, bei HK6 zwei Dreiecke, bei HK7 ein 7-Kreis und bei HK8 ein 8-Kreis.
- Alle Grade sind 2, es gibt keine gleichen Zeilenräume.
- An jeder Kante schneiden sich die linken Bilder H_t, H_u in einer Geraden, wie (Z3b) verlangt.
- Fables Handprobe an HK5 (Produkte 11, 16, 17, 22, 25, also 0-basiert 10, 15, 16, 21, 24) stimmt.

**gerechnet (Programm), ⟨4,2,5⟩, r = 32:**

| Größe | Wert |
|---|---|
| Ω-Terme ℓ | 8 |
| Schnittpunkte | 12, je zwei Terme |
| je Schnittpunkt | dim X^y = 1, gemeinsamer linker Faktor (geteilt) |
| Dreifachpunkte | keine |
| windschiefe Kreuzungen | keine |
| (F) | an allen Schnittpunkten erfüllt |
| Grade im Schnittgraphen | alle 3 |
| dim W₀ | 12 = nm − ℓ = dim X, also ist X gefüllt |
| Tests von (U) | 1016 (jedes u, jede Teilmenge der übrigen), 0 Verletzungen |

## 3. Einordnung

**hergeleitet (Prosa)**

- Fables Auswertungsregel (§5) sagt sinngemäß: Hat das ⟨4,2,5⟩-Verfahren nur geteilte Zweifachschnitte, trennt (Z3) nicht. Das ist zu kurz gegriffen.
  - Satz T braucht zwei n-spezifische Zutaten: (Z3) und den Faktor n in (I).
  - Das ⟨4,2,5⟩-Verfahren verletzt nur die zweite. Ein Kreis Z füllt bei n = 4 seinen Spaltenblock nicht (3k < 4k). Weitere Terme können sich deshalb an den Kreis hängen, und Grad 3 wird möglich.
- **Folge:** Unter (U) ist der exakte Split für n = 3 erledigt, und das echte Gegenbeispiel für n = 4 bricht genau dort, wo n eingeht. Das ist der bisher beste Kandidat für Mauer 1.
- **Was fehlt:**
  1. (U) oder ein Ersatz.
  2. Eine sorgfältige Prüfung von Satz T.
  3. Die Δ > 0-Erweiterung, die für die Steigung nötig bleibt.
- Die Zeugen W1–W3 (Δ = 1) liegen außerhalb, weil (F) die exakten Blockgleichungen braucht.

## 4. Nächste Schritte

- **Messung, Codex:** (U), (F) und der Schnittgraph an HK3–HK8, an den F₂-Sechserkernen und, soweit vorhanden, am Blockkern m = 24. Leitfrage: Wie verletzen die Kerne (U)? Über Fächer oder über Relationen vom Sechserkern-Typ? Auftrag: `auftrag-codex-schnittgraph.md`.
- **Danach Prosa** (Fable oder ChatGPT), je nach Messergebnis:
  - (U) aus dem Y-Teil der Brent-Identität herleiten;
  - Satz T gegenlesen.
