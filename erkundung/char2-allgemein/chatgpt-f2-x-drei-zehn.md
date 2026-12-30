Außerhalb der Stufen, ungeprüft, kein Status.

# x.3, Teil X: gemeinsamer Labelpreis und Inaktivquotient

## 0. Tafel

| Satz / Ergebnis | Voraussetzungen | Geltungsbereich / Belegart | Offene Teile |
|---|---|---|---|
| B10: gemeinsame untere Farbbudgetgrenze aus den tatsächlichen Labelorten | Klassenbudget (Q), Punktkapazität H6, K6, OBU Lemma B | [H] unabhängig von der Breite; [N] auf allen 211 Markierungen | Nicht hinreichend |
| GL10: zwei nichttransverse Labels müssen **gemeinsam linear** in die Punktquotienten passen; eine Rechtslücke 0 oder 1 hat ein universelles kleines Zertifikat | gleiche Eingänge, höchstens zwei lokale Labelbits, f₁≤1 | [H/N] auch außerhalb der vorliegenden fünf/sechs Formen; unabhängige Prüfung aller 139 auftretenden Signaturen | Für Rechtslücke ≥2 keine entsprechende Klassifikation |
| IQ10: Inaktivquotient von Korang 1; drei äußere Farbgruppen erzwingen j=11 oder 12 in den hier auftretenden Lagen | VIII/IX, K4, Lemma S, κ₀=11 bei ρ′=0 bzw. κ₀=12 bei ρ′=1 | [H] physischer Quotient **X/X_in**, nicht nur U/(A⊗J_*); [N] vollständiger kleiner Quotiententest | Korang 0 |
| 5 alte k₂=2 | IHₘ und die übernommenen Eingänge VIII/IX | [H/N] alle fünf Markierungen fallen (80–82 schon am Preis; 78/79 am IQ10) | 0 |
| 54 alte k₂=1 | dieselben Eingänge | [N/H] 28 am Preis, weitere 6 am IQ10 | **20** |
| 152 injektive k₂=0 | dieselben Eingänge | [N] 19 am Preis | **133** |
| Gesamtlage | bedingt auf VIII/IX; kein Eingang R₂(14) | [H/N] **58 von 211 entfernt**, 153 verbleiben | Alle verbleibenden ρ′=0; 6 oder 7 aktive Schlüssel, Σ_c(β_c−w_c)≤1 |

Lesestand: `2ae984017e875936d573ce4d5ec9be466ba15a25`, erster Commit laut Pfadhistorie der Auftragsdatei; auf main durch `3c2b60d0db955840ac9e3d0837168b185a50cbf5` aufgenommen. Keine Repo-Änderung. Stand der folgenden Schlüsse: **behauptet**, Rechnungen **geprüft** gegen Referenzen, unabhängige Gegenlese der Herleitung ausstehend.

[Ü] Rahmen: H6, h=5, n=1, u=0, π′=2, (dΩ,qΩ)=(1,1), β=25, dim V=27, |Ω|=17, A=F₂³, X=F₂¹⁴. Notation wie `chatgpt-f2-x-drei-acht.md` (E8, CQ8, PR⁺) und `chatgpt-f2-x-drei-neun.md` (FC9, FS9, §4.1 J_*-Quotient). Weitere Eingänge: `chatgpt-14-3-h6.md` §1 (Q und Klassenkapazität), `opus-14-3-h6-budget.md` §§3–4, `opus-14-3-h6-u-null-rest.md` §§3–4 (κ₀=12 bei ρ′=0 entfernt, Satz 1′; K4), `opus-14-3-h6-rho-eins-rest.md` Lemma G; OBU Satz D/Griesmer für die Inaktivrelationen. Wie IX verwende ich bei k₂=0 PR⁺ mit ρ′=0 und j₀=0. Die 211 Einträge sind die übernommenen, hier erneut durch CQ8/LQ8 gefilterten Eingangsdaten aus IX, nicht eine neue Vollständigkeitsbehauptung für die davor liegende Kernaufzählung. Insbesondere hängen alle Folgerungen für H6 an VIII und IX (beide noch nicht gegengelesen).

