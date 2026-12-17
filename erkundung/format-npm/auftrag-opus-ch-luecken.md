Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus): (CH) über die kleinen Lücken von „plus zwei überall“

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand ist der erste Commit auf `main`, der diese Datei enthält. Nenne ihn im Bericht. Du bist Autor. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 11, 15) und `versuche/` zu ⟨n,p,m⟩ mit p ≥ 3.

**Ausgangslage:**
- **Lückenkarte:** `erkundung/format-npm/opus-plus-zwei-ueberall.md` mit den Lücken L1 bis L6 für (n+p)m + n ≤ R(⟨n,p,m⟩), 4 ≤ n ≤ m, p ≥ 3.
- **Filter (CH):** `erkundung/format-npm/fable-delta-positiv.md` §7, l ≥ a·w + (a·d − ρ)/(a − 1). Gegengelesen in `opus-gegenlesung-kanalzerlegung.md` Punkt 7, mit Nachzählung der V-NPM-Restprofile:
  - bei n = 6, p = 3 fallen alle gezählten (6 ≤ m ≤ 20);
  - bei n = p = 4 bleiben drei: zwei mit w = 2, B_* = 3 und eines mit l = 7, k = 5, w = 1, B_* = 4.
- **Werkzeuge:**
  - S1 `chatgpt-stapleton-plus-eins.md` und S2 `chatgpt-stapleton-plus-zwei.md` mit (DG), (Q-out), (Q-sub);
  - (KD) und (K-DG) aus `antigravity-stapleton-potential.md` §2.1, mit den Reparaturen nach `opus-gegenlesung-stapleton-kdg.md` und `sol-drittlesung-stapleton-plus-zwei.md`;
  - (KZ) und (CH) aus Fables Bericht;
  - `versuche/V-NPM-kneser-rest-gross-j.md`.

**Ziel:** Schließe mit (CH) und den vorhandenen Werkzeugen so viele der kleinen Lücken wie möglich, jede für alle m ihres Bereichs. Reihenfolge:

1. **L4** (n = 6, p = 3, m ≥ 6): für alle m, nicht nur bis 20. Erzeuge die vollständige Profilmenge mit allen notwendigen Bedingungen, als Familie in m. Zeige, dass (CH) jedes Profil ausschließt, oder benenne, welches bleibt.
2. **L3** (n = 5, p = 3, m ≥ 5).
3. **L1** (n = 4, p = 3, m ≥ 5).
4. **L2** (n = p = 4, m ≥ 6): die drei Restprofile.

Für jede Lücke: eine Prosa-Herleitung für alle m, gestützt auf eine erschöpfende Profilabzählung per Skript über einen großen Bereich von m, und ein Argument, warum der Bereich darüber nichts Neues bringt. Ein Skript ersetzt das Argument für alle m nicht.

Den Schwellenrand (L5, L6, Restprofil mit s = 0) bearbeitest du nicht.

**Abbruchregel je Lücke:** Bleibt ein Profil, das keines der Werkzeuge ausschließt, benenne es genau (Parameter, Bereich von m) und gehe zur nächsten Lücke. Keine neuen Werkzeuge erfinden. Wenn eines nötig wäre, beschreibe in einem Absatz, was fehlt.

**Grenzen:** Kein Lean, keine Fremdmodelle, keine Subagenten. Höchstens drei Rechenblöcke zu je 30 Minuten. Skripte legst du im Anhang des Berichts ab (Quelltext und Ausgabe).

**Form:**
- Ergebnisdatei `erkundung/format-npm/opus-ch-luecken.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“
- Ergebnis zuerst, als Tabelle je Lücke: geschlossen für alle m / teilweise (Bereich) / offen (Restprofil).
- Markiere jeden Absatz als „hergeleitet“, „übernommen (Quelle)“ oder „offen“.
- Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil. Ändere keine anderen Dateien.
