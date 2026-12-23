Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: zweiter Rahmen mit Frobenius-Endpunkten (F) und Profil 14.7 (Z)

- **Auftrag:** opus-gegenlesung-frobenius-ziel-b (`erkundung/char2-allgemein/auftrag-opus-gegenlesung-frobenius-ziel-b.md`).
- **Lesestand:** `main` bei `052fe06aad88444ef67eb0716c41ed99e7a8ded7`. Das ist der erste Commit, der die Auftragsdatei enthält (gemergt mit `960cddd`).
- **Gegenstand:** **F** = `chatgpt-zweiter-rahmen-frobenius.md`, **Z** = `chatgpt-14-7-ziel-b.md`, beide mit Programmordner.
- **Programme und Ausgaben:** `erkundung/char2-allgemein/opus-gegenlesung-frobenius-ziel-b/`. `run.sh` lässt erst die Prüfprogramme von F und Z laufen, dann das eigene `gegen.py`, und vergleicht mit `ausgabe.txt`. Nur Python-Standardbibliothek, Laufzeit etwa 2 s.
- **Kennzeichnung:**
  - *hergeleitet:* von mir Schritt für Schritt nachvollzogen oder neu hergeleitet;
  - *nachgerechnet:* von `gegen.py` oder den Programmen der Berichte ausgerechnet und von mir laufen gelassen;
  - *übernommen:* aus der genannten Datei, von mir nicht neu durchgesehen;
  - *vermutet:* nicht belegt.
- **Bedeutung der Urteile:** „trägt“ heißt, dass ich keinen Fehler gefunden habe. Es ist kein Status.

# Teil 1: Urteil

## 0. Urteile im Überblick

| Prüfpunkt | Gegenstand | Urteil | Art |
|---|---|---|---|
| 1 | F §§1–2: Frobenius-Schritt (F) und (1), 2s′ ≤ m, 4i′ ≤ m, i′ ≤ j_Ω ≤ max(0, b_Ω − 3) mit der Induktion in §2.2 | **trägt**, mit einer Korrektur an der Belegart (K1) | hergeleitet, nachgerechnet |
| 2 | Z §2.1 (3c ≤ m) gegen F §4 | **trägt.** F §4 ist für die ganze Klasse {14.7, 14.8} gegenstandslos. Mit H₀ statt H ist F §4 auch nicht zu retten (K2) | hergeleitet, nachgerechnet |
| 3 | Z §1: keine lineare Syzygie bei ρ ≤ 2; die drei gesättigten Hilfstupel fallen | **trägt** | hergeleitet, nachgerechnet |
| 4 | Z §§2.2–2.3: Kerne R P₁ und R P₂ ⊕ F T, Schranken für j, lokaler E₁₁-Mechanismus | **trägt.** §2.3 benutzt weder R₂(11) = 55 noch die Nichtexistenz von E₁₁. Kleine Korrektur am Verweis (K3) | hergeleitet, nachgerechnet; Eingänge aus E₁₁ §§3–5 übernommen und auf Übertragbarkeit geprüft |
| 5 | Z §3: π′ ≥ 2 in der Klasse n = 5; Resttafel R1a, R1b, R1c, R2 | **trägt.** Die Invarianz von k_H ist dafür nicht nötig (K4) | hergeleitet, nachgerechnet |

**Gesamturteil.** Beide Berichte tragen in den geprüften Abschnitten, unter ihren übernommenen Eingängen. Einen Fehler in der Mathematik habe ich nicht gefunden. Die Korrekturen K1 bis K5 betreffen eine Belegart, eine zu schwache Folgerung, einen Verweis und eine überflüssige Voraussetzung. Die tragenden Eingänge habe ich nur übernommen:
- Θ-Injektivität auf J³₀ und Normalenrang 3n − s aus `chatgpt-restprofile-9-11.md` §0;
- Lemma F;
- Lemma D;
- die Fehlertripel e, e′ ∈ S³ mit e′_Y = b₀e_Y (Astra §3);
- ℓ₀ = g + d_Ω + q − u (RP (15));
- Satz I sowie (H2) und (K2) aus FA;
- die Blockzerlegung der Paarzahl-Gegenlesung.

Die Programme beider Berichte laufen und geben ihre Referenzausgabe zeichengleich wieder. Die tragenden Zählungen habe ich in `gegen.py` mit eigener Körperarithmetik nachgebaut (§6).

## 1. Prüfpunkt 1: F §§1–2

### 1.1 Frobenius-Schritt und (1)

**Hergeleitet.** (F) folgt aus der transponierten Brent-Identität:
- Σ_t ⟨A_t, D⟩⟨C_t, N⟩ B_t = DᵀN. Das ergibt sich, wenn man Σ_t ⟨A_t,x⟩⟨B_t,y⟩C_t = xy mit N paart.
- Weil die A_t binär sind, gilt d_i^{[2^j]}(t) = ⟨A_t, v^{[2^j]}(φ_i^{[2^j]})ᵀ⟩.

