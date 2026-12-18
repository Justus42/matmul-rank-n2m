Außerhalb der Stufen, kein Status.

# Rechentest Kurvenschema für ⟨3,2,m⟩ mit fünf Blättern

Autor: Claude Code (Opus) · Datum: 18.12.2026 · Auftrag: `erkundung/moonshots/astra-konstruktion/auftrag-opus-kurvenschema-32m.md`
Programme und Rohdaten: `erkundung/moonshots/astra-konstruktion/kurvenschema-32m/`

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| In keinem der gerechneten Ansätze (ω,g,h) = (1,1,0), (1,1,1), (1,2,1), (2,1,1), (2,2,2), (1,1,2) wurde eine Lösung mit N = 5 gefunden. Kein Start erreichte ein Residuum < 10⁻⁸. | gerechnet (§4) | Für h ≥ 1 nur numerisch. Ein Ausschluss fehlt. |
| **Aussage H0:** Haben alle W_ic und V_ck konstante Koeffizienten (h = 0), dann ist N ≥ np, und zwar für jede Ordnung ω und jeden Blattgrad g. Insbesondere hat ⟨3,2⟩ mit N = 5 bei h = 0 keine Lösung. | hergeleitet (§3) | Gegenlesung. |
| Alle Fast-Lösungen (Residuum bis ~10⁻⁶) entstehen durch Abwandern ins Unendliche: Das Residuum fällt wie eine Potenz der Parametergröße. Dabei fallen die Blätter numerisch zusammen. Die Blattmatrix hat bei (1,1,1) numerisch Rang 1, bei (2,2,2) nähert sie sich Rang 2. Das ist ein Grenzrang-Phänomen und keine exakte Lösung. | gerechnet (§5) | Kein Ausschluss endlicher Lösungen außerhalb der erreichten Startbereiche. |
| Bei fest vorgegebenen generischen Blättern, abhängig vom Rang 4 oder unabhängig vom Rang 5, bleibt das Residuum bei ≈ 1,4–1,6. Es gibt dort weder Lösung noch Grenzlösung. | gerechnet (§5.4) | Nur Stichproben von je zwei Blattwahlen. |
| Fables Aussage K2 wird von den Rechnungen nicht berührt. Ein Widerspruch zu K2 trat nicht auf. Die Fast-Lösungen sind sogar stärker entartet als K2 verlangt. | gerechnet (§6) | — |
| Brent-Aufbau nach Fables Termzählung: Programm, exakt nachgerechnet an der Schulmethode (6m Terme) und am Produktregel-Schema für ⟨1,1,m⟩ (2m Terme). Für N = 5 entfällt er mangels Lösung. | gerechnet (§7) | — |
| Ob für h ≥ 1 eine exakte Lösung mit N = 5 existiert. | offen (§8) | Herleitung oder exakte Suche mit variablen Koeffizienten. |

Keine Subagenten, keine Fremdmodell-Anfragen. Rechenblöcke je höchstens 28 Minuten (`timeout 1700`).

## 1. Aufgabe und Umsetzung

**übernommen (Quelle: Auftrag; Fable §3).** Gesucht sind Polynome x^c_jk(t) vom Grad ≤ g sowie Operatoren W_ic und V_ck der Ordnung ≤ ω mit Koeffizientengrad ≤ h, für c = 1,…,5, i,j ≤ 3 und k,k′ ≤ 2, mit

  Σ_c W_ic ∘ x^c_jk ∘ V_ck′ = δ_ij δ_kk′  in der Weyl-Algebra K⟨t,∂⟩/(∂t − t∂ − 1).