H = hergeleitet, N = nachgerechnet, Ü = übernommen, V = vermutet. Die Zahlen 58/153 betreffen **markierte Kernformen**, nicht 58 unabhängige Rangprofile.

## 1. B10 und GL10: Preise für die gesamte Labelkarte

[H] Setze je Farbe c die Zahl unsichtbarer Y-Referenzen j_c, den Rechtsspann W_c der gesättigten reinen Gruppen, w_c=dim W_c, β_c=dim B_c und g_c=β_c−w_c. Schreibe D_c/B_c für den lokalen Defektraum und t_c=dim(Ŵ_c/W_c). Seine Basis sind die sichtbaren Y-Referenzen. Ein Nichtnulllabel, das an zwei verschiedenen linken Punkten erscheint, muss im Kern der Abbildung zum Rechtsquotienten liegen (H6 §1). Mit N_c als Spann aller solchen wiederholten Labels gilt daher

    t_c ≤ 2−j_c−dim N_c = T_c.

Die Ortelisten schließen die Y-Anker selbst ein, auch wenn am selben Punkt mehrere Schlüssel vorliegen. Die Masken benutzen stets nur die sichtbaren Bits. Eine Klasse mit drei verschiedenen Orten verlangt g_c≥1, eine mit mindestens vier g_c≥2 (H6 §1). Im Fall ρ′=1 in Farbe c verlangt OBU Lemma B zusätzlich g_c≥2. (Q) ergibt mit g_c≥G_c:

    17−j_c ≤ 3(w_c+t_c)−β_c
            ≤ 2β_c + 3T_c−3G_c,
    β_c ≥ max(0, ceil((17−j_c−3T_c+3G_c)/2)).      (B10)

Die drei unteren Grenzen müssen gemeinsam höchstens 25 ergeben. Die minimale g_c kann man aber schärfer als durch die einzelne Ortszahl bestimmen.

### GL10 (gemeinsamer Labelpreis)

[H] Seien W_P die reinen Gruppen in einer Farbe, B=Σ P⊗W_P, W=Σ W_P. Die gesamte Karte N_c→(A⊗W)/B ist injektiv, da die sichtbaren Referenzklassen in D_c/B_c unabhängig sind und N_c im Rechtsquotientenkern liegt. Für jedes nichtnullige λ∈N_c, das am Ort P vorkommt, muss sein Bild in

    S_P = (P⊗W+B)/B

liegen. Auch wenn ein drittes Label die Summe der beiden anderen ist, gilt dieselbe Bedingung, also ist sie nicht unabhängig wählbar.

[H] Bei g=0 bzw. 1 ist ρ′_c=0 nach Lemma B. Somit ist Σ_P dim W_P=β, und die Summenabbildung ⊕W_P→W hat einen Kern der Dimension g. Bei g=0 zerfällt der Quotient in unabhängige Blöcke A/⟨R⟩ für jede Gruppe R (mit entsprechender Vielfachheit). Bei g=1 besteht die einzige rechte Relation nach Basiswahl aus **einem** Generator w_R je Punkt eines Trägers S; die Trägerwerte summieren sich zu null. |S|≥3: ein Zweiträger widerspräche f₁≤1. Der übrige Teil bleibt eine direkte Summe der Einpunktblöcke. Der Relationsblock hat W_rel=F₂^{|S|−1}, Rechte e₁,…,e_{|S|−1}, Σe_i, und

    Q_S = (A⊗W_rel)/span{R⊗w_R:R∈S}.

Das ist eine Zerlegung des wirklichen Quotienten, nicht des Koeffizientenbilds. Eine Abbildung auf jeden Block muss dieselben Ortsbedingungen erfüllen. Zulässig sind beliebig viele Einpunktblöcke aller sieben Typen; dies ist eine Lockerung gegenüber tatsächlichen Gruppenrängen.

