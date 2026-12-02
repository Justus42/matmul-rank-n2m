Außerhalb der Stufen, ungeprüft, kein Status. Gemini-App als unabhängiger Prüfer von K35 (Auftrag `gemini-pruefung-k35.md` vom Chat), Schritte 1–5 unverändert eingefügt.

Schritt 1 · Rahmen und Ableitung
Fehler: Nein (kein tragender Beweisfehler in Schritt 1; ein formaler Vorbehalt zur Nenner-Nichtnullheit in der unskalierten Schreibweise von Anhang A/B).
Fundstelle:
 * Schritt 1: skalierte Form a_i = (A_i + z·B_i)/(1 + z·B_0), b_i = B_i/(1 + z·B_0).
 * Anhang A (Moves) und Anhang B: allgemeine Form a_i(t) = (A_i(t) + z·B_i(t))/(A_0(t) + z·B_0(t)), b_i(t) = B_i(t)/(A_0(t) + z·B_0(t)) sowie die Ableitung auf dem Träger von h.
Nachgerechnet
1. Identität ∂_z a_i = c_i (beliebige Charakteristik)
Da A_i(t), B_i(t) im Konstantenkörper K liegen (unabhängig von z), gilt ∂_z A_i(t) = 0 und ∂_z B_i(t) = 0. Setze D(t) = A_0(t) + z·B_0(t) mit ∂_z D(t) = B_0(t).
Unter der Bedingung D(t) ≠ 0 in L = K(z) liefert die Quotientenregel:
 * ∂_z a_i(t) = (B_i(t)·D(t) − (A_i(t) + z·B_i(t))·B_0(t)) / D(t)^2
 * = (A_0(t)·B_i(t) + z·B_i(t)·B_0(t) − A_i(t)·B_0(t) − z·B_i(t)·B_0(t)) / D(t)^2
 * = (A_0(t)·B_i(t) − A_i(t)·B_0(t)) / D(t)^2.
Andererseits ist b_i(t) = B_i(t)/D(t), b_0(t) = B_0(t)/D(t) und damit:
 * c_i(t) = b_i(t) − a_i(t)·b_0(t)
 * = B_i(t)/D(t) − ((A_i(t) + z·B_i(t))/D(t)) · (B_0(t)/D(t))
 * = (B_i(t)·D(t) − (A_i(t) + z·B_i(t))·B_0(t)) / D(t)^2
 * = (A_0(t)·B_i(t) − A_i(t)·B_0(t)) / D(t)^2.
Damit gilt ∂_z a_i(t) = c_i(t) exakt in jeder Charakteristik (auch p = 2; es wird durch keine ganze Zahl dividiert). Für i = 0 gilt zudem a_0(t) = D(t)/D(t) = 1, also ∂_z a_0(t) = 0 = b_0(t) − 1·b_0(t) = c_0(t). Im skalierten Fall A_0(t) = 1 ist D(t) = 1 + z·B_0(t) als Polynom in K[z] mit konstantem Term 1 automatisch ungleich 0.
Vorbehalt zur unskalierten Form (Moves): Ist A_0(t) nicht auf 1 skaliert, gilt D(t) = A_0(t) + z·B_0(t) = 0 in K(z) genau dann, wenn A_0(t) = 0 und B_0(t) = 0. In diesem Fall wäre a_0(t) = 1 verletzt (und in Lean ergäbe 0/0 = 0, was ohne explizite Voraussetzung D(t) ≠ 0 unbemerkt durchrutschen könnte).
2. Wohldefiniertheit der koordinatenweisen Ableitung ∂_z auf L^r
Auf dem Polynomring K[z] ist die formale K-Derivation d/dz durch d/dz(Summe u_n·z^n) = Summe n·u_n·z^(n−1) in jeder Charakteristik eindeutig definiert und erfüllt die Produktregel. Für L = K(z) = Frac(K[z]) definiert man ∂_z(f/g) = (f'·g − f·g')/g^2 (g ≠ 0).
Unabhängigkeit von der Bruchdarstellung: Sei f_1/g_1 = f_2/g_2, also f_1·g_2 = f_2·g_1 in K[z] mit g_1, g_2 ≠ 0. Ableiten in K[z] ergibt:
 * f_1'·g_2 + f_1·g_2' = f_2'·g_1 + f_2·g_1'.
Multiplikation mit g_1·g_2 liefert:
 * f_1'·g_1·g_2^2 + (f_1·g_2)·g_1·g_2' = f_2'·g_1^2·g_2 + (f_2·g_1)·g_1'·g_2.
