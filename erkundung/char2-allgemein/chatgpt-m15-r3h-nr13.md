Außerhalb der Stufen, ungeprüft, kein Status.

# m = 15, Profil 15.10, R3h Nr. 13: zwei Ausnahmepakete im gemeinsamen Farblift

Dot (ChatGPT), 27.12.2026. Nur gelesen; kein Lean. **Übernommen (Lesestand):** [f7ff3b516f58233b66e211c9f9a6815fad12ad38](https://github.com/Justus42/matmul-rank-n2m/commit/f7ff3b516f58233b66e211c9f9a6815fad12ad38), einziger Treffer der Dateihistorie auf `main`; am ersten Elterncommit `f9df325d9f38441d119a17cc8fca4675495910c2` fehlt die Auftragsdatei (404). Die vier verwendeten Register stimmen per Git-Blob-Prüfsumme mit diesem Stand überein. Details und weitere Quellprüfsummen im ZIP.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **Alle 552 Schnitte von Nr. 13 ausgeschlossen.** | hergeleitet / nachgerechnet | einziges verbliebenes T-Modell, unter den Registereingängen unten |
| 552 → 108 Vertreter; 444 explizite Scherungszertifikate | nachgerechnet | alle sechs Wp-Markierungen, auch ein Punkt mit zweidimensionalem Fehlerraum |
| 78 Vertreter fallen am ersten gewöhnlichen Punkt, 5 am zweiten, 25 erst in gemeinsamer Wahl | nachgerechnet | zwei gewöhnliche Punkte je Vertreter; keine Suchgrenze |
| Nr. 11 und Nr. 17 bei B*=26: gelockerter Farblift mit zusätzlichen Ausnahmeorten | hergeleitet / nachgerechnet | 108 bzw. 16 Markierungen; kein Ausschluss, genaue Grenzen §5 |
| Zwei absichtliche Verfälschungen erkannt; unabhängige Rekonstruktion sämtlicher Schnitte | nachgerechnet | roher Quotient und Scherungszertifikat |

## 0. Eingänge und Beleggrenze (übernommen)

- `chatgpt-m15-r3h.md` §§0–4 (noch nicht gegengelesen), dessen `ref/rest/13-r15-B26.txt` und `13-cuts.txt`; `chatgpt-m15-r3h-nr19-farblift.md` §§1–3 (noch nicht gegengelesen), dort insbesondere gemeinsame Signatur, reiner Graphpaarfarblift und die acht Scherungen.
- `chatgpt-m15-theta-drei.md` und die vorigen Berichte, wie in R3h §0; `(IH₁₅)`; `erkundung/moonshots/3213-fanokern/gegenlesung-paarzahl.md` §§3.4,4. Nr. 13 gehört zu 15.10; weder die Qm-Zeilen noch die übrigen R3h-Reste werden hier durch einen Schluss mit abgedeckt.
- Die Abdeckung des R3h-Registers ist ein Eingang, kein hier neu hergeleitetes Resultat. Im R3h-Bericht §0 ist der Anschluss von Lemma S an dessen Projektionspreis (4), insbesondere Verlust reiner Dreierblockrichtungen bei m'=14, eigens als Prüfpunkt benannt. Das bleibt so. Der hier neue Ausschluss selbst liegt vollständig bei m'=15 und benutzt keinen Projektionspreis bei Breite 14. Es wird nirgends R₂(15)=75 vorausgesetzt.

## 1. Was sich gegenüber Nr. 19 ändert

**Übernommen:** m=15, r=74, k_H=14, D=3, u=1, d_Ω=2, q=1, ℓ₀=2, B=B*=26, ε=2; T=(81,1024,16544), X′=T^⊥⊆F₂¹⁸, dim X′=15. Die sechs Labels sind die vier konstanten und die beiden beweglichen Hüllengeneratoren. L_p={η:p⊗η∈X′}. Die Dimensionen für p=1,…,7 sind (4,3,4,5,4,3,4); ihr Schnitt ist I=⟨8⟩ in der 6-Bit-Kodierung. Die 26 unabhängigen reinen Blockrichtungen lassen deshalb in genau einem L_p eine Hyperebene L'_p fehlen, die I nicht enthält. Sonst verbliebe die Summenrelation der sieben Fanoquadrate. An allen übrigen Punkten gilt L'_p=L_p (R3h §4).

**Hergeleitet aus dem übernommenen Blockpreis:** Jeder außergewöhnliche Block (Einzelblock oder gerader Dreier) liefert höchstens eine w-Richtung, alle Graphpaare haben w=0. Tatsächlich hat jede der sechs Wp-Markierungen Σ dim Wp=ε=2. Damit müssen beide Ausnahmeblöcke nichtrein sein. Sie liegen entweder zusammen an einem Punkt mit dim Wp=2 oder an zwei Punkten mit je dim Wp=1. Das unterscheidet den Fall von Nr. 19; man darf nicht nur den ersten oder letzten markierten Punkt freilassen. Für die Rechnung bezeichne S={p:Wp≠0}. An **jedem** p∉S sind sämtliche Blöcke Graphpaare. Am Punkt oder an den Punkten aus S verbleibt die volle lokale, durch Wp und den Schnitt erlaubte Y-Hülle.

**Hergeleitet:** Die reinen Richtungen an jedem gewöhnlichen p∉S sind daher eine disjunkte Basisaufteilung nach den drei Paarfarben. Ihre Spannen erfüllen L'_p=L_{p,0}⊕L_{p,1}⊕L_{p,2}. Nichts über die Verteilung der beiden Ausnahmepakete auf die inneren Farben wird vorausgesetzt. Insbesondere braucht man nicht zu entscheiden, ob sie beide Dreier sind: alle diese Formen sind am Sonderpunkt gelockert. Die Rechenabschlüsse müssen somit auch gegen diese größere Hülle gelten.

**Hergeleitet / nachgerechnet:** Falls die reine Hyperebene am Punkt pc mit dim W_pc=2 liegt, braucht der polynomiale Schnitt **vier Bits** (zwei Koeffizienten für jede von zwei unabhängigen w-Richtungen), nicht nur das Zweibitwort von Nr. 19. Zur Rekonstruktion des Registers:

1. Beschränke den lokalen Transporterkern auf w∈Wp. Eliminiere führende Bits von w und wähle für eine Basis von Wp die entsprechenden rechten Polynomrepräsentanten b_i. In der alten Kodierung werden die Pivots aufsteigend geordnet.
2. Für w=Σ a_i w_i setze b(w)=Σ a_i b_i. Nach Subtraktion dieses Repräsentanten liegt der rechte Faktor im reinen lokalen Kern. Wende das binäre Hyperebenenfunktional F auf beide Koeffizienten dieses reinen Restes an, und vergleiche mit Σ a_i pol_i. Das sind zwei lineare Gleichungen über F₂. Bei W_pc=0 entfällt pol, bei dim=1 gibt es vier, bei dim=2 sechzehn Möglichkeiten.
3. Die Hyperebenenfunktionale sind alle verschiedenen Einschränkungen F|L_pc mit F(8)=1. Der unabhängige Prüfer `coverage.py` rekonstruiert sie in der ursprünglichen Reihenfolge; für jeden der sechs Wp-Sätze summieren sich die Möglichkeiten zu 116,80,80,80,80,116, insgesamt exakt 552. Er prüft die tatsächlichen Schnitte einschließlich aller pol-Werte, nicht nur deren Anzahl.

Die Berechtigung der polynomialen Schnittnormierung selbst ist der in R3h §4 hergeleitete Eingang; hier wird sie korrekt für zwei unabhängige w-Richtungen ausgeführt.

## 2. Gemeinsamer Rohquotient bei u=1 (hergeleitet)

Schreibweise: b=(ρ₀,ρ₁), a=(a₀,a₁), E(a,b)=(a₀⊗ρ₀, a₀⊗ρ₁+a₁⊗ρ₀, a₁⊗ρ₁). Für x=p⊗η ist τ(p,x) das reine Zielprodukt (Summe der zwei passenden Halbprodukte). E(τ)=0. Wie im Nr.-19-Bericht erhält man für jede Paarfarbe einen zusätzlichen Produkterzeuger modulo τ:

| c | a | b |
|---|---|---|
| 0 | (p,0) | (0,x) |
| 1 | (p,0) | (x,x) |
| 2 | (0,p) | (x,x) |

Es genügt jeweils eine Basis des Farbraums, weil a fest ist und das Produkt linear in b. Für partiell festgelegte echte direkte Farbzerlegungen an gewöhnlichen Punkten J bilde Y_J aus allen 26 reinen τ-Richtungen, den zugehörigen Halbprodukten an J und allen erlaubten Y-Produkten an sämtlichen anderen Punkten. Insbesondere bleiben beide Ausnahmeblöcke (bzw. deren beide Orte) unbeschränkt innerhalb ihrer lokalen Hüllen. Damit Y_wirklich⊆Y_J. **Entscheidend:** E_J=E(Y_J) wird nach jeder Wahl neu aufgebaut, auch wenn nur ein Punkt festgelegt wurde.

Sei σ_J(t)=(E(a_t,b_t) mod E_J, Δξ_t) für Ω. Unter dem gemeinsamen Signaturpreis aus R3h §2.2 haben die Signaturzeilen Rang ≤u=1 und liegen im Ausgabekern mit Träger Ω. Der ganze nichtnullige primitive Frobeniuswert ist hier Δξ=z+z² (Maske 6). Er muss vorkommen. Somit hat die tatsächliche Signaturhülle genau eine Nichtnullklasse s=(e,6). Alle Ω-Terme sind in Klasse 0 oder **derselben** Klasse s. Nichtnullsignaturen mit ξ=0 sind hier unmöglich, und insbesondere braucht man nicht die dritte Klasse einer Ebene wie bei Nr. 19.

Für jede erreichbare s bilde B₀=Y_J+span(P_t:σ_J(t)=0). Für P_t der Klasse s füge ein Paritätsbit 1 an. Das Ziel Z=τ(A⊗X′) trägt Bit 0. Im Quotienten modulo B₀ lautet die notwendige Bedingung, dass alle 45 reduzierten Zielvektoren in der Hülle dieser mit Bit 1 versehenen Produkte liegen. Das Bit stellt exakt die Summe der σ-Klassen gleich null. Eine echte Dekodierung liefert hierfür die Koeffizienten; deshalb schließt ein negativer Test jede Fortsetzung der partiellen Farbwahl aus. Ein positiver Test dagegen ist nur eine Oberraumwahl, keine Faktorliste.

**Nachgerechnet:** Alle 42 Rang-zwei-Linksmodelle a werden verwendet; sämtliche nichtnulligen binären b in jedem lokalen Transporterkern werden enumeriert. Nach Δξ∈{0,6} bleiben 630 Kandidaten. Die Quell- und Zielvektoren werden über F₂ exakt eliminiert, nichts wird numerisch gerundet. Die Optimierung in `Tester` verwirft nach der Quotientenbildung nur Nichtnullsignaturen mit ξ=0 (die in einer Gerade mit ξ≠0 nicht liegen können) und Kandidatengruppen, deren Anzahl unter der Zielquotientendimension liegt.

## 3. Abdeckung und gemeinsame Farbwahl (hergeleitet / nachgerechnet)

Die acht Scherungen η→η+8 f(η) für die drei Bits f auf Labels 0,1,2 sind aus Nr. 19 §3 übernommen. Sie erhalten T, den beweglichen Teil, w, ξ und die Paarfarben. Die besondere Menge S bleibt dabei gleich. Die C++-Rechnung bestätigt für alle 63 linken Typen, alle acht Scherungen und jede lokale Kernbasis die Invarianz des Transporterkerns und des ganzen polynomialen ξ. Der kanonische Schlüssel enthält die **Menge** S, die sieben vollständigen L'_p und die sieben vollständigen lokalen Y-Räume mit allen polynomialen Schnittkorrekturen. Er ist nicht bloß ein Vergleich der Hyperebenennamen. `orbitcheck.py` rekonstruiert die Räume getrennt durch vier Auswertungen in F₁₆ (Polynomgrad ≤3) und prüft jedes konkrete relative Scherungszertifikat. Ergebnis: 552 → 108 Vertreter; 444 übrige Schnitte mit expliziter Scherung zu einem Vertreter.

An jedem Vertreter werden die zwei kleinsten gewöhnlichen Punkte (nach dim L'_p, bei Gleichheit nach p) ausgewählt. Die geordneten Tripel direkter Farbräume werden vollständig aufgezählt: alle Unterräume von F₂^d durch schrittweises Erzeugen, alle Tripel mit trivialen Schnitten und voller Summe. Für d=0,1,2,3,4 erhält man 1,3,21,339,12483 Tripel. Die beiden ausgewählten Punkte haben höchstens Dimension 4; der Fünferraum muss nicht fixiert werden. Erst prüft man jede Zerlegung einzeln bei voller Hülle des anderen Punktes; bleiben auf beiden Seiten positive Wahlen, werden **alle** Kombinationen im selben rohen Quotienten geprüft. Die 25 entscheidenden Vertreter wären mit rein getrennten Einzeltests nicht erledigt. Keine Knotenbegrenzung wurde in der Hauptrechnung erreicht.

| Markierung Wp (Punkte 1,…,7) | Eingabeschnitte | Vertreter | erster Punkt | zweiter Punkt | erst gekoppelt |
|---|---:|---:|---:|---:|---:|
| 1,1,1,1,1,195,1 | 116 | 18 | 9 | 3 | 6 |
| 1,3,1,1,1,65,1 | 80 | 18 | 15 | 0 | 3 |
| 1,3,1,1,1,129,1 | 80 | 18 | 14 | 1 | 3 |
| 1,17,1,1,1,3,1 | 80 | 18 | 15 | 0 | 3 |
| 1,33,1,1,1,3,1 | 80 | 18 | 14 | 0 | 4 |
| 1,51,1,1,1,1,1 | 116 | 18 | 11 | 1 | 6 |
| Summe | 552 | 108 | 78 | 5 | 25 |

**Nachgerechnet:** 715404 Einzelwahlen am ersten Punkt (544 positiv), 325914 am zweiten (1004 positiv); 23088 Knoten im Kopplungsbaum inklusive bereits einzeln geprüfter erster Wahlen. Insgesamt 1063886 tatsächliche Signaturtests, 0 positive gemeinsame Endwahlen, 0 CAP. Die beiden Ausnahmeorte mussten nie näher festgelegt werden. **Nr. 13 fällt relativ zur bisherigen Registerabdeckung.**

## 4. Gegenproben und Reproduzierbarkeit (nachgerechnet)

- `coverage.py` prüft die Abdeckung der sechs Wp-Markierungen zu 552 Hyperebenen-/Polynommarkierungen direkt. Der Prüfer rekonstruiert bei jedem Schnitt den Raum aus den lokalen Gleichungen, nicht aus kopierten Ergebnisspannen.
- `independent.py` verwendet vier Werte in F₁₆ zur Rekonstruktion der lokalen Transporter (statt symbolischer Koeffizientenrechnung), F₂₅₆ zur ξ-Auswertung und eine getrennte Bitelimination; die 21 geordneten Farbzerlegungen von Schnitt 9 am Punkt 2 liefern null positive Wahlen. **Absichtlich verfälscht:** Lässt man E mod E_J weg und benutzt nur ξ, ist die erste Farbwahl positiv. Der Fehler wird erkannt. Die drei kleinen Zerlegungszahlen 3,21,339 werden durch eine andere Aufzählung aller geordneten Basen mit Farbzuordnungen bestätigt.
- `orbitcheck.py` kontrolliert alle 444 relativen Scherungen unabhängig. Eine absichtlich falsche Zuordnung von Schnitt 1 zum Vertreter 117 wird verworfen (verschiedene Ausnahmeortmasken). Kein Scherungszertifikat wird allein wegen gleicher Rangzahlen akzeptiert.

## 5. Optional: Nr. 11 und 17 bei B*=26 (hergeleitet / nachgerechnet)

**Übernommen:** beide liegen im betreffenden Rest ebenfalls auf T=(81,1024,16544), aber B=25<B*=26. Bei Nr. 11: u=1, ε=4, Σ dim Wp=2/3/4 (6/32/70 der 108 Markierungen). Bei Nr. 17: u=2, ε=3, Σ dim Wp=1/2/3 (4/8/4 der 16 Markierungen). Es ist deshalb **nicht** zulässig, den Ein-Hyperebenen-Schluss von Nr. 13 als Eintrittsbedingung auf alle diese Tafeln zu übertragen.

**Hergeleitet:** Ein absichtlich gelockerter Test ist dennoch möglich. Die wirklichen reinen Blöcke sind unabhängig, daher kann man ihre Farbunterräume an jedem gewöhnlichen Punkt zu einer direkten Farbzerlegung des ganzen L_p ergänzen; auch wird der gesamte potentielle reine Spann vom Rang 26 in den Y-Oberraum aufgenommen. Diese Ergänzung ist eine Oberraumvergrößerung, keine Behauptung, dass eine tatsächliche 25er-Hülle 26 Dimensionen hat. Außer den Punkten mit Wp≠0 können höchstens s=ε−Σ dim Wp weitere Punkte außergewöhnliche Blöcke tragen: jeder bereits erfasste unabhängige w-Wert braucht mindestens einen eigenen außergewöhnlichen Block. Man muss also alle Zusatzmengen der Größe min(s, Zahl der unmarkierten Punkte) zulassen, denn sie decken auch jede kleinere Menge ab. Für jeden solchen Support werden zwei kleinste gewöhnliche Punkte bis Dimension 4 gewählt (wenn nur einer bzw. keiner vorhanden ist, entsprechend weniger), und die gemeinsame E/ξ-Bedingung geprüft. Nr. 17 verwendet Signaturhüllen bis Dimension 2 wie Nr. 19 (§2 dort); Nr. 11 die Gerade dieses Berichts. Ein einziger positiver gelockerter Support behält eine Markierung; eine erschöpfte negative Prüfung sämtlicher Supports wäre ein Ausschluss. Eine Suchgrenze ist ausdrücklich kein Ausschluss.

**Nachgerechnet:** Der gemeinsame Pilot `pilot.cpp` (höchstens 3001 tatsächliche Tests je Markierung; zuerst kurzer Wahlpräfix, danach vollständige Aufzählung bis zur Grenze) ergibt:

| Nr. | Markierungen | ausgeschlossen | positive gelockerte gemeinsame Wahl | Suchgrenze, offen |
|---|---:|---:|---:|---:|
| 11 | 108 | 0 | 30 | 78 |
| 17 | 16 | 0 | 0 | 16 |

Die 30 positiven Zweipunktwahlen sind im Referenzregister mit Zusatzmasken, Punkten und Index der Farbzerlegung angegeben. Die übrigen Einträge sind **nicht entschieden**, insbesondere ist bei Nr. 17 kein negatives Gesamtergebnis abgeleitet. Die ursprünglichen 124 Markierungen bleiben sämtlich im Rest. Dieser optionale Pilot hat im Unterschied zum Hauptlauf eine bewusste Suchgrenze.

**Hergeleitet (genaue Hängestelle):** 25 unabhängige reine Richtungen im 26-dimensionalen Potentialspann verlangen gegenüber Σ dim L_p=27 zwei fehlende lokale Dimensionen, nicht eine. Sie können beide an einem Punkt oder an zwei Punkten liegen. Mindestens ein lokaler Teilraum muss I ausschließen, sonst bleibt die Fano-Summenrelation. Das nächste engere Register muss diese beiden fehlenden Richtungen gleichzeitig mit den möglichen zusätzlichen Ausnahmeorten festhalten; bei Σ dim Wp=ε sind beide Fehlstellen funktional an dieselben polynomialen w-Repräsentanten zu binden, bei kleinerem rank Wp sind weitere reine Ausnahmeblöcke oder abhängige w-Werte möglich. Diesen zusätzlichen Rangverlust hat der gelockerte Pilot nicht festgehalten. Insbesondere darf man Nr. 11/17 nicht aus den 552 ausgeschlossenen Schnitten von Nr. 13 streichen. Kein anderes B*-Register bearbeitet.

## 6. Lieferung (nachgerechnet)

ZIP enthält nur Zahlenregister, eigene Programme, Referenzen, Prüfsummen und POSIX-run.sh; keine fremden Berichte und keine CLAUDE.md. `run.sh` prüft die Eingangs-SHA256, erzeugt beide Programme (C++17), führt Hauptlauf/optionalen Pilot sowie die unabhängigen Python-Prüfer aus und vergleicht sämtliche Referenzdateien byteweise. Die Hauptrechnung ist erschöpfend, die optionalen CAP-Zeilen bleiben offen. Kein Repo geändert. Voller erneuter Prüferlauf: 180,115 s (3 min 0 s) mit CPU-Affinität auf zwei Kernen und PYTHONSAFEPATH=1; Rückgabecode 0, sämtliche Referenzvergleiche identisch.
