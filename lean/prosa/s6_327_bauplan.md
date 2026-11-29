# Bauplan: 3×2×7 in Lean auf dem kurzen Weg (S6-01)

> **Hinweis vorab.** Diese Datei setzt keinen Status und enthält kein Prüfurteil. Die Kette zu R(⟨3,2,7⟩) ≥ 35 (B-033) hat den Status **behauptet**. Den Status setzt nur der Orchestrator. In diesem Auftrag entsteht kein Lean und kein Beweis. Die Kettendateien werden nicht geändert.

- Auftrag: S6-01, Stufe 6, Runde 1. Rolle: Formalisierer (Bauplan).
- Grundlage: `PROTOKOLL.md` Version 0.8 (Abschnitt 3, Stufe 6), `lean/prosa/s5_327_kette.md` (Stand d6469d8, im Folgenden „Kette“, Zeilenangaben dort), Sammelliste der Ungenauigkeiten in `pruefvermerke/B-033.md`, Lean-Bestand auf `stufe6` bei 2ea5e01.
- Beginn und Ende stehen in den Git-Zeitstempeln des Zweigs `claude/project-thread-4mzxkm`.
- Keine Subagenten, kein Fremdmodell, keine Rechnung.

---

## 0. Übersicht

**Der kurze Weg in drei Sätzen.** Jedes Verfahren der Länge 34 für ⟨3,2,7⟩ über einem Körper F gibt über einem unendlichen Erweiterungskörper L ein Verfahren der Länge 34, das (SN1), (SN2) erfüllt, auf α_t(e_00) = 1 skaliert ist und die Fasereigenschaft hat (Rahmen). Ein solches Verfahren gibt es über keinem Körper (Kern): In ihm ist Ω nicht leer (K-35 (G2)), und für z ∈ Ω ist w(z) ≠ 0 (K-35 (G4)) und w(z) = 0 (K-37). Mit der unteren Schranke 34 (K-18) folgt 35 ≤ R_F(⟨3,2,7⟩), mit dem Verfahren der Länge 35 (B-020) die Gleichheit.

**Ergebnis des Bauplans in Zahlen.**

- Glieder des kurzen Wegs: 34 (Abschnitt 1). Davon haben 8 ein Lean-Gegenstück mit passendem Wortlaut, 4 ein Gegenstück, das nur teilweise passt, 22 keines (Abschnitt 2).
- Vorgeschlagene Aussagen des Gerüsts: **32** (G-01 bis G-32, Abschnitt 3). Davon sind 25 Aussagen mit `sorry` im Gerüst, 7 Zusammensetzungen, die das Gerüst schon ohne `sorry` beweist (darunter der Endsatz). Keine der 32 liegt mit diesem Wortlaut schon in Lean vor; sie bauen auf 13 vorhandenen Gruppen von Lean-Sätzen auf (Abschnitt 2, Spalte „Gegenstück“), die unverändert wiederverwendet werden.
- Abweichungen von der empfohlenen Gliederung: sechs, alle klein (Abschnitt 4).
- Lücken im Sinn des Protokolls: **keine** (Abschnitt 8).

---

## 1. Die Glieder des kurzen Wegs mit berichtigtem Wortlaut

### 1.1 Welche Glieder dazugehören

Nach Protokoll Abschnitt 3, Stufe 6, „Beweisweg“:

- **Formalisiert wird:** Es gibt ein (S, T) ∈ 𝒢* ∩ 𝒢_gen (aus K-1, K-11, K-32). In der Normalform dazu ist Ω nicht leer (K-35 (G2)), und für z ∈ Ω ist w(z) ≠ 0 (K-35 (G4)) und w(z) = 0 (K-37).
- **Nicht formalisiert wird:** K-4, K-5, K-20, K-34, K-38, K-40, von K-39 alles über die Existenz eines Punktes hinaus, K-30 (b), K-33 (ii) und (iii), K-35 (G5). K-40 gehört nicht zum kurzen Weg, auch nicht in der Fassung von `lean/prosa/s5_327_k40.md`.

Aus den Voraussetzungszeilen der Kette folgt daraus die Liste der Glieder des kurzen Wegs (Abhängigkeiten nach Abschnitt 11 der Kette, bereinigt um die nicht formalisierten Teile):

| Glied | Teile im kurzen Weg | gebraucht von (im kurzen Weg) |
|---|---|---|
| K-1 | (a), (b) | K-11, K-32, Existenz des Punktes |
| K-2 | ganz | K-6, K-35 |
| K-3 | ganz | K-29, K-31 |
| K-6 | ganz | K-35, K-36 |
| K-7 | ganz | K-11, K-13 bis K-16, K-21, K-22 |
| K-8 | ganz | Endsatz |
| K-9 | ganz | K-18 (c) |
| K-10 | ganz | K-11, K-12, K-33 |
| K-11 | ganz | K-18 (b), Existenz des Punktes |
| K-12 | ganz | K-19, K-21 bis K-23, K-30, K-33, K-35, K-37 |
| K-13 bis K-17 | ganz | K-18, K-19, K-23 |
| K-18 | (b), (c); (a) als Weg zu (b) | Existenz des Punktes, Endsatz |
| K-19 | ganz (ohne den Kontrollabschnitt) | K-21, K-23 |
| K-21 bis K-29 | ganz | K-35 und folgende |
| K-30 | (a), (c), (d) | K-31, K-35 |
| K-31 | ganz | K-35 |
| K-32 | ganz | Existenz des Punktes, K-35 (G0) |
| K-33 | (i), (iv), (v) | K-35 (G0), (G1) |
| K-35 | (G0) bis (G4), (GM) | K-36, K-37, Endsatz |
| K-36 | ganz | K-37 |
| K-37 | ganz | Endsatz |
| K-41 | in der kurzen Fassung (1.3, „K-41′“) | – |

Das sind 34 Glieder: K-1, K-2, K-3, K-6 bis K-19, K-21 bis K-33, K-35 bis K-37 und K-41′.

### 1.2 Berichtigte Wortlaute

Berücksichtigt sind alle Einträge der Sammelliste in `pruefvermerke/B-033.md`, die ein Glied des kurzen Wegs betreffen. Einträge zu Gliedern außerhalb des kurzen Wegs (K-4, K-5, K-20, K-34, K-38 bis K-40, Kontrollabschnitt von K-19) und reine Beweisformulierungen ohne Folge für den Wortlaut sind am Ende jedes Glieds unter „Sammelliste“ nur genannt. Der Wortlaut des Kerns (K-19, K-21 bis K-31, K-33 (i), K-35 bis K-37) ist in der Fassung des Kerns geschrieben: An die Stelle von „V̂ ist die Normalform zu (S, T) ∈ 𝒢* (∩ 𝒢_gen) eines Verfahrens über K = F̄“ tritt die Lage (L) unten. Das ist die Gliederung aus dem Protokoll, kein neuer Inhalt; die Rahmenglieder liefern (L).

**Lage (L) des Kerns.** K ist ein beliebiger Körper. V̂ = (α̂_t, β̂_t, Ĉ_t)_{t=1..34} ist ein Verfahren der Länge 34 für ⟨3,2,7⟩ über K mit

- (SC) α̂_t(e_00) = 1 für alle t (skaliert; daraus folgt (SN1)),
- (SN2) für jedes x ∈ K^{2×7}, x ≠ 0, sind f_0(x), f_1(x), f_2(x) linear unabhängig,
- (FE) Fasereigenschaft: Sind t ≠ t′ und ξ(t) = ξ(t′), dann ist α̂_t = α̂_{t′}, oder α̂_t und α̂_{t′} haben beide Rang 1.

Alle Bezeichnungen aus den Abschnitten 1.2 und 1.4 der Kette werden für V̂ gebildet. Y := {t : α̂_t hat Rang 1}, Ω := {t : α̂_t hat Rang 2}. Für ein Verfahren mit (SC) ist α̂_t ≠ 0, also hat α̂_t Rang 1 oder 2, und Y, Ω zerlegen {1, …, 34}.

Die Wortlaute folgen. „Vor.“ ist die Zeile „Voraussetzungen“, berichtigt nach der Sammelliste.

**K-1 (Polynome über unendlichen Körpern).** Sei K ein unendlicher Körper und n ≥ 0. (a) Ein Polynom P ∈ K[x_1, …, x_n] mit P ≠ 0 hat eine Stelle x ∈ K^n mit P(x) ≠ 0 (für n = 0 ist P eine Konstante ≠ 0). (b) Das Produkt endlich vieler von 0 verschiedener Polynome ist ≠ 0. — Vor.: keine. Teil (c) (Zariski-offene Mengen) wird im kurzen Weg nicht gebraucht und entfällt. — Sammelliste: Fall n = 0 (S5-04) eingearbeitet; „Zariski-offen“ in (c) (S5-04, S5-09) entfällt mit (c).

**K-2 (Interpolation).** Sei K ein Körper und Π ⊆ K² endlich. Zu jedem ξ ∈ Π gibt es χ_ξ ∈ 𝒜 = K[a_1, a_2] mit χ_ξ(ξ) = 1 und χ_ξ(ξ′) = 0 für ξ′ ∈ Π ∖ {ξ}. Jede Funktion Π → K ist die Einschränkung eines Polynoms. χ_ξ ist nicht eindeutig; jede Wahl ist zulässig, und alle Aussagen über χ_ξ·v hängen nur von den Werten auf Π ab. — Vor.: keine. — Sammelliste: Π als Menge und Produktzeichen (S5-09): im Beweis Produkt mit ∏ schreiben; Nichteindeutigkeit (S5-09) eingearbeitet.

**K-3 (Koszul im Grad 2).** Wortlaut wie Kette Zeile 136, in jeder Charakteristik. Für Lean gleichwertig in entformter (dehomogenisierter) Fassung: Sind φ_0, φ_1, φ_2 ∈ P_2 mit φ_0 + a_1φ_1 + a_2φ_2 = 0 (als Polynom), dann gibt es ψ_{ik} ∈ P_1 mit ψ_{ii} = 0, ψ_{ki} = −ψ_{ik} und φ_i = Σ_k ψ_{ik}·a_k (a_0 = 1). Gleichwertig, weil die Homogenisierung P_d → 𝒮_d bijektiv ist und X_0Φ_0 + X_1Φ_1 + X_2Φ_2 der Homogenisierung von φ_0 + a_1φ_1 + a_2φ_2 entspricht; genau so benutzen K-29 und K-31 das Glied. — Vor.: keine.

