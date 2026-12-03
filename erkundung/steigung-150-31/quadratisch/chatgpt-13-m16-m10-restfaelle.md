Außerhalb der Stufen, ungeprüft, kein Status.

# m = 16: Ausschluss des tiefen Kettenzweigs; m = 10: kubische Restrelation

**Ergebnis:** Der Zweig dim V₁ = 1 bei m = 16 lässt sich ausschließen. Für V₁ = 0 verbleibt ein exakter Gleichheitshaushalt, den ich weiter eingrenzen kann. Teil B reduziert sich bei m = 10 tatsächlich auf genau eine kubische Relation.

**Vorab zur Prüfung früherer Herleitungen:** In den verwendeten Rangungleichungen finde ich keinen rangrelevanten Fehler. Eine Fundstellenkorrektur: Die in chatgpt-12 verwendete Folgerung n < 6 ⇒ V₁ = 0 folgt unmittelbar aus K36, nicht aus der speziell auf m bezogenen Formulierung K37.

Alle folgenden Rechnungen erfolgen im vorgegebenen gemeinsamen generischen Scherrahmen (SC, FE, 2≠0) am Commit `07a8091ea2b50e3ff16cf146790f89cb4ee9aab2`.

# Teil A – m = 16, r = 78

## A0 – hergeleitet (Prosa): Eigenständiger Fehlerhaushalt

Es gelten:

```text
(v,g,d,e,h*,n,s) = (4,0,1,0,0,7,3)
dim S = dim K′ = 30
dim Z = 18
dim K″ = 49
dim L₀ = 1
```

Schreibe P für die Projektion modulo K″ und B(x) = P(b₀x).

**Erste Abschätzung:**

Sei ρ_H die Dimension des linearen Relationskerns auf H. Die Matrizen mit drei linearen Nullrelationen als Zeilen besitzen Dimension 3ρ_H. Ihre Symmetrisierung liefert quadratische Nullrelationen. Der schiefsymmetrische Kern besteht genau aus den Matrizen

```text
       0       a₂h    −a₁h
     −a₂h       0       h
      a₁h      −h       0

h ∈ V₀.
```

Seine Dimension beträgt s. Daher:

```text
6n − dim HP₂ ≥ 3ρ_H − s
             = 5s + 3Δ_H.
```

Wegen h* = 0 gilt sogar Gleichheit: Jede Zeilenkontraktion einer symmetrischen quadratischen Nullrelation liegt im Syzygienraum von J. Dieser wird vollständig durch die Koszul-Abbildung auf H³ erzeugt. Subtraktion einer entsprechenden schiefsymmetrischen Matrix macht sämtliche Zeilen zu linearen Nullrelationen, ohne die Symmetrisierung zu verändern.

Somit:

```text
6n − dim HP₂ = 15 + 3Δ_H.
```

Fundstellen: chatgpt-6, §4.3; chatgpt-2, Q14/Q22; chatgpt-4, K33.

**Quadratischer Fehlerhaushalt:**

Für eine symmetrische quadratische Nullrelation M = (hᵢⱼ) setze

```text
jᵢ = Σⱼ aⱼhᵢⱼ
Aᵢ = (π(jᵢ) + Σⱼ bⱼhᵢⱼ)|Ω.
```

Direktes Ausmultiplizieren liefert:

```text
Σᵢ aᵢAᵢ = u(j)|Ω + 2Θ(j).
```

Verschwinden alle Aᵢ sowie u(j)|Y, folgt global u(j) = −2Θ(j). Wegen K′ ∩ Z = 0 verschwinden beide Seiten. Die Injektivität von Θ liefert zunächst j = 0 und anschließend zeilenweise M = 0.

Für hᵢⱼ ∈ H_e vereinfacht sich der Zeilenfehler zu

```text
Aᵢ = (u₁(hᵢ₁) + u₂(hᵢ₂))|Ω.
```

Daraus folgt:

```text
dim K₂(H_e) ≤ q_Y + 3 dim E_e.
```

Die generische Richtung maximiert den Rang der Kombination auf H_e. Insbesondere kostet jedes der beiden Einzelbilder höchstens r_e Dimensionen:

