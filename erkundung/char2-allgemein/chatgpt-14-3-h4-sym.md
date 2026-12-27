Außerhalb der Stufen, ungeprüft, kein Status.

# 14.3 H4: das symmetrische Außenregister

Lesestand: `1eaaf1dd1a1d6f0b0dfd1c52ec564662d574b067` (main, erster Commit mit `erkundung/char2-allgemein/auftrag-chatgpt-14-3-h4-sym.md`; im Elternstand fehlte die Datei). Repo nur gelesen.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Gemeinsamer Transporterquotient auch ohne asymmetrische Slotbedingung (D) | hergeleitet | symmetrisches H4, t=g |
| Eine gemeinsame Defektlinie statt unabhängig gewählter Schnittkerne | hergeleitet | t=g+1, j=13 |
| Siebenbitquotient mit gemeinsamer affiner Zusatzlabel-Familie | hergeleitet | j=12, t=g=7 |
| 17 284 Code-γ-Wahlen zu 4 101 wirklichen Vertretern | nachgerechnet | vier symmetrische Masken |
| 17 284 → 0, 44 Zweige → 0 | nachgerechnet in beiden vollständigen Durchläufen | Masken 656, 689, 727, 757 |
| H4-Außenregister zusammen mit dem getrennten Asym-Bericht leer | hergeleitet aus den beiden Registerleerungen, bedingt auf übernommene Eingänge | H4 außen, nicht H5/H6 |

**Nachgerechnet:** Der erste vollständige Suchlauf und der getrennte Nachlauf der letzten CAP-Zeile waren negativ. Nach einem Rechnerneustart wurden Programme und Referenzen aus den erhaltenen Eingangsregistern und der protokollierten Reduktion rekonstruiert. Die ursprüngliche Endbilanz steht in `ref/observed-before-reset.txt`; sie ist nicht die Ausgabe der rekonstruierten Fassung. Der erneute Lauf der rekonstruierten Fassung liefert dieselbe Endbilanz und insbesondere exakt dieselben 3 776 544 lokalen Rohmodelle. Beide parallelen Hauptketten endeten mit Code 0; die Kontroll- und Abschlussprogramme wurden außerdem mit PYTHONSAFEPATH=1 nachgelaufen. Die zweiteilige Rechnung samt CAP-Nachlauf dauerte ungefähr sechs Minuten, mit Registervorbereitung und Kompilation rund sieben Minuten. Der POSIX-Wrapper führt genau diese Komponenten aus und vergleicht die Referenzen; der zusammenhängende Wrapper wurde in dieser rekonstruierten Fassung noch nicht ein drittes Mal vollständig durchlaufen.

## 1. Eingänge und Umfang

**Übernommen.** CA = `erkundung/char2-allgemein/`. AC = `CA/chatgpt-14-3-h4-achter.md`, §§1–3, 5–6; AS = `CA/chatgpt-14-3-h4-asym.md`, §§1–3; KLB = `CA/chatgpt-14-3-h4-klebung.md`, §§1, 2.1, 3.1–3.3, 5; TR = `CA/chatgpt-14-3-h4-transporter.md`, §§1, 2.2, 3.1, 4.1. Verwendet werden die dort genannten (IH14), A–H, K, L, K4 (aus `erkundung/moonshots/claude/opus-satz-k-d-allgemein.md` §3), KV, KM, N und Punktdirektheit. Übernommen werden die Fix-U-Graphen, Schlüssellisten, unteren BR-Relationen, Code-γ-Register und die tatsächlichen Slot- und Labelregister aus AC und AS. Keine Annahme von R₂(14)=70. Die asymmetrischen Masken 215, 241, 265, 286 sind in AS behandelt, nicht nochmals durch diesen Lauf. Keine Analyse von H5 oder H6.