Für θ₀ = Θ(N₀) und θ₂ = ε²θ₀ = Θ(N₂) in P′ folgt aus d₀²θ₂ = d₁²θ₀:

  φ₀^{[2]}(v^{[2]})ᵀN₂ = φ₁^{[2]}(v^{[2]})ᵀN₀.

Die φ_i^{[2]} sind unabhängig (det^{[2]} = det²). Also verschwinden beide Zeilenprodukte, und mit vᵀN = 0 folgt N₀, N₂ ∈ Fw (w = v × v^{[2]}, v und v^{[2]} unabhängig).

Dasselbe gilt mit vierten Potenzen. Dann ist N₀ orthogonal zu v, v^{[2]} und v^{[4]}. Diese drei sind unabhängig: Für v = (1, t, t²) ist die Moore-Matrix die Vandermonde-Matrix zu t, t², t⁴. Also gilt P′ ∩ ε⁻²P′ ∩ ε⁻⁴P′ = 0. Für Q ∩ ε⁻⁴Q = 0 genügt w · v^{[4]} ≠ 0, also dieselbe Determinante.

**Hergeleitet (kleine Ergänzung).** Für 2s′ ≤ m muss ε² auf W′ injektiv sein. ε kann Nullstellen haben. Die Injektivität folgt aber aus (1): ε²θ = 0 gibt ε⁴θ = 0 ∈ Q, also θ = 0. F deckt das mit dem Satz über Urbildmengen ab. Ebenso ist ε^j auf I′ injektiv.

**Hergeleitet.** Direktheit der vier Räume ε^j I′ (j = 0, …, 3): In Σ ε^jθ_j = 0 sei t der höchste Index mit θ_t ≠ 0. Multiplikation mit ε^{4−t} gibt ε⁴θ_t ∈ Q, denn alle anderen Exponenten sind höchstens 3, und ε^eθ_j ∈ Q für e ≤ 3 nach den Endpunktpaaren (0,2) und (1,3). Mit (1) folgt θ_t = 0. Also gilt 4i′ ≤ m. Mit Fables Identität s′ = 2k + 2g′ + z (übernommen) folgt 4k + 4g′ + 2z ≤ m.

### 1.2 Der Filter p(ε) und (3)

**Hergeleitet.** Auf Y ist ε = λ_κ mit drei verschiedenen Werten; dazu braucht man (κᵀφ₀) ≠ 0 und generische φ. Daher verschwindet p(ε)θ auf Y. Für θ ∈ I′ liegt p(ε)θ in Q, denn alle vier ε^jθ liegen dort.

Die Abbildung θ ↦ p(ε)θ ist injektiv: p(ε)θ = 0 ist eine Relation zwischen den ε^jθ mit Leitkoeffizient eins, und die Direktheit aus §1.1 gibt ε³θ = 0, also θ = 0.

Außerdem ist j_Ω = dim{x : wᵀC_t x = 0 für alle t ∈ Y} = m − rank{C_tᵀw : t ∈ Y}.

### 1.3 Der Satz (4) und die Induktion

**Hergeleitet.** Für 0 ≠ θ = Θ(w xᵀ) ∈ U = Q ∩ F^Ω gilt Σ_{t∈supp θ} θ_t A_t ⊗ B_t = τ(wxᵀ) = Σ_j (w e_jᵀ) ⊗ (e_j xᵀ). Die linke Abflachung hat das Bild w ⊗ F². Daraus folgt der volle linke Spann auf supp θ:
- Ein echter Teilraum hätte ein binäres Annullatorfunktional D ≠ 0.
- Daraus folgt Dᵀw = 0.
- Für binäres c ≠ 0 ist aber w · c ≠ 0, denn w · (p × q) = (v·p)(v·q)(v·(p+q)) ≠ 0.

Dann bildet D ↦ (θ_t⟨A_t, D⟩)_t den vierdimensionalen Raum V_w = {Dᵀw = 0} injektiv in ker B_Ω ab.

**Hergeleitet, die Induktion.** Die Aussage „das Bild von U′ × V_w spannt mindestens dim U′ + 3 Dimensionen“ gilt für jeden Teilraum U′ ≠ 0 von Q ∩ F^Ω.
- Der Anfang ist der eben gezeigte Fall.
- Im Schritt hat U₀ = {θ ∈ U : θ_t = 0} die Dimension j − 1, und sein Bild verschwindet an t.
- A_t hat Rang zwei und liegt daher nicht in V_w^⊥ = w ⊗ F², dessen Elemente Rang höchstens eins haben. Also gibt es D ∈ V_w mit ⟨A_t, D⟩ ≠ 0, und mit θ_t ≠ 0 entsteht eine neue Dimension.

