Außerhalb der Stufen, ungeprüft, kein Status.

# Binär: der 89er bei \(m=18\) und die Reichweite des Frobenius-Schritts

OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). [Repo `main` bei `7e62c1e`](https://github.com/Justus42/matmul-rank-n2m/commit/7e62c1e15ebf7a0fa37565805e08830995e2f1d6), nur gelesen. C₁₂ ist nicht Teil dieses Berichts.

| Ergebnis | Belegart | Reichweite |
|---|---|---|
| \(R_{\mathbf F_2}(\langle3,2,18\rangle)=89\) | Hergeleitet aus übernommenen DIM-, Frobenius- und Null-Defekt-Eingängen | Der 88er fällt in genau zwei Profilen. |
| Für \(r=5m-k\) ist \(m\ge\lceil19k/2\rceil\) bei \(d=0\), und \(m\ge8k+3\) bei \(d>0\). | Hergeleitet | Derselbe kurze Weg wie bei \(m=18\); verbessert die 39/8-Untergrenze um eins in den Klassen \(0,1,2\bmod 8\) ab \(m=16\). |
| \(67\,R_{\mathbf F_2}(\langle3,2,m\rangle)\ge327m\). | Hergeleitet, zusätzlich bedingt auf das übernommene Dreieckszeugenbudget und die gemeinsame Fehlerabschätzung | Alle \(m\); Steigung \(327/67\approx4{,}88060\). Der Null-Defekt-Beweis für \(m=18\) braucht diese zusätzlichen Eingänge nicht. |
| Der 93er bei \(m=19\) hat noch zwei numerische Profile. | Nachgerechnet / hergeleitet | Ein straffes Profil mit \(d=0\) und ein Profil mit \(d=1\); keine neue Exaktheit über \(m=18\) in der Rechnung. |

## 1. Kurzer Beweis für \(m=18\)

**Übernommen.** B-040 in [`erkundung/stand.yml`](https://github.com/Justus42/matmul-rank-n2m/blob/7e62c1e15ebf7a0fa37565805e08830995e2f1d6/erkundung/stand.yml) gibt \(5R\ge24m+7\) ab \(m=12\), also \(R\ge88\). B-043, `lean/MatMulRank/ChallengePappus.lean`, `upper_floor16`, gibt \(R\le5m-\lfloor m/16\rfloor=89\).

**Übernommen.** Im bewegten skalierten Rahmen gelten DIM1/DIM2 und die Nichtnegativität der Profildimensionen; Definitionen und Quellen gesammelt in `erkundung/char2-allgemein/chatgpt-steigung-39-8.md`, §1. Für ursprüngliche binäre Linksfaktoren liefert `erkundung/a10-a12/opus-binaerer-schritt-m10-12.md`, Lemma F und §§1.2–2.2:
\[
 s=0,\qquad 2n\le m,\qquad \ker[\,J\mid a_1^2 J\mid a_2^2J\,]=0 .
\]
Die Schreibweise bezeichnet den Kern der linearen Auswertung auf \(J^3\). Der Beweis multipliziert eine Relation mit dem Quadrat des Stellennormierers und decodiert via Brent. Wegen binärer Koeffizienten entstehen links die quadrierten Eingabevektoren, und \((v^{[2]})^\mathsf T w\ne0\) für die generische innere Richtung gibt die unabhängigen Ausgabekomponenten. Dieser Schritt hängt nicht von der Breite ab.

**Übernommen.** Im Null-Defekt-Fall \(d=0\) verwendet der bisherige Rahmen FE und Fehlerfreiheit. Dann ist der **ganze Quadrikkern** auf \(H\) rein diagonal: `erkundung/char2-allgemein/chatgpt-restprofile-9-11.md` §2.1, nach (8); `erkundung/a10-a12/opus-binaerer-schritt-m10-12.md` §1.3. Die Nullheit folgt per Lemma F, daher \(L=\dim HP_2=6n\). Außerdem \(HP_2\subseteq S\), weil \(HP_1\subseteq J\), und \(\dim S=r-3m-g\). Für \(g=1,d=0\) wird genau diese FE-Fassung benutzt, nicht nur der Spezialfall \(g=d=0\).

**Hergeleitet.** Setze \(k=5m-r\). Aus \(s=0,n=v\) und DIM1/DIM2 folgt
\[
  2g+3d+3e+h_*=m-8k,\qquad n=3k+g+d+e,\qquad \dim S=2m-k-g.
\tag{1}
\]
Bei \((m,r)=(18,88)\) ist \(k=2\), rechte Seite der ersten Gleichung also 2. Die einzigen nichtnegativen Möglichkeiten für \((g,d,e,h_*,n)\) sind \((0,0,0,2,6)\) und \((1,0,0,0,7)\). Null-Defekt und \(L\le\dim S\) würden \(36\le34\) bzw. \(42\le33\) verlangen. Damit fällt der 88er, und die bekannten Eckschranken geben 89.

## 2. Derselbe Weg für alle \(m\)

**Hergeleitet.** Ist \(d=0\), setze \(6n\le\dim S\) in (1) ein:
\[
 2m\ge 19k+7g+6e.
\tag{2}
\]
Ist \(d>0\), folgt schon aus (1) \(m\ge8k+3\). Also für eine kürzeste Länge
\[
 R\ \ge\ 5m-\max\left(\left\lfloor\frac{2m}{19}\right\rfloor,
                         \left\lfloor\frac{m-3}{8}\right\rfloor\right).
\]
Insbesondere schließt man für \(m=8k+i\), \(k\ge2\), \(0\le i\le2\), die neue Untergrenzen-Gleichheit \(r=5m-k=\lceil39m/8\rceil\) aus: Weder \(2m\ge19k\) noch \(m\ge8k+3\) gilt. Gegenüber \(39/8\) hebt das beispielsweise \(m=24,25,26\) auf 118, 123, 128 an. Dieser Gewinn allein entscheidet \(m=19\) nicht.

## 3. Positiver Defekt: der Frobenius-Schritt entfernt den Diagonalverlust

Dieser Abschnitt hat einen **zusätzlichen Prosa-Eingang**; er soll bei der Gegenlesung getrennt von §1 behandelt werden.

**Übernommen.** `erkundung/char2-allgemein/chatgpt-restprofile.md`, (4), (7), (8), (12), (38), und die dort zitierte `chatgpt-kernungleichung.md`, §1.2, (8)–(9). In einer guten Richtung sei \(B=\dim\psi(H)\), \(E=\ker(\psi|_H)\), \(R_E\) der Rang des ersten Richtungsfehlers auf \(E\), \(EE=u_1(E)+u_2(E)\). \(\epsilon,\nu\) sind der Gesamtrang und der \(Y\)-Rang des ersten Richtungsfehlers auf \(H_\lambda\); \(\sigma\) zählt die Bilder des zweiten Fehlers auf dessen Kern. \(q_Y\) ist der \(Y\)-Rang des ersten Brent-Fehlers. Die benötigten Budgets:
\[
\begin{gathered}
 6(n-B)\le L+q_Y+3\dim EE+\delta_T,\qquad
 q_Y\le4\nu+h_*,\qquad \dim EE\le2R_E,\\
 B+R_E\le\epsilon+\sigma,\qquad
 \epsilon\le g+2d,\qquad \nu+\sigma\le g+2d.
\end{gathered}
\]
Im ersten Budget verwende ich nur die Fassung mit \(\dim EE\), nicht die schärfere Einschränkung auf \(\Omega\). \(\delta_T=\dim D_*\); jedes Tripel in \(D_*\) erfüllt bereits die reine Diagonalrelation in \(E^3\).

**Hergeleitet.** Lemma F macht \(\delta_T=0\), weil \(E\subseteq H\subseteq J\). Ferner \(B+R_E+\nu\le2g+4d\). Daher folgt
\[
\begin{aligned}
 6n
 &\le L+h_*+6B+4\nu+6R_E\\
 &\le (2m-k-g)+h_*+12g+24d,\\
 19k
 &\le 2m+5g+18d-6e+h_*,\\
 67k+7g+24e+5h_*
 &\le 8m .
\end{aligned}
\]
Für die letzte Zeile eliminiert man \(h_*\) in der vorletzten mittels (1): \(27k\le3m+3g+15d-9e\), dann \(3g+15d-9e=5(m-8k)-7g-24e-5h_*\). Insbesondere \(k\le8m/67\), also \(r\ge327m/67\). Die Rechnung ist für jeden \(m\) dieselbe. Das neue asymptotische Intervall auf diesen Eingängen ist \([327/67,79/16]\); der Abstand der unteren Steigung zu \(39/8\) beträgt \(3/536\).

## 4. Wo die Rechnung jetzt hängt

**Nachgerechnet.** Tabelle mit dem Maximum aus B-040, §2 und §3 als unterer Schranke, B-043 oben:

| \(m\) | \(R_{\mathbf F_2}\) |
|---:|---:|
| 18 | **89** |
| 19 | 93–94 |
| 20 | 98–99 |
| 21 | 103–104 |
| 22 | 108–109 |
| 23 | 113–114 |
| 24 | 118–119 |
| 25 | 123–124 |
| 26 | 128–129 |
| 32 | 157–158 |
| 33 | 162–163 |
| 34 | 167–168 |

Bei \(m=19,r=93\) bleiben exakt die zwei Tupel \((g,d,e,h_*,n)=(0,0,0,3,6)\) und \((0,1,0,0,7)\) unter diesen Filtern. **Hergeleitet:** Im ersten Fall ist \(HP_2=S\) mit Dimension 36, nicht bloß ein Teilraum. Im zweiten ist \(\dim S=36<42=6n\); die sechs fehlenden Dimensionen müssen aus Fehlerkanälen kommen. Dieser zweite Fall ist der erste Vertreter einer ganzen Randfamilie: Bei \(m=8k+3,\ k\ge3,\ r=5m-k\) ist \(d=0\) nach (2) unmöglich und (1) erzwingt \((g,d,e,h_*,n)=(0,1,0,0,3k+1)\). Dann fehlen \(6n-\dim S=3k\) Dimensionen; §3 schließt \(k\ge9\) aus, nicht die Randprofile für \(3\le k\le8\).

**Empfehlung:** Für einen weiteren exakten Wert oberhalb von 18 zuerst die **Gleichheitslage \(HP_2=S\)** des straffen 93er-Profils lesen. Die neue Steigung ist eine eigene Folge der positiven Defekte und sollte nicht mit diesem lokalen Ausschluss oder dem kürzeren 89er-Beweis vermischt werden.

**Reproduktion.** `chatgpt-m18-f2-fortsetzung-pruefer.zip` mit `pruefer.py`, `ausgabe.txt`. `python3 pruefer.py` reproduziert die Profile und Schranken; keine Suche nach Zerlegungen.

