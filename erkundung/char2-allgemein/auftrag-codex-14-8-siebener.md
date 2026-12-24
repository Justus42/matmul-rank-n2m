Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Codex (GPT 6.2 Sol): 14.8, Siebenerraum h = 7 der Tupel (2,2,1) und (2,2,2)

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies zuerst `CLAUDE.md` und `versuche/`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht.

## Lage

Bei Profil 14.8 von ⟨3,2,14⟩ über F₂ sind nur noch (2,2,1) und (2,2,2) offen. Zwei neue Berichte unter `erkundung/char2-allgemein/` gehen getrennte Wege. Beide sind nicht gegengelesen, ihre Prüfer liefen beim Begleitchat gleich.

- **Dein Bericht `codex-14-8-schluss.md`.** Du hast d_Y = 2 und die beiden Normalformen bei c = 3 und c = 4 hergeleitet. Die 1312 Masken mit drei unabhängigen Rang-eins-Richtungen fallen. Offen bleiben drei projizierte Klassen (§5) und die Hebungen (§6).
- **Dots Bericht `chatgpt-a2-webs-f2.md`.**
  - Er schließt eine Keilfestigkeit zu **dim K₁ ≤ 2**. Im Zweig j(ℒ) = 3 mit mindestens drei Y-Punkten im Keilträger gilt sogar dim K₁ ≤ 1.
  - Er findet für h = 7 dieselben beiden Normalformen wie du, unabhängig hergeleitet. Gleiche das ab.
  - Bei h = 7 und u = 1 folgt j(ℒ) = 2.
  - Bei u = 2, h = 7 und j(ℒ) = 3 bleibt nur Sättigungsdimension acht. Dort gilt das Zweipunktmodell mit fester Rechtsform φ. Es lässt 55 statt 168 lokale Typen zu, mit einer expliziten binären U-Richtung χ.
  - In §6 nennt Dot die nächste endliche Prüfung.

## Ziel

Ein Ziel: **der Siebenerraum h = 7 für beide Tupel.** Für jedes Tupel und jede noch offene Klasse von h = 7 gibt es ein Ergebnis: ausgeschlossen, mit Herleitung und Rechnung, oder offen, mit der genauen Hängestelle.
- Verbinde beide Berichte. Prüfe zuerst, ob Dots Schranken (dim K₁ ≤ 2, j(ℒ) = 2 bei u = 1, Sättigung acht im Zweig j = 3) deine drei offenen projizierten Klassen verkleinern.
- Führe dann den vollständigen gemeinsamen Lift aus: 19 Zielrichtungen, Normalendaten und ξ im selben U_r.
- Nutze im Zweig u = 2, j(ℒ) = 3 Dots Zweipunktmodell mit den 55 lokalen Typen und χ.
- Bei h = 6 nur, was dabei unmittelbar mit abfällt. Der Sechserraum ist nicht Ziel dieses Auftrags.

**Abbruchregel:** Gibt es bei einer Klasse nach drei Ansätzen keinen Fortschritt, geh zur nächsten und benenne die Hängestelle.

## Lieferung

- Genau eine Datei `erkundung/char2-allgemein/codex-14-8-siebener.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“ Am Anfang eine Tafel mit Ergebnis, Belegart und Geltungsbereich. Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Dazu ein gleichnamiger Ordner mit allen Programmen, Referenzausgaben und einem POSIX-`run.sh` (Rückgabecode 0, auch mit gesetztem PYTHONSAFEPATH). Gib die Laufzeit an.
- **Prüfer mit Gegenproben:** Lass jede zentrale Filterstufe mindestens einmal absichtlich verfälscht laufen und zeige, dass der Referenzvergleich die Verfälschung erkennt. Vorbild ist `chatgpt-f2-jordan-pilot.md` §3.3. Ein Ausschluss-Banner allein genügt nicht.
- Eigener Zweig von `main`, Pull Request an `main`. Der Titel beginnt mit `codex-14-8-siebener` und nennt keine Ziffern, Zahlwörter oder Urteile. Ändere keine anderen Dateien.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben. Keine Fremdmodelle. Rechenblöcke höchstens 30 Minuten.
