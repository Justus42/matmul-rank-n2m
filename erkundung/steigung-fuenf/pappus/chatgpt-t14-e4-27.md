Außerhalb der Stufen, ungeprüft, kein Status.

# T14 — Vier Gewichte, 27 Terme, außerhalb gesättigter Neun-Geraden-Netze

**gerechnet (Programm)** — Kein Treffer. Vier Suchläufe mit zusammen 62.000 Ziehungen über GF(11) und GF(13) sind abgeschlossen. 15.923 Ziehungen erreichten nach geometrischen und algebraischen Strukturfiltern (einschließlich J=0, B1, F5, Paarunabhängigkeit, tatsächlichem e=4 und zweidimensionalen rechten Termräumen) die Abstandsprüfung. 4.135 scheiterten dort; alle übrigen 11.788 scheiterten an der Mehrfachtripel-Bedingung. Es gibt keinen Überlebenden aller Vorfilter. Daher ist die Verteilung von x leer und wurde **kein x eines verworfenen Kandidaten berechnet**. Die beiden gelieferten JSON-Dateien sind Ausschlusszeugen, keine Überlebenden und keine Multiplikationsverfahren.

**hergeleitet (Prosa)** — Zusätzlich wurde eine konkrete Teilfamilie vollständig ausgeschlossen: bei exakt den lokalen Gewichtsunterräumen und den 15 gefärbten Tripeln des alten gekoppelten 27ers bleiben nach elementaren Kapazitäts-, Grad- und notwendigen Abstandsbedingungen genau 22 mögliche Multiplizitätsprofile. 20 verletzen F5, die letzten zwei eine Paar-Rangkapazität. Keine Wahl der Gewichtsbasen kann diese Profile retten. Damit ist eine weitere reine Wiederbelegung dieses alten Unterraumsystems aussichtslos. Ein allgemeiner Ausschluss von (e,ℓ)=(4,27) folgt nicht.

## 1. Lesestand, Ziel, Umfang