**Übernommen:** In der symmetrischen Lage gilt β=w=(7,7,9), also sind die rechten Gruppen einer Farbe in direkter Summe. Die alten Gruppendimensionen b und die Zahl der noch fehlenden reinen Slots stammen aus `smallprofiles.txt`. Das gesamte Register stellt 23 reine Pfade (46 Produkte), 17 Ω und 6 Y aus zwei nativen Dreierpaketen dar. Insgesamt 69 Produkte. Die Zahl der inaktiven Ω ist g=κ₀∈{7,8}; t ist die Summe der Dimensionen der alten Farbgruppen, j die Dimension des wirklichen gemeinsamen inaktiven Rechtsraums X_in.

**Nachgerechnet:** Das Endregister nach AS enthält 44 Zweige der vier symmetrischen Masken, sechs Graphen 890, 898, 904, 907, 908, 909, 1 029 Quotientenregisterzeilen mit insgesamt 6 533 Labelmodellen. Die Liste der 916 früheren Shape-Indizes hat nach Abgleich mit diesem Register 908 tatsächlich zulässige Shapes. Ein Shape enthält Graph, Slottypenträger, η-Maske und Profil-ID; mehrere tatsächliche Slots können denselben Typ haben. Deshalb wird beim Übergang zum wirklichen Modell niemals nur die Trägermaske benutzt.

| Profile (smallprofiles-ID) | g | j | t | Code-γ-Wahlen | Vertreter |
|---|---:|---:|---:|---:|---:|
| 0–5 | 7 | 12 | 7 | 3 031 | 1 079 |
| 6–8 | 7 | 13 | 7 | 382 | 165 |
| 9 (N₁) | 7 | 13 | 8 | 1 | 1 |
| 11–13 | 8 | 13 | 8 | 11 868 | 2 454 |
| 14 | 8 | 13 | 9 | 2 002 | 402 |
| Summe | | | | 17 284 | 4 101 |

**Nachgerechnet:** Die Anzahl der ursprünglichen Shape-Inzidenzen war 253 507. Profil 10 gehört zum asymmetrischen Teil, nicht hierher.

## 2. Der gemeinsame Transporter

**Übernommen (AC, KLB):** A=F₂³, M=F₂⁴, X=F₂¹⁴. Die gemeinsame Auswertung E hat Bild U=A⊗M⊕⟨4⊗η⟩ und eindimensionalen Kern ⟨e⟩. Die vorliegende Normalisierung hat native Paketpunkte P=1, Q=2 und ausgezeichneten Außenpunkt 4. X₀=E⁻¹(A⊗M) hat Dimension 13. Für den i-ten Inaktivindex besitzen die drei rechten Vektoren x_i,y_i,x_i+y_i die Auswertungen p_i⊗ν_i,q_i⊗ν_i,(p_i+q_i)⊗ν_i. Jedes (p_i,q_i) läuft durch die 42 geordneten Paare verschiedener Fano-Punkte. ν_i≠0; die ν_i spannen M. Vektoren derselben Gruppe haben gemeinsame Farbe und linken Punkt.

**Hergeleitet:** Setze V₀=F₂^g⊕F₂^g. Der erste Block bezeichnet die x_i, der zweite die y_i. Für die drei Wortcodes L_c der tatsächlich übernommenen Zeile gilt L_c⊆ker α mit α(a)=Σ_i a_iν_i. Die drei reinen Relationsräume im formalen Paarraum ergeben
```
L=(L₀,0)+(0,L₁)+{(a,a):a∈L₂},   V=V₀/L.
```
Die tatsächliche Abbildung V→X_in besitzt Kerndimension δ=t−g und die Dimension von V ist j+δ. Auf V ist die lineare Abbildung T=(α,α) nach M² wohldefiniert. Insbesondere ist sie für δ=0 eine wirkliche Abbildung auf X_in. Für j=13 gilt X_in=X₀. Erweitere T nach X durch Setzung T=0 auf einem ausgewählten η-Slot außerhalb X₀; eine lineare Fortsetzung existiert. Das ist nicht die Annahme, dass T(e)=0 oder dass alle zusätzlichen Slots denselben Transporterwert hätten. Die Bedingung (D) aus AS wird nicht übernommen: hier ist β=w und die zweite Slotrichtung kann tatsächlich unabhängig sein.

