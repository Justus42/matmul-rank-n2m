Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): R_F₂(⟨3,2,19⟩) ≥ 94 in Lean

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15) und `versuche/`, besonders `V-KP-LEAN-kopplungspreis.md`.

**Voraussetzung:** `paket-kopplungspreis` (#1984) liegt auf `main`.

## Lage

Dot hat R_F₂(⟨3,2,19⟩) = 94 hergeleitet (`erkundung/char2-allgemein/chatgpt-m19-f2-kopplungspreis-abschluss.md`). Opus hat das gegengelesen: trägt, mit unabhängigem Nachbau des Tests (#1985, `opus-gegenlesung-m19-abschluss.md`). Die Obergrenze 94 ist B-043 (`upper_floor16`).

In Lean steht in `erkundung/char2-allgemein/lean/paket-kopplungspreis/` schon 44m + 1 ≤ 9·R über `ZMod 2`. Bei m = 19 heißt das R ≥ 93. Zu zeigen bleibt also nur: Es gibt kein Verfahren der Länge 93.

Weg nach Dot §§1–4, nach Opus #1985 Teil 2 Punkt 3 und nach der Lean-Reihenfolge in `chatgpt-f2-architektur.md` §4:
1. **(NS) und (K+)** aus `chatgpt-f2-kopplungspreis-44-9.md` §§3–4. Der nächste Schritt dafür steht in `opus-lean-kopplungspreis.md` §7. Damit folgt d > 0 ⇒ m ≥ 9k + 2. Zugleich folgen 9R ≥ 44m + 2 ab m = 20 und die Schranke (B).
2. **Reduktion bei m = 19, r = 93** auf das eine Profil (k, g, d, e, h*, n) = (2, 0, 0, 0, 3, 6). Für d = 0 wird der Null-Defekt-Satz gebraucht (`six_n_le_S` in `paket-lemma-f`).
3. **Straffe Lage:**
   - der binäre Abstieg mit β-Erweiterung von `BinaryFrame`;
   - die H-Quadriken Q_ν;
   - die augmentierten Ω-Zeilen mit der Forderung Rang 21 (Dot §§2.1–2.3).
4. **Endlicher Test:** Bildraumklassifikation und Rang ≤ 20. Zertifikate je GL₃(F₂)-Bahn (etwa 8 000) mit `decide`, oder ein Handbeweis der vermuteten Schranke „Bildrang ≤ 4j − 4“ (Opus #1985, Teil 2 Punkt 2), falls der kürzer ist.

## Ziel

Ein Endsatz `94 ≤ tensorRank (ZMod 2) 3 2 19`, ohne `sorry`, ohne Zusatzaxiome, ohne Voraussetzung über kleinere Breiten. Den Zuschnitt wählst du. Schritt 1 allein ist schon ein eigenes Ergebnis; liefere ihn so, dass er auch ohne die Schritte 2–4 baut.

Ändere nichts unter `lean/` und nichts in vorhandenen Paketen. Ein neues Paket darf `paket-lemma-f` und `paket-kopplungspreis` über seine Bauliste mitbauen.

**Abbruchregel:** höchstens zwölf Rechenblöcke, je höchstens 30 Minuten. Liefere die Dateien, die ohne `sorry` bauen, und benenne den nächsten Schritt genau. Ergänze `versuche/`.

## Lieferung

- Ein neues Lean-Paket `erkundung/char2-allgemein/lean/paket-m19/` mit Modulliste `erkundung/char2-allgemein/lean/paket-m19-module.txt`.
- In `.github/workflows/erkundung-n2n.yml` darfst du genau einen Matrixeintrag samt Pfaden ergänzen, sonst nichts an Workflows. Justus hat das mit diesem Auftrag freigegeben.
- Ein Bericht `erkundung/char2-allgemein/opus-lean-m19.md`: Sätze im Wortlaut, Zuordnung zu Dots Schritten, Achsenliste, Build-Ergebnis. Jede Aussage als hergeleitet, nachgerechnet oder übernommen kennzeichnen.
- Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer `opus-lean-m19`.