**gerechnet (Umsetzung).**
- `weyl.py`: exakte Normalordnung t^a∂^b. Die Strukturkonstanten Γ geben den Koeffizienten von t^x∂^y in (t^{a}∂^{b})·t^e·(t^{a′}∂^{b′}).
- `suche.py`: Unbekannte sind alle Koeffizienten, reell. Das Residuum ist das volle System der 36 Operatorgleichungen, Koeffizient für Koeffizient, also 36·(2h+g+1)(2ω+1) Gleichungen. Gerechnet wird mit Levenberg–Marquardt (`scipy.optimize.least_squares`, `method='lm'`) und analytischer Jacobi-Matrix. Die Jacobi-Matrix ist mit zentralen Differenzen abgeglichen, Abweichung 1,2·10⁻⁸ bei Einträgen bis 47. Optional gibt es einen Ridge-Term λ‖θ‖².
- `verfolge.py`: setzt einzelne Läufe in Abschnitten fort und protokolliert Residuum und Parametergröße.
- `diagnose.py`: Singulärwerte der Blattmatrix M(t) = (x^c_jk(t)) ∈ K^{6×5} und der Jacobi-Matrix am besten Punkt.
- `festblatt.py`: Suche mit fest vorgegebenen Blättern.
- `brent.py`: exakte Kontrolle eines Schemas über ℚ und Aufbau der Zerlegung für kleine m mit Kontrolle der vollen Brent-Identität.
- `lauf.sh`, `ridge.sh`: die Läufe dieses Berichts. Rohdaten liegen in `ergebnisse/*.jsonl`.

**hergeleitet.** Eichfreiheiten, die man bei Rang- und Normangaben beachten muss:
- Je Blatt die Skalierung (W_c, x^c, V_c) ↦ (aW_c, bx^c, cV_c) mit abc = 1.
- Verschiebung t ↦ t + s und Streckung t ↦ λt, ∂ ↦ λ⁻¹∂.
- Die Symmetrie GL₃ × GL₂ des Tensors ⟨3,2,1⟩, die auf W, x und V zugleich wirkt.

Sie erklären einen Teil des Kerns der Jacobi-Matrix.

## 2. Kontrollen

**gerechnet** (`ergebnisse/kontrollen.jsonl`, `python3 weyl.py`, `python3 brent.py`).

| Kontrolle | Ergebnis |
|---|---|
| ∂∘t − t∘∂ = 1 in `weyl.py` | ergibt {(0,0): 1}. Außerdem ∂²∘t² = t²∂² + 4t∂ + 2. |
| Schulmethode N = 6, ω = g = h = 0 | 10 von 10 Starts lösen, Residuum ~10⁻¹⁶, Jacobi-Rang 36. Die Zerlegung nach `brent.py` ist exakt richtig mit 6m Termen für m = 1, 2, 3. |
| N = 5, ω = g = h = 0 (kommutativ) | 10 von 10 Starts enden bei Residuum 1,000, also ist genau ein Einheitsterm verfehlt. Das passt zur Rangschranke 6. |
| Produktregel-Zwang: n = p = 1, N = 2, ω = g = 1, h = 0, x(0) = 0 erzwungen | 10 von 10 Starts lösen (~10⁻¹⁷). Kommutativ ist das unmöglich, der Löser findet also Lösungen, die die Produktregel brauchen. Das exakte Schema ∂∘t∘1 − 1∘t∘∂ = 1 gibt nach `brent.py` eine exakt richtige Zerlegung von ⟨1,1,m⟩ mit 2m Termen für m = 1,…,4. Fables Schranke ist N(m+c_V+g) = 2m+2; Terme mit Faktor null fallen weg. |
| n = p = 1, N = 1, x(0) = 0 | keine Lösung (Residuum 0,71 bzw. 0,21). Das passt: In der nullteilerfreien Weyl-Algebra wäre W x V = 1 nur mit Einheiten möglich. |

**gerechnet (Nebenbefund).** N = 6 mit erzwungenem x(0) = 0 hat bei (1,1,0) und (1,1,1) keine Lösung, das Residuum bleibt ≥ 1. Als Positivkontrolle für N = np taugt das daher nicht. Lösbar ist erst die naheliegende Verdopplung N = 12: je (j,k) ein Produktregel-Paar.

