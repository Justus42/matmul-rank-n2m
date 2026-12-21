Außerhalb der Stufen, ungeprüft, kein Status.

# Binäres \(\langle3,2,19\rangle\): ein 93er-Profil ausgeschlossen

OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Repo nur gelesen.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Straffes Profil \((g,d,e,h_*,n)=(0,0,0,3,6)\) fällt: maximaler augmentierter Rang 20 statt 21. | hergeleitet / vollständig nachgerechnet | Auf den Rahmen-Eingängen von m19 und dem binären Abstieg von 13.5 |
| Für das andere Profil ist \((k_H,L)=(18,33)\) oder \((19,36)\); \(H_\lambda=H\) in guter Richtung. | hergeleitet | \((g,d,e,h_*,n)=(0,1,0,0,7)\) |
| Bei \(k_H=19\) kein linearer Annullator in \(S\), gemeinsamer erster Fehler höchstens eindimensional, \(R=0\). Bei \(u=2\) überträgt sich die binäre Lemma-B-Form auf acht Kanäle. | hergeleitet | Dasselbe Profil, nur \(k_H=19\) |
| 39 numerische Hilfstupel bleiben in diesem Filter. Kein Ausschluss von \(d=1\). | nachgerechnet | 22 mit \(k_H=18\), 17 mit \(k_H=19\); keine Brent-Zeugen |

## 1. Straffes Profil

**Übernommen.** `erkundung/char2-allgemein/chatgpt-m19-f2.md` §§1–3 liefert hier \(S=HP_2\) mit injektiver Quadrikauswertung, \(J=HP_1\oplus F\tau\), 21 Rang-zwei-Stellen, 21 unabhängige Syzygien und die Injektivität des gemischten kubischen Koeffizienten auf den drei \(\tau\)-Syzygien. Der notwendige augmentierte Zeilensatz steht dort in §3. Dies sind die Eingangshypothesen; der Lauf setzt keine voll binäre Darstellung der tatsächlichen sieben Punktkerne voraus.

**Hergeleitet (Abstieg).** Die Konstruktionen aus `erkundung/moonshots/3213-fanokern/chatgpt-3213-modulprofil-13-5-ausschluss.md` §2 und die Präzisierungen aus `opus-gegenlesung-binaerer-abstieg.md`, Punkte 2–4, hängen nur an den gerade genannten Null-Defekt-Eingängen, nicht an \(n=4\):
- In der ursprünglichen binären Basis (beide Faktoren binär) wird \(H\) durch Abbildungen \(T\) beschrieben, die auf jeder Rang-zwei-Stelle beide rechten Richtungen mit demselben Faktor auf die beiden linken Richtungen schicken. Auf \(Y_P\) müssen beide Werte in \(F P\) liegen. Das ist ein binäres lineares System, dessen Erweiterung den bewegten \(H\)-Raum liefert. Fehlerfreiheit für beide inneren Richtungen ist hierfür wesentlich.
- Schreibe \(Q_i(a)=a_i\tau\) mit \(Q\) H-wertig quadratisch. Der \(s^2\)-Koeffizient kommt aus dieser Gleichung, die \(st\)- und \(t^2\)-Koeffizienten aus den beiden Brent-Identitäten für den Lift. Dadurch wird auch \(J\) durch ein binäres lineares System beschrieben, mit polynomialer Gleichung \(Q^\eta(X)=X\ell(X)\) auf den Rang-zwei-Geraden und der entsprechenden linearen Gleichung an \(Y_P\). Die Auswertung identifiziert das Lösungssystem mit \(J\) (Injektivität über \(HP_2\)); die Eichungen \(Q_\nu=X\ell_\nu\) entsprechen \(HP_1\). Quotientendimension eins ⇒ ein binärer Vertreter außerhalb der Eichungen.
- Auf \(Y_P\) verwende die **binären** Kerne \(K_P\) der simultanen Nullbedingungen beider rechten Richtungen, nicht die möglicherweise größeren Kerne nach Einzelauswertung. Wegen der direkten Summe der tatsächlichen Punktkerne sind die \(K_P\) direkt. In einer angepassten Basis liegt \(Q_\nu\) für eine Richtung von \(K_P\) an den anderen sechs Punkten parallel zum jeweiligen Punkt; im Komplement parallel an allen sieben. Dies folgt, indem man die polynomialen \(Y_P\)-Gleichungen mit \(P\) kreuzt. Deren Koeffizienten liegen gerade in \(K_P\). Die Summe der binären Kerndimensionen darf im Lauf alles von null bis sechs sein.

