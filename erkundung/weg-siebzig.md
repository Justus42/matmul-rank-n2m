Außerhalb der Stufen, ungeprüft, kein Status.
Stand 31.12.2026. Gelesen auf `main` bei `b182b44` (Merge #2236), Übergabe bis zum Eintrag vom 31.12. (Reparatur der 14.8-Lücke). Die Gegenlesung `opus-gegenlesung-14-8-luecke` ist nicht zurück (kein Zweig, keine Datei auf `main`) und steht hier als offen.

# Wegdatei: ein Weg für R₂(⟨3,2,14⟩) ≥ 70

Auftrag `opus-wegdatei-siebzig` (`erkundung/auftrag-opus-wegdatei-siebzig.md`). Diese Datei legt einen Weg fest und trägt seine Eingänge zusammen. Sie enthält keine neue Mathematik und kein Urteil über Richtigkeit. Maßgeblich bleiben die genannten Dateien. Grundlage ist `erkundung/lage-siebzig.md`, ergänzt um #2228 bis #2235.

**Pfade:** ohne Präfix unter `erkundung/char2-allgemein/`. `mo/` = `erkundung/moonshots/`, `fk/` = `erkundung/moonshots/3213-fanokern/`, `a1x/` = `erkundung/a10-a12/`.

**Marken:** [gg: X #PR] gegengelesen durch X. [ger] nur gerechnet, vom Begleitchat nachgelaufen. [Prosa] nur Prosa (Prüfer gegebenenfalls nachgelaufen, keine Gegenlesung). [Lean-E] Lean in der Erkundung. [Lit] Literatur. [B-0xx] Eintrag in `STATUS.md`. „mit Präz.“ = Urteil „trägt mit Präzisierung“.

**Abkürzungen der 14.8-Kette** (wie in #2233): D = `chatgpt-14-8-bueschel.md`, DV = `chatgpt-14-8-d-vier.md`, DVR = `chatgpt-14-8-d-vier-rest.md`, CX = `codex-14-8-schluss.md`, LÜ = `chatgpt-f2-14-8-luecke.md`. A1–A22, B1–B9 und G1 sind die Punkte aus `opus-gegenlesung-eingaenge-siebzig.md` (#2233), (a)–(f) die Punkte aus `antigravity-gegenlesung-14-8-eingaenge.md` (#2228, AGL).

**Grenze dieser Datei.** Die Eingänge eines Blatts nehme ich aus der Eingangsliste seiner Gegenlesung oder aus §0/§1 des Berichts. Die Berichte selbst habe ich nicht vollständig nachgelesen. Wo eine Gegenlesung ihre Eingänge nur pauschal nennt („Eingänge in Abschnitt 1“), steht das so da.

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

Die Zerlegung in Zweige ist die von `lage-siebzig.md` §1. Ihre Vollständigkeit habe ich nicht neu geprüft.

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
| B15 | (2,2,3): h = 6 | DVR §2 | A15 #2233, mit Präz.; der reine lineare Zweig bei u = 3, b = 0 steht auf der G1-Übertragung LÜ §1.4 [Prosa] |
| B16 | (2,2,3): h = 7, r_Y = 0 | DVR §3 | A16 #2233, mit Präz. (trägt ohne A14) |
| B17 | (2,2,3): h = 7, r_Y = 2 | DVR §4 | A17 #2233 |
| B18 | (2,2,3): h = 7, r_Y = 1, und h = 8, jeweils außer b = 0, j(U) = 1 | DVR §§5–7 (mit DV §3.3) | A19 #2233, mit Präz. (trägt im Fall b = 1); A7 |
| B19 | (2,2,3): b = 0, j(U) = 1; h = 8 und h = 7 (r_Y = 1, auch in Sättigung acht) | LÜ §§1.2, 1.3, 3, 4 | Prosa; Gegenlesung `opus-gegenlesung-14-8-luecke` offen |
| B20 | (2,2,4): h = 6 | DV §5 | A10 #2233, mit Präz. (linearer Zweig über G1) |
| B21 | (2,2,4): Sättigung acht, h = 7 und h = 8 | LÜ §2 | Prosa; Gegenlesung offen |
| B22 | (2,2,4): h = 7, dim V_sat = 7, b < j(U) | LÜ §§3, 4 (Moden 40, 41) | Prosa; Gegenlesung offen |
| B23 | (2,2,4): h = 7, dim V_sat = 7, b = j(U) = 2 | DV §§6–7 | **Naht**, siehe unten |

**Naht bei B23.** #2233 (§1.1, Tafel „Betroffene Stellen“) führt DV §§6.1, 6.2, 7.1 als offen, weil sie auf DV §4 erstem Absatz (h − 5 ≤ b, also h ≤ 7 und b = 2) stehen. LÜ ersetzt diesen Absatz für b < j(U) und schließt h = 8 in Sättigung acht ohne Annahme an b aus (LÜ §2.2). Für j(U) = 2 = b gilt nach #2233 §1.1 die Inklusion K₁^Ω = P₁(z)K₀. Ob DV §§6–7 im Fall b = j(U) = 2 damit ohne DV §4 ersten Absatz tragen, steht in keiner der gelesenen Dateien ausdrücklich. LÜ §0 übernimmt aus DV §6.3 nur die binäre Normalform und nennt §§6.1, 6.2, 7 nicht. DV §§6.1, 6.2, 7 haben keine eigene Gegenlesung.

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
| B41 | H6 nichtbinär, u = 1, (1,1,1), θ = 2, 828 Masken | `chatgpt-f2-h6-u-eins.md` | gg: Opus #2235 |

Kein Blatt hat die Marke Lean-E. Drei Blätter (B19, B21, B22) sind nur Prosa, eines (B23) ist eine Naht.

### 1.4 Fußnote: doppelte Wege

Nicht tragend, nur zum Abgleich:
- **Straffer Zweig:** straffe Seite des Sechzehner-Satzes (`mo/claude/opus-sechzehner-keimpaare.md`, `-defekt.md`) [gg: Helium #2044, Opus #2045]. Braucht (IH₁₄); der Weg B1–B3 braucht die 55, 60, 65 nicht.
- **14.7:** Satz V0 (`chatgpt-f2-verdrehungspreis.md`) [gg: Helium #2214], kürzer und breitenfrei.
- **14.8:** (V-h)-Weg: V0 für a_Ω = 2 [gg #2214], a_Ω = 3, 4 über `mo/astra-vh-14-8.md` [gg: Opus #2225], dort auf die ältere Kette zurückgeführt. Kubikpreis (`mo/chatgpt-n2m-moonshot-kubikpreis-nacht.md`) [Prosa], 84 von 987 H2-Zeilen offen; nach AGL (e′) deckt die ältere Kette sie.
- **H6 bei u = 0:** Profilkette Opus/Antigravity (82 Zeilen offen) und `antigravity-14-3-h6-fuenf.md` §2 (u = 0, n = 2) [B6 #2233, „für lage-siebzig nicht tragend“].
- **θ = 1, (0,0,1):** x.3 I–III (X3-T) [gg #2186, #2191, #2194] neben B24–B30.
- **Klasse θ ≥ 1:** `mo/claude/opus-sechzehner-theta-karte.md` [ger] ordnet 14.3, 14.7, 14.8 ein; der Weg braucht das nicht, weil die Profilliste alle fünf Profile führt.

---

## 2. Eingangsliste

Je Eingang: Marke und die Blätter, die darauf stehen. Die Rekursion endet bei (IH₁₄), Lemma S, B-Nummern und Literatur.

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
| E8 | B-040 (24m + 7 ≤ 5R) | `STATUS.md` | B-040 | B1–B3 (S1 bei j = 2, 3); 14.8 (Produktunabhängigkeit, LÜ §0) |
| E9 | Hopcroft–Kerr ⟨2,2,9⟩ ≥ 31 (Lit gibt 32), ⟨2,2,10⟩ ≥ 35, über F₂ | Hopcroft–Kerr 1971 Sätze 4, 5; Shitov 2026; Lesart „bilinearer Rang über GF(2)“ aus `palomar/nacharbeit/n-05-bericht.md` §5 | Lit | ⟨2,2,9⟩: 13.3 π′ = 4 (über E6); ⟨2,2,10⟩: B30 (34 < 35), B31 (h = 4), B24 |

(IH₁₄) bezeichnet E1–E6. #2232 berichtigt `lage-siebzig.md` §3: Hopcroft–Kerr gibt ⟨2,2,9⟩ ≥ 32; die Kette braucht 31.

### 2.2 Gemeinsame Eingänge mehrerer Profile

| Nr. | Eingang | Marke | Blätter |
|---|---|---|---|
| E10 | Profilliste `opus-m14-f2-lage.md`; DIM, Kubik, Lemma F, 2g ≤ d + e | gg: Dot; 2g ≤ d + e gg Opus #1865 | alle |
| E11 | FA = `fk/fable-beweisarchitektur-m13.md`: Satz I, (H2), (H4), (H5), (K1) | `stand.yml`: gerechnet. Ob die benutzten Sätze einzeln gegengelesen sind, habe ich nicht festgestellt. | B3 (H5, Satz I); B4–B5 (H2, K1); B24–B41 (Satz I im Gerüst) |
| E12 | FB = `a1x/fable-beweisarchitektur.md` §§1–5: Lemma H, Lemma P, R1–R3, Satz 2 | gg: Helium #1730 | B1–B3; Satz 2 (Mindestgewicht neun) in B24–B41 |
| E13 | AS §§3–6 (`a1x/codex-astra-a11-a12-f2.md`), OA §§1–2 (`a1x/opus-moonshot-a13-f2.md`), RF (`a1x/chatgpt-a13-restfall.md`) | AS gg Helium #1699; OA nur Dots Urteil (`chatgpt-straffe-kette-13-3.md`); RF gg Opus #1962 | B1–B3 |
| E14 | (G1)–(G3), `chatgpt-f2-architektur.md` | gg: Opus #1994 | B4–B23; G3 (k_H ≥ 12 − u) in B34–B36 |
| E15 | Lemma F (`a1x/opus-binaerer-schritt-m10-12.md` §1); Θ und Normalenrang 3n − s (`chatgpt-restprofile-9-11.md` §0) | Lemma F gg Opus #1691 (für m = 10); `restprofile-9-11` ohne Marke in `stand.yml` | B4–B5 |
| E16 | Z = `chatgpt-14-7-ziel-b.md` (Restliste, c = 4, j ≤ 1, Graphpaar-Tafel) | gg: Opus #1973 | B4–B5 |
| E17 | GP = `fk/gegenlesung-paarzahl.md` §§3.4, 4 (Graphpaar-, Einzel-, Dreierzerlegung, Y-Pfade) | ger (Autor Claude Code) | B4–B5; über DV §1.2 B15–B23; LÜ §0 |

### 2.3 Eingänge der 14.8-Kette

| Nr. | Eingang | Marke | Blätter |
|---|---|---|---|
| E18 | D §§2–3: Spezialisierung bei ω, eindeutige Relation R, RP₁, RP₂, j(U) ≤ 1 bei u = 3, ≤ 3 bei u = 4 | gg: Opus #2016; §2.1: A22 #2233 (mit Präz.), AGL (a) übernommen | B6–B23 |
| E19 | DV §1.1 Definitionen und Schranken b ≤ j(U), dim K₁ ≤ j + b | A1 #2233 | B11–B23 |
| E20 | DV §1.1 letzter Satz (K₁^Ω = P₁(z)K₀) | trägt nicht (A2 #2233); entbehrlich bei u ≤ 2 und b = j(U); LÜ benutzt ihn nicht | — |
| E21 | DV §1.2 (23 reine Richtungen, B_pur) | A3 #2233 | B11–B23 |
| E22 | DV §2 Sättigung, Register `f4-high.txt` (1784 Zeilen) | AGL (a) #2228; LÜ §5: „nicht erneut kontrolliert“ | B11–B14, B18–B23 |
| E23 | DV §3.1 Ein-Normalen-Verbot, Torsionsfreiheit | A4 #2233 | B18–B23 |
| E24 | DV §3.3, Teil u ≤ 2 (h ≤ 7) | A6 #2233, mit Präz. | B11–B14 |
| E25 | DV §4, Klassifikation j(U) = 3 (Koszul-Schritte) | A9 #2233, mit Präz. (Koszul-Schritte [Ü]); LÜ §3.1 rechnet sie elementar nach [Prosa] | B21–B23 |
| E26 | DV §6.3 binäre Normalform (7) | AGL (b) #2228, mit Präz. | B11, B13, B19, B22 |
| E27 | DV §8.1, §8.2 (h = 6-Register, 20 Bahnen bei u = 1) | A11 #2233 (§8.1), AGL (c) #2228 (§8.2) | B13–B14 |
| E28 | DVR §1 Blockformen, (1)–(3); §3.1 die drei D₃-Quotientenformen | A13, A16 #2233; geometrische Eingangsableitung der D₃-Formen nach LÜ §5 nicht erneut kontrolliert | B15–B19, B22 |
| E29 | CX §2 (zwei rohe Kanäle, c = 3/4), §3 Syzygientest, §4 Blockkosets | AGL (d) #2228; A20, A21 #2233 | B11–B14 |
| E30 | G1: 1495 h = 6-Tafeln ohne Ω-Bedingung, Brent-voll 0 | [N] in #2233 §1.5; Übertragung auf u = 3 in LÜ §1.4 [Prosa] | B15, B20 |
| E31 | `opus-14-8-sat8.md` §§1.1–1.5 (Normalform Sättigung acht) | gg: Helium #2073; in LÜ §2.3 unabhängig nachgerechnet (`normalcheck.py`, 189 Räume) | B12, B19, B21 |
| E32 | LÜ §1.1 μ-Kanal (lokaler Dreiraum), Gegenmodell M | Prosa | B19, B21, B22 |

### 2.4 Eingänge der 14.3-Kette (θ ≥ 1)

| Nr. | Eingang | Marke | Blätter |
|---|---|---|---|
| E33 | Gerüst `opus-14-3-theta.md` §§1–3 (x = 9, dim V = 27, Paarbasis, Lemma H, Farbunverträglichkeit) | gg: Antigravity #2232 | B24–B41 |
| E34 | PD = `fk/chatgpt-13-3-pi-drei.md` §2 (Pakettheorie); `fk/chatgpt-13-3-pi-vier.md` §2 | PD gg Opus #1899; pi-vier gg Opus #1908 | B24–B37 |
| E35 | KD = `mo/claude/opus-satz-k-d-allgemein.md`: Sätze K, D, Lemma P | gg: Antigravity Helium #2093 (AG-KD) | B33–B37, B41 (K4, K6) |
| E36 | K5 (κ₀ ≤ 14), `fk/fable-beweisarchitektur-m13.md` §9 | über E11 gerechnet; bedingt auf den Ausschluss eines Astra-Datensatzes bei (14, 15) (`opus-gegenlesung-dot-h4.md` Q3) | B37; bei B31 §6 nach Q3 entbehrlich |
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
| E45 | ONB `opus-14-3-h6-nichtbinaer.md` §3.1 (15 K-Typen) | Prosa (Prüfer bestätigt die Liste rechnerisch, leitet sie nicht her; B2 #2233) | B41 (über E47) |
| E46 | AG endrest, AG n-eins, AGU, AGRN, AG2 §§5–8 (Satz P, Restregister §6.2 mit `mnew = 1`) | gg: Opus #2177 | B39, B41 |
| E47 | AG-E `antigravity-14-3-h6-einbettung.md` (κ₀ = 12 bei ρ′ = 0, u = 1, s_* = 0) | B1–B5 #2233, mit Präz.; Volllauf ktype 1, 2 nur im Bericht, im Prüfer Stichprobe (Schritt 20) | B41 |
| E48 | FÜNF `antigravity-14-3-h6-fuenf.md` §§3.1–3.2 (dc = 0; s_* = 1 fällt) | B7, B8 #2233 | B41 |
| E49 | Vollständigkeit der AG-Hebung bei maximalen Satz-P-Auswahlen und Bahnvertretern (`lift.cpp`, `orb_cache`, `maximal_satzp_h6`) | in #2235 (f) als feinste übernommene Stelle genannt, nicht eigens gegengelesen | B39, B41 |
| E50 | OST Satz 1′ (`opus-14-3-h6-u-null-rest.md` §4.2), §§4.1, 4.3 | gg: Antigravity #2232, mit Präz. | B40, B41 |
| E51 | `opus-14-3-h6-u-null-rest.md` §3 (κ₀ = 12, ρ′ = 0, s_* = 1, `FULL=1`), benutzt in x.3 VIII §2.3 | Prosa; in #2232 ausdrücklich nicht nachgelaufen | B40 |
| E52 | `opus-14-3-h6-codewort-inzidenz.md` (Fall-II-Rest k = 1, r = 2) | gg: Antigravity #2232, mit Präz. | B40 |
| E53 | Register `opus-14-3-h6-fall-zwei/ref/register.txt` (13 offene Zeilen) | Prosa (`stand.yml`); in #2232 abgeglichen | B40 (über E52) |
| E54 | x.3 I–XIII: E8, PR⁺, CQ8, B10/GL10, T11/G11, N12/S12, Br12, Br13/C13/J13/K13, 74 Restkarten aus XIII; Abhängigkeit VIII → IX an NR/GNR | gg: Antigravity #2186, #2191, #2194, #2199, #2205; Opus #2200; Helium #2218, #2224 | B40; VIII §2, §4, XI–XIV §§1–4 auch B41 |

**Beleggrenze LÜ §5** (übernommen in diese Liste): DV §2 (E22), die geometrische Ableitung der drei D₃-Normalformen (E28), die übrige h = 6-Kette außer G1 (E27, E29), DVR §4 bei r_Y = 2 in Sättigung sieben (B17), andere Blätter der 70 und (IH₁₄). Dot bittet, G1 (E30) und die D₃-Normalformen (E28) ausdrücklich aufzunehmen; das ist hier geschehen.

**Gesamturteil #2235** (ungelesene Eingänge von B41, alle oben geführt): κ₀ ≤ 11 bei ρ′ = 0 (E47), Reduktion auf h = 5, n = 1 (E46), AG2-Restregister §6.2 (E46), Satz P (E46), KMC/UC1–3 (E41, E46), Vollständigkeit der AG-Hebung (E49), (IH₁₄) mit Lemma S (E1–E7), QΩ aus H6/Q (E43), x.3 VIII–XIV im Wortlaut (E54).

---

## 3. Restliste: Eingänge und Blätter ohne Gegenlesung

Sortiert nach der Zahl der Blätter, die darauf stehen. Gegenleser aus einer anderen Modellfamilie als der Autor.

| Rang | Gegenstand | Autor | Blätter | Vorschlag |
|---|---|---|---|---|
| 1 | E11 FA (`fk/fable-beweisarchitektur-m13.md`): Satz I, (H2), (H4), (H5), (K1); zuerst feststellen, welche Teile schon über die 13.3-Gegenlesungen gelesen sind | Fable (Anthropic) | 21 (B3–B5, B24–B41) | Helium (Antigravity) oder Dot |
| 2 | E17 GP (`fk/gegenlesung-paarzahl.md` §§3.4, 4) | Claude Code (Anthropic) | 11 (B4–B5, B15–B23) | Helium oder Dot |
| 3 | LÜ ganz (E32, B19, B21, B22; G1-Übertragung E30 für B15) | Dot (OpenAI) | 4 | läuft: `opus-gegenlesung-14-8-luecke` (Opus). Zweite Lesung nach Dots Wunsch (W₀-Quotient, Hebungswechsel mit RHS, Vollständigkeit der Schlüsselsuche): Helium |
| 4 | E49 Vollständigkeit der AG-Hebung | Antigravity (Google) | 2 (B39, B41) | Opus oder Dot; Opus schlägt in #2235 Teil 2 Punkt 2 eine Gegenprobe an nicht maximalen Auswahlen vor |
| 5 | E36 K5 und der Astra-Datensatz bei (14, 15) | Fable / Astra (Codex) | 1 (B37), sonst entbehrlich | Helium |
| 6 | Naht B23: DV §§6.1, 6.2, 7 im Fall b = j(U) = 2 | Dot (OpenAI) | 1 | Opus oder Helium; zusammen mit LÜ lesen |
| 7 | E51 `opus-14-3-h6-u-null-rest.md` §3 (`FULL=1`) | Opus (Anthropic) | 1 (B40) | Helium; dazu Volllauf durch den Begleitchat |
| 8 | E45 ONB §3.1 (K-Typen) | Opus (Anthropic) | 1 (B41) | Helium |
| 9 | E47 Volllauf ktype 1, 2 in AG-E mit `--no-noref` | Antigravity (Google) | 1 (B41) | Rechenlauf (Begleitchat, nach #2233 etwa 45–60 min auf vier Kernen); falls gelesen: Opus |
| 10 | E53 Register `opus-14-3-h6-fall-zwei` | Opus (Anthropic) | 1 (B40, nur als Abgleich) | Helium |
| 11 | E15 `chatgpt-restprofile-9-11.md` §0 (Θ, Normalenrang) | Dot (OpenAI) | 2 (B4–B5) | Opus oder Helium; zuerst Marke klären |
| 12 | E13 OA §§1–2 (nur Dots Urteil) | Opus (Anthropic) | 3 (B1–B3) | Helium |
| 13 | E9 Lesart Hopcroft–Kerr über GF(2) als bilinearer Rang | Lit | 3 direkt (B24, B30, B31), über E6 alle θ ≥ 1 | Lean-Paket J9 (Shitov) nach `opus-f2-lean-plan-zwei.md` §4 ersetzt die Lesart |

Nicht in der Restliste, weil gelesen, aber mit Restvorbehalt: E5 (V1–V3), E6 (C₁₂-Projektionsschritt nur nachgelaufen), E25 (Koszul-Schritte [Ü] in #2233), B26 (Kontrollblöcke 5–6 nicht nachgelaufen), B41 (#2235 hat LPΩ und SΩ.3 als entbehrlich gezeigt).

**Widerspruch zwischen den Quellen:** `stand.yml` führt `f2-14-3-h6-u-null-rest`, `-codewort-inzidenz`, `-einbettung`, `-fuenf`, `-theta`, `-theta-zwei`, `-kappa`, `-h3`, `-normalen-zweige` noch als Prosa bzw. gerechnet. Nach #2232 und #2233 sind sie gegengelesen (OST nur §§4.1–4.3, nicht §3). Diese Datei folgt den Gegenlesungen. `f2-14-8-bueschel` steht in `stand.yml` als gegengelesen; DV und DVR haben erst mit #2233 eine eigene Gegenlesung, und zwar mit dem Urteil „trägt nicht“ an A2, A5, A7, A8, A14, A18.

---

## 4. Lean-Zuschnitt

Nur Zuordnung. Zeitschätzungen stehen allein in `lean-machbarkeit/opus-f2-lean-plan.md` (P70-12, P70-3, P70-7, P70-8: 20–40 Sitzungen für den damals bekannten Teil). Für 14.3 θ ≥ 1 (B24–B41) und die LÜ-Blätter hat der Plan kein Paket, weil sie damals offen waren.

### 4.1 Als allgemeine Sätze formalisierbar

| Satz | Fundstelle | Blätter | Stand in Lean |
|---|---|---|---|
| Lemma S | E7 | alle | Lean-E (`paket-k5-k7`) |
| Lemma H, Lemma P, Satz 2 (Mindestgewicht neun), Satz I | E12, E11 | alle | – |
| (G1)–(G3), Paarliste | E14 | B4–B23 | im Plan als I3 |
| Schnittstabilität straffer Verfahren, abstrakter Abstieg | B1, E13 | B1–B3 | im Plan in P70-12 |
| Griesmer-Schranken (dim ker T ≤ 1 für κ₀ ≤ 13 u. a.) | `opus-14-3-h6-u-null-rest.md` §4.3 | B31, B36, B40 | – |
| Sätze A, B, B′, Kriterium (I) | E37 | B26–B29, B34–B37 | – |
| Satz C, Ergänzungslemma | E38 | B29–B31 | – |
| Sätze K, D, Lemma P (allgemein) | E35 | B33–B37, B41 | – |
| Satz E | E39 | B34, B37 | – |
| Sätze F–H, Formel Q | E43 | B37–B41 | – |
| Lemma R | B38 | B38 | – |
| Satz L, affiner Preis L1 | B32 | B32, B35 | – |
| Satz P (AG2) | B39 | B39, B41 | – |
| OST Satz 1′ | E50 | B40, B41 | – |
| N12/S12, S14 mit S14a (Einpunkt-Sperre) | E54, B40 | B40, B41 | – (#2230 Teil 2 Punkt 3: S14a plus 64-Karten-Zertifikat ersetzt die Kartenbäume) |
| LQΩ/CQΩ, SΩ.2 | B41 | B41 | – |
| 14.8: D §2.1 Spezialisierung bei ω, Torsionsfreiheit (DV §3.1), Ein-Normalen-Verbot | E18, E23 | B6–B23 | – |
| 14.8: μ-Kanal (LÜ §1.1), h = 8 und h = 7 bei u = 3 (LÜ §§1.2–1.3), j(U) = 2 bei u = 4 (LÜ §3.1) | E32, B19, B22 | B19, B21, B22 | – |
| Hopcroft–Kerr bzw. Shitov 7n ≤ 2R(⟨2,2,n⟩) | E9 | über E6 und direkt B24, B30, B31 | Plan-zwei J9 |

### 4.2 Als endliche Zertifikate

| Prüfung | Fundstelle | Blätter |
|---|---|---|
| Einrelationentest (35 Dreiermengen), Kapazitätstest bis Budget 18 | B1 | B1–B2 |
| Graphpaar-Tafel, F₄-Spannrechnungen, Quotiententest h = 6 | B4–B5, E16 | B4–B5 |
| zwei universelle F₄-Spannrechnungen; globaler Test über 61 Schlüssel; Lifts von UZ, DE | B6–B10 | B6–B10 |
| Register DV §2 (1784 Zeilen), DV §8.2 (20 Bahnen), DV §§6–7 (144 Masken), DVR §4 | E22, E27, B23, B17 | B11–B23 |
| Sättigung acht (11 276 Y-Tafeln; 189 Räume), D₂-Tafeln, drei Resttafeln | B11–B14, E31 | B11–B14 |
| G1 (1495 Tafeln) | E30 | B15, B20 |
| LÜ: 1890 Viererräume / 774 144 Tafeln; 7424 Treffer und Schlüsselsuche (Dot: die 7424 Treffer sind das kleinere Zertifikat, nicht die 63 Mio. Tafeln) | B19, B21, B22 | B19, B21, B22 |
| Registerläufe θ = 1 (`bilanz.py`, `kette.py`, `normalen.py` inj) | B24–B28 | B24–B28 |
| SAT-Ausschluss H2 (a), 14 Klassen UNSAT (`cadical153`) – braucht ein prüfbares UNSAT-Zertifikat | B26, B29 | B26, B29 |
| H4-Suchbäume (Achter, asym., sym.), binäre Maskenregister (2108, 54 180, 55 965) | B31–B33, B35 | B31–B33, B35 |
| H5-Register (848 Restmasken; 26 162 / 6 540 / 508; 1 040 Zweige) | B34, B36 | B34, B36 |
| H6-Register θ = 1, binäre Restzeilen (33), AG-E (37 396 Modelle, ktype 0–2) | B37–B38, E47 | B37, B38, B41 |
| x.3: 74 Karten aus XIII, 64 Karten und J14 (4096 Tripel, 51 Bahnen) | B40, E54 | B40 |
| H6 u = 1: 1020 Karten, SΩ.2 an 370 Karten, 2900 Keime, 28 Bäume (15 707 Knoten); tragender Kern nach #2235 Teil 2 Punkt 1: NΩ/Br13/J13/K13, SΩ.2, Keime, Bäume | B41 | B41 |

---

## Offenlegung

- Eine Sitzung, keine Subagenten, keine Fremdmodell-Anfragen, kein Rechenlauf.
- Gelesen: `CLAUDE.md`; der Auftrag; `lage-siebzig.md`; `begleitchat-uebergabe.md` ab 31.12.; `chatgpt-f2-14-8-luecke.md` ganz; `opus-gegenlesung-h6-u-eins.md` ganz; `opus-gegenlesung-eingaenge-siebzig.md` ganz; `antigravity-gegenlesung-opus-eingaenge-siebzig.md` ganz; `chatgpt-f2-h6-u-eins.md` §§0–1; `opus-gegenlesung-x-drei-vierzehn.md` Teil 1 (a)–(c), Schluss, Teil 2; `antigravity-gegenlesung-14-8-eingaenge.md` Übersicht und (a); Eingangsabschnitte von `opus-gegenlesung-typ-3000-4001.md` (1.6), `opus-gegenlesung-bueschel-14-7.md`, `opus-gegenlesung-dot-h6-theta-eins.md` (§1), `opus-gegenlesung-dot-h5-theta-eins.md` (§1), `opus-gegenlesung-dot-h4.md`, `opus-gegenlesung-h4-schluss.md`, `opus-gegenlesung-h5-kette.md`; `lage-n2m.md` §3; `lean-machbarkeit/opus-f2-lean-plan.md` §4, `opus-f2-lean-plan-zwei.md` §4; die Marken in `stand.yml` und die B-Zeilen in `STATUS.md`. `PROTOKOLL.md`, `LOG.md` und `archiv/` habe ich für diesen Auftrag außerhalb der Stufen nicht gelesen.
- Mir wurden keine Prüfurteile eingeblendet.
- Diese Datei ändert weder `stand.yml` noch einen Status.
