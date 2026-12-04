Außerhalb der Stufen, ungeprüft, kein Status.

# C37 — Änderungslesung A8 gegenüber A7, Charakteristik 2, N₂ = 3

## §0 Lesestand und Ergebnis

**übernommen (Quelle)** — Lesestand: `Justus42/matmul-rank-n2m`, `main`, SHA `b984a14ad92ee7ebfd845cfb2b4d0b126cc30d1e`, Abruf am 4.12.2026; gelesen wurden ausschließlich die vier beauftragten Dateien im Verzeichnis `erkundung/steigung-150-31/quadratisch/` (A8, A8-Prüfskript, A7, C35).

**hergeleitet (Prosa)** — Die drei Änderungen tragen in der lokalen Algebra bzw. der Zahlenrechnung unter den übernommenen Eingängen: (35.1)–(35.7) ergeben 8/4/6/3 und 8, (35.10) ergibt die Schranke 3, und die zusätzliche Erhöhung im Jordan-Unterfall ist eine tatsächliche Auslassung im Ergebnistext von C35, nicht in dessen Anhang A; der Textvergleich bestätigt die unveränderten Abschnitte.

**offen** — SHA-256 des Originalskripts stimmt mit A8 überein, seine drei Änderungen sind im Quelltext vorhanden und die ergänzende Python-Aufzählung ergibt Exitcode 0, doch der Originallauf selbst war mangels Übertragung der Originalbytes in die lokale Laufzeit nicht möglich; die Fasergleichung für die zusätzliche Vergleichskurve in §4 bleibt ein übernommener Eingang wie ausdrücklich in A8 §14 Punkt 8.

## §1 Punkt 1 — A8 §9.3(b), (35.1)–(35.7)

**hergeleitet (Prosa)** — Ergebnis: **nachgerechnet**, kein sachlicher Fehler in der Ersatzrechnung unter den angegebenen Eingängen. Im Folgenden lasse ich die Striche an Z′, X′, Y′ weg, schreibe c=c₃ und verwende die Eigenpunktreihenfolge (q₁,q₂,q₃) mit q₁=[1:0:0], q₂=[0:1:0], q₃=[0:0:1].

**übernommen (Quelle)** — A8 §§2, 3.3, 4 und 9.3(b), C35 §1: Y ist auf S nirgends null; auf Z liegen höchstens zwei S-Punkte; die Vergleichspolynome verschwinden auf S. Es gelten C_{v_i}=YM_i für i=1,2, C_{v₃}=YQ₃, C_{w₃}=YQ̃₃ sowie Q₃=YZ, Q̃₃=Z(uX+vY) mit u≠0; die beiden Minoren sind nicht gleichzeitig null. Diese Eingänge werden in C37 nicht nochmals aus der Tensorkonstruktion hergeleitet.

**hergeleitet (Prosa)** — (35.1): Aus Φ̂₂=cYM₁²+αZQ₃² und Φ̂₃=cYM₂²+βXQ₃² folgt durch Division durch Y unmittelbar F=cM₁²+αZ³Y, G=cM₂²+βXYZ². Aus m(M₁)≥(0,1,1), m(M₂)≥(1,0,1) folgt zunächst nur m(F)≥(0,2,2), m(G)≥(2,0,2). Die Korrektur von (35.2) ist notwendig; insbesondere ist ohne weiteren Eingang F(q₁)=cM₁(q₁)² nicht zwingend null.

**hergeleitet (Prosa)** — (35.3): Schreibe T=uX+vY. Der erste Minor ist (YM₂·YZT+Y²Z·C_{w₂})/Y=YZ(M₂T+C_{w₂}), der zweite entsprechend YZ(M₁T+C_{w₁}). Also N₁=M₂T+C_{w₂}, N₂=M₁T+C_{w₁}, und c₁N₁+c₂N₂=0. In q₂ hat YZ Ordnung 2, der zweite Minor mindestens 3, also N₂(q₂)=0. Außerdem C_{w₂}(q₂)=0 und T(q₂)=u≠0, mithin N₁(q₂)=uM₂(q₂).

**hergeleitet (Prosa)** — Fall A, c₁≠0: Die Relation erzwingt N₁(q₂)=0 und damit M₂(q₂)=0. Dies gilt auch bei c₂=0. Die Ordnungen (35.4), m(F)≥(0,2,2), m(G)≥(2,2,2), folgen, da alle Terme der Quadrate wenigstens doppelte Ordnung an ihren Nullstellen haben und der gemischte Term in G an q₂ Ordnung 3 hat.

