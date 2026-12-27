Außerhalb der Stufen, ungeprüft, kein Status.

# m=15, Profil 15.10, k_H=14: gemeinsamer Rohquotient der sieben R3h-Zeilen

Dot (ChatGPT), 27.12.2026. **Lesestand (übernommen):** [9064d15b0629782c00cc10bb3cbb9301b9776aef](https://github.com/Justus42/matmul-rank-n2m/commit/9064d15b0629782c00cc10bb3cbb9301b9776aef). Die Commit-Historie für die Auftragsdatei enthält genau diesen Commit; am ersten Elterncommit 12be8b08c711b13bbc7da1ce5084dbbd054ed3e1 fehlt die Datei (HTTP 404). Nur gelesen; kein Lean. Keine Qm-Zeile und kein anderes Profil bearbeitet.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Gemeinsames Merkmal aus dem **ganzen polynomialen ξ** und dem rohen Y-Quotienten; Rang höchstens u | hergeleitet, §2 | linearer Sechserraum, auch gemischt |
| Gemeinsame Punktbudgets der Y-Fehler, Summe höchstens ε; zwei Rangtests am selben Quotienten | hergeleitet/nachgerechnet, §§3–4 | alle vier D=3-Zeilen sowie linearer Sechserraum in D=4 |
| Nr. 13 und 19 auf **dieselbe einzige T-Tafel (81,1024,16544)** verkleinert | nachgerechnet, §4 | B=26, m'=15 |
| Bei D=4: j(ℒ) = j_N(ℒ/Q_R); falls j≥2, rationaler Rang eins; quadratisches bzw. lineares Normalmodell | hergeleitet, §5 | alle drei D=4-Zeilen |
| Für h=6: lineares Büschel oder rein quadratische Rohfamilie | hergeleitet, §5 | unabhängig davon, ob ℒ=U |
| Nr. 14,20,23: erstes gemeinsames Register für den linearen Sechserraum; mehrkanaliger Rest ausdrücklich nicht erfasst | nachgerechnet, §6 | D=4 |
| Keine der sieben ganzen Zeilen ausgeschlossen; genaue Restregister und Hängestelle unten | hergeleitet/nachgerechnet | unter (IH₁₅) und den übernommenen Eingängen |

## 0. Eingänge und Beleggrenze (übernommen)

Pfade relativ zu erkundung/. Die Berechnungen setzen die folgenden älteren Schritte voraus; ich behaupte keine vollständige Gegenlesung der m=15-Kette.

- char2-allgemein/auftrag-chatgpt-m15-r3h.md; antigravity-m15-lagebild.md §1.2 Tafel B (nicht gegengelesen), ausschließlich Nr. 11,13,17,19,14,20,23.
- char2-allgemein/chatgpt-m15-theta.md §§0–2,5.1 und chatgpt-m15-theta/rows.json; chatgpt-m15-theta-zwei.md §§1–4; chatgpt-m15-theta-drei.md §§0–3,7–9 und die zugehörigen Eingangsregister ref/rank{14,15}/mixed{1,2}-rest.txt, product-rest.txt (nicht gegengelesen).
- char2-allgemein/chatgpt-bueschel-14-7.md §2 (rohe ξ-Relation, Normalendecodierung), opus-gegenlesung-bueschel-14-7.md laut Vorberichten; chatgpt-m15-u-vier.md §2.1 (Quotientenbilanz R4) und antigravity-m15-lagebild.md §4.3. Den reinen R4-Schluss hier nicht unverändert benutzt.
- moonshots/3213-fanokern/gegenlesung-paarzahl.md §§3.4,4 (Punktzerlegung und D₄-Blöcke) und a10-a12/fable-beweisarchitektur.md §3 (Lemma S). (IH₁₅) wie im Dreierbericht; insbesondere R₂(12)≥60, R₂(14)≥70 nur als Induktionshypothese, niemals R₂(15).
- char2-allgemein/chatgpt-14-3-h4-sym.md §§2–3 (nicht gegengelesen), nur Methodentransfer: gemeinsame Quotientenbedingung statt unabhängiger Schnittwahlen.

**Übernommen mit ausdrücklicher Beleggrenze:** die Vollständigkeit des Sechserraum-Registers aus dem Dreierbericht §3.1 und dessen (4), B*≥B bei m'=15, B*≥B−1 bei m'=14. Die zweite Ungleichung benutzt dort den Projektionspreis f₁≤1. Bei einer Gegenlesung verdient gerade ihre Begründung Aufmerksamkeit: Lemma S beschränkt den *rohen Pfadraum* V, nicht beliebige τ-Zielvektoren. Für Dreierblockrichtungen ist ein verlusterhaltender Anschluss zu prüfen. Ich habe (4) hier als vorgegebenen Registereingang behandelt, nicht neu hergeleitet. Fiele (4) in dieser Form weg, müsste insbesondere das m'=14-Register verbreitert werden. Im **neuen** Summenpreis in §3.3 verwende ich bei m'=14 deshalb vorsichtshalber den Verlust drei, nicht eins. Auch die neuen Rechnungen sind keine externe Gegenlesung der früheren Eingänge.

**Nachgerechnet:** Lesestand- und Eingangsprüfsummen in ref/source-sha256.txt. Im ZIP liegen nur die verwendeten Zahlenregister, eigene Programme und Referenzen, keine fremden Berichte.

## 1. Gemeinsames Modell (übernommen)

m=15, r=74, d=2, k_H=14, dim H=5, L=27, dim J=15, dim S=29, dim C=47. In dieser Reihenfolge werden die sieben Zeilen gelesen:

| Nr. | (u,dΩ,q) | D | ℓ₀ | B | ε |
|---:|---|---:|---:|---:|---:|
| 11 | (1,1,2) |3|2|25|4|
| 13 | (1,2,1) |3|2|26|2|
| 17 | (2,1,2) |3|1|25|3|
| 19 | (2,2,1) |3|1|26|1|
| 14 | (1,2,2) |4|3|25|3|
| 20 | (2,2,2) |4|2|25|2|
| 23 | (3,2,2) |4|1|25|1|

**Nachgerechnet:** module.py liest die sieben Zeilen des 51er-Registers, prüft D=dΩ+q, ℓ₀=D−u, B=27−q, y=2B+ε=58−u−D. Andere Zeilen gehen nicht in die Versuche ein.

Schreibweise wie im Dreierbericht: z=(z₀,z₁) innerer Polynomparameter, v generische Farbe; ℓ_t(z)=A_t z, ρ_t(z)=B_tᵀJ₂ z. K ist der binäre Ausgabekern, U_r=K∩F₂^Ω, dim U_r=u. Auf Y gilt ℓ_t=κ_t p_t mit binärem Fano-Punkt p_t. W_G=ℓ×Gρ. Für D=3,u≤2 erzwingt der Frobeniusquotient j(ℒ)≤1, j(U)=0, daher K₀=0 und dim K₁=1. Das bewegliche H ist H₀+⟨G₀+vG₁⟩ in der affinen Karte z₀=1, c=dim H₀=4, h=6. W_{G₀}=z₁T(z), W_{G₁}=z₀T(z) für einen gemeinsamen binären linearen Rohvektor T(z) (hier nicht mit dem Relationenregister T verwechseln).

Die sechs Hüllengeneratoren geben E:X→A⊗F₂⁶ mit Bild X′ vom Rang m'∈{14,15}, Relationenraum **Tafel T** = (X′)^⊥. Tafel-Einträge werden wie im alten Programm als 18-Bit-Zeilen (6 Labels pro Außenkoordinate) geschrieben. Für die verwendete lineare Familie ist H₀ durch Labels 0,…,3, G₀ durch Label 4 und G₁ durch Label 5 gegeben. Im Bild X′ sind die vollständigen reinen Potentialräume L_p={η:p⊗η∈X′}, P*=Σ_p p²⊗L_p. Der alte Wert B* ist dim P*. Aus (4) des Vorberichts folgt B*≥24 bzw.25 für B=25 und m'=14 bzw.15; für B=26 ist die Eingangsrechnung bereits auf m'=15 reduziert.

**Hergeleitet:** Der wörtliche H4-Transporterquotient aus der Viererlabel-Familie und ihrer festen Defektlinie existiert hier nicht: weder ein entsprechendes Indexcode-Register noch die η/ζ-Slotbildung ist gegeben. Der gemeinsame *Rohquotient* lässt sich jedoch ohne diese Daten konstruieren.

## 2. Ansatz I: ein gemeinsames polynomiales Merkmal

### 2.1 Ganzes ξ statt zweier Spezialfarben (hergeleitet)

In der affinen Karte z₀=1 sei T(v) zunächst die 3×a-Kontraktionsmatrix der binären Tafel, a=18−m', mit Einträgen t_{i,5}+v t_{i,4}. Ihr generischer Kern hat Dimension eins (die einzige H-Zeilenrelation). Wähle eine nichtverschwindende Cofaktorliste einer (a−1)×a-Zeilenwahl und entferne den gemeinsamen polynomialen ggT. Die primitive Relation R(v) hat Grad ≤a−1≤3. Die übrigen Zeilen müssen sie ebenfalls annihilieren. Fälle ohne die geforderte generische Relationsgerade sind im linearen Modell unzulässig.

Für einen festen erlaubten Rechtsfaktor b=(ρ₀,ρ₁) und linken Faktor a=(a₀,a₁) vom Rang zwei berechne ξ(v) wie im rohen Relationslift des 14.7-Berichts §2.1: wähle eine nichtnullige Koordinate ℓ_i(v) und bilde

    η_g = (G_g ρ(v))_i / ℓ_i(v),
    g = Σ_g R_g(v) η_g,
    ξ = a₁·g.

Auf Y ist ξ=0. Die durch Δ(v)=v(1+v) multiplizierte ξ ist polynomial vom Grad höchstens sechs: ℓ_i ist 1, v oder 1+v, also teilt sie Δ. Die Koeffizientenzeilen der Stellenwerte dieses Polynoms liegen alle in U_r, da U_r binär und die rohe ξ-Relation eine Identität über F₂(v) ist. Eine gemeinsame rationale Skalierung ändert daran nichts.

Für jeden festen linken Faktor ist das Merkmal linear im rechten Faktor. Der Prüfer berechnet sämtliche erreichbaren Werte aus dem lokalen linearen Rechtsraum (Basiselimination); räumliche Teilmengen werden aus höchstens u unabhängigen tatsächlich erreichbaren Werten erzeugt. Die alten F₄/F₈-Masken werden als **Projektionen** beibehalten, nicht gleich den neuen Polynomvektoren gesetzt; die Umrechnung benutzt denselben ersten Nichtnull-Relationsvektor wie mixed.cpp. Bei u=3 wird hingegen aus dem vollen Tafelregister product-rest.txt gestartet, nicht aus u=2. Die Rang-drei-Bedingung an den Spezialfarben ist dabei ein übernommener Eingangsfilter; eine Lockerung an einer weiteren Farbe ist unschädlich.

### 2.2 Der gemeinsame Y-Quotient (hergeleitet)

Für jedes p setze auf Y

    w_t = p × G₀ ρ_{t,1} = p × G₁ ρ_{t,0}.

Die beiden Gleichheiten folgen durch Kürzen des κ-Faktors in W_{G₀}=z₁T, W_{G₁}=z₀T: p×G₀ρ₀=p×G₁ρ₁=0. Damit T_t(z)=κ_t(z)w_t, w_t∈p^⊥. Die normierte Auswertung T(v) liegt in einer äußeren Syzygie auf ℒ. Ihre drei Komponenten auf Y haben Rang höchstens ℓ₀=dim(ℒ/U). Das Zurücknehmen der gemeinsamen Spaltenskalierung und κ(v) ändert den Zeilenrang nicht. Also gibt es einen **binären gemeinsamen Raum W≤F₂³, dim W≤ℓ₀**, der sämtliche w_t auf Y enthält. Er muss nicht alle möglichen lokalen w enthalten.

Die rohe symmetrische Auswertung eines Produktes sei

    E(a,b) = (a₀⊗ρ₀, a₀⊗ρ₁+a₁⊗ρ₀, a₁⊗ρ₁).

Ihr Kern im gesamten Produktraum ist der Brent-Zielraum Z=τ(A⊗X′); dim Z=3m'. Jede ihrer Stellenzeilen liegt in K (Brent), auch nach der rechten Projektion. Für eine gemeinsame Wahl W oder der lokalen Räume W_p≤W∩p^⊥ erzeuge Y_max aus allen passenden Y-Produkten, E_Y^max=E(Y_max). Die **eine** Signatur eines Ω-Produktes sei

    σ_t = ( E(a_t,b_t) mod E_Y^max, Koeffizienten(Δ ξ_t) ).

Sämtliche Koordinatenzeilen von σ gehören zu U_r: sie gehören zu K und verschwinden auf Y. Folglich

    dim ⟨σ_t:t∈Ω⟩ ≤ u.                                  (KS-Y)

Dieser Schritt ist unabhängig von einer direkten Punktzerlegung C_Y=S_Y. Er ist der gesuchte übertragbare Teil des gemeinsamen Transportergedankens: die Quotientenkomponente und der Frobeniusvektor dürfen nicht unabhängig pro Typ gewählt werden.

Für jede Kandidatenmarkierung S des gemeinsamen Polynommerkmals wird eine gemeinsame Signaturhülle durch höchstens u unabhängige erreichbare σ erzeugt. Die lokalen Rechtsräume werden linear nach σ zerlegt. Der Prüfer hält den gesamten Nullraum jedes linken Typs sowie je Signatur die affinen Vertreter; innerhalb derselben Signatur sind Differenzen zulässig. Keine Suche nach einer Faktorliste.

Bei einer Zieldekodierung liegt die Summe der Ω-Signaturen bei null, da sie mittels eines Ausgabefunktionals kontrahiert wird. Darum muss der gesamte Zielraum in der Summe des Y-Oberraums und des σ-null-Spanns der erlaubten Ω-Produkte liegen. In test.cpp und coupled.cpp wird dies zunächst über die volle Polynom-ξ-Komponente geprüft; die rohe Signaturkomponente verschwindet bereits auf einem Ziel minus Y. Die vollständige erweiterte Produkthülle (mit Signaturkoordinaten, Zielkoordinaten dort null) wird in budget.cpp, general.cpp gehalten. Die affine Nullraumelimination ist exakt; eine Oberraum-positive Markierung wird nicht als Verfahren ausgegeben.

## 3. Ansatz II: Y-Blöcke und dieselbe Signatur

### 3.1 Punktbudget (hergeleitet)

Übernommen aus der gegengelesenen Paarzahl §4: an jedem Punkt zerlegt ein binärer Farbblockwechsel in Graphpaare, gerade Dreier und Einzelblöcke. Der Wechsel innerhalb gleicher Linksmatrizen ist zulässig für alle linearen Rohgleichungen. Auf einem Graphpaar mit κ≠κ' sind die Rohpfade κρ und κ'ρ' gleich, also ρ=κ' y, ρ'=κ y. Aus p×G₀ρ=z₁ w und der entsprechenden zweiten Stelle folgt w=0 für beide (mindestens eine der beiden Linearformen ist nicht z₁). Beim geraden Dreier mit κ=z₀,z₁,z₀+z₁ gilt die Summe der drei Rohpfade null. Äquivalent für die rechten Koeffizienten (a,b),(c,d),(a,d) ist b+c=a+d. Anwendung von p×G₀,p×G₁ zeigt, dass die drei w-Werte gleich sind. Ein Einzelblock hat nur einen Wert.

Folglich gilt für die **tatsächlichen** lokalen Fehlerräume W_p=⟨w_t : t∈Y_p⟩:

    W_p≤W∩p^⊥,   Σ_p dim W_p≤ T_b+S_b=ε.                (PB)

Alle sieben lokalen Räume werden im selben Zweig erzeugt. Ein Punkt mit W_p=0 erhält keine fremden Fehlerwerte. Bei ℓ₀=3 wird W=F₂³ benutzt, sodass auch alle kleineren Räume erfasst sind. Die Aufzählung aller Unterräume von W∩p^⊥ ist vollständig: null, die enthaltenen Geraden, ggf. die ganze Ebene. Die tatsächliche gemeinsame Wp-Wahl bleibt bei sämtlichen weiteren Filtern erhalten.

### 3.2 Zielbudget (hergeleitet)

Der Graphpaarspann liegt im vollen reinen Y-Raum (w=0). Die drei Produkte eines Dreierblocks haben eine Summe in τ(P*) (übernommene reine Blockrichtung). Diese liegt ebenfalls im maximalen w=0-Raum: für p⊗η mit η∈L_p liefern zwei reine Produkte in unterschiedlichen inneren Richtungen das entsprechende τ. Ein Dreierblock liefert daher modulo dem maximalen w=0-Produktraum höchstens zwei zusätzliche Dimensionen, ein Einzelblock höchstens eine. Sei g der Zuwachs des Zielrangs beim Hinzufügen von Z zum Spann aus den erlaubten Ω-Produkten und dem vollen w=0-Raum (mit gemeinsamen polynomialen ξ-Koordinaten). Dann gilt notwendig

    g≤2T_b+S_b≤2ε.

Dies ist eine Oberraumgrenze, auch wenn m'=14. Sie wird mit dem späteren Punktbudget gekoppelt.

### 3.3 Summenpreis mit gemischtem Y (hergeleitet)

Sei O₀ der erlaubte Ω-Oberraum nach vollständiger σ-null-Bedingung. Sei E₀=E(O₀), Z₀=Z∩O₀. Schreibe E_Y,E_pair für den wirklichen Auswertungsraum aller Y bzw. der Graphpaare. Aus Z⊆Y+O₀ folgt durch Dimensionszählung im Quotienten nach Z

    dim Z≤dim((Z∩Y)+Z₀)+dim(E_Y∩E₀).

Denn die Abbildung von (Y+O₀)∩Z nach E_Y∩E₀, welche einen Zielvektor über seine Y-Komponente auswertet, ist nur modulo E(Y∩O₀) wohldefiniert. Ihr Kern nach diesem Quotienten ist (Y∩Z)+(O₀∩Z), und der Bildrang ist höchstens dim(E_Y∩E₀). Das Programm verwendet den **vollen** Y_max∩Z für die erste Dimension, nicht bloß den reinen τ-Raum. Bei dΩ<d oder nach Projektion darf man diesen mit P* nicht gleichsetzen.

Im rohen 3-Koeffizientenbild setze Σ(x₀,x₁,x₂)=x₁, also Auswertung auf den mittleren Koeffizienten. Für einen reinen Graphpaarpfad ist dieser genau dessen τ-Blockrichtung: die drei möglichen Polynome z₀z₁,z₀(z₀+z₁),z₁(z₀+z₁) haben sämtlich mittleren Koeffizienten eins. Die Graphpaarrichtungen sind im ursprünglichen Raum unabhängig (übernommen). Σ ist daher auf E_pair bei m'=15 injektiv. Bei m'=14 ist sein neuer Kern höchstens dreidimensional: Projektion des rechten Raumes modulo einer Linie kann höchstens drei Dimensionen in A⊗X verlieren. Das benutzt nicht f₁ für reine τ-Vektoren.

Sei P₃ der maximale rohe Auswertungsraum aus w=0-Produkten. Dann E_pair⊆P₃. Die nicht zu Graphpaaren gehörenden Y-Pfade tragen höchstens 2T_b+S_b weitere Dimensionen in E_Y. Also der neue, konservative Preis

    D_max + dim Σ(E₀∩P₃) + 2ε + 3·[m'=14] ≥ 3m',
    D_max = dim((Z∩Y_max)+Z₀).                           (RP-Y)

Die reine R4-Form des Vorberichts hätte hier unzulässig die Injektivität von Σ auf sämtlichen Y-Pfaden verlangt. RP-Y ist schwächer, aber ohne diese falsche Annahme. Der Prüfer errechnet alle Schnittkerne durch Binärelimination, nicht durch eine Summe von Einzelrängen.

### 3.4 Generischer Pfadrang (hergeleitet, nachgerechnet)

Bei jedem gewählten W_p wird zudem die gesamte zulässige Y-Rechtshülle in p⊗ρ(v) ausgewertet. Globale Ranguntergrenze 29−u, Summe der lokalen Ränge 31−u−dΩ (übernommen aus theta §5.1 und Paarzahl §3.4). Bei m'=14 sind die Verluste höchstens drei global und höchstens sieben in der Summe, da rechts durch eine Linie projiziert wird. Die Rechnung ist exakt über F_(2^64) mit v als Restklasse von x modulo x⁶⁴+x⁴+x³+x+1. Jeder Minor der ursprünglichen linearen Polynommatrix hat Grad ≤54<64; Spezialisierung kann also keinen Nichtnullminor töten. Rabins Kriterium für diese Irreduzibilität wird separat nachgerechnet. Kein numerischer Schwellenwert.

## 4. Vier gemischte D=3-Zeilen (nachgerechnet)

| Nr. | m'14, B*=24 (T / Mark.) | m'15, B*=25 (T / Mark.) | m'15, B*=26 (T / Mark.) |
|---:|---:|---:|---:|
| 11 | 61 / 2122 | 78 / 1896 | 1 / 108 |
| 13 | — | — | 1 / 6 |
| 17 | 1 / 8 | 40 / 112 | 1 / 16 |
| 19 | — | — | 1 / 4 |

Die Datei pro Zeile enthält B*, ℓ₀, W, den Zielzuwachs g, den vollständigen Polynom-S-Raum, die bitkodierte Tafel T und die sieben lokalen W_p als Punktmasken. Positive Markierungen sind Oberraumtests; mehrere Markierungen können dasselbe T-Modell betreffen.

Bei B*=26 liegen die verbleibenden T-Modelle der beiden strafferen Zeilen auf derselben Tafel T=(81,1024,16544). In diesen Fällen ist das ganze nichtnullige primitive Frobeniusmerkmal konstant: Δξ hat binäre Polynommaske 6 (=z+z²). Das ersetzt die fünf bzw. 14 verschiedenen alten T-Tafeln. Nr. 11 geht insgesamt von 199 auf 140 T-Tafeln zurück; Nr. 17 von 251 auf 42. Nr. 13 und 19 behalten je eine T-Tafel.

**Dritter Ansatz, gesättigte lokale Hebung (hergeleitet):** Für diese Tafel ist I=⋂L_p eindimensional und Σ dim L_p=27. B=B*=26 unabhängige reine Blockrichtungen erzwingen genau an einem p eine reine Hyperebene L'_p<L_p, welche I nicht enthält; an allen anderen Punkten wird L_p ausgeschöpft. Sonst wäre die Fano-Summenrelation ein Widerspruch zur Unabhängigkeit der gewählten 26 Blockrichtungen.

In den sechs bzw. vier übrig gebliebenen Wp-Konfigurationen ist die Summe der w-Ränge gleich ε. Somit ist jeder der ε außergewöhnlichen Blöcke nichtrein und die w-Werte an jedem Punkt bilden eine Basis seiner Wp-Wahl. Sei der besondere Punkt der reine Hyperebene p. Die wirkliche lokale generische Y-Pfaddimension beträgt dort dim L'_p+dim Wp, während die volle Hülle dim L_p+dim Wp erreicht (die lokale Rechnung bescheinigt die benötigte Unabhängigkeit der Wp-Repräsentanten modulo L_p). Daher existiert ein Funktional f auf der lokalen generischen Rechtshülle, das die wirklichen Y-Pfade annulliert und auf I den Wert eins hat. Auf L_p ist es binär. Wähle lineare Polynombrepräsentanten r_w(v) für eine Basis von Wp; eine wirkliche Stelle mit demselben w unterscheidet sich um ein lineares Polynom mit Werten in L_p. Daher muss f(r_w(v)) ein binäres Polynom vom Grad ≤1 sein. Die Möglichkeiten werden vollständig enumeriert: p, die binäre reine Hyperebene, und je vier Polynomwerte pro w-Basisrichtung. Die so verkleinerte Y-Hülle wird in den **selben** gemeinsamen Rohquotienten eingesetzt.

**Nachgerechnet:** Nr. 13: 552 Hyperebenen-/Polynommarkierungen, alle bestehen weiterhin den gekoppelten Oberraumtest. Nr. 19: 272, ebenfalls alle. Beide Dateien sind im ZIP. Es ist nicht erforderlich, eine zusätzliche ζ-Korrektur als unabhängig anzunehmen. Der Test bleibt jedoch eine Lockerung, weil innerhalb der reinen Hyperebenen nicht die tatsächlich gemeinsam gewählte Farbzerlegung gehalten wird. Bei Nr. 19 zwingt g=2 und ε=1 einen geraden Dreier statt eines Einzelblocks. Das ist der kleinste konkrete Einstieg für die nächste Rechnung.

**Genaue Hängestelle:** Die wirklichen reinen Blöcke müssen in jedem L'_p auf die drei inneren Paarfarben verteilt werden; der einzige Dreier (Nr. 19) bzw. die beiden außergewöhnlichen Blöcke (Nr. 13) müssen mit denselben Ω-Repräsentanten und denselben binären Farbhüllen dekodieren. Ein universeller Produktraum kann diese gemeinsame Farbwahl nicht erzwingen. Genau dort braucht man die H4-artige globale Farbzuordnung, nicht noch eine unabhängige Spezialfarbenprobe.

## 5. Ansatz III für D=4: algebraische Normalform vor dem Register

### 5.1 Der Syzygienquotient ist an dieser Stelle exakt (hergeleitet)

Übernommen aus theta-drei §1: M torsionsfrei, Q_R∈U, N=M/PQ_R torsionsfrei, die homogenen Komponenten M₂=S und M₃=C stimmen bei d=2. L=ℒ dim4, B̄=L/FQ_R dim3. Dann ist der injektive Abstieg der linearen Syzygien aus (1) des Dreierberichts sogar surjektiv:

    j(L)=j_N(B̄).

Denn aus Σ_i l_i f̄_i=0 in N₃ folgt in M₃ Σ l_i f_i=lQ_R mit l∈P₁. Die zusätzliche Q_R-Komponente ergänzt die Syzygie auf L. Torsionsfreiheit beseitigt einen möglichen Kern der Abbildung. Das benutzt d=2 zwingend.

Sind mindestens zwei unabhängige lineare Syzygien vorhanden, hat B̄ rationalen Rang eins. Rationaler Rang drei hätte keine Syzygie; bei Rang zwei wäre der rationale Syzygienraum eine Gerade. Eine primitive polynomiale Relationsliste dieser Gerade hat Grad mindestens eins (keine konstante Relation auf drei unabhängigen Vektoren). Von Grad eins sind ihre polynomialen Multiplikatoren nur Skalare; bei höherem Grad gibt es keine. Also kann Rang zwei höchstens eine lineare Syzygie haben.

Für rationalen Rang eins schreibe f̄_i=f_i h̄, mit gleichgradigen teilerfremd gemachten Polynomen f_i, durch gemeinsame Nennerbeseitigung in einer rationalen Einbettung des torsionsfreien Moduls. Zwei unabhängige lineare Syzygienspalten sind rational unabhängig (sonst derselbe primitive Gerade-Schluss). Ihr Kreuzprodukt ist ein polynomialer Vielfaches der primitiven Liste, also deg f_i≤2. Grad null entfällt. Bei Grad eins sind die f_i eine Basis von P₁ und es gibt genau drei Koszulsyzygien. Bei Grad zwei ist das Kreuzprodukt der beiden linearen Syzygienspalten ein konstanter Nichtnullvielfaches der primitiven Liste. Deshalb sind beide modulo jedem irreduziblen Polynom unabhängig. Der Nenner-/Sättigungsschluss zeigt, dass sie den ganzen Syzygienmodul erzeugen; im linearen Grad gibt es dann genau zwei.

Somit genügen bei den Mehrkanalresten die beiden Normaltypen

| j(L) | Quotient L/FQ_R | Gestalt |
|---:|---|---|
| 2 | rationaler Rang eins | drei primitive quadratische Polynome, 2×3-Linearminoren |
| 3 | rationaler Rang eins | drei unabhängige lineare Polynome |

Für j=3 gilt der erste Teil der Herleitung aus theta-drei §8 unverändert: die Koszulsyzygien heben, ihre Q_R-Anteile können mit konstanten Korrekturen beseitigt werden; im freien Modul werden die Differenzen nach der Koszulidentität durch R und lj+F₀ korrigiert. Das ergibt L=F Q_R⊕hP₁ mit h∈J. Dieser Schritt braucht **nicht** L=U. Der nachfolgende rein binäre Träger-/Breite-eins-Schluss aus §8 braucht sie dagegen und wird nicht auf die gemischten Zeilen übertragen.

**Nachgerechnet, Gegenmodelle:** module.py benutzt M mit R=x₀h₀+x₁h₁+x₂h₂, lj=x₀x₁h₃ bei l=x₂. Die Gradstücke haben 29,47 Dimensionen und die 45 direkten Quadratkanäle sind vorhanden. Die Listen Q_R plus (x₀²h₄,x₀x₁h₄,x₁²h₄) bzw. Q_R plus (x₀²h₄,x₀x₁h₄,x₀x₂h₄) haben j=2 bzw.3. U₂=⟨Q_R,x₀²h₄⟩ hat j=0; für U₃ mit drittem Vektor x₀x₁h₄ ist j=1. Beim ersten Modell hat U₃ mit x₁²h₄ dagegen j=0. Es wäre also falsch, allein aus Q_R∈U und der torsionsfreien Präsentation j(L)≤1 zu folgern. Diese Modelle sind ausschließlich formale Gradmodule, keine Rohfaktorbeispiele. Für j=2 ist zudem die Grad-null-Hebung des rationalen h̄ nicht automatisch möglich: ein torsionsfreies Modul kann primitive Polynommultiplikate eines rationalen Vektors enthalten, ohne den Vektor selbst zu enthalten (Beispiel Ideal (x,y) im Polynomring und die drei Multiplikate x²,xy,y² von 1). Eine solche Hebung verlangt eine stärkere Sättigung als bloße Torsionsfreiheit.

### 5.2 Ein ganzer zusätzlicher Zweig ist durch den Sechserraum erfassbar (hergeleitet)

Sei V_H die binäre Koeffizientenhülle, h=dim V_H. Für h=6 besitzt die Familie W(V_H) über F₂(v) rationalen Rang eins, denn generische Auswertung hat Kern H(v) der Dimension fünf. Schreibe die binären polynomialen Bildvektoren nach ggT-Beseitigung als Vielfache eines gemeinsamen primitiven Vektorpolynoms k(z). Teilerfremdheit erzwingt, dass die Skalare Polynome sind. Sein Grad e≤2, die W-Bilder sind homogen quadratisch. Nichtkonstanz von H erzwingt mindestens zwei unabhängige Bildpolynome, also e≤1.

- e=1: die Skalare spannen ganz P₁. W(V_H)=P₁ k(z), c=4. Nach Wahl der beiden beweglichen Generatoren liegt genau der in §§1–4 geprüfte lineare Sechserraum vor.
- e=0: Skalare bilden einen zwei- oder dreidimensionalen Teilraum der Quadriken. Haben sie eine gemeinsame Linearform, ist der zweidimensionale Fall nach deren Abspaltung wieder das vorige lineare Modell. Haben sie keinen gemeinsamen Linearfaktor, muss k|Y=0 gelten, weil W_G auf jeder Y-Stelle durch κ_t teilbar ist. Die Koeffizientenzeilen liegen in K und ℓ·k=0, also k∈K₀. Die reinen Sechserraummodelle mit B≥25, u≤3 sind durch theta-drei §§4–5 relativ zu dessen Eingängen bereits ausgeschlossen. Dort wird nach Herleitung der reinen Rohform nur diese Form, die unabhängige B-Zählung und das gemeinsame ξ/Normalen-Budget gebraucht, nicht erneut D=u.

Damit ist der gesamte h=6-Zweig der drei D=4-Zeilen in den angegebenen linearen Registern erfasst (unter den übernommenen Eingängen); das ist stärker als nur dim K₁=1. h≥7 ist davon nicht erfasst. Bei jeder Y-Stelle des gemischten Mehrkanalraums bleiben die Rohwerte T_s(z)/κ(z) für alle s auf denselben höchstens ε außergewöhnlichen Blöcken. Pro Block liefern sie höchstens zwei äußere Koordinaten, da w⊥p. Dies beschränkt das Y-Bild aller polynomialen K₁-Richtungen und gibt eine gemeinsame Registergrundlage; ohne neue Kontrolle des Kerns dieser Projektion ergibt das aber keinen Ausschluss des ganzen Mehrkanalraums. Insbesondere folgere ich nicht T_Y=0 ⇒ T∈P₁K₀ allein aus ℓ(z)·T(z)=0: die gemischte Koeffizientengleichung erlaubt eine Kopplung.

## 6. Drei D=4-Zeilen (nachgerechnet, hergeleitet)

| Nr. | m'14, B*=24 (T / Mark.) | m'15, B*=25 (T / Mark.) | m'15, B*=26 (T / Mark.) |
|---:|---:|---:|---:|
| 14 | 61 / 1507 | 90 / 1856 | 5 / 206 |
| 20 | 62 / 136 | 66 / 680 | 5 / 142 |
| 23 | 1 / 2 | 0 / 0 | 5 / 12 |

Bei Nr. 23 (ε=1) ist derselbe Ein-Block-Hebel besonders scharf: im binären linearen Sechserraum mit m'=15, B*=25 fallen sämtliche Markierungen; bei m'=14 verbleiben zwei und bei B*=26 zwölf. Das ist noch kein Ausschluss des Tupels. Mit h≥7 verbleiben für Nr. 14/20 die möglichen Hüllengrößen 7,8; für Nr. 23 Größen 7,8,9 (übernommene Obergrenzen aus theta-drei §9, nicht automatisch realisierbar). Nach §5.1 muss bei Mehrkanallagen die Syzygienprojektion entweder eindimensional sein oder einer der beiden rational-eindimensionalen Normaltypen vorliegen; j=0 ist wegen Nichtkonstanz unmöglich. Die Hängestelle ist die tatsächliche simultane Hebung der polynomialen K₁-Abbildung in M und ihre Kopplung mit R und dem gemeinsamen K, nicht eine weitere unabhängige Liste von F₄-Kernen.

## 7. Gegenproben, Rest und Abbruch

**Nachgerechnet:** Der unabhängige Python-Prüfer independent.py berechnet die lokalen Transportergleichungen durch vier verschiedene Auswertungen in F₁₆ (Polynomgrad ≤3), nicht durch den symbolischen Koeffizientenaufbau der C++-Programme. Er bestimmt die rohe Relation bei F₄, F₈ und F₂₅₆, eliminiert die binären Rechtsräume und koppelt die Quotientenmerkmale. Das F₂₅₆-Merkmal (mit gemeinsamem Skalierungsfaktor) erfasst das ganze Grad-≤6-Polynom, da die Modulusklasse Grad acht hat. Für die 14 T-Tafeln bei B=26,u=2,ℓ₀=1 liefert er unabhängig vor der letzten Punkt-/Sättigungswahl: 13 Tafeln ohne positives gemeinsames Merkmal, bei (81,1024,16544) 16 positive Signaturhüllen. Die Zählgröße hier sind Signaturhüllen, nicht die C++-W-Markierungen. Entfernt man absichtlich die rohe Quotientenkomponente, erscheint bereits für (17,9249,2048) eine positive Wahl: die verfälschte Bedingung wird erkannt. Die zweite Gegenprobe sind die beiden formalen Modulmodelle in §5.1 gegen die zu starke allgemeine j≤1-Behauptung. Beide laufen in jedem vollen Prüferlauf.

**Nachgerechnet:** Der ZIP-Prüfer verwendet Standardbibliothek Python und C++17, keine Solver-Negativbescheinigung. Die optional beschleunigte GF(2^64)-Multiplikation hat einen portablen Ersatz. run.sh ist POSIX-sh, erstellt alle Zwischenergebnisse in einem temporären Verzeichnis und vergleicht die endgültigen Restregister und die unabhängigen Kontrollen byteweise. Ein interner CAP wird niemals als Ausschluss ausgewertet; die Hauptläufe melden CAP=0. Kein Suchabbruch als mathematischer Ausschluss. Der volle Lauf mit PYTHONSAFEPATH=1 und CPU-Affinität auf zwei Kerne steht in ref/full-run.txt: 322 s (5 min 22 s), Rückgabecode 0; sämtliche Referenzvergleiche gleich. Die vorherige Erzeugung der Referenzen dauerte 324 s..

**Hergeleitet (Abbruch):** Die drei Ansätze sind die gemeinsame polynomial-rohe Signatur, ihre Punkt-/Sättigungskopplung mit dem Y-Budget, und für die D=4-Reihe die algebraische Syzygien-/Sechserklassifikation. Es stehen kleinere endliche Register statt sieben voller Ausschlüsse. Die h≥7-Fälle der letzten drei Zeilen sind mit den genannten Normaltypen abzudecken; insbesondere kein stiller Schluss aus fehlendem Register. Keine weitere Profil- oder Qm-Suche.

**Vermutet (nächster engster Angriff):** Nr. 19: auf der einen Tafel T=(81,1024,16544) die vier Punktmarkierungen und 272 Hyperebenen-/Polynommarkierungen mit der *tatsächlichen* gemeinsamen Farbzuweisung der 25 reinen Graphpaare und einem geraden Dreier verbinden. Die Ω-Signaturen sind bereits gemeinsam; jetzt fehlt die simultane Wahl der drei direkten Farbräume in den L'_p, statt ihr universeller Oberraum. Das ist eine konkret endliche Fortsetzung des H4-Ansatzes.
