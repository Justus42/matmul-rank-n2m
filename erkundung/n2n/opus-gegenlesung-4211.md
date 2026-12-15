Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung „⟨4,2,11⟩ bei Länge 68: Ausschluss der 24 Profile“

Auftrag: `erkundung/n2n/auftrag-opus-gegenlesung-4211.md`. Gegenstand: `erkundung/n2n/chatgpt-4211-rest.md` (im Folgenden „4211“).

## 0. Urteil

**Gesamturteil: trägt.** In keinem der sechs Prüfpunkte habe ich eine Lücke gefunden, die einen Schluss kippt. Eine Reparatur ist nicht nötig. Die Eingänge stehen in §8. Relativ zu ihnen gilt: Keines der 24 Fünftupel der Restliste für m = 11 ist Profil einer Zerlegung von ⟨4,2,11⟩ der Länge 68, über keinem Körper. Mit der übernommenen Restliste und der übernommenen Untergrenze $6m+2=68$ folgt $R_K(\langle4,2,11\rangle)\ge69$.

| Prüfpunkt | Gegenstand in 4211 | Erste Lücke |
|---|---|---|
| 1 | §2, §5.1–5.3: Nr. 9 $(6,12,16,1,3)$ mit $\gamma\in\{0,1\}$; SAT, (DM), (PW), Kette $n=7$, Endschritt | keine |
| 2 | §4.1: Nr. 15 und 16, $q=\rho=7$, (VZ), $G_z=S_Z\otimes J_0$, (SV) | keine |
| 3 | §§4.2–4.3: Nr. 12 und 13 bei $q=6$, $\dim J_0=1$, $b_*=3$, $p=2$, EXT, Schnitt | keine |
| 4 | §5.4: Nr. 4 und 11, $j=1$, Ebenenfall $c'=2$, (P5) | keine |
| 5 | §6: $\delta=2$, Nr. 6 und 7, Rangblock 5, $\lambda=2$, $C^3\subseteq\operatorname{im}\mathcal H$, $c=2$, $\dim E_1=10$, (INV), Blocklemma | keine |
| 6 | Schlupf 0 (Nr. 17–24), Nr. 1–3, 5, 10: Zahlen | keine; alle Zahlen stimmen |

**hergeleitet.** Alle Zahlen der Tabellen in 4211 §2 und §5.3 sowie die Zahlen in §§3, 4, 5.4 und 6 habe ich in einem Rechenblock nachgerechnet (§7). Sie stimmen. Dazu kommen zehn Präzisierungen (§9). Keine davon ändert einen Schluss. Zwei davon zeigen kürzere Wege (Präzisierungen 4 und 8).

