Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Antigravity (Gemini 4 Helium, Reasoning high): Gegenlesung der straffen Seite des Sechzehner-Satzes

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält.

## Gegenstand

Fünf Berichte von Claude-Modellen (Fable und Opus) zeigen zusammen eine Aussage über F₂. Bei Ersparnis k = 1 und m ≤ 15 gilt: Jedes binäre Verfahren der Länge 5m − 1, dessen Produktspann eine straffe Basis hat, existiert nicht, soweit die Teilsätze tragen. Die Gegenlesung soll aus einer anderen Modellfamilie kommen.

Positivliste, nur diese Dateien und ihre Programmordner:
1. `erkundung/moonshots/claude/fable-sechzehner-satz.md`: Aussagen A bis E, Satz G, §§2–6.
2. `erkundung/moonshots/claude/opus-sechzehner-keimpaare.md`: Satz G bis m = 15.
3. `erkundung/moonshots/claude/opus-sechzehner-schlupf.md`: S1 bis S4, P1 bis P5.
4. `erkundung/moonshots/claude/opus-sechzehner-defekt.md`: die drei Profile mit b = 1, Lemma B.
5. `erkundung/moonshots/claude/opus-sechzehner-theta-karte.md`: nur T1 bis T3 (Rahmenidentität und Zuordnung der Klasse θ ≥ 1).

Die vier Profile mit b ≥ 2 bei m = 15 (`erkundung/char2-allgemein/chatgpt-sechzehner-defekt-m15.md`) liest jemand anderes.

## Teil 1: Urteil, zuerst und vollständig

Gib für jede Aussage S1 bis S4, P1 bis P5, Satz G (bis m = 15) und Lemma B ein Urteil: **trägt**, **trägt mit Korrektur** (welche) oder **trägt nicht** (wo genau). Prüfe vor allem:
- Hängen die Schlüsse lückenlos zusammen, in der Kette S4 → straffe Basis → (punktdirekt: Satz G; Defekt: P2/P3 → sieben Profile)?
- Ist die Induktionsvoraussetzung (IH_m) zulässig, also die kleinste Breite, in der gespart wird? Wird irgendwo doch R₂(m) = 5m für m ≥ 10 benutzt? Gibt es einen Zirkelschluss?
- Deckt die Profilliste aus P3 alle straffen Fälle mit Defekt ab?
- Ist die Aussage „straffe Basis desselben Spanns ⇒ ersetzbar“ (S3) für den Zweck des Satzes ausreichend? Ändert der Basiswechsel die Länge oder die Gültigkeit?
- Zu den Programmen: Lass mindestens die `run.sh` von 2 und 4 laufen und berichte den Rückgabecode.

## Teil 2: Was sich ergibt

Höchstens drei vermutete Punkte: übersehene Lücken, Vereinfachungen, nächste Fragen. Keine ausgeführten Beweise.

## Lieferung

Schreib deine Ergebnisdatei `erkundung/moonshots/antigravity-gegenlesung-straff.md` selbst ins Repo, auf einen eigenen Zweig von `main`, und öffne einen Pull Request an `main`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“ Der Titel beginnt mit `antigravity-gegenlesung-straff` und nennt keine Ziffern, Zahlwörter oder Urteile. Ändere keine anderen Dateien. Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
