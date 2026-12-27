Außerhalb der Stufen, ungeprüft, kein Status.

# Profil 15.10, R3h Nr. 19: gemeinsamer echter Farblift

Dot (ChatGPT), 27.12.2026. Nur gelesen; kein Lean. Fortsetzung von chatgpt-m15-r3h.md, §§2–4 (Lesestand 9064d15b0629782c00cc10bb3cbb9301b9776aef) und seinem ZIP. Eingabe: dessen ref/rest/19-cuts.txt, 272 Zeilen. Das frühere Register ist zum Beginn dieser Fortsetzung noch nicht unter dem Berichtspfad auf main vorhanden; main bei c735d1d9c677f83cb1faffca8636b640f825397b. Verwendet wird daher die letzte ausgelieferte Fassung. Der gesamte Rest außer Nr. 19 bleibt unverändert.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Gemeinsamer Signaturpreis gilt auch nach tatsächlicher Farbauswahl an einzelnen Außenpunkten | hergeleitet | beliebige bereits festgelegte reine Graphpaar-Farbräume |
| 272 Schnitte auf 48 Vertreter reduziert, mit 224 expliziten Scherungszertifikaten | nachgerechnet/hergeleitet | T=(81,1024,16544), Nr. 19 |
| **Alle 272 Schnitte ausgeschlossen; Nr. 19 fällt relativ zur bisherigen Registerabdeckung.** | nachgerechnet | diese 272 Schnitte, unter den Registereingängen |
| Verfälschte Quotientenbedingung liefert positive Wahl; eigene Python-Rechnung für einen kleinen Schnitt | nachgerechnet | Kontrollfälle, §5 |

## 0. Eingänge und Beleggrenze (übernommen)

- chatgpt-m15-r3h.md §§0–4: gemeinsamer linearer Sechserraum, T und Polynommerkmal Δξ, Rohabbildung E, KS-Y, Punktbudget, gesättigte lokale Heber. Die frühere Ausgabedatei 19-cuts.txt enthält genau die 272 markierten Schnitte.
- Repo erkundung/char2-allgemein/chatgpt-m15-theta-drei.md §§3.1,7 und die genannten früheren m15-Berichte; (IH15); Paarzahl-Gegenlesung im Repo, erkundung/moonshots/3213-fanokern/gegenlesung-paarzahl.md §§3.4,4.
- Alle Ausschlüsse beziehen sich auf das übernommene Register. Die frühere Registerabdeckung für m'=14, insbesondere der Projektionspreis (4) von theta-drei, wird hier nicht neu hergeleitet. Wie im R3h-Bericht notiert, muss der Anschluss von Lemma S auf den Verlust reiner Dreierblockrichtungen bei der Gegenlesung eigens geprüft werden. Der neue Farblift selbst findet vollständig im m'=15-Modell statt und verwendet diesen Projektionspreis nicht. Keine Annahme von R₂(15).

## 1. Was am Rest jetzt tatsächlich fest ist

**Übernommen:** m=15, r=74, k_H=14, D=3, u=2, dΩ=2, q=1, ℓ₀=1, B=B*=26, ε=1. Das gemeinsame binäre Bild X′ hat Dimension 15 (also ist die rechte Abbildung in diesem Zweig injektiv). Der einzige verbliebene Relationenraum T⊂F₂¹⁸ ist durch die Bitzeilen 81,1024,16544 gegeben, bei sechs Labels pro Außenkoordinate. Für p∈F₂³\{0} ist L_p={η:p⊗η∈X′}. Das gemeinsame I=∩L_p ist die Gerade ⟨8⟩ in der 6-Bit-Labelkodierung. Die lokalen Dimensionen sind, in Punktreihenfolge 1,…,7,

    (4,3,4,5,4,3,4), Summe 27.

Die sieben Fanoquadrate p² haben nur die Summenrelation. Die 26 unabhängigen reinen Blockrichtungen haben daher genau an einem Punkt pc eine Hyperebene L'_pc<L_pc mit I∩L'_pc=0; an allen anderen Punkten gilt L'_p=L_p. In den Schnitten 19-cuts.txt sind der Punkt pc, die Hyperebene F und die polynomiale Korrektur pol markiert. Der zusätzliche w-Wert tritt an genau einem besonderen Punkt s auf. Aus g=2 und ε=1 ist der einzige nichtreine Block ein gerader Dreier, kein Einzelblock. Es gibt folglich 25 reine Graphpaare.

