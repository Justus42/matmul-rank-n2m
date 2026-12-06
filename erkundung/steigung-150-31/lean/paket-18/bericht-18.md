Außerhalb der Stufen, ungeprüft, kein Status.

# Bericht zu Lean-Paket 18: linearer Schnitt (N1) und Steigung 1647/340 über jedem Körper

**übernommen (Quelle)** — Grundlagen:
- Auftrag: `erkundung/steigung-150-31/auftrag-lean-1647-340.md`.
- Zweig: `claude/auftrag-lean-1647-340-glz5gs` von `main` (`d0c0d28`).
- Prosa: `erkundung/steigung-150-31/quadratisch/chatgpt-ecke-deltaA-vier.md`, §0 bis §5 und Anhang A, dazu die Lesenotiz `quadratisch/pruefung-antigravity-gegenlesung-ecke.md`.
- Vorlage: Paket 17 (`SlopeKappa.lean`, `ChallengeSlope40283.lean`, `SolutionSlope40283.lean`, `bericht-17.md`). Den Build-Abschnitt habe ich aus `bericht-14.md` übernommen.
- Keine Subagenten, keine Fremdmodelle.

## Ergebnis

**hergeleitet (Prosa)** — Die Ziele 2 bis 4 sind in Lean umgesetzt. Ziel 1 ist unten als Bestandsaufnahme beschrieben. Der Hauptsatz

```
theorem lower_bound_slope_1647_340 (K : Type u) [Field K] (m : ℕ) :
    1647 * m ≤ 340 * YangBounds.tensorRank K 3 2 m
```

ist ohne `sorry` und ohne Annahme an die Charakteristik übersetzt. Seine Axiome sind `[propext, Classical.choice, Quot.sound]`. Dasselbe gilt für `MatMulRank.rank_three_two_slope_1647_340` in `SolutionSlope1647340.lean`.

Kein Prosaschritt hat sich als falsch erwiesen. An einigen Stellen ist die Lean-Form schwächer als die Prosa oder anders aufgebaut; das steht im Abschnitt „Abweichungen“. Die wichtigste Abweichung: (N1) steht mit `d` statt `d_Ω`. Das Zertifikat (23) trägt trotzdem, weil die Zeile `d_Ω ≤ d` dann wegfällt.

## Ziel 1: Bestandsaufnahme

**übernommen (Quelle)** — Stand vor Paket 18, festgestellt per `grep` in `lean/` und in den Paketen 1 bis 17:

| Größe (Prosa) | vor Paket 18 | in Paket 18 |
|---|---|---|
| `U` | `R328.Usp` (Raum `K′ ∩ K_Ω`) | unverändert benutzt; `uU := finrank Usp` |
| `U_S` | nur als Term `S ⊓ Usp` in `finrank_S_inf_U_le` (`u_S ≤ g + 2d`) | `USp := subP1 … ⊓ Usp`, `uS := finrank USp` |
| `u`, `u_S` | keine Definition | `uU`, `uS` |
| `d_Ω` | fehlte | nicht definiert (siehe Abweichungen) |
| `q` | nur als Term in `omega_projection_bound` | `qOm := finrank ((KOn Ω).map P)` |
| `ℓ₀` | fehlte | nicht definiert (siehe Abweichungen) |
| `𝒟` | `R328.Dsp` | unverändert benutzt |
| `𝒟_S`, `D_S` | fehlten | `DS := Dsp ⊓ (S × ⊤)`, `dS := finrank DS` |
| `δ` | `R328.Gmap` (`(f, w) ↦ b₀f − w`) | unverändert benutzt |
| `𝓜` | fehlte | `Mcal := DS.map Gmap` |
| `a″_S` | fehlte | `aS := finrank (S ⊓ K′.comap (b₀·))` |

