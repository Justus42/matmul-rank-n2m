Außerhalb der Stufen, ungeprüft, kein Status.

# Bericht opus-lean-a12: A₁₂ über F₂ in Lean (Auftrag L-D)

- **Auftrag:** `erkundung/lean-machbarkeit/auftrag-opus-lean-a12.md`. Er führt Auftrag L-D aus `erkundung/lean-machbarkeit/opus-f2-lean-plan-zwei.md` §6 aus, also den alten Auftrag L2 aus `erkundung/lean-machbarkeit/opus-f2-lean-plan.md` §5 mit den zwei Ergänzungen aus L-D.
- **Lesestand:** `main` bei `d6afdc0` (der erste Commit auf `main`, der die Auftragsdatei enthält).
- **Lieferung:** dieser Ordner `erkundung/char2-allgemein/lean/paket-a12/`:
  - `A12Rest.lean`, die eine Lean-Datei;
  - `paket-a12-module.txt`, die Bauliste;
  - dieser Bericht.
- **Belegarten:**
  - **[L]** heißt: Lean 4.36 mit Mathlib nimmt die Aussage in diesem Arbeitsbaum ohne `sorry` an, mit den Achsen unten.
  - **[H]** heißt: von Hand hergeleitet.
  - **[Ü]** heißt: übernommen, mit Quelle.
- **Status:** keiner. Ob die Endsätze geprüft sind, entscheidet die Prüfung nach Abschnitt 5 des Protokolls.

## Kurzantwort

1. **Endsatz** [L]:

   ```lean
   theorem YangBounds.A12.twelve_not_A12
       (h50 : 50 ≤ tensorRank (ZMod 2) 3 2 10) (h55 : 55 ≤ tensorRank (ZMod 2) 3 2 11)
       (alg : BilinearAlgorithm (ZMod 2) 3 2 12 59)
       (h13 : Fintype.card (YangBounds.A10.OmegaT alg) = 13) : False
   ```

2. **Fallhypothese** [L, H]: `Fintype.card (OmegaT alg) = 13`. Das ist das Analogon zu `card (OmegaT alg) = 12` aus M11Reduce/M11Rest. Es ist der straffe Fall |Ω| + r = 6m mit 13 + 59 = 72.
3. **Verbindung zum Profil** [L]: `twelve_A12_of_profile`. Jedes Verfahren der Länge 59 über `ZMod 2` hat |Ω| = 13, oder sein bewegter Rahmen hat das Profil C₁₂ = (4,0,1,0,1,4,0).
4. **Zwischensätze** [L] mit den Signaturen aus dem Auftrag:
   - `no_two_relations_twelve` mit `Fintype.card Ω ≤ 13`;
   - `defect_arith_twelve`, Signatur zeichengleich mit L2/L-D.
5. **Zusätzlich** [L]: `twelve_rank_of_noC12 : 50 ≤ R(10) → 55 ≤ R(11) → NoProfile12 (ZMod 2) profileC12 → 60 ≤ R(12)`. Das ist das Gegenstück zu `eleven_rank_of_noE11`. Für die 60 bleibt damit in dieser Form nur C₁₂ offen, dazu die beiden Rangvoraussetzungen.
6. **Abbruchbedingung nicht eingetreten:** Alle drei übertragenen Ungleichungen aus dem alten Plan §4.3 ließen sich aus den Lean-Bausteinen gewinnen (Tafel in §2).
7. **Eine Abweichung** vom alten L2 (§3): `K7Rel` liegt transitiv im Importbaum, über `M11Defect`. Eine Abhängigkeitsprobe zeigt, dass die Endsätze keinen Rangsatz zu R(10) oder R(11) benutzen.
8. **Bau** (§4):
   - Rückgabecode 0.
   - Kein `sorry` in den 23 Modulen der Bauliste.
   - Alle Sätze der Liste hängen nur an `propext`, `Classical.choice`, `Quot.sound` (1 278 Sätze, davon 52 in `A12Rest`; nicht standardmäßig: 0).

## §1 Die Kette

Abschrift von `M11Rest.lean` (`eleven_not_A11`, paket-m11-rest) von (m, r) = (11, 54) auf (12, 59), mit dem Relationsteil aus `M11Tail.lean` (`no_two_relations_eleven`, paket-m11) [Ü Vorlagen; H Übertragung].

Sei `alg` ein Verfahren der Länge 59 für ⟨3,2,12⟩ über `ZMod 2` mit |Ω| = 13. Je Farbe c sei r_c = dim S_c, w_c = dim W_c, e_c = dim Z_c.

