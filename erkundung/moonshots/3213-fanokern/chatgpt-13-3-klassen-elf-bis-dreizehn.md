Außerhalb der Stufen, ungeprüft, kein Status.

# 13.3, π′ = 4: Klassen 11–13 – zwei Rechtsrelationen und der gesättigte Zweierschnitt

OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert)

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Zwei label-direkte Farben erzwingen höchstens sechs verschiedene aktive Schlüssel, auch wenn die dritte Farbe zwei Rechtsrelationen und t=0 hat. | hergeleitet, nachgerechnet | die hier betrachteten Farben mit β=w, und label-direkte Farbe (7,6), t=2 |
| **Klassen 11 und 12 sind leer.** | hergeleitet aus den genannten Eingängen, nachgerechnet | alle 172 bzw. 458 Signaturen, alle Zeilen und Farbreihenfolgen |
| Bei Klasse 13 bleibt nur (t₆,t₇,t₈)=(2,1,0) mit verschiedenen Paketpunkten. Die 8erfarbe hat einen einzigen gemeinsamen äußeren Paketträger U; die Keilabbildung ist ein skalares Vielfaches von (P₁∧U,P₂∧U). | hergeleitet, nachgerechnet | Klasse 13, unabhängig von κ₀,j |
| Es bleiben 20 gemeinsame Label-/Normalenmodelle mit je neun Schlüsseln. Bei κ₀=7 bleiben 12, bei κ₀=8,j=13 ebenfalls 12, bei κ₀=8,j=12 bleiben 20. | nachgerechnet | tatsächliche Schlüsselteilmengen, beide Querkanäle, gemeinsame Quotienten und Kontraktion |
| Jeder dieser Reste enthält einen rechten Zweiraum S mit dim(V∩(A⊗S)³)=3. Das Bild nach Abtrennen von S hat Breite elf und Produktrang 55, mit vollständig getrennten Farbkanälen der Dimensionen (8,7,7). | hergeleitet | alle restlichen Modelle von Klasse 13 |
| Insgesamt entfallen 918 Signaturen, zwei ganze Zeilen; Klasse 13 behält 74 Signaturen in 20 Zeilen. | nachgerechnet | Eingangsregister aus Klasse 14; keine Rechnung an anderen Klassen |

**Grenze:** Klasse 13 ist damit nicht ganz leer. Die verbleibende Schwierigkeit ist eine gemeinsame rechte Realisierung der in §5 beschriebenen normalisierten Modelle, insbesondere das Heben des gesättigten Zweierschnitts. Kein 64er gefunden. Alle reduzierte Modelle, ihre tatsächlichen Schlüsselteilmengen und ihre Zuordnung zu jeder verbleibenden Registersignatur stehen vollständig in der ZIP-Datei.

## 0. Eingänge und Gegenstand

**Übernommen.** `auftrag-chatgpt-13-3-klassen-elf-bis-dreizehn.md` auf main, Blob de624df32d9afb0668d5e8dbfaff98d375aed114, vollständig gelesen. Alle relativen Berichtspfade im Folgenden beginnen unter `erkundung/moonshots/3213-fanokern/`.

- `fable-13-3-rest.md` §§0–3, §5.2, und `gegenlesung-fable-13-3-rest.md`, Teil 1, besonders Klassenraum (Satz 1), Farbspannsatz (Satz 2), Hilfssatz K und (R2).
- `chatgpt-13-3-klasse-siebensiebensieben.md` §§1–5, Blob 466e6d5e488aeb08d5252494178e18ac7d574f4c; dessen Einrelationslemma sowie die Rangtests bei t=1 werden hier auf die passenden Breiten übertragen.
- `chatgpt-13-3-pi-vier.md` §§1–3, `gegenlesung-13-3-pi-vier-werkzeuge.md` §§0–2: Paketnormalform, Außengeradensatz, Querbedarf und κ₀≤8. `chatgpt-13-3-pi-vier-theta-zwei.md` §§1–4, 6 und Gegenlesung der Werkzeuge: gemeinsame Keilabbildung, gemeinsamer Normalenpunkt, Ausschluss des Binärzweigs bei max β_c≤8 und Kontraktion. Der Hasse-Ersatz wird nicht benötigt.
- `chatgpt-13-3-pi-vier-rest.md` §2 zum gemeinsamen Querquotienten.
- Lemma S aus `erkundung/a10-a12/fable-beweisarchitektur.md` §3, Rangliste im m13-Bericht, in der für diesen Abschnitt verwendeten Form f₂≤3; die Untergrenze R_F₂(⟨3,2,11⟩)≥55 aus den in `chatgpt-13-3-pi-vier.md` §1 genannten Ausschlüssen von A₁₁ und E₁₁. Für den gesättigten Schnitt in §6 wird nur dieser Eingang übernommen, keine neue Untersuchung von m=11.

