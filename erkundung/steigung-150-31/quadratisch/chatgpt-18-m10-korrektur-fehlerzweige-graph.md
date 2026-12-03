Außerhalb der Stufen, ungeprüft, kein Status.

# m=10: Korrektur der Ausnahmerichtungen, Ausschluss eines Fehlerzweigs und generischer Graphoperator

## 0. hergeleitet (Prosa) – Fehlerkorrektur und Lesestand

Astras Gegenprüfung trifft zu. Die beiden Fehler in C15 (= chatgpt-15-m10-m11-fehlerkerne.md), A2.1, sind echte Fehler: Für konstantes L können Ausnahmerichtungen auftreten, auch auf der zweiten Koszul-Stufe. Der Schluss f₁=f₂ in A2.2 und die Zusatzbedingungen in A3 waren deshalb nicht allgemein gerechtfertigt. Die Korrektur der beiden Richtungsquotienten auf höchstens eine Dimension je Richtung hält. Im Folgenden wird der Schluss A=0 im gesättigten Zweig auf anderem Weg neu hergeleitet, nicht aus der Eindeutigkeit der Ausnahmerichtung.

Auch die Befunde zu C15 B1/B3 sind zu übernehmen: Bei h*=1 folgt aus v₀P₁⊆E nicht allgemein E=v₀P₁, da die ergänzende Syzygie ein weiteres Fehlerbild liefern kann. Und (A-K) ist nicht erst bei ε_H=2 verfügbar: Zwei unabhängige Funktionale mit derselben Bildgeraden können bereits bei ε_H=1 den Einschluss liefern. Für C17 §5.2 ist die Dimensionszahl fünf der Urbildraum {q: Δq,c₂q,c₁q∈V}, NICHT der gemeinsame Nullkern der drei Multiplikationen auf V. Diese drei Präzisierungen werden unten nicht als zusätzliche Ausschlüsse verwendet.

Lesestand: Beim Abruf zeigte main noch `8eb254b7bdd432d63c39bfe2f728169269f6827d`. Die API meldete PR 423 und 424 noch als offen. Ich habe deshalb die ausdrücklich angeforderten Dateien unmittelbar an den beiden PR-Köpfen gelesen: PR 423 `d09dac69843601cbc180c114768faa664b6f9bc1` (gegenlesen.md und schluss.md), PR 424 `2e274ce3c4ba0026b2484a96971c9216f62b50fb` (openrouter/antwort.md). C15 und C17 wurden an dem genannten main-Commit gelesen. Es wird kein späterer Merge-Stand unterstellt.

Ergebnis: In Teil A entfällt (ν,ω)=(0,0). Alle fünf übrigen Zweige verlangen dim HP₁=8 und dim HP₂=13. Der gesättigte Zweig (0,2) verlangt den festen linken Rang-zwei-Block aus FP5 und zusätzlich b₀v₀∈U⊕Z. In Teil B erhält man ein Gegenstück bei 2≠0 zu Astras Invertierbarkeit: T ist im generischen Scherrahmen schon aus D=0 invertierbar, ohne Frobeniusargument. Die spezielle Rangzahl neun aus dem anderen Fall folgt daraus nicht.

Ein gemeinsamer generischer Rahmen mit SC, FE, 2≠0, F=F₀(z), bei Bedarf mit transzendentem Richtungsparameter bezüglich z konstant. Keine Umnormierung, kein Rahmenwechsel. Formale Richtungswechsel in den Koszul-Koordinaten sind keine Änderung der Zerlegung. Alle Dimensionen beziehen sich auf denselben Rahmen. Die Restliste wird nicht neu enumeriert.

## A1. hergeleitet (Prosa) – Korrigierter Richtungsabschluss (C15 A2.1)

Daten aus C14 §4, C15 A1/A2, C13 A1 und Astra (4c):

```
H=h₀P₁⊕Fh′, V₀=Fh₀, dim H=4, dim J=10,
S=K′, dim K′=19, dim K″=31,
h*=e=g=0, d=d_Ω=d_C=1, R=1,
ε=2, E=E_λ=u_λ(H), dim E=2,
t_λ=t_all=1, L₀=ker B=Fv₀⊂E, q_Y=ν.
```

Dabei B(x)=P(b₀x) für die Projektion P modulo K″. Schreibe ℓ=a_λ, m₀=a_μ, T_μ=0, λ generisch, μ unabhängig von λ. Die Faktorisierung aus C14 §4 und das Rang-eins-Lemma A15.2 (in PR 424 nochmals in allgemeinerer Fassung hergeleitet) geben

```
u_μ=A u_λ,  A:E→L₀,
C=ker u_λ|H=ker(u₁,u₂)|H, dim C=2,
(m₀−ℓ A)E⊆E.                                  (18.1)
```

A ist eine lineare Abbildung auf E, nicht a priori ein Koordinatenmultiplikator. Die letzte Inklusion folgt aus der dritten Koszul-Familie und der Surjektivität u_λ(H)=E. Sie ist gerade die hier benötigte Unterraumfassung von (A-K); die stärkere Variante v₀P₁⊆E setzt Nichtfaktorisierung voraus, die bereits ausgeschlossen ist.

