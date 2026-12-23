Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Codex (GPT 6.2 Sol): 14.8, die letzten Tupel (2,2,1) und (2,2,2)

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies zuerst `CLAUDE.md`, dann `versuche/`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht.

Dieser Auftrag ersetzt `auftrag-chatgpt-14-8-schluss.md`, der nicht verteilt wurde.

## Lage

Bei ⟨3,2,14⟩ über F₂ (Ziel R₂ = 70) gehört zum Profil 14.8 eine Liste von 16 Hilfstupeln (d_Ω, q_Ω, u). 14 davon sind ausgeschlossen. Offen sind nur noch **(2,2,1) und (2,2,2)**. Die bisherigen Berichte, alle von Dot (ChatGPT) und alle unter `erkundung/char2-allgemein/`:
- `chatgpt-14-8-bueschel.md`, `chatgpt-14-8-rest.md`, `chatgpt-14-8-bloecke.md`, `chatgpt-14-8-u-zwei.md`, `chatgpt-14-8-d-eins.md`: gegengelesen von Opus (#2016, #2023).
- `chatgpt-14-8-d-vier.md`: (2,2,4) fällt; Sättigungssatz, Nullfarbensatz, Register.
- `chatgpt-14-8-d-vier-rest.md`: (2,2,3) fällt. Dort stehen das Y-Fehlerbild nach Rang, das Büschel aus linearer und quadratischer Zeile und der gemeinsame Ausgabelift.

Die beiden letzten Berichte sind nicht gegengelesen. Zu jedem Bericht gibt es einen gleichnamigen Ordner mit Prüfprogrammen und `run.sh`. Die Nachläufe des Begleitchats stehen in `begleitchat-lauf-*.txt`. Bezeichnungen wie dort.

## Ziel

Ein Ziel: **(2,2,1) und (2,2,2) ausschließen.** Damit fiele 14.8 ganz.
- Für jedes Tupel ein Ergebnis: ausgeschlossen, mit Herleitung und Rechnung, oder offen, mit der genauen Hängestelle.
- Fang mit dem Tupel an, bei dem die vorhandenen Werkzeuge am direktesten greifen. Sag, warum.
- Übernimmst du Aussagen aus den Berichten, kennzeichne sie als übernommen. Wo du den Code der Prüfer wiederverwendest, laufen deine Programme selbständig.

**Abbruchregel:** Gibt es bei einem Tupel nach drei Ansätzen keinen Fortschritt, brich dort ab und benenne die Hängestelle.

## Lieferung

- Genau eine Datei `erkundung/char2-allgemein/codex-14-8-schluss.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“ Am Anfang eine Tafel mit Ergebnis, Belegart und Geltungsbereich. Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Dazu ein gleichnamiger Ordner mit allen Programmen, Referenzausgaben und einem POSIX-`run.sh`. Es endet auch mit gesetztem PYTHONSAFEPATH mit Rückgabecode 0 und vergleicht gegen die Referenzen. Gib die Laufzeit an.
- Schreib Datei und Ordner selbst ins Repo: eigener Zweig von `main`, Pull Request an `main`. Der Titel beginnt mit `codex-14-8-schluss` und nennt keine Ziffern, Zahlwörter oder Urteile. Ändere keine anderen Dateien.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben; nicht „bewiesen“ oder „gelöst“. Keine Fremdmodelle.
- Rechenblöcke höchstens 30 Minuten.