**hergeleitet (Prosa)** — (35.5): In Charakteristik 2 verschwinden alle Ableitungen der Quadrate. Es bleiben ∂_X F=∂_Z G=0, ∂_Y F=αZ³, ∂_Z F=αZ²Y, ∂_X G=βYZ², ∂_Y G=βXZ². Sei B ein gemeinsamer irreduzibler Faktor. Ist ∂_X B≠0, so folgt B²|F, damit B|αZ³ und B∼Z, im Widerspruch zur X-Ableitung. Ist ∂_Z B≠0, so folgt B²|G und B|βYZ²; wegen ∂_Z B≠0 verbleibt B∼Z. Sind beide Ableitungen null, ist B∼Y nach dem Ableitungslemma über dem algebraischen Abschluss. Daher kommen nur Y und Z im GCD vor.

**hergeleitet (Prosa)** — Ist Y ein gemeinsamer Faktor, so folgt Y|M₁; modulo Y² bleibt in F der nichtnullige Term αZ³Y. Der gemeinsame Y-Exponent ist deshalb genau 1. Ist Z ein gemeinsamer Faktor, so folgen Z|M₁,M₂ und Z²|F,G. Schreibe M₂=Zl; dann G/Z²=cl²+βXY, dessen Restriktion auf Z=0 wegen des gemischten Monoms βXY nicht identisch null ist. Der gemeinsame Z-Exponent ist genau 2. Zusammen ergibt dies gcd(F,G)∼Y^a Z^b mit a∈{0,1}, b∈{0,2}.

**hergeleitet (Prosa)** — Kleine sprachliche Präzisierung in A8 §9.3(b), Absatz „GCD“, letzter Teil: Aus der Z-Potenz 2 *in G allein* folgt nicht ohne Weiteres Z|F. Der Satz „Ist sie 2, so teilt Z' auch F“ ist hier unter der Voraussetzung zu lesen, dass Z ein gemeinsamer Faktor ist; besser: „Ist Z' ein gemeinsamer Faktor, so teilt Z' auch M₁ und daher Z'² das Polynom F.“ Der GCD-Schluss benötigt und verwendet genau diese gemeinsame Voraussetzung. Kein zusätzlicher Zahlenfall entsteht.

**hergeleitet (Prosa)** — Bézout nach Entfernen des vollständigen GCD: Die Ordnungsvektoren der Seiten Y und Z sind (1,1,0) und (0,1,1). Für jede Restordnung ist der negative Anteil bei 0 abzuschneiden. Die nachstehende Rechnung wurde zusätzlich mit Python ausgewertet. Für b>0 werden höchstens zwei Punkte auf Z addiert, für a>0 keine Punkte auf Y.

| (a,b) | Restgrad | m(F/H) mindestens | m(G/H) mindestens | Rechnung | Schranke |
|---|---:|---|---|---|---:|
| (0,0) | 4 | (0,2,2) | (2,2,2) | 16−8 | 8 |
| (1,0) | 3 | (0,1,2) | (1,1,2) | 9−1−4 | 4 |
| (0,2) | 2 | (0,0,0) | (2,0,0) | 4+2 | 6 |
| (1,2) | 1 | (0,0,0) | (1,0,0) | 1+2 | 3 |

**hergeleitet (Prosa)** — Fall B, c₁=0: c₂≠0, also N₂=0 und N₁≠0. Aus C_{w₁}=M₁T, T(q₂)≠0 und m₂(C_{w₁})≥2 folgt m₂(M₁)≥2. M₁ ist quadratisch, also bleiben zunächst Z², ZY, Y²; M₁(q₃)=0 eliminiert Y². Dies ergibt M₁=Z(aZ+bY), F=Z²[c(aZ+bY)²+αZY] wie in (35.6). Die binäre Klammer ist wegen α≠0 nicht null. Auf Y≠0, Z≠0 liegen ihre Nullstellen auf höchstens zwei Geraden Z=sY mit s≠0, jeweils durch q₂.

**hergeleitet (Prosa)** — Ist eine solche Gerade kein Faktor von N₁, trägt sie höchstens drei gemeinsame Punkte mit der nichtnulligen Kubik N₁. Ist sie Faktor, liefert Y=1, Z=s die Identität C_{w₂}(s,x,1)=M₂(s,x,1)(ux+v). Da C_{w₂}∈I₃* am Eigenpunkt q₂ verschwindet, fehlt X³; der linke x-Grad ist höchstens 2. Da u≠0, hat M₂(s,x,1) höchstens Grad 1 (oder ist null). Die Restriktion von G ist c(a′x+b′)²+βs²x, mit nichtnulligem linearen Koeffizienten βs². Sie hat höchstens zwei Nullstellen. q₂ liegt auf Y=0, zählt also nicht zu S. Damit (35.7): |S|≤2+2·max(3,2)=8. Beide Fälle bleiben unter |S|≥10. Die zusätzlichen Erläuterungen von A8 gegenüber C35 sind mit der Rechnung verträglich.

## §2 Punkt 2 — A8 §6.5 und §4, nichtkollinearer Jordanfall

