Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung „⟨4,2,12⟩ bei Länge 74: die 13 Restprofile“

Auftrag: `erkundung/n2n/auftrag-opus-gegenlesung-4212.md`. Gegenstand: `erkundung/n2n/chatgpt-4212-rest.md` (im Folgenden „4212“).

## 0. Urteil

**Gesamturteil: trägt.** In keinem der fünf Prüfpunkte habe ich eine Lücke gefunden, die einen Schluss kippt. Eine Reparatur ist nicht nötig. Relativ zu den Eingängen in §7 gilt: Keines der 13 Fünftupel der Restliste für m = 12 ist Profil einer Zerlegung von ⟨4,2,12⟩ der Länge 74, über jedem Körper. Mit der übernommenen Restliste und der übernommenen Untergrenze $6m+2=74$ folgt $R_K(\langle4,2,12\rangle)\ge75$.

| Prüfpunkt | Gegenstand in 4212 | Erste Lücke |
|---|---|---|
| 1 | §2, Nr. 12 und 13: $3m-l\le3(\rho-\delta)$ in m-Form | keine |
| 2 | §3, Nr. 8 und 10: (CS), $Z_3$, FR-konstant, RP, (TR12), EXT, $B_z\cap B_w$ | keine |
| 3 | §4.1 Nr. 5 ($\kappa=0$, (P5)) und §4.4 Nr. 4 (zwei Kernlinienfälle) | keine |
| 4 | §5, Nr. 6 und 7: Bildebene, $\ker\mathcal H'=0$, $c=2$, $E_1$, (INV), Blocklemma | keine |
| 5 | Nr. 1–3: Zahlen | keine; alle Zahlen stimmen |

**hergeleitet.** Alle Zahlen der Tabellen in 4212 §0, §4.3 und §§5.2–5.3 habe ich in einem Rechenblock nachgerechnet (§6). Sie stimmen. Für den Endschritt in §5.4 gebe ich einen zweiten, kürzeren Weg an (§4, Präzisierung 9). Er bestätigt den Schluss. Dazu kommen zwölf Präzisierungen (§8). Keine davon ändert einen Schluss.

**übernommen (Quelle: Git).** Lesestand: `6afa68dea10a80f61af731287bf7fd84d7756cc3` (Merge #1308 auf `main`). Das ist der erste Commit auf der Erstelternlinie von `main`, der die Auftragsdatei enthält. Hinzugefügt wurden Auftragsdatei und Gegenstand im Commit `5b9fa141596a75fb6ede57af325ef779e3783902`. Der Gegenstand hat dort den Blob `bfca58f5`. 4212 nennt als eigenen Lesestand `0dc96c8` (Merge #1305). Die von 4212 benutzten Quellen habe ich an meinem Lesestand gelesen.

**übernommen (gelesen).**
- `CLAUDE.md`, die Auftragsdatei, `auftrag-chatgpt-4212-rest.md`;
- 4212, vollständig;
- `chatgpt-4210-gesaettigt.md` §§2.1–2.4 ((KON), (ROOT), (FR), (SV), (DIM), (STR));
- `chatgpt-4210-schlupf-eins.md` §§2–3.5 (FR-V, ROOT-V, (CS), Fälle 2a und 2b, Lemma zum konstanten Teil der Ausnahmeebene, (VAR), (Z2), FR-lokal);
- `chatgpt-4210-rho7.md` §§1–3.3 (RP, (ANN), (SLICE), (DC), FR-proj, (EVAL), EXT, Schnittbeweis);
- `chatgpt-4210-rest6-kopplung.md` §3 (SL, beide Kernlinienfälle);
- `chatgpt-familie-4m-einheitlich.md` §3.2 (RH) und die Stelle zur Mehrkernschranke in §2;
- `chatgpt-4215-letztes-profil.md` §3.3 und `opus-gegenlesung-4215.md` zu (P7) und zur Verkürzung;
- `opus-gegenlesung-familie-4m.md` §9 (Restliste m = 12, 19 Fünftupel mit Zuständen);
- meine frühere Gegenlesung `opus-gegenlesung-4213-4214.md`, vollständig;
- `begleitchat-hk-teilraum/ausgabe.txt` und `begleitchat-hk-teilraum/hk_teilraum.py`.

Begleitchat-Lesenotizen und Prüfvermerke habe ich nicht gelesen. Ins Projektgedächtnis eingeblendete Prüfurteile habe ich nicht gesehen.

**offen.** Diese Lesung ist keine Prüfung im Sinne von Abschnitt 5 des Protokolls und keine Lean-Formalisierung. Sie setzt keinen Status. Die Eingänge in §7 habe ich nicht erneut hergeleitet.

**Notation.** Wie in 4212: $m=12$, $r=74$, $X=F^4$, $Y=F^{12}$, $q_x=a(x)/u$, $A=q_X\ni1$, $B=b(Y)$, $P=AB$, $\mathcal K=\ker\widehat W$ mit $\dim\mathcal K=26$, $\mathcal N=\mathcal K^\perp$ mit $\dim\mathcal N=48$, $U=Y/D$, $L=P/B$, $V=X/Fx_0$, $k_U=m-s$, $j=k_U-\rho$, $\upsilon=l+6-h$, $\lambda=m+2-l$, $n=m+2-\rho$, $\kappa=3\rho-h$, $(J:M)=\{t:Mt\subseteq J\}$. Die Nummern 1–13 der Profile sind die aus 4212 §0.

## 1. Prüfpunkt 1: Schlupf 0, Nr. 12 und 13 (4212 §2)

**Erste Lücke: keine.**

**hergeleitet (Konstanz).** Bei $\upsilon=0$ erzwingt (SB) $\Delta=\eta_1=\eta_2=0$, also $D^\vee=H^\vee$ und $AD^\vee=D^\vee$. Nach (KON) (Gesättigt §2.1; Schlupf eins §2.1 für den Fall ohne volle Sättigung) ist $\mathcal L_z$ der Spann der konstanten Ausgabefaktoren $O_t$ der bewegten linken Zeilen. Also ist $R_z$ konstant. Keiner dieser Schritte benutzt $m=10$ oder $D_0=0$.

**hergeleitet (Dimensionsschranke in m-Form).** Mit $\dim R_z=\dim H^\vee=m+l$ ist $\dim\mathcal L_z=4m-(m+l)=3m-l$. Der Beweis von (DIM) in Gesättigt §2.3 ist wörtlich m-frei:
- Die Klassen $g_t=C_t\otimes B_t\bmod R_z$ spannen $\mathcal L_z^*$, wegen $W(CB)=I$.
- An aktiven Indizes liefert die Wurzelauswertung $v_t\otimes d_t\in R_z$ mit $v_t(x_0)=0$ und $g_t=C_t\otimes d_t\bmod R_z$. Mit $B_*=\langle d_t\rangle$ (in 4212 „$J$“) gilt $(X\otimes Y)^*=R_z+X^*\otimes B_*$.
- $R_*=R_z\cap(X^*\otimes B_*)$ hat Dimension mindestens $\dim B_*$, durch Kontraktion mit generischem $x$.
- Also $3m-l=4\dim B_*-\dim R_*\le3\dim B_*$.

**hergeleitet ((SV) in m-Form).** In der Blockform $f_1=\operatorname{diag}(I_\rho,0)$, $f_i=\begin{pmatrix}A_i'&B_i'\\C_i'&0\end{pmatrix}$ auf $U$ ist der Kern von $f_1+Tf_i$ über $F(T)$ der Graph $n\mapsto(-(I+TA_i')^{-1}TB_i'n,n)$. $B_*$ annulliert ihn, weil die Wurzelformen bei der Variation $x_1+Tx_i$ nichtnull bleiben. Koeffizient bei $T^0$: $B_*$ annulliert $N=\ker f_1$ (Dimension $j$). Koeffizient bei $T^1$: $B_*$ annulliert $B_2'(N)+B_3'(N)$ (Dimension $\delta$). Also $\dim B_*\le k_U-j-\delta=\rho-\delta$. Weder $m$ noch $D_0$ kommen vor.

