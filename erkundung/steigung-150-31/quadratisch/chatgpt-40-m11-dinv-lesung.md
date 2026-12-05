Außerhalb der Stufen, ungeprüft, kein Status.

# C40 – Unabhängige Lesung zu $D_{\rm inv}$ bei $m=11$, Verteilung $(11,14)$

## §0. Lesestand und Ergebnis

**übernommen (Quelle)** — Repository `Justus42/matmul-rank-n2m`, Branch `main`, gelesener Commit **`a139f90f3c1771549e91cce37c6d0f02a2ba1e94`**. Die fünf zugelassenen Quellen (alle an genau diesem Commit) sind:

| Kürzel | Pfad relativ zum Repo und Lesebereich | Blob-SHA |
|---|---|---|
| D | `erkundung/steigung-150-31/quadratisch/claudecode-m11-dinv.md`, ganz | `d477f7ad88c98609b809f48f873ac3d86eb59f5c` |
| DP | `erkundung/steigung-150-31/quadratisch/claudecode-m11-dinv.py`, ganz | `e4545df3e625125aa4bf358459223800b2ed2075` |
| E484 | `erkundung/steigung-150-31/quadratisch/claudecode-m11-a910-erkundung.md`, §1.2 | `404d2e0b14050e9733efc1c1918ae51fcfcc06c4` |
| C36 | `erkundung/steigung-150-31/quadratisch/chatgpt-36-m11-a910.md`, §1 | `3c159a1415b7eb7bfeaff63ec9a161194d5da6d7` |
| A9 | `erkundung/astra-lage-9/openrouter/astra-m11-nullueberschuss.md`, §4 | `3016ff7235f50ffe10b45eaf5e5b2083a83b14e1` |

**hergeleitet (Prosa)** — Die §§2–4 und 5.1–5.4 von D halten in der algebraischen Lesung. Insbesondere gelten die Dimensionsformel und der Abschluss für $u=4$. Bei $u=3$ ergibt sich eine neue Einschränkung: **Für generisches $c$ gilt $U^{(c)}=U$**, unabhängig von der Annahme eines kleinen Ranges von $\rho$. Damit entfällt generisch der Zweig $y=0$ des Systems $(S_c)$. Ein weiteres notwendiges Kriterium für ein Gegenbeispiel ist eine nichttriviale polynomiale Lösungsfamilie mit $y(c)\ne0$ von niedrigem Grad. Der Rang null von $\rho$ lässt sich in allen Charakteristiken ausschließen; in Charakteristik ungleich zwei besitzt die zugrunde liegende Bilinearabbildung außerdem keinen gemeinsamen rechten Radikalvektor.

**offen** — Der geforderte allgemeine Schluss $\operatorname{rk}\rho\ge3$ für $u=3$ gelingt mir nicht. Die Ränge eins und zwei sind mit den folgenden Argumenten nicht ausgeschlossen. Ein konkretes Gegenbeispiel zu diesem Schluss liegt mir nicht vor. Eine eigene, auf wiederholte Normalenrichtungen und kleine Körper ausgerichtete Suche ist in §6 mit vollständigem Code und unveränderter Ausgabe dokumentiert. Sie liefert kein Gegenbeispiel, entscheidet aber die universelle Aussage nicht. DP wurde vollständig gelesen, nicht erneut ausgeführt. Keine Repo-Änderung, kein Lean.

## §1. Geltungsbereich und Notation

**übernommen (Quelle)** — D §1, E484 §1.2, C36 §1 und A9 §4: Schreibe $E=F^{12}$ mit stellenweisem Produkt, $V\subset E$, $\dim V=8$. An jeder Stelle sind $A^\omega,B^\omega\in F^3$ unabhängig. Die Abbildung
$$\mathcal L:V^3\longrightarrow E^2,\qquad f\longmapsto(A\cdot f,B\cdot f)$$
ist bijektiv. Es gibt $U_H\subset E$ der Dimension drei mit $A_i U_H,B_i U_H\subset V$. Mit $n=A\times B$ sind die neun Produkte $n_i u_l$ für eine Basis von $U_H$ unabhängig. Setze
$$U=U_{\max}=\{z\in E:A_i z,B_i z\in V\ \forall i\},\qquad u=\dim U.$$
Für die Blöcke der inversen Abbildung verwende ich $\mathcal L^{-1}(x,y)_i=P_i x+Q_i y$, $\Theta_i(w)=(P_i w,Q_i w)$ und $D_{\rm inv}=\sum_i\operatorname{im}\Theta_i$. Weitere Notation wie in D, Indizes $0,1,2$ modulo drei.

**hergeleitet (Prosa)** — Die Inklusion (36.2) aus C36 und die Überdeckung aus A9 werden nicht als zusätzliche Voraussetzungen der isolierten $\Omega$-Daten eingesetzt. Andernfalls wäre die zu untersuchende hinreichende Aussage mit der schon für das vollständige Verfahren geltenden Dimensionsobergrenze vermischt. Die folgenden Ableitungen verwenden nur die Voraussetzungen des universellen Tests in D §1. Insbesondere werden keine Eigenschaften eines vollständigen Brent-Verfahrens hinzugefügt.

## §2. Lesung von D §§2–4 (Aufgabe 1)

### 2.1 Der Raum $\mathcal T$ und die Zeilen der Inversen

**hergeleitet (Prosa)** — Für jedes $w\in E$ gibt es genau ein Paar $(g,h)\in V^3\times V^3$ mit
$$B\cdot g=A\cdot h=0,\qquad A\cdot g=B\cdot h=w.$$
Existenz und Eindeutigkeit sind gerade die Invertierbarkeit von $\mathcal L$ auf beiden rechten Seiten. Also ist der in D definierte Raum $\mathcal X$ durch $w$ parametrisiert; seine Dimension ist zwölf.

**hergeleitet (Prosa)** — Stellenweise bilden $(B,0),(0,A),(A,-B)$ drei unabhängige Linearformen auf $F^3\times F^3$: Eine Relation hätte in der ersten Hälfte eine Relation zwischen $A$ und $B$, also dort beide Koeffizienten null, und danach auch den letzten. Der lokale Lösungsraum hat somit Dimension drei. Die Abbildung $t\mapsto(-t\times B,t\times A)$ landet darin, denn $B\cdot(t\times B)=A\cdot(t\times A)=0$ und $-A\cdot(t\times B)=B\cdot(t\times A)=n\cdot t$. Ihr Kern ist null: Ein Vektor mit beiden verschwindenden Kreuzprodukten ist parallel zu beiden unabhängigen Vektoren $A,B$. Dies gilt auch in Charakteristik zwei. Damit ist die Abbildung lokal bijektiv und nach Zusammensetzen aller Stellen genau auf dem Raum
$$\mathcal T=\{t\in E^3:t\times A,t\times B\in V^3\}$$
eine Bijektion zu $\mathcal X$. Insbesondere ist $t\mapsto n\cdot t$ eine Bijektion $\mathcal T\to E$. Die Dimension $\dim\mathcal T=12$ folgt ohne numerische Kontrolle.