[H] Für jeden Einpunktblock berechne den linearen Raum aller Karten φ:N_c→Q_R mit φ(λ)∈S_P für die aufgeführten Orteinträge. Sei K der Schnitt der Kerne aller solchen Karten über alle R. Maximal mögliche Trivialblöcke können kein Element von K trennen. Ist K=0, setze die untere Grenze g≥0. Ist K≠0, muss bei g=1 mindestens ein Relationsblock mit |S|≥3 eine solche Karte besitzen, die auf K injektiv ist. Falls es keinen gibt, folgt g≥2. Bei dim K=1 genügt ein Basisvektor des Kartenraums mit nichtnulligem Bild; bei dim K=2 genügt das Prüfen der einzelnen Basisvektoren und ihrer paarweisen Summen. Denn ein Rang-zwei-Zeuge hat einen nichtnulligen Zweierminor; dessen multilinearisierte Boolesche Funktion vom Grad ≤2 kann nicht auf allen Vektoren vom Gewicht ≤2 verschwinden. Es werden nur die 99 Träger S auf sieben Punkten geprüft. Die Behauptung benötigt keine Aufzählung großer W_P. Bei g≥2 wird nichts Zusätzliches verlangt.

[N] `pairgap.py`: annihilierende Ortsgleichungen als lineare Kartenräume; `audit.py`: unabhängig davon bildet es die tatsächlichen Bildmengen P⊗W_rel/B, schneidet die erlaubten Mengen je Label und prüft bei zwei Bits direkt die Summe beider Bilder. Beide Verfahren stimmen für sämtliche 139 auftretenden Ortssignaturen überein:

| dim N | Mindestpreis GL10 | Signaturen |
|---:|---:|---:|
| 0 | 0 | 1 |
| 1 | 0 / 1 | 9 / 2 |
| 2 | 0 / 1 / 2 | 11 / 46 / 70 |

[N] Gegenprobe: die Ortsmasken (18,20,8) entsprechen den Mengen {1,4}, {2,4}, {3} für die drei Nichtnulllabels (Bit i bezeichnet Fano-Punkt i). Einzellabeltests erlauben alle bei g=0. Die gemeinsame lineare Karte verlangt g≥1. Der absichtlich gelockerte Einzellabeltest wird also unterschieden.

### Auswirkung auf die 211

[N] `budget_unfiltered.py`, `pairgap.py`: Für jede Markierung werden alle Teilmengen der gültigen aktiven Schlüssel (p,q,l), 5 bis 12 Elemente (Registerkapazität ≤12, unabhängig in `inactive_dims.py` geprüft), mit höchstens zwei verschiedenen Labels pro Rahmen und mit vollem CQ8-Kreuzspann modulo S_U+I geprüft. Für ρ′=0 mindestens sechs aktive Ω (OUNb §3/OHS; κ₀=12 entfernt), für ρ′=1 vorsichtig mindestens fünf, unabhängig von stärkeren Registern. Es gibt keine Wiederholung desselben aktiven Schlüssels in einer maximalen Inaktivbasis (K6). Bei ρ′=1 werden alle drei möglichen Relationsfarben ausprobiert. Tests zählen Schlüsselteilmengen *und* gegebenenfalls Relationsfarben, nicht physische Produkte.

| Familie | Tests ρ′=0 / 1 | nach B10 | nach GL10 | ganze Formen ohne Rest |
|---|---:|---:|---:|---:|
| k₂=2 | 262 / 1527 | 10 / 0 | 8 / 0 | 3 (80–82) |
| k₂=1 | 14642 / 57078 | 2454 / 16 | 146 / 16 | 28 |
| k₂=0 | 54000 / 0 | 5121 / 0 | 913 / 0 | 19 |

Das ist der gemeinsame Frühfilter vor einer Faser- oder Farbwahl. Das Budget ist notwendig, nicht hinreichend.

## 2. IQ10: der äußere Inaktivquotient

