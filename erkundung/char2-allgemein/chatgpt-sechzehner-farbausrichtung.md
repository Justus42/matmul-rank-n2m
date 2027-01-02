Außerhalb der Stufen, ungeprüft, kein Status.

Hinweis des Begleitchats: Wörter wie „geprüft“ oder „behauptet“ in diesem Bericht bezeichnen Dots eigene Einordnung, keinen Status nach Abschnitt 5 des Protokolls; den Status setzt Justus.

# Sechzehnersatz: erzwungene Farbausrichtung am straffen 11k-Rand

Lesestand [main 672051471e353b556f3060c4203c3a9ac469733b](https://github.com/Justus42/matmul-rank-n2m/commit/672051471e353b556f3060c4203c3a9ac469733b), 2. Januar 2027 (#2278: Gruppenpreis im Repo abgelegt, Gegenlesung durch Opus beauftragt). Fortsetzung `N2M_SECHZEHN_DEFEKTPREIS_DOT.md`. Nur lesender Zugriff, keine Veröffentlichung. H = hergeleitet, N = nachgerechnet, Ü = übernommen, V = vermutet. Die neuen Aussagen sind behauptet; Rang-/Rechenprüfer geprüft. Gegenlese dieser Lieferung und Lean fehlen.

## Ergebnis

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **FA: Im straffen Gleichheitsrest m=11k mit k>0 sind die Ausnahme-Farbzerlegungen zwangsläufig simultan ausgerichtet.** | H | beliebige Breite und k; voller Normalenträger der Relation nicht vorausgesetzt |
| **Der gesamte straffe Gleichheitsrest m=11k fällt.** | H/Ü | kein D=0- oder Farb-Ausrichtungs-Eingang mehr |
| **QFA: Quantitativer Ersatz für die Ausrichtung, auch bei nichtverschwindendem Restdefekt.** | H | alle straffen Verfahren; Rangbudget über den Restgraphen, die Normalenkomplementräume und Farbüberlappungen |
| **Uniform m≥(11+1/2.300.000)k im gesamten straffen Fall. Im Restgraphen D_R=0 sogar m≥(11+3/44800)k.** | H/N/Ü | straff, Punktdefekt zulässig; die erste Schranke gilt auch mit abspaltbarer gemeinsamer Punktbreite |
| Damit **strikte Körpertrennung innerhalb der straffen binären Klasse**: r/m≥5−1/(11+1/2.300.000)>54/11. | H/Ü | nicht auf die nichtstraffe Klasse übertragbar |
| Allgemeiner Sechzehnersatz | offen | insbesondere nichtstraffer und affiner Punktdefektrand; keine neue unbedingte Steigungszahl |

**Wichtig:** Die numerische Lücke der uniformen straffen Schranke ist mit rund 3,6·10⁻⁹ gegenüber 54/11 winzig. Das Resultat ist qualitativ: Erstmals muss man die gemeinsame Farbzerlegung am kritischen Rest nicht als Hypothese einführen. Die quantitative Rechnung ist absichtlich grob und ersetzt die vorherige Gleichheitsfall-Hoffnung durch einen tatsächlichen Spalt unabhängig von der Breite. Weiterhin liegt 79/16 erheblich höher.

## 1. Eingänge und Restgraph

[Ü] Notation: r=5m−k, straff heißt σ₁=σ₂=σ₃=0, dann V₀=D₁⊕D₂⊕D₃ direkt, dim V₀=2m−k; die Ω-Klassen bilden eine Basis des Quotienten E/V₀. Runde III: Sechzehnersatz im punktdirekten straffen Fall, GP. Runde IV: Preis ST16⁺, gesamte straffe 11k-Schranke und Abspaltung gemeinsamer Ω-Punktbreite. Nacht VIII, `N2M_STEIGUNG_HILBERT_MODUL_DOT.md` §§3–5: maximaler gemeinsamer Transporterraum dimension n=3k+e. Seine gemeinsame Auswertung F:X→V⊗H ist surjektiv, H hat Dimension n, Z=ker F hat Dimension z=m−3n. Jeder Pfadwert am Punkt P projiziert zu P⊗h. Auf einer Ω-Stelle t verwenden alle drei Punkte denselben h_t. Die Normalentensoren n_t⊗h_t spannen ganz V⊗H. Der Pfadraum projiziert auf Sym²(V)⊗H (Dimension6n). Diese Strukturlemmata wurden laut #2278-Log in der Gegenlesung #2276 geprüft, mit dortigen Präzisierungen. Wir verwenden die unbedingten Rang- und Restgraphformeln, nicht die noch offene MRD-Gegenlesung als bereits abgeschlossen.

Definiere D_R=V₀∩(V⊗Z), d=dim D_R=2z−k≥0. Sei U⊂Z der gemeinsame rechte Koeffizientenspann von D_R, u=dim U≤3d. Nach Quotientieren von U entsteht ein Graph **ohne** solchen Restdefekt:

    X′ = X/U = (V⊗H) ⊕ Z′,  dim Z′ = z′=z−u,
    V₀′ = Graph φ : Sym²(V)⊗H → V⊗Z′.

Die Bilder D_c′ der Farbspannen können sich jetzt schneiden. Schreibe

    ξ′=Σ_c dim D_c′−dim V₀′ ≤ d.

Letzte Abschätzung: Der Kern der Projektion auf V₀ ist genau D_R; auf jedem D_c geht ein (nichtnegativer) Teil davon verloren, und vorher war die Summe direkt. Die Projektion von V₀′ auf Sym²(V)⊗H ist bijektiv. Die Transporterkoeffizienten h_t und die Normalentensor-Vollständigkeit ändern sich beim Quotientieren nach U nicht.

Für jeden Punkt P sei H_{P,c} der Spann der projizierten h aller Pfadwerte an P in Farbe c (Ω und Y), H_P=Σ_c H_{P,c}. Das Quadrat P² bezeichnet P⊗P in Sym²(V). Die sieben P² spannen einen Sechserraum mit einziger Relation Σ P²=0. Weil Σ_P P²⊗H_P den ganzen Sym²(V)⊗H aufspannt, folgt

    H=H_* ⊕ ⊕_P H^(P),   H_*=∩_P H_P,  a_H=dim H_*,
    H_Q=H_*⊕ ⊕_{P≠Q} H^(P).                                (1)

Kurzbeweis: Der Kern der Summation der sieben Quadrat-Punkträume ist genau H_*, mit gleichem h an jedem Punkt. Daher Σ dim H_P=6n+a_H. Die Annullatoren M_P=H_P^⊥ haben Dimensionssumme n−a_H und Summenrang ebenfalls n−a_H, sind also direkt. Dualisiere eine ergänzte Basis.

[Ü/H] Für h∈H_Q schreibt sich φ(Q²⊗h)=Q⊗f_Q(h). Die Relation der P² zwingt für h∈H_* die affine Hamming-Form f_P(h)=L_h P+c(h), mit c:H_*→Z′. Auf H^(P) sind nur sechs Werte f_Q definiert. Ihre vier Liniensummen auf den Normalen n mit n·P=1 haben Summe null und sind deshalb n·v_P(h) für eine eindeutig bestimmte lineare Abbildung v_P:H^(P)→V⊗Z′. Für ein Ω-Koeffizient h=h_*+Σ h_P auf n gilt folglich

    h_P=0 falls n·P=0,
    c(h_*) + n·Σ_P v_P(h_P)=0.                            (2)

Der Konstantentransport c ist surjektiv. Dies ist Nacht VIII, §4.1; hier die Argumentform zur Sicherheit: Ein Funktional auf Z′, das c annulliert, annulliert wegen (2) und voller Normalentensorspanne auch sämtliche v_P. Die skalaren sechs Werte auf jedem Ausnahmesektor erfüllen dann die vier Fano-Liniensummen und erweitern sich zu einer linearen Punktfunktion (die vier Geraden außerhalb eines Punktes haben die Pasch-Inzidenz). Auf H_* sind sie bereits linear. Zusammengesetzt ergibt dies eine globale Sektionsänderung; die entsprechende nichtnullige Restkoordinate aller Pfadwerte würde verschwinden. Deren rechte Werte spannen aber die ganze projizierte Breite (auch die beiden Y-Rechtswerte werden von den beiden nichtfehlenden Farben erfasst); Widerspruch. Somit a_H≥z′. Auch der alte lineare Syzygienpreis (E) aus VIII §4.2 gilt:

    e ≥ a_H−d_nl+e_D ≥ a_H−d,     also a_H≤e+d.            (3)

Er entsteht aus der alternierenden Dreiertensor-Syzygie, auf dem gemeinsamen Sektor bis auf die d_nl nichtlokalen Resthindernisse; es handelt sich nicht um die neue Gruppengleichung GP.

## 2. Der bislang fehlende Ausrichtungsmechanismus [H]

Zunächst die scharfe Ecke: straff, m=11k, k>0. Runde IV liefert z=k/2, e=z, n=7z, d=u=ξ′=0, somit a_H=z und c:H_*→Z ist bijektiv. Setze E_P=H^(P) und E_exc=⊕ E_P.

Für eine Normale n sei W_n=⟨h_t:n_t=n⟩. In der graphischen Lage ist der Klassentensor einer Kombination von Stellen derselben Normale durch deren aufsummiertes h bestimmt: Wenn dieses h null ist, verschwinden beide rechten Wertsummen, denn ihre Pfadtensoren liegen im Graphen und haben Projektion null. Klassenunabhängigkeit erzwingt die Unabhängigkeit der h_t innerhalb jeder Normale. Insbesondere Σ dim W_n=o=24z.

Sei (widetilde W_n) der gesamte Raum, der (2) erfüllt. Wegen c bijektiv projiziert er isomorph auf

    E_n=⊕_{P:n·P=1} E_P.

Jeder Ausnahmesektor kommt in vier Normalen vor. Deshalb Σ dim (widetilde W_n)=4·6z=24z=o. Da W_n⊆(widetilde W_n), gilt notwendigerweise **W_n=(widetilde W_n) für jede Normale.** Das ist die fehlende Maximalität in den älteren Restgraph-Angriffen.

Direkte Farben liefern Punktprojektoren T_{Q,c} auf H_Q mit Bildern H_{Q,c}. Ihr gemeinsames System auf H_* ist unabhängig von Q: Die Zerlegung der einzigen Sieben-Punkt-Quadratrelation in die direkten Farbspannen beweist das. Schreibe die auf dem Ausnahmequotienten induzierten Projektoren als (ar T_{Q,c}). Für Q⊥n gilt T_{Q,c}(W_n)⊆W_n, und auf W_n sind die neun Projektoren der drei Punkte gleichzeitig diagonal (Basis h_t an der Normalen). Also erhalten die (ar T_{Q,c}) die E_n für n⊥Q. Für Q sind die Paar-Sektoren E_P⊕E_{P+Q}, P≠Q, die drei paarweisen Schnitte der drei E_n für n⊥Q. Deshalb können die (ar T_{Q,c}) zunächst nur innerhalb dieser Paare mischen.

Nun fixiere eine Normale n. Ihre vier Ausnahmepunkte P mit n·P=1 bilden vier E-Summanden. Die drei Punkte Q auf der Geraden n liefern die drei verschiedenen perfekten Paarungen dieser vier Punkte: Partner zu P ist P+Q. **Jeder außerdiagonale Block E_P→E_R kann damit in genau einem der drei Projektoren (ar T_{Q,c}) (bei fester Farbe c) auftreten.** Doch die Summe dieser drei Projektoren ist auf E_n genau I. Jeder außerdiagonale Block muss daher null sein. Da jedes Q≠P in zwei Normalen liegt, die P auslassen, folgt

    ar T_{Q,c}(E_P) ⊆ E_P    für alle Q≠P,c.            (3a)

Jetzt auf E_P fest: die sechs Punkte Q≠P sind in drei komplementäre Paare {Q,Q+P} organisiert. Für Q,R aus verschiedenen Paaren liegen sie gemeinsam auf einer Normalen, die P auslässt, also kommutieren ihre Projektionen. Für komplementäre Punkte Q,Q+P wähle ein anderes Paar R,R+P. Aus der Summe der Farbprojektoren auf den beiden Geraden (Q,R,Q+R) und (Q+P,R+P,Q+R) folgt

    ar T_{Q,c}+ar T_{Q+P,c}=ar T_{R,c}+ar T_{R+P,c}.

Daher kommutiert (ar T_{Q,c}) auch mit jeder Farbe des komplementären Punktes: auf der rechten Seite stehen Projektionen von anderen Paaren, und am Punkt Q selbst kommutieren die Farben. Alle 18 Idempotente auf E_P sind somit simultan diagonalisierbar, über F₂ selbst. Auf einem gemeinsamen Eigenvektor muss jede der vier Geraden außerhalb P die drei Farben einmal treffen. Daraus folgt, dass Q und Q+P dieselbe Farbe haben und die drei Punktpaare verschiedene Farben (jede Paar-Auswahl ist mit den anderen Paaren benachbart). Das ist exakt die bisher vorausgesetzte **Ausrichtung** des Restgraphen aus Nacht VI §5.

Es bleibt die dortige Farbgleichung, die ich in §3.4 unten mit Fehlerbudget nochmals herleite. In der jetzigen exakten Lage hat sie kein Fehlerbudget: die gemeinsamen Koeffizienten h_* aller Ω-Stellen wären eine einzige feste lineare Funktion ihrer Ausnahmekoeffizienten. Ihr Spann hätte dann Dimension höchstens dim E_exc<n, gegen die volle Normalenspanne. Da H_*≅Z≠0, ist der Gleichheitsfall ausgeschlossen.

## 3. Quantitative Ausrichtungsbescheinigung QFA [H]

Der vorige Gedanke lässt sich mit endlich vielen Rangcuts stabil machen; man braucht keine Klassifikation fast kommutierender Matrizen. Die Konstante ist grob. Wir bleiben straff, lassen aber d>0, a_H>z und alle Farbüberlappungen nach Quotientierung zu.

### 3.1 Kosten in den Normalen

W_n bleibt der Spann der h_t der Normale n, und (widetilde W_n) der Kompatibilitätsraum (2). Weil c:H_*→Z′ surjektiv ist,

    dim widetilde W_n = a_H−z′+dim E_n.

Nach Quotientieren von U ist die Klassendefektdimension genau 3u−d (die ursprünglichen o Klassen waren eine Basis, ihre Bilder spannen weiterhin; die Breite sinkt u und der Pfadrang d). Innerhalb einer Normalengruppe liegt jeder lineare h-Kern in diesem neuen Klassenkern (Nullgraph wie zuvor). Die sieben auf disjunkten Stellen unterstützten Kerne sind direkt. Also

    Σ_n dim W_n ≥ o−(3u−d)=3n+3z′.

Schreibe q_n=dim (widetilde W_n)−dim W_n, q=Σ q_n; damit

    q ≤ n+3a_H−10z′.                                      (4)

### 3.2 Kosten der Farbüberlappungen

Wähle für jedes P eine direkte Zerlegung (H_P=oplus_c H_{P,c}^circ) in Unterräume (H_{P,c}^circ⊂H_{P,c}) (wähle eine Basis aus den drei Spannen). Setze (eta_P=sum_cdim H_{P,c}−dim H_P). Die Summe der Absenkungen an P ist η_P. Es gilt die verschärfte Punkt-Überlappungszählung

    Σ_P η_P ≤ 7ξ′/6.                                      (5)

Beweis: Die lokalen Farbrelationen an P bilden einen Raum R_P⊂H³, dim R_P=η_P. Die Tensoren P²⊗R_P liegen im globalen Farbrelationsraum (Dimension ξ′). Wegen der einzigen Relation der sieben P² hat ihre Summe Rang Ση_P−dim∩R_P ≥ (6/7)Ση_P. Das ist der Faktor 7/6, nicht 7/3 des unquadrierten Punktraums.

Die dazugehörigen Punktprojektoren T_{Q,c} zerlegen H_Q. Für h∈H_* betrachte die drei Summen Σ P²⊗T_{P,c}h; zusammen sind sie eine Farbüberlappungsrelation. Ihr Kernel H_*^0⊂H_* hat Kodimension höchstens ξ′. Auf ihm sind T_{P,c} unabhängig von P. H_*^0 ist unter diesen Projektoren invariant: ein gemeinsamer Farbteil gehört an jedem Punkt zur selben gewählten Farbfläche, daher sind seine weiteren Projektionen die Identität in dieser Farbe und sonst null. Schreibe (a_0=dim H_*^0≥a_H−ξ′), zerlege H_*^0 in drei reine Farben und ergänze es in H_*.

Für jede geordnete Rahmenorientierung e sei W_e der Spann der tatsächlichen h_t dieser Orientierung. Schneide W_e auf die drei gewählten direkten Farbflächen an seinen drei Punkten und darauf, dass der gemeinsame Anteil in H_*^0 liegt. Nenne das Ergebnis W_e^0. Der gesamte Dimensionsverlust über alle 42 Rahmen ist höchstens

    B_bad = 6Σ_P η_P +42ξ′ ≤49ξ′.                        (6)

Denn jede Box (P,c) tritt in 6 Rahmen auf, und der Schnitt auf H_*^0 kostet pro Rahmen höchstens ξ′. Setze W_n^0=Σ_{e auf n} W_e^0, F_n=pi_exc(W_n^0)⊂E_n. Die Summe der Kodimensionen von F_n in E_n ist höchstens q+B_bad. Auf W_n^0 wirken die Punktprojektoren als echte Rahmenfarben (0 oder I auf jedem der Teilräume); sie kommutieren und erfüllen alle Rahmenorthogonalitäten und -summen. Auf F_n gelten dieselben Identitäten für die induzierten Ausnahmeoperatoren: Der bei einer Liftwahl mögliche gemeinsame Unterschied gehört zu H_*^0, das erhalten wird, also verschwindet er nach Ausnahmeprojektion. Formal definiere (ar T_{Q,c}=pi_{m exc} T_{Q,c}|_{oplus_{P≠Q}E_P}); auf F_n mit Q⊥n ist das die induzierte Abbildung.

### 3.3 Große exakt ausgerichtete Teilräume

Fixiere einen Ausnahmepunkt P und setze

    G_P^0 = E_P ∩ ⋂_{n:P·n=1} F_n,
    q_P = Σ_{n:P·n=1} codim_{E_n} F_n.

Kodimension ≤q_P. Für v∈G_P^0 und Q≠P gilt bereits (ar T_{Q,c}v∈E_P). Denn (ar T_{Q,c}) erhält die beiden F_n, deren Normalen Q enthalten und P auslassen; also liegt das Bild im jeweiligen Paar E_P⊕E_{P+Q}. Auf einer der beiden Normalen addieren sich für feste Farbe c die drei zugehörigen Operatoren zu I auf F_n. Ihre drei verschiedenen Partner zu P verhindern wie in §2 alle außerdiagonalen Beiträge. Dieser Schluss gilt auf G_P^0, ohne dass G_P^0 selbst invariant sein muss.

Wähle jetzt eine der vier Geraden außerhalb P, mit Punkten Q₁,Q₂,Q₃. Die Projektionen am ersten und zweiten Punkt reichen zur gemeinsamen Rahmenselektion auf diesem F_n, weil die dritte Farbe dann feststeht. Definiere auf E_P die Diagonalblock-Operatoren A_{Q,c}=(pi_{E_P}ar T_{Q,c}|_{E_P}). Schneide E_P auf G_P^0 und die Urbilder von G_P^0 unter den drei A_{Q₂,c} und den sechs Produkten A_{Q₁,d} A_{Q₂,c} mit d≠c. Das kostet höchstens (1+3+6)q_P=10q_P. Nenne den erhaltenen Raum L_P.

Für x∈L_P stimmen diese Produkte mit den wirklichen Rahmenprojektoren auf F_n überein (die Zwischenwerte liegen in G_P^0). Auf F_n kommutieren sie. Ihre sechs Bilder, deren Summe x ist, liegen alle wieder in G_P^0 und sind gemeinsame Eigenvektoren der Projektionen an Q₁,Q₂,Q₃, mit drei verschiedenen Farben. Auf einem solchen Eigenvektor wirken auch die gegenüberliegenden Punkte Q_i+P in genau derselben Farbe: Für eine feste Farbe c wähle den Vertreter Q_j mit Eigenwert1. Für i≠j liegt Q_j mit Q_i+P auf einer Geraden außerhalb P; Orthogonalität auf deren F_n erzwingt dort Eigenwert0 am Q_i+P. Die Differenzen der Projekte an jedem gegenüberliegenden Paar sind aufgrund der vier Liniensummen auf G_P^0 gleich (wie in §2). Also sind sie sämtlich null, auch am Paar j. Dies benutzt ausschließlich echte Projektionen auf den jeweiligen F_n.

Sei E_P^good der Spann dieser sechs Bilder von L_P. Er besitzt eine gemeinsame Eigenbasis der sechs Punktfarbprojektoren, und gegenüberliegende Punkte haben dieselbe Farbe. Weil die sechs Bilder sich zur Identität auf L_P summieren, ist seine Kodimension höchstens 10q_P. Für G=⊕_P E_P^good folgt

    Q_good:=codim_{E_exc}G ≤10Σ q_P≤40(q+B_bad).          (7)

Das ist der quantitative Ersatz für die bisherige unbewiesene Ausrichtung. Kein Iterieren von Einschnittsräumen und kein Anwachsen der Konstante mit n,z.

### 3.4 Farbklebung und der Preis des gemeinsamen Sektors

Wähle eine Basis von G, auf jedem guten Ausnahmesektor mit den oben bestimmten Farben. Für solche Basisvektoren e auf E^(P) und Punkt Q≠P mit zugeteilter Farbe j wähle eine Lift-Scherung (e+s_Q(e)∈H_{Q,j}^circ), s_Q(e)∈H_* (z.B. T_{Q,j}e). Sei r_d:H_*→H_{*,d}^0 die gemeinsame gute Farbkoordinate, entlang des gewählten Komplements.

Schneide jede bereits gute Orientierung W_e^0 zusätzlich auf Ausnahmeanteile in G. Verlust pro Rahmen höchstens Q_good. An jedem seiner drei Punkte Q schneiden wir ferner darauf, dass die Summe der erwähnten Scherungen über die aktiven Basisvektoren keinen schlechten H_*-Anteil hat. Das kostet maximal ξ′ pro Punkt und Rahmen. Bezeichne die verbleibenden Räume mit W_e^good. Ihr Gesamtverlust gegenüber W_e ist höchstens

    B_loss = B_bad +42 Q_good +126ξ′.                     (8)

Ihr normalgewichteter Spann (mathcal B=sum_e n_e⊗W_e^{good}) hat deshalb Kodimension ≤B_loss in V⊗H (vorher war die Spanne voll). Auf einem solchen h und Punkt Q mit Farbe j ist der Ausnahmekoeffizient nur aus Basisvektoren der Farbe j bei Q zusammengesetzt, weil (ar T_{Q,j}) auf seinem Ausnahmeanteil die Identität ist. Ziehe die gewählten Lifts der Basisvektoren ab. Der gemeinsame Rest liegt nach den zusätzlichen Cuts in H_*^0 und hat Farbe j. Folglich gilt für jede gute gemeinsame Farbe d und jeden Punkt der beiden anderen Farben j≠d:

    r_d(h_*) = Σ_e x_e r_d(s_{Q_j}(e)).                   (9)

Hier läuft e über gute Ausnahmebasisvektoren, x_e sind deren Koeffizienten in h. Die beiden Gleichungen (9) benutzen die tatsächliche, nicht eine frei erfundene Rahmenorientierung.

Für einen festen Ausnahmebasisvektor e∈E_P^good und eine Farbe j ist Q_j auf den vier Linien außerhalb P eindeutig bestimmt. Gegenüberliegende Punkte haben dieselbe Farbe, daher nimmt die Funktion n↦r_d(s_{Q_j}(e)) auf den vier Normalen je zwei gleiche Werte an. Ihre Summe ist null, somit ist sie eine lineare Funktion der Normale (die vier Normalen n·P=1 bilden eine affine Ebene von Rang3 mit der einzigen Summenrelation). Die zwei möglichen anderen Farben j,j′ haben unterschiedliche Paarteilungen dieser vier Normalen.

Ihre Differenz definiert, nach Summation über die Ausnahmebasisvektoren und Erweiterung mit null auf den schlechten Teil, eine lineare Abbildung (M_d:V⊗H→H_{*,d}^0). Nach (9) verschwindet sie auf (mathcal B). Also Rang ≤B_loss. Modulo (R_d=operatorname{im} M_d) stimmen die beiden Paarfunktionen für jeden e auf den vier Normalen überein. Weil ihre Zweierpaarungen unterschiedlich sind, ist diese gemeinsame Funktion **konstant** dort. Damit ist modulo R_d die gute gemeinsame Komponente r_d(h_*) eine feste lineare Funktion der guten Ausnahmekoeffizienten, unabhängig von Normale und Rahmen.

Setze R=⊕_d R_d, dim R≤3B_loss. Die drei festen linearen Funktionen liefern nun eine lineare Abbildung H→H_*^0/R, indem wir vom gemeinsamen guten Anteil diese Funktionen des guten Ausnahmeanteils abziehen. Sie ist surjektiv (auf H_*^0 die Quotientenprojektion), und ihre Tensorierung mit V verschwindet auf (mathcal B). Ihr Rang ist 3(a₀−dim R), höchstens B_loss. Also der entscheidende Preis

    **a₀ ≤ (10/3) B_loss.**                                (QFA)

Im scharfen Gleichheitsrest sind q=B_bad=ξ′=0, folglich B_loss=0, im Widerspruch a₀=z=k/2>0. Das reproduziert §2 und schließt die ganze straffe Gleichheitslage, nicht nur eine vorausgesetzte ausgerichtete Klasse.

## 4. Uniformer straffer Spalt [H/N/Ü]

Wir führen eine exakte, absichtlich pessimistische Konstantenrechnung. Nach der Abspaltung der gemeinsamen Ω-Punktbreite aus Runde IV können wir a_X=0 annehmen; die Abspaltung senkt m um j>0 und erhöht k um j, überträgt daher jede uniforme Schranke m≥c k auf das Ausgangsverfahren. Nicht verwechseln a_X mit a_H des Transporterraums! Sei k>0 und τ=m−11k≥0, letzteres aus Runde IV.

ST16⁺ und P* (Runde IV) geben δ≥k/2−τ/10 und e≥δ. Wegen d≥0 gilt z≥k/2, also e≤k/2+τ/3 aus m=9k+3e+z. Damit

    d=2z−k ≤ (13/5)τ,    u≤3d,    ξ′≤d,
    z′≥k/2−u,   a₀≥a_H−ξ′≥k/2−u−ξ′.

Aus (3),(4) und n=3k+e:

    q ≤ n+3a_H−10z′
      ≤ 4(e−k/2)−2d+10u
      ≤ (4/3)τ+28d ≤ (1112/15)τ.

Die Abschätzungen (6)–(8) werden zu

    B_bad ≤ (637/5)τ,
    Q_good ≤ (24184/3)τ,
    B_loss ≤339031τ.

QFA impliziert

    k/2−u−ξ′ ≤ (10/3)·339031τ,
    k ≤ (33903412/15) τ < 2.300.000 τ    falls τ>0,
    und τ=0 ist bei k>0 unmöglich.

Folglich gilt für jedes straffe binäre Verfahren

    **m ≥ (11+1/2.300.000) k.**

Für k≤0 ist die Aussage trivial. Die frühere 54/11-Schwelle ist damit in der straffen Klasse strikt überschritten. [N] Die Konstanten und der strikte Ratenvergleich sind in rationaler Arithmetik im Prüfprogramm ausgewertet. Für D_R=0 entfallen u,ξ′,B_bad vollständig, q≤(4/3)τ, Q_good≤(160/3)τ, B_loss≤2240τ; dann τ≥3k/44800, ebenfalls geprüft.

## 5. Prüfungen, nächste Hürde

[N] `align_certificate.py` prüft die sieben Quadratmasken (Rang6, einzige Relation), für jeden fehlenden Punkt die vier Normalen (Rang3, einzige Summenrelation), die drei disjunkten Paarungen der vier Ausnahmepunkte, und alle 3⁶ skalaren Färbungen (genau sechs echte Färbungen pro fehlendem Punkt, genau drei gegenüberliegende gleichfarbige Paare). Die Skalarränge werden nicht als Ersatz für den Mehrkanalbeweis verwendet; §§2–3 sind lineare Herleitungen beliebiger Breite. Zwei Gegenproben: Mit nur zwei bunten Geraden müssen Gegenpaare nicht übereinstimmen, und die unfarbige Normalkompatibilität des Graphen allein erzeugt den gesamten 54D-Raum, schließt einen affinen Konstantenanteil also nicht aus. Beide werden ausdrücklich nachgerechnet. Die exakten MRD- und Defektbescheinigungen aus den letzten beiden Lieferungen sind unverändert im ZIP für den Eingang ST16⁺ enthalten. `POSIX-run.sh` läuft frisch entpackt mit PYTHONSAFEPATH=1 und vergleicht Referenz sowie SHA256SUMS.

[V] Der straffe Gleichheitsrest ist jetzt erledigt. Für den eigentlichen Sechzehnersatz sind zwei große Hebel geblieben: (i) der affine Punktdefekt in nichtkritischen straffen Breiten (die groben Fehlercuts hier reichen quantitativ noch nicht für 16k), (ii) nichtstraffe Verfahren mit θ/σ₁-Defekt. Besonders interessant ist ein gruppenpreisartiges Zertifikat auf **gewichteten** Ω-Relationen, das die affinen Konstanten direkt mit den outputseitigen Klassenselektoren bepreist. Der nächste Angriff soll nicht die Dezimalstelle der groben Abschätzung feilen, sondern die Defektkanäle und den echten Brent-Zielraum miteinander verknüpfen. Keine unbedingte Körpertrennung und kein vollständiger Sechzehnersatz aus dieser Lieferung.
