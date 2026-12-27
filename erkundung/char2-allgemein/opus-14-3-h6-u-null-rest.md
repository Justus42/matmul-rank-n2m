Außerhalb der Stufen, ungeprüft, kein Status.

# H6 bei 14.3, u = 0: der Rest (s_* = 1, ρ′ ≥ 1, κ₀ ≤ 11)

Auftrag: `erkundung/char2-allgemein/auftrag-opus-14-3-h6-u-null-rest.md`. Programme: Ordner `erkundung/char2-allgemein/opus-14-3-h6-u-null-rest/`. Gescheiterte Ansätze: `versuche/V-OH6UR-h6-u-null-rest.md`.

Kennzeichnung: **[H]** hergeleitet, **[Ü]** übernommen (mit Quelle), **[N]** nachgerechnet (mit Programm), **[V]** vermutet. Eingänge sind (IH₁₄) und die Berichte zu 14.3. R₂(14) ist kein Eingang. Alle Ausschlüsse gelten relativ zu diesen Eingängen.

Kurznamen (alle unter `erkundung/char2-allgemein/`):

- H6 = `chatgpt-14-3-h6.md`
- SAT = `chatgpt-14-3-h5-saettigung.md`
- OBU = `opus-14-3-h6-budget.md` (Lemma A, Lemma B, S* für H6, Budgetzeilen)
- OHR = `opus-14-3-h6-rest.md` (skalarer Filter, Einzelslots)
- OHS = `opus-14-3-h6-saettigt.md` (Inaktivmodelle bei s_* = 0, Satz 1, Brent-Test der Breite null)
- H4S = `chatgpt-14-3-h4-sym.md` (gemeinsamer Transporter)

OHS ist nicht gegengelesen. Alles, was hier auf OHS aufbaut, steht unter diesem Vorbehalt.

## 1. Ergebnis

| Punkt | Ergebnis | Art |
|---|---|---|
| **1. ρ′ = 0, κ₀ = 12, verschiedene Y-Punkte, s_* = 1** | **Ausgeschlossen.** 61 914 Inaktivmodelle (§3.2), alle 21 Lagen des fehlenden reinen Pfads, alle 21 Punktpaare P < Q und alle 9 Nullfarbentypen: 245 736 666 Fälle, alle verworfen, kein Fund, kein Abbruch. | [H], [N] |
| Werkzeug zu 1 | Q = Q_in ⊕ Q_z (dim 3 + 2). Ein Test auf Q_in, der von der Lage des fehlenden Pfads nicht abhängt, und ein modellfreier z-Vortest auf Q_z sind notwendig. Nur die Überlebenden beider gehen in die Flachverbandsuche. | [H] |
| 3. Vorkommen von ρ′ ≥ 1 | **Kommt nach den Eingängen vor.** Bei u = 0 lassen die Budgetzeilen Farblücken 2 und 3 zu, also ρ′ = 1. Es gilt ρ′ ≤ 1 und κ₀ ≤ 14. Der Registerpunkt heißt daher richtig „ρ′ = 1, κ₀ ≤ 14“, nicht nur „κ₀ = 12 mit ρ′ ≥ 1“. | [N], [H] |
| Satz 1′ (§4.2) | In jeder Lage bei u = 0, gesättigt oder nicht, verlangt die Brent-Bedingung: Die korrigierten Kreuzklassen aller 17 Ω bilden eine Basis von E/B^E. | [H] |
| Sättigungskriterium (§4.3) | Die Inaktiven erzeugen J′ genau dann, wenn rank T = 11 + ρ′. Bei ρ′ = 0: κ₀ = 12 oder **κ₀ = 11 ohne Gruppenrelation (neu)**. Bei ρ′ = 1: κ₀ ∈ {13, 14} immer, κ₀ = 12 ohne Gruppenrelation. | [H] |
| 3. ρ′ = 1 | Nicht ausgeschlossen. Hängestelle §4.4. | [H] |
| 2. κ₀ ≤ 11, ρ′ = 0 | Nicht ausgeschlossen, aber geteilt: Der Teil κ₀ = 11 ohne Gruppenrelation ist gesättigt (j ∈ {13, 14}, bei gleichem Y-Punkt s_* = 0). Dort fehlt nur die Modellaufzählung. Der Rest ist ungesättigt. Der Transporterquotient aus H4S hilft nicht (§5.3). | [H] |