**hergeleitet (Ausschluss).** Nr. 12 $(8,14,20,1,2)$ und Nr. 13 $(8,14,20,1,3)$: $3m-l=22>21=3(\rho-\delta)$. Die nichtstrikte Schranke genügt. Die freie Rückkehr allein reicht hier nicht: $4s=8$ bzw. $12\le12$. Nr. 9 $(8,13,19,0,4)$ und Nr. 11 $(8,14,20,0,4)$: $4s=16>12$. Bei Nr. 9 und 11 schließt die Wurzelschranke dagegen nicht aus ($23<24$, $22<24$). 4212 hat die beiden Werkzeuge also richtig zugeordnet.

## 2. Prüfpunkt 2: Schlupf 1, Nr. 8 und 10 (4212 §3)

**Erste Lücke: keine.**

**hergeleitet (Ausgangslage).** Nr. 8 $(7,11,16,0,5)$ und Nr. 10 $(8,14,19,0,4)$ haben $\upsilon=1$, $j=0$. Bei $\Delta=0$ oder bei stabilem $H^\vee$ ist $R_z$ konstant. Dann gibt die freie Rückkehr $4s\le m$, also $20\le12$ bzw. $16\le12$. Beides ist falsch. Bei $\Delta=1$ ist $\eta_1=\eta_2=0$, und es bleiben die Fälle 2a ($AD^\vee=D^\vee$, $H^\vee$ nicht stabil) und 2b ($AD^\vee=H^\vee$ nicht stabil).

**hergeleitet ((CS) mit Restriktionsgleichheit).** Fall 2a: Die statisch getragenen Summanden von $D^\vee$ liegen in $R^c$, also $\dim R^c\ge m+l-1$. Wegen Nichtkonstanz gilt $R_z=R^c\oplus F\,(a_t\otimes b_t)$ für eine ursprüngliche Zeile, und $S=\langle A_t,C_t\rangle$. Fall 2b: $R_z=R^c+R_I$ mit $R_I\subseteq S\otimes Y^*$, wobei $S$ der konstante Teil der Ausnahmeebene ist (Lemma in Schlupf eins §3.1, für $\dim S=1$ und $\dim S=2$). In beiden Fällen verschwindet der Zusatz auf $Z\otimes Y$ für jede konstante Scheibe $Z\subseteq S^\perp$. Also ist $R_z|_{Z\otimes Y}=R^c|_{Z\otimes Y}$. Das ist die Restriktionsgleichheit, nicht bloß eine konstante Hülle. Sie gilt für Scheiben jeder Dimension in $S^\perp$, insbesondere für eine Dreierscheibe bei $\dim S\le1$. Keiner dieser Schritte benutzt $\dim Y$ oder $D_0$.

**hergeleitet (FR-konstant).** Sei $v\in S^\perp$ konstant und $D(v)$ konstant. Wegen $R_z|_{v\otimes Y}=R^c|_{v\otimes Y}$ und (SN) spannen die konstanten Formen $r(v,-)$, $r\in R^c$, ganz $Y^*$. Die Gleichungen $r(x,y)=r(v,E^v_yx)$, $r\in R^c$, bestimmen die Rückkehr also eindeutig über $k$. Sie ist konstant. Die Injektivität von $X\otimes D(v)\to Y$ folgt mit der Fallunterscheidung aus FR-proj (Rho7 §2.2), die ich in `opus-gegenlesung-4213-4214.md` §6 ausgeschrieben habe: Zeilen mit $a_t(v)\equiv0$, statische linke Zeilen, bewegte Zeilen mit konstantem Verhältnis $b_t(y)/a_t(v)$. Daraus folgt $(\dot ab)(\zeta)=0$, und (B4) gibt $\zeta=0$. Also $4\dim D(v)\le12$.

**hergeleitet ($\dim S\le1$, konstante Dreierscheibe).** Sei $Z_3\subseteq S^\perp$ eine konstante Dreierscheibe. $R_{Z_3}$ ist konstant und gleich seiner Hülle. (RH) bzw. FR-V mit $n'=3$ gibt $3\dim N^{(3)}_v\le12$ für generisches konstantes $v\in Z_3$, also $\dim N^{(3)}_v\le4$. Der volle Kern erfüllt $D(v)\subseteq N^{(3)}_v$ und $\dim D(v)\ge s$ (Präzisierung 3). Nr. 8: $5\le4$, Widerspruch. Nr. 10: $D(v)=N^{(3)}_v$ ist konstant, und FR-konstant gibt $16\le12$, Widerspruch. Dieser Schritt ersetzt den $m=10$-spezifischen Ausschluss der echt bewegten Ausnahmegerade (Schlupf eins §3.3). Er ist richtig und kürzer.

**hergeleitet (Nr. 8, $\dim S=2$).** $Z=S^\perp$ hat $\epsilon=0$. (PZ12) gibt $11-q\le4$, also $q=7=\rho$. Dann ist $\dim N_v=12-7=5=s$, also $D(v)=N_v$ konstant. FR-konstant gibt $20\le12$, Widerspruch.

