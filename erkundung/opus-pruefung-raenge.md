Außerhalb der Stufen, ungeprüft, kein Status.

# Prüfung des Rangkatalogs `raenge` in `erkundung/stand.yml`

Auftrag: `erkundung/auftrag-opus-pruefung-raenge.md`. Lesestand ist `d1afc254873dd409f04d08dcd0d01f8269b94958` („Rangkatalog raenge in stand.yml, Pruefauftrag“). Das ist der erste Commit auf `main`, der die Auftragsdatei enthält. Die Spitze von `main` beim Lesen war `7e96253`. `stand.yml` ist nicht geändert.

Gelesen habe ich `CLAUDE.md`, den Auftrag, `stand.yml` (Kopf, `ergebnisse`, `raenge`), die Tabelle in `STATUS.md` (B-033 bis B-043), `lean/MatMulRank/ChallengePappus.lean`, die Satzköpfe in `lean/YangBounds/FamEndsatz.lean` und `Gleich444.lean`. Außerdem die Sätze unter `erkundung/n2n/lean/` (`paket-n4`, `paket-425`, `paket-425-obergrenze`, `paket-buendel`, `paket-quadrat`, `paket-rechteck`), `erkundung/steigung-150-31/lean/paket-a9-o/RankNineAllO.lean`, `erkundung/n2n/opus-kette-4210-63.md` §§0–1 und `erkundung/n2n/opus-familie-4m-yang2.md` §3. Von außen habe ich selbst geöffnet:

- **Lille-Katalog** (fmm.univ-lille.fr), Hauptseite und Seiten der Formate, abgerufen am 15.12.2026. Die Tensordateien (`*_tensor.mpl`) zu 2x2x3, 2x3x3, 2x3x4, 2x4x4, 2x4x5, 2x4x7, 2x4x8, 2x4x11, 2x5x5, 2x5x6, 2x5x7, 2x5x8, 3x3x3, 3x3x4, 3x4x4 und 4x4x4 habe ich mit einem eigenen Python-Skript exakt mit Brüchen nachgerechnet: Zahl der Produkte, Identität und Nenner der Koeffizienten. Die Lille-Dateien liegen nicht im Repo (Lizenzregel).
- **Peng–Wu**, `all-field-matmul-lower-bounds.tex` (github.com/zxcipo753/all-field-matmul-lower-bounds, Zweig `main`), Abstract, Theorem 1.1, Einleitung.
- **Ivanov**, github.com/AIV5/mmrank21, `README.md` und `MMRank/PublicTheorem.lean`. Den Lean-Bau habe ich nicht nachvollzogen.
- **Yang**, arXiv:2609.14393v3, vollständig. §2 gibt Shitovs Beweis von R(⟨2,2,m⟩) ≥ 7m/2 über jedem Körper wieder.
- **Tomar**, arXiv:2610.11823, Abstract.
- **Kauers–Wood**, arXiv:2510.19787v1, vollständig (Abschnitte 4 und 6, Tabelle Fig. 4).

Nicht erreicht habe ich mathnet.ru (Verbindung über den Proxy abgebrochen), also Alekseyev, Burichenko und Alekseev–Smirnov. Winograd 1971, Hopcroft–Kerr 1971, Laderman 1976, Smirnov 2013, AlphaTensor 2022 und Dumas–Pernet–Sedoglavic 2025 habe ich nicht im Original geöffnet. Ihre Zahlen habe ich an den Lille-Tensordateien oder an einer Sekundärquelle geprüft. Das ist bei jedem Eintrag vermerkt.

Kein Lean, kein Fremdmodell. Ein Rechenblock von einigen Minuten. Ins Projektgedächtnis eingeblendete Prüfurteile habe ich nicht gesehen.

## 0. Ergebnis in Kürze

