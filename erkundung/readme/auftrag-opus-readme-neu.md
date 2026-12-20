Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus, Effort medium): README neu schreiben

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält (erkundung/readme/auftrag-opus-readme-neu.md); nenne ihn im Pull Request. Lies `CLAUDE.md` (Regeln 3, 5, 6, 9, 11) und `PROTOKOLL.md` Abschnitte 1, 5.3 und 9. Auftragsnummer `opus-readme-neu`.

## Ziel

`README.md` wird von Grund auf neu geschrieben. Leser ist ein Außenstehender, etwa jemand aus der Algebra oder ein Leser eines Palomar-Eintrags, der das Repo zum ersten Mal öffnet. Nach zwei Minuten soll er wissen:

1. **Woran wir arbeiten:** exakter Tensorrang kleiner Matrixmultiplikations-Formate ⟨n,p,m⟩, vor allem ⟨3,2,m⟩, mit Lean-Beweisen.
2. **Was erreicht ist:** nur Sätze mit Status geprüft und die registrierten Palomar-Einträge, je mit Aussage, Körperbedingung, Lean-Satzname und Link. Seit dem Merge von `stufe17` liegt auch B-044 (PALOMAR-2026-12-19-000180) auf `main`; nimm Aussagen und Bereiche aus `lean/palomarPlusOne/OVERVIEW.md`, `STATUS.md` und `pruefvermerke/`.
3. **Wo wir stehen:** was als Nächstes eingereicht werden soll (Stufe 18, R(⟨3,2,9⟩) = 45 über jedem Körper, Protokoll 0.22) und welche Fragen offen sind. Laufende Erkundung nennst du nur als Fragestellung, ohne Ergebnisse oder Zahlen, die keinen Status geprüft haben.
4. **Wie man es nachprüft:** Lean-Bau, Workflows, Comparator, in wenigen Zeilen mit Verweisen.
5. **Wie gearbeitet wird:** KI-Modelle forschen und prüfen nach `PROTOKOLL.md`, Justus koordiniert. Es war kein menschlicher Mathematiker beteiligt; das steht klar im Text. Die Abschnitte zu Maintainer, Zitierweise, Credit und Lizenz bleiben inhaltlich erhalten.

## Vorgaben

- Englisch (Regel 11). Kurz: Ziel etwa 100 bis 150 Zeilen. Eine Ergebnistabelle statt vieler Unterabschnitte.
- Nur die fünf Statuswörter. „Proved“ oder „solved“ nur bei Status geprüft.
- **Was wegfällt, geht nicht verloren.** Für jeden Abschnitt, den du streichst oder stark kürzt (Dateilisten, Lauf- und Commit-Nummern, Einzelheiten je Satz, Stufenverlauf, Erkundungsergebnisse), prüfst du, wo der Inhalt schon steht (`ergebnisse/`, `lean/prosa/`, `lean/palomar*/`, `STATUS.md`, `LOG.md`, `PROTOKOLL.md`), und verlinkst dorthin. Was nirgends sonst steht, kommt auf Deutsch in **eine** neue Datei `ergebnisse/einzelheiten-lean.md`.
- Ändere keine anderen Dateien, insbesondere nichts unter `lean/`, nichts an `PROTOKOLL.md`, `CLAUDE.md`, `STATUS.md`, `LOG.md` und den vorhandenen Dateien unter `ergebnisse/`.
- Jede Zahl, jeder Satzname und jede Palomar-ID im neuen Text ist gegen ihre Quelle im Repo geprüft. Prüfe alle Links (relative Pfade müssen existieren).

## Lieferung

- `README.md` neu, gegebenenfalls `ergebnisse/einzelheiten-lean.md`.
- In der Beschreibung des Pull Requests eine Tabelle: alter Abschnitt → wohin sein Inhalt jetzt verweist.
- Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer `opus-readme-neu`, ohne Zahlwörter.
