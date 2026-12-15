Außerhalb der Stufen, ungeprüft, kein Status.

# Paket A8-1 — ⟨4,2,8⟩, Länge 50: konstante Produktdualräume

## 0. Ergebnis

**hergeleitet (relativ zu den unten bezeichneten Eingängen).** Von den 15 beauftragten Zuständen mit Δ = 0 sind **13 ausgeschlossen, zwei bleiben offen**, über jedem Körper. Sieben Ausschlüsse beruhen auf Q20 (zwei freie Rückkehrkerne), sechs auf Wurzel-Starrheit (ROOT, SV und WS1). Die beiden offenen Profile sind genau

$$ (\rho,l,h,\delta,s)=(7,9,15,0,1),\qquad (7,10,16,0,1). $$

Beide haben Schlupf null. Für diese beiden wurde zusätzlich eine Zeilenzählung aus der Stabilität des Produktdualraums durchgeführt. Im zweiten Profil erzwingt sie genau 36 links projektiv statische und 14 links projektiv bewegte Originalzeilen; alle bewegten Zeilen sind aktiv, ihre Ausgabefaktoren bilden eine Basis des Produktsyzygienraums. Im ersten Profil ist die entsprechende Aufteilung 34/16 oder 35/15; es gibt höchstens eine inaktive bewegte Zeile. Die statischen Punktklassen tragen jeweils mindestens das Doppelte ihrer Dualdimension. Diese Struktur ist notwendig, aber kein Ausschluss.

**offen.** Dies ist weder eine Gegenlesung durch einen zweiten Agenten noch eine Lean-Formalisierung. Insbesondere wird NICHT $R_K(\langle4,2,8\rangle)\ge51$ behauptet. Die sieben Q20- und sechs Wurzel-Ausschlüsse sind m-Transfers; die Wurzel-Starrheit stammt aus dem bereits abgelegten, am Lesestand noch nicht gegengelesenen A9-1-Bericht. Sie wird hier vollständig für die benötigte Lage hergeleitet. Die neue Zeilenzählung bedarf ebenfalls einer Gegenlesung.

## 1. Lesestand, Auftrag und Eingänge

