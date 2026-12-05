Außerhalb der Stufen, ungeprüft, kein Status.

# Rechnersuche zu Fall A in Charakteristik 2: Bericht

Auftrag: `erkundung/char2-fallA/auftrag-suche.md`. Gelesen: `CLAUDE.md`, der Auftrag, `erkundung/fable-char2/fable-char2-fallA-antwort.md` (im Folgenden F), `erkundung/fable-char2/chatgpt-42-fallA-lesung.md` (im Folgenden C42), die Dateinamen unter `versuche/`. Keine der Dateien unter `versuche/` behandelt (A*) oder Fall A in Charakteristik 2; geöffnet habe ich keine davon. Zusätzlich gelesen, als Baustein für die Positivkontrolle von Prüfer (b): `verfahren/3x2x6-r30-hk71.json` und die Feldbeschreibung in `verfahren/README.md`. Keine Subagenten, keine Fremdmodelle.

Code: `erkundung/char2-fallA/suche/`. Datenformat in `system.py`.

## 0. Ergebnis

hergeleitet (Prosa). Kein Kandidat. Beide Positivkontrollen sind bestanden: Prüfer (b) nimmt ein Verfahren der Länge 45 für ⟨3,2,9⟩ an und verwirft jede geprüfte Störung, und die Suche löst das abgeschwächte System K2 aus Zufallsstart. Bester erreichter Stand in drei Blöcken: rang(w_t) = 44 und rang(w̄_t) = 25, also s = dim(W ∩ D) = 19 von 27, über GF(4), mit Kubikenrang 10. Über GF(8) bestenfalls 44 und 27 (s = 17), über GF(16) 44 und 28 (s = 16). Block 3 hat den Bestwert aus Block 2 nicht verbessert. Die Prüfer (a) und (b) stimmen auf allen 13 gespeicherten Zuständen und auf 12 weiteren Kontrollzuständen überein.

hergeleitet (Prosa). Kleinster Körper: Über GF(2) ist (A*) leer. Dafür gebe ich in Abschnitt 1 zwei elementare Gründe. Für GF(4) konnte ich Fables Leerheitsaussage nicht nachvollziehen; dort beginnt die Suche.

## 1. Kleinster sinnvoller Körper

hergeleitet (Prosa). Bezeichnungen wie in F §3 und C42 §5: V = F³⊗F³⊗F³, W = span(w_t) ⊆ V⁴, D = {(x,0,0,x)}, P(x₀₀,x₀₁,x₁₀,x₁₁) = (x₀₀+x₁₁, x₀₁, x₁₀), ker P = D in Charakteristik 2. Gilt (S), dann ist dim(W ∩ D) = dim W − dim P(W) = 44 − 17 = 27, also D ⊆ W. Die Projektion ψ auf die Komponente (11) bildet D auf ganz V ab. Also spannen die 44 Vektoren ψ(w_t) den Raum V (Dimension 27) auf. Für t ∈ Y ist ψ(w_t) = b₀·a⊗a⊗h ∈ a⊗a⊗(a^{[2]})^⊥, ein Raum der Dimension höchstens 2, der nur vom Punkt a abhängt. Die zehn Ω-Summanden tragen höchstens 10 bei. Daraus folgt 27 ≤ 2·(Zahl der verschiedenen Punkte a_t, t ∈ Y) + 10, also braucht jede Lösung mindestens 9 verschiedene Y-Punkte in der affinen Ebene {1} × F².

hergeleitet (Prosa). Über GF(2) gibt es nur 4 affine Punkte. Also ist (A*) über GF(2) leer. Unabhängig davon verlangt (S) nach C42 §6.2 (übernommen (C42, (14))), dass die zehn Punkte n_ω = a_ω × b_ω unabhängige Bedingungen an die Kubiken stellen. Dafür braucht man zehn verschiedene Punkte in ℙ²(F); ℙ²(GF(2)) hat nur 7.

hergeleitet (Prosa). Über GF(4) greifen beide Schranken nicht: 16 affine Punkte ≥ 9, 21 Punkte in ℙ²(GF(4)) ≥ 10. Fables Aussage aus F §3, (S) sei über GF(4) leer, weil mindestens 13 verschiedene F-rationale Y-Punkte nötig seien, kann ich nicht nachvollziehen. Die Zahl 13 leite ich nicht her, und selbst 13 ≤ 16 schlösse GF(4) nicht aus. Beide Teilbedingungen sind über GF(4) einzeln erfüllbar: Kontrolle K1 (Abschnitt 3) findet über GF(4) zehn Ω-Daten mit Kubikenrang 10, und die Konstruktion `planted_y.py` gibt über GF(4) Y-Daten mit Rang 34 und 17. Das sagt nichts darüber, ob beide zusammen erfüllbar sind.

