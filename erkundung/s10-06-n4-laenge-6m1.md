# S10-06: ⟨4,2,m⟩ bei Länge 6m + 1 für m = 4 und m = 5 (Frage 3 der Stufe 10)

> **Hinweis vorab.** Diese Datei setzt keinen Status und enthält kein Prüfurteil. Nichts hier hat einen Status über „behauptet“. Die Rechnungen sind von Hand und mit zwei kleinen Programmen gemacht; das ist keine Prüfung nach Abschnitt 5 des Protokolls. Kein Lean, keine Datei unter `lean/` geändert, kein Lean-Bau. Es wurde kein Verfahren gesucht.

- Auftrag: S10-06, Stufe 10, Runde 2, Frage 3 (eine der zwei unabhängigen Rechnungen). Grundlage: `main` bei `ce0c348`.
- Gelesen: `CLAUDE.md`; `PROTOKOLL.md` (Kopf, Abschnitte 1 bis 3 in Auszügen, Stufe 10, Abschnitte 5 und 6); `STATUS.md`; `LOG.md` ab dem Eintrag „Fremdmodell-Anfrage außerhalb der Stufen: Fragen zur Erweiterung“ (29.11.2026) bis zum Ende; `versuche/README.md` und die Dateiliste von `versuche/` (keine Datei zu ⟨4,2,m⟩ bei Länge 6m + 1, zu Z_2 oder zu K″ für n = 4); `erkundung/s3-01-restfaelle-425.md` ganz, `erkundung/s3-02-restfaelle-425.md` Abschnitte 1 und 2; `lean/prosa/yang_n4.md` ganz; `lean/prosa/s8_familie_bauplan.md` Glieder 0-c bis 7 (Muster für n = 3); `erkundung/s10-01-lemma-ungleichung.md` Abschnitte 0, 1, 2.1 bis 2.2 (Anfang), 5 und 6; aus `erkundung/gemini-frage/` die Auszüge `antwort/schritt-5.txt` (Zeilen 60 bis 140), `schritt-6.txt` (Zeilen 280 bis 330) und `schritt-7.txt` (Zeilen 1 bis 100), nur für die Definitionen; aus `lean/YangBounds/` die Satznamen und Aussagen von `SatzA444.satzA_inequalities` und die Definitionen `J`, `Kbar`, `Fq`, `Lq`, `Hq` in `YangN4Haupt.lean`.
- **Offenlegung.** (1) Beim Suchen nach den Definitionen mit `grep` habe ich in der Trefferliste zwei Absätze aus `erkundung/gemini-frage/openrouter/antwort-sol.md` gesehen (das Urteil von Sol zu σ∘δ_1, zum Kern von δ_1 und zu „δ_1(Z_2)“). Die Datei selbst habe ich nicht geöffnet. Den Logbucheintrag vom 30.11.2026 mit der Zusammenfassung dieser Antwort habe ich gelesen, weil der Auftrag das Logbuch nennt. Meine Rechnung in Abschnitt 2 ist davon unabhängig gemacht; wo sie zum selben Ergebnis kommt, sage ich es. (2) Von `erkundung/s10-03-pruefbericht.md` habe ich nur die Abschnitte 1 und 2 (Offenlegung des Prüfers) gelesen, nicht sein Urteil. (3) Eingeblendet waren mir der Index des Projektgedächtnisses und die Einzeleinträge `verfahren-datenformat`, `pruefer-python-s1-07`, `pruefer-rust`, `pruefer-abgleich-s1-20`. Benutzt habe ich daraus nur das Datenformat der Verfahren (steht auch in `verfahren/README.md`). (4) Keine Datei, kein Zweig und kein Pull Request mit S10-05 oder s10-05 im Namen gesehen oder geöffnet.
- Keine Subagenten, kein Fremdmodell, kein Abruf aus dem Netz. Zwei Programme unter `erkundung/s10-06/` (zusammen etwa 2 Sekunden).

**Kennzeichen.** **[H]** von Hand nachgerechnet; **[R]** mit `erkundung/s10-06/gegenprobe.py` an echten Verfahren nachgerechnet; **[Z]** reine Zahlenrechnung mit `erkundung/s10-06/restfaelle.py`; **[Ü]** übernommen, hier nicht nachgerechnet; **[O]** offen, weder hergeleitet noch ausgeschlossen.

---

## 0. Ergebnis in Kürze