## 3. Aussage H0: konstante Koeffizienten schließen N < np aus

**hergeleitet.** Sei char K = 0, seien n, p, N beliebig und W_ic = W_ic(∂), V_ck = V_ck(∂) Operatoren mit konstanten Koeffizienten beliebiger Ordnung. Die x^c_jk ∈ K[t] seien beliebigen Grades ≤ g. Gilt Σ_c W_ic x^c_jk V_ck′ = δ_ij δ_kk′, dann ist N ≥ np.

Herleitung:
1. Die Identität gilt in der Weyl-Algebra, also auf jedem Modul, insbesondere auf K[t,z]·e^{zt}. Dort gilt V(∂)e^{zt} = V(z)e^{zt}. Für ein Polynom f gilt W(∂)(f e^{zt}) = e^{zt} W(z+∂)f = e^{zt} Σ_l W^{(l)}(z) f^{(l)}/l!. Mit x_A := Σ A_jk x_jk folgt für jedes A ∈ K^{n×p}, identisch in t und z:

   Σ_c Σ_l (1/l!) W_ic^{(l)}(z) · (x^c_A)^{(l)}(t) · V_ck′(z) = A_ik′.   (H1)

2. Fixiere z = z₀. Auf M = (K^{g+1})^N, dem Raum der Jets j = (j_{l,c}), sei Ψ(j)_{ik′} := Σ_c Σ_l (1/l!) W_ic^{(l)}(z₀) j_{l,c} V_ck′(z₀). Ψ hängt nicht von t ab. Mit dem Jet J_A(t) := ((x^c_A)^{(l)}(t))_{l,c} sagt (H1): Ψ(J_A(t)) = A für alle t.
3. Sei S: M → M die Verschiebung (j_l) ↦ (j_{l+1}) je Blatt, mit j_{g+1} := 0. Dann ist d/dt J_A = S J_A. Ableiten von (H1) nach t gibt Ψ(S^k J_A(t)) = 0 für alle k ≥ 1.
4. Fixiere t = τ. Sei 𝒥 ⊂ M der K[S]-Untermodul, der von den np Jets J_{E_jk}(τ) erzeugt wird. Wegen Ψ(S𝒥) = 0 und Ψ(J_A) = A induziert Ψ eine surjektive Abbildung 𝒥/S𝒥 → K^{n×p}. Also ist dim 𝒥/S𝒥 ≥ np.
5. Als K[S]-Modul ist M ≅ (K[S]/(S^{g+1}))^N, mit einem Jordanblock je Blatt. Über dem Hauptidealring K[S] ist jeder Untermodul eines von N Elementen erzeugten Moduls von höchstens N Elementen erzeugt. Da S nilpotent ist, ist dim 𝒥/S𝒥 die minimale Erzeugendenzahl von 𝒥 (Nakayama). Also ist np ≤ N.

**hergeleitet (Einordnung).**
- H0 schließt den Ansatz (1,1,0) des Auftrags exakt aus, ebenso jedes (ω,g,0).
- Fables K2 (§4.2) behandelt erste Ordnung mit variablen Koeffizienten und verlangt dort nur abhängige Blätter. H0 behandelt konstante Koeffizienten bei beliebiger Ordnung und schließt N < np ganz aus.
- Fables Aussage J (§5) betrifft eine spezielle translationsinvariante Form e^{∓T∂} in δ Variablen. H0 ist für δ = 1 die allgemeine translationsinvariante Form mit getrennten Blättern.
- Ein Kurvenschema mit N < np braucht also in W oder in V variable Koeffizienten.
- Mit δ ≥ 2 Variablen trägt Schritt 5 nicht, denn K[S₁,…,S_δ] ist kein Hauptidealring.

**gerechnet (Abgleich).** Die Numerik zu (1,1,0) passt zu H0 (§5.1): Das Residuum fällt dort nur bei wachsender Parametergröße.

## 4. Suche bei N = 5

