Außerhalb der Stufen, ungeprüft, kein Status.

# Starrheitstheorie und die gewichteten Pappus-/G2-Kerne

Literatur- und Transferprüfung, 12.12.2026. Repo `Justus42/matmul-rank-n2m`, gelesener Commit `3c6806edfe74b9be3a11409d3fcbcb447f3e8a01`. Nur Lesezugriffe; keine Änderung, keine neue Rechnung, keine Kernsuche, kein Lean.

## 0. Ergebnis

**hergeleitet (Prosa)** — Die Übersetzung trägt, aber nicht als Identifikation mit der gewöhnlichen zweidimensionalen Stabwerksstarrheit. Sie trägt auf der Ebene eines projektiven, gewichteten Inzidenz-Hebungssystems (*scene analysis*, *parallel redrawings*). Es gibt eine konkrete lineare Matrix, deren Bewegungskern modulo den trivialen globalen Hebungen die Dimension x hat und deren dualer Abhängigkeitsraum die Schlupfformen liefert. H ist deren notwendige Maxwell-artige Dimensionsbedingung für Starrheit, nicht schon eine Laman-Charakterisierung. Satz A ist eine Monotonie der **Relationen** unter Verkürzung, nicht die Monotonie der gewöhnlichen Bewegungsräume unter Kantenentfernung. Die Abbruchregel greift deshalb nicht: Ein substanzieller Transfer ist möglich.

**übernommen (Quelle)** — Die engste klassische Quelle ist Whiteley 1989 [L2], insbesondere das k-plane matroid von Inzidenzgraphen. Die engste moderne algebraische Quelle ist Brakensiek–Dhar–Gao–Gopi–Larson 2026 [L7]: Starrheitsmatroide, Tensorprodukt-Matroide, generische Unabhängigkeit und Charakteristikabhängigkeit. Für die geometrische Analyse der konkreten Rangverluste ist die Theorie der *pure conditions* [L5] einschlägig.

**offen** — Keine der geprüften Quellen liefert unmittelbar H ⇒ x=0, eine Untergrenze ℓ≥14 bei e=2, eine allgemeine Grenze für e≥4 oder einen Erhaltungssatz für einen lokalen G2-Schritt. Insbesondere wäre es falsch, die beobachteten Doppeltripelkollapse einfach als seltene, generisch vermeidbare Koordinatenausnahmen zu behandeln.

## 1. Was entspricht wem?

### 1.1 Lesebasis und Wörterbuch

**übernommen (Quelle)** — [R1] §§1–3 beschreibt Rel/Fan als Flexraum; Satz B verwendet verkürzte Fächercodes und Schnittbudgets; Satz C beschreibt lokale Schlupfformen. [R2] §1, Satz 7, gibt x, D̃, ẽ, s und σ_f sowie H. [R3] §2 gibt die zwölf Negativzeugen. Die folgenden Identifikationen sind eine Umformulierung dieser Notizen, kein neuer Satz über die Kerne. Die unabhängigen Spalten in Satz C bleiben Voraussetzung, wenn dessen vereinfachte Verlustformeln benutzt werden.

**hergeleitet (Prosa)** — Das kombinatorische Grundobjekt ist ein dreigeteilter 3-uniformer **Multihypergraph**. Seine Ecken c sind die farbigen projektiven Punkte [x_c] in P(K³); jeder Term t ist eine Hyperkante, die genau einen Punkt jeder Farbe enthält. Seine geometrische Realisierung umfasst die drei kollinearen Punkte auf der projektiven Geraden mit Gleichung η_t=0. Gleiches Tripel darf mehrere Terme tragen, also sind Kantenmultiplikität und Identität der Terme wesentlich. Alternativ ist der bipartite Inzidenzgraph mit Knotenmengen Ω und {c} und einer Kante je Inzidenz (t,c) das geeignetere Objekt für die Matrixliteratur.

**hergeleitet (Prosa)** — Das Wörterbuch in der Klasse 𝔐 lautet:

| Objekt im Kern | Entsprechung im Hebungs-/Starrheitsmodell |
|---|---|
| Farbiger Punkt c, [x_c] | lokaler Träger eines Bewegungsblocks; im dualen Bild eine projektive Gerade |
| Term t mit seinen drei Ecken | Hyperkante, im bipartiten Bild Termknoten mit drei Inzidenzgleichungen |
| η_t ∈ (K³)*, η_t(x_c)=0 | gemeinsames Inzidenzfunktional; im dualen Bild projektiver Punkt |
| M, e=dim M | globaler Gewichtscode bzw. Rang seines Parameterraums; keine Raumdimension des Stabwerks |
| a_t ∈ K^e | Gewichtsspalte, gemeinsamer Vektor für alle drei Inzidenzen des Terms |
| V_c=span{a_t:t∈Ω_c} | lokaler Gewichtsraum mit Rang r_c |
| N_c=M\|_{Ω_c} | lokaler Fächercode (nur in 𝔐); dim N_c=r_c |
| D=Σ_c dim N_c | Summe lokaler Ränge, nicht Zahl der geometrischen Ecken |
| B_c:V_c→K³/Kx_c | lokaler Hebungsparameter mit 2r_c skalaren Freiheitsgraden |
| 3e | Dimension der trivialen globalen Hebungen |
| x=dim Rel−D | Zahl zusätzlicher Hebungen modulo den globalen Hebungen; zugleich Überschuss der Relationen über die Fächer |
| s | Dimension des dualen Schlupfform-/Stressraums |
| σ_f=2ℓ−2D+3e | erwarteter dualer Spielraum bei x=0; nicht selbst eine Bewegungsdimension |

