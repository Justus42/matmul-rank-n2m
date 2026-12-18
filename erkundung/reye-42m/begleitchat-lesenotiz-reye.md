Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz des Begleitchats: Reye-Kerne für ⟨4,2,m⟩

## Astra, 17.12.2026 (Pull Request 1523)

**übernommen (Quelle)** — `codex-astra-reye-127.md` (Codex, GPT 6.3 Astra, Reasoning medium). Ein Reye-Kern mit ℓ = 28, e = 5 und Defekt z = 0 gibt ⟨4,2,17⟩ mit **108** Produkten. Der Katalogwert ist 109. Astra hat den Kern nicht blind gesucht, sondern von beiden Seiten gebaut: Gewichtsräume für die Geraden und Annullatorräume für die Sterne, mit einer Streichordnung im Inzidenzgraphen. Bei m = 20 (Ziel 127) und m = 12 (Ziel 76) blieb der kleinste Defekt jeweils 1.

**gerechnet (Programm)** — Der Begleitchat hat ein eigenes Prüfprogramm geschrieben und damit alle 8 · 34 · 68 = 18 496 Brent-Koeffizienten der Datei `reye_4x2x17_r108_q.json` exakt in Brüchen nachgerechnet: 0 Verletzungen. Dasselbe gilt für die Dateien über F₅, F₇, F₁₁, F₁₃, F₁₇, F₃₇ und F₁₀₉ und für die ℚ-Datei modulo 19. Zwei Negativkontrollen schlagen an: Ein geänderter Koeffizient gibt 136 Verletzungen, ein weggelassenes Produkt 8 840. Die Nenner der ℚ-Datei haben die Primteiler 2, 3, 5, 7, 11, 13, 17, 37 und 109. Für 5 bis 109 gibt es eigene Dateien.

**hergeleitet (Prosa)** — Daraus folgt R_K(⟨4,2,17⟩) ≤ 108 in jeder Charakteristik außer 2 und 3. Die Untergrenze ist 6m + 3 = 105. Die Steigung sinkt auf 108/17 ≈ 6,3529, nach 89/14 ≈ 6,3571 (Fable) und 70/11 ≈ 6,3636 (Katalog). Das Muster ℓ = 5e + 3 trägt damit bei e = 1 bis 5.

**offen** — e = 6 (127 bei m = 20) und e = 4 bei m = 12 (76); ein Bauprinzip für alle e; die Literaturwache, die für 89 schon läuft (Gemini Deep Research), muss 108 nachträglich einschließen.

## Nachtrag 17.12.2026, 22:30: Literaturwache (Gemini Deep Research), Dots Übergabe zu 127, Ideen

**übernommen (Quelle)** — `erkundung/literatur/gemini-dr-reye-42m.pdf`. Ein Verfahren mit höchstens 89 Produkten für ⟨4,2,14⟩ fand Gemini in keinem geprüften Katalog oder Preprint: weder bei Lille, Perminov, Left to Beat, MMC und AlphaTensor/AlphaEvolve noch in der Flip-Graph-, SAT- und CP-Literatur bis Dezember 2026. Überall steht 90 (über ℤ_T). Auch eine Steigung unter 70/11 ist nirgends belegt. Die Methode (Inzidenzkonfigurationen mit Kerntermen und Rang-1-Ergänzung) kommt außerhalb des Projekts nicht vor. Der nächste Verwandte ist Chiantini–Ikenmeyer–Landsberg–Ottaviani (Strassen als Punkt-Geraden-Konfiguration in P³). Die Katalogverfahren werden nirgends geometrisch erklärt. Nicht zeilenweise gelesen hat Gemini:
- das Manifest von ZortexHQ,
- `COVERAGE.md` von MMC,
- `RESULTS_TABLE.md` von fmm-oblique-records,
- `schemes/README.md` von cloudroom-math. Das betrifft ⟨4,2,m⟩ mit 17 ≤ m ≤ 32, also auch 108 bei m = 17.

Nach Justus' Regel ist das eine Wache für die laufende Forschung. Vor einer Einreichung folgt eine eigene Wache durch ChatGPT, und die muss diese vier Listen zeilenweise prüfen.

**hergeleitet (Prosa)** — Geminis Typ-Polynom-Befund (ℓ = 2nm − r Terme vom Typ X²Z², keine Mischterme, gerade Vielfachheiten) ist nicht neu für das Projekt. Fable hat die Lille-Verfahren 32, 51 und 70 schon in `fable-pappus-p3.md` §4 als Kerne zerlegt, mit ℓ = 8, 13, 18 und e = 1, 2, 3. Neu ist nur der Hinweis auf ⟨2,4,7:45⟩. Mit r = 6,5m − e/2 hat er e = 1 und ℓ = 11. Er ist also ein Kern mit e = 1 bei m = 7 und liegt damit nicht auf der Reye-Linie ℓ = 5e + 3. Außerdem liegen nach Fable §4 weder der 51er noch der 70er auf Reye: Der 51er besteht aus zwei 3×3-Gittern auf Quadriken, der 70er hat 10 Geraden durch 11 Punkte mit den Gewichten eines vollständigen Vierseits. Es gibt im Katalog also schon Konfigurationen jenseits von Reye.