```text
dim E_e ≤ rk(u₁|H_e) + rk(u₂|H_e)
        ≤ 2r_e.
```

Damit ist auch Q46 hier eigenständig hergeleitet.

Aus D2* und der Nichtnullheit von c_λ auf Ω folgt:

```text
ker(F_λ|H) = ker(u_λ|H_e).

b_e + r_e = rk(F_λ|H)
          ≤ ε + ω.
```

Auf ker u_λ ergibt die bewegte Ableitung:

```text
2w_λ(h) = −u_λ(q_z ξ̇),
q_z ξ̇ ∈ H_λ.
```

Die Fehlerpaarbedingung liefert gleichzeitig w_λ(h) ∈ U. Folglich:

```text
W_λ ⊆ E_λ ∩ U
ω ≤ ε − ν.
```

Zusammengenommen:

```text
15 + 3Δ_H
 = 6n − dim HP₂
 ≤ 6b_e + 3 dim E_e + q_Y
 ≤ 6(b_e+r_e) + q_Y
 ≤ 12ε − 6ν + q_Y.
```

Fundstellen: chatgpt-2, Q17–Q19; Übergabe, L4/L5 und D2*.

**Eigenständige Herleitung von L3a für dieses Tupel:**

Die Brent-Identitäten ergeben für jede Syzygie j:

```text
B(u(j)) = Σᵢ P(cᵢκ(jᵢ)),
κ(jᵢ) = π(jᵢ) − b₀jᵢ ∈ K′ = S.
```

Wegen S = JP₁ und T17 gilt:

```text
P(cᵢaⱼx) = P(aⱼcᵢx) = P(aᵢcⱼx)
für x ∈ J,
```

wobei die erste Gleichheit hier die koordinatenweise Kommutativität und die zweite T17 verwendet.

Insbesondere liegt P(cᵢS) in P(aᵢK″). Letzterer Raum hat Dimension höchstens eins, denn aᵢ(K′ ⊕ Z) ⊆ K″ und K′ ⊕ Z hat in K″ Kodimension eins.

Die beiden projizierten Fehlerbilder kosten daher zusammen höchstens zwei Dimensionen. Der Kern von B auf E ⊆ S kostet nach L1 höchstens eine weitere:

```text
dim E ≤ 2 + 1 = 3.
```

Nun ist E_λ ∩ U ein Unterraum des Kerns der Y-Restriktion auf E. Somit:

```text
q_Y ≤ dim E − dim(E_λ∩U)
    ≤ 3 − ε + ν.
```

Andererseits erzeugen wegen h* = 0 die drei Koszul-Familien das gesamte Syzygienbild:

```text
E = u₁(H) + u₂(H)
    + {a₂u₁(h)−a₁u₂(h) : h∈H}.
```

Auf Y kosten die ersten beiden Familien höchstens je ν, die dritte höchstens 2ν. Deshalb:

```text
q_Y ≤ min(4ν, 3−ε+ν).
```

Schließlich liefert Astra (3) für beide in A liegenden Räume E_λ und W_λ:

```text
ε ≤ d_Ω + t_λ
ω ≤ d_Ω + t_W.
```

**Kritische Konstanten:** Die zusätzliche Kerndimension in L3a ist genau eins, nicht null. Der schiefsymmetrische Kern hat Dimension s = 3. Der Koszul-Ergänzungsraum kostet wegen h* = 0 keine weitere Dimension. Bei Q46 müssen die Einzelränge durch dieselbe generische Richtung auf H_e dominiert werden. Bei L5 ist der Rang auf H lediglich höchstens der Rang auf H_λ.

Fundstellen: Übergabe, P1/P2, L1–L5; Astra (3), (4), (4c); chatgpt-2, Q20.

## A1 – hergeleitet (Prosa): Der gesättigte Haushalt

Die vorgelegte Behauptung trifft zu. Wegen Δ_H ≥ 2 benötigen wir mindestens 21 Fehlerdimensionen.