offen. Ob (A*) über GF(4) leer ist, bleibt offen. Für die Suche heißt das: Kleinster Körper, auf dem eine Suche überhaupt Lösungen haben kann, ist nach meiner Herleitung GF(4) (k = 2). Gesucht habe ich über GF(4), GF(8) und GF(16).

## 2. Die zwei Prüfer

hergeleitet (Prosa). Prüfer (a), `check_ranks.py`: baut aus den Daten von (A*) die Vektoren w_t ∈ F¹⁰⁸ und w̄_t ∈ F⁸¹ nach F §3 (Reihenfolge (00), (01), (10), (11)), prüft die Nebenbedingungen (g, h ⊥ a^{[2]} auf Y, a × b ≠ 0 auf Ω) und berechnet rang(w_t), rang(w̄_t) und den Kubikenrang. (S) gilt, wenn 10 Ω- und 34 Y-Summanden vorliegen und die Ränge 44 und 17 sind. Arithmetik: Logarithmentafeln für GF(2^k), Gauß-Elimination in numpy (`gf.py`).

hergeleitet (Prosa). Prüfer (b), `check_brent.py`: teilt keinen Code mit (a). Eigene Körpermultiplikation (Schieben und Reduzieren), eigenes Kreuzprodukt, eigene Elimination in reinem Python. Er bildet aus den Daten die 44 Produkte nach (N6): u_t = α_t (3×2, Spalten a und b₀a auf Y, a und b auf Ω), v_t = β_t (2×9, Zeilen p und q; F⁹ = F³⊗F³ mit Index 3i + j). Dann löst er für jeden der 27 Ausgabeeinträge das lineare System für die Ausgabekoeffizienten w_t und prüft alle 108 · 27 Brent-Gleichungen Σ_t u_t[i][j] v_t[j′][l] w_t[i′][l′] = [i=i′][j=j′][l=l′] durch Aufsummieren. Zusätzlich gibt er rang(u_t⊗v_t) und dim(span ∩ Zielraum) aus. Daraus folgt ein zweiter, unabhängig berechneter Wert für rang(w̄_t) (C42, (12)).

hergeleitet (Prosa). Übereinstimmung: Auf jedem geprüften Datensatz stimmen rang(w_t), rang(w̄_t) und das Urteil „(S) gilt“ beziehungsweise „gültiges Verfahren“ zwischen (a) und (b) überein (12 von 12 Datensätzen in `controls.py`: Zufallsdaten und Suchzustände mit s > 0 über GF(4), GF(8), GF(16); dazu 13 von 13 gespeicherten Zuständen in `suche/ergebnisse_suche/nachrechnung.txt`).

## 3. Positivkontrollen

hergeleitet (Prosa). Prüfer (b) mit einem bekannten Verfahren der Länge 45 für ⟨3,2,9⟩. Ich habe es gebaut (`build_hk45.py`): alle 30 Produkte von `verfahren/3x2x6-r30-hk71.json` auf den Spalten 0–5, dazu dieselbe Datei eingeschränkt auf die Spalten 0–2 (15 Produkte überleben), verschoben auf die Spalten 6–8. Die Einträge liegen in {−1, 0, 1} und werden modulo 2 gelesen. Ergebnis (`controls.py`, Ausgabe in `suche/ergebnisse_suche/controls.txt`):

| Kontrolle | Ergebnis |
|---|---|
| (b) mit gegebenen Ausgabekoeffizienten, über GF(2), GF(4), GF(8) | angenommen, 0 verletzte Gleichungen |
| (b) mit gelösten Ausgabekoeffizienten, über GF(2), GF(4), GF(8) | angenommen |
| (b) nach Störung eines Eintrags (`hk45_perturbed.json`) | verworfen, mit gegebenen und mit gelösten Koeffizienten |
| (b) nach 20 zufälligen Einzelstörungen in u, v, w | 20 von 20 verworfen |
| (a) und (b) auf 12 Zufalls- und Suchzuständen | 12 von 12 übereinstimmend |

hergeleitet (Prosa). Abgeschwächtes System für das Suchverfahren. Ich habe zwei Abschwächungen gewählt, beide sind notwendige Teilbedingungen von (S):