**K-6 (Zerlegung eines 𝒜-Moduls nach Fasern).** Sei K ein Körper, r ≥ 1, ξ(t) ∈ K² für t = 1, …, r, Π := {ξ(t)}, T_ξ := {t : ξ(t) = ξ}, χ_ξ wie in K-2 für dieses Π. 𝒜 wirke auf K^r durch f·v := (f(ξ(t))·v_t)_t; diese Wirkung ist mit Summe und Produkt in 𝒜 verträglich. Ein Unterraum M ⊆ K^r heißt 𝒜-Modul, wenn a_1·M ⊆ M und a_2·M ⊆ M; dann ist f·M ⊆ M für jedes f ∈ 𝒜. Für einen 𝒜-Modul M sei M_ξ := χ_ξ·M (diese Bezeichnung gilt nur in K-6; in K-35, K-36 ist M_ξ := χ_ξ·K″). (i) bis (iv) wie Kette Zeilen 168 bis 171, (iv) mit „=“ (beide Inklusionen). — Vor.: K-2. — Sammelliste: Bemerkung zur Verträglichkeit (S5-04, S5-09), allgemeines r statt „wie in 1.4“ (S5-04, S5-09), Doppelbelegung von M_ξ (S5-04), (iv) beide Richtungen (S5-04) eingearbeitet.

**K-7 (Grundtatsachen über Verfahren).** Sei K ein Körper und V ein Verfahren der Länge r für ⟨3,2,m⟩ über K, Bezeichnungen aus 1.2 für V über K. (D1), (D2), (T1) bis (T5) wie Kette Zeilen 187 bis 193. — Vor.: nur (Z). — Sammelliste: 1.2 für F, K-7 für K (S5-04): hier für einen beliebigen Körper K geschrieben.

**K-8 (Körpererweiterung).** Wie Kette Zeile 201. Im kurzen Weg gebraucht wird nur der erste Satz (V ist über K ein Verfahren derselben Länge) und „α_t = 0 über K genau dann, wenn α_t = 0 über F“. Die Aussagen über Rang und Proportionalität werden nicht gebraucht und nicht formalisiert. — Sammelliste: „Proportionalität“ undefiniert und unbewiesen (S5-04, S5-09): entfällt im kurzen Weg.

**K-9 (Nullformen streichen).** Ist V ein Verfahren der Länge r für ⟨3,2,m⟩ über einem Körper K und α_t = 0 für ein t, dann ist V ohne den Index t ein Verfahren der Länge r − 1 für ⟨3,2,m⟩ über K. — Vor.: keine. — Sammelliste: Rahmen im Wortlaut (S5-04, S5-09) eingearbeitet.

**K-10 (Basiswechsel).** Sei V ein Verfahren der Länge r für ⟨3,2,m⟩ über einem Körper K, S ∈ GL_3(K), T ∈ GL_2(K). Dann ist V^{(S,T)} (1.3) ein Verfahren derselben Länge. Die Koeffizientenmatrix von α′_t ist Sᵀ·α_t·Tᵀ. Insbesondere hat α′_t denselben Rang wie α_t, und α′_t = 0 genau dann, wenn α_t = 0. Es gilt α′_t(e_{i0}) = s_iᵀ·α_t·pᵀ und α′_t(e_{i1}) = s_iᵀ·α_t·p′ᵀ. — Vor.: keine. — Sammelliste: V im Wortlaut (S5-04); „Proportionalität“ und „gleiche Spaltenräume“ (S5-04, S5-09) entfallen, gebraucht wird nur der Rang.

**K-11 (starke Normalisierung mit Polynom).** Sei K ein unendlicher Körper (nicht notwendig algebraisch abgeschlossen) und V ein Verfahren der Länge r ≥ 1 für ⟨3,2,m⟩ über K ohne Nullform. Dann gibt es ein Polynom Λ(s_0, p) ≠ 0 wie in Kette Zeile 225. Für den kurzen Weg in der Fassung „mit Zusatzfaktor“: Zu jedem Polynom h ≠ 0 in den 13 Einträgen von (S, T) gibt es (S, T) ∈ GL_3(K) × GL_2(K) mit h(S, T) ≠ 0, so dass V^{(S,T)} (SN1) und (SN2) erfüllt. — Vor.: K-1 (a), (b), K-7 (D2), K-10. — Sammelliste: „Sei K unendlich“ gegen Zeile 75, 78 (S5-04): 𝒢 und 𝒢* hier für einen beliebigen unendlichen Körper K erklärt; „ein 3×3-Minor“ knapp (S5-09): Beweisformulierung.

**K-12 (Skalierung).** Sei V ein Verfahren der Länge r für ⟨3,2,m⟩ über einem Körper K mit (SN1) (also α_t(e_00) ≠ 0 für alle t). Das Verfahren V̂ mit α̂_t := α_t/α_t(e_00), β̂_t := β_t, Ĉ_t := α_t(e_00)·C_t ist ein Verfahren der Länge r für ⟨3,2,m⟩ mit (SC); erfüllt V (SN2), dann auch V̂. α̂_t hat denselben Rang wie α_t. Für jedes Verfahren mit (SC) gilt: D(e_00) ist die Einheitsmatrix, f_0 = ℬ und f_i(x) = a_i·f_0(x) mit a_i := (α̂_t(e_{i0}))_t. Die Normalform zu (S, T) ∈ 𝒢* ist V̂ für V^{(S,T)}. — Vor.: keine (für „Normalform“: K-10). — Sammelliste: „für ⟨3,2,m⟩“ (S5-18, S5-19), a_i bei allgemeinem r, m (S5-04, S5-09) eingearbeitet. Abweichung: Der Satz ist in Konstruktion (Rahmen) und Eigenschaften eines skalierten Verfahrens (Kern) geteilt, siehe Abschnitt 4.

**K-13 bis K-17 (Lemma B, C/D/E, Lemma 10 mit (G), H, I).** Wortlaute wie Kette Zeilen 255 bis 314, für ein Verfahren V der Länge r für ⟨3,2,m⟩ über einem **beliebigen Körper K** (in K-13 bis K-17 nicht der algebraische Abschluss; die Doppelbelegung entfällt). K-14 (iii): für alle i ∈ {0, 1, 2} und y ∈ K^{2×m}. — Vor.: K-13: (SN1), (SN2), K-7 (T4). K-14: (SN1), K-7. K-15: (SN1), K-7, K-14 (i) bis (iv). K-16: (SN1), K-7 (T4), K-14 (i) bis (iii). K-17: (SN1), (SN2), K-13, K-16; in K-17 genügt „dim(f_0(Ŝ)+f_1(Ŝ)+f_2(Ŝ)) ≤ dim f_0(N) ≤ dim N“, ohne (T4). — Sammelliste: Doppelbelegung von K (S5-05, S5-10), Bereich in K-14 (iii) (S5-10), K-14 (i) in K-16 (S5-05, S5-10), „≤ genügt“ in K-17 (S5-05, S5-10) eingearbeitet; Zeile 296 und Größenangaben an e_{01} in K-15 (S5-05, S5-10) sind Beweisformulierungen.

**K-18 (untere Schranke 34, keine Nullform).** (a) wie Kette Zeile 323, über einem beliebigen Körper. (b) R_F(⟨3,2,7⟩) ≥ 34 für jeden Körper F. (c) Ist V ein Verfahren der Länge 34 für ⟨3,2,7⟩ über einem Körper F, dann ist kein α_t die Nullform; dasselbe gilt für V über jedem Erweiterungskörper L von F. — Vor.: K-8, K-9, K-10, K-11, K-14 (i), K-15, K-17; dazu: Jeder Körper hat einen unendlichen Erweiterungskörper (etwa F(X)). — Sammelliste: „algebraisch abgeschlossen ⇒ unendlich“ nicht genannt (S5-05, S5-10): ersetzt durch „es gibt einen unendlichen Erweiterungskörper“; so macht es auch der Lean-Bestand (`RatFunc`). Der Teil „für V über K = F̄ ist 𝒢* ≠ ∅“ von (c) geht in die Existenz des Punktes (K-41′) ein.

**K-19 (Restfall).** Sei V̂ ein Verfahren der Länge 34 für ⟨3,2,7⟩ über einem beliebigen Körper mit (SN1) und (SN2). Dann gilt dim Q = 6, rk L = 6, rk H = 4, dim N = 3, Δ = 2, dim Ŝ = 1. — Vor.: (SN1), (SN2), K-7 (T4), K-13, K-14 (i), K-15, K-16, K-17. — Sammelliste: „jede Normalform“ elliptisch (S5-05): Zusatz über Normalformen gestrichen, er folgt aus K-12; (T4) für „= 3“ (S5-05) in die Liste aufgenommen. Der Kontrollabschnitt (Zeilen 353 bis 364) ist kein Teil des Glieds.

**K-21 (die Räume J, K′, f_0(N), f_0(Ŝ)).** In Lage (L) (nur (SC), (SN2) werden gebraucht) gelten (a) bis (d) wie Kette Zeilen 386 bis 389. Dabei ist ℬ̂ = ℬ von V̂. — Vor.: K-7 (T3), (T4), K-12, K-14 (i), K-19. — Sammelliste: ℬ̂ (S5-11) erklärt; Injektivität in (d) (S5-11): Beweis nennt (T4) erneut.

**K-22 (Brent-Gruppen (A) bis (D), (C′)).** In Lage (L) gelten (A) bis (D), die Aussagen für j ∈ J und (C′) wie Kette Zeilen 401 bis 407. Zusätzlich im Wortlaut: J ⊆ K′. — Vor.: K-7 (T3), K-12, K-14 (i), K-21 (a), Brent-Gleichungen. — Sammelliste: „J ⊆ K′ nicht ausdrücklich im Wortlaut“ (S5-13) eingearbeitet.

**K-23 (der Vektor w und die Zahl e).** In Lage (L) sei v ∈ Ŝ, v ≠ 0, und w := f_0(v). (a) bis (e) wie Kette Zeilen 424 bis 428. e hängt nicht von der Wahl von v ab. — Vor.: (SN2), K-7 (T4), K-12, K-13, K-19, K-21. — Sammelliste: (T4) für „w ≠ 0“ (S5-06 U1, S5-11) aufgenommen; Unabhängigkeit von der Wahl (S5-11) in den Wortlaut aufgenommen (folgt aus (a)).

**K-24 (Zerlegungssatz).** In Lage (L): K^34 = K″ + b_0·K′ und dim K″ ≥ 21. — Vor.: K-21 (b), K-22.

