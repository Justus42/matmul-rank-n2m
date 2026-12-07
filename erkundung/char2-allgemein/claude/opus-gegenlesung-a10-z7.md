Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung des Z7-Ausschlusses der Dreipunkt-Familie von A₁₀

**hergeleitet (Prosa)** — Gegenstand ist `erkundung/char2-allgemein/chatgpt-a10-z7-kern.md`, im Folgenden Z. Ergebnis vorweg: Alle sechs inhaltlichen Kontrollpunkte tragen. An einer Stelle (T4) ist eine Begründung unvollständig formuliert; ich gebe die vollständige Fassung an. Keine Folgerung von Z ändert sich dadurch. Beide Programme laufen unverändert und reproduzieren ihre Rohausgaben zeichengleich. Ich habe `active-final.cpp` und `double2.cpp` Zeile für Zeile gelesen und keine Lücke in der Erzeugung, der Symmetriereduktion oder der h- und f-Suche gefunden. Mein eigenes, unabhängig geschriebenes Aufzählprogramm bestätigt die leere aktive Obermenge für H = 5 bis 8 und die Schranke M ≥ 9 für alle H. Seine Zahlen beschrifteter Systeme stimmen ohne aktive Doppelgruppe in allen 21 vergleichbaren Zeilen exakt mit den `patterns`-Zählern von Z überein. Dabei zeigt sich: Die Fälle (H, M, p) = (5, 10, 5) und (7, 11, 3) überstehen alle kombinatorischen Regeln und fallen allein durch das Rangbudget T5. T5 trägt also an dieser Stelle die Last, und T5 trägt. Eine Gegenprobe zu `double2.cpp` zeigt Entsprechendes für die Regel K4: Ohne K4 findet die Suche in jedem der drei Teilfälle Blätter, und die Leere kommt aus K4. Die Quotientenzählung §4 trägt einschließlich des Ausschlusses von n = 15.

## 0. Lesestand und Grenzen

**übernommen (Quelle)** — Gelesen wurden nur `CLAUDE.md`, der Auftrag `erkundung/char2-allgemein/claude/auftrag-opus-gegenlesung-a10-z7.md` und die dort genannten Dateien:

- `erkundung/char2-allgemein/chatgpt-a10-z7-kern.md` (ganz), kurz Z
- `erkundung/char2-allgemein/claude/opus-gegenlesung-a10-kern.md` (meine erste Gegenlesung), kurz O
- `erkundung/char2-allgemein/chatgpt-a10-dreipunkt-kern.md` §1, §2, §3.1, kurz K
- `erkundung/char2-allgemein/chatgpt-a10-ungerade.md` §2 und §3, kurz U
- `erkundung/char2-allgemein/chatgpt-a-familie-9-11.md` §2 bis §4, kurz AF

**übernommen (Quelle)** — `CLAUDE.md` verlangt sonst zuerst `PROTOKOLL.md`, `STATUS.md` und `LOG.md`. Der Auftrag und die Anweisung von Justus beschränken die Lektüre auf die oben genannten Dateien; ich bin dem gefolgt. Nicht geöffnet wurden `pruefung-*.md`, `LOG.md`, `STATUS.md`, `erkundung/lage-n2m.md`, `PROTOKOLL.md`, `versuche/` und K §3.2 bis §7. Keine Subagenten, keine Fremdmodelle. Mir wurden keine Prüfurteile oder Zwischenstände aus dem Projektgedächtnis eingeblendet.

**übernommen (Quelle)** — Als gegeben benutzt und nicht neu hergeleitet: Z7 mit τ ≠ 0 und Projektion auf gemeinsame Eigengruppen (K §1.7, in O §1 gegengelesen), Lemma D (K §3.1, O §3), K1 bis K4 und K5 (K §2.1, O §6), dim K₀ ≤ 1 und die Rangschranke drei für die Kernklasse (K §2.2, O §5), der Koszulrang neun, AF (13), (21), (26), (28), (29), U (7), (9) und das Dreipunkt-Lemma. Wo ein Urteil an einem dieser Eingänge hängt, steht es dabei. K Anhang A (`pilot.cpp`, Ausschluss von n = 10) gehört nicht zu meiner Lektüre.

**hergeleitet (Prosa)** — Rechnungen: unveränderter Nachlauf beider Programme aus Z (Anhang C), drei eigene Python-Skripte (Anhänge A, B, D), eine Übertragung des zweiten nach C++ (Anhang B) und eine abgeschwächte Kopie von `double2.cpp` als Gegenprobe (Anhang D). Nur Standardbibliothek und g++ 13.3.0. Jeder Rechenblock blieb unter 30 Minuten.

## 1. Kontrollpunkt 1 — §1.1 und §1.2

### 1.1 W₂ und die gemeinsame f-Partition

**hergeleitet (Prosa)** — Sei W ⊆ F^Ω der gemeinsame Relationsraum aus Z7, dim W ≥ 2, und W₂ ⊆ W ein beliebiger zweidimensionaler Teilraum. Für jede Stelle w ist f_w(μ) = μ_w eine Linearform auf W₂. Weil W₂ ⊆ F^Ω, ist μ ↦ (f_w(μ))_w injektiv. Also spannen die f_w den Dualraum W₂* auf, und mindestens zwei sind nicht proportional. An einem Punkt P und einer gemeinsamen Eigengruppe g lautet Z7 für alle μ ∈ W₂: Σ_{w ∈ g} f_w(μ) c_{P,w} ζ(P, h_w) = 0 mit c_{P,w} = τ_{w,P} g_w(1,0) ≠ 0. Der Faktor c hängt von P ab, f_w nicht. Bei P ist also nur die Spalte c_{P,w} ζ(P, h_w) der lokalen Matrix B_P skaliert; die projektive Klasse [f_w] ist global. Inaktive Stellen (f_w = 0) fallen aus jeder Gleichung heraus. **Urteil: trägt.** Die Wahl von W₂ ist beliebig; jede Folgerung ist notwendig für jedes W₂.

**hergeleitet (Prosa)** — Zur Klassenregel in §1.1: Bei K₀ = 0 hat eine h-Klasse höchstens zwei Stellen auf verschiedenen Rohgeraden (K3). Zwei verschiedene Rohgruppen haben Vereinigungen mit höchstens einem gemeinsamen Punkt (K1); das gilt auch, wenn eine von beiden die Doppelgruppe ist. **Trägt.**

### 1.2 Lokale Tabelle

**hergeleitet (Prosa)** — Sei I die Menge der aktiven Stellen in g, k = |I| ≤ e_P ≤ 4, und B die d_g × k-Matrix mit den Spalten c_w ζ(P, h_w). Z7 sagt: Das Bild K von W₂ → F^I liegt in ker B. Alle Koordinatenfunktionale sind auf K ungleich null. Zwei Spalten sind genau dann abhängig, wenn die beiden h projektiv gleich sind (injektiver Lift am regulären Punkt, G2). Damit:

- k = 1: f_w c ζ = 0 mit ζ ≠ 0 erzwingt f_w = 0. Unmöglich. Trägt.
- k = 2: Bei unabhängigen Spalten ist ker B = 0. Also gleiche h; dann ist ker B eine Gerade, und f₁, f₂ sind proportional. Trägt, in Gruppen der Dimension eins und zwei.
- k = 3: In einer Gruppe der Dimension eins hätten drei Stellen dieselbe Klasse, gegen K3 (und gegen e ≤ 2 am Einerpunkt). In der Skalargruppe ist Rang eins aus demselben Grund unmöglich. Bei Rang zwei mit einer doppelten Richtung liegt die dritte Spalte außerhalb des Spanns der beiden anderen, also verschwindet ihre Koordinate auf ker B, Widerspruch. Bei drei verschiedenen Richtungen ist ker B eine Gerade mit lauter Einträgen ungleich null, also sind alle drei f proportional. Trägt.
- k = 4: Nur am Skalarblock (e ≤ 2 an Gruppen der Dimension eins). B hat Rang zwei, ker B Dimension zwei. Hat K Dimension eins, sind alle f proportional. Hat K Dimension zwei, ist K = ker B. Trägt.

### 1.3 Komplementregel (C)

**hergeleitet (Prosa)** — Im Fall dim K = 2 ist W₂ → K ein Isomorphismus. f_i und f_j sind genau dann proportional (beide ungleich null), wenn die Koordinatenprojektion K → F^{\{i,j\}} nicht injektiv ist. Das heißt: Es gibt x ∈ ker B, x ≠ 0, mit x_i = x_j = 0, also x_k B_k + x_l B_l = 0 mit (x_k, x_l) ≠ 0. Das ist die Abhängigkeit der Spalten B_k, B_l, also [h_k] = [h_l]. Die Faktoren c skalieren nur Spalten und ändern weder die Abhängigkeit zweier Spalten noch die Proportionalität zweier Koordinatenfunktionale auf K (eine Diagonalskalierung von F⁴ bildet die Teilräume bijektiv aufeinander ab). **Urteil: trägt, auch mit c ≠ 1.** Die Folgerungen (vier verschiedene h ⇒ vier verschiedene f; eine h-Paarung ⇒ genau die gegenüberliegende f-Paarung; zwei h-Paarungen ⇒ genau die beiden komplementären f-Paarungen; keine 3+1-Verteilung) folgen unmittelbar.

**hergeleitet (Prosa)** — Rechnerkontrolle (Anhang A): Über GF(3) und GF(5) habe ich alle Spaltenwahlen (alle Nichtnullvektoren, also auch alle Faktoren c) mit höchstens zwei Spalten je Richtung und alle Teilräume K ⊆ ker B der Dimension eins und zwei mit lauter aktiven Koordinaten durchlaufen. Kein Verstoß gegen Tabelle oder (C). Über GF(5) kommt jedes in der Tabelle zugelassene Muster vor; über GF(3) fehlt der Fall „vier verschiedene h, Rang eins“, weil der Körper zu klein ist. Das passt zum Satz in Z §1.2 über eine hinreichend große Körpererweiterung.

### 1.4 Verhältnis zu meiner Korrektur des Peelings (O §2)

**hergeleitet (Prosa)** — In O §2.2 hatte ich festgestellt, dass das Peeling bei nicht festgelegten h-Klassen nicht gültig ist, und als Ersatz (1) das Durchlaufen aller zulässigen Klassenergänzungen oder (2) ein klassenfreies Peeling angegeben. Z folgt Ersatzform (1), und zwar auf der Ebene der aktiven Obermenge statt je Blatt: `req` und `opt` durchlaufen alle h-Matchings der aktiven Stellen, und die Tabelle wird für jedes Matching angewendet. Der Satz in Z §1.2 „Das vorherige Peeling folgt sofort“ gilt bei fester Klassenpartition; Z benutzt ihn nicht ohne diese Festlegung. Meine zweite Korrektur (höchstens zwei aktive Stellen schließen dim W ≥ 2 aus) wird durch T1 bis T3 ersetzt und verschärft: jede einzelne Relation hat mindestens sechs Stellen im Träger, und M ≥ 9. Die beiden Ansätze widersprechen sich nicht. **Urteil: trägt; Z ist mit O §2 verträglich und stärker.**

## 2. Kontrollpunkt 2 — §1.3 (T1, T2, T3)

**hergeleitet (Prosa)** — T1. Für eine einzelne Relation μ ∈ W, μ ≠ 0, mit Träger I gilt an jeder Gruppe die Tabelle in der Fassung „Rang eins“: keine, zwei Stellen mit gleichem h, oder mindestens drei. Liegt I ganz in der Doppelgruppe, so stehen an jedem markierten Punkt höchstens die beiden Doppelstellen, mit unabhängigen h (am gemeinsamen Zweierpunkt in der Skalargruppe oder in zwei verschiedenen Eigengruppen, am Einerpunkt allein). Unmöglich. Sonst enthält I nach Lemma D eine Stelle w, deren Rohgruppe keine weitere Stelle von I enthält. An jedem der drei Punkte von w stehen mindestens zwei Stellen von I in der Gruppe von w. Genau zwei heißt: Partner mit gleichem h. Diesen gibt es nach K3 höchstens einmal, und er teilt mit w höchstens einen Punkt. An den anderen mindestens zwei Punkten stehen je mindestens zwei weitere Stellen. Eine Stelle v ≠ w aus einer anderen Rohgruppe trifft w höchstens einmal, also sind alle diese Stellen verschieden. |I| ≥ 1 + 1 + 2 + 2 = 6. **Urteil: trägt, auch mit aktiver Doppelgruppe.**

**hergeleitet (Prosa)** — T2. Für eine f-Klasse C sei μ ≠ 0 im Kern eines Vertreters f_C auf W₂. Dann f_w(μ) = 0 genau für w ∈ C und für die inaktiven Stellen, denn verschiedene projektive Funktionale auf einem zweidimensionalen Raum haben verschiedene Kerngeraden. Also ist der Träger von μ genau A \ C, und T1 gibt |A \ C| ≥ 6. **Trägt.**

**hergeleitet (Prosa)** — T3 bei M = 7: Alle f-Klassen sind einelementig. Gruppen mit zwei oder drei aktiven Stellen verlangen gleiche f; Vierergruppen im Rang-eins-Fall ebenso. Es bleiben Vierergruppen nach (C) mit vier verschiedenen h. Eine Stelle ohne zweite aktive Stelle in ihrer Rohgruppe träfe an drei Punkten neun verschiedene weitere aktive Stellen, es gibt aber nur sechs. **Trägt.**

**hergeleitet (Prosa)** — T3 bei M = 8, Zählung nachgerechnet: Klassen haben höchstens zwei Elemente, also keine Dreiergruppen. Jede aktive Stelle hat höchstens einen Paarort, also mindestens zwei Vierergruppen. Eine Stelle ohne zweite aktive Stelle in ihrer Rohgruppe hat genau zwei Vierergruppen, denn drei verlangen neun weitere Stellen, es gibt sieben. Sind beide Doppelstellen aktiv, haben sie dieselben hohen Punkte (§3.3 unten), also dieselbe Zahl t ∈ {2, 3} von Vierergruppen. Die Viererinzidenzen sind 6·2 + 2t ∈ {16, 18}, ohne aktive Doppelgruppe 16. Teilbarkeit durch vier gibt 16, also vier Vierergruppen, und jede Stelle liegt in genau zwei davon. Zwei Stellen aus verschiedenen Rohgruppen haben verschiedene Zweiermengen, weil sie sonst zwei Punkte teilten. Sechs Zweiermengen, höchstens eine davon doppelt: höchstens sieben Stellen, Widerspruch. **Urteil: trägt.**

**hergeleitet (Prosa)** — Rechnerkontrolle (Anhang B): Mein unabhängiges Programm mit T2 als Filter findet für M = 7 und 8 bei H = 4 bis 8 keinen Überlebenden. Andere H kommen nicht vor: 4H ≥ 2M ≥ 14 gibt H ≥ 4, und 3H ≤ 3M − 2p ≤ 24 gibt H ≤ 8.

## 3. Kontrollpunkt 3 — §1.4 (T4, T5, Doppelgruppe, freiwillige Gleichheiten)