Daraus folgt b_Ω ≥ j_Ω + 3 für j_Ω > 0. Minimalität, Binarität von H oder eine straffe Lage werden nicht benutzt; benutzt werden nur Brent und binäre A_t. Die Aussage in F (Tabelle, „keine Annahme binärer Ausrichtung von H“) stimmt.

### 1.4 Nachrechnung

**Nachgerechnet (`gegen.py`, Teil A, eigene GF(2¹⁶)-Arithmetik).** Untersucht wurden die vier binären Verfahren und die Blocksumme 16+16, je zwei Rahmen. Für jedes Verfahren ist geprüft:
- Brent über F₂;
- Q ⊆ P′;
- Q ∩ ε⁻⁴Q = 0 und P′ ∩ ε⁻²P′ ∩ ε⁻⁴P′ = 0;
- W′ ⊆ Q und ε²W′ ⊆ Q, die beiden direkt;
- ε liegt auf Y in den drei λ_κ;
- die drei Koordinaten von w sind über F₂ unabhängig.

Die Zahlen s′ = 2, 2, 2, 2, 4, i′ = 0, j_Ω = 0 und b_Ω = 2, 2, 2, 2, 4 stimmen mit F §5 überein. Die Datendateien sind byte-gleich mit den Originalen unter `erkundung/steigung-fuenf/pappus/`; die Git-Blobs stimmen mit F §5 überein.

**Nachgerechnet (Teil A2), nicht scharfer Test von (4).** In allen Kontrollverfahren ist j_Ω = 0, (4) wird dort also nur im trivialen Fall ausgeübt. Ich habe deshalb nicht minimale binäre Verfahren gebaut. Im naiven Verfahren werden ausgewählte Ausgabespalten nur durch Produkte mit linkem Rang zwei berechnet: E_ij = (E_ij + M) + M mit M vom Rang zwei. Dort ist j_Ω = 1, 2, 2, 4 > 0. Es gelten:
- der volle linke Spann auf jedem Träger;
- das Bild liegt in ker B_Ω und hat Dimension 4j ≥ j + 3;
- j_Ω ≤ b_Ω − 3, mit b_Ω = 10, 20, 20, 40.

Scharf ist dieser Test nicht.

**Nachgerechnet (Gegenprobe mit binärem w).** Für alle sieben binären w ist in den Kontrollverfahren ebenfalls j_Ω = 0. Die Gegenprobe zeigt also nicht, dass die F₂-Unabhängigkeit von w nötig ist. Sie ist nur eine Kontrolle.

**Urteil 1: trägt.** Korrektur K1 betrifft die Belegart in F.

## 2. Prüfpunkt 2: Z §2.1 gegen F §4

**Hergeleitet (Z §2.1).**

*Schritt 1, η_t.* Für G ∈ H₀ und t ∈ Ω ist G B_tᵀJ₂φ ∥ A_tφ für alle φ. Wegen Rang A_t = 2 folgt G B_tᵀJ₂ = η_t(G) A_t: Der Proportionalitätsfaktor ist an φ₀, φ₁ und φ₀ + φ₁ derselbe.

*Schritt 2, voller Spann.* Der Spann der N_t ⊗ η_t ist ganz A* ⊗ H₀*. Das folgt aus dem vollen Normalenspann A* ⊗ H_φ* durch Einschränkung H_φ* → H₀*, die surjektiv ist.

Der volle Normalenspann ist Θ(Δ(H³)) = span{(a×b)_i H} mit Dimension 3n − s = 3n:
- ΘΔ(f, g, k) gibt genau die drei Komponenten von a × b;
- h(t) = λ_{0,t} · η_t(G);
- Skalierungen von Zeilen ändern Ränge nicht.

Θ-Injektivität und dim Δ(H³) = 3n − s sind übernommen, s = 0 kommt aus Lemma F.

*Schritt 3, der Widerspruch.* Sei R₀ ∈ A* ⊗ H₀ eine Relation der Zeilenformen. Dann ist R₀(η_t) orthogonal zu beiden Spalten von A_t, also R₀(η_t) ∈ F N_t. Damit liegen alle N_t ⊗ R₀(η_t) im symmetrischen Teil. Ihr Spann ist aber A* ⊗ im R₀ und enthält für im R₀ ≠ 0 einen unsymmetrischen Tensor. Also hat der Zeilenformenraum Rang 3c, und es gilt 3c ≤ m.

**Hergeleitet (Anschluss an F §4).** Die Voraussetzung von F §4.1, ein fester n-dimensionaler Transporterraum für alle Farben, ist genau c = n. Bei n = 5 und m = 14 verlangt das 15 ≤ 14. Die Voraussetzung ist also in der ganzen Klasse {14.7, 14.8} unerfüllbar.

