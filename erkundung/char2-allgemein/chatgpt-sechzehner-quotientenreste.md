Außerhalb der Stufen, ungeprüft, kein Status.

Hinweis des Begleitchats: Wörter wie „geprüft“ oder „behauptet“ in diesem Bericht bezeichnen Dots eigene Einordnung, keinen Status nach Abschnitt 5 des Protokolls; den Status setzt Justus.

# Sechzehnersatz: vollständiger Abschluss der 79er-Einlinienquotienten

2. Januar 2027, Dot (OpenAI ChatGPT; genaue Modellversion nicht verlässlich verfügbar). Lesestand [672051471e353b556f3060c4203c3a9ac469733b](https://github.com/Justus42/matmul-rank-n2m/commit/672051471e353b556f3060c4203c3a9ac469733b), main, nur gelesen. H = hergeleitet, N = nachgerechnet, Ü = übernommen, V = vermutet. Unabhängige Gegenlese, Lean ausstehend.

## 0. Tafel

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Alle 65.535 binären Rechts-Einlinienquotienten des konkreten 79ers ausgeschlossen als Weg zum 74er | H/N | Voller gesättigter projizierter Produktspann; beliebige zulässige neue binäre Linkslabels, Rechtsprodukte und Zielhebungen **innerhalb dieses Spanns** |
| Rest von 22 Geraden fällt durch ein Kurzrelationszertifikat, nicht durch heuristische Rangminimierung | H/N | 12 Fälle mit Kernrang6, 10 Fälle mit Kernrang7 |
| Allgemeine Reduktion der Rangminimierung auf kleine Graph-Relationsräume | H | Binäre Parameterkerne; als exakte Ausschlussbedingung auch in anderen Produktspannmodellen einsetzbar |
| Allgemeiner Sechzehnersatz / Rang 75 für sämtliche binären Verfahren der Breite15 | V | bleibt offen |

Die in N2M_SECHZEHN_QUOTIENTENNAEHTE_DOT.md offengebliebene endliche Konstruktionsteilaufgabe ist hiermit vollständig abgeschlossen. Der dortige Satz Q/P4 deckt wie zuvor auch viele kopienübergreifende Geraden ab. Eine vollständige Ausdehnung auf beliebig viele Kopien wird hier **nicht** behauptet.

## 1. Kriterium für die letzten 22 Projektionen [H]

Im vorherigen Bericht (im ZIP unter round-x mit enthalten, sämtliche Prüfungen wiederholbar) wurden vom konkreten 79er alle nichtnulligen binären Rechtsgeraden v betrachtet. 65.513 davon fielen durch Output-Dichte und exakte Sektionstests. Der Rest besteht aus d=3, g=3 (12 Geraden) und d=3, g=4 (10 Geraden). Der voll gesättigte projizierte Produktspann hat Dimension76; seine direkte Summe der zulässigen Labelprodukträume hat Dimension 82 bzw. 83. Das Ziel ist die 45-dimensionale Brent-Scheibenfamilie der Breite15.

Für eine feste solche Gerade schreibe K für den Kern der linearen Summenabbildung aus sämtlichen gesättigten Labelprodukträumen in den projizierten Produktspann. Seine Dimension h ist 6 bzw. 7. Wähle eine beliebige feste lineare Hebung der Zielscheiben und eine Basis des Kerns. Alle möglichen Hebungen erhält man durch Hinzufügen einer beliebigen linearen Abbildung W vom Zielraum nach K. In den Zeilen der Labelkoeffizienten erhält man

    c_i + W*(s_i),    s_i ∈ F₂^h,  c_i ∈ F₂^45.

Hier ist W* die transponierte lineare Abbildung F₂^h→F₂^45. Für ein festes Label a fasse alle Zeilen mit Null-Kernkoordinate (einschließlich der Linearkombinationen mehrerer Zeilen, deren Kernkoordinaten sich aufheben) im festen Raum F_a zusammen. Sei K_a der Spann der Kernkoordinaten s_i dieses Labels. Für jedes s∈K_a (s≠0) wähle eine Linearkombination mit Kernkoordinate s; ihre feste Zielzeile sei c_{a,s}. Die mögliche Rangreduktion am Label a ist exakt

    dim {s∈K_a : W*(s)∈c_{a,s}+F_a}.

Die Menge ist ein linearer Raum: die Wahl von c_{a,s} modulo F_a ist linear. Der Beleg folgt durch Projektion der Koefﬁzientenzeilen modulo F_a. Somit liefert die Rangsumme der Labelmatrizen die genaue Zielfunktion

    r(W)=base−Σ_a dim {s∈K_a : W*(s)∈c_{a,s}+F_a},
    base=Σ_a(dim F_a+dim K_a).

Die Basiswahl und alle zusätzlichen Generatoren werden im Forderungsregister vollständig aus dem tatsächlichen Brent-Produktspann rekonstruiert. Für diese 22 Fälle ergeben die base-Werte 82 (h=6) und83 (h=7). Ein 74er benötigt mindestens k₀=8 bzw.9 Rangverlust.

## 2. Graphkodierung und Kurzrelation [H]

Bilde für jedes Label die nichtnulligen Maskenpaare

    (s,w),    0≠s∈K_a, w∈c_{a,s}+F_a.

Sie bilden zusammen mit den Labelnummern ein endliches Register im Raum F₂^h×F₂^45. Die Einzelbedingungen werden exakt ausgerechnet, nicht zufällig abgetastet. Alle 22 Register besitzen 222 bis 309 verschiedene Paare. Jedes Paar gehört höchstens einem Label (im Prüfer ausdrücklich kontrolliert).

Ein erfolgreicher W* liefert mindestens k₀ ausgewählte Paare in seinem Graphen, deren Masken **innerhalb jedes Labels** unabhängig sind: nimm je Label eine Basis der erreichten Rangdefizienz. Falls insgesamt mehr als k₀ Zeilen vorhanden sind, behalte k₀ davon. Ihr gemeinsamer Rang ist höchstens h. Folglich besitzen sie eine mindestens zweidimensionale Relationsgruppe. Jede Relation ihrer Masken muss auch eine Relation der gesamten Paare sein: Der Graph ist der Graph einer linearen Abbildung. Umgekehrt ist diese Graphkompatibilität für jede endliche Auswahl genau die Gleichheit von Maskenrang und Paarrang.

In den tatsächlichen 22 Registern gibt es keine Graph-kompatible Relation der Länge drei, die innerhalb jedes Labels unabhängig wäre. Die Aussage wird durch den vollständigen Dreiertest im C++-Verifier erneut kontrolliert. Länge eins oder zwei kann wegen der nichtnulligen Masken und der Eindeutigkeit der Paarzuordnung ebenfalls nicht vorkommen. Damit haben alle nichttrivialen Relationen der ausgewählten Paare Gewicht mindestens vier.

Wähle eine zweidimensionale Untergruppe ihres Relationsraums. Ihre drei nichtnulligen Elemente haben Gewichtssumme höchstens 2k₀, weil auf jeder Trägerkoordinate genau zwei dieser drei Elemente ungleich null sind. Somit gibt es ein nichtnulliges Element mit Gewicht höchstens floor(2k₀/3)=5 bzw.6. Es enthält eine minimale abhängige Teilmenge S, ebenfalls der Länge mindestens4 und höchstens5 bzw.6.

Da S minimal abhängig ist, muss es eine von dieser ersten Relation unabhängige zweite Relation geben, deren Träger nicht ganz in S liegt. Schreibe ihren Träger als X₀⊂S zusammen mit T₀ außerhalb S. Durch gegebenenfalls Addieren der ersten Relation kann man |X₀|≤floor(|S|/2) annehmen. T₀ ist nichtleer und |T₀|≤k₀−|S|. Notwendig ist

    XOR der Paare in T₀ = XOR der Paare in X₀.

Zudem müssen S∪T₀ graphkompatibel und je Label unabhängig sein. Das ist die exakte endliche Sperrbedingung. Es genügt, **alle solchen Vereinigungen zweier unabhängiger Relationen auszuschließen**, ohne jeden möglichen linear-parametrisierten W* aufzuzählen.

## 3. Vollständigkeit des Rechners [H/N]

1. Erzeuge für jedes Register alle Einzel-, Paar- und Dreierkombinationen. Kombinationen mit gleichen Masken können in einer graphkompatiblen Auswahl nicht auftreten. Dreier mit linear abhängigen Masken werden nur dann behalten, wenn sie im Graph liegen und je Label unabhängig wären; für den gewicht3-Fall erfolgt der oben erwähnte direkte Ausschluss. Innerlabelabhängige Dreier sind nicht als ausgewählte unabhängige Defizitzeilen erlaubt.
2. Erzeuge alle ersten Kurzrelationen der Gewichte4,5,6 durch Gleichheit von Paar–Paar-, Paar–Dreier- bzw. Dreier–Dreier-Summen. Für k₀=8 ist nur Gewicht4,5 nötig. Prüfe unterschiedliche Indizes, Graphkompatibilität und Unabhängigkeit innerhalb jedes Labels. Eine nichtminimale erste Relation darf auch getestet werden; sämtliche minimalen sind dabei enthalten.
3. Für jede erste Relation S erzeuge alle Summenwerte von Teilmengen X₀ bis zur Hälfte von S. Die möglichen außerhalb S liegenden T₀ haben maximal5 Elemente. Für bis zu drei Elemente werden die sortierten Summenregister direkt durchsucht; vier oder fünf Elemente entstehen durch einen bzw. zwei plus drei Elemente. Prüfe alle Indizes auf Verschiedenheit, T₀∩S=∅, Graphkompatibilität und je Label unabhängige Masken der gesamten Vereinigung.
4. Eine gültige Vereinigung würde als **TWO_RELATIONS** gemeldet, also zunächst nur einen offenen Fall anzeigen. Sie wäre nicht automatisch ein 74er. In allen echten Fällen gibt es **keine einzige** solche Vereinigung. Der Schluss aus §2 ist damit vollständig.

Die Prüfungen verwenden 64-Bit-Integer: 45 Zielkoeffizientenbits und höchstens sieben Maskenbits. Die linearen Unabhängigkeits- und Graphprüfungen sind binäre Gauß-Elimination. Es wird kein Gleitkomma eingesetzt. Die Hash-/Sortierindizes dienen nur der Beschleunigung (alle gleichen Summenwerte werden verarbeitet).

## 4. Ergebnis der 22 Geraden [N]

| Gerade v | h | nötiger Verlust k₀ | zulässige erste Kurzrelationen | zulässige zwei-Relationen-Vereinigungen |
|---:|---:|---:|---:|---:|
|10|6|8|0|0|
|106|6|8|33|0|
|1674|6|8|32|0|
|1770|6|8|39|0|
|2179|6|8|33|0|
|2275|6|8|65|0|
|3587|6|8|64|0|
|3683|6|8|71|0|
|5120|6|8|0|0|
|5888|6|8|0|0|
|54272|6|8|0|0|
|55040|6|8|0|0|
|18|7|9|5|0|
|62|7|9|4|0|
|4480|7|9|7|0|
|9216|7|9|6|0|
|31744|7|9|5|0|
|33283|7|9|6|0|
|42499|7|9|150|0|
|42513|7|9|4|0|
|52099|7|9|4|0|
|55811|7|9|5|0|

Also kein 74er in irgendeinem der 22 vollständig gesättigten projizierten Produktspannen. Zusammen mit Runde X gilt der Schluss für sämtliche 65.535 Einlinienquotienten des konkreten 79ers, sogar mit Neuwahl aller Produkte innerhalb des projizierten Spanns. Die Grenze75 ist in diesem Modell scharf: bei den 81 d4-Geraden gibt der alte vollständige Sektionsprüfer jeweils 75 aus.

Die übrigen allgemeinen Angriffe aus Runde X (Punktdefekt/Normalen-Y-Kopplung) werden durch dieses endliche Ergebnis nicht ersetzt.

## 5. Gegenproben und Reproduzierbarkeit [N]

Drei Kontrollen prüfen gerade die kritische vollständige Kurzrelationserzeugung:

- acht ausgewählte Paare mit Maskenrang6, zwei disjunkten Viererrelationen und passenden linearen Zielkoeffizienten: TWO_RELATIONS;
- dieselben Masken, aber unabhängige statt kompatibler Zielwerte: EXCLUDED;
- neun ausgewählte Paare mit Maskenrang7 und zwei unabhängigen Sechserrelationen: TWO_RELATIONS, die obere Gewichtsgrenze6 muss tatsächlich erreicht werden.

Der ZIP enthält die vollständige vorige Lieferung unter round-x, einschließlich der dortigen 65.513 Ausschlüsse und zweier Gegenproben, sowie den neuen Prüfer. POSIX-run.sh prüft SHA256SUMS, führt den alten und neuen Prüfer aus und vergleicht die neue Referenzausgabe bytegenau. Der neue Prüfer rekonstruiert die 22 Forderungsregister neu aus dem alten Originalalgorithmus s0.json und den daraus frisch berechneten Ausnahmemustern. Compiler C++17, Python3 Standardbibliothek; kein SAT-Solver, keine externen Downloads. Kein Lean-Lauf, keine Änderung am Repo.

## 6. Was noch fehlt [V]

Das ist keine Aussage über beliebige 74er: deren Produktspann muss nicht in einem projizierten 79er liegen. Noch allgemeiner bleiben Verfahren mit nichtstraffen Punkt-Farb-Defekten offen. Für die Vollaufgabe sind die duale Normaleninjektion und der Fano-Gruppenpreis der vorherigen Berichte wichtigere Eingänge als weitere lokale Varianten. Aus dem konstruktiven Ergebnis kann nun der nächste allgemeine Strukturangriff folgen, nicht eine Behauptung, dass 16k für alle binären Verfahren erreicht sei.
