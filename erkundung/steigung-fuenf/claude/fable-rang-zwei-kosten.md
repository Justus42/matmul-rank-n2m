> **Claude-Antwort**
>
> - Modell: claude-fable-5-2
> - Datum: 08.12.2026, 19:44
> - Batch: Auftrag claude:msgbatch_018es78iuHcdGZQoCLq3SckD, abgegeben 08.12.2026, 19:02, fertig 08.12.2026, 19:15
> - Eingelesene Dateien: speichert die Bridge nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 120.496 · Ausgabe 106.388 (davon Denken 96.729)
> - Geschätzte Kosten (Batch, 50 % des Standardpreises, Stand 05.12.2026): ~2,61 US-$ (Eingabe 120.496 × 4 $/M, Ausgabe inkl. Denken 106.388 × 20 $/M; Preisstand 05.12.2026); Schätzung der Bridge, Anthropic liefert keine Kosten
> - Denkstufe: high (effort)
> - Datenregel: laut Anthropic kein Training; Batch: Eingabe und Ergebnis bis 29 Tage ab Abgabe gespeichert (markierte Inhalte bis 2 Jahre); kein ZDR
> - stop_reason: end_turn

---

Außerhalb der Stufen, ungeprüft, kein Status.

# Kandidat „Konik-Rahmen" für ℓ ≤ m + Δ_A und Zwischenstand

## Urteil

**hergeleitet (Prosa)** — Kandidat: Bei Δ_A = 0 ist ein Verfahren genau ein exakter Blockkern plus ein biorthogonaler Produktrahmen von K²⊗S^⊥, dessen Zeilen an eine Konikschar W_y ⊂ S^⊥ gebunden sind; der Kandidatensatz sagt, dass ein solcher Rahmen dim S^⊥ ≥ 2m erzwingt, allgemein ρ₁ + Δ_A ≥ 4m mit ρ₁ = r − ℓ. Teilfrage 2 schließt nicht: Hergeleitet ist nur, dass ℓ > m ein Ω-Netz [C_t x] von beschränktem Rang erzwingt, und dass die Blockgleichungen allein die Kappe nicht tragen – gestützt auf den übernommenen F₂-Kern mit dim W₀ = 11 gibt es exakte Kerne mit m = 24, ℓ = 25, also ℓ = 25m/24. Die fehlende Bedingung ist die gleichzeitige Biorthogonalität des Rang-eins-Teils in der y-kontrahierten Form (KR) unten; ob der Kern m = 24, ℓ = 25 daran scheitert, ist der schärfste offene Test.

## 0. Worauf ich aufbaue

**übernommen (Quelle)** — Nichts davon ist von mir nachgerechnet.
- Wegekarte §1.5: r + ℓ = 6m + Δ_A; Γ, Π; Blockorthogonalität B_uC_tA_u = δ_{tu}I₂ bei Δ_A = 0; Spurdualität W₀ = Σ_u A_u sl₂ B_u mit dim W₀ + ℓ ≤ 3m; der Kern m = ℓ = 6 über F₂ mit dim W₀ = 11, dim F = 17.
- Wegekarte §6.3: augmentierte inverse Matrizen; Folgerung r/m ≥ (24 + 1/(1+20(c−1)))/5 aus ℓ ≤ m + cΔ_A und Δ_A ≤ 4x. §4.2: Subadditivität.
- `antigravity-ergaenzung.md` §1: gemischte Gleichungen und Paarung ⟨y⊗C, x⊗B⟩ = yᵀBCx. Satz 4.1: C_t unabhängig bei Δ_A ≤ 1. Satz 4.2: R₀(S). Satz 4.6, Tabellen 2.1/2.2, §5: Vollrang-Zeugen, Kreuzblöcke, HK-Kontrollen mit dim R₀ = 2m.
- V-C1: Projektortest leer; Biorthogonalitätsfilter am F₅-Kern; Löschen gibt 5k − 1.
- `chatgpt-rangschranke-bloecke.md` §0, §6.1: nur als Warnung, dass ein lokaler Preis je Block nicht reicht.