**gerechnet** (`lauf.sh`, `ergebnisse/haupt.jsonl`, `ergebnisse/haupt-222-einzeln-*.txt`). Methode in allen Zeilen: Levenberg–Marquardt mit analytischer Jacobi-Matrix, Zufallsstarts θ₀ ~ 𝒩(0,1), höchstens 4000 Funktionsauswertungen je Start (3000 bei den Einzelstarts zu (2,2,2)). Kein Start erreichte Residuum < 10⁻⁸.

| (ω,g,h) | Unbekannte | Gleichungen | Starts | bestes ‖Residuum‖₂ | max\|θ\| dort | Median | Ausschluss |
|---|---:|---:|---:|---:|---:|---:|---|
| (1,1,0) | 110 | 216 | 24 + 5 | 1,4·10⁻⁴ | 1753 | 1,4·10⁻³ | exakt ausgeschlossen (H0, §3) |
| (1,1,1) | 160 | 432 | 24 | 1,2·10⁻⁵ | 113 | 3,6·10⁻⁵ | nur numerisch |
| (1,2,1) | 190 | 540 | 24 | 1,2·10⁻⁵ | 103 | 4,2·10⁻⁵ | nur numerisch |
| (2,1,1) | 210 | 720 | 24 | 1,4·10⁻⁵ | 94 | 0,77 | nur numerisch |
| (2,2,2) | 315 | 1260 | 18 | 1,2·10⁻³ | 33 | 0,53 | nur numerisch |
| (1,1,2) (nach Ermessen) | 210 | 648 | 10 | 1,2·10⁻⁵ | 83 | 4,7·10⁻⁵ | nur numerisch |

Zum Vergleich: Die Nulllösung hat Residuum √6 ≈ 2,45.

**gerechnet.** Zu (2,2,2): drei Läufe zu je 6 Starts, Samen 17–19, Ausgabe je Start in `ergebnisse/haupt-222-einzeln-*.txt`. Ein Start braucht bis zu 15 Minuten. 13 der 18 Starts endeten bei Residuum 0,42–0,64, 9 davon an stationären Punkten (Abbruch vor 3000 Auswertungen). Drei Starts erreichten ≤ 6·10⁻³ und liefen in die Täler aus §5, zwei endeten bei 0,17 und 0,23. Zwei erste Läufe mit je 12 Starts in einem Block habe ich vor dem Zeitlimit ohne Ausgabe abgebrochen; sie sind nicht gezählt.

**gerechnet.** Die kleinen Residuen sind keine Lösungen. Bei keinem Ansatz konvergiert ein Lauf auf einen Punkt beschränkter Größe; Belege in §5. Gröbner-Basen kamen nicht zum Einsatz: Schon (1,1,1) hat 160 Unbekannte in trilinearen Gleichungen. Für h = 0 ersetzt H0 die Gröbner-Rechnung.

**gerechnet (Rang des linearisierten Systems).** Am besten Punkt zu (1,1,1), Residuum 3,0·10⁻⁶ nach Ausgleich der Blattskalen, hat die Jacobi-Matrix numerischen Rang 75 von 160 (Schwelle 10⁻⁶·σ_max). Zu (1,1,0), Residuum 3,3·10⁻⁴, ist der Rang 72 von 110. Der große Kern kommt von den Eichungen und von der Entartung in §5.3.

## 5. Grenzverhalten statt Lösung

### 5.1 Ridge-Reihen

**gerechnet** (`ridge.sh`, `ergebnisse/ridge-110.jsonl`, `ergebnisse/ridge-111.jsonl`). Minimiert wird ‖Residuum‖² + λ‖θ‖². Hätte das System eine exakte Lösung θ* in Reichweite der Starts, dann wäre das Optimum höchstens λ‖θ*‖². Für λ → 0 bliebe die Parametergröße dann beschränkt, und das Residuum fiele mindestens wie √λ.

