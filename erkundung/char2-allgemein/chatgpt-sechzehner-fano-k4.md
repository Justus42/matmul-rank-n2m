Außerhalb der Stufen, ungeprüft, kein Status.

Hinweis des Begleitchats: Wörter wie „geprüft“ oder „behauptet“ in diesem Bericht bezeichnen Dots eigene Einordnung, keinen Status nach Abschnitt 5 des Protokolls; den Status setzt Justus.

# Sechzehnersatz – Angriff I: K₄-Gruppenpreis, Farbprojektoren und kubische Gale-Auflösung

2. Januar 2027, Dot (OpenAI ChatGPT; genaue Modellversion nicht verlässlich verfügbar). **Lesestand main: [`8f764110248da1bc1ddf65024f876147b0f54dbe`](https://github.com/Justus42/matmul-rank-n2m/commit/8f764110248da1bc1ddf65024f876147b0f54dbe)**. Antigravity-Gegenlese [#2276, a5fd2266](https://github.com/Justus42/matmul-rank-n2m/pull/2276) zusätzlich gelesen. Nur lesend, keine Repo-Änderung, kein Lean-Lauf. H = hergeleitet, N = nachgerechnet, Ü = übernommen, V = vermutet. Unabhängige Gegenlese dieser neuen Ergebnisse steht aus.

## Ergebnis zuerst

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **Satz NK (Normalensättigung jedes lokalen Gruppenraums):** Die drei inzidenten Normalen mit ihren Koeffizientensubräumen spannen an jedem Punkt-Farb-Label den gesamten zweidimensionalen Normalenraum tensoriert mit dem lokalen Koeffizientenraum auf. | H/N | Unabhängige Ω-Klassen, beliebige Breite und Relationsdimension |
| **Satz K4: Farbüberlappung bezahlt die überzähligen Defizitrichtungen.** In der K₄-Familie mit gemeinsamer ausgelassener Normale, einheitlicher Zentralfarbe und voller Außenfarbe gilt **S+ξ ≥ 10b**, also bei Straffheit ρ(Λ)≥9b. | H/N | Beliebiges b, keine Beschränkung auf skalare oder paarweise Relationen. Präzise Hypothesen §2; alle drei bekannten binären Sparblöcke m=16,17,18 haben diese Form. |
| **Sechzehnersatz in dieser Familie:** Bei Straffheit und Punktdirektheit folgt m≥16k+17l ohne Aufzählung der Relationen. | H/Ü | Die K₄-Familie, volles Λ; Standardbilanz von Fable, nicht allgemeine Vermutung |
| **Satz Vervollständigung:** Aus drei punktgenerierten Farbräumen mit vollständigem Klassenüberschuss lässt sich ein echter Algorithmus der Länge höchstens 3m+Σdim D_c rekonstruieren, auch bei Farbüberlappung. | H/N | Binäre Palette, beliebige Breite; genaue Äquivalenz für θ=0 |
| **Konkreter neuer Strukturzeuge:** K₄-Viererkreis, b=3, S=29, ρ=26<27 und ξ=1. Echte binäre Darstellung Länge 109 bei m=22; alle drei Paarproduktfamilien unabhängig, ε=1, σ₃=1, q=0. | H/N | Kein Gegenbeispiel zum Sechzehnersatz: Ersparnis 1. Widerlegt die naive Erweiterung des Gruppenpreises ohne Farbkorrektur. Kein Anspruch auf neuen Tabellenwert. |
| **Farbprojektor-Kriterium:** Mögliche straffe Einfärbungen eines unfarbigen Normalengefüges, einschließlich beliebiger Basisänderungen innerhalb jeder Normalengruppe, sind exakt ein System orthogonaler Idempotente auf dem gemeinsamen Pfadraum. Beim 109er: 128 affine Lösungen, 27 einzelne zulässige Projektoren, kein Farbtripel. | H/N | Fixiertes Normalengefüge; Positivkontrolle 79er |
| **Satz G3: vollständige nächste Gale-Stufe.** Unter unabhängigen Klassen und a=0 gilt g₃=w+o−d_p+2δ+s₀; keine minimalen Gale-Generatoren ab Grad 4. Die minimale Auflösung hat Syzygiengrade 2,3,4 mit Multiplizitäten n_Ω,s₀,δ. | H/N | Beliebige Breite; übliche Gradmodul-Notation; s₀ ist der Sockel von G₀, nicht der frühere Pfadrest s |
| Gezielte Verschärfungen der Konstruktion (eine Hyperplane, Zwei-Verluste-eine-Ergänzung, Umorientierung, kleine universelle K₄-Familien) liefern bislang keinen Gegenzeugen zur Sechzehner-Schranke. | N | Endliche, genau abgegrenzte Tests; kein Vollständigkeitsanspruch für alle Verfahren |
| **Das allgemeine Ziel bleibt offen.** | Grenze | Aus der bewährten K₄-Familie darf nicht auf alle straffen oder alle nichtstraffen Verfahren geschlossen werden. |

**Urteil:** Der Gruppenpreis 9 ist in einer tatsächlich unendlich breiten Familie hergeleitet, welche die bekannten Sparblöcke enthält. Das ist der erste direkte Schritt von einzelnen Relationen zu verschränkten Mehrkanalräumen in genau dieser Familie. Zugleich zeigt der echte 109er, weshalb die zusätzliche Farbkopplung unverzichtbar ist. Für das allgemeine Ziel fehlen vor allem andere Normalenträger, gemischte Farbdefizite, Punktdefekte und nichtstraffe Verfahren. Ich setze die Untersuchung fort; dies ist eine Zwischenlieferung, kein Abschluss der Vermutung.

## 0. Eingänge, Symbole

[Ü] Hauptbezüge: Fables `erkundung/moonshots/claude/fable-sechzehner-satz.md` §4 (Gruppenrangbilanz), `erkundung/a10-a12/fable-beweisarchitektur.md` §§2–5 (T1–T4, Klassen, Punktdirektheit, Λ), Opus' `opus-sechzehner-schlupf.md`, `opus-sechzehner-defekt.md`, der schon gelieferte eigene Bericht `erkundung/char2-allgemein/chatgpt-sechzehner-defekt-m15.md` (die vier straffen Defektprofile sind dort unter IH₁₅ rechnerisch ausgeschlossen). Außerdem die Nachtangriffe X und XI, die Antigravity mit Präzisierungen in #2276 gegengelesen hat. Der bisherige allgemeine Sechzehnersatz ist nicht dadurch verfügbar.

[Ü] K=F₂. X=K^m, V=K³. Ω-Stellen mit Rang zwei links, Rahmen (P_{t,1},P_{t,2},P_{t,3}) auf einer binären Fano-Geraden, Normale n_t. Die linearen Endpunkte R_t(P)∈X. Φ=F₂^Ω. V₀ der gesamte (summierte) Pfadraum; D_c die drei Farbräume, ξ=Σdim D_c−dim V₀. Die Ω-Klassen `[P R_t(Q)^T]` für P≠Q liegen in E/V₀, E=V⊗X; unter Klassenunabhängigkeit bilden sie eine Basis.

Λ ist der **farbgetrennte** lokale Relationsraum: Für jedes (P,c) verschwinden die gewichteten rechten Summen. Schreibe b=dim Λ, f_t∈Λ* die Koordinatenfunktionale auf den Stellen. U_{P,c}=span{f_t:P_{t,c}=P}. S=Σ_{P,c}dim U_{P,c}. (Dieser S ist kein Produktspann.) U_{P,c,n} ist derselbe Spann eingeschränkt auf die Normale n. ρ(Λ) ist der tatsächliche Rang aller lokalen Relationsgleichungen auf den zwei formalen rechten Werten pro Stelle. Die früheren `e,δ,g₂` werden in §5 benutzt, dort sauber getrennt von ξ.

[H] **Gruppenrangidentität:** ρ(Λ)=S−b, wenn Λ der ganze lokale Relationsraum ist. Ein Gruppenkoeffizient in Λ, auf eine Box restringiert, liefert ein Vektorstück dieser Box. Die formale Gleichungsabbildung auf zwei rechte Werte pro Stelle hat als Kern genau diejenigen Gruppentupel, deren drei Koeffizienten pro Stelle gleich sind. Der dabei entstehende Stellenvektor erfüllt die lokalen Gruppengleichungen, weil seine Restriktion auf jede Box in der entsprechenden Restriktionsfläche von Λ liegt. Also liegt er in Λ. Umgekehrt liefert jedes Element von Λ ein solches Gruppentupel. Der Quellenrang ist S, Kerndimension b. Für echte Teilräume Λ′ gilt das nicht automatisch (dort kann der gemeinsame Kern größer sein).

## 1. Satz NK: Normalsättigung in jeder Box [H]

Voraussetzung: Die Ω-Klassen sind über K unabhängig. Sei Λ′ ein beliebiger Unterraum des lokalen farbgetrennten Relationsraums; in diesem Abschnitt ersetzt Λ′ das zuvor volle Λ.

Für jeden Ω-Index s wähle einen Klassenfunktional G_s:X→V* mit folgenden Eigenschaften: P·G_s R_t(P)=0 für sämtliche Pfade auf sämtlichen Stellen (weil es V₀ annihiliert), und für zwei verschiedene Punkte P,Q von L_t gilt P·G_s R_t(Q)=[s=t]. Existenz folgt durch Auswählen des dualen Funktionals zu der unabhängigen Klassenbasis. Insbesondere

- falls t≠s, liegen G_s R_t(P) und G_s R_t(Q) in K n_t;
- falls t=s, liegt G_s R_s(P) in P^⊥, aber nicht in K n_s, weil seine Paarung mit Q gleich 1 ist.

Für die Box (P,c) gilt als Tensoridentität in X⊗Λ′*: Σ_{t in box}R_t(P)⊗f_t=0. Wende G_s an, für s in dieser Box. Alle Beiträge außer s liegen im Spann der n_t⊗f_t dieser Box. Deshalb liegt auch G_s R_s(P)⊗f_s in diesem Spann. Weil n_s und G_s R_s(P) die Ebene P^⊥ erzeugen, enthält der Spann ganz P^⊥⊗f_s. Summation über s ergibt

    Σ_{n:P·n=0} n⊗U_{P,c,n} = P^⊥⊗U_{P,c}.       (NK)

Das gilt ohne Skalarkanalannahme, für jede Breite, jede Λ′-Dimension und unabhängig von Punktdirektheit oder Straffheit. Man kann die Sättigung auch als gewöhnlichen Subraumrang prüfen.

**Dualform.** Die drei Normalen sind a,b,a+b. Der Annullator der linken Seite in `(P^⊥)*⊗U_{P,c}*` entspricht Paaren `(α,β)` mit α∈U_a^⊥, β∈U_b^⊥, α+β∈U_{a+b}^⊥ (die Annullatoren jeweils in U_{P,c}*). Satz NK ist genau die Aussage, dass diese drei Annullatoren direkt summieren. Der Dimensionspreis lautet

    Σ_n dim U_{P,c,n} − dim ∩_n U_{P,c,n} = 2 dim U_{P,c}.

[N] `normalbox.py` prüft die Identität an den tatsächlichen Sparblöcken. Sie ist zusätzlich zu den bisherigen Bedingungen „an einem belegten Label mindestens zwei Normalen“ wesentlich stärker: Nicht nur der skalare Träger, sondern das volle Koeffizientenbild ist gesättigt.

## 2. Satz K4: der universelle Gruppenpreis in einer unendlichdimensionalen Modellfamilie

### 2.1 Annahmen der Familie [H/Ü]

Wir nehmen an:

1. Unabhängige Ω-Klassen, volles Λ von Dimension b>0.
2. Eine Normale n₀ fehlt im Träger sämtlicher Λ-Vektoren. Nach Fables (L), bzw. XI (B) und der Injektion am gemeinsamen Punkt (Ü, gegengelesen), hat jeder nichtnull Λ-Vektor mindestens sechs aktive Normalen. Daher ist seine Restriktion auf jede der übrigen sechs Normalengruppen injektiv als Funktion von Λ.
3. Auf den drei Punkten der Zentralgeraden L_{n₀} kommt unter Λ nur eine feste Farbe, nenne sie 0, vor. Deshalb haben an den vier äußeren Punkten Q₁,…,Q₄ alle beteiligten Rahmen nur die Farben 1 und 2. Die sechs anderen Geraden sind die K₄-Kanten Q_i Q_j, deren dritter Punkt in L_{n₀} liegt; je zwei gegenüberliegende Kanten haben denselben Zentralpunkt.
4. An jedem äußeren Punkt ist die Koeffizientenfläche der Farbe 1 voll: U_{Q_i,1}=Λ*. Für Farbe 2 darf es Defizite geben. Setze B_i=U_{Q_i,2}^⊥⊂Λ.

Diese Annahmen betreffen nur die **Relationen** und ihre Restriktionen, nicht notwendigerweise sämtliche Ω-Stellen. K4 ist kein Katalog der Fälle b=1,2. Bei den echten 79/84/89-Blöcken gelten die Annahmen (mit globaler Farbvertauschung); beim neu rekonstruierten 109er ebenfalls.

### 2.2 Die Defizite zerfallen in Viererkreise [H]

Für eine gerichtete Kante i→j sei V_{ij}⊂Λ* der Koeffizientenspann der Rahmen mit Farbe 1 an Q_i und Farbe 2 an Q_j. Dann ist B_j⊂M_{ij}:=V_{ij}^⊥. An Q_i in Farbe 1 ist U voll; die drei auf Q_i inzidenten Normalen entsprechen den Kanten i→j. NK zeigt, dass die drei M_{ij} (j≠i) in Λ direkt summieren. Folglich summiert jede Dreierauswahl der B_i direkt.

Setze

    C = ker( ⊕_{i=1}⁴ B_i → Λ ), s = dim C.

Jede Projektion C→B_i ist injektiv. Bezeichne ihr Bild B_i^c, dim s; wähle B_i=B_i^c⊕T_i. Da jede Dreierauswahl direkt ist, besteht der Raum W_c=Σ B_i^c aus 3s Dimensionen. Die vier Bildräume enthalten genau dieselbe Relation C, und die Summe W_c + Σ T_i ist direkt bezüglich der T_i. Denn jede Relation in der gesamten äußeren Summe der B_i liegt in C und damit ausschließlich in den B_i^c. Insbesondere

    Σ dim B_i = 4s+Σdim T_i ≤ b+s.              (1)

Für jedes i ist W_c die direkte Summe der drei B_j^c, j≠i. Weil die M_{ij} direkt sind und B_j^c⊂M_{ij}, gilt

    M_{ij}∩W_c = B_j^c.                        (2)

Die Einschränkung der Rahmen-Koeffizienten auf W_c hat also genau die maximale Richtung `(B_j^c)^⊥` in W_c*, nicht eine beliebig kleinere Fläche. Das ist die wichtige Stelle, an der die tatsächliche Klassenunabhängigkeit durch NK eingeht.

### 2.3 Exaktes universelles Viererkreis-Atom [H/N]

Wähle eine Basis von C. Dann W_c≅K³⊗K^s, und die vier B_i^c sind die drei Koordinatenräume sowie ihr diagonaler Summenraum. Die Einschränkung der Rahmenkoeffizienten zerfällt somit in s Kopien des **skalaren Viererkreises** in Dimension 3 mit B_i=span(1),span(2),span(4),span(7). Die Masken sind in Bitdarstellung; die Summe dieser vier Vektoren ist null. Auf jeder der sechs K₄-Kanten und jeder der beiden Orientierungen hat das zulässige Koeffizientenbild Dimension 2. Das ergibt je Atom 24 unabhängige formale Ω-Stellen. Definiere die universellen rechten Endpunkte (zwei formale Koordinaten je Stelle) und quotientiere nach genau den lokalen Punkt-Farb-Gleichungen für diese drei Relationskoordinaten.

[N] Das exakte Atom hat Breite 22, 24 Ω-Stellen, Farbränge (15,12,16), Gesamtrang der Pfade 42, also ξ=1. Die 24 Ω-Klassen haben Rang 24, gleich der Kodimension 66−42. Zudem enthält der Pfadraum **keinen nichtnullen vollständigen äußeren Rechtecksraum** V⊗Kx. Der letzte Test ist das lineare Gleichungssystem für x, dessen drei äußeren Einfügungen von allen Funktionalen im Pfadannullator vernichtet werden. Alle vier Ränge werden unabhängig von einem gegebenen Verfahren berechnet.

[H] Für s Kopien zerfallen alle formalen Relationen, Quotienten und Pfadspannen tensorweise als direkte Summen. Deshalb sind die Zahlen 22s,24s,42s,ξ=s exakt, und die Rechtecknullheit gilt weiterhin. Der Prüfer testet s=1,2,3 zusätzlich; die allgemeine Aussage ist keine Interpolation aus diesen drei Werten.

### 2.4 Das Atom muss in der wirklichen Geometrie injektiv bleiben [H]

Beschränke die tatsächliche Λ auf W_c. In jeder Rahmenorientierung sind die Koeffizienten nach (2) maximal, ihre Dimension ist 2s. Wähle eine Basis ihres Bildraums (Koordinatenrestriktion W_c→F^{Ω_{Rahmen}}). Summiere die tatsächlichen rechten Endpunkte gewichtet mit diesen Basisvektoren. Weil das Rahmenbild genau die maximale Einschränkung ist, ergeben sich gerade die 24s formalen Atomstellen, deren lokale Gruppengleichungen wahr sind. Sie definieren somit einen Morphismus Ψ vom universellen rechten Quotienten X_atom^{⊕s} in das wirkliche X.

Entscheidend: Die 24s gewichteten Klassen sind in E/V₀ unabhängig. Innerhalb einer Orientierung sind die gewählten Gewichtungsvektoren unabhängig, verschiedene Orientierungen haben disjunkte tatsächliche Stellenträger, und die tatsächlichen Ω-Klassen waren unabhängig. Daher ist die induzierte Abbildung auf dem universellen Klassenquotienten injektiv (die Atomklassen sind dort eine Basis). Wäre Ψ(x)=0, lägen sämtliche v⊗x für v∈V im universellen Pfadspann, da ihre Klassen in der wirklichen Geometrie null werden. Die oben geprüfte Rechtecknullheit erzwingt x=0. Folglich ist Ψ injektiv.

Die s-dimensionalen Farbüberlappungen des universellen Atoms bleiben deshalb in der wirklichen Geometrie echte Farbüberlappungen: jedes ihrer Farbbilder liegt in der jeweiligen tatsächlichen D_c, und die injektive Abbildung V⊗Ψ kann keine ihrer nichtnullen Farbkomponenten vernichten. Also

    **ξ ≥ s.**                                 (3)

Die volle Breite des tatsächlichen Verfahrens wurde hier nicht mit der universellen Breite gleichgesetzt. Auch zusätzliche Ω- oder Y-Pfade in der wirklichen Geometrie können die schon vorhandene Farbüberlappung nicht beseitigen. Das ist die neue, beliebig-dimensionale Transferbrücke.

### 2.5 Schluss: Gruppenpreis K4 und Sechzehner-Folge [H/Ü]

Für die drei Zentralpunkte beträgt der Koeffizientenrang genau b je Punkt. An den vier Außenpunkten ist Farbe 1 voll, Farbe 2 hat Defizit dim B_i. Also

    S=3b+4b+4b−Σdim B_i=11b−Σdim B_i.

Mit (1) und (3):

    **S+ξ ≥ 10b.**                              (K4)

Für volles Λ ist nach §0 der Gruppenrang ρ=S−b, also **ρ ≥ 9b−ξ**. Besonders bei Straffheit ξ=0 (Ü: Fables W1/T1) repräsentiert jede unabhängige Relation durchschnittlich mindestens neun unabhängige Gruppengleichungen. Anders als beim Paar- oder Trägertest werden verschränkte Relationsvektoren beliebiger Dimension gemeinsam behandelt.

[H/Ü] Bei einem straffen punktdirekten Verfahren mit Ersparnis k=5m−r, l=m−dim X′ (Ω-Rechtsbreitenverlust), gilt nach Fables Bilanz b≥2k+2l und ρ≤m+2k+l, weil 2|Ω|=2(m+k) formale rechte Werte genau diese ρ Bedingungen erfüllen. Damit folgt in der K4-Familie

    **m ≥16k+17l.**

Dies ist insbesondere der Sechzehner-Satz für den hier abgegrenzten Teilbereich. Bei nichtverschwindendem Punktdefekt δ ersetzt derselbe Eingang b≥2k+2l−δ die rechte Seite durch 16k+17l−9δ; ausdrücklich kein allgemeiner 16er-Schluss. Für θ≥1 kann auch die übrige Bilanz nicht einfach unverändert übernommen werden.

[N] Kontrollwerte unter den tatsächlichen Hypothesen:

| Breite/Rang | b | S | ξ | s | ρ |
|---|---:|---:|---:|---:|---:|
|16/79|2|20|0|0|18|
|17/84|2|20|0|0|18|
|18/89|2|21|0|0|19|
|22/109 (hier erzeugt)|3|29|1|1|26|

Jeder der vier Brent-Läufe wird unabhängig geprüft, die Hypothesen werden aus den tatsächlichen Daten neu berechnet. Der 109er zeigt, dass der Term ξ in ρ≥9b−ξ nicht einfach gestrichen werden kann.

## 3. Exakte Vervollständigung und Gegenkonstruktion [H/N]

### 3.1 Konstruktionssatz ohne Straffheitsannahme [H]

Gegeben seien drei Räume D_c⊂E, erzeugt von binären Punkt-Tensoren P⊗x. Definiere W_{P,c}={x:P⊗x∈D_c}, V₀=Σ D_c. Eine mögliche Ω-Stelle wird durch einen Rahmen (P,Q,P+Q) und x∈W_{P,1}, y∈W_{Q,2}, x+y∈W_{P+Q,3} beschrieben. Ihre Klasse ist [P⊗y] in E/V₀. Rang-eins oder Nullstellen können formal in der Liste stehen, haben aber dann Klasse null.

**Satz Vervollständigung.** Wenn der Spann dieser möglichen Klassen ganz E/V₀ ist, existiert ein binärer Algorithmus der Länge höchstens

    R ≤3m+Σ_c dim D_c.                         (VC)

Herleitung: Für jede Farbe c wähle eine Basis von D_c aus Punktgeneratoren. Für jeden Generator P⊗x erzeuge zwei Y-Produkte, jeweils mit Pfadtupel ausschließlich in Farbe c (die zwei anderen Farben können alternativ als linke Nullfarbe gewählt werden). Ihre Differenz ist die Zielscheibe τ_{P⊗x}; ihre gemeinsamen Pfadbilder ergeben alle drei D_c unabhängig. Somit ist der Y-Produktspann in Π-Koordinaten das ganze Produkt D₁×D₂×D₃ und enthält alle Zielscheiben über V₀. Seine Dimension ist genau Σdim D_c+dim V₀, nicht notwendig die doppelte Farbsumme. Für jede Basisrichtung von E/V₀ wähle ein geeignetes Ω-Produkt. Sein Pfadtupel kann durch vorhandene Y-Produkte subtrahiert werden; seine Zielscheibenklasse ist gerade die vorgegebene Klasse. Dadurch wird der volle absolute Zielraum erzeugt, und der Gesamtspann hat Dimension Σdim D_c+3m. Aus den vorhandenen erlaubten Produkten eine Basis zu wählen und die Zielscheiben darin zu koordinatisieren liefert das Verfahren. Dies ist ein konstruktiver Schluss und keine reine Flachrangprüfung.

Die Idee der Umkehrung in der straffen Architektur war dort angedeutet; der Satz hier formuliert die exakte notwendige/hinreichende Bedingung für die **Produkt-Pfadtupellage θ=0** einschließlich Farbüberlappung. Für θ>0 müsste die echte gekoppelte Tupelzulässigkeit zusätzlich verwendet werden. Daher ist VC *kein* allgemeines Ranguntergrenzenkriterium für alle Verfahren.

[N] Die Vollständigkeit des möglichen Ω-Klassenspanns lässt sich linear überprüfen: für jeden der 42 Rahmen löse x+y+z=0 in den drei vorgegebenen W_{P,c}, und bilde die Klassen der Basis dieses Lösungsraums. Keine Aufzählung aller nichtnullen Rechtswerte nötig. Diese genaue Sättigung ist im Konstruktor implementiert.

### 3.2 Die echte 109er-Darstellung PrA [N]

Der Viererkreis aus §2.3 erfüllt VC: alle 24 Klassen spannen das 24-dimensionale Klassenkomplement. Der Konstruktor bildet zunächst 110 Ω/Y-Produkte, deren Spann Rang 109 hat; er wählt eine Basis und rekonstruiert alle Ausgabekoeffizienten. Ergebnis `k4-actual.json`: 22 Spalten, 109 Produkte, volle Brent-Identität exakt, alle drei Paarproduktfamilien Rang 109. Ω=24, ε=1, σ₃=1, q=0. Der gesättigte Endomorphismenraum hat Dimension 1, Hom vom naiven Einspaltenverfahren null. Kein Beleg für volle ST2, keine Behauptung über optimale Länge oder Äquivalenztypen. Das Resultat ist nur ein **echter Struktur-Gegenzeuge** zur unbedingten Gruppenpreisübertragung, kein neues besseres Tabellenresultat. Die bisherige Ausgangsvermutung m≥16k wird bei m=22,k=1 nicht verletzt.

[H] Auch der Versuch, die vierkanalige Phase zum direkten Rang-108-Verfahren zu machen, muss die Farbeinteilung ändern: die originale Summe der Farbränge ist 43, nicht 42. Das ist ein ganzer Rangschritt, der nicht durch Ersetzen der rechten Breite oder durch bloße Normalenbilanz wegfällt.

### 3.3 Exakte Prüfung beliebiger Umorientierungen [H/N]

Wenn man nur die 24 vorhandenen einzelnen Ω-Terme umorientiert, müssen die Matroidkomponenten ihrer 72 Pfadvektoren monochromatisch sein, falls die Farbspannen direkt sein sollen. Fundamentalkreise bezüglich einer beliebigen Basis bestimmen die Komponenten vollständig. Jeder Rahmen verlangt drei verschiedene Komponentenfarben. Beim 109er enthält eine einzige Komponente 48 Endpunkte und bereits bei einem Rahmen zwei Endpunkte. Damit fällt jede Umorientierung der festen einzelnen Terme. Das ist kein Ausschluss von Basiswechseln innerhalb einer Normalengruppe.

Der stärkere **Farbprojektortest** erlaubt diese Basiswechsel: Für Normalengruppe n sei E_n der Koeffizientenraum aller ihrer Ω-Stellen. Für jeden ihrer drei Punkte P sei j_{n,P}:E_n→D₀ (D₀ der unfarbige Gesamtpfadraum) die Abbildung u↦P⊗R_n(P)(u). Sie ist injektiv, aus Klassenunabhängigkeit. Setze M_{n,P}=im j. Für eine direkte Farbzerlegung muss es drei Projektoren T_c auf D₀ geben, die alle M_{n,P} erhalten, paarweise orthogonal sind und Summe I haben. Die auf E_n transportierten Projektoren

    T_{c,n,P}=j_{n,P}^{−1} T_c j_{n,P}

müssen bei festem c,n über P paarweise orthogonal sein und Summe I besitzen. Notwendig, weil jede fest markierte Ω-Basisstelle an genau einem der drei Punkte die Farbe c trägt. Für die Umkehrung verlange zusätzlich ausdrücklich die paarweise Kommutativität der neun induzierten Projektoren auf E_n. Dann sind sie simultan diagonalisierbar, und die sechs gemeinsamen Eigenräume ergeben genau die erlaubten Rahmenpermutationen. Damit hat man ein notwendiges und hinreichendes Projektorkriterium. Der Ausschluss unten benutzt sogar **nur** die notwendigen Idempotenz-/Orthogonalitätsbedingungen; die zusätzliche Kommutativität muss dafür nicht geprüft werden.

[N] Die linearen Erhaltungs-/Summenbedingungen für einen einzigen Farbprojektor ergeben eine affine Lösungsmenge `Id+L`. Beim 109er hat L Dimension 7. Alle 128 Möglichkeiten werden in den notwendigen Idempotenz-/Orthogonalitätstest eingesetzt: 27 bestehen die Bedingungen für eine einzelne Farbe, **kein Tripel** besteht. Daher lässt sich diese feste unfarbige Geometrie selbst durch beliebige Basiswechsel in den Normalengruppen nicht zu einem straffen Rang-108-Verfahren umfärben. Das ist ein kleiner exakter algebraischer Ausschluss statt 6²⁴ Orientierungen. Beim 79er prüfen wir die drei tatsächlich vorhandenen Farbprojektoren als Positivkontrolle; dort hat das lineare System 19 Freiheitsgrade, die nicht aufgezählt werden.

## 4. Weitere gezielte Konstruktionsprüfung [N]

Keine allgemeine Konstruktionsunmöglichkeit wird beansprucht.

- Vollständige Ein-Hyperplan-Absenkung einer einzelnen gesättigten Punktfläche: Beim 79er 81 Möglichkeiten (Zielrang 78), bei 79+79 1029 Möglichkeiten (Zielrang 157), beim 109er 181 Möglichkeiten (Zielrang 108). Nach VC fehlen mindestens 3, 3 bzw. 2 Klassendimensionen. Diese Tests enthalten auch die zwischen zwei Breitenblöcken gemischten Punkt-Hyperplanfunktionen. Es ist nicht die vollständige Menge aller möglichen Algorithmusänderungen.
- Gezielt zwei Punkt-Hyperplan-Absenkungen und eine neue Punktrichtung: auf 109 insgesamt 3160 verschiedene Deletionspaare, 2978 Reparaturversuche; auf Doppel-79 11726 verschiedene Paare, 6093 Reparaturversuche. Die mögliche neue Richtung muss in Schnitten der durch die anderen beiden Punktflächen eines Rahmens bestimmten Summen liegen; bei großer Schnittdimension wird nur eine Stichprobe verwendet. Kein vollständiger Klassenabschluss gefunden. Die Versuche sind im Skript reproduzierbar, nicht als universeller Ausschluss zu lesen.
- Andere K₄-Defizitarrangements in Koeffizientendimensionen 2 bis 8: 9841 gezielte Zustände mit positiver möglicher Ersparnis; vollständig nach Klassen gesättigte Modelle dieser Suche erreichen bestenfalls die Ersparnisdichte 1/22 (109er). Der unfarbige Überschuss mit möglicher dichterer Konstruktion wurde weiter mit den linearen Farbprojektoren geprüft; in der kleinen Stichprobe bis Dimension 7 blieben nur isomorphe Viererkreis-Kandidaten, die der obige Test ausschließt. Keine neue Verbesserung der bekannten Obergrenze.

Die konstruktive Seite hat damit eine klare neue Methode (VC und lineare Farbprojektoren), aber keinen Gegenzeugen zum allgemeinen 16er-Satz.

## 5. Gale-Modul: die fehlende kubische Stufe vollständig [H/N]

Unabhängige neue Strukturrechnung, nicht auf die K₄-Familie beschränkt. Notation aus Nacht X: o=|Ω|, W der Spann der Ω-Rechtswerte, w=dim W, d_p=dim D_Ω, W_P die unfarbigen Punkträume, δ=Σ dim W_P−d_p; L=3o−Σ dim W_P; `a=dim∩ W_P`. S=K[v₁,v₂,v₃] jetzt der Polynomring. Die frühere Zahl g₂ bezeichnet die minimalen quadratischen Generatoren von K=ker A (Gale-Auswertung). In diesem Abschnitt nenne ich den Cokern G und die Anzahl neuer Grade j g_j. `s₀`=Dimension des Sockels von G₀, also der unter allen drei Variablen vernichteten Elemente in Grad 0. Sie ist von Fables früherem Pfadrest s verschieden.

### 5.1 Vergleich mit einem exakten Punktmodul [H/Ü]

Nehme Klassenunabhängigkeit und a=0 an. In minimaler straffer Gegenbreite folgt a=0 aus X (A0, Ü). Für jeden binären Punkt P sei L_P der Cokern seiner rechten Auswertung, Dimension Anzahl der Ω-Stellen auf P minus dim W_P. Bilde den graduierten Punktmodul

    𝒫 = ⊕_P L_P ⊗ S/I(P),   dim 𝒫_j=L für alle j≥0.

I(P) wird von zwei unabhängigen Linearformen erzeugt. Die natürliche Auswertung der Geradenpolynome in den binären Punkten gibt eine graduierte Abbildung G→𝒫. Sie ist ab Grad 1 surjektiv (je Gerade sind die drei Punktwerte ab Polynomgrad 2 frei). Aufgrund des Frobenius-Isolationssatzes in X, der Klassenunabhängigkeit und a=0 ist sie ab Grad 2 ein Isomorphismus. In Grad 1 hat der Kernel Dimension δ; in Grad 0 sei die Abbildung beliebig. Diese präzise Vergleichsform ist der Anschluss für den Koszulkomplex.

### 5.2 Kubische Generatoren und Ende der Generatorgrade [H]

Der ursprüngliche codomain-Modul der Geradenauswertung ist T=⊕_t(p_t,q_t)⊂S/(n_t) mit den beiden Koordinaten im Grad 0 (Verschiebung um eins). Je Stelle hat er eine freie Auflösung `0→S(−2)→S(−1)^3→S²→T_t→0`. Dabei sind die drei linearen Relationen die beiden Normalenrelationen und die lineare Koszulrelation. Die Grad-0-Abbildung W*→T₀ ist injektiv (W ist aufgespannt durch Ω-Werte). Nach Eliminieren der w konstanten Erzeuger ergibt sich ein Präsentationsanfang von G durch S^{2o−w} und S(−1)^{3o}. Der Kernel der letzten Relationabbildung ist ein Modul F mit exakter Folge

    0 → S(−2)^o → F → K → 0.

Für Grade j≥3 stimmen die Zahlen der minimalen Generatoren von F und K überein: der linke Modul ist in Grad 2 erzeugt, also kann jedes seiner Elemente in diesen höheren Graden schon aus dem vorherigen Grad erzeugt werden. Eventuell redundante lineare Präsentationsgeneratoren spalten als freie S(−1)-Summanden in F ab; für j≥3 ändern sie die Generatorzahl nicht. Daher g_j(K)=dim Tor₂^S(G,Körper)_j für j≥3.

Nun Koszul im Gesamtgrad 3:

    G₀⊗Λ³V → G₁⊗Λ²V → G₂⊗V.

Beim Punktmodul 𝒫 hat jeder Punkt eine lineare Auflösung der Länge 2. In Grad 3 ist sein Koszul-Kern in der Mitte exakt das injektive Bild von 𝒫₀⊗Λ³V (Dimension L). Nach dem Vergleich aus §5.1 beträgt der entsprechende Kernel für G deshalb L+3δ: die auf den Punktmodul projizierte mittlere Stufe ist surjektiv mit Kernel (δ·dimΛ²V=3δ), die Zielstufe G₂ ist identisch mit 𝒫₂. Das eingehende Bild hat Rang dim G₀−s₀=2o−w−s₀. Also

    **g₃ = L+3δ−(2o−w)+s₀ = w+o−d_p+2δ+s₀.**    (G3)

Für Gesamtgrad ≥4 sind mittlere und Zielstufe bereits Punktmodul-Isomorphismen, die eingehende Stufe ist mindestens surjektiv. Damit Tor₂ in diesen Graden null. **K hat keine neuen Generatoren ab Grad 4.** Das ist ein allgemeiner Abschluss der früheren Gale-Hilbertformel unter den genannten Eingängen.

### 5.3 Vollständige minimale Auflösung [H]

Als algebraische Zusatzbeobachtung: T besitzt ein homogenes Nichteilernullelement (eine Linearform, die auf keiner der sieben Geraden identisch null ist; bei Bedarf endliche Körpererweiterung). Also besitzt jede Untermenge im Sinn eines Submoduls von T Tiefe mindestens 1. Aus der exakten Sequenz `0→K→S^w→im A→0` folgt nach dem Tiefenlemma Tiefe K≥2. Über dem regulären dreivariabligen Polynomring hat K somit projektive Dimension höchstens 1 (Auslander–Buchsbaum, im graduierten lokalen Ring). Diese standardalgebraische Folgerung ersetzt keinen Brent-Eingang. Die Generatorformel aus §5.2 und der Hilbertzähler der früheren (HG) ergeben nun die minimalen Syzygiengrade. Mit n_Ω=3w+o−2d_p+δ+g₂ (X, a=τ=0) gilt

    0 → S(−2)^{n_Ω} ⊕ S(−3)^{s₀} ⊕ S(−4)^δ
      → S(−1)^{3w−d_p} ⊕ S(−2)^{g₂} ⊕ S(−3)^{g₃}
      → K → 0.                                (GR)

Zur direkt nachgerechneten Koeffizientenform: für j≥2 ist dim K_j = binom(j+2,2) w − (j+2)o + L, für j=1 ist sie 3w−d_p. Die Koeffizienten des Hilbertzählers über (1−t)^3 sind in Grad 2 g₂−n_Ω, in Grad 3 g₃−s₀, in Grad 4 −δ und danach 0. Die minimalen Erzeuger sind bereits separat bestimmt; der Auflösungslängen-Eingang erzwingt dadurch die angegebenen Syzygienzahlen. Keine Annahme der Freiheit von K.

Insbesondere im punktdirekten straffen Fall ist G₁ bereits 𝒫₁; dann ist der Grad-0-Kernel auf 𝒫 genau der Sockel. Der duale Grad-0-Auswertungsvergleich identifiziert den Cokern der Abbildung G₀→𝒫₀ mit dem dualen unfarbigen Ω-Relationsraum. Dieser stimmt bei direkter Farbe und Punktdirektheit mit Λ überein. Somit **g₃=b**. Da δ=0, hängen keine Syzygien an den kubischen Erzeugern (Minimalität: Koeffizienten vom Grad 0 sind verboten); sie spalten als freie S(−3)-Summanden ab. Ist außerdem s₀=0, so spalten auch die quadratischen Erzeuger frei ab; sämtliche Syzygien sind dann quadratisch und koppeln ausschließlich lineare Erzeuger.

[N] 79,84,89 ergeben jeweils g₂=2,g₃=2,s₀=δ=0, keine höheren Generatorgrade. Die berechneten K-Dimensionen bis Grad 5 und neue Generatorzahlen stehen in der Referenzausgabe; die tatsächlichen Algorithmen sind vollständig geprüft. Der generische Auswertungsrang wächst bei diesen Verfahren um genau zwei von K₁ nach K₂ und noch einmal zwei nach K₃. Das ist ein weiterer konkreter Prüfstein gegen die Annahme, quadratische Gale-Syzygien allein würden die ganze Geometrie bestimmen.

**Anschluss an Antigravity [Ü/H].** Auf den vier straffen Defektprofilen der Breite 15 mit e=δ=1,n=4,z=3,d=5,l=0 und g₂=0 ergibt (G3)/(GR): n_Ω=4+2s, g₃=4+s+s₀, wobei s=dim V₀−d_Ω^path (s=0 für A,B,C; s=1 für D, dessen Farbsumme 28 ist). Da der Relationsrang b≤2 ist und die lokale unfarbige Punktgleichung wegen direkter Farben mit der farbgetrennten identifiziert werden kann, ist dim ker(G₀→𝒫₀)=b−1−s; also s₀≤b−1−s≤1. Es gibt genau eine quartische Syzygie, höchstens eine kubische. Mindestens g₃−3≥1 kubische Erzeuger spalten frei ab (der quartische Kopplungsvektor hat in den kubischen Generatoren höchstens drei unabhängige lineare Koeffizientenrichtungen). Diese Aussage ist ohne die alten Restregister erhältlich, schließt die Profile hier aber noch nicht selbst aus. Sie zeigt die neue Hürde: eine **einzige quartische Kopplung** bei g₂=0, nicht mehr ein beliebiger Gale-Modul.

## 6. Status und Fortsetzung

[H/N] Der erste volle Angriff bringt drei getrennte strukturelle Bausteine: (i) K4-Gruppenpreis für die unbeschränkt breite Familie aller bekannten Sparblöcke; (ii) exakte Konstruktions-/Farbprojektor-Regel einschließlich eines wirklichen nichtstraffen Gegenprüfsteins; (iii) vollständige Gale-Generator- und Syzygiengrade. Er liefert weder den allgemeinen Sechzehner-Satz noch eine ihn widerlegende Darstellung.

[V] Die nächste Scharnierfrage ist, ob der Beleg (S+ξ≥10b) über die gemeinsame ausgelassene Normale und die einseitige Außensättigung hinaus fortgesetzt werden kann. Mit beiden äußeren Farben defizitär treten gemischte Circuits auf: mehrere kleine gemischte 4-Kreis-Universalfamilien verlieren zwar eine Klassenrichtung, aber die universelle Relation muss erst in der tatsächlichen Koeffizientenrestriktion erzwungen werden. Alternativ kann die neue minimale Gale-Auflösung die fehlende allgemeine Quadratik-/Quartikkopplung präzisieren. Die nichtstraffe σ/θ-Lage bleibt eine eigenständige Hürde und darf nicht stillschweigend mit der K4-Bilanz behandelt werden.

Fortsetzung in einer weiteren Sitzung. Keine öffentliche Einreichung, keine Änderungen im Repo.

## 7. Prüfbarkeit

Prüfer-ZIP mit `POSIX-run.sh`/`run.sh`, Referenz ohne Zeiten, SHA256SUMS. Eingänge 79er aus früherem Nachtprüfer; 84/89 aus `erkundung/steigung-fuenf/pappus/3x2x17-r84-gf2.json` und `3x2x18-r89-gf2.json` am genannten Commit. Die tatsächlichen Brent-Identitäten werden gerechnet, ebenso die 109er-Rekonstruktion, das Viererkreisatom in drei Multiplizitäten, Normalensättigung, Farbprojektor-Ausschluss und positive 79er-Kontrolle, die negativen und positiven Gale-Grade sowie die Ein-Hyperplan-Tests. Die größeren gerichteten Suchprogramme stehen separat bei; ihre Resultate sind negative Suchbefunde, keine vollständigen Beweise. Insbesondere ist der echte 109er eine Gegenprobe zu ρ≥9b ohne ξ-Korrektur, die fehlende straffe Reorientierung eine zweite Gegenprobe zur bloßen unfarbigen Klassenvollständigkeit. Der vollständige 109er wird aus dem Atom reproduziert und nicht als vorgegebener Tensor übernommen.
