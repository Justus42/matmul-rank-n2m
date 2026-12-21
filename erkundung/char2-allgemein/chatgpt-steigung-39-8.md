Außerhalb der Stufen, ungeprüft, kein Status.

# Binäre Untergrenze \(39m\le 8 R_{\mathbf F_2}(\langle3,2,m\rangle)\)

OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Quellen: [`main`, `ea80ea4`](https://github.com/Justus42/matmul-rank-n2m/commit/ea80ea4ca76cf1d2e38b11061d2e4226f821ba36), ältere Lean-Eingänge wie unten fest referenziert. Keine Repo-Änderung.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| \(R_{\mathbf F_2}(\langle3,2,m\rangle)\ge \lceil39m/8\rceil\). | Hergeleitet aus den übernommenen DIM- und Rahmenaussagen | Alle \(m\); keine endliche Profilprüfung im Beweis. |
| \(8x-3m\ge \frac{15}{2}g+10d+15e+5h_*\). | Hergeleitet | Stärker als benötigt; auch bei \(s=0\). |
| Bei \(s=0\) gilt sogar \(8x-3m=10g+15d+15e+5h_*\). | Hergeleitet | DIM2 und Nichtnegativität allein; kein Faser-, Paar- oder Restprofilfilter. |
| Kein Gegenprofil unter 979.258 ganzzahligen Tupeln mit dem schwachen Kubikfilter. | Nachgerechnet | \(1\le m\le60,\ 0\le r\le5m\); nur notwendige Profildaten, keine Zerlegungen. |

## 1. Übernommene Definitionen und Eingänge

**Übernommen.** `erkundung/char2-allgemein/chatgpt-restprofile-9-11.md`, §0, (1) und (3); `erkundung/steigung-150-31/uebergabe-chatgpt.md`, §§1.2, 4.3 und 5.1. Sei \(r\) die Länge, \(F\) der Körper des skalierten Rahmens, \(V=F^r\). Produkte von Stellenvektoren sind koordinatenweise. Die beiden linken Spalten haben Komponenten \(a=(1,a_1,a_2)\) und \(b=(b_0,b_1,b_2)\). \(\Omega\) besteht aus den Stellen mit linkem Rang zwei, \(Y\) aus den übrigen. \(F^\Omega\) ist der Koordinatenunterraum von \(V\) mit Nullen auf \(Y\). \(P_j\) bezeichnet die Auswertungen der Formen vom Grad \(j\) in den drei linken Koordinaten im Chart \(a_0=1\); äquivalent sind es Polynome vom Gesamtgrad höchstens \(j\) in \(a_1,a_2\). Das Produkt zweier Räume bedeutet den linearen Spann ihrer Produkte.

\(J=\operatorname{im}Q\) ist der Spann der rechten Stellenvektoren \(q_k=(\beta_t(E_{1k}))_t\), wobei \(E_{1k}\) die Matrixeinheit in der zweiten rechten Zeile (nullbasiert) ist. \(K'=\ker\Gamma\), wobei \(\Gamma\) die Ausgabefaktoren mit den Stellenkoeffizienten summiert. Setze \(S=JP_1\) und \(C=K'P_1=K''\). Schreibe \(K_0=\dim K'\), \(\ell=\dim C\) und \(\rho_J=\dim J^3_0\) für
\[
 J^3_0=\{(j_0,j_1,j_2)\in J^3:j_0+a_1j_1+a_2j_2=0\}.
\]

**Übernommen.** Die Profildefinitionen lauten
\[
\begin{gathered}
 H=\{h\in J:a_1h,a_2h\in J\},\quad
 W=\{h\in H:a_1h,a_2h\in H\},\quad
 I=\{h\in W:a_1h,a_2h\in W\},\\
 n=\dim H,\qquad s=\dim W,\qquad w=\dim I,\qquad v=n-s,\\
 x=5r-24m,\quad g=K_0-\dim S,\quad d=\ell-K_0-\rho_J,\\
 e=3K_0-3m+n-\ell,\qquad h_*=\rho_J-3n+s .
\end{gathered}
\]
Quellen: `chatgpt-restprofile-9-11.md` §0 für \(H,W,I\); [`erkundung/steigung-bauplan/paket-d/SlopeErrorSpace.lean`](https://github.com/Justus42/matmul-rank-n2m/blob/3752a5beaac9ba47ab58b1de0ab779fa77dd262e/erkundung/steigung-bauplan/paket-d/SlopeErrorSpace.lean) für \(g,d\); [`erkundung/steigung-bauplan/paket-f/SlopeDimensionsIntegrated.lean`](https://github.com/Justus42/matmul-rank-n2m/blob/3752a5beaac9ba47ab58b1de0ab779fa77dd262e/erkundung/steigung-bauplan/paket-f/SlopeDimensionsIntegrated.lean) für \(e,h_*,x\) und die Sätze `slope_dimension_identities`, `koszul_defects_nonneg`. Dort ist \(h_*\) als `hStar` bezeichnet. Beide Sätze verlangen `Scaled M`, keine Charakteristikannahme. Insbesondere gelten
\[
\begin{aligned}
 x&=v+g+2d+2e+h_* &&\text{(DIM1)},\\
 5s&=3m-8x+10g+15d+15e+5h_* &&\text{(DIM2)},\\
 v,g,d,e,h_*&\ge0 .
\end{aligned}
\]
\(0\le w\le s\) folgt aus \(I\subseteq W\).

**Übernommen.** `lean/YangBounds/K327Decomp.lean`, `K327.decomp_W_Theta_eq_zero` (zugeordnet und benutzt in `erkundung/char2-allgemein/fable-gegenlesung-m17-abschluss.md`, §3): \(\Theta(j)=\sum_i b_i j_i\) ist auf \(J^3_0\) injektiv. Für den Quotienten \(P:V\to V/C\) sei \(q_\Omega=\dim P(F^\Omega)\) und \(u_S=\dim(S\cap F^\Omega)\). Die übernommenen Budgets sind \(u_S\le d+q_\Omega\) und \(q_\Omega\le g+d\), aus `erkundung/char2-allgemein/chatgpt-omega-defekt.md`, §2.2, (12), (14); auch `chatgpt-restprofile-9-11.md`, (14). Für das erste Budget hat \(P\circ\mathrm{mul}(b_0)\) auf \(S\cap F^\Omega\) Bilddimension höchstens \(q_\Omega\) und Kerndimension höchstens \(d\), da \(S\subset K'\) und \(\dim(S\cap\ker(P\circ\mathrm{mul}(b_0)))=d\) (`uebergabe-chatgpt.md`, §4.3, L1; `erkundung/steigung-150-31/lean/paket-1/SlopeBrentFixed.lean`, dort der Schnittsatz zu \(S\cap L_0\)). Das zweite Budget gilt für den festen skalierten Rahmen; die Quelle benötigt weder FE noch eine Ableitung. Damit ist der geometrische Eingang in beiden Fällen auf denselben skalierten Rahmen anwendbar.

## 2. Warum der Kubikfilter für jede binäre Länge gilt

**Hergeleitet (Rahmenwahl).** Sei \(m\ge1\) und wähle eine kürzeste \(\mathbf F_2\)-Zerlegung. Kein linker Faktor ist null, da sonst ein Term entfallen könnte. Sei \((\alpha_t,\beta_t)\) die binäre linke Koeffizientenmatrix der Stelle \(t\), als Paar von Dreierspalten. Gehe nach \(F=\mathbf F_2(y,z)\) für unabhängige Unbestimmte \(y,z\). Ein gemeinsamer innerer Basiswechsel ersetzt die erste Spalte durch \(v_t=\alpha_t+z\beta_t\) und lässt die zweite bei \(\beta_t\). Verwende außen eine invertierbare Matrix \(M\) mit erster Zeile \(\lambda=(1,y,y^2)\), beispielsweise mit den beiden letzten Standardzeilen darunter. Dann ist \(\lambda(v_t)\ne0\): weder \(v_t=0\) noch kann ein nichtnulliges Polynom vom Grad höchstens zwei in \(y\) über \(\mathbf F_2(z)\) verschwinden. Normiere den linken Term durch \(\lambda(v_t)\) und multipliziere seinen Ausgabefaktor damit.

Die Zerlegung bleibt in Länge und Format erhalten: Mit \(D=\left(\begin{smallmatrix}1&0\\z&1\end{smallmatrix}\right)\) substituiert man in der ursprünglichen Multiplikation \((X,Y)=(M^\mathsf{T}X'D^\mathsf{T},D^{-\mathsf{T}}Y')\) und multipliziert die Ausgabe links mit \(M^{-\mathsf{T}}\). Die neue linke Koeffizientenmatrix ist vor der Stellenskalierung \(M[\alpha_t\mid\beta_t]D\). Dies liefert \(a(t)=Mv_t/\lambda(v_t)\), \(b(t)=M\beta_t/\lambda(v_t)\) und den skalierten Rahmen \(a_0=1\). Es wird keine Gleichheit der minimalen Ränge über \(F\) und \(\mathbf F_2\) behauptet: Der Eingang ist die aus \(\mathbf F_2\) stammende Zerlegung **derselben Länge**.

**Übernommen, danach in der gewählten Normierung hergeleitet.** Das Kubik-Lemma steht in `erkundung/char2-allgemein/chatgpt-m17-f2-abschluss.md`, §2, (1)–(2), und die Gegenrechnung in `erkundung/char2-allgemein/fable-gegenlesung-m17-abschluss.md`, §§1–3. Für \(F_{ij}(X)=X_iX_j(X_i+X_j)\) gilt stellenweise
\[
 F_{ij}(v_t)=z(1+z)(\alpha_{t,i}\beta_{t,j}+\alpha_{t,j}\beta_{t,i}).
\]
Die drei Faktoren links sind genau dann die drei von null verschiedenen Werte \(1,z,1+z\), wenn die beiden binären Zeilenpaare verschieden und nichtnullig sind. In diesem Fall ist ihr Zweierminor eins; in den übrigen Fällen sind beide Seiten null.

Nach Auswertung von \(F_{ij}\circ M^{-1}\) an \(a(t)\) erhalten wir die binären Normalenkomponenten mal den gemeinsamen Stellenfaktor \(z(1+z)/\lambda(v_t)^3\). Für die bewegte Normale \(a(t)\times b(t)\) ist die entsprechende Änderung der feste invertierbare Kofaktorwechsel von \(M\) und die Stellenskalierung \(\lambda(v_t)^{-2}\), denn \(D\) hat Determinante eins. Somit ändert der Wechsel von den Normalen zu den drei Kubiken den Rang der gewichtet summierenden Abbildung auf \(W^3\) nicht. Die Kubikwerte sind auf \(Y\) null. Aus \(WP_1\subseteq H,\ HP_1\subseteq J,\ JP_1=S\) folgt \(WP_3\subseteq S\); die Kubikmultiplikate liegen also in \(S\cap F^\Omega\).

**Hergeleitet.** Die Normalenabbildung auf \(W^3\) ist bis auf Reihenfolge und Vorzeichen \(\Theta\Delta\), wobei
\[
 \Delta(f,g,k)=(a_1f+a_2g,-f+a_2k,-g-a_1k).
\]
Ihr Zwischenbild liegt in \(J^3_0\): Die Komponenten gehören zu \(H\subseteq J\), und die Summe mit Gewichten \(1,a_1,a_2\) ist null. Der Kern von \(\Delta|_{W^3}\) besteht aus \((a_2k,-a_1k,k)\) mit \(k\in I\). Da \(\Theta\) auf \(J^3_0\) injektiv ist, hat die Abbildung Rang \(3s-w\). Mit den übernommenen Budgets folgt
\[
 2s\le 3s-w\le u_S\le d+q_\Omega\le g+2d.
\]
Diese Herleitung ist unabhängig von \(m\), \(r\) und einem Profilfilter für bestimmte Längen.

## 3. Der Schluss, einschließlich \(s=0\)

**Hergeleitet.** Unter DIM2 ist der ganzzahlige Kubikrest \(\kappa=g+2d-2s\ge0\). Aus DIM2 und \(x=5r-24m\) folgt exakt
\[
\begin{aligned}
 8x-3m&=10g+15d+15e+5h_*-5s=5(8r-39m),\\
 2(8r-39m)&=3g+4d+6e+2h_*+\kappa .
\end{aligned}
\]
Jeder Summand rechts ist nichtnegativ. Das liefert \(3m\le8x\) bzw. \(39m\le8r\). DIM1 ordnet die Profildaten und gibt insbesondere \(x\ge0\); für diese letzte Linearkombination genügt **DIM2** zusammen mit der Nichtnegativität. Keine obere Schranke für \(r\) nötig.

**Hergeleitet.** Bei \(s=0\) ist auch \(w=0\). Der Kubikfilter liefert dann keine neue Einschränkung, aber DIM2 liest sich direkt als \(8x-3m=10g+15d+15e+5h_*\ge0\). Es wird kein zusätzlicher Satz über entartete Profile gebraucht. Der Profilebene nach kann Gleichheit nur bei \(s=g=d=e=h_*=0\) eintreten; dann folgen \(8\mid m\) und \(v=x=3m/8\) aus DIM1. Das behauptet nicht, dass die Gleichheitsprofile realisierbar sind. Für \(m=0\) (falls zugelassen) ist die Schranke trivial. Für \(m\ge1\) ist \(r=R_{\mathbf F_2}\) in der Rahmenwahl gewählt, womit die Rangschranke folgt.

**Übernommen (Vergleichsdaten, nicht Beweiseingänge).** `erkundung/stand.yml`: B-043 unten \(34R\ge165m\), B-040 \(5R\ge24m+7\) für \(m\ge12\). **Hergeleitet:** \(39/8>165/34\). Gegenüber B-040 ist die reelle Schranke bei \(3m>56\), also ab \(m=19\), größer. **Nachgerechnet:** Nach Aufrundung gewinnt \(39/8\) erstmals bei \(m=22\) (108 statt 107) und bei \(m=23\) (113 statt 112); etwa bei \(m=24,25,26\) herrscht nochmals Gleichstand.

## 4. Reproduktion

**Nachgerechnet.** Anhang `chatgpt-steigung-39-8-pruefer.zip`: `profil39.py` und `ausgabe.txt`. Aufruf `python3 profil39.py` (nur Standardbibliothek, ohne `-O`). Anders als Fables Längenschleife erzeugt das Programm Profile aus \(v,g,d,e,h_*,s\): Es rekonstruiert \(m,r\), prüft beide ursprünglichen DIM-Identitäten, testet alle zulässigen ganzzahligen Profile in der angegebenen Box und prüft zusätzlich die Koeffizienten des symbolischen Zertifikats. Die Begrenzung \(r\le5m\) betrifft nur die Rechnung; Tupel mit \(r>5m\) erfüllen das Ziel ohnehin. Die Box liefert 4.970.153 DIM-Profile, davon 979.258 mit schwachem Kubikfilter, darunter 89.122 mit \(s=0\). Die Rechnung testet Profilarithmetik, nicht die Realisierbarkeit per Brent. Der allgemeine Beweis ist die Rechnung in §3.