A=F₂³, X=F₂¹³, E=A⊗X, T=F₂². Die 48 Y liefern 21 Paare und zwei Dreierpakete; 16 Ω liefern die übrigen Ausgabeklassen. Bei θ=2 hat jede Farbhülle D_c Basis aus β_c einfachen reinen Tensoren plus P_i⊗r_{ic}, i=1,2. Der reine Rechtsspann W_c hat Dimension w_c≤β_c, die erweiterte Breite ist ŵ_c=w_c+t_c. (Im Auftrag steht einmal β_c<w_c; tatsächlich ist hier der neue Fall β_c>w_c gemeint, konkret (7,6).) Die Paketrechte modulo W_c spannen t_c Dimensionen. Die Kernelabels sind B_c, erhalten bleibt λ_c:D_c→T surjektiv. Fables E_Y=B^E⊕S_Paket hat Dimension 23; die korrigierten Ausgabeklassen der 16 Ω bilden eine Basis von E/E_Y.

Die maximal inaktive Rang-eins-Basiswahl hat κ₀≤8, also mindestens acht aktive Ω mit verschiedenen Schlüsseln (p,q,a,b) aus 42 geordneten unabhängigen Fano-Paaren p,q und 15 Nichtnull-Labelpaaren a,b. Es gilt ℓ=(p,q,p+q) und t=(a,b,a+b). Eine Nichtnullklasse eines einfachen Farbtensors am Punkt P mit Label t erfüllt P∧σ(t)=0, aus der gemeinsamen Keilabbildung auf **ganz D_c**, nicht nur auf den ausgewählten Produkten.

**Farbreihenfolge.** Die simultane GL₂(F₂)-Veränderung der inneren Koordinaten auf beiden Faktoren (kontragrediente Anpassung der inneren Multiplikation) permutiert die drei Farben beliebig. In der binären Pfad-/Kreuzblockform entspricht dies derselben Permutation der drei linken und rechten Werte, erhält das Ausgabekernproblem und ist invertierbar. Wir führen die Modellrechnung in der Reihenfolge der Klassenbezeichnungen durch, bei Klasse 13 also (6,7,8). Für jeden überlebenden **geordneten** Registereintrag speichert der Prüfer die Rückpermutation und das t-Muster in Originalreihenfolge. Somit gibt es keine Annahme eines besonders günstigen Farbordnungsfalls. GL(A) normiert die Paketpunkte auf (1,2) oder (1,1).

## 1. Erweiterung des Rechtsrelationshebels

### 1.1 Label-Direktheit ist schwächer als Rechts-Direktheit

**Hergeleitet.** Wenn t_c=2, sind die zwei Paketrechte modulo W_c unabhängig. Für einen einfachen Farbvertreter P⊗v mit Label t gilt modulo A⊗W_c

```
P⊗v̄ = t₁ P₁⊗r̄₁ + t₂ P₂⊗r̄₂.
```

Der Vergleich der beiden unabhängigen Rechtskoordinaten erzwingt t_i=0 oder P=P_i. Das gilt auch dann, wenn die **reinen** Rechten untereinander abhängig sind. Bei der Farbe (β,w,t)=(7,6,2) ist zwar die neunstellige Rechtsmatrix nur von Rang acht, aber die eine Rechtsrelation liegt rein; kein fremder Labelvertreter wird möglich. Diese Farbe ist daher in der Labelrechnung genauso zu behandeln wie die rechts direkten Sechserfarben. V1(b) aus dem Vorgängerbericht benutzt nur diese Eigenschaft an den ersten beiden Farben und gilt in dieser stärkeren Form.

Für β=w und t=1 überträgt sich das alte Einrelationslemma unverändert auf β=7,8,9. Seine Herleitung hängt nicht an der Zahl sieben reiner Stellen. Der eindeutige Relationsvektor hat ein Nichtnulllabel I. Nur wenn seine Punktstütze aus genau zwei Punkten besteht, gibt es einen Fremdort R, ihre Summe; am R sind t_i=I_i für alle P_i≠R, an P_i=R sind lokale zusätzliche Bits möglich. Sonst nur lokale Labels. Die Modellzahlen sind weiter 16 bei verschiedenen und 21 bei gleichen Paketpunkten.

### 1.2 t=0: zwei Rechtsrelationen als Schnitt endlicher Bedingungen

