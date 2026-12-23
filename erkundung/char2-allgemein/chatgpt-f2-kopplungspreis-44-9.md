Außerhalb der Stufen, ungeprüft, kein Status.

# Binärer Kopplungspreis: Steigung 44/9 und der Frobenius-Relationsraum

OpenAI ChatGPT (Dot; genaue Modellversion nicht verlässlich verfügbar), 23.12.2026.
Repo Justus42/matmul-rank-n2m, main, nur gelesen. Keine Repo-Änderung, kein neuer Lean-Lauf.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **m ≥ 9k + 2g + d + 3e + ν + (g+d−q)**, k=5m−r | hergeleitet aus übernommenen allgemeinen Rahmenlemmata | F₂, alle Breiten und alle bewegten Rahmen der beschriebenen Art |
| **9R ≥ 44m+1** für m≥1; insbesondere Steigung ≥44/9 | hergeleitet | F₂, kein exakter Rang kleinerer Breite als Eingang |
| Der Frobenius-Relationsraum F besitzt **keine lineare Syzygie**, ohne Begrenzung auf zwei Relationen. | hergeleitet | F₂, s=0, Normalen- und Frobenius-Injektivität |
| g=0, ρ_H>0 ⇒ ρ_H ≤ dΩ+q−1 ≤ 2d−1. | hergeleitet | F₂, beliebiges d, nicht nur E₁₁/C₁₂/14.7 |
| r≥5m−max(⌊2m/19⌋,⌊(m−2)/9⌋) für m≥1; 9R≥44m+2 für m≥20 | hergeleitet; Arithmetik nachgerechnet | F₂, zusätzlich der bekannte Null-Defekt-Satz |
| Bei k≥5 und m=9k+2 ist der einzige numerische Rand g=e=0,d=1,ρ_H=1,k_H=m,h*=k−1. | hergeleitet / nachgerechnet | Falls eine Zerlegung mit dieser Ersparnis existiert; kein Existenzbeleg |
| Steigung 79/16 und ein asymptotischer Körperabstand bleiben vermutet. | offen | Kein Anspruch auf Ausschluss aller Randprofile |

## 0. Warum diese Frage wesentlich ist

Der heutige Auftrag ist, den für m=13 entdeckten Unterschied zwischen F₂ und größeren Körpern in eine allgemeine quantitative Aussage zu verwandeln. Die bisherige Gleichung der Ersparnis aus Fables `erkundung/moonshots/claude/fable-ersparnis-und-steigung.md` §3 lautet

    n = 3k + g + d + e,    k=5m-r.

Fable hat dort die Folgerung 44/9 bereits **unter** der Zusatzannahme ρ_H=0 beschrieben (Gl. (3′), §8). Die Einschränkung kann entfallen: Jede lineare H-Relation verbraucht eine unabhängige Dimension in einem durch die Fehlerbilanz begrenzten Raum. Der heute neue Schluss ist diese Verbindung von Fables (3′) mit seinem Lemma D und den allgemeinen, nicht breitenbeschränkten Ω-Budgets. Es ist kein neuer unabhängiger Grundbeweis der übernommenen Lemmata und keine Neuheitsbehauptung gegenüber externer Literatur.

## 1. Eingänge, genau abgegrenzt

