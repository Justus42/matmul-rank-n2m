Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5): Prüfung des Rangkatalogs `raenge` in `erkundung/stand.yml`

Repo: github.com/Justus42/matmul-rank-n2m, Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 9, 11).

## Gegenstand

Den Abschnitt `raenge` am Ende von `erkundung/stand.yml` hat der Begleitchat als Entwurf angelegt (42 Einträge, Format im Dateikopf). Er speist eine Rangübersicht im Dashboard. Jede Zahl muss stimmen.

## Aufgaben

1. **Projektwerte:** Prüfe jede untere Schranke mit Marke `geprueft`, `lean` oder `gegengelesen` gegen ihre Fundstelle: `STATUS.md`, `pruefvermerke/`, die Lean-Sätze unter `erkundung/n2n/lean/` und `lean/`, die Ergebnisliste in `stand.yml` und die Landkarte. Rechne die Formeln nach, zum Beispiel ⌈165m/34⌉ bei ⟨3,2,m⟩ für m = 3, …, 11, (n + 2)m + n − 2 und n² + 3n − 2. Stimmt die Körperbedingung?
2. **Literaturwerte (Marke `literatur`):** Prüfe jeden Wert samt Körperbedingung an einer Quelle, die du selbst öffnest. Dazu gehören Hopcroft–Kerr ⌈(3nm + max(n,m))/2⌉, die Katalogwerte aus `erkundung/n2n/opus-familie-4m-yang2.md` §3, Winograd und Alekseev für ⟨2,2,2⟩ und ⟨2,2,3⟩, Ivanov und Laderman für ⟨3,3,3⟩, Peng–Wu und Smirnov für ⟨3,3,4⟩ und ⟨3,4,4⟩ sowie ⟨4,4,4⟩. Gilt eine Untergrenze aus der Literatur wirklich über jedem Körper? Gilt eine Obergrenze wirklich im genannten Körper (etwa Smirnov nur über ℚ oder ℂ)? Wo du keine Quelle findest, schlage `oben` oder `unten` zu streichen vor.
3. **Lücken:** Fehlen Formate, die das Projekt mit einem eigenen Ergebnis berührt? Gibt es bessere bekannte Obergrenzen bei ⟨5,2,m⟩ für m = 6, 7, 8 als 8m (Lille, AlphaEvolve)?

## Form

Datei `erkundung/opus-pruefung-raenge.md`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Eine Tabelle: Eintrag `id`, Befund (stimmt / falsch / unbelegt), Korrektur mit Quelle. Ändere `stand.yml` **nicht**; die Korrekturen trägt der Begleitchat ein. Rechnen und Web-Abrufe erlaubt, ein Block von höchstens 30 Minuten. Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil. Keine Änderung an anderen Dateien.