| Zeile | vor Paket 18 | in Paket 18 |
|---|---|---|
| `d_Ω ≤ d` | kein Satz | entfällt, weil `d_Ω` nicht vorkommt |
| `q ≤ g + d` | `omega_projection_bound` (Paket 13) | `qOm_le` (nur umbenannt) |
| `u + ν ≤ g + d_Ω + q` | kein Satz | `uU_add_nu_le`: `u + ν ≤ g + d + q` |
| `u_S ≤ u` | kein Satz | `uS_le_uU` |
| `u_S ≤ d + q` | kein Satz | `uS_add_nu_le`: `u_S + ν ≤ d + q` |

## Sätze

**übernommen (Quelle)** — Alle Sätze stehen in `paket-18/SlopePairSpace.lean` (732 Zeilen), Namensraum `YangBounds.Slope.Brent`, die letzten beiden in `YangBounds`. Die Datei importiert `YangBounds.SlopeKappa` aus Paket 17.

| Zeile | Name | Inhalt |
|---|---|---|
| 44 | `wOnH` | `w_λ` auf `H = f₀N` |
| 86 | `mixSyz` | gemischte Syzygie `(0, a₂h, −a₁h)` |
| 123 | `brentU_mix_eq` | `u(j) = a_λ u₂(h) − a₂ u_λ(h)` für `l 0 = 1` |
| 135 | `mixed_identity` | (10)/(14): `c₂u_λ = c_λu₂ + δ(u(j), q(j)) − b₀u(j) − a₂w_λ + a_λw₂` |
| 160–185 | `DS`, `dS`, `Mcal`, `aS`, `USp`, `uS`, `uU`, `qOm`, `Xcal` | Definitionen |
| 242 | `finrank_Mcal_add_aS` | `dim 𝓜 + a″_S = D_S` |
| 264 | `dS_le` | `D_S ≤ u + d + q` |
| 300 | `uU_le` | `u ≤ u_S + g` |
| 346 | `rE_le_aS` | (7): `R ≤ a″_S` |
| 363 | `le_dS` | `u + u_S + ν ≤ D_S` |
| 394 | `lift_mem` | (17): `c_ν c_λ h − c_ν u_λ(h) ∈ 𝓜 + a_λ𝓜` auf `W` mit `u_λ(h)|_Y = 0` |
| 410 | `c2_mem_Xcal` | (15): `c₂u_λ(h) ∈ 𝓜 + a_λ𝓜 + c_λU_S` |
| 451 | `N0_moving` | (N0): `2s + B + R + 2a″_S ≤ 3D_S + u_S + 3ν` |
| 612 | `N1_moving` | (N1): `2s + B + 3R ≤ 3g + 4u_S + 3d + 3q + 3ν` |
| 623 | `uU_add_nu_le` | `u + ν ≤ g + d + q` |
| 631 | `uS_add_nu_le` | `u_S + ν ≤ d + q` |
| 638 | `uS_le_uU` | `u_S ≤ u` |
| 642 | `qOm_le` | `q ≤ g + d` |
| 647 | `weighted_N2` | (N2): `15m + 28v + 131e + 53h* + 13R ≤ 68x` |
| 665 | `slope_1647_340_moving` | `1647m ≤ 340r` im bewegten Rahmen |
| 685 | `YangBounds.slope_1647_340_algorithm_length` | jede Länge `r` eines Algorithmus für `⟨3,2,m⟩` |
| 700 | `YangBounds.lower_bound_slope_1647_340` | Hauptsatz über jedem Körper |

Die Sätze ab Zeile 324 setzen den bewegten Rahmen voraus (`Moves alg M`, `Scaled M` über `RatFunc k`). Die Sätze davor gelten für jeden festen Rahmen über einem Körper `K`.

## Herleitung in Lean

**hergeleitet (Prosa)** — Gemischte Identität (§5.1, (10)/(14)):
- `mixSyz h` liegt in `J30`, weil `h`, `a₁h` und `a₂h` in `J` liegen (`mem_H_parts`).
- Daraus folgen `brentU_mix_eq` und `mixed_identity` als reine Ringidentitäten, jeweils mit `funext`, `simp only` und `ring`.
- Ψ und Ω kommen in der Identität nicht vor.
- Die zweite Richtung ist die Koordinatenrichtung `direction 1`. Die gute Richtung `l` aus `exists_good_direction` hat `l 0 = 1`.

