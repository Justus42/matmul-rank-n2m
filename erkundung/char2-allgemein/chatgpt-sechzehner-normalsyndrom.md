Außerhalb der Stufen, ungeprüft, kein Status.

Hinweis des Begleitchats: Wörter wie „geprüft“ oder „behauptet“ in diesem Bericht bezeichnen Dots eigene Einordnung, keinen Status nach Abschnitt 5 des Protokolls; den Status setzt Justus.

# Sechzehnersatz: ein Normalsyndrom statt der Viererkreis-Fallarbeit

Lesestand: `main` [8f764110248da1bc1ddf65024f876147b0f54dbe](https://github.com/Justus42/matmul-rank-n2m/commit/8f764110248da1bc1ddf65024f876147b0f54dbe), 2. Januar 2027. Fortsetzung des Dot-Berichts `N2M_SECHZEHN_FANO_K4_DOT.md`. Nur lesender Zugriff; keine Änderung am Repo. Eigene Herleitung und Prüfer, noch keine unabhängige Gegenlese, kein Lean-Lauf. Status der neuen Sätze: behauptet; die angegebenen Rangtests sind geprüft. H = hergeleitet, N = nachgerechnet, Ü = übernommen, V = vermutet.

## Ergebnis

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| ND: Der gesamte Überschuss des Normalensystems injiziert in den Punkt-Farb-Defekt. | H/N | beliebiges binäres Verfahren mit unabhängigen Ω-Klassen, volles Λ |
| SY: **Summe aller acht äußeren Defiziträume kostet mindestens ihren Relationsrang**, auch bei beliebig gemischten Farben und beliebiger Breite. | H/N | gemeinsame fehlende Normale, eine gemeinsame Zentralfarbe; kein voller äußerer Farbträger vorausgesetzt |
| K4⁺: **S + Δ ≥ 10b; ρ + Δ ≥ 9b.** Bei Straffheit und Punktdirektheit folgt m ≥ 16k + 17l. | H | dieselbe Familie, b = dim Λ, Δ = gesamter Punkt-Farb-Defekt der Ω-Pfade |
| CF: Drei fest vorgegebene Zentralfarben sind entweder identisch oder erzwingen Δ ≥ 3b (drei verschiedene); genau zwei gleiche sind unmöglich. | H/N | gemeinsame fehlende Normale, pro Zentralpunkt eine feste Farbe |
| KP: Ist die mittlere Zentralzerlegung direkt und sind die drei Farbprojektor-Systeme kommutierend, gilt der Sechzehnersatz für die ganze straffe punktdirekte Familie. | H/N | gemeinsame fehlende Normale, mehrere Zentralfarben zulässig |
| Allgemeines SY ohne fehlende Normale / ohne feste oder kommutierende Zentralzerlegung, nichtstraffer Rand | V, offen | Gesamtsatz m ≥ 16k weiterhin nicht erreicht |

**Wesentlicher Fortschritt:** Der vorige K4-Satz verlangte eine äußere Farbe über alle vier Punkte vollständig. Diese Voraussetzung fällt komplett weg. Das Argument braucht weder eine Zerlegung in einzelne Viererkreise noch einen Katalog von Mischkreisen, und ist in der Relationsdimension unbeschränkt. Die zentrale neue Identität ND gilt sogar ohne K4, also auch bei allen sieben Normalen.

## 1. Voraussetzungen und Normalensystem

[Ü] Wörterbuch aus Fable, `erkundung/a10-a12/fable-beweisarchitektur.md` §§2–5, `erkundung/moonshots/claude/fable-sechzehner-satz.md` §4; vgl. eigene Nachtangriffe X und XI, Gegenlese Antigravity #2276. Wir arbeiten hier über F₂. V=F₂³, X=F₂^m. Eine Ω-Stelle t hat einen geordneten Rahmen (P₀,P₁,P₂=P₀+P₁) und rechte Werte x₀,x₁,x₂=x₀+x₁. Ihre Normale n_t annihiliert die drei Punkte. Ihre Klasse ist [P₀⊗x₁] im Quotienten des äußeren Tensorraums E=V⊗X nach dem gesamten Pfadraum D₀. Die anderen Kreuzterme geben dieselbe Klasse, weil die drei Pfade in D₀ liegen. Wir setzen voraus, dass die Ω-Klassen unabhängig sind (insbesondere im straffen Fall).

Für jeden Punkt und jede Farbe ist B=(P,c) eine Box. G_B ist der Spann der rechten Ω-Werte in ihr. Λ ist der **volle** Raum der Koeffizienten λ=(λ_t) mit Σ_{t∈B} λ_t x_{c,t}=0 für jede Box. b=dim Λ, f_t∈Λ* ist die t-te Koordinatenfunktion, U_B=⟨f_t:t∈B⟩, U_{B,n}=⟨f_t:t∈B,n_t=n⟩, S=Σ_B dim U_B. Der Gruppenrang ist ρ=S−b: Ein Satz von skalaren Boxfunktionalen auf U_B gibt null in den beiden formalen rechten Spalten jeder Stelle genau dann, wenn die drei Auswertungen an der Stelle übereinstimmen. Diese gemeinsame Koeffizientenliste ist eine Relation in Λ. Umgekehrt erzeugt jede λ genau einen solchen Satz. Damit ist der Kern b-dimensional.

Definiere den **gesamten Ω-Defekt**

    Δ = dim ker (⊕_B G_B → E, (v_B) ↦ Σ_B P_B ⊗ v_B).

Im straffen punktdirekten Fall ist Δ=0; im Allgemeinen umfasst Δ sowohl reine Punktdefekte als auch farbübergreifende Defekte. Es geht nur um Ω-Pfade, nicht um eine Gleichsetzung mit dem gesamten Y-Defekt.

[H] Sechs Normalen (zur Sicherheit eigenständig). Für λ≠0 setze R_n(P)=Σ_{t:n_t=n} λ_t x_t(P). Auf der Geraden n ist R_n linear. Die Gruppensummen ergeben Σ_{n:P∈L_n} R_n(P)=0. Falls R_n(P)=0 an einem Punkt seiner Geraden, ist die gewichtete Klassen-Summe dieser Normalengruppe null, denn sie kann als [Q⊗R_n(P)] geschrieben werden. Klassenunabhängigkeit erzwingt dann λ_t=0 in dieser Gruppe. Fehlen zwei Normalen, fehlt also auch die dritte durch ihren gemeinsamen Punkt P. Von den vier übrigen muss entweder jede aktiv sein oder keine: am Schnitt einer aktiven und einer weiteren fehlenden Gerade außerhalb P gäbe es nur eine aktive Gerade. In der Vierer-Lage stimmen die R_n an den sechs Punkten außerhalb P überein. Sie erweitern sich zu einem linearen R:V→X: normiere P=4, Punkte als Bitmasken. Die vier Geraden sind (1,2,3), (2,5,7), (1,6,7), (3,5,6). Die vier Summengleichungen ergeben R(4)=R(5)+R(1)=R(6)+R(2), R(7)=R(4)+R(3). Alle sechs Diagonaltensoren Q⊗R(Q) liegen in D₀; auch P⊗R(P), weil die Summe der sieben Diagonaltensoren null ist. Daher faktorisiert (A,B)↦[A⊗R(B)] über ∧²V. Die vier Normalen summieren sich zu null. Ihre vier gewichteten Klassen-Summen müssten sich somit zu null summieren, gegen Klassenunabhängigkeit. Folglich trifft jede nichtnull Relation mindestens sechs Normalen. Bei einer gemeinsamen fehlenden Normale sind die Restriktionen auf die anderen sechs Normalen injektiv; ihre Koeffizientenbilder sind sämtlich Λ*.

[Ü/H] NK aus Runde I: Σ_{n⊥P} n⊗U_{B,n}=P^⊥⊗U_B. Kurz: Wende auf die echte Boxrelation einen Klassen-Selektor G_s an, der alle Pfade annihiliert, die Ω-Klasse s aber mit 1 bewertet; bei t≠s liegt G_s x_t(P) in ⟨n_t⟩, bei t=s ergänzt es n_s zu P^⊥. Das gilt auch bei Einschränkung auf einen beliebigen Teilraum von Λ. Insbesondere bei zwei aktiven Normalen sind beide U_{B,n}=U_B; bei nur einer aktiven Normale ist U_B=0.

## 2. ND (allgemeines Normaldefekt-Lemma) [H]

Eine Variable g_B ist eine lineare Abbildung U_B→V. Der Raum Z der Normalenlösungen sei durch

    n_t · g_{B₀}(f_t) = n_t · g_{B₁}(f_t) = n_t · g_{B₂}(f_t)      (N)

für alle Ω-Stellen definiert. Es gibt 3S Variablen-Dimensionen. Diese Gleichungen sind linear und auf den Koeffizientenspann einer Rahmenorientierung reduzierbar.

Der triviale Raum Z₀ besteht aus globalen Abbildungen v∈Hom(Λ*,V), eingeschränkt auf die Boxen, plus beliebigen boxweisen punktparallelen Abbildungen P_B a_B, a_B∈U_B*. Seine Dimension ist genau S+3b. Beide Anteile liegen in Z. Ihr Schnitt ist null: Eine globale v, die in jeder Box punktparallel ist, muss für jedes f_t parallel zu drei verschiedenen Punkten sein, also null.

**Satz ND.** Unter Klassenunabhängigkeit gibt es eine exakte Injektion Z/Z₀ → ker(⊕G_B→E). Insbesondere

    0 ≤ dim Z−S−3b ≤ Δ.                       (ND)

**Herleitung.** Wegen der Gruppengleichungen gilt für jedes g_B: Σ_{t∈B} g_B(f_t)⊗x_{c,t}=0. Für ein g in Z sind die Differenzen g₀+g₂ und g₁+g₂ einer Stelle in deren Ebene. Schreibe eindeutig

    g₀+g₂=αP₀+γP₂,       g₁+g₂=βP₁+γ′P₂.

Die Summe über die drei zugehörigen rechten Werte ist daher die Summe von Pfadtermen plus (γ+γ′) mal dem Kreuzterm P₀⊗x₁. Summiert über alle Stellen verschwindet sie, wie gerade gezeigt. Weil die Klassen unabhängig sind, gilt γ=γ′ einzeln an jeder Stelle. Also existieren eindeutig v_t∈V und a_{0,t},a_{1,t},a_{2,t}∈F₂ mit

    g_{B_c}(f_t)=v_t+P_c a_{c,t}              (1)

(setze v_t=g₂+γP₂). Die Boxsummen d_B=Σ_{t∈B} a_{c,t} x_{c,t} erfüllen Σ P_B⊗d_B=0. Sie definieren eine lineare Abbildung Z→ker(⊕G_B→E).

Ist ihr Bild null, dann ist jede Koordinatenliste (v_t^j)_t wegen (1) eine wirkliche Relation in Λ: Sowohl g_B(f_t)^j als auch a_{c,t} haben in jeder Box verschwindende rechte Summe. Damit ist v_t=v(f_t) global linear in f_t. Aus (1) folgt, dass g_B−v eingeschränkt auf alle f_t in B und damit auf U_B punktparallel ist. Also g∈Z₀. Umgekehrt liefern die globalen und die punktparallelen Abbildungen jeweils d_B=0. Das ergibt die verlangte Injektion. Keine Annahme über feste Farben, und keine Annahme, dass eine generische Parameterwahl durch F₂ beschrieben werden kann.

## 3. SY: gemeinsames K4-Syndrom [H/N]

Wir nehmen nun nur noch eine gemeinsame ausgelassene Normale an, normiert n₀=4, und **eine einzige Zentralfarbe** 0 auf der Zentralgeraden (1,2,3). Sämtliche f_t≠0 kommen auf zwölf Rahmenorientierungen der sechs K₄-Kanten an Q_i=4,5,6,7 vor. Zu jeder Kante gibt es die zwei äußeren Farbzuordnungen 1/2. Zentral sind die drei U_{P,0}=Λ* voll. Setze

    A_i=U_{Q_i,1}^⊥,        B_i=U_{Q_i,2}^⊥   ⊆ Λ.
    C=ker(⊕_i A_i ⊕ ⊕_i B_i → Λ),  s=dim C.

Die beiden Orientierungsspäne einer Normalengruppe summieren sich zu Λ*. Deshalb A_i∩A_j=B_i∩B_j=0 für i≠j: Ein Vektor in A_i∩A_j annihiliert beide Orientierungen der Kante ij. Keine zusätzliche volle äußere Farbfläche vorausgesetzt. Für die Orientierung i→j annihilieren sowohl A_i als auch B_j deren f_t.

### 3.1 Das feste 24×33-Syndrom

Die Normalengleichungen (N), in der Reihenfolge (n, geordneter Rahmen, äußere Farbe c=1,2), haben über F₂ im Einheitskanal eine Matrix L mit 24 Zeilen und 11·3=33 Spalten. Die Spalten sind (P,c,äußere Koordinate), aufsteigend geordnet. Zeile (n,fr,c) ist n an der zentralen Box (fr[0],0) und an der äußeren Box (fr[c],c), sonst null. Die zwölf Rahmen sortieren wir lexikographisch nach (n,fr). Der Rang ist 19, der Kokern hat Dimension 5.

Für jede äußere Box e=(P,c) definieren wir r_e als Residualvektor mit einer 1 auf **allen drei gegenüberliegenden Gleichungszeilen** seiner drei Rahmen (jeweils die Gleichung der anderen äußeren Farbe), dazu eine 1 auf der ersten eigenen Gleichungszeile in dieser Reihenfolge. Sonst null. Die acht Masken, mit Bit 0 in der ersten Zeile:

| Box | r_e (hex) |
|---|---|
| (4,1) | 223 |
| (4,2) | 44c |
| (5,1) | 2020c0 |
| (5,2) | 404030 |
| (6,1) | 82000c |
| (6,2) | 140003 |
| (7,1) | 88c00 |
| (7,2) | 11300 |

[N] Die acht r_e haben **dasselbe von null verschiedene Bild im Kokern von L**. Der Prüfer erzeugt L und r_e aus den Rahmen, testet Rang 19 und die Gleichheit der Syndrome über eine Basis von ker Lᵀ (Wert 27 in seiner Basis). Man kann äquivalent den Rang von L nach Hinzufügen jedes r_e und aller Differenzen r_e+r_{e′} prüfen. Das ist der einzige kleine Rangtest des allgemeinen SY-Satzes. Er ist unabhängig von b und m; keine Fallaufzählung über Relationsräume.

### 3.2 Transport eines beliebigen Defektkreises [H]

Sei u=(a₁,…,a₄,b₁,…,b₄) ∈ C. Schreibe

    r(u)= Σ_i r_(Q_i,1)⊗a_i + Σ_i r_(Q_i,2)⊗b_i.

Das gemeinsame Kokernsyndrom multipliziert sich mit Σ(a_i+b_i)=0. Daher liegt r(u) im Bild von L⊗id_Λ. Wähle linear eine Urbildabbildung g in den 11 Boxen (etwa eine feste lineare Rechtsinverse auf dem Bild von L).

Auf Kante i→j sind beide Komponenten des Residuals Kombinationen von a_i und b_j, welche die ganze dortige Koeffizientenfläche annihilieren. Die Projektion der g-Variablen auf U_B ist somit in Z. Inaktive Rahmen, deren Koeffizienten null sind, sind belanglos. Unterschiedliche Urbilder ändern nur Elemente des trivialen Lösungsraums: ker L hat Dimension 14, und die 11 punktparallelen und drei globalen konstanten Dimensionen erzeugen ihn. Daher ergibt sich eine lineare Abbildung C→Z/Z₀.

**Injektivität:** Angenommen, die projizierte Lösung gehört zu Z₀. Subtrahiere die globalen und die punktparallelen Funktionen (linear auf Λ* fortgesetzt). Sie ändern Lg nicht. Die verbleibenden Variablen liegen in V⊗A_i bzw. V⊗B_i und sind zentral null. Auf der Orientierung i→j ist die erste Residualkomponente deshalb in A_i, die zweite in B_j. Nach Definition der r_e lautet die erste Residualkomponente α_{ij} a_i + b_j, die zweite a_i + β_{ij} b_j, mit α,β∈F₂. Folglich

    b_j∈A_i und a_i∈B_j    für jedes i≠j.

Jedes b_j liegt im Schnitt von mindestens zwei verschiedenen A_i, also ist b_j=0; ebenso a_i=0. Damit ist u=0. Dieser Beweis benutzt weder die Länge noch die Art eines minimalen Defektkreises.

Aus ND folgt **s≤Δ**. Da der Rang der Summation der acht Defiziträume höchstens b ist,

    Σ_i (dim A_i+dim B_i) ≤ b+s ≤ b+Δ.
    S = 11b−Σ_i (dim A_i+dim B_i) ≥ 10b−Δ.
    ρ=S−b ≥ 9b−Δ.                              (SY)

Das ist der neue Gruppenpreis. Er ersetzt die frühere Viererkreis-Herleitung auch in ihrem bisherigen Geltungsbereich. Für beliebige gemischte Defizite trägt er unverändert.

### 3.3 Konsequenz für die Steigung [H/Ü]

Übernommen aus Fables Preisbilanz §4: straff + punktdirekt gibt b≥2k+2l und ρ≤m+2k+l, mit k=5m−r, l der nichtnegativen fehlenden rechten Ω-Breite. Hier Δ=0. Also

    m + 2k + l ≥ 9b ≥ 18k + 18l
    m ≥ 16k+17l.

Auch ohne Punktdirektheit gilt im straffen Fall die entsprechende abgeschwächte Bilanz mit e_tot (Fable §3.2): b≥2k+2l−e_tot, somit m≥16k+17l−9e_tot−Δ. Diese Korrektur beweist den geforderten allgemeinen Satz gerade noch nicht. In einem nichtstraffen Verfahren darf die straffe Preisbilanz nicht eingesetzt werden.

## 4. CF: feste Zentralfarben müssen zusammenpassen [H]

Es fehle weiter dieselbe Normale, aber jeder der drei Zentralpunkte P habe seine feste (eventuell andere) Farbe c(P). Da die sechs Normalengruppen voll sind, ist die jeweilige Zentralbox voll. Neben der identischen Farbwahl gibt es nur zwei Typen.

**Zwei gleiche, eine andere.** Die doppelt auftretende Zentralfarbe ist an jedem äußeren Punkt nur noch auf einer der drei inzidenten Normalen erlaubt. Satz NK zwingt diese vier äußerlichen Boxen zur Nullfläche. Auf der Normale mit der andersfarbigen Zentrale muss die doppelte Farbe aber an einem der beiden äußeren Punkte auftreten. Damit ist ihr gesamter Koeffizientenspann null, Widerspruch.

**Alle drei verschieden.** Jede äußere Box (Q,c) ist auf genau zwei Normalen erlaubt; NK identifiziert ihre beiden Koeffizientenbilder mit U_{Q,c}. Für jede erlaubte Rahmenorientierung e ist daher U_e genau das Bild seiner beiden äußeren Boxen. Jede äußere Box wird zweimal gezählt, jede Orientierung hat zwei äußere Boxen. Somit Σ_e dim U_e = S_out, und S=3b+S_out. Das Normalensystem hat höchstens 2Σ_e dim U_e=2S_out unabhängige Gleichungen. Also

    dim Z − dim Z₀ ≥ 3S−2S_out−(S+3b)=3b.

Nach ND ist Δ≥3b. Im straffen punktdirekten Fall ist das bei b>0 ausgeschlossen. Zusammen mit SY ist damit der Satz für **jede feste Zentralfarbwahl** erledigt, nicht nur für die vorher gewünschte identische.

## 5. KP: kommutierende Zentralzerlegungen zulassen [H]

Angenommen, die ausgelassene Normale bleibt gemeinsam, und für jeden Zentralpunkt P gilt eine direkte Zerlegung Λ*=⊕_{c=0,1,2}U_{P,c}; die neun zugehörigen Projektionen kommutieren paarweise. Dann gibt es die gemeinsame Zerlegung in 27 Farbsektoren E_γ, γ=(c(1),c(2),c(3)). Die dualen Relationsunterräume W_γ bestehen genau aus den Relationen, die an allen drei Zentralpunkten nur die ihnen zugewiesene Farbe benutzen. Dies folgt daraus, dass die Projektionen kommutieren und jede Relation die Summe ihrer Restriktionen auf die gemeinsamen Eigenspaces ist.

Betrachte einen solchen Sektor W_γ≠0. Jeder Nichtnullvektor benutzt alle sechs übrigen Normalen; NK gilt bei Einschränkung. Die feste Zentralfarbwahl dieses Sektors ist γ. Für ND auf diesem Sektor muss man den Schritt v_t∈W_γ (nicht bloß Λ) zusätzlich prüfen. Die in §2 gebildeten v_t sind auf allen Stellen mit nicht zugelassener Zentralfarbe null, weil dort alle f_t|W_γ null sind. Sie liegen nach dem allgemeinen Argument in Λ, und sind entsprechend der Charakterisierung daher in W_γ. Damit gelten ND, SY und CF auf den Sektoren, mit Defekt Null im straff punktdirekten Fall. CF lässt nur die drei konstanten γ übrig.

Sobald nur konstante Sektoren vorkommen, gehört jedes f_t zu genau einem dieser Sektoren (außer f_t=0); es genügt seine zentrale Farbe, um diesen festzulegen. Somit addieren sich die Boxränge S über die Sektoren. SY ergibt S≥10b insgesamt. Der Sechzehnersatz folgt wie zuvor. Der Prüfer benutzt als positive Gegenprobe einen echten Algorithmus aus drei farbzyklisch verdrehten 79ern; hier hat keine Zentralbox allein die ganze Relationsdimension und die gemeinsame Zerlegung ist nichttrivial.

## 6. Prüfer und Grenzen

[N] `verify.py` verwendet nur Python-Standardbibliothek und binäre exakte Rangrechnung. Er erzeugt das 24×33-Syndrom selbst; prüft 201 kleine Kreismasken mit vollen Normalenspannen und exakt angegebenen Defiziten sowie deterministische Stichproben bis Relationsdimension 24. Für verschiedene Zentralfarben testet er die Zählidentitäten bis b=8. Die Verallgemeinerungen in §§2–5 sind Herleitungen, keine Extrapolation aus diesen Stichproben.

Die drei universellen Gegenproben mit 2er-/4er-Defektkreisen zeigen, warum Klassenunabhängigkeit oder Defektfreiheit nicht stillschweigend entfernt werden darf: (m,o,d₀,Klassenrang,Δ) = (6,7,12,6,0), (22,24,42,24,1), (22,24,43,23,0). Der bereits ausgelieferte echte 109er aus Runde I ist ein Gegenbeispiel zur unbereinigten Preisung: b=3,S=29,Normalüberschuss=Δ=1. Kein Gegenbeispiel zu m≥16k. Der Prüfer rekonstruiert alle Brent-Koeffizienten von 79, 109 und dem 237er (m=48, drei farbzyklische 79er); letzterer hat b=6,S=60,Δ=0 und drei gemeinsame Farbräume der Dimensionen 2,2,2. Der 79er ist der binäre Sparblock aus dem vorigen Bericht, die beiden Eingabedateien stammen aus dessen Prüfer. Keine neue Upper Bound.

Die nächste Hürde ist jetzt präziser: **eine nichtkommutierende zentrale Farbzerlegung oder eine Relationsfamilie mit allen sieben Normalen**. Das reine Gruppenraumproblem hat ein neues typfreies Werkzeug ND, dessen Lösungsraumrank man ohne Algorithmusbreite aus den Rahmen-Koeffizienten bestimmen kann. Es bleibt zu erzwingen, dass ND im allgemeinen punktdirekten Fall S≥10b impliziert. Eine rein kombinatorische Zahl aktiver Labels ist dafür nicht genug. Außerdem bleibt der Defekt-/nichtstraffe Übergang, selbst falls der gesamte punktdirekte Fall gelingt. Der Sechzehnersatz ist nicht als allgemeines Ergebnis auszugeben.

[V] Nächster Angriff: universelle Normaloperatoren für alle 42 Rahmen, deren lokale Kokernbilder und die NK-Zwangsbedingungen; alternativ die drei Projektorsysteme an der Zentrale aus echten Klassen-Selektoren koppeln. Die linearen Normalengleichungen sind typfrei und unabhängig von m.
