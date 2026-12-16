Außerhalb der Stufen, ungeprüft, kein Status.

# Angriff auf den Rest bei ⟨4,2,9⟩, Länge 56

Auftrag: `erkundung/n2n/auftrag-opus-rest-4m-m9.md`.

## 0. Ergebnis

**hergeleitet (relativ zu den Eingängen in §1.2).** Vier der fünf offenen Profile fallen ganz, über jedem Körper:

- (6,10,15,1,1) und (6,10,15,1,2): alle Zustände q = 5, 6 und γ = 0, 1;
- (6,11,16,1,1) und (6,11,16,1,2): der Zustand q = 6, beide γ. Den Zustand q = 5 hatte A9-2 §6.2 schon geschlossen.

Beim fünften Profil (7,11,16,0,2) fällt der Zustand q = 7, γ = 1. Offen bleiben dort q = 5 und q = 6, beide γ, mit zusätzlichen notwendigen Bedingungen (§5.5, §7).

Dafür sind vier neue Hilfsaussagen nötig. Alle sind charakteristikfrei.

| Name | Inhalt | Abschnitt |
|---|---|---|
| HH9 | Hüllenfassung der Wurzel-Starrheit für m = 9: ρ⁺ ≥ 7. Bei ρ⁺ = 7 trägt der volle Kern am generischen Anker einen konstanten Zweikern. | §2 |
| GL | Gleichheitsfall: Aus ρ⁺ = ρ + e folgt dim G^c ≥ l − ρ für jede konstante Zweierscheibe. | §3 |
| KZ | Ein konstanter Zweikern am generischen Anker ist bei m = 9, υ = 1 und l = 10, 11 unmöglich. Der Beweis zählt Kommutationen und Syzygien. | §4 |
| AG9 | Eine echt bewegte Ausnahmegerade (γ = 1, dim S = 1) ist bei ρ = 6, l ≤ 10 unmöglich. Das ist die m = 9-Fassung von 4210 Schlupf eins §3.3. | §5.1 |

Eine Untergrenze R(⟨4,2,9⟩) ≥ 57 folgt daraus nicht, denn bei (7,11,16,0,2) bleiben Zustände offen. Für die Gegenlesung sind §2.3, §3 und §4.4–4.6 am wichtigsten.

## 1. Lesestand, Eingänge, Notation

### 1.1 Lesestand

**übernommen (Git).** Die Auftragsdatei lag beim Lesen noch nicht auf `main`, sondern nur im offenen Pull Request #1320 (Zweig `begleitchat-auftraege-rest-4m`). Gelesen habe ich sie am Kopf dieses Zweigs, Commit `782bc8d2d6b00df1746b78ed9fd1b06760eabfa9` („Auftraege Restangriffe 4m fuer m = 8 und m = 9“). Den Arbeitszweig habe ich von `main` abgezweigt, Kopf `9c583c52fc94583ad05197a4e3a1cbac38642775` (Merge #1319). Alle übrigen Quellen habe ich an diesem `main`-Kopf gelesen. #1320 ändert unter `erkundung/n2n/` nur die beiden Auftragsdateien. Einen „ersten Commit auf `main` mit dieser Datei“ gab es also beim Lesen nicht.

### 1.2 Eingänge

**übernommen, nicht neu geprüft** (jeweils mit der dort genannten Gegenlesung):

- Normalform, SN, B4, Untergrenze `n4_rank_ge_six`; Familie: ZB, SB, PZ+, CS-Z, Lemma 2, BLOCK, RP links.
- 4210 gesättigt: ROOT, Q20-Beweisgerüst, polare Identität; 4210 Schlupf eins §2.1 (Lemma zur konstanten linken Scheibe: FR-V, ROOT-V, SV mit Striktheit), §3.1 (Fall 2b, konstanter Teil der Ausnahmeebene, dim(R_z ∩ S⊗Y*) ≥ 2), §3.2 (VAR, Scheibentransport), §3.3 (Ausnahmegerade); Gegenlesung `opus-gegenlesung-4210-schlupf-eins.md`, Urteil trägt.
- A8-2 §5.1 (HH: HR, HROOT, WS auf der Hülle) in meiner Lesung `opus-gegenlesung-4m-m8.md`, Prüfpunkt 4.
- A9-1 §4.1 (CDIM, dim 𝒞 = 3m + h ohne Konstanz und Sättigung); A9-2 §3 (CS-Z, DC9, VAR9, VZ, FR-konstant), §5.2 (Transport TR bei j = 0), §5.3 (Q20-hull), §6.1 (G6), §7.2 (C*, Fälle d = 18, 19, 20). Alles in `opus-gegenlesung-4m-m9.md`, Urteil trägt.

**übernommen (Material, gelesen):** `chatgpt-4m-paket-a9-1.md` bis `-a9-4.md`, `chatgpt-4m-paket-a8-2.md`, `opus-gegenlesung-4m-m8.md`, `opus-gegenlesung-4m-m9.md`, `chatgpt-4210-schlupf-eins.md` §§2–3, `chatgpt-familie-4m-einheitlich.md` §3. Unter `versuche/` steht nichts zur Familie ⟨4,2,m⟩.