**gerechnet (Programm)** — Dots Spurtest am rationalen 89er ist nachgerechnet. Mit X_t = α_t β_t γ_tᵀ gilt Tr X₁ = 2, Tr X₂₆ = 1 und Tr(X₁X₂₆) = 19/1470 = 19/(2·3·5·7²). Nach Moran–Schwartz–Yuan heißt das: Dieses konkrete Schema wird durch gemeinsame Basiswechsel und Termskalierung weder bei 2 noch bei 3 ganzzahlig. Ein anderes 89er-Schema bleibt möglich.

**übernommen (Quelle)** — `chatgpt-reye-127-uebergabe.md` (Dot). Dot hat die acht 108er-Dateien unabhängig geprüft, alle mit 0 Verletzungen. Neu sind:
- eine Kürzungsbarriere: Bei ausgeglichenen Reye-Kernen sind höchstens zwei geradenweise Kürzungen möglich (Prosa, §2);
- ein Einrichtungsfilter mit 48 Dreiecken und 64 Sechsermustern (gerechnet über F₁₀₀₀₇).

Die drei 131er von Astra bestehen den Filter. Ein 127er ist nicht gefunden. Dots Empfehlung: archivieren, §2 später gegenlesen lassen.

**Einschätzung des Begleitchats zu den Ideen** (`gemini-ideen.md`), im Einklang mit Dot:
- Der Katalogvergleich lohnt sich, aber in engerem Zuschnitt als bei Gemini. 32, 51 und 70 sind schon zerlegt. Offen sind der 45er bei m = 7 und die Frage, welche der vorhandenen Konfigurationen sich wie Reye zu größerem e fortsetzen lässt.
- Den Bud-Export erst danach, an einem Zielformat.
- Hasse–Schmidt: Dots Einwand trägt. Eine Hyperableitung schafft keine Unabhängigkeit, wo schon eine Produktrelation besteht (z·z³ = (z²)²). Prüfen sollte man zuerst Hypothese und Rangschritt des quadratischen Preises in Charakteristik 2, nicht Lean umbauen. Der Punkt kommt in die gebündelte Gegenlesung.
- Critical Pairs nach Mirandola–Zémor: erst, wenn die Product-MDS-Voraussetzungen für unser Profil nachgewiesen sind.
- CILO nur als historischer Kontext.

## Nachtrag 17.12.2026, 22:45: Katalogvergleich, der 45er (Dot)

**übernommen (Quelle)** — `chatgpt-katalog-45er.md`. Dot hat die Lille-Dateien geladen (SHA-256 stehen im Bericht) und ausgewertet:
- Der 45er bei m = 7 ist nach einem Vorzeichenwechsel der inneren Basis wörtlich eine Satz-A-Ergänzung: 11 Kernterme und 17 Paare mit ℓ = 11 und e = 1. Die Kerne liegen auf 10 geometrischen Geraden durch 14 Punkte. Der einzige globale Gewichtskanal trägt ein 3×3-Gitter auf einer glatten Quadrik.
- Der 51er besteht aus zwei Quadrikgittern außerhalb von Reye.
- Die 11 Punkte des 70ers sind projektiv Reye minus einen Punkt.
- Lehre: Beim 45er und 51er reicht ein globaler Gewichtsvektor nicht. Lokal ist D = 16 und rk R = 15, global nur 9 und 8. Eine Suche, die nur Einschränkungen eines globalen Gewichtsvektors zulässt, hätte den 45er nicht gefunden.
- Zielkern für die Gitterlinie: (ℓ, e, m, r) = (38, 7, 23, 146), Steigung 146/23 ≈ 6,348 < 108/17. Das ist ein Bilanzziel, kein Kandidat.

**gerechnet (Hand)** — Die Bilanz des Zielkerns stimmt: m = (2ℓ − e)/3 = 23 und r = 8m − ℓ = 146. Das Kriterium r/m < 108/17 ⟺ ℓ/e < 28/5 folgt aus r/m = 8 − 3ℓ/(2ℓ − e). Die Katalogdateien und Dots Programme hat der Begleitchat nicht nachgerechnet; das Netz hier erreicht die Lille-Seite nicht.

**Folge:** Konfigurationen jenseits von Reye gibt es, Quadrikgitter. Sie lohnen sich aber nur mit lokalen Mehrrelationen, nicht durch bloßes Aneinanderhängen (ℓ/e ≥ 6). Der nächste konstruktive Schritt wäre ein Kern mit überlappenden Gittern und lokalen Relationen.

## Nachtrag 18.12.2026, 06:30: Bud-Export (Astra, Pull Request 1534)