**Hergeleitet.** Hier sind alle betroffenen Farben vom Typ β=w (8 oder 9). Wähle eine einfache reine Basis d_j⊗u_j, j=1,…,β. Die Rechten u_j sind unabhängig und beide Paketrechte liegen in ihrem Spann. Schreibe
```
r_i = Σ_j a_{ij} u_j,    a_j=(a_{1j},a_{2j}) ∈ F₂².
```
Das ist eine vollständige Normalform des zweidimensionalen Rechtsrelationsraums – seine Projektion auf die zwei Paketkoeffizienten ist bijektiv. Es gibt je reinem Basisplatz 28 Typen (a_j,d_j), einschließlich der sieben Typen mit a_j=0.

Für einen gewünschten Vertreter P⊗v mit Label t setze
```
F_j(t) = a_{1j}t₁ P₁ + a_{2j}t₂ P₂.
```
In der Rechtsbasis u_j müssen die Koordinaten der Tensorformel separat übereinstimmen. Genau dann existiert der Vertreter, wenn für alle j
```
F_j(t) ∈ <P,d_j> = {0,P,d_j,P+d_j}.                  (D1)
```
Denn der Koeffizient des einfachen Tensors liefert ein Vielfaches von P, die freie reine Korrektur ein Vielfaches von d_j. Das Label t≠0 kann nicht einen Nulltensor vertreten, weil die zwei Paketvertreter modulo B_c unabhängig sind.

Diese Unabhängigkeit ist in demselben Modell exakt testbar: Für jedes t≠0 muss es einen j geben mit
```
F_j(t) ∉ <d_j>.                                     (D2)
```
Sonst liegt die entsprechende Paketlinearkombination im reinen Spann.

Damit wird **nicht** ein beliebiger Fremdort pro Label angenommen. Jede konkrete Liste von β Typen schneidet die erlaubten Punkt-/Labelpaare und zugleich die potenziellen Abhängigkeitslabels ab. Alle Bedingungen sind binär und **gemeinsam** für die drei Nichtnulllabels.

### 1.3 Vollständige kleine Aufzählung

**Hergeleitet.** Speichere zwei Bitmasken:
- L über den 21 (P,t) mit t≠0, welche (D1) an den bisherigen Stellen erfüllen;
- D über die drei Nichtnulllabels, welche (D2) bisher verletzen könnten, d.h. alle bisherigen F_j(t) liegen in <d_j>.

Starte mit beiden vollständigen Masken. Jede Typwahl schneidet L und D mit ihren lokalen Masken. Rolle a=0 verändert die Masken nicht; damit ist beliebiges Auffüllen auf β Stellen möglich. DP iteriert bis β (oder bis die Zustandsmenge stabil ist), verwirft am Schluss D≠0 und erhält **alle** möglichen Punkt-/Labelmengen. Der DP-Schlüssel genügt, weil spätere Typen nur durch Schnitt wirken; die beim selben Schlüssel zu einem Zeugen komprimierten bisherigen Typfolgen haben genau dieselben Fortsetzungen. Die Punkt-/Labelmenge enthält außerdem sämtliche Null-Labels.

**Nachgerechnet.** Für β=8 und β=9 stabilisiert sich der DP nach vier Schritten. Für verschiedene Paketpunkte entstehen 104 Zustände, davon 88 mit D=0; bei gleichen 137, davon 115 mit D=0. Diese Modelle sind exakte lokale Labelmengen, keine Zahl globaler Verfahren. Unabhängige Kontrolle: Für jeden der 88 bzw. 115 Zustände pro β werden die β unabhängigen reinen rechten Koordinaten und beide Paketrechte aus dem gespeicherten Typzeugen tatsächlich gebaut. Die 2^{β+2} Summen der betreffenden Tensorbasis werden auf Rang eins untersucht und die Labelmengen mit dem DP verglichen. Alle stimmen. Auch der Basisrang β+2 wird direkt berechnet. Der Test ist in `direct0` implementiert; keine Stichprobe.

Die Methode ist dabei spezifisch für die kleine rechte Defizienz: Bei t=0, β=w sind es **genau zwei Rechtsrelationen**, bei t=1 genau eine. Für β>w und t<2 wäre eine zusätzliche Relation in der reinen Basis zu parametrisieren. Das kommt in diesen Klassen nicht vor; ich habe es nicht stillschweigend wie den unabhängigen Fall behandelt.

## 2. Schlüsselzählung: Klassen 11 und 12

**Hergeleitet.** Zu L₀,L₁,L₂ werden alle gemeinsamen aktiven Schlüssel durch
```
(p,a)∈L₀, (q,b)∈L₁, (p+q,a+b)∈L₂,
p≠q, p,q≠0, (a,b)≠(0,0)
```
gezählt. Es reicht, eine Übermenge der tatsächlich gemeinsam realisierbaren Ω-Schlüssel zu zählen. Erforderlich sind mindestens acht.