### 3.1 T4

**hergeleitet (Prosa)** — Jede aktive Stelle hat drei Punkte, an jedem stehen mindestens zwei aktive Stellen. Ein Punkt mit genau zwei aktiven Stellen in der Gruppe ist ein Paarort mit gleichem h. **Korrektur der Begründung:** Z schreibt „sonst hätte sie zwei Zweiertreffen mit derselben h-Partnerstelle“. Vollständig lautet es: Zwei Paarorte einer Stelle verlangten entweder zwei verschiedene Partner gleicher Klasse, also eine Klasse mit drei Stellen gegen K3, oder denselben Partner an zwei Punkten, also zwei gemeinsame Punkte zweier Rohgruppen gegen K1. Daher höchstens ein Paarort und mindestens zwei hohe Inzidenzen. Das Ergebnis bleibt.

**hergeleitet (Prosa)** — Daraus 4H ≥ 3M − 2p ≥ 2M ≥ 18, also H ≥ 5. Hohe Gruppen sind Skalarblöcke, also H ≤ S ≤ n₂ = 19 − n. Paarorte sind disjunkte Paare (K3), also p ≤ ⌊M/2⌋. Ein Paarort ist eine Gruppe der Dimension mindestens eins an einem nicht hohen Punkt, also p ≤ 19 − 2H. Das gilt auch für zwei Paarorte an einem Nichtskalarpunkt und für einen Paarort in einer Skalargruppe (Dimension zwei). Ferner a = 3M − 2p mit 3H ≤ a ≤ 4H, und das Gradprofil 4H − a Dreier- und a − 3H Vierergruppen ist bis auf Umnummerierung fest. **Urteil T4: trägt.**

### 3.2 T5

**hergeleitet (Prosa)** — Nach AF (26) spannen die projizierten z_ω jeden Block X_P auf. Bei reinen Stellen ist pr_P z_ω ein Vielfaches ungleich null von ζ(P, h_ω) in der Eigengruppe von ω. Also wird jede Gruppe g von den ζ ihrer Stellen aufgespannt, und Σ_g dim g = Σ_P d_P = 19. Der Rang an g ist höchstens der Rang der aktiven Richtungen plus die Zahl der inaktiven Stellen an g. Aktive Richtungen: höchstens 2 an einer hohen Gruppe, genau 1 an einem Paarort (beide Stellen haben dasselbe h), 0 an Gruppen ohne aktive Stelle; Gruppen mit genau einer aktiven Stelle gibt es nicht. Die inaktiven Stellen haben zusammen genau 3(11 − M) Inzidenzen, weil jede Stelle genau drei markierte Punkte hat. Also 19 ≤ 2H + p + 3(11 − M).

**hergeleitet (Prosa)** — Zu den beiden im Auftrag genannten Feinheiten: (a) Inaktive Stellen werden mit Beitrag höchstens eins je Inzidenz gezählt, auch an hohen Gruppen, wo ihr tatsächlicher Beitrag null ist. Das ist eine obere Schranke und daher zulässig. (b) Liegt ein Paarort in einer Skalargruppe, tragen die aktiven Stellen dort Rang eins bei, die Gruppe braucht zwei. Die fehlende Dimension muss von einer inaktiven Stelle kommen und ist in 3(11 − M) enthalten. Die Ungleichung bleibt richtig. **Urteil T5: trägt.** T5 benutzt die Spannbedingung AF (26), die Reinheit und die Dreipunktträger, aber keine Steigungswerte.

**hergeleitet (Prosa)** — Gewicht von T5: Mein Programm (Anhang B) findet ohne T5 Überlebende genau bei (H, M, p) = (5, 10, 5) und (7, 11, 3), mit und ohne aktive Doppelgruppe bei H = 7. Beim ersten Fall sind die Masken die zehn Kanten des vollständigen Graphen auf fünf hohen Punkten; jede Stelle hat zwei hohe Punkte und einen Paarort mit der Stelle der disjunkten Partnerkante; an jedem hohen Punkt stehen vier verschiedene h; die f-Klassen sind die fünf Paarort-Paare. T2 lässt ihn stehen (Klassengröße 2 ≤ 4). T5 schließt beide Fälle aus: 2·5 + 5 + 3 = 18 < 19 und 2·7 + 3 + 0 = 17 < 19. Beide Zeilen sind in Z als `rank-budget` ausgewiesen. Der Schluss für n = 11 bis 14 hängt also an T5.

### 3.3 Aktive Doppelgruppe

**hergeleitet (Prosa)** — Sind beide Stellen w, w' der Doppelgruppe aktiv und ist P ein hoher Punkt von w, so ist P ein voller regulärer Zweierpunkt auf L, also markiert auch w' ihn (G3/Z2, K1). w' ist aktiv und steht in derselben Skalargruppe, also ist P auch hoch für w'. Symmetrisch, also gleiche hohe Mengen. Ihre h sind verschieden (gleiche Rohgerade), also keine h-Paarung zwischen ihnen. Hat die gemeinsame hohe Menge zwei Punkte, braucht jede einen eigenen Paarort mit einem Partner aus einer anderen Rohgruppe und mit disjunkter hoher Menge. Ein gemeinsamer Paarort beider ist ausgeschlossen: In einer Skalargruppe mit genau diesen beiden aktiven Stellen müssten sie gleiches h haben, und an einem Nichtskalarpunkt stehen sie in verschiedenen Eigengruppen. Ist nur eine Doppelstelle aktiv, verhält sie sich im projizierten Modell wie eine einfache Rohgruppe: Ihre hohen Punkte teilen mit jeder anderen Rohgruppe höchstens einen Punkt, weil schon die Vereinigung der Doppelgruppe das tut. **Urteil: trägt.** Das Programm bildet genau diese drei Fälle ab (D = 0 mit allen Stellen einfach; D = 1 mit `R[0] = {dm, 2}`, `deg += 2` auf dm und gesperrten Paaren von dm; gleiche `rid` verbietet die h-Paarung der Doppelstellen).

### 3.4 Freiwillige h-Gleichheiten mit inaktiven Stellen

**hergeleitet (Prosa)** — Alle Regeln der Tabelle und von (C) sprechen nur über h-Gleichheiten zwischen aktiven Stellen derselben Gruppe; inaktive Stellen haben Koeffizient null und kommen in den lokalen Gleichungen nicht vor. Eine h-Gleichheit einer aktiven mit einer inaktiven Stelle ändert daher keine Bedingung, außer dass sie die aktive Stelle für eine weitere Paarung sperrt (Klassengröße zwei). Vergessen vergrößert also nur die Obermenge. Eine Gruppe mit einer aktiven Stelle und einer inaktiven Stelle gleicher Klasse ist nach Zeile k = 1 der Tabelle ohnehin unmöglich; Paarorte bestehen deshalb immer aus zwei aktiven Stellen. **Urteil: trägt.**

## 4. Kontrollpunkt 4 — §2 und Anhang A (`active-final.cpp`)

**hergeleitet (Prosa)** — Ich habe den Code Zeile für Zeile gelesen. Befunde je Funktion:

- `main`: durchläuft M = 9 bis 11 und P = 0 bis min(⌊M/2⌋, 19 − 2H); überspringt A ∉ [3H, 4H] ohne Ausgabe; wendet T5 vor der Erzeugung an. Gradprofil: die ersten 4H − A Punkte Grad 3, der Rest Grad 4. Jedes Blatt lässt sich so umnummerieren. Bei D = 1 werden alle dm mit 2 oder 3 Punkten durchlaufen, die unter keiner Transposition gradgleicher Punkte kleiner werden. Das numerische Minimum jeder Bahn besteht diesen Test. Korrekt.
- `rec`: Punkte < p sind voll belegt, weil `pick` am Punkt p genau `goal[p] − deg[p]` Muster mit kleinstem Punkt p setzt. Die Abschneideregel `need > free` ist notwendig: Jedes neue Muster mit Punkt a hat einen zweiten Punkt b ≥ p, b ≠ a, mit freiem Paar {a, b} und freier Kapazität, und verschiedene Muster mit a brauchen verschiedene b. Die Regel 2·rem ≤ deficit ≤ 3·rem ist notwendig, weil alle restlichen Muster ganz in [p, H) liegen. Korrekt.
- `pick`: setzt Muster {p, a} oder {p, a, b} mit p < a < b, freien Paaren und freier Kapazität, in streng steigender Maskenreihenfolge. Zwei einfache Stellen mit derselben Maske teilten zwei Punkte, also ist „streng“ keine Einschränkung. Jede Menge von Mustern mit kleinstem Punkt p wird genau einmal erzeugt. Korrekt.
- `canon`: Für jede Transposition gradgleicher Punkte mit gleicher dm-Zugehörigkeit vergleicht sie die Zählvektoren der einfachen Masken am größten Index, an dem sie sich unterscheiden. Die Menge der unterschiedlichen Indizes ist unter der Transposition abgeschlossen, und jedes ihrer Elemente oder sein Bild kommt in R vor; deshalb genügt die Schleife über R. Verworfen wird, wenn die Transposition eine echt kleinere Multimenge liefert. Das ist eine Totalordnung; das Minimum jeder Bahn wird nicht verworfen. Alle späteren Tests sind unter diesen Transpositionen invariant (die Suche in `req`, `opt`, `dirs` ist vollständig, also von der Nummerierung der Stellen unabhängig). Korrekt. Die Zähler `canonical` sind keine Bahnenzahlen, wie Z sagt.
- `check`: weist Masken und Rohgruppen zu, verlangt an jedem hohen Punkt genau `goal[p]` Stellen, setzt an Dreiergruppen alle f gleich und sammelt Vierergruppen. Die Stellen mit zwei hohen Punkten sind genau 2P (`assert`). Korrekt.
- `req`: paart jede Stelle mit zwei hohen Punkten mit einer anderen solchen Stelle aus anderer Rohgruppe mit disjunkter hoher Menge, vollständig, und setzt ihre f gleich. Die Disjunktheit ist notwendig: Die Partner teilen schon den Paarort. Korrekt.
- `opt`: durchläuft alle Matchings der übrigen Stellen einschließlich „ungepaart“, mit anderer Rohgruppe und ohne gemeinsamen Punkt vom Grad 3. Paare an gemeinsamen Vierergruppen und Paare ohne gemeinsamen Punkt sind erlaubt. Keine f-Gleichsetzung, richtig, denn h-Gleichheit allein erzwingt keine. Korrekt.
- `dirs`: je Vierergruppe zuerst Rang eins (alle f gleich), dann Rang zwei: für jedes der sechs Paare Gleichheit, wenn das Komplementpaar h-gepaart ist (`mt[a] == b`), sonst Ungleichheit. Das ist (C) als Äquivalenz. Am Eingang jedes Knotens werden „mindestens zwei Komponenten“ und alle Ungleichheiten kontrolliert, auch nach der letzten Vierergruppe. Die globale Liste `ne` wird in jedem Rang-zwei-Zweig zurückgesetzt; ein vorzeitiges `return true` hinterlässt Reste, aber dann endet die Suche für dieses Muster, und `opt` leert `ne` vor dem nächsten Aufruf. Korrekt.

**hergeleitet (Prosa)** — Zählabgleich als Kontrolle von `rec` und `pick`: Bei D = 0 zählt `patterns` alle beschrifteten Muster zum festen sortierten Gradprofil, vor `canon`. Mein unabhängiges Programm (Anhang B) zählt alle beschrifteten Systeme ohne festes Profil. Es muss also gelten: eigene Zahl = `patterns` · binom(H, Zahl der Grad-3-Punkte). Das trifft in allen 21 Zeilen von Z mit D = 0 und ausgeführter Erzeugung zu, bis hin zu 464 280 · 56 = 25 999 680 bei (H, M, P) = (8, 11, 3) (Anhang B, Zählabgleich). Für D = 1 zählt `patterns` nur Bahnvertreter von dm; dort ist kein direkter Vergleich möglich.

**hergeleitet (Prosa)** — Minimale f-Gleichheiten: Weitere freiwillige f-Gleichsetzungen können keine schon verletzte Ungleichheit heilen und keine Komponente trennen. Gibt es eine f-Partition, die alle Regeln erfüllt, so ist sie gröber als die erzwungene DSU-Partition und erfüllt alle gesammelten Ungleichheiten; also besteht auch die DSU-Partition die Tests. Umgekehrt ist das Bestehen nur ein Überleben der Relaxation. Die Leere ist damit ein gültiger Ausschluss. **Urteil: trägt.** Eine Lücke in Erzeugung, Symmetriereduktion oder h- und f-Suche habe ich nicht gefunden.

**hergeleitet (Prosa)** — Was der Lauf nicht benutzt und daher nicht braucht: Steigungswerte, Wurzelpaare, K4 außer „höchstens eine Doppelgruppe“, m_β, T1 und T2 (außer M ≥ 9), die inaktiven Inzidenzen außer in T5. Was er benutzt: Tabelle und (C), K1 (Paar-Eindeutigkeit), K3 (Klassengröße zwei, Matching), Lemma D (eine Doppelgruppe), G3/Z2 (gleiche hohe Punkte der Doppelstellen), T3 und T5.

## 5. Kontrollpunkt 5 — §3 und Anhang B (`double2.cpp`)

**hergeleitet (Prosa)** — Modell: n = 13, also sechs Zweierpunkte, davon S ∈ {5, 6} skalar (K5), sieben Einerpunkte, elf Stellen mit je drei Slots, eine Doppelgruppe (Rohgruppe 0, Stellen 0 und 1) und neun einfache Rohgruppen. Eine DSU über die 33 Slots hält die erzwungenen Steigungsgleichheiten. Die Zahl q der erzwungenen h-Paarungen folgt aus 33 − A_s Inzidenzen an 19 − 2S eindimensionalen Gruppen mit je ein oder zwei Stellen; die Formel q = 14 + 2S − A_s und 0 ≤ q ≤ 5 stimmen.

**hergeleitet (Prosa)** — Zeile für Zeile:

- `profile`: alle aufsteigenden Gradprofile 2 bis 4 auf S Skalarpunkten, Abbruch ohne Ausgabe bei q ∉ [0, 5]. Doppelmaske m mit |m| = c (S = 6) oder c bzw. c − 1 (S = 5), Bahnminimum wie in Anhang A. Korrekt.
- `gen`: Mengen von Masken der Größe 2 oder 3 ohne wiederverwendetes Paar (die Paare von m sind gesperrt) in Indexreihenfolge. Die Ergänzung durch Einermasken ist durch die Restgrade eindeutig bestimmt, der Rest sind leere Masken. Jede Multimenge einfacher Skalarmasken entsteht genau einmal. Die Abschneideregeln deficit > 3·rem und deficit < 2 sind notwendig. Korrekt.
- `check`: Symmetriereduktion wie in Anhang A (Masken auch der Größe 0 und 1 gezählt, das ist unschädlich), Schnittmatrix `meet` aus den Skalarmasken, frühes Abschneiden bei mehr als k Treffern der Doppelgruppe. Beide Doppelstellen erhalten die Maske m, also dieselben Skalarpunkte (K1). Korrekt.
- `local`: an jedem Skalarpunkt alle Stellen mit gleichem ungeordnetem Wurzelpaar, sternförmig zur ersten Stelle, beide Zuordnungen. Gleichheit ist transitiv, also genügt der Stern. `good` verwirft gleiche Slots innerhalb einer Stelle. Korrekt.
- `twopoint` (S = 5): alle Mengen von zwei bis vier Stellen mit freiem Slot am Nichtskalarpunkt; beide Doppelstellen oder keine (K1); |m| plus Mitwirkung der Doppelgruppe gleich c; jede ungeordnete Zerlegung in zwei nichtleere Gruppen der Größe höchstens zwei genau einmal (die Gruppe mit der kleinsten Stelle ist `sub`); Paare mit verschiedener Rohgruppe und ungepaart; je Zweiergruppe beide Zuordnungen; die beiden Wurzelpaare dürfen nicht gleich werden (`neq`, in `good` bei jedem späteren Knoten geprüft). Die zwei Doppelstellen landen nie in derselben Gruppe. Korrekt.
- `ones`: siehe unten.
- `geo`: höchstens k Treffer der Doppelgruppe; kein Paar zweier einfacher Stellen, deren Rohgruppe die Doppelgruppe trifft (K4). Korrekt.
- Blatt: alle Slots belegt, genau q Paarungen, genau 13 Punkte, genau k Treffer, keine Skalargruppe aus genau zwei gepaarten Stellen (K2: mindestens zwei Klassen). Korrekt.

**hergeleitet (Prosa)** — Freie Slotnummerierung in `ones` und `twopoint`: Die drei Slots einer Stelle sind Namen; sie tragen erst durch die Joins eine Bedeutung. Gegeben ein Blatt des Modells, nummeriere die Punkte einer Stelle so: zuerst ihre Skalarpunkte aufsteigend (so belegt `check` die Slots), dann den Nichtskalarpunkt, dann ihre Einerpunkte in der Reihenfolge, in der sie nummeriert werden. Die Einerpunkte nummeriere gierig: Der nächste Punkt ist ein noch nicht nummerierter Punkt der kleinsten Stelle mit unbelegtem Slot. Dann belegt `ones` an jedem Schritt genau den ersten freien Slot der beteiligten Stellen, auch des Partners b > a, für den der Punkt ebenfalls der nächste ist. Die DSU des Blattes erfüllt bei dieser Benennung alle Joins, die das Programm verlangt, für eine passende Wahl der Zuordnungen f und g. Diese Wahlen werden alle durchlaufen. Also findet das Programm das Blatt. **Urteil: trägt.** Die Wahl des ersten freien Slots ist kein Filter.

**hergeleitet (Prosa)** — Monotonie von K4 in `ones`: Eine bereits gepaarte Stelle kann in `ones` nur noch allein an einen Punkt gesetzt werden (`pairOK` verlangt ungepaart), erzeugt also keine neuen Treffer. Neue Treffer der Doppelgruppe entstehen nur an Punkten mit einer Doppelstelle und werden sofort in `geo` gezählt. Die Paarregel wird nach jeder Paarung kontrolliert. Damit ist das frühe Abschneiden zulässig.

**hergeleitet (Prosa)** — Gegenproben (Anhang D): (a) `double2` unverändert mit den übrigen (c, k) für n = 13, die K mit `double.cpp` als leer ausweist (nach O Anhang C): ebenfalls leer. (b) Eine Kopie, in der nur `geo` und die k-Bedingungen entfernt sind, findet in jedem der drei Teilfälle Blätter (bei S = 5 und S = 6 für (2, 3), sonst mindestens bei einem Gradprofil je S). Ein solches Blatt habe ich mit einem eigenen Prüfer gegen K1 bis K3 kontrolliert; es besteht sie und hat k = 5. Die Suche erreicht also Blätter, und die Leere des Originals kommt aus K4 (Z6 mit k ≤ 3 und die Paarregel). **Folgerung:** Die Schließung der drei Teilfälle hängt wesentlich an K4. K4 habe ich in O §6 als notwendig beurteilt.

## 6. Kontrollpunkt 6 — §4 (K₀)

### 6.1 Eingänge

**hergeleitet (Prosa)** — Koszulrang neun: Die neun Koszulspalten der Θ-Matrix sind (n_{ω,i} h_{ω,l}) (AF §2.3); Rang neun heißt, dass die elf Tensoren n_ω ⊗ h_ω den Raum F³ ⊗ F³ aufspannen. Richtig wiedergegeben. Kubische Faktorisierung: AF (13) ist eine Identität in F[s, t]; also verschwindet die Kubik κ·h identisch auf L, und die Linearform von L teilt κ·h. Ferner κ(P_*) = 0, weil κ = X₂F₁ − X₁F₂ und P_* = (1, 0, 0). Richtig. Θ-Lift auf fester Rohgerade: Nach AF §4.2 hängen die Θ-Zeilen der Stellen auf L linear von der lokalen Lösung ab, und diese projiziert injektiv auf h ∈ U_L ⊆ ker κ(P) für jeden Punkt P von L; an einem regulären Punkt ist dim ker κ(P) = 2. Also höchstens zwei Stellen auf L mit unabhängigen h. Richtig. **Urteil zu den Eingängen: richtig übernommen.**

### 6.2 Q1

**hergeleitet (Prosa)** — Faser: Für reguläres P ist κ(P) ≠ 0 und κ(P)·h₀ = 0, also induziert κ(P) eine Linearform ungleich null auf Q = F³/K₀ mit eindimensionalem Kern. Für h einer Stelle auf L gilt κ(P)·h = 0 an jedem Punkt P von L. Also liegt h̄ für alle Nichtkern-h auf L im selben Kern; die Faser ist wohldefiniert, sobald L einen regulären Punkt hat. Höchstens zwei Geraden je Faser: Für h̄' ∼ h̄ ist h' = λh + t h₀, also κ·h' = λ κ·h; alle Geraden der Faser teilen dieselbe Kubik ungleich null, drei verschiedene wären ihre volle Faktorisierung, und eine liefe durch P_*. Verschiedene Fasern haben keinen gemeinsamen regulären Punkt. Alles trägt.

**hergeleitet (Prosa)** — Zählung: Die Bilder n_ω ⊗ h̄_ω müssen F³ ⊗ Q (Dimension sechs) aufspannen; Kernstellen liefern null, und alle Stellen einer Geraden liefern proportionale Bilder. Also L ≥ 6 und f ≥ ⌈L/2⌉ ≥ 3. Je Faser mit einer Geraden mindestens drei reguläre Punkte, mit zwei Geraden mindestens fünf; Fasern disjunkt. Mit f₁ Fasern zu einer und f₂ Fasern zu zwei Geraden (f₁ + f₂ = f, f₁ + 2f₂ = L) folgt n ≥ 3f₁ + 5f₂ = 3f + 2(L − f) = 2L + f ≥ 15. **Urteil Q1: trägt.** Damit K₀ = 0 für n ≤ 14, insbesondere n = 13, 14.

### 6.3 Q2 und n ≤ 15

**hergeleitet (Prosa)** — j ≤ 3 folgt aus der Rangschranke drei der Kernklasse (K §2.2, O §5). In einer eindimensionalen Gruppe sind alle h projektiv gleich (injektiver Lift), also mischen solche Gruppen keine Kern- und Nichtkernklassen. Kernklasse: Eine Gruppe mit r Kernstellen trägt r − 1 ≤ binom(r, 2) bei; jedes Paar von Kernstellen liegt in höchstens einer Gruppe (verschiedene Geraden, ein gemeinsamer Punkt; gleiche Gerade mit gleichem h ist nach G2 verboten). Also höchstens binom(j, 2). Nichtkernklasse: Die Kubik κ·h ≠ 0 verschwindet bei P_*, also höchstens zwei Geraden außerhalb P_*, je Gerade höchstens eine Stelle der Klasse, also höchstens zwei Stellen; zwei solche Stellen teilen höchstens einen Punkt, Beitrag höchstens eins. Also höchstens ⌊(11 − j)/2⌋. Der Höchstwert über j = 0 bis 3 ist 5, 5, 5, 7. Mit Überschuss höchstens zwei je Skalarblock (e ≤ 2d, G2a) folgt 14 ≤ 2S + 7, S ≥ 4, n ≤ 15. Mit Q1 also n = 15, n₂ = 4, S = 4 und j = 3 (bei j ≤ 2 wäre 14 ≤ 8 + 5 falsch). **Urteil Q2: trägt.**

### 6.4 Ausschluss von n = 15

**hergeleitet (Prosa)** — Gleichheit in Q1 erzwingt L = 6, f = 3, zwei Geraden je Faser, und die ausgewählten Punktmengen einer Faser schneiden sich in genau einem Punkt; die drei Fünfermengen sind alle 15 Y-Punkte. Acht Nichtkernstellen auf sechs Geraden mit höchstens zwei Stellen je Gerade: mindestens zwei Geraden mit zwei Nichtkernstellen. Auf einer Geraden L liegen unter den 15 Punkten genau ihre drei ausgewählten: Punkte anderer Fasern liegen nicht auf L (kein gemeinsamer regulärer Punkt), und von der Partnergeraden liegt nur der Schnittpunkt auf L. Also markieren beide Stellen dieser Geraden dieselben drei Punkte. Ihre h sind unabhängig (6.1), also kann keiner der drei Punkte ein Einerblock sein. Zwei solche Geraden brauchen mindestens fünf Zweierblöcke, es gibt vier. **Urteil: trägt.** Benutzt werden nur die drei Eingänge aus 6.1, Regularität, die Dreipunktträger und die Spannbedingung; weder Z6 noch Lemma D noch Z7.

### 6.5 Gesamtfolgerung

**hergeleitet (Prosa)** — Die Endaussage von Z setzt sich so zusammen: K₀ ≠ 0 ist durch Q1, Q2 und 6.4 für jedes n ausgeschlossen. Bei K₀ = 0 gibt K5 10 ≤ n ≤ 14. n = 11 bis 14 fallen durch die Z7-Obermenge (Anhang A von Z). n = 10 wird aus K übernommen; Z deckt n = 10 nicht selbst ab, weil dort H = 9 möglich ist und `active-final` nur H ≤ 8 durchläuft. Der Ausschluss von n = 10 hängt also an K Anhang A und an F, die ich nicht Zeile für Zeile gelesen habe (O §6). Die Folgerung „reguläre Dreipunkt-Familie ohne Rohgerade durch P_* leer in beiden Haushalten“ trägt unter diesen übernommenen Eingängen. Die drei K(13)-Teilfälle ohne Z7 (§3 von Z) sind für diese Folgerung nicht nötig; sie schließen nur die Frage aus K §3.3 im Kern K(n).

## 7. Kontrollpunkt 7 — eigener Nachlauf

**hergeleitet (Prosa)** — (a) Beide Programme unverändert aus Z extrahiert und mit den Aufrufen aus Z übersetzt und ausgeführt (25 bzw. 15 Sekunden Limit), zusätzlich mit 600 Sekunden. Alle 58 bzw. 24 Ausgabezeilen stimmen zeichengleich mit Z überein, auch die Zähler. Kein `TIME LIMIT`, kein `SURVIVOR`, kein `LEAF` (Anhang C).

**hergeleitet (Prosa)** — (b) Lokale Tabelle und (C): erschöpfend über GF(3) und GF(5), kein Verstoß (Anhang A).

**hergeleitet (Prosa)** — (c) Unabhängige Aufzählung der aktiven Obermenge (Anhang B), aus der Prosa von Z geschrieben, ohne den C++-Code zu übernehmen. Unterschiede zur Methode von Z: kein vorab festgelegtes Gradprofil, keine Symmetriereduktion (alle beschrifteten Systeme), kein T5 in der Suche, und die f-Partition wird über alle Mengenpartitionen gesucht statt über die minimal erzwungenen Gleichheiten. Für H = 5, 6 lief die Python-Fassung; für H = 7 und 8 eine Übertragung nach C++ mit derselben Logik, die für H = 5, 6 und für die T3-Läufe zeilengleich dieselbe Ausgabe liefert. Ergebnis: H = 5, 6, 7 haben ohne jede Einschränkung der Suche mit T5 keinen Überlebenden, in Übereinstimmung mit Z. Ohne T5 überleben genau (5, 10, 5) und (7, 11, 3), siehe 3.2. Mit T2 als Filter haben M = 7, 8 für H = 4 bis 8 keinen Überlebenden (T3). Für H = 8 habe ich aus Zeitgründen nur T5-zulässige Systeme durchsucht: bei M = 9, 10 mit dem Schalter `T5`, bei M = 11 mit dem Schalter `TWO=6`, also p = 3. Das ist der einzige zulässige Wert, denn T4 gibt p ≤ 19 − 2H = 3 und T5 gibt p ≥ 19 − 16 = 3. M = 11 lief in vier disjunkten Teilen (`SPLIT`), deren Zerlegung ich an H = 7 gegen den vollständigen Lauf kontrolliert habe. Kein Überlebender bei H = 8. Zusammen mit dem Zählabgleich (§4) ist die aktive Obermenge damit für alle H unabhängig nachgerechnet.

**hergeleitet (Prosa)** — (d) Gegenproben zu `double2.cpp` (Anhang D): siehe §5.

## 8. Offene Punkte

**offen** — `double2.cpp` habe ich gelesen und durch Gegenproben kontrolliert, aber nicht unabhängig neu gerechnet.

**offen** — n = 10 hängt an K Anhang A und F (§6.5). Die Eingänge aus K, F, AF und U sind übernommen (§0).

## 9. Bilanz

Die Bilanztabelle steht am Ende der Datei, nach den Anhängen.

## Anhang A — lokale Tabelle und (C) über GF(p)

**hergeleitet (Prosa)** — Python 3, nur Standardbibliothek. Aufrufe `python3 -I localtable.py 3` und `python3 -I localtable.py 5`, Laufzeit unter einer Sekunde bzw. etwa 80 Sekunden. Gezählt werden Paare (Spaltenwahl, Teilraum K); „h-class sizes“ ist die Verteilung der Stellen auf Richtungen.

