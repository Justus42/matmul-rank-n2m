Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `opus-gegenlesung-a9-kopplung-k.md` (PR #869)

Gegenlesung von `chatgpt-a9-kopplung-k.md` durch Opus in Claude Code zum Auftrag `auftrag-opus-gegenlesung-a9-kopplung-k.md`. Gelesen am PR-Kopf `209150b`: Tabelle, Bilanz, Anhänge.

## Nachrechnung

**gerechnet (Programm)** — Beide Skripte aus Anhang A wurden unverändert neu ausgeführt (`-I`):
- `kk1.py out_kk1.txt`: Ausgabe und Datei zeichengleich mit Anhang B.
- `kk7.py`: braucht `bmcheck.py` aus dem Anhang von `opus-gegenlesung-a9-bc1-drei-formen.md` im selben Ordner; der Bericht nennt das nicht. Damit ist die Ausgabe zeichengleich mit Anhang B.

## Ergebnis

**übernommen (Quelle)** — Alle fünf Kontrollpunkte tragen.
- **KK1:** Ergänzung nötig. Ist kein H aktiv oder bleibt nach der Kontraktion keiner übrig, braucht der Schluss die Unabhängigkeit der Λ-Paarzeilen (RS §1.1 bzw. RS6). Sind die Koeffizientennormalen abhängig, genügt die kubische Unisolvenz.
- **KK2:** Bezeichnungen kollidieren. u_L steht in KK für die Markierungsrichtungen, in RS für die Paarzeilen, und u ist zugleich ein Parameter.
- **KK3, KK8:** BM1 ist richtig benutzt. KK8 braucht je nur eine gemeinsame Kante an A und an B.
- **KK5:** Präzisierung nötig. Die B-Geraden in S_v legen nur die Richtung von k_B fest; das bleibt innerhalb des Vorbehalts aus GT.
- **KK7:** Die Fälle decken alle Belegungen nach BM2 und alle Signaturen in D₈. (3,6) hat stets ein volles Zentrum und fällt unter KK6. „Kein Doppel“ schließt ohne das allgemeine d = 0.
- **Rechnung:**
  - KK1 und der lokale Test von KK2 über GF(2^m) ohne Gegenbeispiel. Die Gegenprobe ohne Frobeniusquadrat zeigt, dass das Quadrat trägt.
  - Abdeckung von KK6/KK7 kombinatorisch: Jeder Zweig endet im Widerspruch, und jede der vier Regeln ist nötig. Die algebraischen Schritte sind als Regeln kodiert, nicht nachgerechnet.
- **Offenlegung:** Über die Leseliste hinaus hat Opus Kopf und Gesamturteil zweier früherer Dateien sowie SE §1.1–§1.5 gesehen; gesperrte Dateien nicht.

## Einordnung

**hergeleitet (Prosa)** —
- KK1–KK8 sind damit von zwei Familien gelesen. In den drei Formen entfallen beide eigenen Paare, bedingt auf BM, TK3, TK5′, RS und SE.
- Die Anmerkung zu (6,4,0) am Ende von KK1 hat Opus nicht geprüft.
- Die Abhängigkeit von `kk7.py` gehört in den nächsten Opus-Auftrag als Hinweis: Skripte, die Code aus früheren Anhängen laden, sagen das.

**offen** — Die Formkorrekturen (KK1-Ergänzung, Bezeichnungen, KK5) gehen nicht in den abgelegten ChatGPT-Text ein; sie stehen hier und in PR #869.
