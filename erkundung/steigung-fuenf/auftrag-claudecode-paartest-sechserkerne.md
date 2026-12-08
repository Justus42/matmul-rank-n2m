Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code: Schnitttest (P1) an den Sechserkernen

Modell: Claude Opus in Claude Code. Einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Keine Subagenten, keine Fremdmodelle. Höchstens ein Rechenblock von 30 Minuten. Rückfragen an Justus.

Ergebnis: Bericht `erkundung/steigung-fuenf/claudecode-paartest-sechserkerne.md` mit Skript daneben, Pull Request an `main`. Titel ohne Ziffern, Zahlwörter und Urteil.

## Zweck

Am Kern m = 24, ℓ = 25 hat der Schnitt der Paarsummen ∩_{Paare}(W_{y_i} + W_{y_k}) über F₄ und F₆₄ Dimension 8, je 2 pro Spaltengruppe (`claudecode-paartest-f4.md`). Nach Fables Lemma C und (P1), von ChatGPT gegengelesen, schließt das Rahmen mit lauter Rang-eins-B_s aus. Die Verteilung legt nahe, dass der Schnitt aus den Sechserkernen selbst kommt. Diese Rechnung prüft das und klärt, ob es an der Wahl des Sechserkerns liegt.

## Schritte

1. **Sechserkern Index 0 allein:** Schnitt der Paarsummen über alle Paare von P¹(F₄), P¹(F₁₆) und P¹(F₆₄). Vergleich mit dem Anteil 2 je Spaltengruppe am Kern 24.
2. **Alle dreißig Sechserkerne** in `erkundung/abflachung-bloecke/allgemein/w0_m6_f2.txt`: Schnittdimension über alle Paare von P¹(F₄) und P¹(F₁₆). Tabelle: Kernindex, dim W₀, Schnitt über F₄, Schnitt über F₁₆.
3. **Kontrollen:** HK4 und HK5 müssen über F₄ Schnitt 0 geben, wie in `claudecode-paartest-f4.md`.
4. **Nur falls ein Sechserkern Schnitt 0 hat:** Baue aus ihm den Kern m = 24, ℓ = 25 wie in `claudecode-kern-24.md` und rechne dort den Schnitt über F₄.

Kannst du einen Schritt nicht ausführen, sag genau, warum, und gehe zum nächsten. Benutze dein Skript `claudecode-paartest-f4.py` und die Funktionen aus `claudecode-kern-24-f4.md`; verändere sie nicht, sondern rufe sie auf.

## Lies

- `CLAUDE.md`
- `erkundung/steigung-fuenf/claudecode-paartest-f4.md` und `claudecode-paartest-f4.py`
- `erkundung/steigung-fuenf/claudecode-kern-24-f4.md` §1, §2 und die dort genannten Skripte
- `erkundung/abflachung-bloecke/allgemein/w0_m6_f2.txt`
- zur Einordnung: `erkundung/steigung-fuenf/chatgpt-gegenlesung-fable-paarzerlegung.md` §4

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, die Übergaben.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**. Die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Am Anfang ein Urteil in drei Sätzen.
- Skript mit SHA-256, Aufruf, Laufzeit und Rohausgabe.
- Aussagen nur für Rahmen mit lauter Rang-eins-B_s; nichts über Rang-zwei-B_s folgern.