**hergeleitet (Prosa)** — Sei $\mathsf h(s)=(-B\cdot s,A\cdot s)$. Stellenweise ist ihr Kern der eindimensionale Normalenraum, also global $\ker\mathsf h=nE$. Weil kein $n^\omega$ null ist, hat $nE$ Dimension zwölf. Aus $(e_i\times t)\cdot B=(t\times B)_i$ und der entsprechenden Formel für $A$ folgt
$$\Theta_i(n\cdot t)=\mathsf h(e_i\times t).$$
Da $n\cdot\mathcal T=E$, sind die Bildräume identisch, nicht bloß ineinander enthalten. Für $\mathcal C=\sum_i e_i\times\mathcal T$ ergibt sich $D_{\rm inv}=\mathsf h(\mathcal C)$.

**hergeleitet (Prosa)** — Auch die zusätzliche Dualaussage in D §2 hält: $\ker(\mathcal L|_{E^3})=nE$ (gemeint ist hier die durch dieselbe Formel auf $E^3$ fortgesetzte Abbildung). Daher ist die gegebene Einschränkung auf $V^3$ genau dann bijektiv, wenn $V^3\cap nE=0$. Dies bedeutet, dass $E\to(E/V)^3$, $y\mapsto(n_i y\bmod V)_i$, injektiv ist. Beide Räume haben Dimension zwölf. Die duale Abbildung ist $(V^\perp)^3\to E$, $(z_i)\mapsto\sum_i n_i z_i$, bezüglich des üblichen Paarungsprodukts auf $E$. Damit gilt die angegebene äquivalente Bijektivität von $\kappa$.

### 2.2 Der Koszul-Raum und der direkte Schnitt

**hergeleitet (Prosa)** — Für $x\in U$ gilt $xe_i\in\mathcal T$, denn alle Komponenten der beiden Kreuzprodukte sind null oder vorzeichenbehaftete Produkte aus der Definition von $U$. Folglich $U^3\subset\mathcal T$ und $3u\le12$. Da $U_H\subset U$, ist $u\in\{3,4\}$. Die Injektivität von $n\cdot$ auf $U^3$ enthält bereits die Unabhängigkeit der Normalenprodukte aus §1. Weiter ist $c\times U^3\subset U^3$ für konstantes $c$, und $xe_i=e_{i+1}\times(xe_{i+2})$ zeigt $U^3\subset\mathcal C$.

**hergeleitet (Prosa)** — Der Schnitt $U^3\cap nE$ ist null. Sei $x=ny\in U^3$. Für jedes $k$ gehören $A_k x$ und $B_k x$ komponentenweise zu $V^3$. Ihre Bilder unter $\mathcal L$ sind null, weil $A\cdot x=B\cdot x=0$. Wegen der Injektivität von $\mathcal L$ gilt $A_k x=B_k x=0$ für alle $k$. An einer Stelle mit $x^\omega\ne0$ würden deshalb sowohl $A^\omega$ als auch $B^\omega$ verschwinden. Das widerspricht der lokalen Unabhängigkeit. Mithin $x=0$. Insbesondere ist $\mathsf h$ auf $U^3$ injektiv und
$$\mathcal H=\mathsf h(U^3)\subset D_{\rm inv},\qquad \dim\mathcal H=3u.$$
Die Herleitung ist unabhängig von der Wahl der Koordinaten und benötigt keine Division durch ein einzelnes $n_i$.

### 2.3 Dimensionsformel

**hergeleitet (Prosa)** — Schreibe $\mathcal K=U^3\oplus nE$. Wegen des gerade geprüften Schnittes hat $\mathcal K$ Dimension $3u+12$. Die Abbildung
$$\rho:(\mathcal T/U^3)\otimes F^3\longrightarrow E^3/\mathcal K,\qquad [t]\otimes c\longmapsto c\times t+\mathcal K$$
ist wohldefiniert, da Änderungen des Repräsentanten nur Elemente aus $U^3$ erzeugen. Ihr Bild ist $(\mathcal C+\mathcal K)/\mathcal K$. Weil $U^3\subset\mathcal C$, gilt $\mathcal C+\mathcal K=\mathcal C+nE$. Somit
$$\begin{aligned}
\dim D_{\rm inv}&=\dim(\mathcal C+nE)-\dim nE\\
&=3u+12+\operatorname{rk}\rho-12\\
&=3u+\operatorname{rk}\rho.
\end{aligned}$$
Quell- und Zielraum haben die Dimensionen $3(12-3u)$ beziehungsweise $24-3u$. Diese Argumentation verwendet nur Raumidentitäten, keine Lageannahme an $\mathcal C\cap nE$.

### 2.4 Fall $u=4$

**hergeleitet (Prosa)** — In diesem Fall ist $U^3=\mathcal T$, weil beide Räume Dimension zwölf haben. Dann ist $\mathcal C=U^3$, der Quellraum von $\rho$ ist null und $D_{\rm inv}=\mathcal H$ hat Dimension zwölf. Auch die Aussage über die Normalenprodukte folgt direkt: $n\cdot U^3=E$. Für jedes $x\in U$ ergibt die Formel aus §2.1 mit $t=e_i x$ die Koszul-Zeilen von E484. Somit sind die zur Anwendung benötigten H-Paare in $D_{\rm inv}$ enthalten, und der zweite Spann in (A9.9) vergrößert $D_{\rm inv}$ nicht.

**hergeleitet (Prosa)** — Für $u=3$ bleibt genau $\dim D_{\rm inv}=9+\operatorname{rk}\rho$ mit einem neundimensionalen Quell- und einem fünfzehndimensionalen Zielraum von $\rho$. Die Schwelle zwölf ist dann gleichwertig mit $\operatorname{rk}\rho\ge3$.

## §3. Lesung von D §5.1–5.4 (Aufgabe 2)

### 3.1 GL₃ und Nullkoordinaten

**hergeleitet (Prosa)** — Für $G\in GL_3(F)$, $A'=GA,B'=GB$ gilt $\mathcal L'(f)=\mathcal L(G^{\mathsf T} f)$. Da $G^{\mathsf T}$ auf $V^3$ bijektiv ist, bleiben die Hypothesen erhalten, und $\mathcal L'^{-1}=(G^{\mathsf T})^{-1}\mathcal L^{-1}$. Die Zeilenpaare transformieren mit derselben invertierbaren Matrix; daher bleibt $D_{\rm inv}$ als Unterraum von $V^2$ unverändert. Auch $U$ ist unverändert. Die Kreuzproduktidentität
$$(Gv)\times(Gw)=\det(G)G^{-\mathsf T}(v\times w)$$
folgt durch Paarung mit $Gz$ aus der Determinantenformel und gilt in jeder Charakteristik. Sie liefert $n'=\det(G)G^{-\mathsf T}n$, $\mathcal T'=G\mathcal T$ und $\mathcal K'=G^{-\mathsf T}\mathcal K$. Folglich entsprechen sich $L_c$ und $L'_{Gc}$ unter invertierbaren Abbildungen. Die neun Normalenprodukte bleiben ebenfalls unabhängig. Es wird nicht vorausgesetzt, dass $G$ orthogonal ist.

