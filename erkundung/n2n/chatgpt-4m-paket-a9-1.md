Außerhalb der Stufen, ungeprüft, kein Status.

# Paket A9-1: ⟨4,2,9⟩ bei Länge 56 — Ausschluss der konstanten Zustände

## 0. Ergebnis und Abgrenzung

**hergeleitet (relativ zu den unten genannten Eingängen).** Alle sechs in A9-1 zugewiesenen Zustände mit $\Delta=0$ sind über jedem Körper ausgeschlossen. Insbesondere fallen sämtliche fünf Profile mit Yang-Schlupf $\upsilon=0$. Beim sechsten Profil fällt der konstante Zweig, auch wenn die Konstanz von $R_z$ anders als über $\Delta=0$ zustande kommt.

Zwei Werkzeuge genügen:

1. Bei $s=2$ wird (Q20) aus dem gegengelesenen 4210-Bericht übertragen. Im Randfall $m+l=20$ benutze ich nicht die alte dreidimensionale (PL)-Rechnung, sondern den **intrinsischen vierdimensionalen Kommutationsraum**. Eine äußere Dimension von $Y/Y_*$ erzwingt dort mindestens fünf zusätzliche Dimensionen. Das verlangt $h\ge18$ und widerspricht beiden verbleibenden konstanten Profilen mit $s=2$.
2. Bei $\delta=1$ ergibt der Wurzelspan genau sechs Dimensionen. Seine dreidimensionale Annullatormenge trägt eine injektive Produktauswertung. Die Rückkehr der drei generischen zweidimensionalen Sternkerne füllt das gesamte Neunerdimensionsbudget. Das lässt keine Sternkernvariation zu und erzwingt $s=2$, im Widerspruch zu $s=0,1$.

**offen.** Dies ist eine neue Prosa-Herleitung, noch nicht unabhängig gegengelesen und nicht in Lean formalisiert. Keine Behauptung $R_K(\langle4,2,9\rangle)\ge57$. Insbesondere ist der Zustand $\Delta=1$ des sechsten Profils nicht Teil der in §4.2 der Opus-Restliste ausdrücklich als konstant bezeichneten Aufgabe. Er steht dort auch nicht in A9-2; siehe §6 zur Abdeckung der Zustände.

## 1. Lesestand, Quellen und Normalform

