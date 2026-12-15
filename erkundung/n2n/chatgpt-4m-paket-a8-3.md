Außerhalb der Stufen, ungeprüft, kein Status.

# Paket A8-3: zwölf Profile für ⟨4,2,8⟩ bei Länge 50

## 0. Ergebnis

**hergeleitet (relativ zu den bezeichneten Repo-Eingängen).** Alle zwölf Profile des Pakets A8-3 sind ausgeschlossen, über jedem Körper. Elf Ausschlüsse sind Übertragungen gegengelesener Werkzeuge mit den neuen Zahlen. Für das zwölfte Profil $(5,9,13,1,1)$ werden beide Zustände getrennt ausgeschlossen:

- $\Delta=1$: Die konstante Zweierscheibe und der volle rechte Träger erzwingen die Konstanz von $R_z$. Das widerspricht (SV). Der Beweis der Scheibenwahl braucht nicht die Sättigung der Multiplikationsbudgets.
- $\Delta=2$: Die kurze Konduktorkette $9,5,3$ lässt sich durch einen neuen Endschritt ausschließen. Der nächste Konduktor wäre eine invariante Gerade. Die Kombination aus dieser Geraden, koordinatenweiser Multiplikation und (SN) auf der echten Eingabeseite führt zum Widerspruch. Der neue Endschritt steht in §6.2 und benötigt weder (K7) noch die Mehrkernschranke für $s\ge2$.

**offen (Prüfstatus).** Insbesondere §6.2 ist nicht unabhängig gegengelesen. Die Paketliste und die Normalform werden übernommen. Kein Lean-Lauf, keine erneute globale Profilenumeration. Dies ist ein Ausschluss von A8-3, nicht ein Beweis von $R(\langle4,2,8\rangle)\ge51$: Dafür müssen auch A8-1, A8-2 und A8-4 vollständig fallen.

## 1. Lesestand, Quellen und Normalform

