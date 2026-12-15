Außerhalb der Stufen, ungeprüft, kein Status.

# Aussagen-Abgleich für den Bündelsatz Yang + 1 (m ≥ n ≥ 4)

**[hergeleitet] Ergebnis (15.12.2026): Beide Teilfragen bestanden, im statischen Umfang eines Aussagen-Abgleichs.** `MatMulRank.yang_plus_one_all` drückt genau aus, dass über jedem Körper und für alle natürlichen Zahlen `4 ≤ n ≤ m` gilt

\[
R_K(\langle n,2,m\rangle)\ge (n+2)m+n-2.
\]

**[hergeleitet]** Der Definitionsblock und die Satzköpfe sind zeichengleich; die Definition erfasst den gewöhnlichen exakten Tensorrang, und weder die natürliche Subtraktion noch das Infimum eröffnen eine leere Lesart. Gegenüber Yangs Satz 2 (Version 3) ist dies eine um genau eins erhöhte Untergrenze in dessen **gesamtem** ausdrücklich angegebenen Geltungsbereich. Anders als beim früheren Rechteck-Abgleich fehlt `n=4` nicht mehr. Kein mathematischer Änderungsbedarf an der Aussage festgestellt.

**[offen] Lesestandsabweichung:** Beim Abruf lag der Auftrag noch nicht auf `main`, sondern im offenen PR #1248. Der vorgeschriebene erste `main`-Commit mit dem Auftrag konnte daher noch nicht genannt werden. Ich habe stattdessen den tatsächlich vorhandenen Auftrag im fixierten PR-Commit gelesen. Die zentralen zu prüfenden Lean-Dateien sind identisch mit denen des abgerufenen `main`-Stands. Der sachliche Abgleich ist vollständig; seine Wiederzuordnung zum ersten späteren `main`-Commit bleibt offen.

## 0. Lesestand und Quellen

