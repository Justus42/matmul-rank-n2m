Außerhalb der Stufen, ungeprüft, kein Status.

# A₉, ρ = 3: Gegenlesung der SE9-Reduktion

| Kontrollpunkt | Urteil | Korrektur oder fehlender Satz |
|---|---|---|
| E1–E6 | trägt | ZA6 braucht bei K₄ keine siebte Kante. RE1 gilt auf ganz R; FE sichert endliche Markierungsparameter, Affinität die nichtnulligen Nenner. RS6 gilt für beliebige vier Ω-Geraden. |
| R0 | trägt | E fehlt an den Außenknoten auch für c_E ≠ 0; sämtliche Defektterme sind dort proportional zu k_X. |
| R1 (N0–N3) | trägt mit Korrektur | Die lokale Koeffizientengleichung verwendet bereits die normierten u_j aus R0. Eine weitere Division ist nicht nötig; die Dimension und die Trägertypen stimmen. |
| R2 | trägt | Ergänzung zum Gleichheitsfall: Wenn f nichtnullig ist, verschwindet ker f, denn die drei Nachbarknoten können dann nicht auf eine Dreieckskante zeigen. |
| R3 | trägt | Die Projektion auf Λ, nicht diejenige auf die äußeren Geraden, ist hier die entscheidende Injektion. Vier äußere Paarzeilen sind nach RS6 unabhängig. |

**hergeleitet (Prosa)** — Gesamturteil: Die ganze K₄-Außenform von (6,3,1) entfällt im übernommenen Rahmen, ohne Annahme einer Defekt-Einheit und ohne die Rechnungen aus CC §3. Teilfrage 2 ist zulässig: Vier weitere Außenformen fallen unter einer präzisen zusätzlichen Parameterbedingung, die aber nicht aus SE1 folgt; bei gleichverteilten Dreiecksblättern reicht selbst die Verschiedenheit der Parameter nicht aus. Die folgenden lokalen Hindernisse sind keine Realisierungen des vollständigen SC/FE-Systems.

## 0. Lesestand

