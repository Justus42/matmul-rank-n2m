Außerhalb der Stufen, ungeprüft, kein Status.

# m=15, k_H=15, Qp-Zeilen: was die Quadrik Q liefert

Claude Code, 25.12.2026. Auftrag: `erkundung/char2-allgemein/auftrag-fable-m15-q-merkmal.md`. Lesestand: `main` bei `e5e15e93ad71fea82834b47d4d3f78da8977e4cd` (Merge #2067).

Die Kennzeichnungen sind **hergeleitet**, **nachgerechnet** (Programm im Ordner `fable-m15-q-merkmal/`), **übernommen** (mit Fundstelle) und **vermutet**. Kein Satz dieses Berichts hat einen Status. Alle Ergebnisse gelten relativ zu den übernommenen Eingängen und zu (IH_15). R₂(15) wird nicht benutzt. Fremdmodelle: keine.

## Ergebnis in Kürze

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| In jeder reinen Zeile (ℓ₀=0) hat der Spann P der Y-Labeltensoren genau die Dimension 29−u (Lemma P) | hergeleitet, §1.2 | jede Qp-Zeile, jedes dim K₀ |
| Jede Bilinearform auf A×X, die P annulliert, hat ihre Auswertung in U_r⊗P₂(z). Diese Formen bilden einen binären Raum 𝒵 der Dimension 16+u. Er enthält die C-Vektoren aller Ω-Stellen (Satz Z) | hergeleitet, §1.3 | wie oben |
| Über den Normalenpreis hinaus liefert 𝒵 genau u+σ−2 neue binäre Formklassen, jede mit drei Merkmalszeilen (σ = Zahl der Koszul-Syzygien von T). Die Klasse von Q modulo P₁T liegt in ihrem F-Spann. Bei u+σ=3 ist Q modulo P₁T bis auf einen Skalar eine **konstante binäre** Quadrik | hergeleitet, §1.4 | Sechserraum, dim K₀=1 |
| Bei u=2 und σ=0 liefert Q nichts Neues: Q ist die aus T gebildete Quadrik Q̂_n zur Normalen n der gemeinsamen Ebene | hergeleitet, §1.4 | Sechserraum, dim K₀=1 |
| Die 54 Modelle von H1 sind genau die mit σ=1. Dort ist U_r der Spann der K₀-Zeilen, und es gibt genau eine neue Form | hergeleitet, §2.1; nachgerechnet | u=2 |
| u=2: von den 54 Modellen fallen **24** (die Tafel mit B*=27). Es bleiben 30 Modelle in zwei Tafeln mit B*=28, jedes mit einem endlichen Register von Formklassen | nachgerechnet, §2.3 | vier u=2-Zeilen, dim K₀=1 |
| u=3: von den 228 Modellen fallen **162**. Es bleiben 66: sechs mit erzwungener Formklasse, sechs mit Klassenregister, 54 nicht getestet | nachgerechnet, §3 | zwei u=3-Zeilen, dim K₀=1 |
| Keine der sieben Zeilen ist ganz ausgeschlossen | | Tafel in §5 |

Zur Frage des Auftrags: Die Bedingung aus Q ist die Gleichung (Q3) in §1.5. Sie schließt bei u=2 eine der drei Tafeln aus und bei u=3 den größten Teil des Registers. Die beiden Tafeln mit B*=28 schließt sie nicht aus. Der Polarrang drei trägt dabei nichts bei: Die Wirkung kommt daraus, dass die Auswertung der ganzen Klasse von Q in dem schon bekannten Raum U_r liegen muss.

## 0. Eingänge und Schreibweise

Übernommen, nicht gegengelesen:

- `chatgpt-m15-theta.md` §0, §1.2, §2.2, §5.1, §5.3, §6: Rahmen, g=s=0, S=K′, dim S=29, J mit dim J=15, die Tafel der Zeilen, K₀ und K₁, die Y-Zählung. Aus §5.3 die Beschreibung von ℓ₀: Der binäre Raum 𝔤={g∈F₂^Y : κ₀g, κ₁g ∈ K|_Y} hat die Dimension ℓ₀=D−u.
- `chatgpt-m15-theta-drei.md` §3, §4: das Relationenregister T⊂A*⊗V und das reine Sechserraummodell mit W_G=k·p_G.
- `chatgpt-m15-theta-vier.md` §§1–4 und `chatgpt-m15-theta-vier/ref/`: das k_H=15-Register, die 228 Modelle in 11 Tafeln, der Ebenentest und die 54 Modelle bei u=2.
- `erkundung/steigung-150-31/uebergabe-chatgpt.md` §1: der skalierte Rahmen (a₀=1, zweite Spalte b, c_i=b_i−a_ib₀).

Schreibweise wie in `chatgpt-m15-theta-vier.md`:

- A=F₂³, X=F₂¹⁵. Die Stelle t hat die Faktoren A_t=(a₀,a₁), B_t=(b₀,b₁) mit b_s∈X und C_t.
- ℓ_t(z)=z₀a₀+z₁a₁ und ρ_t(z)=z₁b₀+z₀b₁.
- Ω sind die Stellen mit rk A_t=2, dort ist N_t=a₀×a₁. Y sind die Stellen mit rk A_t=1, dort ist ℓ_t(z)=κ_t(z)p_t mit einem Fano-Punkt p_t.
- K=ker[C_t]⊂F₂⁷⁴ hat Dimension 29, U_r=K∩F₂^Ω hat Dimension u. Eine Zeile heißt rein, wenn ℓ₀=D−u=0 ist. Das sind die Qp-Zeilen.
- F=F₂(v₁/v₀) für eine generische innere Farbe v.

Neu in diesem Bericht:

- 𝔅=A*⊗X* ist der Raum der Bilinearformen Φ(a,x) auf A×X, Dimension 45.
- Ψ(Φ)=(Φ(ℓ_t(z),ρ_t(z)))_t. Die drei z-Koeffizienten sind Φ(a₀,b₁), Φ(a₀,b₀)+Φ(a₁,b₁) und Φ(a₁,b₀).
- P=span{p_t⊗b_{t,s} : t∈Y, s=0,1}⊂A⊗X und 𝒵=P^⊥⊂𝔅.

## 1. Das Merkmal aus Q

### 1.1 Bilinearformen und K (hergeleitet)

**Lemma B.** Für jedes Φ∈𝔅 liegen die drei z-Koeffizienten von Ψ(Φ) in K.

Herleitung: Die Funktionale (A,B)↦Φ(a₀,b₁), Φ(a₁,b₀) und Φ(a₀,b₀)+Φ(a₁,b₁) verschwinden auf den 45 Zielrichtungen. Die ersten beiden mischen die inneren Indizes, das dritte ist die Summe zweier gleicher Werte in Charakteristik 2. Brent gibt dann Σ_t β(A_t,B_t)C_t=0.

Zwei Folgerungen, die unten gebraucht werden:

- Das sind alle Funktionale, die auf den Zielrichtungen verschwinden (135=180−45). Also ist K das Bild von 𝔅⊗P₂(z)*, und 𝓡/Ziel≅K* für den Produktspann 𝓡.
- Für G∈Hom(X,A) und c∈A ist Φ=c×G, also Φ(a,x)=c·(a×Gx), eine Bilinearform mit Ψ(c×G)=c·W_G. Diese Formen heißen hier alternierend. Der Raum K₁ der Vorberichte ist ihr Teil.

Die Abbildung J⊗P₁→S der Vorberichte ist an der Farbe v die Auswertung Φ↦(Φ(ℓ_t(v),ρ_t(v)))_t, bis auf die Skalierung des Rahmens an jeder Stelle. Ihr Kern 𝒦(v) hat Dimension 16 (übernommen: dim J⊗P₁=45, dim S=29). Die 15 Formen c×G mit G∈H(v) liegen darin. Die sechzehnte ist eine bilineare Hebung Φ_Q der Quadrik Q∈H⊗P₂.

### 1.2 Reinheit legt den Y-Labelspann fest (hergeleitet)

**Lemma P.** In einer reinen Zeile ist dim P=29−u.

Herleitung in zwei Schritten.

1. dim P≥29−u gilt immer. Die Einschränkung K→F₂^Y hat den Kern U_r, also ist dim K|_Y=29−u. Wegen S=K′ ist K|_Y⊗F das Bild von Φ↦(κ_t(v)Φ(p_t,ρ_t(v)))_{t∈Y}. Dieses Bild hat die Dimension des F-Spanns der Tensoren p_t⊗ρ_t(v), und der liegt in P⊗F.
2. dim P≤29−u bei ℓ₀=0. Sei Φ∈𝔅⊗F mit Φ(p_t,ρ_t(v))=0 für alle t∈Y. Dann ist Φ(p_t,ρ_t(z))=det(v,z)·g_t mit g_t∈F, und nach Lemma B ist
   ```
   (κ_t(z)·Φ(p_t,ρ_t(z)))_t = (v₀z₁+v₁z₀)(κ_{t,0}z₀+κ_{t,1}z₁)·g_t
   ```
   die Y-Einschränkung eines Elements von K⊗P₂(z)⊗F. Die Koeffizienten von z₀² und z₁² sind v₁κ₀g und v₀κ₁g. Also liegt g in 𝔤⊗F=0. Damit ist Φ(p_t,b_{t,s})=0 für alle t und s, das heißt Φ⊥P. Der Annullator des F-Spanns der p_t⊗ρ_t(v) ist also P^⊥⊗F.

Zur Übersetzung von ℓ₀: Im skalierten Rahmen ist S_Y=K|_Y/(κ(v)·L(p)) mit einer generischen äußeren Linearform L, und b₀=κ(w)/κ(v) auf Y. Daraus folgt ℒ/U≅{g : κ(v)g, κ(w)g∈K|_Y⊗F}=𝔤⊗F. Das ist die übernommene Aussage aus `chatgpt-m15-theta.md` §5.3, hier nachvollzogen.

**Folgerung P1 (Sechserraum, hergeleitet).** Im reinen Sechserraummodell ist X≅X′⊂A⊗V*, und jede Y-Stelle hat b_s=p⊗η_s mit η_s∈L_p. Also ist P=Σ_p p²⊗N_p mit dem Spann N_p⊂L_p aller Labels am Punkt p, und P liegt im reinen Potentialraum der Dimension B*. Notwendig ist

    B* ≥ 29−u.

Bei u=2 heißt das B*≥27. Das erklärt ohne Ebenentest, warum bei u=2 alle sieben Tafeln mit B*=26 fallen (so nachgerechnet in `chatgpt-m15-theta-vier.md` §2). Bei u=3 und u=4 schneidet die Bedingung nichts weg, denn alle 228 Modelle haben B*≥26.

**Folgerung P2 (hergeleitet).** In einer reinen Zeile ist Ziel∩Y-Spann=P⊗I. Herleitung: Liegt τ(w)=w⊗I im Y-Spann, so liegt w in P, das zeigt die Komponente zum inneren Indexpaar (0,0). U_r ist der Raum der Funktionale auf dem Produktspann, die auf Ziel+Y-Spann verschwinden. Also ist dim(Ziel∩Y-Spann)=u+45+y−74=29−D mit y=58−u−D (übernommen), und das ist bei D=u gleich dim P. Der τ-Kern des Y-Produktraums hat die Dimension 29−D (so schon in `chatgpt-m15-theta.md` §5.1). Neu ist: Er besteht aus allen Labels, die auf Y vorkommen, nicht nur aus den B Blockrichtungen.

### 1.3 Der Raum 𝒵 (hergeleitet)

**Satz Z.** In einer reinen Zeile gilt:

1. 𝒵=P^⊥ ist ein binärer Raum der Dimension 16+u.
2. Für jedes Φ∈𝒵 liegen die drei z-Koeffizienten von Ψ(Φ) in U_r.
3. Für jede Ω-Stelle t liegt C_t, gelesen als Bilinearform auf A×X, in 𝒵. Die C_t mit t∈Ω spannen 𝒵 auf, und ihre linearen Relationen sind genau U_r.
4. 𝒦(v)⊂𝒵⊗F. Insbesondere liegt jede bilineare Hebung von Q in 𝒵⊗F.

Herleitung:

- Zu 1: Lemma P.
- Zu 2: Für Φ⊥P ist Φ(ℓ_t(z),ρ_t(z))=κ_t(z)Φ(p_t,ρ_t(z))=0 auf Y. Mit Lemma B liegt Ψ(Φ) in K und ist auf Ω getragen.
- Zu 3: Brent lautet Σ_t C_t(w)·A_t⊗B_t=τ(w) für w∈A⊗X. Für w∈P liegt τ(w) im Y-Spann (Folgerung P2), und die Produkte sind linear unabhängig. Also ist C_t(w)=0 für t∈Ω. Der Rang von C_Ω ist |Ω|−u=16+D=16+u=dim 𝒵.
- Zu 4: Schritt 2 der Herleitung von Lemma P.

Satz Z ist die gesuchte Auswertung. Sie ist binär definiert, liegt in U_r und hat mit (Q3) unten eine Gleichung zu den rechten Faktoren. Der Satz benutzt weder dim K₀=1 noch den Sechserraum. Er steht deshalb auch für H3 zur Verfügung.

### 1.4 Was davon Q ist (hergeleitet)

Ab hier im reinen Sechserraummodell mit dim K₀=1. Eine Bilinearform wird als Φ=(G_ij)∈A*⊗A*⊗V geschrieben, Φ(a,x)=Σ a_i(G_ij x)_j, modulo A*⊗T. Ihre Quadrik ist q_Φ(x)=Σ x_ix_jG_ij∈Sym²A*⊗V. Sie ist modulo P₁T bestimmt, P₁T ist das Bild von A*⊗T.

- Die alternierenden Formen bilden Λ(A⊗V)={c×G}. Der Kern von A⊗V→𝔅 besteht aus den Koszul-Syzygien von T, also aus den Tripeln (τ_i)∈T³ mit Σ x_iτ_i(x)=0. Ihre Zahl sei σ. Dann ist dim Λ(A⊗V)=18−σ und dim P₁T=9−σ.
- Λ(A⊗V)⊂𝒵, denn auf Y ist W_G=0. Ihre Auswertung ist Ψ(c×G_g)=χ·(c·N)·p_g(z). Das ist der Normalenpreis der Vorberichte.
- 𝒵/Λ(A⊗V) hat die Dimension (16+u)−(18−σ)=**u+σ−2**. Es ist der Raum der Quadrikklassen in Sym²A*⊗V/P₁T, die P annullieren. Nach Satz Z, Punkt 4, liegt die Klasse von Q in seinem F-Spann.

**Lemma T (Q aus T).** Sei M(v)[i][k]=Σ_g T_k[i][g]p_g(v) die Matrix aus `chatgpt-m15-theta-vier.md` §1.1, τ_k die drei Relationen. Für s∈F³ sei

    Q̂_s(x) = Σ_k (M(v)⁻¹(s×x))_k · τ_k(x)   ∈ P₁T⊗F.

Dann liegt Q̂_s in Sym²A*⊗H(v), und seine Auswertung an den Stellen ist χ_t·(s·N_t). Die drei Q̂_{e_l} werten also zu den drei K₀-Zeilen aus.

Herleitung: Für einen Kovektor c sei R_c=Σ_k(M(v)⁻¹c)_kτ_k. Dann ist R_c=c⊗g*+Σ_i e_i*⊗h_i(c) mit h_i(c)∈H(v) und p_{g*}(v)=1. Die Relation R_c, angewandt auf ρ_t(v), gibt c·(g*ρ_t(v))=Σ_iλ_t(h_i(c))ℓ_{t,i}(v). Für c=s×ℓ_t(v) ist die linke Seite s·W_{g*}(v)_t=χ_t(s·N_t), und die rechte Seite ist die Auswertung von Q̂_s(x)=R_{s×x}(x).

**Folgerung T1 (u=2, σ=0).** Dann ist 𝒵=Λ(A⊗V), und Q ist bis auf einen Skalar Q̂_n zur Normalen n der gemeinsamen Ebene. Q bringt keine Merkmalszeile, die nicht schon im Normalenpreis steckt. Das ist die Lage der 174 Modelle ohne Rang-eins-Transporter, und die fallen schon am Ebenentest.

**Folgerung T2 (u=2, σ=1).** Enthält V einen beweglichen Transporter G_λ=e_j⊗φ vom Rang eins, so liegen e_i*⊗λ für beide i≠j in T. Das gibt die Syzygie x_i·(x_{i′}λ)=x_{i′}·(x_iλ), und Q̂_{e_j}=0 formal. Der Normalenpreis ist dort leer (so beobachtet in `chatgpt-m15-theta-vier.md` §4). Dafür ist 𝒵/Λ(A⊗V) eindimensional: Es gibt genau eine neue binäre Formklasse Φ₉ mit Quadrik q₉∉P₁T, und Q≡α(v)·q₉ modulo P₁T⊗F. Dabei ist α≠0: Die Quadriken in P₁T⊗F mit Koeffizienten in H(v) sind genau die Q̂_s, und für s∉⟨e_j⟩ wertet Q̂_s zu einer K₀-Zeile ungleich null aus (§2.1). Q ist also modulo P₁T bis auf einen Skalar eine konstante binäre Quadrik.

Zum Vergleich mit k_H=14: Dort lieferte der Relationsvektor R_v an einer nichtbinären Farbe die Zeilen ξ. Bei k_H=15 übernimmt die Klasse Φ₉ diese Rolle. Sie ist über F₂ definiert und liefert drei Zeilen, die drei z-Koeffizienten.

### 1.5 Die Gleichung zu den rechten Faktoren (hergeleitet; Typformeln nachgerechnet)

Im Sechserraummodell seien p⁰, p¹, p²∈V* die Koeffizientenfunktionale von G↦p_G (zu z₀², z₀z₁, z₁²). Die zulässigen Stellentypen sind:

- Y am Punkt p: b_s=p⊗η_s mit η_s∈L_p.
- Ω mit χ=0: b₁=a₀⊗η, b₀=a₁⊗η mit η∈L_{a₀}∩L_{a₁}.
- Ω mit χ=1: b₁=a₀⊗(η+p¹)+a₁⊗p⁰, b₀=a₀⊗p²+a₁⊗η.

(Gegenprobe V6 rechnet diese Gestalt an 315 linken Faktoren nach.)

Für Φ∈𝒵 mit Quadrik q und Φ(a,a′)=Σ a_ia′_jG_ij∈V lautet Satz Z, Punkt 2:

- (Q1) Y: η_s(q(p))=0 für beide s.
- (Q2) Ω, χ=0: η annulliert q(a₀), q(a₁) und q(a₀+a₁).
- (Q3) Ω, χ=1: Die drei Werte
  ```
  z₀²  :  (η+p¹)(q(a₀)) + p⁰(Φ(a₀,a₁))
  z₀z₁ :  η(q(a₀)+q(a₁)+q(a₀+a₁)) + p²(q(a₀)) + p¹(Φ(a₁,a₀)) + p⁰(q(a₁))
  z₁²  :  η(q(a₁)) + p²(Φ(a₁,a₀))
  ```
  bilden als Funktion von t je einen Vektor in U_r.

Ist U_r der Spann der K₀-Zeilen, so gibt es ein festes n(z)∈A⊗P₂(z) mit Φ(ℓ_t(z),ρ_t(z))=χ_t·n(z)·N_t für alle t. Das ist die Form, in der die Gleichung im Programm steht. (Q1) und (Q2) hängen nur an der Klasse von q modulo P₁T. (Q3) hängt an der Hebung, und ein Wechsel der Hebung um c×G_g verschiebt n(z) um c·p_g(z).

## 2. u=2: die 54 Modelle

### 2.1 Struktur (hergeleitet)

Sei G_λ=e_j⊗φ der bewegliche Rang-eins-Transporter, also e_j·φ(ρ_t(z))×ℓ_t(z)=χ_tN_tp_λ(z).

- An Stellen mit χ_t=0 und an Y-Stellen mit p_t≠e_j ist φ(ρ_t(z))=0.
- An Stellen mit χ_t=1 ist ℓ_t(z)×e_j=g_t(z)N_t mit einer binären Linearform g_t, und p_λ=g_t·f_t mit f_t=φ(ρ_t(z)). Dabei ist ℓ_t(z_t)=e_j an der Nullstelle z_t von g_t.
- Brent, kontrahiert mit φ und modulo e_j, lautet Σ_{χ_t=1}C_t(w)·ā′_t·g_t(z)f_t(y)=ā_φ(w)·(z₀y₁+z₁y₀). Dabei ist ā′_t≠0 der Vektor in A/e_j mit ℓ_t(z)≡g_t(z)·ā′_t modulo e_j, und ā_φ(w) ist das Bild von Σ_iφ(x_i)e_i für w=Σe_i⊗x_i. Die Y-Stellen am Punkt e_j fallen modulo e_j weg.
- Wäre p_λ ein Quadrat, so stünde links eine symmetrische Form vom Rang eins in (z,y). Also hat p_λ zwei verschiedene binäre Nullstellen, p_λ=g₁g₂. (Gegenprobe V5: In allen 54 Modellen ist p_λ eine der drei Formen z₀z₁, z₀(z₀+z₁), z₁(z₀+z₁).)
- Die Stellen mit χ=1 zerfallen in die Klassen g_t=g₁ und g_t=g₂. Für jede Klasse gilt Σ C_t(w)ā′_t=ā_φ(w). Die beiden Koordinatenzeilen von ā′ auf einer Klasse sind also linear unabhängig.

Daraus folgt: Die K₀-Zeilen spannen einen zweidimensionalen Raum auf. Bei u=2 ist also **U_r gleich dem Spann der K₀-Zeilen**, und jedes Element von U_r hat die Gestalt t↦χ_t·(n·N_t).

### 2.2 Der Test (hergeleitet)

Für ein Modell (T, Familie, Ebene N_j=0) existiert nach §1.4 genau eine Klasse Φ₉. Gesucht sind eine Quadrikklasse q₉ und ein n(z), so dass alle 45 Zielrichtungen im Spann der Produkte liegen, die die Grundgleichungen des Vorberichts und zusätzlich (Q1) bis (Q3) erfüllen. Wie im Vorbericht wird kein Faktor einzeln gewählt und kein Solver benutzt.

- **B*=27.** Dann ist P der ganze reine Potentialraum, und q₉ ist durch das Modell festgelegt: Es ist die eine Klasse in {q : q(p)∈T(p) für alle p} modulo P₁T. Zu testen sind nur die 64 Werte von n(z) modulo e_j.
- **B*=28.** Dann ist P eine Hyperebene des Potentialraums, die von reinen Tensoren aufgespannt wird. Die Klassen q₉ entsprechen den Funktionalen θ=(θ_p)_p mit θ_p∈V/T(p) und Kern P. Mit ν=#{p : θ_p≠0} und r′=Rang der θ_p modulo T_Σ=span_p T(p) ist die Bedingung ν=r′+1. Die Kandidaten werden modulo GL(H₀) aufgezählt, bei c=3 zusätzlich modulo der Verschiebungen des freien beweglichen Labels um H₀. Beides sind Symmetrien von (T,p). Bis auf Symmetrie sind es 544 Kandidaten bei c=4 und 4678 bei c=3.

Vollständigkeit der Aufzählung (Gegenprobe C): Die Summe der Bahnlängen der Vertreter ist 3 898 579 in beiden Tafeln. Eine unabhängige Zählung aller Funktionale mit ν=r′+1 gibt dieselbe Zahl.

### 2.3 Ergebnis (nachgerechnet, `src/qmerk.cpp`, Modus `u2`)

| Tafel | c | B* | Ebene | Modelle | Formklasse | Ergebnis |
|---|---|---:|---|---:|---|---|
| {8,5152,32768} | 3 | 27 | N₁=0 | 24 | erzwungen | **alle 24 fallen**: für kein n mehr als 43 von 45 Zielrichtungen |
| {32,1024,65536} | 4 | 28 | N₀=0 | 6 | 544 Kandidaten | je 227 Klassen bestehen |
| {16,512,32768} | 3 | 28 | N₀=0 | 24 | 4678 Kandidaten | je 3045 Klassen bestehen |

Bei der Tafel mit B*=27 erreichen 12 Modelle höchstens 43 und 12 Modelle höchstens 42 Zielrichtungen.

Gegenprobe B (Modus `u2free`): Lässt man den Wert der Form auf den χ=1-Typen frei, bestehen alle 24 Modelle der Tafel mit B*=27 wieder. Der Ausschluss kommt also aus dem gemeinsamen n(z), das heißt aus dem Dimensionspreis in U_r, und nicht aus (Q1) und (Q2) allein. In den beiden anderen Tafeln steigt die Zahl der bestehenden Klassen auf 337 und 3846.

**Folge für die Zeilen.** Im Fall dim K₀=1 bleiben für die vier u=2-Zeilen 30 Modelle in zwei Tafeln, beide mit B*=28. Bei den drei 15.10-Zeilen mit u=2 ist dim K₀=1 erzwungen (übernommen), dort ist das der ganze Rest. Die Listen der bestehenden Klassen erzeugt `qmerk u2` (Zeilen `S`). Im Ordner liegt nur ihre Prüfsumme.

## 3. u=3: ein Teil von H2

Dieselbe Rechnung trägt bei u=3 dort, wo U_r bekannt ist.

- Die 174 Modelle ohne Rang-eins-Transporter bestehen den Ebenentest für keine Ebene (übernommen, in Modus `base` nachgerechnet). In einem solchen Modell liegen die χ_tN_t in keiner Ebene, die drei K₀-Zeilen sind also unabhängig. Bei u=3 ist **U_r wieder der Spann der K₀-Zeilen** (hergeleitet).
- Dort ist σ=0 und u+σ−2=1: wieder genau eine neue Formklasse. n(z) läuft über alle 512 Werte in A⊗P₂(z).
- dim P=26. Für die sieben Tafeln mit B*=26 ist die Klasse erzwungen. Für die Tafel {32,1024,32768} mit B*=27 wird sie wie in §2.2 aufgezählt (2358 Kandidaten, Bahnsumme 289 854, mit der unabhängigen Zählung gleich).

**Nachgerechnet** (Modus `u3`):

| Tafel | B* | Modelle | höchste Zahl an Zielrichtungen | Ergebnis |
|---|---:|---:|---|---|
| {1137,2048,32912} | 26 | 24 | 42 (6), 43 (18) | alle fallen |
| {17,640,33824} | 26 | 24 | 42 | alle fallen |
| {25,9248,32768} | 26 | 24 | 42 | alle fallen |
| {32,8784,32768} | 26 | 24 | 44 | alle fallen |
| {585,2048,32912} | 26 | 24 | 42 (12), 43 (12) | alle fallen |
| {617,2048,32912} | 26 | 24 | 43 | alle fallen |
| {8800,1024,32768} | 26 | 24 | 43 (6), 44 (12), 45 (6) | 18 fallen, **6 bestehen**, jedes für genau ein n |
| {32,1024,32768} | 27 | 6 | | je 1958 von 2358 Klassen bestehen |

Die sechs bestehenden Modelle der Tafel {8800,1024,32768} haben die Familien (6,2,5), (6,3,4), (2,3,4), (2,6,1), (3,2,5) und (3,6,1).

Gegenprobe B (Modus `u3free`): Ohne das gemeinsame n(z) bestehen alle 168 Modelle mit erzwungener Klasse.

**Folge für die Zeilen.** Für 15.10 (3,1,2) und (3,2,1) bleiben im Fall dim K₀=1 von 228 Modellen 66:

- 6 Modelle der Tafel {8800,1024,32768} mit erzwungener Klasse und einem einzigen n;
- 6 Modelle der Tafel {32,1024,32768} mit Klassenregister;
- die 54 Modelle mit Rang-eins-Transporter. Sie sind bei u=3 nicht getestet, siehe §4.

## 4. Was offen bleibt

**H1′ (u=2, zwei Tafeln mit B*=28).** Der Test benutzt alles, was ein universeller Spanntest aus U_r ziehen kann: Der Annullator von Ziel+universellem Y-Spann ist genau 𝒵³ (hergeleitet aus Lemma B). Was er nicht sieht:

- die Farbstruktur der Y-Stellen. Von Hand skizziert und nicht nachgerechnet, daher **vermutet**: Bei ε=0 (15.9 (2,1,1) und 15.10 (2,2,0)) besteht Y aus 27 Graphpaaren. Jedes Paar hat ein Label ξ_k und eine binäre Farbe, und der Y-Anteil von 𝓡/Ziel ist ⊕_v π_v(z)·P^{(v)} mit P=⊕_v P^{(v)}. Eine Ω-Stelle mit χ=0 verlangt dann ℓ_t(v)²⊗η_t∈P^{(v)} für jede der drei binären Farben v. Das ist feiner als (Q2).
- die Vielfachheiten, also |Ω|=18+D und y=56−D, und die Schranken aus Lemma S.

Ein Programm, das die Zerlegung P=⊕P^{(v)} mitführt, wäre der nächste Schritt. Ich habe es nicht gebaut.

**H2′ (u=3 und u=4).**

- u=3, 54 Modelle mit Rang-eins-Transporter: Dort ist U_r der Spann der K₀-Zeilen (Dimension 2) plus eine unbekannte dritte Zeile f, und 𝒵/Λ(A⊗V) hat Dimension 2. Die Werte der Formen dürfen dann auch auf χ=0-Stellen ungleich null sein, nämlich m(z)·f_t. Der Test braucht hier eine Aufzählung der Merkmalsräume wie in `chatgpt-m15-theta-drei.md` §5. Nicht gebaut.
- u=4: U_r ist immer echt größer als der Spann der K₀-Zeilen, dim P=25, und es gibt 2+σ neue Formen. Nicht bearbeitet. Lemma P und Satz Z gelten.

**H3 (dim K₀≥2).** Unverändert offen. Lemma P und Satz Z gelten auch dort, denn sie benutzen den Sechserraum nicht. Die Folgerung P1 lautet dann B*≥29−u im jeweiligen Register.

**Beleggrenze.** Die Herleitungen in §1 und §2.1 hat niemand gegengelesen. Die Rechnung prüft weder die übernommenen Reduktionen noch Lemma P. Sie prüft, dass der Test folgerichtig gebaut ist (Gegenproben A bis C, §6). Die Symmetrie-Normalform der Kandidaten setzt voraus, dass T nur bewegliche Labels benutzt. Das Programm prüft das und bricht sonst ab.

Wege, die nicht trugen, stehen in `versuche/V-QM-q-merkmal-m15.md`.

## 5. Tafel der sieben Zeilen

| Profil | (u,dΩ,q) | B/ε | Ergebnis | Rest im Fall dim K₀=1 | sonst offen |
|---|---|---|---|---|---|
| 15.9 | (2,1,1) | 27/0 | offen | 30 Modelle in 2 Tafeln (B*=28), je mit Klassenregister | dim K₀=2 (H3) |
| 15.10 | (2,0,2) | 25/4 | offen | wie oben; dim K₀=1 ist erzwungen | |
| 15.10 | (2,1,1) | 26/2 | offen | wie oben | |
| 15.10 | (2,2,0) | 27/0 | offen | wie oben | |
| 15.10 | (3,1,2) | 25/2 | offen | 66 Modelle: 6 + 6 getestet und bestanden, 54 nicht getestet | dim K₀=2,3 (H3) |
| 15.10 | (3,2,1) | 26/0 | offen | wie (3,1,2) | wie (3,1,2) |
| 15.10 | (4,2,2) | 25/0 | offen | unverändert 228 Modelle | dim K₀=2,3,4 (H3) |

Gegenüber `chatgpt-m15-theta-vier.md`: bei u=2 von 54 auf 30 Modelle, bei u=3 von 228 auf 66.

## 6. Ordner, Gegenproben und Verbrauch

`fable-m15-q-merkmal/` enthält:

- `run.sh` (POSIX, `set -eu`, Arbeitsverzeichnis per `mktemp`, Python nur mit `-I`, Rückgabecode 0 nur bei vollem Abgleich);
- `src/qmerk.cpp` (der Test);
- `check/verify.py` (unabhängige Nachrechnung);
- `ref/` mit den Modellzeilen und den Referenzen;
- `lauf.txt` (Protokoll des Referenzlaufs) und eine README.

`ref/models.txt` enthält die 228 Überlebenden aus `chatgpt-m15-theta-vier/ref/c4.txt` und `c3.txt`, ohne die Stichprobenzeilen `R`.

Schritte von `run.sh`:

1. Übersetzen.
2. Modus `base`: Der Zielspanntest und die Ebenenmenge aller 228 Eingangszeilen werden mit eigenem Code nachgerechnet und mit den Eingangszeilen verglichen.
3. Modi `u2` und `u3`, parallel. Abgleich der Zusammenfassungen und der Prüfsummen der Klassenlisten.
4. Gegenprobe A im Hintergrund.
5. Gegenprobe B.
6. Gegenprobe C.

Gegenproben:

- **A, unabhängige Nachrechnung** (`check/verify.py`, kein gemeinsamer Code mit dem C++-Programm; rechte Faktoren auf einer Basis von X′ parametrisiert, Wert der Form als drei zusätzliche Unbekannte).
  - V1: Der Test nimmt stimmige Daten an. Die Nullform, Formen aus P₁T und alternierende Formen c×G_g bestehen für genau ein n, nämlich das vorhergesagte n=c·p_g (55 Formen an 5 Modellen). Diese Probe hat einen Fehler meiner ersten Fassung aufgedeckt, siehe `versuche/`.
  - V2: Alle 192 erzwungenen Klassen werden mit einem anderen Vertreter derselben Klasse nachgerechnet. Die Histogramme über n stimmen.
  - V3: 990 Stichproben aus den aufgezählten Klassen (jede 131.): θ passt zu q, die reine Dimension ist als Tensorrang 29−u, und die höchste Zahl an Zielrichtungen stimmt.
  - V4: Die Formel reine Dimension=B*−ν+r′ gegen den Tensorrang an 1500 zufälligen Funktionalen.
  - V5: Tafelstruktur. σ=1 genau bei den 54 Modellen mit Rang-eins-Transporter, und p_λ hat dort zwei verschiedene binäre Nullstellen.
  - V6: die Typformeln aus §1.5.
- **B, gelockerte Kopplung** (Modi `u2free`, `u3free`): Der Wert der Form auf χ=1-Typen bleibt frei. Die Zählung muss sich ändern, und jede erzwungene Klasse muss dann bestehen.
- **C, Bahnüberdeckung** (Modus `cover`): Summe der Bahnlängen der Vertreter gegen eine unabhängige Zählung, für alle drei aufgezählten Tafeln.

Laufzeit von `run.sh` auf 2 Kernen: 2 min 38 s Wandzeit, 3 min 0 s CPU. Der Referenzlauf ging unter dash, aus `/` gestartet, mit `PYTHONSAFEPATH=1` und auf zwei Kerne beschränkt, und endete mit Rückgabecode 0. Das Protokoll steht in `lauf.txt`.

Verbrauch: Subagenten 0, Fremdmodell-Anfragen 0. Geändert wurden nur dieser Bericht, der Ordner `fable-m15-q-merkmal/` und die Datei `versuche/V-QM-q-merkmal-m15.md`.