**hergeleitet (Prosa)** — Ergebnis: **nachgerechnet**, die Schranke 3 ist richtig unter dem zusätzlichen, in A8 ausdrücklich als übernommen markierten Vergleichskurven-Eingang. Sie ist eine obere Schranke, keine Aussage über die Erreichbarkeit von drei S′-Punkten.

**hergeleitet (Prosa)** — Setze L=aY+bX mit ab≠0. Dann w₁(L)=1, ∂_Y L=a≠0 und L≠X. Die alte gemeinsame-Quadrikteiler-Folgerung kann in der nichtkollinearen Lage tatsächlich nicht allein aus den angegebenen Polynomeigenschaften gezogen werden: Für L=X+Y, Q₃=XL, C_{v₁}=XZL, C_{v₂}=YZL, C_{v₃}=X²L sind die gewichteten q₁-Ordnungen von C_{v₁}, C_{v₂}, Q₃ jeweils 2,3,2 und die q₂-Ordnungen 2,1,1. Beide Vergleichskurven enthalten L², denn Φ̃₂=L²·X²Z(Z+αX), Φ̃₃=L²·Y(YZ²+γX³). Alle genannten Polynome verschwinden in [1:1:1], während bei [1:0:1] in Koordinaten (Z,X,Y) die Quadrik Q₃ null und C_{v₂} nicht null ist. Das ist genau ein polynomielles Gegenbeispiel zur alten Folgerung, kein Tensor-Gegenmodell.

**hergeleitet (Prosa)** — Falls L∤Q₃, kann L auch Φ̃₂ nicht teilen: Andernfalls ergäbe ∂_YΦ̃₂=0 nach dem Ableitungslemma L²|Φ̃₂ und damit L|∂_ZΦ̃₂=αXQ₃², Widerspruch. Der gewichtete Schnittbeitrag in q₁ ist mindestens ⌈1·4/2⌉=2; falls p*∈L, beträgt der Beitrag dort mindestens 2. Da q₂∉L, ergibt sich on(L)≤6−2−2m_p(L)=4−2m_p(L), also 2 auf der Verbindungsgeraden in diesem Zweig.

**hergeleitet (Prosa)** — Falls L|Q₃, folgt aus der Jordan-Quadrikenklassifikation Q₃∼XL. Weil Q₃(p*)=0 und X(p*)≠0, gilt p*∈L. Es handelt sich dann um q₁p*. Weil Q̃₃(p*)≠0, ist L∤Q̃₃. Die zusätzliche Grad-6-Kurve aus A8 §4 ist Ψ=Φ̃₂^(1)=C_{w₁}²+αZXQ̃₃². Direktes Differenzieren ergibt ∂_YΨ=0, ∂_ZΨ=αXQ̃₃². Außerdem ist Ψ≢0 wegen der zweiten Ableitung und α≠0, Q̃₃≠0. Teilte L die Kurve Ψ, so folgten L²|Ψ und L|αXQ̃₃², mithin L|Q̃₃, Widerspruch.

**hergeleitet (Prosa)** — In der Karte Z=1 haben X und Y die Gewichte 1,2. Jedes Element von I₂*=span{XY,YZ,X²} hat gewichtete Ordnung mindestens 2. Unter der Ordnung w₁(C_{w₁})≥2 ergibt sich w₁(Ψ)≥min(4,1+2·2)=4. In p* liegt nach Hilfssatz 16a Punkt 2 eine Nullstelle von Ψ. An q₁ wird daher mindestens 2, an p* mindestens 1 Schnittmultiplizität abgezogen. Bézout ist wegen der zuvor gezeigten Teilerfremdheit anwendbar, also on(L)≤6−⌈4·1/2⌉−1=3. Das ist (35.10). Für p*∈Y ist die Gerade q₁p*=Y und unterliegt der eigenen Seitenschranke, nicht diesem Atom. Die Falltrennung in A8 ist korrekt.

**übernommen (Quelle)** — Der Eingang S′⊆Z(Ψ) und die Ordnung w₁(C_{w₁})≥2 sind aus der Verwendung der Vergleichskurve und den Ordnungen für den anderen Basisvektor (A8 §§4, 6.3, 14 Punkt 8; C35 §4.3) übernommen. Die Identität, die Nullstelle am ausgezeichneten Punkt und die Ordnungsrechnung oben sind davon zu unterscheiden: Eine neue Herleitung der Fasergleichung für alle Punkte von S′ aus der Tensorkonstruktion ist nicht Bestandteil dieser Änderungslesung. A8 kennzeichnet diesen Eingang korrekt als offen; C35 §4.3 letzter Satz darf nicht als unabhängige Herleitung dieses Eingangs gelesen werden.

## §3 Punkt 3 — Teil E, maximaler GCD-Grad und zusätzlicher Jordan-Wert

