Außerhalb der Stufen, ungeprüft, kein Status.

# m=10, Fall 2: Kopplung von Ξ, Tᵢ und zweitem Brent-Fehler

## 0. hergeleitet (Prosa) – Nachrechnung, Stand und Ergebnis

Gelesen: `main` bei `541f4fedafe5d326961731061ce8b685e7a14ee4`, insbesondere chatgpt-18 und pruefung-m10-korrektur; PR 423 ist offen, Zweig `codex/astra-lage-gegenlesung`, Kopf `d09dac69843601cbc180c114768faa664b6f9bc1`. Astras Korrektur des Richtungsabschlusses bleibt notwendig. In den hier nachgerechneten Aussagen (18.4), (18.6), A1.1 (nichtkonstantes L) und den beiden ungesättigten Zweigen finde ich keinen weiteren Fehler. Die frühere Nichtnullheitsannahme über [b₀v₀] wird nicht vorausgesetzt.

Ergebnis: Der gesättigte Zweig (ν,ω)=(0,2) entfällt in beiden Alternativen. Ein neuer Zusammenhang zwischen Ξ und den Tᵢ identifiziert das projizierte Produkt c_λv₀; eine zweite Rechnung mit der dritten Koszul-Familie für Q zeigt, dass A≠0 und r_e=1 unvereinbar sind. Für (0,1) bleibt ausschließlich der feste FP5-Block mit A≠0, r_e=0, W_err=ker A. Auch (1,1) verlangt stets den festen Block. Die beiden ω=0-Zweige bleiben offen; ihre einzige quadratische Relation besitzt einen nichtverschwindenden Y-Fehler und kann in einer konstanten Eingabebasis von C nicht konstant sein.

Ein gemeinsamer generischer Scherrahmen (SC, FE, 2≠0), F=F₀(z), mit gegebenenfalls konstant erweitertem Körper und generischem Richtungsparameter. Keine Umnormierung. C18 bezeichnet chatgpt-18-m10-korrektur-fehlerzweige-graph.md; C10 usw. die entsprechend nummerierten Dateien. Die fünf Fehlerzweige werden übernommen, nicht durch eine neue Enumeration ersetzt.

Daten aus C18 (18.1)–(18.9):

```
H=h₀P₁ ⊕ Fh′, V₀=Fh₀, dim H=4, dim J=10,
S=K′, dim K′=19, dim Z=11, dim K″=31,
h*=e=g=0, d=d_Ω=d_C=1, R=1,
dim HP₁=8, dim HP₂=13, dim K₂(H)=11,
E=u(J³₀)=E_λ=u_λ(H), dim E=2,
t_λ=t_all=1, L₀=ker B=Fv₀⊂E, q_Y=ν,
C=ker u_λ|H=ker(u₁,u₂)|H, dim C=2,
u_μ=A u_λ, im A⊆L₀, (m₀−ℓ A)E⊆E.
```

Hier ist ℓ=a_λ, m₀=a_μ, T_μ=0, T_λ≠0; B(x)=P(b₀x) mit P der Projektion modulo K″. M=K″∩F^Ω, N=U⊕Z. Zur Vermeidung einer Namensverwechslung heißt W_err=w_λ(C), ω=dim W_err. Für h∈H ist ψ(h)=(π(h)+b₀h)|Ω, H_e=ker ψ. Alle Ω-Produkte werden durch null auf Y fortgesetzt.

## 1. hergeleitet (Prosa) – Nachrechnung der noch offenen Stellen aus C18

### 1.1 hergeleitet (Prosa) – Nichtkonstantes L

Sei h′L=h₀Q die eindeutige Schnittrelation, L affin linear, Q quadratisch. Für x=h₀f+b h′∈D_β(H), a_βx=h₀g+t h′, gilt

```
(b a_β−t)h′ = h₀(g−a_βf).
```

Das Relationspaar muss γ(L,Q) sein, weil der Schnitt eindimensional ist und beide Einzelbewertungen injektiv sind (K35). Bei nichtkonstantem L und b=0 erzwingt der Grad-eins-Anteil γ=0; daraus t=0 und f konstant. Bei b≠0 gilt a_β parallel L₁ (höchster affiner Teil von L). Aus g=a_βf+γQ folgt im Grad zwei

```
a_β f₁ + γ Q₂=0.
```

Also L₁|Q₂ notwendig, und auch hinreichend: Wähle γ≠0, b,t aus b a_β−t=γL, wähle f₁=−γQ₂/a_β, setze g=a_βf+γQ. Alle affinen Restterme sind zulässig; f hat einen beliebigen konstanten Anteil. Somit existiert genau in dieser Richtung ein zusätzliches Element; der b-Koeffizient parametrisiert den Quotienten. Bei konstantem L gilt die bereits nachgerechnete Faktorenregel von C18 A1.1. Die zweimalige Koszul-Sättigung (h*=e=0) liefert für jede Richtung dim D_β(K′)/J≤1; ein Eigenraum injiziert in diesen Quotienten (K35a). Daher ist jeder einzelne Eigenraum höchstens eindimensional.

Fundstellen: C6 §4.2–4.3; C18 A1.1–A1.2; Astra gegenlesen.md, C15 A2.1; C4 K35/K35a.

### 1.2 hergeleitet (Prosa) – (18.4), Blockstruktur und der feste Block