### 1.3 Notation

Wie in A9-2. k ist algebraisch abgeschlossen, F = k(z), X = F⁴, Y = F⁹, Pencils a_t = A_t + zC_t und b_t = B_t + zJ_t. M(x,y) = a(x)b(y). R_z = (ker M)^⊥ hat Dimension 9 + l, P̄ = (X⊗Y)/ker M, p(x,y) = [x⊗y]. D(v) ist der volle Rückkehrkern an v, E^v die Rückkehr. s = dim D(v) für generisches konstantes v. ρ ist der generische Sternrang; der Paarrang von (v,x) ist der Rang von y ↦ p(x,y) mod p(v,Y). R^c ist der größte konstante Teilraum von R_z.

CS-Z: Eine konstante Zweierscheibe Z ⊂ S^⊥ mit S_Z = Z^⊥ gibt R_z = R^c + G_z, G_z = R_z ∩ (S_Z⊗Y*), g = dim G_z = l − q, G^c = R^c ∩ (S_Z⊗Y*). Weiter N_v (dim 9 − q), Y₀ (dim 2(9 − q)), J₀ = Y₀^⊥ (dim 2q − 9) und B_z, der rechte Träger von G_z.

**Hülle.** R⁺ ist der kleinste über k definierte Raum mit R_z ⊆ R⁺⊗F. Weil die Originalzeilen R_z aufspannen, ist R⁺ der k-Spann aller Koeffizienten A_t⊗B_t, A_t⊗J_t + C_t⊗B_t und C_t⊗J_t. Es sei e = dim R⁺ − dim R_z, ℒ⁺ = (R⁺)^⊥ ⊆ ker M und p⁺ der konstante Quotient X⊗Y → (X⊗Y)/ℒ⁺. ρ⁺ ist der generische Paarrang von p⁺. Konstante Räume identifiziere ich mit ihrer Skalarerweiterung.

Durchgehend gilt υ = 1, Δ = 1, η₁ = η₂ = 0, h = l + 5. Ein konstantes R_z ist bei allen fünf Profilen ausgeschlossen (A9-2 §3.1, übernommen).

## 2. HH9: Hülle bei m = 9

### 2.1 Aussage

**hergeleitet.** Es gelten:

1. ρ ≤ ρ⁺ ≤ ρ + e.
2. ρ⁺ ≥ 7.
3. Ist ρ⁺ = 7, so gibt es für generisches konstantes v einen konstanten Raum D⁺(v) der Dimension 2 mit D⁺(v) ⊆ D(v). Die volle Rückkehr ist auf ihm konstant, und X⊗D⁺(v) → Y ist injektiv. Insbesondere gilt dann s ≥ 2, und bei s = 2 ist D(v) = D⁺(v) konstant.

### 2.2 Beweis

**hergeleitet (Teil 1, HR).** P⁺ → P̄ ist surjektiv mit Kern K = ker M/ℒ⁺ der Dimension e. p⁺(v,Y) geht isomorph auf p(v,Y), denn beide sind nach SN neundimensional. Die induzierte Abbildung π̄ : P⁺/p⁺(v,Y) → P̄/p(v,Y) ist surjektiv. Ihr Kern K̄ ist das Bild von K, also e-dimensional, weil K ∩ p⁺(v,Y) = 0. Der echte Paarstern ist π̄ ∘ F⁺. Also gilt

rk F = rk F⁺ − dim(im F⁺ ∩ K̄).   (HR)

Daraus folgt Teil 1. Wie in A8-2 §5.1, mit 9 statt 8.

**hergeleitet (Teil 2).** HROOT (A8-2 §5.1) hängt nicht von m ab. An aktiven Indizes gilt p_t ⊗ d_t ∈ R⁺ mit p_t(v) = 0. Es folgt (X⊗Y)* = R⁺ + X*⊗J mit J = span{d_t}, d = dim J und T = J^⊥. p⁺ ist auf X⊗T injektiv. Für generisches x gilt N_x⁺ = {y : p⁺(x,y) ∈ p⁺(v,Y)} ⊆ T und dim N_x⁺ = 9 − ρ⁺, also d ≤ ρ⁺. Der Raum K_T = {ξ ∈ X⊗T : p⁺(ξ) ∈ p⁺(v,Y)} hat Dimension ≤ 9. Er enthält die direkte Summe v⊗T ⊕ ⨁ x_i⊗N⁺_{x_i}. Also gilt

(9 − d) + 3(9 − ρ⁺) ≤ 9, d. h. 27 ≤ d + 3ρ⁺ ≤ 4ρ⁺, also ρ⁺ ≥ 7.

**hergeleitet (Teil 3).** Sei ρ⁺ = 7. Dann ist d ∈ {6, 7}.

- d = 7: dim T = 2 = dim N_x⁺. Also gilt N_x⁺ = T für jedes generische x.
- d = 6: In der Ungleichung oben gilt Gleichheit, also ist K_T gleich der direkten Summe. Für x = α₀v + Σα_i x_i mit allen α_i ≠ 0 und y ∈ N_x⁺ liegt x⊗y in K_T. Seine x_i-Komponente α_i y muss in N⁺_{x_i} liegen. So folgt N_x⁺ = N⁺_{x_1} für alle generischen x. Das ist der Gleichheitsschluss aus `opus-gegenlesung-4m-m9.md` §1.2.

