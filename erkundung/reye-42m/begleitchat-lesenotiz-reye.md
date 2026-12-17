Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz des Begleitchats: Reye-Kerne für ⟨4,2,m⟩

## Astra, 17.12.2026 (Pull Request 1523)

**übernommen (Quelle)** — `codex-astra-reye-127.md` (Codex, GPT 6.3 Astra, Reasoning medium). Ein Reye-Kern mit ℓ = 28, e = 5 und Defekt z = 0 gibt ⟨4,2,17⟩ mit **108** Produkten. Der Katalogwert ist 109. Astra hat den Kern nicht blind gesucht, sondern von beiden Seiten gebaut: Gewichtsräume für die Geraden und Annullatorräume für die Sterne, mit einer Streichordnung im Inzidenzgraphen. Bei m = 20 (Ziel 127) und m = 12 (Ziel 76) blieb der kleinste Defekt jeweils 1.

**gerechnet (Programm)** — Der Begleitchat hat ein eigenes Prüfprogramm geschrieben und damit alle 8 · 34 · 68 = 18 496 Brent-Koeffizienten der Datei `reye_4x2x17_r108_q.json` exakt in Brüchen nachgerechnet: 0 Verletzungen. Dasselbe gilt für die Dateien über F₅, F₇, F₁₁, F₁₃, F₁₇, F₃₇ und F₁₀₉ und für die ℚ-Datei modulo 19. Zwei Negativkontrollen schlagen an: Ein geänderter Koeffizient gibt 136 Verletzungen, ein weggelassenes Produkt 8 840. Die Nenner der ℚ-Datei haben die Primteiler 2, 3, 5, 7, 11, 13, 17, 37 und 109. Für 5 bis 109 gibt es eigene Dateien.

**hergeleitet (Prosa)** — Daraus folgt R_K(⟨4,2,17⟩) ≤ 108 in jeder Charakteristik außer 2 und 3. Die Untergrenze ist 6m + 3 = 105. Die Steigung sinkt auf 108/17 ≈ 6,3529, nach 89/14 ≈ 6,3571 (Fable) und 70/11 ≈ 6,3636 (Katalog). Das Muster ℓ = 5e + 3 trägt damit bei e = 1 bis 5.

**offen** — e = 6 (127 bei m = 20) und e = 4 bei m = 12 (76); ein Bauprinzip für alle e; die Literaturwache, die für 89 schon läuft (Gemini Deep Research), muss 108 nachträglich einschließen.
