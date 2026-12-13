Außerhalb der Stufen, ungeprüft, kein Status.

# Durchsicht des Einreichungsplans für die Pappus-Schranken

## Die drei wichtigsten Änderungen vor der Festlegung

**hergeleitet (Prosa)** — **1. Die universelle Untergrenze zuerst mit 165/34 versuchen.** Eine andere Linearkombination dreier vorhandener Lean-Lemmata liefert `165m ≤ 34R_K(m)`. Sie eliminiert die Variable qY direkt. Bei m = 129 steigt die ganzzahlige Untergrenze von 626 auf 627. Aufwand klein bis mittel für den neuen Schlussteil in Lean. Vor der Festlegung testen, bis dahin 626/129 als Rückfallwert behalten. Basis sind `Slope626.lean`, Z. 24–62, und `SlopeDimensions.lean`, Z. 53–66. Die Rechnung und ein Lean-Entwurf folgen unten.

**hergeleitet (Prosa)** — **2. F108 mit drei Zertifikaten portieren und früh im Comparator testen.** Der Umweg über `rank99_upper_of_fourth` zieht trotz des direkten GF(3)-Falls die ganze Rechnung über 𝔽₃(t) herein. Eine kurze Zusammenführung in der neuen Lösung spart 108 von 432 großen Teilprüfungen. Aufwand mittel, alle portierten Dateien können zeichengleich bleiben. Siehe `PappusLift99Three.lean`, Z. 31–41, und `PappusLift99.lean`, Z. 39–56.

**hergeleitet (Prosa)** — **3. Endliche Familien sichtbar machen und Breite 99 mit 481–486 für Körper mit mindestens drei Elementen aufnehmen.** Ab m = 3 liefern `upper_bound_floor16` und `upper_bound_floor25` mindestens ⌊m/16⌋ eingesparte Produkte für alle Körper und mindestens ⌊2m/25⌋ für Körper mit mindestens drei Elementen (`PappusFloor16.lean`, Z. 27, `PappusAsymptotic.lean`, Z. 16). Die Untergrenzen gelten bereits für jedes m. Schon `lower_bound_slope_626_129_all` gibt 481 anstelle der geplanten 477. Aufwand sehr klein, keine weiteren Zertifikate. Die strikten Schwellen bleiben im Kurztext.

