# S11-11: Beweis von D-07 (Stufe 11, Runde 4)

> Dieser Bericht setzt keinen Status und enthält kein Prüfurteil. Den Status setzt nur der Orchestrator.

- Auftrag: S11-11, Lean-Auftrag Beweis, Stufe 11, Runde 4. Aussage D-07 `YangBounds.Fam3.finrank_J30_add_rank_L` in `lean/YangBounds/Fam3J30.lean`.
- Grundlage: `lean/prosa/s11_familie3_bauplan.md` (Abschnitt 4.1, Schritt (3.1); Abschnitte 5, 7 und 8.2) und `lean/prosa/s11_06_geruest.md` auf `stufe11` bei `7945e06`.
- Gelesen: `CLAUDE.md`; `PROTOKOLL.md` Abschnitt 3 (Stufe 11) und die Abschnitte „Aussagen ändern“ und „Lücken“ der Stufe 6; `STATUS.md`; `LOG.md` (Einträge zur Stufe 11); die Dateiliste von `versuche/` (nichts zu ⟨3,2,5k+3⟩ oder zu D-07); Bauplan Abschnitte 1 bis 8; Gerüstbericht; in Lean die Definitionen und Sätze `K327.syzMap`, `K327.J30`, `K327.mem_J30`, `Fam.cube`, `Fam.mem_cube`, `Fam.basics_J_eq`, `Fam.basics_phi_eq'`, `Fam.basics_phi_zero_mem`, `Fam.famV0_finrank_cube_ge` (nur als Muster), `S8.finrank_Jspace`, `YangN3Teil3.J`, `YangN3Teil3.φ`, `YangN3Teil3.Fq`, `YangN3Teil3.L`, `YangN3Teil3.finrank_map_add_finrank_inf_ker`, `YangN3Teil3.finrank_map_mkQ_add`.
- Eingeblendet waren der Index des Projektgedächtnisses und ungefragt die Einzeleinträge `yang-n3-teil3-lean`, `yang-n3-prosa` und `lean-yang-bounds`. Benutzt habe ich daraus nichts.
- Keine Subagenten, kein Fremdmodell. Keine eigenen Axiome, kein `native_decide`. Ins Projektgedächtnis nichts geschrieben.

## 1. Aussage

Unverändert gegenüber dem Gerüst (S11-06):

```lean
theorem finrank_J30_add_rank_L {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r)
    (hs : Scaled alg) :
    finrank K (J30 alg) + finrank K (LinearMap.range (YangN3Teil3.L alg)) = 2 * m
```

**Keine Änderung des Wortlauts, keine Lücke.** Der Prosa-Schritt (3.1) des Bauplans folgt so, wie er dort steht.

## 2. Beweis

Gang wie in Schritt (3.1) des Bauplans. σ ist `syzMap alg`, (j_0, j_1, j_2) ↦ j_0 + a_1·j_1 + a_2·j_2, J³ ist `cube (Jspace alg)`. Nach Definition ist `J30 alg = cube (Jspace alg) ⊓ ker σ` (`rfl`).

1. **dim J³ = 3m** (Hilfssatz `j30_finrank_cube`): `cube M` ist linear isomorph zu `Fin 3 → M`, also dim = 3·dim M; mit `S8.finrank_Jspace` (dim J = m, für jedes Verfahren) folgt 3m.
2. **Rangsatz für σ auf J³:** `YangN3Teil3.finrank_map_add_finrank_inf_ker` gibt dim σ(J³) + dim J³_0 = 3m.
3. **J ⊆ σ(J³):** x = σ(x, 0, 0). Mit `YangN3Teil3.finrank_map_mkQ_add` ist dim (σ(J³) mod J) + dim J = dim σ(J³). Hier ist J der Raum `YangN3Teil3.J alg` = φ_0(K^m), unter (SC) gleich `Jspace alg` (`Fam.basics_J_eq`).
4. **Bild von L** (Hilfssatz `j30_range_L`, braucht (SC)): `range L = (σ(J³)).map J.mkQ`.
   - „⊆“: L(y_1, y_2) = [φ_1(y_1) + φ_2(y_2)] = [σ(0, φ_0(y_1), φ_0(y_2))] nach `Fam.basics_phi_eq'` (φ_i(y) = a_i·φ_0(y)).
   - „⊇“: Für j ∈ J³ ist j_i = φ_0(y_i) (wegen J = φ_0(K^m)); dann [σ(j)] = [φ_0(y_0)] + [φ_1(y_1) + φ_2(y_2)] = 0 + L(y_1, y_2).