| λ | (1,1,0): Residuum / max\|θ\| | (1,1,1): Residuum / max\|θ\| |
|---|---|---|
| 10⁻² | 0,544 / 1,8 | 0,382 / 1,7 |
| 10⁻³ | — | 0,156 / 2,4 |
| 10⁻⁴ | 0,135 / 4,5 | 0,065 / 3,2 |
| 10⁻⁵ | — | 0,027 / 4,2 |
| 10⁻⁶ | 0,034 / 11,3 | 0,0116 / 5,6 |
| 10⁻⁷ | — | 0,0052 / 7,2 |
| 10⁻⁸ | 0,0093 / 33,2 | 0,0022 / 9,6 |

Bei (1,1,1) gilt über sechs Zehnerpotenzen sehr gleichmäßig: Residuum ∝ λ^0,36 und max|θ| ∝ λ^−0,11, also Residuum ≈ c·max|θ|^−3,3. Bei (1,1,0) gilt Residuum ≈ c·max|θ|^−1,1. Eine Sättigung ist nicht zu sehen. Das ist das Bild einer Grenzlösung. Quantitativ: Bei λ = 10⁻⁶ hätte jede exakte Lösung mit ‖θ*‖₂ ≲ 11 in den gefundenen Tälern ein kleineres Optimum geliefert. Das gilt nur für die lokale Suche.

### 5.2 Verfolgte Läufe

**gerechnet** (`verfolge.py`, `ergebnisse/verfolge-111.jsonl`). Sechs Starts zu (1,1,1) wurden je 6 × 2000 Auswertungen fortgesetzt. In allen sechs fällt das Residuum monoton, und max|θ| wächst monoton. Beispiel: 4,7·10⁻⁵ bei 84, dann 1,4·10⁻⁵ bei 126, 7,0·10⁻⁶ bei 158 und 3,0·10⁻⁶ bei 211. Der Exponent ist ≈ 3, wie in §5.1.

**gerechnet** (`verfolge222.py`, `ergebnisse/verfolge-222.jsonl`). Der beste (2,2,2)-Start wurde in 8 Abschnitten fortgesetzt. Das Residuum fällt von 7,1·10⁻³ bei max|θ| = 28 auf 3,2·10⁻⁴ bei 45. In den letzten Abschnitten ist der Exponent wieder ≈ −3.

**gerechnet** (`einbettung.py`, `ergebnisse/einbettung-*.jsonl`). Die (1,1,1)-Fast-Lösung mit Residuum 3,0·10⁻⁶ wurde in (2,1,1) und (2,2,2) eingebettet. Alle Koordinaten erhielten eine normalverteilte Störung mit Standardabweichung 10⁻³. Nach 4 × 1000 Auswertungen kehrt der Lauf in beiden Fällen zur Fast-Lösung zurück, mit Residuum 3,0·10⁻⁶ bei Größe ≈ 210, und stagniert dort. Die zusätzliche Freiheit öffnet in der Nähe keinen Weg zu einer exakten Lösung.

### 5.3 Zusammenfallende Blätter

**gerechnet** (`diagnose.py`, Punkte `ergebnisse/best-111.npy`, `best-110.npy`). Nach Ausgleich der Blattskalen wurden die Singulärwerte der Blattmatrix M(t), relativ zum größten, an t = 0,3, 1,7 und −2,2 bestimmt.

- (1,1,1): (1, 9·10⁻⁷, 9·10⁻⁷, 7·10⁻⁷, 7·10⁻⁷), an den anderen Stellen ebenso. Alle fünf Blätter liegen bis auf eine relative Störung ~10⁻⁶ auf derselben Kurve x^c(t) ≈ λ_c·x(t).
- (1,1,0): (1, 1,4·10⁻³, 3·10⁻⁸, 3·10⁻⁸, 2·10⁻⁸). Vier Blätter fallen zusammen, das fünfte ist klein (Norm 1,2 gegen 265).
- (2,2,2), Endpunkt aus §5.2 mit Residuum 3,2·10⁻⁴: (1, 0,23, 4·10⁻⁴, 8·10⁻⁵, 6·10⁻⁵). Die Blätter nähern sich einer Ebene. Die Jacobi-Matrix hat dort Rang 271 von 315.

