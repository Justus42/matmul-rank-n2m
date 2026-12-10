Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code: Gruppen nach dem A-Faktor und ihre kleinste Inzidenzsumme

Modell: Claude Opus in Claude Code. Einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Keine Subagenten, keine Fremdmodelle. Höchstens ein Rechenblock von 30 Minuten. Rückfragen an Justus.

Ergebnis: Bericht `erkundung/steigung-fuenf/claudecode-gruppenkosten.md` mit Skript daneben, Pull Request an `main`. Titel ohne Ziffern, Zahlwörter und Urteil.

## Zweck

Bei Δ_A = 0 gilt Σ_s |I_M(s)| ≥ 6ℓ für jede Darstellung (lokale Identität (L_u), `chatgpt-inzidenzlemma.md` §1.2). Eine obere Schranke scheitert termweise, weil ein Basiswechsel zweier Terme mit gleichem A-Faktor |I_M| beliebig vergrößern kann (`chatgpt-inzidenzlemma.md` §1.4). Gesucht ist daher die kleinste Inzidenzsumme über alle Darstellungen. Ein solcher Basiswechsel mischt nur Terme mit gleichem A-Faktor; die Frage zerfällt in Gruppen. K₀ hieße: Die kleinste Inzidenzsumme ist höchstens (3/2)·(Zahl der Rang-eins-Terme). Diese Rechnung liefert die Daten.

## Schritte

1. **Gruppen.** An allen 24 Verfahren mit Δ_A = 0 aus `erkundung/claudecode-traeger-deltaA0.py` (exakt über ℚ) die Rang-eins-Terme nach ihrem A-Faktor bis auf Skalar gruppieren. Melde die Verteilung der Gruppengrößen je Verfahren und den Zusammenhang mit den (V2)-Paaren.
2. **Kleinste Kosten je Gruppe.** Für eine Gruppe G mit gemeinsamem A ist M_{s,u} = B_u C_s A_u linear in C_s. Jedes u bestimmt den Unterraum K_u = {c im Spann der C_s, s ∈ G : B_u c A_u = 0}. Die Kosten eines Vektors c sind |{u : c ∉ K_u}|; die Kosten einer Basis sind die Summe. Bestimme die kleinsten Kosten einer Basis des Spanns, exakt (bei |G| = 2 über die Lage der K_u auf P¹, allgemein durch Aufzählung über einem genügend großen Körper oder symbolisch). Vergleiche mit der Inzidenzsumme der vorhandenen Darstellung. Prüfe, ob die Basis dabei auch die Brent-Gleichungen mit Rang-eins-B erhält (der inverse Wechsel auf der B-Seite).
3. **Summen.** Je Verfahren: Σ der kleinsten Gruppenkosten, geteilt durch die Zahl der Rang-eins-Terme. Vergleiche mit 3/2 und mit der unteren Schranke 6ℓ.
4. **Gegenproben.**
   - ChatGPTs Beispiel (zwei HK3-Kopien mit gemischtem Paar, `chatgpt-inzidenzlemma.md` §1.4) bauen: Die kleinsten Kosten müssen den alten Wert zurückgeben.
   - Die drei b₂-Varianten aus `claudecode-hk-inzidenzen.md` (s422e, HK7, HK8).
   - Die fünf Verfahren mit Δ_A > 0 nur als Vergleich (dort gilt (L_u) nicht).
5. **Nur wenn Zeit bleibt:** Terme mit gleichem B-Faktor oder gleichem C-Faktor, deren A-Faktoren sich zu Rang eins kombinieren lassen (gemeinsames x oder gemeinsames y): Gibt es solche Gruppen, und senken sie die Kosten weiter?

Abbruchregel: Schritte 1 bis 4 vollständig; Schritt 5 nur im Zeitrahmen.

## Lies

- `erkundung/steigung-fuenf/chatgpt-inzidenzlemma.md` (§1.2, §1.4, §1.5)
- `erkundung/steigung-fuenf/claudecode-hk-inzidenzen.md` und `.py` (Bauweise, Daten, b₂-Varianten)
- `erkundung/claudecode-traeger-deltaA0.md` und `.py`
- `erkundung/steigung-fuenf/claude/fable-gemeinsame-groesse.md` §1, §5

## Form

Deutsch. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle: eigene Rechnung)** oder **offen**. Tabelle je Verfahren: m, ℓ, r, Zahl der Rang-eins-Terme, Gruppengrößen, vorhandene und kleinste Inzidenzsumme, Mittelwert. Kurzer Abschnitt „Beobachtete Muster“ mit höchstens fünf Punkten, Rohausgabe im Anhang, Aufruf und Laufzeit angeben.