**Damit ist das nichtbinäre H6 bei u = 0 nicht ganz ausgeschlossen.** Das neue Restregister steht in §6.

## 2. Rahmen

**[Ü]** (OHS §2, H6 §1, OBU §2.) r = 69, A = F₂³, X = F₂¹⁴, E = A⊗X, β = 25, D ≅ F₂², π′ = 2, u = 0, |Ω| = 17, zwei aktive Y mit dim D_Y = 2. B = ⊕_c B_c, B_c = ⊕_p p⊗W_{c,p}, B^E = Σ_c B_c ist direkt in E (dim 25). K4, Satz D, f₁ ≤ 1, Lemma S wie dort. Die Brent-Bedingung ist τ(E) ⊂ P (Produktspann), Π, τ, σ_c, ψ wie in OHS §§2, 4.1. Die Labelgleichungen (L) wie in OHS §4.2.

**[Ü]** (OBU §§3–4.) Die gesättigten Gruppen W′_{c,p} = {x : p⊗x ∈ B_c} enthalten W_{c,p}. ρ′_c ist die Dimension der Punktrelationen Σ_p p⊗w_p = 0 mit w_p ∈ W′_{c,p}, ρ′ = Σ_c ρ′_c. Lemma B: β_c − w_c ≥ 2ρ′_c. G′ = ⊕_{c,p} W′_{c,p} hat Dimension 25 + ρ′, s: G′ → X ist die Summenabbildung, J′ = ker s hat Dimension 11 + ρ′. Inaktive Ω geben Tupel g_i ∈ J′, T: F₂^{κ₀} → J′, e_i ↦ g_i. Nach Satz D hat ker T Mindestgewicht 9. κ₀ ≤ 12 bei ρ′ = 0 und κ₀ ≤ 14 bei ρ′ = 1.

## 3. Punkt 1: ρ′ = 0, κ₀ = 12, s_* = 1

### 3.1 Struktur

**[Ü]** (OBU §4.) Bei ρ′ = 0 und κ₀ = 12 ist dim ker T = 1 und T surjektiv, j ∈ {13, 14}. Bei gleichem Y-Punkt ist s_* = 0. s_* = 1 (j = 13, b = 24) bleibt nur bei verschiedenen Y-Punkten.

**[H]** Bei s_* = 1 gilt der Beweis von OHS §3.1 wörtlich, mit anderen Zahlen. Σ_c dim L_c = 36 − 24 = 12. Φ: F₂²⁴ → X_in ist surjektiv mit dim ker Φ = 24 − 13 = 11, und ker Φ = (L₀,0) + (0,L₁) + diag(L₂) hat die Dimension 12 − dim ker T = 11. Ein Modell (zwölf orientierte Geraden, Codes L_c) bestimmt also X_in und alle Inaktivdaten bis auf GL(X_in). Wie in OHS gilt Σ_c n_c ≤ Σ_c dim L_c, jetzt ≤ 12. Es fehlen 12 − Σ_c n_c weitere lokale Wörter.

**[H]** Der fehlende reine Pfad. Es fehlt genau eine reine Richtung p_*⊗z in einer Gruppe (c_*, p_*). Ihr Bild erzeugt X/X_in, denn s(G) = X. Also ist z ∉ X_in und X = X_in ⊕ ⟨z⟩. Für jede Lage (c_*, p_*) gilt:

- B^E = B_in ⊕ ⟨p_*⊗z⟩, und B_in ⊂ A⊗X_in. Die Direktheit bleibt erhalten.
- K4 modulo B^E ist gleichwertig zu K4 modulo B_in. Grund: Die Kreuzklassen liegen in A⊗X_in, und (A⊗X_in) ∩ (B_in + ⟨p_*⊗z⟩) = B_in.
- f₁ bleibt erhalten: W_{c_*,p_*} wird zu W^in + ⟨z⟩, und sein Schnitt mit X_in ist W^in.

Alle 21 Lagen sind also mit jedem Modell verträglich. Die Lage ist eine eigene Unbekannte.

**[H]** Satz 1 aus OHS §4.3 gilt wörtlich, denn sein Beweis benutzt nur dim D_Y = 2, (L) und die Zerlegung Π⁻¹(B) = σ(B) ⊕ τ(E). Es ist dim Q = 42 − 25 − 12 = 5.

### 3.2 Aufzählung

