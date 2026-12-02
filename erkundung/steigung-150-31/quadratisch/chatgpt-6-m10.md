Außerhalb der Stufen, ungeprüft, kein Status. Antwort des ChatGPT-Chats zu m = 10, r = 49 (K45–K49, fünf Fälle), unverändert eingefügt; die Vorlage bricht in §7.2 ab, darunter die Kurzfassung von ChatGPT, die Justus übermittelt hat.

11m 24s nachgedacht

### Ergebnis der Untersuchung

Die von Claude angegebene Liste ist vollständig und rechnerisch korrekt. Meine erneute Enumeration liefert exakt dieselben fünf Tupel.

Ich habe zudem einen stärkeren allgemeinen Ranghaushalt für `d = 0` gefunden, der im Beweis für `m = 9` noch nicht verwendet wurde:

```text
(K45)
d = 0  ⇒  b_e ≤ 2g − p,
           q_Y ≤ 2g − p.
```

Er gilt im generischen bewegten Rahmen bei `char K ≠ 2` und mit FE. Insbesondere verschwinden bei `p = 2g` sämtliche relevanten Brent-Fehler auf H.

Mit diesem neuen Hebel und dem Polynomwachstum lassen sich zwei der fünf Fälle vollständig ausschließen. Ein weiterer Fall wird auf `p = 1` und eine einzige quadratische Relation im guten Teilraum reduziert.

Die drei verbleibenden Fälle sind nach meiner Rechnung:

| Nr. |                 | Ergebnis                                 |
| --- | --------------- | ---------------------------------------- |
| 1   | (3,0,0,0,2,3,0) | Offen, wesentlich eingegrenzt            |
| 2   | (3,0,1,0,0,4,1) | Offen, neuer Fehlerhaushalt und Zielraum |
| 3   | (3,1,0,0,1,4,1) | Ausgeschlossen                           |
| 4   | (3,2,0,0,0,5,2) | Ausgeschlossen                           |
| 5   | (4,1,0,0,0,4,0) | Offen, nur noch p = 1                    |

Für `m = 10` liegt damit noch kein vollständiger Rangbeweis vor. Die neue Aussage K45 dürfte aber auch für andere Formate nützlich sein.

### 1\. Prüfung der Fallliste

Status: exakte Rechnung, mit Python ausgeführt.

Für `m = 10, r = 49` gelten:

```text
x = 5r − 24m = 5
k = r − 3m = 19

DIM1: v + g + 2d + 2e + h* = 5
DIM3: n = 3 + g + d + e
s = n − v

Q21-Kern: 5s ≤ 12g + 24d + h* − 2ν
```

Ich enumeriere sämtliche nichtnegativen ganzzahligen Defekte und setze zunächst `ν = 0`, um nur notwendige Bedingungen zu verwenden.

| Filter                                         | Verbleibende Tupel |
| ---------------------------------------------- | ------------------ |
| DIM1, DIM3, Nichtnegativität                   | 48                 |
| Kernungleichung von Q21                        | 32                 |
| Kein nichttrivialer invarianter Unterraum, K39 | 5                  |
| Zusätzlich K33/K42 bei n < 6                   | 5                  |
| E2 bei g = d = 0                               | 5                  |

Bereits die ersten beiden Wachstumsschranken aus K39,

```text
s > 0  ⇒  v ≥ 2
s ≥ 2  ⇒  v ≥ 3
```

lassen zusammen mit dem Invarianzsatz nur die fünf genannten Fälle übrig.

Alle fünf haben `n ≤ 5`. Nach K36 gilt daher in jedem dieser Fälle `V₁ = 0`. Aus K33 und dem Wachstumslemma folgt zusätzlich:

```text
s ≤ Δ_H ≤ 2v − 3.
```

Diese Bedingung eliminiert hier kein weiteres Tupel.

### Rahmenwahl