**hergeleitet (Prosa)** — Ergebnis: **nachgerechnet**, A8 hat recht. Für zwei nichtnullige Polynome K,N gilt allgemein deg gcd(K,N)≤min(deg K,deg N). Bei Gradpaar (4,3) kann der GCD N bis auf Skalar sein; bei (4,4) kann er K und N bis auf Skalare sein. Ohne gesonderten Ausschluss dieser Lagen dürfen sie nicht entfallen. In Teil C ist Grad 5 bereits der Proportionalitätszweig; daher bleibt dort d≤4 richtig.

**hergeleitet (Prosa)** — Bei h=min(deg K,deg N) ist mindestens eine Restkurve eine nichtnullige Konstante. Jede positive Restordnung an ihr ist unmöglich; außerhalb von H existiert kein gemeinsamer Nullpunkt der Restkurven. Die im Originalskript verwendete Formel (deg K−h)(deg N−h) und der Filter für die Restordnungen behandeln genau diesen Fall. Die Eingangsordnungen von K und N sind aus A8 §10 übernommen, nicht nochmals aus den älteren geometrischen Normalformen rekonstruiert.

**hergeleitet (Prosa)** — Ich habe die Aufzählung aus C35 Anhang A lokal erneut ausgeführt und um zwei getrennt schaltbare Parameter (Höchstgrad alt/neu, Geradenschranke 2/3) sowie um maximierende Zahlenprofile ergänzt. Befehl `python3 -I -B /tmp/c37_enum.py`, Exitcode 0, SHA-256 `14c0250e1c77015ccb0f8f329333327259ebac5e15e9c6ebf984f5d6ade51585`. Der vollständige Ergänzungscode steht in Anhang A dieser Datei; er zählt Aktivitätsoptionen und ist keine unveränderte Ausführung von A8. Die Maxima aller Teil-E-Zeilen und der beiden nichtkollinearen Jordan-Lagen von Teil C stimmen mit A8 überein.

| Teil-E-Fall | p* | Maxima je h (einschließlich Zusatzpunkt, falls vorgesehen) | zulässig |
|---|---|---|---:|
| diag D=Z′, c₁c₂≠0, Z′∤P | allgemein | 8, 8, 6, 6 | 8 |
| ebenso | auf X′ | 8, 8, 7, 7 | 8 |
| diag D=Y′, c₁c₂≠0 | allgemein | 7, 6, 7, 5, — | 8 |
| ebenso | auf Z′/X′ | 7, 6, 7, 6, — | 8 |
| diag D=Z′, c₂=0, Z′∤P | allgemein | 6, 6, 6, 6, 8 | 8 |
| ebenso | auf X′ | 6, 6, 6, 7, 8 | 8 |
| Jordan D=Y, c₁c₂≠0, Y∤P | allgemein | 8, 8, 6, 6 | 9 |
| Jordan D=X, c₁c₂≠0 | allgemein | 7, 6, 7, 7, — | 9 |
| ebenso | auf Y | 7, 6, 6, 7, — | 9 |
| Jordan D=Y, c₁=0 | allgemein | 6, 6, 6, 8, 8 | 9 |
| Jordan D=X, c₂=0 | allgemein/auf Y | 5, 5, 5, 7, 7 | 9 |

**hergeleitet (Prosa)** — Insbesondere ergibt der Vierfach-Kontrolllauf für Jordan D=Y, c₁=0 folgende Werte. Der Eintrag „—“ heißt hier nicht enumeriert, im vorigen Tableau hingegen kein verbleibendes Zahlenprofil.

| h-Obergrenze | on(q₁p*) | h=0 | h=1 | h=2 | h=3 | h=4 | Gesamtmaximum |
|---|---:|---:|---:|---:|---:|---:|---:|
| alt (3) | 2 | 6 | 6 | 6 | 7 | — | 7 |
| alt (3) | 3 | 6 | 6 | 6 | 8 | — | 8 |
| neu (4) | 2 | 6 | 6 | 6 | 7 | 7 | 7 |
| neu (4) | 3 | 6 | 6 | 6 | 8 | 8 | 8 |

**hergeleitet (Prosa)** — Der Anstieg lässt sich an zwei numerisch zulässigen Profilen unmittelbar nachvollziehen. In (w₁,m₂,m_p)-Notation hat K die Mindestordnungen (4,2,1), N die Mindestordnungen (3,2,1); Y ist als Faktor von H ausgeschlossen, auf D=Y kommt höchstens ein Zusatzpunkt hinzu. Bei h=3 wähle das Profil H=X·Lq1·Lq1p, mit Ordnungen (3,1,1). Die Restordnungen für K/H und N/H sind (1,1,0) und (0,1,0), die Restgrade beide 1. Der Schnittrest ist höchstens 1−⌈1·0/2⌉−1=0. Komponentenbuchung: X trägt 0, Lq1 höchstens 4, Lq1p höchstens 3, plus 1 auf D: insgesamt 8. Bei h=4 liefert H=X²·Lq1·Lq1p die Ordnungen (4,2,1); beide Restordnungen sind null und beide Restgrade null. Wieder 0+4+3+1=8, wobei X trotz Exponent 2 nur einmal mit seiner Punktschranke eingeht. Die beiden Profile sind Einträge der numerischen Überdeckung, keine Behauptung der geometrischen Realisierbarkeit.