**hergeleitet (Prosa)** — Außerhalb 𝔐 bleiben die Freiheitsgrade 2dim N_c und das Hebungssystem sinnvoll. Die Darstellung durch einen einzigen globalen Spaltenvektor a_t und die Formel r_c=dim V_c müssen jedoch ersetzt werden: Die lokalen Codes N_c können größer als die Restriktionen des globalen Gewichtscodes sein. Dies ist insbesondere für gewisse Schnitte höherer Gewichtsränge relevant. Die drei Farben sind nicht drei Koordinatenrichtungen, und die Richtungsfarben [a_t] bei e=2 sind nicht die drei Punktfarben.

### 1.2 Die konkrete Matrix: projektive Hebung statt Stablänge

**hergeleitet (Prosa)** — In 𝔐 schreibe E=K^e, V=K³ und führe pro Term einen skalaren Hebungswert h_t ein. Die Flexform von [R1] §1 ist dann das homogene System

$$
 \eta_t(B_c a_t)-h_t=0\qquad(t\in\Omega,\ c\in t).
$$

Dabei wird η_t auf V/Kx_c ausgewertet; dies ist wegen η_t(x_c)=0 wohldefiniert. Es handelt sich nicht um das Jacobian einer euklidischen Abstandsbedingung. Die Matrix F hat 3ℓ Zeilen (Inzidenzen) und 2D+ℓ Spalten (lokale Parameter und Termwerte). Durch Eliminieren der h_t erhält man zwei Gleichungen pro Term auf 2D lokalen Variablen. Der allgemeine Fall benutzt statt B_c die Variablen Y_c∈N_c⊗(V/Kx_c) aus [R1].

**hergeleitet (Prosa)** — Globale Hebungen Z:E→V wirken durch B_c=π_c∘Z|_{V_c}, h_t=η_t(Za_t). Die in [R1]/[R2] vorausgesetzte triviale Familie hat Dimension 3e; die Injektivität benutzt die nicht entarteten Termrahmen und die Gewichtsparameter. Damit lautet das Wörterbuch zur Flexform und ihrer Dualität:

$$
 \dim\ker F=3e+x,\qquad \dim\ker F^{\mathsf T}=s,\qquad x=s-\sigma_f.
$$

Die zweite Identifikation ist genau die Schlupfformbedingung: die Koeffizienten λ_{t,c} summieren sich je Term zu null, und die lokalen gewichteten Normalensummen verschwinden. Somit ist s das Analogon eines Selbstspannungsraums und x das Analogon des **nichttrivialen** Bewegungsraums. Dies ist die bereits vorhandene Bilanz in der Sprache einer Hebungsmatrix, keine neue Rangschranke.

**hergeleitet (Prosa)** — Eine zweite, besonders nützliche Lesart: Der Vektor v_t=a_t⊗η_t liegt in E⊗V*. Der lokale Raum W_c^lift=V_c⊗x_c^⊥ enthält alle v_t an c und hat Dimension 2r_c (W_c^lift ist hier eine neue Bezeichnung, nicht der repo-eigene Raum W). B_c ist ein Linearformparameter auf W_c^lift; h_t ist dessen Auswertung an v_t. Die Gleichungen sagen, dass die lokalen linearen Funktionen auf ihren gemeinsamen ausgezeichneten Vektoren übereinstimmen. Bei e=1 können nichtverschwindende Gewichte durch Reskalierung der h_t entfernt werden: Im dualen projektiven Bild liegen die Punkte [η_t] auf den Geraden P(x_c^⊥), und man sucht konsistente lineare Hebungen auf diesen Geraden. Das ist sehr nahe an der klassischen scene analysis. Bei e>1 wird es eine tensorisierte, ranggewichtete Inzidenz-Hebung.

**offen** — Ob die gleichen Gleichungen zusätzlich als Tangentialraum eines geeigneten nichtlinearen geometrischen Realisierungsproblems mit sinnvollem Begriff endlicher Bewegung auftreten, wurde nicht geprüft. Für den Transfer genügt die lineare Hebung; insbesondere in Charakteristik 2 sollte man keine euklidische Differentialinterpretation voraussetzen.

### 1.3 H: Maxwell-Bilanz ja, Laman-Sparsity nicht wörtlich

**übernommen (Quelle)** — In [L1] (Laman) ist die generische minimale Starrheit eines ebenen Stabwerks durch 2|V|−3 Kanten und die entsprechenden oberen Kantenschranken auf allen Teilmengen charakterisiert. Die übliche Maxwell-Bilanz stellt Bewegungen und Selbstspannungen gegenüber. [L5] erläutert die projektive Sicht und die rekursiven Konstruktionen.

**hergeleitet (Prosa)** — In unserem Modell muss für x=0 gelten, dass 2|C| Gleichungen mindestens die 2D(C)−3e(C) nichttrivialen Freiheitsgrade des verkürzten Teilkerns abdecken. Genau das ist H:

$$
 2D(C)\le 2|C|+3e(C),\qquad\sigma_f(C)\ge 0.
$$

Damit ist H eine notwendige Bedingung für **vollen Spaltenrang nach Quotientierung der trivialen Hebungen**. Die gewöhnliche Laman-Unabhängigkeitszählung beschränkt dagegen die Anzahl der Kantenzeilen von oben. Für einen straffen Gesamtkern σ_f=0 stimmen erwarteter Zeilen- und Spaltenrang überein; x=s und x=0 bedeutet gleichzeitig keine zusätzliche Hebung und keine Schlupfform. Für echte Teilkerne mit σ_f>0 sind dagegen s=σ_f>0 und x=0 völlig miteinander vereinbar. Man darf deshalb nicht alle Schlupfformen als verbotene Abhängigkeiten betrachten.

