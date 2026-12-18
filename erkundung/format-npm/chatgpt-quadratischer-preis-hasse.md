Außerhalb der Stufen, ungeprüft, kein Status.

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| (A) und (Q) tragen in Charakteristik 2 unter den Hypothesen von Schwellenrand §3. Die Diagonale wird auf dem Träger geprüft, nicht durch Ableiten. | hergeleitet: vollständiger Rangschritt über \(F\) | Kein mathematischer Schritt offen; diese Nachprüfung durch den Autor ist keine unabhängige Gegenlesung. |
| Einheitlicher Beweis ohne Charakteristik-Fallteilung: erster Hasse–Schmidt-Koeffizient plus Polarform und Auswertung auf einer dualen Basis. | hergeleitet: kürzere Rangargumentation, ohne zweite Hyperableitung | Keine Lean-Implementierung oder Aufwandmessung. |
| Der volle kubische Preis unter denselben lokalen Hypothesen ist **falsch**. Beim 47er für \(\langle3,5,4\rangle\) über \(\mathbb F_2(z_1,\ldots,z_4)\) ist \(H=X\), und die Ränge in Grad 2 und 3 sind **6 und 9 statt 6 und 10**. | gerechnet: Brent-Identität über \(\mathbb Z\), Rückkehr und Ränge über dem symbolischen Funktionenkörper; hergeleitet: explizite Relation | Keine Aussage über die Minimalität des 47ers oder über seine Zugehörigkeit zu einem Restprofil. |
| Mit **zweiter Rückkehr** \(\mathcal A_H^2 B_\eta\subseteq B\) gilt der volle kubische Preis und der kubische Raum liegt in \(P\). | hergeleitet: Beweisvorschlag mit echter Zusatzhypothese | Die zweite Rückkehr ist in keinem der genannten offenen Profile hier nachgewiesen. Kein neuer Profilausschluss. |

# Quadratischer Preis, Hasse–Schmidt und ein kubischer Gegenzeuge

