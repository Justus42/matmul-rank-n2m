Außerhalb der Stufen, ungeprüft, kein Status.

> Abgelegt vom Begleitchat. Antwort von ChatGPT auf `auftrag-chatgpt.md`, von Justus übergeben.

# Spaltenlemma für ⟨3,2,m⟩ — Literatur, Substitution und eine konkrete Gegenprobe

**übernommen (Quelle):** Auftrag `erkundung/spaltenlemma/auftrag-chatgpt.md`, Repo `Justus42/matmul-rank-n2m`, `main` bei Commit [`55ada64204497b9a5ead877a5b9962fd7c05f3fc`](https://github.com/Justus42/matmul-rank-n2m/commit/55ada64204497b9a5ead877a5b9962fd7c05f3fc) (Merge PR #520). Gelesen: `README.md`, `lit/QUELLEN.md`; zusätzlich wegen der konkreten Fragen: `palomar/nacharbeit/n-05-bericht.md` (historischer Beweis und Körperbereich), die Beweisskizzen in `ergebnisse/schranke-familie.md`, `ergebnisse/schranke-familie-3.md`, `ergebnisse/rang-327.md`, `ergebnisse/rang-328.md` (Induktionsstruktur), sowie `verfahren/3x2x5-r25-hk71.json` und `verfahren/3x2x8-r40-hk71.json` (Gegenprobe). Kein Schreibzugriff auf das Repo, kein Lean-Lauf. Die Projektergebnisse werden aus den genannten Quellen übernommen, nicht erneut formal geprüft.

**hergeleitet (Prosa):** Hauptergebnis dieser Erkundung: Es gibt eine Dichotomie für sämtliche formatgetreuen linearen Ein- und Ausgabe-Restriktionen, welche genau eine Spalte entfernen und die erste Matrix unverändert lassen. Mindestens eine der beiden Restriktionen muss einheitlich auf den Spaltenraum wirken. Diese Dichotomie macht die Suche über F₂ vollständig aufzählbar. Bei den vorhandenen optimalen Verfahren für fünf und acht Spalten liegt die maximale Anzahl unmittelbar verschwindender Summanden jeweils bei **vier**, nicht fünf (§2.4–2.6, Code und Rohausgabe §5). Damit scheitert die universelle Strategie „jede optimale Zerlegung durch eine formatgetreue Restriktion um fünf Summanden verkürzen“. Das ist keine Widerlegung der Rangungleichung selbst. Gerade die Differenz zwischen diesen zwei Aussagen ist die zentrale Hürde.

## 1. Literaturstand

### 1.1 Bekannte Resultate und Zuwächse

**übernommen (Quelle):** Hopcroft–Kerr, TR 69-44 (1969), Satz 1, und SIAM J. Appl. Math. 20 (1971), 30–36, [DOI](https://doi.org/10.1137/0120004), [Cornell-Bericht](https://hdl.handle.net/1813/5902): obere Schranke ⌈(3pn+max(p,n))/2⌉ für ⟨p,2,n⟩. Für p=3 und n≥3 ist das 5n. Das README dokumentiert Gegenbeispiele zur allgemeinen Optimalitätsvermutung bei anderen p, insbesondere ⟨4,2,5⟩ außerhalb Charakteristik 2 und ⟨2,6,6⟩. Daraus folgt kein Gegenbeispiel für p=3.

**übernommen (Quelle):** [Tsyganov–Parkina–Samsonov–Rakhuba (TPSR), arXiv:2609.22054v1](https://arxiv.org/abs/2609.22054), [Volltext](https://pdfs.assets.alphaxiv.org/2609.22054v1.pdf), Satz 1: über jedem Körper R(⟨3,2,m⟩)>24m/5. [Yang, arXiv:2609.14393v3](https://arxiv.org/abs/2609.14393), [Volltext](https://pdfs.assets.alphaxiv.org/2609.14393v3.pdf), Satz 1: R≥⌈(24m+2)/5⌉ für m≥3. TPSR, Einleitung, verweist außerdem auf Ja'Ja' und Takche (1985) mit einer älteren F₂-Schranke ⌈105m/23⌉. Die aktuelle Projekttabelle enthält darüber hinaus die beiden Familienschranken und die exakten Werte für 7 und 8; die Erkundungsresultate werden dort ausdrücklich getrennt geführt.

**offen:** Eine publizierte allgemeine Zuwachsschranke von 5 pro Spalte oder 25 pro Fünferblock für p=3 habe ich in den konsultierten Arbeiten und der ergänzenden Websuche nicht gefunden. Das ist keine vollständige Literaturerhebung. Die genannten neueren unteren Schranken sind absolute Schranken, keine Differenzschranken. Die historischen Arbeiten Alekseyev (1985, [DOI](https://doi.org/10.1016/0196-6774(85)90019-7)) und Burichenko (2024, [DOI](https://doi.org/10.4213/dm1804)) habe ich nicht im Volltext geprüft; die kleinen Werte daraus sind hier dem README entnommen.

**hergeleitet (Prosa):** Schreibe R_m=R_K(⟨3,2,m⟩) für einen festen Körper K. Konkatenation von Verfahren mit gemeinsamem A liefert Subadditivität R_{m+k}≤R_m+R_k: Man berechnet beide Spaltenblöcke getrennt. Das ist nicht die direkte Summe dreier disjunkter Tensorfaktoren, weil A gemeinsam bleibt. Aus §2 folgt ferner R_{m+k}≥R_m+3k, daher

$$3k\le R_{m+k}-R_m\le R_k.$$

**hergeleitet (Prosa):** Insbesondere ist der Zuwachs einer Spalte zwischen 3 und 6, denn R_1=6 (die sechs A-Koeffizienten sind unabhängige bilineare Slices; das naive Verfahren liefert 6). Bei fünf Spalten ist der Zuwachs zwischen 15 und 25. Für m=3,4,5,6,7 beträgt der Einzelschritt nach den exakten Werten im README bereits 5. Für m=2 beträgt er dagegen 15−11=4: Die Zielformulierung muss also m≥3 voraussetzen. Bei ⟨2,2,m⟩ gilt nach dem exakten Ranggesetz für m≥1 der Zweierschritt +7 und ein alternierender Einzelschritt +3,+4 (m ungerade bzw. gerade).

### 1.2 Hopcroft–Kerr: historischer Beweis und heutige körperfreie Fassung

**übernommen (Quelle):** Der historische Bericht ist im Cornell-Katalog zugänglich beschrieben, der Scan selbst ließ sich in dieser Sitzung nicht abrufen. Daher beruht meine historische Einordnung auf `palomar/nacharbeit/n-05-bericht.md`, §§5.1–5.2, dessen Verfasser den vollständigen Scan gelesen hat. TR 69-44, gedruckte S. 15–16: Programme ohne Division, ganzzahlige Konstanten, keine Benutzung der Kommutativität. Reduktion der Koeffizienten modulo 2 und bilineare Normalform. Lemma 5, S. 17–18: das Teilsystem a₂₁x₂ᵢ und a₂₁x₁ᵢ+a₂₂x₂ᵢ benötigt 3n Multiplikationen. Satz 4, S. 23–24, liefert 7n/2 als Untergrenze; Satz 5, S. 24, verbindet sie mit der Konstruktion. Satz 6, S. 27, behandelt 3×2×3 mittels spezifischer Typenanalysen über F₂; für größere p,n wird die Optimalität vermutet. Die Reduktion modulo 2 betrifft die ganzzahlige Verfahrensklasse; sie rechtfertigt keine Untergrenze für beliebige Algorithmen mit rationalen oder sonstigen Körperkonstanten.

**offen:** Die genauen Zwischenschritte zwischen Lemma 5 und Satz 4 des historischen Berichts sowie eventuelle Abweichungen des SIAM-Artikels von 1971 konnte ich mangels Volltextzugriff nicht rekonstruieren. Ich gebe deshalb nachstehend die tatsächlich eingesehene moderne Argumentation wieder und behaupte nicht, dass sie mit dem historischen Beweis identisch ist.

**übernommen (Quelle):** Yang v3, §2, Lemma 3, schreibt den Ansatz Shitov zu (2026, [DOI](https://doi.org/10.13140/RG.2.2.29432.61441)). Dieser ist ein globaler Dimensionsvergleich, nicht eine Spalteninduktion. Der Primärtext Shitovs wurde nicht eingesehen. Die folgende Rechnung ist eine eigene ausgeschriebene Herleitung des von Yang angegebenen Mechanismus.

**hergeleitet (Prosa):** Für eine Zerlegung von ⟨2,2,n⟩ schreibe AB=W D(A) b(B), mit W:K^r→K^{2×n}, b(B)=(β_i(B)) und D(A)=diag(α_i(A)). W ist surjektiv, b injektiv. Nach Erweiterung zu einem unendlichen Körper und Wahl einer generischen Rang-eins-Matrix als E₁₁ kann man D(E₁₁) invertierbar annehmen (keine Nullterme). Setze H=ker W, dim H=r−2n, und U={B: erste Zeile null}. Mit f_i(u)=D(E_{i1})b(u), i=1,2, und g(u)=D(E₁₂)b(u)−D(E₁₁)b(E₁₂u) liegen f₁(U), f₂(U), g(U) in H. J=f₁(U) hat Dimension n.

**hergeleitet (Prosa):** Die Abbildung u↦(f₂(u)+J,g(u)+J) nach (H/J)² ist injektiv. Sind f₂(u),g(u) in J, so gibt es v,w∈U mit f₂(u)=f₁(v), g(u)=f₁(w). Bilde D(E₁₂)f₂(u)−D(E₂₁)g(u). Wegen der Kommutativität der Diagonaloperatoren ist dies D(E₁₁)D(E₂₁)b(E₁₂u). Auf der anderen Seite ergibt sich D(E₁₁)(D(E₁₂)b(v)−D(E₂₁)b(w)). Nach Kürzen von D(E₁₁) und Anwenden von W erhält man E₂₂u=E₁₂v−E₂₁w=E₁₂v. Linke Seite nur in Zeile 2, rechte nur in Zeile 1, also u=0. Daraus n≤2(r−3n), somit r≥7n/2. Über dem ursprünglichen Körper gilt die Untergrenze ebenfalls, weil Erweiterung den Rang nicht erhöhen kann. Diese letzte Richtung ist für absolute Schranken ausreichend, nicht unmittelbar für Differenzschranken zwischen zwei Rängen (vgl. §2.3).

### 1.3 Übertragung auf drei Zeilen

**übernommen (Quelle):** Yang v3 §§3–4 und TPSR §§2–3 setzen den Diagonaloperator-Ansatz für drei Zeilen fort. TPSR, Lemma 2: mit J⊆H, dim J=m, h=dim H, kommutierenden S,T,Z und geeigneter X gelten 5h≥9m und im Gleichheitsfall die Existenz eines nichttrivialen S,T-invarianten Unterraums in J. In der Anwendung ist h=r−3m. Die Normalisierung der α-Fasern (Lemma 1) macht den gemeinsamen Eigenvektor eines solchen Unterraums unmöglich (Lemma 3 und Satz 1).

**hergeleitet (Prosa):** Der strukturelle Unterschied: Für zwei Zeilen reichen Injektivität und ein Quotientendimensionsvergleich. Für drei Zeilen entstehen zusätzliche Relationen zwischen den beiden diagonalen Verschiebungen; TPSR nutzt deren Gleichheitsfall. Das ermöglicht keine automatische Abspaltung einzelner Spalten. Insbesondere entspricht die Spaltendimension m der Dimension des gesamten Parameters J. Ein beliebiger Unterraum von J kann zwar als Parameterraum kleinerer Breite interpretiert werden, aber sein diagonaler Abschluss braucht nicht um eine feste Zahl von Koordinaten zu schrumpfen. Genau diese Koordinaten entsprechen den Multiplikationssummanden.

## 2. Spaltenlemma: gesicherte Basisschritte und die Barriere

### 2.1 Direkte Substitution

**übernommen (Quelle):** M. Bläser, [Fast Matrix Multiplication, Theory of Computing Graduate Surveys 5 (2013)](https://theoryofcomputing.org/articles/gs005/gs005.pdf), §3.1, insbesondere S. 9–10, beschreibt die Substitutionsmethode als Elimination von Variablen durch Wahl einer linearen Relation, welche eine Multiplikation kostenlos macht. Hier verwende ich die homogene bilineare Version, ohne Division durch Variablen und über beliebigem Körper. Als verwandte algorithmische Methode siehe C. Wang, [arXiv:2603.07280](https://arxiv.org/abs/2603.07280), Abstract (Backtracking über Restriktionsklassen); dessen Volltext habe ich nicht geprüft.

**hergeleitet (Prosa):** Betrachte ein Verfahren der Länge r für m+k Spalten. Zerlege B=(B₀,B₁) mit m alten und k neuen Spalten. Die β_i eingeschränkt auf den B₁-Raum spannen dessen Dualraum: andernfalls gäbe es ein B₁≠0, für das alle β_i verschwinden, obwohl AB₁ für geeignetes A ungleich null ist. Wähle 2k dieser β_i mit unabhängigen Einschränkungen. Die Gleichungen β_i(B₀,B₁)=0 lösen sich eindeutig als B₁=L(B₀) mit linearer L. Nach dieser Substitution ist das Ergebnis in den ersten m Spalten weiterhin AB₀. Man hat mindestens 2k Terme ausgeschaltet, also R_{m+k}≥R_m+2k. Für k=1 werden zwei unabhängige Eingabevariablen eliminiert, nicht fünf Produkte garantiert. Weitere β_i können zufällig verschwinden; das Dimensionsargument allein erzwingt sie nicht.

**hergeleitet (Prosa):** Dualer, stärkerer Schritt: Die C_i spannen den gesamten Ausgaberaum (jede Matrixeinheit ist ein Produkt AB). Wähle 3k von ihnen, deren Projektionen auf die letzten k Ausgabespalten unabhängig sind. Ihr Spannraum E ist ein Komplement zum Raum der ersten m Ausgabespalten. Projiziere entlang E auf letzteren Raum und setze B₁=0. Die Projektion lässt AB₀ unverändert und tötet die gewählten 3k Terme. Somit

$$R_{m+k}\ge R_m+3k\qquad\text{für jeden Körper.}$$

**hergeleitet (Prosa):** Die beiden Ersparnisse addieren sich nicht automatisch. Für k=1 schreibe eine allgemeine Eingabesubstitution b_{m+1}=∑_j L_j b_j (L_j∈Mat₂(K)) und eine Ausgabeprojektion c'_i=c_i−P_i c_{m+1} (P_i∈Mat₃(K)). Das Ergebnis ist

$$c'_i=A b_i-\sum_j P_i A L_j b_j.$$

**hergeleitet (Prosa):** Soll es bei unveränderten alten Koordinaten genau AB₀ bleiben, muss P_i A L_j=0 für alle A,i,j gelten. Für P_i≠0 und L_j≠0 kann man A so wählen, dass es einen von L_j erreichbaren Nichtnullvektor auf einen Vektor außerhalb ker P_i abbildet. Dann ist P_i A L_j≠0. In diesen Koordinaten ist also mindestens eine der beiden Korrekturseiten null. Das ist kein bloßes Problem der Zahl der Pivotgleichungen, sondern der Struktur des verbleibenden Tensors. §2.4 erweitert diese Beobachtung auf alle formatgetreuen linearen Ein- und Ausgabeabbildungen.

**hergeleitet (Prosa):** Ein weiterer Unterschied: Das separate Rechnen einer Spalte hat Rang 6. Für ein Verfahren mit m≥3 und R_m=5m beträgt der Zuwachs dennoch höchstens 5, weil R_{m+1}≤5(m+1). Sechs für die isolierte Spalte bedeutet also nicht sechs zusätzliche, lokal abtrennbare Terme in einem gemeinsamen optimalen Verfahren.

### 2.2 Eine schwächere, tatsächlich hergeleitete Blockfassung

**hergeleitet (Prosa):** Für k=5 gilt sicher +15 (voriger Abschnitt) und höchstens +25 (Konkatenation mit dem exakten 25er-Verfahren). Für einzelne m sind aus den absoluten Untergrenzen bessere Zuwächse ableitbar: Ist L_{m+k} eine bekannte Untergrenze und U_m eine obere Schranke, so ist R_{m+k}−R_m≥L_{m+k}−U_m. Das ist kein formatstruktureller Schritt.

**offen:** Eine allgemeine Verbesserung auf +25 für fünf Spalten ist hier nicht erreicht. Diese Blockfassung hat zwar weniger lokale Strukturansprüche als eine Einspalteninduktion, ist aber als Rangbehauptung nicht wirklich schwächer als die gesamte Vermutung (s. §2.3). Auch ein universelles +4 pro Spalte ist aus dem oben stehenden Pivotargument nicht hergeleitet.

### 2.3 Äquivalenz zum Gesamtziel und ein wichtiger Körperhinweis

**hergeleitet (Prosa):** Für einen festen Körper sind folgende Aussagen äquivalent: (i) R_m=5m für alle m≥3; (ii) R_{m+1}≥R_m+5 für alle m≥3; (iii) R_{m+5}≥R_m+25 für alle m≥3. (i) impliziert (ii) und (iii); umgekehrt nimmt man für (ii) R₃=15 als Start, für (iii) die fünf Startwerte m=3,4,5,6,7. Die oberen Schranken schließen die Induktion ab. Für (iii) genügt sogar, dass die Aussage ab irgendeinem festen M gilt: Die fünf Restklassen liefern dann R_m≥5m−O(1). Falls aber irgendein R_n<5n wäre, ergäbe Konkatenation R_{tn}≤tR_n≤5tn−t für alle t, ein Widerspruch. Gleichwertig ist deshalb lim_{m→∞}R_m/m=5 oder eine untere Schranke 5m−o(m). Ein reiner konstanter Fehler wäre bereits ausreichend.

**hergeleitet (Prosa):** Körpererweiterung: Aus R_K(m)≥R_L(m) und R_K(m+1)≥R_L(m+1) für L/K folgt keine Ordnung der Differenzen. Man darf eine relative Schranke über unendlichen Körpern daher nicht allein mit dem üblichen Erweiterungstrick zu einer relativen Schranke über endlichen Körpern machen. Für den Umweg über R_L(m)=5m und die ganzzahlige obere Schranke geht es hingegen. Die folgenden linearen Aussagen gelten direkt für beliebiges K.

### 2.4 Strukturlemma für formatgetreue Restriktionen (beliebige Blockbreite)

**hergeleitet (Prosa):** Sei V=K^{m+k}, W=K^m. Identifiziere die Zeilen von B und C mit V bzw. W. Wir untersuchen *alle* K-linearen Abbildungen J:W²→V² und Q:V³→W³ mit unverändertem A, die

$$(*)\qquad Q(A\otimes I_V)J=A\otimes I_W\quad\text{für alle }A\in K^{3\times2}$$

erfüllen. Die Bedingung umfasst auch freie Wahl der Ein- und Ausgabebasis und nicht nur Koordinatenspalten. Nicht umfasst sind eine zusätzliche beliebige Transformation des A-Faktors, Terme umschreibende Flip-Schritte oder nachträgliche Rangreduktionen durch Kombination von Summanden. Die Zählung unten betrifft ausschließlich unmittelbar verschwindende Terme einer gegebenen Zerlegung.

**hergeleitet (Prosa):** Schreibe J=(J_{jv}) als 2×2-Blockmatrix und Q=(Q_{ui}) als 3×3-Blockmatrix; J_{jv}:W→V, Q_{ui}:V→W. Testen auf A=E_{ij} ergibt die exakte Bedingung

$$(1)\qquad Q_{ui}J_{jv}=\delta_{ui}\delta_{jv}I_W\quad(1\le u,i\le3,\ 1\le j,v\le2).$$

**hergeleitet (Prosa):** Setze j₀=J₁₁, q₀=Q₁₁. Dann q₀j₀=I_W, V=U⊕L mit U=im j₀ und L=ker q₀, dim L=k. Definiere die Abweichungen D_{jv}=J_{jv}−δ_{jv}j₀ und E_{ui}=Q_{ui}−δ_{ui}q₀. Aus (1) folgen q₀D_{jv}=0, E_{ui}j₀=0 und E_{ui}D_{jv}=0. Umgekehrt sind diese drei Bedingungen zusammen mit q₀j₀=I_W hinreichend für (1) (ausmultiplizieren).

**hergeleitet (Prosa):** Sei P=∑_{j,v} im D_{jv}⊆L. Alle Eingabeabweichungen nehmen Werte in P an, alle Ausgabeabweichungen verschwinden auf U+P und faktorisieren also über L/P. Damit ist die Flexibilität eines k-Spalten-Blocks in zwei Anteile geteilt, d=dim P und k−d. Für k=1 folgt eine vollständige Dichotomie:

- d=0: J=I₂⊗j₀, Q beliebige kompatible Linksprojektion (Q(A⊗I)J=A⊗I).
- d=1: P=L, also E_{ui}=0 auf U+L=V und Q=I₃⊗q₀; J ist eine beliebige Sektion von I₂⊗q₀.

**hergeleitet (Prosa):** Die Dichotomie zeigt, warum zwei freie Substitutionen nicht kombiniert werden können. Für k=5 erlaubt die Normalform dagegen echte gemischte Fälle d=1,2,3,4. Sie reduziert eine mögliche Blocksuche auf eine Zerlegung U⊕P⊕L' mit dim P=d und dim L'=5−d sowie die beiden unabhängigen Arten von Abweichungen. Sie garantiert für sich noch keine Anzahl ausgeschalteter Terme.

### 2.5 Exaktes Löschkriterium für k=1

**hergeleitet (Prosa):** Bezeichne die Form β_i durch ihren Zeilen-Koeffizientenvektor in (V*)² und C_i durch den V³-Vektor γ_i. Ein Summand mit α_i≠0 verschwindet unter (*) genau dann, wenn β_i J=0 oder Qγ_i=0. Es gibt zwei exhaustive Fälle (bei festem A):

**hergeleitet (Prosa):** Fall J (spalteneinheitliche Eingabe): Wähle eine Hyperebene H⊂V, H=ker h, h∈V*\{0}. J hat Bild H²; daher verschwinden genau die β_i∈(Kh)², unabhängig von der Wahl der Basis in H. Sei Z_J(h) ihre Indexmenge. Aus (1) folgt, dass Q auf H³ eine feste Isomorphie nach W³ ist. Sein Kern ist ein beliebiges Komplement zu H³. Eine weitere Menge von Indizes S (disjunkt zu Z_J) kann daher genau dann gleichzeitig ausgeschaltet werden, wenn span{γ_i:i∈S}∩H³=0. Äquivalent: Die Abbildung π_h:V³→K³, γ↦(h(γ_1),h(γ_2),h(γ_3)), ist auf diesem Spannraum injektiv. Jede solche Teilmenge ihres Graphen lässt sich zu einem Komplement ergänzen (Basis der Quotientenprojektion ergänzen).

**hergeleitet (Prosa):** Fall Q (spalteneinheitliche Ausgabe): Wähle eine Gerade L=Kl⊂V. Die festen gelöschten Indizes Z_Q(l) sind γ_i∈L³. Die restliche Eingabesubstitution J ist eine Sektion von I₂⊗q₀. Für die zusätzliche Löschung von β_i, i∈S, ist notwendig und hinreichend, dass ihr Spannraum im Dualraum (V*)² die Annihilator-Hyperebenenbedingung erfüllt: span{β_i:i∈S}∩(L^⊥)²=0. Denn q₀⊕q₀ muss auf dem gemeinsamen Kern der β_i surjektiv bleiben; dessen Bild ist genau dann der gesamte Zielraum, wenn kein nichtnuller zurückgezogener Zielkovektor im Spannraum der β_i liegt. Dann kann eine lineare Sektion mit Bild in diesem Kern gewählt werden. Das Kriterium ist wieder Injektivität von π_l:β↦(β_1(l),β_2(l)) auf dem Spannraum.

**hergeleitet (Prosa):** In beiden Fällen reicht es, alle nichtnullen h bzw. l bis auf Skalierung zu testen und alle Mengen von höchstens drei bzw. zwei Vektoren zu durchlaufen, deren Projektionen unabhängig sind. Der zugehörige Spannraum kann weitere vorhandene Terme enthalten; deshalb muss man nicht nur die Basisgröße, sondern **alle Indizes** im Spannraum zählen (auch Wiederholungen). Ein maximierender Löschraum besitzt eine Basis aus den darin vorkommenden Vektoren; die Enumeration ist also vollständig. Über F₂ gibt es 2^{m+1}−1 Normalen/Geraden (hier ist m die kleinere Breite).

**hergeleitet (Prosa):** Nützliche hinreichende Bedingungen (charakteristikfrei): Im Fall J sei z=|Z_J(h)| und p der Rang der π_h(γ_i) für die übrigen Indizes. Man kann mindestens z+p Produkte löschen. Die Annihilatoren des Bilds der übrigen γ im 3-dimensionalen Quotienten bilden einen Raum der Dimension 3−p. Projiziert man das Gesamtprodukt auf diese (3−p) unabhängigen Ausgabekomponenten der ausgewählten Spaltenrichtung, liefern nur die z festen Terme Beiträge. Restriktion der B-Eingabe auf die gewählte Richtung (eine Sektion zu h) gibt ein ⟨3−p,2,1⟩-Produkt mit Rang 2(3−p), weil seine A-Formen linear unabhängig sind. Deshalb z≥2(3−p). Folglich garantiert z≥1 mindestens vier Löschungen, z≥3 mindestens fünf; bei z=2 reichen p=3, bei p=2 ist die einfache Zählung nur vier. Wenn keine β eine Zeilenrichtung h allein benutzt, ist z=0 für jede Hyperebene und dieser Zusatzgewinn fehlt. Die Bedingungen z≥1 bzw. z≥3 für eine passende Richtung sind nicht allgemein hergeleitet. Dual erhält man im Fall Q für z=|Z_Q(l)| und p=rk der übrigen β-Projektionen die Ungleichung z≥3(2−p), durch Restriktion von B auf die (2−p)-dimensionale annihilierende Richtung in K² entlang l und Projektion des Ergebnisses auf eine zu l duale Spaltenrichtung. Dies ergibt mindestens z+p Löschungen.

### 2.6 Gegenprobe an optimalen HK-Verfahren

**hergeleitet (Prosa):** Ich habe die beiden Repo-Verfahren über F₂ ausgewertet, vorher sämtliche Brent-Koeffizientenidentitäten nachgerechnet (900 bzw. 2304 Gleichungen). Das vollständige Skript und seine Rohausgabe stehen in §5. Für die Ausgangsbreiten N=5,8, also die Übergänge 5→4 und 8→7, ergibt sich:

| N, Länge | Anzahl Richtungen je Fall | Maximum Fall J | Maximum Fall Q | Maximum insgesamt |
|---|---:|---:|---:|---:|
| 5, 25 | 31 | 4 | 4 | 4 |
| 8, 40 | 255 | 4 | 4 | 4 |

**hergeleitet (Prosa):** In beiden Fällen sind die Ränge der Ausgangs- und Zielbreite laut README exakt 5N bzw. 5(N−1), insbesondere auch über F₂. Die getesteten Zerlegungen sind deshalb optimal. Dennoch kann keine einzige Restriktion (*) ihrer Terme unmittelbar fünf löschen. Das ist ein Gegenbeispiel zur stärkeren Aussage „für jede optimale Zerlegung existieren solche J,Q, die mindestens fünf Summanden direkt annullieren“. Es widerlegt **nicht** R_N≥R_{N−1}+5; diese Rangrelation gilt für beide Beispiele. Es schließt auch nicht aus, dass ein Verfahren zuerst umgeschrieben oder nach der Restriktion weiter reduziert werden kann. Die Rechnung ist nur für den Grundkörper F₂ durchgeführt; keine Aussage über Maxima nach Körpererweiterung oder beliebige A-Reparametrisierung.

**hergeleitet (Prosa):** Bemerkenswert ist, dass diese Barriere schon beim exakt bekannten Übergang 5→4 auftritt; sie ist also keine Besonderheit eines offenen m=9-Zweigs. Beim 8er-Verfahren liefert der Fall J für *jede* der 255 Richtungen genau vier als Optimum, nicht bloß für eine ungünstige Koordinatenspalte. Ein Wechsel der Spaltenbasis innerhalb des Grundkörpers kann dieses Hindernis nicht beseitigen. Die Verfahren sind nach ihren JSON-Metadaten zyklische Bandkonstruktionen. Das erklärt heuristisch, warum lokale Kopplung über eine einzelne Spalte hinaus relevant ist; die numerische Aussage stützt sich dagegen auf die vollständige Enumeration.

## 3. Brücke zu den Familiensätzen

**übernommen (Quelle):** `ergebnisse/schranke-familie.md`, §3, beschreibt für m=5k+2, r=24k+10 einen globalen Gleichheitsfall von Yang. Die Ränge von L,H und die Dimensionen von N,S,K′ sind dadurch festgelegt; die Abschätzung dim K″+3m≤3 dim K′+dim f₀(N) führt zu dim K″=3m. In der α-Faserzerlegung wird daraus eine stark eingeschränkte Modulstruktur. Das frühere m=7-Argument (`ergebnisse/rang-327.md`, §3) ist ein Spezialfall mit einem ausgezeichneten Vektor und einer lokalen Brent-Unvereinbarkeit.

**übernommen (Quelle):** `ergebnisse/schranke-familie-3.md`, §3: für m=5k+3, r=24k+15 bleiben drei Restfälle. Der Satz (K) wird für allgemeine m,r formuliert, unter der Bedingung dim K″=dim K′+dim J³₀; daraus folgt dim V₀+12m≤4 dim K″. Der globale Dimensionsvergleich schließt die drei Fälle für k≥2 aus. Der Fall k=1 benötigt die zusätzlichen D1–D4/E0/E1/Pencil-Bausteine in `ergebnisse/rang-328.md`, §3. Diese Notizen enthalten keine Extraktion einer kleineren Multiplikationszerlegung.

**hergeleitet (Prosa):** Die natürliche Periodizität fünf stammt aus dem Nenner der Schranke 24m/5. Mit x=5r−24m fixiert die erste ausgeschlossene Familie x=2, die zweite x=3. Eine hypothetische Elimination von fünf Spalten und 24 Produkten erhält x; eine von 25 Produkten reduziert x um 5:

$$x' = 5(r-a)-24(m-5)=x+120-5a.$$

**hergeleitet (Prosa):** Die hergeleiteten Familienschranken wachsen je Fünferblock um 24, nicht 25, und liefern lediglich konstante Restklassenbedingungen an x. Der Zielwert 5m bedeutet x=m. Deshalb ist die Zahl fünf in den bisherigen Familienargumenten kein Indiz für ein +25-Blocklemma. Es fehlt eine strukturelle Extraktion von mindestens 25 Koordinaten oder eine andere Bilanz, die mit jeder Blockverkleinerung einen Defekt von wenigstens fünf abzieht. Eine solche Extraktion muss nicht direkt von einer konkreten optimalen Zerlegung ausgehen (vgl. die Gegenprobe).

**hergeleitet (Prosa):** Kleinster nicht bereits durch bekannte absolute Ränge entschiedener Test, gemäß gelesener README-Tabelle: R₉≥R₈+5, d.h. R₉≥45. Für das Fünferblocklemma: m=4, also R₉≥R₄+25, dieselbe 45er-Untergrenze. Der unmittelbare nächste Test wäre m=5→10 und m=6→11, anschließend 7→12 und 8→13. Die Familien liefern für letztere zwei Schritte bereits 59 bzw. 64, also ausgehend von 35 bzw. 40 einen Zuwachs ≥24, aber noch nicht 25. Die Erkundungsergebnisse zu Charakteristik ≠2 werden nicht als abgeschlossene Rangwerte verwendet.

**offen:** Ich sehe in den gelesenen Familienbeweisskizzen keine induktive Struktur, die sich schon jetzt auf +25 übertragen lässt. Die allgemeinen Zwischenlemmata (insbesondere K1–K3, D1–D4) sind für globale Defekt- und Wachstumsabschätzungen wertvoll. Ob daraus ein geeigneter kleiner *Quotient* oder eine lokale Defektladung konstruiert werden kann, ist offen. Die tieferen Lean- und Erkundungsdateien habe ich dafür nicht gelesen; es wäre daher unzulässig, eine mögliche Induktion im gesamten Repo auszuschließen.

## 4. Einschätzung und kleinste nächste Hürde

**hergeleitet (Prosa):** Das Ranggesetz ist mit allen bisher genannten Daten vereinbar. Die unmittelbare Löschstrategie über eine Spalte ist dagegen in der präzisierten universellen Form bereits an bekannten optimalen Verfahren gescheitert. Eine weitere Suche ausschließlich nach einem Paar J,Q, das fünf Terme einer beliebigen optimalen Zerlegung direkt tötet, ist über F₂ nicht sinnvoll. Man muss entweder die Zerlegung vor/nach der Restriktion verändern, zusätzliche A-Faktor-Freiheit nutzen, auf Blöcke übergehen oder das Ranggesetz durch eine globale Ungleichung statt per Extraktion erreichen.

**offen:** Konkret kleinste neue Frage (zunächst N=5, danach N=8; über F₂, A fest): Lässt sich eine Restriktion (*) finden, die vier Terme entfernt und danach eine **zusätzliche** Multiplikation durch eine lokale Umgruppierung spart? Ein vollständig prüfbarer hinreichender Test: Für jeden α-Typ a bilde nach der Restriktion die Matrix M_a=∑_{i:α_i=a}(β_i J)⊗(Qγ_i), ggf. nach Skalierung der α_i. Ersetze die zugehörigen Terme durch eine Rangfaktorisierung von M_a. Ist ∑_a rk M_a≤5(N−1)? Der Test ist strikt stärker als das bloße Zählen unmittelbar gelöschter Terme, verwendet ausschließlich lineare Algebra und kann zunächst an den bekannten Verfahren kalibriert werden. Über F₂ gibt es keine nichttriviale Skalierung. Ein positives Beispiel ist kein universelles Lemma; ein negatives Beispiel schließt nur diese spezielle Art der Umgruppierung aus. Dieser zusätzliche Test wurde hier nicht ausgeführt.

**hergeleitet (Prosa):** Für eine exakte Auswertung des neuen Tests genügt es nicht, nur die in §5 gefundenen Lösch-Basen zu betrachten: Unterschiedliche Ergänzungen zum jeweiligen Komplement bzw. unterschiedliche Sektionen können das Verhalten der Restterme ändern. Im Fall J können für jeden h alle Komplemente zu H³ als Graphen von K³→H³ parametrisiert werden (2^{9(N−1)} Möglichkeiten über F₂ vor Einschränkungen); analog im Fall Q alle Sektionen mit 2^{4(N−1)} Möglichkeiten. Bereits vorgeschriebene Löschvektoren geben lineare Gleichungen an diese Graphen und reduzieren die Zahl freier Parameter. Für N=5 ist dies eine konkrete endliche Suchaufgabe; die Exponenten sind nicht als Laufzeitschätzung zu verstehen.

**offen:** Alternativer Blockauftrag: Teste für k=5 die Normalform (1) mit d=0,…,5 an einem bekannten HK-Verfahren mit N≥8 und N−5≥3, z.B. N=8→3. Gesucht wäre eine Restriktion mit 25 verschwindenden Termen oder eine mit einer kleineren Löschzahl und anschließender Rangfaktorisierung. Anders als bei k=1 sind die gemischten Fälle 1≤d≤4 erlaubt; das ist der konkrete zusätzliche Freiheitsgrad, den der Blockweg nutzen kann. Diese Enumeration wurde nicht ausgeführt. Selbst eine erfolgreiche Extraktion für einige HK-Verfahren wäre nur eine Konstruktionsbeobachtung, noch keine Untergrenze für beliebige Zerlegungen.

**offen:** Ein für den Beweis relevanterer, aber wesentlich härterer Auftrag ist, für eine *hypothetische* Zerlegung von Länge 5N−1 oder kleiner zu zeigen, dass entweder eine lokale Vereinfachung die gewünschte Extraktion erlaubt oder die globale Defektbilanz den Defizitfall direkt ausschließt. Die Gegenbeispiele von §2.6 haben Länge genau 5N; sie widerlegen eine universelle Extraktion auch für optimale Zerlegungen, aber nicht eine speziell auf verbotene Defizit-Zerlegungen beschränkte Strukturbehauptung. Dies ist der sinnvollste verbleibende logische Hebel für einen Induktionsbeweis.

## 5. Reproduzierbare Gegenprobe (JavaScript, exakte F₂-Arithmetik)

**hergeleitet (Prosa):** Die folgende Routine `score` wurde mit `verify` in der JavaScript-Toolumgebung ausgeführt; die JSON-Daten wurden dabei direkt aus den beiden oben genannten Repo-Dateien bei festem SHA gelesen. Der beigefügte Node.js-Einleser ist die lokale Entsprechung dieses Abrufs, nicht separat ausgeführt. Lokal den genannten Commit auschecken, das Skript als `spaltencheck.cjs` im Repo-Wurzelverzeichnis speichern, `node spaltencheck.cjs` ausführen. Kein Zufall, keine Fließkomma-Rangschätzung. Bitvektoren passen hier in 32-Bit-Operationen (maximal 24 Bits); nicht unverändert für große N verwenden. h ist als Bitmaske der Spaltenkoordinaten kodiert; `basis` sind gepackte volle Vektoren, `z` und `other` Produktindizes (1-basiert). `hist` zählt, bei wie vielen Richtungen welches lokale Maximum erreicht wird.

```javascript
const fs = require('node:fs');

function score(data,side){
 const m=data.m, mask=(1<<m)-1, products=data.products;
 const pack=x=>x.flat().reduce((s,a,i)=>s|((Number(a)&1)<<i),0);
 const b=products.map(p=>pack(p.v)), c=products.map(p=>pack(p.w));
 const [fixed,other,nf,no]=side==="J"?[b,c,2,3]:[c,b,3,2];
 const parity=x=>{let p=0;while(x){p^=1;x&=x-1}return p};
 let best=-1,witness=null, hist={};
 for(let h=1;h<=mask;h++){
  let z=[],keep=[];
  for(let i=0;i<products.length;i++){
   let ok=true;for(let j=0;j<nf;j++){
    let v=(fixed[i]>>(j*m))&mask;
    if(v!==0&&v!==h)ok=false;
   }
   if(ok)z.push(i);else keep.push(i);
  }
  const freq=new Map();
  for(let i of keep)freq.set(other[i],(freq.get(other[i])||0)+1);
  const items=[...freq.keys()].map(v=>{
   let p=0;for(let j=0;j<no;j++)
    p|=parity(((v>>(j*m))&mask)&h)<<j;
   return [v,p];
  }).filter(x=>x[1]!==0);
  let loc=-1, win=null;
  function dfs(start,V,P,basis){
   let count=z.length;for(let v of V)count+=freq.get(v)||0;
   if(count>loc){
    loc=count;win={h,z:z.map(i=>i+1),basis,
     other:keep.filter(i=>V.includes(other[i])).map(i=>i+1)};
   }
   if(basis.length===no)return;
   for(let j=start;j<items.length;j++){
    let [v,p]=items[j];if(P.includes(p))continue;
    dfs(j+1,V.concat(V.map(x=>x^v)),
        P.concat(P.map(x=>x^p)),basis.concat(v));
   }
  }
  dfs(0,[0],[0],[]);hist[loc]=(hist[loc]||0)+1;
  if(loc>best){best=loc;witness=win}
 }
 return {side,best,hist,witness};
}
function verify(d){
 const m=d.m,p=d.products;
 let checks=0;
 for(let i=0;i<3;i++)for(let j=0;j<2;j++)
 for(let k=0;k<2;k++)for(let l=0;l<m;l++)
 for(let a=0;a<3;a++)for(let b=0;b<m;b++){
  let v=0;
  for(const t of p)
   v^=(Number(t.u[i][j])*Number(t.v[k][l])*Number(t.w[a][b]))&1;
  if(v!==Number(i===a&&j===k&&l===b))throw Error("Brent");
  checks++;
 }
 return checks;
}
for(const m of [5,8]){
 const d=JSON.parse(fs.readFileSync(
  `verfahren/3x2x${m}-r${5*m}-hk71.json`, 'utf8'));
 console.log(JSON.stringify({m,checks:verify(d),J:score(d,"J"),Q:score(d,"Q")}));
}
```

**hergeleitet (Prosa):** Vollständige Rohausgabe des ausgeführten Kerns (mit GitHub-Einleser statt lokalem Node-Einleser):

```text
{"m":5,"checks":900,"J":{"side":"J","best":4,"hist":{"4":31},"witness":{"h":1,"z":[1,2],"basis":[1252,1536],"other":[3,9]}},"Q":{"side":"Q","best":4,"hist":{"3":24,"4":7},"witness":{"h":1,"z":[12,23],"basis":[33,1],"other":[1,2]}}}
{"m":8,"checks":2304,"J":{"side":"J","best":4,"hist":{"4":255},"witness":{"h":1,"z":[1,2],"basis":[1792,8470592],"other":[4,16]}},"Q":{"side":"Q","best":4,"hist":{"3":244,"4":11},"witness":{"h":1,"z":[1,18,38],"basis":[1],"other":[2]}}}
```

**hergeleitet (Prosa):** Vollständigkeit des Algorithmus: `fixed` bezeichnet die Faktoren der spalteneinheitlichen Seite, `other` die der frei wählbaren Seite. `z` prüft zeilenweise Mitgliedschaft in der Geraden Kh. `items` enthält die verschiedenen übrigen Vektoren mit nichtnuller Projektion. `V` und `P` sind in `dfs` der gesamte Spannraum der bisherigen Basis bzw. sein gesamter projizierter Spannraum; XOR ergänzt jeweils die zweite Nebenklasse, wenn die Projektion des neuen Vektors außerhalb von `P` liegt. Die Injektivität bleibt dadurch erhalten. Jeder erlaubte Spannraum, der durch vorkommende Vektoren erzeugt wird, besitzt eine solche Basis, welche in einer der aufsteigenden Indexfolgen besucht wird. Die Frequenzsummation über `V` zählt sämtliche übrigen Terme. Die Fälle J und Q sind nach §2.4 exhaustiv. Die maximale Suchgröße in Basisvektoren beträgt drei bzw. zwei. Die Rohausgabe belegt damit den oben beschriebenen Löschtest, vorausgesetzt die Prosa-Dichotomie und das Löschkriterium halten der unabhängigen Lesung stand.

## 6. Abschlusstabelle

| Frage | Ergebnis | Offene Stelle |
|---|---|---|
| 1 — Literaturstand | **übernommen (Quelle):** HK, Yang v3, TPSR; für zwei Zeilen exaktes Ranggesetz und globale Dimensionsargumente; **hergeleitet (Prosa):** kein Schluss auf einen +5-Zuwachs für drei Zeilen aus diesen absoluten Schranken. | **offen:** genauer historischer Beweisgang von HK Satz 4 (Scan nicht abrufbar); keine vollständige Literaturerhebung. |
| 2 — Direkte Substitution | **hergeleitet (Prosa):** universell +2k über B, +3k über C; allgemeine Normalform (*) und Dichotomie für k=1. Gegenprobe F₂: maximal 4 unmittelbar löschbare Terme bei optimalen Verfahren N=5,8. | **offen:** universeller Zuwachs +4 bzw. +5; Block +25; andere Restriktions- und Umformungsstrategien. |
| 3 — Brücke zum Repo | **hergeleitet (Prosa):** Familien behandeln feste Defekte x=2,3; keine nachgewiesene Blockextraktion. Kleinster offener Test: R₉≥45, sowohl 8→9 als auch 4→9. | **offen:** induktiver Quotient oder Defektabbau um 5 je Fünferblock. |
| 4 — Konkrete Hürde | **hergeleitet (Prosa):** die Einspalten-Extraktionsstrategie in der universellen direkten Form scheitert bereits an optimalen bekannten Zerlegungen. | **offen:** zusätzliche Rangreduktion nach vier Löschungen; gemischte Blockfälle; insbesondere Struktur nur für hypothetische Defizit-Zerlegungen. |