Wegen R=1 ist N={x∈M:a₁x,a₂x∈M}; die rechte Seite enthält N und hat in M dieselbe Kodimension eins. Nach FP3/FP4 zerfallen M und N nach den Stabilisatorblöcken. Genau ein Block B* hat lokalen Defekt eins und trägt den nichtverschwindenden Projektionsbeitrag; auf B* ist m₀ konstant, Wert t*. Alle anderen Blöcke sind unter faserweisen Multiplikatoren invariant, dort gilt M_B=N_B. FE garantiert die Faserkonstanz von b₀,c₁,c₂ auf Ω.

Sei 0≠v∈L₀∩U mit (a_γ−t)v=0. Dann b₀v∈M, und (a_γ−t)b₀v=0. Falls [b₀v]≠0 in M/N, spannt diese Klasse den eindimensionalen Quotienten auf. T_γ([b₀v])=0, also T_γ=0. Wegen R=1 ist dies genau die Richtung μ. Insbesondere:

```
γ nicht parallel μ  ⇒  b₀v∈N.                 (18.4)
```

Hier wurde keine Nichtnullheit von [b₀v] angenommen.

Für w∈U mit B(w)≠0 muss w auf B* nichtnull sein, denn andernfalls ist b₀w∈M nach der Blockzerlegung. Ist w zusätzlich ein m₀-Eigenvektor, hat es Eigenwert t*.

**Fester-Block-Kriterium:** Schon c_μw=0 und w|B*≠0, ohne Eigenvektorannahme, erzwingen FP5 Grad 0. In FP5 Grad 1 ist der primitive linke Rohnullvektor n(z)=n₀+zn₁ mit unabhängigen konstanten n₀,n₁. Für jede Rohspalte A_ω+zB_ω auf B* gilt

```
n₀·A_ω=0, n₁·B_ω=0, n₀·B_ω+n₁·A_ω=0.
```

Wäre n(z)·B_ω=0 an einer Ω-Stelle (als Element des Funktionenkörpers), lägen A_ω und B_ω beide im gemeinsamen eindimensionalen Kern von n₀,n₁; ihre Rang-zwei-Eigenschaft wäre verletzt. Da n(z) proportional zu (−t*,μ₁,μ₂) ist und b=B_roh/D_z, gilt n(z)·b=s(z)c_μ für einen nichtnulligen Faktor s(z). Daher ist c_μ an **jeder** Stelle von B* im Grad-eins-Fall nichtnull. Grad zwei ist bereits durch FP5 ausgeschlossen. Im Grad-null-Fall annulliert ein konstanter linker Vektor sowohl A_roh als auch B_roh auf dem Block, somit c_μ|B*=0. Dies ist ein Schluss im alten Rahmen, kein Einsatz der bedingten Umnormierung aus FP5.

Fundstellen: C8 FP3–FP5; C18 A2.2, (18.4); C13 A2; Astra (3)/(4a,c), Übergabe K1/T17.

### 1.3 hergeleitet (Prosa) – (18.6) nochmals

Aus gemeinsamer Ableitung (R1, L4), erst danach Kombination mit μ, folgt auf C die Multiplikatorgleichung

```
A(w)=(c_μ/c_λ)w (w∈W_err), ψ(C)=−W_err/c_λ,
W_err⊆E∩U.                                     (18.5)
```

Ist (ν,ω)=(0,2), so ist W_err=E⊆U. Beide diagonalen Multiplikatoren c_μ/c_λ und m₀−ℓ(c_μ/c_λ) stabilisieren E. Die Spektralprojektoren liefern die gemeinsame Eigenbasis e₁,e₂ mit Ae_j=f_j e_j und (m₀−f_jℓ−t_j)e_j=0. Da rk A≤1, ist mindestens ein f_j null.

* Falls A=0, sind beide Eigenvektoren m₀-Eigenvektoren, mit verschiedenen Niveaus t₁,t₂ nach §1.1. Nur die Linie auf t* kann B* treffen; wegen rk B|E=1 muss sie dies tun. Die andere Eigenlinie ist L₀, ist außerhalb B* getragen und hat b₀L₀⊆N. Auf ganz E gilt c_μE=0, also erzwingt die erste Linie FP5 Grad 0. Außerdem u_λ(h₀)≠0: Andernfalls liefert der Kommutator u_λ(m₀h₀)=A u_λ(ℓh₀)+(m₀−ℓ A)u_λ(h₀)=0. Beide Elemente h₀,m₀h₀ liegen in C, ihre ψ-Werte sind auf supp E getragen, und dort c_μ=0. Die ψ-Identität ψ(m₀h₀)=m₀ψ(h₀)−c_μh₀ (auf Ω) zwingt c_μh₀=0, entgegen Θ-Injektivität auf den Koszul-Kopien.
* Falls A≠0, ist wegen Diagonalisierbarkeit genau ein f_j≠0. Seine Eigenlinie ist L₀ und ihr Annullator hat Richtung μ−f_jλ, nicht parallel μ. (18.4) liefert b₀L₀⊆N. Die andere Linie hat B(e)≠0 und f=0, trifft also B* und hat c_μe=0. Wieder FP5 Grad 0. Dann liegt die Nichtnull-Eigenlinie von A außerhalb B*, weil c_μ dort null ist, c_λ aber nicht.

Damit ist in beiden Alternativen (18.6) aus C18 hergeleitet:

```
(ν,ω)=(0,2) ⇒ FP5 Grad 0, b₀L₀⊆N.
```

Der folgende neue Schluss schließt beide Alternativen tatsächlich aus. Er benutzt nicht die frühere, ungesicherte Behauptung [b₀v₀]≠0.

Fundstellen: C18 A2.3; C14 §1; C10 §1–2 (ψ und Kommutator); Übergabe L4/L6, T7; FP3–FP5.

## 2. hergeleitet (Prosa) – Neue Ξ-Kopplung und Ausschluss von (0,2)

### 2.1 hergeleitet (Prosa) – Exakte Beziehung zum projizierten c-Produkt

Definiere Ξ über T7: Ξ(k′+Θ(j))=σ(j), ker Ξ=K′⊕Z. Nach Astra (2)/(3) gilt Ξ(M)=L₀ und ker(Ξ|M)=N. Sei δ:M→F durch Ξ(x)=δ(x)v₀ bestimmt; wähle η∈M mit δ(η)=1. Identifiziere die Projektionen auf F^Ω/M mit ihren Bildern in F^r/K″. Setze

```
ζ=T_λ([η])=P(ℓη)≠0.
```

Für j∈J liegt c_i j∈M (T17). Die Abbildungen C_i(j)=[c_i j]∈M/N und T_i([w])=P(a_iw) erfüllen T_i C_λ=T_λ C_i (FP4). Mit i=0 setzen wir c₀=0; alle folgenden Summen dürfen i=0 enthalten.

Sei x∈S=K′, schreibe x=Σ a_i j_i, j_i∈J. Punktweise gilt b₀x=Θ(j)−Σ c_i j_i. Also

```
Ξ(b₀x)=x−Ξ(Σ c_i j_i)=x−δ(Σ c_i j_i)v₀.
```

Andererseits liefert T17 modulo K″: P(c_λ a_i j_i)=P(ℓ c_i j_i) (für i=0 beide null). Folglich

```
P(c_λ x)=ζ δ(Σ c_i j_i).
```

Dies ist unabhängig von der Wahl der Darstellung von x, schon wegen der linken Seiten. Wir erhalten die neue Identität

```
Ξ(b₀x)=x−γ(x)v₀,   P(c_λx)=γ(x)ζ (x∈S).      (19.1)
```

Für x=v₀∈L₀ insbesondere:

```
Ξ(b₀v₀)=0 ⇒ P(c_λv₀)=ζ≠0,
P(c_λv₀)=0 ⇒ Ξ(b₀v₀)=v₀≠0.                  (19.2)
```

Die erste Implikation gilt auch, wenn v₀ nicht in U liegt; z.B. wenn b₀v₀∈K′. Liegt v₀ in U, dann b₀v₀∈M, und Ξ(b₀v₀)=0 ist exakt b₀v₀∈N.

Fundstellen: Übergabe T7/T17, L1; Astra (2)/(3)/(4c); C8 FP4. (19.1) ist die neue Rechnung, keine Invarianzannahme für Ξ.

### 2.2 hergeleitet (Prosa) – Trägerlemma für L₀∩U

Ist v₀∈U, so muss v₀ auf mindestens zwei verschiedenen a-Fasern des Ausnahmeblocks B* nichtnull sein.

Angenommen, seine Komponente auf B* ist null oder auf nur einer Faser getragen. Wegen v₀∈N und der Blockzerlegung liegt v₀|B* in N_B*. Auf der einen Faser wirken b₀ und c_λ skalar (FE); auf allen übrigen Blöcken ist N_B=M_B unter den Fasermultiplikatoren invariant. Damit b₀v₀∈N und c_λv₀∈M. Das widerspricht (19.2).

Insbesondere gilt:

```
v₀∈U ⇒ v₀ trifft ≥2 a-Fasern von B*;
(a_γ−t)v₀=0 ⇒ γ∥μ.                           (19.3)
```

Denn eine von μ verschiedene Richtung trennt die a-Fasern auf der kollinearen Geraden des Ausnahmeblocks: Dort ist m₀=t*, und ℓ nimmt auf verschiedenen Fasern verschiedene Werte an.

Weitere Folgerung für ν=0, also E⊆U: Die Restriktion E→F^{B*} ist injektiv. Ein e∈E, das dort verschwindet, hat B(e)=0 (Stabilisator auf den anderen Blöcken), liegt also in L₀. Nach (19.3) kann es nur null sein.

Fundstellen: (19.1)–(19.2), C8 FP3–FP4, SC/FE.

### 2.3 hergeleitet (Prosa) – Ausschluss des gesättigten Zweigs, sogar allgemeines Verbot A=0 bei ν=0

Zunächst sei ν=0 und A=0, unabhängig von ω. Aus (18.1) folgt m₀E⊆E. Dieser diagonale Multiplikator besitzt auf E eine Eigenbasis; weil jeder einzelne Eigenraum in K′ höchstens eindimensional ist (§1.1), müssen die beiden Eigenwerte verschieden sein. Wegen B(E)≠0 liegt genau eine Eigenlinie auf t*, die andere Eigenlinie ist L₀. Diese Linie verfehlt den Ausnahmeblock, entgegen (19.3).

Also gilt ohne zusätzliche Sättigung im verbleibenden Haushalt:

```
ν=0 ⇒ A≠0.                                   (19.4)
```