**K-25 (Bedingung (D′)).** In Lage (L): (a) bis (d) wie Kette Zeilen 449 bis 452. — Vor.: K-21 (a), (b), K-22 (D).

**K-26 (ω_{ik}·J ⊆ K″).** In Lage (L): ω_{ik}·j ∈ K″ für alle j ∈ J und 0 ≤ i, k ≤ 2. — Vor.: K-12 (a_0 = 1), K-22 (C). — Sammelliste: a_0 = 1 (S5-06 U2, S5-11) aufgenommen.

**K-27 (Abschlusslemma).** In Lage (L) mit w wie in K-23 gelte dim K″ = 21 und (KS) (Kette Zeile 475). Dann gelten (a) bis (d) wie Kette Zeilen 478 bis 481. — Vor.: dim K″ = 21, (KS), K-12 (a_0 = 1), K-21 (b) (dim K′ = 13), K-23 (b), (c), K-25 (d), K-26. — Sammelliste: dim K′ = 13 und a_0 = 1 (S5-06 U3, S5-11) aufgenommen.

**K-28 (Gestalt bei e = 3).** In Lage (L) mit w wie in K-23 gelte e = 3. Wortlaut wie Kette Zeilen 498 bis 502. — Vor.: K-21 (a), (b), K-23 (c), K-24.

**K-29 (Satz R bei e = 3).** In Lage (L) mit w wie in K-23 gelte e = 3. Dann gilt (KS) und dim K″ = 21, also (a) bis (d) von K-27. — Vor.: K-3, K-27, K-28.

**K-30 (Gestalt bei e = 2), Teile (a), (c), (d).** In Lage (L) mit w wie in K-23 gelte e = 2. (a), (c), (d) wie Kette Zeilen 526, 528, 529; in (c) heißt die Menge {u_1G_1 + u_2G_2 : G_1, G_2 ∈ P_d} hier **(u_1, u_2)·P_d**, um die Überladung von u·P_d zu vermeiden; (d) mit dim b_0·K′ = 13. Teil (b) (Irreduzibilität) gehört nicht zum kurzen Weg. — Vor.: (SN2), K-12, K-21, K-23, K-24. — Sammelliste: Schreibweise u·P_d (S5-06 U4), dim b_0K′ = 13 (S5-11) eingearbeitet.

**K-31 (Satz R bei e = 2).** In Lage (L) mit w wie in K-23 gelte e = 2. Dann gilt (KS) und dim K″ = 21, also (a) bis (d) von K-27. — Vor.: K-3, K-27, K-30 (a), (c), (d).

**K-32 (Lemma F, berichtigt).** Sei K ein unendlicher Körper und seien α, α′ ∈ K^{3×2} von 0 verschiedene Matrizen, V(α, α′) := {p ∈ K^{1×2} : α·pᵀ und α′·pᵀ sind linear abhängig}. Dann gilt genau eine der beiden Aussagen: (1) (I) α′ = λ·α mit λ ≠ 0, oder (II) α, α′ haben beide Rang 1 und denselben Spaltenraum; (2) einer der drei 2×2-Minoren von (α·pᵀ | α′·pᵀ) ist als Polynom in p nicht das Nullpolynom, er ist homogen vom Grad 2, und V(α, α′) liegt in seiner Nullstellenmenge. „Genau eine“: Unter (I) oder (II) ist V(α, α′) = K^{1×2}, also verschwinden alle drei Minoren als Funktionen und, weil K unendlich ist, als Polynome (K-1 (a)); dann gilt (2) nicht. — Vor.: K unendlich, K-1 (a), (b). — Sammelliste: Ausschluss von (1) und (2) (S5-07, S5-12) eingearbeitet. Für Lean genügt die Richtung „nicht (I) und nicht (II) ⇒ (2)“.

**K-33 (a-Punkte unter Basiswechsel), Teile (i), (iv), (v).** Sei V ein Verfahren der Länge r für ⟨3,2,m⟩ über einem Körper K ohne Nullform, (S, T) ∈ 𝒢* mit Spalten s_i von S und erster Zeile p von T, V̂ die Normalform. Für jedes t gilt: Die Koeffizientenmatrix von α̂_t hat die Spalten a(t) = Sᵀα_tpᵀ/(s_0ᵀα_tpᵀ) und b(t) = Sᵀα_tp′ᵀ/(s_0ᵀα_tpᵀ), und s_0ᵀα_tpᵀ ≠ 0. (i) (c_1(t), c_2(t)) = (0, 0) genau dann, wenn α_t Rang 1 hat; das gilt für jedes Verfahren mit (SC) mit α̂_t an Stelle von α_t (Kernfassung). (iv) Ist α_{t′} = λ·α_t mit λ ≠ 0, dann α̂_{t′} = α̂_t, insbesondere a(t′) = a(t) und b(t′) = b(t). (v) ξ(t) = ξ(t′) genau dann, wenn p ∈ V(α_t, α_{t′}). — Vor.: K-10, K-12, (SN1) für V^{(S,T)}; für (v) die Bezeichnung aus K-32; α_t ≠ 0 für alle t. — Sammelliste: schiefe Einleitung (S5-07, S5-12) umformuliert; λ_t aus (iii) entfällt mit (iii) (S5-07); α_t ≠ 0 für K-32 (S5-12) ausdrücklich. (iv) in der Fassung α̂_{t′} = α̂_t, weil (FE) so lautet.

**K-35 (Satz G), Teile (G0) bis (G4), (GM).** In Lage (L) mit w wie in K-23, Σ := {t : w_t ≠ 0}:
 (G0) Jede Faser T_ξ liegt ganz in Y oder ganz in Ω. Auf einer Faser in Ω sind α̂_t, also a, b und b_0, c_1, c_2 konstant.
 (G1) c_1 = c_2 = 0 auf Y, und (c_1(z), c_2(z)) ≠ (0, 0) für z ∈ Ω.
 (G2) Für jede Faser T_ξ ⊆ Y ist |T_ξ| = 2·d_ξ (d_ξ := dim χ_ξ·K″), Σ_{T_ξ ⊆ Y} d_ξ = 13, |Y| = 26, |Ω| = 8.
 (G3) K′ ∩ K^Ω = 0, K″ = K′ ⊕ K^Ω, Θ(J³_0) = K^Ω.
 (G4) Für jedes z ∈ Ω ist T_{ξ(z)} = {z} und w(z) ≠ 0.
 (GM) dim K″ = 21, K″ ist ein 𝒜-Modul, K″ = K′ ⊕ Θ(J³_0), J³_0 ⊆ (w·P_2)³, K^34 = K″ + b_0·K′.
 — Vor.: (FE), K-2, K-6, K-12, K-23, K-24, K-25 (c), (d), K-27, K-28, K-29, K-30 (a), (c), (d), K-31, K-33 (i). In Lage (L) ersetzt (FE) die Glieder K-32 und K-33 (iv), (v) im Beweis von (G0). — Sammelliste: K-25 (c) (S5-07, S5-12) aufgenommen; m_{tt′} nur für t < t′ (S5-07) entfällt in Lage (L) (Paare ungeordnet in (FE)). (G5) gehört nicht zum kurzen Weg.

**K-36 (Operatoren τ, ν auf Y).** In Lage (L) mit w wie in K-23: (a) bis (c) wie Kette Zeilen 635 bis 643. In (a) ist K″|_Y mit ⊕_{T_ξ ⊆ Y} M_ξ über die Bijektion aus K-6 (iii) gleichgesetzt. — Vor.: K-6, K-21 (b) und K-22 (J ⊆ K′), K-22 (B) in der Form b_0·π(j) ∈ K′, κ(j) ∈ K′, π(j) = b_0·j + κ(j); K-35 (G0), (G2), (GM). K-24 ist nicht nötig, (GM) genügt. — Sammelliste: Satzverdopplung Zeile 648 und Marke „(b)“ statt „(c)“ (S5-07, S5-13) sind Beweisformulierungen; K-24 und j ∈ K′ (S5-07, S5-13), Identifikation in (a) (S5-13) eingearbeitet.

**K-37 (lokaler Widerspruch).** In Lage (L) mit w wie in K-23 gilt für jedes z ∈ Ω: w(z) = 0. Benutzt werden: a_0 = 1 (K-12); (B), (C′), π(j) = b_0·j + κ(j), κ(j) ∈ K′, J ⊆ K′ (K-22); dim K′ = 13 (K-21 (b)); w·P_2 ⊆ J (K-23 (c)); K″ als 𝒜-Modul und K^34 = K″ + b_0·K′ ((GM)); (G0) bis (G3); τ, ν aus K-36. Die Voraussetzung w·P_3 ⊆ K′ wird nicht gebraucht: 𝔪 wird nur auf G ∈ P_2 angewandt. — Vor.: K-12, K-21 (b), K-22, K-23 (c), K-35 (G0) bis (G3), (GM), K-36. — Sammelliste: Rahmen im Wortlaut (S5-13: Lage (L)), dim K′ = 13 (S5-07, S5-13), w·P_3 ⊆ K′ nicht gebraucht (S5-13), „(w·G)|_Y“ (S5-13) eingearbeitet.

**K-41′ (Endsatz, kurze Fassung).** Für jeden Körper F ist R_F(⟨3,2,7⟩) ≥ 35. Beweis in der kurzen Fassung: Nach K-18 (b) hat jedes Verfahren mindestens Länge 34. Angenommen, V hat Länge 34. Sei L ein unendlicher Erweiterungskörper von F; V ist über L ein Verfahren (K-8) ohne Nullform (K-18 (c)). Das Produkt h aus det S, det T und allen Minoren m_{tt′}(p) (K-32 (2), für alle ungeordneten Paare t ≠ t′, die weder (I) noch (II) erfüllen) ist ein Polynom ≠ 0 (K-1 (b)). K-11 mit Zusatzfaktor h gibt (S, T) mit (SN1), (SN2) für V^{(S,T)} und h(S, T) ≠ 0. Die Normalform V̂ (K-12) erfüllt (SC), (SN2) und, nach K-33 (v), K-32 und K-33 (iv), (FE); dabei ist der Rang von α̂_t der von α_t (K-10, K-12). Das ist Lage (L) über L. Nach K-35 (G2) gibt es z ∈ Ω, nach (G4) ist w(z) ≠ 0, nach K-37 ist w(z) = 0. Widerspruch. — Vor.: K-1, K-8, K-10, K-11, K-12, K-18 (b), (c), K-23, K-32, K-33 (iv), (v), K-35, K-37. Gegenüber K-41 der Kette entfallen K-38 und K-40. — Sammelliste: Existenz des Minimums R_F (S5-07): In Lean ist das `tensorRank_attained` bzw. `Nat.sInf_mem` (vorhanden).