**hergeleitet.** Autor: OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Lesestand: [main bei 06a694903542dc1dcfe780481478f117522c11c5](https://github.com/Justus42/matmul-rank-n2m/tree/06a694903542dc1dcfe780481478f117522c11c5). Nur lesend, kein Lean und keine Änderung am Projektstatus.

**übernommen (Quelle).** [Auftrag](https://github.com/Justus42/matmul-rank-n2m/blob/06a694903542dc1dcfe780481478f117522c11c5/erkundung/format-npm/auftrag-chatgpt-quadratischer-preis-hasse.md), [Schwellenrand §§3–4](https://github.com/Justus42/matmul-rank-n2m/blob/06a694903542dc1dcfe780481478f117522c11c5/erkundung/format-npm/chatgpt-schwellenrand.md#3-der-gewichtete-preis-für-diesen-einen-teilrückkehrraum), [S1 §§3 und 5.1](https://github.com/Justus42/matmul-rank-n2m/blob/06a694903542dc1dcfe780481478f117522c11c5/erkundung/format-npm/chatgpt-stapleton-plus-eins.md#51-gewichtete-quadriken-charakteristikfrei), [S2 §§1–3](https://github.com/Justus42/matmul-rank-n2m/blob/06a694903542dc1dcfe780481478f117522c11c5/erkundung/format-npm/chatgpt-stapleton-plus-zwei.md), [Opus-Gegenlesung](https://github.com/Justus42/matmul-rank-n2m/blob/06a694903542dc1dcfe780481478f117522c11c5/erkundung/format-npm/opus-gegenlesung-schwellenrand.md), [Neon-Gegenlesung](https://github.com/Justus42/matmul-rank-n2m/blob/06a694903542dc1dcfe780481478f117522c11c5/erkundung/format-npm/antigravity-gegenlesung-schwellenrand.md), [Prüfstand §6](https://github.com/Justus42/matmul-rank-n2m/blob/06a694903542dc1dcfe780481478f117522c11c5/erkundung/format-npm/opus-pruefstand-lemmata.md#6-q-sn-und-z) und [Gemini-Lesenotiz, Baustein 4](https://github.com/Justus42/matmul-rank-n2m/blob/06a694903542dc1dcfe780481478f117522c11c5/erkundung/literatur/gemini-dr-methodenherkunft-notiz.md). S2 setzt die Quadrikeninjektivität aus S1 ein; die Behandlung der reinen Quadrate steht bereits in S1 und Schwellenrand §3. Die endlichen Rechnungen des Prüfstands sind keine Grundlage des Beweises unten.

## 1. Hypothesen und die vier Terme von (A)

**übernommen (Quelle).** Im Rahmen von S1 und Schwellenrand §3 ist \(K\) beliebig, \(F=K(z_1,\ldots,z_a)\), \(X=F^n\), \(Y=F^m\) und \(U=Y^a\). Die Skalare \(z_i\) sind unabhängig. Die drei Brent-Faktoren sind über \(K\) gegeben. Linke und rechte Rohvektoren \(A_x, B_\zeta\) entstehen durch Einsetzen von \(xP_0\) mit \(P_0=(1,z_1,\ldots,z_a)\) und von \(\sum_i(e_i-z_i e_0)y_i^{\mathsf T}\), \(\zeta=(y_i)_i\). \(W\) ist der rohe Ausgabekanal, \(D_y^{(0)}\) die rechte Koordinate von \(e_0y^{\mathsf T}\), \(A_x^{(i)}\) die linke Koordinate von \(xe_i^{\mathsf T}\). Die Auswertung \(B:U\to F^r\) ist injektiv und \((\mathrm{SN})\) liefert \(A_xB_\eta\ne0\) bei \(x,\eta\ne0\). Die drei verwendeten Brent-Identitäten für sämtliche Argumente sind
\[
W(A_xB_\zeta)=0,\qquad
W(A_xD_y^{(0)})=x\otimes y,\qquad
W(A_x^{(i)}B_\zeta)=x\otimes\pi_i\zeta .
\]
Alle Produkte im Koordinatenraum sind Hadamard-Produkte.

**hergeleitet.** Wähle \(x_0\) so, dass \(u_0=A_{x_0}\) überall invertierbar ist, setze \(q_x=A_x/u_0\), \(B=B(U)\), \(P=q_XB\), fixiere \(\eta\ne0\), und nimm einen \(F\)-Teilraum \(H\subseteq H_\eta=\{x:q_x B_\eta\in B\}\). Dann definiert \(\mu=B_\eta/u_0\) die injektive Abbildung \(E:H\to U\) durch \(\mu A_x=B_{Ex}\): Wohldefiniertheit und Linearität folgen aus der Rückkehr bzw. der Injektivität von \(B\), Injektivität von \(E\) aus (SN). Die Rangrechnung benötigt weder \(s=0\) oder ein kurzes Verfahren noch eine unter Ableitungen stabile Wahl von \(H\). Sie benutzt gerade die Stärke der Rückkehr für **jedes** \(x\in H\), nicht nur eine numerische Rangbedingung.

**hergeleitet.** Schreibe \(\partial_i=\partial/\partial z_i\). Differenziere \(\mu A_x=B_{Ex}\) und multipliziere mit \(A_y\) für \(x,y\in H\). Nach Anwendung von \(W\) erhält man
\[
\begin{aligned}
W((\partial_i\mu)A_x A_y)
 &= W(A_y B_{\partial_i(Ex)})-W(A_y D^{(0)}_{\pi_iEx})\\
 &\quad-W(A_{\partial_ix}B_{Ey})-W(A_x^{(i)}B_{Ey})\\
 &=-y\otimes\pi_i Ex-x\otimes\pi_i Ey. \tag{A}
\end{aligned}
\]
Der erste und dritte Term verschwinden mit Brent. Der zweite kommt aus der rechten Kanalbasis, der vierte aus \(P_0\). Die Ableitungen \(\partial_i x\) und \(\partial_i(Ex)\) brauchen nicht im Rückkehrraum bzw. Rückkehrbild zu bleiben. Insbesondere wäre es falsch, den letzten Term beim Ableiten von \(A_x\) wegzulassen.

## 2. Rang über \(F\): erst die Polarform, dann der Träger

**hergeleitet.** Sei \(h_1,\ldots,h_e\) eine Basis von \(H\), \(e=\dim H\). Eine hypothetische Relation zwischen den \(q_{h_j}q_{h_k}B_\eta\), \(j\le k\), ist gleichbedeutend mit \(\mu f(A_h)=0\), wobei \(f(Z)=\sum_{j\le k}c_{jk}Z_jZ_k\) und \(c_{jk}\in F\), denn der Übergang ist die invertierbare Diagonalskalierung \(u_0\). Setze \(S=\operatorname{supp}(\mu)=\operatorname{supp}(B_\eta)\). Die Gleichung bedeutet genau \(f(A_h)_t=0\) auf \(S\). Da \((\partial_i\mu)_t=0\) außerhalb von \(S\), gilt \((\partial_i\mu)f(A_h)=0\). **Kein Koeffizient \(c_{jk}\) und kein \(h_j\) wird in diesem Schluss abgeleitet.**

**hergeleitet.** Setze \(C=(c_{jk})\) oberdreieckig und \(M=C+C^{\mathsf T}\). Wende \(W\) auf die letzte Nullrelation an und benutze (A) in jedem Summanden. Das ergibt für jedes \(i\)
\[
0=-\sum_j h_j\otimes\pi_i E\Bigl(\sum_k M_{jk}h_k\Bigr).
\]
Projiziere mit der \(j\)-ten dualen Basisform auf der ersten Seite. Alle Kanäle \(\pi_i\) zusammen trennen \(U\), und \(E\) ist injektiv. Also \(\sum_kM_{jk}h_k=0\) für jedes \(j\), mithin \(M=0\).

**hergeleitet.** In Charakteristik 2 kommen die Diagonalprodukte \(q_{h_j}^2 B_\eta\) in der **ursprünglichen** Relation mit ihren vollen Koeffizienten vor. In (A) ergeben sie \(2h_j\otimes\pi_i Eh_j=0\), sodass die Ableitung sie tatsächlich nicht sieht. Nach \(M=0\) bleiben allein diese Diagonalprodukte übrig. Für \(t\in S\) sei \(\lambda_t\in H^*\) die Form \(x\mapsto (A_x)_t\). Sie spannen \(H^*\), weil \(x\mapsto\mu A_x=B_{Ex}\) injektiv ist. Eine reine Quadratsumme ist additiv und skaliert quadratisch. Daher verschwindet sie, wenn sie auf allen \(\lambda_t\) verschwindet, auch auf deren ganzem \(F\)-Spann. Auf \(h_j^*\) hat sie den Wert \(c_{jj}\). Also sind alle \(c_{jj}=0\). Äquivalent: Ist \(L\) die invertierbare Auswertungsmatrix einer Basis aus den aktiven Formen, so ist \(\det(L^{[2]})=(\det L)^2\ne0\), wobei \([2]\) hier **eintragsweises Quadrieren** bedeutet. Diese Rechnung zieht keine Quadratwurzeln.

**hergeleitet.** Der Rang ist damit \(\binom{e+1}{2}\) **über \(F\)**. In Charakteristik 2 sind die Quadrate von Skalaren zwar in \(F^2\subseteq K(z_1^2,\ldots,z_a^2)\); das macht die quadrierte Auswertungsmatrix nicht singulär. Keine Relation über \(K(z_1^2,\ldots,z_a^2)\) ist möglich, weil sogar Relationen mit Koeffizienten aus ganz \(F\) ausgeschlossen sind. Es geht nicht um Wronski-Unabhängigkeit über einem Konstantenkörper. Die separate Inklusion \(\mathcal A_H^2 B_\eta\subseteq P\) ist unmittelbar: ein Faktor \(q_x\) bringt \(B_\eta\) nach \(B\), der zweite bringt den Vektor nach \(q_XB=P\).

## 3. Einheitliche Fassung mit erster Hasse–Schmidt-Ableitung

**hergeleitet.** Die Hasse–Schmidt-Abbildungen in Richtung \(i\) seien \(D_i^{[j]}g=[T^j]g(z+Te_i)\) für \(g\in F\); rationale Nenner sind invertierbar als formale Reihen, weil ihr konstanter Term in \(F\) nichtnull ist. \(D_i^{[1]}=\partial_i\); Koeffizientenvergleich der Ordnung eins in der Rückkehrgleichung ergibt genau (A). Die einheitliche Abkürzung ist dann: \(M=0\) besagt, dass die Polarform \(f(L+L')-f(L)-f(L')\) identisch null ist. Zusammen mit \(f(cL)=c^2 f(L)\) ist die Nullstellenmenge ein \(F\)-Teilraum. Sie enthält das aktive Erzeugendensystem \(\{\lambda_t\}\), mithin \(H^*\). Eine formal homogene Quadrik mit verschwindender Polarform und verschwindenden Werten auf der dualen Basis ist null: Die Polarform beseitigt die Kreuzkoeffizienten, die Basiswerte die Diagonalkoeffizienten. Dieser letzte Satz ist auch über kleinen Körpern als Koeffizientenaussage gültig; kein allgemeiner Schluss von Polynomfunktionen auf Polynome wird verwendet.

**hergeleitet.** Damit entsteht ein einheitlicher Beweis, aber **kein Vorteil durch Ordnung zwei**. In Charakteristik 2 gilt zwar \(D_i^{[2]}(g^2)=(D_i^{[1]}g)^2\). Bei einer Verschiebung der ganzen Rückkehrgleichung laufen jedoch die Faktoren und Rückkehrkoeffizienten mit. Der zweite Koeffizient enthält Querterme; er ersetzt die Trägerrechnung nicht automatisch. Für eine spätere Formalisierung würde ich nur Ordnung eins plus den linearen Trägerschluss nehmen. Das spart die Charakteristik-Fallteilung und braucht keine Bibliothek für höhere Ableitungen; der formale Aufwand wurde nicht gemessen.

## 4. Kubische Relation in einem echten Katalogverfahren

**gerechnet.** Quelle: [Katalogdatei des AlphaTensor-47ers für \(\langle3,4,5\rangle\)](https://github.com/solven-eu/matmulcatalog_schemes/blob/f484a112df6795ae20f479075ef1819ba624c990/schemes/known/section5/3x4x5-r47-alphatensor_Z-6bc7fbe.json), Katalogstand \(\texttt{f484a112df6795ae20f479075ef1819ba624c990}\), SHA-256 \(\texttt{7e6c42bd62c755780226b04919a69e06db90a383976b2c6174fdc523c0d40c7d}\). Das ist V3 des Opus-Prüfstands. In der Spurreihenfolge sind die drei Faktormatrizen \(U_t,V_t,J_t\) von Größen \(3\times4,4\times5,5\times3\). Für \(\langle3,5,4\rangle\) nimmt man linke Faktoren \(J_t^{\mathsf T}\), rechte Faktoren \(V_t^{\mathsf T}\) und Ausgabematrizen \(U_t\), in Originalreihenfolge. Alle 3600 Brent-Koeffizienten dieser Orientierung wurden über \(\mathbb Z\) kontrolliert. Alle Faktoren bleiben nach Reduktion mod 2 nichtnull. Daher stehen die echten Brent-Identitäten und (SN) aus S1 zur Verfügung.

**gerechnet.** Setze \(F=\mathbb F_2(z_1,z_2,z_3,z_4)\), \(u=z_1\), \(v=z_2\), \(x_0=(1,u,u^2)\); alle 47 Koordinaten von \(A_{x_0}\) sind nichtnull. Indiziere \(Y\) nullbasiert. Die folgende Tabelle gibt \(E(e_j)\) auf den vier Kanalkoordinaten \((1,0),(1,1),(2,0),(2,1)\); alle übrigen sind null:
\[
\begin{array}{c|cccc}
j& (1,0)&(1,1)&(2,0)&(2,1)\\ \hline
0&1&0&u/(v+1)&0\\
1&u/(u+1)&u/(u+1)&u/v&u/v\\
2&0&u/(u+v)&0&u/(u+v)
\end{array}
\]
Für \(\eta=E(x_0)\ne0\) gilt an allen 47 Stellen und für \(j=0,1,2\) genau \(A_{x_0} B_{E(e_j)}=A_{e_j} B_\eta\). Damit ist \(H_\eta=X\), nicht nur ein ausgewählter zweidimensionaler Teilraum. Dies ist eine Prüfung in \(F\), keine Spezialisierungsrechnung.

**gerechnet.** Der Träger von \(B_\eta\) ist nullbasiert \(0,2,7,9,10,11,12,23,24,25,26,27,28,30,41,46\). Auf jeder dieser Stellen hat das Tripel \((A_{e_0},A_{e_1},A_{e_2})\) mindestens eine Nullkomponente. Daher gilt die konkrete kubische Relation
\[
 B_\eta q_{e_0}q_{e_1}q_{e_2}=0 .
\]
Sie ist nicht erst ein Frobenius-Artefakt nach Spezialisierung. Die gewichtete Auswertung hat in Grad zwei Rang 6, in Grad drei Rang 9. Die Gewichte beeinflussen diesen Rang nicht, da man auf dem Träger nur mit invertierbaren Skalaren multipliziert. Der Anhang prüft beides vollständig symbolisch.

**hergeleitet.** Geometrisch liegt der aktive Träger auf den drei Koordinatengeraden eines Dreiecks. Auf jeder Seite liegen mindestens vier verschiedene projektive Punkte: die beiden Ecken und zwei innere Punkte mit verschiedenen rationalen Quotienten. Die ausgewerteten Monome können deshalb in Grad zwei keine Relation haben; eine Relation vom Grad drei muss jede der drei Geradengleichungen enthalten und ist ein Vielfaches von \(Z_0 Z_1 Z_2\). Ein Verfahren dieser Länge muss nicht minimal sein. Der Zeuge widerlegt die **lokale** kubische Hochstufung aus den für (Q) tatsächlich benutzten Hypothesen, nicht eine mögliche Aussage mit zusätzlichen Bedingungen an kurze oder minimale Verfahren. Für \(\dim H=2\) gibt er keinen Gegenzeugen; \(H=X\) in diesem Beispiel hat Dimension 3.

## 5. Was einen kubischen Preis tragen würde

**hergeleitet.** Eine hinreichende, stärkere Hypothese ist \(\mathcal A_H^2 B_\eta\subseteq B\) (zweite Rückkehr). Setze \(\nu=B_\eta/u_0^2\), und definiere \(E_2:\operatorname{Sym}^2 H\to U\) durch \(B_{E_2(xy)}=\nu A_xA_y\). Nach (Q) ist \(E_2\) injektiv. Differenziere diese Gleichung einmal, multipliziere mit \(A_z\) für \(z\in H\) und wende \(W\) an. Für die Produktableitungen bei \(x,y\) steht nun jeweils die **zweite** Rückkehr für das andere Paar zur Verfügung. Wie in (A) fallen die Ableitungen der beweglichen Argumente und des Rückkehrvektors weg:
\[
 W((\partial_i\nu)A_xA_yA_z)
 =-x\otimes\pi_i E_2(yz)-y\otimes\pi_i E_2(xz)-z\otimes\pi_i E_2(xy).
\]
Die Schreibweise \(z\) in dieser Gleichung bezeichnet den dritten Vektor in \(H\), nicht die Transzendenten \(z_i\).

**hergeleitet.** Bei einer Kubikrelation \(\nu f(A_h)=0\) darf man wieder das Gewicht durch \(\partial_i\nu\) ersetzen. Für jedes \(i\) ergibt die Identität oben \(\sum_j h_j\otimes\pi_i E_2(\partial f/\partial Z_j)=0\), wobei ein formales Grad-zwei-Monom in \(Z\) dem entsprechenden Monom in \(\operatorname{Sym}^2 H\) zugeordnet wird. Die Unabhängigkeit der \(h_j\), die Kanäle und die Injektivität von \(E_2\) geben alle formalen Gradienten null. Das lässt einzig in Charakteristik 3 reine Kuben übrig. Diese sind additiv und skalieren kubisch, also beseitigt sie die gleiche Trägerbasis wie zuvor. Folglich hat der kubische Raum unter dieser Zusatzhypothese Dimension \(\binom{e+2}{3}\). Die zweite Rückkehr liefert zugleich die Budget-Inklusion \(\mathcal A_H^3B_\eta\subseteq P\) und dieselbe Koordinatenverkürzung wie in Grad zwei.

**offen.** In Schwellenrand §3 ist nur die **erste** Rückkehr auf \(H_\eta\) gegeben; der quadratische Raum liegt in \(P\), nicht notwendigerweise in \(B\). Ohne zweite Rückkehr würden im letzten Ableitungsschritt genau die Terme stehen bleiben, die Brent nur für einen Vektor aus \(B\) vereinfacht; außerdem wäre die kubische Budget-Inklusion nicht gesichert. Für L1, L3, L6 und die 333-Fenster unter 16 wurde hier keine zweite Rückkehr und kein neuer Ausschluss hergeleitet. Wegen des exakten Gegenzeugen sollte der kubische Preis nicht als allgemeine Zeile in diese Bilanzen eingesetzt werden. Der Durchgang endet hier, ohne neue kleine Fallrunde.

## Anhang: reproduzierbare Prüfung des 47ers

**gerechnet.** Das Programm wurde mit der verlinkten unveränderten JSON-Datei ausgeführt. Ausgabe: **Brent 3600 exakt über Z; Träger 16; Grade 2/3: 6/9**. Es benötigt Python und SymPy. Die Rechnung arbeitet über dem rationalen Funktionenkörper, nicht mit numerischen Proben.

```python
# Aufruf: python verify_v3.py DATEI.json  (Python + SymPy)
from itertools import product, combinations_with_replacement
from hashlib import sha256
from pathlib import Path
import json, sys
from sympy import symbols, prod
from sympy.polys.domains import GF
from sympy.polys.matrices import DomainMatrix

data = Path(sys.argv[1]).read_bytes()
assert sha256(data).hexdigest() == "7e6c42bd62c755780226b04919a69e06db90a383976b2c6174fdc523c0d40c7d"
d = json.loads(data)
assert d["n"] == [3,4,5] and d["m"] == 47
# Im JSON w in der Spurreihenfolge (5 x 3).
a = [[int(w[3*k+i]) for i in range(3) for k in range(5)] for w in d["w"]]
b = [[int(v[5*j+k]) for k in range(5) for j in range(4)] for v in d["v"]]
o = [[int(v) for v in u] for u in d["u"]]
coords = list(product(range(3),range(5),range(5),range(4),range(3),range(4)))
for i,k,l,j,s,t in coords:
    assert sum(A[5*i+k]*B[4*l+j]*O[4*s+t] for A,B,O in zip(a,b,o)) == int(i==s and j==t and k==l)
assert all(any(v%2 for v in row) for row in a+b+o)
z = symbols("z1:5")
F = GF(2).frac_field(*z)
u,v,*_ = map(F.from_sympy,z)
one,zero = F.one,F.zero
p = [one,*map(F.from_sympy,z)]
A = [[sum((p[k]*row[5*i+k] for k in range(5)),zero) for i in range(3)] for row in a]
I = [(1,0),(1,1),(2,0),(2,1)]
B = [[row[4*k+j]-p[k]*row[j] for k,j in I] for row in b]
E = [[one,zero,u/(v+one),zero],
     [u/(u+one),u/(u+one),u/v,u/v],
     [zero,u/(u+v),zero,u/(u+v)]]
x0 = [one,u,u*u]
dot = lambda w,v: sum((x*y for x,y in zip(w,v)),zero)
a0 = [dot(row,x0) for row in A]
assert all(a0)
eta = [dot(x0,col) for col in zip(*E)]
assert any(eta)
be = [dot(row,eta) for row in B]
for k in range(47):
    for i in range(3):
        assert a0[k]*dot(B[k],E[i]) == A[k][i]*be[k]
S = [i for i in range(47) if be[i]]
assert S == [0,2,7,9,10,11,12,23,24,25,26,27,28,30,41,46]
assert all(not prod(A[i]) for i in S)
for degree,want in [(2,6),(3,9)]:
    mons = list(combinations_with_replacement(range(3), degree))
    M = [[prod(A[i][k] for k in mon) for mon in mons] for i in S]
    # from_list coerces FracElements to F and keeps every row exact.
    assert DomainMatrix.from_list(M,F).rank() == want
print(f"Brent {len(coords)} exakt über Z; Träger {len(S)}; Grade 2/3: 6/9")
```
