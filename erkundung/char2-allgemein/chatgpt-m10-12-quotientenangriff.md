Außerhalb der Stufen, ungeprüft, kein Status.

# Gemeinsamer Quotientenangriff für ⟨3,2,m⟩, m = 10, 11, 12

**Übergabe an Justus / Gemini / Claude — 16.12.2026.** Lesestand: `Justus42/matmul-rank-n2m`, main, [97b002c9dbfb0c215b8624998b5906a47a192bc1](https://github.com/Justus42/matmul-rank-n2m/tree/97b002c9dbfb0c215b8624998b5906a47a192bc1). Nur gelesen. Keine Repo-Änderung, kein Lean-Lauf, keine Änderung an Stufe 17. Alle folgenden neuen Prosaaussagen benötigen eine unabhängige Gegenlesung. Das Ergebnis R(9)=45 liegt laut Repo in Lean in der Erkundung vor; ich benutze es ausdrücklich als Eingangslemma, nicht als bereits registrierte Aussage.

## 0. Ergebnis und Abbruchregel

**Auftrag.** Entwickle einen gemeinsamen Angriff auf die hypothetischen Verfahren mit 49, 54, 59 Produkten durch Restriktion auf neun Spalten. Insbesondere nicht lediglich verschiedene alte lokale A-Fälle erneut aufzählen.

**Ergebnis.** Kein vollständiger Beweis von R(10)=50, R(11)=55 oder R(12)=60. Der naive direkte Quotientenabstieg hat eine echte algebraische Grenze. Ich erhalte aber ein exaktes Abstiegs- und Mischrang-Lemma für **alle** Profile (auch g>0), eine Klassifikation der möglichen schiefen Quotienten in der A-Familie für drei kleine Breiten und zusätzliche notwendige Kopplungsbudgets für mehrere andere Profile:

1. Für ein kritisches Verfahren der Länge 5m−1 muss jeder j-dimensionale rechte Quotient (j=m−9) höchstens 2j−1 Störraumdimensionen vernichten. Der tatsächliche Rangverlust ist exakt 3j plus dieser Störraumdimension. Es gibt keine Annahme der Tensoradditivität.
2. **A₁₀, L=18:** Kein einziger rechter eindimensionaler Quotient kann unter 45 Produkte kommen, selbst wenn man die Ergänzungslinie schief wählt. Die alte Rechnung für die kanonische Linie ist also nicht bloß eine Folge einer schlechten Koordinatenwahl. Für L=17 kommt nur die kanonische Ergänzungslinie infrage. Das schließt keinen der beiden A₁₀-Zweige als Verfahren aus.
3. **A₁₁:** Bei vollem rationalem Rang der gemischten Relationsmatrix kann ausschließlich der kanonische Ergänzungsraum einen Abstieg unter 45 ermöglichen; folglich ist der direkte Abstieg bei L=18 auch dort unmöglich. Bei Rangdefekt werden die verbleibenden schiefen Quotienten durch eine zusätzliche konstante Relationsbedingung scharf eingeschränkt.
4. **A₁₂, B₁₂:** Unter vollem rationalem Ergänzungsrang gibt es neben dem kanonischen Quotienten nur einen eng klassifizierten Sondertyp: eine vollständige symmetrische Dreierfaser in den H-Koordinaten. Im Frobenius-A₁₂-Zweig wird sogar dieser ausgeschlossen. Bei B₁₂ (vier H-Kanäle) gibt es genau einen Kandidaten für einen Abstieg, die zur reinen Diagonalrelation komplementäre Dreierfaser. Er muss von mindestens einem der beiden Störoperatoren gemischt werden.
5. **B₁₁ im neuen Astra-Rest** (k_H=8,L=12): Projektion auf HP₁ erzwingt Mischrang ≥4. Für jede reine Ergänzungsebene erzwingt die darunterliegende R(9)-Schranke Mischrang ≥3. Für **C₁₁** (k_H=9,L=14,g=1) erzwingt dieselbe Rechnung Mischrang ≥3+η, mit η einem expliziten Vertikaldefekt. Für **J₁₂** (k_H=10,L=15,g=2) ergibt sie Mischrang ≥2+η und eine stärkere Prolongationsbarriere für vollständig transversale Quotienten. Die beiden Hilbert-Typen von E₁₂/F₁₂ ergeben mindestens 5 bzw. 4 als Mischrang, solange die genannten Typen vorausgesetzt werden.

**Abbruchregel eingehalten:** Wo das exakte Kriterium nicht greifen kann, verlasse ich die naive Abstiegsidee (kein unbegründetes Invarianzlemma). Wo ein Mischrang von unten erzwungen wird, ist der Beweis des widersprechenden oberen Budgets eine neue, konkret lokalisierte Aufgabe. Ich habe keinen solchen Widerspruch behauptet. Weiterarbeiten nur an dieser Kopplungsaufgabe oder mit einem strukturell anderen Angriff (etwa Austausch der produktförmigen Generatoren nach Restriktion). Kein Zeitbudget in die erschöpfende Suche nach schiefen Quotienten in den nachweislich leeren Klassen investieren.

Neuheitsvorbehalt: Die kanonische Brücke und der Mischrang bei g=0 stehen bereits in AF §7 (unten). Das Kernkriterium, seine hier hergeleitete Verallgemeinerung auf g>0, die Prolongationsschranken für beliebige Quotienten und die Anwendungen auf die zusätzlichen Typen sind die eigentlichen Inhalte dieses Angriffs. Keine abschließende Suche nach äquivalenten Aussagen im gesamten Repo oder in der Literatur.

## 1. Exaktes direktes Restriktionslemma (jedes Profil)

Sei F ein Körper, A=F³, U=F^m der rechte Koeffizientenraum, E=A⊗U. Verwende den üblichen bewegten Rahmen, soweit später Profilinformationen eingesetzt werden; das Lemma selbst braucht ihn nicht.

Ein Produktterm hat linke Zeilen (a,b), rechte Zeilen (p,q). Der Koeffizientenvektor der bilinearen Form ist

```
w = (a⊗p, a⊗q, b⊗p, b⊗q) ∈ E⁴.
ν(w) = (a⊗q, b⊗q−a⊗p, −b⊗p) ∈ E³.
D = ker ν = {(v,0,0,v): v∈E}.
M = span{w_t : t=1,…,r};  B = ν(M).
```

Brent ist exakt die Inklusion D⊆M. Bei kritischer Länge r=5m−1 und bekannter Untergrenze r müssen die w_t unabhängig sein: sonst könnte eine Basis der Produktzeilen bereits alle Ausgabekoeffizienten darstellen. Insbesondere dim M=r, dim B=r−3m=2m−1.

Sei G⊆U ein beliebiger Unterraum, dim G=j (hier vor allem j=1,2,3). Setze E_G=A⊗G. Die Projektion π:U→U/G induziert Π:E→A⊗(U/G) und blockweise Projektionen. Sie bedeutet eine gültige Einschränkung des rechten Inputs (auf den Annihilator von G im Inputraum) und der entsprechenden Ausgabe. Die Produktform eines projizierten Terms bleibt erhalten oder wird null.

Definiere den **Störverlust**

```
d_G := dim(B ∩ E_G³).
```

Nicht mit dem Repo-Defekt d verwechseln.

**Lemma 1 (exakt).** Die projizierten Produktzeilen spannen einen Raum der Dimension

```
dim Π⁴(M) = r − 3j − d_G = 3(m−j)+(2m−1−d_G).
```

Folglich R_F(⟨3,2,m−j⟩) ≤ r−3j−d_G.

**Beweis.** Π und ν kommutieren blockweise. Der projizierte Produktzeilenraum enthält die gesamte Zieldiagonale D' der Dimension 3(m−j), weil D⊂M und Π⁴(D)=D'. Sein Bild unter ν ist Π³(B) mit Dimension dim B−d_G. Sein Kern unter ν ist daher genau D'. Rang-Nullität gibt die Gleichheit. Aus den projizierten Produktzeilen lässt sich eine Basis wählen, die die Zieldiagonale enthält *in ihrer Spanne*, nicht notwendigerweise als Teilmenge. Lineare Darstellung ihrer Standardvektoren liefert die neuen Ausgabeformen. □

**Korollar 1.** Für j=m−9 ist, soweit R_F(9)=45 als Eingangslemma benutzt werden darf,

```
d_G ≤ 2j−1       für JEDES G⊆U mit dim G=j.             (Q9)
```

Denn d_G≥2j ergäbe R_F(9)≤44. Im Detail:

| m | kritische Länge | j | notwendiger Störverlust für Widerspruch | in jedem tatsächlichen kritischen Verfahren erlaubt |
|---|---:|---:|---:|---:|
| 10 | 49 | 1 | ≥2 | ≤1 |
| 11 | 54 | 2 | ≥4 | ≤3 |
| 12 | 59 | 3 | ≥6 | ≤5 |

Für Zielbreite m' mit bekannter unterer Schranke b(m') ganz allgemein