**hergeleitet (Prosa)** — Notation: Ω sind die Rang-zwei-Terme (A_t, B_t, C_t), P_t = im A_t, ν_t die Linearform mit Kern P_t. Rang-eins-Terme s haben α_s = x_s y_sᵀ und Faktoren B_s, C_s. V = K³⊗K²⊗K^m; Spalten sind x⊗B, Zeilen y⊗C. S = span{C_t : t∈Ω} und X := S^⊥ = {N ∈ K^{3×m} : tr(C_tN) = 0 für alle t∈Ω}.

## 1. Δ_A = 0 in intrinsischer Form

**hergeleitet (Prosa)** — (1.1) Kern. Wegen tr(C_t A_u Z B_u) = tr(B_uC_tA_u Z) sind die Blockgleichungen gleichwertig dazu, dass C_t auf W₀ und auf M_u = A_uE₁₁B_u (u ≠ t) verschwindet und C_t(M_t) = 1 gilt. Also existieren die C_t genau dann, wenn die M_u modulo W₀ unabhängig sind. Benutzt wird M₂ = sl₂ ⊕ K·E₁₁; das gilt auch bei 2 = 0, wo I₂ ∈ sl₂ liegt und deshalb E₁₁ statt I₂ zu nehmen ist. Es folgt W₀ ⊂ X und dim X = 3m − ℓ. Das deckt sich mit Wegekarte §1.5.

**hergeleitet (Prosa)** — (1.2) Spalten. Bei Δ_A = 0 ist RL = I_{6m}. Die Rang-eins-Spalten werden von den Blockzeilen K²⊗C_t annulliert, liegen also in K²⊗X. Es sind 6m − 2ℓ = 2 dim X unabhängige Vektoren, also eine Basis von K²⊗X. Jede hat die Form Σ_j e_j⊗(x_s b_{s,j}ᵀ) mit beiden Komponenten x_s b_{s,j}ᵀ ∈ X.

**hergeleitet (Prosa)** — (1.3) Zeilen und Konikschar. Für y ∈ K^{1×2} sei w_y ∈ K² mit y·w_y = 0 und

$$W_y := \operatorname{span}\{A_t\,w_y\,y\,B_t : t\in\Omega\}\subset W_0\subset X .$$

Der Erzeuger ist quadratisch in y; in A_t sl₂ B_t durchläuft er die Nilpotenten-Konik. Eine Produktzeile y⊗C annulliert alle Blockspalten genau dann, wenn yB_tCA_t = 0 für alle t gilt. Behauptung: Die Produktzeilen in W^⊥ (W = Σ P_t⊗B_t) entsprechen eineindeutig den Rang-eins-Tensoren y⊗c̄ ∈ K^{2*}⊗X^* mit c̄ ⊥ W_y. Begründung: Sei C′ ein Lift von c̄. Dann ist (yB_uC′A_u)·w_y = c̄(A_u w_y y B_u) = 0, also yB_uC′A_u = λ_u y. Die Matrix C = C′ − Σ λ_uC_u erfüllt yB_uCA_u = 0, und sie ist eindeutig, weil kein nichttriviales Element von S diese Gleichungen erfüllt. Eingeschränkt auf K²⊗X ist y⊗C gerade y⊗c̄.

**hergeleitet (Prosa)** — (1.4) Äquivalenz. Ein Verfahren mit Δ_A = 0 und ℓ Rang-zwei-Termen ist dasselbe wie ein exakter Kern plus ein **Konik-Rahmen**: n = 2 dim X Daten (x_s, B_s; y_s, c̄_s) mit
- (i) x_s b_{s,j}ᵀ ∈ X für j = 1, 2;
- (ii) c̄_s ∈ X^*, c̄_s ⊥ W_{y_s};
- (iii) c̄_s(x_{s′}·y_sB_{s′}) = δ_{ss′}.

Rückrichtung: (ii) liefert nach (1.3) die Zeilen, (iii) ist die Rang-eins-Paarung, also RL = I mit quadratischen Matrizen und damit LR = I, das sind die Brent-Gleichungen. Die Länge ist dann 6m − ℓ.

**hergeleitet (Prosa)** — (1.5) Was die Biorthogonalität erzwingt. Fixiere einen y-Punkt mit f_y Zeilen. Setze G_y = span{x_s·yB_s : y_s = y} und X_y = span{x_{s′}·yB_{s′} : y_{s′} ≠ y}. Die y-Kontraktion K²⊗X → X ist surjektiv, also X = X_y + G_y. Die c̄_s der Gruppe y verschwinden nach (ii), (iii) auf W_y + X_y und sind dual zu den Erzeugern von G_y. Daher

