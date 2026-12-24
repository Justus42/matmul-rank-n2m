Außerhalb der Stufen, ungeprüft, kein Status.

# m=15, θ≥1: die Klasse {15.9,15.10} über F₂

Dot (ChatGPT), 24.12.2026. **Lesestand:** [498633245fdbf0ae52c9db6f5f519461b344b7e0](https://github.com/Justus42/matmul-rank-n2m/commit/498633245fdbf0ae52c9db6f5f519461b344b7e0), Merge #2043, erster Hauptliniencommit mit `erkundung/char2-allgemein/auftrag-chatgpt-m15-theta.md`. Erster Elterncommit 6f64be80f7ea40a1858ab238fa5d999e8519c888 ohne Datei; Seitenelterncommit 461320cbba4a3bc2dd169885f42616579adf9edd. Tree e8564790501d5d75a9a1c6d8d55bbe02fca42fd9. Nur gelesen; kein Lean-Lauf. Alle Resultate relativ zu den übernommenen Eingängen. Keine Behauptung über 15.3.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| 15.9: **2 von 9** Tupeln ausgeschlossen | hergeleitet, §3; nachgerechnet, §6 | k_H=15, D=1, u=1, beide Verteilungen von D |
| 15.10: **2 von 42** Tupeln ausgeschlossen | hergeleitet, §3; nachgerechnet, §6 | dieselben beiden Rahmenlagen |
| Bei k_H=14, d=2 ist dim HP₃ **genau 44**, der volle kubische Quotient auf J hat eine explizite torsionsfreie Präsentation | hergeleitet, §1 | alle 16 Tupel dieser Lage; keine Annahme HP₂=S |
| Bei k_H=15 hat die einzige H-Quadrik **Polarrang drei** und ist primitiv | hergeleitet, §1 | beide Profile |
| Alle k_H=14: Rang zwei von R ausgeschlossen, auch an den beiden nichtbinären F₄-Farben | hergeleitet aus Spezialfarbenschritt und nachgerechnet, §2 | 18 Tupel |
| Sechs D=2-Tupel von 15.10 mit k_H=14: genau ein möglicher erster Syzygienkanal; er benutzt das Komplement, dessen Linearform muss einen Fano-Punkt enthalten | hergeleitet, §4 | u=1,2, alle drei Summen D=2 |
| Bei D=1,u=0,k_H=15 und konstantem H: einzige H-Quadrik ein **binärer linearer Stift** (nach gemeinsamer Normierung) | hergeleitet, §5 | beide Profile und beide Verteilungen von D; insbesondere kein beliebiger beweglicher Quadrikvektor mehr |
| Rand 15.9, (u,dΩ,q)=(0,1,0): konstantes H mit Einzelblock fällt; Dreierblock auf ein endliches Quadrikregister reduziert | hergeleitet/nachgerechnet, §5 | kein Ausschluss des ganzen Tupels |
| 47 notwendige Tupel bleiben; für jedes der genaue Rest §6 | nachgerechnet, hergeleitet | alle weiteren Tupel, kein vollständiger Ausschluss der Klasse beansprucht |

**Kern:** Bei m=14 war eine einzige lineare Relation vorhanden und bei d=2 der Kubikkern RP₂. Bei m=15 gibt es im k_H=14-Fall eine zusätzliche rechte Koordinate und zwei zusätzliche S-Richtungen. Man kann den Kubikquotienten trotzdem straff präsentieren. Im k_H=15-Fall ist die empfindliche Relation dagegen quadratisch, nicht linear. Die vier ausgeschlossenen Tupel fallen über den gemeinsamen rohen Normalenkanal: ein reiner einstelliger Fehlerraum lässt höchstens einen quadratisch beweglichen Transporter zu, der Rang-17-Ausgabespann erzwingt dann einen Rang-eins-Transporter, dessen Normalendecodierung nur Rang eins statt zwei haben kann.

## 0. Eingänge und Schreibweise (übernommen)

Alle Pfade relativ zu `erkundung/`.

- `moonshots/claude/opus-sechzehner-theta-karte.md` §§0–2 (T1–T4), §4.3 (T9); `moonshots/claude/opus-sechzehner-schlupf.md` §§2–4 und IH₁₅. Es gilt R₂(j)≥5j für 3≤j<15, dazu 6,11 für j=1,2. Insbesondere f₁≤1, f₂≤3; IH ist hier kein bereits unabhängig erzieltes Rangregister. R₂(15) oder R₂(16) wird nirgends als Eingang benutzt.
- `char2-allgemein/opus-m15-f2-lage.md` §§2,5.3 und `chatgpt-f2-architektur.md` §1.2–1.3, `opus-gegenlesung-f2-architektur.md` Prüfpunkt 2: (G3); lokale Tupel aus gepinntem `architecture.json`. `chatgpt-m15-frobenius-koszul.md` §1 (SK); `chatgpt-restprofile-9-11.md` §0, §3 (14),(15), K35a/b.
- `a10-a12/opus-binaerer-schritt-m10-12.md` §1 (Lemma F, drei direkte Frobenius-Quadratkanäle), `char2-allgemein/chatgpt-f2-kopplungspreis-44-9.md` §§2–3 und Gegenlesung (Frobenius-Raum bei R).
- `char2-allgemein/chatgpt-bueschel-14-7.md` (B) §§1.1,2.1–2.3; `chatgpt-bueschel-r2.md` §§1,4, Gegenlesung `opus-gegenlesung-bueschel-14-7.md`: Normalendecodierung, Koeffizientenspann, fester Rohsyzygienraum. `chatgpt-14-8-bueschel.md` (D) §§2–3, `opus-gegenlesung-14-8-teil.md`: Spezialfarbtest und Keilpreis (nur straffer HP-Kubikquotient).
- `chatgpt-14-8-d-eins.md` (DE) §§1,2; `chatgpt-14-8-d-vier.md` (DV) §§1–3; `chatgpt-a2-webs-f2.md` §§1–2: Y-Punktbilanz, rohes K₁, K₀ und Sättigung. Weder die 14er-Sättigungsregister noch der Ausschluss ganzer 14er-Tupel werden als Ausschluss eines 15er-Falls übernommen.
- `moonshots/3213-fanokern/fable-beweisarchitektur-m13.md` §§3–4,6 (Satz I, H5, Paarbasis) und `gegenlesung-paarzahl.md` §§3.4,4 (GP, D₄-Zerlegung). `char2-allgemein/chatgpt-quadrikpreis-allgemein.md` §3.1 (Polar-Injektivität, Gleichung (5)), lokale Fehleridentitäten aus §2. B-040 und der Auftrag stellen die kritische Länge 74 sicher. Unabhängigkeit der Produktbasis folgt auch durch Minimalitätswahl eines hypothetischen 74ers bei der übernommenden allgemeinen Untergrenze.
- Gelesen: CLAUDE.md (lesende Auftragsgrenze hat Vorrang), versuche/V-M1415-moonshot-restprofile.md. Die dort aufgegebenen Q0-Erweiterung und (Q)-Projektion werden nicht erneut als bloße Dimensionszählung benutzt.

Hier m=15, r=74, k=1, n=5, g=s=0, h*=1, d+e=2; C=SP₁, S=K′, dim S=29, dim C=45+d, dim J=15. P_j formaler homogener Raum in den drei äußeren Variablen x. H(v) als Transporterraum in Hom(X,A) über F=F₂(v₁/v₀), X=F₂¹⁵, A=F₂³. Zur Rechnung über einem algebraischen Abschluss dürfen wir erweitern. Ursprüngliche Faktoren A_t,B_t,C_t, ℓ_t(z)=A_t z, ρ_t(z)=B_tᵀJ₂ z, J₂ tauscht die inneren Koordinaten. H(v)={G:ℓ_t(v)×Gρ_t(v)=0}, H₀ der über alle Farben konstante Kern; V_H kleinster fester binärer Koeffizientenspann der H-Familie, h=dim V_H, c=dim H₀. Der rohe Ausgabekern K=ker[C_t], U_r=K∩F₂^Ω, normierte Entsprechung U. D=dΩ+q, ℒ={f∈S: b₀f_Y∈S_Y}, dim ℒ=D, dim U=u, ℓ₀=D−u. Die Tupel sind (k_H,L,u,dΩ,q), mit L=dim HP₂. Für die Komplement-Linearform in §1 schreiben wir **l**, nicht L. WΩ=span C_t über Ω; dim WΩ=|Ω|−u=16+D. |Ω|=16+u+D. Nach T1 θ+σ₃=u+D. Alle eigenen mathematischen Schlüsse nachfolgend hergeleitet, Tabellen ausdrücklich nachgerechnet; genannte ältere Ergebnisse übernommen.

## 1. Ansatz I: tatsächliche formale Präsentation statt Übernahme einer 14er-Kubik

### 1.1 k_H=14, die neue Ergänzungsrelation

(G3) liefert L=27, ρ_H=1. Schreibe R∈H⊗P₁ für die einzige Linearelation, HP₁=J_H. Deren quadratische Vielfache liefern den ganzen dreidimensionalen H-Quadrikkern. In Grad drei sind die sechs Vielfachen RP₂ stets unabhängig, also dim HP₃≤44.

Im ganzen J⊗P₁ hat der Kern Dimension 16; davon liegen 3*14−27=15 im Teil J_H⊗P₁. Wähle eine Ergänzung j∈J\J_H. Die zusätzliche Relation lässt sich eindeutig bis auf die üblichen H-Relationen als
```
 l j = F₀(a),    0≠l∈P₁, F₀∈H⊗P₂
```
schreiben. Warum l≠0: sonst läge die Relation im Teil J_H. Ihre drei linearen Multiplikate projizieren auf j·lP₁, Rang drei. Der Grad-zwei-Komplementraum jP₂ hat Dimension sechs und trägt also höchstens drei neue Kubikrichtungen bei. Folglich:
```
 dim C−3 ≤ dim HP₃ ≤44.
 d=1: HP₃ =43 oder 44;
 d=2: HP₃ =44, exakt.
```
Gerade der letzte Schluss fehlte in der alten arithmetischen Liste. Er setzt nicht voraus, dass die ganze S-Faser schon von H stammt.

Für d=2 ist die Präsentation bis Grad 3 genau die entsprechende homogene Komponente des Moduls
```
 P = F[x₀,x₁,x₂],
 M = (P⊗F⁵ ⊕ P j) / < R, l j + F₀ >,  deg j=1.
```
In Grad zwei hat der freie Raum Dimension 30+3 und die bezeichneten Relationen 3+1; in Grad drei 50+6 und Relationen 6+3. Beide Summen sind direkt (die zweite Relation hat j-Koeffizient l). Das gibt 29/47 und damit die volle Präsentation. Für d=1 stimmt Grad zwei immer noch, Grad drei ist ein Quotient um **genau eine** weitere lineare Dimension.

**Torsionsfreiheit des formalen Moduls bei Rang R=3** (Rang-zwei-Ausschluss in §2). Außerhalb des irreduziblen Faktors l sind die beiden Relationsspalten modulo jedem irreduziblen Polynom unabhängig, da R primitiv und die zweite Spalte mit j-Koeffizient l versehen ist. Modulo l hat R Rang mindestens zwei als Liste von Linearformen und ist damit primitiv. Wäre F₀ modulo l rational proportional zu R, wäre der Multiplikator eine homogene Linearform (Nenner teilt alle Komponenten). Hebung gäbe F₀=l F₁+R L₁. Dann würde l(a)(j+F₁(a))=0 gelten, obgleich j+F₁(a)∈J nicht null ist. K35a verbietet das. Also bleiben die Spalten auch modulo l unabhängig. Dies reicht für Saturiertheit: In einer rationalen Kombination des Relationspaars, die einen Polynomvektor liefert, kann kein irreduzibler Nenner auftreten, weil nach Kürzen und Reduktion modulo dieses Faktors eine nichttriviale Abhängigkeit der beiden Spalten entstünde. Damit M torsionsfrei.

Insbesondere im d=2-Fall gibt es **keinen linearen Annullator auf einem Nichtnullvektor in S**. Das ist jetzt für den nichttrivialen Komplementquotienten hergeleitet, statt wie bei 14.8 bloß aus P⁵/(R).

### 1.2 k_H=15, die neue Quadrik

J=HP₁, S=HP₂, C=HP₃; die lineare H-Auswertung ist unabhängig. Grad zwei hat den eindeutigen Relationsvektor Q∈H⊗P₂. Er ist primitiv: Faktor l linear gäbe l(a)R′(a)=0 in J, mit R′≠0 formal, gegen lineare Unabhängigkeit und K35a; Faktor Grad zwei gäbe einen Nichtnullvektor h∈H, der von einer Quadrik annihiliert wird, gegen K35b. Somit ist P⁵/(Q) torsionsfrei (Nennerargument mit einer Spalte). In d=2 ist HP₃ von Dimension 47 und sein Kernel genau QP₁; in d=1 Dimension 46 und genau eine weitere Kubikrelation. Wieder stimmt die Präsentation in Grad zwei und ist in d=1 in Grad drei genau um eine Dimension zu ergänzen.

**Polar-Rang drei.** Der formale Kubikraum besteht aus 45 wiederholten Monomen (x_i² x_j⊗h) und fünf rein gemischten Monomen (x₀x₁x₂⊗h). Die wiederholten Monome werden injektiv ausgewertet: HP₁=J hat Rang 15 und Lemma F gibt die drei direkten Quadratmultiplikate von J. Daher ist die Projektion des kubischen Relationskerns auf den rein gemischten Koeffizienten injektiv. Die drei unabhängigen Relationen x_i Q werden dabei auf die drei Polarkoeffizienten von Q (x_j x_k) abgebildet. Diese sind somit drei linear unabhängige H-Vektoren. Insbesondere Q hat Koeffizientenrang mindestens drei, nicht bloß eine nichtverschwindende Polarisation. Kein Gebrauch eines binären Spezialendpunkts für Lemma F.

### 1.3 Einheitlicher erster Fehlerpreis

Bezeichne j(B)=dim ker(B⊗P₁→C) für B⊂S. Beide obigen freien Präsentationen sind in den relevanten Graden torsionsfrei; bei d=1 gibt es in Grad drei genau eine zusätzliche Relation. In einem torsionsfreien Modul kann man die betreffenden homogenen Vektoren in einen freien Polynomraum abbilden: über dem Bruchkörper eine Koordinatenbasis wählen und gemeinsame Nenner beseitigen. Die Grade können durch homogenes Wählen und Gradverschiebung der freien Komponenten einheitlich behandelt werden. Für b=1,2,3,4 unabhängige Vektoren sind verschiedene Leitmonome möglich. Die drei Multiplikate jedes Leitterms erzeugen eine Schattenmenge; kleinste Vereinigungen 3,5,6,8. Somit
```
 j(B) ≤ (0,1,3,4)[b] + e,    b≥1; j(0)=0.
```
Hier steht die Liste in Reihenfolge b=1,…,4; e=2−d. In d=1 kostet der zusätzliche kubische Quotientenvektor höchstens eine weitere Dimension. Nachgerechnet im Prüfer die Schattenzahlen: Bei einer zusammenhängenden Überlappungskomponente aus höchstens vier Monomen gleicher Komponente unterscheiden sich je zwei benachbarte Exponenten um einen Einheitsverschiebungsschritt x_i/x_j. Nach Entfernen des gemeinsamen Monomfaktors liegt der Grad bei höchstens 3(b−1)≤9. Vollständige Enumeration dort; verschiedene Komponenten haben disjunkte Schatten, sodass die getrennten Minima addiert werden.

Für B⊂HP₂, k_H=14,d=2 mit Q_R∈B gilt der schärfere alte D §3-Keilpreis 0,1,3 für b=2,3,4, weil der H-Kubikkern genau RP₂ ist. Das darf nicht pauschal für ℒ⊂S angenommen werden. §4 behandelt gerade den Fall außerhalb HP₂.

## 2. Ansatz II: nichtbinäre Spezialfarben und roher Normalenschlüssel

### 2.1 Rang zwei bei k_H=14

An jeder nichtbinären inneren Farbe v gilt Lemma F (binäre Originalfaktoren, v und v^[2] unabhängig). Der rohe S-Rang kann bei Spezialisierung nicht wachsen, also g_v≥0; der H-Kern kann nur wachsen, n_v≥5. Die beiden Dimensionstests aus B §1.1 mit m=15 lauten jetzt
```
 3n_v≤16+g_v,    45≤42−3g_v+n_v.
```
Daraus 8g_v≤7, mithin g_v=0,n_v=5 (ganzzahlig). DIM/Koszul gibt d_v+e_v=2, beide nichtnegativ. (G3) gilt also weiterhin und erzwingt k_H(v)≥14. Bei generischem k_H=14 ist der Rang überall auf den nichtbinären Farben genau 14, da Spezialisierung den Zeilenrang nicht erhöhen kann. Die Relationsgerade bleibt dort eindimensional; ihre Spezialisierung ist nicht null, nach Auswahl eines lokal nichtverschwindenden Minors/Basisrahmens.

Eine generisch vom Rang zwei stammende Relation ist an ω somit wieder Rang zwei (Rang eins fällt nach K35a). Der universelle Produktraumtest D §2 hängt nicht an m=14 oder J=HP₁: Drei unabhängige Rechtsformen j,k,i aus der einen Relation müssen
```
 X(ℓ) j(ρ)=Y(ℓ) k(ρ)=(X+Y)(ℓ)i(ρ)
```
erfüllen. Die beiden GL₃(F₂)-Typen eines Nullpunkts von X,Y über F₄ sind binär bzw. nichtbinär. Der Test lässt sämtliche binären Original-Linksformen (63) und alle rechten Paare in der sechsbitigen Projektion der drei Rechtsformen zu; keine Beschränkung auf eine bestimmte Rechtsbasis. Brent benötigt den ganzen F₄-Spann der drei unabhängigen Formen. Eigener Prüfer ergibt in beiden Modi 27.585 erlaubte Produkte, Spannrang 66 (in 72 Koordinaten), zulässige Zielrichtungen lediglich 0,21,42,63 = (λ,λ,λ). Das ist nur eine F₄-Gerade. Widerspruch. Daher alle 18 k_H=14-Tupel nur mit R Rang drei; an ω ebenso. Bei generischem k_H=15 kann an ω der Rang auf 14 fallen; dieser Fall wird nicht fälschlich als ausgeschlossen gezählt.

### 2.2 Rohsyzygien und Gradpreis

Wie DE/DV §1.1, auch ohne Punktdirektheit von C_Y:
```
 K₀={k∈U_r³ : ℓ_t(z)·k_t=0 identisch}
 K₁={T∈K³⊗P₁(z) : ℓ_t(z)·T_t(z)=0 identisch,
                            κ_t | T_t auf Y}.
 W_G(z)_t=ℓ_t(z)×Gρ_t(z).
```
Für G∈H(v) gilt W_G=(v×z)T mit T∈K₁ nach Erweiterung; auf Y bleibt der κ-Faktor nach Division erhalten (generisches v nicht Nullfarbe). T(v) landet nach Normierung in der linearen äußeren Syzygie von ℒ; der Auswertungskern ist (v×z)K₀. Also b₀′=dim K₀≤j(U), dim K₁≤j(ℒ)+j(U). Hier b₀′ ist eine Dimension, nicht der alte Stellenfaktor b₀. K₁ schränkt die Bewegungsdimension 5−c ein. Die Summe der positiven Minimalindizes ist höchstens dim K₁ (B §2.3: lineares Büschel der Quotientenabbildung, Hebung kostet einen Grad je Generator), damit h≤5+dim K₁.

Bei ℓ₀=0 ist T(v) ganz auf Ω; auf Y ist T=κ mal konstanter Vektor, also T_Y=0. Daraus K₁=P₁(z)K₀ und W(V_H)⊂P₂(z)K₀. Auswertungsrang auf V_H ist h−5≤dim K₀. Das ist der erste wirkliche Gradfilter, den wir hier überall anwenden können; kein übernommener konstanter Kerndimensionswert c≤4 für k_H=15.

## 3. Vier Tupel fallen: D=u=1 (Ansatz II, Fortsetzung)

T2 und K+ erzwingen in diesen vier Tupeln k_H=15. Die reine Lage ℓ₀=0 liefert eine entscheidende Zusatzbedingung: **H kann nicht konstant sein**. Denn wäre H=H₀, wären beide Fehler E(h),E′(h) null, und p(h)=bh auf Ω. Nimm die nichtnullige formale Quadrik Q, schreibe sie als obere Dreiecksmatrix T mit Einträgen in H und sei z_T ihr Vektor der drei Polarkoeffizienten. In der Identität `chatgpt-quadrikpreis-allgemein.md` (5) steht
```
 N·z_T = Σ_{i≤j} a_i(p_j(T_ij)+b_j T_ij) + u_B(Ta).
```
Auf Ω fällt die Summe bei Konstanz weg. u_B und sein zweiter Fehler bilden einen Paarraum, daher ist u_B ganz auf Ω bei ℓ₀=0, also in U. Der linke Ausdruck liegt zugleich in Z, Z∩K′=0. Die Polarabbildung Q↦N·z_T ist dort §3.1 injektiv (Θ-Injektivität und Lemma F). Widerspruch.

Nichtkonstanz und h−5≤dim K₀ lassen nur K₀=⟨k⟩ (u=1 gibt höchstens eine feste Normalsyzygie) und h=6. Genauer: die drei Koordinaten von k∈U_r³ liegen in einer eindimensionalen binären Gerade U_r, also sind alle Nichtnullnormalen N_t auf I=supp k gleich. Auf Ω ist k_t entweder null oder N_t=A_{t,0}×A_{t,1}; auf Y stets null.

**Alternierender Kern.** Normalendecodierung (B §2.1 (2.2)) gilt auch mit h*=1: sie ist aus ΓΘΔ direkt, benötigt nur Brent, nicht die Sättigung h*=0. Für jedes G∈H(v), e_i×G∈WΩ, somit per Koeffizientenvergleich für alle G∈V_H. Der Operator Λ:A⊗V_H→Hom(X,A), a⊗G↦a×G hat Bildrang höchstens 17. Domain Dimension 18, also nichttrivialer Kern. H(v) ist Hyperbene ker q_H in V_H⊗F; die generische gemeinsame Zeilenauswertung auf H hat **keinen** Relationsvektor (k_H=15). Für U′∈ker Λ gilt p×U′ als Zeilenrelation in A*⊗V_H für jedes p. Hätte U′ Rang≥2, wähle p parallel zu U′(q_H), falls dieses nicht null ist, sonst beliebig, aber mit p×U′≠0. Dann läge die nichtnullige Relation in A*⊗H(v). Widerspruch. Somit hat jeder Nichtnullkernvektor Rang eins, a⊗G, und G ist eine Abbildung vom Rang eins mit Bild ⟨a⟩.

**Ein Normalenpunkt genügt nicht.** Für dieses G ist W_G=k p_G(z) mit p_G≠0 (H₀ enthält keine Rang-eins-G, da alle Zeilen von H unabhängig). Die gemeinsame Sektion der Abbildung Mat₂→P₂, M↦det(z,Mz), liefert wie `chatgpt-bueschel-r2.md` §4.2
```
 G B_tᵀ J₂ = A_t(α_t(G) I₂ + M(p_G))   auf I,
 G B_tᵀ J₂ = α_t(G) A_t                sonst auf Ω.
 e_i×G = Σ_{t∈Ω} N_{t,i} α_t(G) C_t.
```
Zur letzten Zeile: für G∈H(v) ist M(v) skalar auf der v-Linie; der gemeinsame Eigenwertkorrekturterm verschwindet wegen Σ_I N_{t,i}C_t=0 (k_i∈U_r). Die übrige Gleichung ist binär linear in G und erstreckt sich auf V_H. Also wird keine Normalendecodierung für willkürliche G außerhalb der Koeffizientenhülle vorausgesetzt.

Da G Rang eins und A_t auf Ω Rang zwei hat, ist α_t(G)=0 außerhalb I. Alle N_t auf I sind derselbe binäre Normalenpunkt. Die drei rechten Seiten haben Spannrang höchstens eins; die drei e_i×G haben Spannrang genau zwei. Widerspruch.

Damit fallen (u,dΩ,q)=(1,0,1),(1,1,0) vollständig in **beiden** Profilen. Das ist unabhängig vom Kubikrang d, benutzt also nicht das alte d=2-Vollfilterregister. Die Induktionsränge werden nur in der gemeinsamen Ausgangslage gebraucht, nicht in diesem Ausschlussschritt.

## 4. Sechs kleinere Reste k_H=14, d=2, D=2 (Ansatz I + II)

In diesen Tupeln enthält ℒ den Frobeniusvektor Q_R, in Originalaußenkoordinaten R=(x₀,x₁,x₂,0,0), Q_R=(x₀²,x₁²,x₂²,0,0). Der Normalisierungsschritt für diese Schreibweise ist nur ein Wechsel der H-Labelbasis (R Rang drei); die a-Punkte bleiben die binären Originalpunkte. Da k_H=14 und die drei Zeilen jedes konstanten G gemeinsam unabhängig sind (B/Z, Normalenargument), ist c≤4. Also muss j(ℒ)>0 sein: sonst auch j(U)=0, K₁=0, H konstant. Nach §1.3 j(ℒ)≤1. Wähle f∈ℒ unabhängig von Q_R; die Syzygie ist l′ f = P Q_R mit unabhängigen Linearformen l′,P. Läge f in HP₂, widerspräche dies der primitiven Keilhülle R∧Q_R (D §3.1). Folglich projiziert ℒ auf die Komplementzone in genau einer Dimension.

Schreibe f=F₁+j l₁ formal, l₁ nicht proportional zu l. Wegen des j-Koeffizienten in der Syzygie gilt l′ l₁=(linear)·l; daher l′ proportional l. Skaliere so dass
```
 l F₁ + l₁ F₀ = P Q_R + R M₂.
```
Modulo l und nach Keilung mit R muss l₁ (mod l) alle Komponenten von P (R∧Q_R) teilen.

Falls P modulo l proportional zu l₁ modulo l ist, teilt l₁ auch den Koeffizienten von R (R mod l primitiv). Also F₀ = c′ Q_R + R L₂ + l F₂, mit c′≠0. Daraus l(a)j′=c′ Q_R für j′∈J. Das ist unmöglich: multipliziere l(a) nochmals. Bei l=Σ l_i x_i erhält man
```
 Σ a_i² l_i² j′ = c′ Σ a_i² l(a) h_i .
```
Alle Koeffizienten liegen in J. Lemma F macht die drei Quadratkanäle direkt, also l_i² j′ = c′ l(a)h_i für alle i. K35a und Unabhängigkeit der drei H-Komponenten von R widersprechen dem: die h_i wären alle proportional bzw. null.

Somit sind die beiden Formen P,l₁ modulo l unabhängig. Aus l₁ | (R∧Q_R) auf der projektiven Geraden l=0 folgt: ihr Nullpunkt erfüllt x_i² proportional zu x_i. Das sind genau die sieben binären Fano-Punkte. **Die Komplementgerade l muss mindestens einen Fano-Punkt enthalten.** Keine pauschale Annahme, dass l binär ist.

Struktur des letzten Büschels:
- u=1: j(U)=0 (Torsionsfreiheit), K₀=0, dim K₁=1, c=4, h=6; ein beweglicher linearer Generator. Der alte R1-Ansatz aus B hat bei m15 eine dreidimensionale statt zweidimensionale Ergänzung zu den 12 konstanten Zeilen. Der Paarpreis 24 aus B §4 wird nicht unverändert zitiert.
- u=2: pure Lage, K₀ muss eindimensional sein und K₁=P₁K₀. h=6, c∈{3,4}, ein fester normaler quadratischer Fehlerkanal. Der Ausgabespann hat Rang 18, nicht 17. Der alte Rangargumentzwang zu einer alternierenden Relation entfällt.

Diese sechs Zeilen bleiben mit diesen neuen notwendigen Bedingungen offen. Für D≥3 folgt die gleichartige Modulreduktion, aber nicht mehr die Quotientenraum-Eindimensionalität. Bei 15.9 liegt außerdem eine echte weitere Kubikrelation vor; der vorige Keilschluss darf dort nicht allgemein benutzt werden.

## 5. Ansatz III: Sättigung, konstanter Quadrikstift und Fano-Farblift

### 5.1 Y-Zählung für alle 51 Zeilen

GP §3.4: dim C_Y−dim S_Y=d−dΩ≤2; damit Schnitt aller lokalen Z̃_p gleich null und Summe der lokalen Pfaddimensionen dim C_Y. GP §4 kann punktweise angewandt werden, weil S_Y+b₀S_Y=F^Y auch nach Projektion auf einen Punkt gilt. Folglich graphpaare P_b, Dreier T_b und Einzel S_b mit
```
 y=58−u−D, dim C_Y=29+d−u−dΩ,
 P_b+T_b=29−d−q = B,
 T_b+S_b=2d−u−dΩ+q = ε.
```
Jeder Graphpaar- bzw. Dreierblock erzeugt eine reine τ-Richtung, die **allen** H-Koeffizienten genügt (Dreier durch Subtraktion der beiden polynomiellen Rechtsformen). Die B Richtungen sind unabhängig aus disjunkten Blöcken. Also dim B(V_H)≥B; bei dΩ<d ist dies nicht notwendig der volle τ-Kern des Y-Produktraums (der hat Rang 29−D). Graphpair-Basis β≥P_b=B−T_b; hier kein Verwechseln mit der maximalen Paarbasis. Expliziter Unterschied zu 14.8.

### 5.2 Ein Sättigungshebel bei B≥28 und k_H=15

Generisch identifiziert H die Rechtsseite mit A⊗F⁵. Sei G ein zusätzlicher Transporter in V_H/H und schreibe ihn auf den fünf A-Koordinaten als fünf 3×3-Matrizen M_i. Sei t die Dimension ihres Spanns modulo Skalarmatrizen, r_p der Rang der Abbildung auf A/⟨p⟩ bei der Auswertung p. Die sieben Fano-Quadriken haben eine Relation. Schnitt aller reinen Labelräume hat Dimension 5−t (eine Matrix, die alle sieben binären Richtungen respektiert, ist skalar). Daher
```
 dim B(H+G)=30−Σ r_p+t.
```
Bei B≥28 gilt Σr_p≤t+2. Jede der sieben Quadrangeln (Komplement einer Fano-Geraden) entscheidet eine Matrix modulo Skalaren: bewahrt sie deren vier Richtungen, ist sie skalar. Also Summe ihrer vier Auswertungsränge ≥t, und 4Σr_p≥7t. Daraus t≤2.

Für t=2 folgt Σr_p≤4, also mindestens drei volle Punkte. Sind drei davon unabhängig, ist der Modulo-Skalar-Raum der Matrizen in dieser Basis ganz diagonal (Dimension zwei), daraus Σr_p=5 (drei Achsen 0, drei Paarsummen 1, Dreiersumme 2). Sind drei kollinear, ist jede Matrix dort skalar auf der Ebene, modulo Skalaren also wφ mit fester φ und einem zweidimensionalen w-Raum. Von den vier übrigen Fano-Punkten liegen höchstens zwei in diesem Raum (je drei außerhalb einer binären Geraden sind unabhängig). Die Summe ihrer Ränge ist mindestens 6. Beide Fälle widersprechen. Also t=1, die nichtskalare Matrix bewahrt mindestens vier binäre Punkte. Sie ist diagonal in drei unabhängigen davon; die vierte Richtung erzwingt zwei gleiche Eigenwerte, nicht drei. Modulo Skalaren Rang eins. Damit hat G modulo H einen Rang-eins-Vertreter mit zerlegbarer Rechtsform im A⊗Label-Modell. Dieser Sättigungshebel benutzt keine Klassifikation bei q=4.

Im offenen Rand 15.9, u=0, dΩ=1,q=0 gilt B=28; wenn H nicht konstant ist, nach §2.2 K₀=0 und dim K₁≤1, also h=6,c=4. Der Rang-eins-Vertreter liegt in V_H; die Gerade der Rang-eins-Operatoren ist eindeutig (zwei unabhängige würden modulo H abhängig sein und in H einen Operator vom Rang ≤2 liefern). Die Gerade ist daher binär. Es bleibt der Anschluss des einen beweglichen linearen Fehlers an die zusätzliche Y-Richtung; kein Ausschluss behauptet.

### 5.3 Konstantes H bei k_H=15,D=1,u=0: binärer Quadrikstift

Dies ist ein anderer Zweig, bei d=2 in beiden D=1,u=0-Zeilen sogar erzwungen (j(ℒ)=0). Für d=1 gegebenenfalls. Identifiziere X binär mit A⊗H* über die fünf konstanten H-Generatoren, wie in B/Z über die vollen Normalensäulen. Auf Ω gilt ρ(z)=ℓ(z)⊗η_t mit konstantem binären Label η_t; auf Y ρ(z)=p⊗η_t(z), η_t(z) linear binär. Die normalen Zeilen N_t⊗η_t spannen den 15-dimensionalen Raum (s=0).

Wähle die eindeutige H-Quadrik Q(v), zunächst über F. Ihr Wert auf jedem generischen Pfad ist null. Sei v=(1,z), w=(0,1). Für festes v bezeichne B_Q(x,y) die obere Darstellung der Quadrik als Bilinearform (die Diagonalen und je eine Hälfte der gemischten Monome). Betrachte die linearen Produktfunktionale:
```
 E_t = B_Q(ℓ_t(v),ρ_t(w))+ B_Q(ℓ_t(w),ρ_t(v)),
 F_t = B_Q(ℓ_t(w),ρ_t(w)).
```
Die H-Labelkomponente wird dabei kontrahiert. Beide Funktionale verschwinden auf dem ganzen Zielspann τ(E), weil v×w+w×v=0 und w×w=0 in der inneren Kontraktion. Daher E,F∈K. Auf Y gilt E_t=κ_t(v)g_t, F_t=κ_t(w)g_t mit g_t=Q(v)(p_t)·η_t(w), da Q(v)(p_t)·η_t(v)=0. Die möglichen g_Y bilden den binär festen Raum {g:κ₀g,κ₁g∈K|Y}, Dimension ℓ₀=1 (invertible Änderung v,w und Multiplikation mit κ(v)). g≠0: sonst E,F∈U_r=0 und E|Ω wäre die Polarisation von Q(v) kontrahiert gegen die vollen Normalen N_t⊗η_t, Widerspruch zu §1.2. Normiere Q(v) so dass g ein fester binärer Erzeuger ist.

Da K→K|Y injektiv ist (u=0), gibt es eindeutige binäre Lifts R₀,R₁∈K von κ₀g,κ₁g. E=R₀+zR₁, F=R₁. Auf Ω folgt
```
 Polar(Q(v))·(N_t⊗η_t)=R₀,t+zR₁,t,
 Q(v)(A_{t,1})η_t=R₁,t,
 Q(v)(A_{t,0})η_t=zR₀,t.
```
Die letzte Gleichung entsteht durch Ausmultiplizieren Q(v)(A_{t,0}+z A_{t,1})η_t=0. Voller Normalenrang bestimmt die Polarspalten, also sind ihre Koeffizienten linear binär. Nach Abziehen der gemischten Monome werden die Diagonalspalten durch die Auswertungen an A_{t,0},A_{t,1} bestimmt. Diese lineare Abbildung ist injektiv: ein annihilierender Vektor R∈A*⊗H würde R(η_t) parallel N_t machen, also lägen alle N_t⊗R(η_t) im symmetrischen Teil, während ihr Spann A*⊗im R ist. Für R≠0 unmöglich. Da die Diagonalauswertungen binär und ihre rechten Seiten linear in z sind, sind auch die Diagonalkoeffizienten linear binär. Folglich
```
 Q(v)=Q₀ + z Q₁,   Q₀,Q₁ binäre quadratische Vektorformen.
```
Q₀,Q₁ unabhängig: bei konstanter projektiver Richtung wäre die Relation eines festen Q an allen Farben auf Ω identisch null; der gemischte innere Koeffizient wäre dann gegen alle Normalenzeilen null, also Polar(Q)=0. Widerspruch Polarrang drei.

### 5.4 Rand 15.9, (0,1,0): Einzelblock fällt, endlicher Dreierrest

Hier B=28 und ε=1, dΩ=d. Die lokalen Y-Spannen sind direkt. Jede der 28 unabhängigen reinen Blockrichtungen p⊗p⊗ξ annihiliert Q₀ und Q₁; im Dreier gilt dies für die Verschiebung t durch Subtraktion der beiden rechten Polynomformen. Die Q-Vektoren liegen in Sym² A*⊗H (Dimension 30); die zwei unabhängigen Qs sind genau der Annullator des 28er-Raums B^E. Setze E_p=span{Q₀(p),Q₁(p)}⊂H und R_E=dim Σ E_p. Wie in der Sättigungsbilanz hat der volle reine Raum Dimension 30−Σ dim E_p+R_E. Er enthält B^E und liegt im gemeinsamen Annullator von Dimension 28, also genau 28. Insbesondere
```
 Σ dim E_p = R_E+2 ≤7.
 ker(⊕ E_p→H) = span((Q₀(p))_p,(Q₁(p))_p).
```
Der letzte Schritt nutzt die Summe der sieben binären Quadrikauswertungen null und die Unabhängigkeit der Qs.

Keine nichtnullige binäre Linearkombination Q_s von Q₀,Q₁ kann rein diagonal (Polar=0) sein. Denn auf Fano-Punkten wäre Q_s(p) linear in p über F₂. Die vierdimensionale Hamming-Relationsmenge {h∈F₂⁷:Σ h_p p=0} würde durch h↦(h_p Q_s(p)) einen Teilraum des obigen Summenkerns erzeugen. Kern dieser Abbildung ist auf den höchstens drei Nullpunkten der nichtnulligen linearen Formfamilie Q_s getragen, mit Hamming-Dimension höchstens eins (höchstens eine Dreiergerade). Also Bilddimension ≥3, Widerspruch zu zwei.

Beim Einzelblock ist g_Y nur an dieser einen Stelle nicht null; an jedem Graphpaar ist η(z) Vielfaches eines festen Labels, das von Q₀ und Q₁ annihiliert wird. Somit R₀,R₁ proportional, weil κ an der Einzelstelle ein einziges binäres Linearpolynom ist und u=0. Die Polarisationen von Q₀,Q₁ wären nach den Normalenidentitäten proportional. Eine nichtnullige reine Diagonalrelation in ihrem binären Zweierspann ist gerade ausgeschlossen. **Einzelblock im konstanten Zweig fällt.**

Es bleibt ein echter Dreier, also 27 Graphpaare plus ein Dreier an p*. Dort muss E_p* Dimension zwei haben: Q₀(p*)·η₀=Q₁(p*)·η₁=0, Q₀(p*)·η₁=Q₁(p*)·η₀=g_t an einer der drei Stellen nicht null; wären die beiden Q(p*) abhängig (über F₂), wären sie gleich oder null und g_t=0. Dieser Test gilt für die beiden Grundlabels des Dreiers; reine Verschiebungen sind davon annihiliert.

**Exakte Erzeugung des Registers.** An jedem p gibt es fünf lokale Typen: 0, drei Rang-eins-Typen (welche der beiden Q-Koordinaten gleich/null), 4=Rang zwei. Σ Rang≤7, mindestens eine 4. Der freie lokale Summenraum hat diese Dimension; quotientiere nach genau den beiden Vektoren Q₀,Q₁, deren Summe über p jeweils null ist. Der Quotient ist ein vollständiges Modell bis auf GL₅(F₂) der H-Koordinaten (ergänzende freie Koordinaten sind erlaubt). Prüfe lokal den Rang nach der Quotientierung. GL₃(F₂) auf den Punkten und GL₂(F₂) auf den Q-Labels werden vollständig ausgemittelt; letzterer wirkt als innerer Farbwechsel. Es gibt 65 notwendige Typvertreter; die Zahl ist keine Verfahrensanzahl. Erzeugt und gepinnt im eigenen `constant.py`. Prüfe generischen Polarrang drei (3×3-Minoren in F₂[z], nicht nur zwei nichtbinäre Farben). 12 fallen, 53 bleiben. Normalenrang 15 allein lässt alle 53.

**Weitere exakte Filter (dieselbe Modellfamilie).**
1. Universeller Produktspann: Ω-Kandidaten für jedes binäre unabhängige Paar A₀,A₁ und η≠0, Kubik Q(v)(A₀+zA₁)η≡0 (vier skalare Koeffizienten). Auf Y außerhalb p* nur Labels im gemeinsamen Annullator von Q₀(p),Q₁(p); am p* alle rechten Paare mit der erforderlichen quadratischen Identität. Das ist eine Lockerung; keinerlei tatsächliche Farbbasis wird angenommen. Der Test berechnet die 45 Brent-Zielrichtungen im 180-dimensionalen Produktraum. Für die 73 markierten Modellpaare (Typ, p*) mit E_p* Rang zwei passieren 67; sechs haben nur 43 Zielrichtungen.
2. **Erweiterter Normalenpreis 17.** Der wirkliche Y-Zielkern ist B^E (Dimension 28), denn y=57 und Y-Pfadrang=29. Der Quotient E/B^E hat Dimension 17. Seine Koordinaten können aus der alternierenden Projektion N⊗η (15) und den zwei oberen Darstellungen U(Q_i) gewonnen werden: auf ihrem gemeinsamen Kern liegen exakt die symmetrischen B^E-Richtungen. Für Ω-Kandidaten setze r_i=Polar(Q_i)(N)η. Bei der Pfadabbildung bleibt der gekreuzte Tensor A₀⊗ρ₁, bei τ_x ist das gerade x. Aus dem Y-Anteil der Pfadrepräsentation folgt in den beiden zusätzlichen Koordinaten genau (r₀,0): auf Y sind U(Q₀)(p²κ₀η₁)=κ₀g und U(Q₁)(p²κ₀η₁)=0; R₀ ist zugleich die lineare Pfadfunktion Q₁ an v=(1,0). Damit ist die notwendige gemeinsame Zeile im Quotienten
```
 (N⊗η, U(Q₀)(A₁,A₀)η, U(Q₁)(A₀,A₁)η).
```
Die tatsächlichen 17 Ω müssen den Quotienten erzeugen, da Brent und Y-Spann erzeugen. Bei vier der 53 Formen ist der universelle erweiterte Rang nur 16. Diese vier nicht zusätzlich zu den vorherigen sechs summieren, denn Überlappung möglich.
3. **Gemeinsame Fano-Farbauswahl.** Bei I=∩_p L_p=0 (L_p=ann E_p) sind die sieben vollen reinen Punktlabelräume unabhängig. Ihre Summe hat Rang 28 und sie müssen tatsächlich durch die 28 Blockrichtungen ausgeschöpft sein. Am Dreierpunkt wähle a,b mit (Q₀,Q₁)(a)=(0,1),(Q₀,Q₁)(b)=(1,0); weitere reine Verschiebungen in L_p* werden für die anderen Punkte nicht sichtbar. Die beiden Dreierpfade haben als Farbtripel modulo reiner Räume (a,0,a+b),(0,b,a+b). Die Koeffizienten sind fest durch die Ω-Zeile r₀,r₁. Ziehe diese Beiträge ab. Pro Farbe muss das verbleibende Labeltripel an den sieben Punkten (nur ein Ω-Punkt trägt η) um einen **gemeinsamen** Labelshift korrigiert werden, damit es in L_p liegt. Bei I=0 ist dieser Shift eindeutig. An jedem gewöhnlichen Punkt müssen die drei Spannen der Korrekturlabels direkt sein (Lemma S f₁≤1 und direkte Paarfarben nach GP); am Dreierpunkt lassen wir die Zusatzkonstruktion offen.
   - Individuelle Unabhängigkeit der drei Nichtnull-Labels einer Kandidatin, dann vollständige gemeinsame Wahl der drei direkten Labelspannen je gewöhnlichem Punkt separat: alle 44 markierten I=0-Modelle bestehen den lokalen Rang-17-Test. Der getrennte lokale Test war folglich nicht genug.
   - Es wird danach **dieselbe** Auswahl der Ω für sämtliche gewöhnlichen Punkte getestet. DFS über die kanonischen Labelunterräume, Auswahl nur wenn an jedem Punkt der neue direkte Farbspann erhalten bleibt. Jeder erfolgreiche Spann muss eine Kandidatin außerhalb des bisherigen Normalenspanns hinzufügen; der Zweigalgorithmus verwendet eine feste Nichtnullkoordinate auf dem Quotienten nach diesem Spann, die bei jeder erfolgreichen Auswahl erscheinen muss. Monotoner negativer Test: selbst alle einzeln erweiterbaren Kandidatinnen haben Rang <17. Nur wenn das ganze DFS leer ist, wird ein Modell gestrichen. Der breite Durchlauf mit hoher Kappe wurde abgebrochen; der begrenzte Referenzlauf zählt maximal 300 Zustände je Modell, Kappen ausdrücklich als offen markiert. Er entfernt genau ein Modell. Die übrigen 43 I=0-Modelle treffen die Kappe. I>0 (23 Markierungen) wird nicht als I=0 getestet. Der am Ende ausgegebene markierte Rest enthält Typ, Zusatzpunkt, Rechenstand. Auch für die durchgekommenen lokalen Modelle ist keine echte Faktorliste behauptet. Das ausgeschlossene gemeinsame I=0-Modell hat den Typ (0,0,4,1,1,1,4) und Zusatzpunkt 3 in der kanonischen Punktnummerierung.

Damit ist der konstanten Dreierlage ein enger, reproduzierbarer endlicher Resttest gegeben. Nichtkonstante Lage aus §5.2 und die anderen D=1,u=0-Lagen sind davon nicht entschieden.


## 6. Vollständige Resttafel

**Nachgerechnet** (`check.py`) gegen die gepinnte `architecture.json`. Die 9+42 Zeilen werden unabhängig aus k_H∈{14,15}, L=27 bzw.29, u≤D≤2d, dΩ,q≤d, 15−k_H≤u, K+ bei ρ_H>0 und T2 abgezählt. Es sind genau 51. Spalten: Profil; k_H; (u,dΩ,q); B/ε (lokale Blockzahlen); untere/obere Schranke c/h; Ergebnis/Restcode. Die Schranken sind bewusst konservativ; bei reinen Lagen h≤5+j(U), sonst h≤5+j(U)+j(ℒ). „offen“ bedeutet kein Ausschluss des ganzen Tupels. Q3 und R3 gelten jeweils zusätzlich.

Restcodes (hergeleitet):
- **R3e:** k_H=14, Rang R drei, kubischer Kern/eine Komplementrelation nach §1; eine weitere Kubikrelation. Die Auswertung des ersten rohen Fehlers in diesem zusätzlichen Kanal muss bestimmt werden; nicht der 14er-Raum.
- **R3l:** §4 L muss Fano-Punkt enthalten, genau ein Syzygienkanal, ℒ projiziert eindimensional über HP₂ hinaus. Bei u=1 linearer Sechserraum; bei u=2 ein normaler Fehlervektor, Sechserraum. Fehlend: gemeinsamer Normalen-/Ausgabelift mit Rang 18 und drei Restrechtskoordinaten.
- **R3h:** k_H=14,d=2,D≥3. Torsionsfreie Präsentation, Rang drei. Fehlend: simultane Bestimmung der ℒ-Bilder im zweidimensionalen Komplement und gemeinsamer K₁, nicht die alte Keilpreis-Gleichzeitigkeit.
- **Q1c:** k_H=15,D=1,u=0. Bei d=2 ist H konstant, bei d=1 konstant oder linear beweglich. Im konstanten Fall gilt der binäre Quadrikstift §5.3. Bei d=1,q=0 zusätzlich §5.2 und §5.4: konstante Einzelvariante weg, Dreierregister 66 Markierungen nach dem begrenzten Test, bewegliche Variante rank-one. Bei q=1 oder d=2 fehlt die Sättigung des größeren reinen Quotienten (mindestens zwei weitere potentielle Richtungen).
- **Qp:** k_H=15,D≥2, ℓ₀=0. Q hat Polarrang drei, H nicht konstant, K₀≠0, h≤5+dim K₀. Fehlend: Kopplung der normalen Quadriken mit drei unabhängigen Polarkoeffizienten von Q. Der Rank-17-Hebel von §3 reicht bei D≥2 nicht mehr; in D=2,d=2 insbesondere K₀-Dimension genau eins, h=6, c≥3.
- **Qm:** k_H=15,D≥2, ℓ₀>0. Q hat Polarrang drei, formaler Syzygienpreis und Sättigungsbilanz gelten. Fehlend: die gemeinsame Y-Restriktion von K₁, welche die gemischten Fehlerbilder koppelt; konstante H-Lagen sind nicht automatisch auszuschließen.

| Profil | k_H | (u,dΩ,q) | B/ε | c≥ / h≤ | Ergebnis |
|---|---:|---|---|---|---|
| 15.9 | 14 | (1,1,1) | 27/1 | 2/8 | offen R3e |
| 15.9 | 14 | (2,1,1) | 27/0 | 1/7 | offen R3e |
| 15.9 | 15 | (0,0,1) | 27/3 | 4/6 | offen Q1c |
| 15.9 | 15 | (0,1,0) | 28/1 | 4/6 | offen Q1c |
| 15.9 | 15 | (0,1,1) | 27/2 | 3/7 | offen Qm |
| 15.9 | 15 | (1,0,1) | 27/2 | 3/6 | ausgeschlossen §3 |
| 15.9 | 15 | (1,1,0) | 28/0 | 3/6 | ausgeschlossen §3 |
| 15.9 | 15 | (1,1,1) | 27/1 | 2/8 | offen Qm |
| 15.9 | 15 | (2,1,1) | 27/0 | 1/7 | offen Qp |
| 15.10 | 14 | (1,0,2) | 25/5 | 4/6 | offen R3l |
| 15.10 | 14 | (1,1,1) | 26/3 | 4/6 | offen R3l |
| 15.10 | 14 | (1,1,2) | 25/4 | 2/8 | offen R3h |
| 15.10 | 14 | (1,2,0) | 27/1 | 4/6 | offen R3l |
| 15.10 | 14 | (1,2,1) | 26/2 | 2/8 | offen R3h |
| 15.10 | 14 | (1,2,2) | 25/3 | 1/9 | offen R3h |
| 15.10 | 14 | (2,0,2) | 25/4 | 3/6 | offen R3l |
| 15.10 | 14 | (2,1,1) | 26/2 | 3/6 | offen R3l |
| 15.10 | 14 | (2,1,2) | 25/3 | 1/9 | offen R3h |
| 15.10 | 14 | (2,2,0) | 27/0 | 3/6 | offen R3l |
| 15.10 | 14 | (2,2,1) | 26/1 | 1/9 | offen R3h |
| 15.10 | 14 | (2,2,2) | 25/2 | 0/10 | offen R3h |
| 15.10 | 14 | (3,1,2) | 25/2 | 0/8 | offen R3h |
| 15.10 | 14 | (3,2,1) | 26/0 | 0/8 | offen R3h |
| 15.10 | 14 | (3,2,2) | 25/1 | 0/12 | offen R3h |
| 15.10 | 14 | (4,2,2) | 25/0 | 0/9 | offen R3h |
| 15.10 | 15 | (0,0,1) | 26/5 | 5/5 | offen Q1c |
| 15.10 | 15 | (0,0,2) | 25/6 | 4/6 | offen Qm |
| 15.10 | 15 | (0,1,0) | 27/3 | 5/5 | offen Q1c |
| 15.10 | 15 | (0,1,1) | 26/4 | 4/6 | offen Qm |
| 15.10 | 15 | (0,1,2) | 25/5 | 2/8 | offen Qm |
| 15.10 | 15 | (0,2,0) | 27/2 | 4/6 | offen Qm |
| 15.10 | 15 | (0,2,1) | 26/3 | 2/8 | offen Qm |
| 15.10 | 15 | (0,2,2) | 25/4 | 1/9 | offen Qm |
| 15.10 | 15 | (1,0,1) | 26/4 | 5/5 | ausgeschlossen §3 |
| 15.10 | 15 | (1,0,2) | 25/5 | 4/6 | offen Qm |
| 15.10 | 15 | (1,1,0) | 27/2 | 5/5 | ausgeschlossen §3 |
| 15.10 | 15 | (1,1,1) | 26/3 | 4/6 | offen Qm |
| 15.10 | 15 | (1,1,2) | 25/4 | 2/8 | offen Qm |
| 15.10 | 15 | (1,2,0) | 27/1 | 4/6 | offen Qm |
| 15.10 | 15 | (1,2,1) | 26/2 | 2/8 | offen Qm |
| 15.10 | 15 | (1,2,2) | 25/3 | 1/9 | offen Qm |
| 15.10 | 15 | (2,0,2) | 25/4 | 3/6 | offen Qp |
| 15.10 | 15 | (2,1,1) | 26/2 | 3/6 | offen Qp |
| 15.10 | 15 | (2,1,2) | 25/3 | 1/9 | offen Qm |
| 15.10 | 15 | (2,2,0) | 27/0 | 3/6 | offen Qp |
| 15.10 | 15 | (2,2,1) | 26/1 | 1/9 | offen Qm |
| 15.10 | 15 | (2,2,2) | 25/2 | 0/10 | offen Qm |
| 15.10 | 15 | (3,1,2) | 25/2 | 0/8 | offen Qp |
| 15.10 | 15 | (3,2,1) | 26/0 | 0/8 | offen Qp |
| 15.10 | 15 | (3,2,2) | 25/1 | 0/12 | offen Qm |
| 15.10 | 15 | (4,2,2) | 25/0 | 0/9 | offen Qp |


Die Tafel erfasst jede der ursprünglichen Zeilen, nicht nur den Rest einer maximalen Paarbasis. Die neue Sättigung gilt für die 28er-Randbedingung; die mit Rang zwei degenerierten H-Familien bei k_H=14 sind bereits ausgeschlossen. Ein hypothetischer Spann kann weiterhin zwischen d=1 und d=2 wechseln; kein Schluss „alle d=1 fallen“ und damit kein Schluss auf 75.

## 7. Abbruch, Verbrauch, Dateibeilage

Drei Ansätze in den Restlagen: (I) formaler Kubikquotient und Syzygienpreis; (II) Spezialfarbe, rohe Fehlerbewegung und gemeinsamer Normalenschlüssel; (III) Sättigung/Quadrikstift/Farbquotient. Bei den vollständig erledigten vier Zeilen war keine weitere Klassifikation nötig. Bei den anderen fehlt genau die im Restcode bezeichnete gemeinsame Hebung. Die Kappen im letzten endlichen Test werden **nicht** als Ausschluss benutzt. Keine externen Modelle, keine Subagenten, kein Lean. Keine Dateien im Repo geändert, keinerlei Rang-74-Faktorliste gefunden. Die Vorberichte und ihre auftragsspezifischen Eingänge wurden nur gelesen, nicht insgesamt gegengelesen.

ZIP: `check.py` (Tupel, Schatten, eigene Arithmetik), `f4.py` (unabhängiger Rank-two-Produktraumtest), `constant.py` (endliche Quadriktypen, normale/Brent- und Farbtests, mit ausdrücklich begrenztem letzten Suchschritt), `source-architecture.json` (unveränderte gepinnte Referenzeingabe aus dem Repo), `rows.json`, Referenzausgaben und POSIX-`run.sh`. Start `PYTHONSAFEPATH=1 sh run.sh`, auch aus einem anderen Verzeichnis. Zwei Gegenproben mutieren die reine D=1-Filterbedingung und die dritte Rechtsform im Rank-two-Test. Der Referenzvergleich muss beide Änderungen erkennen. Das Programm prüft keine vollständige Zerlegung und ersetzt keine der Prosa-Reduktionen.


**Nachgelaufener voller Referenztest:** aus /tmp mit gesetztem PYTHONSAFEPATH, POSIX-sh, Rückgabecode 0. Wandzeit 15,57 s; alle drei Referenzausgaben zeichengleich, beide verfälschten Filterstufen erkannt. Die volle Referenzausgabe liegt zusätzlich als full-run.txt bei.