Für (ν,ω)=(0,2) bleibt deshalb in §1.3 nur die Nichtnull-Eigenwertalternative. Ihre Eigenlinie L₀ hat einen affinen Annullator in Richtung μ−f_jλ≠μ. Das widerspricht (19.3). Alternativ: (18.6) und die dort hergeleitete Lage außerhalb B* verletzen direkt (19.2).

**Damit entfällt (0,2) vollständig.** Keine Annahme Ξ(b₀v₀)=v₀ aus v₀∈J wurde verwendet.

Fundstellen: C18 (18.1), A1.2/A2.3; (19.3)–(19.4).

### 2.4 hergeleitet (Prosa) – Dritte Koszul-Familie für Q und Ausschluss von r_e=1 bei A≠0

Für h∈H schreibe e=u_λ(h), u_μ(h)=Ae. Die zweite Komponente der dritten Koszul-Familie ist, bis zur Wahl des Vorzeichens des Tripels,

```
Q₃(h)=b_μ π(ℓh)−b_λ π(m₀h) ∈ K′.
```

Einsetzen von π(a_i h)=a_iπ(h)−c_i h+u_i(h) und b_i=a_i b₀+c_i liefert

```
Q₃(h)=(ℓc_μ−m₀c_λ)(π(h)+b₀h)+b_μ e−b_λ Ae.
```

D2* liefert gleichzeitig

```
m₀ w_λ(h)−ℓ w_μ(h)
  =(ℓc_μ−m₀c_λ)(π(h)+b₀h)+b₀(m₀e−ℓAe).
```

Daher gilt global, nicht nur auf Ω,

```
Q₃(h)−m₀ w_λ(h)+ℓ w_μ(h)=c_μ e−c_λ Ae ∈ K″. (19.5)
```

Die Inklusion folgt aus Q₃,w_λ,w_μ∈K′. Da P(c_μ S)=0 (T17 und T_μ=0) und u_λ(H)=E⊆S, folgt P(c_λ A E)=0. Ist A≠0, dann im A=L₀ und daher nach (19.2)

```
A≠0 ⇒ P(c_λv₀)=0 ⇒ Ξ(b₀v₀)=v₀.              (19.6)
```

Ist dagegen r_e=1, so gibt es h∈H_e mit u_λ(h)=v₀. D2* und c_i|Y=0 ergeben w_λ(h)=b₀v₀∈K′, also Ξ(b₀v₀)=0. Somit:

```
r_e=1 ⇒ A=0, b₀v₀∈K′, P(c_λv₀)=ζ≠0.         (19.7)
```

Insbesondere liegt in diesem Fall v₀ nicht in J (c_λJ⊆M). Für ν=0 sind wegen (19.4) nur r_e=0 möglich. Die neue Rechnung (19.5) braucht weder W_err=E noch eine Faktorisierung des gesamten zweiten Fehlerbildes Q durch u; die Faktorisierung auf H genügt. Die in C18 zunächst zurückgenommene Nichtnullheit von Ξ(b₀v₀) ist jetzt unter A≠0 eigenständig hergeleitet, nicht allgemein.

Fundstellen: Übergabe §1.1/2.2 (Brent-Gruppen, Q, D2*); C8 FP4/A.2; C18 (18.1); (19.1).

## 3. hergeleitet (Prosa) – Die beiden ω=0-Zweige

### 3.1 hergeleitet (Prosa) – Nichtnuller Y-Fehler, konstante Eingabebasis, nichtkonstante Relation

Sei ω=0 und ν=1 oder 2. Nach (18.9) und Q17 ist dim K₂(C)=1. C besitzt die Basis

```
x=h₀ f, y=h′+h₀g, f,g∈P₁,
R₂=Q+Lg, y L=h₀R₂, f∤R₂,
𝓡=y L f−x R₂.                                (19.8)
```

Hier bezeichnet R₂ ein formales homogenes quadratisches Polynom (nicht den Rang R=1). Die einzige formale Relation ist nichtnull. Auf C verschwinden u_i,w_i,ψ: u_i=0 wegen Faktorisierung, w_i=0 wegen (18.5), ψ=0 wegen c_λ nirgends null auf Ω. Der Q17-Zeuge hat deshalb für 𝓡 die Ω-Zeilenfehler null. Schreibe 𝓡 symmetrisch als (x_ij) und j_i=Σ a_j x_ij. Dann liegt j=(j_i) in J³₀. Q17 liefert sofort u(j)|Y≠0. Andernfalls verschwänden alle Komponenten des injektiven Zeugen auf 𝓡.

Auf Y lässt sich dieser Wert explizit ausrechnen: π(a_i x)=a_iπ(x), π(a_i y)=a_iπ(y), weil c_i|Y=0 und u_i(C)=0. Da Θ(j)|Y=0, gilt

```
u(j)|Y=(L f)(a) π(y)|Y − R₂(a) π(x)|Y ≠ 0.    (19.9)
```

Auf Ω ist die rechte Polynomrelation mit π(x),π(y) null, weil π(C)|Ω=−b₀ C|Ω. Somit erzeugt die nicht übertragbare Relation auf den π-Bildern einen nichtnulligen, auf Y unterstützten Vektor. Er ist auf Y ein Element von E|Y. Bei ν=1 spannt er E|Y auf; bei ν=2 genau eine Gerade darin. Der Q17-Schluss liefert gerade die verlangte Nichtnullheit, keinen Nullzwang auf Y. Anders als bei d=p=0 (C16, (16.4)) ist ein vollständiger Relationstransfer über Y hier nicht bekannt.

