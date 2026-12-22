Außerhalb der Stufen, ungeprüft, kein Status.

# Binärer Dreizehner: Hasse-Stationarität, Koeffizientenspann und gemeinsame Normalen

OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert)

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Wierengas globaler Stationaritätsschluss hat einen charakteristikfreien Ersatz: selbst der erste **höhere** bewegliche Koeffizient führt unter seinen beiden Ebenenausschlüssen zum selben Widerspruch. | hergeleitet | formale Kurve einer globalen Rang-eins-Zeilenidentität, Satz H |
| Die lokale Zeilenidentität lässt sich auch in Charakteristik zwei globalisieren, wenn die Pole über beliebige erste formale Bewegungen des Schnitts fortsetzbar sind. | hergeleitet | Satz L mit ausdrücklich genannten Fortsetzungsannahmen |
| Der Schluss „H ist projektiv fest“ folgt nicht aus der maximalen Auswertung, der linearen Stiftform und den beiden Paketkeilen allein. Ein konkretes 13-dimensionales Modell erfüllt diese Bedingungen, sogar g=0, f₁=1 und Fables Farbspannsatz, hat aber einen beweglichen Auswertungskern. | hergeleitet, nachgerechnet | Negativkontrolle; **kein** Brent-Produktspann, nur zwei statt 16 Ausgabeklassen |
| Koeffizientenschranke: Sei G der binäre Spann der Koeffizienten polynomialer H-Generatoren und t die Dimension der minimalen binären Keilhülle. Dann gilt dim G ≥ 4+t. Am Dreizehner-Achterrand gilt in den beiden Zeilen (6,7,8), (7,7,7) hingegen dim G ≤ 5. | hergeleitet | κ₀=8, j=13, D=21, β=w=r; übernommene Relationsschlüsse aus dem letzten Randbericht |
| In beiden Zeilen hat der nichtnullige Keil folglich **genau eine binäre Normalenabbildung** (t=1). Es gibt drei konstante H-Generatoren und einen Generator φ₀+zφ₁ mit binären φᵢ. | hergeleitet | beide Keilmasken 4 und 8 |
| Die 28 Modellnamen `independent` und `ratio*` entfallen in den zwei Signaturen. Der erneut ausgeführte rank-one-Kontraktionsfilter lässt jeweils `only1`, `only2`, `equal` übrig. Keine der Masken 4 bzw. 8 und keine weitere numerische Registerzeile fällt allein hierdurch. | nachgerechnet | Fables 71 Zeilen / 3.791 Breitensignaturen nach Farbquotient; unveränderte neun Maskenzahlen |
| Der Koeffizienten-Normalenlift einer korrigierten Ω-Ausgabeklasse ist **auch im ganzen binären Koeffizientenspann** ein einfacher Normalentensor. Es genügt nicht, die beiden binären Rohfehler getrennt zu betrachten. | hergeleitet | Satz N, polynomialer H-Generator beliebigen Grades |
| Einzel-Slot-Schluss: Ein binäres Auswertungsfunktional darf nicht nur eine einzige inaktive Linksform treffen, wenn die zugehörigen Rechtswerte ganz X erzeugen, die reinen Farbpfade aus den inaktiven Ω stammen und t=1 ist. Der exakte zweidimensionale lokale Test schließt alle 2.254 abhängigen Paare roher Normalenabbildungen aus (900 ohne Paketwerte, 730 Rang 1, 624 Rang 2). | hergeleitet, nachgerechnet | beide Achterrandzeilen; auch mehrere gleichlinke Slots |
| (7,7,7): 165 statt 1.229 Trägerzählungen; 360 statt 2.168 Träger-/Punkttyp-Paare. (6,7,8): höchstens 350 statt 1.403 Trägerzählungen; 497 statt 1.900 Träger-/Punkttyp-Paare (konservative Eingangsliste). | nachgerechnet | zusätzliche Einzel-Slot-Bedingung, beide Paketpunktmuster |
| (7,7,7), gemeinsame Auswertung, Ebenentest und linke Schnitte: 69.084 statt 587.190 linke Zählkonfigurationen bei gleichen Paketpunkten, 260.628 bei verschiedenen; je 141 Trägerzählungen. | nachgerechnet | nach dem Trägerfilter; beide Masken bleiben |
| Der vollständige Zweig σ≠0 bei π′=4 ist nicht ausgeschlossen. | Ergebnis der angegebenen Rechnungen | kein 64er, kein Ausschluss des ganzen Profils 13.3 |

## 0. Eingänge und Abgrenzung

**Übernommen.** Auftrag `erkundung/moonshots/3213-fanokern/auftrag-chatgpt-13-3-stationaritaet.md` auf main. Alle folgenden Pfade im eigenen Repo ohne Präfix beginnen in `erkundung/moonshots/3213-fanokern/`.

