Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Antigravity (Gemini 4 Helium, Reasoning high): Gegenlesung Dot, C₁₂-Restfälle

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Auftragsnummer `antigravity-gegenlesung-c12-restfaelle`. Lies `CLAUDE.md` (Regeln 3, 5, 6, 9, 11, 15). Jeder Rechenblock dauert höchstens 30 Minuten.

## Gegenstand

Dots Bericht `erkundung/a10-a12/chatgpt-c12-restfaelle.md` mit Prüfer unter `chatgpt-c12-restfaelle/`. Er behauptet über die Restliste von C₁₂ (Tabelle in `opus-moonshot-c12.md`):
- Nr. 5 und Nr. 6 mit annullierbarem U fallen ohne Binaritätsannahme (§4.1, §4.2), auf anderem Weg als `chatgpt-c12-singulaere-projektion.md` §3, in dem du zwei Lücken gefunden hast;
- Nr. 7: Rang 2 fällt (§2, Prüfer mit 609 Normalensätzen; Fano-Kubikfilter), Rang-eins-Fehler fallen (§4.3); Rang 3 bleibt;
- Nr. 8: D binär, Dg = U_F, f = D′g, g binär (§3); kein Ausschluss;
- Nr. 1, 2: Struktur der Y-Atome (§1); kein Ausschluss.

Der Begleitchat hat `pruefer.py` nachgelaufen, die Ausgabe ist gleich.

## Teil 1: Urteil (zuerst und vollständig)

Für jede Behauptung: trägt, trägt mit Präzisierung, oder Lücke (genaue Stelle, wenn möglich Gegenbeispiel). Vorrang haben die Ausschlüsse: §4.1, §4.2, §2 (Rang 2 samt Prüfer) und §4.3. Prüfe die übernommenen Eingänge aus §0 an der Quelle, besonders die Budgets Σ dim D_P und die Rolle von K35a. Für §1 und §3 genügt ein kürzeres Urteil. Benenne, wo F₂ gebraucht wird.

## Teil 2: Was sich ergibt

Höchstens drei vermutete Punkte: neue Ideen, übersehene Werkzeuge, nächste Fragen, etwa für Nr. 7 Rang 3 oder Nr. 8. Keine ausgeführten Beweise.

## Lieferung

Ein Bericht `erkundung/a10-a12/antigravity-gegenlesung-c12-restfaelle.md`. Kennzeichne jede Aussage als hergeleitet, nachgerechnet oder übernommen. Schreibe die Datei selbst ins Repo: eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer, ohne Ziffern und Zahlwörter.