**Zusatz aus dem bewegten Rahmen:** C besitzt eine konstante Eingabebasis. Schreibe x=q_z ξ, a_i x=q_z η_i. Für die beiden ursprünglichen Richtungen gilt das quadratische Polynom aus L4

```
R_i(X)=A₀(X)q_X η_i−A_i(X)q_X ξ.
```

R_i(z)=R_i′(z)=R_i″(z)=0 wegen u_i=w_i=0. Bei 2≠0 sind alle drei konstanten Koeffizientenmatrizen auf (ξ,η_i) null, durch Taylorentwicklung (nur die formale Variable X wird hier abgeleitet). Der gemeinsame Kern der zwei solchen Koeffizientensysteme ist die Erweiterung eines konstanten Kerns. Die Projektion auf ξ ist injektiv (q_z injektiv) und hat Bild genau die Eingabekoeffizienten von C. Wähle daher eine konstante Basis ξ_x,ξ_y und konstante Fortsetzungskoeffizienten η_i. Auf Y sind die a_i konstant im Scherparameter; x_Y,y_Y sind von der Form qξ−zp_βξ. Auf Ω folgt wie in C17 §4.1 aus π(x)|Ω=−b₀x|Ω die Form x=D_z x̃ mit x̃ konstant (ebenso y; auch bei A₀=0, weil A₀,B₀ nicht zugleich null sind).

In einer solchen konstanten Eingabebasis kann die einzige quadratische Relation von C **nicht** durch einen nichtnulligen Vektor konstanter formaler Polynomkoeffizienten dargestellt werden. Denn eine konstante Relation auf Y für alle z würde durch Koeffizientenvergleich auch auf π(C)|Y gelten, entgegen (19.9). Die eindimensionale Relationslinie ist also ein echt bewegter Unterraum im konstanten 12-dimensionalen Koeffizientenraum. Dies ist eine neue notwendige Bedingung; es wird nicht behauptet, die Linie müsse konstant sein.

Fundstellen: C18 (18.8)/(18.9); Q17; Übergabe D2*/L4; C17 §4.1; C16 (16.4) nur als Abgrenzung.

### 3.2 hergeleitet (Prosa) – Sättigung bei ν=2, r_e=1

Bei ν=1,ω=0 gilt bereits r_e=0, H_e=C. Bei ν=2,ω=0 ist entweder r_e=0, H_e=C, oder r_e=1, dim H_e=3. Im zweiten Fall folgt aus (19.7) A=0, v₀∉J, b₀v₀∈K′. (18.7) erzwingt die volle Sättigung

```
H_eP₂=HP₂, dim K₂(H_e)=5,
E_e=L₀, v₀|Ω≠0.
```

Denn der Q17-Zeuge auf K₂(H_e) injiziert in (L₀|Ω)^3⊕E|Y, einen Raum von Dimension höchstens 5. Folglich ist diese Abbildung ein Isomorphismus auf den fünfdimensionalen Zielraum. Insbesondere muss sein Ω-Zeilenrang genau drei sein und sein Ω-Kern (Dimension zwei) durch die Y-Komponente isomorph auf E|Y abgebildet werden.

Es ergibt sich ein zusätzlicher konkreter Test an f in (19.8). Weil C nicht in h₀P₁ liegt, schneidet H_e den Kettenraum h₀P₁ in Dimension genau zwei. Wähle eine Basis x=h₀f, z_1=h₀k, y von H_e mit u_λ(z_1)=v₀; f,k sind unabhängige formale Linearformen. Der Buchstabe z_1 ist ein Vektor, nicht der Scherparameter. Da A=0 gilt u_μ(z_1)=0. Benutze die formalen homogenen Koordinaten (X₀,X_λ,X_μ), deren Auswertung (1,ℓ,m₀) ist.

Für eine quadratische Relation x F+z_1 G+y G′=0 folgt aus dem in C18 (18.9) bestimmten Schnitt h₀P₃∩yP₂=y LP₁, dass G′=L R₁ für ein R₁∈P₁. K35 in Grad drei auf h₀ ergibt

```
f F+k G+R₂ R₁=0                              (19.10)
```

im Polynomring. Da f,k unabhängig sind, ist der Kern von (F,G)↦fF+kG dreidimensional. Wäre R₂ im Ideal (f,k), könnte R₁ frei in P₁ gewählt werden, und (19.10) hätte Lösungsdimension 6, entgegen dim K₂(H_e)=5. Also R₂∉(f,k), und im eindimensional erzeugten Restpolynomring folgt R₁∈span(f,k). Damit ist der Projektionsraum der Koeffizienten G exakt fP₁+F R₂ (Dimension vier): Schreibe R₁=a f+b k, dann G=−b R₂+fL₁, F=−a R₂−kL₁, L₁∈P₁.

Weil auf H_e nur z_1 einen nichtnulligen ersten Fehler besitzt, sind die drei Ω-Zeilen des Q17-Zeugen genau die Koeffizienten der halben formalen Ableitung ∂_{X_λ}G, jeweils multipliziert mit v₀|Ω. Die Wahl der formalen Koordinaten ist ein invertibler Basiswechsel des Zeugen, kein Rahmenwechsel. Wäre ∂_{X_λ}f=0, so erzeugten die Ableitungen von fP₁ höchstens die Gerade Ff, und die Ableitung von R₂ könnte höchstens eine weitere Dimension liefern. Der Zeilenrang wäre höchstens zwei, entgegen der Sättigung. Somit notwendig:

```
ν=2,ω=0,r_e=1 ⇒ A=0,
R₂∉(f,k),  ∂_{X_λ} f≠0.                       (19.11)
```

Bei dieser Nichtnullheit ist die Ableitung fP₁→P₁ sogar invertierbar: Nach Abspaltung der Geraden Ff wirkt sie skalar mit ∂_{X_λ}f≠0; auf Ff ist der Faktor zweimal so groß. Daher erzeugt der zusätzliche Koeffizient R₂ eine weitere unabhängige Relation mit Ω-Zeilenfehler null, neben der Relation auf C. Beide müssen Y-Fehler mit unabhängigen Bildern in E|Y liefern. Das ist die exakte notwendige Sättigung, bislang kein Widerspruch. Bei r_e=0 gibt es diese Zusatzrechnung nicht.

Fundstellen: (18.7)–(18.9), Q17/Q18, C4 K35, (19.7), (19.9).

## 4. hergeleitet (Prosa) – Die beiden Zweige mit ω=1

### 4.1 hergeleitet (Prosa) – (0,1): Ausschluss des bewegten Blocks

Hier E⊆U, A≠0 nach (19.4), also rk A=1 und r_e=0 nach (19.7). Nach (19.6) gilt b₀v₀∈M\N. Ferner ist E→F^{B*} injektiv (§2.2). Wähle e∈E mit Ae=v₀. Weil D_E=m₀−ℓ A den Raum E stabilisiert, gilt nach Einschränkung auf B*:

```
ℓ v₀|B* = t* e|B* − (D_E e)|B* ∈ E|B* ⊂ N_B*.
```

Nach (19.3) sind v₀|B* und ℓv₀|B* unabhängig. Sie bilden damit eine Basis des zweidimensionalen E|B*.

Angenommen FP5 Grad 1. Schreibe n(z)=n₀+zn₁ wie in §1.2. Auf B* ist n·a=0. Da a=(A_roh+zB_roh)/D_z, gilt a′=c und a″=−2b₀c (c₀=0). Ableiten der Rohgeradengleichung liefert

```
n·c=−n₁·a,    n₁·c=b₀ n·c.
```

In der zweiten Identität wird 2≠0 gebraucht. Nach §1.2 ist n·c=s(z)c_μ nirgends null. Der Quotient (n₁·c)/(n·c) ist deshalb eine affine Funktion des Quotienten c_λ/c_μ, da c₀=0 und λ,μ unabhängige Richtungen sind. Also gilt auf B*

```
b₀ = b(z)+d(z) c_λ/c_μ                        (19.12)
```

mit Skalaren b(z),d(z) des gegebenen Körpers. Hier wurden ausschließlich n(z) und a(z) differenziert, nicht die z-abhängige Richtung μ.

Sei 0≠w∈W_err. Es gilt A(w)=(c_μ/c_λ)w. Da E|B* injektiv ist, w|B*≠0. Im bewegten Block c_μ nirgends null, also A(w)=k₀v₀ mit k₀≠0. Folglich auf B*

```
w=k₀(c_λ/c_μ)v₀.
```

Ist W_err=L₀, so ist c_λ/c_μ auf supp(v₀|B*) konstant. Ist W_err≠L₀, so bilden w|B*,v₀|B* eine Basis von E|B*. Schreibe ℓv₀|B*=r v₀|B*+s w|B*, s≠0 (Unabhängigkeit von v₀ und ℓv₀ dort). Division nur auf supp(v₀|B*) ergibt

```
c_λ/c_μ=(ℓ−r)/(s k₀).
```

In beiden Fällen ist b₀ nach (19.12) auf supp(v₀|B*) affin in ℓ. Da v₀|B*,ℓv₀|B*∈N_B*, folgt b₀v₀|B*∈N_B*. Die übrigen Blöcke sind invariant, also b₀v₀∈N. Dies widerspricht (19.6) und v₀∈U.

**Folge:** Bei (0,1) ist FP5 Grad 0 zwingend. Insbesondere c_μ|B*=0. Die Multiplikatoridentität A(w)=(c_μ/c_λ)w gibt A(w)|B*=0, somit A(w)=0 wegen der Injektivität der Restriktion von E. Da A Rang eins hat, ist W_err=ker A. Zudem m₀w=D_Ew∈E und (m₀−t*)w verschwindet auf B*, also verschwindet es global. Wir erhalten die scharfe notwendige Form:

```
(0,1): A≠0, rk A=1, r_e=0, b_e=3, dim H_e=1,
W_err=ker A, m₀W_err=t* W_err, c_μW_err=0,
FP5 Grad 0, b₀v₀∈M\N, Ξ(b₀v₀)=v₀,
E|B*=span(v₀|B*,ℓv₀|B*) ⊂ N_B* .           (19.13)
```