[H] Setze

    I_R = span{p⊗ν : p≠q, ν∈M_p∩M_q} ⊂ U,
    T′ = ℰ⁻¹(I_R) ⊂ X,
    X_in = span aller inaktiven Rechte x_i,y_i.

Die dritte pure Richtung liegt automatisch in M_{p+q}. Jedes inaktive Recht liegt nach OBU Lemma A in T′. Jede Variation eines aktiven Schlüsselrechts ebenfalls, weil sie vom gemeinsamen Koeffizienten ν∈M_p∩M_q kommt. Dies ist vom Koeffizientenschnitt J_* zu unterscheiden: I_R enthält A⊗J_*, aber die physische Urbilddimension kann größer sein. [N] Im ganzen Register hat I_R Korang 1 genau in den fünf k₂=2- und den sechs k₂=1-Zeilen 24–29; sonst Korang 0. In diesen elf Zeilen ist dim T′=13. Die möglichen reinen Rechte außerhalb von T′ gehören ausschließlich zu Punkt 4 (die drei Farben getrennt). Die Y-Anker besitzen keine freie Richtung modulo J_*, also auch nicht modulo I_R. Alle erlaubten aktiven Schlüssel haben feste skalare Rechte modulo T′.

[H/N] `combined.py` übernimmt die 38 Quotientenregister von IX neu aus `jquot.py`. Zuerst die frühe Bitmaskenprüfung (reine Preisgrenze, Output-Preis, Brent-Spann in U/(A⊗J_*)); danach FS9 in der projizierten Form: gemeinsames Farbbild, Nichttransversenbedingung auf den Y-Vektoren und alle weiteren Quotientenschnitte aus Lemma S (`qfilter.py`, `qslice.py`). Schließlich werden die tatsächlichen ausgewählten Schlüssel gleichzeitig durch B10, GL10 und CQ8 beschränkt. Es handelt sich hier absichtlich um notwendige Relaxierungen von FC9/FS9, nicht um eine vollständige physische Farbauflösung.

| Zeile (0-basierte IX-Passliste) | Quotientenmaske/Schlüssel/Relationsfarbe nach allem | Fall |
|---|---:|---|
| 78,79 | je 16 | ρ′=0, sechs Aktive |
| 80,81,82 | 0 | Preis genügt |
| 24,25,26,28 | je 18 (14+4) | sechs Aktive, ρ′=0; fünf Aktive, ρ′=1 |
| 27,29 | je 1 | sechs Aktive, ρ′=0 |

In **jeder** dieser noch möglichen Masken sind alle drei Farbgruppen am Punkt 4 außerhalb T′ sichtbar. Keine der übrigen 27 projizierten k₂=0-Formen fällt dadurch ganz; ihre Maskenzähler stehen im Referenzprotokoll.

### 2.1 Der körperliche Quotient ist klein

[H] Im Folgenden ist j=dim X_in, κ₀ Zahl der Inaktiven, k_in=dim ker T, T die Inaktivrelationenabbildung in J′=ker(⊕W′_{cP}→X); e=dim(J′∩G′_in)−rank T≥0, ρ_in=dim ker(G′_in→B_in)≤ρ′. G′_in bezeichnet die von den Inaktiven in den einzelnen Farbpunktgruppen erzeugte formale Summe. Aus Rang-Nullität wie in ORR Lemma G (siehe auch OGL §3–4 in `opus-14-3-h6-gleichheit.md`):

    b_in = dim B_in = j+κ₀−k_in+e−ρ_in.

Die drei äußeren Gruppen erzeugen mindestens drei unabhängige Farbkomponenten im Bild von V modulo T′ (verschiedene Farben). Folglich b_in≤25−3=22. Aus Satz D/Griesmer k_in≤1 für κ₀≤12. Die verbliebenen Paare (κ₀,ρ′)=(11,0) und (12,1) geben deshalb b_in≥j+10. Lemma S mit f_j≤2j−1 (1≤j≤11), f₁₂=22, f₁₃=24; f₀=0. Somit j∈{11,12}. Für beide j ist Gleichheit nötig:

    k_in=1, e=0, ρ_in=ρ′, b_in=f_j=j+10.

