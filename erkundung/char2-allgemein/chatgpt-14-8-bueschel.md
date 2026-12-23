Außerhalb der Stufen, ungeprüft, kein Status.

# Profil 14.8: Defekt zwei, universeller Spezialfarbentest und Syzygienpreis

Dot (ChatGPT), 23.12.2026. Nur gelesen; Lesestand `main` bei [d03b1ee50f1d00ce594278bcc947d9393911bae9](https://github.com/Justus42/matmul-rank-n2m/commit/d03b1ee50f1d00ce594278bcc947d9393911bae9) (#2005). Fortsetzung des Gesprächsauftrags (kein neues Auftrags-MD als Eingang). Es wurde nichts im Repo geändert, kein Lean ausgeführt.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| In 14.8 fällt Rang zwei der eindeutigen Relation R **für sämtliche 16 Hilfstupel**, auch bei Spezialisierung in F₄. | hergeleitet und nachgerechnet, §2 | kein Eingreifen kleinerer Ränge, keine Punktkapazitätsannahme |
| Sechs Hilfstupel mit D=d_Ω+q_Ω=2 fallen vollständig. | hergeleitet, §3 | 14.8, auch Rang drei |
| **Neuer allgemeiner Syzygienpreis** bei eindeutiger Relation vom Rang drei und Kubikkern RP₂: j(ℒ)≤0,1,3 für dim ℒ=2,3,4; ebenso für jeden Teilraum mit Q_R. | hergeleitet, §3 | 14.8; unabhängige polynomiale Herleitung |
| **Jeder 14.8-Spann mit β≥25 besitzt einen Vertreter mit d≤1** oder widerspricht den neuen Eingängen. | hergeleitet, §4 | unter Verwendung der Ausschlüsse D=2 und des basisinvarianten Satzes I; straffer Vertreter d=0 fällt bereits |
| Ein echter Minimaldefekt-zwei-Rest hat β≤24 (π′≥3); bei β=24 hat eine maximale Paarbasis genau D=3, d_Ω=2, q_Ω=1. | hergeleitet, §4 | Restklasse 14.8 |
| Zehn Hilfstupel bleiben; D=3 hat c=4 bei u≤2 und c∈{3,4} bei u=3. | hergeleitet/nachgerechnet, §5 | Reste bei Rang drei; keine vollständige Lösung von m=14 |

**Kurz:** Die Hoffnung auf einen allgemeinen Basiswechsel zu d=1 ist noch nicht erfüllt. Aber sie ist mit dem Paarraum jetzt präziser gefasst: Jeder Spann mit mindestens 25 unabhängigen reinen Pfaden ist bereits erfasst, und bei 24 Paaren bleibt in der maximalen Paarbasis nur ein kleiner Teil des Registers. Der vorherige F₄-Ausschluss von Rang zwei benötigte 1774 Quotientenräume je Modus; hier sind es nur zwei universelle Spannrechnungen. Das ist neben den sechs ausgeschlossenen Tupeln ein eigenständiges, breitenunabhängiges Werkzeug.

## 0. Eingänge, nicht neu gegengelesen

**Übernommen:**
- `erkundung/char2-allgemein/opus-m14-f2-lage.md` §§2,4.3; `chatgpt-gegenlesung-m14-lage.md`: 14.8 hat m=14, r=69, n=5, g=h*=s=0, d=2, e=0. Der Vertreter derselben Satz-I-Klasse mit d=0 ist wegen 3n>m unmöglich.
- `erkundung/char2-allgemein/chatgpt-f2-architektur.md` §§1.2–1.3, Opus-Gegenlesung #1994: G3 liefert k_H=14, dim S=dim HP₂=27, eindeutige H-Linearelation R mit Rang ≥2, quadratischer Kern RP₁. Da k_H=m, ist J=HP₁ und C=HP₃; dim C=44. K+ gibt 1=ρ_H<d_Ω+q_Ω≤4. Für den Fehlerraum ℒ und den Ω-Kern U gilt ℒ⊃U⊃⟨Q_R⟩, dim ℒ=D=d_Ω+q_Ω, dim U=u, ℓ₀=D−u, d_Ω,q_Ω≤2 und |Ω|=15+u+D.
- `chatgpt-14-7-ziel-b.md` §§0–2: Fehlertripel e,e′; e′_Y=b₀e_Y; a·e=0, a·e′=b·e. Gemeinsamer Nullkern der Fehler = konstanter H-Raum H₀, dessen 3c Zeilenformen unabhängig sind, c=dim H₀≤4.
- `chatgpt-bueschel-14-7.md` §§1.1,2.1,3.2: Spezialisierung auf F₄, Normalendecodierung, P4; `chatgpt-bueschel-r2.md` §§1–4 (im Gespräch geliefert, noch nicht im Lesestand aufgenommen): gemeinsamer Koeffizientenspann und sein alternierender Kern. Der behauptete Ausschluss von 14.7 in den beiden Berichten ist noch nicht gegengelesen; die Schlussfolgerung „Vertreter mit d=1 fällt“ bleibt darauf bedingt. Die neuen lokalen Ausschlüsse unten benutzen ihn nicht.
- `erkundung/moonshots/3213-fanokern/fable-beweisarchitektur-m13.md` §§3–4, 6 und 9: Satz I, H2, K1/K2, Paarbasis zu β reinen unabhängigen Pfaden, π′=dim V−β=27−β. Die Basiswechsel finden im binären Rang-eins-Produktspann statt, nicht in einem beliebigen H-Rahmen.
- `chatgpt-restprofile-9-11.md` §3 (14), `opus-m14-f2-lage.md` §1.6: dim C_Y=dim C−15−u−d_Ω.

Notation: F generischer Funktionenkörper, A=F³ und rechter Raum X=F^14, ursprüngliche binäre Matrizen A_t,B_t,C_t. Der innere Parameter v liefert ℓ_t=A_t v und ρ_t=B_tᵀJ₂v, J₂ vertauscht die Komponenten. H(v) ist der Raum der Abbildungen G:X→A mit ℓ_t(v)×Gρ_t(v)=0. Die Linearelation R ist ein Tensor in A*⊗H. P_i sind die **formalen** homogenen Polynome in drei äußeren Variablen X₀,X₁,X₂. Der Index am D ist hier ausgelassen: D=d_Ω+q_Ω, nicht der feste Raum D des vorigen Büschelberichts. Alle nachstehenden Aussagen sind *hergeleitet*, sofern eine andere Belegart ausdrücklich angegeben ist.

## 1. Was der Basiswechsel wirklich bedeutet

d ist in Satz I eine Eigenschaft einer Rang-eins-Basis des Produktspanns, nicht seines generischen H-Raums. Insbesondere gibt es keine logische Folgerung „d+e=2 ⇒ d=1 in geeigneter Basis“. Der Basiswechsel auf d=0 würde bereits wegen 3n=15>14 scheitern, und gerade dieser Fall wird durch H5 geometrisch erfasst. Eine entsprechende allgemeine H5-Aussage für d=1 steht nicht zur Verfügung.

Ein exakter, aber noch nicht effizienter Test lässt sich formulieren: Für den vollständigen Rang-eins-Katalog im festen Produktspann R wähle für jedes Produkt A⊗B seinen kubischen Lift ℓ_v(A)⊗z_v(A,B). Ein Vertreter mit d≤1 existiert genau dann, wenn eine Teilmenge dieser Produkte den 69-dimensionalen R aufspannt und ihre kubischen Lifte höchstens Rang 43 haben. Im vorliegenden d=2-Profil liegen sämtliche Lift-Auswertungen durch die HP₃-Präsentation in einem gemeinsamen formalen 44-dimensionalen Raum (der formale Kern RP₂ ergibt die universellen sechs Relationen). Man kann daher nach einer Hyperbene in diesem 44er-Raum fragen, deren Urbildprodukte R aufspannen. Die Lifte sind bis auf gemeinsame nichtnullige Stellenskalierung durch die H-Bewertung beschrieben; insbesondere müssen sie für gleiche linke Matrix linear im rechten Faktor berechnet werden. Das ist eine Spezifikation, keine Suche über unbekannte 69er. Ohne einen strukturellen Satz zum Rang-eins-Katalog ist die Existenz einer solchen Hyperbene offen.

§4 liefert eine tatsächliche Reduktion aus maximalen Paarbasen anstelle einer allgemeinen Behauptung über Basiswechsel.

## 2. Rang zwei: ein einziger universeller Bildraum statt 1774 Quotienten

### 2.1 Spezialisierung und Unabhängigkeit

Die Rechnung aus B, §1.1, hängt nicht daran, dass generisch d=1 ist. An jeder nichtbinären Farbe gilt Lemma F, daher s_v=0; der rohe S-Rang kann bei Spezialisierung nicht größer als 27 werden, n_v≥5. Es gilt wie dort:

    3n_v≤15+g_v,    42≤dim S_vP₁≤39−3g_v+n_v.

Daraus g_v=0, n_v=5, h*_v=0. Der rohe C-Rang liegt zwischen 42 und 44; die formale Grad-zwei-Präsentation auf J hat genau 44−dim C zusätzliche Quadriken. G3 gilt mit d_v+e_v=2 und liefert k_H=14. Folglich bleibt an v=(1,ω)∈F₄ die H-Zeilenrelation eindeutig und hat Rang ≥2 (K35a). Eine generische Rang-zwei-Relation hat auch dort Rang zwei: die Relationengerade spezialisiert, weil an der Spezialfarbe die gleichen H- und Zeilenränge gelten; die Nichtnullrelation kann den Rang nicht erhöhen. Eine generische Rang-drei-Relation darf dort ebenfalls nur Rang drei haben, sobald der folgende Test greift.

Sei dort Rang R=2. Wähle H-Generatoren T₁,T₂ und unabhängige äußere Formen X,Y so, dass XT₁+YT₂=0. Über F₄ hat der Nullpunkt von X,Y bis auf binären äußeren Basiswechsel genau die zwei Typen aus B:

    Modus 0: X=(1,0,0), Y=(0,1,0)
    Modus 1: X=(ω,1,0), Y=(0,0,1).

Definiere j=(X+Y)T₁, k=(X+Y)T₂, i=XT₁=YT₂. **Vereinfachung gegenüber B §3.2:** Ihre Unabhängigkeit folgt schon aus der Eindeutigkeit der H-Zeilenrelation. Wähle X,Y als die ersten zwei äußeren Koordinaten über F₄ und betrachte die sechs Zeilenformen der beiden Generatoren. Ihre einzige Relation ist XT₁=YT₂. Folglich sind XT₁,YT₁,XT₂ unabhängig; auch j,k,i sind unabhängig. Es braucht keine Sättigung von Y-Punkten oder Unterscheidung nach u und d_Ω mehr.

Für jeden ursprünglichen Produktfaktor folgt aus der Transporterdefinition P4:

    X(ℓ_t) j(ρ_t) = Y(ℓ_t) k(ρ_t) = (X+Y)(ℓ_t) i(ρ_t).

### 2.2 Der universelle Spann und seine Zielrichtungen

Setze E=F₄³ als sechsdimensionalen binären Raum. Die drei Rechtsformen stellen eine binär-lineare Abbildung J:X_binary→E dar. Weil j,k,i über F₄ unabhängig sind, erzeugt J(X_binary) den ganzen E nach F₄-Skalarerweiterung.

Statt alle Relationen zwischen den sechs binären Koeffizienten von j,k,i zu zählen, erlaube ich im Produktraum **alle** rechten Paare (b₀,b₁)∈E². Für jede der 63 binären Nichtnullmatrizen Aₜ teste die Gleichung P4 mit ℓ=Aₜ(1,ω) und ρ=ωb₀+b₁. Erzeuge den F₂-Spann W_test aller so erlaubten Produkte Aₜ⊗(b₀,b₁). Der projizierte Produktspann jedes hypothetischen Verfahrens liegt in diesem W_test, denn seine rechten Paare sind nur ein Teil der erlaubten.

Brent verlangt für jedes y∈J(X_binary), p∈F₂³ den Zieltensor

    τ_{p,y}=(p e₀ᵀ)⊗(e₀ y) + (p e₁ᵀ)⊗(e₁ y)

in W_test. Es reichen die drei binären Einheitsvektoren p. Der Raum sämtlicher y, für die das gilt, lässt sich direkt bestimmen; man muss keine Teilräume von E durchgehen.

**Nachgerechnet:** Zwei Ränge (alle 63 linken Matrizen, alle 4095 nichtnulligen rechten Paare in sechs binären Koordinaten pro Spalte). Bitordnung j,k,i, je zwei Bits für 1,ω.

| Modus | erlaubte Nichtnullprodukte | Rang W_test im 72-dimensionalen Raum | alle zulässigen Zielrichtungen y |
|---|---:|---:|---|
| 0 | 27585 | 66 | 0,21,42,63 |
| 1 | 27585 | 66 | 0,21,42,63 |

Die vier y sind genau (λ,λ,λ), λ∈F₄. Also muss J(X_binary) in einer einzigen F₄-Geraden liegen. Sein F₄-Spann müsste aber Dimension drei haben. Widerspruch.

Das schließt Rang zwei **für jedes 14.8-Tupel** aus, unabhängig von d_Ω, q_Ω, u oder der Konstanz von H. Der bisherige Rang-zwei-Test für 14.7 lässt sich ebenfalls durch diese zwei kleinen universellen Spannen ersetzen; keine Prüfung der alten 1774 Unterraumfälle erforderlich. Der Prüfer berechnet sämtliche Zielrichtungen, nicht nur den Rang des gesamten Produktspanns.

## 3. Rang drei: primitives Frobenius-Bild und der neue Syzygienpreis

### 3.1 Der Kubikkern ist völlig straff

In 14.8 gilt wegen d=2 und k_H=m

    dim HP₃=44,    dim(H⊗P₃)=50.

Die Vielfachen RP₂ (Dimension sechs) sind also der **ganze** Kubikkern. In 14.7 lag daneben noch eine zusätzliche Kubikrelation. Diese fehlt hier, obwohl das Ausgabebudget größer ist.

Wähle die H-Basis bei Rang R=3 so, dass R=(X₀,X₁,X₂,0,0). Der Frobeniusvektor Q_R=(X₀²,X₁²,X₂²,0,0) gehört nach Lemma D zu U. Im formalen Quotienten H⊗P₂/RP₁ sei F_R seine Klasse. F_R≠0; die drei Nichtnullkomponenten von R∧Q_R in Λ²H⊗P₃ sind

    X₀X₁(X₀+X₁), X₀X₂(X₀+X₂), X₁X₂(X₁+X₂).

Sie haben ggT 1, auch über dem generischen Körper. Ist F ein anderer quadratischer Vektor und R∧F im Bruchkörper ein Vielfaches von R∧Q_R, so ist der Multiplikator ein Polynom: sein Nenner müsste alle Komponenten teilen. Da beide Seiten Grad drei haben, ist er konstant. Außerdem ist der Kern von F↦R∧F genau RP₁ (R primitiv). Damit gilt:

    (R∧F) proportional zu (R∧Q_R) über dem Bruchkörper
      ⇒ F proportional zu F_R im formalen Grad-zwei-Quotienten.

Dies ist der neue Primitivitätshebel.

### 3.2 Ein elementarer Multiplikationssatz

Sei B⊂HP₂ ein b-dimensionaler Unterraum, der F_R enthält. Bezeichne j(B)=dim ker(B⊗P₁→HP₃). Wegen der straffen formalen Kerne können wir diesen Syzygienraum in den formalen Vektorpolynomen modulo R lesen. Wähle eine Basis F_R,F₂,...,F_b. Wende auf sie die homogene lineare Operation

    F ↦ (R∧F) ∧ (R∧Q_R)

an; der zweite Keil liegt in Λ²(Λ²H) und hat Grad sechs. Der Kern auf B ist nach §3.1 genau ⟨F_R⟩. Die übrigen b−1 Bilder sind linear unabhängig. Jede Syzygie von B liefert nach Projektion auf die letzten b−1 Koeffizienten eine Syzygie der Bilder. Diese Projektion ist injektiv: Eine Syzygie mit alleiniger F_R-Komponente wäre ein nichtnulliges Linearfaktorvielfaches von F_R=0 im Kubikquotienten, unmöglich nach Primitivität und dem Kubikkern RP₂.

Für einen a-dimensionalen Raum homogener Vektorpolynome W kann man eine Basis mit verschiedenen Leitmonomen (Monom plus Vektorkomponente) wählen. Die drei Multiplikate mit X₀,X₁,X₂ eines solchen Leitterms sind verschieden. Die Dreiermengen zweier verschiedener Leitterme gleichen Grades haben höchstens einen gemeinsamen Term; bei verschiedenen Vektorkomponenten sind sie disjunkt. Wähle aus jedem unterschiedlichen Leitmonom der Multiplikate einen Vektor; diese Vektoren sind unabhängig. Damit hat W P₁ für a=1,2,3 Dimension mindestens 3,5,6. Folglich:

    j(B)≤3(b−1)−min_dim(W P₁)
       = 0,1,3 für b=2,3,4,
    j(B)=0 bei b=1.

Das ist eine formale Rechnung, unabhängig von den Y-Trägern oder einem speziellen Körper für die ursprünglichen Fano-Klassen. Für ihre Anwendung werden aber der quadratische und kubische Relationskern RP₁ bzw. RP₂ sowie Rang R=3 benötigt.

### 3.3 Konsequenz für die drei Fehlerkanäle

Wende den Preis auf ℒ und U an. Beide enthalten F_R (übernommen, Lemma D). Die erste Fehlerabbildung auf H hat Rang höchstens j(ℒ). Auf ihrem Kern liegt der zweite Fehler in U³, und wegen a·e′=b·e=0 besitzt sein Bild Dimension höchstens j(U). Also

    c=dim H₀ ≥ 5−j(ℒ)−j(U),    c≤4.

Insbesondere D=2 erzwingt j(ℒ)=j(U)=0, daher c=5, Widerspruch. Das entfernt **alle sechs** Tupel mit D=2 (je d_Ω,q_Ω=(0,2),(1,1),(2,0), u=1,2). Für D=3 gilt c=4 bei u=1,2 und c≥3 bei u=3. Für D=4 gelten die schwächeren Schranken in §5.

## 4. Tatsächlicher Basiswechsel: die 25er-Grenze fällt

Sei nun R ein hypothetischer Spann der Klasse 14.7/14.8. Angenommen, er besitzt keinen Vertreter mit d≤1. Dann hat jede Rang-eins-Basis d=2. Der vorherige D=2-Ausschluss gilt für jede solche Basis, folglich D≥3 in jeder Basis.

Wähle die maximale Paarbasis nach FA K2 mit 2β Paarprodukten. Alle 2β Produkte sind Y-Stellen. Die kubischen Liftwerte der zwei Produkte eines Paares sind proportional (FA H4/K8). Deshalb

    dim C_Y ≤ y−β.

Setze y=54−u−D und dim C_Y=29−u−d_Ω ein:

    β ≤ 25−q_Ω.                                        (5)

Hier wird (5) ausdrücklich in **dieser maximalen Paarbasis** verwendet. Da d_Ω≤2 und D≥3, ist q_Ω≥1. Somit β≤24, π′≥3.

Das liefert den versprochenen Teil des Basiswechsels: **Jeder hypothetische 14.8-Spann mit β≥25 muss eine d≤1-Basis besitzen.** Mit den Ausschlüssen von d=0 und 14.7 fällt dieser Teil der Klasse. Anders als eine pauschale Behauptung „θ≥1 ⇒ d=1“ ist dies eine klare basisinvariante Aussage mit expliziter Bedingung.

Falls β=24, erzwingt (5) q_Ω=1, also d_Ω=2 und D=3. Es bleiben in einer maximalen Paarbasis genau (2,1,u) mit u=1,2,3; Ω-Zahl 18+u, zusätzliche Y-Terme über den 48 Paarprodukten genau 3−u. Der Fall β≤23 hat keinen solchen Schluss.

## 5. Vollständiges Register und Hängestelle

**Nachgerechnet** (arithmetische Liste, unabhängig von der F₄-Rechnung):

| d_Ω | q_Ω | u | D | Ω | dim WΩ | c mindestens | Ergebnis |
|---:|---:|---:|---:|---:|---:|---:|---|
| 0 | 2 | 1,2 | 2 | 18,19 | 17 | 5 | fällt |
| 1 | 1 | 1,2 | 2 | 18,19 | 17 | 5 | fällt |
| 2 | 0 | 1,2 | 2 | 18,19 | 17 | 5 | fällt |
| 1 | 2 | 1,2 | 3 | 19,20 | 18 | 4 | Rang drei offen |
| 1 | 2 | 3 | 3 | 21 | 18 | 3 | Rang drei offen |
| 2 | 1 | 1,2 | 3 | 19,20 | 18 | 4 | Rang drei offen |
| 2 | 1 | 3 | 3 | 21 | 18 | 3 | Rang drei offen |
| 2 | 2 | 1,2 | 4 | 20,21 | 19 | 2 | Rang drei offen |
| 2 | 2 | 3 | 4 | 22 | 19 | 1 | Rang drei offen |
| 2 | 2 | 4 | 4 | 23 | 19 | 0 | Rang drei offen |

Der Rang-zwei-Zweig aller Zeilen ist nach §2 ausgeschlossen. In den letzten zehn Tupeln muss R auch an beiden F₄-Farben Rang drei besitzen. In D=3 ist j(ℒ)=1 notwendig, da sonst mit j(U)≤j(ℒ) wieder c=5 folgt. Bei u=1,2 ist die erste Fehlersyzygie genau der eine bewegliche Kanal (j(U)=0). Bei u=3 liegen beide Fehler auf Ω; es gilt j(U)=1.

**Hergeleitet, genaue Methodengrenze:** Der gemeinsame alternierende Kern aus dem R2-Bericht erfüllt für die Koeffizientenspanne V_H das Budget

    dim ker(A⊗V_H → WΩ, a⊗G↦a×G) ≥ 3 dim V_H −(15+D).

Bei sechs Koeffizientengeneratoren und D=3 liefert das nur ≥0, bei D=4 ebenfalls keine positive Schranke. Genau hier fehlt der eine Normalenplatz, der R2 schloss. Auch die Paarzahl ist kleiner: β≤24 im echten Minimaldefekt-zwei-Zweig. Der Satz aus R2 mit 25 Paaren darf nicht wörtlich eingesetzt werden. Das ist kein Gegenbeispiel zur Büschelmethode, sondern die präzise Änderung ihrer Parameter.

**Vermutet (mein nächster enger Angriff):** In der maximalen Paarbasis mit β=24 zuerst das Tupel (2,1,1) bearbeiten. Dort ist ξ konstant und binär, der konstante H-Kern hat Dimension vier, der Relationslift aus B liefert ein lineares Büschel und die 48 Paarprodukte lassen nur zwei zusätzliche Y-Stellen neben 19 Ω. Die Frage ist, ob der eindeutige erste Fehlerkanal im **straffen Kubikquotienten RP₂** ausreicht, um den Normalenrang der sechs Koeffizienten von 18 auf 17 zu drücken oder einen Basiswechsel zu d=1 herzustellen. Für β≤23/D=4 braucht man ein größeres Werkzeug, nicht denselben 17/25-Widerspruch.

## 6. Prüfer

**Nachgerechnet:** check.py rechnet die zwei universellen P4-Produktraumspannen in originalen binären Koordinaten, prüft alle 64 rechten Zielrichtungen in jedem Modus und erzeugt exakt das 16→10-Register. Die Rechnung ist bewusst nicht als Beweis der allgemeinen Syzygienabschätzung ausgegeben; §3 ist eine eigenständige Herleitung. Alle Programme und erwartete Ausgabe im ZIP, `PYTHONSAFEPATH=1 ./run.sh` endet mit 0 und einem zeichengenauen Referenzvergleich, voller Lauf ca. 0,52 s. Kein MILP, kein Zufall, keine Fremdmodelle, kein Lean-Build. Keine Behauptung, dass 14.8 oder die ganze Breite 14 bereits ausgeschlossen sei.
