Außerhalb der Stufen, ungeprüft, kein Status.

# Aussagen-Abgleich für Yang + 1 (Rechteck) in Lean

**[hergeleitet] Ergebnis (14.12.2026): Teilfrage 1 bestanden; Teilfrage 2 bestanden mit präziser Bereichsabgrenzung.** Alle vier Lean-Sätze drücken die beabsichtigte Untergrenze bzw. ihre äquivalenten oder spezialisierten Fassungen aus. Der Definitionsblock ist zeichengleich mit dem Referenzblock, ebenso sind alle vier Satzköpfe in Aussagen- und Lösungsdatei zeichengleich. Für jedes `m ≥ n ≥ 5` liegt die beanspruchte Untergrenze exakt um eins über Yangs Satz 2. Die Rechteck-Prosa allein beansprucht `m > n ≥ 5`; Lean nimmt zusätzlich die bereits separat als Quadrataussage formulierte Diagonale `m = n ≥ 5` auf. Yang selbst beginnt schon bei `n = 4`. Keine Abweichung in Teilfrage 1, daher keine Auslösung der Abbruchregel. Dies ist ein Aussagen-Abgleich, keine Beweisprüfung.

## 0. Lesestand und Quellen

**[übernommen (Quelle: GitHub-PR-Metadaten)]** Repo `Justus42/matmul-rank-n2m`, [PR #1159](https://github.com/Justus42/matmul-rank-n2m/pull/1159), Zweig `claude/keen-faraday-gjh6fd`, beim Abruf als gemergt ausgewiesen. Fixierter PR-Kopf: [`673b4abffa550548ab248227502703fdf38c071c`](https://github.com/Justus42/matmul-rank-n2m/commit/673b4abffa550548ab248227502703fdf38c071c). Dessen einziger Elterncommit ist `1a976731217297f39d19900b7a5a20c4137c6861`, zugleich der in den PR-Metadaten ausgewiesene Base-SHA. Geprüft wurde der PR-Kopf, nicht ein späterer Stand von `main` oder der Merge-Commit des PR selbst.

**[übernommen (Quellen)]** Alle nachfolgenden Repo-Dateien wurden unter genau diesem PR-Kopf abgerufen:

- [RSt: RectStatements.lean](https://github.com/Justus42/matmul-rank-n2m/blob/673b4abffa550548ab248227502703fdf38c071c/erkundung/n2n/lean/paket-rechteck/RectStatements.lean).
- [RSo: RectSolution.lean](https://github.com/Justus42/matmul-rank-n2m/blob/673b4abffa550548ab248227502703fdf38c071c/erkundung/n2n/lean/paket-rechteck/RectSolution.lean).
- [Def: Definitions.lean](https://github.com/Justus42/matmul-rank-n2m/blob/673b4abffa550548ab248227502703fdf38c071c/lean/MatMulRank/Definitions.lean).
- [QSt: SquareStatements.lean](https://github.com/Justus42/matmul-rank-n2m/blob/673b4abffa550548ab248227502703fdf38c071c/erkundung/n2n/lean/paket-quadrat/SquareStatements.lean).
- [P: chatgpt-rechteck-dreierkette.md](https://github.com/Justus42/matmul-rank-n2m/blob/673b4abffa550548ab248227502703fdf38c071c/erkundung/n2n/chatgpt-rechteck-dreierkette.md), Eingangssatz und Voraussetzungen, insbesondere §1.1. Die Prosa nennt für ihre eigene damalige Recherche den älteren Lesestand `5f6fcc38fbed65b09b76869812616f530040e0a7`; das ist nicht der Lesestand dieses Abgleichs.
- [Y: Jason Yang, arXiv:2609.14393v3](https://arxiv.org/html/2609.14393v3), *New lower bounds on tensor rank of (n,2,m) matrix multiplication with GPT-6*, Version vom 12.10.2026, Satz 2 und einleitende Rangdefinition bzw. Körpergeltung. Abruf der HTML-Fassung am 14.12.2026; keine Untersuchung des Beweises.

## 1. Definitionen und Aussagen

### 1.1 Definitionsblock, Format, Rangbegriff

**[hergeleitet] Zeichengleichheit: ja.** Ein maschineller Stringvergleich des vollständigen Blocks von `-- BEGIN SHARED DEFINITIONS` bis einschließlich `-- END SHARED DEFINITIONS` ergab sowohl RSt = Def als auch RSt = QSt. Es wurde kein Leerraum normalisiert. Auch die vier Mathlib-Importzeilen einschließlich ihrer Reihenfolge und der öffentliche Abschnitt stimmen überein. RSo importiert `MatMulRank.Definitions`, nicht RSt. Es gibt dort keine lokale Neudefinition des Rangs.

**[übernommen (Quelle: RSt, Def)]** Maßgeblich sind diese Deklarationen (ohne Dokumentationskommentare):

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

**[hergeleitet] Indexlage: korrekt.** Für `l = 2` sind die beiden Eingaberäume `n × 2` und `2 × m`, der Ausgaberaum ist `n × m`. Die Identität betrifft den gewöhnlichen Matrixprodukttensor, nicht dessen Transposition mit vertauschten Parametern, eine andere Kontraktion oder eine Approximation. Die Linearformen sind K-linear, die Ausgabekoeffizienten feste Matrizen, und `correct` quantifiziert über alle Eingabematrizen. Es handelt sich um exakte bilineare Algorithmen; insbesondere ist keine bloße polynomielle Identität auf ausgewählten Testeingaben und kein Border Rank gemeint. Nullterme sind zugelassen, was das Minimum nicht verändert.

**[hergeleitet] Minimum: korrekt.** `Nonempty` verlangt die Existenz eines vollständigen Algorithmus mit der angegebenen Länge. Die gewöhnliche Matrixmultiplikation stellt eine solche Zerlegung mit `n*l*m` Produkten bereit; der Mengenausdruck ist daher nicht leer. Auf den natürlichen Zahlen ist das Infimum dieser Menge ihr Minimum. Auch im hypothetischen Leerfall würde `sInf ∅ = 0` die positiven Ranguntergrenzen falsch statt trivial wahr machen. Die Algorithmusfassung hat ebenfalls einen nichtleeren Anwendungsbereich (insbesondere die gewöhnliche Multiplikation).

### 1.2 Vier Satzköpfe

**[übernommen (Quelle: RSt und RSo)]** Die vier Deklarationsköpfe lauten in beiden Dateien:

```lean
theorem rectangle_rank_ge (K : Type u) [Field K] (n m : ℕ) (hn : 5 ≤ n) (hm : n ≤ m) :
    (n + 2) * m + n - 2 ≤ tensorRank K n 2 m

theorem rectangle_rank_ge_algorithm (K : Type u) [Field K] (n m r : ℕ) (hn : 5 ≤ n)
    (hm : n ≤ m) (alg : BilinearAlgorithm K n 2 m r) : (n + 2) * m + n - 2 ≤ r

theorem rectangle_yang_plus_one (K : Type u) [Field K] (n m : ℕ) (hn : 5 ≤ n) (hm : n ≤ m) :
    (n + 2) * m + (n - 3) + 1 ≤ tensorRank K n 2 m

theorem rectangle_square_case (K : Type u) [Field K] (n : ℕ) (hn : 5 ≤ n) :
    n * n + 3 * n - 2 ≤ tensorRank K n 2 n
```

**[hergeleitet] Textvergleich: 4/4 identisch.** Die Köpfe wurden jeweils ab `theorem` bis vor ` :=` ohne Normalisierung verglichen. Alle vier Vergleiche waren wahr. Bei der Algorithmusfassung folgt in RSo auf `:=` direkt ein Term statt `by`; dies ist nur die Form des Beweiskörpers, kein Unterschied der Aussage. Dokumentationskommentare und Beweiskörper sind nicht Teil des Satzkopfes. In beiden Dateien stehen die Sätze im Namensraum `MatMulRank` mit Universum `u`. Nach Ersetzung allein des Namens `rectangle_square_case` durch `square_rank_ge` ist auch dieser Kopf zeichengleich mit dem entsprechenden Kopf in QSt.

### 1.3 Nichtleerheit, natürliche Subtraktion, Hypothesen

**[hergeleitet] Keine Abschwächung durch natürliche Subtraktion.** Wegen `5 ≤ n ≤ m` gilt `n-3 ≥ 2`, und sowohl `(n+2)*m+n` als auch `n*n+3*n` (im Quadrat) sind größer als 2. Keine der Subtraktionen wird bei null abgeschnitten. Alle Ungleichungen haben die richtige Richtung. Die erste und dritte Fassung geben dieselbe Schranke, die zweite fordert sie für jede konkrete Algorithmuslänge, die vierte ist der Spezialfall `m=n` mit algebraisch identischer linker Seite. Insbesondere ergibt sich bei `(n,m)=(5,5)` die nichttriviale Schranke 38 und bei `(5,6)` die Schranke 45. `hn` und `hm` sind gewöhnliche, gemeinsam erfüllbare Größenbedingungen, keine unvereinbaren Prämissen.

**[hergeleitet] Körpergeltung: korrekt.** Alle vier Sätze quantifizieren über `K : Type u` mit `[Field K]`. Es gibt keine Voraussetzung bezüglich Charakteristik, Kardinalität, Unendlichkeit, algebraischer Abgeschlossenheit oder Ordnung. Insbesondere sind endliche Körper und Charakteristik 2 nicht ausgeschlossen. Kein Satz verlangt zusätzlich eine Normalform oder Eigenschaften einer Zerlegung, außer der definierenden Korrektheit des Algorithmus im zweiten Satz.

### 1.4 Platzhalter und Reichweite des Quelltextchecks

**[hergeleitet] Quelltextbefund:** RSt enthält genau vier eigenständige `sorry`-Beweiskörper, einen je angekündigtem Satz. RSo enthält keinen solchen Beweiskörper und keine eigene explizite `axiom`-Deklaration oder `sorryAx`-Verwendung. RSo importiert RSt nicht; es enthält vier `#print axioms`-Anweisungen für die vier öffentlichen Rechtecksätze. QSt enthält seinerseits die erwarteten Platzhalter des separaten Quadrat-Aussagenmoduls. Der Definitionsblock enthält keine Platzhalter. Somit ist die Trennung von Aussagen- und Lösungsdatei im geprüften Quelltext korrekt.

**[übernommen (Quelle: PR #1159, Beschreibung)]** Der PR berichtet einen erfolgreichen lokalen Build, `SORRY-COUNT|0` und `AXIOM-SUMMARY|theorems=180|nonstandard=0` für die zwölf Module; die Aussagen-Datei sei nicht in der Modulliste, der Comparator sei nicht gelaufen. Dies ist eine übernommene Meldung, kein hier erzeugtes oder verifiziertes Prüfergebnis.

**[offen]** Der tatsächliche elaborierte Abhängigkeitsabschluss der vier Lösungssätze (insbesondere die transitive Abwesenheit von `sorryAx`), die Gleichheit der elaborierten Deklarationstypen im Comparator und die Korrektheit der Beweise wurden nicht unabhängig überprüft. Textgleichheit allein zertifiziert sie nicht. Gemäß Auftrag kein Lean-Lauf, kein Comparator-Lauf, keine Prüfung der importierten Beweise. Dies ist kein festgestellter Fehler der Satzköpfe.

**[hergeleitet] Teilfrage 1: bestanden im vereinbarten statischen Umfang.** Keine Abweichung vom intendierten Rangbegriff, Format, Hypothesen oder den vier Satzköpfen festgestellt; Teilfrage 2 wird bearbeitet.

## 2. Einordnung: Yang + 1 und Geltungsbereich der Prosa

**[übernommen (Quelle: Y, Satz 2)]** Yangs Schranke gilt über beliebigen Körpern für `m ≥ n ≥ 4` und lautet

\[
R_K(\langle n,2,m\rangle)\ge (n+2)m+(n-3).
\]

**[hergeleitet] Exakt plus eins im gemeinsamen Bereich.** Format und exakter Tensor-Rangbegriff stimmen überein. Unter `m ≥ n ≥ 5` gilt ohne natürliche Trunkierung

\[
((n+2)m+n-2)-((n+2)m+n-3)=1.
\]

`rectangle_yang_plus_one` schreibt diese Verbesserung unmittelbar aus. Es ist aber eine Verbesserung der *Untergrenze* um eins, keine Aussage, dass der tatsächliche Rang stets genau einen größer als Yangs Schranke ist. Der Geltungsbereich ist gegenüber Yang auf `n ≥ 5` eingeschränkt: Für `n=4, m≥4` behauptet dieses Paket keine Verbesserung; die Aussage Yangs bleibt dort unberührt. Es wird nicht Yangs Satz 1 für `n=3` verbessert.

**[übernommen (Quelle: P, Eingangssatz und §1.1)]** Die Rechteck-Prosa formuliert die Schranke `(n+2)m+n-2` über jedem Körper für ganze Zahlen `m>n≥5` und verwendet die genannte Schranke Yangs für `m≥n≥4`. Der separat formulierte Quadrat-Satz in QSt verlangt `n≥5` und liefert `n²+3n-2`.

**[hergeleitet] Vergleich der Bereiche (jeweils über jedem Körper):**

| Bereich | Yang Satz 2 | Rechteck-Prosa P | Rechteck-Lean RSt |
|---|---|---|---|
| `m>n≥5` | `(n+2)m+n-3` | `(n+2)m+n-2` | exakt wie P |
| `m=n≥5` | `n²+3n-3` | keine eigene Rechteckaussage | `n²+3n-2`, exakt QSt |
| `m≥n=4` | `6m+1` | keine Aussage | keine Aussage |
| `n≤3` oder `m<n` | nicht unmittelbar Satz 2 in dieser Parameterordnung | keine Aussage in dieser Parameterordnung | keine Aussage in dieser Parameterordnung |

**[hergeleitet] Präzise Abweichung von der einzelnen Rechteck-Prosa:** Lean ist im Geltungsbereich stärker, nicht in der numerischen Schranke: Es ergänzt genau die Diagonale `m=n≥5`. Zusammen mit dem separat formulierten Quadrat-Satz gibt es keine Bereichsabweichung. Für keinen Parameter im Bereich der Rechteck-Prosa ist die Lean-Aussage schwächer oder numerisch stärker. Für `m<n` enthalten die vier Köpfe keine unmittelbare Behauptung; eine Erweiterung durch Tensorpermutation ist nicht Teil dieses Aussagen-Abgleichs.

**[hergeleitet] Schlussurteil:** Die vier Köpfe treffen genau das im Auftrag bezeichnete Ziel `m ≥ n ≥ 5` über jedem Körper. Für eine spätere Beschreibung ist die präzise Reichweitenformulierung „Yangs Satz 2 plus eins für alle `m ≥ n ≥ 5`“ richtig; „Yangs Satz 2 plus eins in seinem gesamten Geltungsbereich“ wäre wegen `n=4` zu weit. Die reine Rechteck-Prosa und das Quadrat-Paket decken gemeinsam genau die beanspruchten Parameter ab. Kein Änderungsbedarf an den geprüften Aussagen. Kein neuer mathematischer Beweis, keine Repo-Änderung, keine Kontaktaufnahme, keine Einreichung und keine Statusänderung.