**Hergeleitet (δ=1):** Die formale Auswertung E_V hat bei j=13 einen zweidimensionalen Kern. Die wirkliche Quotientenlinie ist einer der drei nichtnull Vektoren d dieses Kerns. Schreibe J=T(d)=(J₀,J₁)∈M². Für jeden linearen Schnitt φ:M→F₂ ist die Abbildung
```
(E_φ,T_φ mod ⟨(φ(J₀),φ(J₁))⟩,η_X)
```
auf dem wirklichen X_in wohldefiniert. Der η-Slot dient wieder als Ergänzung und Scherungsnormierung. Beweis: E_V(d)=0 und durch den zweiten Quotienten wird auch T_φ(d) null. Die η-Koordinate ist auf X_in null. Damit vernichten alle Komponenten d und faktorisieren durch V/⟨d⟩. Dies gilt auch dann, wenn φ(J₀) oder φ(J₁) nicht null ist. Für das zwei Bit lange Transporterbild werden die kanonischen Reste modulo der jeweiligen Defektlinie gebildet: ist das höchste Bit von def im Wert t gesetzt, ersetze t durch t+def, sonst belasse t. Für def=0 ist der Rest t selbst.

**Hergeleitet:** Die möglichen J-Werte sind höchstens die 256 Elemente von M². Halte pro Shape gleichzeitig eine 256-Bit-Menge, ursprünglich ganz M². Bei jedem vollständig orientierten Schnitt lösche genau die J mit unzulässigem projizierten def. Die Schnittkerne werden also nicht unabhängig neu gewählt. Ein wirklicher d liefert ein einziges J für alle φ und kann nicht verlorengehen, solange jede einzelne Schnittbedingung notwendig ist.

**Hergeleitet:** Bei Sättigung muss d nicht nur in ker E liegen. Wegen K4 und der Gruppendirektheit darf kein p⊗d für p≠0 im Raum aus puren Gruppentensoren und den kreuzenden q_i⊗x_i liegen; sonst fällt beim Quotienten die erforderliche unabhängige Klasse oder ein purer Tensor. Auch dürfen zwei verschiedene Rechtsgruppen durch d nicht identifiziert werden. Dies wird im formalen V direkt geprüft. Danach sind nur die tatsächlichen drei Linien zu testen. Das T-Bild eines zulässigen d wird mit der bis dahin gehaltenen J-Menge verglichen. Gibt es mehrere d mit demselben J, genügt im Präfix ihre Vereinigung. Der Endlift prüft die tatsächliche Linie separat.

## 3. Einzelne Schnitte und ihre Kopplung

**Hergeleitet:** Für φ≠0 sei S_φ={i:φ(ν_i)=1}. Der aus dem Wirklichen abgeleitete Schnitt liefert für jeden i∈S_φ die projizierten Rechten (p_i,1,0) und (q_i,2,0), wobei die mittlere Komponente das Zwei-Bit-Transporterlabel (gegebenenfalls dessen kanonischer Rest) ist. Die dritte Rechte ist die Summe. Alle übrigen Inaktiven projizieren auf null. Es genügt, die Schnitte mit |S_φ|≤4 zu verwenden; das ist eine Auswahl notwendiger Bedingungen, keine Gleichsetzung mit allen Schnitten. Der alte E-Bildtest von AC filtert zunächst die gemeinsamen orientierten Stützgruppen. h=φ(γ) ist bekannt, auch h=0 wird geprüft.

