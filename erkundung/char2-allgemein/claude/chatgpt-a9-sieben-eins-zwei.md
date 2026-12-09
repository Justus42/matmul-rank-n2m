Außerhalb der Stufen, ungeprüft, kein Status.

# A₉ bei ρ = 3: der Fall (r,t,e) = (7,1,2)

**hergeleitet (Prosa)** — Urteil: Teilfrage 1 schließt im übernommenen Rahmen schon vor der eigentlichen Kompensation, denn zwei nichtdefekte Ausnahmegeraden lassen außerhalb ihrer Vereinigung höchstens fünf Markierungen zu, während die sieben Λ-Geraden dort mindestens sieben benötigen. Die drei Einheitsrelationen liefern zusätzlich die Deckung von mindestens |K|−1 Trägerpunkten für die Defektgerade und mindestens fünf aktive Λ-Geraden für jede der beiden Ausnahmegeraden; diese notwendigen Bedingungen werden unten getrennt hergeleitet, sind für den Widerspruch aber entbehrlich. Teilfrage 2 liefert mit demselben Kostenargument die Schranke r≤5 bei e=2, also zusätzlich den Ausschluss von (6,2,2), nicht jedoch den der beiden anderen Tripel mit r=7 oder der gesamten verbleibenden Familie.

## 0. Lesestand und Eingänge

