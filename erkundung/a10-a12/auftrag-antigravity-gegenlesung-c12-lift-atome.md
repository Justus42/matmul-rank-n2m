Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Antigravity (Gemini 4 Helium, Reasoning high): Gegenlesung Dot, C₁₂ gemeinsamer Lift und Atomreste

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Auftragsnummer `antigravity-gegenlesung-c12-lift-atome`. Lies `CLAUDE.md` (Regeln 3, 5, 6, 9, 11, 15). Jeder Rechenblock dauert höchstens 30 Minuten.

## Gegenstand

Zwei Berichte von Dot, beide ohne Gegenlesung, beide aufbauend auf `chatgpt-c12-restfaelle.md` (von dir gegengelesen, `antigravity-gegenlesung-c12-restfaelle.md`):

1. `erkundung/a10-a12/chatgpt-c12-gemeinsamer-lift.md` mit Prüfer `chatgpt-c12-gemeinsamer-lift/`: Nr. 2, Einzelatom, Grad eins fällt (gemeinsamer Lift beider Fehler, Projektion auf ⟨160, 1⟩, 27 Seeds).
2. `erkundung/a10-a12/chatgpt-c12-atomreste.md` mit Prüfern `chatgpt-c12-atomreste/`: Nr. 1 mit zwei Einzelatomen vom Grad eins fällt (Labelräume G_σ, Momentengerade gegen dim ker M = 3), Nr. 1 mit gleicher Nullfarbe in allen Graden, Nr. 2 Dreieratom Grad eins (126 Seeds), Grad zwei lokal.

Der Begleitchat hat alle Prüfer nachgelaufen, den Lift `tl_fast` über alle sechs Shards neu (126/126 Seeds, Höchstrang 10). Hinweis: Die mitgelieferten Dateien unter `chatgpt-c12-atomreste/shards/` stammen aus einer anderen Programmfassung; maßgeblich ist der Code. Der Atomreste-Bericht verweist in §1 auf eine nicht vorhandene Datei `chatgpt-c12-l0-reste.md`; kläre, welche Aussage dort gemeint ist und ob sie im Repo steht.

## Teil 1: Urteil (zuerst und vollständig)

Für jede Ausschlussbehauptung: trägt, trägt mit Präzisierung, oder Lücke (genaue Stelle, wenn möglich Gegenbeispiel). Vorrang: die Reduktion auf den gemeinsamen Lift (Lift-Bericht §§1, 3), die Labelräume G_σ und der Momentenwiderspruch (Atomreste §1), die Senkung auf Grad eins bei gleicher Nullfarbe, die Dreier-Normalform (Atomreste §2). Prüfe, ob die Programme genau das testen, was die Prosa verlangt (Symmetrienormierung, Vollständigkeit der Seeds, Abbruchkappen nur als notwendige Bedingungen). Benenne, wo F₂ gebraucht wird.

## Teil 2: Was sich ergibt

Höchstens drei vermutete Punkte. Keine ausgeführten Beweise.

## Lieferung

Ein Bericht `erkundung/a10-a12/antigravity-gegenlesung-c12-lift-atome.md`. Kennzeichne jede Aussage als hergeleitet, nachgerechnet oder übernommen. Schreibe die Datei selbst ins Repo: eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer, ohne Ziffern und Zahlwörter.