**Hergeleitet:** Rechte im Schnitt werden als Bits 0–2 (E_φ), 3–4 (T_φ), 5 (η_X) dargestellt. Für einen festen Graphen und eine wirkliche Slotliste sei W₀ der inaktive Bildspann. Der erste Slot mit η=1 hat in der Fortsetzung T=0; sein E_φ-Teil ist a·p mit a∈F₂, sein η-Bit eins. W=W₀ plus dieser Richtung. Alle übrigen Slots müssen im gemeinsamen W liegen. Ihre E_φ-Korrekturen und Transporterbits werden vollständig durchlaufen. Anders als in AS ist gerade nicht verlangt, dass ihr η-freier Teil in der alten Farbe 2 liegt. In n=7,j=13 gibt es entsprechend mehr als zwei Slots; dieselbe Fortsetzung und der gemeinsame Spann gelten.

**Hergeleitet:** Für j=12,δ=0 ist X_in nur ein zwölfdimensionaler Unterraum von X₀. Wähle eine zweite Quotientenkoordinate ζ auf X/X_in neben η_X. Das wirkliche Zusatzregister gibt je Slot die beiden Bits η,ζ an; die Slotbilder spannen den Quotienten. Die sechs nativen und 2(17−g) aktiven Rechte besitzen ebenfalls ihre gemeinsamen η- und ζ-Bits. Der zweite Anker ist ein Slot mit von der ersten η-Richtung unabhängigem Quotientenvektor. Setze T auf beiden Ergänzungsvektoren null; dies ist eine Fortsetzung auf einer Basis, keine Restriktion der echten Rechten. Erhalte somit den Siebenbitraum mit zusätzlichem Bit 6. Der alte φ-Bildrang der E-Komponente beträgt mindestens zwei: ker(id_A⊗φ) ist neundimensional, E(X_in) hat Dimension mindestens elf. Nach Ergänzung aller Slots muss der E-Bildrang drei sein, da E(X)=U.

**Nachgerechnet:** Normalisierung der wirklichen Slotliste durch Sortieren der Tripel (Typ,η,ζ) ergibt aus 6 533 Einträgen 6 527 verschiedene Modelle. Für den Siebenbitfall sind die 748 Familien mit jeweils gleicher Slotliste und η-Labelbelegung hinsichtlich der ζ-Labelbelegung tatsächlich affine Mengen. Ihre Größen sind 1:110, 2:196, 4:140, 8:142, 16:92, 32:56, 64:12. `prep.py` berechnet aus dem tatsächlichen Register den affinen Ursprung und die Differenzbasis. `controls.py` expandiert diese Basis wieder als Menge und vergleicht direkt alle Einträge. Keine Vergrößerung zu unabhängig wählbaren ζ-Bits.

**Hergeleitet:** Im Siebenbitbaum sind auch die vier Kontraktionen des Transporterraums notwendig: vollständiges Vergessen beider Transporterbits sowie die drei Quotienten modulo einer Linie. Der volle Quotient muss trotzdem bestehen. Die Zusatzbits und die gemeinsame affine Parameterwahl werden in jeder Kontraktion beibehalten. Diese Reihenfolge beschleunigt den Test, sie ist keine zusätzliche geometrische Voraussetzung.

## 4. Native, aktive und Brent-Gleichungen

**Übernommen (KLB §§1–2, TR §1, AS §3):** Im Schnitt hat das Produkt mit linken p,q und rechten x,y die vier Blöcke
```
b(p,q;x,y)=(p⊗x,p⊗y,q⊗x,q⊗y).
```
Die Ziele lauten τ(z)=(0,z,z,0), z∈A⊗W. Für jedes native Dreierpaket am Punkt p sind die Produkte b(0,p;r₁+r₂,r₁), b(p,0;r₀,r₀+r₂), b(p,p;r₀,r₁). Für die drei Farben sind die zwei reinen Produkte bei einer Rechte x am Punkt p:
c=0: b(p,0;x,x), b(p,p;x,0);
c=1: b(0,p;x,x), b(p,p;0,x);
c=2: b(p,0;0,x), b(0,p;x,0).