**übernommen (GitHub).** Lesestand: [`d512397a3e83376e9b2fb597ffdb96ec5ddb8bd6`](https://github.com/Justus42/matmul-rank-n2m/commit/d512397a3e83376e9b2fb597ffdb96ec5ddb8bd6), Kopf von `main` bei der Abfrage am 15.12.2026, Merge #1313 (21:19:22 UTC). Alle folgenden Repo-Dateien wurden am fixierten Commit gelesen; nur lesende Zugriffe. Pfade relativ zu `erkundung/n2n/`:

- [Auftrag](https://github.com/Justus42/matmul-rank-n2m/blob/d512397a3e83376e9b2fb597ffdb96ec5ddb8bd6/erkundung/n2n/auftrag-chatgpt-4m-pakete.md);
- [Restlisten](https://github.com/Justus42/matmul-rank-n2m/blob/d512397a3e83376e9b2fb597ffdb96ec5ddb8bd6/erkundung/n2n/opus-restlisten-4m-klein.md), insbesondere §§1, 4.1, 5; [Tabellen](https://github.com/Justus42/matmul-rank-n2m/blob/d512397a3e83376e9b2fb597ffdb96ec5ddb8bd6/erkundung/n2n/opus-restlisten-4m-klein-programme/tabellen.md), Abschnitt $m=8$;
- [Familie](https://github.com/Justus42/matmul-rank-n2m/blob/d512397a3e83376e9b2fb597ffdb96ec5ddb8bd6/erkundung/n2n/chatgpt-familie-4m-einheitlich.md), §§1–3.4 (ZB, SB, PZ+, RH, BLOCK, RP links, statische Restriktion);
- [4212](https://github.com/Justus42/matmul-rank-n2m/blob/d512397a3e83376e9b2fb597ffdb96ec5ddb8bd6/erkundung/n2n/chatgpt-4212-rest.md), §§1, 4; [4211](https://github.com/Justus42/matmul-rank-n2m/blob/d512397a3e83376e9b2fb597ffdb96ec5ddb8bd6/erkundung/n2n/chatgpt-4211-rest.md), §§1–3, 4.1, 5;
- [Opus-Gegenlesung Rest6](https://github.com/Justus42/matmul-rank-n2m/blob/d512397a3e83376e9b2fb597ffdb96ec5ddb8bd6/erkundung/n2n/opus-gegenlesung-4210-rest6.md), §§2–7 (KL, H′, R3, DM, PW, KQ, W, W2, K7, SL);
- [Opus-Gegenlesung 4213/4214](https://github.com/Justus42/matmul-rank-n2m/blob/d512397a3e83376e9b2fb597ffdb96ec5ddb8bd6/erkundung/n2n/opus-gegenlesung-4213-4214.md), §§2–6;
- [Opus-Gegenlesung 4211](https://github.com/Justus42/matmul-rank-n2m/blob/d512397a3e83376e9b2fb597ffdb96ec5ddb8bd6/erkundung/n2n/opus-gegenlesung-4211.md), §§0–2, Übersicht der weiteren Prüfungen. Urteil trägt. Damit ist die in den Restlisten §5.4 noch vermerkte fehlende Gegenlesung von 4211 am jetzigen Lesestand erledigt.

Die hinter den Restlisten liegenden Eingänge G1, QS, HK, P5 und deren Gegenlesungen werden über die genannten Quellen übernommen, nicht nochmals vollständig an den Primärdateien geprüft. Der externe lineare Kneser-Satz (Mirandola–Zémor, Theorem 3.3, [arXiv:1501.06419v2](https://arxiv.org/abs/1501.06419v2)) wird in der gegengelesenen Form von Rest6 §2.8 übernommen; keine neue externe Literaturprüfung.

**übernommen (Restlisten §1.1, Familie §1).** `n4_rank_ge_six` liefert bereits $R_K\ge6m+2$ bei $m=8$. Eine angenommene Zerlegung der Länge $r=50$ ist somit minimal und nulltermfrei. Erweitere die Konstanten zum algebraischen Abschluss $k$ des Ausgangskörpers und gehe zu $F=k(z)$ über. Ein Ausschluss über $F$ schließt die Ausgangszerlegung aus. Keine Charakteristikannahme. Die ursprünglichen Pencils sind $a_t=A_t+zC_t$, $b_t=B_t+zJ_t$; $W$ ist der konstante Ausgabekanal. Es gelten die vier Brent-Gleichungen

$$W(ab)=0,\qquad W(\dot a b)=I,\qquad W(a\dot b)=-I,\qquad W(\dot a\dot b)=0.$$

Schreibe $X=F^4,Y=F^8$. Mit einem generischen Einheitsanker $x_0$, $u=a(x_0)$ und $q_x=a(x)/u$ gilt in der Koordinatenalgebra $F^{50}$:

$$ A=q_X\ni1,\quad B=b(Y),\quad P=AB,\quad \widehat W=W\operatorname{diag}(u),\quad \mathcal K=\ker\widehat W,\quad \mathcal N=\mathcal K^\perp.$$

$$\dim A=4,\quad \dim B=8,\quad \dim P=8+l,\quad P\subseteq\mathcal K,\quad \dim\mathcal K=18,\quad\dim\mathcal N=32.$$

Raumprodukte bezeichnen lineare Spanne der komponentenweisen Produkte. Für einen Raum $J$ und einen Multiplikatorraum $M$ sei $(J:M)=\{t:Mt\subseteq J\}$. Die zentrale Eigenschaft (SN) lautet: $ab\ne0$ für alle $0\ne a\in A,0\ne b\in B$. Sie gilt nicht voraussetzungslos auf erweiterten Konduktoren.

**übernommen (Familie, 4211, 4212).** $D=\{y:Ab(y)\subseteq B\}$, $s=\dim D$, $U=Y/D$, $V=X/Fx_0$, $L=P/B$. Die Sterne $f_x:U\to L$ haben gemeinsamen Kern null; ihre Bilder spannen $L$. Für generisches $x\in V$ gelten $\operatorname{rk}f_x=\rho$, $j=8-s-\rho=\dim\ker f_x$, $\delta=\dim f(V,\ker f_x)$. Für eine Basis $x_1,x_2,x_3$ seien $f_i=f_{x_i}$, $I_i=\operatorname{im}f_i$, $q_i=q_{x_i}$ und

$$H(v_1,v_2,v_3)=(f_2v_1+f_3v_2,-f_1v_1+f_3v_3,-f_1v_2-f_2v_3),\quad h=\operatorname{rk}H.$$

Die echte Rückkehr erfüllt $b(E_yx)=q_xb(y)$ für $y\in D$. Mit $G_i(y)=[E_yx_i]\in U$ gilt $f_iG_k=f_kG_i$. Der innere Kern ist $D_0=\bigcap_i\ker G_i$. (QS) aus der 4215-Kette liefert für $d_0>0$ die Ungleichung $d_0+9\le m$, also hier $D_0=0$. (HK) und die daraus resultierende Paketliste sind Eingänge; die Ausschlüsse unten brauchen nach der Liste nicht nochmals $D_0=0$. Bei $s\ge2$ gilt (P5):

$$p_*:=\dim\sum_iG_i(D)=\dim Ab(D)-s\ge5.$$

## 2. Zustände und vollständige Ergebnistabelle

**übernommen (Familie §§3.1–3.4).** $D^\vee=(A\mathcal K)^\perp\subseteq AD^\vee\subseteq H^\vee$, wobei $H^\vee$ dem Produktdualraum $R_z=(\ker M_z)^\perp$ entspricht und Dimension $8+l$ besitzt. $M_z(x,y)=a(x)b(y)$ sind die ursprünglichen Produktzeilen. Setze

$$\lambda=10-l,\quad\upsilon=l+6-h,\quad \Delta=\dim H^\vee-\dim D^\vee,\quad \gamma=\dim AD^\vee-\dim D^\vee.$$

(SB): $\Delta+\eta_1+\eta_2=\upsilon$, mit $\eta_1=3l-h-\dim(AP/P)$, $\eta_2=4\lambda-\dim(A\mathcal K/AP)$; alle Defekte sind nichtnegative ganze Zahlen. Für $\Delta\le2$ gibt es nach Lemma 2 eine konstante Zweierscheibe mit Sternrang $q$ und Hüllenzuwachs $\epsilon$, für die

$$q+\epsilon\ge4,\quad 0\le l-q\le4\rho-16+4\epsilon,\quad q\le\rho,\quad 0\le\epsilon\le\Delta-\gamma.\tag{PZ8}$$

Bei $\Delta\le1$ kann $\epsilon=0$ gewählt werden; bei $\Delta=0$ ist $R_z$ selbst konstant. Bei konstantem $R_z$ gelten (FR) $4s\le8$ und (SV) $24-l\le3(\rho-\delta)$ (4211 §3 und Gegenlesung §2).

**hergeleitet.** Alle zwölf Tupel haben $\upsilon=2,\delta=1$. Für Nr. 1–11 gilt $l>5\rho-16$ (rechte Seite bei $\rho=3,4,5$: $-1,4,9$). Deshalb ist eine Scheibe mit $\epsilon=0$ unmöglich; folglich $\Delta=2$. Bei Nr. 12 ist $l=9=5\rho-16$; $\Delta=0$ scheitert an (SV), $24-9=15>3(5-1)=12$. Übrig sind $\Delta=1,2$.

Die Nummerierung folgt den Gruppen in Restlisten §4.1, nicht der Gesamtliste aller 49 Profile. Zustände und Tupel **übernommen** aus der Tabelle, Zahlen und Ergebnisse **hergeleitet** wie unten. In der Spalte Scheibe bedeutet `e:q` den möglichen Wert von $\epsilon$ mit den zugehörigen notwendigen $q$-Werten nach (PZ8); keine Realisierbarkeitsbehauptung. Bei $\Delta=2$ gilt $0\le\gamma\le2-e$, bei $\Delta=1$ gilt $\gamma\in\{0,1\}$.

| Nr. | $(\rho,l,h,\delta,s)$ | j | λ | κ | Δ | Scheibe e:q | Werkzeug / Ergebnis |
|---:|---|---:|---:|---:|---|---|---|
| 1 | (3,3,7,1,3) | 2 | 7 | 2 | 2 | 1:3; 2:2–3 | KL, Kette n=7, K7 + Koordinate: ausgeschlossen |
| 2 | (3,4,8,1,3) | 2 | 6 | 1 | 2 | 2:2–3 | KL, KQ/W2: ausgeschlossen |
| 3 | (4,6,10,1,2) | 2 | 4 | 2 | 2 | 1:3–4; 2:2–4 | KL, Kette n=6, K7: ausgeschlossen |
| 4 | (4,7,11,1,2) | 2 | 3 | 1 | 2 | 1:3–4; 2:2–4 | KL, KQ/W2: ausgeschlossen |
| 5 | (5,10,14,1,1) | 2 | 0 | 1 | 2 | 1:3–5; 2:2–5 | KL, KQ/W2: ausgeschlossen |
| 6 | (3,5,9,1,3) | 2 | 5 | 0 | 2 | 2:2–3 | KL, H′=injektiv, P5: ausgeschlossen |
| 7 | (4,8,12,1,2) | 2 | 2 | 0 | 2 | 1:4; 2:2–4 | KL, H′=injektiv, P5: ausgeschlossen |
| 8 | (3,4,8,1,4) | 1 | 6 | 1 | 2 | 2:2–3 | SL: Gerade KQ/W2, Ebene P5: ausgeschlossen |
| 9 | (4,7,11,1,3) | 1 | 3 | 1 | 2 | 1:3–4; 2:2–4 | SL: Gerade KQ/W2, Ebene P5: ausgeschlossen |
| 10 | (4,8,12,1,3) | 1 | 2 | 0 | 2 | 1:4; 2:2–4 | SL: Gerade P5, Ebene P5: ausgeschlossen |
| 11 | (5,10,14,1,2) | 1 | 0 | 1 | 2 | 1:3–5; 2:2–5 | SL: Gerade KQ/W2, Ebene P5: ausgeschlossen |
| 12 | (5,9,13,1,1) | 2 | 1 | 2 | 1,2 | Δ=1: 0:5; Δ=2: 0:5; 1:3–5; 2:2–5 | Δ=1: CS/VZ/SV; Δ=2: neue Kurzkettenbarriere: ausgeschlossen |

**hergeleitet.** Bei $\Delta=2$ sind beide Budgets gesättigt, auch bei $\gamma=1$ oder $2$:

$$AP/P\cong L^3/\operatorname{im}H,\qquad A\otimes(\mathcal K/P)\cong A\mathcal K/AP.\tag{SAT}$$

Das folgt aus den beiden Multiplikationssurjektionen und $\eta_1=\eta_2=0$, unabhängig von der Blockverteilung. Bei $\Delta=1$ in Nr. 12 gilt dagegen $\eta_1+\eta_2=1$; dort wird (SAT) bewusst nicht benutzt.

## 3. Gemeinsame Bildgerade und Konduktorbilanz (Δ=2)

### 3.1 KL und Quotienten-Koszul-Rang

**übernommen (KL, Rest6-Gegenlesung §2; 4212 §4.1).** Bei $j=2,\delta=1$ betrachte $U$ injektiv als Sternraum in $V^*\otimes L$. Für generisches $x$ ist $\ker f_x=x^\perp\otimes C_x$ mit einer Bildgeraden $C_x$. Spannen die Geraden einen Raum der Dimension $c'$, so hat der Spann der generischen Kerne Dimension $c'+2$ (generische Auswertung surjektiv auf ihren Bildspann), enthält aber $2c'$ Dimensionen durch unabhängige Bildgeraden. Also $c'\le2$. Bei $c'=2$ würde die direkte Summe der zwei festen Kernräume die generischen Kerne enthalten; Projektion auf einen nichtnullen Bildsummanden würde $x^\perp$ mit einer festen Hyperebene gleichsetzen. Somit $c'=1$, und $U_C=V^*\otimes C$ hat Dimension drei. Alle Sterne bilden $U_C$ nach $C$ ab, generisch surjektiv, und $f_x^{-1}(C)=U_C$.

**hergeleitet.** Auf $U'=U/U_C,L'=L/C$ sind generische Quotientensterne injektiv, $\dim U'=\rho-1$, $\dim L'=l-1$. Die drei Auswertungsfunktionale auf $U_C$ sind unabhängig. Schon zwei unabhängige Auswertungsfunktionale auf einem Geradenraum genügen für $H(U_C^3)=C^3$: nach Richtungsbasiswechsel sind die ersten zwei unabhängig, der dritte kann bei Rang zwei zu null gemacht werden. Dann kann man über $v_1$ die ersten zwei Ausgabekomponenten und unabhängig über $v_2$ oder $v_3$ die dritte vorgeben. Für Rang drei gilt die Surjektivität ebenso, da die drei Funktionale unabhängig sind. Daher

$$C^3\subseteq\operatorname{im}H,\quad \operatorname{rk}H'=h-3,\quad\kappa:=\dim\ker H'=3\rho-h.\tag{H'}$$

Die Formel gilt also auch im $j=1$-Geradenzweig aus §5. Bei Nr. 6 ergibt sich $\dim U'=2,\dim L'=4,\operatorname{rk}H'=6$, bei Nr. 7 $\dim U'=3,\dim L'=7,\operatorname{rk}H'=9$. Beide Quotienten-H sind injektiv; die echte Rückkehrkopplung hat modulo $U_C,C$ ein Lösungstupel in $\ker H'$ (Umordnung $(G_3,-G_2,G_1)$). Also liegen alle $G_i(D)$ in $U_C$. Für Nr. 6 mit $s=3$ und Nr. 7 mit $s=2$ ist $p_*\le3<5$, Widerspruch. Keine Benutzung einer scharfen Paarbilanz bei $\kappa=0$.

### 3.2 R3 und DM mit allen Zahlen

**hergeleitet (R3, nach Rest6 §2.2 und 4212 §4.2).** Wähle eine generische Basis von V. Sei $d_{\rm pair}=\operatorname{rk}(f'_2\bmod I'_1)$ und $\tau=\operatorname{rk}(f'_2\bmod I'_1,f'_3\bmod I'_1)$ für die gestapelte Abbildung. Die zwei generischen Paarverluste sind gleich. Weil die drei Bilder $L'$ spannen, gilt $l-\rho\le2d_{\rm pair}$. Ein Kerntupel von $H'$ ist durch seine dritte Komponente bestimmt (Injektivität des ersten Sterns), welche im Kern der gestapelten Abbildung liegt. Somit

$$\lceil(l-\rho)/2\rceil\le d_{\rm pair}\le\tau\le h-3-2(\rho-1)=l-2\rho+3.\tag{R3}$$

Bei den Kettenprofilen (einschließlich Nr. 12 im gesättigten Zustand) sind die äußeren Grenzen gleich. Auch $d_{\rm pair}=0$ ist zulässig: Bei Nr. 1 haben $U'$ und $L'$ beide Dimension 2, und die generischen Sterne sind Isomorphismen; $h-3=4$ gibt $\kappa=2$. Weder R3 noch der folgende Konduktorbeweis dividiert durch $d_{\rm pair}$ oder verwendet einen nichtnullen Paarverlust. Stets $\dim(I_1+I_2)=\rho+d_{\rm pair}$, da beide Bilder die gemeinsame Gerade enthalten.

**hergeleitet (DM, nach 4211 §5.2, Gegenlesung §1).** Für $M=\langle1,q_1,q_2\rangle$ liefern die beiden Sättigungen

$$M\mathcal K\cap AP=MP,\qquad\dim((M\mathcal K+AP)/AP)=3\lambda,$$
$$AP/MP\cong L/(I_1+I_2).$$

Die erste Gleichheit folgt aus der Injektivität von $M\otimes(\mathcal K/P)$ im zweiten Budget; für die letzte werden die ersten zwei Komponenten in $L^3/\operatorname{im}H$ getötet, die dritte Projektion von $\operatorname{im}H$ ist $I_1+I_2$. Bei $\lambda=0$ ist $\mathcal K=P$ und das zweite Budget trivial. Deshalb

$$\begin{aligned}d_M:=\dim(\mathcal N:M)&=50-\dim M\mathcal K\\
&=(8+l-2)+\lambda+l-\rho-d_{\rm pair}\\
&=16+l-\rho-d_{\rm pair}=13+\rho.\end{aligned}\tag{DM8}$$

Die letzte Gleichheit setzt die Schärfe von R3 voraus. $\gamma$ kommt nicht vor.

### 3.3 PW8 und UP: der erste Konduktor

**hergeleitet (nach 4212 §4.2 und Rest6-Gegenlesung §4).** Setze $E_0=(P:A)$, $c=\dim E_0-8$. Dann $B\subseteq E_0\subseteq P$. Aus $C^3\subseteq\operatorname{im}H=\ker\Theta$ (Multiplikationssurjektion $\Theta:L^3\to AP/P$) folgt, dass jeder Lift von $C$ in $P$ mit A multipliziert in P bleibt. Also $c\ge1$. Für $z_M=\dim(E_0:M)$ sind $\mathcal K/E_0$ und $E_0^\perp/\mathcal N$ perfekt gepaart, beide Dimension $10-c$. Die gestapelten Multiplikationsabbildungen

$$E_0\to(\mathcal K/E_0)^2,\quad t\mapsto(q_1t,q_2t)\bmod E_0,$$
$$\mathcal N\to(E_0^\perp/\mathcal N)^2,\quad n\mapsto(q_1n,q_2n)\bmod\mathcal N$$

sind wohldefiniert, weil $ME_0\subset P\subset\mathcal K$. Ihre Bilder sind für die Kreuzpaarung orthogonal, da $\langle q_1t,q_2n\rangle-\langle q_2t,q_1n\rangle=0$. Auch in Charakteristik zwei ist die Kreuzpaarung perfekt. Die Kerne sind $(E_0:M)$ und $(\mathcal N:M)$. Also

$$(8+c-z_M)+(32-d_M)\le2(10-c),\qquad d_M+z_M\ge20+3c.\tag{PW8}$$

Für generisches $x$ sei $Z_x=\{t\in E_0:q_xt\in E_0\}$. Der Schnitt $Z_x\cap B$ ist das Urbild von $E_0/B$ unter einem Stern vom Rang $\rho$ auf B. Damit

$$\dim(Z_x\cap B)\le8-\rho+c,\qquad z_M\le\dim Z_x\le8-\rho+2c.\tag{UP8}$$

Einsetzen von DM8 ergibt $20+3c\le21+2c$. Also $c=1$ und Gleichheit überall; $z_M=n=10-\rho$. Für generische Paare $(x,w)$ haben $Z_x\cap Z_w$ und die Einzelräume jeweils Dimension n, somit sind sie gleich. Fixiere generisches x mit einer dichten offenen Menge zulässiger w; Linearität von $q_w$ gibt $Z_x=(E_0:A)=:E_1$. Da $E_0/B=C\subseteq I_x$, hat das Sternur­bild in B Dimension $8-\rho+1=n-1$. Also

$$\dim E_0=9,\qquad \dim E_1=n=10-\rho,\qquad\dim(E_1\cap B)=n-1.$$

$E_0=B+E_1$, $E_1\cap B$ ist das Urbild von $U_C$; die Multiplikationen $E_0/E_1\to P/E_0$ sind genau die Quotientensterne $U'\to L'$. Dieser Beweis gilt auch bei $d_{\rm pair}=0$: Die generische Paar-Rangbedingung ist dann die Gleichheit der Bilder, keine offene Nichtnullbedingung an einen Paarverlust. Ebenso ist $c=1$ für $s=1$ zulässig.

**hergeleitet (Zahlentabelle der scharfen Geradenfälle).** Bei allen diesen Zeilen gilt $d_M+n=23$, $c=1$, $\dim E_0=9$, $\dim(E_1\cap B)=n-1$.

| Nr. (gegebenenfalls SL-Gerade) | dim U′ | dim L′ | R3 unten=oben | dim(I₁+I₂) | dim D^∨ | λ | d_M | n | κ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 2 | 2 | 0 | 3 | 9 | 7 | 16 | 7 | 2 |
| 2, 8 | 2 | 3 | 1 | 4 | 10 | 6 | 16 | 7 | 1 |
| 3 | 3 | 5 | 1 | 5 | 12 | 4 | 17 | 6 | 2 |
| 4, 9 | 3 | 6 | 2 | 6 | 13 | 3 | 17 | 6 | 1 |
| 5, 11 | 4 | 9 | 3 | 8 | 16 | 0 | 18 | 5 | 1 |
| 12 (Δ=2) | 4 | 8 | 2 | 7 | 15 | 1 | 18 | 5 | 2 |

Die Quotienten-Koszul-Ränge in den sechs Zeilen sind respektive 4, 5, 7, 8, 11, 10. Bei Nr. 1 ist $AP/MP$ null; DM8 lautet $9+7+0=16$. Die DM8-Summen in den übrigen Zeilen lauten $10+6+0=16$, $12+4+1=17$, $13+3+1=17$, $16+0+2=18$, $15+1+2=18$.

## 4. Die üblichen Kettenenden (Nr. 1–5, Geradenfälle Nr. 8, 9, 11)

**übernommen (Rest6-Gegenlesung §5, 4213/4214-Gegenlesung §4).** Setze $E_{-1}=P$ und iteriere $E_{i+1}=(E_i:A)$; wegen $1\in A$ absteigende Räume. Mit $V_i=E_{i-1}/E_i$ induzieren die Multiplikationen mit $q_j$ Abbildungen $g_{j,i}:V_i\to V_{i-1}$, gemeinsamer Kern null; ihre Bildsumme ist $AE_{i-1}/E_{i-1}$. Die kommutierenden Lösungstupel bilden den Raum $\mathcal S_i$:

$$g_{j,i}G_k=g_{k,i}G_j,\qquad\dim E_i-\dim E_{i+1}\le\dim\mathcal S_i.\tag{KQ}$$

Dies folgt aus der Rückkehr $t\mapsto(q_jt\bmod E_i)_j$ auf $E_i$. Für i=1 identifiziert sich der Lösungsraum mit $\ker H'$ und hat Dimension κ. Besitzt ein späterer Stern eine injektive Richtung, so bestimmt eine Komponente die übrigen, folglich $\dim\mathcal S_i\le\dim V_i$.

**übernommen / hergeleitet (W in allgemeiner Form, Rest6-Gegenlesung §5).** Für nichtnulle $A'\subseteq A,B'\subseteq B$ gilt $\dim A'B'\ge\dim A'+\dim B'-1$. Induktion über $\dim A'$: im eindimensionalen Fall ist Multiplikation nach (SN) injektiv. Sonst wähle eine Koordinate, an der ein Produkt nichtnull ist, und schneide $A'$ mit der dort verschwindenden Hyperebene. Ihre Produkte liegen im Auswertungskern, ein Produkt des Gesamtraums liegt außerhalb. Die Hyperebene erbt (SN). Das ergibt die behauptete Dimension durch Induktion. Insbesondere $\dim AB'\ge\dim B'+3$.

Daraus folgt, wenn $d=\dim E_{i+1}\ge2$ und $\dim E_0/B=1$,

$$\dim E_i\ge\dim A(E_{i+1}\cap B)\ge d+2.\tag{W2}$$

Bei Gleichheit ist $\dim(E_{i+1}\cap B)=d-1$ und $AE_{i+1}=A(E_{i+1}\cap B)=E_i$. W2 wird nur bei d≥2 angewandt, SN nur auf dem echten B.

**hergeleitet (κ=1).** KQ gibt $\dim E_2\ge n-1\ge4$ und W2 gibt $\dim E_2\le n-2$. Die Zahlenwidersprüche sind:

| Nr. | n | KQ | W2 |
|---|---:|---|---|
| 2, 8 (Gerade) | 7 | dim E₂≥6 | dim E₂≤5 |
| 4, 9 (Gerade) | 6 | dim E₂≥5 | dim E₂≤4 |
| 5, 11 (Gerade) | 5 | dim E₂≥4 | dim E₂≤3 |

Damit fallen insbesondere Nr. 5 mit $s=1,\lambda=0$, und die drei Geradenzweige von SL. Keine P5-Annahme.

**hergeleitet (κ=2, erste zwei Schritte).** Für Nr. 1 und 3 folgt $\dim E_2\ge n-2\ge4$, Gleichheit aus W2. Auf dem zweidimensionalen $V_2$ haben die Sterne gemeinsamen Kern null und die Bildsumme hat Dimension mindestens zwei: $E_1\cap B$ hat Dimension n−1, also $\dim AE_1\ge n+2$ nach W. Ein linearer Raum von Rang-≤1-Abbildungen hat eine gemeinsame Bildgerade oder einen gemeinsamen Kern von Kodimension höchstens eins (zwei Rang-eins-Tensoren mit beiden Faktoren unabhängig hätten Rang-zwei-Summe). Beides ist hier ausgeschlossen. Also gibt es einen injektiven Stern, KQ gibt $\dim E_3\ge n-4\ge2$. W2 erzwingt wiederum Gleichheit. Konkret:

| Nr. | dim E₀ | dim E₁ | dim E₂ | dim E₂∩B | dim E₃ | dim E₃∩B |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 9 | 7 | 5 | 4 | 3 | 2 |
| 3 | 9 | 6 | 4 | 3 | 2 | 1 |

In beiden Zeilen $AE_2=E_1, AE_3=E_2$.

**übernommen (K7, Rest6-Gegenlesung §6).** Für $0\ne b\in B$ mit $A^2b\subseteq E_0$ und $\dim E_0/B=1$ gilt $\dim A^2b\ge7$. Der Beweis ist m-frei: Auf dem Träger von b hat A Rang 4 nach SN. Hätte das Quadrat des eingeschränkten A Dimension höchstens sechs, ergäbe der lineare Kneser-Satz einen Stabilisator mit mindestens zwei Blöcken. Auf jedem Block I hat der Quadratraum Dimension mindestens $2\dim A|_I-1$, also hat A dort Rang höchstens drei. Ein mindestens zweidimensionaler Blockquadratraum, mit b multipliziert, trifft B in einem Nichtnullvektor, dessen Träger auf I liegt — SN-Widerspruch. Sind alle Blockquadraträume eindimensional, so liefert der Spann von zwei Blöcken denselben Widerspruch, weil A auf deren Vereinigung Rang höchstens zwei hat. Kein SN auf $E_0\setminus B$.

**hergeleitet.** Nr. 3: Wähle $0\ne b\in E_3\cap B$; $A^2b\subseteq E_1$ mit Dimension 6, Widerspruch zu K7. Nr. 1: Für jedes $0\ne b\in E_3\cap B$ gilt $A^2b\subseteq E_1$ mit Dimension 7, K7 erzwingt Gleichheit. Wähle eine Koordinate, an der $E_1$ nicht verschwindet. Im zweidimensionalen $E_3\cap B$ gibt es ein nichtnulles b, das dort verschwindet. Dann verschwindet dort auch $A^2b$, Widerspruch. Bei Nr. 1 wird insbesondere kein unzulässiger W2-Schritt zu einem möglicherweise eindimensionalen $E_4$ benötigt.

## 5. Einkernprofile (SL, Nr. 8–11)

**übernommen (SL, Rest6-Gegenlesung §7).** Für $j=1,\delta=1$ ist der generische Kernerzeuger ein reiner Tensor $\phi_x\otimes c_x$, $\phi_x(x)=0$. Sei $C'$ der Spann der generischen Bildgeraden, $c'=\dim C'$. Der Spann $U_C$ der generischen Kerne hat Dimension $c'+1$: Generische Auswertung ist auf diesem Raum surjektiv nach $C'$ mit eindimensionalem Kern. Ebenso $U_C=U\cap(V^*\otimes C')$. Wähle eine Basis aus $c'+1$ generischen Kerntensoren; ein weiteres generisches Kernelement hat in dieser Basis alle Koeffizienten nichtnull (rationale Minorenparametrisierung, irreduzible offene Menge). Die Sylvester-Rangungleichung bei Rang eins zeigt, dass die ersten Faktoren höchstens einen zweidimensionalen Raum spannen. Dimension eins wäre unmöglich, da kein festes Nichtnullfunktional an generischem x verschwindet. Also genau zwei. Die Quotientensterne $U/U_C\to L/C'$ sind generisch injektiv (subtrahiere bei Bild in $C'$ ein Element von $U_C$ mit gleichem Bild).

**hergeleitet.** Sie haben Eingabedimension $\rho-c'$; da die zwei weiteren Bilder modulo einem generischen Bild zusammen $l-\rho$ Dimensionen spannen, gilt $l-\rho\le2(\rho-c')$. Die folgende vollständige Rechnung erzwingt $c'\in\{1,2\}$:

| Nr. | l−ρ | Ungleichung | bei c′=1: dim U′, dim L′, κ | bei c′=2: dim U′, dim L′, ceil((l−ρ)/2) |
|---:|---:|---|---|---|
| 8 | 1 | 1≤2(3−c′) | 2, 3, 1 | 1, 2, 1 |
| 9 | 3 | 3≤2(4−c′) | 3, 6, 1 | 2, 5, 2 |
| 10 | 4 | 4≤2(4−c′) | 3, 7, 0 | 2, 6, 2 |
| 11 | 5 | 5≤2(5−c′) | 4, 9, 1 | 3, 8, 3 |

**hergeleitet (Gerade).** Bei $c'=1$ ist $U_C$ zweidimensional, die Sternfunktionale darauf spannen seinen Dualraum auf. Die Argumente von §3.1 ergeben $C^3\subseteq\operatorname{im}H$ und $\kappa=3\rho-h$. Für Nr. 8, 9, 11 gelten damit §§3.2–4, mit den dort ausgeschriebenen Zahlen. Für Nr. 10 ist $\operatorname{rk}H'=9$ bei $\dim U'=3$, also $\ker H'=0$ und $p_*\le2<5$ bei $s=3$. Kein scharfes R3 in dieser Zeile.

**hergeleitet (Ebene).** Bei $c'=2$ ist der gestapelte Rang der letzten zwei Sterne modulo dem ersten mindestens $\lceil(l-\rho)/2\rceil$, da der Bildspann modulo dem ersten $l-\rho$ Dimensionen hat. In allen vier Zeilen ist diese Untergrenze gleich der Eingabedimension $\rho-2$. Der gestapelte Kern ist also null. Wie in R3 ist jedes Kerntupel von $H'$ durch seine dritte Komponente bestimmt, diese liegt im gestapelten Kern. Folglich $\ker H'=0$, ohne irgendeine Behauptung über den Rang der Einschränkung von H auf $U_C^3$ im Ebenenfall. Die Rückkehrkopplung ergibt $G_i(D)\subseteq U_C$ für alle i, daher $p_*\le3<5$ (s ist respektive 4,3,3,2). Alle vier Ebenenzweige fallen, auch der Randfall der Eingabedimension eins in Nr. 8. Das sind die zwei SL-Zweige; kein dritter Ansatz.

## 6. Nr. 12: (5,9,13,1,1), beide Zustände

### 6.1 Δ=1: CS/VZ ohne gesättigte Budgets (Ansatz 1)

**hergeleitet (Reichweite von CS).** Bei $\Delta=1$ ist $\gamma=0$ oder 1. Der Beweis der konstanten Scheibe mit globaler Restriktionsgleichheit in der 4213/4214-Gegenlesung §6 und Familie §3.4 verwendet nur $D^\vee\subseteq AD^\vee\subseteq H^\vee$, $\gamma$ und $d=\Delta-\gamma$, nicht $\eta_1=\eta_2=0$. Hier lautet er:

- $\gamma=0$, $d=1$: Nach (BLOCK) haben alle Blöcke von $AD^\vee$ linke Dimension eins, und RP links plus statische Restriktion legen ihre Funktionale in den maximalen konstanten Anteil $R^c$ von $R_z$. Der Funktionalraum von $AD^\vee$ hat Kodimension eins in $R_z$. Ergänze ihn durch eine ursprüngliche Produktzeile. Deren linker Koeffizientenraum ist konstant von Dimension höchstens zwei. Eine konstante Zweierscheibe Z in dessen Annulator tötet diese Zeile. Damit ist $R_z|_{Z\otimes Y}=R^c|_{Z\otimes Y}$.
- $\gamma=1$, $d=0$: Nach (BLOCK) höchstens ein Zweierblock, alle übrigen wie zuvor konstant. Der Funktionalraum des Zweierblocks liegt nach RP links in $S_I\otimes Y^*$ mit einem konstanten linken Raum $S_I$ der Dimension höchstens zwei. Wähle Z in $S_I^\perp$. Dann verschwindet dieser Block auf Z; dieselbe Restriktionsgleichheit gilt. Falls kein solcher Block vorkommt, ist ohnehin $R_z$ konstant.

Es gibt also eine konstante Z mit $\epsilon=0$ und der stärkeren Aussage $R_z=R^c+G_z$, wobei $G_z=R_z\cap(Z^\perp\otimes Y^*)$. Die Gleichheit folgt allein aus der Gleichheit der Restriktionsbilder. Hier ist $\eta_1+\eta_2=1$; in keinem dieser Schritte wird der Defekt null gesetzt.

**hergeleitet (VZ-Zahlen).** Aus PZ8 folgt $9-q\le4\cdot5-16=4$, also $q=5=\rho$. Für zwei unabhängige konstante Richtungen v,w in Z sind die Scheibenkerne $N_v,N_w$ konstant von Dimension $8-5=3$. Ihre direkte Summe $Y_0=N_v\oplus N_w$ hat Dimension 6 nach der freien Scheibenrückkehr (Familie §3.3 bei $\epsilon=0$); $J_0=Y_0^\perp$ ist konstant von Dimension 2.

Für jeden x ist der Rang von $\{r(x,-)|_{N_v}:r\in G_z\}$ höchstens $\rho-q=0$ nach VAR/PZ8: Schur-Komplement des dualen Sternbüschels mit Rang-q-Rangblock und maximalem Rang ρ. Dasselbe gilt an w. Also annulliert der ganze rechte Träger von $G_z$ den Raum $Y_0$. Dies ist VZ (4211-Gegenlesung §2). Mit $\dim G_z=l-q=4$ und $\dim Z^\perp=2$ folgt

$$G_z\subseteq Z^\perp\otimes J_0,\qquad \dim(Z^\perp\otimes J_0)=4,\qquad G_z=Z^\perp\otimes J_0.$$

Der letzte Raum ist konstant. Also ist $R_z=R^c+G_z$ konstant. (SV) verlangt dann $15\le12$, Widerspruch. FR allein wäre bei $s=1$ wirkungslos. Der Beweis braucht keine Sättigung und nicht die Mehrkernschranke. Auch der bereits in §2 ausgeschlossene Zustand Δ=0 kann direkt mit SV behandelt werden.

### 6.2 Δ=2: neuer Endschritt für n=5 (Ansatz 2)

**hergeleitet (Kettenanfang).** SAT gilt. Die Geradenrechnung §3 für Nr. 12 ergibt $d_{\rm pair}=2,d_M=18,c=1$, $\dim E_0=9$, $\dim E_1=5$, $\dim(E_1\cap B)=4$, $\kappa=2$. KQ gibt $\dim E_2\ge3$; W2 erzwingt $\dim E_2=3$, $\dim(E_2\cap B)=2$, $AE_2=E_1$. Wie in §4 hat der Sternraum auf $V_2$ (Dimension 2) eine injektive Richtung: gemeinsamer Kern null und $\dim AE_1/E_1\ge(4+3)-5=2$. KQ gibt nun $\dim E_3\ge1$. **W2 darf hier nicht bei d=1 angewandt werden.** K7 auf $E_3\cap B$ ist ebenfalls nicht unmittelbar verfügbar.

**hergeleitet — Kurzkettenbarriere (neu in diesem Bericht).** Unter den folgenden Voraussetzungen entsteht ein Widerspruch:

- $A\subset F^r$, $\dim A=4$, $1\in A$, (SN) auf $A\times B$;
- $B\subset E_0$, $\dim E_0/B=1$, $E_2\subset E_1\subset E_0$, $\dim E_1=5$, $\dim E_2=3$, $\dim(E_2\cap B)=2$, $AE_2=E_1$;
- $E_3=(E_2:A)$ ist nichtnull.

Der Beweis benötigt keine weitere Annahme aus dem Sternprofil. Er benutzt nur elementare koordinatenweise Multiplikation und W in der allgemeinen Form aus §4.

**Schritt 1 — die letzte Gerade ist invariant.** Für jedes $b\in E_3\cap B$ gilt $Ab\subseteq E_2$; wäre $b\ne0$, wäre $\dim Ab=4$ durch SN, unmöglich in Dimension 3. Also $E_3\cap B=0$. Da $E_3\subset E_0$ und $E_0/B$ eindimensional ist, ist $E_3$ genau eindimensional, schreibe $E_3=Fe$ mit $e\ne0$. Der Raum $Ae\subseteq E_2$ hat Dimension höchstens drei. Wäre $\dim Ae\ge2$, gäbe es $0\ne b\in Ae\cap B$ (Kodimension eins in $E_0$). Mit $I=\operatorname{supp}(e)$ gilt $\dim A|_I=\dim Ae\le3$, denn Multiplikation mit e ist auf $F^I$ injektiv. Also existiert $0\ne a\in A$ mit $a|_I=0$. Da $b$ auf I getragen ist, folgt $ab=0$, SN-Widerspruch. Also $\dim Ae=1$, und wegen $1\in A$ ist $Ae=Fe=E_3$.

**Schritt 2 — eine vierdimensionale Ergänzung mit disjunktem Träger.** Invarianz von $Fe$ bedeutet, dass jedes a aus A auf I denselben skalaren Wert an allen Koordinaten hat (der Skalar darf von a abhängen). Sei $A_0=\{a\in A:a|_I=0\}$. Da $1\in A$ und $I\ne\emptyset$, ist dies ein dreidimensionaler Raum. Sei $B'=E_2\cap B$, $\dim B'=2$. Nach W auf $A_0\times B'$ gilt

$$\dim A_0 B'\ge3+2-1=4.$$

Der Raum $A_0B'$ liegt in $E_1=AE_2$ und verschwindet auf I. Der Nichtnullvektor e liegt in $E_1$ und ist auf I getragen. Deshalb hat $E_1$ höchstens vier Dimensionen, die auf I verschwinden. Also exakt

$$E_1=Fe\oplus T,\qquad T=A_0B'=\{t\in E_1:t|_I=0\},\qquad\dim T=4.$$

Insbesondere hat die Restriktion $E_1\to F^I$ Rang eins, und $E_2=Fe\oplus L_2$ mit $L_2=E_2\cap T$ von Dimension zwei. (Denn $Fe\subset E_2$ und man kann für jedes Element von $E_2$ seinen e-Anteil subtrahieren.)

**Schritt 3 — ein zyklischer vierdimensionaler Raum.** Der zweidimensionale Raum $B'\subset E_1$ enthält einen nichtnullen Vektor $b$ mit $b|_I=0$, weil die Restriktion von $E_1$ Rang eins hat. Also $b\in L_2\cap B$. Wegen SN hat $Ab$ Dimension vier; es liegt in $E_1$ und verschwindet auf I. Daher

$$Ab=T.$$

Wähle $w\in L_2$ unabhängig von b. Dann $Aw\subseteq AE_2=E_1$ und $Aw$ verschwindet auf I, also $Aw\subseteq T=Ab$. Weil $1\in A$ gilt insbesondere $w\in Ab$, schreibe $w=t b$ mit $t\in A$. Auf $S=\operatorname{supp}(b)$ ist $t$ nicht konstant, da w kein skalares Vielfaches von b ist. Multiplikation mit b identifiziert $A_S=A|_S$ mit T. Wegen $Aw\subseteq Ab$ stabilisiert die Koordinatenfunktion $t|_S$ den Raum $A_S$:

$$A_S\,t|_S\subseteq A_S.$$

**Schritt 4 — der nichtskalare Stabilisator widerspricht SN.** Die Restriktion $A\to A_S$ ist injektiv nach SN für b, also $\dim A_S=4$. Da $t|_S$ mindestens zwei verschiedene Werte annimmt, zerlege S in seine nichtleeren Wertklassen $S_1,\ldots,S_d$, $d\ge2$. Die Indikatoren dieser Klassen sind Polynome in $t|_S$ (Lagrange-Interpolation über F; die Differenzen verschiedener Werte sind invertierbar). Sie erhalten $A_S$, weil $t|_S$ es erhält. Somit zerfällt $A_S$ direkt in seine blockgestützten Restriktionen $A_i$, $\dim A_i=\dim A|_{S_i}$. Jeder Block ist nichtnull, weil $1\in A_S$. Multipliziert mit b ergibt das eine direkte Zerlegung

$$T=\bigoplus_i T_i,\qquad T_i\subseteq E_0,\quad\operatorname{supp}T_i\subseteq S_i,\quad\dim T_i=\dim A_i.$$

Da mindestens zwei Blöcke vorkommen und $\dim A_S=4$, gilt $1\le\dim A_i\le3$. Falls ein $\dim T_i\ge2$ ist, hat $T_i\cap B$ einen Nichtnullvektor $b_i$ (Kodimension eins). Der Rang von A auf $S_i$ ist höchstens drei, also gibt es ein nichtnulles a aus A, das auf $S_i$ verschwindet. Dann $ab_i=0$, Widerspruch. Falls alle Blockdimensionen eins sind, wähle zwei verschiedene Blöcke. Der zweidimensionale Raum $T_i\oplus T_j\subset E_0$ trifft B nichttrivial; auf der Trägervereinigung hat A Rang höchstens zwei. Wieder erhält man einen SN-Widerspruch. Alle Fälle sind ausgeschlossen. Dies beendet den Beweis der Kurzkettenbarriere.

**hergeleitet (Anwendung).** Der Kettenanfang von Nr. 12 erfüllt sämtliche Voraussetzungen. $E_3\ne0$ ist gerade die Konsequenz aus KQ und dem injektiven Stern auf $V_2$. Die vier Schritte schließen also den gesättigten Zustand Δ=2 vollständig aus. $\kappa=2$ bei $n=5$ ist damit kein offenes Kettenende mehr, sofern die Konduktorbilanz vorliegt. Insbesondere wird keine Sättigung für Δ=1 erschlichen; dort gilt allein §6.1. Die beiden Zustände sind die zwei Ansätze für Nr. 12.

## 7. Prüfpflicht und Abbruch

**hergeleitet (Bilanz).** 12/12 Profile ausgeschlossen relativ zu den übernommenen Eingängen. Kein Profil bleibt in A8-3 offen. Zwei besonders wichtige Randfälle: $\rho=l=3$ (Paarverlust 0) in Nr. 1, und $n=5,\kappa=2,s=1$ in Nr. 12. Für $\kappa=1,n=5$ gilt das gewöhnliche W2, weil dessen Argument mindestens vier Dimensionen im nächsten Konduktor ergibt. Die Kurzkettenbarriere verwendet W2 dagegen nicht bei Dimension eins. Die SL-Ebenenfälle sind selbst bei Quotientendimension eins abgedeckt. Kein $\delta=2$-Bildebenenprofil gehört zum Paket.

**offen (gezielte Gegenlesung).** Bitte insbesondere prüfen:

1. §6.2 (neuer Schritt): Invarianz von $Fe$ aus der Schnittdimension, die Rang-eins-Restriktion von $E_1$ auf I durch W auf dem dreidimensionalen $A_0$, dann $Ab=T$ für einen echten Eingabevektor b. Die Wahl des zweiten Vektors w ist nur in $L_2$, nicht in B; SN wird für ihn nirgends vorausgesetzt. $Aw\subseteq Ab$ genügt für den Stabilisator. Prüfe die Blockzerlegung und beide SN-Schnitte; keine Ausweitung von SN auf w, e oder E₀.
2. §6.1: CS-Z für Δ=1 bei $\upsilon=2$ und $\eta_1+\eta_2=1$. Insbesondere die Aussage zum global konstanten Anteil (nicht nur Hüllenkonstanz) und die VZ-Anwendung auf die ganze rechte Trägersumme. Die verwendeten Beweise sind nach ihrer Herleitung unabhängig von den Multiplikationsbudgetdefekten, diese konkrete Übertragung ist neu zu prüfen.
3. §3: Bei Nr. 1 ist $d_{\rm pair}=0$, $AP/MP=0$ und $\lambda=7$. Prüfe, dass die generischen Paarwahlen und DM/PW bei diesen Randwerten keine implizite positive Paarverlustannahme enthalten. Bei Nr. 5 und 11 ist $\lambda=0$. Prüfe die R3-, PW8-, UP8-Rechnungen und die Identifikation der Quotientensterne für $n=5,6,7$.
4. §§2,5: Vollständigkeit des Zustandsfilters wird aus der Restliste übernommen. Für die Schlussführung reicht die hier nachgerechnete erzwungene Sättigung außer Nr. 12. Insbesondere ist für mehrere Profile $\epsilon=1$ möglich; $\gamma=0$ ist nicht allgemein erzwungen und wird nicht verwendet. Bei SL-Nr. 8 mit $c'=2$ beträgt der injektive Rangblock nur eins.

**hergeleitet (Verbrauch und Abbruch).** Je Profil höchstens zwei Ansätze: einmal gemeinsamer Konduktor- bzw. P5-Ausschluss, bei SL die beiden möglichen Bildspanndimensionen, bei Nr. 12 die zwei Zustände. Die gemeinsamen Zustandsreduktionen sind Vorbereitung derselben Ansätze. Ein kurzer lokaler Integer-Rechenblock prüfte j, κ, λ, R3-Grenzen, DM und die zulässigen q/ε-Werte. Die Beweise selbst sind Prosa. Keine Verfahrenssuche, kein Lean-Lauf, keine neue externe Prioritätsbehauptung. Keine Repo-Änderung, keine Kontaktaufnahme, keine Einreichung und kein Statuswechsel.