**übernommen (Quelle)** — `codex-astra-bud-export.md` (Codex, GPT 6.3 Astra):
- Ein Satz-A-Paar teilt den vollständigen Ausgabefaktor nur, wenn seine Korrektur verschwindet. Geminis „automatische Buds“ gibt es also nicht.
- Nutzbar sind dagegen Klassen gleicher linker Faktoren über Paargrenzen hinweg und im Kern, etwa im 89er Klassengrößen 8, 13, 13, 4.
- Mit Perminovs Serendipitous Product entstehen daraus neun ausgeschriebene Verfahren unter den Lille-Werten:

| Format | Länge | Lille | aus | gilt |
|---|---:|---:|---|---|
| ⟨6,4,15⟩ | 260 | 261 | ⟨3,2,15:74⟩ | jeder Körper außer F₂ (q und f2t) |
| ⟨6,4,17⟩ | 295 | 298 | ⟨3,2,17:84⟩ über F₂ | Charakteristik 2 |
| ⟨12,4,17⟩ | 555 | 556 | ⟨4,2,17:108⟩ | Charakteristik ∉ {2, 3, 5, 7, 11, 13, 17, 37, 109} |
| ⟨12,4,28⟩ | 898 | 900 | ⟨4,2,14:89⟩ | Charakteristik ∉ {2, 3, 5, 7, 13} |
| ⟨9,4,30⟩ | 740 | 748 | ⟨3,2,15:74⟩ | jeder Körper außer F₂ |
| ⟨9,4,32⟩ | 793 | 796 | ⟨3,2,16:79⟩ | jeder Körper außer F₂ |
| ⟨12,4,30⟩ | 954 | 960 | ⟨3,2,15:74⟩ | Charakteristik ∉ {2, 3, 5, 7} |
| ⟨12,4,32⟩ | 1018 | 1020 | ⟨3,2,16:79⟩ | Charakteristik ∉ {2, 3, 5, 7} |
| ⟨16,4,32⟩ | 1312 | 1318 | ⟨4,2,8:51⟩ (Fable) | Charakteristik ∉ {2, 3, 5, 7} |

**gerechnet (Programm)** — Der Begleitchat hat ein eigenes Prüfprogramm geschrieben, das nur die Dateien liest, und damit alle zwölf Dateien exakt geprüft: ganzzahlig, für f2t in F₂[t] mit Carry-less-Multiplikation, für gf2 mit XOR. Jede Datei hat 0 Verletzungen, bis zu 4 194 304 Gleichungen je Datei. Negativkontrollen: Ein geänderter Eintrag ergibt je 224 bis 8 840 Verletzungen. Die Katalogwerte (Lille, Perminov) hat der Begleitchat nicht nachgesehen, weil die Seiten hier nicht erreichbar sind.

**Einordnung:** Das Verfahren ist Perminovs Methode; neu sind die Eingänge, also die Pappus- und Reye-Bausteine. Die Werte sind gerechnet, aber noch ohne Literaturwache. Einige Ziele (⟨9,4,30⟩, ⟨16,4,32⟩) liegen in Bereichen, die Sammlungen wie cloudroom-math oder fmm-oblique-records abdecken könnten.

## Nachtrag 18.12.2026, 07:45: M2 Gitterkern (Astra)

**übernommen (Quelle)** — `../moonshots/codex-astra-m2-gitterkern.md` (#1547). Kein Kern unter 108/17. Neu ist ein Hindernis: Vollständige Gitterkanäle (sechs Terme, Doppelmarken, K₃,₃) teilen keinen Term, also ℓ ≥ 6e für Kerne aus solchen Kanälen. Lokale Zusatzrelationen bringen den Defekt bis auf eins, nicht auf null.

**gerechnet (Begleitchat)** — die zwei Kontrollverfahren ⟨4,2,8⟩ mit 51 Termen mit eigenem Prüfer (0 Verletzungen mod 10007). Das Trägerargument ist nicht gegengelesen.

**offen** — Gewichte mit größeren Trägern oder mehrfach belegten Marken; andere globale Ausgangsräume.

## Nachtrag 18.12.2026, 11:50: Literaturwache obere Seite (Gemini DR)

**übernommen (Quelle)** — `../story/gemini-dr-literaturwache-obere-seite.pdf`: 108 und 89 bleiben ohne besseren Fund. Von den Bud-Werten ist 898 übertroffen (895), 954 nur gleichauf, und 1312 wäre nach Geminis Anwendung von Perminovs Gleichung (6) schon durch 1302 unterboten. Sechs Bud-Formate bleiben ungeschlagen, aber fünf Quellen konnten nicht vollständig gelesen werden.

**offen** — ob 1302 tatsächlich aus Perminovs Formel folgt (Bud-Zerlegung prüfen); maßgebliche Wache vor einer Einreichung durch ChatGPT mit den fünf Prüflücken.
