Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): 14.3 mit θ ≥ 1, die übrigen Zweige mit Dots Sätzen A und B

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies zuerst `CLAUDE.md` und `versuche/`.

## Lage

Dot hat in `erkundung/char2-allgemein/chatgpt-14-3-acht.md` zwei Sätze von Hand hergeleitet. Beide sind nicht gegengelesen; eine Gegenlesung läuft parallel.
- **Satz A (Normalendirektheit):** Unter vollem Normalenspann und Σ dim M_{c,R} ≤ 6a sind alle Farb-Punkt-Hüllen direkt.
- **Satz B (Punktpreis):** Σ_q dim Z_{p,q} ≤ 2 dim M_{c,p} je Farbe und Punkt.

Damit fallen H2 (b) bei β = (6, 9, 9) und H3b bei (9, 8, 6) und (11, 6, 6).

Offen sind nach `opus-14-3-h3.md` und `opus-14-3-kappa.md` noch:
- H2 (b) {7, 8, 9} und {7, 7, 10} (h3 §5);
- H3a mit κ_out ≥ 10 oder ε = 1;
- H4 (θ = 2: h = 5, h = 6, ein Ω verlässt L);
- H5 (π′ = 3);
- H6 (π′ = 1, 2).

## Ziel

Ein Ziel: **Wende die Sätze A und B auf diese Zweige an und entscheide so viele wie möglich.** Fang mit H2 (b) {7, 8, 9} und {7, 7, 10} an. Dort sagt Dot selbst (§5.2 Reichweite), dass bei einer Farbe mit Budget ≤ 7 schon O ≤ 14 gilt.

Weitere Vorgaben:
- Prüfe in jedem Zweig zuerst die Voraussetzungen:
  - Spannen die Normalen ganz A*⊗M?
  - Gilt die Budgetsumme ≤ 6a?
  - Enthalten die Hüllen nur R⊗R⊗M_{c,R}?
  - Ist α injektiv, auch bei α = 0?
- Wo eine Voraussetzung fehlt, nenne sie genau.
- Für jeden Zweig gibt es ein Ergebnis: ausgeschlossen oder offen, mit der Stelle.
- Eingänge: (IH_14), deine Berichte zu 14.3 und Dots Bericht. Hängt ein Ausschluss an Satz A oder B, kennzeichne ihn so; die Gegenlesung kommt getrennt. R₂(14) ist kein Eingang.
- Prüfe am Ende kurz, ob die Sätze auch bei 13.3 und 15.3 (Klasse θ ≥ 1) unmittelbar greifen. Eine Einordnung genügt.

**Abbruchregel:** Gibt es bei einem Zweig nach drei Ansätzen keinen Fortschritt, geh zum nächsten.

## Lieferung

- Genau eine Datei `erkundung/char2-allgemein/opus-14-3-normalen.md` mit Tafel. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“
- Rechnest du etwas, kommt ein gleichnamiger Ordner mit POSIX-`run.sh` dazu:
  - Rückgabecode 0, auch mit PYTHONSAFEPATH;
  - pip, falls nötig, ohne geerbtes `PIP_TARGET`;
  - mit Gegenproben.
- Eigener Zweig, Pull Request an `main`. Der Titel beginnt mit `opus-14-3-normalen` und enthält keine Ziffern, Zahlwörter oder Urteile.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
- Keine Fremdmodelle. Rechenblöcke dauern höchstens 30 Minuten.
