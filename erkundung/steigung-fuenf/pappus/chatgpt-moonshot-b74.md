Außerhalb der Stufen, ungeprüft, kein Status.

# Moonshot B74 – Kompression und Flip-Graph-Suche am binären 79er

**Gerechnet (Programm), negatives Suchergebnis:** kein 74-Produkte-Verfahren gefunden. Beste tatsächlich erhaltene Länge: **75 Produkte über F₂ bei m = 15**. Zwei verschiedene vollständige Zertifikate liegen bei. Beide bestehen nach erneutem JSON-Einlesen alle 180 Matrixeinheitenpaare bzw. 8.100 Brent-Gleichungen; beide bestehen außerdem die unabhängig implementierte ganzzahlige Tensorakkumulation modulo 2. Die Suche liefert weder einen Ausschluss der Länge 74 noch eine Verbesserung der bekannten Obergrenze 5m für m = 15.

Ein konkreter neuer Suchbefund ist die zweite Route: Durch 61 Flips und einen gezielten Plus-Schritt wird der vollständige 79er zu einem 80er verändert. Eine nichtkoordinatenartige Restriktion lässt genau fünf Produkte verschwinden, ohne anschließende Zusammenlegung. Es fehlen weiterhin genau ein Produkt und damit der angestrebte Gewinn gegenüber 5m.

## 1. Lesestand, Eingangsprüfung und Abgrenzung

