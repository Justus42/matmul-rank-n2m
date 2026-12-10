Außerhalb der Stufen, ungeprüft, kein Status.

# A₉, ρ = 3: Einstieg in (6,4,0) ohne Ausnahmegerade

| Schritt | Ersatz ohne E? | Gebrauchte Bedingung | Neu oder übernommen |
|---|---|---|---|
| Paarrelationsraum, Fernvektoren | ja | LR10, RS1–RS6; r=6, h=1 | übernommen |
| Transfer auf alle vier H | ja | SD2, um höchstens eine tatsächliche Blockrichtung ergänzt; gemeinsames J | neu: VN1–VN3 |
| Gemeinsame kleine Auswertung bei einem Doppelpunkt | ja | Quartikkern, A_n h_H=s_H K₂ | SD7 in neuer Reichweite, VN4 |
| Doppelpunktfreier Typ dim J=2 | ja, entfällt | einzige fehlende Blockrichtung, gemeinsame Gale-Koordinaten, kubische Unisolvenz | neu: VN5 |
| Doppelpunktfreier Typ dim J=1 | nein, offen | p_H=6, gleiche Markierungsmenge; insbesondere vier leere H | genau fehlender Satz VN6 |
| Allgemeine ES2-/KK1-Kopplung | nicht begonnen | Abbruchregel | — |

**hergeleitet (Prosa)** — Ergebnis: Der Transfer liefert eine gemeinsame endliche Auswertung von K₂ mit höchstens zwei Λ-Fernvektoren, sobald auf wenigstens einer Defektgeraden zwei übertragene Richtungen denselben Schnittpunkt besitzen (einschließlich der eventuell fehlenden tatsächlichen Blockrichtung). Der einzige doppelpunktfreie Rest hat dim J=1, sechs verschiedene Schnittpunkte auf jeder H; vier leere Defektgeraden sind seine einfachste Unterklasse. Der doppelpunktfreie Typ dim J=2 scheitert an der gemeinsamen Restkoordinate und einer dualen Quadrik. **offen** — Der eindimensionale Rest lässt sich in diesem Durchgang nicht verwerfen; eine kleine gemeinsame Auswertung ist somit nicht allgemein gewonnen. Abbruch nach Teilfrage 1.

## 0. Lesestand