1. **Die Schranke mit Z_2 folgt** [H, R]: dim K″ + 6·dim J ≤ 4·dim K′ + dim Z_2 für jedes Verfahren für ⟨4,2,m⟩ mit (SC), jede Länge, jeden Körper. Gebraucht werden nur (SC) und die Brent-Gruppe a_i·J ⊆ K′. Z_2 ist wohldefiniert, sobald die Normalform (SC) gewählt ist. Es ist genau das Bild von ker H (Yangs schiefe Erweiterung) unter f_0, also **dim Z_2 = 3m − rk H** (Abschnitt 2.3). Der Ausdruck „δ_1(Z_2)“ aus der Fremdprosa ist so nicht definiert (Abschnitt 2.5).
2. **Neue untere Schranke** [H, R]: dim K″ ≥ r − m − rk L, weil K″ ⊇ K′ ⊕ Θ(J⁴_0). Zusammen mit der Schranke mit Z_2 ergibt sich daraus genau Yangs Gleichung (2) zurück. Die Schranke mit Z_2 enthält also als Zahlenungleichung nichts über Yang hinaus. Sie legt nur fest, wo dim K″ im Restfall liegen kann.
3. **Restfälle** [H, Z]: m = 4, Länge 25: **4 Fälle**, (ρ; rk L, rk H) = (3;3,6), (3;4,7), (3;5,7), (3;5,8). m = 5, Länge 31: **7 Fälle**, (3;3,6), (3;4,7), (3;5,7), (3;5,8), (3;6,8), (3;6,9), (4;6,9). Gleiche Listen wie in S3-01 und S3-02, hier mit eigenem Programm.
4. **(a)** dim Z_2 ≤ 2m − 4 gilt genau dann, wenn rk H = m + 4. Das ist nur in **einem** Fall für m = 4, nämlich (3;5,8), und in **zwei** Fällen für m = 5, nämlich (3;6,9) und (4;6,9), erzwungen. In allen anderen Fällen ist dim Z_2 durch den Fall festgelegt und größer als 2m − 4. Für dim K″ gilt: In den Fällen mit rk L ≤ m ist dim K″ = 4m sogar **unmöglich** (dim K″ ist dort auf 4m + 1 bis 4m + 3 festgelegt). In den Fällen (3;5,7) bei m = 4 und (3;6,8) bei m = 5 ist dim K″ ∈ {4m, 4m + 1} offen.
5. **(b)** In keinem Fall hergeleitet [O]. Der Mechanismus aus dem Beweis für n = 3 (Glieder 5 und 6 des Familienbauplans) **trägt nicht**: Er erzeugt höchstens einen Unterraum der Dimension 6·dim D von J⁴_0, und in den drei Fällen mit (a) ist dim D ≤ 1, aber dim J⁴_0 = 2m − 1 ∈ {7, 9} [H].
6. **(c)** In keinem Fall hergeleitet und in keinem ausgeschlossen [O]. Yangs Größen geben nur obere Schranken für die Ränge rk(ℓ·) auf J. Für (c) bräuchte man eine untere Aussage, etwa ein ℓ mit rk F_ℓ ≤ (m − 1)/2.
7. **Gegenprobe m = 4: Der Weg führt in keinem der vier Restfälle zum Widerspruch.** In (3;3,6) und (3;4,7) endet er bei (a), weil dim K″ = 18 bzw. 17 > 16 erzwungen ist. In (3;5,7) endet er bei (a), weil offen bleibt, ob dim K″ = 16 oder 17 ist. In (3;5,8) gilt (a), aber (b) und (c) lassen sich nicht herleiten. Der Weg ersetzt den Beweis zu B-034 also mit dem, was vorliegt, in keinem Fall. **Das ist der Hauptbefund.**

---

## 1. Lage und Bezeichnungen (n = 4)

### 1.1 Verfahren und Normalform

K ist ein Körper, m ≥ 1, r ≥ 0. Ein Verfahren der Länge r für ⟨4,2,m⟩ besteht aus Linearformen α_t auf K^{4×2}, β_t auf K^{2×m} und C_t ∈ K^{4×m} (t = 1, …, r) mit AB = Σ_t α_t(A)·β_t(B)·C_t. Vektoren in K^r werden punktweise multipliziert.

- **(SC)** α_t(e_00) = 1 für alle t. Erreichbar aus Yangs (N1) (α_t(e_00) ≠ 0) durch Skalieren α_t ↦ α_t/λ_t, β_t ↦ λ_t·β_t mit λ_t = α_t(e_00). **Yangs Objekte ändern sich dabei nicht** [H]: f_i(x)(t) = α_t(e_i0)·β_t(x) ist invariant, W ebenso, also auch J = f_0(U), ker W, Q, F_i, L, H. Damit gelten Yangs Ungleichungen (Abschnitt 3) unverändert für die Größen dieses Abschnitts.
- **(SN2)** = Yangs (N2): für x ≠ 0 sind f_0(x), …, f_3(x) linear unabhängig. **(FE)** wie in `erkundung/s10-01-lemma-ungleichung.md` 1.2, mit ξ(t) = (a_1(t), a_2(t), a_3(t)).
- Dass (SC), (SN2) und (FE) für n = 4 zugleich erreichbar sind (Gegenstück zu Glied 1a des Familienbauplans), nehme ich an [Ü/O]. Für n = 3 gibt es dafür den Lean-Satz `frame`; für n = 4 habe ich kein Gegenstück gefunden. Abschnitte 2 und 3 brauchen (FE) nicht.

### 1.2 Vektoren und Räume

| Zeichen | Bedeutung |
|---|---|
| a_i, b_i (i = 0, …, 3) | a_i(t) = α_t(e_i0), b_i(t) = α_t(e_i1); unter (SC) ist a_0 = 1 |
| p_k, q_k (k = 1, …, m) | p_k(t) = β_t(e_0k), q_k(t) = β_t(e_1k) |
| c_i, ω_ij | c_i = b_i − a_i·b_0 (i = 1, 2, 3); ω_ij = a_i·b_j − a_j·b_i (1 ≤ i < j ≤ 3) |
| W, **K′** | W : K^r → K^{4×m}, W(v) = Σ_t v(t)·C_t; K′ = ker W |
| **J** | span{q_1, …, q_m} = f_0(U), U = {x ∈ K^{2×m} : Zeile 0 von x ist 0} |
| Q | K′/J (Yangs Q) |
| **K″** | K′ + a_1·K′ + a_2·K′ + a_3·K′ |
| σ | σ : (K′)⁴ → K^r, (x_0, …, x_3) ↦ x_0 + a_1x_1 + a_2x_2 + a_3x_3; Bild K″ |
| δ_1 | δ_1 : J⁶ → (K′)⁴, (h_01, h_02, h_03, h_12, h_13, h_23) ↦ (a_1h_01 + a_2h_02 + a_3h_03, −h_01 + a_2h_12 + a_3h_13, −h_02 − a_1h_12 + a_3h_23, −h_03 − a_1h_13 − a_2h_23) |
| **Z_2** | {(h_12, h_13, h_23) ∈ J³ : a_2h_12 + a_3h_13 ∈ J, −a_1h_12 + a_3h_23 ∈ J, −a_1h_13 − a_2h_23 ∈ J} |
| H(z) (als Vektoren) | für z = (z_12, z_13, z_23): H(z) := (a_2z_12 + a_3z_13, −a_1z_12 + a_3z_23, −a_1z_13 − a_2z_23) ∈ (K^r)³ |
| **J⁴_0**, Θ | J⁴_0 = {(j_0, …, j_3) ∈ J⁴ : j_0 + Σ a_ij_i = 0}; Θ(j) = Σ_{i=0}^{3} b_i·j_i |
| ker L (in J-Form) | {g ∈ J³ : a_1g_1 + a_2g_2 + a_3g_3 ∈ J}; g ↦ (−Σa_ig_i, g_1, g_2, g_3) ist ein Isomorphismus ker L → J⁴_0 |
| **D** | {g ∈ J : a_i·g ∈ J für i = 1, 2, 3} = f_0(N) mit N = ∩_i ker F_i (Yangs gemeinsamer Kern) |
| D_2 | {g ∈ D : a_i·g ∈ D für i = 1, 2, 3} |
| Kos(D) | {(a_3w, −a_2w, a_1w) : w ∈ D} ⊆ J³ |
| ℓ_γ, F_γ | ℓ_γ = γ_1a_1 + γ_2a_2 + γ_3a_3 für γ ∈ K³ ∖ 0; F_γ : J → Q, v ↦ [ℓ_γ·v] = Σγ_iF_i |
| **V_1(γ)** | {v ∈ J : ℓ_γ·v ∈ J, ℓ_γ²·v ∈ J} (die Menge aus Frage (c)) |