---

## 2. Lean-Gegenstücke der Glieder

Gelesen ist der Stand von `stufe6` bei 2ea5e01. „passt“ heißt: Der Lean-Satz hat den Inhalt des Wortlauts aus 1.2 (in Lean-Schreibweise, Ungleichungen in ℕ ohne Subtraktion). „teilweise“ heißt: Ein Teil ist vorhanden, oder der Inhalt ist da, aber der Wortlaut reicht für den kurzen Weg nicht. Pfade relativ zu `lean/`.

| Glied | Gegenstück (Datei, Name) | Wortlaut |
|---|---|---|
| K-1 | `YangBounds/YangN3Teil2.lean`: `IsPolyFun`, `IsNonzeroPolyFun`, `IsNonzeroPolyFun.mul`, `IsNonzeroPolyFun.prod` (mit `[Infinite K]`, über `MvPolynomial.funext`) | teilweise: (a), (b) in der Form „Polynomfunktion, die nicht überall verschwindet“; reicht für den kurzen Weg |
| K-2 | – | fehlt |
| K-3 | – | fehlt |
| K-6 | – | fehlt |
| K-7 | `YangBounds/YangN3Teil3.lean`: `G1_bvec_injective` (T1), `G2_W_surjective` (T2), `G3_finrank_ker_W` (T3, als `dim ker W + 3m = r`), `G4_f0_injective` (T4), `W_mul` (D2, (T5) mit `A = e32 i 0`); (D1) ist Kommutativität in `Fin r → K` | passt |
| K-8 | `YangBounds/YangN3Teil1.lean`: `BilinearAlgorithm.baseChange`, `extendForm_eq_zero_iff`, `exists_infinite_extension` (`RatFunc K`), `le_tensorRank_of_infinite` | passt (für die im kurzen Weg gebrauchten Teile) |
| K-9 | `YangBounds/YangN3Teil2.lean`: `removeZeroAlpha`, `removeZeroAlpha_alpha_ne_zero`, `removeZeroAlpha_length_le` | passt |
| K-10 | `YangBounds/YangN3Teil2.lean`: `changeBasis`, `changeBasis_alpha_apply`, `changeBasis_beta_apply`, `mul_unitMatrix_mul` (`S·e_ij·T = outer (Spalte i von S) (Zeile j von T)`) | teilweise: Verfahren und Formel für α′_t(e_ij) vorhanden; Invarianz des Rangs fehlt (G-26) |
| K-11 | `YangBounds/YangN3Teil2.lean`: `lemmaA`, `exists_suppPoly`, `alpha_isNonzeroPolyFun`, `detS_isNonzeroPolyFun`, `detT_isNonzeroPolyFun`, `exists_stronglyNormalized` | teilweise: `lemmaA` liefert nur ein (S, T); das Polynom Λ steht nicht im Wortlaut, ein Zusatzfaktor ist nicht möglich. Der Beweis überträgt sich wörtlich mit einem weiteren Faktor (G-25) |
| K-12 | – (in `YangBounds/S4BedingterAusschluss.lean` nur als Hypothese `hnorm`) | fehlt |
| K-13 | `YangN3Teil3.lean`: `lemma_B` | passt |
| K-14 | `YangN3Teil3.lean`: `lemma_C_f`, `lemma_C_g`, `J_le_ker`, `finrank_J`, `finrank_Kbar` (Q als Bild von K′ in K^r/J, `dim Q + 4m = r`), `lemma_D`, `lemma_E`; (iv) ist Matrixrechnung (`unitMatrix_mul_unitMatrix` in `S4BedingterAusschluss.lean`) | passt |
| K-15 | `YangN3Teil3.lean`: `lemma_F` (Kern von Φ; Name kollidiert mit Lemma F = K-32 der Kette), `ineq_G` | passt |
| K-16 | `YangN3Teil3.lean`: `lemma_H` (`dim N + rk L ≤ dim Ŝ + 2 rk H`), `Ssub` = Ŝ | passt |
| K-17 | `YangN3Teil3.lean`: `lemma_I` (`rk L + min 2 (dim N) ≤ 2 rk H`) | passt |
| K-18 | (a): `YangN3Teil3.yang_n3_of_stronglyNormalized` (m = 7: `170 ≤ 5 r`); (b): `YangBounds/YangN3.lean`: `YangN3.yang_n3_infinite`, `YangN3.yang_theorem_one_proof`, `YangBounds/Statements.lean`: `yang_theorem_one`; (c): – | teilweise: (a), (b) passen, (c) fehlt (G-27) |
| K-19 | – (Zutaten in `YangN3Teil3.lean`; `yang_n3_of_stronglyNormalized` zeigt nur `24 m + 2 ≤ 5 r`) | fehlt |
| K-21 | – | fehlt |
| K-22 | `YangBounds/S4BedingterAusschluss.lean`: `aVec`, `bVec`, `pVec`, `qVec`, `Wmap`, `Kprime`, `Jspace`, `cVec`, `brent`, `W_aq` (A), `W_ap`, `W_bq`, `aVec_mul_mem_Kprime`, `C_mem_Kprime` (C), `W_b_eq_zero` (Teil von (D)), `c_mul_mem_rep` ((C′) in einer an (INJ5) gebundenen Form) | fehlt als Glied; die Bausteine (A), (C) und Teile von (D) sind vorhanden, (B), (D) ganz, κ und (C′) in der Form der Kette fehlen. Zählt in Abschnitt 0 bei „teilweise“ nicht mit, weil kein Satz den Wortlaut auch nur teilweise trägt; die Bausteine werden wiederverwendet |
| K-23 bis K-31 | – (in `S4BedingterAusschluss.lean` die Bausteine `ev`, `mulP`, `rep`, `rep_unique`, `Kprime_le_rep` für formale Polynome in a_1, a_2) | fehlt |
| K-32 | – | fehlt |
| K-33 | – | fehlt |
| K-35 | – | fehlt |
| K-36 | – | fehlt |
| K-37 | – | fehlt |
| K-41′ | – (Muster: `YangN3.yang_theorem_one_proof`, `le_tensorRank_of_infinite`; Brücke zu `MatMulRank.tensorRank`: `MatMulRank/Solution.lean`: `tensorRank_eq_yangBounds`) | fehlt |

**Zählung.**

- passt (ganzes Glied, soweit im kurzen Weg gebraucht): K-7, K-8, K-9, K-13, K-14, K-15, K-16, K-17 (**8**).
- teilweise: K-1, K-10, K-11, K-18 (**4**).
- fehlt: K-2, K-3, K-6, K-12, K-19, K-21 bis K-33, K-35 bis K-37, K-41′ (**22**; K-22 zählt hier, obwohl Bausteine vorhanden sind).

Summe 8 + 4 + 22 = 34.

**Hinweise zum Bestand, die das Gerüst beachten muss (keine Lücken):**

1. Zwei Fassungen derselben Objekte: `YangN3Teil3.W` und `S4BedingterAusschluss.Wmap` haben dieselbe Abbildungsvorschrift, ebenso `YangN3Teil3.avec alg (e32 i 0)` und `S4BedingterAusschluss.aVec alg i`. Das Gerüst legt die Gleichheit einmal in der Definitionsdatei ab (Beweis `rfl` oder `ext`), statt eine dritte Fassung einzuführen.
2. `YangN3Teil3` parametrisiert U durch y ∈ K^m (`emb y` hat Zeile 0 gleich 0 und Zeile 1 gleich y). N und Ŝ (`Ssub`) sind Unterräume von K^m, J ist `range (φ alg 0)`. Für ein Verfahren mit (SC) ist `φ alg 0 y = Σ_k y_k • qVec alg k`, also `J alg = Jspace alg`.
3. Q ist in Lean `Kbar alg`, das Bild von K′ in K^r/J, nicht der Quotient K′/J. Die Dimensionen stimmen überein (`finrank_Kbar`).
4. Der Name `lemma_F` in `YangN3Teil3.lean` ist K-15. Der neue Satz zu K-32 bekommt einen anderen Namen.
5. Formale Polynome in a_1, a_2 sind in `S4BedingterAusschluss.lean` `MvPolynomial (Fin 2) K` mit `X 0 ↔ a_1`, `X 1 ↔ a_2`; v·P_d ist `mulP (aVec 1) (aVec 2) v d` (Bild von `restrictTotalDegree`). Das Gerüst übernimmt das.

---

## 3. Vorgeschlagene Aussagen des Gerüsts

### 3.1 Allgemeines

- Namensraum `YangBounds.K327`, Programmcode englisch (`CLAUDE.md` Regel 11). Jede neue Datei hat den Kopf `module`, nur `public import` und `@[expose] public section` (Anforderungen P-13, P-16 aus `palomar/ANFORDERUNGEN.md`). Kein eigenes Axiom, kein `native_decide`.
- **Eine Datei je späterem Beweisauftrag.** Damit Aufträge einer Runde nicht voneinander abhängen (Protokoll Abschnitt 6) und ihre Pull Requests nicht dieselbe Datei ändern, liegt jede Aussage mit `sorry` in der Datei, die ihr Beweisauftrag ändert (Liste in 3.5). Dateien importieren die Aussagen, die ihr Beweis benutzen darf; da diese mit festem Wortlaut im Gerüst stehen, kann jeder Auftrag sie benutzen, auch solange sie noch `sorry` zeigen.
- Kontext der Kernaussagen, wenn nichts anderes steht:
  `variable {K : Type u} [Field K] (alg : BilinearAlgorithm K 3 2 7 34) (hs : Scaled alg) (h2 : YangN3Teil3.SN2 alg)`.
  Kein `[Infinite K]` im Kern.
- Schreibweise unten: „Lean-nah“ heißt: so nah an Lean, wie es ohne Bau geht. Genaue Typen (Unterraum gegen Bild einer linearen Abbildung, `Finset` gegen `Set`) legt der Gerüstauftrag fest. Er darf Wortlaute ändern, wenn das Gerüst sonst nicht baut, mit altem und neuem Wortlaut im Bericht (Protokoll, „Aussagen ändern“).

### 3.2 Definitionen (Datei `YangBounds/K327Defs.lean`, keine Aussage mit `sorry`)