**hergeleitet (Prosa)** — $n_c^\omega=c\cdot n^\omega=\det(c,A^\omega,B^\omega)$ verschwindet genau für $c$ in der zugehörigen Ebene. Für einen unendlichen Erweiterungskörper kann man drei unabhängige Richtungen außerhalb der endlichen Vereinigung dieser zwölf echten Ebenen wählen. Wählt man diese als Spalten von $G^{-1}$, so hat jedes $n'_i$ keine Nullkoordinate. Über dem ursprünglichen kleinen endlichen Körper muss es solche Richtungen nicht geben. Die Aussage von D über das Entfernen der Nullkoordinaten ist deshalb ausdrücklich mit der Körpererweiterung zu lesen; die Inzidenzen zwischen den Ebenen und Richtungen bleiben geometrisch bedeutsam. Alle Raumdimensionen, Injektivitäten und der Rang von $\rho$ sind gegenüber Körpererweiterung invariant, weil sie sich durch lineare Systeme über $F$ bestimmen.

### 3.2 Schnitte der Bilder

**hergeleitet (Prosa)** — Für $t=e_i x$ mit $x\in U$ liefert $\Theta_j(n_i x)=\mathsf h(e_j\times e_i x)$ genau die Vorzeichen der Koszul-Formeln aus E484. Für drei verschiedene Indizes liegt also $H(k,U)=\mathsf h(e_kU)$ in beiden Bildern $\operatorname{im}\Theta_i$ und $\operatorname{im}\Theta_j$. Die Dimension ist $u$, da $\mathsf h$ auf $U^3$ injektiv ist.

**hergeleitet (Prosa)** — Sei $n_i$ ohne Nullkoordinate. Ist $\mathsf h(e_i\times t)=0$, so $e_i\times t=ny$ für ein $y$. Die $i$-te Komponente ergibt $n_i y=0$, also $y=0$, mithin $t=xe_i$. Dieses $t$ liegt genau dann in $\mathcal T$, wenn $x\in U^{(i)}$; unter $n\cdot$ entspricht es $n_i x$. Damit ergibt sich die Kernformel aus E484 unmittelbar aus D §2. Es folgt $\operatorname{rk}\Theta_i=12-\dim U^{(i)}\le12-u$ und
$$\dim(\operatorname{im}\Theta_i+\operatorname{im}\Theta_j)\le 2(12-u)-u.$$
Die Richtung der Ungleichung ist korrekt, liefert aber allein keine Untergrenze zwölf. Für $u=3$ bräuchte man im Fall $U^{(i)}=U^{(j)}=U$ die zusätzliche obere Schranke sechs für den Schnitt.

### 3.3 Kriterien (E) und (L)

**hergeleitet (Prosa)** — Wenn eine Einschränkung der linearen Abbildung $\rho$ auf $[t]\otimes F^3$ oder auf $(\mathcal T/U^3)\otimes c$ Rang drei hat, hat auch $\rho$ Rang mindestens drei. Umgekehrt bedeutet Rang höchstens zwei bei $u=3$, dass der Kern in einem neundimensionalen Raum Dimension mindestens sieben hat. Sein Schnitt mit jedem der genannten dreidimensionalen Unterräume ist daher mindestens eindimensional, soweit $[t]\ne0$ bzw. $c\ne0$. Die beiden Kriterien sind also tatsächlich hinreichend. Das gemeinsame Scheitern von (E) und (L) bedeutet nicht umgekehrt Rang höchstens zwei; ein gemeinsamer kleiner Bildraum ist eine zusätzliche Forderung.

### 3.4 Das System $(S_0)$

**hergeleitet (Prosa)** — Für $c\ne0$ kann man $G$ so wählen, dass $Gc=e_0$. Dann ist $n'_0=\det(G)n_c$. Die letzten beiden Zeilen von $G$ bilden eine Basis von $c^\perp$, weshalb die transformierte Definition von $U^{(0)}$ genau $U^{(c)}$ aus D §5.4 ergibt. Die GL₃-Reduktion ist damit auch für isotrope $c$ zulässig.

**hergeleitet (Prosa)** — Im reduzierten System ist $[t]\in\ker L_{e_0}$ gleichwertig mit
$$e_0\times t=(0,-t_2,t_1)=x+ny,\quad x\in U^3.$$
Wegen $U^3\cap nE=0$ ist $y$ eindeutig. Die nullte Komponente gibt $n_0y=-x_0\in U$. Die restlichen Komponenten gestatten, modulo $U^3$ durch
$$t'=(t_0,n_2 y,-n_1 y)=t_0e_0-y(e_0\times n)$$
zu ersetzen. Da $U^3\subset\mathcal T$, ist $t'$ genau dann in $\mathcal T$, wenn $t$ es ist. Mit $(e_0\times n)\times A=A_0n$ folgt
$$t'\times A=(-A_0n_0y,-t_0A_2-yA_0n_1,t_0A_1-yA_0n_2),$$
und entsprechend für $B$. Das erste Paar von Komponenten liegt wegen $n_0y\in U$ bereits in $V$. Genau die verbleibenden vier Mitgliedschaften sind
$$(S_0):\quad n_0y\in U,\quad t_0A_2+yA_0n_1\in V,\quad t_0B_2+yB_0n_1\in V,\quad t_0A_1-yA_0n_2\in V,\quad t_0B_1-yB_0n_2\in V.$$
Insbesondere stimmen alle Vorzeichen. Es ist keinerlei Annahme über Nullkoordinaten von $n_0$ erforderlich.

**hergeleitet (Prosa)** — Die lineare Abbildung $\operatorname{Sol}(S_0)\to\ker L_{e_0}$, $(t_0,y)\mapsto[t']$, ist surjektiv durch die vorangehende Normalform. Ihr Kern ist exakt $U\times0$: Für $[t']=0$ liegen $n_2 y,n_1 y$ in $U$, außerdem $n_0 y\in U$, somit $ny\in U^3\cap nE=0$ und $y=0$. Dann bleibt $t_0\in U$. Also gilt bei $u=3$ die Formel $\dim\ker L_{e_0}=\dim\operatorname{Sol}(S_0)-3$. Der Teil $y=0$ entspricht genau $U^{(0)}/U$. Wenn $n_0$ überall nichtnull ist, liegt $y$ in $n_0^{-1}U$ der Dimension drei; bei Nullstellen darf $y$ dort zusätzlichen Träger haben. Die nominellen 25 skalaren linearen Bedingungen im nullstellenfreien Fall sind korrekt gezählt (9 für $U$, viermal 4 für $V$), aber ihre Unabhängigkeit folgt daraus nicht. Dies ist kein Argument für (L).

