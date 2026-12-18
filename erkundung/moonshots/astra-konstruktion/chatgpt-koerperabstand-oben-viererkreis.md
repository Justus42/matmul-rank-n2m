Außerhalb der Stufen, ungeprüft, kein Status.

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| Über \(\mathbb F_q\): \(R(\langle4,2,q^7\rangle)\le 6q^7+11q^6\). Die Grenzsteigung ist höchstens \(6+11/q\). | hergeleitet, §1 | Unabhängige Gegenlesung der Termzählung; kein Anspruch auf Katalogbestwert. |
| Bei Auswertung auf gemeinsamen projektiven Punkten kosten \(|S_k\cap T_i|\) gemeinsame Punkte mindestens \(\left\lceil (|S_k\cap T_i|-1)/q\right\rceil\) Reparaturterme (trivial mindestens null). | hergeleitet, §2 | Die gemeinsame Identifikation über Auswertung muss für die betreffende Variante vorliegen. |
| Selbst für getrennte projektive Punktmengen gilt im definierten Sechsgruppenmodell \(t\ge \frac{q-201}{50q^2}m-(4+\frac1{50q})(q^3+q^2+q+1)\). Insbesondere kosten dichte Blöcke nachträglich \(\Omega(m/q)\). | hergeleitet, §§3–4 | Unabhängige Prüfung der Normierung und des Rangs im Viererkreis. |
| Eine Obergrenze \(6+O(q^{-2})\) bleibt offen. | offen, §5 | Ein Verfahren außerhalb des Modells oder in dessen nicht ausgeschlossener Breitenzone. |

# Körperabstand von oben: Gitterkonstruktion und Viererkreis-Hürde

