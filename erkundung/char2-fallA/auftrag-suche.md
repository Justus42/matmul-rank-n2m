Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code: Rechnersuche zu Fall A in Charakteristik 2

Modell: Opus, Aufwand hoch. Du bist eine einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Rückfragen gehen an Justus, nicht an den Orchestrator. Keine Subagenten, keine Fremdmodelle.

## Lies nur

- `CLAUDE.md`
- `erkundung/fable-char2/fable-char2-fallA-antwort.md`, vor allem §2 (N1)–(N6), §3 und §6 (A*)
- `erkundung/fable-char2/chatgpt-42-fallA-lesung.md` (Lesung von (N3), (N4), §3; Fehler 3 zur Operatorform beachten)
- `versuche/` (Liste der Dateinamen; nur öffnen, was zu Charakteristik 2 passt)

## Ziel

Suche nach Daten, die das System (A*) aus §6 über einem endlichen Körper GF(2^k) erfüllen: 34 Summanden in Y und 10 in Ω, mit Rang 44 der Vektoren w_t und Rang 17 der Bilder w̄_t. Eine Lösung wäre ein Verfahren der Länge 44 für ⟨3,2,9⟩ in Charakteristik 2. Keine Lösung zu finden beweist nichts; das ist bekannt und kein Fehlschlag.

## Schritte

1. **Kleinster sinnvoller Körper.** Prüfe Fables Aussage, dass (A*) über GF(2) und GF(4) leer ist, und begründe kurz, ab welchem k eine Suche überhaupt Lösungen haben kann.
2. **Prüfer zuerst.** Schreibe zwei unabhängige Prüfungen in exakter Arithmetik über GF(2^k): (a) die Rangbedingungen von (S) direkt aus den Daten von (A*); (b) die Brent-Gleichungen für ⟨3,2,9⟩ aus den 44 Produkten, die (N6) liefert. Beide müssen für jeden Kandidaten übereinstimmen.
3. **Positivkontrollen, bevor gesucht wird:**
   - Prüfer (b) akzeptiert ein bekanntes Verfahren der Länge 45 für ⟨3,2,9⟩ (Hopcroft–Kerr; bei Bedarf aus `verfahren/` oder selbst gebaut) und verwirft es nach Störung eines Eintrags.
   - Das Suchverfahren findet nachweislich Lösungen eines bewusst abgeschwächten Systems (zum Beispiel nur die Ω-Bedingungen mit voller Kubikenbedingung, oder Rang 17 der w̄_t bei weniger Y-Summanden). Wähle die Abschwächung selbst und begründe sie. Scheitert die Kontrolle, wird nicht weiter gesucht.
4. **Suche.** Methode nach deiner Wahl. Vorschlag: Ω-Daten (a_ω, b_ω) mit Kubikenrang 10 wählen, dann die Y-Daten so suchen, dass die w̄_t in 𝒦³ bleiben und der Gesamtrang wächst (gierig, mit Neustarts, oder über die Operatorform aus §3 als Heuristik). Die Operatorform ist nur Heuristik; maßgeblich sind die Ränge aus (S), siehe Fehler 3 in C42.

## Grenzen

- Höchstens drei Rechenblöcke zu je 30 Minuten, auf 4 Kernen.
- Abbruch: fehlgeschlagene Positivkontrolle; oder zwei Blöcke ohne Fortschritt beim besten erreichten Rang.
- Findest du einen Kandidaten: sofort stoppen, mit beiden Prüfern nachrechnen, die Daten als Datei ablegen. Keine Bewertung über „Kandidat, zwei Prüfer stimmen überein“ hinaus.

## Lieferung

- Bericht `erkundung/char2-fallA/suche-bericht.md` (Deutsch, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“, Absätze mit den Marken „hergeleitet (Prosa)“, „übernommen (Quelle)“ oder „offen“). Inhalt: kleinster Körper, Positivkontrollen mit Ergebnis, Methode, Laufzeit je Block, bester erreichter Rang (w_t und w̄_t), Kandidaten oder keine.
- Code unter `erkundung/char2-fallA/suche/` (Englisch).
- Ein Zweig, ein Pull Request an `main`. Titel gleich dem Commit-Betreff, ohne Ziffern, Zahlwörter und Urteil. Nicht ändern: `PROTOKOLL.md`, `CLAUDE.md`, `LOG.md`, `STATUS.md`, `lean/`, `ergebnisse/`, `lit/`.
