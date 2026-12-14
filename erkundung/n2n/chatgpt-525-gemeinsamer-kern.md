Außerhalb der Stufen, ungeprüft, kein Status.

# 525: Gleichheit im Yang-Stern erzwingt generische Symmetrie

**Ergebnis zur Gegenlese (14.12.2026):** Ein vollständiger handschriftlicher Beweisvorschlag für
\[
 R_K(\langle5,2,5\rangle)\ge38\qquad\text{für jeden Körper }K.
\]
Mit der Hopcroft–Kerr-Obergrenze ergibt sich vorbehaltlich der Gegenlese das Intervall 38–40. Kein Anspruch auf den exakten Rang, auf Priorität oder auf einen formalisierten/geprüften Status.

Der Weg ist kürzer als der beauftragte Kurvenvergleich: Bei n=5 erzwingt r=37 Gleichheit in einer **präzisierten Sternabschätzung zu Yangs Lemma 13**. Dies liefert einen gemeinsamen eindimensionalen Kern aller vier F_i und damit bereits in *einer* Sicht die projektive Symmetrie am generischen inneren Punkt. Die Transposition bestätigt die gemeinsame Geometrie, wird für den Widerspruch jedoch nicht mehr benötigt. Die generische Ableitung aus Satz C des 424-Beweises schließt diese Symmetrie aus, weil der Raum der Quadriken Dimension 15 hat, der Ausgabekern aber nur 12. Es gibt keine Übertragung der 424-Fallliste oder ihrer Kurvengrade.

## 0. Lesestand, Quellen und Abgrenzung

