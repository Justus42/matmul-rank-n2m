Außerhalb der Stufen, ungeprüft, kein Status.

# Literaturprüfung L1–L3: Zustand 71 bei ⟨5,2,5⟩

**Datum:** 16. Dezember 2026  
**Repo:** Justus42/matmul-rank-n2m, `main`, nur lesend  
**Lesestand:** `20c30efdc1b452a0b3f7428103588ad752e86284` (Merge #1382).  
**Auftrag:** [erkundung/n2n/auftrag-chatgpt-literatur-525-flaechen.md](https://github.com/Justus42/matmul-rank-n2m/blob/20c30efdc1b452a0b3f7428103588ad752e86284/erkundung/n2n/auftrag-chatgpt-literatur-525-flaechen.md).

Gegenstand sind ausschließlich die drei Literaturbausteine L1–L3 aus §4.6 der [Opus-Gegenlesung](https://github.com/Justus42/matmul-rank-n2m/blob/20c30efdc1b452a0b3f7428103588ad752e86284/erkundung/n2n/opus-gegenlesung-525-rest.md) zum [Antigravity-Bericht](https://github.com/Justus42/matmul-rank-n2m/blob/20c30efdc1b452a0b3f7428103588ad752e86284/erkundung/n2n/antigravity-rest-525.md).

## 0. Ergebnis

| Baustein | Urteil | Fundstelle | Charakteristik 2 |
|---|---|---|---|
| L1, kubische Minimalgradfläche in ℙ⁴ | **An der Quelle bestätigt.** | Xambó (1981), Theorem 2, S. 152; ausdrücklich der Fall d = 2, n = 4 im Beweis, S. 160. | Gedeckt. |
| L2, Gleichungen der glatten rationalen Quintik in ℙ⁴ | **An der Quelle bestätigt**, sogar mit Grad ≤ 3 statt ≤ 4 (für nichtentartete Kurven). | Gruson–Lazarsfeld–Peskine (1983), Theorem 1.1, S. 494; Corollary (i), S. 492; Konvention (0.1), S. 493. | Ausdrücklich gedeckt. |
| L3, Spezialisierung geometrisch integraler Kurven und generische Flachheit | **An der Quelle bestätigt in der für die Spezialisierung benötigten generischen Form**, mit ausdrücklich geometrisch integraler generischer Faser; die weitergehende globale Offenheitsaussage nicht unmittelbar an der EGA-Quelle verifiziert. | Stacks Project, Prop. 29.28.1 (052A), Lemmata 37.26.4 (0578), 37.27.5 (0559); ergänzend Lemma 37.26.7 (0C0E). | Gedeckt; auch für nichtperfekte Funktionenkörper. |

Alle drei für die im Auftrag beschriebenen Anwendungen benötigten Aussagen sind somit durch tatsächlich eingesehene Literaturstellen abgedeckt, sofern die jeweils ausdrücklich genannten Voraussetzungen erfüllt sind. Kein neuer Charakteristikausschluss. Dies ist keine zweite Gegenlesung des Zustands 71 und kein Urteil über den Gesamtbeweis für die Rangschranke.

## 1. L1 — Irreduzible nichtentartete kubische Flächen in ℙ⁴

### Quelle und genaue Stelle

S. Xambó, *On projective varieties of minimal degree*, Collectanea Mathematica 32 (1981), S. 149 ff.

[Originalaufsatz (PDF im Repositorium der Universitat de Barcelona)](https://diposit.ub.edu/server/api/core/bitstreams/bb51fe23-6277-418d-92d0-5d55408eaadb/content#page=1).

Selbst eingesehen: Definitionen S. 149–150, Theorem 2 S. 152 ([PDF-Seite 4](https://diposit.ub.edu/server/api/core/bitstreams/bb51fe23-6277-418d-92d0-5d55408eaadb/content#page=4)), insbesondere den Beweisabschnitt zu Flächen in S. 160. Es handelt sich nicht lediglich um eine bibliographische Zuschreibung.

### Aussage und Voraussetzungen

In seinen Definitionskonventionen arbeitet Xambó über einem algebraisch abgeschlossenen Körper und betrachtet reduzierte, äquidimensionale, nichtentartete projektive Varietäten. Eine irreduzible Varietät V ⊂ ℙⁿ heißt von minimalem Grad, wenn

    deg V = n − dim V + 1.

Theorem 2 klassifiziert die irreduziblen Minimalgradvarietäten bis auf projektive Äquivalenz: rationale Normalscrolls, Quadriken der dort angegebenen Rangklasse, oder Veroneseflächen bzw. Kegel darüber. Für den hier interessierenden Fall ist weder eine Quadrik-Hyperfläche noch eine Veronesefläche bzw. deren Kegel möglich.

Der Beweis des Theorems, S. 160, behandelt ausdrücklich den Fall d = 2, n = 4 (d bezeichnet dort die **Dimension**, nicht den Grad): die singuläre kubische Fläche ist vom Typ S(3,0), die nichtsinguläre vom Typ S(2,1). Xambó verwendet absteigende Reihenfolge der Scrollparameter. In der Notation des Projekts sind das S(0,3) und S(1,2). Es handelt sich hier also sogar um die unmittelbar passende Spezialaussage im Original, nicht nur um einen Rückschluss aus einem allgemeinen Klassifikationssatz.

Die Scrolls werden am Anfang des Artikels durch die vollständige tautologische lineare Schar des projektivierten Bündels ⊕ O(nᵢ) auf ℙ¹ definiert; die Dimension des umgebenden Raums ist Σ nᵢ + d − 1. Für d = 2, n = 4 ist Σ nᵢ = 3. Die beiden nichtnegativen Parameterpaare (bis auf Vertauschung) sind (1,2) und (0,3).

- S(1,2): glatter kubischer Scroll. Das zugehörige projektivierte Bündel ℙ(O(1) ⊕ O(2)) ist, nach gemeinsamer Bündeltorsion, ℙ(O ⊕ O(1)) = 𝔽₁.
- S(0,3): Kegel über der rationalen Normalkurve vom Grad 3 in ℙ³, also über der verdrehten Kubik. Dass ein Parameter 0 einen Kegelscheitel ergibt, ist auch in der anschaulichen Scrollbeschreibung des Artikels, S. 150, ersichtlich.

**Charakteristik:** Xambós einleitende Körperannahme ist algebraisch abgeschlossen, ohne eine Charakteristikbeschränkung. Der oben genannte Spezialfall ist im so formulierten Beweis enthalten. Keine Annahme char ≠ 2 und keine Voraussetzung der Glattheit für die Klassifikation insgesamt.

**Unabhängige Kontrolle der Literaturformulierung:** De Concini–Eisenbud–Procesi, *Hodge algebras*, Astérisque 91 (1982), §13, Theorem 13.1 (Del Pezzo–Bertini), S. 54 ff., [Original-PDF](https://smf.emath.fr/system/files/filepdf/AST_1982__91__1_0.pdf#page=55): dieselbe Klassifikation über einem algebraisch abgeschlossenen Körper; das Werk verweist für eine verbesserte Beweisfassung auf Xambó und bezeichnet eine ältere Fassung von Harris ausdrücklich als char 0. Ferner M. Brodmann–E. Park, *On varieties of almost minimal degree I: Secant loci of rational normal scrolls*, Einleitung S. 1, [PDF](https://www.math.uzh.ch/d.php/publication/551#page=1), nennt ausdrücklich beliebige Charakteristik für die Klassifikationsaussage. Beide Stellen selbst eingesehen; sie dienen nur als zusätzliche Bestätigung. Der Beweis von Eisenbud–Harris (1987) wurde nicht eigenständig eingesehen und wird nicht als Primärbeleg verwendet.

### Urteil L1

**An der Quelle bestätigt.** Anwendbare Fassung: Jede reduzierte irreduzible nichtentartete Fläche von Grad 3 in ℙ⁴ über einem algebraisch abgeschlossenen Körper beliebiger Charakteristik ist projektiv äquivalent zu S(1,2) oder S(0,3). Insbesondere char 2.

## 2. L2 — Erzeugungsgrad des homogenen Ideals der rationalen Quintik

### Quelle und genaue Stelle

L. Gruson, R. Lazarsfeld und C. Peskine, *On a theorem of Castelnuovo, and the equations defining space curves*, Inventiones Mathematicae **72** (1983), S. 491–506.

[Originalaufsatz (PDF auf Robert Lazarsfelds Universitätshomepage)](https://commack.math.stonybrook.edu/robert.lazarsfeld/Reprints/Gruson.Laz.Peskine.Castelnouvu.Bound.pdf).

Selbst eingesehen: Einführung und Corollary (i), S. 491–492; §0.1 S. 493 ([PDF-Seite 3](https://commack.math.stonybrook.edu/robert.lazarsfeld/Reprints/Gruson.Laz.Peskine.Castelnouvu.Bound.pdf#page=3)); §1, Theorem 1.1 S. 494 ([PDF-Seite 4](https://commack.math.stonybrook.edu/robert.lazarsfeld/Reprints/Gruson.Laz.Peskine.Castelnouvu.Bound.pdf#page=4)).

### Aussage und Voraussetzungen

Theorem 1.1 besagt: Für eine reduzierte irreduzible nichtentartete projektive Kurve C ⊂ ℙʳ vom Grad d ist die Idealgarbe I_C (d + 2 − r)-regulär im Sinne von Castelnuovo–Mumford. Der Artikel behandelt r ≥ 3. Die Kurve muss weder glatt noch rational sein.

Vor dem Theorem werden die Konsequenzen der Regularität angegeben: globale Erzeugung der entsprechenden Twistgarbe und Surjektivität der Multiplikationsabbildungen der globalen Schnitte. Insbesondere gibt Corollary (i) der Einführung (Eigenschaft (C_n)) an, dass die Gleichungen des homogenen Ideals in Graden höchstens d + 2 − r erzeugt werden. Der Schluss gilt für das **homogene Ideal**, nicht nur seine mengentheoretische Nullstellenmenge.

Für d = 5, r = 4 folgt

    reg(I_C) ≤ 5 + 2 − 4 = 3,

also I(C) erzeugt durch homogene Polynome von Grad höchstens 3. Der im Auftrag verlangte Grad ≤ 4 ist damit sogar übertroffen. Dies ist lediglich die Einsetzung in den zitierten Satz.

**Charakteristik:** Die Quelle ist hier besonders eindeutig. In §0, Konvention (0.1), S. 493, nennen die Autoren ausdrücklich einen algebraisch abgeschlossenen Körper *of arbitrary characteristic*. Damit gilt Theorem 1.1 einschließlich Charakteristik 2. Eine Annahme der Separabilität einer generischen Projektion muss nicht nachgetragen werden.

**Terminologische Korrektur:** Eine rationale *Normalkurve* vom Grad 5 liegt in ℙ⁵. In ℙ⁴ geht es um eine glatte nichtentartete rationale Quintik mit möglicherweise unvollständiger Schar des Grad-5-Geradenbündels. GLP verlangt keine lineare Normalität. Die Nichtentartetheit ist in §4.4 der Gegenlesung die relevante Voraussetzung (der Auftrag nennt zuvor nichtentartete Kurven).

### Urteil L2

**An der Quelle bestätigt**, ausdrücklich charakteristikfrei, für reduzierte irreduzible nichtentartete Quintiken in ℙ⁴. Tatsächlich genügt Grad ≤ 3. Die Aussage über einen Definitionskörper durch rationale Punkte in §4.4 wird hier nicht unabhängig nachgeprüft; dies war nicht Teil des Literaturauftrags.

## 3. L3 — Generische Flachheit und geometrische Integrität der Fasern

### Quellen und genaue Stellen

Sämtliche nachfolgend genannten Stacks-Stellen wurden an der jeweiligen Webseite selbst eingesehen. Die dauerhaft stabilen Tags sind den Abschnittsnummern vorzuziehen, weil sich letztere ändern können.

**(a) Generische Flachheit.** The Stacks Project, [Proposition 29.28.1 (Tag 052A)](https://stacks.math.columbia.edu/tag/052A), *Generic flatness*.

Für einen Morphismus f: X → S von endlichem Typ mit integralem Basisschema S und eine quasi-kohärente O_X-Garbe endlichen Typs M gibt es ein dichtes offenes U ⊂ S, sodass X_U → U flach und von endlicher Präsentation ist und M|_{X_U} flach über U sowie als O_{X_U}-Garbe endlich präsentiert ist. Für das bloße Flachmachen der Familie genügt M = O_X. Die integrale (nicht nur irreduzible) Basis ist Voraussetzung der hier zitierten Proposition.

**(b) Geometrische Reduziertheit der generischen Spezialisierungen.** The Stacks Project, [Lemma 37.26.4 (Tag 0578)](https://stacks.math.columbia.edu/tag/0578).

Voraussetzungen: f: X → Y von endlichem Typ, Y irreduzibel mit generischem Punkt η, X_η geometrisch reduziert über κ(η). Schluss: Es gibt eine nichtleere offene Teilmenge V ⊂ Y, über der alle Fasern geometrisch reduziert sind.

Ergänzend steht in [Lemma 37.26.7 (Tag 0C0E)](https://stacks.math.columbia.edu/tag/0C0E) die **globale Offenheit der geometrischen Reduziertheit**: für f flach, eigentlich und von endlicher Präsentation ist die Menge der Punkte y mit geometrisch reduzierter Faser X_y offen.

**(c) Geometrische Irreduzibilität der generischen Spezialisierungen.** The Stacks Project, [Lemma 37.27.5 (Tag 0559)](https://stacks.math.columbia.edu/tag/0559).

Voraussetzungen: f: X → Y von endlichem Typ, Y irreduzibel mit generischem Punkt η, X_η geometrisch irreduzibel über κ(η). Schluss: Über einem nichtleeren offenen V ⊂ Y sind sämtliche Fasern geometrisch irreduzibel.

### Präzise für die im Auftrag gebrauchte Form

Eine geometrisch integrale generische Faser ist geometrisch reduziert und geometrisch irreduzibel. Damit liefern (b) und (c), auf der irreduziblen Basis beide offenen Mengen schneidend, die folgende direkte Kombination der zitierten Lemmata:

> Ist f: X → Y ein Morphismus endlichen Typs mit irreduzibler Basis Y und geometrisch integraler generischer Faser X_η, so existiert ein nichtleeres (dichtes) offenes V ⊂ Y, auf welchem sämtliche Fasern geometrisch integral sind.

In dieser generischen Form werden Eigentlichkeit, Flachheit und Kurvendimension nicht einmal vorausgesetzt. Hat man eine projektive Familie auf einer integralen Parameterkurve, liefert (a) zusätzlich die gewünschte Flachheit nach Verkleinerung der Basis. Für die Spezialisierungsaussage aus §4.5 genügt genau die Form mit geometrisch integraler generischer Faser, unter Voraussetzung eines solchen Familienmodells.

**Charakteristik:** Alle oben genannten Sätze sind für Schemata ohne Einschränkung der Charakteristik formuliert; weder die Residuenkörper noch der generische Funktionenkörper müssen perfekt sein. Es ist aber wesentlich, zwischen integral und **geometrisch** integral zu unterscheiden. Die Reduziertheit einer Faser allein über einem imperfekten Funktionenkörper genügt für (b) nicht. Die Frage, über welcher rein inseparablen Erweiterung das konkrete Familienmodell im Zustand 71 definiert ist (Reparatur R3), wird hier auftragsgemäß nicht separat geprüft.

### Abgrenzung zur vorgeschlagenen EGA-Stelle

Der im Auftrag genannte [EGA IV, dritte Partie, Publ. Math. IHÉS 28 (1966), DOI 10.1007/BF02684343](https://www.numdam.org/item/PMIHES_1966__28__5_0/) wurde bibliographisch identifiziert, einschließlich Gegenkontrolle bei Springer. Der Volltext war über die benutzten PDF-Zugänge nicht auslesbar; §12.2.4 selbst wurde nicht eingesehen. Daher wird diese Nummer nicht als verifizierter Beleg ausgegeben.

Die volle Aussage „die gesamte Menge geometrisch integraler Fasern eines eigentlichen flachen Morphismus endlicher Präsentation ist offen“ ist stärker als alleinige Existenz eines dichten guten offenen Teilstücks bei geometrisch integraler generischer Faser. Tag 0C0E allein belegt nur geometrische Reduziertheit, nicht geometrische Integrität. Die hier tatsächlich eingesehenen Stacks-Stellen tragen die für die generische Spezialisierung benötigte Fassung; die weitergehende globale Offenheit in exakt der genannten EGA-Fassung wurde nicht an ihrer Quelle verifiziert.

### Urteil L3

**Bestätigt mit expliziter Voraussetzung geometrisch integraler generischer Faser**, in der für den Spezialisierungsschritt benötigten Form. Generische Flachheit eigenständig und an der Quelle bestätigt. Die im Auftrag daneben wörtlich formulierte globale Offenheitsaussage ist innerhalb der Suchgrenze nicht direkt an der Quelle verifiziert worden. Kein Charakteristikausschluss.

## 4. Abschluss und Abbruch

Die Suche wurde auf zwei Suchrunden begrenzt: zunächst Sammelsuche zu L1–L3, dann gezielte Nachsuche nach den Originalartikeln und dauerhaften Stacks-Fundstellen. Öffnen der gefundenen Originalseiten, Nachlesen der Satzstellen und Verfolgen zugehöriger Verweise erfolgten innerhalb dieser Runden; nach der zweiten Suchrunde keine weitere Stichwortsuche.

Empfohlene Referenzsubstitution in der Literaturangabe zu §4.6:

- L1: Xambó (1981), Theorem 2, insbesondere Beweis S. 160, Fall d = 2, n = 4.
- L2: GLP (1983), Theorem 1.1 und Corollary (i), mit Konvention (0.1); Schranke 3 statt 4.
- L3: Stacks Tags 052A, 0578, 0559. Hier ausdrücklich die generische Fassung und geometrische Integrität der generischen Faser nennen; EGA IV 12.2.4 nicht als an der Quelle gelesen ausgeben.

Keine eigene Beweisarbeit am Zustand 71, keine Prüfung der vier Reparaturen oder anderer Schritte, kein Lean, keine Statusänderung, keine Änderungen im Repo.
