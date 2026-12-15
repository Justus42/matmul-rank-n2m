Außerhalb der Stufen, ungeprüft, kein Status.

# Moonshot 443: Zwei Nullproduktschnitte, Dualraum und eine allgemeine Untergrenze 31

## 0. Ergebnis und Grenzen

**Hergeleitet (Beweisentwurf).** Für jeden Körper K gilt

$$R_K(\langle4,4,3\rangle)=R_K(\langle4,3,4\rangle)\ge31.$$

Dies schließt Länge 30 aus. Länge 29 und darunter werden bereits durch die neue Zweitschnitt-Ungleichung ausgeschlossen, alternativ durch Substitution aus dem geprüften Rang 26 für ⟨4,2,4⟩. Für Länge 31 ergibt sich ein weiterer **bedingter** Profilfilter: sofern der Ausgabedualraum keinen nichtnull A-invarianten Unterraum enthält (etwa bei Rang-eins-Freiheit der linken Faktoren), gilt für den Dualzuwachs g ≥ 2 und

$$(\rho,\delta)\in\{(3,1),(3,2),(4,1)\}.$$ Ohne die Zusatzannahme gelten nur die Ungleichungen aus §7.2.

Das Ziel, den exakten Rang zu bestimmen, ist **nicht erreicht**. Kein kürzeres Verfahren konstruiert; keine unabhängige Gegenlesung, kein Lean-Lauf. Die Untergrenze 31 wäre eine Verbesserung der gefundenen allgemeinen Literaturuntergrenze 28 um drei, davon zwei bereits durch direkte Verwendung des projektinternen 26er-Rangs. Über F₂ ist Wu–Pengs veröffentlichter Wert 32 stärker. Neuheit des Beweisschritts 30 → 31 nicht abschließend geprüft.

## 1. Lesestand, Rahmen und Literatur