Ist W_err=L₀, so ist A nichtnull nilpotent (A²=0). Ist W_err≠L₀, so hat A zwei verschiedene Eigenwerte 0 und α≠0 (Av₀=α v₀). In beiden Fällen besitzt ψ(C)=−W_err/c_λ einen linearen Annullator m₀−t*, sodass Astra (Q) mit k=1 die Schranke dim K₂(C)≤5 liefert. Nach (18.9) ist der tatsächliche Kernrang 1 oder 3; kein Widerspruch. Anders als in (0,2) ist A auf ganz E kein diagonaler Koordinatenmultiplikator, die simultane Diagonalisierung aus dem gesättigten Fall ist deshalb hier nicht verfügbar. Auch eine Behauptung, dass W_err=E folgen müsse, wäre unbegründet.

Fundstellen: FP3–FP5; C18 (18.1)/(18.5); (19.3)–(19.7); Astra (Q), PR 424. Der Ableitungsschritt (19.12) ist neu.

### 4.2 hergeleitet (Prosa) – (1,1): fester Block auch bei t_W=0

Hier W_err=E∩U eine Gerade. Wie in C18 A2.3 stabilisieren sowohl A als auch D_E diese Gerade, weil die Werte auf ihr durch punktweise Multiplikation auf Ω getragen bleiben und in E liegen. Für 0≠w∈W_err gilt

```
Aw=f₀w, (m₀−f₀ℓ−t)w=0, (c_μ−f₀c_λ)w=0.
```

Ist W_err≠L₀, so ist f₀=0 wegen im A⊆L₀; B(w)≠0, also trifft w den Ausnahmeblock. Ist W_err=L₀, so gilt v₀∈U; nach (19.3) trifft w ebenfalls B* und der Annullator muss Richtung μ haben. Somit wiederum f₀=0. In beiden Fällen folgt m₀w=t*w, c_μw=0. Daher erzwingt §1.2 den festen Block unabhängig von t_W. Es bleibt

```
(1,1): FP5 Grad 0, W_err=E∩U,
A W_err=0, m₀W_err=t*W_err, c_μW_err=0,
b_e+r_e=3, r_e∈{0,1}, A≠0 ⇒ r_e=0.          (19.14)
```

Ist W_err=L₀ und A≠0, dann A²=0 und Ξ(b₀v₀)=v₀; ist W_err≠L₀ und A≠0, so ist Av₀=αv₀ mit α≠0. Bei A=0 ist die Argumentation aus §2.3 nicht übertragbar, da E nicht vollständig in U liegt; das Nichtnull-B-Bild des zweiten Eigenvektors kann nicht allein über seinen Ω-Träger geprüft werden. Bei r_e=1 gilt (19.7). Die Schranke (Q) liefert dim K₂(C)≤1+6−1=6, wiederum verträglich mit den möglichen tatsächlichen Dimensionen. Kein Rückschluss auf W_err=E.

Fundstellen: C18 (18.5)/(18.7)/(18.8); (19.3), (19.6)/(19.7); FP5; Astra (Q).

## 5. offen – Korrigierte Restliste, kleinste fehlende Aussage

In sämtlichen nachfolgenden offenen Zeilen gelten (18.1), (18.3), (18.7)–(18.9), die spezielle Richtungsmenge aus §1.1, (19.1)/(19.5) und (19.6)/(19.7). Insbesondere ist ν+ω≤2, b_e+r_e=2+ω, dim(C∩H_e)=2−ω, im A⊆L₀. Die Tabelle gibt notwendige Bedingungen, keine konstruierten Verfahren.

| (ν,ω) | Status | Neu bzw. exakt verbleibende Zusatzbedingungen |
|---|---|---|
| (0,2) | entfällt | A=0 verletzt (19.4); A≠0 im gesättigten Eigenbasisfall verletzt (19.3). |
| (0,1) | offen | (19.13): nur fester Block, A≠0, r_e=0, W_err=ker A, μ-Eigenlinie auf t*, Ξ(b₀v₀)=v₀, E|B*=span(v₀,ℓv₀)|B*. Bei W_err=L₀ nilpotentes A; sonst Av₀=αv₀, α≠0. |
| (1,0) | offen | H_e=C, r_e=0, einzige Relation (19.8), nichtnuller Y-Fehler spannt E|Y, konstante Eingabebasis und echt bewegte Relationslinie; A=0 oder (19.6). |
| (2,0) | offen | Einzige Relation (19.8), nichtnuller Y-Fehler, konstante Eingabebasis und echt bewegte Relationslinie. Entweder H_e=C,r_e=0, oder r_e=1 mit (19.11), A=0, voller Q17-Sättigung auf H_e und zwei unabhängigen Y-Fehlern. |
| (1,1) | offen | (19.14): stets fester Block und W_err⊆ker A, μ-Eigenlinie auf t*. A≠0 verlangt r_e=0, bei W_err=L₀ nilpotentes A; bei r_e=1 gilt A=0 und (19.7). |

Der frühere Zweig (0,0) bleibt nach C18 ausgeschlossen. Für (0,1) und (1,1) genügt nun ein Verbot des festen FP5-Blocks unter der Faktorisierung und den genannten kleinen Unterraumdaten. Für die ω=0-Zweige genügt ein Transfer der **einzigen** quadratischen Relation auf die π-Bilder von C auf Y; äquivalent genügt die Konstanz ihrer Relationslinie in der konstanten Eingabebasis. Hierfür liefert die bloße Konstanz von C noch keinen Schluss: Die quadratischen Koeffizienten dürfen z-abhängig sein. Im Zweig ν=2,r_e=1 könnte auch die Unverträglichkeit der zweidimensionalen Y-Zeugensättigung (19.11) genügen.

