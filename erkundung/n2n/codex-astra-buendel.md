Außerhalb der Stufen, ungeprüft, kein Status.

# Astra 6.3 – Bündelsatz Yang + 1 und exakte Fälle

Lesestand von `main` ist `57f7b45d3290a7c81b25eadebc8856e039626132`.
Dort fehlte die Auftragsdatei. Ich verwende [den Auftrag aus 17f72f20](https://github.com/Justus42/matmul-rank-n2m/blob/17f72f20ad42644f1286f9d5d3959614d20824ea/erkundung/n2n/auftrag-codex-astra-buendel.md).

## Kernaussagen

1. **hergeleitet** – Für jeden Körper und $n,m\ge4$ gilt
   $nm+n+m+\max(n,m)\le R_K(\langle n,2,m\rangle)+2$.
   Damit entfällt die Sortiervoraussetzung. Der Zahlenwert bleibt gleich.
2. **hergeleitet** – Bis einschließlich 16 treffen sich Bündelschranke und die verglichenen Obergrenzen in zwei sortierten Formaten. Das erste lässt keine einheitliche Erhöhung um eins zu, das zweite verhindert sie auch bei Beschränkung auf echte Rechtecke über allen Körpern.
3. **offen** – In Charakteristik 2 bleibt bei $\langle4,2,5\rangle$ die Wahl zwischen 32 und 33.
4. **hergeleitet** – Die Schwelle 4 für das kleinere Außenmaß ist notwendig. Bei 3 liegt schon die Obergrenze für jedes $m\ge3$ unter dem vorgeschlagenen Wert.

## Exakte Fälle für 4 ≤ n,m ≤ 16

| Format | Körper | Untergrenze = Obergrenze | Quelle der Obergrenze |
|---|---|---:|---|
| ⟨4,2,4⟩ | alle | 26 | [B-034](../../behauptungen/B-034.md), [ganzzahliges Verfahren](../../verfahren/4x2x4-r26-s001.json), [Lean](../../lean/YangBounds/Upper4x2x4.lean) |
| ⟨4,2,5⟩ | char K ≠ 2 | 32 | Novikov u. a., AlphaEvolve, [Lille](https://fmm.univ-lille.fr/2x4x5_tensor.mpl.bz2), Abruf 15.12.2026, [Koeffizientenprüfung §3a](../claude-425-pruefung/bericht.md) |
| ⟨5,2,4⟩ | char K ≠ 2 | 32 | Dasselbe Verfahren mit transponierten Ein- und Ausgaben, siehe unten |

Die Untergrenzen kommen aus [`yang_plus_one_all`](lean/paket-buendel/BundleSolution.lean).
Die Tabelle erfasst Gleichheit mit den betrachteten Konstruktionen. Ein positiver Abstand lässt den tatsächlichen Rang offen.

## Symmetrie aus der vorhandenen Lean-Bibliothek

Setze $a=\min(n,m)$ und $b=\max(n,m)$. Dann ist
$(a+2)b+a-2=nm+n+m+\max(n,m)-2$.
Die Fassung oben verschiebt die 2 auf die rechte Seite. So kommt die Aussage über natürlichen Zahlen ohne abgeschnittene Subtraktion aus.

Für ein Verfahren $(\alpha_t,\beta_t,C_t)$ der Länge $r$ genügt es, das Produkt $Y^T X^T$ auszurechnen und zu transponieren. Die neuen Daten sind
$(X\mapsto\beta_t(X^T),Y\mapsto\alpha_t(Y^T),C_t^T)$.
Die Skalarfaktoren kommutieren. Das liefert in beiden Richtungen dieselben erreichbaren Längen.

Im Repo fand ich diese Symmetrie auf Verfahrensebene in
[`YangBounds.Transponiert444.transp`](../../lean/YangBounds/Transponiert444.lean).
Trotz des Dateinamens sind beide Außenmaße frei. Die dort zusätzlich eingesetzten Matrizen $M^{-1},M$ heben sich in $Y^TM^{-1}MX^T$ auf, auch in Charakteristik 2. Die späteren Normalformannahmen der Datei werden hier nirgends gebraucht.

[`BundleSymmetric.lean`](lean/paket-buendel-astra/BundleSymmetric.lean) hebt die Konstruktion mit
[`le_tensorRank_iff` und `tensorRank_le`](../../lean/YangBounds/Basic.lean)
auf den minimalen Rang. Die vorhandene [Brücke](../../lean/MatMulRank/Solution.lean) liefert
`MatMulRank.tensorRank_swap_two` für die Definition mit `sInf`.
Für `yang_plus_one_symmetric` wählt man die passende Reihenfolge, wendet den [Bündelsatz](lean/paket-buendel/bericht.md) an und multipliziert aus. Seine vier Eingänge bleiben unverändert.

## Abgleich der Obergrenzen

Nach [Hopcroft–Kerr, Quelle und Körperbereich im Repo](chatgpt-katalogabgleich-2026-12-14.md) ist $H=\lceil(3ab+b)/2\rceil$ über jedem Körper eine Obergrenze.
Mit $B=(a+2)b+a-2$ ergibt sich

$$H-B=\left\lceil\frac{(a-3)(b-2)-2}{2}\right\rceil.$$

Für $b\ge a\ge4$ ist der Zähler nichtnegativ und nur bei $a=b=4$ null. Damit ist der Abgleich mit dieser Familie auch jenseits der Tabelle vollständig.

Für [Lille, Tabelle bis 32](https://fmm.univ-lille.fr/algo_32.html) habe ich am 15.12.2026 die Spalte `fast_tensor_rank` der Zeilen `2x{a}x{b}` ausgelesen (SHA-256 der HTML-Datei `a1c315e09e17676055277922c154f0c8dc13ee321961442fa538c2512f894e48`). Die Sortierung ist zulässig, weil die trilineare Form $\operatorname{tr}(ABC)$ zyklische Vertauschung und mit Transposition die Umkehrung erlaubt. Beides erhält die Anzahl einfacher Tensoren.

Für $a=4$ ergeben sich folgende Katalogwerte $U$. Die Körperbereiche der Verfahren können verschieden sein. Für den Ausschluss weiterer Zahlengleichheiten genügt der Vergleich der Zahlen.

| $b$ | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $U$ | 26 | 32 | 39 | 45 | 51 | 58 | 64 | 70 | 77 | 83 | 90 | 96 | 102 |
| $U-B$ | 0 | 0 | 1 | 1 | 1 | 2 | 2 | 2 | 3 | 3 | 4 | 4 | 4 |

Für $a\ge5$ stimmen alle 78 ausgelesenen Werte mit dem [Abgleich vom 14.12.](chatgpt-katalogabgleich-2026-12-14.md) überein. Das Minimum von $U-B$ über $a\le b\le16$ ist je Zeile

| $a$ | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Minimum | 2 | 4 | 8 | 14 | 20 | 27 | 35 | 44 | 54 | 65 | 77 | 90 |

Damit sind $13+78=91$ sortierte und durch Spiegelung alle 169 geordneten Paare erfasst.

Für die 32 habe ich [`check_32.py`](../claude-425-pruefung/check_32.py) erneut ausgeführt.
Die komprimierte Datei hatte SHA-256 `f9cb044f9666ea5e9a27662e4d826bb931ab9eacfccaa4fc8665cc9fbd1707c3`.
Der Brent-Defekt über $\mathbb Q$ war vor und nach Umordnung null, das kgV der Nenner 2.
Die Koeffizientengleichungen gelten daher schon in $\mathbb Z[1/2]$ und gehen über den Ringhomomorphismus in jeden Körper mit $2\ne0$ über.
Bei $2=0$ liefert Hopcroft–Kerr $\lceil65/2\rceil=33$ (auch [Kauers–Moosbauer laut Literaturwache](../chatgpt-425-literaturwache-2026-12-14.md)). Die Nenner eines einzelnen Verfahrens schließen andere Verfahren der Länge 32 nicht aus.

## Warum das kleinere Außenmaß 3 ausscheidet

Für $n=3$ und $m\ge3$ fordert die Formel $5m+1$.
[`upper_floor16` aus B-043](../../lean/MatMulRank/SolutionPappus.lean) liefert über jedem Körper
$R_K(\langle3,2,m\rangle)\le5m-\lfloor m/16\rfloor$.
Der Abstand beträgt mindestens $1+\lfloor m/16\rfloor$. Selbst eine feste additive Korrektur reicht für alle $m$ zusammen also nicht aus. Bei $m=16$ stehen 81 und der dortige exakte Wert 79 (`rank_16`) einander gegenüber.

## Vorschlag für eine spätere Stufe

Ich empfehle die symmetrische, subtraktionsfreie Fassung als öffentliche Aussage und den geordneten Bündelsatz als internes Lemma. Die erste kann man ohne Umordnen anwenden. Der zweite hält die vier mathematisch verschiedenen Eingänge für die Prüfung sichtbar. Ein eigener Symmetriesatz lässt sich auch für spätere Obergrenzen wiederverwenden.

Die exakten Ränge würde ich als getrennte Folgesätze führen. Für 26 liegt B-034 vor. Für 32 sollte eine spätere Lean-Fassung zunächst das Verfahren über Körpern mit $2\ne0$ zertifizieren. So bleibt die universelle Untergrenze unabhängig von der zusätzlichen Körperannahme und vom externen Zertifikat.