**Übernommen:**
- `lean/YangBounds/SlopeDimensions.lean`: slope_dimension_identities, koszul_defects_nonneg, syzygy_dimension; die Defekte g,d,e,h* sind nichtnegativ.
- `erkundung/a10-a12/opus-binaerer-schritt-m10-12.md` §§1.1–2.2, Lemma F. Die binären ursprünglichen Linksfaktoren bleiben bei der generischen Rahmung fest. Direktheit von J, a₁²J,a₂²J, und s=0. Der Beweis gilt für jede Breite, wie dort ausdrücklich geprüft.
- `lean/YangBounds/SlopePairSpace.lean`: USp, uS, qOm, **uS_add_nu_le**, **qOm_le**. Für jeden bewegten skalierten Rahmen und Richtung λ gilt u_S+ν≤d+q, q≤g+d, ν≥0.
- `erkundung/a10-a12/fable-beweisarchitektur.md` §8, Lemma D. Dort steht für den Frobenius-Dreh tatsächlich u=dim(S∩F^Ω)≥3n−k_H. Im allgemeinen Rahmen muss diese Größe **u_S** heißen, nicht u=dim(K′∩F^Ω), da S und K′ bei g>0 verschieden sein können. Der Beweis liefert die stärkere richtige Größe u_S. Er wird unten vollständig wiederholt.
- `erkundung/char2-allgemein/chatgpt-restprofile-9-11.md` §0 (1): Θ injektiv auf J³₀, Z=Θ(J³₀)⊆F^Ω, Z∩K′=0, Normalenrang 3n−s; §3 (14), (15), die Ω-/Y-Identitäten (deren Dimensionsherleitung ist allgemein).
- `erkundung/char2-allgemein/chatgpt-m18-f2-fortsetzung.md` §§1–2: d=0 impliziert 6n=dim HP₂≤dim S. Dieser Null-Defekt-Eingang ist für die Steigung 44/9 selbst **nicht** nötig.
- `erkundung/char2-allgemein/chatgpt-14-7-ziel-b.md` §§1.1–1.3: Fano-Kubiken, die dort nur für ρ_H≤2 bewiesene Syzygienfreiheit und die zwei rohen Fehlertripel. Hier keine Übernahme der Beschränkung auf 14.7 oder eines exakten Ranges kleinerer Breite.

**Notation.** Wir nehmen ein binäres Minimalverfahren mit r Produkten und arbeiten in einer generischen Erweiterung F wie in Lemma F. V=F^r, Γ die Ausgabedecodierung, K′=ker Γ mit dim K′=r−3m. J ist die m-dimensionale normierte rechte Eingabefaser; im üblichen Rahmen a=(1,a₁,a₂), S=J+a₁J+a₂J⊆K′. H={h∈J:a₁h,a₂h∈J}; n=dim H. W={h∈H:a₁h,a₂h∈H}, s=dim W. HP_j ist der durch Produkte von H mit homogenen Formen des Grades j erzeugte Stellenraum (a₀=1). k_H=dim HP₁. Für Ω (linker Rang zwei), Y (linker Rang eins), U=K′∩F^Ω, U_S=S∩F^Ω schreiben wir u=dim U, u_S=dim U_S. C=K′P₁, q=dim Bild(F^Ω→V/C), dΩ=dim(C∩F^Ω)−u−ρ_J, ρ_J=3m−dim S. Hier und nur hier ist q ein Dimensionsdefekt, nicht eine Körpergröße.

**Hergeleitet aus DIM1/DIM2 und s=0.** Mit x=5r−24m=m−5k, v=n gilt

    x = n+g+2d+2e+h*
    0 = 3m−8x+10g+15d+15e+5h*.

Elimination liefert

    m−8k = 2g+3d+3e+h*,
    n = 3k+g+d+e,
    dim S=2m−k−g.                                      (1)

## 2. Der Relationspreis und die allgemeine Steigung

**Hergeleitet (Wiederholung des Frobenius-Drehs mit richtiger Unterscheidung u/u_S).** Bezeichne durch a=(a_i) jetzt die drei normierten linken Werte in der **ursprünglichen binären äußeren Basis**; die frühere normierte Basis mit a₀=1 ist eine invertible F-lineare Änderung. Es gibt also eine konstante Linearkombination der neuen a_i, die 1 ergibt. H und HP₁ ändern sich nicht.

Sei ℛ = { (h₀,h₁,h₂) ∈ H³ : Σ a_i h_i=0 }, ρ_H=dim ℛ=3n−k_H.
Für R∈ℛ setze Q(R)=Σ a_i² h_i.

1. a_i h_i∈J, daher Q(R)∈JP₁=S.
2. Auf Y hat a die Form λP mit P∈F₂³\{0}. Dort gilt Σ a_i² h_i=λ Σ a_i h_i=0.
3. Der Pfeil (h_i)↦Σ a_i² h_i ist auf J³ nach Lemma F injektiv. Eine Änderung der Außenbasis ändert die Koeffizientenmatrix durch ihr komponentenweises Quadrat, deren Determinante weiterhin nicht null ist. Dies verlangt weder eine binäre H-Basis noch einen perfekten Erweiterungskörper.

Somit gilt, auch wenn g>0:

    ρ_H = dim Q(ℛ) ≤ u_S.                               (2)

Da HP₁⊆J, ist k_H≤m, also 3n−m≤ρ_H. Kombiniere mit u_S+ν≤d+q und q≤g+d:

    m ≥ 3n−ρ_H
      ≥ 3n−d−q+ν
      = 9k+3g+2d+3e−q+ν
      = 9k+2g+d+3e+ν+(g+d−q).                         (K)