**hergeleitet (Prosa)** — Paarraum und Kappen (§5.1, (7), (8)):
- `DS ⊓ ker δ` ist linear gleich `{f ∈ S : b₀f ∈ K′}`. Das zeigt `DS_inf_ker_eq`; dabei liegt `w = b₀f` in `K′` und hat `Y`-Rest null.
- Daraus folgt `dim 𝓜 + a″_S = D_S` per Rang-Nullität.
- `R ≤ a″_S`: Für `e ∈ E` ist `(u_λ(e), w_λ(e))` ein Paar in `DS ∩ ker δ` (`Gmap_pair`, `ψ(e) = 0`).
- `D_S ≤ u + d + q` (`dS_le`) folgt aus drei Rang-Nullitäts-Schritten:
  - Das Bild von `P ∘ δ` auf `DS` liegt in `P(K_Ω)`; das gibt `q`.
  - Der Kern, projiziert auf die erste Komponente, liegt in `S ⊓ L₀`; das gibt `d`, gezählt mit `finrank_S_inf_L0`.
  - Was danach bleibt, liegt in `0 × U`; das gibt `u`.
- `u ≤ u_S + g`: `U_S = S ⊓ U` hat in `U` höchstens Kodimension `g`.

**hergeleitet (Prosa)** — Die ν-Ersparnis kommt aus `le_dS`, die Abbildung `(f, w) ↦ f` gefolgt von der Einschränkung auf `Y`:
- Ihr Kern enthält `0 × U`.
- Der Kern der Einschränkung enthält `U_S`.
- Das Bild enthält den `Y`-Fehler von `u_λ`.

So ergibt sich `u + u_S + ν ≤ D_S`. Zusammen mit `D_S ≤ u + d + q` und `u ≤ u_S + g` folgen die Zeilen `u + ν ≤ g + d + q` und `u_S + ν ≤ d + q`.

**hergeleitet (Prosa)** — Hebekosten, Lift und Dimensionsrechnung (§5.2, §5.3, (13) bis (19)) im Beweis von `N0_moving`:
- Grassmann für das Bild von `h ↦ (u_λ(h), w_λ(h))` (Rang `B + R`, `rank_directional_H_eq`) und `U_S × 0` in `DS`. Der Schnitt besteht aus Bildern von `h` mit `w_λ(h) = 0`.
- Hebekosten (13): als Rang-Nullität auf `H₁ = ker w_λ ⊓ ker(Y∘u_λ)` und `H₂ = H₁ ⊓ ker(Y∘u₂)`. Jeder Schritt kostet höchstens `ν`; für `u₂` liefert das die dritte Bedingung von `GoodDirection`.
- (15)/(16): `c₂ u_λ(H₂) ⊆ X := 𝓜 + a_λ𝓜 + c_λU_S` (`c2_mem_Xcal`), also `dim(c₂U_S + X) − dim X` klein. Dabei gilt `dim X ≤ 2 dim 𝓜 + u_S`.
- (17)/(18): Statt `V₃` nehme ich `W′ = V₀H ⊓ ker(Y∘u_λ)`, mit Kodimension höchstens `ν` in `V₀H`.
- Auf `W′ × W′` ist `T(p) = c_λ(c_λp₁ + c₂p₂)` injektiv:
  - Auf `Ω` ist `c_λ` ungleich null (erste Bedingung von `GoodDirection`); außerhalb von `Ω` verschwinden alle `c_i`.
  - Also gilt `c_λp₁ + c₂p₂ = 0`, und `c_comb_injective` liefert `p = 0`.
- Das Bild von `T` liegt in `X + c₂U_S` (`lift_mem` mit `ν = λ` und mit `ν = direction 1`).
- Die Abrechnung schließt `omega`.

