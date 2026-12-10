Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `chatgpt-a9-fe-rechtfertigung.md`, mit Fund im Lean-Hauptbaum

ChatGPT zum Auftrag `auftrag-chatgpt-a9-fe-rechtfertigung.md`. Abgelegt unverändert (SHA-256 beginnt mit `8d9b0ff0d0415eb5`), Lesestand `a1839d6`.

**übernommen (Quelle)** —
- SC und FE als geometrische Arbeitsdefinition: SC heißt a₀ = 1; FE₁ heißt, dass sich keine Ω- und keine Y-Stelle einen a-Punkt teilen; FE₂ heißt, dass auf jeder Ω-Faser die normierten α gleich sind.
- **FE₁ und FE₂ folgen aus einer gemeinsamen transzendenten Scherung** (a, b) ↦ (a + zb, b), über das äußere Produkt linearer Vektorpolynome, auch in Charakteristik 2.
- Rahmendimensionen übertragen sich über den Automorphismus z ↦ z + w; Blockzerlegung und Unisolvenz bleiben erhalten.
- **Offen bei ChatGPT:** die Quellenbrücke zu P11, also ob dessen FE dasselbe ist.

**gerechnet (Programm), vom Begleitchat nachgeschlagen im Lean-Hauptbaum `lean/YangBounds/`** — Die Brücke steht dort:
- `K327Defs.lean`, Z. 53–84: `Scaled` (SC) ist α_t(e₀₀) = 1. `FiberProp` (FE) heißt: Zwei Indizes mit gleichem a-Punkt haben gleiche Formen α_t, oder beide haben Rang 1. Das ist **genau** FE₁ und FE₂ aus ChatGPTs Arbeitsdefinition.
- `R328Frame.lean`, `frame_b0` (L-10): Über einem unendlichen Körper gibt jeder Algorithmus der Länge r für ⟨3,2,m⟩ ohne Nullformen einen der Länge r mit SC, SN2, FE und FB. Ein Spezialfall für m = 7 steht in `K327Frame.lean` (G-28).
- `SlopeFrame.lean`, `exists_moving_frame` (S-05): Basiswechsel, Scherung mit z und Skalierung liefern den bewegten Rahmen M mit `Scaled M` und `Moves alg M`.
- `SlopeFiberK52.lean`, `moving_fiberProp`: FE überträgt sich auf den bewegten Rahmen.
- `SlopeHasse.lean`, `zero_d_s_eq_zero` (**P11**): verlangt genau `Moves alg M`, `Scaled M` und `FiberProp M`. So verwendet etwa in `SlopeRestProfiles.lean`, `exclude_short_scaled_seventeen`.

**hergeleitet (Prosa)** —
- FE ist damit **keine Annahme**. Es ist ohne Verlust der Allgemeinheit herstellbar, und die Kette bis P11 liegt im Lean-Hauptbaum vor. Gelesen wurden nur Aussagen und Definitionen, nicht die Beweise; den Kernel-Lauf und den Status nach Abschnitt 5 hat der Begleitchat nicht festgestellt.
- ChatGPTs Prosa-Herleitung von FE₁ und FE₂ ist die geometrische Version davon und deckt sich mit der Lean-Definition.
- **Folge:** Die Eindeutigkeit des Profils A₉ bei m = 9 hängt nicht an einer offenen Annahme, sondern an P11, und das ist in Lean. Das Profil (3,1,0,0,0,4,1) fällt über `d = 0 → s = 0`; der Rest dieses Filters ist Arithmetik. Damit ist die verdächtigste Rahmenannahme der A₉-Kette geschlossen, soweit der Lean-Hauptbaum reicht.
- Die SC/FE-Kürzel in den Prosatexten sollten künftig auf `K327Defs.lean` verweisen.

**offen** — Abgleich, ob der Prosarahmen der A-Familie genau `Moves`/`Scaled`/`FiberProp` benutzt (Notation a, b, z, Normierung); Wegdatei §3 entsprechend anpassen.