| Möglichkeit | Maximales Budget |
|---|---:|
| ε ≤ 1 | 12 |
| ε = 2, ν = 1 | 20 |
| ε = 2, ν = 2 | 15 |
| ε = 2, ν = 0, ω ≤ 1 | 18 |

Damit zwingend:

```text
ε = ω = 2
ν = q_Y = 0
b_e + r_e = 4
d_C = 1, g_λ = 0
t_λ = t_W = 1
E_λ = W_λ ⊆ U
E ⊆ U
dim HP₂ ∈ {18,21}.
```

Es gibt aber eine zusätzliche Verschärfung:

```text
t_all = 1
E = E_λ = W_λ
dim E = 2.
```

**Herleitung:** Wegen R = 1 liegen die beiden Räume P(a₁K″) und P(a₂K″) in derselben eindimensionalen Geraden, nämlich dem gemeinsamen Bild der Tᵢ. Daher kostet die Projektion des gesamten ersten Fehlerbildes in der Rechnung von A0 nur **eine** Dimension.

```text
dim B(E) ≤ 1
dim E ≤ 1 + dim L₀ = 2.
```

Da E_λ bereits Dimension zwei besitzt, folgen die Gleichheiten.

Fundstellen: chatgpt-12, D1a; FP4; Übergabe, P1/P2 und L1.

## A2 – hergeleitet (Prosa): Weitere Kopplung im Ausnahmeblock

Sei

```text
L₀ = Fv₀ ⊂ E,   v₀ ≠ 0.
N = U ⊕ Z
M = K″ ∩ F^Ω.
```

Wegen R = 1 gilt sogar:

```text
N = {x∈M : a₁x,a₂x∈M}.
```

Denn der rechte Raum enthält N und hat in M genau Kodimension eins. Insbesondere zerfällt auch N nach den Stabilisatorblöcken aus FP3.

Wähle die von FP4 gelieferte Richtung μ mit T_μ = 0 und setze ℓ₀ = a_μ. Dann gilt:

```text
ℓ₀N ⊆ N
ℓ₀M ⊆ M
P(c_μS) = 0.
```

Die letzte Aussage folgt aus T17 und P(c_μ aᵢJ) ⊆ P(ℓ₀K″). Damit:

```text
u_μ(H) ⊆ L₀.
```

Ferner erzwingt der gesättigte Paarhaushalt bereits auf H:

```text
u_λ(H) = E
w_λ(ker(u_λ|H)) = E.
```

Denn der Paarrang auf H beträgt vier, während beide Teilränge höchstens zwei betragen.

Hieraus ergibt sich ein nützlicher **Kopplungssatz**:

Falls u_μ auf H nicht durch u_λ faktorisiert, existiert ein x ∈ H mit

```text
u_λ(x)=0,   u_μ(x)≠0.
```

Die dritte Koszul-Familie liefert:

```text
ℓ₀u_λ(x) − a_λu_μ(x) ∈ E.
```

Also a_λv₀ ∈ E. Wähle anschließend y ∈ H mit u_λ(y)=v₀. Dieselbe Identität liefert ℓ₀v₀ ∈ E.

Da λ und μ unabhängig sind:

```text
(A-K)
u_μ faktorisiert nicht durch u_λ
⇒ v₀P₁ ⊆ E,   dim E=2.
```

Dieser Satz wird in A4 entscheidend.

Fundstellen: FP3–FP5; chatgpt-11, Starrheitslemma; chatgpt-12, D1a; chatgpt-2, Q20.

### A2 – Direkter Angriff auf t_W – offen

Für x ∈ ker u_λ lautet die tatsächlich noch zu kontrollierende Projektion:

```text
B(w_λ(x))
 = −P(b₀c_λπ(x) + b₀²c_λx).
```

Zwar gilt bereits

```text
c_λπ(x) ∈ M,
b₀c_λx ∈ M,
```

aber der zusätzliche Faktor b₀ ist gerade auf dem Ausnahmeblock nicht als stabilisierender Multiplikator verfügbar.

Die Invarianz unter ℓ₀ genügt dafür nicht. Auch die Ableitung aus L4 kontrolliert nicht, ob der abgeleitete Eingabevektor im Kern von B ∘ u_λ liegt.

