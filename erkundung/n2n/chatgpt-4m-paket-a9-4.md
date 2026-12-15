Außerhalb der Stufen, ungeprüft, kein Status.

# Paket A9-4: neun Restprofile für ⟨4,2,9⟩ bei Länge 56

## 0. Ergebnis

**Hergeleitet — AUSSCHLUSS aller neun Profile des Pakets, relativ zu den benannten Beweiseingängen.** Die sechs Bildebenenprofile fallen durch den vollständig auf m=9 umgerechneten Konduktorbeweis. Die zwei bislang offenen Profile mit δ=2, j=2 fallen bereits in der maximalrangigen Blockform: Das Paar der B-Blöcke muss einen Rang-zwei-Block im Büschel besitzen; daraus folgt die verletzte Schranke l−ρ≤2(ρ−2). Das neunte Profil (6,11,15,0,3) fällt durch eine neue Anwendung von (P7) auf den Kern einer eindimensionalen Quotientenrelation. Dieser letzte Schluss erfasst Δ=1 und Δ=2 zugleich und verlangt keine Sättigung.

| Gruppe | Profile | ausgeschlossen | offen |
|---|---:|---:|---:|
| Bildebene, j≥3 | 6 | 6 | 0 |
| Bildebene, j=2 | 2 | 2 | 0 |
| δ=0, Δ=1 oder 2 | 1 | 1 | 0 |
| **A9-4** | **9** | **9** | **0** |

**Offen (Prüfstatus).** Das ist ein neuer Prosa-Beweis zur Gegenlesung, keine Lean-Formalisierung und kein neuer Projektstatus. Aus diesem Paket allein folgt nicht R(⟨4,2,9⟩)≥57: Dazu müssen auch die übrigen Pakete vollständig ausgeschlossen sein. Ihre Bearbeitung ist nicht Gegenstand dieses Berichts.

## 1. Lesestand, Quellen und Eingang