**hergeleitet (Prosa)** — H zählt keine Teilgraphen mit festem Gewicht k pro Ecke und festem Abzug l. Bei C⊂Ω werden sowohl die lokalen Codes als auch der globale Gewichtscode verkürzt. In 𝔐 ist nach [R1] Satz B bei straffem Gesamtkern das Schnittbudget für T=Ω\C

$$
 b(T)=2\sum_c\operatorname{rk}\{a_t:t\in T\cap\Omega_c\}-2|T|-3\operatorname{rk}\{a_t:t\in T\}.
$$

Das sind lokale und globale Rangfunktionen von Vektormatroiden, nicht bloß Knotenzahlen. Die Differenz der Rangfunktionen ist nicht automatisch eine submodulare Rangfunktion. H allein liefert damit weder ein (k,l)-Sparsity-Matroid noch die Austauschaxiome einer Unabhängigkeitsfamilie von Termmengen. Der Sonderfall e=1 macht die Rangzählung einfacher, ändert aber nichts daran, dass ein Teilkern durch Verkürzung und nicht durch gewöhnliche induzierte Graphbildung entsteht.

### 1.4 Satz A: monotone Abhängigkeiten, nicht monotone gewöhnliche Bewegungen

**hergeleitet (Prosa)** — Im Stabwerk auf festem Eckensatz lässt das Entfernen von Kanten mehr Bewegungen zu; der Bewegungsraum wächst. Satz A geht in der anderen Richtung: x(C)≤x(Ω). Der richtige Vergleich ist daher die Monotonie des Raums von Zeilen- bzw. Generatorabhängigkeiten unter Einschränkung: Eine Relation mit kleinem Träger bleibt eine Relation des großen Systems. Hier kommt die Injektion Rel(C)/Fan(C)→Rel(Ω)/Fan(Ω) hinzu. Sie beruht auf der in [R1] angegebenen Schnittidentität Fan∩K^{4|C|}=Fan(C), also auf der korrekten Verkürzung. Das ist keine Aussage, dass ein beliebiger Bewegungsraum eines geometrischen Teilgraphen in den des ganzen Graphen injiziert.

**hergeleitet (Prosa)** — Deshalb ist ein inklusionsminimaler Termträger mit x>0 ein sinnvolles Analogon eines *circuit*. Das Wort „Analogon“ ist wichtig: Bei einem festen Vektorsystem sind minimal abhängige Mengen wirkliche Matroidkreise, aber unsere Terme kommen in Viererblöcken und die Fächerquotienten hängen vom Träger ab. Ein festes lineares Matroid auf skalaren Inzidenzzeilen existiert für jede konkrete Hebungsmatrix; ein Matroid auf den Termen mit unabhängigen Mengen genau x(C)=0 ist daraus nicht automatisch gegeben.

### 1.5 Die zwölf Fehlversuche: spezielle Lage oder erzwungene Abhängigkeit?

**übernommen (Quelle)** — [R3] §2: Alle zwölf ausgewählten x=1-Zeugen haben einen kritischen Richtungsschnitt mit lokalem Kollapsverlust b+1. Acht haben Budget 1 und Verlust 2; ein GF(11)-Zeuge Budget 3 und Verlust 4; die drei F₂-Orbits Budget 3/5 und Verlust 4/6. Kein ausgewählter Zeuge hält alle Richtungsbudgets ein und hat dennoch x=1. Das ist kein exhaustiver Befund für alle Kerne. Außerdem unterscheiden [R3] §§1,5 die bereits parallelen Paare von den Kollapsverlusten aus unabhängigen Spalten.

**hergeleitet (Prosa)** — Die algebraische Starrheitsanalogie ist hier exakt hilfreich: Doppelte Inzidenztripel und durch einen Schnitt parallel gewordene Gewichtsspalten führen zu lokal zusammenfallenden beziehungsweise abhängigen Gleichungen. Deren duale Schlupfformräume können den vorhergesagten Stressspielraum überschreiten. Nach der Bilanz und Satz A entspricht das einer zusätzlichen Hebung im Gesamtkern. Ein einzelnes Doppeltripel ist aber nicht per se verboten: Die Positivkontrolle in [R1] §4.2 und [R3] §4 enthält Doppeltripel, deren Verluste innerhalb des Budgets bleiben.

**hergeleitet (Prosa)** — Das sind nicht notwendig „nichtgenerische Lagen“ im relevanten Parameterraum. Sind das Doppeltripel, die Gewichtsrichtungsklasse und ihre Inzidenzen vorgeschrieben, bleibt der Kollaps bei jeder zulässigen Realisierung dieser Daten erhalten. Er ist dann strukturell, nicht durch eine kleine Perturbation reparierbar. Man muss drei Fälle trennen: (i) Defekt schon aus Inzidenzen und Rangprofil erzwungen; (ii) Defekt nur auf einer echten algebraischen Ausnahmeuntermenge der zulässigen Realisierungen; (iii) gute Realisierungen existieren über einer Erweiterung, aber nicht über dem kleinen Zielkörper. Die zwölf Zeugen zeigen einen konkreten lokalen Mechanismus, entscheiden jedoch nicht die generische Starrheit jeder breiter definierten G2-Klasse.

**offen** — Ungeklärt bleibt, ob nach Ausschluss aller budgetüberschreitenden lokalen Kollapse noch globale, budgetunsichtbare Abhängigkeiten auftreten. Das wäre der besonders interessante Unterschied zwischen einem lokal vollständigen Starrheitskriterium und einer bloß notwendigen Zählung.