Ein unmittelbarer Schluss t_W = 0 aus FP3–FP5 gelingt mir deshalb nicht. Der Kopplungssatz (A-K) ermöglicht jedoch einen anderen Ausschlussweg.

## A3 – hergeleitet (Prosa): Zweig V₁ = 0

Nach K33 gilt Δ_H ≥ 3, also wegen A1 exakt:

```text
Δ_H = 3
ρ_H = 9
dim HP₁ = 12
dim HP₂ = 18
dim K₂(H) = 24.
```

Wegen dim E = 2 gilt nun die schärfere Abschätzung:

```text
6(7−b_e) ≤ 18 + 3 min(2,2r_e).
```

Zusammen mit b_e+r_e=4:

- r_e=2, b_e=2: Widerspruch 30 ≤ 24.
- r_e=1, b_e=3: Nur dim E_e=2 könnte noch genügen.
- r_e=0, b_e=4: Gleichheit ist möglich.

Auch die mittlere Möglichkeit entfällt. Haben die beiden Einzelabbildungen Rang höchstens eins, ihr gemeinsames Bild aber Dimension zwei und ihre generische Kombination Rang eins, müssen sie über dasselbe lineare Funktional α faktorisieren:

```text
u₁(x)=α(x)p
u₂(x)=α(x)q
```

mit unabhängigen p,q.

Die drei Zeilenfehler einer symmetrischen quadratischen Relation hängen dann nur von fünf Skalaren ab:

```text
α(h₀₁), α(h₀₂), α(h₁₁), α(h₁₂), α(h₂₂).
```

Der Eintrag α(h₁₂) tritt zweimal auf. Q17 liefert deshalb

```text
dim K₂(H_e) ≤ 5.
```

Andererseits müsste bei dim H_e=4 gelten:

```text
dim K₂(H_e) ≥ 24−18=6.
```

Widerspruch.

Es bleibt exakt:

```text
b_e = 4
r_e = 0
dim H_e = 3
u₁(H_e) = u₂(H_e) = 0
dim K₂(H_e) = 0
H_eP₂ = HP₂.
```

**Was erzwingt die Gleichheit für die Relationen?**

Die quadratische Auswertung auf H_e ist injektiv und erzeugt bereits den gesamten quadratischen Produktraum von H.

Insbesondere induziert die Projektion den Isomorphismus

```text
K₂(H) → (H/H_e) ⊗ P₂.
```

Beide Räume besitzen Dimension 24. Jede quadratische Darstellung mit Koeffizienten aus einem Komplement von H_e besitzt somit eine eindeutige Gegendarstellung über H_e.

Gleichzeitig werden wegen h*=0 alle diese Relationen durch Symmetrisierung der linearen Zeilenrelationen erzeugt.

Zusätzlich gilt:

```text
dim H_eP₁ = 9
dim(H ∩ H_eP₁) ≥ 7+9−12 = 4.
```

Der verbleibende Gleichheitsfall enthält folglich mindestens einen Vektor aus H außerhalb H_e, der bereits linear über H_e erzeugt wird.

Fundstellen: K33; Q14, Q17/Q18; Q46; die Symmetrisierungsrechnung aus A0.

### A3 – offen

Ich kann die Kombination

```text
V₁=0,
dim H_e=3,
H_eP₂=HP₂,
dim K₂(H_e)=0
```

noch nicht ausschließen.

Insbesondere folgt aus der Gleichheit der quadratischen Produkträume nicht ohne einen weiteren Sättigungssatz, dass H=H_e gelten müsste.

## A4 – hergeleitet (Prosa): Ausschluss von dim V₁ = 1

Wähle 0≠h∈V₁. Die Normalform aus dem Auftrag ist korrekt:

```text
V₀ = hP₁
H = hP₂ ⊕ Fh′
hP₃ ⊆ J
hP₄ ⊆ S
```

Nach K35 betragen die Dimensionen der letzten drei Polynomräume 6, 10 und 15.

Für den Schnitt gilt:

```text
dim(hP₃ ∩ h′P₁) ≤ 1.
```

