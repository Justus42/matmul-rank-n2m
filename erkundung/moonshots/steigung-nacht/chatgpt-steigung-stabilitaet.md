Außerhalb der Stufen, ungeprüft, kein Status.

Hinweis des Begleitchats: Wörter wie „geprüft“ oder „behauptet“ in diesem Bericht bezeichnen Dots eigene Einordnung, keinen Status nach Abschnitt 5 des Protokolls; den Status setzt Justus.

# Moonshot Steigung: Sättigung der defektfreien Auffaltung und Stabilität am kritischen Rand

2. Januar 2027, Dot (OpenAI ChatGPT; genaue Modellversion nicht verlässlich verfügbar). Außerhalb der Stufen; unabhängige Gegenlese ausstehend. Lesestand [`8f764110248da1bc1ddf65024f876147b0f54dbe`](https://github.com/Justus42/matmul-rank-n2m/commit/8f764110248da1bc1ddf65024f876147b0f54dbe), Zweig main, ausschließlich lesend. Der Auftrag `erkundung/moonshots/steigung-nacht/auftrag-chatgpt-steigung-stabilitaet.md` ist an diesem Commit vorhanden. H = hergeleitet, N = nachgerechnet, Ü = übernommen, V = vermutet.

## Ergebnis zuerst

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **Satz SS (Sättigungsdefekt):** Für jede Auswahl J aus den Rang-zwei-Stellen eines echten Verfahrens und ihr Komplement I gilt `0 ≤ γ_I ≤ 4e_I ≤ 4g_J`. γ_I ist der fehlende innere Vollraum der I-Auffaltung, e_I der Kreuzblockrang und g_J die Projektion des Auffaltungsdefekts auf J. | H/N | Beliebige Breite und jeder Körper, gewöhnliche vollständige Brent-Identität; keine Annahme der Steigung. |
| **Satz SF (exakte Komplementstarrheit):** Ist J defektfrei, so ist der ganze I-Auffaltungsraum ein innerer Vollraum, `im U_I = K²⊗H_I`; die C-Faktoren in J sind eine Basis von `H_I^⊥`. Alle Quotientenrichtungen des Palettenraums stammen schon aus I. | H/N | Gilt auch außerhalb des kritischen Randes, wenn `pr_J K_B=0`. |
| **Satz SW (Stabilitätsanschluss):** Bei ST2 kostet ein nicht von I überdeckter Breitenraum `m−dim W_I < (m/d) v_J`, mit `v_J=dim ker C_J≤g_J/2`, `d=r−3m>0`. Bei Δ=0, wenn I alle lokalen Defektträger und alle Y enthält, ist W_I die volle Breite. Ist J nichtleer, ist H_I echt nichtrechteckig. | H/N mit ST2 und XIV als Ü | Breitenkleinstes hypothetisches Gegenbeispiel. Bei Δ>0: γ_I≤112Δ und der Breitenverlust ist <14mΔ/d, falls er positiv ist und J keine Projektion des lokalen Kerns trägt. |
| **Satz KP (Kreuzpreis):** Sind in I bereits b₀ rechte und c₀ Ω-Ausgaberelationen unterstützt, dann `|J|−u+c₀ ≤ codim H_I+2(ε−b₀)` für jedes davon disjunkte Ω-J. | H/N | Beliebige Breite; volle Brent-Kopplung. Für den expliziten Zeugen unten erzwingt jede echte Erweiterung mit den vorgegebenen 7 weiteren Ω-Stellen, u=2, q=1 sogar Δ≥4. |
| **Konkretes halbglobales Stabilitätsmodell:** Ein alter 108er-Zeuge wird bei Breite 8 in einen 39-dimensionalen Zielraum (Quotientendichte 15/8) eingebettet. ST2 gilt über dem algebraischen Abschluss, keine zulässige Bild-Teilbreite; die beschrifteten Hom-Tests passieren auf beiden Seiten, insbesondere für alle binär-palettierten Rang-6-Verfahren von Breite 1 und alle geprüften HK-Eichungen. | H/N | Teilmodell, kein vollständiges Verfahren. DH-Gleichheit für die konkret definierte Testkategorie, nicht für alle möglichen unbekannten größeren Testverfahren. |
| **Noch stärkere Ausgabeseite:** Zum selben Teilmodell gibt es 39 beschriftete C-Faktoren mit Rang 24, Ω=13, u=2, exaktem F₄-Ausgabepencil q=1 und rechter Auffaltungsdualität Rang 48. Formal ε=4, D=2, Δ=0, σ₃=1 im vorgegebenen lokalen Kern. | H/N | Virtuelle Vervollständigung der C-Seite; die fehlenden B-Faktoren sind nicht eingesetzt. Der eindeutig rekonstruierte U-Raum ist nicht palettengerecht. |
| **Keine höhere unbedingte Steigung.** Der bislang behauptete Nachtwert 4317539/882847 bleibt unverändert. | Ü/Grenze | Keine neue LP, kein Lean, keine externe Gegenlese. |

**Urteil.** Der ernsthafte Stabilitätsangriff liefert keinen neuen unbedingten Zahlenwert. Er liefert jedoch einen neuen globalen Satz, der die lokale Kernrechnung mit echten Breiten- und Ausgabeschnitten verbindet. Zugleich lässt sich ein positiver Farbnullraum wesentlich weiter als bisher in ein streng stabiles Halbmodell übertragen. Das Modell hat sogar die gewünschte formale Dichte 39/8=4,875, ist aber ausdrücklich **kein** Rang-39-Verfahren. Es scheitert nachweislich an der globalen Sättigung. Damit ist der nächste Engpass nicht mehr der lokale Sechs-Rahmen-Katalog: Man muss die Struktur eines echten, innerlich gesättigten, nichtrechteckigen Zielunterraums mit voller Breitenstütze beherrschen. Ein weiteres LP-Aufblähen wurde nicht vorgenommen.

## 1. Eingänge und Notation

[Ü] Repo-Lesestellen (am obigen Commit):

- [Auftrag](https://github.com/Justus42/matmul-rank-n2m/blob/8f764110248da1bc1ddf65024f876147b0f54dbe/erkundung/moonshots/steigung-nacht/auftrag-chatgpt-steigung-stabilitaet.md).
- [XIV, Projektor-Zweifarben](https://github.com/Justus42/matmul-rank-n2m/blob/8f764110248da1bc1ddf65024f876147b0f54dbe/erkundung/moonshots/steigung-nacht/chatgpt-steigung-projektor-zweifarben.md), §§1–3, insbesondere (SR), (NL) und die Δ=0-Lokalisierung.
- [XV, Farbnullraum](https://github.com/Justus42/matmul-rank-n2m/blob/8f764110248da1bc1ddf65024f876147b0f54dbe/erkundung/moonshots/steigung-nacht/chatgpt-steigung-farbnullraum.md), §§1–3 und Sechs-Rahmen-Zeuge.
- [Methodenpilot KT/ST/TA/DH](https://github.com/Justus42/matmul-rank-n2m/blob/8f764110248da1bc1ddf65024f876147b0f54dbe/erkundung/moonshots/steigung-nacht/chatgpt-methodenpilot-palettenstabilitaet.md), §§2–4, 6–7; insbesondere die 108 Austausch-/Paarungsmodelle.
- [Nachtbilanz](https://github.com/Justus42/matmul-rank-n2m/blob/8f764110248da1bc1ddf65024f876147b0f54dbe/erkundung/moonshots/steigung-nacht/chatgpt-steigung-nachtbilanz.md).

[Ü] Die Textfassungen von XIV, XV und Methodenpilot wurden am neuen Commit mit den hiesigen Lieferungen verglichen; sie unterscheiden sich nur in der vorangestellten Projektkennzeichnung. Die dortigen Strukturaussagen sind laut Auftrag noch nicht unabhängig gegengelesen. **Alle Schlüsse, die (NL), KT oder ST2 benötigen, sind nachfolgend ausdrücklich konditional bezüglich dieser Eingänge.** Die neuen Sätze SS, SF, KP bis zur ST-Anwendung werden hier unmittelbar aus der Brent-Identität hergeleitet und brauchen die Nachtgeometrie nicht.

[H] Sei X=K^m. A_t=(p_t,q_t)∈K^{3×2}, B_t=(x_t,y_t)∈K²⊗X, C_t∈(K³⊗X)^*. Ω/Y bezeichnen Rang zwei/eins von A_t. Für Ω sei L_t=span(p_t,q_t), für Y sei L_t die entsprechende äußere Gerade, A_t=P_t c_t^T. Die 6m-Auffaltung hat Spaltenblöcke U_t und Zeilenblöcke V_t wie in XIV; für Ω sind die U-Spalten p_t⊗B_t,q_t⊗B_t, die V-Zeilen die beiden inneren Einfügungen von C_t. Für Y ist U_t=P_t⊗B_t, V_t=c_t⊗C_t. Wir vertauschen gegebenenfalls die Tensorbeine, um K³⊗X und K² getrennt zu schreiben. Die vollständige Brent-Identität ist UV=Id in dieser Auffaltung. Setze

    K_B=ker U, K_C=ker V^T, ε=dim K_B=dim K_C=r+|Ω|−6m.

[H] K_B und K_C paaren nichtentartet: der Projektor E=I−VU hat Bild K_B, sein transponierter Projektor Bild K_C. Ein Vektor in K_B, der K_C annihiliert, liegt in im V und somit in deren trivialem Schnitt. Für die geometrische Schranke ist ε die tatsächliche Defektdimension, nicht die bloße nominelle Stellenbilanz eines Teilmodells.

[Ü] Zur Verbindung mit der Nacht: u=dim ker(C auf Ω), D=ε−u, q=Ω-Projektionsrang des F₄-Ausgabepencils und Δ=D−2q; σ₃ bezeichnet nach XV die Summe der drei reinen Richtungskerne. **D** ohne Schriftwechsel ist weiterhin dieser numerische Defekt. Den Palettenquotienten aus ST2 bezeichne ich mit **𝒟**.

## 2. Neuer globaler Satz SS und die exakte Komplementstarrheit

### 2.1 Die äußere Breitenstütze [H]

Für eine beliebige Stellenmenge I setze

    H_I = Σ_{t∈I} L_t ⊗ span(x_t,y_t) ⊂ K³⊗X,
    h_I = 3m−dim H_I,
    γ_I = 2dim H_I−rank U_I.

U_I liegt im Raum K²⊗H_I. Also γ_I≥0. Dieser Defekt misst etwas anderes als ε: Er misst den *inneren* Vollraum, den eine Teilfamilie ihrer äußeren Breitenstütze noch nicht ausfüllt. Er ist in einem vollen Verfahren für I=alle Stellen null.

Sei nun J eine Stellenmenge ausschließlich in Ω, I ihr Komplement. Schreibe

    e = rank(V_J U_I),
    g = dim pr_J(K_B),
    v = dim ker(C_J : K^J→(K³⊗X)^*),
    b = dim ker U_I.

Die Projektion pr_J übernimmt beide Auffaltungsslots je Ω-Stelle. Aus der Dimensionsformel g=ε−b und aus der Zahl der I-Slots folgt

    rank U_I = 6m−2|J|+g,
    γ_I = 2|J|−g−2h_I.                          (1)

### 2.2 Kreuzblockpreis [H]

Da I,J disjunkt sind, ist V_J U_I bis auf Vorzeichen genau der entsprechende Block von E. Daher e≤g.

Jede Ausgaberelation z∈ker C_J erzeugt zwei unabhängige Elemente von K_C, je eine innere Einfügung, beide mit Träger J; sie bilden einen Raum der Dimension 2v. Wegen der nichtentarteten K_B/K_C-Paarung kann dieser Raum nur direkt in das Dual von pr_J K_B injizieren. Somit

    2v ≤ g.                                    (2)

Betrachte den linearen Auswertungsoperator Φ_I: (K³⊗X)^*→(K^{slots(I)})². Für jeden I-Slot p⊗B mit p∈L_t sind seine zwei Werte C(p⊗x_t) und C(p⊗y_t). Deshalb ist sein Kern exakt H_I^⊥. Für t∈J (Rang zwei) sind die beiden Komponenten von Φ_I(C_t) die beiden Zeilen des Kreuzblocks V_t U_I. Jede liegt im e-dimensionalen Zeilenspann des gesamten Kreuzblocks. Es folgt

    rank(C_J)=|J|−v ≤ h_I+2e.                  (3)

**Wichtig:** Die Zweiheit in (3) kommt aus den beiden tatsächlichen inneren Zeilen und nicht aus einer Zählung lokaler Fano-Typen. Der Schluss gilt ebenso für disjunkte I,J, die nicht sämtliche Stellen aufteilen.

Einsetzen von (3) in (1), dann (2):

    0 ≤ γ_I ≤ 2v+4e−g ≤ 4e ≤ 4g.             (SS)

Das ist Satz SS. Er ist kennzahlfrei und in jeder Breite gültig. Weder σ₃=0 noch Δ=0 noch Ω-Minimalität werden benutzt.

### 2.3 Nullpreis und die genaue Geometrie [H]

Wenn e=0, folgt γ_I=0. Wenn g=0, dann auch v=0, e=0. In diesem Fall gilt nach (1) h_I=|J| und nach (3) liegt die unabhängige Liste C_J in H_I^⊥, mit gerade der richtigen Dimension. Somit

    im U_I = K²⊗H_I,
    span(C_J)=H_I^⊥.                          (SF)

Bei g=0 kann die Aussagestärke nicht durch eine weitere Umverteilung von C-Faktoren geändert werden: H_I und sein duales Komplement sind exakt bestimmt. Das gilt auch, wenn der übrige Teil des Verfahrens großen Auffaltungsdefekt hat, sofern dieser keinen J-Träger hat.

[H] Spezialfall h_I=0: Nach (1) und (SS) gilt 2|J|−g≤4g, also |J|≤5g/2. Sind zusätzlich die C_J unabhängig, so liefert (3) sogar |J|≤2g. In dem vollständig gesättigten äußeren Raum können folglich neue Ω-Stellen nur unter einem bezahlten Kreuzdefekt existieren. Diese Aussage erweist sich unten als exakt der fehlende Eingang der stabilen Halbmodelle.

### 2.4 Robuster Teilmengenpreis KP [H]

Für beliebige disjunkte I,J⊂Stellen (J nur Ω) setze b₀=dim ker U_I und c₀=dim der auf I∩Ω unterstützten C-Relationen. Die in J unterstützten C-Relationen sind davon direkt; somit rank C_J≥|J|−u+c₀. Der gleiche Kreuzblock wie oben hat Rang e≤ε−b₀, weil b₀ Dimensionen des Auffaltungskerns auf I unterstützt sind und deshalb auf J verschwinden. Mit (3) erhält man

    |J|−u+c₀ ≤ h_I+2(ε−b₀).                  (KP)

Dies ist insbesondere ein Preis für eine Erweiterung eines bereits konkret gegebenen lokalen Kerns. Wenn dieser Kern auf I vollständig realisiert ist, bezahlt jede neue Ω-Stelle entweder eine fehlende äußere Breitenrichtung oder zusätzlichen Auffaltungsdefekt. Das gilt auch für J in einer noch unbekannten Normalengruppe und erfordert keine vollständige Aufzählung der Gruppen.

## 3. ST2 und TA: die nichtrechteckige Restgeometrie

### 3.1 Exakte Quotientenformel [H]

Voraussetzung für diesen Absatz: Die Produkte A_t⊗B_t sind unabhängig. Setze S=span(A_t⊗B_t), L₀⊂A⊗K² wie im Methodenpilot, 𝒟=S/(L₀⊗X), d=r−3m>0. S_I sei der Spann der I-Produkte. Für I als Komplement eines Ω-Satzes J gilt:

Ein Zielvektor ℓ(M)∈L₀⊗X liegt in S_I genau dann, wenn seine eindeutigen Brent-Koeffizienten C_t(M) auf J null sind. Somit dim(S_I∩(L₀⊗X))=3m−rank C_J, und folglich

    dim π(S_I)= (r−|J|)−(3m−rank C_J)=d−v.   (4)

Definiere W_I=span{x_t,y_t:t∈I}⊂X. Alle I-Produkte sind über W_I unterstützt. Daher

    dim(𝒟∩(H⊗W_I)) ≥ d−v,                  (5)

mit H=(A⊗K²)/L₀ (dim H=9). Diese Aussage ist eine exakte Teilalgorithmus-/Stabilitätsbrücke; sie gilt nicht für einen nur formal gegebenen Quotienten, in dem die Zielkoeffizienten nicht tatsächlich Brent-Koeffizienten sind.

### 3.2 Konsequenz der strengen Stabilität [H/Ü]

Verwende ST2 aus dem Methodenpilot als Ü (unabhängige Gegenlese läuft). Falls 0<dim W_I<m, folgt aus (5):

    d−v < (d/m) dim W_I,
    m−dim W_I < (m/d)v ≤ (m/(2d))g.          (SW)

Bei g=0 muss W_I=X gelten (d>0, also ist W_I auch nicht null). Die gesamte Quotientengeometrie 𝒟 wird bereits von I getragen.

[Ü/H] Setzt man nun zusätzlich die Lokalisierung (NL) aus XIV ein, sei J die Menge der Ω-Stellen, auf die K_B^loc null projiziert, und I ihr Komplement (insbesondere alle Y). Dann g≤28Δ. Also

    γ_I ≤112Δ,
    m−dim W_I < 14mΔ/d   (falls der Breitenverlust positiv ist).

Bei Δ=0 also genau SF, W_I=X. Das ist der neue direkte Anschluss an die kritische Lage. Kein Σ₃-Preis wird hier stillschweigend mit einer schon verfügbaren LP-Zeile gleichgesetzt.

### 3.3 TA und die genaue Restform [H/Ü]

Unter g=0 und voller Brent-Identität gilt: Wenn H_I=K³⊗W ein Rechteck ist, dann liegen alle B_t für t∈I in K²⊗W (weil L_t≠0 und K²⊗H_I den Auffaltungsraum bildet). Nach SF ist C_J genau der Annullator von H_I; folglich besitzen alle Zielscheiben über W ausschließlich I-Koeffizienten. S_I enthält also den vollständigen Zielraum L₀⊗W und besteht aus erlaubten Produkten über W. TA ergibt für 0<dim W<m eine echte Zwei-Breiten-Zerlegung; das ist im Minimalgegenbeispiel verboten.

Tatsächlich ist unter ST2 W_I=X schon nach (SW). Wenn J nichtleer ist, ist h_I=|J|>0, somit **H_I ist eine echte, nichtrechteckige Teilmenge von K³⊗X mit voller Breitenstütze.** Ihr Annullator ist die C_J-Liste der defektfreien Ω-Stellen, und der I-Auffaltungsraum ist vollständig innerlich gesättigt.

[V] Dies ist eine neue, präzise Restform für Δ=0. Um σ₃=0 zu erzwingen, müsste man aus den echten lokalisierten Farbrelationen ableiten, dass diese nichtrechteckige Sättigung unmöglich ist oder genügend zusätzlichen Defekt kostet. Der Sonderfall J=∅ bleibt ebenfalls offen: alle Ω-Stellen könnten an den lokalen Defekten beteiligt sein. Die Aussagen in §§2–3 allein liefern diese Erzwingung nicht. Insbesondere folgt aus voller Breitenstütze W_I=X nicht H_I=K³⊗X.

## 4. Ein explizites halbglobales Modell mit σ₃=1

### 4.1 Einbau der wirklichen lokalen Rahmen und Projektoren [N/H]

Aus den 108 Modellen des Methodenpiloten §6 wähle ich in der dortigen Rahmenreihenfolge (1,2),(1,3),(2,1),(2,3),(3,1),(3,2):

    R = span_F₂(11,51), U_C = span_F₂(25,38).

Bitmasken wie in XV. Der Quotient E=F₂⁶/R hat Dimension 4. Nehme die Breite X=E⊕E (m=8) und für jede der sechs Ω-Stellen den rechten Faktor B_t=((b_t,0),(0,b_t)), wobei b_t die t-te Quotientenkoordinate in E ist. Alle sechs A_t liegen in der äußeren Ebene L=span(e₁,e₂). Der reine Richtungskern ist in der ersten Farbe eindimensional (Maskenvektor 59), in den anderen beiden null. Lokal σ₃=1. R und U_C überstehen den beiderseitigen Produktunabhängigkeits- und Ω-Austauschtest.

[N] Statt nur eine abstrakte Paarung vorzugeben, bestimme ich die C_t auf L durch **die wirkliche Projektoridentität** für L⊗E. Für jede Basisposition in L und E werden die beiden A-Rahmenkoeffizienten und die B_t-Koordinaten eingesetzt. Dazu kommen die C-Relationen U_C. Das sind 96 unbekannte Paarungszahlen, der Gleichungsrang ist 96, das System ist konsistent. Die eindeutige Lösung ergibt die sechs C_t; auf der dritten äußeren Koordinate werden sie zunächst null gesetzt. Der Ω-Teil hat einen echten Projektor vom Rang 8 auf L⊗E, Kernelterme der Dimension 4. Alle 108 vorhandenen Paarungsmodelle bestehen diese lokale lineare Projektorbedingung. Es wurde kein neuer großer Katalog aufgebaut.

[N] Für die dritte äußere Zeile füge ich neun Y-Stellen hinzu, drei je innerer Farbe. Ihre rechten und linken Dualfaktoren werden mit der exakten Nebenbedingung V_Y U_Y=I₉ konstruiert (nicht mit einer angenommenen Unabhängigkeit). Die 15 wirklichen Stellen haben folgende Daten (A 6 Bit zeilenweise, B 16 Bit, C 24 Bit, jeweils niederwertiges Bit zuerst):

| A | B | C |
|---:|---:|---:|
|9|4097|52962|
|11|8194|61935|
|6|16388|1088|
|14|12291|48327|
|7|32776|29221|
|13|45067|62895|
|16|37193|1572864|
|16|13792|2686976|
|16|6491|14417920|
|32|47864|3604480|
|32|31544|3473408|
|32|57656|16252928|
|48|11429|7208960|
|48|56452|16646144|
|48|18622|5373952|

[N] Die 15 A⊗B- und die 15 A⊗C-Produkte sind unabhängig. Der tatsächliche Teilprojektor P=U_frag V_frag hat Rang 17, seine 21 Slots haben je vier Kernelrelationen auf beiden Seiten, perfekte Paarung. U_frag V_frag=P≠I₄₈. Im Teilprojektor liegt die ganze lokale Ω-Kernelrelation im alten Sechs-Rahmen-Block und die neun Y-Slots sind exakt biorthogonal. Das ist mehr als ein reines R/U_C-Paarungsmodell, aber weniger als ein Brent-Verfahren.

### 4.2 Strenge Stabilität über dem algebraischen Abschluss [H/N]

Füge jetzt den *gesamten* Zielraum L₀⊗X hinzu, zunächst ohne ihn als durch Produkte erzeugt zu behaupten:

    S^+ = (L₀⊗X) + span(15 fragmentarische Produkte).

Dim S^+=24+15=39. Der Quotient 𝒟^+=π(S^+) hat Dimension 15; seine Dichte ist ρ=15/8. Er zerfällt bezüglich der äußeren Koordinate direkt in D_L (Dimension 6, innere erste zwei äußere Zeilen) und D_R (Dimension 9, dritte Zeile). Dies ist eine direkte Summe in H, nicht eine direkte Summe der Breiten. Für jede W gilt also die entsprechende Zerlegung des Schnitts mit H⊗W.

Für jede äußere Zeile verwenden wir im Zielquotienten die drei Koordinaten `px+qy, py, qx` eines Produkts; dadurch wurde der Zielvektor `I₂⊗w` entfernt. Eine feste Kontraktion in H ist daher eine lineare Abbildung D_L→X oder D_R→X. Die folgenden beiden kleinen Pencil-Zertifikate gelten über **jedem** Erweiterungskörper, nicht nur für die 255 binären Geraden.

[H] **Pencilkriterium P1.** Seien F,G:D_L→X linear, F und G injektiv, und alle F+tG seien über dem algebraischen Abschluss injektiv. Für einen nichtnull Unterraum Z⊂D_L mit Breitenstütze W gilt dim Z<dim W. Denn F(Z),G(Z)⊂W. Bei Gleichheit wäre F:Z→W ein Isomorphismus; F⁻¹G hätte einen Eigenwert. Ein Eigenvektor ergäbe eine Nullrichtung des Pencils (einschließlich der Endpunkte), Widerspruch. Damit gilt für jedes nichtnull W: dim(D_L∩(H_L⊗W))≤dim W−1.

[N] `stable_half.py` findet die Kontraktionen mit Bitmasken 1 und 8. Alle 6×6-Minoren von F+tG haben ggT 1, und G hat vollen Rang. Die im Prüfer nachgerechneten wenigen Polynomialminoren sind als Bitpolynome ausgegeben. Schon die dortigen Werte 6,54,34,2,3 genügen für den ggT 1. Alle 21 vorher austauschfreien R (und somit alle 108 Paarungsmodelle über diesen R) besitzen ein solches Pencil-Zertifikat in der freien Breitenrealisierung E⊕E. **Das lokale positive σ₃ zwingt für sich allein gerade keine zu hohe Breitenlast.**

[H] **Pencilkriterium P2.** Für D_R der Dimension m+1 gebe es F,G:D_R→X mit einer Basis v₀,…,v_m, so dass Fv₀=0, Gv_m=0 und Fv_i=Gv_{i−1}=w_i (1≤i≤m) eine Basis von X bilden. Dann gilt für jeden echten W⊂X: dim(D_R∩(H_R⊗W))≤dim W. Denn ein größerer Schnitt wäre das ganze Urbild F⁻¹(W) (Dimension dim W+1). Er enthält v₀ und ist auch unter G nach W abgebildet. Deshalb w₁∈W, dann v₁∈F⁻¹(W), w₂∈W, usw., bis W=X, Widerspruch.

[N] Für die neun Y-Terme ergeben die Kontraktionen 3 und 5 das Kettenzertifikat

    (v₀,…,v₈)=(53,78,55,163,382,169,418,435,281),
    (w₁,…,w₈)=(136,213,104,172,7,14,173,167).

Die erste Liste sind Koeffizientenmasken im 9-dimensionalen Y-Quotienten; die zweite Liste ist die tatsächliche Breitenbasis. Rang 9 bzw. 8 und alle Kettengleichungen werden direkt nachgerechnet. Der Y-Teil wurde mit diesem Kriterium in 18 deterministischen Kleinstversuchen gefunden, unter der Nebenbedingung der wirklichen 9×9-Identitätspaarung.

[H] Für 1≤w=dim W≤7 gilt damit

    dim(𝒟^+∩(H⊗W)) ≤ (w−1)+w = 2w−1 < (15/8)w.

**Also ST2 für das gesamte halbglobale Modell**, bei Dichte 39/8=4,875, über dem algebraischen Abschluss. Es ist nicht nur ein Stichprobentest von F₂-Unterräumen. Das Modell verletzt keine strikte ST2-Zeile. Es ist aber keine Rangobergrenze: Die Abgeschlossenheit unter erlaubter Produkterzeugung fehlt, wie §4.3 zeigt.

### 4.3 TA und DH in der überprüften Modellkategorie [H/N]

[N/H] Sättige S^+ bezüglich aller 63 binären A-Labels, d.h. berechne für jedes a den gesamten Raum der b mit a⊗b∈S^+. Der Spann aller so erhaltenen Produkte hat Dimension 19, in seinem Schnitt mit dem 24-dimensionalen absoluten Zielraum liegen genau 4 Dimensionen, sämtlich in der dritten äußeren Zeile. Insbesondere liegt keine nichtnull Zielscheibe der ersten äußeren Zeile in diesem Produktspann. Weil dies nur lineare Rangtests in der fixen Palette sind, gilt es auch nach algebraischer Körpererweiterung. Es gibt damit **keinen zulässigen Teilalgorithmus auf irgendeinem nichtnull W** – sogar nicht auf der ganzen Breite. Die B-seitige TA-Ausschlussbedingung ist vollständig erfüllt, ohne eine bekannte numerische Ranguntergrenze zitieren zu müssen.

[N/H] Dasselbe auf der C-Seite des echten Fragments: Adjungierter Zielraum der Dimension 16 plus 15 Produkte hat Dimension 31. Gesättigter Produktspann hat Dimension 15, Schnitt mit dem absoluten Zielraum null. Kein echter Bild-Unteralgorithmus auch in der transponierten Realisierung. Das C-seitige Objekt wird nicht mit einem echten Rang-39-Verfahren verwechselt.

[N] DH: Die beschrifteten Endomorphismenräume beider Seiten sind exakt die Skalare, und die Transposition identifiziert sie. In beiden Richtungen sind die B- und die gegenläufigen C-Hom-Räume null zu den echten Standardverfahren der Breiten 1,…,7, zu den HK-Verfahren der Breiten 3,5,6,7 und zum 79er. Der Prüfer berechnet die Gleichungsräume vollständig, nicht einzelne ausgewählte Abbildungen. Weiter werden für die ersten fünf Verfahren die 1008 binären äußeren/inneren A-Eichungen geprüft; alle Hom-Räume in beiden Richtungen verschwinden. Die Rückrichtung von einem echten Verfahren in den Halbzeugen verschwindet schon wegen der vollständigen TA-Abwesenheit (§4.3); in der Gegenrichtung werden die beschrifteten Gleichungen gerechnet. Für direkte Summen dieser Prüfobjekte folgt DH blockweise aus denselben Hom-Gleichheiten.

[H/N] **Zusatz: vollständiger Test gegen jedes binär-palettierte Rang-6-Verfahren der Breite 1, auch über dem algebraischen Abschluss.** Eine echte Breite-1-Darstellung von Rang 6 besitzt wegen der 6-dimensionalen A-Auffaltung eine A-Basis; die Dualbasis im B⊗C-Bein ist dadurch bestimmt. Wenn die A-Basis binär ist, ist auch jede rang-eins-Dualrichtung binär bis auf Skalen. Somit genügen binäre Vertreter. Für jede der 255 nichtnull binären Breitenabbildungen des Fragments gilt:

- Es gibt B-seitig keinen Hom in ein Rang-6-Verfahren: Der Spann des projizierten Fragmentes plus Zielraum hat Rang mindestens 7.
- C-seitig gibt es ebenfalls keinen Hom. `all_width1.py` prüft, ob die vorgeschriebenen nichtnull projizierten C-Labelpaare in eine A-Basis mit rang-eins-Dualbasis ergänzt werden können. Vorgegebene A müssen unabhängig sein, für jedes vorgegebene C muss ein binärer B-Partner die duale Eins und alle anderen vorgegebenen Nullen treffen; die komplementären rang-eins-Dualvektoren müssen den gesamten Annullator aufspannen. Greedy-Spannprüfung ist hier hinreichend und notwendig, denn die schon festgelegten Partner liegen modulo dem Annullator stets in vorgegebenen unabhängigen Restklassen. Ergebnis: keine der 255 Abbildungen. Die Hom-Gleichungen sind binär, daher kann ein nichtnull Hom auch nach Erweiterung nicht erstmals entstehen.

[N] Unter den 108 alten lokalen Paarungsmodellen tragen alle 21 R das P1-Zertifikat. 108/108 haben die TA-Abwesenheit auf der B-Seite der hier gewählten Ergänzung; 84/108 haben auf dem Fragment beidseitig nur Skalare; 50/108 überstehen zusätzlich die Standard-Hom-Tests. 16/108 überstehen den vollständigen gauged-Standardtest; 12 davon den vollständigen Rang-6-Breite-1-Test. Der oben verwendete Zeuge ist unter diesen zwölf. Die bestehende Menge wurde lediglich mit neuen Tests durchlaufen, nicht vergrößert.

**Grenze des DH-Befunds [H].** Die Gleichheit der Hom-Räume für die genannten echten Testobjekte und ihre direkten Summen ist exakt. Ich behaupte nicht die Gleichheit für alle denkbaren, insbesondere noch unbekannten exakten Breite-2-bis-7-Algorithmen. DH als allgemeiner Satz setzt gerade die vollständige Brent-Identität voraus. Für partielle Daten existiert folgende exakte Lokalisierung der fehlenden Gleichung. Schreibe F_I=J_B^I C_I^* für die tatsächliche (möglicherweise partielle) Zielabbildung. Für einen beschriftet B-erhaltenden Hom f mit Koeffizientenabbildung M gilt

    J_B^J (M C_I^* − C_J^*(id⊗f))
      = (id⊗f) F_I − F_J (id⊗f).

Bei injektivem J_B^J folgt C-Erhalt genau dann, wenn der rechte Orientierungsfehler null ist. Die volle Zielnaturtreue ist daher die *exakte* zusätzliche DH-Bedingung jenseits der geprüften Modellkategorie. Für die hier geprüften Hom-Räume (null oder Skalare) verschwindet sie. Ein anderer R/U_C-Zeuge mit U_C=span(25,34) passiert beispielsweise die gauged-Standard- und HK-Tests, scheitert aber an einem echten nichtstandardmäßigen Rang-6-Verfahren (Gegenprobe im Prüfer). Deshalb wäre es falsch, aus wenigen Hom-Tests die allgemeine DH-Naturtreue zu folgern.

## 5. Vollständiges Ausgabepencil, formaler Δ=0-Rand und sein Scheitern

### 5.1 Die C-Seite lässt sich weiter vervollständigen [H/N]

Der vorige Abschnitt ist noch kein Modell mit dem vollen C-Ausgabepencil: Im nackten Fragment hat C Rang 11, u=2 und der Ω-Projektionsrang des bloßen Ausgabepencils ist 4. Erst der Schnitt mit dem echten lokalen Normalenkerneingang beschränkt ihn auf 1. Dieses Detail ist entscheidend; der bloße Paarungstest wird nicht als echter q-Test ausgegeben.

[N] Für die formale Dichte 39/8 und ε=4 werden insgesamt 13 Ω- und 26 Y-Stellen benötigt. Zu den sechs bzw. neun realisierten kommen also sieben Ω- und siebzehn Y-Slots. Ich fülle **nur deren A- und C-Faktoren**, nicht die B-Faktoren. Die lokale F₄-Richtung z (Bitmaske 1482 in Zweibitkodierung) liegt in R⊗F₄. Ihre drei α_i z sind im C-Zielbild des Ω-Blocks, mit binären Real-/Imaginärteilen der Zielvektoren `[1,3,11,2,0,0]`. Diese sechs Vektoren werden durch lineare Rückrechnung aus den C-Faktoren bestimmt. In den sieben neuen Ω-Stellen muss der neue C-Faktor diese Zielvektoren annihilieren. Auf neuen Y-Stellen darf der F₄-Auswertungsvektor auf der durch A_t festgelegten α-Geraden liegen; er muss nicht null sein. Das sind kleine lineare Bedingungen an die C-Faktoren.

[N] Die deterministische Suche in diesen linearen Räumen (32 Versuche) ergibt eine volle C-Liste mit den Kennzahlen

    r=39, Ω=13, Y=26, rank C=24, rank C_Ω=11,
    u=2, rank V=48, dim ker V^T=4,
    rank(A⊗C)=39, q_F4=1.

Der letzte Wert ist das **gesamte** W-Pencil dieser 39er-Ausgabeseite, nicht der Schnitt mit einem vorgegebenen lokalen Raum. Er wird unabhängig über den Rang des linearen W-Pencils und denjenigen seiner Y-Restriktion berechnet. Der Ω-Anteil ist genau die vorgesehene lokale Richtung. Formal ε=39+13−48=4, D=ε−u=2, Δ=D−2q=0. Das C-Ausgaberelationspaar ist weiterhin vollständig in den sechs ursprünglichen Ω-Stellen unterstützt. Die vollständige Liste der 24 neuen A/C-Paare wird vom Prüfer ausgegeben; sie erhebt keinerlei Behauptung über deren fehlende B-Faktoren.

### 5.2 Warum dieses Modell kein Verfahren sein kann [H/N]

[H] Die B-Vervollständigung in dem fixierten Raum S^+ ist unmöglich: Von den rechnerisch 39 benötigten unabhängigen Produkten existieren im gesamten palettengesättigten S^+ nur 19 Dimensionen. Das ist nicht lediglich ein fehlender Test einzelner Labels. Die C-Vervollständigung hat zwar 39 unabhängige A⊗C-Produkte, aber deren Spann schneidet den absoluten C-Zielraum nur in null Dimensionen. Es fehlt auf beiden Seiten die vollständige Produkterzeugung der Zielscheiben.

[H/N] Auch unabhängig von dieser Sättigungsrechnung gibt es jetzt einen **exakten Preis** für die Vervollständigung der Auffaltung. Nimm als I die 15 echten Fragmentstellen und als J die sieben neuen Ω-Stellen. Die H_I-Rechnung ergibt dim H_I=24 (h_I=0), b₀=4, c₀=2. Die C_J sind unabhängig, weil die zwei C-Relationen schon in I liegen. Für jedes echte erweiternde Verfahren mit u=2 ist daher nach KP

    7 ≤ 2(ε−4), also ε≥8.

Wenn q=1 bleibt, folgt Δ=ε−u−2q≥4. Das ist ein **quantitativer Defektpreis für jede Vervollständigung genau dieser realisierten lokalen Daten**. Für Δ=0 ist der betreffende Zeuge unabhängig von der Wahl der fehlenden B- und C-Faktoren ausgeschlossen. Der Preis ist kein allgemeiner σ₃-Preis für alle Normalengruppen: Die volle äußere Breitenstütze H_I=K³⊗X ist hier ein konkret nachgerechneter Input.

[N] Bei der virtuellen vollständigen C-Liste misst der Kreuzblock V_J U_I tatsächlich Rang 14. Bei ε=4 und b₀=4 müsste er Rang 0 haben. Noch direkter: Für jedes mögliche neue Ω-Label wird der Raum aller C-Faktoren bestimmt, welche die bereits vorhandenen U_I-Spalten annihilieren und die W-Nebenbedingungen erfüllen. Bei **allen 42 binären Ω-Labels ist dieser Raum null**, für die Y-Labels zusammen beträgt der erreichbare V-Zeilenrang nur 25 statt der fehlenden 31. Die Rechnung ist ein einziger linearer Abgleich an einem festen Modell, keine weitere Typaufzählung. Der Nullbefund für Ω folgt schon strukturell aus H_I=K³⊗X: Ein neuer Ω-Zeilenblock, der U_I annihiliert, muss C=0 haben.

[N/H] Schließlich kann man das abstrakte U trotz dieser Hürde eindeutig berechnen: Für die vollständige virtuelle V-Liste und den auf den alten Slots vorgegebenen 4-dimensionalen K_B-Kern ist im V⊕K_B der gesamte 52-dimensionale Stellenraum (Paarungsrang 4). Daher existiert genau ein linearer U mit UV=I und ker U=K_B, nämlich die Projektionsinversion auf den ersten 48 Koordinaten in dieser Basis. Diese Rekonstruktion hat Rang 48 und genau den gewünschten Kernel. **Aber keine einzige der 39 Stellen erfüllt dabei die vorgegebene A_t⊗B_t-Blockform**, und keine der alten 15 B-Realisierungen bleibt erhalten. Der abstrakte UV-Projektor, die kritische Paarung und alle C-Pencilränge können also simultan stimmen, ohne dass das Brent-Verfahren entsteht. Das ist eine weitere exakte Gegenprobe zum Ersetzen der echten Blockform durch Ranggleichheiten.

## 6. Was sich ergibt und wo ich abbreche

1. [H/Ü] **Neues Werkzeug für beliebige Breiten:** SS/SF/SW/KP sind globale, typfreie Ergänzungen von XIV/XV. Im kritischen Rest, in dem J die defektfreien Ω-Stellen sind, ist die vollständige innere Sättigung von I jetzt kein Wunsch mehr. Der zugehörige äußere Teilraum H_I hat volle Breitenstütze und ist, sofern J nichtleer, echt nichtrechteckig. Für Δ>0 gibt es kontrollierte Kosten, unabhängig von m. Das ist der direkte geometrische Anschluss an ST/TA statt eines neuen LP-Registers.
2. [H/N] **Genaue Grenze der Halbmodelle:** Die 108 lokalen Modelle bestehen den lokalen Projektortest. Positive σ₃ können streng stabil realisiert werden, einschließlich eines 4,875-dichten Teilmodells, beidseitig ohne Teilalgorithmen und mit sehr starken DH-Kontrollen. Die echte, vollständige C-Seite kann sogar q=1, Δ=0 und Rang V=48 tragen. Das vollständige echte Koppeln scheitert an Sättigung/Kreuzdefekt und Blockform. Ich habe damit keinen echten Gegenzeugen zu XV/ST gefunden. Auch für eine völlig allgemeine DH-Kategorie ist das Halbmodell kein Gegenzeuge; deren zusätzliche Naturtreue ist oben ausdrücklich lokalisiert.
3. [V] **Noch fehlender Schluss zur Steigung:** Für ein *beliebiges echtes minimales* Verfahren am Rand Δ=0 muss aus dem positiven lokalen σ₃ eine Störung der in SF erzwungenen nichtrechteckigen Komplementgeometrie (oder eine quantitative Untergrenze für h_I, γ_I, e_I im falschen Bereich) folgen. Insbesondere darf man H_I nicht ohne Herleitung durch den ganzen äußeren Raum ersetzen, wie es bei meinem speziellen Zeugen möglich war. Ein sinnvoller nächster theoretischer Schritt wäre, die Schnittstruktur von H_I mit den drei inneren reinen Richtungskernen zu bestimmen, wobei H_I=K³⊗X, H_I=K³⊗W und der leere J-Fall sauber zu trennen sind. Das übernommene (NL) sowie ST/DH müssen unabhängig gegengelesen werden. Keine unbedingte Verbesserung von 4317539/882847; Abbruch für diesen Auftrag gemäß Vorgabe.

## 7. Prüfer und Gegenproben

[N] ZIP enthält alle für die nachstehenden Schritte benötigten Python-Programme und Daten, POSIX `run.sh`/`POSIX-run.sh`, SHA256SUMS, Referenzausgabe ohne Zeiten. Die tatsächlichen Tests mit gesetztem PYTHONSAFEPATH laufen über einen expliziten lokalen PYTHONPATH. Es sind kleine Rangrechnungen, keine neue Größensuche.

- `projector_test`, `kerproj`, `all108`: exakte lokale Projektorgleichungen und Wiederverwendung des 108er-Eingangs. Die früheren XV-Daten, Austauschverbot und C-Paarungsräume werden erneut nachgerechnet.
- `halfmodel`, `stable_half`, `y_partial`, `dualcap`: vollständige B-Stabilität mittels polynomialem Pencil und Kettenzertifikat; Produkt- und Zielraumränge beider Seiten, echte fragmentarische Projektorprüfung.
- `actual_tests`, `gauge_full`, `find_witness`, `find_width1`, `all_width1`, `quotient_probe`: beschriftete Hom- und Endomorphismenräume, alle tatsächlichen Prüffälle und der vollständige Breite-1-Test. Die getesteten HK-Daten sind aus den unten genannten Repo-Stellen; Brent und Produktunabhängigkeit werden aus den Summanden erneut exakt geprüft.
- `c_completion2`, `fullc_test`, `completion_gate`, `reconstruct_gate`: C-Vervollständigung, exaktes W-Pencil, virtueller UV-Projektor und sein Scheitern an jeder Blockform; alle erlaubten C-Erweiterungen gegen den echten Kreuzblock.
- `price`, `saturation_st`: SS/KP/SF und (4) auf tatsächlichen Brent-Verfahren. 50 disjunkte Teilmengentests je Verfahren für den 79er und drei frühere q>0-Modelle; außerdem der defektfreie Ω-Komplementfall für sämtliche fünf q-Modelle. Beim 79er: J=17, h_I=17, g=v=0, W_I=16, dim π(S_I)=31; sämtliche 50 SS/KP-Tests sind dort am exakten Nullrand. Die übrigen q-Modelle haben bei der Wahl aller defektfreien Ω-Stellen J=0 – ausdrücklich kein Beleg für die gesuchte allgemeine Erzwingung.
- Gegenproben: XVs ursprüngliches Austauschmodell; ein zunächst gut erscheinender alternativer C-Paarungszeuge, der an einem nichtstandardmäßigen echten Breite-1-DH-Test scheitert; die virtuelle C-Liste, bei der Kreuzblock Rang 14 statt 0 hat und jede rekonstruierte A/B-Blockform scheitert; ein direkter Doppel-79er erfüllt die strikte ST2 an seiner 16-dimensionalen Teilbreite nicht.

[Ü/N] Dateneingänge: der ursprüngliche 79er und die fünf q-Beispiele stammen aus den früheren Nacht-Prüfern (XIII–XV) und dem Palettenstabilitäts-Prüfer. Neu direkt am obigen Commit geladen: `erkundung/char2-allgemein/chatgpt-a2-webs-f2/data/3x2x3-r15-z-hk3.json`, `verfahren/3x2x5-r25-hk71.json`, `verfahren/3x2x6-r30-hk71.json`, `erkundung/char2-allgemein/chatgpt-f2-dualer-defektkern/data/3x2x7-r35-hk71.json`. Ganzzahlige Daten werden modulo 2 reduziert; die tatsächliche Brent-Identität wird jeweils unabhängig gerechnet. Alle hergeleiteten Aussagen sind neue Aussagen dieses Berichts außer ausdrücklich als Ü markierten Eingängen. Kein Lean-Lauf, keine Änderung am Repo, kein Kontakt, keine Veröffentlichung.