5. Aus 2, 3, 4 und dim J = m: dim J³_0 + rk L = 3m − dim σ(J³) + dim σ(J³) − m = 2m (`omega`).

Hilfssätze in derselben Datei, Präfix `j30_`: `j30_finrank_cube` (für jeden Unterraum M ⊆ K^r: `finrank K (cube M) = 3 * finrank K M`) und `j30_range_L`. Beide öffentlich, im Namensraum `YangBounds.Fam3`.

Importe unverändert (`YangBounds.FamBasics`, `YangBounds.FamBrent`); `Fam.cube` und `S8.finrank_Jspace` sind darüber erreichbar. Benutzt wird keine andere Aussage des Gerüsts, also keine der noch offenen Aussagen D-05, D-06, D-08, D-09.

## 3. Geänderte Dateien

- `lean/YangBounds/Fam3J30.lean` (Beweis statt `sorry`, zwei Hilfssätze, Kopfkommentar ergänzt)
- `lean/prosa/s11_11_bericht.md` (dieser Bericht)

`Axioms.lean`, `lean_report.py` und die Workflows nennen D-07 schon seit S11-06; nichts daran geändert. Keine andere Datei des Gerüsts berührt; die Stelle, an der D-07 benutzt wird (`Fam3Spaces.lean`), ist unverändert.

## 4. Lokaler Bau

Lean 4.36.0 aus dem GitHub-Release (`lean-4.36.0-linux.zip`; die `.tar.zst`-Fassung ließ sich mangels `zstd` nicht entpacken), Mathlib-Cache von `cache.mathlib.org` (9117 Dateien). Beides ging; keine gesperrte Domain gebraucht.

- `lake build YangBounds.Fam3J30`: erfolgreich, keine Warnung in `Fam3J30.lean`.
- `#print axioms` (Hilfsdatei, nicht im Repo):
  - `YangBounds.Fam3.finrank_J30_add_rank_L` depends on axioms: [propext, Classical.choice, Quot.sound]
  - `YangBounds.Fam3.j30_range_L` depends on axioms: [propext, Classical.choice, Quot.sound]
  - `YangBounds.Fam3.j30_finrank_cube` depends on axioms: [propext, Classical.choice, Quot.sound]

Ein erster Versuch scheiterte nur an der Schlussrechnung (`omega` nach einem zu weit greifenden `rw`); behoben, kein Ansatz für `versuche/`.

## 5. Lauf in GitHub Actions

Pull Request 305 an `stufe11`. Workflow „Lean build (own project lean/)“, Lauf 46399003167, Job 141780269800 „Build lean/ and report axioms“, auf Commit `d963c6c` (Kopf vor dem Einmischen von `stufe11` und diesem Nachtrag): `success`.

- „Build completed successfully (4415 jobs).“
- `sorry`-Warnungen außerhalb der Aussagen-Dateien nur noch in `Fam3Frame.lean:29`, `Fam3Restfall.lean:35`, `Fam3Spaces.lean:34`, `Fam3Kpp.lean:32`; keine in `Fam3J30.lean`.
- Definitionsblock: „shared definitions and imports identical in all four statement files“.
- Zeile zu D-07, wörtlich: `D-07: Glied 3 (3.1): dim J30 + rk L = 2m, general m, r (Fam3J30.lean): only propext, Classical.choice, Quot.sound`
- Summenzeile, wörtlich: `SKELETON <3,2,5k+3> (D-01 to D-15): 9 with sorryAx, 5 without sorryAx (STANDARD), 0 OTHER or MISSING, of 14`

Danach `stufe11` bei `4bf35e0` eingemischt (bringt nur `lean/prosa/s11_10_bericht.md`, keine Lean-Datei); der Lauf auf dem neuen Kopf steht im Pull Request.
