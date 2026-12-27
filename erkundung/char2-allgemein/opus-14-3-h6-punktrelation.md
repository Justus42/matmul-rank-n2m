Außerhalb der Stufen, ungeprüft, kein Status.

# H6 bei 14.3, u = 0: Punktrelation und K4

Auftrag: `erkundung/char2-allgemein/auftrag-opus-14-3-h6-punktrelation.md`. Programme: Ordner `erkundung/char2-allgemein/opus-14-3-h6-punktrelation/`. Gescheiterte Ansätze: `versuche/V-OH6PR-h6-punktrelation.md`.

Kennzeichnung: **[H]** hergeleitet, **[Ü]** übernommen (mit Quelle), **[N]** nachgerechnet (mit Programm), **[V]** vermutet. Eingänge sind (IH₁₄) und die Berichte zu 14.3. R₂(14) ist kein Eingang. Alle Ausschlüsse gelten relativ zu diesen Eingängen.

Kurznamen (alle unter `erkundung/char2-allgemein/`):

- OUNa = `opus-14-3-h6-u-null-gesaettigt.md` (Lemma P, Hilfssatz 1 nachgeprüft, Lemma S mit Punktrelation)
- OUNb = `opus-14-3-h6-u-null-gesaettigt-b.md` (Lemma R, Lemma V, Vermutung P, Aufzählung κ₀ = 13)
- OHS = `opus-14-3-h6-saettigt.md` (Inaktivmodelle, Struktur von K)
- AGU = `antigravity-14-3-h6-u-eins-zwei.md` (Hilfssätze 1 und 2)

OUNa, OUNb, OHS und AGU sind nicht gegengelesen. Alles, was hier auf ihnen aufbaut, steht unter diesem Vorbehalt.

## 1. Ergebnis

| Teil | Ergebnis | Art |
|---|---|---|
| Vermutung P | **Offen.** Hergeleitet ist sie in einem Teilfall (Satz 1). Ein Gegenbeispiel habe ich nicht gefunden. Die Zufallssuche dafür war aber nicht aussagekräftig (§6). | [H], [N] |
| Lemma L (§3.2) | Das lokale K4-Kriterium aus OUNb Lemma V ist ohne Zusatzannahme notwendig für K4. OUNb leitet es nur bei ρ_in = 0 her. Es gilt auch mit Punktrelation. | [H], [N] |
| Lemma W (§3.3) | Gilt das lokale Kriterium und ist ker T = 0, so ist ρ_in + δ gleich der Dimension des Schnitts dreier Bildräume Im D₀ ∩ Im D₁ ∩ Im D₂ ⊂ F₂^{κ₀}. | [H], [N] |
| Lemma Ü (§4.1) | Überdeckung: Eine Punktrelation in Farbe c_ρ gibt Spaltenvektoren c_i ∈ A der Inaktiven. Jedes Inaktive mit c_i ∉ ⟨q_i⟩ hat in seiner Gruppe der Farbe c′ ein Inaktives m mit c_m außerhalb seiner Geraden, ebenso in Farbe c″. Solche m liegen nur in Gruppen der Farbe c_ρ mit lokaler Relation („Sondergruppen“). | [H] |
| **Satz 1** (§4.2) | In einer gesättigten Lage bei u = 0 mit einer Punktrelation ist K4 verletzt, wenn alle Defektträger (m mit c_m außerhalb der Geraden) in einer Sondergruppe (c_ρ, P₁) liegen und ihre Spalten auf einer Geraden durch P₁. Das deckt dim L_{c_ρ} = 1 ganz ab. | [H], [N] |
| ρ′ = 1, κ₀ = 12 ohne Gruppenrelation (§5) | **Teilweise ausgeschlossen.** Bei j = 14 bleiben genau zwei Fälle: (B) eine Sondergruppe mit dim L_{c_ρ,P₁} = 2, deren Spaltenraum P₁ nicht enthält, und (C) zwei Sondergruppen der Dimension 1, beide mit Defektträgern. In (C) fallen 21 der 189 Geradenlagen. Bei j = 13 kommen die Fälle mit dim L_{c_ρ} = 3 hinzu. | [H], [N] |
| Befund zu den Belegen für Vermutung P (§6.1) | Von den 28 045 Kandidaten in OUNb §4.3 habe ich 2 286 nachgerechnet (s = 0, m = 9 und 10; s = 1, m = 9). **Keiner hat eine Punktrelation in einer Farbe.** Jeder hat eine farbübergreifende Relation, B^E ist also nicht direkt. Jeder verletzt schon das lokale K4-Kriterium. Als Beleg für Vermutung P taugen diese Kandidaten nicht. | [N] |
| ρ′ = 0, κ₀ = 11 ohne Gruppenrelation (§7) | Nicht angegriffen. Satz 1 braucht eine Relation als Hebel, und die gibt es dort nicht. | [H] |
| Ungesättigte Lagen (§5.3) | Satz 1 trägt sie nicht. Der Beweis braucht K = (L₀,0) + (0,L₁) + diag(L₂). | [H] |