## 2. Literatur und konkrete Übertragbarkeit

### 2.1 Whiteleys Inzidenzmatroid — höchste klassische Priorität

**übernommen (Quelle)** — Walter Whiteley [L2], §4, Definitionen 4.1/4.2 und Theorem 4.1: Für einen Inzidenzgraphen G=(A,B;I) beschreibt das k-plane matroid die generische Zeilenunabhängigkeit durch |I'|≤|A'|+k|B'|−k für jede nichtleere Inzidenzteilmenge I' mit ihren jeweiligen Endknoten. Die Repräsentationsmatrix verwendet pro a∈A einen skalaren Höhenwert und pro b∈B einen Block von k Parametern; die Koeffizienten des a-Blocks in den Inzidenzgleichungen sind generische homogene Punktkoordinaten. §5 behandelt die zugehörigen Parallelzeichnungen. Der Originalvolltext, insbesondere §4 und der Beginn von §5, war zugänglich; die Matrix und Theorem 4.1 wurden auch am Seitenbild geprüft.

**hergeleitet (Prosa)** — Die unquotientierte Version unserer Matrix hat genau dieses Inzidenzmuster: A=Ω, B=farbige Punkte, v_t=a_t⊗η_t als homogene Koeffizienten; man kann jedem c zunächst eine Linearform auf E⊗V* geben und anschließend ihren unbenutzten Annihilator ausquotientieren. Whiteleys Satz für frei generische v_t mit einheitlichem k=3e ist aber nicht der gesuchte Satz: In unserem Modell sind v_t zerlegbare Tensoren, η_t liegt auf drei vorgeschriebenen dualen Geraden, und die lokalen zulässigen Spannen haben Dimension 2r_c. Schon bei e=1 sind die v_t an einem Punkt c in einen zweidimensionalen Unterraum gezwungen. Ersetzt man die tatsächlichen v_t durch frei generische 3e-Vektoren, ändern sich lokale Ränge, triviale lokale Nullräume und gegebenenfalls der zu prüfende Rang.

**hergeleitet (Prosa)** — Die unmittelbar übertragbare Methode ist daher die Inzidenzmatrix mit lokaler Eliminierung: Wähle je c eine Basis des tatsächlichen Spannraums der v_t, eliminiere die lokalen Parameter und schreibe die verbleibenden Verträglichkeitsgleichungen auf den Höhen h_t. Bei einem starren Kern dürfen als Höhen nur die globalen linearen Auswertungen verbleiben, ohne zusätzliche lokale Nullrichtungen. Das verbindet Whiteleys Eliminationsansatz mit den Fächercodes, anstatt die 3e-generische Zählung als hinreichend auszugeben. Für einen Vergleich mit einer generischen Relaxation muss auch deren lokale Rangstruktur explizit dokumentiert werden.

**offen** — Ein Satz vom Typ „generische Starrheit innerhalb eines festgelegten gewichteten, dreifarbigen Inzidenzprofils“ wäre der passende neue Laman-Satz. Dazu müsste zunächst feststehen, was generisch ist (welche Inzidenzen, lokalen Ränge, Parallelen und Gewichtsränge fest bleiben). Keine solche Charakterisierung wurde in [L2] gefunden.

### 2.2 Laman und Henneberg: Konstruktionsidee, keine fertige Operation

**übernommen (Quelle)** — [L1], zusammen mit der Darstellung in [L5]: Im ebenen generischen Stabwerk lassen sich minimal starre Graphen durch Henneberg-Schritte konstruieren. Beim 0-extension-Schritt fügt man einen neuen Knoten mit zwei Kanten hinzu; beim 1-extension-Schritt wird eine Kante durch drei Kanten ersetzt, die einen neuen Knoten mit den beiden alten Endpunkten und einem weiteren Knoten verbinden. Beide Operationen verknüpfen die Dimensionszählung mit einer generischen Rang-Erhaltung. Der Laman-Originalartikel wurde nicht im Volltext gelesen; die Aussage und die Konstruktionen wurden anhand der zugänglichen Übersicht [L5] überprüft.

**hergeleitet (Prosa)** — Für G2 wäre eine entsprechende Operation eine kleine Änderung von Inzidenzen **und Gewichtscode**, die den zusätzlichen Hebungsraum kontrolliert. Nicht die Anzahl neuer Hyperkanten allein, sondern der Wechsel in den lokalen Rängen, die Erhaltung der projektiven Kollinearität und die Schnittbudgets sind entscheidend. Für straffe Blöcke mit unverändertem e muss die Änderung ΔD=Δℓ erfüllen. Bei wachsendem e muss die vollständige Bilanz Δσ_f=2Δℓ−2ΔD+3Δe verwendet werden. Rang-Erhaltung wäre über die alte und neue Matrix beziehungsweise einen lokalen Blockeliminationsschritt zu prüfen, nicht durch ein Zählargument allein.

**hergeleitet (Prosa)** — Für den Übergang 69→64 ist eine wichtige Beschränkung zu beachten: Falls die zugrunde liegenden Blöcke straffe e=2-Kerne mit ℓ=15 bzw. 14 sind, ist bloßes Verkürzen durch Löschen eines Terms mit a_t≠0 kein passender inverser Henneberg-Schritt. Satz B senkt dann e auf 1; σ_f hat ungerade Parität und kann nicht null sein. Das folgt direkt aus den vorhandenen Formeln. Eine echte inverse Operation muss folglich den Gewichtsraum oder die lokalen Codes neu organisieren. Dieselbe Warnung gilt beim 64er→größer: Ein Zuwachs ist erst ein neuer Block, wenn auch die nichttrivialen Relationen ausgeschlossen und die Ergänzung zum Verfahren möglich sind.