```python
# Exhaustive check of the local rank/parallelism table and rule (C) over GF(p).
# A group of dimension d (1 or 2) with k active places. Column w of B is c_w*zeta_w,
# a nonzero vector of F^d; its projective class is the h-direction of w.
# Class bound: at most two places per direction.
# The image of W2 is a subspace K of ker B of dimension 1 or 2 on which every
# coordinate functional is nonzero (all k places active). f_i ~ f_j means that the
# coordinate functionals i, j restricted to K are linearly dependent.
# Standard library only.
import itertools, sys
from collections import Counter, defaultdict

p = int(sys.argv[1]) if len(sys.argv) > 1 else 5

def vecs(d):
    return [v for v in itertools.product(range(p), repeat=d) if any(v)]

def proj(v):
    # normalise: first nonzero entry 1
    for x in v:
        if x:
            inv = pow(x, p - 2, p)
            return tuple(y * inv % p for y in v)

def kernel_basis(cols, d):
    # null space of the d x k matrix with the given columns (Gaussian elimination mod p);
    # returns the list of all kernel vectors
    k = len(cols)
    rows = [[cols[w][r] % p for w in range(k)] for r in range(d)]
    piv = []
    r0 = 0
    for c in range(k):
        pr = next((r for r in range(r0, d) if rows[r][c]), None)
        if pr is None:
            continue
        rows[r0], rows[pr] = rows[pr], rows[r0]
        inv = pow(rows[r0][c], p - 2, p)
        rows[r0] = [x * inv % p for x in rows[r0]]
        for r in range(d):
            if r != r0 and rows[r][c]:
                f = rows[r][c]
                rows[r] = [(x - f * y) % p for x, y in zip(rows[r], rows[r0])]
        piv.append(c)
        r0 += 1
    free = [c for c in range(k) if c not in piv]
    basis = []
    for fc in free:
        v = [0] * k
        v[fc] = 1
        for i, pc in enumerate(piv):
            v[pc] = (-rows[i][fc]) % p
        basis.append(v)
    ker = []
    for coef in itertools.product(range(p), repeat=len(basis)):
        ker.append(tuple(sum(c * b[i] for c, b in zip(coef, basis)) % p for i in range(k)))
    return ker

def subspaces(ker, k):
    # all subspaces of dimension 1 or 2 inside the kernel (given as a set of vectors)
    nz = [v for v in ker if any(v)]
    lines = {}
    for v in nz:
        lines[proj(v)] = v
    out = []
    for v in lines.values():
        out.append((v,))
    lv = list(lines.values())
    seen = set()
    for a, b in itertools.combinations(lv, 2):
        span = frozenset(tuple((s * a[i] + t * b[i]) % p for i in range(k))
                         for s in range(p) for t in range(p))
        if span not in seen:
            seen.add(span)
            out.append((a, b))
    return out

def fpattern(basis, k):
    # coordinate functional i restricted to span(basis) = (basis[0][i], basis[1][i], ...)
    fs = [tuple(b[i] for b in basis) for i in range(k)]
    if any(not any(f) for f in fs):
        return None                      # some place inactive
    eq = {}
    for i, j in itertools.combinations(range(k), 2):
        if len(basis) == 1:
            eq[(i, j)] = True
        else:
            det = (fs[i][0] * fs[j][1] - fs[i][1] * fs[j][0]) % p
            eq[(i, j)] = (det == 0)
    return eq

stats = defaultdict(Counter)
violations = 0
for d in (1, 2):
    V = vecs(d)
    for k in (1, 2, 3, 4):
        for cols in itertools.product(V, repeat=k):
            dirs = [proj(c) for c in cols]
            if max(Counter(dirs).values()) > 2:
                continue                 # class bound
            heq = {(i, j): dirs[i] == dirs[j] for i, j in itertools.combinations(range(k), 2)}
            ker = kernel_basis(cols, d)
            for basis in subspaces(ker, k):
                eq = fpattern(basis, k)
                if eq is None:
                    continue
                r = len(basis)
                # the claims of section 1.2
                ok = True
                if k == 1:
                    ok = False
                elif k == 2:
                    ok = heq[(0, 1)] and eq[(0, 1)]
                elif k == 3:
                    ok = d == 2 and not any(heq.values()) and all(eq.values())
                else:
                    if d != 2:
                        ok = False
                    elif all(eq.values()):
                        ok = True
                    else:
                        # rule (C) for every pair; complement pair (a,b)
                        for i, j in itertools.combinations(range(4), 2):
                            a, b = [t for t in range(4) if t not in (i, j)]
                            if eq[(i, j)] != heq[(a, b)]:
                                ok = False
                        ok = ok and r == 2
                if not ok:
                    violations += 1
                    if violations <= 5:
                        print("VIOLATION", d, k, cols, basis)
                hp = tuple(sorted(Counter(dirs).values(), reverse=True))
                fp = "all-equal" if all(eq.values()) else "C-pattern"
                stats[(d, k, hp)][(r, fp)] += 1

print(f"p={p} violations={violations}")
for key in sorted(stats):
    d, k, hp = key
    print(f"d={d} k={k} h-class sizes={hp}: " +
          ", ".join(f"rank{r}/{fp}:{n}" for (r, fp), n in sorted(stats[key].items())))
```

```text
p=3 violations=0
d=1 k=2 h-class sizes=(2,): rank1/all-equal:4
d=2 k=2 h-class sizes=(2,): rank1/all-equal:16
d=2 k=3 h-class sizes=(1, 1, 1): rank1/all-equal:192
d=2 k=4 h-class sizes=(1, 1, 1, 1): rank2/C-pattern:384
d=2 k=4 h-class sizes=(2, 1, 1): rank1/all-equal:2304, rank2/C-pattern:2304
d=2 k=4 h-class sizes=(2, 2): rank1/all-equal:1152, rank2/C-pattern:576
p=5 violations=0
d=1 k=2 h-class sizes=(2,): rank1/all-equal:16
d=2 k=2 h-class sizes=(2,): rank1/all-equal:96
d=2 k=3 h-class sizes=(1, 1, 1): rank1/all-equal:7680
d=2 k=4 h-class sizes=(1, 1, 1, 1): rank1/all-equal:184320, rank2/C-pattern:92160
d=2 k=4 h-class sizes=(2, 1, 1): rank1/all-equal:552960, rank2/C-pattern:184320
d=2 k=4 h-class sizes=(2, 2): rank1/all-equal:92160, rank2/C-pattern:23040
```

## Anhang B — unabhängige Aufzählung der aktiven Obermenge

**hergeleitet (Prosa)** — Python 3, nur Standardbibliothek. Aufrufe `python3 -I indep_active.py H` (M = 9 bis 11), `python3 -I indep_active.py 5 9 11 T2` und `python3 -I indep_active.py H 7 8 T2` für H = 4, 5, 6. Lesehilfe: `p=x.5` bezeichnet Systeme mit ungerader Zahl von Stellen mit zwei hohen Punkten; dort gibt es kein Paarort-Matching, sie sind ohne Suche leer. `T5=fails` heißt 2H + p + 3(11 − M) < 19. `labelled_systems` zählt beschriftete Systeme ohne Symmetriereduktion; die Zahlen sind mit den Zählern von Z nicht vergleichbar.

```python
# Independent enumeration of the active superset of section 1.4/2 of chatgpt-a10-z7-kern.md
# for a given number H of high points. Written from the prose model only, without the
# C++ code: no degree profile is fixed in advance, no symmetry reduction, no rank budget
# during the search, and the f-partition is searched over all set partitions (not only
# over the minimal forced equalities).
#
# Model. H high points (scalar two-blocks with 3 or 4 active places). M active places,
# each described by the set of its high points (2 or 3 of them). Distinct raw groups
# share at most one high point; at most one raw group is double: its two places have
# the same high set. A place with 2 high points has a pair location with a partner that
# also has 2 high points, a disjoint high set and another raw group (h-equal, f-equal).
# Places with 3 high points may be h-paired voluntarily with each other (other raw group,
# no common high point of degree 3). Each place is in at most one h-pair.
# f-rules: pair location -> equal; degree-3 point -> all three equal (h pairwise distinct);
# degree-4 point -> all four equal, or for every pair {i,j}: f_i=f_j iff h_k=h_l for the
# complementary pair. At least two f-classes.
# Standard library only.
import itertools, sys, time
from collections import defaultdict

H = int(sys.argv[1])
MMIN, MMAX = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (9, 11)
T2 = len(sys.argv) > 4 and sys.argv[4] == "T2"     # optional: every f-class has size <= M-6

pts = range(H)
MASKS = [frozenset(c) for r in (2, 3) for c in itertools.combinations(pts, r)]

def pairs_of(m):
    return {frozenset(c) for c in itertools.combinations(sorted(m), 2)}

def systems():
    """All multisets of masks (index-nondecreasing), at most one mask twice,
    every point pair inside at most one raw group, every point degree <= 4,
    final degrees in {3,4}, size MMIN..MMAX."""
    deg = [0] * H
    out = []
    def rec(i, chosen, used, double):
        n = len(chosen)
        need = sum(max(0, 3 - x) for x in deg)
        if MMIN <= n <= MMAX and need == 0:
            out.append((tuple(chosen), double))
        if n == MMAX or need > 3 * (MMAX - n):
            return
        for j in range(i, len(MASKS)):
            m = MASKS[j]
            if any(deg[q] >= 4 for q in m):
                continue
            pm = pairs_of(m)
            if j == i and chosen and chosen[-1] == m:
                # second copy of the same mask: the double raw group
                if double is not None:
                    continue
                for q in m: deg[q] += 1
                chosen.append(m)
                rec(j + 1, chosen, used, m)
                chosen.pop()
                for q in m: deg[q] -= 1
                continue
            if pm & used:
                continue
            for q in m: deg[q] += 1
            chosen.append(m)
            rec(j, chosen, used | pm, double)   # j: allow the immediate duplicate
            chosen.pop()
            for q in m: deg[q] -= 1
    rec(0, [], frozenset(), None)
    return out

def matchings(items, ok):
    if not items:
        yield {}
        return
    a, rest = items[0], items[1:]
    for m in matchings(rest, ok):                 # a unpaired
        yield m
    for b in rest:
        if ok(a, b):
            r2 = [x for x in rest if x != b]
            for m in matchings(r2, ok):
                m2 = dict(m); m2[a] = b; m2[b] = a
                yield m2

def perfect_matchings(items, ok):
    if not items:
        yield {}
        return
    a, rest = items[0], items[1:]
    for b in rest:
        if ok(a, b):
            r2 = [x for x in rest if x != b]
            for m in perfect_matchings(r2, ok):
                m2 = dict(m); m2[a] = b; m2[b] = a
                yield m2

def f_exists(M, groups, pairloc, mate):
    """Search a set partition (restricted growth string) satisfying all f-rules."""
    # constraints indexed by the largest place they mention
    cons = defaultdict(list)
    for a, b in pairloc:
        cons[max(a, b)].append(("eq", (a, b)))
    for g in groups:
        cons[max(g)].append(("grp", g))
    lab = [None] * M
    def check(c):
        kind, g = c
        if kind == "eq":
            return lab[g[0]] == lab[g[1]]
        if len(g) == 3:
            return lab[g[0]] == lab[g[1]] == lab[g[2]]
        if lab[g[0]] == lab[g[1]] == lab[g[2]] == lab[g[3]]:
            return True
        for i, j in itertools.combinations(range(4), 2):
            k, l = [t for t in range(4) if t not in (i, j)]
            if (lab[g[i]] == lab[g[j]]) != (mate.get(g[k]) == g[l]):
                return False
        return True
    def rec(w, nlab):
        if w == M:
            if nlab < 2:
                return False
            if T2:
                sizes = defaultdict(int)
                for x in lab: sizes[x] += 1
                if max(sizes.values()) > M - 6:
                    return False
            return True
        for x in range(nlab + 1):
            lab[w] = x
            if all(check(c) for c in cons[w]) and rec(w + 1, max(nlab, x + 1)):
                return True
        lab[w] = None
        return False
    return rec(0, 0)

t0 = time.time()
stats = defaultdict(lambda: [0, 0])     # (D, M, p) -> [systems, survivors]
surv_examples = defaultdict(list)
for chosen, double in systems():
    M = len(chosen)
    D = 0 if double is None else 1
    rid = []
    r = -1
    for i, m in enumerate(chosen):
        if not (i > 0 and m == chosen[i - 1]):
            r += 1
        rid.append(r)
    at = defaultdict(list)
    for w, m in enumerate(chosen):
        for q in m:
            at[q].append(w)
    groups = [tuple(at[q]) for q in pts]
    deg = {q: len(at[q]) for q in pts}
    two = [w for w in range(M) if len(chosen[w]) == 2]
    three = [w for w in range(M) if len(chosen[w]) == 3]
    if len(two) % 2:
        stats[(D, M, len(two) / 2)][0] += 1
        continue
    P = len(two) // 2
    stats[(D, M, P)][0] += 1
    found = False
    ok2 = lambda a, b: rid[a] != rid[b] and not (chosen[a] & chosen[b])
    ok3 = lambda a, b: rid[a] != rid[b] and not any(deg[q] == 3 for q in chosen[a] & chosen[b])
    for req in perfect_matchings(two, ok2):
        pairloc = [(a, b) for a, b in req.items() if a < b]
        for opt in matchings(three, ok3):
            mate = dict(req); mate.update(opt)
            # at a degree-3 point the three h must be pairwise distinct
            if any(len(g) == 3 and any(mate.get(x) in g for x in g) for g in groups):
                continue
            if f_exists(M, groups, pairloc, mate):
                found = True
                break
        if found:
            break
    if found:
        stats[(D, M, P)][1] += 1
        if len(surv_examples[(D, M, P)]) < 1:
            surv_examples[(D, M, P)].append([sorted(m) for m in chosen])

print(f"H={H} M={MMIN}..{MMAX} T2={'on' if T2 else 'off'} time={time.time()-t0:.1f}s")
for (D, M, P) in sorted(stats):
    n, s = stats[(D, M, P)]
    t5 = "ok" if P == int(P) and 2 * H + P + 3 * (11 - M) >= 19 else "fails"
    print(f"H={H} D={D} M={M} p={P} labelled_systems={n} survivors={s} T5={t5}"
          + (f" example={surv_examples[(D, M, P)][0]}" if s else ""))
```

**hergeleitet (Prosa)** — Rohausgabe H = 5 und H = 6, M = 9 bis 11:

```text
H=5 M=9..11 T2=off time=0.1s
H=5 D=0 M=9 p=4.5 labelled_systems=10 survivors=0 T5=fails
H=5 D=0 M=10 p=5 labelled_systems=1 survivors=1 T5=fails example=[[0, 1], [0, 2], [0, 3], [0, 4], [1, 2], [1, 3], [1, 4], [2, 3], [2, 4], [3, 4]]
H=5 D=1 M=9 p=3.5 labelled_systems=10 survivors=0 T5=fails
H=5 D=1 M=9 p=4.5 labelled_systems=60 survivors=0 T5=fails
H=6 M=9..11 T2=off time=17.0s
H=6 D=0 M=9 p=3 labelled_systems=120 survivors=0 T5=ok
H=6 D=0 M=9 p=3.5 labelled_systems=1440 survivors=0 T5=fails
H=6 D=0 M=9 p=4 labelled_systems=1080 survivors=0 T5=ok
H=6 D=0 M=9 p=4.5 labelled_systems=70 survivors=0 T5=fails
H=6 D=0 M=10 p=4 labelled_systems=450 survivors=0 T5=ok
H=6 D=0 M=10 p=4.5 labelled_systems=1400 survivors=0 T5=fails
H=6 D=0 M=10 p=5 labelled_systems=465 survivors=0 T5=ok
H=6 D=0 M=11 p=4.5 labelled_systems=10 survivors=0 T5=fails
H=6 D=0 M=11 p=5 labelled_systems=240 survivors=0 T5=fails
H=6 D=0 M=11 p=5.5 labelled_systems=270 survivors=0 T5=fails
H=6 D=1 M=9 p=2.5 labelled_systems=720 survivors=0 T5=fails
H=6 D=1 M=9 p=3 labelled_systems=4440 survivors=0 T5=ok
H=6 D=1 M=9 p=3.5 labelled_systems=6480 survivors=0 T5=fails
H=6 D=1 M=9 p=4 labelled_systems=3060 survivors=0 T5=ok
H=6 D=1 M=9 p=4.5 labelled_systems=180 survivors=0 T5=fails
H=6 D=1 M=10 p=3.5 labelled_systems=900 survivors=0 T5=fails
H=6 D=1 M=10 p=4 labelled_systems=3600 survivors=0 T5=ok
H=6 D=1 M=10 p=4.5 labelled_systems=6840 survivors=0 T5=fails
H=6 D=1 M=10 p=5 labelled_systems=2250 survivors=0 T5=ok
H=6 D=1 M=11 p=4.5 labelled_systems=120 survivors=0 T5=fails
H=6 D=1 M=11 p=5 labelled_systems=1080 survivors=0 T5=fails
H=6 D=1 M=11 p=5.5 labelled_systems=1710 survivors=0 T5=fails
```

**hergeleitet (Prosa)** — Rohausgabe H = 5 mit T2:

```text
H=5 M=9..11 T2=on time=0.1s
H=5 D=0 M=9 p=4.5 labelled_systems=10 survivors=0 T5=fails
H=5 D=0 M=10 p=5 labelled_systems=1 survivors=1 T5=fails example=[[0, 1], [0, 2], [0, 3], [0, 4], [1, 2], [1, 3], [1, 4], [2, 3], [2, 4], [3, 4]]
H=5 D=1 M=9 p=3.5 labelled_systems=10 survivors=0 T5=fails
H=5 D=1 M=9 p=4.5 labelled_systems=60 survivors=0 T5=fails
```

**hergeleitet (Prosa)** — Rohausgabe M = 7, 8 mit T2, H = 4, 5, 6:

```text
H=4 M=7..8 T2=on time=0.0s
H=4 D=1 M=7 p=3.5 labelled_systems=6 survivors=0 T5=fails
H=5 M=7..8 T2=on time=0.1s
H=5 D=0 M=7 p=3 labelled_systems=10 survivors=0 T5=ok
H=5 D=0 M=8 p=3.5 labelled_systems=10 survivors=0 T5=fails
H=5 D=0 M=8 p=4 labelled_systems=15 survivors=0 T5=ok
H=5 D=1 M=7 p=2 labelled_systems=30 survivors=0 T5=ok
H=5 D=1 M=7 p=2.5 labelled_systems=60 survivors=0 T5=fails
H=5 D=1 M=8 p=3 labelled_systems=70 survivors=0 T5=ok
H=5 D=1 M=8 p=3.5 labelled_systems=60 survivors=0 T5=fails
H=5 D=1 M=8 p=4 labelled_systems=60 survivors=0 T5=ok
H=6 M=7..8 T2=on time=2.9s
H=6 D=0 M=7 p=1.5 labelled_systems=30 survivors=0 T5=fails
H=6 D=0 M=8 p=2.5 labelled_systems=360 survivors=0 T5=fails
H=6 D=0 M=8 p=3 labelled_systems=420 survivors=0 T5=ok
H=6 D=1 M=8 p=1.5 labelled_systems=120 survivors=0 T5=fails
H=6 D=1 M=8 p=2 labelled_systems=1170 survivors=0 T5=ok
H=6 D=1 M=8 p=2.5 labelled_systems=1800 survivors=0 T5=fails
H=6 D=1 M=8 p=3 labelled_systems=570 survivors=0 T5=ok
```

**hergeleitet (Prosa)** — Übertragung nach C++ (`g++ -O2 -std=c++17 indep_active.cpp -o indep_active_c`), gleiche Logik und gleiche Aufzählreihenfolge. Zusätzliche Schalter, nur für H = 8 benutzt: `T5` zählt Systeme, die T5 verletzen, durchsucht sie aber nicht (dort steht dann `survivors=0` ohne Suche); `TWO=k` erzeugt nur Systeme mit genau k Stellen mit zwei hohen Punkten; `SPLIT=a/b` behält nur die Zweige, deren erste zwei Maskenindizes (j₀, j₁) die Bedingung (97 j₀ + j₁) mod b = a erfüllen, auch für die Doppelmaske an zweiter Stelle; die b Teile sind disjunkt und überdecken alles. Die Python-Fassung für H = 7 habe ich nach etwa sieben Minuten zugunsten dieser Übertragung abgebrochen. Alle C++-Ausgaben unten stammen aus der abgedruckten Endfassung (sha256 `47b449f27aa631bd27e34800039661910b65c1fbf8cadcdab18dea9169b168e7`); die vier `SPLIT`-Läufe wurden nach der letzten Änderung der Quelle gestartet, die übrigen Läufe danach mit ihr neu gerechnet.

```cpp
// C++ port of indep_active.py (same model, same method): independent enumeration of the
// active superset of chatgpt-a10-z7-kern.md for a given number H of high points.
// All labelled systems, no fixed degree profile, no symmetry reduction, no rank budget
// in the search, f-partition searched over all set partitions (restricted growth strings).
// Usage: ./indep_active H [MMIN MMAX] [T2] [T5] [TWO=k]
// SPLIT=a/b: part a of b of the search (for parallel runs; the parts are disjoint and cover all)
// TWO=k: only systems with exactly k places with two high points (p = k/2), pruned during generation
// T5: skip the h/f search for systems violating the rank budget (survivors there are then 0 by fiat)
#include <bits/stdc++.h>
using namespace std;
int H, MMIN = 9, MMAX = 11; bool T2 = false, T5F = false; int TWO = -1;   // TWO: optional exact number of 2-mask places
int SPA = 0, SPB = 1; int J0 = -1;  // SPLIT=a/b: keep only branches whose first two mask indices (j0,j1) satisfy (j0*97+j1)%b==a
vector<int> MASKS;                       // bitmasks of 2- and 3-subsets, sizes 2 then 3
int pc(int m) { return __builtin_popcount(m); }
long long pairbits(int m) {              // bit for every point pair inside m
    long long b = 0;
    for (int a = 0; a < H; a++) for (int c = a + 1; c < H; c++)
        if ((m >> a & 1) && (m >> c & 1)) b |= 1LL << (a * 8 + c);
    return b;
}
vector<long long> PB;
int deg[8];
vector<int> chosen; int dbl = -1;        // dbl: index in chosen of the second copy
map<tuple<int,int,int>, array<long long,2>> stats;   // (D,M,2*p) -> systems, survivors
map<tuple<int,int,int>, vector<int>> example;

int M; int rid[11], msk[11], mate[11]; vector<vector<int>> groups; vector<pair<int,int>> pairloc;
int lab[11]; vector<vector<int>> consAt[11]; // constraints indexed by largest place
bool checkc(const vector<int>& g) {
    if (g[0] == -1) return lab[g[1]] == lab[g[2]];            // pair location
    if (g.size() == 3) return lab[g[0]] == lab[g[1]] && lab[g[1]] == lab[g[2]];
    if (lab[g[0]] == lab[g[1]] && lab[g[1]] == lab[g[2]] && lab[g[2]] == lab[g[3]]) return true;
    for (int i = 0; i < 4; i++) for (int j = i + 1; j < 4; j++) {
        int k = -1, l = -1;
        for (int t = 0; t < 4; t++) if (t != i && t != j) { if (k < 0) k = t; else l = t; }
        if ((lab[g[i]] == lab[g[j]]) != (mate[g[k]] == g[l])) return false;
    }
    return true;
}
bool frec(int w, int nlab) {
    if (w == M) {
        if (nlab < 2) return false;
        if (T2) { int cnt[11] = {}; for (int i = 0; i < M; i++) cnt[lab[i]]++;
                  for (int i = 0; i < 11; i++) if (cnt[i] > M - 6) return false; }
        return true;
    }
    for (int x = 0; x <= nlab; x++) {
        lab[w] = x; bool ok = true;
        for (auto& c : consAt[w]) if (!checkc(c)) { ok = false; break; }
        if (ok && frec(w + 1, max(nlab, x + 1))) return true;
    }
    return false;
}
bool fexists() {
    for (int i = 0; i < M; i++) consAt[i].clear();
    for (auto [a, b] : pairloc) consAt[max(a, b)].push_back({-1, a, b});
    for (auto& g : groups) consAt[*max_element(g.begin(), g.end())].push_back(g);
    return frec(0, 0);
}
int degp[8];
bool tripleok() {                         // at a degree-3 point the three h are distinct
    for (auto& g : groups) if (g.size() == 3)
        for (int x : g) for (int y : g) if (x != y && mate[x] == y) return false;
    return true;
}
bool optm(vector<int> items) {            // all matchings among 3-mask places
    if (items.empty()) return tripleok() && fexists();
    int a = items[0]; vector<int> rest(items.begin() + 1, items.end());
    if (optm(rest)) return true;
    for (size_t i = 0; i < rest.size(); i++) {
        int b = rest[i];
        if (rid[a] == rid[b]) continue;
        int common = msk[a] & msk[b]; bool ok = true;
        for (int q = 0; q < H; q++) if ((common >> q & 1) && degp[q] == 3) ok = false;
        if (!ok) continue;
        vector<int> r2; for (size_t j = 0; j < rest.size(); j++) if (j != i) r2.push_back(rest[j]);
        mate[a] = b; mate[b] = a;
        if (optm(r2)) return true;
        mate[a] = mate[b] = -1;
    }
    return false;
}
vector<int> threeList;
bool reqm(vector<int> items) {            // perfect matchings among 2-mask places
    if (items.empty()) return optm(threeList);
    int a = items[0]; vector<int> rest(items.begin() + 1, items.end());
    for (size_t i = 0; i < rest.size(); i++) {
        int b = rest[i];
        if (rid[a] == rid[b] || (msk[a] & msk[b])) continue;
        vector<int> r2; for (size_t j = 0; j < rest.size(); j++) if (j != i) r2.push_back(rest[j]);
        mate[a] = b; mate[b] = a; pairloc.push_back({a, b});
        if (reqm(r2)) return true;
        mate[a] = mate[b] = -1; pairloc.pop_back();
    }
    return false;
}
void process() {
    M = chosen.size(); int D = dbl >= 0 ? 1 : 0;
    int r = -1;
    for (int i = 0; i < M; i++) { if (!(i > 0 && i == dbl)) r++; rid[i] = r; msk[i] = chosen[i]; mate[i] = -1; }
    groups.assign(H, {});
    for (int w = 0; w < M; w++) for (int q = 0; q < H; q++) if (msk[w] >> q & 1) groups[q].push_back(w);
    for (int q = 0; q < H; q++) degp[q] = groups[q].size();
    vector<int> two; threeList.clear();
    for (int w = 0; w < M; w++) (pc(msk[w]) == 2 ? two : threeList).push_back(w);
    auto key = make_tuple(D, M, (int)two.size());
    stats[key][0]++;
    if (two.size() % 2) return;
    if (T5F && 2 * H + (int)two.size() / 2 + 3 * (11 - M) < 19) return;   // optional: skip search where T5 fails
    pairloc.clear();
    if (reqm(two)) { stats[key][1]++; if (example[key].empty()) example[key] = chosen; }
}
void rec(int i, long long used) {
    int n = chosen.size(), need = 0, cnt2 = 0;
    for (int m : chosen) cnt2 += pc(m) == 2;
    for (int q = 0; q < H; q++) need += max(0, 3 - deg[q]);
    if (n >= MMIN && n <= MMAX && need == 0 && (TWO < 0 || cnt2 == TWO)) process();
    if (n == MMAX || need > 3 * (MMAX - n)) return;
    for (int j = i; j < (int)MASKS.size(); j++) {
        int m = MASKS[j]; bool ok = true;
        if (TWO >= 0 && pc(m) == 2 && cnt2 >= TWO) continue;
        if (TWO >= 0 && pc(m) == 3 && cnt2 != TWO) break;   // masks are ordered: all 2-masks first
        for (int q = 0; q < H; q++) if ((m >> q & 1) && deg[q] >= 4) ok = false;
        if (!ok) continue;
        if (j == i && !chosen.empty() && chosen.back() == m) {   // second copy: double group
            if (dbl >= 0) continue;
            if (n == 1 && SPB > 1 && (J0 * 97 + j) % SPB != SPA) continue;
            for (int q = 0; q < H; q++) if (m >> q & 1) deg[q]++;
            chosen.push_back(m); dbl = chosen.size() - 1;
            rec(j + 1, used);
            chosen.pop_back(); dbl = -1;
            for (int q = 0; q < H; q++) if (m >> q & 1) deg[q]--;
            continue;
        }
        if (PB[j] & used) continue;
        if (n == 1 && SPB > 1 && (J0 * 97 + j) % SPB != SPA) continue;
        for (int q = 0; q < H; q++) if (m >> q & 1) deg[q]++;
        chosen.push_back(m); if (n == 0) J0 = j;
        rec(j, used | PB[j]);
        chosen.pop_back();
        for (int q = 0; q < H; q++) if (m >> q & 1) deg[q]--;
    }
}
int main(int argc, char** argv) {
    H = atoi(argv[1]);
    if (argc > 3) { MMIN = atoi(argv[2]); MMAX = atoi(argv[3]); }
    for (int a = 4; a < argc; a++) { if (string(argv[a]) == "T2") T2 = true; if (string(argv[a]) == "T5") T5F = true;
        if (string(argv[a]).rfind("TWO=", 0) == 0) TWO = atoi(argv[a] + 4);
        if (string(argv[a]).rfind("SPLIT=", 0) == 0) sscanf(argv[a] + 6, "%d/%d", &SPA, &SPB); }
    // same order as the Python script: combinations of size 2, then size 3, lexicographic
    for (int r = 2; r <= 3; r++) {
        vector<int> idx(r); iota(idx.begin(), idx.end(), 0);
        while (true) {
            int m = 0; for (int x : idx) m |= 1 << x; MASKS.push_back(m);
            int k = r - 1; while (k >= 0 && idx[k] == H - r + k) k--;
            if (k < 0) break; idx[k]++; for (int t = k + 1; t < r; t++) idx[t] = idx[t - 1] + 1;
        }
    }
    for (int m : MASKS) PB.push_back(pairbits(m));
    auto t0 = chrono::steady_clock::now();
    rec(0, 0);
    double sec = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
    printf("H=%d M=%d..%d T2=%s T5filter=%s TWO=%d time=%.1fs\n", H, MMIN, MMAX, T2 ? "on" : "off", T5F ? "on" : "off", TWO, sec);
    for (auto& [k, v] : stats) {
        auto [D, Mm, two2] = k; double p = two2 / 2.0;
        bool t5 = (two2 % 2 == 0) && 2 * H + two2 / 2 + 3 * (11 - Mm) >= 19;
        printf("H=%d D=%d M=%d p=%g labelled_systems=%lld survivors=%lld T5=%s", H, D, Mm, p, v[0], v[1], t5 ? "ok" : "fails");
        if (v[1]) { printf(" example=["); for (int m : example[k]) { printf("["); bool f = true;
            for (int q = 0; q < H; q++) if (m >> q & 1) { printf(f ? "%d" : ", %d", q); f = false; } printf("],"); } printf("]"); }
        printf("\n");
    }
}
```