Wiederverwendet: `S4BedingterAusschluss.{aVec, bVec, pVec, qVec, Wmap, Kprime, Jspace, cVec, ev, mulP}`, `YangN3Teil3.{SN1, SN2, f, φ, J, Kbar, L, H, N, Ssub}`, `YangN3Teil2.{Var, matS, matT, rowT, changeBasis, IsNonzeroPolyFun}`. Neu:

| Name | Bedeutung | Lean-nah |
|---|---|---|
| `coeffMat α` | Koeffizientenmatrix (1.1) | `Matrix.of fun i j => α (unitMatrix i j) : Matrix (Fin 3) (Fin 2) K` |
| `Scaled alg` | (SC) | `∀ t, alg.alpha t (unitMatrix 0 0) = 1` |
| `aPoint alg t` | a-Punkt ξ(t) | `![aVec alg 1 t, aVec alg 2 t] : Fin 2 → K` |
| `FiberProp alg` | (FE) | `∀ t t', t ≠ t' → aPoint alg t = aPoint alg t' → alg.alpha t = alg.alpha t' ∨ ((coeffMat (alg.alpha t)).rank = 1 ∧ (coeffMat (alg.alpha t')).rank = 1)` |
| `Yset alg`, `Om alg` | Y, Ω | `Finset.univ.filter fun t => (coeffMat (alg.alpha t)).rank = 1` bzw. `= 2` |
| `onSet X v` | Einschränkung auf X ⊆ Indizes, als Vektor in K^34 (außerhalb X null) | `fun t => if t ∈ X then v t else 0`; K^X ist `{v | ∀ t ∉ X, v t = 0}` |
| `chi alg ξ` | χ_ξ·1 (Indikator der Faser) | `fun t => if aPoint alg t = ξ then 1 else 0` |
| `jv alg y`, `piv alg y` | j = Σ y_k q_k, π(j) = Σ y_k p_k | `∑ k, y k • qVec alg k`, `∑ k, y k • pVec alg k` (y : Fin 7 → K; π wird über die Koordinaten y erklärt, nicht als Abbildung auf J) |
| `kappa alg y` | κ(j) | `piv alg y - bVec alg 0 * jv alg y` |
| `Kpp alg` | K″ | `Kprime alg ⊔ (Kprime alg).map (LinearMap.mulLeft K (aVec alg 1)) ⊔ (Kprime alg).map (LinearMap.mulLeft K (aVec alg 2))` |
| `wP alg v d` | v·P_d | `mulP (aVec alg 1) (aVec alg 2) v d` |
| `IsAModule alg M` | 𝒜-Modul | `∀ x ∈ M, aVec alg 1 * x ∈ M ∧ aVec alg 2 * x ∈ M` |
| `J30 alg` | J³_0 | Unterraum von `Fin 3 → Fin 34 → K`: `{j | (∀ i, j i ∈ Jspace alg) ∧ j 0 + aVec alg 1 * j 1 + aVec alg 2 * j 2 = 0}` |
| `Theta alg` | Θ | lineare Abbildung `j ↦ ∑ i, bVec alg i * j i` |
| `IsW alg w` | w wie in K-23 | `∃ v ∈ Ssub alg, v ≠ 0 ∧ w = φ alg 0 v` |
| `Xa i` | 1, a_1, a_2 als Polynome | `![1, X 0, X 1] : Fin 3 → MvPolynomial (Fin 2) K` |
| `KS alg w` | (KS) | `∀ j ∈ J30 alg, ∃ ψ : Fin 3 → Fin 3 → MvPolynomial (Fin 2) K, (∀ i k, (ψ i k).totalDegree ≤ 1) ∧ (∀ i, ψ i i = 0) ∧ (∀ i k, ψ k i = -ψ i k) ∧ ∀ i, j i = w * ev (aVec alg 1) (aVec alg 2) (∑ k, ψ i k * Xa k)` |
| `scaleAlg alg h1` | Skalierung (K-12) | Verfahren mit `alpha t := (alg.alpha t (unitMatrix 0 0))⁻¹ • alg.alpha t`, `beta t := alg.beta t`, `coeff t := alg.alpha t (unitMatrix 0 0) • alg.coeff t`; das Feld `correct` beweist das Gerüst selbst (eine Zeile Rechnung), damit die Definition kein `sorry` trägt |

Dazu in derselben Datei die Brückenlemmas aus Abschnitt 2, Hinweis 1 (`Wmap alg = YangN3Teil3.W alg`, `aVec alg i = YangN3Teil3.avec alg (e32 i 0)`), mit Beweis.

### 3.3 Aussagen mit `sorry` (25)

Spalte „hängt ab von“: Aussagen des Gerüsts und vorhandene Sätze, die der Beweis nach der Kette benutzt.

**Kern**

