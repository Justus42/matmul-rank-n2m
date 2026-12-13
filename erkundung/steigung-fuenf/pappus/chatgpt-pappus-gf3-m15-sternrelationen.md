Außerhalb der Stufen, ungeprüft, kein Status.

# GF(3), m = 15: zusätzliche Sternrelationen des 74-Produkte-Blocks

Private Übergabe, 13.12.2026. Nur der vorhandene `compact`-Block; keine Änderung am Repo, kein Lean, keine Suche nach Verfahren.

**Ergebnis:** Genau ein Stern hat einen eindimensionalen Zusatzquotienten, nämlich Farbe A am Punkt (0,0,1). Ein Vertreter ist `s_5 + s_14` in den formalen Koordinaten. Diese Relation ist die ausdrücklich vorgenommene Zeilenidentifikation zwischen zwei C7-1-Kopien. Sie ist **nicht** aus den übrigen ursprünglichen Sternrelationen ableitbar. Mit der vollen Relation steigt der Relationsrang von 16 auf 17, der Schlupfmatrixrang von 30 auf 32; der erste Eckraum verliert genau eine Dimension. Die Bedingungen A1/A2 bzw. Z1/Z2 gelten für den vorhandenen Block exakt. Ein rangbasierter Filter für einen *vorab spezifizierten zusätzlichen Sternquotienten* folgt; ohne zusätzliche Quotientendaten ist der Fund keine Vorhersage aus den ursprünglichen Gewichten allein.

## 1. Exakt gerechnet

### 1.1 Quellen, Version und ursprüngliche Markierung

