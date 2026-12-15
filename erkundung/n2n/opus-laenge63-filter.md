Außerhalb der Stufen, ungeprüft, kein Status.

# Profilfilter bei Länge 63: unabhängige Neuzählung und Übertragbarkeit

**übernommen (Quelle: Git).** Lesestand ist `6e56276011d40831c8215ed0634b39c856bee388` („Filterpruefung Laenge 63 an Opus“). Das ist der erste Commit, der `erkundung/n2n/auftrag-opus-laenge63-filter.md` enthält. Er kam mit dem Merge `19b02f1` (#1281) auf `main`. Unter `erkundung/n2n/` gibt es zwischen beiden Commits keinen Unterschied.

**übernommen (Quelle: Dateien am Lesestand).** Gelesen habe ich:
- `CLAUDE.md` und den Auftrag;
- vollständig: `chatgpt-4210-laenge63.md` (im Folgenden „Bericht“), `opus-kette-4210-63.md` („Kettenlesung“), `chatgpt-laenge-6m2-m10.md` („Länge 62“), `chatgpt-4210-rest6-kopplung.md` („rest6“);
- `chatgpt-n4-beweisfassung.md` §§1–4.1 („Beweisfassung“); `chatgpt-moonshot-n4-alle-m.md` §2 (Lemma 1);
- `chatgpt-4210-schlupf-zwei.md` §§0–3.4; `chatgpt-4210-gesaettigt.md` §§2–3.1 (STR, Q20); `chatgpt-4210-rest14.md` §§0–2.1 sowie die Stellen zu (C2), (PURE) und (ESS); in `chatgpt-4210-schlupf-eins.md` die Stellen zu (PZ).

Den Ordner `versuche/` habe ich durchgesehen; dort liegt nichts zu diesem Strang. Kein Fremdmodell, kein Subagent. Ein Rechenblock, Python 3, mehrere Läufe von je unter einer Sekunde. Ins Projektgedächtnis eingeblendete Prüfurteile habe ich nicht gesehen.

## 0. Ergebnis

| Aufgabe | Urteil | erste Abweichung oder Lücke |
|---|---|---|
| 1. Neuzählung | Alle verlangten Zahlen stimmen: 238 (139/75/24) bei Länge 62; 1.133 (331/306/225/158/86/27), 576 Profile und 4.077 Zustände bei Länge 63; die Matrix in §4 des Berichts; die 13 Konduktorprofile. | Keine Zahlabweichung. Erste inhaltliche Abweichung: §0 des Berichts sagt, K63 „schließt 13 Fünftupel … aus“. Keines der 13 verlässt den Rest von 576. K63 streicht nur 75 Zustände (15 bei υ = 4, 60 bei υ = 5). §3.4 des Berichts sagt das richtig („einen ganzen reinen Dualdefektzweig“). |
| 2. Übertragbarkeit (1), (2), (5), (6) | Die vier Prüfpunkte gelten bei r = 63. In keinem fand ich eine versteckte Längenannahme. Wo eine Zahl von r abhängt, setzt der Bericht den richtigen Wert für 63 ein (§3). | Keine Lücke in (1), (2), (5), (6). Neu bei 63 und vom Bericht korrekt behandelt: h ≤ 3l ist jetzt tragend, und Astras stabiler Fall hat bei Δ = 2, γ = 0 Wechselrang ≤ 2 statt ≤ 1. |
| 3. Zu scharfer Ausschluss | Kein Überausschluss gefunden. Die 557 gestrichenen Profile hängen nur an Grundfilter, h ≤ 3ρ, KON (Δ = 0), PZ (Δ = 1), PZ+ und KT/KT-Gleichheit. Die beiden letzten wirken nur bei υ = 2. Bei Länge 62 reproduzieren dieselben Zustandstests genau die dortigen Zwischenstände. Sie sind also nirgends schärfer als die Kette. | Erste Lücke: 17 Profile fallen allein durch KT oder KT-Gleichheit, darunter Profile mit δ = 3 und 4. Bei Länge 62 lief diese Rechteckanalyse nur für δ ≤ 2. Ob sie δ nicht benutzt, habe ich nicht nachgeprüft (Prüfpunkt (4), nicht Teil dieses Auftrags). |

**offen.** Diese Lesung setzt keinen Status. Sie prüft keine Zerlegung, sondern nur Zahlbedingungen und deren Herleitungen an den genannten Stellen.

## 1. Aufgabe 1: unabhängige Neuzählung

### 1.1 Aufbau des eigenen Programms

**hergeleitet.** `opus-laenge63-programme/filter63.py` ist aus der Prosa der §§2–3 geschrieben, nicht aus dem Programm in §5. Es ist anders gebaut:
- **Universum** nur aus Definitionen: 0 ≤ s ≤ 10, k = 10 − s, 0 ≤ ρ ≤ k, j = k − ρ, 0 ≤ δ ≤ 2j, ρ ≤ l ≤ dim Q = 10 + e, 0 ≤ h ≤ min(3k, 3l), 0 ≤ t ≤ min(k, ρ), mit r = 60 + e.
- **Grundfilter** als 13 benannte Prädikate, einzeln abschaltbar: ρ ≥ 3; h ≤ l + 3e; (S_t) mit q ≤ 2t; j ≤ 2δ; δ ≤ 2e − 1; (B+) beide; (Line); Bildgeradeninvarianz; s ≤ 5; (C+) beide; (HK) mit h ≤ 4k − 10, bei e = 3 zusätzlich h = 4k − 9 genau für P_V = (6,10,15,0,4). Ein einziges t muss alle t-Bedingungen erfüllen.
- **Zustände** (Δ, η₁, η₂, γ) mit Δ + η₁ + η₂ = υ, η₁ ≤ 3l − h, η₂ ≤ 4λ, 0 ≤ γ ≤ Δ.
- **Zustandstests** wörtlich nach Prosa:
  - Δ = 1 mit der Disjunktion aus §2.5: Entweder gelten die Konstanzbedingungen, oder es gibt ein q_Z mit 5 ≤ q_Z ≤ ρ und 0 < l − q_Z ≤ 4ρ − 20.
  - PZ+ als Existenz von (q_Z, ε) mit ε ≤ Δ − γ.
  - Hüllenwurzel über alle E ≤ 2Δ.
  - c-Werte nach §3.1: 1 ≤ c ≤ ρ − ⌈q/2⌉, bei s > 0 zusätzlich ⌈q/2⌉ < ρ − c.

  Das Programm in §5 kürzt diese Existenzbedingungen auf geschlossene Formeln. Die Kürzungen sind gleichwertig: Für Δ = 1 folgt aus ρ ≥ 6 schon l − 4ρ + 20 ≤ l − 1, und die Hüllenwurzel ist in E monoton. Beide Fassungen liefern dieselben Mengen.

### 1.2 Vergleich

| Größe | Bericht | Neuzählung |
|---|---|---|
| Länge 62, Grundfilter | 238; 139/75/24 | 238; 139/75/24 |
| Länge 63, Grundfilter | 1.133; 331/306/225/158/86/27 | gleich |
| Rest, Profile je υ = 0…5 | 25/106/183/152/83/27 = 576 | gleich |
| Rest, Zustände je υ | 25/243/637/1159/1320/693 = 4.077 | gleich |
| Matrix υ × Δ (Bericht §4) | alle 36 Felder | gleich |
| Konduktorprofile | 13, Liste §3.4 | dieselben 13, υ = Δ wie in der Tabelle |
| P_V im Grundfilter | ja | ja, einziges t = 3 |

### 1.3 Abweichungen und Beobachtungen

1. **K63 streicht kein Profil.** Alle 13 Konduktorprofile bleiben im Rest von 576, über andere Defektaufteilungen. Wer §0 des Berichts liest, kann die 13 als gestrichene Profile verstehen. Gemeint und richtig ist: Der reine Dualdefektzweig (Δ = υ, η₁ = η₂ = 0) dieser 13 Profile fällt.
2. **δ ≤ 5 trägt für 1.133, nicht für 576.** Ohne diese Schranke kommen 9 Tupel mit δ = 6 hinzu, nämlich (4,6,15,6,s) für s = 0…3, (5,9,18,6,s) für s = 0…2 und (6,12,21,6,s) für s = 0, 1. Alle haben l = 3ρ − 6 und h = l + 9, also υ = 0. Später fielen sie ohnehin durch die Konstanztests bei Δ = 0.
3. **h ≤ 3l trägt.** Ohne h ≤ 3l im Universum kämen 71 Tupel mit l ∈ {3, 4} hinzu. Der Bericht nimmt die Schranke ausdrücklich auf (§2.1). Sie ist definitorisch, denn H bildet nach L³ ab.
4. **Tragende Grundbedingungen bei 63.** Lässt man je eine Bedingung weg, kommen hinzu: Budget +1.912, (S_t) +8.028, j ≤ 2δ +707, (B+) erste +322, (HK) +236, (C+) erste +22, Bildgeradeninvarianz +9, δ ≤ 5 +9, ρ ≥ 3 +7. Ohne Wirkung bleiben (B+) zweite, (Line), s ≤ 5 und (C+) zweite.
5. **P_V ist das einzige Tupel mit h = 4k − 9 im Grundfilter.** Es bleibt im Rest, mit 19 Zuständen: Δ = 2 mit γ ≥ 1, dazu Δ = 3 und Δ = 4.

## 2. Aufgabe 2: Übertragbarkeit auf r = 63

**hergeleitet.** Längenabhängig sind in der Normalform nur dim 𝒦 = r − 40 = 23, dim Q = r − 50 = 13, λ = 13 − l, das Budget h ≤ l + 9 und der Schlupf υ = 9 + l − h. dim 𝒩 = r − dim 𝒦 = 40 hängt nicht von r ab.

### 2.1 Prüfpunkt (1): G5–G10 und δ ≤ 5

**hergeleitet: gilt.** Die Glieder im Einzelnen:
- **G5**, ρ ≥ 3 (Beweisfassung §2.2): drei Koordinaten, auf die J surjektiv projiziert, dazu (SN). Gebraucht wird nur dim J = 10 ≥ 3.
- **G6**, (S_t) und q ≤ 2t: Sternbild und Projektion. j ≤ 2δ und δ ≤ 2j: Injektion N_U → T². Keine dieser Aussagen benutzt r.
- **G7, G8**: Die Blockform folgt allein aus dem Rang ≤ ρ des Büschels, ebenso (MP) und (MPmix). (B+), (Line), Bildgeradeninvarianz und (C+) zweite sind die in der Kettenlesung §4 gegengelesenen Schlüsse. Sie benutzen nur die Blockform, die Kopplung und p_* ≥ 5. Die Bildgeradeninvarianz endet in p_* ≤ j + 1 ≤ 3 < 5, ebenfalls ohne r.
- **G9**: (P_s) gibt dim(𝒜 ⊙ b(D)) ≥ s + 5, und dieser Raum liegt in ℬ mit dim ℬ = 10. Daraus folgen s ≤ 5 und p_* ≥ 5 bei s ≥ 2. Bei s = 1 ist p_* = 3, weil E_y injektiv ist.
- **G10**: Lemma 1 (Moonshot alle m §2), erste Ungleichung. Der Relationsraum in U/M hat Dimension 2t − q, und das Bild von U_* hat mindestens p_* − (k − t) Dimensionen. Die zweite Ungleichung von Lemma 1 benutzt das Budget (Qlo). Sie geht in den Filter nicht ein, und Länge 62 §2 weist eigens darauf hin.
- **Generisches t**: Alle t-Bedingungen beziehen sich auf dasselbe x₁ (Kettenlesung §2.3). Das Programm verlangt ein gemeinsames t.

**hergeleitet: δ ≤ 5 trägt.** Die Rechnung:
- Aus h ≤ l + 9 und 2h ≥ 4ρ + 2δ + 2t ≥ 3ρ + l + 2δ folgt 3ρ + 2δ ≤ l + 18.
- Mit l ≤ 3ρ − δ (Defektbilanz) folgt δ ≤ 6.
- Bei δ = 6 gilt in beiden Ungleichungen Gleichheit, also l = 3ρ − 6 und q = 2ρ − 6. Die Defektbilanz 2ρ − δ − q ist dann null.
- Von hier an läuft das Argument wörtlich wie Kettenlesung §4.2: ker C_i = T_i, R₂ ∩ R₃ = T₂ ∩ T₃ = 0, und (MPmix) liefert T₂ = T₃ = 0. Das widerspricht δ = 6.

Die neun δ = 6-Tupel aus §1.3 erfüllen beide Gleichheiten, wie das Argument verlangt.

### 2.2 Prüfpunkt (2): genau ein Veronese-Sonderprofil

**hergeleitet: gilt.** Die Schritte:
- **Eingrenzung.** (HK) s − d ≤ 3k − h und (Qshort) d + 9 ≤ 10 benutzen nur dim ℬ = 10. Also gilt d ≤ 1 und h ≤ 4k − 10 + d.
- **Brücke** (Länge 62 §3.1): Für 0 ≠ y ∈ D₀ ist 𝒜²b(y) nach (QS) zehndimensional, also gleich ℬ.
- **Kubische Injektivität**: Sie kommt aus (N), also aus (B4) allein, auch in Charakteristik 3. P₃ hat Dimension 20 und liegt jetzt im 23-dimensionalen 𝒦. Das wird nirgends ausgeschöpft.
- **Profilrechnung**: D = x₀X, also s = 4. Die Sterne sind die Multiplikation von Quadriken mit Variablen in drei Variablen, also ρ = 6, δ = 0, l = 10, h = 18 − 3 = 15. Das ist reine Polynomalgebra ohne r.

Also erzwingt d > 0 das Profil P_V, und umgekehrt erzwingt h = 4k − 9 den Wert d = 1. Im Grundfilter ist P_V das einzige Tupel mit h = 4k − 9 (§1.3, Punkt 5).

**hergeleitet: Der partielle Astra-Transfer trägt.**
- **Δ ≤ 1.** Hier gilt dim D^∨ = 20 − Δ ≥ 19, genau wie bei 62. Der Schluss ab (A1) ist unverändert.
- **Δ = 2, γ = 0.** Dann ist D^∨ stabil mit dim D^∨ = 18. Es gibt 18 unabhängige statische kubische Auswertungen.
  - Eine Quadrik f ≠ 0, die auf diesen Punkten verschwindet, annullierte die vier Kubiken xf. Dann blieben höchstens 16 Dimensionen, aber es sind 18. Also spannen die quadratischen Auswertungen S₂^*.
  - Das Bild von R_T verschwindet an 18 von 20 Dimensionen, also gilt rk R_T ≤ 2 statt ≤ 1 wie bei 62.
  - Das Lemma aus Astra §5 (Länge 62 §3.3) deckt Rang ≤ 2 ab: T = s₀ id + Q₂ ⊗ λ.
  - In der Basis der statischen quadratischen Auswertungen ist T^* = s₀ + (Rang eins) diagonal. Es weicht also höchstens an einem Eintrag vom Skalar s₀ ab. Genau das braucht §6.

Der Transfer streicht nur 11 Zustände, kein Profil (§3.1 unten).

### 2.3 Prüfpunkt (5): h ≤ 3ρ bei δ = 1 und die SL-Invarianz

**hergeleitet: gilt.** δ = 1 erzwingt j ∈ {1, 2}, wegen δ ≤ 2j und j ≤ 2δ.
- **j = 2.** KL (rest6 §2.1) benutzt nur dim V = 3, dim N_x = 2 und δ = 1. Es folgt N_x = x^⊥ ⊗ C_x und c = 1.
- **j = 1.** SL und das Sylvester-Argument (rest6 §3.1) benutzen nur die Irreduzibilität der Kernlinienfamilie. Sie liefern U_C = S ∩ (V^* ⊗ C') mit dim U_C = c + 1 und f_x(U_C) ⊆ C' für **alle** x. Das braucht die Faktorisierung.
- **Schranke.** In beiden Fällen ist H modulo C'³ eine Abbildung U'³ → L'³ mit dim U' = ρ − c. Also h ≤ 3(ρ − c) + 3c = 3ρ.
- **c-Bereich.** q ≤ 2(ρ − c), denn modulo I'₁ bleiben q Dimensionen, und die beiden anderen Quotientensterne haben je Rang ≤ ρ − c.
- **Invarianz.** Bei ⌈q/2⌉ ≥ ρ − c ist der gestapelte Stern auf U' injektiv, also ker H' = 0. Die Kopplung legt dann G_i(D) in U_C. Mit f_{w₀}(U_C) = 0 folgt G_{w₀} = 0, und der Eigenvektor in b(D) widerspricht (SN). Gebraucht werden s > 0, (SN) und die Kopplung, nicht r.

Ein Befund am Rand: Die Ausschlusszeile „SL/Invarianz“ (kein c übrig) greift bei keinem Profil des Grundfilters. Die Invarianz wirkt nur darüber, dass sie bei (5,10,14,1,4) und (6,13,17,1,3) den Wert c = 1 erzwingt. Nur dadurch ist K63 dort anwendbar.

### 2.4 Prüfpunkt (6): (DM63) und (PW63)

**hergeleitet: gilt, auch mit zwei unabhängigen Rechenwegen.**
- **(DM63) direkt.** Aus den beiden Sättigungen folgen M𝒦 ∩ AP = MP und dim((M𝒦 + AP)/AP) = 3λ (zweite Sättigung) sowie AP/MP ≅ L/(I₁ + I₂) mit dim(I₁ + I₂) = ρ + d₀ (erste Sättigung, C ⊆ I₁ ∩ I₂).
  - dim AP = 10 + 4l − h.
  - dim MP = 10 + 3l − h + ρ + d₀.
  - dim M𝒦 = 49 − h + ρ + d₀.
  - d_M = 63 − dim M𝒦 = 14 + h − ρ − d₀.
  - Mit (R3*), also d₀ = h − 2ρ − 1, folgt d_M = 15 + ρ.
- **Zweiter Weg** über dim D^∨ = 1 + h = 10 + l − υ: Er liefert dasselbe. Allgemein, bei r = 60 + e, gilt d_M = 21 − 2e + ρ, wie im Bericht.
- **(R3\*).** Die Schranken ⌈q/2⌉ ≤ d₀ ≤ h − 2ρ − 1 kommen aus rk H' = h − 3, also aus C³ ⊆ im H, und aus rk H' ≥ 2(ρ − 1) + τ. Beides ist längenfrei. Bei 62 stand dort die Spezialisierung h = l + 4.
- **(PW63).** Die Quotienten J = 𝒦/B_* und J^∨ = B_*^⊥/𝒩 haben beide Dimension 23 − dim B_*. Die Rangsumme ist höchstens 2 dim J. Das gibt d_M + z_M ≥ 3 dim B_* + 40 − 46 = 24 + 3c_*. Allgemein gilt d_M + z_M ≥ 3 dim B_* + 120 − 2r.
- **Ausgleich.** Zusammen mit z_M ≤ 10 − ρ + 2c_* folgt (21 − 2e + ρ) + (10 − ρ + 2c_*) ≥ 30 + 3c_* − 2e, also c_* ≤ 1, **für jedes e**. Die Länge hebt sich nicht nur zwischen 62 und 63 auf, sondern allgemein. Ebenso ist n = z_M = 12 − ρ unabhängig von e.
- **Generische Schnittgleichheit.** Für Z_M = Z_x ∩ Z_w ist dim Z_x ≤ 10 − ρ + 2c_*, das Urbild von B_*/B unter einem Stern vom Rang ρ. Bei Gleichheit gilt Z_x = Z_w = Z_M. Auch das ist längenfrei.
- **Sonderfall λ = 0.** Bei (6,13,17,1,2) und (6,13,17,1,3) ist l = 13. Die zweite Sättigung ist dann leer, und es gilt M𝒦 = MP. Die Rechnung bleibt gültig.

| Profil | υ | j | q | d₀ | d_M | n | κ |
|---|---:|---:|---:|---:|---:|---:|---:|
| (3,3,7,1,5) | 5 | 2 | 0 | 0 | 18 | 9 | 2 |
| (3,4,8,1,5) | 5 | 2 | 1 | 1 | 18 | 9 | 1 |
| (4,5,10,1,4) | 4 | 2 | 1 | 1 | 19 | 8 | 2 |
| (4,6,10,1,4) | 5 | 2 | 2 | 1 | 19 | 8 | 2 |
| (4,7,11,1,4) | 5 | 2 | 3 | 2 | 19 | 8 | 1 |
| (5,8,13,1,3) | 4 | 2 | 3 | 2 | 20 | 7 | 2 |
| (5,9,13,1,3) | 5 | 2 | 4 | 2 | 20 | 7 | 2 |
| (5,10,14,1,3) | 5 | 2 | 5 | 3 | 20 | 7 | 1 |
| (5,10,14,1,4) | 5 | 1 (c = 1) | 5 | 3 | 20 | 7 | 1 |
| (6,11,16,1,2) | 4 | 2 | 5 | 3 | 21 | 6 | 2 |
| (6,12,16,1,2) | 5 | 2 | 6 | 3 | 21 | 6 | 2 |
| (6,13,17,1,2) | 5 | 2 | 7 | 4 | 21 | 6 | 1 |
| (6,13,17,1,3) | 5 | 1 (c = 1) | 7 | 4 | 21 | 6 | 1 |

**offen (Prüfpunkt (7), nicht Teil dieses Auftrags).** (3,3,7,1,5) ist das einzige Profil mit n = 9 und κ = 2. Seine Kette 9, 7, 5, 3 ist länger als jede in rest6, wo n ≤ 8 war. Außerdem ist dort q = 0. Wer (7) liest, sollte diesen Fall ausdrücklich durchgehen.

## 3. Aufgabe 3: schließt der Filter zu viel aus?

### 3.1 Woran die 557 Streichungen hängen

**hergeleitet.** Für jeden Zustandstest habe ich gezählt, wie viele gestrichene Profile wieder in den Rest kämen, wenn man nur diesen Test abschaltet:

| Test | wiederbelebte Profile | Schlupf |
|---|---:|---|
| h ≤ 3ρ bei δ = 1 | 17 | υ = 0: 2, 2: 6, 3: 6, 4: 3 |
| KON bei Δ = 0 | 47 | nur υ = 0 |
| PZ-Disjunktion bei Δ = 1 | 66 | nur υ = 1 |
| PZ+ | 35 | nur υ = 2 |
| KT | 2: (5,12,19,δ,2) mit δ = 2, 3 | nur υ = 2 |
| KT-Gleichheit | 15: (4,8,15,δ,s) und (5,11,18,δ,s) mit δ = 2, 3, 4 | nur υ = 2 |
| Hüllenwurzel, SL-Invarianz, Veronese/Astra, K63 | 0 | – |

Schaltet man Hüllenwurzel, SL-Invarianz, Veronese/Astra und K63 zugleich ab, bleiben 576 Profile. Nur die Zustandszahl steigt von 4.077 auf 4.183. Die Prüfpunkte (2) (partieller Astra-Teil), (6) und (7) berühren also nur die Zustandszahl, nicht die 576.

**hergeleitet.** Alle Streichungen durch Zustandstests liegen bei υ ≤ 2. Dort ist die Defektaufteilung dieselbe wie bei Länge 62. Bei υ = 2 erzwingt Δ = 2 zum Beispiel η₁ = η₂ = 0. Bei υ ≥ 3 streicht nur die profilweise Schranke h ≤ 3ρ (6 und 3 Profile), und die ist nach §2.3 längenfrei.

### 3.2 Rückwärtsprobe bei Länge 62

**hergeleitet.** Ich habe dieselben Zustandstests auf den 238er-Filter angewandt, mit λ = 12 − l und υ = 6 + l − h:

| υ | Rest der Tests bei 62 | Zwischenstand der Kette bei 62 |
|---|---|---|
| 0 | (8,12,18,0,2) | gesättigt, Ansatz 1: genau (LAST) = (8,12,18,0,2) |
| 1 | sechs Profile mit Δ = 1: (6,8,13,0,4), (6,9,14,0,4), (6,10,15,1,2), (6,10,15,1,3), (7,11,16,0,3), (7,12,17,0,3) | Schlupf eins: (PZ) lässt nur ρ ≥ 6 übrig; die vier mit ρ = 6 fallen durch Sonderschlüsse, zwei mit ρ = 7 bleiben (G18) |
| 2, ohne K63 | die sechs rest6-Profile mit Δ = 2; γ = 0, bei (5,9,13,1,3) und (6,12,16,1,2) auch γ = 1 | rest14: dieselben sechs; γ = 1 bei (5,9,13,1,3) fiel dort durch einen Sonderschluss |
| 2, mit K63 | keins | rest6: alle sechs fallen |

Die Tests sind bei Länge 62 also nirgends schärfer als die gegengelesenen Kettenglieder. Wo sie abweichen, sind sie schwächer. Das ist die erwartete Richtung.

### 3.3 Längenkonstanten in den tragenden Zustandstests

**hergeleitet.** Für die Tests aus den Prüfpunkten (3) und (4) habe ich nur nachgesehen, ob ihre Zahlen von r abhängen:
- **KON, FR, STR.** 30 − l = dim(X ⊗ Y) − dim R_z, längenfrei. Q20 (gesättigt §3.1) braucht Konstanz, freie Rückkehr und s = 2. Die Folgerung l ≥ 10 kommt aus 20 ≤ dim P̄ = 10 + l, nicht aus h = 18.
- **PZ und PZ+.** 4ρ − 20 = 2(2ρ − 10) mit dim Y = 10 (Schlupf zwei §3.2), längenfrei. Die Herleitung braucht nur eine konstante Zweierscheibe; bei Δ ≤ 1 gibt es eine mit ε = 0 (Schlupf zwei §2).
- **(C2), (PURE) für KT.** dim R^c = dim D^∨ = 10 + l − Δ = 8 + l bei Δ = 2, wie bei 62.

**offen.** Den ganzen Beweisgang von CROSS, KT und der Rechteckanalyse habe ich nicht nachgelesen. Der Bericht sagt, diese Beweise benutzten „weder h = l + 4 noch δ, s noch r = 62“. Bei 63 trägt das für 17 Profile mit δ ∈ {2, 3, 4}; bei 62 kamen dort nur δ ≤ 2 vor. Das ist die erste offene Stelle für Aufgabe 3. Sie gehört zu Prüfpunkt (4).

## 4. Programme und Rohausgabe

**hergeleitet.** Beide Programme liegen unter `erkundung/n2n/opus-laenge63-programme/`:
- `filter63.py` ist die Neuzählung. Aufruf: `python3 -I filter63.py`.
- `checks63.py` enthält die Weglassproben, die K63-Daten, die Abschaltproben der Zustandstests und die Rückwärtsprobe bei 62. Aufruf im selben Ordner: `python3 -I checks63.py`.

Nur Standardbibliothek, ganzzahlig, Laufzeit unter einer Sekunde.

Ausgabe `filter63.py`:

```text
length 62: base filter 238 [(0, 139), (1, 75), (2, 24)]
length 63: base filter 1133 [(0, 331), (1, 306), (2, 225), (3, 158), (4, 86), (5, 27)]
Veronese profile in base filter: True admissible t [3]
rest profiles 576 rest states 4077
 slack 0 base 331 rest 25 states 25 by Delta {0: 25}
 slack 1 base 306 rest 106 states 243 by Delta {0: 20, 1: 106}
 slack 2 base 225 rest 183 states 637 by Delta {0: 11, 1: 62, 2: 183}
 slack 3 base 158 rest 152 states 1159 by Delta {0: 4, 1: 28, 2: 106, 3: 152}
 slack 4 base 86 rest 83 states 1320 by Delta {0: 2, 1: 9, 2: 49, 3: 83, 4: 80}
 slack 5 base 27 rest 27 states 693 by Delta {2: 8, 3: 27, 4: 27, 5: 17}
conductor profiles 13 [(3, 3, 7, 1, 5), (3, 4, 8, 1, 5), (4, 5, 10, 1, 4), (4, 6, 10, 1, 4), (4, 7, 11, 1, 4), (5, 8, 13, 1, 3), (5, 9, 13, 1, 3), (5, 10, 14, 1, 3), (5, 10, 14, 1, 4), (6, 11, 16, 1, 2), (6, 12, 16, 1, 2), (6, 13, 17, 1, 2), (6, 13, 17, 1, 3)]
    (3, 3, 7, 1, 5) slack 5 in rest: True
    (3, 4, 8, 1, 5) slack 5 in rest: True
    (4, 5, 10, 1, 4) slack 4 in rest: True
    (4, 6, 10, 1, 4) slack 5 in rest: True
    (4, 7, 11, 1, 4) slack 5 in rest: True
    (5, 8, 13, 1, 3) slack 4 in rest: True
    (5, 9, 13, 1, 3) slack 5 in rest: True
    (5, 10, 14, 1, 3) slack 5 in rest: True
    (5, 10, 14, 1, 4) slack 5 in rest: True
    (6, 11, 16, 1, 2) slack 4 in rest: True
    (6, 12, 16, 1, 2) slack 5 in rest: True
    (6, 13, 17, 1, 2) slack 5 in rest: True
    (6, 13, 17, 1, 3) slack 5 in rest: True
Veronese rest states [(2, 0, 2, 1), (2, 0, 2, 2), (2, 1, 1, 1), (2, 1, 1, 2), (2, 2, 0, 1), (2, 2, 0, 2), (3, 0, 1, 0), (3, 0, 1, 1), (3, 0, 1, 2), (3, 0, 1, 3), (3, 1, 0, 0), (3, 1, 0, 1), (3, 1, 0, 2), (3, 1, 0, 3), (4, 0, 0, 0), (4, 0, 0, 1), (4, 0, 0, 2), (4, 0, 0, 3), (4, 0, 0, 4)]
```

Ausgabe `checks63.py`, gekürzt um die Liste der 71 Tupel ohne h ≤ 3l. Die Liste steht in der vollen Ausgabe, und alle Tupel dort haben l ∈ {3, 4}.

```text
base 63: 1133
  without rho>=3         1140  (+7)
  without budget         3045  (+1912)
  without star           9161  (+8028)
  without j<=2delta      1840  (+707)
  without delta<=bound   1142  (+9)
  without B+1            1455  (+322)
  without B+2            1133  (+0)
  without line           1133  (+0)
  without imgline        1142  (+9)
  without k>=5           1133  (+0)
  without C+1            1155  (+22)
  without C+2            1133  (+0)
  without HK             1369  (+236)
  delta values without delta<=5: [(0, 58), (1, 214), (2, 374), (3, 274), (4, 161), (5, 52), (6, 9)]
  without h<=3l in universe: 1204 [...]
  Veronese profile only profile with h=4k-9: [(6, 10, 15, 0, 4)]

removed profiles 557
  switching off h<=3rho         revives   17 profiles {0: 2, 2: 6, 3: 6, 4: 3}
      [(7, 13, 22, 1, 1), (6, 12, 19, 1, 2), (6, 13, 19, 1, 2), (6, 13, 20, 1, 2), (7, 13, 22, 1, 2), (5, 9, 16, 1, 3), (5, 10, 16, 1, 3), (5, 10, 17, 1, 3), (5, 11, 16, 1, 3), (5, 11, 17, 1, 3), (4, 6, 13, 1, 4), (4, 7, 13, 1, 4), (4, 7, 14, 1, 4), (4, 8, 13, 1, 4), (4, 8, 14, 1, 4), (3, 4, 10, 1, 5), (3, 5, 10, 1, 5)]
  switching off SL-invariance   revives    0 profiles
  switching off Delta0-const    revives   47 profiles {0: 47}
  switching off Delta1-PZ       revives   66 profiles {1: 66}
  switching off PZ+             revives   35 profiles {2: 35}
  switching off hull-root       revives    0 profiles
  switching off KT              revives    2 profiles {2: 2}
      [(5, 12, 19, 2, 2), (5, 12, 19, 3, 2)]
  switching off KT-equality     revives   15 profiles {2: 15}
      [(5, 11, 18, 2, 1), (5, 11, 18, 3, 1), (5, 11, 18, 4, 1), (4, 8, 15, 2, 2), (4, 8, 15, 3, 2), (4, 8, 15, 4, 2), (5, 11, 18, 2, 2), (5, 11, 18, 3, 2), (5, 11, 18, 4, 2), (4, 8, 15, 2, 3), (4, 8, 15, 3, 3), (4, 8, 15, 4, 3), (5, 11, 18, 2, 3), (5, 11, 18, 3, 3), (5, 11, 18, 4, 3)]
  switching off Veronese-Astra  revives    0 profiles
  switching off conductor       revives    0 profiles
  profiles with no admissible defect split: 0

back-test at length 62 (base 238):
  off=[] slack 0: 1 [((8, 12, 18, 0, 2), [0], [0])]
  off=[] slack 1: 6 [((6, 8, 13, 0, 4), [1], [0, 1]), ((6, 9, 14, 0, 4), [1], [0, 1]), ((6, 10, 15, 1, 2), [1], [0, 1]), ((6, 10, 15, 1, 3), [1], [0, 1]), ((7, 11, 16, 0, 3), [1], [0, 1]), ((7, 12, 17, 0, 3), [1], [0, 1])]
  off=[] slack 2: 0 []
  off=['conductor'] slack 2: 6 [((4, 6, 10, 1, 4), [2], [0]), ((4, 7, 11, 1, 4), [2], [0]), ((5, 9, 13, 1, 3), [2], [0, 1]), ((5, 10, 14, 1, 3), [2], [0]), ((5, 10, 14, 1, 4), [2], [0]), ((6, 12, 16, 1, 2), [2], [0, 1])]

groups switched off -> (rest profiles, rest states):
   [] (576, 4077)
   ['SL-invariance', 'Veronese-Astra', 'conductor', 'hull-root'] (576, 4183)
   ['conductor'] (576, 4152)
   ['Veronese-Astra'] (576, 4088)
   ['SL-invariance'] (576, 4077)
   ['hull-root'] (576, 4097)
   ['KT', 'KT-equality'] (593, 4210)
   ['SL-invariance', 'h<=3rho'] (593, 4157)
```

Die Ausgabe enthält außerdem die K63-Tabelle aus §2.4 und bei der Rückwärtsprobe die Zeilen υ = 0 und 1 ohne K63. Sie sind gleich wie mit K63.

## 5. Was diese Lesung nicht leistet

**offen.**
- Die Prüfpunkte (3), (4), (7) und (8) des Berichts habe ich nicht gegengelesen. Ausgenommen sind die Längenkonstanten in §3.3 und die Neuzählung, die Punkt (8) zum Teil abdeckt.
- Die Glieder der Länge-62-Kette übernehme ich in der gegengelesenen Form. Ich habe sie nicht erneut hergeleitet.
- Die Rechnungen zählen Profile und Zustände. Sie prüfen keine Zerlegung.
- Eine Aussage über R(⟨4,2,10⟩) ≥ 64 trifft diese Datei nicht. Einen Status setzt sie nicht.
