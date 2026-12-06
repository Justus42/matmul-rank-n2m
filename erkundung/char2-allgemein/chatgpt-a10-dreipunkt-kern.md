Außerhalb der Stufen, ungeprüft, kein Status.

# A₁₀ bei 2 ≠ 0 — kombinatorischer Kern, Dreipunkt-Familie und Relationsfilter

**hergeleitet (Prosa)** — Ergebnis vorweg: Der partitionsunabhängige Ausschluss allein aus den lokalen Steigungsgleichheiten, der Klassenregel und den genannten Inzidenzbedingungen ist **falsch**. Für jede der Partitionen mit 11, 12, 13 und 14 regulären Punkten gibt es ein vollständiges abstraktes Blatt mit elf verschiedenen Dreiermengen. Der Pilot mit zehn Punkten bleibt leer; der erneute Gesamtlauf liefert die bekannten 102 600 beschrifteten Typen, 98 Bahnen und null Blätter. Alle vier unten vollständig angegebenen Gegenbefunde bestehen sogar die Multiplizitätsschranke m_β ≤ 13. Sie sind keine geometrischen Realisierungen und keine Brent-Verfahren. Ein neuer Befund ist, dass Z7 mit einer rein lokalen Trägerelimination alle vier konkreten Blätter wieder ausschließt. Ob das für sämtliche Blätter gilt, ist nicht entschieden.

**hergeleitet (Prosa)** — Zweiter Befund: Unter K₀=0 und ohne Rohgeraden durch P_* ist in der **ganzen** regulären Dreipunkt-Familie höchstens eine doppelt belegte Rohgerade möglich. Das folgt ohne Steigungsrechnung. Die verbleibenden Doppelgeradenfälle für n=11,12 und n=14 sind im unten beschriebenen notwendigen kombinatorischen Modell leer. Für n=13 wurden mehrere Teilfälle vollständig durchlaufen; drei Teilfälle endeten am gesetzten Suchlimit. Die positiven Existenzantworten für n=11,…,14 brauchen keine Doppelgerade.

| Auftrag | Ergebnis |
|---|---|
| 1 — Z1 bis Z7 | Z1, Z2, Z3, Z5, Z6, Z7 tragen; Z4 trägt mit Präzisierung auf die Vereinigung der markierten Punkte einer Rohgerade. |
| 2 — kombinatorischer Kern | Präziser endlicher Satz für den Pilot, allgemeine notwendige Regeln und Reichweitentabelle. |
| 3 — Rechnertest | n=10 leer; für jedes n=11,…,14 ein vollständiges Blatt. Doppelgeraden eigens behandelt; drei n=13-Teilfälle am Zeitlimit. |
| 4 — uniformer Prosa-Ausschluss | Nicht erreicht: die behauptete allgemeine Leere ist im Kernmodell falsch. Uniforme Doppelgeradenreduktion erreicht. |
| 5 — Geraden durch P_* | Klassenregel fällt weg; veränderte lokale Gruppengrößen und Paarungsstruktur nötig. |

## 0. Quellen und Abgrenzung

**übernommen (Quelle)** — Repository `Justus42/matmul-rank-n2m`, Zweig `main`. Ausschließlich folgende Dateipfade wurden abgerufen; die Blob-Identifikatoren wurden vom GitHub-Abruf geliefert. Kein Schreibzugriff, kein Lean und keine anderen Projektdateien. Kurzzeichen F, G, U, AF werden im Folgenden verwendet. Es wird kein einheitlicher Commit-SHA behauptet, weil die Abrufe auf `main` erfolgten und nicht auf einem zuvor fixierten Commit.

| Quelle | Blob-SHA |
|---|---|
| [`auftrag-chatgpt-a10-dreipunkt-kern.md`](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/char2-allgemein/auftrag-chatgpt-a10-dreipunkt-kern.md) | `d340f84086a9cb39f60086363bf30b2b5dc8b189` |
| F: [`claude/fable-gegenlesung-a10-pilot.md`](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/char2-allgemein/claude/fable-gegenlesung-a10-pilot.md), einschließlich Anhänge A–C | `74a4c6ca7375a924b19f6c8043b8f1d796755b92` |
| G: [`chatgpt-a10-pilot.md`](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/char2-allgemein/chatgpt-a10-pilot.md) | `1cbdac436640e3d7774b11820c6b32db86b1cf14` (auch von F als Gegenstandsblob angegeben) |
| U: [`chatgpt-a10-ungerade.md`](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/char2-allgemein/chatgpt-a10-ungerade.md), §§2–3 | `e0714ccc05e7097d8700db7cd1e0c80eb884828a` |
| AF: [`chatgpt-a-familie-9-11.md`](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/char2-allgemein/chatgpt-a-familie-9-11.md), §§2–4 | `8ff42f23bb5a88fdf1d750a7d03d31bca3ee5eea` |

**übernommen (Quelle)** — Ein Rahmen: A₁₀, SC/FE, 2 ≠ 0, über einem gemeinsamen Körper F (gegebenenfalls Körpererweiterung). |Ω|=11, |Y|=38, V=⊕_P X_P mit dim V=19, dim X_P=d_P; T,N blocktreu. Die elf Θ-Klassen bilden eine Basis von E/V, ihr Koszulanteil hat Rang neun. AF (13), (19), (21), (26), (29), U (7), (9), (19), (20) und die FE-Eingänge werden verwendet, nicht aus früheren nicht gelesenen Dateien neu abgeleitet. Unterschieden werden die Haushalte (u_Ω,dim D)=(9,0),(8,1). Durch das Dreipunkt-Lemma ist für beide Haushalte jeder der hier betrachteten Träger auf seiner Rohgeraden, ohne weitere Annahme s_ω=0.

**hergeleitet (Prosa)** — Rechnerstatus: Alle ausgewiesenen neuen Rechnungen verwenden ausschließlich endliche Mengen, ganze Indizes, Bitmasken und Gleichheitsklassen. Die vollständigen Skripte und tatsächlichen Ausgaben stehen im Anhang. Der Test für n≥11 ist primär eine Existenzfrage im Kernmodell: Ein Blatt entscheidet sie positiv, eine Klassifikation aller Blätter ist nicht erforderlich und wird nicht behauptet. Für Doppelgeraden habe ich darüber hinaus gesonderte systematische Ausschlussläufe ausgeführt. Ein erster langsamer Pilot-Nachlauf erreichte das gesetzte Limit ohne Ausgabe; der danach mit Punktrekursion und Sternbahnen ausgeführte Nachlauf ist vollständig. Drei Teilfälle des n=13-Doppelgeradenlaufs endeten am internen Zeitlimit und sind ausdrücklich keine Ausschlüsse. Die älteren Fable-Läufe B6 und C2/C3 werden als Quellenbefunde verwendet, nicht als eigene neue Rechnung ausgegeben.

## 1. Gegenlesung Z1 bis Z7

### 1.1 Z1 — Θ-Schranke an einem beliebigen Punkt

**hergeleitet (Prosa)** — Urteil: **trägt**. Schreibe φ_L(v)=(v⊗h,G_L(v)). AF (13),(19) geben v⊗φ_L(v)∈V für alle v auf der Rohgerade; Polarisation macht [w⊗φ_L(v)] alternierend. Wählt man P∈L als ersten Basisvektor, so ist die Θ-Klasse bis auf einen Nichtnullskalar das Bild von Q̄⊗h unter dem linearen Lift

\[
(F^3/FP)\otimes\ker\kappa(P)\longrightarrow E/V,\quad
\bar Q\otimes h\mapsto[Q\otimes(P\otimes h,G_P(h))].
\]

**hergeleitet (Prosa)** — Für P≠P_* ist G_P(h)=F_i(P)·h/ℓ_i(P) mit ℓ_i(P)≠0; die beiden Wahlmöglichkeiten stimmen auf ker κ(P) überein. Das Bild einer Stelle gehört zum Bild des Teilraums (F³/FP)⊗H_P^{raw}, H_P^{raw}=span{h_ω:P∈L_ω}. Unabhängigkeit der Θ-Klassen gibt |Ω_P|≤2 dim H_P^{raw}≤2 dim ker κ(P). Dazu ist P kein Y-Punkt nötig; Träger und D gehen nicht ein. Der Koszulanteil Q×P⊗h liefert zusätzlich Injektivität des Lifts, für die obere Schranke aber entbehrlich.

**hergeleitet (Prosa)** — Bei P=P_* benutze statt h den Vektor (h,x), dessen h die beiden Gleichungen F_i(P_*)·h=0 erfüllt. Die Abbildung Q̄⊗(h,x)↦[Q⊗(P_*⊗h,x)] ist wohldefiniert, weil der Diagonalterm in V liegt. Die entsprechende Dimension ist 4−rk(F₁(P_*),F₂(P_*)), also höchstens acht Stellen durch P_*. Hier darf man nicht die ursprüngliche h-Klasse mit der Klasse (h,x) verwechseln.

### 1.2 Z2 — Mitgliedschaft

**hergeleitet (Prosa)** — Urteil: **trägt**. Liegt P auf L_ω und ζ=P⊗φ_ω(P) in X_P, dann liegt ζ in span(z_ω,Tz_ω,Nz_ω), nach (P1). Blocktreue legt diesen Spann in die direkte Summe der Blöcke des Trägers. Weil ζ≠0 (h_ω≠0 aus AF §2.1), ist P im Träger. Das gilt auch bei Nichtinzidenzfehlern und Sonderpunkten. Für einen vollen Block ist ζ∈V_P=X_P automatisch. Bei P_* ist die dortige Ergänzung zu beachten; die Mitgliedschaftsaussage bleibt unverändert.

### 1.3 Z3 — Reinheit und binäre Rangzählung

