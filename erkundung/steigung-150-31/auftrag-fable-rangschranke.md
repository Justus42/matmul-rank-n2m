Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Fable: die projizierte Rangschranke (9)

Modell: Claude Fable 5.2 in Claude Code, Aufwand hoch. Einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Keine Subagenten, keine Fremdmodelle. Rückfragen an Justus.

Ergebnisdatei `erkundung/steigung-150-31/quadratisch/fable-rangschranke.md`, Pull Request an `main`. Titel ohne Ziffern, Zahlwörter und Urteil.

## Lage

**übernommen (Quelle)** — Die Grenzanalyse (`quadratisch/chatgpt-grenzanalyse-steigung.md`) zeigt: Die bekannten linearen Zeilen enden bei 591/122 über jedem Körper und bei 606/125 für 2 ≠ 0. Der nächste Hebel ist die projizierte Rangschranke (9), §5.1 dort:

  4t_λ ≤ 4d_Y + d + 3g, gleichwertig 4D_verl ≥ 3d_Ω + g − 5d_Y mit D_verl = d_Ω + g − t_λ.

Was (9) zusammen mit den übrigen Zeilen ergäbe:
- **2 ≠ 0:** 39/8 = 4,875.
- **Über jedem Körper:** nur 165/34.
- **Charakteristik 2:** 39/8 erst mit zwei weiteren Bausteinen:
  - einer Diagonalkernkappe (δ_T = 0, oder wenigstens proportional zu N verkleinert);
  - der Fehlerkopplung σ ≤ ε − ν, die bisher nur bei 2 ≠ 0 vorliegt.

Antigravity hat Teilfälle von (9) erreicht (`quadratisch/antigravity-rangschranke.md`): d_Ω = 0; bei d_Ω = 1 die Aussage t_λ ≤ v + h*; einen Subkegel. Das aktive Beispiel dort (m = 15) zeigt, dass t_λ nicht immer null ist. Ein bloßer Nullsatz reicht also nicht.

## Ziel

Gesucht ist ein **relativer** Rangverlust: Im reinen d-Stratum (g = d_Y = 0) muss t_λ ≤ d_Ω/4 gelten, und zwar für wachsendes d_Ω. Ein endlicher Katalog von Kleinprofilen schafft das nicht (Grenzanalyse §5.1).

## Aufgaben

1. **Teil A, 2 ≠ 0:** Leite (9) her. Falls das nicht vollständig gelingt, leite eine schwächere lineare Form her, die noch über 606/125 führt, etwa (9′) aus der Grenzanalyse §1.6. Prüfe jede Form mit dem LP aus Anhang A der Grenzanalyse: Welche Steigung ergibt sie?

   Ansatzpunkte nach der Grenzanalyse §5.1:
   - die Stabilisatorblock-Abrechnung FP3 mit der Schranke über κ_p verzahnen, bei Blöcken mit höherem Defekt;
   - Rangkontrolle im Grad-0-Fall;
   - Zulässigkeit eines neuen Normierungsrahmens im Grad-1-Fall. Eine Normierung, die nur auf Ω günstig ist, darf auf Y die SC-Voraussetzungen nicht verletzen.
   - Ein erster Test ist d = d_Ω = 1, g = d_Y = 0 ⇒ t_λ = 0.
2. **Teil B, Charakteristik 2:** nur bewerten, kein Beweis verlangt.
   - Gilt (9) selbst ohne 2 ≠ 0, oder an welcher Stelle wird 2 ≠ 0 gebraucht?
   - Wie realistisch sind die beiden Zusatzbausteine? Gemeint sind die Diagonalkernkappe, mit dem Zwischenziel δ_T ≤ N, das allein schon 63/13 gibt, und die Fehlerkopplung σ ≤ ε − ν.
   - Welcher Ansatz wäre der beste? Die Grenzanalyse §5.2 nennt Hasse-Ableitungen und den Zeugen vom Grad 2.
3. **Gegenprobe am Beispiel:** Prüfe jede hergeleitete Zeile am aktiven Beispiel von Antigravity (m = 15) und am HK-Profil aus der Grenzanalyse §3.1. Skript mit Rohausgabe.

## Lies

- `CLAUDE.md`, `versuche/` (gescheiterte Ansätze; nicht wiederholen)
- `erkundung/steigung-150-31/quadratisch/chatgpt-grenzanalyse-steigung.md` (ganz, mit Anhang A)
- `erkundung/steigung-150-31/quadratisch/chatgpt-8-rangschranke.md`
- `erkundung/steigung-150-31/quadratisch/antigravity-rangschranke.md`
- `erkundung/steigung-150-31/quadratisch/claudecode-606-char2.md` §0 bis §3
- `erkundung/steigung-150-31/quadratisch/chatgpt-gegenlesung-r43.md` §0, §5
- Bei Bedarf `erkundung/steigung-bauplan/bauplan.md` §3 bis §7

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `erkundung/lage-n2m.md`.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**; die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Urteil zu Teil A: erreicht, teilweise erreicht (mit erreichter Steigung) oder nicht erreicht.
- Skripte mit Rohausgabe im Anhang. Höchstens drei Rechenblöcke zu je 30 Minuten. Gescheiterte Ansätze zusätzlich unter `versuche/` mit Grund.