**hergeleitet (Prosa)** — Abgleich der beiden Fassungen: `diff` der Ausgaben für H = 5, 6 (M = 9 bis 11) und für H = 4, 5, 6 (M = 7, 8, T2), jeweils ohne Zeitzeile und Beispiel:

```text
$ diff (python H=5,6) (C++ H=5,6) && echo MATCH
MATCH
$ diff (python T3 H=4..6) (C++ T3 H=4..6) && echo MATCH-T3
MATCH-T3
```

**hergeleitet (Prosa)** — Rohausgabe C++, H = 7, M = 9 bis 11, ohne T5-Schalter (Laufzeit 108 Sekunden):

```text
H=7 M=9..11 T2=off T5filter=off TWO=-1 time=107.9s
H=7 D=0 M=9 p=1.5 labelled_systems=210 survivors=0 T5=fails
H=7 D=0 M=9 p=2 labelled_systems=10080 survivors=0 T5=ok
H=7 D=0 M=9 p=2.5 labelled_systems=42210 survivors=0 T5=fails
H=7 D=0 M=9 p=3 labelled_systems=23940 survivors=0 T5=ok
H=7 D=0 M=10 p=2.5 labelled_systems=5040 survivors=0 T5=fails
H=7 D=0 M=10 p=3 labelled_systems=84840 survivors=0 T5=ok
H=7 D=0 M=10 p=3.5 labelled_systems=210420 survivors=0 T5=fails
H=7 D=0 M=10 p=4 labelled_systems=102690 survivors=0 T5=ok
H=7 D=0 M=10 p=4.5 labelled_systems=7980 survivors=0 T5=fails
H=7 D=0 M=11 p=3 labelled_systems=420 survivors=420 T5=fails example=[[0, 1],[0, 2],[1, 3],[2, 4],[3, 5],[4, 5],[0, 3, 4],[0, 5, 6],[1, 2, 5],[1, 4, 6],[2, 3, 6],]
H=7 D=0 M=11 p=3.5 labelled_systems=30870 survivors=0 T5=fails
H=7 D=0 M=11 p=4 labelled_systems=200970 survivors=0 T5=fails
H=7 D=0 M=11 p=4.5 labelled_systems=291270 survivors=0 T5=fails
H=7 D=0 M=11 p=5 labelled_systems=96390 survivors=0 T5=ok
H=7 D=0 M=11 p=5.5 labelled_systems=5670 survivors=0 T5=fails
H=7 D=1 M=9 p=1 labelled_systems=2520 survivors=0 T5=ok
H=7 D=1 M=9 p=1.5 labelled_systems=28140 survivors=0 T5=fails
H=7 D=1 M=9 p=2 labelled_systems=107100 survivors=0 T5=ok
H=7 D=1 M=9 p=2.5 labelled_systems=89460 survivors=0 T5=fails
H=7 D=1 M=9 p=3 labelled_systems=15960 survivors=0 T5=ok
H=7 D=1 M=10 p=2 labelled_systems=16380 survivors=0 T5=ok
H=7 D=1 M=10 p=2.5 labelled_systems=177660 survivors=0 T5=fails
H=7 D=1 M=10 p=3 labelled_systems=512190 survivors=0 T5=ok
H=7 D=1 M=10 p=3.5 labelled_systems=522900 survivors=0 T5=fails
H=7 D=1 M=10 p=4 labelled_systems=186795 survivors=0 T5=ok
H=7 D=1 M=10 p=4.5 labelled_systems=14490 survivors=0 T5=fails
H=7 D=1 M=11 p=3 labelled_systems=30240 survivors=1680 T5=fails example=[[0, 1],[0, 2],[0, 3],[1, 2],[1, 4],[2, 5],[0, 4, 6],[1, 5, 6],[2, 3, 6],[3, 4, 5],[3, 4, 5],]
H=7 D=1 M=11 p=3.5 labelled_systems=299880 survivors=0 T5=fails
H=7 D=1 M=11 p=4 labelled_systems=847350 survivors=0 T5=fails
H=7 D=1 M=11 p=4.5 labelled_systems=961380 survivors=0 T5=fails
H=7 D=1 M=11 p=5 labelled_systems=317940 survivors=0 T5=ok
H=7 D=1 M=11 p=5.5 labelled_systems=19950 survivors=0 T5=fails
exit=0
```

**hergeleitet (Prosa)** — Rohausgabe C++, M = 7, 8 mit T2, H = 4 bis 8:

```text
H=4 M=7..8 T2=on T5filter=off TWO=-1 time=0.0s
H=4 D=1 M=7 p=3.5 labelled_systems=6 survivors=0 T5=fails
H=5 M=7..8 T2=on T5filter=off TWO=-1 time=0.0s
H=5 D=0 M=7 p=3 labelled_systems=10 survivors=0 T5=ok
H=5 D=0 M=8 p=3.5 labelled_systems=10 survivors=0 T5=fails
H=5 D=0 M=8 p=4 labelled_systems=15 survivors=0 T5=ok
H=5 D=1 M=7 p=2 labelled_systems=30 survivors=0 T5=ok
H=5 D=1 M=7 p=2.5 labelled_systems=60 survivors=0 T5=fails
H=5 D=1 M=8 p=3 labelled_systems=70 survivors=0 T5=ok
H=5 D=1 M=8 p=3.5 labelled_systems=60 survivors=0 T5=fails
H=5 D=1 M=8 p=4 labelled_systems=60 survivors=0 T5=ok
H=6 M=7..8 T2=on T5filter=off TWO=-1 time=0.0s
H=6 D=0 M=7 p=1.5 labelled_systems=30 survivors=0 T5=fails
H=6 D=0 M=8 p=2.5 labelled_systems=360 survivors=0 T5=fails
H=6 D=0 M=8 p=3 labelled_systems=420 survivors=0 T5=ok
H=6 D=1 M=8 p=1.5 labelled_systems=120 survivors=0 T5=fails
H=6 D=1 M=8 p=2 labelled_systems=1170 survivors=0 T5=ok
H=6 D=1 M=8 p=2.5 labelled_systems=1800 survivors=0 T5=fails
H=6 D=1 M=8 p=3 labelled_systems=570 survivors=0 T5=ok
H=7 M=7..8 T2=on T5filter=off TWO=-1 time=0.3s
H=7 D=0 M=7 p=0 labelled_systems=30 survivors=0 T5=ok
H=7 D=0 M=8 p=1 labelled_systems=630 survivors=0 T5=ok
H=7 D=0 M=8 p=1.5 labelled_systems=2100 survivors=0 T5=fails
H=7 D=1 M=8 p=0 labelled_systems=210 survivors=0 T5=ok
H=7 D=1 M=8 p=0.5 labelled_systems=1260 survivors=0 T5=fails
H=7 D=1 M=8 p=1 labelled_systems=3780 survivors=0 T5=ok
H=7 D=1 M=8 p=1.5 labelled_systems=4200 survivors=0 T5=fails
H=8 M=7..8 T2=on T5filter=off TWO=-1 time=0.1s
H=8 D=0 M=8 p=0 labelled_systems=840 survivors=0 T5=ok
```

**hergeleitet (Prosa)** — Rohausgabe C++, H = 8, M = 9 und M = 10 mit Schalter `T5`:

```text
H=8 M=9..9 T2=off T5filter=on TWO=-1 time=23.7s
H=8 D=0 M=9 p=0.5 labelled_systems=3360 survivors=0 T5=fails
H=8 D=0 M=9 p=1 labelled_systems=110880 survivors=0 T5=ok
H=8 D=0 M=9 p=1.5 labelled_systems=206640 survivors=0 T5=fails
H=8 D=1 M=9 p=0 labelled_systems=6720 survivors=0 T5=ok
H=8 D=1 M=9 p=0.5 labelled_systems=85680 survivors=0 T5=fails
H=8 D=1 M=9 p=1 labelled_systems=206640 survivors=0 T5=ok
H=8 D=1 M=9 p=1.5 labelled_systems=102480 survivors=0 T5=fails
exit=0
H=8 M=10..10 T2=off T5filter=on TWO=-1 time=588.2s
H=8 D=0 M=10 p=1 labelled_systems=5040 survivors=0 T5=ok
H=8 D=0 M=10 p=1.5 labelled_systems=495600 survivors=0 T5=fails
H=8 D=0 M=10 p=2 labelled_systems=3195360 survivors=0 T5=ok
H=8 D=0 M=10 p=2.5 labelled_systems=5029920 survivors=0 T5=fails
H=8 D=0 M=10 p=3 labelled_systems=1619520 survivors=0 T5=ok
H=8 D=1 M=10 p=0.5 labelled_systems=6720 survivors=0 T5=fails
H=8 D=1 M=10 p=1 labelled_systems=564480 survivors=0 T5=ok
H=8 D=1 M=10 p=1.5 labelled_systems=4415040 survivors=0 T5=fails
H=8 D=1 M=10 p=2 labelled_systems=9602880 survivors=0 T5=ok
H=8 D=1 M=10 p=2.5 labelled_systems=5967360 survivors=0 T5=fails
H=8 D=1 M=10 p=3 labelled_systems=977760 survivors=0 T5=ok
exit=0
```

**hergeleitet (Prosa)** — Zerlegungskontrolle an H = 7: Summe der vier Teile `./indep_active_c 7 9 11 SPLIT=a/4` je (D, M, p) gegen den vollständigen Lauf (`diff`), und `TWO=6` gegen die Zeilen p = 3 des vollständigen Laufs (Skript `splitcheck.sh`, danach seine Ausgabe):

```bash
#!/bin/bash
# Check that SPLIT=a/4 partitions the H=7 search and that TWO=6 reproduces the p=3 rows.
cd "$(dirname "$0")"
for a in 0 1 2 3; do ./indep_active_c 7 9 11 SPLIT=$a/4 > sc-7-s$a.txt & done
./indep_active_c 7 9 11 TWO=6 > sc-7-two6.txt &
wait
norm() { grep '^H=7 D=' "$@" | sed -E 's/^.*(D=[0-9]+) (M=[0-9]+) (p=[0-9.]+) labelled_systems=([0-9]+) survivors=([0-9]+).*/\1 \2 \3 \4 \5/'; }
norm final/indep-7-c.txt | sort > sc-full.txt
norm sc-7-s0.txt sc-7-s1.txt sc-7-s2.txt sc-7-s3.txt | awk '{k=$1" "$2" "$3; n[k]+=$4; s[k]+=$5} END{for(k in n) print k, n[k], s[k]}' | sort > sc-split.txt
echo "rows full: $(wc -l < sc-full.txt), rows split-sum: $(wc -l < sc-split.txt)"
diff sc-full.txt sc-split.txt && echo "SPLIT sum == full run"
grep ' p=3 ' sc-full.txt > sc-full-p3.txt
norm sc-7-two6.txt | grep ' p=3 ' | sort > sc-two6-p3.txt
echo "TWO=6 rows with p=3:"; cat sc-two6-p3.txt
diff sc-full-p3.txt sc-two6-p3.txt && echo "TWO=6 p=3 rows == full run p=3 rows"
```

```text
rows full: 32, rows split-sum: 32
SPLIT sum == full run
TWO=6 rows with p=3:
D=0 M=10 p=3 84840 0
D=0 M=11 p=3 420 420
D=0 M=9 p=3 23940 0
D=1 M=10 p=3 512190 0
D=1 M=11 p=3 30240 1680
D=1 M=9 p=3 15960 0
TWO=6 p=3 rows == full run p=3 rows
```

**hergeleitet (Prosa)** — Rohausgabe C++, H = 8, M = 11, `./indep_active_c 8 11 11 TWO=6 SPLIT=a/4` für a = 0 bis 3 (parallel, je 15 bis 17 Minuten):

```text
H=8 M=11..11 T2=off T5filter=off TWO=6 time=936.9s
H=8 D=0 M=11 p=3 labelled_systems=5593150 survivors=0 T5=ok
H=8 D=1 M=11 p=3 labelled_systems=17034036 survivors=0 T5=ok
exit=0
H=8 M=11..11 T2=off T5filter=off TWO=6 time=1033.9s
H=8 D=0 M=11 p=3 labelled_systems=7440248 survivors=0 T5=ok
H=8 D=1 M=11 p=3 labelled_systems=18729028 survivors=0 T5=ok
exit=0
H=8 M=11..11 T2=off T5filter=off TWO=6 time=943.5s
H=8 D=0 M=11 p=3 labelled_systems=5948384 survivors=0 T5=ok
H=8 D=1 M=11 p=3 labelled_systems=17214758 survivors=0 T5=ok
exit=0
H=8 M=11..11 T2=off T5filter=off TWO=6 time=975.2s
H=8 D=0 M=11 p=3 labelled_systems=7017898 survivors=0 T5=ok
H=8 D=1 M=11 p=3 labelled_systems=17866098 survivors=0 T5=ok
exit=0
```

**hergeleitet (Prosa)** — Zählabgleich mit Z (Python 3, `python3 -I countcmp.py <Ausgaben>`); die vier `SPLIT`-Teile werden summiert:

```python
# Compare the labelled pattern counts of active-final (D=0, fixed sorted degree profile)
# with the labelled system counts of the independent enumeration (all profiles):
# expected  mine = patterns * C(H, number of degree-3 points).
import re, sys, math, glob
z = {}
for l in open('ref-active.txt'):
    m = re.match(r'H=(\d) D=0 M=(\d+) P=(\d) goal=(\d+) patterns=(\d+)', l)
    if m:
        H, M, P, goal, pat = int(m[1]), int(m[2]), int(m[3]), m[4], int(m[5])
        z[(H, M, P)] = (goal, pat)
mine = {}
for f in sys.argv[1:]:
    for l in open(f):
        m = re.match(r'H=(\d) D=0 M=(\d+) p=(\d+(?:\.5)?) labelled_systems=(\d+)', l)
        if m and '.' not in m[3]:
            mine[(int(m[1]), int(m[2]), int(m[3]))] = mine.get((int(m[1]), int(m[2]), int(m[3])), 0) + int(m[4])
for k in sorted(z):
    goal, pat = z[k]
    exp = pat * math.comb(k[0], goal.count('3'))
    got = mine.get(k, 0) if k in mine or pat == 0 else None
    print(f"H={k[0]} M={k[1]} P={k[2]} goal={goal} patterns={pat} x C({k[0]},{goal.count('3')}) = {exp}  independent={got}  {'MATCH' if got == exp else ('not run' if got is None else 'DIFF')}")
```