**hergeleitet (Prosa)** — Mit der alten Geradenschranke 2 liefert dieselbe Buchung an beiden Profilen 7; die komplette Aufzählung mit diesem Schalter liefert ebenfalls 7. Der Anstieg ist also durch (35.10) verursacht, schon bei h=3. Der neu aufgenommene Grad h=4 liefert noch einen gleich hohen Wert. Im diagonalen Fall D=Z′, c₂=0 liegt die Ursache dagegen allein beim neu zugelassenen h=4; der Kontrolllauf liefert bei p* allgemein alt (6,6,6,6), neu (6,6,6,6,8), bei p* auf X′ alt (6,6,6,7), neu (6,6,6,7,8), jeweils unabhängig vom Jordan-Schalter.

**hergeleitet (Prosa)** — C35 §7 nennt den diagonalen Anstieg ausdrücklich, den Jordan-Anstieg jedoch nicht. C35 Anhang A enthält bereits wörtlich `jord Y c1=0 None Maxima je Grad: [6, 6, 6, 8, 8]`. A8 korrigiert hier die unvollständige Zusammenfassung in C35, nicht dessen numerische Ausgabe. Die Schranke 8 bleibt unter der zulässigen Höchstzahl 9. Die ergänzende Aufzählung für Teil C ergibt bei beiden Geradenschranken und bei beiden nichtkollinearen Jordan-Lagen unverändert [8,8,7,8,9].

## §4 Punkt 4 — Textvergleich A7/A8

**hergeleitet (Prosa)** — Ergebnis: **nachgerechnet** als direkter exakter Zeichenvergleich, nicht bloß Stichprobe. Ich habe beide am selben Main-SHA gelieferten Markdown-Texte an ihren nummerierten Überschriften der Ebenen 2 und 3 zerlegt und die vollständigen Abschnitte einschließlich Leerzeilen auf Stringgleichheit verglichen. Identisch sind alle vollständigen Abschnitte außerhalb der Änderungsliste: §2, §3.1–3.7, §5, §6.1–6.4, §6.6–6.8, §7.1–7.4, §8.1–8.6, §9.1–9.2, §9.4 und §11.2; auch die jeweiligen unveränderten übergeordneten Einleitungsabschnitte stimmen überein.

**hergeleitet (Prosa)** — Unterschiede liegen in der neu vorangestellten Änderungsliste, §0, §1, §4, §6.5, §9.3, §10, §11.1, §12, §13, §14 und §15, also genau in den angekündigten Bereichen. Innerhalb der geänderten §6.5/§9.3 ist insbesondere der kollineare Anfang von §6.5 bzw. Teil (a) von §9.3 bei der Lesung inhaltlich unverändert vorgefunden worden; der exakte automatisierte Abschnittsvergleich bezog sich dort nicht auf kleinere Unterabsätze. Keine Abweichung außerhalb der Liste gefunden.

## §5 Punkt 5 — Originalskript, Hash und Stichprobe

**hergeleitet (Prosa)** — SHA-256 wurde direkt aus den vom GitHub-Dateizugriff in Base64 gelieferten Originalbytes errechnet (46 286 Bytes; Git-Blob-SHA `4f5cbf1cfacbb15668c2c4c8656885324c46762c`). Die SHA-256-Routine wurde zusätzlich am bekannten Testvektor `abc` kontrolliert. Ergebnis: `0158652f17e3989ee2d4db6bee20462fe0e81f693734812c09426d106f73ec3f`. Übereinstimmung mit A8 §13. Das ist der Hash des Originals, nicht des Ergänzungscodes.

**offen** — Angeforderter Originallauf: `python3 -I -B claudecode-char2-r0-sieben-8-pruefung.py`. Der GitHub-Zugriff lieferte Inhalt und Originalbytes, aber der direkte Download in die lokale Ausführungsumgebung war nicht möglich (kein erreichbarer GitHub-Rohdateizugriff, kein funktionierender automatischer Dateitransfer). Der Befehl wurde daher für das Original nicht ausgeführt; **Exitcode des Originals: nicht ermittelt**. A8 §13 meldet als Quellenangabe Exitcode 0, nicht als Messung von C37. Der tatsächlich ausgeführte Ergänzungscode hat den in §3 angegebenen eigenen Hash und Exitcode 0.