**[übernommen (Quelle: GitHub-Commit- und PR-Abruf)]** Repo `Justus42/matmul-rank-n2m`, am 15.12.2026. Abgerufener Kopf von `main`: [`57f7b45d3290a7c81b25eadebc8856e039626132`](https://github.com/Justus42/matmul-rank-n2m/commit/57f7b45d3290a7c81b25eadebc8856e039626132), Merge #1247. Abruf der Auftragsdatei auf diesem Commit und auf `main`: jeweils HTTP 404. [PR #1248](https://github.com/Justus42/matmul-rank-n2m/pull/1248) war auch beim abschließenden Metadatenabruf offen und nicht gemergt. Der PR-Kopf `begleitchat-auftraege-buendel-rest` wurde als [`17f72f20ad42644f1286f9d5d3959614d20824ea`](https://github.com/Justus42/matmul-rank-n2m/commit/17f72f20ad42644f1286f9d5d3959614d20824ea) aufgelöst. Dieser Commit fügt den Auftrag hinzu; sein Diff ändert nur drei Auftragsdateien, die Übergabe und `stand.yml`.

**[übernommen (Quellen: fixierter PR-Kopf)]** Die verlangte Leseliste wurde an `17f72f20ad42644f1286f9d5d3959614d20824ea` abgerufen. Nachfolgend Kurzbezeichnungen und Git-Blob-SHAs zur eindeutigen Identifikation:

| Kürzel / Datei | Blob-SHA |
|---|---|
| [A: Auftrag](https://github.com/Justus42/matmul-rank-n2m/blob/17f72f20ad42644f1286f9d5d3959614d20824ea/erkundung/n2n/auftrag-chatgpt-aussagenabgleich-buendel.md) | `e8902ef9deac2a242eb673dd22e7a10a66f954a3` |
| [BSt: BundleStatements.lean](https://github.com/Justus42/matmul-rank-n2m/blob/17f72f20ad42644f1286f9d5d3959614d20824ea/erkundung/n2n/lean/paket-buendel/BundleStatements.lean) | `18f6ecc5e6958218601e47d0d76d1696bd20f52b` |
| [BSo: BundleSolution.lean](https://github.com/Justus42/matmul-rank-n2m/blob/17f72f20ad42644f1286f9d5d3959614d20824ea/erkundung/n2n/lean/paket-buendel/BundleSolution.lean) | `821070478500cb0b48aac91bce9336158fa40a33` |
| [Def: Definitions.lean](https://github.com/Justus42/matmul-rank-n2m/blob/17f72f20ad42644f1286f9d5d3959614d20824ea/lean/MatMulRank/Definitions.lean) | `4d6e3167f22264304f87d393e94587b2b7cbeca2` |
| [B: bericht.md](https://github.com/Justus42/matmul-rank-n2m/blob/17f72f20ad42644f1286f9d5d3959614d20824ea/erkundung/n2n/lean/paket-buendel/bericht.md) | `21d2661fe54fdaffba571acbb2cb4d4ca61b13ff` |
| [V: früherer Rechteck-Abgleich](https://github.com/Justus42/matmul-rank-n2m/blob/17f72f20ad42644f1286f9d5d3959614d20824ea/erkundung/n2n/chatgpt-aussagenabgleich-rechteck.md) | `290039486a8082b2eb6b1a69a752f527108f517c` |

**[hergeleitet]** BSt, BSo und Def wurden zusätzlich bereits am genannten `main`-Commit abgerufen. Ihre Blob-SHAs stimmen jeweils mit denen des PR-Kopfes überein. Somit ist der Kern des Abgleichs unabhängig davon, ob der Auftrag inzwischen gemergt wurde.

**[übernommen (Quellen)]** Ergänzend am fixierten `main`-Commit gelesen: [MatMulRank/Solution.lean](https://github.com/Justus42/matmul-rank-n2m/blob/57f7b45d3290a7c81b25eadebc8856e039626132/lean/MatMulRank/Solution.lean), [YangBounds/Basic.lean](https://github.com/Justus42/matmul-rank-n2m/blob/57f7b45d3290a7c81b25eadebc8856e039626132/lean/YangBounds/Basic.lean) (Rangdefinition, Nichtleerheit, Minimum), [RectSolution.lean](https://github.com/Justus42/matmul-rank-n2m/blob/57f7b45d3290a7c81b25eadebc8856e039626132/erkundung/n2n/lean/paket-rechteck/RectSolution.lean), [N4Small.lean](https://github.com/Justus42/matmul-rank-n2m/blob/57f7b45d3290a7c81b25eadebc8856e039626132/erkundung/n2n/lean/paket-n4/N4Small.lean), [C425End.lean](https://github.com/Justus42/matmul-rank-n2m/blob/57f7b45d3290a7c81b25eadebc8856e039626132/erkundung/n2n/lean/paket-425/C425End.lean), [Gleich444.lean](https://github.com/Justus42/matmul-rank-n2m/blob/57f7b45d3290a7c81b25eadebc8856e039626132/lean/YangBounds/Gleich444.lean) (bei den letzten drei insbesondere die einschlägigen Satzköpfe).

**[übernommen (Quelle Y)]** Jason Yang, *New lower bounds on tensor rank of (n,2,m) matrix multiplication with GPT-6*, [arXiv:2609.14393v3, HTML](https://arxiv.org/html/2609.14393v3), Version vom 12.10.2026, Einleitung und Satz 2, abgerufen am 15.12.2026. Die Rangdefinition, Körpergeltung und der Originalsatz wurden direkt kontrolliert; der Beweis Yangs wurde nicht geprüft.

## 1. Teilfrage Definitionen

### 1.1 Zeichengleichheit

**[hergeleitet] Ja.** Maschineller Stringvergleich ohne Normalisierung: der komplette Block vom Kommentar `-- BEGIN SHARED DEFINITIONS` bis einschließlich der Zeichen `-- END SHARED DEFINITIONS` ist in BSt und Def gleich. Der verglichene String umfasst 1589 UTF-16-Codeeinheiten. Auch die vier Importzeilen sind in derselben Reihenfolge gleich; beide Dateien beginnen mit `module` und nutzen `@[expose] public section`. Der Satzkopf in BSt und BSo ist ebenfalls zeichengleich (vom `theorem` bis einschließlich `:= by`).

**[hergeleitet] Vergleichsmethode:** Auf den direkt von GitHub gelieferten UTF-8-Texten wurde folgender JavaScript-Vergleich ausgeführt (`bst`, `bso`, `def` sind die drei abgerufenen Strings):

```js
const block = s => s.match(/-- BEGIN SHARED DEFINITIONS[\s\S]*?-- END SHARED DEFINITIONS/)?.[0];
const head = s => s.match(/theorem yang_plus_one_all[^\n]*\n[^\n]*:= by/)?.[0];
const imports = s => s.split("\n").filter(l => l.startsWith("public import "));
// Ergebnis des ausgeführten Vergleichs:
// block_equal: true
// block_len: 1589
// heads_equal: true
// imports_equal: true
```

**[übernommen (Quelle: BSt und BSo)]** Identischer Satzkopf, in beiden Dateien im Namensraum `MatMulRank` mit `universe u`:

```lean
theorem yang_plus_one_all (K : Type u) [Field K] (n m : ℕ) (hn : 4 ≤ n) (hm : n ≤ m) :
    (n + 2) * m + n - 2 ≤ tensorRank K n 2 m := by
```

### 1.2 Was der Rang misst

**[übernommen (Quelle: BSt, Def)]** Die relevanten Deklarationen sind:

```lean
structure BilinearAlgorithm (K : Type u) [Field K] (n l m r : ℕ) where
  alpha : Fin r → (Matrix (Fin n) (Fin l) K →ₗ[K] K)
  beta : Fin r → (Matrix (Fin l) (Fin m) K →ₗ[K] K)
  coeff : Fin r → Matrix (Fin n) (Fin m) K
  correct : ∀ (A : Matrix (Fin n) (Fin l) K) (B : Matrix (Fin l) (Fin m) K),
    A * B = ∑ k : Fin r, (alpha k A * beta k B) • coeff k

noncomputable def tensorRank (K : Type u) [Field K] (n l m : ℕ) : ℕ :=
  sInf {r : ℕ | Nonempty (BilinearAlgorithm K n l m r)}
```

**[hergeleitet] Format und Reihenfolge stimmen exakt.** Für `l=2` ist `A` eine `n × 2`-Matrix, `B` eine `2 × m`-Matrix; das Resultat sowie jede Koeffizientenmatrix sind `n × m`. Die Operation ist Mathlibs gewöhnliches Matrixprodukt. Es werden `r` Produkte zweier K-linearer Formen verwendet; alle Ausgabematrizen sind fest. Die Gleichheit wird für alle Eingaben verlangt. Das entspricht einer Zerlegung des Matrixmultiplikationstensors in höchstens `r` einfache Tensoren. Auch über endlichen Körpern ist der Gleichheitstest aller Eingaben nicht schwächer als die Tensoridentität: Auswertung auf Paaren von Basisvektoren bestimmt jede bilineare Abbildung vollständig. Nullterme ändern das Minimum nicht. Kein Border Rank, keine symmetrische oder sonstige eingeschränkte Rangvariante.

**[hergeleitet] Körpergeltung korrekt.** `K : Type u` mit `[Field K]` verlangt nur einen Körper. Weder Charakteristik noch Kardinalität noch algebraische Abgeschlossenheit oder Unendlichkeit sind vorausgesetzt. Auch `F₂` und alle übrigen endlichen Körper fallen darunter. Die Quantifizierung über das Universum ist polymorph. Die beiden natürlichen Größenbedingungen sind die einzigen zusätzlichen Hypothesen.

### 1.3 Nichtleerheit und Subtraktion

**[hergeleitet] Die Längenmenge ist nicht leer.** Mit Standardmatrizen `E_ij` erhält man den Schulbuchalgorithmus

\[
AB=\sum_{i,j,k} A_{ij}B_{jk}E_{ik},
\]

**[hergeleitet]** mit `n*l*m` Produkten. Der Index läuft über `i < n`, `j < l`, `k < m`. Jede Eingabeform ist eine Koordinatenprojektion, mithin K-linear. Somit ist die definierende Menge nicht leer; auf den natürlichen Zahlen ist ihr Infimum das tatsächlich erreichte Minimum. Selbst wenn die Menge hypothetisch leer wäre, würde `sInf ∅ = 0` die positive Untergrenze falsch machen, nicht trivial wahr.

**[übernommen (Quelle: Basic.lean, Solution.lean)]** Der Projektcode sichert dies zusätzlich durch `YangBounds.exists_bilinearAlgorithm`, `YangBounds.tensorRank_attained` und `MatMulRank.tensorRank_set_nonempty` ab. `MatMulRank.tensorRank_eq_yangBounds` identifiziert die `sInf`-Definition mit der `Nat.find`-Definition für alle drei Dimensionen und jeden Körper.

**[hergeleitet] Brücke sachlich passend.** `BilinearAlgorithm.toYangBounds` und `.ofYangBounds` übertragen die vier Felder unverändert in beide Richtungen. Die Brücke verwendet für die erste Ungleichung den erreichten YangBounds-Minimalalgorithmus, für die zweite die Nichtleerheit und das erreichte natürliche Infimum. Es werden weder Faktorfolge noch Länge noch Körper gewechselt. Die beiden Definitionen haben damit auch inhaltlich denselben Rangbegriff. Dies ist ein Abgleich der Definition und des sichtbaren Brückenarguments, kein erneuter Lean-Beweischeck.

**[hergeleitet] Natürliche Subtraktion ist unschädlich.** Lean liest `(n + 2) * m + n - 2` als `((n+2)*m+n)-2`. Unter `4 ≤ n ≤ m` ist der Minuend mindestens 28; es findet keine Trunkierung auf null statt. Ebenso sind `n-2` und `n-3` nicht negativ. Beispielsweise beträgt die kleinste beanspruchte Schranke bei `n=m=4` genau 26. Die Ungleichungsrichtung `≤ tensorRank` ist die verlangte Untergrenze.

**[hergeleitet] Teilfrage 1: bestanden.** Kein abweichender Definitionsblock, keine abweichende Signatur, keine versteckte Einschränkung und keine leere Lesart festgestellt.

## 2. Teilfrage Bereich und Yang + 1

**[übernommen (Quelle: Y, Satz 2)]** Yang behandelt beliebige Körper und gibt für `m ≥ n ≥ 4` die Untergrenze

\[
R_K(\langle n,2,m\rangle)\ge (n+2)m+(n-3).
\]

**[hergeleitet] Der Bereich ist genau derselbe.** Beide Quantoren betreffen natürliche Matrixdimensionen mit `4 ≤ n ≤ m`; insbesondere enthält der Bündelsatz die gesamte Diagonale `n=m≥4` und die gesamte Zeile `n=4, m≥4`. In diesem Bereich gilt ohne Trunkierung

\[
(n+2)m+n-2 = (n+2)m+(n-3)+1.
\]

**[hergeleitet]** Die Verbesserung ist exakt eins gegenüber der *Untergrenze* Yangs. Das bedeutet nicht, dass der tatsächliche Rang immer genau die neue Untergrenze erreicht. Yangs Satz 1 für `n=3` ist nicht Gegenstand des Bündelsatzes. Anders als im Vorbild V ist die Formulierung „Yangs Satz 2 plus eins in seinem ganzen Geltungsbereich“ hier richtig.

### 2.1 Die vier Fälle des Bündels

**[hergeleitet]** Die Satzköpfe der vier tatsächlich herangezogenen Bausteine stimmen mit dem Bündelsatz überein. Die folgende Tabelle ist ein statischer Abgleich der gelesenen Signaturen (keine erneute Prüfung ihrer Beweiskörper):

| Fall | Verwendeter Satz | Resultierende Untergrenze |
|---|---|---|
| `n≥5, m≥n` | `MatMulRank.rectangle_rank_ge` | `(n+2)m+n-2` |
| `n=4, m≥6` | `YangBounds.N4.n4_rank_ge_six` | `6m+2` |
| `n=4, m=5` | `YangBounds.C425.n425_rank_ge_final` | `32` |
| `n=m=4` | `YangBounds.Gleich444.rank_four_two_four_eq_26` | `26` (aus Gleichheit) |

**[hergeleitet]** Die Fälle sind disjunkt und erschöpfen sämtliche erlaubten Paare. Alle vier Bausteine gelten nach ihren Köpfen über jedem Körper. BSo überträgt für `n=4` die drei YangBounds-Aussagen mittels der genannten Rangbrücke; bei `n≥5` liegt der Baustein bereits im richtigen Namensraum. Es bleibt kein Randfall zwischen 4 und 5 bzw. 5 und 6 unberücksichtigt.

### 2.2 Was gilt für m < n?

**[hergeleitet]** Der Lean-Satz in BSt behauptet für `m<n` nichts unmittelbar. Für `4≤m<n` gilt jedoch aufgrund der Vertauschbarkeit der beiden äußeren Tensorparameter

\[
R_K(\langle n,2,m\rangle)=R_K(\langle m,2,n\rangle)\ge (m+2)n+m-2.
\]

**[hergeleitet]** Die benötigte Symmetrie ist auch elementar aus der Algorithmusdefinition ersichtlich. Aus einem Algorithmus für das Produkt `Bᵀ Aᵀ` der Formate `m × 2` und `2 × n` gewinnt man durch Transponieren einen für `AB`: Man verwendet die Linearformen `A ↦ β_k(Aᵀ)` und `B ↦ α_k(Bᵀ)` und die Koeffizienten `C_kᵀ`. Weil der Körper kommutativ ist, dürfen die zwei Skalare im Produkt vertauscht werden. Das funktioniert in jeder Charakteristik, ohne Längenänderung, und in der Gegenrichtung genauso. Die beiden Minima sind folglich gleich. Yang nennt in seiner Einleitung ebenfalls die Permutationsinvarianz des Rangs.

**[hergeleitet]** Wichtig: Die für `n≤m` geschriebene Formel darf nicht einfach unverändert auf `m<n` ausgedehnt werden. Für `n>m` ist `(m+2)n+m-2` um `n-m` größer als `(n+2)m+n-2`. Letztere wäre zwar eine schwächere Folgerung, aber nicht die symmetrische Form von Yang + 1. Beispielsweise ist bei `(n,m)=(5,4)` die symmetrische Schranke 32 statt 31.

**[hergeleitet]** Einheitliche, symmetrische mathematische Fassung: für jeden Körper und alle `n,m≥4`, mit `a=min(n,m)` und `b=max(n,m)`,

\[
R_K(\langle n,2,m\rangle)\ge (a+2)b+a-2=nm+2b+a-2.
\]

**[hergeleitet]** Ein dafür geeigneter neuer Lean-Satzkopf wäre beispielsweise (nur Vorschlag für die Aussage, nicht als Lean-Datei ausgeführt):

```lean
theorem yang_plus_one_all_symmetric (K : Type u) [Field K]
    (n m : ℕ) (hn : 4 ≤ n) (hm : 4 ≤ m) :
    (min n m + 2) * max n m + min n m - 2 ≤ tensorRank K n 2 m
```

**[offen]** Dieser symmetrische Satz ist hier nicht formalisiert oder kompiliert worden; insbesondere wurde nicht nach einem schon vorhandenen Lean-Transportlemma für beliebige äußere Dimensionen gesucht. Für `min(n,m)<4` folgt aus dem Bündelsatz keine solche Aussage, weil auch die vertauschte Parameterfolge die Größenbedingung nicht erfüllt.

**[hergeleitet] Teilfrage 2: bestanden.** Exakt Yang + 1 im gesamten Originalbereich; außerhalb der vorgegebenen Ordnung die oben genannte symmetrische Form, nicht eine unveränderte Interpretation des Satzkopfes.

## 3. Abgrenzung der Prüfung

**[hergeleitet]** BSt enthält einen `sorry`-Platzhalter am angekündigten Satz; das ist die vorgesehene reine Aussagen-Datei. BSo importiert Def, nicht BSt. Der sichtbare Beweiskörper von BSo enthält keinen `sorry`-Platzhalter, keine eigene Axiomdeklaration und kein `native_decide`. Er endet mit `#print axioms MatMulRank.yang_plus_one_all`.

**[übernommen (Quelle: B, Abschnitt Bau in Actions und #print axioms)]** Opus berichtet für Actions-Run [49544547964](https://github.com/Justus42/matmul-rank-n2m/actions/runs/49544547964), dass alle vier Matrixjobs erfolgreich waren. Genannt werden `SORRY-COUNT|0`, die Standardaxiome `propext`, `Classical.choice`, `Quot.sound` für `yang_plus_one_all` und `AXIOM-SUMMARY|theorems=1309|nonstandard=0`. BSt war laut Bericht absichtlich nicht in der Bauliste enthalten; der Bericht nennt auch eine separate lokale Übersetzung von BSt mit der erwarteten `sorry`-Warnung. Diese Meldungen sind übernommen, nicht von mir unabhängig im Actions-Log nachgeprüft.

**[offen]** Kein Lean-Build und kein Comparator-Lauf gemäß Auftrag. Die Gleichheit der elaborierten Deklarationstypen, der transitive Axiomenabschluss und die Korrektheit der importierten Beweise wurden nicht unabhängig zertifiziert. Der positive Befund betrifft allein den Aussagen-Abgleich. Dies ist kein festgestellter Fehler der Aussagen.

**[hergeleitet] Schlussurteil:** Beide Teilfragen im vereinbarten statischen Umfang bestanden. Keine Korrektur des Satzkopfes oder der Definitionsdateien empfohlen. Ein Durchgang, kein Lean-Build, keine Repo-Änderung, keine Kontaktaufnahme, keine Einreichung und keine Statusänderung. Einzige Verfahrensabweichung: der Auftrag wurde aus dem noch offenen PR #1248 statt aus dem noch nicht verfügbaren ersten `main`-Commit gelesen; die geprüften zentralen Quelldateien waren auf beiden Leseständen identisch.
