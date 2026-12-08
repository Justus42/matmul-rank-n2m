Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `opus-gegenlesung-a9-saettigung.md` (Pull Request 701)

Gegenlesung von Claude Opus in Claude Code zu `chatgpt-a9-saettigung.md`, Auftrag `auftrag-opus-gegenlesung-a9-saettigung.md`.

## Ergebnis

- **Alle sieben Kontrollpunkte tragen**, unter den übernommenen Eingängen: Sätze A und B, (G1) bis (G7), C2 bis C16.
- Die Matrizen und die Determinante (S6) hat Opus mit sympy nachgerechnet. Die Nichtkommutativität bei Typ III sieht man direkt am Kommutatoreintrag βt + v ≠ 0.
- Die Zählung (S16) bis (S18) trägt. In §4 sind es bei gesättigtem β₀ sogar mindestens sieben nichtgute Klassen; ChatGPT schreibt sechs, das ist richtig, aber nicht scharf.
- Korrekturen betreffen nur die Darstellung:
  - Die Normierung a_{L,0} = 1 in (S7) ausdrücklich nennen.
  - (G8) gilt bei Typ II nur in der Fassung mit linker Eigenzeile.
  - Den Wechsel der Linearform l im Zusatz zu §2.2 benennen.
  - Doppelt belegte Buchstaben auflösen.
- Offenlegung: Opus hat mehr gelesen als die Positivliste und die Namen der `pruefung-*`-Dateien im Listing gesehen, keine davon geöffnet. Beides steht in der Datei.

## Nachrechnung

Das sympy-Skript aus dem Anhang lief mit `python -I -B`, die Ausgabe stimmt zeilengleich (42 Zeilen).

## Einordnung

Die Sättigungsaussagen zu A₉ sind jetzt von zwei Anbietern gelesen, ChatGPT als Autor und Opus als Gegenleser. Offen bleibt die Realisierbarkeit des nichtskalaren Profils mit mindestens zwei nichtkommutierenden Zweierblöcken (SÄ §5).