**übernommen (Quelle)** — **Nur gelesen**, Quelltextstichprobe 1: Zeilen 300–364 (`part_a6`) kontrollieren die beiden gekürzten Minoren zunächst mit dem Faktor YZ·Y, also vor Division durch Y, die beiden Quartiken, die Ableitungen und die Exponentenargumente sowie die binäre Faktorisierung und die x-Restriktion von G. Zeilen 920–935 (`rows_q3_yz`) ziehen die Ordnungen von Y′ und Z′ mit nichtnegativem Abschneiden ab, bilden (4−a−b)²−Σ r_F r_G und addieren 2 genau bei b>0. Fall B wird mit `2 + 2 * max(3, 2)` gebucht. Dies entspricht den fünf neuen Zeilen; die ausgeführte Zeilenformel ergibt 8,4,6,3 und die Prosa ergibt 8. Die Zufallsidentitäten testen nicht die gesamte algebraische Argumentation, insbesondere nicht die Gültigkeit der geometrischen Eingänge.

**übernommen (Quelle)** — **Nur gelesen**, Quelltextstichprobe 2: Zeilen 367–400 (`part_a7`) kontrollieren die Monomträger in I₂*, I₃*, die Eigenpunktordnungen, beide Faktorisierungen mit L² und die Auswertungen an [1:1:1] sowie [1:0:1]. Zeilen 602–607 bilden `on_q1p = max(6 - ceil_half(4) - 2, 6 - ceil_half(4) - 1)` in äquivalenter Schreibweise. Der Wert ist 3, das Atom ist eindeutig und für p* auf Y nicht vorhanden. Keine Änderung der kollinearen Jordan-Schranke. Teil E verwendet dieselbe Atomkonstruktion.

**übernommen (Quelle)** — **Nur gelesen**, Quelltextstichprobe 3: Zeilen 757–808 (`enumerate_case`) setzen standardmäßig `dmax = min(c.pair) - 1`, während Zeilen 879–915 (`part_e`) explizit `hmax = min(c.pair)` und `dmax=hmax` übergeben. Die Schleifen über die getypten Faktoren und den allgemeinen Grad erlauben Gleichheit mit dmax. Zeilen 633–650 (`off_bound`) testen die maximal mögliche Restordnung, subtrahieren die lokalen Beiträge und verwerfen negative Schnittreste. Bei Restgrad 0 wird somit jede positive Mindestordnung verworfen. `part_c` ruft den Enumerator ohne neuen Höchstgrad auf; das Gradpaar (5,5) liefert weiterhin 4. Die Aufrufe von `part_a6`, `part_a7`, `part_c`, `part_e` und `part_d` sind in `main()` (Zeilen 1000 ff.) vorhanden; `FAIL` führt zu Exitcode 1, sonst endet `main` mit 0.

**hergeleitet (Prosa)** — Die in A8 §10 ausdrücklich als ältere Rechnung bezeichnete Teil-D-Zeile mit Wert 7 für diag D=Z′, c₂=0, h=4 ist nicht maßgeblich; die neue Teil-E-Aufzählung liefert 8. Das Nebeneinander der alten und neuen Zeile ist unschön, aber in §10 transparent erläutert und kein rechnerischer Widerspruch, sofern man Teil E wie angegeben als maßgeblich behandelt. Die drei gewünschten Korrekturen sind im Originalquelltext an den bezeichneten Stellen umgesetzt. Die ergänzende numerische Ausführung ersetzt nicht den fehlenden Originallauf der Identitätstests.

**hergeleitet (Prosa)** — Umfangsgrenze: Kein Lean, keine Repo-Änderung, keine Untersuchung zu N₂=2 oder N₂=1. Keine der ausgeschlossenen Dateien oder Verzeichnisse wurde gelesen. Die Prüfung umfasst die Änderungen und die für sie unmittelbar benötigten Angaben in den vier zugelassenen Dateien; sie ist keine Neulesung der älteren Eingänge.

## Anhang A — lokal ausgeführte ergänzende Zählrechnung

**hergeleitet (Prosa)** — Ausgangspunkt ist die Routine aus C35 Anhang A, mit getrenntem Schalter `full`, dem vorhandenen Schalter `relax` und zusätzlicher Speicherung der maximierenden Profile. Der Code ist zur Reproduktion der in §3 gemeldeten Rechnung vollständig wiedergegeben; er ist nicht das A8-Original. Die Ausgabe verwendet −1 für nicht vorhandene Zahlenprofile.