**übernommen (Quelle)** — Repo `Justus42/matmul-rank-n2m`, Zweig `main`, Commit [`88f56944f9771756959116833fadabcbfc188b38`](https://github.com/Justus42/matmul-rank-n2m/commit/88f56944f9771756959116833fadabcbfc188b38). Lesebasis (Pfade relativ zu `erkundung/char2-allgemein/`, außer CLAUDE.md):

| Kürzel | Datei | Umfang |
|---|---|---|
| Auftrag | `claude/auftrag-chatgpt-a9-sieben-eins-zwei.md` | zuerst, ganz |
| — | `CLAUDE.md` | ganz, Repo-Wurzel |
| LR | `claude/chatgpt-a9-lambda-rho3.md` | ganz, Blob `dd41799f7914684f7c5964025c52499da0955529` |
| OL | `claude/opus-gegenlesung-a9-lambda-rho3.md` | Übersicht, §6, Blob `e2528595655e86aaf9bb3328e756a8ecf390baa6` |
| RE | `claude/chatgpt-a9-rho3-ersatz.md` | ganz, Blob `9ce2f048eaebbc63d69265be3c0533af530b54b9` |
| OR | `claude/opus-gegenlesung-a9-rho3.md` | Übersicht, §§4–5, Blob `412e16f55f8debc6183edd1acecf17003b2d25d7` |
| DQ | `chatgpt-a9-uomega7-defektgerade.md` | §§2–5, Blob `d4f2451e9edb890d0c46014a56a4eabbe23e25d6` |
| AS | `openrouter/astra-a9-rho3.md` | optional, Trägerschranken (Zeilen 16–23), Blob `f6e008541a3e47b36d4bbb5dbb197c2836c70308` |

**hergeleitet (Prosa)** — Die Abschnitte der beiden Opus-Dateien wurden anhand ihrer Überschriften ausgewählt; bei DQ war am Ende des Zeilenabrufs auch der Beginn von §6 sichtbar, der nicht als zusätzlicher Eingang benutzt wird. Keine weitere oder gesperrte Datei geöffnet. Die spezielle Lieferform (Justus legt die Datei ab) geht der allgemeinen Commit-/PR-Anweisung vor. Automatisch eingeblendeter früherer Gesprächskontext ist vorhanden, aber kein zusätzlicher mathematischer Eingang. Keine externe Recherche, kein Fremdmodell, kein Subagent, kein Lean, keine Feldsuche, kein Rechenblock, keine Repository-Änderung. Die folgenden Ableitungen sind symbolische Prosa; die übernommenen SC/FE-Grundlagen werden nicht nochmals aus Brent hergeleitet.

**übernommen (Quelle)** — LR10 und OL §6: Bei ρ=3 ist r≤7 und R∩F^Λ=0. Die Λ-Paare und damit ihre Fernvektoren modulo Fk sind unabhängig. Bei r=7 ist die Projektion des dreidimensionalen Relationsraums R auf die drei äußeren Koeffizienten ein Isomorphismus. OL übernimmt die Schnittformel für LR6 und die Kostenbegründung für LR3; der Λ-Ausschluss ist sogar defektrangfrei. Nicht erneut kontrolliert ist FE: [a_L] ist kein Y-Punkt. Dieser Eingang wird für die Herleitungen der Basisrelationen, insbesondere die Parameterform, benutzt.

**übernommen (Quelle)** — RE1–RE9 in der Fassung OR §4: Die Quotientengleichung RE5 ist durch den Konsistenzoperator RE6 zu ergänzen; RE7 ist eine Äquivalenz. Ein Wechsel des zulässigen Liftindex ändert den nichtinzidenten Quotienten F_{L,P}(x)/n_L(P) um ein von P unabhängiges Vielfaches von x+b_{L,0}, also nur um ein Diagonalpolynom. Bei genau einer defekten Gerade und einer Relation mit nichtnulligem Defektkoeffizienten sind die Kompensationspolynome a_P(c;x) für verschiedene P∈K paarweise verschieden. OR §5 stellt fest, dass RE11 nur die Umschreibung des ganzen Ausschlussziels ist. Wir verwenden LR10 statt einer solchen erneuten Rangforderung.

**übernommen (Quelle)** — Notation aus LR §0, RE §0 und DQ (C7)–(C15): F hat Charakteristik 2, V=⊕_P X_P ist eine innere direkte Summe im symmetrischen Tensorraum, dim V=17, X_P=P²⊗G_P, P₀=1, G_P⊆(P^[2])^⊥, d_P=dim X_P∈{1,2}. P²=P⊗P, P^[2] das koordinatenweise Quadrat. T,N sind blocktreu, M(x)=x²I+xT+N, B=(π₀,π₀T,π₀N), D=ker B=Fk, K=supp k. Die zehn Normalen n_L sind kubisch unisolvent, ν_L=n_L^[2]. Für jede Gerade gilt h_L(x)=M(x)z_L=λ_L(xa_L+b_L)²⊗ν_L, a_{L,0}=1, λ_L≠0. Defekt bedeutet A_{n_L}z_L=s_Lk≠0, A_n=Σ_P n(P)pr_P; K meidet jede defekte Gerade. Markierung bedeutet P²⊗ν_L∈X_P bei P∈L, äquivalent zu ν_L∈G_P (DQ §2 vor C9). Bei ρ=3 sind alle defekten Geraden regulär und unmarkiert, jede nichtdefekte reguläre Gerade (Λ) trägt drei Markierungen, jede nichtdefekte Ausnahmegerade kostet acht Blockdimensionen und trägt höchstens zwei Markierungen. Eine Gerade kann auch unmarkierte Y-Punkte enthalten; diese werden nicht als Markierungen mitgezählt. Es gilt r+t+e=10, t≥1, e≤2.

## 1. Teilfrage 1: Kompensation und Kosten im Fall (7,1,2)

### 1.1 Die drei Einheitsrelationen und ihre Blockgleichungen

**hergeleitet (Prosa)** — Bezeichne die einzige defekte Gerade mit H=L_* und die beiden nichtdefekten Ausnahmegeraden mit E₁,E₂. Nach LR10/OL §6 existieren genau die drei Basisrelationen c^H,c^1,c^2 mit äußerem Tupel (1,0,0), (0,1,0), (0,0,1) in dieser Reihenfolge. Für jede Relation c wähle die festen expliziten Lifts wie RE1 und bezeichne das dadurch bestimmte lineare Skalarpolynom mit d_c(x). Es gilt blockweise

\[
 \sum_{L\in\Omega} c_L F_{L,P}(x)z_{L,P}=d_c(x)k_P.
 \tag{SZ1}
\]

**hergeleitet (Prosa)** — Dabei ist für P∈L der Faktor F_{L,P}(x)=(x+τ_{L,P})/(τ_{L,P}+b_{L,0}), mit eindeutigem endlichen Parameter τ_{L,P} und nichtnulligem Nenner (RE1). Für P∈K und L=H gilt z_{H,P}=s_Hk_P/n_H(P); außerhalb H∪K verschwindet z_{H,P}. Bei nichtdefekten Geraden ist z_L vollständig in X_L. Für L∈Λ besitzt z_L nach FL/EI genau die drei markierten Komponenten, alle nichtnullig; ihre Richtungen sind P²⊗ν_L. Insbesondere zählt die aktive Λ-Inzidenz in (SZ1) nur eine tatsächliche Markierung, nicht jeden geometrischen Schnitt mit L.

**hergeleitet (Prosa)** — Schreibe

\[
 C_P(c;x)=\sum_{L\in\Lambda,\,P\in L}c_L F_{L,P}(x)z_{L,P}.
\]

**hergeleitet (Prosa)** — Für die Defekt-Einheitsrelation ergibt sich

\[
 \begin{array}{ll}
 C_P(c^H;x)=(d_{c^H}(x)+s_H F_{H,P}(x)/n_H(P))k_P,&P\in K,\\
 C_P(c^H;x)=F_{H,P}(x)z_{H,P},&P\in H,\\
 C_P(c^H;x)=0,&P\notin K\cup H.
 \end{array}\tag{SZ2}
\]

**hergeleitet (Prosa)** — **Charakteristik 2:** Das Plus beim Umstellen von SZ1 ist wesentlich für diese Schreibweise; das Argument zur Deckung bleibt ein Vergleich zweier linearer Polynome. Die erste Zeile ist RE6–RE9, weil beide Ausnahmegeraden Koeffizient null haben. Nach OR §4 ist der Skalar in K für verschiedene P verschieden: Bei Gleichheit liefert Einsetzen von x=b_{H,0} zunächst n_H(P)=n_H(Q), anschließend der x-Koeffizient P_i=Q_i für den zulässigen Index i; das affine Funktionenpaar (n_H,P_i) ist injektiv. Folglich ist höchstens eines dieser Polynome null. Mindestens |K|−1 Punkte von K müssen durch **aktive Λ-Markierungen** gedeckt werden. Unter der übernommenen Trägerschranke AS |K|≥6 sind es mindestens fünf, und im leeren Unterfall d_H=0 unter AS |K|≥8 mindestens sieben. Außerdem muss jeder Punkt P auf H mit z_{H,P}≠0 eine aktive Λ-Markierung tragen; H∩K=∅. Man darf hierfür nicht ohne weiteren Eingang sämtliche Y-Punkte auf H als nichtnullige Pfadkomponenten ansetzen. Außerhalb K∪H kann eine einzelne aktive Markierung ebenso wenig verschwinden wie zwei verschiedene aktive Markierungen. Diese Konsequenzen betreffen c^H, nicht die Vereinigung der Träger aller drei Relationen.

**hergeleitet (Prosa)** — Für j=1,2 setze E=E_j und c=c^j. Hier ist c_H=0 und der Koeffizient der jeweils anderen Ausnahmegeraden null. Es folgt

\[
 \begin{array}{ll}
 C_P(c;x)+F_{E,P}(x)z_{E,P}=d_c(x)k_P,&P\in E,\\
 C_P(c;x)=d_c(x)k_P,&P\notin E.
 \end{array}\tag{SZ3}
\]

**hergeleitet (Prosa)** — Dies ist eine eigene Gleichung für jede der beiden Einheitsrelationen, ohne Defektauswertung. Außerhalb E∪K sind die aktiven Λ-Beiträge entweder sämtlich null oder es sind mindestens drei vorhanden; Grund ist die paarweise Richtungsunabhängigkeit (**Charakteristik 2:** Frobeniusinjektivität für die verschiedenen n_L). Wenn d_c nicht das Nullpolynom ist, muss ferner jeder Punkt von K außerhalb E durch aktive Λ-Markierungen gedeckt sein. Ist d_c=0, folgt diese letzte Forderung nicht. Bei genau drei aktiven Markierungen an einem Zweierblock außerhalb E∪K erzwingen die zwei Polynomkoeffizienten denselben Parameter τ für die drei Geraden: Die drei paarweise unabhängigen Richtungen besitzen nur einen eindimensionalen Relationsraum, sodass die beiden Koeffiziententupel proportional sein müssen. Dies ist der volle Blocktest außerhalb K aus RE §2.2, nicht der schwächere Quotiententest auf K.

### 1.2 Eine zusätzliche notwendige Bedingung für beide Ausnahme-Einheitsrelationen

**hergeleitet (Prosa)** — Für eine nichtdefekte Ausnahmegerade E hat z_E mindestens sechs Blockkomponenten, die nach Projektion des letzten Faktors modulo Fν_E nichtnullig bleiben. Denn z_E=λ_E a_E²⊗ν_E liegt in X_E; die projizierte Tensorsumme ist null. Für P∈E liegt das Bild von X_P auf der quartischen Auswertungsrichtung am Punkt P, wie DQ C9/C10: In Koordinaten P=(s,t,0) wird der letzte Faktor modulo Fν_E durch (t²,s²) beschrieben, und die Tensorprodukte ergeben die fünf quartischen Monome. **Charakteristik 2:** Die Orthogonalität ist zu P^[2], und unter einer Basisänderung transformiert der letzte Faktor dual zum Frobeniusquadrat. Je höchstens fünf verschiedene projektive Punkte liefern unabhängige Richtungen. Also gibt es entweder keine oder mindestens sechs nichtnullige projizierte Komponenten.

**hergeleitet (Prosa)** — Im ersten Fall läge z_E in der Summe der tatsächlichen markierten Linien, denn genau diese haben letzte Richtung ν_E (innere Blocksumme, Markierungsdefinition DQ §2). E besitzt höchstens zwei Markierungen. Ein nichtnulliges reines Quadrat a_E² im Spann der Quadrate von höchstens zwei verschiedenen Punkten muss zu einem dieser Punkte gehören: Bei zwei unabhängigen Richtungen erzeugt die Kombination mit beiden Koeffizienten ungleich null einen nichtnulligen gemischten Tensoranteil. Das widerspricht FE, [a_E] kein Y-Punkt. Somit gilt die Sechseruntergrenze. Das ist derselbe lokale Quartikgedanke wie in LR §2.4, hier für den führenden Pfadkoeffizienten einer nichtdefekten Ausnahmegerade.

**hergeleitet (Prosa)** — Wähle eine solche nichtnullige Komponente z_{E,P}. Ist sie durch keine aktive Λ-Markierung der zu E gehörenden Einheitsrelation gedeckt, so gilt nach SZ3 F_{E,P}(x)z_{E,P}=d_c(x)k_P. Dann muss P∈K liegen, z_{E,P} ein nichtnulliges Vielfaches von k_P sein und d_c ein nichtnulliges Vielfaches von x+τ_{E,P}. Zwei verschiedene Punkte auf E haben verschiedene Parameter τ; deshalb kann höchstens **eine** nichtnullige Komponente von z_E ungedeckt bleiben. Jede Λ-Gerade trifft E in höchstens einem Punkt, also kann sie höchstens eine der mindestens sechs betrachteten Komponenten decken. Daher

\[
 \boxed{|\operatorname{supp}c^j\cap\Lambda|\ge5\quad(j=1,2),
 \qquad d_{c^j}\equiv0\Longrightarrow |\operatorname{supp}c^j\cap\Lambda|\ge6.}\tag{SZ4}
\]

**hergeleitet (Prosa)** — Diese Aussage benutzt keine gemeinsame Defektwurzel, auch nicht RE4 an einem einzelnen Eigenwert. Es wird nicht angenommen, dass die beiden Ausnahme-Einheitsrelationen disjunkte Λ-Träger haben. Ihr Zusammenhang über die gemeinsame Blockgeometrie ist wesentlich. Ein vollständiger Widerspruch aus SZ2–SZ4 allein wird nicht behauptet.

### 1.3 Die gemeinsame Geometrie schließt den Fall bereits aus

**hergeleitet (Prosa)** — Es genügt nun ein vorgelagerter Kostenfilter, der sogar von der Existenz der Einheitsrelationen unabhängig ist. Jede Ausnahmegerade E_j hat nach DQ §3 exakt d_{E_j}=8. Die Geraden sind verschieden, daher können sie höchstens einen Block gemeinsam besitzen. Setze j₀=dim(X_{E₁}∩X_{E₂}), also j₀∈{0,1,2} (bei keinem gemeinsamen Y-Punkt ist j₀=0). Wegen der inneren direkten Blocksumme gilt

\[
 \dim(X_{E_1}+X_{E_2})=16-j_0,\qquad
 D_{\rm out}:=\sum_{P\notin E_1\cup E_2}d_P=1+j_0\le3.
 \tag{SZ5}
\]

**hergeleitet (Prosa)** — Ein Einerblock trägt höchstens eine Markierung, weil zwei verschiedene Ω-Normalen nicht dieselbe quadrierte Richtung besitzen (**Charakteristik 2:** Frobeniusinjektivität). Ein Zweierblock trägt höchstens vier Markierungen, weil fünf Ω-Geraden durch denselben Punkt die kubische Unisolvenz verletzen (DQ §2). Daher tragen die Blöcke außerhalb E₁∪E₂ insgesamt höchstens

\[
 C_{\rm out}\le 4\lfloor D_{\rm out}/2\rfloor+(D_{\rm out}\bmod 2)\le5.
 \tag{SZ6}
\]

**hergeleitet (Prosa)** — Jede der sieben Λ-Geraden hat drei **verschiedene** tatsächliche Markierungspunkte. Sie kann E₁ in höchstens einem Punkt und E₂ in höchstens einem Punkt treffen. Auch wenn sie durch den gemeinsamen Punkt E₁∩E₂ geht, hat sie dadurch nicht zwei verschiedene Markierungen auf der Vereinigung. Also benötigt jede Λ-Gerade mindestens eine Markierung außerhalb E₁∪E₂. Dabei werden Inzidenzen (L,P), nicht nur verschiedene Punkte gezählt; die Kapazität SZ6 zählt genau dieselbe Größe. Folglich

\[
 \boxed{7\le \#\{(L,P):L\in\Lambda,\ P\text{ markiert auf }L,\ P\notin E_1\cup E_2\}\le C_{\rm out}\le5.}\tag{SZ7}
\]

**hergeleitet (Prosa)** — Widerspruch. Das Argument ist bereits in DQ §5.1 für den dortigen Fall ρ=1,t=1 mit sieben nichtdefekten regulären Geraden und zwei nichtdefekten Ausnahmegeraden enthalten (Absatz beginnend „Sei nun die einzige defekte Gerade L regulär“). Die Zählung sieben gegen fünf ist aber unabhängig von der Anzahl der Markierungen der defekten Geraden und von ρ. Hier wird ausschließlich dieselbe Kostenrechnung auf ρ=3 übertragen. Es werden weder Markierungen auf H verlangt noch Kosten auf H zu SZ5 addiert. Insbesondere spielt d_H keine Rolle und die Lage von H gegenüber den Ausnahmegeraden braucht nicht unterschieden zu werden. Die drei Einheitsrelationen sind schon wegen der unvereinbaren gemeinsamen Geometrie unmöglich; man braucht sie nicht einzeln durch weitere Operatorargumente zu verwerfen. Ein Versuch, den Transfer LR4–LR9 für diese Relationsträger zu verallgemeinern, ist daher für diesen Auftrag nicht erforderlich (und wird hier nicht vorgenommen).

**hergeleitet (Prosa)** — Teilfrage 1 schließt. Die weitergehende Relationsträgerabschätzung SZ4 ist ein zusätzlicher Zwischenbefund, nicht eine Voraussetzung des Ausschlusses. Nach der Abbruchregel folgt nun ausschließlich die verlangte Reichweitenliste.

## 2. Teilfrage 2: Reichweite desselben Arguments

**hergeleitet (Prosa)** — In SZ5–SZ7 wurde nur benutzt, dass es zwei nichtdefekte Ausnahmegeraden und r nichtdefekte reguläre Geraden gibt. Für beliebiges t gilt daher

\[
 \boxed{e=2\Longrightarrow r\le 4\lfloor(1+j_0)/2\rfloor+((1+j_0)\bmod 2)\le5.}\tag{SZ8}
\]

**hergeleitet (Prosa)** — Genauer gilt je nach gemeinsamer Blockdimension j₀=0,1,2 die Schranke r≤1,4,5. Diese bedingten Schranken setzen keine Lageannahme an die defekten Geraden voraus. In der äußersten Gleichheit r=5 wäre j₀=2 erzwungen, außerhalb der Ausnahmegeraden lägen ein Zweier- und ein Einerblock, und alle fünf Λ-Geraden hätten genau eine Markierung außerhalb, vier am Zweierblock und eine am Einerblock. Ob dieser Gleichheitsfall im vollen Rahmen möglich ist, ist damit nicht entschieden und wird nicht weiter untersucht.

**hergeleitet (Prosa)** — Reichweite unter LR10, t≥1 und r+t+e=10:

| Teilfamilie | Vom Kostenargument ausgeschlossen | Nicht durch dieses Argument ausgeschlossen |
|---|---|---|
| r=7 | (7,1,2) | (7,2,1), (7,3,0) |
| r≤6, e=2 | (6,2,2) | (r,8−r,2), 0≤r≤5 |
| r≤6, e=1 | keine weiteren Tripel | (r,9−r,1), 0≤r≤6 |
| r≤6, e=0 | keine weiteren Tripel | (r,10−r,0), 0≤r≤6 |

**hergeleitet (Prosa)** — Bei nur einer Ausnahmegerade stehen außerhalb neun Blockdimensionen mit Kapazität höchstens 17 zur Verfügung. Die mindestens 2r benötigten Λ-Markierungen außerhalb (höchstens eine ihrer drei Markierungen auf der Ausnahmegerade) liefern bei r≤7 keinen Widerspruch. Ohne Ausnahmegerade ergibt diese Methode keinen entsprechenden Außenraumfilter; die bloße globale Markierungszahl 3r für r≤7 überschreitet das allgemeine Kapazitätsbudget nicht. Das sind Grenzen dieses Argumentes, keine Realisierungsbehauptungen für die übrigen Tripel. Aus den 24 Tripeln von OL §6 entfallen durch SZ8 genau zwei ohne weitere Lageannahme, sodass 22 von dieser speziellen Reduktion unberührt bleiben.

## 3. Bilanz und Abbruch

**hergeleitet (Prosa)** — Beide Teilfragen schließen im verlangten Sinn. Der entscheidende Ausschluss ist die defektrangfreie Außenkapazität SZ5–SZ8 aus DQ, nicht eine neue Lösung des allgemeinen Konsistenzproblems RE6. Die drei Basisrelationen wurden getrennt betrachtet: SZ2 liefert den RE9-Deckungszwang für c^H ohne Ausnahmebeiträge; SZ3/SZ4 liefern für c^1 und c^2 je mindestens fünf aktive Λ-Geraden. Diese neuen notwendigen Bedingungen können unabhängig von SZ7 gegengelesen werden. Der Widerspruch SZ7 hängt nicht von SZ4, den optionalen AS-Trägerschranken, den Operator-Eigenpolynomen oder der FE-Normierung ab, sofern die DQ-Markierungstabelle und die gemeinsame innere Blockzerlegung gelten.

**offen** — Die Kompensation in den übrigen Tripeln bleibt durch diesen Auftrag nicht allgemein kontrolliert. Für die Gegenlesung der Zusatzherleitung SZ4 sind insbesondere die Sechseruntergrenze für den projizierten Träger von z_E, die Verwendung des FE-Eingangs und die Eindeutigkeit des ungedeckten Punktes zu kontrollieren; für SZ7 genügen die Blockkosten und die Markierungskapazität aus DQ. Es wird keine unabhängige Prüfung der übernommenen Hauptgrundlagen und kein Statuswechsel beansprucht.

**hergeleitet (Prosa)** — Abbruch nach den zwei verlangten Teilfragen. Kein verbleibender Teilfall innerhalb (7,1,2), daher kein endliches Suchsystem erforderlich. Keine Untersuchung einzelner Spektralprofile, keine Rechnung oder Suche, keine Änderung am Repository.