**hergeleitet (Deutung, heuristisch).** Das ist die bekannte Bauart von Grenzrang-Zerlegungen: Blätter x + εy^c mit Operatoren der Größe ε^{−k}. Die Differenzenquotienten ersetzen dann Ableitungen in zusätzlichen Richtungen y^c. Im Limes entsteht ein Jet-Schema in mehr als einer Variablen, wie in Fable §5 oder bei Astra. Die Läufe finden also Approximationen und kein Kurvenschema. Ob die Grenzwerte eine Grenzrang-Zerlegung von ⟨3,2,m⟩ mit 5m + O(1) Termen liefern, habe ich nicht untersucht. Für den Auftrag ist das ohne Belang, denn gefragt ist der Rang.

### 5.4 Fest vorgegebene Blätter

**gerechnet** (`festblatt.py`, `ergebnisse/festblatt.jsonl`). Die Blätter x^c sind fest und zufällig gewählt, Koeffizienten ~𝒩(0,1). Gesucht wird nur über W und V. Das Problem ist dann bilinear.
- „rank4": x⁵ = Σ_{c≤4} r_c x^c mit zufälligen Konstanten r_c. Die Blattpunkte sind dann linear abhängig, wie K2 es für erste Ordnung verlangt.
- „rank5": fünf unabhängige Blätter.

| (ω,g,h) | Blätter | Unbekannte | Gleichungen | Starts je Blattwahl | bestes Residuum (2 Blattwahlen) |
|---|---|---:|---:|---:|---|
| (1,1,1) | rank4 | 100 | 432 | 6 | 1,570 / 1,622 |
| (1,1,1) | rank5 | 100 | 432 | 6 | 1,588 / 1,591 |
| (2,1,1) | rank4 | 150 | 720 | 4 | 1,418 / 1,474 |
| (2,1,1) | rank5 | 150 | 720 | 4 | 1,466 / 1,463 |

Die Läufe enden mit beschränkten Parametern (max|θ| ≤ 16). Bestes Residuum und Median fallen zusammen. Bei getrennten Blättern gibt es hier also weder eine Lösung noch ein Abwandern. Die Fast-Lösungen aus §4 hängen am Zusammenfallen der Blätter.

## 6. Abgleich mit K2

**übernommen (Quelle: Fable `fable-zweiter-term.md` §4.2).** Bei ω = 1 und N < np müssen die Blattpunkte x¹(t),…,x⁵(t) über K(t) linear abhängig sein.

**gerechnet.** Kein Widerspruch zu K2:
- Es gibt keine exakte Lösung, an der K2 zu prüfen wäre.
- Die Fast-Lösung zu (1,1,1) hat eine Blattmatrix vom numerischen Rang 1, die zu (2,2,2) nähert sich Rang 2. Beide liegen weit unter der Grenze 4 aus K2.
- Abhängige, aber getrennte Blätter (rank4 in §5.4) helfen nicht. Ihre Residuen liegen so hoch wie bei unabhängigen Blättern.

Als Nebenbedingung habe ich K2 nicht eingebaut. Die freie Suche fand ohnehin nur noch stärker entartete Blätter.

## 7. Brent-Aufbau

**gerechnet** (`brent.py`). Das Programm baut zu einem exakt gegebenen Schema die Zerlegung nach Fable §3:
- β_r(B) = (Vf)_c(p_r), mit f_k aus den Zeilen von B;
- α_r(A) = x^c_A(p_r);
- γ_r = W angewandt auf die Lagrange-Basis zu m + c_V + g Stützstellen.