**übernommen (GitHub, Branch-Abfrage).** Lesestand ist [`7f042ee96fe7b7abbc955083cd24de815fd45259`](https://github.com/Justus42/matmul-rank-n2m/commit/7f042ee96fe7b7abbc955083cd24de815fd45259), Merge #1315 („Ablage Paket A9-1, Paketauftrag ergänzt“). Die Auftragsdatei wurde nochmals exakt an diesem Commit gelesen (Blob `fa580f1989e4014bd3eec012ea7faf40c13cd6ee`). Die dort enthaltene Ergänzung ordnet die fünf Δ=1-Zweige ausdrücklich A8-2 zu. Alle Zugriffe nur lesend.

**übernommen (Quellen).** Basisverzeichnis `erkundung/n2n/`; Links fixieren den Lesestand. Gelesen wurden insbesondere:

- [Auftrag](https://github.com/Justus42/matmul-rank-n2m/blob/7f042ee96fe7b7abbc955083cd24de815fd45259/erkundung/n2n/auftrag-chatgpt-4m-pakete.md), einschließlich der neuesten Ergänzung.
- [Restliste](https://github.com/Justus42/matmul-rank-n2m/blob/7f042ee96fe7b7abbc955083cd24de815fd45259/erkundung/n2n/opus-restlisten-4m-klein.md), §§0, 1, 4.1, 5, und [Tabellen](https://github.com/Justus42/matmul-rank-n2m/blob/7f042ee96fe7b7abbc955083cd24de815fd45259/erkundung/n2n/opus-restlisten-4m-klein-programme/tabellen.md), m=8. Die Vollständigkeit des Filters wird übernommen.
- [Familie](https://github.com/Justus42/matmul-rank-n2m/blob/7f042ee96fe7b7abbc955083cd24de815fd45259/erkundung/n2n/chatgpt-familie-4m-einheitlich.md), §§1–3, SB, ROOT/RH und PZ+. Gegenlesungsstand gemäß Auftrag und Restliste.
- [4210 gesättigt](https://github.com/Justus42/matmul-rank-n2m/blob/7f042ee96fe7b7abbc955083cd24de815fd45259/erkundung/n2n/chatgpt-4210-gesaettigt.md), §§1–3, insbesondere KON, FR, SV, STR, Q20 und CDIM; [Opus-Gegenlesung](https://github.com/Justus42/matmul-rank-n2m/blob/7f042ee96fe7b7abbc955083cd24de815fd45259/erkundung/n2n/opus-gegenlesung-4210-gesaettigt.md), insbesondere §2.
- [4212 Rest](https://github.com/Justus42/matmul-rank-n2m/blob/7f042ee96fe7b7abbc955083cd24de815fd45259/erkundung/n2n/chatgpt-4212-rest.md), §§1–2; [Opus-Gegenlesung 4212](https://github.com/Justus42/matmul-rank-n2m/blob/7f042ee96fe7b7abbc955083cd24de815fd45259/erkundung/n2n/opus-gegenlesung-4212.md), §§0–1 (m-Freiheit der Wurzelwerkzeuge). Die Zustands- bzw. Eingangsabschnitte der Berichte 4211, 4213, 4214 und 4215 wurden ergänzend eingesehen; ihre speziellen Konduktormuster werden nicht benutzt.
- [A9-1](https://github.com/Justus42/matmul-rank-n2m/blob/7f042ee96fe7b7abbc955083cd24de815fd45259/erkundung/n2n/chatgpt-4m-paket-a9-1.md), §§1–5, insbesondere WS1–WS3 und m-freier Q20-Transfer. Dies ist ausdrücklich ein neuer Baustein des aktualisierten Auftrags, noch kein unabhängig bestätigter Satz.

**übernommen (Normalform, Familie §1, Restliste §1.1).** `n4_rank_ge_six` liefert bereits die Untergrenze $6m+2=50$ für $m=8$. Eine angenommene Zerlegung der Länge 50 ist also nulltermfrei. Erweitere die Konstanten zum algebraischen Abschluss $k$ und arbeite über $F=k(z)$. Schreibe $X=F^4,Y=F^8$, Originalpencils $a_t=A_t+z C_t$, $b_t=B_t+z J_t$, konstante Ausgabe $W:F^{50}\to X\otimes Y$, $O_t=W(e_t)$.

Die vier Brent-Gleichungen sind

$$W(ab)=0,\quad W(\dot a b)=I,\quad W(a\dot b)=-I,\quad W(\dot a\dot b)=0.\tag{B4}$$

Insbesondere $W(CB)=I$. Die Ableitungen betreffen die Pencils, nicht die Argumente. Alle Produkte auf der Koordinatenseite sind komponentenweise. SN: $a(x)b(y)\ne0$ für $x,y\ne0$, auch nach Körpererweiterung.

**übernommen.** Setze

$$M_z(x,y)=a(x)b(y),\quad \mathcal L=\ker M_z,\quad R=\mathcal L^\perp,\quad \bar P=(X\otimes Y)/\mathcal L,$$

mit Quotientenabbildung $p:X\otimes Y\to\bar P$. Die Bezeichnung $p(x,y)$ bedeutet $p(x\otimes y)$. Für eine generische konstante Normierungsrichtung $v$ setze $u=a(v)$ (koordinatenweise Einheit), $q_x=a(x)/u$, $A=q_X$, $B=b(Y)$, $P=AB$, $\widehat W=W\operatorname{diag}(u)$, $\mathcal K=\ker\widehat W$. Der Sternraum ist $L=\bar P/p(v,Y)$ und $F_x(y)=p(x,y)\bmod p(v,Y)$. Sein gemeinsamer Kern $D$ hat Dimension $s$; auf $U=Y/D$ induziert $F_x$ den Stern $f_x$. Mit einer generischen Ergänzung $x_1,x_2,x_3$ gilt

$$j=8-s-\rho,\quad \rho=\operatorname{rk}f_1,\quad \delta=\dim(f_2(\ker f_1)+f_3(\ker f_1)).$$

$h$ bezeichnet den Rang der üblichen dreikomponentigen Stern-Koszul-Abbildung. Bei m=8:

$$\dim P=\dim R=8+l,\quad \dim\mathcal L=24-l,\quad \dim\mathcal K=18,\quad \lambda=10-l,\quad \upsilon=l+6-h.$$

**übernommen (Familie SB, Lemma 2).** Mit $D^\vee=(A\mathcal K)^\perp$ und $H^\vee=\operatorname{row}(M\widehat W)$, wobei $M(x,y)=q_x b(y)$, gilt

$$D^\vee\subseteq AD^\vee\subseteq H^\vee,\qquad \Delta+\eta_1+\eta_2=\upsilon,$$

$$\Delta=\dim H^\vee-\dim D^\vee,\quad \gamma=\dim AD^\vee-\dim D^\vee,\quad 0\le\gamma\le\Delta.$$

$\eta_1,\eta_2$ sind die nichtnegativen Defekte gegenüber $3l-h$ und $4\lambda$. Bei Δ=0 gilt $D^\vee=H^\vee=AH^\vee$ und R ist konstant (KON/ZS). Dies gilt auch bei $\upsilon=1$, also ohne volle Multiplikationssättigung. Bei $\lambda=0$ ist stets $\eta_2=0$. Der Eingang $D_0=0$ aus QS ist nicht zusätzlich erforderlich für die hier geführten Ausschlüsse.

## 2. Vollständige Tabelle des Pakets

**übernommen:** die Fünftupel und Aufteilung aus Restliste §4.1. **hergeleitet:** j, λ, Zustandsdefekte, Dimensionen und Ausschlüsse. In allen Zeilen ist $(\Delta,\gamma)=(0,0)$. Bei $\upsilon=0$ sind beide η null. In den letzten fünf Zeilen bedeutet „10 oder 01“ die beiden vor weiteren Tests möglichen Paare $(\eta_1,\eta_2)=(1,0),(0,1)$, nicht die Behauptung, beide seien realisierbar. Der Hüllenzuwachs ε ist bei Konstanz für jede konstante Scheibe null.

| Nr. | $(\rho,l,h,\delta,s)$ | υ | j | λ | $(\eta_1,\eta_2)$ | dim P / dim ℒ | Werkzeug | Ergebnis bei Δ=0 |
|---:|---|---:|---:|---:|---|---|---|---|
| 1 | (6,7,13,0,2) | 0 | 0 | 3 | (0,0) | 15 / 17 | Q20 | ausgeschlossen |
| 2 | (6,8,14,0,2) | 0 | 0 | 2 | (0,0) | 16 / 16 | Q20 | ausgeschlossen |
| 3 | (6,9,15,0,2) | 0 | 0 | 1 | (0,0) | 17 / 15 | Q20 | ausgeschlossen |
| 4 | (6,9,15,1,0) | 0 | 2 | 1 | (0,0) | 17 / 15 | Wurzel-Starrheit | ausgeschlossen |
| 5 | (6,9,15,1,1) | 0 | 1 | 1 | (0,0) | 17 / 15 | Wurzel-Starrheit | ausgeschlossen |
| 6 | (6,10,16,0,2) | 0 | 0 | 0 | (0,0) | 18 / 14 | Q20 | ausgeschlossen |
| 7 | (6,10,16,1,0) | 0 | 2 | 0 | (0,0) | 18 / 14 | Wurzel-Starrheit | ausgeschlossen |
| 8 | (6,10,16,1,1) | 0 | 1 | 0 | (0,0) | 18 / 14 | Wurzel-Starrheit | ausgeschlossen |
| 9 | (7,9,15,0,1) | 0 | 0 | 1 | (0,0) | 17 / 15 | ROOT/Q10, Zeilenzählung | offen |
| 10 | (7,10,16,0,1) | 0 | 0 | 0 | (0,0) | 18 / 14 | ROOT/Q10, Zeilenzählung | offen |
| 11 | (6,8,13,0,2) | 1 | 0 | 2 | 10 oder 01 | 16 / 16 | Q20 | ausgeschlossen (nur Δ=0) |
| 12 | (6,9,14,0,2) | 1 | 0 | 1 | 10 oder 01 | 17 / 15 | Q20 | ausgeschlossen (nur Δ=0) |
| 13 | (6,10,15,0,2) | 1 | 0 | 0 | (1,0) | 18 / 14 | Q20 | ausgeschlossen (nur Δ=0) |
| 14 | (6,10,15,1,0) | 1 | 2 | 0 | (1,0) | 18 / 14 | Wurzel-Starrheit | ausgeschlossen (nur Δ=0) |
| 15 | (6,10,15,1,1) | 1 | 1 | 0 | (1,0) | 18 / 14 | Wurzel-Starrheit | ausgeschlossen (nur Δ=0) |

**hergeleitet.** Numerischer Abgleich: Unter den zehn Schlupf-null-Profilen fallen acht. Unter den fünf Schlupf-eins-Profilen fallen alle fünf konstanten Zustände. Insgesamt 13 von 15. Die 5 nichtkonstanten Δ=1-Zweige sind nach der am Lesestand ausdrücklich ergänzten Paketzuweisung nicht Bestandteil dieser Tabelle als zu entscheidende Zustände; sie sind A8-2 zugeteilt.

## 3. Gemeinsames Wurzelwerkzeug und sechs Ausschlüsse

### 3.1 ROOT und freie Rückkehr

**übernommen und in m=8 nachvollzogen (4210 gesättigt §§2.2–2.3; Opus-Gegenlesung §2; A9-1 §3).** Bei konstantem R liegen die drei Koeffizienten von $a_t(z)\otimes b_t(z)$ in R. Nenne t aktiv, falls

$$g_t=C_t\otimes B_t\bmod R\ne0.$$

Die $g_t$ spannen $\mathcal L^*$, denn für $\xi\in\mathcal L$ liefert B4

$$\xi=\sum_t g_t(\xi)O_t.$$

Aktivität impliziert, dass sowohl der linke als auch der rechte Pencil projektiv bewegt sind: bei einer statischen Seite kann der skalare Faktor gekürzt werden, sodass das gemischte Koeffizientenprodukt in R liegt.

Wähle v zusätzlich so generisch, dass $C_t(v)\ne0$ für alle aktiven t. Die Wurzelauswertung in den Originalpencils (nicht in der rational normierten Auswertung) liefert

$$z_t=-A_t(v)/C_t(v),\qquad p_t=a_t(z_t),\qquad d_t=b_t(z_t),$$

$$p_t(v)=0,\quad p_t\otimes d_t\in R,\quad g_t=C_t\otimes d_t\bmod R.$$

$p_t,d_t$ sind nichtnull, weil an aktiven Zeilen die beiden Koeffizienten jeder Seite unabhängig sind. Setze $J_*=\operatorname{span}\{d_t:t\text{ aktiv}\}$, $d=\dim J_*$ und $T=J_*^\perp\subseteq Y$. Insbesondere

$$(X\otimes Y)^*=R+X^*\otimes J_*,\qquad p|_{X\otimes T}\text{ injektiv}.\tag{ROOT}$$

Die Injektivität folgt durch Annullierung beider Summanden der ganzen Dualität. Für den vollen Sternkern $N_x=\ker F_x\subset Y$ gilt bei generischem x

$$N_x\subseteq T.\tag{NT}$$

Denn für $y\in N_x$ existiert $y'$ mit $p(x,y)=p(v,y')$. Anwendung von $p_t\otimes d_t\in R$ liefert $p_t(x)d_t(y)=0$. Alle $p_t(x)$ sind für generisches x nichtnull. Daher liegt insbesondere $D\subseteq T$. Somit ist die Rückkehr $E:X\otimes D\to Y$ mit $p(x,y)=p(v,E_y x)$ injektiv; sie ist konstant, da ihre definierenden Gleichungen über k liegen. Es gilt $E_y v=y$ und $4s\le8$.

**übernommen (SV, STR).** Es gilt für die Wurzelspanndimension

$$24-l<3d,\qquad d\le\rho-\delta.\tag{SVSTR8}$$

Zur ersten Schranke: $R\cap(X^*\otimes J_*)$ hat Dimension mindestens d (Kontraktion der Wurzelprodukte). Bei Gleichheit wäre es von d Wurzelprodukten mit unabhängigen rechten Faktoren aufgespannt. Koeffizientenvergleich nach dieser rechten Basis gruppiert die Faktoren nach gleichen linken Wurzelgeraden, die bei generischem v denselben linken Pencilebenen entsprechen. In jeder Gruppe der rechten Dimension $d_i$ spannen die gemischten Klassen höchstens $d_i$ Dimensionen modulo R, weil die Wurzelgerade mal dem ganzen Gruppenraum bereits in R liegt. Insgesamt wäre $\dim\mathcal L\le d$ statt $3d$, Widerspruch für $\dim\mathcal L>0$. Hier ist $\dim\mathcal L\ge14$. Zur zweiten Schranke: auf $U=Y/D$ in der Rangblockform von $f_1$ annulliert $J_*$ den Kern $N=\ker f_1$ und nach Variation $f_1+T'f_i$ auch die ersten graphischen Koeffizienten $B_i'(N)$ (i=2,3). Die zusätzliche Bildsumme hat Dimension δ. Damit $d\le\dim U-j-\delta=\rho-\delta$. Das Argument mit formalem Parameter ist charakteristikfrei.

### 3.2 Wurzel-Starrheit (direkter Beweis der hier benötigten Fassung)

**hergeleitet (Nachweis des aus A9-1 §3 übernommenen Ansatzes).** Fixiere dieselbe Normierungsrichtung v. Der Raum

$$K_T=\{\xi\in X\otimes T:p(\xi)\in p(v,Y)\}$$

hat Dimension höchstens 8, da p auf $X\otimes T$ injektiv ist und $p(v,Y)$ nach SN Dimension 8 hat. Wähle eine Basis $v,x_1,x_2,x_3$ mit generischen Ergänzungsvektoren. Setze $c=8-\rho=\dim N_{x_i}$. Aus NT folgt die direkte Summe

$$v\otimes T\;\oplus\; x_1\otimes N_{x_1}\;\oplus\; x_2\otimes N_{x_2}\;\oplus\; x_3\otimes N_{x_3}\ \subseteq K_T.$$

Also

$$8-d+3(8-\rho)\le8,\qquad d\ge3(8-\rho).\tag{WS8}$$

Bei Gleichheit ist die direkte Summe ganz $K_T$. Für generisches $x=\alpha_0v+\sum_{i=1}^3\alpha_i x_i$ mit allen drei $\alpha_i\ne0$ folgt aus $x\otimes N_x\subset K_T$ durch Komponentenvergleich $N_x\subseteq N_{x_i}$ für jedes i. Wegen gleicher Dimension müssen alle generischen Sternkerne übereinstimmen. Da die Sternabbildung linear in x ist, annulliert jede Richtung den so gewonnenen gemeinsamen Kern. Also gilt bei Gleichheit $s=c$. Für $j>0$ muss die Schranke daher um mindestens eins strikt sein. Dies reproduziert WS3 aus A9-1:

$$4\rho\ge24+\delta+\mathbf1_{j>0}.\tag{WS3-8}$$

Der folgende Ausschluss benötigt nicht einmal den Gleichheitszusatz.

### 3.3 Einsetzen: Nr. 4, 5, 7, 8, 14, 15

**hergeleitet.** In allen sechs Profilen ist $\rho=6,\delta=1$. Also ist der volle generische Sternkern zweidimensional ($c=2$), gleichgültig ob $s=0$ oder 1. SV liefert $d\le5$, WS8 aber $d\ge6$. Alternativ ist $\dim T\ge3$ und die obige direkte Summe mindestens $3+6=9$-dimensional, obwohl $K_T$ höchstens Dimension 8 hat. Widerspruch. Das Argument unterscheidet den vollen Sternkern von demjenigen auf $Y/D$ und benötigt weder $h$ noch $\eta_1=\eta_2=0$.

Damit fallen die sechs Zustände, einschließlich der beiden Schlupf-eins-Fälle. Für Nr. 4 und 5 hätte bereits die strikte Wurzelschranke genügt ($24-9=15\not<3(6-1)=15$); die Wurzel-Starrheit liefert einen einheitlichen Ausschluss auch bei l=10. Kein weiterer Ansatz für diese sechs.

## 4. Quadratische Injektivität: sieben Ausschlüsse (und Eingang für die beiden offenen Fälle)

**übernommen (Q20, 4210 gesättigt §3.1; A9-1 §4.1).** Die entscheidende Aussage ist in der konstanten Lage m-frei: bei s=2 und freier Rückkehr ist

$$Q_D:\operatorname{Sym}^2 X\otimes D\longrightarrow\bar P,\qquad xx'\otimes y\longmapsto p(x,E_y x')\tag{QD}$$

injektiv. Dimension $10\cdot2=20$. Weil m=8 den Gleichheitsfall $4s=m$ enthält, werden hier die entscheidenden Schritte einschließlich Charakteristik 2 ausgeschrieben. Der Beweis liefert zugleich Q10 für s=1.

**hergeleitet (Transfer auf konstantes R, ohne Sättigung).** Die Rückkehridentität lautet koordinatenweise $b(E_y x)=\mu_y a(x)$ mit $\mu_y=b(y)/a(v)$. Dies macht QD symmetrisch. Ihr Kern ist konstant, da p und E über k definiert sind. Betrachte also eine Relation $\sum_{i\le j}e_i e_j\otimes y_{ij}$ mit konstanten Koeffizienten in einer konstanten Basis von X. Auf jeder links bewegten Zeile ist $\mu_{y,t}$ konstant: es gibt konstante Argumente mit Auswertungen 1 und z, sodass $\mu_{y,t}$ und $z\mu_{y,t}$ beide Polynome vom Grad höchstens eins sind. Auf einer links statischen Zeile gilt $a_t(z)=u_t(z)p_t$ mit konstantem $p_t$; dort kann man die Relation nach Division durch $u_t^2$ differenzieren. Auf beiden Zeilentypen folgt die Nullrelation mit $\dot\mu_y$ statt $\mu_y$.

Aus der differenzierten Rückkehridentität und B4 folgt

$$W(\dot\mu_y a(x)a(x'))=-x\otimes E_y x'-x'\otimes E_y x.$$

Tatsächlich ist $\dot b(E_y x)=\dot\mu_y a(x)+\mu_y\dot a(x)$; nach Multiplikation mit $a(x')$ gibt B4 links $-x'\otimes E_y x$ und für den letzten Term $x\otimes E_y x'$. Da E konstant ist, gibt es keinen Ableitungsterm von E. Anwendung von W auf die differenzierte Relation und Zurückziehen über die injektive Abbildung $\mathrm{id}_X\otimes E$ liefert

$$y_{ij}=0\ (i<j),\qquad 2y_{ii}=0.$$

Bei Charakteristik ungleich 2 ist QD damit injektiv.

**hergeleitet (Charakteristik 2).** Die Abbildung

$$\Lambda^2 X\otimes D\longrightarrow\mathcal L,\quad (x\wedge x')\otimes y\mapsto x\otimes E_y x'-x'\otimes E_y x$$

ist injektiv (FR und die unabhängigen alternierenden Basistensoren, auch in Charakteristik 2). Auf diesem Teilraum haben die gemischten Funktionale $g_t$ an bewegten Zeilen die Form $w_t\otimes\gamma_t$, wobei $w_t=C_t\wedge A_t$ und $\gamma_t(y)=\mu_{y,t}\in k$. Statische Zeilen tragen null bei. Weil die $g_t$ ganz $\mathcal L^*$ spannen, spannen diese Einschränkungen den gesamten Dualraum von $\Lambda^2 X\otimes D$ (Dimension $6s$). Nenne dies WEDGE.

Bei s=2 schreibe eine verbleibende Quadratrelation über dem algebraisch abgeschlossenen k als $w_1^2\otimes d_1+w_2^2\otimes d_2$, mit einer Basis $d_1,d_2$ von D. Auf einer bewegten Zeile gilt

$$\gamma_t(d_1)a_t(w_1)^2+\gamma_t(d_2)a_t(w_2)^2=0.$$

Sind $w_1,w_2$ unabhängig, sind bei $\gamma_t\ne0$ die beiden linearen Polynome proportional oder eines null. Also verschwindet $w_t(w_1,w_2)$, und WEDGE widerspricht der Annullierung des Nichtnulltensors $(w_1\wedge w_2)\otimes d_1$. Sind die beiden Vektoren abhängig und nicht beide null, schreibe $w_i=c_i w$ und $d'=c_1^2d_1+c_2^2d_2\ne0$. Überall, wo $\gamma_t(d')\ne0$, ist $a_t(w)=0$ und damit $w_t(w,x)=0$ für jedes x. WEDGE widerspricht der Annullierung von $(w\wedge x)\otimes d'$ bei unabhängigen w,x. Die Relation ist also null. Bei s=1 ist der zweite dieser Schlüsse unmittelbar anwendbar (eine reine Quadratrelation ist $w^2\otimes d'$). Damit sind Q20 und Q10 für alle Charakteristiken in der vorliegenden konstanten Lage bewiesen.

### Einsetzen bei s=2

**hergeleitet.** In Nr. 1, 2, 3, 6, 11, 12, 13 ist s=2, also ist E injektiv von Dimension 8 nach Y der Dimension 8, mithin ein Isomorphismus. Das Bild von Q20 hat daher sogar ganz $\bar P$ als Bild: jedes $p(x,y)$ ist Linearkombination von $p(x,E_d x')$. Schon die Injektivität allein genügt:

$$20\le\dim\bar P=8+l\le18.$$

Die sieben Werte von $\dim\bar P$ sind der Reihenfolge nach 15, 16, 17, 18, 16, 17, 18. Alle widersprechen der Dimension 20. Der Randfall $4s=m=8$ ist also gerade günstig und kein Hindernis. Kein zweiter Ansatz. Die drei Schlupf-eins-Zustände werden hier ausschließlich bei Δ=0 erledigt; Q20 wurde ohne Annahme der Multiplikationssättigung hergeleitet.

## 5. Die beiden verbleibenden Profile: Ansatz 1, Präzisierung der Wurzel- und Quadrikstruktur

**offen.** Nr. 9 und 10 haben $\rho=7,\delta=0,s=1,j=0$. Für beide ist der volle generische Sternkern bereits genau D, von Dimension eins. Die Wurzel-Starrheit lässt beide zu. Q20 ist nicht anwendbar: nur ein freier Rückkehrkern ist vorhanden. Q10 aus §4 gilt jedoch.

**hergeleitet.** Schreibe $D=kd_0$ (hier ist $d_0$ ein gewählter Vektor, NICHT der innere Rückkehrkern $D_0$). Es gilt

$$Y_*=E(X\otimes D),\quad \dim Y_*=4,\qquad P_*=p(X\otimes Y_*)\cong\operatorname{Sym}^2X\otimes D,\quad \dim P_*=10.$$

Der äußere rechte Quotient hat Dimension 4; der äußere Produktquotient hat Dimension 7 (Nr. 9) bzw. 8 (Nr. 10). Die Zahlen aus SVSTR8 ergeben

| Nr. | dim ℒ | d = dim J_* | dim T | dim P/P_* | zulässige d nach WS8 |
|---:|---:|---|---|---:|---|
| 9 | 15 | 6 oder 7 | 2 oder 1 | 7 | 6 oder 7 |
| 10 | 14 | 5, 6 oder 7 | 3, 2 oder 1 | 8 | 5, 6 oder 7 |

**hergeleitet (zusätzliche notwendige Lage, keine numerische Ausschlussbehauptung).** Für generisches v gilt $T\cap Y_*=D$. Denn an aktiven Zeilen mit $\gamma_t(d_0)\ne0$ ist

$$d_t(E_{d_0}x)=\gamma_t(d_0)p_t(x),$$

wie durch Spezialisierung der Rückkehridentität auf die Wurzel $z_t$ folgt. An aktiven Zeilen mit $\gamma_t(d_0)=0$ verschwindet die Einschränkung. Alle diese $p_t$ annullieren v. Angenommen, ihre Spannweite für $\gamma_t(d_0)\ne0$ wäre echt kleiner als $v^\perp$. Dann gäbe es ein $x\notin kv$, das alle diese Wurzelformen annulliert. Aus

$$p_t(x)=A_t(x)-\frac{A_t(v)}{C_t(v)}C_t(x)=0$$

folgte $w_t(v,x)=0$ für alle Zeilen mit $\gamma_t(d_0)\ne0$. Die übrigen WEDGE-Funktionale verschwinden auf $(v\wedge x)\otimes d_0$ wegen ihres rechten Faktors. Dies widerspricht WEDGE. Damit spannen die Einschränkungen der rechten Wurzelformen auf $Y_*$ genau den Annullator von D. Daraus folgt $T\cap Y_*=D$, wie behauptet. Insbesondere ist der Rang der Restriktion $J_*\to Y_*^*$ genau drei. Der rechte Wurzelspan enthält folglich $d-3$ Dimensionen von Formen, die ganz $Y_*$ annullieren, mit $d-3\in\{3,4\}$ (Nr. 9) bzw. $\{2,3,4\}$ (Nr. 10).

**hergeleitet (Kontrolle des verbleibenden Kommutationsbudgets).** Der intrinsische Kommutationsraum

$$\mathscr C=\langle x\otimes p(x',y)-x'\otimes p(x,y)\rangle\subseteq X\otimes\bar P$$

hat Dimension $3m+h=24+h$ (CDIM, 4210 gesättigt §1, A9-1 §4.2). Zur Kontrolle: Die drei Paare $(v,x_i)$ liefern 24 unabhängige Dimensionen; modulo diesen Relationen ist der projizierte Rest die Stern-Koszul-Abbildung. Ihr Projektionskern auf dem Kommutationsquotienten ist null, da die normierte Multiplikation jede Kommutationsrelation annulliert, aber auf $v\otimes\bar P$ injektiv ist. Auf $Y_*$ ist die Kommutationsmenge $\mathscr C_*$ genau der Kern von $X\otimes\operatorname{Sym}^2X\otimes D\to\operatorname{Sym}^3X\otimes D$: Differenzen von Schreibweisen eines kubischen Monoms spannen den Kern. Ihre Dimension ist $40-20=20$. Also bleiben außerhalb von $\mathscr C_*$ exakt

$$\dim(\mathscr C/\mathscr C_*)=4+h=19\ \text{(Nr. 9)},\qquad20\ \text{(Nr. 10)}.$$

**offen (erste Abbruchstelle).** Anders als in A9-1 §4.2 ist $P_*$ nicht der ganze Produktraum; der Polynomoperator auf dem äußeren rechten Argument nimmt nicht ausschließlich quadratische Werte an. Daher ist das dortige B5-Argument nicht einfach auf den vierdimensionalen äußeren rechten Quotienten zu übertragen. Weder die Wurzelbedingungen noch Q10 oder dieses Kommutationsbudget widersprechen den beiden Profilen. Es wäre unzulässig, Q20 auf s=1 anzuwenden oder die äußeren Produktklassen ohne Beweis als Quadriken zu behandeln. Dieser erste Angriff endet mit der obigen notwendigen Struktur.

## 6. Die beiden verbleibenden Profile: Ansatz 2, statische Punktklassen und scharfe Zeilenzählung

### 6.1 Ausgabefaktoren der bewegten Zeilen

**übernommen (KON, 4210 gesättigt §2.1; Familie §3.1), hier bei Δ=0 nachvollzogen.** Zerlege die 50 Originalzeilen nach ihren normierten linken projektiven Punkten $q_t$, d.h. den Funktionalen $x\mapsto a_t(x)/a_t(v)$. Der stabile Raum $H^\vee=AH^\vee$ zerfällt nach diesen Klassen: ein generisches Element von A trennt alle verschiedenen Klassen, und Polynominterpolation liefert deren Koordinatenprojektionen. Jede Klasse ist entweder links projektiv statisch oder projektiv bewegt. Für $h^\vee\in H^\vee$ gibt es genau ein $\phi\in R$ mit $h^\vee=\phi\widehat W$. Es gilt

$$\phi(x,y)=\langle h^\vee,c_x b(y)\rangle,\qquad c_x=\dot a(x)/u.$$

Auf einer projektiv bewegten Klasse sind die ursprünglichen proportionalen linearen Pencils konstante Vielfache voneinander (wie im Beweis von QD anhand der Auswertungen 1,z). Daher ist $c_x$ dort klassenkonstant. Ist $h^\vee$ auf einer solchen Klasse getragen, ist die rechte Seite null wegen $h^\vee\perp B$. Somit trägt $H^\vee$ nur statische Klassen. Für jede bewegte Zeile t ist dann $\phi(O_t)=0$ für alle $\phi\in R$, also $O_t\in\mathcal L$.

**hergeleitet.** Sei I die Menge der links statischen Originalzeilen und M die Menge der links bewegten Zeilen. Setze $n_S=|I|, n_M=|M|$. Da die statischen Zeilen auf $\mathcal L$ gemischte Klasse null haben und B4 die Identität auf $\mathcal L$ liefert, gilt

$$n_M\ge n_{\rm aktiv}\ge\dim\mathcal L=24-l.\tag{MC}$$

Insbesondere spannen die Ausgabefaktoren der aktiven bewegten Zeilen die ganze Syzygie. Es wird nicht angenommen, dass jede bewegte Zeile aktiv sein muss (das folgt erst bei Gleichheit).

### 6.2 Statisches Zeilenbudget

**hergeleitet (neuer Zählschritt).** Betrachte die konstante Ausgabe modulo $\mathcal L$,

$$\bar W=p\circ W:F^{50}\longrightarrow\bar P.$$

Alle bewegten Spalten von $\bar W$ sind null nach §6.1. Sei $M_I(z):X\otimes Y\to F^I$ die ursprüngliche Produktauswertung auf den statischen Zeilen (nicht normiert). Dann

$$\bar W_I M_I(z)=0,\qquad \bar W_I (\dot a b)_I=p.$$

Die zweite Gleichung folgt aus B4, nicht aus einer angenommenen Sättigung einer einzelnen Klasse. Auf jeder statischen Zeile ist $a_t(z)=u_t(z)p_t$ mit festem nichtnull $p_t\in X_k^*$; daher ist $(\dot a b)_I$ gleich $M_I(z)$ nach Multiplikation mit der Diagonalmatrix der rationalen Skalare $\dot u_t/u_t$. Dies ist eine Identität der Matrizen über F; einige Diagonaleinträge dürfen null sein. Folglich

$$\operatorname{rk}M_I(z)\ge\operatorname{rk}p=8+l.$$

Die umgekehrte Ungleichung gilt, weil $M_I$ eine Zeilenrestriktion von $M_z$ ist. Zudem hat $\bar W_I$ Rang $8+l$ nach der zweiten Gleichung. Die erste Gleichung liefert zwei disjunkte Dimensionsbudgets im Sinne von Rang-Nullität:

$$\boxed{n_S\ge2(8+l).}\tag{SC}$$

Zusammen mit MC und $n_S+n_M=50$ ergibt sich das gesamte Überschussbudget

$$\boxed{(n_S-2(8+l))+(n_M-(24-l))=10-l=\lambda.}\tag{ROW}$$

Beide Summanden sind nichtnegative ganze Zahlen. Dies ist eine konkrete Zeileninterpretation von λ für Δ=0, nicht nur die alte Schranke $l\le10$.

### 6.3 Verfeinerung je statischer Punktklasse

**hergeleitet.** Bezeichne die verschiedenen statischen linken Klassen mit α, die zugehörigen konstanten linken Richtungsformen mit $p_\alpha\in X_k^*$ und ihre Zeilenzahlen mit $n_\alpha$. Über die Identifikation $H^\vee\cong R$ gibt die Klassenzersetzung aus §6.1 eine direkte Summe

$$R=\bigoplus_\alpha R_\alpha,\qquad R_\alpha\subseteq p_\alpha\otimes Y^*.$$

Die Inklusion folgt aus der Formel für φ in §6.1: auf einer statischen Klasse ist $c_x$ ein Vielfaches von $p_\alpha(x)$, auch wenn der skalare Faktor zeilenweise variiert. Setze $d_\alpha=\dim R_\alpha$ und $\bar P_\alpha=R_\alpha^*$ in der dualen direkten Summe von $\bar P$. Ein statischer Ausgabefaktor $p(O_t)$ der Klasse α liegt in $\bar P_\alpha$: alle anderen Klassenfunktionale annullieren ihn (der Faktor u in $\widehat W$ ist eine Einheit). Daher zerfallen die beiden Ausgabegleichungen in §6.2 nach Klassen:

$$\bar W_\alpha M_\alpha(z)=0,\qquad \bar W_\alpha(\dot a b)_\alpha=\pi_\alpha p,$$

wobei $\pi_\alpha:\bar P\to\bar P_\alpha$ die Projektion ist. Dieselbe Diagonalargumentation und Rang-Nullität ergeben

$$n_\alpha\ge2d_\alpha.\tag{SC-CLASS}$$

Auch $d_\alpha=0$ ist erlaubt; dann ist dies nur eine triviale Schranke. Wenn $n_\alpha=2d_\alpha$, ist die Zeilenrangschranke scharf: $\operatorname{rk}M_\alpha=d_\alpha$ und der Zeilenraum von $M_\alpha$ ist genau $R_\alpha$. Denn er enthält wegen der zweiten Gleichung den Zeilenraum der Projektion $\pi_\alpha p$, und die Dimensionen stimmen überein. Zudem gilt $\operatorname{im}M_\alpha(z)=\ker(\bar W_\alpha)$ über F; die rechte Seite ist konstant, also ist der Bildraum über k definiert. Bei Gleichheit im gesamten statischen Budget sind alle Klassen scharf. Bei einer einzigen zusätzlichen statischen Zeile ist höchstens eine Klasse um eins unscharf. Es wird nicht angenommen, dass statische linke Zeilen auch rechts projektiv statisch sind.

**hergeleitet (Verbindung mit Q10).** Für die beiden offenen Profile ist $Y_*\cong X$ über $E_{d_0}$. Die Restriktion von R auf $X\otimes Y_*$ ist wegen Q10 der volle zehn-dimensionale Raum symmetrischer Bilinearformen. In einer statischen Klasse $R_\alpha\subseteq p_\alpha\otimes Y^*$ hat diese Restriktion Dimension höchstens eins: eine symmetrische Form $p_\alpha\otimes L$ ist entweder null oder $L$ proportional zu $p_\alpha$. Das folgt durch Auswertung an einem Vektor mit $p_\alpha\ne0$ und gilt auch in Charakteristik 2 (symmetrische Bilinearform, keine Identifikation mittels Division durch 2). Also sind mindestens zehn verschiedene statische linke Punktklassen mit nichtnull Restriktion auf $X\otimes Y_*$ erforderlich. Jede hat $d_\alpha\ge1$ und mindestens zwei Originalzeilen. WEDGE erzwingt zusätzlich mindestens sechs aktive bewegte Zeilen mit $\gamma_t(d_0)\ne0$, da diese die sechs-dimensionale alternierende Dualität auf $X\otimes Y_*$ spannen. Diese beiden Aussagen beziehen sich auf disjunkte Zeilentypen.

### 6.4 Zahlen und Abbruch

**hergeleitet.** Für Nr. 9, $l=9$, ist $\dim R=17$, $\dim\mathcal L=15$, $\lambda=1$. ROW liefert genau die beiden notwendigen Zahlenlagen:

| statisch | bewegt | statischer Überschuss | bewegter Überschuss | aktive bewegte Zeilen |
|---:|---:|---:|---:|---|
| 34 | 16 | 0 | 1 | 15 oder 16 |
| 35 | 15 | 1 | 0 | 15 |

Im ersten Fall sind sämtliche statische Klassen scharf. Im zweiten Fall ist höchstens eine statische Klasse unscharf, alle bewegten Zeilen sind aktiv und ihre Ausgabefaktoren bilden eine Basis von $\mathcal L$. Bei 16 aktiven bewegten Zeilen im ersten Fall hat die Spanning-Abbildung genau eine lineare Abhängigkeit ihrer 16 gemischten Klassen (und die 16 Ausgabefaktoren spannen den 15-dimensionalen Raum). Bei 15 aktiven Zeilen bilden die aktiven gemischten Klassen und die aktiven Ausgabefaktoren Basen. Der eventuell inaktive bewegte Ausgabefaktor muss nicht null sein.

**hergeleitet.** Für Nr. 10, $l=10$, ist $\dim R=18$, $\dim\mathcal L=14$, $\lambda=0$. ROW erzwingt exakt

$$n_S=36,\qquad n_M=n_{\rm aktiv}=14.$$

Alle statischen Klassen sind scharf, die 14 aktiven gemischten Klassen und die 14 bewegten Ausgabefaktoren bilden zueinander duale Basen von $\mathcal L^*$ bzw. $\mathcal L$ (aus der Identitätsdarstellung in §3.1). Die unnormierte Produktauswertung hat $\operatorname{im}M_z=\ker W$ von Dimension 18, da sie in $\ker W$ liegt und denselben Rang hat; dies ist eine Konstanz des ganzen Produktbilds über k, zusätzlich zur hier schon vorausgesetzten Konstanz von R. Die statischen Klassen erfüllen $\sum_\alpha d_\alpha=18$, mindestens zehn Klassen wirken nichtnull auf Q10.

**offen (zweite Abbruchstelle).** Diese ganzzahligen Budgets sind nicht widersprüchlich. Insbesondere gibt es keinen aus ROW und SC-CLASS allein folgenden Grund, warum die 14 bewegten Zeilen von Nr. 10 nicht zugleich die alternierende Dualität auf der vierdimensionalen Rückkehrhülle tragen und die restlichen acht Syzygiedimensionen bedienen könnten. Für Nr. 9 bleibt zusätzlich eine einzige Überschusszeile. Die nächste nötige Aussage wäre eine Kopplung der einzelnen statischen Klassen mit den tatsächlichen bewegten Pencils, die das Budget um mindestens zwei (Nr. 9) bzw. eins (Nr. 10) überzieht, oder ein Ausschluss der oben angegebenen konkreten Wurzel-/Kommutationsstruktur. Ein solcher Schluss wird nicht behauptet. Nach zwei Ansätzen wird abgebrochen.

## 7. Prüfpflichten und Übergabe

**hergeleitet (Abdeckung).** Von den zehn Schlupf-null-Profilen bleiben genau Nr. 9 und 10. Bei sämtlichen fünf Schlupf-eins-Profilen des Pakets ist Δ=0 ausgeschlossen. Gemäß der am Lesestand ergänzten Auftragsdatei gehen ihre Δ=1-Zweige an A8-2:

- (6,8,13,0,2), (6,9,14,0,2), (6,10,15,0,2), (6,10,15,1,0), (6,10,15,1,1).

Dort gilt bei Δ=1 automatisch $\eta_1=\eta_2=0$ und vor weiteren Tests $\gamma\in\{0,1\}$. Die hier verwendeten Ausschlüsse greifen auch dann, wenn R trotz Δ=1 konstant sein sollte; jede etwaige verbleibende Realisierung dieser fünf Zustände müsste also nichtkonstantes R besitzen. Dies ist keine Bearbeitung der bewegten Zweige.

**offen (zu prüfen).**

1. Die sechs δ=1-Ausschlüsse benötigen nur NT, die Injektivität auf $X\otimes T$ und SV; die m-Fassung von WS1 ist in §3 vollständig nachgewiesen. Besonders auf den vollen Sternkern der Dimension 2 achten, nicht auf j.
2. Q20 ist bei m=8 und s=2 ein reiner Dimensionswiderspruch. In Charakteristik 2 wird WEDGE statt einer Division durch zwei benutzt. Die Injektivität der gemeinsamen quadratischen Auswertung muss auch im Budgetdefekt Δ=0, υ=1 bestehen; §4 verwendet ab Konstanz keine Sättigung.
3. Neue Zeilenzählung: $\bar W_I M_I=0$, $\bar W_I(\dot a b)_I=p$ und die diagonale Faktorisierung auf statischen linken Pencils. Keine Invertierbarkeit der Ableitungsdiagonale vorausgesetzt. Für SC-CLASS ist die Stützeigenschaft von $H^\vee$ und die duale direkte Summe entscheidend; sie folgt aus Δ=0 und nicht aus bloßer Konstanz von R.
4. Für Nr. 9 und 10 sind sämtliche neuen Zahlen notwendige Bedingungen, kein Modell und kein Existenzzeugnis. Der Ausdruck „aktiv“ bezieht sich auf gemischte Klasse modulo R, nicht bloß auf bewegte linke Zeile. Das verbleibende Kommutationsbudget in §5 wird nicht als Ausschluss missbraucht.

**offen (Arbeitsgrenzen).** Kein erneuter Lauf des gesamten Profilfilters, keine vollständige Neuprüfung der zugrunde liegenden Lean-Untergrenze und keine unabhängige Gegenlesung in diesem Lauf. Die Argumente sind Prosa mit expliziter Dimensionsrechnung; keine endliche Feldsuche. Für jede Zeile höchstens zwei Ausschlussansätze: Q20 allein bzw. Wurzel-Starrheit allein bei den 13 erfolgreichen Zeilen; bei Nr. 9 und 10 die konstante Wurzel-/Quadrikstruktur und die Zeilenzählung. Der aktualisierte Paketauftrag gestattet diese Teilantwort ausdrücklich, wenn nach zwei Angriffen kein Ausschluss gelingt.

Keine Repo-Änderung, keine Kontaktaufnahme, keine Einreichung, kein Statuswechsel.