Yangs Invarianten (`lean/prosa/yang_n4.md`): q = dim Q, ρ = max_γ rk F_γ, rk L, rk H, s aus Lemma 13′.

### 1.3 Grundtatsachen für n = 4 [H]

Alle wörtlich wie G1 bis G4 in `erkundung/s10-01-lemma-ungleichung.md` 1.4 mit i ∈ {0, …, 3}; ich habe jede für n = 4 neu nachgerechnet:

- **G2.** W(a_i·q_k) = 0, W(b_i·p_k) = 0, W(a_i·p_k) = W(b_i·q_k) = e_ik ∈ K^{4×m}.
- **G3.** dim J = m; W surjektiv, dim K′ = r − 4m; J ⊆ K′, a_i·J ⊆ K′; **(v)** sind j_0, …, j_3 ∈ J und Σ b_i·j_i ∈ K′, dann sind alle j_i = 0 (W(Σb_ij_i) = Σ y_ik e_ik).
- **G4.** Für j = Σ y_kq_k und π(j) = Σ y_kp_k: κ(j) := π(j) − b_0·j ∈ K′, und **(C′)** c_i·j − a_i·κ(j) ∈ K′, i = 1, 2, 3.
- **G8 (folgt aus G4).** c_i·J ⊆ K″ und ω_ij·J ⊆ K″. *Rechnung:* c_ij ≡ a_iκ(j) mod K′, also c_ij ∈ K′ + a_iK′. ω_ij·j = a_i(c_j + a_jb_0)j − a_j(c_i + a_ib_0)j = a_i·c_jj − a_j·c_ij ≡ a_ia_jκ(j) − a_ja_iκ(j) = 0 modulo K′ + a_iK′ + a_jK′.
- **G9.** K^r = K″ + b_0·K′, also dim K″ ≥ r − dim K′ = 4m. *Rechnung:* K^r = K′ + Σ_{i,k} K·b_iq_k (wie G3 (iv)). b_0q_k ∈ b_0K′. Für i ≥ 1 ist b_iq_k = c_iq_k + b_0·(a_iq_k) mit c_iq_k ∈ K″ (G8) und a_iq_k ∈ K′.
- **Folgerung 7 (Yang)** [Ü, Lean `YangN4Haupt`]: unter (SN2) ist (γ_0 + ℓ_γ)·v ≠ 0 für v ∈ J ∖ 0 und (γ_0, γ) ≠ 0. **Lemma 9** [Ü, Lean `lemma9`, K algebraisch abgeschlossen]: kein Unterraum S ⊆ J, S ≠ 0, mit a_i·S ⊆ S für ein i ≥ 1.

---

## 2. Die Schranke mit Z_2, Schritt für Schritt

**Behauptung (★)_4.** Für jedes Verfahren der Länge r für ⟨4,2,m⟩ über K mit (SC) gilt dim K″ + 6·dim J ≤ 4·dim K′ + dim Z_2, also dim K″ ≤ 4r − 22m + dim Z_2.

### 2.1 Die Schritte

| Schritt | Aussage | Grund | folgt? |
|---|---|---|---|
| Z1 | σ ist linear mit Bild K″, also dim K″ = 4·dim K′ − dim ker σ | Definition von K″, a_0 = 1 (SC), Rangsatz | ja [H] |
| Z2 | δ_1 bildet J⁶ in (K′)⁴ ab | J ⊆ K′ und a_iJ ⊆ K′ (G3) | ja [H] |
| Z3 | σ ∘ δ_1 = 0 | Ausmultiplizieren: die h_0i-Terme heben sich paarweise weg (a_ih_0i − a_ih_0i), die h_ij-Terme ebenso (a_ia_jh_ij − a_ja_ih_ij), weil die punktweise Multiplikation kommutativ ist; kein Teilen, gilt in jeder Charakteristik | ja [H, R] |
| Z4 | ker(δ_1 auf J⁶) ≅ Z_2 | δ_1(h) = 0: die Komponenten 1 bis 3 erzwingen h_01 = a_2h_12 + a_3h_13, h_02 = −a_1h_12 + a_3h_23, h_03 = −a_1h_13 − a_2h_23; dann ist Komponente 0 gleich a_1a_2h_12 + a_1a_3h_13 − a_2a_1h_12 + a_2a_3h_23 − a_3a_1h_13 − a_3a_2h_23 = 0. Weil h_0i ∈ J sein muss, heißt das genau (h_12, h_13, h_23) ∈ Z_2. Projektion auf die letzten drei Einträge und Rückeinsetzen sind zueinander invers | ja [H, R] |
| Z5 | dim δ_1(J⁶) = 6·dim J − dim Z_2 ≤ dim ker σ | Rangsatz, Z3 | ja [H] |
| Z6 | dim K″ ≤ 4·dim K′ − 6·dim J + dim Z_2 | Z1, Z5 | ja [H] |
| Z7 | dim J = m, dim K′ = r − 4m | G3 | ja [H] |