$$\textbf{(KR)}\qquad X = X_y\oplus G_y,\quad \dim G_y=f_y,\quad W_y\subset X_y .$$

Die Spalten der anderen y-Gruppen tragen nach y-Kontraktion den ganzen Konikschnitt W_y. (KR) hängt von der Gruppierung nach y ab und ist deshalb keine Funktion der Summenräume. Das ist der Punkt, an dem der lineare Projektortest aus V-C1 blind ist.

**hergeleitet (Prosa)** — (1.6) Die linearen Tests in dieser Sprache.
- Spaltenseite: Der Test ist R₀(S) = X (antigravity Satz 4.2). Im gesättigten Fall dim W₀ + ℓ = 3m ist X = W₀, und W₀ wird von Rang-eins-Matrizen A_t v v^⊥ B_t aufgespannt, weil sl₂ über jedem Körper von Rang-eins-Nilpotenten erzeugt wird. Der Spalten-Spanntest ohne Zulässigkeitsfilter ist dort also automatisch erfüllt.
- Zeilenseite: Λ_y : C ↦ (yB_tCA_t)_t ist ein lineares Büschel von 2ℓ×3m-Matrizen, und [Λ_{e₁} Λ_{e₂}] ist surjektiv. Der Spann aller Produktzeilen y⊗ker Λ_y ist genau dann ganz W^⊥, wenn die Kronecker-Form von Λ_y nur aus rechten Minimalblöcken L_ε, 1×1-Eigenwertblöcken mit K-rationalem Eigenwert und linken Blöcken L₁ᵀ besteht. Ein Jordanblock der Größe k kostet k − 1, ein L_ηᵀ kostet η − 1, ein nichtrationaler Eigenwert seine volle Größe; für L_ε braucht man |K| ≥ ε + 1.

**hergeleitet (Prosa)** — Das erklärt den Kleinkörper-Abfall der Zeilenspanns in antigravity Tabelle 2.2 als Rationalitäts- und Punktzahleffekt des Büschels. Hier geht Charakteristik 2 nur über die Körpergröße ein.

## 2. Teilfrage 1: Kandidat und Prüfstand

**hergeleitet (Prosa)** — Wegen ρ₁ + 2ℓ = 6m + Δ_A gilt identisch r ≥ 5m ⇔ ℓ ≤ m + Δ_A ⇔ ρ₁ + Δ_A ≥ 4m, und ℓ ≤ m + cΔ_A ⇔ ρ₁ + (2c−1)Δ_A ≥ 4m. Die Kappe ist also eine untere Schranke für die Zahl der Rang-eins-Terme. Bei Δ_A = 0 lautet sie dim X ≥ 2m.

**offen** — **Kandidat K₀ (Konik-Rahmen-Satz).** Sei (A_t, B_t, C_t)_{t∈Ω} ein exakter Kern in Breite m über einem beliebigen Körper und X = S^⊥. Besitzt K²⊗X einen Konik-Rahmen (i)–(iii), so ist dim X ≥ 2m, das heißt |Ω| ≤ m. **Kandidat K.** Für jedes exakte Verfahren gilt ρ₁ + Δ_A ≥ 4m. **Zwischenziel K_c.** ρ₁ + (2c−1)Δ_A ≥ 4m − O(1) mit c < 7/6.

**hergeleitet (Prosa)** — Zur Schwelle: In der übernommenen Formel aus Wegekarte §6.3 ist r/m > 63/13 gleichwertig mit 1/(1+20(c−1)) > 3/13, also c < 7/6. K₀ für alle m ist nach (1.4) die volle Aussage „Δ_A = 0 ⇒ r ≥ 5m". K mit Rest o(m) gibt nach Wegekarte §4.2 Steigung 5.

**hergeleitet (Prosa)** — Prüfstand:

| Objekt | Status gegenüber K₀ / K |
|---|---|
| HK-Verfahren, Δ_A = 0, ℓ = m | Gleichheit dim X = 2m. Verträglich mit dem übernommenen dim R₀ = 2m (antigravity Tab. 2.1). (KR) muss nach (1.5) gelten. |
| Kerne m = ℓ = 6, dim W₀ = 11 | Kein Verstoß (ℓ = m). Nicht gesättigt, X ⊋ W₀. Ob sie einen Rahmen tragen, steht in den Dateien nicht. |
| Vollrang-Zeugen m = 4, Δ_A = 1, ℓ = 6 | Verletzen die Schlussfolgerung (ℓ = m + 2), müssen also an einer Rahmenbedingung scheitern. Übernommen: beide linearen Spanns voll, Scheitern an den (1,1)-Kreuzblöcken, dem Δ = 1-Analogon von (iii). |
| F₅-Kern, Länge 13 | Wie oben. Übernommen aus V-C1: Der iterierte Filter lässt 9 Spalten mit Spann 5 und eine Zeile, also kein (iii). |
| Kern m = 24, ℓ = 25 (§3) | Verletzt die Schlussfolgerung. (i) ist als Spannbedingung erfüllt; (ii), (iii) ungeprüft. |

**hergeleitet (Prosa)** — Nichtlineare Struktur, die eine Herleitung benutzen muss:
- Bei Δ_A = 0 die Kopplung (ii)+(iii): Die Zeilen sind Rang eins in K^{2*}⊗X^* und an die in y quadratische Schar W_y gebunden. Die dualen Spalten müssen in beiden K²-Komponenten Rang-eins-Matrizen mit gemeinsamem x sein.
- Bei Δ_A ≥ 1 kommt die gemeinsame Korrektur als Erweiterung 0 → K²⊗X → ker R̂_Ω → K^Δ → 0 hinzu. Die Koordinate q wird von beiden Zeilen von B_s geteilt und zerstört die K²-Linearität. Die Paarung wird c̄_s(…) + p_s q_{s′}. Der Rang Δ von Π darf dabei nur einmal bezahlt werden; das entspricht der Warnung aus `chatgpt-rangschranke-bloecke.md` §6.1.

**offen** — Prüfbare Verschärfung K₀⁺: In jedem Verfahren mit Δ_A = 0 hat das Ω-Netz M(x) = [C_t x]_{t∈Ω} generischen Rang ℓ. Bei ℓ = m hieße das c ≠ 0 in det M(x) = c·∏ν_t(x) (Lemma 4.1). An den HK-Kontrollen ist das eine einzelne Determinante; ich habe sie nicht gerechnet. K₀⁺ kann falsch sein, ohne dass K₀ fällt.

## 3. Teilfrage 2: Was aus den Dateibedingungen allein nicht folgt

**hergeleitet (Prosa)** — (3.1) Anbau-Lemma. Sei ein exakter Kern mit F = W₀ ⊕ span{M_u} gegeben und (A, B) ein Rang-zwei-Paar mit T ∩ F = 0, T := A·M₂·B. Dann ist der um (A, B) erweiterte Kern exakt. Begründung: F ⊕ T ist direkt und T = A sl₂ B ⊕ K·AE₁₁B, also bleiben alle M_u samt M_neu unabhängig modulo W₀ ⊕ A sl₂ B; dann greift (1.1). Nötig ist 3m − dim F ≥ 4.

**hergeleitet (Prosa)** — (3.2) Konfiguration m = 24, ℓ = 25. Nimm vier Kopien des übernommenen Kerns m = ℓ = 6 über F₂ auf disjunkten Spaltengruppen. Kopie i wird mit g_i ∈ GL₃ verdreht: (A_u, C_t) ↦ (g_iA_u, C_tg_i⁻¹); das erhält die Blockgleichungen. Dann ist dim F = 68 in K^{3×24}, und F^⊥ wird von Φ₁, …, Φ₄ aufgespannt, je einem 6×3-Funktional pro Gruppe. Für T = A·M₂·B ist Φ_i(AZB) = tr(B^{(i)}Φ_iA·Z). Also gilt T ∩ F = 0 genau dann, wenn die vier 2×2-Matrizen G_i = B^{(i)}Φ_iA unabhängig sind.