**[N]** (`src/stage_a.cpp` mit Grenze 12.) Stufe A mit Σ_c n_c ≤ 12 liefert dieselben 113 Träger wie OHS (1, 4, 21, 87 für m = 9, …, 12). Die Dateien sind byteweise gleich mit `opus-14-3-h6-saettigt/ref/A*.txt`. Kein Träger hat Σ_c n_c = 12. Es fehlen also immer ein oder zwei lokale Wörter.

**[N]** (`src/stage_bc1.py`.) Stufe B/C ergänzt jeden Träger um 12 − m Geraden (modulo Stabilisator). Für die lokalen Codes werden alle Codes L_{c,p} ⊇ ⟨Wort von M⟩ ohne Wörter vom Gewicht eins durchlaufen: ein Zusatzwort in einer Gruppe, zwei Zusatzwörter in einer Gruppe oder je eines in zwei verschiedenen Gruppen. Geprüft werden dim X_in = 13 (also L₀ ∩ L₁ ∩ L₂ = ⟨M⟩), kein Nullwert, Direktheit (dim 24), K4 (Rang 12) und f₁.

| m | Ergänzungen mit 1 / 2 fehlenden Wörtern | Kandidaten | K4 verletzt | Nullwert | Modelle |
|---:|---|---:|---:|---:|---:|
| 9 | 0 / 2 294 | 190 440 | 169 744 | 0 | 20 696 |
| 10 | 716 / 1 374 | 205 820 | 179 013 | 903 | 25 904 |
| 11 | 339 / 330 | 95 194 | 82 060 | 348 | 12 786 |
| 12 | 56 / 31 | 18 109 | 15 541 | 40 | 2 528 |
| Summe | | 509 563 | 446 358 | 1 291 | **61 914** |

Kein Kandidat verletzt dim X_in = 13, die Direktheit oder f₁.

### 3.3 Zerlegung des Tests

**[H] Zerlegung.** Schreibe v = v_in + v̄ z für v ∈ X. Dann ist A⊗X = (A⊗X_in) ⊕ (A⊗z), und B_c = B_c^in ⊕ [c = c_*]⟨p_*⊗z⟩. Die Gleichung (L) eines Schlüssels κ zerfällt in zwei Teile mit getrennten Unbekannten:

    (L_in)  ℓ_c⊗v_{c,in} + Σ_k t_k P_k⊗u_{k,c,in} ∈ B_c^in,
    (L_z)   ℓ_c v̄_c + Σ_k t_k P_k ū_{k,c} ∈ [c = c_*]⟨p_*⟩   (in A).

Wegen C_in ⊂ A⊗X_in ist B^E + C_in = (B_in + C_in) ⊕ ⟨p_*⊗z⟩. Also gilt

    Q = Q_in ⊕ Q_z,  Q_in = (A⊗X_in)/(B_in + C_in) (dim 39 − 24 − 12 = 3),  Q_z = (A/⟨p_*⟩)⊗z (dim 2),

und e = e_in + e_z. Dabei hängt e_in nur von den In-Unbekannten ab, e_z = q(x̄ + ȳ) + Σ_k t_k ψ̄(Y_k) mod p_* nur von den z-Bits. Für u = (u_in, ū) ∈ U_κ ist E_κ(u) = E^in_κ(u_in) × E^z_κ(ū). Dabei ist ū ∈ F₂⁴ der Vektor der z-Bits der vier Y-Rechten.

**[H] Lemma Z (z-Vortest).** Gilt S(u) = Q (Bezeichnung wie in OHS §4.4), so ist

    S_z(ū) := Σ_{κ : ū lösbar in (L_z)} span E^z_κ(ū) = Q_z.

Grund: Die Projektion von S(u) auf Q_z liegt in S_z(ū). Der Test hängt nur von (P, Q, Nullfarben, c_*, p_*) ab, nicht vom Modell.

**[H] Lemma I (In-Projektion).** Gilt S(u) = Q, so ist S_in(u_in) := Σ_{κ : u_in ∈ U^in_κ} span E^in_κ(u_in) = Q_in. Der Test hängt nicht von der Lage (c_*, p_*) ab. Umgesetzt wird er, indem man z in jedes B_c legt. Dann sind (L_z) und e_z leer, und es bleibt das System (L_in) mit Ziel Q_in.

