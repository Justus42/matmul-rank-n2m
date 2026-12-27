Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung von Dots Rohrelationssatz (`chatgpt-f2-rohrelationssatz.md`)

Auftrag: [auftrag-opus-gegenlesung-rohrelationssatz.md](auftrag-opus-gegenlesung-rohrelationssatz.md). Claude Code (Opus 5.5), 27.12.2026. Lesestand: `main` bei `c1fa6e2d502e9808d236f6b54e8c0b2e9a81f53f`. Gelesener Bericht: `chatgpt-f2-rohrelationssatz.md`, SHA-256 `e253cdf5ec2b5e91d002e9b2f1bb5acac4a7347e0910594c61148aec4b6f5c55`, dazu der Prüferordner `chatgpt-f2-rohrelationssatz/` und der Nachlauf `begleitchat-lauf-f2-rohrelationssatz.txt`.

**Kennzeichnung:** *hergeleitet* (hier selbst Schritt für Schritt nachvollzogen oder neu begründet), *nachgerechnet* (durch einen eigenen Lauf in dieser Sitzung bestätigt), *übernommen* (aus Dots Bericht oder einem Vorbericht, hier nicht neu begründet). Keine Subagenten, keine Fremdmodelle, kein Lean. Geändert wurde nur diese Datei.

**Zusätzlich gelesen:** `PROTOKOLL.md` (Gliederung und Abschnitt 5; `STATUS.md` und `LOG.md` nicht, der Auftrag braucht sie nicht), `antigravity-m15-qm.md` §§0–3, `antigravity-m15-qm-d-zwei.md` (Stellen zu ℓ₀), `chatgpt-m15-r3h.md` §§0–2, `chatgpt-m15-r3h/src/test.cpp`, `chatgpt-m15-r3h/src/core.h`, `antigravity-m15-qm/src/qm_linear6.cpp`. Nicht gelesen: `chatgpt-m15-theta*.md`, `chatgpt-m15-r3h-nr17.md`; was daran hängt, ist unten als übernommen markiert.

## Tafel

| Punkt | Gegenstand | Urteil |
|---|---|---|
| (a) | §1.1, (Z0), (Z1), δ_raw = d − d_Ω | **trägt** |
| (b) | §1.2, Satz Z, P ⊕ P ⊆ D, Repräsentant, (Z4) | **trägt** |
| (c) | §1.3, Lift modulo P_w | **trägt** |
| (d) | §2, (L), (A0)–(A4), Balance, zwölf Variablen, Umkehrung | **trägt mit Präzisierung** (Benennung von Q_sym) |
| (e) | §3, Satz G und Satz E | **trägt** |
| (f) | §4, Übertragung auf Qm, (Qm-Z) | **trägt mit Präzisierung** (Eingänge benennen; Nr. 43/37 nur bei m′ = 15) |
| (g) | §5.1, Kurzweg ab theta-drei | **trägt mit Präzisierung** (Abhängigkeit von (4) bei m′ = 15 und vom Nr.-17-Signaturtest kennzeichnen) |
| (h) | §6, drei Gegenbeispiele | **trägt** |
| (i) | Kodierung (Stichprobe), `qm_register.cpp` | **trägt**; die Änderung in Modus 5 erweitert nur die Ausgabe |

Ich habe keine Lücke gefunden, die einen der behaupteten Ausschlüsse kippt. Die Präzisierungen betreffen die Kennzeichnung von Eingängen und eine Benennung.

---

## Teil 1: Urteil

### Vorab: das Modell, gegen das ich lese (hergeleitet aus dem Code)

Die lokalen Gleichungen stehen in `core.h` (`local`). Diese Datei ist bytegleich mit `chatgpt-m15-r3h/src/core.h` (nachgerechnet, `diff`). Es gilt ⟨3,2,m⟩, A = F₂³ und der Labelraum V = F₂⁶. Die Labels 0–3 sind konstant, 4 und 5 bilden das bewegliche Paar. Die Tafel T ≤ A*⊗V*, X′ = T^⊥ ≤ A⊗V. Ein rechter Faktor ist ein Paar b = (x, y) ∈ X′ ⊕ X′. Am Y-Punkt p lauten die Bedingungen:

- p × x_g = p × y_g = 0 für g ≤ 3,
- p × x₄ = 0, p × y₅ = 0, p × (y₄ + x₅) = 0.

Daraus folgt genau (L): x = p⊗α + v⊗e₅, y = p⊗β + v⊗e₄ mit **demselben** v mod ⟨p⟩, und w = p × v (`ylabel`). Der Rohoperator E (`eps`) ist (a₀⊗b₀, a₀⊗b₁ + a₁⊗b₀, a₁⊗b₁), also id_{A⊗X} ⊗ μ mit der Polynommultiplikation μ: F²⊗F² → F³. Sein Kern ist A⊗X ⊗ ker μ, und ker μ wird vom inneren Einselement aufgespannt. Damit ist ker E = Z = τ(A⊗X), und τ ist injektiv.

### (a) §1.1, (Z0), (Z1): trägt

