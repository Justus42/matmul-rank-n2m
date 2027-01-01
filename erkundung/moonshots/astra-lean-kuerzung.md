Außerhalb der Stufen, ungeprüft, kein Status.

# astra-lean-kuerzung · Ein gemeinsamer Rangtest für die 70

| Ergebnis | Reichweite | Beleg |
|---|---|---|
| In der gesättigten H6-Lage genügen fünf einfache Trägertypen. Mit einem fehlenden reinen Pfad genügen sogar vier Referenzbits. | Bei den unten angegebenen Eingängen Ersatz für E51, die beiden entsprechenden OHS-Läufe und E47 in B40/B41. Die 61 914 und 37 396 Modelle werden gar nicht erzeugt. | H/N, §§3–5 |
| Für sämtliche 1890 φ-Räume genügen Annullatoren vom Grad **eins** und Gegenrichtungen vom Grad höchstens **zwei**. | K₀ und K₁ in B19/B21/B22. Dasselbe lineare Gleichungssystem entscheidet den τ-Test in E31. | H/N, §2 |
| Über F₂ liefert eine einzige quadratische Erweiterung die drei benötigten Schranken aus J9. | E1, E9, B24/B30/B31 und die 65 | H/N, §1 |
| Eine gemeinsame Reduktion bis Breite 14 hat einen straffen Zweig, einen Zweig mit d+e=1 und einen mit d+e=2. | 55 als vorhandener Lean-Satz. C₁₂ und die nichtstraffen Fälle bei 13 bleiben Arbeit. | Ü/H/N, §1 |
| Für die 70 plane ich **83–167 Sitzungen**, einschließlich einer gesonderten Reserve für große Register. | Bedingt auf die Umsetzbarkeit der Register, ohne Portierung und Prüfverfahren | V, §6 |
| Dieselbe H6-Lage fällt auch bei Breite 15 unter den expliziten Strukturannahmen. | Teil B. Kein allgemeiner Schluss auf m ≥ 16. | H/N, §7 |

**[Ü]** Auftrag [astra-lean-kuerzung](auftrag-astra-lean-kuerzung.md), Stand von main `a07858b4`. B und E folgen der [Wegdatei](../weg-siebzig.md), einschließlich der Vorbehalte in §3.3, ergänzt um [R2–R6](../char2-allgemein/antigravity-restliste-siebzig.md). Dateinamen ohne Pfad liegen in `erkundung/char2-allgemein/`. [H] heißt hergeleitet, [N] nachgerechnet, [Ü] übernommen, [V] vermutet. Die Marke eines Absatzes gilt auch für seine Formeln und die unmittelbar folgende Tafel. Für alle neuen Schlüsse fehlt die Gegenlesung.

## 1. Was man nur einmal in Lean braucht

### J9 mit zwei Auswertungen

**[Ü]** Die Schranke 7n ≤ 2R stammt von Shitov, siehe [QUELLEN, A-06](../../lit/QUELLEN.md). Hier folgt eine binäre Herleitung. Sie benutzt die Lesart von Hopcroft–Kerr in R1 nicht.

**[H]** Schreibe die Produkte wie in §3, jetzt mit A von Dimension zwei. Über F₄ wähle s mit s²+s=1. Das binäre Verfahren erfüllt nach Skalarerweiterung dieselben Tensoridentitäten. Die Abbildung eines Produkts auf
`(p+s q) ⊗ (x+s y)` ist linear auf dem Produkttensorraum und tötet den ganzen Ausgaberaum τ(E) der Dimension 2n. Ihr Bild auf dem Produktspann hat also Dimension höchstens r−2n. Sein Annullator T im Dual von E hat Dimension mindestens 4n−r.

**[H]** Die Abbildung T² → X*, die die zweite Zeile des ersten Elements und die erste des zweiten addiert, ist injektiv. Ein Kernpaar hat die Zeilen (a,b), (b,c). Schreibe (P,Q)=p+s q und w=x+s y an einer Stelle. Dann

    P a(w) + Q b(w) = P b(w) + Q c(w) = 0,
    P² a(w) + Q² c(w) = 0.

Wegen der binären Linksfaktoren sind (P²,Q²) die Koordinaten von p+s²q. Die letzte Gleichung verschwindet also auf jedem Produkt und damit auf τ(E). Dort ist die gemischte Auswertung (s+s²)·id. Somit a=c=0. Dasselbe Argument mit Q² b(w)=0 gibt b=0. Es folgt 2(4n−r) ≤ 2 dim T ≤ n. Man kann alle Räume auch als Paare von F₂-Koordinaten modellieren und alle Dimensionen verdoppeln.

**[H/N]** Für n=3,9,10 folgen 11,32,35. Die Spurform tr(ABC) bleibt bei Transposition aller drei Faktoren und Umkehrung ihrer Reihenfolge gleich. Zusammen mit zyklischer Permutation liefert das ⟨3,2,2⟩ ≅ ⟨2,2,3⟩. Für Breite eins gibt die rechte und linke Paarung der sechs Matrixeinträge mit den sechs Einträgen einer beliebigen 3×2-Matrix nach Abflachung am ersten Faktor Rang sechs. `binary.py` rechnet die lokale Elimination an allen 4⁵ Tupeln nach. Die unquadrierte Variante scheitert. **[V]** 2–4 statt 3–6 Sitzungen. Risiko ist die Übersetzung der Skalarerweiterung und der Faktorumordnung in die konkrete `BilinearAlgorithm`-Definition.

