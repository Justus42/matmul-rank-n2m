Außerhalb der Stufen, ungeprüft, kein Status.

# Moonshot B64 – direkte binäre Rangoptimierung

**Ergebnis: kein 64er. Kleinster tatsächlich erreichter Rang: 65.** Die Suche wurde ohne Rangtypen- oder Pappus-Beschränkung auf den 63 gruppierten Matrizen durchgeführt. 32.638.236 konkrete Rang-eins-Kandidaten wurden in fünf reproduzierbaren Hauptläufen bewertet. Darüber hinaus gibt es einen vollständigen lokalen Test für beliebige XOR-Nullträger desselben Rang-eins-Updates sowie neue rangmetrische Barrieren für ganze Matrixupdates. Die erhaltenen 65er und ausgewählte erhöhte Zwischenzeugen sind vollständig über F₂ nachgerechnet. Kein Ausschluss von Rang 64.

## 1. Lesestand

Repository `Justus42/matmul-rank-n2m`, ausschließlich lesend, [Commit ba0038d54d90ba070da2875aad9db7e86b252129](https://github.com/Justus42/matmul-rank-n2m/commit/ba0038d54d90ba070da2875aad9db7e86b252129).

Unter `erkundung/steigung-fuenf/pappus/`:

| Datei | Blob-SHA |
|---|---|
| `chatgpt-g2-klein-f2t.md` | `a5f09d4b61535375024bfc9ecdd696824f6e7769` |
| `antigravity-fano-sat/LIESMICH.md` | `9fc998b9cc939a89f051fac3a0c887e337c56044` |
| `begleitchat-lesenotiz-fable-dichte-bloecke.md`, §§14–17 | `3c5f82e48df3efb5402d16127c78f1121a66aeac` |
| `3x2x13-r64-gf4-new.json` | `dc2619c9d6606d01fbc291918fbecff3bfa404a5` |
| zusätzlich `3x2x16-r79-gf2.json` | `3dbe585a80a448dc1689a49288b8f0ce3579bd9a` |

`erkundung/steigung-150-31/lean/paket-pappus/PappusHopcroftKerr.lean`, Blob `3a7f6a004be43192a303502b5d4c6044dc3bc948`.

Die F₂(t)-Konstruktion hat Nenner-kgV t²(t+1)²; sie kann nicht unmittelbar nach F₂ spezialisiert werden. Die GF(4)-JSON wurde vollständig geparst (64 Produkte, 22 davon mit bereits binären linken Formen); sie wurde nicht als binäre Positivkontrolle verwendet und in diesem Lauf nicht erneut über GF(4) Brent-geprüft. Die SAT-Modelle aus #1015 und die Sätze K/L wurden nicht als Suchfilter verwendet. Die §§14–17 betreffen Klassenbeschränkungen, die für diesen Auftrag gerade entfallen.

## 2. Positivkontrolle und exakte Gruppierung

**Gerechnet.** `init.py` dekodiert die drei Listen hk3, hk4, hk5 aus Lean (Basis 5, Ziffern 0,1,2,3,4 als 0,1,2,−2,−1, anschließend mod 2). Die Koeffizienten sind zeilenweise angeordnet. Durch spaltenweise direkte Summe erhält man drei 65er bei Breiten 3+5+5, 4+4+5 und 3+3+3+4. Alle wurden gegen sämtliche 156 Matrixeinheitenpaare geprüft. Weitere 57 Ausgangsverfahren entstehen durch unabhängige GL(3,2)- und GL(2,2)-Basiswechsel je Block. Alle 60 Eingangsverfahren haben gruppierte Rangsumme 65.

Für a=1,...,63 (Bitmaske der sechs Koeffizienten der linken Form) speichert die Suche M_a als 26 Zeilen mit je 39 Bits. Die Tensorbedingungen sind genau die sechs linearen Matrixgleichungen des Auftrags. Zeilenelimination über F₂ ergibt M_a=U_a V_a mit U_a vollen Spaltenrang und V_a vollen Zeilenrang. Die Spalten von U_a und Zeilen von V_a liefern genau rank(M_a) Produkte. Damit ist die Gruppierung exakt, keine Relaxation. Alle 651 Tripel {a,b,a⊕b} sind zulässig; ein gemeinsames Update auf einem Labelträger mit XOR-Summe null ebenfalls. Tripelrelationen erzeugen sogar den gesamten linearen Kern: jede Nichtbasis-Form lässt sich über solche Relationen rekursiv in Einheitsformen zerlegen. Die verwendeten Move-Arten beschränken somit die lokale Suche, nicht prinzipiell die erreichbare affine Lösungsmenge.

### Schnelle Rangänderung

**Hergeleitet und implementiert.** Für M=UV mit vollem Rang r, X=u vᵀ und u,v≠0:

- Sind u∉col(M) und v∉row(M), wächst der Rang um eins.
- Gehört genau einer der beiden Vektoren zum zugehörigen Raum, bleibt der Rang unverändert.
- Sind u=Uα und vᵀ=βᵀV, ist die Rangänderung −1 genau dann, wenn βᵀα=1; andernfalls 0. Das folgt aus rank(I+αβᵀ).

Der Code speichert beide Räume mit Koordinaten und berechnet die Änderung durch Bit-XOR und Parität. Akzeptierte Einzelupdates werden zusätzlich durch neue Elimination kontrolliert. Für jede vorgeschlagene Änderung bleiben die sechs Tensoridentitäten invariant. Die fertigen Zeugen werden unabhängig geprüft (§7).

## 3. Suchläufe

**Gerechnet.** Deterministische Zufallsquelle `mt19937_64(641326)`. Untersucht wurden Schnittmengen der Zeilen-/Spaltenräume, zufällige Linearkombinationen darin, Kombinationen aus verschiedenen Gruppenräumen, zufällige volle Vektoren, alle 651 Tripel im exakten Abstiegsfilter, Viererträger mit XOR null, gekoppelte Zweierschritte (u.a. gemeinsames Tripel oder gemeinsames Label), Plateau- und kontrollierte Aufwärtsbewegungen. Im fünften Lauf werden jeweils drei bis fünf korrelierte Schritte mit gemeinsamem oder überlappendem Träger als Einheit bewertet. Zwischenzeitliche Erhöhungen sind zugelassen; Zustände werden periodisch auf unterschiedliche Seeds zurückgesetzt. Keine Einschränkung auf 𝔐, keine SAT-Klauseln, keine Fano-/Pappus-Filter.

| Lauf | Iterationen (Soll) | konkret bewertete Rang-eins-Kandidaten | Viererträger darin | Rangminimum |
|---|---:|---:|---:|---:|
| 1: drei HK-Seeds | 20.000 | 73.856 | 5.594 | 65 |
| 2: 60 HK-Seeds | 1.000.000 | 4.335.889 | 288.011 | 65 |
| 3: 30 F₂-79er-Restriktionen | 2.000.000 | 9.000.788 | 595.686 | 65 |
| 4: acht Projektions-65er | 2.000.000 | 8.902.348 | 589.067 | 65 |
| 5: korrelierte 3–5er-Ketten | 1.000.000 | 10.325.355 | 479.806 | 65 |
| **Summe** | **6.020.000** | **32.638.236** | **1.958.164** | **65** |

Die Zahl `tested` zählt konkrete nichtnullige u,v mit berechneter Rangänderung, nicht bloße Ziehungen. Viererträger und Kandidaten der gekoppelten Ketten sind darin enthalten und nicht zusätzlich zu addieren. Wiederholungen sind enthalten; es handelt sich nicht um 32 Millionen verschiedene Matrizen. Die ersten vier Läufe haben zusammen 959.676 vollständige gekoppelte Zweierkandidaten (229.062 angenommen), 107.557 akzeptierte Einzelupdates, darunter 58.263 Plateauschritte und 39.856 Aufwärtsschritte. Der fünfte Lauf hat 792.064 vollständig gebaute Ketten (284.697 der Länge 3, 264.162 der Länge 4, 243.205 der Länge 5); 65.083 angenommen, davon 49.087 netto neutral und 14.442 netto aufwärts. Die Zähler beziehen sich auf die dokumentierten, reproduzierbaren Läufe, nicht auf zusätzliche Wiederholungen beim Verpacken.

Die tatsächliche Abweichung von der alten Typbeschränkung ist an den JSON-Zeugen sichtbar: der 69er aus dem HK-Lauf hat 5 Produkte des Typs (1,2) und 2 des Typs (2,1); der 73er aus dem Fano-Lauf hat 9 bzw. 4. Der 67er aus dem Mehrfachlauf hat je 2. Die Suche hat diese Typen also tatsächlich betreten, nicht nur formal erlaubt. Die ausgegebenen besten 65er haben wieder nur (1,1) und (2,2), allerdings nicht notwendigerweise dieselben Anzahlen. Eine Pappus-Klassenzugehörigkeit oder -Nichtzugehörigkeit der besten Zeugen wurde nicht klassifiziert.

## 4. Exakter Test des Rang-eins-Tripelabstiegs

**Hergeleitet.** Eine Verbesserung an einem Tripel erfordert entweder zwei Rangabfälle (dann ist selbst ein Anstieg an der dritten Matrix unschädlich) oder einen Abfall bei nicht steigenden übrigen Rängen.

Für einen Abfall an a müssen u∈col(M_a), v∈row(M_a) liegen. Für jedes der beiden anderen Labels b,c genügt für Nichtanstieg, dass u im Spaltenraum oder v im Zeilenraum liegt; diese Bedingung ist auch notwendig. Die vier Zuordnungen werden als Schnitt-Unterräume gebildet. Die Bilinearform βᵀα ist auf dem Schnittprodukt nicht identisch null genau dann, wenn ein Paar von Basisvektoren den Wert 1 hat. Somit entscheidet eine endliche Basisprüfung den ersten Fall ohne Vollenumeration aller u,v.

Für zwei Abfälle werden gemeinsame Zeilen- und Spaltenräume gebildet. Auf dem Spaltenraumschnitt müssen die zwei linearen Abbildungen in den Dual des Zeilenraumschnitts beide nichtnull sein. Falls das möglich ist, genügt ein Basisvektor oder die Summe zweier Basisvektoren als u: entweder wirkt ein Basisvektor auf beide Abbildungen nichttrivial, oder je ein Basisvektor wirkt nur auf eine und ihre Summe wirkt auf beide. Für dieses u sind die beiden nichttrivialen linearen Funktionale auf v simultan auf 1 setzbar (gleich oder unabhängig über F₂). Damit ist auch dieser Test vollständig.

**Gerechnet.** Insgesamt 92.051 Aufrufe des exakten Abstiegsfilters; 55.696 davon fanden einen strikt rangsenkenden Move (vornehmlich Rückkehr aus erhöhten Zuständen); die restlichen 36.355 Aufrufe endeten ohne unmittelbaren Abstieg. 273.319.224 Schnitt-/Bedingungssysteme wurden untersucht, mit 60.829 Basis-Paarprüfungen. Diese Zahlen sind keine zusätzlichen vollständigen konkreten Updates: zahlreiche Schnitte sind leer. Kein Durchgang kam unter 65.

## 5. Zusätzliche Startpunkte aus dem binären 79er

**Gerechnet.** Das vorhandene 79er-Verfahren der Breite 16 wurde aus dem Repository in Bittripeln übernommen und gegen seine Matrixeinheiten geprüft. Die 560 Koordinatenrestriktionen auf 13 Spalten liefern folgende gruppierte Rangsumme:

| Rang | Anzahl |
|---:|---:|
| 66 | 1 |
| 67 | 3 |
| 68 | 6 |
| 69 | 40 |
| 70 | 51 |
| 71 | 56 |
| 72 | 225 |
| 73 | 178 |

Der eindeutige 66er behält die Spalten (0,2,5,6,7,8,9,10,11,12,13,14,15), nullbasierte Indizes. Die 30 besten Restriktionen sind Seeds des dritten Hauptlaufs.

**Hergeleitet.** Allgemeiner darf bei Breite m eine Gerade ⟨d⟩ im Spaltenindexraum ausgequotientiert und die Eingabe auf einen komplementären Hyperraum ker(f) beschränkt werden, sofern f(d)=1. In einer Basis von ker(f) sind die beiden Schritte kompatibel, denn die Quotientenabbildung P und die Einbettung Q erfüllen PQ=I. Damit bleibt die Matrixmultiplikationsidentität für Breite m−1 erhalten. Die B-Koeffizienten werden mit Qᵀ, die C-Koeffizienten mit P transformiert. Das erlaubt neue Startpunkte, ohne in der ursprünglichen Geometrie zu suchen.

**Gerechnet.** `projection.py` bewertet 4.500 solche Projektionen im Beam der Breite 8. Acht explizite 65er entstehen über Breiten 16→15→14→13 mit Rängen 79→75→70→65. Für den ersten Zeugen ist der Pfad der Bitmasken (f,d): (128,6272), (768,2560), (1152,384). Die Masken beziehen sich jeweils auf die aktuelle Indexbasis. Alle acht 65er wurden unabhängig Brent-geprüft. Sie haben in der ausgegebenen Rangfaktorisierung 50 (1,1)- und 15 (2,2)-Produkte, im Unterschied zur HK-Kontrolle mit 52 und 13. Sie sind neue Startpunkte dieses Laufs; eine Nichtäquivalenz zu allen HK-Verfahren wird nicht behauptet.

Ein zusätzlicher breiter Beam (`projection_wide.py`, Breite 64) bewertet 3.178 weitere Kandidaten, mit Vorfilter über die Summe der einseitigen Rangverluste. Kein 64er; die Schlussstufe war speziell auf mögliche Verbesserung auf 64 gefiltert und lieferte nur drei 66er. Dies ist keine vollständige Aufzählung aller komplementären Projektionen (Beam-Abbruch und Beschränkung auf positive einseitige Verluste).

## 6. Konkrete Barriere – stärker als bloße Stichproben

### 6.1 Rangmetrik für beliebige gemeinsame Matrixupdates

**Hergeleitet.** Schreibe r_a=rank(M_a), d_ab=rank(M_a+M_b). Wenn dieselbe beliebige Matrix X an allen Labels einer Menge S addiert wird, bleiben alle d_ab innerhalb von S invariant. Aus der Rangsubadditivität folgt für s=|S|≥2:

    (s−1) Σ_{a∈S} rank(M_a+X) ≥ Σ_{a<b∈S} d_ab.

Für s=3 ist die Untergrenze damit ceil((d_ab+d_bc+d_ac)/2). Für vier Labels kann außerdem jede der drei Paarpartitionen als Untergrenze benutzt werden.

**Gerechnet.** `diagnose.py` untersucht die 651 Tripel für ausgewählte 65er. Für HK 3+5+5, HK 3+3+3+4 und sämtliche acht Projektions-65er ist die Dreiecksuntergrenze bei jedem Tripel exakt gleich der gegenwärtigen Rangsumme. Beim alternativen HK 4+4+5 sind 649 Tripel scharf und zwei haben Lücke 1. Damit sind an den zuerst genannten Zeugen *beliebige* Ein-Tripel-Änderungen ausgeschlossen, nicht nur Rang-eins-Updates.

**Noch stärker:** `pair_diagnose.py` berechnet sämtliche 1.953 Paar-Ränge. Bei HK 3+5+5, Projektionszeuge 0 und dem gespeicherten Projektions-Walk-Zeugen 27 gilt für alle Paare d_ab=r_a+r_b. Daher gilt die obige Schranke mit Gleichheit bei X=0 für jede Teilmenge S, und kein gemeinsames X beliebigen Rangs kann die Rangsumme auf irgendeinem Träger senken. Für Projektionszeuge 4 und den Fano-Walk-Zeugen 1 gibt es nur ein defizitäres Paar mit Defizit 1; durch Ganzzahligkeit ist auch dort jeder gemeinsame Update-Träger mit mindestens drei Labels blockiert. HK 3+3+3+4 hat zwei disjunkte defizitäre Paare mit Defizit 1; auf einem Träger der Größe ≥3 ist deren Summe stets kleiner als s−1, also gilt dieselbe Folgerung. HK 4+4+5 hat dagegen zwei Defizite von je 2: (5,20) und (10,40).

Dies ist eine lokale mathematische Erklärung für die beobachtete Robustheit der 65er, unabhängig von Pappus-Theorie. Sie schließt nicht aus, dass ein Verfahren zuerst auf dem Plateau oder über höhere Ränge in einen anderen Zustand übergeht.

### 6.2 Zwei beliebige Matrixupdates auf überlappenden Tripeln

**Hergeleitet.** Bei Tripeln {s,a,b} und {s,c,d} mit gemeinsamem Label s erhalten a,b die Matrix X, c,d die Matrix Y, und s die Matrix X+Y. Die Matrizen M_a+M_b, M_c+M_d und M_s+M_i+M_j für i∈{a,b}, j∈{c,d} bleiben invariant. Setze p=rank(M_a+M_b), q=rank(M_c+M_d), z_ij=rank(M_s+M_i+M_j). Gewichtung der Rangsubadditivitäten mit je 1/2 für die beiden Paarsummen und je 1/4 für die vier Dreiersummen ergibt die Untergrenze

    ceil((2p+2q+Σ_ij z_ij)/4).

Stärker ist gegebenenfalls das Maximum der beiden Untergrenzen ceil((p+q+z_ac+z_bd)/2) bzw. ceil((p+q+z_ad+z_bc)/2); jede folgt aus einem anderen gewichteten Überdeckungsmuster der fünf Labels. Die Aussage gilt für X,Y beliebigen Rangs. Disjunkte Tripel können getrennt beurteilt werden; zwei Updates auf demselben Tripel sind ein gemeinsames Update X+Y.

**Gerechnet.** `coupled_diagnose.py`: alle 9.765 Viererträger mit XOR null und alle 29.295 Paare von verschiedenen überlappenden Tripeln pro Zeuge. Ergebnisse (Anzahl nicht scharfer Untergrenzen):

| Zeuge | Viererträger | überlappende Tripelpaare |
|---|---:|---:|
| HK 3+5+5 | 0 | 0 |
| HK 4+4+5 | 0 | 180 (Lücke 1) |
| HK 3+3+3+4 | 0 | 0 |
| Projektion 0 | 0 | 0 |
| Projektion 4 | 0 | 0 |
| Projektions-Walk 27 | 0 | 0 |
| Fano-Walk 1 | 0 | 0 |

Die 180 nicht scharfen Fälle sind keine gefundenen Verbesserungen, nur verbleibende Möglichkeiten dieser Untergrenze. Die mitgelieferten Logs enthalten zusätzlich den Zeugen `fano-witness-0` (ein HK-Seed aus der Startprotokollierung, nicht als Fano-Walk ausgegeben). Die Aussage ist pro Zustand, nicht global.

### 6.3 Vollständiger Test gemeinsamer Rang-eins-Updates auf beliebigen XOR-Nullträgern

**Hergeleitet.** Für festes X=u vᵀ bezeichne N,Z,P die Labels mit Rangänderung −1,0,+1. Setze h=⊕_{a∈N}a. Alle negativen Labels auszuwählen wäre der unbeschränkte Mindestwert −|N|. Wenn h∈span(Z), können Nullkostenlabels den XOR-Syndromwert korrigieren, also ist dieser Mindestwert erreichbar. Andernfalls kostet jede Korrektur wenigstens eins, und eins genügt: toggelt man das Label h selbst, wird das Syndrom null. h kann dann weder null noch in Z sein; es ist entweder ein positives Label (hinzufügen) oder ein negatives Label (entfernen). Somit ist der genaue Minimalwert

    −|N| + 1_{h∉span(Z)}.

Jedes strikt verbessernde X hat mindestens einen negativen Labelrang und gehört also zu col(M_a)⊗row(M_a) für mindestens ein a im Sinne der beiden Rang-eins-Faktoren. Es genügt, für jedes a sämtliche nichtnulligen u,v dieser Räume mit Rangabfall an a zu enumerieren. Das ist vollständig für jeden festen Zustand, unabhängig von der Länge des gemeinsamen Trägers.

**Gerechnet.** `long_support.cpp` testet 73 gespeicherte Zustandsdateien (32 verschiedene gruppierte Matrizenfamilien), 78.504 abfallfähige u,v-Kandidaten einschließlich Wiederholungen. Für alle ist der optimale gemeinsame XOR-Nullträger-Update-Wert ≥0. Kein strikter Rangabstieg. Das ist eine vollständige Aussage über die gemeinsame Rang-eins-Nachbarschaft dieser konkreten Zustände, nicht über alle 65er und nicht über mehrere verschiedene X.

## 7. Zertifikate und unabhängige Verifikation

**Gerechnet.** Alle ausgegebenen Zeugen wurden in das gewohnte JSON-Format mit `format_version`, `id`, `n,k,m`, `rank`, `ring`, `origin`, `products` (u,v,w als Matrizen aus 0/1-Strings) gebracht. `verify_independent.py` importiert weder Suchcode noch Generator noch Rangfaktorisierung. Nach Neueinlesen prüft er jede einzelne Brent-Gleichung durch direkte Skalarschleifen, alle 156 Eingabepaare und 6084 Ausgabekoeffizienten pro Zeuge, und berechnet die gruppierte Rangsumme mit einer zweiten, dichten Eliminationsroutine. In `verify.log` stehen für alle 18 dort geprüften JSON-Dateien null fehlerhafte Paare und null fehlerhafte Brent-Gleichungen; bei allen stimmt die gruppierte Rangsumme mit der Produktzahl überein.

Wichtigste JSON-Dateien:

| Datei | Rang | aktive Gruppen | Zweck |
|---|---:|---:|---|
| `3x2x13-r65-gf2-hk.json` | 65 | 26 | Positivkontrolle |
| `3x2x13-r65-gf2-hk-alt.json` | 65 | 22 | alternative HK-Kontrolle |
| `3x2x13-r65-gf2-projection.json` | 65 | 30 | Projektion 79→65 |
| `3x2x13-r65-gf2-projection-walk.json` | 65 | 30 | Rangoptimierungs-Walk |
| `3x2x13-r65-gf2-fano-walk.json` | 65 | 28 | aus Fano-Restriktionsläufen |
| `3x2x13-r66-gf2-coordinate.json` | 66 | 29 | beste Koordinatenrestriktion |
| `3x2x13-r67-gf2-multi-excursion.json` | 67 | 24 | erhöhte Mehrfachupdate-Kontrolle |

Weitere 69er/73er-Zwischenzeugen und die acht Projektions-65er liegen im Archiv. Es gibt bewusst keine Datei `3x2x13-r64-gf2.json`, da kein Treffer erzielt wurde.

## 8. Reproduktion, Grenzen und Folgerung

Das ZIP enthält alle Skripte, Seed-Bittripel, Zeugen, ausgewählte Checkpoints und Rohlogs. `bash reproduce.sh` im entpackten Verzeichnis reproduziert die dokumentierten Läufe (Python 3 und C++17, keine externen Bibliotheken; GNU time für die Laufprotokolle). Die wesentlichen Zähler stehen in `run-{first,hk,fano,proj,multi}.log`; die unabhängigen Tests in `verify.log`, `diagnose.log`, `pair-diagnose.log`, `coupled-diagnose.log`, `long-support.log`. Die Seed-Wiederholungen, Beam-Breiten, Zufallszahlquelle und Rangobergrenzen sind eigene Entscheidungen. Die Protokollierung eines Zusatzlaufs hat zunächst Projektionszeugen überschrieben; der Namensraum wurde getrennt, der Projektionslauf und der Zusatzlauf mit unveränderten Zählern erneut ausgeführt und die endgültigen Zeugen neu exportiert und verifiziert. Wiederholungsläufe sind nicht in den kumulierten Zählern enthalten. Die Prüfer sind unabhängig vom Suchcode, aber keine externe Gegenlesung durch eine zweite Person oder ein zweites Modell.

**Abbruch:** Die Zwei-Stunden-Grenze wurde nicht ausgeschöpft. Die dokumentierten Hauptläufe benötigen insgesamt rund 72 Sekunden gemessene Prozesswandzeit in dieser Umgebung, zusätzlich Initialisierung, Projektionsläufe, lokale Diagnosen und Wiederholungen. Ein kombinierter Ausführungsaufruf wurde an der technischen Laufzeitgrenze abgebrochen, nachdem der Mehrfachlauf bereits sein vollständiges Ergebnis geschrieben hatte; die restlichen Diagnosen und Verifikationen wurden in einem getrennten Aufruf abgeschlossen. Der Bericht ist daher ein reproduzierbarer Zwischenstand im aktuellen Chat, keine zweistündige erschöpfende Suche. Keine Lean-Arbeit und keine Änderung im Repository.

**Offen:** Die gefundenen Barrieren betreffen gemeinsame X auf einem Träger und zwei unabhängige X auf zwei Tripeln an konkreten Zeugen. Sie sind keine allgemeine Ranguntergrenze. Drei oder mehr verschiedene Matrixupdates wurden nur stochastisch untersucht, und die globale affine Rangminimierung ist ungelöst. Die Zahl der Plateau- und Aufwärtsschritte beweist keine vollständige Exploration der Plateaukomponenten.

**Konkrete nächste Richtung (Skizze):** Auf den paarweise rangadditiven 65ern ist jede einzelne gemeinsame Matrixänderung zu schwach, und an den meisten geprüften Zeugen auch jede zweifache Tripeländerung. Daher gezielt mindestens drei *verschiedene* X,Y,Z auf gekoppelten Trägern konstruieren, statt lediglich mehr Ein-Tripel-Zufallsupdates zu ziehen. Die invariant bleibenden Matrixkombinationen lassen sich aus dem linken Nullraum der Trägerinzidenzmatrix bestimmen. Ihre Ränge liefern über eine gewichtete Überdeckung eine Untergrenze der neuen Rangsumme. Ein sinnvoller nächster Suchfilter wäre, nur Trägerkonfigurationen zuzulassen, deren solche Untergrenze <65 ist. Das ist eine notwendige Bedingung und keine Behauptung, dass ein 64er erreichbar ist. Alternativ ist das gemeinsame Neuoptimieren mehrerer M_a mit voneinander verschiedenen Änderungen in der 57-dimensionalen Label-Relationsstruktur sinnvoll. Kein Einsatz von Satz K/L erforderlich.

**Fazit:** Rang 65 bleibt die beste explizite binäre Konstruktion dieses Auftrags. Die wesentliche neue Information ist die nachgewiesene lokale rangmetrische Blockade selbst bei beliebigem Rang der gemeinsamen Änderungsmatrix; sie ist vom bisherigen Pappus-Klassenargument getrennt.