**Hergeleitet:** An jedem gewöhnlichen Punkt p≠s sind alle reinen Blockrichtungen Graphpaare. Für die drei möglichen inneren Paarfarben entstehen damit Unterräume

    L'_p = L_{p,0} ⊕ L_{p,1} ⊕ L_{p,2}.

Die direkte Summe folgt aus der Unabhängigkeit der reinen Blockrichtungen. Sie ist nicht als eine zusätzliche Punktdirektheitsvermutung eingesetzt. Der besondere Punkt s wird bewusst nicht festgelegt: dort bleiben sämtliche vom früheren lokalen w- und Hyperebenenmodell erlaubten Produkte im Oberraum. Das ganze Verfahren darf durch diese Lockerung nur zusätzliche Modelle behalten.

## 2. Der gemeinsame Rohquotient bei partieller tatsächlicher Farbwahl

**Hergeleitet:** Wir benutzen die alte Konvention ρ=(ρ₀,ρ₁)=BᵀJ₂z und die binäre Auswertung

    E(a,b)=(a₀⊗ρ₀, a₀⊗ρ₁+a₁⊗ρ₀, a₁⊗ρ₁).

Für einen reinen Richtungsvektor x=p⊗η sei τ(p,x) das reine Brent-Ziel (Summe der beiden passenden Produkte). Ein Paar der Farbe c liefert modulo τ genau einen zusätzlichen Produktvektor. Wir wählen:

| Farbe c | a=(a₀,a₁) | b=(ρ₀,ρ₁) | E(a,b) |
|---|---|---|---|
|0|(p,0)|(0,x)|(0,p⊗x,0)|
|1|(p,0)|(x,x)|(p⊗x,p⊗x,0)|
|2|(0,p)|(x,x)|(0,p⊗x,p⊗x)|

Der jeweils andere Produktvektor unterscheidet sich um τ(p,x); die Liste deckt daher die tatsächlichen Graphpaarspannen ab. Für jedes p und jeden Farbteil genügt eine Basis, weil a fest und die Produktabbildung in b linear ist.

Wähle nun an einer Menge J gewöhnlicher Punkte eine tatsächliche direkte Farbzerlegung. Der Y-Oberraum Y_J besteht aus:

1. allen 26 reinen τ-Richtungen (die sämtlich zum wirklichen Produktspann gehören),
2. den hier gewählten halben Graphpaarprodukten an J,
3. sämtlichen erlaubten lokalen Y-Produkten an den übrigen Punkten, einschließlich s.

Damit gilt Y_wirklich⊆Y_J. Der entsprechende Rohoberraum E_J=E(Y_J) ist **neu zu berechnen**. Es wäre nicht ausreichend, nur die Zielspanne zu verkleinern und das alte E_Y^max mit Rang 80 beizubehalten.

**Hergeleitet (KS-Farbe):** Für jede Ω-Stelle bilde

    σ_J(t)=(E(a_t,b_t) mod E_J, Δξ_t).

Die Koeffizientenzeilen gehören zum gemeinsamen binären Ausgabekern U_r und verschwinden auf Y. Deshalb ist ihr gemeinsamer Rang ≤u=2. Das vollständige polynomiale Merkmal Δξ ist in diesem Rest 0 oder v+v² (Bitmaske 6); die Nichtnullrichtung muss auf einer tatsächlich verwendeten Ω-Stelle vorkommen. Eine gültige Brent-Dekodierung verwendet nur Ω-Kombinationen mit σ-Summe null.

Die Konsequenz: bei jeder partiellen Farbwahl muss Z=τ(A⊗X′) im σ-null-Span der erlaubten Ω-Produkte zusammen mit Y_J liegen. Wenn das nicht möglich ist, ist **jede Fortsetzung derselben Farbwahl** unmöglich. Die Signaturen werden also nicht unabhängig von der Wahl der drei direkten Farbräume gewählt. Dies ist der übertragbare H4-Mechanismus, hier ohne die dortigen zusätzlichen Schlüssel- und Slotregister.

### Vollständigkeit des endlichen Tests (hergeleitet)

Für jedes der 42 binären Rang-zwei-Linksmodelle a laufen sämtliche b≠0 im lokalen Transporterkern durch. Für den festen T-Rest haben die lokalen Dimensionen Häufigkeiten 12×3, 24×4, 6×5; nach dem Polynommerkmal bleiben insgesamt 630 rohe (a,b)-Kandidaten (mehrere b pro a sind ausdrücklich zulässig).

