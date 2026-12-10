Außerhalb der Stufen, ungeprüft, kein Status.

# Prompt für Gemini Deep Research: verwandte Probleme in anderen Feldern

Justus kopiert alles unterhalb der Linie unverändert in Gemini Deep Research. Teil „Das Problem“ ist Teil 1 aus `chatgpt-a9-kerndossier.md`, ohne Marken.

---

Ich suche in der mathematischen Literatur nach Problemen, die strukturell dem unten beschriebenen ähneln, und nach den Strategien, mit denen sie gelöst wurden. Das Problem stammt aus einem Beweis einer unteren Schranke für den Rang eines Tensors (Matrixmultiplikation kleiner Formate über Körpern der Charakteristik 2); diesen Hintergrund brauchst du nicht. Es geht um das reine Interpolations- und Verträglichkeitsproblem.

## Das Problem

Sei F ein beliebiger Körper der Charakteristik 2. In der projektiven Ebene über F seien zehn verschiedene Geraden durch ihre Normalen n_L ∈ (F³)* gegeben. Die Normalen sind *kubisch unisolvent*: Die Auswertung homogener ternärer Kubiken an ihnen hat Rang zehn (keine von null verschiedene Kubik verschwindet an allen zehn). Schreibe n^[2] für das koordinatenweise Frobeniusquadrat und P²=P⊗P. Im 18-dimensionalen Tensorraum Γ²(F³)⊗(F³)* (Γ² bezeichnet symmetrische Tensoren, nicht den symmetrischen Quotienten) sei V der 17-dimensionale Kern der Spurfunktion, die auf P²⊗g den Wert g(P^[2]) hat. Gegeben sei eine direkte Zerlegung

\[
 V=\bigoplus_P X_P,\qquad X_P=P^2\otimes G_P,\quad
 P_0=1,\quad 0<\dim G_P\le2,\quad G_P\subseteq(P^{[2]})^\perp.
\]

Die P sind verschiedene affine Blockpunkte. Für jede Linearform n multipliziert A_n auf X_P mit n(P). Die Kontraktion π₀ im ersten Tensorfaktor mit der nullten Koordinate hat Rang neun; V∞=ker π₀ hat Dimension acht. Ein Punkt P ist auf L tatsächlich markiert, wenn n_L(P)=0 und n_L^[2]∈G_P.

Konkretes Testproblem: Sechs Geraden L haben je drei verschiedene tatsächliche Markierungen P_{Li}; vier weitere Geraden H meiden sämtliche Blockpunkte und schneiden die sechs L in je sechs verschiedenen projektiven Punkten (Fernschnitte erlaubt). Setze δ_L=(0,n_{L,2},n_{L,1}), w_L=δ_L²⊗n_L^[2], W=span(w_L), dim W=6. Für n=n_H definiere

\[
 G_L(n)=\prod_{i=1}^{3}n(P_{Li}),\quad Q_L(n)=n\times n_L,\quad
 D_L(n)=\prod_{M\ne L}\det(n,n_L,n_M).
\]

Alle Nenner sind ungleich null. Quadrikinterpolation liefert den exakten Transfer A_n⁻¹w_L=Q_L(n)²⊗n_L^[2]/G_L(n). Die gemeinsame Quartik-Kernbedingung lautet

\[
 c_L D_L(n_H)=t_H G_L(n_H)\quad\text{für alle }L,H,
 \qquad c_L,t_H\ne0,\quad c_1=1.
\]

Hier sind die c_L für alle vier H fest; t_H ist je H ein Skalar. Die G_L sind binäre Kubiken auf dem Normalenraum modulo Fn_L; vier verschiedene Projektionsbilder der H bestimmen ihre Interpolation bis auf Normierung. Bei wiederholten Bildern sind Verträglichkeit und freie Koeffizienten zu berücksichtigen. Die Kubiken müssen in drei verschiedene affine Markierungsfaktoren zerfallen. Mindestens ein Punkt trägt drei oder mehr Markierungen (18 Inzidenzen bei 17 Blockdimensionen).

Setze U_n=Γ²(ker n)⊗Fn^[2], E_n=A_nU_n und J=FΣ_L c_Lw_L. Dann ist E_n ein Dreierraum in V∞, E_n∩W=J, E_n+W=V∞. Wähle ein festes Komplement Z von W in V∞. In V∞/J=(W/J)⊕Z ist E_n/J der Graph einer eindeutig bestimmten linearen Abbildung F_n: Z→W/J (Matrixgröße 5×2). Sie wird durch die vorgegebenen Blockmultiplikatoren und die Quadrikbasis von ker n bestimmt.