```text
$ python3 -I countcmp.py final/indep-56-c.txt final/indep-7-c.txt final/indep-8-M9.txt final/indep-8-M10.txt indep-8-M11-s0.txt indep-8-M11-s1.txt indep-8-M11-s2.txt indep-8-M11-s3.txt
H=5 M=9 P=4 goal=34444 patterns=0 x C(5,1) = 0  independent=0  MATCH
H=6 M=9 P=2 goal=344444 patterns=0 x C(6,1) = 0  independent=0  MATCH
H=6 M=9 P=3 goal=333444 patterns=6 x C(6,3) = 120  independent=120  MATCH
H=6 M=9 P=4 goal=333334 patterns=180 x C(6,5) = 1080  independent=1080  MATCH
H=6 M=10 P=4 goal=334444 patterns=30 x C(6,2) = 450  independent=450  MATCH
H=6 M=10 P=5 goal=333344 patterns=31 x C(6,4) = 465  independent=465  MATCH
H=7 M=9 P=0 goal=3444444 patterns=0 x C(7,1) = 0  independent=0  MATCH
H=7 M=9 P=1 goal=3334444 patterns=0 x C(7,3) = 0  independent=0  MATCH
H=7 M=9 P=2 goal=3333344 patterns=480 x C(7,5) = 10080  independent=10080  MATCH
H=7 M=9 P=3 goal=3333333 patterns=23940 x C(7,7) = 23940  independent=23940  MATCH
H=7 M=10 P=2 goal=3344444 patterns=0 x C(7,2) = 0  independent=0  MATCH
H=7 M=10 P=3 goal=3333444 patterns=2424 x C(7,4) = 84840  independent=84840  MATCH
H=7 M=10 P=4 goal=3333334 patterns=14670 x C(7,6) = 102690  independent=102690  MATCH
H=7 M=11 P=5 goal=3333344 patterns=4590 x C(7,5) = 96390  independent=96390  MATCH
H=8 M=9 P=0 goal=33333444 patterns=0 x C(8,5) = 0  independent=0  MATCH
H=8 M=9 P=1 goal=33333334 patterns=13860 x C(8,7) = 110880  independent=110880  MATCH
H=8 M=10 P=0 goal=33444444 patterns=0 x C(8,2) = 0  independent=0  MATCH
H=8 M=10 P=1 goal=33334444 patterns=72 x C(8,4) = 5040  independent=5040  MATCH
H=8 M=10 P=2 goal=33333344 patterns=114120 x C(8,6) = 3195360  independent=3195360  MATCH
H=8 M=10 P=3 goal=33333333 patterns=1619520 x C(8,8) = 1619520  independent=1619520  MATCH
H=8 M=11 P=3 goal=33333444 patterns=464280 x C(8,5) = 25999680  independent=25999680  MATCH
```

## Anhang C — unveränderter Nachlauf der Programme aus Z

**hergeleitet (Prosa)** — Extraktion der beiden `cpp`-Blöcke aus Z in Dateireihenfolge, Übersetzung mit `g++ -O3 -std=c++17`, Aufrufe wie in Z (`./active-final H D 25` für H = 5 bis 8, D = 0, 1; `./double2 c k S 15` für (c, k) = (2, 3), (3, 2), (3, 3), S = 5, 6), Verkettung der Logdateien in Dateinamensreihenfolge und `diff` gegen die Rohausgabe in Z. Ein zweiter Lauf mit Limit 600 Sekunden gab dieselben Ausgaben. Gesamtlaufzeit unter 6 Sekunden.

```text
$ sha256sum active-final.cpp double2.cpp
260c20fcb89c4e1dd16945713e707b8592e401ea2caeab5635dd438be09b66d9  active-final.cpp
31ad8bd26a53457c64e05b16645fa8f980c3a6e12d6eecc8462ab975b90fa644  double2.cpp
$ diff <Rohausgabe aus Z, Zeilen 231-288> active-out25.txt && echo SAME-A
SAME-A
$ diff <Rohausgabe aus Z, Zeilen 341-364> double2-out15.txt && echo SAME-B
SAME-B
$ (Limit 600 s) diff ... && echo SAME-A600 / SAME-B600
SAME-A600
SAME-B600
```

**hergeleitet (Prosa)** — Rohausgabe `active-final` (Limit 25 Sekunden):

```text
H=5 D=0 M=9 P=4 goal=34444 patterns=0 canonical=0 pairings=0 htests=0 survivors=0 result=complete
H=5 D=0 M=10 P=5 result=rank-budget
H=5 D=1 M=9 P=4 goal=34444 patterns=0 canonical=0 pairings=0 htests=0 survivors=0 result=complete
H=5 D=1 M=10 P=5 result=rank-budget
H=6 D=0 M=9 P=2 goal=344444 patterns=0 canonical=0 pairings=0 htests=0 survivors=0 result=complete
H=6 D=0 M=9 P=3 goal=333444 patterns=6 canonical=1 pairings=0 htests=0 survivors=0 result=complete
H=6 D=0 M=9 P=4 goal=333334 patterns=180 canonical=0 pairings=0 htests=0 survivors=0 result=complete
H=6 D=0 M=10 P=3 result=rank-budget
H=6 D=0 M=10 P=4 goal=334444 patterns=30 canonical=2 pairings=12 htests=20 survivors=0 result=complete
H=6 D=0 M=10 P=5 goal=333344 patterns=31 canonical=3 pairings=0 htests=0 survivors=0 result=complete
H=6 D=0 M=11 P=5 result=rank-budget
H=6 D=1 M=9 P=2 goal=344444 patterns=0 canonical=0 pairings=0 htests=0 survivors=0 result=complete
H=6 D=1 M=9 P=3 goal=333444 patterns=70 canonical=9 pairings=10 htests=30 survivors=0 result=complete
H=6 D=1 M=9 P=4 goal=333334 patterns=90 canonical=0 pairings=0 htests=0 survivors=0 result=complete
H=6 D=1 M=10 P=3 result=rank-budget
H=6 D=1 M=10 P=4 goal=334444 patterns=39 canonical=9 pairings=54 htests=78 survivors=0 result=complete
H=6 D=1 M=10 P=5 goal=333344 patterns=56 canonical=7 pairings=0 htests=0 survivors=0 result=complete
H=6 D=1 M=11 P=5 result=rank-budget
H=7 D=0 M=9 P=0 goal=3444444 patterns=0 canonical=0 pairings=0 htests=0 survivors=0 result=complete
H=7 D=0 M=9 P=1 goal=3334444 patterns=0 canonical=0 pairings=0 htests=0 survivors=0 result=complete
H=7 D=0 M=9 P=2 goal=3333344 patterns=480 canonical=5 pairings=0 htests=0 survivors=0 result=complete
H=7 D=0 M=9 P=3 goal=3333333 patterns=23940 canonical=0 pairings=0 htests=0 survivors=0 result=complete
H=7 D=0 M=10 P=1 result=rank-budget
H=7 D=0 M=10 P=2 goal=3344444 patterns=0 canonical=0 pairings=0 htests=0 survivors=0 result=complete
H=7 D=0 M=10 P=3 goal=3333444 patterns=2424 canonical=33 pairings=16 htests=84 survivors=0 result=complete
H=7 D=0 M=10 P=4 goal=3333334 patterns=14670 canonical=0 pairings=0 htests=0 survivors=0 result=complete
H=7 D=0 M=11 P=3 result=rank-budget
H=7 D=0 M=11 P=4 result=rank-budget
H=7 D=0 M=11 P=5 goal=3333344 patterns=4590 canonical=34 pairings=0 htests=0 survivors=0 result=complete
H=7 D=1 M=9 P=0 goal=3444444 patterns=0 canonical=0 pairings=0 htests=0 survivors=0 result=complete
H=7 D=1 M=9 P=1 goal=3334444 patterns=18 canonical=1 pairings=0 htests=0 survivors=0 result=complete
H=7 D=1 M=9 P=2 goal=3333344 patterns=1008 canonical=13 pairings=0 htests=0 survivors=0 result=complete
H=7 D=1 M=9 P=3 goal=3333333 patterns=624 canonical=0 pairings=0 htests=0 survivors=0 result=complete
H=7 D=1 M=10 P=1 result=rank-budget
H=7 D=1 M=10 P=2 goal=3344444 patterns=78 canonical=7 pairings=6 htests=294 survivors=0 result=complete
H=7 D=1 M=10 P=3 goal=3333444 patterns=3822 canonical=150 pairings=180 htests=1316 survivors=0 result=complete
H=7 D=1 M=10 P=4 goal=3333334 patterns=3552 canonical=1 pairings=0 htests=0 survivors=0 result=complete
H=7 D=1 M=11 P=3 result=rank-budget
H=7 D=1 M=11 P=4 result=rank-budget
H=7 D=1 M=11 P=5 goal=3333344 patterns=4592 canonical=87 pairings=0 htests=0 survivors=0 result=complete
H=8 D=0 M=9 P=0 goal=33333444 patterns=0 canonical=0 pairings=0 htests=0 survivors=0 result=complete
H=8 D=0 M=9 P=1 goal=33333334 patterns=13860 canonical=0 pairings=0 htests=0 survivors=0 result=complete
H=8 D=0 M=10 P=0 goal=33444444 patterns=0 canonical=0 pairings=0 htests=0 survivors=0 result=complete
H=8 D=0 M=10 P=1 goal=33334444 patterns=72 canonical=1 pairings=1 htests=178 survivors=0 result=complete
H=8 D=0 M=10 P=2 goal=33333344 patterns=114120 canonical=151 pairings=0 htests=0 survivors=0 result=complete
H=8 D=0 M=10 P=3 goal=33333333 patterns=1619520 canonical=0 pairings=0 htests=0 survivors=0 result=complete
H=8 D=0 M=11 P=1 result=rank-budget
H=8 D=0 M=11 P=2 result=rank-budget
H=8 D=0 M=11 P=3 goal=33333444 patterns=464280 canonical=1326 pairings=558 htests=6758 survivors=0 result=complete
H=8 D=1 M=9 P=0 goal=33333444 patterns=120 canonical=1 pairings=1 htests=366 survivors=0 result=complete
H=8 D=1 M=9 P=1 goal=33333334 patterns=1290 canonical=0 pairings=0 htests=0 survivors=0 result=complete
H=8 D=1 M=10 P=0 goal=33444444 patterns=0 canonical=0 pairings=0 htests=0 survivors=0 result=complete
H=8 D=1 M=10 P=1 goal=33334444 patterns=1746 canonical=50 pairings=26 htests=6980 survivors=0 result=complete
H=8 D=1 M=10 P=2 goal=33333344 patterns=56466 canonical=103 pairings=0 htests=0 survivors=0 result=complete
H=8 D=1 M=10 P=3 goal=33333333 patterns=26730 canonical=0 pairings=0 htests=0 survivors=0 result=complete
H=8 D=1 M=11 P=1 result=rank-budget
H=8 D=1 M=11 P=2 result=rank-budget
H=8 D=1 M=11 P=3 goal=33333444 patterns=254640 canonical=2506 pairings=3466 htests=53340 survivors=0 result=complete
```

**hergeleitet (Prosa)** — Rohausgabe `double2` (Limit 15 Sekunden):

```text
c=2 k=3 S=5 goal=34444 patterns=207 canonical=62 localnodes=10355 fullnodes=8922 result=empty
c=2 k=3 S=5 goal=44444 patterns=33 canonical=5 localnodes=0 fullnodes=0 result=empty
c=2 k=3 S=6 goal=234444 patterns=2447 canonical=697 localnodes=44299 fullnodes=1247 result=empty
c=2 k=3 S=6 goal=244444 patterns=393 canonical=44 localnodes=0 fullnodes=0 result=empty
c=2 k=3 S=6 goal=333444 patterns=5184 canonical=681 localnodes=211295 fullnodes=5604 result=empty
c=2 k=3 S=6 goal=334444 patterns=1214 canonical=211 localnodes=11738 fullnodes=83 result=empty
c=2 k=3 S=6 goal=344444 patterns=126 canonical=16 localnodes=0 fullnodes=0 result=empty
c=2 k=3 S=6 goal=444444 patterns=0 canonical=0 localnodes=0 fullnodes=0 result=empty
c=3 k=2 S=5 goal=34444 patterns=344 canonical=104 localnodes=0 fullnodes=0 result=empty
c=3 k=2 S=5 goal=44444 patterns=77 canonical=14 localnodes=0 fullnodes=0 result=empty
c=3 k=2 S=6 goal=234444 patterns=2675 canonical=630 localnodes=0 fullnodes=0 result=empty
c=3 k=2 S=6 goal=244444 patterns=794 canonical=100 localnodes=0 fullnodes=0 result=empty
c=3 k=2 S=6 goal=333444 patterns=4946 canonical=776 localnodes=0 fullnodes=0 result=empty
c=3 k=2 S=6 goal=334444 patterns=2256 canonical=373 localnodes=0 fullnodes=0 result=empty
c=3 k=2 S=6 goal=344444 patterns=689 canonical=85 localnodes=0 fullnodes=0 result=empty
c=3 k=2 S=6 goal=444444 patterns=111 canonical=7 localnodes=0 fullnodes=0 result=empty
c=3 k=3 S=5 goal=34444 patterns=344 canonical=104 localnodes=4943 fullnodes=0 result=empty
c=3 k=3 S=5 goal=44444 patterns=77 canonical=14 localnodes=0 fullnodes=0 result=empty
c=3 k=3 S=6 goal=234444 patterns=2675 canonical=630 localnodes=4936 fullnodes=232 result=empty
c=3 k=3 S=6 goal=244444 patterns=794 canonical=100 localnodes=0 fullnodes=0 result=empty
c=3 k=3 S=6 goal=333444 patterns=4946 canonical=776 localnodes=7463 fullnodes=800 result=empty
c=3 k=3 S=6 goal=334444 patterns=2256 canonical=373 localnodes=0 fullnodes=0 result=empty
c=3 k=3 S=6 goal=344444 patterns=689 canonical=85 localnodes=0 fullnodes=0 result=empty
c=3 k=3 S=6 goal=444444 patterns=111 canonical=7 localnodes=0 fullnodes=0 result=empty
```

## Anhang D — Gegenproben zu `double2.cpp`

**hergeleitet (Prosa)** — (a) Unverändertes `double2` mit den übrigen (c, k) für n = 13, Limit 120 Sekunden: `./double2 c k S 120` für (c, k) ∈ {(1,1), (1,2), (1,3), (2,1), (2,2), (3,1)}, S = 5, 6.

