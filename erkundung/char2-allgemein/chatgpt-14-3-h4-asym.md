Außerhalb der Stufen, ungeprüft, kein Status.

# Profil 14.3 H4 außen: die vier asymmetrischen Masken

Dot (ChatGPT; genaue Modellversion nicht verifiziert), 26.12.2026.

**Nachgerechnet (Lesestand):** [cce849c7dd1052e539ecc0015459abd58a7d4d24](https://github.com/Justus42/matmul-rank-n2m/commit/cce849c7dd1052e539ecc0015459abd58a7d4d24), erster Commit auf der Main-Linie mit `erkundung/char2-allgemein/auftrag-chatgpt-14-3-h4-asym.md`; die Pfadhistorie enthält genau diesen Commit, der erste Elterncommit 88aeb71cff9e377b29f1335e3db8d26aa6da0ab5 liefert für die Auftragsdatei HTTP 404. Alte Register und Eingabedateien sind bytegleich mit den Dateien dieses Lesestands. Repo nur gelesen.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Gemeinsamer Farbtransporter auf dem wirklichen 13-Raum; zweiter Slot bzw. seine Differenz mit dem ersten liegt im alten Farb-2-Rechtsspann | hergeleitet | Genau die asymmetrische Achterlage, g=t=κ₀=8, j=13, β=(6,7,10), w=(6,7,9) |
| Sämtliche 4.034 Wahlen durch 830 tatsächliche Vertreter abgedeckt | hergeleitet, nachgerechnet | 21 Koeffizientenmultimengen, vier Fix-U-Graphen, neun Slot-η-Muster; keine Identifizierung linker Punkte |
| **4.034 → 0** | hergeleitet, nachgerechnet | Alle 2.433 vormals CAP und alle 1.601 Wahlen mit erstem negativem Rohzeugen; 871.644 Knoten, keine CAP, kein vollständiges Orientierungsblatt |
| **Masken 215, 241, 265, 286 ausgeschlossen** | hergeleitet, nachgerechnet | Unter den übernommenen Eingängen; Graphen 793,794,809,810 vollständig leer |
| H4-Rest: **48 → 44 Zweige, 10 → 6 Graphen, 1.036 → 1.029 Quotientenregisterzeilen** | nachgerechnet | Nur die vier asymmetrischen Achter entfernt; symmetrische Achter und Siebener unverändert |
| Zweiter Lauf mit alter Präfixtabelle ebenfalls vollständig negativ; unabhängige Spaltenrechnung für 96 negative und 64 positive Skalarfälle | nachgerechnet | Kontrolle des neuen gemeinsamen Quotienten und des Suchbaums |

**Hergeleitet (Kern):** Die rohe Hebung aller vollständigen Fano-Orientierungen ist nicht mehr nötig. Stattdessen wird die ganze gemeinsame Orientierungsklebung mit einer wirklichen linearen Abbildung des Rohrechtsraums in einen höchstens sechsdimensionalen Raum durchgeführt. In der asymmetrischen Lage hat die zweite Slotrichtung dort nicht mehr zwei beliebige Transporterbits. Ihr η-freier Teil muss aus derselben alten Farbe 2 kommen. Insbesondere geht der Test nicht nur durch ℰ. Er hält die beiden Roh-Farbtransporterbits, den gemeinsamen Auswertungsschnitt, η und die tatsächlichen Brent-Ziele gleichzeitig fest, auch in Schnitten mit φ(γ)=0. Beide vollständig durchlaufenen Bäume erreichen dadurch kein volles Orientierungsblatt; der alte rohe Endlift bleibt im Programm als Sicherheitsnetz.

## 1. Eingänge und Abgrenzung

**Übernommen.** CA = `erkundung/char2-allgemein/`. AC = `CA/chatgpt-14-3-h4-achter.md`, §§1–3 und §6. KLB = `CA/chatgpt-14-3-h4-klebung.md`, §§1, 2.1, 3.1–3.3, 5; TR = `CA/chatgpt-14-3-h4-transporter.md`, §§1, 2.2, 4.1. Die dort genannten (IH₁₄), A–H, K, L, K4 (aus `erkundung/moonshots/claude/opus-satz-k-d-allgemein.md` §3), KV, KM, N und Punktdirektheit sind Eingänge. Keine Benutzung von R₂(14). Keine neue Gegenlesung der gesamten H4-Kette, keine Lean-Ausführung. Die asymmetrischen Register, Fix-U-Graphen, Schlüssellisten, unteren BR-Relationen, Slotmuster und die Vertreterzuordnung sind übernommen, nicht neu klassifiziert. Prüfsummen im ZIP.

**Übernommen.** A=F₂³, X=F₂¹⁴, ℰ:X→U, dim ker ℰ=1 mit Rohkern ⟨e⟩. In der gemeinsamen Normalform

```
U = A⊗M + ⟨4⊗η⟩,    dim M=4,
X₀ = ℰ⁻¹(A⊗M) = X_in, dim X₀=13.
```

Die Keilkarte ist 1↦η, 2↦η+γ, 3↦γ für γ∈M∖{0}. Paketpunkte P=1,Q=2; es gibt 23 reine Pfade, acht inaktive Ω, neun aktive Ω und sechs Y in zwei wirklichen Dreierpaketen. Die acht inaktiven Ω haben Punkte (p_i,q_i,p_i+q_i), verschiedene von null; Rechte (x_i,y_i,x_i+y_i), mit

```
ℰ(x_i)=p_i⊗ν_i, ℰ(y_i)=q_i⊗ν_i, ν_i∈M∖{0}.
```

Die Gruppen W_(c,p) sind punktdirekt, und die reinen Gruppen p⊗W_(c,p) bilden eine direkte Summe. Die kreuzenden Klassen q_i⊗x_i sind unabhängig modulo dem vollen reinen Tensorraum (K4). (AC §1.) Die inaktiven Gruppentupel sind unabhängig; κ₀=g=t=8, j=13; alte Gruppendimensionssummen b=(6,7,8). Beide ergänzenden Slots liegen in Farbe 2, mindestens einer mit η-Bit eins am Punkt 4. Die vollständigen Gruppendimensionssummen und Farbrechtsspanne haben β=(6,7,10), w=(6,7,9).

**Übernommen.** Für jeden aktiven Schlüssel (p,q,t₀,t₁) gelten die drei gemeinsamen Labelgleichungen (L)

```
p_c⊗v_c + [t_c,e₁] P⊗r_c + [t_c,e₂] Q⊗s_c ∈ B_c,
B_c = ⊕_p p⊗W_(c,p),
(p₀,p₁,p₂)=(p,q,p+q), (t₀,t₁,t₂)=(t₀,t₁,t₀+t₁).
```

Die unteren BR-Zeilen sind wirkliche vorgegebene Bildgleichungen am jeweiligen Punkt. Für b(p,q;x,y)=(p⊗x,p⊗y,q⊗x,q⊗y) sind die Brent-Ziele τ(z)=(0,z,z,0). Das native Dreierpaket an P besitzt die drei Produkte b(0,P;r₁+r₂,r₁), b(P,0;r₀,r₀+r₂), b(P,P;r₀,r₁), entsprechend Q. Diese Formeln werden aus KLB §§1–2 und TR §1 übernommen. Beide Pakete sind vollständig zu benutzen.

## 2. Neuer gemeinsamer Quotient: der zweite Slot liegt in derselben Farbe

### 2.1 Faktorisierung des Transporters

**Hergeleitet.** Setze α:F₂⁸→M, e_i↦ν_i. Im formalen Paarraum F₂¹⁶ sind (e_i,0),(0,e_i) die Endpunkte. Die inaktiven Gruppencodes L_c sind Unterräume von ker α. Der wirkliche Rohkern im Paarraum ist

```
L = (L₀,0)+(0,L₁)+diag L₂,  dim L=3.
```

Denn der Raum dieser Relationen ist enthalten im wirklichen Kern, und die wirklichen Endpunkte spannen X₀ der Dimension 13. Die Register liefern dim L=3; also ist die Inklusion eine Gleichheit. Hier L₂=0 und L₀∩L₁=0 (nur der Nullvektor im Schnitt). Die Karte (a,b)↦(α(a),α(b)) tötet L. Daher induziert sie eine tatsächliche lineare Abbildung

```
T_in : X₀ → M⊕M,
T_in(x_i)=(ν_i,0),    T_in(y_i)=(0,ν_i),
T_in(x_i+y_i)=(ν_i,ν_i).
```

Dies ist die g=t-Faktorisierung aus KLB §1, hier direkt formuliert im Paarraum. Man benötigt nicht T_in(e)=0. Der Transporter faktorisiert auf X₀, nicht a priori auf dem ganzen X.

**Nachgerechnet.** An allen 4.034 Registerzeilen: L₀ und L₁ haben 4 bzw. 2 Wörter, L₂={0}, L₀∩L₁={0}, jedes Codewort summiert die zugehörigen ν zu null. `finish.py` prüft dies unabhängig von der C++-Rangrechnung. Die alten acht z_i=x_i+y_i sind rechts unabhängig: ein diagonaler Relationsvektor (a,a) in L hätte a∈L₀∩L₁. Der alte Farb-2-Rechtsspann Z₀=span(z_i) besitzt mithin Dimension acht.

### 2.2 Der verschärfte Slottransport

**Hergeleitet.** Nenne den ersten η-tragenden Slot u, den anderen v. Setze ε=η_X(v)∈F₂, wobei η_X auf X₀ null ist und η_X(u)=1. Weil der neue Farb-2-Rechtsspann Dimension neun hat, gilt

```
W_2 = Z₀ + ⟨u⟩,       d := v + εu ∈ Z₀.              (D)
```

Tatsächlich liegt u nicht in X₀, also auch nicht in Z₀; der Spann Z₀+⟨u⟩ hat bereits den vorgeschriebenen Rang neun. Die η-Abbildung bestimmt den eindeutigen Koeffizienten ε. Wenn ε=1, liegen beide Slots am Punkt 4, sonst hat der zweite Slot einen beliebigen der registrierten Punkte p. Insbesondere hat ℰ(d)=p⊗m für ein m∈M, sowohl bei ε=0 als auch bei ε=1 (dann p=4).

**Hergeleitet.** Erweitere T_in linear auf X=X₀⊕⟨u⟩ durch T(u)=0. Für eine beliebige Nichtnullform φ:M→F₂ definiere

```
Ψ_φ : X → A⊕F₂²⊕F₂,
w ↦ (E_φ(w), (φ⊕φ)T(w), η_X(w)).
```

E_φ ist die A-Projektion von ℰ nach Anwenden von φ auf den M-Anteil und Nullsetzen der äußeren η-Koeffizientenrichtung. Der letzte Summand ist die wirkliche η_X. Für S={i:φ(ν_i)=1} gilt exakt

```
Ψ_φ(x_i)=(p_i,1,0,0), Ψ_φ(y_i)=(q_i,0,1,0)   (i∈S);
Ψ_φ(x_i)=Ψ_φ(y_i)=0                          (i∉S).
```

In Farbe 2 ist der alte Bildspann Z₂,φ=span{(p_i+q_i,1,1,0):i∈S}. Er wird nicht durch drei unabhängige Farbwerte ersetzt. Insbesondere folgt aus (D)

```
Ψ_φ(u)=(4a,0,0,1),     a∈F₂;
Ψ_φ(d)=(p b,t,t,0) ∈ Z₂,φ,   b,t∈F₂;
Ψ_φ(v)=Ψ_φ(d)+εΨ_φ(u).                              (SD)
```

Der zweite Slot besitzt also im η-freien Teil **nur einen** Transporterbitwert; noch stärker muss der ganze Vektor im alten, aus denselben Orientierungen bestimmten Z₂,φ liegen. Es ist nicht zulässig, den Bitwert t auf null zu setzen. Die erste Slotkorrektur a und beide Werte b,t werden vollständig durchlaufen. Gegenüber dem alten asymmetrischen Test (TR/KLB) ist dies eine echte Verstärkung: dort durfte der zweite Slot beide Transporterbits frei wählen, solange sein Gesamtbild im gemeinsamen Z lag.

**Hergeleitet.** Der gesamte rechte Bildraum Z=im Ψ_φ ist der Spann der gezeigten Inaktivbilder und Ψ_φ(u). Sein A-Projektionsrang auf den Inaktiven ist drei: ℰ(X₀)=A⊗M und φ≠0. Projizierte Gruppen und Kreuzprodukte kommen aus genau diesen Inaktivbildern und den zwei Slotbildern. Dass sich unter Ψ_φ verschiedene Ω oder Pfade identifizieren können, ist unproblematisch: für den notwendigen Test wird der Spann der wirklichen Produkte verlangt, nicht ihre Unabhängigkeit im kleineren Bild. Die φ-Auswertungen der Gruppe mit derselben Orientierung dürfen deshalb als Mengen geführt werden, nicht aber als neue, je Schnitt frei gewählte linke Orientierungen.

## 3. Exakter Test eines abgeschlossenen Schnitts

**Übernommen/Hergeleitet.** Im sechsdimensionalen Koordinatenraum A⊕F₂²⊕F₂ verwenden wir Bits 0–2 für E_φ, Bits 3–4 für T_φ und Bit 5 für η_X. Die ursprünglichen H-Symbole 0,1,2,3 bedeuten 0,η,η+γ,γ. Nach dem Schnitt ist h=φ(γ); aus dem γ-Anteil wird der entsprechende A-Wert mal h, die η-Komponente bleibt unverändert. Das gilt auch h=0. Die in den Fix-U-Graphen vorgegebenen repräsentativen H-Werte liefern für jeden aktiven Schlüssel genau eine gemeinsame η-Korrektur: addiere an den drei Punktbildern entweder überall 0 oder jeweils den eigenen Punkt mal η, so dass η nur an Punkt 4 auftritt. Diese Wahl wird wie in TR §3.1 bestimmt; C++ und die unabhängige Python-Graphlesung prüfen Eindeutigkeit. Der γ-Anteil wird dabei nicht verändert.

**Hergeleitet.** Für jeden festen abgeschlossenen Schnitt und jede Wahl (SD) werden die sechs nativen Rechten mit je drei freien Bits angesetzt: eine ausgerichtete E_φ-Korrektur am jeweiligen Paketpunkt und zwei T_φ-Korrekturen. Die neun aktiven Ω besitzen je fünf freie Bits: ein gemeinsamer E_φ-Koeffizient an p,q sowie zwei beliebige T_φ-Bits je Recht. Das dritte Recht ist ihre Summe. Insgesamt 63 binäre Variablen. Beide T-Werte der aktiven Rechten sind bewusst unabhängig; keine stillschweigende zusätzliche Transporterbedingung auf den Aktiven.

Erzwungen werden in einem einzigen affinen System:

1. Sämtliche sechs nativen Rechte und 18 aktiven Endpunkte liegen in Z.
2. Die unteren BR-Zeilen werden nur auf E_φ und η_X geprüft, also modulo der entsprechend projizierten B_c. Ihre Roh-T-Werte werden nicht als bekannt ausgegeben.
3. Die drei aktiven (L)-Gleichungen je Schlüssel gelten modulo des tatsächlichen projizierten B_c, mit den gleichen nativen Rechten und den gleichen fünf aktiven Korrekturbits über alle drei Farben.
4. Die reinen Produkte sind die tatsächlichen projizierten Paare: bei Farbe 0 b(p,0;x,x), b(p,p;x,0); bei Farbe 1 b(0,p;x,x), b(p,p;0,x); bei Farbe 2 b(p,0;0,x), b(0,p;x,0). Dazu kommen die projizierten acht Inaktivprodukte und die beiden Slots; die an φ unsichtbaren Produkte sind null. (KLB/TR.)

**Hergeleitet.** Die Produktprüfung erfolgt entlang desselben affinen Lösungsraums. Ist er leer, scheitert die Wahl. Andernfalls bestimme einen Punkt w₀ und eine Basis k_i des homogenen Kerns. Weil die linken Faktoren feststehen, ist jedes einzelne der 15 noch fehlenden Produkte f_j(w) affin-linear in w. Der Spann der festen Produkte, der f_j(w₀) und aller Einzeldifferenzen f_j(w₀+k_i)+f_j(w₀) ist ein Oberraum jeder wirklichen Wahl. Er muss alle τ(A⊗Z) enthalten. Ist die Zahl der freien Bits höchstens acht, werden zusätzlich alle tatsächlichen affinen Kombinationen durchlaufen: Jede zulässige Kombination muss gemeinsam τ(A⊗Z) enthalten und nach (IH₁₄) Produktrang mindestens 5 dim Z haben (dim Z≤6). Es werden keine Produkte verschiedener Lösungen zum tatsächlichen Rangtest zusammengeworfen. Bei mehr als acht freien Bits bleibt ein positiver Oberraum **als möglich** erhalten; das ist kein Ausschluss.

**Hergeleitet.** Ein echter Rohdatensatz gäbe für jede seiner Formen φ mindestens eine solche Projektion. Die Schnittprüfung ist damit notwendig, selbst weil T auf dem äußeren Slot festgelegt, die aktiven T-Werte aber frei gelassen wurden. Diese Eigenschaft braucht man nur für Schnitte |S|≤4. Der Suchbaum verwendet **alle** solchen Schnitte der 15 Nichtnullformen, einschließlich h=0, und speichert das Ergebnis unter der tatsächlichen Menge orientierter Punktpaare, Graphnummer, zweitem Slotpunkt, ε und h. Gleiche Schlüssel liefern dieselben Bedingungen. Insbesondere wird kein positives lokales Modell als globale Faktorliste gewertet.

## 4. Abdeckung und vollständige Suchbäume

### 4.1 Symmetrie der Koeffizienten, nicht der festen linken Punkte

**Hergeleitet.** Ein Koeffizientenautomorphismus F∈GL(M), eine Indexpermutation π und F(ν_i)=ν'_{π(i)}, F(γ)=γ' transportieren die Codewörter L_c auf dieselben Codewörter des neuen Datensatzes. Die Transformation auf U ist id_A⊗F und η↦η, auf X₀ gemeinsam über den formal gepaarten Indexraum und auf X durch Wahl des η-Slots. Sie ändert keine linken Punkte, Labels, Graphnummer oder Slottypen. Sämtliche verwendeten linearen Bedingungen, Gruppen-, Produkt- und Brent-Ränge bleiben erhalten; die Keilkarte wird von γ nach γ' transportiert. Somit genügt innerhalb jeder solchen Bahn ein tatsächlicher Vertreter aus dem übernommenen Register.

**Nachgerechnet.** Die ersten vier ν jeder der 21 Koeffizientenlisten bilden die Standardbasis. `orbits.py` durchläuft alle 8! Permutationen pro Liste; durch die Bilder der ersten vier Koeffizienten ist F bestimmt. Invertierbarkeit, die vier übrigen Bilder, γ und die vollständigen drei Codewortmengen werden überprüft. Es gibt 830 Vertreter innerhalb der 4.034 ursprünglichen Zeilen. Unabhängig stellt `finish.py` anhand der ausgegebenen Transformationszertifikate für **jede** der 4.034 Zeilen die Abbildung auf ihre Vertreterzeile nach. Auch alle im Orientierungsbaum benutzten Stabilisatorelemente werden so einzeln geprüft.

| Graph | ursprüngliche Wahlen | Vertreter |
|---:|---:|---:|
|793|1.556|394|
|794|897|164|
|809|897|164|
|810|684|108|
|Summe|4.034|830|

**Hergeleitet.** Innerhalb einer Zeile dürfen die Stabilisatoren von ν-Liste, γ und L_c die Orientierungsindizes permutieren. Die eigentliche Suchreihenfolge ist deterministisch und bleibt während des Baums fest. Man behält das lexikographisch kleinste Tupel seiner Stabilisatorbahn in dieser Reihenfolge: vergleiche ein Präfix mit seinem permutierten Bild, solange beide verglichenen Positionen bereits vergeben sind; erst ein feststehender lexikographischer Nachteil verwirft den Knoten. Sobald eine Seite unbekannt ist, wird der Vergleich ohne Ausschluss beendet. Das lexikographische Minimum einer Bahn kann dadurch niemals entfallen. Kein GL₃ der festen linken Graphpunkte wird herausgeteilt. Ebenso löst die Äquivalenz der Zeilen die frühere CAP-Klassifikation nicht durch Annahme ab: CAP und Erstzeugen werden gleichermaßen als noch zu entscheidende Datensätze behandelt.

### 4.2 Präfixbedingungen und Rechnung

**Übernommen/Hergeleitet.** Der eigentliche Baum vergibt je Inaktivindex einmal eines der 42 orientierten Fano-Paare (p,q), p≠q, beide nichtnull. Er behält die alten Gruppengleichheiten und die disjunkten γ-Träger (AC §3, KLB §2.4) bei. Alle vier Graphen verlangen ausschließlich reine γ-Werte in Farbe 2, aus BR-Labelnullkombinationen. Abgesehen vom Punkt des η-freien Ergänzungsslots müssen diese Werte im alten Inaktivspannung liegen; falls beide Slots η=1 haben, ist der Ausnahme-Punkt 4. In allen übrigen Gruppen muss γ als Summe der entsprechenden ν auftreten. Inklusionsminimal ist eine solche Darstellung unabhängig; ihre Erweiterung um die erzwungenen Gleichheitsblöcke ist notwendig disjunkt von den Darstellungen anderer Punkte. Der Prüfer hält sämtliche disjunkten Darstellungen gleichzeitig vor, nicht je Schnitt neu gewählt.

Die formalen Rechte modulo L werden bereits im Präfix zu wirklichen Gruppelementen. Fordere Punktdirektheit, die alten Gruppendimensionsgrenzen (6,7,8), sowie P_E und P_K von AC §2: der gemeinsame Auswertungskern hat höchstens Dimension eins, die puren Tensoren sind direkt und die kreuzenden Klassen unabhängig modulo ihnen. Jede notwendige Rangbedingung bleibt bei Weglassen noch nicht vergebener Produkte notwendig. Beim Abschluss eines Schnitts wird zusätzlich §3 mit (SD) geprüft. Ein vollständig erreichtes Blatt würde den alten tatsächlichen Rohlift aus AC §3.3 mit E+f, allen wirklichen Slotkoeffizienten und rohen Label-/Brent-Gleichungen ausführen. Hier wird dieses Blattprogramm nicht benötigt.

**Nachgerechnet.** Zwei vollständige Baumdurchläufe. Der Hauptlauf `standalone.cpp` setzt bei den Schnitten **keine** alten Präfixtabellen voraus, sondern prüft nur den tatsächlich abgeschlossenen Schnitt nach §3; der Vergleichslauf `full.cpp` behält zusätzlich die älteren partiellen h=1-Tabellen aus KLB/AC. Die 100.000-Knoten-Grenze je Vertreter wird in beiden Varianten ausdrücklich als CAP ausgewiesen, falls sie erreicht wird.

| Zählung | Hauptlauf ohne alte Präfixtabelle | Vergleich mit alter Präfixtabelle |
|---|---:|---:|
|Vertreter vollständig negativ|830|830|
|CAP|0|0|
|Besuchte Knoten|871.644|385.075|
|Vollständig vergebene Orientierungen (Blätter)|0|0|
|Verschiedene tatsächlich berechnete Skalarschlüssel|198.914|140.050|
|Lokal mögliche Skalarschlüssel|19.755|14.009|
|Darunter wegen >8 freier Bits konservativ behaltene Oberräume|14|6|
|Verwerfungen an abgeschlossenen Skalarschnitten|2.433.512|1.283.518|
|Lexikographische Symmetrieverwerfungen|867.043|569.122|
|Verwerfungen durch den Präfix-Tensorrang|15.378|1.662|

**Nachgerechnet.** Die beiden Restregister sind leer. Die alten 1.601 rohen Erstzeugen sind nicht mit den 1.601 Wahlen gleichgesetzt; in diesem neuen Baum wurden alle Fortsetzungen unter den notwendigen Bedingungen und unter den explizit zertifizierten Symmetrien entschieden. Es gibt keinerlei Streichung aus einer Suchgrenze. Da kein vollständiges Orientierungsblatt erreicht wird, wird auch kein Rohmodell an einer nur hypothetischen Roh-Bedingung verworfen. Ein binärer 69er ist nicht gefunden.

## 5. Registeranschluss und Gegenproben

**Nachgerechnet.** Durch Vergleich der vollständigen alten Zeilen (Originalindex und Inhalt) sind alle 4.034 Wahlen zugeordnet. Jede der vier Graphnummern besitzt jetzt keine Wahl mehr. Die vier asymmetrischen Restzweige der Masken 215,241,265,286 hängen laut alter Vertreterzuordnung ausschließlich an diesem Graphensatz. Für alle übrigen Zweige bleiben dieselben sechs Graphen 890,898,904,907,908,909. Das Registernachprogramm nimmt sieben Zeilen des asymmetrischen Quotientenvertreters 9 heraus. Es ändert keine symmetrische Orientierung, keine Siebenerzeile, keine H5- oder H6-Zeile. Ergebnisdateien:

- `ref/asym-rest-final.txt`: leer;
- `ref/branches-final.jsonl`: 44 statt 48 (40 symmetrische Achter, vier Siebener);
- `ref/graphs-final.jsonl`: sechs statt zehn;
- `ref/qregister-final.jsonl`: 1.029 statt 1.036.

**Nachgerechnet.** Drei Arten Gegenproben:

1. `independent.py` liest die rohen Graphsymbole unabhängig, konstruiert für dieselben Slotoptionen die affinen Residuen als einzige zusammenhängende binäre Spalte; es eliminiert Spalten statt der C++-Zeilensysteme. 160 deterministisch ausgewählte, nach Graph, h, η und Positivität geschichtete Skalarschlüssel (96 negative, 64 positive) werden einschließlich Brent-Oberraum und der tatsächlichen kleinen affinen Lösungsräume unabhängig nachgerechnet. Alle stimmen überein. Damit wird insbesondere geprüft, dass die Skalarprüfung noch positive Möglichkeiten kennt und nicht bloß wegen einer falsch codierten rechten Seite alles ablehnt.
2. Eine direkte lineare Modell-Gegenprobe setzt x₀,y₀ sowie ein äußeres u in einen wirklichen binären Fünfraum. Der alte Farb-2-Vektor d=x₀+y₀ wird auf (3,1,1,0) abgebildet. Er gehört zum alten Farb-2-Bildspann. Die absichtlich falsche Bedingung, dieser Transporterwert müsse null sein, verwirft ihn; der Negativlauf muss genau die Assertion `false zero-transport condition detected` liefern. Die korrekte (SD)-Variante akzeptiert ihn. Dies ist eine algebraische Gegenprobe, keine behauptete Brent-Zerlegung.
3. Die mitgelieferten generischen AC-Kontrollen vergleichen 2.280 direkte Rohquotienten mit der Präfixkern-/Gruppendirektheit und rechnen die Ranginvarianz in allen 168 GL₃-Rahmen nach. Die bewusst falsche formale Ein-Kern-Bedingung wird erkannt. Diese Kontrollbeispiele sind ebenfalls keine zusätzlichen Eingänge zur asymmetrischen Lage.

**Nachgerechnet.** Alle 4.034 Zeilen-Äquivalenzzertifikate und alle tatsächlich benutzten Indexstabilisatoren werden unabhängig darauf geprüft, dass sie jeweils eine invertierbare Transformation des Viererraums mit der richtigen γ- und Codeabbildung liefern. Die Primärrechnung verwendet die alten Eingangswahlen; deren Herleitung aus den ursprünglichen H4-Masken wird hier nicht nochmals neu aufgezählt.

## 6. Was sich ergibt

**Hergeleitet.** Die vier asymmetrischen Masken sind unter den genannten Eingängen ausgeschlossen. Die Rechnung ist kleiner geworden, als die alte Rohvollsuche nahelegte: der exakt nötige Rohtransport in einem gemeinsamen sechsbitigen Quotienten und die lineare Abhängigkeit (D) genügen.

**Vermutet (kein zusätzlicher Eingang):** Der symmetrische Achter sollte als nächstes ebenfalls mit T_in auf X₀ behandelt werden, wenn t=g. Die spezielle Verschärfung (D) darf dort aber nicht ohne Prüfung übertragen werden: bei einer Farbe mit w_c=β_c und zwei wirklich unabhängigen Slots kann der zweite Slot nach Abzug der η-Richtung gerade außerhalb des alten Farbrechtsraums liegen. Für t>g braucht man außerdem zuerst den gemeinsamen Relationsannullator aus AC §5; nur die dort zulässigen φ können benutzt werden. Die hier verwendete vollständige Faktorisierung ist dafür nicht automatisch vorhanden.

## 7. Reproduktion

**Nachgerechnet.** Das ZIP enthält den eigenen C++17- und Python-Prüfer, die übernommenen Eingaberegister, die Transformationszertifikate, Referenzausgaben, die tatsächlichen Restregister und Prüfsummen der gelesenen Repo-Dateien. Keine Kopie von CLAUDE.md oder fremden Berichten. `run.sh` ist POSIX-sh, setzt PYTHONSAFEPATH=1, benutzt höchstens zwei rechnende Prozesse parallel, vergleicht sämtliche neuen Register und beide Skalartabellen byteweise und fordert für die absichtlichen Gegenproben genau den vorgesehenen Fehler. Keine Änderung im Repo.


**Nachgerechnet (Laufvermerk):** Der vollständige frische Replay `PYTHONSAFEPATH=1 sh run.sh` endete nach 1m05.555s Realzeit mit Rückgabecode 0. Alle Referenzvergleiche waren byteidentisch, einschließlich beider vollständigen Skalartabellen, der Transformationszertifikate und der drei Restregister. Gemessen auf der verfügbaren Cloud-CPU mit höchstens zwei gleichzeitigen rechnenden Prozessen. Die Rechenzeit auf anderen Prozessoren kann abweichen; die Knotenzahl ist fest.