Zu zeigen ist, dass unter diesen Hypothesen die vier Werte F_{n_H} nicht alle gleich sein können (oder eine präzise geometrische Ausnahmefamilie sämtliche Gleichheitsfälle enthält). Gemeinsames J allein genügt nicht. Auf einer Karte, auf der die markierten Tensoren V erzeugen, bestimmen die Markierungen die gesamte Blockmultiplikation; sonst gehören zusätzliche Blockrichtungen zu den Daten.

Dieser Vier-Graphen-Test ist ein spezielles Beispiel. Der breitere gemeinsame Rahmen hat zehn Geraden mit unabhängigen Rahmenvektoren a_L,b_L∈ker n_L, a_{L,0}=1, und Skalaren λ_L≠0. Die zehn Paare (q_L,p_L)=λ_L(a_L,b_L)⊗n_L^[2] haben Rang sieben. Ihre drei linearen Relationen müssen auf denselben Blockdaten kompatibel sein: Mit z_L=λ_La_L²⊗n_L^[2], A_i=A_{P_i}, v_L=(A_i+a_{L,i}I)z_L/(b_{L,i}+a_{L,i}b_{L,0}) für einen zulässigen Index i=1 oder 2 (nichtnulliger Nenner), und ẑ_L=z_L+b_{L,0}v_L müssen beide Summen Σ r_Lv_L und Σ r_Lẑ_L für jede betreffende Paarrelation r in derselben Geraden Fk liegen. Der gemeinsame Kern der drei Kontraktionen π₀,π₀T,π₀N ist Fk; T,N sind blocktreue Endomorphismen, und k,Tk,Nk sind im betrachteten Rest unabhängig. Die defekten Geraden (nichtverschwindendes A_{n_L}z_L) haben gemeinsame gewichtete quadratische Pfade mit diesen drei Koeffizienten. Eine Restgruppe (A) betrifft die Unverträglichkeit der simultanen Pfade und Relationslifts, eine zweite (B) die gemeinsamen Moment- und Blattwerte bei eindimensionalen äußeren Blöcken, eine dritte (C) zweidimensionale äußere Blöcke oder fehlende lokalisierte Annihilatorrichtungen. Die sechs/drei/vier-Inzidenzzahlen, Leerheit, Quartikgleichungen und 5×2-Graphen sind spezifisch für das konkrete Testproblem, nicht Hypothesen aller drei Gruppen. Gesucht werden bekannte mathematische Strukturen oder Resultate zur gemeinsamen gewichteten Interpolation und Relationsverträglichkeit; eine Äquivalenz aller Restgruppen wird nicht vorausgesetzt.

## Was ich suche

Durchsuche insbesondere diese Felder, aber nicht nur sie:
1. Interpolation und Punktkonfigurationen: Cayley–Bacharach-Sätze, Alexander–Hirschowitz, Apolarität, Interpolation mit Vielfachheiten, gemeinsame Kerne von Auswertungsabbildungen, Fragen der Art „eine rationale Abbildung nimmt an mehreren Punkten denselben Wert an“.
2. Untere Schranken für Tensorrang und Matrixmultiplikation: Substitutionsmethode, Koszul-Flattenings, Schranken von Bläser, Alekseyev, Landsberg und anderen, besonders für kleine Formate wie 3×2 mal 2×m und für endliche Körper oder Charakteristik 2.
3. Endliche Geometrie und Codierungstheorie in Charakteristik 2: Frobenius-Quadrate, Fano-Konfigurationen, Bögen und Ovale, Hermitesche und quadratische Formen in Charakteristik 2, Rang-Metrik-Codes.
4. Linear-algebraische Verträglichkeitsprobleme: gemeinsame Unterräume unter mehreren diagonalen Operatoren, Graphen linearer Abbildungen, Pencils und Kronecker-Normalformen, simultane Fortsetzbarkeit.

Für jeden relevanten Fund gib an:
- vollständige Quellenangabe mit Link (DOI oder arXiv);
- welches Problem dort gelöst wurde und wie nah es an unserem ist;
- die Beweisstrategie in wenigen Sätzen;
- was man an unserem Problem ändern oder zusätzlich zeigen müsste, damit die Strategie greift.

Ordne die Funde nach Nähe zu unserem Problem. Erfinde keine Quellen; wenn du für ein Feld nichts Passendes findest, sag das ausdrücklich. Gib zusätzlich an, ob die untere Schranke R(⟨3,2,9⟩) ≥ 45 (oder allgemein R(⟨3,2,m⟩) = 5m) für Charakteristik 2 in der Literatur schon bekannt oder widerlegt ist.