Repository `Justus42/matmul-rank-n2m`, `main`, beim Abruf auf Commit [`2dcf30e693b8b8d43188fc83d7c1e9c65cdcb055`](https://github.com/Justus42/matmul-rank-n2m/commit/2dcf30e693b8b8d43188fc83d7c1e9c65cdcb055) fixiert. Nur gelesen; keine Repo-Änderung, kein Lean-Code, kein Lean-Lauf. Alle unten verwendeten Rechnungen sind symbolische Handrechnungen; es gab keine numerische Suche oder Programmausgabe.

Übernommene Grundlagen:

- Jason Yang, [arXiv:2609.14393v3](https://arxiv.org/html/2609.14393v3), insbesondere Satz 2, Lemma 6/Cor. 7, §4, Lemma 10–11, §4.2, Lemma 13–14. Die Aussage von Lemma 13 wird unten für d=4 eigenständig ausgerechnet; seine gedruckte Sternraumdefinition ist wörtlich gelesen mit der Alternierung unvereinbar. Wir benutzen einen korrekt definierten Sternraum und nicht diese fehlerhafte Formulierung.
- [ergebnisse/rang-444.md, §3](https://github.com/Justus42/matmul-rank-n2m/blob/2dcf30e693b8b8d43188fc83d7c1e9c65cdcb055/ergebnisse/rang-444.md), Positivkontrolle.
- [lean/YangBounds/Transponiert444.lean](https://github.com/Justus42/matmul-rank-n2m/blob/2dcf30e693b8b8d43188fc83d7c1e9c65cdcb055/lean/YangBounds/Transponiert444.lean): `transp`, `psi_transNF`, `eng_of_unterfallB`, `transponiertEng_of`, `Mrot_prowL`, `transN2_genAlgL`, `transponiertEng_genAlgL`.
- [lean/YangBounds/SatzF444.lean](https://github.com/Justus42/matmul-rank-n2m/blob/2dcf30e693b8b8d43188fc83d7c1e9c65cdcb055/lean/YangBounds/SatzF444.lean): `TransponiertEng`, `kubik_seite`, `satzF_kern`, `satzF`.
- Zusätzlich wegen der unerwartet erzwungenen Symmetrie: [SatzC444Kern.lean](https://github.com/Justus42/matmul-rank-n2m/blob/2dcf30e693b8b8d43188fc83d7c1e9c65cdcb055/lean/YangBounds/SatzC444Kern.lean), `satzC_kern` und die vorangestellte Beschreibung der Ableitungs- und Quadrikenmethode; [SatzC444Generisch.lean](https://github.com/Justus42/matmul-rank-n2m/blob/2dcf30e693b8b8d43188fc83d7c1e9c65cdcb055/lean/YangBounds/SatzC444Generisch.lean), `satzC_generisch`. Die unten verwendete 5-dimensionale Version wird vollständig neu hergeleitet, nicht als bereits formalisierter Satz zitiert.

## 1. Normalform am gemeinsamen generischen inneren Punkt

Angenommen, eine Zerlegung mit r=37 existiert über K. Schreibe
\[
 AB=\sum_{t=1}^{37}\alpha_t(A)\beta_t(B)C_t,
 \qquad W(c)=\sum_t c_t C_t.
\]
Yang Satz 2 schließt kürzere Zerlegungen über jedem Körper aus. Deshalb sind alle drei Faktoren jedes Summanden nicht null. W ist surjektiv (die Einheitsmatrizen sind Produkte), also hat sein Kern Dimension 12.

Arbeite zunächst über F=K(z), z transzendent, und gegebenenfalls für die Normalform über dessen algebraischem Abschluss. Mit Zeilenvektor p=(1,z) und Spaltenvektor v=(-z,1)^T gilt pv=0. Sei X=Y=F^5 (zwei verschiedene äußere Räume). Definiere lineare Auswertungen in F^37
\[
 a(x)_t=\alpha_t(xp),\quad b(y)_t=\beta_t(vy^T),\quad
 \Psi(x,y)=a(x)\odot b(y),
\]
wobei ⊙ koordinatenweise Multiplikation bezeichnet. Setze \(P=\langle\Psi(X,Y)\rangle\subseteq\ker W\). Wegen der Brent-Identität gilt allgemeiner für jede innere Zeile q und Spalte w
\[
 W\big((\alpha_t(xq)\beta_t(wy^T))_t\big)=(qw)xy^T.\tag{D}
\]
Insbesondere WΨ=0.

### 1.1 Starke Normalisierung auf beiden Seiten

Yang Lemma 6 (bzw. Cor. 7) liefert für generisches p:
\[
 x\ne0,\ B\ne0\quad\Longrightarrow\quad
 (\alpha_t(xp)\beta_t(B))_t\ne0.\tag{SN-L}
\]
Diese Aussage gilt auch über dem algebraischen Abschluss von F. Zur Rechtfertigung gerade des gemeinsamen generischen Punktes: Für jeden möglichen nichtleeren Träger I der Folge (β_t(B))_t eines nichtnull B muss die auf I eingeschränkte Abbildung x↦(α_t(xp))_{t∈I} für wenigstens eine innere Zeile p injektiv sein. Wähle p mit pB≠0 und benutze (D) bzw. AB=x(pB). Damit ist wenigstens ein maximaler Minor der betreffenden Matrix ein nichtnull homogenes Polynom in den beiden inneren Koordinaten (mit Koeffizienten in K). Es bleibt nach p=(1,z) ungleich null. Nur endlich viele Träger sind möglich; das Argument gilt für Träger über beliebiger Erweiterung. So gilt die Injektivität gleichzeitig für alle relevanten I. Dies ist Yangs Trägerargument in diesem affinen Chart.

Analog an der transponierten Zerlegung erhält man
\[
 y\ne0,\ A\ne0\quad\Longrightarrow\quad
 (\alpha_t(A)\beta_t(vy^T))_t\ne0.\tag{SN-R}
\]
Hier parametrisiert v=(-z,1)^T die generische innere Richtung der Transposition: die Koordinatentransformation ist invertierbar, daher bleiben die entsprechenden homogenen Minoren ebenfalls nichtnull. Keine Unabhängigkeit von p und v wird behauptet oder benötigt.

Für jedes t sind a_t und b_t als Linearformen auf X bzw. Y nicht null: sonst wären bei transzendentem z beide Spalten-/Zeilenkoeffizienten der ursprünglichen Form null. Da F unendlich ist, kann man x_0∈X und y_0∈Y so wählen, dass a(x_0)_t≠0 und b(y_0)_t≠0 für alle t, und beide unabhängig zu Basen x_0,...,x_4 und y_0,...,y_4 ergänzen. Alle diese Wahlen sind bereits über F möglich. SN-L und SN-R bleiben unter äußeren Basiswechseln erhalten. Insbesondere a,b sind injektiv und Ψ ist nonsingulär im Sinne: Ψ(x,y)=0 impliziert x=0 oder y=0.

### 1.2 Explizite Basiswechsel und Termidentität (Transpositionskontrolle)

Seien S,R die Matrizen der beiden äußeren Basen (als Spalten) und
\[
 T^{-1}=\begin{pmatrix}1&z\\0&1\end{pmatrix},\qquad
 T=\begin{pmatrix}1&-z\\0&1\end{pmatrix}.
\]
Setze A_alt=S A_neu T^{-1}, B_alt=T B_neu R^T. Die neuen Faktoren sind
\[
 \alpha'_t(A)=\alpha_t(SAT^{-1}),\quad
 \beta'_t(B)=\beta_t(TBR^T),\quad
 C'_t=S^{-1}C_t R^{-T}.
\]
Ihre Korrektheit folgt durch Einsetzen, da die beiden inneren Matrizen sich aufheben. Erste Spalte links und zweite Zeile rechts geben genau a(Su), b(Rw) in denselben 37 Koordinaten. Alle genannten Basiswechsel dürfen gleichzeitig erfolgen. Weitere äußere Wechsel auf der transponierten linken Seite ändern nur die Wahl der y-Basis, nicht den inneren Punkt.

Setze M=[[0,1],[-1,0]]. Die gedrehte Transposition der normalisierten Zerlegung lautet wie in `Transponiert444.transp`:
\[
 \alpha_t^\tau(A)=\beta'_t(MA^T),\quad
 \beta_t^\tau(B)=\alpha'_t(B^TM^{-1}),\quad C_t^\tau=(C'_t)^T.
\]
Bei A=u e_0^T, B=e_1w^T ist der erste Faktor −b(Ru)_t, der zweite a(Sw)_t. Somit
\[
 \Psi^\tau(u,w)=-\Psi(Sw,Ru).\tag{T}
\]
Das Vorzeichen ist auch in Charakteristik 2 zulässig. Keine Umnummerierung der Summanden, kein neues r-dimensionales Koordinatensystem und keine Symmetrie der ursprünglichen Zerlegung angenommen. P und sein transponiertes Gegenstück sind derselbe Teilraum der Produktkoordinaten (bis auf das harmlose Gesamtvorzeichen); die Ausgabeabbildung wird nur durch äußere Isomorphismen und Transposition geändert, also bleibt ihr Kern gleich.

## 2. Rangbudget für 525 (eigene Herleitung)

Wir rechnen in den ursprünglichen äußeren Koordinaten mit der Basis x_i; dies entspricht exakt Yangs normalisierter Rechnung, weil W nur um einen Ausgabeisomorphismus verändert würde. Identifiziere U mit Y. Definiere
\[
 f_i(y)=\Psi(x_i,y),\quad J=f_0(Y),\quad Q=\ker W/J,\quad F_i=f_i\bmod J\quad(1\le i\le4).
\]
Es gilt dim U=5, dim J=5, dim Q=7. Setze L(y_1,...,y_4)=Σ_i F_i(y_i), und H(C)_i=Σ_j F_j(c_ij) für alternierende 4×4-Matrizen C mit Einträgen in U. Alternierend bedeutet c_ii=0, c_ji=−c_ij, auch in Charakteristik 2. Schreibe l=rk L, h=rk H und ρ=max_γ rk(Σ_i γ_i F_i). Dann
\[
 \dim P=5+l,\quad l\le7.
\]
Yang Lemma 10 / Gl. (1) gibt 20+h≤l+28, also
\[
 h-l\le8.\tag{1}
\]
Lemma 11 gibt h≥3l/2 (wird später nicht benötigt). Lemma 14 gibt ρ≥4. Kurz unabhängig: Wähle vier Produktkoordinaten, auf die J surjektiv projiziert. Es existiert eine nichtnull Linearkombination x der fünf x_i, deren a(x) dort verschwindet. f_x ist injektiv nach SN-L, also hat f_x(Y) Dimension 5 und verschwindet auf diesen vier Koordinaten. Daher hat J+f_x(Y) Dimension mindestens 9. Modulo J liefert f_x eine Linearkombination der F_i vom Rang mindestens 4.

### 2.1 Präzise Sternabschätzung und ihr Gleichheitsfall

Wähle die Basis x_1,...,x_4 so, dass rk F_1=ρ (unabhängig von x_0). Dies geht über F selbst: ein maximaler nichtnull Minor des generischen F_γ bleibt bei geeigneter γ∈F^4 ungleich null, da F unendlich ist. Die Ränge von L und H bleiben invariant; für H ist dies der Kongruenzwechsel alternierender Matrizen. Alternativ kann man die folgenden Rechnungen direkt in dieser Basis beginnen und Yangs Gl. (1) dort erneut anwenden.

Seien I=im F_1, N=ker F_1 und π:Q→Q/I. Betrachte den Sternraum Γ, bei dem ausschließlich die Einträge in Zeile oder Spalte 1 frei sein dürfen (also drei unabhängige U-Einträge u_2,u_3,u_4). Dann
\[
 H(\Gamma)=\{(F_2u_2+F_3u_3+F_4u_4,-F_1u_2,-F_1u_3,-F_1u_4):u_j\in U\}.
\]
Die Projektion auf die letzten drei Koordinaten hat Rang 3ρ. Ihr Kern innerhalb H(Γ) ist genau der Raum der Tupel (s,0,0,0) mit s∈F_2(N)+F_3(N)+F_4(N). Setze
\[
 \delta=\dim(F_2(N)+F_3(N)+F_4(N)).
\]
Damit folgt die **exakte** Gleichung
\[
 \dim H(\Gamma)=3\rho+\delta.\tag{2}
\]
Projiziere H auf die letzten drei Koordinaten modulo I. Das Bild ist genau die alternierende Augmentation \(\bar H\) der Abbildung \(\bar L=(\pi F_2,\pi F_3,\pi F_4)\) auf U^3. Die Sterneinträge verschwinden; die übrigen drei alternierenden Einträge sind frei. Insbesondere ist H(Γ) im Kern dieser Projektion. Es gilt rk \(\bar L\)=l−ρ und nach Lemma 11 für d=3 rk \(\bar H\)≥l−ρ.

Hier ist auch ein direktes Handargument für die letzte Abschätzung: Für alternierende 3×3-Matrizen C,C' mit oberen Einträgen (a,b,c) und (d,e,f) ist die Abbildung
\[
 (C,C')\mapsto(C_{1,:}+C'_{2,:},C_{2,:}+C'_{3,:})
 =((-d,a,b+f),(-a-e,-f,c))
\]
bijektiv auf (U^3)^2 (man löst sukzessive nach d,a,f,c,b,e auf). Wendet man auf beide Zeilen \(\bar L\) an, erhält man alle Paare aus im \(\bar L\), als lineares Bild zweier Kopien von im \(\bar H\). Daher 2 rk \(\bar H\)≥2 rk \(\bar L\). Das gilt in jeder Charakteristik.

Rang-Nullität der Projektion auf den letzten drei Quotientenkoordinaten liefert nun
\[
 h\ge\dim H(\Gamma)+\operatorname{rk}\bar H\ge3\rho+\delta+l-\rho
 =l+2\rho+\delta.\tag{3}
\]
Das ist Yangs Lemma 13 für n=5, mit dem explizit behaltenen Zusatz δ. Wichtig: Die bloße publizierte Ungleichung reicht zwar für das Rangbudget, nicht für die Gleichheitsinformation δ=0 ohne diesen Beweis.

### 2.2 Alle durch diese Abschätzungen verbleibenden Zahlenprofile

Aus (1), (3), ρ≥4 und δ≥0 folgt
\[
 8\ge h-l\ge2\rho+\delta\ge8.
\]
Erst **jetzt** dürfen wir Gleichheit folgern:
\[
 \rho=4,\quad\delta=0,\quad h=l+8,\quad 4\le l\le7.\tag{4}
\]
Insbesondere dim N=1, F_j(N)=0 für alle j. Also ist N der gemeinsame Kern, nicht nur der Kern einer maximalrangigen Kombination. Auch rk \(\bar H\)=l−4 und der Kern der Projektion im Bild H ist genau H(Γ). Yangs weitere Bedingung h≥ceil(3l/2) streicht keinen dieser Fälle.

| ρ | l | h | dim P | dim N | rk L̄ = rk H̄ |
|---:|---:|---:|---:|---:|---:|
| 4 | 4 | 12 | 9 | 1 | 0 |
| 4 | 5 | 13 | 10 | 1 | 1 |
| 4 | 6 | 14 | 11 | 1 | 2 |
| 4 | 7 | 15 | 12 | 1 | 3 |

Die Tabelle nennt notwendige Zahlenprofile, **keine Realisierbarkeitsaussagen**. Zusätzlich müssen jeweils die Gleichheitsbedingungen der Sternprojektion und die gemeinsamen Kernbedingungen gelten. Eine Gesamtklassifikation ist nicht nötig; der nachfolgende Ausschluss nutzt ausschließlich diese gemeinsamen Konsequenzen. Insbesondere wird nicht unterstellt, dass eine beliebige Familie von F_i mit den Zahlen der Tabelle von einer Matrixmultiplikationszerlegung stammt.

## 3. Gemeinsame Geometrie und 424-Positivkontrolle

### 3.1 Was bei 424 die zweite Sicht tatsächlich leistet (übernommen)

Für r=25 erzwingt der 424-Beweis nach Ausschluss der symmetrischen Alternative und des Unterfalls A den Unterfall B im Profil (5,8). Auf der ersten Seite erhält man dort einen engen Paarraum: Es gibt u_1 unabhängig von u_0=e_0 mit
\[
 \dim(\Psi(u_0,Y)+\Psi(u_1,Y))\le5.
\]
Dies ist die Voraussetzung, die `kubik_of_unterfallB` / `kubik_seite` in die kubische Parametrisierung der b_t übersetzt. Die zusätzliche Bedingung aus der **zweiten** Sicht ist `TransponiertEng`, in der Prosa (B3′): Es existieren w_0,w_1 unabhängig, b_t(w_0)≠0 für alle t, mit
\[
 \dim(\Psi(X,w_0)+\Psi(X,w_1))\le5.
\]
Die zweite Parametrisierung betrifft dadurch die a_t am *selben* inneren Punkt. `transponiertEng_of` leitet dies aus dem normalisierten, gedreht transponierten Verfahren ab, `transN2_genAlgL` stellt die starke Normalisierung dort sicher; `psi_transNF` identifiziert die Auswertungen. `satzF_kern` benutzt beide kubischen Parametrisierungen sowie mindestens 11 verschiedene projektive Paarpunkte: Zwei rationale Abbildungen mit Graden ≤3 haben bei nichtidentischer Komposition höchstens 10 Fixpunkte; andernfalls sind die Abbildungen invers und linear gebrochen, woraus Symmetrie folgt. Diese Bedingung ist nicht bereits die einseitige enge Paarbedingung. Die 424-Quelle verwendet außerdem einen eigenen Nachweis der vielen Punkte. Nichts davon wird für 525 vorausgesetzt.

### 3.2 525: Der gemeinsame Kern ist stärker als ein enges Paar

Wähle als Prüfprofil zunächst (ρ,l,h)=(4,7,15), das größte P zulässt. Die Herleitung gilt unverändert auch für die drei kleineren l.

Sei 0≠y_*∈N. Dann f_i(y_*)∈J für alle i, auch i=0. SN-L besagt, dass x↦Ψ(x,y_*) injektiv ist. Da X und J beide Dimension 5 haben, folgt
\[
 \Psi(X,y_*)=J=\Psi(x_0,Y).\tag{5}
\]
Die rechte Seite ist von vollem Koordinatenträger: Für jedes t ist a(x_0)_t≠0 und die Linearform b_t nichtnull. Deshalb ist auch b(y_*)_t≠0 für jedes t (andernfalls hätte die linke Seite in dieser Koordinate stets null). Gleichung (5) identifiziert also zwei fünfdimensionale Teilräume, die beide durch invertierbare Diagonalskalierung aus den Auswertungsräumen a(X), b(Y) entstehen.

Noch expliziter: Weil y↦Ψ(x_0,y) und x↦Ψ(x,y_*) Isomorphismen auf J sind, existiert ein eindeutiger linearer Isomorphismus E:X→Y mit
\[
 a(x_0)_t b(E x)_t=b(y_*)_t a(x)_t\quad(\forall x,t).
\]
Setze μ_t=b(y_*)_t/a(x_0)_t≠0. Dann
\[
 b(E x)_t=\mu_t a(x)_t.\tag{S}
\]
Insbesondere E x_0=y_*.

Alle diese Objekte liegen über F=K(z): N ist der Kern einer Matrix über F, J und P sind über F definiert, y_* kann über F gewählt werden, E entsteht durch lineare Inversion über F. Falls die Rangrechnung zunächst über dem algebraischen Abschluss erfolgt, ändern sich die Ränge von Matrizen über F beim Körperwechsel nicht. Es wird keine Differenzierbarkeit einer Wahl über einem inseparablen algebraischen Abschluss vorausgesetzt.

### 3.3 Abgleich mit der Transposition

Wende §2 auf die normalisierte Transposition aus §1.2 an. Ihr L-Rang l^τ ist l, weil P^τ=P und dim J^τ=5. Folglich ρ^τ=4, h^τ=l+8, und sie erzwingt analog ein x_*≠0 mit
\[
 \Psi(x_*,Y)=\Psi(X,y_0).
\]
Dies identifiziert die beiden einseitigen Gleichheitsstrukturen in denselben Produktkoordinaten. Konkret stimmen sie mit (S) überein: x_*=E^{-1}y_0 erfüllt die Gleichung wegen der Kommutativität der koordinatenweisen Multiplikation. Die Projektivkorrespondenz ist also gegenseitig invers. Weder muss noch darf man E=Id oder α_t=β_t annehmen.

**Reichweite des gemeinsamen Blicks:** Eine bloße Tabelle unabhängiger Rangzahlen würde (5) nicht liefern. Die gemeinsame Inzidenz (5) folgt aus der präzisierten einseitigen Stern-Gleichheit und aus der konkreten Produktform von Ψ. Der transponierte Gleichheitsfall liefert hier keine weitere logisch unabhängige Voraussetzung mehr. Damit entfällt der ursprünglich geplante 424-artige zweite Kurvenvergleich. Das ist eine Verstärkung, keine Behauptung, dass man eine zusätzliche transpositionsspezifische Barriere gefunden hätte.

## 4. Generische Symmetrie ist unmöglich (eigene 5-dimensionale Herleitung nach Satz C)

Dies ist der entscheidende Abschluss. Wir benutzen wieder die **ursprünglichen**, z-unabhängigen Koeffizienten α_t, β_t, C_t der hypothetischen Zerlegung. Die Abhängigkeit von z steckt nur in p,v,E,μ. Sei D=d/dz die formale Ableitung auf F=K(z), in beliebiger Charakteristik. Für konstante äußere Basisvektoren x,y (oder allgemein x,y∈K^5) setze
\[
 \dot a(x)_t=\alpha_t(xDp),\qquad \dot b(y)_t=\beta_t((Dv)y^T).
\]
Hier Dp=(0,1), Dv=(-1,0)^T, daher (Dp)v=1, p(Dv)=-1. Aus (D) erhält man für alle x,y∈F^5 (die Punkte sind hier nur Argumente von linearen Abbildungen, keine Ableitung ihrer Koordinaten):
\[
 W(a(x)\odot b(y))=0,\quad
 W(\dot a(x)\odot b(y))=xy^T,\quad
 W(a(x)\odot\dot b(y))=-xy^T.\tag{6}
\]

### 4.1 Die polare Rückkehridentität

Differenziere (S) für einen konstanten äußeren Vektor x:
\[
 \dot b(E x)+b((DE)x)=(D\mu)\odot a(x)+\mu\odot\dot a(x).
\]
Multipliziere koordinatenweise mit a(y), wende W an. Links ergibt (6) den Wert −y(Ex)^T; der zweite Term links verschwindet. Rechts gilt für den letzten Term mittels (S) und (6):
\[
 W(a(y)\odot\mu\odot\dot a(x))
 =W(b(Ey)\odot\dot a(x))=x(Ey)^T.
\]
Somit folgt die Identität
\[
 \boxed{W((D\mu)\odot a(x)\odot a(y))
 =-\big[y(Ex)^T+x(Ey)^T\big].}\tag{7}
\]
Es reicht, (7) für die konstanten Standardbasisvektoren zu haben; beide Seiten sind F-bilinear, deshalb gilt sie als Identität der Bilinearformen auch über F. Man differenziert dabei ausdrücklich nicht die nachträglich eingesetzten Koeffizienten einer Quadrik. Keine Division durch 2.

### 4.2 Eine nichtnull Quadrik ist durch das Rangbudget erzwungen

Bezeichne den Koeffizientenvektor der Linearform a_t mit A_t∈F^5, also a(x)_t=A_t^Tx. Der Raum der homogenen quadratischen Polynome q in fünf Variablen hat Dimension 15 (auch in Charakteristik 2: fünf Quadrate, zehn gemischte Monome). Betrachte die F-lineare Abbildung
\[
 q\longmapsto (\mu_t q(A_t))_{t=1}^{37}.
\]
Jedes Monom wird auf einen Vektor a(e_i)⊙b(Ee_j) in P abgebildet, da (S) gilt. Also liegt ihr Bild in P⊆ker W und hat Dimension höchstens 5+l≤12. Folglich ist der Kern mindestens 3-dimensional (genauer mindestens 10−l).

Wähle ein nichtnull q im Kern. Wegen μ_t≠0 gilt
\[
 q(A_t)=0\quad\text{für alle }t.\tag{8}
\]
Schreibe q(X)=Σ_{i≤j} Q_ij X_iX_j mit einer oberen Dreiecksmatrix Q (Einträge unterhalb der Diagonalen null). Diese Darstellung ist in jeder Charakteristik eindeutig.

### 4.3 Die Rückkehridentität schließt jede solche Quadrik aus

Multipliziere die koordinatenweise Nullfolge (8) mit Dμ und wende W an. Mit (7) für x=e_i,y=e_j ergibt sich
\[
 \begin{aligned}
 0&=\sum_{i\le j}Q_{ij} W((D\mu)\odot a(e_i)\odot a(e_j))\\
 &=-\sum_{i\le j}Q_{ij}(e_j e_i^T+e_i e_j^T)E^T\\
 &=-(Q+Q^T)E^T.
 \end{aligned}
\]
Da E invertierbar ist, gilt Q+Q^T=0. Weil Q oberdreieckig ist, verschwinden insbesondere sämtliche Q_ij mit i<j.

- **Charakteristik ungleich 2:** Auch die Diagonale verschwindet unmittelbar; q=0.
- **Charakteristik 2:** q(X)=Σ_i Q_ii X_i². Dieses Polynom ist als Funktion additiv und erfüllt q(cX)=c²q(X). Da a:X→F^37 injektiv ist, spannen die Koeffizientenvektoren A_t den ganzen Raum F^5 auf. Aus (8) folgt deshalb für jede Linearkombination x=Σ_t c_t A_t, dass q(x)=Σ_t c_t²q(A_t)=0. Insbesondere q(e_i)=Q_ii=0 für alle i. Auch hier q=0. Kein Perfektheitsargument, keine Quadratwurzel, keine Division durch 2.

Beide Fälle widersprechen der Wahl von q≠0 als Polynom. Damit ist (S) am generischen Punkt ausgeschlossen.

## 5. Schluss und genaue Reichweite

Die Annahme r=37 erzwingt durch die Rangabschätzung (3) und das Yang-Budget (1) einen gemeinsamen eindimensionalen Kern N. Daraus folgt (S), was durch (7)–(8) unmöglich ist. Unter Verwendung von Yangs bereits bewiesener Schranke gegen r<37 ergibt sich als **Beweisvorschlag über jedem Körper**:
\[
 \boxed{R_K(\langle5,2,5\rangle)\ge38.}
\]
Der Ausschluss umfasst alle vier in §2.2 verbleibenden Zahlenprofile, da keiner der Schritte eine spezielle Wahl von l außer l≤7 benötigt. Insbesondere wurde die Abbruchregel eingehalten: keine Gesamtklassifikation, keine Suche nach 38–40-Produkte-Verfahren, kein Angriff auf andere Formate. Es gibt keine Gegenzeugen zu abgeschwächten Rangbedingungen, weil die präzise Sternabschätzung den gewünschten Widerspruch bereits ermöglicht; es wird kein abstraktes Rangmodell als Zerlegung ausgegeben.

**Was neu hergeleitet ist:** (2) und (3) mit dem Zusatz δ; erzwungene Gleichheit und der gemeinsame Kern für d=4; der daraus konstruierte rationale Isomorphismus E; die fünf-dimensionale Fassung der Ableitungs-/Quadrikenrechnung. Die Methode der Ableitung selbst stammt aus Satz C des 424-Beweises. Die gleichzeitige Normalisierung und Transpositionsidentifikation wurden explizit in den 525-Koordinaten nachgerechnet. Eine neue transpositionsspezifische Kurvenschranke ist nicht behauptet.

**Offene Schritte / Gegenleseauftrag an Claude:** Keine im Text identifizierte mathematische Restlücke, aber unabhängige Prüfung ist ausstehend. Insbesondere prüfen:

1. Die Abbildung des Sternraumes in §2.1: exakter Rang 3ρ+δ, Projektion modulo im F_1, und d=3-Skew-Untergrenze. Hier sitzt der neue Hebel; wäre diese Ungleichung falsch, bräche der ganze Schluss.
2. Die Gültigkeit von Yangs Gl. (1) mit der konkret gewählten Basis und über F bzw. seinem algebraischen Abschluss. Es wird nicht angenommen, dass die ursprüngliche gedruckte Sternraumdefinition wörtlich richtig ist.
3. Rationalität der Konstruktion von E und μ: gemeinsamer Kern bereits über K(z), keine Ableitung einer nur über dessen algebraischem Abschluss gefundenen Lösung.
4. Die Vorzeichen in (6) und (7) und die Identifikation des quadratischen Koeffizientenvektors mit der oberen Dreiecksmatrix; in Charakteristik 2 muss der Spann der A_t benutzt werden, nicht die bloße Polarform.
5. Erst danach eine etwaige Formalisierung, Prioritätssuche und Statusentscheidung; keine davon ist Teil dieses Auftrags.
