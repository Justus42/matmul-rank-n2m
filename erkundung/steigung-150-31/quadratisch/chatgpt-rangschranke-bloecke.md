Außerhalb der Stufen, ungeprüft, kein Status.

# Projizierte Rangschranke: duale Regel und summierbare Blockabschätzung

**übernommen (Quelle)** — Repository `Justus42/matmul-rank-n2m`, `main`, Commit [`e6c53400bbc81ace33bdd37ad5129fbcb4b2824e`](https://github.com/Justus42/matmul-rank-n2m/commit/e6c53400bbc81ace33bdd37ad5129fbcb4b2824e). Auftrag `erkundung/steigung-150-31/auftrag-chatgpt-rangschranke-bloecke.md`, Blob `e888c125eda8ae87466f7693ee870f1f50f42d22` (zuerst vollständig auf `main` gelesen und am fixierten Commit abgeglichen). Datum 07.12.2026.

## 0. Urteil

**offen** — (9) und (9′) sind im reinen d-Stratum nicht allgemein hergeleitet. Auch die allgemeine Kappe $t_\lambda\le1$ bei $d_\Omega=2$ bleibt offen. Es gibt jedoch neue, für beliebig viele Blöcke gültige Ausschlüsse und eine explizite summierbare bedingte Verlustabschätzung. Alle neuen algebraischen Aussagen dieses Berichts gelten charakteristikfrei, soweit nicht ausdrücklich anders angegeben.

**hergeleitet (Prosa)** — **Duale Rechteckregel (BL5):** Für jede Rohform $l\in\mathcal Q^\perp$ ist der konstante Spann der Rohmatrizen auf ihrem Träger genau $V_l\otimes F_0^2$, wobei $V_l$ der Spann sämtlicher ihrer linken Rohspalten ist. Insbesondere gibt es keine einzelne nichttriviale Rohrelation innerhalb dieses Rechtecks. Die Aussage folgt aus IT3, der Minorenrelation und den vollen Brent-Ausgabeidentitäten (T7). Auch die in Charakteristik 2 verbleibende Zwischenkonfiguration entfällt durch eine zweite Anwendung von IT3.

**hergeleitet (Prosa)** — **Blocklokalisierung ohne globale Stabilisierungsrichtung (BL4):** Bei $d_Y=0$ lässt sich jede Form auf dem Quotienten eines Ω-Blocks global so fortsetzen, dass ihre Y-Komponenten ausschließlich in der projektiven Spannweite ihres Ω-Trägers liegen. Dies gilt unabhängig von $d_\Omega$, $g$ und der Zahl der Blöcke. Zusammen mit BL5 ergibt sich: Jeder Block mit $\tau_B>0$ hat einen **konstanten** projektiven linken Spann; bei kollinearen Blöcken ist das eine feste Roh-Ebene. Bewegte FP5-Geraden (Grad 1 und 2) entfallen in dieser Situation bereits als Blöcke mit nichtnulltem Quotienten, nicht erst als aktive Einzeldefektblöcke. Nichtkollineare Blöcke benötigen einen vollen sechsdimensionalen Rohspann auf dem relevanten Träger einschließlich zulässiger Y-Anteile.

**hergeleitet (Prosa)** — **Summierbarkeit (BL3, BL9):** Im reinen d-Stratum gilt $t_\lambda\le\sum_B f_B$, wobei $f_B\le\delta_B$ und weitere lokale, berechenbare Kappen gelten. Nichtkollineare Blöcke mit $\delta_B=1$ kosten null. Der Sieben-Faser-Test und das Fünf-Dimensionen-Y-Budget für drei einfache Ω-Fasern gelten lokal auch bei beliebig vielen anderen Blöcken. Die Blockbüschel werden über die *Projektionen* des konstanten Minorenraums definiert; keine Stabilität von $T_0$ unter Blockindikatoren wird vorausgesetzt. Damit entsteht eine echte extensive, aber strukturabhängige Verlustzeile.

**hergeleitet (Prosa)** — **Defekt zwei (BL10–BL12):** Im noch offenen Vollrangfall $t_\lambda=d_\Omega=2$ und $g=d_Y=0$ gilt $T_\mu=T_\lambda A$ mit $A\in\operatorname{End}(F^2)$ und injektivem $T_\lambda$. Bei einem einzigen Block mit $\delta_B=\tau_B=2$ liegen seine Faserpunkte und die benötigten Y-Fasern auf einer expliziten, eventuell entarteten Konik. Die Konikbedingung ist eine notwendige Bedingung, kein Ausschluss. Für größere $\tau_B$ gibt es eine determinantal definierte Kurve mit Grad höchstens zwei in der gerichteten Koordinate.

**hergeleitet (Prosa)** — **Wachstumshindernis mit vollen Ausgaben:** Aus AG §3 und seiner gemeldeten echten Zerlegung folgt ein Block mit $t_\lambda(B)=1$ und $1\le\delta_B\le2$. Beliebig viele voneinander fasergetrennte Kopien mit denselben Brent-Ausgabeidentitäten sind möglich. Damit kann eine universelle *lokale* Kappe $t_\lambda(B)\le\delta_B/4$ ohne weitere Buchhaltung nicht gelten. Diese Familie hat jedoch $g=64k$ und $d_Y=9k$ und verletzt (9) nicht. Ein Gegenverfahren im reinen d-Stratum wurde nicht konstruiert. Die genaue Restlücke ist eine Kopplung der aktiven festen Ebenen und der mehrdimensionalen Blockbüschel an den gesamten Defektpreis (nicht bloß an ihre Faserzahlen).

## 1. Gemeinsamer Rahmen und genaue Blockzerlegung (Kontrollpunkt 1)

**übernommen (Quelle)** — AT = `chatgpt-atomtest-rangschranke.md`, IT = `chatgpt-atomtest-iteration.md`, R8 = `chatgpt-8-rangschranke.md`, AG = `antigravity-rangschranke.md`. Die Opus-Gegenlesung von AT bestätigt AT7 und ergänzt zwei kurze Schritte (Nullbeitrag der übrigen Blöcke und Identifikation der Ausnahmegeraden mit der Nullgeraden des primitiven linken Nullvektors). Die vorliegende Rechnung verwendet diese Ergänzungen. Die Gegenlesung von IT ist nicht auf der Leseliste und wurde nicht geöffnet; IT3 wird unten direkt nachvollzogen.

**hergeleitet (Prosa)** — (Brent/SC) Über $F=F_0(z)$, gegebenenfalls nach Konstantenkörpererweiterung, sei $E_i=A_i+zB_i$, $D=E_0$, $q_z=q-zp$, $J=\operatorname{im}q_z$, $a_i=D^{-1}E_i$, $b_i=D^{-1}B_i$, $c_i=b_i-a_i b_0$. Produkte sind diagonale Multiplikationen, $a_0=1$, $c_0=0$. $C=\ker W_{\rm out}$ ist der konstante rohe Brent-Kern. Setze $\mathcal Q=\sum E_i C$, $K'=D^{-1}C$, $K''=D^{-2}\mathcal Q=K'P_1(a)$, $S=JP_1(a)$, $P:F^r\to F^r/K''$. Die vier Ausgabeidentitäten sind

$$W_{\rm out}(A_i p\xi)=W_{\rm out}(B_i q\xi)=e_i\otimes\xi,\qquad W_{\rm out}(A_i q\xi)=W_{\rm out}(B_i p\xi)=0.\tag{Br}$$

Daraus folgen $E_iJ\subset C$, $B_i p\subset C$, $B_iq_z-E_i p\subset C$ und $W_{\rm out}(B_iq_z\xi)=e_i\otimes\xi$. Insbesondere ist $q_z$ injektiv und es gilt die rohe direkte Zerlegung

$$F^r=C\oplus B_0J\oplus B_1J\oplus B_2J.\tag{T7}$$

**hergeleitet (Prosa)** — (Brent/SC/FE) Wie in AT und IT, $\pi(q_z\xi)=p\xi$, $\kappa(j)=\pi(j)-b_0j\in K'$. Ferner $c_iJ\subset K''\cap F^\Omega$, $c_i\pi(J)\subset K''\cap F^\Omega$, und

$$c_i j-a_i\kappa(j)\in K',\qquad P(b_0 c_i j)=-P(c_i\kappa(j)).\tag{1a}$$

Für $x=\ell=a_1+Ta_2$, $c=c_\lambda=c_1+Tc_2$, $H_\lambda=\{h\in J:xh\in J\}$ gilt $ch\in Z$ und $x\kappa(h)\in K'+Z$, somit $x^2\kappa(h)\in K''$. Hier und im Folgenden ist x die lokale gerichtete Koordinate, nicht der skalare Defekt $5r-24m$. $Z$ ist das Θ-Bild der linearen Syzygien. Aus Br folgen $K'\cap Z=0$, $Z\subset F^\Omega$ und $a_iZ\subset K''$. Für die letzte Inklusion benutzt man $\Delta_{ik}J,\Delta_{ik}\operatorname{im}p\subset\mathcal Q$, wobei $\Delta_{ik}=A_iB_k-A_kB_i=E_iB_k-E_kB_i$. Auf Y sind $c_i=0$; auf Ω sind alle $b_i,c_i$ faserkonstant (FE). Die angeführten Rechnungen benötigen kein $2\ne0$.

**übernommen (Quelle)** — R8 B.3 zerlegt $M_\Omega=K''\cap F^\Omega$ nach der Stabilisatoralgebra der faserkonstanten Funktionen. Ihre Blockindikatoren $\chi_B$ stabilisieren $M_\Omega$. Schreibe

$$M_B=\chi_BM_\Omega,\quad N_B=\{v\in M_B:a_1v,a_2v\in M_B\},\quad D_B^{\rm def}=M_B/N_B,\quad W_B=F^B/M_B.$$

Es gelten $\delta_B=\dim D_B^{\rm def}$, $\tau_B=\dim W_B$, $b_B=$ Zahl der Ω-Fasern in B, $\sum\tau_B=\tau$ und $\sum\delta_B\le d_\Omega$. Die letzte Zeile folgt aus $U\oplus Z\subset\bigoplus N_B$, wobei $U=K'\cap F^\Omega$. Vorsicht: Die Projektionen von U und Z müssen auf einem einzelnen Block nicht disjunkt sein; Opus bestätigt diese Abgrenzung in AT §4.

### 1.1 Gemeinsames H statt unzulässiger Rangsummation

**hergeleitet (Prosa)** — (FE/FP3) Für jeden Block definiere die tatsächliche Abbildung

$$F_{\lambda,B}:H_\lambda\longrightarrow W_B,\qquad h\longmapsto[\chi_B b_0 c h],\qquad t_B=\operatorname{rk} F_{\lambda,B}.$$

Wegen $c|_Y=0$ und $F^\Omega/M_\Omega\hookrightarrow F^r/K''$ gilt exakt

$$t_\lambda=\operatorname{rk}(F_{\lambda,B})_B=\dim H_\lambda-\dim\bigcap_B\ker F_{\lambda,B}\le\sum_B t_B.\tag{BL1}$$

Eine Gleichheit mit der Summe ist im Allgemeinen nicht vorhanden: Die Abbildungen haben dasselbe H als Definitionsraum. Eine additive Zerlegung mit Gleichheit erhält man durch beliebige Reihenfolge der Blöcke und die inkrementellen Ränge $t'_B=\operatorname{rk}(F_{\lambda,B}|_{\cap_{B'<B}\ker F_{\lambda,B'}})$. Dann $t_\lambda=\sum_B t'_B$ und $t'_B\le t_B$. Ebenso $t_B\le\operatorname{rk}(Z_B\to W_B,\zeta\mapsto[b_0\zeta])$, wobei $Z_B=\chi_B Z\subset N_B$. R8 FP3 liefert

$$t_B\le\min\{\tau_B,\max(0,b_B-2)\delta_B\}.$$

Bei $\delta_B=0$ ist $M_B$ unter beiden a-Multiplikatoren und damit durch Interpolation unter jeder faserkonstanten Funktion invariant. Folglich ist sein Beitrag null. Dasselbe gilt, wenn $b_0$ auf B affin in $a_1,a_2$ ist: $Z_B,a_1Z_B,a_2Z_B\subset M_B$. Dies ist auch die in Opus KP4 ergänzte Begründung.

### 1.2 Lokale Minorenbüschel ohne Stabilität des konstanten Raums

**hergeleitet (Prosa)** — (Brent/R8 B.1) Definiere den konstanten Raum $T_0=\sum_{i<j}\Delta_{ij}(\operatorname{im}p+\operatorname{im}q)\subset F_0^\Omega$. Die Minorenrelation gibt $T_0\otimes F\subset\mathcal Q\cap F^\Omega$. Entscheidend ist, dass man für den lokalen Test nicht $T_0\cap F^B$, sondern den konstanten **Projektionsraum** $T_{0,B}=\chi_B T_0$ nehmen darf. Tatsächlich gilt $T_{0,B}\otimes F\subset \mathcal Q_B:=D_B^2 M_B$ (hier $D_B$ die Restriktion der Normierungszeile D). Grund: $\mathcal Q\cap F^\Omega=D^2M_\Omega$ zerfällt nach denselben Blöcken. Daraus folgt nicht $\chi_B T_0\subset T_0$; eine solche Aussage wird nicht benutzt.

**hergeleitet (Prosa)** — (Brent/Symmetrie/SC) Für $\tilde Z=D Z$ gilt $E_i\tilde Z\subset T_0\otimes F$ (R8 B.1). Für $V_{\lambda,B}=\chi_B D cH_\lambda$ gilt somit

$$V_{\lambda,B}\subset L_{p,B}:=\ker\big(v\mapsto(E_i v\bmod T_{0,B})_{i=0}^2\big).$$

Setze $L_{c,B}=\bigcap_{i=0}^2\ker(A_i\bmod T_{0,B})\cap\bigcap_{i=0}^2\ker(B_i\bmod T_{0,B})$ (konstant, nach F erweitert) und $\kappa_{p,B}=\dim L_{p,B}-\dim L_{c,B}$. Der Kern des B-Teils des Büschels auf $L_{p,B}$ ist genau $L_{c,B}$. Da $T_{0,B}\subset\mathcal Q_B$, verschwindet $B_0$ modulo $\mathcal Q_B$ auf $L_{c,B}$. Die rohe Skalierung $D_B^2[b_0c h]=[B_0Dch]$ liefert

$$t_B\le\dim V_{\lambda,B}-\dim(V_{\lambda,B}\cap L_{c,B})\le\kappa_{p,B}.\tag{BL2}$$

Insbesondere $t_\lambda\le\min\{\kappa_p,\sum_B\kappa_{p,B}\}$. Das ist die fehlende zulässige Lokalisierung des Büscheltests. Der lokale Test kann wegen der Vergrößerung des Zielkerns grober als der globale sein. Weder $\kappa_p=\sum\kappa_{p,B}$ noch eine allgemeine Kappe $\sum\kappa_{p,B}\le d_\Omega/4$ folgt daraus. Dies respektiert das in Fable §2.6 und V-R9 genannte Hindernis. Es wird keine Ableitung des Blockindikators oder eine Konstanz von $M_B$ angenommen.

### 1.3 Lokale Defektrang-Kappe, auch bei vielen Blöcken

**hergeleitet (Prosa)** — (Brent/FE/Symmetrie) Definiere

$$T_{i,B}:D_B^{\rm def}\to W_B,\ [v]\mapsto[a_iv],\qquad C_{i,B}:J\to D_B^{\rm def},\ j\mapsto[\chi_Bc_i j].$$

Der gemeinsame Kern von $T_{1,B},T_{2,B}$ ist null. Aus $(a_ic_k-a_kc_i)j\in K''\cap F^\Omega$ folgt $T_{i,B}C_{k,B}=T_{k,B}C_{i,B}$. Sei $\mathscr C_B=C_{1,B}J+C_{2,B}J$. Falls $g=0$, gilt $K'=S$; schreibe daher $\kappa(h)=j_0+a_1j_1+a_2j_2$. Nach (1a) und Symmetrie ist

$$F_{\lambda,B}(h)=-T_{\lambda,B}\big(C_{1,B}j_1+C_{2,B}j_2\big),\qquad T_{\lambda,B}=T_{1,B}+T T_{2,B}.$$

Das gilt für jede Hebung der Darstellung. Insbesondere

$$\boxed{t_B\le\operatorname{rk}(T_{\lambda,B}|_{\mathscr C_B})\le\delta_B\quad(g=0).}\tag{BL3}$$

Für $g>0$ beschränke zunächst auf $H^0=\{h\in H_\lambda:\kappa(h)\in S\}$. Die Kodimension $g_\lambda$ ist höchstens g. Auf $H^0$ gilt dieselbe Rechnung, daher $t_\lambda\le g_\lambda+\sum_B\operatorname{rk}(T_{\lambda,B}|_{\mathscr C_B})$. Der zusätzliche g-Anteil wird nur einmal bezahlt, nicht einmal je Block. Ohne diese Einschränkung ist (BL3) für einen einzelnen Block bei $g>0$ nicht hergeleitet.

## 2. Die duale Regel und die neue Lokalisierung für jedes d (Kontrollpunkt 1)

### 2.1 Lokalisierung auf den tatsächlichen projektiven Spann

**hergeleitet (Prosa)** — (SC/FE/$d_Y=0$) Hier sei $d_Y=0$, aber g und $d_\Omega$ beliebig. Es gilt $K''|_Y=K'|_Y=:S_Y$, daher $a_iS_Y\subset S_Y$. Mittels Interpolation auf den Y-Fasern ist $S_Y=\bigoplus_y S_y$ mit $S_y=\chi_y S_Y$. Auf Y sind die Projektivpunkte konstant (FE). Für eine beliebige Zeilenform $L_B$ mit $L_B(M_B)=0$ erweitere zunächst mit null auf den übrigen Ω-Stellen. Die erweiterte Form annulliert $M_\Omega$ und kann deshalb zu $L\in(K'')^\perp$ auf $F^r$ fortgesetzt werden (Einbettung $F^\Omega/M_\Omega\hookrightarrow F^r/K''$).

**hergeleitet (Prosa)** — Sei $E_B^L$ die Menge der Ω-Fasern, auf denen $L_B$ nicht identisch null ist, und $\Pi_B^L$ ihr affiner Spann in der Karte $a_0=1$ über F. Für eine Y-Faser y außerhalb dieses Spanns existiert eine affine Funktion $f(a)=f_0+f_1a_1+f_2a_2$, die auf $\Pi_B^L$ verschwindet und auf y nicht null ist. Dann annulliert $fL$ den Raum $K'$, weil $fK'\subset K''$. Auf Ω ist $fL=0$. Also annulliert die Y-Restriktion von $fL$ den gesamten Raum $S_Y$. Wegen dessen direkter Faserzerlegung folgt $f(y)L|_y(S_y)=0$, mithin $L|_y(S_y)=0$. Diese auf y getragene Teilform annulliert sogar $K''$, da dessen Y-Restriktion gerade $S_Y$ ist. Man kann sie also von L abziehen. Wiederhole dies für alle y außerhalb des Spanns. Es folgt

$$\boxed{\operatorname{supp} L\subset\operatorname{supp} L_B\ \cup\ \{t\in Y:(a_1(t),a_2(t))\in\Pi_B^L\},\qquad L\in(K'')^\perp.}\tag{BL4}$$

Der Wert auf jedem Ω-Vektor bleibt unverändert. Kein globaler Stabilisator $a_\mu$ von $K''$ wird vorausgesetzt. Für $d_Y>0$ entfällt genau die Faserstabilität bzw. die Gleichheit der beiden Y-Restriktionen; diese Lokalisierung ist dann nicht verfügbar. Damit ist AT5 im reinen d-Stratum auf jeden Block und sogar jede einzelne duale Form ausgedehnt.

### 2.2 IT3 und die volle Rechteckregel

**hergeleitet (Prosa)** — (Brent/T7/SC) Sei zunächst $l\in\mathcal Q^\perp$ beliebig, ohne Annahme an d oder g. Die entsprechenden Zeilen sind $R_i=lE_i\in C^\perp$. Die Minorenrelation liefert

$$R_i B_k j=R_k B_i j\qquad(j\in J).\tag{2a}$$

Bei einer konstanten linken Richtung r, für welche $A_r,B_r$ auf $\operatorname{supp}l$ proportional sind (also $sA_r+tB_r=0$ mit $s,t\in F_0$, nicht beide null), ist $B_r$ dort ein einziges skalares Vielfaches von $E_r$ über F, auch wenn beide Zeilen an einzelnen Stellen null sind. Wegen $E_rJ\subset C$ gilt $R_iB_rJ=0$ für alle i. Aus (2a) folgt $R_rB_iJ=0$. Da auch $R_rC=0$, gibt T7 $R_r=0$. An jeder Stelle des Trägers von l sind also $A_r=B_r=0$ (Transzendenz von z). Das ist IT3, hier direkt aus den vollen Brent-Ausgaben nachvollzogen.

**hergeleitet (Prosa)** — (Brent/Symmetrie/T7) Noch stärker: Eine beliebige konstante Relation auf dem Träger

$$u(A_t)+v(B_t)=0\quad(t\in\operatorname{supp}l),\qquad u,v\in(F_0^3)^*,$$

zwingt **sowohl u als auch v, beide Rohspalten auf dem Träger zu annullieren**. Sind u,v abhängig, folgt das aus IT3 für die gemeinsame Richtung. Sind sie unabhängig, bezeichne nach konstantem linkem Basiswechsel die Richtungen $-v,u$ als Zeilen 0,1, so dass $A_1=B_0$ auf dem Träger. Die ursprüngliche Normierungszeile D und die Form l werden nicht geändert. Die Symmetrie (2a) und T7 gelten auch für die transformierten Rohzeilen (invertibler Wechsel der Ausgabekomponenten). Auf dem Träger gilt $B_0+z B_1=E_1$. Also

$$0=R_i E_1J=R_i(B_0+z B_1)J=(R_0+zR_1)B_iJ.$$

T7 ergibt $R_0+zR_1=0$. An jeder Trägerstelle folgt aus $l(E_0+z E_1)=0$ durch Koeffizientenvergleich

$$A_0+2zB_0+z^2B_1=0.$$

Bei $2\ne0$ verschwinden $A_0,B_0,B_1$ und wegen $A_1=B_0$ auch $A_1$. Bei $2=0$ verschwinden zunächst $A_0$ und $B_1$. **Wende jetzt IT3 nochmals an**, auf die transformierte Zeile 1 mit $B_1=0$ auf dem Träger. Es folgt $lE_1=0$, also $A_1=0$ dort, somit auch $B_0=0$. Damit gilt in beiden Charakteristiken dieselbe Schlussfolgerung. Anders als in IT §3 wird für den letzten Schritt weder die feste linke Ebene noch FE auf einer einzigen Rohfaser benötigt.

**hergeleitet (Prosa)** — (Lineare Algebra/Brent) Setze $V_l=\operatorname{span}_{F_0}\{A_t,B_t:t\in\operatorname{supp}l\}$. Der Spann $R_l=\operatorname{span}_{F_0}\{(A_t,B_t):t\in\operatorname{supp}l\}$ liegt in $V_l\oplus V_l$. Wäre er echt kleiner, so gäbe es eine nichtnullte Linearform $(u,v)$ auf $V_l\oplus V_l$, die ihn annulliert. Nach Fortsetzung der Formen auf $F_0^3$ erzwingt die vorstehende Rechnung $u|_{V_l}=v|_{V_l}=0$, Widerspruch. Somit

$$\boxed{R_l=V_l\oplus V_l\simeq V_l\otimes F_0^2.}\tag{BL5}$$

Die Konstantheit von $A_t,B_t$ wird beim Koeffizientenvergleich gebraucht, die Rationalität der Koeffizienten von l schadet nicht: Jede nichtnullte Komponente $l_t$ darf in F gekürzt werden. Das Bild des Rechteckraums unter $(A,B)\mapsto A+zB$ ist ganz $V_l\otimes F$. Folglich ist der projektive Spann der normierten a-Punkte auf dem Träger von l **konstant über dem Grundkörper**. BL5 gilt sogar für Formen ohne aktiven Fehler und ohne $d_Y=0$. Die geometrische Blockfolgerung unten braucht dagegen BL4. Das ist die neue Reichweite der dualen Regel.

### 2.3 Folgerungen für die Normalformen aller Blöcke

**hergeleitet (Prosa)** — (BL4/BL5/FE/FP3) Sei wieder $d_Y=0$ und $L_B\ne0$ eine Form auf $W_B$. Setze $l=LD^{-2}$. Die Skalierung ändert den Träger nicht, und BL4 sichert, dass die Y-Punkte den projektiven Spann der Ω-Punkte des Trägers nicht vergrößern. Daher ist bereits dieser Ω-Spann konstant. Da auf dem Träger mindestens eine Ω-Stelle mit Roh-Rang zwei liegt, ist $\dim V_l\ge2$. Insbesondere kann eine solche Form nicht auf einer einzigen Ω-Faser leben: Deren a-Punkt hat projektiven Vektorrang eins, und BL4 lässt wegen FE keine Y-Faser auf demselben Punkt zu.

**hergeleitet (Prosa)** — Für einen Block mit $\tau_B>0$ hat jede Faser mindestens eine Stelle, auf der irgendeine Form aus $M_B^\perp$ nichtnull ist. Andernfalls wäre der ganze Koordinatenraum dieser Faser in $M_B$ enthalten und ihr Indikator würde $M_B$ stabilisieren; das widerspräche der Definition eines mehrfasrigen Stabilisatorblocks. Ein einfasriger Block mit $\tau_B>0$ ist durch den vorigen Absatz ausgeschlossen. Über dem unendlichen F wähle eine Linearkombination der Formen, die auf jeder Faser mindestens eine nichtnullte Komponente hat (Vermeidung endlich vieler echter linearer Unterräume). Ist der Block aktiv, kann die Kombination zudem außerhalb des Kerns der Fehlerabbildung gewählt werden. Auf einer Ω-Faser sind die Rohmatrizen proportional (FE mit transzendenter Scherung). Die gewählte Form trifft daher den gesamten projektiven Spann des Blocks. Wir erhalten für **jeden** Block mit $\tau_B>0$:

| Generischer linker Vektorrang der a-Punkte | notwendige Geometrie bei $d_Y=0$ |
|---|---|
| 1 | unmöglich |
| 2 | feste linke Roh-Ebene; vollständiger Rohspann 4 auf dem Träger der Form einschließlich der benötigten Y-Fasern |
| 3 | kein linker Nullvektor; vollständiger Rohspann 6 auf dem Träger der so gewählten Form |

**hergeleitet (Prosa)** — Dies gibt die FP5-Normalform für beliebiges $\delta_B$, soweit eine linke Nullrichtung existiert: Für Rang zwei ist die linke Nullgerade konstant, also hat ihr primitiver polynomialer Nullvektor Grad null. Bewegte Normalformen Grad 1 und Grad 2 sind bei $d_Y=0$ bereits mit $\tau_B>0$ unvereinbar. Für Rang drei gibt es keinen FP5-artigen linken Nullvektor; hier muss man andere, etwa determinantal definierte Kurvenbedingungen verwenden. Dieser Ausschluss gilt selbst bei $g>0$ und ist stärker als IT4, benötigt aber $d_Y=0$. Ein Block mit $\delta_B=0$ ist unter allen a-Faserfunktionen invariant und daher einfasrig; bei $d_Y=0$ muss dann $\tau_B=0$ gelten. Die Nullbeitragsaussage von FP3 gilt ohnehin ohne $d_Y=0$.

**hergeleitet (Prosa)** — (BL3/Symmetrie) Im reinen d-Stratum sei $\delta_B=1$ und $t_B>0$. Identifiziere $D_B^{\rm def}$ mit F. Die Symmetrie $T_{1,B}C_{2,B}=T_{2,B}C_{1,B}$ und der positive Beitrag erzwingen, dass die beiden Bildvektoren der T-Abbildungen abhängig sind. Eine nichttriviale Richtung $a_\mu$ stabilisiert somit $M_B$. Lokal mit null außerhalb B fortgesetzt gehört sie zur Stabilisatoralgebra und ist auf B konstant. Die a-Punkte von B sind folglich kollinear. Nach BL4–BL5 liegt B in einer **festen** Roh-Ebene, gleichgültig wie viele andere aktive Blöcke es gibt. Nichtkollineare Einzeldefektblöcke haben $t_B=0$; ein globaler Einzeldefekt ist nicht mehr Voraussetzung. Dies ist die lokale Version des FP4/IT4-Ausschlusses.

## 3. Momenten- und Trägerbudgets für beliebige Blockgrößen

### 3.1 Sieben Momente auf jeder beitragenden Geraden

**hergeleitet (Prosa)** — (Brent/SC/FE/BL4) Sei $g=d_Y=0$ und B kollinear, mit beliebigem $\delta_B$. Wähle $h\in H_\lambda$ und $L_B\in M_B^\perp$ mit $L_B(\chi_Bb_0ch)\ne0$, und L wie BL4. Die gerichtete Koordinate x trennt generisch alle Fasern, die auf der Geraden liegen; auf dem Träger sind $a_1,a_2$ affin in x. Sei $G_L(v)_e=\sum_{t\in e}L_t v_t$ für die Fasern e im Träger und $V=G_L(J)$. Wie AT gelten $L(x^kj)=0$ ($k=0,1,2$), $L(cj)=0$ und $L(x^2\kappa(h))=0$. Der letzte Schritt benutzt $x\kappa(h)\in K'+Z$ aus (1a), nicht $d=1$.

**hergeleitet (Prosa)** — Auf dem Träger ist $\kappa(h)=j'_0+xj'_1$ mit $j'_0,j'_1\in J$, da $K'=S$. Somit $L(x^3j'_1)=0$ und $L(xcj'_1)=L(c\kappa(h))=-L(b_0ch)\ne0$. Die Form $j\mapsto L(x^3j)$ ist nicht null: $cJ\subset K''=JP_2(a)$, daher ließe ihr Verschwinden auch $L(xcJ)=0$ folgen (auf der Geraden sind sämtliche Grad-2-Produkte Polynome in x vom Grad höchstens zwei). Die beiden Formen $x^3$ und $xc$ sind somit auf V unabhängig. Dies ersetzt die Einzeldefekt-Identifikation über eine einzige Form ψ in AT §3.1. Weiter annullieren $1,x,x^2,c$ den Raum V und sind unabhängig (sonst wäre c quadratisch in x, oder es gäbe zu wenige x-Werte). Weil $xh\in J$, annullieren alle sechs Zeilen $1,x,x^2,x^3,c,xc$ den Vektor $G_L(h)$. Dagegen ist $\langle b_0c,G_L(h)\rangle\ne0$. Daher

$$\boxed{\operatorname{rk}_E(1,x,x^2,x^3,c,xc,b_0c)=7\quad\text{für jede aktive duale Form auf einer Geraden}.}\tag{BL6}$$

Hier ist E der Faserträger von L. FE ist wesentlich: Die c-Produkte sind auf Ω faserkonstant und auf Y null, auch wenn $b_0$ dort nicht faserkonstant ist. Keine Division durch 2. Das ist AT7 in beliebiger Defektschicht, solange $g=d_Y=0$. Der Grad-1-Teil ist inzwischen durch BL5 ausgeschlossen; der Grad-0-Teil liefert für alle kollinearen Blöcke einen Test unabhängig von $\delta_B$.

**hergeleitet (Prosa)** — Die drei Formen $x^3,xc,b_0c$ sind auf V unabhängig (die dritte ist auf $G_L(h)$ nichtnull, die ersten beiden sind dort null). Zudem hat $V\to F^E/V$, $u\mapsto xu\bmod V$, Rang mindestens zwei, weil die auf V verschwindenden Zeilen $x^2,c$ die unabhängigen Formen $x^3,xc$ erzeugen. Damit gilt wie IT13 $\dim G_L(S)=\dim(V+xV)\ge5$. Auch diese Aussage benötigt keinen globalen Einzeldefekt.

### 3.2 Lokaler IT-Y-Test und nichtkollineare Momentenmatrix

**hergeleitet (Prosa)** — (Brent/FE/BL4–BL6) Sei B ein aktiver Block mit $\delta_B=1$ und genau drei Ω-Summanden auf drei verschiedenen Fasern. Der Beweis von IT §§4.1–4.4 ist nun vollständig lokal: $\dim M_B=2$, $N_B=Z_B$ eindimensional; der aktive gerichtete Vektor hat auf allen drei Stellen nichtnullte Komponenten, da sonst b0 auf seinem Träger affin in x interpolierbar wäre. Aus $cJ_B\subset M_B$ und den unabhängigen Restriktionen von $h,xh$ folgt $cJ_B=M_B$ ($J_B=\chi_BJ$). Aus $c\pi(J)|_B\subset M_B$ folgt $\pi(J)|_B\subset J_B$. Damit ist $J_B$ konstant, $\mathcal Q_B=\Delta_{0\lambda}|_B\,J_B$ eine konstante Ebene. Wäre $U_B=\chi_BU\ne0$, so wäre $U_B=Z_B=N_B$; dann wäre $D_B Z_B=\chi_B(C\cap F^\Omega)$ konstant. Aus $D_B(D_B Z_B)\subset\mathcal Q_B$ würde per Koeffizientenvergleich $B_0(D_B Z_B)\subset\mathcal Q_B$ folgen, entgegen Aktivität. Also $U_B=0$. Dies ist IT8/IT9 ohne die globale Annahme $d=1$.

**hergeleitet (Prosa)** — Weil die B-Restriktion des konstanten Ω-Kerns null ist, sind die konstanten Liftkarten $F_{y,B}:C_y\to F_0^B$ wohldefiniert, wobei $C|_Y=\bigoplus_y C_y$ in Rohkoordinaten (aus $d_Y=0$ und den konstanten Y-Punkten). Eine nichtnullte konstante Form $l_B$, die $\mathcal Q_B$ annulliert, hat alle drei Komponenten nichtnull (sie annulliert die beiden unabhängigen Vektoren $D_B^2\zeta,D_B^2 x\zeta$ mit $\zeta$ voll getragen). Für jeden Lift aus $C_y$ liefert $(E_i-a_i(y)D)C_y^{\rm lift}\subset\mathcal Q\cap F^\Omega$ die IT10-Gleichungen per Koeffizientenvergleich. Die drei Rohmatrizen auf B sind unabhängig (sonst wäre b0 auf B affin in x). Damit liegt das Bild von $F_{y,B}$ unter $v\mapsto\sum_{t\in B}(l_B)_t v_t\alpha_t$ in der dreidimensionalen Roh-Hyperebene geschnitten mit $F_0y\otimes F_0^2$. Die Kappe ist null außerhalb der festen Ebene, eins auf der Ebene, mit höchstens einer möglichen Rang-eins-Ausnahmefaser der Rohrelation, dort zwei. Zusammen mit $\dim G_L(S)\ge5$ ergibt sich genau IT14:

$$5\le\sum_{y\text{ auf der Ebene von B}}\operatorname{rk} F_{y,B}\le b_Y(B)+\mathbf1_{\{\text{Rang-eins-Ausnahmefaser vorhanden}\}}.\tag{BL7}$$

Für die linke Ungleichung benutzt man, dass der aggregierte Y-Wert eines einzelnen Faserlifts durch die B-Werte bestimmt ist (L annulliert S); der Liftkern hat B-Wert null. Vier einfache Y-Fasern reichen nicht. Die Rang-eins-Ausnahme benötigt wirklich zwei Kopplungsrichtungen. Dies gilt bei beliebig vielen anderen Blöcken, nicht nur bei $d_\Omega=1$. Es ist nicht zulässig, die lokalen Ränge derselben Y-Faser über mehrere Blöcke als unabhängige Y-Dimensionen zu addieren.

**hergeleitet (Prosa)** — (Brent/FE, zunächst beliebiges g, $d_Y=0$) Für jeden Block und jede aktive Form auf ihm liefert eine allgemeine Momentenmatrix eine notwendige Bedingung. Sei E der tatsächliche Faserträger ihrer Fortsetzung aus BL4, $\mathcal P_2$ der Raum der Polynome in $a_1,a_2$ vom Gesamtgrad höchstens zwei. Setze

$$\mathscr R_E=\operatorname{ev}_E\big(\mathcal P_2+x\mathcal P_2+\operatorname{span}\{c_1,c_2,xc_1,xc_2\}\big).$$

Alle diese Funktionen annullieren $G_L(h)$, denn $h,xh\in J$ und $P_2J,c_iJ\subset K''$. Aktivität erzwingt also

$$b_0c|_E\notin\mathscr R_E.\tag{BL8}$$

Diese Prüfung auf der gesamten Menge B plus zulässiger Y-Fasern genügt für einen Ausschluss, falls $b_0c$ dort im genannten Spann liegt. Die Verwendung von x ist charakteristikfrei; in Charakteristik 2 werden keine Taylor-Quadrate gestrichen. Die Fasergröße spielt für diesen Test keine Rolle.

**hergeleitet (Prosa)** — Ein kleiner geometrischer Zusatz zu BL8: Bei höchstens vier verschiedenen Fasern separiert $1,x,x^2,x^3$ alle Werte. Bei fünf nichtkollinearen Fasern separiert $\mathcal P_2+x\mathcal P_2$ alle Punkte: Zu einem Zielpunkt paare zwei der übrigen vier Punkte so, dass ihre Gerade den Zielpunkt vermeidet; eine zweite affine Gerade tötet einen dritten Punkt, die x-Niveaugerade tötet den vierten. Das Produkt liegt in $\mathcal P_2+x\mathcal P_2$ und ist am Zielpunkt nichtnull. Bei sechs Punkten ohne fünf kollineare gilt dasselbe: Gruppiere die fünf übrigen Punkte nach ihren Geraden durch den Zielpunkt. Jede Gruppe hat höchstens drei Elemente. Töte zunächst einen Punkt aus einer maximalen Dreiergruppe (oder beliebig, falls alle Gruppen höchstens zwei Elemente haben) mit einem x-Niveaufaktor. Die verbleibenden vier können zu zwei Paaren aus jeweils verschiedenen Gruppen gepaart werden. Ihre beiden Verbindungsgeraden vermeiden den Zielpunkt. Wieder erhält man ein separierendes Produkt. Damit muss in der reinen d-Schicht ein aktiver nichtkollinearer Faserträger mindestens sechs Punkte haben; bei genau sechs müssen fünf davon kollinear sein. Für einen kollinearen Träger gilt ohnehin BL6 mit sieben Punkten. Dies sind Trägerbedingungen, keine universelle d-Kappe.

### 3.3 Wie man lokale Trägerbedingungen in Rangkappen umsetzt

**hergeleitet (Prosa)** — Sei $\mathscr A_B\subset M_B^\perp$ ein Komplement zum Kern der Abbildung $L_B\mapsto L_B\circ F_{\lambda,B}$ nach $H_\lambda^*$. Dann $\dim\mathscr A_B=t_B$, und jede nichtnullte Form darin ist aktiv. Verschwindet jede mögliche aktive Form, die auf einer vorgegebenen Menge I von Ω-Fasern null ist, nach BL6 oder BL8, so ist die Restriktion $\mathscr A_B\to(F^I)^*$ injektiv. Daher $t_B\le\sum_{e\in I}|e|$ (oder der tatsächliche Rang der Restriktion, falls bekannt). Insbesondere im reinen d-Stratum, bei einfachen Ω-Fasern und kollinearem B mit $b_Y(B)$ Y-Fasern auf seiner Geraden, folgt

$$t_B\le\max\{0,b_B+b_Y(B)-6\}.$$

Falls die rechte Seite mindestens $b_B$ ist, ist die Aussage bereits trivial. Andernfalls setzt man entsprechend viele Ω-Koordinaten null und benutzt BL6 auf den verbleibenden höchstens sechs Fasern. Für nichtkollineare einfache Ω-Blöcke folgt analog die Kappe $\max(0,b_B+b_Y(B)-5)$ mit allen Y-Fasern in der affinen Spannweite von B. Der Test mit sechs Punkten ohne fünf kollineare kann diese Kappe weiter verbessern. Für mehrfach besetzte Ω-Fasern muss der tatsächliche Preis des Nullsetzens einer Faser benutzt werden, nicht pauschal eins.

## 4. Eine summierbare Verlustzeile (Kontrollpunkte 1 und 3)

**hergeleitet (Prosa)** — (BL1–BL8) Definiere im reinen d-Stratum einen lokalen ganzzahligen Preis $f_B$ als Minimum der verfügbaren Kappen:

$$f_B=\min\{\delta_B,\tau_B,\operatorname{rk}(T_{\lambda,B}|_{\mathscr C_B}),\max(0,b_B-2)\delta_B,\kappa_{p,B},\text{verfügbare Trägerkappen aus §3}\}.$$

Setze $f_B=0$, wenn ein Nulltest greift: affines b0; nichtkollinearer Einzeldefekt; kollineare Momentenmatrix mit Rang kleiner sieben; ausgeschlossene einfache Drei-Faser-Kopplung; oder BL8 auf allen zulässigen Fasern. Bewegte kollineare Blöcke mit $\tau_B>0$ existieren bei $d_Y=0$ nach BL5 nicht. Falls für einen Block keine zusätzliche Trägerkappe vorliegt, wird der letzte Eintrag im Minimum weggelassen. Dann gilt unabhängig von der Anzahl der Blöcke

$$\boxed{t_\lambda\le\sum_B f_B\le d_\Omega,\qquad d_\Omega-t_\lambda\ge(d_\Omega-\sum_B\delta_B)+\sum_B(\delta_B-f_B).}\tag{BL9}$$

Die erste Klammer ist der nicht durch $\delta_B$ erfasste Anteil des Ω-Defekts; die zweite ist der tatsächliche lokale Verlust. Die Zeile behandelt extensive $d_\Omega$, nicht lediglich kleine d. Insbesondere folgt (9) bei $4\sum f_B\le d_\Omega$, und (9′) bei $12\sum f_B\le3d_\Omega+15e+4h^*+2\nu$. Das sind strukturabhängige **hinreichende** Bedingungen. Beispiel: Wenn die gesamte Summe der δ-Werte der nicht ausgeschlossenen Blöcke höchstens $d_\Omega/4$ ist, gilt (9) unabhängig von den Faserzahlen dieser Blöcke. Falls alle Einzeldefektblöcke nichtkollinear sind und die übrigen Blöcke höchstens ein Viertel des d-Budgets tragen, greift diese Aussage bei beliebig großem d. Umgekehrt wird für beliebig viele beitragende feste Ebenen mit $f_B=\delta_B=1$ noch kein lokaler Verlust erzwungen.

**hergeleitet (Prosa)** — (R8 C.1–C.3/AG §2.1) Nur bei $2\ne0$ ergibt die Verwertung in (7a)

$$3m+3d_\Omega+15e+4h^*+2\nu\le 8(5r-24m)+12t_\lambda\le8(5r-24m)+12\sum_B f_B.$$

Somit liefern die eben genannten hinreichenden Bedingungen $r\ge39m/8$ für die betreffenden Verfahren. Die Fälle mit $t_\lambda=0$ sind im reinen Stratum sogar durch die R8-C.1-Kombination mit $c=0$ abgedeckt ($161/33$). FP7 bietet eine zusätzliche, nur odd verfügbare Abrechnung über $t_W$; keine neue Abschätzung für $t_W$ ist hier hergeleitet. Für $2=0$ sind BL1–BL9 weiterhin gültig, aber diese Verwertung von (7a) ist nicht automatisch zulässig (Wegekarte §5). Keine neue allgemeine Steigung.

**offen** — Für einen allgemeinen Fortschritt müsste der rechte Verlustterm in BL9 mindestens $3d_\Omega/4$ erreichen (oder durch die übrigen Größen der Zeile (9′) ergänzt werden). Die fehlende Information ist gerade eine gemeinsame Kostenabschätzung der aktiven festen Ebenen und der Blöcke mit $\delta_B\ge2$. Die lokale Büschelzahl $\kappa_{p,B}$ ist nun zulässig definiert, aber sie ist bislang nicht durch einen festen Bruchteil von $\delta_B$ beschränkt. V-Q1 und V-K1 warnen zu Recht vor der Verwendung der symmetrischen Quadratik bzw. einer oberen Kettenwachstumskappe als unterer Verlustschranke. Diese Argumente werden nicht verwendet.

## 5. Der neue Kleinfall $d_\Omega=2$ (Kontrollpunkt 2)

### 5.1 Zwei Einzeldefektblöcke

**hergeleitet (Prosa)** — Sei $d=d_\Omega=2$, $g=d_Y=0$. Wenn $\sum\delta_B\le1$, folgt sofort $t_\lambda\le1$ aus BL3. Gibt es zwei Blöcke mit $\delta_B=1$, können nur Blöcke auf festen kollinearen Roh-Ebenen aktiv sein (§2.3, BL6). Jeder der beiden hat Rang höchstens eins. Wenn einer der beiden nichtkollinear ist oder die notwendigen Momenten-, Rohspann- oder einfachen Y-Kopplungsbedingungen nicht erfüllt, ist $t_\lambda\le1$; wenn beide ausgeschieden sind, ist $t_\lambda=0$. Sind beide aktiv, ist der globale Rang genau zwei dann und nur dann, wenn die beiden eindimensionalen Fehlerbildfunktionen auf demselben $H_\lambda$ unabhängig sind. Das folgt aus BL1. Proportionalität dieser Funktionen ist aus den vorliegenden Relationen nicht hergeleitet.

**offen** — Beide aktiven Blöcke können nur in festen linken Ebenen liegen und benötigen je mindestens sieben relevante Fasern. Sind ihre festen Ebenen verschieden, haben die beiden projektiven Geraden höchstens einen gemeinsamen Y-Punkt. Sind sie gleich, können viele Y-Fasern gemeinsam benutzt werden. Selbst bei zwei einfachen Drei-Ω-Faser-Blöcken liefert BL7 nur zwei lokale Fünf-Dimensionen-Budgets, nicht notwendig zehn unabhängige Y-Dimensionen. Für jedes y ist der Rang der gemeinsamen Liftkarte $C_y\to F^{B_1}\oplus F^{B_2}$ durch $\dim C_y$ beschränkt, aber seine Gleichheit mit der Summe der beiden Einzelränge fehlt. Die Gleichzeitigkeit der beiden aktiven Fehler ist die konkrete Restlücke. Keine der beiden Konstellationen ist als echtes Verfahren mit $t_\lambda=2$ konstruiert.

### 5.2 Ein Block mit zwei Defektdimensionen: reguläre Zweidimensionalität

**hergeleitet (Prosa)** — (Brent/Symmetrie, $g=d_Y=0$) Angenommen $t_\lambda=2$. Schreibe $V_d=K''/(K'\oplus Z)\cong M_\Omega/(U\oplus Z)$, $\dim V_d=2$. Definiere globale $T_i([v])=P(a_iv)$ und $Q_{ik}(j)=[a_i a_kj]\in V_d$. Die T-Abbildungen sind wohldefiniert, da $a_i(K'\oplus Z)\subset K''$. Die $Q_{ik}J$ spannen $V_d$, weil $K''=JP_2$. Wähle neben x eine unabhängige Richtung $y=a_\mu$ (z.B. $\mu=(0,1)$). Die Faktorisierung analog BL3 gibt $t_\lambda\le\operatorname{rk}T_\lambda$; folglich ist $T_\lambda$ injektiv. Die kubische Symmetrie der Produkte ergibt

$$T_\mu Q_{\lambda\lambda}=T_\lambda Q_{\lambda\mu},\qquad T_\mu Q_{\lambda\mu}=T_\lambda Q_{\mu\mu}.\tag{5a}$$

Sei $V_0=\{v\in V_d:T_\mu v\in\operatorname{im}T_\lambda\}$ und $A_0=T_\lambda^{-1}T_\mu$ auf $V_0$. Nach (5a) liegen die Bilder von $Q_{\lambda\lambda},Q_{\lambda\mu}$ in $V_0$, und die nächsten Bilder werden durch $A_0$ gewonnen. $Q_{\lambda\lambda}\ne0$, denn sonst wären durch Injektivität auch $Q_{\lambda\mu},Q_{\mu\mu}=0$, im Widerspruch zum Spann von $V_d$. Dieser Schluss gilt auch bei $2=0$, da $x^2,xy,y^2$ eine Basis des homogenen quadratischen Polynomraums bilden (invertibler Wechsel der linearen Variablen, keine Polarisation durch Division durch 2). Wäre $\dim V_0=1$, so würde $\operatorname{im}Q_{\lambda\lambda}=V_0$ und $A_0 V_0\subset V_0$ gelten. Dann lägen alle drei quadratischen Bilder in $V_0$, erneut Widerspruch. Also $V_0=V_d$ und

$$\boxed{T_\mu=T_\lambda A\quad\text{mit }A\in\operatorname{End}(V_d),\quad\dim V_d=2.}\tag{BL10}$$

Falls $A$ skalar ist, stabilisiert $y-Ax$ ganz $K''$; alle beitragenden Blöcke sind kollinear. Falls A nichtskalar ist, hat es nach algebraischer Erweiterung zwei verschiedene Eigenwerte oder einen Jordanblock; für eine Eigenrichtung des skalaren Büschels $T_\mu-\alpha T_\lambda$ ist der Rang eins. Dieser lineare algebraische Schritt beansprucht keinen Körperwechsel der Roh-Normalform; BL5 wurde bereits über dem jeweiligen Grundkörper hergeleitet.

**hergeleitet (Prosa)** — Bei einem einzigen Block mit $\delta_B=2$ und $t_B=2$ ist die natürliche Abbildung $V_d\to M_B/N_B$ ein Isomorphismus (surjektiv durch Blockzerlegung, beide Seiten Dimension zwei); alle übrigen δ-Werte sind null. Somit überträgt sich BL10 auf diesen Block. Insbesondere muss $\operatorname{rk}T_{\lambda,B}=2$ und $\mathscr C_B=D_B^{\rm def}$ gelten. Sobald einer dieser Ränge kleiner ist, folgt $t_\lambda=t_B\le1$. Ein nichtkollinearer solcher Block im Vollrangfall hat nichtskalaren A. Das ist eine notwendige zusätzliche Kopplung gegenüber dem abstrakten Symmetrietest von Fable, aber noch kein Ausschluss.

### 5.3 Determinantenkurve im dualen Raum

**hergeleitet (Prosa)** — (Diagonalmultiplikation/BL3) Schreibe $\mathcal L_B=M_B^\perp$ als Zeilenraum auf B, Dimension $\tau_B$. Die Rangzunahme $\dim(\mathcal L_B+x\mathcal L_B)-\dim\mathcal L_B$ ist genau $\operatorname{rk}T_{\lambda,B}$: Restriktion auf $M_B$ identifiziert den Quotienten der multiplizierten Dualformen mit dem Bild der dualen T-Abbildung. Im Vollrangfall $\operatorname{rk}T_{\lambda,B}=\delta_B=2$ ist dies bereits die gesamte gemeinsame Zunahme durch beide Multiplikatoren. Also $y\mathcal L_B\subset\mathcal L_B+x\mathcal L_B$. Für eine Basis $L_1,\ldots,L_{\tau_B}$ des Zeilenraums gibt es Matrizen N,M über F mit

$$y\mathbf L=N\mathbf L+xM\mathbf L,\qquad\operatorname{rk}M\le2,\quad\mathbf L=(L_1,\ldots,L_{\tau_B})^{\mathsf t}.$$

Für die Rangkappe wähle einen zweidimensionalen Ergänzungsraum zum Kern der Abbildung $L\mapsto xL\bmod\mathcal L_B$; für jedes y-Multiplikat kann die x-Hebung in dieser Ergänzung erfolgen. Daraus folgt für jeden Faserpunkt von B, auf dem irgendeine Dualform nichtnull ist,

$$\boxed{p_B(x,y):=\det(yI_{\tau_B}-N-xM)=0.}\tag{BL11}$$

Jede Faser eines nichttrivialen Blocks hat eine solche Dualform (§2.3). $p_B$ ist nicht das Nullpolynom (monisch in y); sein Grad in x ist höchstens $\operatorname{rk}M\le2$ (Determinantenmultilinearität), in y höchstens $\tau_B$. Bei $\tau_B=2$ ist es eine Konik, eventuell entartet. Die Aussage verallgemeinert sich mit derselben Rechnung zu $\deg_x p_B\le\delta_B$ bei vollem gerichteten Multiplikationsrang. Sie braucht keine Annahme an die Konstanz der Koeffizienten von p in z. Insbesondere handelt es sich nicht automatisch um eine feste Roh-Konik.

**hergeleitet (Prosa)** — (Brent/$d_Y=0$/BL4-Idee) Die Basisformen können sogar gleichzeitig so fortgesetzt werden, dass ihre Y-Träger auf derselben Determinantenkurve liegen. Erweitere sie mit null auf den anderen Ω-Blöcken und dann beliebig nach $(K'')^\perp$. Der Vektor der Formen $y\mathbf L-N\mathbf L-xM\mathbf L$ verschwindet auf Ω und annulliert $K'$, weil Multiplikation mit x oder y den Raum $K'$ nach $K''$ abbildet. Für jede Y-Faser e ergibt dies im Quotienten der Zeilen auf e modulo $S_e^\perp$ die Gleichung $(y(e)I-N-x(e)M)[\mathbf L|_e]=0$. Falls $p_B(x(e),y(e))\ne0$, sind alle Komponenten null in diesem Quotienten, daher annullieren die entsprechenden Y-Teilformen $K''$. Man kann sie entfernen. So erhält man eine gemeinsame Fortsetzung mit

$$\operatorname{supp}\mathbf L\subset B\cup\{t\in Y:p_B(x(t),y(t))=0\}.\tag{BL12}$$

Dies ist eine Matrixversion der BL4-Lokalisierung. Bei $\tau_B=2$ und $t_B=2$ ist jede nichtnullte lokale Dualform aktiv; alle ihre Fortsetzungen können auf die genannte Konik eingeschränkt werden. In diesem Fall hat M die charakteristische Polynomform der in BL10 erhaltenen Endomorphismusstruktur (bis Basiswechsel/Transposition), insbesondere ist M skalar genau dann, wenn A skalar ist. Nichtkollineare Fälle mit nichtskalarem M bleiben offen, einschließlich irreduzibler Konik, entarteter Konik und höherer dualer Dimension $\tau_B>2$. BL5 gibt zusätzlich den vollen Rohspann 6 für eine Form mit nichtkollinearem Ω-Träger, schließt aber eine Konik mit solchem Rohspann nicht aus. Ein allgemeines FP5-artiges lineares Nullraumargument kann in diesem Zweig nicht eingesetzt werden.

### 5.4 Ergebnis der Zweifallprüfung

**hergeleitet (Prosa)** — Zusammenfassung (alle algebraischen Kappen charakteristikfrei):

| δ-Verteilung bei $d_\Omega=2$ | erreichte Kappe bzw. Restfall |
|---|---|
| Summe δ = 0 | $t_\lambda=0$ |
| Summe δ = 1 | $t_\lambda\le1$; Aktivität nur auf fester Ebene mit BL6 |
| zwei δ = 1 | $t_\lambda\le1$ wenn mindestens ein Block ausscheidet, sonst mögliche unabhängige Fehler auf zwei festen Ebenen offen |
| ein δ = 2, kollinear | bewegte Gerade unmöglich; feste Ebene; $t_B\le1$ bei Rangverlust in BL3 oder bei einfachen Ω-Fasern und höchstens sieben relevanten Gesamtfasern; größerer Vollrangfall offen |
| ein δ = 2, nichtkollinear | $t_B\le1$ bei Rangverlust in BL3; bei einfachen Ω-Fasern und höchstens sechs relevanten Gesamtfasern ebenso; Vollrangfall nur unter BL10–BL12 und Rohspann-/Momententests, sonst offen |

**hergeleitet (Prosa)** — Die vom Auftrag genannte schwächere Zielkappe $4t_\lambda\le2d_\Omega+2$ bedeutet bei $d_\Omega=2$ tatsächlich $t_\lambda\le1$. Sie ist nicht gleichbedeutend mit (9), denn dieses fordert im reinen d-Stratum $t_\lambda=0$. Für (9′) reicht bei $t_\lambda=1$ die Zusatzbedingung $15e+4h^*+2\nu\ge6$, bei $t_\lambda=2$ braucht man $15e+4h^*+2\nu\ge18$. Keine dieser Restbedingungen wird automatisch aus der δ-Verteilung gefolgert.

## 6. Extensive Gegenprobe und Grenzen des lokalen Defektpreises (Kontrollpunkt 3)

### 6.1 Echte, beliebig oft wiederholbare Blöcke außerhalb des reinen d-Stratums

**übernommen (Quelle)** — AG §3 gibt ein echtes Verfahren mit $m=15,r=151,g=64,d_\Omega=23,d_Y=9,\tau=1$ und $t_\lambda=t_{\rm all}=\kappa_p=1$ an, einschließlich voller Brent-Prüfung in den dort gemeldeten Körpern bzw. Rahmen. Dies ist der ausdrücklich verlangte Prüfstein. Die Quelldaten werden übernommen, nicht neu numerisch reproduziert. AG §3 beschreibt einen aktiven kollinearen Rohblock vom Grad 0, dessen Hilfsraum durch Auslagerung von Kernvektoren auf Schulbuchspalten gekoppelt wird. Die exakten Identitäten des dortigen Verfahrens, nicht eine abstrakte FP3-Realisierung, sind Grundlage des folgenden Kopienarguments.

**hergeleitet (Prosa)** — (FP3/lineare Algebra) Weil $\sum\tau_B=1$, gibt es genau einen Block $B_*$ mit $\tau_{B_*}=1$; alle anderen tragen nichts bei. Also $t_{B_*}=1$. Der gemeinsame Multiplikationsrang $\delta_{B_*}$ ist höchstens $2\tau_{B_*}=2$, da die Abbildung $M_{B_*}\to W_{B_*}^2$ Kern $N_{B_*}$ hat. Wegen FP3 muss $\delta_{B_*}>0$ sein. Damit gilt in diesem echten Verfahren zwingend $t_{B_*}=1>\delta_{B_*}/4$. Welcher der beiden δ-Werte genau vorliegt, ist aus den erlaubten Daten nicht bestimmbar. Die Aussage gilt für die gemeldete Rahmenmessung; ich behaupte keine zusätzliche symbolische Rangprüfung des Originalverfahrens.

**hergeleitet (Prosa)** — (Brent/SC/FE) Man kann aus diesem Verfahren beliebig viele Kopien auf disjunkten Spaltengruppen der rechten Matrix bilden. Um zufällige gemeinsame a-Fasern zwischen Kopien auszuschließen, transformiere vor dem Zusammenfügen in der k-ten Kopie die konstanten Rohzeilen durch $G_k$ mit Zeile 0 unverändert, Zeile 1 plus $s_k$-mal Zeile 0 und Zeile 2 plus $u_k$-mal Zeile 0, wobei die $s_k,u_k$ neue unabhängige Konstanten sind. Erweitere den Konstantenkörper entsprechend. Für die Rohmatrizen bedeutet dies $A^{(k)}=G_k A$, $B^{(k)}=G_k B$. Wähle die neue Ausgabeabbildung $(G_k^{-\mathsf t}\otimes I_m)W_{\rm out}$ in der Spaltengruppe. Dann liefern die vier Brent-Familien wieder genau $e_i\otimes\xi$ bzw. null, denn $W_{\rm out}(A_i^{(k)}p\xi)=G_k^{\mathsf t}e_i\otimes\xi$ und analog für $B_i^{(k)}q\xi$. Die anderen Ausgaben sind null. Über verschiedene Spaltengruppen gibt es keine Kreuzterme, da p,q und die Ausgaben auf diesen Gruppen getragen sind. Dies ist eine vollständige algebraische Ausgabeidentität der zusammengesetzten Familie unter den exakten Ausgangsdaten; kein neues Verfahren muss durch bloßes Nullinklusionstesten angenommen werden.

**hergeleitet (Prosa)** — (SC/FE) C, Q und D sind innerhalb jeder Kopie unverändert. Die normierten a-Punkte werden lediglich um $(s_k,u_k)$ verschoben; $c_i,b_0$ bleiben gleich, und $x$ ändert sich um einen Skalar, so dass $H_\lambda$ und der projizierte Fehler gleich bleiben. Die Übersetzung trennt die Faserwerte verschiedener Kopien (Wahl algebraisch unabhängiger Konstanten). Die Gesamtstrukturen sind direkte Summen, einschließlich H, Q, Z, Ω und Y; die Ränge, Defekte und $\tau$ addieren sich. Die Kopienindikatoren sind daher Stabilisatorindikatoren, die nun auch auf den globalen Fasern konstant sind. Es entstehen k verschiedene aktive Blöcke mit je $t_B=1$ und $\delta_B\in\{1,2\}$, die Fehlerbilder zwischen Kopien sind unabhängig. Es gilt

$$ (m,r,g,d_\Omega,d_Y,t_\lambda,\tau)=(15k,151k,64k,23k,9k,k,k).$$

Damit ist $\sum_{\rm aktiv}(4t_B-\delta_B)\ge2k$ extensiv. Die unbedingte lokale Kappe $t_B\le\delta_B/4$ (oder $t_B\le c\delta_B$ mit $c<1/2$) ist also mit echten Ausgaben außerhalb des reinen d-Stratums unvereinbar. Auch eine Kappe $t_\lambda\le c\tau$ mit $c<1$ ist ausgeschlossen, wie schon AG/V-R9 zeigen. Aber (9) lautet hier $4k\le4\cdot9k+32k+3\cdot64k=260k$, bleibt also klar erfüllt. Die Beispielrechnung verletzt weder die neuen reinen d-Blocktests noch die allgemeine Rangschranke. Sie demonstriert, warum der lokale Preis nicht ohne weitere Kopplung universell sein kann.

**offen** — Ein solcher extensiver Gegenbeleg **im reinen d-Stratum** fehlt. Die obige Wiederholung addiert g und $d_Y$, sie kann sie nicht verkleinern. Selbst ein einzelner reiner aktiver Block mit $4t_B>\delta_B$ würde (9) für die ganze Zerlegung nicht notwendigerweise verletzen: Es kann unbenutzte δ-Anteile anderer Blöcke, den in BL9 ausgewiesenen Rest $d_\Omega-\sum\delta_B$ oder Rangabhängigkeiten der Fehler geben. Erst ein vollständiges reines Verfahren mit $4t_\lambda>d_\Omega$ gäbe durch diese Kopienkonstruktion sofort eine extensive Verletzung. Genau deshalb sind die beiden offenen Typen (feste aktive Ebene mit kleinem δ; mehrdimensionaler voller Rang, insbesondere die nichtkollineare Konik) mit ihren globalen Kopplungsdaten zu untersuchen, nicht nur als lokale Rohformen.

### 6.2 Getrennte lokale Multiplikationsmodelle für δ = 2

**hergeleitet (Prosa)** — Zur Kontrolle der Reichweite von BL11 habe ich drei exakt rationale **abstrakte** Blockmodelle konstruiert. Sie sind keine Brent-Verfahren, erfüllen nicht sämtliche Relationen zu J, $\pi$, Z und T7 und werden nicht als Gegenbeispiele ausgegeben. Sei $t=1,\ldots,6$, $\mathcal L=\langle(1)_t,(t)_t\rangle$, $M_B=\ker\mathcal L$, $N_B=\ker(\mathcal L+\mathcal L x+\mathcal L y)$; setze nur für den lokalen FP3-Test $Z_B=N_B$. Im Hyperbelfall wähle $x=t+1/t$, $y=1/t$, $b_0=t^3$; im Parabelfall $x=t^2$, $y=t$, $b_0=t^4$. Im Geradenfall nehme $\mathcal L=\langle1,t^2\rangle$, $x=t$, $y=0$, $b_0=t^4$. Alle drei haben $\delta_B=\tau_B=2$, $\operatorname{rk}T_x=2$ und $\operatorname{rk}(Z_B\to W_B,\zeta\mapsto[b_0\zeta])=2$. Ihre lokalen Stabilisatoralgebren sind nur die Skalare: Ist f ein Multiplikator, der die duale Ebene stabilisiert, liegt f wegen $1\in\mathcal L$ selbst in $\mathcal L$, und die Multiplikation des zweiten Erzeugers erzwingt den nichtkonstanten Koeffizienten null (Unabhängigkeit von $1,t,t^2$ bzw. $1,t^2,t^4$). Daher ist jedes Modell tatsächlich ein einzelner Stabilisatorblock im abstrakten Sinn.

**hergeleitet (Prosa)** — Die Rechnung im Anhang liefert die Koniken $y^2-xy+1=0$, $y^2-x=0$ und $y^2=0$, mit diagonaler, nichttrivialer Jordan- bzw. skalarer Steigungsmatrix M. Der erste und zweite Fall sind nichtkollinear. Damit können die reine Stabilisatorgeometrie, die gemeinsame Wachstumskodimension zwei und die Koniknormalform allein einen lokalen FP3-Rang zwei nicht ausschließen. Da keine tatsächliche gerichtete Syzygie mit vollständigen Brent-Faktoren realisiert wird, folgt daraus keine Aussage $t_\lambda=2$ für ein echtes Verfahren. Die Ausgabeidentitäten in §6.1 stammen dagegen aus einer gemeldeten echten Konstruktion und zeigen dort den Preisfehler außerhalb des reinen d-Stratums.

## 7. Prüfsteine und Bilanz (Kontrollpunkt 4)

**übernommen (Quelle)** — Die aus AT §4, IT §7 und Opus KP7 entnommenen vier Charakteristik-2-Vergleichsprofile lauten (alle $g=d_Y=0$, $d=d_\Omega=1$, über der in den Quellen genannten Erweiterung $\mathbb F_{2^{12}}$):

| Profil | Häufigkeit | m | r | n | $\dim H_\lambda$ | $t_\lambda$ |
|---|---:|---:|---:|---:|---:|---:|
| #3 | 15 | 5 | 26 | 1 | 1 | 0 |
| #6 | 1 | 6 | 31 | 0 | 1 | 0 |
| #8 | 1 | 6 | 32 | 1 | 1 | 0 |
| #16 | 15 | 8 | 41 | 2 | 2 | 0 |

**hergeleitet (Prosa)** — Kompatibilität: BL1–BL5 nutzen vollständige Brent-Identitäten, SC, FE und, wo ausdrücklich genannt, $d_Y=0$; sie machen keine Aussage $H_\lambda=0$. BL6–BL8 setzen für die notwendigen Momenten- und Trägerbedingungen einen nichtnullten Fehler voraus; diese Voraussetzung fehlt in allen vier Profilen. BL10–BL12 für den Zweidefekt-Vollrangfall treffen auf diese Einzeldefektprofile nicht zu. Insbesondere bleibt #6 mit $n=0$, $\dim H_\lambda=1$ zulässig. Der Faktor 2 in §2.2 wird in Charakteristik 2 nicht invertiert, sondern durch IT3 ersetzt. Es wurde keine odd-Fehlerkopplung auf diese vier Profile übertragen. Die logische Verträglichkeit ist gegeben; die vier konkreten Zerlegungen wurden nicht neu ausgeführt. Die direkte Quelle AG-Kurz ist diesmal nicht auf der Leseliste; die Daten stammen aus den erlaubten AT/IT- und Opus-Berichten.

**hergeleitet (Prosa)** — Kompatibilität mit AG §3: Der gemeldete Fall mit $t_\lambda=t_{\rm all}=\kappa_p=\tau=1$ hat $g=64,d_Y=9$. BL3 wird bei g>0 nur auf $H^0$ verwendet und der g-Anteil separat bezahlt; BL4 ist wegen $d_Y>0$ nicht anwendbar; BL5 ist mit einem vollen Rohspann verträglich. BL2 erzwingt nur $\kappa_{p,B_*}\ge1$. Keine neue Aussage fordert einen relativen Verlust von τ. Vielmehr liefert §6.1 eine echte Kopienfamilie desselben Tests. Keine separate Faktorprüfung der AG-Konstruktion in diesem Bericht.

| Kontrollpunkt | Ergebnis |
|---|---|
| 1: Blockzerlegung, Summierbarkeit, IT3/AT5 | **hergeleitet (Prosa)** — BL1–BL9: exakte gemeinsame Rangformel, lokales Minorenbüschel, Defektrang-Kappe, lokale Y-Fortsetzung, volle Rechteckregel, lokale Momenten- und Kopplungstests; bedingte extensive Verlustzeile. **offen** — universeller Viertelverlust. |
| 2: $d_\Omega=2$ | **hergeleitet (Prosa)** — Ausschlüsse und Kappen in §5; neue notwendige Zweidimensionalitäts- und Kurvenform BL10–BL12. **offen** — beide aktiven festen Ebenen; ein Block mit vollem Rang zwei und großem Träger. |
| 3: Wachstum | **hergeleitet (Prosa)** — echte Kopienfamilie außerhalb des reinen Stratum mit lokalem Preisfehler; abstrakte Zweidefektmodelle. **offen** — reines Gegenverfahren oder extensive gemeinsame Verlustschranke. |
| 4: Prüfsteine | **hergeleitet (Prosa)** — logisch verträglich, keine neue numerische Brent-Reproduktion. |

**offen** — Der nächste mathematisch entscheidende Satz ist eine der beiden folgenden Formen: (i) für $g=d_Y=0$ die globale Kopplung $4\operatorname{rk}(F_{\lambda,B})_B\le d_\Omega$ unter Berücksichtigung der in BL9 ausgewiesenen versteckten Defekte und der unabhängigen Y-Liftbilder, oder (ii) die schwächere Budgetform $12\operatorname{rk}(F_{\lambda,B})_B\le3d_\Omega+15e+4h^*+2\nu$. Ein lokaler Ausschluss nur des verbleibenden d=2-Falls ist nicht hinreichend. Ein neuer Ansatz ist, die durch BL12 lokalisierten dualen Formen gleichzeitig gegen die konstanten Y-Liftkarten und die vollständige T7-Ausgabezerlegung zu koppeln. Die dafür benötigte Summenrankabschätzung der gemeinsamen Liftkarten ist noch nicht verfügbar; eine Gleichsetzung ihrer Ränge mit der Summe der Projektionen wäre genau die unzulässige Unabhängigkeitsannahme aus §5.1.

**hergeleitet (Prosa)** — Abbruchkriterium der Wegekarte §7 Punkt 2: Die neue BL9-Zeile ist strukturell extensiv, aber nicht universell stark genug. Der bloße Ausschluss bewegter Geraden oder eines Zweidefekttyps ist kein Steigungserfolg. Es gibt weder eine neue allgemeine Schranke $39/8$ noch eine allgemeine Verbesserung der bisherigen Steigung aus diesem Bericht. Das echte AG-Beispiel zeigt, dass eine rein lokale Rechnung ohne den Preis der übrigen Defekte grundsätzlich zu stark wäre.

## 8. Anhang: ausgeführte exakte Rechnung und Rohausgabe

**hergeleitet (Prosa)** — Das folgende Skript verwendet SymPy mit exakter rationaler Arithmetik. Die drei geometrischen Modelle betreffen ausschließlich §6.2. Die AG-Zahlen sind die arithmetische Kontrolle des analytischen Kopienarguments aus §6.1, keine erneute Brent-Faktorprüfung. Der Code ist vollständig und reproduziert die folgenden Ausgaben.

```python
import sympy as s
from fractions import Fraction

def basis(mat):
    return s.Matrix.hstack(*mat.nullspace())

def check(name, X, Y, b, W):
    M = basis(W)
    Wplus = s.Matrix.vstack(W,W*X,W*Y)
    N = basis(Wplus)
    WX = s.Matrix.vstack(W,W*X)
    # Coefficients W*Y = N0*W + A0*W*X (unique since rank WX=4)
    coeff = WX.T.gauss_jordan_solve((W*Y).T)[0].T
    N0, A0 = coeff[:,:2], coeff[:,2:]
    print(name)
    print('dim M, dim N, delta, tau =', M.cols,N.cols,M.cols-N.cols,W.rows)
    print('rk W+Wx, rk W+Wx+Wy =', WX.rank(),Wplus.rank())
    print('N0 =', N0.tolist(), 'A0 =', A0.tolist(), 'charpoly =',A0.charpoly().as_expr())
    print('rank W*b*N =', (W*b*N).rank(), 'rank stacked moments =',s.Matrix.vstack(Wplus,W*b).rank())
    print('conic det =',s.factor((s.Symbol('y')*s.eye(2)-s.Symbol('x')*A0-N0).det()))
    assert (W*Y-N0*W-A0*W*X).is_zero_matrix

u = list(map(s.Rational,range(1,7)))
W = s.Matrix([[1]*6,u]); X0=s.diag(*u); Y0=s.diag(*[1/t for t in u]);
check('hyperbola',X0+Y0,Y0,s.diag(*[t**3 for t in u]),W)
check('parabola',X0**2,X0,s.diag(*[t**4 for t in u]),W)
W2=s.Matrix([[1]*6,[t*t for t in u]])
check('line',X0,s.zeros(6),s.diag(*[t**4 for t in u]),W2)
print('AG copy budgets: n, m, r, g, dOmega, dY, t, 4t, RHS(9), t/dOmega')
for n in [1,2,4,10]:
    m,r,g,dO,dY,t=15*n,151*n,64*n,23*n,9*n,n
    print(n,m,r,g,dO,dY,t,4*t,4*dY+dO+dY+3*g,Fraction(t,dO))
```

**hergeleitet (Prosa)** — Rohausgabe:

```text
hyperbola
dim M, dim N, delta, tau = 4 2 2 2
rk W+Wx, rk W+Wx+Wy = 4 4
N0 = [[0, -1], [1, 0]] A0 = [[1, 0], [0, 0]] charpoly = lambda**2 - lambda
rank W*b*N = 2 rank stacked moments = 6
conic det = -x*y + y**2 + 1
parabola
dim M, dim N, delta, tau = 4 2 2 2
rk W+Wx, rk W+Wx+Wy = 4 4
N0 = [[0, 1], [0, 0]] A0 = [[0, 0], [1, 0]] charpoly = lambda**2
rank W*b*N = 2 rank stacked moments = 6
conic det = -x + y**2
line
dim M, dim N, delta, tau = 4 2 2 2
rk W+Wx, rk W+Wx+Wy = 4 4
N0 = [[0, 0], [0, 0]] A0 = [[0, 0], [0, 0]] charpoly = lambda**2
rank W*b*N = 2 rank stacked moments = 6
conic det = y**2
AG copy budgets: n, m, r, g, dOmega, dY, t, 4t, RHS(9), t/dOmega
1 15 151 64 23 9 1 4 260 1/23
2 30 302 128 46 18 2 8 520 1/23
4 60 604 256 92 36 4 16 1040 1/23
10 150 1510 640 230 90 10 40 2600 1/23
```

## 9. Leseprotokoll und Offenlegung

**übernommen (Quelle)** — Die Auftragsdatei wurde zuerst vollständig gelesen. Die folgenden freigegebenen Texte/Abschnitte wurden am fixierten Commit verwendet (die sechs zuletzt genannten mathematischen Quelldateien liegen unter `erkundung/steigung-150-31/quadratisch/`):

| Datei | Umfang | Blob |
|---|---|---|
| `CLAUDE.md` | ganz | `a50ce44b9114b81d01f26ba003c4298376d18aed` |
| `versuche/README.md` | ganz | `c98707232e41f9e2475a1ca9b5ad47c3f6b0ca6e` |
| `versuche/V-R9-relativer-rangverlust.md` | ganz | `c506359b000c2460f74ac511fc8ff7ddec0f305e` |
| `versuche/V-Q1-diagonalkern-rang-drei.md` | ganz | `0d1bbcd4139da6c8e54d14bd6955f206bdce358c` |
| `versuche/V-K1-koszul-kette-untere-schranke.md` | ganz | `1c2f5cdad0216d3f69a874498fb33dec4580fed4` |
| `erkundung/chatgpt-wegekarte-steigung-fuenf.md` | §§1.3, 5, 6.1, 7 | `c6ed2ac1760a5780b7f6ad9753c0070d508f9421` |
| `chatgpt-atomtest-rangschranke.md` | ganz | `494cbc60ad9c33c1be05a22dabb7fe2465717e71` |
| `chatgpt-atomtest-iteration.md` | ganz | `1ded4481d1d4fc883afa46565e00203b73a975ab` |
| `opus-gegenlesung-atomtest.md` | ganz | `d1ef32584b6e8e6fc8a3037b9b39298dfd549c24` |
| `chatgpt-8-rangschranke.md` | B.1–B.5, C.1–C.3 | `64f617eb9b4c6c0747fce8ac881ebd4b44239537` |
| `antigravity-rangschranke.md` | §§2–4 | `e87a41eef078ec70724bd3b09b70373d48f54fb4` |
| `fable-rangschranke.md` | §§2.5–2.6 | `2b959fda717b5ad915ccd87812ef6b7400e3f3bb` |

**hergeleitet (Prosa)** — Zur Bestimmung der Abschnittsgrenzen wurden bei den freigegebenen Dateien die Überschriften aufgelistet (technisch ganze Datei geladen, nur die angegebenen Bereiche inhaltlich verwendet). Lange Ausgaben wurden bei Bedarf in kleinere Abschnitte aufgeteilt. Die optionale Grenzanalyse wurde nicht erneut benötigt. Keine Datei der Sperrliste wurde geöffnet, auch nicht `opus-gegenlesung-iteration.md`; `PROTOKOLL.md` wurde nicht nachgeladen, da es nicht zur konkreten Positivliste gehört. Kein Schreibzugriff auf GitHub, keine Subagenten, keine Fremdmodellaufrufe, keine Statusänderung. Die Arbeit liefert ausschließlich diese Datei.

**übernommen (Quelle)** — Offenlegung im Sinn von `CLAUDE.md`: Allgemeiner früherer Projektkontext und die eigenen vorigen Atomtests waren im Gespräch verfügbar. Die mathematischen Eingaben sind auf die freigegebenen Quellen dieses Auftrags beschränkt; keine gesperrte Prüf- oder Statusdatei war Grundlage der Rechnungen. Die neue Rechteckregel, ihre Lokalisierung, die Zweidefektreduktion und die summierbare Abschätzung sind eigene Prosaherleitungen und noch nicht unabhängig gegengelesen.
