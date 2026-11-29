# Auftrag an ein Fremdmodell: Lässt sich der Beweis erweitern?

Gestellt am 29.11.2026 von einem Chat außerhalb des Projekts, mit Zustimmung von Justus. Die Anfrage gehört zu keiner Stufe des Protokolls. Die Antwort ist eine Angabe, kein Beleg; sie ändert keinen Status.

## Lage

Es geht um den Tensorrang R_K(⟨3,2,m⟩) der Multiplikation einer 3×2-Matrix mit einer 2×m-Matrix über einem beliebigen Körper K. Bekannt sind die untere Schranke ⌈(24m+2)/5⌉ (Yang, arXiv:2609.14393, Theorem 1) und die obere Schranke 5m (Hopcroft und Kerr).

In Lean 4 mit Mathlib bewiesen und vom Kern geprüft ist: Für jeden Körper K und jedes k ≥ 1 gilt 24k + 11 ≤ R_K(⟨3,2,5k+2⟩). Das ist Yangs Schranke plus 1 in der Restklasse m ≡ 2 mod 5. Dort ist (24m+2)/5 = 24k+10 ganzzahlig. Der Beweis schließt genau diesen Gleichheitsfall aus (Länge r mit 5r = 24m + 2). Für k = 1 ergibt das zusammen mit der oberen Schranke R(⟨3,2,7⟩) = 35.

Die angehängten Dateien sind Prosa aus dem Projekt, in dieser Reihenfolge:

1. `lean/prosa/s5_327_kette.md`: Begriffe und Glieder K-1 bis K-41 für m = 7, r = 34. Diese Kette ist älter und an einigen Stellen nicht berichtigt. Der Lean-Beweis geht einen kürzeren Weg. Sie dient hier als Nachschlagewerk für Bezeichnungen und für Yangs Ungleichungen (K-13 bis K-19).
2. `erkundung/s7-01-uebertragbarkeit.md`: Was davon für allgemeines m und r gilt, mit dem Restfall für allgemeines m und r.
3. `erkundung/s7-02-restfall-m12.md` und `erkundung/s7-08-kern-nach-k2.md`: der Gleichheitsfall für m = 12, r = 58.
4. `erkundung/s7-einschaetzung.md`: Einschätzung vor dem Beweis, mit der Dimensionsschranke (★): dim K″ + 3m ≤ 3·dim K′ + dim f_0(N).
5. `lean/prosa/s8_familie_bauplan.md`: der Weg für die Familie m = 5k+2, r = 24k+10 in 25 Aussagen. Nach diesem Plan ist der Lean-Beweis geschrieben. Maßgeblich für die Richtigkeit ist allein der Lean-Beweis, nicht diese Texte.

## Fragen

**Frage 1 (Fast-Gleichheitsfall).** Betrachte m = 5k + 3 und r = 24k + 15, also 5r = 24m + 3. Das ist Yangs Schranke in der Restklasse m ≡ 3 mod 5; der kleinste Fall ist m = 8, r = 39. Angenommen, es gibt ein Verfahren dieser Länge in der Lage (L_k) des Bauplans, also mit (SC), (SN2) und (FE).

- a) Welche Werte von rk L, rk H, dim N, dim Ŝ, dim K′ und dim K″ lassen Yangs Ungleichungen und (★) dann zu? Bitte als vollständige Liste der Restfälle, mit Rechnung, für allgemeines k und ausgeschrieben für k = 1.
- b) An welchem Glied des Wegs aus dem Bauplan (Glieder 0 bis 11) bricht der Beweis in diesen Restfällen zuerst, und warum genau?

**Frage 2 (Ersatz).** Gibt es für das Glied aus 1 b) einen Ersatz, mit dem sich Länge 24k + 15 für m = 5k + 3 ausschließen lässt, mindestens für k = 1? Wenn ja: Formuliere das erste neu zu beweisende Lemma als genaue Aussage (so genau wie ein Lean-Satzkopf: alle Voraussetzungen, alle Quantoren), gib einen Beweis oder eine Beweisskizze Schritt für Schritt und nenne eine Rechnung, die das Lemma widerlegen könnte.

**Frage 3 (andere Erweiterungen).** Nenne höchstens zwei andere Erweiterungen, die du für aussichtsreicher oder wertvoller hältst als Frage 2. Beispiele für Richtungen, ohne Vorgabe: die Schranke 24k + 12 für m = 5k + 2 (ein Schritt über den Gleichheitsfall hinaus, für k = 2 wäre das R(⟨3,2,12⟩) = 60), andere Restklassen, oder n ≥ 4. Zu jeder: die Zielaussage genau, und das erste Lemma, das dafür neu zu beweisen wäre, wieder als genaue Aussage.

## Regeln für die Antwort

- Die Antwort „Ich sehe keinen Weg“ ist ausdrücklich erlaubt, für jede Frage einzeln. Es gibt kein erwünschtes Ergebnis.
- Kennzeichne jede Aussage als **[bewiesen]** (Beweis steht vollständig in deiner Antwort), **[aus den Dateien]** (mit Stelle) oder **[vermutet]**.
- Erfinde keine Glieder. Wenn dir eine Definition oder ein Glied fehlt, sage, welches.
- Stößt du beim Lesen auf einen Fehler in den Dateien, nenne die Stelle. Das ist aber nicht die Aufgabe.
- Antworte auf Deutsch, in höchstens etwa 2.500 Wörtern.
