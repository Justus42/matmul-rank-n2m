Außerhalb der Stufen, ungeprüft, kein Status.

# Moonshot 525: Dreifachbüschel bei Länge 38 — Teilresultat und Abbruch

**hergeleitet.** Das Matrixbüschel und die exakte Defektbilanz übertragen sich auf alle drei Nebenrichtungen, charakteristikfrei. Die Projektion der alternierenden Augmentation liefert einen zusätzlichen Defektparameter. In T3 folgt sogar, dass sämtliche unteren Blöcke den gesamten dreidimensionalen Spann der Kernbilder vernichten; in T2 gilt dasselbe, sofern der Sternüberschuss höchstens eins ist. Insgesamt werden zehn der 45 T-Zahlenprofile ausgeschlossen. Das ist keine Klassifikation der übrigen 35 Profile. Für alle drei T-Gruppen existieren abstrakte Büschel, welche die übertragenen Identitäten, Ranggrenzen und Defektbilanzen erfüllen. Der Ansatz schließt daher keine der drei Gruppen vollständig. Der erste fehlende Schritt ist eine zusätzliche Restriktion aus der koordinatenweisen Produktnormalform bzw. den Brent-Identitäten, nicht ein Fehler im Schurkomplementargument. Die Zielschranke 39 ist nicht bewiesen. Teilfrage 2 (V) wird gemäß Abbruchregel nicht bearbeitet.

## 1. Lesestand und Eingänge

**übernommen (Quelle).** Repo `Justus42/matmul-rank-n2m`, ausschließlich lesend am vom Auftrag vorgegebenen Commit `f1bb8151edb5ccd674f28af5d4727bdbc32d84b6`. Gelesen wurden:

- [chatgpt-525-r38-sternprofile.md](https://github.com/Justus42/matmul-rank-n2m/blob/f1bb8151edb5ccd674f28af5d4727bdbc32d84b6/erkundung/n2n/chatgpt-525-r38-sternprofile.md), insbesondere §§1–4, Blob `ef374412dad77493e32bceff3a33a96a206e1180`.
- [begleitchat-lesenotiz-525.md](https://github.com/Justus42/matmul-rank-n2m/blob/f1bb8151edb5ccd674f28af5d4727bdbc32d84b6/erkundung/n2n/begleitchat-lesenotiz-525.md), vollständiger Text. Die Notiz betrifft ursprünglich Länge 37 und nennt ihren damaligen Lesestand `2dcf30e`.
- [chatgpt-n4-beweisfassung.md](https://github.com/Justus42/matmul-rank-n2m/blob/f1bb8151edb5ccd674f28af5d4727bdbc32d84b6/erkundung/n2n/chatgpt-n4-beweisfassung.md), §§2–4 (Normalform, Rückkehr, QS, Zweikernbarriere, MP, Def, Qmin, SI), Blob `e8e96827214fd00be3abf983934231fcebbe6e37`. Deren eigene Quellenbilanz nennt den früheren Lesestand `d81a553602e79e337d34a9f20d846c3851f364ce`.

**übernommen (Quelle).** Die Normalform und Yangs Gleichung (1) werden wie in den Profilen §1 verwendet (dort: Jason Yang, arXiv:2609.14393v3, Gleichung (1), Lemmata 11 und 14). Keine erneute externe Literaturprüfung. Über $F=K(z)$ gilt $X=Y=F^5$, $\Psi(x,y)=a(x)\odot b(y)$, $W\Psi=0$, $\dim\ker W=13$, $J=\Psi(x_0,Y)$ mit $\dim J=5$, $Q=\ker W/J$ mit $\dim Q=8$. Die vier Abbildungen $f_i(y)=[\Psi(x_i,y)]$ für $i=1,2,3,4$ haben gemeinsamen Bildspann der Dimension $l$, alternierende Augmentation vom Rang $h$, und $f_1$ hat maximalen Rang $\rho$. Die T-Gruppen haben $\rho=4$, $N=\ker f_1$ eindimensional, $D=\bigcap_i\ker f_i=0$. Das Budget lautet

$$ h-l\le12,\qquad h-l\ge8+\delta,\qquad \delta=\dim\sum_{i=2}^4 f_i(N)\in\{1,2,3\}. $$

**hergeleitet.** Zur Einordnung von Q: Für $0\ne y\in D$ konstruiert die Rückkehridentität aus der Vorlage §3.1 die injektive Abbildung $E_y:X\to Y$ mit $b(E_yx)=\mu_y\odot a(x)$. Das Argument für (QS) aus §3.2 ist dimensionsunabhängig: Eine verschwindende gewichtete Quadrik impliziert mit (R) die Gleichung $(Q_0+Q_0^T)E_y^T=0$. In Charakteristik zwei verschwindet auch der verbleibende Frobenius-Diagonalteil, weil die aktiven Linearformen $a_j$ den Dualraum spannen. Somit liegen 15 unabhängige gewichtete Quadriken in $\ker W$, denn jedes Produkt $\mu_y\odot a(x)\odot a(x')=\Psi(x,E_yx')$ liegt dort. Das widerspricht $\dim\ker W=13$. Q ist damit über denselben Beweiseingang ausgeschlossen; die neue Untersuchung unten betrifft ausschließlich T.

## 2. Dreifachbüschel und Defektbilanz

**hergeleitet.** Da $D=0$, ist $U=Y/D=Y$. Setze $I=\operatorname{im}f_1$, wähle $Y=P\oplus N$, $Q=I\oplus Q'$, und identifiziere $I\simeq P$ durch $f_1|_P$. Beide Räume $P,Q'$ haben Dimension vier. Für $i\in\{2,3,4\}$ schreibe

$$ f_1=\begin{pmatrix}1&0\\0&0\end{pmatrix},\qquad f_i=\begin{pmatrix}A_i&B_i\\ C_i&Z_i\end{pmatrix}. $$

Sei $G=F^3$ der Raum der drei Nebenrichtungen und für $g=(g_2,g_3,g_4)$ sei $f_g=\sum g_if_i$ (analog für die Blöcke). Die Maximalität von $\rho$ impliziert $\operatorname{rk}(f_1+\lambda f_g)\le4$. Über dem unendlichen $F$ verschwinden die entsprechenden Minoren als Polynome. Der Schurkomplementblock über $F(\lambda)$ ist

$$ \lambda Z_g-\lambda^2 C_g(1+\lambda A_g)^{-1}B_g=0. $$

Die ersten drei Koeffizienten liefern für jedes $g$

$$ Z_g=0,\qquad C_g B_g=0,\qquad C_g A_g B_g=0.\tag{MP3} $$

Insbesondere gelten für jedes Indexpaar $i\ne j$

$$ C_iB_i=0,\qquad C_iB_j+C_jB_i=0.\tag{MPmix3} $$

Dies erfordert keine Division durch zwei und gilt auch in Charakteristik zwei. Die Expansion liefert bei Bedarf alle höheren Koeffizienten $C_g A_g^k B_g=0$; es wird kein davon unabhängiger Schluss behauptet.

**hergeleitet.** Setze $T_i=\operatorname{im} B_i\subseteq P$, $R_i=\operatorname{im}C_i\subseteq Q'$, $T=\sum_iT_i$, $R'=\sum_i R_i$, $q=\dim R'=l-4$. Wegen $Z_i=0$ ist $\delta=\dim T$. Definiere

$$ \epsilon_i=4-\dim T_i-\dim R_i,\quad e_T=\sum_i\dim T_i-\delta,\quad e_R=\sum_i\dim R_i-q. $$

Alle fünf Größen sind nichtnegativ: $T_i\subseteq\ker C_i$ folgt aus MP3; die beiden übrigen Defekte sind die Kerndimensionen der jeweiligen Summenabbildungen. Die exakte Dreifachbilanz ist

$$ \boxed{12-\delta-q=\sum_{i=2}^4\epsilon_i+e_T+e_R.}\tag{Def3} $$

Hier sind $e_T,e_R$ bewusst nicht als Summe der drei paarweisen Schnittdimensionen definiert: Bei drei Räumen wäre dies im Allgemeinen falsch. Beispielsweise können drei verschiedene Geraden in einer Ebene paarweise disjunkt sein und dennoch einen Summendefekt haben.

**hergeleitet.** Das unmittelbare Analogon der alten Null-Defekt-Stelle liefert nur $q\le12-\delta$. Da $q\le4$, ist die linke Seite von Def3 mindestens $12-3-4=5$. Sie kann in keiner T-Gruppe null sein. Genau hier ist der direkte alte Ausschluss über die verschwindenden Einzeldefekte nicht übertragbar. Wir verschärfen im selben Büschelansatz die Bilanz durch die Projektion der sechs alternierenden Komponenten.

## 3. Restaugmentation und verschärfte Profilgrenzen

**hergeleitet.** Schreibe die sechs freien Eingänge der alternierenden Augmentation als $v_{ij}\in Y$ für $1\le i<j\le4$. Die $i$-te Ausgabe ist $\sum_{j>i}f_jv_{ij}-\sum_{j<i}f_jv_{ji}$. Die drei Sternkanten $12,13,14$ ergeben das Bild $S_H$. Projektion auf die Komponenten 2,3,4 hat auf dem Sternbild Bild $I^3$ und Kern $\sum_{i=2}^4 f_i(N)$ in Komponente 1. Daher

$$ \dim S_H=12+\delta. $$

Projiziere die letzten drei Ausgaben modulo $I$. Der Stern verschwindet, und die übrigen drei Kanten ergeben genau die Abbildung

$$ H_C:P^3\to (Q')^3,\quad (u_{23},u_{24},u_{34})\mapsto(C_3u_{23}+C_4u_{24},-C_2u_{23}+C_4u_{34},-C_2u_{24}-C_3u_{34}). $$

Setze $t=\operatorname{rk}H_C$ und $e=h-l-8-\delta$. Damit

$$ h\ge12+\delta+t,\qquad 0\le e\le4-\delta,\qquad t\le q+e.\tag{S3} $$

**hergeleitet.** Setze $\kappa=\max_{g\in G}\operatorname{rk} C_g$. Nach einem Basiswechsel in $G$ sei $C_2$ maximalrangig. Der Teilstern aus den Kanten 23 und 24 in $H_C$ hat Rang mindestens $2\kappa$, da seine letzten beiden Ausgaben unabhängig $\operatorname{im} C_2$ durchlaufen. Projiziere diese beiden Ausgaben modulo $\operatorname{im} C_2$. Der Teilstern verschwindet; Kante 34 liefert den gestapelten Rang von $(\bar C_4,-\bar C_3)$. Der Summenspann der beiden Bilder modulo $\operatorname{im}C_2$ hat Dimension $q-\kappa$, also ist dieser gestapelte Rang mindestens $\lceil(q-\kappa)/2\rceil$. Folglich

$$ t\ge2\kappa+\left\lceil\frac{q-\kappa}{2}\right\rceil=\left\lceil\frac{3\kappa+q}{2}\right\rceil.\tag{HC} $$

Da $q\le3\kappa$, folgt insbesondere $t\ge q$. Kombiniert mit S3:

$$ \boxed{\lceil q/3\rceil\le\kappa\le\left\lfloor\frac{q+2e}{3}\right\rfloor.}\tag{Kappa} $$

**hergeleitet.** Für $e=0$ erzwingt Kappa $q=3\kappa$. Weil $0\le q\le4$, bleiben bei Sternüberschuss null nur $q=0$ oder $q=3$. Das entfernt in jeder der Gruppen T1,T2,T3 die drei Fälle $q=1,2,4$ bei minimalem $h$. Es entfernt noch keine ganze Gruppe.

## 4. Gemischter Koeffizient auf dem Kernbildspann

**hergeleitet.** Wähle $0\ne n_0\in N$ und schreibe $b_g=B_gn_0$. Die Abbildung $g\mapsto b_g$ ist surjektiv auf $T$ vom Rang $\delta$. Durch MPmix3 ist $(g,g')\mapsto C_g b_{g'}$ alternierend, denn $C_g b_g=0$. Ist $b_g=0$, so gilt auch $C_g b_{g'}=-C_{g'}b_g=0$ für alle $g'$. Die Abbildung faktorisiert daher in beiden Argumenten über $T$ und induziert eine wohldefinierte lineare Abbildung

$$ \omega:\Lambda^2T\longrightarrow Q',\qquad \omega(b_g\wedge b_{g'})=C_g b_{g'}.\tag{Omega} $$

Setze $S=\operatorname{im}\omega$, $s_\omega=\dim S$. Es gilt $S\subseteq R'$ und $C_i(T)\subseteq S$. Für $\delta=1$ ist bereits $S=0$. Für $\delta=2$ gilt $s_\omega\le1$, für $\delta=3$ gilt $s_\omega\le3$.

### 4.1 Fall $s_\omega=1$

**hergeleitet.** Auf $G$ ist Omega eine nichtnull alternierende skalare Form mit Werten in der Geraden $S$. Wähle eine Basis $g_2,g_3,g_4$ von $G$ mit $\omega(b_2\wedge b_3)=w\ne0$ und $g_4$ im Radikal. Solch eine Basis existiert in jeder Charakteristik durch Wahl eines nichtentarteten zweidimensionalen Paares und seines orthogonalen Komplements. Dann ist $C_2b_3=w$, $C_3b_2=-w$, $C_4(T)=0$. Kante 23 mit Eingängen $b_2,b_3$ liefert unabhängig die erste und zweite $S$-Komponente; Kante 24 mit $b_3$ liefert die dritte. Somit gilt $H_C(T^3)=S^3$ (die Basis von $G$ darf gewechselt werden, weil die alternierende Augmentation als Kontraktion mit der Abbildungsfamilie unter einem Basiswechsel durch invertierbare Transformationen an Ein- und Ausgabe transformiert wird).

**hergeleitet.** Modulo $S$ hat die Familie $C_i$ Bildspann $q-1$. Die Restaugmentation modulo $S$ hat nach HC mindestens Rang $q-1$ (HC gilt für beliebige drei lineare Abbildungen, auch für diese Quotienten). Weil $S^3$ bereits im Bild liegt, ergibt sich

$$ t\ge3+(q-1)=q+2.\tag{Omega1} $$

S3 erzwingt $e\ge2$. Insbesondere ist dieser Fall in T3 unmöglich, und in T2 nur bei maximalem Überschuss $e=2$ nicht ausgeschlossen.

### 4.2 Fall $s_\omega\ge2$

**hergeleitet.** Hier muss $\delta=3$ gelten, also ist $G\to T$ ein Isomorphismus. Projiziere $Q'$ so auf einen zweidimensionalen Raum, dass die induzierte Abbildung $\Lambda^2 T\to F^2$ surjektiv ist. Ihr Kern ist eine Gerade. Jeder nichtnull Bivektor in einem dreidimensionalen Raum ist zerlegbar (etwa durch Wahl eines Basisvektors mit nichtnull Koeffizient im Bivektor und Faktorisierung des entsprechenden Keilprodukts). Wähle daher eine Basis $b_2,b_3,b_4$ von $T$ so, dass der Kern von $b_2\wedge b_3$ erzeugt wird. Wähle die zugehörige Basis in $G$. In der zweidimensionalen Ausgabe sind dann

$$ C_2b_3=0,\quad C_2b_4=u,\quad C_3b_4=v,\quad C_4b_2=-u,\quad C_4b_3=-v $$

mit unabhängigen $u,v$; die umgekehrten Paare haben die entgegengesetzten Vorzeichen. Kante 24 mit $b_2,b_3$ liefert die gesamte erste Ausgabekomponente, Kante 34 mit $b_2,b_3$ die gesamte zweite; Kanten 24 und 34 mit $b_4$ liefern die gesamte dritte. Also hat schon die eingeschränkte und projizierte Restaugmentation Rang sechs. Damit $t\ge6$. In T3 fordert S3 dagegen $t\le q+1\le5$. Widerspruch.

### 4.3 Konsequenz

**hergeleitet.** In T3 gilt notwendig $s_\omega=0$; in T2 bei $e\le1$ ebenfalls; in T1 trivialerweise immer. Damit

$$ \boxed{ C_i(T)=0\quad (i=2,3,4)\qquad\text{in T3, sowie in T2 bei }e\le1.}\tag{Tann} $$

In T3 ist $\dim(P/T)=1$. Somit $\kappa\le1$ und $q\le3$; insbesondere ist auch $q=4,e=1$ ausgeschlossen. Die gemischten Koeffizienten haben also einen echten zusätzlichen Strukturgewinn erbracht, obwohl Def3 nicht scharf wird.

## 5. Exakte Bilanz der hier ausgeschlossenen Zahlenprofile

**hergeleitet.** Die ursprünglichen Profile sind durch $(\delta,q,e)$ mit $q=0,1,2,3,4$ und $e=0,\ldots,4-\delta$ parametrisiert; $l=4+q$, $h=l+8+\delta+e$. Entfernt werden genau die nach Kappa bzw. Tann in diesem Bericht explizit ausgeschlossenen Tupel. Weitere Konsequenzen der Identitäten werden nicht als erschöpfend klassifiziert.

| Gruppe | Vorher | Durch Kappa ($e=0$, $q=1,2,4$) | Zusätzlich durch Tann | Noch nicht ausgeschlossen |
|---|---:|---|---|---:|
| T1 | 20 | IDs 20, 34, 62 | — | 17 |
| T2 | 15 | IDs 24, 38, 66 | — | 12 |
| T3 | 10 | IDs 27, 41, 69 | ID 70 | 6 |
| Summe | 45 | 9 | 1 | 35 |

**hergeleitet.** Für T3 verbleiben konkret $q\in\{0,3\}$ bei $e=0$ sowie $q\in\{0,1,2,3\}$ bei $e=1$. Die sechs IDs sind 13, 14, 28, 42, 55, 56. Die Zählung ist direkt aus den Intervallen vorgenommen, ohne Programm. Q (25 Profile) wird wie in §1 durch QS ausgeschlossen; V (12 Profile) bleibt unberührt. Somit sind von den ursprünglichen 82 Zahlenprofilen insgesamt 35 ausgeschlossen (25 aus Q und zehn aus T); 47 sind durch diesen Bericht nicht ausgeschlossen.

## 6. Offene Stelle: ein abstraktes Büschel für jede T-Gruppe

**hergeleitet.** Der folgende Gegenstand ist ein Gegenbeispiel zur Suffizienz der abstrakten Büschelbedingungen, ausdrücklich kein Multiplikationsverfahren und kein Gegenbeispiel zur Zielschranke. Es existiert sogar bei $q=3$ und $e=0$ für jede der drei T-Gruppen.

Wähle $P=P_0\oplus Fp_*$ mit $\dim P_0=3$, $N=Fn_0$, und $Q'=F^4$ mit unabhängigen $w_2,w_3,w_4$. Wähle $b_2,b_3,b_4\in P_0$, deren Spann Dimension $\delta$ hat (für $\delta=1,2,3$ jeweils möglich). Setze $\phi(P_0)=0$, $\phi(p_*)=1$ und

$$ f_1(p,n)=(p,0),\qquad f_i(p,\eta n_0)=(\eta b_i,\phi(p)w_i),\quad i=2,3,4.\tag{Ex} $$

Die Gleichungen gelten auf $P\oplus N$ mit Ausgabe $P\oplus Q'$. Es sind $A_i=Z_i=0$, $B_in_0=b_i$, $C_i=w_i\phi$. Somit verschwinden alle $C_iB_j$ einzeln, ebenso sämtliche höheren Schurkomplementkoeffizienten; Tann gilt. Def3 gilt exakt. Für jede Linearkombination $af_1+f_g$ mit $a\ne0$ ist der Schurkomplementblock null, also der Rang genau vier. Bei $a=0$ ist der Rang höchstens zwei. Somit ist der maximale Rang vier. Der gemeinsame Kern ist null: $f_1$ erzwingt $p=0$, und mindestens ein $b_i\ne0$ erzwingt $\eta=0$.

**hergeleitet.** Die Wahl von $f_1$ ist kein unzulässiger spezieller Rangfall für den Parameter $\delta$. Für $a\ne0$ ist der Kern von $af_1+f_g$ die Gerade durch $(-a^{-1}b_g,n_0)$. Auf diesem Vektor spannen die Bilder aller vier Abbildungen genau $T\subseteq P$, da die unteren Blöcke $b_g\in P_0$ vernichten. Der Wert $\delta$ ist also auch bei einer generischen maximalrangigen Richtung derselbe.

**hergeleitet.** Hier ist $q=3$, $l=7$. Die projizierte Restaugmentation $H_C$ hängt von den drei Skalaren $\phi(u_{23}),\phi(u_{24}),\phi(u_{34})$ ab; wegen der Unabhängigkeit der $w_i$ ist die Abbildung dieser drei Skalare injektiv. Also $t=3$. Die Restkanten mit Eingängen aus $P_0$ verschwinden. Diejenigen mit Eingängen aus $Fp_*$ liefern ausschließlich die drei projizierten Bildrichtungen in den letzten Ausgaben. Die Restkanten mit Eingängen aus $N$ liefern ausschließlich $P_0$-Werte in den letzten Ausgaben. Diese liegen bereits im Sternbild: Sie sind mittels der $f_1$-Blöcke des Sterns realisierbar, wobei die zugehörigen Eingänge in $P_0$ liegen und daher keine erste Ausgabe erzeugen. Folglich

$$ h=\dim S_H+t=12+\delta+3=15+\delta,\qquad h-l=8+\delta\le12. $$

Das sind die Profile $(\rho,l,h,\delta)=(4,7,16,1),(4,7,17,2),(4,7,18,3)$, IDs 48, 52 und 55. Alle drei haben $e=0$. Auch das einfachere Modell $C_i=0$ bei sonst denselben Definitionen erfüllt die abstrakten Bedingungen (dann $q=0$, $h=12+\delta$), ist für die Barriere aber nicht nötig.

**offen.** Ex ist nur ein Modell linearer Abbildungen. Es ist nicht gezeigt und wird nicht behauptet, dass diese Abbildungen aus einem Zerlegungssystem $[a(x_i)\odot b(y)]$ mit starker Normalisierung und sämtlichen Brent-Gleichungen stammen. Insbesondere können zusätzliche Bedingungen der tatsächlichen Produktnormalform die Modelle ausschließen. Die konkrete Lücke liegt daher beim Übergang von den nun bewiesenen Rang-, Defekt- und Vernichtungsbedingungen zu einer solchen zusätzlichen Bedingung, die beispielsweise das Profil $(4,7,18,3)$ ausschließt. Ein Widerspruch allein aus der übertragenen Defektbilanz und der maximalen Rangbedingung ist durch Ex widerlegt.

**hergeleitet.** Der direkte Gebrauch der übrigen Kernwerkzeuge aus der Vorlage repariert die Lücke nicht: (QS), (Qshort) und (Qmin) verlangen einen nichtnull gemeinsamen Kern (bei Qmin genau Dimension eins); in T ist $D=0$. Die alte Kopplung über $G_i(D)$ liefert dort nur den Nullraum. (SI) war an die Gleichheit für eine einzelne Restkante und disjunkte Bilder zweier Blöcke gebunden. Ex besitzt sogar gemeinsame untere Kerne $P_0$, paarweise und insgesamt unabhängige untere Bildgeraden und invariantes $P_0$ unter allen $A_i$; die analoge Invarianz allein genügt somit nicht. Dies ist keine Widerlegung eines stärkeren Satzes, der zusätzlich die tatsächliche Brent-Normalform verwendet.

## 7. Abbruch

**offen.** Teilfrage 1 ist nach dem ersten Büschel-/Defektansatz nicht geschlossen. Daher keine Untersuchung von Gruppe V, auch nicht unter Transposition oder alternierender Augmentation mit weiteren Eingängen. Keine Behauptung $R_K(\langle5,2,5\rangle)\ge39$. Die übernommene Ausgangsuntergrenze 38 wird nicht geändert. Keine Rechnersuche, kein Lean, keine Arbeit an anderen Formaten, keine Kontaktaufnahme, keine Einreichung und keine Repo-Änderung. Dieser Bericht bedarf einer unabhängigen Gegenlesung.