```python
from fractions import Fraction as F
from itertools import product
from math import ceil, floor

def run(kind,ppos,pair,orders,exclude=(),caps=None,extra=0,relax=False,full=True):
    diag=kind=='diag'; pts=['q1','q2','q3','p'] if diag else ['q1','q2','p']
    phis=([2,4,2,2],[4,2,2,2]) if diag else ([4,4,2],[6,2,2])
    def o(**kw): return tuple(kw.get(q,0) for q in pts)
    def I(q,a,b):return F(a*b,2) if not diag and q=='q1' else a*b
    def bez(v,k,j):return 6*k-sum(I(q,a,b) for q,a,b in zip(pts,v,phis[j]))
    if diag:
        lines=[o(q1=1,q2=1),o(q2=1,q3=1,p=int(ppos=='Z')),o(q1=1,q3=1,p=int(ppos=='X'))]
        if ppos!='X':lines.append(o(q1=1,p=1))
        if ppos!='Z':lines.append(o(q2=1,p=1))
        if ppos is None:lines.append(o(q3=1,p=1))
    else:
        lines=[o(q1=1,q2=1),o(q1=2,p=int(ppos=='Y')),o(q2=1,p=1)]
        if ppos!='Y':lines.append(o(q1=1,p=1))
    def lineok(v,k):return all(sum(I(q,a,b) for q,a,b in zip(pts,v,L))<=k for L in lines)
    atoms=[]
    def add(name,k,v,n,unique=False,j=None):
        if name not in exclude:atoms.append((name,k,v,n,unique,j))
    if diag:
        add("Y'",1,lines[0],0,True);add("Z'",1,lines[1],2-int(ppos=='Z'),True);add("X'",1,lines[2],2-int(ppos=='X'),True)
        add('Lq1',1,o(q1=1),2);add('Lq2',1,o(q2=1),2);add('Lq3',1,o(q3=1),4)
        if ppos!='X':add('Lq1p',1,o(q1=1,p=1),1,True)
        if ppos!='Z':add('Lq2p',1,o(q2=1,p=1),1,True)
        if ppos is None:add('Lq3p',1,o(q3=1,p=1),2,True)
        add('Q3irr',2,o(q1=1,q2=1,q3=1,p=1),2,True)
    else:
        add('X',1,lines[0],0,True);add('Y',1,lines[1],2-int(ppos=='Y'),True)
        add('Lq1',1,o(q1=1),4);add('Lq2',1,o(q2=1),2)
        if ppos!='Y':add('Lq1p',1,o(q1=1,p=1),3 if relax else 2,True)
        add('Lq2p',1,o(q2=1,p=1),1,True);add('Q3irr',2,o(q1=2,q2=1,p=1),2,True)
    for k in range(2,5):
        if diag:
            for ma,m3,mp in product(range(k),repeat=3):
                for name,v,j in [('F2',o(q1=ma,q2=k-2,q3=m3,p=mp),1),('F3',o(q1=k-2,q2=ma,q3=m3,p=mp),0)]:
                    if lineok(v,k) and sum(x*(x-1)//2 for x in v)<=(k-1)*(k-2)//2 and bez(v,k,j)>=0:add(name,k,v,bez(v,k,j),j=j)
        else:
            for w,m2,mp in product(range(2*k+1),range(k),range(k)):
                v=o(q1=w,q2=m2,p=mp)
                if not lineok(v,k):continue
                if m2==k-2 and bez(v,k,1)>=0:add('A',k,v,bez(v,k,1),j=1)
                if k-2<=w<=2*(k-2) and bez(v,k,0)>=0:add('B',k,v,bez(v,k,0),j=0)
    maximum=min(pair) if full and pair!=(5,5) else min(pair)-1; nmax=[-1]*(maximum+1); counts=[0]*(maximum+1); witness=[None]*(maximum+1)
    candidates=lines+[o(**{q:1}) for q in pts]+[o()]
    def gen(k):
        for v in product(*(range((2 if q=='q1' and not diag else 1)*k+1) for q in pts)):
            if lineok(v,k) and min(bez(v,k,0),bez(v,k,1))>=0:yield v
    gen_cache=[list(gen(k)) for k in range(maximum+1)]
    def rec(start,left,selected):
        yield selected
        for i in range(start,len(atoms)):
            if atoms[i][1]<=left:yield from rec(i,left-atoms[i][1],selected+[atoms[i]])
    for selected in rec(0,maximum,[]):
        d0=sum(a[1] for a in selected)
        for e in range(maximum-d0+1):
            d=d0+e
            for v in gen_cache[e]:
                m=tuple(x+sum(a[2][i] for a in selected) for i,x in enumerate(v))
                if any(m[pts.index(q)]>cap for q,cap in (caps or {}).items()):continue
                r=[tuple(max(0,x-y) for x,y in zip(o(**od),m)) for od in orders]
                if any(any(x>(2 if q=='q1' and not diag else 1)*(n-d) for q,x in zip(pts,rr)) for rr,n in zip(r,pair)):continue
                if any(n-d==1 and not any(all(x>=y for x,y in zip(L,rr)) for L in candidates) for rr,n in zip(r,pair)):continue
                off=(pair[0]-d)*(pair[1]-d)-sum(ceil(I(q,x,y)) for q,x,y in zip(pts,*r))
                if off<0:continue
                side=[a for a in selected if a[0] in (["Z'","X'"] if diag else ['Y'])]
                side=list(dict((a[0],a) for a in side).values())
                for active in product((False,True),repeat=len(side)):
                    D=[6,6]; O=[list(x) for x in phis]
                    for a,b in zip(side,active):
                        if b:
                            j=0 if a[0]=="Z'" else 1;D[j]-=1;O[j]=[max(0,x-y) for x,y in zip(O[j],a[2])]
                    def bp(k,v,j):return D[j]*k-sum(I(q,x,y) for q,x,y in zip(pts,v,O[j]))
                    on=off+min(bp(e,v,0),bp(e,v,1)); seen=set()
                    for a in selected:
                        name,k,vv,n,unique,j=a
                        if unique and name in seen:continue
                        seen.add(name)
                        if name in [x[0] for x in side]:on+=n if active[[x[0] for x in side].index(name)] else 0
                        elif j is not None:on+=bp(k,vv,j)
                        else:on+=n
                    counts[d]+=1
                    val=floor(on)+extra
                    if val>nmax[d]:
                        nmax[d]=val; witness[d]=(selected,e,v,m,r,off,active)
    return nmax, counts,witness

specs=[
('diag Z beide','diag',(None,'X'),(4,3),({'q1':0,'q2':2,'q3':2,'p':1},{'q1':2,'q2':1,'q3':1,'p':1}),("Z'",),{},1),
('diag Y beide','diag',(None,'Z','X'),(4,4),({'q1':2,'q2':2,'q3':0,'p':1},{'q1':2,'q2':2,'q3':2,'p':1}),(),{'q3':1},0),
('diag Z c2=0','diag',(None,'X'),(4,4),({'q1':2,'q2':2,'q3':2,'p':1},{'q1':2,'q2':2,'q3':1,'p':1}),("Z'",),{},1),
('jord Y beide','jord',(None,),(4,3),({'q1':4,'q2':0,'p':1},{'q1':2,'q2':2,'p':1}),('Y',),{},1),
('jord X beide','jord',(None,'Y'),(4,4),({'q1':2,'q2':2,'p':1},{'q1':4,'q2':2,'p':1}),(),{'q1':3},0),
('jord Y c1=0','jord',(None,),(4,4),({'q1':4,'q2':2,'p':1},{'q1':3,'q2':2,'p':1}),('Y',),{},1),
('jord X c2=0','jord',(None,'Y'),(4,4),({'q1':4,'q2':2,'p':1},{'q1':3,'q2':2,'p':1}),(),{},0)]
for label,kind,ps,pair,orders,ex,caps,extra in specs:
    for p in ps:
        mx,cnt,w=run(kind,p,pair,orders,ex,caps,extra,relax=True)
        print(label,p,mx,cnt,flush=True)
        assert max(mx)<=(8 if kind=='diag' else 9)
        if label in ('jord Y c1=0','diag Z c2=0'):
            print('witness h=3,4',w[3:],flush=True)
            for full,relax in product((False,True),repeat=2):
                print('control',full,relax,run(kind,p,pair,orders,ex,caps,extra,relax=relax,full=full)[0],flush=True)
for p in (None,'Y'):
    for relax in (False,True):
        mx,cnt,w=run('jord',p,(5,5),({'q1':5,'q2':2,'p':1},{'q1':4,'q2':3,'p':1}),relax=relax)
        print('Jordan C',p,relax,mx,cnt,flush=True)
        assert mx==[8,8,7,8,9]
```

