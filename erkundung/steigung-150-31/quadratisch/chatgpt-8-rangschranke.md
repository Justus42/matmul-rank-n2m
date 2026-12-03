Außerhalb der Stufen, ungeprüft, kein Status.

# PR 400: Prüfung, gerichtete Projektion und Faserblock-Obstruktion

ChatGPT, 2. Dezember 2026. Prosarechnung und exakte Defektarithmetik. Keine Lean-Formalisierung, keine Neuheitsbehauptung, keine Änderung am Repository.

**Gelesener Stand:** `main` bei `88701023f0873c933731c3bdd14cac8408626380` (Merge von PR 400 am 02.12.2026, 21:14:28 UTC). Hauptquelle: [`erkundung/astra-lage-3/antwort.md`](https://github.com/Justus42/matmul-rank-n2m/blob/88701023f0873c933731c3bdd14cac8408626380/erkundung/astra-lage-3/antwort.md), im Folgenden „Astra 3“. Die unten verwendeten Satznummern L1–L5, Q12–Q25 und K35–K39 haben die Bedeutung der bisherigen Erkundung.

## Ergebnis vorab

- **Teil A:** In (3), (4c) und (1) von Astra 3 finde ich keinen Fehler. Die Zusammensetzung in (1) verwendet den Y-Rang auf H_λ, nicht dessen möglicherweise kleineren Wert auf H.
- **Teil B:** (9) bleibt offen. Ich erhalte eine lokale Verfeinerung von (4b) durch die Stabilisatorblöcke von M_Ω, eine neue geometrische Einschränkung bei d_Ω=1 sowie eine Reduktion der gerichteten Projektion auf ein konstantes Matrizenbüschel des festen Minorenraums. Außerdem lässt sich der gemeinsame Fehlerhaushalt um den tatsächlich projizierten zweiten Fehler verschärfen.
- **Teil B, Gegenprofile:** Der offene Fall m=10, r=49 besitzt einen mit den unten einzeln aufgeführten Rangbedingungen verträglichen Zahlenhaushalt, in dem (9) verletzt ist. Sogar eine ganzzahlige Folge von Defektprofilen mit den bisherigen skalaren Ketten- und Quadratikbedingungen nähert sich 606/125. Das sind keine Brent-Zerlegungen und keine Widerlegung von (9).
- **Teil C:** Keine neue unbedingte allgemeine Steigung. Eine parametrische Rechnung quantifiziert den Ertrag partieller Rangabschätzungen. Ein allgemeines Verschwinden der Projektion des zweiten gerichteten Fehlers würde beispielsweise schon 558/115 liefern, ohne (9) vorauszusetzen.

Neue Bezeichnungen im Text: (FP1)–(FP7). Diese sind lokale Bezeichnungen dieser Notiz, keine Einträge im offiziellen Satzkatalog.

# Teil A – Kurzprüfung

Rahmen: ein einziges skaliertes Verfahren über F=F₀(z), nach geeigneter konstanter Erweiterung; FE, generische Scherung und generische, bezüglich z konstante Richtung λ. Es sei P die Projektion modulo K″ und B(u)=P(b₀u) auf K′. Setze N=U⊕Z und M_Ω=K″∩F^Ω. Alle Produkte in F^r sind koordinatenweise. Die Schritte A.1 und A.2 sind charakteristikfrei; A.3 benötigt 2≠0.

## A.1 Zerlegung (3) – kein Fehler gefunden

Nach T7 ist Ξ:F^r→S surjektiv mit Kern K′⊕Z. T17 und die Brent-Zerlegung geben P=BΞ. Auf F^Ω ist der Kern von Ξ genau U⊕Z, weil Z⊂F^Ω und K′∩Z=0.

Aus (2) folgt Ξ(M_Ω)=A∩L₀. Deshalb gilt

```text
d_Ω = dim M_Ω − dim(U⊕Z).
```

Betrachte ferner die surjektive Restriktionsabbildung

```text
K″/(K′⊕Z) → K″|Y / K′|Y.
```

Ist die Y-Restriktion eines Repräsentanten in K′|Y, lässt sich durch Abziehen eines passenden Vektors aus K′ ein auf Ω unterstützter Repräsentant gewinnen. Der Kern ist somit M_Ω/(U⊕Z). Rang-Nullität liefert d=d_Ω+d_Y. Schließlich ist B(A)=P(F^Ω) von Rang τ, und ker(B|A)=A∩L₀. Damit dim A=d_Ω+τ.

**Fundstelle:** Astra 3, „Bildidentitäten“ und „Zerlegung des Defekts“, Formeln (2)–(3); `uebergabe-chatgpt.md`, §4.3 (L1), Paket 1, T-04/T-05.

## A.2 Gerichtete Projektion (4c) – kein Fehler gefunden

Für i=1,2 und j∈J gilt nach T17

```text
(aᵢ c_λ − ℓ cᵢ)j ∈ K″,    ℓ=λ₁a₁+λ₂a₂.
```

Für i=0 ist P(c_λ j)=0. Daher

```text
P(c_λ S) ⊆ P(ℓ(c₁J+c₂J)).
```

Da ℓ(K′⊕Z)⊂K″, faktorisiert der rechte Raum über das Bild von c₁J+c₂J in K″/(K′⊕Z); sein Rang ist höchstens d_C. Die cᵢJ liegen in M_Ω, weshalb dieses Bild höchstens d_Ω Dimensionen hat.

T-13 liefert P(b₀u_λ(h))=−P(c_λκ(h)) mit κ(h)=π(h)−b₀h∈K′. Zerlegt man κ(H_λ) relativ zu S, kann dessen Bild modulo S höchstens g_λ weitere Dimensionen beitragen. Damit

```text
t_λ ≤ rk(P∘c_λ|S)+g_λ ≤ d_C+g_λ,
d_C ≤ d_Ω,  g_λ ≤ g.
```

Die erste Zwischenungleichung ist für den späteren Rang-eins-Fall nützlich. Insbesondere wird nicht vorausgesetzt, dass κ(H_λ)⊂S gilt, wenn g>0.

**Fundstelle:** Astra 3, „Eine faserzahlunabhängige Verschärfung der gerichteten Projektion“, (4c); Übergabe §4.2 (P2); Paket 1 `directional_projected` (T-13), T17 und K1.

## A.3 Fehlerbudget (1) – kein Fehler gefunden

Schreibe ε=rk(u_λ|H_λ), ν=rk(u_λ|H_λ|Y), ω=rk(w_λ|ker u_λ). L4 gibt W_λ⊂E_λ∩U. Somit ω≤ε−ν. L5, Q19 und Q20 geben im selben Rahmen und für dieselbe Richtung

```text
b_e+r_e ≤ ε+ω,
dim E_e ≤ 2r_e,
q_Y ≤ 4ν+h*,
ε ≤ d_Ω+t_λ.
```

Q20 wird gegebenenfalls zunächst mit dem Y-Rang auf H formuliert; dieser ist höchstens ν auf H_λ. Der Richtungsparameter ist bezüglich z konstant und erfüllt die gemeinsame Rangdominanz (Paket 3, T-48).

Q18 und Rang-Nullität liefern

```text
6n−dim HP₂ ≤ 6b_e+q_Y+3 dim E_e
           ≤ 6(ε+ω)+q_Y
           ≤ 12(d_Ω+t_λ)+h*−2ν.
```

Mit HP₂⊂S erhält man die erste Ungleichung von (1), mit Q12 (`dim HP₂≤n+5v`) die zweite. Ebenso gilt die in Astra 3 angegebene alternative Abschätzung mit t_all: E_λ⊂E und W_λ⊂E∩U liefern ε+ω≤2 dim E−q_Y, somit

```text
6n−dim HP₂ ≤ 12(d_Ω+t_all)−5q_Y.
```

**Fundstelle:** Astra 3, „Das kleinere Bild, das in Q18 eingeht“, (4)–(5); Paket 2, T-17/T-18; Paket 3, T-40/T-42–T-48; `chatgpt-2-606-125.md`, Q19–Q21. Kein zusätzlicher Einsatz von SN2 oder FB in dieser Rechnung. FE und die generische Rahmenwahl bleiben die Voraussetzungen der zugrunde liegenden Faser- bzw. Kopplungsargumente.

# Teil B – Rangschranke (9)

Gesucht ist

```text
(9)   4t_λ ≤ 4d_Y+d+3g,
      t_λ = rk(f ↦ B₀Δ f mod 𝒬),
      f ∈ {f : Df,Lf∈J_z}.
```

Ich kann diese Ungleichung nicht allgemein herleiten. Die folgenden Resultate sind neue Prosaherleitungen beziehungsweise explizite Gegenprofile zu den aufgezählten skalaren Bedingungen. Die Bezeichnung „bewiesen“ meint hier ausschließlich eine ausgeführte Prosarechnung unter den angegebenen Voraussetzungen, nicht den Status nach PROTOKOLL §5.

## B.1 Bewegte Ableitung und fester Minorenraum – bewiesen

Diese Rechnung erklärt genau, welche Information eine zusätzliche Ableitung liefert. Sie benutzt die schon in `chatgpt-3-ausrichtung.md`, §8 (R8), eingeführte Idee des festen Minorenraums, geht aber auf die gerichtete Projektion ein.

Arbeite mit den Rohkoordinaten von Astra 3, Formel (6). Schreibe C=K′_roh und Aᵢ(z)=Aᵢ+zBᵢ. Es gilt

```text
D=A₀(z),  L=A_λ(z),  J_z=im(q−zp),  𝒬=Σᵢ Aᵢ(z)C,
K′=D⁻¹C,  K″=D⁻²𝒬.
```

Hier ist p die feste Koeffizientenabbildung, nicht der Abflachungsdefekt. Schreibe Δᵢⱼ=AᵢBⱼ−AⱼBᵢ. Definiere den konstanten, auf Ω getragenen Raum

```text
T₀ = Σᵢ<ⱼ Δᵢⱼ(im q + im p) ⊂ F₀^Ω.
```

**Konstanz und Inklusion.** Die Roh-Brent-Gleichungen liefern im(Bᵢp)⊂C und im(Bᵢq_z−Aᵢ(z)p)⊂C. Deshalb

```text
Δᵢⱼp = Aᵢ(z)Bⱼp − Aⱼ(z)Bᵢp ∈ 𝒬,
Δᵢⱼq_z = Aᵢ(z)(Bⱼq_z−Aⱼ(z)p)
          −Aⱼ(z)(Bᵢq_z−Aᵢ(z)p) ∈ 𝒬.
```

Wegen q=q_z+zp gilt dies auch für Δᵢⱼq. Somit liegt die Erweiterung von T₀ nach F in 𝒬∩F^Ω. T₀ ist bezüglich z konstant; die Derivation jeder F-Linearkombination seiner konstanten Basisvektoren bleibt in T₀.

Setze Z̃=D Z, also den Rohraum des Θ-Bildes der Syzygien. Für eine Syzygie mit Koeffizienten ξᵢ gilt

```text
Σᵢ Aᵢ(z)q_z ξᵢ=0,
v=Σᵢ Bᵢq_z ξᵢ ∈ Z̃,
A_l(z)v=Σᵢ Δ_li q_z ξᵢ ∈ T₀   für l=0,1,2.
```

Insbesondere Dv∈T₀. Ableiten ergibt mit P_raw als Projektion modulo 𝒬:

```text
(FP1)   P_raw(B₀v)=−P_raw(D v̇),    v∈Z̃.
```

Das gilt auch bei 2=0. Es ist eine direkte Verbindung zwischen der Multiplikation mit B₀ und der Bewegung von Z̃.

**Identifikation mit dem gesuchten Rang.** Für Df=q_z ξ und Lf=q_z η ist

```text
v=Δ f=B_λ q_z ξ−B₀ q_z η ∈ Z̃,
Dv=Δ q_z ξ∈T₀.
```

Die entsprechende Syzygie hat Koeffizienten −η in Richtung 0 und ξ in Richtung λ. Ableiten der allgemeinen Syzygie zeigt

```text
σ((q_z ξ̇ᵢ)ᵢ)=u(j).
```

Außerdem ist v̇−Σ Bᵢq_z ξ̇ᵢ=−Σ Bᵢpξᵢ∈C. Folglich

```text
Ξ(D⁻¹ v̇)=u(j),
P(D⁻¹ v̇)=B(u(j)).
```

Nach Multiplikation mit D² ist dies P_raw(D v̇)=−P_raw(B₀v). Auf dem gerichteten Syzygienraum folgt also genau Astras Rang t_λ. Auf dem gesamten Syzygienraum reproduziert es (4a), bis auf das bedeutungslose Vorzeichen der Bildabbildung.

**Grenze:** Ableitungen von v liegen nicht notwendigerweise wieder in Z̃+C; genau ihr projizierter Anteil ist der gesuchte Fehler. Nochmals abzuleiten liefert ohne einen zusätzlichen Inklusions- oder Rangsatz keine Verkleinerung. Ein pauschaler Schluss aus der Konstanz von T₀ auf P_raw(B₀v)=0 wäre falsch begründet: Konstanz kontrolliert die Ableitung des Produkts A₀(z)v, nicht die Ableitung seiner beiden Faktoren getrennt.

## B.2 Ein konstantes Büschel als neuer prüfbarer Rangparameter – bewiesen

Aus B.1 ergibt sich eine andere konstante Matrix als das in der Charakteristik-2-Linie betrachtete quadratische Relationspolynom. Sie wirkt auf Ω, nicht auf dem Paarraum der Eingabekoeffizienten.

Seien U₀=F₀^Ω, V₀′=U₀/T₀ und Q₀:U₀→V₀′ die Quotientenabbildung. Definiere das lineare Büschel

```text
M(z)=M₀+zM₁ : U₀⊗F → (V₀′⊗F)³,
M₀(v)=(Q₀(Aᵢv))ᵢ,
M₁(v)=(Q₀(Bᵢv))ᵢ.

L_p=ker M(z),
L_c=(ker M₀∩ker M₁)⊗F,
κ_p=dim L_p−dim L_c.
```

Die Formeln aus B.1 zeigen Z̃⊂L_p. Der Kern von M₁|L_p ist exakt L_c. Die Projektion der Komponente 0 von M₁ auf F^Ω/(𝒬∩F^Ω) ist auf Z̃ die Abbildung aus (4a), in Rohkoordinaten. Daher

```text
(FP2)  t_λ ≤ t_all ≤ min(τ, κ_p),
       κ_p = rk(M₁|L_p) ≤ rk M(z).
```

Die letzte Abschätzung folgt bereits aus M₁v=−M(z)v̇ für v∈ker M(z). In Kronecker-Sprache zählt κ_p die positiven rechten Minimalindizes (Nullindizes sind gerade die konstanten Kernrichtungen). Für die eigentliche Rangungleichung ist die Kronecker-Normalform nicht erforderlich.

Damit ist ein hinreichendes, mit zwei konstanten Matrizen berechenbares Ziel

```text
4κ_p ≤ 4d_Y+d+3g.
```

Es ist möglicherweise zu stark; man kann deshalb zunächst κ_p und den tatsächlich projizierten Anteil vergleichen. Insbesondere κ_p=0 ⇒ t_all=0. Ein allgemeiner Zusammenhang von κ_p mit d_Ω ist **offen**. Die Matrixgröße allein liefert nicht den Faktor 1/4.

## B.3 Lokale Verfeinerung von (4b) durch Stabilisatorblöcke – bewiesen

Diese Herleitung ist charakteristikfrei unter SC, FE im gegebenen Rahmen. Für Ω=∅ sind alle folgenden Projektionen null; wir nehmen Ω≠∅ an.

Betrachte die F-Algebra der auf den a-Fasern konstanten Funktionen, die M_Ω stabilisieren:

```text
𝒜_M={φ : φ auf a-Fasern konstant und φM_Ω⊂M_Ω}.
```

Diese Unteralgebra einer endlichen Produktalgebra enthält 1 und entspricht einer Partition der a-Fasern in Blöcke B. Begründung: Zwei Fasern liegen im selben Block, wenn alle φ∈𝒜_M auf ihnen dieselben Werte besitzen. Über dem unendlichen F wählt man eine Linearkombination endlich vieler φ, welche die Blöcke trennt. Polynominterpolation liefert alle Blockindikatoren χ_B∈𝒜_M. Damit zerfallen M_Ω und die nachfolgend definierte Unterstruktur direkt nach den Blöcken.

```text
M_B=χ_B M_Ω,
N̂={w∈M_Ω : a₁w,a₂w∈M_Ω},
N̂_B=χ_B N̂,
δ_B=dim M_B−dim N̂_B,
τ_B=dim F^B−dim M_B,
b_B=Anzahl verschiedener a-Fasern in B.
```

Wegen U⊕Z⊂N̂ gilt Σ_B δ_B≤d_Ω. Ferner Σ_B τ_B=τ. Beachte: δ_B ist eine lokale Kodimension für die gemeinsame Multiplikationsbedingung; sie muss nicht mit dem gesamten lokalen Anteil von d_Ω identisch sein.

Setze Z_B=χ_B Z. Da χ_B M_Ω⊂M_Ω und die Multiplikatoren kommutieren, gilt Z_B⊂N̂_B. Insbesondere liegen Z_B, a₁Z_B und a₂Z_B in M_B.

Wähle auf B eine trennende Linearkombination ℓ_B von a₁,a₂. Die Filtration M_B^(j)=Σ_{i=0}^j ℓ_B^i M_B wächst pro Schritt um höchstens δ_B: Der erste Zuwachs ist der Rang von ℓ_B modulo M_B und die weiteren Zuwächse sind Quotientenbilder des ersten. Da der erste Multiplikationsschritt auf Z_B in M_B bleibt und b₀ nach FE auf a-Fasern konstant ist, liefert Interpolation auf den b_B Werten

```text
b₀ Z_B ⊂ M_B^(max(0,b_B−2)).
```

Für b_B=1 gilt dies direkt, für b_B=2 wegen der affinen Interpolationsformel. Wegen der direkten Blockzerlegung des Quotienten F^Ω/M_Ω und (4a) folgt

```text
(FP3)  t_λ ≤ t_all
           ≤ Σ_B min(τ_B, max(0,b_B−2) δ_B).
```

**Zusatz:** Liegt b₀|B im Spann von 1,a₁,a₂ auf B, ist der Beitrag dieses Blocks null, unabhängig von b_B. Man darf ihn in der Summe weglassen. Dies folgt unmittelbar aus Z_B⊂N̂_B, ohne Interpolationswachstum.

FP3 präzisiert (4b): Nicht die globale Faserzahl, sondern ausschließlich die Faserzahlen in den tatsächlich nichtinvarianten Blöcken kosten Rang. Insbesondere, wenn alle Blöcke mit δ_B>0 höchstens zwei Fasern besitzen oder auf ihnen b₀ affin in a ist, gilt t_all=0. Daraus folgt die bedingte Steigung 161/33 (Teil C).

## B.4 Minimaler positiver Defekt: kollinearer Ausnahmeblock – bewiesen

Annahme d_Ω=1 und t_λ>g_λ (insbesondere bei g=0 und t_λ>0). Kein Wechsel des Rahmens.

Setze V_d=M_Ω/(U⊕Z), dim V_d=1, und W_d=F^Ω/M_Ω. Definiere

```text
Cᵢ:J→V_d,   Cᵢ(j)=[cᵢj],
Tᵢ:V_d→W_d, Tᵢ([w])=[aᵢw],   i=1,2.
```

Die zweite Abbildung ist wohldefiniert wegen aᵢ(U⊕Z)⊂M_Ω. T17 liefert die Symmetrie

```text
T₁ C₂ = T₂ C₁.
```

Aus A.2 folgt rk(P∘c_λ|S)>0, weil t_λ>g_λ. Insbesondere ist eines der Cᵢ nichtnull und eines der Tᵢ nichtnull. Identifiziere V_d mit F. Dann sind Cᵢ Linearformen und Tᵢ durch je einen Vektor wᵢ∈W_d gegeben. Die Symmetrie lautet w₁C₂=w₂C₁. Wären w₁,w₂ unabhängig, müssten beide Cᵢ null sein. Widerspruch. Also sind T₁,T₂ linear abhängig.

Es gibt deshalb eine nichttriviale Linearkombination ℓ₀=μ₁a₁+μ₂a₂, welche M_Ω stabilisiert. Die μᵢ dürfen im gegebenen Funktionenkörper liegen; ich differenziere diese Richtung nicht. Alle Stabilisatorblöcke aus B.3 liegen in Niveauflächen von ℓ₀. Weil Σ δ_B≤1 und t_all>0, gibt es genau einen Block mit δ_B=1 und nichtverschwindendem Projektionsbeitrag; die anderen haben δ_B=0. Auf dem Ausnahmeblock sind die a-Punkte kollinear. Er muss wegen FP3 mindestens drei verschiedene a-Fasern besitzen. b₀ darf dort nicht im Spann von 1,a₁,a₂ liegen.

Damit gilt:

```text
(FP4)  d_Ω=1 und t_λ>g_λ
       ⇒ ein einziger nichtinvarianter Ausnahmeblock,
          mindestens drei kollineare a-Fasern,
          b₀ nicht affin in a auf diesem Block.
```

Insbesondere, falls g=d_Y=0,d=1, ist (9) gleichbedeutend mit t_λ=0. Eine Widerlegung in diesem Stratum muss genau diese besondere Blockgeometrie aufweisen. Das ist eine zusätzliche Einschränkung, nicht bereits der Ausschluss des Blocks.

### B.4.1 Weitere Verengung der Blockgeometrie – bewiesen

Die auf den Ausnahmeblock B eingeschränkte Rohmatrix A(z) mit Spalten A_t+zB_t besitzt über F generischen Rang 2: Die normierten a-Werte liegen auf einer Geraden und sind nicht alle gleich. Ein primitiver polynomialer linker Nullvektor ρ(z) hat Grad höchstens zwei (Kreuzprodukt zweier generisch unabhängiger Spalten, anschließend den gemeinsamen Polynomfaktor entfernen).

**Grad zwei ist im Ausnahmeblock unmöglich.** Hat ρ Grad zwei und spannen seine konstanten Koeffizienten nur einen höchstens zweidimensionalen Raum, lässt er sich durch einen konstanten Koordinatenwechsel als (p(z),q(z),0) schreiben, mit teilerfremden p,q und Maximalgrad zwei. Jede Spalte der Matrix erfüllt p v₁+q v₂=0, mit deg vᵢ≤1. Teilerfremdheit erzwingt v₁=v₂=0; der Rang wäre höchstens eins. Spannen die Koeffizienten dagegen drei Dimensionen, bringt ein konstanter Koordinatenwechsel ρ auf (1,z,z²). Jede lineare polynomialwertige Spalte hat dann die Gestalt

```text
(−zα_t, α_t−zβ_t, β_t),   α_t,β_t∈F₀.
```

Der Zeilenraum von A(z)|B ist der Spann der beiden konstanten Zeilen α und β. Jede Rohzeile Bᵢ|B, insbesondere die ursprüngliche B₀|B, liegt ebenfalls in diesem Spann. Division durch die nirgends verschwindende D-Zeile zeigt b₀|B∈span(1,a₁,a₂)|B, entgegen FP4.

```text
(FP5)  Unter FP4 besitzt der Rang-2-Rohbüschelblock
       einen primitiven linken Nullvektor von Grad 0 oder 1.
```

Grad 0 bedeutet eine feste zweidimensionale linke Ebene. Bei Grad 1 können die Spalten durch konstanten Koordinatenwechsel als

```text
(−zα_t, α_t, β_t+zγ_t)
```

geschrieben werden. Auf den Rang-zwei-Stellen gilt α_t≠0, weil bei α_t=0 beide Rohspalten in derselben konstanten Geraden lägen.

**Bedingte Rahmenwahl:** Im Grad-1-Fall kann man, sofern die beiden ersten so transformierten Rohzeilen nicht gemeinsam an irgendeiner Summandenstelle identisch null sind, die neue Normierungszeile als geeignete konstante Kombination dieser beiden Zeilen wählen. Auf B hat dann b₀ einen einzigen Wert. Außerhalb B sind die Blockräume bereits unter allen Faserfunktionen invariant. Damit verschwindet t_all im neu gewählten Rahmen.

Zur Rechtfertigung des Rahmenwechsels: Ein konstanter invertierbarer Wechsel der drei linken Zeilen lässt C (Ausgabekern in Rohkoordinaten) und 𝒬=Σ Aᵢ(z)C unverändert. Auch der Rohspann Σ Aᵢ(z)J_z bleibt gleich. Y, Ω und die projektiven a-Fasern bleiben gleich; neue Normalisierung bewirkt nur invertierbare diagonale Skalierungen der betreffenden Räume. Deshalb sind g, d und d_Y (also d_Ω) unter **diesem** Wechsel invariant. Der Stabilisator der Rohblockräume ist ebenso unabhängig von der diagonalen Skalierung. Die übrigen Defekte n,s,v,e,h* und die Fehlerränge sind ausdrücklich im neuen Rahmen neu zu bestimmen; ich behaupte keine Invarianz dieser Größen. Insbesondere ist dies kein Beweis von (9) für den ursprünglichen Rahmen.

Der Zusatz zur Nichtnullheit der Normierungszeile ist unverzichtbar. Auf Ω ist er automatisch erfüllt; auf Y kann es einen Rang-eins-Summanden in der gemeinsamen Annullatorgeraden geben. Der Grad-0-Fall und diese mögliche Behinderung des Grad-1-Falls bleiben offen.

## B.5 Verschärfung über den projizierten zweiten Fehler – bewiesen

Zusätzlich zur direkten Kontrolle von t_λ gibt es ein separates Rangziel, das in Astras Messdaten bereits sichtbar ist. Sei

```text
t_W = dim B(W_λ),
W_λ = w_λ(ker(u_λ|H_λ)).
```

Bei 2≠0 gilt W_λ⊂E_λ∩U⊂A. Somit ω≤d_Ω+t_W und 0≤t_W≤t_λ. Kombiniere diese Schranke mit ω≤ε−ν und ε≤d_Ω+t_λ. Die Rechnung aus A.3 ergibt zwei gleichzeitig gültige Budgets:

```text
6n−dim HP₂ ≤ 12(d_Ω+t_λ)+h*−2ν,
6n−dim HP₂ ≤ 12d_Ω+6(t_λ+t_W)+h*+4ν.
```

Also

```text
(FP6)  6n−dim HP₂ ≤ 12(d_Ω+t_λ)+h*−2ν
                      −6 max(0,t_λ−t_W−ν).
```

Das gewichtete Mittel der beiden Budgets mit Gewichten 2/3 und 1/3 beseitigt ν:

```text
(FP7)  6n−dim HP₂ ≤ 12d_Ω+10t_λ+2t_W+h*.
```

Beide rechten Seiten sind zugleich obere Schranken für 5s und für 6n−dim S. Die Verbesserung ist echt, wenn t_W+ν<t_λ. Astras `projektion.txt` misst `B(W_l)` separat; dort ist es in allen 36 Rahmen null. Allerdings ist dort auch t_λ=0. Diese Daten stützen daher keine positive Abschätzung der relativen Ersparnis t_λ−t_W in dem kritischen Bereich.

Die Ableitungsformel L4 zeigt für h∈ker u_λ die Identität 2w_λ(h)=−u_λ(h′) (mit der aus der konstanten Richtung gewonnenen Ableitung der Eingabekoeffizienten). Sie gibt nach Projektion 2B(w_λ(h))=−B(u_λ(h′)). Ein allgemeines B(W_λ)=0 folgt daraus nicht: h′ muss nicht im Kern der projizierten ersten Fehlerabbildung liegen. Das ist eine eigenständige offene Rangfrage.

# Teil B – Gegenprofile und Grenze der bisherigen Methode

Die folgenden Zertifikate sind keine Konstruktionen von Unterräumen samt vollständigen Brent-Gleichungen. Sie belegen ausschließlich, dass die konkret angegebenen bereits bekannten **skalaren** Identitäten und Ungleichungen (9) nicht implizieren. Es wäre nicht korrekt, zu behaupten, damit seien alle strukturellen Bedingungen an echte Verfahren erfüllt.

## B.6 Ganzzahliges Gegenprofil im realen Restfall m=10, r=49 – exakte Rechnung

Nimm das verbliebene Tupel aus `chatgpt-6-m10.md`, §4, Teilfall 2a:

```text
m=10, r=49, x=5, k=19,
(v,g,d,e,h*,n,s)=(3,0,1,0,0,4,1),
dim S=19, dim Z=11, dim K″=31,
dim HP₁=9, ρ_H=3, Δ_H=1, χ=0, dim HP₂=16.
```

Ergänze die neuen Ranggrößen rein numerisch wie folgt:

```text
d_Ω=1, d_Y=0, d_C=1, g_λ=0,
t_λ=t_all=1, τ=1,
p=3, |Y|=35, |Ω|=14, dim U=1,
dim M_Ω=13, dim D₁=dim A=2, dim(A∩L₀)=1,
dim H_λ=4, ε=2, ν=1, q_Y=1,
ω=0, t_W=0, b_e=2, r_e=0, dim E_e=0.
```

Hier bezeichnet p wieder den Abflachungsdefekt. E_λ und E dürfen beide Dimension 2 haben. Die Zahlen wählen das erste Fehlerbild maximal aus A, den zweiten Fehler auf dem Kern dagegen null. Mit dim U=1 und B(U)=0 ist die Y-Projektion auf E_λ von Rang 1 kompatibel mit der Zerlegung des ersten Fehlerbildes.

Kontrolle (alle Werte in derselben formalen Rangbuchhaltung):

| Bedingung | Auswertung |
|---|---|
| DIM1, DIM2, DIM3 | 5=3+2; 5=30−40+15; 20=30−15+5 |
| (3) | d_Ω+d_Y=1; dim A=1+1; dim M_Ω−dim U−dim Z=13−1−11=1 |
| p=2k−|Y|, dim D₁=p−dim U | 3=38−35; 2=3−1 |
| (4), (4c) | ε=2=d_Ω+t; t=1=d_C+g_λ |
| L3a | rk u=2≤3 |
| L4/L5, Q19 | ω=0≤ε−ν=1; b_e+r_e=2≤ε+ω=2≤2ε−ν=3 |
| Q20 | 1≤4ν+h*=4 |
| Q18 | 6(4−2)=12≤16+1 |
| (1) | 24≤19+22; 5≤22 |
| FP6, FP7 | 6n−dim HP₂=8≤22; 8≤22 |
| Q14/Q22 | dim K₂(H)=8=3·3−1; dim HP₂=4+15−3=16 |
| Q23/Q25 | 60+27+4+6=97≤125; 60+21+8+6=95≤125 |
| K39/K42/K33 | v=3; s=1≤3; dim(V₀/V₁)=1≤Δ_H=1 bei V₁=0 |
| R4 | dim H_λ−n=0≤(v+h*)/3 |
| Fallanalyse §4.4 | b_e=2; beide dortigen Ungleichungen für b_e=1 oder 4 sind nicht einschlägig |
| (9) | **4 > 1** |

Hier ist x=5, daher ist die rechte Seite von Q23/Q25 gleich 125.

Auch die R8/R9-Dimensionsgrenzen schließen diesen Zahlenhaushalt nicht aus: z_J+2g+2d=13, und die globale Untergrenze für |Y| ist 49−40−2=7. Ein Stabilisator-Ausnahmeblock mit mindestens drei a-Fasern, wie ihn FP4 fordert, ist rein zahlenmäßig ebenfalls möglich. Ich konstruiere hier weder seine Rohkoeffizienten noch die π-Ergänzung. Die bedingte, noch offene Astra-A-Schranke t₂≤4(g+d) ist selbstverständlich nicht als bereits etablierte Bedingung zu behandeln.

## B.7 Asymptotisches Gegenprofil einschließlich der skalaren Kettenschranken – exakte Rechnung

Der Zahlenhaushalt von B.6 ist nicht nur ein Kleinfallphänomen. Man kann sogar die Gleichheitsnähe von Q21 respektieren und die Kettenschichten wie bei zweivariablen Polynomräumen vorgeben.

Für einen ganzzahligen Parameter D≥10 setze

```text
n=binom(D+2,2),   v=D+1,   s=n−v=binom(D+1,2),
Δ_H=D,  χ=h*=g=e=ν=0,
d=min{a∈ℕ : 24a≥5s+3D und 5n+a≡0 mod 3},
d_Ω=t_λ=t_all=d,  d_Y=0,  d_C=d, g_λ=0,
x=v+2d,
m=(5n+3v+d)/3,
r=8n+5v+2d.
```

Die Wahl der Kongruenz macht m,r ganzzahlig; DIM1–DIM3 folgen direkt. Weitere vorgeschlagene skalare Werte:

```text
ρ_H=2s+D,
dim HP₁=n+2v−D, dim HP₂=n+5v−3D,
k=dim S=3n+2v+d, dim Z=2n+v,
p=4d, dim U=2d, dim A=dim D₁=2d,
τ=d, |Ω|=dim Z+4d, dim M_Ω=dim Z+3d,
ε=ω=2d, b_e=4d, r_e=q_Y=dim E_e=0,
t_W=d, dim H_λ=n.
```

Das ist das maximal doppelt genutzte erste Fehlerbudget; im Gegensatz zu den Messwerten von Astra ist t_W hier nicht null. Für D≥10 gilt 4d≤n: Aus der Definition folgt 4d<(5n−2D−5)/6+12, und n+2D+5≥72. Q18 ist mit dim H_e=n−4d genau dann erfüllt, wenn 5s+3D≤24d, also durch die Wahl von d. FP6/FP7 ergeben in diesem Haushalt keine zusätzliche Ersparnis. Q23/Q25, (1), (3), (4c), L3/L5 und die Nichtnegativität sind verträglich. 

Die abstrakten Kettenzahlen seien

```text
L_j=P_{D−j} (nur Dimensionsmodell, 0≤j≤D),
b_j=D−j+1,  L_{D+1}=0.
```

Dann halten K31/K32, K33 mit b₁=Δ_H, K34, K36 und K38/K39. Die Zahlen der K35-Wachstumsbedingungen für die Kettentiefe sind verträglich mit n,m,dim S; dies ist keine Realisierung des vollständigen Träger-Wachstumssatzes in einem Brent-Verfahren.

Exakt gilt für jeden solchen Parameter

```text
4t_λ=4d>d=4d_Y+d+3g,
5s+3D≤24d,
d/n→5/24,
v/n→0,
x/m→6/25,
r/m→606/125.
```

Ich habe die in der Anlage genannten Bedingungen mit Python-Ganzzahlen geprüft. Beispiele:

| D | m | r | n | v | d | r/m (exakt) |
|---:|---:|---:|---:|---:|---:|---:|
| 10 | 126 | 613 | 66 | 11 | 15 | 613/126 |
| 20 | 422 | 2049 | 231 | 21 | 48 | 2049/422 |
| 50 | 2352 | 11409 | 1326 | 51 | 273 | 3803/784 |
| 100 | 9041 | 43843 | 5151 | 101 | 1065 | 43843/9041 |
| 1000 | 871635 | 4225807 | 501501 | 1001 | 104397 | 4225807/871635 |

**Folgerung:** Das quantitative Kettenwachstum, die bisherigen Kernbudgets und die Zerlegung d=d_Ω+d_Y können noch gemeinsam mit einem hypothetischen asymptotischen reinen d-Profil bestehen. Man benötigt insbesondere Information, die die maximale Nutzung von d_C und die doppelte Nutzung der projizierten Fehler verhindert. Es fehlen eine tatsächliche Realisierung von E_λ,W_λ,Ξ sowie die Tensoridentitäten und die Träger-/Fasergeometrie. Q27 mit den zusätzlichen Ausrichtungsgrößen und sämtliche weiteren unbewiesenen Rangvermutungen wurden für diese Familie nicht als geprüft angesetzt. Es handelt sich nicht um ein universelles Gegenmodell zu allen strukturellen Sätzen des Repos.

# Teil C – Steigungen

Alle Steigungsfolgerungen dieses Teils benutzen 2≠0. Bedingungen an t_λ oder t_W müssen in einem gemeinsamen, zulässigen generischen Rahmen für jedes Verfahren gelten, um eine *allgemeine* Tensorrangschranke zu liefern. Ohne einen solchen Satz sind die folgenden Verschärfungen nur bedingt bzw. Stratum-Schranken.

## C.1 Zwei Grundungleichungen und eine parametrische Auswertung – bewiesen als Implikation

Setze u=t_λ−d_Y (diese Zahl darf negativ sein). Aus (1), DIM1, DIM3 und s=n−v erhält man exakt Astras (7):

```text
3m+10g+3d+15e+4h*+2ν ≤ 8x+12u,                (I)
9m+35g+30e+10ν ≤ 19x+30d+60u+5h*.              (II)
```

Zur ersten Formel: DIM1 und DIM3 geben 5s=3m−8x+10g+15d+15e+5h*. Dann setze 5s≤12(d+u)+h*−2ν ein. Zur zweiten Formel: multipliziere 6n≤k−g+12(d+u)+h*−2ν mit 5 und verwende 5k=9m+x und DIM3. Damit werden weder weitere Rangannahmen noch eine neue Rahmenwahl benötigt.

Untersuche nun den allgemeinen hypothetischen Ranggewinn

```text
u ≤ c d + βg,   c≥0.
```

### Bereich 0≤c≤1/4, β≤3/4

Setze a=3−12c≥0 und b=30+60c>0. Aus (I) und (II) folgt

```text
3m+(10−12β)g+a d+15e+4h*+2ν ≤ 8x,
9m+(35−60β)g+30e+10ν ≤ 19x+b d+5h*.
```

Addiere das b-Fache der ersten zur a-Fachen der zweiten. Der d-Term verschwindet. Alle verbleibenden Defektkoeffizienten sind nichtnegativ. Für g genügt die Prüfung bei β=3/4: b−10a=180c≥0; der Koeffizient von h* ist 4b−5a>0. Also

```text
x ≥ [(13+8c)/(33+28c)] m,
r ≥ [(161+136c)/(33+28c)] m.
```

c=0 enthält die Folgerung 161/33 aus t_λ≤d_Y. c=1/4 und β=3/4 ist genau (9) und liefert 39/8.

### Bereich c≥1/4, β≤(17+12c)/24

Hier genügt (I) mit DIM1: Setze 2d=x−v−g−2e−h*. Nach Verdopplung von (I) und Elimination von d folgt

```text
6m+(12c−3)v+(17+12c−24β)g
  +(24+24c)e+(5+12c)h*+4ν ≤ (13+12c)x.
```

Wegen der angegebenen Schranken an c und β sind alle Zusatzterme nichtnegativ. Somit

```text
x ≥ [6/(13+12c)]m,
r ≥ [24/5+6/(5(13+12c))]m.
```

c=1, β=1 ist bereits durch (4c) verfügbar: u≤d−2d_Y+g≤d+g. Es ergibt sich lediglich 606/125. Für c<1 wäre ein neuer Rangbeweis erforderlich.

| Hypothetischer Koeffizient c | Daraus folgende Steigung (bei zulässigem β) |
|---:|---:|
| 0 | 161/33 ≈ 4,878788 |
| 1/8 | 356/73 ≈ 4,876712 |
| 1/4 | 39/8 = 4,875 |
| 1/2 | 462/95 ≈ 4,863158 |
| 3/4 | 267/55 ≈ 4,854545 |
| 1 | 606/125 = 4,848 |

### Vergleich mit `steigungen.py` von Astra

Für 0≤c≤1/4 sind beide linearen Budgets zugleich scharf im normierten LP (m=1), bei g=e=h*=ν=d_Y=0:

```text
x=(13+8c)/(33+28c),
d=5/[3(33+28c)],
t_λ=c d,
v=(29+24c)/[3(33+28c)],
n=(41+36c)/[3(33+28c)],
s=4(1+c)/(33+28c).
```

Bei c=0 erhält man genau Astras erstes Zertifikat (x,d,v,n,s)=(13/33,5/99,29/99,41/99,4/33). Bei c=1/4 erhält man sein zweites Zertifikat (3/8,1/24,7/24,5/12,1/8). Für c>1/4 erlaubt das lineare System wieder das reine d-Grenzprofil v=0, welches als exaktes Verfahren durch K39 ausgeschlossen ist. Das Zahlenmodell B.7 zeigt für c=1, dass die skalaren Kettenabschätzungen diese Lücke asymptotisch noch nicht schließen.

## C.2 Konsequenzen von FP2–FP5 – bedingte Stratum-Schranken

Die Ergebnisse B.2–B.4 ergeben hinreichende, nicht universell bewiesene Kriterien. Schreibe

```text
R_B=Σ_B min(τ_B,max(0,b_B−2)δ_B),
```

wobei Blöcke mit affinem b₀ ausgelassen werden. Es gilt bewiesen t_λ≤min(κ_p,R_B,d_C+g_λ,τ). Insbesondere:

- Falls κ_p=0 oder R_B=0, gilt t_all=0. Auch wenn nur einer der beiden Werte ≤d_Y ist, folgt t_λ≤d_Y und damit 161/33 für das betrachtete Verfahren.
- Falls einer dieser Werte ≤d_Y+(d+3g)/4 ist, folgt (9) und damit 39/8 im betreffenden Stratum.
- Bei d_Ω=0 gilt der von Astra und Claude bereits behandelte stärkere Schluss K52. Mit DIM3 ergibt sich dann 9m+35g+30d+30e≤19x, also mindestens 93/19. Hier muss man nicht den allgemeinen Fehlerhaushalt mit 12d verwenden.
- Im Stratum g=d_Y=0,d=1 liefert FP4 bei Abwesenheit des beschriebenen Ausnahmeblocks t_λ=0 und somit 161/33. Aus FP4 allein folgt nicht, dass auch t_all=0 ist. Im Grad-1-Fall von FP5 mit zulässiger neuer Normierungszeile gilt die Folgerung nach der begründeten Rahmenwahl. Dies ist ein bedingter Längenschluss, kein allgemeines (9).

Keine dieser Bedingungen ist bisher für sämtliche Zerlegungen gezeigt. Die stärkste allgemeine Steigung aus der geprüften Kette bleibt 606/125 als Prosabeweis-Kandidat.

## C.3 Zusätzliche bedingte Steigung aus FP7 – bewiesen als Implikation

Eine möglicherweise leichter zu untersuchende, aber ebenfalls offene Rangfrage lautet: Gibt es ein α<1 mit t_W≤αt_λ für alle generisch gerahmten Verfahren?

Nehme 0≤α≤1 an. Mit (4c) und FP7 folgt

```text
5s ≤ (22+2α)d_Ω+(10+2α)g+h*.
```

Einsetzen von DIM2 und Eliminieren von d mittels DIM1 liefert

```text
6m+(7+2α)v+(7−2α)g+(44+4α)e
  +(15+2α)h*+(44+4α)d_Y ≤ (23+2α)x.
```

Alle Defektkoeffizienten sind nichtnegativ. Also wäre unter der universellen Zusatzannahme

```text
r/m ≥ 24/5 + 6/[5(23+2α)].
```

Bei α=0 ergibt sich 558/115≈4,852174; bei α=1 erhält man lediglich 606/125. Dieser Ertrag ist kleiner als der von (9), beruht aber auf einer anderen Information: dem Verbot, dieselben projizierten Fehlerdimensionen nochmals als zweite Fehler auszuschöpfen. Das unbedingte FP6 ist zudem als profilabhängiger Filter verwendbar, selbst wenn es keinen universellen α<1 gibt.

# Schluss und nächster Prüfauftrag

**Bewiesen in der vorliegenden Prosarechnung:** A.1–A.3, FP1–FP7, die bedingten Steigungsimplikationen und die skalaren Gegenprofile. Die geometrische Verengung FP4/FP5 ist die neue Information für kleine d_Ω. Der Rang von B(W_λ) und die positiven rechten Minimalindizes des festen Minorenbüschels sind zwei konkrete, separat messbare Größen.

**Offen:** (9), ein Gegenbeispiel durch ein echtes Bilinearverfahren, eine universelle Kontrolle von κ_p, t_W oder der außergewöhnlichen Faserblöcke. Der Faktor 1/4 ist mit den bisher geprüften linearen Budgets nicht erzwungen. Auch die neuen Kriterien schließen das Gegenprofil B.6 nicht allein aus.

Ich würde als unmittelbaren Folgeauftrag die Struktur des Rang-2-Büschels aus FP5 im zweiten Restfall m=10 untersuchen: feste linke Ebene (Grad 0) oder bewegte Ebene (Grad 1) mit gegebenenfalls hinderlichem Rang-eins-Summanden. Das ist erheblich konkreter als ein weiterer globaler Interpolationsversuch. Parallel ist es sinnvoll, bei tatsächlichen Verfahren mit t_λ>0 den festen Minorenraum und die Projektion des zweiten Fehlers zu messen. Die bisherigen Astra-Daten mit t_λ=0 können eine relative Rangreduktion nicht testen.

# Quellen und Laufgrenzen

- [`Astra 3, Hauptbericht`](https://github.com/Justus42/matmul-rank-n2m/blob/88701023f0873c933731c3bdd14cac8408626380/erkundung/astra-lage-3/antwort.md): (2)–(9), die Rohkoordinaten, die Projektionsdaten und die beiden Zertifikate.
- `erkundung/steigung-150-31/uebergabe-chatgpt.md`, §§1, 4.2, 4.3, 5.1–5.4: Brent-Gruppen, L1–L4.
- `erkundung/steigung-150-31/lean/paket-1/SlopeBrentFixed.lean`: `xi_map_Kpp`, `finrank_S_inf_L0`, `projected_direction_on_S`, `directional_projected`; `lean/paket-2/SlopeBrentMoving.lean`: T-14–T-18; Paket 3, Bericht und Satzköpfe T-40–T-48.
- `quadratisch/chatgpt-1-339-70.md`, `chatgpt-2-606-125.md`: Q12, Q14, Q17–Q25. `chatgpt-3-ausrichtung.md`, §§4, 8: R4, R8/R9 und der feste Minorenraum. `chatgpt-4-kette.md`: K30–K39. `chatgpt-6-m10.md`, §4: m=10, positiver d-Fall. `chatgpt-7-k52.md`: K52.

Die Pfade ohne vollständige Präfixe beziehen sich auf `erkundung/steigung-150-31/`. Ich habe die für diese Rechnung relevanten Abschnitte und Satzköpfe abgerufen; keinen neuen Lean-Lauf ausgeführt und Astras Messskripte nicht erneut laufen lassen. Die numerische Profilprüfung wurde mit exakter Python-Arithmetik ausgeführt, nicht als Tensorprüfung. Die nachstehende Anlage reproduziert die zentralen überprüften Ungleichungen und ergänzt die rationalen Steigungszertifikate. Keine Repo-Änderung.

## Anlage – reproduzierbare skalare Prüfung (Python 3)

```python
from fractions import Fraction as F
from math import comb


def audit(p):
    m,r,n,s,v,g,d,e,h,do,dy,t,nu,delta,chi = p
    x = 5*r-24*m
    k = r-3*m
    S = k-g
    Z = 3*m-S
    HP2 = n+5*v-3*delta-chi
    assert x == v+g+2*d+2*e+h
    assert n == s+v
    assert 5*n == 3*m-3*x+5*(g+d+e)
    assert 5*s == 3*m-8*x+10*g+15*d+15*e+5*h
    assert d == do+dy and 0 <= t <= do+g
    budget = 12*(do+t)+h-2*nu
    assert 6*n <= S+budget and 5*s <= budget
    assert HP2 <= S and 6*n-HP2 <= budget
    assert 6*m+9*v+5*g+48*e+17*h+4*nu+6*delta+2*chi <= 25*x
    assert 6*m+7*v+5*g+48*e+17*h+8*nu+6*delta+2*chi <= 25*x
    assert (s == 0 or v >= 2) and (s < 2 or v >= 3)
    assert 4*t > 4*dy+d+3*g
    return x,k,S,Z,HP2,F(r,m)

print('m10', audit((10,49,4,1,3,0,1,0,0,1,0,1,1,1,0)))

for D in (10,20,50,100,1000):
    n = comb(D+2,2)
    v = D+1
    s = n-v
    d = (5*s+3*D+23)//24
    while (5*n+d)%3:
        d += 1
    m = (5*n+3*v+d)//3
    r = 8*n+5*v+2*d
    assert 4*d <= n
    assert n+2*v-D <= m
    assert all(n >= comb(j+2,2) and m >= comb(j+3,2)
               and r-3*m >= comb(j+4,2) and j*(j+1) <= 12*d
               for j in range(D+1))
    assert 6*(n-4*d) <= n+5*v-3*D
    print(D,m,r,n,v,d,audit((m,r,n,s,v,0,d,0,0,d,0,d,0,D,0)))

for c in [F(0),F(1,8),F(1,4),F(1,2),F(3,4),F(1)]:
    x = (13+8*c)/(33+28*c) if c <= F(1,4) else 6/(13+12*c)
    print(c,x,(24+x)/5)

for c in [F(0),F(1,8),F(1,4)]:
    den = 33+28*c
    x = (13+8*c)/den
    d = F(5)/(3*den)
    t = c*d
    v = (29+24*c)/(3*den)
    n = (41+36*c)/(3*den)
    s = 4*(1+c)/den
    S = (9+x)/5
    assert x == v+2*d and n == v+s
    assert 5*n == 3-3*x+5*d
    assert 5*s == 12*(d+t)
    assert 6*n == S+12*(d+t)
```