In beiden Fällen gibt es einen zweidimensionalen Raum N mit p⁺(x,N) ⊆ p⁺(v,Y) für alle x aus einer aufspannenden Menge, nach Linearität also für alle x. Also ist N = D⁺(v), der gemeinsame Hüllenkern. Er ist konstant, weil p⁺ konstant ist. Die Rückkehr E⁺ mit p⁺(x,y) = p⁺(v,E⁺_y x) ist konstant und nach HROOT auf X⊗D⁺ injektiv. Wegen ℒ⁺ ⊆ ker M gilt p(x,y) = p(v,E⁺_y x) auch in der echten Auswertung. Also ist D⁺(v) ⊆ D(v), und die echte Rückkehr stimmt dort mit E⁺ überein (SN). Weil v generisch ist, gilt dim D(v) = s. □

Anmerkung: Bei m = 8 erzwang derselbe Schluss ρ⁺ ≥ 7 nur unter 8 + l + e < 20 (Q20 auf der Hülle). Bei m = 9 ist ρ⁺ ≥ 7 bedingungslos. Der Gewinn steckt in Teil 3.

### 2.3 Container für e

**hergeleitet.** Liegt G_z in einem konstanten Raum 𝔊 ⊆ S_Z⊗Y*, so gilt

e ≤ dim 𝔊 − g.   (CT)

Beweis: R⁺ ⊆ R^c + 𝔊, denn das ist ein konstanter Raum, der R_z enthält. Es gilt R^c ∩ 𝔊 ⊆ R^c ∩ (S_Z⊗Y*) = G^c ⊆ G_z ∩ 𝔊. Also dim(R^c + 𝔊) − dim R_z = dim 𝔊 − dim G_z + dim(R^c ∩ G_z) − dim(R^c ∩ 𝔊) = dim 𝔊 − g. □

Anwendungen: Bei q = ρ ist 𝔊 = S_Z⊗J₀ (VZ). Bei konstantem B_z ist 𝔊 = S_Z⊗B_z.

## 3. GL: der Gleichheitsfall ρ⁺ = ρ + e

**hergeleitet.** Ist ρ⁺ = ρ + e, so gilt für jede konstante Zweierscheibe Π₀ ⊂ X

dim(R^c ∩ (Π₀^⊥⊗Y*)) ≥ l − ρ.   (GL)

Insbesondere gilt dim G^c ≥ l − ρ für die CS-Scheibe Z.

**Beweis (hergeleitet).** Wähle konstante v, x, an denen beide Paarränge generisch sind (ρ und ρ⁺). Die Menge solcher Paare ist offen und nicht leer. Nach (HR) gilt dim(im F⁺ ∩ K̄) = e, also K̄ ⊆ im F⁺. Das heißt K ⊆ p⁺(Π,Y) mit Π = span(v,x), also ker M ⊆ ℒ⁺ + Π⊗Y. Dualisieren gibt

R⁺ ∩ (Π^⊥⊗Y*) ⊆ R_z.

Die linke Seite ist der Schnitt zweier k-Räume, also konstant. Damit liegt sie in R^c, und es gilt R⁺ ∩ (Π^⊥⊗Y*) = R^c ∩ (Π^⊥⊗Y*). Ihre Dimension ist dim R⁺ − dim p⁺(Π,Y) = (9 + l + e) − (9 + ρ⁺) = l − ρ.

Die Funktion Π ↦ dim(R^c ∩ (Π^⊥⊗Y*)) = dim R^c − rk(R^c → (Π⊗Y)*) ist auf Gr(2, k⁴) halbstetig nach oben. Die Menge {Π : Wert ≥ l − ρ} ist also abgeschlossen. Sie enthält die Bilder der guten Paare (v,x). Diese bilden eine nichtleere offene Menge, denn die Abbildung (v,x) ↦ span(v,x) ist offen. Weil Gr(2,4) irreduzibel ist, ist diese Menge dicht. Also gilt (GL) für jedes konstante Π₀. □

**hergeleitet (Folgerung).** Bei q = ρ ist g = l − q = l − ρ. Aus ρ⁺ = ρ + e folgt dann G^c = G_z, also R_z = R^c + G_z konstant. Das ist ausgeschlossen. Bei q = ρ gilt also stets ρ⁺ < ρ + e.

## 4. KZ: kein konstanter generischer Zweikern bei l = 10, 11

### 4.1 Aussage

**hergeleitet.** Es seien m = 9, υ = 1 und l ∈ {10, 11}, also h = l + 5 und Δ = 1 mit nichtkonstantem R_z (CS-Z-Scheibe Z). Es gebe einen generischen konstanten Anker x₀ (alle a_t(x₀) ≠ 0) und einen konstanten zweidimensionalen Raum C ⊆ D(x₀), auf dem die volle Rückkehr E konstant ist. Das ist unmöglich.

