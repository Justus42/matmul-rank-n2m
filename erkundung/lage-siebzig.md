Außerhalb der Stufen, ungeprüft, kein Status.
Stand 31.12.2026. Gelesen auf `main` bei `ec99282e13e9e5fba8cf345d7bc59630808f4b2c` (Merge #2226), Übergabe bis zum Eintrag vom 31.12. (Kubikpreis).

# Lagebild: Was fehlt für R₂(⟨3,2,14⟩) ≥ 70?

Auftragsnummer `opus-lagebild-siebzig` (`erkundung/auftrag-opus-lagebild-siebzig.md`). Diese Datei trägt nur Fundstellen zusammen. Sie enthält keine neue Mathematik und kein Urteil über Richtigkeit. Maßgeblich bleiben die genannten Dateien.

**Quellen:** `erkundung/begleitchat-uebergabe.md` (Nachträge bis 31.12.), `erkundung/stand.yml` (Einträge bis 30.12., Kopf „24.12.“), `erkundung/lage-n2m.md` (22./23.12.), dazu die Berichte unter `erkundung/char2-allgemein/` und `erkundung/moonshots/`. Ohne Pfad stehen sie unter `char2-allgemein/`.

**Marken:** [gg: X #PR] = gegengelesen durch X. [ger] = nur gerechnet, vom Begleitchat nachgelaufen (Marke `gerechnet` in `stand.yml`). [Prosa] = nur Prosa. [Lean-E] = Lean in der Erkundung. [Lit] = Literatur.

## Kurz

- **Offen ist ein Zweig:** 14.3, H6 nichtbinär, θ = 2, u = 1, also das Tupel (1,1,1) mit π′ = 2. Übrig sind ρ′ = 0, n = 1, h = 5, κ₀ ≤ 11 und 828 Masken mit den Mustern (0,3,5) und (1,3,4). Alles andere ist ausgeschlossen, zum Teil nur bedingt oder nur als Prosa.
- **Bedingt ausgeschlossen:** 14.8 steht auf vier offenen Eingängen (DV §2, §6.3, §8.2, CX §2). Die Gegenlesung `antigravity-gegenlesung-14-8-eingaenge` ist vergeben.
- **Ungelesen:** Der x.3-Teil XIV (letzter Schritt bei u = 0) ist Prosa. Die Gegenlesung `opus-gegenlesung-x-drei-vierzehn` ist vergeben.
- **Kein Teil der 70 ist in Lean.** Lean-E gibt es für die Eingänge 50 und 55 und für Bausteine (L-A bis L-E).

## 1. Baum der Fälle für m = 14

Eingang (IH₁₄): R₂(k) = 5k für k ≤ 13. Die Werte und ihre Marken stehen in Abschnitt 3.

**Profilliste.** Der binäre 69er hat 225 DIM-Zeilen. Sie ergeben fünf Profile: 14.1, 14.2, 14.3, 14.7 und 14.8 (`opus-m14-f2-lage.md`) [gg: Dot; Restliste gg: Opus #1865]. Die Klasse θ ≥ 1 bei k = 1 besteht aus 14.3 und {14.7, 14.8} (`moonshots/claude/opus-sechzehner-theta-karte.md`) [ger].

```
69er über F₂
├─ straffer Zweig: 14.1, 14.2, 14.3 bei θ = 0 ─ fällt [gg: Opus #1967]
├─ 14.7 ─ fällt (Büschel) [gg: Opus #1973, #2010]; zweiter Weg V0 [gg: Helium #2214]
├─ 14.8 ─ fällt bedingt (ältere Kette) [gg: Helium #2073; Eingänge offen, §3]
└─ 14.3, θ ≥ 1
   ├─ θ = 1: H1, H2, H3a, H3b, H5, H6 ─ fallen (Einzelheiten unten)
   ├─ H4 (π′ = 4) ─ innen und außen leer [gg: Opus #2086, #2149; Helium #2106, #2112, #2148]
   ├─ H5 (π′ = 3), θ = 2, 3 ─ leer [gg: Helium #2106 binär; Opus #2123 nichtbinär]
   └─ H6 (π′ = 1, 2), θ ≥ 2
      ├─ binär ─ leer [gg: Helium #2112, #2122, #2133]
      ├─ π′ = 1, (1,1,0) ─ fällt [gg: Opus #2098]
      └─ nichtbinär, π′ = 2
         ├─ u = 2, (2,1,1) ─ leer [gg: Opus #2177]
         ├─ u = 0, (0,1,1) ─ leer über x.3 V–XIV [gg bis XIII; XIV Prosa]
         └─ u = 1, (1,1,1) ─ OFFEN (Abschnitt 2)
```

**Einzelheiten zu den Blättern**

| Zweig | letzter Ausschluss | Fundstelle | Marke |
|---|---|---|---|
| 14.1 | Typ (3,0,0,0) | `chatgpt-typ-3000.md` | gg: Opus #1967 |
| 14.2 | Typ (4,0,0,1) | `chatgpt-typ-4001.md` | gg: Opus #1967 |
| 14.3 bei θ = 0 | straffer Zweig, ohne 55, 60 und 65 | `opus-gegenlesung-typ-3000-4001.md` | gg: Opus #1967 |
| 14.7 | R1a–c und R2 fallen | `chatgpt-14-7-ziel-b.md`, `chatgpt-bueschel-14-7.md`, `chatgpt-bueschel-r2.md` | gg: Opus #1973, #2010 |
| 14.8 | D = 2 fällt; (2,1,·), (1,2,u), (2,2,3), (2,2,4); h = 7 mit D₃, Sättigung acht und D₂; h = 6 mit Kopplung | `chatgpt-14-8-bueschel.md`, `-rest`, `-bloecke`, `-u-zwei`, `-d-eins`, `-d-vier`, `-d-vier-rest`; `codex-14-8-schluss.md`; `opus-14-8-siebener`, `-sat8`, `-d2`, `-kopplung` | gg: Opus #2016, #2023; Helium #2073 (Eingänge offen, §3) |
| 14.3 θ = 1, π′ = 5 und andere kleine Tupel | 13.3-Gerüst übertragen | `opus-14-3-theta.md` | ger |
| H1 | Klassenformel, Lemma S an K | `opus-14-3-theta-zwei.md` | ger |
| H2 (a) | Kopplungsmodell, SAT | `opus-14-3-kappa.md` | ger |
| H2 (b), (8,8,8), H3b | Sätze A und B; übrige Aufteilungen | `chatgpt-14-3-acht.md`; `opus-14-3-normalen.md` | gg: Opus #2076; Rest ger |
| H3a | Satz C | `chatgpt-14-3-ueberschuss.md` | gg: Opus #2082 |
| H5 bei θ = 1 | Sätze D und E | `chatgpt-14-3-h5`, `-h5-theta-eins`, `-h5-gleichpunktig` | gg: Opus #2094 |
| H6 bei θ = 1 (mit 16-Ω-Lagen) | Sätze F–H | `chatgpt-14-3-h6.md`, `chatgpt-14-3-h6-sechzehn.md` | gg: Opus #2098 |
| H4 außen, nichtbinär | Rest 8 → 0, Sym/Asym | `chatgpt-14-3-h4-rest` … `-h4-sym` | gg: Helium #2148, Opus #2149 |
| H5 nichtbinär, θ = 2, 3 | Ungesättigt | `chatgpt-14-3-h5-ungesaettigt.md` | gg: Opus #2123 |
| H6 binär, θ ≥ 2 | Lemma R | `opus-14-3-h6-rest.md` | gg: Helium #2133 |
| H6, u = 2 | Satz P | `antigravity-14-3-h6-u-eins-zwei-rest.md` | gg: Opus #2177 |
| H6, u = 0, (0,1,1), θ = 2 | x.3 Teil XIV: R13 leer (9 Formen, 74 Budgetzeilen) | `chatgpt-f2-x-drei-vierzehn.md` | Prosa; I–XIII gg (#2186 … #2224) |

H7 (Senkung von κ₀) ist kein eigener Zweig. Es war eine Hängestelle von H3a (`opus-14-3-theta-zwei.md` §9). Seit Satz C [gg #2082] wird H7 nicht mehr gebraucht.

## 2. Offene Zweige

**Einziger offener Zweig: 14.3, H6 nichtbinär, u = 1, Tupel (1,1,1), π′ = 2, θ = 2.**

- **Rest:** ρ′ = 0, n = 1, h = 5, k ∈ {0, 1}, κ₀ ≤ 11. Das sind 828 Masken mit den Mustern (0,3,5) und (1,3,4) (`antigravity-14-3-h6-endrest.md`, Restregister) [gg: Opus #2177]. κ₀ = 12 bei ρ′ = 0 fällt laut `antigravity-14-3-h6-einbettung.md` [Prosa].
- **Hängestelle:** Mit N6Ω und SLOT allein fällt keine Zeile. Gebraucht wird eine Inaktiv-Untergrenze Σ_n r_n^in ≥ 9 bei ρ′_in = 0. Es gibt Gegenmodelle A, B und C. Es fehlt die Brücke von den aktiven Masken zu den Inaktivdaten (`opus-omega-inaktivseite.md` §0, Nr. 4–7) [Prosa].
- **Zuletzt abgelegt:** `opus-omega-inaktivseite.md` (30.12.), davor `opus-omega-normalenquotient.md` (29.12.). Beide sind Prosa.
- **Werkzeuge:** Die x.3-Werkzeuge der Teile V–XIV sind nur für (0,1,1) gebaut. Für Ω-Referenzen fehlt der Normalenquotient (`opus-werkzeug-transfer.md` §4.1).

## 3. Offene Eingänge

Hier stehen Eingänge, die selbst weder gegengelesen noch gerechnet sind.

| Eingang | trägt | Stand |
|---|---|---|
| DV §2, DV §6.3, DV §8.2 (h = 6-Register, 20 Bahnen bei u = 1), CX §2 | 14.8 (ältere Kette) | vergeben: `antigravity-gegenlesung-14-8-eingaenge` |
| DV und DVR als ganze Berichte (DV §1, §§3–5, §8.1), CX §§3–4, D §2.1 | 14.8 | nur als Eingänge gelesen; keine eigene Gegenlesung (#2225, P3) |
| x.3 Teil XIV (S14, S14a, S14b, J14) | H6 u = 0 | vergeben: `opus-gegenlesung-x-drei-vierzehn` |
| „OST Satz 1′“ in `opus-14-3-h6-u-null-rest.md` | x.3 VIII–XIV | Prosa. Antigravity #2183 hat den Bericht nur stützend gelesen (Z. 1–150). |
| Inzidenzbericht `opus-14-3-h6-codewort-inzidenz.md` | x.3 VIII (Fall-II-Rest k = 1, r = 2) | Prosa |
| `antigravity-14-3-h6-einbettung.md` (κ₀ = 12 bei u = 1), `antigravity-14-3-h6-fuenf.md` | H6 u = 1 bzw. u = 0 | Prosa |
| Hopcroft–Kerr ⟨2,2,9⟩ ≥ 31 und ⟨2,2,10⟩ ≥ 35 über F₂ | 13.3- und 14.3-Kette | Lit |

**Nur gerechnet, ohne Gegenlesung:** `opus-14-3-theta.md`, `opus-14-3-theta-zwei.md` (H1), `opus-14-3-kappa.md` (H2 (a)), `opus-14-3-h3.md` und `opus-14-3-normalen.md` (Rest von H2 (b) und H3b). Opus hat sie geschrieben. Opus' spätere Gegenlesungen betreffen Dots Berichte und nennen diese fünf nur als Eingänge.

**Die Eingänge 50 bis 65:**
- 50: Lean-E (#1859).
- 55: Lean-E (#2022). E₁₁ fällt dort in Lean.
- 60: Prosa, gegengelesen ohne E₁₁ [Opus #1974]. Die C₁₂-Lifts sind nachgebaut, der Projektionsschritt ist nur nachgelaufen.
- 65: Prosa mit Programmen, alle Teile gegengelesen (`stand.yml`, `f2-m13-gesamt`).

## 4. Doppelte Wege

| Zweig | Wege | tragend nach Ablage |
|---|---|---|
| straffer Zweig (14.1, 14.2, θ = 0) | Typ-Berichte [gg #1967]; straffe Seite des Sechzehner-Satzes [gg Helium #2044, Opus #2045] | #1967: braucht keine 55, 60, 65. Der Sechzehner-Weg braucht (IH). |
| 14.7 | Büschel [gg #2010]; V0 [gg #2214] | Büschel: zuerst geschlossen. V0 ist kürzer und breitenfrei. |
| 14.8 | (a) ältere Kette; (b) (V-h): V0 für a_Ω = 2 [gg #2214], a_Ω = 3, 4 (H1, H3 nach Astra, H2 nach (a)) [gg Opus #2225]; (c) Kubikpreis vom 31.12.: 903 von 987 H2-Zeilen, 84 bleiben [Prosa] | (a). (b) steht für a_Ω = 3, 4 auf (a) (#2225). (c) ist unvollständig und behandelt nur H2. |
| H6 u = 0 | Profilkette Opus/Antigravity (82 Zeilen offen, Brent-Test 40 600 Kernstunden); x.3 V–XIV | x.3. Die 82 Zeilen liegen alle in x.3 θ ≥ 2 (`opus-14-3-h6-abgleich-x-drei.md`). |
| H6 u = 1 | Antigravity-Register; Ω-Normalenquotient | keiner geschlossen |
| θ = 1, (0,0,1) | Profilkette H2–H6; x.3 I–III (X3-T) [gg #2186, #2191, #2194] | beide geschlossen. x.3 ist einheitlich für 13 ≤ m ≤ 15. |
| E₁₁ (für die 55) | Dot-Kette [gg Opus #1720, #1733]; Lean-E (#2022); V0 [gg #2214] | Lean-E |

**Widersprüche zwischen den Quellen**
- **θ = 0 bei 14.3:** `lage-n2m.md` §3, Liste Punkt 5 (Stand 23.12.) nennt den Zweig „offen“. Der Nachtrag in derselben Datei und `stand.yml` (`f2-m14-straffer-zweig`) sagen „fällt“ [gg #1967].
- **14.7 und 14.8:** In der Tafel von `lage-n2m.md` (22.12.) und im Text von `opus-werkzeug-transfer.md` §4.2 (nach dem „Restatlas“) sind beide offen. In `stand.yml` fallen beide (#2010, #2073).
- **Gegenlesung von 14.8:** `stand.yml` führt `f2-14-8-*` als „gegengelesen“ (Helium #2073). Nach #2225 (P3) haben DV, DVR und CX keine eigene Gegenlesung.
- **(1,1,0) und (0,1,1) bei π′ = 3, 4:** `opus-werkzeug-transfer.md` §4.1 nennt diese Tupel aus x.3-Sicht offen. In der Profilkette fallen sie: (1,1,0) bei π′ = 1 [gg #2098], π′ = 3, 4 als H5 und H4.
- **Eingänge der Einbettung:** `antigravity-14-3-h6-einbettung.md` nennt OBU, OST, H6 und SAT „nicht gegengelesen“. In `stand.yml` sind sie es: #2183, #2183, #2098, #2123. Die Einbettung ist älter.
- **Zählung bei u = 1:** Das AG2-Register hat 14 274 Masken, `opus-omega-inaktivseite.md` liest es so. Nach `antigravity-14-3-h6-endrest.md` bleiben davon 828 Masken. Beide Angaben stimmen, sie gehören zu verschiedenen Ständen.

## 5. Nächste Aufträge für die 70 (höchstens fünf)

1. **H6 bei u = 1 schließen.** Gegenstand: (1,1,1), π′ = 2, θ = 2, n = 1, h = 5, ρ′ = 0, 828 Masken. Weg: die Werkzeuge der x.3-Teile VI–XIV übertragen (Fünferkern, G11, S14), statt eine Inaktiv-Untergrenze allein zu suchen. Modell: **Dot** (ChatGPT). Er hat die Kette bei u = 0 gebaut.
2. **Prosa-Eingänge der x.3-Kette gegenlesen:** „OST Satz 1′“ (`opus-14-3-h6-u-null-rest.md`), `opus-14-3-h6-codewort-inzidenz.md` und `antigravity-14-3-h6-fuenf.md`. Modell: **Antigravity (Helium)** für die beiden Opus-Berichte, **Opus** für den Antigravity-Bericht.
3. **14.8 ganz absichern.** Nach Rückkehr von `antigravity-gegenlesung-14-8-eingaenge` die übrigen Teile gegenlesen: DV §1, §§3–5, §8.1, DVR, CX §§3–4, D §2.1. Modell: **Opus** (die Autoren sind OpenAI-Modelle). Keine weiteren (V-h)- oder Kubikpreis-Angriffe auf 14.8 für die 70.
4. **Opus' rein gerechnete θ = 1-Berichte zu 14.3 gegenlesen:** `opus-14-3-theta`, `-theta-zwei`, `-kappa`, `-h3`, `-normalen`. Modell: **Antigravity (Helium)** oder **Dot**.
5. **Wegdatei 70**, wenn 1 bis 4 zurück sind. Jedes Blatt aus Abschnitt 1 bekommt genau eine tragende Fundstelle, die Eingänge (IH₁₄) werden mit Marken gelistet. Das ist die Grundlage für die Lean-Planung (`lean-machbarkeit/opus-f2-lean-plan.md`: 70 etwa 20–40 Sitzungen, nur bekannte Teile). Modell: **Opus**.