**übernommen (Quelle).** Autor: OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Lesestand für Astra: [Repo-Commit 8a14512284c31d9388c370782c572a0fa480a329, §§1–2](https://github.com/Justus42/matmul-rank-n2m/blob/8a14512284c31d9388c370782c572a0fa480a329/erkundung/moonshots/openrouter/astra-steigung-n2m.md). Dies ist die zusammengefasste Folgenotiz aus dem Chat vom 18.12.2026; keine Repo-Änderung, kein Lean, keine externe Gegenlesung.

**übernommen (Quelle).** Astras Produktregel schreibt \(AB\) als Differenz aus Ableitung von \(af_k\) und Multiplikation von Ableitungen mit \(a\). Bei voller homogener Interpolation in acht Variablen ist der Preis \(6+14/(d+1)\). Über \(\mathbb F_q\) ist \(d=q-1\) zulässig: Dehomogenisieren zeigt, dass ein Polynom vom Grad höchstens \(q\), das auf dem affinen Gitter verschwindet, nur eine Linearkombination der \(x_j^q-x_j\) sein kann. Das Verschwinden auf der projektiven Hyperebene im Unendlichen setzt alle sieben Koeffizienten gleich null. Die Konstruktion unten rekonstruiert stattdessen nur die benötigte Ausgabe.

## 1. Exaktes Gitterverfahren

**hergeleitet.** Setze \(F=\mathbb F_q\), normiere \(X_{00}=1\), und bezeichne die anderen sieben Indizes mit \(j\). Schreibe \(c_0=A_{00}\), \(c_j=A_j\) und \(a=c_0+\sum_j c_j x_j\). Jede rechte Zeile ist ein Polynom \(f_k\) in den sieben \(x_j\), mit Einzelgraden \(<q\), also in einem Spaltenraum der Dimension \(m=q^7\). Punktauswertung auf \(F^7\) ist ein Isomorphismus; dies folgt durch die eindimensionale Wurzelschranke und Induktion über die sieben Variablen.

**hergeleitet.** Mit \(\mathcal E=\sum_j x_j\partial_j\) und beliebigem ganzzahligen \(d\ge 7(q-1)\) setze
\[
D_i^{(d)}f=\sum_{k:(i,k)\ne(0,0)}\partial_{ik} f_k+
\mathbf 1_{i=0}(d-\mathcal E)f_0.
\]
Dann ist \(D_i^{(d+1)}(af)-aD_i^{(d)}f=A_{i0}f_0+A_{i1}f_1\) formal exakt. Für den Pivot verwendet man \(a-\mathcal E a=c_0\); die übrigen Ableitungen geben die jeweiligen \(c_j\). Der Ausdruck gilt auch in kleiner Charakteristik.

**hergeleitet.** Berechne \(af_k\) zuerst nur als Gitterwerte (zwei Produkte je Punkt). Interpoliere in den Raum der Einzelgrade \(<q\). Ist \(U_{jk}=[x_j^{q-1}]f_k\), dann lautet der interpolierte Repräsentant
\[
g_k=af_k-\sum_j c_j(x_j^q-x_j)U_{jk}.
\]
Er hat die richtigen Einzelgrade und Gitterwerte. Berechne ferner \(aD_i^{(d)}f\) auf dem Gitter (vier Produkte je Punkt). Die auf dem Gitter berechnete Ausgabedifferenz \(D_i^{(d+1)}g-aD_i^{(d)}f\) weicht von der richtigen Ausgabe um
\[
\sum_{k:(i,k)\ne(0,0)}c_{ik}U_{(i,k),k}
-\mathbf 1_{i=0}\sum_j x_jc_jU_{j0}
\]
ab, denn \((x_j^q-x_j)'=-1\) und alle uneigentlichen Terme mit Faktor \(x_j^q-x_j\) verschwinden als Gitterwerte.

**gerechnet.** Für \(f_0\) sind sieben \(c_jU_{j0}\) nötig; die drei Nichtpivot-Ableitungen in Spalte null nutzen dieselben Produkte wie der Eulerterm. Für \(f_1\) gibt es nur vier \(c_{i1}U_{(i,1),1}\). Jedes \(U_{jk}\) hat \(q^6\) Koeffizienten. Also reichen \(6q^7+11q^6\) Produkte. Wiederholen desselben Breitenblocks und Behandlung eines beschränkten Rests gibt die Grenzsteigung \(6+11/q\) als Obergrenze.

## 2. Gemeinsame Punkte erzwingen Reparaturterme

**hergeleitet.** Angenommen, die erste Produktgruppe benutzt die \(m\) Auswertungskoordinaten \(S_k\) der Eingabezeile, und Beiträge der zweiten Gruppe sind in den Auswertungskoordinaten \(T_i\) der Ausgabezeile lokal. An gemeinsamen Punkten sind die Auswertungen von Ein- und Ausgabe dieselben linearen Funktionale auf dem Spaltenraum, bis auf von null verschiedene Skalierung. Wähle eine linke Matrix mit \(A_{ik}=1\). Jeder gemeinsame projektive Punkt außer dem Koordinatenpunkt zu \(A_{ik}\) verschwindet mit Wahrscheinlichkeit \(1/q\). Es gibt also eine Wahl, die mindestens \((|S_k\cap T_i|-1)/q\) gemeinsame Punkte abschaltet.

**hergeleitet.** Beschränke die einzige nichtnullte Eingabezeile \(k\) auf Werte, die in \(S_k\) nur an den abgeschalteten gemeinsamen Punkten getragen sind. Die erste Gruppe liefert null, denn alle ihre Werte werden mit null multipliziert. Die Ausgabe der zweiten Gruppe verschwindet auf diesen Koordinaten von \(T_i\). Die Sollausgabe hat dort vollen Rang, da \(A_{ik}=1\). Ein Reparaturtensor vom Rang \(t\) kann nach Fixieren von \(A\) höchstens Rang \(t\) liefern. Für \(S_k=T_i\) im affinen Vollgitter kann man direkt eine Faser mit \(q^6=m/q\) Punkten wählen. Beim dichten projektiven Format \(m=q^7\) erzwingt bereits die Größe von \(\mathbb P^7(F)\) einen großen Schnitt; §4 benötigt dagegen überhaupt keine gemeinsamen Punkte.

## 3. Exakte Modellannahmen und Rangrechnung

**hergeleitet.** Identifiziere die beiden Eingabespaltenräume und vier Ausgabezeilenräume mit einem gemeinsamen \(m\)-dimensionalen Raum. Das geprüfte Modell ist
\[
A_{ik}I=L_{ik}M_k(A)-N_i(A)R_{ik}+E_{ik}(A).
\tag{M}
\]
Die beiden \(M_k\) und vier \(N_i\) sind je in einer festen Basis diagonal, mit Diagonale von \(m\) linearen Formen in \(A\), die Punktauswertungen an je \(m\) verschiedenen projektiven Punkten in \(\mathbb P^7(F)\) sind. Die sechs Basen und alle Punktmengen dürfen verschieden sein. \(L_{ik},R_{ik}\) sind beliebige feste lineare Abbildungen. \(E\) ist ein zusätzlicher bilinearer Reparaturtensor vom Rang \(t\); jede seiner kontrahierten Blockmatrizen hat daher Rang \(\le t\), auch nach Körpererweiterung. Diese Modellform umfasst die zwei Eingabegruppen mit je \(m\) unabhängigen Auswertungen einer einzelnen Eingabezeile und vier Ausgabegruppen mit je \(m\) unabhängigen Ausgabevektoren in einer einzelnen Ausgabezeile. Sie umfasst keine Gruppen mit beliebig gemischten Eingabezeilen und Ausgabevektoren.

**hergeleitet.** Zur Orientierung: Falls ein gemeinsamer Pivot \(J\) die sechs Gruppen normiert (\(M_k(J)=N_i(J)=I\)), wähle einen \(2\times2\)-Ausschnitt, auf dessen vier Positionen \(J\) null ist. Am Pivot kann man \(R_{ik}\) durch \(L_{ik}\) ersetzen, bei Fehlerrang \(\le 2t\). Setze \(\delta_v(X)=XM_k(v)-N_i(v)X\) und bezeichne eine Kante des Ausschnitts durch \(e'\). Für eine andere Koordinatenrichtung \(v\) sind \(\delta_v(L)\) und \(\delta_{e'}(L)-I\) Fehler vom Rang \(\le 2t\). Die \(\delta\) kommutieren, da jede Triggerfamilie diagonal ist. Also ist \(\operatorname{rk}(\delta_v I)\le8t\): \(\delta_{e'}\delta_v L-\delta_v(\delta_{e'}L-I)=\delta_v I\). Auf dem Weg über die drei anderen Kanten teleskopiert dies zu \(\operatorname{rk}(M_k(e)-N_i(e))\le24t\) an der Zielkante \(e=(i,k)\). An dieser Kante ist \([L,M_k(e)]\) bis auf Rang \(\le26t\) die Identität. Auf jedem Eigenraum hat der Kommutator einen verschwindenden Diagonalblock. Der größte Eigenraum hat mindestens \(\lceil m/q\rceil\) Dimensionen. Das schließt die Normierungsvariante ohne gemeinsamen Punktsatz ab.