## 2. Rahmen

**[Ü]** (OHS §§2–3, OUNb §§2–3.) A = F₂³, die Punkte sind die sieben Vektoren ≠ 0. Jedes Inaktive i hat eine orientierte Gerade ℓ_i = {p_i, q_i, r_i}, r_i = p_i + q_i, und Formalrechte a_i, b_i. Es trägt den Wert a_i in der Gruppe (0, p_i), b_i in (1, q_i) und a_i + b_i in (2, r_i). Ich schreibe pt_c(i) für den Punkt und e_i^{(c)} für den Formalwert von i in Farbe c. F = ⊕_i F_i mit F_i = ⟨a_i, b_i⟩. L_{c,P} ist der Raum der Relationen zwischen den Farbe-c-Werten der Gruppe (c, P), L_c = ⊕_P L_{c,P}. Gesättigt heißt K = ker(F → X_in) = (L₀,0) + (0,L₁) + diag(L₂). n_i ∈ A* sei die Form mit Kern ℓ_i. Die Kreuzklasse von i ist κ_i = q_i⊗x_i. K4: Die κ_i sind modulo B_in unabhängig (gleichwertig zu modulo B^E nach OUNb Lemma R). δ ist der K4-Defekt, ρ_in die Zahl der Relationen von B_in (OUNb Lemma V).

**[Ü]** Bei u = 0 und ρ′ = 1 gilt (AGU Hilfssätze 1 und 2, nachgeprüft in OUNa §2; OUNb Lemma R):

- Die Punktrelation liegt in einer Farbe c_ρ und im In-Teil.
- Sie hat an mindestens sechs Punkten einen Wert w_P ≠ 0.
- dim L_{c_ρ} ≤ 2 bei j = 14 und dim L_{c_ρ} ≤ 2 + [Slot in Farbe c_ρ] ≤ 3 bei j = 13.

**[H] Kongruenz.** Für x ∈ ℓ_i und einen Wert v von i in Farbe c mit x ∉ ⟨pt_c(i)⟩ gilt x⊗v ≡ κ_i modulo B_in. Beispiel: p_i⊗y_i = p_i⊗x_i + p_i⊗(x_i+y_i) ≡ (q_i + r_i)⊗(x_i+y_i) ≡ q_i⊗(x_i+y_i) = q_i⊗x_i + q_i⊗y_i ≡ κ_i. Die übrigen fünf Fälle gehen genauso.

Durch die Farbsymmetrie S₃ sei im Folgenden c_ρ = 0.

## 3. Umformung von K4

### 3.1 Die Abbildungen D_{c,P}

**[H]** Für eine Gruppe (c, P) und Λ ∈ A⊗L_{c,P} sei col_i(Λ) ∈ A die Spalte bei i: Die drei Zeilen von Λ sind Wörter von L_{c,P}, und col_i(Λ) fasst ihre Einträge bei i zusammen. Gleichwertig: Σ_{i∈(c,P)} col_i(Λ)⊗e_i^{(c)} ∈ A⊗K. Wegen n_i(P) = 0 hängt n_i(col_i Λ) nur von Λ modulo P⊗L_{c,P} ab. Setze

    D_{c,P}: (A/P)⊗L_{c,P} → F₂^{(c,P)},  Λ ↦ (n_i(col_i Λ))_i,

