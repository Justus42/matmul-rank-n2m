Außerhalb der Stufen, ungeprüft, kein Status.

# Binäres \(\langle3,2,19\rangle\): die Gleichheitslage des 93ers

OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). [`main` bei `0390467`](https://github.com/Justus42/matmul-rank-n2m/commit/03904673a232eea4fdbcbf794ebb7aa8719486ab), nur gelesen. Auftrag: `erkundung/char2-allgemein/auftrag-chatgpt-m19-f2.md`.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| \(J=HP_1\oplus F\tau\); der kubische Auswertungskern hat genau drei Generatoren \(X_iQ_j-X_jQ_i\) und wird vom Koeffizienten von \(X_0X_1X_2\) injektiv erfasst. | hergeleitet | Straffes Tupel \((0,0,0,3,6)\). |
| Es gibt 21 Rang-zwei- und 72 Rang-eins-Stellen; die sieben Kerne der H-Einschränkung auf die Fano-Punkte zerlegen \(H\) direkt. | hergeleitet aus übernommenen Rahmenaussagen | Straffes Tupel; benutzt FE und \(d=0\). |
| Auf jeder Rang-zwei-Geraden \(\mathscr L\) muss der Vektor der drei Quadriken \(Q\) die Gestalt \(Q(x)=x\ell_{\mathscr L}(x)\) haben. Die 21 augmentierten Normalenzeilen müssen unabhängig sein. | hergeleitet | Erste und zweite Brent-Fehlerfreiheit auf den Syzygien. |
| Das volle Relaxationsmodell hat augmentierten Rang 66; ein fester Sechser-Split erreicht 20 von benötigten 21. | nachgerechnet | Nur quadratische Klassen und Linienbedingungen, kein Brent-Datensatz. |
| Kein Ausschluss von Länge 93; das \(d=1\)-Tupel nicht angefasst. | hergeleitet aus dem Umfang des Ansatzes | \(93\le R_{\mathbf F_2}\le94\) bleibt. Kein Eingang aus §3 des m-18-Berichts benutzt. |

## 1. Eingänge und der eine Ansatz

**Übernommen aus m-18 §1.** DIM1/DIM2 und \(s=0\), Lemma F (direkte Auswertung \(J\oplus a_1^2J\oplus a_2^2J\)), \(HP_2\subset S\), Null-Defekt-Diagonalreduktion und daraus \(\dim HP_2=6n\) bei \(d=0\). Quellen: `erkundung/char2-allgemein/chatgpt-m18-f2-fortsetzung.md` §1 und `erkundung/a10-a12/opus-binaerer-schritt-m10-12.md` §§1–2. B-040 und B-043 liefern das Intervall \([93,94]\).

**Zusätzlich ausdrücklich übernommen.** `erkundung/char2-allgemein/chatgpt-restprofile-9-11.md` §0, (1)–(3): \(S=JP_1\subset K'\), \(\dim K'=r-3m\), \(C=K'P_1\), \(\dim J^3_0=3m-\dim S\); \(\Theta(j)=\sum b_i j_i\) bildet \(J^3_0\) injektiv auf \(Z\subset F^\Omega\), \(Z\cap K'=0\). Bei FE und \(d=0\) verschwinden die beiden Brent-Fehler auf \(J^3_0\); siehe dort (3) und `erkundung/steigung-150-31/lean/paket-11/bericht-11.md` (`zero_d_brentQ` und Fehlerfreiheit). \(F^\Omega\subseteq C\) für \(d=0\) und FE: `erkundung/char2-allgemein/chatgpt-omega-defekt.md` §1 (`zero_d_omega_le_Kpp`). \(\dim(S\cap L_0)=d\), \(L_0=\{f\in K':b_0f\in C\}\): `erkundung/steigung-150-31/uebergabe-chatgpt.md` §4.3, L1. Das sind zusätzliche Null-Defekt-Eingänge, nicht das Dreieckszeugenbudget aus m-18 §3.

**Ansatz.** Die eine Ergänzungsrichtung von \(HP_1\) zu \(J\) als Vektorquadrik darstellen. Ihre drei linearen Syzygien über den Erweiterungsterm werden gleichzeitig auf Y und \(\Omega\) ausgewertet. Das ist der einzige Ausschlussversuch.

## 2. Gleichheit erzwingt drei kubische Relationen

**Hergeleitet.** Für das straffe Tupel ist \(\dim S=36=6\dim H\), also \(S=K'=HP_2\) und die Auswertung von H-wertigen formalen Quadriken ist injektiv. Auch die lineare Auswertung ist injektiv (multipliziere eine formale lineare Relation mit einer nichtnulligen Linearform). Damit ist \(\dim HP_1=18\) und \(J=HP_1\oplus F\tau\) für ein \(\tau\notin HP_1\). Für jedes \(i=0,1,2\) existiert genau eine H-wertige homogene Quadrik \(Q_i\) mit \(Q_i(a)=a_i\tau\). Hier und unten können die äußeren Variablen in die ursprüngliche binäre Basis zurückgedreht werden, ohne den Spann \(P_j\) zu ändern. Im normierten Rahmen ist \(a_0=1\), in zurückgedrehten Koordinaten nicht notwendig.

**Hergeleitet.** \(C=SP_1=HP_3\) hat Dimension \(3m=57\). Die Auswertung auf \(H\otimes P_3^{\rm formal}\) besitzt also einen dreidimensionalen Kern. Neun der zehn kubischen Monome gehören zu \(\operatorname{span}\{X_i^2X_j\}_{i,j}\). Auf diesem 54-dimensionalen formalen Teil ist die Auswertung injektiv: nach äußerem Basiswechsel ergibt sie genau die drei Quadratblöcke auf \(HP_1\subset J\) aus Lemma F. Nur \(X_0X_1X_2\) fehlt. Folglich ist sein Koeffizient auf dem kubischen Kern injektiv. Die Behauptung gilt auch in der binären äußeren Basis, da der Quadratteilraum unter Basiswechsel invariant ist.

**Hergeleitet.** Die drei Polynome \(X_iQ_j-X_jQ_i\), \(i<j\), liegen im Kern und sind formal unabhängig. Eine lineare Relation zwischen ihnen entspricht einer von null verschiedenen Bivektorform in drei Dimensionen, also \(U Q_V-V Q_U=0\) für unabhängige Linearformen \(U,V\), wobei \(Q_U=\sum U_iQ_i\). Da \(U,V\) teilerfremd sind, ergibt sich \(Q_U=U T,\ Q_V=VT\) mit einer H-wertigen Linearform \(T\). Nach Auswertung wäre \(U(a)(\tau-T(a))=0\). Auf \(J\) ist Multiplikation mit jeder nichtnulligen Linearform \(U(a)\) injektiv: Eine Nullrelation impliziert auch \(U(a)^2 f=0\) und damit \(f=0\) per Lemma F. Also wäre \(\tau=T(a)\in HP_1\). Widerspruch. Somit bilden die drei Kreuzprodukte eine Basis des kubischen Kerns.

## 3. Derselbe Vektor \(Q\) auf beiden Stellenarten

**Hergeleitet (Y).** Wegen \(d=0\) und \(Z\cap K'=0\) gilt \(C=S\oplus Z\). Ein Vektor in \(S\cap F^\Omega\) liegt in \(S\cap L_0\), weil \(F^\Omega\subset C\). Dieser Schnitt ist null; also ist \(Z=F^\Omega\), und \(|\Omega|=\dim J^3_0=21,\ |Y|=72\). Damit ist \(C|_Y=S|_Y\), und die Multiplikatoren \(a_i\) erhalten \(S|_Y\) wegen \(C=SP_1\). Ihre simultanen Wertetupel sind die Projektivpunkte \(P\) der binären Fano-Ebene, im Rahmen normiert. Durch Interpolation in den \(a_i\) sind die Projektionen auf die einzelnen Punkte Endomorphismen von \(S|_Y\).

Bezeichne \(H_P^0=\ker(H\to F^{Y_P})\), wobei \(Y_P\) die Rang-eins-Stellen beim Fano-Punkt \(P\) sind (gegebenenfalls leer). Pro Punkt ist \(S|_{Y_P}=H|_{Y_P}\), da \(S=HP_2\) und alle Polynommultiplikatoren dort skalar wirken. Die sieben Quotientendimensionen addieren sich daher zu 36. Nach Rückkehr zu binären Repräsentanten der Punkte hat die Skalarauswertung homogener Quadriken auf der Fano-Ebene genau das Bild \(\{(u_P):\sum_Pu_P=0\}\): Die sechs Monome liefern unabhängige Auswertungen (Einheitspunkte und paarweise Summen genügen), jedes hat gerade Auswertungssumme. Das Umnormieren auf Rahmepunkte skaliert nur die sieben Blöcke nichtnullig. Folglich würde eine Relation \(\sum_P h_P=0\) mit \(h_P\in H_P^0\) eine H-wertige Quadrik erzeugen, die auf Y verschwindet. Da \(HP_2=S\) injektiv nach Y einschränkt und die Quadrikauswertung injektiv ist, gibt es keine solche nichttriviale Relation. Die Summe der Dimensionen ist \(7\cdot6-36=6\); somit \(H=\bigoplus_P H_P^0\).

Für jede Komponente \(Q^{(P)}\) in \(H_P^0\) muss \(Q^{(P)}(x)\) an den **anderen sechs** binären Punkten parallel zu \(x\) sein: Dort ist \(X_i\tau=Q_i\) nach Auswertung, und der einzige verlorene Koeffizientenraum ist derjenige des jeweiligen Punkts. Am Punkt \(P\) selbst gibt es für diese Komponente keine Bedingung.

**Hergeleitet (Ω).** Schreibe \(Q^\omega_i\) für den skalaren Vektor \(Q_i\) nach Einsetzen der H-Stellenzeile. Am Rang-zwei-Term sind \(a,b\) unabhängig. FE-Fehlerfreiheit und die Richtungsidentität in `chatgpt-restprofile-9-11.md` (2) geben auf \(\Omega\) \(\pi(h)=b_0h\) für \(h\in H\) und \(\pi(a_jh)=b_jh\) im normierten Chart. Die zweite Formel bleibt in der zurückgedrehten äußeren Basis richtig. Hebe die Gleichung \(Q_i(a)=a_i\tau\) zu einer J-Syzygie, indem ein Monom \(X_jX_k h\) im \(j\)-ten Block durch \(a_kh\) dargestellt wird. Die \(a^2\)-Koeffizienten sind die Ausgangsgleichung. Die erste Fehlerfreiheit ergibt
\[
 Q^\omega(sa+tb)|_{st}=a\,\pi(\tau)(\omega)+b\,\tau(\omega);
\]
die zweite ergibt \(Q^\omega(b)=b\,\pi(\tau)(\omega)\). Hier bezeichnet der senkrechte Strich den Koeffizienten von \(st\). Damit
\[
 Q^\omega(sa+tb)=(sa+tb)\big(s\,\tau(\omega)+t\,\pi(\tau)(\omega)\big).
\tag{*}
\]
Dies gilt polynomial, nicht bloß an den drei Fano-Punkten der Geraden. Die Geraden sind in der ursprünglichen Basis binär. Insbesondere muss jede Komponente von \(X\times Q^\omega(X)\) durch die Gleichung der betreffenden Geraden teilbar sein.

**Hergeleitet (augmentierter Rangtest).** Die 21 J-Syzygien bestehen aus den 18 üblichen Koszul-Syzygien auf \(H\) und den drei obigen Lifts für \(\tau\). Die ersten liegen im Raum mit Komponenten in \(HP_1\) und sind wegen \(s=0\) unabhängig; die anderen haben modulo \(HP_1\) die drei unabhängigen \(\tau\)-Koordinaten. Auf \(\Omega\) liefert ihre \(\Theta\)-Auswertung eine \(21\times21\)-Matrix vollen Rangs. Wähle für eine binäre Gerade eine binäre Basis \(\alpha,\beta\) und setze \(N=\alpha\times\beta\), \(\eta=h(\omega)\) als H-Zeile. Wegen (*) existiert ein eindeutiges lineares \(\ell\) auf der Geraden mit \(Q^\omega(x)=x\,\ell(x)\). Bis auf einen gemeinsamen nichtnulligen Stellenfaktor lautet die augmentierte Zeile
\[
 \left(N\otimes\eta\ ;\ \beta\,\ell(\alpha)-\operatorname{bil}(Q^\omega)(\beta,\alpha)\right).
\]
Hier ist die Liftschreibweise \(\operatorname{bil}(X_jX_k)(\beta,\alpha)=\beta_j\alpha_k\) für \(j\le k\). Die zweite Abbildung des Basispaars ist auf der Geraden alternierend, denn auf der Diagonalen gilt (*); ein Basiswechsel der Geraden multipliziert beide Zeilenteile mit derselben Determinante. Das erlaubt den lokalen Test in der binären Basis statt im bewegten Chart. **Die ersten 18 Spalten allein reichen nicht**: Für den Widerspruch muss der augmentierte Rang unter 21 liegen oder eine andere Brent-Bedingung verletzt werden. Der direkte Kubikfilter \(3s-w\le u_S\) ist hier \(0\le0\) (übernommen: `chatgpt-m17-f2-abschluss.md` §2; \(u_S=0\) wie oben hergeleitet).

## 4. Grenze des Ansatzes

**Nachgerechnet.** Der beigefügte Prüfer arbeitet ausschließlich mit den Klassen von Vektorquadriken modulo \(X\ell\). Er setzt die Eichung „in \(Q_0\) fehlen die drei Monome durch den Faktor \(X_0\)“; dadurch wird jede Klasse eindeutig repräsentiert. Die Parallelitätsbedingungen an sechs Fano-Punkten ergeben jeweils einen Dreierraum. Im Relaxationsmodell ist die direkte Summe dieser sieben Räume 21-dimensional; für jede Gerade setzt der Prüfer (*) durch Koeffizientenvergleich von \(X\times Q\) nach Linienrestriktion (nicht durch drei Punktproben) durch. Ohne die tatsächliche Wahl des Sechser-Splits ergibt der gesamte augmentierte Normalenspann Rang 66 von 66, also keine universelle lineare Nullrelation in dieser Relaxation. Im festen Sechser-Split in der Ausgabe haben die drei \(X_0X_1X_2\)-Koeffizienten den erforderlichen Rang drei, die augmentierten Zeilen aber nur Rang 20. Das ist **ein Kontrollfall**, weder eine maximale Rangschranke für Sechser-Splits noch ein hypothetisches 93er-Verfahren. Der Prüfer zählt bzw. eliminiert lokale lineare Bedingungen; er sucht keine Brent-Zerlegung.

**Abbruchstelle (hergeleitet).** Für einen Ausschluss auf diesem Weg fehlt der Satz, dass **jede tatsächlich zulässige Wahl der sieben H-Komponenten und ihres Quadrikvektors** die augmentierte Normalenmatrix auf Rang höchstens 20 drückt. Der lokale Test erzwingt Teilbarkeit durch jede verwendete Fano-Gerade, aber die voll gekoppelte Realisierung derselben sechs H-Koordinaten durch die rechten Faktoren und sämtliche Brent-Gleichungen ist darin nicht enthalten. Auch ist eine Prüfung bloß binärer Sechser-Splits keine erschöpfende Prüfung der möglichen Räume über dem Rahmenkörper. Kein Ausschluss des ersten Tupels; daher kein zweiter Ansatz und keine Untersuchung von \(d=1\).

**Reproduktion.** `chatgpt-m19-f2-pruefer.zip` enthält `pruefer.py`, Ausgabe `ausgabe.txt`. Aufruf `python3 pruefer.py` (Standardbibliothek).