**Hergeleitet.** Sei τ(γ) = Σ_i c_i(γ) P_i die Brent-Identität mit den Produkten P_i = a_i ⊗ b_i und den Ausgabefaktoren c_i ∈ (A⊗X)*. Die P_i sind unabhängig, daher ist die Entwicklung eindeutig. Also gilt τ(γ) ∈ Y_w genau dann, wenn c_i(γ) = 0 für alle i ∈ Ω. Dieser Raum hat Dimension N − rank{c_i : i ∈ Ω} = N − (|Ω| − u). Weil τ injektiv ist, folgt dim(Y_w ∩ Z) = N − |Ω| + u. Mit dim Y_w = |Y| und ker E = Z ergibt Rang-Nullität dim E(Y_w) = |Y| − N + |Ω| − u = r − N − u. Es geht nur Lineare Algebra ein, also gilt beides in jedem Körper. Außerhalb von Charakteristik zwei muss μ so gewählt werden, dass ker μ das innere Einselement mit den richtigen Vorzeichen ist. Das sagt Dot in §1.2 selbst.

Zur Unabhängigkeit der Produkte, als Ergänzung (hergeleitet): Sie ist keine Zusatzannahme, denn sie folgt aus der Minimalität. Wäre P_r = Σ λ_i P_i, so gäbe T = Σ_{i<r} P_i ⊗ (c_i + λ_i c_r) eine kürzere Zerlegung.

**(Z1), hergeleitet.** Nach Unabhängigkeit gilt Y_w = ⊕_p Y_p^w, also E(Y_w) = Σ_p E_p^w. Die Summenabbildung ist surjektiv, deshalb δ_raw = Σ_p dim E_p^w − (r − N − u). Zur Anbindung an die Blockzählung: Mit r = 5m − k und N = 3m ist r − N − u = 2m − k − u. Aus Σ dim E_p^w = 2m − k + d − u − d_Ω folgt δ_raw = d − d_Ω. Das stimmt mit Antigravitys Bilanz „dim C_Y − dim E_Y = d − d_Ω“ in `antigravity-m15-qm.md` §1.1 überein (dort dim E_Y = 29 − u bei m = 15, k = 1). Die Blockzählung selbst ist **übernommen** (theta §5.1, Paarzahl). Dot kennzeichnet sie richtig.

### (b) §1.2, Satz Z: trägt

**Hergeleitet.**

1. Schreibe (A⊗F²) ⊗ (F²⊗X) ≅ F²_links ⊗ (F²_rechts ⊗ A⊗X). Dann ist Y_max = e₀⊗D + e₁⊗D ≅ D ⊕ D, direkt, weil e₀ und e₁ unabhängig sind. Es gilt τ(γ) = e₀⊗(γ,0) + e₁⊗(0,γ), bei Dot mit vertauschter Reihenfolge, was symmetrisch ist. Daher liegt τ(γ) in Y_max genau dann, wenn (γ,0) ∈ D und (0,γ) ∈ D.
2. **P ⊕ P ⊆ D:** Für x ∈ K_p liegen (x,0) und (0,x) in R_p. Also liegen (p⊗x, 0) und (0, p⊗x) in D, und D ist ein Spann.
3. Wegen P ⊕ P ⊆ D gilt D = π⁻¹(D̄) für π: E₁⊕E₁ → Q⊕Q. Das ist genau die „Korrektur des Repräsentanten“: Die Bedingung (γ,0) ∈ D hängt nur von der Klasse γ̄ ab. Ferner gilt (q,0) ∈ D̄ = im(M₀,M₁) genau dann, wenn q ∈ M₀(ker M₁), und entsprechend für (0,q). Die Menge {γ : (γ,0), (0,γ) ∈ D} enthält P und hat das Bild M₀(ker M₁) ∩ M₁(ker M₀). Daraus folgt (Z2).
4. (Z3) folgt aus Y_w ⊆ Y_max und (Z0). Vorausgesetzt ist nur, dass R_p **alle** an Y-Stellen mit Außenpunkt p tatsächlich benutzten rechten Faktoren enthält.
5. Die Schranke ⌊dim D̄/2⌋ gilt, weil S ⊕ S ⊆ D̄ für S = M₀(ker M₁) ∩ M₁(ker M₀).

**(Z4), hergeleitet.** Die Summenabbildung ⊕_p F²⊗R_p → Y_max ist id ⊗ (⊕R_p → D), ihr Kern hat Dimension 2j. Am einzelnen Punkt gilt Y_p^max ∩ Z ≅ K_p, das ist Satz Z mit einem Punkt. Also dim E_p^max = 2 dim R_p − dim K_p. Eingesetzt in δ_max = Σ dim E_p^max − dim Y_max + dim(Y_max ∩ Z) ergibt sich dim(Y_max ∩ Z) = Σ dim K_p + δ_max − 2j. Im Sechsermodell gilt K_p = p⊗L_p (siehe (d)), also Σ dim K_p = B* + dim ⋂L_p. Die konstante Familie (p⊗λ)_p mit λ ∈ ⋂L_p liegt wegen Σ_p p⊗p = 0 über F₂ im Kern, in beiden Kopien. Das gibt j ≥ 2i. Beides trägt.

### (c) §1.3, Lift: trägt

