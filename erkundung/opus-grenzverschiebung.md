Außerhalb der Stufen, ungeprüft, kein Status.

# Grenzverschiebung je Format: unsere Untergrenzen gegen die bekannten (Claude Code, Opus 5.5)

Auftrag: `erkundung/auftrag-opus-grenzverschiebung.md`. Skript und Tabelle: `erkundung/grenzverschiebung/grenzverschiebung.py`, `erkundung/grenzverschiebung/grenzverschiebung.csv`.

## 0. Lesestand und Abgrenzung

- Lesestand: `b694985499335e36dd7d2a50693fe78c4dd0b41a` auf `main` (Merge von Pull Request #1391). Das ist der erste Commit der Hauptlinie von `main`, der den Auftrag enthält. Die Datei kam mit `e8804d6fe7c67737755509475189d7e33022e4fd` hinzu.
- Gelesen: `CLAUDE.md`; aus `PROTOKOLL.md` nur Abschnitt 11.3; `erkundung/stand.yml` ganz; die Literaturwachen `erkundung/format-npm/chatgpt-literaturwache-445.md` und `…-stapleton-plus-eins.md` ganz; `erkundung/format-npm/sol-drittlesung-stapleton-plus-zwei.md` §2 (Schwellen); `erkundung/literatur/begleitchat-lesung-nazarov-2023.md`; `erkundung/chatgpt-katalogabgleich-ergebnisse.md`; `erkundung/format-npm/opus-gegenlesung-stapleton-kdg.md` §§0–1; die Aussage von (K-DG) in `antigravity-stapleton-potential.md`; Satz F in `erkundung/chatgpt-dimension-drei-gesamtbericht.md` (Gl. (F)); `erkundung/format-npm/lean/paket-stapleton/PlusOneStatements.lean` und `bericht.md` §E5.5; den Auftrag zu E6. Dazu Landsberg, arXiv:1206.1530v2, S. 1–2 im Original.
- Nicht gelesen: `STATUS.md` (nur der Kopf), `LOG.md`, `pruefvermerke/`, `archiv/`. Die Prüfstände stammen aus `stand.yml`. Aus dem Projektgedächtnis wurde mir nichts eingeblendet. In `versuche/` liegt nichts zu diesem Gegenstand.
- Keine Subagenten, keine Fremdmodelle. Ein Lauf des Skripts dauert unter einer Sekunde. Alle Rechnungen zusammen blieben weit unter 30 Minuten.
- Dieser Bericht vergleicht Zahlen. Er prüft keinen Beweis und setzt keinen Status. Die Liste der bekannten Schranken ist so vollständig wie die genannten Literaturwachen, nicht mehr.

## 1. Ergebnis in Kürze

Erfasst sind 410 Formate ⟨a,b,c⟩ (sortiert, 2 ≤ a ≤ b ≤ c ≤ 12, für a = 2 bis c = 20), jedes in drei Körperklassen. Für 391 Formate haben wir eine Schranke. Die 19 Formate ⟨2,2,c⟩ berührt keiner unserer Sätze.

„Bekannt“ ist das Maximum aus Literatur und Katalog, abgeschlossen unter Substitution (§2.3). Stapletons Sätze A und B sind nur beansprucht. Ich führe beide Vergleiche: einmal mit seinem Anspruch, einmal ohne. Eigene Ergebnisse sind nie „bekannt“, auch nicht B-034 im Leaps-Katalog.

| Körperklasse | unser > bekannt (inkl. Anspruch) | = | < | unser > bekannt (ohne Anspruch) | = | < |
|---|---:|---:|---:|---:|---:|---:|
| jeder Körper | 365 | 8 | 18 | 369 | 12 | 10 |
| Charakteristik 0 | 353 | 13 | 25 | 357 | 17 | 17 |
| 𝔽₂ | 365 | 16 | 10 | 372 | 9 | 10 |

Die Abstände sind klein. Gegen den Anspruch liegt keine Verbesserung über +2, ohne ihn keine über +3. Fast alle Gewinne kommen aus fünf Quellen: Yang + 1 bei a = 2, Stapleton + 1, Stapleton + 2 in (KD) und (K-DG) sowie ⟨4,2,m⟩ ≥ 6m + 3. Bekanntes ist stärker bei ⟨3,4,4⟩, ⟨4,4,4⟩, bei ⟨3,3,c⟩ und in fast quadratischen Formaten ab 8. In Charakteristik 0 kommt dazu ein Band um die Diagonale ab a = 8 (Landsberg). Die vollständige Liste steht in §5.

## 2. Vorgehen

### 2.1 Körperklassen

- **jeder Körper:** Schranken, die über jedem Körper gelten.
- **Charakteristik 0:** dazu Schranken über ℂ (Landsberg, Leaps-Katalog) und solche für Körper mit 2 ≠ 0 (B-043, `lower_ne_two`). Eine Untergrenze über ℂ gilt für jeden Körper der Charakteristik 0. Das Argument steht in der Literaturwache 445, §2.1.
- **𝔽₂:** dazu die 𝔽₂-Schranken (Wu–Peng, Tomar–Rousseau–Rudich, Tomar, Sun, Wang, Nazarov mit q = 2) und auf unserer Seite Satz F mit q = 2.

### 2.2 Bekannte Schranken

Jede Formel wird über alle Orientierungen des Formats maximiert, die ihre Voraussetzung erfüllen. Die Spalte „Lesung“ sagt, wer im Projekt die Aussage wo gesehen hat. **zweite Hand** heißt: Niemand im Projekt hat die Formel im Original gelesen. Die CSV trägt diese Markierung in `bekannt_markierung`.

| Quelle | Aussage | Klasse | Lesung |
|---|---|---|---|
| Bläser 1999, rechteckig | R(⟨ℓ,m,n⟩) ≥ ℓm + mn + ℓ − m + n − 3, n ≥ ℓ ≥ 2 | jeder | **zweite Hand** (Bläser 2003, Gl. (1); Wang 2026, §1.1) |
| Bläser 1999, quadratisch | R(⟨n,n,n⟩) ≥ ⌈5/2 n² − 3n⌉ | jeder | **zweite Hand** (Bläser 2003, Landsberg 2014) |
| Bläser 2003 | R(⟨n,m,n⟩) ≥ 2mn + 2n − m − 2, m ≥ n ≥ 3 | jeder | Satzformel im Original gesehen (LW 445) |
| Landsberg 2014, Satz 1.1 | R_ℂ(⟨n,n,m⟩) ≥ ⌈(2k+1)/(k+1)·nm + n² − (1 + 2k·C(2k,k−1))n⌉, 1 ≤ k ≤ n − 1 | Char. 0 | Original, von mir gelesen; Satz 1.1 hat keine Bedingung an m |
| Yang, Satz 2 | R(⟨n,2,m⟩) ≥ (n+2)m + n − 3, m ≥ n ≥ 4 | jeder | Original (arXiv:2609.14393v3) |
| Yang, Satz 1 | R(⟨3,2,m⟩) ≥ ⌈(24m+2)/5⌉, m ≥ 3 | jeder | Original; in der Aufzählung des Auftrags nicht genannt, aber im Leaps-Katalog (yang-2026b) |
| Tsyganov–Parkina–Samsonov–Rakhuba | R(⟨3,2,m⟩) > 24m/5 | jeder | Original, im Projekt gelesen; nie stärker als Yang, Satz 1 |
| Shitov | R(⟨2,2,m⟩) ≥ ⌈7m/2⌉ | jeder | **zweite Hand** (Yang §2; Lean-Zertifikat bei Leaps) |
| Peng–Wu | ⟨3,3,4⟩ ≥ 26, ⟨3,4,4⟩ ≥ 32, ⟨4,4,4⟩ ≥ 37 | jeder | Original (TeX, `th:main`) |
| Ivanov | ⟨3,3,3⟩ ≥ 21 | jeder | **zweite Hand** (Peng–Wu); im Auftrag nicht genannt, steht in `stand.yml` |
| Stapleton, Satz B (**Anspruch**) | R(⟨n,p,m⟩) ≥ (n+p)m + n − 2, n ≥ 4, p ≥ 3, (p−1)m ≥ n − 1 | jeder | nur Autorenbeschreibung |
| Stapleton, Satz A (**Anspruch**) | R(⟨3,3,m⟩) ≥ 6m + 1 | jeder | nur Autorenbeschreibung; aufgenommen, weil er denselben Anspruch erhebt |
| Wu–Peng | 𝔽₂: ⟨3,3,3⟩ ≥ 22, ⟨3,4,4⟩ ≥ 32, ⟨4,4,4⟩ ≥ 39 | 𝔽₂ | Abstract des Originals |
| Tomar–Rousseau–Rudich | 𝔽₂: ⟨3,3,3⟩ = 23 | 𝔽₂ | Abstract und Einleitung |
| Tomar; Sun; Wang | 𝔽₂: ⟨3,3,4⟩ ≥ 27, ⟨4,4,4⟩ ≥ 35; ⟨3,3,4⟩ ≥ 28; vier kleinere Werte | 𝔽₂ | Tomar und Sun **zweite Hand** (Peng–Wu); Wang Original |
| Nazarov 2023 | über 𝔽_q: R ≥ (n+s−1)(1 + 1/(f−1))·m, f wie in der Lesenotiz, q = 2 | 𝔽₂ | Volltext vom Begleitchat gelesen; für mich zweite Hand. Nie die beste Schranke. |
| Leaps in Bounds | Untergrenzen der Literaturspalte, Rang über ℂ | Char. 0 | Katalog, siehe unten |

**Leaps in Bounds.** Repository `github.com/daniel-munro/leaps-in-bounds`, Commit `d169b4c651c6088ded4c33d45c1d2b1f414bfd3e` (15.12.2026), Datei `literature/bounds/matmul-rank.csv`, SHA-256 `1ec050d794a784c36d99233d4fe9d9806bf404f061f74a0fa5e4154145c80033`. Lizenz: MIT, Copyright (c) 2025 Daniel Munro. LICENSE hat SHA-256 `d9cdf834…a8994`.

- Der Katalog führt nur Formate bis zur Größe 6, also 35 Formate, mit 88 Untergrenzen-Zeilen.
- Ich habe die Datei nicht abgelegt. Das Skript enthält die 88 Zeilen als Zahlentripel, mit Quelle, Commit, Prüfsumme und Lizenzvermerk im Kopf. Mit `--leaps-csv` vergleicht es sie mit einer lokalen Kopie.
- Die MIT-Lizenz erlaubt das. Nach 11.3 gehört dazu eine Zeile in `lit/LIZENZEN.md`. Diese Datei liegt außerhalb meines Auftrags, ich habe sie nicht geändert. Das ist für den Begleitchat zu entscheiden: Zeile nachtragen oder die Zahlen aus dem Skript nehmen.
- Die Zeile `jeserigk-2026` (⟨2,4,4⟩ ≥ 26) ist B-034. Sie zählt nicht als bekannt.
- Der Katalog enthält weder Peng–Wu noch Stapleton noch irgendeine Substitutionsfolge. Seine Werte sind überall höchstens so groß wie die der Formeln oben. Das Skript prüft diese Bedingung für alle Allkörper-Quellen des Katalogs.

**Nicht aufgenommen.** Eriksson (AIRR, 10.12.2026) gibt 223/46 bei Charakteristik ≠ 2 nur für Zustände mit D′ = 0. Sein 63/13 ist unser B-042. Beides liegt unter unseren Werten. Brockett–Dobkin geht nur über den Katalog ein. Randrang-Schranken (Landsberg–Ottaviani, Landsberg–Michałek) sind im Bereich schwächer als Landsberg 2014.

### 2.3 Hülle unter Substitution: die genaue Form

**Behauptung.** Über jedem Körper K gilt für u ≥ 2:

R_K(⟨u,v,w⟩) ≥ R_K(⟨u−1,v,w⟩) + max(v, w).

**Begründung.** Ein bilineares Verfahren der Länge r berechne XY, mit X vom Format u×v und Y vom Format v×w, aus Produkten α_t(X)·β_t(Y).

1. Schreibe X = [X′; x] mit letzter Zeile x ∈ K^v. Die Einschränkungen der α_t auf x (bei X′ = 0) spannen (K^v)* auf. Sonst gäbe es ein y ≠ 0 mit α_t(e_u yᵀ) = 0 für alle t. Dann wäre (e_u yᵀ)Y = 0 für alle Y, aber e_u(yᵀY) ≠ 0 für ein passendes Y.
2. Wähle v Indizes, deren Einschränkungen linear unabhängig sind. Löse die Gleichungen α_t(X) = 0 für diese Indizes nach x auf: x = L(X′) mit einer linearen Abbildung L.
3. Nach dem Einsetzen verschwinden diese v Produkte. Die ersten u − 1 Zeilen von XY sind X′Y, unabhängig von x.
4. Die übrigen r − v Produkte, als Bilinearformen in (X′, Y), berechnen also ⟨u−1,v,w⟩. Daraus folgt der Gewinn v.
5. Den Gewinn w liefern die Symmetrien des Rangs. Transposition gibt R(⟨u,v,w⟩) = R(⟨w,v,u⟩), zyklische Vertauschung gibt R(⟨w,v,u⟩) = R(⟨u,w,v⟩). Beide gelten über jedem Körper. Mit Schritt 1–4 folgt R(⟨u,w,v⟩) ≥ R(⟨u−1,w,v⟩) + w = R(⟨u−1,v,w⟩) + w.

Für sortierte Formate heißt das:

| Übergang | Gewinn |
|---|---|
| (a−1,b,c) → (a,b,c) | c |
| sort(a,b−1,c) → (a,b,c) | c |
| sort(a,b,c−1) → (a,b,c) | b |

Mehr gibt das Argument nicht her. Beim Übergang ⟨1,1,1⟩ → ⟨2,1,1⟩ ist der Gewinn genau 1. Die Form stimmt mit der Literaturwache 445, §2.2, und mit (Sub) der Literaturwache Stapleton + 1, §3.4, überein.

Das Skript schließt beide Seiten getrennt unter diesen drei Übergängen ab, als dynamisches Programm über alle sortierten Formate bis 20. Eine Mischung der Seiten würde nichts ändern: Ein Hüllenwert ist immer Startwert plus feste Gewinne. Die Substitution selbst ist im Repo nicht in Lean formalisiert. Nach meiner Suche gibt es keinen allgemeinen Substitutionssatz in `lean/` oder `erkundung/`.

### 2.4 Unsere Schranken und ihr Prüfstand

Die Prüfstände stammen aus `stand.yml`.

| Satz | Aussage (Format wie im Projekt) | Klasse | Prüfstand |
|---|---|---|---|
| B-034 | ⟨4,2,4⟩ = 26 | jeder | geprüft |
| B-035, B-038 | ⟨3,2,7⟩ = 35, ⟨3,2,8⟩ = 40 | jeder | geprüft |
| B-036, B-037 | ⟨3,2,5k+2⟩ ≥ 24k + 11 (k ≥ 1), ⟨3,2,5k+3⟩ ≥ 24k + 16 (k ≥ 2) | jeder | geprüft |
| B-039, B-041, B-042 | 83R ≥ 402m, 340R ≥ 1647m, 13R ≥ 63m | jeder | geprüft |
| B-040 | 5R ≥ 24m + 7 (m ≥ 12) | jeder | geprüft |
| B-043 | ⟨3,2,16⟩ = 79; 34R ≥ 165m; 335R ≥ 1626m bei 2 ≠ 0 | jeder; 2 ≠ 0 | geprüft |
| A₉ | ⟨3,2,9⟩ = 45 | jeder | Lean in der Erkundung |
| Yang + 1 | ⟨n,2,m⟩ ≥ (n+2)m + n − 2, m ≥ n ≥ 4 | jeder | Lean in der Erkundung |
| ⟨4,2,m⟩ | ≥ 6m + 3 ab m = 8; darin ⟨4,2,10⟩ ≥ 63 | jeder | gegengelesen |
| ⟨5,2,5⟩ | ≥ 39 | jeder | gegengelesen |
| Stapleton + 1 | ⟨n,p,m⟩ ≥ (n+p)m + n − 1, n ≥ 4, p ≥ 3, m ≥ 4, (p−1)m ≥ n − 1 | jeder | gegengelesen (Lean siehe unten) |
| Stapleton + 2 (KD) | ⟨n,p,m⟩ ≥ (n+p)m + n, m ≥ n ≥ 5, ⌊(n−1)/2⌋ + 2 ≤ p ≤ n | jeder | gegengelesen |
| Stapleton + 2 (K-DG) | dieselbe Schranke für p ≥ 4, n ≥ 5 und für p = 3, n ≥ 7, jeweils m ≥ m₀(n,p) | jeder | gegengelesen |
| ⟨4,4,5⟩ | ≥ 44 | jeder | gegengelesen |
| Satz F | ⟨3,3,m⟩ ≥ ⌈(6 + 3/(8L_q − 11))·m⌉ über 𝔽_q; bei q = 2: ⌈2097m/349⌉ | 𝔽₂ | gegengelesen |

**Schwelle m₀.** Nach der Sol-Drittlesung §2 gilt mit d = n − 1, a = p − 1:

- δ_max = max(0, ⌊d/a⌋ − a + 1),
- k_max = d + (d − 1)·δ_max,
- m₀ = max(n, ⌊k_max/a⌋ + 1).

Das Skript gibt die drei Kontrollwerte der Drittlesung wieder: m₀(15,4) = 15, m₀(16,4) = 20, m₀(7,3) = 9. Für p ≥ 4 und n ≤ 12 ist überall m₀ = n, im Bereich der Tabelle wirkt die Schwelle also nur bei p = 3. Dort ist m₀(n,3) = 9, 10, 15, 17, 24, 26 für n = 7 bis 12. Bei p = 3 trägt (K-DG) deshalb nur ⟨3,7,c⟩ ab c = 9 und ⟨3,8,c⟩ ab c = 10.

**Stapleton + 1 in Lean.** Der Endsatz `stapleton_plus_one_all` (Bereich 4 ≤ n ≤ m, p ≥ 3) steht in `PlusOneStatements.lean`. Am Lesestand ist er noch `sorry`. E1 bis E5 bauen, E6 ist vergeben. Der Lean-Bereich deckt jede sortierte Orientierung (n,p,m) = (b,a,c) mit b ≥ 4 ab. Er enthält also die günstigste Orientierung jedes Formats, auf das Stapleton + 1 überhaupt zutrifft. Die Prosa-Fassung reicht nur bei ungünstigeren Orientierungen weiter, und die ändern keinen Höchstwert. Darum führt die Tabelle Stapleton + 1 als gegengelesen und zusätzlich eine Spalte „falls E6 schließt“.

## 3. Zahl der Formate mit echter Verbesserung, je Körperklasse und Prüfstand

**Kumulativ nach Prüfstand.** Gezählt ist „unser > bekannt“. In der Spalte stehen nur die eigenen Sätze mit diesem Prüfstand oder einem besseren, jeweils mit Hülle.

| Klasse | eigene Sätze | > inkl. Anspruch | = inkl. Anspruch | > ohne Anspruch | = ohne Anspruch |
|---|---|---:|---:|---:|---:|
| jeder Körper | nur geprüft | 12 | 7 | 15 | 12 |
| jeder Körper | geprüft und Lean in der Erkundung | 165 | 205 | 365 | 13 |
| jeder Körper | dazu Stapleton + 1, falls E6 schließt | 364 | 7 | 368 | 11 |
| jeder Körper | alle, bis gegengelesen | 365 | 8 | 369 | 12 |
| Charakteristik 0 | nur geprüft | 12 | 7 | 15 | 12 |
| Charakteristik 0 | geprüft und Lean | 165 | 194 | 354 | 13 |
| Charakteristik 0 | dazu Stapleton + 1 (E6) | 353 | 6 | 357 | 10 |
| Charakteristik 0 | alle | 353 | 13 | 357 | 17 |
| 𝔽₂ | nur geprüft | 12 | 7 | 15 | 11 |
| 𝔽₂ | geprüft und Lean | 165 | 204 | 363 | 13 |
| 𝔽₂ | dazu Stapleton + 1 (E6) | 363 | 8 | 367 | 11 |
| 𝔽₂ | alle | 365 | 16 | 372 | 9 |

**Nach dem Prüfstand des besten eigenen Werts,** gegen bekannt inklusive Anspruch:

| Klasse | geprüft | Lean in der Erkundung | gegengelesen | nur Prosa |
|---|---:|---:|---:|---:|
| jeder Körper | 12 | 139 | 214 | 0 |
| Charakteristik 0 | 12 | 139 | 202 | 0 |
| 𝔽₂ | 12 | 139 | 214 | 0 |

Alle diese Verbesserungen kommen aus einem Satz, der direkt auf das Format zutrifft. Gegen den Anspruch bringt die Hülle keine zusätzliche Verbesserung. Ohne den Anspruch bringt sie in den Klassen „jeder Körper“ und Charakteristik 0 vier; in 𝔽₂ trägt dort Satz F direkt: ⟨3,3,7⟩, ⟨3,3,8⟩, ⟨3,3,9⟩ und ⟨3,3,12⟩, jeweils +1 durch B-035, B-038, A₉ und B-036, mit Substitution um +c.

**Lesehilfe:**

- Die Sprünge zwischen den Zeilen haben eine einfache Ursache. Yang + 1 liefert nach Substitution genau Stapletons beanspruchten Wert: (b+2)c + b − 2 plus (a−2)·c ergibt (a+b)c + b − 2.
- Daher bringt die Lean-Stufe im Bereich a ≥ 3 gegen die belegte Literatur +1, gegen den Anspruch nur Gleichstand. Gegen den Anspruch verbessern dort erst Stapleton + 1 und Stapleton + 2.
- Die 214 gegengelesenen Bestwerte verteilen sich so: Stapleton + 2 (KD) 114, Stapleton + 1 44, (K-DG) 41, ⟨4,2,m⟩ ≥ 6m + 3 13, ⟨5,2,5⟩ und ⟨4,4,5⟩ je 1. Satz F verbessert gegen den Anspruch kein Format. In Charakteristik 0 sind es 202, weil Landsberg zwölf (KD)-Formate abfängt.

## 4. Die zehn auffälligsten Verbesserungen

Ausgewählt in der Klasse „jeder Körper“ nach drei Regeln: größter Abstand zum Bekannten inklusive Anspruch, dann größter Abstand ohne Anspruch, dann kleinstes Format (a·b·c). Höchstens zwei Formate je Satz, damit die Liste die Breite zeigt. Ohne diese Beschränkung bestünde sie nur aus (KD)-Formaten.

| # | Format | unser Wert, Satz, Prüfstand | bekannt inkl. Anspruch | bekannt ohne Anspruch | Abstand (inkl. / ohne) | 𝔽₂ | Char. 0 |
|---|---|---|---|---|---|---|---|
| 1 | ⟨4,4,5⟩ | 44, ⟨4,4,5⟩ ≥ 44, gegengelesen | 42 Stapleton B | 41 Bläser 2003 | +2 / +3 | 43 (Wu–Peng + 4): +1 | wie jeder Körper |
| 2 | ⟨4,5,5⟩ | 50, (KD) mit (n,p,m) = (5,4,5), gegengelesen | 48 Stapleton B | 47 Yang + Subst. | +2 / +3 | 48 (Wu–Peng + 4 + 5): +2 | wie jeder Körper |
| 3 | ⟨4,5,6⟩ | 59, (KD), gegengelesen | 57 | 56 | +2 / +3 | +2 / +3 | +2 / +3 |
| 4 | ⟨3,7,9⟩ | 97, (K-DG) mit p = 3, n = 7, m₀ = 9, gegengelesen | 95 | 94 | +2 / +3 | wie jeder Körper | wie jeder Körper |
| 5 | ⟨4,7,7⟩ | 84, (K-DG), gegengelesen | 82 | 81 | +2 / +3 | wie jeder Körper | wie jeder Körper |
| 6 | ⟨2,5,5⟩ | 39, ⟨5,2,5⟩ ≥ 39, gegengelesen | 37 Yang Satz 2 | 37 | +2 / +2 | wie jeder Körper | wie jeder Körper |
| 7 | ⟨2,4,8⟩ | 51, ⟨4,2,m⟩ ≥ 6m + 3, gegengelesen | 49 Yang Satz 2 | 49 | +2 / +2 | wie jeder Körper | wie jeder Körper |
| 8 | ⟨2,4,9⟩ | 57, ⟨4,2,m⟩ ≥ 6m + 3, gegengelesen | 55 | 55 | +2 / +2 | wie jeder Körper | wie jeder Körper |
| 9 | ⟨3,4,5⟩ | 38, Stapleton + 1, gegengelesen | 37 Stapleton B | 36 Yang + Subst. | +1 / +2 | 37 (Wu–Peng + 5): +1 | wie jeder Körper |
| 10 | ⟨3,4,6⟩ | 45, Stapleton + 1, gegengelesen | 44 | 43 | +1 / +2 | wie jeder Körper | wie jeder Körper |

**Ebenso bemerkenswert, aber nach den Regeln außerhalb der Liste:**

- ⟨2,4,10⟩ ≥ 63: +2 gegen Yang, Satz 2.
- Die einzigen geprüften Verbesserungen, je +1 (§6).
- In 𝔽₂ der Fall ⟨3,3,c⟩ mit Satz F: ohne Anspruch +1 bis +3 für c = 6 bis 12, mit Anspruch Gleichstand.

## 5. Formate, in denen Bekanntes stärker ist oder gleichzieht

Das sind die Ausnahmen für die Neuheitsabgrenzung. Mit „direkt“ ist gemeint, dass einer unserer Sätze auf das Format selbst zutrifft. Mit „Hülle“ ist gemeint, dass unser Wert nur durch Substitution entsteht.

### 5.1 Jeder Körper (für 𝔽₂ gilt dieselbe Liste mit den Änderungen in §5.3)

**Bekanntes stärker, direkt:**

| Format | unser | bekannt | Quelle des bekannten Werts |
|---|---:|---:|---|
| ⟨3,4,4⟩ | 31 (S+1) | 32 | Peng–Wu; stützt sich laut `stand.yml` auf B-034 |
| ⟨4,4,4⟩ | 35 (S+1) | 37 | Peng–Wu (in 𝔽₂: 39, Wu–Peng) |
| ⟨9,9,9⟩ | 171 (KD) | 176 | Bläser 1999, quadratisch (zweite Hand) |
| ⟨10,10,10⟩ | 210 | 220 | ebenso |
| ⟨11,11,11⟩ | 253 | 270 | ebenso |
| ⟨11,11,12⟩ | 275 | 281 | Bläser 1999 an ⟨11,11,11⟩, + 11 |
| ⟨11,12,12⟩ | 288 | 293 | Bläser 1999 an ⟨11,11,11⟩, + 11 + 12; das Beispiel aus LW 445 §3.2 |
| ⟨12,12,12⟩ | 300 | 324 | Bläser 1999, quadratisch |

**Gleichstand, direkt:**

- ⟨2,3,c⟩ für c = 3, 4, 5, 6, 10, 11: unsere Steigungssätze erreichen dort nur Yang, Satz 1 bzw. Tsyganov et al.
- ⟨8,8,8⟩ = 136 (Bläser 1999, quadratisch).
- ⟨10,10,11⟩ = 230 (Bläser 1999 + 10).

**Knapp:** ⟨10,11,11⟩ liegt mit 242 nur um +1 über Bläser 1999 + Substitution (241). Dieser Abstand kommt nur aus (KD); Stapleton + 1 zieht gleich.

**Nur Hülle, ⟨3,3,c⟩.** Unser Wert ist ⟨2,3,c⟩ + c.

| Format | Lage |
|---|---|
| ⟨3,3,3⟩ | unter Ivanov (21) |
| ⟨3,3,4⟩ | unter Peng–Wu (26) |
| ⟨3,3,5⟩ bis ⟨3,3,12⟩ | 1 bis 2 unter Stapleton A (Anspruch, 6c + 1) |

Ohne den Anspruch ist es Gleichstand bei c = 5, 6, 10, 11 und +1 bei c = 7, 8, 9, 12.

### 5.2 Charakteristik 0, zusätzlich

Landsberg 2014, Satz 1.1 mit k = 1, also ⌈nm·3/2 + n² − 3n⌉ auf ⟨n,n,m⟩, schlägt oder erreicht (KD) im Band um die Diagonale ab a = 8.

| Lage | Formate |
|---|---|
| bekannt stärker | ⟨9,10,10⟩ (−5), ⟨9,11,11⟩ (−6), ⟨9,12,12⟩ (−6), ⟨10,10,11⟩ (−5), ⟨10,11,11⟩ (−11), ⟨10,11,12⟩ (−1, über Substitution), ⟨10,12,12⟩ (−12), ⟨11,11,12⟩ (−11), ⟨11,12,12⟩ (−18) und die Würfel ab 9 wie in §5.1 |
| Gleichstand | ⟨8,9,9⟩, ⟨8,10,10⟩, ⟨8,11,11⟩, ⟨8,12,12⟩, ⟨9,9,10⟩, ⟨10,10,12⟩ |

Die Literaturwache 445, §3.2, nennt dafür nur das Beispiel (12,11,12) mit 298. Der direkte Satz 1.1 auf ⟨12,12,11⟩ gibt sogar 306.

### 5.3 𝔽₂, abweichend von §5.1

- ⟨3,3,c⟩ trägt hier Satz F direkt: ⟨3,3,3⟩ 19 unter 23 (Tomar–Rousseau–Rudich), ⟨3,3,4⟩ 25 unter 28 (Sun, zweite Hand), ⟨3,3,5⟩ gleich 31 (Sun + 3).
- Für c = 6 bis 12 erreicht Satz F genau Stapleton A, 6c + 1. Ohne den Anspruch liegt er 1 bis 3 darüber. Erst ab c = 117 übertrifft Satz F Stapleton A; das liegt außerhalb der Tabelle.
- ⟨4,4,5⟩: 44 gegen 43, nur +1.
- ⟨4,4,4⟩: 35 gegen 39 (Wu–Peng).

## 6. Welche Verbesserungen schon Lean-Sätze allein tragen

Hier zählen nur Sätze mit Prüfstand geprüft (Lean im Hauptbaum) oder Lean in der Erkundung, und nur ihre direkten Werte, ohne Substitution. Das sind 165 Formate in jeder Körperklasse, alle mit a = 2, jeweils +1:

- **Geprüft, 12 Formate.** Wo mehrere Sätze denselben Wert geben, nennt die Liste alle:

  | Format | Wert | trägt |
  |---|---:|---|
  | ⟨2,3,7⟩ | 35 | B-035, B-036 |
  | ⟨2,3,8⟩ | 40 | B-038 |
  | ⟨2,3,12⟩ | 59 | B-036, B-039 bis B-043 |
  | ⟨2,3,13⟩ | 64 | B-037, B-040, B-043 |
  | ⟨2,3,14⟩ | 69 | B-040 |
  | ⟨2,3,15⟩ | 74 | B-040 |
  | ⟨2,3,16⟩ | 79 | B-040, B-043 |
  | ⟨2,3,17⟩ | 83 | B-036, B-039 bis B-043 |
  | ⟨2,3,18⟩ | 88 | B-037, B-039 bis B-043 |
  | ⟨2,3,19⟩ | 93 | B-039 bis B-043 |
  | ⟨2,3,20⟩ | 98 | B-040, B-043 |
  | ⟨2,4,4⟩ | 26 | B-034 |
- **Lean in der Erkundung:**
  - ⟨2,3,9⟩ = 45 (A₉);
  - alle ⟨2,b,c⟩ mit 4 ≤ b ≤ c ≤ 20 außer ⟨2,4,4⟩, das sind 152 Formate. Yang + 1 liegt dort genau 1 über Yang, Satz 2.
- **Mit der elementaren Substitution (§2.3, nicht in Lean):**
  - Gegen die belegte Literatur ohne Anspruch werden es 365 Formate in jeder Körperklasse (Char. 0: 354, 𝔽₂: 363).
  - Gegen Stapletons Anspruch bleibt es Gleichstand.
- **Schließt E6** (Stapleton + 1 in Lean), dann tragen Lean-Sätze mit Substitution 364 Verbesserungen gegen den Anspruch (Char. 0: 353, 𝔽₂: 363). Gegenüber allen Sätzen fehlt dann in jeder Körperklasse nur ⟨10,11,11⟩, in 𝔽₂ zusätzlich ⟨4,4,5⟩. Die Abstände von +2 über (KD), (K-DG), ⟨4,4,5⟩, ⟨5,2,5⟩ und ⟨4,2,m⟩ ≥ 6m + 3 blieben auf dem Stand gegengelesen.

## 7. Hinweise

- **Gegenproben im Skript.** Keine unserer Hüllenschranken übersteigt eine Obergrenze. Geprüft gegen drei Quellen:
  - die Obergrenzen über ℂ im Leaps-Katalog;
  - die Allkörper-Obergrenzen in `stand.yml` (`raenge`);
  - R(⟨3,2,m⟩) ≤ 5m − ⌊m/16⌋ (B-043).

  Außerdem stimmen die eingebetteten Katalogzeilen mit der Datei am genannten Commit überein, und die Literaturwache Stapleton + 1, §4, wird für ⟨3,4,5⟩, ⟨3,5,5⟩, ⟨3,5,6⟩, ⟨4,4,5⟩ und ⟨3,4,6⟩ wiedergefunden.
- **Eigene Ergebnisse auf der bekannten Seite.** Peng–Wu stützen ⟨3,4,4⟩ ≥ 32 und ⟨4,4,4⟩ ≥ 37 laut `stand.yml` auf B-034. Ich führe sie trotzdem als bekannt, denn sie sind veröffentlicht.
- **Nicht im Auftrag und nicht gezählt:**
  - 129R ≥ 626m (Lean in der Erkundung, schwächer als B-043);
  - 541R ≥ 2626m und 3874R ≥ 18807m (gegengelesen);
  - Stapleton + 3, etwa ⟨6,6,m⟩ ≥ 12m + 7 ab m = 8 (von Opus nachgerechnet).

  Die beiden Steigungen ändern für ⟨2,3,m⟩ mit m ≤ 20 keinen Wert; nachgerechnet. Stapleton + 3 würde bei ⟨6,6,c⟩ für c ≥ 8 einen weiteren Punkt bringen.
- **Grenzen des Vergleichs.** „Bekannt“ heißt: in den gelesenen Literaturwachen und im Katalog gefunden. Ein Format ohne Ausnahme in §5 ist damit nicht als neu nachgewiesen.
- **Stand der Formeln aus zweiter Hand.** Bläser 1999 (beide Sätze), Shitov, Ivanov, Tomar und Sun gehen aus zweiter Hand ein. Bläser 1999 quadratisch trägt dabei die Ausnahmen der fast quadratischen Formate in §5.1. Stapleton A und B gehen nur über die Autorenbeschreibung ein.

## 8. Dateien

- `erkundung/grenzverschiebung/grenzverschiebung.py`: das Skript. Aufruf: `python3 grenzverschiebung.py [--leaps-csv PFAD] [--stand ../stand.yml] [--out grenzverschiebung.csv]`. Es gibt die Zählungen aus §3 aus.
- `erkundung/grenzverschiebung/grenzverschiebung.csv`: 1 230 Zeilen, ein Format je Körperklasse. Die Spalten:
  - Format und Körperklasse;
  - bekannt (Wert, Quelle mit Substitutionskette, Lesung), einmal mit und einmal ohne Anspruch;
  - unser bester Wert mit Satz, Prüfstand und Herkunft (direkt oder Hülle);
  - die Differenzen;
  - unsere Werte und Differenzen für „nur geprüft“, „bis Lean“ und „bis Lean mit E6“.