**Hergeleitet:** Für die sechs nativen Rechten verwende je drei freie Bits, ein eigenes E_φ-Bit am nativen Punkt plus zwei T-Bits. Jede aktive Ω hat ein gemeinsames E_φ-Bit am jeweiligen Punktpaar p,q und je zwei T-Bits. Die η-Bits werden aus der tatsächlichen rohen Schlüsselbelegung gelesen; es gibt genau die gemeinsame η-Korrektur pro Schlüssel, welche η nur am Punkt 4 zulässt. Rohe Symbole 1,2,3 bedeuten η,η+γ,γ. Die γ-Komponente wird mit h multipliziert. Im Siebenbitfall addiere zu diesen Variablen die gemeinsame affine ζ-Parameterfamilie. Die dritte Rechte ist stets die Summe der beiden ersten. Jedes native und aktive Recht muss in W liegen.

**Hergeleitet:** Die unteren BR-Zeilen werden im E+η-Bild modulo der tatsächlichen puren Farbhülle geprüft; die aktiven Labelgleichungen verwenden die volle projizierte Hülle. Jede solche Zugehörigkeit ist ein lineares Gleichungssystem über F₂ in denselben Variablen. Für die zweiteilungsfreie Elimination gilt: zuerst die konstante Restspalte und jede freie Bitspalte modulo der entsprechenden Hülle reduzieren. Jede Restkoordinate liefert eine Zeile des Systems. Das ist genau die notwendige Bedingung, nicht eine getrennte Lösungswahl pro Zeile oder Farbe.

**Hergeleitet:** Sei z₀ eine partikuläre Lösung und K eine Basis des homogenen Lösungskerns. Bei festen linken Faktoren ist jedes der übrigen Produkte eine affine Funktion der K-Koordinaten. Ein Oberraum aller möglichen Produktspannen wird erzeugt durch den festen puren/kreuzenden Grundspann, die Produkte bei z₀ und für jedes k∈K die entsprechenden Produktdifferenzen bei z₀+k. Fehlt darin ein Brent-Ziel, fällt der Fall. Auch wenn der Grundrang plus Zahl der noch einzusetzenden Produkte kleiner als 5·dim W ist, fällt er nach (IH14) für die betrachteten Breiten. Hat der affine Lösungsraum höchstens acht freie Bits, werden sämtliche tatsächlichen Lösungen mit Produktspann und allen Brent-Zielen geprüft; andernfalls wird ein positives Oberraumergebnis konservativ beibehalten. Dies ist entscheidend: ein positiver Oberraumtest ist kein konstruierter 69er. Andere freie Bits im Quotienten werden nur über W-Zugehörigkeit eingeschränkt und nicht stillschweigend gleichgesetzt.

## 5. Vollständiger Orientierungsbaum und roher Endlift

**Hergeleitet:** Ein Koeffizientenautomorphismus F∈GL(4,2) und eine Indexpermutation π mit F(ν_i)=ν'_{π(i)}, F(γ)=γ' und π(L_c)=L'_c transportieren den gesamten Paarraum, die Auswertung und alle Gruppengleichheiten. Die linken Punkte, Farben, Graphnummer und Slottypen bleiben fest. Deshalb dürfen tatsächliche Vertreter des Code-γ-Registers verwendet werden. Die zugehörigen Shapes werden vereinigt, niemals durch Schnitt verkleinert. Die Stabilisatoren eines Vertreters erlauben lexikographische Reduktion der Orientierungsfolgen; im Präfix wird nur dann gestrichen, wenn die erste bereits entscheidbare Differenz gegen den Vertreter spricht. Unbekannte Stellen beenden den Vergleich.

**Nachgerechnet:** 17 284 explizite Index-/Koeffizientenzertifikate und 25 094 Stabilisatoren. Die Kontrolle überprüft F-Rang, jedes einzelne ν-Bild, das γ-Bild und jedes Codewortbild durch direkte XOR-Rechnung.