**hergeleitet (Nr. 10, $\dim S=2$, Rahmen).** (PZ12) gibt $q\in\{6,7,8\}$. Bei $q=8$ ist $\dim N_v=4=s$, und FR-konstant schließt aus. Bei $q=6,7$ gelten (SLICE) mit $\dim D_q=12-q$ und $\dim Y_0=24-2q$, $\dim J_0=2q-12$ sowie (DC) und FR-proj, alle m-frei. $g=14-q\in\{8,7\}$.

**hergeleitet (nichtstabiler Zweig, RP).** Bei $\dim S=2$ ist $S=V_z$ konstant, und alle ursprünglichen linken Zeilen auf $I_*$ liegen in $S$. Jede Zeile $a_t\otimes b_t$, $t\in I_*$, liegt in $G_z$. Wegen $a_t\ne0$ ist $b_t\in B_z$. RP auf diese rechten Pencils gibt $T$ mit $\dot b_t-b_tT\in J_c\subseteq B_z$. Mit (F) und $h^\vee\perp P$ folgt $R_I\subseteq S\otimes J_c$. Nach dem modularen Gesetz ist $G_z=(R^c\cap(S\otimes Y^*))+R_I$, denn $R_I\subseteq S\otimes Y^*$. Also ist $B_z$ die Summe des konstanten rechten Trägers von $G^c$ und $J_c$, und beide Summanden liegen in $B_z$. $B_z$ ist konstant, also auch $\bar B_z$. Mit FR-proj folgt der Widerspruch, für $q=6$ und $q=7$.

**hergeleitet (stabiler Zweig, (TR12)).** $G^c=R^c\cap(S\otimes Y^*)$ ist konstant und hat Dimension $g-1$. (ANN) gibt $D(v)\subseteq B_z^\perp$ für jedes $0\ne v\in Z_F$. Mit $\dim D(v)\ge4$ und $N_v=v\otimes D_q$ folgt $\dim\bar B_z|_{v\otimes D_q}\le8-q=:d$. Die Werte sind $d=2$ ($q=6$) und $d=1$ ($q=7$). Dann gelten:
- $p\le2d$, durch zwei unabhängige Richtungen;
- $b_*\le p+\dim(B_z\cap J_0)\le2(8-q)+(2q-12)=4$, denn der Kern von $B_z\to\bar B_z$ ist $B_z\cap J_0$;
- $b_*\ge\lceil g/2\rceil=4$, wegen $G_z\subseteq S\otimes B_z$.

Also gilt überall Gleichheit: $b_*=4$, $p=2d$, $J_0\subseteq B_z$.

**hergeleitet (EXT und Schnitt).** EXT gibt $\bar B_z=Z^*\otimes T_z$ mit $\dim T_z=d$. $T_z$ ist über $k(z)$ definiert, als gemeinsames Bild der Auswertungen. Ist $T_z$ konstant, so ist $\bar B_z$ konstant: Widerspruch nach FR-proj. Sonst ist $T_z\ne T_w$ an unabhängigen Transzendenten, denn Gleichheit würde die reduzierte Zeilenstufenform in $k(z)\cap k(w)=k$ legen. Also $\dim(T_z\cap T_w)\le d-1$. Die Restriktion $B_z\cap B_w\to\bar B_z\cap\bar B_w=Z^*\otimes(T_z\cap T_w)$ hat Kern in $J_0$. Daraus folgt $\dim(B_z\cap B_w)\le(2q-12)+2(d-1)=2$ für beide $q$. Weiter $G^c\subseteq G_z\cap G_w\subseteq S\otimes(B_z\cap B_w)$, also $g-1\le4$. Aber $g-1=7$ bzw. $6$. Widerspruch. Nr. 10 fällt in allen Zweigen.

## 3. Prüfpunkt 3: Nr. 5 und Nr. 4 (4212 §4.1, §4.4)

**Erste Lücke: keine.**

**hergeleitet (Nr. 5, $(6,14,18,1,4)$).** $k_U=8$, $j=2$, $\delta=1$. KL gibt $U_C=V^*\otimes C$ mit Dimension drei. Für jede Basis bilden die drei Auswertungen eine Basis von $U_C^*$. Also $\mathcal H(U_C^3)=C^3$ und $\operatorname{rk}\mathcal H'=h-3=15$. $\dim U'=\rho-1=5$, also $\kappa=\dim\ker\mathcal H'=15-15=0=3\rho-h$. Für $y\in D$ liegt $(G_3,-G_2,G_1)(y)$ in $\ker\mathcal H$. Die drei Komponenten sind $f_2G_3-f_3G_2$, $-f_1G_3+f_3G_1$ und $f_1G_2-f_2G_1$, und sie verschwinden nach der Kopplung $f_iG_k=f_kG_i$. Modulo $U_C^3$ liegt das Tupel in $\ker\mathcal H'=0$. Also $\sum_iG_i(D)\subseteq U_C$ und $p_*\le3$. Mit $p_*=\dim Ab(D)-s$ widerspricht das (P5) $p_*\ge5$ ($s=4\ge2$). (P5) ist die Mehrkernschranke aus (I1), (P7) und der Koordinatenverkürzung. Sie nimmt weder $D_0=0$ noch einen Wert von $m$ an (`opus-gegenlesung-4215.md`, Punkte 3–4). Die Bemerkung in 4212, dass (R3) hier nicht exakt ist ($4\le d_{\rm pair}\le5$), stimmt. Der direkte Schluss umgeht sie richtig.