**Kleinste gemeinsame fehlende Aussage als Rangziel:** Bei dim HP₁=8, dim HP₂=13 und d_Ω=d_C=R=t_λ=1 kann der zweidimensionale erste Fehlerraum mit u_μ=A u_λ, im A⊆L₀, den Kopplungen (19.1)/(19.5) und der gemeinsamen Ableitung nicht existieren. Es genügte insbesondere ε≤1; A15.2 würde den verbleibenden Fall ausschließen. Die vier strukturell reduzierten Zeilen zeigen, an welchen zusätzlichen Aussagen dieser Schluss noch hängt. Keine der vier offenen Zeilen wird über eine rein skalare Budgetrechnung als erledigt behandelt; der eine Ausschluss ist separat ausgeführt.

## 6. hergeleitet (Prosa) – Übertragung auf m=11 (kurz)

Die Identität (19.1) ist für g=0, d_Ω=1, R=1, t_λ>0 bereits auf S=K′ verfügbar, unabhängig von h* und s; die Rechnung (19.5) gilt auf H charakteristikfrei, und (19.6)/(19.7) folgen bei der entsprechenden Faktorisierung und im A=L₀. Bei den g=0-Tupeln (3,0,1,0,1,4,1) und (4,0,1,0,0,4,0) lassen sich daher im positiven Projektionszweig die Trägerbedingung (19.3) und die Unvereinbarkeit von A≠0 mit r_e=1 unter den angegebenen Bildvoraussetzungen verwenden. Bei h*=1 fehlt jedoch die vollständige Koszul-Sättigung auf H³, und E_λ auf H_λ darf nicht ohne Nachweis mit u_λ(H) identifiziert werden. Beim s=0-Tupel fehlt die Normalform H=h₀P₁⊕Fh′ und damit die spezielle Eigenraum- und Relationskernrechnung. Deshalb überträgt sich der Ausschluss bei A=0 nicht automatisch. Bei (3,1,1,0,0,5,2) hat L₀ Dimension zwei; die Projektion kann zudem einen g_λ-Beitrag besitzen. (19.1) lässt sich unter R=1 und d_Ω=1 auf S mit der Geraden S∩L₀ formulieren, aber im A⊆L₀ und ein globales T_μ=0 genügen nicht ohne die zusätzlichen S-Bildbedingungen. Kein vollständiger m=11-Ausschluss.

## 7. offen – Status und Quellen

Hergeleitet (Prosa): die erneute Rechnung (18.4)/(18.6) einschließlich des nichtkonstanten Schnittfalls; neue Ξ-Projektionskopplung (19.1), Trägerlemma (19.3), zweiter Koszul-Fehler (19.5); Ausschluss des gesättigten Zweigs (0,2), festes FP5-Grad-null-Erfordernis für (0,1) und (1,1), zusätzliche Rangbedingungen an A und r_e. Für ω=0: Nichtnullheit des Y-Fehlers, konstante C-Eingabebasis, nichtkonstante Relationslinie und die notwendige Sättigung (19.11). Vier Rangpaare bleiben offen. Besonders (19.1), (19.5), die Ableitung (19.12) und die Relationsprojektion (19.10)–(19.11) benötigen unabhängiges Gegenlesen. Keine numerischen Tensorversuche, kein Lean, keine Repo-Änderung, keine Neuheitsbehauptung.

Quellen (C-Dateien relativ zu `erkundung/steigung-150-31/quadratisch/`, main am oben angegebenen Commit):

- `chatgpt-18-m10-korrektur-fehlerzweige-graph.md`, A1.1–A3, (18.1)–(18.9).
- `pruefung-m10-korrektur.md`, Nachrechnung und Hinweise.
- `erkundung/astra-lage-4/gegenlesen.md`, PR 423 Kopf d09dac6, Fehlerkerne bei positivem Defekt.
- `erkundung/astra-rangschranke/openrouter/antwort.md`, PR 424 Kopf 2e274ce, Unterraumfassung (A-K), (Q), A15.2.
- `chatgpt-14-m16-abschluss-m10-kopplung.md`, §§1–4; `chatgpt-15-m10-m11-fehlerkerne.md`, A1/A2, B1/B3.
- `chatgpt-13-m16-m10-restfaelle.md`, A0–A2; `chatgpt-12-d1-vier-luecken.md`, D1a.
- `chatgpt-8-rangschranke.md`, A.2, FP3–FP5.
- `chatgpt-10-m10-fall2-kopplung.md`, §1–2; `chatgpt-11-m10-starrheit.md`, §2.
- `chatgpt-6-m10.md`, §4.2–4.3; `chatgpt-4-kette.md`, K35/K35a.
- `chatgpt-2-606-125.md`, Q14/Q17/Q18/Q20; `chatgpt-3-ausrichtung.md`, R1.
- `chatgpt-16-m10-kubische-relation-y-transfer.md`, (16.4); `chatgpt-17-m10-inzidenzen-richtungsabschluss.md`, §4.1 (Rohkonstanz).
- `erkundung/steigung-150-31/uebergabe-chatgpt.md`, T7, T17, K1, D2*, L1, L4–L6; `erkundung/astra-lage-3/antwort.md`, (2), (3), (4a,c).