| Nr. | Name | Aussage (Lean-nah) | Glieder | hängt ab von |
|---|---|---|---|---|
| G-01 | `restfall` | Für `alg : BilinearAlgorithm K 3 2 7 34` mit `SN1`, `SN2`: `finrank K (Kbar alg) = 6 ∧ finrank K (range (L alg)) = 6 ∧ finrank K (range (H alg)) = 4 ∧ finrank K (N alg) = 3 ∧ finrank K (Ssub alg) = 1` | K-19 | `finrank_Kbar`, `rank_L_le_q`, `ineq_G`, `lemma_H`, `lemma_I`, `lemma_B`, `G4_f0_injective` |
| G-02 | `scaled_basics` | (hs): `SN1 alg`; `∀ i x, f alg i x = aVec alg i * bvec alg x`; `∀ y, φ alg 0 y = jv alg y`; `∀ t, (coeffMat (alg.alpha t)).rank = 1 ∨ (coeffMat (alg.alpha t)).rank = 2`; `∀ t, (coeffMat (alg.alpha t)).rank = 1 ↔ cVec alg 1 t = 0 ∧ cVec alg 2 t = 0` | K-12 (Kernteil), K-33 (i) | – |
| G-03 | `spaces` | (hs, h2): `YangN3Teil3.J alg = Jspace alg`; `LinearIndependent K (qVec alg)`; `finrank K (Kprime alg) = 13`; `Kprime alg = Jspace alg ⊔ (Jspace alg).map (mulLeft (aVec alg 1)) ⊔ (Jspace alg).map (mulLeft (aVec alg 2))`; `(N alg).map (φ alg 0) = {j ∈ Jspace | aVec 1 * j ∈ Jspace ∧ aVec 2 * j ∈ Jspace}` mit `finrank = 3`; `(Ssub alg).map (φ alg 0) = {j ∈ f₀N | aVec 1 * j ∈ f₀N ∧ aVec 2 * j ∈ f₀N}` mit `finrank = 1` | K-21 | G-01, G-02, `G3_finrank_ker_W`, `G4_f0_injective`, `finrank_J` |
| G-04 | `brent_groups` | (hs): für alle i, k: `aVec i * qVec k ∈ Kprime`, `bVec i * pVec k ∈ Kprime`, `aVec i * pVec k - bVec i * qVec k ∈ Kprime`; `LinearIndependent K (fun ik : Fin 3 × Fin 7 => (Kprime alg).mkQ (bVec ik.1 * qVec ik.2))`; `Kprime alg ⊔ span (range fun ik => bVec ik.1 * qVec ik.2) = ⊤`; `Jspace alg ≤ Kprime alg`; für alle y: `kappa alg y ∈ Kprime`, `∀ i, bVec i * piv y ∈ Kprime`, `∀ i, aVec i * piv y - bVec i * jv y ∈ Kprime`, `∀ i ∈ {1,2}, cVec i * jv y - aVec i * kappa y ∈ Kprime` | K-22 | G-02, `brent`, `W_aq`, `W_ap`, `W_bq`, `G3_finrank_ker_W` |
| G-05 | `vector_w` | (hs, h2): `∃ w, IsW alg w`; für jedes `w` mit `IsW alg w`: `w ∈ Jspace ∧ w ≠ 0 ∧ (N alg).map (φ alg 0) = wP alg w 1 ∧ finrank (wP alg w 1) = 3 ∧ wP alg w 2 ≤ Jspace alg ∧ wP alg w 3 ≤ Kprime alg ∧ (finrank (wP alg w 2) = 5 ∨ finrank (wP alg w 2) = 6)`; und für `w, w'` mit `IsW`: `∃ c ≠ 0, w' = c • w` | K-23 | G-01, G-02, G-03, `lemma_B` |
| G-06 | `decomposition` | (hs, h2): `Kpp alg ⊔ (Kprime alg).map (mulLeft (bVec alg 0)) = ⊤ ∧ 21 ≤ finrank K (Kpp alg)` | K-24 | G-03, G-04 |
| G-07 | `condition_D'` | (hs, h2): `finrank K (J30 alg) = 8`; `∀ j ∈ J30 alg, Theta alg j = cVec 1 * j 1 + cVec 2 * j 2`; `InjOn (Theta alg) (J30 alg)`; `Disjoint ((J30 alg).map (Theta alg)) (Kprime alg)`; `finrank ((J30 alg).map (Theta alg)) = 8` | K-25 | G-03, G-04 |
| G-08 | `omega_mul_J` | (hs): `∀ i k, ∀ j ∈ Jspace alg, (aVec i * bVec k - aVec k * bVec i) * j ∈ Kpp alg` (mit `aVec 0 = 1` nach hs) | K-26 | G-02, G-04 |
| G-09 | `closing_lemma` | (hs, h2), `IsW alg w`, `finrank (Kpp alg) = 21`, `KS alg w` ⟹ `IsCompl`-Zerlegung `Kpp alg = Kprime alg ⊔ (J30 alg).map (Theta alg)` mit `Disjoint`; `IsAModule alg (Kpp alg)`; `∀ j ∈ J30 alg, ∀ i, j i ∈ wP alg w 2` | K-27 | G-03, G-05, G-07, G-08 |
| G-10 | `shape_e3` | (hs, h2), `IsW alg w`, `finrank (wP alg w 2) = 6`, `u ∈ Jspace`, `Jspace alg = wP alg w 2 ⊔ K ∙ u` ⟹ (∀ F G, `F.totalDegree ≤ 3 → G.totalDegree ≤ 1 → w * ev F + u * ev G = 0 → F = 0 ∧ G = 0`) `∧ finrank (Kpp alg) = 21`; dazu `∃ u ∈ Jspace, Jspace alg = wP alg w 2 ⊔ K ∙ u` | K-28 | G-03, G-05, G-06 |
| G-11 | `satzR_e3` | (hs, h2), `IsW alg w`, `finrank (wP alg w 2) = 6` ⟹ `KS alg w ∧ finrank (Kpp alg) = 21` | K-29 | G-10, G-14 |
| G-12 | `shape_e2` | (hs, h2), `IsW alg w`, `finrank (wP alg w 2) = 5` ⟹ `∃ g₀, g₀.totalDegree = 2 ∧ (∀ g, g.totalDegree ≤ 2 → (w * ev g = 0 ↔ ∃ c, g = c • g₀)) ∧ (∀ t, w t ≠ 0 → eval (aPoint alg t) g₀ = 0) ∧ ∀ u₁ u₂ ∈ Jspace, Jspace alg = wP alg w 2 ⊔ K ∙ u₁ ⊔ K ∙ u₂ → (∀ F G₁ G₂, deg F ≤ 3 → deg Gᵢ ≤ 1 → w * ev F + u₁ * ev G₁ + u₂ * ev G₂ = 0 → G₁ = 0 ∧ G₂ = 0 ∧ ∃ λ, deg λ ≤ 1 ∧ F = g₀ * λ)`; `finrank (Kpp alg) = 21`; `Kpp alg ⊓ (Kprime alg).map (mulLeft (bVec 0)) = ⊥`; dazu die Existenz von `u₁, u₂` | K-30 (a), (c), (d) | G-03, G-05, G-06 |
| G-13 | `satzR_e2` | wie G-11 mit `finrank (wP alg w 2) = 5` | K-31 | G-12, G-14 |
| G-14 | `koszul_deg2` | Für jeden Körper `K` und `φ : Fin 3 → MvPolynomial (Fin 2) K` mit `(φ i).totalDegree ≤ 2` und `φ 0 + X 0 * φ 1 + X 1 * φ 2 = 0`: `∃ ψ : Fin 3 → Fin 3 → MvPolynomial (Fin 2) K, (∀ i k, (ψ i k).totalDegree ≤ 1) ∧ (∀ i, ψ i i = 0) ∧ (∀ i k, ψ k i = -ψ i k) ∧ ∀ i, φ i = ∑ k, ψ i k * Xa k` | K-3 (entformt) | – |
| G-15 | `interpolation` | Für jeden Körper, `r`, Punkte `ξ : Fin r → Fin 2 → K` und `c : Fin r → K` mit `∀ t t', ξ t = ξ t' → c t = c t'`: `∃ P : MvPolynomial (Fin 2) K, ∀ t, eval (ξ t) P = c t` (enthält χ_ξ mit `c = Indikator der Faser`) | K-2 | – |
| G-16 | `fiber_decomposition` | Für `M : Submodule K (Fin r → K)` mit `IsAModule`-Eigenschaft bezüglich `a₁ a₂ : Fin r → K`, Faserindikatoren `chi`: (i) `∀ v ∈ M, chi ξ * v ∈ M` und `∀ P, ev a₁ a₂ P * v ∈ M`; (ii) `M = ⨆ ξ, M ⊓ K^{T_ξ}` (direkt); (iii) für eine Vereinigung X von Fasern: `finrank (M.map (onSet X)) = ∑ ξ ∈ Fasern in X, finrank (M ⊓ K^{T_ξ})` und `M ⊓ K^X = ⨆_{T_ξ ⊆ X} (M ⊓ K^{T_ξ})`; (iv) `(span von {ev P * v}).map (mulLeft (chi ξ)) = K ∙ (chi ξ * v)` | K-6 | G-15 |
| G-18 | `satzG_G0_G3` | (hs, h2, `FiberProp alg`), `IsW alg w`: (G0) `∀ t t', aPoint t = aPoint t' → (t ∈ Yset ↔ t' ∈ Yset)` und `∀ t t' ∈ Om, aPoint t = aPoint t' → alg.alpha t = alg.alpha t'`; (G1) `∀ t ∈ Yset, cVec 1 t = 0 ∧ cVec 2 t = 0` und `∀ z ∈ Om, cVec 1 z ≠ 0 ∨ cVec 2 z ≠ 0`; (G2) `(Yset alg).card = 26 ∧ (Om alg).card = 8 ∧ ∀ ξ, Faser ⊆ Yset → card (Faser ξ) = 2 * finrank ((Kpp alg).map (mulLeft (chi ξ)))`; (G3) `Disjoint (Kprime alg) K^Ω ∧ Kpp alg = Kprime alg ⊔ K^Ω ∧ (J30 alg).map (Theta alg) = K^Ω` | K-35 (G0) bis (G3) | G-02, G-06, G-07, G-16, G-17 |
| G-19 | `satzG_G4` | (hs, h2, `FiberProp alg`), `IsW alg w`: `∀ z ∈ Om alg, (∀ t, aPoint alg t = aPoint alg z → t = z) ∧ w z ≠ 0` | K-35 (G4) | G-07, G-15, G-16, G-17, G-18 |
| G-20 | `operators` | (hs, h2, `FiberProp alg`), `IsW alg w`: mit `KY := (Kpp alg).map (onSet (Yset alg))`: `finrank KY = 13`, `IsAModule alg KY`, und `∃ τ ν : KY →ₗ[K] KY`, beide vertauschen mit `mulLeft (aVec 1)`, `mulLeft (aVec 2)` auf `KY`, mit `∀ m : KY, bVec 0 * bVec 0 * m = bVec 0 * τ m - ν m` (auf Y) und für alle y: `onSet Y (kappa alg y) = -τ ⟨onSet Y (jv alg y), _⟩` und `onSet Y (bVec 0 * piv alg y) = -ν ⟨onSet Y (jv alg y), _⟩` | K-36 | G-04, G-16, G-17, G-18 |
| G-21 | `local_contradiction` | (hs, h2, `FiberProp alg`), `IsW alg w`: `∀ z ∈ Om alg, w z = 0` | K-37 | G-03, G-04, G-05, G-17, G-18, G-20 |

**Rahmen**

| Nr. | Name | Aussage (Lean-nah) | Glieder | hängt ab von |
|---|---|---|---|---|
| G-23 | `scale_props` | Für `alg : BilinearAlgorithm K 3 2 m r` mit `h1 : SN1 alg`: `Scaled (scaleAlg alg h1)`; `SN2 alg → SN2 (scaleAlg alg h1)`; `∀ t, (coeffMat ((scaleAlg alg h1).alpha t)).rank = (coeffMat (alg.alpha t)).rank` | K-12 (Rahmenteil) | – |
| G-24 | `pair_forms` | `[Infinite K]`, `α α' : Matrix (Fin 3) (Fin 2) K →ₗ[K] K`, `α ≠ 0`, `α' ≠ 0`, `¬ ∃ c ≠ 0, α' = c • α`, `¬ ((coeffMat α).rank = 1 ∧ (coeffMat α').rank = 1 ∧ range (coeffMat α).mulVecLin = range (coeffMat α').mulVecLin)` ⟹ `∃ g : (Var → K) → K, IsNonzeroPolyFun g ∧ ∀ x, g x ≠ 0 → LinearIndependent K ![coeffMat α *ᵥ rowT x, coeffMat α' *ᵥ rowT x]` | K-32 | K-1 (`IsPolyFun`) |
| G-25 | `lemmaA_with_factor` | `[Infinite K]`, `alg : BilinearAlgorithm K 3 2 m r`, `∀ t, alg.alpha t ≠ 0`, `g : (Var → K) → K`, `IsNonzeroPolyFun g` ⟹ `∃ x hS hT, g x ≠ 0 ∧ YangN3Teil2.StronglyNormalized (changeBasis alg (matS x) (matT x) hS hT)` | K-11, K-1 | `lemmaA` (Beweis), `exists_suppPoly`, `alpha_isNonzeroPolyFun`, `detS/detT_isNonzeroPolyFun`, `IsNonzeroPolyFun.mul/prod` |
| G-26 | `apoint_change` | `alg` ohne Nullform, `x` mit `hS hT`, `alg' := changeBasis alg (matS x) (matT x) hS hT` mit `h1 : SN1 alg'`, `â := scaleAlg alg' h1`: (v) `aPoint â t = aPoint â t' ↔ ¬ LinearIndependent K ![coeffMat (alg.alpha t) *ᵥ rowT x, coeffMat (alg.alpha t') *ᵥ rowT x]`; (iv) `(∃ c ≠ 0, alg.alpha t' = c • alg.alpha t) → â.alpha t' = â.alpha t`; (Rang) `(coeffMat (alg'.alpha t)).rank = (coeffMat (alg.alpha t)).rank` | K-33 (iv), (v), K-10 (Rang) | G-23, `changeBasis_alpha_apply`, `mul_unitMatrix_mul` |
| G-27 | `no_zero_forms` | `[Infinite K]`, `alg : BilinearAlgorithm K 3 2 7 34` ⟹ `∀ t, alg.alpha t ≠ 0` | K-18 (c), K-9 | `removeZeroAlpha`, `removeZeroAlpha_length_le`, `YangN3.yang_n3_infinite` |

### 3.4 Zusammensetzungen, die das Gerüst ohne `sorry` beweist (7)