und D_c = ⊕_P D_{c,P}: ⊕_P (A/P)⊗L_{c,P} → F₂^{κ₀}. In Koordinaten: Die drei Geraden durch P teilen die Gruppe in Klassen C₁, C₂, C₃. In einer Basis von A/P ist Λ ein Paar (μ₁, μ₂) ∈ L_{c,P}², und D_{c,P}(μ₁, μ₂) ist μ₁ auf C₁, μ₂ auf C₂ und μ₁ + μ₂ auf C₃. „D_{c,P} injektiv“ ist genau die lokale Folgerung aus OUNb Lemma V.

### 3.2 Lemma L: das lokale Kriterium ist notwendig

**[H] Lemma L.** Gilt K4, so ist jedes D_{c,P} injektiv. Eine Annahme über ρ_in braucht es nicht.

*Beweis.* Sei Λ ∈ A⊗L_{c,P} mit D_{c,P}(Λ̄) = 0 und Λ̄ ≠ 0. Dann gilt col_i(Λ) ∈ ℓ_i für alle i der Gruppe, und für mindestens ein i ist col_i(Λ) ∉ ⟨P⟩. In A⊗X_in gilt Σ_i col_i(Λ)⊗v_i = 0 (v_i der Farbe-c-Wert). Schreibe col_i(Λ) = α_i P + β_i t_i mit t_i ∈ ℓ_i \ {P}. Nach der Kongruenz aus §2 folgt Σ_i β_i κ_i ∈ B_in mit β ≠ 0. Das widerspricht K4. ∎

**[N]** `src/lemma_check.py` (Saat 1, 200 000 Zufallslagen): In 112 854 Lagen mit verletztem lokalem Kriterium ist jedes Mal δ ≥ 1.

### 3.3 Lemma W: K4 als Schnitt von drei Bildräumen

**[H] Lemma W.** Sei die Lage gesättigt, ker T = 0, und alle D_{c,P} seien injektiv. Dann gilt

    ρ_in + δ = dim(Im D₀ ∩ Im D₁ ∩ Im D₂).

*Beweis (Skizze).* A⊗K ist das Bild von ⊕_c A⊗L_c unter (Λ₀, Λ₁, Λ₂) ↦ Λ₀^{(0)} + Λ₁^{(1)} + Λ₂^{(2)}. Die Abbildung ist injektiv, weil ker T = 0. Der i-Anteil ist x₀⊗a_i + x₁⊗b_i + x₂⊗(a_i+b_i) mit x_c = col_i(Λ_c). Er liegt genau dann in ℓ_i⊗F_i, wenn n_i(x₀) = n_i(x₁) = n_i(x₂). Also ist S ∩ A⊗K das Urbild von {(d, d, d)}. Modulo R = ⊕ P⊗L_{c,P} bleibt {(Λ̄_c) : D₀Λ̄₀ = D₁Λ̄₁ = D₂Λ̄₂}. Die D_c sind injektiv, also ist das isomorph zu Im D₀ ∩ Im D₁ ∩ Im D₂. Nach OUNb Lemma V(4) ist dim(S ∩ A⊗K) − dim R = ρ_in + δ. ∎

**[N]** `src/lemma_check.py`: In 7 469 Zufallslagen mit lokalem Kriterium und ker T = 0 stimmen beide Seiten überein. 32 davon haben ρ_in + δ ≥ 1.

Bei ρ_in = 0 heißt Lemma W: K4 gilt genau dann, wenn das lokale Kriterium gilt und die drei Bildräume sich nur in 0 schneiden. Beides hängt nur von den Geraden und den lokalen Codes ab.

### 3.4 Die Punktrelation in Spaltenform

**[H]** (Wie im Teilbeweis OUNb §5.2 und in OUNa Lemma P.) Die Punktrelation in Farbe 0 sei Σ_P P⊗w_P = 0 mit w_P = Σ_{i∈S_P} x_i, S_P ⊂ (0, P), S = ⊔ S_P. Der Tensor T_rel = Σ_{i∈S} p_i⊗a_i liegt in A⊗K. In der gesättigten Form zerlegt er sich als

    T_rel = Λ₀^{(0)} + ι^{(1)} + ι^{(2)},  ι ∈ A⊗(L₁ ∩ L₂),  Λ₀ ∈ A⊗L₀.