**Nachgerechnet.** In Klassen 11 und 12 sind die ersten beiden Farben label-direkt. Für die dritte Farbe sind die Maxima (gleiche oder verschiedene Paketpunkte, jeweils vollständig gerechnet):

| t der dritten Farbe | Maximalzahl aktiver Schlüssel |
|---:|---:|
| 0 (zwei Rechtsrelationen) | 6 |
| 1 (eine Rechtsrelation) | 2 |
| 2 (label-direkt) | 0 |

Damit sind beide Klassen in sämtlichen Zeilen ausgeschlossen, ohne Normalenpunkt-Ausschluss, ohne σ=0-Verbot (bei der Neunerfarbe wäre dieser Eingang ohnehin nicht zulässig), ohne Basisbreite j oder einen Eckrand. Die V1-Aussage t≤1 wird hier unabhängig durch die Schlüsselzählung erfasst.

## 3. Klasse 13: nur (2,1,0) und ein gemeinsamer äußerer Träger

**Nachgerechnet.** In kanonischer Reihenfolge der Farbränge (6,7,8) sind folgende geordnete t-Muster zu rechnen:

| t | Maximalzahl aktiver Schlüssel (beide Punktarten) |
|---|---:|
| (2,2,0) | 6 |
| (2,2,1) | 2 |
| (2,2,2) | 0 |
| (2,1,1) | 5 |
| (2,1,2) | 2 |
| (2,1,0) | 11 |

Im letzten Muster werden 1.408 Modelle bei verschiedenen und 2.415 bei gleichen Punkten erzeugt; 120 bzw. 252 haben mindestens acht Schlüssel.

**Hergeleitet / nachgerechnet (Querquotient).** Wie im Vorgängerbericht §4 folgt für Q_c=E/(A⊗W_c+E_Y) die Mindestbreite 39−(3w_c+23−β_c), hier (4,2,0). Die drei korrigierten Klassenvertreter werden in A⊗(Ŵ_c/W_c) geschrieben. Für die Sechserfarbe mit t=2 sind die zwei Paketkoordinaten unabhängig, für die Siebenerfarbe mit t=1 ist der Kern <I>, für die Achterfarbe mit t=0 ist der Transversalquotient null. Die Formeln z₀=qρ̄₀+C₀(b), z₁=pρ̄₁+C₁(a), z₂=qρ̄₂+C₂(b) gelten unverändert, wobei C_c(t)=Σ_i t_i P_i⊗r̄_ic. Hier fällt kein weiteres ganzes Modell; die drei Quotientenbedingungen werden dennoch auch später für die tatsächlichen Schlüsselteilmengen getestet.

**Hergeleitet / nachgerechnet (gemeinsame Normalen).** Für sämtliche einfachen Farbvertreter (P,t), nicht nur für die gewählten aktiven Schlüssel, muss ein skalarer Keilkoeffizient (n₁,n₂)∈A*² die Bedingung P·(t₁n₁+t₂n₂)=0 erfüllen. Die 64 binären Paare erschöpfend testen. Ihre Normalenkomponenten spannen N. Jeder F-Koeffizient von σ liegt in der F-Erweiterung dieses binären Systems. Bei dim N≤1 greift entweder direkt σ=0 oder der gemeinsame binäre Normalenpunkt aus TZ §2, der ebenfalls σ=0 erzwingt. Da hier β_max≤8, fallen alle diese Modelle durch TZ §3. Dies ist der übernommene Ausschluss, nicht etwa der Anwendung eines einkoeffizientigen Annullators auf jedes Paket getrennt.

Bei gleichen Punkten haben alle 252 Modelle dim N=1. Bei verschiedenen: 32 mit dim N=0, 68 mit dim N=1, genau **20 mit dim N=2**. Diese 20 haben jeweils neun zulässige aktive Schlüssel. Damit κ₀∈{7,8}.

**Nachgerechnet – noch stärkere Form des Rests.** Bei allen 20 Modellen gibt es einen einzigen Punkt U außerhalb von <P₁,P₂>. Die zulässigen **nichtnulligen** Rollen (a_j,d_j) jeder möglichen tatsächlichen reinen Basis der 8erfarbe sind exakt unter den drei Typen
```
(1,P₁), (2,P₂), (3,U).
```
Der Prüfer bestimmt diese Liste durch Test, welche Einzelschrittmaske des DP das erreichte L überhaupt erhalten kann. Nullrollen bleiben an beliebigen Punkten möglich. Rollen (1,P₁) und (2,P₂) verletzen (D2) für kein Label, also braucht jede tatsächliche Basis mindestens eine Rolle (3,U).