Ersetzen von f_1·g_2 = f_2·g_1 im zweiten Summanden links und umgekehrt rechts ergibt:
 * f_1'·g_1·g_2^2 + f_2·g_2'·g_1^2 = f_2'·g_1^2·g_2 + f_1·g_1'·g_2^2,
 * also (f_1'·g_1 − f_1·g_1')·g_2^2 = (f_2'·g_2 − f_2·g_2')·g_1^2.
Division durch g_1^2·g_2^2 ≠ 0 in L zeigt (f_1'·g_1 − f_1·g_1')/g_1^2 = (f_2'·g_2 − f_2·g_2')/g_2^2. Die K-Linearität und Produktregel übertragen sich standardmäßig auf L.
Da L^r über eine feste Standardbasis (Koordinaten t = 1, ..., r) verfügt, ist die koordinatenweise Abbildung ∂_z : L^r -> L^r, (∂_z v)(t) = ∂_z(v(t)), wohldefiniert, K-linear (nicht L-linear) und erfüllt die komponentenweise Produktregel ∂_z(u·v) = (∂_z u)·v + u·(∂_z v).
3. Rolle von ∂_z h beim Ableiten von h·F(1, a_1, a_2) = 0
Sei h ∈ J ⊆ L^r (mit Koordinaten h(t) ∈ L = K(z)) und h·F(1, a_1, a_2) = 0 in L^r. Wendet man ∂_z koordinatenweise auf diese Vektorgleichung an, erhält man für jedes t = 1, ..., r:
 * (∂_z h(t))·F(1, a_1(t), a_2(t)) + h(t)·∂_z(F(1, a_1(t), a_2(t))) = 0.
Der erste Summand (∂_z h(t))·F(1, a_1(t), a_2(t)) verschwindet auf jeder Koordinate t:
 * Fall t ∈ supp(h), also h(t) ≠ 0 in L: Da L ein Körper (nullteilerfrei) ist, folgt aus h(t)·F(1, a_1(t), a_2(t)) = 0 direkt F(1, a_1(t), a_2(t)) = 0, also (∂_z h(t))·0 = 0.
 * Fall t ∉ supp(h), also h(t) = 0 in L: Da h(t) die Nullfunktion in K(z) ist (nicht bloß eine Auswertung an einer einzelnen Stelle z_0), gilt ∂_z h(t) = ∂_z(0) = 0, also 0·F(1, a_1(t), a_2(t)) = 0.
Somit gilt generell supp(∂_z h) ⊆ supp(h) und (∂_z h)·F(1, a_1, a_2) = 0 identisch auf ganz L^r. Der Term ∂_z h fällt komplett aus der Rechnung heraus; insbesondere wird niemals benötigt, dass ∂_z h wieder in J liegt. Das ist äquivalent zu dem Weg in Anhang B, zunächst auf supp(h) durch h(t) zu kürzen, dort F(1, a_1(t), a_2(t)) = 0 nach z abzuleiten und anschließend wieder mit h(t) zu multiplizieren.
Skizze
 * Konstante Körper- und Basiserweiterung für D(t) ≠ 0 (bzw. A_0(t) = 1): Über einem kleinen endlichen Grundkörper k (etwa F_2 bei großem Rang r) muss es keine lineare Kombination der drei Zeilen von (A, B) geben, die alle r Terme gleichzeitig trifft; eine konstante Körpererweiterung K/k mit anschließendem GL_3(K)-Basiswechsel stellt jedoch (sofern kein Rang-1-Term identisch verschwindende alpha-Matrix hat) A_0(t) ≠ 0 für alle t sicher, wonach sich A_0(t) = 1 skalieren lässt. Da K konstant ist, bleibt ∂_z auf K trivial und die obige Rechnung unverändert gültig.
Nicht geprüft
 * Die konkrete Lean-Implementierung von Moves, J, π, K', Θ und der Zerlegung L^r = K' ⊕ Θ(J^3) (liegt nicht als Code vor, nur als Zusammenfassung in Anhang A), insbesondere ob A_0(t) + z·B_0(t) ≠ 0 (bzw. A_0(t) = 1) dort als explizite Hypothese erzwungen wird.
 * Schritte 2 bis 5 (folgen nach deinem „OK“).
Warte auf dein OK für Schritt 2.


---

Schritt 2 · Kernschritt
Fehler: Nein (der Kernschritt ist algebraisch vollständig und gilt in jeder Charakteristik, auch wenn p | q).
Fundstelle:
 * Auftrag Schritt 2 sowie Anhang B, Abschnitt „Beweis“ (von der Definition von j_i bis zum Schluss j = 0; dort fehlen im Rohtext lediglich die eingefügten Formel-Tokens für q − 1 ≤ D − 1, J^3, J^3_0, hP_D ⊆ S ⊆ K', Z und K' ∩ Z = 0, die inhaltlich aber alle schließen).