**Hergeleitet.** Für eine Relation (e_p) mit Σ e_p = 0 wähle Urbilder y_p ∈ Y_p^w, eindeutig modulo P_p = Y_p^w ∩ Z. Dann liegt Σ y_p in Z ∩ Y_w. Die Abbildung ist linear und modulo P_w = ΣP_p wohldefiniert.

- *Injektiv:* Aus Σ y_p = Σ π_p mit π_p ∈ P_p folgt wegen der Direktheit y_p = π_p, also e_p = 0.
- *Surjektiv:* Zerlege z ∈ Z ∩ Y_w als z = Σ y_p. Aus E(z) = 0 folgt Σ E(y_p) = 0.

Damit gilt δ_raw = dim(Z ∩ Y_w) − Σ dim P_p. Zum Satz „modulo den reinen B Blockrichtungen“ in §1.3: Das gilt nur dort, wo P_w gleich dem Spann der reinen Blockrichtungen ist. In §5.3 folgt das aus (Z1): Bei Nr. 11 ist d − d_Ω = 1 und dim(Z ∩ Y_w) = 26, also Σ dim P_p = 25 = B. Dot behauptet das dort auch so.

### (d) §2, (L), (A0)–(A4): trägt mit Präzisierung

**(L), hergeleitet.** Siehe die Vorbemerkung: Die drei Koeffizientengleichungen des beweglichen Paars sind x₄ ∥ p, y₅ ∥ p und x₅ + y₄ ∥ p. Daraus folgt derselbe Transversalvektor v in beiden nichtreinen Koeffizienten. Die Bedingung y ∈ X′ ergibt T(p)α = T₅v und T(p)β = T₄v.

Der w-Kern ist genau (p⊗L_p) ⊕ (p⊗L_p). Aus w = 0 folgt v ∈ ⟨p⟩, und v = p lässt sich in α + e₅, β + e₄ aufnehmen. Wegen T(p)e₅ = T₅p liegen α + e₅ und β + e₄ dann in L_p. Daraus folgt K_p = p⊗L_p und P = P*. Eine Parametrisierung von D̄ durch ⊕_p W_p ist zulässig: Ein anderer Vertreter ändert (x, y) nur um K_p ⊕ K_p, und das wird modulo P ⊕ P null.

**(A0) und (A1), hergeleitet.** Die Abbildung ⊕_p V → Sym²A⊗V, (α_p) ↦ Σ p⊗p⊗α_p, ist surjektiv: Die sieben p⊗p spannen alle symmetrischen Tensoren auf, über F₂ sechs Dimensionen. Ihr Kern ist die Diagonale, denn Σ_p p⊗p = 0, und die Dimensionen 7h − 6h = h passen. Daraus folgt (⊕_p V)/(⊕L_p + diag V) ≅ (⊕ im T(p))/{(T(p)λ)_p}. (A1) folgt mit h − dim ⋂L_p = dim 𝒯, weil ⋂L_p = {λ : Σλ_g T_g = 0}. Die Formel stimmt mit `Bs = 36 − Σ rank + all.rk` in `qm_linear6.cpp` überein (hergeleitet).

**Präzisierung.** Der Raum in (A0) ist (Sym²A⊗V)/P*, nicht ein Teilraum von Q = (A⊗X′)/P*. Die benutzten Klassen balancierter Familien liegen in (Sym²A⊗V ∩ A⊗X′)/P*. Dieser Raum bettet injektiv in **beide** ein. Deshalb ist es gleich, ob man Kernbilder und Schnitt in Q oder in (A0) bildet. Der Name „reiner symmetrischer Quotient“ sollte so gelesen werden.

**Balance, hergeleitet.** Liegt eine Familie in ker M₀, so liegt Σ p⊗x_p in P* ⊆ Sym²A⊗V. Dann ist die e₅-Komponente Σ_p α_{p,5} p⊗p + Σ_p p⊗v_p symmetrisch, also auch Σ_p p⊗v_p. Für eine 3×3-Matrix über F₂ bedeutet das Σ_p p × v_p = Σ_p w_p = 0. Für ker M₁ gilt dasselbe über die e₄-Komponente von y, mit demselben v. Für den Zusatz reichen deshalb die balancierten Familien.

**Affiner Ansatz (A2), hergeleitet.** Die Bedingung Σ_p p⊗z_p = 0 heißt: Jede Koordinatenfunktion p ↦ (z_p)_i auf den sieben Punkten ist orthogonal zu den drei linearen Funktionen. Das orthogonale Komplement des Simplexcodes [7,3] ist der Hammingcode [7,4]. Er enthält 1, p₀, p₁, p₂, denn alle Skalarprodukte sind gerade. Diese vier sind unabhängig. Also z_p = Mp + b mit genau zwölf Variablen.

Die Umkehrung gilt: Aus (A3) bekommt man lokale α_p und β_p, aus Σ p⊗z_p = 0 die Symmetrie, und mit (A0) folgt (A4). Wohldefiniert ist das ebenfalls: Zwei Darstellungen desselben w unterscheiden sich um λ_p p mit Σ λ_p p⊗p = 0, also um λ·id. Der Beitrag (T₅λp)_p liegt im Nenner von (A0). Die Zurückführung von M₀(ker M₁) auf F₀(ker F₁) ist richtig, weil die Abbildung (M,b) ↦ balancierte w-Familie surjektiv ist und F₀, F₁ über sie faktorisieren.