Alle additiven Defektterme auf der letzten Zeile sind nichtnegativ. Also m≥9k, d.h.

    9r ≥ 44m.

Dies gilt für alle m, nicht nur in den kritischen Längen 5m−1. Es braucht weder die Annahme eines festen Transportraums noch θ=0, noch den Ausschluss E₁₁, C₁₂ oder A₁₃. Die alte Schranke 327/67 benutzt zusätzliche quadratische Fehlerlemmata; diese werden für (K) nicht gebraucht. Der Abstand zur alten Steigung ist 5/603≈0,008292.

**Anschaulich.** Drei Transporter pro gespartem Produkt sind nach (1) nötig. Jeder Transporter hat drei rechte Koordinaten; ohne Relationen wären das neun Spaltendimensionen pro Ersparnis. Lineare Abhängigkeiten können diese neun zwar scheinbar verbilligen, verbrauchen jedoch gemäß (2) den kleinen Raum der Rang-zwei-Fehler, und seine Breite wird im Rahmen als Defekt wieder gebucht. Dies ist ein konkreter, globaler Preis der Kopplung und der für kleine Körper entscheidende Frobenius-Schritt.

## 3. Allgemeines verstärktes Lemma: Frobenius-Relationen sind linear syzygienfrei

**Hergeleitet.** Setze F_ℛ=Q(ℛ)⊆U_S. Behauptung: Die Multiplikation F_ℛ⊗P₁ → HP₃ ist injektiv. In 14.7 §1.2 war dies nur für ρ_H≤2 gezeigt; nun folgt es für jede Dimension.

Für eine Basis R_l=Σ_j X_j h_{lj} von ℛ und D_l=Σ_i d_{li}X_i sei Σ_l D_l(a) Q(R_l)(a)=0. Q bedeutet in der formalen Rechnung X_j↦X_j², ohne Quadrieren der H-Koeffizienten; dasselbe gilt für D_l^[2].

Dann ist das formale Kubikpolynom mit H-Koeffizienten

    P = Σ_l [D_l Q(R_l)+D_l^[2] R_l]

an allen sieben binären Punkten null, weil die Werte von X_i und X_i² dort gleich sind. Es evaluiert auch am Stellenrahmen zu null, denn R_l(a)=0 und die erste Summe ist die angenommene Relation. Der Kern der formalen Kubikauswertung an F₂³\{0} ist genau der Spann der drei Kubiken X_i²X_j+X_iX_j², i<j. Zur Kontrolle: Die zehn homogenen Monome haben dort sieben unabhängige Auswertungen; die sieben nichtleeren quadratfreien Monome sind nach Teilmengen-Inzidenz unabhängig. Die drei angegebenen Differenzen sind unabhängig und liegen im Kern.

Auf den tatsächlichen Stellen sind diese drei Kubiken (bis auf Reihenfolge) die Koordinaten von a×a^[2]. Schreibe a=(v₀ A_{·0}+v₁ A_{·1})/λ mit ursprünglich binären A-Spalten und nichtverschwindendem Normierer λ. Dann

    a×a^[2] = v₀v₁(v₀+v₁) λ⁻³ (A_{·0}×A_{·1}).

Der generische Rahmen stellt sicher, dass der gemeinsame skalare Faktor auf jeder Ω-Stelle nicht null ist. Verglichen mit a×b ist das ein invertierbarer stellenweiser Faktor (auf Y sind beide Keile null). Die Abbildung H³→F^Ω, (h_i)↦Σ (a×b)_i h_i, ist nach Θ∘Δ injektiv, da s=0. Also ist die Auswertung der drei Fano-Kubiken mit H-Koeffizienten ebenfalls injektiv. Daraus folgt P=0 **formal**.

Definiere die 3×3-Matrix M mit H-wertigen Einträgen

    M_ij = Σ_l d_li h_lj.

Koeffizientenvergleich im formalen P gibt M_ij=M_ji. Jede Zeile ist eine Linearkombination der R_l, also Ma=0. Wegen Symmetrie und Charakteristik zwei gilt

    0=aᵀMa=Σ_i a_i² M_ii.