Denn zwei unabhängige Schnittrelationen

```text
h′L₁ = hQ₁
h′L₂ = hQ₂
```

mit linearen Lᵢ und kubischen Qᵢ liefern durch Elimination

```text
h(L₂Q₁−L₁Q₂)=0.
```

K35 für Grad vier macht dies zu einer formalen Polynomidentität. Teilerfremdheit der Lᵢ liefert einen gemeinsamen quadratischen Faktor Q:

```text
Q₁=L₁Q,   Q₂=L₂Q.
```

Damit annulliert L₁ den Vektor h′−hQ∈J. Dieser ist nicht null, weil h′ außerhalb hP₂ gewählt wurde. Widerspruch zu K35a.

Folglich:

```text
dim HP₁ ∈ {12,13}
Δ_H ∈ {3,2}
dim HP₂ ∈ {18,21}.
```

Für die Fehler auf hP₂ lässt sich die Rechnung durch die lineare Abbildung

```text
p_f := π(hf),   f∈P₃
```

ausdrücken:

```text
u_λ(hf) = p_(a_λf) − a_λp_f + c_λhf
w_λ(hf) = b₀p_(a_λf) − b_λp_f
```

für f∈P₂. Auf hP₁ gilt außerdem die fortgesetzte Kommutatoridentität

```text
u₁(a₂x)−u₂(a₁x)=a₂u₁(x)−a₁u₂(x).
```

Die einzelnen p_f müssen für den folgenden Ausschluss nicht weiter bestimmt werden.

Fundstellen: chatgpt-4, K35/K36; chatgpt-6, §4.2; Übergabe, §2.2 und D2*.

### A4.1 – hergeleitet (Prosa): Δ_H = 3

Die Rangrechnung aus A3 hängt nicht von V₁=0 ab, sondern nur von dim HP₂=18. Sie erzwingt wieder:

```text
dim H_e=3
K₂(H_e)=0.
```

Aber wegen dim hP₂=6 und dim H=7 gilt:

```text
dim(H_e ∩ hP₂) ≥ 2.
```

Wähle unabhängige Elemente hf,hg in diesem Schnitt. Dann entsteht die nichttriviale quadratische Relation

```text
g·(hf) − f·(hg) = 0
```

auf H_e.

Widerspruch.

### A4.2 – hergeleitet (Prosa): Δ_H = 2

Hier gilt dim HP₂=21.

Der Haushalt r_e=2, b_e=2 ist unmöglich:

```text
30 ≤ 21+6 = 27.
```

Auch r_e=0, b_e=4 entfällt durch dieselbe Schnittrelation wie in A4.1.

Es bleibt:

```text
r_e=1, b_e=3
dim H_e=4.
```

Sei

```text
G = H_e ∩ ker u₁ ∩ ker u₂.
```

Auf G ist nach der Injektivitätsrechnung aus A0 die quadratische Auswertung injektiv.

Wäre dim G ≥ 3, hätte G mit hP₂ mindestens zwei gemeinsame unabhängige Elemente. Wieder ergäbe sich eine quadratische Nullrelation.

Damit muss dim G≤2 gelten. Die beiden ersten Fehlerabbildungen besitzen auf H_e jeweils Rang höchstens eins. Ihre gemeinsame Abbildung muss daher Rang genau zwei haben.

Weil ihre generische Kombination Rang eins besitzt, können ihre Bildgeraden nicht unabhängig sein.

Somit zwingend:

```text
dim E_e=1,
u₁|H_e und u₂|H_e
haben unabhängige Fehlerfunktionale.
```

**Jetzt greift (A-K).**

Für Δ_H=2 besteht die direkte Summe

```text
HP₁ = hP₃ ⊕ h′P₁.
```

Für jede nichttriviale Richtung ℓ folgt daraus:

```text
{x∈H : ℓx∈H}=V₀.
```

Der h′-Koeffizient muss wegen der direkten Summe verschwinden. Anschließend liefert K35 durch Gradvergleich, dass der verbleibende Polynomfaktor höchstens linear ist.

Wegen h*=0 ist jede Syzygie von J ein Bild der Koszul-Abbildung auf H³. Stellt man