**Übernommen (GitHub).** Lesestand: [`d512397a3e83376e9b2fb597ffdb96ec5ddb8bd6`](https://github.com/Justus42/matmul-rank-n2m/commit/d512397a3e83376e9b2fb597ffdb96ec5ddb8bd6), der am 15.12.2026 abgefragte Kopf von `main`. Alle verwendeten Dateien wurden ausdrücklich an diesem Commit abgerufen. Nur lesender Zugriff. Auftragsblob `4469506561020687c532736f57114bacbfb6de`.

**Übernommen (Quellen, Pfade unter `erkundung/n2n/` am fixierten Lesestand).**

- `auftrag-chatgpt-4m-pakete.md`; `opus-restlisten-4m-klein.md` §§1–4, insbesondere §4.2; `opus-restlisten-4m-klein-programme/tabellen.md`, m=9. Die Paketzuordnung wird übernommen, nicht neu enumeriert.
- `chatgpt-familie-4m-einheitlich.md` §§1–3.4; `opus-gegenlesung-familie-4m.md` (Urteil und m-freie Eingänge): Normalform, ZB, SB, PZ+, Lemma 2.
- `chatgpt-4212-rest.md` §§1, 4.2, 5; `opus-gegenlesung-4212.md` §4: SAT, Bildebene, DM/PW, Invarianz und Blocklemma.
- `chatgpt-4211-rest.md` §6; `opus-gegenlesung-4211.md` §0, Prüfpunkt 5: Bildebene bei anderem Rangblock und λ>0. Am jetzigen Lesestand liegt die Gegenlesung 4211 vor und trägt; die ältere Restlisten-Datei bezeichnet sie noch als offen.
- `chatgpt-n4-beweisfassung.md` §§3.1–3.5, 4.2; `chatgpt-4215-letztes-profil.md` §3; `opus-gegenlesung-4215.md`, Gesamturteil und Prüfpunkte 1–2: (C), (QS), (I1), (P7) für beliebige zweidimensionale Teilräume des Rückkehrkerns.
- `chatgpt-4213-rest.md`, `chatgpt-4214-rest.md` und ihre gemeinsame Gegenlesung wurden in den relevanten Werkzeugstellen gesichtet; ihre Kodimension-eins-Ketten sind hier nicht nötig.

**Übernommen (Restliste §1.1, `n4_rank_ge_six`).** Die Untergrenze 6m+2 für m≥6 gilt über jedem Körper. Eine hypothetische Zerlegung der Länge 56 ist minimal und nulltermfrei. Die Normalform nach Erweiterung der Konstanten zum algebraischen Abschluss k und Übergang zu F=k(z) gilt auch bei m=9. Es genügt, die hypothetische Zerlegung dort auszuschließen. Kein Abstieg einer konstruierten Zerlegung wird benötigt.

### 1.1 Notation

**Übernommen (Familie §1, 4212 §1).** X=F⁴, Y=F⁹, r=56; die ursprünglichen Produktpencils a(z), b(z) und der konstante Ausgabekanal W erfüllen (B4). Normiere mit generischer Einheitsrichtung x₀, u=a(x₀), qₓ=a(x)/u. In der gespaltenen Koordinatenalgebra F⁵⁶ sind

$$A=q_X,\quad B=b(Y),\quad P=AB,\quad \widehat W=W\operatorname{diag}(u),\quad \mathcal K=\ker\widehat W,\quad \mathcal N=\mathcal K^\perp.$$

Es gilt 1∈A, dim A=4, dim B=9, dim P=9+l, P⊆𝒦, dim 𝒦=20, dim 𝒩=36. Raumprodukte bezeichnen lineare Spanne der komponentenweisen Produkte. (SN): ab≠0 für 0≠a∈A und 0≠b∈B. SN wird ausschließlich auf dem echten Eingaberaum B verwendet. Für Räume J,M schreiben wir (J:M)={v:Mv⊆J}.

**Übernommen.** D={y:Ab(y)⊆B}, s=dim D, U=Y/D, V=X/Fx₀, L=P/B, k_U=9−s, j=k_U−ρ. Der Stern fₓ:U→L ist [y]↦[qₓb(y)]. Die Sterne haben gemeinsamen Kern null; ihre Bilder spannen L. Wähle eine generische Basis x₁,x₂,x₃ von V mit Lifts in X; qᵢ=q_{xᵢ}, fᵢ=f_{xᵢ}, Iᵢ=im fᵢ. Der generische Rang ist ρ, N=ker f₁ hat Dimension j, δ=dim(f₂(N)+f₃(N)). Die Koszulabbildung lautet

$$H(v_1,v_2,v_3)=(f_2v_1+f_3v_2,-f_1v_1+f_3v_3,-f_1v_2-f_2v_3),\quad h=\operatorname{rk}H.$$

Setze υ=l+6−h und λ=11−l. Weiter ist t die Kodimension des gemeinsamen Kerns der beiden Sterne modulo I₁, q₀=l−ρ. Aus ZB werden q₀≤2t und h≥2ρ+δ+t übernommen. Aus (QS)/(Qshort) folgt D₀=0 bei m=9 (Restlisten §1.1); die neuen Ausschlüsse unten brauchen diese Tatsache nicht.

## 2. Vollständige Zustandstabelle

**Übernommen (Restliste §4.2 und tabellen.md, m=9), hergeleitet (j, λ, k_U und Ergebnis).** Alle Profile haben υ=2. Die Spalte Δ gibt die in der Restliste verbleibenden dualen Zustände an; der Beweis behandelt sie vollständig. Nummern sind nur lokal für diesen Bericht.

| Nr. | (ρ,l,h,δ,s) | k_U | j | λ | Δ | Werkzeug | Ergebnis |
|---:|---|---:|---:|---:|---:|---|---|
| 1 | (3,5,9,2,2) | 7 | 4 | 6 | 2 | Bildebene, SAT, DM/PW, INV, §3–4 | ausgeschlossen |
| 2 | (3,5,9,2,3) | 6 | 3 | 6 | 2 | ebenso | ausgeschlossen |
| 3 | (4,8,12,2,1) | 8 | 4 | 3 | 2 | ebenso | ausgeschlossen |
| 4 | (4,8,12,2,2) | 7 | 3 | 3 | 2 | ebenso | ausgeschlossen |
| 5 | (5,11,15,2,0) | 9 | 4 | 0 | 2 | ebenso | ausgeschlossen |
| 6 | (5,11,15,2,1) | 8 | 3 | 0 | 2 | ebenso | ausgeschlossen |
| 7 | (4,9,13,2,3) | 6 | 2 | 2 | 2 | Rang-eins-Büschel, §5 | ausgeschlossen |
| 8 | (4,10,14,2,3) | 6 | 2 | 1 | 2 | Rang-eins-Büschel, §5 | ausgeschlossen |
| 9 | (6,11,15,0,3) | 6 | 0 | 0 | 1,2 | eindimensionale Relation + P7, §6 | ausgeschlossen (beide) |

### 2.1 Die Sättigung bei Nr. 1–8

**Übernommen (Familie §§3.1,3.3–3.4; Gegenlesung Familie).** Für D^∨=(A𝒦)^⊥ und H^∨ mit dim H^∨=m+l gilt D^∨⊆AD^∨⊆H^∨. Setze Δ=dim H^∨−dim D^∨, γ=dim AD^∨−dim D^∨. Die beiden nichtnegativen Budgetdefekte η₁,η₂ erfüllen

$$\Delta+\eta_1+\eta_2=\upsilon=2.\tag{SB}$$

Die Scheibenwahl aus Lemma 2 liefert bei Δ≤2 eine konstante Zweierscheibe mit Sternrang q und Hüllenzuwachs ε, so dass

$$q+\epsilon\ge5,\qquad l-q\le4\rho-18+4\epsilon,\qquad q\le\rho,\qquad 0\le\epsilon\le\Delta-\gamma.$$

Bei Δ≤1 kann ε=0 gewählt werden. Dann wäre l≤5ρ−18.

**Hergeleitet.** Für Nr. 1–8 ist l>5ρ−18: die Vergleichswerte sind −3 (ρ=3), 2 (ρ=4), 7 (ρ=5). Somit Δ=2 und η₁=η₂=0. Bei Nr. 1–4,7,8 erzwingt sogar l>5ρ−14 den Hüllenzuwachs ε=2 und γ=0. Bei Nr. 5–6 gilt l=5ρ−14=11; dort darf ε=1 und γ=1 vorkommen. Diese Fälle werden nicht gestrichen. Die folgenden sind die notwendigen Zustandsbereiche aus diesen Ungleichungen, keine Realisierbarkeitsbehauptung:

| Nr. | (Δ,γ,ε) | mögliche q nach PZ+ |
|---|---|---|
| 1–2 | (2,0,2) | 3 |
| 3–4 | (2,0,2) | 3,4 |
| 5–6 | (2,0,1), (2,1,1) | 5 |
| 5–6 | (2,0,2) | 3,4,5 |
| 7 | (2,0,2) | 3,4 |
| 8 | (2,0,2) | 4 |

**Hergeleitet (SAT, wie 4212 §1).** Für Nr. 1–8 sind beide Multiplikationssurjektionen gesättigt:

$$AP/P\cong L^3/\operatorname{im}H,\qquad A\otimes(\mathcal K/P)\cong A\mathcal K/AP.\tag{SAT}$$

Denn die erste Multiplikation θ:L³→AP/P, (gᵢ)↦Σqᵢgᵢ mod P, annulliert im H und besitzt bei η₁=0 einen genau h-dimensionalen Kern. Die zweite Surjektion ist bei η₂=0 injektiv. Keine Bedingung γ=0 ist hierfür erforderlich; λ=0 ist zulässig. Nr. 7–8 brauchen SAT im eigentlichen Ausschluss nicht.

## 3. Bildebene bei Nr. 1–6: kleine Rangblöcke vollständig

### 3.1 Maximalrangige Blockform

**Übernommen (Familie §2, 4212 §5.1, Gegenlesung 4212 §4).** Identifiziere den Rangblock von f₁ mit I=I₁, dim I=ρ, und schreibe U=I⊕N, L=I⊕L₀. In dieser Identifikation

$$f_1=\begin{pmatrix}1&0\\0&0\end{pmatrix},\qquad f_i=\begin{pmatrix}A'_i&B'_i\\C'_i&0\end{pmatrix}\quad (i=2,3).$$

Aus der Rangschranke ρ für f₁+τfᵢ folgt mittels formalem Schurkomplement der Nullblock sowie C′ᵢB′ᵢ=0, C′ᵢA′ᵢB′ᵢ=0. Das gilt auch für Linearkombinationen der Ergänzungsrichtungen. Formal: τDᵢ−τ²C′ᵢ(1+τA′ᵢ)⁻¹B′ᵢ=0, die Koeffizienten von τ, τ², τ³ liefern die Aussagen. Keine Division durch eine ganze Zahl.

**Hergeleitet.** T=B′₂(N)+B′₃(N)⊂I hat Dimension 2 (δ=2). Die kombinierte Abbildung (B′₂,B′₃) ist auf N injektiv wegen des gemeinsamen Nullkerns der drei Sterne. Bei j=3 oder 4 kann nicht jeder B-Block Rang ≤1 besitzen. Generisch gewählte zwei Ergänzungsrichtungen haben daher beide Rang 2 und Bild T (Nichtverschwinden eines 2er-Minors ist offen). Nun T⊆ker C′ᵢ, also rk C′ᵢ≤ρ−2. Die C-Bilder spannen L₀, weil die drei Sternbilder L spannen. Für die sechs Profile ist l=3ρ−4, folglich dim L₀=l−ρ=2(ρ−2). Damit müssen beide C-Blöcke exakt Rang ρ−2 besitzen, ihre Bilder sind disjunkt, und ker C′ᵢ=T. Der dritte Schurkoeffizient ergibt A′ᵢT⊆T.

Setze C=T⊂L und U_C=T⊕N⊂U. Damit fₓ(U_C)⊆C für alle x∈V, mit Gleichheit bei generischem x; dies gilt schon für x₁. Für generisches x ist fₓ⁻¹(C)=U_C, denn das Urbild hat Dimension j+2. Der Quotient f′ₓ:U′=U/U_C→L′=L/C ist also generisch injektiv.

### 3.2 Koszulkern auf dem Quotienten

**Hergeleitet.** Die drei Quotientensternbilder spannen L′ und haben jeweils Dimension ≤ρ−2. Da dim L′=3(ρ−2), summieren sie direkt und haben alle maximalen Rang. Für ein Kerntupel der Quotienten-Koszulabbildung H′ erzwingt die erste Komponente f′₂v₁+f′₃v₂=0 bereits v₁=v₂=0; die zweite gibt v₃=0. Also ker H′=0. Da h=3ρ und rk H′=3(ρ−2), hat im H∩C³ Dimension 6. Folglich

$$C^3\subseteq\operatorname{im}H,\qquad \dim(I_1+I_2)=2+2(\rho-2)=2\rho-2.\tag{PL2}$$

Der Paarverlust d_pair=dim(I₁+I₂)−ρ beträgt ρ−2. Die konkreten Zahlen (für beide j desselben ρ) sind:

| Nr. | ρ | dim L₀ | rk C′ᵢ | dim U_C (nach Nr.) | dim U′ | dim L′ | rk H′ | h−rk H′ | dim(I₁+I₂) | d_pair |
|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|
| 1–2 | 3 | 2 | 1 | 6,5 | 1 | 3 | 3 | 6 | 4 | 1 |
| 3–4 | 4 | 4 | 2 | 6,5 | 2 | 6 | 6 | 6 | 6 | 2 |
| 5–6 | 5 | 6 | 3 | 6,5 | 3 | 9 | 9 | 6 | 8 | 3 |

Insbesondere funktioniert die Injektivität von H′ auch bei dim U′=1: die drei nichtnullen Quotientenbildgeraden bilden eine direkte Summe. Kein Mindestwert s≥2 und keine Anwendung der Kodimension-eins-Schranke W2 ist nötig. Damit sind die Randfälle s=0 und s=1 ausdrücklich abgedeckt.

## 4. Konduktorbilanz bei Nr. 1–6 in der m=9-Fassung

### 4.1 E₀ und Dreiebenenkonduktor

**Hergeleitet (4212 §§4.2,5.3, Gegenlesung §4, hier m=9).** Setze E₀=(P:A), c=dim E₀−9. Es gilt B⊆E₀⊆P, da AB=P und 1∈A. Nach PL2 und SAT liegt für jeden Lift g∈P einer Klasse aus C und jedes i das Produkt qᵢg in P (θ(ceᵢ)=0). Also enthält E₀ das volle Urbild von C in P, und c≥2.

Für M=⟨1,q₁,q₂⟩ gilt M𝒦∩AP=MP und dim((M𝒦+AP)/AP)=3λ: dies ist die Einschränkung des injektiven zweiten SAT-Isomorphismus auf M⊗(𝒦/P). Ferner ist AP/MP≅L/(I₁+I₂), denn in L³/im H werden beim Quotientieren nach MP die ersten zwei L-Komponenten getötet; die dritte Projektion von im H ist I₁+I₂. Der Rest hat Dimension l−(2ρ−2)=ρ−2.

Setze d_M=dim(𝒩:M)=56−dim M𝒦. Aus dim A𝒦=56−(9+l−2), dem Verlust λ beim Wechsel A→M modulo AP und dem Verlust dim(AP/MP)=ρ−2 folgt

$$d_M=9+l-2+\lambda+(\rho-2)=18+l-\rho-d_{\rm pair}=16+\rho.\tag{DM9}$$

Die Zahlen:

| Nr. | dim P | λ | dim AP/P | dim A𝒦/AP | dim AP | dim A𝒦 | dim AP/MP | d_M |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1–2 | 14 | 6 | 6 | 24 | 20 | 44 | 1 | 19 |
| 3–4 | 17 | 3 | 12 | 12 | 29 | 41 | 2 | 20 |
| 5–6 | 20 | 0 | 18 | 0 | 38 | 38 | 3 | 21 |

Hier wurde insbesondere nicht P=𝒦 für Nr. 1–4 angenommen.

### 4.2 Paarungsungleichung und exakte Kodimension

**Hergeleitet (PW in m=9).** Schreibe z_M=dim(E₀:M). Die perfekt gepaarten Räume J=𝒦/E₀ und J′=E₀^⊥/𝒩 haben Dimension 11−c. Die beiden Abbildungen

$$E_0\to J^2,\quad t\mapsto(q_1t,q_2t)\bmod E_0,$$
$$\mathcal N\to(J')^2,\quad n\mapsto(q_1n,q_2n)\bmod\mathcal N$$

sind wohldefiniert, denn ME₀⊆P⊆𝒦 und daher M𝒩⊆E₀^⊥. Ihre Bilder sind bezüglich der perfekten Kreuzpaarung orthogonal, da ⟨q₁t,q₂n⟩−⟨q₂t,q₁n⟩=0. Ihre Kerne sind (E₀:M) und (𝒩:M). Die Rangsumme ist höchstens 2(11−c), also

$$(9+c-z_M)+(36-d_M)\le22-2c,\qquad d_M+z_M\ge23+3c.\tag{PW9}$$

Auch bei char 2 ist die Kreuzpaarung perfekt.

**Hergeleitet (UP in m=9).** Für generisches x∈V sei Zₓ={t∈E₀:qₓt∈E₀}. Dann dim(Zₓ∩B)≤9−ρ+c, weil der Stern B→L Rang ρ hat und E₀/B Dimension c. Da dim E₀/B=c, gilt z_M≤dim Zₓ≤9−ρ+2c für x=x₁ und ebenso für x₂. Folglich

$$23+3c\le d_M+z_M\le (16+\rho)+(9-\rho+2c)=25+2c.$$

Also c≤2. Zusammen mit c≥2 folgt exakt c=2 und Gleichheit überall. E₀ ist das Urbild der Ebene C und dim E₀=11. Für z_M folgt z_M=29−d_M=13−ρ.

### 4.3 Gleichheit aller generischen Konduktoren und Quotientensterne

**Hergeleitet.** Für ein generisches Paar (x,w) gilt dim(Iₓ+I_w)=2ρ−2: der Wert wird bei (x₁,x₂) angenommen; wegen des gemeinsamen C kann er bei generischen Einzelsternen nicht größer werden, und die Ranguntergrenze ist offen. Daher gelten DM9/PW9/UP mit M=⟨1,qₓ,q_w⟩ ebenfalls. Der Schnitt Zₓ∩Z_w hat Dimension 13−ρ, genau die obere Schranke für Zₓ und Z_w. Also Zₓ=Z_w für generische Paare. Fixiere ein geeignetes generisches x und variiere w in einer dichten offenen Menge. Linearität in w ergibt Zₓ=E₁=(E₀:A). Folglich dim E₁=13−ρ.

Ferner E₁∩B ist das Urbild von C unter dem generischen Stern auf B, somit dim(E₁∩B)=9−ρ+2=11−ρ. Wegen fₓ⁻¹(C)=U_C ist E₁∩B zugleich das Urbild von U_C unter B→U. Damit E₀=B+E₁ (Dimension 9+(13−ρ)−(11−ρ)=11). Die kanonischen Identifikationen E₀/E₁≅U′, P/E₀≅L′ machen die Multiplikationen mit qᵢ zu f′ᵢ: ein Lift aus B genügt, weil E₀=B+E₁ und qᵢE₁⊆E₀.

| Nr. | d_M | c | dim E₀ | z_M=dim E₁ | dim(E₁∩B) | dim E₀/E₁ | dim P/E₀ |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1–2 | 19 | 2 | 11 | 10 | 8 | 1 | 3 |
| 3–4 | 20 | 2 | 11 | 9 | 7 | 2 | 6 |
| 5–6 | 21 | 2 | 11 | 8 | 6 | 3 | 9 |

### 4.4 Invarianz und elementarer Endwiderspruch

**Hergeleitet.** Für t∈E₁ liegt qᵢt in E₀. Setze wᵢ=qᵢt mod E₁. Wegen der Kommutativität gilt f′ᵢwⱼ=f′ⱼwᵢ. Also (w₃,−w₂,w₁)∈ker H′=0, d.h. alle wᵢ=0. Damit AE₁⊆E₁ (INV).

**Übernommen und hier angewandt (Blocklemma, 4212 §5.4, Gegenlesung §4; 4211 §6).** Ein A-invarianter Raum J mit dim J≥3 und codim_J(J∩B)≤2 ist mit SN unvereinbar. Zur Vollständigkeit: Teile die Koordinaten nach gleichen Auswertungen aller Elemente von A in Punktklassen. Weil F unendlich ist, trennt ein generisches a∈A alle verschiedenen Klassen. Polynominterpolation in der diagonalen Multiplikation mit a liefert die Klassenprojektoren; diese erhalten J nach INV. Also besitzt J eine Basis aus jeweils auf einer Klasse getragenen Vektoren. Wähle drei unabhängige solche Vektoren. Ihr Spann schneidet B nichttrivial, da codim_J(J∩B)≤2. Ein Nichtnullvektor b dieses Schnitts wird auf höchstens drei Punktklassen getragen. Die Einschränkung von A auf diesen Träger hat Rang höchstens drei; dim A=4 liefert ein 0≠a′∈A mit a′b=0, gegen SN.

**Hergeleitet.** J=E₁ erfüllt die Voraussetzungen bei allen sechs Profilen, mit Dimensionen 10,9,8 und jeweils Kodimension 2 des Schnitts mit B. Damit fallen Nr. 1–6. Die Argumentation ist ein einziger Konduktoransatz je Profil, einschließlich der gemeinsamen Zustandsreduktion. Keine SN außerhalb von B, keine Voraussetzung an s oder D₀, keine Kneser-Anwendung auf künstlich erweiterte Räume.

## 5. Neues Werkzeug für Nr. 7–8: Bildebenen-Rangschranke bereits bei j=2

**Hergeleitet (neuer kurzer Büschel-Schritt).** In der Blockform aus §3.1 seien δ=2 und j=2. Es gilt dim N=dim T=2, T=B′₂(N)+B′₃(N), und (B′₂,B′₃):N→T⊕T ist injektiv. Behauptung: Eine Linearkombination von B′₂ und B′₃ hat Rang 2.

Beweis: Ist einer der B-Blöcke vom Rang 2, sind wir fertig. Andernfalls haben beide Rang höchstens eins. Weil sie zusammen ein zweidimensionales Bild spannen, müssen beide Rang eins haben und ihre Bildgeraden verschieden sein. Weil ihr gemeinsamer Kern null ist, müssen auch ihre Kerngeraden in N verschieden sein. Schreibe B′₂=v₂ℓ₂, B′₃=v₃ℓ₃ mit v₂,v₃ unabhängig in T und ℓ₂,ℓ₃ unabhängig in N*. Dann ist B′₂+B′₃:N→T ein Isomorphismus: In den Basen (ℓ₂,ℓ₃) des Dualraums und (v₂,v₃) des Bildes hat die Summe Einheitsmatrix. Dies gilt auch in Charakteristik 2. Widerspruch zur Annahme, das ganze Büschel habe Rang ≤1. ∎

**Hergeleitet.** Damit besitzen zwei generisch gewählte unabhängige Ergänzungsrichtungen beide Rang-zwei-B-Blöcke. Der Rest des notwendigen Rangarguments aus §3.1 braucht überhaupt keine Sättigung: Aus C′ᵢB′ᵢ=0 folgt T⊆ker C′ᵢ und somit rk C′ᵢ≤ρ−2. Da ihre beiden Bilder L₀ aufspannen, folgt

$$\boxed{l-\rho\le 2(\rho-2)\quad\text{auch bei }\delta=j=2.}\tag{BR2}$$

Bei Nr. 7 ist ρ=4,l=9,h=13,k_U=6,j=2. Beide C-Blöcke haben Rang ≤2, sollen aber L₀ der Dimension 5 aufspannen: 5≤4 ist falsch. Bei Nr. 8 ist ρ=4,l=10,h=14,k_U=6,j=2; L₀ hat Dimension 6: 6≤4 ist falsch. Beide Profile fallen.

**Hergeleitet (Reichweite des neuen Bausteins).** BR2 ist unabhängig von m, s, h, Δ und SAT; er setzt nur die generische maximalrangige Blockform, gemeinsamen Nullkern und Bildspann voraus. Die frühere Schranke der Restliste T10 für j≥3 lässt sich daher im Fall δ=2 auf j≥2 erweitern. Der Beweis bei j=2 ist nicht der unzulässige Schluss „gemeinsamer Nullkern ⇒ irgendein Block injektiv“ ohne Zusatzannahme: entscheidend sind zusätzlich die beiden unabhängigen Bildgeraden, erzwungen durch δ=2. Insbesondere wäre das Argument bei δ=1 nicht anwendbar. Eine neue Restlisten-Enumeration für andere Pakete ist hier nicht durchgeführt.

## 6. Letztes Profil Nr. 9: eine Relation und zwei Rückkehrkerne

### 6.1 Exakte Quotientendimensionen

**Hergeleitet.** Für (ρ,l,h,δ,s)=(6,11,15,0,3) gilt k_U=6, q₀=l−ρ=5, υ=2, λ=0 und j=0. Aus ZB (Familie §2, gegengelesen) folgen

$$5\le2t,\qquad 15\ge2\cdot6+0+t=12+t.$$

Also t=3. Die beiden Sterne modulo I=im f₁ haben den gemeinsamen Kern

$$M_*:=\ker\bar f_2\cap\ker\bar f_3\subset U,\quad \dim M_*=6-3=3.$$

Setze T=U/M_* (Dimension 3), cᵢ:T→L/I für i=2,3. Der Zielraum hat Dimension 5, und die beiden Bilder spannen ihn auf (die Bilder der drei ursprünglichen Sterne spannen L). Der Relationenraum

$$\mathscr R=\{(v,w)\in T^2:c_3v=c_2w\}$$

ist folglich exakt eindimensional: Die definierende Abbildung T²→L/I ist surjektiv und 6−5=1.

### 6.2 Teilraumargument: P7 statt bloßer globaler P5-Schranke

**Übernommen (Beweisfassung §§3.1–3.4, 4215 §3, Gegenlesung 4215 Prüfpunkt 2).** Für y∈D gibt es die eindeutige Rückkehr E_y:X→Y, definiert durch b(E_yx)=qₓb(y); E_yx₀=y. Schreibe Gᵢ(y)=[E_yxᵢ]∈U. Dann gilt die Kopplung fᵢGⱼ=fⱼGᵢ. Ferner gilt für jeden zweidimensionalen Teilraum D′⊂D

$$\dim A b(D')\ge7.\tag{P7}$$

Dies ist die Zweikernbarriere: Für zwei unabhängige y₁,y₂∈D sind die beiden Räume E_{y₁}(X), E_{y₂}(X) vierdimensional und schneiden sich höchstens in einer Geraden nach (I1), das aus der quadratischen Separation (QS) und SN folgt. Die Aussagen gelten unabhängig von D₀ und über jedem Körper, auch in Charakteristik 2.

**Hergeleitet.** Sei gᵢ die Projektion von Gᵢ nach T. Aus f₂G₁=f₁G₂ und f₃G₁=f₁G₃ folgt G₁(D)⊆M_*, also g₁=0. Die dritte Kopplung liefert c₃g₂=c₂g₃. Die Abbildung

$$D\longrightarrow\mathscr R,\qquad y\longmapsto(g_2(y),g_3(y))$$

hat somit Rang höchstens eins. Da dim D=3, hat ihr Kern mindestens Dimension zwei. Wähle einen zweidimensionalen Teilraum D′ dieses Kerns. Für alle y∈D′ gilt dann gleichzeitig G₁(y),G₂(y),G₃(y)∈M_*.

Sei π:Y→U die Quotientenabbildung. Aus E_yx₀=y∈D und den drei eben gewonnenen Inklusionen folgt E_y(X)⊆π⁻¹(M_*) für jedes y∈D′, da x₀,x₁,x₂,x₃ eine Basis von X bilden. Der volle Urbildraum hat Dimension s+dim M_*=3+3=6. Da b injektiv ist,

$$A b(D')=b\left(\sum_{y\in D'}E_y(X)\right)\subseteq b(\pi^{-1}(M_*)),\qquad \dim A b(D')\le6.$$

Das widerspricht (P7): **7≤6.** Damit fällt Nr. 9.

**Hergeleitet (beide Zustände vollständig erfasst).** In §6.1–6.2 kommen weder Δ noch γ, ε, η₁, η₂ vor. Der Ausschluss gilt vor jeder Sättigungsannahme; insbesondere für Δ=1 (mit einem verbleibenden Budgetdefekt) und für Δ=2. Kein Transfer der Schlupf-1-Werkzeuge auf η=1 ist notwendig. Dieser Ansatz ist unabhängig von der inneren Kernbedingung D₀=0. Es wurde auch keine Veronese-Form angenommen.

### 6.3 Allgemeine Form des neuen Tests (zur späteren Verwendung)

**Hergeleitet.** Sei bei einer beliebigen echten Zerlegung im selben Normalformrahmen t=codim_U M_*, q₀=l−ρ, R=2t−q₀≥0. Die obige Projektion D→𝓡 hat Rang ≤R. Daher gibt es einen Teilraum D′⊆D der Dimension mindestens s−R mit A b(D′)⊆b(π⁻¹(M_*)). Der rechte Raum hat Dimension s+k_U−t=m−t. Ist s−R≥2, liefert P7 unmittelbar den notwendigen Test

$$\boxed{s-2t+q_0\ge2\quad\Longrightarrow\quad m-t\ge7.}\tag{RK7}$$

Stärker: Wähle D′ von Dimension a=s−R≥2. Die auf beliebigen Teilräumen gültige Mehrkernschranke P-sub (4215 §3.3) liefert dim A b(D′)≥a+5. Also notwendig

$$m-t\ge s-(2t-q_0)+5.\tag{RK+}$$

Dies beruht nicht auf einer Gleichheit im globalen C+-Test. Bei Nr. 9 ist s−2t+q₀=3−6+5=2 und m−t=6. Der Test hat exakt eine Dimension Überschuss. Seine Anwendung auf andere Restlisten bedarf einer separaten Prüfung der t-Werte; hier wird kein weiterer Profilausschluss behauptet.

## 7. Abschluss, Prüfpflicht und Verbrauch

**Hergeleitet.** Alle neun Profile des Pakets A9-4 sind relativ zu den angegebenen Eingängen ausgeschlossen. Es bleiben keine Zustände dieses Pakets offen. Der Auftrag wurde mit einem Ansatz je Profil abgeschlossen: Nr. 1–6 Konduktor, Nr. 7–8 Büschelrang, Nr. 9 Quotientenrelation und Zweikernbarriere. Kein zweiter Ansatz ist nötig.

**Offen (Gegenlesung).** Prioritäre Prüfpunkte sind:

1. §3.1–3.2: Erreicht der Rangblock bei ρ=3 tatsächlich Rang 1 nach Quotientierung, und ist H′ auch dann injektiv? (Der direkte Bildspann wurde ausdrücklich bewiesen.)
2. §2.1, §4: SAT bei ρ=5 auch mit γ=1; DM9/PW9 für λ=6,3,0; Variationsargument für E₁; Endschluss nur auf echten B-Vektoren.
3. §5: Der Rang-eins-Büschel-Schritt bei j=2, δ=2, besonders die beiden unabhängigen Kerngeraden und der zulässige generische Basiswechsel. Wenn er trägt, ist T10 der Restliste zu erweitern.
4. §6: Ist der Kern der Quotientenrelation tatsächlich mindestens zweidimensional und liegt die gesamte Rückkehr für diesen Kern in einem gemeinsamen sechsdimensionalen Urbildraum? Ist P7 auf diesem Teilraum anwendbar? Wenn ja, gilt der Ausschluss ohne jede Sättigung.

**Übernommen / nicht erneut geprüft.** Die Untergrenze `n4_rank_ge_six`, die Vollständigkeit der Paketliste, die gegengelesene Normalform und die Eingänge (QS), (SN), (I1), (P7), SB und Scheibenwahl. Es wurde keine vollständige Enumeration oder Lean-Prüfung erneut ausgeführt. Die Zahlen wurden durch Einsetzen in die ausgewiesenen Gleichungen gewonnen; keine Büschel- oder Zerlegungssuche, keine probabilistische Prüfung. Der Rangwert des Gesamtformats wird nicht als verbessert gemeldet. Keine Repo-Änderung, keine Kontaktaufnahme, keine Einreichung.