Dementsprechend kann man die Paketrechte r_{1,8},r_{2,8} nach reinen Korrekturen bei P₁ bzw. P₂ auf **denselben** Nichtnullvektor u bringen: nimm u als Summe der mit Rolle (3,U) markierten unabhängigen reinen Basisrechten. Dann U⊗u∈B_8, P_i⊗u hat Label e_i in D_8. Da P₁,P₂,U unabhängig sind, enthält D_8 den ganzen Block A⊗u. Die skalare Normalenlösung besteht genau aus null und (P₁∧U,P₂∧U); das Programm rechnet dies für jeden der 20 Fälle nach. Es folgt
```
σ(e₁)=(P₁∧U)⊗γ,  σ(e₂)=(P₂∧U)⊗γ,   γ≠0
```
mit einem gemeinsamen F-Vektor γ. Insbesondere im Kontraktionsmodell von TZ §5 ist der Name **equal**, nicht independent, only1/2 oder ratio*.

Für die Siebenerfarbe t=1 bleiben bei jedem der vier möglichen U genau fünf Varianten:
- I=e₁, R=U oder R=U+P₁;
- I=e₂, R=U oder R=U+P₂;
- I=e₁+e₂, R=P₁+P₂.

Das ergibt alle 20 Modelle. Keine anderen Normalenrichtungen, kein anderer Fremdort und kein anderer Paketgleichheitsfall werden in der Restliste behalten. Der Typzeuge für die 8erfarbe, sämtliche erlaubten Rollen, die Punkt-/Labelmengen aller drei Farben, die neun Schlüssel und die Normalenlösung stehen in `models.jsonl`. Für die Siebenerfarbe ist der Relationspunktträger {P_i,R+P_i} bei I=e_i, bzw. {P₁,P₂} bei I=e₁+e₂; das legt das Einrelationsmodell aus §1.1 vollständig fest. Die übrigen reinen Basisplätze sind nicht bereits entschieden. Insbesondere ist das Modell kein konkreter 64er.

## 4. Tatsächliche Schlüsselteilmengen und Register

### 4.1 Zusätzliche Bedingung aus maximalem κ₀

**Hergeleitet.** Eine Verallgemeinerung des früheren Verbots gleicher Schlüssel: Für jede **feste geordnete linke Matrix** (p,q) sind die Labelpaare (a,b) der aktiven Basis-Ω linear unabhängig im vierdimensionalen binären Labelraum. Sonst gäbe eine nichtleere Summe der zugehörigen aktiven Basisprodukte (mit derselben festen linken Matrix) ein nichtnulliges einfaches Produkt, weil die Basis unabhängig ist. Seine Labels sind null. Durch Ersetzen eines Summanden dieser Basisrelation entsteht eine Basis aus einfachen Produkten mit größerem κ₀. Widerspruch. Das ersetzt beim Siebenerrand den schwächeren Test auf paarweise verschiedene Schlüssel.

### 4.2 Weitere gemeinsame Rangtests

**Hergeleitet / übernommen.** Es werden alle Teilmengen der neun Schlüssel der Größe N=16−κ₀ gewählt (bei κ₀=7 die ganze Menge, bei κ₀=8 jede der neun Achterteilmengen). Für jede wird gleichzeitig getestet:

1. Labelunabhängigkeit bei fester Linksmatrix (§4.1), mindestens ein Außenschlüssel, und normaler Kapazitätstest aus TZ §4–6/PV: Für jeden binären Normalenunterraum L müssen mindestens 4(3−dim L) Normalendimensionen außerhalb L verfügbar sein; pro Normalenpunkt aus den aktiven Schlüsseln höchstens vier, die κ₀ inaktiven Stellen dürfen großzügig alle außerhalb liegen.
2. Die drei Einzelquotienten aus §3 und beide Querkanäle aus PV §3. Für jede Farbe c und jeden der beiden anderen Punkte ℓ_e ist der Rang von ℓ_e⊗ρ̄_c im Vorrat mindestens max(0,16+β_c−3w_c) = (4,2,0)_c.
3. Der **gemeinsame** Zweifarbenquotient aus `chatgpt-13-3-pi-vier-rest.md` §2: C_c=A⊗W_c+B^E. Seine Quotientendimension ist mindestens d_c=18+β_c−3w_c, hier (6,4,2). Für zwei Farben gilt W_c+W_e⊃J (rechte Inaktivenbreite j). Aus dem vollen reinen Rechtsspann folgt dim(C_c+C_e)≥13+2 max(j,w_c,w_e). Folglich müssen die **gleichzeitig** in beiden Quotienten betrachteten Ausgaben Rang
```
d_c+d_e−max(0,26−2 max(j,w_c,w_e))
```
erreichen. Bei der formalen Koordinatisierung tragen die beiden Paketsummen zwei gemeinsame Spalten, nicht zwei unabhängige Kopien pro Farbe. Für Ω werden z₀+b·m, z₁+a·m, z₂ (in der Notation des Vorgängerberichts) gekoppelt verwendet. Das sind die drei Vertreterformeln aus Fables Satz 1, bevor die beiden Paketsummen wegquotientiert werden. Der Rang im formalen gemeinsamen Raum ist eine Obergrenze für den echten Rang. Damit ist das verwendete notwendige Kriterium gerechtfertigt.
4. Kontraktion aus TZ §4 mit durch P₁,P₂ gehendem Annullator f=4. Für den Keiltyp equal liegen je Paket die drei skalierten Kontraktionswerte in derselben binären Ebene (symbolisch 1,2,3). Ihre F-Rangdimension ist eins; der Mindestpreis im gemeinsamen Kontraktionsquotienten ist 3(2−1)−1=2. Für jeden Schlüssel wird die innere Farbgleichung, bzw. die Summe der ganz inneren Werte, exakt getestet; die Kreuzblockbilder folgen der Tabelle in TZ §4. Die sechs Paket-Y werden mit ihren tatsächlichen Labelspalten ergänzt. Der Rang aller acht Diagonalkombinationen und der Labelnullrang des gemeinsamen Spanns müssen mindestens zwei sein.

Kein paralleler Teiltest darf jeweils eine andere Achterteilmenge wählen. Alle Rang- und Kapazitätsbedingungen werden auf **derselben** ausgewählten Menge K gerechnet. Dass eine solche Menge diese Tests passiert, bedeutet nur, dass die damit verbundenen notwendigen Bedingungen diese lokale Konfiguration nicht ausschließen.

### 4.3 Ergebnisse der vollständigen Teilmengenprüfung

**Nachgerechnet.**

| κ₀ | j | getestete Mengen über alle 20 Modelle | noch mögliche Mengen | noch mögliche Modelle |
|---:|---:|---:|---:|---:|
| 7 | 8–13 | 20 | 12 | 12 |
| 8 | 12 | 180 | 116 | 20 |
| 8 | 13 | 180 | 52 | 12 |

Bei κ₀=7 scheiden acht Modelle wegen der neuen Labelunabhängigkeit aus, bei κ₀=8 48 Mengen deswegen und 16 wegen der Querkanäle; j=13 entfernt zusätzlich 64 Mengen durch den gemeinsamen Zweifarbenquotienten. Der Kontraktionstest liefert in diesem kleinen Rest keine weitere Streichung. Für κ₀=7 sowie κ₀=8,j=13 bleiben genau die drei Varianten je U mit R=U+P_i für I=e_i bzw. R=P₁+P₂ für I=e₁+e₂. Bei κ₀=8,j=12 bleiben alle fünf Varianten je U in mindestens einer Achtermenge.

### 4.4 Register

**Nachgerechnet.** Originaleingabe: `chatgpt-13-3-klasse-siebensiebensieben/ref/rest.jsonl`, Git-Blob 448758547474415ff5b9f617285d716ea151ea2c; 69 Zeilen, 3.723 Signaturen.

| Klasse | vorher | entfernt | noch enthalten |
|---|---:|---:|---:|
| 11 | 172 | 172 | 0 |
| 12 | 458 | 458 | 0 |
| 13 | 362 | 288 | 74 |
| diese drei | 992 | 918 | 74 |

Für die verbleibenden Klasse-13-Signaturen wird der Paketpunkt-/Keilfilter auf Maske 4, nur Modell equal, verengt. Die t-Muster aller Reihenfolgen sind in der Datei der verbleibenden Signaturen explizit hinterlegt. Zwei ganze Zeilen des Eingangsregisters werden leer, beide mit κ₀=6, r=(6,6,6), e=(0,0,0), b=0: j=12,D_in=18 und j=11,D_in=18.

Für das gesamte ausgehende Register bleiben 67 Zeilen mit 2.805 Signaturen, davon 74 der Klasse 13; andere Klassen sind unverändert. **Keine anderen Klassen** wurden in diesem Lauf bearbeitet. Die Namen- und Maskendaten sind nur für Klasse 13 angepasst. Das sind Veränderungen gegenüber dem genau angegebenen Eingang, keine Behauptung über zwischenzeitliche Ergebnisse anderer Sitzungen.