### 4.2 Vorbereitung

**übernommen und angepasst (A9-2 §7.2).** Nach FR-konstant ist E : X⊗C → Y injektiv, Y_* = E(X⊗C) hat Dimension 8. Wähle y_e ∉ Y_*. Weiter sei

- Q_D : V₂ = Sym²X⊗C → P̄, xx'⊗c ↦ p(x, E_c x'). Die Abbildung ist symmetrisch, weil c im vollen Kern liegt.
- P_D = im Q_D = p(X, Y_*), d = dim P_D, K_Q = ker Q_D, dim K_Q = 20 − d.
- e₀ = dim P̄/P_D = 9 + l − d und U_e : X → P̄/P_D, x ↦ p(x, y_e). U_e ist surjektiv, also e₀ ≤ 4.
- 𝒞 der Kommutationsraum. dim 𝒞 = 27 + h = 32 + l (CDIM; gilt ohne Konstanz).
- 𝒞_* = (1⊗Q_D)(ker Θ) mit Θ : X⊗V₂ → V₃ = Sym³X⊗C. dim 𝒞_* = 40 − syz, wobei syz = dim(ker Θ ∩ X⊗K_Q) die Dimension der linearen Syzygien von K_Q ist (C*).
- π : X⊗P̄ → X⊗(P̄/P_D). π(𝒞) wird von x⊗U_e(x') − x'⊗U_e(x) erzeugt und hat Rang r(e₀) = 6 − (4 − e₀)(3 − e₀)/2, also r = 0, 3, 5, 6, 6 für e₀ = 0, …, 4. Der Kern ist Λ² ker U_e. Ich habe die Rangformel in einer an ker U_e angepassten Basis nachgerechnet.

Weil 𝒞 ∩ ker π = 𝒞 ∩ (X⊗P_D) ⊇ 𝒞_*, gilt

40 − syz ≤ 32 + l − r(e₀).   (BIL)

### 4.3 Drei Folgerungen aus SN

**hergeleitet.** Für L ∈ X⊗C, L = Σ w_k⊗c_k, schreibe E(L) = Σ E_{c_k} w_k. Dann ist Q_D(xL) = p(x, E(L)), und E(L) ≠ 0 für L ≠ 0. Daraus folgt, auch nach Erweiterung von F zum algebraischen Abschluss:

- (a) K_Q enthält kein Element xL mit x ≠ 0 und L ≠ 0.
- (b) Ist Q̃(x) ∈ V₂ ein Lift von p(x, y_e) ∈ P_D, so ist Q̃(x) ∉ xX⊗C + K_Q für x ≠ 0. Sonst wäre p(x, y_e − E(L)) = 0 mit y_e − E(L) ≠ 0.
- (c) K_Q hat keine Syzygie vom Rang ≤ 2. Aus ℓ₁Q₁ + ℓ₂Q₂ = 0 mit unabhängigen ℓ_i folgt Q₂ = ℓ₁L, gegen (a). Abhängige ℓ_i geben Q₁, Q₂ abhängig. Bei dim K_Q ≤ 2 ist also syz = 0.

### 4.4 Scheibeninjektivität

**hergeleitet.** Sei V' = Z·X⊗C ⊆ V₂ der Spann der Monome mit mindestens einem Faktor in Z. Er hat Dimension 14. Dann gilt K_Q ∩ V' = 0.

Beweis: Wähle eine konstante Basis e₁, e₂ ∈ Z, e₃, e₄ und lifte das Monom e_i e_j ⊗ c (i ≤ j) zu e_i⊗E_c e_j. Monome aus V' haben dann i ∈ {1,2}, und jede Form aus S_Z⊗Y* verschwindet auf ihrem Lift. Wegen R⁺ = R^c + Hülle(G_z) ⊆ R^c + S_Z⊗Y* ist die Einschränkung von R⁺ auf die Lifts von V' gleich der von R^c. Q20-hull (A9-2 §5.3; seine Voraussetzungen sind genau die von §4.1) sagt, dass R⁺ auf den konstanten Lifts von V₂ den ganzen Dualraum gibt. Also gibt R^c ⊆ R_z auf V' den ganzen Dualraum, und Q_D ist auf V' injektiv. □

Folglich ist die Reduktion V₂ → V₂/V' = Sym²(X/Z)⊗C auf K_Q injektiv. Sei K̄ das Bild.

### 4.5 Syzygienschranke

**hergeleitet.** Sei k = dim K_Q ≥ 3. Dann gilt syz ≤ λ(K̄) mit

λ(K̄) := dim{L ∈ (X/Z)⊗C : u₁L ∈ K̄ und u₂L ∈ K̄},

wobei u₁, u₂ eine Basis von X/Z ist. Insbesondere gilt syz ≤ 2 für k = 3, 4 und syz ≤ 3 für k = 5.

**Beweis.** Reduktion modulo dem Ideal (Z) bildet Syzygien auf Syzygien ab. Der Kern besteht aus Syzygien mit allen ℓ_i ∈ Z, also vom Rang ≤ 2, und ist nach 4.3 (c) null. Für K̄ in zwei Variablen ist (X/Z)⊗K̄ → Sym³(X/Z)⊗C mit Kern der Dimension

2k − dim(u₁K̄ + u₂K̄) = dim(u₁K̄ ∩ u₂K̄) = λ.

Aus u₁Q = u₂Q' folgt nämlich Q = u₂L und Q' = u₁L (Teilerfremdheit im freien Modul). Sei Λ der Raum dieser L, dim Λ = λ. Dann liegt u₁Λ + u₂Λ in K̄ und hat Dimension 2λ − μ mit μ = dim{c ∈ C : u₁c, u₂c ∈ Λ}. Ist μ = 2, so ist Λ = (X/Z)⊗C und K̄ ⊇ Sym²(X/Z)⊗C, also k = 6. Sonst ist μ ≤ 1 und 2λ − 1 ≤ k. Das gibt λ ≤ 2 für k = 3, 4 und λ ≤ 3 für k = 5. Bei k = 3, λ = 2 muss μ = 1 sein. □

**gerechnet (Kontrolle, §6).** Eine vollständige Aufzählung aller Teilräume K̄ ⊆ Sym²(F²)⊗F² über GF(2) und GF(3) gibt als größte Kerndimension 2, 2, 3 für k = 3, 4, 5. Das stimmt mit der Schranke überein.

### 4.6 Bilanz

**hergeleitet.** Die Tabelle setzt (BIL), 4.3 (c) und 4.5 zusammen. Wegen e₀ ≤ 4 ist d ≥ 5 + l.

| l | d | e₀ | dim K_Q | r(e₀) | (BIL) verlangt | möglich | Ergebnis |
|---|---|---|---|---|---|---|---|
| 11 | 20 | 0 | 0 | 0 | – | – | A9-2 §7.2, Fall d = 20 |
| 11 | 19 | 1 | 1 | 3 | – | – | A9-2 §7.2, Fall d = 19 |
| 11 | 18 | 2 | 2 | 5 | syz ≥ 2 | syz = 0 | Widerspruch |
| 11 | 17 | 3 | 3 | 6 | syz ≥ 3 | ≤ 2 | Widerspruch |
| 11 | 16 | 4 | 4 | 6 | syz ≥ 3 | ≤ 2 | Widerspruch |
| 10 | 19 | 0 | 1 | 0 | – | – | §4.7 |
| 10 | 18 | 1 | 2 | 3 | syz ≥ 1 | syz = 0 | Widerspruch |
| 10 | 17 | 2 | 3 | 5 | syz ≥ 3 | ≤ 2 | Widerspruch |
| 10 | 16 | 3 | 4 | 6 | syz ≥ 4 | ≤ 2 | Widerspruch |
| 10 | 15 | 4 | 5 | 6 | syz ≥ 4 | ≤ 3 | Widerspruch |

Die Fälle d = 18, 19, 20 bei l = 11 hatte A9-2 §7.2 schon unter der Voraussetzung d ≥ 18 geschlossen. Neu ist, dass d ≤ 17 bei vorhandenem C nicht eintreten kann. Damit braucht man die Untergrenze für d nicht mehr. Bei d = 18 und l = 11 ist nach 4.3 (c) sogar syz = 0, also dim 𝒞 ≥ 45.

### 4.7 Der Fall l = 10, d = 19

**hergeleitet.** Hier ist P_D = P̄, K_Q = FQ₀ und dim 𝒞 = 42. Wähle einen linearen Lift Q̃ : X → V₂ von x ↦ p(x, y_e) und setze Ψ(x∧x') = xQ̃(x') − x'Q̃(x) ∈ V₃. Wie in A9-2 §7.2 (Fall d = 20) ist

dim 𝒞 = dim ker Θ + dim(XQ₀ + Ψ(Λ²X)) − dim(X⊗K_Q) = 40 + dim(Ψ(Λ²X) mod XQ₀).

Also hat Ψ modulo XQ₀ den Rang 2, und K_Λ := Ψ^{-1}(XQ₀) ⊆ Λ²X hat Dimension 4. Für ω ∈ K_Λ sei ℓ(ω) ∈ X durch Ψ(ω) = ℓ(ω)Q₀ bestimmt.

*Schritt 1.* Für zerlegbares ω = x∧x' ∈ K_Λ gilt Q₀ ∈ (x, x'). Ist ℓ(ω) = αx + βx' (auch 0), so folgt x(Q̃(x') − αQ₀) = x'(Q̃(x) + βQ₀), also Q̃(x) + βQ₀ = xL, gegen (b). Andernfalls ist ℓ(ω) modulo dem Primideal (x, x') kein Nullteiler, und aus ℓQ₀ ∈ (x, x') folgt Q₀ ∈ (x, x'), komponentenweise.

