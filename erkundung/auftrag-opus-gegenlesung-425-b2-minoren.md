Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus): Gegenlesung von Dots Minorenargument für Satz B2 (⟨4,2,5⟩)

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Du bist Leser, nicht Autor. Lies `CLAUDE.md` (Regeln 3, 5, 6, 11, 15), dann `erkundung/dot-vorschlag-425-b2.md` und `erkundung/chatgpt-425-geschlossene-beweisfassung.md` §§2, 4 und 7.2 (B1 bis B3); weitere Stellen nach Bedarf, im Bericht nennen.

**Ziel:** Ersetzt Dots Argument den Teil von B2, der Transversalität und Tangentialräume über dem algebraischen Abschluss benutzt, durch ein rein polynomiales Argument, das in jeder Charakteristik trägt?

Schreibe das Argument zuerst so genau aus, dass es geprüft werden kann: Welche Matrix, welche 30er-Minoren, welche feste Zweiebene, welche 29 Pivots. Prüfe dann besonders Dots zwei Übergänge:

1. Erzeugt der Zeilenwechsel auf jedem Koordinatenchart dasselbe Minorenideal?
2. Bleibt der homogene ggT der Minoren bei der Substitution einer generischen Geraden bis auf Einheiten erhalten, sodass sein Grad dort abgelesen werden kann?

Dazu: Folgt aus „ggT linear“ wirklich die Ebene Π aus B2 samt der Aussage, dass der Transporter auf Π generisch genau zweidimensional ist, wie B3 sie braucht? Eine kleine Rechnung zur Kontrolle ist erlaubt (höchstens ein Rechenblock, 30 Minuten).

**Abbruchregel:** Beim ersten Fehler, der das Argument kippt, aufhören und ihn genau beschreiben. Kein Lean.

**Form:** `erkundung/opus-gegenlesung-425-b2-minoren.md`, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Urteil zuerst: „trägt“, „trägt mit Reparatur“ (Reparatur ausschreiben) oder „Lücke“ (Stelle nennen). Trägt es: am Ende eine Lemma-Liste, aus der ein Lean-Auftrag für B2 geschrieben werden kann. Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil. Keine Änderung an anderen Dateien.