**hergeleitet (Prosa)** — (N1) folgt aus (N0), `R ≤ a″_S`, `D_S ≤ u + d + q` und `u ≤ u_S + g`. (N2) ist das Zertifikat (23) mit `d` an der Stelle von `d_Ω`, abgeschlossen mit `omega`. Benutzt werden diese Sätze aus Paket 17 und früher: `s_le_R43`, `kappa_add_two_T_le`, `finrank_V0_le_T_add_bE`, `rank_EE_le`, `bE_add_rE_le_nu`, `slope_dimension_identities`. Der Schluss auf `1647m ≤ 340r` und auf jeden Körper folgt wörtlich dem Muster von Paket 17: Basiswechsel nach `RatFunc K`, Streichen der Nullterme, Rahmen, bewegter Rahmen.

## Abweichungen von der Prosa

**offen** — Diese Abweichungen betreffen nur die Form. Ob jede davon der Prosa gleichwertig ist, prüft dieser Bericht nicht:
1. **`d` statt `d_Ω`.**
   - `d_Ω` und `ℓ₀` sind nicht definiert. Dafür bräuchte es eine Zählung über `|Y|` und die Zerlegung `F^Y = K′_Y + b₀K′_Y`, die es in Lean noch nicht gibt.
   - (N1) und die Zeile `u + ν ≤ g + d + q` stehen deshalb mit `d`. Wegen `d_Ω ≤ d` sind beide schwächer als in der Prosa.
   - Das Zertifikat (23) trägt trotzdem: Mit `d_Ω := d` wird die Zeile `d_Ω ≤ d` trivial, ihr Gewicht fällt weg, und alle übrigen Zeilen liegen als Sätze vor.
2. **Kappe (8) und `ν ≤ ℓ₀`.**
   - Kappe (8), `D_S ≤ g + u_S + d_Ω + q`, ist ersetzt durch `D_S ≤ u + d + q` und `u ≤ u_S + g`.
   - `ν ≤ ℓ₀` ist ersetzt durch `u + u_S + ν ≤ D_S` (`le_dS`).
3. **Hebekosten (13)** sind als Rang-Nullität über `H₁` und `H₂` formuliert, nicht über einen ausdrücklichen Lift `h_f`.
4. **`V₃` in (18)** ist ersetzt durch die Einschränkung von `W` auf `W′ = {u_λ|_Y = 0}`. Die Kosten sind dieselben, `2ν` in der Zählung von (19).
5. **`a″_S`** ist wie in der Prosa definiert. Die Gleichung `dim 𝓜 + a″_S = D_S` läuft über `DS ⊓ ker δ ≅ {f ∈ S : b₀f ∈ K′}`.

**offen** — Eine Beobachtung, nicht geprüft und nicht in Lean: Ein lineares Programm über die in Lean vorliegenden Zeilen, gerechnet im Notizordner der Sitzung mit `scipy`, ergab einen Wert über 1647/340. Ohne die ν-Ersparnis kam ein Wert unter 1647/340 heraus. Ich behaupte daraus nichts.

## Build, Axiome, Probe

**übernommen (Quelle)** — Toolchain `lean-4.36.0`, Mathlib wie in `lean/lake-manifest.json`, `lakefile.toml` unverändert. Nur für die Läufe kopierte ich nach `lean/`:
- die 17 Abhängigkeiten bis Paket 17: `SlopePolynomial`, `SlopeFrame`, `SlopeErrorSpace`, `SlopeMovingRelations1`, `SlopeDimensions` (aus `SlopeDimensionsIntegrated`), `SlopeBrentFixed`, `SlopeBrentMoving`, `SlopeQuadratic`, `SlopeQuadraticBound`, `SlopeGrowth`, `SlopeGrowthTwo`, `SlopeFiberK52`, `SlopeHasse`, `SlopeOmega`, `SlopeRestProfiles`, `SlopeTwentyOne`, `SlopeKappa`;
- `SlopePairSpace.lean` nach `lean/YangBounds/`;
- `ChallengeSlope1647340.lean` und `SolutionSlope1647340.lean` nach `lean/MatMulRank/`.