### (e) §3, Satz G und Satz E: trägt

**Satz G, hergeleitet.**

1. [ (f_p) ] = 0 in (A0) heißt: f_p = Lp mit L ∈ 𝒯. Weil die affinen Funktionen auf den sieben Punkten Konstante und Linearteil eindeutig bestimmen, folgen T₄b = 0, T₅b′ = 0 und T₅b = T₄b′. Also gilt (T₄ + zT₅)(b + zb′) = 0 in Charakteristik zwei, und aus der Injektivität folgt b = b′ = 0.
2. Bei W_p ⊆ ⟨n⟩ ist jedes w_p ungleich null gleich n, also p ⊥ n. Die Balance erzwingt eine gerade Anzahl solcher Punkte auf der Geraden n^⊥, also null oder zwei.
3. Für zwei Punkte p, q ist z_r = k(1 + n·r) mit k = p + q ein affiner Vertreter. Es gilt p × k = p × q = n, denn p × q steht senkrecht auf ⟨p,q⟩ = n^⊥. Am dritten Punkt der Geraden gilt k × k = 0, außerhalb der Geraden z = 0.
4. Daraus folgt b = k ≠ 0. Weil b nicht vom Vertreter abhängt, widerspricht das Schritt 1.

Zur Nebenbemerkung „k, k′ unabhängig“: Die Begründung „T₄k = T₅k = 0“ ist umständlich. Kürzer geht es so: Aus k = k′ folgt, dass beide Familien dieselbe w-Familie sind, also q = F₀(fam) = F₀(fam′) = 0. Das Ergebnis ist dasselbe.

**Satz E, hergeleitet.** Ich habe jeden Schritt nachvollzogen.

1. Wie in G folgt b = b′ = 0. Aus n·(p × Mp) = 0 folgt Mp ∈ ⟨n, p⟩.
2. Der Vergleich von p und p+n ergibt Mn ∈ ⟨n⟩. M̄ erhält auf A/⟨n⟩ drei Geraden, ist also ein Skalar. Damit M = λI + n⊗f.
3. (E1) folgt aus dem Kriterium „[(Lp)] = 0 genau dann, wenn L ∈ 𝒯“.
4. Unabhängigkeit: Jeder der sechs Ausartungsfälle (w = 0, v = 0, v = w, f = 0, f′ = 0, f = f′) erzwingt w⊗f ∈ 𝒯.
5. ℒ₀ ist dreidimensional, an p* null und an den drei Typen (1,0), (0,1), (1,1) gleich V₀.
6. **Zählung, hergeleitet.** Es gilt V₀ ⊆ 𝒯(p) für p ≠ p*, also rank T(p) = 2 + dim 𝒮(p).
   - Bei s ≥ 2 sind 8 − 2^{3−s} ≥ 6 Punkte getroffen, davon mindestens fünf außerhalb p*. Mit rank T(p*) ≥ 1 aus der Injektivität (sonst (T₄ + zT₅)p* = 0) folgt Σ ≥ 12 + 5 + 1 = 18 > 17.
   - Bei s = 1 und mindestens zweidimensionalem Vektorraum haben mindestens drei der vier Punkte mit ℓ(p) ≠ 0 außerhalb p* den Zuwachs 2. Das gibt Σ ≥ 12 + 6 + 1 = 19 > 17.
7. **Fallunterscheidung.**
   - Fall ℓ(p*) ≠ 0: Σ = 15 + t, also D_T − 1 ≥ t + 3. Der Raum {L : A → V₀, Lp* ∈ 𝒯(p*) ∩ V₀} hat Dimension 6 − (2 − (t−1)) = t + 3, wobei dim(𝒯(p*) ∩ V₀) = t − 1, weil 𝒮(p*) eindimensional ist.
   - Fall ℓ(p*) = 0: Σ = 16 + t und 𝒯(p*) ⊆ V₀. Der Raum hat Dimension t + 4, und D_T − 1 ≥ t + 4.

   In beiden Fällen füllt 𝒯₀ den Raum aus und enthält w⊗f, weil f(p*) = 0. Das ist ein Widerspruch.
8. Für h = 6 folgt (E0) aus B* ≥ 25 über (A1) und dim 𝒯 ≤ 6.

**Nachgerechnet (unabhängig, siehe (i)):** Auf allen 4390 generisch injektiven Qm-Tafeln mit B* ∈ {25, 26} hat jede der sieben gemeinsamen Ebenen den Zusatz null. Geraden liegen in Ebenen, und Y_max ist monoton in W.

### (f) §4, Übertragung auf Qm: trägt mit Präzisierung

**Hergeleitet und nachgerechnet:** Das lokale Y-Modell der Qm-Register stimmt mit Dots Modell überein. Dot wendet `core.h` (R3h-Modell) auf Qm-Tafeln an. Das ist nur zulässig, wenn die lokalen Y-Räume gleich sind. `qm_linear6.cpp` (`buildType`) schreibt die Gleichungen in anderer Form: Hilfsvariable g mit p × G₄(b₀) = g = p × G₅(b₁), G₅(b₀) ∥ p, G₄(b₁) ∥ p und g ⊥ p. Das ist das R3h-Muster nach Vertauschen der Koeffizientenhälften. `core.h` vertauscht in `prod` genau diese Hälften.

