Außerhalb der Stufen, ungeprüft, kein Status.

# 4210, Länge 63: Profilfilter, übertragbare Ausschlüsse und die neue Konduktorbilanz

## 0. Ergebnis zuerst

**hergeleitet.** Für eine hypothetische echte Zerlegung der Länge 63 gilt in der Sternnormalform `dim K = 23`, `dim Q = 13`, und der Yang-Schlupf ist $\upsilon=9+l-h$. Der angepasste Grundfilter zählt **1.133 Fünftupel** $(\rho,l,h,\delta,s)$, davon 331/306/225/158/86/27 für Schlupf 0/1/2/3/4/5. Der alte Filter bei Länge 62 wird mit demselben Programm exakt reproduziert: 238, davon 139/75/24. Es wäre falsch, nur die alte Restliste auf Länge 63 zu übertragen. Insbesondere kann der innere Rückkehrkern nicht von vornherein ausgeschlossen werden.

**hergeleitet.** Nach den in diesem Bericht tatsächlich angewandten zusätzlichen notwendigen Bedingungen verbleiben **576 Fünftupel**, mit folgender Aufteilung. Eine Zeile zählt ein Profil genau einmal, selbst wenn es mehrere Defektaufteilungen oder Werte von $\gamma$ besitzt. Die zusätzliche Spalte zählt die Tupel aus Profil und $(\Delta,\eta_1,\eta_2,\gamma)$; sie zählt weder Verfahren noch Sternbüschel.

| $\upsilon$ | Grundfilter | vollständig entfernt | Rest | Rest mit Defektaufteilung und $\gamma$ |
|---:|---:|---:|---:|---:|
| 0 | 331 | 306 | 25 | 25 |
| 1 | 306 | 200 | 106 | 243 |
| 2 | 225 | 42 | 183 | 637 |
| 3 | 158 | 6 | 152 | 1159 |
| 4 | 86 | 3 | 83 | 1320 |
| 5 | 27 | 0 | 27 | 693 |
| **Summe** | **1133** | **557** | **576** | **4077** |

**hergeleitet.** Der interessanteste positive Transfer ist die Konduktorkette. Ihre Eingangsbedingung ist nicht eigentlich „Schlupf zwei“, sondern die Gleichheit im Zweierschnittbudget bei beiden gesättigten Multiplikationsabbildungen. Bei Länge 63 lautet die entsprechende Konduktordimension $d_M=15+\rho$ statt $17+\rho$. Die um zwei kleinere rechte Seite der Peng–Wu-Bilanz kompensiert dies exakt. Das Kriterium unten schließt 13 Fünftupel im reinen Dualdefektzweig aus (drei davon mit $\upsilon=4$, zehn mit $\upsilon=5$; sämtliche früheren sechs Restprofile sind unter diesen 13). Im gemischten Defektzweig derselben Fünftupel ist der Schluss nicht automatisch gültig. Eine neue vollständige Ranguntergrenze folgt nicht.

**offen.** Insbesondere ist der voll gesättigte Zweig bei Länge 63 nicht geschlossen (25 Profile), und der Zweig $\Delta\ge3$ bleibt breit. Das Ergebnis ist ein vollständig reproduzierbarer **notwendiger Zahlenfilter mit expliziter Restbedingung**, keine Klassifikation aller algebraisch realisierbaren Profile. Es wird nicht behauptet, dass jedes noch nicht angewandte Spezialargument der alten Kette bei jedem Restprofil unmöglich wäre. Keine Suche nach Verfahren, keine Lean-Prüfung, keine Repo-Änderung. Abbruch nach den zwei Ansätzen: Transfer der allgemeinen Werkzeuge und Konduktorkette.

## 1. Lesestand und Eingänge

