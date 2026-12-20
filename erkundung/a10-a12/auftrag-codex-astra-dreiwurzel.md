Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Codex (GPT 6.3 Astra, Reasoning medium): A₁₀ im Dreiwurzelfall über beliebigem Körper

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15) und `versuche/`.

## Lage

Dein Ausschluss von A₁₀ über F₂ (`erkundung/a10-a12/codex-astra-a10-f2-aufzaehlung.md`) ist zweimal gegengelesen. Fable hat untersucht, was davon über andere Körper trägt (`erkundung/a10-a12/fable-farben-jenseits-f2.md`, noch nicht gegengelesen):
- **Farben sind Wurzeln.** Die Farbzerlegung ist die Zerlegung in gemeinsame Eigenräume von T und N (§2).
- **Dreiwurzelsatz (§4, Satz 2).** Hat A₁₀ mit L = 18 über irgendeinem Körper genau drei Wurzeln, so gilt dein §3 fast wörtlich:
  - Die Dimensionen sind (6, 6, 7), und es gilt dim D ≤ 1.
  - In den Sechserfarben liegen die Pfadwerte in Y-Blöcken.
  - In der Siebenerfarbe gilt dasselbe, außer bei D ≠ 0 mit kollinearem Defektträger.
  - An jedem Knoten gilt t ≤ 2d, und die Fehlbeträge sind (1, 1, 3).
- **Bekannte Verfahren (§5).** Alle 55 bekannten Verfahren für ⟨3,2,m⟩ im Repo haben genau drei Wurzeln.

Nach Fable §8 fehlen für einen Ausschluss außerhalb der Fano-Ebene zwei Schritte deines §4:
1. „Eine Nichtnullrelation lässt höchstens eine Gerade aus“. Im Allgemeinen gibt es nur die Knotenrelationen aus Satz 2 (f), und die koppeln die Farben nicht.
2. „Lokaler Kern = Λ|_P“. Im Allgemeinen gilt nur Rang(Λ|_ν) ≤ t_ν − d_ν bei Σ(t_ν − d_ν) = 14.

Fable schlägt als engen Zwischenfall vor: drei Wurzeln und höchstens sieben Y-Punkte, in beliebiger Charakteristik (§8, letzter Absatz).

## Frage

Schließe A₁₀ (L = 18) im Dreiwurzelfall über einem beliebigen Körper aus, oder komme so nahe wie möglich.

Den Weg wählst du selbst. Fables Zwischenfall ist ein möglicher Einstieg. Ein Ersatz für einen der beiden fehlenden Schritte wäre schon ein Ergebnis. Dasselbe gilt für ein Gegenbeispiel, das zeigt, dass einer der beiden Schritte außerhalb der Fano-Ebene falsch ist. Prüfe Fables Satz 2, soweit du ihn benutzt, und nenne ihn als übernommen.

Wichtig:
- Positivkontrolle wie zuletzt.
- **Negativkontrolle:** Der Pappus-64er bei m = 13 hat drei Wurzeln und existiert über GF(3) und ℚ (`erkundung/steigung-fuenf/pappus/`). Ein Argument, das sich auf m = 13 überträgt, muss dort scheitern. Prüfe, an welcher Stelle.
- Ein Ablauf höchstens 30 Minuten.

## Lieferung

- Ein Bericht `erkundung/a10-a12/codex-astra-dreiwurzel.md` mit einer vollständigen Liste der übernommenen Eingänge. Kennzeichne jede Aussage als hergeleitet, nachgerechnet oder übernommen.
- Programme mit `run.sh` und `run.log` in `erkundung/a10-a12/codex-astra-dreiwurzel/`.
- Gescheiterte Ansätze legst du in `versuche/` ab.
- Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer `codex-astra-dreiwurzel`.