Ich habe die projizierten lokalen Rechtsräume beider Programme in Python nachgebaut und verglichen. Verglichen wurden jede fünfzigste der 4530 Tafeln mit det ≠ 0, alle sieben Punkte und beide inneren Richtungen: keine Abweichung. Gegenprobe: Mit vertauschten Labels (p₄, p₅) = (1, 2) gibt es 178 Abweichungen. Satz E ist unter T₄ ↔ T₅ symmetrisch. Die Injektivität von T₄ + zT₅ und die von T₅ + zT₄ sind gleichwertig, und bei dim T = 3 sind beide gleichwertig zu det M(z) ≢ 0.

**Hergeleitet:** Es gilt N − |Ω| + u = 45 − (16 + u + D) + u = 29 − D = 27. Das stimmt mit `dim P₀ = 29 − D` in `antigravity-m15-qm.md` §1.1 überein.

- In allen sechs D=2-Zeilen ist X′ = X (m′ = 15; das Register bricht bei `X.size() != 15` ab). Also gilt (Z0) ohne Projektionsvorbehalt.
- Gemeinsamer Fehlerraum: bei u = 0 (ℓ₀ = 2) die Ebene a^⊥, bei u = 1 (ℓ₀ = 1) die Gerade ⟨n⟩. Das ist **übernommen** aus `antigravity-m15-qm.md` §3.1 (4)–(5). Der Schritt „Zeilenraum in 𝔤 ⇒ Spaltenraum der g_t höchstens zweidimensional“ ist richtig (hergeleitet).
- Generische Injektivität ist der `det`-Filter. Er ist **übernommen** aus theta-vier §1.1 über `antigravity-m15-qm.md` §3.1 (1), nicht gegengelesen.

Unter diesen Eingängen folgt (Qm-Z) direkt aus Satz E. Die Tafelzahlen 404 → 82, 114 → 82, 127 → 5 und 17 → 5 sind genau die Zahl der Tafeln mit B* ≥ 27 in Antigravitys Registern (§3.2 dort: 28:29 + 27:53 = 82 und 28:1 + 27:4 = 5). **Nachgerechnet.** `qm_price` findet bei allen gezählten W_p-Wahlen den Zusatz null (`ref/qmprice.log`). Die Spalte „W_p-Markierungen“ trägt also nichts über (Qm-Z) hinaus bei.

**Präzisierung 1.** Die Eingänge sollten in der Tafel des Berichts stehen, nicht nur im Fließtext: der det-Filter, der gemeinsame Fehlerraum aus 𝔤 und B* ≥ B (§3.1 (3) bei Antigravity). Alle drei sind nicht gegengelesen.

**Präzisierung 2.** Zu Nr. 43 und Nr. 37 (D = 3): Dort gilt nur dim W_{P₀} ≥ 14 (`antigravity-m15-qm.md` §1.2). Der bedingte Schluss „B* ≥ 26“ braucht daher zusätzlich m′ = 15. Bei m′ = 14 gilt nur die projizierte Schranke, wie Dot in §5.2 selbst sagt. Dot behauptet dort ausdrücklich keinen Ausschluss, nur einen bedingten Anschluss. Das ist richtig, braucht aber diesen Zusatz.

### (g) §5.1, Kurzweg ab theta-drei: trägt mit Präzisierung

Der Kurzweg arbeitet in drei Stufen.

**Stufe 1, hergeleitet:** `rmax` liest die theta-drei-Register `mixed1` und `mixed2`, B* = 25, m′ = 15. Bei voller w-Freiheit (Y_max ohne W_p-Budget) gilt für 302 von 308 Tafeln dim(Y_max ∩ Z) = 25 < 26. Diese Stufe braucht nur Satz Z, das lokale Modell und (Z0). (Z0) gibt dim(Z ∩ Y_w) = 29 − D = 26 bei D = 3, siehe die Zeilentafel in `chatgpt-m15-r3h.md` §1 (übernommen). Keine Wahl aus dem späten R3h-Register geht ein. Weggelassene spätere Filter vergrößern nur die Eingangsmenge, der Ausschluss wird dadurch nicht schwächer begründet.

**Nachgerechnet:** Mit meinem unabhängigen Rechner (siehe (i)) gilt in `mixed1` 130 × 25 und 3 × 26, in `mixed2` 172 × 25 und 3 × 26. Die drei Ausnahmen sind dieselben drei T wie bei Dot.

**Stufe 2, hergeleitet und nachgerechnet:** Für die drei Ausnahmetafeln braucht `oldrestrict` den gemeinsamen Fehlerraum: eine Ebene bei Nr. 11 (u = 1, ℓ₀ = 2), eine Gerade bei Nr. 17 (u = 2, ℓ₀ = 1). Mein Rechner gibt dieselben Werte wie `ref/oldrestrict{1,2}.txt`: Zusatz eins genau bei den Ebenen 51, 15, 195 und der Geraden 3, sonst null.