1. **59 ≤ R(12)** (`binary_twelve_rank_ge_59`) aus `binary_slope` (39m ≤ 8r; bei m = 12 ist 468 ≤ 8r, also r ≥ 59). Daraus folgt `IndepProducts alg` (`indepProducts_of_le`), ohne jede Voraussetzung.
2. **S1 bei m = 12** (`twelve_s1`): Σ_c dim(D_c ∩ F₂³ ⊗ U′) + 1 ≤ 2 dim U′ für U′ ≠ 0. Grundlage ist `s1_of_tight'` (Lemma S im straffen Fall) mit R(12 − j):
   - j = 1: R(11) ≥ 55, die Hypothese `h55`;
   - j = 2: R(10) ≥ 50, die Hypothese `h50`;
   - j ≥ 3: R(k) ≥ 5k für k ≤ 9 aus `five_mul_le_rank` (paket-k5-k7, über paket-f2-rest).
3. **S2** (`twelve_S2`) aus S1 bei j = 1, wörtlich wie `eleven_S2`.
4. **Die drei Ungleichungen** und R1, Tafel in §2.
5. **Defektarithmetik** (`defect_arith_twelve`): e_c = 0 für alle c. Es gibt also keinen Ausnahmefall wie r = (9,6,6) bei m = 11. Damit entfällt der ganze Kern-K_c-Teil von `eleven_not_A11` (`finrank_Kc`, `three_le_finrank_Kc`, `three_points`). [L]
6. **Punktdirekt:** `PointS1` (`twelve_pointS1_of_direct`), und aus b + Σe ≥ 2 folgt b ≥ 2. Zwei verschiedene nichtleere Relationen kommen aus `exists_two_ne` und `relOf`.
7. **Relationsteil** (`no_two_relations_twelve`):
   - Jede minimale Relation hat ≥ 9 Stellen (`nine_le_card_of_minRel`). ≥ 8 liefert `eight_le_card_of_minRel`. Bei genau 8 gibt `card_groups_le_nine` höchstens neun Gruppen, Fables Tafel `eightCore` (M11Eight) ein Dreieck, und `no_triangle` schließt es aus.
   - Die minimalen Teilrelationen von T₁, T₂, T₁ Δ T₂ brauchen zusammen ≥ 27 Stellen. Es gilt aber |T₁| + |T₂| + |T₁ Δ T₂| = 2|T₁ ∪ T₂| ≤ 26.
   - Das ist der Schluss aus Fable Satz 3 [Ü `erkundung/a10-a12/fable-beweisarchitektur.md` §6] und aus dem alten Plan §4.3.
8. **(L)** (`twelve_lines`) aus `six_le_lines_of_tight`, wie `eleven_lines`.

Die Datei importiert nur `YangBounds.M11Rest`, also paket-m11-rest mit seinen Abhängigkeiten. paket-e11 liegt nicht darin. `K7Rel.lean` mit `ten_rank_ge_50` liegt aber im Importbaum. Das ist eine Abweichung vom alten L2 (§3, erster Punkt).

## §2 Die drei übertragenen Ungleichungen

| Ungleichung (alter Plan §4.3) | Lean-Satz | Baustein |
|---|---|---|
| 13 + r_c ≤ 3 w_c | `card_add_finrank_S_le` mit `h13` | K6Direct (Astras Ungleichung, generisch in m, r) |
| 3e_c + 2w_c ≤ 2r_c | `three_mul_add_le (twelve_S2 …) (Gc_zero …)` | M11Defect (generisch, braucht S2) |
| Σ r_c ≤ 23 | `twelve_sum_S` (S1 mit U′ = X) | `s1_of_tight'` mit `h55`, `h50`, `five_mul_le_rank` |
| dazu R1: 2 ≤ b + Σ e_c | `twelve_b_bound` | Abschrift von `eleven_b_bound`; die Zählung gibt bei m = 12 dieselbe Schranke 2 [H: 13 − b ≤ x′ − 1 + Σe ≤ 11 + Σe] |

Rechnung zu `defect_arith_twelve` [H, in Lean über `omega`]:
- Aus der ersten und zweiten Ungleichung folgt 9e_c + 26 ≤ 4r_c, also r_c ≥ 7. Mit Σ r_c ≤ 23 ist dann r_c ≤ 9.
- Ist e_c ≥ 1, so folgt r_c ≥ 9, also r_c = 9. Dann ist w_c ≥ 8 und 3e_c ≤ 18 − 16, also e_c = 0. Widerspruch.

