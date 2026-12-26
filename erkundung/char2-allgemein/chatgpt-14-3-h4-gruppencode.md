Außerhalb der Stufen, ungeprüft, kein Status.

# Profil 14.3 H4: Gruppencodes, Zweifarbenkern und gemeinsamer Brent-Lift

Dot (ChatGPT; genaue Modellversion nicht verifiziert), 26.12.2026.

**Lesestand (nachgerechnet):** [8e7ca86dda0e0496ad16b8b82445bd0611afe33c](https://github.com/Justus42/matmul-rank-n2m/commit/8e7ca86dda0e0496ad16b8b82445bd0611afe33c), erster Commit auf der Main-Linie mit der Auftragsdatei laut GitHub-Pfadhistorie. Die drei übernommenen Register sind bytegleich mit den Dateien dieses Lesestands. Nur gelesen; keine Änderung am Repo.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **Alle 36 Neunerzweige mit β=(6,7,10), w=(6,7,9) ausgeschlossen.** | Hergeleitet, nachgerechnet | κ₀=9, g=t=9, s*=1, k=1; Masken 215, 241, 265, 286, je neun Zweige, unter den Eingängen |
| Zweifarbenrelation erzwingt drei gegen zwei Punktgruppen, einen vollständigen K₃,₂ mit Kantenmultiplizitäten und nur 31 mögliche Koeffizientenkerne je Kantenmuster | Hergeleitet | derselbe Zweig, keine ungebundene Transporterwahl |
| 167 184 lokale Modelle → 9 692 Bildgruppenbahnen; 36 Graphen → 2 → **0** | Nachgerechnet, vollständige Enumeration des beschriebenen Zweigs | die rohe Brent-Oberraumsuche hat keine Suchgrenze |
| **Neue Gruppencode-Schranken für alle übrigen κ₀=7,8,9**, einschließlich t>g | Hergeleitet, nachgerechnet | gemeinsamer Koeffizientenkern, Gruppenblöcke und Lemma S auf Teilcodes |
| Neuner β=(7,7,9): 134 → 88 → **79** Koeffizientenmultimengen bis GL₄; nach der Skalarquotientenkopplung 354 034 geordnete Gruppencodewahlmöglichkeiten je Vertreter | Nachgerechnet, notwendige Filter | alle 23 verbleibenden Neunervertreter; keine vollständige Orientierung/Hebung |
| Achter: 63 → 40 Koeffizientenmultimengen; Siebener: 27 → 23 (j=12) bzw. 13 (j=13) | Nachgerechnet | alle konkreten Slotprofile; keines davon vollständig ausgeschlossen |
| **Rest: acht Masken, aber nur 220 statt 256 Auswahlzweigen; 33 statt 69 Rohgraphen.** | Nachgerechnet | 172 Neuner, 44 Achter, 4 Siebener; 1 075 Slotregistereinträge |

**Kern (hergeleitet):** Der asymmetrische Neunerrand besitzt eine wirkliche Zweifarbenrelation. Sie zwingt nicht lediglich die Dimensionen, sondern alle fünf farbinternen Relationen auf einen gemeinsamen K₃,₂-Kern. Die gemeinsame Koeffizientenzuordnung wird dadurch zu einem Quotienten eines Fünferraums nach einer Geraden. Danach ist die rohe Hebung bis auf eine gemeinsame Scherung eindeutig. Im letzten Schritt ist es nicht nötig, den Transporter, alle aktiven Produkte und beide Y-Pakete blind zu suchen: Die vollständigen Labelgleichungen sind auf einem festen Gruppenmodell linear. Selbst der Spann *aller* Produktvariationen einer gemeinsamen affinen Lösungsmenge reicht bei keinem der Restgraphen für Brent aus.

## 1. Übernommene Eingänge

**Übernommen.** CA = `erkundung/char2-allgemein/`. H4T = `CA/chatgpt-14-3-h4-transporter.md`, §§1–5 und Register `ref/plane-rest.jsonl`, `ref/qregister.jsonl`, `ref/keptgraphs.jsonl`. H4R = `CA/chatgpt-14-3-h4-rest.md`, besonders §§1–3,6; H4NB = `CA/chatgpt-14-3-h4-nichtbinaer.md`. Sätze A–H, K, L, KV, KM, N, (IH₁₄) ausschließlich in der dort eingeführten Form. Satz D und K4 aus `erkundung/moonshots/claude/opus-satz-k-d-allgemein.md` §3. Punktdirektheit und Ausrichtung in der H4NB/H4T-Lage. Kein Eingang R₂(14). H5/H6 nicht bearbeitet.

**Übernommen und gelesen:** AG = `CA/antigravity-saettigungsstarre.md` §§1–2 (Lemmata 2–4); OG = `erkundung/moonshots/opus-gegenlesung-starre-astra.md`, Teil 1A (a) und Teil 2 Punkt 3. Insbesondere K4 und f₁≤1 schließen Zweifarbenrelationen bis Gewicht fünf und die Verteilung (2,2) aus. Das Eckpunktlemma für (2,3) setzt k=0 voraus und darf bei k=1 nicht als Ausschluss benutzt werden. AGs Hauptsatz zur Sättigung setzt κ=d_J+1 voraus, hier gerade nicht erfüllt.

**Präzisierung (hergeleitet):** OG Teil 2 Punkt 3 „zwei Inaktive mit gleichem ν teilen eine Gruppe“ steht im dortigen k=0-Eingang. Bei k=1 liefert allein die genannte Koeffizientenschnittrechnung für einen eindimensionalen Koeffizientenraum f≤7, nicht f≤5. Sechs Gruppen sind damit nicht unmittelbar verboten. Ich verwende die Aussage daher nicht ungekennzeichnet in H4. Unten §4.1 steht die tatsächlich zulässige Transporterfassung.

**Übernommen:** A=F₂³, X=F₂¹⁴. β=23, 46 reine Paarprodukte, 17 Ω und sechs Y in zwei Dreierpaketen. G=⊕ W_{c,p} mit Summenabbildung s:G→X, J=ker s der Dimension neun. Die p⊗W_{c,p} sind über sämtliche Gruppen direkt; zwei verschiedene W_{c,p} haben keinen gemeinsamen Nichtnullrechtsvektor (f₁≤1). Für Inaktive gelten
```
p_i+q_i=r_i,  x_i+y_i=z_i,
ℰ(x_i)=p_i⊗ν_i, ℰ(y_i)=q_i⊗ν_i, ℰ(z_i)=r_i⊗ν_i,
β_i=[q_i⊗x_i] mod B^E unabhängig (K4).
```
ν_i≠0 folgt aus K4 und k=1: sonst lägen zwei verschiedene nichtnullige Rechte im eindimensionalen Kern. Bezeichne κ=κ₀, g=Rang der inaktiven Gruppentupel, b=Gruppenrang, j=Inaktivrechtsspann, t=b−j; der fehlende Slotbestand hat s*=23−b Richtungen.

**Übernommen (H4T §2.2):**
```
M = ⟨3,4,8,16⟩ ⊂ N, h=5, dim M=4,
U = A⊗M + ⟨4⊗1⟩, k=1,
X₀ = ℰ⁻¹(A⊗M), dim X₀=13,
η_X  = Koeffizient der zusätzlichen Richtung am Punkt 4.
```
Die Ziffern in N sind binäre Bitwerte. Alle Inaktiven liegen in X₀ und haben gemeinsame Koeffizienten ν_i in M. Für κ=8,9 ist X_in=X₀; für κ=7 gilt j∈{12,13}. Die Gruppe außerhalb X₀ hat linken Punkt 4. Für alle κ=9 gibt es genau den einen fehlenden Slot (c,p)=(2,4), g=t=9. Die neue Rechnung verwendet die genauen H4T-Register; sie leitet deren gesamte frühere Kette nicht erneut her.

**Übernommen (H4T §1):** Gleichung (L) mit zwei tatsächlichen Dreierpaketen an P=1,Q=2:
```
p⊗w + t₁ P⊗r_c + t₂ Q⊗s_c ∈ B_c.
```
Die Y-Produkte einer nativen Dreierliste (r₀,r₁,r₂) am Punkt P sind b(0,P;r₁+r₂,r₁), b(P,0;r₀,r₀+r₂), b(P,P;r₀,r₁); dasselbe an Q. Dies sind sechs Produkte, nicht der H5-Fall. Das Produkt b(p,q;x,y) besteht aus den vier Blöcken p⊗x,p⊗y,q⊗x,q⊗y; die Brent-Zielabbildung ist τ(v)=(0,v,v,0), v∈A⊗X.

## 2. Ansatz 1: exakter Gruppencode des asymmetrischen Neunerrands

### 2.1 Direkte Farben und die eine Zweifarbenrelation

**Hergeleitet.** κ=9, β=(6,7,10), w=(6,7,9). H4T gibt genau einen Slot in Farbe 2 am Punkt 4, sichtbar in η_X; daher b=(6,7,9), j=13, t=g=9. Die tatsächlichen Farbrechtsspannen der Inaktiven W_c^{in} haben Dimensionen v=(6,7,8): in 0 und 1 fehlt kein Slot; in Farbe 2 erhöht der η-Slot den Rechtsspann um genau eins. W_0^{in}+W_1^{in}=X₀, weil z_i=x_i+y_i. Wegen 6+7=13 ist diese Summe direkt.

Sei L_c⊆F₂⁹ der Code der Gruppengleichungen in Farbe c (Summe der Rechte verschwindet getrennt in jeder Punktgruppe). Seine Dimension ist 9−b_c. Es gilt
```
dim L₀=3, dim L₁=2, L₂=0,
ker(Σ a_i x_i)=L₀, ker(Σ a_i y_i)=L₁
```
wegen v₀=b₀, v₁=b₁. Die Dim 8 von W_2^{in} und die direkte Summe der ersten beiden Farben liefern
```
dim(L₀∩L₁)=dim ker(Σ a_i z_i)=1.
```
Sei S der Träger des einzigen nichtnulligen Wortes in L₀∩L₁, s=|S|. Es ist eine echte Zweifarbenrelation: Ihr Gruppentupel ist nicht null, weil die neun g_i unabhängig sind (g=9). Sie hat h≠0 in Farbe 2.

Nach AG Lemma 2 entstehen in beiden Farben mindestens zwei Gruppen auf S. Die Einschränkungen auf die einzelnen Punktgruppen sind nichtnullige unabhängige Worte in L_c; folglich höchstens drei Gruppen in Farbe 0 und höchstens zwei in Farbe 1. AG Folgerung 3a schließt (2,2) aus. Somit exakt (3,2), s≥6. Alle drei Dimensionen von L₀ und beide von L₁ haben ihre Basis in den Gruppensummen auf S. Insbesondere gibt es keine dieser Gruppenrelationen mit Träger außerhalb S. AG Lemma 3(1),(2) erzwingt K₃,₂ mit mindestens einer Kante in jeder Zelle; die drei Punkte der großen Seite liegen außerhalb der Ebene der beiden Punkte auf der kleinen Seite. Mehrfachkanten sind zunächst erlaubt.

Dies benutzt weder die Sättigungsstarre (ihre κ-Voraussetzung fehlt) noch AGs Eckpunktlemma bei k=0.

### 2.2 Nur 31 Koeffizientenkerne

**Hergeleitet.** Nummeriere die s Kanten des Kerns zuerst, gruppiert nach seinen sechs Zellen, und die 9−s übrigen Inaktiven danach. Bis einem gemeinsamen GL(A) und freier Nummerierung der Gruppen dürfen die Punkte der Zweierseite (Farbe 1) als 1,2 und die der Dreierseite (Farbe 0) als 4,5,6 gewählt werden: der Stabilisator der beiden festgehaltenen Punkte wirkt durch die vier Translationen auf der äußeren affinen Ebene, folglich transitiv auf der fehlenden vierten Ecke. Die Farben werden nicht vertauscht. Für s=6,…,9 gibt es 1,6,21,56 positive Verteilungen der Multiplizitäten auf sechs Zellen. Die übrigen Kanten erhalten sämtliche 42 geordneten verschiedenen linken Punkte; keine Beschränkung auf unterschiedliche Orientierungen.

Die Gruppencodes L₀,L₁ sind jetzt explizit: die drei bzw. zwei disjunkten Inzidenzwörter der Knoten des Kerns. Sie haben den ganzen Kernträger S als gemeinsamen Summenvektor. Folglich hat L₀+L₁ Dimension vier. Da α:F₂⁹→M, e_i↦ν_i, diese Gruppencodes tötet und wegen ℰ(X₀)=A⊗M Rang vier besitzt, ist α bis GL(M) genau ein Quotient
```
F₂⁹/(L₀+L₁)  (Dimension 5) → F₂⁵/⟨v⟩, 0≠v∈F₂⁵.
```
Das sind genau 31 Geraden pro Kantenmuster; kein Skalartransporter muss geraten werden. Alle mit einem ν_i=0 fallen.

### 2.3 Roher Lift ist bis Scherung eindeutig

**Hergeleitet.** Im formalen Paarraum F₂¹⁸ mit Koordinaten abwechselnd x_i,y_i ist
```
L = (L₀,0)+(0,L₁) (Dimension 5)
```
der vollständige Kern der rohen rechten Summenabbildung: er liegt darin, und 18−j=5. Die Auswertungsabbildung E des Paarraums mit Spalten p_i⊗ν_i,q_i⊗ν_i muss Rang zwölf haben. Ihr Kern hat Dimension sechs und enthält L. Der zusätzliche rohe Kernelbit-Vektor f ist also auf ker E die einzige von null verschiedene Skalarform, deren Kern L ist. Erweitere sie auf F₂¹⁸ beliebig. Jede andere Erweiterung unterscheidet sich um eine Form auf dem Bild E, also nur um eine gemeinsame Scherung des rechten Raums in die wirkliche Kernrichtung. Kein Rohkernelbit wird als Null angenommen. Die gruppenweisen rechten Spannen, das T-Verhalten, reine Direktheit und der Produkttest sind invariant unter dieser Scherung.

Definiere D im Paarraum durch die Spalten (ν_i,0),(0,ν_i) in M². D tötet L. Da D auf X₀ über den Gruppentupelraum faktorisiert (J=span g_i), ist Rang(E,D)≤13; dies wird direkt geprüft. Eine Annahme T(ker E)=0 ist nicht erlaubt.

### 2.4 Vollständige lokale Aufzählung

**Nachgerechnet.** group9.cpp erzeugt sämtliche normalisierten Kanten- und Koeffizientenmodelle, berechnet den eindeutigen Rohlift, prüft die tatsächlichen drei Gruppenränge, die v_c, j, reine Direktheit, f₁, K4 und Lemma S auf den rechten Spannen der Koeffizientenschnitte. Der letzte Schnitt verwendet alle 65 nichttrivialen echten Teilräume von M. Für jeden wird der tatsächliche Rechtsspann der darin liegenden inaktiven Paare gebildet und die Summe der Gruppenintersektionen berechnet. Nur Schnitte der Dimension ≤11 werden nach Lemma S abgewiesen.

| s | Modelle nach ν≠0 vor E-Test | E-Rang ≠12 | lokale Restmodelle |
|---:|---:|---:|---:|
|6|1 852 200|1 707 048|145 152|
|7|254 016|233 280|20 736|
|8|20 664|19 416|1 248|
|9|1 292|1 244|48|
|Summe|2 128 172|1 960 988|167 184|

Bei den Modellen mit Rang E=12 fallen die nachfolgenden lokalen Filter in dieser Familie nicht mehr. Die lokale Aufzählung allein schließt den Zweig daher ausdrücklich nicht aus. Sie liefert genau die stärkere endliche Eingabe für den gemeinsamen Lift.

**Nachgerechnet.** Über sämtliche lokale Restmodelle und auch im unabhängigen Prüfer der Bahnen ist Rang(E,D)=13. Somit ist (E,T) auf X₀ injektiv. Insbesondere ist T auf dem Rohkernel nicht null.

**Hergeleitet:** Haben zwei lokale Modelle dieselben gruppenweisen Auswertungsräume V_{c,p}=ν(W_{c,p}^{in}), dann ist der rohe Gruppenraum bis auf eine rechte Isomorphie bereits bestimmt. Die Abbildung (E,T) identifiziert jede Gruppe mit
```
{ (p⊗ν, d_c⊗ν): ν∈V_{c,p} }, d=(1,2,3)
```
und X₀ mit dem gemeinsamen Spann dieser Bilder. Injektivität zeigt, dass dieselbe Anordnung der V_{c,p} die rohen Gruppen eindeutig bis Isomorphie bestimmt, selbst wenn andere neun Inaktive diese Gruppen erzeugen. Daher ist es für die nachfolgende Prüfung mit *allen* inaktiven Produktmöglichkeiten zulässig, nur die Bildgruppenanordnung zu klassifizieren.

**Nachgerechnet:** canon.cpp gruppiert die 167 184 Modelle zunächst über 144 760 verschiedene geordnete Bildgruppenanordnungen. Die jeweils in Farbe 2 vorkommende Koeffizientenrichtung mit mindestens vier Gruppen existiert in jedem dieser Modelle genau einmal; sie hat genau vier Punkte, die eine äußere affine Fano-Ebene bilden. Dies wird bei allen Modellen und den Bahnen nachgerechnet. Die gemeinsame Normierung von A und M hält diese Richtung als markierten Koeffizienten fest. Minimiert wird zuerst die 21-stellige Gruppendimensionsfolge unter GL(A). Für jede minimierende Punktkarte werden alle Koeffizientenbasen erzeugt, die mit der markierten Richtung beginnen und schrittweise aus der ersten noch nicht enthaltenen Gruppe erweitert werden. Diese Regel ist unter GL(M) invariant; an jedem Erweiterungsschritt sind alle möglichen neuen Basiswerte berücksichtigt. Lexikographisch minimale konkrete Gruppenspannlisten sind der Bahnschlüssel. Ergebnis **9 692 Bahnen**. Auch bei einer lediglich feineren Klassifikation wäre der Ausschluss sicher: identische Schlüssel sind konkrete Äquivalenzen, keine numerisch vermuteten Orbitgleichheiten.

## 3. Gemeinsamer Label-/Brent-Lift des ersten Zweigs

### 3.1 Bildgraphen und tatsächliche Labelbedingungen

**Übernommen/nachgerechnet.** Von den 69 H4T-Fix-U-Graphen sind 36 im asymmetrischen Neunerrand. Die geordneten Relationen, nativen Keilkoeffizienten, Schlüssel und Slotangaben werden aus der eigenen reproduzierten Zwischenrechnung `fixed-orbit0.in` und `fixed-orbit1.in` der H4T-Programme gelesen. Die IDs stimmen exakt mit dem festgeschriebenen Register `keptgraphs.jsonl` überein. Die Aufzählung der 909 unteren Graphen und der dortige Oberraumtest werden hier nicht als neue Ausschlüsse beansprucht.

Die neuen Vorbereiter berechnen die nativen affinen Keillösungsabschnitte wie H4T (mit dessen eigenen Funktionen solve, wd, sv). Alle in den 36 BR-Relationen vorkommenden Koeffizienten haben Werte in H=⟨1,2⟩. Die unteren Labelgraphen erzwingen in Farbe 2 vier reine Gruppen mit demselben Koeffizienten γ=3, jeweils genau auf einer äußeren Fano-Ebene. Deshalb muss γ in einem der lokalen Modelle gerade auf seine eindeutig markierte Richtung abgebildet werden. Es bleiben für jeden Graphen die 24 gemeinsamen Punktabbildungen, welche die verlangte affine Ebene auf die tatsächliche schicken. Die übrige Koeffizienteneichung ist frei und für diese H-Relationen irrelevant: die ganze M-Karte wird gemeinsam, nicht farbweise, umbenannt.

**Hergeleitet.** Der einzige fehlende Slot ist in Farbe 2 am Punkt R=Bild(4). Schreibe das Modell X=X₀+⟨e_η⟩, wobei ℰ(e_η)=R⊗η. Der tatsächliche Slot hat die Form e_η+R⊗m, m∈M, bis auf ein Rohkernelbit. Dieses eine Bit darf durch Wahl des zusätzlichen rechten Basiswerts e_η auf null gesetzt werden; die Scherung fixiert X₀ punktweise. Alle aktiven und nativen Kernelbits bleiben frei. Damit ist die Suche über m eine vollständige Slotwahl. Auf der H-Ebene gilt die Abbildung 1↦η, 2↦η+γ, 3↦γ. Jeder native Keillösungsraum ist der berechnete feste H-Lift plus eine ausgerichtete M-Richtung am Paketpunkt und ein Rohkernelbit. Für jeden aktiven Schlüssel ergibt KV entsprechend die feste H-Scherung plus den gemeinsamen freien M-Koeffizienten und zwei Rohkernelbits; die Auswahl der η-Komponente ist eindeutig (H4T §3.1). Diese Bedingungen werden vor der Prüfung des Labelsystems überprüft.

**Nachgerechnet.** labelkeys.cpp setzt zunächst an der Bildlage des Gruppenmodells an. Jede Gleichung (L) wird modulo des genau vorliegenden B_c-Bildspanns geschrieben. Wenn die bekannte η-Komponente nicht null ist, kann nur der eine Slot sie tragen; der M-Anteil des Slotvektors geht dann linear in dieselbe Gleichung ein. Die Variablen sind die sechs nativen M-Korrekturen und die vier Slotbits; je aktiver Schlüssel kommen vier eigene Koeffizientenbits hinzu. Das System enthält die unteren BR-Gleichungen und alle eigentlichen aktiven Labelgleichungen. Die vier aktiven Bits werden jeweils exakt eliminiert; sämtliche verbleibenden Gleichungen in den gemeinsamen nativen/Slotvariablen werden beibehalten. Es wird nicht je Farbe unabhängig ein passender Transporter gesammelt.

Nach allen 9 692 Bahnen haben nur Graphen **441 und 705** überhaupt einen passenden Bildlift. Die anderen 34 haben für *keine* dieser Bahnen einen. Die beiden restlichen Graphen haben für jede der 9 692 Bahnen noch einen Bildlift. Sie liegen unter den Vertretern 5 und 8 des Maskenvertreters 215; das ist kein Ausschluss des ganzen Neunerrands aus dem Bildtest.

### 3.2 Rohes lineares System statt weiterer Transporterkarten

**Hergeleitet.** Für die beiden Graphen wird unmittelbar auf dem rohen Gruppenmodell gerechnet. Rechter Raum 14 Bit, damit vier tatsächliche Produktblöcke von je 42 Bit. Die linearen Variablen sind jetzt:

- sechs native M-Richtungen und sechs native Kernbits (30 Bits);
- vier Slotskalare in M (wie oben ein gemeinsamer Slot);
- acht aktive Koeffizienten in M und je zwei rohe Kernbits (48 Bits).

Insgesamt 82 Variablen. Für jeden Schlüssel alle drei Gleichungen (L) in A⊗X, modulo der rohen B_c. Ein vorhandener η-Anteil muss vom wirklichen Slot stammen und wird mit demselben Slotvektor entfernt. Die η-Bits und sämtliche linken Faktoren sind fest. Die rohen BR-Kernelbedingungen werden in diesem letzten Schritt großzügig weggelassen; sie zusätzlich zu fordern könnte nur Lösungen entfernen. Der vorangehende Bildtest ist für sich notwendige Bedingung, und für den folgenden Ausschluss reicht der gelockerte gemeinsame *rohe* Schlüssel- und Nativlift. Insbesondere wird nicht behauptet, zwei getrennte native Lifts (Bild und roh) seien ein echter Lift.

Für jeden festen Gruppenraum erzeuge den **maximalen Inaktivproduktspann**: beide Paarglieder für sämtliche beobachteten reinen Gruppengeneratoren, und dazu die Produkte aller überhaupt möglichen inaktiven Paare mit x∈W_{0,p}, y∈W_{1,q}, x+y∈W_{2,p+q}, gemeinsamem Auswertungskoeffizienten, p≠q, nichtnulligen verschiedenen Rechten. Dieser Spann enthält die neun tatsächlichen Inaktiven jeder Ausführung des Gruppenmodells. Er ist invariant unter den genannten Isomorphien der Gruppenräume. Das ist eine explizite Obermenge, keine willkürliche Wahl weiterer Inaktiver.

**Nachgerechnet:** Für alle 9 692 Bahnen hat dieser maximal zulässige Kreuzspann modulo der 22 reinen Pfade sogar genau Rang neun: 7512 Bahnen haben neun mögliche inaktive Paare, 2004 zehn, 170 elf und sechs zwölf; jeweils Rang neun. Die unabhängige Rechnung in controls.py kontrolliert dies aus den rohen Gruppenvektoren ohne den Brent-Liftsolver. Der zugehörige gesamte Produktspann hat im untersuchten Zweig Rang 53 (44 reine Produkte plus neun weitere). Zur logischen Sicherheit des Ausschlusses würde auch ein größerer Oberraum genügen.

### 3.3 Brent-Oberraum aus einer *gemeinsamen* affinen Lösungsmenge

**Hergeleitet.** Löse das gemeinsame lineare System in den 82 Bits durch eine Darstellung a₀+K. Jeder der acht aktiven und der sechs nativen Faktoren hat festen linken Anteil, sein Produkt ist linear im rechten Anteil; auch die zwei Slotprodukte sind affine lineare Funktionen der 82 Bits. Für einen festen Produktplatz b_j gilt für a∈a₀+K:
```
b_j(a) ∈ span( b_j(a₀), b_j(a₀+k)-b_j(a₀) : k in Basis(K) ).
```
Daher enthält der Spann aller solcher Basisprodukte und Variationen, zuzüglich des maximalen Inaktivspanns aus §3.2, den Produktspann jeder tatsächlichen Zerlegung. Es ist erlaubt, hier alle Variationen hinzuzunehmen, weil ausschließlich ein negativer Ausgang als Ausschluss benutzt wird. Eine einzige Brent-Zielrichtung τ(v) außerhalb dieses Oberspanns schließt die ganze affinen Lösungsmenge aus. Keine Zufallsauswertung, kein Knotenlimit, keine Suche nach einem Verfahren.

**Nachgerechnet.** brentlift.cpp untersucht für die zwei nach §3.1 verbliebenen Graphen, für jede der 9 692 Bahnen, alle kompatiblen Punktkarten. Insgesamt 38 768 nichtleere rohe affine Lösungsräume. Der maximale Brent-Spann besteht bei **keinem** davon. Die folgende Tafel zählt die Zahl der einzelnen Standardzielvektoren (von 42), die nicht im maximalen Spann liegen; das ist keine Dimensionsangabe des Zielquotienten.

| nicht enthaltene Standardziele | affine Räume |
|---:|---:|
|8|1 212|
|9|4 928|
|10|2 676|
|11|1 560|
|12|8 636|
|13|13 304|
|14|432|
|15|632|
|16|1 808|
|17|3 580|
|Summe|38 768|

Damit fallen auch 441 und 705, also **sämtliche 36 unteren Graphen und 36 ursprünglichen Neuner-Auswahlzweige** der asymmetrischen Farbverteilung. Kein Ausschluss aus einem Suchlimit. Der Schritt hängt am übernommenen H4T-Rahmen und an (IH₁₄), nicht an R₂(14).

**Gegenprobe (nachgerechnet):** Eine unabhängige Python-Implementierung verwendet bei Graph 441 die Punktabbildung (1,2,4)↦(3,1,7), γ=1 im kanonischen Modell. Sie bildet die gesamte affine Residuenabbildung aus den tatsächlichen Gruppenspannen durch Einheitsvektorauswertungen, eliminiert deren **Spalten** statt der C++-Zeilensysteme und baut die 168-Bit-Produkte als Python-Integer. Ergebnis: zehn freie Bits, Inaktivoberspannrang 53, Gesamtoberspannrang 68, acht Standardziele fehlen. Dieselben vier Zahlen liefert C++. Zusätzlich prüft die unabhängige Routine alle 9 692 rohen Gruppenmodelle einschließlich Direktrang, K4, f₁ und Rang(E,D). Beim bewusst falschen Test Rang(E,D)=12 (T(ker E)=0) wird die Verletzung erkannt; siehe §6.

## 4. Ansatz 2: gemeinsamer Gruppencode für die übrigen Neuner, Achter und Siebener

### 4.1 Allgemeine Codegleichungen

**Hergeleitet.** In allen verbliebenen Slotprofilen ist κ=g. Unter den Inaktiven gibt es also keine Gruppentupelrelation. Sei b_c=β_c−s_c der Inaktiv-Gruppenrang pro Farbe, s_c Slotzahl. Der tatsächliche rohe Gruppenrelationscode L_c⊆F₂^κ hat Dimension κ−b_c. Der gemeinsame Koeffizientenkern K=ker α hat Dimension κ−4: α muss Rang vier besitzen, da j≥12, dim ker ℰ=1 und andernfalls der ganze Inaktivrechtsspann Dimension höchstens 3·3+1=10 hätte. Es gilt L_c⊆K.

Im formalen Paarraum F₂^{2κ} setze
```
L=(L₀,0)+(0,L₁)+diag L₂.
```
Die drei Summanden haben gemeinsam keinen nichttrivialen Dreifachschnitt in den Paarrelationen: andernfalls wären die entsprechenden g_i abhängig. Daher dim L=3κ−b. Der ganze rohe rechte Relationsraum R_hat enthält L und hat Dimension 2κ−j. Somit
```
dim R_hat/L = t−κ.
```
Dies ist der richtige zusätzliche Preis bei den Achter-/Siebenerfällen mit t>g; man darf nicht so tun, als sei L schon der vollständige Kern. Für jedes S⊆{1,…,κ} seien l_c(S)=dim der auf S getragenen Worte von L_c und l(S)=dim der Paarworte von L mit beiden Trägern in S. Dann
```
b_S = 3|S| − Σ l_c(S),
2|S|−l(S)−(t−κ) ≤ j_S ≤ 2|S|−l(S).
```
Hier ist j_S der rechte Spann der betreffenden Paare. Falls die obere Schranke ≤11, liefert Lemma S mit Punktdirektheit
```
2l(S)−Σ l_c(S) ≤ |S|−1.
```
Für einen Koeffizientenschnitt S mit d=dim span(ν_i:i∈S) muss zudem
```
2|S|−l(S)−(t−κ) ≤ 3d+1.
```
Auch allgemein ist bei d≤3 die Zahl der Inaktiven in einem solchen Schnitt höchstens 3d: j_S≤3d+1≤10; die g_i auf S sind unabhängig, also b_S−j_S≥|S|, und Lemma S gibt b_S≤2j_S−1. Weiter muss außerhalb eines Koeffizientenschnitts mindestens j−1−3d Rang erzeugbar sein (ℰ(X_in) hat Dimension ≥j−1), wozu jedes weitere Ω höchstens zwei Dimensionen beiträgt. Verwendet wird der entsprechende notwendige Schnittfilter über alle Koeffizientenräume.

**Hergeleitet (zusätzliche Transporterpräzisierung).** Bei t=g faktorisiert D_col auf X_in, auch wenn g<9 und der globale Fehlerraum noch nicht verschwindet: D_col tötet den von den g_i erzeugten ganzen Kern des Inaktivsummenraums. Bezeichne diese Abbildung T_in. Haben zwei Inaktive denselben Koeffizienten ν, so treffen sich ihre linken Fano-Geraden in einem Punkt p. Liegt p in derselben Farbe, teilen sie bereits eine Gruppe. Liegt p in verschiedenen Farben c,d, dann sind die beiden rohen Rechte verschieden (f₁), haben aber dieselbe Auswertung p⊗ν. Ihre Differenz ist folglich der einzige Nichtnullvektor e des Rohkerns, und
```
T_in(e)=(d_c+d_d)⊗ν.
```
Damit teilen bei T_in(e)=0 oder bei Koeffizientenrang zwei von T_in(e) zwei Inaktive mit gleichem ν tatsächlich eine Gruppe; im Rang-eins-Fall kann genau die von diesem Tensor bezeichnete Koeffizientenrichtung eine Ausnahme bilden. Für einen unbekannten globalen Fehlerraum muss die Gleichung modulo diesem Fehlerraum gelesen werden. Dies ersetzt die für k=1 unzulässige wörtliche Verwendung der k=0-Folgerung aus OG Teil 2. Die harte k=0-Version wird in den folgenden Filtern nicht benutzt.

### 4.2 Minimalworte, erzwungene Gruppenträger und K4

**Hergeleitet.** Jedes inklusionsminimale Nichtnullwort eines L_c muss in *einer* Punktgruppe liegen: andernfalls könnten seine Gruppenteilworte getrennt als Relationen gewählt werden. Jeder Codevektor ist Summe disjunkter minimaler Worte (induktiv ein minimales Teilwort entfernen). Damit erzwingen alle Minimalworte Gleichheiten zwischen den Punktetiketten. Diese Äquivalenzblöcke können weiter zusammengefasst werden: Sind zwei Indizes in zwei Farben gleich etikettiert, dann auch in der dritten, weil p+q=r. Wiederhole bis zum Fixpunkt.

Kein Nichtnullwort eines L_c darf vollständig in einem erzwungenen Block einer anderen Farbe liegen. Andernfalls wäre die zugehörige Summe von Kreuzklassen nach K4 null: der gemeinsame linke Punkt der anderen Farbe lässt sich ausklammern, und die Summe der Rechte der ersten Farbe verschwindet gruppenweise. Derselbe Schluss gilt, wenn die zwei Farben nicht 0 und 1 sind, wegen der Farbsymmetrie der Kreuzklasse. Zudem gilt
```
dim(L_c∩L_d) ≤ β_e−w_e (e die übrige Farbe),
L₀∩L₁∩L₂=0:
```
ein gemeinsames Wort gibt eine echte Zweifarbenrelation im Kern der übrigen Farbe; die Abbildung ist wegen g=κ injektiv. Für die einzelnen beobachteten Farbspannen ist b_e−v_e≤β_e−w_e, weil ein fehlender Slot den Rechtsspann um höchstens eins erhöht. Im Neuner β=w sind deshalb die Paarintersektionen null.

**Hergeleitet (Korrektur, die bei Rohlift k=1 wichtig ist).** Für jeden erzwungenen Block S einer Farbe kann die Zahl der reinen Koeffizientenrelationen |S|−d_S die Zahl der darin getragenen rohen Codeworte l_c(S) um höchstens eins übertreffen. Insgesamt ist diese Differenz über alle erzwungenen Blöcke und Farben höchstens eins. Grund: ein überschüssiges Koeffizientenwort bildet die rohe Summe e. In verschiedenen tatsächlichen Gruppen würde dies f₁ verletzen. Lägen zwei solche Worte in unterschiedlichen erzwungenen Blöcken derselben wirklichen Gruppe, wäre ihre Summe ein Wort von L_c. Jede Einschränkung eines L_c-Wortes auf einen erzwungenen Block liegt aber wieder in L_c (Minimalwortzerlegung); damit müssten beide Einzelworte bereits rohe Gruppenrelationen sein, Widerspruch. Das Argument rechtfertigt den Preis auch dann, wenn noch nicht alle wirklichen Gruppen etikettiert sind.

### 4.3 Endliche Koeffizienten- und Codeaufzählung

**Nachgerechnet.** coeff.cpp enumeriert die Koeffizientenmultimengen bis GL₄ und freie Nummerierung: zuerst die vier unabhängigen Koeffizienten 1,2,4,8, dann alle Multimengen der weiteren κ−4 Nichtnullwerte. Weil jeder tatsächliche Koeffizientensatz Rang vier hat, repräsentiert dies alle. Alle 20 160 invertiblen linearen Abbildungen von M werden zur Bahnbildung verwendet (gleichzeitig auf alle Koeffizienten). Ausgang: 134 bzw. 63 bzw. 27 Multimengen für κ=9,8,7. Die Kernel werden aus den tatsächlichen ν_i per binärer Summation berechnet; die L_c werden als sämtliche Teilräume der jeweils geforderten Dimensionen von K aufgezählt. Es sind **keine** geschätzten Mindestgewichte.

Im Neuner β=w=(7,7,9) gilt b=(7,7,8), die Dimensionen der L_c sind (2,2,1). codefilter.cpp enumeriert diese zunächst bis Tausch der beiden gleichgroßen ersten Farben für die rein lokalen Filter. Von 134 Koeffizientenmustern überstehen 88 die Koeffizientenschnitte und besitzen mindestens eine zulässige Codewahl. Es gibt 219 358 solche ungeordneten Codewahlen (438 716 geordnet); die vierdimensionale Paarrelationseichung ist nicht mehr frei. Die weiteren Codefilter sind exakt bis zu ihrer beschriebenen notwendigen Bedingung. Bei den Lemma-S-Schnitten genügt es, die Vereinigungen der Träger von Paarcodeworten zu prüfen: wenn ein größerer S eine Verletzung liefert, hat der kleinste Träger aller auf S getragenen Paarrelationen die gleichen l und l_c, aber keine größere Breite. Die Verletzung wird durch Verkleinern nur stärker. Koeffizientenschnitte werden auf je maximaler Indexmenge mit dem betreffenden Koeffizientenspann geprüft; für jeden kleineren Teil gilt die monotone obere Breitenbedingung ebenfalls.

Die Orientierung der Gruppen in A ist damit **nicht** bestimmt. Insbesondere ist eine zulässige Codewahl kein lokales geliftetes Tensorverfahren. Das zusätzliche Werkzeug im nächsten Abschnitt koppelt die Orientierung der kleinen Koeffizientenschnitte.

### 4.4 Achter und Siebener, Fehlerraum nicht auf null gesetzt

**Nachgerechnet.** smallprep.py erzeugt die 15 verschiedenen Profiltypen aus den tatsächlichen H4T-Slotmultimengen, einschließlich des expandierten Siebenerrands (nicht nur den expliziten Mustern). codesmall.cpp benutzt die gerade hergeleiteten Paarraumgrenzen mit dem jeweiligen t−κ. Für t>g wird keine vollständige Transporterkarte behauptet. Ergebnis, Zahl der Koeffizientenmuster und Codewahlen unter diesen Filtern:

| κ, j, t | b_c | β−w | Koeffizientenmuster nachher | Codewahlen pro angegebenem Farbtyp |
|---|---|---|---:|---:|
|7,12,7|(5,7,7) und Farbpermutationen|0|23/27|137|
|7,12,7|(6,6,7) und Farbpermutationen|0|23/27|552|
|7,13,7|(6,7,7) und Farbpermutationen|0|13/27|66|
|7,13,8|(7,7,7)|0|13/27|13|
|8,13,8|(6,7,8)|(0,0,1)|40/63|4 191|
|8,13,8|(6,7,8), (7,6,8)|0|40/63|4 191|
|8,13,8|(7,7,7)|0|40/63|16 932|
|8,13,9|(7,7,8)|0|40/63|3 606|

Alle 15 tatsächlichen Typen haben einen nichtleeren abstrakten Rest. Der Prüfer zeichnet sie separat auf; die Zusammenfassung in der Tafel vertauscht für konkrete Schlüssel keine Farben. Für t>κ sind nur die abgeleiteten notwendigen Schranken an R_hat getestet. Es fehlt die tatsächliche Wahl des ein- bzw. zweidimensionalen zusätzlichen Paarrelationenraums, die gemeinsame Orientierung und der rohe Label-/Brent-Lift mit dem Fehlerraum D_col(J). Keiner der 44 Achter- oder vier Siebenerzweige wird hier gestrichen.

## 5. Ansatz 3: kleiner Transporterquotient für die verbliebenen Neuner

### 5.1 Eine geeignete Koeffizientenform existiert

**Hergeleitet.** Für κ=9 faktorisiert D_col über X ohne Fehlerraum, also T:X→F₂²⊗N wie in H4T §4.1. Die ν_i spannen M. Es gilt: eine Nichtnullform φ auf M mit φ(γ)=0 und Gewicht |{i:φ(ν_i)=1}|≤4 existiert. Denn die Auswertungsworte der Formen in ann(γ) bilden einen binären [9,3]-Code (α ist surjektiv). Hätte er Mindestgewicht ≥5, wäre nach Griesmer 9≥5+3+2=10, unmöglich. Erweitere φ auf N durch φ(η)=0. Insbesondere tötet φ die ganze Keilebene H. Für diese Form betrachte den wirklichen rechten Quotienten
```
x ↦ ( (id_A⊗φ)ℰ(x), (id_{F₂²}⊗φ)T(x), η_X(x) )
       ∈ F₂³⊕F₂²⊕F₂.
```
Sei Z sein Bild. Auf X₀ wird Z_0 genau durch die sichtbaren Inaktiven erzeugt (X_in=X₀). Eine solche Inaktive hat die beiden projizierten Rechten (p_i,1,0) und (q_i,2,0), in Kurznotation (A-Punkt, zweibitige Farbe, η-Bit), ihr drittes Recht ist (p_i+q_i,3,0). Die unsichtbaren Inaktiven verschwinden. Doppelte sichtbare Orientierungen liefern dieselben Produkte und Gruppenspannen; es genügt die Menge verschiedener Orientierungen. Die A-Projektion von Z_0 ist surjektiv, also sind mindestens zwei verschiedene Orientierungen nötig. Die einzige zusätzliche Slotrichtung hat die Form (4a,3a,1), a∈F₂, beide Werte müssen geprüft werden. Der Raum Z=Z_0+Slot hat Dimension 4,…,6.

Weil φ(H)=0, haben die beiden Eφ-Rechte jeder aktiven Ω die Form p_i u_i, q_i u_i mit gemeinsamem Skalar u_i. Dazu kommen je zwei freie Tφ-Bits und die feststehenden η-Bits aus dem H4T-Quotientenregister. Die nativen Eφ-Rechte sind ausgerichtet am jeweiligen Paketpunkt P bzw. Q, mit ebenso freien zwei Tφ-Bits und den feststehenden η-Bits. Jeder so definierte Wert muss in genau demselben Z liegen. Gleichung (L) ist im projizierten Weg eine lineare Gruppenbedingung in diesen tatsächlichen Skalarwerten, nicht ein freier farbweiser Aufspann. Der Quotient erbt sämtliche Brent-Zielvektoren τ(A⊗Z) und einen Produktspannrang ≥5 dim Z ((IH₁₄), da dim Z≤6).

### 5.2 Exakter kleiner Quotiententest

**Nachgerechnet.** scalareg.cpp zählt alle Teilmengen von zwei, drei oder vier verschiedenen Orientierungen aus den 42 Paaren; solche mit zu kleiner A-Projektion werden verworfen. Für jede der 123 921 verbleibenden Mengen prüft es beide Slotwerte und alle 32 Neunervertreter (mit ihren tatsächlichen η-Tupeln und Schlüsseln). Die projizierten nativen und aktiven Variablen bilden ein lineares System, dessen gemeinsame affine Lösungsmenge exakt aufgestellt wird. Zunächst Brent-Maximalspann, dann bei positivem Oberraumtest **sämtliche** affine Lösungen mit dem tatsächlichen Produktspann und der IH-Schranke. Es gibt keine Suchgrenze in diesem kleinen Quotienten. Für jeden Vertreter überleben einige Mengen; die Zahl der tatsächlich positiven projizierten Fälle liegt bei den verbleibenden 23 Vertretern je nach Schlüsselmenge zwischen 14 256 und 14 290 (von je 247 842 getesteten Fällen, beide Slots). Die Gesamtdatei scalarrest.txt enthält 18 042 Zeilen (vereinigtes Vertreterbitmaskenregister). Diese positiven Modelle sind ausschließlich projizierte Produktmodelle und kein 69er.

Ein konkreter Zusatz: Beim Gewicht zwei existieren positive Modelle nur in einigen der bereits durch §3 ausgeschlossenen asymmetrischen Zweige (Bitmaske 432 in der ursprünglichen Reihenfolge der 32 Neunervertreter). Für die verbleibenden Neuner muss folglich jedes Nichtnullwort des drei-dimensionalen Koeffizientencodes ann(γ) Mindestgewicht mindestens drei besitzen. Zwei sichtbare Inaktive reichen dort nicht.

### 5.3 Kopplung an den Gruppencode

**Hergeleitet und nachgerechnet.** Für jede überlebende Koeffizientenmultimenge, jede geordnete Codewahl und jede der 15 möglichen Nichtnullrichtungen γ werden *alle* Formen φ∈ann(γ) mit Gewicht höchstens vier betrachtet. Jede muss eine positive sichtbare Orientierungsmultimenge aus §5.2 erlauben. Ihre tatsächliche Menge kann kleiner sein als ihr Gewicht: bei Wiederholungen einer sichtbaren Orientierung werden alle surjektiven Zuordnungen von den bis zu vier sichtbaren Indexplätzen auf die betreffende Orientierungsmenge geprüft. Daraus erhält man die exakten Gleichheitsmuster auf diesen Indexplätzen in den drei Farben. Diese werden gegen die zuvor aus den Minimalworten und aus der Zweifarbenfortpflanzung erzwungenen Gruppengleichheiten gehalten. Keine getrennte Wahl der Farbe pro Schnitt. Für die drei Farben bleiben die L_c fest. Die gemeinsame Wahl *der tatsächlichen linken Etiketten* über verschiedene Schnitte wird dabei noch nicht erzwungen; es ist ein sicherer notwendiger Kopplungsfilter, kein Volltest des Rohsystems. Beide Reihenfolgen L₀,L₁ werden wegen der festliegenden aktiven Schlüssel im Kopplungstest **geordnet** behandelt.

Nach dieser Rechnung (forcedprep.py, codecouple.cpp) sind es bei jedem der 23 verbliebenen Neunervertreter:
```
Koeffizientenmultimengen: 134 → 88 → 79.
Geordnete Codewahlen (L₀,L₁,L₂): 438 716 → 354 034.
Noch zulässige Code-Gamma-Wahlen: 1 908 220.
```
Die Restliste ist als Algorithmus plus konkrete kleine Orientierungsregister und vollständige Zählreferenz beigelegt. Es werden nicht mehrere Millionen Wahlzeilen vorgetäuscht: die Generatoren sind exakt, Ausgabe enthält je Koeffiziententyp die lokalen Anzahlen sowie einen Codezeugen und die gemeinsame Vertreterbilanz. Eine überlebende Wahl ist noch kein lokal vollständig geliftetes Modell.

## 6. Endregister, Abbruch und Prüfer

**Nachgerechnet.** Der Rest ist genau:

| Masken (je) | β | κ₀=7 | κ₀=8 | κ₀=9 |
|---|---|---:|---:|---:|
|215,241,265,286|(6,7,10)|0|1|0|
|656,689,727,757|(7,7,9)|1|10|43|
|Summe||4|44|172|

Damit 8 Masken, **220 Auswahlzweige**, 33 untere Rohgraphen (23 Neuner, neun Achter, ein Siebener) und 1 075 konkrete qregister-Einträge. `rest-branches.jsonl`, `rest-keptgraphs.jsonl`, `rest-qregister.jsonl` im Referenzteil sind die tatsächlichen verengten Register. Kein Ausschluss aus LIMIT; für den asymmetrischen Neunerrand ist die Enumeration erschöpft. Die acht Masken fallen als Ganzes noch nicht. Insbesondere bleiben bei den ersten vier Masken die zwei-Slot-Achterformen.

**Hergeleitet:** Die nächste Hängestelle ist unterschiedlich:
- Bei den 172 Neunerzweigen β=w muss man die nun endlich benannten Codekerne und die kleinen sichtbaren Fano-Orientierungsmengen über **alle** Koeffizientenformen auf dieselben neun gelabelten Orientierungen kleben. Erst dann liegt ein vollständiges Gruppenmodell für den Brent-Lift aus §3 vor. Der abstrakte Codefilter und die quotientierten Brent-Tests sind nicht hinreichend.
- Für g=t=8 bzw. 7 ist T_in auf X_in exakt; man kann den §5-Quotienten in diesem Raum wiederverwenden, muss aber die zusätzlichen Slots und die globalen Fehlerwerte gemeinsam heben. Bei t>g kommt zusätzlich der tatsächliche Paarrelationenraum R_hat/L der Dimension eins bzw. zwei hinzu. Die Bilanz in §4 respektiert diesen Kanal; die genaue Rekonstruktion ist nicht ausgeführt.
- Die bisher stärkste neue Abkürzung ist die vollständige Reduktion der asymmetrischen Zweifarbenrelation auf K₃,₂ und einen fünfdimensionalen Quotienten. Sie vermeidet die 69 LIMIT der Vorgängerrechnung im gesamten zugehörigen Neunerrand. Weitere gleichartige skalare Transporteraufzählungen habe ich nicht unternommen.

**Nachgerechnet:** Der ZIP-Prüfer enthält eigene Programme, eigene abgeleitete Register und Prüfsummen der gelesenen Repo-Dateien; keine fremden Berichte und kein CLAUDE.md. Der POSIX-Lauf erzeugt sämtliche lokalen Modelle des ersten Zweigs neu, vergleicht deren SHA256, reproduziert die 9 692 Bahnen und alle Prüfresultate, führt die unabhängige Python-Gegenrechnung und die absichtlich falsche T-Kernbedingung aus, erzeugt die Koeffizienten-/Codefilter sowie sämtliche kleinen Skalarquotienten und vergleicht die Restdateien. C++17 und Python 3 mit Standardbibliothek; kein externes Optimierungs- oder SAT-Paket. Die Rechenläufe verwenden einen Kern, also höchstens die verlangten zwei. Keine Lean-Ausführung, keine Repo-Änderung.

**Laufvermerk:** Der vollständige Replay mit PYTHONSAFEPATH=1 sh run.sh endete mit Rückgabecode 0. Realzeit 381,268 s (6 min 21 s), CPU-Zeit 380,879 s. Alle Referenzen identisch; der letzte Ausgabesatz lautet „Referenzvergleich: identisch“.