**Stufe 3, hergeleitet:** `tiny` zählt die lokalen W_p vollständig auf (0, alle Geraden, ganzer zweidimensionaler Raum) und filtert mit Σ dim W_p ≤ ε (4 bzw. 3, laut Zeilentafel `chatgpt-m15-r3h.md` §1). Den Preis 26 verlangt `tiny` mit dem gewählten W_p. Das ist zulässig: Die tatsächliche Wahl kommt in der Aufzählung vor, und ein größerer Rechtsraum gibt nur eine obere Schranke. Die S-Aufzählung mit F₄/F₈-Bedingung und Teilmasken-Test ist zeichengleich mit `chatgpt-m15-r3h/src/test.cpp` Zeile 76 (nachgerechnet).

**Präzisierung, was übernommen bleibt:**

1. *Vollständigkeit der theta-drei-Register bei m′ = 15, also der Eingang (4) mit B* ≥ B.* Der Auftrag an Dot verlangte, eine Abhängigkeit von (4) zu kennzeichnen. In §5.1 fehlt das. Die strittige Hälfte von (4) betrifft m′ = 14. Der Kurzweg stützt sich aber auch auf den m′=15-Teil.
2. *Gemeinsamer Fehlerraum, ε-Budget und Merkmalsraum S mit dim S ≤ u* aus `chatgpt-m15-r3h.md` §§2–3. Diese Herleitungen hängen nicht vom späten Register ab, sind aber nicht gegengelesen.
3. *Der gemeinsame Signaturtest* (`Tester` in `base.h`, aus dem Nr.-17-Bericht) für die 15 verbleibenden Fälle. Er ist nicht gegengelesen. `tiny` füttert ihn mit dem vollen Y_max zur gewählten W_p-Wahl, genau wie der Nr.-17-Bericht. Ob der Test in Y monoton ist, habe ich nicht untersucht.

`core.h` ist bytegleich mit dem R3h-Original. `coupled.h` unterscheidet sich nur in `red()`. Die neue Fassung rechnet dieselbe Reduktion ohne Ausgabeumweg (hergeleitet: Big speichert jede Pivotzeile mit führendem Bit an ihrer Position).

**Zusammengefasst:** Hinter das R3h-Register zurückzugehen kostet keine Bedingung, die der Ausschluss braucht. Für 302 von 308 Tafeln hängt der Schluss nur an (Z0), Satz Z, dem lokalen Modell und der Vollständigkeit der theta-drei-Register. Für die übrigen sechs hängt er zusätzlich an den drei genannten Eingängen.

### (h) §6, Gegenbeispiele: trägt

**Nachgerechnet mit meinem Rechner:** (B*, dim(Y_max ∩ Z)) = (32, 33), (22, 23), (25, 26) und (25, 25) bei den vier Zeilen der Tafel. Die Injektivität habe ich durch Ränge über GF(256) an 37 Stellen bestimmt. Das Determinantenpolynom hat höchstens Grad 3, daher ist der Test exakt. Ergebnis: nein, ja, ja, ja.

**Hergeleitet:** Jedes Beispiel verletzt genau eine Voraussetzung.

- Beispiel 1 hat dim U = 1, das Büschel kann also nicht injektiv sein. Eine gemeinsame Gerade (W = 17 = {0, 4}) liegt vor.
- Beispiel 2: Ebene W = 85 = {0, 2, 4, 6} = (1)^⊥, det ≠ 0. Aus B* = 22 folgt Σ rank − dim 𝒯 = 14 > 11, also ist (E0) verletzt.
- Beispiel 3: det ≠ 0 und B* = 25, aber W ist der volle Raum. Mit derselben Tafel und Ebene 85 ist der Zusatz null, wie Satz E verlangt.

Da G und E nach (e) tragen, kann keines der Beispiele G oder E selbst treffen. Sie lassen also nur die abgeschwächten Fassungen scheitern.

### (i) Kodierung, Stichprobe: trägt

**Nachgerechnet:**