### A1.1 hergeleitet (Prosa) – Schnitt und Ausnahmerichtungen

Für einen Unterraum X sei D_β(X)={x∈X:a_βx∈X}. Eine nichttriviale Richtung β meint einen nichtnulligen homogenen linearen Teil in X₁,X₂. Konstanten in einer affinen Form ändern D_β nicht.

Bei dim HP₁=9 gilt HP₁=h₀P₂⊕h′P₁. Für x=h₀f+b h′ und a_βx=h₀g+t h′, f,g affin linear, folgt

```
(b a_β−t)h′=h₀(g−a_βf).
```

Der fehlende Schnitt erzwingt b=t=0; nach K35 in Grad zwei ist f konstant. Also D_β(H)=V₀ für jede β.

Bei dim HP₁=8 ist der Schnitt h₀P₂∩h′P₁ eindimensional. Wähle die eindeutige Relation bis Skalar

```
h′L=h₀Q, L∈P₁, Q∈P₂.
```

Im Folgenden bezeichnen f₁ und Q₂ die höchsten affinen homogenen Teile vom Grad eins bzw. zwei; im formalen homogenen Ring ist eine affine Konstante in P₁ ein Vielfaches von X₀.

* L nicht konstant. Das obige Relationspaar ist ein Vielfaches γ(L,Q). Für b=0 erzwingt der nichtkonstante Teil γ=0, dann t=0 und f konstant. Für b≠0 muss β parallel zum linearen Teil L₁ sein. Die Extraktion von b auf D_β(H)/V₀ ist injektiv. Genauer: Eine zusätzliche Richtung tritt genau dann auf, wenn β∥L₁ und Q₂ durch L₁ teilbar ist (Q₂=0 eingeschlossen). Denn aus b a_β−t=γL folgt als Bedingung für g∈P₁ die Gleichung a_β f₁+γQ₂=0; umgekehrt kann man f₁ dann so wählen und die affinen Reste in g,t aufnehmen.
* L konstant. Normiere L=1. Jetzt h′=h₀Q und Q₂≠0, weil h′∉h₀P₁. K35 in Grad drei macht a_β(f+bQ)=g+tQ zu einer formalen Identität. Der kubische Teil liefert b=0. Im quadratischen Teil bleibt β f₁=tQ₂. Außerhalb V₀ ist t≠0. Somit sind die Ausnahmerichtungen genau die über F definierten Linearfaktoren von Q₂. Bei einem doppelten Faktor gibt es genau eine projektive Richtung, bei zwei verschiedenen Faktoren zwei; bei irreduziblem Q₂ keine. In jeder solchen Richtung kostet t höchstens eine Dimension.

Astras Modell H=⟨1,X,Y,X²⟩ hat X∈D_X(H)\V₀. Mit Q=XY treten X und Y als Ausnahmerichtungen auf. Im zweiten Beispiel H=⟨1,X,Y,XY⟩, J=HP₁+⟨X⁸,Y⁸⟩, K′=JP₁ im Polynomring erhält man dim HP₁=8, dim HP₂=13, dim HP₃=19; die isolierten hohen Monomgruppen liefern dim J=10, dim K′=19, dim K′P₁=31. Die gemeinsamen Abschlüsse sind H in J und V₀ in H. Die Koszul-Ränge 11 und 26 stimmen. Dennoch Y³∉J, Y³∈D_X(K′), analog X³∈D_Y(K′)\J. Damit ist die frühere Behauptung auch auf der zweiten Stufe widerlegt. Diese formalen Modelle realisieren nicht die Brent-Gruppen.

### A1.2 hergeleitet (Prosa) – Die korrigierten Koszul-Quotienten

Wegen h*=0 ist die Koszul-Abbildung auf H³ surjektiv auf die Syzygien von J. Wegen e=0 und S=K′ ist die auf J³ surjektiv auf die Syzygien von K′. Darstellung von (−a_βx,x,0) in der formalen Basis (1,a_β,a_⊥) ergibt jeweils

```
D_β(J)⊆H+a_⊥D_β(H),
D_β(K′)⊆J+a_⊥D_β(J).
```

Da a_⊥V₀⊆H und a_⊥H⊆J, folgt

```
dim D_β(K′)/J ≤ dim D_β(J)/H ≤ dim D_β(H)/V₀ ≤ 1.
```

Außerhalb der oben angegebenen (höchstens zwei) Ausnahmerichtungen gelten die Gleichheiten D_β(H)=V₀, D_β(J)=H und D_β(K′)=J. Jeder Eigenraum von a_β auf K′ injiziert in D_β(K′)/J: Sein Schnitt mit J ist null nach K35a. Folglich hat er Dimension höchstens eins, und außerhalb der Ausnahmerichtungen ist er null. Im Fall HP₁ der Dimension neun gibt es überhaupt keine nichtnulligen affinen linearen Annullatoren auf K′.

