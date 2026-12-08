Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: Fable — Rang-zwei-Kosten und Konik-Rahmen

**Lesestand:** `Justus42/matmul-rank-n2m`, `main`, Commit [`51fccfa13f86faeb7717f9d4de6cc99bef14d710`](https://github.com/Justus42/matmul-rank-n2m/commit/51fccfa13f86faeb7717f9d4de6cc99bef14d710), Merge PR #765, 08.12.2026. Nur Gegenlesung der fünf Kontrollpunkte.

| Kontrollpunkt | Urteil | Korrektur oder fehlender Satz |
|---|---|---|
| 1 — §1.1–1.4, Äquivalenz | **hergeleitet (Prosa)** — trägt in beiden Richtungen | $y\ne0$, $w_y\ne0$ in (1.3) ausdrücklich voraussetzen; die Abflachung als Identität in passend geordneten Koordinaten verwenden. |
| 2 — §1.5, (KR) | **hergeleitet (Prosa)** — trägt | Gruppierung nach projektiven $y$-Punkten, mit konsistent normalisierten Repräsentanten; Surjektivität benutzt auch (i) und die volle Anzahl der Rahmendaten. (KR) ist eine notwendige Folgerung, kein Ersatz für (iii). |
| 3 — §1.6, Kronecker-Form | **hergeleitet (Prosa)** — Kriterium und Verluste stimmen | Eigenwert $\infty$ einschließen, nicht-rationale Primärblöcke über $K$ verstehen; $L_0^T$ ist durch die horizontale Surjektivität ausgeschlossen. Zeilenspann ohne Zulässigkeitsfilter. |
| 4 — §3.1–3.2, 24/25-Kern | **hergeleitet (Prosa)** — Anbau und explizite Wahl tragen, unter der übernommenen Sechserkern-Prämisse | **übernommen (Quelle)** — Existenz des F₂-Sechserkerns mit $\dim F=17$; kein Rohdatenzeuge in der erlaubten Lesebasis. **Charakteristik 2.** |
| 5 — §2, §4, Schwelle und Minoren | **hergeleitet (Prosa)** — beide Rechnungen tragen | Schwelle nur unter $\Delta_A\le4x$ im gemeinsamen Rahmen; bei Rest $O(1)$ asymptotische Aussage. Minorenargument über dem generischen Punkt der Ebene, nicht bloß über rationalen Punkten. |

## 1. Exakter Kern und Konik-Rahmen (§1.1–1.4)

**hergeleitet (Prosa)** — Die Spurdualität in (1.1) ist korrekt. Die Paarung zwischen $K^{m\times3}$ und $K^{3\times m}$ durch $\langle C,N\rangle=\operatorname{tr}(CN)$ ist nichtausgeartet. Die Blockgleichungen

$$B_uC_tA_u=\delta_{tu}I_2$$

sind äquivalent zu

$$\langle C_t,A_u ZB_u\rangle=\delta_{tu}\operatorname{tr}Z\qquad(Z\in M_2(K)).$$

Wegen $M_2=\mathfrak{sl}_2\oplus K E_{11}$ ist dies gerade die Forderung, dass $C_t$ auf $W_0$ verschwindet und auf $M_u=A_uE_{11}B_u$ den Wert $\delta_{tu}$ hat. Solche Funktionale existieren genau bei Unabhängigkeit der Klassen $M_u+W_0$. Die $C_t$ sind selbst unabhängig, denn Auswertung an den $M_u$ isoliert jeden Koeffizienten. Also $\dim X=3m-\ell$ und $W_0\subseteq X$. Die Diagonalgleichung erzwingt jeweils Rang 2 für $A_u$ und $B_u$.

**hergeleitet (Prosa) — Charakteristik 2:** Das Argument verwendet keine Division durch 2. Gerade $\operatorname{tr}E_{11}=1$ macht die Zerlegung auch bei $I_2\in\mathfrak{sl}_2$ korrekt.

**hergeleitet (Prosa)** — Zu (1.2): Ordnet man die drei Indexmengen so, dass die gesplittete Zielabflachung die Identität auf $V=K^2\otimes K^{3\times m}$ ist, gilt im Nullüberschuss $LR=I_{6m}$ und wegen der Quadratischheit auch $RL=I_{6m}$. Dies ist die Normalisierung von $P=LR$ in der Wegekarte §1.5 und Antigravity §1. Die Blockzeilen sind $e_j^*\otimes C_t$ für $j=1,2$. Ihr gemeinsamer Annullator ist $K^2\otimes X$. Die $6m-2\ell=2\dim X$ Rang-eins-Spalten liegen darin und sind unabhängig, also eine Basis. Für eine solche Spalte sind die zwei Komponenten tatsächlich $x_s b_{s,j}^T$ mit gemeinsamem $x_s$.

**hergeleitet (Prosa)** — Zu (1.3): Fixiere $y\in K^{1\times2}\setminus\{0\}$ und einen **nichtverschwindenden** Erzeuger $w_y$ von $\ker y$. Beispielsweise für $y=(a,b)$ ist $w_y=(-b,a)^T$. Dann hat $w_y y$ Spur null, und folglich ist $W_y\subseteq W_0$. Der Erzeuger hängt bei dieser Wahl quadratisch von $(a,b)$ ab; die Bedingung $\bar c\perp W_y$ ist unabhängig von der Wahl des Erzeugers und von der Skalierung von $y$.

Eine Produktzeile $y\otimes C$ annulliert den gesamten Rang-zwei-Spaltenraum $W$ genau bei $y B_u C A_u=0$ für alle $u$. Die Einschränkungsabbildung auf $X$ ist surjektiv und hat Kern $S$, denn $X=S^\perp$. Ist $\bar c$ ein Funktional auf $X$ mit $\bar c(W_y)=0$, wähle einen Lift $C'$ unter dieser Abbildung. Dann gilt

$$ (y B_u C'A_u) w_y=\langle C', A_u w_y y B_u\rangle=0.$$

Der Annullator von $K w_y$ in $(K^2)^*$ ist $Ky$. Es gibt daher eindeutig $\lambda_u$ mit $y B_u C'A_u=\lambda_u y$. Setzt man $C=C'-\sum_t\lambda_t C_t$, ergibt die Blockgleichung $yB_uCA_u=0$. Zwei solche Lifts unterscheiden sich um $\sum_t a_t C_t$; die gemischten Zeilengleichungen liefern $a_u y=0$, also $a_u=0$. Umgekehrt impliziert eine gemischt-orthogonale Zeile sofort die Annullierung von $W_y$. Damit steht die behauptete Bijektion für jedes feste nichtverschwindende $y$; für Produkttensoren ist die übliche gegenläufige Skalierung ihrer Faktoren zu berücksichtigen. Nulltensoren gehören nicht zu den Rang-eins-Tensoren. Das Argument trägt auch über F₂.

**hergeleitet (Prosa)** — Zu (1.4), insbesondere Rückrichtung: Aus (ii) wählt man die eindeutigen Lifts $C_s$ wie oben. Aus (i) folgt für jeden Block $t$ die Spaltengleichung $B_s C_t x_s=0$; aus den Lifts folgt die Zeilengleichung $y_s B_u C_s A_u=0$. Auf dem Rang-eins-Teil ist die Paarung

$$\langle y_s\otimes C_s,x_{s'}\otimes B_{s'}\rangle
=\bar c_s(x_{s'}y_sB_{s'})=\delta_{ss'},$$

weil das ausgewertete Argument in $X$ liegt. (iii) erzwingt insbesondere die Nichtnullheit von $x_s,B_s,y_s,C_s$. Zusammen mit den exakten Blockgleichungen ergeben die vier Arten von Paarungen die Matrix

$$RL=\begin{pmatrix}I_{2\ell}&0\\0&I_{6m-2\ell}\end{pmatrix}.$$

Da $L,R$ quadratisch sind, ist $LR=I_{6m}$. Hier ist wesentlich, dass $L,R$ aus den vorgeschriebenen Faktorformen bestehen, nicht beliebige duale Matrizen sind. Für den Rang-zwei-Term werden die beiden Spalten von $A_t$ mit den zwei Standardzeilen als Rang-eins-Zerlegung der ersten Linearform eingesetzt; beide verwenden dasselbe $B_t,C_t$. Die Einträge von $LR$ sind dann genau die Koeffizienten der Zielabflachung: in der Indexordnung $(i,j',k)$ gegen $(i',j,k')$ ist der Zieleintrag $\delta_{ii'}\delta_{jj'}\delta_{kk'}$. Die Umordnung der sechs Tensorindizes ist bijektiv. Es bleiben daher keine zusätzlichen Brent-Koeffizienten außerhalb dieser Abflachung. Die Blockpaare ergeben $\ell$ Rang-zwei-Terme, die Rahmendaten $6m-2\ell$ Rang-eins-Terme, insgesamt $6m-\ell$. Die Hinrichtung folgt aus der vorstehenden Basis- und Liftanalyse.

**hergeleitet (Prosa)** — Urteil: Die Äquivalenz trägt für exakte Verfahren, nicht bloß für Grenzrang. Kein zusätzlicher allgemeiner Satz erforderlich. Alle Schritte sind charakteristikfrei.

## 2. Die Kontraktionsaussage (KR) (§1.5)

**hergeleitet (Prosa)** — Fixiere einen projektiven Punkt $[y]$ der Zeilengruppierung. Wähle die $y_s$ der Gruppe alle gleich $y$ (die kompensierende Skalierung der $\bar c_s$ ändert die Produktzeile nicht). Bezeichne ihre Indizes mit $I_y$. Setze $a_j=x_j(yB_j)$ und definiere

$$T_y:X\longrightarrow K^{I_y},\qquad v\longmapsto (\bar c_s(v))_{s\in I_y}.$$

Nach (iii) ist $T_y(a_j)$ für $j\in I_y$ gerade der $j$-te Einheitsvektor; für $j\notin I_y$ ist es null. Insbesondere sind die Erzeuger von $G_y$ unabhängig, $T_y|_{G_y}$ ist ein Isomorphismus und $X_y\subseteq\ker T_y$. Die Rang-eins-Spalten bilden nach Punkt 1 eine Basis von $K^2\otimes X$. Kontraktion mit $y\ne0$ ist surjektiv auf $X$, also $X=X_y+G_y$. Folglich $X_y=\ker T_y$ und $X=X_y\oplus G_y$. Nach (ii) ist $W_y\subseteq\ker T_y=X_y$. Das gibt genau (KR) samt $\dim G_y=f_y$.

**hergeleitet (Prosa)** — Präzisierung: Die Formulierung „aus (ii), (iii)“ setzt den Rahmen aus (1.4), insbesondere (i) und seine volle Länge, voraus. Ohne diese wäre die Behauptung über die Summe $X_y+G_y$ nicht begründet. (KR) extrahiert eine notwendige gruppenweise Bedingung; Fable liefert keine umgekehrte Implikation zu einem vollständigen Konik-Rahmen. Die Einordnung als strengere Information gegenüber dem reinen Summenraumtest ist nachvollziehbar, weil der Test hier die Zuordnung der Spalten zu Zeilengruppen benutzt. V-C1 (B) dokumentiert den Informationsverlust des dortigen linearen Projektortests.

## 3. Zeilenspann und Kronecker-Form (§1.6)

**hergeleitet (Prosa)** — Schreibe $D=K^{m\times3}$, $E=(K^{1\times2})^\ell$ und $\Lambda_y=a\Lambda_1+b\Lambda_2:D\to E$. Der gesamte gemischt-orthogonale Zeilenraum ist

$$W^\perp=\ker H,\qquad H=[\Lambda_1\ \Lambda_2]:D\oplus D\to E.$$

$H$ ist surjektiv, weil die Blockspalten unabhängig sind; alternativ liefert die exakte Blockpaarung eine Rechtsinverse. Ein Produktvektor im Kern ist $(aC,bC)$ mit $C\in\ker\Lambda_y$. Der Zeilenspanntest fragt, ob diese Produktvektoren für $[a:b]\in\mathbb P^1(K)$ den ganzen Kern von $H$ erzeugen.

**hergeleitet (Prosa)** — Unter strikter Äquivalenz des Büschels (konstante invertierbare Links- und Rechtsbasistransformationen) bleiben Produkttensoren und der Test erhalten. In Kronecker-Form zerfallen sowohl der Gesamtkern als auch der Spann der Produktvektoren blockweise: bei festem $y$ ist der Büschelkern die direkte Summe der Blockkerne, und jede Blockkomponente kann auch allein eingesetzt werden. Damit genügt folgende Blockrechnung (Konvention: $L_\varepsilon$ hat $\varepsilon$ Zeilen und $\varepsilon+1$ Spalten).

| Block | $\dim\ker H$ des Blocks | Dimension des Produktspanns | Verlust |
|---|---:|---:|---:|
| Rechtsminimalblock $L_\varepsilon$ | $\varepsilon+2$ | $\varepsilon+2$ bei unendlichem $K$; sonst $\min(|K|+1,\varepsilon+2)$ | $0$ bzw. $\max(0,\varepsilon+1-|K|)$ |
| Linksminimalblock $L_\eta^T$, $\eta\ge1$ | $\eta-1$ | $0$ | $\eta-1$ |
| Rationaler regulärer Jordanblock, Größe $k$ | $k$ | $1$ | $k-1$ |
| Nicht-rationaler regulärer Primärblock, Gesamtgröße $d$ | $d$ | $0$ | $d$ |

**hergeleitet (Prosa)** — Rechtsminimalblock: Die Standardform mit $a,b$ auf zwei Nachbardiagonalen hat für jedes $[a:b]$ vollen Zeilenrang. Ein Kernerzeuger hat, bis auf Vorzeichen und Reihenfolge, die Monome $a^{\varepsilon-i}b^i$ als Koordinaten. Der Produktvektor $(aC,bC)$ enthält die vollständige Monomliste vom Grad $\varepsilon+1$ über eine injektive konstante lineare Abbildung. Dieser Raum hat Dimension $\varepsilon+2$, ebenso $\ker H$. Die Auswertung an verschiedenen projektiven Punkten hat Rang bis zur kleineren Zahl von Punktanzahl und Monomanzahl: in der affinen Karte ist dies Vandermonde, am Punkt $\infty$ ergänzt der letzte Monomkoeffizient die entsprechende Zeile. Damit gilt genau die von Fable genannte Bedingung $|K|\ge\varepsilon+1$ für endliche Körper. Auch $\varepsilon=0$ ist erfasst.

**hergeleitet (Prosa)** — Linksminimalblock: $L_\eta^T(y)$ hat an jedem projektiven Punkt vollen Spaltenrang, also keine nichtnull Produktvektoren. Horizontal zusammengefügt haben die beiden Koeffizientenmatrizen Rang $\eta+1$, sofern $\eta\ge1$; damit ist die Kerndimension $2\eta-(\eta+1)=\eta-1$. $L_0^T$ hätte eine Nullzeile und widerspräche der Surjektivität von $H$. Genau $L_1^T$ ist folglich ohne Verlust.

**hergeleitet (Prosa)** — Reguläre Blöcke: Die horizontale Matrix hat vollen Zeilenrang (in der Standardform besitzt ein Koeffizient eine invertierbare Matrix). Ein rationaler Jordanblock hat an genau einem projektiven Punkt einen eindimensionalen Kern, auch beim unendlichen Eigenwert. Ein Primärblock zu einem irreduziblen homogenen Faktor ohne $K$-rationale Nullstelle hat an keinem $K$-Punkt einen Kern. Seine volle Größe fehlt im Produktspann. Das Argument funktioniert über beliebigem $K$, wenn die reguläre Form über $K$ betrachtet wird; man darf nicht über einem Erweiterungskörper gewonnene Produktzeilen als $K$-Zeilen zählen.

**hergeleitet (Prosa) — Charakteristik 2:** Es gibt keinen zusätzlichen Faktor 2 und keine separaten Vorzeichenbedingungen. Die Vandermonde-Rechnung bleibt gültig. Die Aussage „nur über die Körpergröße“ ist auf die blockweise Verlustrechnung bei gegebenem Kronecker-Typ zu beschränken: Der Kronecker-Typ eines konkreten Büschels kann sich unter Reduktion der Charakteristik selbst ändern.

**hergeleitet (Prosa)** — Urteil: §1.6 ist mit diesen Konventionen korrekt. Es handelt sich um den Spann aller gemischt-orthogonalen Produktzeilen, nicht zwingend der nach Antigravity §1 zulässigen Zeilen. Auch die Erklärung konkreter Tabellenabfälle durch diesen Mechanismus ist ohne Kronecker-Daten der jeweiligen Büschel nur eine mögliche Diagnose; die Tabellen selbst sind hier nicht nachgerechnet.

## 4. Anbau-Lemma und Konfiguration 24/25 (§3.1–3.2)

**hergeleitet (Prosa)** — (3.1) trägt. Für Rang-zwei-Matrizen $A,B$ ist $Z\mapsto AZB$ injektiv (Links- bzw. Rechtsinverse benutzen). Daher hat $T=A M_2 B$ Dimension 4 und zerfällt in $A\mathfrak{sl}_2 B\oplus K AE_{11}B$. Beim Anbau mit $T\cap F=0$ bleibt die Unabhängigkeit der alten $M_u$ modulo $W_0$ erhalten, und $AE_{11}B$ liefert eine zusätzliche unabhängige Klasse modulo $W_0+A\mathfrak{sl}_2 B$. Dies folgt unmittelbar durch Trennung einer etwaigen Relation in die disjunkten Räume $F,T$. Nach (1.1) existieren alle neuen dualen $C_t$; man muss die alten $C_t$ nicht unverändert lassen. $3m-\dim F\ge4$ ist die notwendige Dimensionsbedingung für diesen Anbau, nicht für beliebige Erweiterungen.

**übernommen (Quelle) — Charakteristik 2:** Die Wegekarte §1.5 gibt einen exakten Kern $m=\ell=6$ über F₂ mit $\dim W_0=11$ und $\dim F=17$ an. Der konkrete Satz von Matrizen gehört nicht zur erlaubten Lesebasis; seine Existenz wird hier genau in diesem Umfang übernommen.

**hergeleitet (Prosa)** — Vier Kopien dieses Kerns auf disjunkten Gruppen von sechs Spalten, auch nach unabhängigen Transformationen $g_i$ auf den drei Zeilenkoordinaten, ergeben einen exakten Kern mit $m=24,\ell=24$, $\dim W_0=44$, $\dim F=68$. Innerhalb jeder Gruppe bleibt die Blockpaarung wegen $C_t\mapsto C_tg_i^{-1}$ und $A_u\mapsto g_iA_u$ unverändert; zwischen Gruppen verschwinden die Produkte wegen disjunkter Spaltenträger. $F^\perp$ hat Dimension 4, mit je einem Funktional $\Phi_i=\Phi g_i^{-1}$ auf Gruppe $i$, wobei $\Phi$ ein nichtnull Funktional des Sechserkerns ist.

Für $B=[B^{(1)}|\cdots|B^{(4)}]$ gilt auf $T$

$$\langle\Phi_i,AZB\rangle=\operatorname{tr}(B^{(i)}\Phi_i A Z)=\operatorname{tr}(G_iZ).$$

Da $F$ genau der gemeinsame Kern der vier Funktionale ist, ist $T\cap F=0$ äquivalent zur Injektivität der Abbildung $Z\mapsto(\operatorname{tr}(G_iZ))_{i=1}^4$. Bei Rang 2 für $A,B$ ist dies wegen der nichtausgearteten Spurpaarung auf $M_2$ genau die Unabhängigkeit der vier $G_i$. Dieser Äquivalenzschritt ist korrekt.

**hergeleitet (Prosa) — Charakteristik 2:** Wähle eine nichtnull Zeile $\rho$ von $\Phi$, mit Index $k_0$. Die Gruppe $GL_3(K)$ wirkt transitiv auf nichtnull Zeilen, somit existieren die angegebenen $g_i$ bereits über F₂. Für $A=[e_1\ e_2]$ und $B^{(i)}=v_i e_{k_0}^T$ ist direkt

$$G_i=v_i\rho g_i^{-1} A.$$

Die vier ausgewählten Zeilen nach der Transformation sind $e_1^T,e_1^T,e_2^T,e_2^T$ (in $K^3$), die vier $v_i$ sind $e_1,e_2,e_1,e_2$ (in $K^2$). Also $G_1=E_{11}$, $G_2=E_{21}$, $G_3=E_{12}$, $G_4=E_{22}$. Sie sind eine Basis auch in Charakteristik 2; insbesondere ist die Spurpaarung nicht mit der Spurpaarung eingeschränkt auf $\mathfrak{sl}_2$ zu verwechseln. $A$ und das zusammengesetzte $B$ haben tatsächlich Rang 2 (bei $B$ sind die beiden Einheitsrichtungen in verschiedenen Spaltengruppen vorhanden). Damit greift das Anbau-Lemma. Diese Kontrolle benötigt keine Suche nach einem weiteren Kern.

**hergeleitet (Prosa)** — Nach dem Anbau ist $\ell=25$, $\dim W_0'=44+3=47$, $\dim F'=68+4=72=3m$ und $X=W_0'$ (beide haben Dimension 47). Die unfiltrierte Spaltenbedingung $R_0(S)=X$ folgt wie in §1.6: $\mathfrak{sl}_2$ wird von Rang-eins-Nilpotenten erzeugt, konkret $E_{12},E_{21}$ und $(1,1)^T(1,-1)$. Letztere Matrix besitzt einen nichtnull Diagonalanteil, auch über F₂. Ihre Bilder unter $Z\mapsto A_uZB_u$ spannen $W_0'$. Das gibt den behaupteten linearen Spaltenspann, ohne Aussage über Zulässigkeit oder Rahmen.

**hergeleitet (Prosa)** — Die disjunkte Wiederholung dieses 24er-Kerns gibt für $m=24k$ exakte Blockkerne mit $\ell=25k$, also $\ell-m=k=m/24$. Unter der übernommenen Sechserkern-Prämisse ist damit die reduzierte Implikation „Blockgleichungen allein $\Rightarrow\ell\le m$“ in Charakteristik 2 falsch, mit linearer Lücke. Insbesondere kann eine rein aus den reduzierten Kerngleichungen abgeleitete Kappe $\ell\le m+c\Delta_A+O(1)$ nicht allgemein gelten, wenn $\Delta_A$ den Defektparameter der Kerngleichungen bezeichnet (hier null). Dies ist keine Aussage über die Kappe für vollständige Verfahren.

**offen** — Die konkrete Sechserkern-Prämisse ist in dieser Gegenlesung nicht unabhängig an Matrizen kontrolliert. Für den 24/25-Kern sind Zeilentest, Zulässigkeitsfilter und insbesondere gleichzeitige Biorthogonalität nicht Gegenstand der Rechnung hier. Ohne diese ist weder eine Vervollständigung noch ihr Ausschluss hergeleitet. Fables §3.2 nennt diese Grenze richtig.

## 5. Schwelle $7/6$ und Lemma 4.1 (§2 und §4)

**hergeleitet (Prosa)** — Die Identitäten $r=6m+\Delta_A-\ell$ und $\rho_1=6m+\Delta_A-2\ell$ ergeben sofort die in §2 genannten äquivalenten Kappen. Insbesondere ist $\ell\le m+c\Delta_A$ gleichwertig zu $\rho_1+(2c-1)\Delta_A\ge4m$. Der Rest $O(1)$ überträgt sich mit einem konstanten Faktor.

**übernommen (Quelle)** — Wegekarte §6.3 benutzt $x=5r-24m$, die Abschätzung $\Delta_A\le4x$ im dortigen gemeinsamen Defektrahmen und $c\ge1$. Dies ist nicht allein eine Folgerung der Blockgleichungen.

**hergeleitet (Prosa)** — Aus $5m-r\le(c-1)\Delta_A\le4(c-1)x$ und $5m-r=(m-x)/5$ folgt $m\le(1+20(c-1))x$, somit

$$\frac rm\ge\frac{24+1/(1+20(c-1))}{5}.$$

Die rechte Seite ist größer als $63/13$ genau dann, wenn $1/(1+20(c-1))>3/13$, also $c<7/6$ (bei $c=7/6$ Gleichheit). Bei einer Kappe mit Rest $O(1)$ kommt rechts ein Fehler $O(1/m)$ hinzu; die strikte Verbesserung für hinreichend große $m$ bleibt bei festem $c<7/6$ bestehen. Dies ist eine hinreichende Schwelle für diese konkrete Schrankenrechnung, kein notwendiger Schwellenwert für jede denkbare Methode. Eine allgemeine Anwendung außerhalb des gemeinsamen Defektrahmens, insbesondere auf Charakteristik 2, benötigt die entsprechende Abschätzung $\Delta_A\le4x$ dort. Die algebraische Rechnung selbst ist eine Rechnung über ganzzahligen Dimensionsparametern.

**hergeleitet (Prosa)** — Die asymptotische Folgerung für eine Kappe mit Rest $o(m)$ bei $c=1$ ist mit der Subadditivitätsrechnung aus Wegekarte §4.2 konsistent: Ein einziger Gegenbaustein der Länge kleiner als $5m_0$ würde auf allen großen Breiten einen linearen Verlust erzwingen. Diese Argumentation betrifft den vollen Rang, nicht den isolierten Nullüberschuss.

**hergeleitet (Prosa)** — Lemma 4.1: Für $x=A_t v$ folgt aus den Blockgleichungen zeilenweise

$$M(x)B_t^T=e_t v^T.$$

Für $v\ne0$ wähle $v^\perp=(-v_2,v_1)^T$. Dann ist $B_t^T v^\perp\ne0$ wegen Rang 2 von $B_t$. Nun fixiere eine Ebene $P$ mit Normalform $\nu$, die bei $k$ Blockindizes $t_j$ auftritt. Arbeite über dem Restklassenkörper $\kappa(\nu)=\operatorname{Frac}(K[x_1,x_2,x_3]/(\nu))$ des lokalen Rings $K[x_1,x_2,x_3]_{(\nu)}$. Der generische Vektor $\bar x$ auf der Ebene ist nicht null und lässt sich für jeden dieser Blöcke eindeutig als $A_{t_j}v_j$ schreiben. Die Vektoren $z_j=B_{t_j}^Tv_j^\perp$ liegen alle im Rechtskern von $\overline M$. Sie sind unabhängig: Aus $\sum_j a_jz_j=0$ folgt durch Linksmultiplikation mit $(C_{t_i}A_{t_i})^T$ und der transponierten Blockgleichung $a_i v_i^\perp=0$, also $a_i=0$. Damit ist der Rang von $\overline M$ höchstens $m-k$.

Der lokale Ring ist ein diskreter Bewertungsring mit Uniformisierer $\nu$. Die Smith-Form von $M$ über diesem Ring hat höchstens $m-k$ Einheitsdiagonaleinträge. Ist der generische Rang kleiner als $m$, sind sämtliche $m$-Minoren ohnehin null. Sonst enthält das Produkt der $m$ Smith-Diagonaleinträge mindestens $k$ Faktoren $\nu$; dies ist ein Erzeuger des Ideals der maximalen $m$-Minoren. Deshalb ist jeder $m$-Minor durch $\nu^k$ teilbar. Die lokale Teilbarkeit impliziert die entsprechende Bewertung im Polynomring. Wiederholung für die verschiedenen Ebenen ergibt durch eindeutige Primfaktorzerlegung

$$\prod_{t\in\Omega}\nu_t\ \mid\ D$$

für jeden $m$-Minor $D$, einschließlich der Vielfachheiten gleicher Ebenen. Dies ist die präzise Fassung des Smith-Schritts. Sie ist nicht von einer Zählung rationaler Punkte einer Geraden abhängig.

**hergeleitet (Prosa) — Charakteristik 2:** Der gewählte Orthogonalvektor bleibt nicht null, und $v^T v^\perp=0$ gilt unverändert. Auch die lokale Smith-Form und die Unabhängigkeitsprüfung sind charakteristikfrei. Insbesondere gibt es hier keinen Kleinkörpereinwand. Bei $\ell=m$ folgt aus der Homogenität vom Grad $m$ die Determinantenform $c\prod_t\nu_t$ mit $c\in K$, möglicherweise $c=0$. Bei $\ell>m$ verschwinden alle $m$-Minoren wegen ihres Grades. Ein nichtnull Rechtskernvektor über $K(x_1,x_2,x_3)$ kann durch Nennerbeseitigung als polynomialer Vektor $b(x)$ gewählt werden. Dieser liefert die polynomiale Identität $b(x)^T C_t x=0$; er muss nicht an jedem rationalen Punkt nichtnull auswerten. Damit trägt auch die unmittelbar genannte Folgerung, ohne den Kandidatensatz zu entscheiden.

## Abschluss und Lesebasis

**hergeleitet (Prosa)** — Alle fünf angeforderten Kontrollpunkte tragen mit den angegebenen Präzisierungen. Die 24/25-Konstruktion ist der einzige Punkt, dessen konkrete Existenzbehauptung hier ausdrücklich von einem übernommenen numerischen Ausgangsbefund abhängt. Der wesentliche Unterschied zwischen Blockkern und vollständigem Rahmen bleibt erhalten. Kein Einwand aus dieser Gegenlesung trifft die Äquivalenz des Rahmens oder die algebraische Anbaurechnung. Daraus folgt noch keine allgemeine Ranguntergrenze.

**offen** — K₀ und K, die tatsächliche Ergänzbarkeit des 24/25-Kerns sowie die Übertragung der Rahmenform auf positiven Defekt bleiben außerhalb dieses Auftrags. Kein neuer Ansatz, keine weitere Kleinfall-Suche, kein Beweisversuch für K₀ oder K.

**übernommen (Quelle)** — Leseliste, jeweils am oben genannten Commit:

- `erkundung/steigung-fuenf/auftrag-chatgpt-gegenlesung-fable-rang-zwei.md` (Auftrag).
- `CLAUDE.md` (ganz).
- `erkundung/steigung-fuenf/claude/fable-rang-zwei-kosten.md` (ganz).
- `erkundung/chatgpt-wegekarte-steigung-fuenf.md` (§1.5, §4.2, §6.3).
- `erkundung/abflachung-bloecke/allgemein/antigravity-ergaenzung.md` (§1, §4).
- `versuche/V-C1-kompression-zusammenlegen.md` (ganz).

Die beiden abschnittsweise freigegebenen Dateien wurden technisch vollständig zur Ermittlung der Abschnittsgrenzen abgerufen; inhaltlich ausgewertet wurden nur die freigegebenen Abschnitte. Keine gesperrte Datei geöffnet. Automatisch eingeblendete Zusammenfassungen früherer Projektgespräche wurden nicht als mathematische Lesebasis oder zur Urteilsbildung verwendet. Keine Rohdaten, Skripte oder Fremdquellen zusätzlich geöffnet; keine Repo-Änderung. Abbruchregel eingehalten.
