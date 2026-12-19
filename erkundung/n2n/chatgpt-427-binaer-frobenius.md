Außerhalb der Stufen, ungeprüft, kein Status.

# ⟨4,2,7⟩ bei Länge 44: Frobenius streicht elf binäre Restzustände

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| Über \(\mathbb F_2\) hat jeder nichttriviale Stern eines hypothetischen 44ers Rang mindestens 4. | Hergeleitet aus ungekürztem Brent | Gegenlesung der Skalarerweiterung und der Zweischritt-Injektion |
| Drei SL-Zustände \((5,9,13,1,1)\) und acht KL-Zustände fallen über \(\mathbb F_2\). | Hergeleitet, relativ zur vorhandenen Profilreduktion | Gegenlesen des Transfers von SL/KL; keine Aussage über andere Grundkörper |
| Im SL-Ebenenfall \(c'=2\) folgt aus der rang-eins-normalisierten Rückkehr und SAT über beliebiger Charakteristik \(E_0=(AB:A)=B\). | Hergeleitet, nicht für den binären Ausschluss benötigt | Weiterer Endschritt über nichtbinären Körpern offen |
| Binär bleiben 14 der bisherigen 25 Zustände; allgemeiner Rang 44 oder 45 weiterhin offen. | Buchhaltung relativ zur Restliste | Paketreste und acht SAT2-Zustände |

**Lesestand und Autor.** OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Repo Justus42/matmul-rank-n2m, main bei [ca59059](https://github.com/Justus42/matmul-rank-n2m/commit/ca590595a2ba8933b6e4a3106832556176aee4b0). Benutzte Eingänge: [Opus' Restliste §7](https://github.com/Justus42/matmul-rank-n2m/blob/ca590595a2ba8933b6e4a3106832556176aee4b0/erkundung/n2n/opus-gegenlesung-fable-schur.md), [KL/SL, SAT und Sternnotation](https://github.com/Justus42/matmul-rank-n2m/blob/ca590595a2ba8933b6e4a3106832556176aee4b0/erkundung/n2n/chatgpt-4212-rest.md) (§§1, 4.1, 4.4, dimensionsfrei an diesen Stellen), und [binärer Frobenius-Schnitt im Viererformat](https://github.com/Justus42/matmul-rank-n2m/blob/ca590595a2ba8933b6e4a3106832556176aee4b0/erkundung/moonshots/astra-konstruktion/chatgpt-42m-koerperabstand-frobenius.md). Nur Prosabeweis, kein Lean, keine Änderung am Repo.

## 1. Binäres Lemma: Keine zweimalige Rückkehr

**Übernommen (Quelle).** Die ursprünglichen Term-Pencils \(a_z(x)\), \(b_z(y)\) kommen aus der Zerlegung über \(\mathbb F_2\), der Ausgabekanal \(W\) ist in \(z\) konstant. Für die formal abgeleiteten Pencils liefern die Brent-Gleichungen \(W(a_z(x)b_z(y))=0\) und \(W(\dot a_z(x)b_z(y))=x\otimes y\). Die Rechnung erfolgt über dem Funktionenkörper und, wo nötig, über seinem algebraischen Abschluss. Die Binärität bezieht sich auf die **ursprünglichen** Koeffizienten der Zerlegung, nicht auf die gewählten Schnittvektoren. \(x_0\) ist die Einheitsrichtung, \(u=a_z(x_0)\) koordinatenweise invertierbar, \(q_w=a_z(w)/u\), \(A=q_X\), \(B=b_z(Y)\), \(V=X/Fx_0\), \(P=AB\), \(D=\{y:A b_z(y)\subseteq B\}\). Der Stern \(f_{\bar w}:U=Y/D\to L=P/B\) ist Multiplikation mit \(q_w\) modulo \(B\). Seine Rangzahl ist unabhängig vom Repräsentanten \(w\).

**Hergeleitet.** Für \(w\notin Fx_0\) ist \(q_w^2 b_z(y)\in B\) nur bei \(y=0\) möglich. Andernfalls schreibe \(q_w^2 b_z(y)=b_z(y')\) und multipliziere mit \(u^2\). Da die Koeffizienten der linken Pencils binär sind, ist \(a_z(w)^2=a_{z^2}(w^{[2]})\) koordinatenweise, selbst wenn \(w\) über dem algebraischen Abschluss gewählt wurde. Die Leibnizregel wird nicht benötigt: Aus der Linearität in der Schnittvariablen und Brent folgt direkt
\[
W(a_{z^2}(x)b_z(y))=(z^2-z)x\otimes y .
\]
Angewandt auf \(a_z(w)^2 b_z(y)=a_z(x_0)^2 b_z(y')\) liefert das \(w^{[2]}\otimes y=x_0^{[2]}\otimes y'\). Die beiden linken Faktoren sind unabhängig, weil ein nichtnullter \(2\times2\)-Minor bei Frobenius nicht verschwindet. Also \(y=y'=0\). Die Schlussart setzt weder rationale Schnittvektoren noch Frobenius-Fixiertheit ihrer Koordinaten voraus.

**Hergeleitet.** Schreibe \(B_w=\{b\in B:q_w b\in B\}\). SN macht Multiplikation mit \(q_w\) auf \(B_w\) injektiv. Die Teilräume \(B_w,q_wB_w\subseteq B\) schneiden sich nur in null; ein nichtnuller Schnittvektor hätte einen nichtnullen Vorgänger \(b\in B_w\) mit \(q_w^2b\in B\). Daher
\[
2\dim B_w\le m,\qquad
\operatorname{rk}f_{\bar w}=m-\dim B_w\ge\lceil m/2\rceil .
\]
Für \(m=7\) hat jeder Stern in einer von null verschiedenen Richtung Rang mindestens 4. Insbesondere genügt ein einzelner nichtgenerischer Stern vom Rang höchstens 3 für den Widerspruch.

## 2. Drei SL-Zustände

**Übernommen (Quelle).** Beim Profil \((\rho,l,h,\delta,s)=(5,9,13,1,1)\) ist \(j=m-s-\rho=1\). Der SL-Geradenfall \(c'=1\) fällt bereits nach MAC-K. In den übrigen Zweigen \(c'\in\{2,3\}\) existieren \(U_C\subset U\) und \(0\ne w_0\in V\) mit \(\dim U_C=c'+1\), \(f_{w_0}(U_C)=0\), siehe SL in 4212 §4.4 und Opus §8. Das gilt relativ zur angegebenen Restliste ohne neue Generizitätsbedingung an \(w_0\).

**Hergeleitet.** Es ist \(\dim U=6\), daher \(\operatorname{rk}f_{w_0}\le 6-(c'+1)\le3\). Das widerspricht §1. Es fallen die drei SAT2-Zustände \((\Delta,\gamma,\epsilon)=(2,0,2),(2,1,1),(2,2,0)\), nicht bloß ein Teilzweig. Der Beweis benötigt weder die Rang-eins-Normalform der Rückkehr noch den nichtbinären Nebenbefund im Anhang.

## 3. Acht KL-Zustände

**Übernommen (Quelle).** Bei \((4,8,12,1,1)\), \((4,8,11,1,1)\) und \((4,9,12,1,1)\) gilt \(j=2,\delta=1,s=1\), also KL. Es gibt eine Gerade \(C\subseteq L\) mit \(U_C=V^*\otimes C\subset U\). Für jedes \(0\ne w\in V\) gilt \(f_w(U_C)=C\). Die binäre Untergrenze aus §1 und generischer Maximalrang \(\rho=4\) geben \(\operatorname{rk}f_w=4\) in **jeder** nichttrivialen Richtung, auch nach Erweiterung zum algebraischen Abschluss. Somit sind die Quotientensterne \(f'_w:U'=U/U_C\to L'=L/C\) für jedes \(w\ne0\) injektiv: beide Eingabe- und Bilddimensionen sind drei. Die Bilder aller Quotientensterne spannen \(L'\), \(\dim L'=l-1\ge7\).

**Hergeleitet.** Fixiere \(0\ne b_0\in b_z(D)\). Die Rückkehr \(G:V\to U\) ist der Rückkehrvektor von \(q_w b_0\in B\), modulo \(b_z(D)\). Die Symmetrie \(f_vG_w=f_wG_v\) ist die Gleichheit der komponentenweisen Doppelprodukte modulo \(B\). Setze \(T=G\bmod U_C\). Hat \(T\) Rang 1 oder 2, wähle \(0\ne w\in\ker T\) und \(v\) mit \(Tv\ne0\). Aus \(f'_w T v=f'_v T w=0\) und Injektivität folgt ein Widerspruch. Hat \(T\) Rang 3, ist es invertierbar; die Bilder \(f'_v(Tw)\) spannen \(L'\). Wegen Symmetrie ist ihr Spann ein Bild von \(\operatorname{Sym}^2 V\), also höchstens sechsdimensional, wiederum unmöglich.

**Hergeleitet.** Es bleibt \(T=0\), also \(G(V)\subset U_C\). Dann liegen alle \(f_wG_w\) in \(C\), und \(w\mapsto f_wG_w\) ist die Diagonale einer symmetrischen Bilinearform mit Werten in dieser Geraden. In Charakteristik zwei ist diese Diagonale nach Wahl einer Basis von \(V\) eine skalare Linearkombination von drei Quadraten. Sie hat über dem algebraischen Abschluss einen nichtnullen Nullvektor \(w\). Dann \(q_w^2 b_0\in B\), Widerspruch zu §1. **Hier wird SAT nicht gebraucht**, deshalb greift der Schluss auch im UNSAT2- und im \(\Delta=3\)-Zweig.

## 4. Buchhaltung

| Gruppe in Opus §7 | Vorher | Über \(\mathbb F_2\) gestrichen | Verbleiben |
|---|---:|---|---:|
| Paketreste | 6 | keine | 6 |
| SAT2-open | 13 | drei SL \((5,9,13,1,1)\); zwei KL \((4,8,12,1,1)\) | 8 |
| UNSAT2 | 4 | alle: \((4,8,11,1,1)\), \((4,9,12,1,1)\) | 0 |
| \(\Delta=3\) | 2 | beide: \((4,8,11,1,1)\), \((4,9,12,1,1)\) | 0 |
| **Summe** | **25** | **11** | **14** |

**Offen.** Die acht SAT2-Reste entfallen auf \((5,8,12,0,2)\) und \((5,9,13,0,2)\) (je drei Zustände) sowie \((4,8,12,2,1)\) (zwei). Dazu kommen die sechs Paketreste. Der Ansatz nutzt die Binärität der ursprünglichen linearen Pencils. Er liefert hier keinen Ausschluss über \(\mathbb F_4\), über beliebiger Charakteristik zwei oder über beliebigen Körpern.

## Anhang: Normalform im nichtbinären SL-Ebenenfall, optional gegenlesen

**Hergeleitet.** Für \(c'=2\), \(s=1\), \(\dim U'=3\), \(\dim L'=7\) setze wieder \(T=G\bmod U_C\). Wenn \(T=0\), folgt \(f_vG_{w_0}=f_{w_0}G_v=0\) für alle \(v\); der gemeinsame Sternkern ist null, also \(G_{w_0}=0\). Damit ist \(q_{w_0}b_0\) proportional zu \(b_0\), gegen SN. Hat \(T\) Rang \(r\ge2\), ist \(f'_v(Tw)\) symmetrisch und verschwindet sobald eines der Argumente in \(\ker T\) liegt. Sein Spann hat höchstens \(r(r+1)/2\) Dimensionen; die Ergänzung von \(T(V)\) in \(U'\) trägt höchstens \(3(3-r)\) bei. Das ergibt bei \(r=2,3\) höchstens sechs. Also Rang eins: \(T(v)=\lambda(v)u_1\) und \(f'_v(u_1)=\lambda(v)c_1\) mit \(c_1\ne0\). Gleichheit in der Dimensionsbilanz \(1+3+3=7\) ergibt \(L'=Fc_1\oplus(V\otimes U_2)\) für ein Komplement \(U_2\) zu \(Fu_1\), mit \(f'_v(u)=v\otimes u\) auf \(U_2\).

**Hergeleitet, unter SAT.** Der Koszul-Operator \(H'\) auf diesen Quotienten hat Bildrang acht: zwei auf dem eindimensionalen linken Block \(Fu_1\), drei je Basisvektor von \(U_2\). In seiner Bildmenge kann \(z\otimes V\) für \(0\ne z\in L'\) nicht enthalten sein. Auf der \(c_1\)-Komponente verschwindet nach Wahl \(\lambda(v_1)=1,\lambda(v_2)=\lambda(v_3)=0\) die erste Ausgabekomponente. Auf \(V\otimes U_2\) ist die jeweilige Diagonalkoordinate null; legt man denselben Vektor \(z\) probeweise in jede Ausgabekomponente, muss jeder Koeffizient von \(z\) verschwinden. Daher kann \((P:A)/B\) nur in \(C\) liegen. Da der volle Koszul-Operator Rang \(h=13\) hat, ist sein Bildschnitt mit \(C^3\) fünfdimensional. Das ist genau das Bild des auf \(U_C^3\) eingeschränkten Operators: In einer Basis mit dritter Richtung \(w_0\) liefert dieser Rang drei in den ersten beiden Ausgabekomponenten zusammen und Rang zwei in der dritten. Die einzige Relation auf den ersten beiden Komponenten benutzt zwei unabhängige Funktionale auf \(C\). Wären sie abhängig, hätte eine nichtnullte Auswertungsrichtung modulo \(w_0\) ein Bild in einer festen Geraden von \(C\); die generischen reinen Kernvektoren hätten dann alle ihren zweiten Faktor in dieser Geraden (ihr erster Faktor verschwindet auf dieser festen Auswertungsrichtung generisch nicht). Das widerspricht der Definition \(c'=2\). Folglich enthält der Bildschnitt kein \(z\otimes V\) mit \(0\ne z\in C\). Nach SAT identifiziert er den einzigen möglichen Konduktor, also \((P:A)=B\). Kein allgemeiner Ausschluss folgt allein daraus.

## Ablage (Begleitchat)

Auftrag direkt im Chat. Reiner Prosabeweis, nicht gegengelesen. Von Hand geprüft ist nur die Zählung in §1: Aus B_w ∩ q_w B_w = 0 folgt 2 dim B_w ≤ m, also rk ≥ ⌈7/2⌉ = 4. Die Buchhaltung in §4 passt dazu: 25 − 11 = 14, mit 6 + 8 + 0 + 0 = 14.
