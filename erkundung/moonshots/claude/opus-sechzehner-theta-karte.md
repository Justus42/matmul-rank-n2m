Außerhalb der Stufen, ungeprüft, kein Status.

# Karte der Klasse θ ≥ 1 bei Ersparnis eins, m = 13, 14, 15

Claude Code, Auftrag `erkundung/moonshots/auftrag-opus-sechzehner-theta-karte.md`. Lesestand: `main` bei 6f64be8. Alle Pfade sind relativ zu `erkundung/`. Programme stehen im gleichnamigen Ordner `moonshots/claude/opus-sechzehner-theta-karte/`.

Kennzeichnung: **hergeleitet** heißt, die Herleitung steht hier. **Nachgerechnet** heißt, ein Programm des Ordners prüft es. **Übernommen** heißt, es kommt aus der genannten Fundstelle und wurde hier nicht neu kontrolliert. **Vermutet** heißt, es ist nicht belegt.

## Tafel

| Nr. | Aussage | Kennzeichnung | § |
|---|---|---|---|
| T1 | **Rahmenidentität.** In jeder Rang-eins-Basis eines binären Verfahrens gilt **θ + σ₃ = g + u + d_Ω + q**. Mit ℓ₀ ≥ 0 folgt θ + σ₃ ≤ 2(g + d_Ω + q) ≤ 4(g + d). | hergeleitet aus S1 und (14), (15); nachgerechnet an 176 Basen | §1 |
| T2 | Bei g = 0 und θ ≥ 1 ist das lokale Tupel (u, d_Ω, q) = (0, 0, 0) in **keiner** Basis möglich, und es gilt **θ ≤ u + d_Ω + q**. Bei u + d_Ω + q = 1 folgt θ = 1, σ₃ = 0 und \|Y_c\| = dim V − dim D_c für jede Farbe. | hergeleitet aus T1 | §1.2 |
| T3 | **Frage 1.** Die Klasse θ ≥ 1 bei k = 1 ist nicht nur der Zweig von x.3. m = 13: nur 13.3. m = 14: 14.3 **und die ganze Satz-I-Klasse {14.7, 14.8}**. m = 15: 15.3 **und die ganze Klasse {15.9, 15.10}**. Andere Profile kommen nicht vor. Die Klassen {14.7, 14.8} und {15.9, 15.10} haben nur θ ≥ 1, weil ihr d = 0-Vertreter Q0 verletzt. | hergeleitet aus S4, Satz I, (H5) und den Filtern; Restliste und Klassen nachgerechnet | §2 |
| T4 | Nach T2 fallen aus den lokalen Tupellisten weg: 2 von 18 bei 13.3, 14.3 und 15.3, 1 von 10 bei 15.9, 1 von 43 bei 15.10, keines bei 14.7 und 14.8. | nachgerechnet | §2.3 |
| T5 | **Frage 2.** Die 13.3-Kette kommt mit (IH_13) in Opus' Fassung aus, also R₂(j) ≥ 5j für 3 ≤ j < 13 sowie R(⟨3,2,1⟩) = 6 und R(⟨3,2,2⟩) = 11. **Eine Ausnahme:** Sie braucht R₂(⟨2,2,9⟩) ≥ 31. Das liefert Hopcroft–Kerr (32) aus der Literatur in `chatgpt-13-3-pi-vier.md` §2, und §3 dort baut darauf. Aus (IH_13) folgt diese Schranke nicht (sie gibt nur ≥ 27). Die Ersatzsätze für 55 und 60 (Satz P, C₁₂, E₁₁, B-040) sind unter (IH_13) überflüssig. | hergeleitet (Lesart der Fundstellen); Fundstellen übernommen | §3 |
| T6 | Daraus folgt für m = 13 im Sechzehner-Rahmen: Unter (IH_13) und Hopcroft–Kerr für ⟨2,2,9⟩ ist kein Zweig ohne Bericht. Es fehlt kein mathematischer Baustein, wohl aber die Prüfung, die Eingangsfrage zu Hopcroft–Kerr über F₂ und ein Status. | hergeleitet aus T5 und den Einträgen in `stand.yml` (übernommen) | §3.4 |
| T7 | **Frage 3, m = 14.** H1–H6 sind alle echte Fälle der Klasse θ ≥ 1. Keiner entfällt durch S1–S4 oder P1–P5, denn P1–P5 sprechen nur über straffe Verfahren, und nach S2 ist keine Basis eines Spanns mit θ ≥ 1 straff. T1 legt die Zweige fest: In H1 und H2 gilt θ = 1, σ₃ = 0. In H3 gilt σ₃ = 1. In H4 gilt σ₃ = 0, und θ = 2 ist dort das Höchste. In H5 gilt θ ≤ 2 bzw. ≤ 3. In H6 entfällt das Tupel (0, 0, 0). H7 zerfällt in K5 (straffe Seite derselben Breite, geliefert über #1967) und die Senkung von κ₀ (echte θ ≥ 1-Arbeit). | hergeleitet | §4.1 |
| T8 | **Frage 3, m = 14, Klasse n = 5.** Nach #2010 (14.7 fällt) bleiben Spanne, deren Basen alle das Profil 14.8 haben. In jeder ihrer Basen gilt d_Ω = d = 2, q = 2, u ∈ {1, 2}, also θ + σ₃ = 4 + u ∈ {5, 6} und \|Ω\| ∈ {20, 21}. | hergeleitet aus T1 und den 14.8-Berichten (übernommen) | §4.2 |
| T9 | **Frage 3, m = 15.** Unter (IH_15) gilt f₁ ≤ 1 direkt nach Lemma S (74 − 3 − 70). Damit entfallen die Abhängigkeiten von 14.3 und 14.8 aus `opus-m15-f2-lage.md`. Nach S4 bleiben 15.3 mit θ ≥ 1 (16 Tupel) und {15.9, 15.10} (9 + 42 Tupel). Auf der straffen Seite bleibt das, was `opus-m15-f2-lage.md` §3 und P3 sagen. | hergeleitet; Lage übernommen | §4.3 |
| T10 | **Teil 2.** Drei Angriffspunkte bei m = 14: (A) farbweise Gleichheit \|Y_c\| = 27 − dim D_c in den (0, 0, 1)-Zweigen H1 und H2; (B) Basisstarre der Klasse n = 5 (T8); (C) H6 und H3 auf der gekürzten Tupelliste mit der Schranke θ ≤ u + d_Ω + q. | vermutet | §5 |

## 0. Schreibweise und Eingänge

**Übernommen.** Die Schreibweise folgt `moonshots/claude/opus-sechzehner-schlupf.md` §0 und `fable-sechzehner-satz.md`:

- Farben, z(t), V mit dim V = r − 3m, D_c, V₀, Ω, Y_c;
- σ₁ = \|Ω\| − codim V₀, σ₂ = Σ dim D_c − dim V₀, σ₃ = Σ_c (dim V − dim D_c − \|Y_c\|), θ = Σ dim D_c − dim V;
- g aus Fables Satz I;
- k = 5m − r, hier stets k = 1, also r = 5m − 1 und dim V = 2m − 1.

Jeder Summand von σ₃ ist ≥ 0 (`a10-a12/fable-beweisarchitektur.md` §1, (W2)).

Die Eingänge:

- **S1–S4** (`moonshots/claude/opus-sechzehner-schlupf.md` §§2–4):
  - S1: \|Ω\| = m + k + θ + σ₃.
  - S2: Bei g = 0 hat jede Basis σ₁ ≥ θ + σ₃.
  - S4: Bei k = 1 und m ≤ 15 ist g = 0. Dann ist der Spann straff, oder es gilt θ ≥ 1.
- **P1–P5** (dort §§5–7). Sie gelten nur für straffe Verfahren.
- **Satz I, Hüllensatz und (H5)** (`moonshots/3213-fanokern/fable-beweisarchitektur-m13.md` §§3–4):
  - g, n, s, h*, v und d + e hängen nur vom Spann ab.
  - Bei g = 0 sind gleichwertig: θ = 0, eine Basis mit d = 0 und eine straffe Basis.
- **(K1)–(K8)** (dort §6): Paarraum, π′ = 2m − 1 − β, (K5) κ₀ ≤ m, (K7) θ ≤ 2π′.
- **Rahmenidentitäten (14) und (15)** (`char2-allgemein/chatgpt-restprofile-9-11.md` §3, Rahmen §0):
  - \|Ω\| = ρ_J + u + d_Ω + q mit ρ_J = 3m − dim S = m + k + g.
  - u = dim(K′ ∩ F^Ω), d_Ω = dim(C ∩ F^Ω) − u − ρ_J ∈ [0, d], q = dim P(F^Ω) ≤ g + d (dort §0, Zeile mit „p ≤ q ≤ g + d").
  - ℓ₀ = dim M_{Y,0} = g + d_Ω + q − u. Als Dimension ist ℓ₀ ≥ 0.
- **Restliste, Filter und lokale Tupel** (`char2-allgemein/chatgpt-f2-architektur.md` §§1–3, Programm `chatgpt-f2-architektur/architecture.py`; Profilnummern aus `char2-allgemein/chatgpt-f2-kubik-m12-15.md` §2).
- **Lemma S** (`a10-a12/fable-beweisarchitektur.md` §3): f(U) ≤ r − 3j − R(m − j).

Die Tupelschreibweise (u, d_Ω, q) folgt `char2-allgemein/opus-14-3-theta.md` und `gegenlesung-paarzahl.md`. Bei 14.8 schreiben die Büschelberichte (d_Ω, q, u). Ich gebe dort beide Reihenfolgen an. q_Ω in der 13.3-Kette ist das q aus (14). Das steht ausdrücklich in `moonshots/3213-fanokern/gegenlesung-paarzahl.md` §2, Tabellenzeilen „\|Ω\| = 14 + u + d_Ω + q_Ω" und „q_Ω ≤ 1".

## 1. Die Rahmenidentität θ + σ₃ = g + u + d_Ω + q

### 1.1 Herleitung

**Hergeleitet.** Nach S1 ist \|Ω\| = m + k + θ + σ₃. Nach (14) ist \|Ω\| = ρ_J + u + d_Ω + q mit ρ_J = m + k + g. Gleichsetzen ergibt

  **θ + σ₃ = g + u + d_Ω + q**  (in jeder Basis).

Aus ℓ₀ = g + d_Ω + q − u ≥ 0 folgt u ≤ g + d_Ω + q, also

  **θ + σ₃ ≤ 2(g + d_Ω + q) ≤ 2(g + d + g + d) = 4(g + d).**

Der Identität selbst sieht man ihren Inhalt nicht an. Sie verbindet zwei Zählungen derselben Zahl \|Ω\|: die Schlupfzählung aus Fables Wörterbuch und die Rahmenzählung aus C, K′ und Z. Inhalt haben die Ungleichungen ℓ₀ ≥ 0, d_Ω ≤ d und q ≤ g + d sowie σ₃ ≥ 0. Neu ist hier nur das Gleichsetzen. In den gelesenen Berichten habe ich es nicht gefunden.

### 1.2 Folgerungen bei g = 0

**Hergeleitet.** Sei g = 0 (bei k = 1 und m ≤ 15 nach S4 stets) und θ ≥ 1.

1. **(u, d_Ω, q) = (0, 0, 0) ist in keiner Basis möglich.** Sonst wäre θ + σ₃ = 0, also θ = 0.
2. **θ ≤ u + d_Ω + q** und σ₃ = u + d_Ω + q − θ.
3. Bei u + d_Ω + q = 1, also den Tupeln (0, 0, 1) und (0, 1, 0), gilt θ = 1 und σ₃ = 0. Jeder Summand von σ₃ verschwindet, also gilt **\|Y_c\| = dim V − dim D_c für jede Farbe c**. Die Stellen in Y_c spannen dann genau den Kern von V → D_c (die z(t), t ∈ Y_c, liegen in diesem Kern, und es sind so viele, wie er Dimension hat).
4. Bei d = 0 ist d_Ω = q = 0 und u ≤ 0, also θ = σ₃ = 0. Das ist die Richtung θ ≥ 1 ⇒ d ≥ 1 aus (H5), hier aus (14) und (15) gewonnen statt über den Hüllensatz.
5. Beispiele: (0, 1, 1), (1, 0, 1), (1, 1, 0) ⇒ θ ≤ 2; (1, 1, 1) ⇒ θ ≤ 3; (2, 1, 1) ⇒ θ ≤ 4.

**Hergeleitet (Abgleich mit der 13.3-Kette, Zahlen übernommen).** Die Folgerungen widersprechen keiner Zahl der Kette:

- π′ = 5 hat nach der Paarzahl (`gegenlesung-paarzahl.md` §5) das Tupel (0, 0, 1), also θ = 1. Die Dreiecksbilanz dort rechnet mit θ = 1.
- Bei π′ = 4, (0, 1, 1) kommen in `chatgpt-13-3-pi-vier.md` nur θ ∈ {1, 2} vor. T1 erlaubt dort θ ≤ 2.
- Bei π′ = 3, (1, 1, 1) gibt `chatgpt-13-3-pi-drei-eins-eins-eins.md` Σ dim D_c ∈ {27, 28} bei dim V = 25, also θ ∈ {2, 3}. T1 erlaubt θ ≤ 3.
- Bei π′ = 3, q_Ω = 0 folgert die Paarzahl (`gegenlesung-paarzahl.md` §5) u = d_Ω = 0. Nach Punkt 1 ist dieser Fall bei θ ≥ 1 leer, ohne jeden Rang. In `gegenlesung-paarzahl.md` §6 steht er noch als „billigster Einstieg".

### 1.3 Nachrechnung

**Nachgerechnet (`rahmen.py`).** Das Programm berechnet für jede Basis aus dem Produktspann über einer generischen Auswertung in GF(2^16):

- σ₁, σ₂, σ₃, θ, g;
- u = dim V − rk(z_Y);
- K′ und C, daraus d, ρ_J, q, d_Ω, ℓ₀;
- zum Abgleich ℓ₀ in Fables Fassung 2 rk Y − \|Y\| (`moonshots/3213-fanokern/fable-beweisarchitektur-m13/kern.py`).

Es prüft vier Punkte:

- R1: die Identität und (14);
- R2: 0 ≤ d_Ω ≤ d, 0 ≤ q ≤ g + d, ℓ₀ ≥ 0 und Gleichheit der beiden ℓ₀;
- R3: die Ungleichungskette aus T1;
- R4: bei g = 0 und θ ≥ 1 hat jede untersuchte Basis d ≥ 1.

Material sind die Hopcroft–Kerr-Verfahren m = 5…8 aus `verfahren/`, aufgefüllt mit 0 bis 4 beliebigen Rang-eins-Tensoren oder mit 3 bzw. 6 Rang-eins-Tensoren von linkem Rang eins. Jeder Spann wird in der gegebenen Basis und in drei Zufallsbasen untersucht (Saat fest). Das sind 176 Basen. R1, R2 und R3 halten in allen 176, R4 in allen 39 Spannen mit g = 0 und θ ≥ 1. Es kommen θ bis 7, σ₃ bis 2, u bis 4, d und ℓ₀ bis 8 und g = 1 vor.

**Grenze der Nachrechnung.** Im Material ist stets q = 0 und d_Ω = d. Die Schranken q ≤ g + d und d_Ω ≤ d sind also nur im Randfall getestet. Ein Material mit q > 0 habe ich nicht gefunden (§7).

## 2. Frage 1: Welche Profile liegen in der Klasse θ ≥ 1?

### 2.1 Herleitung

**Hergeleitet.** Sei k = 1 und m ≤ 15. Nach S4 ist g = 0. Nach (H5) hat ein Spann mit θ ≥ 1 in jeder Basis d ≥ 1, und ein Spann mit θ = 0 hat eine Basis mit d = 0. Satz I legt (g, h*, n, d + e) für den Spann fest, d dagegen nicht. Daraus folgt:

1. Ein Spann mit θ ≥ 1 hat in jeder Basis ein Profil der Restliste mit d ≥ 1.
2. Eine Satz-I-Klasse (g, h*, n, d + e) ohne zulässige Zeile mit d = 0 enthält nur Spanne mit θ ≥ 1. Ein θ = 0-Spann hätte eine Basis mit d = 0, und deren Profil müsste die Filter bestehen.
3. Eine Klasse mit d + e = 0 hat nur θ = 0.

Die Filter (Lemma F, DIM, Q0, d = 0 ⇒ 3n ≤ m, K, SK; übernommen aus `chatgpt-f2-architektur.md` §1.1) lassen bei k = 1 diese Zeilen (nachgerechnet, `karte.py`, gleich `architecture.json`):

| m | Klasse (g, h*, n, d+e) | Zeilen | θ |
|---|---|---|---|
| 13 | (0, 5, 3, 0) | 13.1 | nur 0 |
| 13 | (0, 2, 4, 1) | 13.2 (d = 0), 13.3 (d = 1) | 0 (straffe Basis 13.2) oder ≥ 1 (jede Basis 13.3) |
| 14 | (0, 6, 3, 0) | 14.1 | nur 0 |
| 14 | (0, 3, 4, 1) | 14.2, 14.3 | wie bei 13 |
| 14 | (0, 0, 5, 2) | 14.7 = (5,0,1,1,0,5,0), 14.8 = (5,0,2,0,0,5,0) | **nur ≥ 1** |
| 15 | (0, 7, 3, 0) | 15.1 | nur 0 |
| 15 | (0, 4, 4, 1) | 15.2, 15.3 | wie bei 13 |
| 15 | (0, 1, 5, 2) | 15.9 = (5,0,1,1,1,5,0), 15.10 = (5,0,2,0,1,5,0) | **nur ≥ 1** |

Der d = 0-Vertreter der Klasse n = 5 wäre (k, g, d, e, h*, n) = (1, 0, 0, 2, 0, 5) bei 14 bzw. (1, 0, 0, 2, 1, 5) bei 15. Er verletzt Q0: 6n = 30 > dim S = 2m − 1 = 27 bzw. 29.

### 2.2 Antwort

**Hergeleitet.** Die Klasse θ ≥ 1 ist nicht genau der Zweig θ ≥ 1 der Profile x.3.

- **m = 13:** genau der Zweig θ ≥ 1 von 13.3. Jede Basis eines solchen Spanns hat das Profil 13.3.
- **m = 14:** der Zweig θ ≥ 1 von 14.3 **und** die ganze Klasse {14.7, 14.8}. Ein Spann dieser Klasse kann Basen beider Profile haben.
- **m = 15:** der Zweig θ ≥ 1 von 15.3 **und** die ganze Klasse {15.9, 15.10}.

Andere Profile kommen nicht vor. Das deckt sich mit `char2-allgemein/opus56-moonshot-m14-m15.md` (übernommen über `stand.yml`, Eintrag f2-m15-quotientenlemma: „14.3, 14.7, 14.8, 15.3, 15.9, 15.10 liegen alle im Zweig θ ≥ 1") und mit `char2-allgemein/opus-m15-f2-lage.md` (15.9/15.10 nur θ ≥ 1). Neu ist hier nur die Begründung aus S4 ohne Profilliste: g = 0 für alle Zeilen, und der Q0-Ausschluss des d = 0-Vertreters macht die Klasse n = 5 ganz zu θ ≥ 1.

### 2.3 Gekürzte Tupellisten

**Nachgerechnet (`karte.py`).** Die lokalen Tupel (k_H, L, u, d_Ω, q) aus `architecture.py` (Filter u ≥ ρ_H, u ≤ d_Ω + q, K+), ohne die Tupel mit u = d_Ω = q = 0 (T2, Punkt 1). Die rechte Spalte gibt die Verteilung der Schranke θ + σ₃ = u + d_Ω + q an:

| Profil | Tupel vorher | entfallen | bleiben | u + d_Ω + q : Anzahl |
|---|---|---|---|---|
| 13.3, 14.3, 15.3 | 18 | 2 | 16 | 1:4, 2:6, 3:3, 4:3 |
| 14.7 | 2 | 0 | 2 | 3:1, 4:1 |
| 14.8 | 16 | 0 | 16 | 3:3, 4:5, 5:3, 6:3, 7:1, 8:1 |
| 15.9 | 10 | 1 | 9 | 1:2, 2:3, 3:2, 4:2 |
| 15.10 | 43 | 1 | 42 | 1:2, 2:5, 3:8, 4:11, 5:6, 6:6, 7:2, 8:2 |

Bei x.3 entfallen die beiden (0, 0, 0)-Tupel mit k_H = 12 und L = 23 bzw. 24. Bei 15.9 und 15.10 entfällt jeweils das Tupel mit k_H = 15 und L = 29. Die vier Tupel der Summe 1 bei x.3 sind (0, 0, 1) und (0, 1, 0), jeweils mit k_H = 12 und L ∈ {23, 24}. `opus-14-3-theta.md` schließt (0, 0, 0) bei π′ = 3 eigens aus. T2 tut es für jedes π′, also auch für π′ = 1, 2 (H6).

## 3. Frage 2: Eingänge der 13.3-Kette

### 3.1 Was (IH_13) liefert

**Übernommen** (`opus-sechzehner-schlupf.md` §0, Zeile 11): (IH_m) heißt R₂(j) ≥ 5j für 3 ≤ j < m, dazu R(⟨3,2,1⟩) = 6 und R(⟨3,2,2⟩) = 11.

**Hergeleitet.** Damit sind alle f_j-Preise der Kette verfügbar. Nach Lemma S ist f(U) ≤ 64 − 3j − R(13 − j):

- f₁ ≤ 1 aus 60, f₂ ≤ 3 aus 55, f₃ und f₄ aus 50 und 45;
- f₅ … f₁₀ aus den Rängen der Breiten 8 … 3;
- f₁₁ = 20 und f₁₂ = 22 aus den Rängen 11 und 6 der Breiten 2 und 1.

So bucht es der Atlas `moonshots/3213-fanokern/chatgpt-13-3-ohne-fuenfundfuenfzig.md` §1 und §6. Dort steht ausdrücklich: „f₁₁ = 20, f₁₂ = 22, aus den Rängen 11 und 6 bei Restbreite zwei und eins". Aus „≥ 5j" allein würde das nicht folgen (10 < 11, 5 < 6). Deshalb gehören 6 und 11 zu (IH_m). R(⟨3,2,1⟩) = 6 ist elementar. R(⟨3,2,2⟩) = 11 ist Literatur (`stand.yml`, Eintrag r-223).

**Hergeleitet.** Die Einträge mit Marke B im Atlas („echte verbleibende Vorbedingung", vor allem die allgemeine Punktdirektheit f₁ ≤ 1 über die 60) sind unter (IH_13) erfüllt, denn die 60 ist dort Induktionsvoraussetzung. Die ganze Ersatzarbeit für 55 und 60 ist im Sechzehner-Rahmen bei m = 13 überflüssig:

- Satz P und C₁₂-Fallbeweise (`chatgpt-13-3-punktdirektheit.md`; `stand.yml` f2-m13-punktdirektheit-ohne-sechzig);
- der nur nachgelaufene Projektionsschritt der C₁₂-Lifts (f2-m13-gesamt);
- E₁₁ und B-040.

Dasselbe gilt für Dots K1 zu Opus #1967.

### 3.2 Was (IH_13) nicht liefert

**Hergeleitet (Lesart, Zitate übernommen).** Ich habe die Berichte der Kette und ihre Gegenlesungen unter `moonshots/3213-fanokern/` nach Rängen anderer Formate durchsucht (Suche nach „Hopcroft", „Alekseyev", „Shitov", „⟨2,2,"). Ergebnis:

1. **Tragend: R₂(⟨2,2,9⟩) ≥ 31.** `chatgpt-13-3-pi-vier.md` §1 übernimmt „die Untergrenze 32 aus Hopcroft–Kerr, 1971". §2, Fall h = 4, schließt mit „Das ergibt eine Länge ≤ 30 für ⟨2,2,9⟩, Widerspruch". §3 („Ausschluss von θ = 1") benutzt §2 ausdrücklich: „Nach §2 gibt es ein Ω mit aktiver Komponente an einem Punkt R außerhalb von ⟨P,Q⟩". Damit trägt die Schranke für π′ = 4, θ = 1 (`stand.yml` f2-m13-pi-vier, gegengelesen #1908). Aus (IH_13) folgt sie nicht: ⟨3,2,9⟩ zerfällt in ⟨2,2,9⟩ und ⟨1,2,9⟩, also R(⟨2,2,9⟩) ≥ 45 − 18 = 27 < 31. Der Atlas führt die Stelle unter Marke I („nicht die hier gesuchte 45"), weil er nur 45, 50, 55 und 60 verfolgt.
2. **Nicht tragend: R₂(⟨2,2,13⟩) ≥ 46** (Hopcroft–Kerr). Sie steht in `fable-13-3-rest.md` §6.1 („Nur §6.1 braucht das") und wird in `chatgpt-13-3-stationaritaet.md` §5 benutzt. Der Stationaritätsbericht streicht nach eigener Aussage keine Zeile (`stand.yml` f2-m13-stationaritaet: „keine Maske und keine Zeile fällt"). Die späteren Klassenberichte, die die Register von π′ = 4 leeren, verweisen auf FA §6.1 (K1–K8), nicht auf FR §6.1. **Vermutet:** Kein tragender Schritt hängt an der 46. Gesehen habe ich nur, dass keiner der gelesenen Klassenberichte FR §6.1 zitiert.
3. **Nicht in der Kette:** Shitovs ⟨2,2,8⟩ = 28 in `antigravity-ungesaettigte-profile.md`. Das gehört zum Fano-Zweig 28/36 (`stand.yml` n3213-f2-zweig-28-36-bilanz), nicht zu 13.3 mit θ ≥ 1.
4. **Kein Rang:** Der ⟨2,2,3⟩-Test in `chatgpt-13-3-punktdirektheit.md` („verwendet nicht einmal eine vorab zitierte Rangzahl für ⟨2,2,3⟩"). Hopcroft–Kerr-Verfahren als Testmaterial in Programmen sind ebenfalls kein Eingang.

### 3.3 Rangfreie Teile

**Übernommen.** Ohne kleinere Ränge kommen aus:

- (K5) über Astras Abstieg und den A₁₃-Restfall (`a10-a12/opus-moonshot-a13-f2.md`, `a10-a12/codex-astra-a11-a12-f2.md` §1: „Weder … noch ein kleinerer Rangsatz werden benötigt"; `a10-a12/opus-gegenlesung-a13-restfall.md`: der Restfall „benutzt keinen Rangwert kleinerer Breite");
- Satz I, Hüllensatz und (H5);
- (14) und (15);
- Lemma F, DIM, SK;
- Lemma D und die D3-Register (`stand.yml` f2-m13-lemma-d-register: „trägt ohne 55, 60, Punktdirektheit, C₁₂ und Lemma S");
- Paarzahl und Normalenpreis.

**Übernommen.** Den straffen Zweig bei 13 schließt die straffe Kette aus (`a10-a12/opus-moonshot-a13-f2.md` mit Dots Restfall; „kein straffer 64er (OA §§1–2 mit RF)" nach `opus-m15-f2-lage.md` E5). Fables Satz G zusammen mit P5 gibt einen zweiten Weg.

### 3.4 Antwort

**Hergeleitet.** Die 13.3-Kette kommt mit (IH_13) in der Fassung mit 6 und 11 aus, **bis auf** R₂(⟨2,2,9⟩) ≥ 31 in `chatgpt-13-3-pi-vier.md` §2. Für m = 13 heißt das: Der Sechzehner-Rahmen ist unter (IH_13) und Hopcroft–Kerr für ⟨2,2,9⟩ ohne offenen Zweig. Jeder Zweig hat einen Bericht (π′ = 1…5 nach `stand.yml` f2-m13-pi-eins-ganz, -pi-zwei-ganz, -pi-drei, -pi-drei-*-leer, -pi-vier und den Klassenberichten; θ = 0 nach S3/S4 auf der straffen Seite). Es fehlt:

1. die Prüfung nach Abschnitt 5 des Protokolls; die Gegenlesungen in `stand.yml` ersetzen sie nicht;
2. eine Prüfung, dass Hopcroft–Kerr die Schranke für bilineare Verfahren über F₂ zeigt, in der Form, die `chatgpt-13-3-pi-vier.md` §2 braucht; alternativ ein Ersatz dieses Schritts;
3. ein Status, den nur Justus setzt.

Es fehlt kein mathematischer Baustein, soweit die übernommenen Berichte tragen.

## 4. Frage 3: m = 14 und m = 15

### 4.1 Die Hängestellen H1–H7 von 14.3

**Hergeleitet.** Bei m = 14 ist r = 69, dim V = 27 und ρ_J = 15, also \|Ω\| = 15 + u + d_Ω + q. Keine Basis eines Spanns mit θ ≥ 1 ist straff (S2: σ₁ ≥ θ ≥ 1). Daher greifen P1–P5 in keinem Zweig direkt, und S1–S4 entfernen keinen Zweig, außer dem Tupel (0, 0, 0). Die Zahlen der Hängestellen sind übernommen aus `char2-allgemein/opus-14-3-theta.md` (Übersicht, §§4–7).

| Hängestelle | Zweig | echter θ ≥ 1-Fall? | Was T1 festlegt |
|---|---|---|---|
| H1 | π′ = 5, (0, 0, 1), zwei oder drei billige kollineare Farben über K (27 ≤ 28, 24 ≤ 28); π′ = 4, (0, 0, 1), siebte Y; π′ = 3, (0, 0, 1), Q ≠ R | ja | θ = 1, σ₃ = 0, \|Ω\| = 16, \|Y_c\| = 27 − dim D_c für jedes c, Σ dim D_c = 28 |
| H2 | π′ = 3, (0, 0, 1), Q = R (24 = 24; 22 ≤ 24) | ja | wie H1 |
| H3a | π′ = 4, (0, 1, 1), θ = 1, Paketgerade mit Schlupf 1, κ₀ ≤ 8 | ja | σ₃ = 1, \|Ω\| = 17 |
| H3b | π′ = 4, (0, 1, 1), θ = 1, „voll/billig in d" (23 = 23) | ja | wie H3a |
| H4 | π′ = 4, (0, 1, 1), θ = 2 | ja | σ₃ = 0; θ ≥ 3 ist bei (0, 1, 1) unmöglich, obwohl (K7) θ ≤ 8 zuließe |
| H5 | π′ = 3, (0, 1, 1) und (1, 1, 1) | ja | (0, 1, 1): θ ≤ 2; (1, 1, 1): θ ≤ 3, σ₃ = 3 − θ |
| H6 | π′ = 1, 2 | ja | (0, 0, 0) entfällt; die 16 Tupel aus §2.3 bleiben, mit θ ≤ min(2π′, u + d_Ω + q) |
| H7 | κ₀-Schranken | Teil K5: nein, Senkung auf 11: ja | – |

**Hergeleitet zu H7.** (K5) κ₀ ≤ m folgt nach Dots K1 (`char2-allgemein/chatgpt-gegenlesung-m14-lage.md`) allein aus dem Ausschluss straffer binärer Verfahren der Länge 5m − 1 derselben Breite. Bei m = 14 ist das die straffe Seite. Nach `stand.yml` f2-m14-straffer-zweig (#1967, gegengelesen) fallen 14.1, 14.2 und θ = 0 von 14.3. `opus-m15-f2-lage.md` E5 zitiert #1967 §1.4: „Der Ausschluss ist also einer aller straffen binären 69er-Verfahren". #1967 braucht nach `stand.yml` B-040 (59, 54) und Astras Abstieg, also nichts, was (IH_14) nicht liefert. Damit gehört der K5-Teil von H7 nicht zur Klasse θ ≥ 1. Die Senkung von κ₀ ≤ 14 auf 11 über Budgets und Rahmentests bleibt dagegen echte θ ≥ 1-Arbeit. Den Parallelauftrag zur Defektseite (`stand.yml`, opus-sechzehner-defekt) habe ich nicht abgewartet und nicht benutzt.

**Hergeleitet zu E0.** Eingang E0 von `opus-14-3-theta.md` (R₂(k) = 5k für k ≤ 13) ist genau (IH_14), wenn man dort wie in §3.1 auch 6 und 11 mitliest. Dass Hopcroft–Kerr für ⟨2,2,n⟩ in `opus-14-3-theta.md` als E8 auftritt, passt zu §3.2. Beim Übertrag von PV §2 auf 14 braucht man die Schranke für ⟨2,2,10⟩, also ≥ 35. Das habe ich nur an der Formatzahl abgelesen (dim K_f = m − 4 = 10), nicht nachgerechnet (vermutet).

### 4.2 Die Klasse n = 5 bei m = 14

**Übernommen.** 14.7 fällt (`stand.yml` f2-14-7-bueschel, `char2-allgemein/chatgpt-bueschel-r2.md`, gegengelesen #2010). Bei 14.8 sind nach `stand.yml` f2-14-8-bueschel alle Hilfstupel ausgeschlossen außer (d_Ω, q, u) = (2, 2, 1) und (2, 2, 2) (Berichte eins bis fünf gegengelesen #2016 und #2023, sechs und sieben nicht). „Jeder Spann mit β ≥ 25 hat einen Vertreter mit d ≤ 1". Codex und Dot (`stand.yml` f2-14-8-zwei-wege) lassen beide offen.

**Hergeleitet.** Ein Spann der Klasse n = 5, der überlebt, hat keine Basis mit Profil 14.7, denn sonst fiele er mit 14.7. Also hat jede seiner Basen d = 2, und das Tupel jeder Basis ist (2, 2, 1) oder (2, 2, 2) in der Schreibweise (d_Ω, q, u). In jeder Basis gilt deshalb:

- d_Ω = d = 2 und q = g + d = 2: beide Schranken aus (14)/(15) sind scharf;
- u ∈ {1, 2} und ℓ₀ = 4 − u ∈ {3, 2};
- θ + σ₃ = 4 + u ∈ {5, 6};
- \|Ω\| = 15 + 4 + u ∈ {20, 21}.

θ hängt nicht an der Basis. Ein Basiswechsel ändert σ₃ und u also nur gemeinsam, um höchstens eins, und nur zwischen diesen beiden Tupeln.

### 4.3 m = 15 nach S4

**Hergeleitet.** Unter (IH_15) ist die 70 verfügbar. Nach Lemma S gilt f₁ ≤ 74 − 3 − 70 = 1 direkt. `opus-m15-f2-lage.md` (übernommen, Tafel: „Wo wird die 70 gebraucht? … Sonst nur bei f₁: für 15.3 (Teil 14.3, θ ≥ 1) und für 15.9, 15.10 mit k_H = 14 (Teil 14.8)") hängt damit im Sechzehner-Rahmen **nicht** mehr an 14.3 oder 14.8.

**Hergeleitet.** Nach S4 bleiben bei m = 15:

- **straff:** Nach `opus-m15-f2-lage.md` §3 fällt jedes straffe binäre 74er-Verfahren (übernommen; `stand.yml` f2-m15-lage, nicht gegengelesen). Die fünf P3-Profile aus `opus-sechzehner-schlupf.md` sind dazu ein zweiter, unabhängiger Rahmen. Darüber ist auch (K5) bei 15 versorgt.
- **θ ≥ 1, Profil 15.3:** 16 Tupel (§2.3). Übernommen aus `opus-m15-f2-lage.md`: Die beiden 13.3-Schlussbilanzen haben Spielraum −1 bzw. −2, und ker ℰ ≥ 3.
- **θ ≥ 1, Klasse {15.9, 15.10}:** 9 + 42 Tupel (§2.3), k_H ∈ {14, 15} (übernommen).

Nach T1 gilt in allen Tupeln θ ≤ u + d_Ω + q ≤ 8.

## 5. Teil 2: Angriffspunkte für θ ≥ 1 bei m = 14

Alle drei sind **vermutet**.

**(A) Farbweise Gleichheit in den (0, 0, 1)-Zweigen (H1, H2).** In diesen Zweigen gilt nach T2 θ = 1 und σ₃ = 0 in **jeder** Basis. Also spannen die Y_c-Stellen genau den Kern von V → D_c, und zwar in jeder Farbe einzeln (\|Y_c\| = 27 − dim D_c). Die Kette kennt die Summe (y = 53 über \|Ω\| = 16). Die Aufteilung auf die Farben hat sie nicht benutzt. Gerade an den Schlupf-0-Zeilen (H1 Zeile 2 mit 27 ≤ 28, H2 mit 24 = 24) fehlt laut `opus-14-3-theta.md` §8 eine Einheit „in der Farbhülle". Begründung der Vermutung: Eine Gleichheit in einer Zählung legt meist eine Struktur fest. Hier legt sie fest, dass kein Y-Pfad über den Kern seiner Farbe hinaus „verschenkt" wird. Bei billigen kollinearen Farben über einer Kernebene müssten dann die Y-Pfade dieser Farben den Kern exakt füllen. Das könnte der fehlende Preis sein. Ein erster Test wäre, die Dreiecksbilanz von §4 dort mit der Zusatzbedingung \|Y_c\| = 27 − dim D_c je Farbe neu zu zählen.

**(B) Basisstarre der Klasse n = 5 (14.8, (2, 2, 1) und (2, 2, 2)).** Nach T8 hat jeder überlebende Spann in jeder Basis d_Ω = d = 2, q = 2 und u ∈ {1, 2}. Beide Rahmenschranken sind dort scharf, und jede andere Basis muss wieder in diese beiden Tupel fallen. Begründung: Rang-eins-Tensoren im Spann, die nicht zur Basis gehören, erlauben einen Austausch. Bei 14.8 mit h* = 0 und n = 5 ist der Spann eng. Kann man ein zusätzliches Rang-eins-Element erzwingen, etwa aus der eindeutigen H-Relation, so führt der Austausch auf ein schon ausgeschlossenes Tupel oder auf d ≤ 1 (dann 14.7). Das verbindet sich mit dem Auftrag opus-14-8-siebener. Dessen Ergebnis kenne ich nicht.

**(C) H6 und H3 auf der gekürzten Tupelliste.** Bei π′ = 1, 2 hat `opus-14-3-theta.md` §7 die Tripeltabelle der 13.3-Kette nicht übertragen. Nach §2.3 bleiben bei 14.3 16 Tupel. Bei den vier Tupeln mit u + d_Ω + q = 1 ist θ = 1 erzwungen, bei den sechs mit Summe 2 gilt θ ≤ 2. Zusammen mit (K7) θ ≤ 2π′ und Fables (A2) bei π′ = 1 entfällt der Zweig θ = 2 für vier Tupel ganz. Bei H3 legt T1 σ₃ = 1 fest: Genau eine Farbe hat einen Y-Pfad weniger als ihren Kern. Begründung: Bei 13 hat die Kette θ = 2 bei π′ = 1 eigens ausgeschlossen (`chatgpt-13-3-pi-eins.md`). Bei 14 wäre ein Teil davon schon durch T1 erledigt, und die neu aufzustellende Tripeltabelle wird kleiner.

## 6. Hängestellen (Abbruchregel)

1. **q > 0 im Testmaterial** (§1.3). Nach drei Ansätzen (§7) hat kein Material q > 0. Die Schranken q ≤ g + d und d_Ω ≤ d sind nur übernommen, an Beispielen nicht scharf getestet. Die Herleitung von T1 hängt nicht daran. Die Ungleichung in T1 hängt daran.
2. **Hopcroft–Kerr über F₂** (§3.4, Punkt 2). Ich habe die Originalarbeit nicht gelesen. Ob ihre Aussage für bilineare Verfahren über F₂ in der von PV §2 gebrauchten Form gilt, bleibt offen. Gelesen habe ich nur `chatgpt-13-3-pi-vier.md` §1 und `fable-13-3-rest.md` §0.
3. **Tragweite der ⟨2,2,13⟩-Stelle** (§3.2, Punkt 2). Ich habe nicht jeden Klassenbericht vollständig gelesen, um auszuschließen, dass ein späterer Bericht `chatgpt-13-3-stationaritaet.md` §5 tragend benutzt.

## 7. Gescheiterte Ansätze

- **q > 0 erzeugen.** (1) Hopcroft–Kerr m = 5…8 mit 1 bis 4 beliebigen Rang-eins-Tensoren aufgefüllt. (2) Dieselben mit 3 bzw. 6 Rang-eins-Tensoren von linkem Rang eins aufgefüllt; das liefert g = 1, aber q = 0. (3) Drei Zufallsbasen je Spann über die Rang-eins-Elemente des Spanns. In allen Fällen ist q = 0 und d_Ω = d. Grund vermutlich: Aufgefüllte Spanne haben ihren Defekt in neuen Pfaden über Ω, die P(F^Ω) nicht vergrößern.
- **Endlosschleife bei den Zufallsbasen.** Die Kernberechnung benutzte zuerst die teilweise Reduktion `reduce` aus `gf2.py`. Die hält am ersten Bit ohne Pivot an und ist daher nicht linear. Ersetzt durch eine volle Reduktion (`full_reduce` in `rahmen.py`).
- **Die Identität als Ausschlusswerkzeug.** Ich habe versucht, mit T1 allein einen der Zweige H1–H6 zu leeren. Das gelingt nicht. Die Zahlen der Kette sind mit T1 verträglich (§1.2). T1 schneidet nur (0, 0, 0) und die θ-Werte über u + d_Ω + q ab.

## 8. Reproduktion

Ordner `moonshots/claude/opus-sechzehner-theta-karte/`, nur Python 3 mit Standardbibliothek:

- `gf2.py`: Kopie von `moonshots/claude/opus-sechzehner-schlupf/gf2.py` (Bitvektoren über F₂, Rang über GF(2^16), Laden der Verfahren aus `verfahren/`).
- `karte.py`: Restliste k = 1 aus DIM und den Filtern, Abgleich mit `char2-allgemein/chatgpt-f2-architektur/architecture.json`, Satz-I-Klassen, gekürzte Tupellisten (§§2.1, 2.3).
- `rahmen.py`: R1–R4 an 176 Basen (§1.3).
- `run.sh`: POSIX, führt beide Programme aus und vergleicht mit `referenz.txt`. Rückgabecode 0 auch mit `PYTHONSAFEPATH=1` und aus einem fremden Arbeitsordner. Laufzeit wenige Sekunden.

## 9. Gelesen, Offenlegung, Verbrauch

**Gelesen:**

- `CLAUDE.md`, der Auftrag, `versuche/V-SS-sechzehner-schlupf.md`;
- `moonshots/claude/opus-sechzehner-schlupf.md`;
- `moonshots/3213-fanokern/fable-beweisarchitektur-m13.md`;
- `char2-allgemein/chatgpt-f2-architektur.md` §§1–3, `chatgpt-f2-kubik-m12-15.md` §2, `chatgpt-restprofile-9-11.md` §§0, 3;
- `char2-allgemein/opus-14-3-theta.md`, `opus-m15-f2-lage.md`, `chatgpt-gegenlesung-m14-lage.md`;
- `moonshots/3213-fanokern/chatgpt-13-3-ohne-fuenfundfuenfzig.md`, `chatgpt-13-3-pi-vier.md` §§1–3, `gegenlesung-paarzahl.md`, `fable-13-3-rest.md` §0, `chatgpt-13-3-stationaritaet.md` §5, `begleitchat-lesenotiz.md` (Abschnitte zur 13.3-Kette);
- `a10-a12/fable-beweisarchitektur.md` §1, `opus-moonshot-a13-f2.md`, `codex-astra-a11-a12-f2.md` §1, `opus-gegenlesung-a13-restfall.md`;
- `stand.yml` (Einträge f2-m13-*, f2-m14-*, f2-14-7-*, f2-14-8-*, f2-m15-*, r-223), `lage-n2m.md`;
- Programme `architecture.py` und `fable-beweisarchitektur-m13/kern.py`;
- Suchtreffer nach „Hopcroft", „Alekseyev", „Shitov" und „⟨2,2," unter `moonshots/3213-fanokern/`.

**Offenlegung:** Aus dem Projektgedächtnis wurde mir nichts eingeblendet. Prüfurteile habe ich keine geschrieben. Die Marken „gegengelesen" stammen aus `stand.yml` und sind kein Status.

**Verbrauch:** eine Sitzung, keine Subagenten, keine Fremdmodell-Anfragen. Alle Rechenblöcke liefen unter einer Minute.
