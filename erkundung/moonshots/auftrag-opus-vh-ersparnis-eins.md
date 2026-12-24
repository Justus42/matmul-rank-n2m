Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): Vermutung (V-h) bei Ersparnis eins

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies zuerst `CLAUDE.md`, dann `versuche/V-SZ-sechzehner-satz.md` und `versuche/V-SS-sechzehner-schlupf.md`.

## Frage

Fables Vermutung (V-h) aus `erkundung/moonshots/claude/fable-sechzehner-satz.md` §7 lautet h* ≥ 2k für jedes binäre Verfahren. Fable hat sie im straffen, punktdirekten Fall gezeigt, (5) in §3. Hier geht es nur um **k = 1, m ≤ 15**. Gefragt ist also h* ≥ 2 für jedes binäre Verfahren der Länge 5m − 1.

## Warum

Nach `erkundung/lean-machbarkeit/opus-f2-lean-plan-zwei.md` (§0, Kurzantwort 9) liegen E₁₁ und C₁₂ ganz in der Klasse θ ≥ 1. Der teuerste Lean-Posten der 60 ist C₁₂ mit 17 bis 30 Sitzungen. Gilt h* ≥ 2 bei k = 1, entfallen die Profile mit h* ≤ 1: E₁₁, C₁₂, 14.7, 14.8, 15.9 und 15.10. Übrig blieben 13.3, 14.3 und 15.3.

## Lage

- Gegengelesen (`erkundung/moonshots/antigravity-gegenlesung-straff.md`): Bei k = 1 und m ≤ 15 ist g = 0. Jedes Verfahren hat dann eine straffe Basis desselben Spanns, oder es liegt in der Klasse θ ≥ 1 (S1 bis S4 in `opus-sechzehner-schlupf.md`). Der straffe Fall ist ganz ausgeschlossen.
- Es bleibt also: **h* ≥ 2 in der Klasse θ ≥ 1** (g = 0, σ₁ ≥ θ ≥ 1, |Ω| ≥ m + 2). Dafür kannst du auch (IH_m) als Induktionsvoraussetzung benutzen.
- Werkzeuge:
  - die Rahmenidentität θ + σ₃ = g + u + d_Ω + q (`opus-sechzehner-theta-karte.md` T1, T2);
  - Fables Aussage C mit ihrer Hängestelle (T2 nur straff, `V-SS` Weg 1);
  - Dots Flaggenpreis P3 und 4D_G + 3e_tot ≥ 24k (`erkundung/char2-allgemein/chatgpt-sechzehner-flaggenpilot.md`).
- Die Profile mit h* ≤ 1 und ihre Daten stehen in `erkundung/char2-allgemein/chatgpt-f2-architektur.md` §1.1.

## Ziel

Ein Ziel: **h* ≥ 2 bei k = 1, m ≤ 15 in der Klasse θ ≥ 1**, oder ein Teilsatz, der möglichst viele der sechs Profile mit h* ≤ 1 ausschließt.
- Für jedes der sechs Profile: ausgeschlossen, mit Herleitung, oder offen, mit der genauen Hängestelle.
- Unwahrscheinlichere Wege sind erwünscht, wenn du sie begründest.
- Die Werte R₂(m) = 5m für m ≥ 10 und die Fallanalysen dahinter sind **keine** Eingänge. Benutze also nicht die vorhandenen Ausschlüsse von E₁₁, C₁₂ und 14.7.

**Abbruchregel:** Gibt es auf einem Weg nach drei Ansätzen keinen Fortschritt, beende ihn und benenne die Hängestelle. Leg gescheiterte Wege unter `versuche/` ab.

## Lieferung

- Genau eine Datei `erkundung/moonshots/claude/opus-vh-ersparnis-eins.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“ Am Anfang eine Tafel mit Aussage, Geltung und Belegart.
- Bei Rechnungen dazu ein gleichnamiger Ordner mit POSIX-`run.sh` (Rückgabecode 0, auch mit PYTHONSAFEPATH), Referenz und Gegenproben.
- Eigener Zweig von `main`, Pull Request an `main`. Der Titel beginnt mit `opus-vh-ersparnis-eins` und nennt keine Ziffern, Zahlwörter oder Urteile.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben. Keine Fremdmodelle. Rechenblöcke höchstens 30 Minuten.