Die Signatur-Nullprodukte werden sämtlich in den Grundspann aufgenommen. Für jede erreichbare Nichtnullsignatur s speichert man die ganze Produktspanne mit einem gemeinsamen Paritätsbit. Eine tatsächliche Signaturhülle hat Dimension eins oder zwei und enthält mindestens eine Nichtnull-ξ-Signatur. Sie besitzt eine Basis aus tatsächlich auftretenden Signaturen. Deshalb reicht die Aufzählung aller s mit Nichtnull-ξ und aller zweiten erreichbaren t≠s; die dritte Klasse ist s+t. Für eine Hülle mit Basis s,t werden die Paritätsbits als 01,10,11 markiert. Die Zielvektoren tragen 00. Zugehörigkeit zum erweiterten Spann entspricht genau der geforderten Σσ=0-Bedingung. Die paritätsbehafteten Gruppenbasen und der Quotient nach dem sigmafreien Grundspann sparen Rechnung, verkleinern aber nicht die erlaubte Produktspanne.

Es handelt sich um einen notwendigen Oberraumtest. Ein positiver Test wäre keine Faktorliste.

## 3. Acht erlaubte Scherungen; keine unkontrollierte Bahnenbildung

**Hergeleitet:** Sei f eine 3-Bit-Linearform auf den drei konstanten Labels 0,1,2. Wir ändern jede 6-Bit-Labelkoordinate durch

    η ↦ η + 8·f(η).

Das ist eine involutive binäre Scherung, da f(8)=0. Die drei T-Zeilen haben in jedem 6-Bit-Block an Label 3 den Koeffizienten null; somit bleibt der gesamte Raum X′ erhalten. Auf den vier konstanten Transportern ist dies eine Basisänderung; die beiden beweglichen Labels 4,5 und ihr Büschel bleiben unverändert. w ist deshalb invariant. Auch die primitive ξ-Relation hat in Label 3 überall Koeffizient null. Somit bleibt Δξ invariant; die drei inneren Farben und der besondere Außenpunkt ändern sich nicht. Die Scherung ist auf den rechten Faktoren und allen Produkt- und Zielräumen ein Isomorphismus.

**Nachgerechnet:** Zusätzlich prüft symcut.cpp bei allen 63 linken Typen, allen acht Scherungen und jeder lokalen Kernbasis, dass der transformierte Rechtsvektor wieder im lokalen Kern liegt und ξ unverändert ist. Zur Bahnenbildung werden nicht bloß die Hyperebenennamen verglichen: für alle sieben Punkte enthält der kanonische Schlüssel die vollständigen transformierten L'_p und vollständigen lokalen Y-Rechtsräume, einschließlich der polynomialen Korrektur am besonderen Punkt. Der lexikographisch kleinste kanonische Schlüssel über die acht Scherungen ist das Normalmodell.

Aus 272 Eingabezeilen ergeben sich 48 Vertreter. Jede der 224 übrigen Zeilen erhält einen konkreten Vertreter und den Scherungsindex. orbitcheck.py rekonstruiert die lokalen Räume separat über Auswertungen in F16, prüft die tatsächliche relative Scherung gegen die sieben Räume und die sieben Labelräume; alle 224 Zertifikate stimmen. Damit ist die Abdeckung vollständig, ohne eine Fano-Punktpermutation oder weitere bewegliche Koordinatensymmetrie vorauszusetzen.

## 4. Zweipunkt-Farblift (nachgerechnet)

Die gewöhnlichen Punkte werden nach ihrer Labeldimension geordnet (bei Gleichheit in Punktreihenfolge). Für jeden Vertreter werden nur die zwei kleinsten gewöhnlichen Punkte ausgewählt. An jedem werden die drei direkt summierenden Unterräume vollständig erzeugt. Für Dimension d kann man alle Unterräume durch sukzessives Hinzunehmen der Nichtnullvektoren erzeugen; dann durchläuft man alle geordneten Tripel mit trivialen Schnitten und Dimensionssumme d. Bei d=1,2,3,4 sind das 3,21,339,12483 geordnete direkte Zerlegungen (die Nullräume sind erlaubt). Python kontrolliert die ersten drei Zahlen durch eine getrennte Basen- und Farbzuordnungsaufzählung.