1. `run.sh` am Stück aus `/`, `PYTHONSAFEPATH=1`, 4 Kerne vorhanden: Rückgabecode 0, 89 s. Alle Referenzen sind gleich, auch die Schlusszeile „R3h B25: 308 T-Tafeln, nur 15 …“.
2. `qm_register.cpp` gegen `antigravity-m15-qm/src/qm_linear6.cpp` (`diff`): zwei neue `printf`-Zeilen (`TABLE` vor dem det-Filter mit det-Flag, `U0_PL` innerhalb `if (plMask)`) und die Bedingung `MODE == 5 && Bs >= 27` → `MODE == 5`. Die geänderte Bedingung steuert nur, ob `U1_PAIR` gedruckt wird. Der `else if (MODE != 5) break;`-Zweig ist unverändert. In Modus 5 bricht die Schleife weder vorher noch nachher ab, `u1cnt` und alle Zähler bleiben gleich. Die `STATS`-Zahlen in `ref/qmreg.txt` stimmen mit `antigravity-m15-qm.md` §3.2 überein. **Es wird nur die Ausgabe erweitert.** Kleine Ungenauigkeit im Bericht: „drei Ausgabeanweisungen ergänzt“ heißt genau zwei neue `printf` und eine freigeschaltete.
3. Unabhängiger Rechner `zk.py` (Anhang), ohne gemeinsamen Code mit Dot. Er rechnet dim(Y_max ∩ Z) direkt als dim{γ : (γ,0) ∈ D, (0,γ) ∈ D} aus den lokalen Gleichungen, ohne M₀/M₁ und ohne Satz A. Er reproduziert §6 vollständig, `oldrestrict` vollständig, die Aufteilung 302/6 in §5.1 und das Histogramm der vollen Zusätze bei Qm (B* = 25: 3640 mit Zusatz null, 29 mit Zusatz eins; B* = 26: 721 mit Zusatz null). Auf allen 4390 Qm-Tafeln mit B* ≤ 26 und allen sieben Ebenen gilt dim = B*, null Verstöße. Laufzeit 192 s.
4. Lokales Modell Qm gegen `core.h`: siehe (f).
5. `affine.h`: Die W-Gleichungen benutzen p × (Mp + b). Die Bild-Gleichungen T₄z, T₅z ∈ im T(p) laufen über Kokerne, und F₀ benutzt Label 5. Das passt zu (A3) und (A4) (gelesen).

**Nicht nachgerechnet:** `cut11.cpp`, `lift11.cpp` und der Inhalt von `ref/lift11.txt` (§5.3), außer dass die Läufe die Referenzen treffen. Ebenso `independent.py`. §5.3 schließt nichts aus, es verkleinert nur. Folgende Punkte sind mir aufgefallen:

- In der Tafel von §5.3 heißt die Zeile „nach lokalen/globalen Rangbedingungen 61116“ und liegt **über** den 26572 Ausgangswahlen. Laut `ref/cut11.log` ist das die Zahl der aufgefächerten lokalen Optionen, kein Filterergebnis. Die Beschriftung führt in die Irre.
- Die Behauptung „Summe der lokalen Zielkerne genau 25“ folgt auch ohne die Rechnung aus (Z1) mit d − d_Ω = 1 (hergeleitet, siehe (c)).
- Die Zeile „nach Signaturtest 18384“ zeigt keinen Abfall. Der Test filtert dort nichts.

---

## Teil 2: Was sich ergibt (vermutet)

1. **Satz E als endliche Aussage über 𝒯 sichern (vermutet).** Die Voraussetzungen und der Schluss von Satz E hängen nur an 𝒯 ≤ Hom(F₂³, U), dem Paar (T₄, T₅) und dem gemeinsamen Ebenennormalenvektor n, nicht an h, m oder dem Profil. Ein erschöpfender Lauf über alle 𝒯 mit dim U ≤ 4 bis auf GL(A) × GL(U) wäre ein Gegencheck des Handbeweises, unabhängig von den Registern. Für Lean wäre er ein Zertifikat mit `decide`-Charakter. Gleiches gilt für G.
2. **Mehrere bewegliche Kanäle (vermutet).** Satz Z und die Balance gelten unverändert. Bei c linear beweglichen Paaren erhält jeder Kanal einen eigenen Transversalvektor, und der Ansatz (A2) wird zu z^{(j)}_p = M_j p + b_j mit 12c Variablen. Der Konstantteil von Satz G führt dann auf den rechten polynomialen Kern eines **Blockbüschels** in den Variablen (b_j, b′_j). Der Ebenenteil führt auf M_j = λ_j I + n⊗f_j. Die natürliche Verallgemeinerung von (E0) ist eine Kapazitätsschranke Σ rank T(p) − dim 𝒯 ≤ 6h − B*. Bei R3h D=4 und Qm mit h ≥ 7 sollte man zuerst numerisch den maximalen Zusatz messen, mit dem Rechner im Anhang oder mit `defect.h`, bevor man einen Handsatz versucht. Zeigen sich dabei Kronecker-Minimalindizes ≥ 1, liegt dort die Hängestelle.
3. **H6 bei 14.3 und die m′=14-Projektion (vermutet).** Satz Z ist formatunabhängig. Die Fano-Struktur aus Satz A hängt nur an A = F₂³ und gilt auch bei 14.3. Was fehlt, ist eine projizierte Fassung von (Z0): eine untere Schranke für dim(Z′ ∩ Y′_w) nach Projektion X → X′ mit Verlust höchstens λ. Eine solche Fassung würde zugleich die offene Lücke beim Projektionsverlust (theta-drei §3, §5.2 hier) und die m′=14-Register von Nr. 11 und 17 berühren. Nächste Frage: Gilt dim(Z′ ∩ Y′_w) ≥ dim(Z ∩ Y_w) − 3·dim ker(X → X′)? Diese Zahl ist die naive Schranke aus der Dimension des Kerns von id_A ⊗ π.

---

## Anhang: unabhängiger Rechner `zk.py` (nachgerechnet, Python 3, ohne Zusatzpakete)