## §3 Abweichungen und Hinweise für den Zusammenbau

- **Import von K7Rel (Abweichung vom alten L2).** L2 sagt: „Das Paket importiert *nicht* paket-e11 und nicht K7Rel.“
  - Über `M11Rest` → `M11Defect` → `K7Rel` liegt K7Rel transitiv im Importbaum. Die benutzten Bausteine hängen an diesem Import: `three_mul_add_le` (M11Defect) sowie `relOf`, `isRel_relOf`, `relOf_injective`, `exists_two_ne` (K7Rel).
  - Ohne ihn müsste die Datei M11Defect und Teile von K7Rel neu beweisen. Bestehende Dateien dürfen nicht geändert werden, und L2 nennt M11Defect und M11Rest selbst als Vorlage.
  - Der Zweck der Klausel („Ränge nur als Hypothesen“) bleibt gewahrt. Eine Abhängigkeitsprobe hat alle Konstanten aufgesammelt, die `twelve_not_A12` (36 235) und `twelve_rank_of_noC12` (36 768) transitiv benutzen. Darunter ist kein Satz mit `ten_rank` oder `eleven_rank` im Namen, also weder `ten_rank_ge_50` noch `ten_rank_ge_49` noch einer zu R(11).
  - Positivkontrolle derselben Probe: `YangBounds.A10.eleven_S2` benutzt `ten_rank_ge_50` und `ten_rank_ge_49`, und die Probe findet beide.
  - Die Bauzeit von K7Rel ist klein (Teil der 449 s in §4).
- **Namensraum `YangBounds.A12`** statt `YangBounds.A10`.
  - Hilfssätze, die in M11Rest im Abschnitt `Eleven` fest auf (11, 54) stehen (`Gloc_univ`, `sum_finrank_Gloc`, `mem_Gloc_univ`, `Wof_le_range_sigma`), sind hier mit dem Präfix `twelve_` neu bewiesen.
  - So gibt es keinen Namenszusammenstoß mit paket-m11-rest und mit parallel laufenden Paketen, etwa L-C mit `defect_arith_twelve` oder der alten Hülle L1 mit `twelve_omega_rval`.
  - Das Zusammenbaupaket kann `YangBounds.A12.defect_arith_twelve` mit der Fassung aus L-C per vollem Namen identifizieren. Die Aussage ist zeichengleich mit der Signatur in L2.
- **`NoProfile12`, `profileA12`, `profileC12`** sind hier neu definiert. Der Rumpf von `NoProfile12` ist der von `NoProfile11`, mit (11, 54) ersetzt durch (12, 59). Ein generisches `NoProfileAB` (alter Plan L1) sollte damit per `Iff.rfl` zusammenpassen [V, nicht geprüft, weil L1 nicht vorliegt].
- **Rangvoraussetzungen** stehen wie verlangt als `(h50 : …) (h55 : …)`, nicht als `IH 12`. Für L-A heißt das: `twelve_not_A12 (IH.low 10 …) (IH.low 11 …)` [V, Namen von L-A unbekannt].
- **Ein technischer Umweg** in `twelve_Wof_le_range_sigma`:
  - Die wörtliche Abschrift von `Wof_le_range_sigma` (Zerlegung `⟨x, hx, rfl⟩`, dann `mem_Fall.mp hx` mit `x.1`, `x.2`) überschreitet bei m = 12 die Standardgrenze von 200 000 Heartbeats. Bei m = 11 bleibt dieselbe Abschrift darunter.
  - Ursache nach Probe: Die Unifikation der Mitgliedschaft in `Fall` faltet die Filtermenge über `Fin 8 × (Fin m → ZMod 2)` auf. Ihre Größe verdoppelt sich von m = 11 auf m = 12.
  - Abhilfe ohne `maxHeartbeats`: das Paar als `⟨⟨P, v⟩, hx, rfl⟩` zerlegen und `hx' : v ∈ Gc alg c P` mit ausdrücklichem Typ setzen.
  - Das ist ein Hinweis für jede weitere Abschrift auf m ≥ 12, etwa für I4 oder die Hülle.
- **Keine Mutanten, keine `decide`-Stücke.** Die Datei enthält kein `decide +kernel` und keine Rechenzertifikate. Die Stückregel aus §2.1 des Plans greift also nicht. Die Fano-Rechnung steckt in `eightCore` (M11Eight) und wird unverändert benutzt.

