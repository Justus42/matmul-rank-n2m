Außerhalb der Stufen, ungeprüft, kein Status.

# B₁₁: Mischrang-Folgeangriff, konstante Konik, Trägergrenze und freier Ergänzungskanal

**Stand 16.12.2026.** Folgearbeit zu `chatgpt-m10-12-quotientenangriff.md`. Fortgesetzt auf demselben festgehaltenen Repo-Lesestand `Justus42/matmul-rank-n2m`, [97b002c9dbfb0c215b8624998b5906a47a192bc1](https://github.com/Justus42/matmul-rank-n2m/tree/97b002c9dbfb0c215b8624998b5906a47a192bc1), anhand der im Gemini-Dossier enthaltenen Quellentexte. Keine Repo-Änderung, kein Lean-Lauf, keine neue Überprüfung des gesamten Astra-Berichts. Insbesondere #1418 noch als Prosavoraussetzung verwendet. Keine Einwirkung auf Stufe 17.

## 0. Ergebnis / Abbruchregel

Ziel war der Schluss Mischrang δ≤3 in B₁₁, der nach dem letzten Bericht dem geprüften Endsatz R(8)=40 widersprechen würde. **Diesen Schluss habe ich nicht bewiesen.** Der kleine Paarfehlerraum allein genügt dafür nachweislich nicht (explizites lineares Gegenmodell, §6; kein Brent-Gegenverfahren).

**Neue hergeleitete notwendige Bedingungen für Astras B₁₁-Rest (u=1,k=8,L_H=12, Charakteristik 2):**

1. Die beiden ersten Fehlererzeuger f,v liegen tatsächlich in HP₂, nicht nur in S=JP₁. Die freie Ergänzung G'P₁ kann somit keinen ersten Syzygiefehler tragen. Außerdem besitzen f,v in der reinen Polynompräsentation einen gemeinsamen quadratischen Faktor Q₂.
2. **Konstante Konik:** Die im Astra-Rest auftretende Quartik R=C₂Q₂ ist bis auf Skalierung die *einzige* quartische Annullatorrelation auf h∈W. Sie ist geometrisch quadratfrei; die beiden Koniken haben keine gemeinsame Komponente. Q₂ ist über dem Konstantenkörper definiert, bis auf Skalar. C₂ muss sich dagegen bewegen und kann keine konstante Gerade als Faktor haben. Insbesondere fallen sämtliche formal zulässigen Fälle mit wiederholtem Faktor oder konstanter C₂-Komponente.
3. **Trägergrenze:** Auf Ω außerhalb des Trägers des eindimensionalen Defektvektors v hat die vollständige Θ-Matrix auf J³₀ Rang höchstens eins. Deshalb ist |supp v|≥12 (≥13 falls der Außenrang null ist), obwohl der Astra-Rest insgesamt höchstens 15 Ω-Stellen hat. Der frühere reine h-Block-Rangtest alleine lieferte diese verschärfte Trägergrenze nicht.
4. **Freier-Kanal-Lemma:** Für B₁₁ sowie C₁₁, F₁₂, J₁₂ mit der jeweiligen freien Ergänzungspräsentation wird der gemeinsame Mischrang durch die *Kanalspanne* von projizierten Ω-Trägern und Syzygiefehlern kontrolliert. Für B₁₁ reicht ausschließlich die Kanalspanne von C∩F^Ω: Hat ihre Projektion in C/HP₃ nur einen freien Ergänzungskanal, folgt δ≤3, also Widerspruch. In jedem tatsächlichen B₁₁-Verfahren müssen mithin mindestens zwei unabhängige Ergänzungskanäle bereits in C∩F^Ω auftreten. Das ist der neue konkrete zentrale Test, der nicht aus der bloßen Dimension des Paarraums folgt.

**Neuheits-/Reichweitenvorbehalt.** Die Aussagen sind eigene Herleitungen aus den genannten Prosavorarbeiten; kein abschließender Neuheitsabgleich mit allen anderen Repo-Dateien. Die geometrische Verfeinerung und die Trägergrenze gelten für B₁₁ unter Astras Restnormalform; nicht ungeprüft auf A₁₀ oder alle m12-Profile übertragen.

**Abbruchregel:** Kein weiterer Versuch, aus rank(F)≤2 unmittelbar δ≤3 zu folgern. Das algebraische Hindernis ist konkret. Die aussichtsreiche neue Frage lautet, ob die folgende Kanalspanne wegen Koniken, kleinem Ω-Träger und Y-Auswertung nur ein-dimensional sein muss. Solange das fehlt, bleiben B₁₁ und die anderen Restprofile offen. Keine vollständige Entscheidung eines Ranges 50,55,60.

## 1. Notation und übernommene Eingänge

Arbeit über dem gemeinsamen bewegten Rahmen F=k(z), bei Bedarf mit Konstantenkörpererweiterung bzw. algebraischer Erweiterung **nach** Festlegung der Räume. Keine Differentiation im algebraischen Abschluss. In diesem B-Profil char F=2. Die letzte Darstellung ist eine lineare Algebra über F; für die Aussage „konstant“ gehen wir zum ursprünglichen bewegten Rahmen mit a(z)=(A+zB)/(A₀+zB₀) zurück, in dem a auf Y konstant ist. Auf Ω sind A,B unabhängig, also durchläuft a(z) eine projektive Gerade über dem Konstantenkörper.

Bezeichnungen wie in Astra §1–5:

- J=im Q, S=JP₁=K'=ker Γ, C=SP₁. dim J=11, dim S=21, dim C=34. Hier g=0,d=1,e=0,h*=1,n_H=4,s=1.
- H⊂J, W⊂H mit dim H=4, dim W=1. Fixiere h≠0 in W; H=hP₁⊕Fh'. Dabei P_d ist der Raum der ausgewerteten homogenen Formen von Grad d, 𝒫_d der formale Polynomraum in X₀,X₁,X₂. J_H=HP₁, S_H=HP₂, C_H=HP₃. Aus Astra-Rest: dim J_H=8, dim S_H=12.
- J³₀=ker[(j_i)↦Σ a_i j_i], dim J³₀=12; Z=Θ(J³₀) mit Θ(j)=Σ b_i j_i injektiv, Z⊂F^Ω und Z∩S=0.
- u=dim U=1, U=S∩F^Ω=Fv. v≠0; v und f sind hier *Stellenvektoren* in F^r, keine rechten Koeffizientenvektoren. Der erste Paarprojektionsraum 𝓛=Ff⊕Fv, f∉U. Wähle w mit (f,w) in 𝒟, wobei 𝒟={(l,n)∈S²:n_Y=b₀ l_Y}. Somit 𝒟=span{(f,w),(v,0),(0,v)}.
- I={ω∈Ω:h(ω)≠0}⊂supp v. Astra hat insbesondere D:H→F³ Rang zwei und eine Zerlegung der Koszul-Fehlermatrizen F(x),G(x) (F(x) jetzt erster Fehlervektor, nicht der Körper):

```
F(x)=fD(x)+vE(x),
G(x)=wD(x)+vB(x),
(a+Zb)^T(F(x)+ZG(x))=0  als Polynome in Z.              (1)
```

  D,E,B sind feste lineare Abbildungen. Aus Astra §3 gilt ker D⊂ker F⊂ker ψ, und F=G=0 auf ker D. Ferner (Astra (5)) ψ(x)=(π(x)+b₀x)|Ω und
```
π(a_i x)+a_iπ(x)+c_i x = F_{3−i}(x), i=1,2,
G_{3−i}(x)+b₀F_{3−i}(x)=c_iψ(x),
ψ(a_i h)=a_iψ(h)+F_{3−i}(h)+c_i h.
```

- Auf Y ist v=0, f∉U besitzt mindestens eine nichtverschwindende Y-Koordinate, und dort folgt a^T D=0 aus (1). Weil rank D=2, liegen alle Y-Stellen mit f≠0 auf genau einem normierten a-Punkt P_* (nicht notwendig nur eine Stelle). w_Y=b₀f_Y besitzt ebenfalls nur diesen a-Punkt als möglichen Y-Träger.
- Wähle x₁,x₂ mit D(x_i) unabhängig. Setze α_i=X^TD(x_i), β_i=X^TE(x_i). α₁,α₂ sind unabhängige Linearformen. Der Astra-Determinant C₂=α₁β₂+α₂β₁ ist nichtnull. Nicht verwechseln mit C=SP₁. Es gilt C₂(a)v=0 aus Astra (4).
- |Ω|=ρ+u+d_Ω+q≤12+1+1+1=15 aus den Restprofilbudgets.
- Nichtnull h∈W hat unabhängige kubische Monommultiplikate (K35c bzw. Wachstumslemma); jeder Nichtnullvektor in J unabhängige lineare Monommultiplikate. Auf H² ist (x,y)↦c₁x+c₂y injektiv.
- Die alte lineare Schnittrelation in J_H lautet L₀(a)h'=Q₀(a)h mit L₀ linear, Q₀ quadratisch, teilerfremd. Wir verwenden L₀,Q₀ für diese Polynome, um das Hilbertmaß L_H und die neue Quadrik Q₂ nicht damit zu verwechseln.

Diese Angaben stammen aus Astra #1418, §§1–5 (A10/A11), sowie Restprofile §§0,3,6.1. Die Schlussfolgerungen dieses Berichts beginnen in §2.

## 2. Die beiden Fehler sind rein: f,v∈S_H

Dieser Schritt macht den Rangtest auf dem reinen Polynomblock wesentlich konkreter.

### 2.1 Die formale Präsentation

Verwende nach Astra §5 die freie Darstellung der ersten drei Grade nach Abzug der alten Relation L₀h'=Q₀h: h↦L₀, h'↦Q₀ in einer gemeinsamen Polynomkomponente (Ideal I₀=(L₀,Q₀)), und drei freie Ergänzungskomponenten G' zum acht-dimensionalen J_H in J. In den Graden J,S,C entsprechen die reinen Komponenten I₀,grad3, I₀,grad4, I₀,grad5. Der Ergänzungsanteil ist G', G'⊗𝒫₁, G'⊗𝒫₂.

Begründung für die Gradverschiebung: In J steht hP₂+h'P₁, also nach der Einbettung L₀𝒫₂+Q₀𝒫₁=I₀,grad3; in S sind es L₀𝒫₃+Q₀𝒫₂=I₀,grad4; in C L₀𝒫₄+Q₀𝒫₃=I₀,grad5.

Nach Abzug der alten Vielfachen hat die reine formale Quelle in S Dimension 13, in C 19. Die einzige zusätzliche Relation in Grad S ist R∈I₀,grad4; in Grad C ist der zusätzliche Relationsraum exakt 𝒫₁R. Astra zeigt R=C₂Q₂ (bis auf Skalar), **rein** in der gemeinsamen Komponente. Damit

```
S_H ≅ I₀,grad4 / FR,     dim=12
C_H ≅ I₀,grad5 / 𝒫₁R,   dim=16
S = S_H ⊕ G'P₁,         dim=12+9
C = C_H ⊕ G'P₂,         dim=16+18.
```

Keine Relationsvielfache koppeln hier die reinen und freien Komponenten; dies wird entscheidend.

### 2.2 Projektion der Fehlerrelationen

Die beiden Identitäten a^TF(x_i)=0 geben α_i(a)f+β_i(a)v=0. Wähle formale Vertreter f~,v~ in Grad S. Nach Astra (9) und §5 gilt

```
α_i f~ + β_i v~ = λ_i R    (i=1,2),   λ_i∈𝒫₁.           (2)
```

Weil R rein ist, haben die beiden Gleichungen im freien Anteil rechte Seite null. Elimination mit C₂≠0 zeigt, dass die freien Anteile von f~ und v~ Null sind (der freie Polynommodul ist torsionsfrei). Folglich f,v∈S_H.

Auch im reinen Anteil liefert (2) durch Cramers Regel (in char 2):

```
f~ = (β₂ λ₁+β₁ λ₂) Q₂ =: Λ_f Q₂,
v~ = (α₂ λ₁+α₁ λ₂) Q₂ =: Λ_v Q₂,  Λ_f,Λ_v∈𝒫₂.          (3)
```

Die beiden Produkte gehören zu I₀,grad4, obwohl Q₂ oder Λ_f,Λ_v einzeln nicht in I₀ liegen müssen. Fordere nicht ohne Beweis, dass sie jeweils durch H-Auswertungen realisierbar sind. In der Darstellung ist insbesondere Λ_v(P_*)=0, denn P_* annihiliert die beiden α_i.

Damit besitzt 𝓛=Ff+Fv keine freie Komponente in S. Die zweite Paarprojektion enthält noch w, dessen Reinheit nicht bewiesen ist. Eine Gleichsetzung „alle Fehler rein“ mit „Mischrang null“ wäre auch im Fall w∈S_H falsch (siehe §6).

## 3. Neue geometrische Einschränkung: Q₂ ist konstant

### 3.1 Exakter quartischer Annullator

**Lemma.** Der Raum der homogenen Quartiken T mit T(a)h=0 ist exakt FR.

**Beweis.** In obiger Grad-C-Präsentation entspricht eine Quartik T auf h dem Polynom L₀T (Grad 5). T(a)h=0 genau dann, wenn L₀T=λR mit λ∈𝒫₁. L₀ kann R nicht teilen, denn sonst wäre R=L₀T₃ mit nichtnulliger Kubik T₃ und T₃(a)h=0 in Grad S. Widerspruch zur kubischen Unabhängigkeit von h∈W. Daher folgt aus L₀T=λR und L₀∤R, dass λ skalares Vielfaches von L₀ ist. Somit T skalares Vielfaches von R. Umgekehrt L₀R∈𝒫₁R, also R(a)h=0. □

Insbesondere dim hP₄=15−1=14. Das ist nicht bloß eine nominelle Faktorisierung im freien Modul, sondern eine tatsächliche punktweise Relation.

**Korollar (geometrische Quadratfreiheit).** R besitzt auch über dem algebraischen Abschluss keinen wiederholten irreduziblen Faktor: andernfalls hätte sein quadratfreier Anteil Grad höchstens drei und wäre auf dem Träger von h null, entgegen der kubischen (und niedrigeren) Unabhängigkeit. Folglich sind C₂,Q₂ je geometrisch quadratfrei und teilerfremd. Dies verbietet Doppelgeradentypen sowie eine gemeinsam enthaltene Gerade oder Konik.

### 3.2 Eine Y-reine Fünferfläche

Definiere j_*=C₂(a)h. Es gilt j_*∈J (weil hP₂⊂J), j_*≠0 (quadratische Unabhängigkeit von h). Auf Ω verschwindet j_*: I⊂supp v und C₂(a)v=0. Daher ist supp j_* in Y.

Nach dem Lemma ist für jede Quadrik T

```
T(a)j_*=0  ⇔  (TC₂)(a)h=0  ⇔  TC₂∈F C₂Q₂  ⇔  T∈FQ₂.
```

Die letzte Äquivalenz ist Polynomkürzung, nicht Kürzung von möglicherweise verschwindenden Stellenvektoren. Insbesondere dim j_*P₂=5.

**Satz (konstante Konik).** Q₂ kann nach Skalarmultiplikation mit Koeffizienten im Konstantenkörper gewählt werden.

**Beweis.** Der quadratische Annullator des Nichtnullvektors j_* ist genau der Kern der sechs Monomauswertungen an den a-Punkten im Träger von j_*. Diese liegen sämtlich in Y und sind daher im ursprünglichen bewegten Rahmen konstant. Die Auswertungsmatrix ist eine konstante Matrix, deren Rang über F gleich dem Rang über dem Konstantenkörper ist (ebenso nach algebraischer Erweiterung). Ihr Kern ist eindimensional; er besitzt also einen Erzeuger über dem Konstantenkörper. □

Geometrischer Zusatz: Ist Q₂ ein Geradenpaar, dann müssen beide Geraden jeweils mindestens zwei verschiedene Trägerpunkte von j_* außerhalb ihres Schnittpunkts besitzen. Sonst könnte man die andere Gerade mit einer abweichenden Linearform durch den höchstens einen Punkt multiplizieren und erhielte eine zweite unabhängige Annullatorquadrik. Insgesamt gibt es mindestens fünf verschiedene a-Punkte im Y-Träger. Eine Doppelgerade ist bereits ausgeschlossen.

### 3.3 C₂ ist tatsächlich bewegt und hat keine konstante Komponente

**Lemma.** C₂ besitzt keine konstante projektive Gerade als Faktor, auch nicht erst nach Erweiterung der Konstanten.

**Beweis.** Angenommen C₂=L_c L_m mit L_c konstant und linear; L_m ist eine nichtnullige Linearform über dem erweiterten Rahmen. Setze x=L_m(a)h∈H, x≠0 wegen der linearen Unabhängigkeit auf h. Auf Ω liegt sein Träger in L_c(a)=0, denn I⊂{C₂(a)=0}. Für jede solche Stelle ist in der gemeinsamen bewegten Darstellung L_c(A+zB)=0 als Identität; also L_c(A)=L_c(B)=0 und L_c(a)=L_c(b)=0. Weil a,b auf Ω unabhängig sind, ist dort die Normale a×b proportional zum festen Koeffizientenvektor von L_c. Folglich ist (c₁,c₂) auf dem Ω-Träger von x proportional zu einem festen Paar (das Paar ist nichtnullig, da sonst a,b abhängig wären). Eine nichttriviale konstante Linearkombination (s c₁+t c₂)x verschwindet auf ganz Ω, und auf Y ohnehin. Dies widerspricht der Injektivität von (x₁,x₂)↦c₁x₁+c₂x₂ auf H², da (sx,tx)≠0. □

Ist C₂ selbst eine konstante glatte Konik, kann kein Ω-Punkt von I auf ihr im bewegten Rahmen liegen: a(z) durchläuft eine ganze Gerade und eine glatte Konik enthält keine Gerade. I darf nicht leer sein, weil die gleiche c-Injektivität sonst h ausschlösse. Ist C₂ konstant und geometrisch zerlegbar, enthält es eine konstante Gerade; ebenfalls ausgeschlossen. C₂ ist daher tatsächlich bewegt. Beide Komponenten müssen sich bewegen, falls C₂ ein Geradenpaar ist.

**Ergebnis:** Die bisherige „zerfallende Quartik“ wird zu einem festen, geometrisch reduzierten Y-Konikfaktor und einem davon teilerfremden, bewegten Ω-Konikfaktor. Das ist eine exakte notwendige Bedingung, die keine obere Mischranggrenze alleine liefert. Sie lässt aber eine Suche oder ein algebraisches Argument auf einer wesentlich kleineren geometrischen Klasse zu.

## 4. Trägergrenze |supp v|≥12 durch die gesamte Θ-Matrix

Dies ist ein separater Angriff, nicht von der neuen Kenntnis der konstanten Konik abhängig.

### 4.1 Rückkehr außerhalb des Trägers von v

Sei ω∈Ω mit v(ω)=0. Aus (1) folgt dort als Polynomidentität

```
(f+Zw)(a+Zb)^T D=0.
```

Wäre (f,w) an dieser Stelle nicht gleichzeitig null, so würden sowohl a als auch b den zweidimensionalen Bildraum von D annihilieren. Das ist auf Ω unmöglich. Daher f=w=v=0 dort. Folglich verschwinden sämtliche F(x),G(x), für x∈H, und außerdem sämtliche vollständigen Brent-Fehlerpaare auf J³₀ an dieser Stelle (da sie in 𝒟 liegen).

Mit Astra (5) ergibt dies ψ(x)=0 für alle x∈H und die reine Rückkehr π(a_i x)=b_i x dort (Charakteristik 2, i=0 eingeschlossen). Wie bereits in Astra: ψ(a_i h)=0 und ψ(h)=0 erzwingen c_i h=0, also h=0 an der Stelle.

Für das verbleibende h' liefert die alte Relation L₀(a)h'=Q₀(a)h=0. Wende π auf die Relation in J an. Auf der rechten Seite sind alle Terme π(a_i a_j h)=b_i a_j h=0, denn a_j h∈H. Auf der linken Seite steht L₀(b)h'. Also gilt an jeder solchen Stelle mit h'≠0

```
L₀(a)=L₀(b)=0.                                        (4)
```

Die a,b spannen damit dieselbe feste zweidimensionale Vektorebene ker L₀ (für den betrachteten Rahmen), unabhängig von der Stelle.

### 4.2 Nicht nur die elf Normalenspalten, sondern alle zwölf Syzygien

Weil 3 dim J_H−dim S_H=3·8−12=12=dim J³₀, liegen **alle** Syzygien J³₀ bereits in J_H³. Für jedes j=(j_i)∈J³₀ schreibe in J_H=hP₂+h'P₁

```
j_i=Q_i(a)h+M_i(a)h',   Q_i∈𝒫₂, M_i∈𝒫₁.
```

Die formale Wahl ist nicht eindeutig, aber die folgende Auswertung auf ker L₀ ändert sich durch die alte Relation nicht.

An einer Ω-Stelle außerhalb supp v mit h'≠0 gilt h=0 und nach (4) a,b∈ker L₀. Außerdem π(j_i)=M_i(b)h' wegen der Rückkehr. Setze die Bilinearform

```
B_j(x,y)=Σ_i x_i M_i(y).
```

Die Syzygie und die zwei vollständigen Brent-Fehler (dort alle null) ergeben jeweils nach Kürzung von h'≠0

```
B_j(a,a)=0,
B_j(b,b)=0,
B_j(a,b)+B_j(b,a)=0.
```

Somit verschwindet die Quadrik B_j(x,x) identisch auf span(a,b)=ker L₀. Dies heißt, dass die Einschränkung von B_j auf diese feste Ebene alternierend ist, auch in Charakteristik 2. Auf einer zweidimensionalen Ebene bilden die alternierenden Bilinearformen einen eindimensionalen Raum. Wähle eine feste nichtnullige alternierende Form τ auf ker L₀. Sobald wenigstens eine Ω-Stelle außerhalb supp v mit h'≠0 existiert, gibt es daher für **jede** Syzygie j einen festen Skalar λ_j mit B_j|ker L₀=λ_j τ.

An sämtlichen betrachteten Außenstellen gilt somit

```
Θ(j)(ω)=h'(ω) B_j(b_ω,a_ω)
       =h'(ω) τ(b_ω,a_ω) λ_j.
```

Stellen mit h'=0 tragen ohnehin nur Nullzeilen. Die gesamte Θ-Auswertungsmatrix auf Ω\supp v besitzt folglich Rang höchstens eins. Falls es dort keine Stelle mit h'≠0 gibt, ist der Rang null. □

### 4.3 Trägerzählung

Z=Θ(J³₀) besitzt Dimension 12 und ist von S disjunkt; v∈S∩F^Ω ist nichtnull. Deshalb hat Z+Fv Dimension 13. Außerhalb supp v ist die zusätzliche v-Spalte null und die Θ-Matrix hat Rang ≤1. Durch Rangsubadditivität der Zeilenzerlegung ergibt sich

```
rank((Θ,v)|supp v) ≥ 13−1 =12,
|supp v| ≥12    (≥13, wenn der Außenrang null ist).        (T)
```

Wegen |Ω|≤15 gibt es höchstens drei Ω-Stellen außerhalb supp v. Das präzisiert die zu schließende Büschel-/Konikgeometrie: mindestens zwölf Stützstellen müssen im bewegten C₂-Teil liegen, und die dortige augmentierte Θ-Matrix hat Rang mindestens zwölf. Diese Aussage erfordert die gesamten Brent-Fehler auf J³₀, nicht bloß die lokalen Koszul-Fehler auf H. Sie verbietet einen großen Teil der formal denkbaren Aufteilungen zwischen den beiden Teilträgern; der verbleibende Typ wird noch nicht widerlegt.

## 5. Freier-Kanal-Lemma: gemeinsames Werkzeug für Mischrang

### 5.1 Spaltensicht des vorherigen Quotientenrangs

Für jedes Profil: Behalte die k=dim J_H rechten Koordinaten zu J_H=HP₁. In F^r spannen die projizierten ersten Störspalten S_H=HP₂. Schreibe

```
l_i(j)=b_i j−a_iπ(j),
n_i(j)=b_iπ(j),           j∈J_H, i=0,1,2.
```

Die Vorzeichen der dritten Störung sind für den Rang unerheblich. Brent liefert l_i(j),n_i(j)∈K'. Setze

```
β_H=dim[(S_H+span{l_i(j),n_i(j)})/S_H].
```

Dies ist die Zunahme *aller* Störspalten gegenüber der ersten reinen Störung. Nach dem vorigen Restriktionslemma:

```
R(k) ≤ 3k+L_H+β_H.
```

Für g=0 ist β_H=δ; allgemeiner ist β_H=δ+g−η mit genau den dort definierten Vertikal- und Mischrängen. Die notwendigen Budgets lassen sich dadurch gemeinsam ausdrücken:

| Profil | k,L_H | untere Schranke β_H |
|---|---|---:|
| B₁₁ (u=1, Astra-Rest) | 8,12 | 4 |
| C₁₁ | 9,14 | 4 |
| F₁₂ (Hilbert-Typ I) | 8,11 | 5 |
| F₁₂ (Hilbert-Typ II) | 9,14 | 4 |
| J₁₂ | 10,15 | 4 |

Bei k=9 Eingangslemma R(9)=45 in Lean-Erkundung, bei k=8 geprüfter Endsatz R(8)=40, bei k=10 lediglich R(10)≥49. E₁₂ hat dieselben notwendigen Budgets wie F₁₂ bei gleichen k,L_H; die freie Präsentation unten ist dort wegen e=1 jedoch nicht direkt gegeben.

### 5.2 Freie Fortsetzung und Kanäle

Setze G' als Komplement von J_H in J und G'' als Komplement von S in K' (dim G''=g). Vorausgesetzt:

```
S=S_H⊕G'P₁,
C=C_H⊕G'P₂⊕G''P₁  (direkt, freie formale Multiplikation),
C_H=HP₃.
```

Diese Voraussetzung gilt für B₁₁ im betrachteten Astra-Rest durch §2. Für C₁₁, F₁₂, J₁₂ folgt sie aus h*=e=0 (m12-Defektreduktion §6.3, Schlussabsatz und Homologierechnung §6.1), solange die betreffenden Profile angenommen werden:

- h*=0 ⇒ sämtliche linearen Syzygien von J liegen bereits auf J_H. Damit bleibt G'P₁ frei modulo HP₂.
- e=0 ⇒ ker(K'^3→C)=Δ(J³)⊂S³. Die quadratischen Relationen auf J entstehen durch lineare Vielfache der linearen Relationen; in diesen kommt G' nicht vor, abgesehen von den formalen Koszul-Tauschrelationen, die das Produktpolynom nicht ändern. G'P₂ ist damit frei modulo HP₃. Zusätzlich liefert der Komplementanteil G'' der Quelle K'^3 genau 3g neue freie Dimensionen zur Auswertung nach C (kein Kernvektor außerhalb S³). Dies beweist die behauptete Darstellung.

Schreibe 𝒵=K'/S_H≅G'⊗𝒫₁⊕G'', und 𝒲=C/C_H≅G'⊗𝒫₂⊕G''⊗𝒫₁. Multiplikation mit a_i wirkt auf diesen Quotienten (C_H enthält a_i S_H) durch formale Multiplikation mit X_i. G'' hat in 𝒵 den Formalgrad 0, G' den Formalgrad 1.

Ein **Kanalunterraum** ist ein Paar D'⊂G', D''⊂G''. Ausblenden dieses Paars bedeutet in 𝒵 Quotient nach D'⊗𝒫₁⊕D'', in 𝒲 nach D'⊗𝒫₂⊕D''⊗𝒫₁. Bezeichne die Quotienten 𝒵_D,𝒲_D. Diese Quotienten vertragen sich mit der Multiplikation; dies ist der Grund für die Forderung nach freien Kanälen und nicht nur einem Unterraum derselben Dimension.

### 5.3 Kanal-Lemma

**Satz.** Für ein solches Paar D',D'' gelte:

(i) Die beiden vollständigen Brent-Fehler auf allen Syzygien von J_H³ haben null Bild in 𝒵_D.

(ii) Die Projektion von C∩F^Ω in 𝒲_D ist null.

Dann

```
β_H ≤ 3 dim D' + dim D''.                             (Kanal)
```

**Beweis.** Nach (i) faktorisieren die l- und n-Abbildungen A*⊗J_H→𝒵_D durch die erste Auswertung μ:A*⊗J_H→S_H. Schreibe die dadurch wohldefinierten zwei linearen Abbildungen L,N:S_H→𝒵_D. Für j∈J_H, i,k gilt

```
a_k l_i(j)−a_i l_k(j)=(a_k b_i−a_i b_k)j,
a_k n_i(j)−a_i n_k(j)=(a_k b_i−a_i b_k)π(j).
```

Die rechten Seiten sind in C (siehe die linken Seiten) und verschwinden auf Y. Nach (ii) erhalten wir für beide Abbildungen T=L,N

```
X_k T(a_i j) = X_i T(a_k j)   in 𝒲_D.                  (5)
```

Wähle x∈H und j=a_t x∈J_H. Betrachte zunächst die Komponente G'/D'⊗𝒫₁ von T. Für festen Index t ergibt (5) X_k U_i=X_i U_k für U_i=T(a_i a_t x) dieser Komponente. Weil verschiedene X_i,X_k teilerfremd sind, müssen U_i=X_i u_t für ein konstantes u_t∈G'/D' gelten. Symmetrie in i,t (beide Auswertungen sind derselbe Stellenvektor) gibt X_i u_t=X_t u_i, also sämtliche u_t=0. Für die formal konstanten G''/D''-Komponenten ergeben die gleichen Identitäten unmittelbar U_i=0. Also T=0 auf allen Produkten a_i a_t x, die S_H=HP₂ aufspannen.

Beide Störbilder sind somit in der herausquotientierten Kanalsumme D'⊗𝒫₁⊕D''. Ihre gemeinsame Dimension modulo S_H ist höchstens 3dim D'+dim D''. □

Die Rechnung funktioniert in jeder Charakteristik, ohne eine Annahme gemeinsamer Invarianz von unbekannten Graphoperatoren. Sie benutzt die freien Folgeräume explizit.

### 5.4 Die konkrete B₁₁-Version: nur die Ω-Kanalspanne fehlt

Für B₁₁ ist G''=0, und wir wissen f,v∈S_H (§2). Sei

```
D_Ω ⊂ G'
```

der kleinste Kanalraum, für den das Bild von C∩F^Ω in C/C_H in D_Ω⊗𝒫₂ liegt. Praktisch: Schreibe die Projizierten als vektorwertige Quadriken und spanne alle ihre Koeffizientenvektoren in G' auf. Diese Definition ist unabhängig von der Wahl der Monombasis. D_Ω hängt von der Wahl des Komplements ab; wir brauchen nur einen günstigen, tatsächlich zulässigen Komplementrahmen.

Bedingung (ii) des Lemmas gilt mit D'=D_Ω per Definition. Für (i) reicht, weil f,v rein sind, die freie Komponente von w zu kontrollieren. Wähle eine nichtnullige Linearform ℓ, die P_* annulliert. Der Y-Träger von w liegt in P_*; folglich ℓ(a)w∈C∩F^Ω. Im freien Quotienten nach D_Ω lautet dies ℓ(X) w_free=0. Multiplikation mit einer nichtnulligen Linearform ist auf dem freien Polynommodul injektiv, also w_free=0 dort. Somit gilt auch (i).

Daraus folgt exakt

```
δ=β_H ≤ 3 dim D_Ω.                                    (6)
```

Mit dem bereits geprüften m8-Endsatz β_H≥4 ergibt sich

```
dim D_Ω ≥2                                             (B11-K)
```

in jedem tatsächlichen B₁₁-Verfahren im Astra-Rest, für jede zulässige freie Komplementwahl. Ein nachgewiesener einzelner Ω-Ergänzungskanal würde den Zweig abschließen. Der notwendige Test ist somit nicht mehr „beweise irgendwie δ≤3“, sondern der konkrete Koeffizientenrang der Ω-Abhängigkeiten in C modulo HP₃.

### 5.5 Transfer / Grenzen

Für C₁₁ sowie F₁₂ und J₁₂ kann man D',D'' als gemeinsame Koeffizientenspanne aus der Projektion von C∩F^Ω und derjenigen der tatsächlichen Syzygiefehler wählen. Dann greift das Kanal-Lemma ohne weiteren Invarianzschluss. Ein Widerspruch wäre (in den Typen mit β_H≥4) ein einziges freies G'-Ergänzungskanalpaar ohne freien G''-Anteil; für F₁₂-Typ I sogar jede Summe 3dim D'+dim D''≤4. Die B₁₁-spezifische Reduktion der zweiten Fehlerprojektion auf denselben Ω-Raum braucht den Y-Punktträger; sie ist bei C₁₁ nicht bereits bewiesen.

Bei E₁₂ (e=1) ist die Grad-2-Fortsetzung nicht einfach frei. Dort müsste der zusätzliche quadratische Relationsgenerator in den Quotienten aufgenommen und die Torsionsfreiheit erneut geprüft werden. Keine Übertragung von (Kanal) dorthin ohne diese Arbeit.

Beim größten Profil J₁₂ stehen g=2 und dim G'=2 zur Verfügung. β_H≥4 schließt etwa die gleichzeitige Beschränkung aller Fehler und Ω-Reste auf nur die zwei G''-Kanäle aus (Obergrenze 2), oder auf einen einzigen G'-Kanal ohne G'' (Obergrenze 3). Allgemein kann man das Verfahren als Suche nach einem kleinen *gemeinsamen Kanalraum* statt nach einzelnen invarianten T,N-Unterräumen verstehen.

## 6. Was an der ersten Strategie nicht trägt (exakte Negativkontrolle)

Man darf aus dem Rang 2 des ersten Fehlerraums und Rang 3 des Paarraums nicht rein linear-algebraisch folgern, der gesamte Mischrang sei ≤3. Die Fehler testen die Abbildungen nur auf dem Kern der ersten Auswertung, während die Abstiegsbedingung ihren Rang auch auf einem Komplement dieses Kerns misst.

Ein präzises Gegenmodell zum **bloßen Rangargument**, nicht zu einem Brent-Verfahren:

- 24-dimensionaler Definitionsraum, μ vom Rang12, Kern12; Ziel S=F₂²¹, S_H die ersten zwölf Koordinaten.
- erster und zweiter Fehler auf ker μ haben gemeinsam Rang3 und die erste Projektion Rang2, mit den ersten Erzeugern f,v∈S_H;
- l auf einem Komplement von ker μ sendet neun Basisvektoren unabhängig auf die neun freien Ergänzungskomponenten.
- β_H=9 statt ≤3, alle genannten bloßen Rangbudgets sind gleichzeitig erfüllt.

Die tatsächlichen a-/b-Multiplikationsidentitäten (5) werden nicht erfüllt bzw. nicht modelliert. Genau diese zusätzlichen Identitäten sind die neue Substanz des Kanal-Lemmas. Das Modell zeigt nicht die Realisierbarkeit eines B₁₁-Algorithmus.

### Reproduzierbare Kontrolle

Ich habe über F₂ die beiden kleinen formalen Torsionsfreiheitstests des Kanal-Lemmas und das Ranggegenmodell ausgeführt. Der symbolische Beweis in §5 gilt über jedem Körper; diese Rechnung ist nur eine unabhängige Kontrolle der kleinen Dimensionen, kein körperübergreifender experimenteller Beweis.

```python
from itertools import product
from collections import defaultdict

def gf2rank(rows):
    piv={}
    for x in rows:
        while x:
            p=x.bit_length()-1
            if p in piv:x^=piv[p]
            else:piv[p]=x;break
    return len(piv)

def exp(d):
    return [(i,j,d-i-j) for i in range(d+1)
            for j in range(d-i+1)]
def plus(x,i):
    return tuple(q+(i==k) for k,q in enumerate(x))

for d in [0,1]:
    p,q=exp(2),exp(d)
    ix={v:i for i,v in enumerate(product(p,q))}
    rows=[]
    for i,j,k in product(range(3),repeat=3):
        x=plus(plus((0,0,0),j),k)
        y=plus(plus((0,0,0),i),k)
        eq=defaultdict(int)
        for t in q:
            eq[plus(t,i)]^=1<<ix[x,t]
            eq[plus(t,j)]^=1<<ix[y,t]
        rows.extend(eq.values())
    print(d,len(ix),gf2rank(rows),len(ix)-gf2rank(rows))

basis=lambda i:1<<i
mu=[basis(i) if i<12 else 0 for i in range(24)]
ell=[basis(12+i) if i<9 else 0 for i in range(24)]
num=[0]*24
ell[12]=basis(0);num[12]=basis(12)
ell[13]=basis(1);num[14]=basis(1)
print(gf2rank(mu),gf2rank(ell[12:]),
      gf2rank([x|(y<<21) for x,y in zip(ell[12:],num[12:])]),
      gf2rank(mu+ell+num)-gf2rank(mu))
```

Ausgabe:

```
0 6 6 0
1 18 18 0
12 2 3 9
```

Die ersten beiden Zeilen geben (Formalgrad der Ziele, Unbekannte, Rang, Kern) an. Die letzte Zeile ist (μ-Rang, erster Fehlerrang, Paarfehlerrang, gesamter Mischrang).

## 7. Nächster konkreter Beweisauftrag / Abbruch

**Ein Hauptziel für B₁₁:** Unter den jetzt verschärften Restbedingungen beweise dim D_Ω≤1 (oder beweise auf anderem Weg β_H≤3). Für D_Ω benötigt man ausschließlich C∩F^Ω und die freie Präsentation C=C_H⊕G'P₂. Die Projektion ist durch Gauß-Elimination auf dem Y-Auswertungsblock rekonstruierbar: berechne den Kern der Auswertung C→F^Y und spanne die Koeffizienten seiner G'-Quadriken auf. Das ist ein 3×(bis zu 6·dim CΩ) Rangtest. Der neue notwendige Rang ist ≥2. Ein rein formaler Gegenbau mit Rang ≥2 muss die tatsächlichen Y-/Ω-Daten sowie die Brent-/Koszul-Bedingungen berücksichtigen, nicht nur die abstrakte Modulpräsentation.

Die geometrischen Bedingungen aus diesem Angriff, die dabei gemeinsam zu verwenden sind:

- R=C₂Q₂ ist der einzige quartische Annullator von h, quadratfrei.
- Q₂ ist eine konstante Konik mit mindestens fünf unabhängigen quadratischen Y-Auswertungen auf supp(C₂h).
- C₂ ist bewegt, besitzt keine konstante Komponente.
- supp v hat mindestens zwölf Ω-Stellen auf C₂, außer ihm trägt die gesamte Θ-Matrix höchstens Rang eins.
- f,v∈HP₂ und w_Y ist am einen Punkt P_* getragen.

Die Hoffnung ist, dass diese Bedingungen nicht nur die reinen H-Relationen, sondern auch die freien Ergänzungskanäle im Kern der Y-Auswertung zwingen. **Den dafür benötigten abschließenden Schluss auf einen einzigen Kanal habe ich nicht gefunden.** Es gibt keinen Beweis, dass D_Ω aus dem kleinen Fehlerraum folgt; insbesondere stammen Normalenvektoren aus CΩ und nicht nur aus dem eindimensionalen U. Das lineare Ranggegenmodell zeigt, weshalb eine weitere Runde ausschließlich an der alten δ-Rangzählung nicht genügt.

Für C₁₁/F₁₂/J₁₂ ist die allgemeinere Form (Kanal) der direkte Anschluss. Die E₁₂-Erweiterung zuerst um den einen e=1-Erzeuger korrigieren. Für A₁₀,L=18 hilft dieser Weg nicht, da bereits der Quotientenabstieg aus bekannten Gründen nicht funktionieren kann.

## 8. Quellen und Status

- Ausgangsbericht `chatgpt-m10-12-quotientenangriff.md`, §§1–2,6.
- [codex-astra-a10-a11.md](https://github.com/Justus42/matmul-rank-n2m/blob/97b002c9dbfb0c215b8624998b5906a47a192bc1/erkundung/char2-allgemein/codex-astra-a10-a11.md), insbesondere §§1–5 (Rundenstand #1418, noch nicht als gegengelesen unterstellt).
- [chatgpt-restprofile-9-11.md](https://github.com/Justus42/matmul-rank-n2m/blob/97b002c9dbfb0c215b8624998b5906a47a192bc1/erkundung/char2-allgemein/chatgpt-restprofile-9-11.md), §§0,3,6.1–2.
- [chatgpt-m12-defektreduktion.md](https://github.com/Justus42/matmul-rank-n2m/blob/97b002c9dbfb0c215b8624998b5906a47a192bc1/erkundung/chatgpt-m12-defektreduktion.md), Gradpräsentation und Homologielemmata §§6–7.
- [V-A10-A11-parameterbueschel.md](https://github.com/Justus42/matmul-rank-n2m/blob/97b002c9dbfb0c215b8624998b5906a47a192bc1/versuche/V-A10-A11-parameterbueschel.md), Warnung: ein Parameterbüschel liefert nicht automatisch eine einzige feste Normale. Kein solcher Schluss in §3–4 gemacht.

**Bilanz:** Der Folgeangriff liefert drei neue strukturelle Einschränkungen im B₁₁-Rest und ein kanalgerechtes gemeinsames Mischranglemma für mehrere positive Defektprofile. Kein vollständiger Profilabschluss, kein Lean-Beweis, keine neue Rangschranke; unabhängige Gegenlese empfohlen.
