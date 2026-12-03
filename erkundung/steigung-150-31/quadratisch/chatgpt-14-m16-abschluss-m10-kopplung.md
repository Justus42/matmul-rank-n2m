Außerhalb der Stufen, ungeprüft, kein Status.

# m = 16: Abschluss des letzten Gleichheitshaushalts; m = 10: Übertragung von (A-K)

## 0. hergeleitet (Prosa) – Stand und Ergebnis

Gelesen: `chatgpt-13-m16-m10-restfaelle.md` und `pruefung-m16-m10-restfaelle.md` einschließlich „Möglicher nächster Schritt“, main nach PR 413, Commit `fc41fc2589c2c05835eac9276099c2f94f1362ac`. In den für diesen Auftrag benutzten Herleitungen A1–A5 finde ich keinen Fehler. Die in der Lesung nicht nachgerechnete B3-Identität wird hier nicht benutzt.

**Ergebnis:** Der letzte m=16-Haushalt aus A5 führt zum Widerspruch. Die Nichtfaktorisierung folgt aus Q17 durch eine neue Auswertung auf dem gemeinsamen Fehlerkern. Der Abschluss in einer generischen Richtung genügt; die stärkere Aussage für jede Richtung wird nicht benötigt. Für m=10, Fall 2, t_λ=1 folgt dagegen als notwendige Bedingung die Faktorisierung von u_μ durch u_λ.

Ein gemeinsamer generischer Scherrahmen mit SC, FE, 2≠0. F bezeichnet den Funktionenkörper, bei generischer Richtung mit transzendentem, bezüglich z konstantem Parameter T. Alle Dimensionszahlen beziehen sich auf diesen Rahmen. Basiswechsel in formalen Syzygienkoordinaten sind keine Umnormierungen des Verfahrens.

## 1. hergeleitet (Prosa) – Nichtfaktorisierung bei m=16

Wir übernehmen A5 sowie A2 aus chatgpt-13. Insbesondere:

```text
H_e=ker ψ,  dim H=7, dim H_e=3,
H_eP₂=HP₂, dim HP₂=18,  K₂(H_e)=0,
E=E_λ=W_λ⊆U,  dim E=2,  q_Y=0,
u_λ(H)=E,  w_λ(ker(u_λ|H))=E,
u_i(H_e)=0,  u_μ(H)⊆L₀⊆E,  dim L₀=1.
```

Schreibe ℓ=a_λ, ℓ₀=a_μ, wobei μ die zu λ unabhängige Richtung mit T_μ=0 ist. Angenommen, u_μ faktorisiert durch u_λ. Dann gibt es eine lineare Abbildung A:E→E mit u_μ=A u_λ auf H. Setze C=ker(u_λ|H). Nach der Faktorisierungsannahme und der Richtungsunabhängigkeit ist C der gemeinsame Kern von u₁,u₂ auf H. Es gilt dim C=5, H_e⊆C, dim ψ(C)=2.

Für x=q_z ξ∈C differenzieren wir die beiden ursprünglichen Koordinatenrelationen gleichzeitig (chatgpt-3, R1; Übergabe, L4). Der abgeleitete Eingabevektor x'=q_z ξ̇ gehört zu H, und 2w_i(x)=−u_i(x') für i=1,2. Erst danach kombinieren wir die Gleichungen mit μ und λ; auch wenn μ von z abhängt, wird μ selbst nicht differenziert. Somit w_μ(x)=A w_λ(x).

D2* liefert auf C zugleich w_i(x)=−c_i ψ(x). Daher wirkt A auf E als koordinatenweiser Multiplikator f=c_μ/c_λ (Division nur auf Ω), denn w_λ(C)=E. Die dritte Koszul-Familie und u_λ(H)=E ergeben:

```text
A(e)=f e,
(ℓ₀−ℓ f)e ∈ E     für alle e∈E.
```