**Übernommen/Hergeleitet:** Der Baum durchläuft je Index alle 42 Fano-Orientierungen. Die durch Minimalwörter und zwei gemeinsame Farbgleichheiten erzwungenen Gruppengleichheiten werden fortgesetzt. Die Gruppen sind punktdirekt, die puren Tensoren direkt und die kreuzenden Klassen unabhängig modulo diesen (K4). Die Dimensionsgrenzen b und gemeinsame Auswertungskerngrenze δ+1 gelten schon an jedem Präfix. Γ-Werte aus dem Graphen, für welche kein entsprechender Slot vorgesehen ist, müssen aus den alten Koeffizienten der jeweiligen Gruppe kommen. Disjunkte γ-Darstellungen werden gemeinsam gehalten. Jeder abgeschlossene kleine Schnitt wendet §§2–4 an. Ein CAP oder ein noch positiver notwendiger Test bleibt stehen; die Reihenfolge der Indexwahl kann die Laufzeit, nicht die Vollständigkeit beeinflussen.

**Hergeleitet:** Wenn j=13 und ein vollständiger Orientierungszweig übrig bleibt, konstruiere tatsächlich X_in=V/⟨d⟩ (bzw. V für δ=0). Setze E_i=p_i⊗ν_i, E_{g+i}=q_i⊗ν_i. Wähle die eindeutige fehlende Kerndimension durch ein lineares Funktional f auf V₀, das L und die gewählte zusätzliche Linie vernichtet, auf dem übrigen Auswertungskern aber nicht null ist. Eine konkrete Wahl erhält man durch Dreieckselimination. Die kombinierte Abbildung (E,f) besitzt genau den wirklichen Kern und liefert somit eine Koordinatisierung von X_in in den ersten 13 Bits. Die zweiteilige Wahl d entfällt bei δ=0.

**Hergeleitet:** Für alle wirklichen Slots werden die Rohwerte p⊗m+εe+η_X·η, m∈F₂⁴, vollständig durchlaufen. Die erste η-Richtung kann per gemeinsamer Scherung ε=0 erhalten; alle übrigen ε-Bits sind frei. Die Gruppen müssen am Ende Dimensionssumme und Farbrechtsspann (7,7,9) besitzen, paarweise punktdirekt sein und die puren plus kreuzenden Klassen müssen Rang 23+g haben. Dann werden sechs native Rohkorrekturen mit je fünf Bits (vier Koeffizienten und ein e-Bit) und je aktive Ω sechs Korrekturbits (vier gemeinsame Koeffizienten und zwei e-Bits) in *ein* rohes System eingesetzt. Die unteren BR-Zeilen werden nach Weglassen der e-Koordinate geprüft; die aktiven drei Farbgleichungen im vollen Rohquotienten. Der erste Lauf fand bei keinem der tatsächlichen lokalen Modelle eine Lösung dieses gemeinsamen Rohsystems. Ein positiver Rohsystemtest wäre zu behalten; er wäre nicht seinerseits ein Ausschluss. Der volle Brent-Test wäre dann erst der nächste Schritt.

## 6. Rechenergebnis und Gegenproben

**Nachgerechnet, erster Lauf:** Die folgenden Zahlen waren vor dem Rechnerneustart beobachtet. Sie beschreiben die damalige Suchreihenfolge und Implementierung; sie dienen nicht als künstliche Ausgaben der rekonstruierten Fassung.

| Profilblock | Vertreter | Ergebnis im ersten Lauf |
|---|---:|---|
| 11–13 (Achter, t=g) | 2 454 | 2 454 negativ; 1 892 volle Orientierungsblätter, 3 776 544 lokale Rohmodelle, kein konsistentes Rohsystem |
| 14 (Achter, t>g) | 402 | 401 negativ, ein CAP (Zeile 12199), anschließend derselbe Vertreter in alter Reihenfolge vollständig negativ |
| 9 (N₁) | 1 | negativ, 191 besuchte Präfixe |
| 6–8 (Siebener, j=13,t=g) | 165 | vollständig negativ |
| 0–5 (Siebener, j=12,t=g) | 1 079 | vollständig negativ; Siebenbitquotient |

