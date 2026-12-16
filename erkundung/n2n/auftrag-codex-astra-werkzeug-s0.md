Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Codex (Astra 6.3, medium): ein Werkzeug für ⟨n,2,m⟩ ohne Rückkehrkern (s = 0 bzw. s ≤ 1)

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 15) und `versuche/`, besonders die Dateien `V-R4M*`.

## Ausgangslage

Für ⟨4,2,m⟩ mit m ≥ 8 trägt die Untergrenze 6m + 3 inzwischen über jedem Körper. Fast alle tragenden Werkzeuge der letzten Runden setzen einen gemeinsamen Rückkehrkern D ≠ 0 voraus, also s ≥ 1, oft auch s = 2. Dazu gehören:
- FR (freie Rückkehr),
- Q10 und Q20,
- der Ankertransport,
- Q20-hull,
- die Eigenwerttechnik,
- dein Lemma zur bewegten Zusatzzeile (§2.1) und deine generische Faser (§5) aus `erkundung/n2n/codex-astra-rest-4m.md`.

Das Register `erkundung/werkzeugregister.md` (Abschnitt A) und `erkundung/n2n/opus-werkzeuge-n2m-allgemein.md` §1 zeigen, welche Werkzeuge in welcher Form für allgemeines n gelten.

Wo s = 0 oder s ≤ 1 ist, greift deshalb fast nichts. Zwei offene Fälle hängen genau daran:

- **⟨5,2,5⟩, Länge 38:** Dort ist s = 0 überall. Kein Zahlentest streicht etwas. Ein Faserschluss (ZF) schließt zwei Zustände. 10 Zustände liegen in Klasse (b), 12 in Klasse (c), in Charakteristik 2 sind es 15. Quelle: `opus-werkzeuge-n2m-allgemein.md` §§0, 3, 5; die Restliste steht in `opus-gegenlesung-525-rest-tv.md` §5.
- **⟨4,2,6⟩ und ⟨4,2,7⟩, Gruppen K0 und S1** aus `opus-vorsortierung-4m-m6-m7.md` §4.4. Dazu kommen die Paketreste bei s ≤ 1 nach `opus-gegenlesung-4m-m6-m7.md` §7. Für zwei dieser Zustände gibt es Modelle mit konstantem R, die alle Zahlentests bestehen (`antigravity-rest-4m-m6-m7.md`). Ein Ausschluss muss dort also die bewegten Zeilen über B4 benutzen.

Erste Ansätze ohne Rückkehrkern gibt es schon:
- die Projektion entlang eines linearen Faserbilds (`codex-astra-4m-m6-m7-paket-a.md` §4);
- das Zähllemma (`codex-astra-rest-4m.md` §4.1 mit der Reparatur aus #1336/#1337);
- ZF (`opus-werkzeuge-n2m-allgemein.md` §3.3).

## Aufgabe

Entwickle ein Werkzeug für ⟨n,2,m⟩, das ohne Rückkehrkern auskommt oder mit einem eindimensionalen Kern. Den Weg wählst du selbst. Das Ziel ist ein allgemeines Lemma, keine Fallarbeit an einem einzelnen Format. Prüfe es an den beiden Prüfsteinen oben und gib an, welche Zustände dort fallen würden. Ein kleines Testmodell über GF(2) oder GF(3) ist ebenso willkommen, wenn es einen Beweisweg ausschließt.

**Nebenfrage (klein):** In `opus-vorsortierung-4m-m6-m7.md` §2.2 steht die Schranke e ≤ 1 bei γ = 1, dim S = 2. Sie ist dort allgemein formuliert, aber nur bei m = 9 konkret hergeleitet, und zwar über den Container (#1340). Du hast in Paket A §5.1 e ≤ l − q − 2 bewiesen. Gilt die Eins allgemein, oder gibt es ein Gegenbeispiel bzw. ein Modell, das sie verletzt?

## Regeln

- Höchstens zwei Ansätze für das Werkzeug. Eine Teilantwort ist zulässig.
- Kennzeichne jede Aussage als hergeleitet, übernommen (mit Quelle), vermutet oder offen.
- Neue Lemmata schreibst du vollständig aus, auch für Charakteristik 2.
- Rechnen ist erlaubt, je Block höchstens 30 Minuten.
- Programme kommen unter `erkundung/n2n/codex-astra-werkzeug-s0/`, mit Aufruf und Ausgabe.
- Gescheiterte Ansätze legst du nach Regel 7 unter `versuche/` ab.

## Form

Bericht `erkundung/n2n/codex-astra-werkzeug-s0.md`, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Am Anfang stehen höchstens fünf Kernaussagen, jede markiert. Am Ende folgt eine Tabelle: Prüfstein, Zustand, fällt / fällt nicht / bedingt.

Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil. Ändere keine anderen Dateien außer dem Programmordner und einer Datei unter `versuche/`.