**hergeleitet (Prosa)** — Explizite Wahl: Sei ρ eine Zeile ≠ 0 von Φ, etwa die k₀-te. Wähle g₁ = g₂ mit ρg⁻¹ = e₁ᵀ und g₃ = g₄ mit ρg⁻¹ = e₂ᵀ, ferner A = [e₁ e₂] und B^{(i)} = v_i e_{k₀}ᵀ mit v = (e₁, e₂, e₁, e₂). Dann ist (G_i) = (E₁₁, E₂₁, E₁₂, E₂₂). Das geht schon über F₂. Ergebnis: ein exakter Kern mit ℓ = m + 1. Direkte Summen geben ℓ = 25m/24 für m = 24k.

**hergeleitet (Prosa)** — Einordnung:
- Die Konfiguration erfüllt die Blockgleichungen und nach (1.6) den Spalten-Spanntest, weil sie gesättigt ist (X = W₀′, dim 47 = 3m − ℓ).
- Die Zulässigkeit, der Zeilentest (Kronecker-Form des 50×72-Büschels) und (iii) sind nicht geprüft.
- Sie hängt an dem übernommenen F₂-Kern und liegt in Charakteristik 2. Für 2 ≠ 0 bräuchte man einen Kern mit dim W₀ < 2ℓ; ein solcher steht in den Dateien nicht.
- Sie widerspricht den übernommenen Suchen nicht. Bei m = 7 hat der eingebettete Sechserkern Kodimension 4, aber die drei Funktionale der neuen Spalte liefern nur den zweidimensionalen Raum b₇⊗Zeilenraum(A). Daher ist T ∩ F ≠ 0 und dim F₇ ≤ 20, wie in antigravity §6.2 gemeldet.

**hergeleitet (Prosa)** — Folgerung: Die in Wegekarte §6.3 offen gelassene reduzierte Aussage „B_uC_tA_u = δ_{tu}I₂ ⇒ ℓ ≤ m" ist, gestützt auf den übernommenen Kern, in Charakteristik 2 falsch, und zwar mit linearer Lücke. Aus den Blockgleichungen folgt keine Kappe der Form m + cΔ_A + O(1), für kein c.

**hergeleitet (Prosa)** — (3.3) Lineare Ergänzungstests bei Δ_A ≥ 1. k Kopien des übernommenen Vollrang-Zeugen (m = 4, ℓ = 6, Δ = 1) mit blockdiagonalem U, V geben einen Kern mit m = 4k, Δ_A = k, ℓ = 6k = m + 2Δ_A. Nach dem Additivitätsargument von antigravity Satz 4.6 sind beide Spanns voll. Die linearen Tests erlauben also c = 2. Das liegt über 7/6, und die Formel aus Wegekarte §6.3 gäbe dafür nur 4,8095 < 63/13.

**hergeleitet (Prosa)** — (3.4) Fehlende Bedingung. In beiden Fällen fehlt die gleichzeitige Biorthogonalität des Rang-eins-Teils: bei Δ_A = 0 als (ii)+(iii) beziehungsweise (KR) für jeden y-Punkt, bei Δ_A = 1 mit der geteilten Koordinate q. Für den Kern aus (3.2) ist das ein scharfer Test: Ein Konik-Rahmen dort wäre nach (1.4) ein Verfahren der Länge 6·24 − 25 = 119 < 120.

## 4. Zwischenstand zur Beweisskizze bei Δ_A = 0

**hergeleitet (Prosa)** — Lemma 4.1 (Rangabfall auf den Ω-Geraden). Sei M(x) die ℓ×m-Matrix mit Zeilen (C_t x)ᵀ. Für x = A_t v gilt M(x)·B_tᵀ = e_t vᵀ, denn Zeile u ist (B_tC_uA_t v)ᵀ = δ_{tu}vᵀ. Also liegt B_tᵀv^⊥ ≠ 0 im Kern von M(x) auf ganz P_t. Fällt dieselbe Ebene für k Blöcke zusammen, so sind die k Kernvektoren unabhängig: Rechtsmultiplikation einer Relation mit C_{t_j}A_{t_j} isoliert den j-ten Koeffizienten. Der Korang ist dort also mindestens k. Über dem lokalen Ring von ν (Smith-Form) ist deshalb jeder m-Minor von M(x) durch ∏_{t∈Ω} ν_t teilbar, ein Produkt vom Grad ℓ.

