Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `opus-gegenlesung-a9-bc1-drei-formen.md` (PR #866)

Opus in Claude Code hat `chatgpt-a9-bc1-drei-formen.md` gegengelesen (Auftrag `auftrag-opus-gegenlesung-a9-bc1-drei-formen.md`). Diese Notiz liest den PR-Kopf `1c80cef`: Bericht und Bilanz ganz, Anhänge beim Nachrechnen.

## Nachrechnung

**gerechnet (Programm)** — Die drei Skripte aus Anhang A wurden unverändert neu ausgeführt (`bmcheck.py`, `sweep_us.py`, `strict.py`, jeweils mit `-I`). Alle drei Ausgaben sind zeichengleich mit Anhang B.

## Ergebnis

**übernommen (Quelle)** —
- **BM1** trägt. TK5′(2) genügt, TK5′(3) wird nicht gebraucht.
- **BM2** trägt. (3,3) und (3,4) fallen zu Recht weg, je Form bleibt genau D₈.
- **BM3** trägt.
- **Lokale Zeugen:** Jeder Zeuge erfüllt TC1, TK3, TK5′, TC4 mit Lagefilter, BC1 und die Ranggrenze 3, in jeder Form, für die er angegeben ist.
- **Zwei Formkorrekturen:**
  - BM §1.2: Ein skalares C oder D mit r = {u,s} ist ausgeschlossen, durch BM2 zusammen mit dem Einzelpunkt von AB. Der Text liest sich, als bliebe der Fall offen.
  - BM3: Es muss heißen „statt β als Komplement“.
- **Hinweise:**
  - (3,6) ist die einzige Signatur in D₈, die eine einzelne Ausnahme an ihrem eigenen Punkt P_σ′ braucht, deren Außenpaar σ′ enthält. Ein Satz, der das verbietet, würde (3,6) in allen drei Formen streichen.
  - In der früheren Gegenlesung `opus-gegenlesung-a9-teilkollisionen.md` §5 fehlt beim Lagefilter der Fall (a,b,c,f) = (3,1,0,0). Das Ergebnis ändert sich nicht.
- **Rechnung:** Die symbolische Aufzählung umfasst 6496 Verteilungen, dazu kommt eine Rangsuche über GF(2⁸). Für die Zeugen ist sie ein Nachweis, für die Ausschlüsse nur eine Kandidatensuche.

## Einordnung

**hergeleitet (Prosa)** —
- BM1–BM3 sind damit von zwei Familien gelesen. Der Rest in den drei Formen steht so, wie `chatgpt-a9-kopplung-k.md` ihn voraussetzt. Die Eingangsbedingung von KK ist erfüllt.
- (3,6) ist der engste Prüfstein für KK7.
- **Offenlegung von Opus:** Gelesen wurde nur die Leseliste des Auftrags. `PROTOKOLL.md`, `STATUS.md` und `LOG.md` hat Opus nicht gelesen, obwohl Regel 1 von `CLAUDE.md` das verlangt. Justus entscheidet, ob Gegenlesungen außerhalb der Stufen davon ausgenommen sind; dann sollte das in den Aufträgen stehen.

**offen** — Die Formkorrekturen gehen nicht in den abgelegten ChatGPT-Text ein. Sie stehen nur hier und in PR #866. Die allgemeine Inzidenzregel aus der Gegenlesung zu K₄−e mit Blatt an C ist weiter nicht von einer zweiten Familie gelesen.