```
d_G ≤ r−3j−b(m'),  j=m−m'.                            (Qall)
```

Für m'=8,9 gilt nach den jeweiligen Endresultaten b=5m' (9 derzeit Erkundung). Für m'=10,11 dürfen wir zurzeit nur b=5m'−1 verwenden. Dies ist ein rein notwendiger Test für ein hypothetisches Verfahren. Eine bloße obere Schranke für d_G kann das Verfahren nicht ausschließen; sie kann einen vorgeschlagenen Abstieg widerlegen.

## 2. Erweiterung des Mischrang-Lemmas auf g>0

Setze V₁=pr₁(B), also den Raum der ersten Störzeilen a⊗q. Im bewegten Rahmen ist dim V₁=dim S=2m−1−g: dies ist der Rang derselben Auswertungsmatrix, deren Spalten die a_i q_j und damit S=JP₁ aufspannen.

Definiere den **vertikalen Störraum**

```
V_vert = {(l,n)∈E² : (0,l,n)∈B},   dim V_vert=g.
K_G = V₁ ∩ E_G,   η_G=dim(V_vert ∩ E_G²).
F_G = Π²(V_vert) ⊆ (E/E_G)²,      dim F_G=g−η_G.
```

Wähle zu z∈K_G irgendeinen Lift (z,l,n)∈B. Die Klasse [(Πl,Πn)] modulo F_G hängt nicht vom Lift ab. Dies definiert den linearen Mischoperator

```
D_G: K_G → (E/E_G)²/F_G,
δ_G := rank D_G.
```

**Lemma 2.** Es gilt exakt

```
d_G = dim K_G − δ_G + η_G.                             (M)
dim Π³(B) = dim Π(V₁) + δ_G + g − η_G.
R_F(m−j) ≤ 3(m−j)+dim Π(V₁)+δ_G+g−η_G.                (M')
```