### 3.5 Lesung des Prüfprogramms DP

**übernommen (Quelle)** — DP berechnet die Normalen, die Inverse der Paarmatrix, $\mathcal T$ über Gleichungen mit $V^\perp$, $U$ über die Multiplikatorgleichungen, $\mathcal K$ und den Rangzuwachs durch die Kreuzprodukte. Die Berechnung des Bildes aus den Zeilen der Inversen und diejenige über $\mathsf h(e_i\times t)$ sind getrennt implementiert. Die Rangprüfungen, die in `analyse` auf die Dimensionsformel und den Fall $u=4$ zielen, entsprechen den algebraischen Identitäten in §2 dieser Lesung. Die Richtungsprüfungen über einem kleinen Körper testen bei (E) alle von null verschiedenen rationalen Klassen (mit möglichem vorzeitigem Abbruch bei Erfolg), bei (L) die drei Koordinatenrichtungen und eine Zufallsrichtung. Das Programm ist keine vollständige Enumeration aller zulässigen Daten.

**hergeleitet (Prosa)** — Eine kleine Lücke in der Abdeckung eines Prüfflags: `HinPair` testet für das jeweilige Tripel $(i,j,k)$ die Inklusion von `Hi[k]` in `im[i]` und in `im[i]+im[j]`. Die zweite Prüfung ist nach der ersten redundant und prüft nicht separat die Inklusion in `im[j]`. Der Prosa-Schluss in §3.2 bleibt richtig; für eine vollständige beidseitige Kontrolle wäre im zweiten Test `im[j]` nötig. Die übrigen hier benötigten Prosa-Schlüsse hängen nicht von diesem Flag ab.

**offen** — Die früheren Messresultate aus D §6 werden hier nicht als eigene Rechenresultate übernommen. DP wurde statisch gelesen, nicht erneut ausgeführt. Insbesondere ist das beobachtete Verhalten einzelner Schnitte oder die behauptete typische Unabhängigkeit von $(S_c)$ nicht als allgemeines Gesetz einsetzbar.

## §4. Neue Eingrenzung des Falls $u=3$ (Aufgabe 3)

### 4.1 Generischer Multiplikatorraum: $U^{(c)}=U$

**hergeleitet (Prosa)** — Setze $X=E/U$ und $T_0=\mathcal T/U^3\subset F^3\otimes X$. Dann ist $\dim T_0=3$. Für $c\ne0$ gilt
$$c z\in\mathcal T\iff z\in U^{(c)}.$$
Denn die Komponenten von $c\times A$ bzw. $c\times B$ verwenden genau den Raum der linearen Formen $c^\perp$ auf $F^3$ (die Kreuzproduktmatrix hat Rang zwei und Kern $Fc$). Folglich ist die Aussage $U^{(c)}=U$ gleichwertig mit
$$T_0\cap(c\otimes X)=0.\tag{40.1}$$
Für die Rückrichtung dieser Äquivalenz: Ein reiner Tensor $c\otimes\bar z\in T_0$ kann zu einem Element von $\mathcal T$ gehoben werden, das sich von $cz$ nur um $U^3$ unterscheidet. Da $U^3\subset\mathcal T$, liegt dann auch $cz$ in $\mathcal T$.

**hergeleitet (Prosa)** — Behauptung: (40.1) gilt für mindestens eine der Richtungen $e_0,e_1,e_2,e_0+e_1+e_2$. Angenommen, alle vier Schnitte seien nichttrivial. Wähle $\bar z_i\ne0$ mit $e_i\otimes\bar z_i\in T_0$. Diese drei Tensoren sind wegen ihrer verschiedenen ersten Komponenten unabhängig und bilden daher eine Basis von $T_0$. Ein nichtnuller Tensor $(e_0+e_1+e_2)\otimes\bar z$ in $T_0$ hat in dieser Basis Koeffizienten $\lambda_i$ mit $\bar z=\lambda_i\bar z_i$ für jedes $i$. Alle $\lambda_i$ sind nichtnull. Also
$$T_0=F^3\otimes F\bar z.$$
Für einen Repräsentanten $z$ liegen dann $e_i z$ für alle $i$ in $\mathcal T$. Ihre Kreuzprodukte erzwingen zusammen alle sechs Multiplikatorbedingungen der Definition von $U$, also $z\in U$. Dies widerspricht $\bar z\ne0$. Die Behauptung ist damit hergeleitet, einschließlich Charakteristik zwei.

**hergeleitet (Prosa)** — Die Richtungen mit (40.1) bilden eine Zariski-offene Menge: Es ist die volle Spaltenrangbedingung der linear von $c$ abhängigen Abbildung $X\to(F^3\otimes X)/T_0$, $\bar z\mapsto c\otimes\bar z+T_0$. Wegen der vorigen Behauptung ist sie nichtleer. Nach Übergang zu einem unendlichen Körper kann man gleichzeitig diese Bedingung und alle zwölf Nichtnullbedingungen an $n_c$ erfüllen. Somit gilt generisch
$$U^{(c)}=U,\qquad \operatorname{rk}\Theta_c=9,\qquad \Theta_c:=\sum_i c_i\Theta_i.\tag{40.2}$$
Die zweite Gleichung folgt aus $\ker\Theta_c=n_c U^{(c)}$, nach §3.2 und GL₃-Invarianz. Dieser Schluss über den Multiplikatorraum gilt ohne die Annahme $\operatorname{rk}\rho\le2$.

**hergeleitet (Prosa)** — Für diese generischen Richtungen ist im System $(S_c)$ der Zweig $y=0$ bereits vollständig ausgeschöpft durch $U\times0$. Ein nichttrivialer Kern von $L_c$ verlangt daher zwingend ein $y\ne0$. Dies eliminiert einen der beiden Mechanismen in D §5.5 auf einer nichtleeren offenen Menge. Es zeigt jedoch nicht, dass der zweite Mechanismus dort unmöglich ist.

### 4.2 Präziser Schnitt, der bei einer generischen Richtung fehlt

**hergeleitet (Prosa)** — Nach Koordinatenwechsel zu $c=e_0$ (mit (40.2)) hat $\operatorname{im}\Theta_0$ Dimension neun. In $\mathcal H$ liegt der sechsdimensionale Raum $\mathsf h(e_1 U+e_2 U)$ sicher in $\operatorname{im}\Theta_0$. Wegen der Injektivität von $\mathsf h$ auf $U^3$ ist $\mathcal H$ die direkte Summe dieses Raumes mit $H(0,U)$. Deshalb ist
$$\operatorname{im}\Theta_0\cap\mathcal H=\mathsf h(e_1 U+e_2 U)\oplus(\operatorname{im}\Theta_0\cap H(0,U)).$$
Ferner ist das Bild von $L_{e_0}$ mit $(\operatorname{im}\Theta_0+\mathcal H)/\mathcal H$ identifizierbar. Der Rangformel für diese Einschränkung zufolge gilt
$$\dim\ker L_{e_0}=\dim(\operatorname{im}\Theta_0\cap H(0,U)).\tag{40.3}$$
Diese Gleichheit erklärt, warum das in D §5.2 beobachtete Schnittverhalten genau den noch fehlenden Schritt liefern würde, wenn man es für eine generische geeignete Richtung herleiten könnte.