## Abschließende Tabelle

| Punkt | Ergebnis |
|---|---|
| 1 — §9.3(b), (35.1)–(35.7) | **nachgerechnet**: Fall A 8,4,6,3; Fall B 8. Sprachliche Präzisierung im GCD-Absatz: Z als *gemeinsamer* Faktor voraussetzen. Kein sachlicher Fehler der Ersatzrechnung. |
| 2 — §6.5/§4, (35.10) | **nachgerechnet**: 3 statt 2 auf q₁p* (außer Y); Ableitungen, gewichteter Schnitt und Teilerfremdheit stimmen. **Übernommen (Quelle)**: S′ liegt auf Ψ; keine neue Herleitung der Fasergleichung. |
| 3 — Teil E/§10 | **nachgerechnet**: maximaler GCD-Grad einzubeziehen. Jordan D=Y, c₁=0: 7→8 wegen Geradenschranke, auch schon bei h=3; h=4 ebenfalls 8. Diagonaler Anstieg allein wegen h=4. Alle Maxima stimmen. |
| 4 — Textvergleich | **nachgerechnet**: vollständige unveränderte Abschnitte exakt identisch; Änderungen nur in den angekündigten Abschnitten. |
| 5 — Skript | **nur gelesen**: Originalquelltext, alle drei Korrekturen vorhanden; **nachgerechnet**: SHA-256 des Originals stimmt, Ergänzungslauf Exitcode 0; **offen**: Original-Exitcode nicht ermittelt, da keine Übertragung in die Python-Laufzeit möglich war. |
