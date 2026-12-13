Außerhalb der Stufen, ungeprüft, kein Status.

# m=12: Defektreduktion, diagonale Quadriken und starre Hilbert-Typen

**Übergabe an Claude — 13.12.2026.** Repo `Justus42/matmul-rank-n2m`, ausschließlich gelesen, fixierter `main`-Commit [`050952bb77309a7cadc6deeebc3a33e8a6fc241b`](https://github.com/Justus42/matmul-rank-n2m/tree/050952bb77309a7cadc6deeebc3a33e8a6fc241b) (Merge #1108). Die Stufe-16-Aussagen wurden zusätzlich auf dem Einreichungscommit `0599b77ac64d9c50a2ed6e82860221038c405ffc` gelesen. Keine Änderung des Repos, kein neuer Lean-Lauf, keine unabhängige Gegenlese dieser neuen Beweise. Die Quellenangaben unten sind relativ zum fixierten main, soweit nicht anders angegeben.

## 0. Ergebnis und Reichweite

Gesucht ist ein Beweis von `R_K(<3,2,12>)=60` oder ein Verfahren mit 59 Produkten. Bekannter Rahmen: 59 ≤ R ≤ 60 über jedem Körper. Kein vollständiger Ausschluss und kein 59er-Verfahren gefunden.

**Neu hergeleitet:**

1. Für ein hypothetisches 59er-Verfahren gilt im gemeinsamen bewegten Rahmen `e ≤ 1` für den Koszul-Defekt (nicht die Gewichtsdimension der Pappus-Konstruktionen).
2. In Charakteristik 2 gilt bei `d=0` und `dim H=3 oder 4`: Der quadratische Auswertungskern auf H hat Dimension höchstens 1. Der Fall n=3 ist bereits in Vorarbeiten behandelt; der Fall n=4 ist der hier hinzugekommene Büschelbeweis. Dadurch fällt ein vollständiges weiteres Defektprofil weg.
3. Das größte verbleibende Profil `(g,d,e,h*,v,n,s)=(2,1,0,0,3,6,3)` erzwingt `W=hP1`, `H=hP2` für ein h≠0; der alternative Hilbert-Typ `(dim HP1,dim HP2)=(9,12)` ist unmöglich. Ferner besitzen S und K'' die unten beschriebenen direkten Zerlegungen.
4. Im zusätzlichen d=0-Profil mit e=1 in Charakteristik 2 wird eine konkrete 13×13-Normalenmatrix invertierbar erzwungen; es gibt genau eine quadratische Relation sowie genau einen zusätzlichen kubischen Erzeuger modulo ihren linearen Vielfachen.

**Gerechnet:** Nach den angegebenen notwendigen Filtern bleiben 9 Hauptprofile in Charakteristik 2, 8 sonst. Die Hilfsdimensionen sind noch keine realisierbaren Algorithmen. Vollständiges reproduzierbares Enumerationsskript und Rohausgabe im Anhang. Der neue Büschelfilter reduziert 10 auf 9 in Charakteristik 2; die Starrheit des größten Profils reduziert dessen Hilbert-Typen von zwei auf einen. Konstruktionsseitig scheitert die bisherige gepaarte Netzfamilie bei m=12 bereits an der Farbparität; die im ersten Durchgang getesteten Löschungen und lokalen GF(3)-Umbauten ergaben keinen Treffer (Abschnitt 8 und Anhang).

**Offen:** Ausschluss sämtlicher Restprofile oder ein 59er-Zertifikat. Neuheit gegenüber dem gesamten umfangreichen Repo und der Literatur wurde nicht abschließend geprüft. Die neuen Prosabeweise müssen unabhängig kontrolliert werden.

## 1. Projektstand und Quellen

Stufe 16: laut gelesenem Protokoll Einreichung mit neun geprüften Aussagen; kein neuer eigener Lean-Build. Maßgebliche Aussage-Datei: [ChallengePappus.lean](https://github.com/Justus42/matmul-rank-n2m/blob/0599b77ac64d9c50a2ed6e82860221038c405ffc/lean/MatMulRank/ChallengePappus.lean). Insbesondere exakte Ränge 64,69,74 für m=13,14,15 bei mindestens drei Körperelementen; 79 für m=16 über jedem Körper. Untere asymptotische Steigung 165/34 universell, 1626/335 bei Charakteristik ≠2; obere Steigungen 54/11 (mindestens drei Körperelemente), 79/16 (allgemein). Damit liegt m=12 direkt unterhalb der bereits erreichten ersten exakten Pappus-Rangverbesserungen für m≥13. Die bekannten Beispiele sind auch positive Kontrollen für allgemeine Defektlemmata. Keine hypothetische allgemeine Steigung 5 als Beweismittel verwenden.

Relevante gelesene Eingänge:

- `lean/YangBounds/SlopeDimensions.lean`, `SlopeErrorSpace.lean`: exakte DIM-Abrechnung, Defektdefinitionen.
- `lean/YangBounds/SlopeFiberK52.lean`, `SlopeHasse.lean`, `FamBrent.lean`: d=0, Rückkehr, Träger, FE und bewegter Rahmen.
- `lean/YangBounds/S8KppDimBound.lean`, `SlopeFifteen.lean`, `SlopeGrowthTwo.lean`, `SlopeQuadratic.lean`: Koszul-Dimension, Wachstumslemmata, quadratische Auswertung.
- `erkundung/steigung-150-31/lean/paket-558-115/Slope558.lean`, `paket-165-34/Slope165.lean`, `paket-626-129/Slope626.lean` (jeweils unter demselben `.../lean/`): gewichtete Ungleichungen, pure_slack; `SlopeBrentImage`, `SlopePureLift` in den zugehörigen Lean-Paketen.
- `erkundung/char2-allgemein/chatgpt-restprofile-9-11.md`, §§0–3: frühere Restprofile, n=3-Diagonalkern und Normalenrechnung. Alte p=0-Aussagen nicht ungeprüft mit d=0 identifizieren.
- `erkundung/steigung-fuenf/pappus/claude/fable-kernsatz.md` und `chatgpt-g2-unter-14.md`: konstruktive Kernsätze und bisherige Suchgrenzen.

Lesetiefe: gezielte Prüfung der genannten Definitionen, Aussagen und relevanten Beweisschritte; keine erneute Vollprüfung aller Repo-Beweise.

## 2. Gemeinsamer Rahmen und numerische Reduktion

Sei ein tatsächliches Verfahren der Länge r=59 gegeben. Kein Nullsummand kann entfernt werden (bekannte Untergrenze 59 gilt auch nach Körpererweiterung). Wähle über geeigneter Körpererweiterung mittels `Fam.frame_gen`, `exists_moving_frame`, `moving_fiberProp` einen gemeinsamen skalierten bewegten Rahmen mit FE, `Moves`, `Scaled`, `FiberProp`. Defekte immer in diesem Rahmen bestimmen; keine Invarianz unter nachträglichem Rahmenwechsel unterstellen.

Notation: V=F^59, koordinatenweise Produkte, a=(1,a1,a2), b=(b0,b1,b2), c_i=b_i−a_i b0. J=im Q, π(Qξ)=pξ, K'=ker Γ, S=JP1, C=K''=K'P1. P_j ist der Raum homogener Polynome vom Grad j in X0,X1,X2, ausgewertet bei a0=1; AP_j bezeichnet den von den Produkten erzeugten Raum. H={h∈J:a1 h,a2 h∈J}, W={w∈H:a1 w,a2 w∈H}, I={i∈W:a1 i,a2 i∈W}. Ω sind die linken Rang-zwei-Stellen, Y die übrigen.

J30 = ker(a:J³→S), Θ(j)=Σ b_i j_i, Z=im Θ; Θ ist auf J30 injektiv, Z⊂F^Ω und Z∩K'=0. Defekte:

```
x=5r−24m=7, dim J=12, dim K'=23,
g=23−dim S, ρ=dim J30=13+g,
d=dim C−23−ρ, e=3·23−3·12+n−dim C,
n=dim H, s=dim W, v=n−s, h*=ρ−3n+s.
```

DIM1/DIM2 ergeben exakt

`v+g+2d+2e+h*=7`, `n=3+g+d+e`, `s=n−v`, `dim S=23−g`, `dim C=36+g+d`.

Alle Defekte nichtnegativ. In der Enumeration sind g,d,e,h*,v ganzzahlig. Aus den Wachstumslemmata folgen s>0 ⇒ v≥2, s≥2 ⇒ v≥3. Weitere Filter stehen im Skript und werden nachfolgend begründet.

### 2.1 Gewichtete Steigungszertifikate im selben Rahmen

Setze ψ(h)=(πh+b0h)|Ω, B=dim ψ(H), E=ker ψ, N=n−B. T=dim EE mit EE=span(u_i(E)); a*=Rang des geordneten ersten Fehlerpaares auf E, T≤a*≤min(2T,N), T≤d (`finrank_EE_le_d`, verwendet in `SlopeFifteen`). qY=Rang des vollen ersten Fehlers auf Y; pY=Dimension des reinen tatsächlich realisierten ersten Fehlers auf Y, pY≤qY. y=g+2d.

- `Slope558.slope_1626_moving` (Charakteristik ≠2):
  `15g+7v+128e+49h*+10a*+16T ≤ 335r−1626m = 253`.
- `Slope165.slope_165_moving`, Zwischenbilanz hb (Charakteristik 2):
  `30g+15v+260e+100h*+15a*+30T+35pY ≤ 680r−3300m = 520`.
- `Slope626.pure_slack` (Charakteristik 2):
  `5g+2v+44e+17h*+2a*+5T+qY+5pY ≤ 115r−558m = 89`.

Charakteristik ≠2: e≥2 kostet ≥256>253. Charakteristik 2: e≥3 ausgeschlossen; e=2 verbraucht alle 520 Einheiten, daher g=v=h*=0, sodass DIM1 `7=2d+4` verlangt. Unmöglich. Also e≤1 in allen Charakteristiken.

Zusätzliche Zeilen aus den genannten Paketen (B,T,a*,qY,pY wie oben):

```
B+T+qY ≤ 2y
2s+2pY+B+a*+2T ≤ 6y
char 2: 4s ≤ 5B+5v+qY+pY+3T+a*
char ≠2: 6(n−B) ≤ L+qY+3T, L=dim HP2.
```

Die ersten beiden Zeilen sind charakteristikfrei (`SlopeBrentImage`, `SlopePureLift`), die dritte `quadratic_row_pure`, die vierte quadratisches Budget. Insbesondere s≤3y und qY≤y aus dem Rangbudget des vollen ersten Fehlers. Bei d=0 verschwinden B,T,a*,qY,pY (§3). Für k=dim HP1 gilt n+3≤k≤min(12,3n) bei n≥2. `SlopeFifteen.finrank_HP1_le` liefert k≤3v+dim I; s<3 erzwingt I=0 (sonst enthält W drei unabhängige Produkte eines i≠0). 

Für L gilt

`max(k,3k−ρ) ≤ L ≤ min(23−g,n+5v,3k−ρ+h*)`.

Begründung des Koszul-Intervalls: Die Summenabbildung (HP1)^3→HP2 hat Kern in J30, der Δ(H³) enthält; hier Δ(f,g,k)=(a1 f+a2 g,−f+a2 k,−g−a1 k), mit Kern auf H³ isomorph zu W, also Rang 3n−s=ρ−h*. Damit liegt 3k−L zwischen ρ−h* und ρ. HP2⊂S; HP2 wird auch von W und höchstens fünf zusätzlichen Produkten je Dimension H/W neben H erzeugt (a_i W⊂H); daher L≤n+5v. Der hier verwendete Buchstabe k ist eine Dimension, nicht der Grundkörper.

## 3. d=0: vollständige Rückkehr und direkte erste Auswertung

`zero_d_brentU`, `zero_d_brentQ`, `zero_d_s_eq_zero` (SlopeFiberK52, SlopeHasse) im oben gewählten Rahmen: d=0 ⇒ erste und zweite volle Brent-Fehler verschwinden, s=0. Daraus auch ψ|H=0 und u_i=0. Die allgemeine lift-Identität auf H ergibt ψ_J(a_i h)=−c_i h, wobei ψ_J(j)=(πj+b0j)|Ω. Für eine Relation h0+a1 h1+a2 h2=0 in H³ folgt durch Anwendung von ψ_J:

`c1 h1+c2 h2=0`.

Dies ist Θ(h0,h1,h2)=0, daher alle drei h_i=0. Somit HP1 direkte Summe der drei H-Kopien und 3n≤12. Dies ist ein direkter Beweis für d=0, auch wenn g>0; nicht lediglich die alte E0-Aussage für p=0.

Bei Charakteristik ≠2 ergibt `zero_d_quadratic_bound` 6n≤23−g. Mit DIM bleiben bei d=0 vor dem neuen Büschelbeweis:

| (g,d,e,h*,v,n,s) | Charakteristik |
|---|---|
| (0,0,0,4,3,3,0) | alle |
| (0,0,1,1,4,4,0) | nur 2 |
| (1,0,0,2,4,4,0) | nur 2 |

## 4. Neuer Diagonalkern-Satz für n=4

**Behauptung.** Im gemeinsamen bewegten Rahmen bei d=0, Charakteristik 2, n=3 oder 4 hat der Kern der quadratischen Auswertung H⊗P2→V Dimension höchstens 1. Der n=3-Schritt reproduziert eine ältere Herleitung; n=4 ist der neue Teil.

### 4.1 Vorbereitung: Diagonalität und Normaleninjektivität

Schreibe ν=a×b, also ν≠0 auf Ω und ν=0 auf Y. Die Abbildung

`H³ → F^Ω, (f0,f1,f2) ↦ Σ_i ν_i f_i`

ist injektiv. Tatsächlich ist sie bis auf Permutation und Vorzeichen Θ∘Δ; Δ(H³)⊂J30, ker(Δ|H³)≅W=0, Θ injektiv. (Vorzeichen sind hier ohnehin unerheblich.)

Aus der Rückkehr gilt auf Ω für h∈H und i=0,1,2: π(a_i h)=−b_i h. Sei eine quadratische Relation durch eine obere Dreiecksmatrix T mit sechs H-Einträgen gegeben, a^T T a=0. Dann j=T a∈J30. Die erste volle Brent-Fehleridentität liefert auf Ω

`0 = Σ a_i π(j_i)−Θ(j) = −b^T(T+T^T)a`.

G=(T+T^T)a∈J30 (alle Komponenten liegen in J, und a^T G=2a^T T a=0). Daher Θ(G)=0 auf Ω und wegen Träger auf Ω auch überall; G=0. In Charakteristik 2 ergeben die zweite und dritte Zeile x01=a2 x12, x02=a1 x12. Folglich x12∈W=0 und sämtliche Nebendiagonaleinträge sind null. Jede quadratische Relation ist also diagonal:

`Σ_i a_i² h_i=0`.

Auf j=(a_i h_i)∈J30 angewandt ergibt die zweite volle Fehleridentität `Σ_i b_i² h_i=0` auf Ω. Da die quadrierten a- und b-Zeilen dort unabhängig sind, gilt punktweise

`(h0,h1,h2)(ω)=λ_ω ν(ω)^[2]`,

mit komponentenweiser Quadrierung.

Für die folgende lineare Algebra erweitern wir **nach** Festlegung aller Räume und Identitäten den Körper zum algebraischen Abschluss. Ränge und Dimensionen von Kernen bleiben bei Skalarerweiterung gleich. Keine Erweiterung des bewegten Derivationsrahmens und keine Ableitung im algebraischen Abschluss erforderlich.

Jedes von null verschiedene diagonale Tripel hat drei linear unabhängige Komponenten in H: Wäre Σℓ_i h_i=0 mit ℓ≠0, so wähle Quadratwurzeln μ_i von ℓ_i. Für jede ω mit λ_ω≠0 gilt Σ μ_i ν_i(ω)=0. Wähle eine nichtverschwindende Komponente h_j. Dann ist Σ ν_i μ_i h_j=0 auf ganz Ω, auch dort, wo λ=0. Die Normaleninjektivität erzwingt μ_i h_j=0 für alle i, Widerspruch. Das Argument gilt auch für alle Linearkombinationen der Tripel über dem algebraischen Abschluss.

### 4.2 Matrixbüschel

Bei n=3 würden zwei unabhängige Tripel ein 3×3-Büschel aus lauter invertierbaren Matrizen außerhalb (0,0) ergeben. Das homogene kubische Determinantenpolynom hat über dem algebraischen Abschluss eine projektive Nullstelle. Widerspruch.

Bei n=4 nehme zwei unabhängige Tripel an und schreibe sie in einer festen Basis w1,...,w4 von H als 3×4-Koeffizientenmatrizen M,N. Dann hat sM+tN für jeden projektiven Parameter [s:t] Rang 3. Der gemeinsame Kern von M,N ist null: andernfalls faktorisiere beide über den Quotienten nach einer gemeinsamen Kernlinie; dort wäre wieder ein 3×3-Büschel konstanten Vollrangs.

Sei C(s,t) der Spaltenvektor der vier alternierenden maximalen Minoren von sM+tN. Seine Komponenten sind homogene kubische Polynome; C ist an jedem projektiven Parameter ungleich null und erzeugt den Kern des Büschels. Aus `(sM+tN)C=0` als Polynomidentität und der Teilerfremdheit von s,t folgt

`MC=t P`, `NC=−s P`,

wobei P ein dreikomponentiger Vektor homogener quadratischer Polynome ist. P hat keine gemeinsame projektive Nullstelle seiner drei Komponenten, sonst wäre C an dieser Stelle im gemeinsamen Kern M,N.

Fixiere ω∈Ω und x=(w1(ω),...,w4(ω))^T. Ist x=0, so ist die betreffende Zeile aller Normalenprodukte null. Sonst sind Mx und Nx beide Vielfache von ν(ω)^[2]. Sie sind wegen des trivialen gemeinsamen Kerns nicht beide null. Es gibt also [s:t] mit `(sM+tN)x=0`; folglich x=α C(s,t), α≠0. Gleichzeitig ist P(s,t) ein von null verschiedenes Vielfaches von ν(ω)^[2].

Wähle S0,T0 mit S0²=s, T0²=t. Ziehe die Quadratwurzeln der Koeffizienten der quadratischen Polynome P_i und erhalte homogene quadratische Polynome Ptilde_i mit `Ptilde_i(S0,T0)²=P_i(s,t)`. Somit ν(ω)=β Ptilde(S0,T0) für ein β≠0. Alle zwölf Produkte ν_i(ω)w_j(ω) sind daher, bis auf denselben Zeilenskalierungsfaktor αβ, Auswertungen der Polynome

`Ptilde_i(S0,T0) C_j(S0²,T0²)`.

Diese sind homogen vom Grad 8 in zwei Variablen. Der Raum solcher Polynome hat Dimension 9. Also hat die Ω-Auswertungsmatrix der zwölf Normalenprodukte Rang höchstens 9, selbst mit den beliebigen gemeinsamen Zeilenskalierungen und Nullzeilen. Nach §4.1 muss sie Rang 12 haben. Widerspruch. Damit ist der diagonale und somit der volle quadratische Kern höchstens eindimensional. □

### 4.3 Anwendung

Für `(1,0,0,2,4,4,0)` gilt L≤dim S=22, aber H⊗P2 hat Dimension 24; Kern mindestens 2. Der neue Satz schließt diesen ganzen Typ aus. Die anderen d=0-Typen bleiben. Für A (n=3) gilt L=18 in Charakteristik ≠2 und L∈{17,18} in Charakteristik 2. Für B (n=4,e=1, Charakteristik 2) gilt L=23 und der einzige Quadrikkern ist diagonal.

## 5. Zusätzliche Normalform für B (d=0, e=1)

Hier gilt `(g,d,e,h*,v,n,s)=(0,0,1,1,4,4,0)`. Aus §3 folgt J=HP1 (Dimension 12), S=HP2 (Dimension 23), C=HP3 (Dimension 36). Der Quadrikkern hat genau eine Dimension, erzeugt von einem diagonalen Tripel (h0,h1,h2); dessen Komponenten sind unabhängig nach §4.1. Ergänze um h3 zur Basis von H.

Die d=0-FE-Sätze (`zero_d_omega_le_Kpp`, `usp_le_g`) ergeben F^Ω⊂C und U=K'∩F^Ω=0. Da C=K'⊕Z und Z⊂F^Ω, gilt F^Ω=Z; |Ω|=ρ=13, |Y|=46.

Setze jdiag=(h0,a1h1,a2h2). Dieses j liegt nicht in Δ(H³). Angenommen jdiag=Δ(f,g,k). Anwendung von ψ_J auf die erste Komponente liefert c1f+c2g=0, also f=g=0. Anwendung auf die zweite Komponente liefert c1h1=c2k; also h1=k=0. Aus der dritten Komponente folgen h2=0 und schließlich h0=0. Widerspruch. Da Θ injektiv und Δ(H³) zwölfdimensional, sind Θ(jdiag) und die zwölf Normalenprodukte ν_i h_j zusammen unabhängig.

Auf Ω gilt h_i=λν_i² für i=0,1,2; in Charakteristik 2 gilt durch Ausmultiplizieren

`Σ_i a_i b_i ν_i²=ν0 ν1 ν2`.

Folglich Θ(jdiag)=λν0ν1ν2. Die folgende **13×13-Matrix muss invertierbar sein** (Zeilen ω∈Ω): zehn Spalten λν^α für alle Monome |α|=3, und drei Spalten h3ν_i, i=0,1,2. Insbesondere haben die zehn kubischen Spalten Rang zehn; mindestens zehn verschiedene projektive Normalenrichtungen mit λ≠0 sind erforderlich. Je Normalenlinie sind höchstens zwei Ω-Zeilen möglich (jeweils Linearkombination zweier fester Zeilenrichtungen); unter λ=0 höchstens eine je Richtung.

Weiter: dim ker(H⊗P3→HP3)=40−36=4. Drei unabhängige kubische Relationen sind die X_i-Vielfachen der einzigen diagonalen Quadrik, somit genau ein zusätzlicher kubischer Erzeuger modulo diesen Vielfachen. Das ist eine explizite Anschlussaufgabe für e=1, kein Widerspruch an sich. Die Normalenmatrix muss aus einem tatsächlichen Brent-Verfahren stammen; ihre isolierte Realisierbarkeit genügt nicht.

## 6. Exakter Homologie-Defekt und Starrheit des Profils J

### 6.1 Allgemeines Homologielemma (hergeleitet)

Seien A⊂B⊂V, AP1⊂B, A_in={h∈A:a1h,a2h∈A}. Betrachte σ:B³→BP1 und κ:A³→B³, κ=Δ wie oben. σ κ=0, ker κ≅A_in (die dritte Komponente bestimmt die beiden anderen). Daher

`e(A,B)=3dim B−dim BP1−3dim A+dim A_in = dim(ker σ / im κ) ≥0`.

Insbesondere e(J,K') ist exakt der verwendete Koszul-Defekt e, nicht bloß eine Schranke.

Für B=AP1 identifiziert sich der Quotient mit dem Raum neuer quadratischer Relationen. Schreibe R_j(A)=ker(A⊗P_j^formal→AP_j), wobei P_j^formal homogene Polynome in drei **formalen** Variablen sind. Dann

`dim(R_2(A)/(P1^formal R_1(A))) = e(A,AP1)`.

Beweis: Hebe eine formale quadratische Relation in (A⊗P1^formal)^3 an, evaluiere jede Komponente in B und erhalte eine σ-Syzygie. Die Wahl der Zerlegung unterscheidet sich um formale schiefsymmetrische Koszulrelationen, also nach Auswertung um im κ. Der so definierte Quotientenpfeil ist surjektiv, weil jedes Element von B einen linearen Urbildvektor hat. Ist der Pfeil null, so ziehe eine formale Koszulzerlegung ab, die das gegebene Bild κ(A³) realisiert. Danach liegen alle drei Komponenten in R1(A); die ursprüngliche quadratische Relation ist deshalb eine Summe von X_i-Vielfachen aus R1(A). Umgekehrt gehen diese offensichtlich auf null. Dies funktioniert auch in Charakteristik 2 (Vorzeichen entsprechend). Damit die Isomorphie.

Für A=J, B=S sei e_S=e(J,S). Die Dimensionsrechnung gibt

`e=e_S+3g−(dim C−dim JP2)`, `0≤dim C−dim JP2≤3g`.

Also e_S≤e. Somit gibt es bei e=0 keine neuen quadratischen Relationserzeuger von J; bei e=1 höchstens einen. Zugleich muss ein Komplement zu S in K' nach Multiplikation mit P1 mindestens 3g−e Dimensionen hinzufügen.

**Prolongation:** Ist B=AP1 und R2(B)=P1^formal R1(B), dann R3(A)=P1^formal R2(A). Hebe eine kubische Relation durch (A⊗P1^formal)⊗P2^formal an. Evaluiere den ersten Faktor in B: Es entsteht eine quadratische Relation auf B. Schreibe sie als lineare Vielfache von R1(B); hebe jede dieser linearen Relationen zu einer quadratischen Relation auf A an. Subtraktion dieser gehobenen Beiträge lässt einen Vektor im Kern der ersten Auswertung, also in R1(A)⊗P2^formal. Nach formaler Multiplikation liegt auch dieser in P1^formal R2(A). Die Gegeninklusion ist unmittelbar. Falls zusätzlich R2(A)=P1^formal R1(A), folgt R3(A)=P2^formal R1(A).

### 6.2 Ausschluss des Hilbert-Typs I=0

Profil J (Bezeichnung in der Tabelle, nicht der Raum J): `(g,d,e,h*,v,n,s)=(2,1,0,0,3,6,3)`. Also ρ=15, dim S=21, dim C=39, H sechsdimensional, W dreidimensional.

W P1⊂H und das Wachstumslemma liefert dim WP1≥dim W+3=6, somit WP1=H. Angenommen I=0. Nach `finrank_HP1_le` ist k≤3v=9, nach Wachstum k≥n+3=9. Da h*=0, ist der Koszul-Intervallfilter aus §2 exakt: L=3k−ρ=12. Damit

`e(W,H)=3·6−9−3·3+0=0`,
`e(H,HP1)=3·9−12−3·6+3=0`.

§6.1 ergibt R2(W)=P1^formal R1(W) und R3(W)=P2^formal R1(W).

Wähle eine Basis von W. Die drei unabhängigen linearen Relationen (Dimension 3·3−6=3) bilden die Spalten einer 3×3-Matrix F(X) aus linearen Formen. Jede Auswertungszeile der W-Basis vernichtet F(a). Ist det F ein nichtverschwindendes formales homogenes kubisches Polynom, so vernichtet es nach Multiplikation mit der Adjunkten jede Basisfunktion von W. Das widerspricht `degree_three_independent` für einen Nichtnullvektor in W. Also det F=0 formal.

Eine singuläre 3×3-Matrix linearer Polynome besitzt einen nichtverschwindenden homogenen polynomialen Kernvektor vom Grad höchstens zwei: bei generischem Rang 2 das Kreuzprodukt zweier über dem Funktionenkörper unabhängiger Zeilen; bei Rang 1 eine zweikomponentige Relation zu einer Nichtnullzeile; bei Rang 0 einen konstanten Vektor. Multipliziere bei Bedarf mit einem Monom, um Grad genau 2 zu erhalten. Damit ist die Abbildung der 18-dimensionalen Quelle (P2^formal)^3 in P2^formal R1(W) nicht injektiv, also dim P2^formal R1(W)≤17. Andererseits dim R3(W)=3·10−dim WP3=30−L=18. Widerspruch. □

### 6.3 Erzwungene direkte Struktur

Also I≠0. Wähle h∈I\{0}. Wegen der Unabhängigkeit der ersten und zweiten Produkte und der genauen Dimensionen gilt W=hP1, H=hP2. Weiter k=10,L=15 nach kubischer bzw. quartischer Unabhängigkeit (`SlopeFifteen.degree_three_independent`, `degree_four_independent`). Tatsächlich I=Fh: jedes h'∈I hat die Form hℓ(a) mit linearer Form ℓ. Aus a1 h'∈W folgt eine formale Relation X1 ℓ=X0 ℓ' nach quadratischer Unabhängigkeit von h; also X0|ℓ, somit h' ein skalares Vielfaches von h.

Wähle G als Komplement von HP1=hP3 in J, dim G=2; G' Komplement von S in K', dim G'=2. Nun

```
J = hP3 ⊕ G                         (10+2=12)
S = hP4 ⊕ GP1                       (15+6=21)
C = hP5 ⊕ GP2 ⊕ G'P1                (21+12+6=39)
```

Die zweite und dritte Gleichheit sind echte Dimensionssättigungen: Die dargestellten Summen erzeugen den jeweiligen Raum; die Summe ihrer maximal möglichen Dimensionen ist genau die bekannte Dimension. Daher sind alle Summanden direkt und haben ihre maximal mögliche Dimension. Insbesondere sind auch die 21 Produkte bis Grad fünf von h unabhängig (hier durch Sättigung, kein vorausgesetztes allgemeines Wachstumslemma fünften Grades). Ebenso sind die sechs Produkte von G mit P1 und die zwölf Produkte mit P2 unabhängig in der entsprechenden formalen Quelle; die sechs Produkte von G' mit P1 unabhängig.

Weitere allgemeine Konsequenz bei h*=0: Für jedes Komplement G von HP1 in J gilt S=HP2⊕GP1 und die GP1-Auswertung ist injektiv auf G⊗P1, da die gesamte lineare Syzygie J30=Δ(H³) bereits in (HP1)^3 liegt. Bei e=0 liegen außerdem sämtliche quadratischen Relationen von J in P1 R1(J), also auf dem HP1-Anteil; folglich ist G⊗P2 injektiv modulo HP3. Bei e=1 ist der Kern dieser letzten Quotientenabbildung höchstens eindimensional (Projektion von R2(J) auf den G-Anteil).

## 7. Restliste (notwendige, nicht hinreichende Bedingungen)

| ID | g | d | e | h* | v | n | s | Charakteristik | k,L nach Zusatzfiltern |
|---|---:|---:|---:|---:|---:|---:|---:|---|---|
| A | 0 | 0 | 0 | 4 | 3 | 3 | 0 | alle | (9,18), bei char 2 zusätzlich (9,17) |
| B | 0 | 0 | 1 | 1 | 4 | 4 | 0 | nur 2 | (12,23) |
| C | 0 | 1 | 0 | 1 | 4 | 4 | 0 | alle | siehe Rohausgabe |
| D | 0 | 1 | 0 | 2 | 3 | 4 | 1 | alle | siehe Rohausgabe |
| E | 0 | 1 | 1 | 0 | 3 | 5 | 2 | alle | (8,11),(9,14) |
| F | 0 | 2 | 0 | 0 | 3 | 5 | 2 | alle | (8,11),(9,14) |
| G | 1 | 1 | 0 | 0 | 4 | 5 | 1 | alle | siehe Rohausgabe |
| H | 1 | 1 | 0 | 1 | 3 | 5 | 2 | alle | siehe Rohausgabe |
| J | 2 | 1 | 0 | 0 | 3 | 6 | 3 | alle | (10,15), I=Fh |

Der ausgeschlossene weitere Typ ist (1,0,0,2,4,4,0) in Charakteristik 2. Der größte Typ J bleibt, aber der Typ (9,12) ist eliminiert. Die Hilfszahloptionen bei J fallen von 474 auf 237 (char 2) bzw. 171 auf 96 (sonst). Diese Anzahlen sind reine Tupelzahlen, keine Isomorphieklassen, keine Wahrscheinlichkeiten und keine Verfahren.

## 8. Konstruktionsseite aus dem ersten Durchgang

### 8.1 Netzfamilie und Löschen eines Terms

Fables Kernsatz F: m=(11n_T+13n_S)/2 und r=27n_T+32n_S. Für m=12 erzwingt dies n_T=n_S=1. Die Umleitungsanzahlen in den drei Farben sind bis auf Permutation (2,1,1): ein Dreiecksatom je einmal pro Farbe, ein Punktatom einmal in einer Farbe. Die erforderliche Paarung gleichfarbiger Umleitungen scheitert. Nur diese Netzfamilie ausgeschlossen.

Für den Kernsatz B mit ℓ=13 ist das Ziel rk R=14 und x=42−D−rk Ψ=0. Hier heißt die Gewichtsdimension e_w, nicht Koszul-e. Ein bekannter 64er-Elternkern mit ℓ=14, e_w=2, D=17, rk R=15, rk Ψ=28 könnte durch Löschung eines Terms erfolgreich auf ℓ=13 übergehen, falls D' auf 16 sinkt und e_w=2 bleibt: Die verbleibenden 26 Ψ-Spalten sind unabhängig, 26+16≤3 rk R' und rk R'≤16−2 erzwingen rk R'=14 und x'=0.

Geprüft an fünf Primkörper-Zertifikaten im Ordner `erkundung/steigung-fuenf/pappus/`:

- `3x2x13-r64-gf3-new.json`, `3x2x13-r64-gf5-new.json`;
- `3x2x13-r64-gf7-g2-small.json`, `3x2x13-r64-gf11-g2-small.json`, `3x2x13-r64-gf13-g2-small.json`.

Alle 70 Einzelterm-Löschungen behalten D=17 und e_w=2; der hinreichende Löschtest gelingt nirgends. Auch der direkte rechte eindimensionale Quotient (ohne nachträgliches Zusammenlegen) lässt bei diesen fünf Zertifikaten höchstens zwei Terme verschwinden: keine Ausgabematrix Rang eins; je projektiver rechter Rang-eins-Linie höchstens zwei passende Faktoren. Für einen Sprung 64→59 müssten fünf Terme entfallen. Kein allgemeiner Ausschluss eines Quotienten plus Umformungen. Die fünf Löschprüfungen sind hier als Befund dokumentiert; der Reproduktionsanhang unten umfasst die gezielte GF(3)-Kernsuche, nicht eine separate Neuberechnung sämtlicher fünf Zertifikate.

### 8.2 Gezielte GF(3)-Suche (vollständig nur im beschriebenen Suchraum)

Aus `3x2x13-r64-gf3-new.json` wurden die 14 Rang-zwei-Terme und der gemeinsame zweidimensionale Gewichtsraum per RREF rekonstruiert. Die 14 Zeilen des Startkerns stehen direkt in `test.py`. Sternmarken: geometrisch gröbste Sterne. Normalen und Gewichte projektiv normiert (zulässige Spaltenskalierung). 312 geordnete projektive nichtentartete Rahmentypen über GF(3) mal vier Gewichtslinien ergeben 1248 mögliche Termtypen.

Erster Lauf: Zwei beliebige der 14 Terme löschen und einen der 1248 Typen einsetzen: 113568 Varianten, 11578 verschiedene ranggeprüfte Multimengen nach Filter. 50 haben D=16,rkR=14,rkΨ=24 (Soll 26). Kein x=0. Alle 50 wurden zusätzlich mittels separater skalarer Elimination bestätigt.

Zweiter Lauf: Von diesen 50 Kandidaten je einen Term entfernen und wieder beliebig ersetzen. 552 verschiedene feste 12-Term-Multimengen, 688896 Varianten, 609444 verschiedene Kandidaten nach D-Filter, 480 mit rkR=14 und erneut (D,rkΨ)=(16,24). Kein Treffer. **Keine vollständige Suche über alle zweifachen Umbauten**, nur aus den 50 ausgewählten ersten Nahkandidaten. Keine höhere Gewichtsdimension, keine verfeinerten Sternmarken, keine weiteren Körper in diesem lokalen Lauf, keine beliebigen bilinearen Verfahren. Reproduktion mit Python3/NumPy, Dateien vollständig im Anhang; `close.json` wird im ersten Lauf erzeugt. Die frühere Repo-Suche `chatgpt-g2-unter-14.md` (24937 geprüfte Kandidaten über GF7,11,13, bester x=1) ist ein gesonderter Befund.

## 9. Empfohlener nächster Beweisangriff

Priorität 1: unabhängige Gegenlese des neuen 3×4-Büschelbeweises (§4) und der Homologie-/Prolongationsidentität (§6). Speziell prüfen: Normierung der beiden vollen Fehler, Träger der Θ-Bilder, Skalarerweiterung erst nach Fixierung der Identitäten, homogene Minoren samt Grad-8-Frobenius-Entwurzelung; in §6 formale Polynomrelationen nicht mit bereits ausgewerteten Produkten vermischen. Erst dann ggf. eigener Lean-Bauauftrag.

Priorität 2: B und E sind die einzigen e=1-Profile. B: 13 Ω-Zeilen, genau eine diagonale Quadrik, vollrangige 13×13-Normalenmatrix, genau ein weiterer kubischer Erzeuger; benutze die ursprünglichen Brent-Gleichungen und die konstante Eingabestruktur (`SlopeConstantInputs`, `mem_E0V_iff` mit seinen tatsächlichen Voraussetzungen) zur Kopplung der Ω- und Y-Daten. E: h*=0 und höchstens ein neuer quadratischer Relationserzeuger; der Komplementraum G hat dim 4 bzw. 3 je nach k=8 bzw. 9. Keine unbewiesene Konstanz des ganzen H oder Fortsetzung alter A9-Starrheit voraussetzen.

Priorität 3: J mit der neuen direkten Form hP5⊕GP2⊕G'P1; die zusätzliche Gleichheit e=0 erzwingt ausschließlich linear erzeugte quadratische Relationen. Nächster Hebel ist eine echte Brent-/Hasse-Kopplung mit dem nur eindimensionalen d-Verlust, nicht ein bloßes weiteres Hilbert-Zahlbudget. Alternativ A mit g=d=e=0 und h*=4 als Anschluss an ältere Null-Defekt-Arbeiten. Die verbleibenden Profile C,D,F,G,H brauchen noch eigene Strukturargumente.

**Abbruch dieses Durchgangs:** Kein vollständiger Ausschluss und kein 59er-Konstrukt. Neue Prosabeweise und notwendige Profile separat übergeben; nicht als Rangbestimmung oder Statusänderung ins Repo eintragen.

## Anhang A. Reproduktion der Defektauflistung

Python 3, nur Standardbibliothek; `python profile_m12.py`. Die Schalter `pencil`, `hilbert`, `rigid` aktivieren die neuen bzw. zusätzlichen Filter getrennt. Das Skript enumeriert notwendige Bedingungen, nicht Brent-Verfahren.

### A1. `profile_m12.py`

```python
"""Necessary profile filters only; no existence test. Standard library."""
from itertools import product

def profiles(char, pencil=False, hilbert=False, rigid=False):
    out={}
    for g,d,e,h,v in product(range(8),repeat=5):
        if v+g+2*d+2*e+h!=7: continue
        n=3+g+d+e; s=n-v; rho=13+g; y=g+2*d
        if s<0 or (s>0 and v<2) or (s>=2 and v<3) or (d==0 and s!=0): continue
        if s>3*y: continue
        if d==0 and 3*n>12: continue
        if char!=2 and d==0 and 6*n>23-g: continue
        if pencil and char==2 and d==0 and n in (3,4) and 6*n-1>23-g: continue
        if char!=2 and 15*g+7*v+128*e+49*h>253: continue
        if char==2 and 30*g+15*v+260*e+100*h>520: continue
        # scalar profiles; detailed auxiliary enumeration only as an additional stage
        if not hilbert:
            out[(g,d,e,h,v,n,s)]=1;continue
        options=[]
        for k in range(n+3,min(12,3*n)+1):
            if s<3 and k>3*v:continue
            for L in range(max(k,3*k-rho),min(23-g,n+5*v,3*k-rho+h)+1):
                # For s=3, n=6: if I=0 then k<=9; otherwise H=hP2, W=hP1, so k=10,L=15.
                if (n,s)==(6,3) and k>9 and (k,L)!=(10,15):continue
                if rigid and (n,s)==(6,3) and (k,L)!=(10,15):continue
                if d==0 and k!=3*n:continue
                if d==0 and char==2 and pencil and n in (3,4) and L<6*n-1:continue
                for B,T,a,q,p in product(range(n+1),range(d+1),range(2*d+1),range(y+1),range(y+1)):
                    N=n-B
                    if not T<=a<=min(2*T,N):continue
                    if p>q or B+T+q>2*y:continue
                    if 2*s+2*p+B+a+2*T>6*y:continue
                    if d==0 and (B or T or a or q or p):continue
                    if char!=2:
                        if 6*N>L+q+3*T:continue
                        if 15*g+7*v+128*e+49*h+10*a+16*T>253:continue
                    else:
                        if 4*s>5*B+5*v+q+p+3*T+a:continue
                        if 30*g+15*v+260*e+100*h+15*a+30*T+35*p>520:continue
                        if 5*g+2*v+44*e+17*h+2*a+5*T+q+5*p>89:continue
                    options.append((k,L,B,T,a,q,p))
        if options:out[(g,d,e,h,v,n,s)]=options
    return out

if __name__=='__main__':
    for char in (2,0):
        print('char=', '2' if char==2 else '!=2')
        for pencil,hilbert,rigid in [(False,False,False),(True,False,False),(True,True,False),(True,True,True)]:
            p=profiles(char,pencil,hilbert,rigid)
            print('pencil=',pencil,'hilbert=',hilbert,'rigid=',rigid,'profiles=',len(p))
            for k,options in p.items():
                if not hilbert: print(k)
                else: print(k,'aux=',len(options),'k,L=',sorted({o[:2] for o in options}))

```

### A2. Unveränderte Rohausgabe

```text
char= 2
pencil= False hilbert= False rigid= False profiles= 10
(0, 0, 0, 4, 3, 3, 0)
(0, 0, 1, 1, 4, 4, 0)
(0, 1, 0, 1, 4, 4, 0)
(0, 1, 0, 2, 3, 4, 1)
(0, 1, 1, 0, 3, 5, 2)
(0, 2, 0, 0, 3, 5, 2)
(1, 0, 0, 2, 4, 4, 0)
(1, 1, 0, 0, 4, 5, 1)
(1, 1, 0, 1, 3, 5, 2)
(2, 1, 0, 0, 3, 6, 3)
pencil= True hilbert= False rigid= False profiles= 9
(0, 0, 0, 4, 3, 3, 0)
(0, 0, 1, 1, 4, 4, 0)
(0, 1, 0, 1, 4, 4, 0)
(0, 1, 0, 2, 3, 4, 1)
(0, 1, 1, 0, 3, 5, 2)
(0, 2, 0, 0, 3, 5, 2)
(1, 1, 0, 0, 4, 5, 1)
(1, 1, 0, 1, 3, 5, 2)
(2, 1, 0, 0, 3, 6, 3)
pencil= True hilbert= True rigid= False profiles= 9
(0, 0, 0, 4, 3, 3, 0) aux= 2 k,L= [(9, 17), (9, 18)]
(0, 0, 1, 1, 4, 4, 0) aux= 1 k,L= [(12, 23)]
(0, 1, 0, 1, 4, 4, 0) aux= 583 k,L= [(7, 8), (7, 9), (8, 11), (8, 12), (9, 14), (9, 15), (10, 17), (10, 18), (11, 20), (11, 21), (12, 23)]
(0, 1, 0, 2, 3, 4, 1) aux= 477 k,L= [(7, 8), (7, 9), (7, 10), (8, 11), (8, 12), (8, 13), (9, 14), (9, 15), (9, 16)]
(0, 1, 1, 0, 3, 5, 2) aux= 106 k,L= [(8, 11), (9, 14)]
(0, 2, 0, 0, 3, 5, 2) aux= 690 k,L= [(8, 11), (9, 14)]
(1, 1, 0, 0, 4, 5, 1) aux= 620 k,L= [(8, 10), (9, 13), (10, 16), (11, 19), (12, 22)]
(1, 1, 0, 1, 3, 5, 2) aux= 496 k,L= [(8, 10), (8, 11), (9, 13), (9, 14)]
(2, 1, 0, 0, 3, 6, 3) aux= 474 k,L= [(9, 12), (10, 15)]
pencil= True hilbert= True rigid= True profiles= 9
(0, 0, 0, 4, 3, 3, 0) aux= 2 k,L= [(9, 17), (9, 18)]
(0, 0, 1, 1, 4, 4, 0) aux= 1 k,L= [(12, 23)]
(0, 1, 0, 1, 4, 4, 0) aux= 583 k,L= [(7, 8), (7, 9), (8, 11), (8, 12), (9, 14), (9, 15), (10, 17), (10, 18), (11, 20), (11, 21), (12, 23)]
(0, 1, 0, 2, 3, 4, 1) aux= 477 k,L= [(7, 8), (7, 9), (7, 10), (8, 11), (8, 12), (8, 13), (9, 14), (9, 15), (9, 16)]
(0, 1, 1, 0, 3, 5, 2) aux= 106 k,L= [(8, 11), (9, 14)]
(0, 2, 0, 0, 3, 5, 2) aux= 690 k,L= [(8, 11), (9, 14)]
(1, 1, 0, 0, 4, 5, 1) aux= 620 k,L= [(8, 10), (9, 13), (10, 16), (11, 19), (12, 22)]
(1, 1, 0, 1, 3, 5, 2) aux= 496 k,L= [(8, 10), (8, 11), (9, 13), (9, 14)]
(2, 1, 0, 0, 3, 6, 3) aux= 237 k,L= [(10, 15)]
char= !=2
pencil= False hilbert= False rigid= False profiles= 8
(0, 0, 0, 4, 3, 3, 0)
(0, 1, 0, 1, 4, 4, 0)
(0, 1, 0, 2, 3, 4, 1)
(0, 1, 1, 0, 3, 5, 2)
(0, 2, 0, 0, 3, 5, 2)
(1, 1, 0, 0, 4, 5, 1)
(1, 1, 0, 1, 3, 5, 2)
(2, 1, 0, 0, 3, 6, 3)
pencil= True hilbert= False rigid= False profiles= 8
(0, 0, 0, 4, 3, 3, 0)
(0, 1, 0, 1, 4, 4, 0)
(0, 1, 0, 2, 3, 4, 1)
(0, 1, 1, 0, 3, 5, 2)
(0, 2, 0, 0, 3, 5, 2)
(1, 1, 0, 0, 4, 5, 1)
(1, 1, 0, 1, 3, 5, 2)
(2, 1, 0, 0, 3, 6, 3)
pencil= True hilbert= True rigid= False profiles= 8
(0, 0, 0, 4, 3, 3, 0) aux= 1 k,L= [(9, 18)]
(0, 1, 0, 1, 4, 4, 0) aux= 322 k,L= [(7, 8), (7, 9), (8, 11), (8, 12), (9, 14), (9, 15), (10, 17), (10, 18), (11, 20), (11, 21), (12, 23)]
(0, 1, 0, 2, 3, 4, 1) aux= 178 k,L= [(7, 8), (7, 9), (7, 10), (8, 11), (8, 12), (8, 13), (9, 14), (9, 15), (9, 16)]
(0, 1, 1, 0, 3, 5, 2) aux= 15 k,L= [(8, 11), (9, 14)]
(0, 2, 0, 0, 3, 5, 2) aux= 295 k,L= [(8, 11), (9, 14)]
(1, 1, 0, 0, 4, 5, 1) aux= 309 k,L= [(8, 10), (9, 13), (10, 16), (11, 19), (12, 22)]
(1, 1, 0, 1, 3, 5, 2) aux= 164 k,L= [(8, 10), (8, 11), (9, 13), (9, 14)]
(2, 1, 0, 0, 3, 6, 3) aux= 171 k,L= [(9, 12), (10, 15)]
pencil= True hilbert= True rigid= True profiles= 8
(0, 0, 0, 4, 3, 3, 0) aux= 1 k,L= [(9, 18)]
(0, 1, 0, 1, 4, 4, 0) aux= 322 k,L= [(7, 8), (7, 9), (8, 11), (8, 12), (9, 14), (9, 15), (10, 17), (10, 18), (11, 20), (11, 21), (12, 23)]
(0, 1, 0, 2, 3, 4, 1) aux= 178 k,L= [(7, 8), (7, 9), (7, 10), (8, 11), (8, 12), (8, 13), (9, 14), (9, 15), (9, 16)]
(0, 1, 1, 0, 3, 5, 2) aux= 15 k,L= [(8, 11), (9, 14)]
(0, 2, 0, 0, 3, 5, 2) aux= 295 k,L= [(8, 11), (9, 14)]
(1, 1, 0, 0, 4, 5, 1) aux= 309 k,L= [(8, 10), (9, 13), (10, 16), (11, 19), (12, 22)]
(1, 1, 0, 1, 3, 5, 2) aux= 164 k,L= [(8, 10), (8, 11), (9, 13), (9, 14)]
(2, 1, 0, 0, 3, 6, 3) aux= 96 k,L= [(10, 15)]

```

## Anhang B. Reproduktion des GF(3)-Angriffs

`python -u test.py` und anschließend `python -u second.py` im selben Verzeichnis. NumPy erforderlich.

### B1. `test.py`

```python
import itertools as it
import collections as co
import numpy as np
q=3
raw=[[1,0,0,0,1,0,1,1],[1,0,0,2,1,2,0,1],[1,0,0,1,1,1,1,0],[0,0,1,0,2,0,0,1],[0,0,1,1,2,1,1,1],[0,0,1,2,2,2,1,1],[1,0,2,0,2,0,1,1],[1,0,2,2,1,2,2,1],[1,0,2,2,2,2,0,1],[1,0,2,0,2,0,1,0],[1,0,2,1,2,1,1,1],[0,0,1,0,1,0,2,1],[0,0,1,1,2,1,1,0],[1,0,0,1,1,1,0,1]]
def canon(v):
 return tuple((x*pow(next(t for t in v if t),-1,q))%q for x in v)
points=sorted({canon(v) for v in it.product(range(q),repeat=3) if any(v)})
weights=sorted({canon(v) for v in it.product(range(q),repeat=2) if any(v)})
def cross(g,h):return tuple((g[i]*h[j]-g[j]*h[i])%q for i,j in [(1,2),(2,0),(0,1)])
def typ(t):
 g,h,a=t[:3],t[3:6],t[6:]; normal=cross(g,h)
 return (tuple(c*len(points)+points.index(canon(v)) for c,v in enumerate([g,h,tuple((x+y)%q for x,y in zip(g,h))])),weights.index(canon(a)),canon(normal))
base=list(map(typ,raw)); types=sorted(set(typ(g+h+a) for g in it.product(range(q),repeat=3) for h in it.product(range(q),repeat=3) if any(cross(g,h)) for a in weights))
def masks(core):
 M=[0]*39
 for S,a,_ in core:
  for s in S:M[s]|=1<<a
 return M
def dr(mask):return min(2,mask.bit_count())
def D(core):return sum(map(dr,masks(core)))
def cols(t):
 S,a,eta=t; R=np.zeros((2,78),dtype=np.int16); P=np.zeros((2,234),dtype=np.int16)
 for c,s in enumerate(S):
  for i,z in enumerate(weights[a]):
   row=2*s+i
   for j,k in enumerate([(0,1),(-1,0),(1,-1)][c]):
    R[j,row]=z*k%3
    P[j,3*row:3*row+3]=np.array(eta)*z*k%3
 return R,P
C={t:cols(t) for t in types}
def basis(A):
 A=A.copy(); b=0;piv=[]
 for j in range(A.shape[1]):
  z=np.flatnonzero(A[b:,j])
  if len(z)==0:continue
  k=b+z[0];A[[b,k]]=A[[k,b]]; A[b]=(A[b]*int(A[b,j]))%3
  if b+1<len(A):A[b+1:]=(A[b+1:]-A[b+1:,j:j+1]*A[b])%3
  piv.append(j);b+=1
  if b==len(A):break
 return A[:b],piv
def ranks(core):return tuple(len(basis(np.concatenate([C[t][k] for t in core]))[1]) for k in range(2))
def extall(A,piv,B):
 B=B.copy()
 for a,j in zip(A,piv):B=(B-B[:,:,j:j+1]*a)%3
 # rank of the two remaining rows
 nz=np.any(B!=0,axis=2); both=nz[:,0]&nz[:,1]
 same=np.all(B[:,0]==B[:,1],axis=1)|np.all((B[:,0]+B[:,1])%3==0,axis=1)
 return len(piv)+nz.sum(axis=1)-(both&same)
if __name__=='__main__':
 print('base',len(base),D(base),ranks(base),'types',len(types),flush=True)
 counts=co.Counter(); profiles=co.Counter(); seen=set(); close=[]
 for i,j in it.combinations(range(14),2):
  fixed=[t for k,t in enumerate(base) if k not in (i,j)]
  M=masks(fixed); d=sum(map(dr,M)); bases=[basis(np.concatenate([C[t][k] for t in fixed])) for k in range(2)]
  chosen=[]; ds=[]
  for t in types:
   S,a,_=t; dn=d+sum(dr(M[s]|(1<<a))-dr(M[s]) for s in S)
   counts['tested']+=1
   if not 16<=dn<=42-len(bases[1][1]):continue
   key=tuple(sorted(fixed+[t]));
   if key in seen:continue
   seen.add(key); chosen.append(t);ds.append(dn)
  if not chosen:continue
  rs=[extall(*bases[k],np.stack([C[t][k] for t in chosen])) for k in range(2)]
  for t,dn,rr,rp in zip(chosen,ds,*rs):
   profiles[dn,int(rr),int(rp)]+=1
   if (dn,rr,rp)==(16,14,24):close.append(tuple(sorted(fixed+[t])))
   if rr==14 and 3*rr-dn-rp==0:
    print('HIT',i,j,t, 'D,R,P',dn,rr,rp,'core',fixed+[t],flush=True);raise SystemExit
 print('COUNTS',counts,'unique rank-tested',len(seen));print('PROFILES',sorted(profiles.items()));print('NO HIT');
 import json
 with open(__import__('pathlib').Path(__file__).with_name('close.json'),'w') as f:json.dump(close,f)

```

### B2. `second.py`

```python
from test import *
import json
close=[tuple((tuple(t[0]),t[1],tuple(t[2])) for t in a) for a in json.load(open(__import__('pathlib').Path(__file__).with_name('close.json')))]
fixeds={tuple(a[:i]+a[i+1:]) for a in close for i in range(len(a))}
print('near seeds',len(close),'distinct 12-term fixed parts',len(fixeds),flush=True)
profiles=co.Counter(); tested=0;seen=set()
for fixed in sorted(fixeds):
 M=masks(fixed); d=sum(map(dr,M)); bases=[basis(np.concatenate([C[t][k] for t in fixed])) for k in range(2)]
 if len(bases[0][1])>14 or len(bases[0][1])+2<14:continue
 chosen=[];ds=[]
 for t in types:
  S,a,_=t;dn=d+sum(dr(M[s]|(1<<a))-dr(M[s]) for s in S);tested+=1
  if not 16<=dn<=42-len(bases[1][1]) or 42-dn>len(bases[1][1])+2:continue
  key=tuple(sorted(fixed+(t,)))
  if key in seen:continue
  seen.add(key);chosen.append(t);ds.append(dn)
 if not chosen:continue
 rr=extall(*bases[0],np.stack([C[t][0] for t in chosen])); ids=np.where(rr==14)[0]
 if not len(ids):continue
 rp=extall(*bases[1],np.stack([C[chosen[i]][1] for i in ids]))
 for i,p in zip(ids,rp):
  dn=ds[i];profiles[dn,int(p)]+=1
  if 42-dn==p:
   print('HIT',dn,14,p,fixed+(chosen[i],),flush=True);raise SystemExit
print('tested',tested,'unique candidates after D filter',len(seen),'rankR=14 profiles',sorted(profiles.items()),'NO HIT')

```

### B3. Unveränderte Rohausgaben

Erster Lauf:

```text
base 14 17 (15, 28) types 1248
COUNTS Counter({'tested': 113568}) unique rank-tested 11578
PROFILES [((16, 14, 24), 50), ((17, 15, 24), 1438), ((17, 15, 25), 247), ((17, 15, 26), 245), ((18, 16, 25), 4881), ((18, 16, 26), 4717)]
NO HIT

```

Zweiter Lauf:

```text
near seeds 50 distinct 12-term fixed parts 552
tested 688896 unique candidates after D filter 609444 rankR=14 profiles [((16, 24), 480)] NO HIT

```