**Nachgerechnet, erster Lauf:** Insgesamt 17 284→0. Alle 44 Zweige, sechs Graphen, 1 029 Quotientenregisterzeilen und 6 533 Labelmodelle fallen. In einem zunächst getrennten Durchgang waren sechs CAP des Siebenbitzweigs geblieben; die vollständigen Transporter-Kontraktionen mit derselben affinen ζ-Familie entschieden diese sechs. Spätere direkte Durchläufe waren ebenfalls negativ. Das gesamte H4-Außenregister fällt damit unter den genannten Eingängen (Zusammenführung mit AS). Der erneute Prüfstand liefert dieselbe Endbilanz.

**Nachgerechnet, rekonstruierter Lauf:** Die genaue Endausgabe ist `ref/finish.out`. Im Achtbereich t=g wurden 2 590 278 Präfixe und 1 892 volle Orientierungsblätter besucht; 3 942 720 Slotversuche führten zu 3 776 544 tatsächlichen lokalen Rohmodellen, *kein* positives Rohsystem. Es gab 4 101 vollständig zugeordnete Vertreter, eine zunächst markierte CAP-Zeile 12199 und nach vollständigem Nachlauf null verbleibende CAP. Im Siebenbitzweig wurden 100 146 Präfixe und 705 674 verschiedene Skalarmodelltests gezählt. Der Ausgang des erneuten Laufs lautet:

```
original rows 17284 -> 0
remaining representatives 0
branches 44 -> 0; graphs 6 -> 0
qregister 1029 -> 0; models 6533 -> 0
mask counts [(656, 11), (689, 11), (727, 11), (757, 11)] -> []
```

**Nachgerechnet:** Gegenprobe 1: direkte Überprüfung aller 17 284 Bahnabbildungen und 25 094 Stabilisatoren ohne Wiederbenutzung der Kanonisierung. Gegenprobe 2: für 4 288 kleine lineare Abbildungen wird der Quotient direkt über alle Repräsentanten verglichen. Die fehlerhafte stärkere Annahme, T selbst müsse die Defektlinie vernichten, wird absichtlich eingesetzt; die Gegenprobe muss scheitern (`false full-transporter factorization detected`). Gegenprobe 3: unabhängige Expansion sämtlicher affinen ζ-Familien und Vergleich als exakte Mengen mit dem Eingangsregister. Die positiven kleinen Transporterbeispiele sind lineare Modelle, keine behaupteten Matrixmultiplikationszerlegungen.

**Hergeleitet:** Eine Gegenlesung muss insbesondere drei Stellen prüfen: die tatsächliche gemeinsame Fortsetzung von T über den ungesättigten Paarraum, die Weglassung der e-Koordinate nur bei den unteren BR-Zeilen, sowie (IH14) für den Siebenbitquotienten. Keine neue Lean-Ausführung. Die Eingangsberichte werden nicht erneut gegengelesen.

## 7. Was sich ergibt

**Vermutet:** Die nützliche neue Aussage ist nicht die spezifische Zahl von sieben oder acht Inaktiven, sondern die simultane Defektbildkontrolle durch eine einzige J-Menge. Bei δ=2 wäre anstelle der 256 Bitmaske ein Raum von Abbildungen zweier gemeinsamer Defektvektoren nötig.

**Vermutet:** Die Kombination der beiden nativen Anker mit einer echten affinen Zusatzlabel-Familie dürfte auch in H5/H6 oder bei m=15 einen kleineren Prüfer ermöglichen. Eine Übertragung erfordert neue Slot- und Rangbilanzen; hier ist sie nicht Eingang.

**Vermutet:** Für Lean wäre die lineare Faktorisierung samt kanonischem Rest und anschließendem endlichem Zertifikat über gemeinsame Defektbilder günstiger als eine Sammlung unabhängiger Schnittprüfungen. Eine solche Formalisierung ist nicht Gegenstand dieses Auftrags.