**Hergeleitet (Vollständigkeit des Tests).** Eichung, Geraden- und Zeilenform sind wie im 13.5-Prüfer:
\[
 Q^\eta|_{\langle a,b\rangle}=X\ell(X),\qquad
 \big((a\times b)\otimes\eta\ ;\ b\ell(a)+\operatorname{bil}(Q^\eta)(b,a)\big).
\]
Die sechs H-Koordinaten und drei Liftspalten geben 21 Spalten. Erlaubte binäre \(\eta\) bilden auf jeder Geraden einen linearen Raum. Alle tatsächlichen Zeilen sind bis auf gemeinsame Nichtnullskalare in diesem Test. Der Vektor des gemischten Koeffizienten der drei kubischen Kreuzprodukte muss Rang drei haben. Äußere binäre Basiswechsel erhalten die Teilmenge kubischer Quadratmonome und damit den Filter. Ein Wechsel der Polarisierungs-Konvention im Lift addiert eine alternierende Bilinearform in \(a,b\), also nur eine lineare Funktion des Normalenanteils; die augmentierten Ränge bleiben gleich. Daher darf man die Punktbelegungen modulo den 168 Kollineationen prüfen. Innerhalb eines Kerns ist Sortierung der Quadriken bloße Permutation von H-Koordinaten.

**Nachgerechnet.** Vollständige Aufzählung, einmal alle 63 Nichtnull-\(\eta\) und einmal nur eine per Kernelemination berechnete Basis der zulässigen \(\eta\); Ausgaben zeichengleich. Zeilen mit gemischtem Rang drei:

| Komplementdimension | Vertreter der Punktbelegungen | Quadriktupel | Höchstrang |
|---:|---:|---:|---:|
| 0 | 19 | 933.144 | 20 |
| 1 | 11 | 163.840 | 20 |
| 2 | 7 | 20.040 | 19 |
| 3 | 4 | 1.152 | 18 |
| 4–6 | 2 / 1 / 1 | 0 | — |

**Hergeleitet.** Weil \(\Theta\) Rang 21 verlangt, fällt das straffe Profil. Der Bericht aus dem früheren Auftrag war nur eine Stichprobe; hier ist das binäre Relaxationsmodell vollständig durchlaufen. Es ist nicht erforderlich, seine Rang-20-Beispiele als Zerlegungen zu realisieren.

## 2. Positiver Defekt: Dimensionsfenster und generische Richtung

