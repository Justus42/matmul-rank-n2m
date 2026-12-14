Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz des Begleitchats: Opus-Gegenlesungen zu den quadratischen Formaten (14.12.2026)

Zu den Berichten in PR #1116 (Fall n = 5) und PR #1117 (Nachtrag, allgemeines n) unter `erkundung/n2n/claude/`. Eine Claude-Code-Sitzung (Opus, high) mit Leseregel wie für Prüfer; Aufträge aus dem Begleitchat.

## Was die Berichte melden

übernommen (Claude Code, ungeprüft).

- ⟨5,2,5⟩ ≥ 38: alle Abschnitte tragen. Zu knapp begründet ist nur (SN-R); in der allgemeinen Fassung wird (SN-R) nicht gebraucht. Yangs gedruckter Sternraum in Lemma 13 ist leer, die erste Komponente seiner Formel für H(c) falsch; der Vorschlag benutzt eine richtige Fassung.
- Allgemeines n ≥ 5: keine Lücke in den fünf Unterschieden zum Fall n = 5. n ≥ 5 geht nur über n − 5 ≥ 0 in (5) ein, n = m nur in (7).
- Rechenprobe: eigene Verfahren mit (3n² + n)/2 Produkten für n = 5 und 6, exakt verifiziert über mehreren Körpern einschließlich Charakteristik 2 und 3. Alle Ungleichungen halten. An der Hopcroft–Kerr-Zahl tritt die Symmetrie (S) auf, die Quadrikenabbildung hat dort vollen Rang (15 bzw. 21); die Zählung ist genau dort scharf. Den Fall δ > 0 hat die Sitzung synthetisch getestet.
- Abhängigkeit laut Bericht: Yangs Lemma 6, Korollar 7 und Lemma 10.

## Abgleich mit dem Bestand

hergeleitet (Prosa, aus Dateien auf `main`).

- Yangs Satz 2 liegt bereits unbedingt in Lean: `yang_theorem_two` (`lean/YangBounds/Statements.lean`), bewiesen über `YangN4Haupt` und `lemma13` (`YangN4Lemma13.lean`). Die Abhängigkeit von Yangs Lemma 6 und 10 ist damit durch Lean gedeckt, nicht nur durch den Druck.
- Die Sternverfeinerung mit δ ist nicht neu im Projekt. `lean/YangBounds/Lemma13Prime.lean` (S2-14, nach der Prosa S2-05) beweist für e + 2 Abbildungen (e+2)·ρ + 2·s + e·l ≤ 2·h, mit s = dim Σ F_i(ker G). Mit e + 2 = n − 1 ist das genau (4) des allgemeinen Vorschlags, s ist δ. Dort steht auch `exists_common_kernel_of_sDim_eq_zero`. Neu ist die Anwendung auf n ≥ 5, wo der l-Koeffizient nicht negativ ist.
- Der Quadrikenschluss liegt für n = 4 als `satzC_kern` (`SatzC444Kern.lean`, mit E und μ) und `satzC_generisch` vor. Für n ≥ 5 ist er nach dem Bericht eine Verallgemeinerung mit n(n+1)/2 > 3n − 3.

## Einschätzung

hergeleitet (Prosa). Zwei Prosa-Gegenlesungen ohne Fehlerfund, Rechenproben bis n = 6, und die tragenden Bausteine liegen schon in Lean. Ein Lean-Erkundungspaket ist der nächste sinnvolle Prüfschritt und strenger als eine weitere Prosalesung.

## Nächste Schritte

offen.

1. Lean-Erkundungspaket für R_K(⟨n,2,n⟩) ≥ n² + 3n − 2, n ≥ 5, auf Grundlage von `yang_theorem_two`, `lemma13Prime` und `satzC_kern`.
2. Literaturwache zu ⟨n,2,n⟩ und zu Arbeiten, die Yang zitieren.
3. Herkunft im späteren Eintrag: Sternverfeinerung aus S2-05/S2-14, Anwendung auf n ≥ 5 von ChatGPT, Gegenlesung Opus.