**übernommen (Quelle: Git).** Lesestand: `cc2afa13056822491e53839ae65bab0267dcf5cb` (Merge #1310 auf `main`). Das ist der erste Commit auf der Erstelternlinie von `main`, der die Auftragsdatei enthält. Hinzugefügt wurden Auftragsdatei und Gegenstand im Commit `6473d53ed27eebec9b92dafb5abdbc67dbbf27f9`. Der Gegenstand hat dort den Blob `3b049bd3`. 4211 nennt als eigenen Lesestand `6afa68d` (Merge #1308). Die von 4211 benutzten Quellen habe ich an meinem Lesestand gelesen.

**übernommen (gelesen).**
- `CLAUDE.md`, die Auftragsdatei;
- 4211, vollständig;
- meine Gegenlesungen `opus-gegenlesung-4212.md` und `opus-gegenlesung-4213-4214.md`, vollständig;
- `opus-gegenlesung-4210-rest6.md` §§0–2 und die Stelle zum Endschritt bei $n=7$ (§5);
- `chatgpt-4210-schlupf-eins.md` §3.2 ((VZ), Fall $q=\rho$) und `opus-gegenlesung-4210-schlupf-eins.md` §3 ((VAR), (VZ), Fall $l=10$, $q=6$);
- `chatgpt-4210-rho7.md`, die Stelle zur Trägerbilanz in §3.1;
- `begleitchat-hk-teilraum/ausgabe.txt` und `begleitchat-hk-teilraum/hk_teilraum.py`.

Begleitchat-Lesenotizen und Prüfvermerke habe ich nicht gelesen. Ins Projektgedächtnis eingeblendete Prüfurteile habe ich nicht gesehen.

**offen.** Diese Lesung ist keine Prüfung im Sinne von Abschnitt 5 des Protokolls und keine Lean-Formalisierung. Sie setzt keinen Status. Die Eingänge in §8 habe ich nicht erneut hergeleitet.

**Notation.** Wie in 4211: $m=11$, $r=68$, $X=F^4$, $Y=F^{11}$, $q_x=a(x)/u$, $A=q_X\ni1$, $B=b(Y)$, $P=AB$, $\mathcal K=\ker\widehat W$ mit $\dim\mathcal K=24$, $\mathcal N=\mathcal K^\perp$ mit $\dim\mathcal N=44$, $U=Y/D$, $L=P/B$, $V=X/Fx_0$, $k_U=m-s$, $j=k_U-\rho$, $\upsilon=l+6-h$, $\lambda=13-l$, $n=13-\rho$, $\kappa=3\rho-h$, $(J:M)=\{t:Mt\subseteq J\}$. Die Nummern 1–24 sind die aus 4211 §2, also die Reihenfolge von `ausgabe.txt`.

## 1. Prüfpunkt 1: Nr. 9 $(6,12,16,1,3)$ ohne $\gamma=0$

**Erste Lücke: keine.**

**hergeleitet (Zustand).** $k_U=8$, $j=2$, $\delta=1$, $\upsilon=2$, $\lambda=1$. (PZ+) gilt für jede konstante Zweierscheibe. Mit $q\le\rho$ gibt sie $l\le5\rho-22+4\epsilon$, also $12\le8+4\epsilon$ und $\epsilon\ge1$. Bei $\Delta\le1$ gäbe Lemma 2 eine Scheibe mit $\epsilon=0$. Also ist $\Delta=2$, und (SB) erzwingt $\eta_1=\eta_2=0$. Für die Scheibe aus Lemma 2 gilt $1\le\epsilon\le2-\gamma$. Das lässt $\gamma=1$ mit $\epsilon=1$ zu. 4211 schließt $\gamma=1$ zu Recht nicht aus. Die $q$-Werte stimmen: $\epsilon=1$ gibt $q=6$, $\epsilon=2$ gibt $q\in\{4,5,6\}$.

**hergeleitet (SAT braucht kein $\gamma$).** (SB) ist eine reine Dimensionsbilanz. Mit $\dim P=m+l$, $\dim AP/P=3l-h-\eta_1$, $\dim A\mathcal K/AP=4\lambda-\eta_2$ und $r-\dim A\mathcal K=\dim D^\vee=m+l-\Delta$ erhält man
$$(m+l)+(3l-h-\eta_1)+(4\lambda-\eta_2)=r-(m+l)+\Delta\iff\Delta+\eta_1+\eta_2=l+6-h.$$
$\gamma$ kommt darin nicht vor. Bei $\eta_1=\eta_2=0$ sind beide Surjektionen Isomorphismen, wie in `opus-gegenlesung-4210-rest6.md` §1: $\ker\Theta=\operatorname{im}\mathcal H$ und $A\otimes(\mathcal K/P)\cong A\mathcal K/AP$. Außer bei der Bestimmung von $\Delta$ benutzt 4211 die Scheibe und $\epsilon$ nicht mehr. Die Rest6-Gegenlesung sagt dasselbe für die dortigen Ausschlüsse (§0 dort).

**hergeleitet (KL, $\mathcal H'$, (R3)).** KL braucht nur $\dim V=3$, $j=2$, $\delta=1$ und die injektive Sterndarstellung. $U_C=V^*\otimes C$ hat Dimension 3. $\operatorname{rk}\mathcal H'=h-3=13$, $\dim U'=5$, $\kappa=15-13=2=3\rho-h$. (R3) gibt $\lceil6/2\rceil=3\le d_{\rm pair}\le l-2\rho+3=3$. Also ist $d_{\rm pair}=3$ und $\dim(I_1+I_2)=9$.

**hergeleitet ((DM)).** $M\mathcal K\cap AP=MP$ folgt aus der Injektivität von $M\otimes(\mathcal K/P)\to A\mathcal K/AP$: Ist $\sum m_ik_i\in AP$ mit einer Basis $m_i$ von $M$, so ist $\sum m_i\otimes[k_i]=0$, also $k_i\in P$. $AP/MP\cong L^3/(\operatorname{im}\mathcal H+L^2\oplus0)\cong L/(I_1+I_2)$. Daraus folgt
$$d_M=\dim D^\vee+\lambda+(l-\rho-d_{\rm pair})=21+1+3=25=19+\rho.$$
$\gamma$ geht nicht ein.

**hergeleitet ((PW), (UP), $c=1$).** $\dim\mathcal K/E_0=24-(11+c)=13-c$. Die beiden gestapelten Abbildungen haben die Kerne $(E_0:M)$ und $(\mathcal N:M)$, weil $1\in M$. Ihre Bilder sind unter der Kreuzpaarung orthogonal, denn $\langle q_1t,q_2n\rangle-\langle q_2t,q_1n\rangle=0$. Also gilt $(11+c-z_M)+(44-d_M)\le2(13-c)$, das heißt $d_M+z_M\ge29+3c$. (UP): $Z_x\cap B$ ist das Urbild von $E_0/B$ unter $y\mapsto[q_xb(y)]$ (Rang $\rho$), also $z_M\le\dim Z_x\le11-\rho+2c=5+2c$. Zusammen: $29+3c\le30+2c$, also $c=1$. Mit $c\ge1$ aus dem Lift von $C$ gilt überall Gleichheit: $z_M=7=n$, $\dim E_0=12$, $\dim E_1=7$, $\dim(E_1\cap B)=s+3=6$. Dabei ist $E_1\cap B$ das Urbild von $U_C$. Kein Schritt benutzt $\gamma$, (SN) auf $E_0\setminus B$ oder $\lambda=0$.

**hergeleitet (Kette $n=7$).**
- Schritt 1: $\dim\mathcal S_1=\kappa=2$. (KQ) gibt $\dim E_2\ge5$. (W2) mit $d=\dim E_2\ge2$ gibt $\dim E_2\le5$. Also $\dim E_2=5$, $\dim(E_2\cap B)=4$, $AE_2=E_1$.
- Schritt 2: $\dim V_2=2$. Die Bildsumme $AE_1/E_1$ hat Dimension mindestens $(6+3)-7=2$, nach (W) auf $E_1\cap B$. Mit gemeinsamem Kern null schließt das Rang-eins-Lemma beide Ausnahmefälle aus. Es gibt also eine injektive Richtung, und $\dim\mathcal S_2\le2$. (KQ) gibt $\dim E_3\ge3$. (W2) mit $d=3$ gibt $\dim E_3\le3$. Also $\dim E_3=3$, $\dim(E_3\cap B)=2$, $AE_3=E_2$.

4211 bricht hier richtig ab: Ein dritter Schritt bräuchte $\dim V_3=2$ und $\dim E_4\ge1$. Dort gäbe (W2) keine Aussage mehr.

**hergeleitet (Endschritt).** Für $0\ne b\in E_3\cap B$ gilt $Ab\subseteq AE_3\subseteq E_2$ und $A^2b\subseteq AE_2=E_1\subseteq E_0$. K7 ist anwendbar ($\dim E_0/B=1$, $b\in B$) und gibt $\dim A^2b\ge7=\dim E_1$, also $A^2b=E_1$ für jedes solche $b$. Wähle eine Koordinate $e$, an der $E_1$ nicht verschwindet. Die Auswertung an $e$ hat auf dem zweidimensionalen Raum $E_3\cap B$ einen Kernvektor $b\ne0$. Dann verschwindet ganz $A^2b$ an $e$, im Widerspruch zu $A^2b=E_1$. Das ist genau der Endschritt des Rest6-Profils $(5,9,13,1,3)$ bei $m=10$, ebenfalls mit $n=7$. Er ist richtig.

## 2. Prüfpunkt 2: Nr. 15 und 16, $q=\rho=7$

**Erste Lücke: keine.**

**hergeleitet (Ausgangslage).** Nr. 15 $(7,13,18,1,2)$ und Nr. 16 $(7,13,18,1,3)$: $\upsilon=1$. Der konstante Zweig scheitert an (SV): $3m-l=20>18=3(\rho-\delta)$. (SV) braucht nur die Konstanz von $R_z$, keinen Wert von $\Delta$ (`opus-gegenlesung-4212.md` §1). Also ist $R_z$ nicht konstant, und $\Delta=1$. (PZ+) mit $\epsilon=0$ auf der (CS)-Scheibe gibt $13-q\le6$, also $q=7=\rho$.

**hergeleitet ($g=6$).** Die Restriktion $R_z\to(Z\otimes Y)^*$ hat Kern $G_z=R_z\cap(S_Z\otimes Y^*)$ und Bild der Dimension $\dim M_z(Z\otimes Y)=m+q$. Also $g=(m+l)-(m+q)=l-q=6$. Aus (CS) folgt $R_z=R^c+(R_z\cap(S\otimes Y^*))$, und wegen $S\subseteq S_Z$ gilt $R_z=R^c+G_z$. Das gilt bei $\dim S=1$ und bei $\dim S=2$.

**hergeleitet ((VZ) bei Nullschlupf).** (VZ) ist (VAR) auf dem Dualstern: $T_{v'}+tT_x=T_{v'+tx}$ hat über $F(t)$ Rang höchstens $\rho$, $T_{v'}$ hat Rang $q$, und $G_z\subseteq\ker T_{v'}$. Dann hat die Schurkomponente Rang höchstens $\rho-q$ (`opus-gegenlesung-4210-schlupf-eins.md` §3). Bei $q=\rho$ annulliert $r(x,-)$ für jedes $r\in G_z$ und jedes $x$ den Kern $N_v$, und zwar für jede generische Richtung $v\in Z$. Zwei unabhängige generische Richtungen geben $N_v\oplus N_w=Y_0$, Dimension $2(11-7)=8$. Also gilt $B_z\subseteq J_0=Y_0^\perp$ mit $\dim J_0=3$. Der Schluss ist wörtlich der aus Schlupf eins bei $m=10$, $l=10$, $q=6$. Dort ist er gegengelesen, ausdrücklich „für jedes $s$ und $\delta$“. Er benutzt weder $m$ noch $\delta$ noch $s$.

**hergeleitet (Konstanz und Widerspruch).** $G_z\subseteq(S_Z\otimes Y^*)\cap(X^*\otimes J_0)=S_Z\otimes J_0$. Beide Räume haben Dimension $2\cdot3=6$. Also $G_z=S_Z\otimes J_0$. $Y_0$ ist konstant ((SLICE)), also auch $J_0$, und $S_Z$ ist konstant. Damit ist $R_z=R^c+G_z$ konstant. Das widerspricht (SV) wie in der Ausgangslage. Die Rechnung stimmt für beide Profile. Bei Nr. 16 gäbe es einen zweiten Weg (Präzisierung 4).

## 3. Prüfpunkt 3: Nr. 12 und 13 bei $q=6$

**Erste Lücke: keine.**

**hergeleitet (Ausgangslage).** Nr. 12 $(7,11,16,0,4)$, Nr. 13 $(7,12,17,0,4)$: $\upsilon=1$, $j=0$. Der konstante Zweig scheitert an $4s=16>11$. Also $\Delta=1$. (PZ+) mit $\epsilon=0$ gibt $q\in\{6,7\}$. Bei $q=7$ ist $B_z\subseteq J_0$ wie in §2, also $\bar B_z=0$ konstant. Dann ist $D(v)=D^c(v)\cap B_z^\perp$ konstant, und FR-konstant gibt $16\le11$. Bei $q=6$: $\dim N_v=5$, $\dim Y_0=10$, $\dim J_0=2q-11=1$, $g=l-6\in\{5,6\}$.

**hergeleitet ($\dim S=1$).** In $S^\perp$ liegt eine konstante Dreierscheibe. Auf ihr gilt (CS-Z) mit Restriktionsgleichheit. (RH) bzw. FR-V mit $n'=3$ gibt $3\dim N^{(3)}_v\le11$, und $D(v)\subseteq N^{(3)}_v$ mit $\dim D(v)\ge4$ gibt $12\le11$. Widerspruch. Also $\dim S=2$ und $Z=S^\perp$.

**hergeleitet (nichtstabiler Zweig).** Wie in `opus-gegenlesung-4212.md` §2: $S=V_z$ ist konstant, und die ursprünglichen Zeilen des Ausnahmeblocks liegen in $G_z$. RP auf ihre rechten Pencils gibt $\dot b_t-b_tT\in J_c\subseteq B_z$. Daraus folgt $R_I\subseteq S\otimes J_c$, und $B_z$ ist die Summe des rechten Trägers von $G^c$ und $J_c$, also konstant. FR-proj gibt $16\le11$. Kein Schritt hängt von $m$ ab.

**hergeleitet (Trägerbilanz).** (ANN) gibt $D(v)\subseteq B_z^\perp$, für jedes $0\ne v\in Z$ über $F$ (Präzisierung 3). Mit $\dim D(v)\ge4$ und $\dim N_v=5$ ist $\dim\bar B_z|_{N_v}\le1$. Daraus folgen:
- $p\le2$, mit $Y_0=N_{v_1}\oplus N_{v_2}$;
- $b_*\le p+\dim(B_z\cap J_0)\le2+1=3$;
- $b_*\ge\lceil g/2\rceil=3$, wegen $G_z\subseteq S\otimes B_z$.

Also $b_*=3$, $p=2$ und $J_0\subseteq B_z$. Das stimmt mit 4211 §4.3 überein.

**hergeleitet (EXT bei $\dim T_z=1$).** Unter $Y_0^*=N_{v_1}^*\oplus N_{v_2}^*$ haben beide Projektionen von $\bar B_z$ Rang höchstens eins. Wegen $p=2$ haben beide Rang genau eins, mit Bildgeraden $\ell_1,\ell_2$, und $\bar B_z=\ell_1\oplus\ell_2$. Unter der Identifikation $N_v=v\otimes D_q$ ist die Auswertung an $v_1+v_2$ die Abbildung $(\phi_1,\phi_2)\mapsto\phi_1+\phi_2$. Sie hat Bild $\ell_1+\ell_2$ und nach der Trägerbilanz Rang höchstens eins. Also $\ell_1=\ell_2=:T_z$ und $\bar B_z=Z^*\otimes T_z$. Das ist die Begründung in 4211, ausgeschrieben.

**hergeleitet (Schnitt).** $D_q\cong N_{v_1}$ ist konstant. $T_z\subseteq D_q^*$ ist über $k(z)$ definiert, als Bild der Auswertung an der konstanten Richtung $v_1$. Ist $T_z$ konstant, so ist $\bar B_z$ konstant, und FR-proj gibt $16\le11$. Andernfalls ist $T_z\ne T_w$ für unabhängige Transzendente, denn Gleichheit legte die reduzierte Zeilenstufenform in $k(z)\cap k(w)=k$. Zwei verschiedene Geraden schneiden sich in null. Die Restriktion $B_z\cap B_w\to\bar B_z\cap\bar B_w=Z^*\otimes(T_z\cap T_w)=0$ hat Kern in $J_0$, also $\dim(B_z\cap B_w)\le1$. $G^c$ ist konstant und liegt deshalb in $G_z$ und $G_w$. Also $G^c\subseteq S\otimes(B_z\cap B_w)$ mit Dimension höchstens 2. Aber $\dim G^c\ge g-1\in\{4,5\}$. Widerspruch. Beide Profile fallen in beiden Zweigen.

## 4. Prüfpunkt 4: Nr. 4 und 11, $j=1$

**Erste Lücke: keine.**

**hergeleitet (Fallgrenze).** Nr. 4 $(5,10,14,1,5)$: $k_U=6$. Nr. 11 $(6,13,17,1,4)$: $k_U=7$. Nach SL hat $U_C$ Dimension $c'+1$, und die Quotientensterne $U/U_C\to L/C'$ sind generisch injektiv mit Eingabedimension $k_U-c'-1=\rho-c'$. Die zwei weiteren Bilder modulo dem ersten spannen $l-\rho$ Dimensionen, also $l-\rho\le2(\rho-c')$. Nr. 4: $5\le10-2c'$. Nr. 11: $7\le12-2c'$. In beiden Fällen $c'\in\{1,2\}$, denn $c'\ge1$ wegen $\delta=1$.

**hergeleitet ($c'=2$).** Nr. 4: $\dim U'=3$, $\dim L'=8$, $\dim L'/I'_1=5$. Nr. 11: $\dim U'=4$, $\dim L'=11$, $\dim L'/I'_1=7$. Die gestapelte Abbildung $u\mapsto(f'_2u,f'_3u)\bmod I'_1$ hat Rang mindestens $\max(r_2,r_3)\ge\lceil(l-\rho)/2\rceil$, mit $r_2+r_3\ge l-\rho$. Das sind 3 bzw. 4, also jeweils $\dim U'$. Die Abbildung ist injektiv. Für $(v_1,v_2,v_3)\in\ker\mathcal H'$ geben die zweite und dritte Komponente modulo $I'_1$ $f'_3v_3,f'_2v_3\in I'_1$, also $v_3=0$. Dann $f'_1v_1=f'_1v_2=0$ und $v_1=v_2=0$. Also $\ker\mathcal H'=0$. $\mathcal H'$ ist wohldefiniert, weil $f_x(U_C)\subseteq C'$ für alle $x$. Das Tupel $(G_3,-G_2,G_1)(y)$, $y\in D$, liegt in $\ker\mathcal H$. Modulo $U_C^3$ liegt es in $\ker\mathcal H'=0$. Also $\sum_iG_i(D)\subseteq U_C$ und $p_*\le3$. (P5) verlangt $p_*\ge5$, und $s=5$ bzw. $4\ge2$. Widerspruch. Das ist dieselbe Rechnung wie bei 4212 Nr. 4, nur mit den Dimensionen 3 und 4 statt 4.

**hergeleitet ($c'=1$).** $U_C=V_0^*\otimes C$ hat Dimension 2. In einer Basis mit $x_3=w_0$ ist $\mathcal H|_{U_C^3}=(f_2v_1,-f_1v_1,-f_1v_2-f_2v_3)$ mit unabhängigen $f_1,f_2$ auf $U_C$. Das Bild ist $C^3$. Also $\operatorname{rk}\mathcal H'=h-3$, $\dim U'=\rho-1$, $\kappa=3\rho-h=1$. $f_x^{-1}(C)=U_C$ generisch, denn beide Seiten haben Dimension $j+1=2$. (R3) ist exakt: Nr. 4 $3\le d_{\rm pair}\le3$, Nr. 11 $4\le d_{\rm pair}\le4$. Damit $d_M=19+\rho$, $c=1$, $n=8$ bzw. 7, $\dim(E_1\cap B)=s+2=n-1$. (KQ) gibt $\dim E_2\ge n-1$, (W2) gibt $\dim E_2\le n-2$. Widerspruch (Präzisierung 6 zur Basiswahl).

## 5. Prüfpunkt 5: $\delta=2$, Nr. 6 und 7

**Erste Lücke: keine.**

**hergeleitet (Zustand).** Nr. 6 $(5,11,15,2,2)$, Nr. 7 $(5,11,15,2,3)$: $k_U=9$ bzw. 8, $j=4$ bzw. 3, $\upsilon=2$, $\lambda=2$. $l=11>5\rho-18=7$, also $\Delta=2$, $\gamma=0$, $\epsilon=2$, $\eta_1=\eta_2=0$, $q=5$. $P\ne\mathcal K$, denn $\lambda=2$. Das zweite Budget ist also nicht trivial. 4211 benutzt es in (DM).

**hergeleitet (Bildebene).** Die Schurkomplemente von $f_1+tf_i$ geben in jeder Charakteristik den Nullblock unten rechts, $C'_iB'_i=0$ und $C'_iA'_iB'_i=0$. $T=B'_2(N)+B'_3(N)$ hat Dimension $\delta=2$, und $(B'_2,B'_3)$ ist auf $N$ injektiv. Der B-Block einer Richtung hängt linear von ihr ab und ändert sich nicht bei Addition von $x_1$, denn $f_1|_N=0$. Hätten alle Richtungen B-Blöcke vom Rang höchstens eins, gäbe es nach dem Rang-eins-Lemma eine gemeinsame Bildgerade (gegen $\dim T=2$) oder einen gemeinsamen Kern der Kodimension höchstens eins in $N$ (gegen die Injektivität, schon bei $j\ge2$). Also haben bei generischer Wahl von $x_2,x_3$ beide B-Blöcke Bild $T$. Aus $C'_iB'_i=0$ folgt $T\subseteq\ker C'_i$ und $\operatorname{rk}C'_i\le5-2=3$. Modulo $I$ ist das Bild von $f_i$ gleich $\operatorname{im}C'_i$. Die drei Sternbilder spannen $L$, also $\operatorname{im}C'_2+\operatorname{im}C'_3=L_0$ mit $\dim L_0=11-5=6$. Also haben beide Rang 3, die Summe ist direkt, und $\ker C'_i=T$. Aus $C'_iA'_iB'_i=0$ folgt $A'_iT\subseteq T$. Mit $U_C=T\oplus N$ ist $f_x(U_C)\subseteq C=T\oplus0$ für alle $x$, mit Gleichheit für generisches $x$. Wegen $\dim f_x^{-1}(C)=j+2=\dim U_C$ ist $f_x^{-1}(C)=U_C$ generisch. Alle Zahlen stimmen: Rangblock 5, C-Blöcke vom Rang 3, $\dim U'=\rho-2=3$, $\dim L'=9$.

**hergeleitet ($\ker\mathcal H'=0$, $C^3\subseteq\operatorname{im}\mathcal H$).** Drei Bilder der Dimension höchstens 3 spannen $L'$ (Dimension 9). Also sind alle drei Quotientensterne injektiv und ihre Bilder direkt. Aus der ersten Komponente von $\mathcal H'$ folgt $v_1=v_2=0$, aus der zweiten $v_3=0$. Also $\operatorname{rk}\mathcal H'=9$. Die Projektion $\operatorname{im}\mathcal H\to\operatorname{im}\mathcal H'$ ist surjektiv mit Kern $\operatorname{im}\mathcal H\cap C^3$. Der Kern hat Dimension $15-9=6=\dim C^3$, also $C^3\subseteq\operatorname{im}\mathcal H$. $\dim(I_1+I_2)=2+3+3=8$, $d_{\rm pair}=3$.

**hergeleitet ((DM), $c=2$).** Aus $C^3\subseteq\operatorname{im}\mathcal H=\ker\Theta$ liegt jeder Lift von $C$ in $E_0$. Das Urbild von $C$ in $P$ hat Dimension 13, also $c\ge2$. $d_M=\dim D^\vee+\lambda+(l-\dim(I_1+I_2))=20+2+3=25$. (PW) und (UP) sind für beliebiges $c$ hergeleitet: $29+3c\le25+6+2c$, also $c\le2$. Damit $c=2$, $z_M=10$, $\dim E_0=13$ und $E_0/B=C$. Für generische Paare gilt $\dim(I_x+I_w)=8$: Das ist offen, bei $(x_1,x_2)$ erreicht und durch $5+5-2$ beschränkt. Also $E_1=Z_x$ mit Dimension 10. $E_1\cap B$ ist das Urbild von $U_C$, mit Dimension $s+j+2=11-5+2=8$. $E_0=B+E_1$ ($11+10-8=13$), $E_0/E_1\cong U'$ (Dimension 3), $P/E_0\cong L'$ ($22-13=9$), und die Multiplikationen sind die $f'_i$.

**hergeleitet ((INV), Blocklemma).** Für $t\in E_1$ ist $q_iq_kt\in P$, weil $q_it\in E_0=(P:A)$. Das Tupel $([q_it])_i$ in $E_0/E_1$ ist kommutierend. Wegen $\ker\mathcal H'=0$ ist es null, also $AE_1\subseteq E_1$. Das Blocklemma ist richtig. Ein $a_0\in A$ trennt die Punktklassen, die Projektoren sind Polynome in $a_0$ und erhalten $E_1$. Drei unabhängige klassengestützte Vektoren spannen einen Raum, der $B$ nichttrivial trifft, weil $\dim E_1-\dim(E_1\cap B)=2$. Ein $0\ne b$ im Schnitt hat Träger in höchstens drei Klassen. Dort hat $A$ Rang höchstens 3, also gibt es $0\ne a\in A$ mit $ab=0$, gegen (SN) auf $A\times B$. Kürzer geht es mit (W) (Präzisierung 8).

## 6. Prüfpunkt 6: übrige Profile, nur Zahlen

**Erste Lücke: keine; alle Zahlen stimmen.**

**hergeleitet (Schlupf 0, Nr. 17–24).** Bei $\upsilon=0$ ist $R_z$ konstant.

| Nr. | Profil | $4s\le11$? | $3m-l$ | $3(\rho-\delta)$ | Ausschluss |
|---:|---|---|---:|---:|---|
| 17 | (7,13,19,1,2) | ja (8) | 20 | 18 | (SV) |
| 18 | (7,13,19,1,3) | nein (12) | 20 | 18 | (FR) und (SV) |
| 19 | (7,13,19,2,0) | ja (0) | 20 | 15 | (SV) |
| 20 | (7,13,19,2,1) | ja (4) | 20 | 15 | (SV) |
| 21 | (7,13,19,2,2) | ja (8) | 20 | 15 | (SV) |
| 22 | (7,13,19,2,3) | nein (12) | 20 | 15 | (FR) und (SV) |
| 23 | (8,12,18,0,3) | nein (12) | 21 | 24 | (FR) |
| 24 | (8,13,19,0,3) | nein (12) | 20 | 24 | (FR) |

Die Zuordnung in 4211 §2 und §3 stimmt.

**hergeleitet (Nr. 1–3, 5, 10).**

| Nr. | Profil | $j$ | $q$ | $\kappa$ | (R3) | $d_M$ | $c$ | $n$ | Kette ab $E_0$ | Ende |
|---:|---|---:|---|---:|---|---:|---:|---:|---|---|
| 1 | (4,6,10,1,5) | 2 | 4 | 2 | $1\le\cdot\le1$ | 23 | 1 | 9 | 12, 9, 7, 5, 3 | K7: $A^2b=E_2$ auf $E_4\cap B$ (Dim. 2), Koordinate |
| 2 | (5,9,13,1,4) | 2 | 4–5 | 2 | $2\le\cdot\le2$ | 24 | 1 | 8 | 12, 8, 6, 4, 2 | K7: $7>\dim E_2=6$ |
| 3 | (5,10,14,1,4) | 2 | 4–5 | 1 | $3\le\cdot\le3$ | 24 | 1 | 8 | 12, 8 | (KQ) 7 > (W2) 6 |
| 5 | (5,11,15,1,4) | 2 | 5 | 0 | $3\le\cdot\le4$ | – | – | – | – | $\sum G_i(D)\subseteq U_C$, $3<5$ (P5) |
| 10 | (6,13,17,1,3) | 2 | 4–6 | 1 | $4\le\cdot\le4$ | 25 | 1 | 7 | 12, 7 | (KQ) 6 > (W2) 5 |

Alle Werte stimmen mit 4211 §2 und §5.3 überein. Bei Nr. 5 ist (R3) nicht exakt. 4211 umgeht das richtig über $\kappa=0$ und (P5), ohne Gleichheit in (R3) anzunehmen. (W2) wird nur bei $\dim E_{i+1}\ge2$ angewandt. Der kleinste Wert ist $\dim E_4=2$ bei Nr. 2. Bei allen zehn Schlupf-2-Profilen gilt $l>5\rho-22$, bei allen außer Nr. 9 auch $l>5\rho-18$. Die Bilanz $r-\dim A\mathcal K=m+l-2$ ist überall erfüllt.

**hergeleitet (Restliste).** `hk_teilraum.py` habe ich an meinem Lesestand neu laufen lassen (`python3 -I`). Die Ausgabe ist zeichengleich mit `ausgabe.txt`. Unter m = 11 stehen genau die 24 Fünftupel aus 4211 §2, in derselben Reihenfolge. Die Vollständigkeit der zugrunde liegenden Familienzählung habe ich nicht erneut hergeleitet.

## 7. Nachrechnung

**hergeleitet.** Ein Rechenblock, Python 3, nur Ganzzahlarithmetik, Laufzeit unter einer Sekunde, dazu der Neulauf von `hk_teilraum.py`. Das Skript steht im Anhang. Für jedes der 24 Profile rechnet es:
- $k_U$, $j$, $\upsilon$, $\lambda$ und die Zustände $(\Delta,\gamma,\epsilon)$ mit den zulässigen $q$ nach (PZ+) und Lemma 2;
- bei $\upsilon\le1$ die Tests $4s\le11$ und $3m-l\le3(\rho-\delta)$;
- bei $\upsilon=1$ je $q$ die Zahlen von (VZ) bzw. der Trägerbilanz, des Schnitts und der Dreierscheibe;
- bei $\upsilon=2$ die Sättigung, und bei $\delta=1$ (R3), $\kappa$, (DM), (PW) mit (UP), die Kette und den Endschritt, bei $j=1$ beide Kernlinienfälle;
- bei $\delta=2$ die Blockzahlen, $h-9$, $\dim(I_1+I_2)$, $d_M$, $c$, $z_M$, $\dim E_0$, $\dim E_1$, $\dim(E_1\cap B)$ und die Probe mit (W).

```text
Nr  1 (4, 6, 10, 1, 5) kU=6 j=2 ups=2 lam=7 states=[((2, 0, 2), [4])]
      l>5rho-22: True ; l>5rho-18 (gamma=0): True
      R3: 1<=dpair<=1 kappa=2 dM=23 c=[1] n=9 chain=[12, 9, 7, 5, 3] -> K7 forces A^2b=E2 on dim-2 E4^B; coordinate
Nr  2 (5, 9, 13, 1, 4) kU=7 j=2 ups=2 lam=4 states=[((2, 0, 2), [4, 5])]
      l>5rho-22: True ; l>5rho-18 (gamma=0): True
      R3: 2<=dpair<=2 kappa=2 dM=24 c=[1] n=8 chain=[12, 8, 6, 4, 2] -> K7: 7 > dim E2 = 6 (E4^B=1)
Nr  3 (5, 10, 14, 1, 4) kU=7 j=2 ups=2 lam=3 states=[((2, 0, 2), [4, 5])]
      l>5rho-22: True ; l>5rho-18 (gamma=0): True
      R3: 3<=dpair<=3 kappa=1 dM=24 c=[1] n=8 chain=[12, 8] -> KQ 7 > W2 6
Nr  4 (5, 10, 14, 1, 5) kU=6 j=1 ups=2 lam=3 states=[((2, 0, 2), [4, 5])]
      l>5rho-22: True ; l>5rho-18 (gamma=0): True
      R3: 3<=dpair<=3 kappa=1
      SL: c' in [1, 2]
      c'=1: dM=24 n=8 E1^B=7=s+2 ; KQ 7 > W2 6
      c'=2: dim U'=3 dim L'=8 dim L'/I'1=5 stacked>=3 -> injective: True ; p*<=3<5
Nr  5 (5, 11, 15, 1, 4) kU=7 j=2 ups=2 lam=2 states=[((2, 0, 2), [5])]
      l>5rho-22: True ; l>5rho-18 (gamma=0): True
      R3: 3<=dpair<=4 kappa=0 ; kappa=0 -> sum G_i(D) in U_C (dim 3) vs P5>=5
Nr  6 (5, 11, 15, 2, 2) kU=9 j=4 ups=2 lam=2 states=[((2, 0, 2), [5])]
      l>5rho-22: True ; l>5rho-18 (gamma=0): True
      delta=2: rank block 5, C-blocks rank 3, dimU'=3 dimL'=9, h-9=6, I1+I2=8 dpair=3 dM=25 c=[2] zM=10 E0=13 E1=10 E1^B=8 ; (W) 11>10
Nr  7 (5, 11, 15, 2, 3) kU=8 j=3 ups=2 lam=2 states=[((2, 0, 2), [5])]
      l>5rho-22: True ; l>5rho-18 (gamma=0): True
      delta=2: rank block 5, C-blocks rank 3, dimU'=3 dimL'=9, h-9=6, I1+I2=8 dpair=3 dM=25 c=[2] zM=10 E0=13 E1=10 E1^B=8 ; (W) 11>10
Nr  8 (6, 8, 13, 0, 5) kU=6 j=0 ups=1 lam=5 states=[((0, 0, 0), [6]), ((1, 0, 0), [6]), ((1, 1, 0), [6])]
      const: 4s=20<=11? False ; SV 3m-l=25 <= 3(rho-d)=18? False
      q=6=rho: VZ -> Bz in J0 (dim 1); g=2, dim S_Z x J0=2 ; Nullverlust 4s=20
Nr  9 (6, 12, 16, 1, 3) kU=8 j=2 ups=2 lam=1 states=[((2, 0, 1), [6]), ((2, 0, 2), [4, 5, 6]), ((2, 1, 1), [6])]
      l>5rho-22: True ; l>5rho-18 (gamma=0): False
      R3: 3<=dpair<=3 kappa=2 dM=25 c=[1] n=7 chain=[12, 7, 5, 3] -> K7 forces A^2b=E1 (dim 7) on dim-2 E3^B; coordinate
Nr 10 (6, 13, 17, 1, 3) kU=8 j=2 ups=2 lam=0 states=[((2, 0, 2), [4, 5, 6])]
      l>5rho-22: True ; l>5rho-18 (gamma=0): True
      R3: 4<=dpair<=4 kappa=1 dM=25 c=[1] n=7 chain=[12, 7] -> KQ 6 > W2 5
Nr 11 (6, 13, 17, 1, 4) kU=7 j=1 ups=2 lam=0 states=[((2, 0, 2), [4, 5, 6])]
      l>5rho-22: True ; l>5rho-18 (gamma=0): True
      R3: 4<=dpair<=4 kappa=1
      SL: c' in [1, 2]
      c'=1: dM=25 n=7 E1^B=6=s+2 ; KQ 6 > W2 5
      c'=2: dim U'=4 dim L'=11 dim L'/I'1=7 stacked>=4 -> injective: True ; p*<=3<5
Nr 12 (7, 11, 16, 0, 4) kU=7 j=0 ups=1 lam=2 states=[((0, 0, 0), [6, 7]), ((1, 0, 0), [6, 7]), ((1, 1, 0), [6, 7])]
      const: 4s=16<=11? False ; SV 3m-l=22 <= 3(rho-d)=21? False
      q=6: g=5 d=1 dimJ0=1  3<=b*<=3 ; dim(Bz^Bw)<=1 ; g-1=4 > 2*1 ? True ; 3-slice 3s=12<=11? False
      q=7=rho: VZ -> Bz in J0 (dim 3); g=4, dim S_Z x J0=6 ; Nullverlust 4s=16
Nr 13 (7, 12, 17, 0, 4) kU=7 j=0 ups=1 lam=1 states=[((0, 0, 0), [6, 7]), ((1, 0, 0), [6, 7]), ((1, 1, 0), [6, 7])]
      const: 4s=16<=11? False ; SV 3m-l=21 <= 3(rho-d)=21? True
      q=6: g=6 d=1 dimJ0=1  3<=b*<=3 ; dim(Bz^Bw)<=1 ; g-1=5 > 2*1 ? True ; 3-slice 3s=12<=11? False
      q=7=rho: VZ -> Bz in J0 (dim 3); g=5, dim S_Z x J0=6 ; Nullverlust 4s=16
Nr 14 (7, 13, 18, 0, 4) kU=7 j=0 ups=1 lam=0 states=[((0, 0, 0), [7]), ((1, 0, 0), [7]), ((1, 1, 0), [7])]
      const: 4s=16<=11? False ; SV 3m-l=20 <= 3(rho-d)=21? True
      q=7=rho: VZ -> Bz in J0 (dim 3); g=6, dim S_Z x J0=6 ; Nullverlust 4s=16
Nr 15 (7, 13, 18, 1, 2) kU=9 j=2 ups=1 lam=0 states=[((0, 0, 0), [7]), ((1, 0, 0), [7]), ((1, 1, 0), [7])]
      const: 4s=8<=11? True ; SV 3m-l=20 <= 3(rho-d)=18? False
      q=7=rho: VZ -> Bz in J0 (dim 3); g=6, dim S_Z x J0=6 ; Nullverlust 4s=8
Nr 16 (7, 13, 18, 1, 3) kU=8 j=1 ups=1 lam=0 states=[((0, 0, 0), [7]), ((1, 0, 0), [7]), ((1, 1, 0), [7])]
      const: 4s=12<=11? False ; SV 3m-l=20 <= 3(rho-d)=18? False
      q=7=rho: VZ -> Bz in J0 (dim 3); g=6, dim S_Z x J0=6 ; Nullverlust 4s=12
Nr 17 (7, 13, 19, 1, 2) kU=9 j=2 ups=0 lam=0 states=[((0, 0, 0), [7])]
      const: 4s=8<=11? True ; SV 3m-l=20 <= 3(rho-d)=18? False
Nr 18 (7, 13, 19, 1, 3) kU=8 j=1 ups=0 lam=0 states=[((0, 0, 0), [7])]
      const: 4s=12<=11? False ; SV 3m-l=20 <= 3(rho-d)=18? False
Nr 19 (7, 13, 19, 2, 0) kU=11 j=4 ups=0 lam=0 states=[((0, 0, 0), [7])]
      const: 4s=0<=11? True ; SV 3m-l=20 <= 3(rho-d)=15? False
Nr 20 (7, 13, 19, 2, 1) kU=10 j=3 ups=0 lam=0 states=[((0, 0, 0), [7])]
      const: 4s=4<=11? True ; SV 3m-l=20 <= 3(rho-d)=15? False
Nr 21 (7, 13, 19, 2, 2) kU=9 j=2 ups=0 lam=0 states=[((0, 0, 0), [7])]
      const: 4s=8<=11? True ; SV 3m-l=20 <= 3(rho-d)=15? False
Nr 22 (7, 13, 19, 2, 3) kU=8 j=1 ups=0 lam=0 states=[((0, 0, 0), [7])]
      const: 4s=12<=11? False ; SV 3m-l=20 <= 3(rho-d)=15? False
Nr 23 (8, 12, 18, 0, 3) kU=8 j=0 ups=0 lam=1 states=[((0, 0, 0), [6, 7, 8])]
      const: 4s=12<=11? False ; SV 3m-l=21 <= 3(rho-d)=24? True
Nr 24 (8, 13, 19, 0, 3) kU=8 j=0 ups=0 lam=0 states=[((0, 0, 0), [6, 7, 8])]
      const: 4s=12<=11? False ; SV 3m-l=20 <= 3(rho-d)=24? True
```

**hergeleitet.** Alle Werte stimmen mit 4211 überein. Zwei Zeilen zeigen mehr als 4211 benutzt: Bei Nr. 8 gilt auch $g=2=\dim(S_Z\otimes J_0)$, und bei Nr. 16 gibt schon der Nullverlust $4s=12>11$ einen Widerspruch (Präzisierung 4). Bei Nr. 13 und 14 schließt (SV) den konstanten Zweig nicht aus ($21\le21$, $20\le21$). 4211 benutzt dort richtig (FR).

## 8. Übernommene Eingänge, nicht erneut hergeleitet

**übernommen (Quellen wie angegeben).**
- Normalform, (B4), (SN) auf $A\times B$ über $F=k(z)$, keine Nullterme bei minimaler Länge (Familie §1 und die dort genannten Vorarbeiten).
- Die Untergrenze $6m+2=68$ für $m=11$ über jedem Körper (Familie §1, G1).
- (ZB), (SB), (RH), (PZ+), (BLOCK), Lemma 2, (KON) in m-Form (Familie §§2–3; Familien-Gegenlesung).
- (CS) bzw. (CS-Z), FR-V, (VAR), (VZ) (Schlupf eins §§2–3 und Gegenlesung); RP, (SLICE), (DC), FR-proj, (ANN), EXT (Rho7 §§2–3.1); (SV) in m-Form (`opus-gegenlesung-4212.md` §1). Die Beweise habe ich an den genannten Stellen gelesen und auf Abhängigkeit von $m$ geprüft.
- (P5): Mehrkernschranke aus (I1), (P7) und Verkürzung (`opus-gegenlesung-4215.md`).
- Aus Rest6 (gegengelesen in `opus-gegenlesung-4210-rest6.md`): KL, SL, (R3), (KQ), (W), (W2), K7, die offene Menge $\Omega$.
- Der lineare Kneser-Satz, Mirandola–Zémor Theorem 3.3 (über K7, nur bei Nr. 1, 2 und 9).
- Die Restliste: Familien-Gegenlesung §9 für m = 11 (32 Fünftupel) und der HK-Teilraumfilter (32 → 24). Die Ausgabe habe ich reproduziert, die Vollständigkeit der Zählung nicht neu hergeleitet.

**offen.** Eine unbedingte Aussage über $R_K(\langle4,2,11\rangle)$ folgt aus dieser Lesung nicht. Sie hängt an den Eingängen oben, vor allem an der Vollständigkeit der Restliste und an G1. Über die Familienschwelle (4211 §7, letzter Absatz) urteile ich nicht.

## 9. Präzisierungen (keine Reparatur nötig)

**hergeleitet.**
1. **§2, Reichweite des Zustands bei Nr. 9.** 4211 stützt $\Delta=2$ auf $l>5\rho-22$. Dazuschreiben: (PZ+) gilt für jede konstante Zweierscheibe, und Lemma 2 gibt bei $\Delta\le1$ eine Scheibe mit $\epsilon=0$, die $l\le5\rho-22$ verlangen würde. $\Delta=2$ und $\eta_1=\eta_2=0$ sind also Aussagen über die Zerlegung. Nur $\gamma$ bleibt offen, und $\gamma$ wird danach nicht mehr gebraucht.
2. **§5.1, SAT.** „Der Kern ist mindestens im H“ heißt $\operatorname{im}\mathcal H\subseteq\ker\Theta$. Gleichheit folgt aus $\eta_1=0$ über die Dimension $h$. Die zweite Sättigung ist die Bijektivität einer Surjektion zwischen Räumen der Dimension $4\lambda$. So, mit der Bilanz aus §1 oben, ist sofort sichtbar, dass $\gamma$ nicht eingeht.
3. **§4.3, $\dim D(v)\ge4$ für alle $v$.** Die Trägerbilanz „auf jeder Richtung“ und die Auswertung an $v_1+v_2$ in EXT brauchen die Schranke für jede Richtung über $F$, nicht nur für generische. Sie gilt, weil $\dim D(v)=\dim\ker\Phi_v$ oberhalbstetig ist. 4211 §4.1 sagt das. Bei EXT sollte der Verweis stehen.
4. **§4.1, Nr. 16 und Nr. 8.** Bei Nr. 16 ($s=3$) genügt schon der Nullverlust: $B_z\subseteq J_0$ macht $\bar B_z=0$ konstant, und FR-konstant gibt $12\le11$. Der Satz „der Rückkehrschluss allein genügt bei s=2 nicht“ betrifft also nur Nr. 15. Bei Nr. 8 ist umgekehrt auch $G_z=S_Z\otimes J_0$ erzwungen ($g=2$). Beide Wege sind richtig.
5. **§4.1, Herkunft von $g=l-q$.** Ausschreiben: $G_z$ ist der Kern der Restriktion $R_z\to(Z\otimes Y)^*$, deren Bild die Dimension $m+q$ hat. Weiter $Y_0=N_v\oplus N_w$ für zwei unabhängige generische $v,w\in Z$. (VZ) wird an beiden angewandt.
6. **§5.4, Basis im Geradenfall.** $C^3\subseteq\operatorname{im}\mathcal H$ sieht man in der Basis mit $x_3=w_0$. (R3) und (DM) brauchen eine generische Basis bzw. ein Paar aus $\Omega$. Das verträgt sich: $\kappa=\dim\ker\mathcal H'$ ist der Lösungsraum der Kopplung und hängt nicht von der Basis ab, und (R3) braucht nur ein generisches $x_1$. Wie Präzisierung 8 in `opus-gegenlesung-4212.md`.
7. **§5.4, $c'=2$, gestapelter Rang.** „Schon ein generischer Paarverlust ist mindestens dieser Wert“ setzt gleiche Ränge $r_2=r_3$ voraus. Das ist richtig für generische $x_2,x_3$. Man braucht es aber nicht: Der gestapelte Rang ist mindestens $\max(r_2,r_3)\ge\lceil(l-\rho)/2\rceil$ für jede Basis mit generischem $x_1$.
8. **§6.3, kürzerer Endschritt.** Nach (INV) genügt (W): $\dim A(E_1\cap B)\ge8+3=11>10=\dim E_1\supseteq A(E_1\cap B)$. Das Blocklemma ist richtig, aber nicht nötig. Beide Wege brauchen (SN) nur auf $A\times B$. Wie Präzisierung 9 in `opus-gegenlesung-4212.md`.
9. **§6.1, $j\ge3$.** Für die Wahl der Ergänzungsrichtungen genügt $j\ge2$: Ein gemeinsamer Kern der Kodimension höchstens eins in $N$ ist dann schon nichtnull. Die Profile haben $j=4$ und 3. Der Schluss bleibt gleich.
10. **§5.3, Nr. 9, Abbruch.** Der Grund, nicht bis $E_4$ zu gehen, ist genau: $\dim E_3=3$, ein weiterer Schritt gäbe höchstens $\dim E_4\ge1$, und (W2) verlangt $d\ge2$. Der Endschritt braucht $E_4$ nicht, weil $E_1$ schon Dimension 7 hat.

## Anhang: Skript

Aufruf: `python3 -I n2m_4211.py`.

```python
# Integer bookkeeping for chatgpt-4211-rest.md (m = 11, length 68).
from math import ceil
M = 11; R = 6 * M + 2
P = [(4,6,10,1,5),(5,9,13,1,4),(5,10,14,1,4),(5,10,14,1,5),(5,11,15,1,4),(5,11,15,2,2),
     (5,11,15,2,3),(6,8,13,0,5),(6,12,16,1,3),(6,13,17,1,3),(6,13,17,1,4),(7,11,16,0,4),
     (7,12,17,0,4),(7,13,18,0,4),(7,13,18,1,2),(7,13,18,1,3),(7,13,19,1,2),(7,13,19,1,3),
     (7,13,19,2,0),(7,13,19,2,1),(7,13,19,2,2),(7,13,19,2,3),(8,12,18,0,3),(8,13,19,0,3)]

def states(m, rho, l, h):
    ups = l + 6 - h; out = []
    for D in range(ups + 1):
        for g in range(D + 1):
            for e in ([0] if D <= 1 else range(D - g + 1)):
                qs = [q for q in range(rho + 1) if q + e >= ceil(m / 2) and 0 <= l - q <= 4*rho - 2*m + 4*e]
                if qs: out.append(((D, g, e), qs))
    return out

def chain(n, kappa):
    E = [M + 1, n]; E2 = n - kappa
    if E2 > n - 2: return E, "KQ %d > W2 %d" % (E2, n - 2)
    E.append(E2); E3 = E2 - 2; assert E3 >= 2; E.append(E3)
    if E2 == 5 and n == 7:      # Nr. 9: stop at E3, target E1
        assert E3 - 1 == 2
        return E, "K7 forces A^2b=E1 (dim 7) on dim-2 E3^B; coordinate"
    assert E[1] - E[2] == 2
    E4 = E3 - 2; assert E4 >= 2; E.append(E4); B4 = E4 - 1
    if E2 < 7: return E, "K7: 7 > dim E2 = %d (E4^B=%d)" % (E2, B4)
    assert E2 == 7 and B4 >= 2
    return E, "K7 forces A^2b=E2 on dim-%d E4^B; coordinate" % B4

for nr, (rho, l, h, dl, s) in enumerate(P, 1):
    m = M; kU = m - s; j = kU - rho; ups = l + 6 - h; lam = m + 2 - l
    st = states(m, rho, l, h)
    print("Nr %2d %s kU=%d j=%d ups=%d lam=%d states=%s" % (nr, (rho,l,h,dl,s), kU, j, ups, lam, st))
    if ups <= 1:
        print("      const: 4s=%d<=11? %s ; SV 3m-l=%d <= 3(rho-d)=%d? %s" % (4*s, 4*s <= m, 3*m-l, 3*(rho-dl), 3*m-l <= 3*(rho-dl)))
    if ups == 1:
        for q in sorted({q for (_, qs) in st for q in qs}):
            g = l - q; J0 = 2*q - m; dq = m - q
            if q == rho:
                print("      q=%d=rho: VZ -> Bz in J0 (dim %d); g=%d, dim S_Z x J0=%d ; Nullverlust 4s=%d" % (q, J0, g, 2*J0, 4*s))
            else:
                d = dq - s; pmax = 2*d; bmax = pmax + J0; bmin = ceil(g/2); inter = J0 + 2*(d-1)
                print("      q=%d: g=%d d=%d dimJ0=%d  %d<=b*<=%d ; dim(Bz^Bw)<=%d ; g-1=%d > 2*%d ? %s ; 3-slice 3s=%d<=11? %s"
                      % (q, g, d, J0, bmin, bmax, inter, g-1, inter, g-1 > 2*inter, 3*s, 3*s <= m))
    if ups == 2:
        assert l > 5*rho - 2*m                       # Delta = 2, eta = 0
        print("      l>5rho-22: %s ; l>5rho-18 (gamma=0): %s" % (l > 5*rho-22, l > 5*rho-18))
        dimDv = m + l - 2; dimAK = (m + l) + (3*l - h) + 4*lam; assert R - dimAK == dimDv
    if dl == 1 and ups == 2:
        kappa = 3*rho - h; lo = ceil((l - rho)/2); up = h - 3 - 2*(rho - 1)
        line = "      R3: %d<=dpair<=%d kappa=%d" % (lo, up, kappa)
        if j == 2 and lo == up:
            dM = dimDv + lam + (l - rho - lo); n = m + 2 - rho
            cs = [c for c in range(1, 9) if dM + (m - rho + 2*c) >= 3*m - 4 + 3*c]
            assert cs == [1] and dM == 19 + rho
            E, v = chain(n, kappa); line += " dM=%d c=%s n=%d chain=%s -> %s" % (dM, cs, n, E, v)
        if j == 2 and lo < up:
            line += " ; kappa=0 -> sum G_i(D) in U_C (dim 3) vs P5>=5" if kappa == 0 else " ?"
        print(line)
        if j == 1:
            cps = [c for c in range(1, 9) if l - rho <= 2*(kU - c - 1)]
            print("      SL: c' in %s" % cps)
            dM = dimDv + lam + (l - rho - lo); n = m + 2 - rho
            assert lo == up and kU - 2 == rho - 1 and dM == 19 + rho
            print("      c'=1: dM=%d n=%d E1^B=%d=s+2 ; %s" % (dM, n, n - 1, chain(n, kappa)[1]))
            assert s + 2 == n - 1
            dU, dL = kU - 3, l - 2
            print("      c'=2: dim U'=%d dim L'=%d dim L'/I'1=%d stacked>=%d -> injective: %s ; p*<=3<5"
                  % (dU, dL, dL - dU, ceil((dL - dU)/2), ceil((dL - dU)/2) >= dU))
    if dl == 2 and ups == 2:
        T = 2; dU1 = kU - j - T; dL1 = l - T; dL0 = l - rho
        assert dU1 == rho - T and dL0 == 2*(rho - T) and 3*dU1 == dL1
        capC3 = h - 3*dU1; assert capC3 == 3*T
        sumI = T + 2*dU1; dpair = sumI - rho
        dM = dimDv + lam + (l - sumI)
        cs = [c for c in range(T, 9) if dM + (m - rho + 2*c) >= 3*m - 4 + 3*c]
        c = cs[-1]; zM = 3*m - 4 + 3*c - dM
        E0 = m + c; E1 = m - rho + 2*c; E1B = m - rho + T
        print("      delta=2: rank block %d, C-blocks rank %d, dimU'=%d dimL'=%d, h-9=%d, I1+I2=%d dpair=%d dM=%d c=%s zM=%d E0=%d E1=%d E1^B=%d ; (W) %d>%d"
              % (rho, rho - T, dU1, dL1, capC3, sumI, dpair, dM, cs, zM, E0, E1, E1B, E1B + 3, E1))
        assert cs == [2] and zM == E1 == 10 and E0 - E1 == dU1 and (m + l) - E0 == dL1
```

## Verbrauch

Ein Rechenblock unter einer Minute (dieses Skript und ein Neulauf von `hk_teilraum.py`). Keine Subagenten, keine Fremdmodell-Anfragen, kein Lean.
