Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Antigravity (Gemini 4 Helium, Reasoning high): Gegenlesung der Kette zu Profil 14.8

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Auftragsnummer `antigravity-gegenlesung-14-8`. Lies `CLAUDE.md`, vor allem die Regeln 3, 5, 6, 9, 11 und 15. Jeder Rechenblock dauert höchstens 30 Minuten.

## Lage

Profil 14.8 von ⟨3,2,14⟩ über F₂ (Länge 69, Klasse θ ≥ 1, Tupel (2,2,1) und (2,2,2)) ist nach vier Berichten von Opus vollständig ausgeschlossen:
1. `erkundung/char2-allgemein/opus-14-8-siebener.md`: h = 7, D₃ und c = 4.
2. `erkundung/char2-allgemein/opus-14-8-sat8.md`: h = 7, dim V_sat = 8.
3. `erkundung/char2-allgemein/opus-14-8-d2.md`: h = 7 mit D₂, h = 6 mit (2,2,1) und neun Tafeln bei (2,2,2), über die gemeinsame Ω-Auswahl.
4. `erkundung/char2-allgemein/opus-14-8-kopplung.md`: die letzten drei Tafeln bei h = 6, (2,2,2), über die Kopplung mit einem gemeinsamen μ.

Ihre wichtigsten Eingänge sind `codex-14-8-schluss.md` §§3–4 (Punktpreis, gemeinsames Ausgabekriterium), Dots Flaggenpilot `chatgpt-sechzehner-flaggenpilot.md` und die Fallaufteilung h ∈ {6, 7}. Alle Programme hat der Begleitchat nachlaufen lassen, mit gleichen Ergebnissen. Gegengelesen ist nichts davon.

## Teil 1: Urteil (zuerst und vollständig)

Prüfe für jeden der vier Berichte:
- **(a) Vollständigkeit der Fallaufteilung.** Decken h = 6 und h = 7 mit ihren Klassen (D₂, D₃, c = 4, dim V_sat = 8 und die Tafeln) zusammen alle Fälle von 14.8 ab? Lässt ein Bericht Fälle weg, die ein anderer nicht abdeckt?
- **(b) Herleitung der Filter.** Ist jede Bedingung, an der eine Tafel scheitert, wirklich notwendig für ein Verfahren der Länge 69? Prüfe besonders:
  - den Punktpreis mit exaktem statt gekapptem Preis (d2 §4);
  - die gemeinsame Auswahl (d2 §1);
  - die Kopplung mit unbekanntem μ, (K1) und (K2) (kopplung §1). Folgt (K2) an jedem Punkt aus der Lage von U_r?
- **(c) Kodierung.** Stimmen die Programme mit den hergeleiteten Bedingungen überein? Eine Stichprobe genügt; nenne, welche du geprüft hast.

Urteil je Bericht: trägt, trägt mit Präzisierung, oder Lücke (genaue Stelle, wenn möglich ein Gegenbeispiel).

## Teil 2: Was sich ergibt

Höchstens drei vermutete Punkte: neue Ideen, übersehene Werkzeuge, nächste Fragen. Etwa: Überträgt sich die Kopplung mit gemeinsamem μ auf die Qp-Zeilen bei ⟨3,2,15⟩ (`fable-m15-q-merkmal.md` §4, H2′)? Keine ausgeführten Beweise.

## Lieferung

- Ein Bericht `erkundung/char2-allgemein/antigravity-gegenlesung-14-8.md`.
- Kennzeichne jede Aussage als hergeleitet, nachgerechnet oder übernommen.
- Schreibe die Datei selbst ins Repo: eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer, ohne Zahlwörter.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