| Befehl (in `lean/`) | Exitcode | Dauer |
|---|---|---|
| `lake build YangBounds.SlopeKappa` (Abhängigkeiten) | 0 | etwa 2 min (Dauer nicht gemessen) |
| `timeout 1700 lake build YangBounds.SlopePairSpace MatMulRank.SolutionSlope1647340` (vorher `.lake/build/{lib/lean,ir}/YangBounds/SlopePairSpace.*` gelöscht) | 0 | 81 s, davon `Built YangBounds.SlopePairSpace (12s)` |
| `lake env lean MatMulRank/ChallengeSlope1647340.lean` | 0 | 2 s |
| `lake env lean MatMulRank/SolutionSlope1647340.lean` | 0 | 3 s |
| `lake env lean MatMulRank/<Probe>.lean` | 0 | 17 s |

Schluss der Bau-Ausgabe:

```
ℹ [5392/5433] Built YangBounds.SlopePairSpace (12s)
info: YangBounds/SlopePairSpace.lean:708:0: 'YangBounds.Slope.Brent.mixed_identity' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopePairSpace.lean:710:0: 'YangBounds.Slope.Brent.brentU_mix_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopePairSpace.lean:712:0: 'YangBounds.Slope.Brent.finrank_Mcal_add_aS' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopePairSpace.lean:714:0: 'YangBounds.Slope.Brent.dS_le' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopePairSpace.lean:716:0: 'YangBounds.Slope.Brent.uU_le' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopePairSpace.lean:718:0: 'YangBounds.Slope.Brent.rE_le_aS' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopePairSpace.lean:720:0: 'YangBounds.Slope.Brent.le_dS' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopePairSpace.lean:722:0: 'YangBounds.Slope.Brent.c2_mem_Xcal' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopePairSpace.lean:724:0: 'YangBounds.Slope.Brent.N0_moving' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopePairSpace.lean:726:0: 'YangBounds.Slope.Brent.N1_moving' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopePairSpace.lean:728:0: 'YangBounds.Slope.Brent.weighted_N2' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopePairSpace.lean:730:0: 'YangBounds.Slope.Brent.slope_1647_340_moving' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopePairSpace.lean:731:0: 'YangBounds.slope_1647_340_algorithm_length' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopePairSpace.lean:732:0: 'YangBounds.lower_bound_slope_1647_340' depends on axioms: [propext, Classical.choice, Quot.sound]
...
info: MatMulRank/SolutionSlope1647340.lean:22:0: MatMulRank.rank_three_two_slope_1647_340.{u} (K : Type u) [Field K] (m : ℕ) : 1647 * m ≤ 340 * MatMulRank.tensorRank K 3 2 m
info: MatMulRank/SolutionSlope1647340.lean:23:0: 'MatMulRank.rank_three_two_slope_1647_340' depends on axioms: [propext, Classical.choice, Quot.sound]
Build completed successfully (5433 jobs).
```

**übernommen (Quelle)** — Warnungen und Axiome:
- Die Bau-Ausgabe enthält keine Warnung zu `SlopePairSpace.lean` oder `SolutionSlope1647340.lean`. Die übrigen Warnungen (Linter, veraltete Namen) betreffen Dateien, die auf `main` unter `lean/` liegen.
- `SlopePairSpace.lean` hat 14 Zeilen mit `depends on axioms`, alle mit genau `[propext, Classical.choice, Quot.sound]`.
- `grep -nE "sorry|admit|native_decide|^axiom|opaque"` auf `SlopePairSpace.lean` und `SolutionSlope1647340.lean`: Exitcode 1, keine Treffer.
- Die Challenge enthält wie vorgesehen genau ein `sorry` (Zeile 52). Ihre Axiomzeile ist `[propext, sorryAx, Classical.choice, Quot.sound]`.

## Aussagen-Abgleich

**übernommen (Quelle)**:
- Aus den getrennten Läufen von Challenge und Solution habe ich die `#check`-Ausgabe herausgeschnitten, ohne Dateipräfix und ohne Axiomzeile. `cmp` endete mit Exitcode 0. Gemeinsame Ausgabe:

```
MatMulRank.rank_three_two_slope_1647_340.{u} (K : Type u) [Field K] (m : ℕ) :
  1647 * m ≤ 340 * MatMulRank.tensorRank K 3 2 m
```