Setze c_i = col_i(ι) ∈ A. Dann ist col_i(Λ₀) = c_i + p_i·[i ∈ S], und d_i := n_i(c_i) ist der gemeinsame D-Wert in allen drei Farben.

- **Sondergruppen:** Gruppen (0, P) mit L_{0,P} ≠ 0. Es gibt höchstens dim L₀ Stück, also höchstens 2 (j = 14) bzw. 3 (j = 13).
- In einer Gruppe (0, P), die keine Sondergruppe ist, ist Λ₀ dort null. Also gilt c_i = P für i ∈ S_P und c_i = 0 für die übrigen Mitglieder.
- **Defektträger:** Inaktive m mit c_m ∉ ℓ_m, also d_m = 1. Für sie ist col_m(Λ₀) ∉ ℓ_m, also nicht null. Defektträger liegen daher nur in Sondergruppen.

**[H] Fall ohne Defektträger** (das ist der Fall d = 0 aus OUNb §5.2, hier über Lemma L). Ist d = 0, so ist ῑ in jeder Gruppe der Farben 1 und 2 im Kern von D. Nach Lemma L gilt dann c_i ∈ ⟨q_i⟩ ∩ ⟨r_i⟩ = 0 für alle i. Also ist Λ₀ = Σ_{i∈S} p_i⊗e_i, und jedes 1_{S_P} liegt in L_{0,P}. Dann ist w_P = 0 für alle P, und die Relation ist keine Punktrelation. Mit K4 gibt es also mindestens einen Defektträger.

## 4. Überdeckung und Satz 1

### 4.1 Lemma Ü

**[H] Lemma Ü.** Es gelte K4. Ist c_i ∉ ⟨q_i⟩, so enthält die Gruppe (1, q_i) einen Defektträger m mit q_m = q_i. Ist c_i ∉ ⟨r_i⟩, so enthält (2, r_i) einen Defektträger m′ mit r_{m′} = r_i.

*Beweis.* ι eingeschränkt auf (1, q_i) liegt in A⊗L_{1,q_i}, und seine Reduktion modulo q_i ist wegen der Spalte c_i nicht null. Nach Lemma L ist sein D-Bild nicht null. Dieses Bild ist (n_m(c_m))_m. Farbe 2 geht genauso. ∎

**[H] Anwendung.** Ein Relationspunkt P (w_P ≠ 0), der keine Sondergruppe trägt, hat ein i ∈ S_P mit c_i = p_i = P. Es ist p_i ∉ ⟨q_i⟩ und p_i ∉ ⟨r_i⟩. Also braucht i einen Defektträger mit gleichem Farbe-1-Punkt und einen mit gleichem Farbe-2-Punkt. Defektträger m haben p_m in einer Sondergruppe und c_m ∉ ℓ_m.

**[H] Zählung.** Relationspunkte gibt es mindestens sechs (§2), Sondergruppen höchstens dim L₀ ≤ 3. Also gibt es mindestens 6 − |Σ| ≥ 3 Relationspunkte ohne Sondergruppe. Dabei ist Σ die Menge der Sonderpunkte.

### 4.2 Satz 1

**[H] Satz 1.** Sei die Lage bei u = 0 gesättigt, ρ′ = 1, und die Punktrelation liege in Farbe c_ρ. Liegen alle Defektträger in einer Sondergruppe (c_ρ, P₁) und liegen ihre Spalten c_m auf einer Geraden ℓ_a durch P₁, so ist K4 verletzt.