```text
c=1 k=1 S=5 goal=34444 patterns=15 canonical=4 localnodes=0 fullnodes=0 result=empty
c=1 k=1 S=5 goal=44444 patterns=0 canonical=0 localnodes=0 fullnodes=0 result=empty
c=1 k=1 S=6 goal=234444 patterns=186 canonical=33 localnodes=0 fullnodes=0 result=empty
c=1 k=1 S=6 goal=244444 patterns=0 canonical=0 localnodes=0 fullnodes=0 result=empty
c=1 k=1 S=6 goal=333444 patterns=794 canonical=94 localnodes=12394 fullnodes=24 result=empty
c=1 k=1 S=6 goal=334444 patterns=45 canonical=6 localnodes=0 fullnodes=0 result=empty
c=1 k=1 S=6 goal=344444 patterns=0 canonical=0 localnodes=0 fullnodes=0 result=empty
c=1 k=1 S=6 goal=444444 patterns=0 canonical=0 localnodes=0 fullnodes=0 result=empty
c=1 k=2 S=5 goal=34444 patterns=15 canonical=4 localnodes=5412 fullnodes=384 result=empty
c=1 k=2 S=5 goal=44444 patterns=0 canonical=0 localnodes=0 fullnodes=0 result=empty
c=1 k=2 S=6 goal=234444 patterns=186 canonical=33 localnodes=43321 fullnodes=24 result=empty
c=1 k=2 S=6 goal=244444 patterns=0 canonical=0 localnodes=0 fullnodes=0 result=empty
c=1 k=2 S=6 goal=333444 patterns=794 canonical=94 localnodes=143802 fullnodes=478 result=empty
c=1 k=2 S=6 goal=334444 patterns=45 canonical=6 localnodes=6786 fullnodes=0 result=empty
c=1 k=2 S=6 goal=344444 patterns=0 canonical=0 localnodes=0 fullnodes=0 result=empty
c=1 k=2 S=6 goal=444444 patterns=0 canonical=0 localnodes=0 fullnodes=0 result=empty
c=1 k=3 S=5 goal=34444 patterns=15 canonical=4 localnodes=5412 fullnodes=2134 result=empty
c=1 k=3 S=5 goal=44444 patterns=0 canonical=0 localnodes=0 fullnodes=0 result=empty
c=1 k=3 S=6 goal=234444 patterns=186 canonical=33 localnodes=43321 fullnodes=150 result=empty
c=1 k=3 S=6 goal=244444 patterns=0 canonical=0 localnodes=0 fullnodes=0 result=empty
c=1 k=3 S=6 goal=333444 patterns=794 canonical=94 localnodes=143802 fullnodes=2614 result=empty
c=1 k=3 S=6 goal=334444 patterns=45 canonical=6 localnodes=6786 fullnodes=0 result=empty
c=1 k=3 S=6 goal=344444 patterns=0 canonical=0 localnodes=0 fullnodes=0 result=empty
c=1 k=3 S=6 goal=444444 patterns=0 canonical=0 localnodes=0 fullnodes=0 result=empty
c=2 k=1 S=5 goal=34444 patterns=207 canonical=62 localnodes=0 fullnodes=0 result=empty
c=2 k=1 S=5 goal=44444 patterns=33 canonical=5 localnodes=0 fullnodes=0 result=empty
c=2 k=1 S=6 goal=234444 patterns=2447 canonical=697 localnodes=0 fullnodes=0 result=empty
c=2 k=1 S=6 goal=244444 patterns=393 canonical=44 localnodes=0 fullnodes=0 result=empty
c=2 k=1 S=6 goal=333444 patterns=5184 canonical=681 localnodes=0 fullnodes=0 result=empty
c=2 k=1 S=6 goal=334444 patterns=1214 canonical=211 localnodes=0 fullnodes=0 result=empty
c=2 k=1 S=6 goal=344444 patterns=126 canonical=16 localnodes=0 fullnodes=0 result=empty
c=2 k=1 S=6 goal=444444 patterns=0 canonical=0 localnodes=0 fullnodes=0 result=empty
c=2 k=2 S=5 goal=34444 patterns=207 canonical=62 localnodes=5412 fullnodes=48 result=empty
c=2 k=2 S=5 goal=44444 patterns=33 canonical=5 localnodes=0 fullnodes=0 result=empty
c=2 k=2 S=6 goal=234444 patterns=2447 canonical=697 localnodes=2784 fullnodes=24 result=empty
c=2 k=2 S=6 goal=244444 patterns=393 canonical=44 localnodes=0 fullnodes=0 result=empty
c=2 k=2 S=6 goal=333444 patterns=5184 canonical=681 localnodes=5787 fullnodes=168 result=empty
c=2 k=2 S=6 goal=334444 patterns=1214 canonical=211 localnodes=0 fullnodes=0 result=empty
c=2 k=2 S=6 goal=344444 patterns=126 canonical=16 localnodes=0 fullnodes=0 result=empty
c=2 k=2 S=6 goal=444444 patterns=0 canonical=0 localnodes=0 fullnodes=0 result=empty
c=3 k=1 S=5 goal=34444 patterns=344 canonical=104 localnodes=0 fullnodes=0 result=empty
c=3 k=1 S=5 goal=44444 patterns=77 canonical=14 localnodes=0 fullnodes=0 result=empty
c=3 k=1 S=6 goal=234444 patterns=2675 canonical=630 localnodes=0 fullnodes=0 result=empty
c=3 k=1 S=6 goal=244444 patterns=794 canonical=100 localnodes=0 fullnodes=0 result=empty
c=3 k=1 S=6 goal=333444 patterns=4946 canonical=776 localnodes=0 fullnodes=0 result=empty
c=3 k=1 S=6 goal=334444 patterns=2256 canonical=373 localnodes=0 fullnodes=0 result=empty
c=3 k=1 S=6 goal=344444 patterns=689 canonical=85 localnodes=0 fullnodes=0 result=empty
c=3 k=1 S=6 goal=444444 patterns=111 canonical=7 localnodes=0 fullnodes=0 result=empty
```

**hergeleitet (Prosa)** — (b) Abgeschwächte Kopie `double2-relaxed.cpp`, erzeugt mit drei `sed`-Ersetzungen: `geo` gibt sofort `true` zurück, im Blatt entfällt `touches()!=K`, in `check` entfällt das frühe Abschneiden `touches()>K`. Unterschied (nach Zerlegung an `;`):

```text
91c91,92
< bool geo(){if(touches()>K)return false
---
> bool geo(){return true
> if(touches()>K)return false
131c132
< if(a<0){if(left||p!=13||touches()!=K)return false
---
> if(a<0){if(left||p!=13)return false
243d243
< if(touches()>K)return
```

**hergeleitet (Prosa)** — Rohausgabe der Kopie (ohne die Zeilen der Blattdaten), Limit 60 Sekunden je Aufruf:

```text
LEAF S=5 c=2 k=3
c=2 k=3 S=5 goal=34444 patterns=52 canonical=13 localnodes=10589 fullnodes=60377 result=leaf
LEAF S=6 c=2 k=3
c=2 k=3 S=6 goal=234444 patterns=513 canonical=106 localnodes=70961 fullnodes=12166 result=leaf
c=3 k=2 S=5 goal=34444 patterns=344 canonical=104 localnodes=58363 fullnodes=133352 result=empty
LEAF S=5 c=3 k=2
c=3 k=2 S=5 goal=44444 patterns=55 canonical=12 localnodes=4059 fullnodes=3587 result=leaf
c=3 k=2 S=6 goal=234444 patterns=2675 canonical=630 localnodes=421656 fullnodes=17532 result=empty
LEAF S=6 c=3 k=2
c=3 k=2 S=6 goal=244444 patterns=173 canonical=16 localnodes=5874 fullnodes=424 result=leaf
c=3 k=3 S=5 goal=34444 patterns=344 canonical=104 localnodes=58363 fullnodes=133352 result=empty
LEAF S=5 c=3 k=3
c=3 k=3 S=5 goal=44444 patterns=55 canonical=12 localnodes=4059 fullnodes=3587 result=leaf
c=3 k=3 S=6 goal=234444 patterns=2675 canonical=630 localnodes=421656 fullnodes=17532 result=empty
LEAF S=6 c=3 k=3
c=3 k=3 S=6 goal=244444 patterns=173 canonical=16 localnodes=5874 fullnodes=424 result=leaf
```

**hergeleitet (Prosa)** — Ein Blatt der Kopie (`./double2-relaxed 2 3 6 60`), Spalten: Stelle, Rohgruppe, je Slot Punkt:Steigungsklasse, erzwungener h-Partner:

```text
LEAF S=6 c=2 k=3
0 L0: 2:22 3:30 6:31 mate=2
1 L0: 2:22 3:30 7:31 mate=-1
2 L1: 0:22 1:30 6:31 mate=0
3 L2: 0:32 4:30 8:31 mate=8
4 L3: 1:32 4:22 9:31 mate=9
5 L4: 2:32 4:30 10:31 mate=10
6 L5: 3:32 4:22 11:31 mate=7
7 L6: 1:32 5:22 11:31 mate=6
8 L7: 2:32 5:30 8:31 mate=3
9 L8: 3:32 5:22 9:31 mate=4
10 L9: 5:30 10:31 12:32 mate=5
```

**hergeleitet (Prosa)** — Prüfer für dieses Blatt (Python 3, Standardbibliothek, `python3 -I checkleaf.py leaf-relaxed.txt`). Er kontrolliert K1 (Grade, Paar-Eindeutigkeit der Rohgruppen, gleiche Zweierpunkte und disjunkte Einerpunkte der Doppelgruppe), K2 (Wurzelpaare an Skalar-, Nichtskalar- und Einerpunkten), K3 (Matching, verschiedene Rohgruppen) und die Klassenregel an Skalargruppen mit zwei Stellen, und berechnet c und k.

```python
# Check a LEAF printed by double2 (relaxed copy) against K1-K3 of the core model
# (without K4): degrees, pair uniqueness of raw groups, double group rules, root pairs,
# forced pairings. Standard library only. Usage: python3 -I checkleaf.py leaf.txt
import sys, re
from collections import defaultdict
lines = open(sys.argv[1]).read().split('\n')
S = int(re.search(r'S=(\d+)', lines[0]).group(1))
rows = []
for ln in lines[1:12]:
    w, rest = ln.split(' ', 1)
    lid = int(rest.split(':')[0][1:])
    inc = [tuple(map(int, t.split(':'))) for t in rest.split(' ')[1:4]]
    mate = int(rest.split('mate=')[1])
    rows.append((lid, inc, mate))
n = 13
two = set(range(6))                      # n=13: six two-points, S of them scalar
at = defaultdict(list)
for w, (lid, inc, mate) in enumerate(rows):
    assert len({p for p, b in inc}) == 3 and len({b for p, b in inc}) == 3
    for p, b in inc:
        root = frozenset(c for q, c in inc if q != p)
        at[p].append((w, root))
assert sorted(at) == list(range(n))
assert sum(2 if p in two else 1 for p in at) == 19
pairs = set()
for p, lst in at.items():
    d = 2 if p in two else 1
    assert d <= len(lst) <= 2 * d, ("K1", p)
    roots = defaultdict(list)
    for w, r in lst:
        roots[r].append(w)
    if p < S:
        assert len(roots) == 1, ("scalar", p)
    elif d == 2:
        assert len(roots) == 2 and all(len(v) <= 2 for v in roots.values()), ("nonscalar", p)
    else:
        assert len(roots) == 1 and len(lst) <= 2, ("one-point", p)
    if not (p < S):
        for v in roots.values():
            if len(v) == 2:
                pairs.add(tuple(sorted(v)))
grp = defaultdict(list)
for w, (lid, inc, mate) in enumerate(rows):
    grp[lid].append(w)
union = {l: set(p for w in ws for p, b in rows[w][1]) for l, ws in grp.items()}
for a in union:
    for b in union:
        if a < b:
            assert len(union[a] & union[b]) <= 1, ("pair uniqueness", a, b)
dbl = [l for l, ws in grp.items() if len(ws) == 2]
assert len(dbl) == 1
w0, w1 = grp[dbl[0]]
P0 = {p for p, b in rows[w0][1]}; P1 = {p for p, b in rows[w1][1]}
c = len(P0 & P1)
assert (P0 & P1) <= two and not ((P0 ^ P1) & two), "double: same two-points, disjoint one-points"
k = sum(1 for l in union if l != dbl[0] and union[l] & union[dbl[0]])
used = [w for pr in pairs for w in pr]
assert len(used) == len(set(used)) and all(rows[a][0] != rows[b][0] for a, b in pairs)
assert all(rows[a][2] == b for a, b in pairs) and sum(r[2] >= 0 for r in rows) == 2 * len(pairs)
for p in range(S):
    ws = [w for w, r in at[p]]
    if len(ws) == 2:
        assert tuple(sorted(ws)) not in pairs, "scalar group needs two classes"
print(f"leaf satisfies K1-K3: S={S} c={c} k={k} forced pairs={sorted(pairs)}")
```

```text
leaf satisfies K1-K3: S=6 c=2 k=5 forced pairs=[(0, 2), (3, 8), (4, 9), (5, 10), (6, 7)]
```

## Bilanz (Schlusstabelle)

| Kontrollpunkt | Urteil | betroffene Folgerungen |
|---|---|---|
| 1 — §1.1, §1.2: W₂, gemeinsame f-Partition, Tabelle für 1 bis 4 aktive Stellen, (C) mit Faktoren c, Verhältnis zu O §2 | trägt; Z folgt der Ersatzform (1) aus O §2.2 auf der Ebene der Obermenge und verschärft O §2.1 durch T1 bis T3 | Z §1, §2, Schlussformulierung |
| 2 — §1.3: T1 (auch mit Doppelgruppe), T2, T3 mit Zählung bei M = 8 | trägt | M ≥ 9 in Anhang A von Z |
| 3 — §1.4: T4, T5, aktive Doppelgruppe, freiwillige h-Gleichheiten mit inaktiven Stellen | trägt mit Korrektur der Begründung in T4: Ein zweiter Paarort scheitert an K3 (anderer Partner) oder K1 (gleicher Partner), nicht nur am gleichen Partner. T5 trägt die Last für (H, M, p) = (5, 10, 5) und (7, 11, 3) | Z §1.4, §2 (`rank-budget`-Zeilen), Leere für n = 11 bis 14 |
| 4 — §2, Anhang A: `rec`, `pick`, `canon`, `req`, `opt`, `dirs` | trägt; keine Lücke gefunden; unabhängig nachgerechnet für H = 5 bis 8 (H = 8 auf den T5-zulässigen Systemen); D = 0-Zählungen stimmen exakt mit Z überein | K(n) + Z7 leer für n = 11 bis 14 |
| 5 — §3, Anhang B: `double2.cpp`, freie Slotnummerierung in `ones` und `twopoint` | trägt; die Leere hängt wesentlich an K4 (Gegenprobe ohne K4 findet Blätter) | drei K(13)-Teilfälle aus K §3.3 |
| 6 — §4: Q1, Q2, n = 15, Eingänge | trägt; Eingänge richtig übernommen | K₀ = 0 für n = 13, 14; K₀ ≠ 0 leer; Gesamtfolgerung (mit n = 10 aus K) |
| 7 — eigener Nachlauf | Ausgaben zeichengleich; eigene Programme ohne Widerspruch zu Z | — |