Fundstellen: C15 A2.1, Korrektur in Astra gegenlesen.md, Abschnitt Fehlerkerne bei positivem Defekt; C6 §4.2/4.3; C4 K35; C14 §§3–4. Die konkrete Existenzbedingung Q₂/L₁ im nichtkonstanten Fall ist oben eigens hergeleitet.

## A2. hergeleitet (Prosa) – Neue Ausschlüsse aus der Faktorisierung

### A2.1 hergeleitet (Prosa) – Gemeinsamer Abschluss erzwingt dim HP₁=8

Setze Av₀=α v₀ und β=μ−αλ. Aus (18.1) folgt

```
(a_μ−αℓ)v₀∈E,
a_μ E⊆E+ℓFv₀.                                   (18.2)
```

β ist eine nichttriviale Richtung, da λ,μ unabhängig sind. Angenommen, sowohl μ als auch β seien keine Ausnahmerichtungen. Dann liefert zuerst die erste Gleichung in (18.2) den Schluss v₀∈D_β(K′)=J. Damit ℓv₀∈K′. Die zweite Gleichung liefert nun E⊆D_μ(K′)=J. Wiederholung auf J: v₀∈D_β(J)=H, ℓv₀∈J, E⊆D_μ(J)=H. Wiederholung auf H: v₀∈D_β(H)=V₀, ℓv₀∈H, E⊆D_μ(H)=V₀. Das widerspricht dim E=2>1=dim V₀.

Somit muss mindestens eine der beiden Richtungen μ und μ−αλ eine Ausnahmerichtung sein. Insbesondere ist dim HP₁=9 ausgeschlossen, UNABHÄNGIG von ν,ω, von der Sättigung des zweiten Fehlerraums und vom Y-Anteil von E. C6 §4.3 (h*=0, Q14) liefert jetzt

```
dim HP₁=8, ρ_H=4, dim HP₂=13, dim K₂(H)=11.     (18.3)
```

Bei L nicht konstant muss μ oder μ−αλ die einzige mögliche Richtung L₁ treffen (und L₁|Q₂). Bei konstantem L müssen eine oder beide die Faktoren von Q₂ treffen; ein irreduzibles Q₂ entfällt. Diese Ableitung verwendet ausschließlich (18.1), (18.2) und den korrigierten Richtungsabschluss, nicht die unzulässige Diagonalisierung eines ungesättigten E.

Fundstellen: C13 A2, C14 §4, C15 A2, Astra PR 424 „Was von (A-K) ... bleibt“, C6 §4.3 und A1.2 dieser Notiz.

### A2.2 hergeleitet (Prosa) – Ein Eigenvektor des Quotientenkerns

Schreibe M=K″∩F^Ω, N=U⊕Z. Weil d_Ω=1 und R=1, gilt dim M/N=1 sowie

```
N={x∈M:a₁x,a₂x∈M}.
```

Denn der rechte Raum enthält N (K1) und hat wegen R=1 in M genau Kodimension eins. Nach FP3/FP4 zerfallen M und N nach den Stabilisatorblöcken; genau ein Block B* hat lokalen Defekt eins, und die übrigen sind unter allen Faserfunktionen invariant und erfüllen M_B=N_B. Auf B* ist a_μ konstant, Wert t*. Dort ist b₀ nicht affin in a; auf den anderen Blöcken stabilisiert b₀ den Raum M_B.

**Bedingtes Hilfslemma (18.4).** Sei 0≠v∈L₀∩U, und sei (a_γ−t)v=0 für eine nichttriviale Richtung γ. Dann gilt:

```
[b₀v]≠0 in M/N  ⇒ γ∥μ,
γ nicht parallel μ ⇒ b₀v∈N.                    (18.4)
```

Denn b₀v∈M und (a_γ−t)b₀v=0. Ist seine Klasse nicht null, spannt sie M/N auf und wird von T_γ auf null abgebildet. Wegen R=1 ist die Nullrichtung der beiden T_i gerade μ.

**Wichtige Grenze:** [b₀v₀]≠0 ist hier NICHT aus v₀∈L₀∩U bekannt. Die Gleichheit Ξ(b₀v₀)=v₀ in C10 §4/C11 §2 war dort zulässig, weil v₀∈J bereits hergeleitet war (b₀v₀=Θ(v₀,0,0)). Hier wissen wir zunächst nur v₀∈S=K′; T17 liefert für allgemeines v∈S nur Ξ(b₀v)−v∈Ξ(K″)=L₀. Insbesondere wäre es ein Fehler, (18.4) ohne die Nichtnullheitsvoraussetzung anzuwenden. Den während der Bearbeitung zunächst angekündigten Ausschluss von (0,2) nehme ich deshalb zurück.

Zwei weitere einfache Blockfolgen werden benötigt:

* Ist 0≠w∈U ein a_μ-Eigenvektor und B(w)≠0, muss w auf B* eine nichtnullige Komponente haben und sein Eigenwert muss t* sein. Andernfalls liegt seine Unterstützung ausschließlich in Blöcken, auf denen b₀ den Raum M_B stabilisiert, also b₀w∈M und B(w)=0.
* Hat ein solcher Eigenvektor mit B(w)≠0 zusätzlich c_μw=0, muss B* der feste linke Rang-zwei-Block (Grad null) aus FP5 sein. Zum Nachweis: Im Grad-eins-Fall ist der primitive linke Nullvektor der Rohmatrix n(z)=n₀+zn₁ mit unabhängigen n₀,n₁. Für jede Rohspalte A+zB auf B* gelten n₀·A=0, n₁·B=0 und n₀·B+n₁·A=0. Wäre n(z)·B=0, lägen A und B beide im eindimensionalen gemeinsamen Kern von n₀,n₁, also hätte der Summand Rang höchstens eins. Das widerspricht ω∈Ω. Der Nullvektor n(z) ist auf B* proportional zu (−t*,μ₁,μ₂); deshalb ist n(z)·B bis auf einen nichtnulligen Faktor gleich (A₀+zB₀)c_μ. Somit ist c_μ an jeder Ω-Stelle des bewegten Blocks nichtnull. Der feste Block ist zwingend, sobald w auf B* nichtnull und c_μw=0 ist. Dies benutzt FP5 im gegebenen Rahmen, nicht seine bedingte Umnormierung.

Fundstellen: C13 A2, C12 D1a, C8 FP3–FP5, C10 §4 und C11 §2, Übergabe L1/T7/T17, Astra (3)/(4a,c).

### A2.3 hergeleitet (Prosa) – Gesättigte und teilweise gesättigte Zweige (Korrektur C15 A2.2)

Setze W_err=w_λ(C) (nicht der Graphraum W in Teil B), ω=dim W_err. Die gemeinsame Ableitung auf C ergibt, erst in den ursprünglichen Koordinaten und dann durch Linearkombination,

```
w_μ=A w_λ,  w_i=−c_iψ auf C,
A(w)=(c_μ/c_λ)w  für w∈W_err,
ψ(C)=−W_err/c_λ,
W_err⊆E∩U, ω≤2−ν.                              (18.5)
```

Das gilt auch bei z-abhängigem μ, weil μ nicht differenziert wird. Die Einschränkung von A auf ganz E darf daraus nur bei W_err=E als punktweiser Multiplikator identifiziert werden. Dies ist genau Astras Präzisierung in PR 424.

**(ν,ω)=(0,2).** W_err=E⊆U. Beide Multiplikatoren f=c_μ/c_λ und a_μ−ℓ f stabilisieren E. Die Spektralprojektoren liefern eine gemeinsame Eigenbasis e₁,e₂ mit

```
Ae_j=f_j e_j,
(a_μ−f_jℓ−t_j)e_j=0.
```

Die Richtungen μ−f_jλ sind in der korrigierten Ausnahmemenge aus A1 enthalten. Da rk A≤1, ist mindestens ein f_j null. Zwei Alternativen bleiben:

(i) f₁=f₂=0. Dies ist zwingend, wenn L nicht konstant ist oder Q₂ nur einen Linearfaktor bis Proportionalität besitzt. Dann A=0 und t₁≠t₂, sonst hätte ein Eigenraum in K′ Dimension zwei, entgegen A1.2. Nur eine Eigenlinie kann B* treffen (Niveau t*), und weil rk B|E=1, muss genau diese ein nichtnulliges B-Bild besitzen. Die andere Eigenlinie ist L₀, liegt auf dem anderen Niveau und erfüllt b₀L₀⊆N. Auf ganz E gilt c_μE=0, also erzwingt die erste Eigenlinie nach A2.2 den festen Block. Wie in C15 A2.2 gilt u_λ(h₀)≠0: Andernfalls ergäbe die Kommutatoridentität u_λ(a_μh₀)=0; beide ψ-Werte liegen auf supp(E), wo c_μ=0. Die ψ-Identität liefert c_μh₀=0 und widerspricht T7 auf den beiden Koszul-Kopien.

(ii) Genau ein f_j≠0. Das ist nur bei konstantem L mit zwei verschiedenen Linearfaktoren von Q₂ möglich. Die beiden Richtungen sind μ und μ−f_jλ. Weil im A=L₀, ist die Eigenlinie mit f_j≠0 gerade L₀; (18.4) erzwingt b₀L₀⊆N. Die andere Linie hat f=0, B(e)≠0 und a_μ-Eigenwert t*, trifft also B*. Auf ihr ist c_μe=0. Wieder ist der feste Block zwingend. Insbesondere liegt die Nichtnull-Eigenlinie von A außerhalb B*, da c_μ auf dem festen Block null ist.

Damit bleiben beide Alternativen offen, aber gemeinsam gilt die zusätzliche notwendige Bedingung

```
(ν,ω)=(0,2) ⇒ FP5 Grad 0, b₀L₀⊆N.            (18.6)
```

Ein allgemeines Verbot L₀∩U∩b₀^{-1}N≠0 in diesem Profil würde den ganzen gesättigten Zweig ausschließen. Es ist hier nicht hergeleitet.