Lemma F zwingt alle M_ii=0. M ist also alternierend. Schreibe z=(M_12,M_02,M_01). Aus Ma=0 folgt a×z=0. Da auf jeder Stelle eine feste Linearkombination der a_i gleich 1 ist, gilt z=f a für einen Stellenvektor f, der dieselbe Linearkombination der z_i ist. Somit f∈H und alle a_i f∈H. In der normierten Basis bedeutet das f∈W=0. Folglich M=0.

Wegen der Unabhängigkeit der R_l ist dann für jede Zeile i die Koeffizientenliste (d_li)_l null. Alle D_l=0. Dies beendet den Beweis für beliebig viele Relationen.

    dim(F_ℛ P₁) = 3 ρ_H.                              (NS)

Bemerkung: Auch der Kern der formalen Multiplikation ℛ⊗P₁→H⊗P₂ ist null. Dieselbe alternierende Matrixrechnung liefert dies. Es wird hier **nicht** behauptet, dass jede quadratische H-Relation aus linearen erzeugt wird.

## 4. Der gesättigte Ω-Raum ist unmöglich

**Hergeleitet.** Sei g=0 und ρ_H>0. Dann S=K′, daher U=U_S. Behauptung:

    ρ_H < dΩ+q ≤ 2d.                                  (K+)

Die allgemeine Ω-Identität lautet

    |Ω|=ρ_J+u+dΩ+q,  0≤dΩ≤d,
    dim M_{Y,0}=g+dΩ+q−u,

wobei M_{Y,0}={f∈K′_Y : b₀f∈K′_Y}. Sie wurde in restprofile-9-11 §3 aus den Raumidentitäten gewonnen, ohne d=1 im Dimensionsschluss zu benötigen. Zur Sicherheit: C enthält K′⊕Z und dim C−dim(K′⊕Z)=d; der auf Ω getragene Teil enthält U⊕Z, daher 0≤dΩ≤d. q=|Ω|−dim(C∩F^Ω). Außerdem V=K′⊕Θ(J³) und auf Y gilt Θ(j)=b₀Σ a_i j_i, also F^Y=K′_Y+b₀K′_Y. Daher dim M_{Y,0}=2(dim K′−u)−|Y|=g+dΩ+q−u.

Es gilt folglich ρ_H≤u≤dΩ+q. Im Gleichheitsfall ρ_H=dΩ+q haben wir u=ρ_H und M_{Y,0}=0. Also U=F_ℛ.

Für h∈H sei p(h)=(π(a_i h))_i im mit derselben Skalierung normierten Rahmen, b der zweite linke Wertevektor. Die beiden Fehlertripel seien

    E(h)=a×p(h)+(a×b)h,   E′(h)=b×p(h).

Als Brent-Fehler liegen alle Komponenten in K′. Dies folgt auch direkt im skalierten Verfahren: Sei h=Q(y), a_j h=Q(y_j) und p_j=π(Q(y_j)). Q und π sind die zwei dualen inneren Eingabefasern (Q ist die von der ersten linken Farbe annullierte, π die von der zweiten annullierte). Die Brent-Ausgabe Γ(a_i p_j) ist e_i y_jᵀ, ebenso Γ(b_i a_j h)=e_i y_jᵀ; dagegen Γ(b_i p_j)=0. Hier sind e_i die drei Basisrichtungen in denselben Außenkoordinaten, in denen a,b geschrieben sind. In der normierten Basis ist dies genau die Definition von Q und π; die gemeinsame äußere Änderung wirkt auf beide Seiten linear. Deshalb heben sich die vier Summanden jeder E-Komponente paarweise auf, und die E′-Komponenten decodieren null. Das ist die in 14.7 §0 benutzte rohe Form der beiden Fehlerkanäle.

Auf Y gilt E′=b₀E. Da M_{Y,0}=0, verschwinden beide dort. Somit E,E′∈U³=F_ℛ³. Es gilt a·E=0 und a·E′=b·E, durch die Kreuzproduktidentitäten. Satz (NS) erzwingt erst E=0, dann E′=0. Auf Ω sind a,b unabhängig; also p(h)=bh komponentenweise auf Ω.

Wende nun π auf Σ a_i h_i=0 für R∈ℛ\{0} an. Auf Ω folgt Σ b_i h_i=0, auf Y ebenfalls wegen b=b₀a. Das heißt Θ(R)=0, obwohl R∈J³₀ nicht null ist. Die übernommene Θ-Injektivität ergibt den Widerspruch.

