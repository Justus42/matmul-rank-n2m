Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz: Pappus-Bau über weiteren Körpern und über ℚ (Codex, PR #974)

Begleitchat (Claude Opus 5.5), 12.12.2026. Keine Prüfung nach Abschnitt 5 des Protokolls.

## 1. Nachrechnung des ℚ-Zertifikats

**gerechnet (Programm)** — Eigener Prüfer `begleitchat-pruefung-q.py` (Bruchrechnung mit `fractions`, ohne Codex-Code). Er liest das Verfahren wörtlich als Z[k][l] = Σ_t w_t[k][l]·⟨u_t, X⟩·⟨v_t, Y⟩ und prüft Z = XY auf allen Paaren von Matrixeinheiten. Das ist die volle bilineare Identität, also alle 8.100 Brent-Gleichungen.

```text
$ python3 begleitchat-pruefung-q.py 3x2x15-r74-q.json
sha256 9881d13ec2804c64 m 15 r 74 ring Q
unit-pair checks 180 failed 0 types [((1, 1), 58), ((2, 2), 16)] Delta_A 0 Delta_B 0 denominators [1, 2, 4, 8]
```

Die Dateien für GF(5), GF(7), GF(9) und GF(101) habe ich nicht eigens nachgerechnet. Sie folgen aus dem ℚ-Verfahren (siehe §2), soweit sie dessen Reduktion sind.

## 2. Folgerungen

**hergeleitet (Prosa)**

- Alle Koeffizienten liegen in ℤ[1/2]. Die Identität gilt daher in jedem kommutativen Ring, in dem 2 invertierbar ist, also über **jedem Körper der Charakteristik ≠ 2**. Man setzt dazu den Ringhomomorphismus ℤ[1/2] → K ein.
- Mit Claim A (`ergebnisse/schranken-32m.md`, Status geprüft, 24m + 7 ≤ 5·R_K für jeden Körper, m ≥ 12) folgt, vorbehaltlich einer Prüfung nach Abschnitt 5:
  - **R_K(⟨3,2,15⟩) = 74 für jeden Körper K der Charakteristik ≠ 2**;
  - ebenso für jeden Körper der Charakteristik 2, der F₄ enthält.
- Offen bleiben bei m = 15 nur Körper der Charakteristik 2 ohne F₄, darunter F₂ selbst. Dort gilt Hopcroft–Kerr 1971 (korrigiert in §6: so nicht belegt).
- Durch direkte Summen ist lim sup R/m ≤ 74/15 ≈ 4,9333 in all diesen Körpern, auch in ℚ, ℝ und ℂ. **Die Steigung 5 gilt damit in Charakteristik 0 nicht.** Die obere Schranke 5m aus Hopcroft–Kerr ist für ⟨3,2,m⟩ dort nicht der Rang.
- m = 16 mit r = 79 ist nur über GF(3) und GF(4) belegt. Über ℚ folgt R(⟨3,2,16⟩) ≤ 79 nicht aus m = 15 (74 + R(⟨3,2,1⟩) = 80).

## 3. Offen

**offen**

- Kleinste Breite: In Codex' Klasse gibt es keinen Treffer für m = 9 bis 14 (bei m = 9 über GF(4)). Das schließt kürzere Verfahren außerhalb der Klasse nicht aus.
- m = 16 über ℚ.
- Neuheit: Ein Verfahren für ⟨3,2,m⟩ mit weniger als 5m Produkten über ℚ wäre, falls unbekannt, ein Ergebnis von Gewicht. Vor jeder Außenwirkung ist eine Literaturprüfung nötig.
- Lean: Ziel 4 im Lean-Auftrag (Charakteristik ≠ 2).

## 4. Nachtrag: m = 16 über ℚ (Codex, PR #977)

**gerechnet (Programm)** — Derselbe Prüfer, unverändert:

```text
$ python3 begleitchat-pruefung-q.py 3x2x16-r79-q.json
sha256 2f2d7eb6a782bae7 m 16 r 79 ring Q
unit-pair checks 192 failed 0 types [((1, 1), 62), ((2, 2), 17)] Delta_A 0 Delta_B 0 denominators [1, 2, 4, 8]
```

**hergeleitet (Prosa)** — Wie in §2 folgt mit Claim A, vorbehaltlich einer Prüfung nach Abschnitt 5, auch R_K(⟨3,2,16⟩) = 79 für jeden Körper K der Charakteristik ≠ 2. Der Punkt „m = 16 über ℚ“ in §3 ist damit erledigt.

## 5. Nachtrag: GF(8) und GF(32) (Codex, PR #980)

**gerechnet (Programm)** — Eigener Prüfer `begleitchat-pruefung-gf2k.py` (GF(2^k) als F₂[X]/(f), Irreduzibilität von f geprüft, ohne Codex-Code). Er prüft alle Paare von Matrixeinheiten:

```text
3x2x15-r74-gf8.json   sha256 9b322623a0c6933a GF(2^3) mod 0b1011 irreducible True m 15 r 74 unit-pair checks 180 failed 0 types [((1, 1), 58), ((2, 2), 16)] Delta_A 0 Delta_B 0
3x2x16-r79-gf8.json   sha256 21ac634fd63b5ab3 GF(2^3) mod 0b1011 irreducible True m 16 r 79 unit-pair checks 192 failed 0 types [((1, 1), 62), ((2, 2), 17)] Delta_A 0 Delta_B 0
3x2x15-r74-gf32.json  sha256 6d1352089ea5a7c0 GF(2^5) mod 0b100101 irreducible True m 15 r 74 unit-pair checks 180 failed 0 types [((1, 1), 58), ((2, 2), 16)] Delta_A 0 Delta_B 0
3x2x16-r79-gf32.json  sha256 6e1b4df9a78eedee GF(2^5) mod 0b100101 irreducible True m 16 r 79 unit-pair checks 192 failed 0 types [((1, 1), 62), ((2, 2), 17)] Delta_A 0 Delta_B 0
```

**hergeleitet (Prosa)**

- Die Voraussetzung „F₄ ⊆ K“ war zu eng. Mit Claim A gelten die Ränge 74 und 79 auch über jedem Körper, der F₈ oder F₃₂ enthält, vorbehaltlich einer Prüfung nach Abschnitt 5.
- In Charakteristik 2 enthält jeder algebraische Körper außer F₂ einen Teilkörper F_{2^p} mit p prim. Abgedeckt sind damit p = 2, 3, 5.

**offen**

- F_{2^p} für Primzahlen p ≥ 7 sowie transzendente Körper wie F₂(t).
- Naheliegende Vermutung (vermutet, nicht belegt): Der Bau gelingt über jedem Körper außer F₂. Der Weg dahin wäre ein symbolisches Verfahren über F₂[t, 1/f(t)] mit einem expliziten Ausnahmepolynom f.
- Über F₂ scheitert schon die Einbettung: Die projektive Ebene über F₂ hat 7 Punkte, der Bau braucht 9 (Codex).

## 6. Nachtrag: symbolisches Verfahren über F₂(t) (Codex, PR #982) und Literaturprüfung

**gerechnet (Programm)** — Eigener Prüfer `begleitchat-pruefung-f2t.py`, ohne Codex-Code. Polynome über F₂ sind als Bitfolgen dargestellt. Jeder Nenner wird in t^a (t+1)^b zerlegt; hätte er einen anderen Faktor, bräche die Prüfung ab. Danach geht alles auf den Hauptnenner, und Z = XY wird auf allen Matrixeinheitenpaaren als Identität in F₂[t] geprüft, ohne Einsetzen.

```text
3x2x15-r74-f2t.json  sha256 6c68b7a8bb938271 m 15 r 74 common denominator t^3 (t+1)^2 identities 8100 failed 0
3x2x16-r79-f2t.json  sha256 830649916b08c837 m 16 r 79 common denominator t^3 (t+1)^2 identities 9216 failed 0
Gegenprobe: ein Eintrag w verändert -> identities 8100 failed 8
```

**hergeleitet (Prosa)**

- Alle Koeffizienten liegen in F₂[t, 1/(t(t+1))]. Für jeden Körper K der Charakteristik 2 und jedes a ∈ K \ {0, 1} gibt t ↦ a einen Ringhomomorphismus, und die Identität gilt über K. Ein solches a gibt es genau dann, wenn K ≠ F₂.
- Zusammen mit §2 und Claim A folgt, vorbehaltlich einer Prüfung nach Abschnitt 5: **R_K(⟨3,2,15⟩) = 74 und R_K(⟨3,2,16⟩) = 79 für jeden Körper K ≠ F₂.** Durch direkte Summen ist lim sup R/m ≤ 74/15 für jeden Körper außer F₂.

**übernommen (Quelle)** — ChatGPT-Literaturbericht `chatgpt-literaturpruefung-unter-5m.md`, mit eigenen Angaben zum Lesestand:

- Unter 15 Quellen fand der Bericht kein Verfahren mit weniger als 5m Produkten für ⟨3,2,m⟩.
- In der Tabelle von Sedoglavic (fmm.univ-lille.fr) steht ⟨2,3,15⟩ bei 75, und bis m = 32 durchgehend bei 5m. Die Tabelle 3 von AlphaEvolve gibt 5m für m = 3 bis 10.
- **Korrektur:** Hopcroft–Kerr 1971 beweisen die Optimalität ihrer Zahl laut Abstract nur für p = 1, 2 bei beliebigem n und für p = n = 3. Für 3×2×m über F₂ ist sie nicht allgemein bewiesen. Für F₂ nennt der Bericht nur JáJá–Takche 1985 mit etwa 105m/23 (indirekt gelesen). Die Aussage „über F₂ gilt Hopcroft–Kerr“ in §2, in `begleitchat-gegenpruefung-pappus.md` und in der Übergabe ist damit so nicht belegt.

**offen**

- F₂: Die Steigung liegt zwischen der charakteristikfreien Untergrenze und 5. Pappus scheitert dort an der Einbettung (7 statt 9 Punkte), eine Untergrenze 5m ist aber nicht bekannt.
- Die Literaturprüfung muss ein zweites Modell gegenlesen (Gemini-Bericht läuft), vor allem die Tabelle von Sedoglavic und den Abstract von Hopcroft–Kerr.
- Kleinste Breite: Claim A lässt für m = 12, 13, 14 noch 5m − 1 zu ((24m + 7)/5 ergibt 59, 64, 69).

## 7. Nachtrag: Gegenlesung der Literatur durch Gemini

**übernommen (Quelle)** — Gemini Deep Research, `gemini-literaturpruefung-unter-5m.pdf`, 22 Quellenpositionen, mit eigenen Angaben zum Lesestand. Übereinstimmend mit ChatGPT (§6):

- Für ⟨3,2,m⟩ bzw. ⟨2,3,m⟩ mit m ≥ 3 ist kein exaktes bilineares Verfahren mit weniger als 5m Produkten bekannt, über keinem Körper.
- Sedoglavic' Katalog führt alle Einträge m = 3 bis 32 bei 5m (laut Gemini vollständig ausgelesen), ⟨2,3,15⟩ bei 75. Zusätzlich nennt Gemini Perminov (arXiv:2511.20317) mit (2,3,15): 75 über ℤ.
- Hopcroft–Kerr beweisen die Schärfe nur modulo 2 und nur für p ∈ {1, 2} und p = n = 3. Die Vermutung für alle p × 2 × n stammt laut Gemini aus TR 69-44, S. 27–28. Das hat Gemini nur über Sekundärzitate gelesen.
- Für kein m ≥ 9 ist R ≥ 5m bewiesen, über keinem Körper.
- Ein möglicher Grund, warum die Suchen den Fund nicht gemacht haben: Flip-Graph-Suchen rechnen meist über F₂ und heben erst danach an. AlphaEvolve hört bei ⟨2,3,10⟩ auf.

**hergeleitet (Prosa)**

- Geminis Abgrenzung „bilinear statt kommutativ“ trifft auf unsere Prüfer zu. Sie rechnen Z = Σ_t w_t·α_t(X)·β_t(Y) mit Linearformen α_t allein in X und β_t allein in Y, also eine echte Tensorzerlegung, kein Grenzrang.
- Geminis Vermutung, es könne eine Trennung zwischen F₂ und Charakteristik ≠ 2 geben, ist durch PR #980 und #982 überholt: Der Bau gelingt in Charakteristik 2 über jedem Körper außer F₂.

**offen** — F₂ (Fable-Kandidat, Messauftrag M1). Was Geminis Zitate über die Einträge von Justus im Palomar Registry sagen, habe ich nicht nachgelesen.

## 8. Nachtrag: ⟨3,2,17⟩ mit 84 Produkten über F₂ (Codex M1, PR #985)

**gerechnet (Programm)** — Zwei eigene Prüfer, ohne Codex-Code:

```text
$ python3 begleitchat-pruefung-json.py 3x2x17-r84-gf2.json 2
unit-pair checks 204 failed 0  random checks 200 failed 0
types [((1, 1), 66), ((2, 2), 18)]  Delta_A 0  Delta_B 0  5m - r = 1
$ python3 begleitchat-pruefung-gf2k.py 3x2x17-r84-gf2.json 1 0b11
sha256 88dc55d7d64112db GF(2^1) mod 0b11 irreducible True m 17 r 84 unit-pair checks 204 failed 0 types [((1, 1), 66), ((2, 2), 18)] Delta_A 0 Delta_B 0
```

**hergeleitet (Prosa)**

- Die Koeffizienten liegen in F₂. Damit gilt R_K(⟨3,2,17⟩) ≤ 84 über jedem Körper der Charakteristik 2, auch über F₂.
- Claim A gibt für m = 17 die Schranke (24·17 + 7)/5 = 83. Über F₂ ist also 83 ≤ R ≤ 84; der exakte Wert ist offen.
- Zusammen mit §2 und §6 ist **die Schranke 5m für ⟨3,2,m⟩ über jedem Körper unterschritten**: m = 15 für K ≠ F₂, m = 17 für jeden Körper der Charakteristik 2. Das gilt vorbehaltlich einer Prüfung nach Abschnitt 5.
- Steigung über F₂: höchstens 84/17 ≈ 4,941, durch direkte Summen. Über den anderen Körpern höchstens 74/15.
- Der Bau benutzt die Fano-Ebene. Er ist daher an Charakteristik 2 gebunden. Für K ≠ F₂ bleibt 74/15 die bessere Steigung.
- Zu HK71: Beide Literaturberichte (§6, §7) sagen übereinstimmend, dass Hopcroft–Kerr die Schärfe für 3×2×m über F₂ nur bei m = 3 beweisen. Ein Widerspruch besteht also nicht.

**offen** — der exakte Rang über F₂ bei m = 17 (83 oder 84); die kleinste Breite über F₂ (in Fables Klasse 𝔎 hat ein Baustein über F₂ mindestens neun Terme); eine Lean-Fassung.

## 9. Nachtrag: ⟨3,2,14⟩ mit 69 Produkten (ChatGPT M7), M6, Gegenlesung von Satz 3 und 4

**gerechnet (Programm)** — Eigene Prüfer, ohne ChatGPT-Code:

```text
$ python3 begleitchat-pruefung-json.py 3x2x14-r69-gf3-m7.json 3
sha256 0c180987555a640aae8227fb4e1f58b1a9b9568a27750a64f0fa3fec106afff9
unit-pair checks 168 failed 0  random checks 200 failed 0
types [((1, 1), 54), ((2, 2), 15)]  Delta_A 0  Delta_B 0  5m - r = 1
$ python3 begleitchat-pruefung-gf2k.py 3x2x14-r69-gf4-m7.json 2 0b111
sha256 584fe6cb284cc517 GF(2^2) mod 0b111 irreducible True m 14 r 69 unit-pair checks 168 failed 0 types [((1, 1), 54), ((2, 2), 15)] Delta_A 0 Delta_B 0
```

**übernommen (Quelle)** — `chatgpt-pappus-m7.md`:

- Zwei Pappus-Keime mit einem gemeinsamen Term ergeben ℓ = 15, m = 14, ε = 2, σ = 0. Die Gewichtsträger überlappen (je 8 Terme, Schnitt 1).
- Fables Erwartung „keine außer compact“ ist damit widerlegt. Seine Satz-6-Klasse (disjunkte Träger) war die einschränkende Annahme.

`chatgpt-pappus-m6.md`: Keine Keime mit höchstens sieben Termen über F₃, F₄, F₅ (805 Strukturen, keine eindimensionale Λ-Lösung).

`chatgpt-gegenlese-pappus-satz3-4.md`: Satz 3 und Satz 4 tragen. Elf Lücken sind benannt und lokal repariert, ohne Einschränkung der Charakteristik.

**hergeleitet (Prosa)**

- Mit Claim A, (24·14 + 7)/5 = 68,6, folgt vorbehaltlich einer Prüfung nach Abschnitt 5: **R_K(⟨3,2,14⟩) = 69 für jeden Körper der Charakteristik 3 und jeden Körper, der F₄ enthält.** Andere Körper sind noch nicht gerechnet.
- Neue Obergrenze der Steigung: 69/14 ≈ 4,9286 in diesen Körpern.
- Ausblick, nachgerechnet mit Fables Satz 2 (σ = 2ℓ − 2D + 3e, ℓ − m = D − ℓ − e): Daraus folgt die Ersparnis ℓ − m ≤ e/2. M7 passt dazu: ℓ = 15, D = 18, e = 2, also σ = 0 und eine Ersparnis von 1. Bei einer naiven Kette von k Keimen, in der D = 9k unverändert bleibt, wäre σ = 2 − k. Für k ≥ 3 ist das negativ, also unmöglich. Eine Steigung wie 64/13 aus Ketten oder Kreisen gibt es nur, wenn die Überlappungen auch D senken, etwa durch geteilte Punkte. Das ist **offen**, nicht vermutet.

**offen** — Andere Körper bei m = 14 (ℚ, F₂(t)); kleinste Breite unter 14; Ketten und Kreise überlappender Keime; über F₂ das Analogon mit Fano-Keimen.

## 10. Nachtrag: ⟨3,2,27⟩ mit 133 Produkten über allen Körpern außer F₂, ⟨3,2,13⟩ mit 64 Produkten, Lagebeurteilung durch Neon

**gerechnet (Programm)** — Eigene Prüfer, ohne ChatGPT-Code. `begleitchat-pruefung-f2t-allgemein.py` ist neu: Es erlaubt beliebige Nenner über F₂[t], bringt alle Einträge auf das kgV L der Nenner und prüft die Identität exakt in F₂[t]. Mutationstest: ein geänderter Eintrag ergibt 216 Fehler.

```text
3x2x27-r133-gf3-g2.json  (p = 3)      324 Paare, 0 Fehler; 104 × (1,1), 29 × (2,2); Δ_A = Δ_B = 0
3x2x27-r133-gf4-g2.json  (GF(4), 0b111) 324 Paare, 0 Fehler; gleiche Typen
3x2x27-r133-q-23.json    (ℚ exakt)    324 Paare, 0 Fehler; Nenner 1, 2, 3, 4, 6, 8, 12, 16, 32, 64
3x2x27-r133-f2t-g2-readable.json      26244 Identitäten, 0 Fehler; L vom Grad 28
3x2x13-r64-gf7/gf11/gf13-g2-small.json je 156 Paare, 0 Fehler; 50 × (1,1), 14 × (2,2); Δ_A = Δ_B = 0
```

Zusätzlich nachgerechnet: L = t⁶(t+1)⁸(t⁴+t³+t²+t+1)(t¹⁰+t⁷+t⁶+t³+1), wie im Bericht angegeben. Nicht eigens nachgerechnet: GF(5), die Zertifikate zu den großen Primzahlen (nicht hochgeladen; durch das ℚ-Zertifikat ohnehin abgedeckt), die H-Prüfungen und der GF(2)-Kern.

**übernommen (Quelle)** — `chatgpt-pappus-g2-ausnahmechar.md`, `chatgpt-g2-klein.md`, `gemini-neon-lagebeurteilung.md`.

**hergeleitet (Prosa)**, vorbehaltlich einer Prüfung nach Abschnitt 5:

- **R_K(⟨3,2,27⟩) ≤ 133 für jeden Körper K ≠ F₂.** Der Weg: Das ℚ-Zertifikat hat nur die Nennerprimzahlen 2 und 3 (kgV 192), gilt also über ℤ[1/6] und damit in jeder Charakteristik außer 2 und 3. Charakteristik 3 deckt GF(3) ab. Ein Körper der Charakteristik 2 mit mindestens drei Elementen enthält ein a ∉ {0, 1}. Ist a keine Nullstelle der Faktoren vom Grad 4 und 10, spezialisiert t ↦ a das F₂(t)-Zertifikat. Andernfalls enthält K den Körper GF(16) oder GF(1024), also GF(4), und das GF(4)-Zertifikat greift. Über GF(2) liegt nur ein Kern mit Abstand (x, σ) = (1, 1) vor, kein Verfahren.
- Die Obergrenze der Steigung ist damit 133/27 ≈ 4,9259 über jedem Körper ≠ F₂.
- **R(⟨3,2,13⟩) = 64 über GF(7), GF(11), GF(13) und deren Erweiterungen**, aus 64 Produkten und Claim A: (24·13 + 7)/5 = 63,8. Steigung höchstens 64/13 ≈ 4,9231 dort. Die Fälle m = 26, 39 und 40 (128, 192, 197) folgen schon aus Addition und sind nichts Neues. Damit ist auch die Aussage in §9 und in der Übergabe überholt, m = 13 sei in allen geprüften Klassen negativ: Der Block e = 2, ℓ = 14 mit x = σ = 0 trägt.

**Zur Lagebeurteilung durch Neon** (geschrieben ohne Kenntnis der beiden neuen Berichte):

- Brauchbar: Prüfliste für die Literatur vor der Einreichung (alle Permutationen, also auch ⟨2,3,m⟩, in Arbeiten von 1970 bis 1995; Anhangstabellen und Repos von Flip-Graph- und SAT-Arbeiten 2024–2026; Wortlaut bei Hopcroft–Kerr). Für die Klasse x = σ = 0 gibt Neon die Formel r/m = 5 − e/(2ℓ − e). Unter der Annahme D̃ ≤ 3ℓ folgt e ≤ ℓ/3 und damit r/m ≥ 24/5. Die Formel ist nachgerechnet; die Annahme ist **offen**.
- Überholt: Der „Zwei-Lift-Trick“ ist durch das ℤ[1/6]-Zertifikat erledigt. Die Fano-Suche über F₂ hat ChatGPT gemacht, ohne Treffer. Den Block m = 13 mit 64 Produkten nennt Neon als Möglichkeit; er liegt jetzt vor.
- Nicht übernehmen: Aussagen wie „exakte Ränge dieser Größe in der Literatur praktisch unbekannt“ oder „Suchverfahren erreichen m = 14 nicht“ sind unbelegt. Sie gehören nicht in einen Eintrag.

**offen** — ⟨3,2,13⟩ über ℚ und den übrigen Körpern; ⟨3,2,27⟩ ≤ 133 über GF(2); Lean für die neuen Zertifikate.

## 11. Nachtrag: ⟨3,2,13⟩ mit 64 Produkten über ℚ und kleinen Körpern

**gerechnet (Programm)** — eigene Prüfer, ohne ChatGPT-Code. Neu ist `begleitchat-pruefung-gf9.py` (GF(9) = F₃[X]/(X²+1), Kodierung a+3b). Im Mutationstest findet es nach einem geänderten Eintrag 26 Fehler.

```text
3x2x13-r64-q-from3.json   ℚ exakt, 156 Paare, 0 Fehler, Nenner 1, 2, 4, 8
3x2x13-r64-q-from11.json  ℚ exakt, 156 Paare, 0 Fehler
3x2x13-r64-q-from13.json  ℚ exakt, 156 Paare, 0 Fehler
3x2x13-r64-gf3-new.json   p = 3,   156 Paare, 0 Fehler
3x2x13-r64-gf5-new.json   p = 5,   156 Paare, 0 Fehler
3x2x13-r64-gf4-new.json   GF(4), 0b111,  156 Paare, 0 Fehler
3x2x13-r64-gf8-new.json   GF(8), 0b1011, 156 Paare, 0 Fehler
3x2x13-r64-gf9-new.json   GF(9), alle 4056 Identitäten, 0 Fehler
```

Alle Zertifikate haben 50 Terme vom Typ (1,1), 14 vom Typ (2,2) und Δ_A = Δ_B = 0.

**hergeleitet (Prosa)**, vorbehaltlich einer Prüfung nach Abschnitt 5:

- **R_K(⟨3,2,13⟩) ≤ 64** gilt in jeder Charakteristik ≠ 2, denn `q-from3` ist eine Identität über ℤ[1/2]. In Charakteristik 2 gilt es für jeden Körper, der GF(4) oder GF(8) enthält.
- Mit Claim A folgt dort **R_K(⟨3,2,13⟩) = 64** und eine Steigung von höchstens 64/13.
- In Charakteristik 2 bleiben Körper ohne GF(4) und ohne GF(8) offen, etwa F₂, GF(32) und F₂(t). Ein symbolischer Lift über F₂(t) wie bei G2 würde alle Körper ≠ F₂ abdecken.
- Über F₂ hat ChatGPT nur Kerne mit U-Rang 38 statt 39 gefunden, kein Verfahren.

**offen** — F₂(t)-Lift für m = 13; F₂.

## 12. Nachtrag: G2 unter ℓ = 14, Messung bei ℓ = 13 (ChatGPT, kein Treffer)

**übernommen (Quelle)** — `chatgpt-g2-unter-14.md`. Die drei Kernzeugen und die Positivkontrolle liegen als `chatgpt-g2-unter-14-best-*.json` im Repo. Die Suchskripte `search.py` und `check.py` blieben im ZIP und sind nicht abgelegt.

**gerechnet (Programm)** — Der Begleitchat hat ein eigenes Skript ohne ChatGPT-Code geschrieben: `begleitchat-pruefung-g2-unter-14.py`. Es nutzt eine eigene Elimination und baut N, W, Q und U nach den Definitionen im Bericht auf.

```text
GF(7)  ℓ=13  rank N 14, m 12, dim W 23, dim U 35 (auch direkt aus U), Q mod W 12, abhängig: Q₁₀
GF(11) ℓ=13  rank N 14, m 12, dim W 23, dim U 35, Q mod W 12, abhängig: Q₁₁
GF(13) ℓ=13  rank N 14, m 12, dim W 23, dim U 35, Q mod W 12, abhängig: Q₁₁
GF(7)  ℓ=14  rank N 15, m 13, dim W 25, dim U 39, Q mod W 14 (Positivkontrolle)
```

Alle drei angegebenen Relationen sind nicht null und liegen in W + K³⊗N. Ihre Träger haben 5, 6 und 5 Terme. Mutationstest: Wird ein Koeffizient geändert, liegt die Relation nicht mehr darin. Bilanz: Bei ℓ = 13 wären m = 12 und r = 6m − ℓ = 59, eins unter 5m. Claim A ergibt dann (24·12 + 7)/5 = 59, also einen exakten Rang mit Steigung 59/12 ≈ 4,9167 < 64/13. **Nicht** nachgerechnet sind die Bedingung H über die 8192 Teilmengen und die Suche selbst.

**hergeleitet (Prosa)**, vorbehaltlich einer Prüfung nach Abschnitt 5:

- Der Befund ist negativ und nur eine Stichprobe: 70 000 Geometrien über GF(7), GF(11) und GF(13), davon 24 937 voll ranggeprüft, kein Kandidat mit x = 0. Der beste Abstand ist (x, σ) = (1, 0).
- Die Lage ist interessant. Bei den drei besten Zeugen ist H erfüllt, die Farben sind direkt, und die lokalen Rangbudgets passen. Es fehlt genau eine Dimension, weil die 13 Q-Erzeuger modulo W eine Relation haben (dim U = 35 statt 36). Das Hindernis ist also die Q-Abhängigkeit, nicht H.
- Die Positivkontrolle bei ℓ = 14 (GF(7), U = 39, H über 16384 Teilmengen) zeigt, dass die Nachimplementierung den bekannten Block wiederfindet.
- Daraus folgt kein Ausschluss für ℓ = 13. Nicht abgedeckt sind andere Geometrien, mehr als drei Mutationspaare, Spaltenrichtungen außer (1, a) mit a ≠ 0, also auch private Terme, und eine vollständige Aufzählung. ℓ = 12 und ℓ = 11 wurden nicht untersucht.

**Zur Einschätzung durch Gemini (Chat mit Justus, nicht abgelegt):** Die Trägergrößen 5, 6 und 5 stimmen. Gemini schließt daraus, die Relation spreche „stark“ für eine Grenze des L9-Templates oder für eine allgemeine Sperre. Das sind beide Möglichkeiten, also folgt daraus keine. Geminis Folgerung R_K(⟨3,2,m⟩) ≤ 5m − ⌊m/13⌋ für m ≥ 3 trägt (Reste 1 und 2 über m = 14 und 15, der Rest über ⟨3,2,k⟩ ≤ 5k für k ≥ 3). Sie gilt derzeit aber nur dort, wo m = 13, 14 und 15 alle vorliegen, also nicht für jeden Körper ≠ F₂, solange der F₂(t)-Lift für m = 13 fehlt. Die Literaturangaben aus Geminis Text (Perminov-Korpus, Fu–Mortazavi) hat der Begleitchat nicht geprüft.

**offen** — ob die Q-Relation bei ℓ = 13 erzwungen ist (das wäre ein Satz für Fable); ℓ ≤ 12; H nachrechnen.

## 13. Nachtrag: ⟨3,2,13⟩ mit 64 Produkten über F₂(t)

**übernommen (Quelle)** — `chatgpt-g2-klein-f2t.md`, Zertifikat `3x2x13-r64-f2t-g2-readable.json` (SHA-256 `e7f09169…`). Es ist ein symbolischer Lift des GF(4)-Kerns mit (t, v) = (t, 1/t).

**gerechnet (Programm)** — Nachgerechnet mit dem eigenen Prüfer `begleitchat-pruefung-f2t-allgemein.py`, ohne ChatGPT-Code: 6084 Identitäten, 0 Fehler, gemeinsamer Nenner L = t⁴ + t² = t²(t+1)². Im Mutationstest meldet der Prüfer nach einem geänderten Eintrag 60 Fehler. Die Typen (50 × (1,1), 14 × (2,2), also Δ_A = Δ_B = 0) sind übernommen, nicht eigens nachgerechnet.

**hergeleitet (Prosa)**, vorbehaltlich einer Prüfung nach Abschnitt 5:

- Ein Körper der Charakteristik 2 mit mindestens drei Elementen enthält ein a ∉ {0, 1}, und dort ist L(a) ≠ 0. Die Spezialisierung t ↦ a ergibt also R_K(⟨3,2,13⟩) ≤ 64. Mit §11 (ℤ[1/2]) und Claim A folgt **R_K(⟨3,2,13⟩) = 64 für jeden Körper K ≠ F₂**.
- **R_K(⟨3,2,m⟩) ≤ 5m − ⌊m/13⌋ für m ≥ 3 und K ≠ F₂.** Schreibe m = 13a + b mit 0 ≤ b ≤ 12. Für a = 0 ist das Hopcroft–Kerr (5m für m ≥ 3). Für a ≥ 1 und b = 0 nimmt man a Blöcke m = 13. Für b ∈ {1, 2} ersetzt man einen davon durch m = 14 bzw. 15 (69 bzw. 74, laut Übergabe über jedem Körper mit mindestens drei Elementen). Für b ≥ 3 kommt ⟨3,2,b⟩ ≤ 5b hinzu (Hopcroft–Kerr, übernommen).
- Die Steigung ist damit höchstens 64/13 über jedem Körper ≠ F₂. G2 (m = 27, 133) folgt aus 64 + 69 und wird für die Obergrenze nicht mehr gebraucht.

**offen** — F₂; m ≤ 12 (vgl. `begleitchat-lesenotiz-fable-dichte-bloecke.md` §2); Lean für m = 13.

## 14. Nachtrag: ⟨3,2,18⟩ mit 89 Produkten über F₂ und die Familienschranke 5m − ⌊m/16⌋

**übernommen (Quelle)** — `chatgpt-b89-universelle-schranke.md` und `3x2x18-r89-gf2.json` (SHA-256 `897a422d…`). Gelesen wurde main am Commit cfcbe1f. Der Lauf erfolgte in der App von Justus, ohne Bridge-Anfrage. Die Skripte (`keim10.py`, `glue.py`, `check_json.py`) und die negativen Flip-Läufe blieben im ZIP. Bau: eine asymmetrische Fano-Kopplung aus einem Neun-Term-Keim (aus M1) und einem neuen Zehn-Term-Keim über eine einzelne Eckzeile, ergänzt nach M7.

**gerechnet (Programm, Begleitchat)** — eigener Prüfer `begleitchat-pruefung-json.py` mit p = 2, ohne ChatGPT-Code:

```text
3x2x18-r89-gf2.json   r 89, keine Nullterme, 216 Einheitenpaare, 0 Fehler; 200 Zufallsproben, 0 Fehler
                      Typen 70 × (1,1), 19 × (2,2); Δ_A = Δ_B = 0; 5m − r = 1
Kontrolle 79er, 84er  192 bzw. 204 Paare, 0 Fehler
Mutationstest         ein w-Eintrag gekippt: 14 Paare und 52 von 200 Proben fehlerhaft
```

Zusätzlich habe ich die Familienschranke als Programm gegengerechnet: Aus den Bausteinen HK (5m für m ≥ 3) und 79, 84, 89 bei m = 16, 17, 18 ergibt die beste Summenzerlegung für jedes m von 3 bis 400 höchstens 5m − ⌊m/16⌋.

**hergeleitet (Prosa)**, vorbehaltlich einer Prüfung nach Abschnitt 5:

- R_K(⟨3,2,18⟩) ≤ 89 für jeden Körper der Charakteristik 2 (binäre Koeffizienten). Für die übrigen Körper folgt 89 schon aus der 13er-Schranke. Mit Claim A gilt also 88 ≤ R_K(⟨3,2,18⟩) ≤ 89 über jedem Körper.
- **R_K(⟨3,2,m⟩) ≤ 5m − ⌊m/16⌋ für jeden Körper K und jedes m ≥ 3, ohne Ausnahme.** Für m = 3 bis 15 gilt HK, für m = 16, 17, 18 gelten 79, 84, 89. Ab m = 19 folgt die Schranke induktiv aus R(m) ≤ R(16) + R(m − 16), weil ⌊(m − 16)/16⌋ = ⌊m/16⌋ − 1 ist. Die Herleitung habe ich von Hand nachvollzogen.
- An der Steigung ändert sich nichts: über F₂ bleibt 79/16, sonst 64/13 (bzw. 123/25 in Charakteristik 11, Lesenotiz Fable §19).
- Für die Einreichung am 13.12. gilt das nur als Prosa-Folgerung, außer der 89er und die Schranke liegen bis dahin in Lean und sind abgeglichen.

**offen** — Lean (Vorschlag von ChatGPT §6: binärer 89er nach dem Muster von `PappusBinary16`, dazu `upper_bound_floor16`).