Insbesondere ist V∩(A⊗X_in)^3=B_in (Dimension ≤f_j). Alle reinen Gruppenquotienten im physischen Raum X/X_in bilden daher eine direkte Summe im Farbpfadraum: die volle Vorbilddimension von B_in in G′ ist b_in+ρ′, gleich dim G′_in. Keine zusätzliche Relation darf nach Projektion zwischen Gruppen auftreten. Es bleiben genau 4 bzw. 3 reine Quotientendimensionen und zwei Y-Basiswerte. Diese Folgerung hängt nicht von der einzelnen Markierung ab.

### 2.2 Vollständiger Test auf Breite 3 bzw. 2

[H] Sei h die induzierte Linearform X/X_in→X/T′≅F₂; sie ist von null verschieden. Die drei markierten äußeren Gruppen liegen bei P=4, je eine in jeder Farbe, und enthalten je ein Recht mit h=1.

* j=11: d=3, reine Quotientensumme 4. Die drei äußeren Rechte müssen paarweise verschieden sein, sonst hätte der entsprechende Rechtslinien-Schnitt zwei unabhängige V-Vektoren, gegen f₁₂−f₁₁=1. Drei verschiedene Vektoren h=1 sind in F₂³ unabhängig (ihre Summe hat h=1). Es gibt deshalb bis auf GL₃(h) die einzige geordnete Wahl 1,3,5 mit h als niederwertigem Bit. Die vierte Reindimension darf in einer der 21 Gruppen liegen, mit einem von drei nichtnulligen Werten in ker h. Falls sie in einer der drei äußeren Gruppen liegt, kann man h=0 durch Abziehen des bereits gewählten Vertreters herstellen; in jeder anderen Gruppe muss h=0 gelten. Somit 63 Eingänge, 57 nach den reinen Linienschnitten.
* j=12: d=2, reine Quotientensumme 3. Es gibt nur die beiden äußeren Rechte 1,3. Die drei Farbgruppen müssen zusammen die Breite 2 erzeugen: sonst läge der gesamte ursprüngliche reine Rechtsspann in einer Hyperebene von X, gegen β=25>f₁₃. Also sechs geordnete Muster.

[H] In beiden Fällen sind vier Y-Rechte mit ihren festen h-Bits zu wählen: 4⁴=256 bzw. 2⁴=16 Möglichkeiten. Die V-Ränge nach **jedem** weiteren Rechtsunterraum L im Quotienten müssen mindestens 27−f_{j+dim L} betragen. Dies ist Lemma S auf dessen Urbild, keine zusätzliche Modellannahme. Für jeden aktiven Schlüssel wird die Gleichung (L) aus OST mit denselben beiden Y geprüft; seine drei korrigierten Pfade müssen in den drei tatsächlichen projizierten B_c liegen. Hier darf jedes Recht mit dem passenden h-Bit verwendet werden, was zugunsten des hypothetischen Verfahrens lockert. Nochmalige Kreuzspannprüfung erfolgt nur, wenn genügend Schlüssel erreichbar sind. Es genügt, bereits an einer notwendigen Bedingung zu scheitern.

[N] `boundary_generic.py` / `combined.py`: für **jede** auftretende Zeile mit Bedarf 5 oder 6 gelten dieselben Zähler:

| j | Reine Muster | Gemeinsame Y-Wahlen | weitere Schnitte | zu wenige Schlüssel | Rest |
|---:|---:|---:|---:|---:|---:|
| 11 | 57 | 14.592 | 8.976 | 5.616 | 0 |
| 12 | 6 | 96 | 48 | 48 | 0 |

Damit fallen 78/79 und 24–29 vollständig relativ zu den Eingängen. Es gibt keine Knotenkappung. Dieses kleine Zertifikat nutzt keine Listen physischer Faktoren in Breite 14.