**Beweis.** Die Projektion der eingeschränkten Störung B∩E_G³ auf den ersten Block hat Kern isomorph zu V_vert∩E_G². Das Bild ist exakt ker D_G: Ein Lift zu z∈K_G lässt sich genau dann durch einen vertikalen Vektor korrigieren, sodass seine verbleibenden zwei Blöcke in E_G liegen, wenn seine projizierte Klasse modulo F_G null ist. Dies liefert (M), und Lemma 1 liefert (M'). □

Insbesondere bei g=0 ist B der Graph (z,Tz,Nz) zweier linearer Abbildungen von V₁ nach E. In den A-/d=0-Normalformen landen diese in V₁; das wird **hier nicht** für d>0 vorausgesetzt. Es ergibt sich

```
δ_G = rank([ΠT; ΠN]|K_G).
```

Das ist genau AF §7, Gleichungen (35)–(37). Die Ersetzung eines Graphen durch einen Lift modulo F_G ist der zusätzliche Schritt für g>0. Eine Rechnung, die bei g>0 ohne diesen Schritt T,N als eindeutige Operatoren behandelt, ist unzulässig.

**Konkreter Gegenlese-/Rechentest:** Man benötigt nur die Störzeilenmatrix, eine Basis von G, Projektion Π, die Basis des vertikalen Kerns und die Rangberechnungen in (M). Alternativ direkt d_G=dim B−rank Π³(B). Die zwei Rechnungen müssen identisch sein. Kein vollständiger Ausbau der Ausgaben γ nötig.

## 3. Gemeinsamer Prolongationsfilter für beliebige rechte Quotienten

### 3.1 H-Projektion ohne Annahme d=0

Identifiziere den rechten Koeffizientenraum U mit J* über die injektive Q-Auswertung der rechten q-Eingaben. Setze k=dim HP₁, B_H=H*. Der Multiplikationspfeil A*⊗H→J, (λ,h)↦λ(a)h, hat Bild HP₁. Sein dualer Pfeil ist

```
χ : U → A⊗B_H,   rank χ=k,  G₀=ker χ, dim G₀=m−k.
```

Für jede q-Zeile gilt χ(q_t)=a_t⊗h_t, mit h_t der H-Auswertungszeile. Daher liegt das Bild von V₁ unter id_A⊗χ in SymInv²(A)⊗B_H, wobei SymInv²(A) die unter Vertauschung der ersten beiden Faktoren invarianten Tensoren bezeichnet. Diese Definition ist in Charakteristik 2 wichtig: es handelt sich nicht um das durch Antisymmetrisierung identifizierte symmetrische Quotientenprodukt. Die Formalkoeffizienten aus H⊗𝒫₂ paaren damit durch ihre sechs unabhängigen Koeffizienten; keine Division durch zwei.

Der Bildrang ist genau L=dim HP₂ (dieselben Spalten a_i a_j h). Für einen beliebigen j-Quotienten G setze

```
U_H=χ(G), t=dim U_H≤j, D=G∩G₀, dim D=j−t.
U_H^(1) = (A⊗U_H) ∩ (SymInv²(A)⊗B_H).
r_D = rank der Einschränkung von V₁^⊥ auf A⊗D.
```

Der Annihilator V₁^⊥ wird hier als Raum linearer Funktionale auf E verstanden. Dann ist dim(V₁∩(A⊗D))=3 dim D−r_D. Die Projektion von K_G=V₁∩(A⊗G) landet in U_H^(1), ihr Kern ist genau V₁∩(A⊗D). Also

```
dim K_G ≤ 3(j−t)−r_D+dim U_H^(1).                      (P)
```

Diese Aussage gilt auch bei g,d,e>0. Sie benutzt die Symmetrie des **ersten** Störblocks; keine Normalform der p-Zeilen. Die Verwendung von (P) in Verbindung mit (M) ist insbesondere bei den noch offenen positiven Defektprofilen legitim.

### 3.2 Kleines Prolongationslemma (eigener Prosabeweis)

Sei B ein beliebiger Koeffizientenraum und U_H⊂A⊗B, dim U_H=t≤3. Dann

```
dim U_H^(1) ≤ t(t+1)/2.                                (P2)
```

Für t=1,2,3 ist Gleichheit nur möglich, wenn U_H=A_t⊗Fb für einen t-dimensionalen Unterraum A_t⊆A und ein b≠0 in B. In diesem Fall gilt tatsächlich Gleichheit und U_H^(1)=SymInv²(A_t)⊗Fb.

**Beweis.** Für f∈A* sei c_f:U_H→B die Kontraktion. Wähle f₁ mit maximalem Rang, mindestens 1 für t>0. Ergänze zur Basis f₁,f₂,f₃, wobei f₂ auf ker c_f₁ eine nichtverschwindende Kontraktion hat, sofern dieser Kern nicht null ist. Das ist möglich, weil alle drei Koordinaten gemeinsam einen Tensor trennen. Setze U_1=U_H, U_2={u:c_f₁u=0}, U_3={u:c_f₁u=c_f₂u=0}.

Ein Element z von U_H^(1) hat seine drei ersten Kontraktionszeilen in U_H. Sind die ersten i−1 Zeilen null, zwingt die Symmetrie auch die entsprechenden Spalten auf null; seine i-te Zeile liegt daher in U_i. Die sukzessiven Zeilenabbildungen geben dim U_H^(1)≤dim U_1+dim U_2+dim U_3. Diese Summe ist höchstens t+max(t−1,0)+max(t−2,0), also t(t+1)/2.

Für Gleichheit bei t≥2 muss schon der maximal mögliche Rang von c_f gleich 1 sein. Der lineare Raum {c_f:f∈A*} besteht damit ausschließlich aus Abbildungen vom Rang ≤1. Ein solcher Raum besitzt entweder eine gemeinsame Bildlinie oder eine gemeinsame Kernhyperebene: zwei Rang-eins-Abbildungen mit unterschiedlichen Bildlinien müssen dieselbe Kernhyperebene besitzen, denn andernfalls hätte ihre Summe Rang zwei. Jede weitere nichtnullige Abbildung muss mit beiden verträglich sein, also die gleiche Kernhyperebene besitzen, sofern nicht alle Bilder ohnehin in einer Linie liegen. Die gemeinsame Kernhyperebene wäre bei t≥2 nichtnullig, widerspricht aber dem gemeinsamen Trennen aller Kontraktionen. Folglich liegen alle Bilder in Fb. Somit U_H⊆A⊗Fb und U_H=A_t⊗Fb. Für t=1 folgt dieselbe Form direkt: ein nichtnulliges z im Prolongationsraum, dessen Zeilen alle proportional zu u∈U_H sind, ist von der Form a⊗u; Symmetrie erzwingt u=a⊗b bis auf einen Skalar. Schließlich ist im behaupteten Gleichheitsfall die symmetrische Prolongation offensichtlich von Dimension t(t+1)/2, auch in Charakteristik 2. □

### 3.3 Konsequenz: ein einheitlicher notwendiger Filter

Aus (M),(P),(P2):

```
d_G ≤ g + 3(j−t)−r_D+t(t+1)/2.                         (F)
```

Schärfer ersetzt man g durch η_G und zieht δ_G ab. Damit ein direkter Abstiegswiderspruch nach m'=9 überhaupt möglich sein kann, muss die rechte Seite mindestens 2j erreichen. Die Tabelle gibt dafür das maximal zulässige r_D (noch ohne den unbekannten δ_G, und mit η_G≤g) an:

| j | t=0 | t=1 | t=2 | t=3 |
|---:|---:|---:|---:|---:|
| 1 | 1+g | g−1 | – | – |
| 2 | 2+g | g | g−1 | – |
| 3 | 3+g | 1+g | g | g |

Negative Zahlen bedeuten: unmöglich. Insbesondere für jedes g=0-Profil sind vollständig transversale Quotienten (t=j) bei m=10,11 ungeeignet, unabhängig von d oder der Art der Relationen. Bei m=12, g=0, t=j=3 muss Gleichheit in (P2) eintreten, δ_G=0 gelten sowie die ganze symmetrische Faser in V₁ auf den Quotienten liftbar sein. Dies ist wesentlich mehr als ein numerischer Dimensionstest.

Die Tabelle klassifiziert **Abstiegswege**, nicht die Restprofile selbst.

## 4. Ausführung im A-Profil für m=10,11,12

Verwende AF §0–3. Hier g=d=e=s=0, n_H=3, h*=m−8. Die dort für 9–11 bewiesene formale Präsentation gilt durch dieselbe Dimensionsrechnung für m=12 im A-Profil der m12-Defektreduktion: bei d=0 ist HP₁=H⊕a₁H⊕a₂H, k=9. Es gilt

```
U ≅ (A⊗B_H) ⊕ G₀,   dim G₀=j=m−9;
V₁ ⊆ (SymInv²(A)⊗B_H) ⊕ (A⊗G₀),   dim V₁=2m−1.
```

Der Raum wird in dieser Quelle durch die j+1 quadratischen/gemischten Relationen R_i=(F_i,−ℓ_i) annihiliert. Das folgt direkt durch Transposition der Auswertung (H⊗𝒫₂)⊕(J/HP₁⊗𝒫₁)→S. L=18 in char≠2, in char 2 zusätzlich Möglichkeit L=17. Bei L=17 entsteht genau eine reine Relation F₀=(X₀²,X₁²,X₂²), ℓ₀=0; bei L=18 keine reine Relation. Die übrigen ℓ_i bilden j bzw. j+1 konstant unabhängige Elemente von A*⊗G₀*. Die Verlängerung der Relationsrechnung bis zum Grad drei (e=0) wird für unsere neue Prolongationsrechnung nicht benötigt.

Für D⊆G₀ ist daher

```
r_D=dim span{ ℓ_i|D } ⊆ A*⊗D*.
```

Dabei heißt ℓ|D die Einschränkung des G₀*-Arguments, nicht die Auswertung bei einem a-Punkt.

**Lemma 3.** Hat die gemischte Matrix ℓ(X) vollen rationalen Zeilenrang j über F(X₀,X₁,X₂), so gilt r_D≥dim D für jeden D⊆G₀.

**Beweis.** Die ℓ_i(X) spannen über dem Funktionenkörper den ganzen dualen Ergänzungsraum. Ihre Einschränkungen auf D spannen daher D* über diesem Körper. Ihre konstante F-lineare Spanne als Linearformen hat mindestens dieselbe Dimension. □

Somit (P),(P2) im vollen rationalen Rang:

```
dim K_G ≤ 2(j−t)+t(t+1)/2.
```

Für t=1,2 verliert diese Schranke gegenüber 2j jeweils eine Dimension; bei t=3 ist sie gleich 2j (nur m12). Für t=0 ist G=G₀ und exakt

```
dim K_G₀ = 2m−1−L
          = 2j    (L=17),
          = 2j−1  (L=18).
```

Insbesondere ergibt die kanonische Restriktion die bekannte Schranke R(9)≤27+L+δ_G₀; AF §7.1. Die Frage ist, ob ein schiefer G den L=18-Verlust umgehen kann.

### 4.1 A₁₀: vollständige Barriere gegen schiefe Quotienten

j=1. Für t=0 ist G=G₀, und dim K_G=L-unabhängig nach obiger Formel bestimmt. Für t=1 gilt D=0 und dim K_G≤1. Da g=0 ist auch d_G≤dim K_G≤1.

- **L=18:** Der kanonische Quotient hat K_G-Dimension 1, und jeder andere maximal 1. Also d_G≤1 für *sämtliche* Linien G. Die Methode der Projektion und anschließenden Auswahl einer Basis vorhandener Produktzeilen kann niemals ein Verfahren für m=9 mit weniger als 45 Produkten ergeben. Dies gilt unabhängig davon, ob die ℓ_i normalisiert, welche Rohgeraden in Ω vorhanden oder welche T,N realisiert sind.
- **L=17:** Ausschließlich G₀ hat die benötigte K_G-Dimension 2. Der Abstieg wäre exakt äquivalent zu δ_G₀=0, also zur gemeinsamen Invarianz dieser Ebene unter beiden Störoperatoren. Das ist AF (38); neu ist, dass keine andere Linie diese Bedingung umgehen kann.

**Konsequenz für den Arbeitsplan:** Die bereits laufenden L=18-Z7-/Dreipunkt-/Basispunkt-Angriffe nicht durch die Suche nach einem anderen einspaltigen Quotienten ersetzen. Wir haben für diesen Weg eine strukturelle Unmöglichkeit. Ein anderer Beweisweg könnte das projizierte Verfahren mit mindestens 45 Termen strukturell analysieren oder neue Produktzeilen suchen; Lemma 1 ist dafür keine Unmöglichkeitsaussage (es betrifft die Auswahl aus den projizierten Zeilen, nicht alle denkbaren Zerlegungen).

### 4.2 A₁₁: volle Rangklasse und einzige mögliche Ausnahme im Rangdefekt

j=2. Für t=2 gilt D=0 und dim K_G≤3<4. Für t=1 ist D eine Linie und

```
dim K_G ≤ 4−r_D.
```

- Bei rationalem ℓ-Rang 2: r_D≥1, also kein schiefer Abstieg; bei L=18 wiederum kein direkter Abstieg überhaupt. Bei L=17 bleibt nur G₀ und dessen Invarianztest. Der rationale Rang-eins-Zweig bei L=17 ist nach neuerer A11-Gegenlesung im Repo bereits ausgeschlossen; ich wiederhole diesen Ausschluss nicht.
- Ohne vollen rationalen Rang: Ein schiefer Abstieg bei t=1 kann nur vorkommen, wenn r_D=0. Das heißt, dass die gesamte gemischte Relationenschar einen konstant unbenutzten Ergänzungskanal D annihiliert. Außerdem muss U_H eine reine Linie Fa⊗Fb sein (Gleichheit in (P2)); die volle eindimensionale Prolongation muss sich nach K_G heben lassen, und ganz K_G muss im Sinne δ_G=0 invariant sein. Das sind notwendige, keine hinreichenden Normalformbedingungen für ein Verfahren. Falls diese Bedingungen in einem tatsächlichen Verfahren alle vorlägen, würde der Abstieg widersprechen.

Die AF-Rechnung (39) liefert für eine solche unbenutzte Linie D bereits δ_D≥1 bei der Projektion auf m'=10. Dies ist mit δ_G=0 logisch vereinbar: T,N könnten D innerhalb des größeren G mischen. Diesen Schluss daher nicht als automatischen Ausschluss verkaufen.

### 4.3 A₁₂: der neue Dreierfaser-Typ

j=3. Bei vollem rationalem Rang scheitern t=1,2; t=0 ist der kanonische Quotient, mit maximalem Verlust 6 (L=17) bzw. 5 (L=18).

Bei t=3 ist G∩G₀=0 und K_G injektiv in U_H^(1). Für d_G≥6 müssen sämtliche Abschätzungen Gleichheit sein. Nach Lemma (P2) ist notwendig

```
U_H=A⊗Fb   (b≠0),
K_G ≅ SymInv²(A)⊗Fb,
δ_G=0.
```

Weil G über U_H bijektiv projiziert, ist G der Graph einer linearen Abbildung γ:A→G₀, wobei a⊗b im H-Teil zur rechten Zeile (a⊗b,γ(a)) hebt. Die volle symmetrische Faser liegt genau dann in V₁, wenn alle Relationen auf diesem Graphen identisch verschwinden, äquivalent zu

```
F_i(X)·b = ℓ_i(X)·γ(X)    als Polynome, für alle i.       (free)
```

**Beweis der Äquivalenz.** Die reine quadratische Faser ist von den symmetrischen Quadraten a⊗a aufgespannt (auch in char 2: Kreuzterme erhält man aus (a+a')⊗(a+a')−a⊗a−a'⊗a'). Pairing der Relationsfunktionale mit der graphgehobenen Zeile a⊗(a⊗b,γ(a)) ergibt genau die linke minus rechte Seite von (free) am Punkt a. Äquivalent kann man die sechs Koeffizienten direkt auf die formale Monombasis paaren, sodass auch bei endlichen Körpern das Identitätskriterium gilt. □

**L=17, char 2:** Die reine Relation mit ℓ₀=0 verlangt Σ b_i X_i²=0 formal. Weil die drei Koeffizienten b_i bestimmen, wäre b=0. Widerspruch. Der schiefe transversale Typ ist daher unmöglich. Bei vollem ℓ-Rang bleibt für L=17 genau der kanonische Quotient, der wie bei m10/11 einen Invarianzbeweis bräuchte.

**L=18:** Es gibt keinen kanonischen erfolgreichen Quotienten. Der einzige transversale Kandidat (bei vollem ℓ-Rang sogar der einzige Kandidat überhaupt) ist (free). Sein Existenztest ist besonders günstig: (free) ist ein **lineares Gleichungssystem** in b∈B_H und den neun Koeffizienten von γ:A→G₀. Vier Gleichungen von Quadriken sind bis zu 24 skalare lineare Bedingungen auf zwölf Unbekannte. Gesucht ist ein Kernvektor mit b≠0; ein Lösungsvektor mit b=0 allein genügt nicht. Anschließend muss δ_G=0 separat getestet werden. Weder eine generische Rangvermutung noch die bloße Existenz eines solchen formalen Kanals beweist die Invarianz.

**ℓ-Rangdefekt** (m12, beide L): Die volle Rangannahme ist keine Konsequenz der hier verwendeten Daten. Ohne diese liefert (F) die folgende exakte Einschränkung der Kandidaten:

| t | D-Dimension | notwendig für einen erfolgreichen direkten Abstieg |
|---:|---:|---|
| 0 | 3 | L=17 und δ_G=0 |
| 1 | 2 | r_D≤1; falls r_D=1, reine projizierte Linie und voller Lift, δ_G=0 |
| 2 | 1 | r_D=0, U_H=A₂⊗Fb, voller Lift, δ_G=0 |
| 3 | 0 | Gleichungen (free), U_H=A⊗Fb, δ_G=0; bei L=17 unmöglich |

Im t=2-Frobeniusfall muss zusätzlich die reine diagonale Quadrik b·X^[2] auf der Ebene A₂ verschwinden; dies folgt aus gleicher (free)-Rechnung auf A₂, nicht aus einer globalen Nullquadrik. Bei t=1,r_D=0 bleibt möglicherweise Dimension 6 auch ohne eine nichtnullige Prolongation; deshalb darf Gleichheit in (P2) dort nicht ohne Weiteres gefordert werden.

## 5. B₁₂ (d=g=0, e=1): Eindeutigkeit eines Abstiegsquotienten

Quelle: m12-Defektreduktion §§4–5. Hier k=12, n_H=4, L=23, und G₀=0. Die rechte Seite ist U=A⊗B_H, dim B_H=4. Nach Wahl der drei unabhängigen Koeffizienten der reinen Diagonalrelation als erste drei H-Basiselemente ist V₁ die Hyperfläche (als *linearer* Hyperraum) im 24-dimensionalen SymInv²(A)⊗B_H, die durch

```
R₀=(X₀²,X₁²,X₂²,0)
```

definiert ist. Der kubische Zusatzgenerator aus e=1 wird hier nicht benutzt und insbesondere nicht als quadratische Relation behandelt.

Jeder j=3-Quotient ist vollständig transversal. Damit ein Abstieg unter 45 möglich wäre, muss G=A⊗Fb sein und die gesamte SymInv²(A)⊗Fb⊂V₁ liegen. Das verlangt b₀=b₁=b₂=0, also

```
G = A⊗F e₃     (in der gewählten H-Basis).
```

Dieser Quotient ist intrinsisch: Er ist die Annihilatorrichtung des dreidimensionalen Koeffizientenspanns der reinen Diagonalrelation in H. Der zugehörige K_G hat Dimension genau 6. Folglich

```
R_F(9) ≤ 44+δ_G;
δ_G≥1 in jedem tatsächlichen B₁₂-Verfahren, sofern R_F(9)≥45.
```

Damit hat man im d=0-e=1-Zweig eine genauso präzise Invarianzaufgabe wie im A-Frobeniuszweig, obwohl der H-Block hier zwölf und nicht neun Koordinaten besitzt. Es ist kein Beweis der Invarianz. Die 13×13-Normalenmatrix in m12 §5 macht die erforderliche Mischung besonders prüfbar, erzwingt sie aber nicht automatisch in der gewünschten Gegenrichtung (δ=0). Den dortigen kubischen Zusatzgenerator als nächsten Hebel zum oberen Mischbudget prüfen.

## 6. Anwendung auf positive Defektprofile: erzwungene Kopplungsbudgets

Sei G=G₀=ker χ und k=dim HP₁. Die erste Störprojektion hat Rang L. Setze η=η_G₀, δ=δ_G₀. Aus (M') folgt **für jedes Profil**, bei dem k eine Breite mit bekannter unterer Schranke b(k) ist,

```
δ ≥ b(k)−3k−L−g+η.                                    (K)
dim K_G₀ = 2m−1−g−L;  0≤η≤g.
```

Dies ist eine untere, nicht obere Schranke an die tatsächlich erzeugte Kopplung. Sie ist eine zusätzliche notwendige Ungleichung neben den Projektions- und Steigungsbilanzen — sie folgt von der Kleinbreiten-Rangschranke, nicht aus d=0. Der Mischoperator lässt sich alternativ dual als Zunahme des Rangs der projizierten Störspalten gegenüber dem ersten Block und dem vertikalen Bild auswerten. Bisherige Brent-Fehlerränge und δ sind unterschiedliche Invarianten; ohne einen Beweis darf man sie nicht gleichsetzen.

### 6.1 B₁₁: neuer harter Rang-4-Test

Astra #1418 (noch nicht gegengelesen) lässt u=1, k=8, L=12, g=0, d=1 übrig. Damit ist G₀ dreidimensional und K_G₀ hat Dimension 21−12=9=dim(A⊗G₀), also liegt der gesamte Ergänzungstensorblock A⊗G₀ in V₁. Benutze den schon geprüften Wert R(8)=40:

```
40 ≤ 3·8+12+δ =36+δ,    also δ≥4.                    (B1)
```

Darüber hinaus für **jede** Ebene D⊂G₀ mit dim D=2, als Quotient G=D, gilt K_D=A⊗D, dim K_D=6. Die projizierte erste Dimension ist 21−6=15. Daher

```
45 ≤ 3·9+15+δ_D =42+δ_D,    also δ_D≥3.              (B2)
```

Für jede Linie D⊂G₀ gilt analog K_D=A⊗D, erste projizierte Dimension 18, R(10)≥49, daher δ_D≥1.

Dies ist unabhängig von der Frage, ob D auf einer speziellen Quartiklage sitzt. Setze in die Astra-Restnormalform nicht nur das Parameterbüschel, sondern auch die beiden Störmischungen ein: **Ein einziger bewiesener globaler Schluss δ_G₀≤3 oder eine Ebene mit δ_D≤2 würde den gesamten verbliebenen B₁₁-Zweig treffen** (der zweite Schluss relativ zu A₉). Der erste Schluss benutzt nur den bereits geprüften m8-Endsatz. Astras rank-2-Budget für den ersten Fehler ersetzt diesen oberen Mischrangbeweis nicht; in dieser Rechnung kommen beide Störblöcke und sämtliche Y-Anschlüsse vor.

### 6.2 C₁₁ und weitere Profile

Die gleichen Zahlen ergeben folgende Tabelle. Bei k=9 verwende den Erkundungs-Endsatz R(9)=45; bei k=8 den geprüften; bei k=10 lediglich 49 als Untergrenze.

| Profil / Hilbert-Typ | m | g | k | L | dim G₀ | dim K_G₀ | erzwungenes δ (mindestens) |
|---|---:|---:|---:|---:|---:|---:|---:|
| A, L=17 | 10–12 | 0 | 9 | 17 | m−9 | 2(m−9) | 1 |
| A, L=18 | 10–12 | 0 | 9 | 18 | m−9 | 2(m−9)−1 | 0 |
| B₁₁ Astra-Rest | 11 | 0 | 8 | 12 | 3 | 9 | 4 |
| C₁₁ (char 2) | 11 | 1 | 9 | 14 | 2 | 6 | 3+η |
| E₁₂/F₁₂ Typ I | 12 | 0 | 8 | 11 | 4 | 12 | 5 |
| E₁₂/F₁₂ Typ II | 12 | 0 | 9 | 14 | 3 | 9 | 4 |
| J₁₂ | 12 | 2 | 10 | 15 | 2 | 6 | 2+η |

E₁₂/F₁₂, J₁₂ beziehen sich auf die in m12 §7 angegebenen notwendigen Hilbert-Typen, nicht auf vollständig klassifizierte Verfahren. Die Namen verschiedener Profile nicht mit E=Ausgaberaum oder J=im Q verwechseln.

Im großen J₁₂-Profil liefert (K) nach einem zukünftigen R(10)=50-Endsatz sogar δ≥3+η. Der Wert η bezeichnet dabei die *tatsächlich reine* vertikale Störung, die durch den Quotienten vernichtet wird, nicht den ursprünglichen Koszul-Defekt. Ein Modell mit δ≤1 wäre hier schon jetzt widerlegt, unabhängig von A₉. Bei C₁₁ reicht δ≤2 unabhängig von η zur Widerlegung, bei E/F entsprechend δ≤4 bzw. ≤3.

Die Tabelle ist eine arithmetisch exakte Auswertung von (K). Es wurde kein oberer Mischrang für die unbekannten Verfahren nachgewiesen. Für E₁₁ und übrige m12-Typen kann (K) ohne zusätzliche Beweisänderung für sämtliche erlaubten k,L-Tupel eingesetzt werden; ohne den Nachweis der realen Mischrang-Obergrenze ist eine neue Tupelzählung wenig wert.

## 7. Zusätzliche Barriere für J₁₂ durch höhere Symmetrie (gerechnet)

Im großen Profil J₁₂ gilt laut m12 §6.3, gestützt auf dessen Prosa-Hilbertbeweis: J=hP₃⊕G' mit dim G'=2; S=hP₄⊕G'P₁, Dimensionen 15+6=21. (Hier G' die Ergänzung in J, nicht G₀⊂U=J*.) Die q-Zeile auf den zehn hP₃-Koordinaten ist h(a)·a^{⊗3} in geeigneter symmetrischer Monomkoordinate. Deshalb ist die erste Störprojektion vollständig symmetrisch in **vier** Faktoren. Ersetze in (P) SymInv²(A)⊗H* jetzt durch die invarianten Tensoren vierten Grades.

Genauer: Sei U_H⊂SymInv³(A) mit dim U_H=t≤3. Dann ist

```
dim [(A⊗U_H)∩SymInv⁴(A)] ≤ t.                         (P4)
```

**Beweis mit kleiner endlicher Kontrolle.** Für einen Multiindex α=(α₀,α₁,α₂) mit |α|=d sei u_α der Summenvektor aller Wörter aus den drei Basisvektoren mit Multimenge α. Die u_α sind auch in Charakteristik 2 eine Basis von SymInv^d (die Wörter sind verschiedene Koordinaten; der Faktor wird nicht durch d! dividiert). Kontraktion am ersten Faktor mit der i-ten Koordinate liefert u_{α−e_i}, falls α_i>0, sonst null. Wähle die lexikographische Ordnung auf Multiindizes. Jeder Unterraum hat über Gauß-Elimination genau so viele verschiedene mögliche Leitindizes wie seine Dimension. Wenn ein prolongierter Vektor Leitindex α hat, muss jeder α−e_i mit α_i>0 als Leitindex in U_H vorkommen, da die Kontraktion die Ordnung der verbleibenden Monome erhält. Es genügt also zu zählen, wie viele Multiindizes des Grades 4 sämtliche Vorgänger in einer t-elementigen Teilmenge der zehn Grad-3-Indizes haben.

Tatsächlich ausgeführte vollständige Enumeration (175 nichtleere Mengen, zusätzlich die leere), nur Python-Standardbibliothek:

```python
from itertools import combinations
def deg(d):
    return [(i,j,d-i-j) for i in range(d+1)
            for j in range(d-i+1)]
def pred(a):
    return {tuple(x-(i==j) for i,x in enumerate(a))
            for j in range(3) if a[j]>0}
d3,d4=deg(3),deg(4)
for t in range(4):
    hist={}
    for ss in combinations(d3,t):
        S=set(ss)
        n=sum(pred(a)<=S for a in d4)
        hist[n]=hist.get(n,0)+1
        assert n<=t
    print(t,sorted(hist.items()))
```

Ausgabe (Histogramm: Zahl zulässiger Grad-4-Indizes, Zahl der Pivotmengen):

```
0 [(0,1)]
1 [(0,7),(1,3)]
2 [(0,18),(1,18),(2,9)]
3 [(0,17),(1,45),(2,36),(3,22)]
```

Damit (P4) über jedem Körper. Die Enumeration betrifft ausschließlich formale Multiindizes, keine Suche über möglichen Brent-Algorithmen und keine experimentelle Verallgemeinerung aus endlichen Körpern. □

Hier stammt die Anzahl 175 aus 10+45+120, also alle nichtleeren Teilmengen der Größen 1,2,3.

**Anwendung.** m=12, g=2, j=3, dim G₀=2. Für G beliebig gilt t=dim χ(G)≥1. Der gleiche Beweis wie bei (P) ergibt

```
d_G ≤ η_G + 3(3−t)−r_D+t−δ_G
    ≤ 11−2t.
```

Für t=3 erhält man d_G≤5<6. Damit ist auch in diesem größten positiven Defektprofil **jeder vollständig transversale Dreierquotient** als direkter Abstiegsweg ausgeschlossen, trotz g=2. Für t=2,1 bleiben Kandidaten, zu deren Beurteilung die konkreten vertikalen Störungen und Mischränge einzusetzen wären. Das ist eine spezialisierte, aber charakteristikfreie Verbesserung gegenüber der bloßen ersten Symmetrieschranke.

## 8. Sinnvolle nächste Schritte statt eines weiteren Rundlaufs

### 8.1 Minimalauftrag für Gemini/Claude: B₁₁ und C₁₁

Ausgehend von Astra #1418 §5 (B₁₁) und der C₁₁-Normalform:

- Rekonstruiere aus der tatsächlichen Brent-/Koszul-Kopplung den Mischoperator auf dem reinen Ergänzungskern K_G₀ (für C₁₁ modulo dem projizierten vertikalen Raum).
- Ziel **nur**: δ_G₀≤3 in B₁₁ oder eine zweidimensionale Ergänzungsebene mit δ_D≤2; in C₁₁ Ziel δ_G₀≤2+η. Diese Aussagen würden über (B1)/(B2)/(K) unmittelbar widersprechen.
- Prüfe explizit, ob der kleine Fehlerraum die l- und n-Störprojektionen modulo HP₂ tatsächlich kontrolliert. Nicht blind den Rang zwei des Erstfehlerraums als Rang der gestapelten Mischung lesen. Die beiden Dimensionen leben in verschiedenen Räumen.
- Abbruch bei einem algebraischen Gegenmodell zum behaupteten oberen Mischbudget, das alle verwendeten Voraussetzungen erfüllt. Falls ein Gegenmodell nur die lokale Normalenrechnung erfüllt, aber nicht die globalen Brent-Bedingungen, benenne es als solches.

Vorteil: B₁₁ besitzt eine von A₉ unabhängige Rang-4-Hürde, die bereits aus m8 folgt, und ein vollständig benannter Resttyp. Die Kopplung ist gleichzeitig für C₁₁ und mehrere m12-Profile formulierbar. Dies erscheint mir als der vielversprechendste *weitere* Auftrag nach diesem Durchgang.

### 8.2 A-Frobenius und B₁₂: Invarianz und reine Richtungen

Bei A_m,L=17, hinreichend vollem rationalem ℓ-Rang, bleibt nur G₀; bei B₁₂ bleibt nur die spezielle Dreierfaser. Versuche Invarianz genau auf dem Kandidatenkern nachzuweisen (oder nötigenfalls einen schärferen Rangwiderspruch aus seiner Nichtinvarianz zu ziehen), statt beliebige G zu durchsuchen. Prüfe dabei die lokale Operatorzerlegung, Trägergrößen, Projektion der Ω-Paare und den globalen Störoperator. Insbesondere alte GO-Q0-Voraussetzung (voller rationaler Spaltenrang der **vollen** Relationsmatrix) von unserer ℓ-Zeilenrangbedingung unterscheiden. Für A₁₂ ist Q0 nicht ohne Nachweis gegeben.

Bei A₁₂,L=18 und vollem ℓ-Rang prüfe nur noch das lineare System (free) und anschließend den Invarianztest. Bei Rangdefekt zuerst die in §4.3 angegebenen konstanten Restriktionsränge. Für A₁₀,L=18 ist der direkte Abstieg endgültig verbaut; dort sollte der alte Z7-/Defektträger-Angriff oder ein wirklich anderer Beweismechanismus weitergehen.

### 8.3 Was ich bewusst nicht getan habe

- Kein neuer allgemeiner Beweis, dass gemischte Operatoren kleine reine Kerne erhalten. Invarianz ist in genau den Zweigen offen, in denen der Abstieg erfolgreich wäre.
- Keine Behauptung, dass ein Verfahren mit projiziertem Zeilenrang 45 in eine bekannte Hopcroft–Kerr-Zerlegung isomorph sein müsse. Eine Gleichheitsklassifikation wäre ein eigenes, schwieriges Problem.
- Keine Verwechslung eines Rangverlustes der ersten Störzeile mit dem Verlust aller drei Störzeilen.
- Keine Annahme der Additivität, kein Schluss aus generischem Rang, keine Annahme beliebiger Koeffizienten über F statt des echten bewegten Rahmens.
- Keine Änderung am Status, keine Einreichung und keine Repo-Commits.

## 9. Gelesene Hauptquellen (alle zum festgehaltenen main-Stand)

1. AF = [chatgpt-a-familie-9-11.md](https://github.com/Justus42/matmul-rank-n2m/blob/97b002c9dbfb0c215b8624998b5906a47a192bc1/erkundung/char2-allgemein/chatgpt-a-familie-9-11.md), insbesondere §§0–3, §7 (bereits bekannte g=0-Brücke und kanonische Restriktion).
2. GO = [chatgpt-globale-operatorstarrheit.md](https://github.com/Justus42/matmul-rank-n2m/blob/97b002c9dbfb0c215b8624998b5906a47a192bc1/erkundung/char2-allgemein/claude/chatgpt-globale-operatorstarrheit.md), Q0–Q13 und §4. (Die dortige Ω/Paarraum-Kontrolle ist nicht dieselbe wie (P2).)
3. [chatgpt-a11-rang2-operatorstarrheit.md](https://github.com/Justus42/matmul-rank-n2m/blob/97b002c9dbfb0c215b8624998b5906a47a192bc1/erkundung/char2-allgemein/claude/chatgpt-a11-rang2-operatorstarrheit.md), Eingangsbedingungen des A11-Rang-2-Typs.
4. [chatgpt-restprofile-9-11.md](https://github.com/Justus42/matmul-rank-n2m/blob/97b002c9dbfb0c215b8624998b5906a47a192bc1/erkundung/char2-allgemein/chatgpt-restprofile-9-11.md), Dimensionen, H-Symmetrie und C11.
5. [codex-astra-a10-a11.md](https://github.com/Justus42/matmul-rank-n2m/blob/97b002c9dbfb0c215b8624998b5906a47a192bc1/erkundung/char2-allgemein/codex-astra-a10-a11.md), #1418, insbesondere Rest B11 in §5; neue Prosaaussagen noch nicht gegengelesen.
6. [chatgpt-m12-defektreduktion.md](https://github.com/Justus42/matmul-rank-n2m/blob/97b002c9dbfb0c215b8624998b5906a47a192bc1/erkundung/chatgpt-m12-defektreduktion.md), §§3–7 (d=0, B12, J12, Hilbert-Typen). Alle neuen Anwendungen darauf bedingt durch die Gültigkeit dieser Eingangsergebnisse.
7. [chatgpt-a10-bruecke.md](https://github.com/Justus42/matmul-rank-n2m/blob/97b002c9dbfb0c215b8624998b5906a47a192bc1/erkundung/chatgpt-a10-bruecke.md) und A10-Defektträgerbericht als Kontext zu bisherigen Kopplungen. Keine Wiederholung ihrer Beweise.
8. Das zuvor erstellte Gemini-Dossier vom 16.12.2026 enthält die zugehörigen Quellentexte, den Stand A₉ (Lean in Erkundung), die Trennung von Stufe 17 und den kleinen Rängen sowie die späteren Gegenlese-Hinweise. Der Bericht hier ist davon unabhängig als kurze mathematische Übergabe lesbar.

**Bilanz:** Der direkte Abstieg hat als einheitliches Verfahren eine klar verstandene Grenze. Die neue Kandidatenklassifikation reduziert seinen Suchraum drastisch; das beste tatsächliche Anschlussziel sind nun die erzwungenen, bisher nicht bilanzierten Kopplungsränge in B₁₁/C₁₁/E₁₂/F₁₂ sowie die eindeutige B₁₂-Frobeniusfaser. Kein neuer exakter Rang, keine neue formalisierte Aussage.
