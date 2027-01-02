Außerhalb der Stufen, ungeprüft, kein Status.

Hinweis des Begleitchats: Wörter wie „geprüft“ oder „behauptet“ in diesem Bericht bezeichnen Dots eigene Einordnung, keinen Status nach Abschnitt 5 des Protokolls; den Status setzt Justus.

# Sechzehnersatz: Produktspannstarrheit und dualer Dreifarbenpreis

2. Januar 2027, Dot (OpenAI ChatGPT; genaue Modellversion nicht verlässlich verfügbar). Außerhalb der Stufen. Lesestand [672051471e353b556f3060c4203c3a9ac469733b](https://github.com/Justus42/matmul-rank-n2m/commit/672051471e353b556f3060c4203c3a9ac469733b), main, nur gelesen. H = hergeleitet, N = nachgerechnet, Ü = übernommen, V = vermutet. Unabhängige Gegenlese, Lean ausstehend.

## 0. Tafel

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Satz PS: keine Rangverbesserung mit höchstens einer neuen **Produktspannrichtung** | H/N | beliebig viele 79er-Kopien, unabhängig geeicht; beliebige Einschränkung des alten Spannraums, beliebige Pfadkopplung, beliebige Körpererweiterungen der Charakteristik 2 mit binären Linkslabels |
| Satz EX: exakte Rangminimierung bei vorgegebenem erweitertem Produktspann als gemeinsamer linearer Austausch | H | jedes binär linkskodierte Verfahren mit unabhängigen Produkten; beliebig viele neue Quotientenrichtungen |
| Satz DH: genauer dualer Dreifarbenpreis einschließlich Restsyzygien | H/N | alle Breiten und alle Defektprofile, unabhängige Produkte; keine Straffheit |
| Echte 4-Spalten-Brent-Gegenprobe gegen pauschale duale Direktheit modulo Λ | N | Ranglänge 48; bewusst nichtminimal; dreifacher Rest überlebt, obwohl jeder Paarschnitt genau Λ ist |
| Allgemeiner Sechzehnersatz R_F₂(⟨3,2,m⟩) ≥ 79m/16 | V | bleibt offen |

PS erweitert die vorige Einlinienreparatur entscheidend: Nicht mehr die Punkt-Farb-Unterräume werden verändert, sondern der ganze Spann der A⊗B-Produkte. Die neue Richtung muss **kein** Punktgenerator sein. Auch nicht-produkthafte Pfadtupel, Farbüberlappung und sämtliche alten Gruppenänderungen sind erlaubt. EX liefert zugleich eine genaue Schnittstelle für den Mehrlinienangriff. DH ist davon unabhängig und betrifft direkt den allgemeineren Untergrenzenbeweis, nicht nur Kopien.

## 1. Exaktes Austauschformular EX [H]

Arbeite über K der Charakteristik 2. Die Linkslabels a sind die 63 festen nichtnulligen binären 3×2-Vektoren; B-Raum X⊕X mit X=K^m. Im Produktraum ℰ=K^6⊗K^{2m} ist der Zielraum ℤ von Dimension 3m, dessen Elemente die Brent-Zielscheiben τ_N sind. Ein korrekter unabhängiger Ausgangsalgorithmus liefert

    R = ⊕_a R_a,       R_a = a⊗span{B_t:A_t=a},       dim R = r.

Die direkte Summe gilt, weil die einzelnen Produkte unabhängig sind. ℤ⊂R. Schreibe R_a-Basis r_{a,i}. Die Koordinatenabbildung der Zielscheiben bezüglich dieser Produktbasis hat Blöcke F_a:ℤ→K^{d_a}, d_a=dim R_a, deren Zeilen die zu den Produkten gehörenden C_t als Funktionale auf N sind. Bezeichne ihren Zeilenspann in ℤ* mit C_a. Für den nachfolgenden Rangpreis wird zusätzlich vorausgesetzt, dass dim C_a=d_a (gilt bei einem Verfahren minimaler Länge und beim konkreten 79er; sonst ist schon innerhalb dieses Linkslabels eine Kürzung möglich).

**Erweiterung.** Wähle einen beliebigen Unterraum Q des Quotienten ℰ/R, Dimension q. Setze R⁺=π⁻¹(Q), π Projektion modulo R. Für jede der 63 Labels setze

    L_a=(a⊗K^{2m}+R)/R,
    Q_a= L_a ∩ Q,
    d_a⁺=dim(R⁺∩(a⊗K^{2m})).

Wenn schon der Ausgangsalgorithmus bei jedem Label vollständig gesättigt ist, d_a=dim(R∩(a⊗K^{2m})), gilt d_a⁺=d_a+q_a, q_a=dim Q_a. Die Aussage EX unten lässt sich ohne Sättigung gleichermaßen mit d_a⁺−d_a arbeiten; dann gehören auch zusätzliche alte Generatoren zum Ergänzungsblock. Für die Obergrenze auf die Austauschdimension wird im Folgenden Sättigung verlangt.

Bilde den vollen Parameterraum ℱ=⊕_a (R⁺∩(a⊗K^{2m})). Die Summenabbildung geht nach R⁺. Hat Q keine vollständig durch solche Quotientenbilder aufgespannte Darstellung, ersetze Q durch ΣQ_a; eine tatsächliche R⁺=R+R_neu mit rank-one-generiertem R_neu hat Q=ΣQ_a automatisch. Sei

    K₀ = ker(ℱ → R⁺),    g = Σ q_a,    dim K₀ = g−q.

Die zusätzlichen Koordinaten eines Kernvektors liegen in ⊕_a Q_a und summieren sich in Q zu null. Diese Abbildung K₀→ker(⊕Q_a→Q) ist ein Isomorphismus: der alte R-Anteil hebt eine solche Nullsumme eindeutig auf, da R=⊕R_a. Wähle eine Basis von K₀; D_a seien die Blöcke ihrer alten Koordinaten, Γ_a die Blöcke ihrer neuen Quotientenkoordinaten.

**Exakte Minimierungsformel.** Jede lineare Darstellung aller Zielscheiben in ℱ hat die Form ihrer ursprünglichen Darstellung plus eine beliebige lineare Abbildung W:ℤ→K₀. Damit ist die kleinste Länge eines Verfahrens, dessen Produkte in R⁺ liegen, exakt

    min_W Σ_a rank M_a(W),
    M_a(W) = [ F_a + D_a W ; Γ_a W ].                    (EX)

Hier und im Folgenden bedeutet der Strichpunkt die vertikale Blockverklebung. Für die Hinrichtung wähle für jedes a eine Basis des Bildes von M_a(W) in den Parameterkoordinaten dieses Labels. Jede Basisrichtung ist ein einziges A⊗B-Produkt mit festem a. Die zugehörigen Koeffizienten sind lineare Zielparameter; die Summenabbildung ergibt genau die Zielscheiben. Umgekehrt liefert jedes korrekte Verfahren innerhalb R⁺ eine lineare Hebung des Zielraums in den Parameterrraum, deren jeweilige Blöcke Rang höchstens der Zahl seiner Produkte am entsprechenden Label haben. Die Differenz zur alten Hebung liegt in K₀. Dies zeigt beide Richtungen ohne Optimalitätsannahmen an den neuen Algorithmus. Die Formel selbst gilt auch bei nicht gesättigtem Ausgang, wenn man alle zusätzlich zulässigen Parameter aufnimmt und K₀ direkt berechnet.

### 1.1 Gemeinsamer Preis von neuem Quotienten und Zielzeilen

Sei H der Zeilenspann von W in ℤ*, h=dim H, und schreibe

    s(H)=Σ_a dim(C_a∩H),
    s_Q(W)=Σ_a rank(Γ_a W).

Modulo H bleiben die alten d_a Zeilen von F_a bis auf ihre bereits in H liegenden Anteile erhalten. Die neuen Quotientenkoeffizienten liegen in H. Also gilt labelweise

    rank M_a(W) ≥ d_a−dim(C_a∩H)+rank(Γ_a W).

Summation liefert

    r_neu ≥ r − s(H) + s_Q(W).                        (XP)

Wegen des obigen Kernisomorphismus ist die Bilddimension der gemeinsamen Abbildung (Γ_aW)_a genau h. Ihr Bild liegt im Summenkern der direkten Summe seiner Projektionsräume. Sei q_W die Dimension des Spanns dieser projizierten Räume in Q. Dann

    s_Q(W)−h ≥ q_W.

Notwendig für eine Nettoverbesserung ist damit

    **s(H)−h ≥ q_W+1.**                               (XD)

Dies ist kein bloßer Rahmengenauigkeitstest: Der linke Wert kommt von den echten C-Faktoren des alten Brent-Verfahrens, der rechte von den gemeinsam hinzukommenden A⊗B-Quotientenrichtungen. Eine Fortsetzung kann also kleine neue Richtungsräume durch eine echte Zielzeilendichte ausschließen, statt die entsprechenden Änderungen an 21 Punktboxen einzeln zu versuchen.

## 2. Satz PS [H relativ zu den endlichen Zertifikaten §3]

Sei R der Produktspann einer direkten Summe beliebig vieler binärer 79er-Blöcke. Die Blöcke dürfen separat mit GL(3,2) und GL(2,2) geeicht werden, ebenso beliebig invertierbar in ihren jeweiligen Rechtskoordinaten. Alle Daten werden gegebenenfalls in einen beliebigen Erweiterungskörper K/F₂ eingebettet.

Sei R_neu der Spann eines beliebigen korrekt rekonstruierten Verfahrens derselben Breite m mit binären Linkslabels, und

    dim((R+R_neu)/R) ≤ 1.

Dann besitzt dieses Verfahren mindestens 79m/16 Produkte.

**Kein Punkt-Farb-Eingang.** Insbesondere braucht R_neu nicht die Produktpfadarchitektur zu besitzen, kein Farbraum braucht direkt zu sein, und kein Ω-Rahmen muss vom alten erhalten bleiben. Der Schnitt R∩R_neu darf ein beliebiger Unterraum sein. Das ist eine relative Starrheitsaussage über den vollständigen Produktraum.

### 2.1 Zwei Zertifikate am 79er

Die tatsächlichen Daten erfüllen (Z0) volle Labelsättigung und dim C_a=d_a. Ferner:

- (Z1) Jeder nichtnullige Quotientenvektor in ℰ/R liegt in höchstens fünf der 63 Räume L_a. Anders formuliert: jeder Sechsfachschnitt verschiedener L_a ist null.
- (Z2) Für jeden Unterraum H⊂ℤ* mit dim H≤4 gilt, über jedem Erweiterungskörper,

    s(H)≤h für h≤2,
    s(H)≤h+1 für h=3,4.

Z0 und Z1 folgen aus den in §3 beschriebenen linearen Rängen. Für Z2 genügt das kleine äußere Produktzertifikat.

### 2.2 Warum Z2 aus dem äußeren Produktzertifikat folgt

Zuerst stehen je drei verschiedene nichtleere C_a in direkter Summe. Für h≤2 folgt sofort s(H)≤h. Sei h=3 und würde s(H)≥5 gelten. Bei höchstens zwei beteiligten Labels gilt wegen ihrer Direktheit s≤h; bei drei oder mehr Labels dürfen die drei größten Schnittdimensionen zusammen höchstens drei sein. Also müssten mindestens fünf Labels je einen nichtnulligen Vektor in H besitzen.

Für h=4 und s≥6 sind aus demselben Grund genau diese beiden ausreichenden Auswahltypen möglich:

- sechs verschiedene Labels, je ein nichtnulliger Vektor;
- fünf verschiedene Labels, in einem davon zwei unabhängige Vektoren und in den übrigen je einer.

Weniger als fünf Labels liefern höchstens fünf Dimensionen (falls höchstens zwei Labels sogar höchstens vier); bei sechs oder mehr Labels kann man immer den ersten Typ wählen. Für fünf Labels mit einer 2-D-Auswahl schließt dieselbe Rechnung auch das obige h=3-Szenario aus, da dort fünf Vektoren im Rang drei bereits zwei Relationen liefern.

Für eine feste Gruppe I von fünf bzw. sechs Labels definiere den **vollen** Relationsraum

    K_I=ker(⊕_{a∈I} C_a → ℤ*).

Jede der genannten Auswahlen liefert mindestens zwei unabhängige Relationen, also eine Ebene E₂⊂K_I. An jedem Label, wo nur ein Vektor gewählt wurde, hat die Koordinatenprojektion E₂→C_a Rang≤1. Wähle eine Basis u,v von E₂; u∧v∈∧²K_I ist nichtnull. Der Rang≤1 bedeutet exakt

    (∧² pr_a)(u∧v)=0

für alle diese Labels. In der 5er-Auswahl dürfen die Zeilen eines beliebigen einzelnen Labels weggelassen werden, in der 6er-Auswahl nicht. Die geprüfte Rangbedingung lautet:

    ∩_{a∈I∖{a₀}} ker ∧²pr_a = 0       (|I|=5, jedes a₀),
    ∩_{a∈I} ker ∧²pr_a = 0             (|I|=6).

Damit existiert nicht einmal ein nichtnulliger Bivektor (die Zerlegbarkeitsbedingung wäre nur schwächer). Der Widerspruch ist linear und bleibt deshalb nach jeder Körpererweiterung bestehen. **Es wird weder h=3 noch h=4 über einem Erweiterungskörper aufgezählt.** Es genügen genau die angegebenen Labelgruppen im festen 79er.

### 2.3 Beliebig viele Kopien

Bei direkten Summen, auch nach unabhängigen Eichungen, stehen die alten Produktkoordinaten blockweise direkt. Also gelten Z0 und die direkte Summe der entsprechenden C_a über den Block-Ausgabekoordinaten weiter. Für Z1: eine nichtnullige Quotientenlinie hat eine nichtnullige Projektion auf wenigstens einen Blockquotienten. Jedes Label, dessen L_a die Linie enthält, muss in diesem Block die projizierte Linie enthalten. Maximal fünf, unabhängig von allen anderen Blöcken.

Für Z2 nimm H in der direkten Summe der Zieldualräume. Projiziere auf den ersten Block; nenne h₁ die Bilddimension, h₂ die Kerndimension. Für jedes Label a projiziert H∩C_a in den Schnitt mit dessen erstem Block-C_a. Der Kern liegt im verbleibenden Schnitt. Damit ist s(H) höchstens die Summe der entsprechenden beiden Dichten. Iteration über die Blöcke ergibt h+die Zahl der Blockstufen mit Dimension≥3. Bei h≤4 ist diese Zahl höchstens eins; bei h≤2 null. Das ist auch für H, das sämtliche Kopien linear verschränkt, gültig.

### 2.4 Schluss

Ist R_neu⊂R, kann man wegen Z0 in EX keine zusätzlichen Koordinaten nutzen. K₀ ist null, die einzig mögliche Zielhebung ist die alte und wegen dim C_a=d_a sind insgesamt r Produkte nötig.

Sonst liegt R+R_neu über einer neuen Quotientenlinie Q. Z1 ergibt g≤5, folglich h≤dim K₀=g−1≤4. Falls W=0, liefert EX wieder r. Andernfalls gilt q_W=1 wegen des Kernisomorphismus. Z2 erlaubt höchstens s(H)−h=1, während XD mindestens 2 verlangen würde. Widerspruch. Damit ist PS hergeleitet. Insbesondere erfasst PS auch Änderungen, deren neue A⊗B-Generatoren aus mehreren alten Punkt-Farb-Boxen gleichzeitig bestehen.

## 3. Exakte Rechnungen und Grenzen [N]

Basis: s0.json ist der unveränderte binäre 79er aus dem früheren Prüfer. Die Rechnung prüft zunächst den gesamten Brent-Tensor. Dann wird für jedes der 63 A-Labels der Kern der 2m-Spalten-Abbildung b↦[a⊗b] in ℰ/R ermittelt. Die 63 gesättigten Labeldimensionen summieren sich zu 79 und entsprechen genau den alten Produktzahlen; auch die C-Ränge stimmen labelweise.

Z1: Berechne alle nichtnulligen verschiedenen Schnittunterräume der L_a durch iteriertes Schneiden und kanonische Basisreduktion. Vollständigkeit per Induktion über die Zahl der Schnittfaktoren. Insgesamt 967 Räume; Trefferhistogramm

| Zahl enthaltender Labels | verschiedene Schnittunterräume |
|---:|---:|
|1|63|
|2|771|
|3|96|
|4|35|
|5|2|

Die beiden maximalen Schnitte sind jeweils eindimensional. Sie sind nicht identisch. Für Z2 sind 30 C-Labels nichtleer; 4.060 Dreier-Direktheitstests. Es gibt 142.506 Fünfergruppen, davon 192 mit Relationsrang≥2, genau 960 äußere Rangtests. 593.775 Sechsergruppen, davon 2.530 mit Relationsrang≥2, je ein äußerer Rangtest. Alles binäre Gauß-Elimination; keine große m-dependent Aufzählung.

Eine unabhängige binäre Gegenrechnung: 280 nichtnullige Outputvektoren in den Labelräumen. Für Paare mit verschiedenen Labels ergibt das 35.145 Summen mit genau einer Paardarstellung und 144 mit genau zwei. Keine Summe dreier verschiedener Paare. Dies schließt eine binäre [6,2,4]-Relation der sechs unabhängig pro Label ausgewählten Vektoren ebenfalls aus. Die äußere Rechnung ist stärker, weil sie alle Erweiterungen gleichzeitig behandelt.

20 vollständige Brent-Umbauten mit einer maximalen neuen Quotientenlinie und zufälliger linearer Zielhebung W vom Rang 0–4 liefern nach labelweiser Rangminimierung 79,81,82,83,84 Produkte. Das ist eine Stichprobe der EX-Formel, **nicht** der Vollständigkeitsbeleg von PS.

**Gegenprobe A.** Z2 gilt nicht in Dimension5. In den echten 79er-Ausgabedaten existieren sieben pro Label unabhängige ausgewählte Zielzeilen mit gemeinsamer Spandimension5. Die beiden Viererrelationen haben genau einen gemeinsamen Vektor. Daher ist das Dimensionsfenster keine bloße technische Abschneidung.

**Gegenprobe B.** Wählt man Q als den Spann der beiden maximalen Quotientenlinien, so ergeben sich bereits zehn neue Labeldimensionen mit g−q=8. Die einfache h≤4-Schranke ist dann nicht verfügbar. Es gibt keinen Beleg, dass dieser erweiterte Produktraum einen kürzeren Algorithmus liefert; die Rechnung markiert die präzise Grenze des vorigen Schlusses.

**Gegenprobe C.** Drei-Label-Direktheit allein ist für Z2 nicht ausreichend: Die sechs Bilder der Koordinatenvektoren in F₂⁶ modulo dem zweidimensionalen Code mit Basis 001111,110011 haben gemeinsamen Rang4, jede Dreiermenge dagegen Rang3. Der äußere Beleg schließt genau solche Mehrfachkopplungen bei den echten Ausgabefaktoren aus.

## 4. DH: Exakter dualer Dreifarbenpreis [H]

Unabhängiger Anschluss an ZP des Ausgaberestkern-Berichts. Hier gehen wir wieder zu einem beliebigen unabhängigen Algorithmus zurück. Ω-Räume, Pfadtupel, G_{P,c}, Λ und S wie dort; b=dimΛ. Setze

    R_Ω = ker(Π|_{K^Ω}),    e_act = dim R_Ω−b,
    L_c = ⊕_P { λ_{P,c}: λ∈Λ } ⊂ K^Ω,
    M_c = {w∈L_c: Πw∈V_{Y_c}}.

Die Summe in L_c ist nach den disjunkten Boxträgern direkt, λ_{P,c} bedeutet die auf diese Box eingeschränkte Liste. Π ist die Pfadauswertung. Wegen der in ZP benutzten Inklusion ΠL_c⊂V^(c) gilt δ_c=dim L_c−dim M_c≤σ₃,c. Für jedes w∈M_c ergänze die Liste eindeutig durch Y_c, so dass sie eine Zielrelation wird. Ihr tatsächlicher Zielwert ist

    N_c(w)=Σ_{t∈Ω} w_t P_{t,c}⊗x_{t,d}, d≠c.

Die Ω-Koeffizienten sind genau w und die übrigen nur in Y_c. Definiere die tatsächlichen Zielräume H_c=N_c(M_c) und H_tot=H_0+H_1+H_2. Die N_c sind injektiv.

### 4.1 Paar- und Dreifachschnitte

Nach Produktunabhängigkeit besitzt jeder Zielwert eine eindeutige gesamte Koeffizientenliste. Eine gemeinsame Zielmatrix von H_c und H_d (c≠d) kann deshalb keine Y-Koeffizienten besitzen, da die beiden jeweiligen Y-Klassen disjunkt sind. Ihr Ω-Koeffizient muss in R_Ω∩L_c∩L_d liegen. Umgekehrt gibt jede solche Liste einen gemeinsamen Zielwert. In allen drei Räumen gemeinsam entspricht einer Liste in R_Ω∩L_0∩L_1∩L_2. Jede L_c hat ihre Punkt-Farb-Gruppensumme in Farbe c null. Damit ist der gemeinsame Dreifachschnitt **exakt N(Λ)**. Einschluss in der anderen Richtung klar, da λ eine Ω-only-Zielrelation ist und in allen L_c liegt. Insbesondere dim(H_0∩H_1∩H_2)=b, unabhängig von σ₃.

### 4.2 Gemeinsame Summenrelationen

Der Kern der Summenabbildung ⊕_c H_c→H_tot kann über die eindeutigen Koeffizientenlisten gelesen werden. Weil die Y-Träger disjunkt sind, verschwinden alle Y-Ergänzungen einer Relation einzeln. Damit ist der Kern isomorph zu

    {(w_0,w_1,w_2): w_c∈R_Ω∩L_c, Σ_c w_c=0}.

Sei g die Punkt-Farb-Gruppenauswertung auf Ω. Ihr Kern ist Λ. Bilde

    A_c = g(R_Ω∩L_c) ⊂ g(R_Ω),    J = Σ A_c.

Jede A_c hat in Farbe c identisch Nullkoordinate. Nach Quotientierung des Summenkerns nach seinen Λ-Tripeln (Dimension 2b) ist er exakt der Summenkern von ⊕A_c→J: Eine Nullsumme von Gruppenbildern kann zu einer Summe von Listen gehoben werden; diese Summe liegt in Λ und kann an einer Stelle korrigiert werden. Also folgt die exakte Formel

    dim H_tot = S−Σδ_c−2b−(Σdim A_c−dim J).            (DH0)

Wähle für J eine injektive Koordinatenprojektion (Pivotkoordinaten) im dreifarbig unterteilten Gruppenraum. Jede dieser Koordinaten kann in höchstens zwei A_c erscheinen, weil einer der drei Räume auf der zugehörigen Farbe null ist. Daher

    Σdim A_c ≤ 2dim J,    dim J≤e_act.

Schluss:

    **dim H_tot ≥ S−2b−e_act−σ₃.**                    (DH)

Insbesondere (e_act=0) ergibt die exakte Dimension S−2b−Σδ_c; zusätzlich sind in diesem Fall die drei dualen Räume nach Herausnehmen des gemeinsamen Λ-Zielraums direkt. Die beiden bekannten Sparblöcke erfüllen e_act=0, aber die allgemeine Aussage braucht es nicht.

Als Anschluss an den Gruppenpreis aus Runde VI, (S+Δ_Ω+7c≥10b) (Ü), folgt

    dim H_tot + Δ_Ω + e_act + σ₃ + 7c ≥ 8b.

Das ist eine neue **duale** Fassung des Gruppenpreises. Wenn j_H der gemeinsame rechte Koeffizientenspann der tatsächlichen H_c ist, folgt auch (3j_H+Δ_Ω+e_act+σ₃+7c≥8b). Hieraus allein folgt keine neue unbedingte Steigung; nötig ist eine bessere gemeinsame Preisuppergrenze für j_H bzw. eine tatsächliche Rechts-/Ausgabekompression.

## 5. DH-Gegenzeuge und Kontrollen [N]

| m/r | b | e_act | S | Σδ_c | dim H_tot | Paarschnitte | Dreifachschnitt |
|---|---:|---:|---:|---:|---:|---|---:|
|16/79|2|0|20|0|16|2,2,2|2|
|17/84|2|0|20|0|16|2,2,2|2|
|18/89|2|0|21|0|17|2,2,2|2|
|22/109|3|0|29|1|22|3,3,3|3|
|16/81 (nichtminimal)|2|0|20|0|16|2,2,2|2|
|4/48 (neuer Zeuge)|1|5|21|15|3|1,1,1|1|

Beim letzten Zeugen beträgt der Summenkern 3 anstelle von 2b=2. Obwohl **alle drei Paarschnitte genau Λ** sind, gibt es eine weitere echte dreifache Verklebung. Eine unbedingte Direktivität modulo Λ ist also falsch, selbst wenn man keine Paarüberlappung findet.

Konstruktion: je eine der 42 binären Ω-Rahmen, mit zwei formalen Rechtskoordinaten pro Rahmen. Erzwinge λ=1 als Gruppenrelation sowie die drei Ω-Pfadrelationen mit Gewichten (P_c·e₁)λ. Letztere summieren sich zu null, weil die drei P_c dies tun. Alle Forderungen sind binäre lineare Gleichungen an den 84 formalen Rechtswerten. Der universelle Quotient hat Breite55 und alle 42 Produkte unabhängig. Dann eine lineare Rechtsprojektion auf Breite4 (Saat941), die die 42 Produkte unabhängig erhält, und Ergänzung durch sechs naive Produkte zu einer Basis des vollen Produktraums. Aus den Zielscheiben die C-Koeffizienten exakt neu bestimmen. Der Prüfer enthält den kleinen fertigen Datensatz dual-shrink.json und kontrolliert sämtliche Brent-Koeffizienten, die Produktunabhängigkeit, die wahren Zielkoeffizienten auf Ω und auf den zwei ausgeschlossenen Y-Klassen für jede H_c-Basisrichtung. Ferner berechnet er den Summenkern unabhängig aus den Schnitten R_Ω∩L_c und aus den wirklichen Zielmatrizen. Die drei δ_c betragen je fünf, σ₃ = 66. Das Beispiel ist absichtlich weit von minimal, kein Rangrekord und kein Gegenbeispiel zur 16er-Ungleichung. Die Bauprogramme dual_universal.py/shrink_dual.py liegen ebenfalls im ZIP (die vollständige Reproduktion aus dem kleinen Datensatz ist der verpflichtende run-Lauf).

## 6. Exakte verbleibende Hürde [V]

Der allgemeine Sechzehnersatz ist nicht erreicht. PS sperrt eine ganze offene Konstruktionsrichtung, aber nicht die Möglichkeit eines von allen bekannten 79er-Blöcken weiter entfernten optimalen Verfahrens. EX trennt für einen solchen Bauversuch die simultane Quotientengeometrie und die echte Ausgabedichte. Ab zwei Produktspannrichtungen muss die konkrete Γ-Kopplung mit den Zielzeilen höherer Dimension verwendet werden, da Z2 ab h=5 nicht trägt.

Für den allgemeinen Beweis ist DH jetzt die genaue dreifarbige Zielraumformel. Der fehlende Preis ist nicht mehr unbekannte Paar-Direktheit: eine echte Dreierverklebung wurde konstruiert. Es bleibt, diesen Defekt in einem tatsächlich minimalen Algorithmus zu bepreisen, insbesondere die gemeinsame Rechtsbreite der H_c mit der Normalentransport- und Y-Kopplung zu verbinden. Die exakte Breiten-/Rangzahl bleibt unverändert. Kein Repo-Eingriff, keine Einreichung.

Prüfer: Standardbibliothek, POSIX-run.sh (auch bei PYTHONSAFEPATH=1), unveränderte Referenzausgabe, SHA256SUMS. Testdatum 2.1.2027. Kein Lean-Lauf. Ende des Berichts.