- K1, nur Ω mit voller Kubikenbedingung: zehn (a_ω, b_ω) mit Kubikenrang 10. Notwendig nach C42 §6.2. Trivial; zufällige Daten treffen über GF(4) nach 39, über GF(8) nach 4 Ziehungen.
- K2, nur Y: 34 Y-Summanden mit rang(w_t) = 34 und rang(w̄_t) = 17. Notwendig: Unter (S) ist W_Y ∩ D = D(𝒦) mit dim W_Y = 34 (C42, (15) und §7, übernommen), also rang(w̄_t : t ∈ Y) = 34 − 17 = 17. Diese Abschwächung prüft genau den Teil der Suche, der die meiste Arbeit macht: Y-Daten so zu finden, dass die w̄_t in einem 17-dimensionalen Raum bleiben, während die w_t unabhängig bleiben. Dass das abgeschwächte System lösbar ist, zeigt eine explizite Konstruktion (`planted_y.py`: neun Punkte, je eine Basis von X_P und zwei verschiedene Werte b₀); Prüfer (a) bestätigt Rang 34 und 17 über GF(4), GF(8), GF(16).

hergeleitet (Prosa). Ergebnis K2: Das Suchverfahren (unverändert, nur mit 0 Ω-Plätzen und Ziel s = 17) findet aus Zufallsstart über GF(8) mit Startwert 2 nach 61 s und 1857 Zügen eine Lösung; Datei `suche/ergebnisse_suche/K2_yonly_k3_seed2.json`, Prüfer (a): Rang 34 und 17. Die gefundene Lösung ist nicht die Konstruktion: Sie verteilt die 34 Summanden auf 11 Punkte (sechs mit 4, fünf mit 2 Summanden). In den Vorläufen ohne Speichern kamen drei weitere Startwerte in 150 s auf s = 15 oder 16. Die Kontrolle gilt als bestanden; die Trefferquote je Lauf ist mäßig.

## 4. Methode

hergeleitet (Prosa). Zielgröße ist s = rang(w_t) − rang(w̄_t) = dim(W ∩ D) (C42, (12)). s = 27 mit 44 Summanden ist genau (S); rang 44 folgt dann aus der Yang-Schranke und wird von Prüfer (a) ohnehin geprüft. Die Suche (`search.py`) ist eine lokale Suche mit Neustarts:

- Zustand: 10 Ω- und 34 Y-Summanden, zufällig gestartet.
- Zug: einen Summanden t entfernen und unter allen Ersatzwerten genau die bestimmen, die s gegenüber den übrigen 43 um eins erhöhen, das heißt w̄_t ∈ span(w̄ der übrigen) und w_t ∉ span(w der übrigen). Einer davon wird zufällig gewählt.
  - Y-Platz: exakt. Für jedes (a, b₀) ∈ F² × F ist w̄_t linear in (h, g) ∈ U_a × U_a (U_a = (a^{[2]})^⊥, Dimension 2). Die Bedingung ist ein lineares System in vier Unbekannten. Vorfilter mit zwei zufälligen 4×4-Determinanten, dann exakter Kern.
  - Ω-Platz: alle (a, b) ∈ F² × F³ mit a × b ≠ 0, falls q⁵ ≤ 32768 (GF(4), GF(8)), sonst eine Zufallsauswahl von 8192 (GF(16)).
- Gibt es keinen solchen Ersatz und trägt t nichts bei, wird t mit Wahrscheinlichkeit 0,3 durch einen Zufallssummanden ersetzt (Zug auf der Ebene).
- Neustart nach 3000 (GF(4)) beziehungsweise 1500 (GF(8), GF(16)) Zügen ohne neuen Bestwert des Laufs.
- Optionen ab Block 2: `--cubic` hält den Kubikenrang der zehn n_ω bei 10 (jeder Ω-Ersatz muss mit den übrigen neun unabhängig bleiben). `--freeze_omega` (Block 3) lässt die Ω-Daten nach dem Start fest und bewegt nur Y-Summanden.

hergeleitet (Prosa). Die Operatorform aus F §3 habe ich nicht als Suchraum benutzt, nur als Deutung: Unter (S) ist P(W) der Graph von L*, N* auf 𝒦. Die Suche arbeitet nur mit den Rängen aus (S), wie es Fehler 3 in C42 verlangt.

## 5. Rechenblöcke

hergeleitet (Prosa). Jeder Block lief 1770 s auf 4 Kernen, je ein Prozess pro Kern. Uhrzeiten UTC am 05.12.2026, aus `suche/ergebnisse_suche/block*_start.txt`. Angegeben ist der beste Zustand je Lauf, mit (a) und (b) nachgerechnet (`suche/ergebnisse_suche/nachrechnung.txt`).

