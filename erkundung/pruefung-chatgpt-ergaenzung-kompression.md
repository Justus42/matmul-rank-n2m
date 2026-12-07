Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `chatgpt-ergaenzung-kompression.md`

Zwischenbericht von ChatGPT zum Auftrag `auftrag-chatgpt-ergaenzung-kompression.md`. Der Chat hing danach und wurde abgebrochen. Abgelegt unverändert (SHA-256 beginnt mit `e99862293e22d957`).

## Nachrechnung

Das Anhangskript (Koordinatentest und HK5-Kontrolle) lief aus dem Repo-Wurzelverzeichnis mit `python -I -B` und SymPy. Die Ausgabe ist zeichengleich mit dem Anhang des Berichts:

- m = 5, 6, 7, 8: Brent-Zahl 900, 1296, 1764, 2304.
- Bester Gewinn 4 für k = 1 und 9 für k = 2, jeweils mit `groups []`.
- HK5: N = 30, 20 Faktoren vom Rang eins, 5 vom Rang zwei, beide Produkte die Einheitsmatrix.

## Einordnung

1. **Der früher im Chat gemeldete Abbau 40 → 35 bei m = 8 ist nicht reproduziert.** Der Bericht sagt das selbst und legt keine JSON-Datei vor. Alle früheren Erwähnungen im Repo (LOG, Übergabe, Lesenotizen) sind entsprechend zu lesen: gemeldet, nie belegt.
2. Im Koordinatenraum bringt das Zusammenlegen nichts. Alle besten Restriktionen haben eine leere Gruppenliste. Der Gewinn ist also reines Löschen und stimmt mit den Trägertabellen von Claude Code überein (M_k = 4, 9).
3. Die Gewinnformel g = r − Σ_G h_G (§A) ist kurz und plausibel. Ich habe sie nicht Schritt für Schritt nachgeprüft. Mit Vermutung V3 aus `claudecode-traeger-deltaA0.md` steht sie nicht im Widerspruch: V3 spricht nur vom reinen Löschen.
4. Teil B ist ein Vorschlag ohne Auswertung. Der Projektortest (P = Σ c_i d_i, linearer Ausschluss über E_x, F_y) ist am F₅-Kern nicht gerechnet. Die HK5-Kontrolle zeigt nur, dass der Test im Fall Δ_A = 0 nicht falsch anschlägt.

## Folge

Offen bleiben A1/A3 außerhalb der Koordinatenrestriktionen und B5. Beide gehen als Neuvergabe an Claude Code: `erkundung/auftrag-claudecode-zusammenlegen-ergaenzung.md`.

## Nachtrag (07.12.2026, nach Pull Request 684)

Der Projektortest aus §B ist leer. Der Spann der Produkte ist (Σ E_x) ⊗ (Σ F_y), also liegt vec(P) bei vollen Summenräumen immer in H. Das hat Claude Code gezeigt (`claudecode-zusammenlegen-ergaenzung.md` §6, Lesenotiz `pruefung-claudecode-zusammenlegen-ergaenzung.md`). Punkt 4 oben ist entsprechend zu lesen.