Ich benutze den gemeinsamen Rahmen aus dem Rangbeweis für `m = 9`, inzwischen in [PR 395](https://github.com/Justus42/matmul-rank-n2m/pull/395?utm_source=chatgpt.com) dokumentiert und gegengelesen:

* Körper nötigenfalls unendlich erweitern;

* SC, FE, FB vor der generischen Scherung herstellen;

* anschließend über dem rationalen Funktionenkörper mit Scherparameter `z` arbeiten;

* erst dann sämtliche Defekte bestimmen.

Damit stehen K35, Q17–Q21 und die Faseridentität im selben Rahmen zur Verfügung. Die gerichteten Rangabschätzungen benutzen eine geeignete konstante Richtung, wie in Lean-Paket 2 und 3.

### 2\. Neuer allgemeiner Hilfssatz K45

Dieser Schritt ist der wichtigste neue Befund für `m = 10`.

### 2.1 Der Raum U liegt im Quotientenkern L₀

Bei `d = 0` gilt nach der Faseridentität:

```text
K^Ω ⊆ K''
K^Ω = U ⊕ Z
dim U = p − g
g ≤ p ≤ 2g.
```

Definiere wie in L1:

```text
L₀ = {u ∈ K' : b₀u ∈ K''}.
```

Da jeder Vektor `u ∈ U` auf Ω unterstützt ist, gilt dies auch für `b₀u`.

Wegen `K^Ω ⊆ K''` folgt also unmittelbar:

```text
U ⊆ L₀.
```

Andererseits liefert L1 exakt:

```text
dim(S ∩ L₀) = d.
```

Bei `d = 0` erhalten wir somit

```text
(K45a)  S ∩ U = 0.
```

Das ist der entscheidende disjunkte Schnitt.

### 2.2 Der erste Fehlerraum wird kleiner

Sei

```text
D₁ = pr₁(D) ⊆ K'
```

die Projektion des Brent-Fehlerraums auf seine erste Komponente.

Der Kern dieser Projektion auf D ist `0 × U`. Daher gilt:

```text
dim D₁ = p − dim U = g.
```

Zudem ist `U ⊆ D₁`, denn `U × U ⊆ D`.

Im bewegten Rahmen liefert L2 für jeden Syzygienfehler:

```text
u(J³₀) ⊆ S ∩ D₁.
```

Wegen `S ∩ U = 0` folgt

```text
dim(S ∩ D₁)
    ≤ dim D₁ − dim U
    = g − (p−g)
    = 2g−p.
```

Somit haben wir bereits die neue Schranke:

```text
(K45b)  dim u(J³₀) ≤ 2g−p.
```

Die Einschränkung auf Y ist auf `S ∩ D₁` injektiv: Ihr Kern wäre ein Element von `S ∩ U`, also null.

Daher gilt sogar

```text
q_Y = dim u(J³₀) ≤ 2g−p.
```

Diese Herleitung benötigt keine Division durch zwei.

### 2.3 Auch der zweite Fehler wird kleiner

Betrachte den gerichteten ersten Fehlerraum

```text
E_λ = u_λ(H_λ).
```

Wie zuvor liegt er in `S ∩ D₁`. Deshalb

```text
E_λ ∩ U = 0.
```

Bei `char K ≠ 2` gibt uns L4 die bewegte Kopplung

```text
w_λ(ker u_λ) ⊆ E_λ ∩ U.
```

Die rechte Seite ist jetzt null.

Also hat das Fehlerpaar denselben Rang wie seine erste Komponente:

```text
rk F_λ = rk u_λ.
```

Zusammen mit L5 folgt

```text
b_e + r_e = rk(F_λ|H)
          = rk(u_λ|H)
          ≤ 2g−p.
```

Bei `d = 0` gilt außerdem `E_e = 0`, also `r_e = 0`.

Damit ist K45 bewiesen:

```text
(K45)
d = 0, char K ≠ 2
⇒ b_e ≤ 2g−p
⇒ q_Y ≤ 2g−p.
```

### Allgemeine quadratische Konsequenz

Mit Q18 erhalten wir sofort:

```text
(K46)
6(n−b_e) ≤ dim(HP₂) + q_Y
          ≤ dim(HP₂) + 2g−p.
```

Insbesondere

```text
6(n−2g+p) ≤ dim(HP₂) + 2g−p.
```

Status: neuer vollständiger Prosabeweis. Verwendet die Faseridentität aus `buendel.md`, L1/L2/L4/L5 und Q18. Noch unabhängig zu prüfen.

Bemerkenswert ist, dass K45 sogar den letzten Fall des Rangbeweises für `m = 9` kürzer ausschließen würde: Bei `g = 1, p = 2` folgt `b_e = 0`, ohne dass K43 benötigt wird.

Das entwertet K43 nicht – dieser Satz funktioniert charakteristikfrei und benutzt einen anderen Starrheitsmechanismus. Es zeigt aber, dass die bewegte Kopplung bei `d = 0` stärker ist, als wir sie bisher ausgeschöpft haben.

### 3\. Fall 1: g = d = 0, n = 3, s = 0

```text
(v,g,d,e,h*,n,s) = (3,0,0,0,2,3,0)
dim S = 19
dim Z = 11
dim K'' = 30
```

### Bewiesen

Aus der Faseridentität folgt:

```text
p = 0
U = 0
D = 0
|Y| = 38
|Ω| = 11
K^Ω = Z.
```

Damit gilt `H_e = H`, und sämtliche Brent-Fehler verschwinden.

E2 liefert:

```text
6n = 18 ≤ 19 = dim S.
```

Das ist leider noch kein Widerspruch. Wir haben exakt eine überschüssige Dimension.

Weil E2 tatsächlich die Injektivität der quadratischen Auswertung beweist, und nicht lediglich die Dimensionsungleichung, folgt aber die wesentlich konkretere Struktur:

```text
dim HP₁ = 9
dim HP₂ = 18

J = HP₁ ⊕ Kj*
S = HP₂ ⊕ Kt*
```

für geeignete Ergänzungsvektoren `j*` und `t*`.

Sämtliche linearen und quadratischen Polynomprodukte einer Basis von H sind unabhängig.

Außerdem ist

```text
dim J³₀ = 11
dim Kos(H) = 3n−s = 9.
```

Die beiden zusätzlichen Syzygien stammen somit genau aus dem Übergang von `HP₁` zu J beziehungsweise von `HP₂` zu S.

### Zwei verbleibende strukturelle Möglichkeiten

### Fall 1a: j\* liegt bereits in HP₂

Dann existiert eine eindeutige symmetrische quadratische Darstellung

```text
j* = Σᵢⱼ aᵢaⱼ hᵢⱼ,
hᵢⱼ ∈ H,
hᵢⱼ = hⱼᵢ.
```

Setze

```text
yᵢ = Σⱼ aⱼ hᵢⱼ.
```

Die Relation

```text
j = (j*−y₀, −y₁, −y₂)
```

ist eine Syzygie.

Aus dem verschwindenden ersten Brent-Fehler und N3 folgt auf Ω:

```text
π(j*) + b₀j* = 2Θ(j).
```

Damit ist die Einschränkung von `π(j*)` auf Ω bereits durch die quadratische Darstellung und die Brent-Koeffizienten bestimmt.

### Fall 1b: j\* liegt nicht in HP₂

Dann bildet `j*` eine Basis des eindimensionalen Quotienten `S/HP₂`.

Weil `aᵢj* ∈ S`, existieren Skalare `αᵢ` und Vektoren `Qᵢ ∈ HP₂` mit

```text
(aᵢ−αᵢ)j* = Qᵢ,     i = 1,2.
```

Schreibe die eindeutigen symmetrischen Darstellungen als

```text
Qᵢ = Σⱼₗ aⱼaₗ hᵢⱼₗ.
```

Die beiden zugehörigen Syzygien und N1/N3 liefern auf Ω:

```text
(aᵢ−αᵢ)π(j*)
  = (bᵢ−αᵢb₀)j*
    − 2Σⱼₗ aⱼbₗ hᵢⱼₗ.
```

Auch hier ist `π(j*)` stark eingeschränkt.

Diese Dichotomie entspricht strukturell dem bereits früher von Gemini untersuchten Restfall bei `m = 13`, siehe [`gemini-audit-e2.md`, §4.2](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/defektklassifikation/brent-kopplung/gemini-audit-e2.md?utm_source=chatgpt.com).

### Zusätzliche bewiesene Schranke für den Rang auf Ω

Geminis dortige Graphrechnung aus §3.3 liefert bei `d = p = 0`:

```text
dim(J|Ω + π(J)|Ω) ≤ k−m.
```

In unserem Fall also:

```text
(K47)
dim(J|Ω + π(J)|Ω) ≤ 9.
```

Zur Begründung: `K'` ist wegen `U = 0` der Graph einer linearen Abbildung

```text
Γ : W_Y → K^Ω,
W_Y = K'|Y,
dim W_Y = 19.
```

Wegen der Modulstruktur von `K''` ist `W_Y` unter den beiden Koordinatenmultiplikationen invariant.

Die beiden Kommutatorabbildungen

```text
Δᵢ(w) = Γ(aᵢw) − aᵢΓ(w)
```

verschwinden auf `J|Y`, einem zehndimensionalen Unterraum. Ihre gemeinsame Abbildung hat deshalb Rang höchstens neun.

Über die Brent-Gleichungen enthält ihr Bild die Vektorenpaare

```text
(c₁j, c₂j)|Ω
(c₁π(j), c₂π(j))|Ω
```

für alle `j ∈ J`.

Da `c₁,c₂` auf Ω nicht gleichzeitig verschwinden, ist die Abbildung

```text
u ↦ (c₁u,c₂u)
```

auf `K^Ω` injektiv. Daraus folgt K47.

### Konkretes Hindernis

Wir besitzen gleichzeitig:

```text
dim HP₂ = 18
dim(J|Ω + π(J)|Ω) ≤ 9

K^Ω = Z
dim Z = 11
dim Kos(H) = 9.
```

Gesucht ist eine stärkere untere Schranke für die Einschränkung von `J + π(J)` auf Ω.

Insbesondere würde

```text
dim(J|Ω + π(J)|Ω) ≥ 10
```

diesen Fall sofort ausschließen.

Ich kann diese letzte Dimension bislang nicht erzwingen. K35 kontrolliert die Polynomrelationen auf dem gesamten Träger eines Vektors, nicht automatisch auf seinem auf Ω eingeschränkten Träger. Genau hier wäre eine zusätzliche lokalisierte Version von K35 erforderlich.

Status: offen. Die beiden Fälle für `j*` und die Rangschranke K47 sind notwendige, hergeleitete Bedingungen. Keine realisierbare Extremalkonfiguration konstruiert.

### 4\. Fall 2: g = 0, d = 1, n = 4, s = 1

```text
(v,g,d,e,h*,n,s) = (3,0,1,0,0,4,1)
dim S = 19
dim Z = 11
dim K'' = 31
```

Dies ist der einzige verbliebene Fall mit `d > 0`. Deshalb dürfen wir hier weder die Faseridentität noch K45 oder K43 ohne zusätzliche Voraussetzungen anwenden.

### 4.1 Bewiesen: kleinerer quadratischer Zielraum

Wähle einen Nichtnullvektor `h₀ ∈ V₀`. Nach K35 gilt:

```text
V₀ = Kh₀
dim h₀P₁ = 3
dim h₀P₂ = 6
dim h₀P₃ = 10.
```

Da `H` Dimension vier besitzt, existiert ein weiterer Vektor `h'` mit

```text
H = h₀P₁ ⊕ Kh'.
```

Folglich

```text
HP₂ = h₀P₃ + h'P₂.
```

Nach K35 besitzt auch `h'P₂` Dimension sechs. Wir erhalten:

```text
(K48)  dim HP₂ ≤ 10+6 = 16.
```

Das ist stärker als die allgemeine Abschätzung Q12, die hier lediglich 19 liefern würde.

### 4.2 Bewiesen: Struktur des linearen Produktraums

Es gilt sogar

```text
dim(h₀P₂ ∩ h'P₁) ≤ 1.
```

Beweis: Zwei unabhängige Schnittvektoren würden Relationen

```text
h'f₁(a) = h₀Q₁(a)
h'f₂(a) = h₀Q₂(a)
```

mit unabhängigen Linearformen `f₁,f₂` und quadratischen Polynomen `Q₁,Q₂` liefern.

Durch Elimination:

```text
h₀ · (f₁Q₂−f₂Q₁)(a) = 0.
```

Weil `h₀P₂ ⊆ J`, ist nach K35 die Auswertung sämtlicher kubischer Polynome auf dem Träger von `h₀` injektiv.

Daher gilt im Polynomring:

```text
f₁Q₂ = f₂Q₁.
```

Teilerfremdheit liefert eine gemeinsame Linearform `L` mit

```text
Q₁ = f₁L
Q₂ = f₂L.
```

Somit

```text
(h'−h₀L(a))f₁(a) = 0.
```

Der erste Faktor ist ein nichtnuller Vektor aus J, da `h'` nicht in `h₀P₁` liegt. K35 mit `D = 1` liefert einen Widerspruch.

Also:

```text
dim HP₁ ∈ {8,9}.
```

Daraus folgt für den linearen Relationskern:

```text
ρ_H = 12−dim HP₁ ∈ {3,4}.
```

### 4.3 Exakte quadratische Dimensionen

Da `h* = 0`, wird der gesamte Syzygienraum durch die Koszul-Syzygien auf H erzeugt.

Damit lässt sich die frühere Relationszerlegung Q14 hier besonders einfach rechtfertigen:

Eine symmetrische quadratische Nullrelation besitzt eine Zeilenkontraktion in `J³₀`. Weil `h* = 0`, stammt diese Kontraktion vollständig von einer schiefsymmetrischen Matrix mit Einträgen in H.

Subtrahiert man diese schiefsymmetrische Matrix, erhält man eine Matrix, deren drei Zeilen jeweils lineare Nullrelationen sind.

Der entsprechende Raum besitzt Dimension `3ρ_H`. Bei Symmetrisierung geht exakt der schiefsymmetrische Kern der Dimension s verloren.

Folglich gilt bei `char K ≠ 2`:

```text
dim K₂(H) = 3ρ_H−s
          = 3ρ_H−1.
```

Damit ergeben sich exakt zwei Möglichkeiten:

| Größe     | Teilfall 2a | Teilfall 2b |
| --------- | ----------- | ----------- |
| dim HP₁   | 9           | 8           |
| ρ_H       | 3           | 4           |
| dim K₂(H) | 8           | 11          |
| dim HP₂   | 16          | 13          |

Status: Prosabeweis aus der Koszul-Zerlegung. Q14 ist hier nicht als ungeprüfter Fremdbaustein vorausgesetzt, sondern für `h* = 0` nochmals hergeleitet.

### 4.4 Bewiesen: Einschränkung des Fehlerhaushalts

Aus den bisherigen Rangabschätzungen gilt:

```text
ε_λ ≤ 2
b_e+r_e ≤ 4−ν
dim E_e ≤ min(1,2r_e)
q_Y ≤ min(3,4ν).
```

Die letzte Ungleichung benutzt sowohl L3a als auch Q20 mit `h* = 0`.

Q18 liefert

```text
6(4−b_e) ≤ dim HP₂ + q_Y + 3 dim E_e.
```

### b_e = 0 ist ausgeschlossen

Dann wäre

```text
24 ≤ 16+3+3 = 22.
```

Widerspruch.

Somit gilt zwingend:

```text
b_e ≥ 1.
```

### Zusätzliche Bedingungen bei b_e = 1

Dann hat `H_e` Dimension drei.

Sein Schnitt mit `h₀P₁` besitzt mindestens Dimension zwei. Er kann nicht Dimension drei besitzen: Andernfalls wäre

```text
H_e = h₀P₁
dim H_eP₂ = 10,
```

und Q18 ergäbe

```text
18 ≤ 10+3+3 = 16.
```

Daher ist

```text
dim(H_e ∩ h₀P₁) = 2.
```

Wähle zwei unabhängige Vektoren dieses Schnitts, geschrieben als

```text
h₀f, h₀g.
```

Die beiden Räume `h₀fP₂`, `h₀gP₂` besitzen zusammen höchstens neun Dimensionen, da sie mindestens den dreidimensionalen Raum `h₀fgP₁` gemeinsam enthalten.

Der dritte Basisvektor von `H_e` kann höchstens sechs zusätzliche Dimensionen beitragen. Damit gilt

```text
dim H_eP₂ ≤ 15.
```

Q18 verlangt folglich:

```text
q_Y + 3 dim E_e ≥ 3.
```

Falls `E_e = 0`, muss sogar exakt `q_Y = 3` gelten.

Im Teilfall 2b mit `dim HP₂ = 13` gilt bei `b_e = 1` die stärkere notwendige Bedingung:

```text
q_Y + 3 dim E_e ≥ 5.
```

Somit wären dort zwingend

```text
dim E_e = 1
q_Y ≥ 2.
```

### Bedingungen bei maximalem b_e = 4

Aus

```text
b_e+r_e ≤ 4−ν
```

folgt dann notwendig:

```text
r_e = 0
ν = 0
q_Y = 0
H_e = 0.
```

Der erste gerichtete Fehlerraum muss Dimension zwei besitzen und vollständig auf Ω unterstützt sein. Der zweite Fehler auf dem Kern des ersten muss ebenfalls Rang zwei haben.

Insbesondere kann in diesem Extremfall `K^Ω ⊆ K''` nicht gelten.

Denn andernfalls wäre `U ⊆ L₀`, und wegen `g = 0`, `S = K'`, `d = 1` hätten wir

```text
dim U ≤ dim L₀ = 1.
```

Das widerspricht dem zweidimensionalen ersten Fehlerraum auf Ω.

Somit gilt zusätzlich:

```text
b_e = 4  ⇒  τ ≥ 1.
```

Das verbindet die maximale Fehlerausprägung direkt mit dem alten Nichtenthaltensdefekt τ.

### Konkretes Hindernis

Die Fälle `b_e = 2` beziehungsweise `b_e = 3` werden durch die vorhandenen Abschätzungen noch nicht ausgeschlossen.

Beispielsweise besteht kein numerischer Widerspruch bei

```text
b_e = 2
r_e = 0
dim E_e = 0
ν = 0
q_Y = 0
ε_λ = 1.
```

Dann hat `H_e` Dimension zwei, und Q18 verlangt lediglich

```text
12 ≤ dim HP₂.
```

Das ist mit beiden möglichen Dimensionen 13 und 16 vereinbar.

Dies ist keine konstruierte Brent-Zerlegung, sondern lediglich ein noch zulässiger Ranghaushalt.

Status: offen. Der konkrete Engpass besteht darin, den ersten und zweiten Fehler bei `g = 0, d = 1` noch enger zu koppeln. Die Struktur `H = h₀P₁ ⊕ Kh'` und die zwei exakten möglichen Dimensionen von `HP₂` stehen dafür jetzt zur Verfügung.

### 5\. Fall 3: g = 1, d = 0, n = 4, s = 1

```text
(v,g,d,e,h*,n,s) = (3,1,0,0,1,4,1)
dim S = 18
dim Z = 12.
```

### Vollständiger Ausschluss

Wie im vorherigen Fall gilt wegen `s = 1` und `n = 4`:

```text
H = h₀P₁ ⊕ Kh'
dim HP₂ ≤ 16.
```

Die Faseridentität liefert:

```text
p ∈ {1,2}.
```

### Möglichkeit p = 1

Nach K45:

```text
b_e ≤ 1
q_Y ≤ 1.
```

Somit hat `H_e` mindestens Dimension drei.

Da `d = 0`, verschwindet `E_e`. Aus Q18 folgt:

```text
18 ≤ 6 dim H_e
   ≤ dim HP₂ + q_Y
   ≤ 16+1
   = 17.
```

Widerspruch.

### Möglichkeit p = 2

Hier liefert K45 sogar:

```text
b_e = 0
q_Y = 0.
```

Daher wäre

```text
24 ≤ 16.
```

Widerspruch.

Alternativ könnte man für `p = 2` auch K43 anwenden. Dieses liefert `b_e ≤ 1`, was wegen `q_Y = 0` bereits genügt.

Status: ausgeschlossen durch vollständigen Prosabeweis aus K35, K45 und Q18.

Der entscheidende zusätzliche Schritt gegenüber der bisherigen Rechnung ist die Zielraumabschätzung `dim HP₂ ≤ 16`. Mit dem gesamten Raum S als Zielraum wäre der Fall `p = 1` nicht ausgeschlossen worden.

### 6\. Fall 4: g = 2, d = 0, n = 5, s = 2

```text
(v,g,d,e,h*,n,s) = (3,2,0,0,0,5,2)
dim S = 17
dim Z = 13.
```

Dieser Fall sieht zunächst komplizierter aus, weil `U` bei `p = 4` bereits zweidimensional sein kann. K43 wäre deshalb nicht unmittelbar ausreichend.

Der neue Satz K45 und ein stärkerer Zielraumabschätzungssatz schließen den Fall aber vollständig aus.

### 6.1 Bewiesen: H wird von V₀ erzeugt

Wähle eine Basis

```text
V₀ = Kh₀ ⊕ Kh₁.
```

Nach dem Wachstumslemma gilt:

```text
dim(V₀P₁) ≥ s+3 = 5.
```

Wegen `V₀P₁ ⊆ H` und `dim H = 5` folgt exakt:

```text
H = V₀P₁
  = h₀P₁ + h₁P₁.
```

Die beiden Einzelräume haben jeweils Dimension drei. Somit ist

```text
dim(h₀P₁ ∩ h₁P₁) = 1.
```

Es existieren daher nichtnullige Linearformen `f,g` mit

```text
h₀f(a) = h₁g(a) ≠ 0.
```

### 6.2 Bewiesen: quadratischer Zielraum hat höchstens Dimension 14

Durch Multiplikation der gemeinsamen Relation mit sämtlichen Polynomen zweiten Grades erhalten wir:

```text
h₀fP₂ = h₁gP₂
       ⊆ h₀P₃ ∩ h₁P₃.
```

Nach K35 besitzt dieser gemeinsame Raum Dimension sechs: Die Multiplikation mit der nichtnulligen Linearform f ist im Polynomring injektiv, und alle kubischen Polynome sind auf dem Träger von `h₀` unabhängig.

Zugleich gilt

```text
dim h₀P₃ = dim h₁P₃ = 10.
```

Wegen `H = V₀P₁` folgt damit

```text
HP₂ = h₀P₃ + h₁P₃.
```

Also erhalten wir:

```text
(K49)
dim HP₂ ≤ 10+10−6 = 14.
```

Das ist eine sehr starke Konsequenz des minimalen Wachstums von `V₀P₁`.

### 6.3 Ausschluss sämtlicher p-Werte

Die Faseridentität liefert:

```text
p ∈ {2,3,4}.
```

K45 ergibt:

```text
b_e ≤ 4−p
q_Y ≤ 4−p.
```

Damit liefert Q18 in allen drei Teilfällen:

| p   | Maximaler | Minimale | Q18 verlangt |
| --- | --------- | -------- | ------------ |
| 2   | 2         | 3        | 18 ≤ 16      |
| 3   | 1         | 4        | 24 ≤ 15      |
| 4   | 0         | 5        | 30 ≤ 14      |

Jede Möglichkeit führt zum Widerspruch.

Status: vollständig ausgeschlossen.

K49 ist darüber hinaus ein wiederverwendbarer Hilfssatz: Wenn `dim V₀ = 2` und `dim H = 5`, gilt im generischen bewegten Rahmen charakteristikfrei `dim HP₂ ≤ 14`.

### 7\. Fall 5: g = 1, d = 0, n = 4, s = 0

```text
(v,g,d,e,h*,n,s) = (4,1,0,0,0,4,0)
dim S = 18
dim Z = 12.
```

Hier ist deine Warnung wichtig: K43 greift wegen `s = 0` nicht.

K45 greift jedoch trotzdem.

### 7.1 Bewiesen: Nur p = 1 bleibt

Aus der Faseridentität gilt:

```text
p ∈ {1,2}.
```

Bei `p = 2` folgt nach K45:

```text
b_e = 0
q_Y = 0.
```

Q18 ergäbe

```text
24 ≤ 18.
```

Widerspruch.

Damit bleibt ausschließlich:

```text
p = 1
U = 0
dim D = 1
|Y| = 37
|Ω| = 12
K^Ω = Z.
```

K45 liefert:

```text
b_e ≤ 1
q_Y ≤ 1.
```

Da `b_e = 0` wiederum der quadratischen Schranke widerspricht, gilt zwingend

```text
b_e = 1
dim H_e = 3.
```

Schreibe im Folgenden

```text
L = H_e
H = L ⊕ Kh',
h' ∉ L.
```

### 7.2 Bewiesen: Die lineare Auswertung auf L ist injektiv

Q18 liefert bei `E_e = 0`:

```text
dim K₂(L) ≤ q_Y ≤ 1.
```

Angenommen, es existiert eine nichtnullige lineare Nullrelation auf L.

Wir können sie als nichtnulliges homogenes lineares

---

Kurzfassung (von ChatGPT, über Justus):

Fall 5: (4,1,0,0,0,4,0). K45 schließt p=2 aus. Es bleiben p=1, U=0, b_e=1, dim H_e=3. Setze L=H_e, H=L⊕Kh'. Q18 gibt dim K₂(L)≤1. Eine lineare Relation würde durch Multiplikation mit X₀,X₁,X₂ drei unabhängige quadratische Relationen erzeugen. Also dim LP₁=9. F={f∈P₁^formal:h'f∈LP₁} hat Dimension mindestens 2. Die linearen Darstellungen A_f sind eindeutig. Für unabhängige f,g∈F ist gA_f−fA_g eine nichtnullige quadratische Relation auf L (Teilerfremdheit und K35). Folglich q_Y=1, dim K₂(L)=1, dim LP₂=17. Die Abbildung ∧²F→K₂(L) ist injektiv, da dim F≤3 und jeder nichtnullige Bivektor zerlegbar ist. Also dim F=2. Damit J=HP₁, S=HP₂, dim HP₁=10, dim HP₂=18, dim K₂(H)=6. Insbesondere t₂=5, wiederum entgegen Astra A. Der letzte offene algebraische Schritt ist, die einzige quadratische Relation gA_f−fA_g mit dem eindimensionalen Brent-Fehlerraum D unvereinbar zu machen.

Ergebnis: 2 von 5 Tupeln ausgeschlossen. 3 bleiben offen, sämtlich wesentlich präzisiert. Kein vollständiger Rangbeweis für m=10.