**offen** — Es gibt hier weder einen bewiesenen Henneberg-Erhaltungsschritt noch eine Induktionsklasse, die alle G2-Blöcke erfasst. Eine rein kombinatorische Operation, die H bewahrt, kann trotzdem an einem neuen Doppeltripelkollaps scheitern. Die bestehende Keimverklebung ist ein näherer Ausgangspunkt als die mechanische Übernahme von Henneberg I/II.

### 2.3 Pebble Games und Matroide auf Hypergraphen

**übernommen (Quelle)** — Lee–Streinu [L3] charakterisieren (k,l)-sparse Multigraphen durch Pebble Games im Bereich 0≤l<2k. Streinu–Theran [L4] verallgemeinern die Methode auf sparse Hypergraphen und verknüpfen die Zählungen mit Orientierungen, Zerlegungen und Matroiden. Gelesen wurden jeweils die Abstracts bzw. die Autorenübersicht; die vollständigen Algorithmusbeweise wurden nicht geprüft.

**hergeleitet (Prosa)** — Die Idee eines inkrementellen Zählfilters und einer Zerlegung in straffe Teilmengen passt gut zu H. Ein unverändertes (2,3)-Pebble-Game ist aber falsch: Der Abzug 3e(C) ist nicht konstant, D(C) ist nicht die Eckenzahl, und beim Löschen von Termen wird der Code verkürzt. Selbst ein Hypergraph-Pebble-Game, das Mehrfachkanten berücksichtigt, kennt die Rangverluste der a_t nicht. Die Inzidenzpunkte und die Gewichtsräume liefern unterschiedliche kombinatorische Informationen.

**hergeleitet (Prosa)** — Ein brauchbares erstes Ersatzverfahren ist ein exakter Schnitt-Rang-Oracle für b(T) und die lokalen Kollapsräume, zusammen mit minimalen x-Kreisen. Man kann an den bekannten kleinen Blöcken alle Teilmengen prüfen und damit eine eventuell spätere schnellere Orientierungsmethode validieren. Erst nach einem Beweis einer geeigneten Austausch- oder Submodularitätseigenschaft wäre ein verallgemeinertes Pebble Game mit garantierter Korrektheit gerechtfertigt. Ein gewöhnliches Pebble Game für eine bewusst gelockerte Inzidenzmatrix bleibt als Diagnose möglich, zertifiziert jedoch nicht x=0.

**offen** — Ist die Familie x(C)=0 für einen festen zulässigen Kern überhaupt ein Termmatroid (Austausch)? Liefert die gewichtete H-Zählung eine geeignete matroidale oder polymatroidale Rangfunktion? Der Literaturvergleich beantwortet beides nicht. Die Heredität aus Satz A allein reicht dafür nicht.

### 2.4 Spezielle Lagen: pure conditions, Projektivität und Scherung

**übernommen (Quelle)** — Nixon–Schulze–Whiteley [L5] behandeln projektive Starrheit, spezielle Lagen und *pure conditions*. Für generisch isostatische Stabwerke lassen sich Rangdefekte nach Fixierung der trivialen Bewegungen durch einen Determinanten- bzw. Bracketpolynom-Ausdruck erkennen. Die Übersicht enthält insbesondere die Desargues-Konfiguration als anschaulichen Zusammenhang zwischen geometrischer Inzidenz und Flexibilität. Der relevante Abschnitt zu speziellen Lagen/pure conditions sowie die Darstellung von Henneberg-Schritten wurden im HTML-Volltext gelesen.

**hergeleitet (Prosa)** — Für einen straffen gewichteten Kern ist die vergleichbare Aufgabe, die trivialen 3e Hebungen durch eine gültige Fixierung zu entfernen und die verbleibende quadratische Matrix auf Rangverlust zu untersuchen. Innerhalb einer Koordinatenkarte mit konstanten lokalen Rängen kann man eine Determinante oder geeignete Maximalminoren als Funktionen der freien Gewichts- und Punktparameter betrachten. Wenn ein verwendeter Minor identisch null ist, muss man zwischen schlechter Fixierung und tatsächlichem Rangdefekt unterscheiden. Bei nichtstraffen Teilkernen ist die Prüfung aller nötigen Maximalminoren bzw. eines nachgewiesen nichtverschwindenden Minors sinnvoller als die Behauptung einer einzigen kanonischen pure condition.

**hergeleitet (Prosa)** — Besonders aussichtsreich ist der Vergleich des kritischen Richtungsschnitts eines Negativzeugen mit dem straffen Richtungsschnitt des 64ers: Welche Nullfaktoren stammen aus fest vorgeschriebenen Doppeltripeln? Welche entstehen nur bei bestimmten Richtungsdeterminanten oder Punkt-Brackets? Für e=2 sind det(a_t,a_u)=0 genau die Parallelitätsbedingungen für nichtverschwindende Spalten. Auf der geometrischen Seite tragen η_t und die Punkt-Brackets die projektiven Inzidenzbedingungen. Die Technik lässt sich somit feldalgebraisch formulieren, ohne Längen oder Winkel einzuführen. Eine globale Faktorisierung ist nicht vorausgesetzt; es geht um ein Diagnosewerkzeug.

**offen** — Es wurde keine pure condition für einen G2-Kern bestimmt. Vor allem ist nicht gezeigt, dass die lokalen Kollapsfaktoren sämtliche Defektkomponenten erfassen. Bei Charakteristikwechseln muss die lineare Matrix selbst geprüft werden; der euklidische Starrheitssatz ist keine Rechtfertigung für eine unveränderte Übernahme.