Gleichwertig, in der Sprache von F §4.3: Mit festem H ist die Transponierte von ℰ injektiv, also gilt rank ℰ = 3n = 15. F §4.3 braucht aber k_H ≤ 14. Die drei Spiegelstriche in F §4.3 (14.7 mit k_H = 14 oder 13, dazu 14.8) sind daher gegenstandslos, nicht falsch.

Auch der „alternative Hebel“ in F §6 („die Konstanz des ersten Transporterraums für diesen Zweig herleiten“) ist bei n = 5, m = 14 ausgeschlossen. F §§4.1–4.2 bleiben als Lemmata für Lagen mit 3n ≤ m sinnvoll.

**Hergeleitet (K2, neu): Mit H₀ statt H ist F §4 nicht zu retten.** Mit dem konstanten Teil H₀ (c ≤ 4) gibt dieselbe Rechnung wie (8) in F nur dim L_Ω ≤ |Ω| − 3c. In den Resten ist das mindestens 18 − 12 = 6. Das Lemma F §4.2 verlangt höchstens 4. Die Kreuzsymmetrie gibt dann nur noch x ∈ ker(H₀-Auswertung), und dieser Kern hat Dimension m − 3c ≥ 2.

**Nachgerechnet (`gegen.py`, Teil B).** H₀ wurde exakt über F₂ berechnet: Die Bedingung (A_tφ) × (G B_tᵀJ₂φ) = 0 wird koeffizientenweise in φ₀², φ₀φ₁ und φ₁² aufgestellt. n kommt aus einer generischen Farbe über GF(2¹⁶).

| Verfahren | m | n | c = dim H₀ | Rang der Zeilenformen | Rang {N_t ⊗ η_t} |
|---|---:|---:|---:|---:|---:|
| 79er (zwei Dateien) | 16 | 5 | 5 | 15 | 15 |
| 84er | 17 | 5 | 5 | 15 | 15 |
| 89er | 18 | 5 | 5 | 15 | 15 |
| Blocksumme 16+16 | 32 | 10 | 10 | 30 | 30 |
| HK 3×2×5, 6, 7, 8 (mod 2) | 5–8 | 1, 2, 1, 1 | = n | 3c | 3c |

In allen Fällen ist der Rang genau 3c. In den vier Kontrollverfahren ist H farbunabhängig (c = n = 5). Das ist dort mit 15 ≤ m verträglich und zeigt, dass die Schranke 3c ≤ m bei m = 16 knapp ist.

**Urteil 2: trägt.** F §4 ist für 14.7 gegenstandslos, ebenso für 14.8. Z formuliert das in §2.1 nur als „ein Grund, … nicht einzusetzen“; richtig ist die stärkere Folgerung (K5).

## 3. Prüfpunkt 3: Z §1

**Hergeleitet (§1.1).** Für binäres A_t ist L × L^{[2]} = v₀v₁(v₀+v₁)(A_{t,0} × A_{t,1}) mit L = A_tv. Also ist a × a^{[2]} stellenweise gleich λ_t⁻¹ mal einer gemeinsamen Konstanten mal a × b. Die Komponenten von a × a^{[2]} sind die drei ausgewerteten Fano-Kubiken. Die Auswertung T_Fano ⊗ H → F^r hat daher dasselbe Bild wie span{(a×b)_i H}, bis auf eine Diagonalskalierung. Sie ist injektiv, weil dieses Bild die Dimension 3n = 15 = dim(T_Fano ⊗ H) hat (Normalenrang, übernommen).

**Hergeleitet (§1.2).**
- Q(R)(a) = Σ a_i(a_i h_i) ∈ P₁J = S, und auf Y gilt Q(R)(λP) = λ R(λP) = 0. Injektiv ist die Abbildung nach Lemma F.
- C = Σ(D_iQ(R_i) + D_i^{(2)}R_i) stimmt an binären Punkten zweimal überein, liegt also in T_Fano ⊗ H, und C(a) = 0. Nach §1.1 ist C = 0 formal.
- Koeffizientenvergleich bei X_j²X_k gibt Σ_i (d_{ij}r_{ik} + d_{ik}r_{ij}) = 0, also (*). Die X_j³-Koeffizienten heben sich in Charakteristik 2 von selbst weg.