**offen** — Eine ausreichende fehlende Aussage lautet: Es gibt eine generische zulässige Richtung $c$ im Sinne von (40.2), für deren transformierte Daten $H(0,U)\cap\operatorname{im}\Theta_0=0$ gilt. Äquivalent wäre dort $\operatorname{Sol}(S_0)=U\times0$. Es genügt eine Richtung, auch über einer Körpererweiterung. Ich kann diese Aussage nicht aus §1 ableiten. Insbesondere darf die sichere sechsdimensionale Teilinklusion nicht stillschweigend mit der Gleichheit des Schnittes verwechselt werden.

### 4.3 Gemeinsamer kleiner Bildraum: ein polynomiales notwendiges Kriterium

**hergeleitet (Prosa)** — Angenommen, $r=\operatorname{rk}\rho\le2$. Wähle einen festen dreidimensionalen Komplementärraum zu $U^3$ in $\mathcal T$, und identifiziere ihn mit $T_0$. Mit einer Basis des gemeinsamen Bildes der Bilinearabbildung $(c,[t])\mapsto\rho([t]\otimes c)$ ist die Matrix von $L_c$ eine $r\times3$-Matrix $M(c)$ mit linearen Einträgen in $c=(c_0,c_1,c_2)$. Sei $s$ ihr Rang über $F(c_0,c_1,c_2)$, also $s\le2$.

**hergeleitet (Prosa)** — Es gibt einen nichtnullen polynomialen Kernvektor von $M(c)$ mit homogenen Einträgen vom Grad $s$. Für $s=0$ nehme einen konstanten nichtnullen Vektor. Sonst wähle $s$ Zeilen und $s$ Spalten mit nichtverschwindendem Minor, füge eine weitere Spalte hinzu und verwende die vorzeichenbehafteten $s$-Minoren dieser $s\times(s+1)$-Untermatrix als Kernvektor (außerhalb der gewählten Spalten null). Der Koeffizient der hinzugefügten Spalte ist der nichtverschwindende Minor. Die übrigen Zeilen annihilieren den Vektor über dem Funktionenkörper, folglich auch als Polynomidentität. Das liefert einen homogenen polynomialen Lift $t(c)$ in den gewählten Komplementärraum, mit $[t(c)]\ne0$ über dem Funktionenkörper.

**hergeleitet (Prosa)** — Aus $M(c)[t(c)]=0$ folgt die polynomiale Identität
$$c\times t(c)=x(c)+n y(c),\qquad x(c)\in U^3\otimes F[c],\quad y(c)\in E\otimes F[c].\tag{40.4}$$
Die beiden Summanden lassen sich wegen des direkten Schnittes durch feste lineare Projektoren auf $\mathcal K$ bestimmen. Deshalb sind sie homogen vom Grad $s+1\le3$. Durch Skalarprodukt mit $c$ folgt
$$n_c y(c)=-c\cdot x(c)\in U\otimes F[c].\tag{40.5}$$
Dabei ist $y(c)$ nicht das Nullpolynom: Sonst wäre $c\times t(c)$ modulo $U^3$ null. Über dem Funktionenkörper impliziert dies $[t(c)]\in c\otimes X$, entgegen (40.1) für generisches $c$. Für ein Gegenbeispiel mit Rang höchstens zwei ist also eine nichttriviale polynomiale Familie (40.4)–(40.5) mit $\deg t\le2$, $\deg y\le3$ notwendig. Punktweise bedeutet (40.5), dass das Polynom aus den drei $U$-Koordinaten an der Stelle $\omega$ durch $n_c^\omega$ teilbar ist.

**offen** — Ich kann nicht ausschließen, dass eine solche polynomiale Familie mit sämtlichen Bedingungen $t(c)\in\mathcal T\otimes F[c]$ und dem gemeinsamen Bildraum der Dimension höchstens zwei verträglich ist. Die Teilbarkeit in (40.5) allein reicht nicht aus; insbesondere ist die lineare Unabhängigkeit von $n_i U$ keine Aussage über höhere Normalenprodukte. Man müsste die übrigen Kreuzproduktbedingungen gleichzeitig ausnutzen. Dies ist eine alternative, algebraisch präzisierte Fassung der noch fehlenden Aussage aus §4.2, als notwendige Bedingung für den kleinen Rang, nicht als weitere äquivalente Form von (L).

### 4.4 Eine zusätzliche Quotientenidentität und das rechte Radikal

**hergeleitet (Prosa)** — Setze $W_0=\sum_i n_i U\subset E$ und $Q=E/W_0$, also $\dim W_0=9$ und $\dim Q=3$. Für $w\in E$ bezeichne $\overline w$ die Klasse in $Q$ (in diesem Abschnitt keine Klasse in $X=E/U$). Die Abbildung
$$T_0\longrightarrow Q,\qquad[t]\longmapsto q=\overline{n\cdot t}$$
ist bijektiv, weil $n\cdot:\mathcal T\to E$ bijektiv ist und $n\cdot U^3=W_0$. Es gibt eine wohldefinierte lineare Abbildung $E^3/\mathcal K\to Q^3$, $[s]\mapsto\overline{n\times s}$, denn $n\times U^3\subset W_0^3$ und $n\times(nE)=0$.

**hergeleitet (Prosa)** — Komponiere diese Abbildung mit $\rho$ und identifiziere $T_0$ mit $Q$. Das liefert die Bilinearabbildung
$$\Psi(c,q)=c q-\big(\overline{n_c t_j}\big)_{j=0}^2.\tag{40.6}$$
Hier wurde die Vektoridentität $n\times(c\times t)=c(n\cdot t)-t(n\cdot c)$ verwendet. Die Definition ist unabhängig vom Lift $t$; alle durch $U^3$ entstehenden Änderungen sind in $W_0^3$. Insbesondere $\operatorname{rk}\Psi\le\operatorname{rk}\rho$ (Rang jeweils als lineare Abbildung auf dem Tensorprodukt). Summiert man die jeweils passende Komponente, erhält man
$$\sum_i\Psi(e_i,q)_i=3q-\overline{\sum_i n_i t_i}=2q.\tag{40.7}$$
In Charakteristik ungleich zwei kann daher kein $[t]\ne0$ die Eigenschaft $\rho([t]\otimes c)=0$ für alle $c$ besitzen: Andernfalls wäre die linke Seite null, während $q\ne0$. Insbesondere ist Rang null unmöglich. Die Identität impliziert aber noch nicht Rang mindestens drei, da die drei Projektionen eines kleinen gemeinsamen Bildraums zusammen durchaus ganz $Q$ erzeugen können.

