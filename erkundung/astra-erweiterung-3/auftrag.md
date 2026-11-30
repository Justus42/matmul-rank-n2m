# Dritter Auftrag an ein Fremdmodell: eine Vermutung zum Fall δ = 0

Gestellt am 30.11.2026 von einem Chat außerhalb des Projekts, mit Zustimmung von Justus. Die Anfrage gehört zu keiner Stufe des Protokolls. Die Antwort ist eine Angabe, kein Beleg. Es gibt kein erwünschtes Ergebnis.

## Lage und Dateien

Es geht um Verfahren der Länge r für ⟨3,2,m⟩ über einem Körper K (Tensorrang der Multiplikation einer 3×2- mit einer 2×m-Matrix). In Lean bewiesen ist 24k + 11 ≤ R_K(⟨3,2,5k+2⟩). Alles in den angehängten Dateien außer diesem Satz ist ungeprüfte Prosa.

Angehängt, in dieser Reihenfolge:

1. `erkundung/gemini-frage/antwort/schritt-8.txt`: Antwort eines anderen Modells (aus PDF gewonnen, Formeln teils verrutscht). Sie verweist auf „Teil A“ (Lemma dim V_0 ≤ 2e), „Teil B“ (e ≤ 2δ + 2η), „Teil D“, „Teil E“, „Teil F“; das sind die Dateien 2 bis 5. Sie behauptet neu: ein „Stufenlemma“ (Abschnitt 2.1), „Satz 1“ und „Satz 2“ (Abschnitt 2.2) und eine Analyse des Restfalls „2b“ für m = 5k + 3, r = 24k + 15 (Abschnitt 3).
2. `erkundung/s10-01-lemma-ungleichung.md`: Lemma (A) und Ungleichung (B), ausgeschrieben („Teil A“ und „Teil B“).
3. `erkundung/s7-01-uebertragbarkeit.md` („Teil D“).
4. `lean/prosa/s8_familie_bauplan.md` („Teil E“; Bezeichnungen in 1.1 und 1.3, allgemeine Glieder 0-a bis 0-e).
5. `lean/prosa/s5_327_kette.md` („Teil F“; ältere Kette, Nachschlagewerk für K-13 bis K-17, K-22, K-36, K-37).
6. `erkundung/astra-erweiterung-3/d1test-ausgabe.txt`: eine Rechnung des Fragestellers an 31 Verfahren in 93 Normalformen (Programm `d1test.py`, exakt über ℚ).

Bezeichnungen, für ein Verfahren mit (SC): Y und Ω die Indizes mit rk α_t = 1 bzw. 2; e := Σ_t rk α_t − 6m = 2·dim K′ − |Y|; K″ := K′ + a_1K′ + a_2K′; δ := dim K″ − 3m ≥ 0; M := K[a_1,a_2]·K′; η := dim M − dim K″; d_1 := dim(K′ ∩ K^Ω), also die Dimension der Vektoren in ker W, die außerhalb von Ω verschwinden. Allein unter (SC) gilt K^r = K″ + b_0·K′; bei δ = 0 ist diese Summe direkt.

## Die Vermutung

- **(M0)** Für jedes Verfahren für ⟨3,2,m⟩ mit (SC): aus δ = 0 folgt η = 0, also a_1K″ ⊆ K″ und a_2K″ ⊆ K″.
- **(M1)**, schwächer gemeint: aus δ = 0 folgt d_1 = 0, also K′ ∩ K^Ω = 0.
- **(M2)**, quantitativ: 2·d_1 ≤ 3·δ.

Beobachtet: In der Rechnung (Datei 6) gibt es keinen Verstoß gegen (M2); Gleichheit 2·d_1 = 3·δ tritt bei den Lagrange-Verfahren (Polynom vom Grad 6, alle Formen vom Rang 2) und ihren direkten Summen auf. Kein Verfahren der Rechnung hat δ = 0 mit η > 0 oder d_1 > 0. Die Beispiele mit δ = 0 sind aber nur Standardverfahren und Verfahren der Länge 5m; die Rechnung ist dünn. Der Restfall 2b wäre ein Verfahren mit δ = 0 und η > 0.

## Fragen

**Frage 1.** Beweise oder widerlege (M0), (M1) und (M2), jeweils in der größten Allgemeinheit, die du erreichst. Wenn eine Fassung nur mit Zusatzvoraussetzungen gilt ((SN2), (FE), K′ = J·P_1, γ = 0, r < 5m), nenne sie genau. Eine Widerlegung ist ein ausdrücklich angegebenes Verfahren oder eine genau benannte Größe, die frei bleibt. Ein Beweis muss δ = 0 wirklich benutzen: Die Lagrange-Beispiele zeigen, dass die Modulstruktur allein nicht reicht.

**Frage 2.** Wenn du Frage 1 nicht entscheiden kannst: Was ist der erste Schritt, der sich beweisen lässt, und welche Rechnung (welche Verfahren, welche Größen) könnte die Vermutung widerlegen?

**Frage 3.** Prüfe in Datei 1 das Stufenlemma (2.1), Satz 1 und Satz 2 (2.2) Schritt für Schritt gegen die Dateien 2 bis 5. An welcher Stelle folgt ein Schritt nicht? Unterscheide „folgt nicht“, „folgt, knapp begründet“ und „nicht beurteilbar, weil eine Definition fehlt“.

**Frage 4.** Angenommen, (M0) gilt, dazu Lemma (A), Ungleichung (B) und Satz 1. Folgt dann 24k + 16 ≤ R_K(⟨3,2,5k+3⟩) für alle k ≥ 2, und welche Restfälle bleiben für m = 8, r = 39? Prüfe die Herleitung in Datei 1 dazu, statt ihr zu trauen.

## Regeln für die Antwort

- „Ich sehe keinen Weg“ und „gilt nicht“ sind ausdrücklich erlaubt, für jede Frage einzeln.
- Kennzeichne jede Aussage als **[bewiesen]** (Beweis steht vollständig in deiner Antwort), **[aus den Dateien]** (mit Stelle) oder **[vermutet]**.
- Erfinde keine Glieder. Fehlt dir eine Definition, sage welche.
- Antworte auf Deutsch, in höchstens etwa 2.500 Wörtern, und beginne mit einem Satz je Frage.