## §4 Bau

Gebaut wie in `.github/workflows/erkundung-pakete.yml`, aber lokal und ohne Workflow:
- Toolchain `leanprover/lean4:v4.36.0` (aus `lean/lean-toolchain`); Mathlib aus `lake-manifest.json` über `lake exe cache get`.
- Die Dateien der Bauliste wurden mit `.github/scripts/erkundung_pakete.py stage` nach `lean/YangBounds/` kopiert. Diese Kopien sind nicht committet und danach entfernt.
- Dann `lake build` für genau die 23 Module der Liste, `sorry-check`, `gen-axioms` mit `lake env lean`, `axiom-report`.

**Umgebung.** `release.lean-lang.org` ist in dieser Sitzung gesperrt. Deshalb habe ich die Toolchain v4.36.0 als Release-Archiv von `github.com/leanprover/lean4` geholt und mit `elan toolchain link` eingehängt. Der Mathlib-Cache kam regulär von `cache.mathlib.org`. Die Version meldet `Lean (version 4.36.0, x86_64-unknown-linux-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)`.

| Lauf | Rückgabecode | Zeit |
|---|---:|---:|
| `lake build YangBounds.M11Rest` nach `cache get`, kalt (22 Erkundungsmodule und benötigte Hauptbaummodule) | 0 | 449 s |
| `lake build YangBounds.A12Rest`, kalt (nur diese Datei neu, 4 Kerne) | 0 | 12 s (Lean meldet 5,1 s für das Modul) |
| `lake build` aller 23 Module der Liste, wie im Workflow | 0 | 8 s (Wiedergabe), „Build completed successfully (18447 jobs)“ |

- **`sorry`:** `SORRY-COUNT|0`, keine Warnung „declaration uses 'sorry'“ in den gelisteten Modulen. `grep` nach `sorry`, `admit`, `native_decide`, `axiom`, `maxHeartbeats` in `A12Rest.lean` findet nichts.
- **Warnungen in `A12Rest`:** keine. Das Modul ist mit ✔ gebaut. Die Warnungen im Log (veraltete Namen, ungenutzte `simp`-Argumente) stammen aus den unveränderten Vorlagen.
- **`#print axioms`** für die Endsätze, wörtlich:

  ```
  'YangBounds.A12.binary_twelve_rank_ge_59' depends on axioms: [propext, Classical.choice, Quot.sound]
  'YangBounds.A12.no_two_relations_twelve' depends on axioms: [propext, Classical.choice, Quot.sound]
  'YangBounds.A12.defect_arith_twelve' depends on axioms: [propext, Classical.choice, Quot.sound]
  'YangBounds.A12.twelve_not_A12' depends on axioms: [propext, Classical.choice, Quot.sound]
  'YangBounds.A12.twelve_A12_of_profile' depends on axioms: [propext, Classical.choice, Quot.sound]
  'YangBounds.A12.twelve_rank_of_noC12' depends on axioms: [propext, Classical.choice, Quot.sound]
  ```

- **Achsenscan der ganzen Liste** (`erkundung_pakete.py axiom-report`): `AXIOM-SUMMARY|theorems=1278|nonstandard=0`. Alle 52 Sätze in `YangBounds.A12Rest` sind STANDARD.
- **Prüfsumme:** sha256 von `A12Rest.lean` (410 Zeilen) ist `19874f2ddb389ff5c2fa75cd69c907f65719673603e161656bc715fff7d163e5`.

### Bauliste

`paket-a12-module.txt` in diesem Ordner, Format wie `erkundung/steigung-150-31/lean/paket-a9-module.txt`. Die ersten 22 Zeilen sind die unveränderte Liste von `paket-m11-rest-module.txt`:

```
char2-allgemein/lean/paket-lemma-f/BinaryLemmaF.lean
char2-allgemein/lean/paket-lemma-f/BinaryFrameBridge.lean
char2-allgemein/lean/paket-lemma-f/BinaryZeroD.lean
char2-allgemein/lean/paket-kubik/BinaryKubik.lean
char2-allgemein/lean/paket-f2-rest/BinaryRestProfiles.lean
char2-allgemein/lean/paket-a10/A10Fano.lean
char2-allgemein/lean/paket-a10/A10Tail.lean
char2-allgemein/lean/paket-a10/A10Lower.lean
char2-allgemein/lean/paket-a10/A10Dict.lean
char2-allgemein/lean/paket-m11/M11Reduce.lean
char2-allgemein/lean/paket-m11/M11Tail.lean
char2-allgemein/lean/paket-m11/M11Eight.lean
char2-allgemein/lean/paket-m11/M11Dict.lean
char2-allgemein/lean/paket-rahmenbruecke/RBCount.lean
char2-allgemein/lean/paket-rahmenbruecke/RBFrame.lean
char2-allgemein/lean/paket-rahmenbruecke/RBBridge.lean
char2-allgemein/lean/paket-k5-k7/K7Lines.lean
char2-allgemein/lean/paket-k5-k7/K5Restrict.lean
char2-allgemein/lean/paket-k6-k7/K6Direct.lean
char2-allgemein/lean/paket-k6-k7/K7Rel.lean
char2-allgemein/lean/paket-m11-rest/M11Defect.lean
char2-allgemein/lean/paket-m11-rest/M11Rest.lean
char2-allgemein/lean/paket-a12/A12Rest.lean
```

Ob ein Workflow den Bau wiederholt, entscheidet Justus. Ich habe keine Workflow-Datei angelegt oder geändert.

## Gelesen

- `CLAUDE.md`; `versuche/` (Liste; dazu `V-A11-A12-farbrang.md`)
- `erkundung/lean-machbarkeit/auftrag-opus-lean-a12.md`, `opus-f2-lean-plan-zwei.md` (ganz, vor allem §6), `opus-f2-lean-plan.md` §§4–5, `auftrag-opus-lean-f2-arith.md` (Kopf, wegen der gemeinsamen Signatur)
- `erkundung/a10-a12/fable-beweisarchitektur.md` §§3–6 und §9.3
- Lean:
  - `paket-m11/M11Reduce.lean`, `M11Dict.lean`, `M11Tail.lean` (ganz);
  - `paket-m11-rest/M11Defect.lean`, `M11Rest.lean` (ganz);
  - gezielt nach Signaturen: `paket-k5-k7/K5Restrict.lean` (`s1_of_tight'`, `eleven_s1`, `five_mul_le_rank`), `K7Lines.lean` (`six_le_lines_of_tight`, `eleven_lines`), `paket-k6-k7/K6Direct.lean` (`card_add_finrank_S_le`, `two_le_finrank`, `Fall`), `K7Rel.lean`, `paket-rahmenbruecke/RBCount.lean`, `RBFrame.lean` (`binary_rest_profile_omega`), `RBBridge.lean` (`eleven_omega_rval`), `paket-kubik/BinaryKubik.lean` (`binary_slope`), `paket-f2-rest/BinaryRestProfiles.lean` (`restProfiles`), `paket-a10/A10Lower.lean` (`Wsum`, `sigma`)
- `.github/workflows/erkundung-pakete.yml`, `.github/scripts/erkundung_pakete.py`, `erkundung/steigung-150-31/lean/paket-a9-module.txt` (Kopf), `erkundung/char2-allgemein/lean/paket-m11-rest-module.txt`
- `PROTOKOLL.md`, `STATUS.md` und `LOG.md` habe ich nicht gelesen. Der Auftrag nennt sie nicht; er liegt außerhalb der Stufen.

## Offenlegung

- Aus dem Projektgedächtnis wurde nichts eingeblendet.
- Fremdmodelle habe ich nicht befragt, Subagenten nicht vergeben.
- Andere Paketordner habe ich nicht angefasst.
- Im Scratchpad lagen, nicht Teil der Lieferung, die Probedateien zur Heartbeat-Ursache (`T1.lean` bis `T10.lean`), `Ax.lean`, die Abhängigkeitsprobe `Dep.lean` und die Bau- und Achsenlogs.
- Einen Eintrag unter `versuche/` gibt es nicht: Der Auftrag ist nicht abgebrochen. Der verworfene Umweg (wörtliche Abschrift mit `x.1`, `x.2`) ist in §3 beschrieben.

## Verbrauch

- Rechenblöcke, jeder unter 30 Minuten:
  - Einrichtung von Toolchain und Mathlib-Cache;
  - Grundbau 449 s;
  - fünf Bauläufe von `A12Rest` zwischen 12 und 30 s;
  - elf Probeläufe mit `lake env lean`, darunter die Abhängigkeitsprobe, zu je etwa 15–30 s;
  - Achsenscan.
- Gesamtdauer etwa 45 Minuten, in einer Sitzung.
- Keine Subagenten, keine Fremdmodell-Anfragen.