**Ergebnis: (★)_4 folgt.** Gebraucht werden (SC) (nur in Z1, damit x_0 den Faktor 1 hat) und a_iJ ⊆ K′. (SN2), (FE) und „K algebraisch abgeschlossen“ werden nicht gebraucht. Das stimmt mit dem überein, was der Logbucheintrag vom 30.11.2026 über die Antwort von Sol zu diesem Punkt sagt.

### 2.2 Bei Länge 6m + 1

dim K′ = 2m + 1, also (★)_4: dim K″ ≤ 2m + 4 + dim Z_2. Mit G9 (dim K″ ≥ 4m) folgt **dim Z_2 ≥ 2m − 4 immer**, und dim Z_2 ≤ 2m − 4 ist gleichwertig mit dim Z_2 = 2m − 4 und erzwingt dim K″ = 4m [H]. Die Umkehrung gilt nicht: dim K″ = 4m verlangt nur dim Z_2 ≥ 2m − 4.

### 2.3 Z_2 in Yangs Sprache [H, R]

Unter (SC) ist F_i(f_0(x)) = [a_i·f_0(x)] ∈ Q für x ∈ U, und Yangs H : U^{∧3} → Q³ hat die Komponenten H(c)_i = Σ_j F_j(c_ij). Mit h_ij := f_0(c_ij) ∈ J und c_ji = −c_ij, c_ii = 0:

H(c)_1 = [a_2h_12 + a_3h_13], H(c)_2 = [−a_1h_12 + a_3h_23], H(c)_3 = [−a_1h_13 − a_2h_23].

Also ist **Z_2 = f_0³(ker H)** und, weil f_0 auf U injektiv ist, **dim Z_2 = 3m − rk H**. Das Programm rechnet rk H einmal aus Yangs ungeskalierter Definition (f_i = D(e_i0)ℬ, Quotient nach f_0(U)) und dim Z_2 aus der Definition mit den skalierten Vektoren; beides passt in allen 18 Läufen (Abschnitt 7). Dieselbe Gleichsetzung steht auch in `erkundung/gemini-frage/antwort/schritt-7.txt` („Kern der schiefsymmetrischen Abbildung H_4“).

Bei Länge 6m + 1 heißt das: **dim Z_2 ≤ 2m − 4 ⟺ rk H ≥ m + 4.** Aus Yangs (2) mit rk L ≤ q = m + 1 folgt ohnehin rk H ≤ m + 4. Bedingung (a) ist also **rk H = m + 4**, und das erzwingt rk L = m + 1 = q.

### 2.4 Eine untere Schranke für dim K″ und der Vergleich mit Yang [H, R]

**Lemma U.** Unter (SC) ist Θ(j) = Σ_{i≥1} c_i·j_i für j ∈ J⁴_0, Θ(J⁴_0) ⊆ K″, Θ ist auf J⁴_0 injektiv, Θ(J⁴_0) ∩ K′ = 0 und dim J⁴_0 = 3m − rk L. Also

 **dim K″ ≥ dim K′ + dim J⁴_0 = r − m − rk L.**

*Rechnung.* Θ(j) = b_0j_0 + Σ(c_i + a_ib_0)j_i = b_0(j_0 + Σa_ij_i) + Σc_ij_i = Σc_ij_i ∈ K″ (G8). Liegt Θ(j) in K′, so ist j = 0 nach G3 (v); das gibt Injektivität und Θ(J⁴_0) ∩ K′ = 0. J⁴_0 ≅ ker(J³ → K^r/J, g ↦ [Σa_ig_i]) = ker L, und rk L = dim(J + Σa_iJ) − m.

**Vergleich.** Schreibe dim K″ = (r − m − rk L) + t mit t ≥ 0, und u := (4r − 19m − rk H) − dim K″ ≥ 0 (Spielraum in (★)_4; 4r − 19m − rk H ist (★)_4 nach 2.3). Dann gilt

 t + u = rk L + 3(r − 6m) − rk H,

und die rechte Seite ist der Spielraum in Yangs Gleichung (2). **(★)_4 zusammen mit Lemma U ist also genau Yangs (2).** Als Zahlenungleichung bringt (★)_4 nichts Neues. Sie sagt nur, dass dim K″ im Intervall [r − m − rk L, 4r − 19m − rk H] liegt. Mit G9 kommt noch dim K″ ≥ 4m dazu; bei Länge 6m + 1 ist das wegen rk L ≤ m + 1 schon in Lemma U enthalten.

### 2.5 Was in der Fremdprosa nicht wohldefiniert ist oder nicht folgt

- „δ_1(Z_2) ⊆ J⁴_0“ (`schritt-5.txt`, letztes Lemma, Teil 2): δ_1 hat den Definitionsbereich J⁶, Z_2 liegt in J³. Wörtlich ist der Ausdruck nicht definiert. Liest man Z_2 über Z4 als ker δ_1, ist sein Bild 0. Liest man ihn als δ_1(0, 0, 0, z) mit z ∈ Z_2, dann ist das (0, H(z)) ∈ (J)⁴ mit Summe Σa_iH(z)_i = 0, also ein Element von J⁴_0. Das ist richtig, sagt aber nichts über dim K″ (Abschnitt 5.2 zeigt, dass diese Elemente J⁴_0 nicht ausschöpfen).
- „gilt dim Z_2 ≤ 26m − 4r“ im Gleichheitsfall (`schritt-5.txt`, `schritt-6.txt`): Bei r = 6m + 1 ist das die Schwelle 2m − 4. Wegen 2.3 ist das die Aussage rk H = m + 4. In den meisten Restfällen ist sie falsch (Abschnitt 4).
- „r_4(m)“, „m_0“, „Gleichheits-Restklasse“ sind dort Platzhalter, die Zielaussage dort ist so nicht wohldefiniert. Hier ersetzt durch r = 6m + 1 und m ∈ {4, 5}.
- „dim K″ = 4m (also (R1)_4)“: (R1)_4 verlangt zusätzlich, dass K″ ein K[a_1, a_2, a_3]-Modul ist. Das folgt nicht aus der Dimension (Frage (b), Abschnitt 5).