**(ν,ω)=(1,1).** W_err=E∩U ist eine Gerade. A(W_err)⊆W_err folgt aus (18.5), weil die Multiplikation auf Ω getragen bleibt und in E liegt. Ebenso stabilisiert a_μ−ℓ A diese Gerade. Also hat jeder 0≠w∈W_err einen Annullator

```
(a_μ−fℓ−t)w=0, Aw=f w.
```

Die Richtung μ−fλ muss in A1s Ausnahmemenge liegen. Ist W_err≠L₀ (also t_W=1), so erzwingt im A⊆L₀ den Wert f=0; B(w)≠0 erzwingt das Niveau t*, und c_μw=0 erzwingt FP5 Grad 0. Ist W_err=L₀ (t_W=0), darf f≠0 nicht ausgeschlossen werden. In diesem Fall folgt bei f≠0 aus (18.4) b₀L₀⊆N; bei f=0 ist μ eine Ausnahmerichtung, ohne gesicherten Schluss auf das Niveau. Anders als in der früheren Zusatzspalte gibt es also keine allgemeine Eindeutigkeit der speziellen Richtung.

**(ν,ω)=(0,1).** W_err ist nur eine echte Gerade in E, nicht ganz E∩U=E. Die Multiplikatorgleichung auf W_err gilt, aber die Stabilität unter A und a_μ−ℓ A fehlt im Allgemeinen. Selbst wenn A=0 ist, hat man zwar die a_μ-invariante Eigenbasis von E mit verschiedenen Niveaus; das beweist nicht, dass W_err selbst eine Eigenlinie ist. In diesem Teilzweig A=0 gilt wie oben b₀L₀⊆N. Ist zusätzlich t_W=1, trifft W_err den Ausnahmeblock und c_μW_err=0 erzwingt den festen Block. Ohne A=0 folgt dies nicht allgemein.

Fundstellen: C14 §1, C15 A2/A2.2, C10 §1 (Kommutator und ψ), C8 FP3–FP5; PR 424, „Was von (A-K), der Diagonalisierung und A15.2 bleibt“, Nr. 1–2. Die Herleitungen (18.4), (18.6) sind oben vollständig ausgeführt.

### A2.4 hergeleitet (Prosa) – Quadratischer Zeuge (Q) und der exakte Kern auf C

Aus L5 und (18.5) folgt

```
b_e+r_e=2+ω,
r_e∈{0,1}, dim E_e=r_e,
dim(C∩H_e)=2−ω.
```

Für dim E_e=r_e benutzen wir E_e⊆S∩L₀ und die generische Richtung (Q46 bzw. L6). Nach Q18:

```
6(4−b_e) ≤ dim H_eP₂ + ν + 3r_e ≤ 13+ν+3r_e.   (18.7)
```

Astra (Q) liefert für k unabhängige Vektoren in ψ(C) mit nichtnulligen affinen Annullatoren

```
dim K₂(C)=12−dim CP₂ ≤ ν+6ω−k.                 (18.8)
```

Der Quellraum des Ω-Zeugen ist Sym₃(ψ(C)) der Dimension 6ω, und zu jedem der k Annullatoren gehört ein unabhängiges symmetrisches Kernelement p_j l_j l_j^t. Die Y-Komponente kostet q_Y=ν. Bei (0,2) ist k=2, bei (1,1) k=1; bei (0,1) ist k=1 nur bei einem zusätzlich nachgewiesenen Annullator der ψ-Geraden verfügbar. Bei ω=0 ist k=0. Dies liefert höchstens zehn bzw. sechs statt zwölf bzw. sieben Zeugendimensionen. Anders als im m=16-Haushalt ist das für sich allein kein Widerspruch.

Hier lässt sich die linke Seite jedoch genauer bestimmen. Ist C⊆h₀P₁, so gilt dim CP₂=9 nach K35 in Grad drei, also dim K₂(C)=3. Andernfalls besitzt C wegen dim C=2, dim h₀P₁=3 in H der Dimension vier eine Basis

```
x=h₀ f, y=h′+h₀g, f,g∈P₁, f≠0.
```

Die formale quadratische Relation y L f−x(Q+Lg)=0 ist nichtnull. Genauer: Nach (18.3) hat h₀P₃∩h′P₂ Dimension 10+6−13=3, und enthält h′LP₁ der Dimension drei (K35 für h′). Deshalb gilt Gleichheit der beiden Räume. Jede Relation x F+y G=0 mit F,G∈P₂ besitzt daher G=L R mit R∈P₁. K35 in Grad drei auf h₀ ergibt dann die formale Identität

```
f F+(Q+Lg)R=0.
```

Im homogenen Polynomring ist f eine nichtnullige Linearform, auch wenn sie affin konstant ist (dann f∥X₀). Falls f|Q+Lg gilt, ist R frei in P₁ und F eindeutig bestimmt. Andernfalls folgt f|R, also R∈Ff. Folglich exakt:

```
dim K₂(C) = 3  bei C⊆h₀P₁,
          = 3  bei C⊄h₀P₁ und f|Q+Lg,
          = 1  sonst.                           (18.9)
```

Insbesondere dim K₂(C)≥1 in ALLEN fünf noch zu prüfenden Zweigen. Für ω=0 fordert (18.8) dim K₂(C)≤ν. Damit entfällt (0,0), und bei ν∈{1,2},ω=0 muss C⊄h₀P₁ mit f∤Q+Lg gelten. Das ist stärker als die bloße Schnitthypothese aus C15 A3.

Für ω=0,r_e=1 ergibt (18.7) 18≤13+ν+3, also ν=2. Dann ist sogar dim H_eP₂=13=dim HP₂ und dim K₂(H_e)=18−13=5. Der Q17-Zeuge auf K₂(H_e) schöpft die obere Schranke ν+3 dim E_e=5 aus; insbesondere ist die Ω-Restriktion von E_e=L₀ nicht null. Für ν=1,ω=0 gilt also r_e=0 und H_e=C. Bei ν=2,ω=0,r_e=0 gilt ebenso H_e=C.

Fundstellen: Q14/Q17/Q18/Q20, C6 §4.2/4.3, C15 A2, Übergabe L4/L5, PR 424 (Q). Die exakte Berechnung (18.9) benutzt nur die bereits vorhandenen Produktraumdimensionen und formale Teilbarkeit; keine Annahme der Realisierbarkeit eines abstrakten Rangprofils.

## A3. offen – Korrigierte Restliste und kleinste fehlende Aussagen

Alle Zeilen außer (0,0) haben weiterhin ε=2, E=E_λ, dim E=2, t_λ=t_all=1, q_Y=ν, die Faktorisierung (18.1) und den einzigen Ausnahmeblock. NEU ist für alle Zeilen HP₁ der Dimension acht und HP₂ der Dimension 13. Die Richtung μ oder μ−αλ (α mit Av₀=αv₀) muss eine tatsächliche Ausnahme aus A1.1 sein.

| ν | ω | Korrigierte notwendige Zusatzbedingungen | Ergebnis |
|---:|---:|---|---|
| 0 | 0 | C⊆H_e, K₂(C)=0 wäre nötig, tatsächlich dim K₂(C)≥1 | entfällt |
| 0 | 1 | W_err echte Gerade in E; (18.5), (18.8), (18.9); bei A=0 b₀L₀⊆N und bei zusätzlich t_W=1 fester Block | offen |
| 0 | 2 | simultane Eigenbasis; entweder A=0, verschiedene μ-Niveaus, oder L konstant und zwei verschiedene Faktoren von Q₂; in beiden Alternativen (18.6) | offen |
| 1 | 0 | C=H_e, r_e=0, C⊄h₀P₁, f∤Q+Lg, dim K₂(C)=1 | offen |
| 1 | 1 | W_err=E∩U mit Annullatorrichtung μ−fλ; bei t_W=1 f=0 und fester Block; bei t_W=0 ist f≠0 nur mit b₀L₀⊆N möglich | offen |
| 2 | 0 | C⊆H_e, C⊄h₀P₁, f∤Q+Lg, dim K₂(C)=1; bei r_e=1 volle Q18-Sättigung wie oben | offen |

Die Tabelle beschreibt notwendige Bedingungen, nicht fünf konstruierte Brent-Verfahren. Für die offenen Zeilen gilt weiter (18.7), (18.8), und insbesondere die generische gemeinsame Ableitung. Das allgemeine Rang-eins-Lemma A15.2 aus PR 424 ist in diesem Profil einschlägig (s>0); es verbietet jedoch nur ein gemeinsames Fehlerfunktional vom Rang eins, nicht den Rang-zwei-Faktorierungsfall. Eine nochmalige Anwendung des alten (A-K) mit behaupteter Nichtfaktorisierung wäre unzulässig. Das Rangziel ε≤1 bleibt ausreichend, wird hier aber nicht erreicht.

Kleinste konkrete weitere Ziele: Für den gesättigten Zweig genügt der Ausschluss von b₀L₀⊆N (bei L₀⊆U) oder von FP5 Grad 0 in diesem Haushalt. Für die beiden ω=0-Zweige genügt eine Verschärfung von Q17 auf dem gemeinsamen Fehlerkern, welche den verbleibenden einzigen quadratischen Relationsvektor mit verschwindendem Y-Fehler verbindet; der Nullwert der Ω-Zeilen steht schon fest. Für eine gemeinsame Lösung aller fünf Zeilen wäre zu zeigen, dass (18.1) zusammen mit den speziellen Richtungsquotienten, den Brent-Gruppen und (18.3) keinen zweidimensionalen Fehlerraum zulässt. Aus den bisherigen skalaren Budgets folgt das nicht.

# Teil B – m=10, Fall 1, t=9 (kurz)

## B1. hergeleitet (Prosa) – Generische Invertierbarkeit ohne Frobenius