**[H] Exaktheit.** Für ū ∈ F₂⁴ sei V_ū ⊂ X⁴ der Raum der Y-Rechten mit In-Teil beliebig und z-Teil in {0, ū}, also X_in⁴ + ⟨ū z⟩ (53 Bit, bei ū = 0 nur X_in⁴ mit 52 Bit). Jedes u liegt in V_ū für sein eigenes ū. Die Flachverbandsuche aus OHS §4.4, eingeschränkt auf V_ū (die Graphen G_κ werden auf u ∈ V_ū eingeschränkt), entscheidet exakt, ob es ein u ∈ V_ū mit S(u) = Q gibt. Ein Fall (Modell, P, Q, Nullfarben) ist also ausgeschlossen, wenn

- Lemma I für kein u_in erfüllt ist, oder
- für jede Lage (c_*, p_*) und jedes ū mit S_z(ū) = Q_z die Suche auf V_ū nichts findet.

Das ist die Lockerung von OHS §4.4: Schlüssel dürfen sich wiederholen, Masken und Budgets werden nicht benutzt.

**[N]** (`src/brent1.cpp`, `src/zpre_ref.py`.) Der z-Vortest lässt 2016 der 3969 Tripel (Punktpaar, Nullfarbentyp, Lage) bestehen. C++ und eine unabhängige Python-Fassung stimmen überein. Er besteht genau dann, wenn p_* außerhalb der Y-Ebene ⟨P, Q⟩ liegt und nicht beide Y dieselbe Nullfarbe n mit c_* = n haben. Das passt zum skalaren Filter in OHR §4.2: Einzelslots an den vier Punkten außerhalb der Y-Ebene. Benutzt wird hier nur die eigene Rechnung.

### 3.4 Ergebnis

**[N]** (Volllauf, `ref/e1.summary.txt`.) 61 914 Modelle × 21 Punktpaare × 9 Nullfarbentypen = 11 701 746 Fälle, je mit 21 Lagen:

| m | In-Projektion `sup` | In-Projektion `excl` | überleben die In-Projektion | davon Lagen durch z-Vortest | durch Flachverband |
|---:|---:|---:|---:|---:|---:|
| 9 | 1 205 766 | 2 523 073 | 182 705 | 1 886 133 | 1 950 672 |
| 10 | 1 479 438 | 3 187 405 | 229 013 | 2 364 501 | 2 444 772 |
| 11 | 715 662 | 1 572 969 | 127 923 | 1 322 843 | 1 363 540 |
| 12 | 134 730 | 311 896 | 31 166 | 322 238 | 332 248 |
| Summe | 3 535 596 | 7 595 343 | 570 807 | 5 895 715 | 6 091 232 |

`sup` heißt, dass schon der Spann-Vortest auf Q_in verwirft. In 570 807 Fällen findet die In-Projektion eine Lösung (Ziel 3 erreicht). Dort werden alle 21 Lagen voll getestet, zusammen 11 986 947 Lagenfälle. **Keiner liefert einen Fund**, keiner bricht ab (`toomany`, `bigimg`, `toolong` kommen nicht vor). Zusammen werden 949 880 650 Flachstellen besucht.

**[H]+[N] Folgerung.** Die Lage ρ′ = 0, κ₀ = 12, s_* = 1, u = 0 mit verschiedenen Y-Punkten ist ausgeschlossen, in jeder Maske und jedem Muster, ohne Koeffizientendaten von ℰ. Mit OHS §5 ist damit **die gesättigte Lage ρ′ = 0, κ₀ = 12 bei u = 0 ganz ausgeschlossen** (gleicher und verschiedener Y-Punkt, s_* = 0 und 1).

### 3.5 Gegenproben