---

## 3. Die Restfälle

### 3.1 Bedingungen

Yangs Ungleichungen für n = 4 (d = 3) in den Invarianten (ρ, ℓ = rk L, h = rk H), wie in `lean/prosa/yang_n4.md` und den Lean-Sätzen `finrank_Kbar`, `range_Lq_le_Kbar`, `ineq1`, `lemma11`, `lemma13`, `lemma14`, `lemma8'`, `lemma15a`, `lemma15b` (`YangN4Haupt.lean`, `YangN4Lemma13.lean`) [Ü, Satznamen nachgesehen, Beweise nicht gelesen]:

(Q) 0 ≤ ℓ ≤ q = r − 5m; (2) h − ℓ ≤ 3(r − 6m); (13) 2h ≥ 3ρ + ℓ; (11′) h ≥ ℓ; (14) ρ ≥ 3 (m ≥ 3); (8′) ℓ ≥ 3; (15a) ℓ ≤ 3ρ; (15b) ℓ = 3ρ ⇒ ρ = m, ℓ = 3m; Kasten 0 ≤ ρ ≤ m, 0 ≤ h ≤ min(3m, 3q). Dazu Lemma 13′ (`Lemma13Prime.lemma13Prime`): 3ρ + 2s + ℓ ≤ 2h, 0 ≤ s ≤ min(ℓ, 2(m − ρ)); ist s = 0 erzwungen, so ist dim N ≥ m − ρ (`exists_common_kernel_of_sDim_eq_zero`).

Voraussetzung für die Liste: K algebraisch abgeschlossen (Lemma R1 bei Yang), keine Form α_t = 0 (sonst gäbe es ein kürzeres Verfahren gegen Yangs Satz 2: 24 < 25 bzw. 30 < 31), (SN1), (SN2).

### 3.2 Herleitung von Hand [H]

Bei r = 6m + 1 ist q = m + 1 und (2) heißt h ≤ ℓ + 3. Aus (13) folgt 3ρ + ℓ ≤ 2h ≤ 2ℓ + 6, also ℓ ≥ 3ρ − 6, und mit ℓ ≤ m + 1 also 3ρ ≤ m + 7.

- **m = 4:** ρ ≤ 11/3, mit (14) also ρ = 3. ℓ ∈ {3, 4, 5}, h ∈ [⌈(9 + ℓ)/2⌉, ℓ + 3]: ℓ = 3: h = 6; ℓ = 4: h = 7; ℓ = 5: h ∈ {7, 8}. (11′), (15a), (15b), Kasten schließen nichts aus. **4 Fälle.**
- **m = 5:** ρ ≤ 4. ρ = 3: ℓ ∈ {3, …, 6}, h ∈ [⌈(9 + ℓ)/2⌉, ℓ + 3]: (3,6), (4,7), (5,7), (5,8), (6,8), (6,9). ρ = 4: ℓ ≥ 6, also ℓ = 6, h ∈ [9, 9]. (15b) greift nicht (ℓ = 3ρ ≥ 9 > q). **7 Fälle.**

### 3.3 Tabelle [Z]

Ausgabe von `erkundung/s10-06/restfaelle.py` (zwei Zählweisen, gleiche Liste; mit und ohne die Zusatzbedingungen ρ ≤ ℓ, h ≤ 3ℓ gleich). „dim K″“ ist das Intervall [max(4m, r − m − ℓ), 4r − 19m − h] aus Abschnitt 2. Die Spalte dim D erklärt Abschnitt 5.2.

**m = 4, r = 25** (dim K′ = 9, q = 5, 4m = 16, 2m − 4 = 4):

| Nr. | ρ | rk L | rk H | s_max | dim Z_2 | (a) | dim K″ | dim K″ = 16 möglich | dim D |
|---|---|---|---|---|---|---|---|---|---|
| 4-1 | 3 | 3 | 6 | 0 | 6 | nein | 18 | nein | 1 |
| 4-2 | 3 | 4 | 7 | 0 | 5 | nein | 17 | nein | 1 |
| 4-3 | 3 | 5 | 7 | 0 | 5 | nein | 16 oder 17 | ja | 1 |
| 4-4 | 3 | 5 | 8 | 1 | 4 | **ja** | 16 | ja | 0 oder 1 |

**m = 5, r = 31** (dim K′ = 11, q = 6, 4m = 20, 2m − 4 = 6):

| Nr. | ρ | rk L | rk H | s_max | dim Z_2 | (a) | dim K″ | dim K″ = 20 möglich | dim D |
|---|---|---|---|---|---|---|---|---|---|
| 5-1 | 3 | 3 | 6 | 0 | 9 | nein | 23 | nein | 2 |
| 5-2 | 3 | 4 | 7 | 0 | 8 | nein | 22 | nein | 2 |
| 5-3 | 3 | 5 | 7 | 0 | 8 | nein | 21 oder 22 | nein | 2 |
| 5-4 | 3 | 5 | 8 | 1 | 7 | nein | 21 | nein | 0 bis 2 |
| 5-5 | 3 | 6 | 8 | 0 | 7 | nein | 20 oder 21 | ja | 2 |
| 5-6 | 3 | 6 | 9 | 1 | 6 | **ja** | 20 | ja | 0 oder 1 |
| 5-7 | 4 | 6 | 9 | 0 | 6 | **ja** | 20 | ja | 1 |

Selbsttests im Programm: Für m = 4 kommt genau die Liste aus B-008 heraus; für 4 ≤ m ≤ 8 ist die Liste bei r = 6m leer (Yangs Satz 2 für n = 4). Für 6 ≤ m ≤ 8 ist (a) bei r = 6m + 1 ebenfalls in genau zwei Fällen erzwungen (nur als Hinweis, nicht gefragt).

---

## 4. Frage (a): Ist dim Z_2 ≤ 2m − 4 erzwungen, also dim K″ = 4m?

