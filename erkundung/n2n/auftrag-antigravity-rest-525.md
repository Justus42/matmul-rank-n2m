Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Antigravity (Gemini 4 Neon, Reasoning hoch): die drei letzten Zustände bei ⟨5,2,5⟩, Länge 38

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies zuerst `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11) und `versuche/`, besonders `V-S0-astra-block.md`.

## Ziel

Schließt man die letzten drei Zustände aus, folgt R(⟨5,2,5⟩) ≥ 39 über jedem Körper. Alle übrigen Zustände fallen nach Astras Rechtecklemma (`erkundung/n2n/codex-astra-werkzeug-s0.md`), das du selbst gegengelesen hast (`antigravity-gegenlesung-astra-s0.md`). Offen sind nach deiner Lesung, §3:

| ID | (ρ,l,h,δ) | Δ | γ | Restlage |
|---|---|---|---|---|
| 71 | (5,5,15,0) | 2 | 0 | κ = t = 0, Konduktor c = 0, dim R^c ≥ 8, dim R⁺ ≤ 14 |
| 75 | (5,6,17,0) | 1 | 0 | κ = 1, t = 2, c = 0, R_z nicht konstant, dim R^c = 10, dim R⁺ = 13 |
| 82 | (5,8,20,0) | 0 | 0 | nur der Zweig κ = 2, t = 5, c = 0, R_z konstant (dim 13), (STATIC38) |

Neue Ideen sind ausdrücklich erwünscht. Den Weg wählst du selbst. Mögliche Hebel:
- das Rechtecklemma auf anderen Rechtecken;
- deine Eigenwerttechnik bei 82 (R konstant);
- Hülle und Zusatzzeile bei 75;
- die Werkzeuge aus `erkundung/werkzeugregister.md` Abschnitt A in der Form für allgemeines n (`opus-werkzeuge-n2m-allgemein.md` §1).

## Material

Liegt unter `erkundung/n2n/`:
- die Restliste `opus-gegenlesung-525-rest-tv.md` §5;
- die Berichte `chatgpt-525-*.md`, besonders `chatgpt-525-rest-v.md` zu den V-Profilen;
- Astras Bericht samt Programmordner `codex-astra-werkzeug-s0/`.

## Regeln

- Höchstens zwei Ansätze je Zustand. Eine Teilantwort ist zulässig.
- Kennzeichne jede Aussage als hergeleitet, übernommen (mit Quelle), vermutet oder offen.
- Schreibe neue Lemmata vollständig aus, auch für Charakteristik 2.
- Lege gescheiterte Ansätze nach Regel 7 als eigene Datei unter `versuche/` ab.
- Keine Mails, keine Posts, keine Einreichung.

## Form

Schreibe deinen Bericht selbst als `erkundung/n2n/antigravity-rest-525.md` ins Repo, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Am Ende eine Tabelle der Zustände, die danach noch offen sind. Arbeite auf einem eigenen Branch von `main` und öffne einen Pull Request an `main`, Titel ohne Urteil. Ändere keine anderen Dateien außer der Datei unter `versuche/`.
