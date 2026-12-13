Außerhalb der Stufen, ungeprüft, kein Status.

# Moonshot IV – ein gerichteter Ableitungsquotient und die Steigung 2626/541

13.12.2026. Nur lesend, keine Repo-Änderung, kein Lean, keine Suche nach Zerlegungen, kein LP-Sweep. Schwerpunkt Charakteristik ≠ 2.

## 0. Ergebnis und genaue Reichweite

**Hergeleitet (Prosa, unabhängig gegenzulesen).** Im gemeinsamen bewegten Rahmen gilt eine neue homogene Rangzeile

$$6B+5q_Y\le 11(g+2d)+11g+4v+4h_*.$$

Sie benötigt weder die Minimalindextheorie noch einen Vergleich dreier bewegter Rahmen noch die globale konstante Koeffizientenlokalisierung aus Moonshot I–III. In Kombination mit den vorhandenen Zeilen N11 und N15 aus `Slope558.lean` ergibt sie

$$\boxed{39390m\le8115r\quad(\operatorname{char} K\ne2),\qquad R_K(\langle3,2,m\rangle)\ge\left\lceil\frac{2626m}{541}\right\rceil.}$$

Die Steigung ist 4,853974121996303…; bisheriger Lean-Eingang 1626/335 = 4,853731343283582…, privater Vorgänger Moonshot III 162966/33575 = 4,853790022338049…. Der Gewinn gegenüber dem Lean-Eingang beträgt exakt 44/181235. Der neue Beweis ist strukturell wesentlich kürzer als Moonshot III und unabhängig von dessen Minimalbasis- und Dreirahmenargumenten. Er übernimmt allerdings die dortige einfache Trägerschranke und die vorhandenen Rahmenlemmata. Keine Behauptung einer externen Priorität oder Optimalität.

Sogar folgende gewichtete Fassung folgt (sämtliche Größen werden unten definiert):

$$8115r-39390m\ge255g+115v+3100e+1145h_*+240a_*+330T+60R_\lambda+40t_{\rm plane}+20\kappa+40\alpha+40\beta.$$

Hier ist $R_\lambda=\dim u_\lambda(E)$ (kein Tensorrang). Die vier zusätzlichen nichtnegativen Größen $t_{\rm plane},\kappa,\alpha,\beta$ sind gerichtete Dimensionsdefekte (insbesondere ist der neue t_plane nicht das alte t_lambda aus der 39/8-Route). Bei maximaler guter Richtung gilt $2R_\lambda\ge T$, sodass insbesondere die beiden T-Terme durch $360T$ ersetzt werden können. Für die Steigung genügt das Weglassen sämtlicher nichtnegativer Terme.

**Gerechnet:** ganzzahlige symbolische Zertifikatsprüfung, Bruchvergleich und ein neues skalares Grenzprofil. Kein numerischer Test wird als Beweis der geometrischen Zeile ausgegeben.

**Offen:** Unabhängige Gegenlesung, insbesondere der konstanten Fehlerkernidentität und der Abrechnung des Ableitungsquotienten in §4; keine Lean-Formalisierung. Der Charakteristik-2-Zweig wird nicht neu bilanziert; die geometrische Zeile selbst verwendet keine Division durch 2. Die alten sowie die neuen Gleichheitsprofile sind nur notwendige Dimensionsmodelle und keine Verfahren.

## 1. Quellen und Lesestand

