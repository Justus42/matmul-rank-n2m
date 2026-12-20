Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus, Effort high): Gegenlesung der Kette zu ⟨3,2,10⟩ über F₂

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 9, 11, 14, 15).

## Gegenstand

Prüfe, ob die folgenden Texte zusammen zeigen, dass es über F₂ keine bilineare Zerlegung von ⟨3,2,10⟩ der Länge 49 gibt. Prüfe jede Lücke, jeden Rechenschritt und jede stillschweigende Annahme.

1. Die Reduktion eines binären 49ers auf das Profil A₁₀ mit L = 18:
   - `erkundung/char2-allgemein/chatgpt-restprofile-9-11.md` (§§0–2, 9, 10, soweit für m = 10 nötig);
   - `lean/YangBounds/SlopeRestProfiles.lean` (nur: was dort wirklich bewiesen ist);
   - `erkundung/a10-a12/opus-binaerer-schritt-m10-12.md` (§§1–3, Anhang B).
2. Der Ausschluss von A₁₀ über F₂: `erkundung/a10-a12/codex-astra-a10-f2-aufzaehlung.md` mit dem Programm in `erkundung/a10-a12/codex-astra-a10-f2-aufzaehlung/`.
3. Die Eingänge, die Astra aus `erkundung/char2-allgemein/chatgpt-a-familie-9-11.md` übernimmt. Die Nummern stehen in seinem §2. Prüfe sie so weit, wie die Kette sie braucht.

Weitere Dateien darfst du lesen, wenn ein Schritt auf sie verweist. Nenne sie im Bericht.

## Form des Berichts

**Teil 1, Urteil (zuerst und vollständig).** Eine Tabelle: Schritt, Quelle, trägt / Lücke schließbar / Lücke offen / falsch, Begründung. Kennzeichne jede eigene Aussage als hergeleitet, nachgerechnet oder übernommen. Wenn du Rechnungen nachbaust, lege die Programme ab.

**Teil 2, Was sich ergibt (höchstens drei Punkte, je wenige Sätze, alle als vermutet markiert).** Folgerungen, übersehene Werkzeuge oder lohnende nächste Fragen. Keine ausgeführten Beweise.

Ein Bericht `erkundung/a10-a12/opus-gegenlesung-f2-kette.md`. Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer `opus-gegenlesung-f2-kette`.