### 4.5 Rang null auch in Charakteristik zwei ausgeschlossen

**hergeleitet (Prosa)** — Sei nun $\operatorname{char}F=2$, und unterstelle $\rho=0$. Die vorige Komposition ist dann ebenfalls null. Für $i=0,1,2$ definiere $N_i:X\to Q$, $[z]\mapsto\overline{n_i z}$, und $T_j:Q\to X$, $q\mapsto[t_j]$, mittels des zugehörigen $[t]\in T_0$. Beide Definitionen sind wohldefiniert. Aus (40.6) folgt
$$N_iT_j=\delta_{ij}\operatorname{id}_Q.\tag{40.8}$$
Die Blockabbildungen $N:X\to Q^3$, $N=(N_i)_i$, und $T:Q^3\to X$, $T((q_j)_j)=\sum_j T_j(q_j)$, erfüllen $NT=\operatorname{id}_{Q^3}$. Da $\dim X=9=\dim Q^3$, ist $N$ bijektiv. Schreibe $Z=W_0^\perp\subset E$, $\dim Z=3$. Die duale Bijektion von $N$ ist dann
$$Z^3\longrightarrow U^\perp,\qquad (z_i)\longmapsto\sum_i n_i z_i.\tag{40.9}$$
Insbesondere sind die drei Räume $n_i Z$ unabhängig und haben jeweils Dimension drei.

**hergeleitet (Prosa)** — Wegen $\rho=0$ gibt es für jedes $c,q$ einen eindeutig bestimmten Normalenkoeffizienten $y(c,q)\in E$ mit $c\times t=x+n y(c,q)$, $x\in U^3$. Die Eindeutigkeit und Unabhängigkeit vom Lift folgen aus $U^3\cap nE=0$. Damit entsteht eine lineare Abbildung $Y:F^3\otimes Q\to E$, $c\otimes q\mapsto y(c,q)$. Aus den Komponenten dieser Gleichung und (40.8) folgt für die Levi-Civita-Zeichen $\varepsilon_{j i k}$:
$$\overline{n_l n_j Y(e_i\otimes q)}=\sum_k\varepsilon_{j i k}N_lT_k(q)=\varepsilon_{j i l}q.\tag{40.10}$$
Für $v=\sum_i e_i\otimes q_i$ mit $Y(v)=0$ wähle für jedes $i$ die beiden anderen Indizes $l,j$. Dann erzwingt (40.10) $q_i=0$. Also ist $Y$ injektiv, sein Bild neundimensional. Für $l=j$ verschwindet (40.10) stets, somit annihilieren alle Vektoren aus $n_j^2 Z$ das Bild von $Y$. Daraus folgt
$$\dim\sum_j n_j^2 Z\le 12-9=3.\tag{40.11}$$

**hergeleitet (Prosa)** — Nach einer Körpererweiterung und GL₃-Wahl dürfen wir $n_0$ ohne Nullkoordinate annehmen; die Annahme $\rho=0$ bleibt erhalten, und (40.8)–(40.11) gelten für die transformierten Daten. Multiplikation mit $n_0^2$ ist invertierbar, daher erzwingt (40.11) $n_j^2 Z\subset n_0^2 Z$. Der diagonale Operator $D_j$ der Multiplikation mit $n_j/n_0$ erfüllt also $D_j^2 Z\subset Z$. In Charakteristik zwei sind verschiedene Eigenwerte von $D_j$ auch nach Quadrieren verschieden. Lagrange-Interpolation auf der endlichen Menge seiner verschiedenen Diagonaleinträge zeigt, dass $D_j$ ein Polynom in $D_j^2$ ist: Wähle ein Polynom, das auf jedem quadrierten Eigenwert den ursprünglichen Eigenwert annimmt. Folglich $D_j Z\subset Z$, also $n_j Z\subset n_0 Z$. Das widerspricht der direkten Summe aus (40.9). Damit ist $\rho=0$ auch in Charakteristik zwei unmöglich.

**offen** — Diese zusätzliche Argumentation nutzt die vollständige Identität $\Psi=0$. Für Rang eins oder zwei kann man (40.8) nicht einsetzen; insbesondere ist die Injektivität des betreffenden Normalenkoeffizientenraums und die Diagonalaussage (40.11) dann nicht in dieser Form verfügbar. Ich habe dafür keinen Ersatz. Die hier hergeleitete allgemeine numerische Untergrenze lautet somit nur $\operatorname{rk}\rho\ge1$ bei $u=3$, nicht die benötigte Untergrenze drei.

## §5. Genaue offene Restaufgabe (Aufgabe 4)

**offen** — Für $u=3$ bleibt der Ausschluss eines gemeinsamen Bildraums der Dimension eins oder zwei von $(c,[t])\mapsto c\times t\bmod(U^3+nE)$. Nach §4.1 genügt es, einen der folgenden Wege zu Ende zu führen: (a) Für wenigstens eine generische Richtung (40.2) hat $(S_c)$ keine Lösung mit $y\ne0$; (b) es gibt $t$ mit drei unabhängigen Kreuzproduktklassen (E); (c) man zeigt direkt, dass die beiden Ränge eins und zwei nicht mit der Struktur in §1 vereinbar sind. Für (c) müssten insbesondere (40.4)–(40.7) mit den übrigen Mitgliedschaften in $V^3$ verbunden werden. Es wäre nicht ausreichend, bloß den häufigen Multiplikatorüberschuss $U^{(c)}\supsetneq U$ zu untersuchen: Dieser ist generisch bereits ausgeschlossen.

**hergeleitet (Prosa)** — Die Anwendung auf (A9.10) ist bedingt klar: Nach den Koszul-Identitäten ist $\mathcal D(U_H)=D_{\rm inv}$. Ein gewöhnlicher Rang mindestens zwölf wäre eine Untergrenze für die Anzahl zerlegbarer Zweiertensoren, deren Spann $\mathcal D(U_H)$ enthält, weil der Spann von $s$ Vektoren Dimension höchstens $s$ hat. Im Fall $u=4$ folgt diese Schwelle aus §2.4. Für $u=3$ reicht der hier erreichte Schluss nicht. Zudem ist ein gewöhnlicher Rang unter zwölf noch nicht automatisch ein Gegenbeispiel zur stärkeren Aussage (A9.10); diese fordert eine Überdeckung durch zerlegbare Tensoren. Das ist bei einer eventuellen Suche nach Gegenbeispielen auseinanderzuhalten.

## §6. Eigene gezielte Suche über GF(2) und GF(3)