### Ein kleinstes Gegenbeispiel und eine Paarbasis

**[Ü]** In `lean/` unterhalb von `erkundung/char2-allgemein/` stehen `paket-k5-k7/K5Restrict.lean` mit `lemmaS` und `five_mul_le_rank`, `paket-k6-k7/K7Rel.lean` mit `ten_rank_ge_50` und `paket-e11-rang-drei/E11DotSchluss.lean` mit **`eleven_rank` ohne Profilhypothese**. Für 55 rechne ich keinen neuen E₁₁-Beweis ein. Vorlage für die gemeinsame Rahmenreduktion ist `paket-lemma-f/BinaryZeroD.lean`, Abschnitt Eighteen, mit `binary_moving_frame`. Das ist ein Befund am Quelltext.

**[H]** Für Teil A wähle die kleinste Breite m≤14 mit R₂(m)<5m. Nach den genannten Eingängen m≥12, nach B-040 ist die Minimallänge genau 5m−1. Für 0<j<m liefert `lemmaS` mit einer Projektion und Sektion einheitlich

    f(U) ≤ 2j−1−[m−j ∈ {1,2}],    j = dim U.

Die starke Induktion umfasst auch straffe Fälle derselben Breite als ersten Schritt vor K5. Dadurch entfallen die Umwege über das Erben von n im Quotienten, Ersatzannahmen für 55/60/65 und der Sonderabstieg zum straffen 64er, soweit sie nur diese Schnittgrenze liefern. Das erfordert den Ausschluss aller kleineren Gegenbeispiele im selben Beweis.