*Schritt 2.* K_Λ enthält einen Raum x₀∧U mit dim U = 2 und x₀ ∉ U. Die Pfaff-Form Pf(ω) = p₁₂p₃₄ − p₁₃p₂₄ + p₁₄p₂₃ beschreibt in jeder Charakteristik die zerlegbaren Bivektoren. Ihre Polarform ist das Keilprodukt ω∧ω'. Eine quadratische Form auf einem vierdimensionalen Raum über einem algebraisch abgeschlossenen Körper hat einen total singulären Teilraum der Dimension 2: Wähle eine isotrope Gerade Fv₁, in v₁^⊥ (Dimension ≥ 3) eine Ebene ohne v₁ und darin eine Nullstelle v₂. Zwei unabhängige zerlegbare a∧b und c∧d mit zerlegbarer Summe erfüllen det(a,b,c,d) = 0, haben also einen gemeinsamen Vektor. Das gilt auch in Charakteristik 2, denn die Polarform wird über ℤ gebildet.

*Schritt 3.* Nach Schritt 1 gilt Q₀ ∈ (x₀, u) für jedes u ∈ U \ 0. Modulo x₀ ist jede Komponente von Q₀ eine Form vom Grad 2 in Sym(X/Fx₀), die durch unendlich viele paarweise nicht proportionale ū teilbar ist. Sie ist also null. Damit ist Q₀ = x₀L₀, gegen (a). □

