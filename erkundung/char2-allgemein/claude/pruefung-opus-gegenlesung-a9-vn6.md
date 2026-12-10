Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `opus-gegenlesung-a9-vn6.md` (PR #879)

Gegenlesung von `chatgpt-a9-vn6.md` durch Opus in Claude Code zum Auftrag `auftrag-opus-gegenlesung-a9-vn6.md`. Gelesen am PR-Kopf `bb0b7bd`: Tabelle, Kontrollpunkte, Anhänge.

## Nachrechnung

**gerechnet (Programm)** — `check_vn6.py 6` und `diag_vn6.py 7` aus Anhang B wurden unverändert neu ausgeführt (`-I`). `diag_vn6.py` ist zeichengleich mit Anhang C, `check_vn6.py` gleich bis auf die Laufzeitangaben.

## Ergebnis

**übernommen (Quelle)** —
1. **VQ1** stimmt, auch bei Fernschnitt; nachgerechnet über GF(2⁴), GF(2⁸), GF(2¹⁶). Die Blockpunkte müssen mit P₀ = 1 normiert sein.
2. **VQ2** stimmt. Die Gleichwertigkeit heißt genauer: j_* liegt in allen vier Räumen A_{n_H}U_H. Dass diese Räume gleich sind, folgt nicht.
3. **Vorfilter:**
   - Die Interpolation stimmt, der Dreifachpunkt ebenfalls. Schärfer: Höchstens vier Λ-Geraden markieren einen Punkt.
   - **Korrektur:** VQ2 schränkt die zehn Normalen im Normalfall nicht ein, sondern legt nur die Markierungen fest.
   - Es gibt keinen einfachen geometrischen Widerspruch; über GF(2⁵) und GF(2⁸) gibt es explizite Beispiele für den Vorfilter.
   - Nebenbefunde ohne Prosa-Herleitung: Eine vierte Λ-Gerade durch den Dreifachpunkt bekommt ihn aus VQ2 als Wurzel; T und N sind dort skalar.
4. **VQ3** ist ein richtiges notwendiges System; die Normierungen sind zulässig. Präzisierungen:
   - Die Rahmen sind Unbekannte.
   - Die Bedingung „[a_L] kein Y-Punkt“ muss aus dem Rahmen folgen oder entfallen.
   - RE1 ist nur gegen SD1 und RS7 abgeglichen.
5. **Machbarkeit:**
   - Der Vorfilter hat 47 Unbekannte und 28 Gleichungen, erwartete Lösungsdimension 19. Eine Suche dort lohnt nicht.
   - Einschränkend wirkt erst die Gleichheit der vier Räume A_{n_H}U_H, rund 60 weitere Bedingungen.
   - GF(2) und GF(4) scheiden aus, Elimination des Gesamtsystems außer Reichweite.
6. **Hinweis:** In allen 46 Beispielen schneiden sich je zwei der Räume A_{n_H}U_H nur in J, gebraucht wäre ein gemeinsamer dreidimensionaler Raum D⁺.

## Einordnung

**hergeleitet (Prosa)** —
- Der eigentliche Engpass im Fall D = ∅ ist damit benannt. Die Formeln VQ1 und VQ2 stimmen, legen aber nur die Markierungen fest. Die Kopplung sitzt in der Forderung, dass die vier Defektgeraden **denselben** Raum D⁺ = A_{n_H}U_H haben. Das ist genau die gemeinsame Bedingung der Leitlinie.
- Der Hinweis aus den Beispielen legt einen starken, einfachen Kandidaten nahe: Schon zwei leere Defektgeraden mit p_H = 6 und gemeinsamem J haben A_{n_H}U_H ∩ A_{n_H′}U_{H′} = J. Dann wäre D = ∅ sofort erledigt.
- **Vorsicht:** Zufallsbeispiele treffen eine Teilmenge positiver Kodimension fast nie. Dass in 46 Beispielen der Schnitt nur J war, zeigt nichts über die Ausnahmelagen. Der Rechenauftrag muss die Gleichheit deshalb gezielt erzwingen und die Kodimension messen, statt zu raten.

**offen** — Rechenauftrag an Claude Code `auftrag-claudecode-a9-vq-zwei-defekte.md`; je nach Befund ein Beweisauftrag an ChatGPT für den Kandidaten.
