Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus): Gegenlesung von Dots zwei F₂-Moonshots zur Relationsstruktur und Steigung

Auftragsnummer: `opus-gegenlesung-moonshot-f2-steigung`. Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies zuerst `CLAUDE.md`. Ändere nur deine Zieldatei.

## Gegenstand

Zwei Berichte von Dot vom 30.12. (vom Begleitchat nachgelaufen, nicht gegengelesen), beide unter `erkundung/moonshots/`:

- `chatgpt-moonshot-f2-relationsfreiheit.md` mit Ordner: Sätze A1, A2, B (freie Koeffizientenblöcke linearer Relationen und Quadriken, 3K ≤ n + 6ρ), C (Ausgaberang 3K − ρ), D (7(L + M − 3ρ) ≥ 11u), S1 (ρ = 1, L = 3 ⇒ u = 1), Zertifikat 43405·R ≥ 212259·m.
- `chatgpt-moonshot-f2-frobenius-kanalpreis.md` mit Ordner: Satz P (polarisierter Kanalpreis K ≤ 6B − 3τ + 3μ + D − u), Satz M (Moore-Normierung, Alt*: 2K ≤ 11D + 7u − 3μ), QP2*, Zertifikat 3401·R ≥ 16632·m; Gegenbeispiel zur Mehrrelations-Starrheit.

Eingänge sind gegengelesen: Quadrikpreis (`chatgpt-quadrikpreis-allgemein.md` mit `opus-gegenlesung-quadrikpreis.md`), Lemma F, #1977 (Satz NS), Fables Randtypsteigung.

Der Begleitchat hat beide ganzzahligen Identitäten unabhängig nachgerechnet (sie stimmen). Zu prüfen sind die Zeilen, die in sie eingehen.

## Teil 1: Urteil (zuerst und vollständig)

Prüfe diese Punkte. Gib je Punkt ein Urteil: trägt, trägt mit Präzisierung, trägt nicht. Bei „trägt nicht“ nenne die genaue Stelle.

- (a) A1 und A2, besonders der Schluss aus (F) und die Gleichung (A1) für den quadrat-enthaltenden Teil von P₃.
- (b) B: der Koszul-Schritt und die Injektivität (B1); die Folgerungen (B2) bis (B4).
- (c) C: Vollrang und Zeilenspann 3K − ρ.
- (d) D1, D2, D3 und Satz D (binäre Überdeckung, Pivotzählung über die sieben Normalen).
- (e) QP1/QP2 in der Form „vor Einsetzen von η₀“: Folgen sie wirklich aus §§2–3 des Quadrikpreises?
- (f) Satz P: die freie Matrixdarstellung, besonders die lineare Hebung der alternierenden Differenz, und F = 0 auf dem 3τ-Unterraum.
- (g) Satz M: Moore-Normierung, Kettendefekt s₁, τ ≥ 4B − 3P, daraus Alt*.
- (h) QP2* und die Zeilen CV2 und μ ≥ 2u − M.
- (i) S1 und das Gegenbeispiel zur Mehrrelations-Starrheit (246er): Ist das Gegenbeispiel echt (Brent geprüft) und widerlegt es nur die unbedingte Aussage?
- (j) Prüferordner: beide `run.sh` laufen lassen, Rückgabecode, Laufzeit, Referenzen gleich. Beachte: Die Generatoren laufen in `run.sh` nicht mit; die Zeugen kommen aus gespeicherten Dateien und werden Brent-geprüft.

Am Ende eine Zeile: Welche der beiden Steigungen (212259/43405, 16632/3401) trägt nach deinem Urteil relativ zu den gegengelesenen Eingängen?

## Teil 2: Was sich ergibt (höchstens drei vermutete Punkte)

Besonders: Kann einer der Sätze A2, B, C oder P offene Zweige für den Wert 70 bei m = 14 oder den Sechzehner-Satz verkürzen? Keine ausgeführten Beweise.

## Lieferung

- Datei `erkundung/moonshots/opus-gegenlesung-moonshot-f2-steigung.md`, eigener Zweig, Pull Request gegen `main`. Der Titel beginnt mit der Auftragsnummer.
- Kennzeichnung [H], [N], [Ü], [V].
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