```text
(−ℓx,x,0)
```

in einer komplementären Richtungsbasis als solches Bild dar, erhält man für geeignete y,z∈H:

```text
x=−y+ℓ_⊥z,
ℓz∈H.
```

Somit z∈V₀ und x∈H. Also H_λ=H.

Wegen e=0 erzeugt entsprechend die Koszul-Abbildung auf J³ den gesamten Syzygienraum von K′. Die gleiche Rechnung liefert jetzt:

```text
{x∈K′ : ℓx∈K′}=J.
```

Auf H_e sind die Fehlerfunktionale unabhängig. Deshalb kann u_μ nicht durch u_λ faktorisieren. Nach (A-K):

```text
v₀P₁ ⊆ E ⊆ K′.
```

Die gerade hergeleitete gerichtete Abschlussidentität liefert v₀∈J.

K35a ergibt den endgültigen Widerspruch:

```text
3 = dim(v₀P₁) ≤ dim E = 2.
```

**Damit ist der gesamte Zweig dim V₁=1 ausgeschlossen.**

Fundstellen: chatgpt-10, §2, Koszul-Sättigungsargument; chatgpt-4, K35a; chatgpt-12, D1e; A2 und A4.

## A5 – offen: Verbleibende notwendige Daten

Für m=16 bleibt nur:

```text
dim V₁=0
Δ_H=3
ρ_H=9
dim HP₁=12
dim HP₂=18
dim K₂(H)=24

d_Ω=1, d_Y=0, R=1
d_C=1, g_λ=0
t_λ=t_W=t_all=1

E=E_λ=W_λ ⊆ U
ε=ω=dim E=2
ν=q_Y=0
dim(E∩L₀)=1

b_e=4, r_e=0
dim H_e=3
E_e=0
K₂(H_e)=0
H_eP₂=HP₂
```

Dazu kommt der einzelne kollineare Ausnahmeblock aus FP3–FP5.

Die kleinste noch fehlende Aussage wäre entweder t_W=0 oder der Ausschluss des Gleichheitshaushalts

```text
V₁=0, dim H_e=3, H_eP₂=HP₂,
K₂(H_e)=0.
```

Der zweite Weg erscheint nach der vorstehenden Eingrenzung mindestens ebenso konkret wie der direkte Projektionsangriff.

---

# Teil B – m = 10, Fall 1

## B1–B2 – hergeleitet (Prosa)

Es gilt S=HP₂+j*P₁. Da dim S/HP₂=1, besitzt die Abbildung

```text
P₁ → S/HP₂
ℓ ↦ ℓj*
```

Rang genau eins. Folglich dim Λ=2.

Für eine Basis ℓ,ℓ′ von Λ gilt im formalen Polynomring:

```text
dim(ℓP₁+ℓ′P₁)=5.
```

Da ΛP₁j*⊆HP₃ und K″=JP₂=HP₃+j*P₂, verbleibt modulo HP₃ höchstens eine Dimension. Somit:

```text
dim HP₃ ≥ 29
dim K₃(H) ≤ 1.
```

Ist K₃(H)=0, liefert

```text
ℓ′F−ℓF′=0
```

durch Teilerfremdheit

```text
F=ℓG,   F′=ℓ′G
G∈H⊗P₁.
```

Dann annulliert bereits ℓ den nichtnulligen Vektor j*−G(a)∈J. K35a genügt zum Widerspruch.

Fundstellen: chatgpt-6, §3; chatgpt-4, K35.

## B3 – hergeleitet (Prosa): Zusätzliche Bedingung an die einzige kubische Relation

Zwingend bleibt:

```text
dim K₃(H)=1
κ₀ ∼ ℓ′F−ℓF′ ≠ 0.
```

Aus den verschwindenden Fehlern u und Q erhält man auf Ω sogar die polarisierte Identität

```text
ℓ(a+Xb)·(j*−Xπ(j*)) = F(a+Xb).
```

