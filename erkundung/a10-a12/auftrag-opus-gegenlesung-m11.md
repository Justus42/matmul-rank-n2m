Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus, Effort medium): Gegenlesung der Kette zu ⟨3,2,11⟩ über F₂

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 9, 11, 14, 15).

## Gegenstand

Prüfe, ob die folgenden Texte zusammen zeigen, dass es über F₂ keine bilineare Zerlegung von ⟨3,2,11⟩ der Länge 54 gibt. Deine Gegenlesung der Kette für m = 10 (`erkundung/a10-a12/opus-gegenlesung-f2-kette.md`) ist das Vorbild. Was dort schon für alle m geprüft ist, musst du nicht wiederholen, aber nenne es.

1. Die Reduktion eines binären 54ers auf A₁₁ und E₁₁: `erkundung/a10-a12/opus-binaerer-schritt-m10-12.md` (§3, Anhang A2) mit den dort genannten Quellen.
2. Der Ausschluss von A₁₁: `erkundung/a10-a12/codex-astra-a11-a12-f2.md` mit Programm. Eine erste Gegenlesung liegt vor (`antigravity-gegenlesung-a11-a12.md`). Lies sie erst nach deinem eigenen Urteil zu diesem Teil.
3. Der Ausschluss von E₁₁, in drei Stufen:
   - `erkundung/a10-a12/chatgpt-e11-f2-fano-gram-filtern.md`;
   - `erkundung/a10-a12/codex-astra-e11-c12-f2.md` (§§1–6, Teil E₁₁);
   - `erkundung/a10-a12/chatgpt-e11-f2-letzter-datensatz.md` (der Schlussschritt; Dot nennt in §6 die kritischen Übergänge).

   Prüfer jeweils im Ordner daneben.
4. Die übernommenen Eingänge aus `erkundung/char2-allgemein/chatgpt-restprofile-9-11.md` und `erkundung/char2-allgemein/chatgpt-a-familie-9-11.md`, soweit die Kette sie für m = 11 braucht.

## Form des Berichts

**Teil 1, Urteil (zuerst und vollständig).** Eine Tabelle: Schritt, Quelle, trägt / Lücke schließbar / Lücke offen / falsch, Begründung. Kennzeichne jede eigene Aussage als hergeleitet, nachgerechnet oder übernommen. Wenn du Rechnungen nachbaust, lege die Programme ab.

**Teil 2, Was sich ergibt (höchstens drei Punkte, je wenige Sätze, alle als vermutet markiert).**

Ein Bericht `erkundung/a10-a12/opus-gegenlesung-m11.md`. Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer `opus-gegenlesung-m11`.
