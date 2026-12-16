Außerhalb der Stufen, ungeprüft, kein Status.

# ⟨3,3,m⟩ bei m = 5 und 6

**Lesestand.** Erster Commit auf der Hauptlinie von `main` mit dem
[Auftrag](auftrag-codex-astra-333-m5-m6.md) ist
`45c770ceaf3b09992ffec1cb16a26bc3b41286ff` (Merge #1411).
Gegenüber dem ersten Elterncommit `20248a6` kommt die Datei hinzu.
Der Auftragscommit auf dem eingemischten Zweig ist
`4b19316263e3b2b71230810ae4831f0bda8c60d2`.

**Hergeleitet, Beweisentwurf.** Für jeden Körper K folgt aus den unten
genannten Vorarbeiten
\[
 R_K(\langle3,3,5\rangle)\ge32,\qquad
 R_K(\langle3,3,6\rangle)\ge38.
\]
Bei g = 2 lässt die Gleichheit im höheren Abschluss nur eine Dimension
in der letzten Schicht zu. Bei g = 3 beschränkt eine gemeinsame
Polynomdarstellung der projizierten Zeilen die Dimension des Quotienten
auf höchstens m + 2. Beide Argumente stehen unten vollständig.
Eine unabhängige Gegenlesung und eine Formalisierung sind offen.

## 1. Nachrechnung der Profile

**Übernommen.** Schreibweise und Eingänge aus
[Fable](fable-333-plus-eins.md) §§1, 3–5. Nach Streichen von Nullprodukten
sei die Länge r = 6m + e mit e ≤ 1. Am generischen Punkt über
F = K(z₁,z₂) gelten für die Räume J, P, Cₖ, R, S, L aus Fable
\[
 \dim J=2m,\quad l=\dim P/J\le m+e,\quad
 s=\dim C_0=2m-h,\quad 0\le g=2h-l\le4e,
\]
\[
 m-2e+h\le d=\dim L\le\sigma_R=\dim S\le m+\lfloor l/2\rfloor,
 \qquad t=\dim R-2\sigma_R=2m+l-2\sigma_R.
\]
Für g ≤ 2 sinkt die Dimension ab C₀ je Schritt um höchstens g
(L12 und MAC2). Nach (AS) verlangt Cₖ ≠ 0 die Ungleichung
\(\binom{k+3}{2}\le 2m\).
Für e = 1 und g ≥ 3 erzwingt (Bil) zusammen mit (N), (Z2)
\(\mathcal A L=L\) und \(d=\sigma_R=m-2+h\).
Lemma A liefert dann einen über K definierten Raum S₀ mit
\(S_0\otimes_K F=S\). Nach Lemma B gilt
\(3m-d\le8t+\lfloor m/3\rfloor\).
Für die Nachrechnung übernehme ich ferner (Z) aus dem
[Gesamtbericht](chatgpt-dimension-drei-gesamtbericht.md), Teil I §2.1.
Bei t ≤ 1 gilt σ_R ≥ m + 2.

**Hergeleitet.** Es gilt e ≥ 0. Bei beiden m ist C₃ = 0 wegen
15 > 2m. Für g ≤ 2 folgt also s ≤ 3g, während
\(s\ge(3m-e-g)/2\). Das streicht g = 0 (damit e = 0) und g = 1.
Bei g = 2 bleibt nur m = 5 mit s = 6, also h = 4 und l = 6.
Alle drei Abfälle müssen zwei sein. Die Grenzen für σ_R geben 7 und 8.

Für g ≥ 3 ist t = 4 − g und
\[
 2m+2-8(4-g)-\lfloor m/3\rfloor\le h\le
 \lfloor(m+1+g)/2\rfloor.
\]
Bei g = 4 liegen die Untergrenzen 11 und 12 über den Obergrenzen 5
und 5. Bei g = 3 erhält man für m = 5 das Intervall [3,4], für m = 6
das Intervall [4,5]. (Z) verlangt jeweils h ≥ 4. Damit ergibt sich
vor den neuen Schritten folgende Liste.

| m | g | h | l | s | σ_R | t | 3m − σ_R |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 5 | 2 | 4 | 6 | 6 | 7 | 2 | 8 |
| 5 | 2 | 4 | 6 | 6 | 8 | 0 | 7 |
| 5 | 3 | 4 | 5 | 6 | 7 | 1 | 8 |
| 6 | 3 | 4 | 5 | 8 | 8 | 1 | 10 |
| 6 | 3 | 5 | 7 | 7 | 9 | 1 | 9 |

Die Rechnung lässt sich mit
`python3 -I erkundung/codex-astra-333-m5-m6/profiles.py` wiederholen.
Das Skript zählt ganzzahlige Parameter und wendet die Schranken aus
§§2–3 an. Es testet keine Zerlegungen. Der Ausschluss in §3 würde
auch die durch (Z) gestrichene Zeile mit h = 3 erfassen.

## 2. Gleichheit im höheren Abschluss

**Übernommen.** In Fables Normierung sind q₁, q₂ Diagonaloperatoren.
Cₖ besteht aus den v in J, für die alle Monome bis Grad k + 1 in
q₁, q₂ auf v in J landen. Für 0 ≠ v ∈ Cₖ ist nach der vollen Aussage
(AS) aus §4.3 die Abbildung
\[
 f\longmapsto f(q_1,q_2)v
\]
auf Polynomen in zwei Variablen bis Grad **k + 2** injektiv.
Das folgt durch Homogenisieren auf diesen Grad und Multiplikation
mit der entsprechenden Potenz der überall invertierbaren Normierung u.

**Hergeleitet.** Ist \(\dim J=\binom{k+3}{2}\), so gilt
\(\dim C_k\le1\). Wähle, falls möglich, 0 ≠ v ∈ Cₖ.
Bis Grad k + 1 ist die Abbildung dann ein Isomorphismus auf J.
Schreibe ein beliebiges 0 ≠ w ∈ Cₖ als f(q₁,q₂)v mit Grad a ≤ k + 1.
Wäre a ≥ 1, so wäre b = k + 2 − a zwischen 1 und k + 1. Also
\(q_1^b w\in J\), mithin \(q_1^b w=f'(q_1,q_2)v\) für ein Polynom
vom Grad höchstens k + 1. Das Polynom \(X_1^b f-f'\) hat genau Grad
k + 2 und widerspricht der Injektivität. Folglich ist f konstant.

Bei m = 5, g = 2 hat die Kette ab C₀ die Dimensionen (6,4,2,0).
Für k = 2 ist aber \(\dim J=10=\binom52\). Damit widerspricht
dim C₂ = 2 der eben hergeleiteten Schranke, unabhängig von σ_R.

## 3. Projizierte Zeilen bei t = 1

**Hergeleitet.** Im Rahmen von Fables Lemma B mit
\(t_0=2m+l-2\dim S_0=1\) gilt
\[
 \dim Q\le\max\{3+\lfloor m/3\rfloor,m+2\}=m+2
 \quad(m\ge1),\qquad Q=(X_K\otimes Y_K)^*/S_0.
\]
Hier sind \(V=X_K=K^3\), \(Y_K=K^m\). Schreibe π für die
Quotientenabbildung und i für den Produktindex. Setze
\[
 D_i(p,v)=\pi(L_i(p)\otimes B_i(v)),\qquad p\in V^*,\quad v\in V.
\]
Wir fassen Dᵢ auch als lineare Abbildung auf \(V^*\otimes V\) auf.
Die projizierte Brent-Gleichung (übernommen aus Fable §1) lautet
für jedes \(\phi\in(X_K\otimes Y_K)^*\)
\[
 \sum_i\phi(C_i)D_i(p,v)=p(v)\pi(\phi). \tag{1}
\]
Hier bezeichnen Cᵢ in (1) die Ausgabematrizen der Zerlegung.

### 3.1 Gemeinsamer Polynomvektor

Sei p = (p₁,p₂,p₃) jetzt ein Tripel von Unbestimmten. Bilde den
Vektor mit drei Q-Komponenten
\[
 G_i(p)=\big(p_aD_i(p,e_b)-p_bD_i(p,e_a)\big)_{a<b}.
\]
Er ist homogen quadratisch. Die Vektoren \(p_a e_b-p_b e_a\)
erzeugen am generischen Punkt ker p. Die Auswertung auf ihnen
bettet \(Q\otimes(\ker p)^*\) nach Skalarerweiterung injektiv in
drei Kopien von Q ein. Daher haben die Gᵢ über K(p₁,p₂,p₃) zusammen
Rang eins, denn die projizierten Zeilen haben nach Lemma B, Schritt 1,
generisch Rang t₀. Der Übergang von der Karte (1,z₁,z₂) entsteht
durch \(z_j=p_{j+1}/p_1\) und Skalierung.

Nummeriere die Produkte so, dass Gᵣ ≠ 0 ist, und teile in festen Koordinaten den größten
gemeinsamen Teiler der Einträge heraus. Es bleibt ein homogener
Vektor G vom Grad δ ≤ 2. Dann gilt \(G_i=f_i G\) mit Polynomen fᵢ.
Tatsächlich ist der Faktor zunächst rational, sein gekürzter Nenner
müsste im faktoriellen Polynomring jeden Eintrag von G teilen.
Jeder nichtverschwindende Faktor ist homogen vom Grad 2 − δ.

Setze \(Q_0=\sum_i D_i(\ker\operatorname{tr})\) mit
\(\operatorname{tr}(p\otimes v)=p(v)\).
Q₀ ist genau der Spann aller Q-wertigen Koeffizienten der Gᵢ.
Für festes a < b liefern die Koeffizienten von pₐ², pᵦ² und pₐpᵦ
die Bilder von
\[
 e_a^*\otimes e_b,\quad -e_b^*\otimes e_a,\quad
 e_b^*\otimes e_b-e_a^*\otimes e_a.
\]
Diese Tensoren erzeugen den Spurkern. Auch die übrigen Koeffizienten
kommen von spurfreien Tensoren. Insbesondere funktioniert die
Identifikation in Charakteristik zwei und drei.

### 3.2 Grad höchstens eins

Schreibe G mit Komponenten G₁₂, G₁₃, G₂₃. Aus der Definition folgt
\[
 p_1G_{23}-p_2G_{13}+p_3G_{12}=0.
\]
Grad null ist damit unmöglich. Bei Grad eins hat der Vektor
\((G_{23},-G_{13},G_{12})\) die Form Ap mit einer 3×3-Matrix
aus Q-Einträgen. Der Koeffizientenvergleich ergibt Aₐₐ = 0 und
Aₐᵦ = −Aᵦₐ. Also erzeugen höchstens drei Elemente von Q alle
Koeffizienten von G und damit auch von sämtlichen fᵢG.
Folglich ist dim Q₀ ≤ 3.

**Übernommen** aus Lemma B, Schritte 3–4, ist
\(\dim Q/Q_0\le\lfloor m/3\rfloor\).
Dort faktorisiert jedes Dᵢ modulo Q₀ über die Spur, und zu unabhängigen
Spurbildern gehören dreidimensionale Bildräume von Bᵢ in direkter
Summe. Das gibt die erste Schranke im Maximum.

### 3.3 Grad zwei

Jetzt sind die Faktoren konstant. Normiere auf \(G_i=c_iG_r\)
mit cᵣ = 1. Nach dem Koeffizientenvergleich in §3.1 verschwindet
\(D_i-c_iD_r\) auf dem Spurkern. Es gibt also zᵢ ∈ Q mit
\[
 D_i(p,v)=c_iD_r(p,v)+p(v)z_i. \tag{2}
\]
**Die zᵢ erzeugen ganz Q.** Denn (1) auf einem spurfreien Tensor
mit nichtverschwindendem Dᵣ-Bild liefert
\(\sum_i\phi(C_i)c_i=0\) für jedes φ. Ein solcher Tensor existiert
wegen Gᵣ ≠ 0. Nun liefert (1) auf einem Tensor der Spur eins
\(\pi(\phi)=\sum_i\phi(C_i)z_i\).

Identifiziere \(Q^*=S_0^\perp\) mit einem Raum von 3×m-Matrizen H.
Sei E sein Unterraum mit erster Zeile null. Es gilt
\(\dim E\ge\dim Q-m\). Für H ∈ E definiere Mᵢ(H) durch
\[
 p M_i(H)v=\langle H,D_i(p,v)\rangle
 = L_i(p)^{\mathsf T}H B_i(v),
\]
wobei die Koordinaten der beiden Formen rechts als Spalten stehen.
Jede dieser 3×3-Matrizen hat Rang höchstens zwei, da sie über H
faktorisiert. Nach (2) gilt
\[
 M_i(H)=c_i M_r(H)+z_i(H)I_3. \tag{3}
\]

Nimm H als generische Linearkombination einer K-Basis von E mit
unabhängigen Unbestimmten über K. Auch über diesem Funktionenkörper
ist die erste Zeile von H null. Für cᵢ = 0 folgt aus (3) sofort
zᵢ(H) = 0. Für cᵢ ≠ 0 ist \(-z_i(H)/c_i\) eine Nullstelle von
\(\det(TI_3-M_r(H))\). Dieses normierte kubische Polynom hat bereits
die Nullstelle null. Damit treten höchstens zwei unterschiedliche
Werte ungleich null auf. Da die Auswertung am generischen H
auf E* injektiv ist, gibt es unter den Formen
\(-z_i|_E/c_i\) ebenfalls höchstens zwei unterschiedliche
Formen ungleich null. Die Einschränkungen aller zᵢ spannen aber E*,
weil die zᵢ ganz Q erzeugen. Das ergibt
\[
 \dim Q-m\le\dim E\le2.
\]
Die Verwendung eines einzigen generischen H ist wesentlich für
diesen Vergleich der Linearformen. Weder die Anzahl der Elemente
von K noch die Separabilität des Polynoms geht ein.

## 4. Schluss und Reichweite

**Hergeleitet.** Bei g = 3 gibt Lemma A genau das in §3 benötigte
konstante S₀ mit t₀ = t = 1. Für m = 5 müsste dim Q = 8 ≤ 7 gelten,
für m = 6 müsste 10 oder 9 höchstens 8 sein. Zusammen mit §2 entfallen
damit alle Zeilen aus §1. Dies ergibt die beiden eingangs genannten
Rangschranken unter den übernommenen Eingängen.

§2 braucht nur die Kette und (AS) an einem Schnitt. §3 benutzt die
polynomiale Abhängigkeit vom Punkt und (1) auch bei Spur eins.
**Offen** bleibt hier die Existenz rein lokaler Modelle für g = 3
im Sinne von Fable §7.2. Für den Ausschluss einer Zerlegung genügt
die globale Rechnung.

**Arbeitsumfang.** Keine Fremdmodelle, Subagenten oder Übernahmen
fremden Codes. Die Rechnung mit dem eigenen Skript dauerte unter
einer Sekunde. Keine Literatur- oder Prioritätsprüfung.
