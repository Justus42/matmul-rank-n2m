Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code: der erste offene Pakettyp der Lokalisierung (LR)

Modell: Claude Opus in Claude Code. Einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Keine Subagenten, keine Fremdmodelle. Höchstens ein Rechenblock von 30 Minuten. Rückfragen an Justus.

Ergebnis: Bericht `erkundung/steigung-fuenf/claudecode-lr-fuenf-zwei.md` mit Skript daneben, Pull Request an `main`. Titel ohne Ziffern, Zahlwörter und Urteil.

## Zweck

(LR) ist die Lokalisierung eines Konik-Rahmens auf Blocksummen (`chatgpt-rahmen-lokalisierung.md`, `chatgpt-lr-ueberlappend.md`). Erledigt sind alle Pakete mit höchstens vier Termen und einige Fälle mit zwei Relationen. Der erste offene Typ ist **LR(5,2)**: fünf Terme, α-Spann drei, zwei Relationen, beide Kreuzabbildungen vom Rang zwei, feste Richtungen in derselben Gruppe. Dort bleibt ein Projektor E₁ vom Rang drei mit Faktoren b_{s1} = f(a_s), c_{s1} = g(a_s), und fehlend ist eine reine Faktorisierung von E₁ mit drei Termen (`chatgpt-lr-ueberlappend.md` §2 bis §3; Lesenotiz `pruefung-chatgpt-lr-ueberlappend.md` Punkt 4). Die Relationsgeometrie allein verbietet den Typ nicht (Lagrange-Beispiel); ein Rahmenzeuge ist das aber nicht.

## Schritte

1. **Fassen.** Schreibe den Typ LR(5,2) als endliches System: Unbekannte, Gleichungen (Kerngleichungen, Rahmenbedingung, Paketbedingungen), und die Zielaussage „E₁ hat eine reine Faktorisierung mit drei Termen“. Nenne, welche Bedingungen aus dem Rahmen kommen und welche nur aus der Relationsgeometrie.
2. **Suchen.** Erschöpfend über GF(2) und GF(3), stichprobenhaft über GF(4) und GF(5): Instanzen des Typs, die alle Bedingungen erfüllen. Für jede Instanz: Hat E₁ eine reine Faktorisierung mit drei Termen? Melde Anzahlen und ein Gegenbeispiel, falls eines auftritt.
3. **Lagrange-Beispiel.** Baue das Beispiel aus `chatgpt-lr-ueberlappend.md` nach und prüfe, welche Rahmenbedingung es verletzt (oder dass es alle erfüllt).
4. **Verbindung zur Paarzerlegung.** Kann der Typ bei Δ_B = 0 (lauter Rang-eins-B_s, Fables Paarzerlegung, `claude/fable-biorthogonalitaet.md`) überhaupt auftreten? Prüfe das an den Instanzen aus Schritt 2 und an den Paketen der vorhandenen Verfahren mit Δ_A = 0 (Daten über `claudecode-hk-inzidenzen.py`).

Abbruchregel: Ist das System im Zeitrahmen nicht vollständig fassbar, liefere die Liste der Unbekannten und Gleichungen und die Stelle, an der es hakt; Schritte 3 und 4 dann, soweit möglich.

## Lies

- `erkundung/steigung-fuenf/chatgpt-lr-ueberlappend.md` (ganz)
- `erkundung/steigung-fuenf/chatgpt-rahmen-lokalisierung.md` (Definitionen, Paketbegriff)
- `erkundung/steigung-fuenf/begleitdatei-konik-rahmen.md` §2, §3, §5
- `erkundung/steigung-fuenf/claude/fable-biorthogonalitaet.md` §1 bis §4
- Werkzeuge: `erkundung/steigung-fuenf/claudecode-hk-inzidenzen.py`, `claudecode-kern-24_lib.py`

## Form

Deutsch. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle: eigene Rechnung)** oder **offen**. Tabelle der Unbekannten und Gleichungen, Ergebnis je Körper, Rohausgabe im Anhang, Aufruf und Laufzeit angeben.