*Beweis.* Angenommen, K4 gilt. Ein Defektträger m liegt auf einer Geraden durch P₁ und hat c_m ∈ ℓ_a \ ℓ_m. Also ist ℓ_m ≠ ℓ_a, und {q_m, r_m} liegt in der Vereinigung der beiden anderen Geraden durch P₁, ohne P₁. Sei i ein Relations-Inaktives mit c_i = p_i, außerhalb der Sondergruppen. Nach Lemma Ü ist q_i = q_m und r_i = r_{m′} für Defektträger m, m′. Liegen q_i und r_i auf derselben Geraden durch P₁, so ist p_i = P₁, ein Sonderpunkt. Sonst ist p_i = q_i + r_i ein Punkt von ℓ_a \ {P₁}: Die drei Geraden durch P₁ entsprechen den drei Elementen ≠ 0 von A/P₁, und diese summieren sich zu null. Liegen q_i und r_i auf den beiden anderen Geraden, so liegt q_i + r_i in der Klasse von ℓ_a. Es gibt also höchstens zwei Relationspunkte ohne Sondergruppe. Nach §4.1 sind es aber mindestens drei. Widerspruch. ∎

**[N]** `src/twolines.py` zählt die erreichbaren Punkte p_i ohne Sondergruppe für alle Lagen von (P₁, ℓ_a) aus: höchstens 2 (`ref/twolines.txt`, Fall A).

**[H] Folgerung.** Bei dim L_{c_ρ} = 1 gibt es nur eine Sondergruppe. Ihr Code ist ⟨λ⟩, also ist col_m(Λ₀) = λ_m·a und c_m ∈ ⟨a, P₁⟩ =: ℓ_a. Satz 1 greift. Allgemein greift er, wenn alle Defektträger in einer Sondergruppe liegen, deren Spaltenraum U (der Spalten von Λ₀ dort) die Bedingung dim(U + ⟨P₁⟩) ≤ 2 erfüllt. Dann ist c_m ∈ U + ⟨P₁⟩, und diese Summe ist eine Gerade durch P₁ (dim = 1 heißt U ⊂ ⟨P₁⟩, und dann gibt es keine Defektträger).

Satz 1 braucht ker T = 0 nicht, auch κ₀ nicht. Er braucht die gesättigte Form von K, Lemma L, Hilfssatz 2 (sechs Relationspunkte) und die Schranke aus Hilfssatz 1 (höchstens drei Sondergruppen).

## 5. Folgerung für ρ′ = 1, κ₀ = 12 ohne Gruppenrelation

### 5.1 j = 14

**[H]** Nach §2 ist dim L₀ ≤ 2. Bei dim L₀ = 0 gibt es keinen Defektträger (§3.4), die Lage fällt. Es bleiben:

| Fall | Beschreibung | Stand |
|---|---|---|
| dim L₀ = 1 | eine Sondergruppe, Code der Dimension 1 | **ausgeschlossen** (Satz 1) |
| dim L₀ = 2, eine Sondergruppe, P₁ ∈ U oder dim U ≤ 1 | Spalten auf einer Geraden durch P₁ | **ausgeschlossen** (Satz 1) |
| dim L₀ = 2, zwei Sondergruppen, Defektträger nur in einer | wie Satz 1 | **ausgeschlossen** (Satz 1) |
| **(B)** dim L₀ = 2, eine Sondergruppe, dim U = 2, P₁ ∉ U | Defektträger können auf allen drei Geraden durch P₁ liegen. Erreichbar sind dann bis zu sechs Punkte ohne Sondergruppe (`twolines.py`, Fall B). | **offen** |
| **(C)** zwei Sondergruppen der Dimension 1 bei P₁, P₂, beide mit Defektträgern | Spalten auf ℓ_{a1} durch P₁ und auf ℓ_{a2} durch P₂. Ist ℓ_{a1} = ℓ_{a2} = P₁P₂ (21 der 189 Lagen), so ist nur ein Punkt erreichbar, gebraucht werden vier: **ausgeschlossen**. In den übrigen 168 Lagen sind fünf Punkte erreichbar (`twolines.py`, Fall C). | **offen** bis auf die 21 Lagen |

### 5.2 j = 13 (nur bei verschiedenen Y-Punkten)

**[H]** dim L₀ ≤ 3, Σ_c dim L_c = 11. Satz 1 schließt jede Lage aus, in der alle Defektträger in einer Sondergruppe mit dim(U + ⟨P₁⟩) ≤ 2 liegen. Offen bleiben die Fälle (B) und (C) wie oben, dazu (C) mit Codedimensionen (1, 2) oder (2, 1) und drei Sondergruppen der Dimension 1 mit Defektträgern in mindestens zwei davon.

