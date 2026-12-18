Außerhalb der Stufen, ungeprüft, kein Status.

# Linearer Körperabstand für ⟨5,2,m⟩: 7/62 über F₂

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| R_{F₂}(⟨5,2,m⟩) ≥ ⌈441m/62⌉ für jedes m ≥ 1. | Hergeleitet: vollständiger Prosabeweis unten, aus Astras Nullkoordinaten und einer rekonstruierten Fassung von Yangs Lemma 13. | Unabhängige Gegenlesung; Literaturabgleich für den Koeffizienten. |
| Über der algebraischen Abschließung von F₂ ist der Grenzwert 7, über F₂ mindestens 441/62. | Hergeleitet aus der unteren Schranke und [Astras exakter Konstruktion][A]. | Unabhängige Gegenlesung der Kombination; kein Lean. |

**Übernommen (Quelle).** Autor: OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Lesestand: matmul-rank-n2m, main @ 800cf1076e4298b22f7fbd19bf0fca2da49c48bc. Eingänge: [Astra §§1–2 und §6][A], [Opus-Gegenlesung #1580][O], [Yang v3, §4, Gleichung (2), Lemmata 10, 11 und 13][Y]. Der konkrete Zuschlag 7/62 ist die hier hergeleitete Verschärfung der Kombination, kein Prioritätsanspruch.

## 1. Aussage und Beweisidee

**Hergeleitet.** Für eine Zerlegung über F₂ mitteln wir über alle 31 nichtnull linken Richtungen v. Jeder linke Faktor verschwindet auf mindestens sieben davon. Das ergibt einen einzelnen Schnitt mit Quotientenrang mindestens 7m/31. Astra buchte ihn auf den Gesamtrang von L; hier buchen wir ihn auf ρ, das Maximum der Einzelschnittränge. Bei n=5 fällt der Gesamtrang in Yangs stärkerer Ungleichung ganz heraus.

## 2. Der Schnitt mit den vielen Nullkoordinaten

**Hergeleitet.** Sei F=F₂, K sein algebraischer Abschluss und r die Länge einer exakten Zerlegung über F. Nullterme entfernen. Schreibe über K Brent als W diag(α_j(A)) β(B)=AB, wobei β(B)=(β_j(B))_j und α_j(A)=Σ_{i,k}(A_j)_{ik}A_{ik} mit A_j∈F^{5×2}. Die Erweiterung ändert r und die F-Rationalität der ursprünglichen A_j nicht. Schreibe D_v(x)=diag(vᵀA_jx)_j für A=vxᵀ.

**Hergeleitet.** Wähle x∈K² so, dass für jedes v∈F⁵\{0} und jeden j mit vᵀA_j≠0 auch vᵀA_jx≠0 ist. Man meidet endlich viele echte Geraden. Dann ist B↦D_v(x)β(B) für jedes solche v injektiv: Wenn dieses Bild null ist, ist β_j(B)=0 für alle j mit vᵀA_j≠0. Folglich ist D_v(e_k)β(B)=0 für beide Standardvektoren e_k∈K². Brent liefert (ve_kᵀ)B=0 für beide k, also B=0.

**Hergeleitet.** Wähle 0≠y∈ker(xᵀ) und setze U=β({yuᵀ:u∈K^m}), einen Raum der Dimension m. Da A_j≠0, stellt die Wahl von x sicher, dass A_jx≠0 für jedes j (teste über die Standardvektoren von F⁵). Wähle v₀∈K⁵ mit v₀ᵀA_jx≠0 für alle j. Dann ist D₀=D_{v₀}(x) invertierbar und J=D₀U hat Dimension m. Alle D_v(x)U liegen in ker W, weil xᵀy=0.

**Hergeleitet.** Wähle eine Koordinatenmenge I der Größe m, auf der J isomorph auf K^I projiziert. Setze Z_v={j∈I:vᵀA_j=0}. Der Raum D_v(x)U hat Dimension m und verschwindet auf Z_v; J projiziert surjektiv auf K^{Z_v}. Damit ist dim((D_v(x)U+J)/J)≥|Z_v|. Für jedes j∈I hat A_jᵀ Rang höchstens zwei über F, somit mindestens 2³−1=7 nichtnull Kernvektoren. Daher Σ_{v∈F⁵\{0}}|Z_v|≥7m, und ein v hat |Z_v|≥⌈7m/31⌉.

**Hergeleitet.** Ergänze v₀ zu einer K-Basis v₀,…,v₄ von K⁵. In dieser Basis sind f_i=D_{v_i}(x)|_U und F_i=f_i mod J für i=1,…,4 Yangs Schnitte. Weil der v₀-Anteil im Quotienten null ist, ist der soeben gefundene Schnitt eine Linearkombination der F_i. Also ρ=max_γ rk(Σ_i γ_iF_i)≥⌈7m/31⌉. Der Schritt verwendet denselben Basispunkt und dasselbe J wie §3. Insbesondere wird nicht nach dem Basiswechsel über rationale Koordinaten gemittelt.

## 3. Yangs Rangrechnung, mit korrigiertem Hilfsraum

**Hergeleitet (Kontrolle von Yang Lemma 10 / Gl. (2)).** Wähle x′∈K² mit x′ᵀy=1 und y′∈K² mit xᵀy′=1 und x′ᵀy′=0. Schreibe b(u)=β(yuᵀ), b′(u)=β(y′uᵀ), D_i=D_{v_i}(x) und D′₀=D_{v₀}(x′). Identifiziere U mit K^m durch b. Setze g(u)=D′₀b(u)−D₀b′(u) und E=ker W/J. W ist surjektiv, weil die Werte AB den Ausgaberaum aufspannen; also dim E=r−6m. Definiere ℓ(u)=Σ_{i=1}^4 D_i b(u_i), L=ℓ mod J. Für eine alternierende 4×4-Matrix c mit Einträgen in K^m setze h(c)_i=Σ_j D_j b(c_{ij}) und H=h mod J zeilenweise. Alternierend bedeutet c_{ii}=0 und c_{ji}=−c_{ij}, auch in Charakteristik 2.

**Hergeleitet.** Die Abbildung Φ(u,c)=(L(u),(h(c)_i−g(u_i)+J)_i) hat Kern 0⊕ker H: Ist Φ null, liegen ℓ(u) und h(c)_i−g(u_i) in J. Multipliziere diese Ausdrücke mit D′₀ bzw. D_i und addiere. Die h-Terme heben sich paarweise auf, ebenso die D′₀b-Terme; übrig bleibt D₀Σ_i D_i b′(u_i) ∈ D′₀J+Σ_iD_iJ. Nach Anwendung von WD₀⁻¹ ergibt Brent Σ_i v_i u_iᵀ ∈ v₀K^{1×m}, also u=0. Der Rückschluss ist unmittelbar. Somit 4m+rk H≤rk L+4(r−6m), also r≥7m+(rk H−rk L)/4.

**Hergeleitet (Yang Lemma 13 im benötigten Fall).** Wähle durch Basiswechsel unter v₁,…,v₄ den ersten Schnitt mit rk F₁=ρ. Das ist zulässig: L wird auf seiner Quelle durch den invertierbaren Wechsel umparametrisiert; auf alternierenden Matrizen entspricht dem eine Kongruenz und auf den vier Ausgabezeilen ein invertierbarer Wechsel. Schreibe S=im F₁, s=rk L. Sei Γ der Teilraum der alternierenden Matrizen, deren Einträge außerhalb der **ersten Zeile und ersten Spalte** null sind. Die gedruckte Zeilenbedingung in [Yang Lemma 13][Y] würde für alternierende Matrizen Γ=0 ergeben; die nachfolgende Rechnung verwendet den hier angegebenen Raum.

**Hergeleitet.** Auf Γ sind die Ausgabezeilen 2,3,4 von H unabhängig in S wählbar, also rk(H|Γ)≥3ρ (der Beitrag der ersten Ausgabezeile ist hierfür egal). Projiziere nun H auf die Ausgabezeilen 2,3,4 modulo S. Die Projektion tötet H(Γ); ihr Bild kommt genau aus den alternierenden Untermatrizen auf den Indizes 2,3,4 und ist die schiefe Erweiterung von (u₂,u₃,u₄)↦Σ_{j=2}^4 F_j(u_j) mod S. Diese Grundabbildung hat Rang s−ρ. Ihre schiefe Erweiterung hat Rang mindestens s−ρ, nach Yang Lemma 11 mit d=3.

**Hergeleitet (Kurzbeweis des letzten Schritts).** Für alternierende 3×3-Matrizen c,c′ mit Einträgen in einem beliebigen V ist (c,c′)↦(c_{1,:}+c′_{2,:},c_{2,:}+c′_{3,:}) bijektiv. Bei Bild null erzwingen die Einträge in Spalten 1 und 2 der ersten Ausgabezeile sowie Spalten 2 und 3 der zweiten zunächst c′₁₂=c₁₂=c′₂₃=c₂₃=0, dann die übrigen beiden Offdiagonaleinträge aus den noch ungebrauchten Spalten. Die Dimensionsgleichheit gibt Surjektivität. Wendet man eine lineare Abbildung auf beide Ausgabezeilen getrennt an, ist damit das Quadrat ihres Bilds ein lineares Bild zweier Kopien des Bilds der schiefen Erweiterung. Deren Rang ist also mindestens der Rang der Grundabbildung.

**Hergeleitet.** Addiere Untergrenzen für Kern und Bild der Projektion auf im H: rk H≥3ρ+(s−ρ)=s+2ρ. Mit §2 und Gleichung (2) folgt
$$
r\ge 7m+\tfrac12\rho\ge 7m+\tfrac12\left\lceil \tfrac{7m}{31}\right\rceil
\quad\Longrightarrow\quad
r\ge \left\lceil\tfrac{441m}{62}\right\rceil.
$$
Der Beweis benötigt weder Minimalität nach Körpererweiterung noch Yangs starke Normalisierung. Dieselbe Rechnung mit q statt 2 gibt für n=5 den Zuschlag (q³−1)/(2(q⁵−1)).

## 4. Körpervergleich und Prüfauftrag

**Hergeleitet.** Über K=F̄₂ liefert §3 bereits r≥7m ohne endliche Mittelung. Für die exakte Oberseite stellt [Astra §§1–2][A] Polynome vom Grad d in zehn Variablen als Spaltenraum der Dimension N_d dar. Mit a=Σ A_{ik}X_{ik} und D_i(f)=Σ_k ∂_{ik}f_k gilt (AB)_i=D_i(af)−aD_i(f). Auswertung und Interpolation geben R_K(N_d)≤5N_d+2N_{d+1}. Weil N_{d+1}/N_d=(d+10)/(d+1)→1, folgt entlang dieser Breiten die obere Steigung 7. Spaltenblöcke sind subadditiv (gemeinsame linke Eingabe, getrennte rechte Blöcke); nach Fekete ist der Grenzwert der Quotienten gleich ihrem Infimum. Damit ist er über K genau 7 und über F₂ mindestens 7+7/62. Äquivalent: Der Rangunterschied ist mindestens (7/62)m−o(m). Der exakte Grenzwert über F₂ wird hier nicht bestimmt.

**Offen.** Für die Gegenlesung zuerst prüfen: (i) derselbe Basispunkt in §2 und §3, (ii) Sternraum Γ und Quotient zeilenweise nach S, (iii) kein impliziter Einsatz von Minimalität oder starker Normalisierung, (iv) Konkurrenzabgleich speziell für den Koeffizienten. Kein neuer Repo- oder Lean-Status.

[A]: https://github.com/Justus42/matmul-rank-n2m/blob/800cf1076e4298b22f7fbd19bf0fca2da49c48bc/erkundung/moonshots/openrouter/astra-steigung-n2m.md
[O]: https://github.com/Justus42/matmul-rank-n2m/pull/1580
[Y]: https://arxiv.org/html/2609.14393v3#S4