### 2.5 Matroide aus Inzidenz- und Farbdaten; endliche Körper

**übernommen (Quelle)** — Develin–Martin–Reiner [L6] ersetzen den graphischen Grundmatroid in der Starrheitstheorie durch einen repräsentierbaren Matroid. Ihre *photo spaces* liefern geometrische Modelle und einen Zusammenhang mit dem Tutte-Polynom, einschließlich einer Zählinterpretation über endlichen Körpern. Verlagsabstract gelesen, Volltext nicht geprüft. Das ist ein einschlägiger Beleg dafür, dass Starrheitstheorie auch jenseits gewöhnlicher reeller Graphrealisierungen untersucht wird.

**hergeleitet (Prosa)** — Bei uns sind die Gewichtsspalten a_t bereits ein repräsentierter Vektormatroid; V_c und die Schnittränge sind Restriktionen dieses Matroids. Das legt nahe, zunächst den Gewichtsmatroid und die dreifarbigen Inzidenzen als zwei getrennte Datensätze zu verwenden. Die projektive Realisierung und die Tensoren a_t⊗η_t bleiben zusätzliche Daten. Aus [L6] folgt nicht, dass ihr gesamter Rang allein durch den Gewichtsmatroid bestimmt ist.

**übernommen (Quelle)** — Brakensiek–Dhar–Gao–Gopi–Larson [L7] setzen bipartite Starrheitsmatroide und Tensorprodukt-Matroide durch Dualität in Beziehung; die Arbeit behandelt auch die Verbindung zu maximal recoverable tensor codes. In der gelesenen arXiv-Volltextfassung v2, §§2.2–2.4, werden generische Vektorsysteme, lineare Dualitäten und positive Charakteristik diskutiert. Die Autoren unterscheiden die Existenz generischer Repräsentationen über unendlichen beziehungsweise hinreichend großen endlichen Körpern und untersuchen Charakteristikabhängigkeit. Die Verlagsfassung von 2026 war nur als Vorschau zugänglich; die fachlichen Aussagen sind der Preprintfassung entnommen.

**hergeleitet (Prosa)** — Für das n2m-Projekt ist dies wahrscheinlich die beste moderne Brücke: In der Flexmatrix treten tatsächlich Tensorprodukte a_t⊗η_t auf, während [R2] bereits eine Tanner-Code- und Schurprodukt-Bilanz verwendet. Die Fragestellung nach Rangdefekten unter einem vorgegebenen Inzidenzmuster ähnelt der Frage nach korrigierbaren Ausfallmustern eines Codes. [L7] behandelt jedoch andere, generisch parametrisierte Tensorproduktkonfigurationen. Unsere Tensoren sind paarweise über denselben Term gekoppelt; sie sind kein vollständiges generisches kartesisches Gitter, und die Faktoren η_t erfüllen projektive Inzidenzen. Eine direkte Anwendung der dortigen Charakterisierungen für Tensorcodes wäre daher unbegründet. Übertragbar sind vor allem die Darstellung über Dualräume, Matroidkreise und die explizite Unterscheidung der Charakteristiken.

**übernommen (Quelle)** — Schulze–Serocold–Theran [L8] behandeln Starrheitsmatroide bei koordinierten, durch Kantenklassen organisierten Bewegungen und verwenden Matroidvereinigungen. Autorenabstract gelesen, Volltext nicht geprüft. Diese Arbeit ist eine echte Quelle für Farbdaten in der Starrheitstheorie, aber ihre Farben koordinieren Änderungen von Stablängen. Sie sind weder unsere drei Punktfarben noch automatisch die projektiven Gewichtsklassen [a_t].

**hergeleitet (Prosa)** — Die drei Punktfarben in unserem Inzidenzgraphen können als Partition der lokalen Parameterblöcke behandelt werden. Gewichtsklassen definieren daneben eine Partition der Terme (bei e=2) und gemeinsame Rangbeschränkungen. Ein aus der Literatur entlehnter farbiger Matroid muss beide Rollen auseinanderhalten. Die bloße Verwendung des Wortes „colored“ in einer Quelle macht ihren Starrheitssatz nicht anwendbar.

**übernommen (Quelle)** — Servatius [L9] zeigt anhand bestimmter birigider Graphen eine Beschränkung der Repräsentierbarkeit generischer ebener Starrheitsmatroide über endlichen Körpern. Nur Verlagsabstract, Volltext nicht zugänglich. Die Aussage ist nicht so zu lesen, als gäbe es überhaupt keine Starrheitsmatrizen über endlichen Körpern: Sie warnt vielmehr davor, eine beliebig große generische Matroidstruktur über einem festen endlichen Körper vorauszusetzen.

**hergeleitet (Prosa)** — Für GF(2), GF(3), GF(7) usw. sind drei Ebenen zu unterscheiden: Rang über einem rationalen Funktionenkörper in der betreffenden Charakteristik; Realisierbarkeit dieses Rangs bei Einsetzen konkreter Parameter aus GF(q); Realisierbarkeit unter den zusätzlichen projektiven und gewichteten Inzidenzbedingungen. Ein guter symbolischer Minor garantiert nicht ohne Weiteres einen zulässigen GF(7)-Punkt. Ebenso kann der Mangel an Richtungen in P¹(GF(2)) bestimmte Profile verhindern, ohne dass derselbe Mechanismus jede Erweiterung GF(2^k) verhindert. Henneberg-Beweise über generische Koordinaten sind also nicht automatisch konstruktiv über einem kleinen Körper.