### 5.3 Was Satz 1 nicht trägt

- **Ungesättigte Lagen:** Dort ist K größer als (L₀,0) + (0,L₁) + diag(L₂), und die Zerlegung von §3.4 fehlt. Lemma L gilt dort zwar weiter (sein Beweis braucht nur Λ^{(c)} ∈ A⊗K), Lemma Ü aber nicht.
- **u = 1, 2:** Satz 1 benutzt u nur über Hilfssatz 1 und 2 und Lemma R. AGU gibt die Hilfssätze für alle u an. Ob Lemma R und die Schranke dim L_{c_ρ} ≤ 3 bei u = 1, 2 so gelten, habe ich nicht geprüft.

**Genaue Stelle:** ρ′ = 1, κ₀ = 12, ker T = 0, gesättigt, j = 14: Fälle (B) und (C) ohne die 21 Lagen; j = 13: dazu die Fälle mit dim L₀ = 3. Für einen Ausschluss bräuchte man dort mehr als Lemma Ü: etwa die Budgetschranke Σ_{c,Q} rank(ι|_{(c,Q)}) ≤ Σ_c dim L_c zusammen mit „Rang r braucht mindestens 2r Mitglieder“ (Lemma L). Das ist eine endliche Aufzählung über die Defektträger und die Relations-Inaktiven. Ich habe sie nicht geschrieben.

## 6. Zu Vermutung P

### 6.1 Die Belege aus OUNb

**[N]** (`run.sh` Schritt 3, `src/k13_reanalyse.py`.) Eine Kopie von `stage_bc13.py` aus OUNb mit einer zusätzlichen Ausgabezeile schreibt alle Kandidaten aus, die dort als „genau eine Relation, K4 verletzt“ zählen. Die Statistik der Kopie ist byteweise gleich mit `ref/m13_0_9.err`, `ref/m13_0_10.err` und `ref/m13_1_9.err` von OUNb. Die Nachrechnung bildet die Werte in X_in mit einer kanonischen Normalform und zählt Relationen je Farbe getrennt:

| s, m | Kandidaten | Punktrelation in einer Farbe | farbübergreifende Relation | δ | lokales Kriterium verletzt |
|---|---:|---:|---:|---|---:|
| 0, 9 | 114 | **0** | 114 | 1: 114 | 114 |
| 0, 10 | 222 | **0** | 222 | 1: 114, 2: 108 | 222 |
| 1, 9 | 1 950 | **0** | 1 950 | 1: 162, 2: 1 535, 3: 253 | 1 950 |

`stage_bc13.py` prüft nur die Gesamtzahl der Relationen von B_in (`R.r != bprime - RHO`). Eine farbübergreifende Relation besteht diese Prüfung. In allen drei Läufen sind die Kandidaten mit „Relation“ in Wahrheit Lagen, in denen B^E nicht direkt ist. Eine Punktrelation in einer Farbe kommt dort gar nicht vor. Das passt zu OUNa §3.3: In der Probe ohne Filter hatte bei j = 14 kein Kandidat eine Punktrelation. Der Ausschluss von κ₀ = 13 in OUNb ändert sich dadurch nicht: Jeder dieser Kandidaten verletzt K4, und die Direktheit ist ein weiterer Eingang. Als Beleg für Vermutung P taugen diese Kandidaten aber nicht.

Nachgerechnet sind 2 286 der 28 045 Kandidaten. Die übrigen 25 759 (s = 1, m = 10 und 11) nicht. Den Lauf s = 1, m = 9 gibt es mit `FULL=1` (siehe §9).

**[N] Nebenbefund zur Reduktion.** `stage_bc13.py` reduziert modulo K mit `K.red`. Diese Funktion bricht ab, sobald das höchste Bit kein Pivot ist. Sie liefert also keine Normalform: Bei s = 0, m = 9 weichen 114 von 4 446 berechneten Werten von der kanonischen Form ab. Gerechnet wird danach mit diesen Vertretern ohne K. Eine Kopie mit kanonischer Reduktion (`run.sh` Schritt 4) gibt bei s = 0, m = 9 dieselbe Statistik wie das Original. Für die übrigen Läufe von OUNb habe ich das nicht geprüft.