**übernommen (Quelle)** — Repo `Justus42/matmul-rank-n2m`, Zweig `main`, Commit [`001101d7e36a4118e021f4fee9f1bd20ca12c4a2`](https://github.com/Justus42/matmul-rank-n2m/commit/001101d7e36a4118e021f4fee9f1bd20ca12c4a2). Positivliste (unter `erkundung/char2-allgemein/claude/`, außer CLAUDE.md):

| Kürzel | Datei | Umfang, Blob |
|---|---|---|
| Auftrag | `auftrag-chatgpt-a9-sechs-vier-null.md` | zuerst, ganz |
| — | `CLAUDE.md` | ganz, 1152cc52 |
| RS | `chatgpt-a9-r-hoechstens-sechs.md` | ganz, c569d3fe |
| LR | `chatgpt-a9-lambda-rho3.md` | Satz und Voraussetzungen, dd41799f |
| SD | `chatgpt-a9-sieben-zwei-defekte.md` | ganz, d13a057f |
| GS | `chatgpt-gegenlesung-a9-sd6.md` | ganz, 442adcde |
| KK | `chatgpt-a9-kopplung-k.md` | §§1.1–1.2, 34939bd4 |
| ES | `chatgpt-a9-einer-signaturen.md` | ES1–ES2, bcc4b270 |
| DB | `chatgpt-a9-k3-drei-blaetter.md` | §2, 2dde00d2 |

**hergeleitet (Prosa)** — Keine weitere oder gesperrte Datei ausgewertet; die Abschnittsgrenzen wurden anhand der Überschriften bzw. Lemmanamen gewählt. Früherer Gesprächskontext eingeblendet, kein zusätzlicher mathematischer Eingang. Die spezielle Lieferform geht der allgemeinen PR-Anweisung vor. Keine Rechnung, Profilarbeit, Feldsuche, externe Recherche, Lean, Subagent, Fremdmodell oder Repo-Änderung. Die SC/FE-, FL/EI- und Paarraumgrundlagen werden übernommen; die neuen Schlüsse sind konditional darauf.

## 1. Teilfrage 1: Struktur und gemeinsame Auswertung

**übernommen (Quelle)** — RS §0, LR §0/§3, SD §0/§1.1: F hat Charakteristik 2. V=⊕_P X_P mit X_P=P²⊗G_P, P₀=1, G_P⊆(P^[2])⊥, dim V=17, dim X_P≤2. V ist der Kern der Diagonalkontraktion tr. P²=P⊗P, [2] koordinatenweises Quadrat. V∞=ker π₀ hat Dimension acht; B=(π₀,π₀T,π₀N), ker B=Fk, D⁺=⟨k,Tk,Nk⟩⊆V∞, dim D⁺=3, K=supp k. M(x)=x²I+xT+N ist blocktreu, K₂(x)=M(x)k. Die zehn Normalen n_L sind kubisch unisolvent, ν_L=n_L^[2]. A_n multipliziert den P-Block mit n(P); π₀ A_n=π_n. Auf jeder der vier defekten Geraden H gilt A_{n_H}h_H=s_H K₂, s_H≠0, h_H(x)=λ_H(xa_H+b_H)²⊗ν_H. H meidet K und sämtliche Zweierblöcke. Die sechs Λ-Geraden haben je drei tatsächliche Markierungen, z_L,w_L besitzen genau dort nichtnullige Anteile der jeweiligen Richtung. Die w_L liegen in V∞. Alle projektiven Schnittpunkte werden als solche behandelt, nicht notwendigerweise als affine Y-Punkte.

### 1.1 Was vom Paarraum und von SD3 bleibt

**übernommen (Quelle)** — LR10/RS1–RS6 gelten wörtlich. W=⟨w_L:L∈Λ⟩ hat Dimension sechs, W∩Fk=0. Der Paarrelationsraum R hat Dimension drei und injiziert sowohl in die sechs Λ-Koordinaten als auch in die vier Defektkoordinaten (für letztere LR10, für erstere RS6). Nach Wahl einer Basis von V∞/(Fk+W) ist die äußere Projektion genau die Hyperbene Σ_H g_H c_H=0 mit wenigstens einem g_H≠0. Jede Auswahl zweier H trägt eine nichtnullige Relation mit höchstens diesen beiden H, jede Auswahl dreier H einen mindestens zweidimensionalen Teilraum. Eine Defekt-Einheit existiert genau bei g_H=0. Anders als bei r=7 ist keine Einheit allgemein erzwungen. Insbesondere wäre SD4 mit einer Einheit pro H nicht wörtlich anwendbar; die vorhandenen Paarrelationen koppeln gegebenenfalls mehrere Defektlifts.

**hergeleitet (Prosa)** — (VN1) Für J=D⁺∩W gilt 1≤j:=dim J≤2. Untergrenze aus den Dimensionen 3,6,8; Obergrenze aus k∉W. Der Raum Fk⊕W hat Kodimension eins in V∞. Die Projektionssurjektivität aus SD §1.1 gilt auch für eine beliebige projektive Gerade D (nicht nur eine Ω-Gerade): W_D=ker π_n auf V ist (Γ²(ker n)⊗F³)∩V. Vor der Diagonalkontraktion hat dieser Raum Dimension neun, tr hat darauf Rang eins (an einem reinen Q²⊗g mit Q∈ker n, Q≠0 ist die Paarung mit Q^[2] nicht identisch null). Daher dim W_D=8. Blockweise Inversion außerhalb D zeigt A_n W_D=V∞∩X_{P∉D}, Kern X_D. Folglich ist pr_D:V∞→X_D surjektiv. Dies ist derselbe exakte Transfer wie in SD; **Charakteristik 2:** tr und die Frobeniusorthogonalität werden in der übernommenen symmetrischen Tensorrealisierung benutzt. Die Aussage verlangt keine Ausnahmegerade und insbesondere nicht X_D=W_D.

**hergeleitet (Prosa)** — Auf jeder Defektgeraden H sind alle tatsächlichen Blöcke Einerblöcke. Da k auf H verschwindet, hat pr_H W nach VN1 höchstens Kodimension eins in X_H. Jede tatsächlich markierende Λ-Gerade liefert genau eine nichtnullige Komponente, und an jedem H-Block markiert höchstens eine Λ-Gerade (verschiedene quadrierte Normalen sind nicht proportional). Sei D_H die Menge dieser Λ-Geraden und ε_H=d_H−|D_H|∈{0,1}. Bei ε_H=1 fehlt genau ein tatsächlicher Block, nicht bloß eine freie Ersatzkoordinate.

**hergeleitet (Prosa)** — (VN2) Stärker: In der ganzen Vereinigung der vier H kann es insgesamt höchstens **einen** tatsächlichen Block ohne Λ-Markierung geben. Gäbe es zwei verschiedene solche Punkte P,Q, so wäre pr_{P,Q}(Fk+W)=0, denn beide liegen außerhalb K und tragen keine Λ-Komponente. Wegen der Kodimension eins könnte pr_{P,Q}(V∞) dann höchstens eindimensional sein. Aber für die Gerade durch P,Q liefert VN1 die Surjektivität, insbesondere auf X_P⊕X_Q von Dimension zwei. Widerspruch. Die einzige eventuell fehlende Richtung ist also an ein und denselben geometrischen Punkt Q_* gebunden; jede H mit ε_H=1 geht durch Q_*. **Gemeinsame Bedingung:** Der eine globale Restquotient erlaubt nicht eine unabhängige fehlende Richtung pro Defektgerade. Kein E benötigt.

### 1.2 Exakter erweiterter Transfer und Werte p_H

**hergeleitet (Prosa)** — (VN3) Übernimm SD2 für die sechs Λ-Spalten: Für L∈D_H sei u_{H,L} die tatsächliche H-Komponente von w_L, sonst A_{n_H}^{−1}w_L auf der Blocksumme außerhalb H. Das Inverse wird nur dort benutzt, wo es existiert. Alle sechs Vektoren sind unabhängig (markierte Blockrichtungen bzw. unabhängige A_n-Bilder); sie liegen in W_H und sind nichtnullige Vielfache von Q_{H,L}²⊗ν_L mit [Q_{H,L}]=L∩H. Denn für die invers übertragenen Vektoren bleibt die Zugehörigkeit zu U_L erhalten und π_{n_H} ist null; die symmetrischen ersten Faktoren liegen damit auf dem Schnitt von L und H. Ergänze bei ε_H=1 den tatsächlichen fehlenden Block X_{Q_*} durch einen beliebigen nichtnulligen Richtungsvektor. Der so entstandene Raum \(\widehat W_H\) hat Dimension 6+ε_H und enthält X_H. Der ergänzende Vektor ist eine echte Blockrichtung, kein siebter Λ-Fernvektor.

**hergeleitet (Prosa)** — Für jedes H gilt nun die genaue Ersatzform von SD3:

    A_{n_H}: U_H ∩ Ŵ_H → J  ist ein Isomorphismus.

**hergeleitet (Prosa)** — Begründung: A_n bildet U_H isomorph auf D⁺ (ρ=3, Defektpfad); das Bild von Ŵ_H ist der Spann der w_L mit L∉D_H. Weil D⁺ auf H verschwindet, hat jedes Element von J Nullkoordinaten auf D_H (jeweils einzige Λ-Markierung am betreffenden Einerblock). Für sein U_H-Urbild kann man zunächst diese w-Koordinaten invers übertragen; die Differenz liegt in X_H⊆Ŵ_H. Das gibt die Surjektivität. Die Injektivität folgt aus dem Isomorphismus auf U_H. **Gemeinsame Bedingung:** Die Kerne sämtlicher erweiterter Transfers stellen denselben Raum J dar, nicht vier unabhängig gewählte Unterräume von D⁺.

**hergeleitet (Prosa)** — Definiere p_H als Zahl verschiedener Schnittpunkte L∩H der sechs Λ-Geraden. Schreibe p̂_H für die Zahl nach eventueller Ergänzung des tatsächlichen Punktes Q_*. Also p̂_H=p_H oder p_H+1, bei ε_H=0 genau p_H. Die Projektion des letzten Faktors modulo Fν_H hat auf Ŵ_H genau Rang min(5,p̂_H): SD §1.2/DQ C10 liefern je Punkt eine nichtnullige Quartikrichtung, bis fünf verschiedene sind unabhängig. Für den zusätzlichen Block gilt dasselbe, da seine Richtung in (Q_*^[2])⊥ liegt, aber nicht proportional zu ν_H ist (H ist unmarkiert). **Charakteristik 2:** Frobeniusinjektivität und die binäre Quartikprojektion. Pro Punkt sind höchstens zwei unabhängige Spalten möglich; dies gilt auch bei einem Fernschnitt. Der Kern ist U_H∩Ŵ_H, mithin

    j = 6+ε_H − min(5,p̂_H).

**hergeleitet (Prosa)** — Die gesamte nötige Inzidenztypologie des Transfers steht damit in vier Zeilen. Die Zahl der Doppelpaare zählt die Spalten einschließlich der Ergänzung; sie ist 6+ε_H−p̂_H. Jede Zeile ist eine notwendige Alternative, keine globale Realisierungsbehauptung.

| j | ε_H | p_H | p̂_H / Doppelpaare |
|---:|---:|---|---|
| 1 | 0 | 5 oder 6 | 5: eines; 6: keines |
| 2 | 0 | 4 | 4: zwei |
| 2 | 1 | 4 oder 5 | 5: zwei (p_H=4 bei neuem Punkt, sonst 5) |
| 2 | 1 | 5 oder 6 | 6: eines (p_H=5 bei neuem Punkt, sonst 6); 7: keines (p_H=6, neuer Punkt) |

**hergeleitet (Prosa)** — Insbesondere ist bei j=1 jede H vollständig Λ-markiert, soweit sie tatsächliche Blöcke trägt; bei j=2 ist die zusätzliche Richtung möglich. SD3 mit sieben Spalten und stets j=2 wäre hier falsch. SD4 (Einheitsrelation) ist für eine H mit g_H=0 übertragbar, nicht für beliebige H. VN2 ersetzt einen Teil des früheren Aktivitätsfilters ohne Einheitsannahme. Alle diese Aussagen benötigen E nicht.

### 1.3 Doppelpunkt liefert die gesuchte kleine Auswertung

**hergeleitet (Prosa)** — (VN4) Hat wenigstens ein H im erweiterten Transfer ein Doppelpaar, so haben die beiden Spalten am gemeinsamen Schnittpunkt Q proportionale nichtnullige Quartikbilder. Eine nichttriviale Relation dieser zwei Bilder liefert im ursprünglichen Tensorraum einen nichtnulligen Vektor t∈U_H∩Ŵ_H; er ist ein Vielfaches von Q²⊗ν_H. Nichtnulligkeit folgt aus der Unabhängigkeit der ursprünglichen Spalten. A_n t ist nicht null, da A_n auf U_H injektiv ist. Deshalb kann das Paar nicht aus zwei tatsächlichen H-Richtungen bestehen (solche würden ohnehin nicht unabhängig am selben Einerblock liegen). Das A_n-Bild gehört zum Spann der höchstens zwei beteiligten nichtmarkierenden Λ-Fernvektoren; eine tatsächliche Richtung, auch die Ergänzung, hat Bild null.

**hergeleitet (Prosa)** — Der reine Tensor t ist ein Punkt der Parameterkonik von h_H. Sein Bild ist daher ein nichtnulliges Vielfaches von K₂(α) für einen projektiven Parameter α. α ist endlich, weil das Bild in W liegt, die Leitstelle aber Fk ist und k∉W. Für alle vier H′ gilt jetzt mit **demselben** α: h_H′(α) ist der reine Urbildpfad von s_H′ K₂(α), und liegt in U_H′∩Ŵ_H′. Somit

    0≠K₂(α) ∈ span{w_L : L aus dem Doppelpaar, L∉D_H} ⊆ J.

**hergeleitet (Prosa)** — Das ist SD7 ohne die Annahme j=2, ohne E und ohne Einheitsrelation. Die Auswertung verschwindet außerhalb der höchstens sechs tatsächlichen Markierungspunkte der zwei beteiligten Λ-Geraden (höchstens drei bei einem einzigen Fernvektor). Außerhalb H′ ist h_H′(α) blockweise das mit s_H′/n_H′(P) skalierte K₂(α); auf H′ können tatsächliche Blockanteile bleiben. Dies unterscheidet den gemeinsamen kleinen K₂-Träger von der stärkeren Aussage, alle Fremdpfade seien auf demselben kleinen Träger. **Charakteristik 2:** Quartikprojektion und symmetrische Parameterkonik wie SD7. Kein E benötigt. Gemeinsame Bedingung: die Parameterkonik liegt fest in D⁺, alle H′ identifizieren dieselbe K₂-Konik, nicht unabhängige lokale Eigenparameter.

### 1.4 Doppelpunktfrei: der zweidimensionale Rest entfällt

**hergeleitet (Prosa)** — (VN5) Angenommen, auf keiner H existiert ein Doppelpaar und j=2. VN3 erzwingt überall ε_H=1, p̂_H=7 und p_H=6. Die vier H gehen nach VN2 durch Q_*; kein Λ kann durch diesen Punkt gehen, weil sonst fünf verschiedene Ω-Geraden konkurrent wären (kubische Unisolvenz). Aus SD §1.2 für sieben verschiedene Quartikpunkte folgt: Alle sieben Koordinatenfunktionale auf dem zweidimensionalen Kern sind nichtnullig, paarweise projektiv verschieden, und ihre projektiven Richtungen sind eine Projektivität der sieben Schnittpunkte. Dies gilt unabhängig davon, ob eine Spalte die zusätzliche echte Blockrichtung ist; es ist die dortige Lagrange-/Gale-Identität für sieben verschiedene Quartikauswertungen.

**hergeleitet (Prosa)** — Setze S={L∈Λ: die w_L-Koordinate ist auf J nicht identisch null}. Für jede H gilt D_H=Λ\S: Die markierenden Λ haben J-Koordinate null, alle anderen Λ haben im Kern dieselbe Koordinate wie in J und diese ist nichtnullig. Also müsste jedes L∉S auf allen vier H markieren. Weil H paarweise nur in Q_* schneiden und kein Λ durch Q_* geht, wären das vier verschiedene Markierungen einer Λ-Gerade. Diese besitzt aber genau drei. Also S=Λ, und alle sechs gemeinsamen J-Koordinaten sind paarweise projektiv verschieden.

**hergeleitet (Prosa)** — Wähle zwei verschiedene H,H′. Auf ihren jeweils sechs Λ-Schnittpunkten stimmen die Projektivitätsdaten der Kernkoordinaten überein, denn beide identifizieren sich mit demselben J. Die beiden Punktmengen sind somit durch eine Projektivität mit der vorgeschriebenen Zuordnung verbunden. Im dualen Normalenraum sind die Schnittabbildungen Rang-zwei-Linearabbildungen mit verschiedenen Kernen Fn_H, Fn_H′. Die Bedingung, dass ihre Ausgaben nach dieser Projektivität proportional sind, definiert eine nichtnullige homogene Quadrik: Wäre die Determinante identisch null, wären die Rang-zwei-Abbildungen proportional und hätten denselben Kern (SD §1.3). Diese Quadrik verschwindet bei den sechs Λ-Normalen und beiden H-Normalen. Acht Ω-Normalen auf einer nichtnulligen Quadrik sind unmöglich: Ihre Produkte mit den drei Linearformen bilden drei unabhängige Kubiken, die auf allen acht verschwinden; bei kubischer Unisolvenz zehn unabhängiger Auswertungspunkte ist der Raum solcher Kubiken aber zweidimensional. Widerspruch. **Charakteristik 2:** die zugrunde liegenden Quartik-/Gale-Koordinaten wie SD. Gemeinsame Bedingung: dieselbe Reststelle und dieselbe projektive Koordinatenebene J an allen H. Kein E benötigt.

### 1.5 Doppelpunktfrei: der eindimensionale Rest und die Grenze

**hergeleitet (Prosa)** — (VN6) Bei j=1 und ohne Doppelpaare gilt ε_H=0, p_H=6 für alle vier H. Der eindimensionale Quartikkern bei sechs verschiedenen Punkten hat alle sechs Koordinaten nichtnullig (je fünf Auswertungsrichtungen unabhängig). Wieder gilt für S=supp_Λ J auf jeder H D_H=Λ\S: markierende Koordinaten verschwinden in J, nichtmarkierende stimmen mit dem Quartikkern überein. Anders als in VN5 gibt es hier zunächst keinen erzwungenen gemeinsamen Punkt der H. Man darf deshalb nicht ohne weiteres aus den vier H auf vier verschiedene Markierungen eines L∉S schließen. Die tatsächliche Markierungsmenge ist zwar überall gleich, einzelne Markierungspunkte können aber von mehreren H geteilt werden.

**hergeleitet (Prosa)** — Eine weitere Einschränkung folgt aus den Liftkoordinaten (RS1, volle RE1 wie KK §1.1): Wenn L∈D_H=D_H′ auf einem Punkt P∈H markiert, aber P∉H′, so ist v_H,P nichtnullig: Der Quartikkern hat dort nichtnullige Koordinate, also hat U_H dort einen Anteil und z_H,P≠0; der Liftfaktor l_H(P)≠0 nach FE. Auf H′ gilt dasselbe. Für jede Relation c mit ausschließlich H,H′ als möglichen Defektkoeffizienten gilt am P die Gleichung c_L v_{L,P}+c_H v_{H,P}=0 (k_P=0, kein anderer Λ-Beitrag). Sie koppelt c_L an c_H. Ist eine zweite Markierung P′ von L auf H′ nicht auf H, so koppelt sie c_L ebenso an c_H′. Das ist der Ersatz für SD4, aber keine Einheitsrelation und kein Verbot der beiden verschiedenen Punkte. Insbesondere reichen die bisher gewonnenen Bedingungen nicht, um D_H=∅ zu erzwingen. Falls wenigstens zwei Defektgeraden den gleichen Markierungspunkt von L besitzen, enthält die Gleichung dort entsprechend beide Defektterme. Der genaue Rest ist deshalb allgemeiner als der leere Kostentyp.

**offen** — Restbeschreibung: j=1, ε_H=0, p_H=6 für sämtliche vier H; dieselbe Markierungsmenge D=Λ\S auf allen H, mit |D|≤5 und S≠∅. Die leere Unterklasse D=∅ hat vier leere H und J mit vollem Sechserträger. Bei D≠∅ müssen die vier H-Schnittpunkte auf jedem L∈D unter höchstens drei tatsächliche Markierungen fallen; die RS4-Paarrelationen und der gemeinsame Quartikkern müssen simultan erfüllt sein. Dies ist eine gemeinsame strukturelle Restklasse, keine Aufzählung aller Inzidenzmuster. Die leere Lage ist der einfachste Rest, nicht der einzige aus VN3–VN5 logisch gesicherte.

**offen** — Genau fehlender Satz: Unter den übernommenen SC/FE-, LR10- und RS7-Eingängen für (6,4,0) muss bei j=1 entweder auf einer H ein Doppelpaar im Transfer auftreten, oder die vier eindimensionalen, durch sechs verschiedene Schnittpunkte erzeugten Quartikkerne können nicht dieselbe Gerade J⊆D⁺ darstellen und zugleich die vollständigen vier Defektpfade mit demselben k erfüllen (oder es folgt anderweitig eine kleine gemeinsame K₂-Auswertung). Schon bei vier leeren H fehlt dieser Satz: Für jedes H ist dann der einzige Quartikkern durch seine sechs nichtnulligen Koeffizienten bestimmt. Ihre Übereinstimmung in den *festen*, mittels A_{n_H}^{−1} übertragenen w-Koordinaten ist die erforderliche globale Bedingung. Die Projektivität aus VN5 fehlt, da ein eindimensionaler Kern keine unterschiedlichen projektiven Koordinatenrichtungen trägt. Auch J∩Parameterkonik≠∅ folgt nicht aus j=1: Eine Gerade im Vektorsinn bestimmt einen Punkt im projektiven D⁺, der nicht auf der Konik liegen muss. Selbst ein Konikpunkt wäre hier bei D=∅ voll auf sechs w-Indizes getragen und damit noch keine VN4-Auswertung. Keine Behauptung, dass ein solches System existiert.

## 2. Abbruch

**offen** — Teilfrage 1 liefert VN4 für alle Typen mit einem Doppelpunkt und verwirft den doppelpunktfreien Typ j=2. Sie liefert keine einheitliche kleine gemeinsame Auswertung im verbleibenden Typ j=1. Gemäß Abbruchregel wird Teilfrage 2 nicht begonnen. Insbesondere keine Anwendung der u-Sperre auf unkontrollierte Fremdpfade, keine Übertragung von KK2/DB4 auf Relationen mit vier aktiven Defekten und kein Ausschluss des Tripels. Die aus RS4 verfügbaren Relationen auf höchstens zwei bzw. drei H bleiben als künftiger Eingang für KK1 verfügbar; sie ersetzen den fehlenden Auswertungssatz nicht. Für die spätere Kopplung sind bei VN4 die tatsächlichen H-Blockanteile der Fremdpfade zusätzlich zu kontrollieren (ES2 verlangt deren Nullheit außerhalb des betrachteten Trägers).

**hergeleitet (Prosa)** — VN1–VN5 benötigen unabhängige Gegenlesung, insbesondere die Surjektivität für eine beliebige Gerade, den global eindeutigen fehlenden Block und den erweiterten Quartikkern. Alle neuen Schritte ohne E; keine Rechnung, keine Profilarbeit, keine andere Zahlensituation, kein Statuswechsel, keine Repo-Änderung.