**offen** — Eine Quelle, die exakt das hier auftretende dreifarbige, projektive und durch einen Gewichtscode gekoppelte Inzidenzmatroid über GF(q) charakterisiert, habe ich nicht gefunden. Das ist ein Ergebnis dieser begrenzten Literaturprüfung, keine Prioritätsbehauptung.

## 3. Quellenverzeichnis und Leseumfang

**übernommen (Quelle)** — Repoquellen (alle am angegebenen Commit, keine spätere Version verwendet):

- [R1] Claude Fable, *Woher die eine Q-Relation kommt: Teilkern-Monotonie von x, Schnittbudget, Kollaps- und Keimlemma*, 12.12.2026, `claude/fable-eine-relation.md`, insbesondere §§1–3, ergänzend §4.2. [Fixierter Link](https://github.com/Justus42/matmul-rank-n2m/blob/3c6806edfe74b9be3a11409d3fcbcb447f3e8a01/erkundung/steigung-fuenf/pappus/claude/fable-eine-relation.md).
- [R2] Claude Fable, *Dichte der Ersparnis bei ⟨3,2,m⟩: Verklebungssatz, Kantenlemma, Grenze der Pappus-Klasse*, 12.12.2026, `claude/fable-dichte.md`, §1, Satz 7 und H. [Fixierter Link](https://github.com/Justus42/matmul-rank-n2m/blob/3c6806edfe74b9be3a11409d3fcbcb447f3e8a01/erkundung/steigung-fuenf/pappus/claude/fable-dichte.md).
- [R3] ChatGPT, `chatgpt-t6-t7-eine-relation.md`, 12.12.2026, §2, ergänzend §§1,4,5. [Fixierter Link](https://github.com/Justus42/matmul-rank-n2m/blob/3c6806edfe74b9be3a11409d3fcbcb447f3e8a01/erkundung/steigung-fuenf/pappus/chatgpt-t6-t7-eine-relation.md).

**übernommen (Quelle)** — Externe Literatur (Leseumfang ausdrücklich angegeben; Seitenbereiche sind bibliografische Angaben, nicht erfundene Fundstellen):

- [L1] Gerard Laman, *On graphs and rigidity of plane skeletal structures*, Journal of Engineering Mathematics **4** (1970), 331–340. [DOI 10.1007/BF01534980](https://doi.org/10.1007/BF01534980). Originalvolltext nicht gelesen; bibliografische Daten und Satz anhand [L5] überprüft.
- [L2] Walter Whiteley, *A matroid on hypergraphs, with applications in scene analysis and geometry*, Discrete & Computational Geometry **4** (1989), 75–95. [DOI 10.1007/BF02187716](https://doi.org/10.1007/BF02187716); [zugänglicher Volltext](https://www.researchgate.net/profile/Walter-Whiteley/publication/238160462_A_matroid_on_hypergraphs/links/5f346670458515b7291bddb8/A-matroid-on-hypergraphs.pdf). Relevante Originalabschnitte §4 und §5.1 gelesen; Theorem 4.1 auf Druckseite 86 visuell kontrolliert. Nicht sämtliche Beweise des Artikels nachgerechnet.
- [L3] Audrey Lee und Ileana Streinu, *Pebble game algorithms and sparse graphs*, Discrete Mathematics **308**, Nr. 8 (2008), 1425–1437. [DOI 10.1016/j.disc.2007.07.104](https://doi.org/10.1016/j.disc.2007.07.104); [arXiv:math/0702129](https://arxiv.org/abs/math/0702129). Abstract und bibliografische Angaben gelesen, Volltextbeweise nicht geprüft.
- [L4] Ileana Streinu und Louis Theran, *Sparse hypergraphs and pebble game algorithms*, European Journal of Combinatorics **30**, Nr. 8 (2009), 1944–1964. [arXiv:math/0703921](https://arxiv.org/abs/math/0703921); [Autorenübersicht](https://theran.lt/papers/j004-hypergraphs.html). Abstract/Autorenübersicht gelesen, Volltextbeweise nicht geprüft.
- [L5] Anthony Nixon, Bernd Schulze und Walter Whiteley, *Rigidity through a Projective Lens*, Applied Sciences **11**, Nr. 24 (2021), Artikel 11946. [DOI 10.3390/app112411946, offener Volltext](https://doi.org/10.3390/app112411946). Relevante Abschnitte zu Henneberg-Schritten, projektiver Starrheit und speziellen Lagen/pure conditions gelesen.
- [L6] Mike Develin, Jeremy L. Martin und Victor Reiner, *Rigidity theory for matroids*, Commentarii Mathematici Helvetici **82**, Nr. 1 (2007), 197–233. [DOI 10.4171/CMH/89](https://doi.org/10.4171/CMH/89); [arXiv:math/0503050](https://arxiv.org/abs/math/0503050). Verlagsabstract gelesen, Volltext nicht geprüft.
- [L7] Joshua Brakensiek, Manik Dhar, Jiyang Gao, Sivakanth Gopi und Matt Larson, *Rigidity Matroids and Linear Algebraic Matroids with Applications to Matrix Completion and Tensor Codes*, Combinatorica **46** (2026), Artikel 15. [DOI 10.1007/s00493-026-00208-z](https://doi.org/10.1007/s00493-026-00208-z); [arXiv:2405.00778v2, HTML-Volltext](https://arxiv.org/html/2405.00778v2). Einleitung und relevante Teile von §§2.2–2.4 sowie Ausschnitte der Diskussion zu Laman-Bedingungen gelesen; publizierter Volltext nur als Vorschau zugänglich, kein vollständiger Beweisreview.
- [L8] Bernd Schulze, Hattie Serocold und Louis Theran, *Frameworks with Coordinated Edge Motions*, SIAM Journal on Discrete Mathematics **36**, Nr. 4 (2022). [DOI 10.1137/20M1377539](https://doi.org/10.1137/20M1377539); [arXiv:1807.05376](https://arxiv.org/abs/1807.05376). Autorenabstract gelesen, Volltext nicht geprüft.
- [L9] Brigitte Servatius, *Birigidity in the Plane*, SIAM Journal on Discrete Mathematics **2**, Nr. 4 (1989), 582–589. [DOI 10.1137/0402050](https://doi.org/10.1137/0402050). Verlagsabstract gelesen, Volltext nicht zugänglich.

**offen** — Die Literaturprüfung ist gezielt, nicht systematisch vollständig. Insbesondere sind die Volltextbeweise von [L3], [L4], [L6], [L8], [L9] nicht geprüft. Die im Bericht vorgenommene Identifikation ist die lineare Flexform aus den Reponotizen; es wird kein neuer Beweis für Satz A–C beansprucht und kein externer Starrheitssatz als Beweis der G2-Grenze ausgegeben.

## 4. Höchstens drei nächste Transfers (nur Vorschläge, nicht ausgeführt)

### 1. Inzidenz-Hebungsmatrix und strukturelle Kreise (Whiteley + Tensor-Matroide)

**offen** — Höchste Priorität. Ein endlicher Diagnosetest an exakt den zwölf T6-Negativzeugen und der GF(7)-Positivkontrolle Seed 714: Erzeuge die Inzidenzmatrix F aus §1.2, vergleiche ihre beiden Nullitäten mit den bereits gespeicherten x- und s-Werten, jeweils am ganzen Kern und an allen vorhandenen Richtungsschnitten. Vergleiche außerdem die tatsächlichen lokalen Spannen der a_t⊗η_t mit V_c⊗x_c^⊥. Eliminiere lokale Parameter und identifiziere die minimalen Abhängigkeiten im Höhensystem; prüfe, ob sie den bekannten minimalen Q-Trägern beziehungsweise den lokalen Schlupfformräumen entsprechen (diese beiden Arten von Trägern nicht vorab gleichsetzen). Erfolgskriterium: Die Matrix reproduziert sämtliche Defekte und die Positivkontrolle, und es lässt sich ein wiederverwendbares strukturelles Kreismuster benennen. Abbruch nach den 13 festgelegten Instanzen; keine neue Geometrie.

### 2. Eine lokale pure condition statt weiterer ungezielter Mutationen

**offen** — Endlicher Test an zwei GF(7)-Instanzen: `erweitert-best-7-12` und `unter-14-best-7-14-714`, jeweils am bereits bekannten kritischen bzw. straffen Richtungsschnitt. Fixiere die Inzidenztripel und die Parallelitäts-/Rangprofile. Verwende eine lokale Koordinatenkarte, in der nur die vier vorhandenen Richtungsrepräsentanten (soweit frei) variieren; halte die geometrischen Rahmen fest. Ermittle symbolisch, ob der relevante Defekt im zulässigen Parameterraum erzwungen ist, oder ob ein geeigneter rangzertifizierender Minor dort nicht identisch verschwindet. Ergänzend höchstens alle Einparameterwerte aus GF(7) in derselben Karte, mit Prüfung der festgehaltenen Profile. Erfolgskriterium: Trennung zwischen strukturellem Kollaps und vermeidbarem Koordinatenfaktor, ohne neue Kerne zu ziehen. Keine Behauptung über andere Komponenten oder Profile; Abbruch, falls die Karte keine freie Richtung zulässt.

### 3. Inverser Henneberg-artiger Schritt mit Rangprofil statt bloßer Löschung

**offen** — Endlicher Test, erst nach 1: Wähle einen bereits gespeicherten straffen GF(7)-Block mit e=2, ℓ=15 für m=14, sofern vorhanden. Für jede seiner 15 möglichen Termlöschungen prüfe die Bilanz und sämtliche Schnittbudgets einer bewusst begrenzten lokalen Reparatur: höchstens zwei verbleibende Gewichtsspalten verändern, nur an Ecken des entfernten Terms und nur mit Werten aus GF(7) (projektive Richtungen genügen, wenn die gewählte Darstellung die Spaltenskalierung wirklich ausquotientiert). Die übrigen geometrischen Rahmen und Gewichte bleiben fest. Prüfe e=2, D=17, ℓ=14, σ_f=0, x=0 sowie alle erforderlichen Zulässigkeitsbedingungen und gegebenenfalls die Verfahrensergänzung. Erfolgskriterium ist mindestens ein gültiger lokaler Übergang; andernfalls nur Ausschluss dieser endlichen Reparaturklasse. Falls der vorausgesetzte 69er-Kern nicht vorliegt, abbrechen, nicht ersatzweise eine neue Suchklasse erfinden. Ein Erfolg wäre ein Beispiel, kein allgemeiner Henneberg-Satz.

**hergeleitet (Prosa)** — Reihenfolge: 1 vor 2 vor 3. Für das aktuelle Ziel ℓ=13 bei e=2 verspricht eine exakte Klassifikation der strukturellen Kreise mehr als ein gewöhnliches Pebble Game. Erst wenn die Rollen von H, lokalen Kollapseffekten und echten geometrischen Ausnahmen getrennt sind, lohnt eine systematische Theorie rang-erhaltender lokaler Schritte. Kein Statuswechsel, keine neue Steigung.
