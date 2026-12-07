Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Fable: die nächste Koszul-Schicht in der Steigungsabrechnung

Modell: Claude Fable 5.2 in Claude Code, Aufwand hoch. Einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Keine Subagenten, keine Fremdmodelle. Rückfragen an Justus.

Ergebnisdatei `erkundung/steigung-150-31/quadratisch/fable-koszul-kette.md`, Pull Request an `main`. Titel ohne Ziffern, Zahlwörter und Urteil.

## Lage

**übernommen (Quelle)** — Die bekannten linearen Zeilen enden bei 591/122 über jedem Körper und bei 606/125 bei 2 ≠ 0 (Grenzanalyse `quadratisch/chatgpt-grenzanalyse-steigung.md` §2, Anhang A).

**übernommen (Quelle)** — Antigravity hat k₂ = 0 hergeleitet, ohne durch 2 zu teilen (`quadratisch/antigravity-empirie-rangschranke.md` §3.2). Die Wegekarte (`erkundung/chatgpt-wegekarte-steigung-fuenf.md` §1.4, §6.2) rechnet es nach. Mit den inneren Ketten J₀ = J, J₁ = H, J₂ = W, J₃ = I gilt

L = n + 5v − 3(s − i) − h₂,

eingesetzt in die quadratische Abrechnung:

25x + 2δ_T ≥ 6m + 9v + 5g + 48e + 17h* + 4ν + 6(s − i) + 2h₂.

Im homogenen LP bringt das allein nichts, weil i = s und h₂ = 0 zulässig bleiben. Die beiden Grenzprofile der Grenzanalyse haben n = s = 72.

## Ziel

1. **Prüfen:** Rechne die Wegekarten-Zeile oben selbst nach, aus LPQ, Q19, EE ≤ 2R und Q20. Gleiche sie mit dem Kettenverlust in R8 §B.6/B.7 ab.
2. **Neue Zeile:** Suche eine Ungleichung, die s − i oder h₂ (oder h₁, die Tiefe der Kette) nach unten beschränkt, durch Größen, die in den Grenzprofilen groß sind. Ansatzpunkte:
   - die nächste Kettenstufe J₃ = I mit h₃ und der kubischen Koszul-Abbildung;
   - Fables eigene Trägerbedingung (`quadratisch/fable-rangschranke.md` §2.5: J trägt keinen Vektor auf einer einzelnen Faser, die Kette bricht ab);
   - die Kopplung der Ketten mit den Ω-Fehlern und δ_T.
   Die Zeile muss für echte Verfahren gelten. Prüfe sie an den Verfahren aus Antigravitys Skripten (`antigravity-empirie-*.py`, `antigravity-kurzverfahren-*.py`; die Ketten dort haben n, s, i, h₁, h₂ > 0). Gilt sie nur für kurze Verfahren, sag das.
3. **LP:** Füge die Zeile dem LP der Grenzanalyse (Anhang A) hinzu und rechne exakt rational, mit primalem und dualem Zertifikat, über jedem Körper und bei 2 ≠ 0. Zuerst die beiden Grenzprofile, dann die volle Optimierung. Eine Zeile, die beide Grenzprofile mit i = s, h₂ = 0 zulässt, steigert nichts; dann ist das das Ergebnis.
4. **Bericht:** neue Steigung oder der Grund, warum keine entsteht, und die nächste fehlende Ungleichung.

Bei 2 = 0 ist δ_T nicht null (W2). Prüfe, ob die neue Kettenzeile δ_T teilweise bezahlen kann (Wegekarte §6.2 letzter Absatz).

## Lies

- `CLAUDE.md`, `versuche/` (alle Dateien)
- `erkundung/chatgpt-wegekarte-steigung-fuenf.md` §1.2, §1.4, §2.1, §6.2
- `erkundung/steigung-150-31/quadratisch/chatgpt-grenzanalyse-steigung.md` (ganz, mit Anhang A)
- `erkundung/steigung-150-31/quadratisch/antigravity-empirie-rangschranke.md` §3 und die Skripte `antigravity-empirie-*.py`
- `erkundung/steigung-150-31/quadratisch/antigravity-kurzverfahren-tlambda.md` §1, §5 und die beiden Skripte `antigravity-kurzverfahren-*.py`
- `erkundung/steigung-150-31/quadratisch/chatgpt-8-rangschranke.md` B.6, B.7
- `erkundung/steigung-150-31/quadratisch/fable-rangschranke.md` §2.5, §2.6
- bei Bedarf `erkundung/steigung-150-31/quadratisch/claudecode-606-char2.md` §0 bis §3

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `erkundung/lage-n2m.md`.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**; die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Am Anfang die erreichte Steigung je Charakteristik oder „keine Verbesserung“ mit Grund.
- Skripte mit Rohausgabe im Anhang. Höchstens drei Rechenblöcke zu je 30 Minuten. Gescheiterte Ansätze zusätzlich unter `versuche/` mit Grund.
