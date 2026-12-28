# antigravity-14-3-h6-fuenf

Reproduktionsordner zu `erkundung/char2-allgemein/antigravity-14-3-h6-fuenf.md`.

## Inhalt

- `run.sh`: POSIX-`sh`-Skript (ohne `PIP_TARGET`/`PYTHONPATH`, `python3 -I -B`, schreibt nur in `mktemp -d`, maximal zwei parallele Läufe, Rückgabecode `0`, unter 30 Minuten auf zwei Kernen).
- `src/u0_n2_dj0_dual.cpp`: Exakter dualer `UC1`-Abschluss (`V = U_C^perp ≤ A* ⊗ C*`) mit monotonem Reinheitsschnitt (`sum_{p=1..7} dim p(V) ≤ 5 + 3 · dim V`), `UC23`-Fixpunkt, Reinheitsprojektion auf `S_L / Scherungen` (ohne `is_uc_pure`), gekoppelter Bildraumhebung (`t ≤ 2`) und `normal_check_dj0`. Enthält die Optionen `--no-d1`, `--no-brent`, `--no-pure`, `--only-uc1`, `--sel-mod`, `--sel-rem`, `--only-id`, `--max-exam`.
- `src/u0_n2_dj0_coupled.cpp`: Primale Vergleichsfassung für `u = 0, n = 2, dim J = 0` (für den bitgenauen Abgleich auf `δ = 022, sameY = 0`).
- `src/u0_n2_dj1_fast.cpp`: Optimierte exakte gekoppelte Bildraumhebung für `u = 0, n = 2, dim J = 1` mit `GL₃(F₂)`-Bahnenkanonisierung, Stabilisator-Deduplizierung, `O(1)`-`intersect_sub8` und 6-Schritt-`solve_act_affine` (ohne `is_uc_pure`).
- `src/verify_n2_sym.py`: Unabhängige Prüfung der `J`-Invarianz unter `swap(ε₀, ε₁)`, der drei `(GL₃(F₂), swap c₀↔c₁, swap ε₀↔ε₁)`-Bahnen von `δ = 112` (`id = 24, 26, 30`), der expliziten Bijektion `24 ↔ 74`, der `δ = 022`-Bahn `[27, 31, 38, 42]`, der Zugehörigkeit der globalen `endrest`-Fälle `[144, 299, 349]` zur Bahn von lokal `id = 24` sowie Brute-Force-Gegenprüfung von `solve_act_affine` und `intersect_sub8`.
- `src/rel_h6.cpp`: Kopie von `chatgpt-14-3-h5-saettigung/src/relations.cpp` mit `rem[14][8]` für Gewicht `m = 12`.
- `src/h6_sat_enum.cpp`: Exakter C++17-Aufzähler der gesättigten H6-Inaktivmodelle (`ρ′ = 0, κ₀ = 12, m ∈ {9, 10, 11, 12}, k ∈ {0, 1, 2}, j ∈ {13, 14}, b − j = 11, b ≤ 25, dim N_in ≤ 5`), ohne Auslassungen (`skipped_e = 0`).
- `src/h6_quot_s1.py`: Exakter H6-`s_* = 1`-Quotienten-Brent-Test (`j = 13, b = 24, d = 1`, Ranggrenze `6`, konservativer 2-Produkt-`Y`-Bündel-Relaxation) für alle `72` `u = 0, P ≠ Q`-Masken und die `468` repräsentativen `u = 1, θ = 2`-Masken (`δ ∈ {022, 112}`), samt Gegenproben `--no-target` und `--min-act`.
- `ref/`: Byteweise geprüfte Referenzdateien.

## Ausführen

```sh
taskset -c 0,1 sh erkundung/char2-allgemein/antigravity-14-3-h6-fuenf/run.sh
```

Zum Neuerzeugen der Referenzen:

```sh
taskset -c 0,1 sh erkundung/char2-allgemein/antigravity-14-3-h6-fuenf/run.sh --write-ref
```

Abhängigkeiten: `g++` (C++17), `python3` (Standardbibliothek), `taskset`, `cmp`, `grep`, `sed`, sowie lesend `../antigravity-14-3-h6-endrest/src/`, `../antigravity-14-3-h6-n-eins/src/`, `../opus-14-3-h6-budget/src/` und `../chatgpt-14-3-h5-saettigung/ref/`.