- **[N] Unabhängige Referenz.** `src/brent_ref1.py` sucht den Flachverband direkt im vollen 56-Bit-Raum der Y-Rechten, ohne In-Projektion, ohne z-Vortest und ohne Teilung nach ū. Der Code stammt aus der Python-Referenz von OHS: Zeilen aus Annullatorformen, Kern durch Zeilenstufenform. Auf den Modellen 0, 30000 und 50000 stimmen 231 Lagenfälle mit C++ überein. Je Modell sind das bis zu drei Fälle, die die In-Projektion überleben, und zwei, die sie verwirft, jeweils mit allen 21 Lagen (`run.sh` Schritt 5).
- **[N] Verfälschte Gegenprobe (a).** Behauptung: „Auch Spann drei statt fünf wird nie erreicht.“ Modell 0, Lage (0, 1), Punktpaare (4, 7) und (5, 7), ohne z-Vortest. C++ und Python finden übereinstimmend 4 Lösungen. Die Behauptung ist widerlegt, der Test kann also Lösungen finden.
- **[N] Verfälschte Gegenprobe (b).** Eine Referenz, die einen überlebenden Fall behauptet, wird von `cmp` erkannt.
- **[N] Verfälschte Gegenprobe (c).** „Die In-Projektion allein schließt alles aus“: In der Stichprobe überleben 5762 Fälle die In-Projektion.
- **[N] Verfälschte Gegenprobe (d).** „Der z-Vortest allein schließt alle Lagen der Überlebenden aus“: In der Stichprobe brauchen 61 480 Lagenfälle den Flachverband.

## 4. Punkt 3: ρ′ ≥ 1

### 4.1 Kommt die Lage vor?

**[N]** (`src/rows_u0.py`, `ref/rows_u0.txt`, Zeilenlogik aus OBU `budget.py`.) Bei u = 0 gibt es in allen sechs Labeltypen Budgetzeilen mit Farblücken (sortiert) 002, 003, 012, 013 und 112. Ihre Schranke ρ′ ≤ Σ_c ⌊(β_c − w_c)/2⌋ ist 1, κ₀max = 14. Keine Zeile bei u = 0 erlaubt ρ′ = 2.

**[H] Folgerung.** Mit den Eingängen (Budgetzeilen, Lemma B) ist ρ′ = 1 bei u = 0 nicht ausgeschlossen. Es gilt ρ′ ≤ 1 und κ₀ ≤ 14. Das Restregister von OHS §7 nannte nur „κ₀ = 12 mit ρ′ ≥ 1“. Richtig ist „ρ′ = 1 mit κ₀ ≤ 14“. Die Lagen κ₀ = 13, 14 kommen nur bei ρ′ = 1 vor und fehlten dort. Lagen ρ′ = 1 mit κ₀ ≤ 11 standen in OHS unter Punkt 2.

### 4.2 Satz 1′: die Brent-Bedingung ohne Sättigung

**[H] Satz 1′.** Bei u = 0 sei die Lage beliebig: ρ′ ∈ {0, 1}, κ₀ beliebig, Y-Punkte gleich oder verschieden. Die a = 17 − κ₀ aktiven Ω haben Labels t_j ≠ 0. Gilt τ(E) ⊂ P, so ist

    E = B^E ⊕ C_in ⊕ ⟨e_1, …, e_a⟩,   e_j = q_j⊗(x_j + y_j) + Σ_k t_{jk} ψ(Y_k).

*Beweis.* Inaktiv heißt Π(Ω) ∈ B, also gilt q⊗y ∈ B₁ auch bei ρ′ = 1. Der Beweis von OHS §4.1 und §4.3 benutzt weder Sättigung noch ρ′ = 0. Er gibt P = σ(B) + τ(B^E + C_in + ⟨e_j⟩) + ⟨Y₁, Y₂⟩. Mit dim D_Y = 2 folgt aus τ(E) ⊂ P, dass E = B^E + C_in + ⟨e_j⟩. Die Dimensionen sind 25 (B^E direkt), κ₀ (K4) und a = 17 − κ₀, zusammen 42 = dim E. Die Summe ist also direkt. ∎

**[H] Umformung.** Aus (L) in Farbe 1 folgt q_j⊗y_j ≡ Σ_k t_{jk} P_k⊗u_{k,1} modulo B^E. Mit der Tabelle von ψ(Y) in OHS §4.2 ergibt das

    e_j ≡ q_j⊗x_j + Σ_k t_{jk} P_k⊗a′_k  (mod B^E),   a′_k = a_k bei Nullfarbe 0 oder 2, a′_k = 0 bei Nullfarbe 1.

Satz 1′ sagt also: Die 17 korrigierten Kreuzklassen aller Ω (inaktiv: q_i⊗x_i, aktiv: q_j⊗x_j + Σ_k t_{jk} P_k⊗a′_k) bilden eine Basis von E/B^E. Das ist K4 für alle Ω zusammen, nicht nur für die Inaktiven. Benutzt wird die Umformung nicht.

### 4.3 Sättigungskriterium