Die drei Fälle:
- **ρ = 1:** R = D ⊗ h, und K35a gibt h = 0.
- **ρ = 2, D abhängig:** Man fasst zusammen und ist im Fall ρ = 1.
- **ρ = 2, D unabhängig:** In der Basis D₁, D₂, D₃ zwingt (*) r₁₃ = r₂₃ = 0 und r₁₂ = r₂₁. Daraus folgt D₁(a)²h + D₂(a)²l = 0. Lemma F gilt für jede Außenbasis über F, auch mit nicht binären Koeffizienten (Beweis in `opus-binaerer-schritt-m10-12.md` §1.1: nur det(X^{[2]}) = det(X)² wird gebraucht). Es gibt h = l = 0, dann mit K35a auch k = 0.

**Hergeleitet (§1.3).**
- ℒ = {f ∈ S : b₀f_Y ∈ S_Y} hat genau die Dimension u + ℓ₀: Die Einschränkung auf M_{Y,0} ist surjektiv mit Kern U.
- Bei ℓ₀ = 0 und u = ρ liegen e und e′ in U³ = F_ℛ³.
- a · e = 0 und a · e′ = b · e = 0 sind lineare Syzygien, also gilt e = e′ = 0.
- Auf Ω folgt aus a × (p + bh) = 0 und b × p = 0, dass p = bh (a und b sind unabhängig).
- π angewandt auf R gibt Σ b_i h_i = 0 auf Ω und auf Y (b = b₀a). Das widerspricht der Θ-Injektivität.

d = 1 wird nicht benutzt.

**Nachgerechnet.**
- Programm von Z, `run.sh`: Referenz identisch.
- `gegen.py`, Teil C: Fano-Ränge 3, 6, 7; der Kubikkern ist dreidimensional und von X_i²X_j + X_iX_j² erzeugt.
- Die Gleichwertigkeit C = 0 ⇔ Σ D_i ∧ R_i = 0 an 4000 Zufallsfällen über GF(4), mit ρ ∈ {1, 2}, dim H ∈ {1, 2}, D über GF(4) (nicht nur binär), die Hälfte davon auf der Lösungsmenge.
- Die Lösungsmenge von D₁ ∧ R₁ + D₂ ∧ R₂ = 0 hat für D₁ = (1, ω, 0), D₂ = (0, 1, ω²) genau 4³ Elemente, also die drei Parameter h, k, l.
- Teil D: Die Liste der Hilfstupel ergibt sich aus k_H ∈ [n+3, min(m, 3n)], u ≥ ρ = 15 − k_H, d_Ω, q ≤ 1 und ℓ₀ ≥ 0. Sie hat genau fünf Tupel; gesättigt sind genau (13,2,1,1), (14,1,0,1) und (14,1,1,0).

**Urteil 3: trägt.**

## 4. Prüfpunkt 4: Z §§2.2–2.3

### 4.1 Kerne und Schranken für j (§2.2)

**Hergeleitet.** In beiden Resten ist k_H = m, also J = HP₁. Damit gilt S = JP₁ = HP₂ und C = SP₁ = HP₃ nach Definition, nicht durch Zählung. Die Kerne haben daher die Dimensionen 30 − 27 = 3 und 50 − 43 = 7. Sie enthalten R P₁ (Dimension 3) und R P₂ (Dimension 6); die Multiplikation mit R ≠ 0 ist injektiv. Es folgt ker₂ = R P₁ und ker₃ = R P₂ ⊕ F T.

Für die Syzygien gilt (D, E) ↔ D ⊗ Q_R + E ⊗ f ∈ ker(ℒ ⊗ P₁ → C) mit Bedingung D Q(R) + E F_f ∈ R P₂ + F T. Es folgt j ≤ j₀ + 1. Für j₀ ≤ 1:
- E = 0 ist nach §1.2 ausgeschlossen.
- R ∧ F_f ≠ 0 und R ∧ Q(R) ≠ 0: R hat teilerfremde Koordinaten, ein Keil null gäbe f = 0 bzw. Q_R = 0.
- Proportionale D und E verletzen die Unabhängigkeit von Q_R und f.
- D ∧ (R ∧ Q) = E ∧ (R ∧ F_f) legt den Quotienten D/E fest.

Bei Rang R = 3 schreibt man R = (X₀, X₁, X₂, 0, 0) durch einen Wechsel der H-Basis. Q ist mit binären Koordinatenwechseln verträglich, weil (Σ c_iX_i)² = Σ c_iX_i² für c_i ∈ F₂. Die drei Keilkomponenten X_iX_k(X_i + X_k) haben keinen gemeinsamen linearen Faktor. Also j₀ = 0.

**Hergeleitet (Konstanz-Kern).** Für die Farbe sφ₀ + tφ₁ lautet die Transporterbedingung

  (sa + tb) × (s·ah + t·p(h)) = 0.

Der Koeffizient von st ist e(h), der von t² ist e′(h), der von s² verschwindet. Also gilt H₀ = ker e ∩ ker e′. Die Schranken folgen:
- R1: c ≥ 5 − j;
- R2: c ≥ 5 − 2j;
- c ≤ 4 und j ≥ 1;
- bei Rang R = 3 gilt j = 1.

