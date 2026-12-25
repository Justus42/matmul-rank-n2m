Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Fable, Effort high): θ ≥ 2 bei ⟨3,2,14⟩ über F₂

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies `CLAUDE.md`.

## Frage

Bei Profil 14.3 ist θ = 1 ausgeschlossen: H5 gegengelesen, H6 noch ohne Gegenlesung. Offen sind nur noch die Zweige mit θ ≥ 2:
- H4 außen (θ = 2): `erkundung/char2-allgemein/chatgpt-14-3-h4.md`, mit `opus-gegenlesung-dot-h4.md`;
- H5 bei θ = 2, 3: `chatgpt-14-3-h5.md` §§5–6;
- H6 bei θ ≥ 2: `chatgpt-14-3-h6.md` §7.

Dort ist ℰ nicht mehr zwingend binär, und es fehlt eine gemeinsame binäre Normalengerade. Opus hat in `erkundung/moonshots/claude/opus-theta-zwei-allgemein.md` zwei allgemeine Werkzeuge hergeleitet, die exakte Mehrebenen-Kontraktion (Satz KM) und den Keilquotienten (Satz Q). Ausgeschlossen hat er damit keinen Zweig. Seine Hängestelle in §6 und in `versuche/V-TZ-theta-zwei-kopplung.md`: die Lage von U_σ = U ∩ (A_F ⊗ M_σ) zum Defektspann Δ_f. Als möglichen Wiedereinstieg nennt er die Polynomnormalform vom Grad eins.

**Schließe die θ ≥ 2-Zweige von 14.3 aus, oder zeige, woran es grundsätzlich hängt.** Den Weg wählst du. Ein Satz, der mehrere Zweige oder mehrere m zugleich trifft, ist willkommen. Bei ähnlichem Aufwand ist das Allgemeinere vorzuziehen. Hochrisiko-Routen sind erlaubt.

## Rahmen

- Eingänge: (IH_14) und die Berichte zu 14.3. R₂(14) ist kein Eingang.
- Die allgemeinen Sätze stehen in `erkundung/moonshots/claude/opus-satz-k-d-allgemein.md` (gegengelesen), dazu die Kartierung `opus-kartierung-allgemein.md`.
- Lies `versuche/`, bevor du einen Ansatz beginnst, und lege gescheiterte Ansätze dort ab.

## Lieferung

- `erkundung/moonshots/claude/fable-theta-zwei.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“ Kennzeichne jede Aussage als hergeleitet, übernommen, nachgerechnet oder vermutet.
- Falls gerechnet wird, `erkundung/moonshots/claude/fable-theta-zwei/` mit POSIX-`run.sh`: Rückgabecode 0, höchstens 30 Minuten auf zwei Kernen, pip ohne geerbtes PIP_TARGET, eine absichtlich verfälschte Gegenprobe.
- Eigener Zweig, Pull Request an `main`. Der Titel beginnt mit `fable-theta-zwei` und enthält keine Ziffern, Zahlwörter oder Urteile.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben. Keine Fremdmodelle.