- Wierenga, PALOMAR-2026-12-21-000099 (genau Version 1), [Kapitel 8](https://github.com/NicholasWierenga/matmul-rank-4x4-lower-40/blob/879ac7e4e413c470c8f92c40a545bbcba642b8a4/proof/stability.md), insbesondere die Abschnitte über zwei ausgeschlossene Ebenen, die globale Zeilenidentität und deren Stationarität. Der Beweis über ℂ wird unten nur sinngemäß benutzt. Die beiden Voraussetzungen des globalen Schritts werden nicht im binären Problem unterstellt.
- `opus-gegenlesung-produktspann.md` Teil 1, §1, Satz I g/n; `chatgpt-13-3-pi-drei.md` §3.2 und `gegenlesung-13-3-pi-drei-kern.md` §§4–6 (normierungsfreie Auswertung, äußere Keilgleichungen, Paarpakete, Ausgabeüberdeckung, f₁=1).
- `chatgpt-13-3-pi-vier-theta-zwei.md` §§1–7 (H-Dimension, Keilabbildung, gemeinsame binäre Normalen, Kontraktionsmodell); darunter §5, höchstens zwei binäre Keilrichtungen. Die Aussage über genau einen linearen beweglichen Generator war dort nur für zwei inzwischen entfernte engste Zeilen ausgeführt.
- `chatgpt-13-3-pi-vier-rest.md` §3, insbesondere §§3.1–3.2 (Punktzerfall lokaler Relationen, unabhängige Relationsräume bei r=(7,7,7) bzw. r=(6,7,8)), sowie §2 für Ausgabequotienten. Der Beleg des direkten Schnittpreises ist dort aus Lemma S übernommen. Hier werden diese Schlüsse jeweils mit ihrem Geltungsbereich benutzt; keine neue Gegenlesung der gesamten Kette.
- `fable-13-3-rest.md` §§1–3 (Klassenraum, Farbspannsatz); das Register `fable-13-3-rest/rest-nach-farbquotient.jsonl` dient als Eingang. Fables S0/S1 werden nicht aufgezählt oder gegengelesen. Für den neuen Hauptschluss wird Fables Farbspannsatz nicht vorausgesetzt; für die Negativkontrolle wird er lediglich explizit nachgerechnet.

**Übernommen, Notation.** A=F₂³, X=F₂¹³, F=F₂(z), V der Pfadraum (dim=25), E=A⊗X (dim=39). 21 reine Paarpfade (B=⊕B_c), zwei Pakete (P_i, r_{i,c}), 16 Ω. Der Ausgabekern liegt ganz im Produktspann. Mit T=F₂² sind die Paketlabels t₀,t₁,t₂ mit Summe null. Für ein Ω sind (ℓ₀,ℓ₁,ℓ₂)=(p,q,p+q) und (ρ₀,ρ₁,ρ₂)=(x,y,x+y). In diesem Bericht wird z=u₀/u₁ gewählt; die Gewichte sind damit (z(z+1),z+1,z). Es geht ausschließlich um π′=4, θ=2.

## 1. Der Hasse-Ersatz: Aussagen mit Voraussetzungen

### 1.1 Ein globaler Satz (H)

**Hergeleitet.** Sei K ein beliebiger Körper, V₀ ein Viererraum und H₀ ein Dreierraum über K. Es sei T:H₀×V₀→V₀ bilinear und während der formalen Bewegung fest. Vorausgesetzt werden:

(H1) Für x≠0 hat E_x={T(h,x):h∈H₀} Dimension mindestens zwei.

(H2) Es gibt keinen Dreierraum M⊂V₀ und keine Ebene W⊂V₀ mit T(H₀,M)⊂W.

(H3) Es gibt keine Ebene P⊂H₀ und keine Ebene W⊂V₀ mit T(P,V₀)⊂W.

(H4) Über K[[s]] liegt eine **globale** Zeilenidentität vor,

```
b(s)(T(h,x)) = a(s)(h) p(s)(x)       für alle h∈H₀, x∈V₀,
```

mit b(s)∈V₀*[[s]], a(s)∈H₀*[[s]], p(s)∈V₀*[[s]], jeweils Nichtnull-Reduktion bei s=0. Dann sind alle drei projektiven Formen konstant entlang der formalen Kurve.

**Herleitung.** Wähle h*,x* so, dass a₀(h*),p₀(x*) nicht null sind. Dividiere a(s),p(s) durch ihre Werte an diesen Vektoren und b(s) durch deren Produkt. Damit sind a(s)(h*)=p(s)(x*)=b(s)(T(h*,x*))=1. Das ändert keine projektive Form. Falls eine der normierten Formen nicht konstant ist, wähle den *kleinsten* positiven Index r mit einem Nichtnull-Koeffizienten b_r,a_r oder p_r. Alle Koeffizienten zwischen 1 und r−1 sind null.

Koeffizienten bei s⁰,sʳ,s²ʳ geben

```
b₀ T = a₀ p₀,
bᵣ T = aᵣ p₀ + a₀ pᵣ,
b₂ᵣ T = a₂ᵣ p₀ + aᵣ pᵣ + a₀ p₂ᵣ.             (H)
```

Im letzten Gleichheitszeichen gibt es **genau einen** gemischten Term, auch in Charakteristik zwei. Weitere gemischte Produkte können nicht vorkommen, da mindestens einer der beiden Indizes dann <r wäre. Wären b₀,bᵣ unabhängig, setze W=ker b₀∩ker bᵣ. Wähle 0≠x∈ker p₀∩ker pᵣ∩ker p₂ᵣ (drei Formen in Dimension vier). Alle drei b-Koeffizienten verschwinden auf E_x. Nach H1 gilt E_x=W, daher b₂ᵣ|W=0.

Für h∈ker a₀ und y∈ker p₀ liegt T(h,y) in W (erste zwei Zeilen (H)). Die dritte Zeile liefert

```
aᵣ(h) pᵣ(y) = 0
```

für alle solchen h,y. Somit verschwindet aᵣ auf ker a₀ oder pᵣ auf ker p₀. Im ersten Fall folgt aus den ersten beiden Zeilen (H) T(ker a₀,V₀)⊂W, gegen H3. Im zweiten T(H₀,ker p₀)⊂W, gegen H2. Daher bᵣ proportional zu b₀. Die Normierung an T(h*,x*) impliziert bᵣ=0. Aus der mittleren Zeile und aᵣ(h*)=pᵣ(x*)=0 folgt erst pᵣ=0 (h=h*), dann aᵣ=0 (x=x*). Das widerspricht der Minimalwahl r. ∎

**Hergeleitet (Bedeutung des Faktors 2).** In Wierengas Kapitel 8 wird aus der zweiten gewöhnlichen Ableitung das Produkt 2a′(h)p′(y) gewonnen. Dieses Produkt ist in Charakteristik zwei identisch null; genau dort versagt der gewöhnliche Ableitungsschluss. Der Hasse-Koeffizient in (H) ersetzt ihn. Nur den Koeffizienten s² zu benutzen, genügt allerdings *nicht* für eine Konstanzbehauptung: etwa z² hat in Charakteristik zwei gewöhnliche Ableitung null, ist aber nicht konstant. Die Minimalwahl r und s²ʳ behebt auch dieses Problem. Für eine rationale Familie über F₂(z) kann man formal z→z+s setzen. Bleiben die normierten rationalen Formen in dieser Entwicklung konstant, sind sie unabhängig von z (die beiden Argumente z und z+s sind algebraisch unabhängig). Die Aussage braucht keine Separabilitätsannahme an eine solche rationale Familie.

### 1.2 Wo die Ebenenausschlüsse herkommen

**Übernommen (Wierenga, Kapitel 8, sinngemäß).** Dort ist H1 aus einer vorigen Reduktion bekannt. Für H2 benutzt er die algebraische Abgeschlossenheit: Falls T(H₀,M)⊂W mit dim M=3, dim W=2 ist, so gilt wegen H1 E_x=W für 0≠x∈M. Jeder von null verschiedene λ∈W* gäbe einen injektiven und daher bijektiven Operator M→H₀*, x↦(h↦λ(T(h,x))). Seine Determinante wäre eine homogene Kubik in zwei Variablen ohne projektive Nullstelle, was über einem algebraisch abgeschlossenen Körper unmöglich ist. Das Argument unterscheidet die Charakteristiken nicht.

**Übernommen (ebenda, sinngemäß).** H3 wird aus der Symmetrisiererstruktur eines generischen Schnitts U gewonnen. Die Voraussetzungen sind: Alle T_h|_U haben für h≠0 Rang mindestens zwei, ihre Bilder erzeugen V₀; es gibt einen Raum G_s⊂Hom(U,V₀*) von Symmetrisierern, F(u)(T_hv)=F(v)(T_hu), mit trivialem gemeinsamen Kern. Falls eine Ebene P₀ von Parametern in eine gemeinsame Ebene W abbildet, dann T_h(U)=W für 0≠h∈P₀. Zwei unabhängige h haben unterschiedliche Kerngeraden auf U (sonst Verletzung H1). Für jeden Symmetrisierer hat F(·)|W daher Rang höchstens eins; Rang eins mit Wertform λ und Koeffizient q widerspricht der Symmetrie, indem man q(u)=1 und danach h≠0 mit λ(T_h u)=0 wählt. Es folgt F(U)⊂W^⊥. Wähle h außerhalb P₀ und 0≠v im Kern von U→V₀/W durch T_h. Die Symmetrie und die gemeinsame Bildüberdeckung erzwingen F(v)=0 für alle F, Widerspruch zum trivialen gemeinsamen Kern. Auch diese Herleitung benötigt keinen Faktor 2. Die Voraussetzungen sind jedoch wesentliche Zusatzdaten und nicht bloße Aussagen über die Dimension eines Stiftes.

### 1.3 Der lokale Schritt (L) und die zusätzliche Bewegungsannahme

**Hergeleitet.** Der folgende erste Koeffizient ersetzt Wierengas Globalisierungsschritt unter einer präzisen formalen Annahme. Sei U=ker f⊂V₀, auf U gelte b(T(h,v))=a(h)l(v), l|_U≠0. Schreibe P=ker a, Q=U∩ker l, A=T_i für ein i∈P. Es gebe y∈Q, 0≠z₀∈ker(A|_U)∩Q, und eine Gerade D mit A(Q)=D und T(P,y)⊂D. Für h∈P ist bT_h=μ_h f. Fordere für **jedes** g∈V₀* eine formale Familie f(s),b(s),a(s),l(s) mit den vorgegebenen Reduktionen, f(s)=f+s g+O(s²), und der lokalen Identität auf ker f(s) modulo s². T ist fest. Für h∈P (konstant) und v∈Q wähle v(s)=v+s v₁∈ker f(s) mod s². Dann f(v₁)=−g(v). Die rechte Seite hat ersten Koeffizienten null, da a(h)=l(v)=0, also

```
b₁(T_h v)=μ_h g(v).                         (L)
```

Wähle die Bewegung mit g(z₀)=1. (L) bei i,z₀ gibt μ_i=0. Wähle nun eine weitere, **dieselbe für alle folgenden h und v**, mit g(y)=1. Für h∈P schreibe T_h y=A v mit v∈Q. Dann ist μ_h=b₁(T_h y)=b₁(A v)=μ_i g(v)=0. Somit bT_h=0 für h∈P, und nach Wahl von j mit a(j)=1 setzt sich die Identität auf ganz V₀ fort: bT_h=a(h)p mit p=bT_j und p|_U=l|_U. 

Dieser Satz ist punktweise formuliert. Um anschließend H auf eine formale Kurve anzuwenden, braucht man die globale Identität entlang der ganzen Kurve (z.B. L am generischen Kurvenpunkt mit den dortigen Erweiterungen). Ein zufällig vorhandener erster Tangentialvektor reicht nicht. Insbesondere ergibt eine bloße Existenz eines Suchparameters z in einem ganz anderen Rahmen keine beliebige Beweglichkeit von f in vier unabhängigen Richtungen. ∎

## 2. Warum Satz H nicht unmittelbar am bisherigen H_v anwendbar ist

**Hergeleitet.** H_v ist hier ein Unterraum von Hom_F(X_F,A_F), nicht ein fester Dreierraum von Endomorphismen eines Vierraums. Bei drei konstanten Abbildungen und einer beweglichen Abbildung ist der natürliche Vierraum K₀=gemeinsamer Kern der drei Konstanten (binär dim 4); die beiden Koeffizienten φ₀,φ₁ bilden K₀ in A (Dimension drei) ab. Auf K₀ erzeugen die Konstanten nichts. Schon weil φ₀:K₀→A eine nichtnullige Kerngerade besitzt, gibt es 0≠x mit dim span{φ₀(x),φ₁(x)}≤1. Die Voraussetzung H1 ist in dieser direkten Interpretation also **niemals** erfüllt. Eine andere Interpretation müsste ein festes T, eine globale Rang-eins-Zeilenidentität und beide Ebenenausschlüsse erst liefern. Sie stehen nicht in den übernommenen Keilaussagen. Lässt man den gemeinsamen Kern oder die Ebene mit z wechseln, ist zudem der frei bewegliche Schnitt aus L nicht gegeben.

**Hergeleitet, nachgerechnet (`model.py`).** Konkrete Negativkontrolle, die über eine nackte Stiftmatrix hinausgeht. Sie hat dieselben Rahmen- und Farbdimensionen, jedoch keine 16 unabhängigen Ausgabeklassen.

Setze X=A₀⊕A₁⊕A₂⊕K₀, dim A_i=3, K₀=span(k₀,k₁,k₂,k₃). Die drei konstanten Abbildungen sind die Projektionen auf die A_i. Beide φ_j verschwinden auf den A_i; auf K₀ sind ihre Spalten, als binäre Fano-Punkte 1,2,4 kodiert,

```
φ₀ = [1,0,2,4],    φ₁ = [0,1,2,4].
```

Der gemeinsame Koeffizientenkern auf K₀ ist null; φ₀+zφ₁ hat generisch Rang 3 und bewegliche Kerngerade ⟨k₁+z k₀⟩. Die Auswertung aller vier H-Generatoren hat daher Rang 12. Der gesamte reine Spann enthält 21 unabhängige einfache Pfade: in den drei A_i die Pfade P⊗P für die Punktmengen (1,3,4,5,7), (1,2,5,6,7), (1,2,3,4,5,6) und auf K₀ die fünf Pfade (1,k₀), (1,k₁), (2,k₂), (4,k₃), (7,k₀+k₁+k₂+k₃). Die fünf Punkte in den ersten Blöcken enthalten ein Projektivviereck und erzwingen dort eine skalare Abbildung; auf K₀ erzwingt die letzte generische reine Bedingung, dass die beiden letzten skalaren Koeffizienten beide die Summe der beiden ersten sind. Das binäre System der reinen Keilbedingungen hat genau Dimension fünf (Reihensystem: Rang 34 in Dimension 39).

Die Paketpunkte sind P₁=2,P₂=4. Ihre rohen Rechten sind

```
(k₀+k₂, k₁+k₂, k₀+k₁+2 in A₀),
(k₀+k₃, k₁+k₃, k₀+k₁+4 in A₁).
```

In der Schreibweise der letzten zwei Einträge sind die A_i-Anteile addiert zu k₀+k₁. Die beiden gemeinsamen Keile sind die unabhängigen Normalen P_i∧1, beide mit demselben skalaren Keilkoeffizienten (bis auf die gemeinsame λ-Skalierung); die Paketbedingungen erzwingen auf dem Zweiraum der beweglichen Abbildungen genau das Verhältnis 1:z. Die beiden Paketsummen erweitern B^E unabhängig auf 23. Im Programm steht eine feste Färbung in drei Gruppen à sieben Rechte; w=(7,7,7), ŵ=(9,9,9). Die generische Auswertung von V hat Rang 25 (bereits eine Auswertung über F₄ liefert den vollen möglichen Rang). Auch Fables Gleichungen E=A⊗Ŵ_c+E_Y gelten für alle c, und f₁≤1 wird auf sämtlichen tatsächlich möglichen rechten Linien kontrolliert. Trotzdem bleiben nur zwei unabhängige Ω-Ausgabeklassen. **Kein Brent-Modell**, kein Gegenbeispiel zum angestrebten Rang. Es trennt aber präzise die bisherigen lokalen Stiftdaten von der fehlenden Ausgabekopplung. Ohne zusätzliche Nutzung dieser Kopplung kann man die Stationarität nicht erzwingen.

## 3. Ersatzhebel: die binäre Koeffizientenhülle des beweglichen H-Raums

### 3.1 Ein allgemeiner Rangpreis für den Keil

**Hergeleitet.** Wähle eine F-Basis von H_v und mache ihre Einträge durch Multiplikation mit Nennern polynomial in z. Sei G⊂Hom₂(X,A) die binäre Hülle aller Koeffizientenmatrizen dieser polynomialen Generatoren. Wir wählen keine zusätzlichen freien Generatoren aus dem Raum der reinen Gleichungen. Es gilt H_v⊂G_F, und jede φ∈G erfüllt für jeden reinen Pfad P⊗x die Bedingung φ(x)∈⟨P⟩ (polynomialer Koeffizientenvergleich).

Definiere die binären linearen Abbildungen L_c:G→Hom₂(T,Λ²A) durch

```
L_c(φ)(e_i)=P_i∧φ(r_{ic}).
```

Für alle h∈H_v gilt über F

```
L₁(h)=z L₀(h),     L₂(h)=(1+z)L₀(h).             (3)
```

Das sind genau die gewogenen gemeinsamen Keilbedingungen (λ₀=z(z+1), λ₁=z+1, λ₂=z). Sei W der kleinste binäre Unterraum im Raum der Normalenabbildungen, dessen F-Erweiterung L₀(H_v) enthält (gemeint ist der kleinste **lineare Unterraum**; man erhält ihn durch Koeffizientenvergleich nach Nennerbeseitigung). Schreibe t=dim₂ W. Aus (3) folgt L_c(G)⊂W für alle c, und L₀(G)=W. Die aus beiden Paketkeilen zusammen gezählte Dimension t ist genau die Dimension des binären Spanns ihrer skalaren Koeffizienten (Transposition der Koeffizientenmatrix von σ). Die Namen W und G sind lokal, nicht die rechten Farbbreiten W_c.

Die F-lineare Abbildung

```
L₁ − z L₀ : G_F → W_F
```

hat Rang mindestens t: Wähle t binäre Spalten, auf denen L₀ eine Basis liefert. Die Determinante des zugehörigen t×t-Minors hat nichtnulligen Leitkoeffizienten bei z^t. Ihr Kern enthält H_v (3), von Dimension vier nach dem übernommenen Rahmen. Damit gilt

**dim₂ G ≥ 4+t.**                                             (G)

Das ist ein Beweglichkeitspreis, ohne Ableitungen und ohne ein Verbot der Bewegung. Gegebenenfalls trägt er auch für höhergradige Stifte. Für σ≠0 ist t≥1; für die Fälle hier liefert der frühere Kontraktionstest t≤2.

**Hergeleitet.** Noch allgemeiner: seien j die Breite aller inaktiven Endpunkte, κ ihre Anzahl. Für φ∈G und ein inaktives Ω gilt

```
φ(x_i)=p_i α_i(φ),    φ(y_i)=q_i α_i(φ),    φ(x_i+y_i)=(p_i+q_i) α_i(φ).
```

Denn jede Koeffizientenmatrix erfüllt die drei reinen Gleichungen, und p_i,q_i sind unabhängig. Der binäre Raum der inaktiven Skalare α=(α_i) ist der Bildraum einer Abbildung von G nach F₂^κ. Wenn α=0, verschwindet φ auf dem Rechtsspann J der Inaktiven. Der reine Rechtsspann ist ganz X (übernommener Außenschnitt/P4). Ergänze J durch 13−j modulo J unabhängige Rechte von reinen Pfaden; auf jedem davon ist φ bis auf einen Skalar fest (sein zugehöriger linker Punkt). Somit dim ker(α)≤13−j. Bezeichne mit R einen erzwungenen Raum von binären Relationen unter allen α_i. Dann

```
dim G ≤ κ − dim R + 13 − j.                         (K)
```

Als einfache weitere Schranke kann man κ−dim R durch die kleinste der drei inaktiven rechten Breiten ersetzen: auf jeder Basis eines solchen Farbrechtraumes ist φ bis auf einen Skalar pro Basisvektor bestimmt, und die α_i dieser Farbe legen den ganzen Vektor α fest. Der Schlüsselschritt in (K) ist die nur eindimensionale statt dreidimensionale Ergänzung je fehlender Rechtsrichtung.

### 3.2 Die beiden Achterrandzeilen mit j=13

**Übernommen (`chatgpt-13-3-pi-vier-rest.md` §§3.1–3.2).** In beiden einzigen Breitensignaturen mit κ=8,j=13,r=(7,7,7) bzw. r=(6,7,8) gilt β=w=r, D=21. Die 21 reinen Pfade stammen daher sämtlich aus den acht inaktiven Ω. Die rechte Relation einer Farbe zerfällt nach linken Punkten: zur rechten Basis gehören gleich viele unabhängige einfache Tensoren; ein weiterer einfacher Tensor kann nur von Basisvektoren mit seinem eigenen linken Punkt erzeugt werden. Folglich treten die rechten Relationsräume als Relationen der acht Skalare α_i auf, da eine lokale Relation an einem linken Punkt unter jeder Koeffizientenmatrix von G eine skalare Relation liefert.

Bei (7,7,7) sind die drei lokalen Relationsgeraden unabhängig. Die Begründung aus §3.1 des Eingangsberichts: Sie sind paarweise verschieden (ansonsten liefert ein gemeinsamer Träger dieselbe linke Matrix und eine Abhängigkeit der Ω). Bei d=a+b fasst man die auf den drei Überlappungsgebieten konstanten linken Matrizen zusammen; entweder ein Einzelschnitt verletzt f₁=1 oder sechs reine Pfade lägen über höchstens drei Rechtsdimensionen, gegen f₃=5. Bei (6,7,8) hat die erste Farbe Relationsdimension zwei, die zweite eins, die dritte null. Der Schnitt der ersten beiden ist null (§3.2): Bei einer gemeinsamen Relation zerlege nach dem linken Punkt der ersten Farbe. Der zweite Punkt ist auf der Relation konstant. Eine nichtleere Komponente hätte x-Summe null, y- und z-Summe gleich und nichtnull (die z_i sind unabhängig). Das ergäbe zwei verschiedene reine Farbpfade über derselben rechten Linie, gegen f₁=1. Daher gibt es auch hier drei unabhängige Relationen der α_i. Diese Schlüsselschritte werden aus dem genannten Bericht übernommen; kein Rückgriff auf Fables S0/S1.

**Hergeleitet.** Weil j=13, ist die Abbildung G→F₂⁸, φ↦α, injektiv. Aus (K) folgt dim G≤8−3=5. Aus (G) bei σ≠0 folgt t=1 und dim G=5. Die α-Vektoren sind deshalb genau R^⊥, mit R dem Spann der drei übergebenen Relationsvektoren.

**Hergeleitet (Grad eins, jetzt ohne Zusatz zur Breite).** Wähle einen binären Generator S von W. Wähle h∈H_v mit L₀(h)=S (reskaliert). Dann (L₀,L₁,L₂)(h)=(S,zS,(1+z)S). Weil der Raum der reinen Gleichungen und alle L_c binär sind, liegen der konstante und der lineare Koeffizient dieses gemeinsamen rechten Werts einzeln im Bild des binären L-Systems. Wähle φ₀,φ₁ als binäre Urbilder. Die Nullkeil-H-Abbildungen sind gerade die binär definierten farbweisen Lösungen; sie haben Dimension 3 (L₀-Bild von H_v hat Rang 1). Die volle H-Basis besteht also aus diesen drei Abbildungen und φ₀+zφ₁. Die beiden binären Normalen S(e_i) sind nichtnullig und verschieden, weil andernfalls ganzer Keil in einer gemeinsamen binären Normalenrichtung läge (`...pi-vier-theta-zwei.md` §2).

Das ist nicht die Konstanz eines H-Generators. Es ist die Konstanz der binären **Hüllrichtung** seines Keils, und ein Dimensionsschluss aus den beiden Rohkanälen. Im Gegensatz zum direkten Wierenga-Transfer liefert er eine konkrete Stiftform.

### 3.3 Registerwirkung dieses Satzes

**Nachgerechnet (`register.py`).** Der Eingang enthält 71 Zeilen und 3.791 Breitensignaturen. In genau den zwei Zeilen des Satzes 3.2 wird die binäre Keildimension auf eins gesetzt. Die vier vorhandenen Listen (zwei Zeilen × die beiden Paketpunktmuster) enthielten jeweils `only1`, `only2`, `equal`, `independent` und die sechs rationalen `ratio*`-Typen. Die letzten sieben haben bereits in den kontrahierten γ-Werten zwei binäre Richtungen und fallen. Die alten Kontraktionsgleichungen werden für die ersten drei mit δ₁,δ₂∈{0,γ} erneut gerechnet. Das engt auch die von den Namen nicht ausgewiesenen δ-Typen ein. Die vier Ergebnislisten sind jeweils `only1`, `only2`, `equal`; alle vier sind nichtleer. Die 28 entfallenen Namenseinträge und die beiden eingeengten Breitensignaturen sind in `ref/rest.jsonl` dargestellt. Die Änderungen werden vom Programm erzeugt, nicht von Hand editiert. Der neue Beleg t=1 ist zusätzlich zu den Namenslisten zu lesen.

| j,κ₀,r | Verschiedene Punkte, Maske 4 | Gleiche Punkte, Maske 8 | Ergebnis |
|---|---|---|---|
| 13,8,(6,7,8) | 12 / 12 / 24 Modell-/Transversaltupel (only1/only2/equal) | 20 / 20 / 20 | beide Bits bleiben |
| 13,8,(7,7,7) | 36 / 36 / 96 | 84 / 84 / 84 | beide Bits bleiben |
| alle anderen 69 Zeilen | nicht geändert | nicht geändert | keine Übertragung des engeren Relationseingangs |

Die Tupelzahlen sind keine Realisierungszahlen. Die Gesamtmaske-Verteilung ist unverändert: 1:394, 3:917, 4:728, 5:307, 7:461, 8:192, 11:63, 12:645, 15:84. Insgesamt 2.480 Signaturen gestatten nichtnulligen Keil, 2.225 Bit 4 und 984 Bit 8 (Überschneidung erlaubt). **Keine verlorene Maske, keine ganze Zeile.** Die folgenden Trägerfilter wirken innerhalb dieser zwei Signaturen, nicht als vorgetäuschter Maskenausschluss.

## 4. Ein neuer Normalenlift (Satz N)

### 4.1 Ein polynomialer Koeffizientenvergleich

**Hergeleitet.** Sei h(z)=Σ_{k=0}^d z^k φ_k ein beliebiger polynomialer H-Generator. Für ein Ω mit unabhängigen p,q gilt aus den normierungsfreien Bedingungen

```
h(z)(z x+y) = a(z)(z p+q),       a(z) ∈ F₂[z], deg a ≤ d.
```

Der Skalar ist wirklich polynomial: paarweise unabhängige linke Richtungen erlauben binäre Dualformen, welche die rechte Seite auf a(z) bzw. z a(z) auswerten. Schreibe a(z)=Σ_k a_k z^k und v_k=φ_k(x)+a_k p. Koeffizientenvergleich liefert

```
φ_k(x)=a_k p+v_k,   φ_k(y)=a_k q+v_{k-1},    v_{-1}=v_d=0.       (N1)
```

Die äußeren Kreuzterme dürfen nicht getrennt gewählt werden. Schreibe N^c_k=L_c(φ_k). Aus (3) folgt N¹_{k+1}=N⁰_k (insbesondere N⁰_d=0). Die Pfadkeile der Ω liefern p∧v_k=N⁰_k(t₀) und q∧v_k=N¹_{k+1}(t₁)=N⁰_k(t₁). Der Ausgabeklassenvertreter in Farbe 0 ist nach direkter Paketkorrektur

```
Z=q⊗x + Σ_i t_{1,i} P_i⊗r_{i0}     mod E_Y.                   (N2)
```

Er ergibt für die binäre Auswertung φ_k den Keil q∧φ_k(x)+N⁰_k(t₁)=(p∧q)a_k, da der Fehlerterm wegfällt. Auch jedes E_Y hat dort Keil null: reine Paardifferenzen sind ausgerichtet, Paket-Dreiersummen haben den Keil N⁰_k+N¹_k+N²_k=0, nach (3) coefficientwise. Der Keilwert ist somit auf der Klasse wohldefiniert. Jede binäre lineare Relation der φ_k gilt auch für die entsprechenden a_k eines Ω (p∧q≠0). Man darf daher eine beliebige binäre Linearkombination φ aller Koeffizientenmatrizen der H-Basis nehmen, ohne Koeffizientenbeziehungen zu verlieren. Der Normalentensor der korrigierten Ω in Λ²A⊗G* ist genau (p∧q)⊗a(ω), wobei a(ω)∈G* die gemeinsame Koeffizientenform ist.

**Hergeleitet.** Für eine einzelne solche φ können zwei Fehler u,v als Kombinationen aus den v_k in (N1) auftreten. Es gilt

```
φ(x)=a p+u,       φ(y)=a q+v,
p∧u=N⁰(t₀),      q∧u=N⁰(t₁),
p∧v=N¹(t₀),      q∧v=N¹(t₁).                     (N3)
```

Die letzte noch nicht direkt abgelesene Gleichung p∧v folgt auch aus dem Keil der dritten Farbe und N²=N⁰+N¹. Die beiden rohen Normalenabbildungen N⁰,N¹ sind Elemente von W. In t=1 sind sie stets binär proportional, auch wenn sie beide nichtnullig sind. Für den erzeugten linearen Stift ist äquivalent, mit den beiden beweglichen Koeffizientenachsen e_a,e_b in G* zu schreiben

```
ℰ⁺(x)=p⊗c + u⊗e_a,       ℰ⁺(y)=q⊗c + u⊗e_b,
p∧u=S(t₀),                 q∧u=S(t₁).
```

Hier ℰ⁺(x) ist die gemeinsame Auswertung in A⊗G*, nicht die generische F-Auswertung. Nach der Klassenkorrektur wird der Keil in beiden beweglichen Kanälen exakt zu (p∧q)⊗c. Das ist der eigentliche neue Normalenpreis: Man kann binär auf **jede** Koeffizientenrichtung projizieren und erhält noch dieselbe einfache Normalenstruktur. Es ist nicht erlaubt, diese Aussage allein aus Ausrichtung auf einer generischen inneren Gerade abzuleiten; sie benutzt (N1)–(N2).

### 4.2 Rangpreis in der Koeffizientenhülle

**Hergeleitet.** Für die beiden Zeilen ist G fünfdimensional. Setze L=im ℰ⁺⊂A⊗G*: dim L=12 oder13. Der Keilbildrang des Ausgaberaums ist

```
ζ = dim span { u∧x : u∈A, x∈L } ⊂ Λ² A⊗ G* .              (N4)
```

Alle 16 Ω müssen diesen Raum über ihre einfachen korrigierten Normalensäulen erzeugen. Insbesondere, wenn I_in der Normalenspann der acht Inaktiven ist, gilt ζ−dim I_in≤8. Das ist eine gemeinsame, nicht dreifach getrennte Normrechnung. Ein einzelner φ∈G mit rechtem Bild einer Ebene liefert schon ζ_φ=3, denn alle Keile mit dieser Ebene erzeugen ganz Λ²A. Das wird im nächsten Abschnitt benutzt.

**Hergeleitet.** Bei dim L=13 liefert der gemeinsame Kern K₀ der Konstanten eine zusätzliche engere untere Schranke ζ≥14. Auf K₀ haben φ₀,φ₁:K₀→A gemeinsam Rang vier. Die Annullatoren des Keilbildes auf A⊗K₀ entsprechen Paaren alternierender 3×3-Matrizen N₀,N₁ mit N₀φ₀+N₁φ₁=0 auf K₀. Zwei unterschiedliche nichtnullige N_i haben verschiedene Kerngeraden und das gemeinsame horizontale Band [N₀,N₁] Rang drei; sein Kern in A² hätte nur Dimension drei, kann also das vierdimensionale gemeinsame Bild nicht enthalten. Ein nichtnulliges Paar muss daher einen Nullblock haben oder N₀=N₁. Entsprechend muss eine der drei Spezialisierungen φ₀,φ₁,φ₀+φ₁ auf K₀ Rang höchstens eins haben. Rang null würde gemeinsamen Rang vier verhindern. Zwei dieser Spezialisierungen können nicht gleichzeitig Rang eins haben, weil die beiden ursprünglichen Maps dann zusammen Rang höchstens zwei hätten. Somit hat der Annullator Dimension höchstens eins (für eine vorgegebene nichtnullige Kerngerade gibt es über F₂ genau eine nichtnullige alternierende Matrix). Der Keilbildrang auf K₀ ist also mindestens fünf, dazu kommen neun unabhängige Normkoordinaten der Konstanten. Sind die drei Spezialisierungen alle von Rang ≥2, gilt ζ=15.

**Nachgerechnet (`pencil.py`).** Normalisiere φ₀ auf seine vier möglichen Ränge r=0,1,2,3 (Zeilen- und Spaltenwechsel), und durchlaufe alle 2¹² binären φ₁ zu jeder solchen φ₀. Generischer Rang drei wird über F₁₆ exakt entschieden (Minordegree ≤3, irreduzibles Polynom x⁴+x+1). Die Kandidatenzählung ist keine Orbitzählung: (gemeinsamer Rang, Keilrang)=(3,3),(3,5),(3,6),(4,5),(4,6) mit 2.522, 2.042, 1.444, 1.456, 6.064 Kandidaten. Bei gemeinsamem Rang vier entsteht Rang fünf genau bei einer Spezialisierungsrangfolge (1,3,3) bis auf Permutation. Der kleine Stift in §2 liegt in (4,5), mit Spezialisierungsrängen (3,3,1). Entscheidend ist, dass keine allgemeine Stationarität aus dem Stiftrang folgt.

## 5. Der Einzel-Slot-Schluss und die beiden Achterrand-Trägerregister

### 5.1 Lokaler exakter Schnitt

**Hergeleitet.** Angenommen, φ∈G trifft von den inaktiven α_i ausschließlich Slots mit derselben geordneten Linksmatrix (p₀,q₀), und mindestens einen davon nichtnullig. Hier ist j=13, die inaktiven Rechten erzeugen X; alle reinen Pfade stammen aus den Inaktiven. Das Bild φ(X) ist folglich genau die Ebene ⟨p₀,q₀⟩, und die drei puren Farbspannen werden auf die drei einzelnen Diagonaltensoren p₀²,q₀²,(p₀+q₀)² projiziert. Der volle Ausgabekern erfordert in dieser Projektion den gesamten dreidimensionalen Normalenspann.

Normiere p₀=1,q₀=2, p₀+q₀=3. Setze M_c=span{(1,2,3)_c⊗(1,2,3)_c}. Jedes projizierte Paketrecht r_{ic}' liegt in ⟨1,2⟩, hat Keil mit P_i gleich N^c(e_i), und ergibt einen Vertreter P_i⊗r_{ic}' mod M_c. Für beide Pakete und jede Farbe lassen wir **alle** solchen Vertreter zu, sogar unabhängig voneinander und von Ω zu Ω. Bei Summenlabels benutzen wir die entsprechenden Minkowski-Summen der Cosetlisten. Nichts wird durch diese Übermenge ausgeschlossen, was ein tatsächlicher gemeinsamer Satz von Paketrechten leisten könnte.

Um einen nichtnulligen Normalenbeitrag zu liefern, muss ein Ω in (N3) den Skalar a=1 haben. Für p,q unabhängig bestimmen p∧u,q∧u das u eindeutig (oder es existiert nicht); ebenso v. Setze x'=p+u,y'=q+v. Verlange x',y'∈⟨1,2⟩ und in allen drei Farben den passenden Coset. Der Normalenbeitrag ist dann p∧q. Alle Inaktiven mit φ(ρ)=0 tragen nichts; diejenigen mit a=1 denselben ursprünglichen Normalenpunkt. Die Y tragen nach der Klassenkorrektur nichts. Der Test zählt den Spann aller **überhaupt** zulässigen Normalen; schon dieser Spann muss drei Dimensionen erreichen.

**Nachgerechnet (`local_general.py`).** Es gibt 49 geordnete Paketpunktpaare P,Q, für jedes 16 binäre Möglichkeiten für N⁰ (je Paket ein Keil aus der zweidimensionalen Ebene der Normalen am Paketpunkt), ebenso 16 für N¹. Alle 12.544 Kombinationen werden exakt durchlaufen, mit N²=N⁰+N¹. 6.768 haben nicht einmal die benötigten Paketcosets. 3.760 haben Normalenrang 1, 1.824 Rang 2, 192 Rang 3. In allen 192 Rang-3-Fällen sind N⁰,N¹ unabhängig. Für t=1 sind sie abhängig: dort gibt es 2.254 Eingänge, davon 900 ohne Paketwerte, 730 Rang 1, 624 Rang 2 und **null** Rang 3. Das beweist den Einzel-Slot-Ausschluss unter den obigen Voraussetzungen. Die vier Werte x',y' und ihre Summe dürfen auch null sein; dies ist in den Optionen ausdrücklich zugelassen. Kein Auswertungsfilter aus einem fremden Zweig mit u>1 wird benutzt.

**Hergeleitet (zusätzliche Folgerung für zwei Keilrichtungen).** Der lokale Prüfer ergibt für einen Einzel-Slot sogar ohne t=1, dass N⁰,N¹ unabhängig sein müssen. Ist U⊂G ein binärer linearer Raum, dessen sämtliche Nichtnull-Abbildungen nur Slots mit einer festgehaltenen geordneten Linksmatrix treffen (bei voller inaktiver Rechtsspanne und reinem Spann aus diesen Slots), so muss auf U\{0} bereits N⁰≠0 gelten. Da N⁰:U→W linear ist, folgt dim U≤t. Bei t=2 und dim U=2 sind beide N⁰,N¹ Isomorphismen U→W, und N⁰+N¹ ebenfalls. Nach Identifikation durch N⁰ ist N¹ ein Automorphismus eines binären Zweiraums ohne Eigenvektor mit Eigenwert 1 (also Ordnung drei). Das ist eine weitere exakte notwendige Bedingung, die aber hier nicht an den übrigen Registerzeilen mit t=2 aufgezählt wird.

**Nachgerechnet (`local_width2.py`).** Zur Abgrenzung: Ohne die Hasse-Gleichung (N3) kann die rein kombinatorische Projektion zunächst durchaus den vollständigen Ausgaberaum der Breite zwei erreichen. Ein Beispiel: Paketpunkte 1,4, Paketrechte (0,0,0) und (0,1,2) in der zweidimensionalen Projektion; Y-Ausgabe Rang 4 und insgesamt projizierter Ausgabespann Rang 6 nach Zulassen von 12 Ω-Labelvertretern. Dies ist ein lokales Gegenmodell zum Argument ohne Koeffizientenkopplung, keine größere Zerlegung. Der Ausschluss in §5.1 benutzt wesentlich die neuen Normalengleichungen.

### 5.2 Ein exakter Trägerfilter

**Hergeleitet.** In den beiden j=13-Zeilen ist G isomorph R^⊥⊂F₂⁸ (§3.2). Wähle drei unabhängige Relationsvektoren a,b,d als Basis von R und speichere pro Slot die Mitgliedschaft v_i∈F₂³ (Bitmuster in diesen drei Relationen). Ein Binärvektor ε auf den acht Slots ist genau dann als Koeffizientenfunktional realisierbar, wenn Σ_{i:ε_i=1} v_i=0. Deshalb muss für jede Gruppe mit **derselben geordneten linken Matrix** die Liste der v_i linear unabhängig sein. Sonst entspricht eine nichtleere Teilmenge dieser Gruppe dem verbotenen Einzel-Slot-Funktional. Insbesondere:

1. Kein Slot darf Mitgliedschaft null haben.
2. Zwei Slots mit derselben Mitgliedschaft dürfen nie dieselbe Linksmatrix haben.
3. Drei oder mehr Mitgliedschaften derselben Linksmatrix dürfen keine nichtleere Summe null haben.

Bei r=(7,7,7) erzwingen zwei der drei gesetzten Mitgliedschaftsbits die ganze Linksmatrix (zwei der drei äußeren Punkte). Bei r=(6,7,8) gehören die ersten zwei Bits zur selben Farbe 0: dort ist die Matrix genau dann durch die gesetzten Relationen fixiert, wenn zusätzlich Bit 2 der zweiten Farbe gesetzt ist. Die Fälle überlappender Relationen derselben Farbe werden so nicht mit zwei unabhängigen äußeren Punkten verwechselt.

**Nachgerechnet.** `support_lift.py` und `support_lift2.py` verwenden die 1.229 überlebenden Mitgliedschaftszählungen aus `support777.py`, `support777_more.py`, `support777_exact.py` (übernommene Programme des letzten Randberichts aus dem gleichnamigen Repo-Verzeichnis). Die beiden punktweisen schnellen Regeln entfernen 512 Zählungen wegen einer Nullmitgliedschaft und 549 wegen einer fixierten wiederholten Linksmatrix. Es bleiben 168 und 369 Punkt-/Trägertyp-Paare. Der vollständige Test der tatsächlich erlaubten linken Matrixschlüssel in diesen 168 Zählungen (je Mitgliedschaft werden nun **genau** so viele verschiedene Schlüssel gewählt, wie Slots vorhanden sind; jede Schlüsselgruppe muss aus unabhängigen Mitgliedschaftsvektoren bestehen) entfernt weitere 3 Zählungen und 9 Typ-Paare. Verbleibend 165 und 360. Die frühere Aggregationsprüfung wird weiter benutzt; keine Zulässigkeit eines tatsächlichen Brent-Systems wird daraus gefolgert.

**Nachgerechnet.** `support_lift678.py` benutzt die konservative Liste aus dem gleichnamigen früheren `support678.py` (dort wurden 1.293 Punkt-/Typ-Paare ohne den aufwendigeren Actual-left-Test behalten, also ausdrücklich eine Übermenge). Ausgang: höchstens 1.403 Zählungen, 1.900 Paare. Wegen Nullmitgliedschaften entfallen 552 Zählungen / 762 Paare, wegen fixierter wiederholter Schlüssel 501 Zählungen / 641 Paare. Die verbleibenden 350 Zählungen und 497 Paare haben mindestens eine linke Matrixwahl, die den hinzugekommenen Isolationsfilter und die alte Aggregationsbedingung besteht. Kein Anspruch, dass die konservative Ausgangsliste exakt die tatsächlich realisierbaren Träger zählt.

**Zusammenfassung.** In der (7,7,7)-Zeile sind in diesem Sinne 1.064 von 1.229, in der (6,7,8)-Zeile 1.053 von 1.403 schon gezählten Trägerzählungen nicht mehr möglich. Die Einschränkung wirkt erst jetzt in **allen** nichtnulligen Keilmodellen dieser Zeilen, weil §3.2 die binäre Keildimension eins erzwingt; vorher wäre der lokale Singleton-Test nur auf eine Teilform des Keils anwendbar gewesen.

### 5.3 Noch ein gemeinsamer Schnitt auf den restlichen (7,7,7)-Schlüsseln

**Hergeleitet.** Die Koeffizienten c_i∈G* lassen sich vollständig aus der Relation der acht Slots gewinnen, indem man die acht Standardvektoren modulo R nimmt (G*=F₂⁸/R). Für eine Wahl ihrer tatsächlichen p_i,q_i ist der kombinierte Auswertungsraum

```
L = span{p_i⊗c_i, q_i⊗c_i : i=1,...,8}
```

bekannt, da j=13. Sein Rang muss 12 oder13 sein. Die reinen Farbtensoren haben dort Bilder p_i⊗p_i⊗c_i usw.; der reine Gesamtbildrang muss ≥21−(13−dim L) sein: falls dim L=12, hat ℰ⁺ eine binäre Kerngerade, und auf dieser kann wegen f₁=1 höchstens eine reine Pfaddimension liegen (falls dim L=13 gibt es keinen Verlust). Zugleich muss ζ−dim I_in≤8 aus (N4) gelten. Alle diese Tests arbeiten auf dem **selben** gemeinsamen Bildraum, nicht mit separat günstigen Farbquotienten.

**Hergeleitet, nachgerechnet (`local_plane.py`, `plane_support.py`).** Wenn ein Funktional ε∈R^⊥ nur inaktive Geraden mit derselben Normalenrichtung trifft, ist sein rechter Auswertungsraum genau die entsprechende Fano-Ebene. Die lokalen reinen Farbspannen sind nun Teilspannen der drei Punktquadrate dieser Ebene. Das lokale Modell des vorigen Abschnitts kann vollständig auf jede der 49 möglichen geordneten Dreiermasken ausgedehnt werden, bis auf Farbumbenennung und Punktpermutation sechs Typen. Der Prüfer testet diese Typen über dieselben binären Normalen-/Packet-Coset-Gleichungen. Für Normalenrang drei müssen (a) beide Paketpunkte außerhalb der Ebene liegen, (b) die beiden binären Koeffizienten ε(e_a),ε(e_b) dürfen nicht beide null sein; (c) ist eine Farbe lokal nur mit einem Punkt besetzt, muss ihr entsprechender Rohkoeffizient (a,b oder a+b) eins sein. Sind zwei Farben Einpunktfarben, fällt die ganze Projektion (Singleton). Die Koeffizientenbedingung gilt für alle nichtnulligen solchen ε; ein dreidimensionaler Unterraum davon kann nicht injektiv in F₂² abgebildet werden. Auch die Punkte müssen für sämtliche dieser Geraden gleichzeitig außen liegen. Das Programm prüft daher die gemeinsame Außenmenge, die binären Achsenbedingungen und die vorigen Rangbedingungen.

**Nachgerechnet (`combined_support.py`).** Von den 165 Trägerzählungen und 360 Träger-/Punkttyp-Paaren haben die gemeinsamen zugelassenen linken Matrizen 587.190 Zählkonfigurationen (die Punktvertreter sind bis auf GL₃, die Slots innerhalb identischer Mitgliedschaftstypen ungeordnet). Mit den gemeinsamen Rängen fallen 6.042 (Auswertung nur 11), 125.898 (Ausgaberang 12, aber reiner Bildrang nur 19 statt 20). Die übrigen 455.250 haben kombinierte Keilbilddimension 15, inaktiven Normalenrang 8, davon 9.114 Auswertungsrang 12 und 446.136 Rang 13. Der vorab beschriebene gemeinsame Ebenenschnitt entfernt weitere 249 Zählkonfigurationen (kein gemeinsamer äußerer Punkt); 1.212 der sonst übrigen lassen nur einen gemeinsamen äußeren Punkt zu und daher nicht zwei verschiedene Paketpunkte. Es verbleiben:

| Paketmuster | Zählkonfigurationen | Träger-/Punkttyp-Paare | verschiedene Trägerzählungen |
|---|---:|---:|---:|
| verschieden | 453.789 | 345 | 165 |
| gleich | 455.001 | 345 | 165 |

In beiden Zeilen davon 446.136 Kandidaten mit Auswertungsrang 13, über 318 Träger-/Punkttyp-Paare. Die Prüfung deckt erst die inaktiven linken Matrizen und notwendige allgemeine Bedingungen der Pakete ab; die tatsächlich acht aktiven Ω und die vollständige Paketwertgleichung sind noch nicht gemeinsam eingesetzt. Keine Zeile oder Maske wird daraus gestrichen. Die (6,7,8)-Zeile braucht als eigenen nächsten Schritt dieselbe gemeinsame Auswertung der übrigen 350 Trägerzählungen.

**Hergeleitet (zusätzlicher Punkt-/Geradenpreis).** Der elementare linke Schnitt aus Fables §6.1 lässt sich hier direkt in die tatsächlichen inaktiven Schlüssel einsetzen, ohne S0/S1 aufzuarbeiten. Sei V_P=V∩(P⊗X)^3. Auf dem vollständigen Produktspann hat der Quotient A→A/P einen Kern der Dimension 13+dim V_P: über jedem verschwindenden Pfad dürfen dessen Ausgabeklassen in P⊗X korrigiert werden. Der kleinere Tensor ist ⟨2,2,13⟩ mit übernommener Untergrenze 46 (Hopcroft–Kerr, wie in Fables §6.1 angeführt), also dim V_P≤64−13−46=5. Für eine Fano-Gerade Λ ist analog dim V_Λ≤64−26−26=12, aus dem Format ⟨1,2,13⟩. Die reine Punktzahl π_P ist in dieser Zeile exakt die Anzahl der inaktiven Farbkomponenten am Punkt P abzüglich der dort getragenen Relation; insgesamt Σ π_P=21. Weil jede reine Farbe von rechts direkt nach Punkten zerfällt, liegen auf Λ genau Σ_{P∈Λ} π_P reine Dimensionen. Jedes Paket auf P bzw. Λ fügt zwei unabhängige Labeldimensionen hinzu. Deshalb gelten für zwei gleiche Paketpunkte P die Schranken π_P≤1 und Σ_{Q∈Λ}π_Q≤8 für alle Λ durch P; für zwei verschiedene Paketpunkte gilt π_P≤3 an beiden und die entsprechende Geradenbilanz 12−2·(Anzahl Paketpunkte auf Λ). Ohne Pakete gelten 5 und 12.

**Nachgerechnet (`combined_support.py`, letzter Abschnitt).** Wird der Punkt-/Geradenpreis mit der gemeinsamen Außenmenge aus dem Hasse-Ebenentest kombiniert, schrumpft der restliche (7,7,7)-Raum nochmals auf 260.628 linke Zählkonfigurationen bei verschiedenen Paketpunkten (300 Träger-/Punkttyp-Paare, 141 Trägerzählungen) bzw. 69.084 bei gleichen Paketpunkten (291 Paare, ebenfalls 141 Trägerzählungen). Dieser Zusatzfilter nutzt die bekannte linke Schnittmethode, ist keine weitere Stationaritätsannahme. Die jeweils verbliebene Zählkonfiguration ist weiterhin keine Realisierung; beide Masken bleiben.

## 6. Genauer verbleibender Auftrag und Grenze

**Hergeleitet.** In beiden Achterrandzeilen hat der gesamte Keil nun die Form einer einzigen festgewählten binären Abbildung S und eines H-Generators φ₀+zφ₁. Die alte Aufzählung möglicher F-Verhältnisse ist dort entbehrlich. Der Normalenlift setzt die eigentliche rechte Fortsetzung mit einem *fünfdimensionalen* binären Koeffizientenraum auf. Bei (7,7,7) ist für jede verbleibende linke Konfiguration der Raum L aus §5.3 fest. Bei Rang 13 ist ℰ⁺ injektiv: Rechtsvektoren und ihre Tensoren können unmittelbar in L identifiziert werden. Bei Rang 12 fehlt noch eine einzige gemeinsame binäre Kerngerade; dort ist ein gesonderter Lift nötig. Die einzeln erlaubten Paketcosets reichen nicht aus; sie müssen in allen Projektionen mit demselben Paketwert und derselben binären Achsenwahl e_a,e_b und den acht aktiven Schlüsseln realisiert sein. Genau diese globale Kopplung bleibt offen.

Für die übrigen 69 Zeilen ist die obere Schranke dim G≤5 nicht hergeleitet (die Relationendaten und j reichen so nicht aus). Ein zweiter beweglicher Generator kann dort vorkommen. Satz H liefert keine pauschale Elimination; der neue Satz N dagegen ist polynomial und gilt auch in dieser allgemeineren Form. Er erfordert die genaue Zweier-Rohgleichung (3), nicht bloß eine obere Zahl beweglicher Generatoren.

**Ein Satz zur Reichweite.** Für π′=3 mit L=0 lassen sich (G) und N ebenso ableiten, wenn die ganze verbleibende Keilquelle in einer entsprechenden ternären Rohgleichung (3) erfasst wird; die Paket- und Trägerzählungen wurden hier nicht auf π′=3 übertragen.

## Reproduktion

**Nachgerechnet.** Das ZIP enthält eine lokale Kopie des Fable-Eingangs (SHA-256 `edbbb82bfc353ea6ca6e101d1ceda7a7b251c090980e4a88409c88656ea87f81`), die genannten Programme, die vollständigen Ausgaben, und das neue Restregister. `run.sh` setzt PYTHONSAFEPATH=1, führt alle Schritte in einem temporären Verzeichnis aus und vergleicht sämtliche Referenzausgaben am Ende mit `diff -u`. Nur Python 3 (Standardbibliothek) und Bash werden benötigt. Die übernommenen Skripte `contract.py`, `contract_filter.py`, `filter.py`, `support777.py`, `support777_more.py`, `support777_exact.py`, `support678.py` stammen aus den oben genannten Repo-Unterordnern und dienen als Eingänge; die weiteren Filter und Negativkontrollen sind neu. Kein Suchnegativ eines approximativen Solvers, keine Zufallsfilter. Die festen Modelldaten in §2 werden algebraisch kontrolliert, nicht als 64er interpretiert.

Voller Lauf: 94,526 Sekunden (Walltime) mit `PYTHONSAFEPATH=1`, Exitcode 0; alle elf Referenzdateien stimmen byteweise. Keine Änderung am Repo, kein Lean-Bau, keine Fremdmodell-Anfragen. Kein anderer π′-Fall und keine andere Zielbreite bearbeitet.