**Übernommen.** `erkundung/char2-allgemein/chatgpt-m18-f2-fortsetzung.md` §§1,3–4 sowie `chatgpt-restprofile-9-11.md` §0, §3 und §4: Profilliste, Rahmenmaße und Fehlerbudgets. Zweites Profil \(n=7,\ s=h_*=0,\ S=K',\ \dim S=36,\ \dim C=58,\ \rho_J=21\). \(U=S\cap F^\Omega\), \(u=\dim U\le d_\Omega+q_\Omega\le2\). Die erste Fehlerkomponente liegt in \(\mathcal L\subset S\) mit \(\dim\mathcal L\le d_\Omega+q_\Omega\). Hier und unten bedeutet \(R\) den Rang des ersten Richtungsfehlers auf \(E=\ker\psi|_H\), nicht den Tensorrang.

**Hergeleitet.** Die Koszul-Syzygien spannen nun **ganz** \(T=J^3_0\). Sie liegen in \((HP_1)^3\); also \(L=3k_H-21\) für \(L=\dim HP_2\). Die formalen Relationen in \(J\otimes P_2\) sind genau die linearen Vielfachen dieser Syzygien: deren Dimension ist \(3\cdot21-7=56\), weil der Multiplikationskern aus alternierenden Kreuzmatrizen von \(a h\) mit \(h\in H\) besteht (derselbe Beweis wie `erkundung/a10-a12/codex-astra-e11-c12-f2.md` §2). Das ist die volle Kerndimension \(6\cdot19-58\). Ein Komplement zu \(HP_1\) in \(J\) steuert folglich \(6(19-k_H)\) unabhängige Dimensionen bei Grad zwei auf \(J\) bei. Gleichzeitig liegen die 21 unabhängigen Fano-Kubiken aus \(\Theta(T)\) nach Stellenskalierung in \(HP_3\) und verschwinden auf Y. Deshalb
\[
 58=\dim HP_3+6(19-k_H)\ge L-u+21+6(19-k_H),
 \qquad 3k_H+u\ge56.
\]
Also \(k_H=18,L=33,u=2\) oder \(k_H=19,L=36,0\le u\le2\).

**Hergeleitet (Polynompräsentation).** Sei \(\mathcal R\subset H\otimes P_1\) der Raum linearer H-Relationen, Dimension \(21-k_H\). Bei zwei Spalten sind zwei unabhängige primitive lineare Relationen rational unabhängig. Im Dreierfall gilt dies ebenfalls:
1. Es gibt keine lineare Syzygie zwischen den drei Spalten. Bei Koeffizientenrang zwei widerspräche ein gemeinsamer Faktor der Primitivität; bei Rang drei ist die Matrix, in diesen Koordinaten, die Kreuzproduktmatrix eines konstanten H-Tripels. Aus Evaluation \(a\times h=0\) würde \(h=a f\) und \(f\in W=0\) folgen.
2. Hätte die Matrix rational Rang zwei, dann wäre das Kreuzprodukt zweier rational unabhängiger Zeilen ein primitiver quadratischer Vektor (jeder gemeinsame Faktor ergäbe eine Syzygie vom Grad höchstens eins). Die zwei Zeilen bilden daher einen gesättigten Modulrang-zwei-Raum: Für jede irreduzible Primstelle löst ein dort nichtverschwindender Zweierminor die Koeffizienten ohne Nenner; über alle Primstellen sind sie polynomial. Alle linearen Zeilen sind also konstante Kombinationen dieser zwei Zeilen. Dann liegen die Relationsspalten in einem festen H-Zweiraum. Ein nichtnulliger Zweierminor würde zwei unabhängige H-Elemente quadratisch annullieren, entgegen K35b. Somit ist der Rang drei.
3. Die \(P_1\)- und \(P_2\)-Vielfachen der unabhängigen linearen Relationen liefern durch Dimensionsvergleich genau die Kerne in \(H\otimes P_2\), \(H\otimes P_3\) (je \(3(21-k_H)\), \(6(21-k_H)\)).

**Hergeleitet (Richtungsabschluss).** Bei \(k_H=19\) greift §4 (18)–(19) aus den Restprofilen direkt. Bei \(k_H=18\) wähle den äußeren Nenner \(X_0\) generisch, so dass die Relationsmatrix modulo \(X_0\) rational Rang drei hat: Ein fester nichtnulliger Dreierminor hat endlich viele lineare Faktoren. Diese Wahl ändert weder \(k_H\) noch die Relationenzahl, denn vor der äußeren Normierung ist \(H\) der Raum der \(h\), deren drei Produkte mit den ursprünglichen linken Formen in \(J\) liegen; ein Wechsel der drei Formen lässt den Raum unverändert und die Normierung skaliert \(H\) nur stellenweise. Falls \(D_\lambda(H)\) über generischen Richtungen nicht null wäre, enthielte die reduzierte Relationenschar für generisch \(\lambda\) einen Tensor \(L_\lambda\otimes h_\lambda\). Zwei aus verschiedenen Richtungen haben verschiedene H-Geraden (sonst \(W\ne0\)); ein dritter aus einer dritten Richtung ergänzt sie zur Basis der dreidimensionalen Schar. Sind ihre drei H-Faktoren unabhängig, dann sind diese drei die einzigen möglichen Richtungen eines Rang-eins-Tensors in der Schar. Sind sie abhängig, hat die reduzierte Relationenschar ihre Werte in einem festen Zweiraum, entgegen Rang drei modulo \(X_0\). So ist \(D_\lambda(H)=0\) generisch. Mit \(h_*=0\) folgt aus (19) in beiden Fällen \(H_\lambda=H\), folglich \(\epsilon+\sigma=B+R\).

## 3. Zweite Reduktion bei k_H = 19

**Hergeleitet (Sättigung).** Die zwei linearen Relationsspalten haben keinen gemeinsamen irreduziblen Faktor in ihren Zweierminoren. Für einen linearen Faktor gilt der Divisionsbeweis aus `chatgpt-restprofile-9-11.md` §5.2: lineare Kombination modulo diesem Faktor, Division, Injektivität seiner Multiplikation auf \(J\) (K35a), dann Widerspruch zur Primitivität. Ein gemeinsamer irreduzibler quadratischer Faktor würde den Keil der zwei Spalten zu einem konstanten Bivektor mal diesem Faktor machen. Die Spalten lägen in einem festen Zweiraum, dessen zwei unabhängige H-Elemente dann durch einen nichtnulligen quadratischen Minor annulliert wären, Widerspruch zu K35b. Damit ist der Modulquotient \(F[X]^7/\langle R_1,R_2\rangle\) torsionsfrei: Ein Nenner in einer rationalen Darstellung im Relationsspann ist durch einen jeweils zu ihm primen Minor auszuschließen. Die Präsentation bis Grad drei aus §2 überträgt deshalb auf \(S=HP_2\) das Verbot linearer Annullatoren.

**Hergeleitet (Rang des ersten Fehlers).** In einer Basis \(f,g\) von \(\mathcal L\), falls \(\dim\mathcal L=2\), ist jeder erste Fehlervektor eine lineare Syzygie \(D f+E g=0\) in der Präsentation. Über dem Quotientenkörper gibt es höchstens eine rationale Beziehung zwischen \(f,g\). Jede nichtnullige Beziehung mit linearen Koeffizienten hat unabhängige Koeffizienten \(D,E\), denn sonst gäbe es einen linearen Annullator in \(S\). Deshalb ist sie primitiv und jede weitere solche Beziehung ein konstanter Skalarvielfacher. In Dimension eins oder null gibt es gar keinen ersten Fehler. Es folgt \(\epsilon\le1\); zudem \(R=0\), denn auf \(\ker\psi\) liegen die Komponenten des ersten Fehlers in der einen Linie \(A\). Bei \(\nu=0\) liegen alle zweiten Fehler in \(U^3\). Für \(u\le1\) sind dann beide Fehler null (der zweite erfüllt \(a\cdot w=b\cdot u\)); bei \(u=2\) liegen die zweiten Fehler auf dem Kern des ersten in der höchstens eindimensionalen Syzygienlinie auf \(U\), also \(\sigma\le1\).

**Hergeleitet (u = 2).** Hier \(\ell_0=0\). Sei \(\mathscr D_2\) der gemeinsame binäre Raum der Abbildungen der ursprünglichen rechten Faktoren, die auf jedem \(Y_P\) in \(F P\) landen, für beide inneren Richtungen. Wie in `erkundung/a10-a12/opus-moonshot-c12.md` §1 (E1)–(E4) liegt \(H\) in \(\mathscr D_F\), und \(T\mapsto a\times T(q)\) hat Kern \(H\), Bild in \(U^3\) und höchstens eine Syzygienrichtung nach vorigem Absatz. Dimension sieben wäre unmöglich: Dann wäre \(H\) binär, der rohe Kreuzfehler seiner binären Basis wäre bei transzendentem Parameter identisch null, und die beiden Fehlerfreiheiten gäben \(\Theta=0\) auf den nichtnulligen linearen H-Relationen (Astra, §3). Also \(\dim \mathscr D_2=8\).

Der rohe quadratische Operator hat generischen Rang eins. Die primitive Polynomspalte \(V_0\) und die skalaren Faktoren \(c(T)\) erhält man wie Opus, Lemma B, durch Kürzen des gemeinsamen Teilers. Da \(R=0\), verschwinden auf \(E\) beide Fehler und \(\psi\); damit ist \(E\) genau die Erweiterung des gemeinsamen binären Koeffizientenkerns des rohen Operators (umgekehrt macht eine polynomial verschwindende Kreuzspalte \(T\) auf \(\Omega\) zu einem proportionalen Abbild beider linker Richtungen mit demselben Skalar). Der Koeffizientenrang ist folglich \(r_B=8-(7-B)=B+1\). Bei \(B=1\) bleiben die Typen \((r_B,\deg V_0)=(2,0),(2,1)\); bei \(B=2\) nur \((3,0)\). Die C₁₂-Normalformen sind ein Start für diese Typen, kein Transfer ihres Ausschlusses an anderen Sollrängen.

## 4. Rest und Reproduktion

**Nachgerechnet.** `restplus.py` setzt die Fehlerbudgets aus `chatgpt-restprofile-9-11.md` §0 und §3, die binäre Entfernung des Diagonalverlusts aus m18 §3 und §§2–3 dieses Berichts um. Bei \(k_H=19\) und \(d_\Omega+q_\Omega\le1\) wären beide Fehler null, weil zunächst der erste keinen Syzygienpartner hat und \(u\le1\); dies ist mit dem Quadrikbudget unvereinbar. Die 39 Hilfstupel projizieren sich wie folgt:

| \(k_H\) | \(u\) | \((B,R,\nu)\) mit Anzahl |
|---:|---:|---|
| 18 | 2 | \((1,1,0):3;\ (2,0,0):8;\ (2,1,0):3;\ (3,0,0):6;\ (3,1,0):1;\ (4,0,0):1\) |
| 19 | 0 | \((1,0,1):1\) |
| 19 | 1 | \((1,0,1):3;\ (2,0,1):3\) |
| 19 | 2 | \((1,0,0):6;\ (2,0,0):4\) |

Das sind numerische Restbedingungen, nicht 39 tatsächlich realisierte Konfigurationen. **Offener Schritt:** Der binäre Achtkanaltest betrifft zunächst nur \(k_H=19,u=2\); bei \(u=0,1\) muss die Kopplung der \(Y\)-Fehler mitgetragen werden. Bei \(k_H=18\) ist der Dreier-Relationsmodul rational frei, ohne dass seine Sättigung oder das Verbot linearer Annullatoren folgt. Hier endet die gegenwärtige Reduktion. Das Intervall \(93\le R_{\mathbb F_2}\le94\) bleibt.

**Reproduktion.** ZIP, `./run.sh` (Node und Python 3, Standardbibliothek). `aufschr.js` übernimmt Eichung und Grundzeilentest aus dem im öffentlichen Repo abgelegten Prüfer von 13.5 und erweitert ihn auf sechs Koordinaten. `gegenlauf.js` verwendet dieselben Punktbelegungen, berechnet aber den Geradenkern per Elimination. Kein Teil dieses Pakets behauptet, den Defekt-eins-Fall vollständig aufgezählt zu haben.