Gelesener, festgehaltener Commit: [`03dc7bf4cc66357ca149d278d7c73ea1ad9c1cd3`](https://github.com/Justus42/matmul-rank-n2m/commit/03dc7bf4cc66357ca149d278d7c73ea1ad9c1cd3), Merge von PR #1053 auf main. Bewusst dieser reproduzierbare Snapshot, nicht die Behauptung, er sei der aktuelle HEAD.

Alle folgenden Pfade beginnen mit `erkundung/steigung-fuenf/`; Links sind auf diesen Commit fixiert.

| Datei | Git-Blob-SHA / genaue Zuordnung |
|---|---|
| [`pappus/claude/fable-kernsatz.md`](https://github.com/Justus42/matmul-rank-n2m/blob/03dc7bf4cc66357ca149d278d7c73ea1ad9c1cd3/erkundung/steigung-fuenf/pappus/claude/fable-kernsatz.md) | `bed50b8d472186f323745cd1b12d01a5c58afd79`; §§1–3, 6 |
| [`pappus/3x2x15-r74-gf3.json`](https://github.com/Justus42/matmul-rank-n2m/blob/03dc7bf4cc66357ca149d278d7c73ea1ad9c1cd3/erkundung/steigung-fuenf/pappus/3x2x15-r74-gf3.json) | `88102ae1aea79efbdc39cbff0c668d3175b78c6d`; `format_version: 1`, `id: 3x2x15-r74-gf3`, `ring: GF(3)`, `rank: 74`, origin `codex-schlupfsuche.py, C7-1`, method `compact`, created `2026-12-12`, Codex |
| [`codex-schlupfsuche.py`](https://github.com/Justus42/matmul-rank-n2m/blob/03dc7bf4cc66357ca149d278d7c73ea1ad9c1cd3/erkundung/steigung-fuenf/codex-schlupfsuche.py) | `e23dfea2902e44c19289ef77bfe10682333e9df1`; `seeds`, `stack`, `identify`, `search`, `complete` |
| [`codex-schlupfsuche.md`](https://github.com/Justus42/matmul-rank-n2m/blob/03dc7bf4cc66357ca149d278d7c73ea1ad9c1cd3/erkundung/steigung-fuenf/codex-schlupfsuche.md) | `d60763ccc83591d68a7326e43bd557afa7969188`; Abschnitt „Stapeln und Verbinden“, Zeilenrelation |
| [`codex-epsilon.md`](https://github.com/Justus42/matmul-rank-n2m/blob/03dc7bf4cc66357ca149d278d7c73ea1ad9c1cd3/erkundung/steigung-fuenf/codex-epsilon.md) | `d7a5ea4a13b36e7ab9a369c25f690804210363e8`; zweiter HIT für F 3, 8 Terme |
| [`codex-epsilon.py`](https://github.com/Justus42/matmul-rank-n2m/blob/03dc7bf4cc66357ca149d278d7c73ea1ad9c1cd3/erkundung/steigung-fuenf/codex-epsilon.py) | `5389f3744f9092a63700ee8fbb0f2c1b8f68641e`; `candidate`, `pappus` |
| [`pappus/chatgpt-t1-t2-dichte-bloecke.md`](https://github.com/Justus42/matmul-rank-n2m/blob/03dc7bf4cc66357ca149d278d7c73ea1ad9c1cd3/erkundung/steigung-fuenf/pappus/chatgpt-t1-t2-dichte-bloecke.md) | Abschnitt zum exakt gleichen Git-Blob des 74ers; bestätigt Stern 1:001 und strikte Inklusion |

Zuordnung zu §6: Fable nennt m=15 über GF(3) ohne Dateiname. Der Konstruktor und der frühere T1-Bericht bezeichnen denselben 74er, letzterer mit demselben Blob und genau einem abweichenden Stern. Im Verzeichnis liegt genau ein `3x2x15-r74-gf3.json`; `gf32` ist nicht GF(3). Dies ist damit die belegte Zuordnung. Kein Rückschluss der Sternmarkierung aus einer unmarkierten Brent-Liste: `Field.candidate` gruppiert nach `(j,x)` (Farbe, projektiver Punkt) und setzt eine Summe pro farbigem Punkt. `stack` behält die linken Rahmen, trennt die rechten Koordinaten der zwei Kopien. Die zwei ursprünglichen Gewichte sind daher die Kopienindikatoren (1,0) und (0,1). Für den gemeinsamen farbigen Stern bleiben beide Summen separat. Die Gruppierung entspricht genau T1. Es werden keine neuen geometrischen oder sonstigen Marken eingeführt.

Die ursprünglichen acht Zeilen aus C7-1 (Dateizeilen mit 0–7, hier t=1–8) sind:

```
t  g   h   rho       s
1  100 010 10000100  10022122
2  100 212 00100001  21110001
3  100 111 00001000  02201210
4  001 020 20000000  02020000
5  001 121 00200000  01000000
6  001 222 00002000  00010000
7  102 020 00000200  00000020
8  102 121 00000002  00000010
```

Kopie 2 hat t=9–16 und dieselben linken Rahmen. Die rechten Zeilen werden in getrennte Acht-Koordinaten-Blöcke eingebettet. Der Konstruktor setzt die Zeile q=e_2+e_12 (Indizes hier ab 1) gleich null: Rechtsmultiplikation mit einer 16×15-Matrix K, deren Spalten die standardmäßig per RREF gewählte Nullraumbasis von q bilden. Die 16 Dimensionen vor dieser Identifikation sind nur der Zwischenraum desselben 74er-Baus, kein weiterer untersuchter Block.

**Eigene exakte Versionsprüfung:** Aus diesen acht Rohzeilen, `stack` und `identify` unabhängig rekonstruiert. Alle 16 Paare linker und rechter Eingangsmatrizen stimmen eintragsgenau mit den ersten 16 Produkten des oben genannten JSON-Blobs überein (96 linke und 480 rechte Einträge). Zusätzlich die gesamte gespeicherte Brent-Liste unabhängig in ganzzahliger Arithmetik modulo 3 geprüft: 8.100 skalare Koeffizienten, null Abweichungen. Die Ausgabematrizen wurden nicht für die Rekonstruktion oder Sternwahl benutzt. Keine erneute Suche oder Ausführung des Suchteils von Codex' Skript.

### 1.2 Formale Räume und vollständige Relationen

Alle Rechnungen über GF(3), `2 = -1`. Setze ℓ=16. Im formalen Raum V=GF(3)^32 seien `r_t,s_t` die zwei Einheitsvektoren je Term, in der Reihenfolge `(r_1,s_1,...,r_16,s_16)`. Sie stehen für die formalen ρ- bzw. s-Koordinaten, nicht schon für die rechten Zeilen des Zertifikats. Definiere die farbigen Eckvektoren

- f_{t,A}=s_t,
- f_{t,B}=-r_t,
- f_{t,C}=r_t-s_t.

Dann f_{t,A}+f_{t,B}+f_{t,C}=0. Je Stern c mit Termmenge T_c sei F_c=span{f_{t,c}: t∈T_c}; diese Vektoren sind unabhängig. Für j=1,2 bezeichne S_{c,j} die Summe der f_{t,c} mit t in Kopie j. Setze

```
N_c^0 = span(S_{c,1}, S_{c,2})
N^0   = sum_c N_c^0
```

`N_c^0` ist das N_c aus dem *ursprünglichen* Gewichtssystem gemäß Satz B. Es darf nicht mit dem tatsächlichen lokalen Nullraum verwechselt werden, der im T1-Bericht ebenfalls N_c heißt. Dieser heißt hier `N_c^sat = N ∩ F_c`.

Sei Φ0 die 16×32-Matrix der rechten Zeilen vor der Identifikation (Spalten r_t,s_t). Sei Φ=K^T Φ0 die 15×32-Matrix danach. Exakt:

```
rank Φ0 = 16, rank Φ = 15
rank N^0 = 16, ker Φ0 = N^0
N = ker Φ, dim N = 17
v = s_5 + s_14
Φ0 v = e_2 + e_12 != 0, Φ v = 0
N = N^0 ⊕ span(v).
```

Die Matrix R0 hat die 18 Zeilen S_{c,j}. Alle 18 sind in §1.3 durch die Termlisten und Vorzeichen vollständig spezifiziert. Ihre zwei Abhängigkeiten sind je eine Gesamtsumme über alle Sterne einer Kopie. Streiche die beiden Zeilen S_{A:001,j}; die übrigen 16 Zeilen sind eine Basis von N^0 (Rang nachgerechnet). Fügt man v hinzu, erhält man eine explizite Basis von N. Damit ist der Gesamtrelationenraum vollständig angegeben, nicht bloß sein Rang.

### 1.3 Alle neun Sternräume und Quotienten

Punktvektoren projektiv normiert (erste Nichtnullkoordinate 1). Die ursprünglichen Termnummern des ersten Seeds plus die zweite Kopie bestimmen die folgenden Mengen. Je Zeile der Tabelle ist F_c die Basis der entsprechenden f-Vektoren auf genau diesen Termen. Die lokale Basis besteht stets aus der Summe über die erste und der Summe über die zweite angegebene Teilmenge. Somit sind auch sämtliche N_c^0 explizit gegeben.

| Stern c | T_c (Kopie 1 ; Kopie 2) | dim F_c | dim N_c^0 | dim(N ∩ F_c) | Zusatzdimension |
|---|---|---:|---:|---:|---:|
| A:001 | 4,5,6 ; 12,13,14 | 6 | 2 | 3 | **1** |
| A:100 | 1,2,3 ; 9,10,11 | 6 | 2 | 2 | 0 |
| A:102 | 7,8 ; 15,16 | 4 | 2 | 2 | 0 |
| B:010 | 1,4,7 ; 9,12,15 | 6 | 2 | 2 | 0 |
| B:111 | 3,6 ; 11,14 | 4 | 2 | 2 | 0 |
| B:121 | 2,5,8 ; 10,13,16 | 6 | 2 | 2 | 0 |
| C:012 | 2,4 ; 10,12 | 4 | 2 | 2 | 0 |
| C:110 | 1,6,8 ; 9,14,16 | 6 | 2 | 2 | 0 |
| C:122 | 3,5,7 ; 11,13,15 | 6 | 2 | 2 | 0 |
| Summe | | 48 | 18 | 19 | 1 |

Berechnung je Stern: B_c ist die Matrix mit den f_{t,c} als Zeilen. Dann ist der Koeffizientenraum von N ∩ F_c gleich ker(Φ B_c^T). Die Nullräume wurden vor und nach der Identifikation separat gerechnet; vor ihr hat jeder Stern exakt die zwei lokalen Relationen. Nach ihr besitzt nur A:001 eine weitere.

Am Stern A:001, Reihenfolge (4,5,6,12,13,14), ist

```
N_c^0:    111000, 000111
N_c^sat:  111000, 000111, 010001
Quotient: [010001], dim=1.
```

Der letzte Vektor ist v, Träger {5,14}. Eine durch die Nullraumbasisrechnung unmittelbar erhaltene Alternative ist `020110` mit Träger {5,12,13}, also v'=2s_5+s_12+s_13. Es gilt `v'=2v+S_{A:001,2}`. Die Basis stimmt mit der im früheren T1-Bericht ausgegebenen Basis des tatsächlichen lokalen Codes überein; hier wird sie erstmals aus den ursprünglichen Konstruktionsdaten erklärt.

### 1.4 Entsteht die Zusatzrelation aus anderen Sternen?

**Nein, nicht aus den ursprünglichen oder den gesättigten Relationen der anderen acht Sterne.** Die vom Auftrag nahegelegte Herkunft trifft für den 74er nicht zu. Jeder andere Stern hat N_d^sat=N_d^0, und die Bilder aller dieser Relationen unter Φ0 verschwinden. Dagegen Φ0 v=q≠0. Jeder Vertreter der nichttrivialen Quotientenklasse hat ein von null verschiedenes Vielfaches von q als Bild. Auch eine Mischung mit den zwei alten Relationen am eigenen Stern hilft nicht. Der Rang der 16 Zeilen aller anderen Sterne ist 16, nach Anhängen von v 17. Es existiert somit keine rein sternübergreifende Darstellung des Zusatzgenerators.

Die tatsächliche Entstehung ist im Bauplan ausdrücklich vorgegeben. Im alten rechten Raum gilt `s_5=e_2` und `s_14=e_12`. `identify` setzt deren Summe gleich null. Es ist eine neue, am gemeinsamen A-Stern lokalisierte Quotientenrelation, keine versteckte Folge der alten Summen.

Man kann allerdings zeigen, wie der alternative Vertreter v' durch Hinzunahme der *anderen* Sternrelationen aus dem explizit gesetzten v entsteht:

```
v' = 2v + S_{A:001,2}
   = 2v - (S_{A:100,2}+S_{A:102,2}
           +S_{B:010,2}+S_{B:111,2}+S_{B:121,2}
           +S_{C:012,2}+S_{C:110,2}+S_{C:122,2}).
```

Für t=9,10,11,15,16 treten jeweils alle drei farbigen Vektoren auf und heben sich auf: s_t-r_t+(r_t-s_t)=0. Für t=12,13,14 fehlt die A-Summe; die B- und C-Beiträge addieren sich zu -s_t. Mit dem äußeren Minus bleiben s_12+s_13+s_14. Zusammen mit 2v=2s_5+2s_14 hebt sich s_14 wegen 1+2=0 auf. Übrig bleibt 2s_5+s_12+s_13. Das erklärt den Wechsel des Vertreters, **nicht** die Entstehung der neuen Quotientenklasse aus anderen Sternen. Die Zusatzrelation selbst muss ausdrücklich hinzukommen.

### 1.5 Dimensions- und Rangprüfung

Bezeichnungen nach Fable §3: η_t=g_t×h_t, Ψ(R) entsteht durch Multiplikation jeder Spalte von R mit der Normale ihres Terms (drei Zeilen je Relationszeile). Für den gesättigten Raum wird R aus einer beliebigen Basis von N aufgebaut. Da die Operation in den Relationszeilen linear ist, ist der Rang von Ψ basisunabhängig. `U` ist die Summe der drei Eckräume und der Q-Erzeuger, wie im Kernsatz (nicht die Eingabematrix eines Brent-Produkts).

| Größe | Nur ursprüngliche Relationen N^0 | Tatsächlich N (compact) |
|---|---:|---:|
| ℓ | 16 | 16 |
| rank R | 16 | 17 |
| m=2ℓ−rank R | 16 (Zwischenraum) | 15 |
| D aus den ursprünglichen Sterngewichten | 18 | 18 (unverändert, nicht saturiert) |
| D_sat=Σ dim(N∩F_c) | 18 | 19 |
| rank Ψ | 30 | 32 |
| Schlupf s=2ℓ−rank Ψ | 2 | 0 |
| dim P_A | 10 | 9 |
| dim P_B | 10 | 10 |
| dim P_C | 10 | 10 |
| dim(P_A+P_B+P_C) | 30 | 29 |
| rank Q-Familie | 16 | 16 |
| dim U | 46 | 45 |
| ℓ+Σ_c(|c|−dim(N∩F_c)) | 46 | 45 |
| 3 rank R−D_sat−rank Ψ | 0 | 0 |

Alle Ränge unabhängig durch modulare Gauß-Elimination gerechnet, Eck- und Q-Ränge direkt an den rekonstruierten Tensorzeilen. Zusätzlich: sämtliche 16 Paare g,h sowie sämtliche 16 Paare ρ,s sind jeweils unabhängig. Die drei Ecken pro Term sind ungleich und die projektive Sternzugehörigkeit geprüft.

**Für Satz A′ im tatsächlichen Block:** Z2 folgt aus 9+10+10=29=dim der Summe der Farben. Z1 folgt aus dim U−29=16=ℓ. Hier ist dim U=45=3m. Also sind A′ und damit A an den konkreten Daten geprüft, nicht nur durch eine Gesamtbilanz vermutet.

**Explizite Basis für A1/A2:** Nimm alle Q_t, danach die folgenden W^k_t in der angegebenen Reihenfolge (greedy, Termnummern ab 1):

```
A: 1,2,4,5,7,9,10,12,15
B: 1,2,3,4,5,9,10,11,12,13
C: 1,2,3,5,6,9,10,11,13,14
```

Die 16+9+10+10=45 Zeilen haben Rang 45. Jede ausgewählte W-Zeile ist eine nichtverschwindende Rang-1-Matrix. Die ausgewählten Zeilen einer Farbe haben Rang 9, 10 bzw. 10 und spannen jeweils alle 16 W-Zeilen dieser Farbe. Das prüft A2 (Existenz der Entwicklungskoeffizienten); eine Erweiterung durch Matrixeinheiten ist hier nicht nötig. Damit ergibt A exakt 16+2·29=74 Produkte. Eine neue vollständige Ausgabeliste ist nicht nötig; der vorhandene JSON-Block wurde separat auf alle Brent-Koeffizienten geprüft.

## 2. Hergeleitet

### 2.1 Was leisten die ursprünglichen Sternrelationen?

Aus den ursprünglichen Gewichten a_t=(1,0) bzw. (0,1) folgt N^0 und ausschließlich N^0. In Fables Satz B ist e=2, D=18, rank R0=16=D−e. Die lokale Schranke für die Eckräume ist 48−18=30. Satz B hat x=3·16−18−30=0, aber die Dimension ist dabei m=32−16=16. Der zweidimensionale Schlupf bleibt. Für den hier untersuchten Bau ist das nur die Zwischenstufe vor `compact`.

Will man dagegen den 15-dimensionalen Quotienten verwenden, darf man nicht die ursprüngliche R0 beibehalten und m eigenmächtig auf 15 setzen: deren Nullraum hat Dimension 16. Mit N statt N^0, aber weiterhin D=18, ergibt der Ausdruck aus §3 nun

```
x_alt = 3·17 − 18 − 32 = 1.
```

Das ist **nicht** ein Gegenbeispiel zu Satz B; das alte Gewichtssystem erzeugt N gar nicht. Ebenso wenig darf man unverändert B(i) auf N anwenden: 17 > D−e=16. N ist ein neuer Quotient.

Die bloße lokale Schranke `dim U ≤ 16 + (48−18) = 46` ist bei dim U=45 nicht scharf. Sie erlaubt deshalb nicht den Schluss auf Z1/Z2. Erst die Kenntnis der Zusatzrelation gibt `D_sat=19`, also die scharfe Schranke `dim U ≤ 16+48−19=45`. Die direkte Rangprüfung bestätigt, dass dabei keine weiteren Verluste auftreten. Genau die fehlende Dimension wird erfasst, kein weiterer Stern ist betroffen.

Der Mechanismus lässt sich auch im Schlupf sehen. Der Rang von Ψ wächst um zwei, obwohl der Rang von N nur um eins wächst. Die Zusatzrelation v liefert `y_5 η_5 + y_14 η_14=0`. Direkt aus den linken Rahmen im Seed: η_5=(1,1,0) (g=001, h=121), η_14=(1,2,0) (g=001, h=222). Diese Normalen sind unabhängig. Folglich erzwingt v gleichzeitig y_5=0 und y_14=0. Dass dadurch der gesamte alte zweidimensionale Schlupf verschwindet, bestätigt rank Ψ=32.

### 2.2 Eine einzige wiederverwendbare Bedingung (hinreichender Filter)

**Vorschlag: saturierte Ranggleichheit für einen vorab spezifizierten Sternquotienten.** Gegeben seien linke Rahmen, die Sternzerlegung und Gewichte eines neuen Kerns. Sie bestimmen N^0 wie in B. Als Teil der Kandidatendaten darf eine zusätzliche Relation v∈F_c mit v∉N^0 vorgegeben werden (wie beim vorhandenen Bau); bilde N=N^0+Kv. Das ist eine Quotientenvorgabe in formalen Koordinaten, keine bereits berechnete rechte Matrix und kein fertiges Verfahren. Berechne ausschließlich aus diesen Daten R als Zeilenbasis von N, Ψ(R) wie in §3 und D_sat=Σ dim(N∩F_c). Prüfe die **eine Gleichheit**

```
                 rank Ψ(R) + D_sat = 3 rank R.                 (*)
```

**Hinreichend** für die Ergänzbarkeit nach A′ mit m=2ℓ−rank R und r=6m−ℓ (unter den üblichen nichtentarteten linken Rahmen und zulässigen Sternen). Für einen gewünschten positiven Gewinn ist die resultierende Zahl r mit 5m zu vergleichen; es ist keine untere Rangschranke. Die Gleichheit wird am 74er erfüllt (32+19=3·17). Sie ist keine neue Suche und wurde hier nicht an weiteren Kernen erprobt.

Beweis der Hinreichendheit, ohne Berufung auf eine unbewiesene Erweiterung von Satz B: Wähle Φ mit Zeilenbasis von ker R. Da R beliebige Relationen enthalten darf, bleibt der Annihilatorbeweis aus B, Schritt 1, unverändert: Θ↦ΘΦ ist injektiv und sein Bild sind genau die Matrizen Ξ mit ΞR^T=0. Orthogonalität zu Q und den drei Ecken ist wegen der Unabhängigkeit von g,h äquivalent zu ξ_t=x_tη_t, υ_t=y_tη_t. Die resultierenden Bedingungen sind genau Ψ(R)(x,y)=0. Also

```
dim U = 3m − 2ℓ + rank Ψ(R) = 4ℓ − 3 rank R + rank Ψ(R).
```

Die formale Sternabbildung F_c→GF(3)^m (allgemein K^m) hat Kern N∩F_c, somit Bilddimension |c|−dim(N∩F_c). Die Eckvektoren links sind je Stern proportional, nicht notwendig gleich; die nichtverschwindenden Skalare ändern den Spann des Sternbildes nicht. Daher

```
dim U ≤ ℓ + Σ_k dim P_k ≤ ℓ + Σ_c (|c|−dim(N∩F_c)) = 4ℓ−D_sat.
```

Unter (*) sind die äußeren Seiten gleich. Die erste Ungleichung muss Gleichheit sein. Das ist Z1 und Z2; A′ gilt. Der Beweis benutzt weder die globale Gewichtsabschätzung B(i) für den vergrößerten Raum noch setzt er voraus, dass die gesättigten Sternrelationen wieder aus einer einzigen Gewichtsmatrix kommen. Er liefert eine präzise hinreichende Fassung für den Quotientenkandidaten, aber keinen Ersatz aller Aussagen von B/B′.

**Reichweite:** (*) ist im Allgemeinen nicht als notwendig bewiesen: Sternbilder derselben Farbe können sich überlappen, selbst wenn A′ gilt. Dann kann die zweite Ungleichung strikt sein. Am 74er tritt diese Redundanz nicht auf. Fables Wort „genaue Bedingung“ in §6 sollte ohne ein zusätzliches Argument zur innerfarbigen Direktheit nicht als allgemeines notwendiges und hinreichendes Kriterium übernommen werden.

Der Filter lässt sich schon an den formalen Stern- und Relationsdaten auswerten, ohne Brent-Ausgaben oder eine fertige rechte Koordinatenmatrix zu kennen. **Die ursprünglichen Gewichte allein legen v aber nicht fest.** Ohne eine explizite weitere Quotientenvorgabe erhält man wieder N^0, und die Sättigung erzeugt v nicht. Wer nur das alte Stern-Gewichtssystem vorgibt, hat mit der beobachteten Zusatzrelation zunächst eine Erklärung des 74ers, noch keinen eigenständigen Suchfilter. (*) ist erst nach Wahl einer Kandidatenrelation ein konstruktiver Zulässigkeitstest. Für die spätere Anwendung könnte diese Relation in den Kandidatendaten stehen; hier wurde keine solche Auswahl an neuen Kernen vorgenommen.

## 3. Offen

- Kein anderer Block untersucht, keine neue Produktliste erzeugt. Insbesondere keine Übertragung auf den 79er oder auf einen anderen Körper gerechnet.
- Keine Ableitung der neuen Klasse aus anderen Sternen möglich (oben bewiesen). Die vorgegebene Zeilenidentifikation ist ein eigenständiger Eingriff in den Quotienten. Die Auswahl von v aus Stern-/Gewichtsdaten ohne weitere Vorgabe ist nicht gelöst.
- Keine allgemeine Notwendigkeit von (*) oder Verallgemeinerung von B(i), B′ bewiesen. Keine Aussage über die Häufigkeit brauchbarer Kandidaten oder einen Vorteil gegenüber bisherigen Suchmethoden.
- Der Git-Blob und die Formatversion des Zertifikats sind exakt belegt; ein zusätzlicher SHA-256 der JSON-Dateibytes wurde nicht berechnet. Die unabhängige Brent-Prüfung prüfte den Inhalt desselben Blobs. Kein Lean und keine Repo-Änderung. Die Einreichung bleibt unabhängig hiervon.

## Anhang: reproduzierbare exakte Kernrechnung (nur dieser Block)

Python 3/NumPy, keine Repo-Schreiboperation, keine Zufallsziehung. Die Daten stehen oben; folgender eigenständiger Auszug reproduziert Sternräume, Ränge, Vertreter und A′. Die Brent-Koeffizientenprüfung steht anschließend als separates kurzes Schema für das oben bezeichnete JSON. Letztere wurde auf dem abgefragten Original-JSON in einer unabhängigen JavaScript-Rechnung ausgeführt; das Python-Schema ist eine äquivalente Reproduktionsanleitung, nicht die Behauptung eines zweiten Python-Dateilaufs.

```python
import numpy as np
from collections import defaultdict
p=3
seed='''100 010 10000100 10022122
100 212 00100001 21110001
100 111 00001000 02201210
001 020 20000000 02020000
001 121 00200000 01000000
001 222 00002000 00010000
102 020 00000200 00000020
102 121 00000002 00000010'''
g,h,r,s=[np.array([list(map(int,l.split()[j])) for l in seed.splitlines()]) for j in range(4)]
def rr(A,n=None):
 A=np.array(A,dtype=int)%3
 if A.ndim==1: A=A.reshape(-1,n if n is not None else len(A))
 A=A.copy(); piv=[]; i=0
 for j in range(A.shape[1]):
  q=next((k for k in range(i,len(A)) if A[k,j]),None)
  if q is None: continue
  A[[i,q]]=A[[q,i]]; A[i]=A[i]*int(A[i,j])%3
  for k in range(len(A)):
   if k!=i: A[k]=(A[k]-A[k,j]*A[i])%3
  piv.append(j); i+=1
 return A[:i],piv
def rank(A):return len(rr(A)[1])
def ker(A):
 A,piv=rr(A); n=A.shape[1]; free=[j for j in range(n) if j not in piv]; V=np.eye(n,dtype=int)[:,free];V[piv]=-A[:,free]%3;return V.T

def norm(v):return tuple(v*next(int(x) for x in v if x)%3)
g=np.tile(g,(2,1));h=np.tile(h,(2,1));r=np.kron(np.eye(2,dtype=int),r);s=np.kron(np.eye(2,dtype=int),s)
Phi0=np.stack([r,s],axis=1).reshape(32,16).T
q=np.zeros((1,16),int);q[0,[1,11]]=1; K=ker(q).T; Phi=K.T@Phi0%3
E=np.eye(32,dtype=int).reshape(16,2,32); F=np.stack([E[:,1],-E[:,0],E[:,0]-E[:,1]],axis=1)%3
pts=np.stack([g,h,(g+h)%3],axis=1); stars=defaultdict(list)
for t in range(16):
 for k in range(3):stars[k,norm(pts[t,k])].append(t)
stars=dict(sorted(stars.items())); rows=[]; names=[]; local={}; full={}; extra={}
for c,ts in stars.items():
 k=c[0]; B=F[ts,k]; L=np.array([[int(t<8) for t in ts],[int(t>=8) for t in ts]])
 Nc=L@B%3; local[c]=Nc; rows.extend(Nc); names.extend([(c,i+1) for i in range(2)])
 V=ker((Phi@B.T%3)); full[c]=V@B%3
 cur=L.copy(); ext=[]
 for v in V:
  if rank(np.vstack([cur,v]))>rank(cur):ext.append(v);cur=np.vstack([cur,v])
 extra[c]=ext
 print(c,'T',[t+1 for t in ts],'local',rank(L),'full',len(V),'extra',[v.tolist() for v in ext], 'oldfull',len(ker(Phi0@B.T%3)))
R0=np.array(rows); N=ker(Phi);N0=ker(Phi0)
print('ranks',rank(R0),rank(N0),rank(N),rank(Phi),'D',sum(rank(v) for v in local.values()),'Dfull',sum(len(v) for v in full.values()))
# choose star extra representative at A001 to express other extras, if any
extras=[];exnames=[]
for c,vs in extra.items():
 for v in vs:extras.append(v@F[stars[c],c[0]]%3);exnames.append(c)
print('extra count',len(extras),'rank local+extra',rank(np.vstack([R0,*extras])))
def solve(A,b):
 # A rows, find coefficients
 M,piv=rr(np.column_stack([A.T,b])); n=len(A)
 if n in piv:return None
 v=np.zeros(n,int);v[piv]=M[:,-1];assert np.array_equal(v@A%3,b%3);return v
for i,v in enumerate(extras):
 inds=[j for j,(c,k) in enumerate(names) if c!=exnames[i]]
 A=np.vstack([R0[inds],*[w for j,w in enumerate(extras) if j!=i]]) if len(extras)>1 else R0[inds]
 labels=[names[j] for j in inds]+[('extra',c) for j,c in enumerate(exnames) if j!=i]
 sol=solve(A,v); print('other decomposition',exnames[i],None if sol is None else [(labels[j],int(x)) for j,x in enumerate(sol) if x])
# extra relation imposed: express in formal coordinates, with old right image exactly q
for c,v in zip(exnames,extras):print('extra old image',c,v@Phi0.T%3)
eta=np.cross(g,h)%3
Psi0=(R0.reshape(-1,32,1)*np.repeat(eta,2,axis=0)[None,:,:]).transpose(0,2,1).reshape(-1,32)
Psi=(N.reshape(-1,32,1)*np.repeat(eta,2,axis=0)[None,:,:]).transpose(0,2,1).reshape(-1,32)
print('Psi0/Psi',rank(Psi0),rank(Psi))
r,s=Phi.T.reshape(16,2,15).transpose(1,0,2)
W=[np.einsum('ti,tj->tij',a,b).reshape(16,45)%3 for a,b in [(g,s),(h,r),(g+h,r-s),(g,r)]]
print('W ranks',[rank(w) for w in W], 'all',rank(np.vstack(W)), 'corners',rank(np.vstack(W[:3])), 'Q',rank(W[3]));print('r,s',[[ ''.join(map(str,row)) for row in x] for x in [r,s]])
# Verify simple generator and relation basis, before/after quotient; choose A1 basis
v=F[4,0]+F[13,0]; v%=3
print('v old image',v@Phi0.T%3, 'v new image',v@Phi.T%3,'v rank',rank(np.vstack([R0,v])))
for j in range(3):print('rank individual right',j, all(rank(np.array([a,b]))==2 for a,b in zip(g,h)) if j==0 else all(rank(np.array([a,b]))==2 for a,b in zip(r,s)))
b=W[3].copy();sel=[]
for i in range(3):
 inds=[]
 for t,w in enumerate(W[i]):
  if rank(np.vstack([b,w]))>len(b):b=np.vstack([b,w]);inds.append(t+1)
 sel.append(inds)
print('A1 basis',sel,rank(b))
rr0,ss0=Phi0.T.reshape(16,2,16).transpose(1,0,2)
W0=[np.einsum('ti,tj->tij',a,b).reshape(16,48)%3 for a,b in [(g,ss0),(h,rr0),(g+h,rr0-ss0),(g,rr0)]]
print('before W',[rank(w) for w in W0],rank(np.vstack(W0)),rank(np.vstack(W0[:3])))
print('full other rank',rank(np.vstack([R0[2:]])),rank(np.vstack([R0[2:],v])))
```

Brent-Prüfschema (ganzzahlige Kontraktion, alle 8.100 Koeffizienten einschließlich Nullen):

```python
import json, numpy as np
from pathlib import Path
D = json.loads(Path('3x2x15-r74-gf3.json').read_text())
a,b,c = (np.array([t[k] for t in D['products']], dtype=np.int64)
         for k in ('u','v','w'))
actual = np.einsum('tij,tkl,tuv->ijkluv',a,b,c,optimize=True)%3
expected = np.einsum('iu,jk,lv->ijkluv',np.eye(3,dtype=int),
                     np.eye(2,dtype=int),np.eye(15,dtype=int))
assert actual.size == 8100 and np.array_equal(actual,expected)
```