**[H]** Die Inaktiven erzeugen J′ (gesättigt im Sinn von OBU §4) genau dann, wenn rank T = dim J′ = 11 + ρ′, also κ₀ − dim ker T = 11 + ρ′. Mit Satz D und Griesmer gilt dim ker T ≤ 1 für κ₀ ≤ 13. dim ker T = 2 erfordert einen [κ₀, 2, ≥ 9]-Code, also κ₀ ≥ 9 + 5 = 14. dim ker T = 3 ist bei κ₀ ≤ 16 unmöglich (9 + 5 + 3 = 17). Damit:

| ρ′ | κ₀ | dim ker T | gesättigt |
|---|---|---|---|
| 0 | 12 | 1 | ja (OHS, §3 hier) |
| 0 | 11 | 0 | **ja** |
| 0 | 11 | 1 | nein (Rang 10) |
| 0 | ≤ 10 | 0 oder 1 | nein |
| 1 | 14 | 2 | ja |
| 1 | 13 | 1 | ja |
| 1 | 12 | 0 | ja |
| 1 | 12 | 1 | nein (Rang 11) |
| 1 | ≤ 11 | 0 oder 1 | nein |

**[H]** In jeder gesättigten Lage gilt die Struktur aus OHS §3.1 in G′: ker Φ = (L₀,0) + (0,L₁) + diag(L₂) mit L₀ ∩ L₁ ∩ L₂ = ker T. Die Dimensionen passen genau dann, wenn κ₀ = 11 + ρ′ + dim ker T, also bei Sättigung. Für ρ′ = 0, κ₀ = 11, ker T = 0 gilt wie in OBU §4: b − j = 11, Lemma S gibt j ∈ {13, 14}. Der Slotcode gibt R_* = 0, bei gleichem Y-Punkt also s_* = 0, j = 14, b = 25. Dann ist Σ_c dim L_c = 33 − 25 = 8, und X = F₂²²/K mit dim K = 8.

### 4.4 Hängestelle bei ρ′ = 1

**[H]** Drei Ansätze ohne Ausschluss (Ablage in `versuche/V-OH6UR-h6-u-null-rest.md`):

1. **Budgetzeilen** (§4.1): Sie lassen ρ′ = 1 zu.
2. **Lemma B schärfer.** Eine Punktrelation kostet ≥ 2 in ihrer Farbe. Die Zeilen bei u = 0 erlauben Lücke 2 und 3. Ein Widerspruch entsteht nicht.
3. **Gesättigte Unterlagen κ₀ ∈ {13, 14}** wie in §3 aufzählen. Dort gibt es Gruppenrelationen (dim ker T = 1 bzw. 2), also Träger. Aber die gesättigten Gruppen haben eine Punktrelation: Die inaktiven Punkttensoren sind nicht mehr direkt. Die Modellprüfung (Direktheit, K4, Lemma S für B_in) muss genau eine Relation zulassen. Diese Stufen A bis C habe ich nicht geschrieben. Für κ₀ = 12 ohne Gruppenrelation fehlt jeder Träger.

**Genaue Stelle:** ρ′ = 1, Farbe mit Lücke 2 oder 3. Gesättigt bei κ₀ ∈ {13, 14} (dim Q = 4 bzw. 3), und bei κ₀ = 12 ohne Gruppenrelation (dim Q = 5). Ungesättigt bei κ₀ = 12 mit Gruppenrelation und bei κ₀ ≤ 11.

## 5. Punkt 2: κ₀ ≤ 11 bei ρ′ = 0

### 5.1 Was gilt

**[H]** Satz 1′ gilt: Die 17 − κ₀ ≥ 6 Vektoren e_j bilden eine Basis von Q = E/(B^E + C_in). Ohne Inaktivmodell ist Q aber unbekannt.

**[H] Neue Teilung** (§4.3):

- **(2a) κ₀ = 11, ohne Gruppenrelation:** gesättigt. j ∈ {13, 14}, bei gleichem Y-Punkt s_* = 0. dim Q = 6. Das Inaktivmodell ist X_in = F₂²²/K mit K = (L₀,0) + (0,L₁) + diag(L₂), L₀ ∩ L₁ ∩ L₂ = 0, Σ_c dim L_c = 33 − b ∈ {8, 9}. Der Brent-Test der Breite null mit Satz 1′ ließe sich unverändert anwenden.
- **(2b) κ₀ ∈ {9, 10, 11} mit Gruppenrelation, und κ₀ ≤ 10 ohne:** ungesättigt. Es fehlen 11 − rank T Richtungen von J in G_in.