| Block | Zeit | Einstellung | Körper, Startwert | bestes s | rang w_t | rang w̄_t | Kubikenrang |
|---|---|---|---|---|---|---|---|
| 1 | 14:37–15:07 | Grundverfahren | GF(4), 1 | 19 | 44 | 25 | 4 |
| 1 | | | GF(4), 2 | 19 | 44 | 25 | 4 |
| 1 | | | GF(8), 1 | 16 | 44 | 28 | 10 |
| 1 | | | GF(16), 1 | 16 | 44 | 28 | 10 |
| 2 | 15:07–15:36 | `--cubic` | GF(4), 3 | 19 | 44 | 25 | 10 |
| 2 | | | GF(4), 4 | 18 | 44 | 26 | 10 |
| 2 | | | GF(8), 2 | 17 | 44 | 27 | 10 |
| 2 | | | GF(16), 2 | 16 | 44 | 28 | 10 |
| 3 | 15:37–16:07 | `--cubic --freeze_omega` | GF(4), 31 | 17 | 44 | 27 | 10 |
| 3 | | `--cubic --freeze_omega` | GF(4), 32 | 17 | 44 | 27 | 10 |
| 3 | | `--cubic --freeze_omega` | GF(8), 33 | 16 | 44 | 28 | 10 |
| 3 | | `--cubic`, p_rand = 0,5 | GF(4), 34 | 19 | 44 | 25 | 10 |

hergeleitet (Prosa). Zu den Einstellungen:

- Block 1, Grundverfahren wie in Abschnitt 4. Über GF(4) kam die Suche auf s = 19, aber nur mit Kubikenrang 4. Sie nutzte also entartete Ω-Punkte, die nach C42 §6.2 keine Lösung tragen können. Der beste zulässige Wert in Block 1 ist s = 16.
- Block 2, `--cubic`: Jeder Ω-Zug und jeder Start hält den Kubikenrang der n_ω bei 10 (notwendig nach C42 (14)). Das ist eine Einschränkung auf eine notwendige Bedingung, keine Heuristik. Fortschritt gegenüber Block 1: s = 19 jetzt mit Kubikenrang 10.
- Block 3, `--freeze_omega`: Ω-Daten werden einmal je Neustart mit Kubikenrang 10 gezogen, danach bewegt die Suche nur die Y-Summanden. Das entspricht dem Vorschlag im Auftrag. Dazu ein Lauf wie Block 2 mit mehr Zügen auf der Ebene. Kein Fortschritt über s = 19.

hergeleitet (Prosa). Wo die Suche hängt, am besten Zustand von Block 2 (GF(4), Startwert 3) und am Zustand GF(8), Startwert 2: Der Y-Teil allein hat s_Y = rang(w_Y) − rang(w̄_Y) = 16 beziehungsweise 17, also fast oder ganz D(𝒦). Die Y-Punkte sind 11 verschiedene, mit 2 bis 5 Summanden je Punkt. Von den zehn Ω-Summanden liegen höchstens drei mit w̄_ω im Spann der übrigen w̄. Der Engpass ist also die Kopplung der Ω-Summanden an den Graphen P(W_Y), nicht der Y-Teil. Das passt zur Zählung in F §3 (pro ω etwa 34 Gleichungen bei 5 Parametern). Das ist eine Beobachtung an zwei Zuständen, keine Herleitung.

hergeleitet (Prosa). Rechenzeit außerhalb der drei Blöcke, der Vollständigkeit halber: Vor Block 1 liefen Funktionstests und Vorläufe der Kontrolle K2 (vier Läufe zu 150 s parallel, dazu einzelne Läufe von 20 bis 100 s auf einem Kern), zusammen etwa 6 Minuten Wanduhrzeit. Zwischen den Blöcken liefen kurze Tests der neuen Optionen (unter 30 s), am Ende die Nachrechnung und `controls.py` (unter 1 Minute). Die eigentliche Suche lief nur in den drei Blöcken.

hergeleitet (Prosa). Abbruchregel: Block 2 brachte Fortschritt beim besten zulässigen Rang (s von 16 auf 19 bei Kubikenrang 10). Block 3 brachte keinen. Die Regel „zwei Blöcke ohne Fortschritt“ hat nicht gegriffen. Beendet ist die Suche, weil die drei Blöcke verbraucht sind.

## 6. Kandidaten

hergeleitet (Prosa). Keine. Kein gespeicherter Zustand erfüllt (S); Prüfer (a) meldet `S_holds: false`, Prüfer (b) `valid_scheme: false`, bei übereinstimmenden Rängen. Die besten Zustände liegen als Daten unter `suche/ergebnisse_suche/` (`block2_k2_s3.json` und `block3_k2_s34.json` mit s = 19 und Kubikenrang 10).

## 7. Grenzen dieser Suche

hergeleitet (Prosa). Keine Lösung zu finden beweist nichts. Die Suche ist unvollständig: lokale Suche, über GF(16) mit Stichproben auf den Ω-Plätzen, und die Rechenzeit ist klein gegen den Suchraum.

offen. Ob (A*) über GF(4) leer ist (Abschnitt 1), und ob ein Suchraum, der die Operatorform oder eine Faserzerlegung fest vorgibt, weiter kommt.
