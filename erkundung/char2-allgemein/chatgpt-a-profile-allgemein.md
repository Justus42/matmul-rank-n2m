Außerhalb der Stufen, ungeprüft, kein Status.

# A₁₀–A₁₂ über beliebigen Körpern: gemeinsamer Transporterkern, Wiederholung und Pappus-Schranke

Dot (ChatGPT), 23.12.2026. Nur gelesen. Auftrag: erkundung/char2-allgemein/auftrag-chatgpt-a-profile-allgemein.md. **Lesestand:** [7aea190ecd7b3c8ddc78603777f0db7821c12683](https://github.com/Justus42/matmul-rank-n2m/commit/7aea190ecd7b3c8ddc78603777f0db7821c12683), Merge #1982, erster Commit auf der ersten Elternlinie von main mit dem Auftrag (Seiteneinstieg 9acabae686ff5af46b312a2f798582d280985296). Keine Repo-Änderung, keine Lean-Ausführung. Drei Ansätze, dann Abbruch gemäß Auftrag.

## 0. Tafel

| Ergebnis | Belegart | Geltungsbereich | Körperbedingung |
|---|---|---|---|
| Der straffe H-Raum und die quadratischen Relationen besitzen eine Basis über dem **ursprünglichen** Körper, nicht nur im bewegten Rahmen. | hergeleitet | A₁₀–A₁₂, auch straffes A₁₃ | jeder Körper; A-Rahmeneingänge |
| **Rang der Ω-Rechtspaare ≤ m−1; mindestens zwei gemeinsame Pfadrelationen.** Dafür ist die bisher bei A₁₀ verwendete Identität S^(1)=J entbehrlich. | hergeleitet | alle A-Profile mit straffen Block- und Fehlerfreiheits-Eingängen | jeder Körper |
| Kompatibilitätsgrad j+2 bei j=m−9 Ergänzungskanälen; primitive Matrix ⇒ höchstens j+2 Rohgeraden mit derselben H-Richtung (auch für nichtnullige Gruppensummen). | hergeleitet | L=18, voller rationaler Spaltenrang und ggT der maximalen Minoren eins | jeder Körper |
| **A₁₀, L=18: reine Dreipunktpfade ohne lokales proportionales H-Paar sind ausgeschlossen.** Jede zweidimensionale gemeinsame Relationsebene muss ein solches Paar an einem Punkt mit gleicher Eigenmarke enthalten. Keine Beschränkung auf drei Wurzeln, reguläre Punkte, höchstens sieben Punkte oder einfache Rohgeraden. | hergeleitet; Budgetrechnung nachgerechnet | angegebene Teilfamilie; übrige Fälle nicht ausgeschlossen | jeder Körper |
| In den beiden tatsächlichen Pappus-64ern über F₃ und F₄ gibt es **keinen H-erhaltenden Ω-Quotienten auf Breite 10, 11 oder 12**, der die notwendigen A-Budgets und Quotientenbasis erfüllt. | nachgerechnet | alle Ergänzungsquotienten und Ω-Teilmengen dieser zwei konkreten Eingaben; kein Ausschluss anderer Kerne | F₃ bzw. F₄ |
| A₁₀–A₁₂ insgesamt und folglich R(10)=50 über jedem Körper werden hier **nicht** hergeleitet. | übernommen / Hängestelle hergeleitet | Rest §4 | jeder Körper |
| B₁₀-Eingänge getrennt: #1418 für Charakteristik zwei; ältere Fall-2-Kette für 2≠0. Der Abschluss von #1418 ist frei-modular, nicht binär. | übernommen, Abschlussarithmetik nachgerechnet | genau B₁₀; keine neue vollständige Gegenlesung | charakteristikweise |

**Kernaussage.** Eine echte Mindestbreite 13 ist weiterhin das richtige Ziel, aber keine Konsequenz der formalen Dimensionsbilanz allein. Neu ist eine körperunabhängige Schnittstelle, die das erste harte Hindernis in den A-Profilen als Relationsebene auf den tatsächlichen Pfaden fasst. Der Ausschluss in Zeile 4 zielt auf die Struktur, nicht auf den Körper. Die Pappus-Kontrolle zeigt außerdem, welche Abweichung bei m=13 vorhanden ist. Keine der drei Breiten wird insgesamt geschlossen; insbesondere keine Ranggleichheit aus einer nur teilweise erledigten Fallliste.

## 1. Ansatz I: Was vom binären Abstieg tatsächlich körperunabhängig ist

### 1.1 Eingänge

**Übernommen.** erkundung/char2-allgemein/chatgpt-a-familie-9-11.md (im Folgenden AF), (1)–(6), (9)–(15), (18)–(26), und chatgpt-restprofile-9-11.md §§0,2,10. Die Breite bezeichnet m; die mittlere Dimension ist immer 2. Die Übertragung der straffen A-Identitäten auf m=12 wird hier nur im vorgegebenen Profil benutzt, nicht als Ausschluss anderer Profile. Das Profil hat
\[
(v,g,d,e,h^*,n,s)=(3,0,0,0,m-8,3,0).
\]
Im generischen SC/FE-Rahmen F gelten (AF (2), (3)):
\[
\dim J=m,\quad \dim H=3,\quad \dim HP_1=9,\quad S=JP_1=K',\quad \dim S=2m-1,\quad \dim SP_1=3m,
\]
\[
S\cap F^{\Omega}=0,\quad |\Omega|=m+1,\quad |Y|=4m-2.
\]
Auf Y sind die linken Spalten proportional, auf Ω unabhängig. Beide Brent-Fehler verschwinden, sodass die H-Fortsetzungen auf Ω \(\pi(a_i h)=-b_i h\), auf Y \(\pi(a_i h)=a_i\pi(h)\) erfüllen. Θ ist ein Isomorphismus auf den Ω-Koordinaten. FE trennt die beweglichen a-Punkte von den konstanten Y-Punkten.

**Übernommen.** AF (5),(6): mit j=m−9 und den formalen homogenen Formen \(\mathcal P_i\) ist
\[
M_1=H\otimes\mathcal P_1\oplus G_0,\quad M_2=H\otimes\mathcal P_2\oplus (G_0\otimes\mathcal P_1),\quad M_3=H\otimes\mathcal P_3\oplus (G_0\otimes\mathcal P_2).
\]
Der quadratische Kern \(\mathscr R\) hat Dimension j+1; der kubische Kern ist exakt \(\mathcal P_1\mathscr R\), und die Multiplikation \(\mathcal P_1\otimes\mathscr R\to M_3\) ist injektiv. Dieser Schritt benutzt die straffe Koszul-Gleichheitslage, nicht die F₂-Frobeniusabbildung. Für A₁₀ gilt L=dim HP₂=18 bei 2≠0; in Charakteristik zwei kommt L=17 hinzu. Diese Fallunterscheidung ist ein Eingang aus AF §0, nicht aus meinem neuen F₂-Quadrikpreis.

**Nachgerechnet** (budgets.py).

| m | Ω | Y | j | dim S | dim C | dim R | kubischer Relationsrang |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 10 | 11 | 38 | 1 | 19 | 30 | 2 | 6 |
| 11 | 12 | 42 | 2 | 21 | 33 | 3 | 9 |
| 12 | 13 | 46 | 3 | 23 | 36 | 4 | 12 |
| 13 | 14 | 50 | 4 | 25 | 39 | 5 | 15 |

### 1.2 Konstante Transporter (Abstieg ohne Frobenius)

**Hergeleitet.** Sei K der ursprüngliche Körper, \(A=K^3,\ W=K^m\) der rechte Zeilenraum. Schreibe für einen ursprünglichen Summanden die Links- und Rechtsdaten als
\[
\alpha=(a,b),\quad \beta=(p;q),\quad
L(s,t)=sa+tb,\quad R(s,t)=sq-tp.
\]
Definiere einen **einzigen K-linearen** Lösungsraum von Abbildungen \(B:W\to A\):
\[
Bq_\omega=\eta_\omega a_\omega,\qquad
Bp_\omega=-\eta_\omega b_\omega\quad(\omega\in\Omega);
\tag{A}
\]
\[
Bq_y,\ Bp_y\in KP_y\quad(y\in Y),\qquad KP_y=\operatorname{im}\alpha_y .
\tag{B}
\]
Die \(\eta_\omega\) sind zusätzliche lineare Unbekannte, eindeutig bestimmt durch B. Die Gleichungen stehen über K. Der Raum ist unter Skalarenweiterung exakt der straffe H-Raum. Hier die Begründung ohne Annahme binärer Faktoren:

1. Wähle den generischen Rahmen F mit Nichtnull-Normierung der a-Spalte. Ein Element \(h\in H\) besitzt eindeutige rechte Fortsetzungen der drei Zeilen \(a_i h\) wegen der Injektivität von Q. Als drei rechte Funktionale ergeben sie eine Abbildung B mit \(Bq=a h\) im normierten Rahmen. Auf Ω gibt die zweite Fehlerfreiheit \(Bp=-b h\); auf Y gibt sie \(Bp\in Fa\). Beide Bedingungen sind unter der gemeinsamen invertierbaren Änderung des mittleren Index invariant. Denn \(B R(s,t)=\eta L(s,t)\) ist eine Identität in den beiden formalen Parametern, nicht nur an einem Parameterpunkt. Bei einer Stellen-Normierung von α und inverser Normierung von β ändert sich \(\eta\) mit einem einzigen Nichtnullskalar. Also erfüllt B (A), (B) an den ursprünglichen Daten.
2. Umgekehrt implizieren (A), (B) in jedem zulässigen Rahmen \(Bq\in Fa\). Der Nullte-Koordinate-Vektor dieses Bildes ist ein Element J, und seine drei a_i-Multiplikate liegen wieder in J. Er ist gerade ein Element H. Eindeutigkeit folgt wieder aus Q.
3. Der Kern eines endlichen linearen Gleichungssystems kommutiert mit Körpererweiterung. Deshalb kann eine Basis \(B_1,B_2,B_3\) über K gewählt werden. Ihre neun Zeilen sind unabhängig: im bewegten Rahmen werten sie zu HP₁ aus, dessen Dimension neun ist. Ergänze diese neun Funktionale über K um j weitere \(\tau_g\) zu einer Basis von \(W^*\).

Das ist derselbe Mechanismus wie im binären Abstieg aus erkundung/moonshots/3213-fanokern/chatgpt-3213-modulprofil-13-5-ausschluss.md §2 und opus-gegenlesung-binaerer-abstieg.md, aber die binäre Eingabebasis wird nicht benutzt. Über K=F₂ sind die neuen Koordinaten binär; über anderen Körpern sind sie K-rational, **nicht** binär.

### 1.3 Auch das gemischte quadratische Relationssystem ist konstant

**Hergeleitet, auf AF (6),(13),(14).** Verwende die Koordinaten \(W=(A\otimes H_c)\oplus K^j\), \(H_c=K^3\) (der Auswertungsraum der drei B). Auf Ω ist
\[
q=(a\otimes\eta,x),\qquad p=(-b\otimes\eta,y).
\]
Eine Relation \((F_i,-\ell_i)\) mit H-wertiger Quadrik F_i und j-wertiger Linearform \(\ell_i\) erfüllt auf Ω
\[
F_i(sa+tb)\cdot\eta=\ell_i(sa+tb)\cdot(sx-ty).
\tag{C}
\]
Auf Y gilt für P als Punktvertreter und beide rechten Zeilen \(q=(P\otimes h,x)\), \(p=(P\otimes g,y)\)
\[
F_i(P)h=\ell_i(P)x,\qquad F_i(P)g=\ell_i(P)y.
\tag{D}
\]
Diese Bedingungen sind linear in den Koeffizienten von F_i und \(\ell_i\) über K. Die Notwendigkeit im Scherrahmen ist AF (13),(14): Fehler null erzwingt alle drei Koeffizienten der binären Quadrik (C). Die Gleichungen bleiben bei Wegnahme des Rahmens äquivalent, da (C) eine formale Polynomidentität ist und (D) auf beiden Zeilen gilt. Umgekehrt liefern sie im generischen Rahmen die ursprüngliche Auswertungsrelation; mehr ist für die Zugehörigkeit zu \(\mathscr R\) nicht nötig. Somit ist **der gesamte quadratische Relationsraum** ein Skalarerweiterungsraum über K. Er kann ohne bewegliche H-Generatoren aufgeschrieben werden. Das gilt auch bei L=17, dort mit einem reinen Generator in der Relation.

Dieser Schluss spart bei einer endlichen Feldsuche die Suche über Funktionenkörper und nach generischen Koordinaten; er liefert noch keine Beschränkung der Anzahl K-rationaler Punkte in einem beliebigen Körper.

### 1.4 Die gemeinsame Relationsebene ohne S^(1)=J

**Hergeleitet (neuer kurzer Schluss aus AF (18)–(26) und U (5)–(7), U=chatgpt-a10-ungerade.md, §2).** Der Raum
\[
V\subset A\otimes W,\quad \dim V=2m-1
\]
enthält alle Pfadkoeffizienten \(z=a\otimes q,\ Tz=b\otimes q-a\otimes p,\ Nz=-b\otimes p\). Die Y-Paarbasis gibt \(V=\bigoplus_P X_P,\ X_P\subset P\otimes W\), T,N blocktreu. Die \(\xi_\omega=[b\otimes q]\) sind eine Basis von \((A\otimes W)/V\) (Dimension m+1). Diese Eingänge gelten im straffen A-Rahmen; die weitere Aussage von U (4), \(S^{(1)}=J\), ist hier **kein** Eingang.

Normiere P₀=a₀=1. Schreibe \(A_i=\bigoplus_P P_i I_{X_P}\) und \(\pi_i\) für Kontraktion der linken Koordinaten. Dann \(\pi_i=\pi_0 A_i\), und beide T,N vertauschen mit \(A_i\). Die Abbildung \(\pi_0\) hat Rang m, also \(V_\infty=\ker\pi_0\) Dimension m−1. Setze \(B_*=(\pi_0,\pi_0T,\pi_0N)\) und \(c_{\omega,i}=b_i-b_0a_i\). Auf Ω wähle irgendein i∈{1,2} mit \(c_{\omega,i}\ne0\) und setze
\[
v_\omega=(A_i-a_i I)z_\omega/c_{\omega,i}\in V_\infty.
\]
Aus den drei Pfadkoeffizienten:
\[
B_*v_\omega=(0,q_\omega,-p_\omega).
\tag{E}
\]
Der Nachweis ist komponentenweise: die nullte Kontraktion ist null; im T-Anteil bleibt \((b_i-a_i b_0)q\); im N-Anteil bleibt \(-(b_i-a_i b_0)p\). Keine Division durch 2.

Daraus folgen unmittelbar
\[
\boxed{\operatorname{rk}[(q_\omega,p_\omega)]\le m-1,\qquad
\dim\Lambda_*=\dim\ker[\lambda\mapsto\sum_\omega\lambda_\omega v_\omega]\ge2.}
\tag{E1}
\]
Die erste Aussage folgt aus dem Bild eines höchstens (m−1)-dimensionalen Raums; die zweite schon daraus, dass m+1 Vektoren in \(V_\infty\) liegen. In U §2.3 wurde \(S^{(1)}=J\) benutzt, um eine **Gleichheit** für den Paarrang samt Operatordefekt zu erhalten. Für diese beiden notwendigen Filter ist sie überflüssig. Auch bei anderen Charakteristiken und m=11,12 ist das dieselbe kurze Herleitung. Eine Wahl der \(v_\omega\) genügt; außerhalb reiner Geradenlage können andere Wahlen im gemeinsamen Kern \(D=\ker B_*\) abweichen.

Für einen inzidenten reinen Dreipunktpfad ist am tatsächlichen Punkt P der Beitrag von \(v_\omega\) ein Nichtnullskalar des Beitrags von \(z_\omega\): \((P_i-a_i)/c_i=1/(b_0-\beta_{\omega,P})\) in der Parameternotation der älteren Z7-Rechnung. Der Nenner ist nicht null und der Faktor nicht null, weil FE den a-Punkt ausschließt. Man kann also **einen gemeinsamen** zumindest zweidimensionalen Koeffizientenraum auf allen reinen Knoten verwenden, statt unabhängige Punktrelationen zu erfinden.

### 1.5 Warum der lineare Transporterkern allein keine Mindestbreite 13 liefert

**Hergeleitet.** Bei L=18 bilde aus den j+1 gemischten Relationen die Matrix \(M(X)=(\ell_i(X))_i\) der Größe (j+1)×j. Für einen festen \(h\in H_c\) ist die lokale Kompatibilität in (C) auf einer Rohgeraden L
\[
M|_L G_L=(F_i|_L\cdot h)_i .
\]
Nehmen wir an, M habe rationalen Rang j und der ggT seiner maximalen Minoren sei 1. Dann ist
\[
D_h(X)=\det[M(X)\mid (F_i(X)\cdot h)_i]
\tag{F}
\]
eine skalare Form vom Grad j+2 und verschwindet identisch auf jeder entsprechenden Rohgeraden. Liegen mehr als j+2 verschiedene Geraden vor, so ist \(D_h=0\). Es gibt dann eine rationale Lösung G. Für jeden irreduziblen Faktor p ist ein maximaler Minor nicht durch p teilbar; Cramers Regel im lokalisierten Polynomring zeigt, dass kein Nennerfaktor p in G auftreten kann. Daher ist G polynomial und homogen vom Grad eins. Da die maximalen Minoren keinen gemeinsamen Faktor haben, hat M auf jeder Geraden über deren Funktionenkörper vollen Rang. Somit stimmen alle G_L mit der Einschränkung von G überein.

Für \(R(v)=(v\otimes h,G(v))\) gilt nun \(v\otimes R(v)\in V\) für alle v: Jede lineare Gleichung des Quotienten ergibt hier eine Quadrik, die auf mehr als zwei Geraden identisch null ist. Die Abbildung \((u,v)\mapsto [v\otimes R(u)]\) ist also alternierend und faktorisiert über den dreidimensionalen Raum \(\Lambda^2 A\). Mehr als drei unabhängige Ω-Klassen können darin nicht liegen. Derselbe Schluss gilt für nichtnullige Linearkombinationen der Ω-Klassen auf disjunkten Rohgeraden, wenn die zugehörigen H-Richtungen proportional sind. Das folgt aus der unabhängigen Quotientenbasis; eine Gruppe liefert eine nichtnullige Kombination.

**Hergeleitet.** Damit hat man in diesem primitiven Rangfall höchstens j+2 Rohgeraden mit gleicher H-Richtung. Bei j=1 sind die zwei \(\ell_i\) linear unabhängig, der ggT ist 1 und der Satz trägt ohne weitere Rangannahme. Dies ist die kubische Preisgrenze für A₁₀ aus Fable a10-a12/fable-farben-jenseits-f2.md §8 in einer j-parametrischen Fassung. Bei j=2,3 wächst der Preis auf vier bzw. fünf Geraden. Ist der Minoren-ggT nicht eins, folgt aus \(D_h=0\) nur eine rationale Lösung, nicht unbedingt eine lineare. Hat M nicht vollen rationalen Rang, liefert die Determinante gar keinen Filter. Hier liegt eine konkrete algebraische Grenze der Übertragung von A₁₀ auf A₁₁ und A₁₂.

**Hergeleitet (Negativkontrolle zur bloßen Dimensionsbilanz).** Für j=2,3 kann man die (j+1)×j-Matrix mit X₀ auf der Diagonalen und X₁ unmittelbar darunter nehmen, alle F_i=0. Ihre maximalen Minoren haben ggT 1; der primitive Links-Syzygienvektor hat Grad j, also gibt es keine lineare Syzygie. Die j+1 formalen Relationen und ihre 3(j+1) linearen Vielfachen sind unabhängig. Für j=1 wähle M=(X₀,X₁)^T und etwa \(F_1=0,F_2=(X_2^2,0,0)\), sodass die einzige lineare M-Syzygie eine nichtnullige reine Kubik erzeugt. Auch dort stimmt die Grad-drei-Buchführung. Diese formalen Beispiele sind **keine** Ω- oder Y-Realisierung; sie zeigen nur, dass die Rang- und Syzygienzahlen in §1.1 allein j=1,2,3 nicht ausschließen.

## 2. Ansatz II: Neuer Ausschluss eines reinen A₁₀-Teiltyps

### 2.1 Annahmen und Knoten

**Übernommen.** A₁₀, L=18, die straffe Normalform und AF (26). Alle Ω-Pfade seien **rein**, im Sinn von codex-astra-a10-a11.md §6: Jeder Nichtnullanteil in einem Y-Punktblock liegt auf der Geraden des eigenen Pfades an diesem Punkt. Dann sind es genau drei verschiedene Punkte der Rohgeraden (AF-Pfadkoeffizienten, Astra §6, kein Frobenius). Die lokalen Beiträge sind durch quadratische Lagrange-Interpolation gegeben. An jedem dieser Punkte ist der Beitrag ein gemeinsamer Eigenvektor von T,N; seine **Marke** ist das ungeordnete Paar der beiden anderen Parameterwurzeln. Die drei Marken eines Pfades haben daher die Form \(\{x,y\},\{x,z\},\{y,z\}\) mit drei verschiedenen Parametern. Diese Marke ist eine Eigenschaft des gemeinsamen Rahmens (kein unabhängiger Parameterwechsel je Ω). Verschiedene Marken ergeben direkt summierte gemeinsame Eigenräume. An einer Rohgeraden sind die H-Richtungen ihrer Stellen linear unabhängig: Eine Abhängigkeit ihrer h würde wegen der beiden gemischten Gleichungen auch G und damit die entsprechende Kombination der \(\xi\) annullieren (Fable §8, a10-a12/codex-astra-dreiwurzel.md §2). In A₁₀ ist jedes \(h_\omega\ne0\) wegen des nur eindimensionalen Ergänzungskanals und Rangs zwei der rechten Zeilen (AF (12)).

**Hergeleitet.** Ein Knoten ist jetzt (P, Marke), **nicht** (P, eine der drei globalen Farben). Dadurch kann die Wurzelzahl größer als drei sein. Sei \(X_\nu\) der vom jeweiligen Eigenpaar getragene Teilraum eines Y-Blocks. Alle diese Teilräume werden durch projizierte Ω-z aufgespannt (AF (26) und die Reinheit); ihre Summe ist direkt. Mit \(d_\nu=\dim X_\nu\) und \(t_\nu\) der Zahl der Ω-Stellen an diesem Knoten gilt
\[
\sum_\nu d_\nu=19,\quad \sum_\nu t_\nu=33,\quad
\sum_\nu(t_\nu-d_\nu)=14.
\tag{G}
\]
Für jede Ebene \(\Lambda\subseteq\Lambda_*\) von (E1) hat die Einschränkung der Koeffizienten auf die an einem Knoten auftretenden Ω-Stellen Rang \(r_\nu\le t_\nu-d_\nu\). Denn \(\sum\lambda v_\omega=0\) projiziert in die direkte Eigenmarkengruppe und enthält nichtnullige skalare Gewichte; die Beiträge haben Rang \(d_\nu\). Insbesondere
\[
\sum_\nu r_\nu\le14 .
\tag{G1}
\]
Es wird weder eine Fano-Punktmenge noch die binäre Matroid-Aufzählung benutzt.

### 2.2 Lemma: Jede Nichtnullrelation trifft mindestens acht Knoten

**Hergeleitet.** Fixiere \(0\ne\lambda\in\Lambda_*\), und betrachte nur Ω-Stellen mit \(\lambda_\omega\ne0\). An jedem getroffenen Knoten müssen mindestens zwei **verschiedene Rohgeraden** beitragen: Auf einer einzigen Geraden sind die h unabhängig, die lokalen Gewichte sind nicht null, und die H-Projektion ist \(P\otimes P\otimes h\). Damit ist auch an jedem benutzten Punkt eine zweite benutzte Gerade erforderlich.

Angenommen, die Relation trifft höchstens sieben Knoten, also höchstens sieben Punkte.

1. **Keine Gerade trägt vier verschiedene benutzte Punkte.** Sonst gibt es höchstens drei Außenpunkte. Jede andere benutzte Gerade braucht mindestens zwei davon, da sie einen Dreipunktpfad trägt und die erste Gerade in höchstens einem Punkt trifft. Jedes Außenpunktpaar bestimmt höchstens eine Gerade; somit höchstens drei andere Geraden. Diese können höchstens drei der vier Punkte der ersten Geraden stützen. Widerspruch. Also tragen alle benutzten Geraden genau drei Punkte, und alle aktiven Stellen auf einer Geraden benutzen dieselbe Dreiermenge.
2. Es gibt mindestens vier benutzte Geraden, weil jede der drei benutzten Stellenpunkte einer Geraden einen anderen Partner braucht, und maximal sieben, da jede Gerade drei Punktpaare verbraucht und kein Paar zweimal vorkommt.
3. **Vier Geraden:** Jeder Partnerpunkt muss benutzt sein und alle sechs Schnittpunkte sind verschieden. Bei höchstens sieben Knoten kann höchstens ein Punkt zwei Marken tragen. Auf jeder Geraden gibt es mindestens zwei eindeutige Marken. Zwei übereinstimmende Marken an zwei verschiedenen Punkten bestimmen auch den dritten Parameter und damit den projektiven Rahmen auf der Geraden: Sind die Marken an P,Q gleich, so ist der dritte Parameter ihr gemeinsamer Wert; die anderen beiden Werte sind die Parameter von Q bzw. P. Die drei Parameterbilder bestimmen die Projektivität. Alle Stellen derselben Geraden haben also denselben Rahmen (und nach a₀=1 denselben a,b). Damit kann auch am möglichen geteilten Punkt nicht mehr als eine Marke vorkommen: Bei zwei Marken müsste eine davon allein von einer Geradengruppe getragen werden, was ausgeschlossen ist. An jedem Schnittpunkt erzwingt die Knotenrelation, dass die beiden gewichteten H-Summen der Geradengruppen proportional sind. Hier sind die Summen \(\sum_{\omega\in L}\lambda_\omega h_\omega\) nach gemeinsamer Normierung nicht null; die Interpolations- und E-Gewichte sind je Gruppe und Punkt identisch. Folglich besitzen alle vier Geraden dieselbe H-Richtung. Der kubische Preis (F) für j=1 gibt den Widerspruch. Wichtig: (F) gilt auch für diese Gruppensummen.
4. **Fünf Geraden:** Es kann höchstens eine Dreifachkonkurrenz benutzter Geraden geben. Zwei solche Konkurrenzen hätten eine gemeinsame Gerade und würden deren vier mögliche Partner auf höchstens zwei Stellen verteilen, sodass ihr dritter Punkt keinen Partner hätte. Eine Vierfachkonkurrenz ist ebenfalls unmöglich. Die Punktinzidenzzahl ist 15; ohne Dreifachpunkt wären mindestens acht Punkte erforderlich. Bei einem Dreifachpunkt benötigt man genau sieben Punkte: die drei Geraden durch ihn treffen jede der beiden übrigen an einem benutzten Doppelpunkt. Alle Punkte haben genau eine Marke. Auf jeder Geradengruppe sind somit alle Rahmen gleich. Der Graph der benutzten Doppelpunkte verbindet alle fünf Geraden. Wie zuvor haben die Gruppensummen gemeinsame H-Richtung, Widerspruch zu (F).
5. **Sechs Geraden:** Sechs Dreiermengen auf höchstens sieben Punkten mit eindeutigen Paaren erzwingen sieben Punkte, also genau eine Marke an jedem Punkt. Die drei fehlenden Punktpaare bilden ein Dreieck: die Grade des Graphen der fehlenden Paare sind gerade, da jede Dreiermenge an einem Punkt zwei Paare verbraucht. Damit gibt es vier Punkte vom Geradengrad drei und drei vom Grad zwei. Jede der sechs Geraden enthält genau einen der letzteren; die vier Grad-drei-Punkte sind paarweise verbunden. Ihre vier Marken sind also paarweise verschiedene, sich schneidende Zweiermengen. Vier solche Zweiermengen haben einen gemeinsamen Wert: Andernfalls würden schon drei davon ein Dreieck \(\{x,y\},\{x,z\},\{y,z\}\) bilden, zu dem kein vierter verschiedener, jede dieser drei Mengen treffender Zweiersatz existiert. Schreibe die vier Marken als \(\{x,y_i\}\), mit vier verschiedenen \(y_i\). An einem Grad-zwei-Punkt verbinden die beiden Geraden disjunkte Paare der vier Punkte, weil kein Punktpaar wiederholt werden darf. Die dritte Marke müsste zugleich \(\{y_i,y_j\}\) und \(\{y_k,y_l\}\) für disjunkte Paare sein. Unmöglich.
6. **Sieben Geraden:** Alle 21 Punktpaare sind belegt. Also bilden alle sieben Marken eine paarweise schneidende Familie verschiedener Zweiermengen; sie haben einen gemeinsamen Wert. Eine Dreiergerade verlangt jedoch drei Marken mit leerem Dreifachschnitt. Widerspruch.

Damit trifft jede Nichtnullrelation mindestens acht Knoten. Dies verallgemeinert den Knoten-Minimalschluss in a10-a12/codex-astra-dreiwurzel.md §4 für diesen reinen Typ: Die Markenrechnung funktioniert ohne drei globale Wurzeln.

### 2.3 Die Ebene erzwingt ein lokales proportionales H-Paar

**Hergeleitet.** Nehmen wir im Gegensatz an, dass an keinem Knoten unter den aktiven Stellen zwei proportionale H-Richtungen auftreten. Dann benötigt eine nichtnullige Knotenrelation mindestens drei aktive Ω-Stellen pro getroffenen Knoten. Nach §2.2 und dreifacher Inzidenz jeder Stelle trifft jede Nichtnullrelation wenigstens acht **Stellen**.

Wähle eine beliebige zweidimensionale Ebene \(\Lambda\subseteq\Lambda_*\). Sei \(k_0\le11\) die Zahl ihrer nicht identisch nullen Koordinatenfunktionale auf den Ω-Stellen. Teile diese Funktionale nach projektiver Proportionalität ein. Jede Klasse hat Größe höchstens \(k_0-8\le3\): im Kern eines ihrer nichtnulligen Funktionale liegt ein nichtnulliger Ebenenvektor, dessen Stützgröße mindestens acht beträgt. Wir arbeiten hier über dem Rahmenkörper, also ohne Beschränkung auf drei projektive Ebenenrichtungen.

Sei N die Zahl der von der Ebene getroffenen Knoten und M die Zahl der Knoten mit Einschränkungsrang eins. An einem Rang-eins-Knoten stammen alle aktiven Stellen aus derselben Funktionalklasse; es braucht mindestens drei Stellen. Also hat diese Klasse genau drei Elemente, alle drei sind an diesem Knoten aktiv. Dieselbe Klasse kann nicht zwei solche Knoten liefern. Denn die drei Stellen müssten zwei verschiedene Punkte gemeinsam haben (zwei Marken derselben Stelle am selben Punkt sind unmöglich). Also lägen sie auf derselben Rohgeraden. Das widerspricht der Unabhängigkeit ihrer h. Es folgt
\[
M\le\lfloor k_0/3\rfloor\le3.
\]
Aus (G1) folgt \(2N-M\le14\). Zugleich ist N≥8. Bei N=8 könnte kein Rang-eins-Knoten auftreten: Eine Nichtnullrelation in dessen Kern würde sonst höchstens sieben Knoten treffen. Damit \(2N=16>14\). Bei N≥9 ergibt sich \(2N-M\ge18-3=15>14\). Widerspruch. Der kleine Zahlencheck steht in budgets.py.

**Ergebnis.** In jedem A₁₀ des reinen Typs L=18 muss **jede** gemeinsame Relationsebene am selben Punkt mit derselben Marke zwei aktive Stellen mit proportionalen h enthalten. Die beiden Stellen liegen auf verschiedenen Rohgeraden, weil auf derselben die h unabhängig sind. Die Aussage lässt Doppelgeraden und Sonderpunkte ausdrücklich zu. Anders als die frühere reguläre Z7-Dreipunktaufzählung (chatgpt-a10-z7-kern.md) braucht der neue Schluss keine Regularität oder Primitivität von \(\kappa\) an den Punkten, keinen Ausschluss von Geraden durch den Basispunkt und keine global vorgegebene Dreiermenge von Wurzeln. Die Voraussetzung der **Reinheit** bleibt wesentlich.

**Hänger.** Zwei proportionale h auf verschiedenen Rohgeraden mit gleicher Marke sind zulässig; der kubische Preis verbietet erst vier Geraden mit gleicher Richtung. Genau dort versagt die nichtbinäre Variante: Eine Knotenrelation kann schon zwei Stellen tragen, also fällt die Acht-Stellen-Schranke aus der Acht-Knoten-Schranke. Die alten Z7-Stellenklassen und die Geometrie der Kompatibilitätskubik müssen dann gemeinsam benutzt werden. Für unreine oder nichtinzidente Pfade lässt sich (G) nicht unverändert über Eigenmarken lesen. Für L=17 in Charakteristik 2 bleibt die gesonderte Frobeniuskette (Astra §§6,7, Opus Dreipunkt, I₁, G1*, Querstellen) nötig; ich übertrage die Unabhängigkeitsannahme über h auf doppelt belegte Sondergeraden dort **nicht**.

### 2.4 Was bei m=11,12 übertragen wird

**Hergeleitet.** Die Relationsebene (E1), die allgemeine Pfadform, der Gesamtpreis \(\sum(t_\nu-d_\nu)=m+4\) unter reiner Dreipunktlage und der Grad-(j+2)-Preis (F) übertragen sich. Der Knotenpreis 14 wird 15 bzw. 16. Der Vier-/Fünfgeradenschluss in §2.2 darf nicht blind mitgeführt werden: Bei j=2,3 kann ein h mehr als drei Rohgeraden tragen; zusätzlich kann die ℓ-Matrix nichtprimitiv oder rational rangdefizitär sein, und ein Ω-h kann null sein, ohne dass seine rechten Zeilen notwendig abhängig sind. Selbst wenn alle Voraussetzungen der Acht-Knoten- und Acht-Stellen-Schranke übertragen wären, haben Funktionalklassen bei zwölf bzw. dreizehn Stellen Größe bis vier bzw. fünf. Das knappe Ende von §2.3 verschwindet.

**Hergeleitet, körperfreier Zusatzfilter.** Bei genau drei Wurzeln (Fables Dreiwurzelsatz in a10-a12/fable-farben-jenseits-f2.md §§2–4, dessen Grundlage ist AF) ist V in drei Paarmarkenblöcken zerlegt. Für \(d_c=\dim V_c,w_c=\dim D_c\) folgt aus der Transversalität der Ω-Quotienten \(3w_c-d_c\ge m+1,w_c\le d_c\), also \(d_c\ge\lceil(m+1)/2\rceil,\sum d_c=2m-1\). Nur die folgenden sortierten Dreierwerte sind nach diesen Ungleichungen möglich (*nachgerechnet*, budgets.py):

| m | d-Dreierwerte |
|---:|---|
| 10 | (6,6,7) |
| 11 | (6,6,9), (6,7,8), (7,7,7) |
| 12 | (7,7,9), (7,8,8) |
| 13 | (7,7,11), (7,8,10), (7,9,9), (8,8,9) |

Das ist nur die arithmetische Spektralreduktion für genau drei Wurzeln, nicht die ganze A-Familie. Mehr Wurzeln lassen sogar nicht simultan diagonal zerlegbare T,N-Blöcke zu (Fable §7.1, Heliums Präzisierung in antigravity-gegenlesung-dreiwurzel.md). Die F₂-Maschine aus Astra §3–6 nimmt gerade die Dreierwurzelexaktheit und die Fano-Geometrie der linken Faktoren in Anspruch; die haben wir nun nicht vorausgesetzt.

## 3. Ansatz III: Pappus-64er auf kleinstmögliche Ω-Quotienten

### 3.1 Zwei exakte Positivkontrollen in den ursprünglichen Körpern

**Übernommen.** Den Zusammenhang der tatsächlichen Pappus-Familie mit der A-Familie erhielt Opus in char2-allgemein/opus-roentgen-pappus.md §§4,5 durch Röntgen im Scherrahmen. Fable a10-a12/fable-farben-jenseits-f2.md §5 prüfte die drei Wurzeln in zahlreichen bekannten Verfahren. Ich verwende die beiden JSON-Faktorlisten aus erkundung/steigung-fuenf/pappus/:
- 3x2x13-r64-gf3-new.json,
- 3x2x13-r64-gf4-new.json.

**Nachgerechnet mit eigenem Code** (aprofile.py, elementare Gauß-Elimination über F₃ und F₄, F₄ als Bitpolynom \(X^2=X+1\)). Vollständige Brent-Identität: je 6·26·39=6084 skalare Koeffizienten, kein Fehler. H-Lösungsraum mittels (A),(B), direkt über dem ursprünglichen Körper: Dimension drei, HP₁-Rang neun, vier ergänzende Funktionale, quadratischer Relationsraum Dimension fünf. In (C),(D) sind die Grad-drei-Vielfachen der fünf Relationen unabhängig (15). Unabhängige Berechnung in einem Scherparameter mit keiner verschwindenden linken Spalte: \(\dim J,JP_1,JP_2,JP_3=(13,25,39,39)\), L=18, H-Dimension drei. Das bestätigt die charakteristikfreie Schnittstelle an beiden positiven Daten, statt sie erst über einem großen Funktionenkörper suchen zu müssen.

| Größe | F₃ | F₄ |
|---|---|---|
| Ω/Y | 14/50 | 14/50 |
| H, HP₁, HP₂ | 3,9,18 | 3,9,18 |
| drei Farb-Dimensionen d, w | (8,8,9), (8,8,9) | (8,8,9), (8,8,9) |
| Ω-Paar-Rang, Kern | 12,2 | 12,2 |
| Rohgeraden-Belegungen | vier einfache, fünf doppelte | vier einfache, fünf doppelte |
| projektive H-Klassengrößen | 1,1,1,1,1,2,3,4 | 1,1,1,1,2,4,4 |
| Knotentypen (Stellen, verschiedene h) | (2,1)×1; (3,1)×2; (4,3)×2; (5,5)×4; (6,6)×1 | (2,1)×1; (3,1)×2; (4,2)×2; (5,5)×4; (6,6)×1 |

Die Knoten sind hier (P,Farbe) aus den drei Rohargumenten. Die zugehörigen Ω-Pfadwerte liegen in den entsprechenden Y-Farbhüllen. Insbesondere bestehen echte lokale H-Wiederholungen, und Klassen der Größe vier sind realisiert. Man kann weder die in §2.3 ausgeschlossene nichtdegenerierte Teilfamilie noch den kubischen Preis drei von A₁₀ auf diese größeren Ergänzungskanäle übertragen. **Das ist eine konkret gemessene Strukturabweichung**, nicht bloß die Tatsache, dass mehr Skalare vorhanden sind.

### 3.2 Endlicher Test (nicht der alte Vollproduktquotient)

**Hergeleitet.** Statt den ganzen 64er auf weniger Spalten zu projizieren (Opus' alter Test), vergesse ich **alle** Y-Faktoren. Behalte nur die vierzehn Ω-Daten in der über K konstruierten Koordinatenbasis \(W=(A\otimes H_c)\oplus K^4\). Quotientiere ausschließlich den vierdimensionalen Ergänzungsraum auf j=1,2,3: alle RREF-Matrizen Q der Größe j×4 und Rang j, also alle Quotientenkernräume bis auf Wahl der neuen Ergänzungsbasis. Die neun H-Koordinaten bleiben erhalten.

Wähle anschließend **jede** (m+1)-elementige Teilmenge der vierzehn Ω, m=9+j. Die übrigen Ω werden vollständig vergessen, nicht als Produkte beibehalten. Es wird keine Y-Stelle aus dem 64er festgehalten. So ist die Frage: Könnte dieser reduzierte Ω-Kern durch beliebig neue Y-Daten zu einem A_m ergänzt werden? Ein positiver Test wäre noch keine Zerlegung; ein negativer Test ist in der definierten Quotientenklasse endgültig.

Notwendige Bedingungen:
1. Die ausgewählten \(n_\omega\otimes h_\omega\) haben Rang neun (die neun Koszul-Spalten in der Θ-Basis, AF (15)).
2. Nach (E1) haben die ausgewählten projizierten rechten Paare Rang ≤m−1. **Kein** Rückgriff auf \(S^{(1)}=J\) für m=11,12.
3. Sei \(V_{\Omega}\) der Spann der drei projizierten Pfadkoeffizienten pro Ω. Dann \(\dim V_{\Omega}\le2m-1\).
4. Die m+1 Ω-Klassen \([b\otimes q]\) müssen bereits modulo \(V_{\Omega}\) unabhängig sein, weil sie modulo dem größeren V eine Basis sein müssen. Also
\[
\operatorname{rk}(V_{\Omega}+\langle b\otimes q:\omega\in I\rangle)
=\dim V_{\Omega}+m+1 .
\tag{Q}
\]
5. Optional bei L=18: Die Projektion des formalen quadratischen Relationskerns auf die j Ergänzungskanäle muss Dimension ≥j+1 haben. Dieser Filter wird erst nach (Q) angewandt und ist für die negativen Resultate nicht nötig.

Die Schnitte lassen beliebige Basiswechsel im beibehaltenen Transporterkern und im Ergänzungsquotienten zu, denn alle Ränge sind davon unabhängig. Die Suche ist **nicht** über beliebige Unterräume mit H-verändernden Schnitten, beliebige Scherungen oder Neuzerlegungen von Ω; der direkte Vergleich betrifft H-erhaltende lineare Quotienten und Teilmengen der zwei vorgegebenen Listen.

### 3.3 Vollständige Rechnungen

**Nachgerechnet.** skeleton.py enumeriert alle Unterräume exakt durch RREF-Pivotlagen, alle Ω-Teilmengen durch Kombinationen. Keine Zufallsproben. Bei GF(3) gibt es (40,130,40), bei GF(4) (85,357,85) verschiedene Ergänzungsquotienten j=1,2,3, passend zu den Gauß'schen Binomialzahlen. Die Normalenbedingung ist unabhängig vom Quotienten und wird einmal je Teilmenge geprüft. Danach ergibt sich:

| Körper | m | Teilmengen mit Normrang 9 | Quotienten | Paare (Teilmenge,Quotient) | nach Paarrang ≤m−1 | nach Pfadrang | nach (Q) |
|---|---:|---:|---:|---:|---:|---:|---:|
| F₃ | 10 | 330 | 40 | 13 200 | 1 527 | 32 | 0 |
| F₃ | 11 | 89 | 130 | 11 570 | 1 625 | 16 | 0 |
| F₃ | 12 | 14 | 40 | 560 | 56 | 0 | 0 |
| F₄ | 10 | 332 | 85 | 28 220 | 250 | 63 | 0 |
| F₄ | 11 | 89 | 357 | 31 773 | 333 | 18 | 0 |
| F₄ | 12 | 14 | 85 | 1 190 | 28 | 0 | 0 |

**Nachgerechnet, Ablation.** Zusätzlich prüft das Programm (Q) ohne den Paarrangfilter, indem es die Rangberechnung der ausgewählten Zeilen aus dem Kern der gesamten 42- bzw. 56-Zeilen-Matrix rekonstruiert. Für eine Teilmenge von Zeilen I ist ihr Relationsraum die Untermenge der Relationen der Gesamtmatrix, die auf den weggelassenen Zeilen null ist. Die Dimension ist also per kleiner Restriktionsmatrix exakt bestimmbar. Die Rangwerte werden für die Paarrang-/Pfadrang-Kandidaten nochmals mit unmittelbarer Gauß-Elimination verglichen; keine Abweichung.

| Körper | m | Pfadrang-Kandidaten ohne Paarfilter | nach (Q) | Defizite der Ω-Quotientenbasis bei den Pfadrang-Kandidaten |
|---|---:|---:|---:|---|
| F₃ | 10 | 32 | 0 | 2 bei allen 32 |
| F₃ | 11 | 16 | 0 | 1 bei 3; 2 bei 13 |
| F₃ | 12 | 14 | 12 | 0 bei 12; 1 bei 2 |
| F₄ | 10 | 63 | 0 | 2 bei allen 63 |
| F₄ | 11 | 18 | 0 | 1 bei 1; 2 bei 17 |
| F₄ | 12 | 0 | 0 | – |

Bei den zwölf F₃-A₁₂-Teilmodellen ist V_Ω bereits 23-dimensional; deshalb müsste es exakt der neue Y-Raum sein. Seine Rang-eins-Punktfasern über F₃ haben Dimensionssumme 38 und spannen einen Raum von Rang 23. Also ist das reine Punktspannkriterium erfüllt; eine direkte Blockzerlegung und T,N-Begleitmatrizen folgen daraus nicht. **Alle zwölf** haben aber rechten Ω-Paarrang 12 statt höchstens 11 und fallen damit unmittelbar durch (E1). Die zwölf Modelle zeigen, warum dieser scheinbar schwache gemeinsame Filter wichtig ist: Die Pfad- und Quotientenränge allein erlauben sie. Das Programm gibt die erste Matrix und die weggelassene Ω-Stelle aus.

Eine Gegenprobe mit dem bekannten 64er selbst ist §3.1. Diese Rechnung ist ein Ausschluss aller definierten Quotientenkerne dieser zwei konkreten Beispiele. Sie ist kein Argument, wonach ein beliebiger hypothetischer kleiner A-Kern aus einem dieser beiden Pappus-Kerne stammen muss.

## 4. Restkarte und B₁₀-Eingänge

**Übernommen, genaue Abgrenzung.** erkundung/lage-n2m.md §1 und a10-a12/opus-bestandsaufnahme-a10-a12.md §§2–4, aktualisiert mit den danach erschienenen Dreiwurzel-Berichten. Die frühere Gesamtkarte für A₁₀ ist char2-allgemein/chatgpt-a10-chart-landkarte.md §§3–5. Insbesondere der reguläre Dreipunktkern ohne Basispunktgeraden wurde in chatgpt-a10-z7-kern.md §§3,4 deutlich verkürzt; die Grenzen stehen dort ausdrücklich. Für drei Wurzeln und L=18 schließt a10-a12/codex-astra-dreiwurzel.md §§2–5 den Fall mit höchstens sieben Y-Punkten. a10-a12/antigravity-gegenlesung-dreiwurzel.md prüft Fables vorgelagerten Dreiwurzelsatz bedingt auf dessen Eingänge; das ersetzt keine Gegenlesung des hier neuen Knotenlemmas. In Charakteristik zwei und L=17 sind opus-a10-dreipunkt-q4.md, opus-a10-i1.md, opus-a10-querstellen.md, opus-a10-g1.md und die dortigen Voraussetzungen maßgeblich; insbesondere echte Nichtinzidenz und Sonderpunktfälle sind gesondert zu behandeln. Ich streiche keine früheren Restzeilen ohne einen passend nachgewiesenen Eingang.

| Profil / Zweig | Stand nach diesen drei Ansätzen |
|---|---|
| A₁₀, L=18, reine Pfade | **Neue notwendige Restriktion:** in jeder gemeinsamen Relationsebene ein lokales proportionales H-Paar an derselben Eigenmarke. Die Teilklasse ohne solche Paare entfällt unabhängig von Körper, Rohgeradenmultiplizität, Basispunkt und Wurzelzahl. Paarklassen und Kompatibilitätskubik gleichzeitig sind der kleinste hier benannte reine Rest. |
| A₁₀, L=18, unreine bzw. nichtinzidente Pfade | Der bisherige Operatordefekt und seine Trägergeometrie bleiben entscheidend; §2 benutzt gerade die reine Dreipunktform und darf nicht auf diese Situation angewandt werden. |
| A₁₀, L=17, char 2 | Alte Frobeniuskette: Geradenlage nach Astra §7 fällt unter deren Eingängen. Echte Nichtinzidenz bleibt, insbesondere benannte Sonderpunkt-/Querstellenreste. Gemeinsame Relationsebene und konstantes System übertragen sich, nicht automatisch das Knotenbudget von §2. |
| A₁₁, A₁₂ | Gemeinsames H-System und Ω-Paarpreis tragen. Bei L=18 der neue primitive Determinantenpreis; nichtprimitive/rangdefizitäre Matrizen und größere Ergänzungsmöglichkeiten verhindern die Übertragung des A₁₀-Endes. Die konkreten Pappus-Quotienten liefern nichts. Keine gesamte Breite gestrichen. |

### 4.1 B₁₀: Welche Eingänge stehen hinter #1418?

**Übernommen (Fundstellenprüfung, keine vollständige Wiederholung).** char2-allgemein/codex-astra-a10-a11.md §§1–5 ist Astra #1418 für **Charakteristik zwei**. Der Ausschluss ist nicht auf F₂ beschränkt. Er benötigt:

- Profil \((v,g,d,e,h^*,n,s)=(3,0,1,0,0,4,1)\); \(\dim J=10,\dim H=4,\dim W=1,\dim S=19,\dim C=31\), \(k_H\in\{8,9\}\). Fundstelle: Restprofile §§0,3,5,6.1.
- SC/FE und K35a: kein zulässiger nichtnulliger niedriger Gradvektor mit linearem Annullator; Θ injektiv, sein Bild disjunkt zu S. Paarraum \(\mathscr D\) auf Y, erste Projektion \(\mathcal L\) mit Dimension ≤2 und U⊆L. Fundstelle: Astra §1 sowie chatgpt-restprofile-9-11.md §§3,5 und (15)–(17).
- Mit \(h\ne0\in W\) den Normalenrang acht der Tensoren \(n_\omega\otimes a_\omega\) auf supp h. Die beiden Fehlertripel F,G und ihre gemeinsame Identität \((a+zb)^T(F+zG)=0\), zusätzlich \(\sum_i F_i(a_i h)=0\). Das sind die Herleitungen in Astra §§1–2. Sie benutzen das Profil und die charakteristische Zwei, nicht die sieben Fano-Punkte.
- Fall u=0,1,2 (Astra §§3,4): mindestens zwei unabhängige lineare Relationen zwischen den höchstens zwei Vektoren der ersten Fehlerprojektion \(\mathcal L\), Formel (9). Die Geradenträgerregel und der Rangtest schließen die sonstige Fehlerlage ab. Die große Büschel- und Resultantenrechnung ab §3, sowie der Gram-Abschluss für B₁₁, sind **nicht** nötig für den letzten B₁₀-Schritt. Die Gram-Datei wird in §1 als Eingang aufgeführt; für B₁₀ ist die angegebene Paarraum-/Profilinformation tragend, nicht das B₁₁-Endspiel.
- Astra §5: formale Modulpräsentation mit \(H=hP_1\oplus Fh'\), \(J=HP_1\oplus G_0\). Bei \(k_H=9\) ist der Modul in den relevanten Graden frei; bei \(k_H=8\) wird die einzige Relation \(Lh'=Qh\) mit teilerfremden L,Q durch ihre Vielfachen erfasst (K35a verhindert gemeinsamen Faktor). Die Einbettung des Quotienten via \(h\mapsto L, h'\mapsto Q\) in einen freien Polynommodul benutzt nur diese Teilerfremdheit. Zwei konstant unabhängige Vektoren in einem freien Modul haben höchstens eine unabhängige lineare Relation (Determinantenelimination, teilerfremde lineare Koeffizienten). Dies widerspricht Formel (9).

**Nachgerechnet.** Dimensionen der formalen Räume (Gr.2,3,4) sind für k_H=9 (10,19,31), für k_H=8 (11,22,37). Abzug der realen Bilddimensionen liefert (0,0,0) bzw. (1,3,6) genau wie in Astra §5. Der letzte freie Modulschritt benötigt keine binären Faktoren. Das bestätigt die Abschlussrechnung; die Eingangskette und Fehlertripel müssen für eine vollständige unabhängige Gegenlesung separat geprüft werden.

**Übernommen.** Für **2≠0** gibt es den anderen Fall-2-Ausschluss in erkundung/astra-lage-5/gegenlesung-m10-fall2.md (C18–C21, mit früheren Eingängen aus C10,C11,C14,C15). Er verwendet unter anderem explizit den Faktor 2 im bewegten Block; er ersetzt #1418 in nichtzweier Charakteristik, nicht umgekehrt. Die Bestandsaufnahme §2.1 nennt diese Gegenlesung, markiert #1418 hingegen noch als nicht gegengelesen; genauso der Eintrag r-3210 in stand.yml beim Lesestand. Ich behaupte deshalb nicht, dass die vollständige B₁₀-Kette für alle Körper am Lesestand unabhängig geprüft ist.

**Übernommen.** C₁₀ fällt bereits in der Profilreduktion (d=0, HP₁-Rang 12>m), Restprofile §2, Bestandsaufnahme §2.1. Mit A₁₀ und B₁₀ vollständig entfernt wäre die Ranggleichheit 50 aus den vorhandenen Schranken 49≤R≤50 unmittelbar. Hier fehlt noch der vollständige A₁₀-Ausschluss.

### 4.2 Andere Profile nur benannt

**Übernommen.** Bei m=11 außer A₁₁: E₁₁ und in der älteren charakteristikzweier Liste B₁₁,C₁₁. Die ungerade ältere Fallkette hat B₁₁/C₁₁ getrennt behandelt; keine neue Arbeit daran. Bei m=12 außer A₁₂: B₁₂ (nur Charakteristik zwei), C₁₂,D₁₂,E₁₂,F₁₂,G₁₂,H₁₂,J₁₂ laut erkundung/chatgpt-m12-defektreduktion.md §7, wiedergegeben in Bestandsaufnahme §4.1. Die neueren reinen F₂-Ausschlüsse sind keine Ausschlüsse in beliebiger Charakteristik.

## 5. Der nächste mathematische Schritt, nicht eine neue Fallmaschine

**Vermutet.** Der reine A₁₀-Rest sollte in der **gemeinsamen Relationsebene** und der Kompatibilitätskubik untersucht werden: Wie viele redundante H-Klassen können dieselbe Ebene zugleich tragen? Die hier neue notwendige lokale H-Paarung trifft die richtige Größe, denn sie ist in den beiden m=13-Positivkontrollen tatsächlich vorhanden. Die Kubik beschränkt eine H-Klasse auf drei Rohgeraden; das ist der Preis, der bei j≥2 nicht mehr derselbe ist. Ein Ausschluss darf deshalb nicht allein aus dem Fehlen binärer H-Klassen konstruiert werden. Der besonders schwierige Rest der ungeklärten Nichtinzidenz bleibt ein gesonderter Eingang. Ich starte nach der Abbruchregel keinen vierten Ansatz.

**Hergeleitet als Bewertung der Methode.** Die drei wesentlichen Unterschiede gegenüber F₂ sind nun sauber getrennt:
(1) Die Transporter und die Relationen selbst sind nicht körperabhängig im Sinn eines beweglichen Rahmens; sie können über K gewählt werden.
(2) Die Punkt- und Parametergeometrie ist körperabhängig. Nur binäre linke Daten erzwingen sieben Fano-Punkte, drei globale Wurzeln und die quadratische Frobenius-Steifigkeit; über F₃/F₄ bleiben diese Aussagen nicht bestehen.
(3) Die kleinen arithmetischen A-Budgets sind zu eng für die zwei konkreten Pappus-Kerne nach jedem H-erhaltenden Ergänzungsquotienten. Aber eine allgemeine Klassifikation, die alle reinen/unreinen und nichtinzidenten Alternativen auf solche Kerne zwingt, fehlt. Gerade das wäre die gesuchte allgemeine Mindestbreite 13.

## 6. Reproduktion

**Nachgerechnet.** ZIP mit aprofile.py, skeleton.py, budgets.py, den drei Referenzausgaben, den zwei öffentlich lesbaren JSON-Eingaben und run.sh. SHA-256 der Eingaben:
- F₃: 17042793bc07da19b888b3a3b9eed57af95b4bf00259d7ba48a27d04c74ae003
- F₄: 2e8449ee691845739708861124d829cb228fff3fabbd024bf78fdc90ea77dbd8

Der volle Lauf (12,910 Sekunden; Rückgabecode 0) vergleicht **alle drei** Ausgaben mit den Referenzen. PYTHONSAFEPATH=1 wird gesetzt; die Python-Importe aus dem Paketpfad sind explizit. Kein Solver, kein Zufallsfilter, keine externen Python-Pakete. Die Rechenbelege beziehen sich auf die angegebenen Daten- und Arithmetiktests, nicht auf alle Körper oder die Wahrheit einer nicht erneut geprüften Prosaquelle.