**übernommen (Quelle: GitHub).** Lesestand: [`26312840457f77a813816e117b79316baae07956`](https://github.com/Justus42/matmul-rank-n2m/commit/26312840457f77a813816e117b79316baae07956), Merge #1273 („Aufträge Kettenlesung Antigravity, Moonshot Länge 63“). Der Merge-Diff enthält die Neuanlage des Auftrags. Beim ersten Abruf stand main bereits auf `3470b588802b4a4b493327ef830d080ca7c4b83a`; ich fixiere den Aufnahme-Merge des Auftrags, nicht den späteren Kopf. Nur lesender Zugriff.

**übernommen (Quelle: Repo am Auftragsstand).** Maßgebliche Dateien unter [`erkundung/n2n/`](https://github.com/Justus42/matmul-rank-n2m/tree/26312840457f77a813816e117b79316baae07956/erkundung/n2n/): `auftrag-chatgpt-4210-laenge63.md`; `opus-kette-4210-63.md` §§0–2 (G1–G22); `chatgpt-laenge-6m2-m10.md` §§1–3,5; `chatgpt-moonshot-4210.md` §§3–5; `chatgpt-4210-rest6-kopplung.md` §§2–3. Zusätzlich für die Übertragbarkeit der einzelnen Ausschlüsse: `chatgpt-n4-beweisfassung.md` §3, `chatgpt-4210-gesaettigt.md` §§1–3, `chatgpt-4210-schlupf-eins.md` §§2–3, `chatgpt-4210-rho7.md` §§1–2, `chatgpt-4210-schlupf-zwei.md` §§2–3 und `chatgpt-4210-rest14.md` §§1–2. Die Eingänge werden relativ zur Kette übernommen, nicht erneut vollständig unabhängig gegengelesen. Die Nachrechnung unten ist rein ganzzahlig; externe Sätze (insbesondere Mirandola–Zémor) werden in der bereits in der Kette benutzten Form übernommen.

**übernommen (Quelle: Auftrag und Kette).** Der Ausgangspunkt ist die explorative Untergrenze 63, über jedem Körper. Sie wird hier als Eingabe benutzt, einschließlich des Ausschlusses von Nulltermen bei Länge 63. Die Obergrenze 64 in Charakteristik ungleich 2 ergibt sich durch Zerlegung nach den rechten fünf Spalten; in Charakteristik 2 nennt der Auftrag die bekannte Obergrenze 65. Das ist eine Blockzerlegung mit gemeinsamem linken Eingaberaum, keine gewöhnliche direkte Summe dreier disjunkter Tensorräume. Die Subadditivität liefert die obere Schranke, nicht automatisch die entsprechende untere Schranke.

## 2. Ansatz I: Grundfilter und allgemeine Dualwerkzeuge

### 2.1 Normalform und Budgets

**übernommen (Quelle: G2–G3, Moonshot 4210).** Nach Erweiterung zu einem unendlichen (für die Pencilargumente algebraisch abgeschlossenen) Konstantenkörper $k$ arbeite über $F=k(z)$, $X=F^4,Y=F^{10}$. Die nichtnullen Originalzeilen $a_t(z),b_t(z)$ sind linear in $z$, die Ausgabe $W:F^{63}\to X\otimes Y$ ist konstant und surjektiv. Es gelten (SN) auch nach Körpererweiterung und die vier Brent-Identitäten (B4). Wähle eine generische konstante Richtung $x_0$ mit Einheitsnenner $u=a(x_0)$; $q_x=a(x)/u$, $A=q_X$, $B=b(Y)$, $P=AB$, $\widehat W=W\operatorname{diag}(u)$, $\mathcal K=\ker\widehat W$ und $L=P/B$. Insbesondere $1\in A$, $\dim A=4$, $\dim B=10$. $D=(B:A)$ wird mit seinem Urbild in $Y$ identifiziert, $s=\dim D$, $U=Y/D$, $k_U=10-s$. Für generische Ergänzungsrichtungen sind $f_i:U\to L$ die Sterne, $\rho=\operatorname{rk}f_1$, $j=k_U-\rho$, $\delta=\dim(f_2(\ker f_1)+f_3(\ker f_1))$, $l=\dim L$ und $h=\operatorname{rk}H$ für die alte Koszulabbildung $H:U^3\to L^3$. Schreibe $q=l-\rho$ (eine Zahl, nicht die Punktauswertung $q_x$) und $t=\operatorname{rk}(\bar f_2,\bar f_3)$, Balken modulo $I_1=\operatorname{im}f_1$.

**hergeleitet.** Setze allgemein $r=60+e$. Dann

$$\dim\mathcal K=20+e,\quad \dim Q=10+e,\quad \lambda=\dim\mathcal K/P=10+e-l.$$

Für $e=3$ also $23,13,13-l$. Das Yang-Budget G4 ist $30+h\le l+3\dim Q$, folglich $h\le l+9$. G6 liefert $h\ge2\rho+\delta+t$ und $q\le2t$, also $3\rho+2\delta\le l+18$. Insbesondere $\rho\le10$ (außerdem $\rho\le k_U\le10$). Der Zahlfilter enthält die elementare Schranke $h\le3l$ explizit: Sie war bei Länge 62 wegen $l\ge3$ bereits durch $h\le l+6$ impliziert, ist es bei Länge 63 nicht mehr.

**hergeleitet.** Der Büschelbeweis aus Länge 62 §2 liefert längenunabhängig $l\le3\rho-\delta$ und die Defektbilanz. Zusammen folgt $3\delta\le18$. Bei $\delta=6$ sind beide Grenzen gleich, die Defektbilanz ist null. Dann $\ker C_i=T_i=\operatorname{im}B_i$ und $\operatorname{im}C_2\cap\operatorname{im}C_3=T_2\cap T_3=0$. Der gemischte Koeffizient $C_2B_3+C_3B_2=0$ erzwingt beide Summanden null, also $T_2=T_3=0$, im Widerspruch zu $\delta=6$. Somit **$0\le\delta\le5$**. Hier und bei allen weiteren Büschelfiltern geht keine Division durch 2 ein.

**übernommen (Quelle: G5–G10, G8 nach Kettenlesung §4).** Längenunabhängig sind die folgenden Bedingungen: $\rho\ge3$; $\delta\le2j$, $j\le2\delta$; $l\le3\rho-\max(\delta,j)$; $t\le\rho-\max(0,j-\delta)$; $\delta=1\Rightarrow t\le\rho-1$; $s\ge2,\delta=1\Rightarrow q\le2\rho-4$. Die Mehrkernschranke benutzt lediglich (QS), (SN) und $AB_D\subset B$, nicht $r=62$: $s\le5$, und $p=0,3,5$ für $s=0,1,\ge2$ ist eine untere Schranke für den Rückkehrspann. Die gekoppelte Rückkehr liefert $2q\le3t+k_U-p$ und $p\le3(k_U-t)$. Ein einziges $t$ muss alle Bedingungen erfüllen; es ist keine zusätzliche Profilzählkoordinate.

### 2.2 Der innere Rückkehrkern: exakt ein Sonderprofil behalten

**übernommen (Quelle: G11 und n4-Beweisfassung §3.5).** Mit $d=\dim D_0$ gelten $s-d\le3k_U-h$, und falls $d>0$, $d+9\le10$, also $d\le1$. Deshalb $h\le4k_U-9$; bei $d=0$ gilt $h\le4k_U-10$. Der Beweis der Brücke in Länge 62 §3.1 ist längenunabhängig: Bei $d>0$ ist $B=b(y)A^2$ für ein nichtnulles $y\in D_0$, weil die Quadrikenauswertung injektiv und zehn-dimensional ist. Die gemischten Brent-Identitäten liefern kubische Injektivität (auch in Charakteristik 3 durch den additiven reinen Kubikrest und den Spann der Zeilen). Daher ist zwingend

$$P_{\rm V}=(6,10,15,0,4).$$

**hergeleitet.** Das Veronese-Profil hat bei Länge 63 $\lambda=3$ und $\upsilon=4$. Astras altes Budget $\dim A\mathcal K\le35+4\cdot2=43$ steigt auf $47$, $\dim D^\vee\ge16$ statt 19, bei $\dim H^\vee=20$. Der alte Beweis von $d=0$ gilt deshalb nicht unverändert. Wir behalten genau $P_{\rm V}$ zusätzlich zum $h\le4k_U-10$-Filter; dieses Profil erzwingt tatsächlich $d=1$ durch (HK). Es ist kein realisierbares Verfahren gezeigt.

**hergeleitet.** Im Zweig $\Delta\le1$ für $P_{\rm V}$ greift der ursprüngliche Astra-Rahmenwechselschluss dennoch: Ab (A1) der Länge-62-Datei braucht er nur den Dualspalt höchstens eins, die Brent-Identitäten und die erzwungene Veronese-Struktur. Auch bei $\Delta=2,\gamma=0$ (stabiles $D^\vee$) greift er: Mindestens 18 unabhängige statische kubische Auswertungen spannen quadratisch ganz $S_2^*$ (eine nichtnullige Quadrik würde vier unabhängige Kubiken annullieren, also höchstens 16 statische Dimensionen zulassen). Der Wechselrang ist höchstens zwei, weil die statischen quadratischen Auswertungen linke Eigenvektoren des Rahmenwechsels sind. Das Lemma aus Astra §5 und der Schluss aus §6 über die Projektion modulo einer statischen quadratischen Auswertung bleiben unverändert gültig. Bei nichtstabilem $D^\vee$ und $\Delta\ge2$ ist dies nicht nachgewiesen; bei stabilem $D^\vee$, $\Delta\ge3$ fehlt die Rang-drei-Variante des Rahmenwechsellemmas. Wir entfernen nur die genannten Teilzweige. Das ist ein partieller Transfer von G12, kein Ausschluss des Profils insgesamt.

### 2.3 Exakte Dualspaltbilanz und Defektaufteilungen

**hergeleitet (Nachvollzug von G15).** Für $D^\vee=(A\mathcal K)^\perp$ und $H^\vee=\operatorname{row}(M\widehat W)$ liefert das Nennerargument (N) unverändert $D^\vee\subset AD^\vee\subset H^\vee$, $\dim H^\vee=10+l$. Die surjektive Multiplikationsabbildung $\Theta:L^3\to AP/P$ tötet $\operatorname{im}H$. Die zweite Multiplikationsabbildung $A\otimes(\mathcal K/P)\to A\mathcal K/AP$ ist ebenfalls surjektiv. Definiere

$$\eta_1=3l-h-\dim(AP/P),\qquad \eta_2=4\lambda-\dim(A\mathcal K/AP).$$

Dann $\dim A\mathcal K=(10+l)+(3l-h-\eta_1)+(4\lambda-\eta_2)=62-h-\eta_1-\eta_2$. Für $\Delta=\dim H^\vee-\dim D^\vee$ folgt

$$\boxed{\Delta+\eta_1+\eta_2=9+l-h=\upsilon.}\tag{SB63}$$

Alle drei Zahlen sind nichtnegative ganze Zahlen, $\eta_1\le3l-h$, $\eta_2\le4(13-l)$. Weiter $0\le\gamma=\dim AD^\vee-\dim D^\vee\le\Delta$. Die Sättigung beider Multiplikationsabbildungen ist äquivalent zu $\eta_1=\eta_2=0$, **nicht** zu $\upsilon=0$. Der reine Dualdefektzweig $\Delta=\upsilon$ existiert im Zahlenfilter auch bei Schlupf vier und fünf.

### 2.4 Konstante Produktsyzygien und die gesättigte Klasse

**übernommen (Quelle: G15–G18, FR-V/STR, gesättigt §3.1).** Bei $\Delta=0$ ist $D^\vee=H^\vee$ und stabil, der Produktsyzygienraum konstant (KON/ZS). Der konstante Raum liefert freie Rückkehr $X\otimes D\to Y$, also $s\le2$, und strikte Wurzelschranke $30-l<3(\rho-\delta)$. Bei $s=2$ liefert Q20 die Injektivität der gemeinsamen Quadrikenauswertung auf $\operatorname{Sym}^2 X\otimes D$ (20 Dimensionen), also $10+l\ge20$, d.h. $l\ge10$. Q20 setzt nach Prüfung seines Beweisgangs Konstanz und freie Rückkehr voraus, nicht $h=18$; die letztgenannte Zahl kommt erst im nachfolgenden Polynomargument vor.

**hergeleitet.** Diese Bedingungen gelten auch bei konstantem Produktdualraum und $\Delta>0$. Umgekehrt wird ihre Erfüllung nicht als Konstanzbeweis gewertet. Bei $\upsilon=0$ bleiben 25 Profile nach den hier zusätzlich angewandten KL/SL-Filtern (§3.1). Beispiel $(8,10,19,0,2)$: $30-l=20<24$, $l=10$, $s=2$, und die Koszulschranken sind verträglich. Der alte Rest war allein $(8,12,18,0,2)$, dort ergab die gemeinsame quadratische Auswertung einen 16-dimensionalen Koszulunterraum und nur zwei weitere Dimensionen im Bild. Bei $l=12$ ergibt $h=l+9=21$ bereits fünf statt zwei weitere Dimensionen; bei $l=13$ ändern sich zusätzlich der Zielraum und die mögliche Überschneidung. Das vektorwertige Polynomlemma selbst bleibt richtig, aber seine Hypothese „Alternationsbild höchstens zweidimensional“ ist nicht erzwungen. Bei $s=0,1$ steht der zweifache Q20-Unterraum gar nicht zur Verfügung. G17–G19 schließen somit nicht pauschal die Schlupf-null- oder -eins-Klasse. Die ersten Restprofile in der Ausgabe sind Zahlenbeispiele, keine Modelle.

### 2.5 Dualspalt eins und zwei: Scheiben, Hüllen und gekreuzte Gleichheit

**übernommen (Quelle: G16, G18–G21, Schlupf eins §§3.1–3.2 und Schlupf zwei §§3.2–3.6).** Bei $\Delta=1$ und nichtkonstantem Produktdualraum gibt es eine konstante Zweierscheibe $Z$ mit $R_z=R^c+G_Z$, $G_Z=R_z\cap(Z^\perp\otimes Y^*)$, und $R_Z$ konstant. Dies hängt nur von $\Delta=1$ ab, nicht von beiden Sättigungen: stabiler Dualraum liefert eine Originalergänzungszeile, der nichtstabile Fall einen konstanten linken Träger der Ausnahmefunktionale von Dimension höchstens zwei. Schreibe $q_Z=\dim R_Z-10$. Dann $5\le q_Z\le\rho$ und $0<l-q_Z\le4\rho-20$. Also $\rho\ge6$ und $l\le5\rho-20$. Falls der volle Produktdualraum doch konstant ist, sind stattdessen die Bedingungen aus §2.4 anzuwenden. Der Filter verwendet diese Disjunktion; er schließt nicht allein aus $\Delta=1$ auf Nichtkonstanz.

**hergeleitet.** Für $\Delta=1$ ist der Ausschluss einer echt bewegten Ausnahmegerade bei $\rho=6$ weiterhin möglich: Der konstante Dreierschnitt hat $l_V\le l-2\le8$ (denn $l\le10$), $k_V\ge7$. (Z3) verlangt $20-l_V<2(2\rho_V-k_V)\le10$, Widerspruch. Bei konstanter Ausnahmeebene und $s\ge3$ liefert der rechte RP-Schluss aus rho7 §2.3 weiterhin einen konstanten rechten Träger und damit einen konstanten vollen Rückkehrkern, Widerspruch zu freier Rückkehr. Für die Kombination $\rho=7,\delta=0,s=3,l=11,12$ können auch die alten Spezialargumente aus rho7 (bei $\Delta=1$, nicht notwendig bei $\upsilon=1$) weiter eingesetzt werden, soweit ihre konkreten Scheibenbedingungen hergestellt sind. Ich verwende im Zählprogramm jedoch nur die allgemeine, eben bewiesene PZ-Disjunktion, nicht diese zusätzlichen Unterfallentscheidungen. Die Restzahl ist dadurch konservativ. Im stabilen Zweig können etwa $\rho=6,l=6,s=4$ und zahlreiche größere Profile noch die allgemeinen Bedingungen erfüllen; aus PZ allein folgt keine der früheren sechs Restzeilen.

**übernommen (Quelle: G20, Schlupf zwei §3.2–3.5).** Für $\Delta\le2$ ist der Blockbau mit linearem Kneser längenunabhängig: $T=AD^\vee$ zerfällt auf Stabilisatorblöcke, deren linke Spanne das Budget $\sum_I(\dim A_I-1)\le\gamma$ erfüllt. Eine konstante Zweierscheibe kann so gewählt werden, dass ihre konstante Hülle höchstens $\epsilon\le\Delta-\gamma$ Dimensionen größer ist als der tatsächliche Scheibenproduktdualraum. Die Hüllenrückkehr und Variation geben

$$q_Z+\epsilon\ge5,\qquad l-q_Z\le4\rho-20+4\epsilon,\qquad q_Z\le\rho.$$

**hergeleitet.** Für die Existenz eines solchen $q_Z,\epsilon$ genügen als notwendige Zahlenbedingungen $\rho+(\Delta-\gamma)\ge5$ und $l\le5\rho-20+4(\Delta-\gamma)$: Setze in der rechten Seite das Maximum für $q_Z,\epsilon$ ein. (Das ist keine Behauptung, dass gerade diese Maxima als Scheibenrang und Hüllenzuwachs realisiert sind.) Bei $\Delta=2,\gamma=2$ folgt PZ ohne Hüllenzuwachs, also kein allgemeiner Widerspruch mehr. Bei $\Delta\ge3$ liefert die Konstruktion aus §3.4 der alten Datei nicht automatisch eine geeignete Zweierscheibe: Es können mehr als zwei gleichzeitige Bedingungen oder ein Block linker Dimension vier auftreten; der konstante gemeinsame Annulator und die statische Restriktion sind dann nicht gesichert. BLOCK selbst bleibt gültig, ENV in dieser Form nicht bewiesen.

**hergeleitet.** Bei stabilem $D^\vee$ ($\gamma=0$) gilt unabhängig vom Wert $\Delta$: Der konstante Anteil von $R_z$ hat Kodimension höchstens $\Delta$, weil die statisch getragenen Punktklassensummanden zu ihm gehören. Ergänze mit höchstens $\Delta$ originalen Produktzeilen vom Grad höchstens zwei. Die konstante Hülle des vollen Produktdualraums hat damit Zuwachs $E\le2\Delta$, also $\rho^+\le\rho+E$. Die strikte Wurzelschranke auf der Hülle lautet $30-l-E<3(\rho+E)$. Ihre Syzygiedimension ist für $\Delta\le5,l\le13$ positiv; insbesondere ist die notwendige Bedingung $30-l-2\Delta<3(\rho+2\Delta)$ zulässig. Keine freie Rückkehr auf dem tatsächlichen bewegten Kern wird daraus abgeleitet.

**hergeleitet.** G21 (KT und Gleichheitsfall) lässt sich exakt im folgenden Zweig verwenden: $\Delta=2,\gamma=0$ und $l>5\rho-16$. Dann kann keine konstante Zweierscheibe Hüllenzuwachs höchstens eins besitzen (PZ+). Die Kodimension des konstanten Anteils ist deshalb genau zwei, denn bei Kodimension eins kann man den linken Träger einer Originalergänzungszeile annullieren. Der alte C2/PURE-Schluss gilt: Der konstante Anteil wird von konstanten reinen Tensoren aufgespannt. Die beiden ursprünglichen Ergänzungszeilen müssen komplementäre konstante linke Pencilebenen haben (sonst konstruiert man eine Scheibe mit $\epsilon\le1$). Alle gekreuzten Scheiben behalten beide Ergänzungsdimensionen modulo dem konstanten Anteil, wiederum weil $\epsilon\le1$ verboten ist. Damit gelten CROSS und KT:

$$l-2\le3(\rho-2),\qquad l\le3\rho-4.$$

**hergeleitet.** Bei Gleichheit und $\rho=4$ bzw. 5 führt die alte Rechteckanalyse unverändert zum Widerspruch: Für $d_*=\rho-2$ erhält man $S_i\otimes E_i$ im konstanten Dualraum, $\dim E_i=d_*$, $d_*\le\dim(E_1+E_2)\le2d_*-2$; der Restquotient hat Dimension $10-d_*$. Bei $\rho=4$ folgt der acht-dimensionale Rechtsquotient mit unentbehrlicher rechter Basisform (ESS), bei $\rho=5$ entweder dasselbe oder der 7/6-Fall, der mit GEN-OUT/RATIO scheitert. Diese Beweise benutzen weder $h=l+4$ noch $\delta,s$ noch $r=62$. Bei $\rho\ge6$ ist Gleichheit im vorliegenden Fenster $l\le13$ und $l>5\rho-16$ ohnehin nicht möglich (z.B. $\rho=6$ würde $l\ge15$ verlangen). Das Programm nutzt genau diese Bedingungen, nicht eine unbedingte KT-Schranke. Für $\Delta=2,\gamma=0,l\le5\rho-16$ fehlt die Erhaltung beider Ergänzungsdimensionen; für $\gamma>0$ oder $\Delta>2$ fehlt C2/PURE in der verlangten Form. Dies ist der genaue Abbruchpunkt dieses Gleichheitswerkzeugs.

## 3. Ansatz II: Konduktorkette — ein längenübergreifendes Kriterium

### 3.1 Kernlinien und neue universelle Filter

**übernommen (Quelle: rest6 §§2.1–2.2,3.1).** Bei $\delta=1$ gibt es nur $j=1$ oder $j=2$. Bei $j=2$ liefert KL eine feste Bildgerade $C\subset L$ und $U_C$ der Dimension drei mit Sternraum $V^*\otimes C$, $V=X/Fx_0$. Bei $j=1$ sei $C'$ der Spann aller generischen Kernbilder, $c=\dim C'$. Nach SL entspricht der Spann der Kernlinien $S_0$ genau dem Schnitt des Sternraums mit $V^*\otimes C'$ und hat Dimension $c+1$. Die Sylvester-Rangungleichung und die Irreduzibilität der Kernlinienfamilie liefern einen zweidimensionalen Spann der ersten Faktoren. Also gibt es $w_0\ne0$ in $V$ mit $f_{w_0}(U_C)=0$, wo $U_C$ dem Raum $S_0$ entspricht. Diese Argumente enthalten keine Längenannahme. Die Quotientensterne auf $U'=U/U_C,L'=L/C'$ sind generisch injektiv, $\dim U'=\rho-c$, $\dim L'=l-c$, $q=l-\rho\le2(\rho-c)$. Folglich $1\le c\le\rho-\lceil q/2\rceil$.

**hergeleitet.** Im Einkernfall folgt $h\le3(\rho-c)+3c=3\rho$ durch Projektion von $H$ nach $(L/C')^3$ und Faktorisierung des projizierten Operators durch $(U/U_C)^3$. Im Zweikernfall erhält man dieselbe obere Schranke aus $\operatorname{rk}H'=h-3$ und $\dim U'=\rho-1$. Deshalb gilt **$\delta=1\Rightarrow h\le3\rho$** ohne Sättigung.

**hergeleitet.** Im Einkernfall mit $s>0$ ist sogar jeder Wert $c$ mit $\lceil q/2\rceil\ge\rho-c$ unmöglich. Beweis: Für generisch injektiven ersten Quotientenstern ist der Rang der gestapelten beiden anderen Sterne modulo seinem Bild mindestens $\lceil q/2\rceil$. Bei dieser Ungleichung ist er gleich $\dim U'$, also ist $\ker H'=0$ (auch wenn $U'=0$). Die gekoppelte echte Rückkehr zwingt $G_i(D)\subset U_C$. Da $f_{w_0}(U_C)=0$, folgt $f_xG_{w_0}=0$ für alle $x$, mithin $G_{w_0}=0$. Multiplikation mit $q_{w_0}$ erhält den nichtnullen Raum $b(D)$; über dem algebraischen Abschluss von $F$ hat sie dort einen nichtnullen Eigenvektor $b_0$. Dann $(q_{w_0}-\mu)b_0=0$ mit $q_{w_0}-\mu\ne0$ in $A$, gegen (SN). Hier ist keine Konstanz von $w_0$ in $z$ nötig; das ist ein algebraisches Eigenvektorargument, keine Differentiation. Damit wird im Zahlenfilter die Menge der möglichen $c$ exakt nach diesen notwendigen Bedingungen gebildet. Bei $s=0$ darf man diese Invarianzbarriere nicht benutzen.

### 3.2 Das übertragbare Sättigungskriterium

**hergeleitet.** Setze nun voraus: (i) beide Sättigungen $\eta_1=\eta_2=0$ (also $\Delta=\upsilon$), (ii) $\delta=1$ und entweder $j=2$ oder $j=1,c=1$, (iii) die beiden Grenzen im Quotienten-Rangbudget stimmen überein:

$$\boxed{h-2\rho-1=\left\lceil\frac{l-\rho}{2}\right\rceil.}\tag{R3*}$$

In beiden Kernfällen gilt $\dim U_C=j+1$, $\dim U'=\rho-1$ und $C^3\subset\operatorname{im}H$, wie in rest6 §2.2. Daher $\operatorname{rk}H'=h-3$. Für generische Richtungen und $d_0=\operatorname{rk}(f'_2\bmod I'_1)$ gilt $\lceil(l-\rho)/2\rceil\le d_0\le h-2\rho-1$: der gestapelte Stern hat Rang mindestens $d_0$ und der injektive erste Stern bestimmt die ersten beiden Komponenten eines Koszulkernvektors durch die dritte. Bei (R3*) ist $d_0$ exakt der gemeinsame Wert. Hier steht $d_0$ für eine Rangzahl, nicht für den inneren Rückkehrkern $D_0$.

**hergeleitet.** Sei $\mathcal N=\mathcal K^\perp$ (Dimension 40), $M=\langle1,q_1,q_2\rangle$. Für $d_M=\dim(\mathcal N:M)=63-\dim(M\mathcal K)$ gilt wegen zweiter Sättigung $M\mathcal K\cap AP=MP$ und $\dim((M\mathcal K+AP)/AP)=3\lambda$. Wegen erster Sättigung $AP/MP\simeq L/(I_1+I_2)$, also Dimension $l-\rho-d_0$. Damit

$$\begin{aligned}
 d_M&=\dim D^\vee+\lambda+l-\rho-d_0\\
 &=23-\Delta+l-\rho-d_0\\
 &=23-(9+l-h)+l-\rho-d_0\\
 &=14+h-\rho-d_0=15+\rho.\tag{DM63}
\end{aligned}$$

Allgemein ist die entsprechende Formel bei $r=60+e$ gleich $21-2e+\rho$. Der entscheidende Transfer ist die gemeinsame Verwendung beider Sättigungen, nicht die Kleinheit von $\Delta$. Ohne Sättigung sind die beiden exakten Quotientenrechnungen nicht gerechtfertigt.

### 3.3 Der Zwei-Konduktor-Schritt bleibt exakt

**hergeleitet.** Aus $C^3\subset\operatorname{im}H=\ker\Theta$ folgt für einen Lift $g$ der Bildgeraden $Ag\subset P$. Setze $B_*=(P:A)$, $c_*=\dim B_*-10\ge1$. Dann $MB_*\subset P\subset\mathcal N^\perp$. Die perfekte Kreuzpaarung aus rest6 §2.4 auf den Quotienten $\mathcal N^\perp/B_*$ und $B_*^\perp/\mathcal N$ liefert

$$d_M+z_M\ge3(40+\dim B_*)-2\cdot63=24+3c_*,\qquad z_M=\dim(B_*:M).\tag{PW63}$$

Für generisches $x$ ist $z_M\le\dim\{t\in B_*:q_xt\in B_*\}\le10-\rho+2c_*$: Auf $B$ ist die Urbilddimension von $B_*/B$ höchstens $10-\rho+c_*$, außerhalb $B$ stehen höchstens $c_*$ weitere Dimensionen bereit. Mit (DM63) folgt $24+3c_*\le25+2c_*$, also $c_*=1$, alle Ungleichungen sind Gleichheiten. Die Konduktorbilanz gleicht sich gegenüber Länge 62 genau aus.

**hergeleitet.** Somit $E_0=B_* = B+Fg$, $\dim E_0=11$; für ein generisches Paar $x,w$ haben die beiden Räume $(E_0:\langle1,q_x\rangle)$ und $(E_0:\langle1,q_w\rangle)$ und ihr Schnitt alle Dimension $n=12-\rho$. Die Gleichheit auf einer dichten offenen Menge und Linearität in der Richtung erzwingen $E_1=(E_0:A)$ mit $\dim E_1=n$, $\dim(E_1\cap B)=n-1$. Insbesondere $E_0=B+E_1$, $E_0/E_1\simeq U'$, und seine induzierten Sterne nach $P/E_0$ sind die Quotientensterne $f'_i$. Dies ist exakt die alte Konstruktion; weder SN auf $E_0$ noch die Annahme eines festen rechten Rahmens wird verwendet.

### 3.4 W2 und K7: längenunabhängiger iterativer Ausschluss

**übernommen (Quelle: rest6 §§2.5,2.8).** Für $E_{i+1}=(E_i:A)$ mit $E_{-1}=P$ liefern die induzierten Rückkehrabbildungen auf $V_i=E_{i-1}/E_i$ die Gleichungen (KR), (KQ): $\dim E_i-\dim E_{i+1}\le\dim\ker H(g_{1,i},g_{2,i},g_{3,i})$. Sobald eine Richtungsabbildung injektiv ist, bestimmt eine Komponente das ganze Lösungstupel; liegt ein weiteres Bild nicht im Bild der ersten, sinkt die Schranke um eins. (SN) auf $B$ und das elementare Wachstum $\dim AB'\ge3+\dim B'$ für $0\ne B'\subset B$ geben (W2): für $\dim E_{i+1}\ge2$ gilt $\dim E_{i+1}\le\dim E_i-2$; bei Gleichheit $AE_{i+1}=E_i$ und $\dim(E_{i+1}\cap B)=\dim E_{i+1}-1$. (K7) besagt bei $\dim E_0/B=1$: Für $0\ne b\in B$ und $A^2b\subset E_0$ gilt $\dim A^2b\ge7$. Die Beweise von W2 und K7 hängen nur an der Kodimension eins, (SN) und (bei K7) dem linearen Kneser-Satz auf dem Träger von $b$; keine Zahl 62 geht ein.

**hergeleitet.** Setze $\kappa=3\rho-h$. Aus der Quotienten-Koszulrechnung ergibt sich $\dim E_2\ge n-\kappa$. Für $\kappa\le1$ ist dies mit W2 unvereinbar, sobald $n\ge3$ (hier $j\ge1$, also $\rho\le9$, $n\ge3$). Bei $\kappa=2$ und $\rho\le6$ gilt $n\ge6$, und W2 erzwingt $\dim E_2=n-2$, $AE_2=E_1$. Für die nächste Stufe ist der Definitionsraum $V_2$ zweidimensional, der gemeinsame Kern null, und die Bilder spannen mindestens zwei Dimensionen: aus $\dim(E_1\cap B)=n-1$ folgt $\dim AE_1\ge n+2$. Der Rang-eins-Raum-Satz (gemeinsame Bildgerade oder gemeinsamer Kern) liefert daher eine generisch injektive Richtungsabbildung. Nun $\dim E_3\ge n-4\ge2$ und W2 erzwingt Gleichheit; auch $AE_3=E_2$. In den weiteren Stufen haben Definitionsraum und Bildspann jeweils Dimension zwei (wegen der vorigen Gleichheiten). Der gemeinsame Kern bleibt null, also gilt dieselbe Rang-eins-Argumentation. Solange die untere Schranke für die nächste Stufe mindestens zwei beträgt, erzwingt W2 jeweils eine Abnahme um genau zwei und die volle Bildgleichheit.

**hergeleitet.** Ist $n$ gerade, erreicht die Kette ab $E_1$ schließlich einen zweidimensionalen Raum $E_a$ ($a\ge3$), dessen Schnitt mit $B$ eindimensional ist. Für $0\ne b\in E_a\cap B$ gilt $A^2b\subset E_{a-2}\subset E_0$, $\dim E_{a-2}=6$, gegen K7. Ist $n$ ungerade ($n\ge7$), erreicht die Kette einen dreidimensionalen Raum $E_a$, dessen Schnitt mit $B$ Dimension zwei hat, und $\dim E_{a-2}=7$. Jeder nichtnulle $b$ in diesem Schnitt muss $A^2b=E_{a-2}$ erfüllen. Wähle eine Koordinate, an der der letztere Raum nicht identisch null ist, und ein nichtnulles $b$ aus dem zweidimensionalen Schnitt, das dort verschwindet. Widerspruch. Damit gilt das neue Kriterium:

$$\boxed{\begin{gathered}
 \eta_1=\eta_2=0,\ \delta=1,\ (j=2\ \text{oder}\ j=1,c=1),\ \text{(R3*)},\\
 \kappa\le1\quad\text{oder}\quad(\kappa=2,\ \rho\le6)
 \quad\Longrightarrow\quad\text{keine echte Zerlegung}.
\end{gathered}}\tag{K63}$$

**hergeleitet.** Für $j=1$ wird der numerische Ausschluss nur dann vorgenommen, wenn §3.1 alle Werte $c\ge2$ ausschließt und $c=1$ der einzige übrig gebliebene Wert ist. Die früheren sechs Profile erfüllen die Bedingung, bei Länge 63 nun mit $\Delta=5$ im reinen Dualdefektzweig. Das Programm findet insgesamt die folgenden 13 Fünftupel, bei denen K63 zusätzlich einen ganzen reinen Dualdefektzweig eliminiert (alle $\gamma$ in diesem Zweig; ggf. war ein Teil davon bereits durch andere Bedingungen ausgeschlossen):

| Profil | $\upsilon=\Delta$ |
|---|---:|
| (3,3,7,1,5) | 5 |
| (3,4,8,1,5) | 5 |
| (4,5,10,1,4) | 4 |
| (4,6,10,1,4) | 5 |
| (4,7,11,1,4) | 5 |
| (5,8,13,1,3) | 4 |
| (5,9,13,1,3) | 5 |
| (5,10,14,1,3) | 5 |
| (5,10,14,1,4) | 5 |
| (6,11,16,1,2) | 4 |
| (6,12,16,1,2) | 5 |
| (6,13,17,1,2) | 5 |
| (6,13,17,1,3) | 5 |

**offen.** Wenn R3* nicht gilt, ist $d_0$ nicht exakt fixiert. Schon die erste Konduktorbilanz kann eine Kodimension $c_*>1$ erlauben; dann sind W2 und K7 nicht in der alten Form verfügbar. Wenn eine Multiplikationsabbildung nicht gesättigt ist, fehlen die exakten Schnitte in DM63; insbesondere darf man nicht einfach das alte $E_0$ voraussetzen. Bei $\kappa\ge3$ erzwingt KQ keine Abnahme um höchstens zwei. Bei $\kappa=2,\rho\ge7$ wird der zweite Konduktorschritt zu klein, um W2 mit anschließendem K7 anzuwenden. Für $\delta\ne1$ fehlt bereits die gemeinsame Bildgerade, und im Einkernfall mit möglichen $c\ge2$ fehlt die Kodimension-eins-Konstruktion. Das sind die konkreten Restbedingungen der Methode, auch für $\Delta>2$.

## 4. Restklassen nach Schlupf und Dualdefekt

**hergeleitet.** Die folgende Matrix ist die Zahl der noch nicht ausgeschlossenen Fünftupel je festem $\upsilon$ und $\Delta$ nach **allen im Programm implementierten** Tests. Ein Profil kann in derselben Zeile mehrfach vorkommen; die Zeilensumme ist deshalb nicht die Anzahl unterschiedlicher Profile. Defektaufteilungen sind durch SB63 und die Kapazitäten in §2.3, $\gamma$ durch die expliziten Tests im Anhang vollständig angegeben. Dies ist eine kompakte vollständige Kodierung der Restliste des gewählten Filters.

| $\upsilon$ | $\Delta=0$ | 1 | 2 | 3 | 4 | 5 | verschiedene Profile |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 25 | – | – | – | – | – | 25 |
| 1 | 20 | 106 | – | – | – | – | 106 |
| 2 | 11 | 62 | 183 | – | – | – | 183 |
| 3 | 4 | 28 | 106 | 152 | – | – | 152 |
| 4 | 2 | 9 | 49 | 83 | 80 | – | 83 |
| 5 | 0 | 0 | 8 | 27 | 27 | 17 | 27 |

**hergeleitet.** Für $\upsilon=0$ gilt volle Sättigung und KON; der alte Q20/Koszul-Gleichheitsfall ist nicht mehr erzwungen. Für $\upsilon=1$ bleibt KON für den reinen Multiplikationsdefekt, PZ und RP für $\Delta=1$; die alten Spezialprofile waren Folge des engeren Zahlenfilters. Für $\upsilon=2$ sind alle drei Dualspaltwerte wieder möglich; insbesondere ist $\Delta=2,\gamma=2$ nicht mehr pauschal ausgeschlossen. Bei $\upsilon=3,4,5$ sind alle Defektzweige mit $\Delta\le2$ durch dieselben Werkzeuge beschränkt, aber für $\Delta\ge3$ fehlt die Scheibenklassifikation; K63 nutzt noch einen Teil der reinen Dualdefekte. Die große Mehrheit der verbleibenden Profile hat mindestens einen Restzweig mit $\Delta\ge3$ oder ist von den engen Gleichheitsbedingungen der Konduktorkette weit entfernt.

**offen.** Die Zahlen sind bewusst nicht als maximal mögliche Reduktion aller bekannten Speziallemmata ausgegeben: Insbesondere die lokale FR-proj/EXT-Feinarbeit aus rho7 ist nicht vollständig für jede mögliche Zweierscheibe neu aufgerollt. Sie setzt tatsächliche Konstanz der Scheibenrestriktion (nicht nur der Hülle) und im bewegten Fall eine genaue Trägerzerlegung voraus. Der vollständige Rest *dieses* Filters ist durch das Programm eindeutig bestimmt; eine stärkere Analyse kann weitere Zeilen entfernen. Der Bericht hält an der vorgegebenen Abbruchregel fest. Ein Abstieg auf zwei Verfahren für $\langle4,2,5\rangle$ wird nicht behauptet; es fehlt eine Zwangszerlegung der 63 Originalprodukte nach rechten Spalten, insbesondere eine Kontrolle gemischter rechter und Ausgabefaktoren. Die alternative Additivitätsidee wurde nicht als dritter Ansatz verfolgt.

## 5. Zählprogramm und unveränderte Rohausgabe

**hergeleitet.** Python 3, nur Standardbibliothek und Ganzzahlarithmetik. Die Funktion `profiles` zählt den Grundfilter; `fails` implementiert exakt die in §§2–3 beschriebenen zusätzlichen notwendigen Tests in angegebener Reihenfolge. Die erste Kontrollzeile reproduziert die Länge-62-Grundliste, nicht den dortigen vollständigen algebraischen Ausschluss. Für einen Restzustand gilt `fails(p,*x) is None`. Zum Ausgeben der vollständigen Restliste kann man die letzte Schleife aktivieren. Die Häufigkeiten der Ausschlussgründe sind disjunkt durch die Reihenfolge der Tests und deshalb keine unabhängigen Anzahlen der Beweisstärken.

```python
from collections import Counter

def profiles(e):
 Q=10+e; out={}
 for rho in range(3,11):
  for delta in range(2*e):
   for k in range(5,11):
    s=10-k;j=k-rho;p=5 if s>=2 else 3 if s==1 else 0
    if not (delta<=2*j and j<=2*delta):continue
    for l in range(rho,min(Q,3*rho-max(delta,j))+1):
     q=l-rho
     if delta==1 and s>=2 and q>2*rho-4:continue
     for h in range(2*rho+delta,min(l+3*e,3*k,3*l,4*k-9)+1):
      P=(rho,l,h,delta,s)
      if h>4*k-10 and not (e==3 and P==(6,10,15,0,4)):continue
      ts=[t for t in range(rho-max(0,j-delta)+1) if q<=2*t and h>=2*rho+delta+t and 2*q<=3*t+k-p and p<=3*(k-t) and (delta!=1 or t<=rho-1)]
      if ts:out[P]=ts
 return out

def slack(P,e=3):return 3*e+P[1]-P[2]
def const(P):
 r,l,h,d,s=P
 return s<=2 and 30-l<3*(r-d) and (s!=2 or l>=10)
def pz(P,E):
 r,l,*_=P
 return r+E>=5 and l<=5*r-20+4*E

def fails(P,D,a,b,g):
 r,l,h,d,s=P; j=10-s-r; v=slack(P)
 if b>4*(13-l) or a>3*l-h:return 'Defektkapazitaet'
 if d==1 and h>3*r:return 'KL/SL/Hprime'
 cvals=[]
 if d==1 and j==1:
  cvals=[c for c in range(1,r-(l-r+1)//2+1) if s==0 or (l-r+1)//2<r-c]
  if not cvals:return 'SL/Invarianz'
 if D==0 and not const(P):return 'KON/FR/STR/Q20'
 if D==1 and not const(P) and (r<6 or not pz(P,0)):return 'PZ strikt'
 if D<=2 and not pz(P,D-g):return 'PZ+'
 if g==0:
  E=2*D
  if 30-l-E>0 and 30-l-E>=3*(r+E):return 'RH-X'
  if D==2 and l>5*r-16 and l>3*r-4:return 'KT'
  if D==2 and l>5*r-16 and r in (4,5) and l==3*r-4:return 'KT-Gleichheit'
 if P==(6,10,15,0,4) and (D<=1 or (D==2 and g==0)):return 'Veronese/Astra'
 if a==b==0 and d==1 and (j==2 or (j==1 and cvals==[1])) and h-2*r-1==(l-r+1)//2:
  kap=3*r-h
  if kap<=1 or (kap==2 and r<=6):return 'Konduktor'
 return None

def states(P):
 v=slack(P)
 for D in range(v+1):
  for a in range(v-D+1):
   b=v-D-a
   for g in range(D+1):yield D,a,b,g
if __name__=='__main__':
 for e in [2,3]:
  P=profiles(e);print(e,len(P),sorted(Counter(slack(p,e) for p in P).items()))
  if e==3:
   for v in sorted(set(map(slack,P))):
    rows=[p for p in P if slack(p)==v]; ss={p:[x for x in states(p) if not fails(p,*x)] for p in rows}; excluded=Counter(fails(p,*x) for p in rows for x in states(p) if fails(p,*x)); print(v,len(rows),sum(bool(x) for x in ss.values()),dict(sorted(Counter(D for x in ss.values() for D in set(t[0] for t in x)).items())),sum(map(len,ss.values())),dict(excluded))
   print('Konduktorprofile', sorted(set(p for p in P for x in states(p) if fails(p,*x)=='Konduktor')))
   print('Gesamt',sum(any(not fails(p,*x) for x in states(p)) for p in P),sum(sum(not bool(fails(p,*x)) for x in states(p)) for p in P))
   print('Beispiele',[(v,next((p,x) for p in P if slack(p)==v for x in states(p) if not fails(p,*x))) for v in range(6)])
   print('Alt-Einkern', [(x,fails((5,10,14,1,4),*x)) for x in states((5,10,14,1,4)) if x[0]==5])

# Vollständige Restliste bei Bedarf ausgeben:
# for p in sorted(profiles(3)):
#     rs = [x for x in states(p) if not fails(p,*x)]
#     if rs: print(p, rs)
```

**hergeleitet.** Unveränderte Rohausgabe:

```text
2 238 [(0, 139), (1, 75), (2, 24)]
3 1133 [(0, 331), (1, 306), (2, 225), (3, 158), (4, 86), (5, 27)]
0 331 25 {0: 25} 25 {'KON/FR/STR/Q20': 296, 'KL/SL/Hprime': 10}
1 306 106 {0: 20, 1: 106} 243 {'KON/FR/STR/Q20': 513, 'Defektkapazitaet': 53, 'PZ strikt': 384, 'KL/SL/Hprime': 31}
2 225 183 {0: 11, 1: 62, 2: 183} 637 {'KON/FR/STR/Q20': 576, 'Defektkapazitaet': 101, 'PZ strikt': 606, 'PZ+': 247, 'KL/SL/Hprime': 66, 'KT-Gleichheit': 15, 'KT': 2}
3 158 152 {0: 4, 1: 28, 2: 106, 3: 152} 1159 {'KON/FR/STR/Q20': 525, 'Defektkapazitaet': 234, 'PZ strikt': 684, 'RH-X': 9, 'PZ+': 400, 'KL/SL/Hprime': 109, 'KT-Gleichheit': 32, 'KT': 8}
4 86 83 {0: 2, 1: 9, 2: 49, 3: 83, 4: 80} 1320 {'KON/FR/STR/Q20': 355, 'Defektkapazitaet': 246, 'PZ strikt': 526, 'RH-X': 8, 'PZ+': 381, 'KL/SL/Hprime': 105, 'Konduktor': 15, 'KT-Gleichheit': 30, 'KT': 13, 'Veronese/Astra': 11}
5 27 27 {2: 8, 3: 27, 4: 27, 5: 17} 693 {'KON/FR/STR/Q20': 140, 'Defektkapazitaet': 119, 'PZ strikt': 242, 'RH-X': 3, 'PZ+': 222, 'Konduktor': 60, 'KT-Gleichheit': 24, 'KT': 9}
Konduktorprofile [(3, 3, 7, 1, 5), (3, 4, 8, 1, 5), (4, 5, 10, 1, 4), (4, 6, 10, 1, 4), (4, 7, 11, 1, 4), (5, 8, 13, 1, 3), (5, 9, 13, 1, 3), (5, 10, 14, 1, 3), (5, 10, 14, 1, 4), (6, 11, 16, 1, 2), (6, 12, 16, 1, 2), (6, 13, 17, 1, 2), (6, 13, 17, 1, 3)]
Gesamt 576 4077
Beispiele [(0, ((8, 10, 19, 0, 2), (0, 0, 0, 0))), (1, ((6, 6, 14, 0, 4), (1, 0, 0, 0))), (2, ((4, 4, 11, 1, 4), (2, 0, 0, 0))), (3, ((3, 3, 9, 1, 5), (3, 0, 0, 0))), (4, ((3, 3, 8, 1, 5), (3, 0, 1, 0))), (5, ((3, 3, 7, 1, 5), (3, 0, 2, 0)))]
Alt-Einkern [((5, 0, 0, 0), 'Konduktor'), ((5, 0, 0, 1), 'Konduktor'), ((5, 0, 0, 2), 'Konduktor'), ((5, 0, 0, 3), 'Konduktor'), ((5, 0, 0, 4), 'Konduktor'), ((5, 0, 0, 5), 'Konduktor')]
```

## 6. Prüfpflicht für die Gegenlesung

**offen.** (1) Längenunabhängigkeit von G5–G10, insbesondere die generische Wahl von $t$ und die Ersetzung der Defektgrenze durch $\delta\le5$; (2) Erhalt genau eines Veronese-Sonderprofils, einschließlich des partiellen Astra-Transfers bei $\Delta=2,\gamma=0$; (3) Q20 ohne $h=18$, strikte PZ-Disjunktion bei $\Delta=1$, Hüllenabschätzung für $\gamma=0$ bis $\Delta=5$; (4) die Gültigkeit von C2/PURE/CROSS bei der neuen hinreichenden Voraussetzung $l>5\rho-16$ und $\Delta=2,\gamma=0$; (5) SL-Invarianz und das allgemeine $h\le3\rho$ bei $\delta=1$; (6) besonders DM63/PW63 mit beiden Sättigungen und die generische Schnittgleichheit; (7) K63 für die Iteration bis zur Dimension zwei oder drei, insbesondere die Voraussetzung $n\ge6$ bei $\kappa=2$, die SN-Beschränkung auf $B$ und K7 im Träger; (8) unabhängige Wiederholung des Zahlenfilters, inklusive der Unterscheidung von Fünftupeln und erweiterten Zuständen. Kein Beweis der Untergrenze 64; die Rangfrage bleibt offen.