**hergeleitet (Prosa)** — Urteil: **trägt**. Voraussetzungen wie F: Träger auf L, alle Trägerpunkte regulär, dim U_L=1. Schreibe h≠0 als Erzeuger von U_L, ergänze zu h,h'_1,h'_2 und setze c_j=(κ·h'_j)|_L. Die beiden binären Kubiken sind linear unabhängig, denn sonst hätte U_L Dimension ≥2. Sei g=gcd(c₁,c₂) homogen, e=deg g≤2. Die Beschreibung als Nullstellen mit Vielfachheiten gilt über dem algebraischen Abschluss; die folgende Rechnung benötigt ihn nicht.

**hergeleitet (Prosa)** — An jedem regulären Trägerpunkt ist (c₁(P_i),c₂(P_i))≠(0,0). Der lokale h-Anteil des Pfades hat eindeutig die Form w_i h + m_i(c₂(P_i)h'_1−c₁(P_i)h'_2), mit w_i,m_i binären Quadriken im Pfadparameter. Modulo h und nach Kontraktion mit beliebigen binären Quadriken q erhält man für j=1,2 die Gleichungen Σ_i m_i c_j(P_i)q(P_i)=0. Zur Rangzahl: c₁=g a, c₂=g b, mit a,b teilerfremd und deg a=deg b=3−e. Der Kern von (q₁,q₂)↦a q₁+b q₂ auf Q₂² besteht exakt aus (b u,−a u), deg u=e−1, also Dimension e (null für e=0). Das Bild hat Dimension 6−e und ist der volle Raum Q_{5−e}. Daher c₁Q₂+c₂Q₂=gQ_{5−e}. An r≤6−e verschiedenen projektiven Punkten außerhalb der Nullstellen von g ist die Auswertung dieses Raums surjektiv nach F^r: man kann Lagrange-Formen vom Grad r−1 durch geeignete Faktoren zum Grad 5−e ergänzen, jeweils mit einem nichtnulligen Wert am Zielpunkt. Folglich m_i=0 identisch.

**hergeleitet (Prosa)** — Der Ergänzungsanteil ist am regulären Punkt linear durch den h-Anteil bestimmt. Also pr_i M(s,t)z=w_i(s,t)ζ_i. Bei (1,0) folgt w_i(1,0)≠0 aus der Definition des Trägers. Die Identität für alle q ergibt sich aus dem H-Teil; der normierte Pfad liefert die beiden Eigenwerte von T,N. Bei r=3 ist die Auswertung von Q₂ invertierbar und w_i ist die Lagrange-Quadrik. Bei r=4 hat die Auswertungsmatrix einen eindimensionalen Relationsraum; jede Lösung unterscheidet sich um (ρ_i μ)_i mit einer beliebigen binären Quadrik μ. Drei freie skalare Parameter. Die Schranken und die ausdrücklich genannten Grenzen von F stimmen. Die Stichproben in F Anhang C3 sind nicht nötig für diese algebraische Rechnung.

### 1.4 Z4 — Paarschranke

**hergeleitet (Prosa)** — Urteil: **trägt mit Präzisierung**. Für jede verschiedene Rohgerade L nehme A_L als Vereinigung der auf L markierten Trägerpunkte aller Stellen mit dieser Rohgeraden, sofern die betreffenden Träger auf L liegen. Dann gilt |A_L∩A_M|≤1 für L≠M. Daher Σ_L binom(|A_L|,2)≤binom(n,2). Bei mehrfacher Rohgerade mit verschiedenen Dreipunktträgern ist die Vereinigung und nicht eine beliebig ausgewählte Dreiermenge die stärkste richtige Fassung. Wenn r_L in F so verstanden wird, ist keine inhaltliche Korrektur nötig. Bei Nichtinzidenzen darf man nur die tatsächlich auf der Rohgeraden liegenden Punkte zählen. Elf einfache Dreiermengen benötigen 33 Paare, also n≥9; aus Σd_P=19 und d_P≤2 folgt ohnehin n≥10.

### 1.5 Z5 — Überschussbudget

**hergeleitet (Prosa)** — Urteil: **trägt**, einschließlich der Einschränkung K₀=0. Jede reine Stelle markiert am regulären Punkt eine gemeinsame Eigenrichtung; diese Richtungen spannen den Block nach AF (26). Bei d=1 oder in einer eindimensionalen gemeinsamen Eigengruppe eines nichtskalaren Zweierblocks liegen alle markierenden h in derselben projektiven Klasse. Eine Klasse hat höchstens zwei Stellen: G1b liefert höchstens zwei verschiedene Rohgeraden, G2 höchstens eine Stelle je Rohgerade und Klasse. Zwei verschiedene Rohgeraden können nur einen gemeinsamen Punkt haben, also verbraucht eine lokale Zweiergruppe diese gesamte Klasse und kann sie nicht ein zweites Mal verbrauchen. Die lokalen Paarungen bilden ein Matching auf Ω. Ein Skalarblock d=2 hat nach G2a Grad höchstens vier, Überschuss höchstens zwei. Bei den übrigen Blöcken ist der Überschuss genau die Zahl der Zweiergruppen. Damit

\[
\sum r_\omega-19\le 2S+5\le2(19-n)+5,
\quad\sum(r_\omega-3)\le29-2n.
\]

**hergeleitet (Prosa)** — Weil r_ω≥3, folgt S≥5 und n≤14. Für n=10,…,14 ergibt sich das Budget 9,7,5,3,1 für Σ(r_ω−3), wie in F. Achtung: G1a steht für n=13,14 nicht automatisch zur Verfügung. Sein Sechsdimensionsargument gibt bei regulären vollen Blöcken n₂≥7, also n≤12. Für n=13,14 ist K₀=0 ein zusätzlicher Chart-Eingang. Ist K₀≠0, gilt das Budget so nicht. Die 13/14-Punkte-Blätter unten sind daher ausdrücklich Gegenbefunde im strengeren Klassenregel-Modell und nicht eine Überdeckung des Chart (g).

### 1.6 Z6 — doppelte Kern-Ebene und Konikbüschel

**hergeleitet (Prosa)** — Urteil: **trägt**. Unter K₀=0 und L(P_*)≠0 mit dim U_L=2 gilt f_h=L Q_h, Q_h(P_*)=0, Q_h≠0 für h≠0. An jedem regulären Punkt R auf L ist U_L=ker κ(R), also liegt das h jeder weiteren Stelle durch R in U_L. Für jede solche andere Rohgerade L_i außerhalb P_* gilt Q_{h_i}=L_i M_i mit M_i(P_*)=0. Projektiv verschiedene weitere Geraden haben verschiedene h_i, weil G1b drei verschiedene Geraden für ein h verbietet.

**hergeleitet (Prosa)** — Zwei Fälle: Sind zwei Faktoren M_i unabhängig, bringt Wahl von X=M₁,Y=M₂ und Z(P_*)≠0 das Büschel in G5b. Teilbarkeit der binären Restquadrik durch sX+tY erzwingt st((a−c)t+(d−b)s)=0. Dieses Polynom ist nicht null, sonst wären die zwei ausgewählten L_i gleich. Höchstens drei Parameter. Sind alle M_i proportional, schreibe Q_h=M L_h linear in h. Die L_h laufen durch einen gemeinsamen Punkt Q≠P_* (nicht notwendig regulär). Der Θ-Lift an Q und die linear von h abhängige Normale machen die Θ-Klassen zu Bildern von h⊗h aus einem dreidimensionalen symmetrischen Tensorraum, also höchstens drei unabhängige Klassen. Fables kürzere alternative Begründung aus §5 über die drei markierten Punkte ist nur im passenden Pilot nützlich; für Z6 ohne Trägerdaten braucht man gerade diesen Θ-Rangschritt.

**hergeleitet (Prosa)** — Der Beweis zeigt sogar: Es gibt höchstens drei weitere Stellen auf Rohgeraden außerhalb P_* mit h∈U_L, unabhängig davon, ob ihr Schnittpunkt mit L regulär ist, sobald die Mitgliedschaft h∈U_L anderweitig feststeht. Liegen auf einer weiteren Rohgeraden zwei unabhängige h in U_L, so gilt U_L⊆U_{L_i}; jede dritte Gerade mit h∈U_L wäre nach G1b ausgeschlossen. Die beiden Aussagen in F sind damit gedeckt. Es ist nicht zulässig, Z6 unverändert auf eine Rohgerade durch P_* zu übertragen.

### 1.7 Z7 — Relationsfilter und lokaler Abbau

**hergeleitet (Prosa)** — Urteil: **trägt**. Sei R_pair=ker[(q_ω,p_ω)] als Raum der Koeffizienten μ. Nach U (7) liegt Σ μ_ω v_ω∈D. Die Einschränkung dieser Abbildung auf R_pair hat Rang höchstens dim D. Nach U (9) ist

\[
\dim\ker(R_{pair}\to D)\ge11-u_\Omega-\dim D=2.
\]

**hergeleitet (Prosa)** — Für P=(sa+tb)/(s+t b₀) auf der Rohgeraden mit P₀=1 ist P_i−a_i=t(b_i−a_i b₀)/(s+t b₀). FE impliziert t≠0, die affine Normierung s+t b₀≠0; mit β=−s/t folgt der Faktor τ=(b₀−β)⁻¹≠0. Bei Wahl eines Index i mit c_i≠0 ist daher pr_P v_ω=τ_{ω,P} pr_P z_ω. Außerhalb des Trägers sind beide null, denn v ist ein blockweises Skalarmultiplikat von z. Das ergibt (Z7) für einen gemeinsamen mindestens zweidimensionalen Raum von μ, nicht lediglich für unabhängig pro Punkt gewählte Relationen.

**hergeleitet (Prosa)** — Bei reinen Stellen ist pr_P z_ω ein Nichtnullvielfaches von ζ(P,h_ω). An einem regulären Block mit mehreren gemeinsamen Eigengruppen kann man die Relation zusätzlich auf jede Eigengruppe projizieren. In einer Gruppe der Dimension d_g=1 bzw. 2 gilt: Wenn höchstens d_g verschiedene h-Klassen noch aktive Stellen haben, sind die entsprechenden Richtungen unabhängig (für d_g=2 sind zwei verschiedene projektive Richtungen unabhängig). Hat eine dieser Klassen nur eine noch aktive Stelle, muss deren μ-Koeffizient null sein. Wiederhole bis zum Fixpunkt. Dieses **Z7-Peeling** ist ein rein kombinatorischer notwendiger Filter, wenn die h-Klassen feststehen. Es braucht keine tatsächlichen τ-Werte; nur deren Nichtnulligkeit. Bei einer Zweiergruppe mit einer verbliebenen Stelle fällt deren Koeffizient ebenfalls weg. Bleiben weniger als zwei Stellen aktiv, ist der erforderliche Relationsraum der Dimension ≥2 ausgeschlossen; selbst bei zwei aktiven Stellen muss die tatsächliche Relation noch geprüft werden. Der Filter beseitigt die vier konkreten Blätter in §4 vollständig (Anhang C). Er ist eine zusätzliche Bedingung, nicht Teil des minimalen Steigungskerns aus F §6.4.

## 2. Der kombinatorische Kern und seine geometrische Reichweite

### 2.1 Daten und notwendige Regeln

**hergeleitet (Prosa)** — Definiere Modell K(n). Es hat n verschiedene Punkte, n₂=19−n Zweierpunkte und n₁=2n−19 Einerpunkte, elf indizierte Stellen w, zu jeder eine Dreiermenge T_w verschiedener Punkte, und eine Partition der Stellen in Rohgeradengruppen der Größe eins oder zwei. Für jede Gruppe L sei A_L=∪_{w∈L}T_w. Die Rohgeraden sind hier nur Bezeichnungen, keine geometrischen Koordinaten. Ferner hat jede Inzidenz (w,P) einen symbolischen Steigungswert β_{w,P}; Werte dürfen global gleich sein. An jeder Stelle sind ihre drei Werte paarweise verschieden. Definiere das ungeordnete Wurzelpaar

\[
R_{w,P}=\{\beta_{w,Q}:Q\in T_w\setminus\{P\}\}.
\]

**hergeleitet (Prosa)** — K1 (Inzidenz): d_P≤e_P≤2d_P, e_P=#{w:P∈T_w}. Für verschiedene Rohgeradengruppen |A_L∩A_M|≤1. An einer doppelten Gruppe haben beide Stellen genau dieselben markierten Zweierpunkte, aber disjunkte markierte Einerpunkte. Die Vereinigung trägt damit Blockdimensionssumme sechs. Rohgeraden, auf denen ein unmarkierter Einerpunkt liegt, werden vom Modell nicht erfasst; das Weglassen dieser Zusatzinzidenzen ist eine Lockerung notwendiger Bedingungen, keine Ausschlussannahme über die wirkliche Geometrie.

**hergeleitet (Prosa)** — K2 (lokale Gruppen): An einem Einerpunkt gibt es eine nichtleere Gruppe aller seiner Stellen; sie hat Größe eins oder zwei und ein gemeinsames R. An einem Zweierpunkt entweder eine Skalargruppe aller Stellen mit gemeinsamem R, Dimension zwei, oder genau zwei nichtleere Gruppen mit unterschiedlichen R, je Dimension eins und Größe eins oder zwei. Jede Gruppe der Dimension eins erzwingt eine einzige h-Klasse. Eine Skalargruppe muss mindestens zwei verschiedene h-Klassen enthalten (für den abstrakten Test kann man die übrigen noch nicht identifizierten h-Klassen verschieden lassen).

**hergeleitet (Prosa)** — K3 (Klassenregel): Jede h-Klasse hat höchstens zwei Stellen, und zwei Stellen auf derselben Rohgeraden dürfen nicht derselben Klasse angehören. Daher sind alle erzwungenen Zweiergruppen der Dimension eins disjunkte Paare von Stellen. Jede Stelle kann nur in einer solchen Paarung vorkommen. Denn wenn sie in einer zweiten vorkäme, wären entweder mindestens drei Stellen in derselben Klasse, oder dasselbe Paar hätte zwei gemeinsame markierte Punkte auf zwei verschiedenen Rohgeraden. Das Matching enthält höchstens fünf Paare. Freiwillige weitere h-Gleichheiten werden für die notwendige Gleichheitssuche nicht gebraucht; sie können keine bereits unmögliche lokale Wurzelpaarstruktur retten. In einem Blatt geben wir genau die erzwungenen Klassen an.

**hergeleitet (Prosa)** — K4 (doppelte Gruppen): Hat eine doppelte Gruppe L einen regulären Punkt mit einer weiteren Gruppe M gemeinsam, so liegen deren h-Richtungen in U_L=ker κ(P) (Dimension zwei). Die Zahl der weiteren Stellen, deren Rohgruppe A_L trifft, ist nach Z6 höchstens drei. Eine weitere Stelle kann nicht zwei verschiedene doppelte Gruppen treffen, weil ihr h sonst auf drei Geraden verschwindet. Haben zwei doppelte Gruppen einen gemeinsamen markierten Punkt, sind ihre U-Räume gleich, und keine dritte Gruppe darf einen Punkt ihrer Vereinigungen markieren. Ist eine h-Klasse durch zwei Stellen auf verschiedenen Rohgeraden a,b gegeben, so darf keine dritte doppelte Rohgruppe eine dieser beiden Gruppen in einem markierten Punkt treffen: dies würde h∈U_L und damit drei verschiedene Geraden für ein h ergeben. Diese Implikationen sind als diskrete Filter verwendbar; die komplette Realisierbarkeit der U-Ebenen, der Kubik und der Θ-Basis ist nicht Bestandteil von K(n).

**hergeleitet (Prosa)** — K5 (Zahl und Budget, redundant): Aus K2,K3 folgt 14=33−19≤2S+5, also S≥5. Insbesondere n≤14. Die Spektralmultiplizität einer globalen Farbe β ist m_β=Σ_{Gruppen g: β∈R_g}dim g. U (17) verlangt m_β≤13; dies ist eine zusätzliche geometrisch hergeleitete notwendige Bedingung, im Pilot-Kern nicht gebraucht. Alle vier unten angegebenen Blätter bestehen sie. Z7 ist ein weiterer Zusatzfilter, getrennt von K(n).

**hergeleitet (Prosa)** — Endlicher Satz für den Pilot: K(10) hat kein Blatt. Für einfache Rohgeraden folgt dies durch die vollständige Inzidenz- und Gleichheitsenumeration in §3.2/Anhang A (ohne Spektralfilter). Doppelte Rohgeraden werden durch §3.1 ausgeschlossen. Die verallgemeinerte Aussage „K(n) hat kein Blatt für 10≤n≤14“ ist falsch: §4 liefert explizite Gegenbefunde für alle vier größeren n. Die Daten und Gegenbefunde sind vollständig diskret und unabhängig von einer Wahl der Körperkoordinaten.

### 2.2 Welche geometrischen Eingänge liefern welche Regel?

**übernommen (Quelle)** — Chartbezeichnungen nach F §7.3: (a) größere Träger, sonst wie Pilot; (b) andere reguläre Dreipunktpartitionen ohne P_*-Geraden; (c) Sonderpunkte ≠P_*; (d) P_* als Y-Punkt; (e) Rohgeraden durch P_*; (f) Nichtinzidenz s_ω≠0; (g) K₀≠0; (h) unreine Stellen; (i) κ nicht primitiv. Die Buchstaben bezeichnen überlappende Familien, nicht disjunkte Fälle.

| Eingang | Was er speist | Geltungsbereich / Einschränkung |
|---|---|---|
| Dreipunkt-Lemma (G §1, P1–P3) | Drei markierte kollineare Punkte, Reinheit, starre Paare R; s_ω=0 | Jeder Dreipunktträger, auch (c),(d),(e),(g),(i); nicht für größere Träger (a),(h) oder Stellen in (f). Die Ergänzung am P_* wird aus der Summengleichung bestimmt. |
| G1a | K₀=0 | Wenn wenigstens sieben Punkte für jedes h∈K₀ die ζ(P,h)∈X_P tragen; insbesondere ≥7 volle reguläre Zweierblöcke, (a) Pilot, (b) n≤12. In (c),(d),(e),(f),(h),(i) nur mit entsprechender Vollheits-/Mitgliedschaftszahl. In (g) gerade nicht. |
| G1b | K3, Teile von K4 | Bei K₀=0 höchstens zwei verschiedene Geraden außerhalb P_*, höchstens drei insgesamt. (a),(b) mit K₀=0; auch (c),(f),(h),(i) unter denselben algebraischen Annahmen. In (e) nur die schwächere Dreigeradengrenze. In (g) nur für h∉K₀. |
| G2 Lift und gleiche Klasse auf gleicher Rohgerade | K3; zusammen mit AF (26), P3: K1-Kapazität | Lift für jedes P≠P_*, auch Sonderpunkt, Y-fremd, (a),(b),(c),(e),(f),(g),(h),(i). G2a für reine Stellen und mit Spannbedingung, nicht für unreine/nichtinzidente Stellen. Bei (d) Paarversion Z1. AF §4.2 liefert zusätzlich das Verbot derselben h-Richtung auf derselben Rohgerade auch durch P_*. |
| G3 erster Teil | volle Punkte auf Rohgerade müssen markiert werden | Z2: allgemein (a)–(i) als Mitgliedschaftsaussage. |
| G3 zweiter Teil | höchstens zwei Stellen je regulärer Rohgerade; K1 und U_L-Gleichheit | Wenn wenigstens ein regulärer markierter Punkt vorhanden und L außerhalb P_*. Gleiche Dreiermengen im Pilot; in (b) nur gleiche markierte Zweierpunkte, Einerpunkte disjunkt; auch bei (a) gilt bloße Multiplizitätsschranke, nicht gleiche Träger. In (c),(i) ggf. dim U_L=3; in (e) lokaler binärer Lösungsraum AF §4.2 statt bloß U_L. |
| G4 | Ausschluss mehrerer doppelter Geraden im Pilot | Pilot ursprünglich; §3.1 unten verallgemeinert auf (b) mit K₀=0. Nicht direkt auf (a),(c)–(i) bei geänderten Voraussetzungen. |
| G5 | K4: maximal drei externe Stellen | Z6: K₀=0, L mit dim U_L=2 außerhalb P_*, weitere Geraden außerhalb P_* und reguläre Schnittpunkte (oder direkte U_L-Mitgliedschaft). Unabhängig von Trägerdaten, also auch (a),(c),(f),(h),(i) unter diesen Bedingungen; nicht ohne Weiteres in (e),(g). |
| G6 | Ausschluss genau einer doppelten Geraden im Pilot | Pilot; §3.1 liefert einheitlich eine notwendige c-Schranke für (b). Für größere n ist die ursprüngliche Zählung nicht mehr unmittelbar ein Ausschluss. |
| Z1 | Rohinzidenz-Kapazität, ggf. stärker als K1 | Alle Charts, mit Paarversion für (d), Sonderpunktkapazität bis sechs in (c). Nicht von K₀ abhängig. |
| Z2 | Pflichtmitgliedschaft voller Blöcke | Alle Charts; für nichtvolle Blöcke unter der individuellen Mitgliedschaftsvoraussetzung. |
| Z3 | Reinheit bei r≤6−e | (a) bei r=4, regulären Trägern, dim U_L=1; sonst nur bei den ausdrücklichen Hypothesen; kann in (g),(e),(i) gelten, ist nicht automatisch. Nicht für nichtinzidente Stellen (f), nicht für die ausdrücklich unreinen Fälle (h). |
| Z4 | Paar-Eindeutigkeit verschiedener Rohgruppen | Alle Charts für tatsächlich auf den Rohgeraden liegende Markierungen. Bei (f) zählen Nichtinzidenzen nicht mit. |
| Z5 | S≥5, n≤14, Überschussbudget | Rein, regulär, K₀=0, keine P_*-Gerade: (a) unter Reinheit und (b) mit K₀=0. Nicht als formulierte Aussage in (c),(d),(e),(f),(g),(h). Primitivität selbst ist hierfür nicht erforderlich, also (i) bei erfüllten übrigen Hypothesen. |
| Z6 | K4 und neue Doppelgeradenreduktion | Genau wie G5 oben. |
| Z7 | zusätzlicher mindestens zweidimensionaler Relationsraum und Peeling | Beide Defekthaushalte, alle Träger auf ihren Geraden; auch (a),(b),(c),(d),(e),(g),(h),(i) bei dieser Inzidenzbedingung. Bei unreinen Stellen gilt die Vektorgleichung, nicht automatisch das h-Klassen-Peeling. Nicht in (f) allgemein. |

**hergeleitet (Prosa)** — In (b) ist die lokale Situation d≤2 vollständig: Zwei gemeinsam diagonalisierbare Operatoren auf X_P, aufgespannt durch die markierenden gemeinsamen Eigenvektoren, sind entweder beide skalar oder haben zwei gemeinsame Eigengeraden. Die beiden Eigenwerte T,N bestimmen das ungeordnete Wurzelpaar eindeutig (Summe und Produkt). Auf einer gemeinsamen Eigengeraden sind die h proportional, weil der reguläre Lift h↦ζ(P,h) injektiv ist. Diese lokale Begründung braucht keine globale Spektralannahme. In (c) bei d=3 entstehen zusätzliche Fälle; eine zweidimensionale Eigengruppe ist kein einzelner h-Wert. Bei (d) muss man (h,x) statt h verwenden. In (a) bei größeren reinen Trägern sind die Paare nicht mehr durch die übrigen markierten Punkte festgelegt; (P3) darf nicht unverändert weiterbenutzt werden.

**hergeleitet (Prosa)** — Zusatz zu (g): Im hier betrachteten regulären Dreipunktbereich kann dim K₀ nicht zwei sein. Denn dann wäre bei κ≠0 jedes reguläre ker κ(P)=K₀, jede Stelle hätte h_ω∈K₀ und der Koszulrang höchstens 3·2=6 statt neun. Somit ist der gesonderte abhängige Chart (g) hier höchstens dim K₀=1. Bei h₀∈K₀ hat die Klasse der Θ-Vektoren auf beliebigen Rohgeraden Rang höchstens drei, weil f_{h₀}=0 eine globale lineare Ergänzung G_{h₀} liefert und die Θ-Klasse dann linear von der Geradennormalen abhängt. Diese Begrenzung ersetzt das Matching nicht; eine Klasse mit drei Stellen bleibt möglich. Ich habe sie nicht in die Rechnerläufe eingebaut.

## 3. Einheitliche Doppelgeradenreduktion und Suchverfahren

### 3.1 Neue Zählung für alle Partitionen

**hergeleitet (Prosa)** — **Lemma D.** Im Modell K(n) (und damit im regulären Dreipunktchart mit K₀=0 ohne P_*-Gerade) gibt es höchstens eine doppelte Rohgruppe. Existiert genau eine, bezeichne c die Zahl ihrer gemeinsamen Zweierpunkte, 0≤c≤3. Dann hat ihre Vereinigung 6−c Punkte, davon c Zweier- und 6−2c Einerpunkte, und es gilt

\[
c\ge14-n,\qquad 1\le k\le3,
\]

**hergeleitet (Prosa)** — wobei k die Zahl der neun anderen Stellen ist, die einen Punkt dieser Vereinigung markieren. Insbesondere sind Doppelgeraden bei n=10 unmöglich. Die Schranke auf c ist stärker als die bloße Paarzählung ohne Kapazitätsabschluss.

**hergeleitet (Prosa)** — Herleitung: Zwei Stellen derselben doppelten Rohgerade haben unabhängige h. Nach G3/Z2 markieren beide dieselben auf L liegenden vollen Zweierpunkte. Einen Einerpunkt können nicht beide markieren, weil ihre h verschieden sind. Die Blockdimensionssumme der markierten Vereinigung beträgt also 2c+(6−2c)=6. Teilen zwei doppelte Rohgruppen einen Punkt P, so sind ihre U-Ebenen gleich, und keine dritte Rohgruppe kann irgendeinen Punkt ihrer Vereinigung markieren (G1b). Die Blockdimensionssumme der Vereinigung ist 12−d_P≥10. Die sieben übrigen Stellen brauchen 21 Inzidenzen außerhalb, dort beträgt die Kapazität aber höchstens 2(19−10)=18. Widerspruch. Alle doppelten markierten Vereinigungen sind folglich disjunkt.

**hergeleitet (Prosa)** — Sei a die Zahl der doppelten Rohgruppen. Dann 6a≤19, also a≤3. Eine einfache Rohgruppe kann höchstens einen Punkt aller doppelten Vereinigungen zusammen treffen: innerhalb derselben Vereinigung durch Paar-Eindeutigkeit, über zwei verschiedene doppelte Gruppen durch G1b. Für a=3 haben die fünf einfachen Stellen somit mindestens zehn Inzidenzen außerhalb; dort ist die Kapazität 2(19−18)=2. Für a=2 brauchen die sieben einfachen Stellen mindestens 14 äußere Inzidenzen; die äußere Kapazität ist exakt 14. Also muss jede einfache Stelle eine der beiden doppelten Vereinigungen treffen. Z6 gestattet insgesamt höchstens 3+3=6 solche Stellen. Wieder Widerspruch. Damit a≤1, unabhängig von n und von den Steigungsslots.

**hergeleitet (Prosa)** — Bei a=1 ist die äußere Blockdimensionssumme 13, Kapazität 26. Die neun einfachen Stellen haben 27−k äußere Inzidenzen, also k≥1, und Z6 liefert k≤3. Sie benutzen 27−2k≥21 verschiedene äußere Punktpaare. Sei b=n−6+c die Zahl äußerer Punkte. Dann binom(b,2)≥21, b≥7. Bei b=7 muss k=3 sein und jedes der 21 äußeren Paare ist benutzt. Die äußere Dimensionssumme 13 bedeutet sechs Zweierpunkte und genau einen Einerpunkt. An jedem äußeren Punkt ist die Anzahl der benutzten äußeren Paare sechs; eine Stelle trägt dort höchstens zwei Paarinzidenzen bei. Jeder äußere Punkt braucht also mindestens drei Stellen, der Einerpunkt erlaubt höchstens zwei. Daher b≥8, äquivalent c≥14−n. Alle Schritte zählen markierte Punkte, auch wenn ein unmarkierter Einerpunkt auf einer Rohgeraden vorkommen sollte.

### 3.2 Pilot und allgemeine lokale Gleichheitssuche

**hergeleitet (Prosa)** — Für n=10 ist a=0 nach Lemma D. Fixiere den einzigen Einerpunkt. Sein Grad s=1 oder 2. Bis auf Punktumbenennung können die zugehörigen Dreiermengen als {9,0,1} bzw. zusätzlich {9,2,3} gewählt werden. Die übrigen Dreiermengen bestehen aus Zweierpunkten. Der Code Anhang A erzeugt sie in der Reihenfolge ihres kleinsten Punkts p: wähle paarweise disjunkte Paare unter den späteren Punkten mit noch freier Paarmaske und mit ausreichender Kapazität; deren Ergänzung um p liefert sämtliche möglichen Tripel mit Minimum p. Nach Abarbeitung von p kann dessen Grad nicht mehr wachsen. Die Restgrad- und Restpaar-Schranken sind notwendig. Jede zulässige Inzidenzliste erscheint genau einmal bei festem Stern. Anschließend wird unter allen Permutationen der neun Zweierpunkte, die den Stern stabilisieren, je eine Bahn gewählt. Eine Lösung ist unter diesen Umnummerierungen invariant. Die Rekursion und Bahnenbildung sind an die bereits vorliegenden G/F-Verfahren angelehnt; keine Unabhängigkeit vom algorithmischen Ansatz dieser Quellen wird behauptet.

**hergeleitet (Prosa)** — Für jede Inzidenzliste durchsucht `step` alle lokalen Gruppierungsfälle. Bei einer Skalargruppe wird das gemeinsame Wurzelpaar verlangt; bei einem Zweierpunkt werden außerdem alle ungeordneten Zerlegungen in zwei Gruppen der Größe 1 oder 2 betrachtet. Eine Gruppe der Dimension eins mit zwei Stellen verbraucht deren Matching-Paar, geprüft durch `pairOK`. Jede Gleichheit ungeordneter Zweierpaare hat genau zwei Bijektionen; `orient` prüft beide. DSU speichert erzwungene Gleichheiten der 33 Slots. Sobald zwei Slots einer Stelle gleich werden oder die beiden Paare eines Nichtskalarblocks identisch werden, ist der Zweig unwiderruflich unmöglich. Im Blatt kann man jede verbliebene DSU-Komponente als eigene Farbe nehmen; eventuelle weitere Gleichsetzungen sind für die Existenz eines Blattes nicht erforderlich. Der Zusatztest für eine Skalargruppe mit zwei Stellen verhindert, dass sie aus nur einer h-Klasse besteht. S≥5 ist aus der Klassenregel abgeleitet, nicht als unabhängige spektrale Annahme verwendet. Kein m_β-Filter, kein Z7-Filter.

**hergeleitet (Prosa)** — Neuer Lauf A: s=1: 24 360 beschriftete Listen, 5 Bahnen, 28 840 lokale Rekursionsknoten, 0 Blätter; s=2: 78 240 Listen, 93 Bahnen, 93 029 Knoten, 0 Blätter. Damit ist die Pilot-Aussage erneut vollständig im angegebenen Modell durchlaufen. F §6.4 dokumentiert darüber hinaus, dass die ursprüngliche Leere sogar ohne Ungleichheit der zwei Gruppen, ohne G7 und ohne m_β≤13 erhalten bleibt. Das wird hier nicht als neuer Lauf dieser Lockerungen ausgegeben.

### 3.3 Vollständige Erzeugung der verbleibenden Doppelgeradenfälle (n=11,12,13)

**hergeleitet (Prosa)** — Lemma D reduziert die Suche auf genau eine doppelte Rohgruppe und c≥max(0,14−n). Für festes c sind die beiden Dreiermengen dieser Gruppe bis auf erlaubte Punktumbenennung eindeutig: c gemeinsame Zweierpunkte und zwei disjunkte Mengen von je 3−c Einerpunkten. Die neun übrigen Stellen bestehen aus k Außenpaaren mit je einer Anheftung an einen inneren Punkt, und 9−k reinen Außentripeln; k=1,2,3. Außenpunkte tragen d=1 oder 2. Die Außenkapazität ist 26 und wird bis auf k−1 ausgeschöpft. Jede Außengradzahl muss daher mindestens max(d_P,2d_P−(k−1)) sein. Die k Außenpaare sind verschieden. Sie werden vollständig erzeugt und unter den Permutationen der verwendeten äußeren Einer- bzw. Zweierpunkte auf kanonische Vertreter reduziert; noch unbenutzte Punkte können beliebig typentreu umbenannt werden. Für jeden Vertreter erzeugt die Punktrekursion alle Außentripel mit freien Paaren und zulässigen Graden. Schließlich werden sämtliche Anheftungen an die markierte Vereinigung der Doppelgeraden aufgezählt, unter den Gradgrenzen und dem Verbot zweier gemeinsamer Punkte. Dass sich verschiedene Außenpaare am selben Innenpunkt nur mit disjunkten Außenpunkten anheften dürfen, wird ausdrücklich geprüft.

**hergeleitet (Prosa)** — Jede wirkliche Inzidenzliste mit genau einer Doppelgerade ergibt einen Zweig dieser Erzeugung. Die Zuordnung zur Rohgeradengruppe ist nicht aus gleichen Dreiermengen geraten, sondern ausdrücklich gespeichert. `validate` prüft die Rohgruppenvereinigungen, Kapazitäten und Z6; `pairOK` schließt eine erzwungene h-Paarung aus, wenn ihre zwei Rohgeraden zusätzlich eine dritte doppelte Gruppe treffen, ferner gleiche Rohgerade und Mehrfachpaarung. Für genau eine Doppelgerade ist dies der in K4 angegebene h-Klassenfilter: insbesondere darf eine einfache Stelle, die die Doppelgerade trifft, nicht mit einer zweiten einfachen Stelle in derselben h-Klasse stehen. Unmarkierte zusätzliche Inzidenzen, vollständige Realisierbarkeit der Ebenen und Z7 sind nicht erzwungen. Leere der so erhaltenen Obermenge genügt zum Ausschluss im stärkeren Rahmen; ein Blatt wäre nur eine notwendige Zwischenlösung.

**hergeleitet (Prosa)** — Der Code Anhang B benutzt ein internes Zeitlimit von fünf Sekunden je (n,c,k)-Schleife, kontrolliert während der Zusammensetzung und nach jedem Außenpaarvertreter; die ausgewiesenen `TIME LIMIT`-Zweige sind offen. Keine ausgeführte Schleife nähert sich der vom Auftrag gesetzten 30-Minuten-Grenze. `outside` zählt Außentripelkonfigurationen bei festem Paarvertreter, `assembled` die durchlaufenen Anheftungen, `local_nodes` die lokalen DSU-Suchknoten, nicht Bahnanzahlen der gesamten Inzidenzstruktur. `visited` zählt begonnene Paarvertreter, also bei Zeitlimit nicht notwendig abgeschlossene.

| n | c | k=1 | k=2 | k=3 |
|---:|---:|---|---|---|
| 11 | 3 | leer | leer | leer |
| 12 | 2 | leer | leer | leer |
| 12 | 3 | leer | leer | leer |
| 13 | 1 | leer | leer | leer |
| 13 | 2 | leer | leer | Zeitlimit |
| 13 | 3 | leer | Zeitlimit | Zeitlimit |

**offen** — Für n=13 bleiben die drei markierten Teilfälle unentschieden. Für n=11,12 ist damit die Doppelgeradensuche im notwendigen Modell vollständig leer. Da für n=13 schon eine einfache Konfiguration überlebt, ist die Existenzfrage für K(13) dennoch entschieden. Eine vollständige Klassifikation der einfachen Rohgeradenfälle bei n≥11 wurde nicht versucht, nachdem jeweils ein Blatt vorlag.

### 3.4 Spezialenumeration n=14, einschließlich doppelter Rohgeraden

**hergeleitet (Prosa)** — Hier sind alle fünf Zweierblöcke skalar, da S≥5. Sei A die Anzahl ihrer markierten Inzidenzen. Die neun Einerpunkte brauchen 33−A Inzidenzen und folglich 24−A Paarungen. Da es höchstens fünf Paarungen gibt, ist A≥19, und A≤20 durch die Gradgrenze. Somit ist das Gradprofil der fünf Zweierpunkte (4,4,4,4,3) oder (4,4,4,4,4), bis auf Umnummerierung. Das ermöglicht eine vollständige Erzeugung aus nur fünf Punkten: Eine Rohgruppe wird zunächst durch ihre Teilmenge dieser fünf Punkte (Größe 0 bis 3) und ihre Multiplizität 1 oder 2 repräsentiert. Für Teilmengen der Größe ≥2 kann dieselbe Punktpaarmaske nicht in zwei Rohgruppen vorkommen. Für Größe 0 oder 1 werden sämtliche Multiplizitätsverteilungen betrachtet, die das jeweilige Graddefizit auffüllen. Das umfasst auch doppelte Rohgeraden mit verschiedenen Einerpunkten. Anschließend wird der lokale Skalar-Steigungstest an den fünf Zweierpunkten vollständig ausgeführt. Die freien Slots werden mit genau 24−A disjunkten Paaren zu Einerpunkten zusammengefügt, alle anderen freien Slots erhalten jeweils einen eigenen Einerpunkt. Beide möglichen Gleichheitszuordnungen pro Paar werden versucht. Rohgruppen, die sich schon an einem Zweierpunkt treffen, dürfen nicht durch einen solchen Paarpunkt ein zweites Mal treffen. Paare auf derselben Rohgruppe sind verboten. `geoOK` prüft Z6 und die in K4 formulierten Ausschlussfolgen für Paare und dritte Doppelgruppen. Die vollständige U-Ebenen-Geometrie wird, wie zuvor, nicht verlangt. Die stärkere Mehrfachgeradenreduktion aus Lemma D ist im Spezialcode nicht vorausgesetzt; der Code lässt also teilweise zusätzliche Rohmuster zu, was die Ausschlussfolgerung nicht schwächt.

**hergeleitet (Prosa)** — Vollständigkeit der Enumeration: Wegen G3 ist die gemeinsame Zweierpunktmenge der beiden Stellen einer doppelten Rohgruppe fest, und ihre Einerpunkte sind disjunkt. Jeder zulässige Grad- und Rohgruppentyp tritt daher in `large` und `small` auf. Die verbleibenden Einerpunkte von Grad zwei sind genau ein Matching auf den 11 Stellen; `match` wählt entweder den kleinsten noch verfügbaren Index für eine Paarung mit einem anderen verfügbaren Index (und alle freien Positionen), oder lässt ihn ungepaart. Das durchläuft jedes Matching mit der geforderten Größe. Die notwendige Paar- und DSU-Verträglichkeit wird an jeder Erweiterung kontrolliert. Für A=19 ist die erste Gesamtsuche mit einem Blatt beendet worden; die getrennte Suche mit mindestens einer Doppelgerade durchläuft alle Rohmuster. Für A=20 ist die Gesamtsuche vollständig leer. In der Doppelgeradensuche enden sowohl A=19 als auch A=20 vollständig leer. Details und Rohzahlen im Anhang D. Im vollständigen A=19-Doppellauf werden z.B. 1880 Muster mit genau einer doppelten Rohgruppe erzeugt, davon 192 nach den anfänglichen geometrischen Filtern; 4512 skalare Gleichheitsblätter, aber kein vollständiges Blatt nach der Einerpaarung.

**hergeleitet (Prosa)** — Es gibt bei n=14 ein Blatt mit A=19 und fünf h-Paarungen, aber nicht mit A=20 im getesteten Modell. Das Blatt hat **vier** globale Steigungswerte, nicht drei. Die Sonderzählung für n=14 und der Doppelgeradenlauf sind unabhängig von der Wahl eines endlichen Körpers; die Zahlen 21,23,28,30 im Blatt sind reine Farbnamen.

## 4. Die vollständigen Gegenbefunde

**hergeleitet (Prosa)** — In den folgenden Tabellen steht `P:β` für Punkt und symbolischen Steigungswert, w für die Stelle. Die Rohgruppen sind jeweils die elf einzelnen Stellen, also alle einfach. Nicht aufgeführte h-Klassengleichheiten gelten nicht; die aufgelisteten Paarungen zusammen mit den verbleibenden Einzelklassen sind die vollständige h-Klassenpartition. Die Gruppierung an jedem Punkt wird vollständig durch die Wurzelpaare bestimmt, die aus den übrigen zwei Slots jeder Zeile gelesen werden. Sie steht zusätzlich ausdrücklich im Prüfoutput in Anhang C. Die beiden unterschiedlichen globalen Steigungsnamen in derselben Zeile bleiben verschieden; bei den ersten drei Beispielen heißen die drei globalen Werte 0,1,2. Der Ansatz für diese Blätter ist eine partielle Lateinrechteck-Inzidenz mit solchen drei Farben; bei n=11 werden zwei kleine Farbgruppen unterschiedlicher Farbe an einem Nichtskalarblock zusammengeführt. Bei n=14 ist die vollständige Slot-Suche aus §3.4 verwendet.

| w | n=11 | n=12 | n=13 | n=14 |
|---:|---|---|---|---|
| 0 | 0:0,4:1,7:2 | 0:0,4:1,8:2 | 0:0,4:1,8:2 | 0:21,2:28,5:23 |
| 1 | 0:0,5:1,8:2 | 0:0,5:1,9:2 | 0:0,5:1,9:2 | 1:21,2:28,6:23 |
| 2 | 0:0,3:1,9:2 | 0:0,6:1,10:2 | 0:0,6:1,10:2 | 0:30,3:28,7:23 |
| 3 | 0:0,6:1,10:2 | 0:0,7:1,11:2 | 0:0,7:1,11:2 | 1:30,3:28,8:23 |
| 4 | 1:0,4:1,8:2 | 1:0,4:1,9:2 | 1:0,4:1,9:2 | 2:30,3:21,10:23 |
| 5 | 1:0,5:1,9:2 | 1:0,5:1,10:2 | 1:0,5:1,10:2 | 0:21,4:28,6:23 |
| 6 | 1:0,3:1,10:2 | 1:0,6:1,11:2 | 1:0,6:1,11:2 | 1:21,4:28,5:23 |
| 7 | 1:0,6:1,7:2 | 1:0,7:1,8:2 | 1:0,7:1,12:2 | 3:21,4:30,9:23 |
| 8 | 2:0,4:1,9:2 | 2:0,4:1,10:2 | 2:0,4:1,10:2 | 0:30,11:28,8:23 |
| 9 | 2:0,5:1,10:2 | 2:0,5:1,11:2 | 2:0,5:1,11:2 | 1:30,12:28,7:23 |
| 10 | 3:0,5:1,7:2 | 3:0,4:1,11:2 | 3:0,4:1,11:2 | 2:30,13:21,9:23 |

| n | Einerpunkte (alle übrigen Zweierpunkte) | h-Paare | Skalarblöcke | m_β |
|---:|---|---|---:|---|
| 11 | 2,6,8 | (1,4),(2,6),(3,7),(8,9) | 7 | 13,13,12 |
| 12 | 2,3,6,7,9 | (1,4),(2,6),(3,7),(8,9) | 7 | 13,13,12 |
| 13 | 2,3,6,7,8,9,12 | (1,4),(2,6),(3,7),(8,9) | 6 | 13,13,12 |
| 14 | 5,6,7,8,9,10,11,12,13 | (0,6),(1,5),(2,9),(3,8),(7,10) | 5 | 8,13,8,9 (für 21,23,28,30) |

**hergeleitet (Prosa)** — Für n=11 ist der einzige Nichtskalar-Zweierpunkt P=3: Gruppe {2,6} hat R={0,2}, Gruppe {10} hat R={1,2}; die h-Richtungen der Gruppen sind verschieden. Alle übrigen Zweierpunkte sind skalar. Bei n=12,13,14 sind sämtliche Zweierpunkte skalar. In jedem Blatt ist die Blockdimensionssumme 19 und die Inzidenzsumme 33; verschiedene Zeilen haben höchstens einen gemeinsamen Punkt. Kein Paar tritt in zwei h-Paarungen auf. An jedem Skalarblock sind wenigstens zwei verschiedene h-Klassen vertreten. Anhang C prüft all dies unmittelbar, berechnet die örtlichen Gruppen und die Multiplizitäten aus den Eingabedaten und druckt sie vollständig. Damit liegen tatsächliche Gegenbeispiele zum uniformen **kombinatorischen** Ausschluss vor; sie beruhen nicht auf einer erfolglosen Suche nach einem Widerspruch.

**hergeleitet (Prosa)** — Die n=11-Konfiguration ist besonders wichtig: Dort ist G1a geometrisch automatisch verfügbar (acht volle reguläre Zweierpunkte), es gibt keine Doppelgerade, und m_β≤13 ist erfüllt. Der Fehler einer erhofften allgemeinen Leere lässt sich also nicht mit der zusätzlichen K₀-Frage bei n=13,14 oder mit vernachlässigten Doppelgeraden erklären. Bereits eine einzige Partitionsänderung des Piloten reicht. Die n=12/13-Blätter haben dieselbe Grundstruktur; n=13 entsteht aus n=12 durch Aufspaltung eines Zweierblocks mit zwei markierenden verschiedenen h-Klassen in zwei Einerblöcke. n=14 verwendet eine etwas andere vierfarbige Struktur.

### 4.1 Z7-Zusatzfilter auf diesen Blättern

**hergeleitet (Prosa)** — Aus §1.7 folgt, dass der notwendige gemeinsame Relationsraum auf einer Teilmenge aktiver Stellen getragen sein muss, die beim Peeling nicht verschwindet. Für die angegebenen vier Blätter ist die aktive Restmenge leer. Im n=11-Blatt ist der Start der einzelne Stelle 10 in der zweiten Eigengruppe an P=3. Danach werden 0,7, dann 3,4,8 und schließlich 1,2,5,6,9 eliminiert. Bei n=12 und n=13 fallen zunächst 0,7,10 weg, danach 3,4,8, zuletzt 1,2,5,6,9. Bei n=14 fallen zuerst 4,8,9,10, danach 0,1,2,3,7 und zuletzt 5,6 weg. Die Rohausgabe im Anhang enthält die Runden exakt. Da der Relationsraum dann Dimension null hat, ist nicht einmal eine einzige nichttriviale Z7-Relation möglich, geschweige denn die zwei erforderlichen Dimensionen. Das Argument gilt für jede Realisierung der angegebenen h-Klassen und Gruppen, nicht nur für eine Wahl ihrer numerischen Koordinaten.

**offen** — Dieser neue Filter wurde nicht über alle einfachen Inzidenz-/Steigungsblätter für n≥11 enumeriert. Auch freiwillige zusätzliche h-Klassengleichheiten müssten bei einer systematischen Z7-Suche mitbedacht werden: Die vier vorliegenden Blätter haben die angegebenen Klassen exakt, während die vorangehende notwendige Gleichheitssuche noch nicht alle freiwilligen Identifikationen festlegt. Insbesondere kann man bei Skalarblöcken nicht grundsätzlich jede noch nicht erzwungene h-Gleichheit ausschließen. Für einen uniformen Ausschluss mit Z7 wäre daher entweder eine vollständige Erweiterung der Klassensuche oder ein klassierungsunabhängiges Peeling nötig. Die vier ausgeschlossenen Blätter zeigen nur, wo der nächste wirksame Hebel liegt, nicht, dass die gesamte Familie mit Z7 leer ist.

## 5. Prosa-Argument und genauer Engpass

**hergeleitet (Prosa)** — Urteil zu Aufgabe 4: **nicht erreicht**, und zwar aus einem stärkeren Grund als fehlender Beweistechnik. Der Satz, dass der aus lokalen Wurzelpaargleichheiten, Klassenregel, Grad- und Rohgeradenbedingungen bestehende Kern für jede Partition leer sei, ist durch §4 widerlegt. Ein Prosa-Argument für diese Aussage kann nicht existieren. Uniform erreicht ist Lemma D: höchstens eine Doppelgerade und die c-Schranke, ohne Enumeration und ohne Steigungen.

**hergeleitet (Prosa)** — Die genaue Stelle des Scheiterns: Beim Pilot erzwingt die dichte Dreiermengenstruktur auf nur zehn Punkten zusammen mit den wenigen erlaubten h-Paarungen einen Gleichheitskonflikt der Steigungsslots. Ab elf Punkten ist eine partielle dreifarbige Lateinrechteck-Struktur mit passenden Einerpunkten und höchstens einem Nichtskalarblock möglich. Sie erlaubt die benötigten 33 Inzidenzen und gleichzeitig disjunkte h-Paarungen. Die Budgetungleichung 14≤5+2S ist verträglich (S=7 im ersten Blatt), und die Wurzelpaare sind konsistent. Die Unabhängigkeit der Kubikkomponenten, die Rohgruppenbedingungen und selbst m_β≤13 liefern auf rein diskreter Ebene keinen weiteren Konflikt in diesem Blatt.

**offen** — Der weiterführende Prosa-Ansatz müsste mindestens Z7 oder weitere echte h-Ebenen-/Θ-/Paar-Rang-Information verwenden. Ein möglicher nächster Schritt: Für einen mindestens zweidimensionalen Raum von Relationen betrachte die linearen Koeffizientenfunktionale μ↦μ_w. An einem regulären Skalarblock mit drei aktiven verschiedenen Richtungen hat die lokale Relationsmatrix Rang zwei und folglich einen eindimensionalen Kern; die drei Koeffizientenfunktionale müssen proportional sein. Bei einer eindimensionalen Zweiergruppe gilt dasselbe für deren beide Funktionale. Ein Skalarblock mit vier verschiedenen aktiven Richtungen ist die erste Stelle, die zwei unabhängige Koeffizientenfunktionale zulassen kann. Eine Zählung solcher lokalen Rang-zwei-Freiheitsorte, ergänzt um die Steigungsstruktur und Paarregel, ist ein Kandidat für einen uniformen Ersatzkern. Hier keine Behauptung, dass dies reicht. Das Verhältnis von K₀=0 zu K₀≠0 bei n=13,14 bleibt ebenfalls separat zu klären.

## 6. Ausblick: Rohgeraden durch P_* (ohne neue Rechnung)

**übernommen (Quelle)** — F §7.4 nennt dies den ersten Nachbarn. F §6.4, Lauf B6, zeigt für den Pilot-Inzidenztyp, dass bei Wegfall des Verbots mehrfacher Paarung acht Typen ein Blatt erhalten. Das ist eine Lockerung, noch keine Realisierung mit Rohgeraden durch P_*.

**hergeleitet (Prosa)** — Das Dreipunkt-Lemma und seine starren Wurzelpaare gelten unverändert, auch bei D=Fk. Für reguläre Y-Punkte ≠P_* bleiben der Θ-Lift, die Kapazität und die lokale Skalar-/Nichtskalarunterscheidung erhalten. Zwei Stellen mit derselben h-Richtung auf derselben Rohgerade bleiben nach AF §4.2 ausgeschlossen: die binäre Lösung G ist bei gegebenem h eindeutig, und die Θ-Klasse hängt nach Wahl derselben Geradenbasis linear davon ab. Aber G1b liefert jetzt bei K₀=0 nur höchstens drei verschiedene Geraden pro h; im Dreierfall muss mindestens eine dieser Geraden durch P_* laufen. Eine h-Klasse kann also drei Stellen enthalten. Bei einer eindimensionalen Gruppe darf deren Größe bis drei gehen, sofern die Inzidenzkapazität des Blocks es gestattet (am regulären Einerblock bleibt e≤2). Eine Stelle kann an zwei verschiedenen Punkten mit zwei verschiedenen Stellen derselben Klasse gepaart sein. Das Matching K3, seine Folgerung ≤5 Paarungen und das Budget Z5 in der bisherigen Form fallen daher weg. Ein adäquates Modell braucht Klassen bis Größe drei und eine Markierung der Rohgruppen durch P_*; nicht bloß eine höhere numerische Paarungsgrenze. Sind alle Y-Punkte regulär und P_* kein Y-Punkt, haben verschiedene P_*-Rohgeraden disjunkte markierte Träger, denn ihr Schnittpunkt ist P_*.

**hergeleitet (Prosa)** — Z6/G5 ist ebenfalls einzuschränken: Die Faktorisierung Q_h(P_*)=0 benutzt L(P_*)≠0. Ist L durch P_*, fehlt dieser Schluss; bei L außerhalb P_* und weiterer L_i durch P_* ist die notwendige Art der Faktorisierung anders. Die neue Doppelgeradenreduktion Lemma D hängt an G1b und Z6 und ist deshalb nicht unverändert auf den Nachbarn übertragbar. Z1 am P_* begrenzt die Zahl der dort laufenden Stellen auf 2(4−rk(F₁(P_*),F₂(P_*)))≤8. Der zusätzliche binäre Teilbarkeitstest aus AF §4.2 ist auf P_*-Geraden nötig; κ|_L·h=0 allein genügt dort nicht. Z7 bleibt für Dreipunktträger gültig und könnte auch die nun erlaubten Dreierklassen behandeln, mit entsprechend modifiziertem Peeling. Wenn P_* selbst Y-Punkt ist, muss außerdem die Paarinformation (h,x) an diesem Block statt h benutzt werden; dies ist bereits ein weiterer Chart.

**offen** — Keine neue Rechnung zum Nachbarn ausgeführt, wie verlangt. Die Leere des ursprünglichen Kerns gilt für diesen Nachbarn weder als uniformer Satz (schon ohne P_*-Geraden falsch) noch als unmittelbar übertragene Pilot-Aussage. Die konkrete Realisierbarkeit der acht gelockerten Pilot-Typen bleibt offen.

## 7. Bilanz und Grenzen

| Partition n / (n₂,n₁) | Einfache Rohgeraden, Kern K | Doppelgeraden, Kern K | Z7 auf dem vorliegenden Blatt |
|---|---|---|---|
| 10 / (9,1) | vollständig leer | Lemma D: unmöglich | nicht nötig |
| 11 / (8,3) | Blatt angegeben | vollständig leer | Restträger leer |
| 12 / (7,5) | Blatt angegeben | vollständig leer | Restträger leer |
| 13 / (6,7) | Blatt angegeben, K₀=0 zusätzlich | drei Teilfälle Zeitlimit, übrige leer | Restträger leer |
| 14 / (5,9) | Blatt angegeben, K₀=0 zusätzlich | vollständig leer | Restträger leer |

**offen** — Keine geometrische Realisierung eines Blattes wurde behauptet; keine Aussage über den ganzen A₁₀-Zweig, keinen der beiden Defekthaushalte insgesamt und keinen neuen Rangabschluss. Für n=13,14 bleibt außerdem die automatische Herleitung von K₀=0 aus. Die Rechnerausschlüsse betreffen ausdrücklich das notwendige Modell mit Klassenregel, nicht die Fälle ohne diese Regel. Drei n=13-Doppelgeraden-Teilfälle bleiben nach Zeitlimit offen. Die einfach belegten Rohgeraden wurden ab n=11 auf Existenz und nicht auf vollständige Klassifikation aller Blätter untersucht. Das zusätzliche Z7-Peeling wurde nur für die vier dokumentierten Klassenpartitionen ausgeführt.

## Anhang A — Pilot-Gesamtlauf

**hergeleitet (Prosa)** — Vollständiges C++-Skript `pilot.cpp`. Übersetzung `g++ -O3 -std=c++17 pilot.cpp -o pilot`; Aufruf `timeout 30 ./pilot`. Die Punktrekursion und die Sternbahnen sind dem Ansatz in G Anhang A entnommen, die lokale Prüfung ist die hier verwendete verallgemeinerte Implementierung. Vollständige Rohausgabe im Anschluss.

```cpp
#include<bits/stdc++.h>
using namespace std;using U=uint64_t;using V=vector<int>;using T=array<int,3>;using B=array<int,2>;mt19937 R(20261206);int n,d2,Smin=5;vector<T>tri;vector<V>at,raw;V rid,ord;vector<int>unions;int mate[11];vector<pair<B,B>>neq;vector<vector<V>>chosen;U nodes;struct DS{array<int,33> p;DS(){iota(p.begin(),p.end(),0);}int root(int x)const{while(p[x]!=x)x=p[x];return x;}void join(int a,int b){p[root(a)]=root(b);}};B pp(int w,int p){B b;int j=0;for(int k=0;k<3;k++)if(tri[w][k]!=p)b[j++]=3*w+k;return b;}bool eq(DS const&d,B a,B b){int x=d.root(a[0]),y=d.root(a[1]),z=d.root(b[0]),t=d.root(b[1]);return (x==z&&y==t)||(x==t&&y==z);}bool good(DS const&d){for(int w=0;w<11;w++)for(int k=0;k<3;k++)for(int j=0;j<k;j++)if(d.root(3*w+k)==d.root(3*w+j))return false;for(auto [a,b]:neq)if(eq(d,a,b))return false;return true;}bool pairOK(int a,int b){if(rid[a]==rid[b]||mate[a]>=0||mate[b]>=0)return false;int mask=unions[rid[a]]|unions[rid[b]]; // h class is on its two raw lines; if a third double line meets either at marked regular point, forbidden
 for(int i=0;i<(int)raw.size();i++)if(raw[i].size()==2&&i!=rid[a]&&i!=rid[b]&&(unions[i]&mask))return false;return true;}
bool step(int z,DS d,int ns);bool orient(int z,DS d,int ns,vector<V>const&g,int i,int j){if(i==(int)g.size())return step(z+1,d,ns);if(j==(int)g[i].size())return orient(z,d,ns,g,i+1,1);B a=pp(g[i][0],ord[z]),b=pp(g[i][j],ord[z]);for(int f=0;f<2;f++){DS e=d;e.join(a[0],b[f]);e.join(a[1],b[1-f]);if(good(e)&&orient(z,e,ns,g,i,j+1))return true;}return false;}
bool opt(int z,DS d,int ns,vector<V>g,bool scalar){V paired;for(auto &v:g)if(!scalar&&v.size()==2){if(!pairOK(v[0],v[1])){for(int w:paired)mate[w]=-1;return false;}mate[v[0]]=v[1];mate[v[1]]=v[0];paired.insert(paired.end(),v.begin(),v.end());}if(g.size()==2)neq.push_back({pp(g[0][0],ord[z]),pp(g[1][0],ord[z])});chosen[z]=g;bool ans=good(d)&&orient(z,d,ns+scalar,g,0,1);if(g.size()==2)neq.pop_back();for(int w:paired)mate[w]=-1;return ans;}
bool step(int z,DS d,int ns){++nodes;if(ns+count_if(ord.begin()+z,ord.end(),[](int p){return p<d2;})<5)return false;if(z==n){ // ensure scalar groups span >=2 h classes (h pair same cannot be forced twice)
 for(int i=0;i<n;i++)if(ord[i]<d2&&chosen[i].size()==1&&chosen[i][0].size()==2){auto v=chosen[i][0];if(mate[v[0]]==v[1])return false;}
 cout<<"LEAF n="<<n<<" scalar="<<ns<<" nodes="<<nodes<<"\n";for(int w=0;w<11;w++){cout<<w<<" L"<<rid[w]<<" :";for(int k=0;k<3;k++)cout<<" "<<tri[w][k]<<":"<<d.root(3*w+k);cout<<" mate="<<mate[w]<<"\n";}for(int i=0;i<n;i++){cout<<"P "<<ord[i]<<":";for(auto &v:chosen[i]){cout<<" [";for(int w:v)cout<<w<<",";cout<<"]";}cout<<"\n";}return true;}int p=ord[z];V a=at[p];if(p>=d2)return opt(z,d,ns,{a},false);if(opt(z,d,ns,{a},true))return true;for(int m=1;m<(1<<(int)a.size())-1;m+=2){V b,c;for(int k=0;k<(int)a.size();k++)((m>>k&1)?b:c).push_back(a[k]);if(b.size()<=2&&c.size()<=2&&opt(z,d,ns,{b,c},false))return true;}return false;}
bool validate(){at.assign(n,{});unions.assign(raw.size(),0);rid.assign(11,-1);for(int i=0;i<(int)raw.size();i++){for(int w:raw[i]){rid[w]=i;int t=0;for(int p:tri[w]){t|=1<<p;at[p].push_back(w);}if(__builtin_popcount(t)!=3)return false;unions[i]|=t;}if(raw[i].size()==2){auto a=tri[raw[i][0]],b=tri[raw[i][1]];for(int p=0;p<n;p++){bool x=find(a.begin(),a.end(),p)!=a.end(),y=find(b.begin(),b.end(),p)!=b.end();if((x&&y&&p>=d2)||(x!=y&&p<d2))return false;}}}for(int p=0;p<n;p++){int d=p<d2?2:1;if(at[p].size()<d||at[p].size()>2*d)return false;int e=0;for(int i=0;i<(int)raw.size();i++)if(unions[i]>>p&1)e+=raw[i].size();if(e>4)return false;}for(int i=0;i<(int)raw.size();i++)for(int j=0;j<i;j++)if(__builtin_popcount(unions[i]&unions[j])>1)return false;for(int i=0;i<(int)raw.size();i++)if(raw[i].size()==2){int e=0;for(int j=0;j<(int)raw.size();j++)if(i!=j&&(unions[i]&unions[j]))e+=raw[j].size();if(e>3)return false;}for(int j=0;j<(int)raw.size();j++){int m=0;for(int i=0;i<(int)raw.size();i++)if(i!=j&&raw[i].size()==2&&(unions[i]&unions[j]))m++;if(m>1)return false;}return true;}
bool run(){if(!validate())return false;ord.resize(n);iota(ord.begin(),ord.end(),0);stable_sort(ord.begin(),ord.end(),[](int p,int q){if((p<d2)!=(q<d2))return p>=d2;return at[p].size()>at[q].size();});chosen.resize(n);fill(mate,mate+11,-1);neq.clear();return step(0,DS{},0);}

using I=unsigned __int128;struct Hash{size_t operator()(I x)const{return (uint64_t)x^((uint64_t)(x>>64)*0x9e3779b97f4a7c15ULL);}};
int bit[9][9],ti[9][9][9],deg[9],target;vector<T> ts,path;unordered_set<I,Hash> pool;U count1;int indexT(T t){sort(t.begin(),t.end());return ti[t[0]][t[1]][t[2]];}U mask(T t){return (1ULL<<bit[t[0]][t[1]])|(1ULL<<bit[t[0]][t[2]])|(1ULL<<bit[t[1]][t[2]]);}void rec(int p,U used,int j);
void pick(int p,U used,int j,int a,int k){if(!k){rec(p+1,used,j);return;}for(int i=a;i<9;i++)if(deg[i]<4)for(int q=i+1;q<9;q++)if(deg[q]<4){T t={p,i,q};U m=mask(t);if(m&used)continue;for(int x:t)++deg[x];path.push_back(t);pick(p,used|m,j+1,i+1,k-1);path.pop_back();for(int x:t)--deg[x];}}
void rec(int p,U used,int j){if(j>target)return;if(p==9){if(j==target){I x=0;for(T t:path)x|=I(1)<<indexT(t);pool.insert(x);++count1;}return;}int lo=0,hi=0,freepairs=0;for(int i=p;i<9;i++){int av=0;for(int q=p;q<9;q++)if(i!=q&&!(used&(1ULL<<bit[i][q])))++av;int cap=min(4-deg[i],av/2),need=max(0,2-deg[i]);if(cap<need)return;lo+=need;hi+=cap;freepairs+=av;}if(3*(target-j)<lo||3*(target-j)>hi||6*(target-j)>freepairs)return;for(int k=max(0,2-deg[p]);k<=min({4-deg[p],(8-p)/2,target-j});k++)pick(p,used,j,p+1,k);}
int main(){n=10;d2=9;int b=0;for(int i=0;i<9;i++)for(int j=i+1;j<9;j++){bit[i][j]=bit[j][i]=b++;for(int k=j+1;k<9;k++){ti[i][j][k]=ts.size();ts.push_back({i,j,k});}}for(int s:{1,2}){target=11-s;fill(deg,deg+9,0);U used=0;for(int i=0;i<s;i++){deg[2*i]=deg[2*i+1]=1;used|=1ULL<<bit[2*i][2*i+1];}pool.clear();count1=0;rec(0,used,0);vector<array<int,84>> maps;array<int,9> p;iota(p.begin(),p.end(),0);do{bool ok=true;for(int i=0;i<s;i++)if(p[2*i]/2!=p[2*i+1]/2||p[2*i]/2>=s)ok=false;if(!ok)continue;array<int,84> m;for(int i=0;i<84;i++){T t=ts[i];m[i]=indexT({p[t[0]],p[t[1]],p[t[2]]});}maps.push_back(m);}while(next_permutation(p.begin(),p.end()));int reps=0;U totalNodes=0;while(!pool.empty()){I x=*min_element(pool.begin(),pool.end());V ids;tri.clear();for(int i=0;i<s;i++)tri.push_back({9,2*i,2*i+1});for(int i=0;i<84;i++)if(x&(I(1)<<i)){ids.push_back(i);tri.push_back(ts[i]);}for(auto &m:maps){I y=0;for(int i:ids)y|=I(1)<<m[i];pool.erase(y);}raw.clear();for(int i=0;i<11;i++)raw.push_back({i});nodes=0;if(run()){cerr<<"unexpected leaf\n";return 1;}totalNodes+=nodes;++reps;}cout<<"s="<<s<<" labeled="<<count1<<" reps="<<reps<<" nodes="<<totalNodes<<" leaves=0\n";}}
```

```text
s=1 labeled=24360 reps=5 nodes=28840 leaves=0
s=2 labeled=78240 reps=93 nodes=93029 leaves=0
```

## Anhang B — Systematische Doppelgeradensuche für n=11,12,13

**hergeleitet (Prosa)** — Vollständiges Skript `double.cpp`, gleiche lokale DSU-Prüfung mit expliziter Rohgruppenstruktur. Übersetzen mit `g++ -O3 -std=c++17 double.cpp -o double`. Ausführen: `./double 11`, `./double 12`, `./double 13`. Die interne Fünfsekundengrenze und die tatsächlich erreichten Teilzweige werden ausgegeben; ein Zeitlimit zählt nicht als Ausschluss.

```cpp
#include<bits/stdc++.h>
using namespace std;using U=uint64_t;using V=vector<int>;using T=array<int,3>;using B=array<int,2>;mt19937 R(20261206);int n,d2,Smin=5;vector<T>tri;vector<V>at,raw;V rid,ord;vector<int>unions;int mate[11];vector<pair<B,B>>neq;vector<vector<V>>chosen;U nodes;struct DS{array<int,33> p;DS(){iota(p.begin(),p.end(),0);}int root(int x)const{while(p[x]!=x)x=p[x];return x;}void join(int a,int b){p[root(a)]=root(b);}};B pp(int w,int p){B b;int j=0;for(int k=0;k<3;k++)if(tri[w][k]!=p)b[j++]=3*w+k;return b;}bool eq(DS const&d,B a,B b){int x=d.root(a[0]),y=d.root(a[1]),z=d.root(b[0]),t=d.root(b[1]);return (x==z&&y==t)||(x==t&&y==z);}bool good(DS const&d){for(int w=0;w<11;w++)for(int k=0;k<3;k++)for(int j=0;j<k;j++)if(d.root(3*w+k)==d.root(3*w+j))return false;for(auto [a,b]:neq)if(eq(d,a,b))return false;return true;}bool pairOK(int a,int b){if(rid[a]==rid[b]||mate[a]>=0||mate[b]>=0)return false;int mask=unions[rid[a]]|unions[rid[b]]; // h class is on its two raw lines; if a third double line meets either at marked regular point, forbidden
 for(int i=0;i<(int)raw.size();i++)if(raw[i].size()==2&&i!=rid[a]&&i!=rid[b]&&(unions[i]&mask))return false;return true;}
bool step(int z,DS d,int ns);bool orient(int z,DS d,int ns,vector<V>const&g,int i,int j){if(i==(int)g.size())return step(z+1,d,ns);if(j==(int)g[i].size())return orient(z,d,ns,g,i+1,1);B a=pp(g[i][0],ord[z]),b=pp(g[i][j],ord[z]);for(int f=0;f<2;f++){DS e=d;e.join(a[0],b[f]);e.join(a[1],b[1-f]);if(good(e)&&orient(z,e,ns,g,i,j+1))return true;}return false;}
bool opt(int z,DS d,int ns,vector<V>g,bool scalar){V paired;for(auto &v:g)if(!scalar&&v.size()==2){if(!pairOK(v[0],v[1])){for(int w:paired)mate[w]=-1;return false;}mate[v[0]]=v[1];mate[v[1]]=v[0];paired.insert(paired.end(),v.begin(),v.end());}if(g.size()==2)neq.push_back({pp(g[0][0],ord[z]),pp(g[1][0],ord[z])});chosen[z]=g;bool ans=good(d)&&orient(z,d,ns+scalar,g,0,1);if(g.size()==2)neq.pop_back();for(int w:paired)mate[w]=-1;return ans;}
bool step(int z,DS d,int ns){++nodes;if(ns+count_if(ord.begin()+z,ord.end(),[](int p){return p<d2;})<5)return false;if(z==n){ // ensure scalar groups span >=2 h classes (h pair same cannot be forced twice)
 for(int i=0;i<n;i++)if(ord[i]<d2&&chosen[i].size()==1&&chosen[i][0].size()==2){auto v=chosen[i][0];if(mate[v[0]]==v[1])return false;}
 cout<<"LEAF n="<<n<<" scalar="<<ns<<" nodes="<<nodes<<"\n";for(int w=0;w<11;w++){cout<<w<<" L"<<rid[w]<<" :";for(int k=0;k<3;k++)cout<<" "<<tri[w][k]<<":"<<d.root(3*w+k);cout<<" mate="<<mate[w]<<"\n";}for(int i=0;i<n;i++){cout<<"P "<<ord[i]<<":";for(auto &v:chosen[i]){cout<<" [";for(int w:v)cout<<w<<",";cout<<"]";}cout<<"\n";}return true;}int p=ord[z];V a=at[p];if(p>=d2)return opt(z,d,ns,{a},false);if(opt(z,d,ns,{a},true))return true;for(int m=1;m<(1<<(int)a.size())-1;m+=2){V b,c;for(int k=0;k<(int)a.size();k++)((m>>k&1)?b:c).push_back(a[k]);if(b.size()<=2&&c.size()<=2&&opt(z,d,ns,{b,c},false))return true;}return false;}
bool validate(){at.assign(n,{});unions.assign(raw.size(),0);rid.assign(11,-1);for(int i=0;i<(int)raw.size();i++){for(int w:raw[i]){rid[w]=i;int t=0;for(int p:tri[w]){t|=1<<p;at[p].push_back(w);}if(__builtin_popcount(t)!=3)return false;unions[i]|=t;}if(raw[i].size()==2){auto a=tri[raw[i][0]],b=tri[raw[i][1]];for(int p=0;p<n;p++){bool x=find(a.begin(),a.end(),p)!=a.end(),y=find(b.begin(),b.end(),p)!=b.end();if((x&&y&&p>=d2)||(x!=y&&p<d2))return false;}}}for(int p=0;p<n;p++){int d=p<d2?2:1;if(at[p].size()<d||at[p].size()>2*d)return false;int e=0;for(int i=0;i<(int)raw.size();i++)if(unions[i]>>p&1)e+=raw[i].size();if(e>4)return false;}for(int i=0;i<(int)raw.size();i++)for(int j=0;j<i;j++)if(__builtin_popcount(unions[i]&unions[j])>1)return false;for(int i=0;i<(int)raw.size();i++)if(raw[i].size()==2){int e=0;for(int j=0;j<(int)raw.size();j++)if(i!=j&&(unions[i]&unions[j]))e+=raw[j].size();if(e>3)return false;}for(int j=0;j<(int)raw.size();j++){int m=0;for(int i=0;i<(int)raw.size();i++)if(i!=j&&raw[i].size()==2&&(unions[i]&unions[j]))m++;if(m>1)return false;}return true;}
bool run(){if(!validate())return false;ord.resize(n);iota(ord.begin(),ord.end(),0);stable_sort(ord.begin(),ord.end(),[](int p,int q){if((p<d2)!=(q<d2))return p>=d2;return at[p].size()>at[q].size();});chosen.resize(n);fill(mate,mate+11,-1);neq.clear();return step(0,DS{},0);}

int c,F,m,nt,kTouch,capdeg[14],deg[14],bits[14][14];vector<B> ppairs;vector<T> outs;vector<int> outmap,inside,attach;U outerCount,testCount,nodeCount;bool halted,hit;chrono::steady_clock::time_point deadline;
U em(int a,int b){return 1ULL<<bits[a][b];}U tmask(T t){return em(t[0],t[1])|em(t[0],t[2])|em(t[1],t[2]);}
void assemble(int j){if(halted||hit)return;if(j==kTouch){++testCount;tri.clear();raw.clear();T a,b;for(int z=0;z<c;z++)a[z]=b[z]=z;for(int z=c;z<3;z++){a[z]=d2+z-c;b[z]=d2+(3-c)+z-c;}tri={a,b};raw={{0,1}};for(int i=0;i<kTouch;i++){auto e=ppairs[i];raw.push_back({(int)tri.size()});tri.push_back({attach[i],outmap[e[0]],outmap[e[1]]});}for(T t:outs){raw.push_back({(int)tri.size()});tri.push_back({outmap[t[0]],outmap[t[1]],outmap[t[2]]});}U old=nodes;nodes=0;hit=run();nodeCount+=nodes;nodes=old;if((testCount&255)==0&&chrono::steady_clock::now()>=deadline)halted=true;return;}for(int p:inside){bool ok=true;int count=0;for(int i=0;i<j;i++)if(attach[i]==p){++count;for(int a:ppairs[i])for(int b:ppairs[j])if(a==b)ok=false;}if(count>=(p<d2?2:1)||!ok)continue;attach.push_back(p);assemble(j+1);attach.pop_back();if(halted||hit)return;}}
void rec(int p,U used,int j);
void pick(int p,U used,int j,int a,int k){if(halted||hit)return;if(k==0){rec(p+1,used,j);return;}for(int i=a;i<m;i++)if(deg[i]<capdeg[i])for(int q=i+1;q<m;q++)if(deg[q]<capdeg[q]){T t={p,i,q};U mask=tmask(t);if(mask&used)continue;for(int z:t)++deg[z];outs.push_back(t);pick(p,used|mask,j+1,i+1,k-1);outs.pop_back();for(int z:t)--deg[z];if(halted||hit)return;}}
void rec(int p,U used,int j){if(halted||hit||j>nt)return;if(p==m){if(j==nt){++outerCount;attach.clear();assemble(0);}return;}int lo=0,hi=0,fp=0;for(int i=p;i<m;i++){int av=0;for(int q=p;q<m;q++)if(q!=i&&!(used&em(i,q)))++av;int cap=min(capdeg[i]-deg[i],av/2),need=max({0,capdeg[i]/2-deg[i],capdeg[i]-(kTouch-1)-deg[i]});if(cap<need)return;lo+=need;hi+=cap;fp+=av;}if(3*(nt-j)<lo||3*(nt-j)>hi||6*(nt-j)>fp)return;for(int k=max({0,capdeg[p]/2-deg[p],capdeg[p]-(kTouch-1)-deg[p]});k<=min({capdeg[p]-deg[p],(m-1-p)/2,nt-j});k++){pick(p,used,j,p+1,k);if(halted||hit)return;}}
vector<B> canonical(vector<B> edges){V f,o;for(auto e:edges)for(int p:e)(p<F?f:o).push_back(p);sort(f.begin(),f.end());f.erase(unique(f.begin(),f.end()),f.end());sort(o.begin(),o.end());o.erase(unique(o.begin(),o.end()),o.end());vector<B> best;do{do{int mp[14];for(int i=0;i<(int)f.size();i++)mp[f[i]]=i;for(int i=0;i<(int)o.size();i++)mp[o[i]]=F+i;vector<B> v;for(auto e:edges){B a={mp[e[0]],mp[e[1]]};sort(a.begin(),a.end());v.push_back(a);}sort(v.begin(),v.end());if(best.empty()||v<best)best=v;}while(next_permutation(o.begin(),o.end()));}while(next_permutation(f.begin(),f.end()));return best;}
void pgen(int i,int left,vector<B>const&all,vector<B>&cur,set<vector<B>>&reps){if(left==0){reps.insert(canonical(cur));return;}for(int j=i;j<=(int)all.size()-left;j++){cur.push_back(all[j]);pgen(j+1,left-1,all,cur,reps);cur.pop_back();}}
int main(int argc,char**argv){n=stoi(argv[1]);d2=19-n;for(c=max(0,14-n);c<=3;c++){if(2*(3-c)>2*n-19)continue;F=d2-c;m=n-6+c;inside.clear();outmap.clear();for(int p=0;p<n;p++){bool in=p<c||(p>=d2&&p<d2+6-2*c);(in?inside:outmap).push_back(p);}for(int i=0;i<m;i++)capdeg[i]=(i<F?4:2);vector<B> all;int b=0;for(int i=0;i<m;i++)for(int j=i+1;j<m;j++){bits[i][j]=bits[j][i]=b++;all.push_back({i,j});}for(kTouch=1;kTouch<=3;kTouch++){nt=9-kTouch;set<vector<B>> reps;vector<B> cur;pgen(0,kTouch,all,cur,reps);outerCount=testCount=nodeCount=0;hit=halted=false;deadline=chrono::steady_clock::now()+chrono::seconds(5);int seen=0;for(auto p:reps){if(hit||halted)break;++seen;ppairs=p;fill(deg,deg+m,0);U used=0;for(auto e:p){++deg[e[0]];++deg[e[1]];used|=em(e[0],e[1]);}bool ok=true;for(int i=0;i<m;i++)if(deg[i]>capdeg[i])ok=false;if(ok){outs.clear();rec(0,used,0);}if(chrono::steady_clock::now()>=deadline&&!hit)halted=true;}cout<<"n="<<n<<" c="<<c<<" k="<<kTouch<<" pair_reps="<<reps.size()<<" visited="<<seen<<" outside="<<outerCount<<" assembled="<<testCount<<" local_nodes="<<nodeCount<<" result="<<(hit?"leaf":halted?"TIME LIMIT":"empty")<<"\n"<<flush;}}}
```

**hergeleitet (Prosa)** — Rohausgabe `./double 11`.

```text
n=11 c=3 k=1 pair_reps=3 visited=3 outside=0 assembled=0 local_nodes=0 result=empty
n=11 c=3 k=2 pair_reps=11 visited=11 outside=0 assembled=0 local_nodes=0 result=empty
n=11 c=3 k=3 pair_reps=39 visited=39 outside=304 assembled=3744 local_nodes=1551120 result=empty
```

**hergeleitet (Prosa)** — Rohausgabe `./double 12`.

```text
n=12 c=2 k=1 pair_reps=3 visited=3 outside=0 assembled=0 local_nodes=0 result=empty
n=12 c=2 k=2 pair_reps=11 visited=11 outside=0 assembled=0 local_nodes=0 result=empty
n=12 c=2 k=3 pair_reps=39 visited=39 outside=304 assembled=9216 local_nodes=2245024 result=empty
n=12 c=3 k=1 pair_reps=3 visited=3 outside=0 assembled=0 local_nodes=0 result=empty
n=12 c=3 k=2 pair_reps=12 visited=12 outside=6648 assembled=53136 local_nodes=368784 result=empty
n=12 c=3 k=3 pair_reps=46 visited=46 outside=84538 assembled=966348 local_nodes=3035292 result=empty
```

**hergeleitet (Prosa)** — Rohausgabe `./double 13`.

```text
n=13 c=1 k=1 pair_reps=3 visited=3 outside=0 assembled=0 local_nodes=0 result=empty
n=13 c=1 k=2 pair_reps=11 visited=11 outside=0 assembled=0 local_nodes=0 result=empty
n=13 c=1 k=3 pair_reps=39 visited=39 outside=304 assembled=19520 local_nodes=2427456 result=empty
n=13 c=2 k=1 pair_reps=3 visited=3 outside=0 assembled=0 local_nodes=0 result=empty
n=13 c=2 k=2 pair_reps=12 visited=12 outside=6648 assembled=88608 local_nodes=1351104 result=empty
n=13 c=2 k=3 pair_reps=46 visited=5 outside=54335 assembled=1428736 local_nodes=25171860 result=TIME LIMIT
n=13 c=3 k=1 pair_reps=3 visited=3 outside=36360 assembled=109080 local_nodes=734184 result=empty
n=13 c=3 k=2 pair_reps=11 visited=3 outside=533816 assembled=3471616 local_nodes=15330160 result=TIME LIMIT
n=13 c=3 k=3 pair_reps=40 visited=2 outside=618496 assembled=3710976 local_nodes=12719112 result=TIME LIMIT
```

## Anhang C — Vollständige Blattdaten, Verifikation und Z7-Peeling

**hergeleitet (Prosa)** — Vollständiger Python-3-Verifikator `verify.py` (nur Standardbibliothek). Die n=11-Ausgangsnummerierung hat eine Lücke, die der Code vor Ausgabe durch typentreue Umbenennung schließt. Die resultierenden Nummern sind die in §4 angegebenen. Ausführung: `python3 verify.py`. Alle vier vorgegebenen Blätter werden überprüft, nicht durch eine geometrische Feldstichprobe getestet.

```python
from collections import Counter, defaultdict
from itertools import combinations
# Rows: position in row is global slope 0,1,2, except n=14 (explicit).
base11=[(0,4,8),(0,5,9),(0,6,10),(0,7,11),(1,4,9),(1,5,10),(1,6,11),(1,7,8),(2,4,10),(2,5,11),(3,5,8)]
base11=[tuple(3 if p==6 else p for p in t) for t in base11]
base12=[(0,4,8),(0,5,9),(0,6,10),(0,7,11),(1,4,9),(1,5,10),(1,6,11),(1,7,8),(2,4,10),(2,5,11),(3,4,11)]
base13=[(0,4,8),(0,5,9),(0,6,10),(0,7,11),(1,4,9),(1,5,10),(1,6,11),(1,7,12),(2,4,10),(2,5,11),(3,4,11)]
rows14=[[(0,21),(2,28),(5,23)],[(1,21),(2,28),(6,23)],[(0,30),(3,28),(7,23)],[(1,30),(3,28),(8,23)],[(2,30),(3,21),(10,23)],[(0,21),(4,28),(6,23)],[(1,21),(4,28),(5,23)],[(3,21),(4,30),(9,23)],[(0,30),(11,28),(8,23)],[(1,30),(12,28),(7,23)],[(2,30),(13,21),(9,23)]]
W={11:([list(zip(t,range(3))) for t in base11],{2,7,9}),12:([list(zip(t,range(3))) for t in base12],{2,3,6,7,9}),13:([list(zip(t,range(3))) for t in base13],{2,3,6,7,8,9,12}),14:(rows14,set(range(5,14)))}
for n,(rows,ones) in W.items():
    points=sorted({p for t in rows for p,b in t}); ren={p:i for i,p in enumerate(points)}
    rows=[[(ren[p],b) for p,b in t] for t in rows]; ones={ren[p] for p in ones}
    assert len(rows)==11 and len(points)==n and len(ones)==2*n-19
    assert all(len({p for p,b in t})==len({b for p,b in t})==3 for t in rows)
    assert all(len({p for p,b in t}&{p for p,b in u})<=1 for t,u in combinations(rows,2))
    at=defaultdict(lambda:defaultdict(list))
    for w,t in enumerate(rows):
        for p,b in t: at[p][tuple(sorted(c for q,c in t if q!=p))].append(w)
    pairs=[]; scalar=0; mult=Counter(); local={}
    for p,G in sorted(at.items()):
        d=1 if p in ones else 2; e=sum(map(len,G.values()))
        assert d<=e<=2*d and 1<=len(G)<=d
        scalar+=d==2 and len(G)==1
        groups=[]
        for root,ws in sorted(G.items()):
            dg=d if len(G)==1 else 1
            if dg==1:
                assert len(ws)<=2
                if len(ws)==2:pairs.append(tuple(ws))
            for b in root:mult[b]+=dg
            groups.append((root,tuple(ws),dg))
        local[p]=(d,groups)
    assert len(set(w for pair in pairs for w in pair))==2*len(pairs)
    h=list(range(11))
    for a,b in pairs:h[b]=h[a]
    for d,groups in local.values():
        for root,ws,dg in groups:assert len({h[w] for w in ws})>=dg and (dg>1 or len({h[w] for w in ws})==1)
    assert sum(mult.values())==38
    print(f'n={n} ones={sorted(ones)} scalar={scalar} pairs={sorted(pairs)} m={dict(sorted(mult.items()))}')
    for w,t in enumerate(rows):print(f'  w={w} slots={t} h={h[w]}')
    for p,(d,groups) in local.items():print(f'  P={p} d={d} groups={groups}')
    # Z7 support peeling. Each group consists of distinct eigen-directions or one fixed direction.
    active=set(range(11)); log=[]
    while True:
        kill=set()
        for d,groups in local.values():
            for root,ws,dg in groups:
                z=[w for w in ws if w in active]; by=defaultdict(list)
                for w in z:by[h[w]].append(w)
                if len(by)<=dg:
                    kill.update(v[0] for v in by.values() if len(v)==1)
        if not kill:break
        log.append(sorted(kill));active-=kill
    print('  Z7 peel rounds=',log,'remaining=',sorted(active))
```

**hergeleitet (Prosa)** — Vollständige Rohausgabe.

```text
n=11 ones=[2, 6, 8] scalar=7 pairs=[(1, 4), (2, 6), (3, 7), (8, 9)] m={0: 13, 1: 13, 2: 12}
  w=0 slots=[(0, 0), (4, 1), (7, 2)] h=0
  w=1 slots=[(0, 0), (5, 1), (8, 2)] h=1
  w=2 slots=[(0, 0), (3, 1), (9, 2)] h=2
  w=3 slots=[(0, 0), (6, 1), (10, 2)] h=3
  w=4 slots=[(1, 0), (4, 1), (8, 2)] h=1
  w=5 slots=[(1, 0), (5, 1), (9, 2)] h=5
  w=6 slots=[(1, 0), (3, 1), (10, 2)] h=2
  w=7 slots=[(1, 0), (6, 1), (7, 2)] h=3
  w=8 slots=[(2, 0), (4, 1), (9, 2)] h=8
  w=9 slots=[(2, 0), (5, 1), (10, 2)] h=8
  w=10 slots=[(3, 0), (5, 1), (7, 2)] h=10
  P=0 d=2 groups=[((1, 2), (0, 1, 2, 3), 2)]
  P=1 d=2 groups=[((1, 2), (4, 5, 6, 7), 2)]
  P=2 d=1 groups=[((1, 2), (8, 9), 1)]
  P=3 d=2 groups=[((0, 2), (2, 6), 1), ((1, 2), (10,), 1)]
  P=4 d=2 groups=[((0, 2), (0, 4, 8), 2)]
  P=5 d=2 groups=[((0, 2), (1, 5, 9, 10), 2)]
  P=6 d=1 groups=[((0, 2), (3, 7), 1)]
  P=7 d=2 groups=[((0, 1), (0, 7, 10), 2)]
  P=8 d=1 groups=[((0, 1), (1, 4), 1)]
  P=9 d=2 groups=[((0, 1), (2, 5, 8), 2)]
  P=10 d=2 groups=[((0, 1), (3, 6, 9), 2)]
  Z7 peel rounds= [[10], [0, 7], [3, 4, 8], [1, 2, 5, 6, 9]] remaining= []
n=12 ones=[2, 3, 6, 7, 9] scalar=7 pairs=[(1, 4), (2, 6), (3, 7), (8, 9)] m={0: 13, 1: 13, 2: 12}
  w=0 slots=[(0, 0), (4, 1), (8, 2)] h=0
  w=1 slots=[(0, 0), (5, 1), (9, 2)] h=1
  w=2 slots=[(0, 0), (6, 1), (10, 2)] h=2
  w=3 slots=[(0, 0), (7, 1), (11, 2)] h=3
  w=4 slots=[(1, 0), (4, 1), (9, 2)] h=1
  w=5 slots=[(1, 0), (5, 1), (10, 2)] h=5
  w=6 slots=[(1, 0), (6, 1), (11, 2)] h=2
  w=7 slots=[(1, 0), (7, 1), (8, 2)] h=3
  w=8 slots=[(2, 0), (4, 1), (10, 2)] h=8
  w=9 slots=[(2, 0), (5, 1), (11, 2)] h=8
  w=10 slots=[(3, 0), (4, 1), (11, 2)] h=10
  P=0 d=2 groups=[((1, 2), (0, 1, 2, 3), 2)]
  P=1 d=2 groups=[((1, 2), (4, 5, 6, 7), 2)]
  P=2 d=1 groups=[((1, 2), (8, 9), 1)]
  P=3 d=1 groups=[((1, 2), (10,), 1)]
  P=4 d=2 groups=[((0, 2), (0, 4, 8, 10), 2)]
  P=5 d=2 groups=[((0, 2), (1, 5, 9), 2)]
  P=6 d=1 groups=[((0, 2), (2, 6), 1)]
  P=7 d=1 groups=[((0, 2), (3, 7), 1)]
  P=8 d=2 groups=[((0, 1), (0, 7), 2)]
  P=9 d=1 groups=[((0, 1), (1, 4), 1)]
  P=10 d=2 groups=[((0, 1), (2, 5, 8), 2)]
  P=11 d=2 groups=[((0, 1), (3, 6, 9, 10), 2)]
  Z7 peel rounds= [[0, 7, 10], [3, 4, 8], [1, 2, 5, 6, 9]] remaining= []
n=13 ones=[2, 3, 6, 7, 8, 9, 12] scalar=6 pairs=[(1, 4), (2, 6), (3, 7), (8, 9)] m={0: 13, 1: 13, 2: 12}
  w=0 slots=[(0, 0), (4, 1), (8, 2)] h=0
  w=1 slots=[(0, 0), (5, 1), (9, 2)] h=1
  w=2 slots=[(0, 0), (6, 1), (10, 2)] h=2
  w=3 slots=[(0, 0), (7, 1), (11, 2)] h=3
  w=4 slots=[(1, 0), (4, 1), (9, 2)] h=1
  w=5 slots=[(1, 0), (5, 1), (10, 2)] h=5
  w=6 slots=[(1, 0), (6, 1), (11, 2)] h=2
  w=7 slots=[(1, 0), (7, 1), (12, 2)] h=3
  w=8 slots=[(2, 0), (4, 1), (10, 2)] h=8
  w=9 slots=[(2, 0), (5, 1), (11, 2)] h=8
  w=10 slots=[(3, 0), (4, 1), (11, 2)] h=10
  P=0 d=2 groups=[((1, 2), (0, 1, 2, 3), 2)]
  P=1 d=2 groups=[((1, 2), (4, 5, 6, 7), 2)]
  P=2 d=1 groups=[((1, 2), (8, 9), 1)]
  P=3 d=1 groups=[((1, 2), (10,), 1)]
  P=4 d=2 groups=[((0, 2), (0, 4, 8, 10), 2)]
  P=5 d=2 groups=[((0, 2), (1, 5, 9), 2)]
  P=6 d=1 groups=[((0, 2), (2, 6), 1)]
  P=7 d=1 groups=[((0, 2), (3, 7), 1)]
  P=8 d=1 groups=[((0, 1), (0,), 1)]
  P=9 d=1 groups=[((0, 1), (1, 4), 1)]
  P=10 d=2 groups=[((0, 1), (2, 5, 8), 2)]
  P=11 d=2 groups=[((0, 1), (3, 6, 9, 10), 2)]
  P=12 d=1 groups=[((0, 1), (7,), 1)]
  Z7 peel rounds= [[0, 7, 10], [3, 4, 8], [1, 2, 5, 6, 9]] remaining= []
n=14 ones=[5, 6, 7, 8, 9, 10, 11, 12, 13] scalar=5 pairs=[(0, 6), (1, 5), (2, 9), (3, 8), (7, 10)] m={21: 8, 23: 13, 28: 8, 30: 9}
  w=0 slots=[(0, 21), (2, 28), (5, 23)] h=0
  w=1 slots=[(1, 21), (2, 28), (6, 23)] h=1
  w=2 slots=[(0, 30), (3, 28), (7, 23)] h=2
  w=3 slots=[(1, 30), (3, 28), (8, 23)] h=3
  w=4 slots=[(2, 30), (3, 21), (10, 23)] h=4
  w=5 slots=[(0, 21), (4, 28), (6, 23)] h=1
  w=6 slots=[(1, 21), (4, 28), (5, 23)] h=0
  w=7 slots=[(3, 21), (4, 30), (9, 23)] h=7
  w=8 slots=[(0, 30), (11, 28), (8, 23)] h=3
  w=9 slots=[(1, 30), (12, 28), (7, 23)] h=2
  w=10 slots=[(2, 30), (13, 21), (9, 23)] h=7
  P=0 d=2 groups=[((23, 28), (0, 2, 5, 8), 2)]
  P=1 d=2 groups=[((23, 28), (1, 3, 6, 9), 2)]
  P=2 d=2 groups=[((21, 23), (0, 1, 4, 10), 2)]
  P=3 d=2 groups=[((23, 30), (2, 3, 4, 7), 2)]
  P=4 d=2 groups=[((21, 23), (5, 6, 7), 2)]
  P=5 d=1 groups=[((21, 28), (0, 6), 1)]
  P=6 d=1 groups=[((21, 28), (1, 5), 1)]
  P=7 d=1 groups=[((28, 30), (2, 9), 1)]
  P=8 d=1 groups=[((28, 30), (3, 8), 1)]
  P=9 d=1 groups=[((21, 30), (7, 10), 1)]
  P=10 d=1 groups=[((21, 30), (4,), 1)]
  P=11 d=1 groups=[((23, 30), (8,), 1)]
  P=12 d=1 groups=[((23, 30), (9,), 1)]
  P=13 d=1 groups=[((23, 30), (10,), 1)]
  Z7 peel rounds= [[4, 8, 9, 10], [0, 1, 2, 3, 7], [5, 6]] remaining= []
```

## Anhang D — Spezialenumeration n=14, mit Doppelgeraden

**hergeleitet (Prosa)** — Vollständiges C++-Skript `n14.cpp`; Übersetzen mit `g++ -O3 -std=c++17 n14.cpp -o n14`; `./n14` sucht je Gradprofil bis zum ersten Blatt oder zur vollständigen Leere. Der zweite Lauf `n14_double.cpp` ist durch die unten stehende einzige Ersetzung erzeugt und sucht nur Rohmuster mit mindestens einer doppelt belegten Geraden; alle anderen Codezeilen sind identisch.

```cpp
#include <bits/stdc++.h>
using namespace std;using U=uint64_t;using V=vector<int>;using B=array<int,2>;using T=array<int,3>;struct DS{array<int,33> p;DS(){iota(p.begin(),p.end(),0);}int root(int x)const{while(p[x]!=x)x=p[x];return x;}void join(int a,int b){p[root(a)]=root(b);}};
struct Raw{int mask,m;};vector<Raw> R;vector<int> big;int deg[5],goal[5],kneed;U pat[6],geo[6],eqleaf[6],nodes[6],matchnodes[6];int rid[11],masks[11],slot[11][3],numraw,kd;vector<int> freepos[11],at[5],order;int meet[11][11];vector<array<int,4>> pairs;bool found=false;int used=0;
bool good(DS const&d){for(int w=0;w<11;w++)for(int k=0;k<3;k++)for(int j=0;j<k;j++)if(d.root(3*w+k)==d.root(3*w+j))return false;return true;}
B pp(int w,int j){B b;int a=0;for(int k=0;k<3;k++)if(k!=j)b[a++]=3*w+k;return b;}
bool geoOK(){for(int i=0;i<numraw;i++){int ds=0,e=0;for(int j=0;j<numraw;j++)if(meet[i][j]){if(R[j].m==2)ds++;e+=R[j].m;}if(ds>1||(R[i].m==2&&e>3))return false;}for(auto x:pairs){int a=rid[x[0]],b=rid[x[1]];for(int c=0;c<numraw;c++)if(c!=a&&c!=b&&R[c].m==2&&(meet[a][c]||meet[b][c]))return false;}return true;}
void print(DS const&d){cout<<"LEAF k="<<kd<<" pairs="<<pairs.size()<<"\n";int p=5;for(auto a:pairs){slot[a[0]][a[2]]=slot[a[1]][a[3]]=p++;}for(int w=0;w<11;w++)for(int j=0;j<3;j++)if(slot[w][j]<0)slot[w][j]=p++;for(int w=0;w<11;w++){cout<<w<<" L"<<rid[w]<<":";for(int j=0;j<3;j++)cout<<" "<<slot[w][j]<<":"<<d.root(3*w+j);cout<<"\n";}for(auto a:pairs)cout<<"pair "<<a[0]<<","<<a[1]<<"\n";cout<<"n="<<p<<"\n";}
bool match(DS d,int avail,int left){++matchnodes[kd];if(left==0){print(d);return true;}if(__builtin_popcount((unsigned)avail)<2*left)return false;int a=__builtin_ctz((unsigned)avail);avail^=1<<a;for(int b=a+1;b<11;b++)if(avail>>b&1){int A=rid[a],B=rid[b];if(A==B||meet[A][B])continue;meet[A][B]=meet[B][A]=1;for(int j:freepos[a])for(int k:freepos[b]){pairs.push_back({a,b,j,k});if(geoOK()){auto x=pp(a,j),y=pp(b,k);for(int f=0;f<2;f++){DS e=d;e.join(x[0],y[f]);e.join(x[1],y[1-f]);if(good(e)&&match(e,avail^(1<<b),left-1))return true;}}pairs.pop_back();}meet[A][B]=meet[B][A]=0;}return match(d,avail,left);}
bool local(DS d,int i,int j){++nodes[kd];if(i==5){++eqleaf[kd];int avail=0;for(int w=0;w<11;w++)if(!freepos[w].empty())avail|=1<<w;return match(d,avail,kneed);}int p=order[i];if(j==(int)at[p].size())return local(d,i+1,1);int w=at[p][0],v=at[p][j],a=0,b=0;while(slot[w][a]!=p)a++;while(slot[v][b]!=p)b++;auto x=pp(w,a),y=pp(v,b);for(int f=0;f<2;f++){DS e=d;e.join(x[0],y[f]);e.join(x[1],y[1-f]);if(good(e)&&local(e,i,j+1))return true;}return false;}
void test(){if(found)return;kd=0;for(auto r:R)kd+=(r.m==2);++pat[kd];numraw=R.size();memset(meet,0,sizeof(meet));for(int i=0;i<numraw;i++)for(int j=0;j<i;j++)if(R[i].mask&R[j].mask)meet[i][j]=meet[j][i]=1;pairs.clear();if(!geoOK())return;++geo[kd];int w=0;for(int p=0;p<5;p++)at[p].clear();for(int i=0;i<numraw;i++)for(int a=0;a<R[i].m;a++,w++){rid[w]=i;masks[w]=R[i].mask;int j=0;freepos[w].clear();for(int p=0;p<5;p++)if(masks[w]>>p&1){slot[w][j++]=p;at[p].push_back(w);}while(j<3){freepos[w].push_back(j);slot[w][j++]=-1;}}assert(w==11);order={0,1,2,3,4};stable_sort(order.begin(),order.end(),[](int a,int b){return at[a].size()>at[b].size();});found=local(DS{},0,1);}
void small(int i,int rem){if(found||rem<0)return;if(i==6){if(rem==0)test();return;}int k=i<5?goal[i]-deg[i]:rem;if(k>rem||k<0)return;int mask=i<5?1<<i:0;for(int d=0;2*d<=k;d++){int s=k-2*d;for(int j=0;j<d;j++)R.push_back({mask,2});for(int j=0;j<s;j++)R.push_back({mask,1});small(i+1,rem-k);R.resize(R.size()-d-s);if(found)return;}}
void large(int i,int rem,int pm){if(found||rem<0)return;if(i==(int)big.size()){small(0,rem);return;}int m=big[i],pbits=0,b=0;for(int p=0;p<5;p++)for(int q=p+1;q<5;q++,b++)if((m>>p&1)&&(m>>q&1))pbits|=1<<b;large(i+1,rem,pm);if(pm&pbits)return;for(int k=1;k<=2;k++){bool ok=k<=rem;for(int p=0;p<5;p++)if((m>>p&1)&&deg[p]+k>goal[p])ok=false;if(!ok)continue;for(int p=0;p<5;p++)if(m>>p&1)deg[p]+=k;R.push_back({m,k});large(i+1,rem-k,pm|pbits);R.pop_back();for(int p=0;p<5;p++)if(m>>p&1)deg[p]-=k;if(found)return;}}
int main(){for(int m=0;m<32;m++)if(__builtin_popcount((unsigned)m)>=2&&__builtin_popcount((unsigned)m)<=3)big.push_back(m);for(int g:{19,20}){found=false;fill(goal,goal+5,4);goal[4]=g-16;kneed=33-g-9;memset(pat,0,sizeof(pat));memset(geo,0,sizeof(geo));memset(eqleaf,0,sizeof(eqleaf));memset(nodes,0,sizeof(nodes));memset(matchnodes,0,sizeof(matchnodes));large(0,11,0);cout<<"scalar incidences="<<g<<" result="<<(found?"leaf":"empty")<<"\n";for(int k=0;k<=5;k++)cout<<"doubles="<<k<<" raw patterns="<<pat[k]<<" geometry="<<geo[k]<<" scalar leaves="<<eqleaf[k]<<" nodes="<<nodes[k]<<" matchnodes="<<matchnodes[k]<<"\n";}}
```

**hergeleitet (Prosa)** — Vollständige Rohausgabe `./n14`.

```text
LEAF k=0 pairs=5
0 L0: 0:21 2:28 5:23
1 L1: 1:21 2:28 6:23
2 L2: 0:30 3:28 7:23
3 L3: 1:30 3:28 8:23
4 L4: 2:30 3:21 10:23
5 L5: 0:21 4:28 6:23
6 L6: 1:21 4:28 5:23
7 L7: 3:21 4:30 9:23
8 L8: 0:30 11:28 8:23
9 L9: 1:30 12:28 7:23
10 L10: 2:30 13:21 9:23
pair 0,6
pair 1,5
pair 2,9
pair 3,8
pair 7,10
n=14
scalar incidences=19 result=leaf
doubles=0 raw patterns=33 geometry=33 scalar leaves=33 nodes=49700 matchnodes=1015
doubles=1 raw patterns=738 geometry=72 scalar leaves=672 nodes=113624 matchnodes=1664
doubles=2 raw patterns=1985 geometry=6 scalar leaves=128 nodes=14314 matchnodes=384
doubles=3 raw patterns=1796 geometry=0 scalar leaves=0 nodes=0 matchnodes=0
doubles=4 raw patterns=650 geometry=0 scalar leaves=0 nodes=0 matchnodes=0
doubles=5 raw patterns=88 geometry=0 scalar leaves=0 nodes=0 matchnodes=0
scalar incidences=20 result=empty
doubles=0 raw patterns=21 geometry=21 scalar leaves=41 nodes=23687 matchnodes=949
doubles=1 raw patterns=770 geometry=0 scalar leaves=0 nodes=0 matchnodes=0
doubles=2 raw patterns=3115 geometry=0 scalar leaves=0 nodes=0 matchnodes=0
doubles=3 raw patterns=3285 geometry=0 scalar leaves=0 nodes=0 matchnodes=0
doubles=4 raw patterns=1110 geometry=0 scalar leaves=0 nodes=0 matchnodes=0
doubles=5 raw patterns=222 geometry=0 scalar leaves=0 nodes=0 matchnodes=0
```

**hergeleitet (Prosa)** — Erzeugung und Ausführung der Doppelgeradenvariante (der ursprüngliche Quelltext steht vollständig unmittelbar oben):

```sh
sed 's/++pat\[kd\];numraw/++pat[kd];if(kd==0)return;numraw/' n14.cpp > n14_double.cpp
g++ -O3 -std=c++17 n14_double.cpp -o n14_double
./n14_double
```

**hergeleitet (Prosa)** — Vollständige Rohausgabe `./n14_double`. Die Musterzählung schließt auch die gezählten, dann sofort übersprungenen Typen ohne Doppelgerade ein; deren `geometry`, `scalar leaves`, `nodes` und `matchnodes` sind in diesem Lauf folglich null.

```text
scalar incidences=19 result=empty
doubles=0 raw patterns=113 geometry=0 scalar leaves=0 nodes=0 matchnodes=0
doubles=1 raw patterns=1880 geometry=192 scalar leaves=4512 nodes=304768 matchnodes=12800
doubles=2 raw patterns=4913 geometry=36 scalar leaves=1536 nodes=77756 matchnodes=4608
doubles=3 raw patterns=4137 geometry=0 scalar leaves=0 nodes=0 matchnodes=0
doubles=4 raw patterns=1375 geometry=0 scalar leaves=0 nodes=0 matchnodes=0
doubles=5 raw patterns=187 geometry=0 scalar leaves=0 nodes=0 matchnodes=0
scalar incidences=20 result=empty
doubles=0 raw patterns=21 geometry=0 scalar leaves=0 nodes=0 matchnodes=0
doubles=1 raw patterns=770 geometry=0 scalar leaves=0 nodes=0 matchnodes=0
doubles=2 raw patterns=3115 geometry=0 scalar leaves=0 nodes=0 matchnodes=0
doubles=3 raw patterns=3285 geometry=0 scalar leaves=0 nodes=0 matchnodes=0
doubles=4 raw patterns=1110 geometry=0 scalar leaves=0 nodes=0 matchnodes=0
doubles=5 raw patterns=222 geometry=0 scalar leaves=0 nodes=0 matchnodes=0
```

## Eigenständige Schlussformulierung des Kernsatzes

**hergeleitet (Prosa)** — Gegeben seien endlich viele Punkte mit Gewichten eins oder zwei, deren Gewichtssumme 19 ist, elf indizierte Dreiermengen von Punkten, und je Dreiermenge drei verschiedene Farben, eine an jedem ihrer Punkte. An einem Punkt ist das zugehörige Farbenpaar einer Dreiermenge das Paar ihrer beiden anderen Farben. Jeder Punkt vom Gewicht d kommt in mindestens d und höchstens 2d Dreiermengen vor. Verschiedene Geradengruppen von Dreiermengen (je eine oder zwei Mengen) haben Vereinigungen mit höchstens einem gemeinsamen Punkt. Bei einer doppelten Geradengruppe markieren beide Mengen dieselben Zweierpunkte und disjunkte Einerpunkte. An einem Einerpunkt müssen alle Farbenpaare übereinstimmen. An einem Zweierpunkt dürfen entweder alle Farbenpaare übereinstimmen, oder sie zerfallen in zwei nichtleere Klassen verschiedener Farbenpaare mit je höchstens zwei Mitgliedern. Jede Zweiergruppe an einem Einerpunkt oder in einer der beiden getrennten Klassen eines Zweierpunkts erzwingt eine Paarung der betreffenden zwei Dreiermengen; diese Paarungen müssen insgesamt disjunkt sein und dürfen nicht innerhalb derselben Rohgeradengruppe liegen. Eine einheitliche Zweierpunktgruppe muss wenigstens zwei verschiedene Paarungsklassen enthalten. Doppelte Geradengruppen dürfen höchstens drei weitere Mengen in ihren markierten Punkten treffen; keine weitere Menge darf zwei doppelte Gruppen treffen, und wenn zwei doppelte Gruppen einen Punkt teilen, darf keine dritte Gruppe einen Punkt ihrer Vereinigungen treffen. Eine erzwungene Paarung auf zwei verschiedenen Geradengruppen darf keine zusätzliche dritte doppelte Geradengruppe treffen. Unter diesen Regeln gibt es höchstens eine doppelte Geradengruppe; bei n Punkten muss sie mindestens 14−n gemeinsame Zweierpunkte haben. Für n=10 ist das gesamte endliche System leer (vollständige Inzidenz- und Gleichheitsenumeration). Für n=11,12,13,14 ist es dagegen nicht leer, wie die vier vollständigen Beispiele in diesem Bericht zeigen, sogar ohne doppelte Geradengruppe und mit globalen Farbenmultiplizitäten höchstens 13, wobei jede lokale Farbenpaargruppe mit ihrer Dimension gewichtet wird. Der erhoffte partitionsunabhängige Ausschluss ist damit als kombinatorischer Satz falsch. Eine zusätzliche notwendige Bedingung für die hier untersuchte geometrische Anwendung ist ein mindestens zweidimensionaler gemeinsamer Raum von Relationen zwischen den markierenden Richtungen; mit diesem Zusatz fallen die vier konkreten Beispiele durch lokale Trägerelimination wieder weg. Ob der verstärkte Satz für alle Partitionen gilt, bleibt offen.