Nachgerechnet
Voraussetzung in Schritt 2: F(X_0, X_1, X_2) = Summe_{e_0 + e_1 + e_2 = q} f_e · X_0^{e_0} X_1^{e_1} X_2^{e_2} ist ein homogenes Polynom vom Grad q mit 1 ≤ q ≤ D und Koeffizienten f_e ∈ L = K(z), das h · F(1, a_1, a_2) = 0 in L^r erfüllt; außerdem gilt h · P_{D-1} ⊆ J. (Die Minimalität von q wird in Schritt 2 noch nicht benötigt.)
1. Zugehörigkeit j ∈ J^3
Setze j_i = h · (∂_i F)(1, a_1, a_2) für i ∈ {0, 1, 2}. Für jedes Monom M = X_0^{e_0} X_1^{e_1} X_2^{e_2} mit e_0 + e_1 + e_2 = q gilt ausgewertet an (1, a_1, a_2):
 * i = 0: (∂_0 M)(1, a_1, a_2) = e_0 · a_1^{e_1} a_2^{e_2}. Ist e_0 = 0, fällt der Term weg; ist e_0 ≥ 1, gilt e_1 + e_2 = q − e_0 ≤ q − 1 ≤ D − 1.
 * i = 1: (∂_1 M)(1, a_1, a_2) = e_1 · a_1^{e_1 − 1} a_2^{e_2}. Ist e_1 = 0, fällt der Term weg; ist e_1 ≥ 1, gilt (e_1 − 1) + e_2 = q − e_0 − 1 ≤ q − 1 ≤ D − 1.
 * i = 2: analog e_1 + (e_2 − 1) ≤ q − 1 ≤ D − 1 für e_2 ≥ 1.
In jeder Charakteristik (auch wenn einzelne e_i mod p verschwinden, was Terme nur streicht) liegt (∂i F)(1, a_1, a_2) damit in P{q-1} ⊆ P_{D-1} (da 0 ≤ q − 1 ≤ D − 1). Wegen h · P_{D-1} ⊆ J folgt j_i ∈ J für i = 0, 1, 2, also j = (j_0, j_1, j_2) ∈ J^3.
2. Euler-Identität und σ(j) = 0 (inkl. Fall p | q)
Für jedes Monom M = X_0^{e_0} X_1^{e_1} X_2^{e_2} vom Gesamtgrad q gilt im Polynomring L[X_0, X_1, X_2]:
 * X_0 · ∂_0 M + X_1 · ∂_1 M + X_2 · ∂_2 M = (e_0 + e_1 + e_2) · M = q · M.
Per Linearität gilt X_0 · ∂_0 F + X_1 · ∂_1 F + X_2 · ∂_2 F = q · F über jedem kommutativen Ring. Einsetzen von (1, a_1, a_2) und Multiplikation mit h liefert (mit a_0 = 1):
 * σ(j) = a_0·j_0 + a_1·j_1 + a_2·j_2 = h · (q · F(1, a_1, a_2)) = q · (h · F(1, a_1, a_2)) = q · 0 = 0.
Dies gilt auch bei p | q: Dann ist q = 0 in L und die Euler-Identität liefert σ(j) = 0 sogar identisch, ohne h·F = 0 an dieser Stelle zu brauchen. Nirgends wird durch q dividiert. Also ist stets j ∈ ker σ = J^3_0.
3. Ableiten nach z in ganz L^r
Für jede Koordinate t ∈ {1, ..., r} liefert die Produkt- und Potenzregel für die Derivation ∂_z auf L (∂_z(u^n) = n · u^{n-1} · ∂_z u folgt per Induktion über n ≥ 0 rein aus der Produktregel, charakteristikfrei):
 * ∂_z(f_e · a_1^{e_1} a_2^{e_2}) = (∂_z f_e) · a_1^{e_1} a_2^{e_2} + f_e · e_1 a_1^{e_1 - 1} (∂_z a_1) a_2^{e_2} + f_e · a_1^{e_1} e_2 a_2^{e_2 - 1} (∂_z a_2).
Summiert über alle e mit e_0 + e_1 + e_2 = q ergibt sich mit ∂_z a_i = c_i (Schritt 1) und der Koeffizientenableitung Ḟ(X) = Summe_e (∂_z f_e) · X^e:
 * ∂_z(F(1, a_1, a_2)) = Ḟ(1, a_1, a_2) + c_1 · (∂_1 F)(1, a_1, a_2) + c_2 · (∂_2 F)(1, a_1, a_2).
Andererseits gilt auf ganz L^r wegen h · F(1, a_1, a_2) = 0 und (∂_z h) · F(1, a_1, a_2) = 0 (Schritt 1, sowohl auf als auch außerhalb von supp(h)):
 * 0 = ∂_z(h · F(1, a_1, a_2)) = (∂_z h) · F(1, a_1, a_2) + h · ∂_z(F(1, a_1, a_2)) = h · ∂_z(F(1, a_1, a_2)).