Repo `Justus42/matmul-rank-n2m`, main, fixierter Lesestand [`17a6452607da5ddbbd0b7dea0221414554f65017`](https://github.com/Justus42/matmul-rank-n2m/tree/17a6452607da5ddbbd0b7dea0221414554f65017), Merge #1098. Keine Änderungen. Gelesen und mit den Vorgängern verglichen:

- `erkundung/steigung-150-31/lean/paket-558-115/Slope558.lean`, Blob `4305ed0853beaf61de6edd50c8be3ab9042f3558`: N11, N15 und bisheriges ungerades Zertifikat. Die Datei ist gegenüber dem Stand von Moonshot III unverändert.
- `lean/YangBounds/SlopeDimensions.lean`, Blob `3eb9387932ffa7e7ac5c539e7d095b801b163299`: Definitionen der fünf Defekte, DIM1/DIM2 und Nichtnegativität.
- `erkundung/steigung-150-31/lean/paket-558-115/SlopeBrentImage.lean`, Blob `5119ae04fa2430223ce1970a37ca9775e848d99d`: gerichtete Fehler, `direction_errors`, voller erster Fehler und Y-Budget.
- `erkundung/char2-allgemein/chatgpt-restprofile-9-11.md`, Blob `10ebea5591342bb266e09d2c31850e46e205096a`, §§0,3: Trägerrechnung RP, Dimensionsformeln und voller Paarraum.
- `erkundung/steigung-150-31/quadratisch/chatgpt-ecke-deltaA-vier.md`, Blob `f92d914d7d2d170a8b269fb5bd724aad08f8aeca`, §1: warum die RP-Identitäten nicht von d=1 abhängen; gute Richtung und bekannte Kappen.
- Private Vorgängerdateien `chatgpt-moonshot-polgrad-ab-kopplung.md`, `chatgpt-moonshot-ii-ausgabelokalisierung.md`, `chatgpt-moonshot-iii-polgrad-traegerschnitt.md`. Letztere vollständig erneut gelesen. Ihre polynomiale Fehlerdarstellung und ihr Trägerschnitt werden hier eigenständig ausgeschrieben, die übrigen Minimalbasis-/Lokalisierungsschritte nicht benutzt.

Die alten Rahmenlemmata sind Eingänge aus den genannten Quellen, nicht hier vollständig aus ihren Lean-Beweiskörpern neu verifiziert. Alle neuen Rechnungen finden in einem einzigen Rahmen statt; das vermeidet die empfindliche Invarianzfrage in Moonshot III §4.1.

## 2. Notation und übernommene Rangbudgets

Über einem durch konstante Erweiterung hinreichend großen Körper k sei F=k(z). Nullsummanden dürfen entfernt werden. Wie zuvor bezeichnen $A_t,B_t\in k^3$ die beiden linken Spalten, $p_t,q_t\in k^m$ die beiden rechten Zeilen; $\Gamma_0:k^r\to k^{3m}$ ist die konstante Ausgabeabbildung. Aus den vier Brent-Blöcken folgt, in der üblichen Vektorisierung,

$$\Gamma_0(Ap)=\Gamma_0(Bq)=I_{3m},\qquad \Gamma_0(Aq)=\Gamma_0(Bp)=0.$$

Sei $C_0=\ker\Gamma_0$, $D=A_0+zB_0$ (diagonal, überall invertierbar im gewählten generischen Rahmen), $a_i=(A_i+zB_i)/D$, $b_i=B_i/D$, $a_0=1$, $c_i=b_i-a_i b_0=a_i'$. Die Indizes 0,1,2 sind linke Zeilenindizes. Alle Produkte von Vektoren in F^r sind koordinatenweise. $Q=q-zp$ ist injektiv (beispielsweise folgt dies aus $\Gamma_0(B_i Q\xi)=e_i\otimes\xi$). Setze $J=\operatorname{im}Q$, $\pi_J(Q\xi)=p\xi$.

$K'=D^{-1}(C_0\otimes F)$, $S=J+a_1J+a_2J\subset K'$, $K''=K'+a_1K'+a_2K'$. $\Omega$ ist der Träger der linken Rang-zwei-Formen und $Y$ sein Komplement. $U=K'\cap F^\Omega$, $u=\dim U$. Die Bezeichnung $F^\Omega$ meint Nullfortsetzung ins volle F^r.

$$H=\{h\in J:a_1h,a_2h\in J\},\qquad W=\{h\in H:a_1h,a_2h\in H\}.$$

$n=\dim H$, $s=\dim W$, $v=n-s$. Die volle Syzygie im bewegten Rahmen besteht aus $j=(j_0,j_1,j_2)\in J^3$ mit $\sum a_i j_i=0$; ihre Dimension ist $\rho$. $\Theta(j)=\sum b_i j_i$. $h_*=\rho-3n+s$ ist nichtnegativ. Insbesondere

$$\rho=2n+v+h_*.$$

Wie in Slope558: $g=\dim K'-\dim S$, $d=\dim K''-\dim K'-\rho$, $e$ der dort definierte Defekt, $x=5r-24m$, $y=g+2d$. Übernommen:

$$x=v+g+2d+2e+h_*,\qquad 5s=3m-8x+10g+15d+15e+5h_*.$$

Äquivalent, durch Einsetzen von DIM1:

$$y=x-v-2e-h_*,\qquad 10s=6m-x+5g-15v-5h_* .\tag{DIM'}$$

$\psi(h)=(\pi_J(h)+b_0h)|_\Omega$, $E=\ker\psi|_H$, $B=\dim\psi(H)$, $T=\dim(u_1(E)+u_2(E))$, $a_*$ der Rang des geordneten ersten Fehlerpaares auf E, $q_Y$ der Rang der Y-Einschränkung des vollen ersten Brent-Fehlers. Wichtig: $T$ ist hier die Dimension EE, nicht die Dimension von $W\cap E$.

Die vorhandenen Zeilen N11 und (in Charakteristik ≠2) N15 lauten:

$$2s+B+a_*+2T\le6y,\tag{N11}$$
$$5s\le6B+6v+q_Y+3T.\tag{N15}$$

Die bisherige Zeile N7 ($B+T+q_Y\le2y$) wird nur zur Randkontrolle herangezogen, im neuen Zertifikat nicht benötigt.

### 2.1 RP: erlaubter Paarraum

Setze $Z=\Theta(J^3_0)\subset F^\Omega$, $d_\Omega=\dim(K''\cap F^\Omega)-u-\rho\le d$, $q_{\rm quot}=\dim(F^\Omega\bmod K'')\le g+d$. Der letzte Vergleich ist die alte Kappe aus RP §0; er ist nicht mit der neuen Fehlergröße $q_Y$ zu verwechseln. Definiere $c=g+d_\Omega+q_{\rm quot}$, also $c\le y+g$. Aus dem alten Trägerbudget und der Y-Summenidentität $F^Y=K'_Y+b_0K'_Y$ (hier $K'_Y$ als Restriktionsbild) folgt

$$\Delta_A=r+|\Omega|-6m=u+c,\qquad \ell_0=\dim\{f_Y\in K'_Y:b_0f_Y\in K'_Y\}=c-u.$$

Der volle erlaubte Paarraum

$$\mathscr D=\{(f,w)\in (K')^2:w_Y=b_0f_Y\}$$

hat Dimension $2u+\ell_0=\Delta_A$; die beiden Omega-Lifts sind frei um U. Alle tatsächlichen Brent-Paare liegen darin; insbesondere $q_Y\le\ell_0$. Dies ist das volle D, nicht der im neueren Lean-Code verwendete engere DS mit erster Komponente in S. Die Verwendung des größeren Raums ist zulässig und etwas schwächer. Zusammen:

$$\dim\mathscr D=\Delta_A=u+c,\quad u+q_Y\le c\le y+g.\tag{RP}$$

### 2.2 Gute Richtung, ohne scherabhängigen Wechsel

Innerhalb der beiden letzten linken Zeilen darf eine konstante gute Richtung als neue Zeile 1 gewählt werden. Wir benötigen $c_1|_\Omega$ überall nichtnull. Zusätzlich darf $R_\lambda=\dim u_1(E)$ maximal gewählt werden; dann $2R_\lambda\ge T$. Beide Bedingungen sind offene Rangbedingungen in der konstanten Richtung und nach Erweiterung von k gemeinsam erfüllbar: ein nichtnulliges Polynom über k(z) kann nicht auf sämtlichen Elementen des unendlichen k verschwinden. H, W, B, T, $a_*$ und der volle erste Fehlerraum bleiben bei diesem konstanten Basiswechsel der letzten zwei Richtungen unverändert, da D und b0 unverändert bleiben, die Multiplikatoren linear kombiniert werden und der Syzygiendomänenwechsel invertierbar ist. Für das bloße Zertifikat genügt jede konstante gute Richtung, ohne Maximalitätsannahme. Im Folgenden ist $\lambda=1$ diese Richtung.

## 3. Konstanter Fehlerkern und ein einziger Projektionsraum

**Hergeleitet.** Schreibe die volle Syzygie in rohen Eingabekoordinaten als

$$\mathcal K=\ker_F P(z)\subset (F^m)^3,\qquad P(z)=P_0+zP_1+z^2P_2,$$

mit t-ter Zeile $(A_t+zB_t)\otimes(q_t-zp_t)$, also $P_0=Aq$, $P_1=Bq-Ap$, $P_2=-Bp$. Jede Koeffizientenmatrix ist $C_0$-wertig. Der Übergang $j_i=Q\xi_i$ ist ein Isomorphismus von $\mathcal K$ auf $J^3_0$, weil $P(z)\xi=D\sum a_i j_i$ und Q injektiv ist.

Für $\xi\in\mathcal K$ und den zugehörigen tatsächlichen Fehler $(f,w)$ gilt

$$Df=\sum_i (A_i+zB_i)p\xi_i-\sum_i B_i Q\xi_i=-P'(z)\xi,\qquad Dw=\sum_i B_i p\xi_i=-P_2\xi.$$

Die Gleichungen $P(z)\xi=P'(z)\xi=P_2\xi=0$ sind äquivalent zu $P_0\xi=P_1\xi=P_2\xi=0$: aus der letzten Gleichung und $P'=P_1+2zP_2$ folgt $P_1\xi=0$, dann $P_0\xi=0$. Das gilt auch in Charakteristik 2. Somit ist der Kern des vollen Fehlerpaares

$$\mathcal K_0\otimes_k F,\qquad \mathcal K_0=\ker_k(P_0,P_1,P_2).\tag{K0}$$

Setze $p_{\rm all}=\dim\mathcal K-\dim_k\mathcal K_0$. Diese Größe ist der tatsächliche Paarbildrang, nicht die rechte Eingabezeile p. Wegen RP ist $p_{\rm all}\le\Delta_A$. Minimalindizes werden nicht gebraucht.

### 3.1 Gerichtete Familie und ihre Paarbilddimension

Schreibe $\xi(h)=Q^{-1}h$ für h∈J. Sei $\mathcal L$ die n-dimensionale gerichtete Familie

$$\mathcal L=\{(-\xi(a_1h),\xi(h),0):h\in H\}\subset\mathcal K.$$

Sie ist in der Tat eine Syzygie, und ihre Parametrisierung ist injektiv. Das Paar auf dieser Familie ist bis auf gemeinsames Minuszeichen $(u_1(h),w_1(h))$; seine Diskrepanz ist $-c_1\psi(h)$. Weil $c_1|_\Omega$ invertierbar ist, hat die Diskrepanz Rang B. Ihr Kern in H ist E. Auf E gilt $w_1=b_0u_1$; daher hat das Paar auf E Rang $R_\lambda$. Rang-Nullität für den Diskrepanzquotienten ergibt exakt

$$p_H:=\dim\mathscr P_H=B+R_\lambda,$$

wobei $\mathscr P_H$ das Paarbild von $\mathcal L$ ist. Insbesondere $p_H\le p_{\rm all}\le\Delta_A$.

### 3.2 Projektion auf die dritte Komponente

Sei $\operatorname{pr}_2:(F^m)^3\to F^m$ die konstante Projektion auf die dritte Komponente und

$$\mathcal K_\lambda=\mathcal K\cap\ker\operatorname{pr}_2,\quad L=\operatorname{pr}_2\mathcal K,\quad L_0=\operatorname{pr}_2(\mathcal K_0)\otimes_k F.$$

$L_0$ ist ein konstanter Unterraum von L; L selbst braucht nicht konstant zu sein. Sei $p_\lambda$ der Paarbildrang auf $\mathcal K_\lambda$. Da $\mathcal L\subset\mathcal K_\lambda$, ist $p_\lambda\ge p_H$. Definiere $t_{\rm plane}=\dim\mathcal K_\lambda-n\ge0$. Rang-Nullität zweimal, auf $\mathcal K$ und auf seinem konstanten Fehlerkern, liefert

$$\dim L=\rho-n-t_{\rm plane}=n+v+h_*-t_{\rm plane},\qquad \dim L-\dim L_0=p_{\rm all}-p_\lambda=:\varepsilon.\tag{P}$$

Wichtig ist die folgende einfache Inklusion:

$$Q^{-1}(H+a_1H)\subset L.\tag{L}$$

Denn für h∈H sind auch $(-\xi(a_2h),0,\xi(h))$ und $(0,\xi(a_2h),-\xi(a_1h))$ echte Syzygien. Ihre dritten Komponenten erzeugen die beiden benötigten Unterräume. Daher ist insbesondere $\mathcal L\subset L\oplus L\oplus0$. Dies ist genau der Grund für die Wahl dieser einen Projektion. Es wird nicht behauptet, dass ganz $\mathcal K_\lambda$ in $L^2\oplus0$ liegt.

## 4. Direkte Ableitungsbilanz in einem kleinen Bildraum

**Hergeleitet.** Setze

$$I=P(z)(L\oplus L\oplus0)\subset C_0\otimes F,\qquad \kappa=\dim\ker(P(z)|_{L\oplus L\oplus0})-n\ge0.$$

Die Nichtnegativität folgt aus $\mathcal L\subset\ker(P|_{L^2\oplus0})$. Aus (P):

$$\dim I=2\dim L-n-\kappa=n+2v+2h_*-2t_{\rm plane}-\kappa.\tag{I}$$

Ferner $D H\subset I$: Für h∈H ist $\xi(h)\in L$, und $P(z)(\xi(h),0,0)=D h$. Es ist nicht erforderlich, dass I unter Ableitungen stabil ist.

### 4.1 Der Ableitungsquotient

Definiere $\partial_L:L\to F^m/L$ durch $x\mapsto x'\bmod L$. Diese Abbildung ist F-linear, obwohl die Ableitung selbst nicht F-linear ist: $(fx)'=f'x+fx'$, und der erste Term liegt in L. Da $L_0$ konstant ist, liegt die Ableitung jedes Elementes von $L_0$ wieder in $L_0\subset L$. Somit

$$\operatorname{rk}\partial_L\le\dim L-\dim L_0=\varepsilon.$$

Für $\xi\in\mathcal L$ liegen beide nichtnullen Komponenten in L. Ihr Ableitungsbild modulo $L\oplus L\oplus0$ besitzt deshalb Rang höchstens $2\varepsilon$. Der Quotientenoperator auf $\mathcal L$ ist F-linear aus demselben Leibnizgrund. Nun gilt für jede Syzygie die echte differenzierte Brent-Gleichung

$$P(z)\xi'=-P'(z)\xi=D f.$$

Modulo I faktorisiert dieser Fehler durch den gerade beschriebenen Ableitungsquotienten. Konkret induziert P eine wohldefinierte F-lineare Abbildung von $(F^m)^2/(L\oplus L)$ nach $F^r/I$ durch Einfügen einer Nullkomponente. Daher

$$\dim\big((D\operatorname{pr}_1\mathscr P_H+I)/I\big)\le2\varepsilon.\tag{Q}$$

Hier ist $\operatorname{pr}_1\mathscr P_H$ die erste Fehlerkomponente f des Paars, nicht die Projektion einer Syzygie. Die Rechnung bezahlt nur den tatsächlich auftretenden Ableitungsquotienten. Sie ist der Ersatz für die gesamte konstante Eingabekoeffizienten-Lokalisierung aus Moonshot III. Weder $L'=L$ noch eine konstante Basis von L wird angenommen.

### 4.2 Trägergewinn des tatsächlichen Fehlerraums

Da $U\times0\subset\mathscr D$, gilt mit $\delta_H=\Delta_A-p_H$:

$$\dim(\mathscr P_H\cap(U\times0))\ge u-\delta_H.$$

Der erste Fehler projiziert diesen Schnitt injektiv auf einen Unterraum von U. Nach Multiplikation mit D und (Q) verbleibt davon in I mindestens die Dimension $u-\delta_H-2\varepsilon$. Also

$$\dim(I\cap D U)\ge u-\delta_H-2\varepsilon.$$

Weil $D H\subset I$, $H\subset K'$ und D invertierbar ist, liefert der Schnitt mit $D H$ innerhalb von I

$$h_\Omega:=\dim(H\cap F^\Omega)=\dim(H\cap U)\ge n+u-\delta_H-2\varepsilon-\dim I.$$

Einsetzen von (I):

$$h_\Omega\ge u-\delta_H-2\varepsilon-2v-2h_*+2t_{\rm plane}+\kappa.\tag{HΩ}$$

Negative rechte Seiten sind unschädlich; es wird kein unzulässiger positiver Schnitt behauptet.

## 5. Der Trägerschnitt und die neue Zeile

### 5.1 Wiederholung des Ableitungslemmas aus Moonshot III

$D U$ ist die Skalenerweiterung des konstanten Kerns $C_0\cap k^\Omega$, weil D diagonal invertierbar ist und den Träger erhält. Daher erhält $\nabla h=D^{-1}(Dh)'$ den Raum U. Für $h\in H\cap F^\Omega$ liegen h und $a_1h$ in U. Mit $a_1'=c_1$ folgt

$$\nabla(a_1h)=c_1h+a_1\nabla h\in U.$$

Folglich $c_1(H\cap F^\Omega)\subset U+a_1U$. Die Abbildung $h\mapsto c_1h\bmod U$ ist auf $H\cap F^\Omega$ injektiv: Denn die echte gerichtete Syzygie $j=(-a_1h,h,0)$ hat $\Theta(j)=c_1h$. Roh gilt $\Gamma_0(D\Theta(j))=(\xi(j_0),\xi(j_1),\xi(j_2))$ durch die Brent-Blöcke $\Gamma_0(Bq)=I$ und $\Gamma_0(Bp)=0$. Falls $c_1h\in K'$ (insbesondere in U), folgt h=0. Damit ist die Injektivität hier direkt aus Brent gezeigt.

Auf der anderen Seite hat $U\to F^r/U$, $x\mapsto a_1x\bmod U$, den Kern mindestens $H\cap F^\Omega$, also Rang höchstens $u-h_\Omega$. Die beiden Rangangaben liefern

$$\boxed{2h_\Omega\le u.}\tag{D}$$

Keine Invarianz von U unter a1 und keine F-Linearität von $\nabla$ wurde angenommen.

### 5.2 Kombination, einschließlich exakter Zusatzdefekte

Aus (D) und (HΩ) folgt

$$u+4t_{\rm plane}+2\kappa\le4v+4h_*+2\delta_H+4\varepsilon.$$

Definiere die nichtnegativen Defekte

$$\alpha=\Delta_A-p_{\rm all},\qquad \beta=p_\lambda-p_H.$$

Dann $\varepsilon=p_{\rm all}-p_\lambda=\delta_H-\alpha-\beta$. Somit die zentrale neue Trägerbilanz

$$\boxed{u+4t_{\rm plane}+2\kappa+4\alpha+4\beta\le4v+4h_*+6(\Delta_A-B-R_\lambda).}\tag{U-IV}$$

Sie ist in einem einzigen Rahmen bewiesen. Insbesondere folgt die einfachere Kappe $u\le4v+4h_*+6(\Delta_A-B)$.

Setze RP ein: $\Delta_A=u+c$, $u+q_Y\le c\le y+g$. Aus (U-IV) ergibt sich erst

$$6B+6R_\lambda+4t_{\rm plane}+2\kappa+4\alpha+4\beta\le5u+6c+4v+4h_*,$$

und damit

$$\boxed{6B+5q_Y+6R_\lambda+4t_{\rm plane}+2\kappa+4\alpha+4\beta\le11y+11g+4v+4h_*.}\tag{N-IV}$$

Dies ist die neue Rangzeile. Sie ist charakteristikfrei, solange der alte bewegte Rahmen und seine RP-Identitäten gelten. Die Aussage verwendet nur erste Ableitungen, Konstanz des Fehlerkerns (K0), Rang-Nullität, das tatsächlich vorhandene Paarbild und die Trägerschranke (D). Sie verwendet keine Pappus-Bauannahme. Gerade der Übergang vom gesamten konstanten Koeffizientenraum zum gerichteten Quotienten (Q) vermeidet den Faktor drei für eine globale Lokalisierung, die weiteren Kosten von drei verschiedenen Rahmen und die Minimalbasisargumente.

## 6. Neues ungerades Zertifikat, ohne LP-Optimierung

Schreibe $F_\lambda=6R_\lambda+4t_{\rm plane}+2\kappa+4\alpha+4\beta$. Kombiniere genau eine Kopie N-IV mit 24 Kopien N11 und 5 Kopien N15 (alle als nichtnegative Schlupfe geschrieben). Die B- und qY-Koeffizienten verschwinden. Ergebnis:

$$73s+24a_*+33T+F_\lambda\le155y+11g+34v+4h_*.$$

Durch Einsetzen von (DIM') und Multiplikation mit 10:

$$438m+255g+115v+3100e+1145h_*+240a_*+330T+10F_\lambda\le1623x.$$

Mit $x=5r-24m$ also

$$\boxed{8115r-39390m\ge255g+115v+3100e+1145h_*+240a_*+330T+60R_\lambda+40t_{\rm plane}+20\kappa+40\alpha+40\beta.}$$

Alle Terme rechts sind nichtnegativ. Falls die gute Richtung zugleich maximal gewählt wurde, können $330T+60R_\lambda$ durch $360T$ abgeschwächt werden. Die Hauptaussage lautet gekürzt $541r\ge2626m$. Die Rank-Minimalität des Algorithmus wird nicht verwendet; die Körpererweiterung und Basiswechsel erhalten die Länge. Trimmed-Verfahren dürfen wie in Slope558 rücktransportiert werden. Für m=0 trivial. Ganzzahlige Länge liefert das Aufrunden.

N11 und N15 sind die alten Eingänge; nur N15 verlangt Charakteristik ≠2. Der Beweis verwendet N7 nicht. Es handelt sich nicht um eine numerisch ermittelte LP-Optimallösung, sondern um eine direkt nachrechenbare ganzzahlige Linearkombination dreier Zeilen.

## 7. Randkontrollen und Ausblick

### 7.1 Alter Rand

Am alten reduzierten ungeraden Profil $m=335,r=1626,x=90$, $n=s=192,\rho=384,d=45,y=90,B=156,q_Y=24,u=66,c=90,\Delta_A=156$, alle übrigen Defekte null, erzwingt N-IV schon in der schwächsten Fassung

$$6\cdot156+5\cdot24=1056\le 11\cdot90=990,$$

also einen Widerspruch der Größe 66. Das stimmt mit dem früheren Trägerwiderspruch überein, aber ohne globale Minimalbasisrechnung.

### 7.2 Neuer skalarer Rand für die drei Zertifikatszeilen

Ein bloßes Hilfszahlenprofil, nicht die Behauptung einer Zerlegung: m=541, r=2626, x=146, n=s=310, $\rho=620$, d=73, y=146, B=256, $q_Y=14$, u=132, c=146, $\Delta_A=278$. Alle gewichteten Defekte null. N11 und N15 sind Gleichheiten; N-IV ebenfalls: $6\cdot256+5\cdot14=1606=11\cdot146$. N7 hat Schlupf 22. Das alte Zertifikat $335r-1626m$ hat Schlupf 44. Am neuen Zahlenrand müsste $p_{\rm all}=278$, $p_\lambda=p_H=256$, $\varepsilon=22$, $\dim L=310$, $\kappa=0$ und $h_\Omega=66$ gelten. Beide Abschätzungen in (D) und (HΩ) wären scharf. Der tatsächliche Ableitungsquotient müsste auf den beiden Komponenten seine volle Kapazität 44 ausschöpfen. Dieses ist eine konkrete neue Zielstruktur für den nächsten Durchgang. Die Aussage v=0 mit s>0 ist in tatsächlichen endlichen Verfahren ohnehin unzulässig; auch hier wäre ein konstanter Restverlust keine neue asymptotische Steigung.

### 7.3 Nächster Hebel

Die bisherige Rechnung bezahlt auf $L\oplus L$ den vollen Rang $2\varepsilon$. Sie verwendet noch nicht, dass die beiden Komponenten des gerichteten Liftes voneinander abhängen und beide auch die zweite Brent-Rückkehrgleichung erfüllen. Eine proportionale Verringerung dieses Rangfaktors, oder ein zusätzlicher Defekt aus der Schnittgleichheit in (D), wäre ein weiterer homogener Gewinn. Dazu sollte der Ableitungsquotient zusammen mit $P_2\xi$ und der zweiten Richtung analysiert werden, nicht wieder eine globale Koeffizientensammlung begonnen werden. Es ist nicht bewiesen, dass der Quotientenrang allgemein höchstens $\varepsilon$ ist; die jetzige Abrechnung mit $2\varepsilon$ ist die begründete sichere Fassung. Ebenso ist keine stärkere universelle Trägerschranke wie $3h_\Omega\le u$ bewiesen.

## 8. Exakte arithmetische Kontrolle (ausgeführt)

Python 3 mit SymPy; keine LP-Suche, keine Fließkommaannahme im Zertifikat. Der Code prüft die Koeffizientenidentität und die zwei skalar beschriebenen Ränder. Er prüft nicht die geometrischen Beweisschritte durch bloße Zahlenbeispiele.

```python
import sympy as S
from fractions import Fraction
m,r,g,v,e,h,A,T,R,B,q,x,y,s,t,k,alpha,beta = S.symbols(
    'm r g v e h A T R B q x y s t k alpha beta')
F = 6*R+4*t+2*k+4*alpha+4*beta
Lnew = 11*y+11*g+4*v+4*h-6*B-5*q-F
L11 = 6*y-2*s-B-A-2*T
L15 = 6*B+6*v+q+3*T-5*s
expr = S.expand(Lnew+24*L11+5*L15)
assert expr == S.expand(155*y+11*g+34*v+4*h-73*s-24*A-33*T-F)
z = S.expand((10*expr).subs(s,(6*m-x+5*g-15*v-5*h)/10)
             .subs(y,x-v-2*e-h).subs(x,5*r-24*m))
assert S.expand(z-(8115*r-39390*m-255*g-115*v-3100*e-1145*h
                   -240*A-330*T-10*F)) == 0
print('new certificate:', z)
for mm,rr,yy,ss,BB,qq in [(335,1626,90,192,156,24),(541,2626,146,310,256,14)]:
    xx=5*rr-24*mm
    assert 10*ss==6*mm-xx and yy==xx
    D={m:mm,r:rr,x:xx,y:yy,s:ss,B:BB,q:qq,
       g:0,v:0,e:0,h:0,A:0,T:0,R:0,t:0,k:0,alpha:0,beta:0}
    print(mm,rr, 'N-IV,N11,N15 slacks:', [int(f.subs(D)) for f in (Lnew,L11,L15)],
          'N7 slack:',2*yy-BB-qq, 'old certificate slack:',335*rr-1626*mm)
a=Fraction(2626,541); b=Fraction(1626,335); c=Fraction(162966,33575)
print('slope:',a,float(a),'gain over Lean:',a-b,'gain over III:',a-c)
assert a>c>b
```

Ausgabe:

```
new certificate: -240*A - 60*R - 330*T - 40*alpha - 40*beta - 3100*e - 255*g - 1145*h - 20*k - 39390*m + 8115*r - 40*t - 115*v
335 1626 N-IV,N11,N15 slacks: [-66, 0, 0] N7 slack: 0 old certificate slack: 0
541 2626 N-IV,N11,N15 slacks: [0, 0, 0] N7 slack: 22 old certificate slack: 44
slope: 2626/541 4.853974121996303 gain over Lean: 44/181235 gain over III: 3344/18164075
```

## 9. Gegenleseauftrag in vier Punkten

1. (K0): Stimmen Vorzeichen, Rohskalierung und die Identifikation des Paarfehlerkerns mit dem konstanten Koeffizientenkern? Die Dimensionen p_all, p_lambda und p_H sind drei unterschiedliche Ränge.
2. (L), (P), (I): Liegen tatsächlich beide Komponenten der gerichteten Familie im dritten Projektionsraum? Ist nur der benötigte n-dimensionale Kern im zweiblockigen Bildraum beansprucht? (Nicht die ganze Ebenensyzygie.)
3. (Q), (HΩ), (D): Ist der Ableitungsquotient F-linear, verschwindet er auf dem konstanten Teil, und stimmen die beiden Schnittrechnungen einschließlich aller Träger? Dies ist der neue zentrale Beweisschritt.
4. (N-IV) und §6: RP-Kappe, Nichtnegativität, Koeffizientenzertifikat. Für eine erste Lean-Umsetzung kann man R_lambda, t_lambda, kappa, alpha, beta weglassen; die ungewichtete Rangzeile genügt.

**Selbstkritische Bilanz:** Die neuen geometrischen Schritte sind Prosa, nicht unabhängig gegengelesen. Der arithmetische Schluss ist exakt geprüft. Die ungerade Steigung 2626/541 ist unter den vorhandenen Rahmenlemmata hergeleitet, nicht offiziell registriert. Keine Aussage, dass 39/8 erreicht, ein tatsächliches Grenzverfahren gefunden oder die Projektionskosten optimal bezahlt seien. Keine Änderung des Repos, kein PR, kein Push, kein Eingriff in Palomar.
