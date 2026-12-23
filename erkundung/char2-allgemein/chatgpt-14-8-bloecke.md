Außerhalb der Stufen, ungeprüft, kein Status.

# Profil 14.8: gemeinsamer Paar-/Dreierlift für das Tupel (2,1,1)

Dot (ChatGPT), 23.12.2026. **Lesestand:** [8423b7812389cdb972f0831ce868e80937c53e70](https://github.com/Justus42/matmul-rank-n2m/commit/8423b7812389cdb972f0831ce868e80937c53e70), Merge #2011 auf `main`. Erster Hauptlinien-Commit mit `erkundung/char2-allgemein/auftrag-chatgpt-14-8-bloecke.md`; der erste Elterncommit 689f3ed7199b55c016fb0d7c5c4fd79191240233 enthält die Datei noch nicht. Sie wurde im Seitencommit 15fea315976a26dc33b8339c2df3c0e78c534261 hinzugefügt. Nur gelesen; keine Repo-Änderung, kein Lean-Lauf.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **23 Graphpaare: ausgeschlossen.** | hergeleitet und nachgerechnet, §§3–5 | (d_Ω,q_Ω,u)=(2,1,1), ein gerader Dreier, ein Einzelblock |
| **22 Graphpaare: ausgeschlossen.** | hergeleitet und nachgerechnet, §§5–7 | dasselbe Tupel, zwei gerade Dreier, kein Einzelblock |
| **Tupel (2,1,1) fällt insgesamt**, zusammen mit dem 24-Paar-Test des vorigen Berichts. | hergeleitet, §8 | unter den übernommenen Eingängen der beiden 14.8-Berichte; diese sind noch nicht gegengelesen |
| Die 2477 Transportermodelle zerfallen nach eindeutig beschriebenen Basiswechseln in 61 Klassen, weiter in drei Bahnen unter äußeren und inneren binären Basiswechseln. | hergeleitet und nachgerechnet, §2 | gemeinsamer Sechserraum; keine neue Annahme an kleinere binäre Ränge |
| Der gemeinsame Fano-Label-Lift koppelt alle sieben Punktentscheidungen durch dieselbe Verschiebung in I³. | hergeleitet, §6 | gilt für die hier benutzte Produktspanne und die unabhängigen zusätzlichen Pfadkosets |
| Von den zehn Rang-drei-Hilfstupeln bleiben neun; die beiden übrigen 24-Paar-Tupel werden hier nicht angegriffen. | hergeleitet, §8 | nur Profil 14.8, kein Gesamtabschluss des Profils |

**Kern:** Nicht die Normalenrangabsenkung ist entscheidend. In der Zeile mit 22 Paaren besteht eine gelockerte gemeinsame Farbauswahl an sämtlichen sieben Punkten noch. Auch das genaue 22-Paarbudget und die Unabhängigkeit der 24 reinen Zielrichtungen reichen einzeln zusammen damit nicht. Der letzte Schritt ist, dass beim Zusammensetzen der Punktquotienten die verschwundenen gemeinsamen Fano-Labels in allen sieben Punkten *dieselbe* Verschiebung besitzen müssen. Der vollständige binäre Test dieser Verschiebungen lässt keinen der drei Koeffizientenraumtypen übrig.

## 0. Eingänge und Beleggrenzen

**Übernommen:**

- `chatgpt-14-8-bueschel.md` (D) §§1–3,5: m=14, r=69, n=5, k_H=14, g=h*=s=0, d=2, e=0, genau eine primitive lineare Relation R und Kubikkern RP₂; für D=d_Ω+q_Ω=3, u=1, c=dim H₀=4. Rang R drei auch bei der Nichtbinärfarbe in F₄. Die Profilliste enthält zehn noch nicht entfernte Rang-drei-Tupel.
- `chatgpt-14-8-rest.md` (R) §§1–5: Sechserraum V_H; Normierung T; 6478 notwendige Modelle, 2477 nach universellem Brent-Test; der Normalen-/Brent-Lift (2),(3); 24-Paar-Ausschluss; die allgemeine B*-Untergrenze 24 über die Dreierblockidentität. Beide 14.8-Berichte sind laut Auftrag noch nicht gegengelesen. Im neuen Prüfer werden die Registererzeugung, die vollständige universelle Brent-Filterung und die Normalen-/Alt-Rangrechnung erneut ausgeführt.
- `chatgpt-bueschel-14-7.md` §§2,4, `chatgpt-bueschel-r2.md` §§1–2 und deren Gegenlesung `opus-gegenlesung-bueschel-14-7.md` (#2010): roher Relationslift, binäre Normalendecodierung, Koeffizientenraum, Preis der reinen Potentialrichtungen.
- `opus-gegenlesung-bueschel-14-7.md` K1: An einer festen nichtbinären Farbe wird K35a aus der Direktheit von J, a₁²J, a₂²J in Lemma F hergeleitet, nicht aus dem bewegten Lean-Satz. D §2.1 rechnet die Spezialfarbe eigens für 14.8. K2: Der Vollraum W_p* darf nicht mit dem tatsächlichen farbmarkierten Raum verwechselt werden; genau diese Unterscheidung ist nachstehend tragend. Teil 2 Punkt 1 (vermutet im Gegenlesebericht): der gemeinsame Normalenlift ist breitenunabhängig; hier wird nur dessen bereits hergeleitete Form aus R §3 verwendet. Teil 2 Punkte 2–3 werden nicht als neue Eingänge benutzt.
- `erkundung/moonshots/3213-fanokern/fable-beweisarchitektur-m13.md` (FA) §§3–4,6; `gegenlesung-paarzahl.md` §4: Pfadabbildung, Injektivität bei g=0, reine Graphpaare, Blockbasis, gerader Dreier. Die Anwendung auf die vorliegenden 14.8-Zahlen erfolgt wie in R §5, mit erneuter Buchführung unten.
- `opus-m14-f2-lage.md` §§2,4.3; `erkundung/stand.yml` (B-040): die Untergrenze R≥69 für m=14 bereits über jedem Körper. Deshalb sind in einem angenommenen 69er die 69 einzelnen A_t⊗B_t unabhängig: eine Abhängigkeit erlaubte das Entfernen eines Produkts und die lineare Korrektur seiner Ausgabekoeffizienten. Kein Gebrauch eines binären Rangs 55, 60 oder 65.

In den folgenden §§1–8 ist jeder mathematische Schluss **hergeleitet**, soweit er nicht ausdrücklich als *übernommen*, *nachgerechnet* oder *vermutet* bezeichnet ist. Alle Rechnungen sind exakte F₂-Arithmetik; der eine Spezialfarbentest benutzt F₄. Kein numerischer Solver. Die vorliegende Notiz ist eine Fortsetzung der R-Kette, keine Gegenlesung ihrer Eingänge.

## 1. Die drei Blockmöglichkeiten und die 24 reinen Richtungen

Sei A₀=F₂³, X=F₂¹⁴. Ein Produkt ist A_t⊗B_t mit linkem A_t aus F₂^(3×2); ρ_t(v)=B_t^T J₂ v, wobei J₂ die beiden Koordinaten vertauscht. ℓ_t(v)=A_tv. Wir schreiben τ_{p,y} für die Zielausgabescheibe mit äußerem Tensor p⊗y und innerer Identität. In dieser Notiz ist E=A₀⊗X.

**Übernommen (R §5, FA und Paarzahl-Gegenlesung §4):** |Ω|=19, |Y|=50, C_Y=S_Y, dim C_Y=26. Nach den binären Basiswechseln innerhalb gleichartiger Linksmatrizen bestehen die Y-Stellen aus Graphpaaren, geraden Dreiern und Einzelblöcken. Sei P ihre Paarzahl, C die Dreierzahl, S die Einzelzahl. Die 26-dimensionale Pfad-/Punktbilanz zählt die Blöcke mit Gewichten (1,2,1):

    2P+3C+S=50,        P+2C+S=26.
    P=24−C,            C+S=2.

Also lauten (P,C,S)=(24,0,2),(23,1,1),(22,2,0). Der vorige Bericht entfernt die erste Möglichkeit. Hier testen wir die beiden anderen **nach der Blockzahl P**. Das vermeidet einen zusätzlichen Schluss von einer gerade gewählten Graphpaarbasis zur maximalen Paarzahl β: In der maximalen Paarbasis ist P=β, wenn die Blockbasis die enthaltenen Paare erhält. Selbst wenn man nur P≤β benutzt, erfassen die drei Tests gemeinsam sämtliche Blockzahlen dieses Tupels. Die Basiswechsel in der Y-Punktzerlegung lassen die Ω-Stellen und damit das Tupel unverändert.

### 1.1 Graphpaar und gerader Dreier im wirklichen Produktspann

Für p≠0 seien die drei möglichen linken Matrizen pκ₁^T, pκ₂^T, pκ₃^T mit κ₁=(1,0), κ₂=(0,1), κ₃=(1,1). Ein Graphpaar am Punkt p besteht aus zwei verschiedenen κ. Seine Summe ist τ_{p,y} für ein binäres y≠0. Der Pfad eines jeden Glieds ist derselbe reinfarbige Pfad, und steht an derjenigen der drei Farben, an der beide κ nichtnull sind (FA H2).

Für den geraden Dreier gilt (R §5): Die drei Pfade sind abhängig. Da g=0 die generische Auswertung injektiv macht, ist eine Abhängigkeit der ausgewerteten binären Pfade auch eine Abhängigkeit im Pfadraum. Drei nichtnullige binäre Vektoren ohne gleiches Paar können nur durch ihre Summe abhängig sein. Der Koeffizientenvergleich ergibt, in fester Reihenfolge der κ,

    ρ₁ = a v₀+(b+t)v₁,
    ρ₂ = (a+t)v₀+b v₁,
    ρ₃ = a v₀+b v₁,                          (1)
    t≠0.

Die Summe der drei Produkte ist τ_{p,t}. Hier t=b+c in der Notation von R. Direkt: die beiden inneren Diagonalblöcke sind p⊗t und die gemischten Blöcke null.

Sei V_H der gemeinsame binäre Raum der sechs Transporterkoeffizienten, und

    W_p* = {y∈X : G y∈⟨p⟩ für jedes G∈V_H},
    B* = Σ_p p⊗W_p*.

R §5 zeigt durch den Koeffizientenvergleich, dass t∈W_p*. Für den Graphpaar-Parameter y gilt dies ebenfalls. Die P+C=24 Zielrichtungen der Paare und Dreier sind unabhängig, weil sie Summen disjunkter Teilmengen der unabhängigen ursprünglichen Produkttensoren sind. Damit dim B*≥24 für **alle** drei Blockzahlen, nicht nur für P=24. Bei sämtlichen 2477 notwendigen Modellen ist dim B*=24 (R §2.3, neu nachgerechnet).

## 2. Die gemeinsame Koeffiziententafel und sichere Symmetrien

**Übernommen (R §§1–2):** V_H hat Basis (F₁,F₂,F₃,F₄,G₀,G₁); die ersten vier Generatoren sind konstant. G(v)=v₀G₀+v₁G₁ ist der bewegliche Generator. Die rechte Auswertung bettet X in F₂^18 ein. Der vierdimensionale Relationenraum T≤A₀*⊗V_H projiziert injektiv auf die letzten beiden Generatoren. Dort kann die Projektion Q mit ersten zwei Zeilen e₃*⊗G₀ und e₃*⊗G₁ und einer 2×2-Tafel in den übrigen Zeilen normiert werden. R §2.2 gibt die vollständige endliche Erzeugung aus fünf möglichen Q'-Bahnen, wobei eine generisch unzulässig ist.

**Nachgerechnet:** Die aus R übernommenen, hier erneut gelaufenen Programme `search.py`, `check.cpp` ergeben dieselben Zahlen:

| Schritt | Anzahl |
|---|---:|
| Relationenräume nach Punktpreis und Nichtbinär-Rangtest | 6478 |
| universeller Brent-Spanntest im 216-bit-Raum | 2477 |
| davon Normalenrang 17 / 18 | 2448 / 29 |
| B* | für alle 2477 genau 24 |
| dim I=1 / 2 | 1056 / 1421 |

Die unabhängige Python-Rangrechnung `count.py` kontrolliert die Fano-Quadrikrelation, den 24er-Spann, den Schnitt I und die beiden Alt-Ränge direkt an X und T, ohne die Alt-Rangroutine des C++-Programms.

### 2.1 Weitere Basiswechsel ohne Verlust eines Modells

Schreibe die achtzehn Koeffizienten pro Relationszeile als 3×6 Bitblock, die vier Relationszeilen zusammen. Jede der sechs Labelspalten ist dann ein 12-bit-Vektor. Sei Q_col der Spann der zwei beweglichen Labelspalten. Wir dürfen

1. die vier konstanten Generatoren durch jede invertierbare binäre Linearkombination ersetzen;
2. G₀ und G₁ jeweils um beliebige konstante Generatoren ändern.

Der zweite Schritt verändert G(v) nur um eine v-lineare Kombination von Generatoren in H₀; H(v) ist dasselbe. In der Relationentafel bewirkt er, dass jede konstante Labelspalte modulo Q_col geändert werden kann. Bei festem geordnetem Q ist daher die Spanne der vier konstanten Labelspalten **modulo Q_col** ein vollständiger Schlüssel für diese beiden Basiswechsel. Gleicher Quotientenspann genügt selbst bei Rangabfall der vier Spalten: zwei surjektive lineare Abbildungen F₂⁴ auf denselben Bildraum unterscheiden sich nach Wahl von Komplementen ihrer Kerne durch eine invertierbare Abbildung. Die verbliebenen Spaltendifferenzen liegen in Q_col und können durch Schritt 2 entfernt werden.

`reduce.py` bildet diesen Schlüssel mit reduzierter Zeilenstufenform. Es entstehen genau 61 Schlüssel; 49 von ihnen enthalten je 29 ursprüngliche Tafeln, 12 je 88. Die Summe ist 2477.

Darüber hinaus sind die äußeren GL₃(F₂)-Wechsel und die inneren GL₂(F₂)-Wechsel erlaubt. Äußere Wechsel permutieren die sieben Fano-Punkte. Innere Wechsel ändern die Parametrisierung v und permutieren die drei inneren Farben. Sie verändern weder die zwei Graphpaar-/Dreierblockzahlen noch die Existenz eines binären Verfahrens, den Normalenrang oder die Liftbedingungen (die jeweiligen Räume werden mittransformiert). In der Relationentafel ist dies ein GL₃-Wechsel der drei äußeren Zeilen und ein GL₂-Wechsel der beweglichen Labelspalten. Wegen der Injektivität der beweglichen Projektion kann man anschließend die Relationszeilen durch Zeilenstufenform auf dieser Projektion kanonisch wählen, dann wieder den Schlüssel von oben bilden.

**Nachgerechnet (`orbits.py`):** Die 61 Schlüssel werden ohne Rest durch drei Bahnen der 168×6 Basiswechsel erfasst. Verwendet werden folgende Vertreter, in der Bitordnung des Vorgängerprogramms (die tatsächlichen 18-bit-Relationszeilen, nicht die kanonischen Schlüssel):

| Vertreter | Zahl aller Schlüssel in der Bahn | aus dem 61er-Register |
|---|---:|---:|
| (65537,131200,17,2176) | 126 | 1 |
| (65537,147588,17,1024) | 252 | 12 |
| (65537,131200,17,1024) | 1008 | 48 |

Die reine lokale Rechnung in §5 läuft über alle 61 Schlüssel, nicht nur die drei Bahnen. Die letzte vollständige Fano-Label-Rechnung in §7 läuft über die drei Vertreter. Die vorstehende Äquivalenz reduziert also einen endlichen Test, sie ist keine Annahme, dass sämtliche T-Modelle ursprünglich gleich wären.

## 3. Pfade, echte Dreierkosets und Normalenlift

### 3.1 Die drei Auswertungen

Für ein Produkt P=A⊗B definiere die lineare Pfadabbildung

    π(P)=( A v ⊗ B^T J₂ v )_{v=(1,0),(0,1),(1,1)} ∈ E³.          (2)

Der Kern ist der Raum der τ-Zielscheiben: der Koeffizient des quadratischen Polynoms in v₀,v₁ ist durch die drei Auswertungen eindeutig bestimmt, und die verschwindende Diagonalauswertung heißt genau innere Identität (mit der J₂-Konvention). Damit ist π dieselbe Pfadinformation wie in FA, in binären Auswertungskoordinaten.

Unter der Einbettung X⊂F₂^18 kann y∈W_p* als p⊗λ geschrieben werden, mit λ aus einem Labelraum L_p≤F₂⁶. Die sieben Fano-Quadriken p⊗p haben genau eine Relation, nämlich die Summe aller sieben. Daher gilt

    B* = Σ_p p⊗p⊗L_p,
    I = ⋂_p L_p,
    dim B* = Σ_p dim L_p − dim I.                              (3)

Alle sieben L_p haben Dimension höchstens vier. Die volle reine Y-Produkthülle Y_pure hat im inneren 2×2-Faktor alle vier binären Basisrichtungen für jedes Element von B*; sie hat Dimension 96. Ihr π-Bild ist (B*)³ von Dimension 72, ihr τ-Kern ist genau B* von Dimension 24. Diese drei Dimensionsaussagen werden in `all.cpp` und `global.cpp` unabhängig durch tatsächliche Tensorvektoren geprüft.

### 3.2 Exakte lokale Dreier, aber vorerst gelockerte Paarhülle

Für festen p stimmen die erlaubten rechten ρ-Räume für die drei κ überein: Die Transporterkeilgleichung ist äquivalent dazu, dass G(v)ρ(v) in der Geraden p liegt. Der skalare Faktor κ(v) kann aus der Polynomgleichung entfernt werden. Somit entsteht jeder Dreier gemäß (1) aus einem beliebigen zulässigen ρ₃ und einem nichtnulligen t∈W_p*, sofern die drei rechten Faktoren nichtnull sind. Die beiden übrigen Faktoren sind durch (1) festgelegt und der Transportertest bleibt erfüllt. Das Programm erzeugt alle diese Faktoren. Es prüft für sämtliche erzeugten Dreier die **exakte** Summe τ_{p,t}, nicht nur deren Bild modulo Y_pure.

Aus dem Dreier kommen modulo Y_pure höchstens zwei unabhängige Kosets, da der dritte ihre Summe ist. Für 23 Paare wählen wir einen solchen Dreier und einen wirklichen Einzel-Y-Koset. Für 22 Paare wählen wir zwei solche Dreier (auch am selben p). Für die erste Rechnung erweitern wir jeweils den vollen Raum Y_pure um diese Kosets. Der tatsächliche Y-Spann ist im erweiterten Raum Y′ enthalten. Das lässt die Auswahl der 46 oder 44 konkreten Paarprodukte noch frei.

### 3.3 Der Normalen-/Brent-Lift bleibt gemeinsam

**Übernommen (R §§3.1–3.2; in den Programmen neu gerechnet):** Zu jedem zulässigen Ω-Produkt besitze man die binäre Normalenzeile n_t∈F₂^18 und das binäre  ξ_t. Aus C N=L, Rang C=18 und ker C=⟨ξ⟩ folgt

    rank [N | ξ]=l+1,  l=rank L∈{17,18}.

Hier stimmen universeller Normalenspann und Alt-Bildrang in jedem Modell überein. Für einen Raum Y′, der die tatsächlichen Y-Produkte enthält, sei W das Bild der Zielscheiben aus ker L^T modulo Y′. Es ist dim W≤18−l. Gaußelimination liefert einen linearen Operator F mit (im Quotienten um Y′ und W)

    P_t−F n_t = ξ_t v_*                                     (4)

für **denselben** v_* an allen Ω. Die Rechnung gruppiert alle zulässigen Ω-Produkte mit ξ=1 nach ihrer Abweichung v_*. Bei ξ=0 muss die Abweichung null sein. In einer Gruppe müssen die gemeinsam erlaubten (n_t,ξ_t) Rang mindestens l+1 erzeugen.

**Nachgerechnet (erster Ansatz, `blocks.cpp`):** Auch mit einzeln wirklich rekonstruierbaren Dreierkosets und der korrekten Zahl der Blockkosets besteht jedes der 2477 Modelle bei beiden Paarzahlen wenigstens einen gelockerten gemeinsamen Test (4). Das ist eine Negativkontrolle: Die tatsächlichen Paarfarben müssen gewählt werden. Insbesondere wäre es falsch, aus dem zusätzlichen dritten/vierten Y-Koset allein einen Rangwiderspruch zu behaupten.

### 3.4 Die notwendige Pfadbedingung für *alle dieselben* Ω

Sei V_Y=π(span Y). Für das wirkliche Verfahren ist die τ-Kernbasis von Y durch die 24 Paarsummen und Dreiersummen gegeben. Wegen der 50 unabhängigen Y-Produkte hat V_Y Dimension 26. An der Nichtbinärfarbe ω∈F₄ ist die Pfadauswertung injektiv (D §2.1, K1), also hat auch die ω-Auswertung von V_Y Dimension 26. Vor der lokalen Farbauswahl dürfen wir daher verwerfen, wenn die ω-Auswertung der vollen reinen Hülle und der gewählten Zusatzpfade zusammen weniger als 26 Dimensionen hat. Der Prüfer benutzt dazu die beiden binären Komponenten der F₄-Auswertung: Für die drei Auswertungen x₀,x₁,x₂ gilt q(1,ω)=(x₀+x₁)+ω(x₀+x₂). Den F₄-Rang zählt man durch den binären Rang der Vektoren und ihrer ω-Vielfachen, geteilt durch zwei.

Noch stärker: Die ξ-Koordinate ist dieselbe feste Ausgaberelation für sämtliche Ω. Weil im C^T=ξ^⊥ und Brent modulo Y gilt, ist für **jedes** a∈ξ^⊥ die Summe Σ_t a_t P_t modulo Y eine Zielscheibe. Folglich müssen für ein tatsächliches Ω-Referenzprodukt P_ref mit ξ_ref=1 alle Pfade

    π(P_t)+ξ_t π(P_ref) ∈ V_Y.                               (5)

Die Referenz existiert, da die gemeinsame Normalentafel Rang l+1 braucht. Man muss nicht wissen, welches Produkt Referenz ist: der abschließende Test läuft über alle Kandidaten mit ξ=1. In §5 genügt zunächst die notwendige Bedingung, dass nach Quotientieren jeweils ein gemeinsamer ξ-Wert übrig bleibt; in §7 wird (5) genau gleichzeitig getestet.

## 4. Die Punktwahl ohne Verlust durch den Vollraum W*

Die 24 unabhängigen τ-Richtungen bestehen an p aus den Graphpaar-Parametern und den t-Parametern seiner Dreier. Für c=0,1,2 sei U_{p,c}≤W_p* der von den Graphpaaren reiner Farbe c am Punkt p aufgespannte Raum. Die drei Räume stehen direkt in W_p*: jede Abhängigkeit zwischen ihren Basisvektoren würde eine Abhängigkeit der zugehörigen τ-Summen erzeugen. Ihre Dimensionssumme ist die örtliche Paarzahl. Wenn T_p die Spanne der drei U_{p,c} und der örtlichen Dreier-t ist, gilt

    Σ_p Σ_c dim U_{p,c}=P,
    Σ_p dim T_p=24,         ⋂_p label(T_p)={0}.                 (6)

Die letzte Aussage gilt wegen der einzigen Fano-Quadrikrelation und der Unabhängigkeit aller 24 τ-Summen. Sie ist nicht aus U_{p,c}=W_p* gefolgert; diese Gleichheit wäre falsch (K2 aus Opus' Gegenlesung).

Die Pfade der Paare am Punkt p haben den Spann Σ_c (p⊗U_{p,c})_c. Für einen Dreier lauten die zwei Pfade der ersten beiden Glieder, nach Weglassen des stets gleichen äußeren Punktes p:

    (a, 0, a+b+t),     (0, b, a+b+t).                          (7)

Das dritte Glied ist ihre Summe. Für einen Einzelblock wird nur sein eigener Pfad hinzugefügt.

Bei einer festen lokal erlaubten Dreierkosetwahl darf man die kanonischen Faktoren als Vertreter verwenden. **Wichtig:** Das Zusammenfassen geschieht in den späteren Rechnungen punktweise, nicht allein über eine globale Kosetspanne. Haben zwei am selben p getragene Produkte denselben Koset modulo Y_pure, so liegt ihre Differenz in Y_pure und hat äußeren Träger p. In Labelkoordinaten ist jede äußere 3×3-Matrix in Y_pure symmetrisch (ein Summand p⊗p). Die Symmetrie einer auf p⊗X beschränkten Matrix erzwingt alle rechten Labelzeilen in p. Also ist die Differenz bereits rein **am selben Punkt p**. Dies gilt einzeln für die ersten beiden Dreierprodukte und für die Einzelprodukte.

Für (7) sind somit alle Änderungen der beiden kanonischen Pfade, die für denselben örtlichen Koset in Frage kommen,

    (α,0,ω′),     (0,β′,ω′),       α,β′,ω′∈W_p*.
    t_neu=t_alt+α+β′+ω′.                                       (8)

Die Formel folgt direkt aus (7). Der dritte gemeinsame verschobene Wert ist frei; seine Änderung bestimmt die Änderung von t. Die Bedingung t_neu≠0 und die Unabhängigkeit von den örtlichen Graphpaarparametern werden im vollen Test gefordert. Bei einem Einzelblock erlauben die gelockerten Tests sogar beliebige reine Änderungen in den drei Farben am zugehörigen Punkt. Deshalb ist ein Negativergebnis dort ebenfalls endgültig.

## 5. Alle gewöhnlichen Punkte gemeinsam: der 23-Paar-Rand

Fixiere eine wirkliche gemeinsame Wahl der Nichtpaar-Kosets mit ihrer Punktzuordnung, wie oben, und eine Normalengruppe aus (4). An einem Punkt p, an dem kein Zusatzblock liegt, quotientieren wir E³ um alle vollen reinen Pfadräume an q≠p sowie die kanonischen Zusatzpfade der anderen Punkte. Diese Überhülle enthält die dortigen wirklichen Pfade: Änderungen eines Zusatzpfades am anderen Punkt sind in dessen voller reiner Hülle enthalten, wie §4 zeigt. Am betrachteten gewöhnlichen Punkt bleibt eine Auswahl der drei reinen Farbräume U_{p,c}. Es genügt zunächst, sämtliche möglichen Projektionen dieser Räume mit Dimensionssumme höchstens d_p=dim W_p* zu erlauben. Die zugelassene Überhülle kann größer als der wahre Paarraum sein.

Für jede Auswahl prüft die Rechnung den gemeinsamen ξ-Wert aus (5) in diesem Quotienten:
- ξ=0 muss null werden;
- alle verwendeten ξ=1-Pfade müssen **denselben** Quotientenrest haben.

Wir speichern für jede Wahl und jeden Rest die vollständige **Menge der zugelassenen Ω-Kandidaten**, falls ihre Normalentafel Rang mindestens l+1 besitzt. Nur das Rangmaximum zu merken wäre zu schwach. Nun schneiden wir die Kandidatenmengen aller gewöhnlichen Punkte miteinander. Nach jeder Schnittbildung muss rank [N|ξ]≥l+1 bleiben. Eine Teilmenge kann innerhalb eines Schrittes zugunsten einer Obermenge verworfen werden. Es ist nicht erforderlich, an verschiedenen Punkten dieselbe lokale Wahl zu treffen, wohl aber müssen **dieselben Ω-Produkte** in sämtlichen Wahlmöglichkeiten zulässig sein.

Für den 22-Paar-Rand wird in demselben lokalen Programm zusätzlich an den Dreierpunkten quotientiert, wobei die eigenen kanonischen Dreierpfade und die möglichen reinen Verschiebungen nach (8) berücksichtigt werden. Diese lokale Rechnung erlaubt dabei noch die Verschiebung der unsichtbaren gemeinsamen Fano-Labels von Punkt zu Punkt getrennt. Das ist eine Überapproximation, keine gemeinsame globale Hebung.

**Nachgerechnet (zweiter Ansatz, `all.cpp`):**

| Rand | 61 Schlüssel zuvor | Schlüssel nach gemeinsamem Kandidatenschnitt |
|---|---:|---:|
| 23 Paare, ein Dreier, ein Einzelblock | 61 | **0** |
| 22 Paare, zwei Dreier | 61 | 48 |

Bei 23 Paaren genügt die Rechnung an den gewöhnlichen Punkten; es wird kein Ausschluss durch eine unzulässige Wahl am Dreierpunkt oder Einzelpunkt erzwungen. Damit ist dieser Rand entfernt. Beim 22-Paar-Rand entsprechen die 48 Schlüssel genau der dritten Bahn von §2.1; ihr Normalenrang ist 17. Es genügt aber nicht, das Ergebnis pro Punkt zu betrachten: beim gleichen Modell geben die getrennten Punktquotienten tatsächlich gemeinsame Kandidatenmengen von Rang 18.

## 6. Exakter 22-Paarpreis und gemeinsamer Fano-Label-Lift

### 6.1 Exakte lokale Auswahl (dritter Ansatz, erster Teil)

Wir gehen bei 22 Paaren über die tatsächlichen binären Teilräume U_{p,c} von W_p*. Die drei Graphräume müssen direkt stehen. Wir halten ihre örtliche Paarzahl exakt; die zwei Dreier-t müssen zusammen mit den Graphpaar-Richtungen lokal unabhängig sein. Für jeden Dreier gehen wir alle Verschiebungen (8) durch. Der lokale Zustand enthält das tatsächlich erzeugte Farb-/Blockbild, Paarzahl und den Schnitt label(T_p)∩I.

In der Kandidatenmengenrechnung werden jetzt zusätzlich die Paarzahlen addiert und die gemeinsamen I-Schnitte geschnitten. Am Ende sind, wie (6) verlangt, Paarzahl 22 und nur das Null-Label im gemeinsamen Schnitt zugelassen. Dominanz einer Obermenge ist nur bei gleicher Paarzahl und kleinerer I-Schnittmenge erlaubt. Der Prüfer speichert die zwei verbliebenen Kandidatenmengen für die dritte Bahn, bevor er zur globalen Hebung übergeht.

**Nachgerechnet (`global.cpp`, Zwischenstufe):** Die ersten beiden Bahnen fallen bereits vor dem exakten gemeinsamen Labellift. In der dritten bleibt genau eine Koset-/Normalengruppenwahl mit zwei Kandidatenmengen nach dem Paarpreis. Die 24 τ-Richtungen und der exakte 44-Paarprodukte-Preis allein würden diese Lage noch zulassen.

### 6.2 Was der örtliche Quotient verliert

Für das verbleibende Modell sei

    P_p = (p⊗W_p*)³ + ⟨kanonische Dreierpfade am Punkt p⟩
    P   = Σ_p P_p.

In der verbleibenden Kosetwahl haben die vier Dreierpfade unabhängig modulo (B*)³ Rang vier. Somit dim P=72+4=76. Die Summeabbildung ⊕_p P_p→P besitzt nur den folgenden Kern: Für jedes c wähle ein Label i_c∈I=⋂_p L_p und addiere in jedem der sieben Punkte dieselbe reine Richtung p⊗p⊗i_c im Kanal c. Dies summiert sich zu null durch die Fano-Quadrikrelation. Umgekehrt, in jeder Kernrelation verschwinden zuerst die vier voneinander unabhängigen Nichtpaar-Kosets; übrig bleiben die drei reinen Fano-Relationen. Nach (3) sind genau die angegebenen Diagonalverschiebungen möglich.

Das verlorene Datum ist also **ein einziges Element von I³ für jeden zu hebenden Pfad**, nicht sieben unabhängig wählbare Elemente. In den Modellen ist dim I=1 oder 2, somit gibt es höchstens 64 solche Verschiebungen.

### 6.3 Exakte Prüfung eines gemeinsamen Satzes Ω-Kandidaten

Wir wählen den Referenzpfad P_ref aus der gemeinsamen Normalengruppe. Für jeden Kandidaten t berechnen wir x_t=π(P_t)+ξ_t π(P_ref). Falls x_t∉P, wird er entfernt. Sonst liefert binäre Gaußelimination eine bestimmte Zerlegung

    x_t = Σ_p x_{t,p},       x_{t,p}∈P_p.

Nach §6.2 unterscheiden sich sämtliche Zerlegungen genau durch ein gemeinsames I³-Element. Für ein örtlich wirklich gewähltes V_p (Graphpaar-Farbräume und seine Dreierpfade) sei

    M_{t,p}(V_p) = {i∈I³ : x_{t,p}+p⊗p⊗i ∈ V_p}.

Die notwendige und in Bezug auf das **Pfadbild** exakte Hebung lautet

    x_t ∈ Σ_p V_p    ⇔    ⋂_p M_{t,p}(V_p) ≠ ∅.               (9)

Die Äquivalenz folgt aus der vorstehend beschriebenen vollständigen Kernmenge. Jede erlaubte Verschiebungsmenge wird als Bitmaske mit höchstens 64 Bits gespeichert. Für eine gemeinsame Auswahl der V_p bleibt ein Kandidat t genau dann zugelassen, wenn seine Bitmaske nach Schnitt über sämtliche Punkte nicht leer wird. Für jeden Zwischenstand muss der gemeinsame Normalenrang l+1 noch erreichbar sein. Kosten und I-Schnitt aus (6) werden simultan gehalten.

Damit ist es **nicht** mehr möglich, ein Ω-Produkt an Punkt p über eine andere gemeinsame Fano-Verschiebung zu heben als an Punkt q. Die echte Auswahl von 44 Paarprodukten wird über die direkten U_{p,c} mit Dimensionssumme 22 gehalten; ihre 22 reinen τ-Richtungen und die zwei Dreier-t bilden zusammen B*. Die lokale graphpaarweise Faktorrealisierung folgt aus FA H2 bzw. aus den zwei expliziten inneren Faktoren eines reinen Pfads. Für die Schlussrechnung brauchen wir nur eine notwendige Bedingung: Wenn (9) bei verlangtem Normalenrang schon scheitert, erübrigen sich Auswahl von genau 19 Ω-Produkten und deren abschließende Ausgabenhebung. Ein Positivergebnis wäre noch kein 69er.

## 7. Vollständiger Lauf des gemeinsamen Lifts

**Nachgerechnet (`global.cpp`, dritter Ansatz, zweiter Teil):** Die Suche läuft für alle drei Bahnvertreter. Die 24 Zielrichtungen, der volle reine 96er-Produktspann, die 72 reinen Pfaddimensionen, die Normalen-/Alt-Ränge, die wirklichen Dreiersummen und die vollständige Kerndimension der letzten Summeabbildung werden durch Assertions geprüft.

Für die einzige nach §6.1 verbliebene Lage werden alle örtlichen direkten Farbräume und Dreier-Verschiebungen erzeugt. Die Zerlegung in P_p wird mit einem 128-bit-Begleitvektor der Generatoren durchgeführt. Da dim P=76 und dim ker=3 dim I, ist die Diagonalverschiebungsliste vollständig; diese Rangidentität wird erneut gerechnet. Aus einer festen örtlichen Wahl werden alle lokalen Pfadwerte erzeugt, nicht nur deren Basis. Zur schnelleren Bildung von M_{t,p} wird jeder örtliche Wert nach seiner kleinsten Vertreterklasse modulo I³ und dem Verschiebungsindex kodiert. Addition von Verschiebungen entspricht bitweisem XOR der drei binären Indizes.

Die rekursive Auswahl hält denselben Ω-Kandidatenbestand, mit je einer Verschiebungsmaske pro Kandidat. Sie streicht einen Zweig nur, wenn der Normalenrang sinkt, die Paarzahl 22 mit den verbleibenden lokalen Mindest-/Höchstkosten nicht erreichbar ist oder am Ende der gemeinsame I-Schnitt nicht null ist. Ein identischer rekursiver Zustand (Punktindex, Paarzahl, I-Schnitt, sämtliche Kandidaten-Verschiebungsmasken) wird nicht erneut bearbeitet. Die Punkte werden lediglich nach der Anzahl ihrer Wahlmöglichkeiten sortiert.

| Zählgröße im vollständigen Bahnlauf | Wert |
|---|---:|
| Bahnvertreter | 3 |
| nach exaktem lokalen Paarpreis nichtleere Koset-/Normalengruppen | 1 |
| örtliche Wahlmöglichkeiten dieses globalen Schritts, Summe über Punkte | 119521 |
| getestete Referenzpfade (über beide Kandidatenmengen; Wiederholung möglich) | 56 |
| von der örtlichen Ranganforderung zugelassene Wahlmasken, Summe über Referenzen/Punkte | 88704 |
| rekursive Aufrufe des gemeinsamen Verschiebungstests | 5432 |
| globale Modelle mit rank [N|ξ]≥18, Paarzahl 22 und unabhängigen τ-Richtungen | **0** |

**Nachgerechnet, gezielte Negativkontrolle:** Derselbe globale Lauf mit `--control` ersetzt jede nichtleere örtliche Verschiebungsmaske durch die volle Maske. Er hält also die Kandidatenmengen, den genauen Paarpreis, die I-Schnitte und die Normalenrangtests fest, lässt aber die gemeinsame Labelverschiebung aus (9) zwischen den Punkten frei. Dann überlebt der dritte Vertreter wieder (777 rekursive Aufrufe bis zum ersten Treffer). Damit ist überprüft, dass der neue Ausschluss tatsächlich an der gemeinsamen Verschiebung liegt und nicht an einem versehentlich engeren Basis- oder Rangfilter.

Das letzte Register ist leer. Ein normalenspannender gemeinsamer Ω-Satz mit exakt gewählten 22 Paaren und zwei Dreiern existiert unter diesen Eingängen nicht. Damit fällt der 22-Paar-Rand. Der Schluss benötigt nicht, den Normalenrang von 18 auf 17 zu senken: die Rang-18-Modelle waren schon im früheren gemeinsamen Block-/Normalentest entfernt worden.

## 8. Schluss und Grenze

| Graphpaarzahl | Dreier / Einzel | Ergebnis |
|---:|---|---|
| 24 | 0 / 2 | ausgeschlossen, übernommen aus R §4 |
| 23 | 1 / 1 | ausgeschlossen, §§3–5 |
| 22 | 2 / 0 | ausgeschlossen, §§6–7 |

Damit sind alle Blockzahlen von (d_Ω,q_Ω,u)=(2,1,1) erfasst. Der Fall ist unter den übernommenen Eingängen der 14.8-Kette ausgeschlossen. Von den zehn Rang-drei-Hilfstupeln bleiben neun. Keine Aussage über die verbleibenden (2,1,2),(2,1,3), (1,2,u) oder (2,2,u) wird hier als Eingang oder Ergebnis ausgegeben.

**Vermutet (für einen späteren Auftrag, nicht hier gerechnet):** Die genaue Punktverklebung ist ein eigenes Werkzeug für weitere Tupel, sofern sich ein ähnlich kleiner gemeinsamer H-Koeffizientenraum und eine gemeinsame Normalendecodierung mit berechenbarem Outputrelationsraum herstellen lassen. Bei u>1 ist die konstante einzelne ξ-Referenz nicht automatisch verfügbar; die globale Bedingung wäre dann ein System gekoppelter Referenzpfade statt (5). Der Beleg dieser Übertragung fehlt.

## 9. Programme, Ausgaben und Belegart

- `search.py`, `check.cpp`: übernommen **unverändert** aus dem vorherigen Repo-Bericht R; erneut ausgeführt. Erzeugung der 6478 Modelle und universeller Brent-Test, Ausgabe 2477 Tafeln.
- `count.py`: unabhängige direkte Python-Rangkontrolle von Alt, B* und I, mit denselben Registerdaten.
- `reduce.py`, `orbits.py`: neue exakte Schlüssel und Orbitaufzählung. Alle 2477 / 61 Eingänge werden erfasst; keine Zufallsauswahl.
- `blocks.cpp`: echte lokale Dreiersummen und Zusatzkosets, gelockerter erster Normalen-/Brent-Test für alle 2477 Modelle.
- `all.cpp`: gemeinsame punktweise Farb-/Blockauswahl und Schnitt der Ω-Kandidatenmengen. Es hält die Punktzuordnung, prüft den Spezialfarbrang, und verwendet die 61 Schlüssel. Erst hier fällt der 23-Paar-Rand.
- `global.cpp`: exakter Paarpreis, direkter örtlicher Graphspann, Dreier-t, gemeinsamer I-Schnitt sowie alle Referenzpfade und deren gemeinsame Labelverschiebungen. Es nutzt die drei vollständig bestimmten Bahnvertreter. Mit `--control` wird ausschließlich die gemeinsame Verschiebungsbedingung abgeschaltet; der dritte Vertreter bleibt dann erhalten. Optional kann `--full` im erzeugten Arbeitsregister alle 61 Schlüssel statt der drei Bahnvertreter rechnen.
- `ref.txt`: vollständige deterministische Ausgabe; `run.sh` setzt PYTHONSAFEPATH=1, verwendet Python-Standardbibliothek und C++17 (GCC/Clang, 128-bit-Ganzzahl als Begleitvektor), arbeitet in einem temporären Verzeichnis und vergleicht zeichengenau gegen die Referenz. POSIX-sh, keine Bash-Optionen.

Keine Repo-Änderung; keine Lean-Ausführung; keine Subagenten. Die Zählungen in §§2,3.3,5,6.1,7 sind nachgerechnet.

**Reproduktion geprüft:** Vollständiger Lauf der gelieferten Fassung mit `PYTHONSAFEPATH=1 sh run.sh`, Rückgabecode 0, Referenzvergleich zeichengleich, 118,1 Sekunden einschließlich sämtlicher Übersetzungen, unabhängiger Rangkontrolle und der Verschiebungs-Negativkontrolle. Die zusätzliche optionale Wiederholung des letzten globalen Tests für alle 61 Schlüssel ohne die letzte Bahnreduktion wurde nicht bis zum Ende geführt; sie wird für den Schluss nicht verwendet. Die Standardprüfung erfasst diese Schlüssel über die expliziten Basiswechsel aus §2.1.