Repository `Justus42/matmul-rank-n2m`, fester Commit `ba0038d54d90ba070da2875aad9db7e86b252129` (Merge von [PR #1025](https://github.com/Justus42/matmul-rank-n2m/pull/1025)). Nur lesende GitHub-Zugriffe; keine Änderung, kein Push, kein PR, keine Lean-Arbeit.

Gelesen unter `erkundung/steigung-fuenf/pappus/`:

- [chatgpt-fano-f1.md](https://github.com/Justus42/matmul-rank-n2m/blob/ba0038d54d90ba070da2875aad9db7e86b252129/erkundung/steigung-fuenf/pappus/chatgpt-fano-f1.md), Blob `2fa391ce76bc1871a0923491f4af7e3a9710c1e0`.
- [codex-pappus-m1.md](https://github.com/Justus42/matmul-rank-n2m/blob/ba0038d54d90ba070da2875aad9db7e86b252129/erkundung/steigung-fuenf/pappus/codex-pappus-m1.md), Blob `ab35332f286cce44de5ba31576f71554579e5e84`.
- [3x2x16-r79-gf2.json](https://github.com/Justus42/matmul-rank-n2m/blob/ba0038d54d90ba070da2875aad9db7e86b252129/erkundung/steigung-fuenf/pappus/3x2x16-r79-gf2.json), Blob `3dbe585a80a448dc1689a49288b8f0ce3579bd9a`.
- [3x2x17-r84-gf2.json](https://github.com/Justus42/matmul-rank-n2m/blob/ba0038d54d90ba070da2875aad9db7e86b252129/erkundung/steigung-fuenf/pappus/3x2x17-r84-gf2.json), Blob `1075ceb53fb9e0a44996af197b245a54d2d3e85a`.
- [claude/fable-dichte.md](https://github.com/Justus42/matmul-rank-n2m/blob/ba0038d54d90ba070da2875aad9db7e86b252129/erkundung/steigung-fuenf/pappus/claude/fable-dichte.md), §§1–2 und §5.
- [begleitchat-lesenotiz-fable-dichte-bloecke.md](https://github.com/Justus42/matmul-rank-n2m/blob/ba0038d54d90ba070da2875aad9db7e86b252129/erkundung/steigung-fuenf/pappus/begleitchat-lesenotiz-fable-dichte-bloecke.md), §17, Blob `3c5f82e48df3efb5402d16127c78f1121a66aeac`.

Der optionale Text `erkundung/chatgpt-kompression.md` wurde nicht benötigt und nicht gelesen. Der 84er wurde vollständig geparst und an seinen 204 Matrixeinheitenpaaren im Abrufwerkzeug geprüft (0 Fehler); er wurde nicht als Suchstart verwendet. Kein Wiederaufbau zweier Fano-Keime. Der 79er wurde in Hexmasken übertragen und aus diesen inklusive Originalmetadaten bytegenau rekonstruiert. Sein Git-Blob-Hash stimmt mit GitHub überein. Das ist eine Kontrolle der exakten Suchbasis und nicht bloß eine Prüfung eines geometrisch ähnlichen Verfahrens.

| Eingangsprüfung 79er | Ergebnis |
|---|---:|
| Produkte | 79 |
| Matrixeinheitenpaare | 192 |
| Brent-Gleichungen | 9.216 |
| Fehler | 0 |
| Ungerade Koeffizienten in ganzzahliger Tensorakkumulation | 96 |
| Abweichungen vom Sollträger | 0 |

SHA-256 der bytegenauen Eingangs-JSON: `ce5e9d5f50a8953af043b2a003c835d4504919354faee664b4fced3e287d11ef`.

§17 von #1025 ist ein Warnsignal gegen rein lokale Filter: beim Crossnet-Zeugen C sind x = 3 und 16 verkürzte Rang-3-Schnitte mit x = 1 gemessen, während GKS/F4 nach den bisherigen Messungen deutlich weniger Defekte anzeigen. Die dort diskutierte Interpretation als Kopplung um die Achse e₄ ist ausdrücklich noch keine bewiesene Charakterisierung. Für diesen Auftrag habe ich daher weder Gewichte, Fano-Geometrie, Farbtreue noch Rangtypen als Invariante verwendet. Einzige mathematische Invariante ist der vollständige Matrixmultiplikationstensor.

## 2. Restriktion und exakte Suchoperationen

**Hergeleitet und implementiert.** Schreibe die Breite als V = F₂¹⁶, mit der Standardpaarung zwischen rechten Eingabe-Koeffizienten und Ausgabevektoren. Jede Hyperflächenrestriktion (bis auf Basiswahl der Zielbreite) ist durch nichtnull h,k ∈ F₂¹⁶ mit h·k = 1 gegeben: H = ker(h), Komplement ⟨k⟩. Die Projektion im Umgebungsraum ist y ↦ y + k(h·y). Sei p der kleinste Index mit h_p = 1; I hat für j ≠ p die Spalten e_j + h_j e_p, P hat für j ≠ p die Zeilen e_jᵀ + k_j hᵀ. Damit PI = id₁₅. In der JSON-Konvention (U 3×2, V 2×16, W 3×16) wird jeder Term durch

- U unverändert;
- V → V I (Zeilen als Linearformen);
- W → W Pᵀ (Ausgabezeilen als Vektoren)

transformiert. Für A ∈ F₂^{3×2}, B' ∈ F₂^{2×15} entspricht das Einsetzen von B = B' Iᵀ der Abbildung V → V I. Anschließend wird die Ausgabe AB mittels P auf die Breite 15 gebracht, d. h. AB Pᵀ = AB' Iᵀ Pᵀ = AB'. Das folgt unmittelbar aus PI = id. Die Orientierung ist im Code und zusätzlich durch die exakte Matrixeinheitenprüfung kontrolliert.

Nullterme werden entfernt. Für jeden gleichen Faktor x werden die übrigen Faktoren als Matrix M = Σ y_i z_iᵀ behandelt. Gaußelimination auf beiden Seiten liefert eine Rang-eins-Zerlegung der minimalen Länge rank M; alle drei Wahlmöglichkeiten für den festen Faktor werden iteriert, bis keine weitere Reduktion erfolgt. Das enthält gewöhnliche Zusammenlegungen, aber auch lineare Abhängigkeiten über drei und mehr Produkte. Die Auswahl der Basis im Suchcode ist deterministisch; das iterative Gruppenverfahren ist **keine** globale Rangoptimierung.

Flip bei gleichem Faktor x (in beliebiger der drei Positionen):

`x⊗y⊗z + x⊗Y⊗Z = x⊗(y+Y)⊗z + x⊗Y⊗(Z+z)`.

Plus-Schritt: Einen Faktor eines Terms in zwei Summanden zerlegen, wobei einer der neue gemeinsame Faktor mit einem anderen Term ist; vor einer eventuellen Zusammenlegung wird ein echter Flip mit dem anderen Term ausgeführt. Die Zwischengrößen sind beschränkt. Ein Pilotlauf hatte die ungeschickte Reihenfolge Split–Merge (der Split wurde sofort rückgängig gemacht); dieser Pilot ist aus den unten ausgewiesenen Hauptergebnissen ausgeschlossen. Die produktive Reihenfolge ist Split–Flip–Merge. Das Makro in §5 isoliert außerdem geeignete Summanden aus gemeinsamen Faktorgruppen und führt einen Flip quer zu den Gruppen aus. Alle diese Identitäten gelten über F₂ exakt, ohne geometrische Voraussetzungen.

Die Bitdarstellung verwendet Zeilenreihenfolge, niedrige Bits zuerst. Alle Rechnungen verwenden ausschließlich Integer/XOR. Es gibt keine Rundung oder probabilistische Tensoridentitätsprüfung. Die zufällige Auswahl von Suchschritten ist mit `mt19937_64` und festem Seed 741612 reproduzierbar.

## 3. Direkte Suche am unveränderten 79er

**Gerechnet (Programm).** Aus den Originaltermen, paarweisen Faktordifferenzen und Spannen der Gruppen gemeinsamer Faktoren wurden kritische Richtungen erzeugt. Eine Richtung ist dabei die einzige von null verschiedene Zeile eines Rang-eins-Matrixvektors (alle von null verschiedenen Zeilen sind gleich). Das erzeugt Kandidaten, bei denen ein Term verschwindet, zwei Faktoren nach dem Quotienten gleich werden oder ein Gruppenrang sinken kann. Enthalten sind sämtliche 16 Koordinatenrichtungen. Die Liste umfasste 469 mögliche h und 78 mögliche k. Alle kompatiblen Paare dieser beiden Listen wurden geprüft, zusätzlich Zufallskomplemente für einzelne kritische Richtungen und 10.000 zufällige Paare vor der Verträglichkeitsfilterung. Geprüft wurden insgesamt 18.247 kompatible Paare (inklusive möglicher Wiederholungen durch Zufallsauswahl). Keine vollständige Aufzählung aller 65.535 · 32.768 zulässigen h,k.

| Länge nach Entfernung der Nullterme | Anzahl Prüfungen | Länge nach Gruppenreduktion | Anzahl Prüfungen |
|---:|---:|---:|---:|
| – | – | 75 | 121 |
| 76 | 49 | 76 | 2.057 |
| 77 | 516 | 77 | 1.180 |
| 78 | 1.655 | 78 | 4.133 |
| 79 | 16.027 | 79 | 10.756 |
| Gesamt | 18.247 | Gesamt | 18.247 |

Alle 121 Paare mit reduziertem Rang 75 sind verschieden und in `near.txt` abgelegt. Das beste Ergebnis wurde erstmals bei h = k = 0x0002 gefunden. Das ist das Löschen der zweiten Breitenkoordinate (Index 1 bei nullbasierter Nummerierung).

### 3.1 Exakte Restriktions- und Reduktionsfolge des ersten 75ers

Ausgangspunkt ist die bytegenau kontrollierte 79er-JSON. Die folgenden Hexmasken sind die gepackten Matrizen nach Restriktion auf m = 15. I und P bestehen aus den Standardvektoren bzw. -formen mit Ausnahme von e₁ (nullbasierte Nummerierung). Es ist kein Flip nötig.

1. Originalprodukt Nummer 17 (nullbasiert) hat nach der Restriktion W = 0. Entfernen: 79 → 78.
2. Fester U = `0x4`, gleicher V = `0x8001`: W = `0x7211e023ec5` und W = `0x28005800a` per XOR zusammenfassen: 78 → 77.
3. Fester U = `0xc`, gleicher V = `0x8000`: W = `0x3c00f801e` und W = `0x80011` per XOR zusammenfassen: 77 → 76.
4. Fester V = `0xc`: Die drei U-Masken `0x3f`, `0x11`, `0x2e` erfüllen `0x3f = 0x11 XOR 0x2e`. Entferne den Term mit U = `0x3f`, W = `0xc80110023` und addiere diesen W-Faktor zu den beiden Termen mit U = `0x11` bzw. `0x2e` (deren vorherige W-Masken sind `0x280110023` und `0x2800d001b`). 76 → 75.

Dies ist eine exakte, auch unabhängig in Python nachvollzogene Reduktion, nicht bloß eine Zählung von Kollisionen. `best15.hex` und `3x2x15-r75-gf2.json` sind das Ergebnis. Der Python-Prüfer vergleicht seine rekonstruierte Zerlegung termweise mit dem C++-Resultat.

## 4. Flip-Suche am vollständigen Tensor der Breite 16

**Gerechnet (Programm).** 15.000 erzeugte und überprüfte Zwischenverfahren der Breite 16; bei jedem wurde die Restriktion auf das bisher beste h,k und auf weitere adaptive Richtungspaare getestet. Regelmäßig Neustart beim Original. Die Suche bewertet die Länge **nach** Restriktion und Gruppenreduktion, nicht nur die vorangehende Länge. Sie lässt Zwischenlängen bis 82 zu. 118.038 tatsächlich ausgeführte kompatible Restriktionen; 14.917 davon landen nach Reduktion bei 75, keine bei 74. Hier werden Ausführungen gezählt, nicht paarweise verschiedene Tensorzerlegungen. Die Breite-16-Kandidaten wurden jeweils gegen den vollständigen Solltensor geprüft; die Restriktionsformel und die Reduktionsschritte erhalten die Identität algebraisch.

| Länge vor Restriktion | Anzahl Breite-16-Kandidaten |
|---:|---:|
| 79 | 10.760 |
| 80 | 3.436 |
| 81 | 736 |
| 82 | 68 |

| Länge | Nach Nullterm-Entfernung | Nach Gruppenreduktion |
|---:|---:|---:|
| 75 | 2 | 14.917 |
| 76 | 648 | 18.753 |
| 77 | 4.960 | 9.895 |
| 78 | 34.585 | 37.643 |
| 79 | 57.405 | 27.761 |
| 80 | 16.842 | 7.594 |
| 81 | 3.370 | 1.372 |
| 82 | 226 | 103 |
| Gesamt | 118.038 | 118.038 |

### 4.1 Zweiter expliziter 75er: fünf Nullterme nach einem Plus-Schritt

Besonders interessant sind die zwei Restriktionen, bei denen unmittelbar nach Nullterm-Entfernung bereits 75 Produkte stehen. Den ersten dieser beiden Fälle habe ich vollständig gesichert:

- Start: Original-79er in Originalreihenfolge.
- Folge: `raw75-path.txt` enthält die vollständigen 61 Flips, einen Split-Flip und die 62 darauf folgenden deterministischen Merge-Schritte. Die Folge verwendet nullbasierte Indizes in der jeweils aktuellen Liste. Der Plus-Schritt liegt früh in der Folge. Nach den ersten drei Merge-Schritten ist die Länge 79, nach den nächsten 59 die Länge 80. `raw75-before16.hex` ist das vollständige Endverfahren vor Restriktion.
- Nichtkoordinatenartige Restriktion: h = `0x3` = e₀ + e₁, k = `0x2` = e₁. Die Hyperfläche ist x₀ = x₁; I hat die Spalte e₀ + e₁ für j = 1 und sonst e_j (j ≥ 2). P hat die Zeile e₀ᵀ für j = 1 und sonst e_jᵀ (j ≥ 2). PI = id. In der nach dem letzten Flip/Merge vorliegenden Liste verschwinden die Produkte mit Indizes 17 (W = 0), 24, 31, 64, 79 (je V = 0).
- 80 → 75 allein durch Nullterm-Entfernung. Kein nachträglicher Gruppenranggewinn erforderlich. `raw75-after15.hex` sowie `3x2x15-r75-gf2-flip.json` sind das Resultat.

Unabhängige Python-Reproduktion prüft nach **jedem** der 124 Zeilenschritte der Folge den vollständigen Breite-16-Tensor und vergleicht beide Endlisten termweise. Danach erneut vollständige JSON-Prüfung bei Breite 15. Es handelt sich nicht um das bloße Umbenennen der ersten Zertifikatsdatei: die Rangtypen sind deutlich verschieden (s. §7).

## 5. Gezielte Suche bei 75: Flips, Gruppenbasiswechsel und gekoppelte Defekte

### 5.1 Exakte lokale Nachbarschaft aller 121 direkten Kandidaten

**Gerechnet (Programm).** Jede der 121 direkten Restriktionen mit 75 Produkten wurde normalisiert. Für jedes Produktpaar mit gemeinsamem Faktor wurden die vier orientierten Flip-Varianten (beide Reihenfolgen, beide Wahlmöglichkeiten für die anderen Faktoren) und danach die volle Gruppenreduktion geprüft. Das sind 40.136 ausgeführte Ein-Flip-Varianten einschließlich eventuell symmetriegleicher Varianten. Alle enden bei 75. Dies ist ein vollständiger Test dieser speziellen Ein-Schritt-Nachbarschaft der 121 normalisierten Ausgangslisten; keine Aussage über beliebig viele Flips oder andere Startzerlegungen.

### 5.2 Exakte Prüfung beliebiger Gruppenbasiswechsel vor einer Verschmelzung

**Hergeleitet.** Für eine Gruppe gleichen Faktors x sei M = Σ y_i z_iᵀ bereits von minimaler Länge r = rank M. Dann sind die y_i und z_i jeweils unabhängig. Schreibe y = Σ a_i y_i und z = Σ b_i z_i. Ein Rang-eins-Term y⊗z kann genau dann als Summand einer Zerlegung der Länge r von M erzwungen werden, wenn y und z in den jeweiligen Spannräumen liegen und a·b = 1. Denn in den beiden Basen ist M durch I_r dargestellt, und der Rang von I_r + a bᵀ ist r−1 genau bei a·b = 1. Somit können zwei Gruppen unterschiedlichen festen Faktors durch Rang-eins-Basiswechsel und anschließende Zusammenlegung genau dann ein Produkt sparen, wenn sie ein Paar y,z in den beiden gemeinsamen Spannräumen besitzen, das in **beiden** Gruppen diese Paarungsbedingung erfüllt. Die beiden herausgelösten Terme ergeben (x+x')⊗y⊗z.

**Gerechnet (Programm).** Test für alle 121 direkten 75er, über alle drei Wahlmöglichkeiten für den festen Faktor: 713.541 Gruppenpaar-Prüfungen. Nicht einmal ein Paar von gleichzeitig gemeinsamen nichtnull y- und z-Vektoren wurde gefunden (`commonLR=0`). Also ist hier die unmittelbare Gruppenverschmelzung auch nach beliebigen Basiswechseln innerhalb zweier solcher Gruppen blockiert. Die Prüfung umfasst die auftretenden Gruppen vollständig; die implementierte Sicherheitsgrenze von 15 Termen je Gruppe greift bei den 75er-Ausgangslisten nicht.

Diese Aussage ist lokal zur jeweiligen **Gruppenzerlegung**, nicht eine Untergrenze für den Tensorrang. Sie schließt insbesondere keine längeren Kreuz-Flips, neuen Gruppenzuschnitt oder Plus-Schritte aus. Bei der ersten 75er-Liste gibt es beispielsweise bei festem U genau ein Paar von Gruppen mit nichttrivialem Schnitt der V-Spannen, aber kein Paar mit nichttrivialem Schnitt der W-Spannen. Der vollständige 79er hat in seiner Original-U-Gruppierung weder solche V- noch W-Schnitte.

### 5.3 Breitere Flips bei m = 15

**Gerechnet (Programm).** 100.000 Mutationsiterationen, rotierende Neustarts aus allen 121 direkten Kandidaten, echtes Split-Flip-Merge, Zwischenlängen höchstens 78. Bei den hier gezählten 100.000 Endlisten (nach der jeweils angewendeten Normalisierung) ist die beste Länge 75. 8.551 Plus-Versuche; 8.134 überlebende Erhöhungen der Listenlänge im unmittelbar darauf folgenden Merge-Schritt, relativ zur Länge des Ausgangszustands der betreffenden Iteration. Dies sind Ereigniszähler, nicht verschiedene Zerlegungen.

| Endlänge | Anzahl |
|---:|---:|
| 75 | 9.253 |
| 76 | 11.776 |
| 77 | 18.519 |
| 78 | 60.452 |

### 5.4 Makro-Flips quer zu Gruppen

Anstelle vieler blind gewählter Binnen-Flips werden zwei Gruppen mit nichttrivialem Schnitt eines der anderen Spannräume ausgewählt. Ein gemeinsamer nichtnull Vektor y wird herausgelöst; je Gruppe wird ein Dualvektor z mit Paarung 1 gewählt. Die verbleibende Gruppensumme wird auf Rang r−1 normalisiert. Damit ist ein Flip entlang des bisher nicht gemeinsamen Faktors y möglich. Die Methode erfasst gezielt Basiswechsel, die neue gemeinsame Faktoren ermöglichen, und ändert den Zuschnitt der U-, V-, W-Gruppen.

**Gerechnet (Programm).** 50.000 Iterationen (einschließlich nicht möglicher Makros und übersprungener Fälle), 21.522 tatsächlich ausgeführte Makro-Flips, 8.994 Plus-Versuche. 41.325 überprüfte Endlisten nach der Längenfilterung:

| Endlänge | Anzahl |
|---:|---:|
| 75 | 12.123 |
| 76 | 14.582 |
| 77 | 8.767 |
| 78 | 5.853 |

2.470 zusätzliche exakte Gruppenverschmelzungstests an 75er-Listen mit 14.563.827 Gruppenpaar-Prüfungen; erneut `commonLR=0`. Kein 74er. Die Suchstrategie begrenzt die Länge, prüft den vollständigen Tensor und verwendet keine Pappus-spezifischen Filter. Sie ist heuristisch, nicht vollständig.

### 5.5 Zusätzlicher direkter Scan auf gekoppelte Gruppenverschmelzung

Als von der Zufallssuche unabhängige Erweiterung wurden die U-Gruppen des Original-79ers betrachtet. Für jedes Paar verschiedener U-Gruppen wurden *alle* nichtnull V-Vektoren der beiden V-Spannen und ebenso alle W-Vektoren der beiden W-Spannen paarweise verglichen. Da die ursprünglichen Spannräume paarweise disjunkt sind, kann ein gemeinsamer V-Vektor im Quotienten nur entstehen, wenn seine beiden Urbilder eine Rang-eins-Differenz mit Zeilenrichtung h besitzen; entsprechend für W und k. Für jedes Gruppenpaar werden alle kompatiblen Produkte dieser beiden Richtungslisten gebildet. Das erfasst die notwendigen Kandidaten für gemeinsame V- und W-Faktoren in zwei projizierten ursprünglichen U-Gruppen, auch wenn sie in der ursprünglichen Liste nicht als einzelne Terme vorkommen.

**Gerechnet (Programm):** 129 Gruppenpaare mit beiden Richtungslisten nichtleer, insgesamt 2.297 verschiedene h, 373 verschiedene k und 14.626 verschiedene kompatible h,k-Paare innerhalb dieses gezielten Scans. Normalisierung aller 14.626 Restriktionen und wiederholte Gruppenbasis-Verschmelzung über alle drei Achsen:

| Länge | Vor zusätzlicher Gruppenverschmelzung | Danach |
|---:|---:|---:|
| 75 | 4 | 4 |
| 76 | 1.337 | 1.337 |
| 77 | 93 | 93 |
| 78 | 1.380 | 1.384 |
| 79 | 11.812 | 11.808 |

94.418.083 Gruppenpaar-Prüfungen; 12.247 gemeinsame y,z-Paarungen wurden getestet, davon vier mit beiden erforderlichen ungeraden Paarungen. Diese vier wirklichen Verschmelzungen führen von 79 auf 78. Keine Verbesserung bei 75 oder 76. Die 14.626 Paare sind intern verschieden; sie können sich mit §3 überschneiden und dürfen nicht als zusätzliche paarweise verschiedene Punkte zum dortigen Zähler addiert werden.

## 6. Zertifikatsprüfung (zwei unabhängige Implementierungen)

| JSON | m | Produkte | Matrixeinheitenpaare | Brent-Gleichungen | Fehler | Ungerade Sollkoeffizienten | Abweichungen |
|---|---:|---:|---:|---:|---:|---:|---:|
| 3x2x16-r79-gf2.json | 16 | 79 | 192 | 9.216 | 0 | 96 | 0 |
| 3x2x15-r75-gf2.json | 15 | 75 | 180 | 8.100 | 0 | 90 | 0 |
| 3x2x15-r75-gf2-flip.json | 15 | 75 | 180 | 8.100 | 0 | 90 | 0 |

Der unabhängige Python-Prüfer arbeitet nach erneuter JSON-Deserialisierung mit Koeffizientenmatrizen. Prüfung 1: Auswertung aller Matrixeinheitenpaare und Vergleich jeder Ausgabekoordinate. Prüfung 2: ganzzahlige Akkumulation aller äußeren Produkte mit anschließender Paritätsreduktion, Vergleich des kompletten ungeraden Trägers mit dem Sollträger. Das C++-Suchprogramm benutzt darüber hinaus einen getrennten bitgepackten Matrixeinheitenprüfer. Für den ersten 75er hat die ganzzahlige Akkumulation 2.756 von null verschiedene Koeffizienten vor Reduktion mod 2, für den zweiten 3.460. Jeweils exakt 90 bleiben ungerade.

SHA-256:

- `3x2x15-r75-gf2.json`: `5df69fe46dac626cc6ba931fa428a26715d817b7d7d73e46b555e349c4344fba`
- `3x2x15-r75-gf2-flip.json`: `b2ab7e2692cd279c48b30538de9e03da59d32a1f90b329fc858268deebfe19d9`

Das Format ist Repo-Format Version 1, n = 3, k = 2, m = 15, rank = 75, ring = `GF(2)`, Produkte u, v, w mit Koeffizientenstrings. Die beiden JSON sind Obergrenzen-Zertifikate, keine Minimalitätszertifikate.

## 7. Rangtypen der tatsächlich erhaltenen Verfahren

Die Tripel bezeichnen die Matrixränge von U (3×2), V (2×m), W (3×m), nicht Tensorränge. Alle über F₂ exakt berechnet.

| (rank U, rank V, rank W) | Ausgang 79 | Erste Restriktion vor Reduktion (78) | Erster 75er | Zweiter 75er (Flip) |
|---|---:|---:|---:|---:|
| (1,1,1) | 13 | 14 | 16 | 4 |
| (1,1,2) | 25 | 26 | 24 | 21 |
| (1,1,3) | 24 | 21 | 18 | 21 |
| (1,2,1) | 0 | 0 | 0 | 4 |
| (1,2,2) | 0 | 0 | 0 | 5 |
| (1,2,3) | 0 | 0 | 0 | 3 |
| (2,1,1) | 0 | 0 | 1 | 0 |
| (2,1,3) | 0 | 1 | 0 | 1 |
| (2,2,1) | 0 | 2 | 2 | 1 |
| (2,2,2) | 12 | 10 | 10 | 10 |
| (2,2,3) | 5 | 4 | 4 | 5 |
| Gesamt | 79 | 78 | 75 | 75 |

Insbesondere treten im zweiten 75er zwölf Produkte vom Typ (rank U, rank V) = (1,2) auf. Der 80er vor dessen Restriktion hat neun verschiedene Tripeltypen: (1,1,1):4, (1,1,2):19, (1,1,3):27, (1,2,1):4, (1,2,2):5, (1,2,3):3, (2,1,2):1, (2,2,2):11, (2,2,3):6. Dies zeigt, dass die Suche die originale Rangtypstruktur tatsächlich verlassen hat und sie nicht lediglich in der Definition nicht fordert.

## 8. Reproduktion, Dateien und Abbruch

Ausführbare, eigenständige Begleitdateien:

- `search.cpp`: C++17-Suchprogramm, ganzzahlige GF(2)-Operationen, fester Zufallsseed. Enthält direkte Suche, adaptive Breite-16-Suche, Breite-15-Mutationen, Ein-Flip-Nachbarschaften, Gruppenbasis-Verschmelzung, Makro-Flips und `crossdirect`-Scan.
- `seed79.hex`: Original-79er, je Zeile drei gepackte Hexmasken in Originalreihenfolge.
- `verify.py`: unabhängiger Prüfer, bytegenaue Eingangsrekonstruktion, direkter Kompressions-Replay und Replay der vollständigen Flipfolge.
- `run.sh`: vollständige Befehlsfolge der ausgewiesenen Hauptläufe. Keine Abhängigkeit von GitHub oder externen Bibliotheken, sobald das Paket vorliegt.
- `near.txt`, `best.txt`, `best15.hex`, `best16.hex`, `raw75-path.txt`, `raw75-before16.hex`, `raw75-after15.hex`: Suchzeugen und Replays.
- `direct.log`, `walk16-plus.log`, `neighbors.log`, `multi15.log`, `macro15.log`, `crossdirect.log`, `verify.log`: Rohprotokolle der berichteten Hauptläufe.
- Die zwei resultierenden JSON-Zertifikate und das originalgetreu rekonstruierte 79er-Zertifikat.

Befehle (im Paketordner):

```sh
g++ -O3 -std=c++17 search.cpp -o search
./search . direct
./search . walk16 15000
./search . neighbors 0
./search . multi15 100000
./search . macro15 50000
./search . crossdirect 0
python3 verify.py
```

Bei unverändertem Lauf reproduziert die feste Zufallsfolge die obigen Protokolle und den vollständigen Pfad zum zweiten 75er. Für alle Masken sind die Bit 0/1-Konventionen in `verify.py` explizit implementiert. `raw75-path.txt`: `flip i j f b c` bedeutet, dass die Faktoren in Position f (0=U,1=V,2=W) übereinstimmen und die Faktoren b bzw. c der beiden Terme wie in §2 addiert werden; `splitflip i f z j l b c` spaltet zuerst den Faktor f am Index i mit dem Hexwert z, hängt einen Term an und flippt anschließend die Indizes j,l. `merge` bedeutet deterministische Nullterm-Entfernung und Zusammenlegung gleicher Faktorpaare in Listenreihenfolge. Der abschließende Restriktionsparameter steht in der ersten Zeile des Pfads. Der Python-Replay prüft alle einzelnen Zustände und stimmt mit den abgelegten Maskenlisten überein.

**Abbruch:** Die Rechnung wurde innerhalb des verfügbaren interaktiven Ausführungsbudgets in mehreren tatsächlich abgeschlossenen Läufen ausgeführt. Die zulässigen zwei Stunden wurden nicht ausgeschöpft. Das Ende ist durch das verfügbare Ausführungsbudget und die nach den genannten Läufen unveränderte Bestlänge bedingt, nicht durch einen mathematischen Vollständigkeitsausschluss. Die gemessenen Zähler beziehen sich auf abgeschlossene Läufe; keine Hintergrundarbeit, kein später versprochenes Resultat. Kein 74er-JSON angelegt, weil kein 74er existiert, der in diesem Lauf gefunden und geprüft wurde. Die Richtungssuche außerhalb der gezielten Kandidatenfamilien und der Flip-Graph jenseits der geprüften Ein-Schritt-Nachbarschaften bleiben unvollständig. Die Langläufe sind durch ihre Iterationszahlen statt durch eine Laufzeit festgelegt.

## 9. Schlussfolgerung für B74

**Gerechnet:** 75 ist von dem vollständigen binären 79er auf zwei deutlich verschiedene Arten erreichbar; ein expliziter 80er-Umweg führt zu fünf Nulltermen bei einer echten allgemeinen Hyperflächenrestriktion. Der zusätzliche Gewinn gegenüber 5m bleibt aus. Die aktuelle globale binäre Obergrenze aus dem 79er bei m = 16 wird dadurch nicht verbessert.

**Hergeleitet:** Der gemeinsame Rang-eins-Summand zweier minimaler Gruppenzerlegungen lässt sich mit einer exakten Paarungsbedingung prüfen. Alle 121 direkten 75er und die untersuchten weiteren 75er scheitern in den gemessenen Gruppenpaar-Prüfungen schon am gleichzeitigen Schnitt beider Faktor-Spannen. Ein weiterer gewöhnlicher Flip plus unmittelbare Gruppenreduktion reicht bei diesen 121 Ausgangslisten ebenfalls nicht.

**Offen:** Ob ein längerer gruppenübergreifender Pfad, ein größerer Plus-Umweg, andere nicht untersuchte Restriktionen oder ein Verfahren ganz außerhalb dieser erreichbaren Komponente den fehlenden Rang-eins-Term einsparen kann. Insbesondere keine Aussage `R_F₂(⟨3,2,15⟩) ≥ 75`, keine Klassifikation des Flip-Graphen und kein Statusgewinn für die Einreichung. Kein zusätzlicher Fano-Keim-Suchauftrag wurde begonnen.
