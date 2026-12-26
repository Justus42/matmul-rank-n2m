Außerhalb der Stufen, ungeprüft, kein Status.

# Profil 14.3 H4 außen — Slotcode, Farbpreis und gemeinsamer K₂-Lift

Dot (OpenAI ChatGPT; genaue Modellversion nicht verifiziert), 26.12.2026.

**Lesestand (nachgerechnet):** [6625dfb1a46a40aa6fed220daf88c925392a23a5](https://github.com/Justus42/matmul-rank-n2m/commit/6625dfb1a46a40aa6fed220daf88c925392a23a5), Merge #2121, erster main-Commit mit `erkundung/char2-allgemein/auftrag-chatgpt-14-3-h4-rest.md`. Erster Elterncommit 9462b41bf4c34f2a1fffdee74243e9a324503883 liefert für die Auftragsdatei HTTP 404. Die beiden Eingangsregister stimmen bytegenau mit den Repo-Dateien überein; Prüfsummen in `ref/repo-blobs.txt`. Repo ausschließlich gelesen.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| 196 Masken / 8 336 Auswahlzweige → **8 Masken / 256 Auswahlzweige** | hergeleitet, nachgerechnet | H4 außen, nichtbinärer Rest aus H4NB, unter angegebenen Eingängen |
| Sämtliche κ₀=10-Zweige ausgeschlossen, ebenso alle Gruppenrelationszweige bei κ₀=9 | hergeleitet, nachgerechnet | einschließlich k=1,2; ohne Rohlift auf k=0 zu setzen |
| Slotcode: jede skalare Einzelgruppe hat Preis höchstens eins, auch wenn sie erlaubt ist | hergeleitet, nachgerechnet | zwei wirkliche Dreierpakete; 6 532 geordnete Schlüsselauswahlen |
| Gemeinsamer Farbpreis + gemeinsame aktive Wahl + Inaktiv-Oberraum | hergeleitet, nachgerechnet | 3 220 → 532 Zweige, alle β=(6,6,11) bereits vorher ausgeschlossen |
| Voller KM-Signaturfit an allen sieben Normalen | hergeleitet, nachgerechnet | 532 → 256 Zweige; **alle k=0 und k=2 ausgeschlossen** |
| Roher affiner Kernelkartenlift k=1 | hergeleitet, nachgerechnet | 39 repräsentative Zweige; 309 untere Graphmodelle → 69; keine weitere der acht Masken fällt dadurch |
| Präziser Pilot an Zeile 215 mit acht aktiven Ω | hergeleitet, nachgerechnet | 19 761 kanonische U → genau 1 durch gemeinsamen maximalen Brent-/Normalentest; 88 → 4 lokale rohe Graphmodelle |
| Rest | nachgerechnet | κ₀=7: 4; κ₀=8: 44; κ₀=9: 208; sämtlich k=1. Exakte gemeinsame Auswahl der Inaktiven fehlt. |

**Kern (hergeleitet):** Der H5-Slotfilter kann nicht unverändert kopiert werden: Das zweite Y ist bei H4 ein vollständiges Dreierpaket. Es gibt tatsächlich einige zulässige Einzelslots. Aber für jeden solchen Slot besteht nur **ein einziges** natives Sechsbitmuster den tatsächlichen skalaren Brent-Test. Daraus folgt eine Dimensionsschranke für sämtliche skalaren Schnitte, die ausschließlich in derselben reinen Farb-Punkt-Gruppe sehen. Diese Zusatzschranke genügt zusammen mit dem formalen Gruppenrelationsraum, um den gesamten Zehnerrand zu entfernen. Die gemeinsame Farb-Koeffizientenabbildung und der lineare Fit aller sieben KM-Bedingungen entfernen danach den ganzen injektiven Teil.

## 1. Eingänge und H4-spezifische Paketgleichungen

**Übernommen.** CA = `erkundung/char2-allgemein/`. H4 = `CA/chatgpt-14-3-h4.md` §§1–5,8; H4NB = `CA/chatgpt-14-3-h4-nichtbinaer.md` §§1–6, mit den Präzisierungen in `CA/antigravity-gegenlesung-reste.md`, Teil A (vor allem echte Gruppenrelationsfreiheit, korrekter Schnitt durch den Verdrehungsraum, keine Ausschlüsse aus LIMIT). H5R = `CA/chatgpt-14-3-h5-nichtbinaer-rest.md` §§2–3,5–6; SAT = `CA/chatgpt-14-3-h5-saettigung.md` §§1–5; NIGHT = `CA/chatgpt-14-3-h5-ungesaettigt.md` §§2–4,7. Die letzten drei Eingänge waren laut Auftrag nicht gegengelesen. Die aus ihnen entlehnten neuen generischen Schritte werden unten für H4 neu hergeleitet. Weiter benutzt: `erkundung/moonshots/claude/opus-satz-k-d-allgemein.md` §§2–3 (Satz D, Neunerpreis), `opus-theta-zwei-allgemein.md` §§2–3 (KV, KM, Q und Normalensatz N), `fable-theta-zwei.md` §§2–3,5–6 (Keilpunkt, G2, N, P), `opus-theta-zwei-laenge.md` §§1–3 (Paketgeometrie). Sätze A–H, K, L ausschließlich in der Form der bestehenden H4/H4NB-Eingänge. Kein Bezug auf eine Aussage R₂(14)=70; (IH₁₄) erlaubt nur Schnitte auf Breite <14.

**Übernommen:** A=F₂³, X=F₂¹⁴. β=23, V=27, 46 Paarglieder, sechs Y (zwei Dreierpakete), 17 Ω. Die elementaren reinen Gruppen p⊗W_{c,p} sind in E=A⊗X direkt über alle Farben, H4NB §1.1. Die äußeren reinen Rechten spannen X (H4 §2); G=⊕ W_{c,p} ist ihr äußerer Gruppenraum, s:G→X die Summe. J=ker s hat Dimension 9. Die echten Gruppenrelationen der inaktiven Ω haben Mindestgewicht neun (Satz D). Aus H4NB sind alle hier behandelten Registerzweige h=5, Keilkoeffizientenrang eins, n₀=3, P=e₁, Q=e₂ verschieden, gemeinsame γ-Richtung, d₁,d₂∈{0,1}. Mit N=F₂⁵, H=⟨1,2⟩ in der **binären Bitkodierung**, U=ℰ(X)≤A⊗N, k=dim kerℰ∈{0,1,2}. dim U=14−k. Die 1,2,3 in H stehen für die drei verschiedenen skalierten Keilkoeffizienten γ/λ_c, nicht für ganze Zahlen im Grundkörper F₂(z).

**Hergeleitet: tatsächliche zwei Paketgleichungen.** Wie in OTZL/H4NB liegt bei jedem einfachen Vertreter am Punkt p das Label t∈F₂². Die Labels der zwei Pakete P,Q sind e₁,e₂; ihre Farbvertreter seien P⊗r_c, Q⊗s_c. Aus dem Nullsummen-Labelraum folgt für ein aktives Ω an (p,q,p+q; t₀,t₁,t₀+t₁) mit Rechten x,y,x+y exakt

    ℓ_c⊗v_c + [t_c,e₁] P⊗r_c + [t_c,e₂] Q⊗s_c ∈ B_c,
    v=(x,y,x+y).                                              (L)

Dabei sind [t,e_i] die zwei einzelnen Bitkoordinaten, keine Skalarprodukte der Keilnormalen. Beide Pakete besitzen **drei** native Rechte, in keiner Farbe wird das Q-Label als rein gesetzt. Ein Produktvektor sei b(p,q;x,y)=(p⊗x,p⊗y,q⊗x,q⊗y); τ(a⊗v)=(0,a⊗v,a⊗v,0). Für ein Paket an P mit r=(r₀,r₁,r₂) lauten die drei Y-Repräsentanten modulo des Spanns der reinen Paarprodukte:

    b(0,P;r₁+r₂,r₁),  b(P,0;r₀,r₀+r₂),  b(P,P;r₀,r₁).       (Y)

Analog an Q mit s. Zur Kontrolle: die beiden sichtbaren Farbkomponenten jedes dieser drei Produkte sind die angegebenen P⊗r_c. Die Differenz zweier Vertreter am selben (c,p,t) ist ein reiner Pfad. Sie kann in dem jeweiligen Y-Produkt durch die passenden zwei reinen Paarprodukte aufgenommen werden. Beispielsweise beim Y mit Linken (P,0) wird eine Änderung x→x+u, x+y→x+y+v durch b(P,0;u,u) und b(P,0;0,v) absorbiert. Beide liegen in den entsprechenden reinen Paarspannen. Die beiden übrigen Y-Formen folgen durch Farbpermutation. Damit ist (Y) für beide Pakete die richtige gemeinsame Darstellung, unabhängig von den Transversaltypen.

**Nachgerechnet:** Register identisch mit H4NB. 8 336 Auswahlzweige: k=0 6 884, k=1 1 292, k=2 160. Die im Eingangsregister gespeicherten W_f werden in `control.py` aus jedem tatsächlichen Schlüssel und den drei skalierten Keilkoeffizienten neu gebildet und auf Spannengleichheit geprüft (alle 8 336).

## 2. Slotcode mit einem neuen Preis für erlaubte Einzelslots

**Hergeleitet.** Für κ=17−a inaktive Ω (a Anzahl aktiver Schlüssel) sei g ihr roher Gruppentupelrang in J. Wegen Mindestgewicht neun und Griesmer g(2,9)=14 gibt es in κ≤10 höchstens eine Gruppenrelation. Also g=κ für κ≤8, g∈{8,9} bei κ=9 und g=9 bei κ=10. Die tatsächlich von ihnen erzeugten Punktgruppen seien G_in, dim G_in=b, X_in=s(G_in), j=dim X_in, t=b−j. Es gilt g≤t≤9. Bei g<κ hat jede Farbe einen nichttrivialen Endpunktrelationvektor; überhaupt besitzt jede Farbe höchstens g beobachtete rohe Richtungen, weil die Projektion des Gruppentupelspanns auf diese Farbe Rang ≤g hat. Damit

    b_c ≤ g,   b=Σ b_c,   s_* = 23−b,   q_* = 14−j,
    δ_* = s_*−q_* = 9−t.                                     (S)

Ergänzt man die beobachteten Gruppen zur ganzen reinen Basis, fehlt je Gruppe eine Anzahl s_{c,p} von Slots, insgesamt s_*. Deren rechte Bilder erzeugen Z=X/X_in, und ihr Relationscode R_* hat Dimension δ_*. Jede binäre skalare Form auf Z entspricht einem Wort aus R_*^⊥, mit dem Träger der nach außen sichtbaren Slots. Das ist das NIGHT-Slotlemma mit β−m=9 statt 10. Es bleibt auch bei k>0 ein **roher** Quotient, nicht der Quotient des Bildraums.

### 2.1 Skalarprüfung der H4-Schlüssel

**Hergeleitet und nachgerechnet.** Auf Breite eins sind die nativen r,s sechs Bits. Für einen Slotträger E leite aus (L) die drei Gleichungen in A mod dem jeweiligen Spann B_c^scalar der auf E vorkommenden reinen linken Punkte ab. Die möglichen x,y-Bitpaare jedes aktiven Schlüssels werden für jedes der 64 gemeinsamen nativen Muster vollständig getestet (vier Paare), (Y) wird zweimal angewandt. Maximaler Produktspann aus den reinen Paarprodukten und allen termweisen Bildern sämtlicher Lösungen muss τ(A) enthalten. Diese Oberraumrelaxation erlaubt verschiedene Lösungen bei unterschiedlichen Produkten; positive Resultate sind keine Existenzbehauptung. `scalar.cpp` zählt alle 21 Einzeltypen und 231 Zweierslot-Multimengen je geordnetem Schlüsselregister.

Die rohe geordnete Auflistung benutzt **keine Farb- oder Linkssymmetrie**: 6 532 verschiedene tatsächliche Schlüsselauswahlen aus 8 336 Zweigen. 5 768 Auswahlen haben keinen zulässigen Einzelslot, 764 genau einen (immer in der großen dritten Farbe). Ein Zweierloop bei gleicher Gruppe ist genau in den letzteren Fällen möglich. Einzelheiten in `ref/scalar.out`. Im Gegensatz zu H5 wäre ein allgemeines Verbot jedes Einzelslots falsch.

**Hergeleitet: neuer Einzelgruppenpreis.** Wenn ein Skalarschnitt genau eine einzige Farb-Punkt-Gruppe (c,p) sieht, sind zwei der drei reinen Farben null. Aus deren Gleichungen in (L) sind die beiden unabhängigen Bits x,y eindeutig bestimmt; auch wenn das dritte rechte Bit in einer anderen Farbe steckt, gilt das, weil je zwei der drei Bits (x,y,x+y) eine Basis sind. Deshalb kann für jedes gemeinsame native Muster die wirkliche skalare Produktliste statt des maximalen Oberraums gebildet werden. `single.cpp` zählt diese Lösungen und verlangt Brent für die wirkliche Liste. In **jedem** der 764 erlaubten Einzeltypen gibt es genau ein Brent-verträgliches nichtnulliges natives Bitmuster (von genau zwei zulässigen nativen Lösungen). Bei allen anderen Typen gibt es keines.

Betrachte nun einen Teilraum L von Skalaren auf Z, dessen Wörter ausschließlich auf Slots derselben Gruppe (c,p) unterstützt sind. Jede von null verschiedene Form hat einen nichtleeren Slotträger (die Slots spannen Z) und sieht genau diese Gruppe. Notwendig liefert sie ein Brent-verträgliches natives Bitmuster, und die Abbildung L→F₂⁶ dieser nativen Bits ist linear (dieselben sechs wirklichen Paketrechten!). Da die Menge der erlaubten Nichtnullmuster hier höchstens ein Element besitzt, ist dim L≤1; bei verbotener Gruppe ist dim L=0. Das ist stärker als die bloße Existenz eines Einzelslots.

**Folgerungen (hergeleitet):**

- Nullspalten der δ_*-zeiligen Relationsmatrix können nur zulässige Einzelgruppen sein. Es gibt höchstens eine Nullspalte insgesamt: zwei Nullspalten müssten derselben einzigen erlaubten Gruppe angehören, wodurch L Dimension mindestens zwei hätte.
- Slots mit derselben Nichtnullspalte müssen paarweise im zulässigen Zweiergraphen liegen. Innerhalb derselben Farb-Punkt-Gruppe können höchstens zwei Slots dieselbe Spalte haben, weil die geraden Wörter auf r solchen Slots Dimension r−1 haben. Gibt es bereits eine Nullspalte derselben Gruppe, kann auch kein Doppel in der Nichtnullklasse liegen.
- Bei δ_*=0 ist daher s_*≤1. Bei δ_*=1 genügt die vollständige Aufzählung einer Nullslotoption und einer Clique mit den eben genannten Multiplizitätsgrenzen. Bei δ_*≥2 verwenden wir bewusst nur die daraus folgende Obergrenze (2^δ_*−1) mal maximale vergrößerte Clique plus höchstens ein Nullslot. Noch nicht alle höheren Spaltentypenkopplungen werden geprüft.

**Nachgerechnet:** Größte vergrößerte Clique bei fehlendem Einzeltyp ist höchstens vier (meist eins oder drei), bei vorhandenem Einzeltyp höchstens fünf; die einzige Doppeloption betrifft den Einzeltyp. Die Fälle δ_*=0,1 werden in `slot.py` mit sämtlichen Farbgrößen gerechnet, nicht nur mit dem globalen Maximum. Der ergänzende Breite-j-Preis für B∩(A⊗X_in) benutzt f_j≤2j−1 bis j=11, für j=12,13 bewusst die schwächeren Werte 24,26. Im Quotienten verbleiben höchstens 2s_*+a+6 Produkte, daher muss diese Zahl mindestens R₂(q_*) (IH₁₄, 6 bzw. 11 bei q_*=1,2, sonst ≥5q_*) sein. Kein Schluss bei q_*=0.

### 2.2 Formale Gruppenrelation: der gesamte Zehnerrand fällt

**Hergeleitet.** Sei ein Träger einer einzigen nichtnulligen Inaktivgruppenrelation von Gewicht m=9 oder 10 gegeben. Jede Stelle hat zwei formal freie rechte Vektoren x_i,y_i, z_i=x_i+y_i. Für jede Farb-Punkt-Gruppe schreibt man genau eine formale Summe der Endpunkte des Relationsträgers auf null. Quotientiere den freien 2m-dimensionalen Rohraum durch diese Gleichungen. Jede tatsächliche rohe Belegung des Trägers ist ein lineares Bild dieses universellen Quotienten. Die K4-Kreuzklassen müssen schon formal unabhängig modulo aller formalen reinen Endpunkttensoren sein, denn ein formaler Ausfall bleibt unter jeder Spezialisierung ein Ausfall. Satz D liefert mindestens sechs getroffene Fano-Geraden. Eine Gruppe, die auf dem Träger nur einmal getroffen wird, wäre null, gegen K4/f₁. Die Enumerierung aller Linienmultimengen bis GL₃, aller sechs Farbzuordnungen pro Linie ohne Singleton-Gruppe und anschließender voller formaler K4-Prüfung ist vollständig, einschließlich der möglicherweise im Auswertungskern liegenden Inaktivrechte.

**Nachgerechnet:** `relorient.cpp` aus NIGHT nochmals auf beiden Trägergewichten ausgeführt; `control.py` rechnet die rohen Quotientenränge mit eigener Niederbit-Elimination nach. Auf Gewicht neun finden sich sechs formale K4-volle Orientierungsmuster (Rohbreite höchstens neun), auf Gewicht zehn 36 (Rohbreite höchstens elf) vor weiteren Symmetrien. Bei κ=10, Trägergewicht neun, existiert genau eine weitere inaktive Stelle; diese erhöht die rechte Breite um höchstens zwei. Also immer j≤11. Aus g=t=9 folgt b≤20, damit s_*≥3, während δ_*=0 und der neue Einzelgruppenpreis s_*≤1 erzwingt. **Alle κ=10 fallen**, unabhängig von k und von den Keilbildern.

Bei κ=9 und Gruppenrelation ist die ganze Neunerrelation der Träger, j≤9. Für t=9 gilt wiederum δ_*=0, b≤18, s_*≥5, unmöglich. Für t=8 gilt δ_*=1, b≤17, s_*≥6. Die oben beschriebenen zulässigen δ_*=1-Multimengen haben in allen betreffenden Auswahlen höchstens fünf Slots (bei vorhandenem Einzeltyp kann man nicht zugleich einen Nullslot und zwei gleiche Nichtnullslots derselben Gruppe haben). Sie scheitern alle. Die Prüfung umfasst explizit alle Farbanzahlen und nicht nur die angegebene globale Größenabschätzung.

**Nachgerechnet:** Slotfilter 8 336 → 3 220 Zweige, 196 → 108 Masken. Sämtliche κ=10 (3 788 Zweige) und sämtliche κ=9 mit Gruppenrelation entfernt. Die verbleibenden κ=9 haben g=t=9 und s_*∈{0,1}; bei κ=8/7 sind die konkreten g,t-Varianten und Slotmuster im Register erhalten. Auch die 16 Zweige mit β=(6,6,11) fallen (bei κ=9 wären mindestens zwei Slots der Elferfarbe erforderlich).

## 3. Gemeinsamer Farbpreis und notwendiger Aktiv-/Inaktiv-Lift

**Hergeleitet.** Für jedes reine Recht x∈W_{c,p} gilt ℰ(x)=p⊗ν. Mit d₀=(1,0), d₁=(0,1), d₂=(1,1) definiert

    D:G→F₂²⊗N, D((x_{c,p}))=Σ d_c⊗ν_{c,p}.                   (D)

Bei inaktiven Ω stimmen die drei ν überein, also liegt ihr roher Gruppenraum in ker D. Daher rank D|J≤9−g. In G_in gilt entsprechend rank D|ker(s|G_in)≤t−g. Im Bildraum ℰ entsteht höchstens k zusätzliche Rechte-Kerndimension: Quotientiert man erst nach dem vollen Rohkern des beobachteten Gruppensummenraums, kann das Ersetzen von s durch ℰ∘s die Dimension des Kerns um höchstens k vergrößern. Also gelten für **untere** pure Bildgraphen die Preise 9−g+k bzw. t−g+k. Bei k=0 sind sie bereits roh. Zur Lokalisierung eines Slotmusters lässt man die gesamten Gruppen, in denen mindestens ein fehlender Slot liegt, großzügig weg: alle übrigen sind in G_in vollständig enthalten. Die Dicke der fehlenden Gruppe muss nicht angenommen werden. Im Programm wird dieselbe mögliche Slotbelegung bei allen Preisprüfungen in einer **gemeinsamen** Liste mitgeführt; eine leere Liste verwirft den Zustand.

**Hergeleitet.** Aus H4NB §§3–4 wird für jede aktive Schlüsselauswahl und jede Farbe die vollständige untere affine Labelkartenliste erzeugt. Eine Basisrelation r erfüllt Σ_p p⊗v_p(r)=0. Die sieben Folgen sind affine Karten in p (Kern der Abbildung hat Dimension 4 dim X). Der eindeutige Keillift plus p⊗ν(r) ist linear in r, mit der gesamten gemeinsamen Wahl von ν auf einer Relationsbasis. In der Bildfassung werden die vier unteren Gruppenbedingungen aus H4NB (pure Preis, Rechtslücke, nativer Transversalquotient, gemeinsamer Verdrehungsschnitt) und der neue D-Preis benutzt. Nur in Farbe zwei dürfen die neuen Konstantenrichtungen vor globaler U-Festlegung durch GL(N/H) normiert werden, wie bei H4NB. Die anderen Farben bleiben unnormalisiert.

Für jeden aktiven Schlüssel werden alle rechten Bildpaare

    ℰ(x)=p⊗ν+v₀, ℰ(y)=q⊗ν+v₁, ℰ(x+y)=(p+q)⊗ν+v₂

durchlaufen, wobei v_c die wirklichen skalierten Defektvektoren des Schlüssels sind (KV). Ein Vertreter desselben Labels am selben Punkt differiert vom schon beobachteten Vertreter um einen reinen Punktwert. Die Labeltabelle wird bei unabhängigen Labels linear erweitert; eine abhängige Wahl liefert genau einen neuen pure Wert oder null. Danach prüft der Haupttest den gesamten Zustand gemeinsam: Dimensionsgrenzen β_c,w_c, Rechtsquotient, gemeinsame pure Tensor-Direktheit (im Bild Verlust höchstens 3k), Rang des gemeinsamen Rechtsspanns ≤14−k und D-Preis. Die Schnittpreise für k>0 werden nur als sichere notwendige Bildschranken benutzt. Insbesondere wird k=1,2 hier nicht auf k=0 reduziert.

**Hergeleitet.** Neu gegenüber H4NB wird am Blatt der aktiven Suche ein maximaler Inaktiv-Oberraum aus sämtlichen 42 linken Orientierungen und allen gemeinsamen ν∈N erzeugt, die einzeln noch passen. Bei k≤1 kann ν=0 nicht auftreten: beide inaktiven Rechten lägen dann in einem höchstens eindimensionalen Rohkern, und mindestens einer der drei Endpunkte wäre null. Bei k=2 ist ν=0 ausdrücklich zugelassen (als großzügiger Nullbildkandidat). Für jede weiterhin zulässige Slotbelegung getrennt:
- müssen die maximal erzeugbaren Gruppen außerhalb ihrer fehlenden Slots die bisher beobachteten Gruppen decken; der Bildverlust kann höchstens die eigene Slotzahl dieser Gruppe betragen;
- muss der gesamte Gruppenspann Dimension mindestens b−3k und der Rechtsspann mindestens j−k haben; je Farbe wird die noch nötige Gruppendimension mit höchstens 3k Verlust großzügig geprüft;
- muss der maximale Kreuzspann modulo der bisher beobachteten reinen Bildtensoren Dimension mindestens κ−3k haben (K4, projiziert über id_A⊗ℰ mit Kerndimension 3k).
Kandidaten, die einzeln eine mögliche Slotliste besitzen, werden nur auf den entsprechenden Musterzweigen gezählt. Der Test ist notwendig, nicht hinreichend: Die Kandidaten dürfen miteinander unverträgliche Wahlen enthalten. Für k=0 wird zudem die aus H4NB §5 übernommene Normalenabdeckung Rang 15 geprüft; bei k>0 wird dort nicht 15 verlangt. Die grobe δ_*≥2-Lage arbeitet mit dem kleinsten notwendigen b,j des gebundenen Slotintervalls.

**Hergeleitet.** Die gemeinsame aktive Suche wählt jedes Mal den Schlüssel mit den wenigsten erlaubten Fortsetzungen. Alle ν im schon benutzten Konstantenspann werden geprüft. Eine neue unabhängige Konstantenrichtung erhält einen einzigen kanonischen Vertreter: Der Stabilisator der bisherigen Konstantenkomponenten und von H ist auf neuen Richtungen transitiv; ihre H-Komponente kann durch eine Scherung in H auf null gesetzt werden. Dies lässt die bisherigen Werte, die reinen Gruppenpreise, die Slotinformationen und alle tatsächlichen Keilwerte fest. Keine einzelne Farbe wird separat neu normiert. Die Suche vererbt jede mögliche Slotbelegung an das Kind; OUT nur wenn keine Fortsetzung möglich ist, LIMIT bleibt stehen.

**Nachgerechnet:** 3 204 unterschiedliche Eingangsmodelle nach identischen Daten, 5 548 untere Graphkombinationen (1 744 weitere mit zu großem gemeinsamen Verdrehungsschnitt verworfen). `price.cpp`:
- 1 288 Graphkombinationen am gemeinsamen Start-/Einzelwerttest OUT, 4 260 verbleiben. Auf Zweigebene 3 220 → 1 916 (92 Masken).
- Gemeinsamer aktiver Test einschließlich Inaktiv-Oberraum: 3 480 der 4 260 weiteren Graphkombinationen OUT, 780 PASS, kein LIMIT. Auf Zweigebene 1 916 → **532**, 16 Masken. Diese PASS sind keine tatsächliche gemeinsame Inaktivwahl.

### 3.1 Quotienten-Kontrolle zu δ_*≤1

**Hergeleitet und nachgerechnet.** Bei δ_*=0/1 kann man statt einzelner Skalarschnitte den ganzen Quotienten simultaneous testen. Für ein zulässiges Slotmuster bildet `quot.py` die Bilder der Slots in F₂^{s_*}/R_*. Bei δ_*=1 werden alle Möglichkeiten für die eventuelle einzelne Nullspalte berücksichtigt (der übrige Träger ist das Relationswort). In genau diesem gemeinsamen Quotienten lösen wir die linearen Gleichungen (L) auf allen aktiven Produkten und beiden Paketen. Mit dem Kernel der Gleichungsmatrix wird wieder der maximale termweise Produktspann erzeugt und τ(A⊗Z) kontrolliert. Alle 14 016 Slotmuster geprüft; kein ganzer zusätzlicher Eingangszweig entfernt, aber mehrere mögliche Muster verkleinert. Die δ_*≥2-Muster bleiben ausdrücklich konservativ erhalten. Die nachfolgenden gemeinsamen Fits benutzen das verkleinerte Musterregister.

## 4. Gemeinsamer Signaturfit über fünf Koeffizientendimensionen

**Hergeleitet.** Der wichtigste zusätzliche Filter benutzt nicht nur die Ebenen durch P und Q. Für alle sieben Nichtnullformen f∈A* seien Δ_f die wirklichen aus den gewählten Ω berechneten Fehlervektoren der inneren Farbe (Satz KM; bei inneren linken Ebenen kein Fehler). Notwendig gilt

    A⊗f(U) ⊆ U+Δ_f    für jedes f.
    
Die Δ_f liegen in A⊗H. Nach dem Außenargument H4NB projiziert U voll auf A⊗(N/H), so dass C=U∩(A⊗H) Dimension 5−k hat. Erforderlich sind C+Δ_4=A⊗H (die Ebene P,Q) und A⊗f(C)⊆C+Δ_f für alle sieben f. Enumeriere alle (5−k)-Räume in F₂⁶. Zu festem C ist U der Spann von C und neun Liftwerten

    e_i⊗η_j + F_{j,i},     F_{j,i}∈A⊗H, i,j=1,2,3.

Die F_{j,i} werden nicht für jede Farbe separat gesucht. Für jedes f, i,a und äußere Richtung j lautet die lineare Bedingung

    a⊗f(F_{j,i}) + f(e_i) F_{j,a} ∈ C+Δ_f.                    (KMfit)

Hier F_{j,a} wird linear aus den drei F_{j,i} gebildet. Für jedes beobachtete Bildrecht x mit äußeren Koordinaten x_{j,i} und Verdrehungskomponente x_H kommt hinzu

    x_H + Σ x_{j,i} F_{j,i} ∈ C.

Beide Bedingungen sind homogen/inhomogen linear in denselben 54 Binärbits. Für jeden C werden alle ersten Gleichungen in einem gemeinsamen Zeilenraum gespeichert; für jeden neuen Suchzustand werden die zweiten Gleichungen ergänzt. Ist das System für sämtliche C unlösbar, kann kein wirklicher U die Beobachtungen enthalten. Keine enumerative Abschneidung der Lösungsräume. Dieses Verfahren ist eine Übertragung des H5-Signaturfits, hier direkt aus den sechs Bitkoordinaten von H und den drei äußeren Koeffizienten hergeleitet. Die Prüfung ist absichtlich etwas gelockert: sie verlangt nicht alle zusätzlichen F-Rangbedingungen über F₂(z).

**Hergeleitet.** Im Inaktiv-Oberraum kann der Normalensatz N unabhängig von k benutzt werden: Der maximale Normalenspann (gewählte Aktive + alle möglichen Inaktiven) muss die aus den beobachteten Rechten entstehende ganze Keilspanne A∧ℰ(R_low) enthalten. Ist die maximale Normalenmenge M_N nicht voll, erzwingt jeder Annullator ζ von M_N Gleichungen ζ(a∧u)=0 für u∈U und a∈A. Deren gemeinsamer Kern in A⊗N muss Dimension ≥14−k haben. In `refine.cpp` werden genau diese notwendigen Bedingungen verwendet, kein Normalenrang 15 für k=1,2.

**Hergeleitet. Symmetriereduktion für den aufwendigen Schluss.** Nach dem gemeinsamen groben Lift benutzen wir nur die 4 GL₃-Karten, die P=e₁,Q=e₂ einzeln festlassen, und gemeinsame Farbpermutationen. Die Keilnormalen werden mittels der tatsächlichen Außenquadratkarte transformiert, die Farben samt β,w,Transversaltypen, kompletter Schlüsselmenge und **gesamter** erlaubter Slotmusterliste permutiert. Bei δ_*≥2 wird das konservative Slotintervall mitgeführt. Die Δ_f sind eindeutig aus den Schlüsseln rekonstruiert und transformieren mit. Die Verknüpfung der Farbbilder mit (d₀,d₁,d₂) ist unter einer Farbpermutation genau die entsprechende GL₂-Aktion; die durch λ_c skalierten H-Koeffizienten transformieren ebenfalls durch eine gemeinsame invertierbare Karte. Daher bleiben alle Rangbedingungen erhalten. Die Normalisierung betrifft ausschließlich das definierte notwendige Modell. Kein Wechsel P↔Q ist im Kanonisierungscode benutzt. Die vollständige Zuordnung ist in `ref/rep-map.jsonl` festgehalten. Für eine Repräsentantenwahl werden stets **alle** unteren Graphmodelle neu gebildet, nicht nur das in der vorigen Runde zuerst gefundene.

**Nachgerechnet:** 532 Zweige → 83 Vertreter, 413 gemeinsame Graphmodelle. `refine.cpp` mit vollem KM-Fit und Normalen-Oberraum: 332 OUT, 81 PASS, kein LIMIT. Über alle zugehörigen Zweige: 532 → 256, 16 → acht Masken. Kein k=0 und kein k=2 übrig, auch der κ=7,k=0-Zweig fällt. Die 256 Zweige haben genau 39 Vertreter.

## 5. Echter gemeinsamer K₂-Lift

**Hergeleitet.** Jetzt k=1. Wir schreiben X=U⊕⟨K⟩ mittels einer einzigen linearen Sektion, behalten die rohe Kernelkoordinate bei allen Rechten. Für jede Basisrelation der Punkt-Labelkarte hat ihre rohe Fortsetzung die Form

    v_p(r) = (E(v_p(r)), h_r(p)),   h_r(p)=d_r + f_r(p),

mit vier freien Bits (drei lineare und eine konstante Koordinate). Genau 16 Karten pro Relationsbasisvektor, vollständig. Alle übrigen Relationswerte folgen linear. Weil der Bildwert selbst eine affine Karte in p ist, dürfen wir eine gemeinsame lineare Scherung in K vornehmen und das Kernelbit jedes erstmals unabhängigen Bildvektors auf null setzen. Diese Eichung hält die früher beobachteten Vektoren gleichzeitig fest, unabhängig von ihrer Farbe. Bei bereits abhängigen Bildvektoren müssen alle entsprechenden Kernelwerte weiter zugelassen werden.

Die rohe Wahl der aktiven Ω verwendet dazu jedes zulässige Bild-ν und beide Kernelbits von x,y (drittes Bit ihre Summe). Neu unabhängiges Bild wird mit dem gleichen globalen Scherungsargument normiert. Der gemeinsame Unterraum trägt nun exakt die **rohen** Preise: volle Direktheit in A⊗X, f₁≤1 (verschiedene Farb-Punkt-Gruppen haben disjunkte rechte Nichtnullwerte), β_c−w_c ohne +k, gemeinsamer Transversalquotient ohne Bildverlust, D|J≤9−g, lokalisierter D-Preis ≤t−g. Die Bildbreite bleibt ≤13, die Rohbreite ≤14, und KMfit bleibt auf dem gemeinsamen Bild der tatsächlichen rohen Werte in Kraft. Auch der Inaktiv-Oberraum wird jetzt mit rohen x,y einschließlich beider Kernelbits gerechnet, K4 und sämtliche Gruppenspannen ohne Bildverlust. Somit ist dies kein erneuter k=0-Lauf.

**Nachgerechnet:** `rawlift_graphs.py` erzeugt zu allen unteren Bildern die geordneten Basisrelationskarten (keine unabhängigen Kernelwerte je Punkt). `raw.cpp` rechnet 309 gemeinsame untere Graphmodelle bei den 39 Vertretern vollständig bis OUT oder einem wirklichen Pass der gelockerten Aktiv-/Inaktiv-Oberraumprüfung: 240 OUT, 69 PASS, kein LIMIT beim Hauptlauf. Jeder der 39 Vertreter besitzt noch mindestens einen solchen unteren Graphen. Daher **keine weitere Maskenzeile entfernt**. Die 69 sind Graphmodelle, nicht Faktorlisten; ein PASS stoppt nach der ersten passenden unteren rohen Wahl.

## 6. Gezielter Fix-U-Pilot zur verbleibenden Hängestelle

**Hergeleitet.** Beim ersten verbliebenen Vertreter (Zeile 215, β=(6,7,10), w=(6,7,9), k=1, κ₀=9, aktive Schlüssel 5,21,48,98,115,157,360,466) ist die gemeinsame U-Wahl selbst stark eingeschränkt. Wie NIGHT §7.1 normalisieren wir **vor** der rohen Graphbildung: für jeden C in A⊗H bilde den linearen Raum der zulässigen Signaturen F_{j,i} modulo C und modulo der Scherungen η_j→η_j+c mit c∈H. Die 3 äußeren Koeffizientenrichtungen definieren eine lineare Abbildung F₂³ in diesen Signaturquotienten. Bis GL(N/H) zählt nur ihr Bildraum (Dimension 0–3). Jede Abbildung wird durch eine Basis des Bildraums in den ersten äußeren Richtungen und Nullen in den restlichen dargestellt. Dies ist eine globale Karte auf N; anschließend wird keine andere Farbe zusätzlich normiert. Übernommen aus H5R mit neuer H4-Anwendung: C muss F-Rang drei haben, weil die neun äußeren Liftgeneratoren gemeinsam mit C den F-Rang 12 erreichen müssen.

**Nachgerechnet.** `planespilot.py` erzeugt sämtliche 19 761 kanonischen U-Modelle für genau diesen Vertreter. Für jedes U:
- pure Bildrechte müssen U spannen; maximaler reiner Tensorpreis ≥23−3k;
- alle aktiven Schlüssel müssen zumindest ein passendes Bildpaar besitzen;
- der maximale Inaktivnormalenspann zusammen mit den tatsächlichen Aktivnormalen muss A∧U decken;
- beide Dreierpakete müssen mit ihren jeweiligen **wirklichen** nativen Keilen in U hebbar sein;
- der maximal zulässige Produktspann aus reinen Paaren, beiden Paketen (alle sechs Y), allen möglichen Inaktiven und sämtlichen erlaubten Bildpaaren der tatsächlichen aktiven Schlüssel muss τ(A⊗U) enthalten.

Ergebnis: 885 am pure width, 256 am pure price, 3 568 am Normalenpreis, 11 521 am Aktivbild, 1 620 am Normalenspann, 1 910 am Brent-Spann verworfen. **Genau ein kanonisches U** bleibt. `ref/plane-pilot1.jsonl` enthält seine 13 Basiswerte. Unabhängige Kontrolle aller sieben KM-Spannen mit Niederbit-Rang: [13,13,13,15,15,15,15], Normalenrang 14. Dieser Wert bestätigt zugleich, dass hier ein unbesehenes Übernehmen des k=0-Normalenrangs 15 nicht zulässig wäre.

**Nachgerechnet.** Auf dem fest gewählten U werden alle 88 kompatiblen unteren Graphmodelle erzeugt (`fixedgraphs.py`, `fixedprep.py`); keine farbweise zusätzliche Konstantennormierung, alle tatsächlichen aktiven ν werden ohne weitere GL(N/H)-Normalisierung gewählt. `fixed.cpp` verwirft 84, vier bestehen die gelockerte gemeinsame Rohprüfung. Das ist eine weitere exakte Verengung **eines** repräsentativen Zweiges. Die übrigen 38 Vertreter wurden in diesem vollständigen U-Test nicht durchlaufen. Deshalb bleibt die Endbilanz unverändert.

**Offene Stelle (hergeleitet und nachgerechnet).** Die wirklichen κ=9 Inaktiven müssten gemeinsam gewählt werden, so dass ihre Gruppenspannen genau b und ihre Rechte genau j Dimensionen haben, dass ihre Kreuzklassen zugleich unabhängig sind und dass sämtliche noch fehlenden Slots auf demselben Muster realisiert werden. Der maximal-relaxierte Inaktiv-Oberraum kann dies nicht entscheiden. `fixedexact.cpp` enthält einen weitergehenden rohen gemeinsamen Auswahlversuch (K4 auf derselben wachsenden reinen Basis, Restbudget der Farbgruppen und Normalen; Auswahl nach einer notwendigen nichtnulligen linearen Funktionalrichtung fehlender Rechter/Normalen, damit manche Suchäste nicht blind durchlaufen werden). Der dokumentierte kurze Pilot am ersten der vier Graphen endet nach 201 Knoten bei LIMIT. Längere explorative Läufe ebenfalls an Suchgrenzen; daraus wird **kein** Ausschluss gerechnet. Genau dieses Problem und nicht ein weiterer lokaler Keiltest ist jetzt der Engpass.

## 7. Genaues Endregister

**Nachgerechnet.** Acht ursprüngliche Masken, Index in der nichtbinären H4NB-Teilfolge (nicht Index im gesamten früheren H4-Register):

| Index | β | w | k | κ₀=7 | κ₀=8 | κ₀=9 |
|---:|---|---|---:|---:|---:|---:|
| 215 | (6,7,10) | (6,7,9) | 1 | 0 | 1 | 9 |
| 241 | (6,7,10) | (6,7,9) | 1 | 0 | 1 | 9 |
| 265 | (6,7,10) | (6,7,9) | 1 | 0 | 1 | 9 |
| 286 | (6,7,10) | (6,7,9) | 1 | 0 | 1 | 9 |
| 656 | (7,7,9) | (7,7,9) | 1 | 1 | 10 | 43 |
| 689 | (7,7,9) | (7,7,9) | 1 | 1 | 10 | 43 |
| 727 | (7,7,9) | (7,7,9) | 1 | 1 | 10 | 43 |
| 757 | (7,7,9) | (7,7,9) | 1 | 1 | 10 | 43 |
| Summe | | | | **4** | **44** | **208** |

`ref/rest.jsonl` enthält die acht Originalmasken. `ref/rest-branches.jsonl` enthält für alle 256 Zweige den ursprünglichen vollständigen H4NB-Zweigeintrag, die ID der skalaren Schlüsselauswahl, die nach allen Quotientenfiltern noch erlaubten (g,t,δ_*,Slotmuster)-Zeilen, den Vertreter sowie die IDs seiner noch nicht ausgeschlossenen rohen unteren Graphfälle. `ref/raw-reps.jsonl` listet die 39 Vertreter und zusammen 69 Graph-IDs. Bei δ_*≥2 sind die Einträge ausdrücklich als `relaxed` gekennzeichnet (nur sicheres Slotintervall). Die übrigen `ref/...out`-Dateien belegen die vollständigen Entscheidungsläufe, nicht bloß summierte Zahlen. Kein weiterer H4-, H5- oder H6-Zweig wurde angegriffen.

**Vermutet (gezielter nächster Schritt):** Der Pilot zeigt, dass sich der endliche Teilraum der möglichen U massiv verkleinern lässt. Ich würde zuerst die vollständigen U-Register für die 39 Vertreter mit beiden Dreierpaketen und ihrem gemeinsamen Brent-Bildtest erstellen, anschließend auf jedem U den **gemeinsamen** Inaktivspan als Wahl eines Farb-Koeffizienten-Transporters mit festen fehlenden Slots konstruieren. Das ist erheblich kleiner als der alte unbeschränkte Rohlift. Der Volltest dieses Transporters ist die fehlende Zutat. Der vorliegende Bericht behauptet nicht, dass die verbleibenden Modelle tatsächlich zu einer Zerlegung heben.

## 8. Prüfer, Gegenproben und Reproduktion

**Nachgerechnet:** Die ZIP-Datei enthält nur die zwei übernommenen Eingangsregister, eigene Programme, Prüfsummen, Register und Referenzausgaben. Keine Kopie fremder Berichte, kein CLAUDE.md, keine Änderungen am Repo. POSIX-`run.sh` startet in einem frischen temporären Arbeitsverzeichnis, setzt PYTHONSAFEPATH=1, nutzt bei der langen gemeinsamen Aktivsuche zwei parallele Prozesse, sonst einen. Nur Standardbibliothek Python und C++17-Compiler, kein externes Paket, kein Lean, kein Solver. Alle entscheidenden Ausgaben und die SHA256 der großen generierten Register werden am Schluss verglichen. Laufvermerk am Ende.

**Gegenproben (nachgerechnet):**
1. Unabhängige Niederbit-Rechnung der rohen formalen Relationsränge für alle sechs Neuner- und 36 Zehner-K4-vollen Orientierungen. Kontrolle aller 8 336 Δ_f gegen direkte Rekonstruktion aus ihren Schlüsseln.
2. Unabhängiger linearer Kernel-Löser in `quot.py` und `control.py` vergleicht **alle** Einzel- und Zweierslot-Träger auf einer echten Auswahl ohne erlaubten Einzeltyp (ID 0: 0/16) und einer mit Einzeltyp (ID 579: 1/32) mit der direkten Enumeration der nativen Bits. Absichtlich verfälschte Variante `scalar false` lässt die tatsächlichen Labelgleichungen weg und wird durch `control.py --false` mit Code 1 und Marker „false label omission detected“ erkannt.
3. Echte untere Graphzeile 1 aus Originalmaske 154: Der unveränderte Preisfilter liefert OUT am D-Preis/fehlendem Aktivwert. Dieselbe Eingabe mit ausschließlich deaktiviertem Farbpreis liefert PASS. `controls2.py price` verlangt genau diese unterschiedlichen Ergebnisse. Die Verfälschung illustriert den tatsächlichen Mehrwert der gemeinsamen Farbbedingung.
4. Unabhängige sieben KM-Ränge des einzigen U aus dem gezielten Pilot und Normalenrang 14. Die kurze LIMIT-Probe wird separat dokumentiert; sie ist von sämtlichen Ausschlusszahlen getrennt.

**Abschluss:** 188 weitere Masken fallen unter den bezeichneten Eingängen (196→8), 8 080 Auswahlzweige fallen (8 336→256). Kein binärer 69er, kein Ausschluss aus einem Suchlimit, keine Lean-Ausführung. Die kombinierte Kette und der neue Einzelgruppenpreis bedürfen der Gegenlesung.

**Laufvermerk (nachgerechnet):** Vollständiger Replay aus `/tmp` mit `PYTHONSAFEPATH=1 sh run.sh`, Rückgabecode 0. Realzeit **220,962 Sekunden (3 min 41 s)**, CPU-Zeit 317,703 s, mit höchstens zwei rechnenden Prozessen. Alle Referenzen und Zwischenregister-Prüfsummen identisch; `ref/replay.out` endet mit „Referenzvergleich: identisch“.