Zuerst wird jeder der beiden Punkte separat geprüft, wobei der andere noch seine volle Y-Hülle hat. Ist die Liste an einem Punkt leer, fällt der Vertreter. Andernfalls werden die beiden positiven Zerlegungslisten im selben gemeinsamen Rohquotienten kombiniert. Eine Paarwahl wird nicht aus getrennten positiven Einzeltests abgeleitet. Dieser Schritt bindet genau dasselbe Ω-Signaturmodell an beide tatsächlichen Farbwahlen.

| Stufe | Anzahl |
|---|---:|
| Symmetrievertreter | 48 |
| Schon erster gewöhnlicher Punkt ohne Wahl | 20 |
| Erster Punkt positiv, zweiter einzeln ohne Wahl | 18 |
| Beide Punkte einzeln positiv, aber gemeinsame Wahl unmöglich | 10 |
| Verbleibende Vertreter | 0 |
| Aufzählungen erster Punkt | 13 728 |
| Aufzählungen zweiter Punkt | 252 372 |
| Positive Einzelwahlen an den beiden Punkten | 136 / 264 |
| Kopplungsbaum, besuchte Knoten (einschließlich bereits geprüfter erster Wahlen) | 1 096 |
| Tatsächliche gemeinsame Signaturtests insgesamt | 267 156 |
| Suchgrenze/CAP | 0 |

**Ergebnis:** 272 → 48 → 0. Für die zehn entscheidenden Vertreter wäre ein getrenntes Kriterium an den beiden Punkten unzureichend. Erst die Wahl im gemeinsamen Rohquotienten schließt sie aus. Der besondere Dreierpunkt wurde während der ganzen Rechnung nicht genauer festgelegt. Damit ist sogar die Lockerung sämtlicher seiner möglichen Faktoren unvereinbar mit Brent. Die vollständige Eingabe- und Vertretersammlung steht im ZIP; es sind keine weiteren Markierungen zurückbehalten.

Die früheren 25 Graphpaar-Blöcke dienen hier nicht als Rekonstruktion einer vermeintlichen Faktorliste; der Ausschluss entsteht bereits aus der gemeinsamen notwendigen Bedingung. Die Markierungen sind relativ zu den Eingängen §0 ausgeschöpft. Die nächste naheliegende Übertragung ist Nr. 13 (zwei außergewöhnliche Blöcke), auf dessen sechs Punktmarkierungen und 552 Schnitte derselbe partielle Farblift angewandt werden kann. Das ist noch nicht bearbeitet.

## 5. Prüfer und Gegenproben

**Nachgerechnet:** symcut.cpp ist der Hauptprüfer. independent.py berechnet seine lokalen Gleichungen erneut durch vier Auswertungen (Grad ≤3) in F16; das primitive ξ wird in F256 ausgewertet und anhand seiner exakten Polynomgradgrenze als 0 oder 1 erkannt (Δξ=0 oder Δ). Gruppen und Zielspannen werden darin mit Python-Ganzzahlen geprüft. Der kleine Schnitt Nr. 9 mit Dimension zwei liefert 21 direkte Farbzerlegungen und null positive gemeinsame Wahl. **Absichtlich falscher Test:** ignoriert man im selben Schnitt die Quotientenkomponente der Signatur und behält nur ξ, ist bereits die erste direkte Farbzerlegung positiv. Die geforderte Kopplung wird also tatsächlich gebraucht. Zweite Kontrolle: die Unterraumzerlegungszahlen 3,21,339 werden unabhängig durch Enumeration der geordneten Basen und Farbzuordnungen bestätigt. Zusätzlich bestätigen die 224 expliziten Scherungszertifikate die Registerabdeckung.

Prüfprogramme, Eingaberegister und Referenzausgaben im ZIP. POSIX-run.sh; keine Netzverbindung erforderlich. Voller erneuter Lauf mit gesetztem PYTHONSAFEPATH und CPU-Affinität auf zwei Kerne: 274 s = 4 min 34 s, Rückgabecode 0. Alle Referenzvergleiche identisch. Protokoll ref/full-run.txt.

**Beleggrenze:** Kein Schluss außerhalb von Nr.19 und dem übernommenen R3h-Register; keine Faktorliste und keine Formalisierung. Insbesondere bleibt dessen m'=14-Abdeckung separat gegenzulesen. 