| Nr. | Name | Aussage (Lean-nah) | Glieder | folgt aus |
|---|---|---|---|---|
| G-17 | `satzG_GM` | (hs, h2), `IsW alg w` ⟹ `finrank (Kpp alg) = 21 ∧ IsAModule alg (Kpp alg) ∧ Kpp = Kprime ⊔ Θ(J30) (disjunkt) ∧ (∀ j ∈ J30, ∀ i, j i ∈ wP alg w 2) ∧ Kpp alg ⊔ (Kprime alg).map (mulLeft (bVec 0)) = ⊤` | K-35 (GM) (Schritt 0) | G-05 (e ∈ {2, 3}), G-11, G-13, G-09, G-06 |
| G-22 | `kern` | `(alg : BilinearAlgorithm K 3 2 7 34) → Scaled alg → SN2 alg → FiberProp alg → False`, für jeden Körper `K` | Kern | G-05 (∃ w), G-18 ((Om alg).card = 8, also ∃ z), G-19, G-21 |
| G-28 | `frame` | `[Infinite K]`, `alg : BilinearAlgorithm K 3 2 7 34` ⟹ `∃ alg' : BilinearAlgorithm K 3 2 7 34, Scaled alg' ∧ SN2 alg' ∧ FiberProp alg'` | Rahmen | G-27, G-24 (für jedes Paar ohne (I), (II), mit `choose`), `IsNonzeroPolyFun.prod`, G-25, G-23, G-26 |
| G-29 | `no_algorithm_34` | `[Infinite K]` ⟹ `IsEmpty (BilinearAlgorithm K 3 2 7 34)` | K-41′ (Teil) | G-28, G-22 |
| G-30 | `lower_bound_35` | `(K : Type u) [Field K] : 35 ≤ YangBounds.tensorRank K 3 2 7` | K-41′, K-8, K-18 (b) | `le_tensorRank_of_infinite`, `YangN3.yang_n3_infinite` (`170 ≤ 5 r`, also `34 ≤ r`), G-29 (`r ≠ 34`) |
| G-31 | `rank_eq_35` | `(K : Type u) [Field K] : YangBounds.tensorRank K 3 2 7 = 35` | Endsatz | G-30, obere Schranke aus S6-03 (Abschnitt 6) |
| G-32 | Lösung der Aussagen-Datei | der Satz aus `MatMulRank/Challenge327.lean` (S6-02), z. B. `MatMulRank.rank_three_two_seven_eq_35 (K : Type u) [Field K] : tensorRank K 3 2 7 = 35`, in einer eigenen Datei `MatMulRank/Solution327.lean` | Endsatz | G-31, `MatMulRank.tensorRank_eq_yangBounds` (`MatMulRank/Solution.lean`) |

Fällt die obere Schranke weg, entfällt G-31, und G-32 beweist `35 ≤ tensorRank K 3 2 7` aus G-30.

### 3.5 Dateien des Gerüsts

| Datei unter `lean/YangBounds/` | Inhalt |
|---|---|
| `K327Defs.lean` | 3.2 |
| `K327Restfall.lean` | G-01 |
| `K327Basics.lean` | G-02 |
| `K327Spaces.lean` | G-03 |
| `K327Brent.lean` | G-04 |
| `K327VectorW.lean` | G-05 |
| `K327Decomp.lean` | G-06, G-07, G-08 |
| `K327Closing.lean` | G-09 |
| `K327CaseE3Shape.lean` | G-10 |
| `K327CaseE3SatzR.lean` | G-11 |
| `K327CaseE2Shape.lean` | G-12 |
| `K327CaseE2SatzR.lean` | G-13 |
| `K327Koszul.lean` | G-14 |
| `K327Fibers.lean` | G-15, G-16 |
| `K327SatzGM.lean` | G-17 |
| `K327SatzG.lean` | G-18 |
| `K327SatzG4.lean` | G-19 |
| `K327Operators.lean` | G-20 |
| `K327Local.lean` | G-21 |
| `K327Kern.lean` | G-22 |
| `K327Scale.lean` | G-23 |
| `K327PairForms.lean` | G-24 |
| `K327LemmaA.lean` | G-25 |
| `K327APoints.lean` | G-26 |
| `K327Frame.lean` | G-27, G-28 |
| `K327Endsatz.lean` | G-29, G-30, G-31 |
| `lean/MatMulRank/Solution327.lean` | G-32 |

`lakefile.toml` muss nicht geändert werden: Die Bibliotheken `YangBounds` und `MatMulRank` nehmen alle Module ihrer Namensräume auf (`globs = ["YangBounds.+"]`, `["MatMulRank.+"]`). Der Axiom-Bericht (`lean/Axioms.lean`) bekommt Zeilen für G-01 bis G-32, damit die Fortschrittsregel („kein `sorryAx` für die Aussage“) je Aussage ablesbar ist.

### 3.6 Wie der Endsatz folgt

1. **Kern (G-22).** Gegeben `alg` mit (SC), (SN2), (FE) über einem Körper K. G-05 gibt w mit `IsW alg w`. G-18 (G2) gibt `(Om alg).card = 8`, also ein z ∈ Ω. G-19 gibt w z ≠ 0, G-21 gibt w z = 0. Widerspruch.
2. **Rahmen (G-28).** Gegeben `alg` der Länge 34 über einem unendlichen K. G-27: kein α_t ist null. Für jedes ungeordnete Paar t ≠ t′, für das weder α_{t′} = c·α_t (c ≠ 0) noch „beide Rang 1 mit gleichem Spaltenraum“ gilt, gibt G-24 eine Polynomfunktion g_{tt′}. Das Produkt g aller g_{tt′} ist nach `IsNonzeroPolyFun.prod` nicht überall null. G-25 gibt x mit g x ≠ 0 und (SN1), (SN2) für alg′ := changeBasis alg (matS x) (matT x). Sei â := scaleAlg alg′. G-23 gibt (SC) und (SN2) für â. (FE) für â: Haben t ≠ t′ denselben a-Punkt, dann sind nach G-26 (v) die Vektoren α_t·pᵀ, α_{t′}·pᵀ (p = rowT x) abhängig, also g_{tt′}(x) = 0, wenn das Paar weder (I) noch (II) erfüllt; wegen g x ≠ 0 erfüllt es (I) oder (II). Bei (I) ist â.alpha t′ = â.alpha t (G-26 (iv)), bei (II) haben beide Rang 1 (G-26 Rang, G-23 Rang).
3. **G-29.** Über einem unendlichen K gäbe ein Verfahren der Länge 34 nach G-28 eines wie im Kern, G-22 schließt es aus.
4. **G-30.** `le_tensorRank_of_infinite` verlangt: Über jedem unendlichen L (im selben Universum) hat jedes Verfahren der Länge r für ⟨3,2,7⟩ r ≥ 35. `yang_n3_infinite` gibt 170 ≤ 5r, also r ≥ 34; r = 34 schließt G-29 aus.
5. **G-31.** `le_antisymm` aus der oberen Schranke (S6-03) und G-30.
6. **G-32.** `rw [MatMulRank.tensorRank_eq_yangBounds]` und G-31.

Damit ist der Endsatz im Gerüst ohne eigenes `sorry` aus G-01 bis G-27 zusammengesetzt (mit G-17, G-22, G-28 bis G-31 als bewiesenen Zwischenschritten).

---

## 4. Prüfung der Gliederung in Kern und Rahmen

**Ergebnis:** Die empfohlene Gliederung trägt. Ich weiche an sechs Stellen ab.

1. **K-7, K-13 bis K-17 fehlen in der Empfehlung.** Sie stehen weder im Kern noch im Rahmen, werden aber von K-19 (Kern) und K-18 (Rahmen) gebraucht. Sie gehören in beide, weil sie für jedes Verfahren mit (SN1), (SN2) über jedem Körper gelten. In Lean sind sie vorhanden (`YangN3Teil3.lean`) und werden nur wiederverwendet; im Gerüst erscheinen sie nicht als neue Aussagen.
2. **K-12 ist geteilt.** Die Konstruktion der Normalform (Skalierung von V^{(S,T)}) gehört in den Rahmen (G-23). Die Eigenschaften eines skalierten Verfahrens (D(e_00) = I, f_0 = ℬ, f_i = a_i·f_0, (SN1)) braucht der Kern (K-21, K-22, K-23, K-30, K-37); sie stehen in G-02.
3. **K-11 braucht einen Zusatzfaktor.** Der Lean-Satz `lemmaA` gibt nur ein (S, T) mit (SN1), (SN2). Für 𝒢* ∩ 𝒢_gen muss dasselbe (S, T) auch die Minoren aus K-32 nicht verschwinden lassen. G-25 ist `lemmaA` mit einem beliebigen weiteren Faktor; der Beweis von `lemmaA` multipliziert schon Polynomfunktionen und überträgt sich mit einem Faktor mehr.
4. **K-3 in entformter Fassung** (G-14), siehe 1.2. Inhaltlich gleich; in Lean entfällt der Umweg über Formen in drei Variablen.
5. **(FE) statt 𝒢_gen im Kern, Paare ungeordnet.** Der Kern setzt (FE) für α̂ voraus (wie die Empfehlung: „ihre Formen α_t gleich oder beide Rang 1“). Bedingung (II) von K-32 verlangt zusätzlich denselben Spaltenraum, (FE) nur Rang 1; der Kern braucht nur Rang 1 (Beweis von (G0)). Die Minoren werden für ungeordnete Paare gewählt, damit die Wahl in G-28 einmal geschieht (Sammelliste K-34, K-35).
6. **Existenz des Punktes ohne Zariski-Topologie und ohne K-1 (c).** Der Rahmen braucht nur: Ein Produkt endlich vieler nicht überall verschwindender Polynomfunktionen über einem unendlichen Körper verschwindet nicht überall (`IsNonzeroPolyFun.prod`). „Zariski-offen“ kommt im Gerüst nicht vor. Als unendlicher Körper dient wie in Stufe 1 `RatFunc F` (`exists_infinite_extension`), nicht der algebraische Abschluss; die Kette benutzt von F̄ nur die Unendlichkeit, außer in K-20 (b), das nicht zum kurzen Weg gehört.

**Prüfung der Angabe „Der Kern braucht weder einen unendlichen Körper noch die Zariski-Topologie“.** Bestätigt nach meiner Lesung. Im Einzelnen:

- K-1, K-4, K-5, K-11, K-32, K-34, K-39 sind die einzigen Glieder, die einen unendlichen Körper benutzen (Kette Zeile 750 und Voraussetzungszeilen). Keines gehört zum Kern. K-20 (b) braucht algebraische Abgeschlossenheit und gehört nicht zum kurzen Weg.
- K-19 bis K-31 schließen nur über Dimensionen von Unterräumen von K^34 und über formale Polynome. Wo eine Auswertung P_d → K^34 injektiv ist (K-28 (a), (c), K-30 (c)), wird das aus dim K′ = 13 und dim K″ ≥ 21 gefolgert, nicht aus der Zahl der Punkte. Über einem endlichen Körper kann die Lage deshalb nur leer sein, nicht falsch beschrieben.
- K-3 gilt in jeder Charakteristik (Faktorialität von K[X_0, X_1, X_2], Dimensionen). K-2 braucht nur, dass Π endlich ist und die Punkte verschieden sind; es gibt kein Polynom, das an unendlich vielen Stellen gebraucht wird. K-6 ist lineare Algebra.
- K-35 (G0) folgt in Lage (L) aus (FE), nicht aus 𝒢_gen. K-36 und K-37 brauchen nur (G0) bis (G3), (GM), K-22, K-23 (c) und eine Wahl (ε_1, ε_2) mit ε_1c_1(z) + ε_2c_2(z) = 1, die es über jedem Körper gibt.
- Nur eine Stelle ist zu beachten: K-35 (G0) und (G1) benutzen „α̂_t hat Rang 1 oder 2“. Das folgt in Lage (L) aus (SC) (α̂_t(e_00) = 1, also α̂_t ≠ 0), nicht aus K-18 (c).

