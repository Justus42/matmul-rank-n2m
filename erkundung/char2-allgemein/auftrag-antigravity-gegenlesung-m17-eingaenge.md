Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Antigravity (Gemini 4 Helium, Reasoning high): Gegenlesung der Rahmen-Eingänge zum binären Abschluss bei m = 17

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Auftragsnummer `antigravity-gegenlesung-m17-eingaenge`. Lies `CLAUDE.md` (Regeln 3, 5, 6, 9, 11, 15). Jeder Rechenblock dauert höchstens 30 Minuten.

## Lage

Dots Bericht `erkundung/char2-allgemein/chatgpt-m17-f2-abschluss.md` behauptet R_{F₂}(⟨3,2,17⟩) = 84. Fables Gegenlesung `erkundung/char2-allgemein/fable-gegenlesung-m17-abschluss.md` findet keine Lücke im Kubik-Lemma und zeigt, dass Opus' Profilfilter nicht gebraucht wird. Fable nennt in §4 die Eingänge, an denen das Ergebnis noch hängt, und hat die Prosa-Eingänge nicht an der Quelle geprüft. Diese sind Gegenstand dieses Auftrags:

1. **q ≤ g + d** aus `erkundung/char2-allgemein/chatgpt-omega-defekt.md` (dazu `pruefung-chatgpt-omega-defekt.md`, eine Nachrechnung des Begleitchats).
2. **ε ≤ g + 2d, σ ≤ d + p, B + R ≤ ε + σ** im bewegten Rahmen, wie sie `erkundung/char2-allgemein/chatgpt-restprofile-9-11.md` in §0 und (1) bis (3) übernimmt, mit den Quellen, die dort genannt sind.
3. **L1, dim(S ∩ L₀) = d**, nach `erkundung/steigung-150-31/uebergabe-chatgpt.md` §4.3 (Fable hat es nachvollzogen; prüfe es unabhängig).
4. Die Arithmetik in Fables §4: Aus DIM1/DIM2, 2s ≤ g + 2d und 3n ≤ m bleibt bei (m, r) = (17, 83) kein Profil, bei r ≤ 82 auch keines. Programm `fable-gegenlesung-m17-abschluss/profil_kubik.py`.

Die Lean-Eingänge (bewegter Rahmen, DIM1/DIM2 in `SlopeDimensionsIntegrated.lean` unter `erkundung/`, Θ-Injektivität, K1, T17 im Hauptbaum) sind nicht Gegenstand; nenne aber, falls einer der Prosa-Eingänge stillschweigend mehr verlangt, als dort in Lean steht.

## Teil 1: Urteil (zuerst und vollständig)

Für jeden der vier Punkte: trägt, trägt mit Präzisierung, oder Lücke (genaue Stelle, wenn möglich Gegenbeispiel). Gilt jeder Eingang in genau der Allgemeinheit, in der Dot und Fable ihn bei m = 17 benutzen (binäre linke Faktoren, Charakteristik 2, g = d = 0 im entscheidenden Fall)? Benenne, wo F₂ oder Charakteristik 2 gebraucht wird.

## Teil 2: Was sich ergibt

Höchstens drei vermutete Punkte: neue Ideen, übersehene Werkzeuge, nächste Fragen. Keine ausgeführten Beweise.

## Lieferung

Ein Bericht `erkundung/char2-allgemein/antigravity-gegenlesung-m17-eingaenge.md`. Kennzeichne jede Aussage als hergeleitet, nachgerechnet oder übernommen. Schreibe die Datei selbst ins Repo: eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer, ohne Zahlwörter.
