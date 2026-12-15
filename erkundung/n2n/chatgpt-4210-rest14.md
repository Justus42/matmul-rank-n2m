Außerhalb der Stufen, ungeprüft, kein Status.

# 4210, Länge 62: Von 14 auf sechs Restprofile — gekreuzte Scheiben und der Gleichheitsfall

## 0. Ergebnis zuerst

**hergeleitet — TEILAUSSCHLUSS, relativ zum bisherigen Profilfilter und den benannten Beweiseingängen.** Über jedem Körper fallen acht der 14 Restfünftupel vollständig. Ferner fällt der Zweig $\gamma=1$ bei $(5,9,13,1,3)$. Es verbleiben folgende sechs Fünftupel $(\rho,l,h,\delta,s)$, jeweils mit $\Delta=2$, $\eta_1=\eta_2=0$. Die rechte Spalte nennt die noch nicht ausgeschlossenen Werte von $\gamma=\dim(AD^\vee)-\dim D^\vee$.

| Restprofil | Noch offenes $\gamma$ |
|---|---:|
| $(4,6,10,1,4)$ | 0 |
| $(4,7,11,1,4)$ | 0 |
| $(5,9,13,1,3)$ | 0 |
| $(5,10,14,1,3)$ | 0 |
| $(5,10,14,1,4)$ | 0 |
| $(6,12,16,1,2)$ | 0, 1 |

**hergeleitet.** Die acht neuen vollständigen Ausschlüsse sind:

| Fünftupel | Neuer Ausschlussgrund |
|---|---|
| $(4,8,12,1,4)$ | Gekreuzte Scheiben, Gleichheit, rechter Quotient |
| $(4,8,12,2,2)$ | ebenso |
| $(4,8,12,2,3)$ | ebenso |
| $(5,11,15,1,3)$ | Gleichheit, sieben reine Tensoren im rechten Sechsraum |
| $(5,11,15,2,1)$ | ebenso |
| $(5,11,15,2,2)$ | ebenso |
| $(5,12,16,2,2)$ | Gekreuzte Scheiben, Dimensionsschranke |
| $(5,12,16,2,3)$ | ebenso |

**hergeleitet.** Der wichtigste neue Hebel ist eine Dimensionsschranke im stabilen Zweig $\gamma=0$. Wenn die beiden originalen Ergänzungszeilen modulo $R^c$ komplementäre konstante linke Pencilebenen haben und jede gekreuzte Zweierscheibe die beiden Ergänzungsdimensionen modulo der Einschränkung von $R^c$ behält, gilt

$$\boxed{l-2\le 3(\rho-2),\qquad l\le3\rho-4.}\tag{KT}$$

Im Gleichheitsfall zerfällt ein $4(\rho-2)$-dimensionaler Teil von $R^c$ in zwei vollständige Rechtecke auf den komplementären linken Ebenen. Für $\rho=4,5$ in den hier betroffenen Profilen führt diese Gleichheit zu einem Widerspruch. Der Fall $\rho=5,l=11$ benötigt dafür einen zusätzlichen Rang-eins-Restriktionsschluss auf dem rechten Sechsraum (§2.5), nicht nur SAT4. Für $(5,9,13,1,3)$ wird auch bei $\gamma=0$ die Komplementarität sämtlicher originaler Ergänzungspaare erzwungen (§2.6).

**offen — keine Aussage über den exakten Rang.** Die sechs Fünftupel sind lediglich mit den bisher angewandten notwendigen Bedingungen verträglich; keine echte Zerlegung und kein Modell konstruiert. Zusammen mit den bisherigen Ausschlussberichten würden im alten 238er-Filter 232 Fünftupel fallen (unter den jeweiligen Eingängen und vorbehaltlich der Prüfung). Die Vollständigkeit des Filters ist ausdrücklich nicht unabhängig gegengelesen. Gemäß Opus §7.2 bleiben ohne den 238er-Filter nach der letzten Runde 42 statt 14 Fünftupel; die zusätzlichen 28 sind nicht Gegenstand dieses Auftrags. Es wird weder eine filterfreie Restliste noch $R_K(\langle4,2,10\rangle)\ge63$ behauptet. Zwei Ansätze, danach Abbruch.

## 1. Lesestand, Notation und Reichweite

