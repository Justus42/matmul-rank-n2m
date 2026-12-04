Außerhalb der Stufen, ungeprüft, kein Status.

# Lesung zu chatgpt-31 (m = 11, Tupel (3,0,0,0,3,3,0), t = 8, ε_C = 0)

Gegenstand: `erkundung/steigung-150-31/quadratisch/chatgpt-31-m11-nullueberschuss.md` (ChatGPT, GPT 6.2 Sol, Prompt vom Chat), unverändert abgelegt, wie von Justus übergeben. Gelesen am 04.12.2026 vom Chat außerhalb der Stufen. Das ist keine Prüfung nach Abschnitt 5.

**Ergebnis der Lesung:** In den nachgerechneten Teilen kein Fehler. Laut Text ist der Spezialfall aus C30 §2.4 ausgeschlossen (14 Gruppen mit k_θ = 1, 21 Fasern mit d_P = 1). Das neue Werkzeug ist die Kompression nach Steigungskomponenten zusammen mit der allgemeinen Schranke 150m′ ≤ 31r′ (Übergabe §7, S2). Der allgemeine Nullüberschusszweig bleibt offen. Die Abbruchregel des Auftrags ist eingehalten.

## Nachgerechnet

- **(31.5):** Es gibt 14 Vektoren in I mit dim I = 11, also dim 𝒟 ≥ 3. Jede abhängige Komponente hat mindestens vier Knoten, denn bei zwei Knoten wären die beiden Linien gleich, und das verbietet (30.20). Damit gibt es höchstens drei solche Komponenten. Bei Knotenzahl gerade und Summe 14 bleiben genau (4,4,6) und (4,4,4,2).
- **(31.6):** Bei u > 0 gilt i ≥ 6u. Die Ungleichung ist für jede Teilmenge erfüllt. Der Text sagt zu Recht, dass (30.19) allein nichts ausschließt.
- **Tabelle in §1.4:** ⌈150·3/31⌉ = 15, ⌈150·5/31⌉ = 25, ⌈150·2/31⌉ = 10. Daraus folgt ein Ω-Bedarf von mindestens 13 > 12 in beiden Verteilungen.
- **(31.14):** dim 𝒜_C = (3/2)(2m_C − K_C) aus (31.13). Dann ist r_C = 3K_C + dim 𝒜_C = 3m_C + (3/2)K_C. Kontrolle: 15, 24, 9 für (4,3), (6,5), (2,2); 54 = ⌈1650/31⌉ für die ungeteilte Komponente.
- **S2 als Baustein:** 150/31 ≈ 4,839 < 606/125 = 4,848. Die Schranke ist also schwächer als die Lean-Datei der Erkundung zur Steigung (README, ohne Status). Wegen der Aufrundung gibt sie bei m′ = 2, 3, 5, 11 dieselben Werte.
- **(31.15)–(31.17) mit exakter Bruchrechnung im Chat:**
  - det E = 5 und det[D_A G, G] = 5.
  - E·(5E⁻¹) = 5·Id.
  - rk M = 4.
  - M·X_coeff = 0, und rk X_coeff = 2.
  - Beide Kernvektoren aus (31.17) stimmen.

## Nur gelesen

- (31.1)–(31.2), der Aufspannschluss für I* und (31.4).
- Die Zulässigkeit der Kompression (§1.3): Die Restriktion auf I_C ⊕ I_C gibt ein Verfahren für ⟨3,2,m_C⟩. Die Y-Terme außerhalb der Komponente verschwinden, und die Ω-Terme werden über eine Koordinatenauswahl rekonstruiert. Der Schluss ist sauber formuliert, im Einzelnen nicht nachgerechnet.
- (31.8)–(31.13), insbesondere die Bijektivität von ℬ und die Kopplung (31.12) über die volle Paarabbildung.

## Anmerkung des Chats: Was die Kompression im allgemeinen Fall noch zulässt

Eine kleine Aufzählung im Chat (Standardbibliothek, exakte Brüche) prüft nur Zahlen, ohne Struktur. Gesucht sind Zerlegungen ΣK_C = 14 mit K_C gerade, m_C ≤ K_C ≤ 2m_C, 7 ≤ Σm_C ≤ 11 und 3m_C + (3/2)K_C ≥ ⌈150m_C/31⌉. Das lässt sehr viele Zerlegungen zu. Bei Σm = 11 und zwei Komponenten fällt nur die Teilung 5 + 6, denn 25 + 30 = 55 > 54. Die Kompression allein schließt den allgemeinen Fall also nicht. Das deckt sich mit §2.5.

Ein billiger nächster Filter wäre, (30.19)/(30.20) je Komponente anzuwenden. Ein Beispiel: Eine Komponente mit (m, K) = (1, 2) bestünde aus zwei Gruppen mit derselben Eingabelinie, und das verbietet (30.20). Ob danach nur die ungeteilte Komponente (K = 14) übrig bleibt, ist offen. Für die ungeteilte Komponente gibt die Kompression nichts, weil sie das ganze Verfahren ist.

## Formales

Die Datei beginnt mit der Statuszeile. Jeder Absatz trägt eine Marke. „bewiesen“ und „gelöst“ kommen nicht vor. Der Lesestand nennt den Main-SHA.