- **Alle 42 unteren Schranken stimmen** mit ihren Fundstellen überein, auch in der Rechnung. Auch die Körperbedingungen der unteren Schranken stimmen: Jede untere Schranke im Katalog gilt über jedem Körper.
- **Drei Obergrenzen sind falsch, weil es bessere bekannte gibt:** ⟨5,2,6⟩ ≤ 47 (jeder Körper), ⟨5,2,7⟩ ≤ 55 und ⟨5,2,8⟩ ≤ 63 (beide nur mit Einschränkungen an die Charakteristik, §2). Damit müssen r-527 und r-528 nach Körpern aufgeteilt werden.
- **⟨4,4,4⟩:** Die 49 gilt über jedem Körper, aber der Hinweis „über ℂ 48“ ist zu eng. 48 gilt bei 2 ≠ 0 (dyadische Koeffizienten, nachgerechnet), 47 in Charakteristik 2 (AlphaTensor). Ich schlage vor, den Eintrag aufzuteilen.
- **Marke der Obergrenzen:** Bei ⟨3,2,m⟩, m = 3 bis 15, sowie bei ⟨3,2,7⟩, ⟨3,2,8⟩ und ⟨4,2,4⟩ ist die Obergrenze schon durch einen geprüften Projektsatz gedeckt (B-043 `upper_floor16`, B-035, B-038, B-034). Bei ⟨3,2,9⟩ ist sie durch einen Lean-Satz in der Erkundung gedeckt (`rank_three_two_nine_eq_all`). `literatur` ist dort nicht falsch, aber schwächer belegt als nötig.
- **`eigen: true` bei ⟨3,2,3⟩ bis ⟨3,2,6⟩:** Die Schranken stammen aus dem Projekt (B-043), sind aber in der Literatur älter: Yang, Theorem 1, über beliebigen Körpern, für ⟨3,2,3⟩ zuerst Burichenko 2024. Ein Hinweis wäre angebracht.
- **⟨2,2,2⟩ und ⟨2,2,3⟩:** Die Untergrenzen 7 und 11 über jedem Körper sind belegt durch Shitovs Schranke ⌈7m/2⌉, wiedergegeben mit Beweis in Yang §2. Für Winograd und Alekseyev selbst habe ich die Körperbedingung nicht im Original gesehen.

## 1. Tabelle

Legende zur Spalte Befund: Jede Zeile nennt `unten` und `oben` getrennt. „stimmt“ heißt: Wert, Körperbedingung und Quelle passen. „falsch“ heißt: Der Wert oder die Bedingung ist zu korrigieren. „unbelegt“ heißt: Ich habe die genannte Quelle nicht selbst geöffnet, der Wert ist aber anderweitig gedeckt, wie in der Korrekturspalte angegeben.