### 5.2 Hängestelle bei (2a)

**[H]** Ohne Gruppenrelation gibt es weder Träger noch Satz-D-Bedingung. Die Stufe A von OHS entfällt. Zu zählen wären die Linienmultimengen von elf Inaktiven, das sind C(52, 11) ≈ 6,0·10¹⁰ Multimengen, also mindestens etwa 6·10⁷ Bahnen unter GL₃(F₂) × S₃. Jede kommt mit vielen lokalen Codes der Gesamtdimension 8. Roher K4 schneidet nichts ab: Ohne Relationen sind die vier Tensoren jedes Inaktiven in seinem eigenen Formalraum unabhängig. Diese Aufzählung habe ich nicht gemacht.

### 5.3 Der Transporterquotient aus H4S

**[Ü]** (H4S §§2–3.) In H4 ist ℰ binär. Für einen formalen Raum V = F₂^{2g}/L aus dem Register der Stützgruppen ist T = (α, α): V → M² wohldefiniert. Die wirkliche Defektlinie d ∈ ker(V → X_in) gibt ein einziges J = T(d) für alle Schnitte φ. Das koppelt die Schnittkerne.

**[H] Übertrag auf H6.** Nach Lemma A (OBU §3.1) gilt ℰ(x_i) = p_i⊗ν_i, ℰ(y_i) = q_i⊗ν_i mit ν_i ∈ M_F. Also ist α: F₂^{κ₀} → M_F definiert, L_c ⊂ ker α, und T = (α, α) ist auf V wohldefiniert, auch nichtbinär. Für (2a) und (2b) hilft das aus zwei Gründen nicht:

1. Der Transporter setzt eine endliche Liste der formalen Räume V voraus. In H4 kommt sie aus dem Register der Stützgruppen, in OHS aus der einzigen Relation M. In (2a) und (2b) fehlt genau diese Liste.
2. Der Brent-Test der Breite null hat keine Schnittkerne, die man koppeln könnte. Er sieht die ganzen Rechten. Der Defekt δ = t − g wäre in (2b) die Zahl der fehlenden J-Richtungen, aber ohne V gibt es keine Defektlinie, auf die man J festlegen könnte.

**[V]** Hilfreich wäre der Transporter, wenn es für (2b) eine Liste der V gäbe, etwa über eine Schranke für s_* oder dim R_*. Dann könnte er wie in H4 die Lifts in X_in auf eine gemeinsame Defektlinie festlegen.

### 5.4 Quotiententest auf Breite 14 − j

**[H]** Projektion auf Z = X/X_in: Die Inaktiven verschwinden. Satz 1′ gibt A⊗Z = Bild(Slots) + ⟨ē_j⟩. Der Test ist monoton in der Slotmenge: Mehr Slots machen B_c größer, die Labelgleichungen leichter und das Ziel kleiner. Auf Breite eins besteht er bei verschiedenen Y-Punkten an allen vier Punkten außerhalb der Y-Ebene (OHR §4.2, [Ü]; dazu passt §3.3 hier). Für Breite ≥ 2 braucht er die Slotrelationen R_* mit dim R_* = 11 − t. Für sie gibt es kein Register. Ohne obere Schranke für s_* schließt der Test nichts aus.

**Genaue Stelle (2b):** Ein Register der ungesättigten Inaktivlagen fehlt, mit t, s_* und den Slotlagen. Das ist dieselbe Hängestelle wie in OHS §7 und OHR §4.4.

## 6. Restregister bei u = 0 (nichtbinäres H6)

| Lage | Stand | Art |
|---|---|---|
| ρ′ = 0, κ₀ = 12, s_* = 0 (gleicher und verschiedener Y-Punkt) | ausgeschlossen (OHS §5) | [H], [N] |
| ρ′ = 0, κ₀ = 12, s_* = 1 (verschiedene Y-Punkte) | **ausgeschlossen (§3)** | [H], [N] |
| ρ′ = 0, κ₀ = 11, ohne Gruppenrelation | offen, gesättigt. Fehlt: Modellaufzählung (§5.2) | [H] |
| ρ′ = 0, κ₀ ≤ 11 mit Gruppenrelation, κ₀ ≤ 10 ohne | offen, ungesättigt (§5.4) | [H] |
| ρ′ = 1, κ₀ ∈ {13, 14} | offen, gesättigt. Fehlt: Stufen A bis C mit Punktrelation (§4.4) | [H] |
| ρ′ = 1, κ₀ = 12 | offen. Ohne Gruppenrelation gesättigt, mit Relation ungesättigt (§4.4) | [H] |
| ρ′ = 1, κ₀ ≤ 11 | offen, ungesättigt | [H] |
| ρ′ ≥ 2 | kommt bei u = 0 nicht vor (§4.1) | [N] |