Analog für ℓ′ und F′. Denn die drei Koeffizienten dieser quadratischen Identität sind genau die ursprüngliche Relation sowie ihre beiden Brent-Fehlergleichungen; hierbei wird π(aᵢh)=−bᵢh auf Ω verwendet.

Elimination liefert damit:

```text
κ₀(a+Xb)=0   für alle X.
```

Die einzige kubische Relation verschwindet also auf jeder Rang-zwei-Stelle nicht nur in Richtung a, sondern auf der gesamten von a und b aufgespannten Ebene. Das jeweils ausgewertete homogene kubische Polynom ist daher entweder null oder durch die Linearform dieser Ebene teilbar.

Fundstellen: chatgpt-6, §3, K47; Übergabe, L4; K52.

### B3 – offen

Mit K47 gilt weiterhin

```text
dim(J|Ω + π(J)|Ω) ≤ 9.
```

Aus der zusätzlichen Ebenenteilbarkeit von κ₀ kann ich noch keine untere Schranke zehn für diesen Raum ableiten. Die kubische Restrelation bleibt offen.

## B4 – hergeleitet (Prosa): Grenze der Übertragung auf m = 11

Hier sind

```text
dim(J/HP₁)=2
dim(S/HP₂)=3.
```

Die entsprechende Multiplikationsabbildung besitzt daher die Form

```text
F²⊗P₁ → F³
```

mit dreidimensionalem Kern. Das garantiert jedoch nicht zwei unabhängige Relationen für denselben Ergänzungsvektor.

Schon das abstrakte Matrixbüschel

```text
xI + y·diag(α₁,α₂,α₃)
```

mit paarweise verschiedenen αᵢ besitzt für jedes (x,y)≠0 höchstens eindimensionalen Kern.

B1 überträgt sich also nicht unmittelbar. B2 bleibt als bedingter Ausschluss gültig, sofern zwei unabhängige Linearrelationen für denselben Ergänzungsvektor und K₃(H)=0 gezeigt werden können.

Dieses Matrixbüschel ist lediglich ein Gegenbeispiel zur entsprechenden Dimensionsfolgerung, kein bilineares Verfahren.

---

**Status:** Hergeleitet sind der verschärfte Rang-eins-Haushalt E=E_λ=W_λ, der Ausschluss von dim V₁=1 bei m=16, der exakte Gleichheitshaushalt für V₁=0 sowie B1–B2 und die Ebenenteilbarkeit der kubischen Restrelation. Offen bleiben der Gleichheitsfall bei m=16 und die kubische Restrelation bei m=10. Keine dieser offenen Stellen wird durch eine bloße Skizze als geschlossen behandelt. Kein Rahmenwechsel, keine neue Enumeration der Restliste, kein Lean-Lauf, keine Repository-Änderung.

## Quellen

Alle Dateien beziehen sich auf den vorgegebenen [Commit 07a8091](https://github.com/Justus42/matmul-rank-n2m/tree/07a8091ea2b50e3ff16cf146790f89cb4ee9aab2).

| Datei | Verwendete Bausteine |
|---|---|
| `erkundung/steigung-150-31/quadratisch/chatgpt-12-d1-vier-luecken.md` | D1a–D1e, §4 |
| `erkundung/steigung-150-31/quadratisch/chatgpt-8-rangschranke.md` | FP3–FP7 |
| `erkundung/steigung-150-31/quadratisch/chatgpt-11-m10-starrheit.md` | Starrheitslemma |
| `erkundung/steigung-150-31/quadratisch/chatgpt-10-m10-fall2-kopplung.md` | §2, Koszul-Sättigung |
| `erkundung/steigung-150-31/quadratisch/chatgpt-6-m10.md` | §3, §4.2–4.3, K47 |
| `erkundung/steigung-150-31/quadratisch/chatgpt-4-kette.md` | K33, K35–K37 |
| `erkundung/steigung-150-31/quadratisch/chatgpt-2-606-125.md` | Q14, Q17–Q22 |
| `erkundung/astra-lage-3/antwort.md` | (3), (4), (4a), (4c), (5) |
| `erkundung/steigung-150-31/uebergabe-chatgpt.md` | T7, T17, P1/P2, D2*, L1–L5 |