Die Zariski-Topologie kommt im Kern nicht vor; in der Kette nur in K-1 (c), K-34 und der Definition von 𝒢 (1.3), die alle außerhalb des Kerns liegen.

---

## 5. Die Aussagen-Datei (Muster `lean/MatMulRank/Challenge.lean`)

Die Datei `lean/MatMulRank/Challenge327.lean` schreibt S6-02 in derselben Runde. Der Bauplan hängt nicht von ihr ab. Das Gerüst braucht von ihr:

1. **Den Namen des Satzes** und seine Aussage `tensorRank K 3 2 7 = 35` für `(K : Type u) [Field K]`, mit `MatMulRank.tensorRank` aus dem Block der gemeinsamen Definitionen. G-32 beweist genau diesen Satz.
2. **Zeichengleichheit des Blocks** zwischen `BEGIN SHARED DEFINITIONS` und `END SHARED DEFINITIONS` mit `Challenge.lean` und dieselben vier Importe (`Mathlib.Algebra.Field.Defs`, `Mathlib.Algebra.Module.LinearMap.Defs`, `Mathlib.Data.Matrix.Mul`, `Mathlib.Order.Lattice.Nat`). Dann kann die Lösung `MatMulRank/Definitions.lean` unverändert importieren, und der Brückensatz `MatMulRank.tensorRank_eq_yangBounds` aus `MatMulRank/Solution.lean` gilt auch für 3×2×7. `Solution327.lean` importiert `MatMulRank.Solution` (oder `MatMulRank.Definitions` und wiederholt die Brücke), nicht `MatMulRank.Challenge327`.
3. **Kein anderer Inhalt**, der von `YangBounds` abhängt; die Aussagen-Datei baut nur auf Lean-Kern und Mathlib (Protokoll, Ziel; P-20).
4. Ein anderer Modulname als die Lösung (P-17). `comparator.json`, `formalization.yaml`, `Challenge.lean`, `Definitions.lean` und `Solution.lean` bleiben unverändert (Protokoll). Eine eigene Comparator-Konfiguration für 3×2×7 braucht das Gerüst nicht; über einen zweiten Eintrag bei Palomar entscheidet Justus nach der Stufe.

Der Aussagen-Abgleich des Endsatzes (ein Prüfer, ein Fremdmodell) findet statt, sobald die Aussagen-Datei steht (Protokoll, „Prüfung“). Er hängt nicht vom Gerüst ab.

## 6. Die obere Schranke 35 als Lean-Satz (Muster `lean/YangBounds/Upper3x2x6.lean`)

Die Datei `lean/YangBounds/Upper3x2x7.lean` schreibt S6-03 in derselben Runde aus `verfahren/3x2x7-r35-hk71.json` (geprüft als B-020). Das Gerüst braucht von ihr:

1. Einen Satz `YangBounds.Upper3x2x7.<Name> (K : Type u) [Field K] : YangBounds.tensorRank K 3 2 7 ≤ 35` über jedem Körper, mit `YangBounds.tensorRank` aus `Basic.lean` (wie `Upper3x2x6.hopcroft_kerr_three_two_six`). Den Namen legt S6-03 fest; G-31 benutzt ihn.
2. Keine Abhängigkeit von den Dateien der Kette, damit G-31 sie importieren kann, ohne einen Kreis zu bilden.
3. Nur die Standard-Axiome. Das Muster benutzt `decide +kernel` für die Tensoridentität über ℤ; `simp` über Matrixliteralen läuft in Zeitüberschreitungen (`versuche/V-S1-12-simp-matrixliterale.md`).

Kommt die obere Schranke nicht zustande, entfällt G-31, und der Endsatz lautet `35 ≤ tensorRank K 3 2 7` (Protokoll, Ziel).

---

## 7. Verteilung auf Aufträge

Grundsätze: höchstens 6 Aufträge je Runde, keine Abhängigkeit innerhalb einer Runde (Protokoll Abschnitt 6), jeder Auftrag ändert nur seine Datei aus 3.5 (und seinen Bericht), Reihenfolge nach Protokoll: zuerst K-35 bis K-37, dann der übrige Kern, zuletzt der Rahmen. Jeder Beweisauftrag darf alle Aussagen des Gerüsts benutzen, auch solange sie `sorry` zeigen. Eine Wortlautänderung an einer Aussage anderer Dateien ist in einem Beweisauftrag nicht erlaubt; braucht ein Beweis sie, meldet er sie (Lücke oder Änderungsbedarf) für die nächste Runde.

| Runde | Aufträge | Aussagen |
|---|---|---|
| 1 (läuft) | S6-01 Bauplan, S6-02 Aussagen-Datei, S6-03 obere Schranke | – |
| 2 | **ein** Gerüstauftrag: alle Dateien aus 3.5, Aussagen G-01 bis G-27 mit `sorry`, G-17, G-22, G-28 bis G-32 bewiesen, `scaleAlg` mit Beweis von `correct`, Zeilen im Axiom-Bericht, Bau grün in Actions auf `stufe6`. Daneben unabhängig möglich: der Aussagen-Abgleich des Endsatzes (sobald S6-02 gemergt ist) | Gerüst |
| 3 | K-35 bis K-37 und was sie zuerst brauchen: (1) G-18, (2) G-19, (3) G-20, (4) G-21, (5) G-15 und G-16, (6) G-02 | 6 Aufträge |
| 4 | übriger Kern I: (1) G-01, (2) G-03, (3) G-04, (4) G-05, (5) G-06 bis G-08, (6) G-09 | 6 Aufträge |
| 5 | übriger Kern II: (1) G-10, (2) G-11, (3) G-12, (4) G-13, (5) G-14 | 5 Aufträge |
| 6 | Rahmen: (1) G-23, (2) G-24, (3) G-25, (4) G-26, (5) G-27 | 5 Aufträge |
| 7 bis 12 | Reserve: gemeldete Lücken (Schließen oder Bestätigen in der Folgerunde), gescheiterte Beweise, Wortlautänderungen, Schlusslauf (Bau, Axiom-Bericht, Zweitlauf, Comparator) | – |

Anmerkungen:

- Runde 3 enthält mit G-02 und G-15, G-16 zwei Aufträge außerhalb von K-35 bis K-37. Sie sind Grundlagen, die K-35 bis K-37 unmittelbar benutzen; die Runde bleibt so bei sechs unabhängigen Aufträgen.
- Liest der Orchestrator „zuletzt der Rahmen“ nur als Vorrang, kann der Rahmen schon in Runde 5 auf den freien Platz. Nach der strengeren Lesung beginnt er erst, wenn kein Kernauftrag mehr offen ist; der Plan oben folgt der strengeren Lesung.
- Nach Runde 6 wären bei glattem Verlauf alle 25 Aussagen einmal bearbeitet; es bleiben 6 Runden Reserve.
- Größe nach Einschätzung (nicht gemessen): groß G-18, G-20, G-21, G-12, G-25, G-16; mittel G-01, G-03, G-04, G-05, G-09, G-10, G-11, G-13, G-14, G-19, G-24, G-26; klein G-02, G-06 bis G-08, G-15, G-23, G-27.

---

## 8. Lücken

**Keine.** Ich habe jeden Schritt der Glieder des kurzen Wegs (Abschnitt 1.1) gegen seine Voraussetzungen gelesen, besonders die Stellen, an denen der kurze Weg die Kette anders zusammensetzt als K-38 und K-41:

- K-35 und K-37 gelten nach Wortlaut und Beweis für jede Normalform zu (S, T) ∈ 𝒢* ∩ 𝒢_gen, bei e = 2 wie bei e = 3: K-35 Schritt 0 nimmt beide Fälle (K-28/K-29 und K-30/K-31); K-37 benutzt e nicht (Kette 12.16). K-30 (b) wird von K-31 und K-35 nicht benutzt, nur von K-40.
- K-35 (G2) gibt |Ω| = 8, also Ω ≠ ∅, ohne K-34 oder K-39.
- K-37, die vier Werte (Kette Zeilen 692 bis 696): 𝔪, 𝔱, 𝔫 werden nur auf Polynome aus P_2 angewandt (ℓ*, ℓ*², 1 und ℓ*·G mit G ∈ P_1), dafür genügt w·P_2 ⊆ J; die Vertauschung von τ, ν mit 𝒜 steht in K-36 (c).
- Die Existenz von (S, T) ∈ 𝒢* ∩ 𝒢_gen braucht, dass kein α_t null ist (K-18 (c)), damit K-11 und K-32 anwendbar sind; das gilt bei Länge 34.
- (FE) aus 𝒢_gen: Gleiche a-Punkte heißt p ∈ V(α_t, α_{t′}) (K-33 (v)); für Paare ohne (I), (II) verschwindet dann ein Minor, der nach Wahl von (S, T) nicht verschwindet. Bei (I) sind die skalierten Formen gleich (K-33 (iv)), bei (II) haben beide Rang 1, und der Rang ändert sich bei Basiswechsel und Skalierung nicht.

**Hinweise ohne Lückencharakter** (Schwierigkeiten mit Lean oder Formulierung, keine mathematischen Befunde):

1. Zwei Fassungen von W und a_i im Bestand (Abschnitt 2, Hinweis 1).
2. K-23 wählt w nur bis auf einen Faktor. Im Gerüst wird deshalb über alle w mit `IsW alg w` quantifiziert; G-19 und G-21 müssen dasselbe w benutzen, was G-22 sicherstellt.
3. Die Kette erklärt π nur auf J (über die Basis q_k). Im Gerüst ist π über die Koordinaten y ∈ K^7 erklärt; das setzt die Unabhängigkeit der q_k (G-03) erst im Beweis voraus, nicht in der Definition.
4. K-36 arbeitet mit K″|_Y als Unterraum von K^Y. Das Gerüst bettet K^Y in K^34 ein (Vektoren, die außerhalb Y null sind, `onSet`), damit keine Untertypen von `Fin 34` nötig sind.

Wird beim Bau oder in einem Beweis doch ein Schritt gefunden, der nicht folgt, gilt die Regel des Protokolls: Meldung mit Begründung in einer Datei, Schließen oder Bestätigen in der nächsten Runde.