**hergeleitet (Prosa)** — Konstruktion: Wähle zwei lineare Abbildungen $M_A,M_B:F_p^3\to F_p^3$. Die Stellen werden durch Paare $(k^\omega,v^\omega)$ parametrisiert, wobei die $k^\omega$ projektive Vertreter sind und die $v^\omega$ eine oder zwei homogene bilineare Relationen $(k^\omega)^T R v^\omega=0$ erfüllen. An der Stelle sind $A^\omega=M_A k^\omega$, $B^\omega=M_B k^\omega$. Verwerfe abhängige Paare. Wähle neun Stellen mit linear unabhängigen Normalenprodukten $n^\omega\otimes v^\omega$ und drei weitere aus einem Pool mit schon vorkommenden Normalen (Wiederholung zulässig). Dadurch wird gezielt eine Lage mit wiederholten Normalenrichtungen begünstigt. Setze $U_H$ als Zeilenraum der $v^\omega$. Der Spann der neun Produktzeilen $k_i v_j$ enthält alle $A_i U_H,B_i U_H$ und wird bei Dimension höchstens acht zu $V$ ergänzt. Das Verfahren ist keine vollständige Parametrisierung aller zulässigen Fälle.

**hergeleitet (Prosa)** — Das Programm kontrolliert alle Voraussetzungen ausdrücklich: lokale Unabhängigkeit, Dimensionen, Produktmitgliedschaften, Unabhängigkeit der neun Normalenprodukte sowie die duale Bijektivität und anschließend die direkte Invertierbarkeit der Paarmatrix. Es ermittelt $U$, $\mathcal T$, $\mathcal K$ und $\rho$ durch exakte Elimination modulo $p$, kontrolliert $n\cdot$ und vergleicht den Rang von $D_{\rm inv}$ sowohl aus der Inversen als auch über $\mathsf h$ mit der Dimensionsformel. Für $u=3$ werden zusätzlich alle projektiven Richtungen für (L) und alle projektiven Klassen für (E) im jeweiligen Körper untersucht. Die Suche bricht bei einem gefundenen Datensatz mit $u=3$ und $\operatorname{rk}\rho\le2$ ab und druckt dessen vollständige Daten. Es werden nur die Voraussetzungen aus §1 getestet, nicht die Zusatzbedingungen eines vollständigen Verfahrens.

**hergeleitet (Prosa)** — Vollständiger eigenständiger Code der ausgeführten Suche (Python-Standardbibliothek, feste Startwerte; kein Import aus dem Repo):

```python
import itertools as it
import random
from collections import Counter


def rank_basis(rows, p, n):
    B = {}
    for row in rows:
        v = list(row)
        for k, b in sorted(B.items()):
            if v[k]:
                f = v[k]
                v = [(x-f*y)%p for x,y in zip(v,b)]
        k = next((i for i,x in enumerate(v) if x), None)
        if k is not None:
            a = pow(v[k], -1, p)
            B[k] = [a*x%p for x in v]
    return B


def rank(rows,p,n):
    return len(rank_basis(rows,p,n))


def kernel(rows,p,n):
    B = rank_basis(rows,p,n)
    out = []
    for j in range(n):
        if j in B:
            continue
        x = [0]*n
        x[j] = 1
        for k in sorted(B, reverse=True):
            x[k] = -sum(a*b for a,b in zip(B[k],x))%p
        out.append(x)
    return out


def inverse(M,p):
    n=len(M)
    R=[list(row)+[int(i==j) for j in range(n)] for i,row in enumerate(M)]
    for i in range(n):
        k=next((k for k in range(i,n) if R[k][i]),None)
        if k is None:
            return None
        R[i],R[k]=R[k],R[i]
        a=pow(R[i][i],-1,p)
        R[i]=[a*x%p for x in R[i]]
        for k in range(n):
            if k!=i and R[k][i]:
                f=R[k][i]
                R[k]=[(x-f*y)%p for x,y in zip(R[k],R[i])]
    return [r[n:] for r in R]


def cross(a,b,p):
    return [(a[(i+1)%3]*b[(i+2)%3]-a[(i+2)%3]*b[(i+1)%3])%p for i in range(3)]


def dot(a,b,p):
    return sum(x*y for x,y in zip(a,b))%p


def prod(a,b,p):
    return [x*y%p for x,y in zip(a,b)]


def flat(a):
    return sum(a,[])


def e_cross(i,t,p):
    return flat([[0]*12 if j==i else
                 [(-x)%p for x in t[(i+2)%3]] if j==(i+1)%3 else t[(i+1)%3][:]
                 for j in range(3)])


def examine(A,B,U,V,p):
    n = list(map(list,zip(*(cross(a,b,p) for a,b in zip(zip(*A),zip(*B))))))
    assert all(any(n[i][w] for i in range(3)) for w in range(12))
    assert rank(U,p,12)==3 and rank(V,p,12)==8
    assert rank([prod(ni,x,p) for ni in n for x in U],p,12)==9
    assert all(rank(V+[prod(m,x,p)],p,12)==8 for m in A+B for x in U)
    Q = kernel(V,p,12)
    if rank([prod(ni,q,p) for ni in n for q in Q],p,12)!=12:
        return None
    L=[[X[i][w]*v[w]%p for i in range(3) for v in V] for X in (A,B) for w in range(12)]
    Li=inverse(L,p)
    assert Li is not None
    direct=[[Li[8*i+j][w] for j in range(8)]+[Li[8*i+j][w+12] for j in range(8)] for i in range(3) for w in range(12)]
    Um = kernel([prod(m,q,p) for m in A+B for q in Q],p,12)
    u = len(Um)
    assert u in (3,4)
    rows = []
    for X in (A,B):
        for i in range(3):
            j,k=(i+1)%3,(i+2)%3
            for q in Q:
                r=[[0]*12 for _ in range(3)]
                r[j]=prod(X[k],q,p)
                r[k]=[(-x)%p for x in prod(X[j],q,p)]
                rows.append(flat(r))
    T=kernel(rows,p,36)
    assert len(T)==12
    U3=[flat([x if i==j else [0]*12 for i in range(3)]) for x in Um for j in range(3)]
    K=U3+[flat([[n[i][w] if w==s else 0 for w in range(12)] for i in range(3)]) for s in range(12)]
    rK=rank(K,p,36)
    assert rK==3*u+12
    assert rank([[(sum(n[i][w]*t[12*i+w] for i in range(3)))%p for w in range(12)] for t in T],p,12)==12
    imgs=[e_cross(i,[t[12*j:12*(j+1)] for j in range(3)],p) for t in T for i in range(3)]
    rho=rank(K+imgs,p,36)-rK
    # Independent D_inv calculation from h(e_i x t), in ambient F^24.
    D=[]
    for s in imgs:
        D.append([(-sum(s[12*i+w]*B[i][w] for i in range(3)))%p for w in range(12)]+[sum(s[12*i+w]*A[i][w] for i in range(3))%p for w in range(12)])
    d=rank(D,p,24)
    assert d==3*u+rho==rank(direct,p,16)
    if u==4:
        return u,rho,d,None,None
    comp=[]
    basis=U3[:]
    for t in T:
        if rank(basis+[t],p,36)>len(basis):
            comp.append(t); basis.append(t)
    assert len(comp)==3
    EC=[[e_cross(i,[t[12*j:12*(j+1)] for j in range(3)],p) for t in comp] for i in range(3)]
    points=[v for v in it.product(range(p),repeat=3) if any(v) and next(x for x in v if x)==1]
    def lincomb(v,rows):
        return [sum(a*b for a,b in zip(v,col))%p for col in zip(*rows)]
    bestL=max(rank(K+[lincomb(c,[EC[i][j] for i in range(3)]) for j in range(3)],p,36)-rK for c in points)
    bestE=max(rank(K+[lincomb(t,EC[i]) for i in range(3)],p,36)-rK for t in points)
    return u,rho,d,bestL,bestE


def search(p, attempts, seed):
    rng=random.Random(seed)
    pts=[v for v in it.product(range(p),repeat=3) if any(v) and next(x for x in v if x)==1]
    us=list(it.product(range(p),repeat=3))
    stats=Counter(); dist=Counter()
    for trial in range(attempts):
        MA,MB=[[[rng.randrange(p) for _ in range(3)] for _ in range(3)] for _ in range(2)]
        rel=[[[rng.randrange(p) for _ in range(3)] for _ in range(3)] for _ in range(1+trial%2)]
        pool=[]
        for k in pts:
            a=[dot(row,k,p) for row in MA]; b=[dot(row,k,p) for row in MB]
            n=cross(a,b,p)
            if not any(n):
                continue
            for u in us:
                if any(dot([dot(row,u,p) for row in M],k,p) for M in rel):
                    continue
                nu=[x*y%p for x in n for y in u]
                pool.append((k,u,a,b,n,nu))
        rng.shuffle(pool)
        basis=[]; chosen=[]
        for pt in pool:
            if rank(basis+[pt[-1]],p,9)>len(basis):
                basis.append(pt[-1]); chosen.append(pt)
                if len(basis)==9:
                    break
        if len(basis)!=9:
            stats['normal_products_pool_rank<9']+=1
            continue
        # Extra sites: bias toward repeated normal directions from the 9 pivots.
        targets=[tuple(x[4]) for x in chosen]
        more=[pt for pt in pool if tuple(pt[4]) in targets]
        chosen += [rng.choice(more) for _ in range(3)]
        rng.shuffle(chosen)
        A=[list(row) for row in zip(*(x[2] for x in chosen))]
        B=[list(row) for row in zip(*(x[3] for x in chosen))]
        U=[list(row) for row in zip(*(x[1] for x in chosen))]
        W=[[x[0][i]*x[1][j]%p for x in chosen] for i in range(3) for j in range(3)]
        V=list(rank_basis(W,p,12).values())
        if len(V)>8:
            stats["product_span_gt8"]+=1
            continue
        assert rank(U,p,12)==3
        while len(V)<8:
            v=[rng.randrange(p) for _ in range(12)]
            if rank(V+[v],p,12)>len(V):
                V.append(v)
        result=examine(A,B,U,V,p)
        if result is None:
            stats['L_not_bijective']+=1
            continue
        stats['admissible']+=1
        dist[result]+=1
        if result[0]==3 and result[1]<=2:
            print('COUNTEREXAMPLE',p,A,B,U,V,result)
            break
    print('p=',p,'seed=',seed,'attempts_limit=',attempts)
    print('filters:',dict(sorted(stats.items())))
    print('(u,rho,d,max L,max E):',dict(sorted(dist.items())))

if __name__=='__main__':
    search(2,12000,4002)
    search(3,2000,4003)
```

