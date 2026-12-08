Außerhalb der Stufen, ungeprüft, kein Status.

# Forschungsanalyse: Die offenen Fälle m = 9, 10, 11

**Übergabe an Claude — Lesestand:** [matmul-rank-n2m, main, Commit `b8df14981c6a148a577778f95264872b44921b0e`](https://github.com/Justus42/matmul-rank-n2m/commit/b8df14981c6a148a577778f95264872b44921b0e), 8. Dezember 2026, 15:02 Uhr MEZ.

**Auftrag:** Claudes Lageeinschätzung zu m = 9, 10, 11 mit dem Repository abgleichen, die gemeinsamen Problemstellen untersuchen und weiter prüfbare mathematische Ansätze entwickeln. Keine Änderung des Repositories. Diese Datei enthält die vollständige inhaltliche Forschungsanalyse einschließlich der vorgeschlagenen Folgeaufträge; die grafischen Darstellungen der Chatantwort sind in Tabellen beziehungsweise Text überführt.

Nach Durchsicht der zentralen Forschungsberichte, Gegenlesungen und neueren Erkundungen teile ich Claudes Einschätzung hinsichtlich der noch offenen Fälle. Hinsichtlich der weiteren Forschungsstrategie bin ich etwas optimistischer.

**Ich würde insbesondere die A-Familie noch nicht als drei getrennte, zunehmend unbeherrschbare Einzelprobleme behandeln.** Die vorhandenen Ergebnisse lassen sich stärker zusammenführen. Ein gemeinsames Spektralbudget, dessen Übertragung ich unten herleite, könnte insbesondere bei m = 11 einen überraschend starren Teilfall zugänglich machen.

Die zweite Forschungsrichtung betrifft die positiven Defekträume der B-, C- und E-Familien. Dort besteht eine Verbindung zur allgemeinen Steigungsschranke, sodass Fortschritte auch über die drei kleinen Formate hinaus wertvoll wären.

## 1. Aktualisierte Landkarte

**übernommen (Quelle)** — Stand der Erkundung:

| m | Charakteristik ≠ 2 | Charakteristik 2 | Ziel |
|---|---|---|---|
| 9 | Lean-Beweis in der Erkundung | Fall B in Lean ausgeschlossen, A₉ offen (nichtinzidente Kopplung) | Exakter Rang 45 über jedem Körper; höchste Priorität |
| 10 | A₁₀ offen; reguläre Dreipunkt-Familie unter den Z7-Eingängen ausgeschlossen | A₁₀, B₁₀ offen | Exakter Rang 50 über jedem Körper |
| 11 | A₁₁, E₁₁ offen | A₁₁, B₁₁, C₁₁, E₁₁ offen | Exakter Rang 55 über jedem Körper |

Die Lean-Ergebnisse der Erkundung sind ausdrücklich vom formalen Projektstatus zu unterscheiden. Stufe 15 läuft derzeit mit dem Ziel der allgemeinen Steigung 63/13; die hier untersuchten Ansätze gehören nicht zu dieser Stufe.

Quellen: [Lagebild](https://github.com/Justus42/matmul-rank-n2m/blob/b8df14981c6a148a577778f95264872b44921b0e/erkundung/lage-n2m.md), [STATUS.md](https://github.com/Justus42/matmul-rank-n2m/blob/b8df14981c6a148a577778f95264872b44921b0e/STATUS.md), [Fables Querschnitt](https://github.com/Justus42/matmul-rank-n2m/blob/b8df14981c6a148a577778f95264872b44921b0e/erkundung/char2-allgemein/claude/fable-querschnitt-9-11.md).

### Die eigentliche Struktur der offenen Probleme

| Familie | Split-Flattening-Überschuss $\Delta_A$ | Zentrales Hindernis |
|---|---:|---|
| A₉ | 0 | Eindimensionaler Nichtinzidenzraum |
| A₁₀ | 0 | Ergänzungskanal, globale Blockkopplung |
| A₁₁ | 0 | Zwei Ergänzungskanäle, inverse Rangprobleme |
| B₁₀, B₁₁ | 3–4 | Abhängigkeiten auf der γ-Seite |
| E₁₁ | 2–4 | Gram-Defekt ohne Lift auf W |
| C₁₁ | 3–8 | Größerer Defekt, schwächere Sättigung |

Gemeinsames Hindernis: Verlust einer exakten Kopplung. Zwei verwandte Forschungsrichtungen:

- A-Familie: β-seitiger Defekt D; Spektralbudget, Inzidenz und globale Relationsräume.
- B-, C-, E-Familien: γ-seitiger Defekt U; Gram-Paarraum, Ratio-Invarianz und Rückkehrketten.

Dies ist keine behauptete Symmetrie oder mathematische Äquivalenz der beiden Defekträume.

## 2. Warum ich nicht auf die Million Zahlentypen setzen würde

Die jüngste Entwicklung bei A₁₀ ist hierfür ausgesprochen lehrreich.

In der ursprünglichen Dreipunkt-Untersuchung existierten abstrakte kombinatorische Modelle für 11 bis 14 reguläre Punkte, welche sämtliche zunächst verwendeten lokalen Bedingungen erfüllten. Eine bloße Verschärfung der lokalen Zählung hätte diese Modelle nicht beseitigt.

Erst die Berücksichtigung eines **gemeinsamen mindestens zweidimensionalen Relationsraums (Z7)** ermöglichte den Ausschluss einer ganzen Familie durch Projektion auf ein wesentlich kleineres notwendiges Modell.

Opus hat die Programme nachgerechnet, ein unabhängiges Aufzählprogramm erstellt und das Ergebnis bestätigt.

Quellen: [Z7-Kernausschluss](https://github.com/Justus42/matmul-rank-n2m/blob/b8df14981c6a148a577778f95264872b44921b0e/erkundung/char2-allgemein/chatgpt-a10-z7-kern.md), [unabhängige Gegenlesung durch Opus](https://github.com/Justus42/matmul-rank-n2m/blob/b8df14981c6a148a577778f95264872b44921b0e/erkundung/char2-allgemein/claude/opus-gegenlesung-a10-z7.md).

Daraus würde ich eine allgemeine Forschungsregel ableiten: Nicht primär die noch möglichen Zahlentypen klassifizieren, sondern die **globalen Relationsräume, die jeder dieser Typen gleichzeitig realisieren müsste**.

## 3. Neue Herleitung: ein charakteristikfreies Spektralbudget für die gesamte A-Familie

Das ist das konkreteste mathematische Ergebnis meiner Durchsicht.

Fable hatte in seinem Querschnitt das gemeinsame Spektralbudget K3 vorgeschlagen. Die Übertragung war dort noch offen. Für A₁₀ bei Charakteristik ungleich zwei gelang sie anschließend.

Ich sehe einen Weg, diese Übertragung unter den vorhandenen Präsentationseingängen für **alle drei A-Profile und beide Charakteristiken** durchzuführen.

### 3.1 Ergebnis

Für die A-Familie bezeichne $u_\Omega$ den Rang der gepaarten rechten Ω-Zeilen, D den Nichtinzidenzraum, $m_\beta$ die Multiplizität eines Y-Eigenwerts und $\delta_\beta$ den zugehörigen Korang.

Dann sollte einheitlich gelten:

$$u_\Omega=m-1-\dim D,$$

$$\sum_\beta\delta_\beta=2m-u_\Omega,$$

$$m_\beta\geq 3\delta_\beta.$$

Der gesamte Spektralschlupf ist damit exakt bestimmt:

$$\sum_\beta(m_\beta-3\delta_\beta)=3u_\Omega-2m-2.$$

| Profil | $u_\Omega$ | $\dim D$ | Korangsumme | Gebundenes Y-Budget | Schlupf | Y gesamt |
|---|---:|---:|---:|---:|---:|---:|
| A₉ | 7 | 1 | 11 | 33 | 1 | 34 |
| A₁₀ | 8 | 1 | 12 | 36 | 2 | 38 |
| A₁₀ | 9 | 0 | 11 | 33 | 5 | 38 |
| A₁₁ | 8 | 2 | 14 | 42 | **0** | 42 |
| A₁₁ | 9 | 1 | 13 | 39 | 3 | 42 |
| A₁₁ | 10 | 0 | 12 | 36 | 6 | 42 |

**Bemerkenswert ist A₁₁ mit $u_\Omega=8$: Dieser Zweig wäre sogar stärker gesättigt als der derzeit bearbeitete A₉-Zweig.** Jede Spektralklasse müsste ihr minimales Brent-Budget exakt erreichen.

### 3.2 Herleitung des gemeinsamen Relationslemmas

Der erste Schritt besteht darin, für alle A-Profile den Richtungsabschluss

$$S^{(1)}=\{f\in S:a_1f,a_2f\in S\}=J$$

nachzuweisen.

Die gemeinsame Präsentation der A-Familie liefert bereits

$$\ker(\mathcal M_3\to C)=\mathcal P_1\mathscr R$$

mit injektiver Multiplikation der quadratischen Relationen durch Linearformen.

Ist die volle Relationsmatrix $\mathscr R(X)$ über dem rationalen Funktionenkörper spaltenunabhängig, kann der Beweis aus A₁₀ §2.1 wörtlich übertragen werden: generische Wahl von $X_0$, Reduktion modulo $X_0$, Kreuzmultiplikation und anschließende Division durch $X_0$.

Die verbleibende Frage ist folglich die rationale Unabhängigkeit der Relationsmatrix.

| Zweig | Begründung |
|---|---|
| A₉ | Eine nichtnullige Relation |
| A₁₀, L=17 | Reine Frobeniusrelation und gemischte Relation |
| A₁₀, L=18 | Zwei unabhängige Ergänzungslinearformen |
| A₁₁, L=17 | Neue Übertragung, siehe unten |
| A₁₁, L=18 | Charakteristikfreie Übertragung von C29 §2.4 |

Für A₁₁ mit L=17 ist der fehlende Fall der rationale Rang eins der beiden gemischten Ergänzungsspalten. Ihre lineare Syzygie liefert eine reine H-wertige Kubik $\kappa$. Wären die drei vollständigen Relationsspalten rational abhängig, müsste

$$\kappa(X)=f(X)\begin{pmatrix}X_0^2\\X_1^2\\X_2^2\end{pmatrix}$$

gelten.

Da die drei Koordinatenquadrate keinen gemeinsamen Faktor besitzen, wäre f eine polynomiale Linearform. Das widerspricht der Injektivität der Multiplikation in AF (6).

Für L=18 lässt sich C29 §2.4 nach meiner Lesung ebenfalls ohne Division durch zwei übertragen:

- Bei Ergänzungsrang zwei und einem gemeinsamen linearen Minorenfaktor würde eine lineare Nullsyzygie entstehen.
- Bei teilerfreien Minoren erzwingt die angenommene rationale Abhängigkeit eine polynomiale Faktorisierung $F=U\ell$. Die daraus gebildeten Ergänzungsvektoren wären auf Y getragen und erzeugten eine nichttriviale Syzygie mit verschwindendem Θ-Bild.
- Bei Ergänzungsrang eins führt der primitive gemeinsame Kreuzproduktvektor entweder auf eine verbotene lineare Syzygie, eine auf Ω verschwindende H-Kombination oder einen zu kleinen Koszulrang. Die dortige Schranke $r(r+1)/2<3r$ gilt auch in Charakteristik zwei.

Damit ist der Transferweg geschlossen, sofern die gemeinsamen AF-Eingänge wie angegeben für beide Charakteristiken gelten.

### 3.3 Vom Richtungsabschluss zum Spektralbudget

Im Blockrahmen der A-Familie definiere

$$B=(\pi_0,\pi_0T,\pi_0N),\qquad D=\ker B.$$

Die aus dem Richtungsabschluss gewonnenen Ω-Lifts erfüllen

$$Bv_\omega=(0,q_\omega,-p_\omega),$$

$$B\widehat z_\omega=(q_\omega,-p_\omega,0).$$

Aus $S^{(1)}=J$ folgt, dass die $v_\omega$ zusammen mit D den Raum $\ker\pi_0$ aufspannen. Da dieser Dimension m−1 hat, folgt die erste behauptete Gleichheit.

Für

$$M_\beta=\beta^2I-\beta T+N$$

setze

$$\mathcal K_\beta=\langle\beta v_\omega+\widehat z_\omega\rangle+D.$$

Dann gilt

$$\dim\mathcal K_\beta=m-1,\qquad \pi_0M_\beta\mathcal K_\beta=0.$$

Mit dem Eigenraum $E_\beta=\ker M_\beta$ ergibt die Schnittdimensionsrechnung

$$\dim(\mathcal K_\beta\cap E_\beta)\ge m_\beta-\delta_\beta.$$

Die gepaarten Y-Zeilen spannen wegen der Begleitmatrixbasis den ganzen 2m-dimensionalen Raum auf. Nach Quotientierung durch den Ω-Paarraum ergibt sich deshalb

$$\sum_\beta\delta_\beta\ge 2m-u_\Omega.$$

Die Gegenrichtung folgt wie bei A₉: Für jedes Funktional $\chi$ mit $\chi\pi_0M_\beta=0$ annihiliert

$$(q,p)\longmapsto\chi(\beta q+p)$$

alle Ω-Paare und alle Y-Paare anderer Eigenwerte. Die so gebildeten Funktionalräume summieren sich direkt im Annihilator des Ω-Paarraums.

Damit folgt die Gleichheit. Die ursprüngliche Brent-Identität liefert anschließend $m_\beta\ge3\delta_\beta$, ohne Charakteristikannahme.

**Status: hergeleitet (Prosa), nicht unabhängig gegengelesen.** Die Herleitung übernimmt den gemeinsamen SC/FE-Rahmen. Insbesondere die Übertragung von C29 verdient eine eigene Gegenlesung.

Quellen: [Gemeinsame A-Präsentation (AF)](https://github.com/Justus42/matmul-rank-n2m/blob/b8df14981c6a148a577778f95264872b44921b0e/erkundung/char2-allgemein/chatgpt-a-familie-9-11.md), [C29 §2.4](https://github.com/Justus42/matmul-rank-n2m/blob/b8df14981c6a148a577778f95264872b44921b0e/erkundung/steigung-150-31/quadratisch/chatgpt-29-m11-zweites-tupel.md), [A₁₀-Spektralbudget](https://github.com/Justus42/matmul-rank-n2m/blob/b8df14981c6a148a577778f95264872b44921b0e/erkundung/char2-allgemein/chatgpt-a10-ungerade.md).

## 4. Zwei zusätzliche Hebel aus dem Spektralbudget

### 4.1 Eigenwertbudget des Defektraums

Die vorherige Dimensionsrechnung kann verschärft werden.

Sei

$$e_\beta=\dim(D\cap E_\beta),\qquad \varepsilon_\beta=m_\beta-3\delta_\beta.$$

Weil $\mathcal K_\beta/D$ Dimension $u_\Omega$ hat, gilt

$$m_\beta-\delta_\beta\le u_\Omega+e_\beta.$$

Zugleich sind die Begleitmatrix-Eigenräume zu verschiedenen Eigenwerten unabhängig. Die Lifts der Räume $D\cap E_\beta$ liegen sämtlich in $D\oplus D$. Deshalb

$$\sum_\beta e_\beta\le2\dim D.$$

Zusammen:

$$\boxed{\sum_\beta\max(0,2\delta_\beta+\varepsilon_\beta-u_\Omega)\le2\dim D.}$$

Diese notwendige Bedingung koppelt die Spektralklassen über denselben Defektraum.

Bei A₁₁ mit $u_\Omega=8$ hat beispielsweise eine Klasse mit $\delta_\beta=5$ bereits zur Folge, dass

$$M_\beta D=0.$$

Existieren zwei solche Klassen mit verschiedenen Eigenwerten $\beta,\gamma$, folgt sogar

$$T|_D=(\beta+\gamma)I_D,\qquad N|_D=\beta\gamma I_D.$$

Damit wäre der zweidimensionale Defektraum unter beiden Operatoren invariant, und ihre Einschränkungen wären skalar.

Das ist eine konkrete Rückführung eines scheinbar größeren Defekts auf wesentlich einfachere Operatoren.

### 4.2 Ein Rangfilter für gesättigte Spektralklassen

Eine Klasse mit $m_\beta=3\delta_\beta$ ist nicht lediglich zahlenmäßig gesättigt. Die entsprechenden eingeschränkten Brent-Eingabeformen müssen eine Basis des $3\delta_\beta$-dimensionalen Produktraums bilden.

Schreibe diese Formen als

$$P_s\otimes\ell_s,\qquad \ell_s\in H_\beta^*.$$

Für eine beliebige Teilmenge I der Klasse ergibt sich daher die notwendige Bedingung

$$\boxed{|I|\le\dim\langle P_s:s\in I\rangle\,\dim\langle\ell_s:s\in I\rangle+\varepsilon_\beta.}$$

Begründung: Der Rang des gesamten Systems ist $3\delta_\beta$. Die ausgewählten Zeilen können höchstens den angegebenen Produktrang beitragen; jede übrige Zeile höchstens eins.

Das ist ein gemeinsamer Matroid- beziehungsweise Produktrangfilter und nicht bloß eine weitere Gesamtzählung.

Er sollte insbesondere bei Klassen mit $\delta_\beta\ge2$ eingesetzt werden. Der bisher intensiv untersuchte Dreieckstyp $\delta_\beta=1$ ist sein einfachster Spezialfall.

**Forschungsziel:** Alle Spektralprofile der A-Familie zunächst mit diesen Bedingungen reduzieren, bevor konkrete Blockgeometrien oder Koeffizienten gesucht werden.

## 5. A₉: Wo ich den nächsten Durchbruch suchen würde

A₉ ist am weitesten fortgeschritten, und sein vollständiger Abschluss hätte den unmittelbar größten Publikationswert.

| Werkzeug | Erreichtes Ergebnis |
|---|---|
| Kubische Unisolvenz | Zehn verschiedene Ω-Normalen |
| Markierungsrechnung | Vollständige Inzidenz ausgeschlossen |
| Paar-Rangtest | $u_\Omega=7$ |
| Nichtinzidenzraum | $\dim D=1$ |
| Rahmeninterpolation | Rahmenrang höchstens fünf |
| Spektralsättigung | Korangsumme elf, Schlupf eins |
| Typ-III-Normalform | Weitere Ausschlüsse im Dreierklassenprofil |
| Quartiktest | Koeffizientenrang höchstens sechs im behandelten ρ=3-Zweig |

Die letzte Bedingung erscheint mir besonders aussichtsreich.

### Ansatz A9-Q: Den Quartikrang geometrisch klassifizieren

In der Typ-III-Arbeit wurde die vektorwertige Quartik

$$F_4(n)=A_n\bigl(\operatorname{alt}(n)\otimes n^{[2]}\bigr)$$

untersucht. Für ihren Koeffizientenspann $C_4$ gilt im betrachteten Restzweig

$$\dim C_4\le6.$$

Opus hat festgestellt, dass der Raum nur von der Blockzerlegung abhängt, nicht von $T,N,\Upsilon$. Bei sämtlichen 18 zufälligen getesteten Blocksystemen hatte er Dimension acht.

Ich würde daraus einen eigenständigen geometrischen Auftrag machen: Im achtdimensionalen Raum $V_\infty$ werden Blocksysteme gesucht, bei denen mindestens zwei zusätzliche unabhängige Annihilatoren des Quartikraums auftreten.

**Konkrete Durchführung:** Man parametrisiert ausschließlich die Blockpunkte P und ihre Räume $G_P$, prüft die direkte Zerlegung der 17 Dimensionen und bildet die 15 Quartikkoeffizienten exakt. Dann untersucht man den Rangabfall auf höchstens sechs über die Annihilatoren beziehungsweise die entsprechenden Minoren.

Die unbekannten Spektralwerte, Operatoren und zehn Ω-Rahmen bleiben zunächst außen vor.

Anschließend werden gezielt die gefundenen rangarmen Geometrien mit den Bedingungen der gesättigten Dreiecke konfrontiert.

Das ist wesentlich sinnvoller als weitere zufällige Stichproben: Zufällige Systeme treffen den gesuchten determinantiellen Ausnahmeort praktisch nicht.

### Ansatz A9-S: Von Einzelklassen zur gemeinsamen Spektralbasis

Die neueren Arbeiten behandeln besonders das Profil

$$10\times(1,3)+1\times(1,4).$$

Dort wurden der skalare $\Upsilon$-Fall sowie in der anschließenden Typ-III-Arbeit die Defektränge eins und zwei ausgeschlossen, unter den jeweiligen Prosa-Eingängen.

Aber dieses Profil ist nicht die gesamte A₉-Aufgabe. Die Korangsumme elf kann sich auch auf größere Korangklassen verteilen.

Ich würde deshalb den Rangfilter aus §4.2 auf alle Spektralpartitionen anwenden und für jede davon die möglichen lokalen Blockbelegungen bestimmen.

Erfolg wäre bereits, wenn sich sämtliche übrigen Profile auf das intensiv bearbeitete Dreierklassenprofil zurückführen oder ausschließen ließen.

Quellen: [A₉-Sättigung](https://github.com/Justus42/matmul-rank-n2m/blob/b8df14981c6a148a577778f95264872b44921b0e/erkundung/char2-allgemein/claude/chatgpt-a9-saettigung.md), [Typ-III-Arbeit](https://github.com/Justus42/matmul-rank-n2m/blob/b8df14981c6a148a577778f95264872b44921b0e/erkundung/char2-allgemein/claude/chatgpt-a9-typ3.md), [Opus-Gegenlesung](https://github.com/Justus42/matmul-rank-n2m/blob/b8df14981c6a148a577778f95264872b44921b0e/erkundung/char2-allgemein/claude/opus-gegenlesung-a9-typ3.md).

## 6. A₁₀: Die Sonderfälle statt aller Zahlentypen untersuchen

Der Z7-Abschluss der regulären Dreipunkt-Familie bietet einen guten Ausgangspunkt. Die verbleibenden Möglichkeiten sind insbesondere größere Träger, Sonderpunkte, Rohgeraden durch den Basispunkt $P_*$ und die charakteristikspezifischen Präsentationen.

### Ansatz A10-Z: Ein allgemeiner Relationsraumfilter

Anstelle einer neuen vollständigen Aufzählung würde ich zunächst das lokale Z7-Prinzip abstrahieren.

Sei W der gemeinsame Relationsraum und $f_\omega\in W^*$ die Koordinatenfunktionale. Für jeden Y-Block und jede lokale Eigengruppe entstehen Bedingungen der Form

$$\sum_\omega f_\omega\otimes v_{P,\omega}=0.$$

Wichtig ist, dass die $f_\omega$ global dieselben sind. Nur die lokalen Richtungsvektoren ändern sich mit dem Block.

Im erfolgreichen Dreipunktfall genügte es, die projektiven Gleichheitsklassen dieser Funktionale und die lokalen Rangbedingungen zu betrachten.

Die nächste Frage sollte daher lauten: **Welche zusätzlichen lokalen Rangmuster entstehen an Sonderpunkten und bei Vierpunktträgern, und sind sie überhaupt mit einem gemeinsamen zweidimensionalen Relationsraum vereinbar?**

Dazu würde ich eine Tabelle der möglichen lokalen Matrizenkerne aufstellen und erst anschließend eine vollständige endliche Suche durchführen.

Für Charakteristik zwei sollte die reine Frobeniusrelation im L=17-Zweig als eigener zusätzlicher Filter eingebaut werden, statt sämtliche ungeraden Argumente unverändert zu übertragen.

### Ansatz A10-P: Den Basispunkt als Ausnahme isolieren

Die gemischte Kubik

$$\kappa=X_2F_1-X_1F_2$$

hat einen ausgezeichneten Basispunkt $P_*$. Geraden durch ihn verhalten sich anders, weil die Ergänzungslinearformen auf diesen Geraden proportional werden.

Das spricht dafür, nicht neue globale Typen für jede solche Gerade zu erzeugen, sondern alle Ausnahmen als **einen gekoppelten Basispunktsektor** zu behandeln.

Dort sollte der gemeinsame binäre 6×5-Kerntest zusammen mit dem Spektralbudget eingesetzt werden.

Ich sehe keinen Grund, vor diesen beiden Untersuchungen bereits die vollständige Million-Typen-Aufzählung aufzusetzen.

## 7. A₁₁: Zwei deutlich unterschiedliche Chancen

### 7.1 Der vollständig gesättigte Zweig

Unter dem in §3 hergeleiteten Budget besitzt A₁₁ mit $u_\Omega=8$ keinerlei Spektralschlupf.

Das ist ein guter Grund, diesen speziellen Zweig trotz der insgesamt schwierigeren Lage von m=11 frühzeitig zu bearbeiten.

Alle Y-Stellen wären Bestandteil gesättigter Spektralklassen. Der Defektraum hat Dimension zwei. Große Korangklassen unterliegen dem zusätzlichen Eigenwertbudget aus §4.1.

Ein charakteristikfreier Ausschluss dieses Zweiges wäre ein eigenständiger Fortschritt und würde zugleich zeigen, ob die A₉-Sättigungsmethoden wirklich skalierbar sind.

### 7.2 Das inverse Rangproblem der Verteilung (11,14)

Hier existiert ein erstaunlich kleines, präzises Restproblem:

$$\dim D_{\rm inv}=9+\operatorname{rk}\rho$$

für u=3, benötigt wird

$$\operatorname{rk}\rho\ge3.$$

Für u=4 trägt der Ausschluss bereits unter den dortigen Eingängen. Rang null bei u=3 wurde ausgeschlossen. Fable hat sogar eine scharfe Instanz mit Rang drei angegeben; die gewünschte Schranke hat also keine zusätzliche Reserve.

Die Kegelschnittargumente schließen zudem Lagen mit mindestens zehn Normalen auf einem glatten Kegelschnitt aus.

**Hier würde ich nicht nochmals die abstrakten Blockidentitäten von $I-N$ bearbeiten.** Fables Rang-eins-Gegenmodell zeigt, dass sie ohne die zusätzliche Multiplikationsstruktur zu schwach sind.

Aussichtsreicher erscheint mir eine Zerlegung nach dichten Stellenmengen und anschließend die Untersuchung der unzerlegbaren Reste über die koordinatenweise Multiplikation im Raum $F^{12}$.

Insbesondere sollte bei einem hypothetischen Rang-zwei-Modell der höchstens zweidimensionale gemeinsame Bildraum sämtlicher Richtungsabbildungen ausdrücklich als gemeinsame Variable festgehalten werden.

Das ist wieder das Prinzip des erfolgreichen Z7-Weges: Nicht jede Richtung einzeln behandeln, sondern die Verträglichkeit aller Richtungen mit demselben kleinen Bildraum.

Quellen: [C40 – inverse Rangabbildung](https://github.com/Justus42/matmul-rank-n2m/blob/b8df14981c6a148a577778f95264872b44921b0e/erkundung/steigung-150-31/quadratisch/chatgpt-40-m11-dinv-lesung.md), [Fables Ranguntersuchung](https://github.com/Justus42/matmul-rank-n2m/blob/b8df14981c6a148a577778f95264872b44921b0e/erkundung/fable-m11/fable-m11-rho-antwort.md), [Erweiterung des Kegelschnittarguments](https://github.com/Justus42/matmul-rank-n2m/blob/b8df14981c6a148a577778f95264872b44921b0e/erkundung/astra-lage-10/chatgpt-m11-kegelschnitt.md).

## 8. B₁₀, B₁₁, E₁₁ und C₁₁: Der gemeinsame Gram-Hebel

Diese Gruppe würde ich als zweiten größeren Forschungsstrang führen.

Besonders B₁₀ und B₁₁ sind wesentlich enger strukturiert, als ihre verbliebene Anzahl von Hilfstupeln vermuten lässt.

Der Paarraum

$$\mathcal D=\{(f,w)\in K'^2:w=b_0f\text{ auf }Y\}$$

hat Dimension $\Delta_A$. Er enthält stets $U\times U$.

Daraus ergibt sich unmittelbar:

| Zweig | Struktur des Paarraums |
|---|---|
| B₁₀/B₁₁, $\Delta_A=3$ | $U\times U$ plus eine Ergänzungsgerade |
| B₁₀/B₁₁, $\Delta_A=4$ | Exakt $U\times U$ |
| E₁₁, $\Delta_A=2$ | Höchstens zweidimensionaler Paarraum |
| C₁₁ | Größerer, bislang weniger starrer Paarraum |

### Ansatz BC-G: Gleichzeitige gerichtete Fehler statt Einzelrichtungen

Mit

$$\delta(f,w)=b_0f-w,\qquad V_\delta=\delta(\mathcal D)$$

gilt für die beiden gerichteten Fehlerpaare $d_i(h)=(u_i(h),w_i(h))$

$$\delta(d_i(h))=c_i\psi(h).$$

Somit liegen beide Paare gemeinsam im Kern der Abbildung

$$\begin{aligned}
\mathcal L:\mathcal D^2&\longrightarrow F^\Omega,\\
(d_1,d_2)&\longmapsto c_2\delta(d_1)-c_1\delta(d_2).
\end{aligned}$$

Ihre Kerndimension ist exakt

$$2\Delta_A-\dim(c_1V_\delta+c_2V_\delta).$$

Bezeichne $R_{12}$ den Rang der gemeinsamen gerichteten Fehlerabbildung auf $E=\ker\psi$. Weil die gemeinsame Abbildung zusätzlich den gesamten B-dimensionalen ψ-Raum erfasst, folgt der notwendige Test

$$\boxed{B+R_{12}+\dim(c_1V_\delta+c_2V_\delta)\le2\Delta_A.}$$

Der Unterschied zu den bisherigen Einzelrichtungsrängen liegt darin, dass $R_{12}$ sämtliche gerichteten Informationen zugleich erfasst.

Für B₁₀ und B₁₁ bei $\Delta_A=4$ gilt sogar

$$V_\delta=U+b_0U.$$

Der Test hängt damit nur noch von einem zweidimensionalen Raum U, seinen Multiplikationsbildern und den gemeinsamen gerichteten Fehlern ab.

Ich würde jetzt prüfen lassen, ob die gemischten Koszul-Identitäten eine stärkere Untergrenze für $R_{12}$ oder für den Multiplikationsrang liefern.

Die Dimensionsidentität selbst ist elementar hergeleitet. **Ob sie neue Tupel ausschließt, habe ich noch nicht berechnet.**

### Ansatz BC-3: Die einzige zusätzliche Gerade

Bei $\Delta_A=3,\ u=1$ kann man mit $U=Fk$ schreiben

$$\mathcal D=U^2\oplus F(f,w).$$

Jedes gerichtete Fehlerpaar besitzt dann die Darstellung

$$u_i(h)=a_i(h)k+b_i(h)f,$$

$$w_i(h)=d_i(h)k+b_i(h)w.$$

Daraus folgt

$$c_i\psi(h)=(b_0a_i(h)-d_i(h))k+b_i(h)(b_0f-w).$$

Die Ergänzungskoeffizienten $b_i(h)$ sind in beiden Komponenten dieselben. Genau diese Information geht verloren, wenn nur die Dimensionen der einzelnen Fehlerbilder gezählt werden.

Hier sollte die gemischte Koszul-Identität vollständig in diesen wenigen Koeffizienten ausgedrückt werden. Das könnte den bisher an ν=1 scheiternden Sättigungsweg ersetzen.

### E₁₁ und C₁₁

E₁₁ würde ich zunächst nur bei $\Delta_A=2$ untersuchen. Von 66 Hilfstupeln in Charakteristik zwei sind sechs bereits durch die Gram- und Diagonalkernargumente ausgeschlossen.

C₁₁ würde ich dagegen vorerst zurückstellen. Es ist der am wenigsten eingeengte Rest und dürfte stärker von einem allgemeinen neuen Defektlemma profitieren als von umfangreicher individueller Fallarbeit.

Quellen: [B₁₀/B₁₁-Gram-Arbeit](https://github.com/Justus42/matmul-rank-n2m/blob/b8df14981c6a148a577778f95264872b44921b0e/erkundung/char2-allgemein/chatgpt-b10-b11-deltaA-zwei-gram.md), [E₁₁-Gram-Arbeit](https://github.com/Justus42/matmul-rank-n2m/blob/b8df14981c6a148a577778f95264872b44921b0e/erkundung/char2-allgemein/chatgpt-e11-deltaA-eins-gram.md).

## 9. Verbindung zur allgemeinen Hopcroft–Kerr-Vermutung

Die beiden Forschungsstränge haben unterschiedlichen langfristigen Wert.

Die A-Familie betrifft vor allem die kleinen exakten Ränge. Sie könnte eine Methode liefern, mit der man weitere Fälle mit verschwindendem Defekt versteht.

Die Gram-Familie ist für die allgemeine Steigung potenziell noch wertvoller. Bereits Fables Querschnitt zeigte, dass die maximale γ-seitige Abhängigkeit u=2d eine entscheidende Rolle in der damaligen LP-Extremalstruktur spielte.

Ein Lemma, das diese maximale Abhängigkeit strukturell beschränkt, könnte daher über B₁₀ und B₁₁ hinausreichen.

Allerdings hat sich das Steigungs-LP inzwischen durch die Rückkehrketten weiterentwickelt. Eine mögliche neue Ungleichung müsste gegen das **aktuelle 63/13-Zertifikat** getestet werden, nicht bloß gegen die ältere Ecke bei 402/83.

Außerdem würde ich den gerade untersuchten Zwei-V-Ansatz nicht mit der widerlegten allgemeinen HH-Annahme fortsetzen. Das [rohe Brent-Gegenmodell](https://github.com/Justus42/matmul-rank-n2m/blob/b8df14981c6a148a577778f95264872b44921b0e/erkundung/char2-allgemein/claude/chatgpt-s-hh.md) zeigt sehr klar, dass Generizität allein die fehlende Kartenidentität nicht erzwingt.

Für weitere Steigungsgewinne brauchen wir also zusätzliche Informationen aus der kleinen Verfahrenslänge oder dem Defektbudget.

## 10. Welche Aufträge ich jetzt vergeben würde

**Vorgeschlagenes Forschungspaket.** Die Modellzuordnung ist ein Vorschlag. Es wurden keine Aufträge gestartet und keine Dateien im Repo verändert. Lieferform je Auftrag: Herleitung, Gegenmodell oder präzise offene Stelle; ein begrenzter Durchgang. Keine Statusänderung.

| ID | Auftrag | Modellvorschlag | Konkreter Arbeitsauftrag |
|---|---|---|---|
| A-TRANSFER | Charakteristikfreies Spektralbudget gegenlesen | Claude Opus | AF (6), C29 §2.4, Richtungsabschluss und Spektralbeweis aus §3 unabhängig prüfen. A₁₁ L=17 eigens behandeln. |
| A9-Q | Quartikrang geometrisch untersuchen | Claude Code / Fable | Den Ort dim C₄ ≤ 6 gezielt parametrisieren. Keine weiteren ungezielten Zufallstests. Blockgeometrie vor Operatoren. |
| A9-S | Alle A₉-Spektralprofile reduzieren | Astra / ChatGPT | Korangpartitionen von elf, Schlupf eins, Produktrangfilter und gemeinsames Defekteigenbudget. |
| A11-SAT | Vollständig gesättigtes A₁₁ untersuchen | Fable / Astra | Nach erfolgreicher Gegenlesung von A-TRANSFER: uΩ=8, dim D=2, alle Klassen gesättigt. |
| BC-G | Gemeinsames gerichtetes Gram-System | ChatGPT / Claude Code | R12 und Multiplikationsrang im ΔA=3/4-Zweig aus den Koszul-Identitäten ableiten. Zuerst B₁₀/B₁₁ gemeinsam. |
| A10-Z | Z7 auf Sonderfälle erweitern | Claude Code | Lokale Rangmuster für Vierpunktträger, Sonderpunkte und Basispunktsektor. Erst danach vollständige Enumeration. |

### Vorgeschlagene Ressourcenverteilung

| Forschungsstrang | Anteil des Erkundungsaufwands |
|---|---:|
| A₉ | 45 % |
| A₁₀/A₁₁ – gemeinsame Struktur | 25 % |
| B-/E-Familie und Defektlemmata | 20 % |
| Allgemeine Steigungsverbesserung | 10 % |

Dies ist keine Schätzung von Erfolgswahrscheinlichkeiten.

## 11. Gesamteinschätzung

| Forschungsziel | Einschätzung |
|---|---|
| A₉ vollständig schließen | Weiterhin sehr lohnend |
| A₁₀ vollständig schließen | Schwierig, aber strukturelle Reduktionen sind möglich |
| A₁₁ vollständig schließen | Derzeit noch weit entfernt |
| Einen ganzen A-Familien-Zweig ausschließen | Aussichtsreiches Zwischenziel |
| B₁₀/B₁₁ gemeinsam schließen | Interessanter, klar eingegrenzter Ansatz |
| Steigung weiter verbessern | Hoher Wert bei einem neuen strukturellen Lemma |
| Alle Zahlentypen vollständig enumerieren | Vorerst nachrangig |

**Mein wichtigster Vorschlag ist, jetzt von der Fallklassifikation zur Klassifikation kleiner gemeinsamer Defekt- und Relationsräume überzugehen.**

Der Erfolg bei Z7 zeigt, dass diese Strategie in unserem konkreten Problem funktionieren kann. Das gemeinsame Spektralbudget liefert einen möglichen weiteren Schritt in genau diese Richtung.

Ich würde deshalb zuerst das charakteristikfreie Spektrallemma gegenlesen lassen und parallel den Quartikrang von A₉ untersuchen. Den vollständig gesättigten A₁₁-Zweig würde ich anschließend bewusst vorziehen, anstatt m=11 insgesamt als zu weit entfernt zurückzustellen.

**Prüfgrenzen:** Ich habe die zentralen Berichte, Gegenlesungen und relevanten Abschnitte des fixierten Repository-Stands ausgewertet, aber keine vollständige Neuprüfung sämtlicher 2.518 Repository-Einträge vorgenommen. Die neuen Herleitungen wurden nicht in Lean formalisiert oder numerisch nachgerechnet. Eine vollständige Neuheitsprüfung innerhalb aller älteren Erkundungsberichte steht ebenfalls aus. Kein offener Hauptfall wird durch diesen Bericht bereits als geschlossen beansprucht.