[N] Gegenprobe zur Notwendigkeit des **gemeinsamen B10**: Lässt man im Quotienten nur zwei äußere Gruppen zu, überlebt in Zeile 78 ein Breite-eins-Zeuge (j=13, B_c=∅,{4},{4} in den drei Farben, alle vier Y-Skalarrechte 1). Er lässt die sechs Schlüssel (1,5,2),(2,6,1),(3,7,3),(5,1,2),(6,2,1),(7,3,3) zu; die Kreuzvektoren sind 5,6,7,1,2,3. Aber B10 fordert β≥(8,9,9), also 26>25. Das ist ein Gegenmodell der schwächeren Quotientenbedingungen, **kein** Rangalgorithmus. `probes.py` weist beide Seiten der Gegenprobe nach.

## 3. Der verbleibende Rest und drei weitere Ansätze

[N] `rest.py` gibt für alle verbleibenden Markierungen die exakte Normalform des geerbten Registers, jeden noch möglichen aktiven Schlüsselsatz sowie **alle** zulässigen β-/g-Tupel des gemeinsamen Preisfilters aus. Es bleiben:

| k₂ | Markierungen | sechs Schlüssel | sieben Schlüssel | ρ′ | Rechtslücke |
|---:|---:|---:|---:|---:|---|
| 1 | 20 | 80 | 8 | 0 | Σg≤1 |
| 0 | 133 | 852 | 61 | 0 | Σg≤1 |

Die Schlüsselsatzzahlen sind bewusst vor weiterer J_*-Maskenverfeinerung angegeben (für 27 injektive Formen zusätzlich `combined.txt`). Alle in `rest.txt` zugelassenen Budgettupel haben nur (0,0,0) oder eine Permutation von (0,0,1). Hieraus folgt κ₀=10 oder 11, ρ′=0 und höchstens eine Farbe mit einer einzigen rechten Relation; die anderen sind direkte Rechtssummen. Bei k₂=0 gilt zusätzlich Ω_P direkt farbgeteilt, j₀=0, Σdim Ω_P=25 (E8). Bei k₂=1 weiterhin E8/FC9/FS9 mit Σ_P t_P=a−j₀≤3, überlappende Punkte unabhängig; die 21 Farbgruppen sind unbekannt. Das ist der verbleibende **Strukturrest**, nicht die Behauptung, dass alle diese Schlüsselsätze sich realisieren lassen.

[H/N] Nach den erfolgreichen Ansätzen B10/GL10/IQ10 habe ich für diesen Korang-null-Rest drei weitere kurze Zertifikate versucht:

1. Bei g_c=0 und einem Label mit genau zwei Orten P,Q erzwingt der direkte Punktblock den gemeinsamen Rechtsträger in W_{c,P+Q}. Seine Koeffizientenrichtung ist ε_c (Keilnormierung aus VIII). Prüfe Zugehörigkeit zu M_{P+Q} und gemeinsame Eigentumskosten bei allen zulässigen Budgettupeln (`directforce.py`). Keine weitere Markierung fällt.
2. Erweitere GL10 um die gemeinsamen Normalwerte, skalar kontrahiert auf ε_c=1. Im Relationsblock muss Σ_R R μ_R=0 gelten; alle erlaubten Karten und skalaren μ_R sind durchlaufen. Trivialblöcke liefern eine gemeinsame lineare Summe von Normalbildern. Lockerung, weil die volle Koeffizientenrichtung und das gemeinsame Eigentum nicht gekoppelt werden (`normgap.py`). Keine weitere Markierung fällt.
3. Bei direkten Farbgruppen liegt die eindeutige Korrekturzerlegung eines Pfades in den Punkten seiner linken Spannweite L: Projektion nach A/L erzwingt wegen der direkten Rechtssumme alle anderen Komponenten null. Falls L echt, ist die gemeinsame diagonale Verschiebung γ∈J_* daher durch die äußeren Punktkoeffizienten festgelegt. Prüfe alle daraus direkt erzwungenen, nicht an den eigentlichen aktiven/Y-Orten gelegenen Punktkoeffizienten auf rechten Rang und Farbeigentum (`support.py`). Wieder keine weitere Markierung fällt.

