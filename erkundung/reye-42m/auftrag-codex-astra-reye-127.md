Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Codex (GPT 6.3 Astra, Reasoning medium): Reye-Kerne für ⟨4,2,m⟩ unter dem Katalog

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 15).

## Ausgangslage

Fable hat seinen Konstruktionssatz auf ⟨n,2,m⟩ übertragen (Satz A_n): Ein Kern aus ℓ Termen auf den Geraden einer Konfiguration in Pⁿ⁻¹, mit Gewichten und drei Farben, liefert bei Defekt z = 0 ein Verfahren mit 2nm − ℓ Produkten. Für n = 4 ist das räumliche Gegenstück zum Pappus-Netz die Reye-Konfiguration (12 Punkte, 16 Geraden in P³). In der Bilanz ist r = 6,5·m − e/2.

Die Katalogverfahren ⟨4,2,5⟩ mit 32, ⟨4,2,8⟩ mit 51 und ⟨4,2,11⟩ mit 70 sind solche Kerne mit e = 1, 2, 3 und ℓ = 5e + 3. Fables neuer Kern mit ℓ = 23, e = 4 gibt ⟨4,2,14⟩ mit 89 Produkten (Katalog 90). Der Begleitchat hat ihn nachgerechnet; er gilt bei Charakteristik ≠ 2, 3.

Ob das Muster ℓ = 5e + 3 weiterläuft, ist offen. Fables kurze Suchläufe fanden:

| Ziel (ℓ, e) | wäre | Katalog | bester Stand bei Fable |
|---|---|---:|---|
| (33, 6) | 127 bei m = 20 | 128 | m = 20 mit Defekt z = 1 |
| (28, 5) | 108 bei m = 17 | 109 | m = 18 mit z = 0 |
| (20, 4) | 76 bei m = 12 | 77 | m = 13 mit z = 0, oder m = 12 mit z = 2 |

Die bekannte Untergrenze ist 6m + 3 für m ≥ 8 (in Prosa, gegengelesen), also 123, 105 und 75. Ein Treffer wäre jeweils eins unter dem Katalog. Fable hält blinde Suche für aussichtslos. Geholfen haben ihm die feste Konfiguration und allgemein gewählte Gewichte, denn kleine Alphabete erzwingen zufällige Zusammenfälle und damit z > 0.

## Lies

- `erkundung/steigung-fuenf/pappus/claude/fable-pappus-p3.md`, ganz, besonders §§2–3 (Satz A_n, Fülle, Dreifachstern), §5 (Geraden und Kerne), §6 (der 89er-Kern) und §8 (Suche, gescheiterte Kandidaten)
- `erkundung/steigung-fuenf/pappus/claude/fable-pappus-p3/` (Programme `reye.py`, `kp.py`, `exact.py`, `exactp.py`, `seqgen.py`, `seqgen2.py`, `check_json.py`, `rebuild.py`; Entwürfe `kern-*-entwurf.txt`; Verfahrensdateien)
- `erkundung/steigung-fuenf/pappus/begleitchat-lesenotiz-fable-dichte-bloecke.md`, nur den letzten Nachtrag zu Fables Reye-Bericht
- nach Bedarf: `versuche/` (besonders `V-H1-hesse-superatom-suche.md`)

## Aufgabe

Finde einen Reye-Kern mit (ℓ, e) = (33, 6) und z = 0 bei m = 20, also ein Verfahren für ⟨4,2,20⟩ mit 127 Produkten. Du hast freie Hand beim Weg: gezielte Ergänzung des Kandidaten mit z = 1, andere Vielfachheiten der Geraden, Gewichte aus einer algebraischen Konstruktion statt aus Zufall, Arbeit über einem großen F_p mit anschließendem Heben nach ℚ, oder ein Bauprinzip.

Wenn 127 trägt oder sich festfährt, gilt dasselbe für (28, 5) bei m = 17 und (20, 4) bei m = 12. Erkennst du dabei ein Bauprinzip, das ℓ = 5e + 3 für alle e liefert, beschreibe es; das gäbe die Steigung 19/3. Ein Prinzip ist willkommen, aber kein Muss.

Ein Fund zählt nur als ausgeschriebenes Verfahren mit null verletzten Brent-Gleichungen.

## Rahmen

- Rechnen erwünscht, in Blöcken zu je höchstens 30 Minuten, höchstens vier. Kein Lean.
- Jedes Verfahren im Format von Fables Verfahrensdateien (`n`, `p`, `m`, `rank`, `terms` mit `alpha`, `beta`, `gamma` als Zeichenketten). Prüfe es mit Fables `check_json.py` und mit einem eigenen Prüfer, der die Datei liest, ohne den Kern zu kennen. Nenne die Primteiler der Nenner und die Charakteristiken, für die das Verfahren gilt.
- Charakteristik 2 und 3 sind nicht verlangt.
- Fables Dateien nicht ändern.
- Gescheiterte Wege und beste Defekte kommen in einen eigenen Abschnitt des Berichts, mit Kern (Geraden, Vielfachheiten, Gewichte), damit man daran weiterarbeiten kann.

## Form

Schreibe `erkundung/reye-42m/codex-astra-reye-127.md` selbst ins Repo, auf einem eigenen Branch von `main`, und öffne einen Pull Request an `main`. Der Titel enthält kein Urteil und keine Zahlen. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“ Am Anfang stehen höchstens fünf Kernaussagen, jede markiert als „hergeleitet“, „übernommen (Quelle)“, „vermutet“, „Rechnung“ oder „offen“. Programme, Ausgaben und Verfahrensdateien kommen in denselben Pull Request, unter `erkundung/reye-42m/codex-astra-reye-127/`. Keine anderen Dateien ändern.
