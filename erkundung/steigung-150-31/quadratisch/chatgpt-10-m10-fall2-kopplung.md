Außerhalb der Stufen, ungeprüft, kein Status.

# m=10, r=49, Fall 2: Kopplung im Unterfall t_λ=0

**Ergebnis:** Proportionale erste Fehlerfunktionale sind ausgeschlossen. Bei unabhängigen Funktionalen bleibt ein engerer struktureller Restfall. Kein vollständiger Ausschluss; t_λ=1 wird auftragsgemäß nicht behandelt.

Stand: `main` bei `22ff2f7f2317f5fda38629ead7ffd5c27851d86f`. Quellen: [chatgpt-9-m10-fall2.md](https://github.com/Justus42/matmul-rank-n2m/blob/22ff2f7f2317f5fda38629ead7ffd5c27851d86f/erkundung/steigung-150-31/quadratisch/chatgpt-9-m10-fall2.md), [chatgpt-6-m10.md](https://github.com/Justus42/matmul-rank-n2m/blob/22ff2f7f2317f5fda38629ead7ffd5c27851d86f/erkundung/steigung-150-31/quadratisch/chatgpt-6-m10.md), [Gemini, Schritt 3, L3](https://github.com/Justus42/matmul-rank-n2m/blob/22ff2f7f2317f5fda38629ead7ffd5c27851d86f/erkundung/steigung-150-31/quadratisch/gemini-11-char2-m14.md), [L4](https://github.com/Justus42/matmul-rank-n2m/blob/22ff2f7f2317f5fda38629ead7ffd5c27851d86f/erkundung/steigung-150-31/uebergabe-chatgpt.md), [FP4](https://github.com/Justus42/matmul-rank-n2m/blob/22ff2f7f2317f5fda38629ead7ffd5c27851d86f/erkundung/steigung-150-31/quadratisch/chatgpt-8-rangschranke.md).

## 1. Bewiesen: Vorbereitung und Präzisierung der Gemini-Identität

Wir übernehmen den gesättigten Haushalt aus chatgpt-9 im selben generischen Rahmen, mit 2≠0. Insbesondere sei L₀=Fv₀, v₀≠0, L₀⊆U, und

```text
u_i(h)=α_i(h)v₀  (h∈H),   dim H_e=2,
r_e=0,  dim E_e=0,  dim HP₂=16.
```

Hier ist v₀ ein Vektor, nicht der numerische Defekt v=3. Das Verschwinden t_λ=0 ist wie zuvor für die generische Richtung angenommen. Damit gilt B(u_i(H))=0 für beide Koordinaten; ein einzelner zufällig gewählter Richtungswert würde dafür nicht genügen.

**Präzisierung:** Geminis L3 wurde unter dem dortigen stärkeren Ansatz u_i(H)=0 bewiesen. In unserem positiven Defekt gilt aus der Definition von u_k und D2* auf Ω (die c-Produkte werden durch null auf Y fortgesetzt):

```text
ψ(a_k h)=a_k ψ(h)−c_k h+u_k(h)|Ω,
w_i(a_k h)−a_k w_i(h)
 = c_i c_k h + b₀(u_i(a_k h)−a_k u_i(h))−c_i u_k(h).
```

Für h∈V₀ mit u_1(h)=u_2(h)=0 bleibt also zunächst

```text
c_i c_k h = w_i(a_k h)−a_k w_i(h)−b₀u_i(a_k h).
```

Der letzte Term darf hier nicht gestrichen werden. Die von Gemini verwendete Θ-Injektivität (c₁H⊕c₂H ist direkt) gilt unverändert.

## 2. Bewiesen: v₀∈J und u_i(h₀)=0

Aus dim HP₂=16 und der exakten Relationsformel in chatgpt-6, §4.3 folgt dim HP₁=9. Also

```text
HP₁=h₀P₂⊕h'P₁,   H=h₀P₁⊕Fh'.
```

Für jede nichttriviale Richtung ℓ=λ₁a₁+λ₂a₂ gilt

```text
{h∈H : ℓh∈H}=Fh₀.
```

In der direkten Summe erzwingt K35 zunächst das Verschwinden des h'-Koeffizienten. Für h=h₀f mit f linear (Grad ≤1) erzwingt K35, dass ℓf Grad ≤1 hat, also f konstant ist.

Nun nutzen wir h*=0 und e=0, nicht nur den Fehlerhaushalt. Schreibe δ für die Koszul-Abbildung aus Fam.delta. Ihr Bild auf H³ ist der ganze Syzygienraum von J, weil beide Dimension 11 haben. Ihr Bild auf J³ ist der ganze Syzygienraum von K'=S: Der Kern auf J³ hat Dimension n=4, also hat das Bild Dimension 30−4=26=3·19−31.

Wähle zu ℓ eine komplementäre Richtung ℓ⊥. Dies ist nur ein Wechsel der drei formalen Syzygienkoordinaten, kein neuer Rahmen; δ bleibt die Koszul-Abbildung in dieser Basis. Ist x∈J mit ℓx∈J, so gibt die Darstellung von (−ℓx,x,0) als δ(h₁,h₂,h₃) mit h_i∈H:

```text
x=−h₁+ℓ⊥h₃,   h₂=−ℓh₃.
```

Also h₃∈Fh₀ und x∈H. Wiederhole denselben Schluss mit x∈K', ℓx∈K' und h_i∈J (jetzt e=0). Ergebnis für jede nichttriviale Richtung:

```text
H_λ=H,
{x∈K' : ℓx∈K'}=J.                      (A)
```

Für ein h mit (α₁(h),α₂(h))≠(0,0) liegt der dritte Koszul-Fehler

```text
(a₂α₁(h)−a₁α₂(h))v₀ ∈ E⊆K'.
```

Aus (A) folgt v₀∈J. Für h₀∈V₀ ergibt direktes Ausmultiplizieren von u_i (Kommutativität der beiden Multiplikationen):

```text
u₁(a₂h₀)−u₂(a₁h₀)=a₂u₁(h₀)−a₁u₂(h₀).
```

Die linke Seite liegt in Fv₀. Da v₀∈J nichtnull ist, schließt K35a eine nichttriviale affine lineare Annullatorrelation auf v₀ aus. Damit

```text
α₁(h₀)=α₂(h₀)=0,
α₁(a₂h₀)=α₂(a₁h₀).                    (B)
```

## 3. Bewiesen: Proportionale Funktionale sind unmöglich

Angenommen α_i=A_iβ mit (A₁,A₂)≠(0,0) und β≠0. Setze I=supp(v₀)⊆Ω. Da die ersten Fehler auf ker β beide verschwinden, liefert die gemeinsame Ableitung aus L4 (vgl. R1 in chatgpt-3): Für h=q_zξ∈ker β liegt h*=q_z·ξ̇ in H, und

```text
2w_i(h)=−u_i(h*)=−A_iβ(h*)v₀.
```

Hier ist h* ein Hilfsvektor, nicht der Defekt h_*. Aus D2* folgt c_iψ(h)=−w_i(h). Weil dim ker β=3>dim H_e=2, gibt es ein h∈ker β mit ψ(h)≠0. Die gemeinsame Ableitung erzwingt daher:

```text
(c₁,c₂) ist auf I punktweise proportional zu (A₁,A₂),
ψ(ker β) ist auf I unterstützt.
```

Setze μ=(A₂,−A₁). Dann c_μ|I=0. Nach (B) gilt β(h₀)=β(a_μh₀)=0; für die zweite Gleichung benutzt man A₁β(a₂h₀)=A₂β(a₁h₀). Also sind ψ(h₀) und ψ(a_μh₀) auf I unterstützt. Die Identität aus §1 liefert wegen u_μ(h₀)=0:

```text
c_μ h₀ = a_μψ(h₀)−ψ(a_μh₀)   auf Ω.
```

Die rechte Seite verschwindet außerhalb I, die linke auf I. Auf Y verschwindet c_μ ohnehin. Somit c_μh₀=0, im Widerspruch zur Injektivität von (h₁,h₂)↦c₁h₁+c₂h₂ auf H². Proportionale α_i sind ausgeschlossen.

## 4. Bewiesen: Notwendige Struktur im verbleibenden unabhängigen Fall

Sind α₁,α₂ unabhängig, gilt ker(α₁,α₂)=H_e (Inklusion durch E_e=0, beide Dimension 2). Nach (B) liegt h₀∈H_e. Die drei Koszul-Fehler erzeugen jetzt exakt

```text
E=v₀P₁⊆U,   dim E=3,
t_all=dim B(E)=2,   dim U≥3.
```

Denn die beiden Funktionale können unabhängig vorgeschrieben werden; h*=0 lässt keine weiteren Syzygien zu. K35a gilt auf v₀∈J. L₀=Fv₀ ist der gesamte Kern von B auf E. Damit ist sogar die Kombination t_λ=0, t_all=2 zwingend.

**Zusatz aus FP4:** Setze N=U⊕Z, M_Ω=K''∩F^Ω und T_i([x])=[a_i x] auf M_Ω/N. Der Vektor b₀v₀∈M_Ω hat dort nichtverschwindende Klasse, weil Ξ(b₀v₀)=v₀. Die Bilder T_i([b₀v₀])=B(a_i v₀) sind unabhängig. Wegen dim(M_Ω/N)=1 und T₁C₂=T₂C₁ aus FP4 folgt C₁=C₂=0. Also

```text
d_C=0,   c_i J⊆U⊕Z,
T₁,T₂ linear unabhängig.
```

**Genau zwei Minorenrichtungen auf I:** Für jede generische konstante Richtung λ hat ker(u_λ|H) modulo H_e Dimension 1. L4 und D2* liefern daher, da c_λ auf Ω nirgends null ist,

```text
v₀/c_λ ∈ ψ(H).
```

Die Division erfolgt nur auf Ω, mit Nullfortsetzung. Wählt man eine auf Ω nichtverschwindende konstante Richtung und eine komplementäre Richtung als Basis, spannen die Vektoren v₀/(c₁+Tc₂) bei Variation von T einen Raum, dessen Dimension der Anzahl der verschiedenen Quotienten c₂/c₁ auf I entspricht. Dies folgt durch lineare Unabhängigkeit der Cauchy-Matrix auf den verschiedenen Quotienten (oder Multiplikation mit dem gemeinsamen Nenner). Da dim ψ(H)=2, gibt es höchstens zwei Richtungen. Nur eine Richtung ist unmöglich: Dann hätten alle diese Vektoren dieselbe Bildgerade, obwohl die Kernlinien der unabhängigen Funktionale auf H/H_e variieren und ψ dort injektiv ist. Also genau zwei Richtungen; ψ(H) ist auf I unterstützt.

Die beiden Richtungen sind konstant im Scherparameter, denn c_i/c_j=Δ₀ᵢ/Δ₀ⱼ. Man kann sie daher in einer konstanten Richtungsbasis so schreiben, dass I=I₁⊔I₂ mit c₂|I₁=0, c₁|I₂=0. Dies ist kein Wechsel der Normierungszeile. Da h₀∈H_e und u_i(h₀)=0, gilt auf Ω

```text
ψ(a_i h₀)=−c_i h₀,
supp(h₀|Ω)⊆I.
```

Beide c_i h₀ sind unabhängig. Auf den beiden Teilen ist ψ(H) je eine Gerade. Insbesondere sind c₁²h₀ und c₂²h₀ nichtnull und proportional zu den jeweiligen abgeschnittenen Anteilen von v₀. Das ist mit dem bisherigen Ranghaushalt nicht unmittelbar unvereinbar.

## 5. Skizze / offen

Ein Ausschluss ist nun auf den unabhängigen Fall beschränkt. Es genügt, die zuletzt hergeleitete Konstellation zu widerlegen:

```text
v₀∈J∩U∩L₀,   E=v₀P₁⊆U,   dim U≥3,
t_λ=0, t_all=2, d_C=0,
h₀∈H_e, zwei Minorenrichtungen auf supp(v₀).
```

Die zusätzliche Gemini-Identität liefert dort gerade **nicht** c_i c_k h₀=w_i(a_k h₀), sondern c_i c_k h₀=w_i(a_k h₀)−b₀u_i(a_k h₀). Insbesondere liegt das Produkt a priori in M_Ω, nicht zwingend in U oder L₀. Die unabhängigen T_i zeigen, dass der eindimensionale Ω-Defekt in diesem Fall in zwei verschiedene Multiplikationsrichtungen ausstrahlt. Die bisherigen Argumente ergeben keine obere Schranke dim U≤2 und keinen Beweis w_i(H)⊆L₀.

**Status:** §1–4 sind ausgeführte Prosaherleitungen unter dem vorgegebenen Haushalt, noch nicht unabhängig gegengelesen. §5 ist die verbleibende Lücke, keine Widerlegung durch ein echtes Verfahren. Keine numerischen Tensorversuche, kein Lean-Lauf, keine Änderung am Repository. Teil 2 (t_λ=1) bleibt ausdrücklich unbearbeitet.