Nach 2.3 ist dim Z_2 = 3m − rk H in jedem Fall **festgelegt**. Die Antwort ist eine reine Ablesung [H, Z]:

- **Ja** in 4-4 (dim Z_2 = 4), 5-6 und 5-7 (dim Z_2 = 6). Dort ist dim K″ = 4m erzwungen, und Abschnitt 2 gibt mehr: K′ = J + a_1J + a_2J + a_3J (rk L = q), K″ = K′ ⊕ Θ(J⁴_0) (Dimension 2m + 1 + 2m − 1), ker σ = δ_1(J⁶) ((★)_4 mit Gleichheit), K^r = K″ ⊕ b_0K′ (G9 mit dim K″ + dim K′ = r).
- **Nein** in allen anderen Fällen. Genauer:
  - 4-1, 4-2, 5-1 bis 5-4 (rk L ≤ m): **dim K″ = 4m ist unmöglich**. Lemma U und (★)_4 legen dim K″ fest auf 5m + 1 − rk L > 4m (bei 5-3: 21 oder 22). Hier ist δ = dim K″ − 4m ∈ {1, 2, 3} erzwungen.
  - 4-3 und 5-5 (rk L = m + 1, rk H = m + 3): dim Z_2 = 2m − 3, dim K″ ∈ {4m, 4m + 1}. Welcher Wert gilt, sagen die Ungleichungen nicht [O]. dim K″ = 4m hieße t = 0 in 2.4, also K″ = K′ ⊕ Θ(J⁴_0), mit einem Spielraum 1 in (★)_4.

Gegenprobe an echten Verfahren [R]: Beim gespeicherten Verfahren der Länge 26 für m = 4 ist rk L = 6, rk H = 11, dim Z_2 = 1, dim K″ = 17, und das Intervall aus Abschnitt 2 ist [26 − 4 − 6, 104 − 76 − 11] = [16, 17]; (★)_4 gilt dort mit Gleichheit (Abschnitt 7).

---

## 5. Frage (b): Ist K″ dann unter a_1, a_2, a_3 abgeschlossen?

Gefragt nur in den Fällen mit dim K″ = 4m: sicher in 4-4, 5-6, 5-7, möglich in 4-3, 5-5.

### 5.1 Umformung [H]

Ist dim K″ = 4m und rk L = q, dann K″ = K′ ⊕ Θ(J⁴_0) und K′ = J + Σa_iJ. Weil a_lK′ ⊆ K″ nach Definition, gilt:

 (b) ⟺ a_l·Θ(g) ∈ K″ für alle g ∈ ker L und l = 1, 2, 3 ⟺ J·P_3 ⊆ J·P_{≤2},

wobei J·P_{≤d} der Raum ist, den die Vektoren a^μ·j mit |μ| ≤ d und j ∈ J aufspannen (K′ = J·P_{≤1}, K″ = J·P_{≤2}).

### 5.2 Der Mechanismus aus n = 3 trägt nicht [H]

Bei n = 3 (Familienbauplan, Glieder 5 und 6) folgt die Modulstabilität aus J³_0 = δ(f_0(N)³): Jedes Element von J³_0 ist ein Koszul-Rand aus Elementen von D, und für solche Elemente bleibt a_l·Θ in K″. Das Gegenstück für n = 4:

- Für g ∈ D³ ist a_lΘ(g) = Σ_i c_i·(a_lg_i) mit a_lg_i ∈ J, also in K″ (G8).
- Für g = H(z) mit z ∈ D³ ist g ∈ J³, Σa_ig_i = 0, und Θ(H(z)) = Σ_i c_iH(z)_i = −(ω_12z_12 + ω_13z_13 + ω_23z_23) (Ausmultiplizieren: z_12(a_2c_1 − a_1c_2) + … und a_jc_i − a_ic_j = −ω_ij). Dann ist a_lΘ(H(z)) = −Σ ω_ij·(a_lz_ij) mit a_lz_ij ∈ J, also in K″ (G8).
- **Diese Elemente spannen höchstens einen Raum der Dimension 6·dim D auf** (D³ und H(D³)).

**Schranke für dim D.** Z_2 enthält D³ (alle drei Bedingungen gelten, weil a_iD ⊆ J) und Kos(D) (H(a_3w, −a_2w, a_1w) = 0). w ↦ (a_3w, −a_2w, a_1w) ist injektiv (Folgerung 7). Kos(D) ∩ D³ = Kos(D_2), also dim(D³ + Kos(D)) = 4·dim D − dim D_2. Ist D ≠ 0, so ist D_2 ≠ D (sonst a_1D ⊆ D gegen Lemma 9), also dim(D³ + Kos(D)) ≥ 3·dim D + 1. Mit dim Z_2 = 3m − rk H:

 3·dim D + 1 ≤ 3m − rk H, falls D ≠ 0.

In den Fällen mit (a) ist 3m − rk H = 2m − 4, also **dim D ≤ 1** (m = 4: 3d + 1 ≤ 4; m = 5: 3d + 1 ≤ 6). Mit Lemma 13′ (s = 0 erzwungen in 5-7) ist in 5-7 dim D = 1 genau, in 4-4 und 5-6 ist dim D ∈ {0, 1} (Spalte dim D in 3.3) [H, Z].

**Folge.** Die Elemente aus dem n = 3-Mechanismus spannen höchstens 6 Dimensionen auf, J⁴_0 ≅ ker L hat aber 3m − rk L = 2m − 1 = 7 (m = 4) bzw. 9 (m = 5) Dimensionen. Der Schluss „J⁴_0 wird von Koszul-Rändern aus D erzeugt“ ist in **allen drei Fällen mit (a)** falsch, nicht nur nicht hergeleitet. In 4-3 (falls dort dim K″ = 16) gilt dasselbe: dim D = 1, also höchstens 6 gegen 7 Dimensionen. In 5-5 (falls dort dim K″ = 20) ist dim D = 2, also höchstens 12 gegen 9 Dimensionen; dort schließt die Zählung den Mechanismus nicht aus, hergeleitet ist er aber auch nicht.

### 5.3 Antwort auf (b)

