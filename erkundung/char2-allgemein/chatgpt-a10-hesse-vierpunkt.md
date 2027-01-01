Außerhalb der Stufen, ungeprüft, kein Status. (Kopfzeile vom Begleitchat ergänzt, 01.01.2027; Dots erste Zeile steht darunter. Wörter wie „geprüft“ bezeichnen hier Rechenprüfungen, keinen Status nach Abschnitt 5.)

Außerhalb der Stufen, keine Änderung am Repository. Neue Herleitungen ohne unabhängige Gegenlese.

# A₁₀: Hesse-Defekt — Viererbogen, Ergänzungspol und gemeinsame Eckkoeffizienten

Dot, 1. Januar 2027. Lesestand [`1623d26c74609a3b78d7b7a4a56be92978b74945`](https://github.com/Justus42/matmul-rank-n2m/commit/1623d26c74609a3b78d7b7a4a56be92978b74945), main, Merge #2252. H = hergeleitet, N = nachgerechnet, Ü = übernommen, V = vermutet.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **Satz V4:** Jeder vierpunktige Defektträger ohne kollineares Tripel ist ausgeschlossen. | H/N, körperuniforme kleine Inzidenz-/Determinantenrechnung | Hesse-Rest A₁₀, dim D=1, alle char ≠3; auch char 2 relativ zum übernommenen AF/U-Eingang |
| Rang 2: 30 Viererkappen → 6 durch die Ergänzungsgleichung, die sechs fallen über die Eckkoeffizienten. | H/N | sämtliche Rang-zwei-Viererkappen |
| Rang 1: drei Typen (Richtung außerhalb der vier singulären Büschelklassen, gewöhnliches Geradenpaar, Spezialgerade mit zwei Punkten); jeder Typ fällt. | H/N | auch tatsächliche Doppelbelegungen auf reinen Dreiecksseiten; alle char ≠3 |
| **Lemma EP:** In der einzigen Preisgleichheit wird die vierte Bedingung auf einer Spezialgeraden durch den Pol in der Ergänzungskoordinate geliefert. | H/N | binäre Quadratik mit einem rationalen G-Kanal; kein Hesse-spezifischer Rechenansatz erforderlich |
| **Satz EK:** Bei ausschließlich inaktiven echten Geraden sind für drei aktive reine Seiten höchstens drei Defektpunkte mit lokalem H′-Rang 2 möglich; bei einer oder zwei aktiven Seiten liegen diese Punkte auf höchstens zwei Geraden. | H/N | beliebig großer K; Hesse, bzw. dieselbe reine Dreiecksarchitektur |
| Insbesondere höchstens sechs lokale Rang-zwei-Punkte im Hesse-Defekt; bei sechs müssen (für eine oder zwei aktive reine Seiten) zwei gewöhnliche Geraden derselben Klasse deren Träger bilden. | H | alle char ≠3, ohne Vorgabe |K| |
| Vier Punkte mit Dreierkollinearität: der vierte muss P* sein. Die verbleibende nichtreine Dreierrelation auf der Geraden und der G-Kanal bei P* sind noch nicht ausgeschlossen. | H | kein Viererbogen |
| Rang 50 über jedem Körper nicht abgeschlossen. | Ü/H | größerer Hesse-Defekt, K₀=0, L=17, B₁₀ weiterhin nicht erledigt |

**Urteil.** Der Angriff erhält einen körperuniformen Ausschluss **aller** Viererbögen als Defektträger und eine neue Schranke für beliebig große Träger. Gegenüber dem letzten Bericht ist neu, dass nicht nur der Quadratenteil der Defektgleichung, sondern der gekoppelte Ergänzungskanal G und die identischen Koeffizienten von k,Tk,Nk an den Ecken ausgewertet werden. Keine Enumeration von Ω-Rahmen oder Y-Blockzerlegungen. Die vierpunktige Lage mit drei kollinearen Punkten bleibt offen; ein Abschluss des gesamten Hesse-Rests oder des Rangproblems wird nicht beansprucht.

## 0. Eingänge [Ü]

- `erkundung/char2-allgemein/chatgpt-a10-hesse-y.md`, in #2252 abgelegt, §§0–5, insbesondere (1), O, T, I, D3, Q4. Dort sind die acht gewöhnlichen echten Geraden, vier Büschelrichtungen und das reine Trägerdreieck hergeleitet. Unabhängige Gegenlesung hierzu ist in #2252 beauftragt, nicht vorausgesetzt als bereits erfolgt.
- `chatgpt-a10-ungerade.md`, §§2.2, 2.3, 3.1, insbesondere B=(π₀,π₀T,π₀N) und dim D≤1; in diesem Angriff die Operatorgleichungen und Vorzeichen nachgelesen. AF = `chatgpt-a-familie-9-11.md`, BHE = `chatgpt-a10-basisstellen-hermite.md` sowie Gegenlesung #2248 sind die dort genannten Eingänge. Keine neue Gesamtgegenlesung ihrer Profilreduktionen. Char 2 wie im Hesse-Bericht relativ zur gleichen Block-/Defektarchitektur; char 3 fällt bereits in BHE.
- Außerhalb dieser Hesse-Lage wird kein Schluss über A10 beansprucht. Alle neuen Sätze sind hier bedingte Konsequenzen der genannten Eingänge.

### Notation

[Ü] V=⊕_P X_P, dim V=19, H₀=F h₀, H′=H/H₀, V₀=Sym²(A)⊗h₀ (dim6), V/V₀ dim13. D=F k, K= {P:k_P≠0} (hier K als Punktmenge, der Körper sei F). Die drei tatsächlichen Pfadzeilen einer Ω-Stelle sind z, l=Tz, n=Nz. Pfadraum C_ω, Rohgerade L_ω mit Normale n_ω; nicht zu verwechseln mit der dritten Pfadzeile n. Es gibt acht echte Geraden L_i mit je zwei gleichen projektiven H′-Richtungen h_i; jede kommt mindestens einmal vor. Die drei unabhängigen Zusatznormalen liefern drei reine Seiten E₁,E₂,E₃ (nichtkonkurrent), deren reine Quadraträume C⁰_E=Sym²(E)⊗h₀ in den Pfadspannen liegen; sie können aus einer tatsächlichen reinen Stelle oder durch Subtraktion zweier echter Stellen auf gleicher Gerade entstehen. Alle Pfade auf einer Gerade, auch solche Differenzen, sind in L∪K getragen. Außerhalb der Geraden gilt (Hesse-Bericht (1))

```
(n_ω P) (z_{ω,P}, l_{ω,P}, n_{ω,P}) = s_ω (k_P,T_P k_P,N_P k_P).       (1)
```

[Ü] Für s_ω≠0 gilt L_ω∩K=∅. Solche tatsächlichen Stellen nennen wir aktiv, die anderen inaktiv. Außerhalb des Dreiecks X_P=span(k_P,T_P k_P,N_P k_P); an einer Nicht-Ecke auf genau einer Seite und außerhalb K ist d_P≤1. H′-Projektion ρ lässt neben h₀ auch G₀ weg; an jedem Punkt hat sie die Form P²⊗H′_P. V₀-Elemente können an mehreren Punktblöcken nichtreine Beiträge besitzen; es ist **nicht** erlaubt, pauschal ρ pr_P(V₀)=0 zu setzen. Die folgenden Eck- und Polargumente vermeiden genau dies.

## 1. Sämtliche vierpunktigen Defektträger ohne Dreiergerade: gemeinsame Ergänzung [H]

Sei K={P₁,…,P₄} mit je drei unabhängig. Normierung zunächst in der gemeinsamen affinen Karte π₀. Die eindeutige Relation ∑λ_i P_i=0 hat alle λ_i≠0. Für jedes k′∈{k,Tk,Nk} gilt π₀ k′=0, also

\[
 h_{P_i}(k')=\lambda_i h(k'),\qquad \sum_i x_{P_i}(k')=0.          \tag{2}
\]

Folglich gibt es für jedes k′ eine **lineare Form G_{k′} auf A** mit x_{P_i}(k′)=λ_i G_{k′}(P_i). Dies ist genau die vierte Ergänzungsgleichung (Rang der Punktmatrix 3, einziger Relationsvektor λ). Mit den beiden gemischten Formen F_j, ℓ_j aus AF gilt an allen vier Punkten

\[
 F_j(P_i)h(k')=\ell_j(P_i)G_{k'}(P_i),\quad j=1,2.                \tag{G4}
\]

Diese Gleichung ist homogen; man darf danach in die feste Hesse-Karte wechseln. h₀ ist ausgeglichen (F_j h₀=0). Setze r=dim span(h(k) mod h₀,h(Tk) mod h₀,h(Nk) mod h₀). Ist r=0, greift der alte Satz I. Andernfalls sind an jedem K-Punkt mindestens r lokale H′-Richtungen vorhanden. P* gehört **nicht** zu K: dort ist F₁,F₂ auf H′ gemeinsam injektiv, sodass (2) bei λ_i≠0 r=0 erzwingt. Für r=2 sind alle vier Punkte gemeinsame Hesse-Basispunkte außer P*. In r=1 sei h_c die gemeinsame nichtreine Richtung. Dann K⊂{κ h_c=0}. 

[H] **Quadratabschluss.** S_K=span(P_i²) ist vierdimensional und enthält keine anderen Punktquadrate. Zwei unabhängige Quadriken aus paarweise gepaarten Verbindungsgeraden annullieren S_K: (P₁P₂)(P₃P₄) und (P₁P₃)(P₂P₄). Ihr gemeinsames Nullstellenbild ist genau K, weil keine drei kollinear sind. Die Unabhängigkeit der vier Quadrate folgt z.B. durch ein Paarprodukt, das drei Punkte enthält und den vierten nicht. Dies gilt für symmetrische Tensoren einschließlich char 2; ein Produkt zweier Linearformen wirkt durch entsprechende Kontraktion, ohne Halbierung.

### 1.1 Drei reine Eckdimensionen [H]

Für jede Ecke R des reinen Dreiecks liegt v_R=R²⊗h₀ in beiden zugehörigen reinen Pfadräumen. Also ist seine Blockzerlegung auf {R}∪K getragen. Für R∉K ist R² außerhalb S_K; bei R∈K sind die vier K-Quadrate unabhängig. Vergleich sämtlicher H-Koeffizienten ergibt in beiden Fällen: Alle anderen Blöcke tragen H=0, der R-Block hat H genau R²⊗h₀. Weil P*∉K, haben die anderen Null-H-Blöcke auch G=0. Am R-Block ist G ebenfalls 0 (falls R=P*, aus der ganzen G-Komponente des reinen v_R). Somit v_R∈X_R. Die drei verschiedenen Ecken liefern drei **zusätzliche reine** Dimensionen über allen lokal gezählten H′-Dimensionen, auch wenn eine Ecke in K liegt. Die übrigen Elemente eines reinen Seitenraums müssen nicht punktweise rein sein.

## 2. Rang 2 — alle 30 Viererkappen [H/N]

### 2.1 Die Ergänzung vernichtet 24 [H/N]

In der Hesse-Karte (x,y,z) des vorigen Berichts seien μ₃={1,w,w²}, w²+w+1=0. Die acht gewöhnlichen Basispunkte sind

\[
 B=\{(1:0:-u),(1:-u:0):u\in\mu_3\}\cup\{(0:1:-w),(0:1:-w^2)\}.
\]

Die vier Zweifachstellen der gleichrichtigen gewöhnlichen Paare sind D₀={(1:0:0)}∪{(u:1:1):u∈μ₃}. (D₀ ist hier eine Punktmenge, nicht der Operatordefekt.) In der Koordinate (X₀,X₁,X₂)=(y,x,y+z) gelten F₁=(3X₀²−3X₀X₂+X₂²,0), F₂=(−X₁²,X₀²−X₀X₂), ℓ₁=X₁,ℓ₂=X₂. Bei B haben die Ergänzungswerte g₁(P),g₂(P) für die beiden H′-Basisrichtungen daher folgende einfache Form:

| P | g₁ | g₂ |
|---|---|---|
| (1,0,−u) oder (1,−u,0) | u² | 0 |
| (0,1,−u), u=w,w² | 0 | u/(1−u) |

Bei r=2 muss (G4) für **beide** Basisrichtungen gelten, also

\[
 \operatorname{rk}[(P_i),g_1(P_i),g_2(P_i)]=3.                    \tag{A4}
\]

[N] `uniform_caps.py`: alle 30 Kappen, die 4×5-Matrix mit **3g_j** zur Ganzzahligkeit; Nenner 1−u hat Norm 3. Für genau 24 ist mindestens einer der 4×4-Minoren [P,3g_j] nichtnull mit Norm ausschließlich aus Primfaktor 3, für sechs sind beide null. Die geometrische Vollständigkeit ist körperuniform: Von allen 220 Dreierdeterminanten der zwölf Marker B∪D₀ sind 36 null, die 184 nichtnullen haben nur Normfaktoren 3 (139) oder Norm 1 (45). Alle Paare bleiben verschieden (ein Kreuzproduktkoeffizient mit Norm nur aus 3). Folglich keinerlei zusätzliche Kappen oder Markerinzidenzen in char ≠3, auch nicht im algebraischen Abschluss. Die sechs Überlebenden sind jeweils die Vereinigung zweier Paare aus den drei 
\((1:0:-u),(1:-u:0)\) und dem Paar auf x=0. Alle sechs treffen **jede** der acht echten Geraden. Die unabhängige direkte Rechnung `finite_caps.py` reproduziert 24/6 über F₄,F₇,F₁₃. Die bloße Quadrat-/κ-Bedingung würde 30 statt 6 durchlassen.

### 2.2 Gemeinsame Eckkoeffizienten schließen die sechs [H]

Da alle echten Geraden K treffen, sind ihre tatsächlichen Stellen inaktiv. Jede doppelte echte Stelle ist daher ebenfalls inaktiv; ihr reiner Differenzraum bleibt auf seiner Gerade. Nur tatsächliche reine Seiten können aktiv sein. Bezeichne M:Hesse-Koeffizientenraum F³→H′ durch die drei Spalten h(k),h(Tk),h(Nk) modulo h₀. Rang M=2. Für jede reine Seite E_i mit Normale n_i existiert eine feste lineare Abbildung J_i:Sym²(E_i)→H′, so dass außerhalb E_i an K-Punkten

\[
 \rho\operatorname{pr}_P(v)=P^2\otimes\frac{\lambda_P}{n_i(P)}J_i(v),\qquad v\in C^0_{E_i}.                 \tag{3}
\]

Hier und nachfolgend werden die P²-Faktoren in lokalen Koeffizienten abgekürzt. Für die tatsächliche aktive reine Stelle folgt (3) direkt aus (1),(2); J_i=s_i M nach invertierbarer Koordinatenabbildung des binären Quadratikraums. Rang 2. Für inaktive Seiten, auch doppelte echte, J_i=0. 

Wähle eine aktive Seite i; sie vermeidet K. Für j≠i betrachte die gemeinsame Ecke R_{ij}, also v_R in beiden Seitenräumen. Ist j inaktiv, wähle P∈K\E_j (existiert, da K spannt). (3) und die Inaktivität geben J_i(v_R)=0. Ist j aktiv, so liegen alle K-Punkte außerhalb beider Seiten, und

\[
 n_j(P)J_i(v_R)=n_i(P)J_j(v_R) \quad(P∈K).
\]

Wäre J_i(v_R)≠0, müssten die beiden Normalen auf K proportional sein, damit auf ganz A, unmöglich. Also auch hier J_i(v_R)=0. Die zwei Eckquadrate auf E_i sind unabhängig; damit hat J_i Kern von Dimension ≥2, widerspricht Rang 2. Somit keine aktive reine Seite. Alle Stellen inaktiv: die durchgehende Geradenlage fällt bereits durch Satz I. Dies schließt Rang 2 vollständig, nicht nur den Fall ohne doppelte echte Stellen.

## 3. Rang 1 — zwei allgemeine Hilfsmittel [H]

Sei nun R_H=F h_c. Die beiden nächsten Aussagen verwenden nur S_K, (1), T und den gemeinsamen H′-Defektkanal.

**Lemma FP (Fremdpfad).** Sei eine echte Gerade L mit h_i≠h_c projektiv keine Seite des reinen Dreiecks. Dann muss sie die drei Seiten in **drei verschiedenen Punkten**, keinen Ecken, treffen. An jedem dieser drei Punkte ist ein reiner H′-Beitrag in Richtung h_i nötig. Alle übrigen H′-Beiträge ihres Pfadraums verschwinden. Hier „rein“ nur in H′, nicht notwendig in H.

Herleitung: Quotientiere H′ nach h_c. Alle Nichtinzidenzbeiträge verschwinden nach (1). Nach T verschwinden auch alle Punkte außerhalb des Dreiecks (egal ob in K). Der Quotientenpfad füllt Sym²(L) (Dimension 3). Deshalb braucht er genau die drei Schnittpunkte mit dem Dreieck, in dessen Nicht-Ecken; deren drei Quadratvektoren liefern unabhängige Koordinaten c_j(v). Für einen Schnittpunkt Q∉K hat der lokale Block dim≤1 und sein H′-Beitrag lautet c_j(v) Q²⊗(h_i+a_j h_c), mit fester a_j. Sämtliche anderen h_c-Korrekturen liegen in S_K⊗Fh_c. Weil der Gesamtpfad Richtung h_i hat, folgt ∑_{Q∉K} a_j c_j(v) Q²∈S_K. Jede c_j ist unabhängig variierbar, und Q²∉S_K, also a_j=0. Nun sind nur noch die K-Korrekturen übrig; die vier K-Quadrate sind unabhängig, daher verschwinden sie je einzeln. Dies liefert die Aussage an K-Schnittpunkten und außerhalb aller drei Schnittpunkte. Für den Nachweis ist nicht nötig, dass die gesamte tatsächliche Pfadzerlegung nur diese drei Punkte hat (h₀-Anteile können weitere Punkte tragen).

**Lemma CP (Klassenpfad).** Sei L eine echte Gerade mit h_i=h_c, die K trifft und keine Dreiecksseite ist. Ihre H′-Beiträge sind auf L getragen (s=0) und lokal in Richtung h_c. Außerhalb des Dreiecks sind sie schon nach T in h_c; an den höchstens drei Dreiecksschnittpunkten müssen die Beiträge modulo h_c in Sym²(L) zu null summieren. Die bis zu drei Quadratvektoren sind unabhängig, auch wenn zwei Seiten denselben Schnittpunkt haben. Somit sind alle Beiträge rein. Der Pfad muss mindestens drei verschiedene Punkte von L in Dreieck∪K mit h_c-Beitrag benutzen. (Wenn L Dreiecksseite ist, gilt diese lokale Reinheit aus diesem Argument nicht.)

**Preisregeln.** [H] Jeder K-Block hat mindestens eine H′-Dimension (aus (2)); ein von zwei verschiedenen FP-Richtungen benutzter K-Punkt mindestens zwei. Außerhalb K und Nicht-Ecken dürfen zwei verschiedene benötigte Richtungen wegen d≤1 nicht teilen. Gleiche echte Richtungen treten paarweise auf, können je einmal an ihrem Zweifachpunkt sparen. FP-Linien benutzen keine Ecken. CP-Richtungen an einer Ecke zählen unabhängig von deren reiner Dimension. Die drei reinen Eckdimensionen aus §1.1 kommen jeweils hinzu.

## 4. Rang 1 außerhalb der vier Büschelrichtungen [H/N]

Dann sind alle acht Geraden FP-Geraden. Eine echte Linie kann nicht Dreiecksseite sein: sie hat drei Basispunkte, von denen mindestens einer nicht in K liegt (Viererbogen). An diesem Basispunkt treffen drei verschiedene FP-Linien. Ist dort genau eine koinzidente Seite, müssen die zwei anderen dort verschiedene H′-Richtungen tragen (FP), unmöglich an einem Nicht-K-Nicht-Eckpunkt; als Ecke würden sie FP schon einzeln verletzen. Bei zwei koinzidenten Seiten scheitert die dritte FP-Linie an der Ecke, bei drei wären die Dreiecksseiten konkurrent. Dies ist der ganze Koinzidenzausschluss.

Sei b die Anzahl K-Basispunkte auf dem Dreieck. Andere K-Punkte können auf keiner echten Gerade liegen: zwei verschiedene Kubikbüschelmitglieder schneiden sich nur an den neun Basispunkten, P* liegt nicht auf echten Geraden. Von 24 FP-Inzidenzen liegen 3b in K. Dort braucht man je zwei H′-Dimensionen, an den anderen 4−b K-Punkten jeweils mindestens eine, also 4+b. Außerhalb K höchstens vier Einsparungen (gleichrichtige Paare). Die Ecken liefern drei reine Dimensionen. Insgesamt

\[
 \dim V\ge (24-3b-4)+(4+b)+3=27-2b.                              \tag{4}
\]

Für b≤3 ist das ≥21; also b=4, Preis exakt 19. Sowohl alle vier K-Basispunkte als auch alle vier Paar-Zweifachstellen müssen auf dem Dreieck liegen, alle an Nicht-Ecken. Die einzige solche Preisgleichheit wird in §6 ausgeschlossen.

## 5. Rang 1 in einer Büschelrichtung [H]

Seien U,V die beiden gewöhnlichen Geraden der Klasse h_c, S ihre spezielle Gerade durch P*. Das Mitglied κ h_c ist ihr Produkt. K⊂U∪V∪S. S ist nicht U oder V und es ist eine Dreiecksfigur der drei Linien; U,V schneiden sich in einem Nichtbasispunkt, S enthält P* und zwei Hesse-Basispunkte, an denen jeweils drei der sechs Fremdgeraden hängen. Diese beiden Dreiergruppen sind disjunkt.

### 5.1 Neues Split-Lemma [H]

(G4) bedeutet, dass es eine lineare G gibt, mit Q_j=F_j h_c−ℓ_jG bei allen vier Punkten null. Hat U (oder V) zwei K-Punkte, so stimmt G auf U mit der eindeutigen linearen Ergänzung G_U überein (U ist gewöhnlich, ℓ₁,ℓ₂ haben dort keinen gemeinsamen Nullpunkt). Beide Q_j sind durch U teilbar. Die verbleibenden Linearformen haben mindestens zwei gemeinsame Nullpunkte außerhalb U (K ist Bogen); sie sind proportional (einschließlich der möglichen Nullform). Daher besitzen die Q_j einen zweiten gemeinsamen linearen Faktor R. Weil ℓ₂Q₁−ℓ₁Q₂=κ h_c, muss R eine der anderen beiden Geraden des betreffenden Kubikmitglieds sein. Der verbleibende dritte Faktor ist eine Linearkombination ℓ₁,ℓ₂, also geht er durch P*; das ist S, nicht V. Somit R=V und K besteht aus genau zwei Punkten auf U und zwei auf V; ihr Schnittpunkt gehört nicht zu K, denn sonst wären insgesamt höchstens drei verschiedene Punkte möglich. (K-Punkte auf S∩U bzw. S∩V werden hier zu den gewöhnlichen Geraden gezählt.)

Hat weder U noch V zwei K-Punkte, so zwingt der Viererbogen genau zwei Punkte auf S außerhalb U∪V und je einen auf U,V außerhalb S. Weder der Schnitt U∩V noch S∩U,S∩V kann dann zu K gehören. Dies ist die zweite Form. Es gibt keine dritte Form. Die Argumentation benötigt weder generische K-Punkte noch einen bestimmten Primkörper.

### 5.2 Zwei Punkte je gewöhnlicher Gerade [H]

Beide S-Basispunkte liegen nicht in K (sie gehören nicht zu U∪V). Durch jeden gehen drei Fremdgeraden mit h_i≠h_c. Das Dreier-Koinzidenzargument aus §4 an diesen beiden Punkten verbietet alle sechs Fremdgeraden als Dreiecksseiten. Auch U,V können keine Seite sein, weil jede drei Basispunkte hat und mindestens einer davon außerhalb K liegt; dort treffen die zwei nichtkoinzidenten Fremdgeraden (widersprüchliche FP-Richtungen oder Ecke). Also sind alle Pfade FP bzw. CP.

b sei die Zahl der K-Basispunkte auf dem Dreieck (maximal4). Jeder solche Punkt liegt auf U oder V, trägt zwei Fremdgeraden. Von 18 Fremd-Inzidenzen liegen 2b in K. Die übrigen brauchen ≥18−2b−3=15−2b H′-Dimensionen (drei mögliche Einsparungen durch die gleichrichtigen Fremdpaare). K braucht ≥4+b; U,V brauchen je mindestens einen weiteren Nicht-K-Punkt, weil je zwei K-Punkte auf ihnen liegen. Diese reinen h_c-Beiträge sind unabhängig von den Fremdbeiträgen; U,V können einmal am gemeinsamen Paarpunkt sparen, also mindestens eine zusätzliche Dimension. Hinzu drei reine Ecken. Damit

\[
 \dim V\ge (15-2b)+(4+b)+1+3=23-b.                              \tag{5}
\]

Für b≤3 ist das ≥20. Für b=4 und Gleichheit müssen alle drei Fremd-Paarpunkte **und** der gemeinsame Paarpunkt U∩V benutzt werden; alle K-Punkte liegen auf dem Dreieck. Dann gelten wieder die Bedingungen von §6. Insbesondere hat nun auch jede CP-Gerade drei verschiedene Dreiecksschnittpunkte (alle ihr zulässigen K-Punkte liegen auf dem Dreieck), so dass kein Paarpunkt oder K-Basispunkt Ecke sein kann. 

### 5.3 Zwei Punkte auf S, je einer auf U,V; keine Koinzidenz [H]

b_C bzw. b_S seien die Zahlen der K-Basispunkte auf dem Dreieck, die auf U/V bzw. S liegen. Beide ≤2. Jede solche Stelle auf U/V trägt zwei Fremdgeraden, auf S drei. K-Basisstellen auf dem Dreieck brauchen also zwei H′-Dimensionen. U,V brauchen je mindestens zwei Nicht-K-Punkte; zusammen mindestens drei zusätzliche h_c-Dimensionen (höchstens eine Einsparung am Paarpunkt). Mit den Preisregeln folgt

\[
 \dim V\ge (15-2b_C-3b_S)+(4+b_C+b_S)+3+3=25-b_C-2b_S.          \tag{6}
\]

Nur b_C=b_S=2 erlaubt dim19; dann wieder alle vier K-Basispunkte und alle vier Paarpunkte auf dem Dreieck, ohne Ecken (wie in §5.2). §6.

### 5.4 Die Koinzidenzen im zweiten Split [H]

Die Fremdgeraden gruppieren sich an den zwei S-Basispunkten. An einem S-Basispunkt außerhalb K kann keine Fremdgerade Dreiecksseite sein (Dreierargument §4). An einem in K kann höchstens **eine** sein: sonst trifft die dritte nichtkoinzidente Fremdgerade eine Ecke, oder alle drei Seiten wären konkurrent. Folglich höchstens zwei Fremd-Koinzidenzen, je eine pro S-Basispunkt in K. Wenn keine vorkommt, können auch U und V nicht koinzident sein (drei Basispunkte, mindestens zwei davon nicht in K; je zwei nichtkoinzidente Fremdgeraden). Wenn eine Fremdgerade E koinzidiert, kann weder U noch V koinzidieren: E trifft jede davon an einem Basispunkt, an dem die andere Fremdgerade dann gezwungen wäre, eine Dreiecksecke zu treffen; alle drei wären sonst konkurrent. Daher bleiben U,V CP-Geraden in allen Fällen.

**Zusatzpreis einer koinzidenten Fremdgerade E.** Weil E K trifft, sind alle tatsächlichen Ω-Stellen auf E inaktiv. Der tatsächliche echte Pfad C_E und der (aus Satz T vorhandene) reine Pfad C⁰_E sind auf E getragen. Sie spannen 6 Dimensionen, da ihre H′-Projektionen Dimension 3 bzw.0 haben. An jedem der drei Basispunkte von E, an dem eine andere nichtkoinzidente Fremdgerade hängt, liefert FP eine von h_E verschiedene lokale Richtung. Modulo dem 6D-Grundraum sind solche Richtungen unabhängig, solange die zugehörigen verschiedenen Quadrate auf E unabhängig sind: projiziere H′ nach h_E, dann bleiben die Punktquadrate. Bis zu drei also unabhängig. Dies zählt volle Blockdimensionen, verlangt keine lokale Reinheit des koinzidenten E-Pfads.

#### Genau eine koinzidente Fremdgerade E

An allen drei Basispunkten von E hängen andere nichtkoinzidente Fremdgeraden, deshalb d(E):=∑_{P∈E}d_P≥9. Die fünf übrigen Fremdgeraden treffen die beiden anderen Dreiecksseiten in 10 Nicht-Ecken-Inzidenzen außerhalb E. Hier höchstens zwei gleichrichtige Paarersparnisse. Setze k_out=|K\E|, b_C,b_S die auf diesen beiden Seiten außerhalb E liegenden K-Basispunkte auf U/V bzw. S. Es gilt b_C+b_S≤k_out, b_S≤1. Der Außenteil hat mindestens 10−2b_C−3b_S−2 Fremd-Dimensionen außerhalb K, mindestens k_out+b_C+b_S auf K, und eine reine Ecke außerhalb E. U und V benötigen **je zwei Nicht-K-Punkte außerhalb E**: ihre Schnitte mit E sind Basispunkte, an denen die nichtkoinzidente andere Fremdgerade eine reine andere Richtung erzwingt. Ist der Schnitt in K, ist er ohnehin kein Nicht-K-Punkt; sonst blockiert FP den h_c-Beitrag (kein Eckpunkt möglich). U,V können einmal teilen, also ≥3 weitere Dimensionen außerhalb E. Insgesamt

\[
 \dim V\ge 9+(8-2b_C-3b_S)+(k_{out}+b_C+b_S)+1+3
           =21+k_{out}-b_C-2b_S\ge20.                         \tag{7}
\]

#### Genau zwei koinzidente Fremdgeraden E,F, gleiche Richtung

Sie schneiden sich im Zweifachpunkt außerhalb K: ein Nichtbasispunkt ihres Büschelmitglieds, nicht auf dem Mitglied U∪V∪S. Der lokale Block dort hat d≤2, da κ(P)≠0 (H′-Rang≤1 plus h₀, G eindeutig). Jede der beiden hat drei Basispunkte mit nichtkoinzidenten anderen Fremdgeraden; daher d(E),d(F)≥9. Vereinigt mindestens16 Dimensionen. Die vier übrigen Fremdgeraden benötigen je einen Schnittpunkt mit der dritten Dreiecksseite außerhalb E∪F; höchstens zwei gleichrichtige Paare sparen. K außerhalb E∪F hat keinen S-Punkt mehr (beide S-K-Punkte sind die beiden speziellen Basispunkte). Für k_out=|K\(E∪F)| und b≤k_out auf der dritten Seite gelegene K-Basispunkte bekommt man mindestens (4−2b−2)+(k_out+b)≥2 H′-Dimensionen. Wieder sind für U,V alle off-K Schnittpunkte mit E,F durch andere FP-Richtungen blockiert, also je zwei Nicht-K-Punkte außerhalb E∪F, mindestens drei zusätzliche. Insgesamt ≥16+2+3=21.

#### Genau zwei koinzidente Fremdgeraden E,F, verschiedene Richtungen

Ihr Schnitt R liegt auf U oder V (ihre S-Basispunkte sind verschieden). Die beiden 6D-Grundräume auf E,F haben einen eindimensionalen Schnitt: bei einem gemeinsamen Element liegt der H×Quadratikteil auf der Quadratlinie R² und in beiden H′-Richtungen, also H′=0; der reine Schnitt ist R²⊗h₀. Der G-Kanal ist in diesen Pfadräumen durch die H-Koordinaten bestimmt (reine Teile haben G=0), so kein weiterer Schnitt. Somit mindestens11 gemeinsame Grunddimensionen. Jede Seite hat zwei weitere Basispunkte (ihren S-Punkt und ihren Schnitt mit der anderen gewöhnlichen Gerade), an denen ein nichtkoinzidenter Fremdpfad eine andere Richtung stützt. Die vier dadurch gelieferten Zusatzdimensionen sind unabhängig modulo dem 11D-Raum: bei einer hypothetischen Relation modulo beiden Grundräumen zerfällt der H′-Tensor in Teile aus Sym²(E),Sym²(F); deren Schnitt ist R². Projiziere auf H′/h_E auf der E-Seite. Die Quadrate der zwei verschiedenen Zusatzpunkte und R sind unabhängig, also beide Koeffizienten null. Auf F ebenso. Damit d(E∪F)≥15, nicht die schwächere getrennte 8+8−3=13-Schätzung.

Außerhalb E∪F brauchen die vier nichtkoinzidenten Fremdgeraden je ihren Schnitt mit der dritten Seite, höchstens ein gleichrichtiger Paarpunkt spart (E,F aus verschiedenen Klassen). Mit k_out und b wie zuvor mindestens (4−2b−1)+(k_out+b)≥3 H′-Dimensionen. Angenommen R auf U: U kann höchstens einen Nicht-K-Punkt bei R benutzen, braucht mindestens einen weiteren außerhalb E∪F. Auf V sind beide Schnitte mit E,F durch FP blockiert, sofern Nicht-K; benötigt zwei Nicht-K-Punkte außerhalb E∪F. U,V sparen höchstens einen, also mindestens zwei zusätzliche. Insgesamt ≥15+3+2=20.

Damit sind alle Koinzidenzlagen ausgeschlossen. Die Rechnung benutzt ausschließlich die spezielle Zweipunkt-K-Struktur des zweiten Splits und die 6D-Zusatzräume; die problematische lokale Reinheit koinzidenter Fremdpfade wird nicht angenommen.

## 6. Die einzige Preisgleichheit: der Ergänzungspol [H/N]

In §§4,5.2,5.3 ohne Koinzidenz kann Gleichheit 19 nur eintreten, wenn K vier Basispunkte umfasst, alle auf dem Dreieck, und alle vier Paar-Zweifachstellen ebenfalls auf ihm liegen. Keiner dieser acht Marker darf Ecke sein; keine Dreiecksseite ist eine echte Gerade. 

[N/H] Derselbe 12-Marker-Test wie §2.1 liefert das gesamte Deckungsproblem ohne Enumerieren von Körperpunkten: Unter den Nicht-Echt-Geraden durch ≥2 Marker gibt es genau acht mit (ein Basis-, ein Paarpunkt), vier mit (zwei Basis-, kein Paarpunkt), eine mit (kein Basis-, alle vier Paarpunkte). Die vier Zweipunktbasismengen sind die speziellen Geraden durch P*, inklusive der speziellen Geraden x=0. Jede weitere Gerade enthält höchstens einen Marker. Drei paarweise auf den Markern disjunkte solche Mengen, die vier K-Basis- und vier Paarpunkte decken, gibt es genau sechsmal; jede besteht aus der Paarpunktgerade y=z und zwei verschiedenen Spezialgeraden des Kubikbüschels. Achtung: y=z und die beiden Spezialgeraden sind in char2 konkurrent bei P*, deshalb fällt char2 bereits geometrisch. In allen anderen char≠3 bleibt die nachfolgende Argumentation. Jede der sechs Kappen trifft alle acht echten Geraden. `uniform_caps.py` enthält die vollständige kleine kombinatorische Rechnung über Z[w], keine Schranke an der Körpergröße, und gibt die sechs expliziten Masken aus.

[H] Sei E eine der zwei speziellen Seiten, h_a die H′-Richtung ihrer beiden gewöhnlichen Partnerlinien. E enthält genau zwei K-Basispunkte, die sechs gewöhnliche Geraden (drei je Punkt) dieser anderen Klassen treffen. Die beiden gewöhnlichen Linien der Klasse h_a treffen E in je einem weiteren Nicht-K-Punkt; diese sind verschieden (ihr Paarpunkt liegt nicht auf E), keine Ecke. Damit besitzt E genau vier Nicht-Eckstellen, die in der Preisrechnung positive H′-Dimension tragen. An den beiden Nicht-K-Stellen ist die H′-Linie genau h_a; an den zwei K-Stellen Rang2. Durch die Gleichheit dim V=19 gibt es **keinen weiteren Block** (alle 19 Dimensionen sind auf die gezählten H′-Blöcke und die drei reinen Ecken aufgeteilt). An den zwei Ecken von E sind die H′-Teile null, die ganzen Blöcke exakt die reinen Eckevektoren aus §1.1.

Der reine 3D-Pfad C⁰_E ist auf E getragen, da E K trifft und jede tatsächliche auf E liegende Stelle inaktiv ist. Wäre bei einem seiner Vektoren jeder H′-Anteil null, dann wären alle Nicht-Eckbeiträge null (dort ist H′ injektiv auf den jeweiligen Block, aus Preisgleichheit). Nur die beiden Ecklinien wären verfügbar. Um Dimension 3 zu tragen, muss also mindestens ein Vektor auf den vier Nicht-Eckpunkten einen nichtverschwindenden H′-Anteil haben. Deren Quadratvektoren auf E besitzen genau eine Relation, alle vier Koeffizienten ungleich null. Weil der gesamte Vektor H′=0 ist, haben die vier lokalen Beiträge notwendig diese Relation λ_j mal einer festen Richtung h′; an den beiden Nicht-K-Punkten ist h′=h_a bis auf Skalar, also überall dieselbe h_a-Richtung.

**Lemma EP (Polpreis).** Vier verschiedene Punkte auf einer speziellen Geraden E, alle ≠P*, können die beiden gemischten Gleichungen F,ℓ mit gemeinsamem nichtreinem h′=h_a erfüllen, aber ihre einzige **Quadratrelation lässt sich nicht auf G** fortsetzen. Wähle auf E lineare Koordinaten (s,t) mit P*=(0:1), alle vier Punkte als (1:t_j). E ist speziell, also ℓ₁,ℓ₂ auf E proportional zu s. Mindestens eine ℓ_i ist c s mit c≠0 und F_i(P*)h_a≠0: die beiden F_i(P*) haben Rang2 auf H′, und aus κ h_a|_E=0 folgt, dass der F_i mit identisch verschwindendem ℓ_i auf E identisch null wäre. Dementsprechend ist der Ergänzungswert x_j=F_i(1,t_j)h_a/c eine quadratische Funktion von t_j mit nichtnulligem quadratischem Koeffizienten A. Die Quadratrelation lautet ∑λ_j t_j^e=0 für e=0,1,2. Daher

\[
 \sum_j\lambda_j t_j x_j=A\sum_j\lambda_j t_j^3\ne0
\]

aus der 4×4-Vandermonde-Matrix der vier verschiedenen t_j. Aber für einen reinen Vektor müsste der gesamte G-Teil ∑ λ_j (1,t_j) x_j ebenfalls null sein. Die Ecken tragen G=0; h₀ trägt G=0 überall. Widerspruch. Das Argument ist homogen: wenn ein K- oder Y-Punkt zunächst anders normiert ist, werden seine beiden H-Faktoren und der eine G-Faktor entsprechend skaliert; der Ausdruck P² h und P x bleibt unverändert. Damit kann die vierte Gleichung nicht aus der ersten drei entfernt werden. EP liefert genau den zusätzlichen Preis, der in der H′-Rangbilanz 19 noch fehlte.

[N] `finite_caps.py` führt EP über F₄, F₇, F₁₃ für **alle** vier Nicht-P*-Punkte auf der repräsentativen Spezialgeraden x=0 durch: 1,35,715 Vierer, in jedem Fall Rang 3 der Quadrate und Rang 4 nach Hinzunehmen der G-Koordinaten. Das ist zugleich eine Gegenprobe zur vermeintlichen Fortsetzung bei Weglassen von G. `split_test.py` entscheidet unabhängig die nötigen geometrischen Markierungen im zweiten Split für F₇, alle 60 G-zulässigen Kappen dieser Klasse und alle Dreiecke mit den FP-Schnittbedingungen. Nach Konflikt-/Kapazitätstest 1323 0-Koinzidenz- und 360 1-Koinzidenz-Markierungen (U/V-Auswahl mitgezählt); Preisminima 19,22. Die drei 19er Gleichheiten sind genau der EP-Typ. Zwei Koinzidenzen überleben schon die gewöhnliche Kapazität nicht; `split_two.py` prüft dafür gezielt alle Drittseiten in F₁₃ an den 660 G-zulässigen Kappen, 8325 Lagen fallen an dieser Kapazität. Die allgemeinen Schranken (7) und die zwei folgenden Fälle hängen nicht von diesen kleinen Feldrechnungen ab. Es handelt sich nicht um vollständige Y- oder Brent-Realisierungssuchen.

**Satz V4 folgt.** [H] r=0: Satz I; r=2: §2; r=1: §§3–6. Sämtliche vierpunktigen **Bögen** als Defektträger entfallen, ohne Einschränkung an Charakteristik, außer dem in BHE bereits ausgeschlossenen char3-Zweig und der genannten konditionalen char2-Übertragung.

## 7. Satz EK — gemeinsamer Koeffizientenkern für beliebig großen Träger [H/N]

Die Viererbogen-Relation (2) gilt für größere K nicht mehr. Die geometrische Eckgleichung kann man aber **ohne** diese Relation auswerten. Im Folgenden K beliebig, und **alle echten Geraden treffen K oder sind aus anderem Grund inaktiv** (es genügt die Inaktivität aller echten tatsächlichen Stellen). Dann sind auch ihre etwaigen reinen Differenzräume inaktiv. Eine aktive Seite des reinen Trägerdreiecks ist also eine tatsächliche reine Ω-Stelle. Für P∈K setze

\[
 M_P:F^3\longrightarrow H',\quad (u,v,w)\longmapsto
 u h'_P(k)+v h'_P(Tk)+w h'_P(Nk).
\]

Die Koeffizienten beziehen sich auf die einheitlich normalisierte Karte von (1). Ist P ein lokaler Rang-zwei-Punkt, ist ker M_P eine projektive Punktlinie (Dimension 1). Eine aktive Seite vermeidet K. Ist Seitenraum i aktiv, so hat seine Ecke R_{ij} mit Seite j in der tatsächlichen Pfadbasis einen Koeffizientenvektor c_{ij} auf der **gleichen** Veronese-Konik \(\mathscr C=\{(s^2:st:t^2)\}\subset PG(2,F)\): der reine Ecktensor ist der Quadrattensor eines Punktes der Seite. Das Paar c_{ij},c_{ik} für verschiedene Ecken sind verschiedene projektive Punkte. Allfällige Vorzeichen sind bereits in der Pfadbasis z,l,n der Formel (1) enthalten. Die Skalare s_i≠0 absorbieren wir in c_{ij} (für die Projektivkonik unschädlich). Aus der Gleichheit der Blockprojektion des Eckvektors ergibt sich für P außerhalb beider Seiten

\[
 M_P\big(n_j(P)c_{ij}-n_i(P)c_{ji}\big)=0,                       \tag{EK}
\]

wobei c_{ji}=0 gesetzt wird, wenn j inaktiv ist. Diese Formulierung ist der gemeinsame Fehlerkoeffiziententest (kein separater Rangtest für jede einzelne Gerade). Man beachte: Anders als §2.2 darf M_P hier für jedes P verschieden sein.

### 7.1 Eine oder zwei aktive reine Seiten [H]

Bei genau einer aktiven Seite i und P außerhalb der beiden inaktiven Seiten j,k zwingt (EK) sowohl c_{ij} als auch c_{ik} in ker M_P. Sie sind unabhängig; damit kein Rang-zwei-Punkt. Alle Rang-zwei-Punkte liegen also auf der Vereinigung der zwei inaktiven Seiten.

Bei genau zwei aktiven Seiten i,j, k inaktiv, gilt außerhalb k: die Kernlinie muss gleichzeitig c_{ik} und c_{jk} enthalten. Sind diese projektiv verschieden, gibt es dort keine Rang-zwei-Punkte. Sind sie gleich, ist die Kernlinie dieser Konikpunkt. Die beiden Vektoren c_{ij},c_{ji} der aktiven gemeinsamen Ecke sind von jenem Punkt verschieden (verschiedene Ecke auf jeder Seite). Sind die beiden projektiv verschieden voneinander, liegt die nichttriviale Linearkombination mit beiden Skalaren n_i(P),n_j(P)≠0 **nicht** auf der Konik (eine Sekante besitzt höchstens zwei Konikpunkte). Sie kann also nicht in der Kernlinie liegen. Sind sie projektiv gleich, ist ihre Richtung immer noch nicht die Kernlinie, also muss die Differenz in (EK) null sein. Das ist eine feste lineare Verhältnisgleichung n_i(P)=a n_j(P) mit a≠0. Alle Rang-zwei-Punkte liegen auf der inaktiven Seite k oder dieser einen Geraden. Wenn die Richtungen nicht passen, bleibt nur k. Die Richtung der zweiten Geraden entsteht aus den wirklichen Eckkoeffizienten, nicht aus angenommener Dichte.

### 7.2 Drei aktive reine Seiten [H]

Jetzt liegt K vollständig außerhalb des Dreiecks. Setze x=n₁(P), y=n₂(P), z=n₃(P), alle ≠0; das sind projektive Koordinaten, da die Seitennormalen unabhängig sind. (EK) verlangt, dass die drei Differenzen

\[
 y c_{12}-x c_{21},\quad z c_{13}-x c_{31},\quad z c_{23}-y c_{32}            \tag{8}
\]

Rang höchstens eins haben (jede gehört zur selben 1D-Kernlinie eines Rang-zwei-Punkts). Die sechs c liegen auf der nichtentarteten Konik, an jedem Knoten sind die zwei verschieden. Wir zählen über dem algebraischen Abschluss, daher gilt die Schranke auch für den Ausgangskörper. Eine Kante heißt gleich, wenn ihre zwei c projektiv gleich sind, sonst verschieden. Für eine verschiedene Kante ist die Differenz nichtnull und liegt **außerhalb** der Konik; aus dem zugehörigen Sekantenpunkt lässt sich das Verhältnis der beiden Koordinaten eindeutig bestimmen. Für eine gleiche Kante ist die Differenz entweder null (feste lineare Verhältnisgleichung) oder jener Konikpunkt.

- Keine verschiedene Kante: die drei gleichen Konikpunkte sind paarweise verschieden (an jedem Knoten zwei verschiedene Ecken). Mindestens zwei der drei Differenzen müssen null sein, also höchstens drei Projektivpunkte (jede Wahl zweier Verhältnisgleichungen bestimmt einen Punkt im Koordinatentorus).
- Eine verschiedene Kante: die beiden gleichen müssen null sein, da die Kernlinie außerhalb der Konik liegt. Höchstens ein Punkt.
- Zwei verschiedene Kanten: die dritte muss null sein. Haben die beiden Sekanten verschiedene Linien, so ist der Kernpunkt als Schnitt bestimmt und die zwei Verhältnisse ergeben höchstens einen Punkt. Sind die Sekanten gleich, müssen ihre Endpunkte auf der Konik die gleichen zwei sein. Am gemeinsamen Knoten sind sie entgegengesetzt. Nach Umbenennung der Knoten seien es Kanten 12,13 und gleiche Kante 23. Letztere setzt z=b y. Proportionalität der anderen Differenzen in der gemeinsamen Sekantenbasis ergibt yz=a x² mit a≠0: die Koeffizientenpaare sind proportional zu (y,−x) bzw. (−x,z) mit festen Nichtnullskalaren. Also höchstens zwei Punkte (in char2 höchstens einer).
- Drei verschiedene Kanten: sind wenigstens zwei Sekanten verschieden, ist der gemeinsame Kernpunkt fest und die Verhältnisse der zwei Kanten bestimmen höchstens einen Punkt. Sind alle drei Sekanten gleich, gibt es nur zwei Konikendpunkte und jede Seite verwendet beide. Da jede Kante verschieden ist, bilden die Zuordnungen einen orientierten Dreizyklus; nach Richtungswahl setzen sich die Koeffizientenverhältnisse aus x/y,y/z,z/x (je mit festem Nichtnullfaktor) zusammen. Bei Proportionalität aller drei ist ihr gemeinsames Verhältnis t mit t³=a, a≠0, also höchstens drei Punkte. (Vertauschen der beiden Konikendpunkte invertiert t, ändert die Schranke nicht.)

Damit **höchstens drei lokale H′-Rang-zwei-Punkte bei drei aktiven reinen Seiten**. Die Nichtentartetheit der Konik ist wesentlich; nur „zwei Ecken je Seite unabhängig“ wäre zu schwach. 

[N] `corners.py`: 2500 exakt ausgewertete unabhängige Eckpaare pro F₄,F₇,F₁₃ mit festen Seeds und nichtnulligen Skalaren. Die Maxima in allen drei Feldern sind 3; ein konkretes zyklisches Extremalbeispiel verwendet nur die zwei Konikpunkte (1,0,0),(0,0,1), alle Skalare1, und hat drei Lösungen. Gegenprobe: sechs Nichtkonikvektoren in F₇ (je zwei am Knoten unabhängig), in der Ausgabe angegeben, liefern fünf Rang-eins-Lagen für (8). Eine naive Verallgemeinerung des Ecklemmas auf beliebige Koeffizienten ist also widerlegt.

### 7.3 Anwendung auf den Hesse-Rest ohne Vorgabe |K| [H]

Rang-zwei-Punkte liegen stets unter den acht gewöhnlichen Hesse-Basispunkten, denn h′_P ist außerhalb der Basis durch die nichtnullige κ(P)-Zeile auf eine Dimension eingeschränkt, bei P* sogar null. Haben mindestens sieben dieser acht Punkte lokalen H′-Rang 2, trifft K jede echte Gerade (je drei Basispunkte). Diese sind also inaktiv. Sind alle drei reinen Seiten inaktiv, greift der alte Satz I. Sonst greift §7.1/2: höchstens zwei Geraden als Rang-zwei-Träger, oder höchstens drei Punkte insgesamt. Auf jeder Geraden liegen höchstens drei der acht Basispunkte. Unmöglich sieben. Tatsächlich genügt im Fall sechs: K trifft ebenfalls jede echte Gerade; bei sechs Rang-zwei-Punkten müssen beide Geraden der Zweigeradenreduktion je drei Basispunkte tragen und diese sechs disjunkt sein, also handelt es sich um zwei echte Geraden **derselben** Büschelklasse (verschiedene Klassen schneiden sich an einem Basispunkt). Bei nur einer aktiven reinen Seite sind diese beiden Geraden die zwei inaktiven Dreiecksseiten; bei zwei aktiven ist es die inaktive Seite und die Verhältnisgerade aus §7.1. Diese Restlage ist nicht ausgeschlossen. Für fünf Rang-zwei-Punkte unter der separaten Inaktivitätsannahme ist mindestens eine der beiden Geraden echt. 

Diese Schranke ist unabhängig von |K| und den freien Ω-Rahmen. Sie nutzt den gemeinsamen Veronese-Koeffizientenraum statt einer Vollauflistung beliebiger Punktblöcke. Der Schritt lässt sich auf andere Profile übertragen, **wenn** eine reine Dreiecksarchitektur und ein eindimensionaler Operatordefekt nachgewiesen sind. Das wird für A11/A12 nicht als bereits verfügbar vorausgesetzt.

## 8. Was für größere und nichtbogige Träger bleibt [H/V]

[H] Vierpunktig mit Dreierkollinearität: Liegen P₁,P₂,P₃ auf C und Q außerhalb C, so liefert ∑ P⊗h_P(k′)=0 für jedes k′∈{k,Tk,Nk} zwingend h_Q(k′)=0. Falls Q≠P*, würde x_Q(k)=0 aus ℓ₁(Q),ℓ₂(Q) nicht beide null folgen, im Widerspruch k_Q≠0. Folglich Q=P*. Auf der Dreiergeraden muss zwar h_{P_i}(k′)=λ_i h(k′) gelten, aber \(\sum_{i=1}^3 x_{P_i}(k')=-x_{P_*}(k')\) darf nichtnull sein. Der in §1 tragende gemeinsame lineare G-Eingang geht verloren. Insbesondere wäre es falsch, einfach den alten 3-Punkt-Satz D3 zu verwenden. Ist der gemeinsame nichtreine h′-Rang 2, sind die drei kollinearen Punkte gewöhnliche Basispunkte; C ist dann eine echte Gerade. Ist er 1 und fällt seine Richtung mit der Klasse einer echten C zusammen, wäre G auf C linear und x_{P_*}(k)=0, also fällt zumindest diese Unterlage. Für h′-Rang 1 auf anderer Richtung oder h′-Rang 2 bleibt die Sonderlage offen. Vierpunktig vollständig kollinear bleibt ebenfalls im größeren kollinearen Rest des vorigen Berichts.

[H] Beliebiges K: Die Gleichungen ∑P⊗h_P(k′)=0, ∑x_P(k′)=0 bleiben gekoppelt (nicht nur örtliche Nullstellen). Ihre Relationsmatrix hat im spannenden Fall |K|−3 Nullrichtungen statt einer; die beiden Bestandteile h(k′),G_{k′} aus (2),(G4) sind daher nicht mehr konstant. Außerdem kann der Quadratspann S_K bei ≥6 geeigneten Punkten bereits ganz Sym²(A) füllen, so dass der Aussonderungsschritt FP bei Nicht-K-Punkten nicht mehr automatisch gilt. Das erklärt den genauen Bruch der Viererbogen-Argumentation, und weshalb das separate Lemma EK nötig ist. 

[V] Nächster Hebel: die gemeinsame Relation nicht nur im H′-Quadratikraum, sondern im **vollständigen** H′+G-Punktspan verfolgen. EP zeigt an einer konkreten Preisgleichheit, dass der scheinbar verlorene Quotientenrang im rationalen G-Kanal wieder auftaucht. Für größere nichtreine K könnte ein uniformer Schrankenpreis aus der Nullstellenzahl der zwei gemischten Formen gegen gemeinsame lineare Fortsetzungen entstehen. Einen solchen Satz für beliebige Defektstütze gibt dieser Bericht noch nicht. Die kleinsten verbleibenden Träger sind vier kollineare bzw. C-Dreier plus P*, danach fünf und mehr Punkte; die reine Dreiecksarchitektur und die Schranke von sechs lokalen Rang-zwei-Punkten begrenzen diese Suche.

## 9. Prüfumfang und Reproduzierbarkeit

Selbst hergeleitet: G4, lokalisierte reine Ecke, gemeinsamer Eckkoeffizienten-Ausschluss, FP/CP-Preis mit erweiterten Koinzidenzlagen, Split, EP und EK. Selbst gerechnet: alle 30 Hesse-Kappen mit Ganzzahlminoren/Marker-Determinanten über Z[w], vollständige kleine Marker-Deckungen, direkte Feldgegenproben, gezielte Kapazitätskontrollen F₇/F₁₃ und Eckkonik-Tests. Die unabhängigen Feldprüfer benutzen eigenes Gauß-Verfahren und tatsächliche Punktkoordinaten, nicht die Z[w]-Minoren als Testdaten. Die vollständige Profil- und frühere Hesse-Reduktion wurde nur gelesen/übernommen, nicht neu unabhängig gegengelesen. Keine tatsächliche Y-Rekonstruktion, keine vollständigen Brent-Gleichungen für verbleibende Träger, keine Berechnung eines neuen Tensor-Ranges, **kein Lean ausgeführt**. Repository ausschließlich lesend.

Prüfer: POSIX `sh run.sh` auch mit `PYTHONSAFEPATH=1`, Referenzausgaben ohne Zeiten, SHA256SUMS. Gegenproben unter anderem: Weglassen des G-Kanals (30 statt6 mögliche Kappen; Spezialgeraden-Rang 3 statt4), Weglassen zweier vorgeschriebener Paarpunkte verändert die Deckungstafel (10 statt6 Kappen), beliebige statt Konik-Eckvektoren lassen fünf statt höchstens drei gemeinsame Lagen zu. Die Rechnungen sind Kontrollen geschlossener Herleitungen, keine Extrapolation von ausgewählten Primkörpern. Eigenständige Gegenlese, insbesondere der Preisgleichheit §6 und der Doppel-Koinzidenz in §5.4, empfohlen.