Beide Multiplikatoren sind auf F^Ω diagonal, kommutieren und stabilisieren E. Ihre Einschränkungen sind simultan diagonalisierbar über F: Die Eigenwerte liegen bereits in F, und die gemeinsamen Eigenraumprojektionen sind Polynome in den beiden Multiplikatoren. Wähle eine gemeinsame Eigenbasis e₁,e₂ von E mit Eigenwerten f_j und t_j. Dann ist p_j=e_j/c_λ eine Basis von ψ(C), und

```text
(ℓ₀−f_j ℓ−t_j)p_j=0,    j=1,2.
```

Beide Annullatoren sind nichtnullige formale Linearformen, weil λ und μ unabhängig sind. (Die Koeffizienten von p_j werden als Vektoren auf Ω betrachtet.)

Nun wenden wir Q17 auf K₂(C) an. Für symmetrische Relationen mit Koeffizienten x_ij∈C gilt wegen u_i(C)=0 die Zeilenfehlerformel A_i=Σ_j a_j ψ(x_ij). Also faktorisiert der injektive Q17-Zeuge (q_Y=0) über

```text
Sym₃(ψ(C)) → (F^Ω)³,
M ↦ (Σ_j a_j M_ij)_i.
```

Der Quellraum besitzt Dimension 6·2=12. Für jeden der beiden Basisvektoren p_j gibt es ein unabhängiges Kernelement: Ist l_j der Koeffizientenvektor der Linearform ℓ₀−f_jℓ−t_j bezüglich (1,a₁,a₂), so ist die symmetrische Matrix p_j·l_j l_j^t nichtnull und ihre Zeilenkontraktion null. Die beiden Matrizen sind wegen der Unabhängigkeit von p₁,p₂ unabhängig. Der Zeugenrang beträgt also höchstens 10.

Andererseits liegt CP₂ in HP₂, sodass

```text
12 = 6·5−18 ≤ dim K₂(C) ≤ 10.
```

Widerspruch. Damit folgt die gesuchte Nichtfaktorisierung:

```text
ker(u_λ|H) ⊄ ker(u_μ|H).
```

Fundstellen: chatgpt-13 A2/A3/A5 (Paar-Sättigung, Q17-Zeilenfehler); Übergabe §2.2 (D2*), §5.4 (L4); chatgpt-3 §3 (gemeinsame Ableitung R1); chatgpt-2 Q17/Q20.

## 2. hergeleitet (Prosa) – Generischer Richtungsabschluss

### 2.1 hergeleitet (Prosa) – Dreidimensionaler Kettenraum

Sei W=V₀, dim W=3, V₁=0. Ich leite zunächst dim WP₁=7 her. Die obere Schranke folgt aus WP₁⊆H. Angenommen dim WP₁≤6. Dann besitzt die lineare Auswertung W⊗P₁→WP₁ mindestens drei unabhängige Relationen. Wähle drei davon als Zeilen einer 3×3-Matrix R(X) homogener Linearformen in X₀,X₁,X₂. Für die Basis w=(w₁,w₂,w₃)^t von W gilt R(a)w=0.

Die Determinante von R annulliert jeden w_i. Weil W⊆V₀ und w_iP₂⊆J, gilt K35 mit D=3: det R ist als Polynom null. Der Rang über dem Polynombruchkörper ist also höchstens zwei.

Rang eins ist unmöglich: Alle Zeilen wären polynomiale Vielfache eines primitiven homogenen Zeilenvektors r vom Grad 0 oder 1. Bei Grad 1 wären die Vielfachen konstant, entgegen der Zeilenunabhängigkeit. Bei Grad 0 wäre eine nichtnullige lineare Form ein Annullator der nichtnulligen konstanten Linearkombination r·w∈J, entgegen K35a.

Bei Rang zwei wähle zwei über dem Bruchkörper unabhängige Zeilen r₁,r₂. Schreibe ihr Kreuzprodukt als G p, mit primitivem homogenem Vektor p (seine Einträge haben keinen nichtkonstanten gemeinsamen Teiler), Grad D≤2 und deg G=2−D. Falls D=2, ist G konstant. Die Kreuzprodukte jeder dritten Zeile mit r₁ bzw. r₂ sind polynomiale Vielfache von p, und wegen des Grades ebenfalls konstante Vielfache. Daraus folgt, dass die dritte Zeile eine konstante Linearkombination der ersten beiden ist. Hier kann man die ersten beiden Zeilen aus den drei gewählten Zeilen nehmen. Widerspruch.