### 6.2 Stand

**[H]** Vermutung P folgt, wenn alle Defektträger in einer Sondergruppe liegen und ihre Spalten auf einer Geraden durch deren Punkt (Satz 1, §3.4 für den Fall ohne Defektträger). In dieser Form braucht der Beweis Hilfssatz 1 und 2. Eine Fassung ohne diese Eingänge („jede gesättigte Lage mit genau einer Punktrelation verletzt K4“) habe ich weder hergeleitet noch durch ein Gegenbeispiel entkräftet.

**[V]** Lemma W legt nahe, dass Vermutung P allgemein nicht allein aus der linearen Algebra folgt. Drei Bildräume der Dimensionen 2 dim L_c in F₂^{κ₀} können sich in einem eindimensionalen Raum schneiden. Ein Beweis muss also die Geometrie der Defektträger benutzen, wie Satz 1.

**[N]** Zufallssuche nach Gegenbeispielen (verworfen, siehe Ablage): Die Erzeuger trafen fast nie Lagen, die zugleich keinen Nullwert haben, f₁ erfüllen und das lokale Kriterium erfüllen, und nie eine echte Punktrelation. Sie sagt nichts.

## 7. ρ′ = 0, κ₀ = 11 ohne Gruppenrelation

**[H]** Die Hebel von §4 brauchen eine Relation: Ohne Punktrelation gibt es keine Spalten c_i und keine Defektträger. Lemma W gibt dort nur die Umformung „K4 ⟺ lokales Kriterium und Im D₀ ∩ Im D₁ ∩ Im D₂ = 0“. Das ist eine Bedingung an die Geraden und lokalen Codes allein, also genau das, was die Modellaufzählung prüft. Die Zahl der Modelle sinkt dadurch nicht. Ein Strukturargument habe ich nicht gefunden. Die Lage bleibt wie in OUNb §3.4.

## 8. Restregister bei u = 0 (nichtbinäres H6)

| Lage | Stand | Art |
|---|---|---|
| ρ′ = 0, κ₀ = 12 | ausgeschlossen (OHS §5, OUR §3) | [Ü] |
| ρ′ = 0, κ₀ = 11 ohne Gruppenrelation | offen, gesättigt (OUNb §3.4, unverändert) | [Ü] |
| ρ′ = 0, κ₀ ≤ 11 mit Gruppenrelation, κ₀ ≤ 10 ohne | offen, ungesättigt (unverändert) | [Ü] |
| ρ′ = 1, κ₀ ∈ {13, 14} | ausgeschlossen (OUNa §§3–4, OUNb §4) | [Ü] |
| ρ′ = 1, κ₀ = 12 ohne Gruppenrelation | **teilweise ausgeschlossen (§5).** Offen bei j = 14: (B) und (C) ohne die 21 Lagen. Offen bei j = 13: dieselben Fälle und die mit dim L_{c_ρ} = 3. | [H], [N] |
| ρ′ = 1, κ₀ = 12 mit Gruppenrelation, κ₀ ≤ 11 | offen, ungesättigt (unverändert) | [Ü] |
| ρ′ ≥ 2 | kommt bei u = 0 nicht vor (OUR §4.1) | [Ü] |

## 9. Reproduktion

**[N]** `sh run.sh` im Programmordner. Benötigt python3 (nur Standardbibliothek), einen C++-Compiler (g++ oder `$CXX`), sed, cmp und grep, kein pip. `PIP_TARGET` und `PYTHONPATH` werden gelöscht, Python läuft mit `-I -B`. Höchstens zwei Jobs laufen gleichzeitig. Geschrieben wird nur in `OUT` (Vorgabe `mktemp -d`). Das Skript liest Programme aus dem Nachbarordner `opus-14-3-h6-u-null-gesaettigt-b/` (`stage_a.cpp`, `stage_bc13.py`, `common.py`, Referenzen) und ändert dort nichts.

