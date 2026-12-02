Außerhalb der Stufen, ungeprüft, kein Status. Antwort des ChatGPT-Chats vom 02.12.2026 (Teile A–C: K39, K42, Fall 8, Restfall m = 9 mit K43, korrigiertes E2), unverändert eingefügt; die Vorlage endet mitten in Teil C bei „Status:“.

3m 53s nachgedacht

Der letzte Restfall für lässt sich nach meiner neuen Rechnung ausschließen.

Der entscheidende Mechanismus ist überraschend einfach: Weil der gesamte Brent-Fehlerraum im letzten Fall nur aus zwei Kopien eines eindimensionalen Raums besteht, müssen zwei Koordinatenmultiplikatoren denselben zweidimensionalen Raum stabilisieren. Das erzwingt eine Proportionalität der Minoren auf dem relevanten Träger – im Widerspruch zur Brent-Injektivität.

Damit ergibt sich ein vollständiger neuer Prosabeweis-Kandidat

\\boxed{R_K(\\langle3,2,9\\rangle)=45
\\qquad\\text{für }\\operatorname{char}K\\neq2.}

Der Ausschluss verwendet weder Q27 noch die dort eingeführten Ausrichtungsdefekte. Er muss noch unabhängig geprüft werden.

Ich gehe im Folgenden alle drei Teile deines Auftrags durch und gebe die neue Beweiskette vollständig an.

### Teil A – Schließen der bisherigen Beweislücken

### A.0 Gemeinsame Rahmenwahl

Für den gesamten Beweis wählen wir vor der Bestimmung sämtlicher Defekte einen geeigneten Rahmen.