**In keinem Restfall hergeleitet und in keinem ausgeschlossen [O].** Für (b) fehlt ein Argument, das die Elemente von Θ(J⁴_0) außerhalb von Θ(D³ + H(D³)) erfasst. Die Restfall-Ungleichungen sagen über J·P_3 nichts; sie handeln nur von J, J·P_{≤1} und den Koszul-Beziehungen im Grad 1. Eine Rechnung an Beispielen ist nicht möglich: Für m = 4 gibt es kein Verfahren der Länge 25 (B-034), für m = 5 ist keines der Länge 31 bekannt, und die Sperre schließt eine Suche aus. An den längeren Verfahren aus Abschnitt 7 ist K″ meist kein Modul (η = 1 bis 7), das hat aber für die Restfälle keine Aussagekraft.

---

## 6. Frage (c): Gibt es v ≠ 0 in J und ℓ mit ℓ·v ∈ J und ℓ²·v ∈ J?

### 6.1 Wozu (c) gebraucht wird

ℓ = γ_0 + ℓ_γ mit γ_0 ∈ K ändert nichts (ℓ·v ∈ J ⟺ ℓ_γ·v ∈ J für v ∈ J, ebenso im Quadrat). Für γ = 0 wäre die Frage leer; gemeint ist γ ≠ 0. Dann ist (c) die Frage V_1(γ) ≠ 0.

Der Weg aus der Fremdprosa (`schritt-7.txt`) und aus S10-01 (Abschnitt 5.2, Lemma (A_n) mit Zusatz A-Z2 und Ungleichung (B_n)) wäre: (a) und (b) geben δ = η = 0, (B_4) unter (FE) gibt e ≤ 0, (A_4)-Z2 gibt dim V_1(γ) ≤ 2e = 0 für jedes γ. **(c) mit „ja“ wäre dann der Widerspruch.** (A_n), (B_n) übernehme ich aus S10-01 [Ü], ich habe sie für n = 4 nicht nachgerechnet.

### 6.2 Was sich sagen lässt [H]

- **Zählung.** ℓ_γ· ist auf J injektiv (Folgerung 7). Auf ker F_γ (Dimension m − rk F_γ) bildet v ↦ ℓ_γv nach J ab, und V_1(γ) ist der Kern von v ↦ F_γ(ℓ_γv), einer Abbildung vom Rang ≤ rk F_γ. Also dim V_1(γ) ≥ m − 2·rk F_γ. **(c) folgt, sobald es ein γ ≠ 0 mit rk F_γ ≤ (m − 1)/2 gibt**, für m = 4 also rk F_γ ≤ 1, für m = 5 rk F_γ ≤ 2.
- Yangs Invarianten geben nur die obere Schranke rk F_γ ≤ ρ. Eine untere Schranke für min_γ rk F_γ unter (m − 1)/2 folgt aus keiner der Ungleichungen aus 3.1. Über einem algebraisch abgeschlossenen Körper sagt die Determinantenvarietät nur min_γ rk F_γ ≤ m − 1 (Kodimension 2 in P²), das reicht nicht.
- **Über D.** Ist D = span{w} ≠ 0 (sicher in 5-7, möglich in 4-4 und 5-6), dann ist ℓ_γw ∈ J für alle γ, und (c) mit v = w heißt: Die quadratische Abbildung γ ↦ [ℓ_γ²w] ∈ Q hat eine Nullstelle γ ≠ 0. Ihre Werte liegen im Raum E := span{[a_ia_kw]}. Ist dim E ≤ 2, gibt es eine Nullstelle (zwei Quadriken in P² schneiden sich über algebraisch abgeschlossenem K). Für m = 4 ist J = span{w, a_1w, a_2w, a_3w} (vier Vektoren, unabhängig nach Folgerung 7), also im L = E und dim E = rk L = 5 in 4-4: Die sechs Klassen [a_ia_kw] erfüllen genau eine lineare Beziehung Σλ_ik[a_ia_kw] = 0, und (c) mit v = w heißt, diese Beziehung ist ein Quadrat (λ_ik von der Form γ_iγ_k). Das ist nicht erzwungen.

### 6.3 Antwort auf (c)

**In keinem Restfall hergeleitet und in keinem ausgeschlossen [O].** Bemerkung: In jedem echten Verfahren mit (a), (b) und (FE) wäre (c) nach 6.1 falsch, wenn (A_4) und (B_4) gelten. Damit der Weg schließt, müsste (c) also allein aus den Restfall-Daten folgen. Das tut es nach der Zählung in 6.2 nicht, solange über die kleinsten Ränge rk F_γ nichts bekannt ist.

---

## 7. Gegenprobe

### 7.1 Gegenprobe für m = 4 (Länge 25, nach B-034 unmöglich)

| Fall | (a) | (b) | (c) | Widerspruch? | wo der Weg hängt |
|---|---|---|---|---|---|
| 4-1 (3;3,6) | nein: dim Z_2 = 6, dim K″ = 18 erzwungen | entfällt | entfällt | **nein** | bei (a): δ = 2 ist erzwungen, (B_4) gibt nur e ≤ 4 + 2η |
| 4-2 (3;4,7) | nein: dim Z_2 = 5, dim K″ = 17 erzwungen | entfällt | entfällt | **nein** | bei (a): δ = 1 ist erzwungen |
| 4-3 (3;5,7) | nein: dim Z_2 = 5, dim K″ ∈ {16, 17} | offen; falls dim K″ = 16, n = 3-Mechanismus unmöglich (dim D = 1, 6 < 7) | offen | **nein** | bei (a): ob dim K″ = 16, sagen die Ungleichungen nicht |
| 4-4 (3;5,8) | ja: dim Z_2 = 4, dim K″ = 16 | offen; n = 3-Mechanismus unmöglich (dim D ≤ 1, 6 < 7) | offen | **nein** | bei (b) und (c) |

