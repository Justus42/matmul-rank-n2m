Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): 14.3, H6 bei θ ≥ 2, der nichtbinäre Teil

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies `CLAUDE.md` und `versuche/`.

## Lage

Dein Bericht `opus-14-3-h6-rest.md` schließt den binären Teil von H6 bei θ ≥ 2 über Lemma R ganz aus; Antigravity liest ihn gerade gegen. Der nichtbinäre Teil ist offen, mit allen neun Labeltypen (§5).

Deine Hängestelle (§4.4) hat drei Teile:
1. Es fehlt ein Schlüsselregister des nichtbinären H6 mit tatsächlichen Labelmasken und Schlüsselwerten. Für H5 hat Dot ein solches Register in `chatgpt-14-3-h5.md` §5–6 gebaut.
2. Es fehlen P1 und P2: Farben mit β_c − w_c = 2 kommen vor, und die Ausrichtung fehlt.
3. Es fehlt die Länge.

Der skalare Filter lässt Einzelslots fast überall zu, außer bei u = 0 mit beiden Y am selben Punkt.

Dazu gibt es inzwischen:
- Dots **Einzelgruppenpreis** für erlaubte Einzelslots (`chatgpt-14-3-h4-rest.md` §2, nicht gegengelesen). Er wurde genau für den Fall gebaut, dass Einzelslots erlaubt sind: Pro erlaubtem Einzelslot besteht nur ein natives Bitmuster, also hat der Raum der Skalarformen, die nur eine Gruppe sehen, Dimension höchstens eins.
- Dots **Transporter-Bericht** (`chatgpt-14-3-h4-transporter.md`, nicht gegengelesen): vollständige U-Aufzählung mit Kanonisierung bis GL(N/H), dazu die Linearisierung der Labelgleichungen über den Farb-Koeffizienten-Transporter T.
- **Antigravitys Lemmata zu Zweifarbenrelationen** (`antigravity-saettigungsstarre.md`, gegengelesen in `erkundung/moonshots/opus-gegenlesung-starre-astra.md`).
- **Die H5-Kette** samt Präzisierungen P1–P8 (`opus-gegenlesung-h5-kette.md`).

## Ziel

Ein Ziel: **Entscheide den nichtbinären Teil von H6 bei θ ≥ 2.** Baue zuerst das fehlende Register: Schlüssel, Labelmasken, Koeffiziententypen, die Ränge h und k und die Breiten β, w. Kläre dann, wo P1 und P2 gelten oder wodurch sie zu ersetzen sind. Wende danach die Werkzeuge an. Ergebnis je Lage: ausgeschlossen oder ein kleineres Restregister mit genauer Stelle. Aus einer Suchgrenze folgt kein Ausschluss. Hochrisiko-Routen sind erlaubt.

Eingänge: (IH_14) und die Berichte zu 14.3. R₂(14) ist kein Eingang.

**Abbruchregel:** Gibt es bei einer Lage nach drei Ansätzen keinen Fortschritt, benenne die Hängestelle, lege den Ansatz unter `versuche/` ab und geh zur nächsten.

## Lieferung

- `erkundung/char2-allgemein/opus-14-3-h6-nichtbinaer.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“ Kennzeichne jede Aussage als hergeleitet, übernommen, nachgerechnet oder vermutet.
- Falls gerechnet wird: `erkundung/char2-allgemein/opus-14-3-h6-nichtbinaer/` mit POSIX-`run.sh`. Bedingungen: Rückgabecode 0, höchstens 30 Minuten auf zwei Kernen, pip ohne geerbtes PIP_TARGET, eine absichtlich verfälschte Gegenprobe. Der Prüfer vergleicht seine Ausgabe selbst mit der Referenz.
- Eigener Zweig, Pull Request an `main`. Der Titel beginnt mit `opus-14-3-h6-nichtbinaer` und enthält keine Ziffern, Zahlwörter oder Urteile.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben. Keine Fremdmodelle.