- Ein zweiter Abgleich nahm die ganze Ausgabe der Challenge ohne die `sorry`-Warnung und strich `sorryAx, ` aus der Axiomzeile. Auch dieser Abgleich gegen die ganze Ausgabe der Solution endete mit Exitcode 0.
- Der Block von `-- BEGIN SHARED DEFINITIONS` bis `-- END SHARED DEFINITIONS` in `ChallengeSlope1647340.lean` ist bytegleich mit `lean/MatMulRank/Challenge.lean`, `lean/MatMulRank/Definitions.lean` und `paket-17/ChallengeSlope40283.lean` (`cmp`, je Exitcode 0). SHA-256 des Blocks ohne abschließenden Zeilenumbruch: `7403d8085c34213b33f9d9bd588a82d5aa64f251f2281188fb47f7e4035967de`, wie in den Berichten 14 und 17.

## Probe über ZMod 2 und ZMod 3

**übernommen (Quelle)** — Die Probedatei lag außerhalb des Repos im Notizordner der Sitzung. Zum Übersetzen habe ich sie kurz nach `lean/MatMulRank/` kopiert, mit `lake env lean` aus `lean/` übersetzt und danach gelöscht. Inhalt:
- `import MatMulRank.SolutionSlope1647340`, `import Mathlib.Algebra.Field.ZMod`;
- `example`: `MatMulRank.rank_three_two_slope_1647_340` für `ZMod 2` und für `ZMod 3`;
- `example : (2 : ZMod 2) = 0 := rfl`;
- `example`: `YangBounds.lower_bound_slope_1647_340 (ZMod 2) m`;
- `#check` für `N0_moving`, `weighted_N2` und `YangBounds.lower_bound_slope_1647_340 (ZMod 3)`.

Exitcode 0, 22 Ausgabezeilen ohne `error`, `warning` und `sorry`. SHA-256 der Probe: `b5293a54f33fa4d55d521e3d1aff4f62df87c181fb49b1a195a66f1378642b05`.

## Prüfsummen (SHA-256)

```
e5c637f5b255fdfac4da793fa62b169a0f0c67ac23d8c8c2589c8313cbc148c4  erkundung/steigung-150-31/lean/paket-18/SlopePairSpace.lean
79aaab311bce87a38a9b3bb7dd8839b259042d3ac0ebd1af03c97270d8db0e1f  erkundung/steigung-150-31/lean/paket-18/ChallengeSlope1647340.lean
89713093adb88702b7cb0c36ced81cfa87a1b78655feac4df3b9172bf7cbb00d  erkundung/steigung-150-31/lean/paket-18/SolutionSlope1647340.lean
```

## Aufräumen

**übernommen (Quelle)** — Ich habe die 20 Kopien unter `lean/` mit `cmp` gegen ihre Quellen geprüft (alle gleich) und gelöscht. `git status` zeigt unter `lean/` keine Änderung.

## Umgebung

**übernommen (Quelle)** — Der Download der Toolchain über `elan` scheiterte mit 403. Deshalb lud ich das Archiv `lean-4.36.0-linux` direkt von der Release-Seite, entpackte es mit Python-`zstandard` und band es mit `elan toolchain link` als `leanprover/lean4:v4.36.0` ein.

## Regelabweichung

**offen** — Der Betreff des ersten Commits lautet „Lean-Paket achtzehn: Paarraum D_S, gemischte Koszul-Identität und Abrechnung N0“. Er enthält ein Zahlwort und eine Ziffer. Das verletzt die Regel für Commit-Betreffe. Ohne Force-Push lässt sich das nicht mehr ändern. Die späteren Betreffe sind ohne Ziffern und Zahlwörter.

## Verbrauch

**übernommen (Quelle)** — Verbrauch:
- Keine Subagenten, keine Fremdmodell-Anfragen.
- Nach der Uhr des Containers lief ein Block von etwa 19:44 bis 20:15 UTC.
- Kein Lean-Lauf dauerte länger als 30 Minuten.
