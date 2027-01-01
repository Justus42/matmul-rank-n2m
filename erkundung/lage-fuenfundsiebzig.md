Außerhalb der Stufen, ungeprüft, kein Status.
Stand 01.01.2027. Gelesen auf `main` bei `e00566d3f3bc3d2dde49709155987410534b022b` (Merge #2264), Übergabe bis zum Eintrag vom 01.01.2027 (LOG 1076).

# Lagebild: 75 oder 74 für ⟨3,2,15⟩ über F₂

Auftragsnummer `opus-lagebild-fuenfundsiebzig` (`erkundung/auftrag-opus-lagebild-fuenfundsiebzig.md`). Die Datei trägt nur Fundstellen zusammen. Sie enthält keine neue Mathematik und kein Urteil über Richtigkeit. Maßgeblich bleiben die genannten Dateien.

**Quellen:** `begleitchat-uebergabe.md` (bis LOG 1076), `stand.yml` (Einträge bis 01.01., Kopf „24.12.“), `weg-siebzig.md` (Stand 01.01.), die m15-Berichte unter `char2-allgemein/`, `moonshots/astra-lean-kuerzung.md` mit Gegenlesung #2260 und `moonshots/3215-binaer/`. Pfade ohne Präfix liegen unter `erkundung/char2-allgemein/`. Nr. = Zeilenindex 0–50 aus `chatgpt-m15-theta/rows.json`, Tupel (u, d_Ω, q).

**Marken:** [gg: X #PR] gegengelesen durch X. [ger] nur gerechnet, vom Begleitchat nachgelaufen. [Prosa] nur Prosa (Prüfer meist nachgelaufen, keine Gegenlesung). [Lean-E] Lean in der Erkundung. Kein Teil der unteren Seite bei m = 15 ist in Lean.

## Kurz

- **Offen auf der unteren Seite:** (a) 15.3 bei θ = 1 außerhalb (0,0,1): 273 ausgerichtete und 484 verdrehte Paletten. (b) 15.3 bei θ ≥ 2: ganz, dazu gibt es bei m = 15 keinen Bericht. (c) 34 der 51 Zeilen von {15.9, 15.10}, davon alle 18 Qm-Zeilen.
- **Geschlossen ist nur der straffe Zweig** (15.1, 15.2, 15.3 bei θ = 0), gegengelesen über den Sechzehner-Weg. Dazu kommen der Teil (0,0,1) von 15.3 bei θ = 1 [gg] und 17 der 51 Zeilen, die meisten davon nur [ger] oder [Prosa].
- **Die 70 als Eingang:** Sie wird nur über f₁ ≤ 1 gebraucht, und zwar für 15.3 und für die Zeilen mit k_H = 14. Seit #2260 steht sie auf gegengelesenen Eingängen. Mit Astras starker Induktion wird sie kein Eingang mehr sein, sondern ein Fall im selben Beweis.
- **Obere Seite:** Es gibt keinen binären 74er. Von den 21 Fenstern der Dimension 5 sind 9 offen, nicht 13 (siehe §5).

## 1. Untere Seite: Baum der Fälle

Eingang (IH₁₅): R₂(k) = 5k für k ≤ 14. Die Profilliste hat fünf Profile: 15.1, 15.2, 15.3, 15.9, 15.10. Fundstellen: `opus-m15-f2-lage.md` §2 [ger], 2g ≤ d + e aus `chatgpt-m15-frobenius-koszul.md` [gg: Opus #1865] und die Architektur [gg: Opus #1994]. Nach der Theta-Karte [ger] besteht die Klasse θ ≥ 1 aus 15.3 und {15.9, 15.10}. 15.9 und 15.10 haben immer θ ≥ 1 und h* = 1.

```
74er über F₂
├─ straffer Zweig: 15.1, 15.2, 15.3 bei θ = 0 ─ fällt [gg #2044/#2045; zweiter Weg ger]
├─ 15.3, θ ≥ 1 (n = 4, k_H ∈ {11, 12}, 18 lokale Tupel)
│  ├─ θ = 1, (0,0,1) ─ fällt (x.3 I–III) [gg #2186, #2191, #2194]
│  ├─ θ = 1, Rest 2 verdreht ─ π′ = 4 und u > 0 leer [gg #2199]; 484 Paletten OFFEN
│  ├─ θ = 1, Rest 2 ausgerichtet ─ 508 → 273 Paletten [Prosa]; OFFEN
│  └─ θ ≥ 2 ─ OFFEN, kein Bericht bei m = 15
└─ {15.9, 15.10} (51 Zeilen; k_H = 14: Nr. 0, 1, 9–24; k_H = 15: Nr. 2–8, 25–50)
   ├─ 17 Zeilen fallen (Tafel unten)
   └─ 34 Zeilen OFFEN (§2)
```

| Zweig | letzter Ausschluss | Fundstelle | Marke |
|---|---|---|---|
| straffer Zweig (alle drei) | kein straffes Verfahren der Länge 5m − 1 für m ≤ 15, unter (IH_m) | `moonshots/claude/opus-sechzehner-keimpaare.md`, `-defekt.md`, `chatgpt-sechzehner-defekt-m15.md` | gg: Helium #2044, Opus #2045 |
| zweiter Weg: 15.1 Einrelationenrest, 15.2, 15.3 bei θ = 0, ohne die 70 | Sechser-Kosets, Rechtskürzung, Zwölfer | `opus-m15-f2-lage.md` §3; `chatgpt-typ-3000.md`, `-typ-4001.md`, `opus56-moonshot-m14-m15.md` | ger; typ-3000/4001 nur für m = 14 gg (Opus #1967) |
| 15.3, θ = 1, (0,0,1) | X3-T, X3-ZW/ZA, Rest 1 über N2R | `chatgpt-f2-x-drei-satz.md`, `-zwei.md`, `-drei.md` | gg: Antigravity #2186, #2191, #2194 |
| Nr. 5, 6, 33, 35 (D1u1) | Polarrang drei, Rang-17-Hebel | `chatgpt-m15-theta.md` §3 | ger |
| Nr. 9, 10, 12, 15, 16, 18 (R3l) | Quadratkanal am Fano-Punkt | `chatgpt-m15-theta-zwei.md` | ger |
| Nr. 0, 1 (R3e), 21, 22 (R3h rein) | Quadratkanal-Kern; B − 2-Rand bei ℓ₀ = 0 nach ZV §3.2 | `chatgpt-m15-theta-drei.md` §§2–6; `chatgpt-m15-theta-drei-vier.md` §3.2 | ger; ZV Prosa |
| Nr. 8, 15.9 (2,1,1) | dim K₀ = 1: RP; dim K₀ = 2 | `chatgpt-m15-qp-rest.md`; `chatgpt-m15-k0-zwei.md` | gg: Opus #2103; k0-zwei ger |
| Nr. 44, 15.10 (2,2,0) | dim K₀ = 1 bei ε = 0 | `chatgpt-m15-qp-rest.md` | gg: Opus #2103, sofern dim K₀ = 1 dort erzwungen ist (Fable §2.3) |
| Nr. 17, 15.10 (2,1,2) | alle drei Register; m′ = 14 ohne (4) | `chatgpt-m15-r3h-nr17.md`; ZV §3.3 | Prosa |

**Abgleich mit `antigravity-m15-lagebild.md` (26.12., #2136, Prosa).** Dort waren 16 Zeilen ausgeschlossen und 35 offen. Seitdem ist gefallen:
- **Ganz:** Nr. 17 (nr17; ZV ohne (4)) [Prosa].
- **R3h, m′ = 15:** Nr. 13 und 19 bei B* = 26 (Farblift: 552 bzw. 272 Schnitte → 0) [Prosa]. Nr. 11 bei B* = 25 [gg: Opus #2160, Rohrelationssatz].
- **R3h Nr. 14, 20, 23:**
  - h ≥ 8 und h = 7 bei j = 3 [gg: Opus #2165];
  - h = 7, j = 2, m′ = 15, s_k = 2, Faktorfall (`chatgpt-m15-r3h-h-sieben.md`) [Prosa];
  - der ganze B23-Rand (m′ = 14, h = 7, j = 2) über `chatgpt-m15-h-sieben-b23.md`, `-b23-diagonal.md` und `-b23-kern.md` [Prosa];
  - der echte Einpunktfall (H7; für Nr. 23 `chatgpt-m15-sk-eins.md`) [Prosa].
- **Qm, D = 2:**
  - B* ≤ 26 im linearen Sechserraum bei Nr. 26, 28, 34, 36 [gg: #2160];
  - Nr. 38: B* = 27, Einzelblock und u₁ = 0 (`antigravity-m15-qm-d-zwei.md`) [Prosa];
  - Nr. 30: B* = 27 im Zweig (27,0,2) [Prosa].
- **Qm, D = 3:** Bei j = 3 fällt h = 8 und h = 7 bis auf zwei Randmodelle bei u = 1 (`chatgpt-f2-transporterbuedel-pole.md` §6.1) [gg: #2165].
- **15.3:** Die ganze Zeile (0,0,1) bei θ = 1 [gg]. Verdreht π′ = 4 [gg: #2199]. Ausgerichtet 235 von 508 Paletten (`chatgpt-m15-kernkosets.md`) [Prosa].

Damit fallen 17 Zeilen ganz (Tafel oben), 34 bleiben offen. Keine Zeile fällt allein über gegengelesene Berichte ganz. Nr. 8 braucht k0-zwei [ger], Nr. 44 braucht Fable §2.3.

## 2. Offene Zweige

| Zweig | letzte Hängestelle | zuletzt abgelegt |
|---|---|---|
| **15.3, θ = 1, Rest 2, ausgerichtet** (N = F₂⁴, K = F₂³, k_H = 12): 273 Paletten, π′ = 4 noch 7 | Ob die rechte Summe der drei Faktoren einer Ω-Stelle null ist. Ob die K-Fasern zusammen die Rang-12-Normalen und den Ausgabequotienten erzeugen („nächste echte Kopplung“, KC §4). x.3 IV §9: bei N = 4, K = 3 und 18 statt 16 Ω fehlt ein Normalen-Überschusssatz | `chatgpt-m15-kernkosets.md` (01.01.) [Prosa]; davor `chatgpt-f2-x-drei-vier.md` §9 [gg #2199] |
| **15.3, θ = 1, Rest 2, verdreht** (nur m = 15; N binär 5, K₂ = 0): π′ = 1 (0,1,0) 34; π′ = 2 (0,1,0) 102, (0,1,1) 162/24; π′ = 3 (0,1,1) 162 | gleichzeitige Prüfung beider physischer Relationsräume, äußerer Relationsraum H_out^f (IV §9, Punkt 2) | `chatgpt-f2-x-drei-vier.md` [gg #2199]. KC rechnet den verdrehten Teil nicht |
| **15.3, θ ≥ 2** | Kein Register und keine Zweigaufteilung bei m = 15. `opus-werkzeug-transfer.md` §3.3 stellt m = 15 hinter m = 14. Der 14er-Weg B31–B41 (H4–H6, x.3 V–XIV, u = 1) ist nicht übertragen | `opus-m15-f2-lage.md` §5.2 (23.12.) [ger]: Schlussbilanzen der 13.3-Kette mit Spielraum −1 und −2 |
| **Nr. 11** (1,1,2) R3h | B* = 26: zwei Reste mit 29 976 Schnitten. m′ = 14: 97 erreichbare B24-Marken. Die B23-Zuordnung ist nicht konsolidiert | `chatgpt-m15-sk-eins.md` §1.1 [Prosa] |
| **Nr. 13, 19** (1,2,1), (2,2,1) R3h | Nur der m′ = 14-Teil ist offen: Ohne (4) ist B* = 24 möglich, aber keiner Zeile sicher zugeordnet | sk-eins §1.1 [Prosa] |
| **Nr. 14, 20, 23** (D = 4, gemischt) | h = 7, j = 2, m′ = 15, s_k = 1: 495 Kurven-Oberbahnen (L 97/101/190 bei u = 1/2/3, Q 107), alle auf T0–T2. Dazu h ≤ 6 linear: Nr. 14 90 T/1856 Marken, Nr. 20 66 T/680; Nr. 23: 248 Marken, m′ = 14 zwei B24-Marken | sk-eins §5.1 [Prosa] |
| **Nr. 24** (4,2,2) R3h rein | dim K₀ = 2, h ≤ 7, kein Zweikanalregister | Lagebild §3 [Prosa] |
| **Nr. 41, 42** Qp (2,0,2), (2,1,1) | dim K₀ = 1: 30 Modelle (B* = 28). Bei ε = 4 bzw. 2 ist Σ auf E_Y nicht injektiv, Satz R/R4 greift nicht | Lagebild §4.3 [Prosa]; `fable-m15-q-merkmal.md` [gg #2103] |
| **Nr. 47** Qp (3,1,2) | dim K₀ = 1: 42 Modelle (ε = 2); dim K₀ = 2: h = 6; dim K₀ = 3: h ≤ 7 | Lagebild §§4–5 [Prosa] |
| **Nr. 48** Qp (3,2,1) | dim K₀ = 1 fällt [gg #2103]; offen dim K₀ = 2 (h = 6) und 3 (h ≤ 7) | wie Nr. 47 |
| **Nr. 50** Qp (4,2,2) | dim K₀ = 1 fällt (`chatgpt-m15-u-vier.md` [gg: Helium #2112], letzte 6 Modelle `antigravity-m15-u-vier-rest.md` [Prosa]); offen dim K₀ = 2, 3, 4 | wie Nr. 47 |
| **Nr. 2, 3, 25, 27** Q1c | Sättigung bei q = 1 fehlt. Bei Nr. 3 erreichen 43 von 44 I = 0-Modellen die Suchgrenze, 23 Marken mit I > 0 sind nicht getestet | `chatgpt-m15-theta.md` §§5–6 [ger] |
| **Qm, 18 Zeilen** (Nr. 4, 7, 26, 28–32, 34, 36–40, 43, 45, 46, 49) | D = 2 (Nr. 26, 28, 30, 34, 36, 38): Die Register von Roh und QD2 sind nicht gekreuzt, h = 5 nicht aufgezählt. D = 3 (29, 31, 37, 39, 43, 45): kleinere j und h ≤ 6 offen, die Zuordnung der zwei Randmodelle fehlt. D = 4 (32, 40, 46, 49) und Nr. 4, 7: kein Mehrkanalregister | sk-eins §1.3 [Prosa]; `antigravity-m15-qm.md`, `-qm-d-zwei.md` [Prosa] |

**Nicht übertragbar:** V0 (h* = 0) greift bei 15.9 und 15.10 nicht, denn sie haben h* = 1 (`chatgpt-f2-verdrehungspreis.md`, Tafel). (V-h) bei h* = 1 ist offen.

## 3. Eingänge

**Wo die 70 eingeht.** Nach `opus-m15-f2-lage.md` §4 [ger] nur über f₁ ≤ 1:
- **15.3:** Hier ist der Ausschluss von 14.3 bei θ ≥ 1 gleichwertig; das sind B24–B41 der Wegdatei, alle gg. x.3 IV nennt f₁ bei m = 15 ausdrücklich „bedingt unter IH₁₅“.
- **Zeilen mit k_H = 14:** Hier reicht der Ausschluss von 14.8 (B6–B23, gg).
- **Zeilen mit k_H = 15:** f₁ ≤ 1 gilt ohne die 70.
- **Straffer Zweig:** Der zweite Weg kommt ohne die 70 aus. Der Sechzehner-Weg braucht (IH₁₅).

**Kleinere k.** Lemma S bei 15 gibt f₂ ≤ 3 (65), f₃ ≤ 5 (60) und f₄ ≤ 7 (55). Die 65 geht über Satz P′ ein (13.2, 13.3). Die 60 geht über ker ℰ ≥ 3 ein (f₃ auf einem Kernraum der Dimension drei). Ob die Ketten von 15.3, 15.9 und 15.10 darüber hinaus f₂ bis f₄ brauchen, hat niemand festgestellt. Der „Atlas der Rangeingänge“ (`opus-m15-f2-lage.md`, Teil 2, Punkt 5) ist nicht vergeben. Hopcroft–Kerr fällt über J9 weg (§4).

**Eingänge, die weder gegengelesen noch gerechnet sind:**

| Eingang | trägt | Stand |
|---|---|---|
| Projektion (4), B* ≥ B − 1 (`chatgpt-m15-theta-drei.md`) | ältere m′ = 14-Teile von Nr. 11, 13, 14, 19, 20 | ZV beweist nur B − 2 (4′); (4) gilt bei nichtbinärem l, im h = 7-Zweig nur vermutet [Prosa] |
| B23-Kette, h-sieben, sk-eins, nr13/17/19, r3h | R3h Nr. 11–23 | alles Prosa; die allgemeinen Werkzeuge darunter sind gg (#2160, #2165) |
| Lagebild §§3–5: Nr. 24 bei dim K₀ = 1, Nr. 47 von 66 auf 42, Ein-Normalen-Lemma (h ≤ 4 + dim K₀) | Nr. 24, 47, 48, 50 | Prosa |
| `antigravity-m15-u-vier-rest.md` | Nr. 50 bei dim K₀ = 1 | Prosa |
| `antigravity-m15-qm.md` (darin Satz D bei 15 nachgerechnet), `-qm-d-zwei.md` | Qm | Prosa |
| `chatgpt-m15-kernkosets.md` (Satz KC, AR) | 15.3 θ = 1 ausgerichtet | Prosa; Gegenlesung nicht vergeben (Übergabe LOG 1068: mit weiteren m15-Lieferungen bündeln) |
| Fable §2.3 (dim K₀ = 1 erzwungen) | Nr. 44 | übernommen (Lagebild, sk-eins §1.4) |

**Nur gerechnet:**
- `chatgpt-m15-theta.md`, `-theta-zwei.md`, `-theta-drei.md`, `-theta-vier.md`, `-k0-zwei.md` (Dot);
- `opus-m15-f2-lage.md`, `opus56-moonshot-m14-m15.md` und die Theta-Karte (Opus).

Die Qp-Kette ist gegengelesen (#2103). Dabei hat eine Opus-Sitzung den Bericht `opus-m15-qp-farben.md` gelesen, also dieselbe Modellfamilie wie der Autor.

## 4. Übertrag vom Weg zur 70

| Werkzeug | bei m = 15 | Fundstelle |
|---|---|---|
| **J9 binär** (7n ≤ 2R über F₄) | **wörtlich.** R₂(2) ≥ 11 für den Rand von Lemma S, ⟨2,2,9⟩ ≥ 32, ⟨2,2,10⟩ ≥ 35. Ersetzt Hopcroft–Kerr auch in der 13.3-Kette unter der 65. | astra §1 [gg: Opus #2260] |
| **Starke Induktion mit `lemmaS`** | **neue Zahl, gleiche Form.** f(U) ≤ 2j − 1 − [m − j ∈ {1, 2}] folgt für ein kleinstes Gegenbeispiel bis 15, g = 0 bis 15. Die 70 ist dann kein Eingang mehr, sondern der Fall m = 14 im selben Beweis. Ebenso sind 12 und 13 Fälle im selben Beweis (#2260 Punkt 2) | astra §1 [gg #2260] |
| **Fünf einfache Träger, vier Referenzbits** (H6, B40/B41) | **neue Zahl.** Der Satz ist für 12 ≤ m ≤ 15 formuliert. Bei 15 gilt κ₀ = m − 2 = 13, dazu der Neuner mit vier Zusätzen (γ = 10) und γ = 11. Der Teilsatz §7 schließt κ₀ = 13 unter den Daten von §3 aus: θ = 2, ρ′ = 0, g = 0, u ≤ 1, skalare Keilkarte | astra §§3–5, 7 [gg #2260, mit Präz.] |
| **Grenze des Teilsatzes** | fällt weg bei κ₀ = m − 3 = 12, bei u = 2, bei höheren Punktrelationen und bei allgemeiner Verdrehung | astra §7; Auftrag `astra-summenkern-vierzehn` liegt, nur m ≤ 14 |
| **φ-Räume** (Grad 1/2, beidseitiges F₂(z)-Zertifikat) | **das Verfahren wörtlich, die Liste neu.** Bei 15 gibt es keine φ-Liste. Kandidaten wären die F₄- und F₂(z)-Register von R3h (F₄-Atlas in sk-eins §2) [V] | astra §2 [gg #2260] |
| x.3 I–III | wörtlich, schon angewandt (einheitlich für 13 ≤ m ≤ 15) | gg #2186–#2194 |
| x.3 IV, Paletten, N(11,7,8), Griesmer | wörtlich, angewandt; Rest 2 offen | gg #2199 |
| Sätze F, G, H (16-Ω-Skalarzyklen) | **neue Zahl:** 18 statt 16 Ω, Überschusssatz fehlt | IV §9 |
| x.3 V–XIV, Lemma R, B″, Satz P (AG2), h6-u-eins | **neue Zahl und neues Register:** gebaut für 14.3 θ ≥ 2. Bei 15.3 θ ≥ 2 fehlt das Register, und dim D_c ≤ 14 ist zu prüfen | Lagebild §2; werkzeug-transfer §3.3 |
| V0 | **fällt weg** für 15.9 und 15.10 (h* = 1) | verdrehungspreis |
| 14.8-Kette (LÜ, BJ, Büschel) | nicht wörtlich: Bei 15.10 mit k_H = 14 gilt ρ_H = 1, Kodimension eins, das ist neu | `opus-m15-f2-lage.md` §5.3 |
| Zertifikatsrahmen PZ, Hermite PH | wörtlich als Lean-Methode | Wegdatei §4.1 |

**Damit neu angreifbar:**
- **15.3 bei θ = 2, H6-artig** (π′ ≤ 2, κ₀ = 13, ρ′ = 0, u ≤ 1, skalare Keilkarte): Der Kern ist Astras Teilsatz. Es fehlt die Reduktion bis zur Keilkarte bei m = 15, ebenso κ₀ = 12 und u = 2.
- **Alle Zweige, die f₁ brauchen:** Sie stehen jetzt relativ zu gegengelesenen Eingängen, in einem Lean-Beweis über die Induktion.
- **Der straffe Zweig** gemeinsam mit B1–B3 über den Relationscode (astra §1).

## 5. Obere Seite: ein binärer 74er

**Stand der Suche:**
- **Schnitte der binären 79er:** Alle Schnitte aller fünf 79er ergeben höchstens 75. Lokale Neuzerlegung bis Dimension 4 spart nichts (`moonshots/3215-binaer/chatgpt-3215-binaerer-79er-schnitt.md`) [ger].
- **Fenster der Dimension 5** (nur die zwei Pilotschnitte aus s0 und s2): 21 Fenster.
  - 8 sind exakt ausgeschlossen (`chatgpt-3215-fenster.md`) [ger].
  - 4 weitere fallen über die Bedingung 16 ≤ |Ω| ≤ 24 (0.2, 2.8, 2.11, 2.4; `chatgpt-m15-frobenius-koszul.md` §3) [gg: Opus #1865].
  - **Offen: 9** (0.1, 0.5, 0.6, 0.9, 2.1, 2.2, 2.7, 2.9, 2.10). Bei 2.10 scheitern nur die 520 geschriebenen Zählerzeilen.
  - *Widerspruch:* `stand.yml` (`f2-3215-schnitt`) und der Auftrag nennen 13 offene Fenster.
- **Rangsättigung** (`chatgpt-moonshot-rangsaettigung.md`) [ger]: In jedem 79er sind alle 651 Fenster der Dimension 4 starr. Von den Fenstern der Dimension 5 sind es in den fünf 79ern zusammen 218 von 315.
- **MergeShared** (`chatgpt-methodenpilot-mergeshared.md`) [ger]: Der Einzelzugtest an 128 besten 75ern findet keine Kürzung. Die Starrheit gilt für die 79er, nicht für beliebige 75er.
- **Nahthebung** (`chatgpt-3231-nahthebung.md`) [ger]: ein neuer 75er-Spann mit 78 reinen Koordinatendimensionen.
- **Flipgraph** (Sonnet, #1645): nach 16–20 Mrd. Flips nichts unter 75; die Kontrolle bei m = 15, Seed 1, war nicht bestanden.

**Was ein binärer 74er nach den Ausschlüssen erfüllen muss** (jeweils relativ zu den Marken in §1):
- **Für jedes Profil:** g = 0, ρ = 16, 16 ≤ |Ω| ≤ 24 (frobenius-koszul §3) und dim V = dim S = 29.
- **Profil:** 15.3 mit θ ≥ 1, 15.9 oder 15.10. Kein straffes Verfahren.
- **Bei 15.3:**
  - n = 4, k_H ∈ {11, 12};
  - bei θ = 1 gilt (u, d_Ω, q) ≠ (0,0,1), und k_H = 12 am Keil (K12);
  - das Verfahren liegt in einer der 273 ausgerichteten oder 484 verdrehten Paletten, oder θ ≥ 2.
- **Bei 15.9 oder 15.10:**
  - n = 5, h* = 1, θ ≥ 1, k_H ∈ {14, 15};
  - das Tupel ist eine der 34 offenen Zeilen (§2);
  - ohne Verdrehung bleibt nur 15.10 mit (a, u) = (3, 2) oder a = 4 (`moonshots/astra-verdrehung.md`) [gg #2191];
  - 15.9 ist stets verdreht (`opus-vh-frobenius.md`) [Prosa].

**Reichen sie für eine gezielte Suche?** Sie reichen als Filter, wie |Ω| in den vier Fenstern. Für einen Bau reichen sie nicht. Alle Register sind notwendige Bedingungen an lokale Daten. KC und IV sagen ausdrücklich, dass sie keine Faktorrealisierung behaupten. Der kleinste greifbare Rest sind die 7 ausgerichteten Paletten bei π′ = 4. Die 9 offenen Fenster sind endlich und haben fertige Prüfer.

## 6. Nächste Aufträge für m = 15 (höchstens fünf)

1. **Kleinstes Gegenbeispiel bis 15: Teilsatz und Reduktion.** Das ist Astras Folgeauftrag nach `astra-summenkern-vierzehn`. Er schließt κ₀ = 12 und u = 2 bei m = 15 und führt 15.3 bei θ ≥ 2 bis zur Keilkarte. Modell: **Astra** (Codex). Dieser Hebel greift zugleich an der Lean-Form der 70.
2. **15.3, θ = 1, Rest 2: die gemeinsame Kopplung** (KC §4), zuerst die 7 Paletten bei π′ = 4 und die 4 Paletten (2,0,1,1) mit δ = (2,1,0), danach die verdrehten Paletten über H_out^f. Modell: **Dot** (ChatGPT).
3. **Zweigkarte 15.3 bei θ ≥ 2 mit Atlas der Rangeingänge.** Welche Tupel und π′ gibt es bei 15? Was bringen B31–B41 mit neuen Zahlen? Wo gehen f₂ bis f₄ ein? Modell: **Opus**, nach dem Vorbild von `opus-m15-f2-lage.md`.
4. **Gebündelte Gegenlesung der m15-Prosa**, in dieser Reihenfolge:
   - KC mit AR;
   - die R3h-Kette: ZV, H7, B23 dreifach, sk-eins, nr13/17/19;
   - Lagebild §§3–5 mit u-vier-rest.

   Modell: **Opus**, eine andere Modellfamilie als die Autoren Dot und Antigravity.
5. **Obere Seite, klein:** die 9 offenen Fenster mit dem |Ω|-Filter und den vorhandenen Prüfern vollständig entscheiden. Bei einem Fund folgt der Brent-Test. Abbruch nach den 9 Fenstern. Modell: **Dot**.

**Obere Seite:** Ja, einer von fünf (Nr. 5). Er ist endlich und billig. Über Körpern mit mindestens drei Elementen ist der Rang 74. Auf der unteren Seite bleibt bei 15.3 θ ≥ 2 und bei den 18 Qm-Zeilen kein Register. Eine größere Suche (neue 79er, größere Fenster) würde ich erst nach Nr. 2 ansetzen, wenn die Paletten bei π′ = 4 nicht fallen [V].

## Widersprüche zwischen den Quellen

- **Fensterzahl:** `stand.yml` (`f2-3215-schnitt`) und der Auftrag nennen 13 offene Fenster. Nach frobenius-koszul [gg #1865] sind es 9.
- **Zeilenzählung {15.9, 15.10}:** `stand.yml` nennt je nach Stand 47, 41 und 37 offene Zeilen (`f2-m15-theta`, `-r3l`, `-r3h`), das Lagebild 35, diese Datei 34. Opus zählte früher 53 Zeilen statt 51 (sk-eins §1.0). Die Zahlen gehören zu verschiedenen Ständen.
- **Nr. 13 und 19:** In `stand.yml` heißt es „ausgeschlossen relativ zum Register“. Nach sk-eins §1.1 ist der B24-Rand bei m′ = 14 ohne (4) nicht zugeordnet.
- **Rest 2 von 15.3:** Der Auftrag und `stand.yml` (`f2-m15-kernkosets`) nennen 273 Paletten. Das ist nur der ausgerichtete Teil. Die 484 verdrehten Paletten aus IV sind unberührt.
- **typ-3000 und typ-4001:** In `stand.yml` steht die Marke „gegengelesen“, im Hinweis „nicht gegengelesen“. Die Gegenlesung #1967 betrifft nur m = 14, die Teile für 15.1 und 15.2 sind nicht gegengelesen.
- **15.3 bei θ ≥ 1:** `antigravity-m15-lagebild.md` §1.1 sagt „kein Register“. Für θ = 1 gibt es seitdem die Paletten aus x.3 IV und KC. Für θ ≥ 2 gilt die Aussage weiter.

## Offenlegung

Gelesen:
- `CLAUDE.md`, der Auftrag;
- aus der Übergabe die Nachträge ab 23.12. (Textsuche);
- die m15-Einträge in `stand.yml`;
- `lage-siebzig.md`, `weg-siebzig.md` §§1, 3, 4;
- `antigravity-m15-lagebild.md` ganz; `chatgpt-m15-sk-eins.md` Teil 1; `chatgpt-m15-kernkosets.md` §§0–4; `chatgpt-f2-x-drei-vier.md` Tafel, §§7–9; `opus-m15-f2-lage.md` Tafel, §§1–5, 7, Teil 2;
- `astra-lean-kuerzung.md` §§1, 3–4, 7 mit Gegenlesung #2260 ganz;
- die Köpfe der Berichte unter `3215-binaer/`, frobenius-koszul §3, Stellen aus `opus-werkzeug-transfer.md` und `chatgpt-f2-verdrehungspreis.md`.

Die übrigen m15-Berichte kenne ich nur über `stand.yml`, sk-eins und das Lagebild. `PROTOKOLL.md`, `STATUS.md` und `LOG.md` habe ich nicht gelesen, weil der Auftrag außerhalb der Stufen liegt und sie nicht nennt. Keine Subagenten, keine Fremdmodelle, kein Rechenblock, kein Lean. Ins Projektgedächtnis habe ich nichts geschrieben.
