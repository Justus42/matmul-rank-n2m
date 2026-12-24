Außerhalb der Stufen, ungeprüft, kein Status.

# Arithmetisches Modul mit Register (L-C, Paket J1′)

- **Auftrag:** `erkundung/lean-machbarkeit/auftrag-opus-lean-f2-arith.md` (opus-lean-f2-arith), ausgeführt ist Auftrag L-C aus `erkundung/lean-machbarkeit/opus-f2-lean-plan-zwei.md` §6.
- **Autor:** Claude Code (Opus), eine Sitzung, keine Subagenten, keine Fremdmodelle.
- **Lesestand:** `main` bei `d6afdc0c1d3b8e6bb9f578d96d7766039aec7fee`. Das ist der erste Commit auf `main`, der die Auftragsdatei enthält. Beim Start stand `main` auf dem Merge `b8fa516bf250e8933965e0d5c71e153eaccd5e67` (#2049), der diesen Commit enthält.
- **Lieferung:** dieser Ordner mit
  - `F2DefectArith.lean`, der Lean-Datei;
  - `bericht.md`, diesem Bericht;
  - `paket-f2-arith-module.txt`, der Bauliste.
- **Bestehende Dateien:** nicht geändert. Die Lean-Datei importiert nur Mathlib.

## Kurz

1. **Alle Endsätze aus §6 L-C stehen in Lean, ohne `sorry`, `admit` und `native_decide`.** `#print axioms` zeigt nur propext, Classical.choice und Quot.sound (§4).
2. **Das Register stimmt bei m = 13, 14 und 15 mit der Tafel P3 aus `opus-sechzehner-schlupf.md` §6 überein:** ein, ein und fünf Profile, mit denselben Werten für b (§2.2). Damit greift die Abbruchregel aus L-C nicht.
3. **Befund bei m = 15** (§2.1): Die Defektarithmetik allein, also `colour_ok` und Σ r_c ≤ 2m − 1, lässt dort das Profil (13,10,2)(8,8)(8,8) mit **e_c = 2** zu. Schlupf schließt e_c ≥ 2 mit P1 aus (r_c − w_c ≥ 4, gerechnet über 417 199 Teilräume). In dieser Datei schließt erst die Singleton-Schranke es aus (δ_c = 1 < 3). Bis m = 15 braucht das Ergebnis P3 also P1 nicht; `three_mul_add_le` (`M11Defect.lean`) und Singleton reichen. Bei m ≤ 14 ist e_tot ≤ 1 schon Folge der Defektarithmetik.
4. **Die Angaben aus Plan §1.2 sind bestätigt:**
   - m = 11 nur (9,7,1)(6,6)(6,6);
   - m = 12 nichts;
   - m = 13 genau (10,8,1)(7,7)(7,7), (10,8,1)(8,8)(7,7) und (11,9,1)(7,7)(7,7);
   - nach Singleton bei m = 13 nur (10,8,1)(8,8)(7,7) mit b = 1.
5. **Mutanten** stehen als Sätze in der Datei (§3). Die geforderten zwei sind dabei, dazu drei weitere.

## 1. Endsätze

Namensraum `F2DefectArith`. Alle Aussagen sind reine Arithmetik über ℕ, in keinem Satz kommt ein Verfahren vor. Eine Farbe c trägt das Tripel (r_c, w_c, e_c). Dazu kommen b = dim Λ und l = dim X − dim X′, wie in Schlupf §6.

| Nr. in §6 | Lean-Name | Aussage |
|---|---|---|
| 1 | `colour_ok m r w e` | `m + 1 + r ≤ 3 * w ∧ 3 * e + 2 * w ≤ 2 * r` (Definition, entscheidbar) |
| 2 | `defect_register` | aus 11 ≤ m ≤ 15, `colour_ok` je Farbe, `hs : r 0 + r 1 + r 2 ≤ 2 * m - 1` und `he : 1 ≤ e 0 + e 1 + e 2` folgt: Es gibt paarweise verschiedene i, j, k mit `[triple i, triple j, triple k] ∈ defectList m` |
| 3 | `defect_arith_twelve` | aus `13 + r c ≤ 3 * w c`, `3 * e c + 2 * w c ≤ 2 * r c` und `Σ r ≤ 23` folgt `∀ c, e c = 0` |
| 3 | `e_tot_le_one_thirteen` | dieselbe Form mit 14 und 25; Folgerung `e 0 + e 1 + e 2 ≤ 1` |
| 4 | `singleton_register` | zusätzlich zu 2: `hb_up : ∀ c, b + 2 ≤ m + 1 - r c - e c`, `hb_low : 2 * m + 1 ≤ b + Σ r + Σ e`, `hb : 1 ≤ b`. Folgerung: Es gibt i, j, k mit `([triple i, triple j, triple k], b) ∈ p3List m` |
| 4 | `singleton_register_l` | dasselbe mit l: `hs : Σ r + 3 * l ≤ 2 * m - 1`, `hb_low : 2 * m + 1 ≤ b + l + Σ r + Σ e`. Folgerung: **l = 0** und Liste wie oben |
| 5 | `mutant_*` | siehe §3 |

Dazu kommen diese Sätze:

- **Generisch über m:**
  - `colour_lower`: 2m + 2 + 9e ≤ 4r je Farbe;
  - `colour_w_e_le`: w ≤ r und e ≤ r;
  - `colour_r_lower`, `colour_r_upper`: (m+2)/2 ≤ r_c ≤ 2m − 1 − 2·((m+2)/2);
  - `etot_bound`: 9·Σe + 10 ≤ 2m;
  - `mem_opts`, `defect_register_of_check`, `singleton_register_of_check`: die Zurückführung auf die endlichen Prüfungen.
- **Exaktheit:**
  - `defectList_exact`: Jeder Eintrag von `defectList m` erfüllt alle Voraussetzungen von `defect_register`.
  - `p3List_exact`: Jeder Eintrag von `p3List m` erfüllt alle Voraussetzungen von `singleton_register` mit l = 0 und liegt in `defectList m`.
  - Beides gilt für m = 11, …, 15. Damit sind die Listen exakt: kein Eintrag zu viel, keiner zu wenig.
- **Zählung:** `p3_profile_count` gibt 0, 0, 1, 1 und 5 verschiedene Profile für m = 11, …, 15.
- **Folgerungen:**
  - `defect_twelve_via_register`: e_tot = 0 bei m = 12, über das Register; das ist eine Gegenprobe zu `defect_arith_twelve`.
  - `singleton_eleven`: Bei m = 11 ist das Singleton-Register leer. Das ist Fables Argument gegen den Ausnahmefall.
  - `singleton_thirteen`: Bei m = 13 gilt b = 1, und die drei Farben tragen (10,8,1), (8,8,0) und (7,7,0).
  - `fifteen_two_defects`: Das Profil mit e_c = 2 bei m = 15 erfüllt die Defektarithmetik und hat δ_c = 1.

**Abweichungen von den Signaturen in §6 L-C** (gewollt, hier offengelegt):

- „bis auf Farbvertauschung“ ist als `∃ i j k : Fin 3, i ≠ j ∧ i ≠ k ∧ j ≠ k ∧ [triple r w e i, triple r w e j, triple r w e k] ∈ defectList m` formuliert, nicht als `(r, w, e) ∈ defectList m`. Die Liste enthält je Profil eine Normalform: Defektfarbe zuerst, dann fallend nach r, dann nach w. So gibt der Satz die Farbe mit Defekt (i) unmittelbar heraus.
- `defect_arith_twelve` und `e_tot_le_one_thirteen` haben die Form von `defect_arith` (`M11Rest.lean`: `hA`, `hD`, `hC`), nicht die Form mit `colour_ok`. So liefern sie `card_add_finrank_S_le` und `three_mul_add_le` unmittelbar. `colour_ok_iff` (per `Iff.rfl`) verbindet beide Formen. **Für L-D:** Wer `defect_arith_twelve` selbst beweist, sollte diese Signatur prüfen:
  `(r w e : Fin 3 → ℕ) (hA : ∀ c, 13 + r c ≤ 3 * w c) (hD : ∀ c, 3 * e c + 2 * w c ≤ 2 * r c) (hC : r 0 + r 1 + r 2 ≤ 23) : ∀ c, e c = 0`.
- Die „…“ in der Signatur von `singleton_register` sind `hc`, `hs` und `he` aus `defect_register`.

## 2. Register

### 2.1 Defektregister (`defectList`)

Voraussetzungen: `colour_ok` je Farbe, Σ r_c ≤ 2m − 1, e_tot ≥ 1.

| m | Profile (Defektfarbe zuerst) |
|---|---|
| 11 | (9,7,1)(6,6)(6,6) |
| 12 | keines |
| 13 | (11,9,1)(7,7)(7,7); (10,8,1)(8,8)(7,7); (10,8,1)(7,7)(7,7) |
| 14 | (11,9,1)(8,8)(8,8) |
| 15 | (13,11,1)(8,8)(8,8); **(13,10,2)(8,8)(8,8)**; (13,10,1)(8,8)(8,8); (12,10,1)(9,9)(8,8); (12,10,1)(8,8)(8,8); (11,9,1)(10,10)(8,8); (11,9,1)(10,9)(8,8); (11,9,1)(9,9)(9,9); (11,9,1)(9,9)(8,8); (11,9,1)(8,8)(8,8) |

Die Listen für 14 und 15 hat der Auftrag festgelegt, wie §6 es vorsieht.

**Vergleich mit Schlupf** (nachgerechnet mit einem Python-Skript im Scratchpad, nicht Teil der Lieferung): Schlupf rechnet in `tafel.py` mit anderen Farbbedingungen. Es setzt w ≤ r, m + 1 ≤ 3w − r und r − w ≥ 2 für e = 1, r − w ≥ 4 für e ≥ 2 (P1). Vor dem Singleton-Schritt stimmen beide Listen für m = 11 bis 14 überein. Bei m = 15 hat die Liste hier einen Eintrag mehr: (13,10,2)(8,8)(8,8). Der Grund: `3e + 2w ≤ 2r` gibt bei e = 2 nur r − w ≥ 3, P1 gibt r − w ≥ 4. Bei e = 1 sind beide Bedingungen gleich stark, bei e ≥ 3 ist `colour_ok` stärker.

**Zu P2 aus Schlupf:** „e_c ≤ 1 für m ≤ 16“ braucht P1. Mit `colour_ok` allein gilt e_tot ≤ 1 nur bis m = 14. Für die 65 (m = 13) ändert das nichts.

### 2.2 Singleton-Register (`p3List`)

Voraussetzungen wie 2.1, dazu b ≥ 1, b + 2 ≤ δ_c := m + 1 − r_c − e_c für jede Farbe und 2m + 1 ≤ b + l + Σ r_c + e_tot. In `singleton_register_l` gilt Σ r_c + 3l ≤ 2m − 1.

| m | Profil | δ | b | Schlupf P3 |
|---|---|---|---|---|
| 11, 12 | keines | – | – | keines |
| 13 | (10,8,1)(8,8)(7,7) | 3, 6, 7 | 1 | gleich |
| 14 | (11,9,1)(8,8)(8,8) | 3, 7, 7 | 1 | gleich |
| 15 | (12,10,1)(9,9)(8,8) | 3, 7, 8 | 1 | gleich |
| 15 | (11,9,1)(10,10)(8,8) | 4, 6, 8 | 1, 2 | gleich |
| 15 | (11,9,1)(10,9)(8,8) | 4, 6, 8 | 1, 2 | gleich |
| 15 | (11,9,1)(9,9)(9,9) | 4, 7, 7 | 1, 2 | gleich |
| 15 | (11,9,1)(9,9)(8,8) | 4, 7, 8 | 2 | gleich |

In allen Fällen folgt l = 0, wie in Schlupf („Überall ist l = 0“). Hier ist l = 0 ein Ergebnis des Satzes, keine Voraussetzung.

**Die Voraussetzungen von P3** nach Schlupf §5–§6 und wie sie hier eingehen:

| Schlupf | hier | Anmerkung |
|---|---|---|
| Astras Zählung m + 1 ≤ 3w_c − r_c (§5) | erster Teil von `colour_ok` | gleich |
| w ≤ r (Monotonie, §5) | folgt aus `colour_ok` (`colour_w_e_le`) | – |
| e_c = 1 ⇒ r_c − w_c ≥ 2; e_c ≥ 2 ⇒ r_c − w_c ≥ 4 (Lemma P, P1) | ersetzt durch `3e_c + 2w_c ≤ 2r_c` | in Lean als `three_mul_add_le`, `M11Defect.lean`; Unterschied bei e_c = 2 siehe 2.1 |
| Σ r_c ≤ 2m − 1 − 3l (S1 für U′ = X′) | `hs` in `singleton_register_l` | in `singleton_register` mit l = 0 |
| e_tot ≥ 1 | `he` | – |
| b ≥ 1 ⇒ b ≤ δ_c − 2, δ_c = m + 1 − r_c − e_c (Singleton) | `hb`, `hb_up` | Subtraktion in ℕ; bei r_c + e_c > m + 1 ist `hb_up` falsch, wie es sein soll |
| b ≥ 2m + 1 − l − Σ r_c − e_tot (Summenkern) | `hb_low` | – |

## 3. Mutanten

| Satz | Aussage | Wozu |
|---|---|---|
| `mutant_eleven_exception` | Die Aussage „bei m = 11 folgt e = 0“ ist falsch; Zeuge ist (9,7,1)(6,6)(6,6). | Mutantenprobe nach Plan §2.3 Punkt 2: Eine zu starke Fassung würde den Ausnahmefall verlieren. Dass er im Register steht, zeigt `defectList_exact`. |
| `mutant_without_hs` | Ohne `hs` gibt es bei m = 13 das Profil (11,9,1)(8,8)(8,8) mit Σ r = 27. Es liegt nicht in `defectList 13`. | gefordert in L-C Nr. 5 |
| `mutant_without_second` | Ohne `3e + 2w ≤ 2r`, aber mit Astras Zählung, w ≤ r und Σ r ≤ 25, ist e_tot = 2 bei m = 13 möglich: (7,7,2)(7,7)(7,7). | gefordert in L-C Nr. 5 |
| `mutant_lemmaP_only` | Auch mit Lemma P (e ≥ 1 ⇒ r − w ≥ 2) statt `3e + 2w ≤ 2r` ist e_tot = 2 bei m = 13 möglich: (10,8,2)(7,7)(7,7). | zeigt, dass die Stärke von `three_mul_add_le` gebraucht wird |
| `mutant_without_singleton` | Ohne `hb_up` besteht (10,8,1)(7,7)(7,7) mit b = 2 alle übrigen Voraussetzungen bei m = 13 und liegt nicht in `p3List 13`. | Gegenprobe zum Singleton-Schritt |

**Mutationsprobe am Prüfer** (Scratchpad, nicht Teil der Lieferung): Zwei verfälschte Kopien der Datei wurden gebaut.
- In der ersten fehlte (10,8,1)(7,7)(7,7) in `defectList 13`. `checkDefect_thirteen` scheiterte mit „decide proved that the proposition … is false“.
- In der zweiten stand in `p3List 15` b = 3 statt 2. `checkSingleton_fifteen` und `p3List_exact` scheiterten.

## 4. Bau

### 4.1 Vorgehen

Wie in §6 beschrieben und wie `.github/workflows/erkundung-pakete.yml`:
1. Werkzeugkette Lean 4.36.0 (`lean-toolchain`), Mathlib nach `lake-manifest.json`.
2. `lake exe cache get` (9117 Dateien, etwa 63 s).
3. `python3 .github/scripts/erkundung_pakete.py stage` mit der Bauliste. Die Datei wurde nach `lean/YangBounds/F2DefectArith.lean` kopiert, aber nicht committet.
4. `lake build YangBounds.F2DefectArith`.
5. Die Schritte `sorry-check`, `gen-axioms` und `axiom-report` desselben Skripts.

Eine Workflow-Datei ist weder angelegt noch geändert.

Werkzeug: Der elan-Installer konnte die Versionsliste nicht laden („failed to parse latest release tag“). Deshalb wurde die Werkzeugkette `lean-4.36.0-linux.tar.zst` direkt vom GitHub-Release geladen und ihr `bin/` in den `PATH` gesetzt. Version: `Lean (version 4.36.0, x86_64-unknown-linux-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)`.

### 4.2 Ergebnis

- **Rückgabecode** `lake build YangBounds.F2DefectArith`: 0. Ausgabe: `✔ [1938/1939] Built YangBounds.F2DefectArith (5.5s)`, `Build completed successfully (1939 jobs).`
- **Bauzeit:** 6,8 s Wandzeit für den ganzen Aufruf. `lake env lean` auf der Datei allein braucht 6,7 s bei einer Speicherspitze von 1,3 GB.
- **Zeilen mit `sorry`:** keine (`SORRY-COUNT|0`). Auch `admit`, `native_decide` und `axiom` kommen in der Datei nicht vor.
- **Axiome:** `AXIOM-SUMMARY|theorems=120|nonstandard=0` über alle Sätze des Moduls, Hilfssätze eingeschlossen.

### 4.3 `#print axioms` der Endsätze

```
'F2DefectArith.defect_register' depends on axioms: [propext, Classical.choice, Quot.sound]
'F2DefectArith.singleton_register' depends on axioms: [propext, Classical.choice, Quot.sound]
'F2DefectArith.singleton_register_l' depends on axioms: [propext, Classical.choice, Quot.sound]
'F2DefectArith.defect_arith_twelve' depends on axioms: [propext, Classical.choice, Quot.sound]
'F2DefectArith.e_tot_le_one_thirteen' depends on axioms: [propext, Quot.sound]
'F2DefectArith.defect_twelve_via_register' depends on axioms: [propext, Classical.choice, Quot.sound]
'F2DefectArith.singleton_eleven' depends on axioms: [propext, Classical.choice, Quot.sound]
'F2DefectArith.singleton_thirteen' depends on axioms: [propext, Classical.choice, Quot.sound]
'F2DefectArith.etot_bound' depends on axioms: [propext, Quot.sound]
'F2DefectArith.defectList_exact' depends on axioms: [propext]
'F2DefectArith.p3List_exact' depends on axioms: [propext, Quot.sound]
'F2DefectArith.p3_profile_count' does not depend on any axioms
'F2DefectArith.mutant_eleven_exception' depends on axioms: [propext]
'F2DefectArith.mutant_without_hs' depends on axioms: [propext, Quot.sound]
'F2DefectArith.mutant_without_second' depends on axioms: [propext]
'F2DefectArith.mutant_lemmaP_only' depends on axioms: [propext]
'F2DefectArith.mutant_without_singleton' depends on axioms: [propext, Quot.sound]
'F2DefectArith.fifteen_two_defects' does not depend on any axioms
```

### 4.4 Stückregel (Plan §2.1)

Jeder `decide +kernel`-Satz ist ein eigenes Stück.

- **`CheckDefect m`** läuft über `opts m`³. `opts m` ist die Liste der Farbtripel mit `colour_ok` und (m+2)/2 ≤ r ≤ 2m − 1 − 2·((m+2)/2). Ihre Längen sind 8, 5, 12, 9 und 19 für m = 11 bis 15 (Satz `opts_length`). Das größte Stück hat also 19³ = 6 859 Tripel.
- **`CheckSingleton m`** läuft über höchstens 10 Profile × m Werte von b × 2m Werte von l, also höchstens 4 500 Fälle.

Beide Stücke bleiben weit unter 10⁵ Schritten. Die ganze Datei braucht 1,3 GB.

### 4.5 Bauliste

Datei `paket-f2-arith-module.txt` in diesem Ordner, Format wie `erkundung/steigung-150-31/lean/paket-a9-module.txt`:

```
char2-allgemein/lean/paket-f2-arith/F2DefectArith.lean
```

Das Modul hat keine Abhängigkeiten aus anderen Paketen. Es importiert `Mathlib.Data.Fin.VecNotation`, `Mathlib.Data.Fintype.Fin`, `Mathlib.Data.Fintype.Basic`, `Mathlib.Tactic.FinCases` und `Mathlib.Tactic.IntervalCases`.

Technisches für spätere Pakete: In einer `module`-Datei findet die Instanzsuche `Decidable` für tief geschachtelte Aussagen (`∀ a ∈ l, ∀ b ∈ l, ∀ c ∈ l, … → ∃ i j k : Fin 3, …`) nicht. Dieselbe Aussage in einer Datei ohne `module` geht. Abhilfe: den inneren Teil als eigene `def` mit eigener `Decidable`-Instanz (`DefectHit`, `SingletonCase`).

## 5. Was die Datei nicht leistet

- **Die semantische Seite fehlt.** Dass ein straffes Verfahren der Länge 5m − 1 Zahlen mit diesen Eigenschaften liefert, steht hier nicht. Bei m = 11 liefern `card_add_finrank_S_le`, `three_mul_add_le` und `eleven_sum_S` die Ungleichungen in Lean. Für m = 12 und 13 ist ihre Übertragung offen (Plan §1.2, Risiko R7, [V] dort). Ebenso offen sind die Singleton-Schranke und die untere Schranke für b als Aussagen über Verfahren (Schlupf §6).
- `hs` braucht bei m = 13 die Induktionsvoraussetzung R(12) = 60 (Plan §1.2). Die Datei nimmt `hs` als Hypothese.

## Gelesen

- `CLAUDE.md`
- `erkundung/lean-machbarkeit/auftrag-opus-lean-f2-arith.md`
- `erkundung/lean-machbarkeit/opus-f2-lean-plan-zwei.md` ganz, besonders §1.2, §2.1, §2.3 und §6
- `erkundung/lean-machbarkeit/opus-f2-lean-plan.md` §4.3
- `erkundung/moonshots/claude/opus-sechzehner-schlupf.md` Tafel und §§1–9, mit `opus-sechzehner-schlupf/tafel.py` und `referenz.txt`
- `erkundung/moonshots/claude/opus-sechzehner-defekt.md` §2
- `erkundung/char2-allgemein/lean/paket-m11-rest/M11Rest.lean` (Kopf, `defect_arith`, `eleven_not_A11`), `M11Defect.lean` (Kopf), `paket-m11-rest-module.txt`
- `erkundung/steigung-150-31/lean/paket-a9-module.txt` (Kopf), `.github/workflows/erkundung-pakete.yml`, `.github/scripts/erkundung_pakete.py` (Befehle)
- `versuche/`: die Liste; dazu `README.md`, `V-M11R-LEAN-m11-rest.md`, `V-SS-sechzehner-schlupf.md` und `V-M3-moduldefekt.md`. Keiner beschreibt einen gescheiterten Versuch an dieser Arithmetik.
- `PROTOKOLL.md`, `STATUS.md` und `LOG.md` habe ich nicht gelesen. Der Auftrag nennt sie nicht und liegt außerhalb der Stufen.

## Offenlegung

- Aus dem Projektgedächtnis wurde nichts eingeblendet.
- Fremdmodelle habe ich nicht befragt, Subagenten nicht vergeben.
- Im Scratchpad lagen, nicht Teil der Lieferung:
  - die Python-Abzählungen;
  - die Probedateien zur Instanzsuche;
  - die beiden Mutationsproben;
  - die Datei mit `#print axioms`.

## Verbrauch

- Rechenblöcke, jeder unter 30 Minuten:
  - Python-Abzählung der Register. Ein erster ungekürzter Lauf wurde nach etwa 2 min abgebrochen, der gekürzte lief in Sekunden.
  - Laden der Werkzeugkette und `lake exe cache get` (etwa 1 min).
  - Etwa sechs Bauläufe von je unter 10 s.
- Gesamtdauer etwa 1,5 Stunden.
- Keine Subagenten, keine Fremdmodell-Anfragen.