**[Ü/H/N]** DIM mit Lemma F, Q0 und SK nach `chatgpt-f2-architektur.md` §1 und `chatgpt-m15-frobenius-koszul.md` §1 (#1994, #1865) gibt für t=d+e

    m−8 = 2g+3t+h*,   n=3+g+t,   2g≤t,   d=0 ⇒ 6n≤2m−1−g.

Daher m≥8+8g, also g=0 bis einschließlich 15. Es genügen t=0,1,2. Bei t=2 gilt m≥14 und d>0. Bei t=1 ist d=0 erst ab 13 möglich. `binary.py` vergleicht die Parametrisierung mit den beiden ursprünglichen DIM-Gleichungen für 10 bis 15. Kubik und die Zwischenlisten entfallen für diese Profilentscheidung. Sie können innerhalb einzelner Folgesätze weiterhin gebraucht werden.

**[H/Ü]** Genau eine Schnittstelle nach der Rahmenrechnung sollte den Produktspann R, V, B, die Schnittgrenze, eine an den inaktiven Teil angepasste Paarbasis und die Klassenabbildung aus §3 liefern. (H5) in E11 erlaubt bei θ=0 den Wechsel zur straffen Basis. Damit laufen A₁₂, die straffe 65 und B1–B3 gemeinsam über den Relationscode. Die fünf Typen aus §4 betreffen auch den kleinen Teil der dortigen Rahmenzählung mit höchstens elf Gruppen, sofern die sechs Geraden und K4 vorliegen. Für größere Träger bleiben die Argumente aus `moonshots/claude/opus-sechzehner-keimpaare.md` und `-defekt.md` (#2044/#2045) oder die Kapazitätstafel von B1 nötig. Bei t=1 und θ>0 bleiben C₁₂ und die Fälle x.3. Für 13.3 und 14.3 sind π′≤3+2q−u−dΩ und die Labelgleichungen identisch, die Dimension des rechten Kerns ist variabel. Bei t=2 bleiben B4–B23.

**[V]** Für die gemeinsame straffe Seite und die Übersetzung der Profile erwarte ich etwa 5–10 eingesparte Sitzungen, für die gemeinsame Behandlung von 13.3 und 14.3 weitere 5–12. Diese Zahlen sind in §6 enthalten. Risiko ist vor allem, bei einer Quotientenaussage die ausgewählte Produktbasis mit sämtlichen projizierten Produkten zu verwechseln. Ein Satz über den Spann muss vor der Basiswahl stehen. Eine einheitliche Induktion allein erspart weder C₁₂ noch die Arbeit an verschiedenen Kerndimensionen.

## 2. Beidseitige lineare Zertifikate für Polynommatrizen

**[H]** Für eine Liste von Polynomvektoren P und einen Zielvektor w teste über F₂, ob

    Σ f_i P_i = g w,    deg f_i, deg g ≤ b,    g ≠ 0.

Die Spalten sind die Verschiebungen um 0 bis b. Die neuen w-Spalten erhöhen den Rang um weniger als b+1 genau dann, wenn es diese Relation gibt. Sie belegt Mitgliedschaft über F₂(z). Umgekehrt schränkt jeder Polynomvektor h mit P h=0 die gesuchten w durch w h=0 ein. Für w vom Grad ≤d erhalte ich durch Koeffizientenvergleich einen binären Kandidatenraum. Für dessen Basis fordere ich die erste Relation. Gelingt das, stimmen Ober- und Unterraum überein. Für einen Fehlschlag bei einem Gradlimit gibt es keine negative Schlussregel.

**[H]** Das ist zugleich eine kurze Lean-Spezifikation. Der Prüfer braucht nur Polynommultiplikation, die Nullregel im Bruchkörper und binäre lineare Abbildungen. Für eine Inklusion genügen die Bilder einer Basis, für eine Rangobergrenze ein aufspannendes System samt Zerlegungen, für eine Untergrenze unabhängige Bilder etwa mit linker Inverser. Bei einem Ausschluss wegen zu kleinen Rangs reicht oft ein einziger dualer Zeuge. Die Zahl der Elemente des Spanns und ihre Umrechnung in eine Dimension entfallen. Für Baumknoten muss eine Verzweigung zusätzlich **alle** Erweiterungen decken. Nur die letzten Überlebenden zu übergeben wäre kein solches Zertifikat.

**[Ü/N]** Vergleich mit [Dots Hermite-Pilot](../char2-allgemein/chatgpt-methodenpilot-hermite.md), der selbst nicht gegengelesen ist. Übernommen sind Datenformat, Filter und die Raumliste, keine Programmteile. `binary.py` rechnet wie folgt.

| Eingang | Binäre Rechnung | Ergebnis |
|---|---|---|
| τ, E31, B12/B19/B21 | Alle echten nichttrivialen Unterräume von F₂⁶ in Stufenform. Spalten P+zQ. Entweder linke Relation bis Grad 2 oder Durchgriff auf alle drei Einheitsvektoren mit b=3. | 868 mit kleinerem Rang, 1955 mit Rang drei. Nach den Punkt- und Kostenfiltern 189. |
| φ, B19/B21/B22 | `chatgpt-methodenpilot-hermite/phi-spaces.txt`. Je Raum drei Kreuzzeilen der Länge zwölf. Rang drei über die Spalten mit b=2. Rechte Annullatoren bis Grad 1, Rückrichtung b=2. | 1890 verschiedene Räume. Immer K₀=0. (dim K₁, dim(P ∩ ⟨K₁,zK₁⟩)) ist 1512-mal (1,1) und 378-mal (2,2), P hier der binäre Zeilenspann. |

**[H]** Der Grad-eins-Test der Annullatoren ist für alle gelieferten φ-Räume ausreichend. Die Rückrichtung wird jedes Mal mitgerechnet. Damit entfällt eine allgemeine Vollständigkeitsgrenze für den Grad ebenso wie Hermite-Interpolation. Die Vollständigkeit des φ-Eingangsregisters aus der Geometrie ist eine eigene Aufgabe. Aussagen über eine bestimmte Spezialisierung in F₄ folgen aus dem generischen Test allein nicht.

**[V]** Einsparung 2–5 Sitzungen über Z und die 14.8-Brücken. Hohes Risiko bei der Laufzeit von `decide` auf großen verschachtelten Listen. Ich würde zuerst einen Rangvergleich als allgemeines Lemma anstreben und danach kleine Bitmatrizen in getrennten Modulen auswerten. B6–B10, B11–B23 und B39–B41 enthalten solche Teiltests. Weder SAT in B26/B29 noch die Vollständigkeit der Masken oder der Schlüsselsuche folgt aus einem Rangvergleich. Kein neues externes Werkzeug ist eingeplant.

## 3. Gemeinsame Aussage für B40 und B41

**[Ü]** Maßgeblich sind FA §6 (E11 und R2), `chatgpt-14-3-h6.md` §1 (Q), `opus-14-3-h6-budget.md` §§3–4 und `opus-14-3-h6-saettigt.md` §§2–4 (E44), `opus-14-3-h6-u-null-rest.md` §4 (E50), `antigravity-14-3-h6-einbettung.md` §3.1 (E45/E47), sowie die Keilbedingungen in `opus-14-3-h6-nichtbinaer.md` §§2–3. Hier wird bei m=14 nur der nichtbinäre Teil mit **einer skalaren Keilkarte mit mindestens zwei verschiedenen Nichtnullnormalen** behandelt. Für B40 genügt dafür die Reduktion aus x.3 VI §3 und VII auf h=5, n=1 (E54, vor VIII), für B41 der n=1-Zweig mit θ=2 aus E41/E46. Dieses n zählt Keilkoeffizienten, nicht Transporter. Es genügt, die Reduktion bis zur Keilkarte zu führen. Die Schranke κ₀≤11 aus den zu ersetzenden Läufen darf dabei nicht als Voraussetzung eingehen. Bei VII genügt insoweit κ₀≤12 aus dem Relationscode. Für größere Masken wird hier kein pauschaler Ersatz von E44/E47/E51 beansprucht.

### Satz und Voraussetzungen [H, bei 14 auf den genannten Eingängen]

Für 12≤m≤15 sind die folgenden Daten unmöglich. Die Formulierung ist auch die genaue Bedingung für die Anwendung bei 15.

1. A=F₂³, X=F₂ᵐ, E=A⊗X. Ein Produkt hat linke Werte P=(p,q,p+q), rechte Werte (x,y,x+y). Sein Pfad besteht aus den drei entsprechenden Tensoren. Auf den vier Blöcken ist τ(v)=(0,v,v,0). Der Produktspann enthält τ(E). Es gilt die Schnittgrenze aus §1. Der reine Teil B hat β=2m−3 Dimensionen, D=V/B hat Dimension zwei. Die Gruppen W_{c,P} aller reinen Rechten haben **direkte** Punkttensoren in E, auch über die Farben hinweg (ρ′=0, g=0). Ihr Rechtsspann ist X, denn β>f_{m−1}. Schreibe Bᵉ für diese Summe in E.
2. In einer angepassten Paarbasis gibt es 2β Paarprodukte, 2−u aktive Y, m+3+u Produkte Ω mit p,q unabhängig, u=0 oder 1. **κ₀=m−2** davon sind inaktiv, also vom Label null. Die zwei Referenzen mit Labels 1,2 sind die Y und ggf. eine Ω. Es bleiben fünf aktive Ω mit Labels in {1,2,3}, wobei 3=1+2. Gleiche linke Rahmen tragen unabhängige aktive Labels (K6, maximale Inaktivwahl).
3. Für jede Farbe sei K_c der Kern von D → D_c/B_c. Jedes Nichtnulllabel ist an mindestens zwei Farben sichtbar, jedes Y an genau zwei. Die Summe der lokalen Dimensionen ist vier (θ=2). In Farbe c ist für jedes Produkt sein Punkttensor modulo B_c gleich der durch sein Label bezeichneten Summe der Referenztensoren (L). Die korrigierten Kreuzklassen bilden eine Basis von E/Bᵉ und (Q) gilt, unten ausgeschrieben.
4. Eine skalare Keilkarte besteht aus linearen Abbildungen w_c von D nach A*, die K_c töten, mit Summe null und w_c(l)(P_c)=0 bei jeder Stelle vom Label l. Unter ihren Werten sind mindestens zwei verschiedene Nichtnullformen. Für jede nichtleere gruppennullige Inaktivrelation gelten das Mindestgewicht neun und mindestens sechs verschiedene Fano-Geraden (Satz D, siehe auch `moonshots/claude/opus-satz-k-d-allgemein.md` §5).

**[H]** Die gemeinsame Brücke ist kurz. Korrigiere jede Ω außerhalb der Referenzen durch ihre Labelsumme der Referenzen. Ihr Pfad liegt nun in B, lässt sich also durch Paare abziehen. Auf Pfad null ist ψ=q⊗(x+y) die Identifikation mit E, denn auf τ ist ψ die Identität. Paarbeiträge liegen in Bᵉ. Folglich bilden die m+3 korrigierten Spalten

    e_i = ψ_i + l_{i1} ψ_ref1 + l_{i2} ψ_ref2   modulo Bᵉ

eine Basis. Sie spannen, weil bei Pfad null die beiden Referenzkoeffizienten nach der Korrektur verschwinden, und 3m−β=m+3. Für Inaktive ist die Spalte auch q⊗x modulo Bᵉ. Dieselbe Rechnung mit einem beliebigen anderen Farbkreuz liefert (Q). Sind β_c=dim B_c, W_c der reine Rechtsspann und t_c der Zuwachs durch die sichtbaren Referenzrechten, dann

    m+3 ≤ 3(dim W_c + t_c) − β_c + j_c,

mit j_c der Zahl der Y mit Nullfarbe c. Tatsächlich liegen alle Ω-Rechten der Farbe im erweiterten Spann, da ihr linker Wert ungleich null ist und (L) gilt. Jede unsichtbare Y kann eine Richtung zusätzlich liefern. Der Quotient tötet mindestens B_c.

### Masken und der fehlende Pfad

**[H]** Fixiere durch Farbwechsel beim ersten Y die Nullfarbe 0 und seinen Punkt als 1. Im Code steht 4 für den vollen Labelraum, 0 für den Nullraum, sonst der Erzeuger einer Geraden. Möglich sind

| K | w(1) | w(2) |
|---|---|---|
| (4,0,0) | (0,a,a) | (0,b,b) |
| (1,2,0) | (0,a,a) | (b,0,b) |
| (1,3,0) | (0,a,a) | (b,a,b+a) |

**[H]** Die Kerndimensionen summieren sich zu zwei, paarweise Schnitte sind null. K₀ enthält 1. Die letzten zwei Farben dürfen vertauscht werden. Die letzte Zeile ist nur bei u=1 möglich. Die Summenregel und die Kerne geben die Tafel mit a,b verschieden und nicht null. Das zweite Y sitzt bei 1 oder nach Basiswechsel bei 2. Bei einer Ω-Referenz laufen alle 42 Rahmen. `active.py` bildet sämtliche mit den Keilen verträglichen Schlüssel (P,l), entfernt die Ω-Referenz selbst und identifiziert nur gleiche Daten bis zu GL₃. Die Karte wird danach nicht mehr benutzt.

**[H]** Im äußeren Gruppensummenraum hat der Summenkern Dimension β−m=m−3. Die κ₀ Inaktiven liefern darin ihre Tripel. Zwei unabhängige Relationen hätten drei Träger von Gewicht mindestens neun mit Gesamtgewicht höchstens 2κ₀≤26. Also gibt es genau eine Relation M und die Tripel erzeugen den Summenkern. Fehlen den beobachteten Gruppen s reine Dimensionen, so fehlen ihrem Rechtsspann genau s Dimensionen. Die Schnittgrenze bei j=m−s gibt s≤1. Für s≥3 wäre β−s>2j−1, für s=2 gilt β−2>2j−2.

**[H/N]** Bei s=1 projiziere längs aller beobachteten Rechten. Es bleibt genau ein reiner Punkt in einer der 21 Gruppen. Alle Inaktiven verschwinden. Für jede Wahl der vier Referenzbits und jedes Paar x,y von Bits testet `slot` die drei Gleichungen (L) und die Nullklassen K_c. Ein Schlüssel zählt einmal, selbst wenn mehrere Bitpaare passen. Alle passenden e_i zusammen mit dem reinen Punkt müssen A aufspannen. Die folgende Rechnung erlaubt dabei sogar alle passenden Bitpaare gleichzeitig.

| u | Masken vor/nach GL | größte Schlüsselzahl bei vollem Rang | gebraucht |
|---|---|---|---|
| 0 | 28 / 8 | 3 | 5 |
| 1 | 288 / 15 | 2 | 5 |

**[H]** Das ersetzt den s=1-Lauf E51 in dieser Lage ohne Inaktivmodell. Entscheidend ist, dass Keilkarte, Referenzbits und Schlüsselzahl **zugleich** festgehalten werden. Der maskenfreie z-Vortest in OST §3.3 ließ noch 2016 von 3969 Lagen durch.

## 4. Fünf einfache Träger statt der Inaktivmodelle

**[H]** Sei s=0 und κ=m−2. In jeder Gruppe gibt es einen lokalen Code der Relationen der zugehörigen Inaktivrechten. Ihre direkte Summe je Farbe heiße L_c ⊂ F₂^κ. Insgesamt liegen 3κ−β=m−3 lokale Dimensionen vor. Der ganze rechte Raum ist der Quotient der 2κ formalen x,y nach

    (L₀,0) + (0,L₁) + diag(L₂).

Die einzige Abhängigkeit der drei Codes beim Einsetzen ist die Diagonale von M. Die Dimension des Quotienten ist 2κ−(m−4)=m. Das ist die OHS-Dimensionsrechnung ohne Festlegung von m.

**[H]** Ersetze bei jedem im Träger von M mehrfach auftretenden geordneten Rahmen eine seiner Stellen durch die Summe aller dort von M benutzten Stellen. Das ist ein invertierbarer Wechsel unter gleichen linken Faktoren. Er erhält die Gruppenräume und die Unabhängigkeit der Kreuzklassen. Nun ist M eine **Menge** T von Rahmen, alle übrigen Stellen heißen Zusätze. Jede der γ getroffenen Gruppen liefert ein lokales Summenwort auf T. Daher γ≤m−3≤12. Jede Farbe trifft mindestens drei Punkte, denn zwei Punkte treffen höchstens fünf Geraden.

**[N/H]** `support.py` zählt zuerst die drei Punktmengen bis GL₃ und Farbwechsel, dann alle Teilmengen der dazu passenden Rahmen mit mindestens sechs Geraden und genau diesen Projektionen. Für den rohen K4-Test nimmt man die formalen x,y auf T, tötet die drei Tensorkopien jedes Gruppensummenworts und alle reinen Endpunkttensoren. Abhängige Kreuzklassen bleiben unter jedem weiteren Quotienten abhängig. Bis auf Symmetrie bleibt

| γ | Größe T | Typen |
|---|---|---|
| 10 | 9 | 1 |
| 11 | 10, 11, 12 | 2, 1, 1 |

**[N]** Für jedes Farbpaar ist der bipartite Graph auf den getroffenen Punkten mit den Stellen als Kanten zusammenhängend, auch nach Löschung eines beliebigen Knotens. Die Bahn des Zwölfers hat 21 Elemente, die des Elfers 252. Kein Register ist Eingang dieser Rechnung.

**[H]** Bei m≤14 sind damit die W_{c,P} jeder einzelnen Farbe auch rechts direkt. Denn die zusätzliche Rechtslücke einer Farbe ist dim(L_i ∩ L_j)−1 für die beiden anderen Farben. Das folgt durch Einsetzen im obigen Quotienten, etwa für Farbe 0 ist der rechte Kern L₀+(L₁∩L₂). Ohne Zusatzwort erzwingt Zusammenhang im Schnitt konstante Bits auf T und null außerhalb. Beim höchstens einen zusätzlichen lokalen Wort lösche seinen Gruppenpunkt. Der andere Farbcode erzwingt dieselbe Konstante auch an allen gelöschten Kanten und null auf den Zusätzen. Für m=15 folgt die Ergänzung in §7.

## 5. Der Test auf den sieben aktiven Produkten

**[H]** Für je zwei Referenzen und fünf verschiedene weitere Schlüssel schreibe die sieben Farbrechten in Koordinaten bezüglich der direkten reinen Gruppen und eines Komplements. Ein Koordinatenwort v hat sieben Bits. Setze a_i=P_{ic}v_i und h(l)=l₁a₁+l₂a₂ mit den Referenzen zuerst. Für eine Koordinate der Gruppe R gilt

    a_i + h(l_i) ∈ ⟨R⟩ für alle i,    h(K_c) ⊂ ⟨R⟩.               (A)

Für eine transversale Koordinate gilt dasselbe mit R=0. Nenne diese Worträume D_{c,R}. Sie enthalten D_{c,0}. Ein sichtbares Label muss irgendwo h(l) außerhalb ⟨R⟩ haben. Mehr als zwei Orte für dieselbe sichtbare Klasse sind unmöglich, denn auf einem solchen Block hat eine von null verschiedene Restklasse höchstens zwei linke Vertreter. Die Dimension der möglichen Paare (a₁,a₂) bei R=0 beschränkt t_c von oben. Zusammen mit (Q) ergibt dies `budget` und `visible`. Diese Fassung von GL10/T11 benutzt nur sieben Bits je Koordinate.

### Freie und gebundene Zusätze

**[H]** Ist ein Zusatz t in keinem lokalen Wort enthalten, sind beide Koordinaten auf seinen formalen Rechten frei. Sei n_t die Normale seiner Geraden. Jedes der beiden Koordinatenfunktionale λ liefert n_t⊗λ im Annullator der reinen und inaktiven Kreuzspalten. Diese beiden Formen sind unabhängig. Sie müssen deshalb auf den fünf verbleibenden Spalten zwei unabhängige Zeilen liefern. Jede Zeile entsteht durch

    x ∈ D_{0,t₀}, y ∈ D_{1,t₁}, z=x+y ∈ D_{2,t₂},
    Auswertung der fünf korrigierten q⊗z mit n_t.                (F)

Das gilt auch für Funktionale, die mehrere Koordinaten einer Gruppe auswerten. Sie töten alle anderen reinen Gruppen derselben Farbe. Bei Bindung durch ein einziges lokales Wort in Farbe c bleibt ein Funktional frei, das den c-Endpunkt tötet. In (F) ist dann das Wort der Farbe c in D_{c,0}. Funktionale auf verschiedenen Zusätzen bleiben unabhängig, auch wenn ihre Normalen gleich sind, da man sie auf den einzelnen formalen Koordinaten trennen kann.

**[N]** `frame_bounds` berechnet f als maximalen Zeilenrang in (F) bei festem t und h als Rang aller Zeilen mit einer getöteten Farbe **zusammen über sämtliche t und c**. Die Maxima nach (Q) und Sichtbarkeit sind

| m | u=0, Auswahlen, max(f,h) komponentenweise | u=1, entsprechend |
|---|---|---|
| 13 | 368, (1,2) | 12, (0,0) |
| 14 | 269, (1,2) | 12, (0,0) |
| 15 | 633, (1,2) | 442, (1,0) |

**[H]** Ein freier Zusatz ist unmöglich. Drei einfach gebundene Zusätze sind ebenfalls unmöglich. Bei m=12 ist γ≤9, bei 13 müsste der Neuner zwei freie Zusätze haben. Bei 14 hat der Neuner drei Zusätze und nur ein zusätzliches Wort. Für γ=11 bleiben ohne Zusatzwort nur die 21 Bilder des Zwölfers.

### Universeller Rang im Rest

**[H]** Für jede vorhandene Gruppe R verwende eine Basis von D_{c,R} modulo D_{c,0} und zusätzlich je Farbe einmal eine Basis von D_{c,0}. Jeder Basiszeile entspricht ein formaler rechter Erzeuger. Die sieben Farbrechten ergeben sich durch Lesen der sieben Spalten. Quotientiere nach den sieben Relationen x_i+y_i+z_i=0. Jede wirkliche Belegung ist ein Bild hiervon, denn die transversalen Anteile der Gruppenkoordinaten dürfen in die freien Erzeuger eingehen. Die gruppengebundenen Erzeuger werden weiterhin in ihre Gruppen abgebildet. Töte für jeden solchen Erzeuger v den Tensor R⊗v. Eine jetzt unsichtbare lokale Klasse bleibt unsichtbar, und der Rang der fünf korrigierten Kreuze kann beim Übergang zum wirklichen Quotienten nur sinken.

**[N]** Bei m=14 genügen die jeweils vorhandenen Gruppen des Zwölfers und β_c=12−Anzahl seiner Punkte in Farbe c. Nach dem farbweisen Budget bleiben 1883 Kombinationen bei u=0 und 84 bei u=1. Davon verlieren 1768 bzw. 60 ein sichtbares Label. Der maximale Rang im Rest ist **3 bzw. 0 statt 5**. Damit entfallen in dieser Lage die OHS-Endläufe und AG-E. Die ungesättigten Teile von B40/B41 und die Reduktion zur skalaren Keilkarte sind dadurch nicht erledigt.

## 6. Aufwand und Reihenfolge

**[Ü]** [Wegdatei §4](../weg-siebzig.md) und [Plan-zwei §5](../lean-machbarkeit/opus-f2-lean-plan-zwei.md) ergeben 106–216 Sitzungen vor Rest E₁₁ und vor den großen Läufen. Das sind Planwerte. Insbesondere wäre es falsch, aus dem Wegfall von 245 736 666 Platzierungen proportional viele Sitzungen abzuleiten.

**[V]** Meine Neuschätzung zählt jede gemeinsame Brücke einmal. Die Zeilen geben zugleich die empfohlene Reihenfolge an. Der frühe Test an §3 sollte vor einer größeren Umsetzung der letzten vier Zeilen liegen.

| Paket | Sitzungen | Inhalt und größtes Risiko |
|---|---:|---|
| J9 und Anschluss bis 11 | 2–4 | §1, vorhandene Sätze einbinden. Versions- und Importkonflikte. |
| Grundmodule | 6–12 | DIM, SK, (Q), Satz I, Paarbasis, binäre Rangzeugen, Pilot am Einzelslot. Hoher Übersetzungsaufwand bei Basiswechseln. |
| Straffe Seite bis 14 | 13–23 | A₁₂, J0/J2–J7 und B1–B3 gemeinsam. Die größeren Träger bleiben teuer. |
| C₁₂ | 15–27 | E5 mit G3. Stehen bleiben insbesondere die Projektions- und Hebungsschritte. |
| B4–B23 | 11–23 | 14.7 und 14.8 mit gemeinsamer H-Präsentation und §2. Bei b=j(U) weiter BJ statt E20. |
| 13.3 und B24–B41 | 22–47 | gemeinsames Gerüst, dann die Breitenfälle. Enthält 4–9 für §§3–5 bei 14. Kritisch sind SAT, Masken und die Naht vor VIII. |
| Zusammenbau | 3–6 | Induktion, Hypothesen und Endaussage |
| Reserve große Register | 11–25 | insbesondere LÜ `sat8`, `full.cpp`, B23, E53/ORA, Baumzertifikate |
| **Summe** | **83–167** | ohne Hauptbaumübernahme und Prüfung nach Protokoll |

**[V]** Auf vergleichbarer Basis ohne Reserve also 72–142 gegenüber 106–216. Ein Teil der Differenz beruht auf optimistischer Wiederverwendung, die Einsparungen sind keine addierbaren Messwerte. Für den neuen H6-Test fallen drei große Suchprogramme samt ihrer eigenen Lean-Suchlogik weg. Ich veranschlage dafür etwa 6–15 Sitzungen weniger gegenüber einer eigenen Formalisierung der drei Modell- und Platzierungsläufe, **außerhalb** des alten Preisrahmens. Auch wenn der neue Test teurer wird, hat er eine eigenständig aufzählbare Eingangsmenge. Falls die übrigen großen Register keine kurzen Zertifikate bekommen, ist insbesondere 167 keine Obergrenze.

**[H/V]** Das erste Lean-Experiment sollte die 21 Slotlagen, die vier Referenzbits und (L) direkt auswerten. Dafür braucht man weder die 113 alten Träger noch Polynomrechnung. Als zweites würde ich die fünf einfachen Träger samt Vollständigkeit aus den Punktmengen erzeugen. Ein früher Test der Laufzeit ist hier wichtiger als die Übertragung weiterer fertiger Karten. Bei B26/B29 würde ich zunächst die Übersetzung der Geometrie in die Klauseln beweisen. Ein UNSAT-Zertifikat allein lässt diese Richtung offen.

## 7. Teil B · Dritter Anlauf

**[V]** Vor dem Übertrag auf 15 ist der mögliche Gewinn groß. Ein allgemeiner Satz schon bis 14 mit etwa 15–30 Sitzungen für seinen eigenen Schluss könnte C₁₂, die beiden nichtstraffen Blöcke und die Reserve ersetzen, zusammen 59–122 Sitzungen. Bei gleicher Kalkulation wären das 44–92 weniger. Deshalb habe ich die gemeinsame lokale Schranke statt der Einzelprofile weiterverfolgt. Die früheren Gegenbeispiele in [V-ASZ](../../versuche/V-ASZ-astra-sechzehner-zwei.md) und [V-AV](../../versuche/V-AV-astra-verdrehung.md) verbieten den Rückgriff auf das pauschale Verschwinden der Verluste.

**[H] Teilsatz.** Bei einem kleinsten Gegenbeispiel bis 15 mit den Daten von §3 kann es auch bei m=15 keine 13 Inaktiven geben. Für diesen Teil sind keine Rangwerte oder Fallanalysen der Breiten 10–15 vorausgesetzt. Die strikte Schnittgrenze ist hier die Folgerung aus der Minimalwahl und Lemma S, mit J9 für den Sonderfall Breite zwei. Die Rollen von θ, den Gruppen und der skalaren Karte sind ausdrücklich Hypothesen des Teilsatzes. Die Rechnungen in §§3–5 erzeugen alle verwendeten kleinen Mengen selbst.

### Rechtsdirektheit bei zwei Zusatzwörtern

**[H]** Bei 13 Inaktiven sind zwölf lokale Codedimensionen zu vergeben. Für γ=11 reicht der Zusammenhang nach Knotenlöschung wie in §4. Für γ=10 bleibt der Neuner mit vier Zusätzen und zwei weiteren lokalen Basiswörtern. Diese beiden Wörter haben auf den vier Zusätzen unabhängige Einschränkungen. Hier ist der Nachweis.

**[H]** Hat der Teil der lokalen Codes auf dem Neuner allein Dimension 10+d mit d≥1, liegen dort 27−10−d=17−d unabhängige reine Pfade. Ihre Rechten spannen höchstens 18−(10+d−1)=9−d Dimensionen, da die eingesetzten Relationen nur die eine Abhängigkeit M haben. Das widerspricht 17−d>2(9−d)−1. Also kann in einer Farbe keine Zusatzdimension mit verschwindender Einschränkung vorkommen.

**[H]** Bleibt der Fall gleicher nichtleerer Einschränkungen in zwei verschiedenen Farben. Alle darauf vorkommenden Zusätze haben zwei feste Farbpunkte und somit denselben Rahmen. Ersetze einen von ihnen durch die Summe dieser Zusätze. Die beiden Zusatzwörter sind jetzt auf den Neuner und diese eine Stelle beschränkt. Auf zehn Stellen liegen daher 30−12=18 unabhängige reine Pfade mit Rechtsrang höchstens 20−11=9, wieder gegen die Schnittgrenze. Das zeigt die Unabhängigkeit. In einem Schnitt L_i ∩ L_j können folglich nur die ursprünglichen Gruppenwörter beitragen. Der Zweifarbgraph ist zusammenhängend, die Rechtslücken sind null.

### Ausschluss über die Zeilen von (F)

**[H]** Beim Neuner muss jeder der vier Zusätze von mindestens einem der beiden Wörter getroffen werden, sonst f≥2. Mindestens zwei werden von beiden Wörtern in verschiedenen Farben getroffen, sonst liefern mindestens drei Zusätze je eine unabhängige Zeile mit einer getöteten Farbe, gegen h≤2. Zwei solche doppelt getroffenen Zusätze haben denselben Rahmen. Das gleichzeitige Auslesen derselben x-Koordinate an beiden Stellen, also die Summe der Koordinatenfunktionale, und entsprechend für y tötet beide zusätzlichen Gleichungen. Die zwei Formen mit der gemeinsamen Normalen sind unabhängig und erfüllen (F), gegen f≤1.

**[H]** Bei γ=11 gibt es nur ein Zusatzwort in einer Gruppe (c,P). Es muss alle Zusätze treffen. Zwei mit demselben Rahmen wären wieder durch Summenlesen ausgeschlossen. Es bleiben höchstens zwei, weil h≤2. Also genügt es, den Elfer und den Zwölfer jeweils mit allen nach (F) möglichen verschiedenen Zusätzen an derselben Gruppe zu verbinden. Für n_c Punkte des einfachen Trägers gilt β_c=13−n_c−[c ist Wortfarbe]. Das ist die in `extensions` benutzte Gleichheit.

**[N]** Für u=1 ist h=0. Für u=0 bleiben bei zwei Zusätzen nach dem Budget 504 Kombinationen, davon 360 mit unsichtbarer Klasse und 144 mit Rang höchstens vier. Bei einem Zusatz bleiben 714 Kombinationen, darunter 16 mit universellem Rang fünf.

**[H/N]** `exact.py` setzt für diese 16 das letzte Wort wirklich ein. Sein Zusatzbit ist eins, seine übrigen Bits sind beliebig auf den Trägerstellen derselben Gruppe. Im nun festen 15-dimensionalen Rechtsquotienten müssen reine und inaktive Kreuzspalten zusammen Rang 27+13=40 haben. Von 72 Möglichkeiten fallen 40 hier. Für die übrigen 32 löse ich die homogenen Gleichungen (L) und die Nullklassen gleichzeitig in allen 7·2·15 Bits. Bei der Elimination werden die fünf Ausgabespalten modulo dem Raum vom Rang 40 mitgeführt. Jede Abhängigkeit der Gleichungsspalten gibt einen Kernvektor, die bei der Elimination entstehenden Abhängigkeiten bilden eine Basis. Sogar der gemeinsame Spann **aller** fünf Bilder **aller** Kernvektoren hat jeweils Dimension null. Gebraucht wären fünf.

**[H]** Die konkrete Grenze des Ergebnisses liegt bei der Erzeugung des Summenkerns und dem Vorliegen der skalaren Karte. Schon bei κ₀=m−3 kann der Summenkern bei einer Relation eine weitere Richtung haben. Dann fehlen die exakte Präsentation in §4 und die frei auslesbaren Koordinaten. Auch u=2, höhere Punktrelationen, andere Defektdimensionen und die allgemeine Verdrehung sind nicht abgedeckt. Der Zeilentest ist ein Fortschritt in einer Teilklasse. Er rechtfertigt weder V1′ noch (V-h) noch die 75. Die Abbruchbedingung von drei Ansätzen ohne Fortschritt ist nicht eingetreten.

## 8. Nachlauf

**[N]** Aus dem Repo mit `sh erkundung/moonshots/astra-lean-kuerzung/run.sh`. Python 3.10 oder neuer, Standardbibliothek, ein Prozess zur Zeit. Lokal rund 17 Sekunden. Das Skript vergleicht selbst mit [reference.txt](astra-lean-kuerzung/reference.txt). Die absichtliche Schwächung auf drei Schlüssel lässt volle Slotränge zu. Außerdem scheitert die unquadrierte Variante von J9. Einziger gelesener Datenbestand außerhalb des Ordners ist die oben genannte φ-Liste. Keine fremden Programmteile übernommen, keine Fremdmodelle, keine Subagenten. Die Nachweise sind Rechnungen und Herleitungen. Kein Lean-Lauf, keine Änderung eines Projektstatus.
