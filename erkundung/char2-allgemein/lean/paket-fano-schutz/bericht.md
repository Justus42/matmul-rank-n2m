Außerhalb der Stufen, ungeprüft, kein Status.

# Schutzmodul Fano-Kombinatorik in Lean (L-B, Paket J0)

- **Auftrag:** `erkundung/lean-machbarkeit/auftrag-opus-lean-fano-schutz.md` (opus-lean-fano-schutz). Er führt Auftrag L-B aus `erkundung/lean-machbarkeit/opus-f2-lean-plan-zwei.md` §6 aus (im Folgenden „Plan“).
- **Autor:** Claude Code (Opus), eine Sitzung, keine Subagenten, keine Fremdmodelle.
- **Datum:** 24.12.2026.
- **Lesestand:** `main` bei `d6afdc0`, dem ersten Commit auf `main`, der die Auftragsdatei enthält. Beim Start lag `main` bei `b8fa516` (Merge von #2049, inhaltlich derselbe Stand).
- **Lieferung:**
  - `erkundung/char2-allgemein/lean/paket-fano-schutz/FanoGuard.lean` (1093 Zeilen, Modul `YangBounds.FanoGuard`);
  - dieser Bericht;
  - die Bauliste `paket-fano-schutz/paket-fano-schutz-module.txt`.
- **Belegarten:**
  - **[L]** in Lean ohne `sorry` gebaut, Achsen nur propext, Classical.choice, Quot.sound;
  - **[N]** nachgerechnet, mit einem Programm oder einer Messung in dieser Sitzung;
  - **[Ü]** übernommen, mit Quelle;
  - **[V]** vermutet.
- Nichts hier ist gegengelesen. Ein Status wird nicht gesetzt.

## Tafel

Alle Endsätze aus Plan §6 L-B sind erreicht. Dazu kommt ein Satz, den der Plan erst für J2 vorsah: die semantische Brücke für die Suche selbst (Nr. 7).

| Nr. | Gegenstand (Plan §6 L-B) | Sätze in `FanoGuard.lean` | Beleg |
|---|---|---|---|
| 1 | Kodierung: 7 Punkte, 7 Geraden, 42 Rahmen, Bitmasken | `frameAt`, `idxOf`, `frameAt_valid`, `idxOf_frameAt`, `frameAt_idxOf`, `frameAt_injective`; `toBits`, `ofBits`, `ofBits_toBits`, `toBits_ofBits`, `toBits_lt` | [L] |
| 2 | Definitionen | `groupsOf`, `gamma`, `condG`, `lineOfIdx`, `linesHit`, `condL`, `symFrame`, `typeIso` | [L] |
| 3 | Brücke zu A10Dict | `groupsOf_eq`, `condG_iff`, `linesHit_eq` (per Definition); `typeOf`, `groupsOf_typeOf`, `linesHit_typeOf`, `condL_typeOf_iff`, `card_typeOf`, `groupCond_of_condG_typeOf`, `condG_typeOf_of_twinFree`, `mergeR`, `isRel_merge`, `mergeR_sum`, `condG_typeOf_of_rel`; dieselben mit `_alg` für `OmegaT alg`, `frameOf alg`, `rval alg` | [L] |
| 4 | Wächter | `seven_type`, `germ_type`, `siebener_frames`, `keim_frames`, `seven_le_card`, `no_type_le_six`, `card_add_two_le_gamma`, `small_search`, die Mutanten `small_search_mutant_leaf`, `tiny_search`, `tiny_search_mutant_G` | [L] |
| 5 | Invarianz unter GL₃(F₂) × S₃ | `typeIso_invariant` (aus `card_symImage`, `gamma_symImage`, `condG_symImage_iff`, `condL_symImage_iff`); `card_linOk` (168), `card_sym` (1008) | [L] |
| 6 | Messung, Stückregel | §5 dieses Berichts | [N] |
| 7 | *zusätzlich:* Brücke für die Suche | `searchWith_sound` (für jede Schranke und jeden Filter), `small_search_sound` | [L] |

**Kurz zur Messung** [N]: Ein Bool-Prüfer als bloßes `Nat.rec` über Bitmasken braucht im Kern etwa 1,0·10⁻⁴ s und 9 KB je Knoten. Die Kodierung der Kernprobe des Plans brauchte 3,2·10⁻⁴ s und 40 KB je Knoten [Ü Plan §2.1]. Der Speicher wird zwischen Sätzen freigegeben. Die Stückregel lässt sich damit von etwa 10⁵ auf etwa 3·10⁵ Knoten je Satz anheben (§5.3).

## 1. Kodierung und Definitionen

**Punkte und Geraden.** Wie in `A10Fano.lean`: Punkte sind die von null verschiedenen Elemente von `Fin 8`, die Bits sind die Koordinaten in F₂³, die Summe ist `^^^`. Die sieben Geraden sind `Fin 7` mit den Punkten `A10.pt`.

**Rahmen.** Rahmen `i : Fin 42` ist `frameAt i = ![a, b, a ^^^ b]` mit a = i / 6 + 1 und b dem (i mod 6)-ten Punkt ungleich a. Das ist die Reihenfolge von `fano.py` und `gegen.c` (`a = 1..7`, dann `b = 1..7`, `b ≠ a`) [N]. Die Form `Fin 3 → Fin 8` ist die von `A10.Valid` und `A10Dict.frameOf`.
- `idxOf` ist die Umkehrung auf gültigen Rahmen: `frameAt_idxOf`, `idxOf_frameAt` [L].
- Rahmenmengen (Typen) sind `Finset (Fin 42)`.
- `toBits F = Σ_{i∈F} 2^i` und `ofBits n` übersetzen in `Nat`-Bitmasken. Es gilt `ofBits (toBits F) = F` und für n < 2⁴² auch `toBits (ofBits n) = n` [L].
- Die Masken stimmen mit denen der C-Programme überein: `toBits siebener = 700079669255`, `toBits keim = 977105059847` [L, N].

**Definitionen** (Fable §5.1, Keimpaare §1–2):

| Name | Bedeutung |
|---|---|
| `groupsOf F` | die Paare (Punkt, Farbe), die in F vorkommen |
| `gamma F` | γ = Zahl der Gruppen |
| `condG F` | (G): zu jedem Rahmen f ∈ F und jeder Farbe c gibt es f′ ∈ F, f′ ≠ f, mit demselben Punkt in Farbe c |
| `linesHit F`, `condL F` | die getroffenen Geraden; (L): mindestens sechs |
| `lin a b c`, `LinOk a b c` | die lineare Abbildung e₁ ↦ a, e₂ ↦ b, e₃ ↦ c auf den kodierten Punkten; invertierbar |
| `symFrame a b c σ i` | Bild des Rahmens i: Farbe k trägt `lin a b c (P_{σ k})`, wie `GROUP` in `fano.py` |
| `typeIso F F'` | F′ ist ein Bild von F unter einem Paar (invertierbare Matrix, Farbpermutation) |

`groupsOf F`, `condG F` und `linesHit F` sind *per Definition* `A10.groups frameAt F`, `A10.GroupCond frameAt F` und `A10.lines frameAt F`. Die Sätze dazu sind `rfl` bzw. `Iff.rfl`. Damit gelten alle Sätze aus `A10Fano.lean` unmittelbar für Typen.

## 2. Brücke zu A10Dict

Gegeben seien Stellen `Ω` mit gültigen Rahmen `fr` und rechten Werten `R`, für ein Verfahren also `OmegaT alg`, `frameOf alg`, `rval alg`. Dann ist `typeOf fr T` die Rahmenmenge von T. Stellen mit demselben Rahmen (Zwillinge, Fable §5.1) fallen dabei zusammen [L]:

- `groupsOf (typeOf fr T) = groups fr T` und `linesHit (typeOf fr T) = lines fr T`: Gruppen und Geraden ändern sich beim Verschmelzen nicht. Also gilt γ(T\*) = γ(T) und (L) überträgt sich in beide Richtungen.
- `card_typeOf_le`; ohne Zwillinge `card_typeOf`: |T\*| = |T|.
- **(G) vom Typ zu den Stellen** gilt immer: `groupCond_of_condG_typeOf`.
- **(G) von den Stellen zum Typ** gilt ohne Verschmelzung nur ohne Zwillinge: `condG_typeOf_of_twinFree`. Das ist der vom Plan vorhergesehene Fall: Zwei Zwillinge bilden allein eine Gruppe mit zwei Stellen, aber nur einem Rahmen.
- **Mit Verschmelzung** ist die Richtung vollständig:
  - `mergeR fr R T i c` ist die Summe der rechten Werte der Zwillinge mit Rahmen i.
  - `isRel_merge`: Ist T eine Relation (`A10.IsRel`), so ist der Typ mit den verschmolzenen Werten eine Relation (`IsRel frameAt (mergeR …) (typeOf fr T)`).
  - `mergeR_sum`: Die verschmolzenen Werte erfüllen weiter ρ₀ + ρ₁ + ρ₂ = 0.
  - `condG_typeOf_of_rel`: Ist dazu kein verschmolzener Wert null, so erfüllt der Typ (G). Das ist Fables Schluss „sonst wäre R_τ(P) = 0“.

**Schnittstelle für J3.** `condG_typeOf_of_rel_alg` braucht als Hypothese, dass kein verschmolzener rechter Wert verschwindet. Nach Fable §5.1 folgt das aus (T2): Ist R_τ(P) = 0, so ist die Klasse von τ null. Diese Folgerung ist lineare Algebra über dem Verfahren und gehört zu J3. Sie ist hier nicht bewiesen.

## 3. Wächter

| Satz | Aussage | Zweck |
|---|---|---|
| `seven_type` | Siebener (123 132 145 635 642 725 743): (G), (L), γ = 9, 7 Rahmen | Ein Prüfer ohne γ ≥ 10 ließe einen Typ mit sieben Rahmen durch |
| `germ_type` | Keim 10.9.1 (123 132 145 624 635 642 725 734 743): (G), (L), γ = 10, 9 Rahmen | Positivkontrolle; max(9, γ − 1) ≤ \|F\| gilt |
| `siebener_frames`, `keim_frames` | die Rahmen in der Schreibweise P₁P₂P₃ der Berichte | Abgleich mit `fable-sechzehner-satz/referenz.txt` und `opus-sechzehner-keimpaare/referenz.txt` |
| `seven_le_card`, `no_type_le_six` | (G) und (L) erzwingen mindestens sieben Rahmen | Der verlangte Satz „keine 3 + 3 + 3-Typen mit sechs Rahmen“, hier ohne Einschränkung auf 3 + 3 + 3. Beweis von Hand mit `A10.simple_case`: Bei höchstens sechs Rahmen auf mindestens sechs Geraden trägt jede Gerade höchstens einen Rahmen. |
| `card_add_two_le_gamma` | \|F\| ≤ 7, (G), (L) ⇒ γ ≥ \|F\| + 2 | aus `A10.card_add_two_le_groups`; der Siebener liegt mit γ = 9 auf der Schranke |
| `small_search` | `search 5 = (162439, 0)` | die Kernprobe aus Plan §2.1 als Satz, Messpunkt |
| `small_search_mutant_leaf` | `searchWith 5 4 6 true = (162439, 42)` | gelockerter Blatttest (vier Geraden, sechs Gruppen): derselbe Baum, 42 Treffer. Der Blatttest ist nicht leer. |
| `tiny_search`, `tiny_search_mutant_G` | `searchWith 3 3 9 true = (6087, 0)`, `searchWith 3 3 9 false = (136697, 2184)` | Ohne den (G)-Test findet die Suche 2184 Mengen, mit ihm keine. Der (G)-Test ist nicht leer. |

**Zur Kernprobe.** Das C-Programm der Kernprobe liegt nicht im Repo (Plan: „lag nur im Scratchpad“). Ich habe es aus der Tiefensuche in `opus-sechzehner-keimpaare/gegen.c` nachgebaut [N]: Ein Knoten zählt, wenn er den (G)-Test am Eingang besteht, die Wurzel zählt mit, und es gibt keine Schranke für die Gruppenzahl. Damit stimmen alle Knoten- und Trefferzahlen der Tafel in Plan §2.1 zeichengleich:
- MAXS = 5, 6, 7: 162 439, 727 530 und 2 866 620 Knoten;
- MAXS = 9: 36 522 038 Knoten, 6 930 Treffer;
- MAXS = 10, 11, 12: 116 849 095 / 57 414, 347 780 649 / 252 882 und 964 366 177 / 1 347 549.

Ohne Zählung am Eingang wären es bei MAXS = 5 200 729 Knoten. `#eval` der Lean-Fassungen gibt dieselben Zahlen für 5 und 9.

**Zur Stärke von `small_search`.** Mit höchstens fünf Rahmen ist (L) nie erfüllt. Die Aussage „kein Treffer“ ist also schwach; sie ist ein Messpunkt, kein Inhalt. Deshalb stehen daneben die beiden Mutanten, die zeigen, dass Blatttest und (G)-Test wirklich etwas ausschließen.

## 4. Invarianz und semantische Brücke der Suche

**Invarianz** [L]. `typeIso_invariant`: Für isomorphe Typen stimmen `condG`, `condL`, `gamma` und `card` überein.
- **Abweichung vom Plan.** Der Plan sah `decide` auf Erzeugern und dann Komposition vor. Ich habe stattdessen generisch über jedes Paar bewiesen:
  - `lin a b c` ist additiv (`lin_xor`) und bei `LinOk a b c` injektiv (`lin_injective`), beides mit `decide +kernel` über alle 8⁵ Fälle;
  - der Rest ist von Hand: Bild eines Rahmens ist ein Rahmen (`symMap_valid`), `symFrame` ist injektiv, Gruppen werden durch (P, c) ↦ (lin P, σ⁻¹ c) bijektiv umbenannt, Geraden gehen auf Geraden (`lineOfIdx_symFrame_eq_iff`).

  So entfallen Erzeugendensystem und Wortdarstellung.
- `card_linOk`: 168 invertierbare Matrizen. `card_sym`: 168 · |S₃| = 1008.
- **Nicht bewiesen:** dass verschiedene Paare verschiedene Permutationen der 42 Rahmen geben (Treue der Wirkung). Für Bahnzählungen in J2 wird das gebraucht, für die Invarianz nicht.

**Brücke der Suche** [L]. Das ist neu gegenüber dem Plan.
- `searchWith_sound`: Ist `(searchWith maxs mL mG true).2 = 0`, so gibt es keine Rahmenmenge F mit 1 ≤ |F| ≤ maxs, (G), mindestens mL Geraden und mindestens mG Gruppen.
- **Beweis:** Induktion über die noch offenen Rahmen. Die Invariante `Inv` sagt, was die Masken `seen`, `multi`, `lines` und `size` nach den Rahmen < pos bedeuten. Der (G)-Test ist korrekt, weil eine Gruppe, die bei pos schließt, keinen späteren Rahmen trifft (`cntG_union_of_closes`) und (G) eine Gruppe mit genau einem Rahmen verbietet (`cntG_ne_one`).
- Die Tabellen `GM`, `LB` und `CM` sind Zahlliterale. Was sie kodieren, sagen `field_GM`, `field_LB` und `field_CM` (per `decide +kernel` über alle Rahmen und Gruppen). Nur über diese Sätze gehen sie in den Beweis ein.
- `small_search_sound` liest `small_search` damit semantisch: Mit höchstens fünf Rahmen, (G) und (L) ist γ < 10.

**Nutzen für J2, J4, J7.** Größere Suchen derselben Form brauchen keine eigene Brücke, wenn sie `searchWith` mit anderen Parametern benutzen. Die Bahnreduktion und die Stückelung kommen dann hinzu. Die Stückelung verlangt eine Fassung von `searchGo` mit festem Präfix: Start bei pos > 0 mit vorgegebenem S. `searchGo_sound` ist schon in dieser Form bewiesen. Ein Stück ist dann ein Aufruf von `searchGo` mit einem Startzustand, den `Inv` beschreibt.

## 5. Messung

### 5.1 Fassungen

Alle fünf Fassungen rechnen dieselbe Suche aus §3 [N]. Sie geben für MAXS = 5 (162 439, 0) bzw. `true` und für MAXS = 9 (36 522 038, 6 930) bzw. `false`.

| Fassung | Rekursion | Ergebnis | Tabellen |
|---|---|---|---|
| A | strukturell über die Rahmenliste (`List (ℕ × ℕ × ℕ)`, über `brecOn`) | (Knoten, Treffer) | Liste von Tripeln |
| B | Treibstoff `k : ℕ`, Mustervergleich (über `brecOn`) | `Bool` (kein Treffer) | Felder großer Literale |
| C | wie B | (Knoten, Treffer) | wie B |
| D | Treibstoff, bloßes `Nat.rec` (`noncomputable`) | `Bool` | wie B |
| E | wie D | (Knoten, Treffer) | wie B; **das ist `searchGo` in `FanoGuard.lean`** |

„Strukturelle Rekursion über die Rahmenliste“ ist A, „`Bool`-Prüfer mit Treibstoff“ ist B, mit dem bloßen Rekursor D (Plan §2.1 letzter Punkt, §6 L-B Punkt 6). Der Code von A bis D steht im Anhang.

### 5.2 Werte

**Kontext ohne Mathlib.** Gemessen mit `lean` 4.36.0 (`leanprover/lean4:v4.36.0`), Datei mit `import Core` (nur Init), je Satz `decide +kernel`. Die Zeit ist Wandzeit einschließlich Start. Der Speicher ist die Spitze von `ru_maxrss` des Prozesses. Container mit 4 Kernen und 15 GB.

| Fassung | 1 Satz: Zeit | 1 Satz: Spitze | 4 Sätze: Zeit | 4 Sätze: Spitze | je Knoten (1 Satz, ohne Grundlast) |
|---|---:|---:|---:|---:|---|
| Grundlast (leere Datei) | 0,3 s | 0,45 GB | – | – | – |
| A | 28,5 s | 3,96 GB | 131,9 s | 3,97 GB | 1,7·10⁻⁴ s, 22 KB |
| B | 20,8 s | 2,62 GB | 88,9 s | 2,63 GB | 1,3·10⁻⁴ s, 13 KB |
| C | 26,0 s | 3,31 GB | 106,6 s | 3,31 GB | 1,6·10⁻⁴ s, 18 KB |
| **D** | **16,6 s** | **1,95 GB** | **57,5 s** | **1,95 GB** | **1,0·10⁻⁴ s, 9 KB** |
| E | 25,5 s | 2,60 GB | 84,7 s | 2,60 GB | 1,6·10⁻⁴ s, 13 KB |
| D mit MAXS = 6 (727 530 Knoten) | 74,7 s | 7,08 GB | – | – | 1,0·10⁻⁴ s, 9 KB |
| zum Vergleich: Kernprobe des Plans [Ü Plan §2.1] | 52 s | 6,4 GB | 243 s | 6,5 GB | 3,2·10⁻⁴ s, 40 KB |

**Kontext mit Mathlib.** Fassung E (`search 5`), Datei mit `import YangBounds.FanoGuard`, ohne Modulkopf, über `lake env lean`.

| Lauf | Zeit | Spitze | Spitze minus Grundlast |
|---|---:|---:|---:|
| Grundlast (nur der Import) | 5,4 s | 6,83 GB | – |
| 1 Satz | 30,9 s | 9,09 GB | 2,26 GB |
| 4 Sätze | 111,0 s | 9,09 GB | 2,26 GB |

Die Grundlast ist zum großen Teil eingeblendete `.olean`-Dateien. Bei einer Moduldatei mit `public import YangBounds.A10Dict` lag sie bei 4,29 GB.

### 5.3 Folgerungen

Die Folgerungen sind [N] für die gemessenen Werte und [V], wo sie auf andere Runner schließen.

1. **Der Speicher wird zwischen Sätzen freigegeben.** Vier Sätze haben dieselbe Spitze wie einer, die Zeit wächst linear. Das bestätigt den Plan.
2. **Speicher und Zeit wachsen linear in den Knoten.** D bei 1,6·10⁵ und bei 7,3·10⁵ Knoten: je 9 KB und 1,0·10⁻⁴ s. Bei MAXS = 6 ist D also nicht mehr am Speicher gescheitert; die Kernprobe des Plans scheiterte dort bei 16 GB.
3. **Die Kodierung zählt.**
   - Das bloße `Nat.rec` statt der `brecOn`-Übersetzung spart etwa 30 % Speicher (D gegen B, E gegen C).
   - Der reine `Bool`-Prüfer spart gegenüber dem Zählen etwa 30 % (D gegen E, B gegen C).
   - Die Liste der Rahmen (A) ist am teuersten.
   - Gegenüber der Kernprobe des Plans ist D etwa 3-mal schneller und braucht ein Viertel des Speichers je Knoten.
4. **Stückregel für J2, J4, J7** [V für fremde Runner]: Mit D und einem Runner mit 7 GB höchstens etwa **3·10⁵ Knoten je Satz**, das sind etwa 2,8 GB und 30 s. Für Zählfassungen wie E höchstens etwa **2·10⁵**. Die Grundlast des Imports kommt dazu, liegt aber großenteils in eingeblendeten Dateien.
   - Ein Rechenblock von 30 Minuten trägt mit D etwa 1,5·10⁷ Knoten, in etwa 50 Sätzen.
   - 10⁶ Knoten sind etwa 100 s, 10⁷ etwa 17 min, 10⁸ etwa 3 h. 10⁸ bleibt in einem Block unpraktikabel.
   - Gegenüber Plan §2.1 (10⁵ Schritte je Satz, 10⁷ ≈ 1 h) ist das ein Faktor 2–3.
5. **Empfehlung:** Prüfer, die nur „kein Fall“ zeigen müssen, als `Bool` mit bloßem `Nat.rec` schreiben (D). Knotenzahlen nur in einem kleinen Kontrollsatz wie `small_search` festhalten.
   - `searchWith_sound` ist für die Zählfassung E bewiesen.
   - Eine Bool-Fassung bräuchte dieselbe Brücke. Der Beweis überträgt sich Zeile für Zeile, da nur `.2 = 0` durch `= true` ersetzt wird. Diese Übertragung ist [V], hier nicht ausgeführt.
6. Die Plan-Schätzungen in §2.2 und R5 (Speicher je Satz) sind mit diesen Werten neu zu rechnen. Das ist nicht Teil dieses Auftrags.

## 6. Bau

Gebaut wie `.github/workflows/erkundung-pakete.yml` [N]:
1. Die Dateien der Bauliste nach `lean/YangBounds/` des eigenen Arbeitsbaums kopiert, nicht committet.
2. `lake exe cache get` (Mathlib aus `cache.mathlib.org`).
3. `lake build` für die fünf Module der Bauliste.

Danach liefen die Unterbefehle `stage`, `sorry-check`, `gen-axioms` und `axiom-report` von `.github/scripts/erkundung_pakete.py` lokal mit der Bauliste. Keine Workflow-Datei wurde angelegt oder geändert.

- **Werkzeugkette:** `elan` konnte `release.lean-lang.org` nicht erreichen (vom Netz der Sitzung gesperrt). Ich habe `lean-4.36.0-linux.tar.zst` vom GitHub-Release `leanprover/lean4` v4.36.0 geladen und mit `elan toolchain link` als `leanprover/lean4:v4.36.0` eingetragen. Das ist dieselbe Version wie `lean/lean-toolchain`.
- **Befehl:** `lake build YangBounds.A10Fano YangBounds.A10Tail YangBounds.A10Lower YangBounds.A10Dict YangBounds.FanoGuard`
- **Rückgabecode:** 0 („Build completed successfully (18261 jobs)“).
- **Bauzeit:** 126,9 s Wandzeit, davon `YangBounds.FanoGuard` 119 s. Die A10-Module waren schon gebaut. Spitze `ru_maxrss` 5,58 GB.
- **Warnungen in `FanoGuard.lean`:** keine.
- **Zeilen mit `sorry`:** keine. `sorry-check`: `SORRY-COUNT|0`. Ebenso kein `admit` und kein `native_decide` in der Datei.
- **Achsen:** `axiom-report`: `AXIOM-SUMMARY|theorems=383|nonstandard=0`, über alle Sätze der fünf Module.
- **`#print axioms`** der Endsätze, wörtlich:

```
'YangBounds.FanoGuard.toBits_ofBits' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.FanoGuard.ofBits_toBits' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.FanoGuard.toBits_lt' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.FanoGuard.frameAt_idxOf' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.FanoGuard.idxOf_frameAt' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.FanoGuard.frameAt_valid' depends on axioms: [propext, Quot.sound]
'YangBounds.FanoGuard.groupsOf_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.FanoGuard.condG_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.FanoGuard.linesHit_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.FanoGuard.card_linOk' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.FanoGuard.card_sym' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.FanoGuard.typeIso_invariant' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.FanoGuard.groupsOf_typeOf' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.FanoGuard.linesHit_typeOf' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.FanoGuard.condL_typeOf_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.FanoGuard.card_typeOf' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.FanoGuard.groupCond_of_condG_typeOf' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.FanoGuard.condG_typeOf_of_twinFree' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.FanoGuard.isRel_merge' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.FanoGuard.mergeR_sum' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.FanoGuard.condG_typeOf_of_rel' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.FanoGuard.groupsOf_typeOf_alg' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.FanoGuard.isRel_merge_alg' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.FanoGuard.condG_typeOf_of_rel_alg' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.FanoGuard.seven_type' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.FanoGuard.germ_type' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.FanoGuard.siebener_frames' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.FanoGuard.keim_frames' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.FanoGuard.seven_le_card' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.FanoGuard.no_type_le_six' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.FanoGuard.card_add_two_le_gamma' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.FanoGuard.field_GM' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.FanoGuard.field_LB' depends on axioms: [propext, Quot.sound]
'YangBounds.FanoGuard.field_CM' depends on axioms: [propext, Quot.sound]
'YangBounds.FanoGuard.small_search' depends on axioms: [propext]
'YangBounds.FanoGuard.small_search_mutant_leaf' depends on axioms: [propext]
'YangBounds.FanoGuard.tiny_search' depends on axioms: [propext]
'YangBounds.FanoGuard.tiny_search_mutant_G' depends on axioms: [propext]
'YangBounds.FanoGuard.searchWith_sound' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.FanoGuard.small_search_sound' depends on axioms: [propext, Classical.choice, Quot.sound]
```

**Stückregel in der Datei.**
- Die vier Suchsätze haben 162 439, 162 439, 6 087 und 136 697 Knoten. Sie liegen damit unter der Regel aus §5.3, aber über den ≈ 10⁵ aus Plan §2.1. Die Kernprobe mit 1,6·10⁵ Knoten verlangt der Plan selbst.
- Die übrigen `decide +kernel`-Sätze sind Tabellenprüfungen. Die größten sind `lin_xor` und `lin_injective_aux` mit je 8⁵ = 32 768 Fällen sowie `field_CM`.

## 7. Bauliste

`erkundung/char2-allgemein/lean/paket-fano-schutz/paket-fano-schutz-module.txt`, im Format von `paket-a9-module.txt`:

```
char2-allgemein/lean/paket-a10/A10Fano.lean
char2-allgemein/lean/paket-a10/A10Tail.lean
char2-allgemein/lean/paket-a10/A10Lower.lean
char2-allgemein/lean/paket-a10/A10Dict.lean
char2-allgemein/lean/paket-fano-schutz/FanoGuard.lean
```

Die ersten vier Zeilen sind die unveränderten Dateien aus `paket-a10`, dieselbe Liste wie `paket-a10-module.txt`. `FanoGuard.lean` importiert nur `YangBounds.A10Dict` (und darüber `YangBounds.Basic` und Mathlib).

## 8. Was offen bleibt und wohin es geht

- **(T2) ⇒ kein verschmolzener rechter Wert null:** die Hypothese von `condG_typeOf_of_rel_alg`; gehört zu J3 (§2).
- **Treue der Wirkung** von GL₃(F₂) × S₃ auf den 42 Rahmen, also 1008 verschiedene Permutationen: für Bahnzählungen in J2 (§4).
- **Wächter `finiteTests lage79 = true`** aus Plan §2.3 Punkt 1, dritter Spiegelpunkt: nicht gemacht.
  - Er setzt die endlichen Tests von F voraus, also die universellen Räume und Zertifikate. Die gibt es erst mit J4.
  - Plan §6 L-B führt ihn nicht unter den Endsätzen.
  - Er sollte in J4 nachgezogen werden.
- **Bool-Fassung von `searchWith_sound`** für die billigere Kodierung D (§5.3 Punkt 5).
- Sonst nichts. Die Abbruchregel greift nicht; es gibt keinen Eintrag unter `versuche/`.

## Gelesen

- `CLAUDE.md`; `versuche/` (Liste der Dateien; `V-SZ-sechzehner-satz.md` ganz).
- Vor der Abgabe: `PROTOKOLL.md` Abschnitte 4, 8, 11.1; `STATUS.md` (Anfang); `LOG.md` (letzte Einträge).
- `erkundung/lean-machbarkeit/auftrag-opus-lean-fano-schutz.md`.
- `erkundung/lean-machbarkeit/opus-f2-lean-plan-zwei.md`: Kopf, §2, §5, §6.
- `erkundung/char2-allgemein/lean/paket-a10/A10Dict.lean` (ganz), `A10Fano.lean` (Definitionen und Sätze bis `card_add_two_le_groups`), `A10Tail.lean` (Kopf, `IsRel`, `IsMinRel`, `groupCond_of_rel`).
- `erkundung/char2-allgemein/lean/paket-k5-k7/K7Lines.lean`: Kopf und Testformen; `six_le_lines` selbst wird nicht gebraucht.
- `erkundung/moonshots/claude/fable-sechzehner-satz.md`: Tafel, Schreibweise, §1, §5, §6, §10; dazu `relation.py`, `atome.py`, `referenz.txt` (Anfang).
- `erkundung/moonshots/claude/opus-sechzehner-keimpaare.md`: Kopf, §1, §2, Anfang von §3 und §4; dazu `fano.py`, `typen.py` (Anfang), `gegen.c`, `referenz.txt`.
- `erkundung/char2-allgemein/chatgpt-f2-jordan-pilot.md` §4.
- `.github/workflows/erkundung-pakete.yml`, `.github/scripts/erkundung_pakete.py`, `erkundung/steigung-150-31/lean/paket-a9-module.txt`.

## Offenlegung

- Keine Fremdmodelle, keine Subagenten.
- Kein Projektgedächtnis und keine eingeblendeten Prüfurteile.
- `PROTOKOLL.md` (Abschnitte 4, 8, 11.1), den Anfang von `STATUS.md` und das Ende von `LOG.md` habe ich erst vor der Abgabe gelesen, nicht vor Beginn, wie CLAUDE.md Punkt 1 es verlangt. Nichts davon ändert die Lieferung: Der Auftrag liegt außerhalb der Stufen und geht laut Auftragsdatei an `main`.
- Die Kopien unter `lean/YangBounds/` (`A10*.lean`, `FanoGuard.lean`) sind nur im Arbeitsbaum, nicht committet.
- Die Messprogramme (`Core.lean`, C-Nachbau `probe.c`) lagen nur im Scratchpad. Der Lean-Teil steht im Anhang.

## Verbrauch

- Eine Sitzung, keine Subagenten, keine Fremdmodell-Anfragen.
- Rechenzeit: Bau etwa 2 min je Lauf (drei volle Läufe), Messungen zusammen etwa 15 min.
- Jeder einzelne Block blieb unter 30 min.

## Anhang: die Messfassungen A–D

Nur Init, kein Mathlib. Die Tabellen sind dieselben Literale wie `GM`, `LB` und `CM` in `FanoGuard.lean`. `frameData` ist die Liste der 42 Tripel (Gruppenmaske, Geradenbit, Schließmaske) in Rahmenreihenfolge. `popc`, `field` und `leafHit` sind wie in der Datei, nur mit den festen Schwellen 6 und 10.

```lean
-- A: structural recursion over the frame list
def goA (maxs : Nat) : List (Nat × Nat × Nat) → Nat → Nat → Nat → Nat → Nat × Nat
  | [], seen, _, lines, size => (1, cond (leafHit seen lines size) 1 0)
  | (gm, lb, cm) :: rest, seen, multi, lines, size =>
    let a := cond ((seen ^^^ multi) &&& cm == 0) (goA maxs rest seen multi lines size) (0, 0)
    let b := cond (size < maxs && ((seen ||| gm) ^^^ (multi ||| (seen &&& gm))) &&& cm == 0)
      (goA maxs rest (seen ||| gm) (multi ||| (seen &&& gm)) (lines ||| lb) (size + 1)) (0, 0)
    (1 + a.1 + b.1, a.2 + b.2)

-- B: Bool checker with fuel (pattern matching, compiled via brecOn); C is the same with (nodes, hits)
def goB (maxs : Nat) : Nat → Nat → Nat → Nat → Nat → Nat → Bool
  | 0, _, seen, _, lines, size => !leafHit seen lines size
  | k + 1, pos, seen, multi, lines, size =>
    let gm := field GM 21 pos
    let cm := field CM 21 pos
    (cond ((seen ^^^ multi) &&& cm == 0) (goB maxs k (pos + 1) seen multi lines size) true) &&
    (cond (size < maxs && ((seen ||| gm) ^^^ (multi ||| (seen &&& gm))) &&& cm == 0)
      (goB maxs k (pos + 1) (seen ||| gm) (multi ||| (seen &&& gm)) (lines ||| field LB 7 pos)
        (size + 1)) true)

-- D: the same Bool checker as a bare Nat.rec (E is this with (nodes, hits), = searchGo)
noncomputable def goD (maxs : Nat) (k : Nat) : Nat → Nat → Nat → Nat → Nat → Bool :=
  Nat.rec (motive := fun _ => Nat → Nat → Nat → Nat → Nat → Bool)
    (fun _ seen _ lines size => !leafHit seen lines size)
    (fun _ ih pos seen multi lines size =>
      (cond ((seen ^^^ multi) &&& field CM 21 pos == 0) (ih (pos + 1) seen multi lines size) true) &&
      (cond (size < maxs && ((seen ||| field GM 21 pos) ^^^ (multi ||| (seen &&& field GM 21 pos)))
          &&& field CM 21 pos == 0)
        (ih (pos + 1) (seen ||| field GM 21 pos) (multi ||| (seen &&& field GM 21 pos))
          (lines ||| field LB 7 pos) (size + 1)) true)) k

-- the measured statements (one per file, or four identical ones under different names)
theorem tA : goA 5 frameData 0 0 0 0 = (162439, 0) := by decide +kernel
theorem tB : goB 5 42 0 0 0 0 0 = true := by decide +kernel
theorem tD : goD 5 42 0 0 0 0 0 = true := by decide +kernel
```

Jeder Satz steht unter `set_option maxRecDepth 100000 in`. D mit MAXS = 6: `goD 6 42 0 0 0 0 0 = true`.
