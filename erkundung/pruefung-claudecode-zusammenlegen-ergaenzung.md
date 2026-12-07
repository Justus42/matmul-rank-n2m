Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `claudecode-zusammenlegen-ergaenzung.md` (Pull Request 684)

Bericht und Skript von Claude Code zum Auftrag `auftrag-claudecode-zusammenlegen-ergaenzung.md`, in derselben Sitzung wie die Trägertabellen. Bericht und Skript liegen im Pull Request 684, diese Notiz gehört dazu.

## Nachrechnung

Ich habe das Skript in einem frischen Auszug des Zweigs aus dem Repo-Wurzelverzeichnis mit `python3 -I -B` laufen lassen. Die Modi waren B, U und A, zusammen rund 13 Minuten. Alle drei Ausgaben stimmen bis auf Laufzeitangaben zeilengleich mit den Anhängen 1 und 2 des Berichts überein.

## Teil A: Zusammenlegen

- Für k = 1 ist g = 4 der beste Gewinn bei allen sechs Verfahren: HK5 bis HK8, s422e und hk5+hk3. Bei HK8 sind das 6946 ausgewertete Restriktionen.
- Für k = 2 ist g = 9 der beste ausgewertete Gewinn.
- **Der gemeldete Abbau 40 → 35 existiert in diesem Suchraum nicht.** Die Restriktion von ChatGPT selbst gibt g = 4.
- Die Vollständigkeit gilt nur für die Kandidatenliste. Das sagt der Bericht selbst. Kriterium (C) liefert für das Zusammenlegen keine endliche Liste.
- Für k = 2 bei m ≥ 7 ist die Ebenenliste nur reduziert.
- Zu V3: Zusammenlegen bringt den fehlenden Ω-Summanden nicht zurück. Jede gewinnbringende Gruppe besteht aus einem Ω- und zwei Y-Summanden, deren u-Vektoren zusammen Rang 2 haben (Modus U). Das Zusammenlegen ersetzt also die Löschung am Ausgang und fügt nichts hinzu.
- Die Brent-Gegenprobe läuft an allen gebauten Fällen ohne Verletzung.

## Teil B: Projektortest

1. **Der Test aus dem ChatGPT-Zwischenbericht (§B) ist leer.**
   - Der Spann der Produkte e ⊗ f ist wegen der Bilinearität (Σ E_x) ⊗ (Σ F_y).
   - vec(P) liegt deshalb in H, sobald beide Summenräume voll sind. Am Kern sind beide 13-dimensional.
   - Das Argument ist richtig. Den Vorschlag hatte ich in meiner Lesenotiz zum Zwischenbericht ohne diesen Einwand übernommen.
2. **Der iterierte Biorthogonalitätsfilter** ist eine gültige notwendige Bedingung:
   - P = CD mit Rang 13 erzwingt DC = I.
   - Jede Zeile d_i annulliert dann zwölf linear unabhängige Spalten c_j, und jede Spalte wird von zwölf unabhängigen Zeilen annulliert.
   - Spalten und Zeilen sind über F₅ endlich viele projektive Punkte. Ihre Anzahl stimmt: 43 = 1 + 7·6 für die E_x, 251 = 156 + 1 + 31 + 31 + 1 + 31 für die F_y.
   - Nach der ersten Runde bleiben 9 Spalten mit Spann 5 und eine Zeile.
   - Folge: Dieser Kern lässt sich über F₅ nicht durch 13 Rang-eins-Summanden ergänzen. Er führt also nicht unter 5m = 20.
3. **Positivkontrolle:** An HK5 modulo 5 überleben alle 20 bekannten Paare, der Spann bleibt voll bei 20. Der Filter wirft also nichts Nötiges weg.
4. Den Rahmen übernehme ich ungeprüft aus dem Zwischenbericht: die Charakterisierung über P und dass jedes c_i in einem E_x und jedes d_i in einem F_y liegt.

## Einordnung

- Die Kompressionslinie hat damit kein positives Signal:
  - kein Gewinn über reines Löschen hinaus;
  - der einzige ausgewählte Kern ist über F₅ ausgeschlossen.
- Nach der Abbruchregel vom 07.12.2026 schlage ich vor, die Linie als Versuch abzulegen. Grund: Das Zusammenlegen bringt im Kandidatenraum nichts, und der Kern ist ausgeschlossen. Offen bleiben eine Vollständigkeit über alle Restriktionen und andere Kerne oder Körper.
- Beschließen muss das Justus. Die Datei unter `versuche/` schreibt der Orchestrator oder ein Auftrag.