Folglich D≤1. Aus R(a)w=0 folgt mit der Kreuzproduktidentität

```text
G(a)·(p_i(a)w_j−p_j(a)w_i)=0.
```

Bei D=0 liegt die Klammer in W⊆H und G hat Grad zwei; K35 (D=2) erzwingt ihr Verschwinden. Bei D=1 liegt sie in WP₁⊆H⊆J und G hat Grad eins; K35a erzwingt ebenfalls ihr Verschwinden. Die Argumentation gilt auch für eine Klammer, die bereits null ist, ohne eine Trägerannahme. D=0 würde nun die w_i linear abhängig machen. Bei D=1 sind die drei linearen Formen p_i unabhängig: Eine konstante Relation zwischen den p_i würde nach Multiplikation mit w_j und Verwendung der Kreuzproduktgleichungen eine nichttriviale Linearkombination der w_i durch ein nichtnulliges p_j annullieren, entgegen K35a.

Somit bilden die p_i eine Basis von P₁. Die Gleichungen p_i(a)w_j=p_j(a)w_i liefern nach einem Basiswechsel in W (nicht im Scherrahmen) W=w_*P₁ für ein w_*≠0 aus W. Dann w_*,a₁w_*,a₂w_*∈W=V₀, also w_*∈V₁. Widerspruch. Damit

```text
(*) dim(V₀P₁)=7.
```

Fundstellen: chatgpt-4 K30/K35/K36. Die Kreuzprodukt- und Teilbarkeitsrechnung ist hier ausgeschrieben; sie benutzt keine Annahme über die Invarianz eines Defekts unter einem Rahmenwechsel.

### 2.2 hergeleitet (Prosa) – Generische Richtungsinjektivität auf V₀

Betrachte M_i:W→WP₁/W, w↦a_iw mod W. Der gemeinsame Kern ist V₁=0, also hat die gemeinsame Abbildung Rang 3. Die Summe der Bilder hat nach (*) Dimension 4. Für zwei lineare Abbildungen mit generischem Büschelrang r gilt

```text
rk(M₁,M₂) + dim(im M₁+im M₂) ≤ 3r.
```

Zur Herleitung (chatgpt-3, R3): Normalisiere eine generische Kombination auf den Einheitsblock der Größe r, schreibe die komplementäre Abbildung in Blöcken [[A,B],[C,D]]. Rang≤r des gesamten Büschels erzwingt D=0 und CB=0 (Schurkomplement als formale Potenzreihe in einem weiteren Parameter). Gemeinsamer Rang und Bildsumme sind dann r+rk B bzw. r+rk C; wegen CB=0 ist rk B+rk C≤r. Hier also 7≤3r, r=3. Daher gilt für generisches ℓ:

```text
D_ℓ(V₀):={w∈V₀:ℓw∈V₀}=0.
```

### 2.3 hergeleitet (Prosa) – K33-Gleichheit und Abschluss auf H

Setze M_i^H:H/V₀→HP₁/H, [x]↦[a_i x]. Der Kern von (x,y)↦M₁^H(y)−M₂^H(x) hat Dimension 2·4−5=3. Die K33-Abbildung

```text
V₀ → (H/V₀)², w ↦ ([a₁w],[a₂w])
```

ist wegen V₁=0 injektiv und bildet deshalb V₀ isomorph auf diesen Kern ab. Für ℓ=λ₁a₁+λ₂a₂ und x∈D_ℓ(H) liegt (−λ₂[x],λ₁[x]) in diesem Kern. Es gibt genau ein w∈V₀ mit

```text
[a₁w]=−λ₂[x],   [a₂w]=λ₁[x].
```

Insbesondere ℓw∈V₀. Umgekehrt erzeugt jedes w∈D_ℓ(V₀) eine solche Klasse [x], weil λ nichtnull ist. Das liefert exakt

