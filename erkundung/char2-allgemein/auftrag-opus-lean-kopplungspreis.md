Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): Steigung 44/9 über F₂ in Lean

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15) und `versuche/`.

## Lage

Dot hat über F₂ für jedes m 9·R(⟨3,2,m⟩) ≥ 44m hergeleitet (`erkundung/char2-allgemein/chatgpt-f2-kopplungspreis-44-9.md` §2). Opus hat das gegengelesen: trägt (`erkundung/char2-allgemein/opus-gegenlesung-kopplungspreis.md`). Teil 2 Punkt 1 dort skizziert den Lean-Weg:
- Vorhanden im Hauptbaum: DIM1/DIM2, `koszul_defects_nonneg`, `uS_add_nu_le`, `qOm_le`, S ≤ K′, dim J = m.
- Vorhanden in `erkundung/char2-allgemein/lean/paket-lemma-f/`: `binary_moving_frame` und `diag_injective`.
- Es fehlen vier Bausteine:
  - (a) ℛ als Kern von H³ → V mit dim ℛ ≥ 3n − m;
  - (b) die Frobenius-Abbildung ℛ → `USp M`;
  - (c) das Verschwinden auf Y;
  - (d) die Injektivität über `diag_injective`.

Dies ist ein Baustein für einen späteren gemeinsamen F₂-Eintrag bei Palomar.

## Ziel

Ein Endsatz über `ZMod 2`: Für jedes m und jedes Verfahren der Länge r für ⟨3,2,m⟩ gilt 44·m ≤ 9·r. Ohne `sorry`, ohne Zusatzaxiome, ohne Voraussetzung über kleinere Breiten. Wenn es ohne großen Mehraufwand geht, auch die Fassung mit +1 aus Dots §5 (sie braucht den Null-Defekt-Satz); sonst nur benennen, was dafür fehlt.

Den Zuschnitt wählst du. Ändere nichts unter `lean/` und nichts in vorhandenen Paketen. Ein neues Paket darf `paket-lemma-f` über seine Bauliste mitbauen.

**Abbruchregel:** höchstens zwölf Rechenblöcke, je höchstens 30 Minuten. Liefere die Dateien, die ohne `sorry` bauen, und benenne den nächsten Schritt genau. Ergänze `versuche/`.

## Lieferung

- Ein neues Lean-Paket `erkundung/char2-allgemein/lean/paket-kopplungspreis/` mit Modulliste `erkundung/char2-allgemein/lean/paket-kopplungspreis-module.txt`.
- In `.github/workflows/erkundung-n2n.yml` darfst du genau einen Matrixeintrag samt Pfaden ergänzen, sonst nichts an Workflows. Justus hat das mit diesem Auftrag freigegeben.
- Ein Bericht `erkundung/char2-allgemein/opus-lean-kopplungspreis.md`: Sätze im Wortlaut, Zuordnung zu Dots Schritten, Achsenliste, Build-Ergebnis. Jede Aussage als hergeleitet, nachgerechnet oder übernommen kennzeichnen.
- Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer `opus-lean-kopplungspreis`.