**hergeleitet (Prosa)** — Folgerungen, charakteristikfrei und nur aus dem Kern:
- ℓ = m: det M(x) = c·∏ν_t(x).
- ℓ > m: Alle m-Minoren verschwinden, M(x) hat beschränkten Rang ≤ m − 1. Es gibt ein polynomiales b(x) ≠ 0 mit b(x)ᵀC_t x ≡ 0, also x·b(x)ᵀ ∈ X für jedes x.

**hergeleitet (Prosa)** — Reduktion: K₀ ist gleichwertig dazu, dass kein Konik-Rahmen auf einem Kern mit ℓ > m existiert, dessen Ω-Netz dann beschränkten Rang hat. In einem solchen Rahmen gilt für alle x, w

$$x\otimes w\otimes b(x)=\sum_{s}\,y_s(w)\,p_s(x)\;x_s\otimes B_s,\qquad p_s(x)=b(x)^{\mathsf T}C_s x .$$

Das ist die Entwicklung in der Basis; die Blockkoeffizienten w_k·b(x)ᵀC_t x sind null. Die Ausgaberichtung b(x) wird also allein von Rang-eins-Termen bedient.

**hergeleitet (Prosa)** — Fall deg b = 0. Nach Basiswechsel sei b = e_m. Kein Ω-Term trifft die Ausgabezeile m. Die Menge Σ_m der Rang-eins-Terme mit e_mᵀC_s ≠ 0 hat mindestens sechs Elemente. Streicht man Spalte m von B und Zeile m der Ausgabe, überleben alle Ω-Terme, und das Restverfahren für m − 1 hat Δ′ = 6 − #tot. Bei |Σ_m| = 6 sind die B_s dieser Terme auf Spalte m getragen, alle sechs sterben, Δ′ = 0, und Induktion gibt ℓ ≤ m − 1.

**offen** — Bei |Σ_m| > 6 bräuchte man #tot ≥ 5 und als Induktionsvoraussetzung die Kappe für Δ′ > 0. Das ist dieselbe „fünf je Spalte"-Lücke wie in V-C1, hier aber im Rang-eins-Teil statt an einem Ω-Summanden. Für deg b ≥ 1 habe ich keinen Abbau. Der Weg schließt an dieser Stelle nicht.

**offen** — Was (KR) hier leisten müsste: Für jeden y-Punkt liegt W_y in X_y. Bei ℓ > m ist dim X < 2m, während Σ_y f_y = 2 dim X und f_y ≤ dim X − dim W_y gelten. Eine Zählung, die aus (KR) über alle y-Punkte Σ_y dim W_y gegen die Zahl der y-Punkte abträgt, habe ich nicht gefunden; die trivialen Ungleichungen lassen mit vier oder mehr y-Punkten alles zu. Zwei y-Punkte erzwingen ℓ = 0, weil dann B_tCA_t für alle C diagonal sein müsste. Das ist nur ein Randfall.

**offen** — Δ_A = 1: (1.1) überträgt sich mit T̂_u = {(A_uZB_u, V_uZ)} ⊂ K^{3×m} ⊕ K^{Δ×2} und gibt ℓ + dim Ŵ₀ ≤ 3m + 2Δ_A. Die Rahmenform (1.3)–(1.5) überträgt sich nicht unmittelbar, weil q geteilt ist. Eine Skizze für Δ_A = 1 habe ich nicht.

## 5. Nächste Prüfungen ohne neue Kleinfall-Listen

**offen** —
1. Für den Kern aus (3.2): Kronecker-Form von Λ_y und (KR). Scheitert er, ist das der erste Beleg, dass (ii)+(iii) eine in m lineare Lücke schließen.
2. (KR) als Filter an den HK-Kontrollen und an den dim W₀ = 11-Kernen. Das ist schärfer als C_adm, R_adm und unabhängig von den Summenräumen.
3. c in det[C_t x] = c·∏ν_t an HK (K₀⁺).
4. Als Satz: Ein Konik-Rahmen schließt ein polynomiales b(x) mit x·b(x)ᵀ ∈ X aus oder erzwingt den Abbau um fünf.
5. Ein Kern mit dim W₀ < 2ℓ in Charakteristik ≠ 2. Fehlt er, ist das Hindernis (3.2) ein Charakteristik-2-Phänomen.