```text
D_ℓ(H)/V₀ ≅ D_ℓ(V₀).
```

Für die generische Richtung λ ist die rechte Seite null nach 2.2. Somit D_ℓ(H)=V₀ für diese Richtung.

Fundstellen: chatgpt-4 K33; chatgpt-13 A3 (dim HP₁=12, Δ_H=3); chatgpt-3 R3.

### 2.4 offen – Aussage für jede einzelne Richtung

Die Gleichheit D_ℓ(H)=V₀ ist durch 2.3 für jede Richtung äquivalent zu D_ℓ(V₀)=0. Das Büschelargument liefert dies generisch, nicht für jeden speziellen Parameterwert. Ein gesonderter Ausschluss sämtlicher spezieller Rangabfälle ist hier nicht hergeleitet; eine Gegenrealisierung durch ein Verfahren wird ebenfalls nicht behauptet. Für den folgenden Widerspruch genügt exakt die generische Richtung aus 2.2, also ist diese stärkere Aussage keine verbleibende Ranglücke.

## 3. hergeleitet (Prosa) – Widerspruch bei m=16

Wegen h*=0 erzeugt die Koszul-Abbildung auf H³ den gesamten Syzygienraum von J. Wegen e=0 und S=K′ erzeugt die Koszul-Abbildung auf J³ den gesamten Syzygienraum von K′: Ihr Rang ist 3m−n=41, gleich 3k−dim K″=90−49=41. (Ihr Kern ist H; für H³ ist der Rang 3n−s=18.)

In der generischen Richtung ℓ=λ₁a₁+λ₂a₂ gilt D_ℓ(H)=V₀. Schreibe für x∈D_ℓ(J) die Syzygie (−ℓx,x,0) in der formalen Basis (1,ℓ,ℓ_⊥) als Koszul-Bild auf H³. Dann x=y±ℓ_⊥w mit y,w∈H und ℓw∈H. Also w∈V₀ und x∈H. Damit D_ℓ(J)=H. Dieselbe Rechnung mit der Koszul-Sättigung auf J³ ergibt D_ℓ(K′)=J.

Nach §1 liegt ein x∈H mit u_λ(x)=0, u_μ(x)≠0 vor. Schreibe L₀=Fv₀, v₀≠0. Aus der dritten Koszul-Familie folgt ℓ v₀∈E. Wähle y∈H mit u_λ(y)=v₀; aus derselben Familie folgt ℓ₀v₀∈E. Damit (A-K):

```text
v₀P₁⊆E⊆K′.
```

Insbesondere v₀∈D_ℓ(K′)=J. K35a liefert den Widerspruch

```text
3=dim(v₀P₁)≤dim E=2.
```

**Folge:** Auch V₁=0 des letzten m=16-Tupels ist ausgeschlossen. Zusammen mit chatgpt-13 A4 ist das Tupel (4,0,1,0,0,7,3) ausgeschlossen. Unter den bereits hergeleiteten Ausschlüssen von chatgpt-12 und der vorgegebenen Restliste ist damit m=16 abgeschlossen: R_K(⟨3,2,16⟩)≥79 bei 2≠0. Keine Behauptung des exakten Ranges 80.

Fundstellen: chatgpt-10 §2, chatgpt-13 A2/A4.2 (Koszul-Sättigung, A-K), chatgpt-4 K35a, chatgpt-12 §4.

## 4. hergeleitet (Prosa) – Übertragung auf m=10, Fall 2, t_λ=1 (kurz)

Hier n=4,s=1,g=0,d=1,e=h*=0. Aus Astra (4c) und t_λ=1 folgt d_Ω=d_C=1. FP4 und D1a liefern R=1. Die Projektion P(a_iK″) kostet zusammen nur eine Dimension, deshalb dim E≤2 (chatgpt-13 A1). Ferner u_μ(H)⊆L₀, dim L₀=1, wie A2. Diese Aussagen brauchen weder ν=0 noch W_λ=E.