Damit (K+). Die Beweisführung braucht keinen kleinen exakten Rang und kein festes H, sondern nur g=0 und den genannten allgemeinen Rahmen.

## 5. Folgerungen für die Rangfunktion

**Hergeleitet.** Für g=0,d>0 und ρ_H>0 ergibt (K+) aus 3n−m≤ρ_H

    m ≥ 9k+d+3e+1.

Für ρ_H=0 gilt sogar m≥3n=9k+3d+3e. Für g>0,d>0 liefert (K) m≥9k+2g+d+3e≥9k+3. Somit für jedes d>0

    m ≥ 9k+2.

Für d=0 liefert der übernommene Null-Defekt-Satz 6n≤dim S, zusammen mit (1)

    2m≥19k+7g+6e ≥19k.

Daraus folgt, für m≥1, auch wenn k≤0 (dann trivial),

    R_F2(m) ≥ 5m−max(⌊2m/19⌋,⌊(m−2)/9⌋).             (B)

Insbesondere 9R≥44m+1 für m≥1. Für m≥20 gilt 9R≥44m+2: Im Fall d>0 direkt; bei d=0 und k≥3 gilt m≥ceil(19k/2)≥9k+2, bei k≤2 folgt es aus m≥20. Der Fall m=0 hat R=0, kein additiver Zuschlag dort.

**Wichtig:** Für die Steigung 44/9 genügt §2. Weder §3/4 noch das Null-Defekt-Argument sind nötig; §3/4 verbessern die endliche Abschätzung. Daher getrennt gegenlesen und möglichst zuerst §2 formalisieren.

**Nachgerechnet.** Beispiele (alte Spalte = Maximum aus B-040, 327/67 und bisherigem Null-Defekt-Filter, ohne profilbezogene Einzelausschlüsse):

| m | alt | neu | bekannte binäre Obergrenze |
|---:|---:|---:|---:|
|27|132|133|134|
|28|137|138|139|
|35|171|172|173|
|36|176|177|178|
|37|181|182|183|
|44|215|216|218|
|45|220|221|223|
|46|225|226|228|
|64|313|314|316|
|99|484|485|489|

Die obere Spalte nutzt 5m−⌊m/16⌋, B-043; nicht notwendigerweise beste bekannte Obergrenze bei jedem m. Keine neue Exaktheit der kleinen Breiten wird allein durch die globale Schranke beansprucht.

## 6. Ein neuer enger Rand und der nächste Hebel

**Hergeleitet.** Für k≥5 bei m=9k+2 fällt d=0 wegen 2m<19k. Bei d>0 und g>0 wäre m≥9k+3. Also g=0; d darf nach §5 nur 1 sein und e muss 0 sein. Ferner ρ_H≥3n−m=1 und (K+) verlangt ρ_H≤1. Es bleibt

    g=e=0, d=1, n=3k+1, ρ_H=1, k_H=m, h*=k−1,
    dΩ=q=1, u∈{1,2}.

Der letzte Schluss folgt wegen 1=ρ_H<dΩ+q≤2 und ρ_H≤u≤dΩ+q. Das sind exakt die zwei Ω-Zahlenlagen, die in 14.7 aus der lokalen Frobenius-Rechnung überlebt haben; hier im beliebig großen Rand einer asymptotischen Schranke. Damit lässt sich sinnvoll eine einzige strukturelle Frage bearbeiten, ohne für jede Breite neue Karten zu bauen. Aber: h* wächst jetzt mit k, und die 14.7-Rechnung mit h*=0 ist nicht ohne weiteres übertragbar.

**Vermutet (nächster Angriff).** Die zusätzliche Relation im kubischen H-Raum bzw. die gemeinsamen Normalenkanäle sollten einen Preis proportional zu k, nicht bloß eine weitere konstante Dimension erzwingen. An §3/4 anschließend sollte man speziell die einrelationalen Ränder mit wachsendem h* untersuchen. Alternativ braucht man eine neue Untergrenze für d+g+e in den fast optimalen binären Profilen. Dass dies gelingt, ist nicht gezeigt. Der Ausdruck (K) gibt exakt die zu bepreisenden Defekte an.

