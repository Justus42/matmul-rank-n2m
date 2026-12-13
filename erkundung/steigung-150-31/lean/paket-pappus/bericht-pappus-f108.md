Außerhalb der Stufen, ungeprüft, kein Status.

# Pappus-Verfahren F108: ⟨3,2,99⟩ mit 486 Produkten in Lean

Ausgangsstand ist `main` bei `bd36f6c` (Merge von PR #1043).

## Satzköpfe in `MatMulRank.Pappus` (Modul `YangBounds.PappusLift99`)

```lean
theorem rank99_upper_of_fourth (K : Type*) [Field K] (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1 ∧ a ≠ -1) :
    tensorRank K 3 2 99 ≤ 486

theorem rank99_bounds_of_fourth (K : Type*) [Field K] (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1 ∧ a ≠ -1) :
    477 ≤ tensorRank K 3 2 99 ∧ tensorRank K 3 2 99 ≤ 486

theorem rankSlope_upper_of_fourth (K : Type u) [Field K]
    (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1 ∧ a ≠ -1) : rankSlope K ≤ 54 / 11

theorem rankSlope_bounds_of_fourth (K : Type u) [Field K]
    (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1 ∧ a ≠ -1) :
    558 / 115 ≤ rankSlope K ∧ rankSlope K ≤ 54 / 11
```

`rankSlope` ist die Definition aus `PappusAsymptotic.lean`. Die Steigungsschranke
folgt wie in `PappusAsymptoticUpper.lean` aus `Subadditive.lim_le_div` bei n = 99
und 486/99 = 54/11. Die Untergrenze 477 kommt aus `yang_plus_one_from_twelve`
(2383 ≤ 5R), die Untergrenze der Steigung aus `rankSlope_lower`.

## Feldbedingung

Die Voraussetzung `∃ a : K, a ≠ 0 ∧ a ≠ 1 ∧ a ≠ -1` gilt genau für die Körper
außer 𝔽₂ und 𝔽₃. Das ist die angestrebte Bedingung. GF(4) und GF(9) brauchen kein
eigenes Zertifikat. Die Zertifikate über GF(4), GF(9) und GF(11) werden deshalb
nicht verwendet. Die Fallunterscheidung im Beweis:

- **2 = 0.** Alle Nenner des Zertifikats über 𝔽₂(t) sind Produkte von t und t + 1.
  Die Rechnung läuft in 𝔽₂[t] mit dem Skalenfaktor D = t³(t + 1)³. Das Verfahren
  wird bei t = a ausgewertet. D(a) ≠ 0 folgt aus a ≠ 0 und a ≠ −1.
- **3 = 0.** Die Nenner über 𝔽₃(t) sind Produkte von t, t + 1 und t + 2.
  Hier ist D = t²(t + 1)²(t + 2) = t²(t + 1)²(t − 1), ausgewertet bei t = a.
  D(a) ≠ 0 folgt aus a ≠ 0, −1 und 1.
- **Sonst** ist 6 ≠ 0. Das rationale Zertifikat hat Nenner 2, 3 und 6 nur in w.
  Mit 6w ist die Rechnung ganzzahlig. Sie wird über `Nat.cast` nach K übertragen.

## Neue Dateien

Alle unter `erkundung/steigung-150-31/lean/paket-pappus/`. Vorhandene Lean-Dateien
sind unverändert. Am Ende der Modulliste stehen zehn neue Zeilen.

| Datei | Inhalt |
| --- | --- |
| `PappusSplit.lean` | `checkRow`, `checkChunk`, `check_of_chunks`: setzt `check` aus Teilprüfungen zusammen |
| `PappusSigned.lean` | `pairOps`, `pair_sound`: ganze Zahlen als Differenz zweier natürlicher Zahlen, Zielwert 6 |
| `PappusPolyMod.lean` | `polyModOps p n e`, `polyMod_sound`: Polynome über 𝔽_p, Auswertung bei a ∈ K mit `CharP K p` |
| `PappusData99Q/Two/Three.lean` | Daten (generiert) |
| `PappusCheck99Q/Two/Three.lean` | je 108 Kernel-Prüfungen und `q99_check`, `two99_check`, `three99_check` (generiert) |
| `PappusLift99.lean` | Hauptsätze |
| `generate_f108.py` | Generator und Rückvergleich |

`polyModOps` und `pair_sound` sind neu und hängen nicht von `polyOps` oder `qOps` ab.
Für die Ziffern der Daten zu ℚ gilt dieselbe Kodierung wie bei `qOps`:
In Basis 256 steht 2n für n und 2n + 1 für −n − 1. Die Kernel-Prüfung rechnet aber
mit Paaren natürlicher Zahlen statt mit `Int`. Ein lokaler Test mit `qOps25`
war für denselben Teilblock etwa siebenmal langsamer.

`polyModOps p n e` liest jeden Matrixeintrag als n Ziffern zur Basis p. Das sind die
Koeffizienten aufsteigend in t. Die Basis ist pⁿ, mit n = 9 für p = 2 und n = 7
für p = 3. Ein Ausgabeeintrag besteht den Test, wenn alle Koeffizienten von
Summe + (falls Diagonale) e durch p teilbar sind. Dabei ist e die Koeffizientenliste
von −D in [0, p). `two99Target_value` und `three99Target_value` rechnen den Wert
von e bei a nach.

## Abgleich mit den JSON-Quellen

Alle Quellen liegen in `erkundung/steigung-fuenf/pappus/`. `generate_f108.py` prüft
zuerst die SHA-256-Werte.

| JSON | Lean-Modul | SHA-256 |
| --- | --- | --- |
| `3x2x99-r486-q-f108.json` | `PappusData99Q` (`q99`) | `892590267d73ab253692029b5e5f9dcb46d16f71313e4591f8351cf156472c64` |
| `3x2x99-r486-f2t-f108.json` | `PappusData99Two` (`two99`, `two99Target`) | `6e59e25680da8a65fa8f41f1fa471faf55747f3e16880f47aa8b66545dea0e65` |
| `3x2x99-r486-f3t-f108.json` | `PappusData99Three` (`three99`, `three99Target`) | `9483d24c16151483b3fc618197674925ec8bb06dcc8b378c4783e780238cbdda` |

Für 𝔽_p(t) bildet das Skript zu jedem Produkt das kgV s_u der Nenner von u und das
kgV s_w der Nenner von w. v hat keine Nenner, das prüft das Skript. D ist das kgV
aller Produkte s_u · s_w. Das Skript bricht ab, wenn D nicht dem erwarteten Wert
entspricht. u wird mit s_u multipliziert, w mit D/s_u.

Mit `--check` liest das Skript die gespeicherten Lean-Dateien. Es zerlegt jede Zahl
durch Division mit Rest und vergleicht jeden Eintrag exakt mit dem JSON. Bei ℚ
gilt Ziffer/Faktor = Eintrag. Bei 𝔽_p(t) gilt Polynom · Nenner = Zähler · Faktor
in 𝔽_p[t]. Das Skript prüft auch, dass das Produkt der drei Faktoren D ergibt
und dass kein Rest übrig bleibt. Außerdem vergleicht es die drei Check-Module
zeichengleich mit der Erzeugung. Der Aufruf aus dem Repository-Stamm:

```console
$ python3 -I erkundung/steigung-150-31/lean/paket-pappus/generate_f108.py --check
3x2x99-r486-q-f108.json: 486 terms, 243486 coefficients match
3x2x99-r486-f2t-f108.json: 486 terms, 243486 coefficients match
3x2x99-r486-f3t-f108.json: 486 terms, 243486 coefficients match
PappusCheck99Q.lean: 108 chunks of 11 columns
PappusCheck99Two.lean: 108 chunks of 11 columns
PappusCheck99Three.lean: 108 chunks of 11 columns
```

## Kernel-Prüfung

Je Zertifikat sind 1188 Paare von Matrixeinheiten mit je 297 Ausgabeeinträgen zu
prüfen, also 352 836 Identitäten. Ein erster lokaler Versuch mit einem einzigen
`decide +kernel` je linker Eingabeposition (wie in `PappusLift25`) und `Int`-Arithmetik
war nach 90 Sekunden schon bei 10,7 GB Speicher. Ich habe ihn abgebrochen.

Deshalb teilt `PappusSplit` die Prüfung in eigene Deklarationen auf. Jede gilt für
eine linke Eingabeposition (i, j), eine rechte Zeile k und einen Block von 11 Spalten
der rechten Eingabe. Das sind 3 · 2 · 2 · 9 = 108 Sätze je Zertifikat, jeder mit
`decide +kernel` und `maxHeartbeats 0`. `check_of_chunks` setzt sie über
`upto_succ`, `upto_two` und `upto_three` wieder zu `check … = true` zusammen. Danach
liefert der vorhandene Konstruktor `algorithm` aus `PappusCheck` den Algorithmus.
`rank99_upper_of_fourth` braucht `maxRecDepth 100000`, weil die Elaboration die
Länge der Liste mit 486 Einträgen auswertet. Lokal blieb jeder der drei
Lean-Prozesse unter 3 GB.

## Bauzeiten

GitHub Actions, Paketlauf, alle drei Prüfmodule parallel:

| Modul | Bauzeit |
| --- | --- |
| `PappusCheck99Q` | 1286 s |
| `PappusCheck99Three` | 1480 s |
| `PappusCheck99Two` | 1669 s |
| `PappusData99*` | je 5–8 s |
| `PappusSplit`, `PappusSigned`, `PappusPolyMod`, `PappusLift99` | je 1–2 s |

Der Schritt „Build exactly the listed modules“ dauerte für die ganze Modulliste
31,5 Minuten (07:24:30 bis 07:56:02 UTC). Den ganzen Lauf meldet Actions mit
etwa 34 Minuten. `timeout-minutes` ist unverändert bei 120.
Lokal (4 Kerne, 16 GB) brauchten die drei Prüfmodule parallel 880 s, 1136 s
und 1370 s.

## GitHub Actions und Axiome

Endstand für die Lean-Dateien ist Commit `e2abd78590ab3f95e06b2f0d0438a6f8a04d027e`.
Der [Paketbau mit Axiomprüfung](https://github.com/Justus42/matmul-rank-n2m/actions/runs/49081488286)
war erfolgreich. Ich habe ihn per `workflow_dispatch` auf dem Zweig gestartet,
weil der Pfadfilter des Workflows `paket-pappus/` nicht enthält. Ein Push ohne
Änderung der Modulliste löst den Lauf also nicht aus. Der vom PR ausgelöste
Lauf zum ersten Commit (`706ef13`) hatte noch einen Fehler in `PappusLift99`.
Ich habe ihn abgebrochen. Spätere Commits ändern nur diesen Bericht.

`#print axioms` im Paketlauf:

```text
'MatMulRank.Pappus.rank99_upper_of_fourth' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Pappus.rank99_bounds_of_fourth' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Pappus.rankSlope_upper_of_fourth' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Pappus.rankSlope_bounds_of_fourth' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Die 324 Teilprüfungen brauchen nur `propext`. Die drei Sätze `q99_check`,
`two99_check` und `three99_check` brauchen `propext` und `Quot.sound`, ebenso
`check_of_chunks` und `polyMod_sound`. `pair_sound` braucht alle drei
Standardaxiome. Kein `sorry` und kein `native_decide`.
Den genauen Rang von ⟨3,2,99⟩ lässt dieses Paket offen.