Nur lesend: `Justus42/matmul-rank-n2m`, `main`, Commit [`6afa6232407f3c1beb994bc99585c3f8e3266bd0`](https://github.com/Justus42/matmul-rank-n2m/commit/6afa6232407f3c1beb994bc99585c3f8e3266bd0), 15.12.2026. Abgerufen: rekursive Dateiliste (4290 Einträge, nicht abgeschnitten); gelesen in den einschlägigen Teilen: README.md, erkundung/LANDKARTE.md, erkundung/fable-grundfragen.md §§0–2 und Übersicht, erkundung/n2n/chatgpt-n4-beweisfassung.md §§1–3, erkundung/n2n/chatgpt-moonshot-4210.md §§0–4.2, erkundung/n2n/chatgpt-produktvariante.md §§0–1. Das Repo ist primär auf innere Dimension 2 ausgerichtet; kein eigener 443-Strang wurde in der Dateiliste gefunden. Die Übertragung unten wird eigenständig hergeleitet, nicht als unmittelbare Instanz eines N2M-Satzes behauptet. Das Repo wurde nicht vollständig Datei für Datei gelesen.

Übernommener Beweiseingang: `MatMulRank.rank_four_two_four_eq_26` (README, `lean/MatMulRank/Solution.lean`, B-034/Ergebnis Rang 444), über jedem Körper. Im Projekt geprüft; hier nicht nochmals gebaut. Symmetrien des Matrixmultiplikationstensors erlauben beliebige Permutation der drei Formatzahlen (zyklische Spurform und Transposition).

Externe Quellen, Abruf 15.12.2026:

- [Leaps in Bounds, 3-4-4](https://leapsinbounds.org/constants/matmul-rank-3-4-4/): allgemeine komplexe Literaturuntergrenze 28 (Bläser 1999), Obergrenze 38 (Smirnov 2013, dort nachgeprüftes Zertifikat vom 11.12.2026). Die Obergrenze über C ist nicht automatisch eine Obergrenze über jedem Körper.
- Wu, Peng, [Lower bounds of 32 and 39 for binary matrix multiplication](https://hexagonmath.org/2612.00461v1), 04.12.2026, PDF-Fassung 1.1.0 vom 05.12., S. 1–2: 32 ≤ R_F2(3,4,4) ≤ 38. Ihre rank-and-weight-Relaxation stößt bei 33 auf einen Zeugen. Hier wird keine Verbesserung ihrer binären Schranke behauptet.
- Tomar, [The rank of 4×4 matrix multiplication over F2 is at least 35](https://hexagonmath.org/2611.00372v2): binäre Substitution und 3×3-Quotienten; ein methodischer Vergleich. Die eigene Substitutionsbeobachtung in §2 wird vollständig bewiesen.
- [Lille-Sammlung](https://fmm.univ-lille.fr/algo_32.html): Smirnov, 3×4×4 mit 38 Produkten.

Keine vollständige Literaturwache; insbesondere keine Aussage, dass 38 der Rang ist oder alle Charakteristiken dieselbe Obergrenze haben.

## 2. Substitution und Ausschluss von Rang-eins-Faktoren bei Länge 30

Schreibe den Tensor in der Orientierung ⟨3,4,4⟩ als

$$AB=\sum_{t=1}^r \alpha_t(A)\beta_t(B) C_t.$$

A∈K^{3×4}, B∈K^{4×4}, C_t∈K^{3×4}. Sei u∈K³ nichtnull. Auf dem Raum der A=u v^T (v∈K⁴) spannen die α_t-Auswertungen den Dualraum von K⁴: Für v≠0 hat die Kontraktion B↦u v^T B Rang 4. Insbesondere sind stets mindestens vier Terme aktiv. Nach Entfernung einer beliebigen Menge S mit |S|≤3 spannen daher die übrigen Auswertungen weiterhin den Dualraum. Wähle vier Pivotterme außerhalb S, deren Einschränkungen eine Basis sind.

Für jeden A-Quotienten modulo u K^{1×4} gibt es eine eindeutige Hebung, auf der alle vier Pivotformen verschwinden: Man korrigiert eine beliebige lineare Hebung durch einen Vektor im vierdimensionalen gestrichenen Raum. Projektion der Ausgabe auf K³/Ku macht daraus eine Zerlegung von ⟨2,4,4⟩ mit höchstens r−4 Termen. Ist zusätzlich C_t∈u K^{1×4} für jedes t∈S, verschwinden diese |S| Terme getrennt von den vier Pivottermen. Also

$$26=R_K(\langle2,4,4\rangle)\le r-4-|S|.\tag{Sub}$$

Folgen:

- r≥30.
- Bei r=30 darf kein C_t Rang 1 haben; wähle sonst u als seine Bildgerade und S={t}.
- Bei r=31 (bzw. 32) liegen in einer gemeinsamen Bildgeraden höchstens 1 (bzw. 2) nichtnull Ausgabefaktoren. Sonst wähle S der Größe 2 (bzw. 3).

Durch zyklische Permutation und Transposition gilt die Rang-eins-Freiheit bei r=30 für **beide rechteckigen Faktoren** des Formats ⟨4,3,4⟩, denn jeder kann in die Rolle des 3×4-Ausgabefaktors gebracht werden. Die Gruppenbeschränkung bei r=31,32 gilt entsprechend für die Rang-eins-Faktoren, deren Richtung im dreidimensionalen Faktor gleich ist. Sie ist nicht für den 4×4-Slot behauptet.

## 3. Generische Normalform mit zwei Nullproduktschnitten

Ab jetzt arbeite mit ⟨4,3,4⟩. Angenommen, eine minimale Zerlegung der Länge r liegt über K vor; alle drei Faktoren jedes Terms sind nichtnull. F=K(z,w) mit algebraisch unabhängigen z,w, X=F⁴, Y=F⁴, Z=Y⊕Y. Setze

$$p=(1,z,w),\quad v_1=(-z,1,0)^T,\quad v_2=(-w,0,1)^T,\quad v_0=(1,0,0)^T.$$

Für die ursprünglichen K-linearen Faktoren α_t,β_t,O_t definiere

$$a(x)_t=\alpha_t(xp),\quad b_j(y)_t=\beta_t(v_j y^T),\quad b(y_1,y_2)=b_1(y_1)+b_2(y_2),\quad W(c)=\sum_t c_t O_t.$$

Alle Produkte von Vektoren in F^r sind koordinatenweise; Produkte von Räumen bezeichnen ihren linearen Spann. W ist surjektiv auf X⊗Y, weil alle Matrixeinheiten durch Multiplikation erzeugt werden. Die Brentsche Identität gibt W(a(x)b(y))=0 für y∈Z. Für die partiellen Ableitungen a'_i der Abbildungsmatrix von a (nicht der Argumente), i=1,2, gilt

$$W(a'_i(x)b_j(y))=\delta_{ij}x\otimes y,\qquad W(a(x)b_0(y))=x\otimes y.\tag{Br3}$$

Außerdem ist ∂_i b(y_1,y_2)=−b_0(y_i) als Ableitung der Abbildungsmatrix.

**Starke Normalisierung SN.** Für jedes nichtnull B∈F^{3×4}, sei S sein β-Träger. Wähle eine Zeile p' über F mit p'B≠0. Dann ist x↦(α_t(xp'))_{t∈S} injektiv, da andernfalls x(p'B)=0 für nichtnull x. Ein maximaler Minor der Zeilen α_t(·p') ist daher als homogenes Polynom in den drei inneren Koordinaten über K nicht identisch null. Dehomogenisierung bei (1,z,w) bleibt nichtnull. Deshalb gilt für alle x∈X, y∈Z:

$$a(x)b(y)=0\ \Longrightarrow\ x=0\text{ oder }y=0.\tag{SN}$$

Denn y↦v_1y_1^T+v_2y_2^T ist injektiv und der obige Trägerbeweis greift für jedes seiner nichtnull Elemente. Derselbe Beweis gilt nach weiterer Körpererweiterung. Insbesondere a und b sind injektiv. Jede Koordinatenform a_t ist nichtnull (sonst α_t=0). Jede Koordinatenform b_t ist ebenfalls nichtnull: verschwänden beide b_{j,t} identisch als Funktionen über F, dann erzwänge die Unabhängigkeit von z,w das Verschwinden aller drei ursprünglichen Koeffizientenzeilen von β_t.

Wähle x₀ mit u=a(x₀) überall nichtnull (F unendlich), ergänze zu einer Basis x₀,x₁,x₂,x₃. Setze

$$q_x=a(x)/u,\quad A=q_X,\quad \mathcal B=b(Z),\quad \widehat W=W\operatorname{diag}(u),\quad \mathcal K=\ker\widehat W,\quad P=A\mathcal B.$$

Hier 1∈A, dim A=4, dim B=8, B⊂P⊂K, dim K=r−16. Sei Q=K/B, F_i:Z→Q, y↦[q_{x_i}b(y)] (i=1,2,3). Wähle x₁ generisch maximalrangig, ρ=rk F₁=max rk F_x. Die folgenden Größen sind dimensionsweise über F zu verstehen:

$$l=\dim\sum_i\operatorname{im} F_i,\quad N=\ker F_1,\quad \delta=\dim(F_2(N)+F_3(N)),\quad D_R=\bigcap_i\ker F_i,\quad s=\dim D_R,\quad k=8-s.$$

Der Index R unterscheidet den Rückkehrkern vom späteren Dualraum. Insbesondere dim P=8+l≤r−16. Für die Sternabbildung

$$H(y_1,y_2,y_3)=(F_2y_1+F_3y_2,-F_1y_1+F_3y_3,-F_1y_2-F_2y_3)$$

sei h ihr Rang. Drei elementare Rangbedingungen:

1. ρ≥3: Wähle drei Koordinaten, auf die B surjektiv projiziert. Es gibt nichtnull x mit q_x auf allen drei gleich null. q_x B hat nach SN Dimension 8 und verschwindet dort. Daher dim(B+q_x B)≥11.
2. k≤ρ+2δ: Auf N hat die Abbildung (F₂,F₃) Kern D_R und Bild in einem Quadrat eines δ-dimensionalen Raums.
3. Setze I=im F₁ und t=rk(\bar F₃,−\bar F₂):Z→(Q/I)^2. Die Sternrestriktion H(Z,Z,0) hat Dimension 2ρ+δ; die Projektion des gesamten H-Bilds auf die letzten zwei Komponenten modulo I hat Rang t und vernichtet die Sternrestriktion. Weil l−ρ≤2t,

$$h\ge2\rho+\delta+t,\qquad 2h\ge3\rho+l+2\delta.\tag{S}$$

Alle Aussagen gelten auch in Charakteristik 2.

## 4. Rückkehrkern: s≤3

Dies ist die notwendige Erweiterung der N2M-Quadrikenbarriere auf Z=Y⊕Y. Für y∈D_R ist E_y:X→Z durch b(E_y x)=q_x b(y)=μ_y a(x), μ_y=b(y)/u, eindeutig. E_y ist nach SN injektiv für y≠0. Schreibe E_{y,i}=π_i E_y für die beiden Projektionen auf Y.

Differenziere für konstante Basisargumente x die Gleichung b(E_y x)=μ_y a(x) nach der i-ten inneren Variablen (z bzw. w). Multipliziere mit a(x') und wende W an. Aus Br3 und der Nullproduktidentität folgt

$$W((\partial_i\mu_y)a(x)a(x'))=-x'\otimes E_{y,i}x-x\otimes E_{y,i}x'.\tag{R3}$$

Der Term b((∂_i E_y)x) wird durch Multiplikation mit a(x') und W null. Die übrigen beiden gemischten Terme liefern die beiden rechten Summanden. Die Formel ist F-bilinear und gilt daher für alle x,x'.

**Quadrikeninjektivität.** Für y≠0 in D_R ist Sym²X→F^r, xx'↦μ_y a(x)a(x'), injektiv. Ist eine Quadrik Q₀ in ihrem Kern, verschwindet koordinatenweise μ_{y,t} Q₀(a_t). Auch (∂_i μ_{y,t}) Q₀(a_t) verschwindet: entweder Q₀(a_t)=0 oder μ_{y,t}=0 als rationales Funktionselement. Dies differenziert nicht die Quadrik. Schreibe die Koeffizienten von Q₀ als obere Dreiecksmatrix T. R3 liefert für beide i

$$(T+T^T)E_{y,i}^T=0.$$

Die horizontale Verkettung der E_{y,i}^T ist surjektiv, weil E_y injektiv ist. Also T+T^T=0. In Charakteristik ≠2 folgt Q₀=0. In Charakteristik 2 bleibt nur eine Summe von Quadraten der Basisvariablen. Sie ist additiv und skaliert quadratisch. Die aktiven Formen a_t mit μ_{y,t}≠0 spannen X* wegen der Injektivität von bE_y; folglich verschwindet die Quadrik auf ganz X*, also Q₀=0.

**Zweikernbarriere.** Für unabhängige y,y'∈D_R gilt dim(E_y(X)∩E_{y'}(X))≤1. Andernfalls liefern zwei unabhängige Schnittvektoren Relationen μ_y a(x_j)=μ_{y'} a(x'_j), j=1,2, mit je unabhängigen x_1,x_2 und x'_1,x'_2. Kreuzmultiplikation und Quadrikeninjektivität ergeben x_1 x'_2−x_2 x'_1=0 in Sym²X. Teilerfremdheit der unabhängigen linearen Polynome zwingt x'_j=λx_j mit einem λ≠0. SN erzwingt dann y=λy', Widerspruch. Daraus folgt dim(A b(span(y,y')))≥7.

Für s≥2 wähle s−2 unabhängige Koordinatenzeilen von b(D_R). Die Projektion auf sie ist surjektiv, und auf dem zweidimensionalen Projektionskern D' gilt dim A b(D')≥7. Diese Produkte liegen im Projektionskern von A b(D_R), und 1∈A sichert Surjektivität der Projektion auf A b(D_R). Deshalb dim A b(D_R)≥(s−2)+7=s+5. Da A b(D_R)⊂B und dim B=8,

$$s\ge2\ \Longrightarrow\ s\le3.$$

Auch bei s=0,1 gilt s≤3. Also

$$\boxed{k=8-s\ge5.}\tag{K5}$$

## 5. Der neue Dualspalt mit zwei unabhängigen Ausgabekopien

### 5.1 Wachstum des Produktkerns (Koszul)

P/B hat Dimension l. Die surjektive Abbildung (P/B)^3→AP/P, (z_i)↦Σ q_{x_i}\tilde z_i mod P, ist wohldefiniert; die Sternabbildung H liegt kraft Kommutativität in ihrem Kern. Folglich dim AP≤8+4l−h. Ferner ist die Abbildung A⊗(K/P)→AK/AP surjektiv. Damit

$$\dim A\mathcal K\le8+4l-h+4(r-16-8-l)=4r-88-h.\tag{AK3}$$

Definiere den Dualraum D_V=(A K)^⊥ unter der üblichen perfekten Paarung in F^r, d=dim D_V, und G=A D_V, g=dim G−d≥0. Es gilt

$$d\ge88-3r+h.\tag{Dmin}$$

### 5.2 Zwei Nullproduktschnitte statt eines

Sei M:(X⊗Y)⊕(X⊗Y)→P die surjektive Abbildung, die in Kopie j den Tensor x⊗y auf q_x b_j(y) schickt. Sei L=ker M. Schreibe c_i(x)=a'_i(x)/u. Dann

$$\widehat W(c_i(x)b_j(y))=\delta_{ij}x\otimes y,\quad \widehat W(q_x b_0(y))=x\otimes y.$$

Für (ζ₁,ζ₂)∈L, ζ_j=Σ_k x_{jk}⊗y_{jk}, und für v mit q_v überall invertierbar, sind alle Klammern

$$c_i(v)b_j(y_{jk})-\delta_{ij}q_v b_0(y_{jk})$$

in K. Multipliziere die Klammern mit q_{x_{jk}}/q_v und summiere über j,k. Der erste Summand verschwindet, weil M(ζ₁,ζ₂)=0. Es bleibt

$$-\sum_k q_{x_{ik}}b_0(y_{ik})\in (A\mathcal K)/q_v,$$

mit Ausgabe −ζ_i. Weil K⊂(AK)/q_v, ist daher für beide i das gesamte Urbild \widehat W^{-1}(π_i L) in (AK)/q_v enthalten. Dualisieren: q_v D_V annihiliert beide Urbilder. Die invertierbaren q_v spannen A, also gilt dies für G=A D_V.

Identifiziere K^⊥ über den injektiven Dual von \widehat W mit (X⊗Y)*. Für den zu G gehörigen Raum R_G gilt R_G⊂(π_i L)^⊥ für i=1,2. Somit liegen sowohl (R_G,0) als auch (0,R_G) in L^⊥=row M. Die beiden Kopien schneiden sich trivial. Es folgt die Schlüsselungleichung

$$\boxed{2(d+g)\le8+l.}\tag{DS3}$$

Anders als in der N2M-Dualspaltbilanz stehen hier zwei unabhängige Kopien desselben Dualraums im Produktbild. Dieser Faktor 2 ist entscheidend. Allgemein liefert dieselbe Rechnung bei innerer Dimension p≥2, einem generischen inneren Zeilenvektor (1,z₁,…,z_{p−1}) und p−1 Gegenrichtungen die Ungleichung (p−1)dim(A D_V)≤dim P; die Koszulrechnung muss für die jeweilige äußere Dimension angepasst werden. Kein Modell mit nur der ersten Brent-Familie rechtfertigt DS3.

## 6. Ausschluss von Länge 30

Zunächst liefern Dmin, DS3, dim P≤r−16 und h≥6 bereits 2(88−3r+6)≤r−16, also 204≤7r. Damit r≥30 unabhängig von Substitution.

Setze nun r=30. Dann dim K=14, l≤6, d≥h−2. Aus DS3 und S:

$$2h+2g\le12+l,\qquad3\rho+2\delta+2g\le12.$$

Mit ρ≥3, k≥5 und k≤ρ+2δ bleibt nur ρ=3, δ=1, k=5, s=3: ρ≥5 ist ausgeschlossen; ρ=4 erzwingt δ=0 und k≤4; ρ=3 erlaubt δ≤1, und δ=0 gibt k≤3. Also 11+2g≤12, mithin g=0. Ferner h≥7, daher d≥5. Wir haben einen nichtnull A-invarianten Dualraum D_V=G erzwungen.

### 6.1 Kein solcher invarianten Raum bei Rang-eins-Freiheit

Die Koordinaten t werden in Klassen C gleicher normierter linearer Form q_t auf X unterteilt. Weil F unendlich ist, gibt es ein q_x, das verschiedene Klassen durch verschiedene Werte trennt. Ein A-invarianter Raum zerfällt deshalb nach Klassen: Die Projektionen auf Klassen sind Lagrange-Polynome in dem Diagonaloperator q_x.

Bei r=30 sind alle linken ursprünglichen Koeffizientenmatrizen α_t (4×3) von Rang ≥2 (§2). In diesem Fall haben die vier Komponenten der affinlinearen Zeile a_t als Polynome in z,w keinen nichtkonstanten gemeinsamen Teiler: Zwei Komponenten sind linear unabhängig, und ein gemeinsamer nichtkonstanter Teiler müsste beide proportional machen. Sind a_t,a_{t'} projektiv proportional über F (gleiches q_t), so muss ihr Verhältnis daher eine Konstante in K* sein. Begründung: schreibe es als teilerfremden Bruch; dessen Nenner muss alle Komponenten von a_t teilen, sein Zähler alle von a_{t'}. Beide sind Einheiten. Das impliziert, dass c_i(x)=a'_i(x)/u auf jeder Klasse konstant ist, für alle x∈X und i. (Die ursprünglichen Faktoren, nicht die rationalen Argumente, werden abgeleitet.)

Sei nun f∈D_V auf einer Klasse getragen. Da D_V⊂K^⊥, schreibe f=\widehat W^* φ. Weil B⊂K und c_i(x) auf der Klasse konstant ist, gilt für jedes x,y und i

$$\phi(x\otimes y)=\langle f,c_i(x)b_i(y)\rangle=0.$$

Also φ=0, f=0. Die Klassenzerlegung des A-invarianten Raumes liefert D_V=0. Widerspruch zu d≥5. Damit ist Länge 30 ausgeschlossen. □

## 7. Nächster Angriff: notwendiger Restfilter bei Länge 31

**Hergeleitet.** Wir können einen Teil des Angriffs über Länge 30 hinaus fortsetzen. Die folgende Zusatzargumentation dient nicht als Eingang für den Satz 31.

### 7.1 Warum Rang-eins-Freiheit bei r=31 nicht automatisch folgt

Auch für r=31 gilt die Klassenzerlegung für jeden A-invarianten Raum. Die bewegten Klassen (ursprünglicher Rang ≥2) sind wie in §6 ausgeschlossen. Statische Klassen bestehen aus Faktoren mit Rang 1 und gemeinsamer normierter Richtung q_t in X*=F⁴, während §2 die Richtung im **dreidimensionalen** Raum beschränkt. Daher darf die Anzahl statischer Klassenmitglieder NICHT direkt aus §2 abgeleitet werden. Für r=31 muss stattdessen die folgende, schwächere, korrekte Beobachtung verwendet werden:

Für statische Klasse C gilt α_t(xp)=f_t(p)·p_C(x) mit f_t linear in den inneren drei Koordinaten. Sei L_C der Spann der f_t in (K³)*. Für jede feste f-Richtung gilt nach §2 höchstens ein Faktor; unterschiedliche f-Richtungen können jedoch dieselbe statische Klasse bilden. Damit ist die Rang-eins-Freiheit aus §6 für r=31 nicht mehr verfügbar. Daher sind g≥2 und die drei Profilpaare nur unter der Zusatzannahme aus §7.3 bewiesen.

### 7.2 Unbedingter Profilfilter für r=31

Die bewiesenen Ungleichungen aus §§3–5 geben bei r=31:

$$d\ge h-5,\qquad 2h+2g\le18+l,\qquad3\rho+2\delta+2g\le18,$$

$$3\le\rho\le\min(l,8-s),\quad l\le7,\quad 0\le s\le3,\quad 5\le k\le\rho+2\delta.$$

Ferner h≥2ρ+δ+ceil((l−ρ)/2). Diese Bedingungen sind gültig ohne Ausschluss statischer Klassen. Aus ihnen folgen noch nicht 32 über beliebigen Körpern. Insbesondere kann g=0 bei r=31 nicht durch das Argument aus §6 ausgeschlossen werden.

### 7.3 Bedingter Zusatzfilter: wenn K^⊥ keine stabilen Summanden enthält

Falls für einen Kandidaten der Länge 31 zusätzlich nachgewiesen wird, dass K^⊥ keinen nichtnull A-invarianten Raum enthält (beispielsweise wenn alle α_t Rang ≥2 haben), gilt g≥2 und (ρ,δ)∈{(3,1),(3,2),(4,1)}. Beweis:

Dmin und h≥6 geben d≥1, daher g≥1. Angenommen g=1, G=D_V⊕Fe. Für a∈A schreibe ad mod D_V=ℓ_a(d)e. Modulo G ergibt Kommutativität ℓ_b(d)[ae]=ℓ_a(d)[be]. G ist nicht A-invariant nach der Zusatzannahme (G⊂K^⊥ nach §5.2). Wähle a mit [ae]≠0; ℓ_a≠0, und alle ℓ_b sind proportional. B_*={b:ℓ_b=0} ist eine Hyperebene von A mit 1∈B_*. D_V und G sind unter B_* invariant, letzteres durch b(ad)=a(bd). Zerlege beide Räume nach Fasern gleicher B_*-Werte durch Lagrange-Interpolation. Genau eine Faser kann wachsen, da die Gesamtdifferenz eins ist; in anderen Fasern sind die gleichen Summanden A-invariant und daher null. G ist also auf die eine Ausnahmefaser getragen.

Die normierten Punktformen q_t in dieser Faser liegen in einem V⊂X* der Dimension höchstens zwei: dim B_*=3, die drei affinen Gleichungen (einschließlich q_t(x₀)=1) lassen höchstens eine affine Dimension. Für x∈V^⊥ gilt auf der Faser a_t(x)=0. Differentiere die Identität einschließlich der rationalen Argumentkoeffizienten: c_i(x)=-q_{∂_i x} dort. Für f=\widehat W^*φ∈G folgt φ(x⊗y)=⟨f,c_i(x)b_i(y)⟩=0, da q_{∂_i x}b_i(y)∈P⊂K. Somit liegen beide Kopien von R_G aus DS3 in der Menge der Zeilen, die (V^⊥⊗Y)⊕(V^⊥⊗Y) annihilieren. Auf einem festen nichtnull x∈V^⊥ hat M auf x⊗Z Rang 8 durch SN. Folglich dim P≥2(d+1)+8≥2h (mit d≥h−5), also 2h≤8+l. Dies widerspricht S und ρ≥3. Also g≥2. Daraus folgt 3ρ+2δ≤14. Zusammen mit k≥5 und k≤ρ+2δ bleiben die angegebenen drei Paare.

**Offene Brücke:** Kann man bei Länge 31 die statischen Klassen beschränken, indem man die Substitution in der kleinen Richtung und die Ausgabefunktionale der beiden Schnitte koppelt? Die Anzahl der Klassenmitglieder mit gemeinsamer großer Richtung darf nicht mit der Anzahl der Faktoren mit gemeinsamer kleiner Richtung verwechselt werden. Alternativ: direkte Behandlung von g=0,1 unter Zulassung statischer Klassen. Die bedingte Reduktion aus §7.3 isoliert diese Frage; sie ist kein vollständiger Ausschluss.

## 8. Prüfpflichten und Abbruch

1. Unabhängige Gegenlesung des Substitutionslemmas einschließlich Orientierung der beiden rechteckigen Slots.
2. Gegenlesung von R3 und Quadrikeninjektivität mit zwei partiellen Ableitungen, insbesondere Charakteristik 2.
3. Hauptprüfstelle: DS3, insbesondere der Übergang vom Bild der Relation zu den beiden ganzen Urbildern und die doppelte Kopie in row M; danach Gleichheitsfall r=30.
4. Kein Lean-Bau ausgeführt, keine Rohdaten einer numerischen Suche, keine Behauptung über Verifikation oder Vollständigkeit der Literatur.
5. Erst nach Gegenlesung Lean-Paket für 31. Für 32 zunächst §7.2/§7.3, keine allgemeine SAT-Suche ohne neue strukturelle Reduktion. Exakter Wert bleibt offen, auch für F₂. Kein Repo-Commit oder PR angelegt.