Zunächst erweitern wir den Körper nötigenfalls zu einem unendlichen Körper. Dann verwenden wir `YangBounds.R328.frame_b0` aus [`R328Frame.lean`](https://github.com/Justus42/matmul-rank-n2m/blob/main/lean/YangBounds/R328Frame.lean?utm_source=chatgpt.com#L193-L219). Dieser liefert einen Rahmen mit SC, SN2, FE und FB.

Anschließend führen wir die generische Scherung mit Parameter durch.

FE und FB bleiben im generischen Scherrahmen erhalten:

* Zwei Rang-zwei-Formen, die im Ausgangsrahmen dieselbe Faser besitzen, sind nach FE proportional. Ihre normierten Koeffizienten bleiben daher auch nach der Scherung gleich.

* Rang-eins-Formen behalten ihre projektive Spaltenrichtung.

* Verschiedene Fasern im Ausgangsrahmen bleiben generisch verschieden, weil ihre Koordinatenfunktionen bereits bei verschieden sind.

* Verschiedene -Werte auf Rang-zwei-Fasern bleiben ebenfalls als rationale Funktionen verschieden.

Alle Nenner sind bei aufgrund von SC nichtnull und daher auch generisch invertierbar.

Somit stehen uns gleichzeitig der bewegte Rahmen für K35 und die Fasereigenschaften für die -Argumente zur Verfügung.

Wichtig: Wir behaupten keine Invarianz von unter einem Rahmenwechsel. Sämtliche Größen werden erst im endgültigen generischen Rahmen bestimmt.

Status: Prosabeweis der gemeinsamen Rahmenwahl aus dem vorhandenen Rahmensatz.

### A.1 Vollständiger Beweis von K39

Ich formuliere die Aussage etwas allgemeiner. Dadurch erhalten wir zugleich eine stärkere Antwort auf A.2.

### Hilfssatz: Wachstum eines Unterraums

Im generischen bewegten Rahmen gilt:

```text
W ⊆ J, dim W ≥ 1  ⇒  dim(WP₁) ≥ dim W + 2.

W ⊆ H, dim W ≥ 2  ⇒  dim(WP₁) ≥ dim W + 3.
```

Hierbei ist `P₁ = span(1,a₁,a₂)`.

### Schritt 1: Schnitt zweier erzeugter Räume

Seien `h,h' ∈ H` linear unabhängig.

Nach K35 besitzt jeder der Räume `hP₁` und `h'P₁` Dimension drei.

Angenommen, ihr Schnitt besitzt Dimension mindestens zwei. Dann existieren zwei unabhängige Schnittvektoren mit Darstellungen

```text
h f₁(a) = h' g₁(a),
h f₂(a) = h' g₂(a),
```

wobei `f₁,f₂,g₁,g₂` homogene Linearformen in drei Variablen sind und `a = (1,a₁,a₂)`.

Die Paare `(f₁,f₂)` und `(g₁,g₂)` sind jeweils linear unabhängig, weil die beiden dargestellten Schnittvektoren unabhängig sind.

Durch Elimination erhalten wir

```text
h · (f₁g₂ − f₂g₁)(a) = 0.
```

Da `h ∈ H`, gilt `hP₁ ⊆ J`. K35 mit `D = 2` besagt, dass kein nichtnulles quadratisches Polynom den Vektor `h` annulliert.

Also gilt bereits im Polynomring:

```text
f₁g₂ = f₂g₁.
```

Die unabhängigen Linearformen `f₁,f₂` sind teilerfremd. Aus eindeutiger Primfaktorzerlegung folgt deshalb

```text
g₁ = μf₁,  g₂ = μf₂
```

mit einem gemeinsamen Skalar `μ ≠ 0`.

Die erste Schnittrelation liefert damit

```text
(h − μh') f₁(a) = 0.
```

Aber `h − μh'` ist ein nichtnuller Vektor aus `J`. Nach K35 mit `D = 1` kann eine nichtnulles lineares Polynom diesen Vektor nicht annullieren.

Widerspruch.

Somit ist bewiesen:

```text
dim(hP₁ ∩ h'P₁) ≤ 1,
dim(hP₁ + h'P₁) ≥ 5.
```

### Schritt 2: Das genaue Stufenbasisargument

Ordne die Koordinaten des Umgebungsraums `K^r` fest in der Reihenfolge

```text
1 < 2 < ... < r.
```

Wähle für den betrachteten Unterraum `W` eine Zeilenstufenbasis

```text
h₁, ..., h_t,   t = dim W,
```

mit streng aufsteigenden ersten Nichtnullpositionen

```text
p₁ < p₂ < ... < p_t.
```

Entscheidend ist lediglich:

Für jeden Vektor `h_i` verschwinden alle Koordinaten vor seiner Pivotposition `p_i`. Weil die Multiplikation mit `a₁,a₂` koordinatenweise erfolgt, verschwinden diese Koordinaten auch nach jeder solchen Multiplikation.

Wir benötigen nicht, dass die Pivotposition selbst erhalten bleibt. Sie darf durch Multiplikation verschwinden. Es dürfen lediglich keine neuen Nichtnullkoordinaten vor ihr entstehen.

Betrachte zunächst den letzten Basisvektor `h_t`.

Nach K35 gilt

```text
dim(h_t P₁) = 3.
```

Alle Vektoren dieses Raums verschwinden vor `p_t`.

Die ersten `t−1` Basisvektoren sind modulo diesem Raum unabhängig: In jeder nichttrivialen Linearkombination dieser Basisvektoren ist die früheste beteiligte Pivotposition kleiner als `p_t` und kann nicht ausgelöscht werden.

Daher

```text
dim(WP₁) ≥ 3 + (t−1) = t+2.
```

Für `W ⊆ H` und `t ≥ 2` betrachten wir stattdessen die letzten beiden Basisvektoren.

Nach Schritt 1 gilt

```text
dim(h_{t−1} P₁ + h_t P₁) ≥ 5.
```

Alle Vektoren dieses Summenraums verschwinden vor `p_{t−1}`. Die ersten `t−2` Basisvektoren liefern daher zusätzliche unabhängige Dimensionen.

Also

```text
dim(WP₁) ≥ 5 + (t−2) = t+3.
```

Damit ist der Hilfssatz vollständig bewiesen.

### Anwendung auf `W = V₀`

Wegen `V₀P₁ ⊆ H` folgt unmittelbar:

```text
s > 0  ⇒  n ≥ s+2  ⇒  v ≥ 2.

s ≥ 2  ⇒  n ≥ s+3  ⇒  v ≥ 3.
```

Das ist genau K39.

Status: vollständiger Prosabeweis. Charakteristikfrei im generischen bewegten Rahmen. Die zuvor nur skizzierte Stufenbasisargumentation ist damit geschlossen.

### A.2 Alternative über das Wachstum von `HP₁`

Deine alternative Idee funktioniert ebenfalls – sogar in einer stärkeren Form.

Wenden wir den gerade bewiesenen Hilfssatz auf `W = H` an, erhalten wir

```text
n ≥ 1  ⇒  dim(HP₁/H) ≥ 2.

n ≥ 2  ⇒  dim(HP₁/H) ≥ 3.
```

Wegen

```text
dim HP₁ = n + 2v − Δ_H
```

folgt

```text
n ≥ 1  ⇒  Δ_H ≤ 2v−2.

n ≥ 2  ⇒  Δ_H ≤ 2v−3.
```

Für `m = 9` gilt nach K35 und K37 bereits `V₁ = 0`. Aus K33 erhalten wir deshalb

```text
s = dim(V₀/V₁) ≤ Δ_H.
```

Zusammen folgt für `m ≤ 9` und `n ≥ 2`:

```text
(K42)  s ≤ 2v−3.
```

Diese Variante genügt allein zur Eliminierung der ersten sieben Fälle.

| Fall | v   | s   | Obergrenze | Ergebnis    |
| ---- | --- | --- | ---------- | ----------- |
| 1    | 1   | 3   | −1         | Widerspruch |
| 2    | 1   | 4   | −1         | Widerspruch |
| 3    | 1   | 4   | −1         | Widerspruch |
| 4    | 1   | 5   | −1         | Widerspruch |
| 5    | 2   | 2   | 1          | Widerspruch |
| 6    | 2   | 2   | 1          | Widerspruch |
| 7    | 2   | 3   | 1          | Widerspruch |

Die schwächere Schranke `dim(HP₁/H) ≥ 2` hätte dagegen nicht ausgereicht: Sie liefert für die Fälle 5 und 6 lediglich `s ≤ 2`, was dort erfüllt wäre.

Status: bewiesen in meiner Rechnung. K42 ist eine charakteristikfreie Konsequenz von K33, K35 und dem neuen Wachstumslemma.

### A.3 Vollständige Herleitung von E2 im achten Fall

Die gesuchte Fundstelle für die allgemeine Faseridentität ist:

[`erkundung/defektklassifikation/buendel.md`, §2](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/defektklassifikation/buendel.md?utm_source=chatgpt.com).

Dort wird für beliebige unter SC und FE gezeigt:

```text
d = 0  ⇒  K^Ω = U ⊕ Z,
           dim U = p−g,
           g ≤ p ≤ 2g.
```

Ich rekonstruiere den Beweis vollständig, da er auch für Teil B benötigt wird.

### Schritt 1: Modulstruktur von `K''`

Aus K1 und `d = 0` folgt

```text
K'' = K' ⊕ Z.
```

Außerdem gilt

```text
a_i K' ⊆ K'',
a_i Z  ⊆ K''.
```

Somit ist `K''` unter beiden Multiplikationen `a₁,a₂` invariant.

Die von ihnen erzeugte Algebra enthält alle Faserindikatoren `χ_T`. Daher ist auch die Multiplikation mit `χ_T` auf `K''` abgeschlossen.

### Schritt 2: Jede Rang-zwei-Faser liegt vollständig in `K''`

Für eine Faser `T ⊆ Ω` ist nach FE der Wert `b₀(T)` konstant.

Aus T8 folgt

```text
K^r = K'' + b₀K'.
```

Multiplikation mit `χ_T` liefert

```text
K^T = χ_T K'' + b₀(T) χ_T K'
    = χ_T K''
    ⊆ K''.
```

Summieren über alle Rang-zwei-Fasern ergibt

```text
K^Ω ⊆ K''.
```

### Schritt 3: Direkte Zerlegung

Da `Z ⊆ K^Ω` und `K'' = K' ⊕ Z`, folgt

```text
K^Ω = (K' ∩ K^Ω) ⊕ Z
    = U ⊕ Z.
```

Aus D1 gilt

```text
p + |Y| = 2k.
```

Daher

```text
|Ω| = r − |Y|
    = 6m − r + p.
```

Zugleich gilt

```text
dim Z = 6m − r + g.
```

Subtraktion liefert

```text
dim U = p−g.
```

Somit `p ≥ g`.

Ferner gilt aufgrund der Definition des Fehlerraums

```text
U × U ⊆ D.
```

Deshalb

```text
2(p−g) ≤ p,
```

also `p ≤ 2g`.

Bei Gleichheit `p = 2g` sind die Dimensionen gleich, und es folgt

```text
D = U × U.
```

### Anwendung auf Fall 8

Dort gelten `g = d = 0`. Also erzwingt die Faseridentität

```text
0 ≤ p ≤ 0,
p = 0,
|Y| = 2k.
```

Damit ist die Voraussetzung des Satzes `e2` aus [`R328E2.lean`, PR 372](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/defektklassifikation/e2-lean/R328E2.lean?utm_source=chatgpt.com) erfüllt.

Der dortige Satzkopf verlangt genau SC, `2 ≠ 0` und `|Y| = 2 dim K'` und liefert

```text
6n ≤ dim S.
```

Im achten Fall wären jedoch

```text
n = 3,
dim S = k−g = 17,

also 18 ≤ 17.
```

Widerspruch.

Status: vollständig hergeleitet aus vorhandenen Bausteinen. Der Ausschluss des achten Falls braucht keinen neuen E2-Beweis.

### Teil B – Ausschluss des letzten Restfalls

### B.1 Die verbleibenden Bedingungen

Wir betrachten ausschließlich

```text
m = 9, r = 44, char K ≠ 2.

v = 3, g = 1, d = 0, e = 0, h_* = 0,
n = 4, s = 1,
k = 17, dim S = 16.
```

Nach der Faseridentität gilt

```text
1 ≤ p ≤ 2.
```

Definiere wie bisher

```text
ψ(h) = (π(h) + b₀h)|Ω,
H_e = ker ψ,
b_e = rk ψ.
```

Weil `d = 0`, liefert die Kopplung L1/L2:

```text
E_e ⊆ S ∩ L₀ = 0.
```

Also verschwinden beide ersten Fehler auf `H_e`.

Q17–Q18 geben dann

```text
6 dim H_e ≤ dim S + q_Y.
```

### Ausschluss von `p = 1`

Nach D2 gilt für eine Richtung mit auf Ω überall nichtnullem `c_λ`:

```text
c_λ ψ(h) = b₀u_λ(h) − w_λ(h).
```

Die rechte Seite ist das Bild einer Abbildung in den eindimensionalen Fehlerraum `D`.

Somit

```text
b_e ≤ p = 1.
```

Also `dim H_e ≥ 3`.

Zudem gilt `q_Y ≤ p = 1`, weil sämtliche Syzygienfehlerpaare in `D` liegen.

Q18 liefert dann

```text
18 ≤ 16+1 = 17.
```

Widerspruch.

### Konsequenzen für `p = 2`

Somit gelten notwendigerweise

```text
p = 2,
dim U = p−g = 1,
U = Kw,
D = U × U.
```

Insbesondere sind alle ersten Brent-Fehler auf Ω unterstützt, also

```text
q_Y = 0.
```

Aus Q18 folgt nun

```text
6 dim H_e ≤ 16,
dim H_e ≤ 2.
```

Andererseits gilt weiterhin `b_e ≤ p = 2`. Da `n = 4`, ergibt sich exakt

```text
dim H_e = 2,
b_e = 2.
```

Wir besitzen daher folgende strukturelle Situation:

```text
H = h₀P₁ ⊕ Kh',
V₀ = Kh₀,
h₀ ≠ 0,
dim h₀P₂ = 6,
dim h₀P₃ = 10,
U = Kw,
D = Kw × Kw,
rk ψ = 2.
```

Für beide Richtungen existieren lineare Funktionale `R_i,S_i` auf `H` mit

```text
u_i(h) = R_i(h)w,
w_i(h) = S_i(h)w.
```

Die gesuchte Kopplung muss also innerhalb dieses außergewöhnlich kleinen Fehlerraums stattfinden.

### B.2 Neues Lemma: Starrheit eines zweidimensionalen Fehlerbildes

Behauptung. Im Rahmen SC, FE, FB gilt charakteristikfrei:

```text
dim U = 1, D = U × U, s > 0  ⇒  rk ψ ≤ 1.
```

Dieses Lemma ist stärker als der früher benötigte Büschelsatz, der unter vergleichbaren Voraussetzungen lediglich `s ≤ 1` lieferte.

Der Beweis benötigt keine Ableitung, keine quadratische Symmetrisierung und keine zusätzlichen Annahmen über `h'`.

### Schritt 1: Trägerlokalisierung

Schreibe `U = Kw` und definiere

```text
I = supp(w) ⊆ Ω.
```

Wähle eine Richtung `λ` mit

```text
c_λ(t) ≠ 0   für alle t ∈ Ω.
```

Eine solche Richtung existiert über einem unendlichen Körper, weil auf Ω die beiden Minoren nicht gleichzeitig verschwinden.

Nach D2 gilt

```text
c_λ ψ(h) = b₀u_λ(h) − w_λ(h)
          ∈ span(w,b₀w).
```

Insbesondere ist `ψ(h)` für jedes `h ∈ H` auf `I` unterstützt.

Auch sämtliche ersten Fehler `u_i(h)` sind auf `I` unterstützt.

Für `h₀ ∈ V₀` gilt `a_i h₀ ∈ H`. Aus der Definition von `u_i` folgt auf Ω die Identität

```text
u_i(h₀) = ψ(a_i h₀) − a_i ψ(h₀) + c_i h₀.
```

Außerhalb von `I` verschwinden die ersten drei Terme. Daher gilt dort

```text
c₁h₀ = c₂h₀ = 0.
```

Weil auf Ω nicht beide Minoren null sind, folgt

```text
supp(h₀|Ω) ⊆ I.
```

Das ist die benötigte Trägerbindung zwischen `h₀` und dem einzigen Fehlerträger `w`.

### Schritt 2: Mindestens drei verschiedene `b₀`-Werte auf dem Fehlerträger

Betrachte die drei Koszul-Syzygien

```text
j¹  = (−a₁h₀, h₀, 0),
j²  = (−a₂h₀, 0, h₀),
j¹² = (0, −a₂h₀, a₁h₀).
```

Diese liegen in `J³₀` und sind linear unabhängig.

Denn `h₀,a₁h₀,a₂h₀` sind nach K35 unabhängig. Betrachtet man die zweite und dritte Komponente einer Linearkombination der drei Syzygien, müssen alle drei Koeffizienten verschwinden.

Wegen der Injektivität von Θ sind folglich auch die drei Bilder

```text
c₁h₀,
c₂h₀,
ω₁₂h₀,

mit ω₁₂ = a₁c₂ − a₂c₁
```

linear unabhängig.

Alle drei Vektoren verschwinden auf Y.

Nach FE sind `c₁,c₂,ω₁₂` auf jeder Rang-zwei-Faser konstant. Auf einer einzelnen Faser liegen die drei Einschränkungen daher in derselben höchstens eindimensionalen Gerade, die vom Faseranteil von `h₀` erzeugt wird.

Ihre globale Unabhängigkeit erzwingt somit mindestens drei Rang-zwei-Fasern, auf denen `h₀` nicht verschwindet.

Nach Schritt 1 trifft jede dieser Fasern den Träger `I`.

FB liefert deshalb:

```text
b₀|I nimmt mindestens drei verschiedene Werte an.
```

### Schritt 3: Sättigung des zweidimensionalen Fehlerraums

Angenommen, entgegen der Behauptung gilt

```text
rk ψ = 2.
```

Wir wissen bereits:

```text
c_λ ψ(H) ⊆ span(w,b₀w).
```

Die Multiplikation mit `c_λ` ist auf Ω invertierbar. Der linke Raum besitzt deshalb Dimension zwei.

Wegen der mindestens drei verschiedenen `b₀`-Werte auf `I` sind `w` und `b₀w` unabhängig. Der rechte Raum besitzt ebenfalls Dimension zwei.

Also gilt die exakte Gleichheit

```text
c_λ ψ(H) = span(w,b₀w).
```

Für jede der beiden Koordinatenrichtungen liefert D2 gleichzeitig

```text
c_i ψ(H) ⊆ span(w,b₀w).
```

Damit stabilisiert auf `I` der Multiplikator

```text
f_i = c_i/c_λ
```

den Raum

```text
span(w,b₀w).
```

Da `w` auf seinem Träger koordinatenweise nichtnull ist, können wir dort durch `w` dividieren. Wir erhalten:

```text
f_i · span(1,b₀|I) ⊆ span(1,b₀|I).
```

Hier liegt der entscheidende neue Mechanismus.

### Schritt 4: Die einzigen Multiplikatoren sind Skalare

Setze `X = b₀|I`.

Der Raum

```text
L = span(1,X)
```

wird von `f_i` stabilisiert.

Weil `1 ∈ L`, muss zunächst

```text
f_i = α_i + β_i X
```

gelten.

Weil auch `X ∈ L`, muss ferner

```text
f_i X = α_i X + β_i X² ∈ L
```

gelten.

Aber `X` nimmt mindestens drei verschiedene Werte an. Daher sind

```text
1, X, X²
```

linear unabhängig: Ein nichtnulles Polynom vom Grad höchstens zwei kann nicht an drei verschiedenen Stellen verschwinden.

Folglich muss `β_i = 0` gelten.

Damit ist gezeigt:

```text
f_i = α_i   auf I,
c_i = α_i c_λ   auf I.
```

Die beiden Minoren sind auf dem Fehlerträger also proportional.

### Schritt 5: Widerspruch zur Brent-Injektivität

Der Vektor `h₀` ist auf Ω vollständig in `I` unterstützt. Auf Y verschwinden beide Minoren.

Daher gelten global

```text
c₁h₀ = α₁ c_λh₀,
c₂h₀ = α₂ c_λh₀.
```

Somit sind `c₁h₀` und `c₂h₀` linear abhängig.

Das widerspricht ihrer bereits in Schritt 2 bewiesenen linearen Unabhängigkeit.

Also war die Annahme `rk ψ = 2` falsch.

Da aus D2 und `dim D = 2` ohnehin `rk ψ ≤ 2` folgt, erhalten wir abschließend:

```text
(K43)  dim U = 1, D = U², s > 0  ⇒  b_e ≤ 1.
```

Q. e. d.

Status: neuer vollständiger Prosabeweis. Charakteristikfrei unter SC, FE, FB und der für die verwendete lineare Unabhängigkeit verfügbaren K35-Aussage. Noch unabhängig zu prüfen.

### B.3 Anwendung von K43 auf den letzten Fall

Für unseren Restfall haben wir in B.1 bewiesen:

```text
dim U = 1,
D = U²,
s = 1,
b_e = 2.
```

K43 liefert jedoch

```text
b_e ≤ 1.
```

Widerspruch.

Alternativ kann man die quadratische Auswertung direkt nochmals verwenden. Aus K43 folgt

```text
dim H_e = n−b_e ≥ 3.
```

Wegen `d = 0` ist `E_e = 0`, und wegen `D = U²` gilt `q_Y = 0`.

Q18 liefert daher

```text
6 dim H_e ≤ dim S,

also 18 ≤ 16.
```

Widerspruch.

Damit ist der neunte und letzte Fall ausgeschlossen.

### B.4 Vollständigkeit des neuen Rangbeweises

Ich habe die numerische Enumeration mit Python erneut ausgeführt. Aus DIM1, DIM3, der Kernungleichung von Q21 und dem Ausschluss nichttrivialer invarianter Räume ergeben sich exakt die neun angegebenen Tupel.

Die vollständige Ausschlusskette lautet:

| Fallgruppe    | Ausschlussgrund                  |
| ------------- | -------------------------------- |
| Fälle 1–4     | K33/K35/K37 und Wachstum von HP₁ |
| Fälle 5–7     | Verschärftes Wachstumslemma K42  |
| Fall 8        | Faseridentität und E2            |
| Fall 9, p = 1 | Q18                              |
| Fall 9, p = 2 | Neues Starrheitslemma K43        |

Damit kann kein Verfahren der Länge 44 existieren.

Kürzere Verfahren sind bereits durch Q21 ausgeschlossen, denn

```text
606 · 9 > 125 · 43.
```

Die bekannte Hopcroft-Kerr-Obergrenze liefert `r ≤ 45`.

Somit erhalten wir den neuen Endsatz-Kandidaten:

```text
SATZ:
Für jeden Körper K mit char K ≠ 2 gilt

R_K(⟨3,2,9⟩) = 45.
```

Das ist nach meiner Rechnung ein geschlossener Prosabeweis und nicht lediglich eine weitere Eingrenzung des Restfalls. Die neuen Hilfssätze und die gemeinsame Rahmenwahl benötigen nun den unabhängigen Audit durch Claude.

### B.5 Übertragbarkeit des neuen Mechanismus

K43 ist nicht auf `m = 9` zugeschnitten.

In jedem Fall mit

```text
d = 0, g = 1, p = 2, s > 0
```

folgt jetzt

```text
b_e ≤ 1.
```

Bei `2 ≠ 0` erhalten wir aus Q18 daher allgemein

```text
(K44)  6(n−1) ≤ k−g.
```

Dasselbe gilt bei `d = 0, g = 1, p = 1, s > 0` in leicht abgeschwächter Form:

```text
6(n−1) ≤ k−g+1.
```

Es lohnt sich deshalb, diese neue Schranke später auch in die Fallklassifikationen für `m = 12` und `m = 13` aufzunehmen.

Sie ist eine echte neue Konsequenz aus der Starrheit des Brent-Fehlerraums und nicht bloß eine Folge der speziellen Dimensionszahlen für `m = 9`.

### Teil C – Allgemeine Korrektur von E2 und das reine v-Profil

Da Teil B nach meiner Rechnung abgeschlossen ist, habe ich auch Teil C untersucht.

### C.1 Eine allgemeine korrigierte E2-Ungleichung

Hier können wir die bereits vorhandenen quadratischen Bausteine unmittelbar verwenden.

Q17–Q18 liefern im generischen Rahmen bei `2 ≠ 0`:

```text
dim K₂(H_e) ≤ q_Y + 3 dim E_e.
```

Da sämtliche quadratischen Produkte aus `H_e` in `S` liegen, folgt

```text
6(n−b_e) ≤ dim S + q_Y + 3 dim E_e.
```

Somit gilt allgemein

```text
(C-E2a)
6n ≤ dim S + 6b_e + q_Y + 3 dim E_e.
```

Das ist die präziseste unmittelbar verfügbare Fassung. Sie benötigt weder `p = 0` noch `d = 0`.

Mit

```text
dim E_e ≤ 2r_e,
b_e+r_e ≤ 2g+4d−ν,
q_Y ≤ 4ν+h_*
```

folgt

```text
6b_e + 3 dim E_e
    ≤ 6(b_e+r_e)
    ≤ 12g+24d−6ν.
```

Damit ergibt sich

```text
(C-E2b)
6n ≤ dim S + 12g+24d+h_*−2ν.
```

Wegen `dim S = k−g` lautet die äquivalente Version

```text
6n ≤ k+11g+24d+h_*−2ν.
```

Diese Abschätzung ist vollständig aus den bereits entwickelten Bausteinen hergeleitet.

### Eine zusätzliche Fassung mit p

Aus D2 und L5 folgt ebenfalls

```text
b_e+r_e ≤ p.
```

Damit können wir die Korrektur alternativ durch

```text
(C-E2c)
6n ≤ dim S + 6p + q_Y
```

abschätzen.

Insgesamt steht somit der gemeinsame Korrekturterm

```text
6n ≤ dim S
     + 6 min(p, 2g+4d−ν)
     + q_Y
```

zur Verfügung.

Insbesondere erhalten wir bei `p = 0` den ursprünglichen E2-Satz zurück.

Status: 