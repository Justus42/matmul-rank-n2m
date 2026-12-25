Außerhalb der Stufen, ungeprüft, kein Status.

# Profil 14.3, H5 bei θ = 2 und 3: nichtbinäre Auswertung

Dot (OpenAI ChatGPT; genaue Modellversion nicht verifiziert), 25.12.2026.

**Lesestand:** [10e6231f63aeb09b2fb7caa60ff1f83f22397d96](https://github.com/Justus42/matmul-rank-n2m/commit/10e6231f63aeb09b2fb7caa60ff1f83f22397d96), laut Pfadhistorie erster Commit auf main mit Auftrag `erkundung/char2-allgemein/auftrag-chatgpt-14-3-h5-nichtbinaer.md`; am Elterncommit a22f3685ce6a34de56135c1d9c985dd6f9e53084 ist die Datei nicht vorhanden (HTTP 404). Nur gelesen, keine Repo-Änderung.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| u=1, θ=3: **alle 26 162 nichtbinären Masken ausgeschlossen** | hergeleitet, nachgerechnet | H5, unter (IH₁₄) und den angegebenen Rahmen-Eingängen; keine Annahme k_H=12, keine Gradannahme |
| u=0, θ=2: 5 340 von 6 540 ausgeschlossen, **1 200 verbleiben** | hergeleitet, nachgerechnet | 1 008 gleichpunktige, 192 verschiedenpunktige Masken |
| u=1, θ=2: 443 von 508 ausgeschlossen, **65 verbleiben** | hergeleitet, nachgerechnet | ein skalarer Keilkoeffizient; h=5 oder 6; k=0,1,2,3 nach Zeile |
| **Neunerpreis auch für k=3:** κ₀≤11, damit ≥6 bzw. ≥7 aktive Ω | hergeleitet, nachgerechnet | β=24, W=X, alle β_c−w_c≤1; keine Binarität der Auswertung |
| **Gemeinsamer Schnitt im Koeffizientenerweiterungsraum**, auch wenn C nicht in M_bin liegt | hergeleitet, nachgerechnet | beliebige minimale Grade, alle sieben Ebenen gleichzeitig; u=1, θ=3 ist die tragende Anwendung |
| Gemeinsame normalisierte Bildraumhebung (kleiner Pilot) | nachgerechnet | 88 weitere Zweige u=0, 34 u=1 verworfen; keine weitere ganze Maske. LIMIT bleibt erhalten. |

**Hergeleitet und nachgerechnet.** Der wesentliche neue Schluss ist nicht eine Verschärfung der Radius- oder Schlüsselkappung: In der Ergänzung des Keilkoeffizientenspanns müssen **dieselben drei linearen Signaturen je äußerer Rechtskoeffizientenrichtung** alle sieben Kontraktionen erfüllen. Bei θ=3 und einer skalaren Keilkoeffizientenrichtung ist schon der notwendige gemeinsame Sechsraum leer. Bei mehreren Richtungen reicht ein Dimensionspreis, der ausdrücklich erlaubt, dass ein Teil der Keilkoeffizienten außerhalb von M_bin liegt. Die übrigen Masken sind keine behaupteten tatsächlichen Verfahren.

## 1. Eingänge und Notation

**Übernommen.** Pfade mit Präfix `CA=` `erkundung/char2-allgemein/`, `MS=` `erkundung/moonshots/claude/`:
- H5 = CA/chatgpt-14-3-h5.md §§1,3–6 (Rahmen, W=X, Neunerpreis Satz D, Register, geordnete Schlüssel, Quotientenpreise, k_H≥12−u).
- H4N = CA/chatgpt-14-3-h4-nichtbinaer.md §§1.1–4 (reiner Relationspreis, Koeffiziententypen, affine Rechtskarten und gemeinsamer Schnitt als Vorbild); H4N ist laut Auftrag nicht gegengelesen. Der H4-Rohlift wird hier nicht als Eingang benutzt.
- CA/chatgpt-14-3-theta-zwei-binaer.md §§1–3 und CA/antigravity-gegenlesung-theta-zwei.md (binärer Teil ist außerhalb dieses Auftrags).
- SK = MS/opus-satz-k-d-allgemein.md §§2–3, insbesondere K4 (Unabhängigkeit der inaktiven Kreuzklassen) und Satz D.
- TZ = MS/opus-theta-zwei-allgemein.md §§2.1–2.3 (KV, KM), §3 (Q).
- FTZ = MS/fable-theta-zwei.md §§2–3,6–7 (G2, Normalensatz N, Länge), OTZL = MS/opus-theta-zwei-laenge.md §§1–3,5 (Satz P als Gleichung als Vorbild; er wird für H5 mit θ=3 **nicht** übernommen).

Die gelesenen Repo-Dateien und Eingangsregister sind durch Git-Blob-Hashes in ref/repo-blobs.txt und SHA256 in ref/input.sha256 bezeichnet. Die drei JSONL-Eingangsdateien sind mit den archivierten H5-Registern bytegleich nachgerechnet. Kein R₂(14) als Eingang; (IH₁₄) wie im Auftrag.

**Übernommen.** A=F₂³, X=F₂¹⁴, F=F₂(z), E=A⊗X; B=⊕B_c sind die reinen Pfade im Klassenraum V von Dimension 27, β=24 und B^E=ΣB_c direkt in E. W_c rechter Spann von B_c, W=ΣW_c=X. Ein Verfahren der Länge 69 hat 48 Paarglieder, drei Y eines Dreierpakets am P, 17+u Ω und bei u=0 ein Einzel-Y am Q mit Nullfarbe 2. Die drei Defektbits sind a=(a₀,a₁,b), a₂=a₀+a₁. Die lokale Labelabbildung ist
```
t_c(a) = a_c + [e_c=1] b + 2[e_c=2] b
```
in der Bitdarstellung von F₂²; der Ausdruck bedeutet XOR. Bei u=0: e=(2,2,0), Q₀=Q₁=Q und Q₂=0. Bei u=1 ist Q=(1,2,3), und die Zusatz-Ω hat tatsächlichen Schlüssel (Q,4). Alle Ordnungen der Farben werden durch die geordneten Register erfasst. Sei ℰ:X→A_F⊗M die universelle Auswertung, dim_F M=4, N=M_bin=Σ_f fℰ(X), U=ℰ(X), k=dim kerℰ. Es gilt k≤2+u und dim₂ U=14−k. Lemma S liefert f_j≤2j−1 bei 1≤j≤11, f₁₂≤22, f₁₃≤24. Die Längen der Ausgabeklassen und Quotientenpreise sind 17+u wie in H5 §1.

**Übernommen.** KV: Für Ω mit (p,q,p+q)=ℓ gibt es eindeutig N_b, ν_b mit
```
ℰ(x)=p⊗ν_b+ε₀ N_b, ℰ(y)=q⊗ν_b+ε₁ N_b,
W_c(b)=ℓ_c∧N_b, ε₂=ε₀+ε₁.
```
W_c bezeichnet hier den **gewichteten Keil** (nicht den gleich bezeichneten reinen Rechtsspann; im Folgenden eindeutig durch Argument b). Für f∈A*∖0 sei Δ_f der Spann der tatsächlichen ε_c N_b mit c der einzigen inneren Farbe eines Ω außerhalb ker f. KM liefert A⊗f(U)⊆U+Δ_f. Für inaktive Ω gilt N_b=0. Nach N spannen die Normalen (p∧q)⊗ν_b aller Ω den Raum A∧U.

## 2. Ansatz 1: Länge über den reinen Relationscode, auch bei k=3

**Hergeleitet.** Alle 33 210 Eingangszeilen haben 0≤β_c−w_c≤1 (das gilt auch für die acht Zeilen mit Gesamtüberschuss zwei). Ich zeige, dass die reinen Punktgruppen B_{c,p} in jeder Farbe direkt sind, ohne ℰ binär und ohne k≤2 vorauszusetzen.

Sei Σ_p p⊗w_p=0 eine gruppierte reine Punktrelation. Wegen Ausrichtung gilt ℰ(w_p)=p⊗α_p. Die einzige nichttriviale Relation der sieben Fanoquadrate p⊗p ist deren Gesamtsumme. Also α_p=α für alle sieben p. Die Relation Σp⊗w_p=0 ist äquivalent zu einer affinen Rechtskarte w_p=d+Jp: Diese Karten erfüllen die drei skalaren Gleichungen und haben vier Parameter je Rechtskoordinate, genau die Dimension des Kerns.

* α≠0: Die sieben Bildtensoren p⊗p⊗α haben Rang sechs. Die zugrunde liegenden Rechte haben Rang höchstens vier, weil sie eine affine Karte sind. Ergänzt man sechs unabhängige Tensoren zur reinen Basis B_c, so folgt β_c−w_c≥6−4=2, Widerspruch.
* α=0: w_p liegen in K₂. Aus f₁≤1 folgt, dass die nichtnulligen w_p paarweise verschieden sind. Für k≤2 ist keine nichttriviale affine Karte dieser Art möglich. Für k=3 muss J Rang drei haben: Eine affine Karte von Rang 0,1 oder 2 wiederholt auf den sieben Punkten einen Nichtnullwert, sofern sie nicht identisch null ist. Nach einem Basiswechsel im rechten Kern ist die Karte p↦p+d. Bei d=0 haben die Punktprodukte Rang sechs, bei d≠0 Rang fünf. Die Rechte haben Rang drei. Auch hier folgt β_c−w_c≥5−3=2, Widerspruch.

**Nachgerechnet.** Independent.py zählt die affinen Karten im Kern durch direkte Binärmengen-Spans aus, ohne den bas()-Eliminator des Hauptprogramms. Bei k=1,2 gibt es keine Nichtnullkarte mit verschiedenen Nichtnullwerten, bei k=3 exakt 1 344 (168·8); der kleinste Tensor-/Rechtsrangüberschuss ist zwei. Damit ist die Direktheit für alle vorliegenden Zeilen hergeleitet.

**Hergeleitet.** Die inaktiven Paare (x,y) leben im Raum x∈W₀, y∈W₁, x+y∈W₂, Dimension Σw_c−14, weil W=X. Jede Paarrelation liefert Gruppensummen in den Kernen der drei Abbildungen ⊕_p W_{c,p}→W_c. Wegen der eben hergeleiteten Punktdirektheit haben diese Kerne zusammen Dimension Σ(β_c−w_c). Der gruppennullige Relationscode aus H5 Satz D hat damit Dimension mindestens κ₀−(24−14)=κ₀−10. Sein Mindestgewicht ist neun (Satz D benutzt K4 und f₁≤1, nicht Binarität von ℰ). Griesmer verlangt bei κ₀≥12 eine Länge Σ_{i=0}^{κ₀−11}⌈9/2^i⌉>κ₀ (für alle κ₀=12,…,18 nachgerechnet, auch unmittelbar aus 9+5 und den folgenden positiven Summanden). Daher κ₀≤11. Die Mindestzahl tatsächlicher aktiver Ω ist **6+u**, auch bei nichtbinärer ℰ und k=3.

**Nachgerechnet.** Check.py zählt alle Teilmengen der vorhandenen Schlüssel, verlangt in jeder linken Lage unabhängige Defektbits und bei u=1 den tatsächlichen Zusatzschlüssel. Die Klassenquotientenränge werden auf derselben Auswahl geprüft: je Farbe mindestens max(0,17+u+β_c−3w_c), aus H5 §1 mit dem dortigen b-Korrektor. Kein Schluss aus einer bloßen Kapazitätszahl, wenn die Auswahl die Rangprüfung nicht besteht.

### 2.1 Lokale affine Labelkarten

**Hergeleitet.** Für eine Auswahl und Farbe c seien L_p die lokalen Labelräume, erzeugt von den nativen einfachen Paket-/Zusatzlabels und den ausgewählten aktiven Labels am p. Für jedes r=(t_p)∈⊕L_p mit Σ_p t_p=0 wähle linear einfache Vertreter und ziehe eine lineare gruppierte Zerlegung des reinen Pfades ab. Die sieben rechten Werte v_p(r) erfüllen Σp⊗v_p(r)=0, sind also affine Karten. Ihre gewichteten Keile sind die Keile der Labels t_p. Für eine skalare Koeffizientenkoordinate gibt es 4096 affine Karten; jedes Keilmuster im Bild hat genau zwei Lifts, verschieden um p↦p. Eine feste lineare Sektion ist durch die erste Koordinate des Wertes an p=1 null gegeben.

Für ein nichtnulliges r gibt es mindestens zwei nichtnullige Labelstellen. Die labelnulligen Stellen mit nichtnulligem (gegebenenfalls weiter projizierten) Bildwert sind reine, unabhängige Tensoren, nach dem Relationspreis oben. Ihre Rechte spannen höchstens den Rang der affinen Punktzeilen (p,1). Also notwendig:
```
β_c−w_c ≥ |P₀| − rank{(p,1): p∈P₀}.
```
Alle Relationen werden mit **derselben linearen Karte** ν:R_L→Koeffizientenraum getestet, nicht einzeln. Für diese erste Prüfung darf man die Auswertung je Farbe mit einer binären Retraktion auf den Spann ihrer bekannten Keilkoeffizienten projizieren; das kann erzwungene Nichtnullwerte nur löschen. Check.py prüft in dieser Relaxation sämtliche Kombinationen über einer Basis von R_L. Die Prüfung bringt auf den nach §2 zulässigen Teilmengen noch keine ganze zusätzliche Maske zum Fall; sie ist aber notwendig für den vollständigen gemeinsamen Vergleich in §3.

## 3. Ansatz 2a: u=0, gemeinsamer Verdrehungsschnitt

**Hergeleitet.** Definiere D den binären Spann der *gewichteten* Keilkoeffizienten nach gemeinsamer Skalierung um ε₀, C=D+z'D mit z'=ε₁/ε₀ (also ein transzendentes Element; die Variable heißt in der Registerkodierung z). Dann ε₂/ε₀=1+z'. Schreibe n=dim₂ D, d=dim₂ C, r=dim_F FC. Bei u=0 gehört C zu N: Die Paketkeile treten in allen drei Farben, die Einzel-Y-Keile in den ersten beiden auf; die dritte skalierte Richtung ist deren Summe. Für jede Ebene durch P,Q gilt N=f(U) nach dem äußeren reinen Spannargument H5 §5. Somit h=dim N∈{5,6} nach dem Register.

**Hergeleitet (Wachstumslemma).** Es gilt d−r≥n. Die Abbildung D→(D+z'D)/D durch Multiplikation mit z' hat Rang d−n. Eine Basis ihres Kerns, also n−(d−n) unabhängige Richtungen, liefert F-lineare Relationen zwischen den n binären Basisvektoren von D: z'v_i=w_i∈D. Die Relationen sind über F unabhängig, denn die Leitkoeffizienten v_i sind binär unabhängig (ein entsprechender Minor hat nichtnulligen Leitkoeffizienten). Also r≤d−n. Weil N über F ganz M erzeugt, h≥4+d−r≥4+n. Folglich n≤2.

**Hergeleitet.** Die vollständigen Koeffiziententypen sind daher:
- n=1: d=2,r=1.
- n=2,F-unabhängig: d=4,r=2.
- n=2,F-abhängig: zwei verschiedene binäre Zweiebenen der Form ⟨γ,z'γ⟩. Falls sie sich schneiden, ist der Quotient ihrer Erzeuger einer der sechs Quotienten *verschiedener* Nichtnullwerte von ⟨1,z'⟩, d=3,r=1. Andernfalls d=4,r=1 und h≥7, unmöglich. Die beiden Ebenen können nicht zusammenfallen, weil F₂(z') keine nichttrivialen Einheitswurzeln enthält.

Die Registereinträge g₁,g₂,δ₁,δ₂ legen ihre binären Relationen fest. Die sechs Schnittmodelle werden mit der im Register gegebenen relativen Skalierung abgeglichen. Check.py setzt danach jede der tatsächlichen skalaren Keilrichtungen in denselben Koeffizientenraum ein, bestimmt N_b durch p∧N_b=W₀,q∧N_b=W₁ (dritte Farbe separat kontrolliert), und berechnet die Defektspannen für alle Normalen f durch P,Q. Es wird keine Grad-eins-Annahme gemacht; bei h=6 und n=1 darf im F-Keilraum eine dritte binäre Koeffizientenrichtung vorhanden sein.

**Hergeleitet.** Nach Satz Q, mit M_σ=F·C und N∩M_σ=H, h₀=4−r, zerfällt N=N₀⊕H binär und U projiziert voll auf A⊗N₀. Also
```
dim U_σ = 14−k−3h₀,
U_σ + Δ_f = A⊗H             (D1, f durch P,Q).
```
Es folgt dim Δ_f≥3h−14+k. Für jede Auswahl und jeden möglichen k wird die tatsächliche, nicht eine maximal erlaubte, Schlüsselmenge eingesetzt.

**Hergeleitet.** Für die gemeinsamen affinen Rechtskarten aus §2.1 werden nun alle ν:R_L→N ausgewertet. Sei R_low der gemeinsame Spann der Bildrechte aus allen drei Farben (die jeweiligen rechten Quotientenabbildungen werden ebenfalls auf Linearität modulo höchstens k zusätzliche Kerndimensionen geprüft). Dann gilt mit L_low=R_low∩(A⊗H)⊂U_σ notwendig
```
dim L_low ≤ 14−k−3h₀,
rank(Δ_f mod L_low) ≥ 3h−14+k für jedes f.        (D2)
```
Für die erzwungenen reinen Punktbildräume gilt Σ dim P_{c,p}≤β_c je Farbe; ihr Überschuss zum gemeinsamen Rechtsspann ist höchstens β_c−w_c+k. Außerdem ist Σ_{c,p}dim P_{c,p} minus Rang ihrer gemeinsamen Punkttensoren höchstens 3k, wegen der tatsächlichen Direktheit von B^E.

**Hergeleitet.** Bei einem beobachteten Rechtsraum J⊂U werden die drei unteren Graphen auf A⊗J geschnitten und die Labeltupel auf die wirkliche dreidimensionale Klasse D=im(a↦(t_c(a))) restringiert. Ein solcher Bildvektor hebt in V über ℰ⁻¹(J), also verlangt Lemma S den entsprechenden f_j-Preis für j=dim J+k. In Common.py werden der beobachtete gesamte Rechtsspann, die Farbrechte und die von beobachteten Richtungen erzeugten Geraden bzw. Ebenen geprüft. Die Konstantenkoordinaten der dritten Farbe werden bis auf GL(N₀) normalisiert; die beiden anderen bleiben vollständig unnormalisiert. Eine Transformation wird auf allen drei Farben zugleich verstanden. Der Code lässt bei einer Grenze von 25 000 gemeinsamen Graphkombinationen jeden unentschiedenen Zweig bestehen; in diesem Lauf wurde die Grenze in keinem erhaltenen Zweig erreicht.

**Nachgerechnet.**

| u=0 | Eingang | nach Koeffizientenwachstum, Schlüsseln, lokaler Affinität und D1 | nach gemeinsamem Graphschnitt D2 |
|---|---:|---:|---:|
| P=Q | 4 496 | 1 104 | 1 008 |
| P≠Q | 2 044 | 240 | 192 |
| gesamt | 6 540 | 1 344 | 1 200 |

776 Masken fallen bereits am Wachstum, 4 420 am Schlüsselauswahltest; unmittelbar nach der ersten Stufe bleiben 18 272 Auswahl-/Koeffizientenzweige. Der gemeinsame Graphschnitt verwirft weitere 144 Masken und sämtliche h=6-Zweige. Von 12 000 verschiedenen gemeinsamen Testlagen sind 4 528 bei einer zulässigen unteren Graphkombination angehalten (Existenz eines **unteren** Graphen, noch kein Heben). Die übrigen liefern keine solchen Graphen. Zähler der Verwerfungen auf Graphkombinationsebene: 80 841 D2-Quotient, 64 530 D2-Dimension, 16 Rechtscuts. Auf Maskenebene bleiben 7 216 Auswahlmodelle, sämtlich h=5,r=1,n=1.

## 4. Ansatz 2b: u=1, die Koeffizienten außerhalb des tatsächlichen Rechtsraums nicht verlieren

**Hergeleitet.** Bei u=1 bilden die scalar-normal records in uone-nonbin die Zeilenräume der Keilkoeffizienten der gewichteten s,t₀,t₁ mit t₂=t₀+t₁. Wähle eine binäre Basis dieser Zeilenräume; ihre zugehörigen Koeffizienten γ_i in F·M sind binär unabhängig. Die Dimension n ist höchstens drei im Register. Die tatsächlichen Beziehungen zwischen γ_i und z'γ_i sind genau ein binärer Raum
```
J = {(a,b): Σ a_i γ_i + z' Σ b_i γ_i=0} ⊂ F₂^(2n).
```
Die Projektionen auf a, b und a+b sind injektiv und dim J≤n−1 nach §3. Also genügt es, alle solchen J aufzuzählen (einige können F-unrealisierbar sein; diese werden nicht zusätzlich ausgeschlossen). Man arbeitet im binären Raum C=F₂^(2n)/J mit d=2n−dim J, in dem die drei Skalierungen der i-ten Richtung die Klassen (e_i,0), (0,e_i), (e_i,e_i) sind. Die F-Dimension von FC ist höchstens r_max=n−dim J nach demselben Leitkoeffizientenargument. Enumeriert: 1, 7, 225 formale Beziehungstypen für n=1,2,3.

**Wichtig, hergeleitet.** C muss hier **nicht** in N liegen. Bei einer Zusatz-Ω kann ein Vielfaches des gemeinsamen N_b durch den parallelen Anteil p⊗ν_b verdeckt werden. Deshalb ist die unveränderte H4-Annahme N=M_f oder C⊂N im allgemeinen u=1-Fall nicht zulässig. Setze C₀=C∩N und N'=N+C, beide binär. C₀ enthält:
1. die Koeffizienten der drei einfachen, ungewichteten Paketkeile ε_c s;
2. für **jeden tatsächlichen aktiven Schlüssel** alle Werte f(ε₀ N_b)+g(ε₁ N_b), sofern f(p)=g(q). Denn die ν_b-Anteile der beiden Auswertungsformeln heben sich dann auf. Hier sind f,g beliebige binäre Formen, auch null.
Nenne V_vis den daraus berechneten binären Spann. Im speziellen Fall n=1 ergibt die Rechnung stets V_vis=C (also C₀=C), nicht aber allgemein. Ein tatsächlicher Dreierfall mit dim V_vis=5<d=6 ist in §7 dokumentiert.

**Hergeleitet, neuer gemeinsamer Quotientensatz.** Für jede binäre Form f gilt KM, und Δ_f⊂A⊗C. Setze Δ=Σ_f Δ_f. Summation über alle sieben f gibt
```
A⊗N ⊆ U+Δ ⊆ U+A⊗C.
```
Daher projiziert U voll auf A⊗(N'/C). Sei v=dim(N'/C)=dim(N/C₀) und U_C=U∩(A⊗C). Dann
```
v ≥ 4−r_max,   dim U_C = 14−k−3v,
U_C ⊂ A⊗C₀,   A⊗C₀ ⊂ U_C + (Δ ∩ A⊗C₀).        (KMC)
```
Der letzte Einschluss ist die Summeninklusion, geschnitten mit A⊗C₀; U_C⊂A⊗C₀ folgt, weil U⊂A⊗N. Der rechte Defizitpreis ist damit
```
0 ≤ 14−k−3v ≤ 3 dim C₀,
3 dim C₀−(14−k−3v) ≤ dim(Δ∩(A⊗C₀)).
```
Uone.py zählt für n≥2 alle binären Oberräume C₀⊇V_vis in C und alle v zwischen max(0,4−r_max) und ⌊(14−k)/3⌋. Δ aus sämtlichen wirklichen Schlüsseln wird erst gebildet, dann mit A⊗C₀ geschnitten. Kein F-abhängiger Spaltenkoeffizient wird fälschlich als unabhängige Bildrichtung behandelt; auch der Fall C₀≠C wird vollständig in der Relaxation geprüft. Für jeden n≥2-Zweig des θ=3-Registers scheitert bereits KMC. In dieser Stufe wird keine Behauptung über die Existenz eines gemeinsamen Bildlifts in größeren d benötigt.

### 4.1 Vollständiger gemeinsamer Sechsraumtest bei n=1

**Hergeleitet.** Nun ist C₀=C und d=2. Δ⊂A⊗C. Also gilt U_C+Δ=A⊗C, und für jedes f
```
A⊗f(U_C) ⊂ U_C+Δ_f.                         (UC1)
```
Da h≥5 und 3h−14+k≤dim Δ≤6, ist h∈{5,6}. dim U_C=14−k−3(h−2), und es werden **alle** binären Teilräume dieser Dimension im Sechsraum A⊗C aufgezählt (RREF). Für h=5 muss rank_F U_C≥2 sein: Der Quotient M/FC hat Dimension drei, die übrigen drei binären Koeffizientenrichtungen sind dort F-unabhängig, und ℰ hat generischen Rang ≥11. Bei h=6 wird dieser F-Rangfilter nicht angenommen. Zusätzlich fordert Satz N
```
3(h−2)+dim(A∧U_C) ≤ 18.
```
Der erste Summand entsteht im vollen Quotienten A⊗(N/C).

**Hergeleitet.** Für jede verbleibende Wahl U_C sei Q=(A⊗C)/U_C. Da U auf A⊗(N/C) surjektiv projiziert, kann für jede äußere Koeffizientenrichtung ν̄ ein lineares Tripel L:A→Q angegeben werden: Die Liftwerte der drei Basisvektoren p⊗ν̄ haben C-Anteile c_p modulo U_C; L(p)=[c_p]. Wird KM auf den Lift p⊗ν̄+c_p angewandt, muss für alle f und alle a,p∈{1,2,4} gelten
```
a⊗f(c_p) + f(p)c_a ∈ U_C + Δ_f.              (UC2)
```
Die Bedingung hängt nicht von der Wahl der Repräsentanten ab, gerade wegen UC1. Sie ist ein **gemeinsames lineares System** für die drei Werte L(1),L(2),L(4). Es ist kein System mit jeweils unabhängigem L je Ebene. Sei S_L sein Lösungsraum. Das wirkliche Bild der linearen Zuordnung ν̄↦L liegt in S_L. Für jeden ausgewählten Ω-Schlüssel mit (p,q) und rekonstruierter N_b muss demnach lösbar sein:
```
[ε₀N_b] = L(p) + [p⊗ν_C],
[ε₁N_b] = L(q) + [q⊗ν_C],       L∈S_L, ν_C∈C. (UC3)
```
Hier wird nur im Quotienten Q gerechnet. Dass die verschiedenen Schlüssel in demselben tatsächlichen Teilraum von S_L liegen müssen, wird in diesem ersten Test gelockert (jeder darf das gesamte S_L benutzen). Falls also schon UC3 nicht lösbar ist, gilt der Ausschluss ohne einen zusätzlichen Rangpreis.

**Nachgerechnet.** Mit 508 bzw. 26 162 Zeilen als Eingang ergibt sich:

| u=1 | Eingang | tatsächliche Schlüsselzahl und lokale Affinität | KMC bzw. UC1–UC3 |
|---|---:|---:|---:|
| θ=2 | 508 | 65 | 65 |
| θ=3 | 26 162 | 8 140 | **0** |

Die 8 140 θ=3-Restmasken des ersten Tests haben n=1 in 5 116 Fällen, n=2 in 2 592, n=3 in 432. Bei n≥2 scheitert KMC auch für die möglichen echten Teilräume C₀≠C. Bei n=1 sind alle Kandidaten im Sechsraum mit denselben Δ_f und UC1–UC3 leer; auch k=3 wird getestet. Ein abgedeckter konkreter gemeinsamer Sechsraum ist in §7 vollständig gegeben. Beide Resultate sind **ohne** Verwendung von Satz P (dessen Voraussetzungen bei θ=3 nicht vorliegen) und unabhängig von einer Behauptung über die Minimalgrade.

### 4.2 Kleineres Zertifikat speziell für θ=3

**Hergeleitet / nachgerechnet.** Für θ=3 lässt sich der tragende Test wesentlich verkürzen. Bei n≥2 genügt schon der schwächere, auf C₀-freie Ungleichung reduzierte KMC-Preis

```
3 dim V_vis − 14 + k + 3(4−r_max) ≤ dim Δ.
```

Das folgt aus dim C₀≥dim V_vis, v≥4−r_max und dim(Δ∩A⊗C₀)≤dim Δ. Die linke Seite übersteigt bei **allen** formalen Modellen die rechte Seite um mindestens zwei. Der gesonderte Prüfer theta3_short.py vergleicht 784 verschiedene (Keil-/Schlüsselauswahl,k)-Eingänge und 29 904 Beziehungstypen mit dieser einfachen Ungleichung. Die vollständige Histogrammausgabe steht in ref/theta3-short.out. Eine Aufzählung U_C oder C₀ ist hierfür nicht nötig.

**Nachgerechnet.** Bei n=1 und θ=3 genügt UC1 allein: Mit direkten Mengenspänen statt Basiskodierungen bleiben nur **40 verschiedene gemeinsame Ebenengeometrien** (20 bei h=5,k=0 und 20 bei h=5,k=1); h=6 und die anderen k fallen schon am Gesamtrang. Über alle 40 Geometrien gibt es 960+5 120=6 080 Kandidaten U_C mit U_C+Δ=A⊗C. Der unabhängige Prüfer zählt die Annullatorgeraden und -ebenen direkt auf (ohne den RREF- oder Signaturlöser) und prüft die sieben Inklusionen UC1 als unmittelbare Mengeninklusion. **Null** Kandidaten erfüllen sie. Insbesondere braucht θ=3 weder UC2/UC3 noch einen Normalenrangfilter noch den Bild-Brent-Lift. Der kurze separate POSIX-Prüfer run_short.sh regeneriert die Schlüsselregister und vergleicht dieses kleinere Zertifikat. Dieser kurze Lauf endete mit Rückgabecode 0 in 31 Sekunden. Dies ist der bevorzugte Wiedereinstieg für eine spätere Formalisierung.

## 5. Ansatz 3: eine gemeinsame Bildraumhebung, begrenzter Test

**Hergeleitet.** Bei d=2 liefert §4.1 den Lösungsraum S_L. Für einen **gemeinsamen** Bildraum U muss es eine lineare Abbildung N/C→S_L geben. Scherungen der äußeren Koeffizientenrichtungen in C erlauben es, die Tripel p↦[p⊗ν_C] abzuziehen. Bis auf GL(N/C) und diese Scherungen ist das Bild der verbleibenden Abbildung genau ein Teilraum T≤S_L/(Scherungen) von Dimension höchstens h−2. Das ist eine exakte Symmetriereduktion der binären Bildräume, keine Annahme an ihre F-Minimalgrade. Wähle eine Basis von T, hebe sie linear in S_L, setze die übrigen äußeren Koeffizientenrichtungen auf null. Zusammen mit U_C ergibt das einen Kandidaten für U der Dimension 14−k.

**Hergeleitet.** Für jeden so gewählten Bildraum werden die folgenden notwendigen Bedingungen geprüft:
- N: Rang A∧U≤17+u. Weil W=X (H5 §1), müssen die reinen Bildrechte p⊗ν∈U den ganzen Raum U spannen. Das **maximale** reine Punktbild in A⊗U muss Rang ≥24−3k haben (B^E von Dimension 24, Auswertungskern 3k).
- Die drei tatsächlichen Paket-Y am P und bei u=0 das einzelne Y am Q müssen die jeweiligen ungewichteten Keilwerte in U besitzen. Pro Y mit Nullfarbe wird auf den beiden sichtbaren Rechten ein lineares Gleichungssystem ausgewertet. Der ganze affine Lösungsraum wird für den folgenden Spann benutzt; ein tatsächliches Y ist nur eine Wahl darin.
- Für jeden tatsächlichen aktiven Ω-Schlüssel werden alle ν∈N gewählt, deren beide durch KV bestimmten Rechte in U liegen. Für jedes inaktive Ω werden die 42 linken Lagen und ν mit beiden reinen Rechten in U erfasst. Es wird nur der mögliche maximale Normalenspann aus diesen Familien benutzt. Insbesondere muss sein Rang, zusammen mit den höchstens |S| tatsächlich gewählten aktiven Normalen, den Normalenrang erreichen. Gleiche geometrische aktive Schlüsselwerte werden bei der Anzahl nicht zusammengezogen, wenn verschiedene Defektbits vorhanden sind.
- Der **maximale** Spann der Bildprodukte in (A²)⊗(U²), aufgebaut aus allen zulässigen reinen Y, den affinen Paket-Y-Familien und den zulässigen aktiven und inaktiven Ω-Familien, muss die gesamte Bild-Brent-Zielmenge τ(A⊗U) enthalten. Der Test überprüft exakt die binäre Inklusion im Bild, nicht die tatsächliche Rohzerlegung. Auch k>0 ist damit eine sichere Relaxation.

**Hergeleitet.** Symmetrie: GL₃(F₂) wirkt zugleich auf alle linken Punkte und den ersten A-Faktor der Rechte; Normalen/Keile und Ebenenformen transformieren kontragedient (Determinante eins). Alle sieben Δ_f, die tatsächlichen Schlüssel mit Multiplizität, die Y-Keile und die obligatorischen Ebenen werden gemeinsam kanonisiert. Plane.py benutzt diese Symmetrie, untersucht sämtliche U_C und anschließend die Teilräume der Signaturquotienten in RREF-Reihenfolge bis zu 500 normalisierten U-Modellen pro Geometrie. Ein vorzeitiges Auffinden eines die *notwendigen* Tests bestehenden U behält den Zweig; ein LIMIT behält ihn ebenfalls. Ausschluss nur nach vollständigem Ausschöpfen. Bei u=0 wurde dieser teurere Pilot nur für min β_c=6 (16 Masken nach §3) durchgeführt, die anderen Zeilen sind ausdrücklich NOT-ENUMERATED. Bei u=1 alle 65 θ=2-Zeilen. Die übrigen h=6/n≥2-Zweige waren zuvor bereits am jeweiligen notwendigen Test verworfen worden, soweit in der Restliste nicht vorhanden.

**Nachgerechnet.** u=0: 456 geprüfte Auswahlzweige am Sechserrand, davon 88 vollständig verworfen, 280 mit einem zulässigen Bildraummodell und 88 LIMIT. Keine weitere ganze Maske. u=1: von 221 Auswahlzweigen 34 vollständig verworfen, 31 PASS und 156 LIMIT. Auch hier keine weitere ganze Maske. PASS meint nur, dass die genannten notwendigen Spann- und Normalenbedingungen erfüllt sind, **nicht** ein Verfahren der Länge 69. Die eigentliche Wahl der 17 bzw. 18 Ω, der reinen Punktgruppen und aller Paarprodukte mit ihren gleichzeitigen Rohrechten ist noch nicht enthalten. Die 500er-Grenze ist kein Ausschlussgrund.

## 6. Endregister und Hängestelle

**Nachgerechnet.** Die vollständigen verbleibenden Zeilen mit tatsächlichen Schlüsselauswahlen, Koeffizientenmodellen, h,k und Suchmarke sind in ref/rest-u0.jsonl und ref/rest-u1.jsonl. Die Originalzeilennummern sind nullbasiert und beziehen sich auf die jeweils genannte Eingangsdatei; Zeilen mit mehreren Symmetrie-/Koeffizientenzweigen werden nicht gezählt, als ob sie unabhängige Verfahren wären.

| Register | Eingang | Verworfen | Rest | Restzweige |
|---|---:|---:|---:|---:|
| u=0, P=Q | 4 496 | 3 488 | 1 008 | 4 128 |
| u=0, P≠Q | 2 044 | 1 852 | 192 | 3 000 |
| u=1, θ=2 | 508 | 443 | 65 | 187 |
| u=1, θ=3 | 26 162 | 26 162 | 0 | 0 |
| Summe | 33 210 | 31 945 | 1 265 | 7 315 |

**Nachgerechnet.** u=0: Alle 1 200 Masken ausschließlich h=5, r=n=1. Bei gleichen Punkten 912 nur k=0, 96 k=0/1; bei verschiedenen 64 nur k=0, 120 k=0/1, acht k=0/1/2. Die Breiten stehen vollständig in ref/summary.out, hier gruppiert:

| β und w (bis auf Wechsel der zwei sichtbaren Farben) | P=Q | P≠Q |
|---|---:|---:|
| (7,7,10), (7,7,9) | 48 |0|
| (7,9,8), (7,8,8) |96|0|
| (7,9,8), (7,9,8) |576|56|
| (7,10,7), (7,9,7) |288|104|
| (6,10,8), (6,9,8) |0|16|
| (8,9,7), (8,9,7) |0|16|

**Nachgerechnet.** u=1, θ=2: alle 65 Zeilen mit β=(7,7,10) bis auf Farben und w=(7,7,9) in derselben Ordnung. 45 nur h=5, 20 h=5/6. Elf Zeilen erlauben k=0,1,2, weitere 20 k=0,1,2,3, 34 nur k=1. Die 187 Auswahlzweige haben (h,k)=(5,0):31, (5,1):65, (5,2):31, (5,3):20, (6,0):20, (6,1):20.

**Hergeleitet, genaue Hängestelle.** Die nichtbinäre θ=3-Schicht u=1 ist unter den übernommenen Eingängen leer. Bei θ=2 erlaubt die Wahl der gemeinsamen Signaturen noch Normal- und Brent-Bildspannen. Insbesondere reicht die bloße Existenz eines U mit universellem (maximalem) Erzeugerspann nach Fables Satz M nicht. Für die verbleibenden Masken braucht es den **Längenpreis im tatsächlichen gemeinsamen Bild**: eine Auswahl genau 17 bzw. 18 Ω mit denselben ν_b und den dadurch erzwungenen reinen Punktstücken, den Klassenquotienten und den 24 unabhängigen reinen Pfaden. Bei k>0 kommen die gemeinsamen k-dimensionale Kernkarten hinzu. Bei u=1 muss die b-Referenz genau die tatsächliche Zusatz-Ω bleiben. Eine neue voneinander getrennte Farbzählung wäre nicht hinreichend.

**Vermutet (gezielter Wiedereinstieg).** Die 34 θ=2-Zeilen bei u=1, in denen nach dem Pilot nur k=1 erlaubt ist, bilden den engsten neuen Angriff. Dort ist ein gemeinsamer eindimensionaler K₂-Lift der affinen Folgen (vier binäre Parameter je Basisrelation) mit Normalen- und Ausgabekopplung aussichtsreicher als weitere abstrakte Bildräume. Bei u=0 ist der verschiedenpunktige Sechserrand (16 Masken) bereits in normalisierten Bildräumen vermessen; die erhaltenen Bildmodelle erlauben noch mehrere reine Gruppenbelegungen. Ein tatsächlicher Aktiv-/Inaktiv-Lift im Stil H4N §5, mit dem einen Paket und dem zusätzlichen Y statt zwei Paketen, ist die nächste Stelle. Beide Vorschläge sind keine Eingänge des vorliegenden Ausschlusses.

## 7. Gegenproben und unabhängige Rechnungen

**Nachgerechnet.** Im ZIP sind die gegebenen Register, eigene Programme, Referenzen, Eingangs- und Ausgabeprüfsummen; keine Kopie eines fremden Berichts oder von CLAUDE.md. Die Hauptrechnungen sind exakt binär, ohne SAT/MILP und ohne Zufallsfilter. Independent.py verwendet für die kleinen Gegenrechnungen direkte Spans als Mengen. Insbesondere:

1. Die 1 344 affinen Kernelrelationen bei k=3 haben den kleinstmöglichen Rangüberschuss zwei; keine solche Relation bei k≤2. Gegenprobe zur Schlüsselschranke: die wirkliche Zeile nonbin-1 Nr. 0 hat die Auswahl (6,13,14,31,127), welche bei der abgeschwächten Mindestzahl fünf den Quotiententest erfüllt; die Mindestzahl sechs verwirft die Zeile.
2. **u=1 θ=3, Originalzeile 320.** k=0, n=1, tatsächliche Auswahl (0,3,14,32,43,127,199), h=5. Die Defektspannen in den sieben Ebenen, als Basisbitvektoren des Sechsraums, sind
```
((32,), (16,), (48,), (48,16), (32,16), (32,16), (48,16)).
```
Der gemeinsame Δ-Rang ist zwei. Es gibt genau 48 Hyperebenen U_C des Sechsraums mit U_C+Δ=Sechsraum. Die direkte Auszählung der 63 Nichtnullannullatoren (ohne den Signaturlöser) findet **null**, die gleichzeitig alle sieben Inklusionen UC1 erfüllen. **Absichtlich verfälschte Bedingung:** Ersetzt man jedes Δ_f durch das gemeinsame Δ, bleiben alle 48 Hyperebenen erhalten. Der Aufruf independent.py --false muss diese Verfälschung erkennen, mit Fehlercode 1 enden und die Zahl 48 melden. Run.sh verlangt diesen Fehlercode.
3. **u=1 θ=3, Originalzeile 279.** k=0, n=3, Auswahl (0,3,14,28,43,127,211). Im Beziehungstyp J=0, d=6, hat der tatsächlich sichtbare Koeffizientenspann Rang fünf und Δ Rang zwei. C₀ kann echt kleiner als C sein. Aber für jedes v≥1 ist dim U_C≤11, somit 3dim C₀−dim U_C≥4>2. Der Test verwirft den Typ auch bei Zugabe der fehlenden Koeffizientenrichtung. Diese Gegenprobe dokumentiert, warum der dimensionsbasierte θ=3-Ausschluss die unzulässige Annahme C⊂N nicht braucht.

**Nachgerechnet.** Run.sh ist POSIX-sh, startet höchstens zwei rechnende Prozesse parallel, benötigt nur Python-Standardbibliothek, cmp und sha256sum. Es vergleicht alle Stufenausgaben, die Zwischenregister per SHA256, die endgültigen Register byteweise und die absichtlich verfälschte Bedingung. Laufzeit des vollständigen Nachlaufs: 669 Sekunden (11 min 9 s), Rückgabecode 0 aus /tmp bei gesetztem PYTHONSAFEPATH=1; alle Referenzvergleiche stimmen (ref/replay.time, ref/replay.out). Kein Schluss aus einem LIMIT, keine Lean-Ausführung. Es wurden weder H4 noch H6 als zusätzlicher Auftrag bearbeitet.