Astras `schluss.md` nutzt die Frobeniusquadrate und den speziellen Kern von MT aus der Charakteristik-2-Konfiguration. Diese Beschreibung des Kerns gilt für C17 nicht. Es gibt aber einen anderen, rein linearen Weg zur Invertierbarkeit bei 2≠0; er gilt sogar ohne (V1).

Wie in C16 (16.3) und C17 §1 gilt auf Y

```
F^Y=W⊕βW, β=b₀|Y,
β²w=S₀w+βTw.
```

T,S₀ erhalten die Faserblöcke W_P. Fixiere einen Block mit d_P=d_P^0>0 und |Y_P|=2d_P. In den konstanten Rohkoordinaten aus C17 §5.1 ist der Blockraum W_P^0 konstant (die Y-Faserpunkte sind unabhängig von z), und W_P=D_z^{-1}W_P^0. Schreibe G für eine konstante 2d_P×d_P-Basismatrix von W_P^0, A,B für die diagonalen Rohmultiplikatoren A₀,B₀ auf diesem Block und D_z=A+zB. Somit β=B/D_z, koordinatenweise. Da die Diagonalmultiplikatoren vertauschen, gilt aus der direkten Summe

```
det[D_z G, B G]=det[A G, B G]≠0.
```

Ich zeige det[D_z²G,B²G]≠0 über F₀(z). Subtraktion von z² mal den letzten d_P Spalten von den ersten liefert

```
det[D_z²G,B²G]=det[(A²+2zAB)G,B²G].
```

Ist B überall nichtnull, ist der höchste Koeffizient (2z)^{d_P} mal det[ABG,B²G]; er ist nichtnull, denn diese Matrix ist B mal [AG,BG]. Auch Nullstellen von B sind zulässig: Sei I₀={B=0} von Größe q. Dort ist A nichtnull und die Einschränkung von G hat Rang q, da [AG,BG] invertierbar ist. Wähle eine konstante Basis G=(G₁,G₂) mit q Spalten in G₁, invertiblem G₁|I₀, und G₂|I₀=0. Entwickle beide Determinanten nach den Zeilen I₀. Auf I₁=Y_P\I₀ bleibt für den höchsten Koeffizienten von Grad d_P−q die Matrix [ABG₂,B²G]|I₁, multipliziert mit 2^{d_P−q} und einem nichtnulligen Minor von A²G₁|I₀. Auf I₁ ist B invertierbar, und nach Division durch B ist die erste Matrix genau [AG₂,BG]|I₁. Deren Determinante ist nichtnull durch dieselbe Zeilenentwicklung von det[AG,BG]. Das schließt auch q=d_P ein. Der höchste Koeffizient ist also bei 2≠0 nichtnull.

Damit ist W_P⊕β²W_P direkt. Für w∈ker T_P gilt β²w=S₀w∈W_P; aus der Injektivität der Paarabbildung (w₁,w₂)↦w₁+β²w₂ folgt w=0. Also

```
T_P ist invertierbar für jede Faser,
T ist invertierbar auf W.                       (18.10)
```

Dies ist eine Aussage am generischen z, nicht für jede Spezialisierung von z. Das lokale Beispiel mit β=(t,−t) aus C16 widerlegt sie deshalb nicht: Eine Spezialisierung des Determinantenpolynoms kann null sein. In Charakteristik zwei verschwindet gerade der entscheidende Faktor 2^{d_P−q} für d_P>q, sodass dieses Argument Astras dortige Frobeniusrechnung nicht ersetzt. Es wurde kein Rahmenwechsel vorgenommen.

Fundstellen: C16 (16.3)/(16.5), C17 §§1,5.1 (konstante Rohkoordinaten), Übergabe §5.1, Astra schluss.md „Ein einzelner Faserblock“. Die Determinantenrechnung (18.10) ist hier ausgeführt.

## B2. hergeleitet (Prosa) – Konsequenz für den t=9-Haushalt, Grenze des Transfers

Nach C17 (17.2) und §3.3 ist Γ|W_P injektiv. Denn der Lift eines w∈W_P∩ker Γ läge in H_{K′}=J und besäße einen linearen Annullator, entgegen K35a. Mit (18.10) folgt das genaue Gegenstück zu Astras Schnittbedingung:

```
W_P∩ker(ΓT)=0  für jede Faser P,
im ΓT=im Γ,  rk ΓT=rk Γ.                       (18.11)
```

Die drei Graphzeilen (17.1) und die Konikenbedingung (17.3) gelten weiterhin. Insbesondere ist der Drei-Punkte-Filter im t=9-Zweig mit (V1) gültig. Für eine zusätzliche konkrete Rangprüfung schreibe in den konstanten Ω-Koordinaten von C17 §4.1 h_l=D_z h̃_l für die drei Basisvektoren von H. Definiere die konstanten 11×18-Matrizen M₀,M₁,M₂ auf H⊗P₂ durch die Koeffizienten der Rohgraphwerte:

```
M₀(h_l,f)=h̃_l f(A_roh),
M₁(h_l,f)=h̃_l [X]f(A_roh+XB_roh),
M₂(h_l,f)=h̃_l f(B_roh).
```