## 4. Projektive Normierung auch bei getrennten Punktmengen

**hergeleitet.** Fixiere einen \(2\times2\)-Ausschnitt, eine Zielkante \(e\), und den von den vier übrigen Koordinatenmatrizen erzeugten Raum \(B\). Wähle \(b,b'\) unabhängig gleichverteilt in \(B(F)\), setze \(c=e+b'\) und \(\lambda=b+\theta c\) mit \(\theta\in\mathbb F_{q^2}\setminus F\). Auf den anderen drei Kanten sind \(b,c,\lambda\) null; an der Zielkante sind ihre Einträge \(0,1,\theta\). Nenne \(Z\) die Summe der Anzahlen ausgefallener Punkte der vier benutzten Gruppen, d. h. \(b(P)=c(P)=0\), und \(H\) die Anzahl der Punkte mit \(b(P)=0\) in der Eingabegruppe der Zielkante.

**hergeleitet.** Ersetze in jeder Diagonale die ausgefallenen linearen Formen durch eine Form über der Hilfserweiterung mit Wert 1 bei \(\lambda\). Dies ist nur ein Beweisschritt, keine Konstruktion über dem Grundkörper. In (M) steigt der Fehler je Block und Richtung um höchstens die Summe der beiden betroffenen Ausfallzahlen, also auf höchstens \(t'=t+Z\). Skaliere anschließend jede Diagonale mit ihrem invertierbaren Wert bei \(\lambda\) auf \(I\) und absorbier die inverse Änderung in \(L,R\). Aus (M) bei \(\lambda\) folgt \(L-R=A_{ik}(\lambda)I-E_{ik}(\lambda)\). Einsetzen liefert für jede Richtung \(v\)
\[
\delta_v(L)=v_{ik}I-\lambda_{ik}N_i(v)+\widetilde E_{ik}(v),
\qquad \operatorname{rk}\widetilde E_{ik}(v)\le 2t'.
\]
Das Vorzeichen des Fehlers ist für die Schranke unerheblich.

**hergeleitet.** Entlang der drei anderen Kanten gilt \(\lambda_{ik}=0\) und \(c_{ik}=0\); verwende dort die Rechnung aus §3 mit \(v=c\) und der jeweils eigenen Koordinatenrichtung \(e'\). Der resultierende Fehler für \(M_k(c)-N_i(c)\) an der Zielkante ist höchstens \(24t'\). Auf der Zielkante gilt \(\delta_c L=I-\theta N_i(c)+\widetilde E\). Ersetze \(N_i(c)\) zweimal durch \(M_k(c)\), einmal im Kommutator, einmal rechts. Dann ist \([L,M_k(c)]\) gleich \(I-\theta M_k(c)\) bis auf Rang \(\le 2t'+2(24t')=50t'\).

**hergeleitet.** Für einen ursprünglichen Punkt mit \(b(P)\ne0\) ist der normierte Eigenwert \(\eta=c(P)/(b(P)+\theta c(P))\). Er ist durch \(c(P)/b(P)\in F\) bestimmt, nimmt in dieser Menge höchstens \(q\) Werte an, und keiner ist \(1/\theta\). Einer der entsprechenden Eigenräume besitzt mindestens \((m-H)/q\) Dimensionen. Der Kommutator hat dort einen Null-Diagonalblock, während \(I-\theta M_k(c)\) dort invertierbar ist. Daher gilt \(50(t+Z)\ge(m-H)/q\).

**gerechnet.** Sei \(P_3=q^3+q^2+q+1\). Außerhalb des projektiven 3-Raums \(\mathbb P(B^\perp)\) ist die Auswertung auf \(B\) surjektiv. Damit sind \(\Pr(b(P)=c(P)=0)=1/q^2\) und \(\Pr(b(P)=0)=1/q\). In jeder Punktmenge liegen höchstens \(P_3\) Punkte im 3-Raum. Also \(\mathbb E Z\le4m/q^2+4P_3\), \(\mathbb E H\le m/q+P_3\). Mitteln in \(t\ge (m-H)/(50q)-Z\) ergibt
\[
t\ \ge\ \frac{q-201}{50q^2}\,m-
\left(4+\frac1{50q}\right)P_3 .
\]
Insbesondere gilt \(t=\Omega(m/q)\) für \(q\to\infty\) und \(m/q^4\to\infty\), darunter \(m\asymp q^7\). Für kleine \(q\) oder \(m=O(q^4)\) kann diese Fassung leer sein.

## 5. Folgerung für die nächste Runde

**offen.** Die Verbesserung \(14/q\to11/q\) ist konstruktiv. Der Viererkreis ist dagegen eine Barriere gegen die Budgetform „sechs getrennt diagonal organisierte Gruppen zu je \(m\) Termen plus Reparatur“. Er ist keine Untergrenze für den Tensorrang, für Modelle mit überlappender Termzählung, für anders organisierte Gruppen oder für die Grenzsteigung selbst. Insbesondere widerlegt er kein Verfahren mit Zuschlag \(O(1/q^2)\).

**offen.** Gegenlesung in der Reihenfolge: (1) Euler-/Gitterkorrektur samt Wiederverwendung der drei Produkte; (2) Gleichung (M) und Fixieren von \(A\); (3) Rangkosten der künstlichen Normierung; (4) zweimalige Ersetzung auf der Zielkante und Eigenwert \(1/\theta\); (5) Erwartungsrechnung. Erst danach lohnt ein neuer Konstruktionsangriff. Der aussichtsreichste konkrete Wechsel ist, die beiden Eingabezeilen schon in der ersten Produktgruppe zu mischen, sodass \(M_k\) auf den beiden Spaltenräumen nicht mehr separat diagonalisiert. Bloß weitere Punktmengen oder projektive Karten in (M) auszuprobieren würde ich nicht fortsetzen.