**übernommen (Quelle)** — Lesestand der Durchsicht auf `main` ist `68934490c7e2956e7449b00e7530123a4b60cc70`. Das Ziel steht in [Stufe 16](stufe16-protokollentwurf.md#L15-L27). Im Folgenden ist R(m) der Rang `MatMulRank.tensorRank K 3 2 m`, H die Hypothese `∃ a : K, a ≠ 0 ∧ a ≠ 1`. Pappus-Dateien liegen in [paket-pappus](steigung-150-31/lean/paket-pappus/), die neuen unteren Schranken in [paket-626-129](steigung-150-31/lean/paket-626-129/) und [paket-558-115](steigung-150-31/lean/paket-558-115/). Die übrigen Lean-Dateien stammen aus `lean/MatMulRank/` und `lean/YangBounds/`.

**übernommen (Quelle)** — Während der Durchsicht kam Version 0.18 auf `main` (`f3abd2aa454d5909fcbdbec0f75e9340c7440516`, `PROTOKOLL.md`, Z. 713–759). Die sieben Ziele blieben gleich. Z. 729 verlangt jetzt ausdrücklich auch für 54/11 die Form mit ∃ L und `Tendsto`. Z. 759 legt den Schlusslauf auf einem gemeinsamen Commit, die Comparator-Schleife samt Gegenprobe und die Abhängigkeitsliste fest. An den untersuchten Lean-Quellen hat sich dabei nichts geändert.

**hergeleitet (Prosa)** — Damit sind 165/34 und die geänderte Auswahl der Endsätze Vorschläge zur Anpassung des festgelegten Ziels. Ohne eine solche Entscheidung bei 626/129 bleiben und die strikten Sätze wie in `PappusHeadline.lean` aus den Floor-Sätzen gewinnen. Die frühe Laufzeitprobe kann zusätzlich zur vorgeschriebenen Schleife erfolgen.

## Warum die universelle Untergrenze steigt

**übernommen (Quelle)** — In Charakteristik zwei verwendet `slope_626_moving` für die zweite Abschätzung von q wieder die älteren Zeilen. Die [Herleitung zum Rückkehrrand](steigung-150-31/chatgpt-qy-rueckkehr-rand.md#L356-L361) lässt die Optimierung ausdrücklich aus. Im selben bewegten Rahmen stehen alle drei folgenden Zeilen bereit. Ich schreibe B für `bE`, T für `finrank F (EE M)`, p für `pY`, q für `qY`, a für `aStar`, h für `hStar` und y für g + 2d.

| Lean-Lemma | Ungleichung | Gewicht |
|---|---|---:|
| `SlopeBrentImage.lean` · `brent_row_seven` | B + T + q ≤ 2y | 1 |
| `SlopePureLift.lean` · `brent_row_eleven_pure` | 2s + 2p + B + a + 2T ≤ 6y | 4 |
| `Slope626.lean` · `quadratic_row_pure` | 4s ≤ 5B + 5v + q + p + 3T + a | 1 |

**hergeleitet (Prosa)** — B und q fallen weg. Es bleibt `12s + 7p + 3a + 6T ≤ 26y + 5v`. Fünfmal diese Zeile, abzüglich des 40-Fachen der ersten und des 12-Fachen der zweiten Gleichung aus `slope_dimension_identities` (jeweils linke minus rechte Seite), ergibt mit x = 5r − 24m

```text
30g + 15v + 260e + 100h + 15a + 30T + 35p ≤ 680r − 3300m.
```

**hergeleitet (Prosa)** — Die linke Seite ist nichtnegativ durch `koszul_defects_nonneg` und die Dimensionsdefinitionen. Nach Division durch 20 folgt `165m ≤ 34r`. Der Übergang vom verkürzten Verfahren zur ursprünglichen Länge geht in der richtigen Richtung, da r beim Kürzen nur sinkt. Für (2 : K) ≠ 0 reicht `Slope558.lean`, `lower_bound_slope_1626_335`. Die Differenzen sind 165/34 − 626/129 = 1/4386 und 1626/335 − 165/34 = 9/11390.

**gerechnet (Programm)** — Ich habe die drei Zeilen und die beiden Dimensionsgleichungen als ganzzahlige Koeffizientenvektoren mit Gewichten (5, 20, 5, −40, −12) addiert und x eingesetzt. In der Reihenfolge (s,B,q,p,a,T,v,g,d,e,h,m,r) kam (0,0,0,35,15,30,15,30,0,260,100,3300,−680) heraus. Als Gegenprobe erfüllt (m,r,d,s,B,q) = (68,330,9,39,30,6) mit x = 18 und g = v = e = h = a = T = p = 0 alle fünf Zeilen mit Gleichheit. Aus genau diesen Zeilen und Nichtnegativität allein kommt also keine höhere Steigung. Der Zahlenpunkt sagt nichts über die Existenz eines Verfahrens.

**offen** — Lean-Vorschlag im Kontext von `Slope626.lean`, Z. 9–21. Die drei Lemmata stehen im Namensraum `YangBounds.Slope.Brent`. Für ein neues Lemma mit den Argumenten von `slope_626_moving` und Ziel `165 * m ≤ 34 * r` die Z. 40–47 von `pure_slack` bis einschließlich `unfold x at h1 h2` übernehmen. Anschließend genügt voraussichtlich dieser Schluss.

```lean
  have hb : 30 * g M + 15 * v M + 260 * e M + 100 * hStar M +
      15 * aStar M + 30 * finrank F (EE M) + 35 * pY M ≤
      680 * (r : ℤ) - 3300 * m := by
    linear_combination 5 * h7 + 20 * h11 + 5 * h13 - 40 * h1 - 12 * h2
  obtain ⟨hv, hg, -, he, hh⟩ := koszul_defects_nonneg (M := M) hs
  omega
```

**hergeleitet (Prosa)** — Für den Rücktransport die Z. 72–99 derselben Datei mit neuem Lemma und neuen Koeffizienten als Vorlage verwenden. Dann `tensorRank_eq_yangBounds` und das Grenzwertargument aus `PappusHeadline.lean`, Z. 73–81, in der Lösung anwenden. `slope_ge` ist dort privat. Die neuen Hilfssätze vorab einplanen, damit die Portierung selbst unverändert bleibt (Stufenentwurf Z. 29–43). Den zusätzlichen Schritt in `SolutionPappus` vorab mit dem Umfang von Stufe 16 abstimmen. Bis zum erfolgreichen Lauf getrennt von den vorhandenen Lean-Sätzen führen.

**hergeleitet (Prosa)** — **Zusatz mit niedriger Priorität.** Für ungerade k folgt sogar `R(34k) ≥ 165k + 1`. Bei Gleichheit mit 165k müsste die verkürzte Länge ebenfalls 165k sein. In Charakteristik zwei verschwinden dann alle Summanden links, also x = 2d nach der ersten Dimensionsgleichung. Zugleich ist x = 9k ungerade (`SlopeErrorSpace.lean`, Z. 61, d ganzzahlig). Außerhalb dieser Charakteristik folgt die strikte Ungleichung schon aus 1626/335. Aufwand klein nach dem neuen Lemma, als Testfall m = 34 mit Untergrenze 166 verwenden. Für den Eintrag würde ich die allgemeine Steigung vorziehen.

## F108 und der Prüfaufwand

**übernommen (Quelle)** — `PappusLift99Three.lean` verwendet bei 3 = 0 den Homomorphismus aus dem Primkörper für die ganze Charakteristik. Bei 2 = 0 ruft es `rank99_upper_of_fourth` auf. Der Beweisterm dieses Satzes verweist seinerseits auf `three99_check` für 𝔽₃(t). Dieser Fall ist beim konkreten Aufruf unerreichbar, die Abhängigkeit des allgemeinen Satzes bleibt. `PappusCheck99Gf3` ist der benötigte direkte Fall, `PappusCheck99Three` der entbehrliche Polynomfall.

**gerechnet (Programm)** — Für die folgenden Wurzeln habe ich die lokalen Importzeilen rekursiv verfolgt, zuerst im Hauptbaum gesucht und fehlende YangBounds-Module aus `erkundung/steigung-150-31/lean/paket-*/` ergänzt. Gezählt sind die zu kopierenden Lean-Quellen ohne die neu zu schreibende Lösung. In der Tabelle ist `Pappus` vor den Modulnamen weggelassen, außer bei `Slope626`, das kein solches Präfix trägt.

| Wurzeln | Kopien | Bytes | F108-Teilprüfungen |
|---|---:|---:|---:|
| Headline, Lift99Three | 51 | 2 262 004 | 432 |
| Headline, Check99Q, Check99Two, Check99Gf3 | 47 | 1 557 073 | 324 |
| Floor16, Asymptotic, Slope626, dieselben drei Checks | 45 | 1 549 512 | 324 |

**gerechnet (Programm)** — In allen drei Fällen gehören je drei Dateien aus den beiden Untergrenzenpaketen dazu, außerdem `paket-8/Upper3x2x9.lean` und `paket-354-73/SlopePairSpacePlus.lean`. Die erste Variante enthält 43 Pappus-Dateien. `PappusSummary`, `PappusEleven` und `PappusData25` fehlen schon dort. Der Wechsel zur zweiten spart `PappusLift99Three`, `PappusLift99`, `PappusCheck99Three` und `PappusData99Three`. Der letzte Schritt spart nur noch `PappusHeadline` und `PappusAsymptoticUpper`.

**hergeleitet (Prosa)** — Ich würde die mittlere Variante wählen. In `SolutionPappus` mit eigenen privaten Namen den Anschluss aus `PappusLift99Three.lean`, Z. 15–41, 49–66, nachbilden. Für 2 = 0 direkt `two99Target_value` und die Z. 45–49 aus `PappusLift99.lean` verwenden. Aus a ≠ 1 folgt dort a + 1 ≠ 0 per `mt CharTwo.add_eq_zero.mp h1` wie in `denom25_ne_zero`. Damit liefert `polyMod_sound 2 9` den nötigen Fall. Die lokale Rekursionstiefe und die Taktikimporte beibehalten. Auch die Schranke 54/11 muss den neuen Anschluss verwenden. Nur den Intervallsatz für 99 aus dem Comparator zu streichen spart keinen der vier Checks, solange der alte Grenzwertsatz bleibt.

**übernommen (Quelle)** — [F108-Bericht](steigung-150-31/lean/paket-pappus/bericht-pappus-f108.md#L107-L141) und [GF(3)-Bericht](steigung-150-31/lean/paket-pappus/bericht-pappus-f108-drei.md#L71-L77) melden für Q, Two, Three und Gf3 Modulbauzeiten von 1286, 1669, 1480 und 419 Sekunden aus verschiedenen Läufen mit Parallelität. Der frühere große Einzeltest mit `Int` erreichte 10,7 GB. Die heutigen Gruppen mit je elf Spalten werden in `PappusSplit.lean` durch `check_of_chunks` zusammengeführt. Bei parallelem Bau kann Two weiterhin die Dauer bestimmen.

**offen** — **Frühe Probe vor dem Schlusslauf, Aufwand mittel.** Den Pappus-Comparator als eigenen Job laufen lassen. Der bisherige Job teilt 120 Minuten auf acht Paare auf ([comparator.yml](../.github/workflows/comparator.yml#L60-L65), Z. 109–176). Jeweils Lauf A, frischen Export, Lauf B mit NanoDa, con-ron und Negativkontrolle mit Laufzeit, maximalem Speicher, Exportgröße und SHA protokollieren. Die abgelehnte Kontrolle muss am fehlenden Axiom scheitern, ein beliebiger Fehlercode genügt dafür nicht. Auch die Exportcodes explizit prüfen und die aus der einzelnen Logzeile gelesenen Ziele gegen alle `theorem_names` abgleichen. Eine Zeitgrenze bei Palomar ist laut [Formalien](palomar-formalien.md#L24-L34) unbekannt.

**hergeleitet (Prosa)** — Für die tatsächlichen Beweisabhängigkeiten `.github/scripts/s15_dependencies.lean.txt`, Z. 13–26 und `startConsts`, auf die neuen Endnamen anwenden. Insbesondere bei 54/11 und der 99er-Obergrenze müssen `gf3_99_check`, `two99_check` und `q99_check` erreichbar sein, `three99_check` soll fehlen. Das ist von der Importliste zu unterscheiden. `lake build` erfasst über die Globs in `lean/lakefile.toml` auch unbenutzte portierte Module. Der [Zweitlauf](../.github/workflows/zweitlauf.yml#L202-L225) prüft sie dann nacheinander. Deshalb die vier Dateien bereits bei der Auswahl der Wurzeln aussparen.

**gerechnet (Programm)** — **Reserve bei zu langsamem Replay.** Für die vier 99er-Listen habe ich je Tripel die Anzahlen u, v, w seiner Nichtnullziffern gezählt. `PappusCheck.lean`, Z. 27–41, filtert nach den zwei Eingaben. Bei `two99` ergeben sich Σ 297uv = 3 790 314 Summanden über die Ausgabepositionen, davon nur Σ uvw = 312 745 mit allen drei Ziffern ungleich null. Beim direkten GF(3)-Zertifikat sind es 3 511 728 und 307 692. Das sind Zählwerte für die Formel, keine Messung von Kernoperationen.

**offen** — Falls die Probe scheitert, zuerst an einer teuren Gruppe wie `two99_1_1_0_8` das Überspringen von Summanden mit Ausgabeziffer null vor der Arithmetik messen. `Sound.zero` und der Induktionsschritt aus `dot_sum` liefern die Vorlage. Den Zusatzaufwand für Ziffernzugriff und Verzweigung mitmessen. Ein neuer Prüfer samt neuer Verbindung zu `algorithm` wäre eine eigene Änderung mit höherem Aufwand außerhalb des reinen Kopierplans. Ich würde ihn nur nach Messung erwägen.

## Welche Aussagen in die Challenge gehören

**hergeleitet (Prosa)** — Ich würde einen Eintrag mit den folgenden neun Deklarationen wählen. Der Zusatzaufwand liegt überwiegend beim Aussagen-Abgleich. Die Namen sind Vorschläge unter `MatMulRank`. Die Tabelle verwendet den bereits vorhandenen Wert 626/129. Wenn der neue Schlussteil den Prüflauf besteht, überall gemeinsam auf 165/34 wechseln. Dabei die Literatur- und Abbruchschwelle in Z. 49–51 des Entwurfs bewusst gesondert festlegen.

| Kurzname | Geltung | Aussage | Vorlage |
|---|---|---|---|
| `rank_16` | alle K | R(16) = 79 | `rank16` |
| `ranks_13_to_15` | H | R(13) = 64 ∧ R(14) = 69 ∧ R(15) = 74 | `rank13_of_third`, `rank14_of_third`, `(ranks_of_third h).1` |
| `upper_floor16` | alle K, m ≥ 3 | R(m) ≤ 5m − ⌊m/16⌋ | `upper_bound_floor16` |
| `upper_floor25` | H, m ≥ 3 | R(m) ≤ 5m − ⌊2m/25⌋ | `upper_bound_floor25` |
| `lower_all` | alle K, m ∈ ℕ | 626m ≤ 129R(m) | `lower_bound_slope_626_129_all` |
| `lower_ne_two` | (2 : K) ≠ 0, m ∈ ℕ | 1626m ≤ 335R(m) | `lower_bound_slope_1626_335` |
| `rank_25_bounds` | H | 122 ≤ R(25) ≤ 123 | `rank25_bounds_of_third` |
| `rank_99_bounds` | H | 481 ≤ R(99) ≤ 486 | `lower_all` bei 99, direkter F108-Anschluss |
| `limit_bounds` | alle K | ein Grenzwert mit zwei bedingten Zusätzen | `tendsto_rankSlope`, `PappusHeadline.lean`, Z. 91–121, F108 |

**hergeleitet (Prosa)** — Die Ränge 13–15 und der unbedingte Rang 16 decken Ziel 1 und 2 ohne Doppelung. Die Floor-Sätze ersetzen beide strikten Deklarationen. Wegen 2/25 > 1/13 dominiert der zweite auch `upper_bound_floor13` und spart schon bei m = 25 zwei Produkte. In Lean `(2 * m) / 25` in ℕ schreiben. Die Restbreiten 26 und 27 werden durch 13 + 13 und 13 + 14 abgedeckt (`PappusAsymptotic.lean`, Z. 16–44). Die Schwellen 13 und 16 sind hinreichend. Daraus folgt keine Minimalität der Startbreite.

**gerechnet (Programm)** — Für 99 gilt `129·480 = 61920 < 626·99 = 61974 ≤ 62049 = 129·481`. Auch 1626/335 gibt aufgerundet 481. Die 477 in `rank99_bounds_of_third` stammen nur aus Yang + 1. Für 25 geben beide Steigungen aufgerundet 122. Für alle Körper erhält man aus den unbedingten Familien zusätzlich [122,124] bei 25 und [481,489] bei 99. Die Intervalle [83,84] bei 17 und [88,89] bei 18 gelten ebenso universell. Ich würde diese vier Folgerungen als Beispiele verwenden. Der Einzelname `rank17_upper` in `PappusParameter.lean` allein verlangt noch `CharP K 2`.

**hergeleitet (Prosa)** — 25 ist als Spezialfall der Familien mathematisch redundant, aber als knappe Alternative zwischen zwei Rängen und als Anker für F27 lesenswert. Bei Platzdruck würde ich zuerst diesen eigenen Comparator-Namen streichen. Bei 99 spart F108 gegenüber der 25er-Familie zwei weitere Produkte (486 gegenüber 488). Die beiden unteren Familien wie in `SolutionBundle6313.lean`, `rank_three_two_slope_63_13`, durch `rw [tensorRank_eq_yangBounds]` transportieren. Für den Intervallsatz genügt dann `have := lower_all K 99` mit `omega` für die linke Seite. Keine Rückrechnung aus einer Grenzwertaussage nötig.

**hergeleitet (Prosa)** — Für das letzte Ziel den Grenzwert pro Körper nur einmal binden. So bleibt jede Verschärfung mit genau ihrer Hypothese lesbar. Die stärkere Untergrenze braucht kein H. Wenn 2 ≠ 0, ist 2 selbst verschieden von 0 und 1. In Charakteristik zwei kann H dennoch gelten, etwa in 𝔽₄. Vorlage für den Satztyp nach `open Filter` und `open scoped Topology` ist

```lean
theorem limit_bounds (K : Type u) [Field K] :
    ∃ L : ℝ, Tendsto (fun m : ℕ => (tensorRank K 3 2 m : ℝ) / m) atTop (𝓝 L) ∧
      (626 : ℝ) / 129 ≤ L ∧ L ≤ (79 : ℝ) / 16 ∧
      ((2 : K) ≠ 0 → (1626 : ℝ) / 335 ≤ L) ∧
      ((∃ a : K, a ≠ 0 ∧ a ≠ 1) → L ≤ (54 : ℝ) / 11) := by
  sorry
```

**hergeleitet (Prosa)** — Als Zeugen `rankSlope K` in der Lösung einsetzen. `atTop` macht den Wert bei m = 0 belanglos. Das vorhandene `slope_bounds_of_third` endet bei 123/25, `rankSlope_bounds_54_11` beginnt bei 558/115. Keines der beiden ist die gewünschte Kombination. Die Hypothese über das dritte Element bleibt im Satztyp und wird keine Instanz. Die Konvergenz gilt bei festem K in der Breite m. „Asymptotic rank“ kann als Grenzwert von Tensorpotenzen gelesen werden und sollte hier vermieden werden.

**hergeleitet (Prosa)** — **Aussagen-Abgleich, kleiner Aufwand.** Zu den offenen Punkten in [Antigravity](steigung-150-31/lean/paket-pappus/antigravity-vorpruefung-aussagen.md#L158-L163) in der neuen Lösung die Typen mit voll qualifiziertem `MatMulRank.tensorRank` angeben. `Solution.lean`, Z. 55–77, liefert Nichtleerheit der Menge in `sInf` und die Brücke zu `YangBounds.tensorRank`. In der Challenge reicht die Konvergenzformel selbst aus. Sie lässt die Implementierung von `Subadditive.lim` vollständig auf der Lösungsseite. „Explizit“ im Text an die Zertifikate der Basisfälle und die Blockzerlegung binden. Die verglichenen Rangungleichungen allein liefern dem Leser keine ausführbare Funktion, die für jedes m die Faktoren ausgibt.

### Eine endliche Schranke mit der Steigung von F108

**hergeleitet (Prosa)** — **Mittlere Priorität, kleiner Zusatzaufwand.** Wer 54/11 schon für endliche m nutzen will, bekommt unter H für q ≥ 0 und s = 0 oder s ≥ 3

```text
R(99q+s) ≤ 486q + 5s − ⌊2s/25⌋.
```

**hergeleitet (Prosa)** — Induktion über q mit `rank_add_columns` und der 99er-Obergrenze. Der Anfang ist `upper_bound_floor25`, für s = 0 zusätzlich `YangBounds.tensorRank_le_mul` aus `Basic.lean`, Z. 131, über die Rangbrücke. s darf größer als 98 sein. Bei Rest 1 oder 2 und m ≥ 3 nimmt man einen 99er weniger und s = 100 oder 101. Ein blindes Addieren von neun Ersparnissen pro vollem 99er wäre hier unbegründet.

**gerechnet (Programm)** — Für s = 0, 3 bis 98, 100 oder 101 ist das Maximum von `s − 11⌊2s/25⌋` gleich 21 bei s = 98. Für s = 99 allein gäbe die 25er-Formel 22, hier verwendet man direkt F108. Mit 11·486 = 54·99 ergibt sich für m ≥ 3 die einfache Folgerung `11R(m) ≤ 54m + 21`, äquivalent zu `R(m) ≤ ⌈54m/11⌉ + 1`. Bei m = 112 liefert die Blockformel sogar 550 gegenüber 552 aus der 25er-Familie. Ich habe Zerlegung und Rundung für 3 ≤ m < 100 000 gegengeprüft.

**hergeleitet (Prosa)** — Als kompakte Lean-Variante für die Folgerung genügt starke Induktion. Bis einschließlich 101 genügen die 25er-Schranke mit `omega` und der Sonderfall 99. Ab 102 zieht man 99 ab. Bei unverändertem Zeitplan würde ich die Blockformel im Begleittext als Folgerung markieren, die zwei fertigen Floor-Sätze im Comparator belassen und keine weiteren ähnlichen Sätze stapeln.

## Vor der Portierung organisatorisch klären

**hergeleitet (Prosa)** — **Importkopf der Challenge, hohe Priorität, kleiner Vorversuch.** Alle acht bisherigen Challenge-Dateien verwenden den Kopf aus `Definitions.lean`, Z. 1–8. Für ℝ und `Tendsto` einen zusätzlichen Mathlib-Import vorsehen. Der im Paket verwendete Ausgangspunkt ist `Mathlib.Analysis.Subadditive` (`PappusAsymptotic.lean`, Z. 6). Bei Aufnahme in die bisherige Schleife würde jeder zusätzliche Import am Kopfvergleich in [lean-project.yml](../.github/workflows/lean-project.yml#L94-L129) scheitern. Den Block Z. 26–58 weiterhin exakt vergleichen und den erlaubten Pappus-Kopf separat festlegen. Zuerst eine kleine Challenge mit Block und Grenzwertsatz gegen die echte Rangdefinition vergleichen. Textgleichheit des Blocks allein garantiert bei geänderter Instanzsuche keine gleichen Lean-Terme (`Definitions.lean`, Z. 17–23). Bei Problemen die Mathlib-Importe gezielt verkleinern.

**hergeleitet (Prosa)** — **Schlusslauf, hohe Priorität, kleiner bis mittlerer Aufwand.** Für den gemeinsamen Prüfcommit aus Version 0.18 die folgenden Kontrollen vorsehen. In [lean_report.py](../.github/scripts/lean_report.py#L346-L395) die neue Challenge und die Lösungsnamen aufnehmen. Die vorgesehenen Löcher je verglichenem Satz zählen, sonstige Löcher und fehlende oder fremde Axiome als Fehler behandeln. Für den neuen Vergleich die Paarliste und die Pfadfilter ergänzen. `zweitlauf.yml` nimmt bei manuellem Start standardmäßig main, bei PRs den Kopf, die anderen Workflows verwenden den normalen Checkout. Deshalb die tatsächlich geprüften SHAs vergleichen. Für die spätere Einreichung den endgültigen öffentlichen Commit mit 40 Stellen festhalten ([Formalien](palomar-formalien.md#L17-L28)).

**hergeleitet (Prosa)** — **Körperprobe, kleiner Aufwand.** Die Vorlage heißt [s15_probe.lean.txt](../.github/scripts/s15_probe.lean.txt), die Laufkopie endet auf `.lean`. Zu `ZMod 2`, `ZMod 3` und `ZMod 5` einen Körper mit vier Elementen oder ein explizites Beispiel über `RatFunc (ZMod 2)` mit X ergänzen. Nur dieser vierte Test trifft H zusammen mit 2 = 0. Bei 𝔽₂ auch ¬H, bei 𝔽₃ H und das Fehlen eines Elements außerhalb von {0, 1, −1} prüfen. So fällt ein Rückfall auf `rank99_upper_of_fourth` in der öffentlichen Signatur auf. `ZMod 4` ist kein Körper. Ein Anwendungsbeispiel prüft die Hypothesen, die Abhängigkeitsliste den Zertifikatsweg.

**hergeleitet (Prosa)** — **Datenbezug nach §5.2, hohe Priorität, mittlerer Aufwand.** Z. 45 des Entwurfs setzt einen eindeutigen Bezug von JSON und Lean voraus. `PappusCheck.lean`, Z. 15–41 und 100–108, prüft eingebettete Zahlen und entfernt die gemeinsame Skala an der Ausgabe. Zwischen dem JSON-Hash und diesen Zahlen fehlt bei bloßer Hashkontrolle ein Schritt. Je erreichter Liste Quellpfad, Hash, Ausschnitt, Produktreihenfolge, Zahlbereich, Skalierung und Rückvergleich der dekodierten Tripel festhalten. Die frische Sitzung erhält Daten und Spezifikation ohne Prüfercode gemäß §5.2 von `PROTOKOLL.md` (Z. 753–759 im Lesestand, Z. 821–827 in Version 0.18). Die Generatoren dienen getrennt davon dem Datenabgleich.

**gerechnet (Programm)** — Für `hk3` stimmen die ersten 15 Produkte aus `verfahren/3x2x6-r30-hk71.json` nach Beschränkung von v und w auf drei Spalten mit den Lean-Tripeln überein, für `hk5` alle 25 aus `verfahren/3x2x5-r25-hk71.json`. Unter `pruefer/abgleich/faelle/` liegen gleichnamige gestörte Dateien mit anderen Hashes. Immer den ganzen Pfad binden. Für `hk4` fehlt ein eingechecktes `four.json`. Der [Summenbericht](steigung-150-31/lean/paket-pappus/bericht-pappus-summe.md#L45-L73) gibt Rezept und Sollhash an. Die Metadaten des Erzeugers nennen auch bei MM = 4 noch Breite 8 (`lean/prosa/s12_03_erzeuger.py`, Z. 307–328).

**hergeleitet (Prosa)** — Den 4er-Basisfall vorab als feste Datenquelle bereitstellen oder die kodierten Tripel für beide Prüfungen verbindlich spezifizieren. Nur das zweite Vorgehen käme ohne die temporäre Datei aus und müsste in Z. 45 ausdrücklich zugelassen werden. Die Wahl der Quelle ist relevant, weil `hopcroft_kerr` alle drei Fälle verwendet. Genauso den binären 79er aus `PappusBinary16.lean`, Z. 10–11, von der zweiten Liste mit Suffix `-codex` aus §26 der Lesenotiz unterscheiden.

## Eintragstext und Abgrenzung

**hergeleitet (Prosa)** — **Redaktion, kleiner Aufwand.** [V2](chatgpt-palomar-pappus-v2.md#L17-L33) koppelt „over every field“ an den ganzen Titel. „Exact bilinear algorithms“ kann zudem wie ein Optimalitätsanspruch bei 25 und 99 klingen. Als Titel schlage ich *Bilinear algorithms below 5m products and tensor-rank bounds for 3 × 2 by 2 × m matrix multiplication* vor. Für den vorhandenen Stand der unteren Schranke könnte der mathematische Kurztext so lauten.

**hergeleitet (Prosa)** — Let R_K(m) denote the bilinear tensor rank of multiplying a 3 × 2 matrix by a 2 × m matrix over K. Over every field, R_K(16) = 79. Over fields with at least three elements, the ranks at widths 13, 14 and 15 are 64, 69 and 74, respectively. For m ≥ 3 our algorithms save at least ⌊m/16⌋ products relative to 5m over every field and at least ⌊2m/25⌋ over fields with at least three elements. In particular, fewer than 5m products suffice for every m ≥ 16 over every field and for every m ≥ 13 over fields with at least three elements. Over those larger fields, 122 ≤ R_K(25) ≤ 123 and 481 ≤ R_K(99) ≤ 486. For every m we obtain 129R_K(m) ≥ 626m, strengthened to 335R_K(m) ≥ 1626m in characteristic other than two. For each fixed field the ratios R_K(m)/m converge to a limit between 626/129 and 79/16. The lower endpoint improves to 1626/335 in characteristic other than two. The upper endpoint improves to 54/11 over fields with at least three elements, by repeating the 486-product algorithm at width 99.

**hergeleitet (Prosa)** — **Konsistenz, kleiner Aufwand.** In V2 auch Z. 93–131, 139, 161–176, 191–209, 308–318 und 381–529 aktualisieren. Teil B und 54/11 sind im aktuellen Ziel Pflicht. Den Beitrag zur Untergrenze mit Brent-Fehlern und Liftquotienten erklären. B-040 liefert die unteren Hälften der exakten Ränge, B-042 ist Vorgeschichte. Die Aussage über einen Widerspruch zu einer universellen Optimalitätsbehauptung in Z. 135 ohne konkrete Quelle streichen. Ein Vergleich mit der konstruktiven Marke 5m für m ≥ 3 reicht. Katalogstand, Modell der Multiplikation und Permutationen datiert nennen. Zu Priorität, Grenzrang, optimaler Steigung oder einer rechnerischen Beschleunigung folgt aus diesen Rangschranken nichts.

**übernommen (Quelle)** — Die [Lesenotiz §§25–26](steigung-fuenf/pappus/begleitchat-lesenotiz-fable-dichte-bloecke.md#L575-L630) ordnet die Lean-Arbeit in #1043, #1046, #1047 und #1050 Claude Code (Opus 5.5) zu, den Begleitchat Claude Opus 5.5 und das direkte GF(3)-Zertifikat in #1045 Codex. Sie nennt Erikssons URL ungeprüft. Seine Schranken für ein bestimmtes Ungleichungssystem betreffen einen anderen Umfang als die neuen Zeilen.

**hergeleitet (Prosa)** — Das in V2 Z. 217–273, 318–364 auch bei `automation` und für die Untergrenzen korrigieren. Endnamen und Modul aus der tatsächlichen Solution für jede verglichene Deklaration mit Comparator und YAML abgleichen. Platzhalter für Prüfstand und Kosten nur gemäß aktuellem Schema verwenden. Den verantwortlichen Menschen und die Rolle der KI-Systeme getrennt ausweisen. Als Vorlage für den Umfang der Angaben dient `lean/palomarBundle6313/formalization.yaml`, für die aktuellen Vorgaben [Formalien Z. 36–49](palomar-formalien.md#L36-L49). Den Eriksson-Link bis zur Kontrolle weglassen. Die Literaturwache sollte auch nach unteren Schranken für 2 ≠ 0 fragen. Die zwei Auslöser in Z. 51 des Entwurfs mit „oder“ verbinden, da „nur“ im ersten Satz den zweiten verdeckt.

**hergeleitet (Prosa)** — **Fables Kernsatz als Erklärung, eigener Lean-Weg später.** [Satz F §§5.1–5.4](steigung-fuenf/pappus/claude/fable-kernsatz.md#L165-L294) erklärt die Rolle markierter Sterne und zusammenfallender Fernpunkte bei 𝔽₃. Die Formeln setzen eine zulässige Paarung und treue Realisierung voraus. Sie liefern keine freie Wahl aller Atomzahlen. [Lesenotiz §§27–28](steigung-fuenf/pappus/begleitchat-lesenotiz-fable-dichte-bloecke.md#L631-L675) dokumentiert Gegenproben. Daraus folgen weder ein Lean-Satz für 37 noch die Identität aller erzeugten Listen mit den portierten Daten. Für die binären Fälle fehlt diese Realisierung. Der Umbau über Basis, Rang und Netz ist groß. Selbst bei Satz A erfordern 297² Einträge eines dichten Inversenprodukts jeweils bis zu 297 Summanden. Ohne Laufzeitvergleich würde ich den Weg vor der Einreichung nicht wechseln.

## Umfang dieser Durchsicht

**gerechnet (Programm)** — Alle 320 regulären Lean-Dateien im Lesestand beginnen mit `module`, die längste hat 3 764 physische Zeilen. Alle fünf `generate_*.py` im Pappus-Paket liefen mit `--check` durch. Zusätzlich habe ich in Python alle 26 dortigen `List Term`-Listen aus den Lean-Quellen entpackt, Restquotient null verlangt und die skalierten äußeren Produkte über den Nichtnullstellen aufsummiert. Der Sollwert ist die gemeinsame Skala genau bei i = p, j = k, l = q und sonst null. Ich verglich Ganzzahlen exakt, Primkörpereinträge modulo 3 oder 11, Polynome koeffizientenweise modulo 2 oder 3 und 𝔽₄ mit ω² = ω + 1. Kein Rest blieb übrig. Das umfasst auch Listen außerhalb der empfohlenen Importauswahl.

**offen** — Lean, Lake und die vorbereiteten Mathlib-Artefakte waren hier nicht vorhanden. Keine eigene Elaboration, kein Comparator-, NanoDa- oder Actions-Lauf und keine externe Literatur- oder Registerprüfung. Meine Rechnung mit Kenntnis des vorhandenen Codes zählt nicht als unabhängige Prüfung nach §5.2. Die vorgeschlagenen neuen Schlüsse brauchen den regulären Lean- und Aussagen-Abgleich.
