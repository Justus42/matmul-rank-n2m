# V-E11C-LEAN – E₁₁ über F₂ in Lean: CrossY im Fall k = 10 durch Punktzählung; der binäre Rahmen trägt E₁₁ gar nicht

- **Ziel (offen):** `Slope.Binary.NoProfile11 (ZMod 2) Slope.Binary.profileE11` in Lean, außerhalb der Stufen. Fünfter Abschnitt: `CrossY` im Fall (k, L, u) = (10, 18, 2), dann Astra §4 (`erkundung/a10-a12/codex-astra-e11-c12-f2.md`). Auftrag `erkundung/char2-allgemein/auftrag-opus-lean-e11-crossy.md`, Bericht `erkundung/char2-allgemein/opus-lean-e11-crossy.md`.
- **Erreicht (hergeleitet, in Lean, ohne `sorry`):** Paket `erkundung/char2-allgemein/lean/paket-e11-crossy/`.
  - Auf Y hat a nur die vier Werte (1, x, y). Daher gilt dim (HP₂)_Y ≤ Σ_P dim H_{Y_P} ≤ 16 (`finrank_HP2_Y_le`).
  - (10, 18, 2): 16 ≤ dim (HP₂)_Y erzwingt H → H_{Y_P} injektiv, also keine lineare Relation auf H, Widerspruch (`k10_false`). Damit gilt `CrossY` leer (`crossY_k10`) und nur (11, 21) bleibt (`e11_k11`).
  - (11, 21): 19 ≤ L − u ≤ dim (HP₂)_Y ≤ 16, Widerspruch (`k11_false`). Zusammen `e11_false`, `e11_false_F2`.
- **Woran es hängt:** Am Rahmen, nicht an der Mathematik. Die E₁₁-Kette (`paket-e11-kubik`, `paket-e11-k-zehn`, dieses Paket) arbeitet mit `alg` über einem binären Körper und `Moves`. Dort sind ihre Voraussetzungen zusammen unerfüllbar. `NoProfile11 (ZMod 2)` quantifiziert über `alg` über `RatFunc (ZMod 2)` mit `BinaryFrame` (Basiswechsel S, T). Dort sind auf Y bis zu sieben Punkte möglich, und die Zählung greift nicht: 7 · 4 = 28 liegt über 16 und über 20. Ob sich `NoProfile11` auf den binären Rahmen zurückführen lässt, ist nicht geprüft.
- **Was hilft (hergeleitet):**
  - `map_onSet_mulP1_le`: An Stellen, wo a ein konstanter Vektor ist, gilt (W·P₁)|_X ⊆ W|_X. Das gilt für jeden Punkt, nicht nur für binäre.
  - `Tsp_eq_bot_of_inj`: Injektivität an drei Punkten in allgemeiner Lage tötet jede lineare Relation.
  - Vor weiteren Lean-Abschnitten zu Astra §§3–6 den Rahmen klären. Im Rahmen mit sieben Punkten sind `hbin` und `a_binary_on_Y` durch „binär bis auf gemeinsamen Basiswechsel“ zu ersetzen.
- **Technisches:** `Ysub` ist im Hauptbaum belegt. `Finset.filter` über Körpergleichheit braucht `open Classical in`. Eine `def` im Modulsystem nimmt nur Abschnittsvariablen aus der Signatur auf. `set` kürzt später erzeugte Hypothesen nicht, dann sieht `omega` verschiedene Atome.
- **Runde und Datum:** Auftragsnummer `opus-lean-e11-crossy`, 21.12.2026.