Masken und Muster aus OBU §6.1 gelten für alle offenen Zeilen weiter. Die Tests dieses Berichts benutzen sie nicht.

## 7. Reproduktion

**[N]** `sh run.sh` im Programmordner. Benötigt python3 (nur Standardbibliothek) und einen C++-Compiler (g++ oder `$CXX`), kein pip. `PIP_TARGET` und `PYTHONPATH` werden gelöscht, Python läuft mit `-I -B`. Höchstens zwei Jobs laufen gleichzeitig.

Schritte:

1. Stufe A, Grenze 12 (C++). Die Träger werden byteweise mit den Referenzen von OHS verglichen.
2. Stufe B/C (Python): Zählungen und SHA-256 der Modelldatei.
3. Budgetzeilen bei u = 0 und der z-Vortest in Python.
4. Brent-Test auf den Modellen mit laufender Nummer ≡ 0 mod 100 (620 Modelle, 117 180 Fälle) gegen `ref/e1.sample.summary.txt`, samt SHA-256 aller sortierten Zeilen. Dazu der Vergleich der z-Vortest-Zählung von C++ und Python.
5. Python-Referenz gegen C++.
6. Die verfälschten Gegenproben (a) bis (d).

`FULL=1 sh run.sh` rechnet zusätzlich alle Modelle in 62 Teilen zu 1000 Modellzeilen, jeder Teil unter zehn Minuten. `ref/e1.summary.txt` stammt aus einem Lauf mit demselben Testcode in anderen Teilen: zuerst vier Teile nach Rest mod 12 bis Index 23 988, die abgebrochen und übernommen wurden, dann 40 Jobs über Indexbereiche, jeder unter zehn Minuten. Die Zusammenfassung sortiert die Zeilen und hängt nicht von der Teilung ab. Geprüft habe ich, dass jedes Paar (Modell, Fall) genau einmal vorkommt (11 701 746 verschiedene). Den Pfad `FULL=1` als Ganzes habe ich nicht laufen lassen. Der Prüfer vergleicht seine Ausgabe selbst mit `ref/`. Die SHA-256 der Referenzen stehen in der README.

**[N]** Probelauf von `taskset -c 0,1 sh run.sh`: Rückgabecode 0, alle Prüfungen bestanden, 490 Sekunden Wandzeit, etwa 12 Minuten Prozessorzeit.

## 8. Offenlegung und Verbrauch

- Gelesen: `CLAUDE.md`, der Auftrag, `versuche/V-OH6ST-h6-saettigt.md`, `versuche/V-OH6UG-h6-ungesaettigt.md` (Kopf) und die Liste von `versuche/`, unter `erkundung/char2-allgemein/`: OHS samt Programmen, OBU, OHR §4, SAT §§1–3 (Anfang), `chatgpt-14-3-h5-ungesaettigt.md` §2, H4S §§2–3, `opus-14-3-h6-budget/src/budget.py` und `t1.py`. `PROTOKOLL.md` (Kopf, §§5 und 11.1), `STATUS.md` (Ende) und `LOG.md` (Ende) habe ich erst nach der Rechnung gelesen, vor dem Commit. Die Gegenlesung `opus-gegenlesung-h4-schluss.md` habe ich nicht gelesen.
- Keine Subagenten. Keine Fremdmodelle.
- Rechenzeit: Volllauf §3.4 etwa 4,8 Kernstunden auf vier Kernen. Jeder der 40 Jobs lief unter zehn Minuten, jeder der vier ersten, abgebrochenen Teile unter 30 Minuten. Dazu kommen Stufe A und B/C (etwa zehn Kernminuten), Stichproben und drei Probeläufe von `run.sh` (je etwa zwölf Kernminuten).
- Projektgedächtnis: nichts geschrieben. Eingeblendet wurde mir nichts dergleichen.