Anschließend rechnet es die volle Brent-Identität exakt über ℚ nach. Kontrolliert ist das an der Schulmethode (6m Terme, m = 1, 2, 3) und am Produktregel-Schema für ⟨1,1,m⟩ (2m Terme, m = 1,…,4). Für N = 5 gibt es keine Lösung, auf die man es anwenden könnte. Ein Termzahlvergleich mit 5m + Konstante entfällt daher.

## 8. Was offen bleibt

**offen.** Ob es für h ≥ 1 ein Kurvenschema mit N = 5 gibt. Die Rechnungen geben dafür keinen Hinweis:
- Alle Fast-Lösungen zeigen Grenzverhalten mit zusammenfallenden Blättern.
- Getrennte Blätter bleiben weit vom Ziel entfernt.

Ein Ausschluss für h ≥ 1 fehlt.

**hergeleitet (Ansatzpunkt).** Für ω = 1 und variable Koeffizienten lassen sich die Gleichungen kompakt schreiben. Sei W_c = w0_c + w1_c∂ und V_c = v0_c + v1_c∂, mit w ∈ L³ und v ∈ L², L = K(t). Setze

  a_c(λ) := (w0_c − w1_c′) + λ·w1_c,  b_c(λ) := v0_c + λ·v1_c,  U := Σ_c x^c ⊗ w1_c v0_cᵀ.

Gerechnet wird im Tensorraum L^{3×2} ⊗ L^{3×2}. Der erste Faktor wird mit A gepaart, Id ist die Identität. Die Operatoridentität ist dann gleichwertig mit:
- Y := Σ_c x^c ⊗ a_c(λ) b_c(λ)ᵀ hängt nicht von λ ab;
- Y + U′ = Id.

Die Koeffizienten von λ² und λ sind Fables Ordnungsgleichungen (§4.2), umgeschrieben. Die Bedingung Y + U′ = Id ist die Gleichung nullter Ordnung. Die Blattskalierung W_c ↦ W_c∘f, V_c ↦ f⁻¹V_c lässt a_c b_cᵀ unverändert. Die Verschiebung ∂ ↦ ∂ + λ(t) entspricht der Konjugation mit e^{∫λ}.

Paart man mit R := {x^c}^⊥, so gilt wegen dim R = 6 − s ≥ 2 (K2) für φ ∈ R:

  Σ_c ⟨φ, x^c′⟩ w1_c v0_cᵀ = φ,  Σ_c ⟨φ, x^c′⟩ w1_c v1_cᵀ = 0,  Σ_c ⟨φ, x^c′⟩ (w0_c − w1_c′) v1_cᵀ = −φ.

Einen Widerspruch habe ich daraus noch nicht gewonnen.

**offen.** Weitere Ansatzgrößen, etwa (2,3,2) oder (3,1,1), sowie Suchen modulo p habe ich nicht gerechnet. Nach §5 würde ich sie nur mit einer Nebenbedingung gegen das Zusammenfallen der Blätter rechnen, etwa mit fest getrennten Blättern wie in §5.4 oder mit einer Strafe auf die kleinen Singulärwerte von M(t). Sonst findet die Suche wieder Grenzlösungen.

## 9. Reproduktion

```
cd erkundung/moonshots/astra-konstruktion/kurvenschema-32m
pip install numpy scipy
python3 weyl.py; python3 brent.py           # Kontrollen, exakt
python3 suche.py --N 6 --omega 0 --g 0 --h 0 # Schulmethode numerisch
./lauf.sh                                   # Hauptläufe -> ergebnisse/haupt.jsonl
./ridge.sh 1 1 1 4                          # Ridge-Reihe
python3 verfolge.py 1 1 1 11 6 6 ergebnisse/best-111.npy
python3 diagnose.py 1 1 1 ergebnisse/best-111.npy
python3 festblatt.py 1 1 1 6 rank4
python3 verfolge222.py; python3 einbettung.py 2 2 2 1 4 1e-3
```

Verbrauch: keine Subagenten, keine Fremdmodell-Anfragen, Rechenzeit insgesamt etwa 2,5 Stunden auf 4 Kernen.
