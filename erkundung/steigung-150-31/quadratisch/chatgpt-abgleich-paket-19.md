Außerhalb der Stufen, ungeprüft, kein Status.

**übernommen (Quelle)** — Lesestand: `Justus42/matmul-rank-n2m`, `main` @ [`87fdc02de64ce9d1a0b070c65ba52d5547bf1a7c`](https://github.com/Justus42/matmul-rank-n2m/commit/87fdc02de64ce9d1a0b070c65ba52d5547bf1a7c), 07.12.2026. PR #620 ist gemergt (Merge-Commit `31da95fb41e6431bcd3deee823356397100c3091`). Die Auftragsdatei wurde zuerst auf `main` vollständig gelesen und danach am fixierten Commit nochmals abgerufen; die fachlichen Quellen wurden an diesem Commit gelesen.

# Aussagen-Abgleich zu Lean-Paket 19

**hergeleitet (Prosa)** — Ergebnis: Die beiden Zielaussagen, die gemeinsamen Definitionen, die Solution-Satzköpfe, die Comparator-Konfiguration und die mathematische Abdeckung aller fünf Restklassen stimmen überein. Im Bericht stimmen die nachprüfbaren Fundstellen, Dateiangaben, direkten Importe und Zahlenbilanzen. Der vollständige transitive Import-Abschluss und die tatsächlichen Axiomabhängigkeiten werden hier nicht unabhängig reproduziert. Es gibt keinen gefundenen inhaltlichen Widerspruch in den beiden Zielsätzen.

**übernommen (Quelle)** — Pfadkürzel im Folgenden: `Pj/` steht für `erkundung/steigung-150-31/lean/paket-j/`, `M/` für `lean/MatMulRank/`. Zeilennummern beziehen sich auf die Quellen am oben angegebenen Commit. Alle fünf Dateien von P19 wurden vollständig gelesen; das Verzeichnis enthält genau diese fünf Dateien.

## 1. Aussagen

**Urteil: stimmt überein.**

**übernommen (Quelle)** — `P19/ChallengeBundle.lean:99–101`:

```lean
theorem rank_three_two_yang_plus_one (K : Type u) [Field K] (m : ℕ) (hm : 12 ≤ m) :
    24 * m + 7 ≤ 5 * tensorRank K 3 2 m := by
  sorry
```

**übernommen (Quelle)** — `P19/ChallengeBundle.lean:106–108`:

```lean
theorem rank_three_two_slope_1647_340 (K : Type u) [Field K] (m : ℕ) :
    1647 * m ≤ 340 * tensorRank K 3 2 m := by
  sorry
```

**hergeleitet (Prosa)** — Beide Deklarationen stehen im Namensraum `MatMulRank` (Z. 91–110). `K : Type u` mit beliebiger Universumsebene und `[Field K]` erfasst jeden Körper, insbesondere auch Charakteristik 2. Es gibt keine zusätzliche Voraussetzung an Charakteristik, Kardinalität, algebraische Abgeschlossenheit oder Ordnung des Körpers. `m : ℕ` ist beliebig; nur bei (Y) ist `12 ≤ m` vorausgesetzt. Die Parameter `3 2 m` bezeichnen in dieser Reihenfolge das Produkt einer 3×2- mit einer 2×m-Matrix. Beide Ungleichungen liegen in ℕ, nicht im Körper K. Insbesondere werden die Faktoren 5, 340, 24 und 1647 nicht modulo der Charakteristik ausgewertet. Division, Abrundung und Aufrundung stehen nicht im Satztyp. Die Köpfe sind auch mit `erkundung/stufe14-vorbereitung.md:11–17` identisch, bis auf Reihenfolge und den abschließenden Beweisterm in der Challenge.

**hergeleitet (Prosa)** — Schreibe R für `tensorRank K 3 2 m`. Da R eine natürliche Zahl ist, ist (Y) äquivalent zu R ≥ ⌈(24m+7)/5⌉, und (S) zu R ≥ ⌈1647m/340⌉ (Division hier in ℚ). Ferner gilt ⌈(24m+7)/5⌉ = ⌈(24m+2)/5⌉+1, da die beiden rationalen Ausdrücke sich um genau 1 unterscheiden. Keine dieser Schreibweisen ändert den Lean-Satz. Wegen der Existenz eines Algorithmus minimaler Länge (Kontrollpunkt 2) ist eine Schranke für R gleichwertig mit derselben Schranke für die Länge jedes bilinearen Verfahrens.

**hergeleitet (Prosa)** — Für m<12 ist (Y) eine Implikation mit unerfüllbarer Voraussetzung, also keine Aussage über den Rang dieser Formate. Insbesondere werden m=9,10,11 nicht von (Y) beansprucht. (S) gilt auch für 0≤m<12; bei m=0 reduziert sie sich auf 0≤340R und ist trivial. Tatsächlich ist R=0, da die Ausgabematrix keine Spalten hat. Bei m>0 ist (S) eine nichttriviale Ranguntergrenze. Das entspricht exakt dem Auftrag und der Vorarbeit §1.

## 2. Definitionen

**Urteil: stimmt überein.**

**hergeleitet (Prosa)** — Der vollständige Textblock einschließlich beider Marker wurde aus `P19/ChallengeBundle.lean:57–89` und `M/Definitions.lean:26–58` extrahiert und per String-Gleichheit verglichen: 33 Zeilen, Gleichheit `true`, ohne Normalisierung des Textes innerhalb des Blocks. Auch die vier `public import`-Zeilen stimmen exakt überein. Die Modulpräambel mit `@[expose] public section` stimmt ebenfalls. Dies ist ein eigener Quelltextvergleich, nicht bloß eine Übernahme der Behauptung in `bericht-19.md:204–207`.

**übernommen (Quelle)** — Wortlaut der relevanten Deklarationen in `P19/ChallengeBundle.lean:72–77,84–85`, identisch in `M/Definitions.lean:41–46,53–54`:

```lean
structure BilinearAlgorithm (K : Type u) [Field K] (n l m r : ℕ) where
  alpha : Fin r → (Matrix (Fin n) (Fin l) K →ₗ[K] K)
  beta : Fin r → (Matrix (Fin l) (Fin m) K →ₗ[K] K)
  coeff : Fin r → Matrix (Fin n) (Fin m) K
  correct : ∀ (A : Matrix (Fin n) (Fin l) K) (B : Matrix (Fin l) (Fin m) K),
    A * B = ∑ k : Fin r, (alpha k A * beta k B) • coeff k
```

```lean
noncomputable def tensorRank (K : Type u) [Field K] (n l m : ℕ) : ℕ :=
  sInf {r : ℕ | Nonempty (BilinearAlgorithm K n l m r)}
```

**hergeleitet (Prosa)** — Für n=3 und l=2 haben die Eingaben die Dimensionen 3×2 und 2×m, die Ausgabe 3×m. `Fin r` zählt exakt r Summanden. Die beiden Faktoren jedes Summanden sind K-lineare Funktionale auf den jeweiligen Eingaberäumen; `coeff k` ist eine feste Ausgabematrix. Die Korrektheitsgleichung ist für alle Eingaben vorgeschrieben und verwendet gewöhnliche Matrixmultiplikation. Die Summanden sind einfache Tensoren (eventuell Nulltensoren); durch Auswerten auf Paaren von Basisvektoren ist die Gleichheit bilinearer Abbildungen äquivalent zur Gleichheit der zugehörigen Tensoren, auch über endlichen Körpern. Umgekehrt liefert jede Zerlegung in einfache Tensoren solche Funktionale und Ausgabematrizen. Nullsummanden ändern das Minimum nicht. Damit ist der gemeinte Rang weder Border-Rang noch eine symmetrische oder sonstige eingeschränkte Rangvariante.

**hergeleitet (Prosa)** — Nichtleerheit: Indiziere den Schulalgorithmus durch (i,j,h) ∈ `Fin n × Fin l × Fin m`, identifiziert mit `Fin (n*l*m)`. Wähle α_(i,j,h)(A)=A_ij, β_(i,j,h)(B)=B_jh und C_(i,j,h)=E_ih. Die (i,h)-Komponente der Summe ist ∑_j A_ij B_jh, genau die Komponente von A*B. Auch bei einer Nulldimension funktioniert die leere Summe: Entweder ist die Ausgabe leer oder die innere Summe ist null. Somit enthält die Menge der Längen stets n*l*m; für das Zielformat insbesondere 6m. Jede nichtleere Teilmenge von ℕ besitzt ein kleinstes Element, und dieses ist ihr Infimum. Die Definition liefert daher das tatsächlich angenommene Minimum, nicht nur eine untere Schranke. Mathlibs Konvention für das Infimum der leeren Menge spielt hier keine Rolle.

**übernommen (Quelle)** — Rangbrücke, `M/Solution.lean:63–64`:

```lean
theorem tensorRank_eq_yangBounds (K : Type u) [Field K] (n l m : ℕ) :
    tensorRank K n l m = YangBounds.tensorRank K n l m := by
```

**hergeleitet (Prosa)** — Die Brücke hat die korrekte Richtung für die `rw`-Aufrufe in P19 und keine zusätzliche Voraussetzung. Sie ist allgemein in den drei Formaten. Ihr Körper (Z. 65–76) benutzt in einer Richtung die angenommene Länge eines YangBounds-Algorithmus und in der anderen die Nichtleerheit und Annahme des Infimums der MatMulRank-Längen, jeweils mit einer Umwandlung der Algorithmen. Die verwendeten Umwandlungssätze und tieferen Grundlagen wurden nicht separat untersucht; dies ist für die Schnittstellenkontrolle nicht erforderlich.

## 3. Solution und Comparator

**Urteil: stimmt überein.**

**übernommen (Quelle)** — `P19/SolutionBundle.lean:33–35`:

```lean
theorem rank_three_two_yang_plus_one (K : Type u) [Field K] (m : ℕ) (hm : 12 ≤ m) :
    24 * m + 7 ≤ 5 * tensorRank K 3 2 m :=
  yang_plus_one_from_twelve K m hm
```

**übernommen (Quelle)** — `P19/SolutionBundle.lean:39–42`:

```lean
theorem rank_three_two_slope_1647_340 (K : Type u) [Field K] (m : ℕ) :
    1647 * m ≤ 340 * tensorRank K 3 2 m := by
  rw [tensorRank_eq_yangBounds]
  exact YangBounds.lower_bound_slope_1647_340 K m
```

**übernommen (Quelle)** — Der für den ersten Satz verwendete Bündelsatz, `P19/YangPlusOneBundle.lean:46–47`:

```lean
theorem yang_plus_one_from_twelve (K : Type u) [Field K] (m : ℕ) (hm : 12 ≤ m) :
    24 * m + 7 ≤ 5 * tensorRank K 3 2 m := by
```

**hergeleitet (Prosa)** — Eigener automatischer Vergleich der beiden `theorem`-Köpfe von Challenge und Solution (je vom Wort `theorem` bis vor ` :=`): Gleichheit `true` für beide in derselben Reihenfolge. Beide Dateien verwenden `namespace MatMulRank` und `universe u`. Die Solution importiert `MatMulRank.Definitions`, nicht die Challenge. Die erste Delegation hat genau den geforderten Typ. Bei der zweiten wird R über die Rangbrücke ersetzt, danach ist das Ziel exakt der Satz aus P18 (siehe Kontrollpunkt 4). Kein zusätzlicher Parameter und keine Spezialisierung des Körpers kommen hinzu.

**übernommen (Quelle)** — `P19/comparatorBundle.json:1–6`, vollständig:

```json
{
  "challenge_module": "MatMulRank.ChallengeBundle",
  "solution_module": "MatMulRank.SolutionBundle",
  "theorem_names": ["MatMulRank.rank_three_two_yang_plus_one", "MatMulRank.rank_three_two_slope_1647_340"],
  "permitted_axioms": ["propext", "Quot.sound", "Classical.choice"]
}
```

**hergeleitet (Prosa)** — Beide Modulnamen entsprechen den für den Build beschriebenen Ablagepfaden, und die Liste enthält genau die beiden vollqualifizierten Zielnamen. Die Menge der erlaubten Axiome besteht genau aus `propext`, `Quot.sound` und `Classical.choice`; die Reihenfolge gegenüber der Axiomausgabe im Bericht ist ohne Belang für den Mengenabgleich. `sorryAx` wird nicht zugelassen. Die `#print axioms`-Anweisungen in `SolutionBundle.lean:46–47` und `YangPlusOneBundle.lean:76` betreffen die richtigen Deklarationen. Die beiden `sorry` in der Challenge sind erwartete Platzhalter; die Solution und der Bündelsatz enthalten keine solchen Platzhalter in ihren Termen.

**offen** — Die tatsächlichen Axiomabhängigkeiten sind als Build-Ausgabe in `bericht-19.md:132–140,149–157` dokumentiert, aber hier nicht unabhängig am elaborierten Term geprüft. Der Comparator selbst wurde laut Bericht Z. 315 nicht ausgeführt. Auch hier kein Lean- oder Comparator-Lauf, gemäß Auftrag. Die Aussage- und Konfigurationsgleichheit ist von diesem offenen Ausführungsschritt zu unterscheiden.

## 4. Fallunterscheidung und verwendete Satzköpfe

**Urteil: stimmt überein.**

### 4.1 Wörtliche Köpfe aller sieben Bausteine

**übernommen (Quelle)** — `P12/YangPlusOneAnyChar.lean:92–94` (`YangBounds`):

```lean
theorem lower_bound_yang_plus_one_four_mod_five (K : Type u) [Field K]
    (m : ℕ) (hm : 14 ≤ m) (hmod : m % 5 = 4) :
    24 * m + 7 ≤ 5 * YangBounds.tensorRank K 3 2 m := by
```

**übernommen (Quelle)** — `P14/SlopeTwentyOne.lean:902–904` (`YangBounds`):

```lean
theorem lower_bound_yang_plus_one_seventeen_all (K : Type u) [Field K] (m : ℕ)
    (hm : 17 ≤ m) (hmod : m % 5 = 0 ∨ m % 5 = 1) :
    24 * m + 7 ≤ 5 * YangBounds.tensorRank K 3 2 m := by
```

**übernommen (Quelle)** — `P15/SlopeFifteen.lean:1419–1420` (`YangBounds`):

```lean
theorem lower_bound_yang_plus_one_fifteen (K : Type u) [Field K] :
    24 * 15 + 7 ≤ 5 * YangBounds.tensorRank K 3 2 15 := by
```

**übernommen (Quelle)** — `P16/SlopeSixteenCharTwoWzeroR1.lean:1135–1136` (`YangBounds`):

```lean
theorem lower_bound_yang_plus_one_sixteen_any (K : Type*) [Field K] :
    24 * 16 + 7 ≤ 5 * YangBounds.tensorRank K 3 2 16 := by
```

**übernommen (Quelle)** — `M/SolutionFamily.lean:33–34` (`MatMulRank`, B-036):

```lean
theorem lower_bound_family (K : Type u) [Field K] (k : ℕ) (hk : 1 ≤ k) :
    24 * k + 11 ≤ tensorRank K 3 2 (5 * k + 2) := by
```

**übernommen (Quelle)** — `M/SolutionFamily3.lean:33–34` (`MatMulRank`, B-037):

```lean
theorem lower_bound_family3 (K : Type u) [Field K] (k : ℕ) (hk : 2 ≤ k) :
    24 * k + 16 ≤ tensorRank K 3 2 (5 * k + 3) := by
```

**übernommen (Quelle)** — `P18/SlopePairSpace.lean:700–701` (`YangBounds`):

```lean
theorem lower_bound_slope_1647_340 (K : Type u) [Field K] (m : ℕ) :
    1647 * m ≤ 340 * YangBounds.tensorRank K 3 2 m := by
```

**hergeleitet (Prosa)** — Alle sieben Köpfe setzen nur `[Field K]` voraus; `Type*` im Satz für m=16 bezeichnet eine universumspolymorphe Typvariable und beschränkt K nicht auf eine feste Universumsebene. Die YangBounds-Bausteine haben durchgehend die Formatparameter `3 2 m` bzw. `3 2 15` und `3 2 16`. B-036/B-037 stehen bereits im Zielnamensraum und benötigen im Bündelsatz kein erneutes `rw`. Die Brücke aus Kontrollpunkt 2 macht die jeweils anderen Aussagen unmittelbar verwendbar.

### 4.2 Unabhängige Restklassenrechnung

**hergeleitet (Prosa)** — Sei m≥12, q=⌊m/5⌋ und r=m mod 5. Der euklidische Divisionsalgorithmus ergibt m=5q+r und 0≤r<5. Damit ist die Disjunktion in `YangPlusOneBundle.lean:48–49` vollständig und disjunkt; jeder Restfall tritt genau einmal auf. In der folgenden Tabelle bedeutet R immer der Rang über demselben Körper K und für das aktuelle m.

| Rest r | Konsequenz aus m≥12 | Tatsächlicher Aufruf (P19/YangPlusOneBundle.lean) | Voraussetzung erfüllt? |
|---|---|---|---|
| 0, m=15 | q=3 | Z. 54: `…_fifteen K` | Ja, nach `subst h15` genau m=15. |
| 0, m≠15 | q≥4, m≥20 | Z. 55: `…_seventeen_all K m (by omega) (Or.inl h)` | Ja, 17≤m und linke Disjunktion. |
| 1, m=16 | q=3 | Z. 60: `…_sixteen_any K` | Ja, nach `subst h16` genau m=16. |
| 1, m≠16 | q≥4, m≥21 | Z. 61: `…_seventeen_all K m (by omega) (Or.inr h)` | Ja, 17≤m und rechte Disjunktion. |
| 2 | q≥2 | Z. 63–65: `lower_bound_family K k (by omega)` | Ja, k=q≥2≥1. |
| 3 | q≥2 | Z. 67–69: `lower_bound_family3 K k (by omega)` | Ja, k=q≥2, genau geforderte Schranke. |
| 4 | q≥2, m≥14 | Z. 72: `…_four_mod_five K m (by omega) h` | Ja, 14≤m und r=4. |

**hergeleitet (Prosa)** — Details der beiden Unterteilungen: Bei r=0 ist der größte Wert unter 15 gleich 10, bei r=1 der größte Wert unter 16 gleich 11; beide widersprechen m≥12. Ohne 15 bzw. 16 kommen erst 20 bzw. 21 in Frage. Bei r=4 ist der größte Wert unter 14 gleich 9. Die bei den drei Restklassen 0,1,4 jeweils vorher ausgeführte Rangumformung (`rw [tensorRank_eq_yangBounds]`, Z. 51,57,71) ändert nur den Rangnamensraum. Nach Einsetzen der Restklassenhypothesen sind die Ziele genau die Schlussungleichungen der betreffenden Köpfe. Die von `omega` verlangten arithmetischen Tatsachen folgen aus linearer natürlicher Arithmetik mit konstantem Modul 5.

**hergeleitet (Prosa)** — Rest 2: Aus m=5k+2≥12 folgt k≥2, und die tatsächliche Voraussetzung von B-036 lautet nur k≥1. B-036 liefert 24k+11≤R. Multiplikation mit 5 ergibt

\[
24m+7=24(5k+2)+7=120k+55=5(24k+11)\le5R.
\]

Die Umrechnung ist in beide Richtungen äquivalent. Dass B-036 auch k=1 (m=7) erfasst, erweitert den Bündelsatz nicht: dessen äußere Voraussetzung bleibt m≥12.

**hergeleitet (Prosa)** — Rest 3: Aus m=5k+3≥12 folgt k≥2 (bei k≤1 wäre m≤8). B-037 liefert 24k+16≤R. Hier ist

\[
24m+7=24(5k+3)+7=120k+79=5(24k+16)-1.
\]

Damit 24m+7≤5(24k+16)≤5R. Umgekehrt liefert wegen der Ganzzahligkeit von R die Bündelungleichung R≥24k+16: Wäre R≤24k+15, dann 5R≤120k+75<120k+79. Also ist auch hier die Aussage äquivalent zur Familienuntergrenze auf dem gemeinsamen Parameterbereich. Der Unterschied von 1 im Zähler ist kein Rundungsfehler. In Lean bleiben beide Seiten natürliche Zahlen; der Rechenschritt kann direkt als 120k+79≤120k+80 formuliert werden, ohne Subtraktion.

**hergeleitet (Prosa)** — Randwerte: m=12,13,14,15,16 laufen der Reihe nach durch die Restklassen 2,3,4,0,1. Die Zieluntergrenzen für R sind entsprechend 59,64,69,74,79. Bei m=17 greift bereits B-036 mit k=3; der Satz mit Schwelle 17 ist ausdrücklich nur für Rest 0 oder 1 zuständig und wird dort erstmals bei 20 bzw. 21 aufgerufen. `lower_bound_yang_plus_one_small_any` wird nicht benötigt. Es bleibt kein m≥12 unberücksichtigt.

**hergeleitet (Prosa)** — Die Steigung (S) braucht keine Fallunterscheidung: Nach `rw [tensorRank_eq_yangBounds]` in `SolutionBundle.lean:41` wird `lower_bound_slope_1647_340 K m` mit exakt denselben m und K aufgerufen (Z. 42). Der Satzkopf aus P18 hat keine Schwelle und keine Charakteristikannahme. Insbesondere wird (S) nicht aus (Y) durch einen unzulässigen Grenzübergang abgeleitet, sondern direkt übernommen.

**offen** — Die Beweisterme hinter den sieben Bausteinen sind nicht Gegenstand dieses Abgleichs. Die Arithmetik und das Zusammensetzen ihrer Satztypen wurden geprüft; die Ausführung der Lean-Taktik `omega` ist nicht erneut getestet.

## 5. Bericht

**Urteil: stimmt überein im überprüfbaren Umfang; der vollständige transitive Import-Abschluss bleibt offen.**

**hergeleitet (Prosa)** — Eigener Zeilen- und Dateiabgleich zu `P19/bericht-19.md:24–70`:

| Datei / Deklaration | Bericht | Quelle am fixierten Commit |
|---|---|---|
| `YangPlusOneBundle.lean` | 76 Zeilen | 76 |
| `ChallengeBundle.lean` | 110 Zeilen | 110 |
| `SolutionBundle.lean` | 47 Zeilen | 47 |
| `comparatorBundle.json` | 6 Zeilen | 6 |
| `yang_plus_one_from_twelve` | 46 | 46 |
| `rank_three_two_yang_plus_one` (Challenge/Solution) | 99 / 33 | 99 / 33 |
| `rank_three_two_slope_1647_340` (Challenge/Solution) | 106 / 39 | 106 / 39 |
| P12 `…_four_mod_five` | 92 | 92 |
| P14 `…_seventeen_all` | 902 | 902 |
| P15 `…_fifteen` | 1419 | 1419 |
| P16 `…_sixteen_any` | 1135 | 1135 |
| P18 `…_slope_1647_340` | 700 | 700 |
| B-036/B-037 | richtige Dateien, ohne Zeile | jeweils Z. 33 |
| `tensorRank_eq_yangBounds` | 63 (Bericht Z. 90) | 63 |

**hergeleitet (Prosa)** — Die Zeilenzahlen zählen Textzeilen ohne eine zusätzliche Leerzeile nach dem letzten Zeilenumbruch. Die im Bericht abgedruckte JSON-Konfiguration stimmt mit der Quelldatei überein. Die Challenge-Platzhalter befinden sich wie angegeben in Z. 101 und 108; die drei Axiomabfragen in den angegebenen Zeilen 76, 46, 47. Die Kopfrechnung und der Geltungsbereich in Bericht Z. 74–92 stimmen mit der unabhängigen Rechnung unter Kontrollpunkt 4 überein.

**übernommen (Quelle)** — Direkte Importe von `P19/SolutionBundle.lean:3–6`:

```lean
public import MatMulRank.Definitions
public import MatMulRank.Solution
public import MatMulRank.YangPlusOneBundle
public import YangBounds.SlopePairSpace
```

**übernommen (Quelle)** — Direkte Importe von `P19/YangPlusOneBundle.lean:3–10`:

```lean
public import MatMulRank.Definitions
public import MatMulRank.Solution
public import MatMulRank.SolutionFamily
public import MatMulRank.SolutionFamily3
public import YangBounds.YangPlusOneAnyChar
public import YangBounds.SlopeFifteen
public import YangBounds.SlopeTwentyOne
public import YangBounds.SlopeSixteenCharTwoWzeroR1
```

**hergeleitet (Prosa)** — Auf der ersten Stufe der Abhängigkeiten stimmt der Bericht exakt: Solution und Bündelsatz sind die zwei P19-Module; die Challenge importiert nur Mathlib und wird von keinem der beiden importiert. Die vier aus `lean/MatMulRank/` benutzten Module werden tatsächlich eingebunden, ebenso die fünf externen YangBounds-Endmodule aus P12, P14, P15, P16 und P18. `SolutionFamily.lean:3–5` und `SolutionFamily3.lean:3–5` binden jeweils Definitions, Solution und FamEndsatz bzw. Fam3Endsatz ein. Eine direkte Einbindung konkurrierender Challenge-Dateien oder der gleichnamigen P18-Solution findet nicht statt.

**hergeleitet (Prosa)** — Eigene Zählung der Pfadliste in `bericht-19.md:253–280`: 26 unterschiedliche Einträge. Darin 9 neue Dateien, nämlich eine aus P12, eine aus P15, sechs aus P16 und eine aus P18; die restlichen 17 sind die im Bericht genannte Kette. Die 29 temporären Kopien für den Build sind zahlenmäßig 26 Abhängigkeiten + 3 P19-Lean-Dateien. Die für den Import-Abschluss genannte Zahl ist 114=86+26+2. Der Unterschied von 29 Kopien zu 28 importierten Erkundungsmodulen ist durch die separat gebaute, aber nicht importierte Challenge erklärt. In der berichteten Liste stehen keine `*Probe.lean`-Dateien, keine Challenge-Dateien und keine Solution-Dateien aus P1 bis P18. Alle direkt importierten externen YangBounds-Endmodule sind darin enthalten. Dies ist ein Abgleich der berichteten Liste und des einsehbaren Anfangs des Importgraphen, kein eigener transitiver Traversierungslauf.

**übernommen (Quelle)** — Bericht Z. 232–291 beschreibt zwei getrennte Erhebungen des vollständigen Import-Abschlusses, einmal aus der Lean-Umgebung, einmal aus den Importzeilen mit Python. Beide sollen 114 Module liefern. Die Liste unterscheidet den Import-Abschluss von einer engeren Abhängigkeit auf Konstantenebene. Letztere wurde laut Bericht nicht ermittelt. Die neun neuen Dateien stimmen auch mit der in der Vorarbeit §3 aufgeführten Liste überein; siehe die Leseumfangsnotiz am Ende.

**offen** — Die vollständige Transitivität (einschließlich der 86 Hauptbaumdateien und der Zuordnung jeder temporären Kopie), die Gleichheit der 17 Kettendateien mit einem anderen Zweig, die Build-Protokolle, Prüfsummen der Notizdateien und die tatsächliche Comparator-Ausführung wurden nicht selbst nachgerechnet. Eine unabhängige Rekonstruktion des gesamten Import-Abschlusses würde über die vorgegebene Leseliste hinausgehende Importzeilen weiterer Dateien oder einen Lean-Lauf benötigen. Der Bericht ist hierzu intern konsistent und enthält keinen im zulässigen Ausschnitt feststellbaren Widerspruch. Das ist keine unabhängige Bestätigung sämtlicher 114 Module.

### Zusatzhinweis zur Vorarbeit §1 (keine Abweichung der Zielaussagen)

**hergeleitet (Prosa)** — Die dortige Formulierung, die Steigung sei ab m≥32 stärker als Yang+1, ist für die rationalen rechten Untergrenzen korrekt: 1647/340−24/5=3/68 und `(3/68)m > 7/5` genau für ganze m≥32. Bei ganzzahligen Ranguntergrenzen kann nach Aufrundung jedoch noch Gleichstand auftreten. Zum Beispiel m=33: ⌈(24·33+7)/5⌉=160 und ⌈1647·33/340⌉=160. Auch unterhalb 32 kann es Gleichstand geben. Präziser für eine spätere Darstellung: Die rationalen Schranken kreuzen sich zwischen 31 und 32; für die ganzzahligen Schranken ist (S) ab 32 mindestens so stark und (Y) für 12≤m≤31 mindestens so stark. Beide Lean-Aussagen sind unverändert richtig formuliert. Der Hinweis betrifft nur das vergleichende Wort „stärker“ in der Vorarbeit.

## Schlussbilanz

**hergeleitet (Prosa)** — Kontrollpunkte 1 bis 4: stimmt überein. Kontrollpunkt 5: stimmt überein im nachprüfbaren Umfang, keine festgestellte Abweichung; die unabhängige Kontrolle der vollständigen Import- und Axiom-Abhängigkeiten bleibt offen. Der Unterschied zwischen den Familienvoraussetzungen k≥1 und k≥2 ist korrekt behandelt, die Restklassen sind vollständig, und beide Zielaussagen sind charakteristikfrei. Keine Änderung der Satztypen oder der Fallunterscheidung ist aus diesem Abgleich veranlasst.

**offen** — Leseumfang und Abweichung: Keine der ausdrücklich ausgeschlossenen Dateien oder Verzeichnisse (`pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`) wurde geöffnet. Die Bereichsabfragen waren teilweise zu weit gefasst: Bei der Vorarbeit wurden Z. 1–70 statt nur Z. 1–35 abgerufen, darunter §3 und Teile der folgenden Abschnitte; bei `Solution.lean` zusätzlich Z. 78–84 nach der Rangbrücke; bei vier Baustein-Köpfen zusätzlich jeweils die unmittelbar folgende erste Beweiszeile. Dies ist eine Abweichung von der gewünschten Abschnittsbeschränkung, keine zusätzliche Dateilektüre. Die Zusatzzeilen der Bausteinbeweise und der weitere Satz in `Solution.lean` wurden nicht als Begründung verwendet. Der Vergleich mit §3 wurde oben ausdrücklich gekennzeichnet und ist für die Zahlenbilanz aus dem Bericht nicht erforderlich. Keine Änderungen am Repository, kein Lean-Lauf, kein Comparator-Lauf.
