Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz des Begleitchats zu A₉ bei u_Ω = 7: `chatgpt-a9-rho1-rho2.md` und `openrouter/astra-a9-rho3.md`

## ChatGPT, ρ = 1 und ρ = 2

**übernommen (Quelle)** — ChatGPT arbeitet die fünf Korrekturen aus der Gegenlesung von Claude Code ein (§1).
- Neu ist ein Prosa-Argument für den Nebenbefund: Vier kollineare Zweierblöcke spannen über jedem Körper der Charakteristik 2 genau sieben Dimensionen (6).
- Ebenfalls neu: der vollständige Satz zur reduziblen Kubik in Astras Inzidenzausschluss (7).

Für die beiden Zweige gilt:
- **ρ = 1:**
  - ein exakter Rangtest (11) an den beiden gemeinsamen Parametern;
  - daraus höchstens sieben reguläre defekte Geraden (13), über ein bipartites Argument;
  - eine Farbregel an Zweierblöcken (§2.3);
  - die Projektionsaussage (16) mit den Folgerungen (17) und (18);
  - t = 10 fällt.
- **ρ = 2:**
  - Normierung der gemeinsamen Nullstelle durch eine nicht singuläre Verschiebung (20), (21);
  - Semisimplizität (22) und d_K ≥ 6 (23);
  - Rangtest (25) mit der Ableitung modulo F·Tk sowie die Schranke (28).
  - Die simultane Scherung aus §6 der Vorarbeit ist am gemeinsamen Parameter singulär und liefert keinen Ausschluss (§3.4).
- **Abzählung (§4):** Sie ist eine Relaxation. Es bleiben 2880 Tupel bei ρ = 1 und 11356 bei ρ = 2. Beide Zweige bleiben offen; die fehlende Aussage ist jeweils ein gekoppeltes Matrixproblem (§2.6, §3.5).

## Astra (Codex), ρ = 3, K nicht kollinear

**übernommen (Quelle)** — Astra bringt einen neuen Quartiktest (I): Der Koeffizientenrang R_Φ der Vektorquartik Φ(n) = A_n m(n) ist höchstens sechs. Der Test hängt nur von der Y-Zerlegung ab. Weiter gilt nach Astra:
- **Trägergröße:** |K| ≥ 6, bei einer leeren Defektgeraden sogar |K| ≥ 8.
- **Über GF(8):** Sämtliche Y-Systeme mit neun Punkten verletzen (I); das ist eine vollständige Aufzählung.
- **Über GF(16):** Ein Y-System mit Quartikrang fünf erfüllt (I). Es scheitert erst am Operator- und Interpolationstest. Damit trägt (I) allein keinen allgemeinen Ausschluss.
- **Offen:** die simultane Interpolation (II) für allgemeine Körper der Charakteristik 2. Über GF(8) sind die Systeme mit mindestens zehn Y-Punkten nicht untersucht.

## Vom Chat nachgerechnet

**hergeleitet (Prosa)** — Skripte:
- Das Abzählskript von ChatGPT, Astras C++-Programm (mit `g++ -std=c++17 -O3` übersetzt) und Astras Python-Programm über GF(16) wurden ausgeführt. Alle drei enden mit Exitcode 0, und alle drei Ausgaben sind zeichengleich mit den abgedruckten Rohausgaben.

**hergeleitet (Prosa)** — Von Hand:
- **(6):** Die Projektion des letzten Faktors modulo F·n₀^[2] hat an vier Punkten Rang vier (quartische Monome). Der Kern liegt im dreidimensionalen Γ²(ker n₀) ⊗ F·n₀^[2] und enthält drei unabhängige P² ⊗ n₀^[2]. Das ergibt 4 + 3 = 7 und stimmt mit dem GF(8)-Befund von Claude Code überein.
- **(13):** Jede Abhängigkeit braucht auf beiden Seiten Mindestgrad drei, also mindestens neun Kanten. Höchstens acht Spalten sind also unabhängig. Bei Gesamtrang sieben folgt R_d ≤ 7.
- **(I):** Zehn Normalen mit unabhängigen Kubikauswertungen haben unabhängige Quartikauswertungen (Lagrange-Kubik mal Linearform). Der Raum der dort verschwindenden Quartiken hat also Dimension 5. Die Werte von Φ an den zehn Stellen sind Vielfache desselben Tk. Damit ist R_Φ ≤ 5 + 1.

**offen** — Nicht nachgerechnet:
- **ChatGPT:**
  - die Exaktheit von (10), (11) und (25);
  - (16) mit dem Formalargument über J = HP₁;
  - die Farbregel, (18) und (22)/(23);
  - die Kodierung der Filter im Abzählskript.
- **Astra:**
  - die Trägerschranken |K| ≥ 6 und |K| ≥ 8;
  - die Vollständigkeit der Bahnreduktion über GF(8);
  - die Äquivalenz von (II) mit dem Eigenbasisteil.

Beide Texte brauchen eine Gegenlesung durch eine andere Familie als OpenAI, also Claude Code oder Antigravity.

**offen** — Einordnung: Kein Zweig von u_Ω = 7 ist mit diesen beiden Texten neu geschlossen. Offen sind ρ = 1 (t ≥ 2), ρ = 2 und ρ = 3 jeweils mit nicht kollinearem K. Alle drei laufen auf ein gekoppeltes Interpolations- oder Matrixproblem hinaus, das sich bisher nur als endliche Rechnung über festen Körpern stellen lässt.