Schritte:

1. `twolines.py`: der Punkt-Geraden-Schritt von Satz 1 und die Zählung für (B) und (C), gegen `ref/twolines.txt`.
2. `lemma_check.py 1 200000`: Lemma L und W auf Zufallslagen, dazu eine Positivkontrolle (sieben Inaktive, die Ebenensummen der Farbe-0-Werte in K, also genau eine Punktrelation in Farbe 0; das Programm meldet Profil [1, 0, 0]). Gegen `ref/lemma_check.txt`.
3. Stufe A (C++), dann die Kopie von `stage_bc13.py` mit Ausgabezeile für s = 0, m = 9 und 10. Die Statistik muss byteweise gleich der Referenz von OUNb sein. Danach folgt `k13_reanalyse.py` gegen `ref/reanalyse_0_*.txt`. Mit `FULL=1` zusätzlich s = 1, m = 9 gegen `ref/reanalyse_1_9.txt`.
4. Kopie mit kanonischer Reduktion, s = 0, m = 9: Die Statistik muss gleich der des Originals sein.
5. Verfälschte Gegenproben:
   - (a) Behauptung: „Jeder Kandidat mit einer Relation hat eine Punktrelation in einer Farbe.“ Die Nachrechnung findet 114 Gegenbeispiele, die Behauptung ist widerlegt. Die Prüfung je Farbe meldet also nicht jede Relation als Punktrelation. Dass sie eine echte Punktrelation erkennt, zeigt die Positivkontrolle in Schritt 2.
   - (b) Behauptung: „Auch ohne die Annahme von Satz 1 (Defektträger auf allen drei Geraden) sind höchstens zwei Punkte erreichbar.“ `twolines.py` meldet sechs, die Behauptung ist widerlegt. Die Schranke 2 in Satz 1 ist also nicht leer wahr.
   - (c) Eine verfälschte Referenz wird von `cmp` erkannt.

Der Prüfer vergleicht seine Ausgaben selbst mit `ref/`. Die SHA-256 der Referenzen stehen in `ref/SHA256SUMS`.

**[N]** Probelauf `taskset -c 0,1 sh run.sh`: Rückgabecode 0, alle Prüfungen bestanden, 317 Sekunden Wandzeit. Den Pfad `FULL=1` habe ich nicht als Ganzes laufen lassen. Seine Referenz `ref/reanalyse_1_9.txt` stammt aus einem Einzellauf derselben Kopie von `stage_bc13.py` (Statistik byteweise gleich `ref/m13_1_9.err` von OUNb, etwa 17 Minuten auf einem Kern) und aus `k13_reanalyse.py`.

## 10. Offenlegung und Verbrauch

- Gelesen: `CLAUDE.md`, der Auftrag, `versuche/V-OH6UN-h6-u-null-gesaettigt.md`, `versuche/V-OH6UNG-h6-u-null-gesaettigt.md`, die Liste von `versuche/`, OUNa und OUNb ganz, OHS §§1–4, AGU (die Stellen zu den Hilfssätzen 1 und 2 und Satz 2 (1)), `stage_bc13.py`, `model.py`, `common.py`, `run.sh` und `README.md` aus dem Ordner von OUNb. `PROTOKOLL.md` habe ich nur in Teilen gelesen (Kopf, Abschnitte 5 und 11.1), `STATUS.md` nur das Ende, `LOG.md` nicht. Der Auftrag liegt außerhalb der Stufen.
- Keine Subagenten. Keine Fremdmodelle.
- Rechenzeit: etwa 1,5 Kernstunden. Davon entfallen etwa 40 Kernminuten auf die Läufe von `stage_bc13.py` und seinen Kopien (s = 0, m = 9 und 10; s = 1, m = 9), etwa 25 Minuten auf zwei versehentlich gleichzeitig gestartete und abgebrochene Läufe s = 1, m = 9 sowie den Rest auf Zufallssuchen und den Probelauf. Jeder Rechenblock lag unter 30 Minuten.
- Projektgedächtnis: nichts geschrieben. Eingeblendet wurde mir nichts dergleichen.