**übernommen (GitHub, Branch-Abfrage).** Lesestand: [`d512397a3e83376e9b2fb597ffdb96ec5ddb8bd6`](https://github.com/Justus42/matmul-rank-n2m/commit/d512397a3e83376e9b2fb597ffdb96ec5ddb8bd6), Merge #1313 vom 15.12.2026, 21:19:22 UTC. Der Auftrag wurde an diesem Commit nochmals gelesen; Blob `4469506561020687c532736f57114bacbfbfb6de`. Ausschließlich lesende Zugriffe.

**übernommen (Quellen).** Basisverzeichnis aller folgenden Dateien ist `erkundung/n2n/`; Links fixieren den Commit. Gelesen wurden die für den konstanten Zweig einschlägigen Abschnitte:

- [Auftrag](https://github.com/Justus42/matmul-rank-n2m/blob/d512397a3e83376e9b2fb597ffdb96ec5ddb8bd6/erkundung/n2n/auftrag-chatgpt-4m-pakete.md), vollständig.
- [Restliste](https://github.com/Justus42/matmul-rank-n2m/blob/d512397a3e83376e9b2fb597ffdb96ec5ddb8bd6/erkundung/n2n/opus-restlisten-4m-klein.md), §§0, 1, 4.2, 5, und [Tabellen](https://github.com/Justus42/matmul-rank-n2m/blob/d512397a3e83376e9b2fb597ffdb96ec5ddb8bd6/erkundung/n2n/opus-restlisten-4m-klein-programme/tabellen.md), m=9. Die Vollständigkeit des Filters wird übernommen, nicht neu bewiesen.
- [Familie](https://github.com/Justus42/matmul-rank-n2m/blob/d512397a3e83376e9b2fb597ffdb96ec5ddb8bd6/erkundung/n2n/chatgpt-familie-4m-einheitlich.md), §§1–3, insbesondere SB, RH und Lemma 2; [Opus-Gegenlesung](https://github.com/Justus42/matmul-rank-n2m/blob/d512397a3e83376e9b2fb597ffdb96ec5ddb8bd6/erkundung/n2n/opus-gegenlesung-familie-4m.md), Urteil trägt.
- [4210 gesättigt](https://github.com/Justus42/matmul-rank-n2m/blob/d512397a3e83376e9b2fb597ffdb96ec5ddb8bd6/erkundung/n2n/chatgpt-4210-gesaettigt.md), §§1–3.3, insbesondere Invarianz von $h$, ROOT, SV, STR, Q20; [Opus-Gegenlesung](https://github.com/Justus42/matmul-rank-n2m/blob/d512397a3e83376e9b2fb597ffdb96ec5ddb8bd6/erkundung/n2n/opus-gegenlesung-4210-gesaettigt.md), §§0–7, Urteil trägt.
- [4210 Schlupf eins](https://github.com/Justus42/matmul-rank-n2m/blob/d512397a3e83376e9b2fb597ffdb96ec5ddb8bd6/erkundung/n2n/chatgpt-4210-schlupf-eins.md), §2.1 (FR-V, ROOT-V unabhängig von voller Sättigung); [4212 Rest](https://github.com/Justus42/matmul-rank-n2m/blob/d512397a3e83376e9b2fb597ffdb96ec5ddb8bd6/erkundung/n2n/chatgpt-4212-rest.md), §§1–2 (SV, FR, STR für konstantes $R_z$).
- [n4-Beweisfassung](https://github.com/Justus42/matmul-rank-n2m/blob/d512397a3e83376e9b2fb597ffdb96ec5ddb8bd6/erkundung/n2n/chatgpt-n4-beweisfassung.md), §2 und die polare Identität (R) aus §3.1 in der gegengelesenen Q20-Fassung; [Kettenprüfung 4210](https://github.com/Justus42/matmul-rank-n2m/blob/d512397a3e83376e9b2fb597ffdb96ec5ddb8bd6/erkundung/n2n/opus-kette-4210-63.md), G2–G4, G15, G17.

Die weiteren 4211–4215-Konduktormuster werden nicht benutzt; deren vollständige Gegenlesungen werden hier nicht erneut durchgeführt. Keine Rechnersuche nach Verfahren.

**übernommen (Auftrag, Restliste §1.1).** `n4_rank_ge_six` liefert für $m=9$ die Untergrenze $56$. Eine angenommene Zerlegung der Länge 56 ist also nulltermfrei. Arbeite nach Erweiterung der Konstanten zum algebraischen Abschluss $k$ über $F=k(z)$. Es gelten $X=F^4,Y=F^9$, die ursprünglichen Zeilen $a_t=A_t+z C_t$, $b_t=B_t+z J_t$, und die konstante Ausgabe $W:F^{56}\to X\otimes Y$ mit

$$W(ab)=0,\quad W(\dot a b)=I,\quad W(a\dot b)=-I,\quad W(\dot a\dot b)=0.\tag{B4}$$

Insbesondere $W(CB)=I$. (SN) besagt $a(x)b(y)\ne0$ für Nichtnullvektoren $x,y$ auch nach Körpererweiterung. Produkte in den Koordinaten sind Hadamard-Produkte. Setze

$$M_z(x\otimes y)=a(x)b(y),\quad \mathcal L=\ker M_z,\quad R=\mathcal L^\perp,\quad \bar P=(X\otimes Y)/\mathcal L.$$

Schreibe $p:X\otimes Y\to\bar P$ für die Quotientenabbildung und kurz $p(x,y)=p(x\otimes y)$. SN gilt auch für $p$. Für eine generische konstante Normierungsrichtung $v=x_0$ identifizieren wir $L=\bar P/p(v,Y)$ mit dem Sternraum. Die volle Sternabbildung auf $Y$ sei $F_x(y)=[p(x,y)]\in L$, ihr gemeinsamer Kern $D$. Auf $U=Y/D$ induziert sie $f_x$. Mit einer generischen Ergänzung $x_1,x_2,x_3$ gilt

$$\rho=\operatorname{rk}f_1,\quad j=9-s-\rho,\quad \delta=\dim(f_2(\ker f_1)+f_3(\ker f_1)),\quad s=\dim D.$$

Der Koszul-Rang ist $h$ wie in den Quellen. Für $m=9$ haben wir

$$\dim\bar P=9+l,\quad \dim\mathcal L=27-l,\quad \dim\ker\widehat W=20,\quad \lambda=11-l,\quad \upsilon=l+6-h.$$

**übernommen (Familie SB und Lemma 2; Gegenlesung).**

$$\Delta+\eta_1+\eta_2=\upsilon,\qquad \Delta=0\Longrightarrow R\text{ konstant über }k.$$

Alle Defekte sind nichtnegative ganze Zahlen. $\lambda=0$ impliziert $\eta_2=0$, da dessen Budget $4\lambda=0$ ist. Der Eingang $D_0=0$ aus QS ist mit den Profilen verträglich; für die neuen Ausschlüsse wird er nicht benötigt.

**übernommen (FR, SV, STR; Quellen 4210 gesättigt §§2.2–2.3, Schlupf eins §2.1, 4212 §2).** Ist $R$ konstant, gibt es für die generische konstante Richtung $v$ den Raum $J_*$ der rechten Wurzelfaktoren aktiver Originalzeilen (unten §3). Für $d=\dim J_*$ gilt

$$ (X\otimes Y)^*=R+X^*\otimes J_*,\qquad 27-l<3d,\qquad d\le\rho-\delta.\tag{ROOT-SV-STR}$$

Die Striktheit gilt hier, da $\dim\mathcal L\ge16>0$ und $\dim X=4$. Ferner ist die Rückkehr

$$E:X\otimes D\to Y,\qquad E(x\otimes y)=E_y x,\qquad p(x,y)=p(v,E_y x)\tag{FR}$$

injektiv und konstant. Insbesondere $4s\le9$. Die Gleichungen der Rückkehr sind über $k$ definiert und haben eindeutige Lösungen. Diese Aussagen benötigen keine volle Budgetsättigung.

## 2. Tabelle des Pakets

**übernommen:** Profile, $\upsilon,j$ und Zustandsumfang aus Opus §4.2 und der m=9-Tabelle. **hergeleitet:** Dimensionen und Ausschlüsse in den letzten Spalten. Der alte Filter FR/SV allein schließt keines dieser Profile aus.

| Nr. | $(\rho,l,h,\delta,s)$ | $\upsilon$ | $j$ | beauftragter Zustand $(\Delta,\gamma;\eta_1,\eta_2)$ | $\dim\bar P$ / $\dim\mathcal L$ | Werkzeug | Ergebnis |
|---:|---|---:|---:|---|---|---|---|
| 1 | (7,9,15,0,2) | 0 | 0 | (0,0;0,0) | 18 / 18 | Q20, §4.1 | ausgeschlossen |
| 2 | (7,10,16,0,2) | 0 | 0 | (0,0;0,0) | 19 / 17 | Q20, §4.1 | ausgeschlossen |
| 3 | (7,11,17,0,2) | 0 | 0 | (0,0;0,0) | 20 / 16 | Q20 + volle Kommutation, §4.2 | ausgeschlossen |
| 4 | (7,11,17,1,0) | 0 | 2 | (0,0;0,0) | 20 / 16 | ROOT-SV-STR + Starrheit der Sternkerne, §3 | ausgeschlossen |
| 5 | (7,11,17,1,1) | 0 | 1 | (0,0;0,0) | 20 / 16 | wie Nr. 4, §3 | ausgeschlossen |
| 6 | (7,11,16,0,2) | 1 | 0 | (0,0;1,0) | 20 / 16 | Q20 + volle Kommutation, §4.2 | konstanter Zweig ausgeschlossen; $\Delta=1$ offen |

**hergeleitet.** Für Nr. 6 ist $\lambda=0$, daher ist bei $\Delta=0$ der einzige Defekt $\eta_1=1$. Für die anderen fünf erzwingt Schlupf null sämtliche Defekte null. In allen Fällen ist $\gamma=0$ bei $\Delta=0$. Jede Zeile erhält genau einen der beiden folgenden Angriffe (jeweils mitsamt den nötigen Eingängen).

## 3. Angriff für die Profile 4 und 5: Wurzelspan und Starrheit der Sternkerne

### 3.1 Wurzelspan annulliert alle generischen Sternkerne

**übernommen (4210 gesättigt §2.2, Gegenlesung §2).** Wähle $v$ zusätzlich so generisch, dass $C_t(v)\ne0$ an allen aktiven Zeilen. Aktiv bedeutet $g_t=C_t\otimes B_t\bmod R\ne0$. Die $g_t$ spannen $\mathcal L^*$ durch $W(CB)=I$. Beide Pencils sind an einem solchen Index bewegt. Die konstanten Koeffizienten von $a_t(z)\otimes b_t(z)$ liegen in $R$. Mit

$$z_t=-A_t(v)/C_t(v),\qquad p_t=a_t(z_t),\qquad d_t=b_t(z_t)$$

folgt $p_t\ne0,d_t\ne0,p_t(v)=0$ und $p_t\otimes d_t\in R$. Außerdem $g_t=C_t\otimes d_t\bmod R$. Setze $J_*=\operatorname{span}\{d_t:t\text{ aktiv}\}$.

**hergeleitet (Explizitmachen einer stärkeren Konsequenz von ROOT).** Sei $N_x=\ker(F_x:Y\to L)$, jetzt der volle Kern in $Y$, NICHT der Kern nach Quotientierung durch $D$. Für jedes $y\in N_x$ gibt es $y'$ mit $p(x,y)=p(v,y')$. Anwendung von $p_t\otimes d_t\in R$ gibt

$$p_t(x)d_t(y)=p_t(v)d_t(y')=0.$$

Für generisches $x$ ist $p_t(x)\ne0$ für jeden aktiven Index. Folglich

$$N_x\subseteq T:=J_*^\perp\subseteq Y.\tag{NT}$$

Zudem ist $p|_{X\otimes T}$ injektiv: Denn ein Element von $\mathcal L\cap (X\otimes T)$ wird sowohl von $R$ als auch von $X^*\otimes J_*$ annulliert; ROOT-SV-STR besagt, dass diese den gesamten Dualraum spannen. Das ist eine Injektivität auf dem ganzen Tensorproduktraum und nicht bloß SN auf einfachen Tensoren.

### 3.2 Neues Dimensionslemma (Wurzel-Starrheit)

**hergeleitet.** Allgemeiner sei $\dim X=n$, $\dim Y=m$, $p$ wie oben mit SN. Fixiere $v\ne0$ und nehme einen rechten Teilraum $T\subseteq Y$ an, auf dem $p|_{X\otimes T}$ injektiv ist. Für generisches $x$ gelte $N_x=\{y:p(x,y)\in p(v,Y)\}\subset T$, mit gemeinsamer generischer Dimension $c$. Dann

$$\boxed{\dim T+(n-1)c\le m.}\tag{WS1}$$

Bei Gleichheit sind die generischen $N_x$ alle gleich; daher hat ihr gemeinsamer voller Sternkern Dimension $c$.

**hergeleitet (Beweis).** Der Raum

$$K_T=\{\xi\in X\otimes T:p(\xi)\in p(v,Y)\}$$

hat wegen der Injektivität auf $X\otimes T$ und wegen $\dim p(v,Y)=m$ höchstens Dimension $m$. Ergänze $v$ durch generische $x_1,\ldots,x_{n-1}$ zu einer Basis; alle $N_{x_i}$ haben Dimension $c$ und liegen in $T$. Dann enthält $K_T$ die direkte Summe

$$v\otimes T\;\oplus\;\bigoplus_{i=1}^{n-1}x_i\otimes N_{x_i}.$$

Dies beweist WS1. Bei Gleichheit ist diese Summe der ganze Raum $K_T$. Für generisches $x=\alpha_0v+\sum_{i=1}^{n-1}\alpha_ix_i$ mit allen $\alpha_i\ne0$ für $i\ge1$ gilt $x\otimes N_x\subseteq K_T$. Komponentenvergleich in der festen linken Basis gibt $N_x\subseteq N_{x_i}$ für jedes $i$. Da alle Dimensionen $c$ sind, sind diese Räume gleich. Die betreffenden $x$ bilden eine nichtleere offene Menge und spannen $X$; da $F_x$ linear in $x$ ist, wird der gemeinsame Raum auch von jedem $F_x$ annulliert, einschließlich der speziellen Richtungen. Also hat $D$ genau Dimension $c$. □

In der speziellen Anwendung mit $T=J_*^\perp$ und $n=4$ liefert WS1 die zusätzliche, allgemeine notwendige Ungleichung für konstante Produktdualräume:

$$m-d+3(m-\rho)\le m,\qquad\boxed{d\ge3(m-\rho).}\tag{WS2}$$

Bei Gleichheit gilt $s=m-\rho$, somit $j=0$ und $\delta=0$. Insbesondere ist bei $j>0$ notwendig $d\ge3(m-\rho)+1$. Zusammen mit SV:

$$\boxed{\rho-\delta\ge3(m-\rho)+\mathbf 1_{j>0}.}\tag{WS3}$$

Dies ist eine neue notwendige Bedingung, die keine feste Charakteristik und keine Sättigung des Multiplikationsbudgets verlangt. Die generischen Richtungen werden über dem unendlichen $F$ gewählt; wegen Konstanz der Räume können sie auch über $k$ gewählt werden. Kein Schritt verwendet die Größe eines endlichen Grundkörpers.

### 3.3 Einsetzen der beiden Profile

**hergeleitet.** Nr. 4 und 5 haben $\rho=7,\delta=1,l=11$, also $\dim\mathcal L=16$ und $c=9-7=2$. ROOT-SV-STR ergibt

$$16<3d,\qquad d\le7-1=6,$$

somit $d=6$. Der Raum $T$ hat Dimension 3. WS1 ist genau scharf:

$$3+3\cdot2=9=m.$$

Daher gilt $s=2$ (alternativ widerspricht WS3 direkt $6\ge7$). Nr. 4 hat $s=0,j=2$, Nr. 5 hat $s=1,j=1$. Beide sind ausgeschlossen. Dies benutzt die Sternkernvariation ausdrücklich; es wird nicht angenommen, dass Konstanz von $R$ automatisch Konstanz in der Richtung $x$ bedeutet.

## 4. Angriff für die Profile 1, 2, 3 und 6: Q20 und vierdimensionale Kommutation

### 4.1 Übertragung von Q20 und Dimensionsschluss

**übernommen (4210 gesättigt §3.1, Gegenlesung §3).** Bei konstantem $R$, freier Rückkehr $E$ und $s=2$ ist die Abbildung

$$Q_D:\operatorname{Sym}^2 X\otimes D\longrightarrow\bar P,\qquad xx'\otimes y\longmapsto p(x,E_y x')\tag{Q20}$$

injektiv. Der Beweis dieser Aussage benutzt weder $m=10$ noch $h=l+6$ noch die Multiplikationssättigung nach Konstanz von $R$. Um die Übertragung und Charakteristik 2 explizit abzusichern, hier die tragenden Schritte in den neuen Dimensionen.

**hergeleitet (Transferdetails).** $E_y v=y$ und $b(E_y x)=a(x)\mu_y$ mit $\mu_y=b(y)/a(v)$ komponentenweise. Deshalb ist die Abbildung symmetrisch. Ihr Kern ist konstant, da sie über die konstante Quotientenabbildung $p$ faktorisiert. Sei eine konstante Relation $\sum_{i\le j}e_i e_j\otimes y_{ij}$ gegeben. Auf bewegten linken Zeilen ist $\mu_{y,t}$ konstant: $\mu_{y,t}$ und $z\mu_{y,t}$ sind beide linear-polynomial durch Auswertungen von $a_t$ auf geeigneten konstanten Vektoren. Auf statischen linken Zeilen kann man die Relation nach Division durch den gemeinsamen linken Skalar im Quadrat differenzieren. Damit gilt die Nullrelation mit $\dot\mu_y$ an allen Zeilen. Nach (B4) und der polaren Identität (R) folgt

$$\sum_{i\le j}\big(e_i\otimes E_{y_{ij}}e_j+e_j\otimes E_{y_{ij}}e_i\big)=0.$$

Wegen FR ergibt der Koeffizientenvergleich nach Zurückziehen über $\mathrm{id}_X\otimes E$ das Verschwinden aller $y_{ij}$ mit $i<j$ und $2y_{ii}=0$. Bei Charakteristik ungleich 2 ist man fertig.

**hergeleitet (Transfer in Charakteristik 2).** Wähle eine konstante Basis $d_1,d_2$ von $D$. Die verbliebene Quadratrelation kann über dem algebraisch abgeschlossenen $k$ als $w_1^2\otimes d_1+w_2^2\otimes d_2$ mit $w_1,w_2\in X_k$ geschrieben werden. Für bewegte Zeilen setze $\gamma_t(y)=\mu_{y,t}\in k$. Die gemischten Formen $g_t$ spannen $\mathcal L^*$. Der Unterraum $\Lambda^2 X\otimes D$ bettet sich durch

$$(x\wedge x')\otimes y\longmapsto x\otimes E_y x'-x'\otimes E_y x$$

in $\mathcal L$ ein (Injektivität über FR; auch in Charakteristik 2). Seine Dimension ist $6\cdot2=12$. Auf ihm schränken sich die $g_t$ zu $(C_t\wedge A_t)\otimes\gamma_t$ ein; statische linke Zeilen tragen null bei. Also spannen diese bewegten Funktionale den gesamten Dualraum der Dimension 12.

Die Quadratrelation sagt auf jeder bewegten Zeile

$$\gamma_t(d_1)a_t(w_1)^2+\gamma_t(d_2)a_t(w_2)^2=0.$$

Sind $w_1,w_2$ unabhängig, sind bei $\gamma_t\ne0$ die beiden linearen Polynome proportional oder eines null. Also verschwindet $(C_t\wedge A_t)(w_1,w_2)$ auf jeder solchen Zeile. Das widerspricht dem vollen Spann der WEDGE-Funktionale. Sind die beiden Vektoren abhängig und nicht beide null, schreibe $w_i=c_iw$ mit $w\ne0$ und setze $d=c_1^2d_1+c_2^2d_2\ne0$. Auf jeder Zeile mit $\gamma_t(d)\ne0$ gilt $a_t(w)=0$, und daher annullieren alle WEDGE-Funktionale $(w\wedge x)\otimes d$ für ein $x$ unabhängig von $w$, Widerspruch. Somit sind beide null. Q20 gilt in allen Charakteristiken.

**hergeleitet.** $Y_*=E(X\otimes D)$ hat Dimension 8 und enthält $D$. Das Bild $p(X\otimes Y_*)$ ist durch Q20 mit $\operatorname{Sym}^2 X\otimes D$ identifiziert, Dimension $10\cdot2=20$. Folglich $9+l\ge20$, also $l\ge11$. Damit fallen Nr. 1 ($9+l=18$) und Nr. 2 ($9+l=19$). Für Nr. 3 und 6 gilt Gleichheit $9+l=20$; also ist $p(X\otimes Y_*)=\bar P$. Genau dieser Randfall benötigt den folgenden neuen Schluss.

### 4.2 Neues Lemma: bei voller quadratischer Ausfüllung kostet eine äußere rechte Dimension mindestens fünf Kommutationen

**übernommen (4210 gesättigt §1, Gegenlesung §4).** Definiere den intrinsischen Kommutationsraum

$$\mathscr C=\operatorname{span}\{x\otimes p(x',y)-x'\otimes p(x,y):x,x'\in X,\ y\in Y\}\subset X\otimes\bar P.$$

Dann gilt unabhängig von voller Budgetsättigung und von $m$

$$\dim\mathscr C=3m+h.\tag{CDIM}$$

**hergeleitet (Kontrolle für m=9).** Die Relationen der Paare $(v,x_i)$ spannen einen Raum von Dimension $3\cdot9=27$, weil $p(v,Y)$ in jeder der drei $x_i$-Komponenten injektiv ist. Modulo diesem Raum projiziert man die drei Komponenten nach $L^3$. Das Bild der restlichen Paarrelationen ist der Koszul-Raum vom Rang $h$ (bis auf Vorzeichen und Reihenfolge). Der Projektionskern auf dem Quotienten wird durch $v\otimes\bar P$ repräsentiert. Sein Schnitt mit dem Kommutationsquotienten ist null: Die Multiplikation in der normierten Koordinatenalgebra, $x\otimes p\mapsto q_x p$, annulliert jede Kommutationsrelation, während $v$ nach Normierung die Einheit ist. Daher beträgt die Gesamtdimension $27+h$. Diese Kontrolle benutzt die tatsächlichen Produkte und nicht ein nur numerisch passendes Modell.

**hergeleitet (Identifikation im Gleichheitsfall).** Verwende jetzt $\bar P\cong\operatorname{Sym}^2 X\otimes D$ durch Q20. Sei $\mathscr C_*$ der Kommutationsraum mit rechten Argumenten in $Y_*$. Betrachte die symmetrische Multiplikation

$$\Theta:X\otimes(\operatorname{Sym}^2 X\otimes D)\longrightarrow\operatorname{Sym}^3 X\otimes D,$$

$$\Theta(x\otimes Q)=xQ.$$

Sie ist surjektiv (jedes kubische Monom besitzt einen linearen Faktor). Die Dimension des Quellraums ist $4\cdot20=80$, die des Zielraums $20\cdot2=40$. Also $\dim\ker\Theta=40$.

Für $y=E_d(w)\in Y_*$ gilt unter Q20 $p(x,y)=xw\otimes d$. Deshalb enthält $\mathscr C_*$ alle Relationen

$$x\otimes(x'w\otimes d)-x'\otimes(xw\otimes d).$$

Diese spannen exakt $\ker\Theta$: In einer Monombasis und einer Basis von $D$ ist der Kern die Summe der Räume von Koeffizientendifferenzen zwischen den verschiedenen Schreibweisen desselben kubischen Monoms als lineares mal quadratisches Monom. Jede solche Differenz ist eine der angegebenen Tauschrelationen, weil das dritte Monomglied gemeinsam ist. Das gilt auch bei mehrfachen Faktoren und in Charakteristik 2. Umgekehrt annulliert $\Theta$ offensichtlich alle diese Relationen. Damit

$$\boxed{\mathscr C_*=\ker\Theta,\quad \dim\mathscr C_*=40.}\tag{C40}$$

**hergeleitet (die äußere rechte Dimension).** Da $m=9$ und $\dim Y_*=8$, wähle $y_e\in Y\setminus Y_*$. Setze $Q(x)=Q_D^{-1}(p(x,y_e))\in\operatorname{Sym}^2 X\otimes D$. Dies ist eine lineare Abbildung auf $X$. Die durch $y_e$ zusätzlich erzeugten Kommutationsbilder nach $\Theta$ sind die Bilder des linearen Operators

$$\mathscr B:\Lambda^2 X\longrightarrow\operatorname{Sym}^3 X\otimes D,\qquad x\wedge x'\longmapsto xQ(x')-x'Q(x).\tag{BEXT}$$

Alle anderen rechten Argumente gehören zu $Y_*+Fy_e$, also ist $\Theta(\mathscr C)=\operatorname{im}\mathscr B$. Aus C40 und CDIM folgt exakt

$$\operatorname{rk}\mathscr B=\dim\mathscr C-40=27+h-40=h-13.\tag{BUD}$$

**hergeleitet (kein zerlegbarer Nichtnullvektor im Kern).** Es gibt keine unabhängigen $x,x'$ mit $\mathscr B(x\wedge x')=0$, auch nicht nach Körpererweiterung. Denn dann gilt in dem freien Polynommodul $\operatorname{Sym}^\bullet X\otimes D$ die Gleichung $xQ(x')=x'Q(x)$. Die beiden unabhängigen linearen Polynome $x,x'$ sind teilerfremd. Komponentenweises Kürzen zeigt $Q(x)=xL_1$, $Q(x')=x'L_1$ für ein $L_1\in X\otimes D$. Setze $y_*=E(L_1)\in Y_*$. Die Q20-Identifikation gibt $p(x,y_e)=p(x,y_*)$. Folglich $p(x,y_e-y_*)=0$ mit $x\ne0$, $y_e-y_*\ne0$. Das widerspricht SN. Wichtig: Wir verwenden SN auf einem tatsächlichen Eingabepaar; es wird keine SN-Eigenschaft eines erweiterten Konduktors unterstellt.

**hergeleitet (Klein-Quadrik, elementare Fassung).** Über einem algebraisch abgeschlossenen Körper enthält jeder mindestens zweidimensionale Unterraum von $\Lambda^2 k^4$ einen nichtnull zerlegbaren Bivektor. In den sechs Koordinaten $p_{ij}$ der Standardbasis ist das Kriterium für Zerlegbarkeit eines Nichtnullvektors

$$p_{12}p_{34}-p_{13}p_{24}+p_{14}p_{23}=0.$$

Das gilt auch in Charakteristik 2; insbesondere ist nicht die dann unbrauchbare Gleichung $p\wedge p=0$ das Kriterium. Zum Nachweis wähle nach Basispermutation $p_{12}\ne0$. Die beiden Vektoren

$$e_1-\frac{p_{23}}{p_{12}}e_3-\frac{p_{24}}{p_{12}}e_4,\qquad p_{12}e_2+p_{13}e_3+p_{14}e_4$$

liefern alle sechs Koeffizienten durch ihr Außenprodukt, wenn die genannte Gleichung gilt; die Notwendigkeit folgt durch Einsetzen eines Außenprodukts. Auf einem zweidimensionalen Unterraum ist diese Gleichung ein homogenes quadratisches Polynom in zwei Variablen. Ist es identisch null, ist jeder Nichtnullvektor eine Lösung. Andernfalls hat es über dem algebraischen Abschluss eine projektive Nullstelle, auch wenn es ein Quadrat oder ein Monom ist.

Der Kern von BEXT darf somit höchstens Dimension eins besitzen: andernfalls erhält man nach Erweiterung zum algebraischen Abschluss einen zerlegbaren Nichtnullvektor im Kern, was der vorangehende SN-Schluss ausschließt. Alle Konstruktionen und ihre Ränge bleiben bei dieser Erweiterung erhalten; alternativ sind hier $p,E,Q_D,y_e$ über dem bereits algebraisch abgeschlossenen Konstantenkörper $k$ wählbar. Also

$$\boxed{\operatorname{rk}\mathscr B\ge5.}\tag{B5}$$

**hergeleitet (Ausschluss).** Aus BUD und B5 folgt $h-13\ge5$, also $h\ge18$. Nr. 3 hat $h=17$ und würde $\operatorname{rk}\mathscr B=4$ erzwingen. Nr. 6 hat $h=16$ und würde $\operatorname{rk}\mathscr B=3$ erzwingen. Beide widersprechen B5. Der Beweis hängt nur an der Konstanz des Produktdualraums und an der gegebenen freien Rückkehr, nicht an $\eta_1=0$. Daher ist er insbesondere im Defektfall Nr. 6 gültig.

## 5. Prüfpflichten und mögliche Übertragung

**hergeleitet.** Die beiden neuen Argumente sind strukturell verschieden. WS3 schärft den Wurzelspanfilter für jedes $m$ mit vier linken Dimensionen und konstantem Produktdualraum. Die kombinierte Bedingung

$$4\rho\ge3m+\delta+\mathbf 1_{j>0}$$

ist direkt als zusätzlicher Zahlenfilter verwendbar; bei Anwendung auf andere Pakete ist die tatsächliche Konstanz von $R$ bzw. die passende Version des Wurzelarguments nachzuweisen. Das zweite Argument benutzt wesentlich die Lage $m=4s+1=9$, $s=2$, und $\bar P=\operatorname{Sym}^2 X\otimes D$. Es folgt nicht aus einem allgemeinen numerischen Vergleich ohne Q20. Es ist aber eine mögliche Vorlage für andere kleine Randfälle mit quadratischer Ausfüllung.

**offen (Gegenlesung erbeten).** Zu prüfen sind vor allem:

1. WS1: gleicher fester Normalisierungsvektor $v$ für alle $N_x$; keine Verwechslung der vollen Kerne mit den Kernen auf $U=Y/D$; Injektivität auf $X\otimes T$ aus ROOT.
2. Q20: Transfer auf Schlupf eins mit $\Delta=0$, insbesondere Konstanz der Relationen und Gültigkeit von WEDGE in Charakteristik 2. Die alten Beweise verwenden nach Konstanz des Dualraums kein bestimmtes $m$; der Transfer ist hier explizit ausgeschrieben.
3. C40: volle Kommutationsdimension 40 unabhängig von der Wahl des Normierungsvektors; die äußere rechte Richtung ist tatsächlich außerhalb von $Y_*$.
4. B5: Verwendung des algebraischen Abschlusses und des Pfaff-Kriteriums statt $p\wedge p$; SN nach Skalarerweiterung. Kein Irreduzibilitätsargument über dem nicht algebraisch abgeschlossenen $k(z)$ nötig.

**offen.** Keine neue Lean-Formalisierung, keine unabhängige Gegenlesung in diesem Lauf. Kein Beweis der Vollständigkeit des Gesamtfilters. Die Ausschlüsse sind Prosa, nicht das Resultat einer endlichen Feldrechnung. Keine Übertragung auf bewegte Produktdualräume ohne weiteres Argument.

## 6. Abbruch und Abdeckung der Zustände

**hergeleitet.** Der Auftrag verlangt höchstens zwei Ansätze je Profil. Für die Profile 1–3, 6 wurde ausschließlich der zusammenhängende Q20-Kommutationsangriff ausgeführt, für 4–5 ausschließlich der Wurzel-Starrheitsangriff. Damit sind alle sechs ausdrücklich beauftragten konstanten Zustände erledigt; weitere Angriffe auf diese Zustände sind nicht erforderlich.

**offen (wichtige Abdeckungsnotiz an den Begleitchat).** Die Opus-Tabelle nennt für $(7,11,16,0,2)$ die beiden Zustände $\Delta=0,1$. §4.2 ordnet A9-1 ausdrücklich nur $\Delta=0$ zu. In der ausgeschriebenen Liste A9-2 kommt dieses Fünftupel nicht vor. Auch A9-3 und A9-4 enthalten es nicht. Somit bleibt für die Zusammenführung der vier Pakete ein eigener Prüfpunkt:

$$ (\rho,l,h,\delta,s)=(7,11,16,0,2),\quad \upsilon=1,\quad \Delta=1,\quad \eta_1=\eta_2=0,\quad \lambda=0,$$

mit $\gamma\in\{0,1\}$ vor weiteren Tests. Nach §4 kann $R_z$ dort nicht konstant sein. Es handelt sich nicht um ein nachgewiesen realisierbares Profil. Der nichtkonstante Zweig wird hier nicht bearbeitet, da er nicht zum ausdrücklich definierten A9-1 gehört. Ohne dessen Ausschluss (oder den Nachweis, dass er an anderer Stelle erledigt wurde) darf aus dem Abschluss aller vier so aufgeteilten Pakete nicht unmittelbar auf die Ranguntergrenze 57 geschlossen werden.

Keine Repo-Änderung, keine Kontaktaufnahme, keine Einreichung, kein Statuswechsel.
