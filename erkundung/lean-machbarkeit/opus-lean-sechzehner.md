Außerhalb der Stufen, ungeprüft, kein Status.

# Was spart ein einheitlicher Satz „Ersparnis eins erzwingt m ≥ 16“ in Lean?

- **Auftrag:** `erkundung/lean-machbarkeit/auftrag-opus-lean-sechzehner.md` (opus-lean-sechzehner).
- **Autor:** Claude Code (Opus), eine Sitzung, keine Subagenten, keine Fremdmodelle.
- **Lesestand:** `main` bei `9c1283566fc9221060b99831dcf5118061485c2a` (Merge von #2079).
- **Gegenstand:** die noch fehlenden Lean-Sätze R₂(⟨3,2,m⟩) ≥ 5m für m = 12, 13, 14, 15, also die Werte 60, 65, 70 und 75. Verglichen wird, was ein Satz „k = 1 über F₂ ⇒ m ≥ 16“ daran ändert. Der Satz selbst liegt nicht vor (Fables zweiter Anlauf `fable-sechzehner-eins` läuft). Die Schätzung nimmt an, dass es ihn als Prosa gibt, und fragt nur nach dem Lean-Teil.
- **Kennzeichnung:**
  - **[H] hergeleitet:** eigener Schluss in diesem Text. Dazu zähle ich Zählungen am Repo mit `wc` und `grep`.
  - **[Ü] übernommen:** aus der genannten Fundstelle, hier nicht nachgeprüft.
  - **[G] geschätzt:** ohne Beleg im engeren Sinn. **Alle Sitzungszahlen sind [G]**, auch wo das nicht eigens dasteht.
  - Eine Kennzeichnung am Anfang eines Absatzes oder einer Tafel gilt für den ganzen Absatz oder die ganze Tafel, bis eine andere kommt.
- **Einheit:** eine Formalisierungssitzung wie in den beiden Plänen, etwa 500 bis 900 neue Lean-Zeilen [Ü `opus-machbarkeit-f2-eintrag.md` §1.0].
- Ich beweise nichts. Es entsteht kein Lean-Code.

## Tafel der Szenarien

Verbleibende Lean-Sitzungen für 60, 65, 70 und 75 zusammen, ab dem heutigen Stand. L-A bis L-E sind schon geliefert, also Induktionsrahmen, Schutzmodul Fano, Defektarithmetik, A₁₂ und SK [Ü `stand.yml`, Einträge `f2-lean-induktion` bis `f2-lean-fano-schutz`]. Die Sitzungszahlen sind [G]. Die Zerlegung steht in §2 und §3.

| Szenario | straffe Seite | Klasse θ ≥ 1 | Hülle und Zusammenbau | **Summe** | nicht geschätzt |
|---|---:|---:|---:|---:|---|
| **(a)** bisheriger Plan, Profil für Profil | 26–49 | 96–193 | 6–8 | **≈ 130–250** | 14.3 θ ≥ 1: H3a (Teil), H4, H5, H6; 15.3 θ ≥ 1 ganz (keine Prosa); offene Zeilen von 15.9/15.10; H7 von 14.3 ungeklärt |
| **(b)** voller einheitlicher Satz | 21–39 | 16–46 | 3–6 | **≈ 40–90** | die Prosa des einheitlichen θ-Teils fehlt ganz; die Zahl gilt unter Annahme U (§3.1) |
| **(c)** einheitlich nur θ ≥ 1, straffe Seite fallweise | 26–49 | 16–46 | 4–8 | **≈ 45–105** | wie (b) |

**Ersparnis [H aus der Tafel].** Ich ziehe untere von unterer und obere von oberer Grenze ab.
- (a) → (b): etwa **90–160 Sitzungen**.
- (a) → (c): etwa **80–150 Sitzungen**.
- (c) behält also über 90 % der Ersparnis von (b).
- In (a) stehen offene Teile, die ich nicht geschätzt habe. Mit ihnen fiele die Ersparnis noch größer aus.

**Kurzantwort.**
1. **Die Ersparnis liegt fast ganz in der Klasse θ ≥ 1** [H, §2–§3]. Die straffe Seite ist schon heute so gut wie einheitlich. Satz G läuft für alle m ≤ 15 über *eine* Typenliste und *eine* Paarsuche, mit höchstens 16 verschmolzenen Stellen [Ü `opus-sechzehner-keimpaare.md` Nr. 3, 5]. Fallweise bleiben dort nur die Lemma-B-Suchen für m = 13, 14, 15 und Dots vier Profile bei m = 15. Ein einheitlicher Satz spart dort 5–10 Sitzungen [G].
2. **In der Klasse θ ≥ 1 ersetzt er acht Fallanalysen**, nämlich C₁₂, 13.3, 14.3, 14.7, 14.8, 15.3, 15.9 und 15.10 [H, aus Theta-Karte T3 und Plan zwei §0]. Die Fallanalysen kosten zusammen 96–193 Sitzungen plus die offenen Teile [G]. Ein einheitlicher Beweis kostet 16–46, wenn er die Gestalt aus Annahme U hat [G].
3. **(c) reicht** [H]. Die straffe Seite fallweise zu lassen kostet 6–12 Sitzungen mehr als (b). Sie ist vollständig vermessen, und für jeden ihrer Bausteine ist der Weg nach Lean benannt (§2.1). Eine Rangfolge, wo Prosaarbeit am meisten bewegt, gibt Punkt 4.
4. **Größter Hebel** [H, §4]: **(V-h) vollständig.** Gemeint ist die vorhandene Reduktion R1–R6 samt den drei offenen Lücken λ = 0, τ = 0 und e_tot ≤ 2l + σ₃ [Ü `opus-vh-ersparnis-eins.md`].
   - Brutto entfallen C₁₂ mit seinen Hilfspaketen, 14.7, 14.8, 15.9 und 15.10. Das sind 57–103 Sitzungen plus die offenen Zeilen von 15.9/15.10.
   - Netto bleiben 45–85 Sitzungen, denn R1–R6, die Lücken und T1/T2 kosten 9–19 Sitzungen Lean.
   - An zweiter Stelle steht ein einheitlicher Satz für die x.3-Profile (13.3, 14.3, 15.3 mit θ ≥ 1): netto 30–70. Er macht außerdem 70 und 75 erst planbar.
5. **Planbarkeit** [H]. Im Szenario (a) ist 75 heute nicht planbar: Zu 15.3 mit θ ≥ 1 gibt es keine Prosa, und die Zahl 15–36 ist reine Analogie zu 13.3. Auch 70 ist nur zum Teil planbar, weil 14.3 noch offene Zweige hat. Ein einheitlicher Satz beseitigt diese Lücke. Das wiegt nach meiner Einschätzung schwerer als die Sitzungszahl [G].
6. **Der Lean-Rahmen steht schon** [Ü `paket-f2-induktion/bericht.md`]. Der einheitliche Satz hätte in Lean die Gestalt `∀ m, 12 ≤ m → m ≤ 15 → Step m`. `no_saving_upto_from_twelve (M := 15)` gibt daraus 60, 65, 70 und 75 in einer Zeile. Der Zusammenbau kostet dann 1–2 Sitzungen statt vier Endpakete [H aus den Signaturen dort].

---

## 1. Gliederung des einheitlichen Satzes in Bausteine

### 1.1 Gestalt des Satzes

**[H]** Voraussetzung ist ein binäres Verfahren der Länge 5m − 1 bei m ≤ 15 unter (IH_m). Das ist `Step m` aus `paket-f2-induktion` (`IH m → BilinearAlgorithm (ZMod 2) 3 2 m (5 * m - 1) → False`). Der Beweis teilt sich so:

```
S4 (g = 0, aus SK und m − 8k = h* + 2g + 3(d+e))
 ├─ θ = 0 ── S3 (Basistausch) ⇒ straffe Basis derselben Länge
 │    ├─ punktdirekt (e_tot = 0) ── Aussage C, E, Typenliste, Paare, Bilanz D ⇒ Satz G bis 15
 │    └─ Defekt (e_tot ≥ 1) ── P1, P2, P3 ⇒ sieben Profile (13, 14, 15×5)
 │            ├─ b = 1, drei Profile ── P4, Lemma B, Suche B(13), B(14), B(15)
 │            └─ b ∈ {1,2}, vier Profile bei 15 ── Dots Zweirelationen- und Einrelationentest
 └─ θ ≥ 1 ── (heute fallweise) C₁₂; 13.3; 14.3, {14.7, 14.8}; 15.3, {15.9, 15.10}
              (einheitlich, Annahme U) T1/T2, V-h-Reduktion mit λ = τ = 0 und Defektbedingung
                                       für h* ≤ 1; Sätze A/B und Direktheit für die x.3-Profile
```

Die Verzweigungen sind [Ü] aus diesen Berichten:
- `opus-sechzehner-schlupf.md` S1–S4 und P1–P5;
- `opus-sechzehner-keimpaare.md` Nr. 1–5;
- `opus-sechzehner-defekt.md` Nr. 1–4 und `chatgpt-sechzehner-defekt-m15.md`, Tafel;
- `opus-sechzehner-theta-karte.md` T1–T3.

E₁₁ liegt ebenfalls in θ ≥ 1 [Ü Plan zwei §0]. In Lean ist E₁₁ schon erledigt, über `eleven_rank`. Für den einheitlichen Satz braucht man ab m = 12 nur die Breiten 12 bis 15.

### 1.2 Art der Bausteine

Abkürzungen der Spalte „Art“ [H]:
- **E**: endliche Rechnung, also `decide +kernel` in Stücken oder ein Zertifikat mit Prüfer in Lean;
- **L**: lineare Algebra über F₂ oder über einer Erweiterung F₂(φ) für die generische Farbe;
- **A**: allgemein in m, ohne Fallunterscheidung nach m;
- **m**: an einzelne Breiten gebunden.

Die Spalte „Bestand“ nennt Pakete unter `erkundung/char2-allgemein/lean/`, deren Sätze nach Namen und Kopf passen. Gelesen habe ich nur Satzköpfe und Berichte, gebaut habe ich nichts. Ob ein Satz wirklich trägt, ist deshalb [G].

**Straffe Seite.**

| Nr. | Baustein | Fundstelle | Art | Bestand in Lean | Sitzungen |
|---|---|---|---|---|---:|
| S-a | S1, S2: Schlupfidentitäten, \|Ω\| = m + k + θ + σ₃, σ₁ ≥ θ + σ₃ bei g = 0 | Schlupf §2 | L, A | `RBCount` (6m ≤ \|Ω\| + r ≤ 6m + 4g + 4d, `tensorRank_attained`), `paket-lemma-f` (s = 0) | 1–2 |
| S-b | S3: Basistausch, θ = g = 0 ⇒ straffe Basis (Plan zwei: J8) | Schlupf §3 | L, A | – | 2–3 |
| S-c | S4: k = 1, m ≤ 15 ⇒ g = 0 | Schlupf §4 | Arithmetik, A | `sk_bound` (`paket-sk`, jede Breite), Profillisten `binary_rest_profile_omega` und `restProfilesSK` (`paket-f2-rest`, `paket-rahmenbruecke`, `paket-sk`), k ≤ 1 aus `paket-kopplungspreis` | 0–1 |
| G-1 | Aussage C, Zählteil: b ≥ 2k + 2l − e_tot | Fable §3.2 | L, A | `K7Rel.two_le_finrank_ker_psi` nur bei m = 10; straffe Daten und Normalensyzygien in `paket-m19` | 1–2 |
| G-2 | Aussage E: Verschmelzung, (G), (L), (S) für ganze Relationen, Siebener fällt über R(m − 6), \|T\*\| ≥ γ − 1 (Plan zwei: J3) | Fable §5 | L, A; Rang R(m − 6) aus `IH` | `lemmaS`, `s1_of_tight` (`K5Restrict`), `six_le_lines` (`K7Lines`), `A10Dict`, `FanoGuard` (Definitionen, Brücke `typeOf`) | 2–3 |
| G-3 | Typenliste: 823 Typen, 762 321 Rahmenmengen, bis 14 Rahmen | Keimpaare Nr. 1 | E, frei von m | `FanoGuard`: Kodierung, `condG`, `condL`, `gamma`, Invarianz unter GL₃(F₂) × S₃, `searchGo`, gemessene Stückregel 3·10⁵ Knoten je Satz | 3–6 |
| G-4 | Paare und Lagen mit M ≤ 16: zwölf Typentripel, 351 Zertifikate bei Gruppenrang 17, Gegenmutante ohne \|F\| ≥ γ − 1 | Keimpaare Nr. 3, 4, 6 | E (Zertifikate über F₂), frei von m | Zertifikatskern `detF`, `indepCert`, `indep_of_sig` (`E11EndtestDrei`, Plan zwei I5) | 2–4 |
| G-5 | Bilanz D, Griesmer (b = 2, l = 0), Schluss | Fable §4, §6; Keimpaare Nr. 5 | L, Arithmetik, A | Griesmer-Weg schon für m = 12 in `paket-a12` (`twelve_not_A12`) | 1–2 |
| D-1 | P1: 417 199 Teilräume von F₂⁸, davon 1 512 zulässig | Schlupf §5 | E, frei von m | – | 1–2 |
| D-2 | P2, P3: e_tot ≤ 1, Astras Zählung, Monotonie, Singleton, lokale Kerne ⇒ Profilregister | Schlupf §5–§6 | L, A; Register m-weise | Arithmetik und Register für m = 11 bis 15 stehen in `F2DefectArith` (`paket-f2-arith`); die semantische Brücke fehlt | 2–3 |
| D-3 | P4 und Lemma B: Raum B der Dimension 4, (B1)–(B4) (Plan zwei: J6) | Schlupf §7, Defekt §4–§5 | L, A | – | 2–3 |
| D-4 | Lemma-B-Suchen: B(13) 2,4·10⁶, B(14) 2,7·10⁷, B(15) 2,0·10⁸ T-Belegungen | Defekt Nr. 1–3 | E, m | `FanoGuard`-Kodierung D | fallweise 5–11; einheitlich, mit Handbeweis „(B2) verhindert sechs Defektpunkte“, 2–4 |
| D-5 | Dots vier Profile bei m = 15 mit b ∈ {1, 2} | `chatgpt-sechzehner-defekt-m15.md` | E, m = 15 | G-4 (Zweirelationentest) | fallweise 3–6; einheitlich 2–4 |

Herkunft der Angaben zur straffen Seite:
- Die Größen der Suchen in G-3, G-4, D-1 und D-4 sind [Ü] aus den Fundstellen der Tafel.
- Die Kernzeiten zu D-4 sind [H] aus der Messung in `paket-fano-schutz/bericht.md` §5 [Ü]: Kodierung D, 1,0·10⁻⁴ s und 9 KB je Knoten. Daraus folgen für B(13), B(14) und B(15) grob 5 Minuten, 45 Minuten und 5,5 Stunden. Dabei setze ich einen Knoten einer T-Belegung gleich [G].
- B(15) liegt damit an der Grenze eines Actions-Jobs und ginge nur über mehrere Jobs.
- Zu G-3 [Ü Plan zwei §2.2, R6]: Ohne Bahnreduktion ist die Vollständigkeit der Liste bis 14 Rahmen eine Tiefensuche von mehr als 10⁹ Knoten, für den Kern zu viel. Mit Bahnvertretern unter der Gruppe der Ordnung 1 008 wird sie tragbar. Die Invarianz unter dieser Gruppe steht schon in `FanoGuard` (`typeIso_invariant`). Es fehlt die Bahnzeugenliste.
- Zu D-1 [H]: Bei m = 15 lässt die Arithmetik allein e_c = 2 zu [Ü `stand.yml`, `f2-lean-defektarith`]. P1 wird also gebraucht, und zwar nur für m = 15.

**Klasse θ ≥ 1.**

| Nr. | Baustein | Fundstelle | Art | Bestand in Lean | Sitzungen |
|---|---|---|---|---|---:|
| θ-1 | Theta-Karte T1, T2: θ + σ₃ = g + u + d_Ω + q, θ ≤ u + d_Ω + q | Theta-Karte §1 | L, A; braucht die Rahmengrößen u, d_Ω, q, ℓ₀ aus (14), (15) | `RBCount`, `decomp_finrank_Kprime` (`paket-m19`), S-a | 2–4 |
| θ-2 | Theta-Karte T3: Klassen je m (13.3; 14.3, {14.7, 14.8}; 15.3, {15.9, 15.10}) | Theta-Karte §2 | E (Filter über die DIM-Zeilen), m | Profillisten in `paket-f2-rest` | fallweise 1–3; einheitlich 0–1 |
| θ-3 | Dots Sätze A und B: Normalendirektheit, Punktpreis | `chatgpt-14-3-acht.md` §2–§3 | L über F₂, parametrisiert in a = dim M, frei von m | Fano-Rechnung `cross`, `line`, `dot` in `BinaryFanoCount` (`paket-m19`) | 2–4 |
| θ-4 | Ein-Normalen-Lemma | `chatgpt-m15-k0-zwei.md` §2 | L über F₂(v), eindeutige primitive Quadrik Q, heute an k_H = 15 gebunden | bewegter Rahmen (`Moves`, `Scaled`) in `paket-sk` | 2–4, nur wenn gebraucht |
| θ-5 | Lemma P und Satz Z | `fable-m15-q-merkmal.md` §1.2–§1.3 | L, heute mit den Zahlen von m = 15 (29 − u, 16 + u) | – | 2–3, nur wenn gebraucht |
| θ-6 | V-h-Reduktion R1–R5: μ-Abbildung, Koszul-Code, b ≥ 2k + 2l + σ₃ − e_tot, n − n₀ ≤ 3θ, h\* ≥ b − λ − τ | `opus-vh-ersparnis-eins.md` §2–§6 | L über K = F₂(φ), A, auch allgemein in k | `paket-sk` (`Scaled`, `FrobWitness`, `Jspace`, über F mit 2 = 0); `paket-m19` (`ns_vec`, `BinaryNormalSyzygy`, `BinaryDescentRank` für Körpererweiterung) | 4–7 |
| θ-7 | Abschluss von (V-h): λ = 0, τ = 0, e_tot ≤ 2l + σ₃; dann R6 | V-h, V1, V2, H-e | heute vermutet; als L, A angenommen | – | 3–8 |
| θ-8 | x.3-Teil: θ ≥ 1 mit h\* ≥ 2 (13.3, 14.3, 15.3), einheitlich, etwa über Direktheit mit Σκ = 2m − 25 + θ und Punktpreis; dazu die Kopplung über U_r | `opus-14-3-normalen.md` §10, `opus-14-8-kopplung.md` | heute keine einheitliche Prosa; als L plus endlicher Rest ≤ 10⁷ Schritte angenommen | wie θ-3 | 5–15 |

Herkunft der Angaben zur Klasse θ ≥ 1:
- Dass θ-7 und θ-8 offen sind, ist [Ü] aus `stand.yml` (`f2-vh-ersparnis-eins`, `f2-14-3-normalen-zweige`) und `versuche/V-VH-ersparnis-eins.md`.
- Dass θ-3 frei von m formuliert ist, ist [Ü] aus Dots Satz A: A = F₂³, M = F₂^a, Voraussetzung (A0).
- Zu θ-4 und θ-5 [H]: Beide dienen heute nur den Profilen 15.9 und 15.10. Fallen diese über (V-h), braucht ein einheitlicher Beweis θ-4 und θ-5 nur, wenn der x.3-Teil sie benutzt.

### 1.3 Was davon endlich, linear oder allgemein ist

**[H] aus §1.2.**
- **Endlich und frei von m** sind G-3, G-4 und D-1. Je eine Rechnung deckt alle m ≤ 15 ab.
- **Endlich und an m gebunden** sind D-4, D-5 und θ-2. In (a) kommen alle Registerrechnungen der θ-Profile dazu (§2.2).
- **Lineare Algebra, allgemein in m:** S-a, S-b, G-1, G-2, G-5, D-2 (ohne das Register), D-3, θ-1, θ-3 und θ-6. Bei θ-7 und θ-8 nehme ich dieselbe Art an, belegt ist sie nicht.
- **Die einzige Stelle mit einer echten Körpererweiterung** ist θ-6 (dazu θ-4). Dort steht die generische Farbe φ.
  - In Lean geht das entweder über `RatFunc (ZMod 2)` oder über einen beliebigen Körper F mit 2 = 0 und eine Generizitätsannahme, wie in `paket-sk`.
  - Ich halte den zweiten Weg für billiger, weil `paket-sk` und `paket-m19` ihn schon gehen [G].
  - Das Risiko liegt darin, Generizität zu zeigen, also eine Farbe außerhalb endlich vieler Nullstellen zu wählen. Das kann über F₂ selbst scheitern und braucht dann eine Erweiterung, wie `BinaryDescentRank` sie vorsieht [G].

---

## 2. Szenario (a): Profil für Profil

### 2.1 Je Wert

**[G] Sitzungszahlen; Zusammensetzung [H, Ü Plan zwei §5].** Die Spalten „gemeinsam“ und „je Wert“ addieren sich zur Summe.

| Teil | Inhalt | Sitzungen |
|---|---|---:|
| gemeinsam | I1 (`*_omega_rval` für 12 bis 15) 1–2, I5 (Zertifikatskern) 1–2, S-a–S-c 3–6, θ-2 1–3, G-1/G-2/G-5 4–7, D-2/D-3 4–6 | 14–26 |
| **60** | I3, I4a–c (Parametrisierung der e11-Module) 7–11; C₁₂, sechs Fälle 17–30; Zusammenbau 1 | 25–42 |
| **65** | G-3/G-4 bis 11 Rahmen, m = 13 (Plan zwei J2, J4) 4–6; B(13) 1–2; 13.3 mit θ ≥ 1: Gerüst 2–4, π′ = 1–5 11–28, K13 2–4; Zusammenbau 1 | 21–45 |
| **70** | G-3/G-4 erweitert auf 14 Rahmen 2–5; B(14) 1–3; 14.3 mit θ ≥ 1, bekannte Zweige 8–15; 14.7 6–12; 14.8 17–30; Zusammenbau 1 | 35–66, dazu offen |
| **75** | D-1 1–2; B(15) 3–6; D-5 3–6; 15.3 mit θ ≥ 1 15–36 (Analogie zu 13.3, keine Prosa); 15.9/15.10, bekannte Zeilen 10–20; Zusammenbau 1 | 33–71, dazu offen |
| **Summe** | | **128–250** |

**[H] Abgleich mit Plan zwei.**
- Für 60 und 65 nannte Plan zwei 56–106 Sitzungen. Davon sind L-A bis L-E inzwischen erledigt, je in einer Sitzung [Ü Berichte der fünf Pakete]. Im Plan standen sie mit 6–10 Sitzungen.
- Hier ergeben 60 und 65 mit dem gemeinsamen Teil 60–113. Das liegt etwas höher, aus drei Gründen:
  - Der gemeinsame Teil enthält Bausteine, die erst 70 und 75 brauchen (D-2 ganz, θ-2 für drei Breiten).
  - I1 und I5 sind hier für 14 und 15 mitgerechnet.
  - Die Weiche S-a bis S-c steht hier mit 3–6 statt J8 mit 2–3.
- Für 70 nannte Plan eins 20–40 Sitzungen, „nur bekannte Teile“ [Ü `opus-f2-lean-plan.md` §5]. Damals war 14.8 erst zum kleinen Teil Prosa und mit 4–8 Sitzungen veranschlagt.
  - Heute ist 14.8 eine Kette aus zwölf Berichten und drei Gegenlesungen, zusammen 441 kB [H, gezählt mit `wc -c` über die 15 Dateien mit „14-8“ im Namen unter `char2-allgemein/`].
  - Das ist so viel wie C₁₂ (343 kB [Ü Eintrag §1.2]). Ich setze 14.8 deshalb wie C₁₂ an.

**[H, gezählt] Maßstab für ein Profil der Klasse θ ≥ 1.**
- E₁₁ ist das einzige θ-Profil, das schon in Lean steht.
- Dafür gibt es 18 Berichte `opus-lean-e11*.md`, also etwa 18 Sitzungen, und 18 333 Zeilen in den zehn Paketen `paket-e11*`.
- Die Prosa dazu (Astra, Dot und die Gegenlesungen) umfasst etwa 167 kB.
- C₁₂ mit 17–30 und 14.8 mit 17–30 liegen damit in derselben Größenordnung [G].
- Die kleinen Rahmenpakete L-A bis L-E lagen dagegen am unteren Rand ihrer Schätzung. Die Pläne schätzen also Infrastruktur eher zu hoch und Fallanalysen eher zu niedrig. E₁₁ war zuerst mit 12 Sitzungen nicht fertig [Ü Eintrag §1.0].

### 2.2 Was in (a) an einzelne Breiten gebunden ist

**[Ü] Fundstellen in `stand.yml`; Zuordnung [H].**
- **C₁₂:** Paarliste, Hebel, Nr. 1–8. Die Programme der Klassen II und III müssen vorher umgebaut werden [Ü Eintrag §2]. Die e11-Module sind fest an (11, 54) gebunden und müssen parametrisiert werden (I3, I4).
- **13.3:** π′ = 1 mit 2,4·10⁶ Rahmenmultimengen und π′ = 3 (1,1,1) mit 5,5·10⁸ Formen. Für π′ = 3 ist kein Umbau bekannt (Risiko R4).
- **14.3:** H1, H2 und H3b fallen, ebenso die Paketkollision vom Rang zwei. Offen sind H3a mit kollinearer oder voller Paketkollision, H4, H5 und H6 [Ü `f2-14-3-normalen-zweige`]. H7 nennt `f2-14-3-theta-zwei` noch als offen, der neueste Eintrag nicht mehr. Ob er erledigt ist, habe ich nicht nachgelesen.
- **14.7:** Büschel, F₄-Spezialisierung, Relationslift.
- **14.8:** Siebener, sat8 mit 11 276 Y-Tafeln, D₂, Kopplung, die Büschel- und Blockberichte.
- **15.9/15.10:** 51 Tupel, Register mit 228, 17 640 und 346 608 Modellen; offen sind unter anderem die Qp-Zeilen mit dim K₀ = 1.
- **15.3 mit θ ≥ 1:** keine Prosa. Der Weg führt über 14.3 θ ≥ 1 oder über die 70 [Ü `f2-m15-lage`].

---

## 3. Szenarien (b) und (c)

### 3.1 Annahme U über die Gestalt des einheitlichen θ-Teils

Weil der θ-Teil noch keine Prosa hat, setzt die Schätzung eine Gestalt voraus [G]:

1. Der θ-Teil besteht aus Sätzen über lineare Algebra, allgemein in m ≤ 15. Dazu kommen höchstens endliche Restrechnungen, die von m nicht abhängen und zusammen unter 10⁷ Kernschritten bleiben. Das sind nach der Stückregel aus `paket-fano-schutz` etwa 30 Minuten in 50 Sätzen [Ü].
2. Er spaltet höchstens nach h\* ≤ 1 (über (V-h), θ-6 und θ-7) und h\* ≥ 2 (x.3, θ-8). Er braucht keine Profilregister der Größe 10⁵ bis 10⁶.
3. Er benutzt (IH_m) nur über `IH m`, wie Schlupf und Defekt.

Trifft 2 nicht zu und braucht der einheitliche Beweis Register wie Dots heutige (17 640 und 346 608 Modelle bei 15.9), dann steigt der θ-Teil auf etwa 40–80 Sitzungen [G]. Die Ersparnis gegenüber (a) fiele dann auf etwa 65–125.

### 3.2 Szenario (b): voller einheitlicher Satz

**[G] Sitzungszahlen aus §1.2.**

| Teil | Bausteine | Sitzungen |
|---|---|---:|
| straffe Seite | S-a 1–2, S-b 2–3, S-c 0–1, G-1 1–2, G-2 2–3, G-3 3–6, G-4 2–4, G-5 1–2, D-1 1–2, D-2 2–3, D-3 2–3, D-4 einheitlich 2–4, D-5 einheitlich 2–4 | 21–39 |
| θ ≥ 1 | θ-1 2–4, θ-2 0–1, θ-3 2–4, θ-6 4–7, θ-7 3–8, θ-8 5–15; dazu θ-4 und θ-5 je 0–4 bzw. 0–3, nur wenn der x.3-Teil sie braucht | 16–46 |
| Hülle und Zusammenbau | I1 1–2, I5 1–2, `step_upto_fifteen` und Einsetzen in `no_saving_upto_from_twelve` 1–2 | 3–6 |
| **Summe** | | **40–91** |

**[H] Was in (b) gegenüber (a) entfällt:**
- die Parametrisierung der e11-Module (I3, I4), denn kein C₁₂-Fallbeweis braucht sie mehr;
- alle θ-Profilpakete;
- die Lemma-B-Suchen je Breite;
- Hopcroft–Kerr ⟨2,2,9⟩ ≥ 31 als Hypothese oder Paket J9. Nach Theta-Karte T5 braucht nur die 13.3-Kette diese Schranke, bei π′ = 4 [Ü]. Ob ein einheitlicher x.3-Teil sie braucht, ist offen [G].

R(⟨3,2,2⟩) ≥ 11 bleibt als Feld von `IH` stehen, wie heute [Ü `paket-f2-induktion/bericht.md` Punkt 6].

### 3.3 Szenario (c): einheitlich nur θ ≥ 1

**[G]**

| Teil | Sitzungen |
|---|---:|
| straffe Seite fallweise wie in (a) | 26–49 |
| θ ≥ 1 einheitlich wie in (b) | 16–46 |
| Hülle, Zusammenbau: ein θ-Satz für alle m, straffe Seite je Breite | 4–8 |
| **Summe** | **46–103** |

**[H] Unterschied zu (b).** Nur D-4 und D-5 laufen fallweise, dazu die Erweiterung der Typenliste in Stufen. Das sind 5–10 Sitzungen auf der straffen Seite und 1–2 im Zusammenbau und einige Stunden Kernzeit für B(15). Die Bausteine G-3 und G-4 sind schon frei von m. Fallweise heißt hier nur, dass man sie in Stufen baut, erst bis 11 Rahmen für 65, dann bis 14 für 70 und 75.

### 3.4 Was in allen drei Szenarien gleich bleibt

**[H]**
- Die Weiche S-a bis S-c und die Hülle I1 sind in jedem Szenario nötig. Sie entscheidet, ob θ = 0 (straff) oder θ ≥ 1 vorliegt.
- Das Schutzmodul (`FanoGuard`) und der Induktionsrahmen stehen schon.
- E₁₁ ist in Lean schon fertig. In (b) und (c) wird dieser Beweis überflüssig, die 18 Sitzungen sind dann versunkene Kosten. Für die 55 bleibt er gültig.
- **Hypothesenform.** Bis auf `IH m` nimmt jeder Baustein keine Ränge als Hypothesen. Die einzige Ausnahme ist G-2 mit R(m − 6) aus `IH`. Die Pakete können also parallel laufen wie in Plan zwei §5.2.

---

## 4. Der größte Hebel

### 4.1 Vergleich der einzelnen Bausteine

**[G] Sitzungen; Zuordnung [H].** „Brutto“ ist, was in (a) entfällt. „Kosten“ ist der Lean-Aufwand des einheitlich bewiesenen Bausteins. Die Prosa dafür ist nicht mitgezählt.

| Baustein, einheitlich bewiesen | entfällt in (a) | brutto | Kosten | netto | Nebenwirkung |
|---|---|---:|---:|---:|---|
| **(V-h) vollständig** (θ-6 + θ-7, mit θ-1) | C₁₂ mit I3/I4 (24–41), 14.7 (6–12), 14.8 (17–30), 15.9/15.10 (10–20) | **57–103**, dazu die offenen Zeilen von 15.9/15.10 | 9–19 | **≈ 45–85** | macht auch E₁₁ in Lean überflüssig; θ-4 und θ-5 entfallen |
| x.3-Satz (θ-3 + θ-8) | 13.3 (15–36), 14.3 (8–15), 15.3 (15–36) | 38–87, dazu die offenen Zweige von 14.3 | 7–19 | ≈ 30–70 | 70 und 75 werden planbar; HK ⟨2,2,9⟩ entfällt vielleicht |
| Lemma B einheitlich (Handbeweis zu (B2)) | B(13), B(14), B(15) (5–11) | 5–11 | 2–4 | ≈ 3–7 | keine Kernrechnung von Stunden für B(15) |
| Dots vier Profile einheitlich (D-5) | 3–6 | 3–6 | 2–4 | ≈ 0–2 | – |
| Satz G einheitlich (G-1–G-5) | Erweiterung der Typenliste in Stufen | 1–2 | – | ≈ 1 | schon heute fast einheitlich |
| S1–S4, T1/T2 | nichts | 0 | – | 0 | in jedem Szenario nötig |
| Ein-Normalen-Lemma, Lemma P/Satz Z allein | Teile von 15.9/15.10 | ≤ 10–20 | 4–7 | ≤ 15 | werden durch (V-h) überholt |

### 4.2 Antwort

**[H aus 4.1]** Den größten Hebel hat **(V-h) für k = 1, vollständig bewiesen**: die vorhandene Reduktion R1–R6 samt λ = 0, τ = 0 und e_tot ≤ 2l + σ₃.

Gründe:
- Sie streicht die drei teuersten Fallketten in (a), nämlich C₁₂, 14.8 und 15.9/15.10, dazu 14.7.
- Netto spart das 45–85 Sitzungen, also mehr als die Hälfte der Ersparnis von (b).
- Ihre Lean-Bausteine sind lineare Algebra über einem Körper der Charakteristik 2. `paket-sk` und `paket-m19` arbeiten schon in dieser Art (bewegter Rahmen, Körper F mit 2 = 0, Abstieg unter Körpererweiterung).
- Plan zwei hatte (V-h) schon als größten Hebel für die 60 genannt, mit 17–30 Sitzungen [Ü §9 dort]. Mit 70 und 75 wächst der Betrag auf gut das Dreifache.

**Vorbehalt** [Ü `opus-vh-ersparnis-eins.md` V1, V2 und Grenzen]:
- λ = 0 und τ = 0 sind nur vermutet. Gestützt sind sie durch 335 Testverfahren, keines davon mit k = 1 und θ ≥ 1.
- Ein verdrehter Transporter existiert, im Zeugen ⟨3,2,17⟩ der Länge 85 mit k = 0. Farbunabhängigkeit folgt also nicht aus der Brent-Identität allein.
- Dass der Hebel groß ist, sagt nichts darüber, ob er erreichbar ist.

**An zweiter Stelle** steht der x.3-Satz. Er spart netto weniger, ist aber der einzige Weg, auf dem 75 überhaupt planbar wird: Zu 15.3 mit θ ≥ 1 gibt es keine Prosa. Die beiden Hebel ergänzen einander. Zusammen ergeben sie Szenario (c).

**Folgerung für die Reihenfolge** [G]:
- Neue Lean-Pakete für C₁₂ oder 14.8 lohnen sich erst, wenn (V-h) aufgegeben ist.
- Die straffe Seite (G-3, G-4, D-3, Lemma B(13)) lohnt sich in jedem Szenario. Sie kann sofort weiterlaufen, wie die Nachrücker J2, J3, J4, J6 und J7 in Plan zwei §6.
- Die Weiche S-a bis S-c ebenso.

---

## Gelesen

- `CLAUDE.md`; `PROTOKOLL.md`: Kopf, §§1–2, §§4–11, die Stufenüberschriften; `STATUS.md`: Anfang; `LOG.md`: die letzten Einträge.
- Der Auftrag; `erkundung/lean-machbarkeit/opus-f2-lean-plan-zwei.md` ganz; `opus-machbarkeit-f2-eintrag.md` ganz; `opus-f2-lean-plan.md`: die Stellen zu 70 und 75.
- `erkundung/moonshots/claude/`:
  - `fable-sechzehner-satz.md` ganz;
  - `opus-sechzehner-schlupf.md` §§0–6;
  - `opus-sechzehner-keimpaare.md` Tafel und §1;
  - `opus-sechzehner-defekt.md` Tafel und §§1–2;
  - `opus-sechzehner-theta-karte.md` Tafel, §0 und §1;
  - `opus-vh-ersparnis-eins.md` Tafel und §§0–1.
- `erkundung/moonshots/auftrag-fable-sechzehner-eins.md`.
- `erkundung/char2-allgemein/`:
  - `chatgpt-14-3-acht.md` Tafel, §1 und Anfang von §2;
  - `chatgpt-m15-k0-zwei.md` Tafel, §0 und §1;
  - `fable-m15-q-merkmal.md` Tafel und §0;
  - `opus-14-3-normalen.md` Ergebnis und Tafel;
  - `chatgpt-sechzehner-defekt-m15.md` Tafel und §1.
- `erkundung/stand.yml`: Einträge f2-sechzehner-\*, f2-lean-\*, f2-14-\*, f2-m14-\*, f2-m15-\* und die Aufträge der Sechzehner-Reihe.
- Lean, nur Satzköpfe und Berichte:
  - `paket-fano-schutz` (`FanoGuard.lean`, `bericht.md` §5);
  - `paket-f2-induktion/bericht.md`;
  - `paket-sk/SKBound.lean`;
  - Grep über `paket-m19` und die Sitzungsangaben der Berichte von `paket-sk`, `-a12`, `-f2-arith` und `-f2-induktion`.
- Zeilenzahlen aller Pakete mit `wc -l`; Prosagrößen der Ketten 14.3, 14.7, 14.8, m15 und e11 mit `wc -c`.
- `versuche/`: die Liste; `V-VH-ersparnis-eins.md` Anfang. Ich habe keinen Beweisansatz begonnen. Es gibt also keinen gescheiterten Ansatz abzulegen.

## Offenlegung

- Aus dem Projektgedächtnis wurde mir nichts eingeblendet.
- Die beiden Lean-Pläne, die Pakete L-A bis L-E und mehrere der gelesenen Sechzehner-Berichte stammen vom selben Modell wie ich.
  - Ihre Zahlen habe ich als übernommen gekennzeichnet.
  - Ihre Urteile habe ich nicht als Beleg benutzt.
- Gegenlesemarken aus `stand.yml` nenne ich nur als Stand, nicht als Beleg.

## Verbrauch

- Keine Rechenblöcke außer `wc`, `grep` und `git` über den Lesestand, jeder unter einer Minute.
- Kein Lean-Bau.
- Keine Subagenten, keine Fremdmodell-Anfragen.
