Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: Lean-Inventur für die offenen A₉-Eingänge

Ergebnis als neue Datei `chatgpt-lean-inventur.md`; Justus legt sie unter `erkundung/char2-allgemein/claude/` ab. **Neuer Chat.** Lies im Repo `Justus42/matmul-rank-n2m`, Zweig `main`, und nenne den Commit. Keine neue Mathematik, kein Lean-Lauf.

## Lage

**übernommen (Quelle)** — Bei der Rechtfertigung von FE stellte sich heraus, dass die gesuchte Aussage längst im Lean-Hauptbaum lag (`lean/YangBounds/`, etwa `frame_b0`, `moving_fiberProp`, `zero_d_s_eq_zero`). Die A₉-Prosa unter `erkundung/char2-allgemein/` übernimmt viele weitere Eingänge, ohne auf Lean zu verweisen. `erkundung/char2-allgemein/bestandsaufnahme.md` listet bereits Lean-Sätze mit Zeilennummern für die Frage 2 ≠ 0.

## Ein Ziel

**Finde für die in der Wegdatei §3 genannten übernommenen Eingänge passende Lean-Sätze im Hauptbaum `lean/` oder unter `erkundung/steigung-150-31/lean/`.**

1. **Zuordnung.** Je Eingang (etwa SC, FE, die Rahmendaten T8, U = 0, die Diagonalrelation, |Ω| = 10, dim S = 17, die Blockzerlegung, (23), die Rohpfade, FL/EI, Profil A₉, K39a/b, P11, K52, Kernschranke): Gibt es einen Lean-Satz oder eine Definition, die ihn deckt? Datei, Name, Zeile und die genaue Aussage (Hypothesen!) angeben. Gilt der Satz für beliebige Charakteristik oder nur für 2 ≠ 0?
2. **Lücken.** Welche Eingänge haben keine Lean-Entsprechung? Welche Lean-Sätze sehen nützlich aus, werden aber in der A₉-Prosa nirgends benutzt?

**Abbruchregel:** Nur Aussagen und Definitionen lesen, keine Beweise prüfen. Eine Zeile je Eingang. Höchstens etwa 4 Seiten. Wo unklar, ob die Lean-Aussage dasselbe meint: „Abgleich nötig“, nicht raten.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/claude/chatgpt-a9-wegdatei-rho3.md` (§3)
- `erkundung/char2-allgemein/claude/pruefung-chatgpt-a9-fe-rechtfertigung.md`
- `erkundung/char2-allgemein/bestandsaufnahme.md`
- Lean-Dateien unter `lean/YangBounds/` und `erkundung/steigung-150-31/lean/` nach Bedarf (Suche nach Namen und Docstrings)

## Form

Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Marken **übernommen (Quelle)**, **offen**. Nicht „bewiesen“, „gelöst“. Tabelle am Anfang: Eingang, Lean-Fundstelle (Datei, Name, Zeile), Hypothesen, Charakteristik, deckt ja / teilweise / Abgleich nötig / nein.