Aufruf in dieser Sitzung, aus einem Arbeitsordner mit `zk.py` und dem entpackten Prüferordner `R`:
`python3 -I run_cases.py .` für §6 und die drei Ausnahmetafeln, `python3 -I run_all.py . R` für 308 R3h-Tafeln und 4390 Qm-Tafeln × 7 Ebenen.
`run_all.py` liest `R/input/theta-r15-mixed{1,2}.txt` (Spalte 1 = B*, Spalten 3–5 = T) und die `TABLE`-Zeilen aus `R/ref/qmreg.txt`.

```python
# dim(Y_max ∩ Z) = dim{ g in A⊗X' : (g,0) in D and (0,g) in D },  D = span{(p⊗x, p⊗y) : (x,y) in R_p}.
# Bits: A⊗V = 18 bits, bit 6i+g (coordinate i, label g). A⊗A⊗V = 54 bits, 18j + (6i+g).
def cross(a,b):
    a0,a1,a2=[(a>>i)&1 for i in range(3)]; b0,b1,b2=[(b>>i)&1 for i in range(3)]
    return (a1*b2^a2*b1)|((a2*b0^a0*b2)<<1)|((a0*b1^a1*b0)<<2)
def col(x,g): return sum(((x>>(6*i+g))&1)<<i for i in range(3))
class Basis:
    def __init__(s): s.piv={}
    def add(s,v):
        while v:
            h=v.bit_length()-1
            if h in s.piv: v^=s.piv[h]
            else: s.piv[h]=v; return True
        return False
    def rank(s): return len(s.piv)
def kernel(rows,n):   # {x : parity(r&x)=0 for all r}, full RREF
    piv={}
    for r in rows:
        r&=(1<<n)-1
        for b,pr in piv.items():
            if (r>>b)&1: r^=pr
        if not r: continue
        b=(r&-r).bit_length()-1
        for c in list(piv):
            if (piv[c]>>b)&1: piv[c]^=r
        piv[b]=r
    out=[]
    for f in [j for j in range(n) if j not in piv]:
        v=1<<f
        for b,r in piv.items():
            if (r>>f)&1: v|=1<<b
        out.append(v)
    return out
def ptens(p,x):
    y=0
    for j in range(3):
        if (p>>j)&1: y^=x<<(18*j)
    return y
def model(T,Wmask=None):   # returns (B*, dim(Y_max ∩ Z)); Wmask = allowed w (subspace mask) or None
    D=[]; Lsum=Basis()
    for p in range(1,8):
        rows=list(T)+[t<<18 for t in T]
        def addc(fn):
            vals=[fn(1<<q) for q in range(36)]
            for i in range(3):
                r=sum(1<<q for q in range(36) if (vals[q]>>i)&1)
                if r: rows.append(r)
        X=lambda b:b&((1<<18)-1); Y=lambda b:b>>18
        for g in range(4):
            addc(lambda b,g=g: cross(p,col(X(b),g))); addc(lambda b,g=g: cross(p,col(Y(b),g)))
        addc(lambda b: cross(p,col(X(b),4))); addc(lambda b: cross(p,col(Y(b),5)))
        addc(lambda b: cross(p,col(Y(b),4)^col(X(b),5)))
        if Wmask is not None:
            W=[w for w in range(8) if (Wmask>>w)&1]
            for c in [c for c in range(1,8) if all(bin(c&w).count('1')%2==0 for w in W)]:
                addc(lambda b,c=c: bin(c&cross(p,col(Y(b),4))).count('1')%2)
        for b in kernel(rows,36): D.append(ptens(p,X(b))|(ptens(p,Y(b))<<54))
        rowsL=[sum((sum((t>>(6*i+g))&1 for i in range(3) if (p>>i)&1)&1)<<g for g in range(6)) for t in T]
        for eta in kernel(rowsL,6):
            xe=sum(1<<(6*i+g) for i in range(3) if (p>>i)&1 for g in range(6) if (eta>>g)&1)
            Lsum.add(ptens(p,xe))
    def sub(first):
        piv={}; res=Basis()
        for v in D:
            lo=v&((1<<54)-1); hi=v>>54
            other,keep=(hi,lo) if first else (lo,hi)
            while other:
                h=other.bit_length()-1
                if h in piv: o2,k2=piv[h]; other^=o2; keep^=k2
                else: piv[h]=(other,keep); break
            if not other: res.add(keep)
        return res
    G0=sub(True); G1=sub(False); S=Basis()
    for v in list(G0.piv.values())+list(G1.piv.values()): S.add(v)
    return Lsum.rank(), G0.rank()+G1.rank()-S.rank()
```

Ergebnisse dieser Sitzung: §6 `(32,33) (22,23) (25,26) (25,25)`. Ausnahmetafeln: voll 26, Ebenen 51/15/195 → 26, übrige Ebenen 25, Gerade 3 → 26, übrige Geraden 25. `mixed1 {25:130, 26:3}`, `mixed2 {25:172, 26:3}`. Qm `{25:3669, 26:721}`, voller Zusatz `{(25,0):3640, (25,1):29, (26,0):721}`, Ebenenverstöße 0.

**Verbrauch:** keine Subagenten, keine Fremdmodell-Anfragen. Rechenläufe: `run.sh` 89 s, `zk.py` gesamt etwa 4 min, Modellvergleich Qm/`core.h` unter 2 min.