Die Spiegelstriche in Z §2.2 stimmen.

### 4.2 Der lokale E₁₁-Mechanismus (§2.3)

**Hergeleitet (Übertragung der Zählung).** Mit dim C_Y = dim S_Y = 26 in R1 gilt S_Y = C_Y. Das gibt die Invarianz unter den a_i. Die Kubiken trennen die sieben Punkte, also ist dim (HP₃)_Y = Σ_P dim D_P. Die Quadriken haben nur die Relation „Summe aller sieben“, also ist dim (HP₂)_Y = Σ_P dim D_P − dim ∩_P D_P. Verschiedene λ_t innerhalb eines Punkts stören nicht, weil nur die Kerne D_P^⊥ der Auswertungen eingehen. Damit gilt Σ dim D_P = 26 und ∩ D_P = 0.

Die Kapazität ist:
- 28 bei Rang R = 3, mit dim F₀ = 2;
- 29 bei Rang R = 2 mit binärem Nullpunkt, mit dim F₀ = 3.

In beiden Fällen ist A_P = D_P + F₀, wie in Z.

**Hergeleitet (Übertragung von E₁₁ §3).** Aus D Q(R) + X F_f = B R folgt X | (B + DY) wegen R mod X = (0, Y, 0, 0, 0). Daraus f = D(a)(X+Y)(a)h₁ und Q_R = X(a)(X+Y)(a)h₁. Auf Y verschwindet Q_R, also X(a)f = 0, und es folgt X(P₀) = 0 und Y(P₀) ≠ 0. Weiter:
- e(h) = α(h)(D ⊗ Q_R + X ⊗ f) ist auf Y nur an P₀ nicht null, und dort proportional zum Koeffizientenvektor von X.
- Wegen e = a × p ⊥ p gilt X(p(h)) = 0 an P₀.
- Außerhalb P₀ ist p(h) ∥ a.
- Die Gleichung X T₁ = Y T₂ ist R(T) = 0 auf ganz J ≅ X*.

**Hergeleitet (Übertragung von E₁₁ §4).** Die Trägertafel für j, k und i habe ich Punkt für Punkt nachvollzogen, auch an P₀ mit den p-Zeilen. „Nicht null“ folgt aus A_P = D_P + F₀ mit F₀ = {γ₁ = γ₂ = 0}. Der Raum der rechten Formen, die außerhalb des Y-Paars beide binären Zeilen annullieren, ist über F₂ definiert. Er bildet über ζ ↦ X(a)z injektiv nach U ab (K35a, J ≅ X*). Wegen dim U = u = 1 in R1 hat er höchstens Dimension eins, also ist j bis auf einen Skalar binär. Dasselbe gilt für k und i.

**Hergeleitet (E₁₁ §5).** Die ⟨2,2,3⟩-Projektion benutzt:
- die Relation R in der Form X h₁ = Y h₂;
- U als binäre Gerade: der binäre Ausgabekern, stellenweise reskaliert, mit dim U = 1;
- U₀ = Q_R ≠ 0;
- die drei binären Formen.

**Nicht benutzt werden:** m = 11, die übrigen H-Erzeuger h₃, h₄, h₅, die Zahl der Stellen, die Aussage R₂(11) = 55 und die Nichtexistenz von E₁₁. Die Folgerung „R₂(11) = 55“ steht in E₁₁ erst in §6, und die übernimmt Z nicht.

Ein Unterschied zu E₁₁ ist richtig vermerkt. E₁₁ hat „alle formalen Kubikrelationen in R P₂“ als Satz; Z hat „alle tatsächlichen ersten Syzygien in R P₂“ als Annahme. Für §§3–5 genügt die Annahme, denn dort wird nur gebraucht, dass jede tatsächliche Syzygie ein Vielfaches von (D, X) ist.

**Nachgerechnet (`gegen.py`, Teil E, eigene Kodierung).** Alle 216 Tripel zerfallender binärer Quadriken wurden getestet:
- Die inaktiven Rechtecke haben Spannrang 12, mit den sechs Zielscheiben 15.
- Es gibt höchstens zwei aktive Produkte.
- Verteilung: (0 aktiv, Rang 12, 3 fehlende Ziele) 87, (1, 13, 3) 96, (2, 14, 2) 33. Kein Tripel überlebt.

Das stimmt mit der Tafel in E₁₁ §5 überein. Die Kodierung muss die rechte innere Koordinate mit J₂ vertauschen, weil die rechten Werte an J₂v abgelesen werden. In einer ersten Fassung ohne diese Vertauschung erhielt ich bei zwei aktiven Produkten drei statt zwei fehlende Ziele, ebenfalls ohne Überlebende.