Dann sind die drei Graphzeilen auf HP₂|Y nach Ausgabeskalierung mit D_z gerade M₀+zM₁+z²M₂, M₁+2zM₂ und −M₂. Wegen dim(HP₂|Y)=18, dim W=19 und (18.11) muss mit r_Γ=rk Γ gelten

```
r_Γ−1 ≤ rk(M₁+2zM₂) ≤ r_Γ.                    (18.12)
```

Im t=9-Haushalt ist C_J=W^0 nach C17 (17.9), also gilt zusätzlich die exakte konstante Rangformel

```
r_Γ=rk [A₀q, B₀q−A₀p_β, B₀p_β]|Ω.            (18.13)
```

Die im Auftrag gemeinte Rangzahl neun aus Astras Schluss stammt dagegen aus dem speziellen neun-dimensionalen Ableitungsbild der char-2-Relation. Für C17 ist ein solcher Rang von ΓT nicht bekannt; insbesondere folgt aus t=9 (Rang von J|Ω+π(J)|Ω) nicht r_Γ=9 (Rang des Graphen). Die Relation zwischen (18.12), (18.13), der Konikenbedingung und der einzigen kubischen Relation ist weiter offen. Ein Ausschluss des t=9-Haushalts wird durch (18.10) allein nicht geliefert. Das Ergebnis ist ein allgemeinerer Invertierbarkeitssatz, nicht die Übertragung des charakteristik-2-spezifischen Rangschlusses.

Fundstellen: C17 (17.1)–(17.3), §4.1, (17.9); C16 (16.3)/(16.5); K35a; Astra schluss.md.

## Status und Quellen – offen

Hergeleitet (Prosa): Astras Richtungsfehler bestätigt und der korrigierte Abschluss einschließlich der tatsächlichen Richtungsbedingungen formuliert; der Rang-zwei-Faktorierungsfall erzwingt HP₁ der Dimension acht und HP₂ der Dimension 13, weshalb (ν,ω)=(0,0) entfällt. Im gesättigten Zweig folgt (18.6), NICHT sein vollständiger Ausschluss. Für ω=0 ist der quadratische Relationskern auf C exakt auf eine Dimension eingeschränkt. In Fall 1 ist T im generischen Rahmen invertierbar, mit (18.11)–(18.13) als weiteren notwendigen Rangbedingungen. Offen bleiben die fünf Zeilen aus A3 und der t=9-Haushalt. Der während der Bearbeitung angekündigte Ausschluss von (0,2) wurde wegen der fehlenden Nichtnullheit von [b₀v₀] in M/N zurückgenommen; dies ist keine etablierte Eigenschaft der vorliegenden Daten. Keine numerischen Tensorversuche, kein Lean, keine Repo-Änderung, keine Neuheitsbehauptung. Unabhängige Lesung insbesondere von (18.2), (18.6), (18.9) und (18.10) erbeten.

Quellen (Lesestände siehe §0; C-Dateien relativ zu erkundung/steigung-150-31/quadratisch/):

- `erkundung/astra-lage-4/gegenlesen.md`, „Fehlerkerne bei positivem Defekt“, „Fehlerbilder bei größerer Breite“ und Korrektur C17 §5.2, PR 423 Kopf d09dac6.
- `erkundung/astra-lage-4/schluss.md`, „Ein einzelner Faserblock“, PR 423 Kopf d09dac6.
- `erkundung/astra-rangschranke/openrouter/antwort.md`, „Was von (A-K), der Diagonalisierung und A15.2 bleibt“, (Q), Nr. 1–3, PR 424 Kopf 2e274ce.
- `chatgpt-15-m10-m11-fehlerkerne.md`, A1–A3, B1/B3.
- `chatgpt-14-m16-abschluss-m10-kopplung.md`, §§1–4 (gemeinsame Ableitung, Koszul-Sättigung, Faktorierung).
- `chatgpt-13-m16-m10-restfaelle.md`, A0–A2, (A-K).
- `chatgpt-12-d1-vier-luecken.md`, D1a; `chatgpt-8-rangschranke.md`, FP3–FP5.
- `chatgpt-10-m10-fall2-kopplung.md`, §§1–4; `chatgpt-11-m10-starrheit.md`, §2.
- `chatgpt-6-m10.md`, §4.2–4.3; `chatgpt-4-kette.md`, K35/K35a.
- `chatgpt-2-606-125.md`, Q14/Q17/Q18/Q20; `chatgpt-3-ausrichtung.md`, R1.
- `chatgpt-16-m10-kubische-relation-y-transfer.md`, (16.3)/(16.5)–(16.8).
- `chatgpt-17-m10-inzidenzen-richtungsabschluss.md`, (17.1)–(17.3), §§3.3,4.1,5.1/5.2, (17.9).
- `erkundung/steigung-150-31/uebergabe-chatgpt.md`, T7, T17, K1, D2*, L1, L4–L6; `erkundung/astra-lage-3/antwort.md`, (3), (4a,c).