**hergeleitet (Nr. 4, $(6,13,17,1,5)$, SL).** $k_U=7$, $j=1$. SL (Rest6 §3.1) benutzt nur $j=1$, $\delta=1$, $\dim V=3$ und die injektive Darstellung $U\hookrightarrow V^*\otimes L$. Es gibt $\dim U_C=c'+1$, einen zweidimensionalen Spann der ersten Faktoren und ein $w_0\ne0$ mit $f_{w_0}(U_C)=0$. Für generisches $x$ ist $f_x(U_C)=C'$, und die Quotientensterne sind injektiv. $7=l-\rho\le2(6-c')$ gibt $c'\in\{1,2\}$.

**hergeleitet ($c'=1$, Geradenfall).** $U_C=V_0^*\otimes C$ hat Dimension zwei. In einer Basis mit $x_3=w_0$ sind $f_1,f_2$ auf $U_C$ unabhängige Funktionale (mal $c$) und $f_3|_{U_C}=0$. Das Bild von $\mathcal H|_{U_C^3}=(f_2v_1,\,-f_1v_1,\,-f_1v_2-f_2v_3)$ ist ganz $C^3$. Damit gelten $C^3\subseteq\operatorname{im}\mathcal H$ und $\operatorname{rk}\mathcal H'=14$. Mit $\dim U'=5=\rho-1$ folgt $\kappa=1$. (R3) ist exakt: $\lceil7/2\rceil=4=17-3-10$. Weiter $f_x^{-1}(C)=U_C$ generisch, denn beide Seiten haben Dimension $1+1$. Es folgen $d_M=27$, $c=1$, $n=8$ und $\dim E_1\cap B=7$. (KQ) gibt $\dim E_2\ge7$, (W2) gibt $\dim E_2\le6$. Widerspruch.

**hergeleitet ($c'=2$).** $\dim U'=4$, $\dim L'=11$, und modulo $I'_1$ bleiben sieben Dimensionen. Die gestapelte Abbildung $(f'_2,f'_3)\bmod I'_1$ hat Rang mindestens $\lceil7/2\rceil=4=\dim U'$, ist also injektiv. Für ein Kerntupel liefern die zweite und dritte Komponente modulo $I'_1$, dass $v_3$ im Kern der gestapelten Abbildung liegt, also $v_3=0$. Dann folgt $f'_1v_1=f'_1v_2=0$ und daraus $v_1=v_2=0$. Also $\ker\mathcal H'=0$, und wie bei Nr. 5 folgt $\sum G_i(D)\subseteq U_C$, Dimension drei, gegen (P5). Die Eigenvektorfassung in 4212 ist ebenfalls richtig, und zwar ohne Körpererweiterung (Präzisierung 7).

## 4. Prüfpunkt 4: δ = 2, Nr. 6 und 7 (4212 §5)

**Erste Lücke: keine.**

**hergeleitet (Sättigung).** Für beide Profile gilt $l=14>10=5\rho-2m+4$. Jede konstante Zweierscheibe hat daher $\epsilon\ge2$. Die Scheibe aus Lemma 2 erzwingt $\Delta=2$, $\gamma=0$, $\eta_1=\eta_2=0$ und $\lambda=0$. Mit $\dim P=26=\dim\mathcal K$ ist sogar $P=\mathcal K$.

**hergeleitet (§5.1, Blockform).** Die Rangschranke für $f_1+tf_i$ über $F(t)$ ist die generische Rangschranke $\rho$. Das Schurkomplement $tD_i-t^2C_i'(I+tA_i')^{-1}B_i'$ muss verschwinden. Die Koeffizienten bei $t$, $t^2$ und $t^3$ geben $D_i=0$, $C_i'B_i'=0$ und $C_i'A_i'B_i'=0$. Das gilt in jeder Charakteristik. Für $n\in N$ ist $f_i(0,n)=(B_i'n,0)$, also $T=B_2'(N)+B_3'(N)=f(V,N)$ mit $\dim T=\delta=2$. Die Abbildung $(B_2',B_3')$ ist auf $N$ injektiv (gemeinsamer Kern null). Wegen $j\ge3$ hat eine Richtung im Ergänzungsraum einen B-Block vom Rang zwei. Das ist eine offene Bedingung, und der B-Block hängt linear von der Richtung ab und ändert sich nicht, wenn man ein Vielfaches von $x_1$ addiert. Also haben bei generischer Wahl von $x_2,x_3$ beide B-Blöcke Bild $T$. Aus $C_i'B_i'=0$ folgt $T\subseteq\ker C_i'$, also $\operatorname{rk}C_i'\le4$. Die Bilder der drei Sterne spannen $L$, also $\operatorname{im}C_2'+\operatorname{im}C_3'=L_0$ (Dimension acht). Daher haben beide Rang vier, und $\ker C_i'=T$. Aus $C_i'A_i'B_i'=0$ folgt $A_i'T\subseteq T$. Mit $U_C=T\oplus N$ gilt $f_x(U_C)\subseteq C:=T\oplus0$ für alle $x$, mit Gleichheit für generisches $x$. Wegen $\dim f_x^{-1}(C)=j+2=\dim U_C$ ist $f_x^{-1}(C)=U_C$ generisch.

**hergeleitet (§5.2).** $\dim U'=k_U-j-2=\rho-2=4$ und $\dim L'=12$. Die drei Quotientenbilder spannen $L'$ und haben je Dimension höchstens vier. Also sind alle drei vierdimensional, ihre Summe ist direkt, und $f'_1,f'_2,f'_3$ sind injektiv. Dafür braucht man keine weitere Generizität. $\ker\mathcal H'=0$ folgt wie in 4212. $\operatorname{im}\mathcal H\to\operatorname{im}\mathcal H'$ hat Kern $\operatorname{im}\mathcal H\cap C^3$ der Dimension $18-12=6=\dim C^3$. Also $C^3\subseteq\operatorname{im}\mathcal H$. $h=18$ ist der Rang der intrinsischen Koszulabbildung und hängt nicht von der Basis ab. $\dim(I_1+I_2)=2+4+4=10$.

**hergeleitet (§5.3).** Aus der ersten Sättigung ist $\ker(\Theta:L^3\to AP/P)=\operatorname{im}\mathcal H$, durch Dimensionen ($3l-(3l-h)=h$). Für einen Lift $g$ von $c\in C$ ist $q_ig\bmod P=\Theta(ce_i)=0$, also $Ag\subseteq P$. Das Urbild von $C$ in $P$ hat Dimension 14, also $c\ge2$. Weiter $AP/MP\cong L/(I_1+I_2)$ mit Dimension vier, also $d_M=(m+l-2)+\lambda+4=28$. (PW12) mit $\dim\mathcal K/E_0=14-c$ und (UP) mit $z_M\le m-\rho+2c$ geben $32+3c\le28+6+2c$, also $c=2$ und $z_M=10$. Damit ist $E_0$ genau das Urbild von $C$. Für ein generisches Paar $(x,w)$ ist $\dim(I_x+I_w)=10$: Der Wert wird bei $(x_1,x_2)$ erreicht, ist unterhalbstetig und durch $6+6-2$ beschränkt. Also gilt (DM) für $\langle1,q_x,q_w\rangle$, und $Z_x\cap Z_w$ hat Dimension zehn, die obere Schranke für jedes einzelne $Z$. Daher $Z_x=Z_w$ auf einer dichten offenen Menge. Linearität in $w$ gibt $E_1=Z_x$ mit Dimension 10. Weiter ist $E_1\cap B$ das Urbild von $C$ unter $y\mapsto[q_xb(y)]$, mit Dimension $6+2=8$, also das Urbild von $U_C$. Damit $E_0=B+E_1$ ($12+10-8=14$), $E_0/E_1\cong U'$ und $P/E_0\cong L'$ ($26-14=12$), und die Multiplikationen mit $q_i$ sind $f'_i$.

**hergeleitet (§5.4, (INV)).** Für $t\in E_1$ ist $w_i=[q_it]\in E_0/E_1$ ein kommutierendes Tupel: $f'_kw_i=[q_kq_it]=f'_iw_k$ in $P/E_0$. Also liegt $(w_3,-w_2,w_1)$ in $\ker\mathcal H'=0$. Damit $q_it\in E_1$ für $i=1,2,3$, und $AE_1\subseteq E_1$.

**hergeleitet (Blocklemma).** Ein $a_0\in A$ trennt die endlich vielen Punktklassen, denn $F$ ist unendlich. Die Klassenprojektoren sind Polynome in $a_0$ und erhalten $J$, wegen $AJ\subseteq J$ und $1\in A$. Also ist $J$ die direkte Summe seiner klassengestützten Teile. Drei unabhängige klassengestützte Vektoren spannen einen Raum, der $B$ trifft, weil die Kodimension von $J\cap B$ in $J$ höchstens zwei ist. Ein $0\ne b$ im Schnitt ist auf höchstens drei Klassen gestützt. Auf jeder Klasse ist $A$ konstant, also $\dim A|_{\operatorname{supp}b}\le3<4$. Damit gibt es $0\ne a\in A$ mit $ab=0$, gegen (SN). Mit $J=E_1$ ($\dim10$, $\dim J\cap B=8$) fallen Nr. 6 und 7. (SN) wird nur auf $A\times B$ benutzt.

**hergeleitet (zweiter Weg, Präzisierung 9).** Aus (INV) folgt auch direkt mit (W) (Rest6, in 4212 §4.3 übernommen): $11=\dim(E_1\cap B)+3\le\dim A(E_1\cap B)\le\dim AE_1\le\dim E_1=10$. Widerspruch. (W) braucht nur (SN) auf $A\times B$, also kein (W2), keine Kodimension eins und kein Kneser.

## 5. Prüfpunkt 5: Nr. 1–3, Zahlen (4212 §§4.2–4.3)

**Erste Lücke: keine.**

**hergeleitet.** Die Rechnung in §6 bestätigt:

| Nr. | Profil | $\kappa$ | (R3) | $d_{\rm pair}$ | $d_M$ | $c$ | $n$ | Kette $E_0,\dots,E_4$ | $E_4\cap B$ | Ende |
|---:|---|---:|---|---:|---:|---:|---:|---|---:|---|
| 1 | (5,9,13,1,5) | 2 | 2 ≤ · ≤ 2 | 2 | 26 | 1 | 9 | 13, 9, 7, 5, 3 | 2 | K7 + Koordinate |
| 2 | (6,12,16,1,4) | 2 | 3 ≤ · ≤ 3 | 3 | 27 | 1 | 8 | 13, 8, 6, 4, 2 | 1 | K7: $7\le6$ |
| 3 | (6,13,17,1,4) | 1 | 4 ≤ · ≤ 4 | 4 | 27 | 1 | 8 | 13, 8 | – | (KQ) 7 > (W2) 6 |
| 4 (Gerade) | (6,13,17,1,5) | 1 | 4 ≤ · ≤ 4 | 4 | 27 | 1 | 8 | 13, 8 | – | (KQ) 7 > (W2) 6 |

Die Tabellen in 4212 §4.3 stimmen damit überein. Die Gleichheit $d_M+n=3m-1=35$ in (PW12) gilt in allen vier Fällen. (W2) wird jeweils bei $\dim E_{i+1}\ge2$ angewandt. Der kleinste Wert ist $\dim E_4=2$ bei Nr. 2. Die Zustände in 4212 §0 stimmen ebenfalls, einschließlich der $q$-Bereiche.

**hergeleitet (Restliste).** `hk_teilraum.py` habe ich an meinem Lesestand neu laufen lassen (`python3 -I`, unter einer Sekunde). Die Ausgabe ist zeichengleich mit `ausgabe.txt`. Unter m = 12 stehen genau die 13 Fünftupel aus 4212 §0. Die Vollständigkeit der zugrunde liegenden Familienzählung habe ich damit nicht erneut hergeleitet.

## 6. Nachrechnung

**hergeleitet.** Ein Rechenblock, Python 3, nur Ganzzahlarithmetik, Laufzeit unter einer Sekunde. Das Skript steht im Anhang. Für jedes der 13 Profile rechnet es:
- $k_U$, $j$, $\upsilon$, $\lambda$;
- die Zustände $(\Delta,\gamma,\epsilon)$ mit den zulässigen $q$ nach (PZ12) und Lemma 2;
- bei $\upsilon=2$ die erzwungene Sättigung und die Bilanz $r-\dim A\mathcal K=\dim D^\vee$;
- bei $\upsilon\le1$ die Tests $4s\le m$, $3m-l\le3(\rho-\delta)$ und die strikte Wurzelschranke;
- bei $\delta=1$ (R3), $\kappa$, (DM), (PW12) mit (UP), die Kette und den Endschritt, bei Nr. 4 beide Kernlinienfälle;
- bei $\delta=2$ die Blockzahlen, $\dim(I_1+I_2)$, $d_M$, $c$, $z_M$, $\dim E_0$, $\dim E_1$, $\dim(E_1\cap B)$ und die Probe mit (W);
- bei Nr. 8 und 10 die Schlupf-1-Zahlen aus (TR12) und dem Schnitt.

```text
Nr  1 (5, 9, 13, 1, 5) kU=7 j=2 ups=2 lam=5
      states: [((2, 0, 2), [5])]
      R3: 2 <= dpair <= 2 ; kappa=3rho-h=2
      dM=26 c=[1] n=9 chain=[13, 9, 7, 5, 3] -> K7 forces A^2b = E2 on dim-2 space E4^B; coordinate
Nr  2 (6, 12, 16, 1, 4) kU=8 j=2 ups=2 lam=2
      states: [((2, 0, 2), [4, 5, 6])]
      R3: 3 <= dpair <= 3 ; kappa=3rho-h=2
      dM=27 c=[1] n=8 chain=[13, 8, 6, 4, 2] -> K7: 7 <= dim E2 = 6, E4^B = 1
Nr  3 (6, 13, 17, 1, 4) kU=8 j=2 ups=2 lam=1
      states: [((2, 0, 2), [5, 6])]
      R3: 4 <= dpair <= 4 ; kappa=3rho-h=1
      dM=27 c=[1] n=8 chain=[13, 8] -> KQ 7 > W2 6
Nr  4 (6, 13, 17, 1, 5) kU=7 j=1 ups=2 lam=1
      states: [((2, 0, 2), [5, 6])]
      R3: 4 <= dpair <= 4 ; kappa=3rho-h=1
      SL: dim U=7, admissible c'=[1, 2]
      c'=1: dM=27 c=[1] chain=[13, 8] -> KQ 7 > W2 6
      c'=2: dim U'=4 dim L'=11, stacked rank >= 4 = dim U' -> ker H'=0; p* <= 3 < 5
Nr  5 (6, 14, 18, 1, 4) kU=8 j=2 ups=2 lam=0
      states: [((2, 0, 2), [6])]
      R3: 4 <= dpair <= 5 ; kappa=3rho-h=0
      kappa=0: sum G_i(D) in U_C (dim 3) vs P5 >= 5
Nr  6 (6, 14, 18, 2, 2) kU=10 j=4 ups=2 lam=0
      states: [((2, 0, 2), [6])]
      delta=2: dim(I1+I2)=10 dpair=4 dM=28 c=[2] zM=10 E0=14 E1=10 E1^B=8 codim=2
      (W) on E1^B: dim A(E1^B) >= 11 > dim E1 = 10
Nr  7 (6, 14, 18, 2, 3) kU=9 j=3 ups=2 lam=0
      states: [((2, 0, 2), [6])]
      delta=2: dim(I1+I2)=10 dpair=4 dM=28 c=[2] zM=10 E0=14 E1=10 E1^B=8 codim=2
      (W) on E1^B: dim A(E1^B) >= 11 > dim E1 = 10
Nr  8 (7, 11, 16, 0, 5) kU=7 j=0 ups=1 lam=3
      states: [((0, 0, 0), [7]), ((1, 0, 0), [7]), ((1, 1, 0), [7])]
      4s=20 <= m=12 ? False ; 3m-l=25 vs 3(rho-delta)=21 ; strict 3m-l<3rho ? False
      Z3 (dim S<=1): slice kernel <= m/3 = 4 ; s=5
      q=7: N_v=5=s -> D(v)=N_v const, FR: 4s=20 > m
Nr  9 (8, 13, 19, 0, 4) kU=8 j=0 ups=0 lam=1
      states: [((0, 0, 0), [6, 7, 8])]
      4s=16 <= m=12 ? False ; 3m-l=23 vs 3(rho-delta)=24 ; strict 3m-l<3rho ? True
Nr 10 (8, 14, 19, 0, 4) kU=8 j=0 ups=1 lam=0
      states: [((0, 0, 0), [6, 7, 8]), ((1, 0, 0), [6, 7, 8]), ((1, 1, 0), [6, 7, 8])]
      4s=16 <= m=12 ? False ; 3m-l=22 vs 3(rho-delta)=24 ; strict 3m-l<3rho ? True
      Z3 (dim S<=1): slice kernel <= m/3 = 4 ; s=4
      q=6: g=8 d=2 dimJ0=0  4 <= b* <= 4 ; dim(Bz^Bw) <= 2 ; g-1=7 > 2*2=4 ? True
      q=7: g=7 d=1 dimJ0=2  4 <= b* <= 4 ; dim(Bz^Bw) <= 2 ; g-1=6 > 2*2=4 ? True
      q=8: N_v=4=s -> D(v)=N_v const, FR: 4s=16 > m
Nr 11 (8, 14, 20, 0, 4) kU=8 j=0 ups=0 lam=0
      states: [((0, 0, 0), [6, 7, 8])]
      4s=16 <= m=12 ? False ; 3m-l=22 vs 3(rho-delta)=24 ; strict 3m-l<3rho ? True
Nr 12 (8, 14, 20, 1, 2) kU=10 j=2 ups=0 lam=0
      states: [((0, 0, 0), [6, 7, 8])]
      4s=8 <= m=12 ? True ; 3m-l=22 vs 3(rho-delta)=21 ; strict 3m-l<3rho ? True
Nr 13 (8, 14, 20, 1, 3) kU=9 j=1 ups=0 lam=0
      states: [((0, 0, 0), [6, 7, 8])]
      4s=12 <= m=12 ? True ; 3m-l=22 vs 3(rho-delta)=21 ; strict 3m-l<3rho ? True
```

**hergeleitet.** Alle Werte stimmen mit 4212 §0, §§2–5 überein. Bei Nr. 8 schließt die strikte Wurzelschranke den Zustand $\Delta=0$ schon aus ($25<21$ ist falsch). Deshalb führt die Familien-Gegenlesung §9 für Nr. 8 nur $\Delta=1$ (Präzisierung 5).

## 7. Übernommene Eingänge, nicht erneut hergeleitet

**übernommen (Quellen wie angegeben).**
- Normalform, (B4), (SN) auf $A\times B$ über $F=k(z)$, keine Nullterme bei minimaler Länge (Familie §1 und die dort genannten Vorarbeiten).
- Die Untergrenze $6m+2$ für $m\ge10$ über jedem Körper (Familie §1, G1).
- (ZB), (SB), (RH), (PZ+_m), (BLOCK), Lemma 2, (KON) in m-Form (Familie §§2–3; Familien-Gegenlesung).
- (CS) mit den Fällen 2a und 2b, das Lemma zum konstanten Teil der Ausnahmeebene, FR-V und ROOT-V (Schlupf eins §§2.1, 3.1); RP, (SLICE), (DC), FR-proj, EXT (Rho7 §§2–3.1). Die Beweise habe ich gelesen und auf m-Abhängigkeit geprüft, aber nicht erneut vollständig hergeleitet.
- (P5): Mehrkernschranke aus (I1), (P7) und Verkürzung (Beweisfassung; `opus-gegenlesung-4215.md`).
- Aus Rest6 (gegengelesen in `opus-gegenlesung-4210-rest6.md`): KL, SL, (R3), (KQ), (W), (W2), K7, die offene Menge $\Omega$.
- Der lineare Kneser-Satz, Mirandola–Zémor Theorem 3.3 (über K7, nur bei Nr. 1 und 2).
- Die Restliste: Familien-Gegenlesung §9 für m = 12 (19 Fünftupel) und der HK-Teilraumfilter (19 → 13). Die Ausgabe habe ich reproduziert, die Vollständigkeit der Zählung nicht neu hergeleitet.

**offen.** Eine unbedingte Aussage über $R_K(\langle4,2,12\rangle)$ folgt aus dieser Lesung nicht. Sie hängt an den Eingängen oben, besonders an der Vollständigkeit der Restliste und an G1. Über die Familienschwelle (4212 §6, letzter Absatz) urteile ich nicht.

## 8. Präzisierungen (keine Reparatur nötig)

**hergeleitet.**
1. **§2, Anker.** Die Wurzelauswertung braucht einen generischen *konstanten* Anker $x_0$, sonst liegt $z_t$ nicht in $k$. „$J$ annulliert $D$“ meint $D(x_0)$ für dieses konstante $x_0$. $\dim D(x_0)=s$ gilt, weil $k^4$ in $F^4$ Zariski-dicht ist (wie Präzisierung 2 in `opus-gegenlesung-4213-4214.md`).
2. **§2, Bezeichnung.** Der Wurzelspan heißt in 4212 $J$. Der Buchstabe steht in 4212 auch für die rechten Koeffizienten $J_t$ (§1) und für $\mathcal K/E_0$ (§4.2). Besser $B_*$ wie in Gesättigt §2.2.
3. **§3.1, $\dim D(v)\ge s$.** „Durch Maximalrang der generischen Sterne und SN“ ausschreiben, mit $\Phi_v:(y,y'_1,\dots,y'_4)\mapsto(M_z(x_k,y)-M_z(v,y'_k))_k$. Die Projektion von $\ker\Phi_v$ auf $y$ ist injektiv mit Bild $D(v)$, und $\dim\ker\Phi_v$ ist oberhalbstetig in $v$. Dann gilt die Schranke für jedes $v\ne0$ über $F$, auch bei Nullkoordinaten von $a(v)$. Das wird in §3.1, §3.3 und (TR12) für Richtungen über $F$ gebraucht.
4. **§3.1, Dreierscheibe.** (RH) bzw. FR-V gibt $\dim N^{(3)}_v\le4$ für generisches konstantes $v\in Z_3$. FR-konstant ist an einem solchen $v$ anzuwenden. Eine Hülle braucht man nicht, denn $R_{Z_3}=R^c|_{Z_3\otimes Y}$ ist selbst konstant.
5. **§3.2, Nr. 8 bei $\Delta=0$.** Die strikte Wurzelschranke $3m-l<3\rho$ schließt $\Delta=0$ schon aus ($25<21$). Die Behandlung mit $4s=20>12$ ist richtig, aber entbehrlich.
6. **§3.2/§3.3, welche Scheibe.** (PZ12) mit $\epsilon=0$ wird auf die (CS)-Scheibe $Z=S^\perp$ angewandt, nicht auf die Scheibe aus Lemma 2. Das ist zulässig, weil (PZ) für jede konstante Zweierscheibe mit ihrem Hüllenzuwachs gilt und die Restriktionsgleichheit für $Z$ den Zuwachs null gibt. Das sollte an der Stelle stehen.
7. **§4.4, Eigenvektor.** (SN) überträgt sich nicht ohne Weiteres auf den algebraischen Abschluss von $F$. Der Halbsatz „bereits über F gespalten“ ist deshalb tragend und nicht nur eine Klammerbemerkung. Er stimmt: Die Einschränkung eines Diagonaloperators mit Einträgen in $F$ auf einen invarianten Teilraum ist über $F$ diagonalisierbar, denn ihr Minimalpolynom teilt ein über $F$ zerfallendes quadratfreies Polynom. Der Weg über (P5) braucht das nicht.
8. **§4.1, $\mathcal H'$ im Geradenfall $j=1$.** Der Satz „die dritte über $v_2$ nach Korrektur der ersten“ ist schwer lesbar. Klarer: In einer Basis mit $x_3=w_0$ ist $\mathcal H|_{U_C^3}=(f_2v_1,-f_1v_1,-f_1v_2-f_2v_3)$, mit unabhängigen $f_1,f_2$ auf $U_C$. Das Bild ist sichtbar $C^3$.
9. **§5.4, kürzerer Endschritt.** Nach (INV) genügt (W): $\dim A(E_1\cap B)\ge8+3=11>10=\dim E_1\supseteq A(E_1\cap B)$. Das Blocklemma ist richtig, aber nicht nötig. Beide Wege brauchen (SN) nur auf $A\times B$.
10. **§5.3, generische Paare.** Die offene Menge ausdrücklich nennen: $\operatorname{rk}f_x=\operatorname{rk}f_w=6$, $C\subseteq I_x\cap I_w$, $\dim(I_x+I_w)=10$. (DM) für $\langle1,q_x,q_w\rangle$ und die Gleichheit $Z_x=Z_w$ brauchen ein Paar aus dieser Menge. Die Bedingung ist offen und bei $(x_1,x_2)$ erfüllt.
11. **§5.1, Wahl von $x_2,x_3$.** Dass die Ergänzungsrichtungen nachträglich generisch gewählt werden, schadet nicht. $N$, $T=f(V,N)$, $U_C$ und $C$ hängen nur von $x_1$ ab, und $h$ sowie der Lösungsraum der Kopplung hängen nicht von der Basis ab. Das sollte dastehen, weil §5.2 und §5.4 mit genau dieser Basis rechnen.
12. **§3.5, Schnitt.** Ausschreiben: Der Kern der Restriktion $B_z\cap B_w\to\bar B_z\cap\bar B_w$ liegt in $J_0$, und $T_z$ ist über $k(z)$ definiert, als Bild der Auswertung an einer konstanten Richtung. Nur dann greift der Schluss von $T_z=T_w$ auf Konstanz über die Zeilenstufenform.

## Anhang: Skript

Aufruf: `python3 -I n2m_4212.py`.

```python
# Integer bookkeeping for chatgpt-4212-rest.md (m = 12, length 74).
# Only the inequalities stated (and re-derived) in the review are used.
from math import ceil

M = 12
R = 6 * M + 2                      # 74
PROFILES = [(5, 9, 13, 1, 5), (6, 12, 16, 1, 4), (6, 13, 17, 1, 4), (6, 13, 17, 1, 5),
            (6, 14, 18, 1, 4), (6, 14, 18, 2, 2), (6, 14, 18, 2, 3), (7, 11, 16, 0, 5),
            (8, 13, 19, 0, 4), (8, 14, 19, 0, 4), (8, 14, 20, 0, 4), (8, 14, 20, 1, 2),
            (8, 14, 20, 1, 3)]


def states(m, rho, l, h):
    # (PZ_m): q+eps >= m/2, l-q <= 4rho-2m+4eps, q <= rho, 0 <= eps <= Delta-gamma <= ups
    # Lemma 2: Delta <= 1 -> some slice with eps = 0
    ups = l + 6 - h
    out = []
    for Delta in range(ups + 1):
        for gamma in range(Delta + 1):
            epss = [0] if Delta <= 1 else range(Delta - gamma + 1)
            for eps in epss:
                qs = [q for q in range(rho + 1)
                      if q + eps >= ceil(m / 2) and 0 <= l - q <= 4 * rho - 2 * m + 4 * eps]
                if qs:
                    out.append(((Delta, gamma, eps), qs))
    return out


def conductor(m, rho, l, h, dU, dpair, cmin):
    # (DM), (PW12), (UP); returns admissible c and z_M range
    lam = m + 2 - l
    dM = (m + l - 2) + lam + (l - rho - dpair)
    assert dM == 2 * m + l - rho - dpair
    cs = [c for c in range(cmin, 10) if dM + (m - rho + 2 * c) >= 3 * m - 4 + 3 * c]
    return dM, cs


def chain_j2(m, rho, l, h, kappa):
    n = m + 2 - rho
    E = [m + 1, n]
    E2 = n - kappa                      # (KQ) lower bound
    if E2 > n - 2:                      # (W2): dim E2 <= n-2 when dim E2 >= 2
        return E, "KQ %d > W2 %d" % (E2, n - 2)
    E.append(E2)
    E3 = E2 - 2; assert E3 >= 2; E.append(E3)
    E4 = E3 - 2; assert E4 >= 2; E.append(E4)
    B4 = E4 - 1
    if E2 < 7:
        return E, "K7: 7 <= dim E2 = %d, E4^B = %d" % (E2, B4)
    assert E2 == 7 and B4 >= 2
    return E, "K7 forces A^2b = E2 on dim-%d space E4^B; coordinate" % B4


for nr, (rho, l, h, dl, s) in enumerate(PROFILES, 1):
    m = M
    kU = m - s; j = kU - rho; ups = l + 6 - h; lam = m + 2 - l
    print("Nr %2d %s kU=%d j=%d ups=%d lam=%d" % (nr, (rho, l, h, dl, s), kU, j, ups, lam))
    st = states(m, rho, l, h)
    print("      states:", st)
    if ups <= 1:
        print("      4s=%d <= m=%d ? %s ; 3m-l=%d vs 3(rho-delta)=%d ; strict 3m-l<3rho ? %s"
              % (4 * s, m, 4 * s <= m, 3 * m - l, 3 * (rho - dl), 3 * m - l < 3 * rho))
    if ups == 2:
        # every constant 2-slice: l <= 5rho-2m+4eps  ->  eps >= 2  ->  Delta=2, gamma=0, eta=0
        assert l > 5 * rho - 2 * m + 4
        assert all(k[0] == (2, 0, 2) for k in st)
        dimDv = m + l - 2; dimAP = m + l + 3 * l - h; dimAK = dimAP + 4 * lam
        assert R - dimAK == dimDv
    if dl == 1 and ups == 2:
        kappa = 3 * rho - h
        lo = ceil((l - rho) / 2); up = (h - 3) - 2 * (rho - 1)
        print("      R3: %d <= dpair <= %d ; kappa=3rho-h=%d" % (lo, up, kappa))
        if j == 2 and lo == up:
            dM, cs = conductor(m, rho, l, h, rho - 1, lo, 1)
            assert cs == [1]
            n = m + 2 - rho
            assert dM + n == 3 * m - 1
            E, v = chain_j2(m, rho, l, h, kappa)
            print("      dM=%d c=%s n=%d chain=%s -> %s" % (dM, cs, n, E, v))
        if j == 2 and lo < up:
            print("      kappa=%d: sum G_i(D) in U_C (dim 3) vs P5 >= 5" % kappa)
        if j == 1:
            dimU = kU
            cps = [c for c in range(1, 10) if l - rho <= 2 * (dimU - (c + 1))]
            print("      SL: dim U=%d, admissible c'=%s" % (dimU, cps))
            # c' = 1 (line case): dim U' = rho-1, same R3/DM/PW/KQ
            assert dimU - 2 == rho - 1 and lo == up
            dM, cs = conductor(m, rho, l, h, rho - 1, lo, 1)
            E, v = chain_j2(m, rho, l, h, kappa)
            print("      c'=1: dM=%d c=%s chain=%s -> %s" % (dM, cs, E, v))
            # c' = 2: quotient dims
            dU2, dL2 = dimU - 3, l - 2
            assert ceil((dL2 - dU2) / 2) == dU2      # stacked rank = dim U' -> ker H' = 0
            print("      c'=2: dim U'=%d dim L'=%d, stacked rank >= %d = dim U' -> ker H'=0; p* <= 3 < 5"
                  % (dU2, dL2, ceil((dL2 - dU2) / 2)))
    if dl == 2:
        T = 2
        assert j >= 3
        dL0 = l - rho
        assert dL0 == 2 * (rho - T)          # both C-blocks rank rho-2 = 4, kernels = T
        dU1, dL1 = kU - (j + T), l - T
        assert dU1 == rho - T == 4 and dL1 == 12 and 3 * dU1 == dL1   # images direct, ker H' = 0
        assert h - 3 * dU1 == 3 * T          # C^3 inside im H
        sumI = T + 2 * dU1                   # dim(I1+I2)
        dpair = sumI - rho
        dM, cs = conductor(m, rho, l, h, dU1, dpair, T)
        zM = 3 * m - 4 + 3 * cs[-1] - dM
        E0 = m + cs[-1]; E1 = m - rho + 2 * cs[-1]; E1B = m - rho + T
        print("      delta=2: dim(I1+I2)=%d dpair=%d dM=%d c=%s zM=%d E0=%d E1=%d E1^B=%d codim=%d"
              % (sumI, dpair, dM, cs, zM, E0, E1, E1B, E1 - E1B))
        assert cs == [2] and zM == E1 == 10 and E0 - E1 == dU1 and (m + l) - E0 == dL1
        print("      (W) on E1^B: dim A(E1^B) >= %d > dim E1 = %d" % (E1B + 3, E1))
    if (rho, l, h, dl, s) in [(7, 11, 16, 0, 5), (8, 14, 19, 0, 4)]:
        # slope one, Delta = 1
        print("      Z3 (dim S<=1): slice kernel <= m/3 = %d ; s=%d" % (m // 3, s))
        qs = [q for q in range(rho + 1) if q >= ceil(m / 2) and l - q <= 4 * rho - 2 * m]
        for q in qs:
            Nv = m - q
            if Nv == s:
                print("      q=%d: N_v=%d=s -> D(v)=N_v const, FR: 4s=%d > m" % (q, Nv, 4 * s))
                continue
            g = l - q; d = Nv - s; J0 = 2 * q - m
            bmax = 2 * d + J0; bmin = ceil(g / 2)
            inter = J0 + 2 * (d - 1)
            print("      q=%d: g=%d d=%d dimJ0=%d  %d <= b* <= %d ; dim(Bz^Bw) <= %d ; g-1=%d > 2*%d=%d ? %s"
                  % (q, g, d, J0, bmin, bmax, inter, g - 1, inter, 2 * inter, g - 1 > 2 * inter))
            assert bmin == bmax == 4 and g - 1 > 2 * inter
```

## Verbrauch

Ein Rechenblock unter einer Minute (dieses Skript und ein Neulauf von `hk_teilraum.py`). Keine Subagenten, keine Fremdmodell-Anfragen, kein Lean.