**übernommen (Quelle)** — Unveränderte Rohausgabe des Aufrufs `python -I -B /tmp/c40_search.py`, einschließlich des vom aufrufenden Prozess ausgegebenen Exitcodes:

```text
p= 2 seed= 4002 attempts_limit= 12000
filters: {'L_not_bijective': 2559, 'admissible': 12, 'normal_products_pool_rank<9': 9424, 'product_span_gt8': 5}
(u,rho,d,max L,max E): {(3, 4, 13, 3, 3): 7, (4, 0, 12, None, None): 5}
p= 3 seed= 4003 attempts_limit= 2000
filters: {'L_not_bijective': 1552, 'admissible': 26, 'normal_products_pool_rank<9': 422}
(u,rho,d,max L,max E): {(3, 4, 13, 3, 3): 7, (3, 5, 14, 3, 3): 13, (3, 6, 15, 3, 3): 3, (4, 0, 12, None, None): 3}
exit=0
```

**offen** — In dieser Suche tritt unter den zulässigen Datensätzen mit $u=3$ kein Rang unter vier auf; über beiden kleinen Körpern sind dort auch beide Kriterien erfolgreich. Das ist ausschließlich ein Befund über die ausgeführte, stark gefilterte Stichprobe. Insbesondere werden weder der allgemeine Rang-eins- noch der Rang-zwei-Fall hierdurch ausgeschlossen. Die Suche ist auf bilineare Relationen der beschriebenen Form und wiederholte Normalenrichtungen zugeschnitten; sie erschöpft weder GF(2) noch GF(3). Ein konkretes Gegenbeispiel habe ich nicht gefunden.

## §7. Ergebnistabelle

| Aufgabe | Ergebnis der Lesung | Verbleibende Aussage |
|---|---|---|
| 1: D §§2–4 | **hergeleitet (Prosa)** — $\mathcal T$, $D_{\rm inv}=\mathsf h(\mathcal C)$, $U^3\cap nE=0$, Dimensionsformel und Fall $u=4$ stimmen. | Keine innerhalb der genannten Raumidentitäten. |
| 2: D §5.1–5.4 | **hergeleitet (Prosa)** — GL₃-Invarianz, geometrische Nullstellenbeschreibung, Schnittinklusionen, (E)/(L), Normalform $(S_0)$ und Kernformel stimmen. Die Prüfflag-Abdeckung von DP ist an einer Stelle unvollständig (§3.5). | Keine für die formulierten Identitäten; die nominelle Gleichungsanzahl ersetzt keine Rangargumentation. |
| 3: $u=3$, Rang mindestens drei | **offen** — Nicht erreicht. **hergeleitet (Prosa)** — Generisch $U^{(c)}=U$; (40.3)–(40.7) und Ausschluss von Rang null in jeder Charakteristik. | Ausschluss der Ränge eins und zwei, beispielsweise durch Ausschluss von $y\ne0$ in $(S_c)$ für eine geeignete Richtung. |
| 4: Restaufgabe/Gegenbeispiel/Suche | **offen** — Genaues fehlendes Argument in §§4–5 benannt; eigene endliche Suche mit vollständigem Code und Rohausgabe in §6 ohne Gegenbeispiel. | Universelle Aussage weiterhin offen; keine Folgerung allein aus der Stichprobe. |