**Asymptotik.** Auf diesen Eingängen gilt nun 44/9≤L_F2≤79/16. Die größere-Körper-Obergrenze 54/11 liegt nur noch um 2/99≈0,02020 über der neuen Untergrenze. Daraus folgt aber **noch kein** strikter asymptotischer Körperabstand. Der neue Beweis benutzt genau die Binarität der ursprünglichen Linksfaktoren; über F₄ kann Q(R) auf Y gerade nicht mehr allein durch P_i²=P_i zum Verschwinden gebracht werden. Für andere Körper ist dies kein Eingangslemma.

## 7. Prüfer

**Nachgerechnet.** Der folgende Python-Prüfer testet die formale Kubik-Symmetrieidentität durch unabhängige Auswertungen über GF(4) an drei geeigneten Punkten für alle 4⁹ Matrizen. Die anschließende Aufzählung testet die numerische Budgetrechnung für m≤120. Beides dient der Kontrolle, nicht als Ersatz der allgemeinen Herleitungen. Kein Brent-Verfahren wird gesucht; die Zahlen sind notwendige, nicht hinreichende Profilbedingungen.

```python
from itertools import product
from math import ceil

def ceildiv(a,b): return -(-a//b)

# Independent finite-field evaluation of the cubic symmetry test.
# GF(4) = GF(2)[w]/(w^2+w+1).
def mul(a,b):
    s=0
    while b:
        if b&1: s^=a
        b>>=1; a<<=1
        if a&4: a^=7
    return s
sq=[mul(a,a) for a in range(4)]
tab=[[mul(a,b) for b in range(4)] for a in range(4)]
cubic_points=((1,2,0),(1,0,2),(0,1,2))
weights=[]
for a in cubic_points:
    weights.append([tab[a[i]][sq[a[j]]] ^ tab[sq[a[i]]][a[j]]
                    for i in range(3) for j in range(3)])
n_sym=0
for M in product(range(4),repeat=9):
    symmetric=all(M[3*i+j]==M[3*j+i] for i in range(3) for j in range(i))
    vals=[]
    for w in weights:
        v=0
        for x,y in zip(M,w): v^=tab[x][y]
        vals.append(v)
    assert (not any(vals))==symmetric
    n_sym+=symmetric
print("GF4 matrices:",4**9,"symmetric:",n_sym)

# Enumerate necessary integer budgets, not actual algorithms.
# k=savings, a=rank deficiency 3n-k_H.
cases=0
for m in range(1,121):
    for k in range(1,m//8+1):
        for g in range((m-8*k)//2+1):
            for d in range((m-8*k-2*g)//3+1):
                for e in range((m-8*k-2*g-3*d)//3+1):
                    h=m-8*k-2*g-3*d-3*e
                    n=3*k+g+d+e
                    if 2*g>d+e: continue
                    if 2*n>m: continue
                    if d==0 and 6*n>2*m-k-g: continue
                    alo=max(0,3*n-m)
                    ahi=g+2*d
                    if not g and d: ahi-=1
                    if alo>ahi: continue
                    cases+=1
                    assert m>=9*k+2*g+d+3*e
                    assert m>=9*k+1
                    if d: assert m>=9*k+2
                    assert k<=max(2*m//19,(m-2)//9)
                    if k>=5 and m==9*k+2:
                        assert (g,d,e,alo,ahi)==(0,1,0,1,1)
print("necessary integer profiles m<=120:",cases)
print("m | old (327/67 + B-040 + zero-defect filter) | new | construction bound")
for m in (13,14,15,16,17,18,19,20,24,25,26,27,28,29,30,32,35,36,37,44,45,46,54,55,64,99):
    old=max(ceildiv(327*m,67),ceildiv(24*m+7,5),5*m-max(2*m//19,(m-3)//8))
    new=max(old,5*m-max(2*m//19,(m-2)//9),ceildiv(44*m+1,9))
    print(m,old,new,5*m-m//16)

```

Ausgabe:

```text
GF4 matrices: 262144 symmetric: 4096
necessary integer profiles m<=120: 649863
m | old (327/67 + B-040 + zero-defect filter) | new | construction bound
13 64 64 65
14 69 69 70
15 74 74 75
16 79 79 79
17 84 84 84
18 89 89 89
19 93 93 94
20 98 98 99
24 118 118 119
25 123 123 124
26 128 128 129
27 132 133 134
28 137 138 139
29 142 142 144
30 147 147 149
32 157 157 158
35 171 172 173
36 176 177 178
37 181 182 183
44 215 216 218
45 220 221 223
46 225 226 228
54 264 265 267
55 269 270 272
64 313 314 316
99 484 485 489
```
