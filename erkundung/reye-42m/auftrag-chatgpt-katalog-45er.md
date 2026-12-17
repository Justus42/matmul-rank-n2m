Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): Katalogvergleich ⟨4,2,m⟩, zuerst der 45er bei m = 7

**Ein Ziel.** Repo: github.com/Justus42/matmul-rank-n2m (öffentlich, Stand `main`).

**Frage:** Welche Inzidenzkonfiguration steckt im Katalogverfahren ⟨2,4,7:45⟩ (AlphaEvolve, über ℤ), und lässt sich eine der Katalogkonfigurationen jenseits von Reye wie Reye zu größerem e fortsetzen?

**Lage:**
- Fable hat die Lille-Verfahren 32, 51 und 70 schon als Kerne zerlegt: `erkundung/steigung-fuenf/pappus/claude/fable-pappus-p3.md` §4, mit den Programmen `parse_lille.py` und `analyze2.py` im Ordner `fable-pappus-p3/` (die Lille-Dateien liegen nicht im Repo). Ergebnis: ℓ = 8, 13, 18 und e = 1, 2, 3. Der 32er liegt auf Reye. Der 51er besteht aus zwei 3×3-Gittern auf Quadriken mit einer gemeinsamen Geraden. Der 70er (Perminov, ternär) hat 10 Geraden durch 11 Punkte mit Gewichten eines vollständigen Vierseits.
- Nicht zerlegt ist der 45er bei m = 7. Nach r = 6,5m − e/2 hätte er e = 1 und ℓ = 11, liegt also nicht auf der Reye-Linie ℓ = 5e + 3.
- Reye-Kerne: Fable §§2–6 (Satz A_n, Bilanz, Fülle, Dreifachstern), Astras 108er (`erkundung/reye-42m/codex-astra-reye-127.md`), deine Übergabe (`erkundung/reye-42m/chatgpt-reye-127-uebergabe.md`).
- Lesenotiz: `erkundung/reye-42m/begleitchat-lesenotiz-reye.md`.

**Teilfragen:**
1. Hat der 45er die Kernform (ℓ Kernterme, 2(4m − ℓ) Paarterme mit gemeinsamer dualer Basismatrix), nach einem passenden Basiswechsel? Wenn ja: ℓ, e, D, Punkte, Geraden, Inzidenzen, Gewichte und Farben.
2. Vergleich der Konfigurationen von 45, 51 und 70 mit Reye: Teilkonfiguration, Projektion oder etwas Neues?
3. Welche dieser Konfigurationen hat eine Bilanz, die bei größerem e eine Steigung unter 108/17 erlauben würde? Gib für die beste je einen konkreten Zielkern an (ℓ, e, m, r), ohne ihn suchen zu müssen.

**Erfolg ist eines davon:**
- eine geometrische Beschreibung des 45ers als Kern, mit Prüfrechnung am Katalogverfahren;
- eine Konfiguration jenseits von Reye mit einem konkreten, besseren Zielkern;
- ein klar benanntes Hindernis, etwa: der 45er hat keine Kernform.

**Nicht verfolgen:**
- den Bud-Export und das Serendipitous Product;
- eine Suche nach 127 bei m = 20;
- Lean;
- Charakteristik 2.

**Abbruchregel:** Lässt sich nach einem ersten Durchgang am 45er keine Kernform finden, hörst du auf und berichtest, woran es hängt; die Teilfragen 2 und 3 dann nur für 51 und 70.

**Form:** Liefere das Ergebnis als Markdown-Datei (Bericht), Programme als Anhang.
- Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“
- Ergebnis zuerst, als Tabelle: Aussage, Belegart, fehlender Schritt.
- Markiere jeden Absatz als „hergeleitet“, „übernommen (Quelle)“, „gerechnet“ oder „offen“.
- Nenne die Quellen der Katalogdateien (Link, Version) und den Lesestand (Commit von `main`), und dich als Autor: OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert).