**übernommen (Quelle)** — Repo `Justus42/matmul-rank-n2m`, Zweig `main`, Commit [`3c12c5b3d1c789770fcfab39da0ae250b435e9a7`](https://github.com/Justus42/matmul-rank-n2m/commit/3c12c5b3d1c789770fcfab39da0ae250b435e9a7). Lesebasis (Pfade unter `erkundung/char2-allgemein/`, außer CLAUDE.md):

| Kürzel | Datei | Umfang, Blob |
|---|---|---|
| Auftrag | `claude/auftrag-chatgpt-gegenlesung-a9-se9.md` | zuerst, ganz |
| — | `CLAUDE.md` | ganz, `1152cc52` |
| CC | `claude/claudecode-a9-se9-system.md` | §§0–2, 4, 5, `e7d86ab7` |
| SE | `claude/chatgpt-a9-sechs-drei-eins.md` | ganz, `1e95031b` |
| RS | `claude/chatgpt-a9-r-hoechstens-sechs.md` | ganz, `c569d3fe` |
| ZA | `claude/chatgpt-a9-zwei-defekte-eine-ausnahme.md` | §1.3, `bffbc6aa` |
| RE | `claude/chatgpt-a9-rho3-ersatz.md` | §§1–3, `9ce2f048` |
| DQ | `chatgpt-a9-uomega7-defektgerade.md` | §§2–5, `d4f2451e` |

**hergeleitet (Prosa)** — Abschnittsgrenzen anhand der Überschriften ausgewählt; CC §3 und Anhang nicht ausgewertet. CC §§2.4, 4.2 berichten Rechnungen; diese sind kein Eingang der nachstehenden Schlüsse. Keine weitere oder gesperrte Datei geöffnet. Automatisch eingeblendeter früherer Gesprächskontext vorhanden, aber kein zusätzlicher mathematischer Eingang. SC/FE, FL/EI und die Paarraumdimension sieben werden als in den zugelassenen Texten formulierte Eingänge übernommen, nicht erneut aus den Brent-Gleichungen hergeleitet. Keine Rechnung, Feldsuche, externe Recherche, Profilarbeit, Lean, Subagent oder Fremdmodell. Die spezielle Lieferform (Justus legt die Datei ab) geht der allgemeinen Commit-/PR-Anweisung vor; keine Repository-Änderung.

## 1. Teilfrage 1: Kontrollpunkte

### 1.1 E1 bis E6

**übernommen (Quelle)** — Notation aus SE §0, RS §0, DQ C7–C15: V = ⊕ X_P, X_P = P²⊗G_P, P₀=1, G_P⊆(P^[2])⊥, dim V=17, dim X_P≤2. T,N sind blocktreu, M(x)=x²I+xT+N. D=Fk=ker B, K=supp k, D⁺=⟨k,Tk,Nk⟩ von Dimension drei. Die sechs Λ-Geraden haben genau drei Markierungen und die Rohpfadidentität h_L(x)=M(x)z_L=λ_L(xa_L+b_L)²⊗ν_L, ν_L=n_L^[2]. Die zehn Normalen sind kubisch unisolvent. E ist nichtdefekt, d_E=8, H₁,H₂,H₃ sind defekt und bei ρ=3 unmarkiert. Aus RS2 und SE1 folgt je eine E-Markierung jeder Λ-Gerade. In der K₄-Form sind die übrigen beiden Markierungen ihre Endknoten. Das gilt unabhängig von der Restverteilung und den d_H; insbesondere ist die K₄-Form nicht auf den in CC §1.1 zunächst gewählten leeren Kostenteilfall beschränkt.

**hergeleitet (Prosa)** — (E1/E2) Für eine reguläre nichtdefekte Gerade bilden die drei markierten Blocklinien eine Basis des dreidimensionalen U_L. Der Rohpfadanteil an einer Markierung P verschwindet an den beiden anderen Markierungsparametern und ist dort nicht identisch null. Nach FE sind beide Nullstellen endlich; der Leitkoeffizient ist daher nicht null. Die Markierungsrichtung ist folglich eine gemeinsame Eigenrichtung von T_P,N_P, und das monische Eigenpolynom hat genau diese beiden verschiedenen Nullstellen (DQ §5.1). An jedem K₄-Knoten sind drei verschiedene Markierungsrichtungen vorhanden, also sind beide Operatoren dort skalar. **Charakteristik 2:** Die quadrierten Normalen verschiedener Geraden sind nicht proportional, auch über nichtperfekten Körpern.

**hergeleitet (Prosa)** — Für jede Kante XY sind die beiden skalaren Wurzelmengen an X und Y verschieden; sie schneiden sich genau in dem Parameter ihrer E-Markierung. Die beiden anderen Wurzeln sind die verschiedenen Parameter der beiden Endknoten. Vier verschiedene Zweiermengen, die sich paarweise schneiden, haben ein gemeinsames Element: Ohne ein solches müssen drei bereits die Form {u,v}, {u,w}, {v,w} besitzen, und keine vierte verschiedene Zweiermenge schneidet alle drei. Daher gilt ZA6 mit M_X(x)=(x+α)(x+γ_X)I und paarweise verschiedenen γ_X≠α sowie τ_{XY,X}=γ_Y. **Charakteristik 2:** Die Linearfaktoren werden mit Plus geschrieben. Der Beweis benutzt nur die sechs K₄-Kanten, nicht die Blattkante aus ZA5. Alle für R1 nötigen τ an einem Knoten sind also verschieden.

**hergeleitet (Prosa)** — (E3) RE §1, RE1, quantifiziert über jedes c∈R; die Herleitung geschieht vor dem Abspalten der Nichtinzidenzanteile, ohne Auswertung eines Operators. Für den festen zulässigen Liftindex i_L gilt F_{L,P}=1+(x+b_{L,0})(P_i+a_{L,i})/(b_{L,i}+a_{L,i}b_{L,0}). Auf L ist dies (x+τ_{L,P})/(τ_{L,P}+b_{L,0}). Die FE-Eigenschaft [a_L] kein Y-Punkt macht τ endlich, und P₀=1 erzwingt τ+b₀≠0. **Charakteristik 2:** Pluszeichen entsprechend der Liftwahl. Es gibt keine Beschränkung auf Einheitsrelationen, c_E=0 oder einen einzigen Defektterm. RE5 entsteht durch den Quotienten nach Fk_P und gilt ebenfalls auf ganz R.

**hergeleitet (Prosa)** — (E4) Aus DQ C9 und C13: Bei ρ=3 haben die defekten Geraden keine Markierungen; jeder Zweierblock auf H wäre hingegen markiert. H meidet also alle Zweierblöcke, insbesondere die Außenknoten. Auf jedem dieser Knoten liefert A_{n_H}z_H=s_H k die Identität z_{H,X}=s_Hk_X/n_H(X) mit nichtnulligem Nenner (auch für k_X=0). Für E gilt A_{n_E}z_E=0, also z_E∈X_E. Keiner der vier Außenknoten liegt auf E. (E5) Die Paarraumdimension sieben aus RS §0/RS3 liefert dim R=3.

**hergeleitet (Prosa)** — (E6) RS §1.3 enthält die stärkere Form von RS6, die R3 braucht: jede Auswahl von höchstens vier verschiedenen Paarzeilen ist unabhängig. Kurze Kontrolle: In einer minimalen Relation der Zeilen λ_L(a_L,b_L)⊗ν_L mit höchstens vier Gliedern hat der letzte Faktor Rang mindestens zwei. Bei eindimensionalem Relationsraum der letzten Faktoren erzwingen alle Funktionale auf F⁶ proportionale Rahmenpaare, also gleiche Geraden. Ist dieser Relationsraum größer, bleibt nur der Viererfall mit Rang zwei. Die ursprünglichen Normalen haben ebenfalls Rang zwei (ihre Minoren quadrieren sich, **Charakteristik 2**), die Geraden konkurrieren in Q. Projiziert man beide Rahmenvektoren modulo FQ, so erhält man in jeder Komponente bis auf Skalar die binären Kubikauswertungen der vier verschiedenen Normalenrichtungen. Diese sind durch projektive Interpolation unabhängig. Pro Gerade ist mindestens einer der beiden projizierten Rahmenvektoren nichtnullig, da a_L,b_L die Gerade aufspannen. Also sind alle Koeffizienten null. Das Argument gilt auch für Nicht-Y-Schnittpunkte; eine q-Relation allein wäre dort nicht ausreichend. RS6 wird nicht als bloße Untergrenze der äußeren Träger gelesen.

**hergeleitet (Prosa)** — Urteil E1–E6: trägt unter den genannten Eingängen.

### 1.2 R0: volle Knotengleichung

**hergeleitet (Prosa)** — An einem Außenknoten X bleiben von Λ genau die drei markierenden Kanten XY; unmarkierte Λ-Komponenten fehlen nach der Basiszerlegung von U_L. RE1 liefert

\[
 \sum_{Y}c_{XY}(x+\gamma_Y)u_{XY}=B_X(c;x)k_X,
 \qquad u_{XY}=z_{XY,X}/(\gamma_Y+b_{XY,0}),
\]

mit B_X=d_c+Σ_H c_H s_H F_{H,X}/n_H(X). **Charakteristik 2:** Plus beim Umstellen der Defektterme. E trägt nichts bei, unabhängig von c_E; die übrigen Defekte dürfen gleichzeitig aktiv sein. Die Gleichung gilt auch, wenn X∉K und die rechte Seite daher null ist. Die drei u sind paarweise unabhängig, nicht gemeinsam unabhängig. Urteil: trägt. Insbesondere braucht man nicht erst RS7 für rein defekte Relationen zu verallgemeinern, sondern benutzt unmittelbar RE1.

### 1.3 R1: lokale Systeme N0–N3

**hergeleitet (Prosa)** — N0: Für κ=0 müssen sowohl (a_j) als auch (γ_j a_j) in der eindimensionalen Relationsgeraden der drei u_j liegen. Deren nichtnullige Elemente haben vollen Träger. Ein nichtnulliges a erzwingt deshalb gleiche γ_j, entgegen ihrer Verschiedenheit. Für κ≠0 genügt der Quotient nach Fκ: Mit η_j als Bildern der u_j in einer festen Quotientenbasis gelten Ση_j a_j=Σγ_j η_j a_j=0. Höchstens ein η_j ist null. Sind alle η_j nichtnullig, hat das System Rang zwei, und seine Kerngerade hat vollen Träger, weil je zwei Spalten (1,γ_j) unabhängig sind. Das ist N1/N2; der in CC angegebene Kernvektor mit den drei Differenzen (hier Summen, **Charakteristik 2**) stimmt. Ist η_j=0, so sind die beiden anderen Spalten unabhängig; nur a_j bleibt frei (N3). Die Quotientengleichung ist äquivalent zur Existenz des linearen b(x), denn beide Polynomkoeffizienten liegen in Fκ. Keine weitere Bedingung an b nötig für dieses notwendige lokale Lemma.

**hergeleitet (Prosa)** — Urteil: trägt mit kleiner Notationskorrektur. In R0 sind u_j bereits durch den τ+b₀-Nenner normiert; auf sie wird R1 direkt mit a_j=c_j angewandt. Die am Ende von R1 genannte erneute Umskalierung ist überflüssig (bei unnormierten Richtungsvektoren wäre sie zulässig). Alle vier Systeme sind durch Prosa erledigt; keine Kontrolle der rechnerischen Kodierung oder Ausgaben beansprucht.

### 1.4 R2: Paarung und Dreieck

**hergeleitet (Prosa)** — Wenn kein Knoten eine voll getragene Kerngerade hat, ist jede nichtnullige Kante an beiden Enden die jeweils einzige erlaubte Kante. Diese Kanten bilden eine Paarung, also dim N≤2. Hat X eine volle Kerngerade, definiert dessen gemeinsamer Skalar f:N→F einen linearen Funktionalwert. Im Kern verschwinden alle Kanten an X. Von den drei übrigen Knoten können nur gegenseitig aufeinander zeigende Einheitsgeraden eine nichtnullige Kante im gegenüberliegenden Dreieck tragen. Höchstens eine solche Kante ist möglich, also dim ker f≤1 und dim N≤2.

**hergeleitet (Prosa)** — Ergänzung zum Gleichheitsfall: Ist f≠0 als Funktional, gibt es einen Vektor mit allen drei X-Kanten aktiv. Jeder Nachbarknoten muss diese jeweilige Kante zulassen; er kann also nicht auf eine andere Kante zeigen. Folglich ist ker f in diesem Fall null. Ist f=0, bleibt dim N≤1. Damit kann dim N=2 nur ohne voll getragenen Knoten bei einer perfekten Paarung auftreten. Urteil: trägt. Für R3 reicht schon die schwächere, in CC unmittelbar hergeleitete Schranke zwei.

### 1.5 R3: Injektivität und Ausschluss

**hergeleitet (Prosa)** — Ein c∈R mit c|_Λ=0 wäre eine Relation unter den vier äußeren Zeilen H₁,H₂,H₃,E, die nach E6 unabhängig sind. Also ist p_Λ:R→F^Λ injektiv. Sein Bild hat Dimension drei und liegt nach R0/R1 in N von Dimension höchstens zwei. Widerspruch. Urteil: trägt. Weder LR10 für diese Injektion noch eine Defekt-Einheit, SE2–SE9, ein bestimmtes β, d_H=0 oder eine Bedingung an J sind nötig. Die gesamte K₄-Form ist verworfen, nicht nur der in CC §1.1 gewählte Teilfall. Abbruchregel erlaubt Teilfrage 2.

## 2. Teilfrage 2: Reichweite auf die fünf übrigen Außenformen

**hergeleitet (Prosa)** — R0 und R3 bleiben für sämtliche SE1-Formen gültig, wenn an jedem Zweierblock alle dort markierenden Kanten (einschließlich Blattkanten) verwendet werden. Die lokale Quotientengleichung ist Σ c_j(x+τ_j)u_j=0 mod Fk_X. Für d=2,3,4 paarweise unabhängige Richtungen und paarweise verschiedene τ gilt: bei k_X≠0 hat die Koeffizientenmatrix für d≥3 Rang zwei (mindestens zwei nichtnullige Quotientenbilder); bei d=2 mindestens Rang eins. Bei k_X=0 gelten mindestens dieselben Ränge. Also dim N_X≤1 für d=2,3 und ≤2 für d=4; bei d=3 gelten genau die R1-Trägertypen, bei d=4 sinkt die Schranke auf eins, wenn eine Kantenkoordinate vorab null ist (R1 für die drei verbleibenden). Für d=2 gilt dim N_X≤1 sogar ohne Verschiedenheit der τ. An Einerblättern werden keine zusätzlichen Bedingungen benötigt.

**hergeleitet (Prosa)** — Die folgenden Ausschlüsse sind exakt, aber für die vier mit „bedingt“ markierten Formen ist die jeweils vorausgesetzte Parameterverschiedenheit noch ein zusätzlicher Eingang, nicht SE1:

| Außenform (SE1) | R1/R2-Variante | Reichweite |
|---|---|---|
| K₂, Blätter 3+2 | Zentren A,B (Grade 4,3) decken alle Kanten; lokale Dimensionen ≤2,≤1 | bedingt: verschiedene τ an A,B |
| K₃, Blätter 2+1+0 | dieselbe Überdeckung durch die Zentren der Grade 4,3 | bedingt: verschiedene τ an diesen beiden Zentren |
| K₄−e, Blatt am Grad-3-Knoten des inneren Graphen | die beiden inneren Grad-3-Knoten decken alle Kanten, jetzt Grade 4,3 | bedingt: verschiedene τ an diesen beiden Zentren |
| K₄−e, Blatt am Grad-2-Knoten des inneren Graphen | drei Grad-3-Knoten und ein Grad-2-Knoten; siehe unten | bedingt: verschiedene τ an den drei Grad-3-Knoten |
| K₃, Blätter 1+1+1 | drei unabhängige Blattachsen bleiben möglich | selbst bei verschiedenen τ kein Ausschluss durch die bloßen Zweierblockquotienten |

**hergeleitet (Prosa)** — Für die ersten drei Zeilen: Wenn der eindimensionale B-Raum eine nichtnullige AB-Koordinate zulässt, bestimmt diese gemeinsame Koordinate den gesamten B-Anteil; somit dim N≤2. Andernfalls erzwingt AB=0 am A-Knoten die verbesserte Schranke eins, plus höchstens eins an B. Die beiden Knoten decken alle sechs Kanten ab, daher bleibt keine weitere freie Koordinate.

**hergeleitet (Prosa)** — Vierte Zeile: Benenne die fehlende Kante CD und die Blattkante CZ. A,B,C haben Grad drei, D Grad zwei. Die Projektion auf die Kantensterne von A,B hat Rang höchstens zwei; ihr Kern liegt in der CZ-Achse. Ist dieser Kern null, reicht die Schranke. Sonst muss der lokale C-Raum genau die CZ-Achse sein, mithin AC=BC=0 für alle Vektoren. A und B lassen dann nur Einheitsachsen zu (oder null). Ist AB aktivierbar, müssen beide auf AB zeigen und neben CZ bleibt nur AB. Andernfalls bleiben AD,BD, deren gemeinsamer Koeffizientenraum am D-Knoten höchstens eindimensional ist, plus CZ. Somit auch hier dim N≤2. Dies ist ein rein symbolisches Graphenlemma, keine generische Rangfeststellung.

**hergeleitet (Prosa)** — Die fehlende Kontrolle der Parameterkollisionen ist wesentlich, nicht bloß eine offene Gegenlesung der Tabellenwerte. Für K₂ wähle symbolisch Wurzelmengen {u,v},{u,w} (u,v,w verschieden); alle Zielparameter am ersten bzw. zweiten Zentrum können im lokalen Schema w bzw. v sein. Blattkanten benutzen die beiden Wurzeln ihres Zentrums an den beiden anderen Markierungen. Dann liefern die Quotienten nur je eine Zeile, also dim N≥4. Für K₃ (2+1+0) sind die Wurzelmengen {u,v},{u,w},{v,w} möglich; alle Zielparameter je Zentrum sind die jeweils fehlende dritte Wurzel. Bei nichtnulligem k an den drei Zentren entstehen höchstens drei Quotientenzeilen für sechs Kanten. Diese Zuordnungen erfüllen den lokalen EI-Wurzelvergleich, nicht notwendig die vollständige Rahmengeometrie.

**hergeleitet (Prosa)** — Auch beide K₄−e-Formen besitzen ein exaktes Hindernis gegen einen Schluss allein aus den Quotientenzeilen, wenn Parameterkollisionen zugelassen werden. Sei CD die fehlende Kante, seien r_A,r_B,r_C,r_D die Wurzelmengen {u,v},{u,w},{v,w},{v,w}. Für jede vorhandene innere Kante ist die Schnittwurzel der E-Parameter und die jeweils fehlende dritte Wurzel der Zielparameter am Knoten; alle τ je Knoten sind daher gleich. Die Blattkante übernimmt die zwei Wurzeln ihres Ansatzknotens an den beiden anderen Markierungen. Es gibt nun nur eine Quotientenzeile je Zweierblock. Nenne Z den Blattpunkt, außerhalb der inneren Kantengeraden gewählt. Wähle lokal k_X in Richtung X²⊗n_{XZ}^[2] an jedem Zweierblock X. Der Quotient kann dann durch Auswertung des letzten Faktors an Z^[2] beschrieben werden. Die Blattspalte wird dabei am Ansatzknoten null. Für eine innere Kante XY sind die u aus R0 gerade die Blockanteile des Lifts v_L aus RS1: Auf Markierungen gilt v_{L,P}=z_{L,P}/(τ_{L,P}+b_{L,0}). Schreibe u_{L,X}=s_{L,X}X²⊗ν_L und entsprechend an Y. Aus π₀v_L=0 und der dritten Markierung auf E folgt n_E(X)s_{L,X}+n_E(Y)s_{L,Y}=0. Multipliziert man jede lokale Quotientenzeile mit n_E(X), so stimmen daher die beiden Koeffizienten jeder inneren Kante überein; die Blattspalte bleibt null. Die Summe der vier Zeilen verschwindet (**Charakteristik 2**). Somit ist der Rang höchstens drei und dim N≥3 in diesem lokalen Schema. Das gilt für beide möglichen Blattansätze. Es werden nur geometrische Richtungen, der Fernvektorkontraktionsschluss und symbolisch konsistente lokale Wurzelmengen benutzt; insbesondere ist hier kein k∈ker B oder vollständiger Defektpfad konstruiert. Diese Gegenkontrolle zeigt, warum auch für die letzte Zeile von CCs generischer Tabelle kein universelles Graphenlemma mit beliebigen τ aus den Quotientenzeilen allein folgen darf.

**offen** — Für K₃ mit drei Blättern (1+1+1) bleibt sogar bei verschiedenen τ der Typ, in dem alle drei Zentren zu K gehören und k_X jeweils in Blattrichtung liegt. R1 gibt dann genau drei Blattachsen als N; die Injektion p_Λ von Dimension drei widerspricht dem nicht. Der fehlende Satz muss diese drei frei erscheinenden Achsen über die vollen Blockgleichungen koppeln, beispielsweise die RE1-Kompensationspolynome auf K, die Einerblätter, die E-Projektion oder die äußeren Koeffizienten. Für die anderen vier Formen genügte als neuer Eingang die oben bezeichnete Parameterverschiedenheit, alternativ ein Ausschluss der verbleibenden rangarmen Kollisionstypen mit genau solcher zusätzlicher Kopplung. Ohne diesen Eingang beanspruche ich keinen weiteren unbedingten Formenausschluss. Die Beispiele sind Hindernisse für die lokale Schlussform und keine Gegenmodelle des Gesamtproblems.

**hergeleitet (Prosa)** — Bilanz: ein vollständiger konditionaler Ausschluss der K₄-Außenform, vier exakte bedingte Fortsetzungen und ein struktureller Rest bei gleichverteilten Dreiecksblättern. Die Reichweitenargumente sind neue Prosa und benötigen ihrerseits Gegenlesung. Keine Untersuchung anderer Tripel, keine Rechnung, keine Profilarbeit, keine Repository-Änderung und kein Statuswechsel.