**übernommen (Quelle: GitHub, main).** Fixierter Lesestand [`ebc281efa9863015f10d32df10941c7522a48815`](https://github.com/Justus42/matmul-rank-n2m/commit/ebc281efa9863015f10d32df10941c7522a48815). Das ist der beim Abruf aktuelle Kopf von `main` mit Auftragsdatei und tragender Opus-Gegenlesung; nicht behauptet wird, dass es der erste mögliche Lesestand ist. Nur lesender Zugriff.

**übernommen (Quelle: Repo am fixierten Lesestand).** Eingänge: [Auftrag](https://github.com/Justus42/matmul-rank-n2m/blob/ebc281efa9863015f10d32df10941c7522a48815/erkundung/n2n/auftrag-chatgpt-4210-rest14.md), [Schlupf zwei](https://github.com/Justus42/matmul-rank-n2m/blob/ebc281efa9863015f10d32df10941c7522a48815/erkundung/n2n/chatgpt-4210-schlupf-zwei.md) insbesondere §§1, 3.2–3.7; [Opus-Gegenlesung Schlupf zwei](https://github.com/Justus42/matmul-rank-n2m/blob/ebc281efa9863015f10d32df10941c7522a48815/erkundung/n2n/opus-gegenlesung-4210-schlupf-zwei.md) Urteil und §§1–7, 9; [rho7](https://github.com/Justus42/matmul-rank-n2m/blob/ebc281efa9863015f10d32df10941c7522a48815/erkundung/n2n/chatgpt-4210-rho7.md) insbesondere §§1–3 (RP, FR-proj, EXT, LAST); ergänzend [Moonshot 4210](https://github.com/Justus42/matmul-rank-n2m/blob/ebc281efa9863015f10d32df10941c7522a48815/erkundung/n2n/chatgpt-moonshot-4210.md) §§3–5 für (SB), Punktklassen und den Filter. Die Kontrollskripte aus Opus werden nicht erneut ausgeführt. Die in Opus §9 genannten Präzisierungen werden übernommen, insbesondere die Nichtnullheit von $S_I$ für jeden nichtnullen Block und die explizite Abhängigkeit der Restliste vom Profilfilter. Kein neuer externer mathematischer Eingang.

**übernommen (Quelle: Schlupf zwei §§1–3; Opus §§0–6).** Nach Erweiterung des Konstantenkörpers zum algebraischen Abschluss $k$ arbeiten wir über $F=k(z)$; $X=F^4,Y=F^{10}$. Die konstanten Räume über $k$ werden mit ihrer Skalarerweiterung identifiziert. Die ursprünglichen Produktzeilen sind $r_t(z)=a_t(z)\otimes b_t(z)$ mit $a_t=A_t+zC_t$, $b_t=B_t+zJ_t$. Der Ausgabekanal $W$ ist konstant. Für die Produktabbildung $M_z(x\otimes y)=(a_t(x)b_t(y))_t$ gilt (SN): $M_z(x\otimes y)\ne0$ für alle $x\ne0,y\ne0$, auch nach Skalarerweiterung. Daher sind sowohl $M_z(v,-)$ bei $v\ne0$ als auch $M_z(-,y)$ bei $y\ne0$ injektiv. Setze $R_z=(\ker M_z)^\perp$, $\dim R_z=10+l$, und $R^c$ den konstanten Anteil von $R_z$. Für jede Zweierscheibe $Z$ (auch über $F$ oder einer weiteren Erweiterung definiert) gilt aus der intrinsischen Sternschranke

$$\dim(R_z|_{Z\otimes Y})\le10+\rho.\tag{S2}$$

**hergeleitet (äquivalente Verwendung von SN).** Insbesondere ist für jedes $v\ne0$ die Kontraktion $R_z(v,-)=Y^*$ surjektiv. Wäre sie echt kleiner, so gäbe es $y\ne0$ mit $r(v,y)=0$ für alle $r\in R_z$, also $M_z(v\otimes y)=0$. Diese Form von (SN) wird auch auf einem nichtnullen rechten Teilraum $Y'\subseteq Y$ benutzt: $R_z(v,-)|_{Y'}=Y'^*$ für jedes $v\ne0$. Ebenso muss der linke Kontraktionsraum für jedes feste $y\ne0$ ganz $X^*$ sein. Diese Aussagen betreffen den echten Produktdualraum, nicht dessen konstante Hülle.

**übernommen (Quelle: Schlupf zwei §§3.2–3.4; Opus §§3–5).** Für eine *konstante* Zweierscheibe $Z$ sei $R_Z=R_z|_{Z\otimes Y}$, $C_Z$ ihr konstanter Anteil, $R_Z^+$ ihre konstante Hülle, $q=\dim R_Z-10$, $\epsilon=\dim R_Z^+-\dim R_Z$ und $G_Z=R_z\cap(Z^\perp\otimes Y^*)$. Mit $B_x=G_Z(x,-)$ gilt (PZ+) einschließlich der im Beweis hergeleiteten Einzelschranke:

$$q\le\rho,\quad q+\epsilon\ge5,\quad \dim G_Z=l-q\le4\rho-20+4\epsilon,$$
$$\dim B_x\le2\rho-10+2\epsilon\quad (x\in X).\tag{PZ/B}$$

Sind die Einschränkungen der Ergänzungszeilen statisch links (oder null), und liegt der übrige Funktionalraum auf der Scheibe in $C_Z$, so gilt $\epsilon\le\dim R_Z-\dim C_Z\le d$, wobei $d$ die Zahl der Ergänzungsdimensionen ist. Dies ist (ENV). Die Anwendung von (PZ/B) und (ENV) unten erfolgt ausschließlich auf konstanten Scheiben. Bei Gleichheit $q=\rho$ annulliert jedes $B_x$ die konstante Summe der beiden Hüllenkerne $Y_0^+$ der Dimension $2(10-q-\epsilon)$ (Opus §3).

**übernommen (Quelle: Schlupf zwei §§3.5–3.7; Opus §6).** Für die 14 Profile ist $\gamma\in\{0,1\}$, mit $\gamma=1$ nur für $(5,9,13,1,3)$ und $(6,12,16,1,2)$. Im stabilen Zweig $\gamma=0$ gilt (C2):

$$\dim R^c=8+l,\qquad R_z=R^c+F r_1(z)+F r_2(z),\quad r_i=a_i(z)\otimes b_i(z),\tag{C2}$$

wobei die beiden Ergänzungen originale Zeilen und modulo $R^c$ unabhängig sind. Für alle $\rho=4$-Profile und alle $\rho=5,l\ge10$-Profile sind für *jede* solche Wahl die konstanten linken Koeffizientenebenen $S_i=\langle A_i,C_i\rangle$ zweidimensional und $S_1\oplus S_2=X^*$. Der Grund ist der Scheibenbau mit $\epsilon\le1$, falls diese Bedingung scheitert, und dann $l\le5\rho-16$. Die Existenz einer beliebigen konstanten Zweierscheibe mit $\epsilon=0$ widerspricht allen 14 Profilen (Schlupf zwei §2). Insbesondere ist auch Kodimension $\dim R_z-\dim R^c\le1$ unmöglich: bei Kodimension eins annulliert man die linke Koeffizientenebene einer originalen Ergänzungszeile und bekommt eine konstante Restriktion.

**offen.** Die früheren (FR-proj)- und (LAST)-Schlüsse aus rho7 setzen eine tatsächlich konstante Scheibenrestriktion beziehungsweise die dortige Zerlegung $R_z=R^c+G_Z$ voraus. Im vorliegenden Restzweig werden sie nicht als auf die Hülle übertragbar vorausgesetzt. (EXT) ist ein elementares Werkzeug für exakt maximale Auswertungsdimensionen; der neue Gleichheitsschluss unten verwendet stattdessen vier Kernräume. Die hier hergeleiteten Ausschlüsse benötigen die volle Sättigung $\eta_1=\eta_2=0$ nicht über (SB) und die übernommenen Strukturbedingungen hinaus; ein neuer Ausschluss allein aus den beiden gesättigten Multiplikationsabbildungen wird nicht beansprucht.

## 2. Ansatz 1 — Gekreuzte Scheiben im stabilen Dualfall

### 2.1 Der konstante Raum wird von konstanten reinen Tensoren aufgespannt

**hergeleitet. Lemma (PURE).** Im Zweig $\gamma=0$ von (C2) ist $R^c$ von reinen Tensoren $p\otimes\beta$ mit *beiden Faktoren über $k$* aufgespannt.

**hergeleitet. Beweis.** Weil $AD^\vee=D^\vee$, zerfällt $D^\vee$ durch Diagonalinterpolation in seine Punktklassensummanden (Moonshot §4.1–4.3; Schlupf zwei §3.6). Nach dem Punktklassenlemma können die nichtnullen Summanden nur auf statischen linken Klassen liegen. Unter der Identifikation $\phi\mapsto\phi\widehat W$ mit $H^\vee$ liegt der jeweilige Funktionalraum in $p_I\otimes Y^*$ mit konstanter linker Punktform $p_I$. Nach dem Zweitschnittargument gehört dieser Funktionalraum zu $R^c$. Seine Gesamtdimension über alle Summanden ist $\dim D^\vee=8+l=\dim R^c$. Damit spannen die Punktklassensummanden den ganzen Raum $R^c$ auf. Für jede konstante Punktform $p_I$ ist der Schnitt $R^c\cap(p_I\otimes Y^*)$ ein konstanter Raum, da beide Operanden konstant sind. Er wird von reinen Tensoren mit beiden Faktoren über $k$ erzeugt. Die Summe dieser Schnitte enthält die Punktklassensummanden und ist in $R^c$ enthalten; also ist sie ganz $R^c$. Wir benötigen nicht, dass die einzelnen Punktklassensummanden selbst als Unterräume konstant sind. □

**hergeleitet (nützlicher Rechtsquotiententest).** Sei $Y'\subset Y$ ein konstanter nichtnuller rechter Teilraum und $R'=R^c|_{X\otimes Y'}$. Dann spannt der rechte Träger von $R'$ ganz $Y'^*$ auf. Andernfalls gäbe es $y\ne0$ in $Y'$ mit $R^c(-,y)=0$; nach (C2) hätten alle Kontraktionen von $R_z$ mit $y$ links Rang höchstens zwei, im Widerspruch zu (SN). Ferner ist $R'$ nach (PURE) von konstanten reinen Tensoren erzeugt (Restriktion kann einzelne Tensoren vernichten).

### 2.2 Alle gekreuzten Scheiben behalten beide Ergänzungsdimensionen

**hergeleitet.** Betrachte zunächst die $\gamma=0$-Profile mit $\rho=4$ oder mit $\rho=5,l\ge10$. Wähle die beiden originalen Ergänzungszeilen aus (C2), setze $X_1=S_2^\perp$, $X_2=S_1^\perp$; also $X=X_1\oplus X_2$ und beide $X_i$ sind konstante Zweiräume. Für beliebige nichtnulle *konstante* Richtungen $v\in X_1$, $w\in X_2$ sei $Z=\langle v,w\rangle$. Das ist die hier so genannte gekreuzte Scheibe. Ihre Annulatorform ist $Z^\perp=L_1\oplus L_2$ mit je einer konstanten Geraden $L_i\subset S_i$, und umgekehrt stammt jede solche Gerade-Paarung von einer gekreuzten Scheibe.

**hergeleitet.** Beide Ergänzungszeilen haben auf $Z$ statische linke Restriktion: $S_1$ annulliert $w$, $S_2$ annulliert $v$. Die Restriktion von $R^c$ ist konstant und liegt in $C_Z$. Daher gilt nach (ENV) $\epsilon\le d_Z:=\dim R_Z-\dim C_Z\le2$. Wäre $\epsilon\le1$, ergäbe (PZ/B) $l\le5\rho-16$, also bei $\rho=4$ höchstens 4, bei $\rho=5$ höchstens 9, jeweils Widerspruch. Somit $\epsilon=d_Z=2$. Die natürliche Restriktionsabbildung

$$R_z/R^c\longrightarrow R_Z/C_Z$$

ist wohldefiniert, surjektiv und zwischen zwei Zweiräumen, also ein Isomorphismus. Insbesondere liegt der gesamte Kern $G_Z$ der Restriktion in $R^c$. Zudem gilt $C_Z=R^c|_{Z\otimes Y}$: ein Urbild eines Elements von $C_Z$ muss wegen der Injektivität der Quotientenabbildung in $R^c$ liegen. Insbesondere

$$\boxed{G_Z\subset R^c,\qquad \dim(R^c|_{Z\otimes Y})=10+q-2\le10+\rho-2.}\tag{CROSS}$$

**hergeleitet.** Dieser Schluss gilt für *jede konstante* gekreuzte Scheibe. Er ist stärker als die Existenz einer geeigneten Scheibe in §3.4 der Vorarbeit. Er macht $G_Z$ konstant, da $G_Z=R^c\cap(Z^\perp\otimes Y^*)$; er macht weder $R_Z$ noch $R_z$ konstant. Insbesondere wird (FR-proj) nicht angewandt.

**hergeleitet.** Für eine generische konstante Richtung $v\in X_i$ gilt $R^c(v,-)=Y^*$. Denn über $F$ wähle $v_*\ne0$ im Kern von $a_i(z)|_{X_i}$. Dort verschwinden beide Ergänzungszeilen (die andere annulliert ganz $X_i$). Nach (SN) ist also $R^c(v_*,-)=Y^*$. Ein entsprechender voller Minor der Auswertungsmatrix des konstanten Raums $R^c$ ist ein nicht identisch verschwindendes Polynom in den beiden Koordinaten von $v\in X_i$. Er ist folglich auch auf einer nichtleeren offenen Menge konstanter Richtungen ungleich null. Weil $k$ unendlich ist, kann man in jedem $X_i$ eine konstante Basis aus solchen Richtungen wählen. Der über $F$ gewählte $v_*$ dient nur zum Nachweis des nichtnullen Minors; keine Hüllenabschätzung wird an dieser bewegten Richtung vorgenommen.

### 2.3 Dimensionsschranke aus vier gekreuzten Kernen

**hergeleitet. Lemma (KT).** Unter (C2), der Komplementarität $S_1\oplus S_2=X^*$ und (CROSS) gilt $l-2\le3(\rho-2)$.

**hergeleitet. Beweis.** Schreibe $b=l-2$, $d=\rho-2$, sodass $\dim R^c=10+b$. (Das Symbol $b$ bezeichnet in dieser Dimensionsrechnung eine Zahl, nicht die rechten Pencils.) Wähle volle konstante Basisrichtungen $v_1,v_2\in X_1$, $w_1,w_2\in X_2$ wie oben. Für jede dieser Richtungen $u$ setze

$$U_u=\{r\in R^c:r(u,-)=0\},\qquad\dim U_u=b.$$

Für jede gekreuzte Paarung gilt

$$\dim(U_{v_i}\cap U_{w_j})=\dim R^c-\dim(R^c|_{\langle v_i,w_j\rangle\otimes Y})\ge b-d.\tag{EDGE}$$

**hergeleitet.** Die vier Kernräume haben Gesamtschnitt null, weil die vier Richtungen eine Basis von $X$ bilden. Beginne mit $U_{v_1}$ und schneide nacheinander mit $U_{w_1}$, $U_{v_2}$, $U_{w_2}$. Jeder Schritt kostet höchstens $d$: der bis dahin gebildete Schnitt liegt in einem schon berücksichtigten Kernraum, der mit dem nächsten durch eine gekreuzte Paarung verbunden ist; (EDGE) begrenzt die Kodimension des neuen Schnitts auch in diesem Teilraum. Nach drei Schritten ist die Dimension mindestens $b-3d$. Weil der Gesamtschnitt null ist, folgt $b\le3d$. □

**hergeleitet. Anwendung.** Bei $\rho=5$ folgt $l\le11$. Daher fallen $(5,12,16,2,2)$ und $(5,12,16,2,3)$ vollständig; sie haben im alten Restfilter nur $\gamma=0$. Der Ausschluss hängt nicht von $\delta$ oder $s$ innerhalb dieser Parameterwerte ab.

### 2.4 Gleichheit in (KT): zwei rechte Rechtecke

**hergeleitet. Lemma (EQ-KT).** In der Situation von §2.3 gelte $b=3d$. Dann gibt es konstante rechte Räume $E_1,E_2\subset Y^*$ mit $\dim E_i=d$ und

$$R^c\cap(S_i\otimes Y^*)=S_i\otimes E_i\quad(i=1,2),\tag{RECT}$$
$$\mathcal U:=(S_1\otimes E_1)\oplus(S_2\otimes E_2)\subset R^c,\quad \dim\mathcal U=4d,\quad\dim(R^c/\mathcal U)=10-d.$$

Außerdem ist $d\le\dim(E_1+E_2)\le2d-2$ in den betrachteten Fällen $\epsilon=2$.

**hergeleitet. Beweis des Gleichheitsschlusses.** Nummeriere die vier Kernräume in beliebiger Reihenfolge als $U_1,\ldots,U_4$ (zwei aus jeder Achse). Man kann jede gekreuzte Kante und jeden der vier Dreierverbände mit drei Kernen als Anfang eines Schnittverfahrens wählen: der Graph der gekreuzten Kanten ist der vollständige bipartite Graph mit zwei Knoten je Seite, und jeder Dreierverband ist zusammenhängend. Da der Anfang Dimension $3d$ hat, alle drei Schritte höchstens $d$ kosten und der Endschnitt null ist, muss in jedem solchen Verfahren jeder Schritt genau $d$ kosten. Also hat jeder Dreierschnitt $T_i=\bigcap_{j\ne i}U_j$ Dimension $d$.

**hergeleitet.** Die vier $T_i$ bilden eine direkte Summe. Denn in einer Relation $\sum_i t_i=0$ mit $t_i\in T_i$ liegen für festes $i$ alle anderen $t_j$ in $U_i$. Also $t_i\in U_i\cap T_i=\bigcap_j U_j=0$. Für jeden $U_i$ liegen die drei $T_j$ mit $j\ne i$ darin, und ihre Dimensionssumme ist $3d=\dim U_i$; folglich ist $U_i=\bigoplus_{j\ne i}T_j$. Insbesondere ist der Schnitt der beiden Kernräume derselben Achse genau die Summe der zwei gemeinsamen $T_j$ und hat Dimension $2d$.

**hergeleitet.** Ein Dreierschnitt $T_i$ besteht aus Formen, die auf den drei betreffenden Basisrichtungen verschwinden. Diese haben links die konstante duale Basisgerade zur fehlenden Richtung. Da zwei Richtungen eine Basis der jeweils anderen Achse bilden, folgt $T_i=R^c\cap(L\otimes Y^*)$ für eine Gerade $L\subset S_1$ oder $S_2$. Für jede generische konstante Gerade $L\subset S_i$ (Annulator einer vollen konstanten Richtung in $X_i$) kann diese Wahl als Teil einer vollen konstanten Basis getroffen werden. Daher hat jeder solcher Geradenfaserraum Dimension $d$. Der Schnitt $R^c\cap(S_i\otimes Y^*)$ hat Dimension $2d$ aus dem Schnitt der beiden Kerne der anderen Achse. Wähle drei verschiedene solche Geraden $L,L',L''\subset S_i$. Die ersten beiden Fasern haben die Form $L\otimes E$, $L'\otimes E'$ mit konstanten $d$-Räumen und spannen den ganzen $2d$-Raum. Weil $L''$ in dieser Basis zwei nichtnulle Komponenten besitzt, hat seine Faser Dimension $\dim(E\cap E')$. Sie ist aber ebenfalls $d$. Also $E=E'$, und der $2d$-Raum ist $S_i\otimes E_i$. Dies beweist (RECT) für beide Achsen; die übrigen Dimensionsangaben folgen unmittelbar.

**hergeleitet.** Setze $E=E_1+E_2$, $e_E=\dim E$. Wähle eine gekreuzte Scheibe mit Annulator $L_1\oplus L_2$. In $G_Z$ liegen nach (RECT) beide Räume $L_i\otimes E_i$. Für ein $x$ mit nichtnuller Auswertung auf beiden Geraden enthält daher $B_x=G_Z(x,-)$ den Raum $E_1+E_2$. Nach (PZ/B) mit $\epsilon=2$ ist $\dim B_x\le2\rho-6=2d-2$. Also

$$d\le e_E\le2d-2.\tag{E-BUD}$$

Keine Konstanz des ganzen Produktdualraums wird hierbei angenommen. □

**hergeleitet. Lemma (ESS).** Sei in (C2) $Y'\subset Y$ ein konstanter rechter Teilraum, und sei $R'=R^c|_{X\otimes Y'}$ durch konstante reine Tensoren $p_j\otimes\beta_j$ aufgespannt. Kein rechter Faktor $\beta_j$ darf unentbehrlich für den Spann aller rechten Faktoren sein, d.h. außerhalb des Spanns aller anderen $\beta_i$ liegen. Denn wenn er unentbehrlich wäre, gäbe es $y\in Y'$ mit $\beta_i(y)=0$ für alle $i\ne j$ und $\beta_j(y)\ne0$. Wähle $v\ne0$ in $a_1(z)^\perp\cap a_2(z)^\perp\cap p_j^\perp$; der Schnitt dreier Hyperebenen in $X$ hat Dimension mindestens eins (auch wenn manche Bedingungen abhängig sind). Dann annulliert ganz $R_z$ den reinen Tensor $v\otimes y$, Widerspruch zu (SN). Insbesondere ist im Rechtsquotienten bei $\dim Y'>0$ die Gleichheit $\dim R'=\dim Y'$ unmöglich: (PURE) und der volle rechte Träger erlauben dann eine reine Basis mit unabhängigen rechten Faktoren, also unentbehrlichen Faktoren.

**hergeleitet. Anwendung auf $\rho=4,l=8$.** Hier gilt Gleichheit in (KT), $b=6,d=2$. Aus (E-BUD) folgt $e_E=2$ und $E_1=E_2=E$. Setze $Y'=E^\perp$, $\dim Y'=8$. Die Restriktion $R'$ von $R^c$ auf $X\otimes Y'$ hat Dimension höchstens $\dim(R^c/\mathcal U)=8$, weil $\mathcal U$ auf $Y'$ verschwindet. Nach §2.1 ist der rechte Träger ganz $Y'^*$, und wegen (PURE) ist $R'$ rein erzeugt. Daher hat $R'$ mindestens acht Dimensionen. Die erzwungene Gleichheit widerspricht (ESS). Somit fallen alle drei $\rho=4,l=8$-Profile. Alternativ folgt in diesem Fall aus dem konstanten (SAT4) auf jeder gekreuzten Scheibe direkt ein gemeinsamer rechter Zweiraum, der sämtliche konstanten reinen Tensoren tragen müsste; auch dies widerspricht $\dim R^c=16$. Die obige Argumentation ist so formuliert, dass sie sich auf $\rho=5$ fortsetzen lässt.

### 2.5 Gleichheit bei $\rho=5,l=11$: sieben reine Zeilen auf dem rechten Sechsraum

**hergeleitet.** Hier gilt $b=9=3d$, $d=3$. (RECT) und (E-BUD) erzwingen $e_E=3$ oder 4. Setze $Y'=E^\perp$, $R'=R^c|_{X\otimes Y'}$. Die Dimension von $R'$ ist höchstens $10-d=7$. Im Fall $e_E=3$ gilt $\dim Y'=7$ und wegen des vollen rechten Trägers $\dim R'=7$, Widerspruch zu (ESS). Im Fall $e_E=4$ gilt $\dim Y'=6$. Auch hier verbietet (ESS) $\dim R'=6$. Daher bleibt nur

$$e_E=4,\qquad \dim Y'=6,\qquad \dim R'=7.\tag{7/6}$$

**hergeleitet.** Wähle nach (PURE) eine konstante reine Basis

$$p_j\otimes\beta_j\quad(1\le j\le7)$$

von $R'$, mit $p_j\in X_k^*$, $\beta_j\in Y_k'^*$, jeweils nichtnull. Der rechte Träger ist ganz $Y'^*$. Also gibt es genau eine unabhängige rechte Relation, schreibe sie $\sum_{j=1}^7 c_j\beta_j=0$, mit $c_j\in k$. Jedes $c_j$ ist nichtnull: sonst wäre $\beta_j$ außerhalb des Spanns der anderen sechs und (ESS) würde greifen. Damit sind beliebige sechs der rechten Faktoren unabhängig. Auch sind die linken $p_j$ paarweise projektiv verschieden: wären $p_j,p_h$ proportional, wähle $v\ne0$ mit $a_1(v)=a_2(v)=p_j(v)=0$. Die zwei betreffenden Basiszeilen verschwinden, und die übrigen fünf können nicht den rechten Sechsraum bei $v$ aufspannen; wieder Widerspruch zu (SN).

**hergeleitet.** Für beide Ergänzungszeilen muss $b_i(z)|_{Y'}\ne0$ gelten. Wäre zum Beispiel $b_1|_{Y'}=0$, wähle $v\ne0$ mit $a_2(z)(v)=p_1(v)=p_2(v)=0$. Dann tragen beide Ergänzungszeilen rechts auf $Y'$ nichts bei; unter den sieben Basiszeilen von $R'$ bleiben höchstens fünf. Das kann nicht $Y'^*$ aufspannen, im Widerspruch zu (SN). Für die zweite Ergänzungszeile ist die Argumentation dieselbe. Diese Schlussfolgerungen verwenden nur die über $F$ zulässigen Richtungen in (SN), keine Anwendung von (PZ) auf bewegte Scheiben.

**hergeleitet.** Betrachte nun eine *generische* Zweierscheibe $V\subset X$ über $F$ (gegebenenfalls nach rein transzendenter Skalarerweiterung der Richtungskoordinaten). Beide Restriktionen $S_i|_V$ sind ganz $V^*$: dies gilt auf der offenen Menge der Scheiben, die zu beiden Achsen transversal sind. Daher gilt

$$\mathcal U|_{V\otimes Y}=V^*\otimes E,\quad\dim(V^*\otimes E)=8.$$

Die sieben auf $V\otimes Y'$ restringierten Basiszeilen $p_j|_V\otimes\beta_j$ sind für generisches $V$ unabhängig. Denn eine Relation $\sum_j\lambda_j p_j|_V\otimes\beta_j=0$ impliziert wegen der eindeutigen rechten Relation

$$\lambda_j p_j|_V=c_j\psi\quad\text{für alle }j$$

für eine gemeinsame Form $\psi\in V^*$. Dies folgt durch Auswertung auf einer Basis von $V$. Generisch sind alle $p_j|_V$ nichtnull, und mindestens zwei von ihnen sind unabhängig (die ursprünglichen linken Formen sind paarweise nicht proportional). Ist $\psi\ne0$, wären wegen $c_j\ne0$ alle restringierten linken Formen proportional; unmöglich. Ist $\psi=0$, sind alle $\lambda_j=0$. Damit ist die Rangbehauptung bewiesen.

**hergeleitet.** Der Kern der weiteren rechten Restriktion von $R^c|_{V\otimes Y}$ auf $V\otimes Y'$ enthält $V^*\otimes E$ der Dimension acht; das Bild hat Dimension sieben. Daher hat $R^c|_{V\otimes Y}$ Dimension mindestens 15. Nach (S2) ist $\dim R_z|_{V\otimes Y}\le10+\rho=15$. Wegen der Inklusion folgt Gleichheit der beiden Räume. Insbesondere liegt für jede Ergänzungszeile auf der generischen Scheibe

$$a_i(z)|_V\otimes(b_i(z)|_{Y'})\in\operatorname{span}_F\{p_j|_V\otimes\beta_j:1\le j\le7\}.\tag{GEN-OUT}$$

**hergeleitet. Lemma (eine rechte Relation, generische Restriktion).** In der Situation (7/6), mit allen $c_j\ne0$, sei $a\in X^*$ zu keiner konstanten Form $p_j$ projektiv proportional, und $b_*\in Y'^*$ sei nichtnull. Wenn der reine Tensor $a\otimes b_*$ die Eigenschaft (GEN-OUT) auf generischen Zweierscheiben besitzt, dann gilt $\dim_k\langle p_1,\dots,p_7\rangle\le2$.

**hergeleitet. Beweis.** Wähle eine generische Richtung $w\in\ker a$ mit allen $p_j(w)\ne0$. Solche Richtungen existieren, weil kein $p_j$ zu $a$ proportional ist. Ergänze durch ein generisches $v\in X$ mit $a(v)\ne0$. Man darf (GEN-OUT) für $V=\langle w,v\rangle$ benutzen: die Abbildung von solchen Paaren auf die Grassmannsche der Zweierscheiben dominiert die offene Menge der Scheiben, die nicht ganz in $\ker a$ liegen. Jede solche Scheibe besitzt eine Schnittgerade mit $\ker a$ und eine Ergänzungsrichtung außerhalb davon. Daher gilt jede generische offene Bedingung an $V$ auch für ein generisches solches Paar; die endlich vielen Bedingungen $p_j(w)\ne0$ sind ebenfalls offen und nichtleer. Formal kann man die Koordinaten von $w$ in einer Basis von $\ker a$ und von $v$ in $X$ durch unabhängige Transzendente ergänzen. Es wird hier nur (S2) und (GEN-OUT), nicht (PZ/B) oder eine Hüllenrückkehr, an dieser ggf. bewegten Scheibe verwendet.

**hergeleitet.** Schreibe $b_*=\sum_j t_j\beta_j$. Da $b_*\ne0$, ist der Vektor $(t_j/c_j)_j$ nicht konstant über die Indizes (nicht ein Vielfaches des Einsvektors). Aus der Gleichung (GEN-OUT) existieren Koeffizienten $\lambda_j$ für die Darstellung des eingeschränkten reinen Tensors. Auswertung an $w$ und $v$ ergibt

$$0=\sum_j\lambda_j p_j(w)\beta_j,\qquad a(v)b_*=\sum_j\lambda_j p_j(v)\beta_j.$$

Wegen der eindeutigen rechten Relation existieren Skalare $\mu,\nu$ mit

$$\lambda_j p_j(w)=\mu c_j,\qquad
\lambda_j p_j(v)-a(v)t_j=\nu c_j\quad(1\le j\le7).$$

Es gilt $\mu\ne0$, denn sonst wären alle $\lambda_j=0$ und $a(v)b_*=0$. Division nur durch die nichtnullen $p_j(w)$, $c_j$ und $\mu$ gibt

$$\left(\frac{p_j(v)}{p_j(w)}\right)_{j=1}^7
\in\operatorname{span}\left\{(1,\ldots,1),\left(\frac{t_j}{c_j}\right)_{j=1}^7\right\}.\tag{RATIO}$$

**hergeleitet.** Halte das generische $w$ fest und lasse $v$ generisch variieren. Die rechte Seite von (RATIO) ist ein fester Zweiraum über dem Körper, der $w$ und die ursprünglichen Parameter enthält, unabhängig von $v$. Die linke Seite ist der Wert einer linearen Abbildung in $v$. Da (RATIO) für generisches $v$ gilt, liegt ihr gesamtes Bild in diesem Zweiraum (äquivalent: die entsprechenden linearen Gleichungen verschwinden identisch in den unabhängigen Koordinaten von $v$). Die Abbildung hat denselben Rang wie die Matrix der $p_j$, da die Zeilen nur durch nichtnulle Skalare normiert sind. Also ist dieser Rang höchstens zwei. Die $p_j$ sind konstant; die Rangschranke gilt folglich bereits über $k$. □

**hergeleitet. Ausschluss.** Wende das Lemma auf $a=a_1(z)$ und $b_*=b_1(z)|_{Y'}$ an. Der linke Pencil ist projektiv bewegt (zweidimensionale Koeffizientenebene), daher zu keiner konstanten $p_j$ proportional; der rechte Faktor ist nach obigem Argument nichtnull. Damit liegen alle $p_j$ in einem konstanten linken Raum der Dimension höchstens zwei. Wähle $v_0\ne0$ in seinem Annulator. Auf $v_0\otimes Y'$ verschwindet ganz $R^c$, da die sieben reinen Zeilen $R'$ aufspannen und ihre linken Faktoren $v_0$ annullieren. Nach (C2) verbleiben höchstens zwei rechte Formen aus den Ergänzungszeilen; sie können den rechten Sechsraum nicht aufspannen. Widerspruch zu (SN). Damit sind $(5,11,15,1,3)$, $(5,11,15,2,1)$ und $(5,11,15,2,2)$ vollständig ausgeschlossen. Der Schluss gilt unabhängig von der Charakteristik; insbesondere werden keine zwei Richtungen mittels einer Division durch 2 getrennt und keine Ableitung als Konstanzkriterium verwendet.

### 2.6 Zusatz für den stabilen Rest bei $\rho=5,l=9$

**hergeleitet.** Auch für $(5,9,13,1,3)$ mit $\gamma=0$ müssen sämtliche originalen Ergänzungspaare aus (C2) komplementäre zweidimensionale linke Pencilebenen haben. Angenommen, dies sei für ein Paar falsch. Wie in Schlupf zwei §3.7 kann man eine konstante Zweierscheibe $Z$ wählen, welche eine der beiden Zeilen ganz annulliert und die andere links statisch oder null macht: bei sich schneidenden Ebenen nimmt man den Annulator einer Ebene, bei einer eindimensionalen Ebene den Annulator der anderen, bei zwei Geraden den Annulator ihrer Summe (gegebenenfalls eine Zweierscheibe darin). Damit gilt $\epsilon\le1$. Der Fall $\epsilon=0$ ist ausgeschlossen; aus (PZ/B) folgen $q=5,\epsilon=1$ und $q^+=6$. Der Rangverlust $\rho-q$ ist null, und $G_Z$ hat Dimension vier, also nach genau dem SAT4-Schluss der Vorarbeit

$$G_Z=Z^\perp\otimes(Y_0^+)^\perp.$$

Dieser Raum ist konstant, also in $R^c$ enthalten. Die annullierte originale Ergänzungszeile liegt in $G_Z$ und dürfte daher nicht außerhalb $R^c$ liegen. Widerspruch. Dies zeigt die zusätzliche Komplementarität, noch keinen Ausschluss dieses Fünftupels.

**hergeleitet.** Für diesen stabilen Rest gilt (CROSS) nun ebenfalls für jede gekreuzte konstante Scheibe: falls $\epsilon=2$ wie in §2.2; falls $\epsilon=1$, liefert $q=5$ wiederum (SAT4), also $G_Z\subset R^c$. Dann folgt die Dimensionsdifferenz $\dim R_Z-\dim(R^c|_Z)=2$ direkt aus Rang-Nullität, da beide Restriktionen denselben Kern $G_Z$ haben. (KT) gibt hier nur $9\le11$ und wird nicht weiter verschärft. Im $\epsilon=1$-Teil wird nicht behauptet, dass $C_Z=R^c|_Z$ gelten muss.

**offen.** Bei den übrigen stabilen Resten ist die Kreuzkernschranke nicht strikt genug: $(\rho,l)=(4,6),(4,7),(5,9),(5,10)$ haben $l-2<3(\rho-2)$; für $(6,12)$ ist außerdem die Komplementarität nicht allgemein erzwungen. Der Gleichheitsschluss (EQ-KT) darf auf diese Fälle nicht übertragen werden. Insbesondere ist die volle Zerlegung in (RECT) bei nur einer fehlenden Dimension nicht gezeigt.

## 3. Ansatz 2 — SAT4 als Familie im Zweig $\gamma=1$ bei $(5,9,13,1,3)$

### 3.1 Die Blockstruktur und der erste Fall

**übernommen (Quelle: Schlupf zwei §§3.3–3.5; Opus §§4–6).** Setze $T=AD^\vee$ und $R_T\subset R_z$ seinen Funktionalraum unter der Identifikation $\phi\mapsto\phi\widehat W$. Bei $\gamma=1$ ist $\dim R_z-\dim R_T=1$. Wähle eine originale Ergänzungszeile $r_*=a_*(z)\otimes b_*(z)$, sodass $R_z=R_T+F r_*$. Ihr konstanter linker Koeffizientenspann sei $P_*=\langle A_*,C_*\rangle$, Dimension höchstens zwei. (BLOCK) liefert eine Blockzerlegung des Raums $T$, in der es höchstens einen Block $I$ mit linker Dimension zwei gibt; alle anderen haben linke Dimension eins und statische linke Punktform. Wir bezeichnen den Summenraum ihrer Funktionale mit $R_{\rm st}(z)$. Der Zweitschnittschluss aus §3.4 der Vorarbeit gibt $R_{\rm st}(z)\subset R^c$; seine Summanden sind von der Form $p\otimes\xi$ mit konstantem $p$ (nicht vorausgesetzt wird, dass jedes $\xi$ konstant ist). Falls es keinen Zweierblock gibt, folgt $R_T\subset R^c$ und damit die schon ausgeschlossene Kodimension höchstens eins. Es verbleibt genau ein Zweierblock $I$ mit linkem Spann $V_{I,z}$.

**übernommen (Quelle: Opus §§4.3, 5 und Präzisierung 3).** Schreibe $S$ für den konstanten Anteil von $V_{I,z}$. Nach (RP links) liegt sein Funktionalraum $R_I(z)$ in $S\otimes Y^*$. Da $T_I\ne0$ und die Identifikation injektiv ist, gilt $S\ne0$ (nichtkonstante Ebene also $\dim S=1$, konstante Ebene $\dim S=2$). Es gilt $R_T=R_{\rm st}+R_I$. Dies ist eine Aussage über die Funktionale des Blocks; originale Produktzeilen des Blocks werden nicht mit diesen Funktionalen identifiziert.

**hergeleitet.** Nehmen wir zuerst an, dass $V_{I,z}$ nicht konstant ist. Wähle eine konstante Zweierscheibe $Z\subset S^\perp$, welche die Ergänzungszeile links statisch oder null macht. Die Kombination einer Hyperebenen- und einer Treffbedingung ist nach dem Scheibenbau von §3.4 möglich. Dann verschwindet $R_I$ auf $Z$, und der statische Anteil restringiert in $C_Z$. Also $\epsilon\le1$ nach (ENV). Für $(\rho,l)=(5,9)$ folgt wie in der Vorarbeit zwingend $\epsilon=1$, $q=5$, $\dim G_Z=4$ und (SAT4): $G_Z=Z^\perp\otimes(Y_0^+)^\perp$ ist konstant. Insbesondere $R_I\subset G_Z\subset R^c$. Weil außerdem $R_{\rm st}\subset R^c$, ist $R_T\subset R^c$, also $\dim R_z-\dim R^c\le1$; Widerspruch. Damit fällt der nichtkonstante Zweierblock.

**hergeleitet.** Ist die Ausnahmeebene $S=V_{I,z}$ konstant, und hat $P_*$ Dimension eins oder schneidet $P_*$ den Raum $S$ nichttrivial, wähle $Z=S^\perp$. Dann verschwindet $R_I$ auf $Z$, und die Ergänzungszeile hat links Restriktionsrang höchstens eins. Das vorige (ENV)/(SAT4)-Argument gilt unverändert. Es folgt erneut $R_T\subset R^c$ und ein Widerspruch. Damit können nur zwei konstante komplementäre Zweiräume $S\oplus P_*=X^*$ übrig sein.

### 3.2 Die gemeinsame rechte Faser aus allen SAT4-Scheiben

**hergeleitet.** Nehme nun $S\oplus P_*=X^*$ an. Für jede Wahl konstanter Geraden $L_1\subset S$, $L_2\subset P_*$ setze $Z=(L_1\oplus L_2)^\perp$. Dann ist die Restriktion sämtlicher ursprünglicher linker Pencils des Zweierblocks auf $Z$ statisch oder null (ihre Koeffizienten liegen in der konstanten Ebene $S$). Daher liegt $R_I|_{Z\otimes Y}$ nach dem statischen Restriktionslemma in $C_Z$. Dasselbe gilt für $R_{\rm st}$. Die eine Ergänzungszeile ist links statisch auf $Z$, weil $P_*|_Z$ höchstens eindimensional ist. Also ist $\epsilon\le1$ nach (ENV), und wie vorhin erzwingt $(\rho,l)=(5,9)$ den SAT4-Fall. Es gibt somit für jedes Geradenpaar einen konstanten rechten Zweiraum $E_{L_1,L_2}$ mit

$$\boxed{R_z\cap((L_1\oplus L_2)\otimes Y^*)
=(L_1\oplus L_2)\otimes E_{L_1,L_2}.}\tag{ALL-SAT}$$

**hergeleitet.** Der Raum rechts ist konstant, also in $R^c$ enthalten. Schneidet man (ALL-SAT) mit $L_i\otimes Y^*$, erhält man

$$R^c\cap(L_i\otimes Y^*)=L_i\otimes E_{L_1,L_2}\quad(i=1,2).\tag{FIB}$$

Die Gleichheit folgt in beiden Richtungen: die rechte Seite liegt in $R^c$; umgekehrt liegt jedes Element des Schnitts in der linken Seite von (ALL-SAT). Für festes $L_1$ hängt die linke Seite von (FIB) bei $i=1$ nicht von $L_2$ ab, und umgekehrt für $i=2$. Deshalb müssen sämtliche $E_{L_1,L_2}$ gleich einem gemeinsamen konstanten Zweiraum $E_*\subset Y^*$ sein. Dieser Schluss verwendet die *gesamte* Familie zulässiger Scheiben; Konstanz von $G_Z$ für nur eine Scheibe würde nicht genügen.

**hergeleitet.** Jeder Funktionalsummand von $R_{\rm st}$ besitzt links eine konstante Punktgerade $p$. Schreibe eine konstante Form auf dieser Geraden als Summe ihrer Komponenten in $S$ und $P_*$. Durch Wahl je einer Geraden, welche die betreffende Komponente enthält (beliebige Gerade bei Nullkomponente), liegt $p$ in einem Raum $L_1\oplus L_2$ wie in (ALL-SAT). Für jeden zugehörigen Funktionalwert $p\otimes\xi\in R_z$ folgt daher aus (ALL-SAT) $\xi\in E_*$. Also gilt $R_{\rm st}\subset X^*\otimes E_*$. Diese Aussage benutzt keine zusätzliche Konstanz der einzelnen Blockräume.

**hergeleitet. Ausschluss.** Setze $Y''=E_*^\perp$ von Dimension acht. Der statische Anteil verschwindet auf $X\otimes Y''$; der Ausnahmeanteil $R_I\subset S\otimes Y^*$ verschwindet auf $v\otimes Y''$ für jedes $v\in S^\perp$. Wähle $v\ne0$ dort. Weil $R_z=R_{\rm st}+R_I+F r_*$, hat $R_z(v,-)|_{Y''}$ Rang höchstens eins. Das widerspricht (SN), welches Rang acht verlangt. Damit fällt auch die komplementäre konstante Ausnahmeebene. Folglich ist der Zweig $\gamma=1$ von $(5,9,13,1,3)$ vollständig ausgeschlossen. Das Fünftupel selbst bleibt wegen seines stabilen Zweigs offen. □

**offen.** Bei $(6,12,16,1,2)$ mit $\gamma=1$ lässt (PZ+) nach wie vor $\epsilon=1$ und $q\in\{4,5,6\}$ zu. Die exakte Form (SAT4) gilt nicht allgemein in diesen Fällen. Insbesondere gibt es bisher keine Rechtfertigung, (ALL-SAT) oder (FIB) dort anzunehmen. Es wird kein weiterer Zweig ausgeschlossen.

## 4. Abgleich, Abbruch und Prüfpflicht

**hergeleitet.** Die Entscheidung gegenüber den 14 Ausgangsfünftupeln lautet vollständig:

| $(\rho,l,h,\delta,s)$ | Alt $\gamma$ | Neu $\gamma$ | Begründung |
|---|---|---|---|
| (4,6,10,1,4) | 0 | 0 | offen |
| (4,7,11,1,4) | 0 | 0 | offen |
| (4,8,12,1,4) | 0 | — | §2.4 |
| (4,8,12,2,2) | 0 | — | §2.4 |
| (4,8,12,2,3) | 0 | — | §2.4 |
| (5,9,13,1,3) | 0,1 | 0 | §§2.6, 3 |
| (5,10,14,1,3) | 0 | 0 | offen |
| (5,10,14,1,4) | 0 | 0 | offen |
| (5,11,15,1,3) | 0 | — | §2.5 |
| (5,11,15,2,1) | 0 | — | §2.5 |
| (5,11,15,2,2) | 0 | — | §2.5 |
| (5,12,16,2,2) | 0 | — | §2.3 |
| (5,12,16,2,3) | 0 | — | §2.3 |
| (6,12,16,1,2) | 0,1 | 0,1 | offen |

**hergeleitet.** Zählung: acht vollständig ausgeschlossene Fünftupel, sechs verbleibende; von ursprünglich 16 Profil-$\gamma$-Paaren werden neun ausgeschlossen, sieben bleiben. (KT), (EQ-KT), (ESS) und der Sechsraumbeweis sind strukturelle Ausschlüsse, keine numerische Enumeration oder Suche nach Verfahren. Eine neue Filterrechnung ist nicht nötig, da ausschließlich die vorgegebenen 14 Zeilen der bereits gegengelesenen Restliste durchgegangen werden. Die Aussage „sechs bleiben“ ist dennoch relativ zu diesem Filter (Opus §7.2).

**offen. Prüfpflicht für eine unabhängige Gegenlesung.** Zuerst §2.1: (PURE), insbesondere die Verwendung der konstanten Schnitte der Punktklassensummanden statt unbewiesener individueller Konstanz. Danach §2.2: (CROSS), Anwendung (ENV) auf *jede* gekreuzte konstante Scheibe, Quotientenisomorphismus und der Minorenschluss für volle Auswertung auf jeder Achse. §2.3: der Verlust von höchstens $d$ bei jedem Schnitt entlang einer gekreuzten Kante. §2.4: im Gleichheitsfall die Erschöpfung der Dreierschnitte, direkte Summe der vier $T_i$, die Geradenfaser-Argumentation mit drei verschiedenen Richtungen und das Budget $\dim(E_1+E_2)\le2d-2$. Insbesondere (ESS) über $F$ für beliebige konstante Rechtsrestriktionen prüfen.

**offen. Prüfpflicht (zentraler neuer Schritt).** §2.5 gesondert gegenlesen: Die rechte Relation mit sämtlichen $c_j\ne0$, die Unabhängigkeit der sieben Zeilen nach generischer linker Restriktion trotz der rechten Relation, die daraus folgende Sättigung des *echten* Ranges 15 und (GEN-OUT). Im Lemma (RATIO) ist zu prüfen, dass die generische Scheibe auch durch ein generisches $w\in\ker a$ und eine freie Ergänzung $v$ beschrieben werden darf, dass alle Nenner wirklich nichtnull sind, und dass die rechte Seite der Rangbedingung bei Variation von $v$ fest bleibt. Der Schluss aus der linearen Bilddimension auf $\dim_k\langle p_j\rangle\le2$ ist der wesentliche neue Ausschluss der drei $l=11$-Profile. Keine Differentiation richtungsabhängiger Argumente.

**offen. Prüfpflicht (nichtstabiler Zweig).** §3.1: die vollständige BLOCK-Fallunterscheidung bei $\gamma=1$, statische Funktionalsummanden versus Originalzeilen und die Scheibenwahl bei bewegter Ausnahmeebene. §3.2: (ALL-SAT) für alle Geradenpaare, die Gleichheit der gemeinsamen rechten Faser aus (FIB) und der letzte Rang-eins-Widerspruch. Außerdem §2.6, die neue Komplementarität bei $(5,9,13,1,3)$ im stabilen Zweig. Opus §7.2 bleibt eigenständige Prüfpflicht für die Vollständigkeit des alten Filters, insbesondere $k_U\ge5$, $h\le\min(3k_U,4k_U-10)$ und $2(l-\rho)\le3t+k_U-p$. Keine neue unabhängige Prüfung dieser Ungleichungen hier.

**offen. Nächster gezielter Angriff.** In den beiden stabilen Parametern $(\rho,l)=(4,7)$ und $(5,10)$ liegt nur eine Dimension Abstand zur Gleichheit in (KT): $3(\rho-2)-(l-2)=1$. Die Klassifikation der vier Kernräume bei genau einem fehlenden Schritt könnte eine abgeschwächte Fassung von (RECT) liefern. Dafür müsste man erstmals die nichtmaximalen Dreierschnitte kontrollieren; das Gleichheitsargument oben ist hierfür ausdrücklich nicht ausreichend. Daneben bleibt die vollständige Ausnutzung der beiden gesättigten Multiplikationsabbildungen $\eta_1=\eta_2=0$ ein eigenständiger Hebel. Der $(6,12)$-Zweig verlangt außerdem eine neue Kontrolle der Scheiben bei $\gamma=1$ bzw. der nichtkomplementären Pencilebenen bei $\gamma=0$.

**hergeleitet. Abbruch.** Zwei Ansätze: (1) gekreuzte Scheiben und Gleichheitsklassifikation im stabilen Dualfall, (2) SAT4 als Familie im nichtstabilen Zweig $(5,9,13,1,3)$. Acht vollständige Profilausschlüsse und ein zusätzlicher $\gamma$-Ausschluss; kein dritter Ansatz. Keine Suche nach Verfahren, keine Repo-Änderung, keine Kontaktaufnahme, keine Einreichung. Kein Lean-Build und keine neue formale oder unabhängige Prüfung. Das Ergebnis bleibt außerhalb der Stufen, ungeprüft, ohne Status.