| id | Befund | Korrektur mit Quelle |
|---|---|---|
| r-222 | unten 7: stimmt (Winograd selbst: unbelegt); oben 7: stimmt | Untergrenze über jedem Körper: Shitov, R(⟨2,2,m⟩) ≥ 7m/2 über jedem Körper, Beweis wiedergegeben in Yang arXiv:2609.14393 §2. Als Quelle „Winograd 1971; über jedem Körper auch Shitov 2026 (Yang §2)“ vorschlagen. Strassen gilt über jedem Ring (Kauers–Wood §1, Lille-Hauptseite). |
| r-223 | unten 11: stimmt (Alekseyev selbst: unbelegt); oben 11: stimmt | ⌈7·3/2⌉ = 11 nach Shitov (Yang §2), über jedem Körper. Obergrenze: Lille 2x2x3, 11 Produkte, ganzzahlige Koeffizienten (nachgerechnet), gilt in jedem Körper. HK-Formel ⌈(18+3)/2⌉ = 11. |
| r-323 | unten 15: stimmt; oben 15: stimmt | ⌈165·3/34⌉ = 15. Oben besser `geprueft`, B-043 `upper_floor16` (5m − ⌊m/16⌋ = 15). Lille 2x3x3 ganzzahlig. Hinweis: auch Yang Thm. 1 (⌈(24m+2)/5⌉ = 15) und Burichenko 2024 (nach Peng–Wu und Yang). |
| r-324 | unten 20: stimmt; oben 20: stimmt | ⌈660/34⌉ = 20. Oben wie r-323 (B-043). Auch Yang Thm. 1. |
| r-325 | unten 25: stimmt; oben 25: stimmt | ⌈825/34⌉ = 25. Oben wie r-323. Auch Yang Thm. 1. |
| r-326 | unten 30: stimmt; oben 30: stimmt | ⌈990/34⌉ = 30. Oben wie r-323. Auch Yang Thm. 1. |
| r-327 | unten 35: stimmt; oben 35: stimmt | B-035 ist die Gleichheit R = 35 über jedem Körper, deckt also auch oben. Oben-Marke `geprueft` (B-035) möglich. |
| r-328 | unten 40: stimmt; oben 40: stimmt | B-038 ist die Gleichheit R = 40; oben wie r-327. |
| r-329 | unten 45: stimmt; oben 45: stimmt | `rank_3_2_9_all` (45 ≤ R) und `rank_three_two_nine_eq_all` (R = 45) in `RankNineAllO.lean`, Bedingung `[Field K]`. Oben auch B-043 `upper_floor16`. |
| r-3210 | unten 49: stimmt; oben 50: stimmt | ⌈1650/34⌉ = 49 (48,53). Oben B-043 `upper_floor16`. |
| r-3211 | unten 54: stimmt; oben 55: stimmt | ⌈1815/34⌉ = 54 (53,38). Oben wie r-3210. |
| r-3212 | unten 59: stimmt; oben 60: stimmt | B-036, k = 2: 24·2 + 11 = 59 (Bedingung k ≥ 1). Ebenso ⌈165·12/34⌉ = 59 und B-040: ⌈(288+7)/5⌉ = 59. Oben B-043. |
| r-3213 | unten 64: stimmt; oben 65: stimmt | B-040: ⌈(312+7)/5⌉ = 64 (63,8), m ≥ 12. Oben B-043 `upper_floor16` (⌊13/16⌋ = 0). Da ein Körper ohne Element außer 0 und 1 genau 𝔽₂ ist, gilt dieser Eintrag neben r-3213-k3 nur noch für 𝔽₂. Vorschlag: `koerper: "𝔽₂"`. Gleiches gilt für r-3214 und r-3215. |
| r-3213-k3 | unten 64: stimmt; oben 64: stimmt | B-043 `upper_floor25`: 65 − ⌊26/25⌋ = 64; auch `ranks_13_to_15` direkt. |
| r-3214 | unten 69: stimmt; oben 70: stimmt | B-040: ⌈343/5⌉ = 69. Oben B-043 `upper_floor16`. Körper wie bei r-3213. |
| r-3214-k3 | unten 69: stimmt; oben 69: stimmt | `upper_floor25`: 70 − ⌊28/25⌋ = 69. |
| r-3215 | unten 74: stimmt; oben 75: stimmt | B-040: ⌈367/5⌉ = 74. Oben B-043 `upper_floor16`. Körper wie bei r-3213. |
| r-3215-k3 | unten 74: stimmt; oben 74: stimmt | `upper_floor25`: 75 − ⌊30/25⌋ = 74. |
| r-3216 | unten 79: stimmt; oben 79: stimmt | B-043 `rank_16`, `[Field K]` ohne Bedingung; `upper_floor16`: 80 − 1 = 79. |
| r-424 | unten 26: stimmt; oben 26: stimmt | B-034 ist die Gleichheit; oben-Marke `geprueft` (B-034) möglich. Lille 2x4x4: 26, ganzzahlig. |
| r-425 | unten 32: stimmt; oben 32: stimmt | `n425_rank_ge_final`, `[Field K]`, über jedem Körper. Oben `rank_four_two_five_le_32` mit `(2 : K) ≠ 0` (`paket-425-obergrenze`). Lille 2x4x5: Nenner 2 (nachgerechnet), passt zu 2 ≠ 0. |
| r-425-c2 | unten 32: stimmt; oben 33: stimmt | HK ⌈(60+5)/2⌉ = 33. |
| r-426 | unten 38: stimmt; oben 39: stimmt | `n4_rank_ge_six`, m ≥ 6: 6·6 + 2. Lille 2x4x6 = 39 (HK, ganzzahlig spezialisierbar laut Opus #1289 §3; die Lille-Datei hat Parameter, ich habe sie nicht selbst spezialisiert). HK ⌈78/2⌉ = 39 genügt. |
| r-427 | unten 44: stimmt; oben 45: stimmt | 6·7 + 2. Lille 2x4x7 = 45, Koeffizienten 0, ±1 (nachgerechnet), jeder Körper. |
| r-428 | unten 50: stimmt; oben 51: stimmt | 6·8 + 2. Lille 2x4x8 = 51, ganzzahlig (nachgerechnet). |
| r-429 | unten 56: stimmt; oben 58: stimmt | 6·9 + 2. 58 = 26 + 32, braucht 1/2 (wegen 2x4x5). |
| r-429-c2 | unten 56: stimmt; oben 59: stimmt | 26 + 33 = HK ⌈117/2⌉ = 59. |
| r-4210 | unten 63: stimmt (Marke `gegengelesen` passend); oben 64: stimmt | Kette G1–G22, `opus-kette-4210-63.md` §0: „über jedem Körper“. 64 = 2·32, braucht 2 ≠ 0. Die Oben-Quelle könnte auf die Lean-Obergrenze #1255 verweisen. |
| r-4210-c2 | unten 63: stimmt; oben 65: stimmt | Wie r-4210, Untergrenze ohne Körperbedingung; 65 = HK ⌈130/2⌉. |
| r-4211 | unten 68: stimmt; oben 70: stimmt | `n4_rank_ge`, m ≥ 10: 6·11 + 2. Lille 2x4x11 = 70 (Perminov), ganzzahlig (nachgerechnet). |
| r-4212 | unten 74: stimmt; oben 77: stimmt | 6·12 + 2. 77 in jedem Körper als 26 + 51 (beide ganzzahlig); der Lille-Weg 32 + 45 braucht 1/2. |
| r-4214 | unten 86: stimmt; oben 90: stimmt | 6·14 + 2. 90 = 2·45, ganzzahlig. Reihenfolge: steht vor r-4213. |
| r-4213 | unten 80: stimmt; oben 83: stimmt | 6·13 + 2. 83 = 32 + 51, braucht 1/2. |
| r-4213-c2 | unten 80: stimmt; oben 84: stimmt | 84 = 70 + 14 (Opus #1289 §3); HK wäre 85. |
| r-525 | unten 38: stimmt; oben 40: stimmt | `yang_plus_one_all` n = m = 5: 7·5 + 3 = 38; ebenso `square_rank_ge`: 25 + 15 − 2. Lille 2x5x5: 40, ganzzahlig (nachgerechnet). |
| r-526 | unten 45: stimmt; oben 48: **falsch** | oben **47**, jeder Körper: Lille 2x5x6, AlphaEvolve 2025, 47 Produkte, Koeffizienten 0, ±1, nachgerechnet. Unten 7·6 + 3 = 45 (`rectangle_rank_ge`). |
| r-527 | unten 52: stimmt; oben 56: **falsch** | oben **55** bei 3 ≠ 0: Lille 2x5x7, Kauers–Wood arXiv:2510.19787 (Fig. 4, Zeile 257), 55 Produkte, Nenner nur 3 (nachgerechnet). In Charakteristik 2 gilt 55 auch, nach Kauers–Wood §6: Alle Schemata wurden zuerst über ℤ₂ gefunden, Lifting nach ℚ mit Nennern in ℤ[1/3]; das ℤ₂-Schema selbst habe ich nicht geöffnet. In Charakteristik 3 bleibt **56** (HK; 47 + 10 = 57 ist schlechter). Vorschlag: Eintrag teilen in „Charakteristik ≠ 3“ (52, 55) und „Charakteristik 3“ (52, 56). |
| r-528 | unten 59: stimmt; oben 64: **falsch** | oben **63** bei Charakteristik ∉ {3, 7}: Lille 2x5x8, Kauers–Wood 2025, 63 Produkte, Nenner 3, 7, 21 (nachgerechnet). Kauers–Wood nennen für ihre Fassung ℤ[1/3, 1/5, 1/7]; die Lille-Datei kommt ohne 1/5 aus. Charakteristik 2: wie r-527, aus dem ℤ₂-Schema von Kauers–Wood (nicht geöffnet). Charakteristik 3 und 7: **64** (HK). Vorschlag: Eintrag teilen. |
| r-333 | unten 21: stimmt; oben 23: stimmt | Ivanov: README und `PublicTheorem.lean`, `[Field K]`, „every characteristic“. Lille 3x3x3 (Laderman): 23, ganzzahlig (nachgerechnet, Parameter l = 1), jeder Körper. Hinweis 𝔽₂ = 23: Tomar arXiv:2610.11823, Abstract, nur 𝔽₂ (nicht ganz Charakteristik 2). |
| r-334 | unten 26: stimmt; oben 29: stimmt | Peng–Wu, Theorem 1.1, „for every field“. Lille 3x3x4 (Smirnov 2013): 29, Koeffizienten 0, ±1 (nachgerechnet), also jeder Körper, nicht nur ℚ. |
| r-344 | unten 32: stimmt; oben 38: stimmt | Peng–Wu Theorem 1.1. Lille 3x4x4 (Smirnov 2013): 38, Koeffizienten 0, ±1 (nachgerechnet), jeder Körper. |
| r-444 | unten 37: stimmt; oben 49: stimmt; Hinweis **falsch** | Peng–Wu Theorem 1.1. 49 = Strassen², jeder Körper. Der Hinweis „über ℂ 48“ ist zu eng: Lille 4x4x4 (AlphaEvolve/Dumas–Pernet–Sedoglavic) hat 48 Produkte mit Nennern 2, 4, 8 (nachgerechnet), gilt also bei **2 ≠ 0**. In Charakteristik 2 gibt es **47** (AlphaTensor, Fawzi u. a. 2022, nach Peng–Wu Einleitung und Kauers–Wood; Original nicht geöffnet; ein 𝔽₂-Schema gilt in jedem Körper der Charakteristik 2). Vorschlag: teilen in „2 ≠ 0“ (37, 48) und „Charakteristik 2“ (37, 47). |

## 2. Zu Aufgabe 1 und 2: Körperbedingungen

**hergeleitet.** Jede untere Schranke im Katalog gilt über jedem Körper:
- Die Lean-Sätze tragen nur `[Field K]` ohne weitere Hypothese: `lower_all`, `rank_16`, B-034 bis B-040, `rank_3_2_9_all`, `n4_rank_ge_six`, `n4_rank_ge`, `n425_rank_ge_final`, `yang_plus_one_all`, `square_rank_ge`, `rectangle_rank_ge`.
- Die Kette zu ⟨4,2,10⟩ ist laut `opus-kette-4210-63.md` §0 ohne Körperbedingung hergeleitet.
- Die Literatursätze sagen es ausdrücklich: Peng–Wu, Ivanov, Shitov (nach Yang).

Die Teilung in „2 ≠ 0“, „Charakteristik 2“ und „ein Element außer 0 und 1“ kommt jeweils nur von der Obergrenze. Das ist konsistent.

**hergeleitet.** Smirnovs ⟨3,3,4⟩: 29 und ⟨3,4,4⟩: 38 sind in der Lille-Fassung ganzzahlig mit Koeffizienten 0, ±1. Sie gelten also in jedem Körper, nicht nur über ℚ oder ℂ. Ob Smirnovs Originalarbeit dieselben Schemata hat, habe ich nicht geprüft. Für den Katalog genügt die Lille-Datei.

**hergeleitet.** Die Formel von Hopcroft–Kerr ⌈(3nm + max(n,m))/2⌉ stimmt an allen verwendeten Stellen (Tabelle unten). Die HK-Schemata in Lille zu 2x2x3, 2x3x3, 2x3x4, 2x4x4 und 2x5x5 sind ganzzahlig (nachgerechnet). 2x3x5 und 2x4x6 sind in Lille mit Parametern angegeben. Für ⟨3,2,m⟩ braucht der Katalog HK nicht, weil B-043 `upper_floor16` die Obergrenze 5m für 3 ≤ m ≤ 15 über jedem Körper deckt.

| Format | HK | im Katalog |
|---|---|---|
| ⟨3,2,m⟩ | 5m (m ≥ 3) | 15, …, 75 ✓ |
| ⟨4,2,4⟩, ⟨4,2,5⟩ | 26, 33 | ✓ |
| ⟨4,2,6⟩, …, ⟨4,2,14⟩ | 39, 46, 52, 59, 65, 72, 78, 85, 91 | Katalog schärfer bei 7, 8, 11–14 (Lille), Charakteristik-2-Werte 59, 65 ✓ |
| ⟨5,2,5⟩, …, ⟨5,2,8⟩ | 40, 48, 56, 64 | bei 6, 7, 8 zu schwach, siehe r-526 bis r-528 |

## 3. Zu Aufgabe 3: Lücken

**Bessere Obergrenzen bei ⟨5,2,m⟩, m = 6, 7, 8:** ja, siehe r-526 bis r-528. Das sind 47 (AlphaEvolve, jeder Körper), 55 (Kauers–Wood, Charakteristik ≠ 3) und 63 (Kauers–Wood, Charakteristik ∉ {3, 7}). Die Lücken zu Yang + 1 werden 2, 3 und 4.

**Formate mit eigenem Projektergebnis, die im Katalog fehlen:**
- ⟨3,2,25⟩: 122 ≤ R ≤ 123 bei einem Element außer 0 und 1 (B-043 `rank_25_bounds`). Über jedem Körper: unten ⌈165·25/34⌉ = 122, oben 5·25 − ⌊25/16⌋ = 124.
- ⟨3,2,99⟩: 481 ≤ R ≤ 486 (B-043 `rank_99_bounds`).
- ⟨3,2,m⟩ für m ≥ 17 allgemein: B-040 und B-043 liefern Schranken. Eine Zeile oder ein Formelhinweis würde genügen.
- ⟨4,2,m⟩ für m ≥ 15 (`n4_rank_ge`) und ⟨5,2,m⟩ für m ≥ 9 (`rectangle_rank_ge`).
- ⟨n,2,m⟩ für n ≥ 6, etwa ⟨6,2,6⟩ ≥ 52 (`square_rank_ge`: 36 + 18 − 2; HK 57). Das Bündel deckt alle m ≥ n ≥ 4 ab.
- ⟨3,3,m⟩ über endlichen Körpern (`satz-f-333`, gegengelesen): Bei ⟨3,3,3⟩ und ⟨3,3,4⟩ ist die Schranke schwächer als 21 und 26. Bei 𝔽₂ ergibt die Steigung 2097/349 für m = 3 bzw. 4 die Werte 19 und 25. Keine Änderung nötig.
- Die Spektralschranke (`spektral`, ⟨n,2,m⟩ über 𝔽_q) könnte bei großem m über endlichen Körpern ⟨5,2,m⟩ verschärfen. Ich habe das nicht ausgewertet, weil die Fundstelle keine Konstante nennt, die ich ohne Lesen der Prosa einsetzen könnte.

**Peng–Wu beruft sich auf das Projekt.** Ihre Einleitung zitiert ausdrücklich `rank_four_two_four_eq_26` (B-034, Palomar-Commit `53e9608`) und Yangs Schranken als einzige fremde Untergrenzen. Für die Darstellung im Dashboard ist das kein Fehler, aber ein möglicher Hinweis bei r-344 und r-444: Die Literaturschranke stützt sich auf B-034.

## 4. Kleinigkeiten

- r-4214 steht vor r-4213.
- `eigen: true` bei r-323 bis r-326: Die Werte gab es vorher schon über beliebigen Körpern (Yang Thm. 1, für m = 3 auch Burichenko 2024 nach Yang und Peng–Wu). Ab m = 7 gehen die Projektwerte über Yang hinaus (Yang: 34, 39, 44, 49, 54, 58, …).
- r-4210, Oben-Quelle „⟨4,2,5⟩ ⊕ ⟨4,2,5⟩“: Lille schreibt ⟨1,1,2⟩ ⊗ ⟨2,4,5:32⟩. Das ist dasselbe.

## 5. Rechnung

Skript: liest eine Lille-Datei `*_tensor.mpl` (Maple `TriadSet` aus Tripeln von Matrizen X, Y, Z), prüft mit `fractions.Fraction`, dass Σ_t X_t[i][j]·Y_t[j′][l]·Z_t[l′][i′] = δ_{jj′}δ_{ll′}δ_{ii′} für alle Indizes gilt, und gibt Rang und Nenner aus. Ausgabe:

```
2x2x3  rank 11 exact True denominators [1]
2x3x3  rank 15 exact True denominators [1]
2x3x4  rank 20 exact True denominators [1]
2x4x4  rank 26 exact True denominators [1]
2x4x5  rank 32 exact True denominators [1, 2]
2x4x7  rank 45 exact True denominators [1]
2x4x8  rank 51 exact True denominators [1]
2x4x11 rank 70 exact True denominators [1]
2x5x5  rank 40 exact True denominators [1]
2x5x6  rank 47 exact True denominators [1]
2x5x7  rank 55 exact True denominators [1, 3]
2x5x8  rank 63 exact True denominators [1, 3, 7, 21]
3x3x3  rank 23 exact True denominators [1]    (Parameter l = 1)
3x3x4  rank 29 exact True denominators [1]
3x4x4  rank 38 exact True denominators [1]
4x4x4  rank 48 exact True denominators [1, 2, 4, 8]
```

Eine Identität mit Koeffizienten in ℤ[1/d] gilt in jedem Körper, in dem d invertierbar ist. Daraus folgen die Körperbedingungen in §1.

Ränge der Schranken, nachgerechnet: ⌈165m/34⌉ für m = 3, …, 11 ergibt 15, 20, 25, 30, 34, 39, 44, 49, 54. Bei m = 7, 8, 9 ersetzen B-035, B-038 und A₉ diese Werte durch 35, 40, 45, wie im Katalog. (n + 2)m + n − 2 ergibt bei n = 4 für m = 4, …, 14 die Werte 26, 32, 38, 44, 50, 56, 62, 68, 74, 80, 86, bei n = 5 für m = 5, …, 8 die Werte 38, 45, 52, 59. n² + 3n − 2 = 38 bei n = 5.