**Urteil 4: trägt.** Korrektur K3 betrifft den Verweis.

## 5. Prüfpunkt 5: Z §3

**Hergeleitet (§3.1, π′ ≥ 2).** In jeder Rang-eins-Basis des Spanns gilt:
- u ≥ 3n − k_H ≥ 1 (Lemma D), weil k_H ≤ dim J = m = 14 < 15;
- u ≤ d_Ω + q, weil ℓ₀ ≥ 0 bei g = 0.

Also gilt |Ω| = 15 + u + d_Ω + q ≥ 17. Bei β ≥ 26 hat die Paarbasis nach FA (K2) und (H2) 2β ≥ 52 Paarprodukte, und die sind Y-Produkte (übernommen). Also gilt |Ω| ≤ 17, und damit:
- |Ω| = 17, u = 1, d_Ω + q = 1, ℓ₀ = 0;
- ρ = 1 wegen 1 ≤ ρ ≤ u.

Die Paarbasis ist eine binäre Zerlegung der Länge 69, denn sie ist eine Basis von R aus binären Rang-eins-Tensoren (FA §3). Z §1.3 gilt für jedes d. Widerspruch, also β ≤ 25 und π′ ≥ 2. β hängt nur vom Spann ab, die Folgerung gilt also für jede Basis.

**Nachgerechnet (Teil D).** Für d ∈ {1, 2} sind die Basen mit |Ω| = 17 genau (u, d_Ω, q) = (1,0,1) und (1,1,0). Alle sind gesättigt.

**Hergeleitet (§3.2).** Die Blockzerlegung (einzeln, Graphpaar, gerader Dreier) gilt bei dim M − dim U ≤ 2; hier ist dim C_Y − dim S_Y = 1 − d_Ω = 0. Es gelten:
- y = s₁ + 2p + 3c₃;
- dim C_Y = s₁ + p + 2c₃, mit Δ = 0 nach Paarzahl-Gegenlesung §3.4 (übernommen);
- ε = s₁ + c₃ und p = y − dim C_Y − c₃.

R1 (u = 1) ergibt |Ω| = 18, y = 51, dim C_Y = 26, ε = 1. R2 (u = 2) ergibt |Ω| = 19, y = 50, dim C_Y = 25, ε = 0. Mit p ≤ β ≤ 25 folgen genau vier Zeilen:

| Zeile | p | c₃ | s₁ | β | π′ | Ziel-B-Rang |
|---|---:|---:|---:|---:|---:|---:|
| R1a | 25 | 0 | 1 | 25 | 2 | 15 |
| R1b | 24 | 1 | 0 | 25 | 2 | 15 |
| R1c | 24 | 1 | 0 | 24 | 3 | 15 |
| R2 | 25 | 0 | 0 | 25 | 2 | 16 |

**Nachgerechnet:** `gegen.py`, Teil D, und das Programm von Z ergeben dieselben vier Zeilen.

**Urteil 5: trägt.** Die Invarianz von k_H, die Z in §3.1 anführt, wird nicht gebraucht (K4).

## 6. Korrekturen

- **K1 (F, Ergebnistafel, Zeile zu i′ ≤ max(0, b_Ω − 3)):** „an bekannten Verfahren nachgerechnet“ ist zu stark. In allen fünf Kontrollen ist j_Ω = 0, die Ungleichung wird also nur trivial ausgeübt. Richtig: hergeleitet; an Kontrollen nur im Fall j_Ω = 0 bestätigt. Nicht triviale, nicht scharfe Fälle stehen in Teil A2 von `gegen.py`.
- **K2 (F §4):** Die Voraussetzung c = n ist bei n = 5, m = 14 unerfüllbar (§2). F §4.3 ist für 14.7 und 14.8 gegenstandslos. Mit H₀ (c ≤ 4) statt H gibt (8) nur dim L_Ω ≤ 6 bzw. 7, also ist §4.2 nicht anwendbar.
- **K3 (Z, Ergebnistafel, Zeile „Bei u = 1 muss …“):** Der Verweis „siehe §3.3“ meint §2.3.
- **K4 (Z §3.1):** Für u ≥ 1 in jeder Basis genügt k_H ≤ m. Die Berufung auf die Invarianz von k_H (Satz P und Keilbeschreibung) ist überflüssig.
- **K5 (Z §2.1, letzter Absatz):** Statt „ein Grund, die dortige bedingte Kopplung nicht … einzusetzen“ gilt: Ihre Voraussetzung widerspricht 3c ≤ m, sie ist in der Klasse n = 5, m = 14 leer.

# Teil 2: Was sich ergibt (vermutet)