Die drei Rechnungen sind Relaxierungen, nicht vollständige FS9-Farbauflösungen. Damit greift die Abbruchregel. Kein volles Faserproduktregister, keine Ableitung von R₂(14).

[H] **Genaue Hängestelle:** Beim Rest hat I_R=U; daher T′=X und IQ10 erzeugt keine äußere Form. Man kann nicht einfach j=11 oder12 weiterverwenden. Bei κ₀=10/11 kann die Inaktivrelationenabbildung Rang 9,10,11 haben; ohne äußere Farbgruppen folgt aus Lemma S nicht mehr Gleichheit. Im injektiven Rest ist die eigentliche Unbekannte die gleichzeitige Aufteilung der sieben Ω_P in die drei Farbunterräume, wobei die zwei realen Y-Korrekturen und die bis zu sieben aktiven ν-Wahlen dieselben diagonalen J_*-Verschiebungen und dieselben rechten Relationen benutzen müssen. Der unabhängige Labelblockfilter lässt diese Kopplung vorsätzlich frei. Bei k₂=1 kommt der eine gemeinsame Kernvektor hinzu. Ein nächster Test müsste für die nun erzwungenen Rechtslücken 0/1 genau diese gemeinsamen Karten samt physischen Rechtsrelationen koppeln, statt die verlorenen Faser-/Farbkoordinaten separat zu enumerieren.

## 4. Reproduzierbarkeit und Kontrollen

[N] Die unabhängige Ortssignaturrechnung vergleicht 139 von 139 Signaturen. Als allgemeine positive Gegenprobe wird der bekannte 79er in Breite 16 nachgerechnet: 79 unabhängige Produkte, V-Rang 31, voller Brent-Spann. Drei verschiedene Rechtsquotienten (zwei von Breite 3, einer von Breite 4, darunter nichtkoordinatenförmige) erfüllen die Rang-Nullitätsidentität auf V und behalten den gesamten projizierten Brent-Spann; die Quotientenränge von V sind 9,15,16. Das ist ein positiver Test der allgemeinen Quotientenidentitäten, nicht des hypothetischen H6-Budgets. Zusätzlich laufen beide absichtlich verschlechterten Bedingungen aus §§1,2.2. Die Eingangsregister sind ausdrücklich geerbt; `slot.py` reproduziert daraus die CQ8-Passliste. Die ZIP enthält lediglich Programme, Referenz- und Eingangsregister sowie den 79er, keine fremden Berichte.

POSIX-`run.sh` vergleicht alle Ausgaben bytegenau; Prüfer sind Python-Standardbibliothek, sequenziell (höchstens ein Kern), auch mit PYTHONSAFEPATH. **Vollständiger Lauf des finalen Archivs:** `PYTHONSAFEPATH=1 sh run.sh`, 163 Sekunden (2 min 43 s), Rückgabecode 0. Die CQ8-Passliste und alle elf folgenden Referenzen waren byteidentisch. Laufzeit nicht in Referenzausgaben enthalten.


**Fundstellen am Lesestand:** [Auftrag](https://github.com/Justus42/matmul-rank-n2m/blob/2ae984017e875936d573ce4d5ec9be466ba15a25/erkundung/char2-allgemein/auftrag-chatgpt-f2-x-drei-zehn.md), [Teil IX](https://github.com/Justus42/matmul-rank-n2m/blob/2ae984017e875936d573ce4d5ec9be466ba15a25/erkundung/char2-allgemein/chatgpt-f2-x-drei-neun.md), [Teil VIII](https://github.com/Justus42/matmul-rank-n2m/blob/2ae984017e875936d573ce4d5ec9be466ba15a25/erkundung/char2-allgemein/chatgpt-f2-x-drei-acht.md), [Opus: Gleichheit](https://github.com/Justus42/matmul-rank-n2m/blob/2ae984017e875936d573ce4d5ec9be466ba15a25/erkundung/char2-allgemein/opus-14-3-h6-gleichheit.md).
