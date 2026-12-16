Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung (KD) und (K-DG), Stapleton + 2 und + 3, ⟨4,4,5⟩ ≥ 44 (Claude Code, Opus 5.5)

## 0. Lesestand und Abgrenzung

- Lesestand: `f8c2c2d85ca4c5362a2a8de8c3c6457720799022` auf `main` (Merge von Pull Request #1368). Das ist der erste Commit in der Hauptlinie von `main`, der `erkundung/format-npm/auftrag-opus-gegenlesung-stapleton-kdg.md` enthält. Die Datei kam mit `9ca699a5a0556c3d6a0d41c5f5543720c31f1a84` hinzu. Gegenstand und Gegenmodell sind zwischen beiden Commits unverändert.
- Gelesen habe ich `CLAUDE.md`, den Auftrag, den Gegenstand `antigravity-stapleton-potential.md` vollständig (im Folgenden AG), dazu `chatgpt-stapleton-plus-eins.md` (S1), `chatgpt-stapleton-plus-zwei.md` (S2), meine frühere Gegenlesung `opus-gegenlesung-stapleton-plus-zwei.md` und `versuche/V-NPM-kneser-rest-gross-j.md`. Aus `chatgpt-literaturwache-stapleton-plus-eins.md` habe ich nur die Zeilen zu ⟨4,4,5⟩ und zu Nazarov gelesen.
- Bewusst nicht gelesen habe ich die Lesenotizen des Begleitchats und die Antigravity-Lesungen zu S1, außerdem `STATUS.md`, `LOG.md`, `pruefvermerke/` und `archiv/`. Aus dem Projektgedächtnis wurde mir nichts eingeblendet.
- Die S1-Eingänge (1), (2), (4)–(8), (10), (12), S1 §5 und S1 §7 sowie aus S2 die Aussagen (DG) und (Q-out) nehme ich als gegengelesen hin. Sie hängen nicht von e ab, außer (4), (6), (8) und (12), die e ausdrücklich enthalten. §1 von AG (Bruchstellen von (DG) und (Q-out)) ist nicht Prüfpunkt. Ich habe ihn nur so weit gelesen, wie die Prüfpunkte ihn brauchen.
- Gerechnet wurde in zwei Blöcken von zusammen etwa 25 Minuten (§7). Skripte und Abrufe liegen nur im Scratchpad der Sitzung.

## 1. Gesamturteil

**Der Kern trägt.** Lemma (K-DG) folgt nach meiner Lesung aus dem Satz von Mirandola–Zémor, und dessen Wortlaut passt zur Anwendung. Die Folgerung σ_w ≥ d − l/a stimmt bei e = d. Damit folgen über jedem Körper, relativ zu S1, S2 und Mirandola–Zémor:

1. (KD) allein, ohne Kneser-Satz: R(⟨n,p,m⟩) ≥ (n+p)m + n für m ≥ n ≥ 5 und ⌊(n−1)/2⌋ + 2 ≤ p ≤ n.
2. (K-DG): dieselbe Schranke für alle p ≥ 4, n ≥ 5, m ≥ m₀(n,p) und für p = 3, n ≥ 7, m ≥ m₀(n,3). Die Formel für m₀ stimmt, und die Schwellen sind scharf für die benutzten Filter.
3. R(⟨4,4,5⟩) ≥ 44. Die Herleitung braucht den Kneser-Fall Δ = 1. Mit (KD) allein bleibt ein zweites Profil übrig.

Zur Stapleton + 3-Teilfamilie gibt AG nur eine Skizze und Abzählungen bei einzelnen m. Für ⟨6,6,m⟩ habe ich die Aussage R ≥ 12m + 7 für **alle** m ≥ 8 von Hand nachgerechnet (§5.2). Die allgemeine Familie „n = p ≥ 6, m ≥ 2n“ ist nicht hergeleitet.

**Erste Lücken (keine bricht einen der Sätze 1–3):**

- Prüfpunkt 1: Im ungeraden Fall wird der Schritt σ_w = 0 mit „j ≥ (d+3)/2“ begründet. Das ist nicht hergeleitet. Die Reparatur ist einfach (§2).
- Prüfpunkt 2: Die Beweisskizze zu „alle p ≥ 4, n ≥ 5“ lässt den Fall n = 5, p ≥ 6 aus. Er ist leicht zu schließen (§3.5).
- Prüfpunkt 4: S+3 ist für die genannte Familie nur numerisch belegt.
- Prüfpunkt 5: Das Gegenmodell ist richtig und trägt für den Groß-j-Zweig. Die Aussage im Versuch, alle Restprofile bei p = 3, n ∈ {4, 5} lägen dort, ist falsch. Es bleiben je 7 bzw. 10 Profile mit l < ad übrig, die das Modell nicht erfasst (§6).

Zur Literatur: In den Quellen, die ich einsehen konnte, ist die beste Allkörper-Untergrenze für ⟨4,4,5⟩ 41 und die beste über F₂ 43. Die 44 läge darüber. Ein Neuheitsnachweis ist das nicht (§4.3).

Dies ist eine einzelne Gegenlesung. Sie ersetzt keine Prüfung nach Abschnitt 5 des Protokolls und setzt keinen Status.

## 2. Prüfpunkt 1: (KD)

**Urteil: trägt. Erste Lücke: die Begründung „j ≥ (d+3)/2“ im ungeraden Fall. Reparatur unten.**

**Aussage.** Ist Δ = 0, also 𝒜D^∨ = D^∨, so ist D^∨ ein Modul über der von 𝒜 erzeugten Unteralgebra von F^S (S = supp D^∨). Diese Unteralgebra hat eine Basis aus disjunkten 0/1-Projektoren. Das ist Mirandola–Zémor Lemma 2.7 mit einem halbseitigen elementaren Beweis, ebenso über Lagrange-Interpolation. Auf jedem Atom I_ν sind alle q_x konstant. Also gilt d_ν = 1 für jeden Block, und die Blockauswahl aus dem (K-DG)-Beweis (§3.2, Schritte 3–5) gibt ohne Kneser-Satz

l ≥ min(ad, d + (a−1)j), falls w < d.

Ein Element von D^∨ ∩ F^{I_ν} verschwindet unter (Ŵ*)⁻¹ auf K_ν ⊗ Y mit einer Hyperebene K_ν. Es ist also ein Rang-1-Funktional ℓ_ν ⊗ ψ. Das stimmt.

**Die Verschiebung um eins.** S2 deckt a ≥ ⌊d/2⌋ + 2 ab. Neu ist a = ⌊d/2⌋ + 1 für d ≥ 4.

- *d = 4, a = 3* (n = 5, p = 4). Erledigt in AG §2.1.3 Punkt 2 (§3.5 unten). Dort wird Kneser nur im Fall σ_w = 0 benutzt, also bei Δ = 0. Der Fall σ_w = 1 geht ohne Kneser über (Q-out) und (7). Der Fall gehört also zu (KD).
- *d gerade ≥ 6, a = d/2 + 1.* S2 §5.1 lässt nur (Rand) übrig. Dort ist w = −d/2 und h − d² = −d/2, also σ_w = 0 und damit Δ = 0. Es gilt j = m − d/2 ≥ d/2 + 1, und (KD) verlangt l ≥ min(ad, d + (d/2)j) > d = l. Widerspruch. Das stimmt.
- *d ungerade ≥ 5, a = (d+1)/2.* Es gilt a ≥ 3, also nach S2 §4.1 l ≤ d + 5 < 3d ≤ ad. Der Klein-j-Zweig gilt.
  - (P+ mit Schlupf) lautet δ + (d−2)u + (d−4)q/2 + σ_w ≤ (d+1)/2.
  - *σ_w ≥ 1:* Wegen d − 2 > (d−1)/2 folgt u = 0. Weiter ist δ ≤ (d−1)/2 und k ≤ d + (d−1)²/2 < (d+1)²/2 ≤ am, also s > 0. Wegen (d−1)(d−4)/2 ≥ 2 folgt k + l ≤ 2d + (d−1)(d−1)/2 < 2d + d(d−1)/2 = Q_n − 1. Das widerspricht (Q-out). Das stimmt.
  - *σ_w = 0:* AG schließt mit „da j ≥ (d+3)/2 ⇒ d + (a−1)j ≥ d + 8 > l“. **Die Schranke j ≥ (d+3)/2 wird nirgends hergeleitet.** In meiner Abzählung gilt sie für alle Restprofile mit σ_w = 0 vor (KD) (d = 5, 7, 9), aber das ersetzt die Herleitung nicht.
  - *Reparatur:* Die Rechnung aus (K-DG-Kette) gilt unverändert. Mit Sternbudget und m ≥ d + 1 ist d − σ_w + (a−1)j − l ≥ a − 1 ≥ 1 (§3.3). Also gilt l < d + (a−1)j. Bei σ_w = 0 ist Δ = 0, und (KD) verlangt dann l ≥ ad. Das widerspricht l < ad. Gebraucht wird nur (KD). Bei d = 5 lässt (P+ mit Schlupf) für σ_w = 0 auch u = 1 zu. Die Reparatur deckt das mit ab, denn sie braucht u = 0 nicht.

**Abzählung.** Mit genau den Filtern aus S1 und S2 (ohne (W), (P+), (K-P+)) und (K-DG) nur bei σ_w = 0 (also (KD)) sind für d = 3..12, m = d+1..d+4 genau die Paare mit a ≥ ⌊d/2⌋ + 1 und d ≥ 4 profilfrei (§7).

## 3. Prüfpunkt 2: (K-DG)

**Urteil: trägt. Erste Lücke: in der Fallrechnung zu §2.1.3 Punkt 2 fehlt der Fall d = 4, a ≥ 5. Reparatur in §3.5.**

### 3.1 Wortlaut des Kneser-Satzes gegen seine Anwendung

Ich habe arXiv:1501.06419v2 abgerufen und gelesen (§§2.3 und 3, S. 5–9).

- **Lemma 2.7:** „Any K-subalgebra of Kⁿ admits a K-basis of disjoint projectors.“ Es gilt für jeden Körper K.
- **Lemma 2.10:** Ein Code C ⊆ Fⁿ mit vollem Träger zerfällt als C = π₁C ⊕ … ⊕ π_hC, wobei π₁, …, π_h eine Basis disjunkter Projektoren von St(C) ist. Jeder Summand πᵢC hat in F^{|supp πᵢ|} trivialen Stabilisator und vollen Träger.
- **Theorem 3.3:** „Let S, T ⊆ Kⁿ be non-zero K-vector spaces. Then dim ST ≥ dim S + dim T − dim St(ST).“ Dabei ist St(V) = {x ∈ Kⁿ : xV ⊆ V}. Es gibt keine Bedingung an K, und der Beweis behandelt endliche Körper ausdrücklich über K(t) und Lemma 2.9.

Angewandt wird der Satz in F^{I_ν} auf 𝒜_ν und D_ν, beide ungleich null, mit G_ν = 𝒜_νD_ν und St(G_ν) = F·1_{I_ν}. Das passt zum Wortlaut. Lemma 2.10 wird auf G in F^S angewandt, und G hat dort vollen Träger. Auch das passt. Die Zitierung in AG ist richtig.

### 3.2 Stabilisator-Blockzerlegung und Segre-Inzidenz

Ich gehe den Beweisentwurf in AG §2.1.1 Schritt für Schritt durch.

1. **Träger.** D^∨ ⊆ G wegen 1 ∈ 𝒜, und G = 𝒜D^∨ hat keinen größeren Träger. Also supp G = supp D^∨ = S, und S ≠ ∅ wegen j ≥ 1. St(G) in F^S enthält 1_S. Deshalb überdecken die Projektoren 1_{I_ν} ganz S. Weiter gilt G_ν = 1_{I_ν}G = G ∩ F^{I_ν} und j_ν ≥ 1. Das stimmt.
2. **Kneser-Budget.** 1_{I_ν}(𝒜D^∨) wird von den Produkten (1_{I_ν}α)(1_{I_ν}δ) aufgespannt, also G_ν = 𝒜_νD_ν. Stabilisiert c ∈ F^{I_ν} den Raum G_ν, so stabilisiert c, durch null fortgesetzt, ganz G. Also ist c ein Vielfaches von 1_{I_ν}. Theorem 3.3 gibt e_ν := d_ν − 1 ≤ j_ν − dim D_ν. Summiert gilt Σ e_ν ≤ j − Σ dim D_ν ≤ j − dim D^∨ = Δ, denn D^∨ ⊆ ⊕ D_ν. Das stimmt.
3. **Verschwindungsräume.** Die Abbildung x ↦ 1_{I_ν}q_x geht surjektiv auf 𝒜_ν, also codim K_ν = d_ν. Ŵ* ist injektiv mit Bild 𝒦^⊥ ⊇ G, also zerfällt R = ⊕ R_ν mit dim R_ν = j_ν. Für v ∈ G_ν, x ∈ K_ν und y ∈ Y gilt φ_v(x⊗y) = ⟨v, q_xD_y⟩ = 0. Das benutzt die Brent-Identität Ŵ(q_xD_y) = x⊗y aus S1 §4.3. Das stimmt.
4. **Segre-Inzidenz.** Ich nehme Blöcke mit C_r = Σd_{νᵢ} ≤ d und S_r = Σj_{νᵢ} > w. Ihr gemeinsamer Verschwindungsraum K hat Dimension ≥ d + 1 − C_r ≥ 1. Für x ∈ K gilt rk T(x) ≤ j − S_r, also dim ker T(x) ≥ S_r − w ≥ 1. Auf einer dichten offenen Teilmenge von ℙ(K) ist der Rang konstant und der Kern ein Bündel. Das projektive Bündel ℙ(ker^{⊕a}) hat Dimension ≥ (d − C_r) + a(S_r − w) − 1. Es liegt über die Segre-Einbettung im Nullort von R^{⊕a}. Die B_* = l − aw Ergänzungsformen dürfen dort keine gemeinsame Nullstelle haben, wegen (SN) nach Skalarerweiterung. Das ist dasselbe Argument wie in (DG), das ich in der S2-Gegenlesung geprüft habe, nur mit linearem statt determinantiellem Rangabfallort. Der Dimensionssatz gibt l ≥ d − C_r + aS_r. Das stimmt.
5. **Blockauswahl.**
   - *Fall 1* (Σd_ν ≤ d): Alle Blöcke, S_M = j > w wegen m ≥ 1, C_M ≤ M + Δ und M ≤ j. Daraus folgt l ≥ d − Δ + (a−1)j. Die Voraussetzung w < d − Δ wird hier nicht gebraucht.
   - *Fall 2* (Σd_ν > d): Ich sortiere die e_ν aufsteigend. Wegen e₁ ≤ Δ ≤ d − 1 ist r ≥ 1. Aus der Maximalität von r folgt r ≥ d − Σ_{i≤r+1} e_i ≥ d − Δ, also S_r ≥ r ≥ d − Δ > w. Dann gilt l ≥ aS_r ≥ a(d − Δ). Das stimmt.
   - *Ersetzen von Δ durch σ_w:* Es gilt σ_w = j − (m − de + h) ≥ j − dim D^∨ = Δ nach S1 (4). Die rechte Seite fällt in Δ, und die Voraussetzung wird für größeres Δ nur strenger. Das Ersetzen ist zulässig.

*Präzisierungen (keine Lücken):* „Stab(G)“ sollte von Anfang an in F^S und nicht in F^N stehen. In F^r kämen die Koordinaten außerhalb von S als freie Richtungen hinzu. In Schritt 4 sollte der generische Rang r₀ auf ℙ(K) ausdrücklich genannt sein, wie in (DG).

### 3.3 Die Ungleichung σ_w ≥ d − l/a

Sie gilt bei e = d, d ≥ 4, a ≥ 2, m ≥ d + 1. Ich nehme σ_w < d − l/a an. Wegen l ≥ d folgt σ_w ≤ d − 1, und wegen B_* ≥ 0 folgt w ≤ l/a < d − σ_w. Mit h ≥ (d−1)(d+u) + δ + (d−2)q/2 gilt

d − σ_w + (a−1)j − l ≥ (a−1)(m−d) + (a−2)σ_w + [(a−1)(d−1)−1]u + (a−1)δ + [(a−1)(d−2)/2 − 1]q ≥ a − 1.

Alle Koeffizienten sind ≥ 0. Der letzte ist für a = 2, d = 4 genau null. Also gilt j ≥ 1, und (K-DG) erzwingt l ≥ a(d − σ_w). Das widerspricht der Annahme. Das stimmt. „Bedingungslos“ in AG §0 heißt hier: für e = d und m ≥ n. Für e = d + 1 braucht derselbe Schritt m ≥ 2d + 1 oder Zusatzwissen (§5.2).

(P+ mit Schlupf) und (K-P+) folgen durch Einsetzen. (G+) braucht dabei (W) und den Klein-j-Zweig. Das habe ich nachgerechnet.

### 3.4 Formel für m₀(n,p)

- **p ≥ 4.** Ist d ≥ a(a−1), so folgt aus (K-P+) zuerst u = 0, denn d − 2 − 1/a > d/a − a + 1. Dann gilt δ ≤ ⌊d/a − a + 1⌋ und k ≤ d + (d−1)⌊d/a − a + 1⌋. Ab m ≥ m₀ ist am größer, also s > 0. Wegen (d−1)((d−4)/2 − 1/a) ≥ 10/3 und d/a − a + 1 ≤ d/3 − 2 < d/2 widerspricht das (Q-out). Ist d < a(a−1), so ist die rechte Seite von (K-P+) negativ, und es bleibt nichts übrig. Die Formel stimmt.
- **„m₀ = n, sobald n ≤ 2p² − 6p + 6“.** Das ist eine hinreichende Bedingung, und sie stimmt. Mit f(d) = (d−1)(d − a² + a) − a(a−1)d − a² gilt f(0) = f(2a² − 2a + 1) = −a < 0, und f ist konvex. Die tatsächliche Grenze liegt höher: n ≤ 15 bei p = 4 (wie in AG), n ≤ 28 bei p = 5, n ≤ 45 bei p = 6.
- **p = 3.** Für d = 6 ergibt sich l ≤ 11 aus (12+) und (10). Für d ≥ 7 gilt u + q ≤ 5. Weiter erzwingt (K-P+) mit a = 2 u = 0 und δ ≤ ⌊d/2⌋ − 1. Daraus folgt k + l ≤ Q_n − d < Q_n − 1 bei s > 0. Die Werte m₀ = 9, 10, 15, 17, 24 für n = 7, …, 11 stimmen.
- **Abzählung.** Für a = 3..6, d = 4..24 und für a = 2, d = 6..13 sind alle m ∈ [m₀, m₀ + 11] profilfrei. Wo m₀ > n ist, bleiben bei m₀ − 1 jedes Mal Profile übrig (18 Fälle). Die Schwelle ist für diese Filter also scharf. In den Beispielen, die ich ausgegeben habe, ist es genau ein Profil mit s = 0, etwa bei ⟨7,3,8⟩ mit δ = 2, k = 16.

### 3.5 Fallrechnung AG §2.1.3 Punkt 2 und die Lücke d = 4, a ≥ 5

- **d = 4, a = 3** (n = 5, p = 4).
  - Ohne (10) wäre aus (12+) auch u = δ = 0, q = 8, l = 12 möglich. Dann ist k = 4 und s = 3m − 4 ≥ 2, und (10) schließt es aus. So ist „aus (12+) und (10) folgt l ≤ 11“ gemeint. Es stimmt.
  - Danach gilt 2u + δ + σ_w ≤ 2, und daraus k ≤ 10 und s ≥ 5. Mit (10) folgt (δ, σ_w) ∈ {(1,0), (1,1), (2,0)}.
  - Fall (1,1): q ≥ 3 und w ≥ q − 2. Dann ergibt (7) l ≥ 2q + 2, also q ≤ 2. Widerspruch.
  - Fall σ_w = 0: (K-DG-Kette) ergibt l ≥ 12. Widerspruch.
  - Das stimmt.
- **d ≥ 5, a ≥ 3.** Das stimmt, siehe §3.4. Es deckt auch a > d ab, denn dann ist d < a(a−1).
- **Lücke.** Der Satz nennt „alle p ≥ 4, n ≥ 5“. Die Skizze behandelt bei n = 5 nur p = 4, und S2 §4.2 deckt p = 5 ab. **Der Fall n = 5, p ≥ 6 (d = 4, a ≥ 5) fehlt.** Es ist die ungünstige Orientierung.
  - *Reparatur:* (12+) lautet (3a−1)u + aδ + (a−1)q ≤ 4(a+1). Daraus folgt q ≤ 6 und l ≤ 11 < 4a. (P+) lautet dann δ + 2u ≤ 5 − a ≤ 0, also u = δ = 0 und k = 4. Dann ist s = am − 4 ≥ 2, und (10) verlangt k ≥ 7. Widerspruch, sogar ohne Kneser.
  - Die Abzählung bestätigt es für a = 5..9 und m = 5..14.

## 4. Prüfpunkt 3: ⟨4,4,5⟩ ≥ 44

**Urteil: Die Herleitung trägt. Erste Lücke: keine.**

### 4.1 Die Herleitung

Ich setze d = a = 3, m = 5, e = 3, r = 43, b = 15. Kürzere Längen schließt S1 aus, denn S1 gibt 8·5 + 4 − 1 = 43.

- l ≤ m + e = 8 < 9 = ad, also w ≤ 2.
- (12+) lautet 5u + 3δ + q/2 ≤ 12. Daraus folgt k ≤ 3 + u + 2δ ≤ 11 und s ≥ 4. Mit (10) gilt k ≥ 5.
- Sternbudget: h ≥ 6 + 2u + δ + ⌈q/2⌉. Daraus folgt w ≥ −3 + 2u + δ + ⌈q/2⌉ + σ_w.
- Die Rechnung „(3 − σ_w + 2j) − l ≥ 4 + σ_w + 3u + 2δ + (2⌈q/2⌉ − q)“ stimmt. Es folgt σ_w ≥ 3 − l/3, also σ_w ≥ 1, und σ_w ≥ 2 bei l ≤ 5. Dabei geht (K-DG) mit Δ ≤ 1 ein.
- w ≤ −1 ist unmöglich: Es bleibt nur (δ, q, σ_w) = (1, 0, 1) mit l = 3, und das widerspricht σ_w ≥ 2.
- Für w ≥ 0 gilt nach (7) l ≥ 5 + 2w. Die vier Fälle l = 5, 6, 7, 8 habe ich einzeln nachgerechnet. Übrig bleibt genau u = 0, δ = 1, q = 4, l = 7, k = 5, h = 9, w = 1, σ_w = 1, s = 10.

**Anwendbarkeit von S1 §7.3 bei a = 3.** S1 §7 ist für a = 2 geschrieben. §7.3 braucht aber nur Folgendes:

- d = 3, ρ = 3, δ = 1, k = 5 = 2d − 1 und s ≥ 2. Daraus folgen nach S1 (10) 𝒜B(D_R) = B, der gemeinsame Spann der Gᵢ gleich U' und (11). Das gilt für jedes a.
- Die Büschel-Normalform aus §7.1 mit D_f = 0, C_fB_f = 0 und im B_f = T. Sie hängt nur von ρ = max rk F_x und dim N = 2 ab.
- q = dim(im C₂ + im C₃) = 4. Weil jedes Cᵢ auf T verschwindet, ist rk Cᵢ ≤ 2. Daraus folgen rk Cᵢ = 2 und disjunkte Bilder.

Die a-abhängige Schranke 2h ≤ 12 + l aus §7.1 wird in §7.3 nicht gebraucht. Der Schluss ist dann wörtlich derselbe: G₁, G₂, G₃ bilden in M₀ = T ⊕ N ab, und dim M₀ = 3 < 5 = dim U'. Ich halte die Übertragung für richtig.

**Abhängigkeiten (Abzählung, §7).** Mit allen Filtern bleibt genau dieses Profil, und zwar auch ohne (DG) oder ohne (Q-out). Mit (KD) allein bleibt zusätzlich das Profil u = 0, δ = 1, q = 2, l = 5, k = 5, w = 0, σ_w = 1. (K-DG) mit Δ = 1 schließt es aus: l ≥ min(6, 12). Der Satz braucht also Theorem 3.3 von Mirandola–Zémor, nicht nur (KD). Ohne Kneser bleiben 15 Profile.

Die Nebenbemerkung zu ⟨4,4,4⟩ ≥ 36 stimmt ebenfalls (ein Profil, dasselbe, durch §7.3 ausgeschlossen). Peng–Wu haben dort schon 37.

### 4.2 Abgleich der Zahl mit der Literatur, nur eingesehene Quellen

| Quelle (selbst abgerufen) | Was dort steht | Folgerung für ⟨4,4,5⟩ |
|---|---|---|
| Lille-Katalog, [fmm.univ-lille.fr](https://fmm.univ-lille.fr/) und [4x4x5.html](https://fmm.univ-lille.fr/4x4x5.html), abgerufen am 16.12.2026 | Nur Obergrenzen. ⟨4×4×5:61⟩ nach Novikov u. a. (AlphaEvolve 2025). Keine Spalte und kein Eintrag für Untergrenzen. | Kein Untergrenzenwert. AG nennt für Lille 60 (Perminov). Der Katalog zeigt am Abruftag 61. Das ändert nichts an der Untergrenze. |
| Peng–Wu, [all-field-matmul-lower-bounds.tex](https://github.com/zxcipo753/all-field-matmul-lower-bounds/blob/main/all-field-matmul-lower-bounds.tex), Hauptzweig | `th:main`: ⟨3,3,4⟩ ≥ 26, ⟨3,4,4⟩ ≥ 32, ⟨4,4,4⟩ ≥ 37 über jedem Körper. In der Einleitung zitiert: Bläser 2003, R(⟨n,m,n⟩) ≥ 2mn + 2n − m − 2 für m ≥ n ≥ 3. Substitution gewinnt 4 je Dimensionsschritt („⟨3,4,4⟩ ≥ 4 + 26 = 30“). Keine Aussage zu ⟨4,4,5⟩. | Allkörper: ⟨4,5,4⟩ ≥ 40 + 8 − 5 − 2 = 41 (Bläser, nur über Peng–Wu gesehen). Substitution aus ⟨4,4,4⟩ ≥ 37 gibt ebenfalls 41. |
| Wu–Peng, [README](https://github.com/zxcipo753/binary-matmul-lower-bounds/tree/v1.1.0) und `binary-matmul-lower-bounds.tex`, v1.1.0 | R_{F₂}(⟨3,4,4⟩) ≥ 32, R_{F₂}(⟨4,4,4⟩) ≥ 39. Keine Aussage zu ⟨4,4,5⟩. | Über F₂ durch Substitution 43. |
| S1 (intern, ungeprüft) | (n+p)m + n − 1 | 43 über jedem Körper. |

**Nicht eingesehen** habe ich Stapletons Arbeit (Zenodo antwortete mit 403), Bläsers Originale, Nazarov (2023) (mathnet.ru war nicht erreichbar) und Perminov 2026. Stapletons behauptete Formel ergäbe 42.

### 4.3 Neu, gleich oder schwächer?

- **Allkörper:** In den eingesehenen Quellen ist 41 die beste veröffentlichte Zahl. Mit S1 sind es intern 43. Die 44 läge eine Einheit über S1 und drei über dem eingesehenen Stand. Sie wäre also **neu**, soweit ich sehen kann.
- **Über F₂:** 44 liegt eine Einheit über 43 aus Wu–Peng mit Substitution. Auch das wäre neu, soweit ich sehen kann.
- **Vorbehalte:** Das ist kein Neuheitsnachweis. Nazarov betrifft genau endliche Körper und ist offen. Die 44 hängt an S1, an (K-DG) mit Kneser und an S1 §7.3, und keiner dieser Teile ist nach Abschnitt 5 geprüft.

## 5. Prüfpunkt 4: Stapleton + 3

**Urteil: Für ⟨6,6,m⟩, m ≥ 8 trägt die Aussage; die Handrechnung steht in §5.2. Erste Lücke: Für die übrige Teilfamilie gibt AG §3.1 keine Herleitung, nur eine Skizze und Abzählungen bei einzelnen m.**

### 5.1 Die Teilfamilie in AG

- Die Skizze in AG §3.1 benutzt bei e = d + 1 dieselben Filter wie bei e = d. (W) gilt dort aber nicht mehr: w kann bis −2d fallen, und dann ist (DG) mit v = 1 − w nicht zulässig. Ersetzt wird (W) durch „w ≥ −d/2 − d/a“. Das mischt (Q-out) mit dem Sternbudget, und eine saubere Herleitung fehlt.
- Auch (K-DG-Kette) gilt bei e = d + 1 nicht ohne Weiteres. Der Term (a−1)(m − 2d) wird für m ≤ 2d negativ.
- Die Behauptung „alle m ≥ 8“ für ⟨6,6,m⟩ stützt sich auf eine endliche Abzählung.
- Die Tabellen in AG §5 nennen „n = p ≥ 6, m ≥ 2n“. Dafür gibt es keine Rechnung.

**Meine Abzählung** mit e = d + 1 und denselben Rohfiltern wie in §7:

- d = a = 5: profilfrei für m = 8..40. Bei m = 6, 7 bleiben 13 bzw. 3 Profile, alle mit j = 0. Das stimmt mit AG überein.
- Die übrigen Punkte aus AG sind profilfrei: (d,a,m) = (6,6,12), (7,6,14), (7,7,14), (8,7,16), (8,8,16), (9,7,18), (9,8,18), (9,9,18).
- Für d = a = 5..10 ist jedes m ab etwa 1,6d bis 3d + 2 profilfrei. Das passt zu „m ≥ 2n“, ist aber nur numerisch.
- Für a = d − 1 bleibt es schwächer: Bei d = 5, a = 4 überleben Profile bis m = 17, dem Ende des abgezählten Bereichs.
- Die e = d + 2-Zahl 661 bei d = a = 5, m = 15 reproduziere ich.

### 5.2 Beispiel durchgerechnet: R(⟨6,6,m⟩) ≥ 12m + 7 für alle m ≥ 8

Ich setze d = a = 5, e = 6, r = 12m + 6, ρ = 5 + u, l = 5 + u + q und Q₆ − 1 = 20.

1. **Master.** (12) mit e = 6 lautet 19u + 5δ + 6,5q ≤ 55. Daraus folgt u + q ≤ 8, also l ≤ 13 < 25 = ad und w ≤ ⌊l/5⌋ ≤ 2.
2. **Stern.** h ≥ 20 + 4u + δ + 1,5q, also w = h − 30 + σ_w ≥ −10 + 4u + δ + 1,5q + σ_w.
3. **σ_w ≥ 5 − l/5.** Ich nehme das Gegenteil an. Dann ist σ_w ≤ 3 und w < 5 − σ_w. Es gilt
   5 − σ_w + 4j − l ≥ Φ := 4m − 40 + 3σ_w + 15u + 4δ + 5q.
   - Bei s ≥ 1 gibt (Q-out) mit k ≤ 5 + u + 4δ die Ungleichung 4δ ≥ 10 − 2u − q. Daraus folgt Φ ≥ 4m − 30 + 13u + 4q ≥ 2.
   - Bei s = 0 ist k = 5m ≥ 40, also δ ≥ 9 und Φ ≥ 28.
   - In beiden Fällen ist j ≥ 1 und l < 5 − σ_w + 4j. Dann erzwingt (K-DG) l ≥ 5(5 − σ_w), ein Widerspruch.
   - Also gilt σ_w ≥ 4 − (u+q)/5, und aus Schritt 2 folgt **w ≥ −6 + 3,8u + δ + 1,3q**.
4. **Obere Schranke für w.** Für −4 ≤ w ≤ 0 gibt (DG) mit v = 1 − w (c = 1 − w ≤ 5) l ≥ 9 + w. Für 0 ≤ w ≤ 2 gibt v = 1 l ≥ 9 + 4w. Also gilt **w ≤ u + q − 4**, sobald w ≥ −4.
5. **Abschluss.**
   - *w ≤ −5:* Aus Schritt 3 folgt 3,8u + δ + 1,3q ≤ 1, also u = q = 0 und δ ≤ 1. Dann ist k ≤ 9 < 5m, also s ≥ 1. (Q-out) verlangt k + l ≥ 20, aber k + l ≤ 14. Widerspruch.
   - *w ≥ −4:* Aus Schritt 3 und 4 folgt δ ≤ 2 − 2,8u − 0,3q, also u = 0 und δ ≤ 2. Dann ist k ≤ 13 < 5m, also s ≥ 1. (Q-out) gibt δ ≥ 2,5 − q/4. Zusammen folgt 0,05q ≤ −0,5. Widerspruch.

Gebraucht werden S1 (2), (4), (6), (12), S2 (DG), (Q-out) und (K-DG), und das über jedem Körper. (10) wird nicht gebraucht. Bei m = 7 kann Φ ≤ 0 sein. Das passt zu den j = 0-Profilen der Abzählung.

## 6. Prüfpunkt 5: Gegenmodell in `versuche/V-NPM-kneser-rest-gross-j.md`

**Urteil: Das Modell ist richtig und zeigt, was es für den Groß-j-Zweig zeigen soll. Erste Lücke: Die Behauptung, alle Restprofile bei p = 3, n ∈ {4, 5} lägen im Groß-j-Zweig, ist falsch. Damit reicht der Schluss „die Grenze l ≥ ad ist für diese Werkzeugfamilie nicht zu überwinden“ als Erklärung der Restlücke nicht aus.**

**Das Modell selbst.**

- *w = d.* Es gibt j = m + d Formen ℓ_ν ⊗ ψ_ν in allgemeiner Lage. Höchstens d der ℓ_ν verschwinden in einem Punkt x ≠ 0. Die übrigen ≥ m Formen ψ_ν spannen Y* auf. Also ist ker T(x) = 0 für jedes x, und R^{⊕a} hat auf der Segre-Varietät keine Nullstelle. Damit ist B_* = 0 mit (SN) verträglich.
  - (DG) ist leer, denn v(d + v) > d.
  - (K-DG) ist leer, denn w < d − Δ gilt nicht.
  - Die Blockstruktur mit d_ν = 1 ist dieselbe, die (KD) liefert.
- *w = d − 1.* Es gibt m + d − 1 Formen. Ein Kern tritt nur an den endlich vielen Punkten auf, an denen genau d der ℓ_ν verschwinden, und hat dort Dimension 1. Die Faser ist ein ℙ^{a−1}, und B_* = a allgemeine Formen haben dort keine gemeinsame Nullstelle.
- *w > d.* Dasselbe gilt sinngemäß.

Das stimmt. Es ist ein Modell für die Daten, die (DG) und (K-DG) benutzen: R, row M ⊇ R^{⊕a}, die Blockzerlegung und (SN). Es ist kein Modell einer Zerlegung. „Δ = 0“ folgt aus d_ν = 1 nicht. Es ist nur damit verträglich, und das ist der stärkste Fall. Für die Aussage über die Werkzeugfamilie reicht das.

**Wo die Restprofile liegen.** Ich habe die Filter aus S2 §5.3 einschließlich (HK+), (P-sub) und (Q-inner) zusammen mit (K-DG) nachgebaut. Meine Zahlen stimmen mit denen im Versuch genau überein: 12/13, 4/5, 94/155 und 135/221. Die Aufteilung nach Zweig zeigt aber Folgendes:

| Format | Restprofile | w ≥ d | w = d − 1, l ≥ ad | l < ad |
|---|---:|---:|---:|---:|
| n = p = 4, m = 6 | 12 | 9 | 2 | 1 (das §7.3-Profil) |
| n = 6, p = 3, m = 6/10 | 4/5 | 4/5 | 0 | 0 |
| n = 5, p = 3, m = 10 | 155 | 110 | 35 | **10** |
| n = 4, p = 3, m = 10 | 221 | 166 | 48 | **7** |

- Bei n = 4 und n = 5 mit p = 3 bleiben im Klein-j-Zweig Profile mit σ_w ∈ {1, 2} übrig. Ein Beispiel bei n = 5: u = 0, δ = 2, q = 2, l = 6, k = 8, w = 1, σ_w = 1. Das Gegenmodell erfasst sie nicht. Dort ist die Bruchstelle eine andere: Bei Δ ≤ σ_w = 1 ist (K-DG) zu schwach, und bei d ≤ 4, a = 2 gilt (K-DG-Kette) nicht.
- Hinzu kommen die s = 0-Profile unterhalb von m₀. Sie liegen ebenfalls im Klein-j-Zweig. Der Versuch nennt sie in Punkt 3.

*Reparatur des Versuchs:* Die Barriere-Aussage gilt für die Profile mit l ≥ ad. Das sind bei n = p = 4 alle bis auf das §7.3-Profil und bei n = 6, p = 3 alle. Für p = 3, n ∈ {4, 5} braucht es zusätzlich ein Werkzeug für σ_w ≥ 1 im Klein-j-Zweig. Ich ändere den Versuch nicht, denn der Auftrag erlaubt nur diese Datei.

## 7. Rechnung (zwei Blöcke, zusammen etwa 25 Minuten)

Es ist ein Python-Skript im Scratchpad. Es zählt alle ganzzahligen Profile (u, δ, q, k, h, w) mit σ_w = w − (h − de) ≥ 0 und wendet nur Rohfilter an:

- (12) über Stern und Master, also h zwischen ⌈(d−1)ρ + δ + (d−2)q/2⌉ und min(dl, binom(d,2)·k, ⌊(ade + l)/a⌋);
- ρ ≤ k ≤ min(am, ρ + (d−1)δ), δ ≤ min(ρ, (d−1)(k−ρ)), q ≤ (d−1)ρ, l ≤ m + e;
- (10) bei s ≥ 2 und (Q-out) bei s ≥ 1;
- −m ≤ w ≤ ⌊l/a⌋;
- (7) bei w ≤ d − 1, sonst l ≥ ad;
- (DG) für jedes zulässige v;
- (K-DG) mit Δ = σ_w, wenn j ≥ 1, σ_w ≤ d − 1 und w < d − σ_w. Im Modus „KD“ nur bei σ_w = 0.

(W), (P+) und (K-P+) habe ich **nicht** als Filter eingesetzt. Als Kontrolle reproduziert der Modus ohne Kneser die S2-Teilfamilie samt (Rand), wie in meiner S2-Gegenlesung §6.1. Für Prüfpunkt 5 kamen (HK+), (P-sub) und (Q-inner) nach S2 §5.3 Schritt 4 hinzu.

Die Rechnung prüft die Ganzzahlschritte, nicht die Algebra. Sie ersetzt die Prüfung des Beweises nicht.

## 8. Nebenbefunde

- AG §0 nennt die Kneser-Folgerung „bedingungslos“. Gemeint ist e = d und m ≥ n (§3.3).
- AG §2.1.1 nennt Lemma 2.7 als Kneser-Eingang. Es ist elementar, und auch (KD) braucht es oder eine gleichwertige Interpolation. Kneser im engeren Sinn ist nur Theorem 3.3. Für eine Lean-Fassung heißt das: (KD) braucht Lemma 2.7 (kurz), (K-DG) zusätzlich Theorem 3.3 (etwa zwei Seiten, mit e-Transformation und einer Endlichkeitsaussage über Unteralgebren).
- In AG §2.1.3 Punkt 3 ist m₀(n,3) ohne max(n, …) angegeben. Für d ≥ 6 ist der Wert ohnehin ≥ n.
