Außerhalb der Stufen, ungeprüft, kein Status.

# 14.3: Nichtbinäre H5-Reste bei θ=2 – gemeinsamer Signatur- und K₂-Lift

Dot (OpenAI ChatGPT; genaue Modellversion nicht verifiziert), 26.12.2026.

**Lesestand:** [7a3343d6b0a45f9a300551b87ea1e26c8e32fad7](https://github.com/Justus42/matmul-rank-n2m/commit/7a3343d6b0a45f9a300551b87ea1e26c8e32fad7), Merge #2115, erster Commit auf main mit Auftrag `erkundung/char2-allgemein/auftrag-chatgpt-14-3-h5-nichtbinaer-rest.md`. Der unmittelbar vorangehende Ablagestand 00fb1aa15fc030987d4395014374dc8a7e70f32b enthält den Auftrag nicht; die Datei wurde im Branchcommit 3cdd33a8b0e827bbc4746d293d815f74d238b78e aufgenommen. Die bereitgestellten Register und vier übernommenen Prüfer stimmen in ihren Git-Blob-Hashes mit dem Lesestand überein. Repo nur gelesen.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| u=1: 34 der 65 Masken verworfen; 31 übrig | hergeleitet, nachgerechnet | θ=2, k=dim kerℰ, alle Farbreihenfolgen |
| u=0, P≠Q: 72 der 192 Masken verworfen; 120 übrig | hergeleitet, nachgerechnet | gemeinsame sieben Kontraktionen, tatsächliche Labelrelationen |
| u=0, P=Q: 192 der 1 008 Masken verworfen; 816 übrig | hergeleitet, nachgerechnet | gleicher gemeinsamer Schnitt, nicht nur getrennte Farbzählung |
| **298 von 1 265 Masken verworfen** im Haupttest | hergeleitet, nachgerechnet | unter (IH₁₄) und H5NB; keine Verwendung R₂(14) |
| K₂-Lift affiner Rechtskarten mit gemeinsamer Eichung | hergeleitet, nachgerechnet | k=0,1; k≥2 ohne Rohhebung |
| Gesättigter Inaktivraum bei κ₀=11: alle Gruppensummenrelationen werden erzeugt | hergeleitet | alle H5-Reste mit κ₀=11 und reiner Punktdirektheit |
| Aktiv-/Inaktiv-Längenpilot | nachgerechnet | siehe §5–6; keine Verwerfung aus einer Suchgrenze |

**Hergeleitet.** Der neue Hebel ist eine lineare **gemeinsame Anpassung** der außerhalb des Verdrehungsraums liegenden Auswertungsrichtungen an die tatsächlichen unteren Labelgraphen. Es reicht nicht, einen erlaubten Sechsraum, erlaubte affine Rechtskarten und erlaubte Hebungen einzelner Ω getrennt zu finden. Alle beobachteten Rechte müssen in demselben U liegen. Das verlangt ein gemeinsames lineares System mit drei Werten pro äußerer Koeffizientenrichtung. Bei k=1 werden außerdem die affinen Kernelanteile in demselben Rohraum gehoben. Die Resultate sind notwendige Ausschlüsse, keine Behauptung über die Existenz eines 69ers. Keine Lean-Ausführung.

## 1. Eingänge und Notation

**Übernommen.** `CA=` erkundung/char2-allgemein. H5 = `CA/chatgpt-14-3-h5.md` §§1,3–6. H5NB = `CA/chatgpt-14-3-h5-nichtbinaer.md` §§1–5, mit dessen Eingängen (IH₁₄), Lemma S, insbesondere f₁≤1, f₂≤3 sowie f_j≤2j−1 bis j=11, f₁₂≤22, f₁₃≤24; K4 (Unabhängigkeit der inaktiven Kreuzklassen), Satz D (Neunerpreis), W=X, direkte reine Punktgruppen, KV/KM und Satz N (Normalen). H5NB ist nicht gegengelesen. Der Rohlift aus `CA/chatgpt-14-3-h4-nichtbinaer.md` §5 dient nur als Vorbild; die Präzisierungen in `CA/antigravity-gegenlesung-reste.md` Teil A sind berücksichtigt. Kein H4/H6-Profil aufgenommen. Es wird nicht angenommen, dass R₂(14)≥70 ist.

**Übernommen.** A=F₂³, X=F₂¹⁴, ℰ:X→A_F⊗M, F=F₂(z), dim_F M=4, U=ℰ(X), N=M_bin mit dim₂ N=h. k=dim₂ kerℰ, dim₂ U=14−k. 24 reine Pfade, B=⊕B_c mit β_c=dim B_c, W_c rechter Spann von B_c, w_c=dim W_c, ΣW_c=X. Auch B^E=Σ B_c ist direkt. In sämtlichen Eingangszeilen 0≤β_c−w_c≤1. Die drei Defektbits a=(a₀,a₁,b) ergeben die lokalen Label t_c(a)=a_c+[e_c=1]b+2[e_c=2]b (Zweibit-XOR, a₂=a₀+a₁). P ist der Paketpunkt; Q bei u=0 der Einzel-Y-Punkt, bei u=1 die Zusatz-Ω-Ebene als geordnete drei Punkte. Bei u=1 bleibt (Q,4) wirklicher ausgewählter Schlüssel.

**Übernommen.** Für eine Auswahl S aktiver Ω ist der rekonstruierte Keildefekt N_b (KV aus H5NB §1)
```
ℰ(x)=p⊗ν_b+ε₀ N_b,    ℰ(y)=q⊗ν_b+ε₁ N_b,
ℰ(x+y)=(p+q)⊗ν_b+ε₂ N_b .
```
Die gewichteten Keilwerte bestimmen N_b aus dem tatsächlichen Schlüssel. Die drei ε_c sind gemeinsam normiert. Inaktive Ω haben N_b=0. Δ_f ist der Spann der tatsächlichen ε_c N_b an der inneren Farbe für jede binäre Ebenenform f (wie H5NB, KM: A⊗f(U)⊆U+Δ_f). Dieser letzte Test benutzt sieben verschiedene Δ_f, nie bloß deren Gesamtsumme. Satz N: die Normalen (p∧q)⊗ν_b spannen A∧U. κ₀≤11 aus H5NB §2; es sind exakt 17+u Ω vorhanden.

**Nachgerechnet.** Alle 7 315 Eingangs-Auswahlzweige besitzen n=1 (eine binäre gewichtete Keilkoeffizientenrichtung), d=2 nach Relationentypen von H5NB. Bei u=0 stets h=5. Bei u=1 h=5 oder 6. Für n=1 liegt C=⟨γ,z'γ⟩ in N (u=0 aus H5NB §3; u=1 aus H5NB §4, V_vis=C), dabei z'=ε₁/ε₀. Der Buchstabe C meint hier diesen binären **Koeffizientenraum**, nicht einen Farbpfadraum. Drei rein äußere Koeffizientenrichtungen reichen bei h=5; bei h=6 sind es vier. Es wird keine Gradbeschränkung angenommen.

## 2. Ansatz 1: tatsächliche lokale Labelgraphen und gemeinsamer K₂-Lift

**Hergeleitet.** Für eine Farbe c und einen Punkt p sei L_p der von nativen Labels und den ausgewählten aktiven Labels am p erzeugte binäre Labelraum. Die Relationen
```
R_L = { (t_p)∈⊕ L_p : Σ_p t_p=0 }
```
werden gemeinsam verarbeitet. In einem tatsächlichen Modell: Wähle je p lineare einfache Vertreter der Labels. Die Summe bei einer Relation liegt in B_c, das nach H5NB §2 direkt in die reinen Punktstücke zerfällt. Subtrahiere die eindeutige gruppierte Zerlegung in B_c. Die resultierenden Rechte v_p(r) erfüllen Σ_p p⊗v_p(r)=0, sind also affine Karten p↦d(r)+J(r)p; d,J hängen linear von r ab. Die Keile der Bilder sind die von t_p bestimmten Keile. Für jeden einzelnen skalaren Koeffizienten ist die Sektion der Keilgleichungen nach H5NB §2.1 fixiert; ihre einzige Freiheit ist die Multiplikation p↦pα. Die freie Koeffizientenkarte r↦α(r) ist linear.

**Hergeleitet.** Im Programm werden zunächst sämtliche solchen Bildkarten enumeriert. Nur in Farbe 2 werden die äußeren Koeffizienten der α-Basiswerte bis auf GL(N/C) normalisiert (erste neue unabhängige Richtung jeweils auf nächstes Einheitsbit); die anderen beiden Farben bleiben in derselben Koordinate, aber unnormalisiert. Diese Transformation hält C fest und wirkt auf alle drei Farben zugleich. Für jedes r werden der schon bekannte Preis für reine Stellen und die rechten Quotienten geprüft. Die Basisrelationen werden **als sieben tatsächlich gekoppelte Punktwerte** aufbewahrt, nicht nur ihr flachgelegter Tensorgraph.

**Hergeleitet.** Bei k=0 ist der Rohraum mit U identisch. Bei k=1 wähle eine lineare Sektion ℰ⁻¹ auf U und schreibe X=U⊕⟨κ⟩. Für jede Basisrelation ist der Kernelanteil ebenfalls eine affine Karte in p, mit vier freien Bits (drei lineare Koeffizienten und Konstante). Daher sind genau 16 Optionen je Basisrelation vollständig. Die rohe Karte für jedes andere r folgt linear daraus; es werden keine unabhängigen Kernelwerte pro Punkt gewählt.

**Hergeleitet. Gemeinsame Eichung.** Alle drei Farben und alle Relationen benutzen dieselbe Sektion. Beim ersten Auftreten eines gegenüber bisherigen Bildern unabhängigen Rechtsvektors wird sein Kernelbit auf null normiert. Das gilt nacheinander auch innerhalb einer Relation. Denn die bisherigen unabhängigen Bilder lassen sich zu einer Basis ergänzen. Eine Änderung der Sektion ist genau Addition einer linearen Abbildung U→F₂κ; damit können die Bits an jeweils neuen unabhängigen Basiswerten gleichzeitig auf null gebracht werden. Sie ändert keine rohe Dimension, Labelrelation, K4 oder Wahrheit von f_j. Sie verändert die affine Karte um die Komposition einer linearen Abbildung mit einer affinen Karte, also bleibt man in denselben 16 Möglichkeiten. Keine der drei Farben darf separat ihre Sektion wählen. Gegenprobe: die 16 Kernelkarten einer affinen Kontrollrelation mit Bildrang drei fallen in genau zwei Eichorbits.

**Hergeleitet. Rohprüfung.** Aus den sieben Werten jeder Basisrelation bilden wir je c,p den ganzen Raum der Paare (rohes Recht, Label). Ein Label muss auf dem rohen Tensorgraphen wohldefiniert sein; ebenso die vorgegebene Rechtsquotientenkarte aus H5 §1. Die Labelkerne sind tatsächliche reine Punktstücke. Die Rohprüfung verlangt:

- Punktstück-Dimensionen insgesamt ≤β_c, rechter Rang ≤w_c und Überschuss ≤β_c−w_c.
- Auch der **gesamte** labelnullige Teil des beobachteten Tensorgraphen liegt in B_c (nicht nur einfache Elemente). Seine Dimension b und rechter Trägerspann d verlangen b≤β_c, d≤w_c, b−d≤β_c−w_c. Letzteres folgt durch Ergänzung einer Basis dieses Teilraums zu B_c mit einfachen Pfaden; pro ergänztem Pfad kommt höchstens eine Rechtsrichtung hinzu.
- Die drei ganzen labelnulligen Räume sind in E direkt, als Teilräume der direkten B^E. Zusätzlich dürfen zwei verschiedene reine Punkt-Farb-Gruppen keinen gemeinsamen nichtnulligen rechten Vektor besitzen: ihre beiden reinen Klassen wären unabhängige Elemente des Einer-Schnitts, im Widerspruch zu f₁≤1. Die letzte Bedingung wird auch auf alle Nichtnullkombinationen der beobachteten Punktstücke geprüft.
- Für den rohen Kern K₂ und die beobachteten rohen rechten Geraden werden die drei unteren Tensorgraphen geschnitten und ihre Labeltupel auf die **tatsächliche dreidimensionale Klasse** D eingeschränkt. Die gemeinsame Dimension muss den jeweiligen f_j-Preis erfüllen. Nicht nur auf eine Farbe anwenden.

**Hergeleitet.** Alle diese Bedingungen sind notwendig auf einem bereits beobachteten Teil eines tatsächlichen Modells. Die Rohprüfung wird bei k≥2 ausdrücklich nicht ausgeführt. Bei k=1 wird nach höchstens 3 000 rohen Rekursionsknoten pro unterem Bildgraph ein LIMIT zurückgegeben; das ist kein Ausschluss. Dieser erste Ansatz (auch ohne die folgende volle Signaturanpassung) verwirft bei u=1 die 34 ursprünglich nur k=1 erlaubenden Masken bzw. verbessert die Zweigliste: 156/187 Zweige fallen, 31 Zweige verbleiben. Der Hauptlauf kombiniert die Prüfung mit §3; für die isolierte Kontrollbilanz ist `src/rest_first.py` beigefügt. Die Zeilenidentität ergibt sich aus dem Register, nicht aus der Anzahl.

## 3. Ansatz 2: alle sieben Kontraktionen und dieselbe Bildraumhebung

**Hergeleitet.** C liegt in N und hat Dimension zwei. Schreibe N=C⊕N₀ als binäre Räume; v=h−2. KM summiert zu A⊗N⊆U+ΣΔ_f, wobei ΣΔ_f⊂A⊗C. Also projiziert U voll auf A⊗N₀. Sei U_C=U∩(A⊗C). Dann
```
dim U_C = 14−k−3v = 6−(3h−14+k).
```
Es gelten U_C+ΣΔ_f=A⊗C und A⊗f(U_C)⊂U_C+Δ_f für sämtliche f=1,…,7. Für u=0 zusätzlich U_C+Δ_f=A⊗C bei den Ebenen durch P und Q (H5NB §3). Für u=0,h=5 ist rank_F U_C=3 notwendig (k_H≥12, maximal neun äußere generische Dimensionen). Für u=1,h=5 genügt die schwächere rank_F U_C≥2 (k_H≥11). Bei h=6 wird keine erfundene generische Ranggleichheit verwendet. Die Normalenoberschranke und der Einzel-Ω-Quotiententest UC3 aus H5NB §4.1 werden zusätzlich angewandt.

**Hergeleitet.** Für jeden so verbleibenden U_C in dem binären Sechsraum setze Q_C=(A⊗C)/U_C. Für eine äußere Koeffizientenrichtung η modulo C definiert U die drei Lift-Signaturen L_η(p)∈Q_C (p=1,2,4). Für alle f und Basisvektoren a,p verlangt KM (UC2):
```
a⊗ f(l_p) + f(p) l_a ∈ U_C + Δ_f .
```
Dabei l_p ein Vertreter von L_η(p) ist. UC1 sorgt für Unabhängigkeit von der Vertreterwahl. Dies ist ein gemeinsames lineares System und hat einen binären Lösungsraum S_L≤Q_C³. Die Scherungen η↦η+c erzeugen die Signaturen p↦[p⊗c]. Sie liegen in S_L. Der Code übernimmt die quotientierte Signaturbasis aus Plane.py und fügt die Scherungsbasis ausdrücklich wieder hinzu. Es wird gerade nicht vorausgesetzt, dass die äußeren Koordinaten jedes bereits beobachteten Rechts nach einer neuen Scherung null sind.

**Hergeleitet (neuer Fit).** Sei R_low der gemeinsame Spann *aller* Bildrechte der drei unteren Labelgraphen. Zerlege jedes r∈R_low gemäß N=C⊕N₀ in r_C und seine äußeren A-Koeffizienten p_j(r)∈A (j=1,…,v). Dann existiert ein U **mit vorgegebenem U_C, das alle diese Rechte enthält und die lineare KM-Bedingung erfüllt**, genau dann, wenn
```
L_j ∈ S_L                      (j=1,…,v)
Σ_j L_j(p_j(r)) = [r_C] ∈ Q_C  (r in einer Basis von R_low).
```
Der Hinweg ist Ablesen der Signaturen. Rückweg: U als Summe von U_C und den Lifts der 3v äußeren A-Basisvektoren bilden. Die zweite Zeile erzwingt die Inklusion, die erste und UC1 erzwingen KM auf allen diesen Lifts, also auf U. Die Gleichungen sind linear über F₂, keine getrennte Suche je beobachteter Rechte oder je Ebene. UC3 bleibt notwendig für die tatsächlichen Ω, wird bei konkreter U-Erzeugung weiter geprüft.

**Nachgerechnet.** `fit_extensions` formt eine Matrix mit v·dim S_L Unbekannten, gemeinsam über allen beobachteten Rechten, und löst sie exakt mit binärer Elimination. Die Restfreiheit ist ein affiner Lösungsraum. Wenn ihre Dimension ≤4 ist, werden alle U-Hebungen gebildet, ihre Dimension und die Inklusion R_low⊆U kontrolliert. Für jede wird der gemeinsame Bild-Brent-/Normalentest aus H5NB §5 auf sämtlichen tatsächlich ausgewählten Schlüsseln (Multiplizität erhalten) und den drei Paket-Y sowie bei u=0 dem Einzel-Y ausgeführt. Bei größerer Freiheit bleibt der Zweig als LIMIT erhalten. Damit wird keinen höheren Grad angenommen. Die gemeinsame Fit-Matrix ist auch dann geprüft, wenn die anschließende U-Aufzählung nicht begonnen wird.

**Gegenprobe, nachgerechnet.** Im u=1-Register, Originalzeile 14, k=1, ist ein Sechsraum mit Basis (32,16,12,3) und den sieben in ref/independent.out angegebenen Defektspannen zulässig als lokale Eingabe. Zwei beobachtete Rechte mit unabhängigen äußeren A-Richtungen 1 und 2 und Restwerten 0 bzw. 4 erlauben je einzeln eine Signatur. Aber es gibt nur zwei gemeinsame Paare von Signaturwerten (nicht vier); das Paar (0,4) gehört nicht dazu. Die direkte Auszählung aller Tripel in Q_C³ und der lineare Fit ergeben denselben negativen Ausgang. Die absichtlich verfälschte Variante „beide einzeln genügt“ nimmt genau diesen Zeugen an und endet wie verlangt mit Fehlercode 1. Das prüft die zentrale Kopplung, keine frei erfundene numerische Gegenprobe.

**Hergeleitet. Symmetrie / Grenzen.** Bei u=0 werden Suchzweige unter den 168 GL₃(F₂)-Karten, die P und Q festhalten, identifiziert. Ein Vertreter führt (β,w,ts,k,h), sämtliche gewichteten Keilformen (kontragradient), die tatsächlichen orientierten Schlüssel und Defektbits gemeinsam mit. Die Normalen transformieren kontragradient, die Rechte mit G. W_f, native Labelorte und Rechtsquotienttypen sind damit festgelegt. Alle Tests sind darunter invariant; ein OUT wird nur nach vollständig ausgeschöpftem *notwendigem* Filter übertragen, PASS/LIMIT bleiben erhalten. Bei u=1 wird diese zusätzliche Orbitkürzung nicht verwendet. Pro Auswahlzweig werden höchstens 30 000 gemeinsame Bildgraphkombinationen geprüft; LIMIT bleibt im Register.

## 4. Ergebnis des gemeinsamen Haupttests

**Nachgerechnet.** Die drei vollständigen Register wurden in der verlangten Reihenfolge ausgewertet. Das Skript `src/rest.py` enthält die gemeinsame Kombination aus §§2–3. Die Resultate werden je Auswahlzweig unterschieden, womit mehrere k/h-Zweige derselben Maske nicht fälschlich als mehrere Masken gelten.

| Register | Eingangs-Masken | Eingangs-Zweige | OUT-Zweige | Rest-Masken | Rest-Zweige PASS | Rest-Zweige LIMIT |
|---|---:|---:|---:|---:|---:|---:|
| u=1 |65|187|156|31|20|11|
| u=0, P≠Q |192|3000|1144|120|1192|664|
| u=0, P=Q |1008|4128|864|816|2496|768|
| Summe |1265|7315|2164|967|3708|1443|

PASS ist nur das Bestehen der jeweiligen notwendigen Tests in einem Modell (nicht ein existierender 69er). LIMIT ist nicht ausgeschöpft. Bei höherem k ist keine Rohhebung erfolgt, auch wenn ein Bildtest besteht. Der Ausgang ist mit den drei Registern `ref/joint-u*.jsonl` exakt nachlaufbar.

**Hergeleitet.** Die beiden u=0-Ausschlüsse kommen wesentlich aus dem gemeinsamen Sieben-Ebenen-Schnitt und der Signaturanpassung, nicht aus einem neuen Neunerpreis. Bei u=1 ist die gemeinsame Roh-/Bildbilanz tragend: Die 31 verbleibenden Zeilen haben jeweils genau einen verbleibenden Auswahlzweig; alle besitzen h=5 und genau sieben aktive Ω. Elf davon k=0, zwanzig k=1. Kein h=6-Zweig bleibt. Die 34 verworfenen Zeilen sind nicht einfach durch h=6-Freiheit entstanden; der tatsächliche gemeinsame Fit und die rohe Punkt- und Quotientenbilanz werden geprüft.

## 5. Ansatz 3: tatsächlicher Längenpreis und gesättigter Inaktivraum

**Hergeleitet.** Sei G=⊕_{c,p} W_{c,p} die direkte Summe der rohen reinen Rechtsgruppen (extern direkt, Dimension Σβ_c=24). Die Summenabbildung G→X ist surjektiv wegen W=X, hat also einen zehndimensionalen Kern J. Jeder wirkliche inaktive Ω liefert einen Gruppentupelvektor (x,y,x+y) in J, mit den drei tatsächlich benutzten Farb-Punkt-Gruppen. Nach Satz D hat die Abbildung der κ₀ Termkoordinaten auf diese Gruppentupel einen Kern von Mindestgewicht neun. Da κ₀≤11, kann dieser Kern höchstens eindimensional sein (Griesmer für zwei Dimensionen: 9+5=14).

**Folgerung (hergeleitet).** Für κ₀=11 erzeugen die inaktiven Gruppentupel J vollständig: die Abbildung hat Rang mindestens zehn, der Zielraum exakt zehn Dimensionen. Die einzige Gruppenrelation hat Gewicht neun, zehn oder elf. In der rohen Paarprojektion (x,y) geht höchstens Σ(β_c−w_c) Dimension verloren. Denn aus verschwindenden beiden Farbsummen folgt auch die dritte; innerhalb der drei externen Punktgruppensummen sind die Kernmaße genau β_c−w_c. Damit bei Σβ_c=24, Σw_c=23 wie im u=1-Rest: Paar-Rang mindestens neun und zugleich höchstens neun (alle Paare gehören zu {(x,y):x∈W₀,y∈W₁,x+y∈W₂}, Dimension Σw_c−14=9). **Bei κ₀=11, Σw_c=23: Paar-Rang exakt neun.** Die zwei Paarrelationen enthalten genau eine Gruppenrelation. Das sind neue Gleichheitsbedingungen an die tatsächlich gewählten inaktiven Ω, nicht bloß eine Kapazitätszahl.

**Hergeleitet.** Die Normalen der inaktiven Ω sind das lineare Bild ihrer Gruppentupel: auf einem Gruppeneintrag (c,p,x) bilde p⊗ℰ(x). Für eine inaktive Dreiergruppe ergibt die Summe
```
[p⊗p + q⊗q + (p+q)⊗(p+q)]⊗ν
= (p⊗q+q⊗p)⊗ν.
```
Die rechte Seite ist exakt (p∧q)⊗ν unter der injektiven alternierenden Tensor-Realisierung in Charakteristik zwei. Somit erzeugen alle inaktiven Normalen höchstens min(κ₀,10) Dimensionen. Insbesondere zählt die einzige Gruppenrelation auch als Normalenrelation. Bei k>0 kostet die gemeinsame Projektion der Gruppentupel höchstens f_k Dimensionen: jedes reine Recht im Projektionskern liegt tatsächlich in K₂, seine reine Klasse liegt in V∩(A⊗K₂)³, und sämtliche reinen Punktgruppen sind direkt. (Für die **Kreuzklassen modulo B^E** benutzt der Prüfer dagegen den sicheren Verlust 3k, nicht f_k: diese Kreuzklassen sind nicht selbst Unterräume von V auf K₂.)

**Hergeleitet. Aktivtest an einem festen U.** Hier werden die tatsächlichen Schlüssel und lokalen siebenpunktigen Labelgraphen gleichzeitig gehalten. Pro Schlüssel werden alle ν_b∈N aufgezählt, die die beiden KV-Rechte in U liefern. Ein Kandidat ergänzt in den drei Farb-Punkt-Gruppen denselben jeweiligen Vertreter (Recht,Label). Labelnull bzw. Differenz derselben Labels erzeugt ein reines Stück. Ein Kandidat wird verworfen, wenn er die bereits notwendigen Bildpreisschranken verletzt: pure Gruppendimension ≤β_c, Überschuss ≤β_c−w_c+k, Rechtsrang ≤w_c, Quotientenkernpreis ≤k, gemeinsame Tensor-Direktheit mit Verlust höchstens 3k. Für k=0 sind zusätzlich die Label- und Punktgruppen f₁-genau. Das ist bei k>0 eine Relaxation: nicht sämtliche neu eingefügten Werte werden roh gehoben.

**Hergeleitet.** Seien N_act die bereits gewählten aktiven Normalen, P_{c,p} die bereits erzwungenen reinen Bildstücke, a_rem noch nicht gewählte aktive Schlüssel. Notwendig pro Farbe:
```
rank(A∧U) ≤ dim(N_act + Σ_p p^⊥⊗Coeff(P_{c,p}))
                 + 2(β_c−Σ_p dim P_{c,p}) + a_rem.
```
Denn jedes tatsächlich gewählte inaktive Ω hat in der jeweiligen Farbe einen reinen Endpunkt, dessen Koeffizient ν zur Normalen (p∧q)⊗ν beiträgt. Jede zusätzliche reine Punktdimension liefert höchstens zwei neue Normalendimensionen. Der Test wird auf derselben Auswahl angewandt; zusätzlich gilt rank(A∧U)≤dim N_act+a_rem+min(κ₀,10).

**Hergeleitet. Inaktivtest.** Bei voller aktiver Wahl werden alle 42 linken Matrizen und ν∈N mit ausgerichteten Rechten in U erzeugt. Bei k≤1 muss ν≠0 sein: sonst sind beide rohen Rechte im höchstens eindimensionalen Kern, was einer inaktiven Rang-zwei-Belegung widerspricht (K4 und f₁). Für k≥2 wäre ν=0 zu erlauben. Verwerfe jeden Kandidaten einzeln, der den bereits erzwungenen Punkt-Rechts- und Quotientenpreisen widerspricht. Der maximale Spann der verbleibenden Kandidaten muss vier Bedingungen erfüllen:
1. gemeinsamer Normalenrang mit den aktiven mindestens rank(A∧U);
2. Kreuzklassen modulo der bereits erzwungenen reinen Tensoren haben Rang ≥κ₀−3k;
3. Gruppentupelrang ≥κ₀−1−f_k, wobei f₀=0;
4. Paar-Rang ≥κ₀−1−Σ(β_c−w_c)−2k.

Diese Bedingungen sind Oberraumtests; ein ausreichender Rang allein wählt noch keine gemeinsame Menge. Bei k=0 geht der Pilot weiter: dieselbe Kandidatenliste wird nach ansteigendem Index zu genau κ₀ verschiedenen inaktiven Ω ergänzt. Sie müssen die drei Punktgruppenpreise, die Normalenbilanz und K4 der bereits gewählten Kreuzklassen modulo sämtlicher bisher erzwungenen reinen Stücke gleichzeitig erfüllen. Kein doppeltes Kandidatenexemplar ist nötig wegen K4 und injektiver ℰ. Bei k=1 bleibt es beim Oberraumtest, da mehrere rohe Hebungen desselben Bildes vorkommen können.

**Nachgerechnet.** `pilot.py` und `length.py` setzen diesen zusätzlichen Längenpilot um. Er startet an gemeinsamen U-Modellen aus §3 und bewahrt die zugehörigen unteren Labelgraphen. Die Auswahl der aktiven Werte erfolgt rekursiv, mit Priorität für den Schlüssel mit den wenigsten noch zulässigen Werten. Knotenlimit 350 je konkretes U, höchstens vier vollständige Längenversuche je Auswahlzweig; ein LIMIT wird als Rest markiert. Er bearbeitet alle 31 u=1-Zweige, bei u=0 P≠Q bis zu vier Orbitvertreter am Sechserrand mit vorherigem PASS, bei P=Q bis zu vier Orbitvertreter mit vorherigem PASS. Sonstige Modelle sind ausdrücklich NOT-ENUMERATED. Kein Ausschluss beruht auf einer dieser Grenzen.


**Nachgerechnet.** Dieser Pilot verwirft weitere konkrete U-/Aktivmodelle an der Normalen- und Kreuzbilanz, aber **keine weitere ganze Auswahlzeile**. Bei u=1: 20 326 Suchknoten, 283 398 Verwerfungen an der Normalenbudget-Prüfung (das sind Kandidatenprüfungen, keine verschiedenen vollständigen Bäume), 19 127 am aktiven Punktpreis. Sechs Zweige bestehen die gelockerte gemeinsame Aktivwahl samt Inaktiv-Oberraumtest; 25 sind LIMIT. Die sechs PASS-Zeilen (alle k=1) sind:

| Originalzeile | Tatsächliche sieben aktive Schlüssel |
|---:|---|
| 13418 | 3, 71, 135, 144, 156, 180, 218 |
| 13423 | 3, 71, 135, 156, 167, 180, 218 |
| 13477 | 3, 99, 140, 161, 195, 200, 274 |
| 13552 | 3, 71, 135, 156, 172, 181, 218 |
| 13576 | 3, 16, 21, 34, 75, 168, 191 |
| 13585 | 3, 16, 21, 34, 168, 191, 221 |

Bei u=0 verschiedenpunktig sind 16 Auswahlzweige (vier Vertreter) zusätzlich mit LIMIT versehen, 1 840 nicht weiter aufgeführt; bei gleichen Punkten 96 (vier Vertreter) mit LIMIT, 3 168 nicht weiter aufgezählt. Es gibt keinen erhaltenen vollständigen Inaktiv-Lift im k=0-Pilot und keine Faktorliste. Insbesondere wäre es falsch, den negativen Ausgang am Normalenbudget bei vielen einzelnen Aktivkandidaten als vollständigen Ausschluss einer Maske zu lesen.

## 6. Endregister, kleinste Reste und der nächste Schritt

**Nachgerechnet.** Insgesamt 967 Restmasken und 5 151 Auswahlzweige. Die drei vollständigen Register `ref/pilot-u1-0.jsonl`, `ref/pilot-u0-0.jsonl`, `ref/pilot-u0-1.jsonl` enthalten die jeweiligen Originalzeilennummern, ursprünglichen Maskendaten, alle überlebenden Auswahlzweige mit h,k, Schlüsseln, Koeffiziententypen/Defekträumen sowie den Ausgang des Haupttests und Längenpiloten. Die Zeilennummern sind nullbasiert aus den ursprünglichen H5NB-Registern. `ref/summary.out` gibt die ausgeschlossenen Indizes, die geordneten Breitentypen und alle k-/Aktivzahl-Häufigkeiten.

| Register | Restmasken | k je Maske | Auswahlzweige / aktive Ω |
|---|---:|---|---|
| u=1 |31|11 nur k=0, 20 nur k=1|11 bzw. 20 bei 7 aktiven |
| u=0, P≠Q |120|64 nur k=0, 40 nur k=1, 16 beide | k=0: 632/260/48/4 bei 6/7/8/9 aktiven; k=1: 616/244/48/4 |
| u=0, P=Q |816| **ausschließlich k=0** | 2 832 bei 6 aktiven, 432 bei 7 aktiven |

**Nachgerechnet.** Alle erhaltenen Modelle haben h=5,n=r=1. Kein k≥2 bleibt irgendwo; bei gleichen Punkten verschwindet auch k=1 vollständig. Im u=1-Register sind es exakt die 34 ursprünglich nur k=1 erlaubenden Masken, die ganz fallen; die anderen 31 bleiben mit je einem einzigen Auswahlzweig. Das ist durch den Vergleich der beiden Indexmengen geprüft, nicht nur durch gleiche Kardinalität. Bei u=0 P≠Q bleiben acht Masken mit min β_c=6 (je vier in den beiden geordneten Breiten (6,10,8)/(6,9,8) und (10,6,8)/(9,6,8)). Der übrige Rest hat min β_c≥7.

**Genaue Hängestelle, hergeleitet.** Bei u=1 ist die Gleichheit κ₀=11 jetzt in *jeder* verbleibenden Zeile erzwungen. Aus §5 müssen die Gruppentupel also genau J von Dimension zehn und die Rechtspaare genau I von Dimension neun erzeugen. Das ist stärker als die bloße Höchstzahl elf. Für die sechs konkreten PASS-Zweige ist der Längenpreis bisher nur in der Form „es gibt eine gemeinsame aktive Bildwahl und genügend mögliche inaktive Erzeuger“ geprüft. Die Wahl der elf tatsächlichen inaktiven Ω mit *genau derselben* reinen Ergänzung und den tatsächlichen K4-Kreuzklassen ist nicht vollständig. Insbesondere dürfen die k=1-Modelle nicht durch einen k=0-Lift ausgeschlossen werden. Die 25 anderen Zeilen sind am Längenlimit geblieben. Auch die native Paketfertigstellung (bei u=0 zusätzlich Einzel-Y) und die 48 Paarglieder werden im Pilot nur über notwendige Oberraum- und Labelbedingungen, nicht als tatsächlich gewählte Faktorliste erfasst.

**Hergeleitet.** Bei u=0 verschiedenpunktig hängen noch k=0- und k=1-Lagen an der gemeinsamen Ergänzung; bei gleichen Punkten kann die weitere Rechnung auf injektive ℰ und h=5 eingeschränkt werden. Dort haben 2 832 der 3 264 Auswahlzweige die Sättigung κ₀=11. Für diese ist der ganze Inaktiv-Gruppenraum J zu erzeugen. Die Orbitkürzung auf dem jetzigen Modell erlaubt erheblich weniger Vertreter als das Zeilenregister (172 Haupttest-Orbiteingänge vor Ausschlüssen, einschließlich verschiedener Auswahlzahlen). Ein Volltest aller reinen Punktträger, aktiven ν und inaktiven Produkte für diese Vertreter wäre größer als die vorliegende Rechnung.

**Vermutet (gezielter Wiedereinstieg).** Ich würde zunächst nicht mehr U-Modelle aufzählen. Für die 31 u=1-Zweige bietet sich ein *vollständiger* Inaktivtest mit den beiden exakten Zielrängen 10 und 9 an, als Teilraum von J statt als Liste von elf frei nacheinander gewählten Ω. Die eine Gruppenrelation hat nur drei mögliche Gewichte. Man könnte deren Fano-Linienbelegung bis Symmetrie vollständig sammeln und dann erst die gemeinsamen Rechte-/Normalenwerte rekonstruieren. Bei u=0 P=Q gilt diese Sättigung bei 2 832 Zweigen und k=0, also ohne Rohkernel. Das ist derselbe neue Hebel in der leichteren Hebung. Keine dieser noch nicht ausgeführten Folgerungen wird als bereits geprüfter Ausschluss gezählt.

**Abbruch.** Drei Ansätze (affine Rohhebung, gemeinsamer Sieben-Ebenen-Schnitt mit Signaturen, tatsächlicher Längenpilot) durchgeführt; 298 Masken unter den benannten Eingängen verworfen. Die verbleibenden 967 stehen im Register. Es wurde bei keinem anderen Profil weitergerechnet.

## 7. Prüfer und unabhängige Gegenproben

**Nachgerechnet.** Der ZIP enthält nur die gegebenen JSONL-Register, die vier eigenen Prüfer aus H5NB (unverändert, Blob-Hashes abgeglichen), neue Programme und Referenzen. Keine Kopie fremder Berichte oder CLAUDE.md. Der POSIX-Lauf `PYTHONSAFEPATH=1 sh run.sh` benutzt höchstens zwei rechnende Prozesse parallel, Python 3 mit Standardbibliothek, cmp und sha256sum. Alle Stufenausgaben und Register werden byteweise verglichen. `ref/repo-blobs.txt` benennt den gelesenen Stand und die Blob-Hashes. Keine FLOP-/Solver-Negative, kein Zufall.

**Nachgerechnet.** Neben der vollständigen Registerrechnung drei kleine voneinander unabhängige Kontrollen:
1. Direkte Mengenaufzählung des Signaturraums einer tatsächlichen U_C-/Δ_f-Konfiguration; gemeinsames Paar von Signaturen statt zweier getrennt passender Werte (siehe §3).
2. Eichung aller 16 affinen Kernelkarten eines kleinen Bildraums, genau zwei normalisierte Orbits bei Bildrang drei.
3. Zwei unabhängige reine Punkttensoren mit demselben rohen rechten Vektor: reine Tensor-Direktheit allein ist erfüllt, f₁ verletzt. Der Prüfer muss den Fall verwerfen.

Der absichtlich verfälschte Aufruf `independent.py --false` lässt die zwei Signaturwerte einzeln zu; er erkennt damit den Widerspruch zur gemeinsamen Lösung und muss Rückgabecode 1 liefern. Run.sh verlangt diesen Code und vergleicht seine Referenzausgabe. Der vollständige Nachlauf aus einem frischen Verzeichnis mit gesetztem PYTHONSAFEPATH endete selbst mit Code 0 in 306,3 Sekunden (5 min 6 s), siehe ref/replay.time und ref/replay.out.