**hergeleitet (Prosa)** — Nur lesender Zugriff auf [Justus42/matmul-rank-n2m, Commit 481edffbb8ed19917ba32677b40722d2f650d56e](https://github.com/Justus42/matmul-rank-n2m/commit/481edffbb8ed19917ba32677b40722d2f650d56e). Gelesen unter `erkundung/steigung-fuenf/pappus/`:

| Datei | Blob-SHA | Verwendeter Inhalt |
|---|---|---|
| `chatgpt-gks27-hyperplane.md` | `78adf88bb9360743275d500ee65b9bf91726ca2e` | GKS, gemeinsames J, Normalenrelationsmatrix, frühere Suchmethode |
| `claude/fable-schranke-14.md` | `19ce7c58a3ee5f5d575934082b0a1895f6bb0e66` | §5, notwendige Bedingungen 1–5, Bezug zu Satz K |
| `chatgpt-gegenlesung-satz-k-l.md` | `4518a6a64df4a6c07f8ea4e86c894feea72ac014` | Reparaturen von Satz K, V3 und der Additivität |
| `begleitchat-lesenotiz-fable-dichte-bloecke.md` | `f4bc722baf72361055eeda3332b37987da6e8553` | §§13–16, T6/T13, Einordnung der Filter |
| `chatgpt-g2-e4-coupled-11-27.json` | `53ca57b60c748806e733ed397aaebbf5d313598c` | Geometrische Ausgangsvorlage und feste Unterraumfamilie in §5 |

Die vorherigen Python-/C++-Rangroutinen aus `chatgpt-gks27-skripte-und-kerne.zip` wurden lokal wiederverwendet und für T14 ergänzt. Die Quelldatei `seed.json` enthält die Daten des genannten alten gekoppelten Zeugen. Es wurde außerdem der GF(11)-133er (Blob `4fad51e550074a0b795534f335c25ed88693730e`) zur Orientierung ausgelesen; seine Gewichtsmatrix wurde rekonstruiert, aber diese Rekonstruktion ist keine Suchfamilie der gezählten Läufe und kein neuer Treffer.

**hergeleitet (Prosa)** — Zielparameter ausschließlich e=4, ℓ=27, D=33, D̃=66, Rang N=29, m=25, σ_f=0. In einem gesuchten Block wäre dim W=48 und dim U=75, also x=0, und die Ergänzung hätte 123 Produkte. Kein Lift, kein Lean, keine Suche nach einem anderen Zielparameter. Die skalaren Motive in §3 sind ausschließlich Baupläne für Vier-Gewichts-Kandidaten; für sie wurde kein x berechnet.

**offen** — Die Höchstgrenze von zwei Stunden wurde nicht ausgeschöpft. Gewählt wurden vier endliche Ziehungsbudgets (30.000, 10.000, 10.000, 12.000) und eine kleine vollständige Profilaufzählung. Die vier Hauptläufe benötigten gemessen zusammen rund 112 Sekunden Rechen-/Laufzeit auf dem verfügbaren Rechner, zuzüglich Quellarbeit, Kompilierung, Diagnose und der kleinen Aufzählungen. Dies ist ein Zwischenstand innerhalb der zulässigen Höchstzeit, keine Behauptung, zwei Stunden oder den gesamten möglichen Suchraum ausgeschöpft zu haben. Die stochastischen Familien können weitere, nicht gezogene Kandidaten enthalten. Wiederholungen und isomorphe Realisierungen sind möglich.

## 2. Prüfkette und genaue Bedeutung der Filter

**hergeleitet (Prosa)** — Eine Ziehung zählt bei ihrem ersten Abbruchgrund. Erst nach allen Filtern wäre x durch direkte Rangrechnung im formalen Fächerquotienten bestimmt worden. Die Felder `first` in den vier JSONL-Dateien und die Summen in §4 dokumentieren diese Reihenfolge. Die Zähler umfassen auch erfolglose Vorlagenziehungen vor Konstruktion einer vollständigen Gewichtsmatrix. J≠0 ist ein eigener Ausschluss vor Eintritt in die eigentliche x-Suche; solche Vorlagen zählen nicht als zulässige Kandidaten.

### 2.1 Struktur, gemeinsame Gewichtslinie und Normalenrelationen

**gerechnet (Programm)** — Die Termtripel bestehen aus drei verschiedenen kollinearen Punkten; gleiche geometrische Punkte verschiedener Farben sind getrennte Punktidentitäten. Alle Gewichtsspalten sind nichtnull und die globale Gewichtsmatrix hat Rang 4. Lokale Ränge k_c=rank(A|Ω_c) werden aus den tatsächlichen Spalten ermittelt, nicht aus den vorgegebenen Sollrängen übernommen. Geprüft werden Σ k_c=33 und deg(c)≥2k_c.

Für die tatsächlich benutzten geometrischen Geraden τ sei W_τ der Spann aller Gewichtsspalten auf dieser Gerade (auch bei mehreren gefärbten Tripeln). Der gemeinsame Raum

$$J=\bigcap_\tau W_\tau$$

muss Dimension null haben. Für die geometrische Normalenrelationsmatrix werden an jedem farbigen Punkt c die **verschiedenen** anliegenden Normalen η_τ gesammelt, eine Basis ihrer skalaren Relationen berechnet und als Spalten in eine Matrix R mit einer Zeile pro geometrischer Gerade eingebettet. Rang R, Spaltenzahl und Geradenzahl werden bestimmt. Bei einem Punkt mit drei Geraden ist dies genau die eine lokale Normalenrelation aus dem früheren Neun-Geraden-Modell. Bei mehr Geraden hat der lokale Relationsraum entsprechend mehr Basisvektoren. Bei mehreren gefärbten Tripeln auf derselben geometrischen Gerade ist R ein komprimierter geometrischer Test, nicht der volle gewichtete Schlupfformraum.

**hergeleitet (Prosa)** — Kein universeller Sollrang von R außerhalb des gesättigten Netzes wird vorausgesetzt. Insbesondere wäre es unzulässig, jeden Rangdefekt von R allein als x-Defekt zu interpretieren. J=0 ist hier die ausdrückliche Suchvorgabe; der skalare Rang wird gemessen und berichtet. Der alte gemeinsame-Linie-Mechanismus wird so ausgeschlossen, nicht jede denkbare geradenübergreifende Abhängigkeit.

**gerechnet (Programm)** — B1 wird direkt über rank(a_t⊗η_t : t∈Ω_c)=2k_c geprüft. Danach folgt Fables Bedingung 5 (Gradschranke), dann die stärkere Paarunabhängigkeit aller Spalten durch zwei verschiedenfarbige Punkte. Die Fächerrelationen werden in 54 formalen Koordinaten aufgebaut. Rang N muss 29 sein und jeder der 27 rechten Termräume im Quotienten Rang 2 besitzen. Erst dann erreicht eine Ziehung die nachfolgenden Prüfungen. Die Normalenrelationsdaten werden für diese vollständig strukturgeprüften Kandidaten in den Rohdaten gespeichert.

### 2.2 Fables Bedingungen 1 bis 5

**gerechnet (Programm)** — Die Zähler `F1_distance`, `F2_star`, `F3_budget`, `F4_triplet`, `F5` beziehen sich auf die Nummern aus **§5** von `fable-schranke-14.md`, nicht auf die anders nummerierten Grundregeln aus §1. Bedingung 5 wird aus Effizienzgründen schon bei den lokalen Strukturtests geprüft.

1. Abstand: maximal 19 Spalten in einer Hyperebene. Alle projektiven Linearformen werden aufgezählt, die Nullträger vom Rang 3 behalten. Da die globale Gewichtsmatrix Rang 4 hat, kann jeder Nullträger kleineren Ranges zu einem Rang-3-Flat erweitert werden; deshalb ist das Maximum über Rang-3-Flats das Maximum über alle Hyperebenen. Über GF(11) gibt es 1.464, über GF(13) 2.380 projektive Linearformen.
2. Sternregel: je Rang-3-Flat T die Vereinigung aller Sterne Ω_c⊂T bilden und ihre Größe ≤19 prüfen. Jeder echte gemeinsame Unterraum der betreffenden V_c lässt sich in einen solchen Flat einbetten. Diese Bedingung ist nach Bedingung 1 redundant, wird im Programm dennoch explizit geprüft.
3. Budget: mit k_H=|T| und p_H=Σ_c rank(A|T∩Ω_c) wird p_H≥k_H+5 geprüft. Hier ist p_H die Summe der lokalen Schnittränge, nicht die bloße Zahl getroffener Punkte. B(T)=2(p_H−k_H)−9 ist dann mindestens 1. Das ist der Rang-3-Spezialfall von H.
4. Mehrfachtripel: für jedes gefärbte Tripel mit j≥2 **überlebenden** Termen C⊂Ω\T werden q_c=rank(A|((T∪C)∩Ω_c))−rank(A|T∩Ω_c) bestimmt. Sein Verlust wird nach der reparierten Untergrenze als max(0,2j+1−Σq_c) angesetzt. Es werden nur termdisjunkte Tripelgruppen addiert, keine mehrfach überlappenden Paarträger. Falls die Summe B(T) überschreitet, wird vor x verworfen.
5. Grad: für jeden Punkt und jede der beiden Nachbarfarben wird deg(c)≤Σ_d dim(V_c∩V_d) geprüft; Schnittgrößen über die Dimensionsformel. Nach Paarunabhängigkeit wäre dies automatisch erfüllt, daher steht der Test davor.

### 2.3 H, GKS und x

**hergeleitet (Prosa)** — H ist für sämtliche Teilmengen T die Forderung 2(Σ_c r_c(T)−|T|)−3r(T)≥0. Die übernommene C++-Routine benutzt die exakte Verzweigung mit lokalen Rangtabellen und disjunkten, modulo der schon gewählten Terme unabhängigen Auswahlmengen aus dem früheren GKS-Bericht, keine Stichprobe von H. Bei fehlendem Zertifikat wird vollständig verzweigt. Auf die vollständige H-Prüfung folgt GKS, hier programmiert auf **allen Flats der Gewichtsspaltenmatroide**, nicht nur Rang 3. Rang 1/2 werden als Schnitt aller Rang-3-Flats erzeugt, die die jeweilige Einzelspalte bzw. das unabhängige Paar enthalten. Dazu kommen ∅ und Ω. GKS auf beliebigen nichtabgeschlossenen Teilmengen zusätzlich zu allen Flats wird nicht behauptet. Ein strikter Verstoß genügt zum Ausschluss. Der GKS-Bound in `checks.cpp` arbeitet mit geometrischen Geradenkomponenten und tatsächlichen lokalen Quotientenrängen.

**gerechnet (Programm)** — Kein Kandidat erreichte in den vier Hauptläufen die H-/GKS-/x-Stufe, da Bedingung 4 bereits alle nach den übrigen Filtern verbleibenden Kandidaten ausschließt. Die vorgesehenen H- und GKS-Routinen wurden jedoch nachträglich an drei ausgewählten Ausschlusszeugen zur Diagnose ausgeführt (siehe §6). Kein x-Test an diesen verworfenen Zeugen. Damit gibt es hier auch keinen gemessenen neuen GKS-unsichtbaren Mechanismus.

## 3. Untersuchte Familien

### A. Neue lokale Rangräume auf dem alten Netz (GF(11), 30.000 Ziehungen)

**gerechnet (Programm)** — `t14.py`, Seed 202612121949. Aus den ersten neun Tripeln der alten Geometrie werden neue lokale Räume direkt in K⁴ erzeugt. Pro Ziehung werden ein bis vier Paarumhängungen an neuen farbigen Schnittpunkten oder ein unmutiertes, absichtlich nicht voll gesättigtes Profil gewählt. Die alten neun Punkträume haben Sollränge mit Defizitsumme 3+n_mut; die neuen Paarpunkte sollen Rang eins haben. Ihre Dualräume werden aus einer korrelierten Familie von Koordinatennormalen und, in zwei Varianten, nichttrivialen Linearkombinationen davon gezogen. Die neuen Paargewichte liegen im Schnitt der vier beibehaltenen lokalen Räume. Danach werden geometrische Geradenkapazitäten und unabhängige Gewichte bestimmt; freie Basisspalten werden aus den dreifachen Schnitten ausgewählt, wobei die geometrische Geradenspanne in dieser Familie unabhängig gehalten wird. Kein Rückgriff auf eine e=2-Suche. 6.000 Ziehungen je Modus (fünf Modi, Rohzähler in `t14-summary.json`).

**gerechnet (Programm)** — Nur ein Kandidat erreichte nach J=0 und den übrigen Strukturtests die Abstandsprüfung. Er hatte tatsächlich Mindestabstand 8, bestand den Rang-3-Count, scheiterte aber an Bedingung 4. Das ist Zeuge A in §6. Die Erzeugung durch zufällige lokale Räume bleibt also äußerst ineffizient.

### B. Vollständige kleine Schichtaufzählung auf denselben neun Geraden

**gerechnet (Programm)** — `layer.py`. Für einen skalaren Bauplan werden 5–9 verschiedene der neun geometrischen Geraden gewählt, höchstens zwei Paarumhängungen zugelassen und nur zusammenhängende Muster mit mindestens zwei verschiedenen Geraden pro vorhandenem farbigem Punkt behalten. Je Gewichtsdimension wird höchstens ein Term pro geometrischer Gerade benutzt. Die Anzahl unterschiedlicher Muster nach (n,d) = (Termzahl, Zahl farbiger Punkte) ist:

| (n,d) | Anzahl |
|---|---:|
| (6,8) | 9 |
| (6,9) | 57 |
| (7,9) | 90 |
| (8,9) | 9 |
| (8,10) | 135 |
| (8,11) | 216 |
| (9,9) | 1 |
| (9,10) | 27 |
| (9,11) | 216 |

Es gibt unter diesen Typen genau eine Kombination von vier Schichten mit Σ n=27 und Σ d=33, nämlich dreimal (6,8) und einmal (9,9). Die Schicht mit neun Geraden liegt aber auf sämtlichen geometrischen Geraden und liefert nach der koordinatenweisen Schichtvereinigung eine gemeinsame Gewichtslinie J. Das Mischen der Gewichtsbasis innerhalb identischer gefärbter Tripel ändert die Geradenräume nicht. Deshalb ist die **koordinatenweise Schichtfamilie** bei J=0 leer. Es wurde keine Ziehung dieser unzulässigen Familie in die 62.000 gezählt. Bei der ersten Implementierung führte die leere Kombinationsliste noch zu einem `high <= 0`-Fehler; die Abbruchbehandlung wurde korrigiert und die Aufzählung sauber wiederholt (`layers-summary.json`, `layer.log`). Das Ausschlussergebnis betrifft höchstens zwei Paarumhängungen je skalarem Muster, nicht alle denkbaren Schichtkonstruktionen.

### C. Neue geometrische Geraden: gekreuzte Sechs-Term-Pencils (GF(11), 10.000 Ziehungen)

**hergeleitet (Prosa)** — Die einzige Schichtkombination aus B kann außerhalb des ursprünglichen Neun-Geraden-Netzes verwendet werden. Ein (6,8)-Muster entsteht durch Weglassen eines Sterns in einer Farbe: zwei verbleibende Punkte dieser Farbe, je drei Geraden durch sie, und je drei paarweise Schnittpunkte in den anderen beiden Farben. Verschiebt man eine der sechs geometrischen Geraden innerhalb ihres Büschels und rekonstruiert die betroffenen paarweisen Schnittpunkte, bleibt der Typ (6,8) erhalten, sofern keine Punktkollision entsteht. Das neue Gewicht kann dann auf einer Gerade liegen, die die Neun-Term-Schicht überhaupt nicht benutzt. So wird die gemeinsame Linie tatsächlich zerstört.

**gerechnet (Programm)** — `crossnet.py`: drei Sechs-Term-Schichten und eine feste Neun-Term-Schicht; mindestens eine der Sechs-Term-Schichten wird durch ein bis zwei solche echte Geradenänderungen modifiziert. Überlappende gefärbte Tripel werden entweder in der ursprünglichen Koordinatensumme gemischt oder mit unabhängigen Spalten aus dem ganzen Schnitt ihrer vorgesehenen drei lokalen Räume neu belegt. Es werden nur geometrisch gültige Tripel mit weiterhin acht Punkten pro Sechs-Term-Muster erzeugt. Geometrie-Seed 202612121951, Basisziehungen über den in `t14.py` initialisierten Seed 202612121949. Alle 8.207 geometrisch gültigen Ziehungen bestanden die Strukturtests einschließlich J=0, B1, F5, Paarunabhängigkeit und tatsächlichem e. Das ist der wesentliche Fortschritt gegenüber den früheren zufälligen Mutationsprofilen. 722 scheiterten an Abstand, 7.485 an Mehrfachtripelbudget.

### D. Vier-mal-vier-Netz über GF(13) (10.000 Ziehungen)

**gerechnet (Programm)** — `gf13/net4.py`, Seed 202612121952. Über der multiplikativen Untergruppe {1,5,12,8} von GF(13)^× benutze ich die 16 Tripel

$$((1,a,0),(0,1,b),(1,0,-ab)).$$

Auf diesen 16 geometrischen Geraden werden alle 2^16 Teilmengen auf zusammenhängende skalare Baupläne mit 4–12 Termen und Punktgraden ungleich eins geprüft. Die 15 vorkommenden (n,d)-Typen stehen mit Häufigkeiten in `gf13/patterns.json`. Nur drei Typkombinationen aus vier Schichten haben Σ n=27 und Σ d=33:

- (8,10),(4,6),(4,6),(11,11),
- (7,9),(4,6),(4,6),(12,12),
- (10,11),(4,6),(4,6),(9,10).

Daraus werden vierdimensionale Profile mit Basisziehungen im ursprünglichen Schichtraum oder im vollen Schnitt der drei lokalen Räume konstruiert. In zwei Varianten werden zusätzlich ein bis vier Multiplizitätsplätze zwischen Zellen verschoben. 7.715 Ziehungen erreichten den Abstandstest; 3.413 scheiterten am Abstand, 4.302 am Mehrfachtripelbudget. Keine davon erreichte x. Die skalaren Typen wurden vollständig aufgezählt, ihre Vier-Gewichts-Realisierungen nur stochastisch gezogen.

### E. Gezielte Änderung des alten gekoppelten 27ers (GF(11), 12.000 Ziehungen)

**gerechnet (Programm)** — `focused.py`, Seed 202612121953. Die 15 vorhandenen gefärbten Tripel werden als Kandidatensupport festgehalten. Für deren lokale Schnittkapazitäten wird eine neue Multiplizitätsverteilung der insgesamt 27 Termplätze gewählt. Eine Variante hält die lokalen V_c fest; zwei Varianten ersetzen ein bzw. drei alte Hyperplanennormalen und bestimmen die neuen Rang-1-Paargewichte im Schnitt der vier Nachbarräume neu. Vor der Spaltenziehung werden notwendige Abstandskapazitäten über sämtliche Hyperebenen geprüft. 4.387 Ziehungen besitzen kein in dieser Vorlagenauswahl gefundenes Kapazitätsprofil. Die übrigen scheitern vor dem Abstandstest, überwiegend an F5 oder B1. Der feste Fall ist nicht nur stochastisch untersucht, sondern in §5 vollständig ausgeschlossen.

## 4. Zählertabelle und x-Verteilung

**gerechnet (Programm)** — Jede der 62.000 Ziehungen steht genau in einer der folgenden Zeilen. A, C, D, E sind die vier Hauptläufe; B ist eine separate vollständige kleine Vorlagenaufzählung ohne zulässige Profilziehung. Bei der Erzeugung verworfene Vorlagen haben noch keine vollständig geprüfte Gewichtsmatrix. Nullen bedeuten je nach vorigem Filter, dass die Stufe nicht erreicht wurde; sie sind keine Behauptung, der Filter sei von allen früher verworfenen Vorlagen bestanden worden.

| Erster Ausschlussgrund | A: GF11 | C: GF11 | D: GF13 | E: GF11 | Summe |
|---|---:|---:|---:|---:|---:|
| Ungültige Geometrie der Schicht | 0 | 1793 | 0 | 0 | 1793 |
| Kein Vektor für neues Mutationspaar | 699 | 0 | 0 | 0 | 699 |
| Mutationsspalten auf einer Gerade abhängig | 1946 | 0 | 0 | 0 | 1946 |
| Zu wenig Geradenkapazität | 20723 | 0 | 0 | 0 | 20723 |
| Vorgesehene Gradschranke bereits im Profil verletzt | 115 | 0 | 0 | 0 | 115 |
| Kein neues Kapazitäts-/Abstandsprofil gefunden | 0 | 0 | 0 | 4387 | 4387 |
| Globaler Gewichtsraum nicht Rang 4 | 92 | 0 | 0 | 0 | 92 |
| Tatsächliches D ≠ 33 | 572 | 0 | 14 | 10 | 596 |
| Tatsächlicher Grad < 2k_c | 0 | 0 | 1227 | 0 | 1227 |
| Gemeinsamer Raum J ≠ 0 | 5721 | 0 | 47 | 547 | 6315 |
| B1 verletzt (direkter Tensor-Rangtest) | 131 | 0 | 997 | 1394 | 2522 |
| Bedingung 5 (Gradschranke) | 0 | 0 | 0 | 5161 | 5161 |
| Paarunabhängigkeit verletzt | 0 | 0 | 0 | 501 | 501 |
| Tatsächliches e / rechter Termrang | 0 | 0 | 0 | 0 | 0 |
| Bedingung 1 (Abstand) | 0 | 722 | 3413 | 0 | 4135 |
| Bedingung 2 (Sternregel) | 0 | 0 | 0 | 0 | 0 |
| Bedingung 3 (Rang-3-Budget) | 0 | 0 | 0 | 0 | 0 |
| Bedingung 4 (Mehrfachtripelbudget) | 1 | 7485 | 4302 | 0 | 11788 |
| H (alle Teilmengen) | 0 | 0 | 0 | 0 | 0 |
| GKS (alle Flats) | 0 | 0 | 0 | 0 | 0 |
| **Alle Filter bestanden** | **0** | **0** | **0** | **0** | **0** |
| **Ziehungen insgesamt** | **30000** | **10000** | **10000** | **12000** | **62000** |

Die Nullzeilen der letzten beiden Vorfilter entstehen durch Abbruch an der streng früher getesteten Bedingung 4. Insbesondere ist **nicht** 11.788-mal H oder GKS vollständig im Hauptlauf geprüft worden. Die ausgewählten nachträglichen Diagnosen sind gesondert dokumentiert.

| Nach Strukturtests | A | C | D | E | Summe |
|---|---:|---:|---:|---:|---:|
| J=0, B1, F5, Paar, e, rechte Ränge bestanden | 1 | 8207 | 7715 | 0 | 15923 |
| Zusätzlich Abstand, Sternregel, Rang-3-Budget bestanden | 1 | 7485 | 4302 | 0 | 11788 |
| Zusätzlich Mehrfachtripelbudget bestanden | 0 | 0 | 0 | 0 | 0 |

### 4.1 Normalenrelationsmatrix

**gerechnet (Programm)** — Für alle 15.923 strukturgeprüften Kandidaten ist dim J=0; die vollständigen Tripel (rank R, Zahl Spalten R, Zahl geometrischer Geraden) stehen in den JSONL-Rohdaten. Kompakt nach rank R:

| Rang R | A | C | D | Summe |
|---|---:|---:|---:|---:|
| 6 | 1 | 0 | 0 | 1 |
| 7 | 0 | 4650 | 0 | 4650 |
| 8 | 0 | 2278 | 38 | 2316 |
| 9 | 0 | 930 | 198 | 1128 |
| 10 | 0 | 296 | 644 | 940 |
| 11 | 0 | 52 | 2504 | 2556 |
| 12 | 0 | 1 | 2876 | 2877 |
| 13 | 0 | 0 | 1455 | 1455 |

Der alte gesättigte Fall mit neun Geraden und Rang 6 ist damit nicht mehr die einzige Geometrie; C hat 10–15, D 11–16 benutzte Geraden. Das alte gemeinsame-J-Argument ist auf diesen zugelassenen Kandidaten nicht die Ausschlussursache.

### 4.2 Verteilung x

**gerechnet (Programm)** — Anzahl der vollständigen Vorfilter-Überlebenden: 0. Histogramm x: `{}` (leer); Anzahl exakter x-Rechnungen im Hauptlauf: 0. Es gibt weder x=0 noch einen gemessenen x>0-Überlebenden. Die Aufgabe, für die beiden besten Überlebenden einen minimalen x-tragenden Teilkern zu liefern, ist daher nicht erfüllbar. Für die zwei knappsten exemplarisch archivierten Ausschlusszeugen wird stattdessen der konkrete Schnitt mit Budgetverletzung dokumentiert (§6); das ist **keine** Aussage über einen kardinalitätsminimalen oder inklusionsminimalen x-Teilkern.

## 5. Vollständiger Ausschluss der festen lokalen Unterraumanordnung des alten 27ers

**hergeleitet (Prosa)** — Für diesen Abschnitt bleiben die 12 farbigen Punkte, die 15 gefärbten Tripel und sämtliche lokalen Räume V_c des alten `chatgpt-g2-e4-coupled-11-27.json` fest. Eine geänderte Auswahl von Gewichtsbasen oder Multiplizitäten soll weiterhin genau diese lokalen Räume realisieren. Die Tripel dürfen in der Aufzählung sogar Multiplizität null erhalten; neue Tripel sind nicht erlaubt. Sei B_τ=∩_{c∈τ}V_c. Wegen Paarunabhängigkeit muss für jede Tripelmultiplizität n_τ≤dim B_τ gelten. Die Gesamtkapazität ist 29:

```
(2,3,2,3,3,2,2,3,3,1,1,1,1,1,1)
```

Für Σ n_τ=27 müssen genau zwei der 29 Kapazitätsplätze entfernt werden, d.h. alle Möglichkeiten sind durch zwei (auch gleiche) Tripelindizes aus 15 gegeben. Es gibt 120 Multisets von zwei Indizes. Für jede Hyperebene ker β definiere C_out(β)=Σ_{τ:β|B_τ≠0} n_τ. Da ein Tripel mit B_τ⊂ker β überhaupt keine Spalte außerhalb haben kann, ist C_out(β)≥8 eine **notwendige** Abstandsbedingung. Sie ist nicht als hinreichend behauptet; sie gestattet sogar, dass sämtliche Plätze eines nicht enthaltenen B_τ außerhalb liegen. Das genügt zum Ausschluss.

**gerechnet (Programm)** — `fixed_proof.py` enumeriert sämtliche 120 Profile und ergibt folgende disjunkte erste Ausschlüsse:

| Stufe | Anzahl ausgeschlossen | Verbleiben |
|---|---:|---:|
| Zwei Plätze aus 15 Tripeltypen | – | 120 |
| Negative Multiplizität | 6 | 114 |
| deg(c)<2 dim V_c | 75 | 39 |
| Abstandskapazität C_out<8 bei mindestens einer Hyperebene | 17 | 22 |
| F5 | 20 | 2 |
| Paar-Rangkapazität | 2 | 0 |

Die letzten beiden Profile, in der Tripelreihenfolge des Skripts (Term-/Punkt-/Farbindex ab 0), sind:

```
(1,3,2,3,3,2,1,3,3,1,1,1,1,1,1)
(2,3,2,3,3,1,1,3,3,1,1,1,1,1,1)
```

Beide tragen vier Terme durch dasselbe Paar aus Farbe 2, Punkt (1,10,1), und Farbe 3, Punkt (1,10,9). Der gemeinsame verfügbare Spann der betreffenden Tripelräume hat Rang 3. Somit können die vier Spalten nicht unabhängig sein. Das zweite Profil verletzt zusätzlich ein weiteres Punktpaar mit drei Spalten bei Kapazität zwei. `fixed-profile-proof.json` enthält die Punkt- und Tripelnummern, jedes der 22 Profile und alle expliziten Grad- und Paarverletzungen.

**hergeleitet (Prosa)** — Dieser Ausschluss ist unabhängig von der Wahl der Basen, der J-Bedingung und der eigentlichen x-Rechnung. Er erklärt, warum man nicht einfach die sechs außerhalb der alten kritischen Hyperebene liegenden Spalten durch zwei weitere ergänzen und zugleich zwei Spalten im Hyperplane entfernen kann: Die dafür erforderliche Umverteilung verletzt notwendige lokale Paarbedingungen. Die Familie mit veränderten V_c ist damit nicht erschöpfend ausgeschlossen.

## 6. Zwei knappe Ausschlusszeugen und zusätzliche Kontrolle

**gerechnet (Programm)** — `audit_rejects.py` ist eine separate Standardbibliotheks-Implementierung modularer Rangrechnung. Sie bestätigt für drei archivierte F4-Zeugen D=33, B1, Paarunabhängigkeit, Mindestabstand und die konkreten Mehrfachtripelverletzungen auf allen Rang-3-Flats. `audit_extra.py` prüft zusätzlich (außerhalb der Hauptzähler) H vollständig mit der Rangtabellen-/Verzweigungsroutine und GKS auf allen Rang-3-Flats, ohne x zu bestimmen. Alle drei bestehen H. Die zwei GF(11)-Zeugen haben jeweils genau einen F4- und einen GKS-verletzenden Rang-3-Flat, mit Überschuss eins. Deshalb werden gerade diese beiden JSONs separat ausgeliefert. Sie tragen `x: null`, `first_failure: F4_triplet` und sind ausdrücklich keine Überlebenden.

| Zeuge | Feld | ℓ | J | rank R / Spalten R | Geraden | d_min | Rang-3-Flats | F4-Verletzungen | GKS-Verletzungen |
|---|---|---:|---:|---|---:|---:|---:|---:|---:|
| A, Ziehung 8915 | GF(11) | 27 | 0 | 6/9 | 9 | 8 | 409 | 1 | 1 |
| C, Ziehung 2 | GF(11) | 27 | 0 | 7/10 | 10 | 13 | 410 | 1 | 1 |
| D, Ziehung 6 (nur im ZIP) | GF(13) | 27 | 0 | 10/15 | 13 | 11 | 454 | 39 | 39 |

H-Verzweigungsknoten: A 3.545, C 4.395, D 4.163. Diese Kontrollrechnungen sind nicht in den Hauptlauf-Zählern enthalten. Die separate F4-Prüfung benutzt keine C++-Rangtabellen. H wurde nicht durch eine zweite unabhängige Vollaufzählung aller 2^27 Teilmengen nochmals geprüft; das verwendete Verzweigungszertifikat stammt aus der früheren Suche.

### 6.1 Zeuge A: neue farbige Punkte, Mindestabstand straff

**gerechnet (Programm)** — `chatgpt-t14-mutations-ausschluss.json`. Termindizes ab 0. Für β=(0,1,0,0) bleiben genau die acht Terme

```
S = {0,1,2,3,15,16,23,24}.
```

Der Schnitt hat Rang 3 und Budget B=7. Die vierfach besetzte Tripelgruppe {0,1,2,3} sieht q=(1,1,1), also Verlust 6. Das Doppeltripel {15,16} sieht ebenfalls q=(1,1,1), also Verlust 2. Die Gruppen sind termdisjunkt. Somit Σ L≥8>7. GKS bestätigt genau diese Überschreitung; sie allein schließt x=0 aus. Der Schnitt ist nicht als minimaler x-Teilkern behauptet. Der Kandidat hat zwar neun geometrische Geraden, aber keine gemeinsame Gewichtslinie und veränderte farbige Inzidenzen; er gehört nicht zum gesättigten alten Typ.

### 6.2 Zeuge C: zehn echte geometrische Geraden, guter Mindestabstand

**gerechnet (Programm)** — `chatgpt-t14-crossnet-ausschluss.json`. Für β=(1,0,0,0) bleiben die 13 Terme

```
S = {0,1,2,3,5,6,7,8,9,10,11,12,13}.
```

Budget B=9. Die drei termdisjunkten Mehrfachtripel tragen folgende lokale Verluste:

| Termgruppe | q (Farben 1,2,3) | Verlust |
|---|---|---:|
| {2,3,5} | (1,2,1) | 3 |
| {7,8,9,10} | (2,1,1) | 5 |
| {11,12,13} | (2,2,1) | 2 |
| Summe | | 10 |

Es gilt 10>9. Trotz Abstand 13 und neuer Gerade scheitert der Kandidat nicht an der alten gemeinsamen Gewichtslinie, sondern am bereits bekannten Kollapsbudget. Auch dies ist ein Schnittzertifikat, kein gemessener x-Wert oder minimaler x-Teilkern.

**offen** — Eine GKS-unsichtbare Zusatzrelation bei J=0 wurde in T14 nicht untersucht, weil niemand den vorherigen notwendigen Test bestand. Daraus folgt nicht, dass solche Relationen außerhalb der gezogenen Familien fehlen.

## 7. Ergebnis, Grenzen und Reproduktion

**hergeleitet (Prosa)** — Die wichtigste belastbare Folgerung betrifft die Sucherzeugung: Man kann außerhalb des gesättigten Neun-Geraden-Netzes viele B1-taugliche, echte vierdimensionale Gewichtssysteme mit J=0 erzeugen, etwa durch die neuen Sechs-Term-Pencils oder das Vier-mal-vier-Netz. Die neue Hürde ist nicht mehr die gemeinsame Gewichtslinie, sondern das Mehrfachtripelbudget. Der vollständig ausgeschlossene feste Unterraumtyp des alten 27ers sollte nicht weiter bloß wiederbelegt werden. Eine nächste Suche müsste die Multiplizitäten und lokalen Raumtypen bereits *bei ihrer Erzeugung* an den kritischen Hyperplaneschnitten ausrichten, insbesondere die Zahl der gleichzeitig kollabierenden mehrfachen Tripel reduzieren. Dies ist eine Empfehlung, kein weiterer Suchlauf.

**offen** — Keine Behauptung, ℓ≥28 für e=4 oder ℓ≥7e allgemein zu zeigen; keine verbesserte Steigung. Die mathematischen Vorfilter (insbesondere Satz K in reparierter Fassung) werden wie beauftragt als notwendige Bedingungen eingesetzt, nicht hier neu bewiesen oder formalisiert. Die vollständige Profilaufzählung in §5 gilt nur bei festgehaltenen V_c und vorhandenen 15 Tripeln. Die übrigen Stichproben sind nicht vollständig. Die direkte x-Rechnung und der Teilkern-Minimierer mussten mangels Überlebenden nicht eingesetzt werden. Kein Push, kein PR, keine Repo-Änderung, kein Lean.

**gerechnet (Programm)** — ZIP enthält die Programme, Eingabedaten, vier vollständige JSONL-Zählprotokolle, Summen, die separate vollständige Profilaufzählung, die drei Ausschlusszeugendaten und ihre Audit-Ausgaben. Reproduktion mit Python/NumPy/Numba und C++17 (x86 BMI2 für die geerbte Rangtabellenroutine; `-march=native` auf dem verwendeten Rechner):

```sh
g++ -std=c++17 -O3 -march=native -shared -fPIC checks.cpp -o checks.so
OPENBLAS_NUM_THREADS=1 python t14.py 30000 60
OPENBLAS_NUM_THREADS=1 python layer.py 10000 45
OPENBLAS_NUM_THREADS=1 python crossnet.py 10000 45
OPENBLAS_NUM_THREADS=1 python focused.py 12000 45
OPENBLAS_NUM_THREADS=1 python fixed_proof.py
(cd gf13 && g++ -std=c++17 -O3 -march=native -shared -fPIC checks.cpp -o checks.so && OPENBLAS_NUM_THREADS=1 python net4.py 10000 45)
python audit_rejects.py
python audit_extra.py example-F4_triplet.json crossnet-example-F4_triplet.json
(cd gf13 && python audit_extra.py example-F4_triplet.json)
```

Auf langsameren Rechnern können die kurzen Zeitdeckel vor den Ziehungsbudgets greifen; dann für dieselbe Zählung die Zeitdeckel erhöhen. Die dokumentierten vier Hauptläufe haben ihre jeweiligen Ziehungsbudgets erreicht, nicht ihre Zeitdeckel. Die beiden separaten JSON-Ausgaben sind mit den Beinahe-Ausschlusszeugen im ZIP identisch in Punkten und Gewichten, zusätzlich mit einer Kennzeichnung als Ausschlusszeugnis und den Audit-Metadaten. Keine der Dateien enthält einen neuen Tensoralgorithmus.