Schreibe V₀=Fh₀, H=h₀P₁⊕Fh′. Nach chatgpt-6 §4.2 ist dim HP₁∈{8,9}. Für das Büschel H/V₀→HP₁/H hat die gemeinsame Abbildung Rang 3, die Bildsumme Dimension 4 oder 5. R3 ergibt also generischen Rang 3. Somit D_ℓ(H)=V₀ generisch. Wegen h*=e=0 folgt wie §3 D_ℓ(J)=H und D_ℓ(K′)=J. Insbesondere H_λ=H, also u_λ(H)=E_λ.

Angenommen, u_μ faktorisiert nicht durch u_λ. Ist ε=1, dann gibt es x∈ker u_λ mit u_μ(x)≠0 und y mit u_λ(y)∉L₀ (weil t_λ=1). Die Bilder von x und y unter u_λ+T' u_μ sind über F(T') unabhängig: Das erste liegt nichtnull in L₀, das zweite hat nichtverschwindende Klasse modulo L₀. Widerspruch zur generischen Maximalität des Ranges ε=1. Daher ε=2 und E_λ=E, L₀⊆E. Jetzt ist (A-K) unmittelbar anwendbar, ergibt v₀P₁⊆E. Wegen des generischen Richtungsabschlusses liegt v₀ in J und K35a widerspricht dim E=2.

Damit notwendigerweise:

```text
(m=10, Fall 2, t_λ=1) ⇒ ker(u_λ|H)⊆ker(u_μ|H).
```

Fundstellen: chatgpt-6 §4.2; chatgpt-8 FP4; chatgpt-12 D1a; chatgpt-13 A1/A2; chatgpt-3 R3; Astra (4c); Übergabe L1.

## 5. offen – Grenze der Übertragung und Status

Bei m=10 erzwingt der Faktorierungsfall nicht den gleichen quadratischen Widerspruch wie §1: Der gemeinsame Fehlerkern hat nur Dimension 2 oder 3; insbesondere ist die m=16-Sättigung dim ψ(C)=2 und w_λ(C)=E nicht automatisch verfügbar. Die bloße Ungleichung aus Q17 liefert deshalb nicht 12≤10. Der positive Projektionsfall bei m=10 bleibt offen.

**Status:** Hergeleitet (Prosa) sind die Nichtfaktorisierung für m=16, der generische Richtungsabschluss, der Ausschluss des letzten m=16-Tupels sowie die notwendige Faktorisierung für m=10, Fall 2, t_λ=1. Offen bleibt die getrennte, nicht benötigte Aussage über sämtliche speziellen Richtungen und der m=10-Faktorierungsfall. Keine Neuheitsbehauptung, keine Lean-Formalisierung, keine Repo-Änderung. Die Herleitungen sind noch unabhängig gegenzulesen. Keine neue Enumeration der Restliste.

## Quellen (Stand fc41fc2589c2c05835eac9276099c2f94f1362ac)

Alle Pfade außer Astra relativ zu `erkundung/steigung-150-31/`.

- `quadratisch/chatgpt-13-m16-m10-restfaelle.md`, A0–A5, insbesondere A2, A3, A4.2.
- `quadratisch/pruefung-m16-m10-restfaelle.md`, Lesung und „Möglicher nächster Schritt“.
- `quadratisch/chatgpt-12-d1-vier-luecken.md`, D1a–D1e und §4.
- `quadratisch/chatgpt-10-m10-fall2-kopplung.md`, §2 (Koszul-Sättigung).
- `quadratisch/chatgpt-8-rangschranke.md`, FP4.
- `quadratisch/chatgpt-6-m10.md`, §4.2.
- `quadratisch/chatgpt-4-kette.md`, K30/K33/K35/K36.
- `quadratisch/chatgpt-3-ausrichtung.md`, R1/R3.
- `quadratisch/chatgpt-2-606-125.md`, Q17/Q20.
- `uebergabe-chatgpt.md`, D2*, L1, L4, L5, T7/T17.
- `erkundung/astra-lage-3/antwort.md`, (3), (4c).
