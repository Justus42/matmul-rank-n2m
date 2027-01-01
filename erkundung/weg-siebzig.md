Außerhalb der Stufen, ungeprüft, kein Status.
Stand 01.01.2027. Gelesen auf `main` bei `3efacea` (Merge #2250), Übergabe bis zum Eintrag vom 01.01.2027 (LOG 1068). Vorige Fassung: Stand 31.12.2026 bei `b182b44` (#2237).

# Wegdatei: ein Weg für R₂(⟨3,2,14⟩) ≥ 70

Aufträge `opus-wegdatei-siebzig` (`erkundung/auftrag-opus-wegdatei-siebzig.md`) und `opus-wegdatei-siebzig-zwei` (`erkundung/auftrag-opus-wegdatei-siebzig-zwei.md`). Diese Datei legt einen Weg fest und trägt seine Eingänge zusammen. Sie enthält keine neue Mathematik und kein Urteil über Richtigkeit. Maßgeblich bleiben die genannten Dateien. Grundlage ist `erkundung/lage-siebzig.md`, ergänzt um #2228 bis #2235. Die zweite Fassung trägt #2238 bis #2249 und die beiden Methodenpiloten von Dot nach.

**Pfade:** ohne Präfix unter `erkundung/char2-allgemein/`. `mo/` = `erkundung/moonshots/`, `fk/` = `erkundung/moonshots/3213-fanokern/`, `a1x/` = `erkundung/a10-a12/`.

**Marken:** [gg: X #PR] gegengelesen durch X. [ger] nur gerechnet, vom Begleitchat nachgelaufen. [Prosa] nur Prosa (Prüfer gegebenenfalls nachgelaufen, keine Gegenlesung). [Lean-E] Lean in der Erkundung. [Lit] Literatur. [B-0xx] Eintrag in `STATUS.md`. „mit Präz.“ = Urteil „trägt mit Präzisierung“.

**Abkürzungen der 14.8-Kette** (wie in #2233): D = `chatgpt-14-8-bueschel.md`, DV = `chatgpt-14-8-d-vier.md`, DVR = `chatgpt-14-8-d-vier-rest.md`, CX = `codex-14-8-schluss.md`, LÜ = `chatgpt-f2-14-8-luecke.md`, BJ = `opus-f2-14-8-b-gleich-j.md`. A1–A22, B1–B9 und G1 sind die Punkte aus `opus-gegenlesung-eingaenge-siebzig.md` (#2233), (a)–(f) die Punkte aus `antigravity-gegenlesung-14-8-eingaenge.md` (#2228, AGL).

**Abkürzungen der Gegenlesungen seit #2237:** OGL = `opus-gegenlesung-14-8-luecke.md` (#2238, Punkte P1–P6); AGA = `antigravity-gegenlesung-weg-siebzig-a.md` (#2241); AGB = `antigravity-gegenlesung-weg-siebzig-b.md` (#2242); OGW = `opus-gegenlesung-weg-siebzig.md` (#2244); AGN = `antigravity-gegenlesung-naht-b-dreiundzwanzig.md` (#2246, Punkte DV-1 bis OP-4); VL = `opus-volllauf-u-null-rest.md` (#2249). Methodenpiloten: PZ = `chatgpt-methodenpilot-zertifikat.md`, PH = `chatgpt-methodenpilot-hermite.md` (beide Dot, ohne Auftragsdatei, nicht gegengelesen).

**Grenze dieser Datei.** Die Eingänge eines Blatts nehme ich aus der Eingangsliste seiner Gegenlesung oder aus §0/§1 des Berichts. Die Berichte selbst habe ich nicht vollständig nachgelesen. Wo eine Gegenlesung ihre Eingänge nur pauschal nennt („Eingänge in Abschnitt 1“), steht das so da. Die Urteile in dieser Datei sind die der genannten Gegenlesungen, nicht meine.

---

## 1. Baum mit je einer tragenden Fundstelle

Eingang aller Blätter: die Profilliste. Der binäre 69er hat fünf Profile 14.1, 14.2, 14.3, 14.7, 14.8 (`opus-m14-f2-lage.md` §§2–5 [gg: Dot]; Restliste über 2g ≤ d + e, `chatgpt-m15-frobenius-koszul.md` [gg: Opus #1865]).

```
69er über F₂
├─ 14.1, 14.2, 14.3 bei θ = 0 ............................... B1–B3
├─ 14.7 .................................................... B4–B5
├─ 14.8
│  ├─ Rang zwei der H-Relation; D = 2 ...................... B6
│  ├─ (2,1,1), (2,1,2), (2,1,3), (1,2,u) .................. B7–B10
│  ├─ (2,2,1), (2,2,2) ..................................... B11–B14
│  ├─ (2,2,3) .............................................. B15–B19
│  └─ (2,2,4) .............................................. B20–B23
└─ 14.3, θ ≥ 1
   ├─ θ = 1: Gerüst, H1, H2, H3a, H3b ...................... B24–B30
   ├─ H4 (π′ = 4) .......................................... B31–B33
   ├─ H5 (π′ = 3) .......................................... B34–B36
   └─ H6 (π′ = 1, 2)
      ├─ θ = 1; π′ = 1 bei θ = 2 ........................... B37
      ├─ binär, θ ≥ 2 ...................................... B38
      └─ nichtbinär, π′ = 2, θ = 2: u = 2, 0, 1 ............ B39–B41
```

Die Zerlegung in Zweige ist die von `lage-siebzig.md` §1. Ihre Vollständigkeit habe ich nicht neu nachgesehen.

### 1.1 Straffer Zweig und 14.7

| Nr. | Blatt | tragende Fundstelle | Marke |
|---|---|---|---|
| B1 | 14.1, Typ (3,0,0,0) | `chatgpt-typ-3000.md` §§1–4 | gg: Opus #1967 (nur m = 14), mit Korrektur der Rangeingänge |
| B2 | 14.2, Typ (4,0,0,1) | `chatgpt-typ-4001.md` §1 | gg: Opus #1967 |
| B3 | 14.3 bei θ = 0 (fällt mit 14.2) | `opus-m14-f2-lage.md` §0 | gg: Dot; Punkt D in #1967 |
| B4 | 14.7, R1a, R1b, R1c | `chatgpt-bueschel-14-7.md` | gg: Opus #2010 |
| B5 | 14.7, R2 (Rang zwei und drei) | `chatgpt-bueschel-r2.md` | gg: Opus #2010 |

### 1.2 Profil 14.8

| Nr. | Blatt | tragende Fundstelle | Marke |
|---|---|---|---|
| B6 | Rang zwei der H-Relation (alle 16 Hilfstupel); die sechs Tupel mit D = 2; β ≥ 25 auf d ≤ 1 | D §§2–3 | gg: Opus #2016 (GT K1); D §2.1: A22 #2233, mit Präz. |
| B7 | (2,1,1) bei β = 24 | `chatgpt-14-8-rest.md` | gg: Opus #2016 |
| B8 | (2,1,1) bei β = 23, 22 | `chatgpt-14-8-bloecke.md` | gg: Opus #2016 (globaler Test über 61 Schlüssel nachgerechnet) |
| B9 | (2,1,2), (2,1,3) | `chatgpt-14-8-u-zwei.md` | gg: Opus #2023 (GZ K1) |
| B10 | (1,2,1), (1,2,2), (1,2,3) | `chatgpt-14-8-d-eins.md` | gg: Opus #2023 |
| B11 | (2,2,1), (2,2,2): h = 7, D₃-Klasse | `opus-14-8-siebener.md` | gg: Helium #2073, mit Präz. |
| B12 | (2,2,1), (2,2,2): h = 7, dim V_sat = 8 | `opus-14-8-sat8.md` | gg: Helium #2073 |
| B13 | (2,2,1), (2,2,2): h = 7, D₂-Klassen; (2,2,1): h = 6 | `opus-14-8-d2.md` | gg: Helium #2073, mit Präz. |
| B14 | (2,2,2): h = 6, drei Resttafeln | `opus-14-8-kopplung.md` | gg: Helium #2073 |
| B15 | (2,2,3): h = 6 | DVR §2; reiner linearer Zweig bei u = 3, b = 0: LÜ §1.4 (G1-Übertragung) | DVR §2: A15 #2233, mit Präz.; LÜ §1.4: gg Opus #2238 (OGL (c), mit Präz. P4), Antigravity #2242 |
| B16 | (2,2,3): h = 7, r_Y = 0 | DVR §3 | A16 #2233, mit Präz. (trägt ohne A14) |
| B17 | (2,2,3): h = 7, r_Y = 2 | DVR §4 | A17 #2233 |
| B18 | (2,2,3): h = 7, r_Y = 1, b = j(U) = 1; h = 8 bei b = 1 | Normalform (32): BJ §1.2; Register DVR §§5.2–7 (nach der Korrektur des Begleitchats, Nachtrag am Ende von DVR); h = 8: DV §3.3 mit Lemma A (BJ §1.1) | (32): gg Antigravity #2246 (OP-1, trägt); DVR §5.2: DVR-2 mit Präz.; §5.3, §6.1: DVR-3, DVR-4 trägt; §6.2, §7: DVR-5, DVR-6 „trägt nicht“ am gelieferten Lauf (Programmfehler), Korrektur siehe E57; h = 8: OGL (b2), P1 |
| B19 | (2,2,3): b = 0, j(U) = 1; h = 8 und h = 7 (r_Y = 1, auch in Sättigung acht) | LÜ §§1.2, 1.3, 3, 4 | gg: Opus #2238 (OGL (b2), (b3), (e), (f)), Antigravity #2242 (zweite Lesung, mit Präz.) |
| B20 | (2,2,4): h = 6 | DV §5 | A10 #2233, mit Präz. (linearer Zweig über G1) |
| B21 | (2,2,4): Sättigung acht, h = 7 und h = 8 | LÜ §2 | gg: Opus #2238 (OGL (d), mit Präz. P5), Antigravity #2242 |
| B22 | (2,2,4): h = 7, dim V_sat = 7, b < j(U) | LÜ §§3, 4 (Moden 40, 41) | gg: Opus #2238 (OGL (e), (f), mit Präz. P6), Antigravity #2242 |
| B23 | (2,2,4): h = 7, dim V_sat = 7, b = j(U) = 2 | Normalform (42): BJ §1.3; D₃ und verschiedene Außenpunkte: Modus 42 (BJ §2.2, S3); gleicher Außenpunkt: DV §§6.2, 7.1–7.3 | (42): gg Antigravity #2246 (OP-2, mit Präz. P6); Modus 42: OP-4 mit Präz., Lauf vom Begleitchat nachgelaufen (921 s, gleich, nach `stand.yml`); DV §6.2, §7.1: DV-1, DV-2 mit Präz.; §7.2, §7.3: DV-3, DV-4 trägt |

**Naht bei B23 (Stand nach #2246).** Die Naht aus der ersten Fassung ist gegengelesen. AGN §1.1 stellt fest: DV §6.2 (Zeilen 244–248) und der erste Absatz von DV §7.1 benutzten A2/A8. Beides ersetzt die Normalform (42) aus BJ im Zweig b = j(U) = 2 (AGN OP-3, Präzisierung 1). DV §§7.2–7.3 setzen nur (42) und die Sichtbarkeit von U_r voraus. Ebenso benutzt von DVR nur §5.1 die Inklusion. (32) ersetzt §5.1. Nach BJ S7 und AGN OP-3 werden entbehrlich: DV §6.1, der Teil „verschiedene Außenpunkte“ von DV §7.2, die D₃-Zeilen von DVR §6.1 und DVR §5.1. Weiter nötig sind DV §§6.2, 7.1–7.3 (gleicher Außenpunkt) und DVR §§5.2–7 (drei D₂-Modelle). Beide sind jetzt gegengelesen, DVR §§6.2, 7 erst nach der Korrektur.

### 1.3 Profil 14.3, θ ≥ 1

| Nr. | Blatt | tragende Fundstelle | Marke |
|---|---|---|---|
| B24 | θ = 1: π′ = 5 und die kleinen Tupel (13.3-Gerüst) | `opus-14-3-theta.md` | gg: Antigravity #2232, mit Präz. |
| B25 | H1 | `opus-14-3-theta-zwei.md` §§2–3 | gg: Antigravity #2232, mit Präz. (§5.2 nicht tragend) |
| B26 | H2 (a) | `opus-14-3-kappa.md` §4 | gg: Antigravity #2232, mit Präz. (Blöcke 1–4 nachgelaufen, 5–6 nicht) |
| B27 | H2 (b) bei β = (6,9,9); H3b bei (9,8,6), (11,6,6) | `chatgpt-14-3-acht.md` (Sätze A, B) | gg: Opus #2076 |
| B28 | H2 (b) übrige Aufteilungen; H3b billige Lagen; Paketkollision vom Rang zwei | `opus-14-3-normalen.md` | gg: Antigravity #2232 |
| B29 | H3b „voll c₀ / billig d“ | `opus-14-3-h3.md` §3 | gg: Antigravity #2232 |
| B30 | H3a | `chatgpt-14-3-ueberschuss.md` (Satz C) | gg: Opus #2082 |
| B31 | H4 innen (alle aktiven Ω in L), h = 4, 5, 6 | `chatgpt-14-3-h4.md` | gg: Opus #2086 |
| B32 | H4 außen, binäre Masken (2108) | `chatgpt-14-3-theta-zwei-binaer.md` | gg: Helium #2106 |
| B33 | H4 außen, nichtbinäre Masken | `chatgpt-14-3-h4-sym.md` (Schluss der Kette, Bilanz 48 → 44 → 0) | gg: Opus #2149 |
| B34 | H5 bei θ = 1 | `chatgpt-14-3-h5-gleichpunktig.md` (Satz E) | gg: Opus #2094 |
| B35 | H5 binär, θ = 2, 3 | `chatgpt-14-3-theta-zwei-binaer.md` | gg: Helium #2106 |
| B36 | H5 nichtbinär, θ = 2, 3 | `chatgpt-14-3-h5-ungesaettigt.md` (Schluss der Kette) | gg: Opus #2123 |
| B37 | H6 bei θ = 1 (π′ = 1, 2); π′ = 1, (1,1,0) bei θ = 2 | `chatgpt-14-3-h6.md` (mit `-h6-sechzehn`) | gg: Opus #2098; Lücke L1 dort in §7.3 geschlossen (Herleitung in der Gegenlesung) |
| B38 | H6 binär, θ ≥ 2 | `opus-14-3-h6-rest.md` (Lemma R) | gg: Helium #2133 |
| B39 | H6 nichtbinär, u = 2, (2,1,1) | `antigravity-14-3-h6-u-eins-zwei-rest.md` (Satz P) | gg: Opus #2177 |
| B40 | H6 nichtbinär, u = 0, (0,1,1), θ = 2 | `chatgpt-f2-x-drei-vierzehn.md` (S14, S14a, S14b, J14) | gg: Opus #2230 |
| B41 | H6 nichtbinär, u = 1, (1,1,1), θ = 2, 828 Masken | `chatgpt-f2-h6-u-eins.md` | gg: Opus #2235; Skalartest SΩ.2: 362 von 370 Karten Lean-E (PZ, nicht gegengelesen, nur relativ zum übergebenen Kartenregister) |

Kein Blatt ist mehr nur Prosa, und die Naht B23 ist gegengelesen. Lean-E hat nur ein Teil von B41 (PZ). Kein Blatt steht als Ganzes in Lean.

### 1.4 Fußnote: doppelte Wege

Nicht tragend, nur zum Abgleich:
- **Straffer Zweig:** straffe Seite des Sechzehner-Satzes (`mo/claude/opus-sechzehner-keimpaare.md`, `-defekt.md`) [gg: Helium #2044, Opus #2045]. Braucht (IH₁₄); der Weg B1–B3 braucht die 55, 60, 65 nicht.
- **14.7:** Satz V0 (`chatgpt-f2-verdrehungspreis.md`) [gg: Helium #2214], kürzer und breitenfrei.
- **14.8:** (V-h)-Weg: V0 für a_Ω = 2 [gg #2214], a_Ω = 3, 4 über `mo/astra-vh-14-8.md` [gg: Opus #2225], dort auf die ältere Kette zurückgeführt. Kubikpreis (`mo/chatgpt-n2m-moonshot-kubikpreis-nacht.md`) [Prosa], 84 von 987 H2-Zeilen offen; nach AGL (e′) deckt die ältere Kette sie.
- **14.8, b = j(U):** BJ rechnet die Fälle im LÜ-Register nach. Die Moden 32 und 42 lassen bei gleichem Außenpunkt (und bei u = 3 auf allen D₂-Modellen) Tafeln stehen (BJ S3, S4, S6). Der Weg steht deshalb für diese Fälle weiter auf DV §7 und DVR §§5.2–7 (B18, B23).
- **H6 bei u = 0:** Profilkette Opus/Antigravity (82 Zeilen offen) und `antigravity-14-3-h6-fuenf.md` §2 (u = 0, n = 2) [B6 #2233, „für lage-siebzig nicht tragend“].
- **θ = 1, (0,0,1):** x.3 I–III (X3-T) [gg #2186, #2191, #2194] neben B24–B30.
- **Klasse θ ≥ 1:** `mo/claude/opus-sechzehner-theta-karte.md` [ger] ordnet 14.3, 14.7, 14.8 ein; der Weg braucht das nicht, weil die Profilliste alle fünf Profile führt.

---

## 2. Eingangsliste

Je Eingang: Marke und die Blätter, die darauf stehen. Die Rekursion endet bei (IH₁₄), Lemma S, B-Nummern und Literatur. Neu gegenüber der ersten Fassung sind die Marken aus #2238 bis #2249 und die Eingänge E55 bis E57.

### 2.1 Grundeingänge

| Nr. | Eingang | Fundstelle | Marke | Blätter |
|---|---|---|---|---|
| E1 | R₂(1) = 6, R₂(2) = 11 | `lean-machbarkeit/opus-f2-lean-plan-zwei.md` Kopf, §4 | Lit (R₂(2) = 11 auch aus Shitov mit Transposition, dort vorgeschlagen) | alle über Lemma S |
| E2 | R₂(k) = 5k, 3 ≤ k ≤ 9 | `lage-n2m.md` §3 | B-043 (k ≤ 6), B-035, B-038, B-045; Lean-E `five_mul_le_rank` | alle |
| E3 | R₂(10) = 50 | `char2-allgemein/opus-lean-k6-k7.md` | Lean-E #1859 (`ten_rank_ge_50`); Prosa gg Helium/Opus | alle |
| E4 | R₂(11) = 55 | `a1x/chatgpt-e11-f2-letzter-datensatz.md`, `opus-lean-m11-rest.md` | Prosa gg (A₁₁: Helium #1699, Opus #1720; E₁₁: Opus #1720, #1733); Lean-E #1864 unter ¬E₁₁, E₁₁ nach `lage-siebzig.md` §3 Lean-E #2022 | B24–B41 (f₃ ≤ 5); nicht B1–B3 |
| E5 | R₂(12) = 60, ohne E₁₁ | `a1x/opus-gegenlesung-m12-ohne-e11.md` | gg: Opus #1974, mit Vorbehalten V1–V3 (Projektionsschritt der C₁₂-Lifts nur nachgelaufen) | B24–B41 (f₂ ≤ 3); nicht B1–B3 |
| E6 | R₂(13) = 65 | `lage-n2m.md` §3 (Nachträge 22./23.12.) | Prosa mit Programmen; nach `stand.yml` (`f2-m13-gesamt`) alle Teile gegengelesen | B24–B41 (f₁ ≤ 1); nicht B1–B3; bei 14.7, 14.8 gilt f₁ ≤ 1 ohne die 65 (`opus-m14-f2-lage.md`, Satz P) |
| E7 | Lemma S | `a1x/fable-beweisarchitektur.md` §3 | gg: Antigravity; Lean-E `paket-k5-k7` | alle |
| E8 | B-040 (24m + 7 ≤ 5R) | `STATUS.md` | B-040 | B1–B3 (S1 bei j = 2, 3); 14.8 (Produktunabhängigkeit, LÜ §0); E36 (über AGA §3) |
| E9 | Hopcroft–Kerr ⟨2,2,9⟩ ≥ 31 (Lit gibt 32), ⟨2,2,10⟩ ≥ 35, über F₂ | Hopcroft–Kerr 1971 Sätze 4, 5; Shitov 2026; Lesart „bilinearer Rang über GF(2)“ aus `palomar/nacharbeit/n-05-bericht.md` §5 | Lit; Lean-Paket J9 nicht begonnen | ⟨2,2,9⟩: 13.3 π′ = 4 (über E6); ⟨2,2,10⟩: B30 (34 < 35), B31 (h = 4), B24 |

(IH₁₄) bezeichnet E1–E6. #2232 berichtigt `lage-siebzig.md` §3: Hopcroft–Kerr gibt ⟨2,2,9⟩ ≥ 32; die Kette braucht 31.

### 2.2 Gemeinsame Eingänge mehrerer Profile

| Nr. | Eingang | Marke | Blätter |
|---|---|---|---|
| E10 | Profilliste `opus-m14-f2-lage.md`; DIM, Kubik, Lemma F, 2g ≤ d + e | gg: Dot; 2g ≤ d + e gg Opus #1865 | alle |
| E11 | FA = `fk/fable-beweisarchitektur-m13.md`: Satz I, (H2), (H4), (H5), (K1) | gg: Antigravity #2241 (AGA §1): Satz I (g), (h*, v, d + e), (d), (H2), (K1) trägt; Satz I (n, s), Kurzantwort 2, (H4), (H5) mit Präz. (normierungsfreie Form; Paare über einer reinen Basis; „straff ⇒ θ = 0“ allgemein über Satz 1). Früher nur Opus #1870 (Familie des Autors) | B3 (H5, Satz I); B4–B5 (H2, K1); B24–B41 (Satz I im Gerüst) |
| E12 | FB = `a1x/fable-beweisarchitektur.md` §§1–5: Lemma H, Lemma P, R1–R3, Satz 2 | gg: Helium #1730 | B1–B3; Satz 2 (Mindestgewicht neun) in B24–B41 |
| E13 | AS §§3–6 (`a1x/codex-astra-a11-a12-f2.md`), OA §§1–2 (`a1x/opus-moonshot-a13-f2.md`), RF (`a1x/chatgpt-a13-restfall.md`) | AS gg Helium #1699; OA gg Antigravity #2241 (AGA §4: trägt, §1.3 mit Präz.: Tabellenfehler OA Z. 73; `rahmen.py 17 --full` nicht gelaufen), dazu Dots Urteil; RF gg Opus #1962 | B1–B3 |
| E14 | (G1)–(G3), `chatgpt-f2-architektur.md` | gg: Opus #1994 | B4–B23; G3 (k_H ≥ 12 − u) in B34–B36 |
| E15 | Lemma F (`a1x/opus-binaerer-schritt-m10-12.md` §1); Θ und Normalenrang 3n − s (`chatgpt-restprofile-9-11.md` §0) | Θ, Normalenrang: gg Opus #2244 (OGW §1.3, mit Präz.: §0 gibt keine Herleitung, sie steht in #2010 §1.1 mit (A2)); Lemma F: Opus #1691 (m = 10), #2010 §1.1 (m = 14, feste Farbe), Autor ebenfalls Opus; `restprofile-9-11` ohne Eintrag in `stand.yml` | B4–B5 |
| E16 | Z = `chatgpt-14-7-ziel-b.md` (Restliste, c = 4, j ≤ 1, Graphpaar-Tafel) | gg: Opus #1973 | B4–B5 |
| E17 | GP = `fk/gegenlesung-paarzahl.md` §§3.4, 4 (Graphpaar-, Einzel-, Dreierzerlegung, Y-Pfade) | gg: Antigravity #2241 (AGA §2: trägt; §3.4 erster Schritt und §4 Kanalzerlegung mit Präz. zur Generizität) | B4–B5; über DV §1.2 B15–B23; LÜ §0 |

### 2.3 Eingänge der 14.8-Kette

| Nr. | Eingang | Marke | Blätter |
|---|---|---|---|
| E18 | D §§2–3: Spezialisierung bei ω, eindeutige Relation R, RP₁, RP₂, j(U) ≤ 1 bei u = 3, ≤ 3 bei u = 4 | gg: Opus #2016; §2.1: A22 #2233 (mit Präz.), AGL (a) übernommen | B6–B23 |
| E19 | DV §1.1 Definitionen und Schranken b ≤ j(U), dim K₁ ≤ j + b | A1 #2233 | B11–B23 |
| E20 | DV §1.1 letzter Satz (K₁^Ω = P₁(z)K₀) | trägt nicht (A2 #2233). LÜ benutzt ihn nicht (OGL (a)). Bei b = j(U) gilt er als Lemma A (BJ §1.1, gg #2246) | — |
| E21 | DV §1.2 (23 reine Richtungen, B_pur) | A3 #2233 | B11–B23 |
| E22 | DV §2 Sättigung, Register `f4-high.txt` (1784 Zeilen) | AGL (a) #2228; Eingangs-SHA-256 in AGN §1.2 gleich | B11–B14, B18–B23 |
| E23 | DV §3.1 Ein-Normalen-Verbot, Torsionsfreiheit | A4 #2233 | B18–B23 |
| E24 | DV §3.3, Teil u ≤ 2 (h ≤ 7) | A6 #2233, mit Präz. | B11–B14 |
| E25 | DV §4, Klassifikation j(U) = 3 (Koszul-Schritte) | A9 #2233, mit Präz. (Koszul-Schritte [Ü]); die elementare Fassung in LÜ §3.1 (j(U) = 2) hat OGL (e) nachvollzogen [H]; DV §4 selbst bleibt nach OGL Schlusszeile [Ü] | B21–B23 |
| E26 | DV §6.3 binäre Normalform (7) | AGL (b) #2228, mit Präz. | B11, B13, B19, B22 |
| E27 | DV §8.1, §8.2 (h = 6-Register, 20 Bahnen bei u = 1) | A11 #2233 (§8.1), AGL (c) #2228 (§8.2) | B13–B14 |
| E28 | DVR §1 Blockformen, (1)–(3); §3.1 die drei D₃-Quotientenformen | A13, A16 #2233; §3.1 (`classify3.py`): gg Antigravity #2246 (DVR-1, mit Präz.: das Programm prüft nur paarweise Unabhängigkeit, ein eigenes Skript bestätigt Rang 4 und g_k ≠ 0 an allen 1312 D₃-Masken) | B15–B19, B22, B23 |
| E29 | CX §2 (zwei rohe Kanäle, c = 3/4), §3 Syzygientest, §4 Blockkosets | AGL (d) #2228; A20, A21 #2233 | B11–B14 |
| E30 | G1: 1495 h = 6-Tafeln ohne Ω-Bedingung, Brent-voll 0; Übertragung auf u = 3 | [N] in #2233 §1.5; Übertragung LÜ §1.4: gg Opus #2238 (OGL (c), mit Präz. P4: der Grund ist Monotonie), Antigravity #2242 | B15, B20 |
| E31 | `opus-14-8-sat8.md` §§1.1–1.5 (Normalform Sättigung acht) | gg: Helium #2073; in LÜ §2.3 unabhängig nachgerechnet (`normalcheck.py`, 189 Räume); PH §1.1 rechnet dieselben 189 Räume ohne GF(128) nach [ger] | B12, B19, B21 |
| E32 | LÜ §1.1 μ-Kanal (lokaler Dreiraum), Gegenmodell M | gg: Opus #2238 (OGL (b1), mit Präz. P3: der Klammerzusatz „bereits K₁ = K₁^Ω“ ist unbegründet und entbehrlich), Antigravity #2242 | B19, B21, B22; über BJ §0 auch B18, B23 |
| E55 | Identifikation der normierten mit den rohen Syzygien (DV §1.1, §4, §6.2) | Eingang, von keiner Gegenlesung eigens hergeleitet: OGL P6, BJ §0, AGN OP-2 führen ihn als [Ü] | B21–B23 (LÜ §2 Rekonstruktion von K₁^Ω, LÜ §3.1 j(U) = 2, (42)) |
| E56 | Lemma A (K₁^Ω = P₁K₀ bei b = j(U)); Normalformen (32), (42) (BJ §§1.1–1.3) | gg: Antigravity #2246 (OP-1 trägt; OP-2 mit Präz., Eingang E55) | B18, B23 |
| E57 | Korrektur von `chatgpt-14-8-d-vier-rest/h7/rank1-orbits.py` (Nachtrag des Begleitchats in DVR, neue Referenzen, `begleitchat-lauf-dvr-korrektur.txt`) | [ger]; Ergebnis (237 Vertreter, zwölf Überlebende nach dem Punktpreis, alle fallen in der Farbauswahl) gleich dem lokalen Reparaturlauf in AGN §1.3; der Text von DVR §7 nennt weiter „acht“ | B18 |

### 2.4 Eingänge der 14.3-Kette (θ ≥ 1)

| Nr. | Eingang | Marke | Blätter |
|---|---|---|---|
| E33 | Gerüst `opus-14-3-theta.md` §§1–3 (x = 9, dim V = 27, Paarbasis, Lemma H, Farbunverträglichkeit); darin aus FA auch (K2)–(K4), (K6)–(K8) | gg: Antigravity #2232; (K2)–(K4), (K6)–(K8): Opus #1870 (Familie des Autors), Übertrag auf m = 14 in `chatgpt-gegenlesung-m14-lage.md` §4.1 K2 (Dot); in AGA nicht Gegenstand (AGA §0, Teil 2 Punkt 3) | B24–B41 |
| E34 | PD = `fk/chatgpt-13-3-pi-drei.md` §2 (Pakettheorie); `fk/chatgpt-13-3-pi-vier.md` §2 | PD gg Opus #1899; pi-vier gg Opus #1908 | B24–B37 |
| E35 | KD = `mo/claude/opus-satz-k-d-allgemein.md`: Sätze K, D, Lemma P | gg: Antigravity Helium #2093 (AG-KD) | B33–B37, B41 (K4, K6) |
| E36 | K5 (κ₀ ≤ 14), `fk/fable-beweisarchitektur-m13.md` §9 | gg: Antigravity #2241 (AGA §3, mit Präz.): über die Vervollständigung aus ML §4.1 K1 relativ zu B1–B2, E8, E10, E11 abgeleitet; ein Ausschluss des Astra-Datensatzes bei (14, 15) wird nicht gebraucht; kein Zirkel | B37; bei B31 §6 nach DH4 Q3 entbehrlich |
| E37 | Sätze A, B, B′, Kriterium (I) (`chatgpt-14-3-acht.md`, `opus-14-3-normalen.md` §§2.1–2.3); Normalenrang 12 (`opus-14-3-kappa.md` §4.1) | gg: Opus #2076; Antigravity #2232 | B26–B29, B34–B37 |
| E38 | Satz C (`chatgpt-14-3-ueberschuss.md`), Ergänzungslemma (`opus-14-3-h3.md` §2.1) | gg: Opus #2082; Antigravity #2232 | B29–B31 |
| E39 | Satz E (`chatgpt-14-3-h5-gleichpunktig.md` §3) | gg: Opus #2094 | B34, B37 |
| E40 | Vorstufen H4 außen nichtbinär: `-h4-nichtbinaer`, `-h4-rest`, `-h4-transporter`, `-h4-gruppencode`, `-h4-klebung`, `-h4-achter`, `-h4-asym` | gg: Helium #2112, #2148; Opus #2149 | B33 |
| E41 | Vorstufen H5: `chatgpt-14-3-h5.md`, `-h5-theta-eins`; `-h5-nichtbinaer`, `-rest`, `-saettigung` (KMC, UC1–UC3, Neunerpreis, S*) | gg: Opus #2094; Opus #2123 | B34, B36; KMC/UC auch B41 |
| E42 | Vorstufen H6 binär: `opus-14-3-h6-theta-zwei.md`, `-h6-ungesaettigt.md` | gg: Helium #2112, #2122 | B38 |
| E43 | H6 §1 (Q), Sätze F–H (`chatgpt-14-3-h6.md`) | gg: Opus #2098 | B37–B41 |

### 2.5 Eingänge der H6-Zweige bei θ = 2, nichtbinär

| Nr. | Eingang | Marke | Blätter |
|---|---|---|---|
| E44 | OBU `opus-14-3-h6-budget.md` §§2–5; OHS `opus-14-3-h6-saettigt.md` §§2–5 | gg: Antigravity #2183 | B39–B41 |
| E45 | ONB `opus-14-3-h6-nichtbinaer.md` §3.1 (15 K-Typen) | gg: Antigravity #2242 (AGB §1.3, mit Präz.: eigene Herleitung der Liste; Tabellenzelle Z. 51 druckt 18 statt 15; Nebenbefund in AG-E Z. 66: sechs statt drei ausgeschlossene Tripel) | B41 (über E47) |
| E46 | AG endrest, AG n-eins, AGU, AGRN, AG2 §§5–8 (Satz P, Restregister §6.2 mit `mnew = 1`) | gg: Opus #2177 | B39, B41 |
| E47 | AG-E `antigravity-14-3-h6-einbettung.md` (κ₀ = 12 bei ρ′ = 0, u = 1, s_* = 0) | B1–B5 #2233, mit Präz.; Volllauf ktype 1, 2 mit `--no-noref`: Opus #2244 (OGW §1.2, trägt; Summenprobe stimmt, die früheren `noref`-Fälle fallen alle) | B41 |
| E48 | FÜNF `antigravity-14-3-h6-fuenf.md` §§3.1–3.2 (dc = 0; s_* = 1 fällt) | B7, B8 #2233 | B41 |
| E49 | Vollständigkeit der AG-Hebung bei maximalen Satz-P-Auswahlen und Bahnvertretern (`lift.cpp`, `orb_cache`, `maximal_satzp_h6`) | gg: Opus #2244 (OGW §1.1, trägt: Monotonie aller Schritte in der Maske [H], Gegenproben G1–G3 [N]); Satz P selbst steht auf E46 | B39, B41 |
| E50 | OST Satz 1′ (`opus-14-3-h6-u-null-rest.md` §4.2), §§4.1, 4.3 | gg: Antigravity #2232, mit Präz. | B40, B41 |
| E51 | `opus-14-3-h6-u-null-rest.md` §3 (κ₀ = 12, ρ′ = 0, s_* = 1, `FULL=1`), benutzt in x.3 VIII §2.3 | gg: Antigravity #2242 (AGB §1.2, mit Präz.: `FULL=1` dort nicht gelaufen); Volllauf `FULL=1` auf allen 61 914 Modellen: VL #2249, Zusammenfassung bytegleich zu `ref/e1.summary.txt` | B40 |
| E52 | `opus-14-3-h6-codewort-inzidenz.md` (Fall-II-Rest k = 1, r = 2) | gg: Antigravity #2232, mit Präz. | B40 |
| E53 | Register `opus-14-3-h6-fall-zwei/ref/register.txt` (13 offene Zeilen) | gg: Antigravity #2242 (AGB §1.4, mit Präz.: Abgleich und Prüferlauf; Lemma P, Lemma F (i), Lemma Z₂, Vollständigkeit von `fall2.py` und das Vorregister ORA nicht neu hergeleitet) | B40 (über E52) |
| E54 | x.3 I–XIII: E8, PR⁺, CQ8, B10/GL10, T11/G11, N12/S12, Br12, Br13/C13/J13/K13, 74 Restkarten aus XIII; Abhängigkeit VIII → IX an NR/GNR | gg: Antigravity #2186, #2191, #2194, #2199, #2205; Opus #2200; Helium #2218, #2224 | B40; VIII §2, §4, XI–XIV §§1–4 auch B41 |

**Beleggrenze LÜ §5** (Stand nach #2246): DV §2 (E22) hat AGL gelesen. Die geometrische Ableitung der drei D₃-Normalformen (E28) hat AGN gelesen. Die übrige h = 6-Kette außer G1 (E27, E29) haben AGL und #2233 gelesen. DVR §4 bei r_Y = 2 in Sättigung sieben (B17) steht auf A17 #2233. Offen bleibt davon nur E55.

**Gesamturteil #2235** (ungelesene Eingänge von B41, alle oben geführt), mit dem Stand nach #2249:

| Eingang nach #2235 | jetzt |
|---|---|
| κ₀ ≤ 11 bei ρ′ = 0 (E47) | Volllauf #2244 |
| Reduktion auf h = 5, n = 1; AG2-Restregister §6.2; Satz P; KMC/UC1–3 (E41, E46) | unverändert gg #2177, #2094, #2123 |
| Vollständigkeit der AG-Hebung (E49) | gg #2244 |
| (IH₁₄) mit Lemma S (E1–E7) | unverändert |
| QΩ aus H6/Q (E43) | gg #2098 |
| x.3 VIII–XIV im Wortlaut (E54) | gg wie oben |
| K-Typen (E45, über E47) | gg #2242 |

---

## 3. Restliste

Gegenleser aus einer anderen Modellfamilie als der Autor. Urteile sind die der genannten Gegenlesung. „Erledigt“ heißt hier nur: Es gibt eine solche Gegenlesung, und ihr Urteil ist nicht „trägt nicht“. Was die Gegenlesung selbst nur übernommen hat, steht in §3.2.

### 3.1 Die Zeilen der ersten Fassung

| Rang | Gegenstand | Ergebnis | PR, Leser, Urteil | Blätter danach |
|---|---|---|---|---|
| 1 | E11 FA: Satz I, (H2), (H4), (H5), (K1) | erledigt | #2241 Antigravity: Satz I (g, h*, v, d + e, d), (H2), (K1) trägt; Satz I (n, s), Kurzantwort 2, (H4), (H5) mit Präz. | B3–B5, B24–B41 frei von E11 in den genannten Teilen; (K2)–(K4), (K6)–(K8) siehe §3.2, R3 |
| 2 | E17 GP §§3.4, 4 | erledigt | #2241 Antigravity: trägt; §3.4 erster Schritt und §4 Kanalzerlegung mit Präz. (Generizität) | B4–B5, B15–B23 frei von E17 |
| 3 | LÜ ganz (E32, B19, B21, B22; G1-Übertragung E30 für B15) | erledigt | #2238 Opus: kein Punkt trägt nicht; (a)–(e) mit Präz. P1–P6, (f), (g) trägt. #2242 Antigravity (zweite Lesung: W₀-Quotient, Hebungswechsel samt RHS, Vollständigkeit der Schlüsselsuche): mit Präz. | B15, B19, B21, B22 ohne ungelesene LÜ-Schritte; Rest E55 (P6) |
| 4 | E49 Vollständigkeit der AG-Hebung | erledigt | #2244 Opus: trägt | B39, B41 frei von E49 |
| 5 | E36 K5 und der Astra-Datensatz bei (14, 15) | erledigt | #2241 Antigravity: mit Präz. (relativ zu B1–B2, E8, E10, E11; der Datensatz wird nicht gebraucht) | B37 frei von E36 |
| 6 | Naht B23: DV §§6.1, 6.2, 7 im Fall b = j(U) = 2 | erledigt | #2243 Opus (BJ): Normalformen (32), (42), Moden 32, 42. #2246 Antigravity: DV-1, DV-2 mit Präz., DV-3, DV-4 trägt; DVR-1, DVR-2 mit Präz., DVR-3, DVR-4 trägt; **DVR-5, DVR-6 trägt nicht** (Programmfehler in `rank1-orbits.py`, gelieferter Lauf und Achter-Tafel in DVR §7); OP-1 trägt, OP-2 bis OP-4 mit Präz. Korrektur durch den Begleitchat (E57) | B23 ohne Naht; B18 steht auf der korrigierten Rechnung (E57) |
| 7 | E51 `opus-14-3-h6-u-null-rest.md` §3 (`FULL=1`) | erledigt | #2242 Antigravity: mit Präz. (`FULL=1` nicht gelaufen); #2249 Opus: Volllauf bytegleich zur Referenz. #2249 ist ein Lauf, keine Lesung | B40 frei von E51 |
| 8 | E45 ONB §3.1 (K-Typen) | erledigt | #2242 Antigravity: mit Präz. (Herleitung der 15 Typen; Tabellenzelle 18 statt 15) | B41 frei von E45 |
| 9 | E47 Volllauf ktype 1, 2 mit `--no-noref` | erledigt | #2244 Opus: trägt | B41 frei vom Stichprobenvorbehalt |
| 10 | E53 Register `opus-14-3-h6-fall-zwei` | erledigt als Abgleich | #2242 Antigravity: mit Präz. (Abgleich und Lauf; Lemmata und ORA nicht neu hergeleitet) | B40 (nur Abgleich) |
| 11 | E15 `chatgpt-restprofile-9-11.md` §0 (Θ, Normalenrang) | erledigt für Θ und Normalenrang | #2244 Opus: mit Präz. (§0 gibt keine Herleitung; sie steht in #2010 §1.1 mit (A2)) | B4–B5 frei in diesem Teil; Lemma F und die übrigen Gleichungen von §0 siehe §3.2, R4, R5 |
| 12 | E13 OA §§1–2 | erledigt | #2241 Antigravity: trägt; §1.3 mit Präz. (Tabellenfehler OA Z. 73) | B1–B3 frei von E13; `rahmen.py 17 --full` nicht gelaufen (§3.2, R7) |
| 13 | E9 Lesart Hopcroft–Kerr über GF(2) als bilinearer Rang | **offen** | keine Lesung; Lean-Paket J9 nicht begonnen | B24, B30, B31 direkt, über E6 alle θ ≥ 1 |

### 3.2 Was offen bleibt

Sortiert nach der Zahl der Blätter, die darauf stehen.

| Nr. | Gegenstand | Grund | Blätter | Vorschlag |
|---|---|---|---|---|
| R1 | E9 Lesart Hopcroft–Kerr über GF(2) | Literatur, im Projekt nicht gelesen; eine Lesung ersetzt das Lean-Paket nicht | 3 direkt, über E6 alle 18 von 14.3 θ ≥ 1 | Lean-Paket J9 (Shitov 7n ≤ 2R(⟨2,2,n⟩) und Transposition), siehe §4.3 |
| R2 | (K2)–(K4), (K6)–(K8) aus FA (in E33) | AGA §0 stellt fest: Die Teile sind von Opus #1870 gelesen (Familie des Autors Fable) und in `chatgpt-gegenlesung-m14-lage.md` §4.1 K2 von Dot auf m = 14 übertragen. AGA hat sie nicht selbst gelesen und bittet um eine Entscheidung (Teil 2 Punkt 3) | 18 (B24–B41) | entscheiden, ob die Übertragung durch Dot als Lesung aus einer anderen Familie zählt; sonst Helium |
| R3 | E55 normierte gegen rohe Syzygien (DV §1.1, §4, §6.2) | Eingang in OGL P6, BJ §0, AGN OP-2; keine Gegenlesung leitet ihn her | 3 (B21–B23) | Helium oder Opus, klein; zusammen mit R6 |
| R4 | Lemma F bei m = 14 an fester nichtbinärer Farbe (Teil von E15) | gelesen von Opus #1691 (m = 10) und #2010 §1.1 (m = 14); der Autor ist ebenfalls Opus. OGW hat diesen Teil nicht gelesen | 2 (B4–B5) | Helium oder Dot |
| R5 | `chatgpt-restprofile-9-11.md` §0: dim A = d, dim L₀ = g + d, dim C = 3m + g + d | OGW Teil 2 Punkt 2 [V]: nicht hergeleitet, gehen über Lemma D und die Fehlertripel in andere Blätter ein. Welche Blätter der 70 sie brauchen, habe ich nicht festgestellt | zu klären (nach OGW über E33 B24–B41) | zuerst feststellen, ob der Weg sie braucht |
| R6 | DV §4 Koszul-Schritte (E25) außerhalb von j(U) = 2 | OGL Schlusszeile: nur [Ü]; A9 #2233 mit Präz. | 3 (B21–B23), soweit nicht durch LÜ §3.1 ersetzt | mit R3 lesen |
| R7 | `a1x/opus-moonshot-a13-f2/rahmen.py 17 --full` | in AGA nicht gelaufen (dort etwa 10–15 min geschätzt); die Symmetriereduktion hat AGA im Code nachvollzogen | 3 (B1–B3) | Rechenlauf (Begleitchat) |
| R8 | Markenabgleich in `stand.yml` | siehe §3.4 | – | Begleitchat |

### 3.3 Restvorbehalte aus den Gegenlesungen

Nicht offen, aber mit Vorbehalt gelesen. Die Fassung des Vorbehalts steht in der jeweiligen Gegenlesung.

- **Aus der ersten Fassung, unverändert:** E5 (V1–V3), E6 (C₁₂-Projektionsschritt nur nachgelaufen), B26 (Kontrollblöcke 5–6 nicht nachgelaufen), B41 (#2235 hat LPΩ und SΩ.3 als entbehrlich gezeigt).
- **OGL P1:** LÜ ersetzt die alte Kette nur für b < j(U). Die Fälle b = j(U) stehen auf BJ, DV §§6.2–7.3 und DVR §§5.2–7 (B18, B23).
- **OGL P2:** DV §2 (1784 Masken) und DV §6.3 stehen auf AGL; DVR §3.1 jetzt auf AGN (DVR-1).
- **OGL P3:** Der Klammerzusatz „bereits K₁ = K₁^Ω“ in LÜ §1.1 ist unbegründet und entbehrlich. Gebraucht wird nur W(V) ⊂ P₁K₁^Ω (auch AGB §1.1 (b)).
- **OGL P4:** Die G1-Übertragung auf u = 3 trägt über Monotonie, nicht über den Satz in LÜ §1.4.
- **OGL P5:** Die Unabhängigkeit der q(v)-Komponenten in LÜ §2 ist nur Prosa. Beleg ist die Rangprüfung `assert len(B)==3` in `phi.py`.
- **OGL P6:** siehe R3 (E55).
- **AGB §1.1 (a):** Im Rang-eins-Fall (Modus 31) lässt `rowdata()` unsichtbare φ_i-Koordinaten weg. AGB begründet für alle sieben Formen, dass das zulässig ist. AGB Teil 2 Punkt 1 schlägt dafür ein eigenes Lemma vor [V].
- **AGB §1.1 (c):** `Bas` speichert keine reduzierte Zeilenstufenform; das Pivot-Argument trägt über die Linearität von `B.red`.
- **AGA §1:** (H4) braucht Paare über einer reinen *Basis*. Satz I (n, s) gilt in der normierungsfreien Form, die Zwei-Gleichungs-Form nur bei ℓ_{v,0}(t) ≠ 0. Die Kurzantwort „13.2 und 13.3 in zwei Basen“ gilt nur bei θ = 0; die Blätter benutzen nur die Invarianten.
- **AGA §3:** E36 ist relativ zu B1–B2, E8, E10, E11 abgeleitet.
- **AGN DV-1, DV-2, DVR-1, DVR-2, OP-3, OP-4:** Präzisierungen im Text bzw. zu Programmfiltern (`classify3.py` prüft nur paarweise; `rank1-seeds.py` beschränkt `same` verlustfrei auf p ∈ {1, 3}). OP-4: AGN konnte den Lauf von BJ innerhalb von 30 Minuten nicht abschließen; nach `stand.yml` hat der Begleitchat ihn nachgelaufen (921 s, gleich).
- **AGN DVR-5, DVR-6 und E57:** Der Fehler ist korrigiert, die Referenzen sind neu. Der Text von DVR §7 nennt weiter „die letzten acht“; der Nachtrag am Ende von DVR berichtigt auf zwölf. Eine Lesung der Korrektur selbst gibt es nicht. Ihr Ergebnis stimmt aber mit dem Reparaturlauf überein, den AGN vor der Korrektur unabhängig gerechnet hat.
- **AGB §1.3:** Errata in ONB §3.1 Z. 51 (18 statt 15) und AG-E Z. 66 (sechs statt drei ausgeschlossene Tripel); betreffen nach AGB nur den Prosatext [V dort].
- **AGB §1.4:** E53 ist nur als Abgleich gelesen; B40 benutzt über E52 nur die 13 Zeilen mit k = 1, r = 2.
- **OGW §1.1:** E49 trägt relativ zu Satz P und UC2/3 als notwendigen Bedingungen (E46).
- **OGW §1.2:** E47 trägt relativ zu den K-Typen (E45) und der Modellerzeugung in OHS (E44).

### 3.4 Marken: Abgleich mit `erkundung/stand.yml`

Abgeglichen am Stand von `stand.yml` bei `3efacea`. Ich ändere `stand.yml` nicht.

**Widersprüche zwischen `stand.yml` und den Gegenlesungen:**

| Eintrag in `stand.yml` | dort | nach den Gegenlesungen | betrifft |
|---|---|---|---|
| `f2-14-3-theta`, `f2-14-3-theta-zwei`, `f2-14-3-kappa`, `f2-14-3-h3`, `f2-14-3-normalen-zweige` | gerechnet, „nicht gegengelesen“ | gg Antigravity #2232 | B24–B26, B28, B29, E33 |
| `f2-14-3-h6-codewort-inzidenz` | Prosa, „nicht gegengelesen“ | gg Antigravity #2232, mit Präz. | E52 (B40) |
| `f2-14-3-h6-fuenf` | Prosa, „nicht gegengelesen“ | §§3.1–3.2 gelesen in #2233 (B7, B8) | E48 (B41) |
| `f2-14-8-zwei-wege` (CX) | gerechnet, „nicht gegengelesen“ | CX §§2–4 gelesen in AGL (d) #2228 und A20, A21 #2233 | E29 (B11–B14) |
| `f2-14-3-h6-u-null-rest` | `gelesen_von`: #2242 (§3), „Opus (#2249, Volllauf FULL=1)“ | §§4.1–4.3 (OST Satz 1′) auch gg #2232. #2249 sagt von sich „Keine Gegenlesung des Texts“ und hat denselben Modellhersteller wie der Autor; nach der Legende (gegengelesen = Prosa, von einem anderen Modell gelesen) gehört es nicht unter `gelesen_von` | E50, E51 |
| `f2-14-3-h6-einbettung` | `gelesen_von`: nur „Opus (#2244, Volllauf ktype 1, 2)“ | dazu #2233 B1–B5 (mit Präz.) | E47 |
| `f2-lean-ten-rank-50` | Marke gerechnet | der Hinweis dort sagt: Pakete bauen in Actions ohne `sorry`, Achsen nur die drei Standardaxiome; nach der Legende passt Lean in der Erkundung, wie in E3 dieser Datei | E3 |
| `a13-f2-abstieg` | Marke gegengelesen (Dot, #2241), Hinweis endet mit „nicht gegengelesen“ | Widerspruch innerhalb des Eintrags | E13 |

**Fehlende Einträge:**
- `chatgpt-restprofile-9-11.md` (E15) hat keinen Ergebnis-Eintrag, also keine Marke.
- Für R₂(⟨3,2,14⟩) = 70 über F₂ gibt es keinen Gesamteintrag wie `f2-m13-gesamt` für die 65. `r-3214` führt über F₂ unten 69 (B-040). Die 70 erscheint nur im Wert von `f2-h6-u-eins` („der letzte offene Zweig der 70“).
- DV und DVR haben keinen eigenen Eintrag. Sie stehen unter `f2-14-8-bueschel`, dort jetzt mit AGN in `gelesen_von`.

**Aufgelöst seit der ersten Fassung:** Die Widersprüche bei `f2-14-3-h6-u-null-rest`, `-einbettung` und `f2-14-8-bueschel` aus der ersten Fassung sind in der Marke behoben, nicht ganz in `gelesen_von` (siehe oben). `f2-14-3-h6-nichtbinaer`, `-fall-zwei`, `f2-14-8-luecke`, `f2-14-8-b-gleich-j`, `f2-m13-produktspann`, `f2-m13-paarzahl` stimmen mit dieser Datei überein. `f2-methodenpilot-zertifikat` (Lean-E) und `f2-methodenpilot-hermite` (gerechnet) stimmen mit PZ und PH überein.

---

## 4. Lean-Zuschnitt

Nur Zuordnung und grobe Schätzung. Alle Umfangsangaben sind vermutet. Sie bauen auf `lean-machbarkeit/opus-f2-lean-plan.md` (P70-12, P70-3, P70-7, P70-8: 20–40 Sitzungen für den damals bekannten Teil) und `opus-f2-lean-plan-zwei.md` (§§4–5) auf. Für 14.3 θ ≥ 1 (B24–B41), LÜ und BJ haben beide Pläne kein Paket.

### 4.1 Was die beiden Piloten zeigen

**PZ (Zertifikat).** Dot schließt 362 der 370 Karten des Skalarregisters von B41 (SΩ.2) in Lean 4.36.0 aus, mit `by decide` und ohne `native_decide` und `sorry`.
- Bauform: ein allgemeiner Satz `sound`/`pilot_affine` über alle Parameterbelegungen und alle 512 Stützkombinationen, dazu je Karte ein im Kernel gerechnetes `check c = true`.
- Größe: 321 Zeilen Handcode (`Check`, `Span`, `Affine`, `Quotient`), 731 068 Byte erzeugte Quellen, etwa 43 MB OLean, 25 Module.
- Lauf: beim Begleitchat 515 s auf zwei Kernen, Ausgabe gleich.
- Grenzen, die PZ selbst nennt:
  - Die Vollständigkeit des Kartenregisters ist nicht formalisiert, ebenso der Weg vom hypothetischen 69er zu den Karten.
  - Die Brücke von der Elementzahl eines F₂-Spanns zur Dimension fehlt.
  - Es ist kein Mathlib-Modell und kein Comparator beteiligt.

**PH (Hermite).** Dot ersetzt zwei generische Rechnungen über Erweiterungskörpern durch binäre Rangrechnungen:
- den Rang-drei-Test im τ-Büschel über GF(128) (189 Räume, E31) durch drei F₂-Punkte und einen Hasse-Jet (Lemma J);
- die Mitgliedschaft in K₀, K₁ über GF(512) (1890 φ-Räume, LÜ §2) durch projektive Hermite-Interpolation der Pivotminoren (Lemma H).

Das Ergebnis ist in allen Räumen gleich [ger]. Lean ist dabei nicht gelaufen.

**Folgerung für den Zuschnitt [V].** PZ zeigt, dass sich ein endlicher, monotoner, notwendiger Test als „ein allgemeiner Soundness-Satz plus Kernelrechnung je Fall“ schneiden lässt. PH zeigt, dass viele dieser Tests ohne Erweiterungskörper auskommen. Dann bleibt je Fall nur F₂-Rangrechnung, und die passt zu `decide`. Zu jedem solchen Register gehört aber ein eigener allgemeiner Satz: die **Brücke** vom hypothetischen 69er zur Registereingabe. Sie ist nach PZ §1 der teure Teil. Im Pilotmaß (etwa 2,8 Kernsekunden je Karte) sind Register bis etwa 10⁴ Einträge tragbar. Register mit 10⁵ bis 10⁸ Einträgen brauchen zuerst ein kleineres Zertifikat oder einen allgemeinen Satz.

### 4.2 Blätter nach Schnittform

**(a) Endliche Kernelzertifikate wie der Skalartest.** Jede Zeile braucht zusätzlich ihre Brücke (siehe (b)).

| Blätter | Register | Größe | Bemerkung |
|---|---|---|---|
| B1–B2 | Einrelationentest (35 Dreiermengen), Kapazitätstest bis Budget 18 | klein | direkt |
| B4–B5 | Graphpaar-Tafel, F₄-Spannrechnungen, Quotiententest h = 6 | klein | F₄ oder nach PH binär |
| B6–B10 | zwei universelle F₄-Spannrechnungen, globaler Test über 61 Schlüssel, Lifts UZ, DE | klein | wie B4–B5 |
| B11–B14 | 11 276 Y-Tafeln, 189 Räume, D₂-Tafeln, drei Resttafeln | mittel | 189 Räume nach PH J+ ohne GF(128) |
| B15, B20 | G1 (1495 Tafeln) | mittel | direkt |
| B17, B18 | DVR §4; DVR §§5.2–7 (4992 / 704 / 1280 → 237 → 12 → 0) | mittel | nach der Korrektur E57 |
| B23 | Modus 42 (D₃, verschiedene Außenpunkte); DV §7.2 (108 Tafeln) und Punktpreis §7.3 | mittel | DV §7: 4 749 696 Formen erzeugt, 210 312 getestet (AGN DV-3): für `decide` wohl zu groß, Zertifikat über die 108 Überlebenden [V] |
| B19, B21, B22 | LÜ: 1890 φ-Räume; 774 144 Tafeln (`sat8`); 7424 Treffer und Schlüsselsuche; `full.cpp` mit 63 Mio. Ergänzungsprüfungen | groß | φ-Räume nach PH H+ binär. Für den Rest schlägt OGL Teil 2 Punkt 1 [V] ein kleineres Zertifikat vor: 4224 Λ-Zeugen und der Suchbaum. Dot nennt die 7424 Treffer als kleineres Zertifikat |
| B24–B28 | Registerläufe θ = 1 (`bilanz.py`, `kette.py`, `normalen.py`) | mittel | – |
| B26, B29 | SAT-Ausschluss H2 (a), 14 Klassen UNSAT | – | braucht ein prüfbares UNSAT-Zertifikat (LRAT o. ä.) und einen Prüfer in Lean; PZ §0 nennt das SAT-/RUP-Backend aus OpenAI/math als Option |
| B31–B33, B35 | H4-Suchbäume, Masken 2108, 54 180, 55 965 | mittel bis groß | Baumchecker wie bei B41 |
| B34, B36 | H5-Register (848; 26 162 / 6 540 / 508; 1 040 Zweige) | mittel | – |
| B37, B38 | H6 θ = 1, 33 binäre Restzeilen | klein bis mittel | – |
| B39 | Satz-P-Verletzung an allen gesättigten Auswahlen (`verify_satzp_120.py`) | klein | – |
| B40 | 74 Karten aus XIII, 64 Karten und J14 (4096 Tripel, 51 Bahnen); E51: 61 914 Modelle, 245 736 666 Platzierungsinstanzen | klein bis sehr groß | E51 ist für ein Kernelzertifikat nach Pilotmaß zu groß [V]; ebenso die Register der Vorstufen E53/ORA |
| B41 | 828 Masken; 1020 Karten; SΩ.2 an 370 Karten (**362 Lean-E, PZ**); 2900 Keime; 28 Bäume mit 15 707 Knoten; AG-E (37 396 Modelle, je ktype 65 966 544 Fälle) | mittel bis sehr groß | PZ §5 schlägt als nächsten Schritt die 28 Endbäume vor. AG-E ist nach Pilotmaß zu groß [V] |

**(b) Allgemeine Sätze.** Das sind die Sätze aus der ersten Fassung, dazu die neuen Eingänge und die Brücken.

| Satz | Fundstelle | Blätter | Stand in Lean |
|---|---|---|---|
| Lemma S | E7 | alle | Lean-E (`paket-k5-k7`) |
| Lemma H, Lemma P, Satz 2 (Mindestgewicht neun) | E12 | alle | – |
| Satz I, (H2), (H4), (H5), (K1)–(K8), K5 über die Vervollständigung | E11, E33, E36 | B3–B5, B24–B41 | –; AGA Teil 2 Punkt 2 [V]: (H2), (K1) und GP sind endliche F₂-Linearalgebra, als kleine Module geeignet |
| GP §§3.4, 4 (Sym²-Relation, Hamming-Code H₇, D₄-Zerlegung) | E17 | B4–B5, B15–B23 | – |
| Lemma F, Θ und Normalenrang | E15 | B4–B5 | Lean-E `paket-lemma-f` (Reichweite für m = 14 hier nicht nachgelesen) |
| (G1)–(G3), Paarliste | E14 | B4–B23 | im Plan als I3 |
| Schnittstabilität straffer Verfahren, abstrakter Abstieg | B1, E13 | B1–B3 | im Plan in P70-12 |
| Griesmer-Schranken | `opus-14-3-h6-u-null-rest.md` §4.3 | B31, B36, B40 | – |
| Sätze A, B, B′, Kriterium (I); Satz C, Ergänzungslemma; Sätze K, D, Lemma P; Satz E; Sätze F–H, Formel Q; Lemma R; Satz L, L1; Satz P (AG2); OST Satz 1′; N12/S12, S14/S14a; LQΩ/CQΩ, SΩ.2 | E35–E39, E43, E46, E50, E54, B32, B38–B41 | B24–B41 | – (SΩ.2 nur als Kartenrechnung in PZ; die Formel aus der Geometrie fehlt nach PZ §0) |
| 14.8: D §2.1, Torsionsfreiheit, Ein-Normalen-Verbot | E18, E23 | B6–B23 | – |
| 14.8: μ-Kanal, Lemma A, Normalformen (31), (32), (40), (41), (42), Identifikation E55 | E32, E55, E56 | B18–B23 | – |
| 14.8: Monotonie und Vollständigkeit der Registerstufen (W₀-Quotient, Hebungswechsel, Pivot-Argument der Schlüsselsuche, b-Untergrenze aus der Hülle) | OGL (d)–(f), AGB §1.1 | B19, B21–B23 | – |
| 14.3: Monotonie der AG-Hebung in der Maske | OGW §1.1 | B39, B41 | – |
| Lemmata J und H (binärer Rang über Hasse-Jets, projektive Hermite-Interpolation) | PH §§1–2 | alle Tests mit Auswertung bei ω oder in GF(2^k) [V] | – (Vorbild `BinaryJet` in OpenAI/math, nach PH gelesen, nicht kompiliert) |
| Zählbrücke „Elementzahl des F₂-Spanns = 2^dim“ | PZ §3 | alle Zertifikate nach (a) | fehlt nach PZ |
| Brücken 69er → Register, je Register | PZ §1 | alle Zeilen von (a) | fehlt |

### 4.3 Lesart Hopcroft–Kerr über GF(2) (E9) und Lean-Paket J9

- **Gebrauch:** ⟨2,2,10⟩ ≥ 35 direkt in B24, B30 (34 < 35) und B31 (h = 4). ⟨2,2,9⟩ ≥ 31 in 13.3 π′ = 4, also über E6 in allen Blättern von 14.3 θ ≥ 1. Dazu R₂(2) ≥ 11 (E1) über Lemma S.
- **Stand:** Lit. Hopcroft–Kerr zählen Multiplikationen in der nichtkommutativen Klasse über GF(2). Die Gleichsetzung mit dem bilinearen Rang über F₂ ist eine Lesart aus `palomar/nacharbeit/n-05-bericht.md` §5 (`opus-f2-lean-plan-zwei.md` §4). In `lean/` und `erkundung/**/lean` gibt es nach dem Plan keine untere Schranke für ⟨2,2,n⟩.
- **Ersatz:** J9 = Shitovs Satz 7n ≤ 2·R(⟨2,2,n⟩) nach Yang v3 §2, für ZMod 2 oder jeden Körper, dazu ein Transpositionslemma ⟨3,2,2⟩ ≅ ⟨2,2,3⟩. Der Plan schätzt 3–6 Sitzungen.
- **Was J9 liefert:**
  - n = 10: R ≥ 35.
  - n = 9: R ≥ 32.
  - n = 3: R ≥ 11, also E1 ohne Literatur.

  Die Lesart braucht dann keine eigene Prüfung mehr (Plan-zwei §4 Punkt 3).
- Die Lesart aus anderer Quelle gegenzulesen wäre möglich, ersetzt für einen Lean-Eintrag aber J9 nicht.

### 4.4 Umfang und Reihenfolge

Grobe Schätzung in Sitzungen [V]:

| Block | Inhalt | Sitzungen [V] | Grundlage |
|---|---|---|---|
| J9 | Shitov und Transposition | 3–6 | Plan-zwei §5.1 |
| Z | Zertifikatsrahmen aus PZ ausbauen: Zählbrücke zur Dimension, Lemmata J und H, gemeinsamer Baumchecker; falls die SAT-Klassen bleiben, ein UNSAT-Prüfer | 4–10 | PZ, PH; eigene Schätzung |
| P70-12 | 14.1, 14.2 (B1–B3) | 4–8 | Plan P70-12 |
| P70-7 | 14.7 (B4–B5) | 4–8 | Plan P70-7 |
| P70-8′ | 14.8 (B6–B23), jetzt mit LÜ, BJ, DV §7, DVR §§5–7 | 8–16 | Plan P70-8 (4–8 für den damals bekannten Teil), erweitert |
| P70-3′ | 14.3 θ ≥ 1 (B24–B41) | 25–60 | kein Planwert; Plan-zwei schätzt 13.3 θ ≥ 1 bei der 65 auf 13–32, die Kette bei 14 ist länger (H4–H6, x.3 I–XIV, u = 1) |
| P70-Z | Zusammenbau | 1 | Plan |
| **Summe 70** | | **etwa 50–110** | ohne die großen Register, falls sie kein kleineres Zertifikat bekommen |
| (IH₁₄) | 55 ohne Zusatzannahme, 60, 65 in Lean | 56–106 (60 und 65) plus Rest E₁₁ | Plan-zwei §5.3 |

Die großen Register (E51, AG-E, `sat8`, `full.cpp`) sind darin nicht geschätzt. Ob sie ein kleineres Zertifikat oder einen allgemeinen Satz bekommen, ist offen.

**Reihenfolge [V]:**
1. **J9.** Unabhängig und klein. Entfernt R1 und die Hypothese R(2) ≥ 11 aus allen Endsätzen ab 60.
2. **Zertifikatsrahmen Z und zweiter Pilot an B41.** Die 28 Endbäume, wie PZ §5 vorschlägt. Damit ist der endliche Teil von B41 bis auf AG-E geschnitten, und der Durchsatz ist gemessen, bevor die großen Register geplant werden.
3. **14.8 (P70-8′), parallel 14.7 und 14.1/14.2.** 14.8 steht jetzt ganz auf gegengelesenen Eingängen bis auf E55 (R3). Die mittleren Register (G1, DV §2, DVR §§5–7, DV §7 über die 108 Überlebenden) passen nach PH binär in den Rahmen Z.
4. **14.3 θ ≥ 1: allgemeine Sätze.** Satz I samt (K1)–(K8), Sätze A–H, K, D, P, R, L, OST 1′; dann die mittleren Register H1–H5 und θ = 1.
5. **Große Register zuletzt,** nach einer Reduktion: E51 (245 Mio. Platzierungsinstanzen), AG-E (je ktype 66 Mio. Fälle), LÜ `sat8` und `full`/`key`. OGL Teil 2 Punkt 1 gibt für LÜ einen Ansatz [V]. Für E51 und AG-E nennt keine der gelesenen Dateien einen.
6. **Zusammenbau P70-Z.** Mit (IH₁₄) als Hypothesen in der Form von Plan §4.2. Unbedingt erst, wenn 55, 60 und 65 in Lean stehen.

---

## Schlusszeile: was bis zu einem Palomar-Eintrag für die 70 fehlt

1. **Mathematisch, relativ zu gegengelesenen Eingängen:**
   - R1: die Lesart Hopcroft–Kerr. Sie fällt mit J9 weg.
   - R2: eine Entscheidung zu (K2)–(K4), (K6)–(K8).
   - R3: eine Lesung von E55 (normierte und rohe Syzygien), zusammen mit R6.
   - R4: eine Lesung von Lemma F bei m = 14 aus einer anderen Modellfamilie.
   - R5: die Klärung, ob der Weg die übrigen Gleichungen von `restprofile-9-11` §0 braucht.
   - R7: ein Rechenlauf.

   Sonst steht jedes Blatt B1–B41 nach den Gegenlesungen auf gegengelesenen Eingängen. Die Restvorbehalte in §3.3 sind dabei mitzuführen.
2. **Lean:**
   - Von der 70 selbst liegen nur 362 Karten aus B41 in Lean-E (PZ).
   - Es fehlen alle 41 Blätter, die Brücken vom 69er zu den Registern und der Zusammenbau, grob 50–110 Sitzungen [V], ohne die großen Register.
   - Dazu kommen die Eingänge (IH₁₄) als Lean-Sätze: die 55 ohne Zusatzannahme, die 60 und die 65. Nach Plan-zwei sind das 56–106 Sitzungen für 60 und 65.
3. **Danach, im Projekt:**
   - die Überführung in den Hauptbaum `lean/`;
   - die Prüfung nach Abschnitt 5 des Protokolls und der Status, den nur Justus setzt;
   - die Pflege von `stand.yml` (§3.4).

   Die Obergrenze R₂(⟨3,2,14⟩) ≤ 70 ist schon Teil von B-043.

---

## Offenlegung

- Eine Sitzung, keine Subagenten, keine Fremdmodell-Anfragen, kein Rechenlauf, kein Lean-Lauf.
- Gelesen:
  - `CLAUDE.md`; der Auftrag; die vorige Fassung dieser Datei;
  - ganz: OGL, AGA, AGB, BJ, OGW, VL, PZ, PH;
  - AGN Urteilstafel, §§1.1–1.4 und Teil 2; DVR Nachtrag des Begleitchats (Zeilen 284–297);
  - `begleitchat-lauf-methodenpilot-zertifikat.txt`;
  - `lean-machbarkeit/opus-f2-lean-plan.md` (Stellen zu P70), `opus-f2-lean-plan-zwei.md` §4 und §5;
  - die Marken der hier geführten Einträge in `stand.yml` (Ergebnisse, Aufträge, Palomar, `r-3210` bis `r-3214`);
  - `begleitchat-uebergabe.md` (Einträge vom 30.12. bis 01.01.);
  - die Dateiliste der Commits `5bf468c` und `6cab5c4`;
  - den Kopf von `a1x/opus-binaerer-schritt-m10-12.md`.
- Nicht gelesen: `PROTOKOLL.md` außer dem Kopf und dem Anfang von Abschnitt 3, `STATUS.md` außer der ersten Zeile, `LOG.md` außer einem Blick auf das Ende, `archiv/`, `pruefvermerke/`, `versuche/`. Den Auftrag habe ich außerhalb der Stufen ausgeführt.
- Mir wurden keine Prüfurteile eingeblendet.
- Diese Datei ändert weder `stand.yml` noch einen Status.