Genaue Restliste Klasse 13 (in jeder Zeile e=(0,0,0), b=0, θ=2, (u,dΩ,qΩ)=(0,1,1)):

| κ₀ | j | r | D_in | Signaturen |
|---:|---:|---|---:|---:|
| 8 | 13 | (6,7,8) | 21 | 1 |
| 8 | 12 | (6,7,7) | 20 | 2 |
| 8 | 12 | (6,6,8) | 20 | 2 |
| 8 | 12 | (5,7,8) | 20 | 1 |
| 7 | 13 | (6,7,7) | 20 | 2 |
| 7 | 12 | (6,7,7) | 20 | 2 |
| 7 | 12 | (6,6,7) | 19 | 4 |
| 7 | 12 | (5,7,7) | 19 | 2 |
| 7 | 11 | (6,6,6) | 18 | 6 |
| 7 | 11 | (5,6,7) | 18 | 4 |
| 7 | 11 | (4,7,7) | 18 | 2 |
| 7 | 10 | (5,6,6) | 17 | 6 |
| 7 | 10 | (5,5,7) | 17 | 4 |
| 7 | 10 | (4,6,7) | 17 | 4 |
| 7 | 9 | (5,5,6) | 16 | 6 |
| 7 | 9 | (4,6,6) | 16 | 6 |
| 7 | 9 | (4,5,7) | 16 | 4 |
| 7 | 8 | (5,5,5) | 15 | 6 |
| 7 | 8 | (4,5,6) | 15 | 6 |
| 7 | 8 | (4,4,7) | 15 | 4 |

In der letzten Spalte zählen die verschiedenen Reihenfolgen von β, w, inaktiven Breiten. In `surviving-signatures.jsonl` stehen sämtliche tatsächlich verbleibenden Einträge samt Originalzeilenschlüssel, geordnetem t-Muster und gültigen Modell-/Schlüsselteilmengen. Die komplette Schlüsselliste jedes Modells ist in `models.jsonl` enthalten, die ausgewählten Indizes sind nullbasiert. Damit werden alle reduzierten Konfigurationen, die die angegebenen notwendigen Tests bestehen, vollständig als Daten geliefert. Keine dieser Konfigurationen ist aber als vollständiger Satz rechter Brent-Faktoren realisiert worden.

## 5. Neuer weiterführender Strukturhebel für genau diesen Rest

**Hergeleitet.** Es gibt in jeder verbleibenden Klasse-13-Konfiguration einen **gesättigten rechten Zweierschnitt**, unabhängig von j und κ₀. Damit wird die noch fehlende globale Realisierung viel genauer.

Normalisiere wie in §3 die 8er-Paketrechte auf den gemeinsamen Träger u, U⊗u∈B_8. Für die Siebenerfarbe gibt es zwei Möglichkeiten.

1. I=e_i. Die einzige Rechtsrelation hat die Punktstütze {P_i,D}, mit D=P_i+R∈{U,U+P_i}. Summiere die reinen Rechte im Relationsträger am Punkt D zu v. v≠0 wegen der unabhängigen reinen Basis. Die übrigen Summanden der Relation liegen am Punkt P_i und sind durch reine Korrektur am Paketvertreter abzuziehen. Also D⊗v∈B_7, P_i⊗v hat Label e_i in D_7. Dabei D≠P_i. Es gilt P_i∧D=P_i∧U.
2. I=e₁+e₂. Beide Paketbits sind in der Relation, ihre Punktstütze ist {P₁,P₂}. Nach reinen Korrekturen bei den beiden Punkten stimmen ihre Rechten daher in einem gemeinsamen v überein. Da t₇=1, liegt v nicht in W_7. Beide P_i⊗v sind einfache Paketvertreter von e_i in D_7.

Schreibe λ₆,λ₇,λ₈ für die drei verschiedenen generischen Farbgewichte (nach kanonischer Permutation). Für u gilt ℰ(u)=U⊗γ_u wegen U⊗u∈B_8. Aus σ(e_i)=λ₈(P_i∧U)⊗γ_u folgt γ_u≠0. Im ersten Fall gilt ℰ(v)=D⊗γ_v (rein) und λ₇(P_i∧D)⊗γ_v=λ₈(P_i∧U)⊗γ_u, also γ_v=(λ₈/λ₇)γ_u. Im zweiten Fall gelten für beide i die entsprechenden zwei Keilgleichungen, also ℰ(v)=(λ₈/λ₇)ℰ(u) (die gemeinsamen Kerne des Keils mit P₁ und mit P₂ schneiden sich trivial). In beiden Fällen sind u,v verschieden und nichtnull: Bei D≠U sind ihre äußeren Punkte verschieden, bei gleichen äußeren Punkten ist λ₈/λ₇≠1. Somit sind sie über F₂ unabhängig.