**Befund: Der Weg über Z_2 führt für m = 4 in keinem der vier Restfälle zum Widerspruch.** Er ersetzt den Beweis zu B-034 mit den vorliegenden Mitteln nirgends. In zwei Fällen ist sein erster Schritt sogar falsch (dim K″ > 4m ist erzwungen). Für m = 5 hängt er an denselben Stellen: in 5-1 bis 5-4 bei (a) (dim K″ > 20 erzwungen), in 5-5 bei (a) (offen), in 5-6 und 5-7 bei (b) und (c).

### 7.2 Rechnung an echten Verfahren [R]

`erkundung/s10-06/gegenprobe.py` (Ausgaben `gegenprobe-ausgabe-seed1.txt`, `gegenprobe-ausgabe-seed2.txt`) rechnet über GF(2³¹ − 1), exakt. Verfahren: `verfahren/4x2x4-r26-s001.json` (m = 4, r = 26), die Schulmethode für m = 4 und 5, direkte Summen entlang der Spalten von B (r = 34 für m = 5, r = 42 für m = 6, r = 52 für m = 8) und drei Verfahren mit eingefügten sich aufhebenden Produktpaaren (r = 28, 32, 38). Jedes wird mit zufälligen S ∈ GL_4, T ∈ GL_2 umgeformt, auf (SC) skaliert, und die Brent-Gleichungen werden vor und nach der Umformung nachgerechnet. Je Verfahren zwei Läufe, mit zwei Samen, zusammen 36 Läufe.

Nachgerechnet in jedem Lauf, ohne Verstoß: σ∘δ_1 = 0 und δ_1(J⁶) ⊆ (K′)⁴; dim ker(δ_1 auf J⁶) = dim Z_2; dim Z_2 = 3m − rk H mit rk H aus Yangs ungeskalierter Definition; rk L aus beiden Definitionen gleich; (★)_4; Spielraum in (★)_4 = dim ker σ − dim δ_1(J⁶); Θ = Σc_ij_i auf J⁴_0, Θ(J⁴_0) ⊆ K″, dim(K′ + Θ(J⁴_0)) = dim K′ + dim J⁴_0; dim J⁴_0 = 3m − rk L; dim K″ ≥ r − m − rk L; K″ + b_0K′ = K^r; D³ + Kos(D) ⊆ Z_2.

Auszug (Samen 1, erster Lauf):

| Verfahren | m | r | dim K′ | dim K″ | rk L | rk H | ρ | dim Z_2 | dim J⁴_0 | dim D | η | e | Spielraum (★)_4 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4x2x4-r26-s001 | 4 | 26 | 10 | 17 | 6 | 11 | 4 | 1 | 6 | 0 | 1 | 0 | 0 |
| Schulmethode | 4 | 32 | 16 | 16 | 12 | 12 | 4 | 0 | 0 | 0 | 0 | 0 | 24 |
| r26 ⊕ Schulmethode 4×2×1 | 5 | 34 | 14 | 21 | 9 | 14 | 5 | 1 | 6 | 0 | 1 | 0 | 6 |
| r26 + 1 Paar | 4 | 28 | 12 | 22 | 7 | 12 | 4 | 0 | 5 | 0 | 5 | 4 | 2 |
| r26 ⊕ r26 | 8 | 52 | 20 | 34 | 12 | 22 | 8 | 2 | 12 | 0 | 2 | 0 | 0 |

**Grenze dieser Rechnung:** Kein Verfahren hat Länge 6m + 1, überall ist D = 0 und V_1(γ) = 0 (für γ = e_1, e_2, e_3 und drei zufällige γ). Die Rechnung stützt nur die Identitäten aus Abschnitt 2, die für jede Länge gelten. Über (b) und (c) im Restfall sagt sie nichts.

---

## 8. Was gerechnet ist und was nicht

**Von Hand nachgerechnet [H] und an Beispielen nachgerechnet [R]:**
- (★)_4 mit allen Schritten (Abschnitt 2.1); dim Z_2 = 3m − rk H (2.3); Lemma U und t + u = Spielraum in Yangs (2) (2.4); K^r = K″ + b_0K′ (G9); c_iJ, ω_ijJ ⊆ K″ (G8).

**Von Hand und als Zahlenrechnung [H, Z]:**
- Die Listen der Restfälle (4 bzw. 7) unter den Ungleichungen aus 3.1; je Fall dim Z_2, das Intervall für dim K″, die Antwort auf (a).
- dim D ≤ 1 in den Fällen mit (a) und die Folgerung, dass der n = 3-Mechanismus für (b) dort nicht trägt (5.2). Das benutzt zusätzlich Folgerung 7 und Lemma 9 [Ü].
- dim V_1(γ) ≥ m − 2·rk F_γ (6.2).

**Übernommen, hier nicht nachgerechnet [Ü]:**
- Yangs Lemmata für n = 4 in den Lean-Fassungen aus 3.1 (nur Satznamen nachgesehen), Lemma 13′, Folgerung 7, Lemma 9.
- Lemma (A_n) mit Zusatz A-Z2 und Ungleichung (B_n) aus `erkundung/s10-01-lemma-ungleichung.md`, nur in 6.1 zur Einordnung benutzt.
- Dass (SC), (SN2) und (FE) für n = 4 zugleich herstellbar sind (Gegenstück zu `frame`).

**Offen [O]:**
- (a) in 4-3 und 5-5: dim K″ = 4m oder 4m + 1.
- (b) in allen Fällen mit dim K″ = 4m.
- (c) in allen Fällen.

**Nicht wohldefiniert in der Fremdprosa:** „δ_1(Z_2)“, die Platzhalter r_4(m), m_0 (2.5).

**Kurz für die Einschätzung:** Die Schranke mit Z_2 stimmt, ist aber als Zahlenaussage gleichwertig zu Yangs (2). Der Schritt „dim K″ = 4m“ gelingt nur in den Restfällen mit rk H = m + 4 (einer für m = 4, zwei für m = 5). Für den Schritt zur Modulstabilität gibt es kein Argument: Das Muster aus n = 3 ist dort nachweislich zu schwach. Bei m = 4 erreicht der Weg in keinem Restfall einen Widerspruch.