### 4.8 Reichweite

KZ braucht nur: υ = 1 (für dim 𝒞), l ∈ {10, 11}, die CS-Scheibe Z (für §4.4) und den konstanten Zweikern am generischen Anker. Konstanz von R_z, γ, q, ρ und s kommen nicht vor. Im Fall d = 19 bei l = 11 wird das Koszul-Argument von A9-2 benutzt, das drei unabhängige Vektoren in ker U_e braucht. Dort gilt dim ker U_e = 3.

## 5. Die Zustände

### 5.1 AG9: echt bewegte Ausnahmegerade bei ρ = 6, l ≤ 10

**hergeleitet (nach 4210 Schlupf eins §3.3 mit m = 9).** Sei γ = 1 und dim S = 1, dazu ρ = 6 und l ≤ 10. Setze V = S^⊥ (Dimension 3). Nach CS ist R_V = R_z|_{V⊗Y} = R^c|_{V⊗Y} konstant. Der Restriktionskern R_z ∩ (S⊗Y*) hat Dimension ≥ 2 (4210 Schlupf eins §3.1). Also gilt l_V = dim R_V − 9 ≤ l − 2 ≤ 8.

Das Lemma zur konstanten Scheibe (4210 Schlupf eins §2.1, m = 9, n' = 3) gibt 18 − l_V < 2d_V ≤ 2(ρ_V − δ_V), strikt wegen 18 − l_V ≥ 10 > 0. Mit zwei Sternen und gemeinsamem Kern null ist δ_V = j_V = k_V − ρ_V, mit k_V = 9 − s_V. Das ergibt 10 < 2(2ρ_V − k_V). Wegen k_V ≥ ρ_V und ρ_V ≤ ρ = 6 folgt 2ρ_V − k_V ≤ 6, also Gleichheit: ρ_V = k_V = 6, j_V = 0, s_V = 3.

Damit ist der Kern des Paarsterns (v, v') für generische v, v' ∈ V gleich D_V(v). VAR mit Schlupf ρ − ρ_V = 0 gibt: Für r ∈ R_z ∩ (S⊗Y*) und jedes x annulliert r(x,−) den Raum D_V(v). Das gilt für jedes generische v ∈ V. Nach FR-V und dem Scheibentransport spannen diese Räume E^V(V⊗D_V(v)) auf. Das ist ein Raum der Dimension 9, also ganz Y. Also r = 0, gegen dim ≥ 2. □

Der Schluss hängt nicht von q ab.

### 5.2 (6,11,16,1,1) und (6,11,16,1,2), q = 6

**hergeleitet.** q = ρ = 6. VZ gibt G_z ⊆ S_Z⊗J₀ mit dim J₀ = 3 und g = 5. (CT) gibt e ≤ 1. Da R_z nicht konstant ist, gilt e = 1. Nach HH9 gilt 7 ≤ ρ⁺ ≤ ρ + 1 = 7, also ρ⁺ = 7. Nach HH9 Teil 3 folgt s ≥ 2. Das schließt (6,11,16,1,1) aus.

Bei s = 2 ist D(v) = D⁺(v) ein konstanter Zweikern am generischen Anker. Das widerspricht KZ mit l = 11. Hier reicht auch der alte Weg: Q20-hull gibt d ≥ 20 − e = 19, und A9-2 §7.2 schließt d = 19, 20 aus.

Kein Schritt hängt von γ ab. Zusammen mit A9-2 §6.2 (q = 5) **fallen beide Profile ganz.**

### 5.3 (6,10,15,1,s), q = 5

**übernommen (A9-2 §6.1, §6.3).** G6: G_z ⊆ S_Z⊗J(T_z) mit dim J(T_z) = 3, B_z = J(T_z) und g = 5.

**hergeleitet.** Drei Zweige:

- γ = 0: G^c hat Dimension 4 > 2 = dim(S_Z⊗J₀). Also ist T_z konstant, wie in A9-2 §6.3; ich habe den Schnittschluss nachgerechnet. B_z ist konstant.
- γ = 1, dim S = 2: RP gibt B_z konstant.
- γ = 1, dim S = 1: Ausgeschlossen nach AG9 (§5.1).

In den ersten beiden Zweigen liefert (CT) mit 𝔊 = S_Z⊗B_z den Wert e ≤ 6 − 5 = 1, also e = 1. HH9 gibt ρ⁺ = 7. Bei s = 1 widerspricht das HH9 Teil 3 (s ≥ 2). Bei s = 2 ist D(v) = D⁺(v) konstant, und KZ mit l = 10 gibt den Widerspruch. Dabei greift der Fall d = 19 aus §4.7, denn Q20-hull gibt d ≥ 20 − 1 = 19 = dim P̄. **q = 5 fällt für beide s.**

### 5.4 (6,10,15,1,s), q = 6

**hergeleitet.** q = ρ = 6. VZ gibt G_z ⊆ S_Z⊗J₀ mit dim 6 und g = 4. (CT) gibt 1 ≤ e ≤ 2.

- e = 1: Es folgt ρ⁺ = 7. Bei s = 1 widerspricht das HH9, bei s = 2 widerspricht es KZ.
- e = 2, ρ⁺ = 7: ebenso.
- e = 2, ρ⁺ = 8 = ρ + e: Nach GL gilt dim G^c ≥ l − ρ = 4 = g. Also ist G_z konstant und damit R_z. Widerspruch (§3, Folgerung).

Kein Schritt hängt von γ oder dim S ab. **q = 6 fällt für beide s.** Mit §5.3 **fallen (6,10,15,1,1) und (6,10,15,1,2) ganz.**

### 5.5 (7,11,16,0,2)

**hergeleitet (q = 7, γ = 1).** VZ gibt D(v) = N_v konstant der Dimension 2 mit konstanter Rückkehr (DC9). Der Paarstern zweier unabhängiger Richtungen aus Z hat schon Rang 7 = ρ. Wegen j = 0 greift der Transport TR (A9-2 §5.2, §7.1, unabhängig von γ). Er liefert einen konstanten Zweikern C an einem generischen Anker. KZ mit l = 11 gibt den Widerspruch. **q = 7 fällt jetzt in beiden γ.** γ = 0 hatte A9-2 §7.2 schon geschlossen.

Die gesuchte Untergrenze für d aus dem Ausnahmeblock wird damit überflüssig: KZ schließt jeden Wert d ≤ 17 aus.

**hergeleitet (Teilreduktion q = 5, 6).** Jeder der folgenden Schritte schließt einen Teil aus. Übrig bleiben Zustände mit allen fünf Eigenschaften:

1. ρ⁺ ≥ 8, also e ≥ 1. Bei ρ⁺ = 7 gibt HH9 mit s = 2 einen konstanten Zweikern, und KZ widerspricht.
2. Ist dim S = 1, so hat jede konstante Zweierscheibe in S^⊥ den Rang q ≤ 6. Nach CS-Z darf man Z in S^⊥ frei wählen. Eine Scheibe mit q = 7 fiele nach dem ersten Teil dieses Abschnitts.
3. Ist γ = 1 und dim S = 2, so ist B_z konstant (RP) und D(v) = D^c(v) ∩ B_z^⊥ für jedes v ∈ Z konstant der Dimension 2 (FR-konstant). Für jedes v ∈ Z ist dann der größte Paarrang ρ_v ≤ 6, sonst gäbe der Transport einen konstanten generischen Zweikern. Bei q = 6 folgt daraus B_z ⊆ J₀. Begründung: Für jedes x gilt ρ_v ≥ q + dim B_x|_{N_v}. Das ist der niedrigste Term des Schurkomplements, wie in VAR9, nur als Untergrenze gelesen. B_z|_{N_v} ≠ 0 gäbe also ρ_v = 7.
4. Ist γ = 0, dim S = 2 und q = 6, so ist B_c ⊆ J₀. Sonst wäre für generisches v ∈ Z B_c|_{N_v} ≠ 0. Dann wäre B_z|_{N_v} = B_c|_{N_v}, denn dim B_z|_{N_v} ≤ 3 − 2 = 1. Damit wäre D(v) konstant und ρ_v = 7, und Transport und KZ widersprechen.
5. Ist ρ⁺ = ρ + e, so gilt dim G^c ≥ 4 (GL).

**offen.** Diese Bedingungen schließen q = 5, 6 nicht aus. Bei γ = 0 ist dim G^c = g − 1 = 4 (q = 6) bzw. 5 (q = 5), verträglich mit GL. Die gescheiterten Wege stehen in `versuche/V-R4M9-schlupf-eins-rho7.md`.

## 6. Rechenkontrolle

**gerechnet.** Ein Rechenblock, Python 3, unter fünf Minuten, Arbeitsskript außerhalb des Repos. Das Skript zählt alle Teilräume K̄ ⊆ Sym²(F²)⊗F² der Dimension k = 2, …, 5 über GF(2) vollständig auf. Für GF(3) nimmt es 200 000 Stichproben von Spannmengen; die Zahl der gefundenen Teilräume stimmt für k = 2, 3, 4 mit der Gesamtzahl der Teilräume überein. Es bestimmt den Kern von (F²)⊗K̄ → Sym³(F²)⊗F². Ausgabe:

```text
p 2 k 2 subspaces 651 max syz 1
p 2 k 3 subspaces 1395 max syz 2
p 2 k 4 subspaces 651 max syz 2
p 2 k 5 subspaces 63 max syz 3
p 3 k 2 subspaces 11011 max syz 1
p 3 k 3 subspaces 33779 max syz 2
p 3 k 4 subspaces 11011 max syz 2
p 3 k 5 subspaces 364 max syz 3
```

Für k = 3, 4, 5 trifft das genau die Schranke λ aus §4.5. Bei k = 2 gibt es in K̄ Syzygien vom Rang 2 (etwa K̄ = span(u₁L, u₂L)). Sie heben sich nicht nach K_Q, weil (c) sie dort verbietet. Deshalb benutzt §4.6 bei k ≤ 2 nur 4.3 (c). Die Rechnung ersetzt den Beweis nicht.

Kern des Skripts:

```python
# basis Sym2: u1^2,u1u2,u2^2 ; Sym3: u1^3,u1^2u2,u1u2^2,u2^3 ; C = F^2
def mul(lin, q):                     # (a,b) * q, q in Sym2 x C (len 6)
    out = [0]*8
    for c in range(2):
        q0, q1, q2 = q[3*c:3*c+3]; a, b = lin
        r = [a*q0, a*q1 + b*q0, a*q2 + b*q1, b*q2]
        for i in range(4): out[4*c+i] = (out[4*c+i] + r[i]) % p
    return out
# for each k-dim subspace with basis B:
#   syz = 2k - rank([mul(l, q) for q in B for l in [(1,0),(0,1)]])
```

## 7. Zustände, die offen bleiben

| Profil (ρ,l,h,δ,s) | offen | zusätzliche notwendige Bedingungen |
|---|---|---|
| (7,11,16,0,2) | q = 5, 6; γ = 0, 1 | ρ⁺ ≥ 8, e ≥ 1; bei dim S = 1 hat jede Zweierscheibe in S^⊥ den Rang ≤ 6; bei γ = 1, dim S = 2: B_z konstant, D(v) konstant der Dimension 2 und ρ_v ≤ 6 für alle v ∈ Z, bei q = 6 dazu B_z ⊆ J₀; bei γ = 0, dim S = 2, q = 6: B_c ⊆ J₀; bei ρ⁺ = ρ + e: dim G^c ≥ 4 |

Geschlossen nach dieser Herleitung, relativ zu den Eingängen in §1.2: (6,10,15,1,1), (6,10,15,1,2), (6,11,16,1,1), (6,11,16,1,2) ganz, und (7,11,16,0,2) bei q = 7. Die Zeile oben nennt notwendige Bedingungen, keine Realisierbarkeit.

## 8. Prüfpflicht

Besonders zu prüfen, in dieser Reihenfolge:

1. §4.4: Die Lift-Wahl mit Z-Faktor vorn und der Schluss von Q20-hull auf die Injektivität von Q_D auf V' über F. Q20-hull spricht über konstante Lifts und R⁺. Der Schritt R⁺|_{V'} = R^c|_{V'} braucht nur G_z ⊆ S_Z⊗Y*.
2. §4.5 und §4.6: die Bilanz (BIL), insbesondere 𝒞 ∩ ker π ⊇ 𝒞_* und die Ränge r(e₀). Weiter die Injektivität der Reduktion auf Syzygien (Rang-2-Syzygien in Z⊗K_Q).
3. §4.7: Schritt 1 (Nullteiler modulo (x, x')) und Schritt 2 (Pfaff-Form, total singuläre Ebene, auch in Charakteristik 2).
4. §3: der Dualisierungsschritt R⁺ ∩ (Π^⊥⊗Y*) ⊆ R_z und die Halbstetigkeit auf Gr(2, k⁴).
5. §2.2 Teil 3: Gleichheitsschluss auf der Hülle bei d = 6 und Übertragung in die echte Auswertung.
6. §5.1: Übertragung von 4210 §3.3 auf m = 9, besonders δ_V = j_V und die Striktheit.

Abbruch: Je Zustand habe ich höchstens zwei Ansätze verfolgt. Ansatz 1 ist die Hülle (HH9, CT, GL), Ansatz 2 der konstante Zweikern mit KZ, bei q = 7 über den Transport. AG9 ist eine Fallreduktion im Hüllenansatz für q = 5. Keine Suche nach Verfahren, keine Realisierbarkeitsbehauptung, kein Statuswechsel.

## Verbrauch

Ein Rechenblock unter fünf Minuten (§6). Keine Subagenten, keine Fremdmodell-Anfragen.

Gelesen habe ich `CLAUDE.md`, den Auftrag, `versuche/` (Liste und Kopfzeilen; nichts zur Familie ⟨4,2,m⟩) und die in §1.2 genannten Berichte und Gegenlesungen. `STATUS.md`, `LOG.md`, `pruefvermerke/` und Begleitchat-Lesenotizen habe ich nicht gelesen. Prüfurteile aus dem Projektgedächtnis waren nicht eingeblendet.