1. **Ziel B über den konstanten Teil.**
   - *Hergeleitet:* Die lineare Abbildung B ↦ (G ↦ G BᵀJ₂) schickt B_t auf A_t ⊗ η_t (t ∈ Ω, G ∈ H₀). Also gilt rank{B_t : t ∈ Ω} ≥ rank{A_t ⊗ η_t : t ∈ Ω}, und dieser Rang ist unabhängig von der Skalierung der Stellen.
   - *Nachgerechnet:* In den vier binären Kontrollverfahren gilt Gleichheit (15, 16, 17).
   - *Vermutet:* In R1 und R2 mit c ∈ {3, 4} (Zielraum F^{3×2} ⊗ H₀* der Dimension 18 bzw. 24) erreicht rank{A_t ⊗ η_t} die Ziel-B-Schwellen 15 bzw. 16. Das wäre der fehlende lineare Rang, den Z §3.3 nicht aus dem Normalenspann gewinnt.
2. **Die Kubikklasse T ist in R1 durch den Fehler bestimmt.** Bei Rang R = 3 ist j = 1 und c = 4. Der ganze erste Fehler sitzt dann auf einer Richtung h ∉ H₀, und T ≡ D Q(R) + E F_f modulo R P₂.
   - *Vermutet:* Mit ℒ_Y an einem einzigen Punkt P₀ lässt sich die Trägertafel aus E₁₁ §4 mit T statt R P₂ neu aufstellen. Der nächste Ausschluss liegt eher dort als in Ziel B.
3. **Die Paarbasis als Rahmen für die Reste.** Bei β = 25 hat die Paarbasis 50 Paarprodukte und 19 Kernterme. Nach Z §1.3 ist dort |Ω| ∈ {18, 19}, also gibt es höchstens einen Y-Kernterm, gleich welches d die Basis hat.
   - *Vermutet:* In dieser Basis lassen sich R1a, R1b und R2 einheitlich behandeln, ohne die d = 1-Basis.

# Anhang

## A. Programme und Rechenblöcke

| Datei | Inhalt |
|---|---|
| `gegen.py` | eigene Nachrechnung, Teile A, A2, B, C, D, E (siehe Kopf der Datei); GF(2¹⁶) mit x¹⁶ + x¹² + x³ + x + 1, Ordnung des Erzeugers geprüft; Zufall mit festem Startwert |
| `ausgabe.txt` | Ausgabe von `gegen.py` |
| `run.sh` | Prüfprogramme von F und Z, dann `gegen.py` mit Vergleich gegen `ausgabe.txt` |

Daten: die vier binären Verfahren aus `erkundung/steigung-fuenf/pappus/` (Blobs wie in F §5) und `verfahren/3x2x{5,6,7,8}-r*-hk71.json` modulo 2 (Brent modulo 2 geprüft).

**Rechenblöcke (vier, alle unter einer Minute):**
1. Programme von F und Z;
2. erster Lauf von `gegen.py`;
3. Teil E nach Korrektur der J₂-Kodierung;
4. Endlauf mit `run.sh`.

## B. Gelesen

- `CLAUDE.md`; der Auftrag; von `PROTOKOLL.md` nur die Überschriften; von `STATUS.md` nur den Kopf; `LOG.md` nicht.
- `versuche/README.md` (Kopf) und `versuche/V-ES-ersparnis-zwei-rahmen.md`.
- F und Z ganz, mit Programmen.
- `opus-m14-f2-lage.md` ganz; `chatgpt-restprofile-9-11.md` §§0, 3–4.
- `a10-a12/opus-binaerer-schritt-m10-12.md` §§1–2; `a10-a12/fable-beweisarchitektur.md` §8.
- `a10-a12/chatgpt-e11-f2-letzter-datensatz.md` ganz; `a10-a12/codex-astra-e11-c12-f2.md` §§1–4 (Anfang).
- `moonshots/3213-fanokern/fable-beweisarchitektur-m13.md` §§2–6.1; `moonshots/3213-fanokern/gegenlesung-paarzahl.md` Teil 1.
- Nicht gelesen: `chatgpt-gegenlesung-m14-lage.md`, `opus-gegenlesung-typ-3000-4001.md`, `chatgpt-typ-4001.md`, `chatgpt-rangabschaelung-e11.md`. Ihre Inhalte gehen nur als übernommene Eingänge ein, die ich hier ausdrücklich so nenne.

## C. Verbrauch und Offenlegung

Keine Subagenten, keine Fremdmodell-Anfragen, kein Lean. Aus dem Projektgedächtnis wurde mir nichts eingeblendet. Alle übernommenen Eingänge sind Texte ohne Status unter `erkundung/`. Die Urteile hier hängen an ihnen, insbesondere an Θ-Injektivität und Normalenrang, Lemma F, Lemma D, den Fehlertripeln aus Astra §3, (15) aus RP und FA (H2), (K2).