Einsetzen der Kettenregel liefert die globale Vektorgleichung in L^r (nicht nur auf supp(h)):
 * h · Ḟ(1, a_1, a_2) + c_1 j_1 + c_2 j_2 = 0.
4. Identifikation mit Θ(j) und Schluss j = 0
Wegen j ∈ J^3_0 gilt j_0 + a_1 j_1 + a_2 j_2 = 0, also j_0 = −a_1 j_1 − a_2 j_2. Damit folgt aus der Definition von Θ (Anhang A):
 * Θ(j) = b_0 j_0 + b_1 j_1 + b_2 j_2 = (b_1 − a_1 b_0) j_1 + (b_2 − a_2 b_0) j_2 = c_1 j_1 + c_2 j_2.
Zusammen mit Punkt 3 erhält man in L^r:
 * Θ(j) = c_1 j_1 + c_2 j_2 = −h · Ḟ(1, a_1, a_2).
Prüfung der beiden Unterräume:
 * Linke Seite: j ∈ J^3_0 ⇒ Θ(j) ∈ Θ(J^3_0) = Z.
 * Rechte Seite: Da ∂z(f_e) ∈ L, ist Ḟ(1, a_1, a_2) eine L-Linearkombination von Monomen a_1^{e_1} a_2^{e_2} mit e_1 + e_2 ≤ q ≤ D, liegt also in P_q ⊆ P_D. Da D ≥ q ≥ 1 gilt, lässt sich jedes Monom a_1^u a_2^v mit u + v ≤ D faktorisieren als 1·1 (für u = v = 0), (a_1^{u-1} a_2^v)·a_1 (für u ≥ 1) oder (a_1^u a_2^{v-1})·a_2 (für v ≥ 1). Also ist P_D = P{D-1} · P_1 (als L-Erzeugnis) und damit:
   * −h · Ḟ(1, a_1, a_2) ∈ h · P_D = (h · P_{D-1}) · P_1 ⊆ J · P_1 = S ⊆ K'.
Damit liegt Θ(j) in K' ∩ Z. Mit K' ∩ Z = 0 folgt Θ(j) = 0, und aus der Injektivität von Θ auf J^3 (also insbesondere auf J^3_0) folgt j = 0, d. h. j_0 = j_1 = j_2 = 0. Alle Schritte gelten unverändert für p | q.
Skizze
 * Keine eigenen Beweislücken in Schritt 2; der einzige Randfall D = 0 tritt hier gar nicht auf, weil 1 ≤ q ≤ D vorausgesetzt ist (für D = 0 ist dim(h·P_0) = dim(L·h) = 1 = (2 über 2) unmittelbar aus h ≠ 0 klar).