Setze S=<u,v>⊂X. Dann:

- Im ersten Fall liegen zwei reine Pfade D⊗v (Farbe 7) und U⊗u (Farbe 8) im Schnitt über S, dazu eine Paketpaarung mit Farbe 6 null und denselben Labels e_i in Farben 7,8. Das ergibt drei unabhängige Pfade im Schnitt.
- Im zweiten Fall liegt der reine Pfad U⊗u (Farbe 8) im Schnitt, dazu die beiden Paketpaarungen mit Farbe 6 null und Labels e₁ bzw. e₂ in Farben 7,8. Dies ergibt wiederum drei unabhängige Pfade.

Lemma S gibt f₂≤3; also ist in beiden Fällen dim(V∩(A⊗S)³)=3. Der rechte Quotient X/S hat Breite elf, und der projizierte Produktspann hat Dimension 64−(6+3)=55 (das τ-Urbild bleibt vollständig; Projektion kommutiert mit Π). Der alte Rangverlust im Pfadraum ist genau drei; der neue Pfadrang ist 22.

Noch genauer: Die Farbe 8 verliert im rechten Quotienten den dreidimensionalen Block A⊗u. Die Farbe 7 verliert mindestens die zwei unabhängigen Tensoren ihres v-Blocks. Insgesamt hatten die drei Farbprojektionen Dimension 8+9+10=27. Ihr Bildprodukt hat jetzt Dimension höchstens 8+7+7=22, enthält aber den 22-dimensionalen V-Quotienten. Daher ist es **genau** das Produkt dieser drei Farbkanäle: Dimensionen (8,7,7), V′=D′₆×D′₇×D′₈. Die Verluste jeder Farbe sind exakt (0,2,3). Insbesondere D₆ projiziert injektiv. Dieser Zusammenhang beschränkt auch die unbekannten rechten Realisierungen aller noch aufgeführten Modelle.

**Grenze und nächster Hebel (vermutet).** Der neue Schnitt ist gesättigt, aber die Schranke 55 für den Quotienten wird nicht unterschritten. Man kann nicht einfach additive Rangkosten für S und X/S addieren. Dazu müsste man entweder eine Basis des Quotienten mit zu vielen einfach hebbaren Gruppenrelationen erzwingen (analog den kleinen Schnitt-Lifts), oder eine strukturelle Eigenschaft der vollständig farbgetrennten 55er-Produktspannen benutzen, welche das Anfügen der beiden Träger u,v ausschließt. Die Bedingungen des endlichen Labelmodells lassen die verbleibende gemeinsame rechte Realisierung noch frei. Dies ist eine präzise Hängestelle; der Schnitt wird hier nicht zu einem Ausschluss umgedeutet.

## 6. Reproduktion

**Nachgerechnet.** Eigenes Python-Programm `pruefer.py`, nur Standardbibliothek; kein Zufall. `run.sh` vergleicht am Ende sechs Ausgaben bytegenau mit `ref/`. Auch mit `PYTHONSAFEPATH=1` vollständiger Lauf Exitcode 0. Gemessene volle Wandzeit 0,716 s.

```sh
unzip chatgpt-13-3-klassen-elf-bis-dreizehn.zip
cd chatgpt-13-3-klassen-elf-bis-dreizehn
PYTHONSAFEPATH=1 ./run.sh
```

- `input.jsonl`: unveränderter Originalsnapshot des angegebenen Registers.
- `ref/lauf.txt`: Modellzahlen, Ranghistogramme, Teilmengen- und Registerzählung.
- `ref/rest.jsonl`: resultierendes vollständiges Restregister.
- `ref/removed.jsonl`, `ref/emptyrows.jsonl`: entfernte Signaturen bzw. leere Zeilen.
- `ref/models.jsonl`: die zwanzig verbleibenden lokalen Modelle einschließlich aller neun Schlüssel pro Modell, Rolle-/Label-/Normalenbedingungen und minimalem konkreten Rechtsrollenzeugen im t=0-Modell.
- `ref/surviving-signatures.jsonl`: die 74 verbleibenden Klasse-13-Signaturen einschließlich aller Schlüsselteilmengen, die die zusätzlichen Tests bestehen; Farbreihenfolge und vollständige Originalzeilenparameter.

Kein Lean-Lauf, keine Fremdmodell-Anfrage, keine Subagenten, kein Repo-Eingriff.