Nicht geprüft
 * Die aus Anhang A übernommenen Voraussetzungen S ⊆ K', L^r = K' ⊕ Θ(J^3) (woraus K' ∩ Z = 0 folgt) und die Injektivität von Θ auf J^3 in jeder Charakteristik (insbesondere ob ihre Lean-Beweise wirklich charakteristikfrei, ohne Division durch 2, auskommen).
 * Schritte 3 bis 5 (folgen nach deinem „OK“).
Warte auf dein OK für Schritt 3.


---

Schritt 3 · Abstieg
Fehler: Nein (kein tragender Beweisfehler; eine kleine formale Ungenauigkeit in Anhang B beim Randfall q = 1, die sich sofort beheben lässt).
Fundstelle:
 * Auftrag Schritt 3.
 * Anhang B, Ende von „Beweis“ (Wahl eines „minimalen positiven Grades q“ und Abschluss bei ∂_i F ≠ 0) sowie Abschnitt „Behandlung positiver Charakteristik“.
Nachgerechnet
1. Übergang nichthomogen ↔ homogen (und Ausschluss von Grad 0)
Behauptet ist die L-lineare Unabhängigkeit der (D+2 über 2) Vektoren h · a_1^i a_2^j mit i + j ≤ D. Angenommen, sie sind über L linear abhängig. Dann existiert ein nichtnulles Polynom f(X_1, X_2) = Summe_{i+j ≤ D} c_{i,j} X_1^i X_2^j ∈ L[X_1, X_2] mit h · f(a_1, a_2) = 0 in L^r.
Prüfung der Homogenisierung: Für jedes feste q ≥ 0 ist die Dehomogenisierung
 * φ_q : L[X_0, X_1, X_2]q -> L[X_1, X_2]{≤ q}, F(X_0, X_1, X_2) ↦ F(1, X_1, X_2)
ein L-Vektorraumisomorphismus. Denn die Exponentenabbildung (e_0, e_1, e_2) ↦ (e_1, e_2) mit Umkehrung (i, j) ↦ (q − i − j, i, j) ist eine Bijektion zwischen {(e_0, e_1, e_2) ∈ N_0^3 : e_0 + e_1 + e_2 = q} und {(i, j) ∈ N_0^2 : i + j ≤ q}. Insbesondere können sich beim Einsetzen von X_0 = 1 keine verschiedenen Monome gegenseitig auslöschen, und es gilt für homogenes F vom Grad q exakt:
 * F ≠ 0 genau dann, wenn F(1, X_1, X_2) ≠ 0.
Zum Grad 0: Ist F ∈ L[X_0, X_1, X_2]_0 mit F ≠ 0, so ist F = c ∈ L \ {0} konstant. Dann bedeutet h · F(1, a_1, a_2) = 0 schlicht c · h = 0 in L^r. Da c ≠ 0 im Körper L invertierbar ist, folgt h = 0 im Widerspruch zur Voraussetzung h ≠ 0.
Damit existiert mindestens ein q ∈ {1, ..., D} und ein nichtnulles homogenes F ∈ L[X_0, X_1, X_2]q mit h · F(1, a_1, a_2) = 0 (z. B. q = deg(f) ≥ 1 und F = X_0^q · f(X_1/X_0, X_2/X_0)). Wähle nun q ∈ {1, ..., D} minimal mit dieser Eigenschaft (dieses q ist zugleich der minimale Gesamtgrad aller nichtnullen f ∈ L[X_1, X_2]{≤ D} mit h · f(a_1, a_2) = 0). Der Übergang von nichthomogen zu homogen ist vollständig korrekt.
2. Fall: mindestens ein ∂_i F ≠ 0 (inkl. Randfall q = 1)
Aus Schritt 2 gilt für alle i ∈ {0, 1, 2}:
 * h · (∂_i F)(1, a_1, a_2) = j_i = 0.
Sei ∂_i F ≠ 0 für ein i ∈ {0, 1, 2}. Dann ist ∂_i F ein nichtnulles homogenes Polynom vom Grad q − 1 mit Koeffizienten in L.
 * Fall q ≥ 2: Dann ist 1 ≤ q − 1 < q ≤ D, und ∂_i F liefert eine nichttriviale homogene Relation kleineren positiven Grades über L — Widerspruch zur Minimalität von q.
 * Fall q = 1: Dann ist F = c_0 X_0 + c_1 X_1 + c_2 X_2 mit (c_0, c_1, c_2) ≠ (0, 0, 0), also ∂_i F = c_i ∈ L \ {0} für das gewählte i. Aus h · (∂_i F)(1, a_1, a_2) = 0 folgt c_i · h = 0 und damit h = 0, im Widerspruch zu h ≠ 0.
Kleine formale Ungenauigkeit in Anhang B: Der Text wählt q minimal unter Relationen positiven Grades und schreibt dann pauschal, ∂_i F ≠ 0 widerspreche der Minimalität von q. Bei q = 1 hat ∂_i F aber Grad 0 (nicht positiv), widerspricht also streng genommen nicht der Minimalität unter Relationen positiven Grades, sondern direkt h ≠ 0. Behebung: entweder q ≥ 0 minimal wählen (mit sofortigem Ausschluss q = 0 via h ≠ 0) oder den Fall q = 1 explizit gesondert notieren.
3. Fall: alle ∂_i F = 0 (Charakteristik p > 0) und Ziehen der p-ten Wurzel
Schreibe F = Summe_{e_0+e_1+e_2 = q} f_e · X_0^{e_0} X_1^{e_1} X_2^{e_2} mit f_e ∈ L. Da die Monome in L[X_0, X_1, X_2] linear unabhängig sind, gilt ∂_i F = 0 für alle i ∈ {0, 1, 2} genau dann, wenn für jedes e mit f_e ≠ 0 gilt: e_0 · 1_L = e_1 · 1_L = e_2 · 1_L = 0 in L.
 * In Charakteristik 0 folgt e_0 = e_1 = e_2 = 0 für alle Monome mit f_e ≠ 0, also q = 0 — unmöglich wegen q ≥ 1.
 * In Charakteristik p > 0 (p prim) folgt p | e_0, p | e_1 und p | e_2 für jedes e mit f_e ≠ 0. Da F ≠ 0, existiert ein solches e, und somit gilt p | (e_0 + e_1 + e_2) = q. Insbesondere ist q ≥ p ≥ 2 und q' := q/p eine ganze Zahl mit 1 ≤ q' < q.
Setze e = p · d mit d = (d_0, d_1, d_2) und d_0 + d_1 + d_2 = q'. Dann hat F die Form:
 * F(X_0, X_1, X_2) = Summe_d f_{p·d} · X_0^{p·d_0} X_1^{p·d_1} X_2^{p·d_2}.
Wurzelziehen und Koeffizienten außerhalb von L:
Da L = K(z) in Charakteristik p > 0 niemals perfekt ist (z. B. hat z selbst keine p-te Wurzel in K(z)), liegen die p-ten Wurzeln der Koeffizienten f_{p·d} im Allgemeinen nicht in L. Man geht deshalb zu einer Körpererweiterung M/L über, in der jedes f_{p·d} eine p-te Wurzel g_d ∈ M besitzt (g_d^p = f_{p·d}). Definiere in M[X_0, X_1, X_2]:
 * G(X_0, X_1, X_2) = Summe_d g_d · X_0^{d_0} X_1^{d_1} X_2^{d_2}.
Dann ist G ≠ 0 (denn mindestens ein f_{p·d} ≠ 0, also g_d ≠ 0) und homogen vom Grad q' = q/p mit 1 ≤ q' < q. Weil die Abbildung x ↦ x^p in Charakteristik p ein Ringhomomorphismus auf M[X_0, X_1, X_2] ist (alle gemischten Binomialkoeffizienten (p über k) für 0 < k < p sind durch p teilbar), gilt exakt:
 * G(X_0, X_1, X_2)^p = Summe_d g_d^p · (X_0^{d_0} X_1^{d_1} X_2^{d_2})^p = Summe_d f_{p·d} · X_0^{p·d_0} X_1^{p·d_1} X_2^{p·d_2} = F(X_0, X_1, X_2).
Auswertung an (1, a_1(t), a_2(t)) ∈ L^3 ⊆ M^3 für beliebiges t ∈ supp(h): Aus h(t) · F(1, a_1(t), a_2(t)) = 0 und h(t) ≠ 0 folgt F(1, a_1(t), a_2(t)) = 0, also
 * (G(1, a_1(t), a_2(t)))^p = 0 in M.
Da M ein Körper (also nullteilerfrei) ist, erzwingt x^p = 0 stets x = 0, somit G(1, a_1(t), a_2(t)) = 0 für alle t ∈ supp(h). Multiplikation mit h(t) ergibt auf ganz {1, ..., r}:
 * h(t) · G(1, a_1(t), a_2(t)) = 0 in M.
4. Abstieg von M zurück nach L (Warum Koeffizienten außerhalb von L erlaubt sind)
Dass G Koeffizienten in M \ L haben darf, ist völlig unkritisch, weil G nicht erneut nach z abgeleitet wird (eine Fortsetzung von ∂_z auf M existiert in der Tat im Allgemeinen nicht, da ∂_z(z^{1/p}) in Charakteristik p zu 1 = ∂_z((z^{1/p})^p) = p · (z^{1/p})^{p-1} · ∂_z(z^{1/p}) = 0 führen würde). Stattdessen wird nur ein lineares Gleichungssystem über L gelöst:
Betrachte die Matrix A ∈ L^{r × N} (mit N = (q'+2 über 2)), deren Spalten die Vektoren v_d = h · a_1^{d_1} a_2^{d_2} ∈ L^r für d_0 + d_1 + d_2 = q' sind. Alle Einträge von A liegen in L. Die Gleichung h · G(1, a_1, a_2) = 0 in M^r bedeutet A · g = 0 für den Nichtnull-Vektor g = (g_d) ∈ M^N.
Direkter Abstieg über eine L-Basis (äquivalent zur Ranginvarianz rank_L(A) = rank_M(A)): Wähle eine L-Basis {e_α} des endlichdimensionalen L-Unterraums V = L-Span{g_d} ⊆ M und schreibe g_d = Summe_α c_{d,α} · e_α mit c_{d,α} ∈ L. Da g ≠ 0, existiert ein Indexpaar (d*, α*) mit c_{d*,α*} ≠ 0. Für jedes t ∈ {1, ..., r} gilt:
 * 0 = Summe_d A_{t,d} g_d = Summe_α (Summe_d A_{t,d} c_{d,α}) · e_α.
Wegen der L-linearen Unabhängigkeit der e_α und Summe_d A_{t,d} c_{d,α} ∈ L verschwindet jeder Koeffizient einzeln, insbesondere für α = α*:
 * Summe_d A_{t,d} c_{d,α*} = 0 für alle t = 1, ..., r.
Damit ist H(X_0, X_1, X_2) := Summe_d c_{d,α*} X_0^{d_0} X_1^{d_1} X_2^{d_2} ∈ L[X_0, X_1, X_2]{q'} ein nichtnulles (da c{d*,α*} ≠ 0) homogenes Polynom vom Grad q' = q/p mit 1 ≤ q' < q und Koeffizienten in L, das h · H(1, a_1, a_2) = 0 in L^r erfüllt. Widerspruch zur Minimalität von q!
5. Abschluss der Dimensionsaussage
Folglich existiert keine nichttriviale Relation h · f(a_1, a_2) = 0 vom Grad ≤ D über L. Die (D+2 über 2) Vektoren h · a_1^i a_2^j (i + j ≤ D) sind also über L linear unabhängig und erzeugen per Definition h · P_D, womit dim_L(h · P_D) = (D+2 über 2) bewiesen ist.
Skizze
 * Existenz der Erweiterung M/L: Sie folgt wahlweise aus der Existenz eines algebraischen Abschlusses L̄ von L (in Mathlib AlgebraicClosure L) oder ohne Auswahlaxiom durch endlich viele sukzessive Erweiterungen L = M_0 ⊆ M_1 ⊆ ... ⊆ M_s = M, wobei man jeweils einen irreduziblen Faktor von T^p − f_k über M_{k-1} herausquotientiert (eine Nullstelle genügt, da über M_k dann T^p − f_k = (T − g_k)^p gilt).
 * Randfall D = 0: Bei D = 0 ist (0+2 über 2) = 1 = dim_L(L·h) bereits wegen h ≠ 0 richtig, solange P_{-1} als {0} vereinbart wird.
Nicht geprüft
 * Schritte 4 und 5 (folgen nach deinem „OK“).
Warte auf dein OK für Schritt 4.


---

Schritt 4 · Folgerungen (K36 und K37)
Fehler: Nein (kein mathematischer Fehler; ein rein notationaler Mangel in der Vorlage: das Symbol n in K36 ist in Anhang A nicht definiert, inhaltlich handelt es sich eindeutig um n = dim H).
Fundstelle:
 * Auftrag Schritt 4 (Aussagen K36 und K37) sowie Anhang A (Definitionen von J, P_D, S, H, L_j, V_0, V_1).
Nachgerechnet
1. Inklusionskette für h ∈ L_j (j ≥ 0)
Nach Anhang A gelten H = {v ∈ J : a_1 v, a_2 v ∈ J}, L_0 = H, L_j = {h ∈ H : h · P_j ⊆ H} und S = J · P_1 = J + a_1 J + a_2 J (als L-Unterraum von K'). Für beliebiges j ≥ 0 sei h ∈ L_j mit h ≠ 0.
 * Stufe j (in H): Nach Definition von L_j gilt unmittelbar h · P_j ⊆ H (insbesondere für j = 0 ist h · P_0 = L · h ⊆ H). Da H ⊆ J, ist insbesondere h ∈ J.
 * Stufe j + 1 (in J): Jedes erzeugende Monom von h · P_{j+1} hat die Form h · a_1^u a_2^v mit u, v ≥ 0 und u + v ≤ j + 1.
   * Fall u + v ≤ j: Dann liegt h · a_1^u a_2^v in h · P_j ⊆ H ⊆ J.
   * Fall u + v = j + 1: Wegen j ≥ 0 ist u + v ≥ 1, also u ≥ 1 oder v ≥ 1. Bei u ≥ 1 schreibt man h · a_1^u a_2^v = a_1 · (h · a_1^{u-1} a_2^v); wegen (u − 1) + v = j liegt w := h · a_1^{u-1} a_2^v in h · P_j ⊆ H, und die Definition von H ergibt a_1 · w ∈ J. Analog folgt bei v ≥ 1 mit w' := h · a_1^u a_2^{v-1} ∈ H sofort a_2 · w' ∈ J.
   * Da J ein L-Unterraum ist, folgt h · P_{j+1} ⊆ J.
 * Stufe j + 2 (in S): Analog für jedes Monom h · a_1^u a_2^v mit u + v ≤ j + 2:
   * Bei u + v ≤ j + 1 liegt es in h · P_{j+1} ⊆ J ⊆ S (da 1 ∈ P_1).
   * Bei u + v = j + 2 ≥ 2 ist u ≥ 1 oder v ≥ 1; damit ist es von der Form a_1 · w mit w ∈ h · P_{j+1} ⊆ J (also in a_1 J ⊆ S) oder a_2 · w' mit w' ∈ h · P_{j+1} ⊆ J (also in a_2 J ⊆ S).
   * Da S ein L-Unterraum ist, folgt h · P_{j+2} ⊆ S.
2. Beweis von K36
Da h ∈ J, h ≠ 0 und h · P_{j+1} ⊆ J gelten, sind die Voraussetzungen von K35 mit D = j + 2 (also D − 1 = j + 1 ≥ 1) erfüllt. K35 liefert:
 * Die (j+4 über 2) Vektoren {h · a_1^u a_2^v : u, v ≥ 0, u + v ≤ j + 2} sind über L linear unabhängig.
Daraus folgt für jedes k ∈ {0, 1, ..., j + 2}, dass auch die Teilfamilie {h · a_1^u a_2^v : u + v ≤ k} über L linear unabhängig ist und h · P_k erzeugt. Die Anzahl dieser Paare (u, v) mit u + v ≤ k ist Summe_{d=0}^k (d + 1) = (k+1)(k+2)/2 = (k+2 über 2), also gilt dim_L(h · P_k) = (k+2 über 2).
Aus den drei Inklusionen von Punkt 1 ergeben sich direkt alle drei Ungleichungen von K36 (in jeder Charakteristik):
 * k = j: h · P_j ⊆ H ⇒ dim_L H ≥ dim_L(h · P_j) = (j+2 über 2).
 * k = j + 1: h · P_{j+1} ⊆ J ⇒ m = dim_L J ≥ dim_L(h · P_{j+1}) = (j+3 über 2).
 * k = j + 2: h · P_{j+2} ⊆ S ⇒ dim_L S ≥ dim_L(h · P_{j+2}) = (j+4 über 2).
Plausibilitätsprobe für kleine j:
 * j = 0 (H ≠ 0): dim H ≥ (2 über 2) = 1, m ≥ (3 über 2) = 3, dim S ≥ (4 über 2) = 6.
 * j = 1 (V_0 = L_1 ≠ 0): dim H ≥ (3 über 2) = 3, m ≥ (4 über 2) = 6, dim S ≥ (5 über 2) = 10.
 * j = 2 (V_1 = L_2 ≠ 0): dim H ≥ (4 über 2) = 6, m ≥ (5 über 2) = 10, dim S ≥ (6 über 2) = 15.
3. Beweis von K37 (m ≤ 9 ⇒ V_1 = 0)
Nach Anhang A ist V_1 = L_2. Angenommen V_1 ≠ 0, also L_2 ≠ 0. Dann liefert K36 für j = 2 unmittelbar:
 * m ≥ (2 + 3 über 2) = (5 über 2) = 5·4 / 2 = 10.
Per Kontraposition folgt: Aus m ≤ 9 ergibt sich V_1 = 0.
Skizze
 * Notationslücke in Anhang A: Das Symbol n aus K36 taucht in Anhang A nicht auf; für eine in sich geschlossene Fassung sollte explizit n := dim H ergänzt werden.
 * Bewegter Rahmen vs. Spezialisierung z = 0: K36 und K37 gelten wie K35 im bewegten Rahmen über L = K(z) (unter der Voraussetzung dim_L J = m und der Zerlegung aus Anhang A). Eine punktweise Rückspezialisierung auf z = 0 über dem Grundkörper würde V_1(0) = 0 wegen der oberen Halbstetigkeit von Kerndimensionen nicht automatisch erzwingen — für die Rangschranke im bewegten Rahmen wird das aber auch nicht benötigt.
Nicht geprüft
 * Weiterverwendung von K36 und K37 im eigentlichen Rangbeweis für ⟨3,2,9⟩ (nicht Teil dieser Vorlage).
 * Schritt 5 (Fazit, folgt nach deinem „OK“).
Warte auf dein OK für Schritt 5.


---

Schritt 5 · Fazit
Fehler: Nein — K35 sowie die Folgerungen K36 und K37 sind mathematisch tragfähig und gelten charakteristikfrei, auch für p | q und in Charakteristik 2. Vollständig nachgerechnet und schlüssig sind die Ableitung ∂_z a_i = c_i, der Kernschritt Θ(j) = −h·Ḟ(a) ∈ K' ∩ Z = 0, der Abstieg über partielle Ableitungen bzw. p-te Wurzel mit Rückkehr nach L per Ranginvarianz sowie die Dimensionsabschätzungen in K36 und K37. Vor einer Lean-Übertragung sollten lediglich drei formale Kleinigkeiten präzisiert werden: die Voraussetzung A_0(t) + z·B_0(t) ≠ 0 im unskalierten Moves-Rahmen, der Randfall q = 1 beim Abstieg (direkter Widerspruch zu h ≠ 0 statt zur Minimalität positiven Grades) und die fehlende Definition n = dim H in Anhang A. Nicht geprüft wurden die als vorhanden vorausgesetzten Lean-Bausteine (insbesondere charakteristikfreie Beweise von S ⊆ K', L^r = K' ⊕ Θ(J^3) und der Injektivität von Θ) sowie die nachgelagerte Einbindung von K37 in den Rangbeweis für ⟨3,2,9⟩. Vorbehaltlich dieser externen Bausteine ist der Beweis von K35 samt K36 und K37 vollständig und formalisierungsreif.
