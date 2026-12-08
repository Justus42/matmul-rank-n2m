Außerhalb der Stufen, ungeprüft, kein Status.

# Bericht zu Lean-Paket 21: konstante fehlerfreie Eingaben und Hasse-Lift (Probe für die Rückkehrkette)

**übernommen (Quelle)** — Grundlagen:
- Auftrag: `erkundung/steigung-150-31/auftrag-lean-paket-21-konstante-eingaben.md`, dazu die Nachricht von Justus in dieser Sitzung (lokaler Bau genügt, keine Subagenten, keine Fremdmodelle).
- Zweig: `claude/zen-thompson-ltlgft` von `main` (`640334a1c6df64143fda06dc60b769af3aeae880`).
- Gelesen: `CLAUDE.md`, `versuche/README.md` und die Ziel-Zeilen aller Dateien unter `versuche/`. Keine davon behandelt den konstanten Eingaberaum oder eine Lean-Fassung des Hasse-Lifts.
- Ebenfalls gelesen:
  - `erkundung/char2-allgemein/bauplan-rueckkehrkette.md`;
  - RET = `erkundung/char2-allgemein/chatgpt-diagonalkern-2.md` §1.1, §1.3, §2.1 und §2.2;
  - DK = `erkundung/char2-allgemein/chatgpt-diagonalkern.md` §1, §3.1 (nur die Definition von w), §3.2 und §3.3;
  - `erkundung/char2-allgemein/opus-gegenlesung-diagonalkern.md` §4;
  - `paket-20/bericht-20.md` und beide Lean-Dateien von Paket 20;
  - `lean/YangBounds/SlopeHasse.lean` ganz, dazu die Kopfsätze der benutzten Dateien unter `lean/YangBounds/` (unten).
- Nicht geöffnet: `pruefung-*.md`, `LOG.md`, `STATUS.md`, `erkundung/lage-n2m.md`, die Übergaben. Mir wurde nichts eingeblendet, was offenzulegen wäre.

## Ergebnis

**hergeleitet (Prosa)** — Alle vier Ziele sind in Lean umgesetzt:
- Die Datei baut lokal ohne `sorry`, ohne Fehler und ohne Warnung.
- Alle Sätze der Ziele 1 bis 4 hängen nur von `propext`, `Classical.choice` und `Quot.sound` ab.
- Ziel 2, die Machbarkeitsprobe, schloss im ersten Block. Die Abbruchregel kam nicht zur Anwendung.
- Ein Bau in GitHub Actions hat nicht stattgefunden, siehe „Offen“.

## Dateien

**übernommen (Quelle)** — Pfade relativ zu `erkundung/steigung-150-31/lean/paket-21/`.

| Datei | Modul beim Bau | Zeilen | Inhalt |
|---|---|---|---|
| `SlopeConstantInputs.lean` | `YangBounds.SlopeConstantInputs` | 1020 | Ziele 1 bis 4 |
| `bericht-21.md` | — | | dieser Bericht |

**übernommen (Quelle)** — Importe (beide öffentlich):
- `YangBounds.SlopeHasse` (auf `main` unter `lean/`);
- `YangBounds.SlopeSixtyThreeCharTwo`, die Datei aus Paket 20. Sie liegt nicht unter `lean/`. Für den Bau muss sie wie in Paket 20 mit `SlopeSixtyThree.lean` nach `lean/YangBounds/` kopiert werden.

Benutzt werden aus Paket 20 nur `DEprime`, `mem_DEprime`, `DEprime_le_DE`, `jDiag` und `brentU_jDiag_eq_zero`.

## Sätze mit Datei und Zeile

**übernommen (Quelle)** — Namensraum `YangBounds.Slope.Brent`, Datei `SlopeConstantInputs.lean`.

| Ziel | Satz oder Definition | Zeile | Inhalt |
|---|---|---:|---|
| 1 | `hasse_mulVec_const` | 60 | Matrix mit Einträgen in k vertauscht mit `hasse k n` |
| 1 | `hasse_comm_of_toMatrix'` | 68 | dasselbe für lineare Abbildungen mit konstanter Matrix |
| 2 | `phiMat`, `phiOm` | 197, 202 | F_Ω als konstante Matrix, Nenner je Stelle |
| 2 | `lamY` | 233 | der konstante Wert von aᵢ auf Y, gleiche Nennerwahl |
| 2 | `LiftSys` | 258 | das konstante Liftsystem für η = (ξ, ξ₁, ξ₂) |
| 2 | `E0`, `E0V` | 293, 298 | E₀ = E ∩ ker u₁ ∩ ker u₂, in H und in F^r |
| 2 | `mem_E0V_iff` | 440 | q_z ξ ∈ E₀ ⟺ ∃ η, η₀ = ξ ∧ `LiftSys` η |
| 2 | `liftSys_hasse` | 266 | `LiftSys` η ⟹ `LiftSys` (η^[n]) |
| 2 | `hasse_mem_E0V` | 533 | q_z ξ ∈ E₀ ⟹ q_z ξ^[n] ∈ E₀ |
| 2 | `liftSys_Q` | 541 | aus `LiftSys` folgen die Lifts q_z ηᵢ = aᵢ q_z η₀ |
| 3 | `D0`, `mem_D0` | 610, 612 | 𝒟₀ = 𝒟′ ∩ E₀³ |
| 3 | `sharp_mem_D0` | 761 | f ∈ 𝒟₀ ⟹ f^♯ ∈ 𝒟₀ (bei 2 = 0) |
| 4 | `Q0V` | 854 | 𝒬₀ = E₀ + a₁²E₀ + a₂²E₀ |
| 4 | `w_formula` | 860 | w(f) = Σ aᵢ² q_z ξᵢ^[2] (bei 2 = 0) |
| 4 | `w_mem_Q0V` | 919 | w(f) ∈ 𝒬₀ (bei 2 = 0) |
| 4 | `nabla_w` | 968 | w(f)^[1] + b₀·w(f) = w(f^♯) an jeder Stelle (bei 2 = 0) |

**übernommen (Quelle)** — Hilfssätze mit Zeile:
- Punktweise Algebra in einem beliebigen Körper: `input_point_iff` (85), `lift_point_omega_iff` (113), `lift_point_Y_iff` (135).
- Rahmen: `scaled_of_moves` (300), `a_mul_D` (308), `b_mul_D` (313), `mem_Y_of_not_mem_Om` (324), `c_eq_zero_of_mem_Y` (328), `aVec_eq_lamY` (341), `psi_eq_of_Q` (387), `uOnH_eq_of_Q` (394), `input_cond_iff` (410), `cond_point_iff` (419).
- Hasse: `hasse_algebraMap_mul` (43), `hasse_pLinear` (237), `hasse_qRaw` (242), `hasse_phiOm` (247), `hasse_one_z` (586), `hasse_two_z` (589), `hasse_two_mul_eq` (592), `hasse_one_sq_mul` (618), `hasse_two_sq_mul` (838), `hasse_one_shear` (846).
- Kette: `input_of_mem_E0V` (627), `brentU_jDiag_Y` (643), `D0_Y_eqs` (702), `D0_omega_eq` (729), `D_mul_w_omega` (937).

**übernommen (Quelle)** — Aussagen der Hauptsätze (Ausgabe von `#check` in der Probe, gekürzt um Namensräume und implizite Argumente):

```
hasse_mulVec_const (C : Matrix ι κ k) (n : ℕ) (x : κ → RatFunc k) (i : ι) :
  hasse k n ((C.map (algebraMap k (RatFunc k))).mulVec x i) =
    (C.map (algebraMap k (RatFunc k))).mulVec (fun j => hasse k n (x j)) i
mem_E0V_iff : Moves alg M → ∀ ξ, Q alg ξ ∈ E0V M ↔ ∃ η, η 0 = ξ ∧ LiftSys alg M η
liftSys_hasse : LiftSys alg M η → ∀ n, LiftSys alg M fun i => hv n (η i)
hasse_mem_E0V : Moves alg M → Q alg ξ ∈ E0V M → ∀ n, Q alg (hv n ξ) ∈ E0V M
sharp_mem_D0 : Moves alg M → 2 = 0 → f ∈ D0 M → (∀ i, ↑(f i) = Q alg (ξ i)) →
  ∃ g ∈ D0 M, ∀ i, ↑(g i) = Q alg (hv 1 (ξ i))
w_formula : Moves alg M → 2 = 0 → f ∈ D0 M → (∀ i, ↑(f i) = Q alg (ξ i)) →
  ∀ (hj : jDiag M f ∈ J30 M), brentQ M ⟨jDiag M f, hj⟩ =
    Q alg (hv 2 (ξ 0)) + aVec M 1 * aVec M 1 * Q alg (hv 2 (ξ 1)) + aVec M 2 * aVec M 2 * Q alg (hv 2 (ξ 2))
w_mem_Q0V : … → brentQ M ⟨jDiag M f, hj⟩ ∈ Q0V M
nabla_w : … → g ∈ D0 M → (∀ i, ↑(g i) = Q alg (hv 1 (ξ i))) → ∀ hj hjg t,
  hasse k 1 (brentQ M ⟨jDiag M f, hj⟩ t) + bVec M 0 t * brentQ M ⟨jDiag M f, hj⟩ t = brentQ M ⟨jDiag M g, hjg⟩ t
```

Dabei ist `hv n ξ` die koordinatenweise n-te Hasse-Ableitung (`dotL (hasseLinear k n) ξ` aus `SlopeHasse.lean`), `Q alg` ist q_z, `brentQ` ist w_B. Es gilt w(f) = w_B(j(f)) mit j(f) = `jDiag M f` = (f₀, a₁f₁, a₂f₂), wie in RET §1.3 und DK §3.1.

## Das Liftsystem in Lean (Ziel 2)

**hergeleitet (Prosa)** — Die Bedingungen von `LiftSys alg M η` für η = (η₀, η₁, η₂), mit φ = F_Ω(η₀):
- **auf Ω, für alle i:** p ηᵢ = Bᵢ φ und q_raw ηᵢ = −Aᵢ φ. Für i = 0 ist das (10) mit (11) aus DK §3.2, für i = 1, 2 sind es die Ω-Liftgleichungen.
- **auf Y, für alle i:** p ηᵢ = λᵢ p η₀ und q_raw ηᵢ = λᵢ q_raw η₀, mit λᵢ = `lamY` ∈ k. Das ist (12) aus DK §3.2.

**hergeleitet (Prosa)** — Alle Koeffizienten liegen in k. F_Ω ist `phiMat`, eine Matrix über k: an der Stelle t ist der Eintrag pⱼ(t)/B₀(t), wenn B₀(t) ≠ 0, sonst −qⱼ(t)/A₀(t). Das ist die Wahl des Nenners je Stelle aus DK §3.2 und der Gegenlesung §4. λᵢ trifft dieselbe Wahl. `liftSys_hasse` folgt deshalb unmittelbar aus Ziel 1: `hasse_pLinear`, `hasse_qRaw` und `hasse_phiOm` sind Anwendungen von `hasse_mulVec_const`.

**hergeleitet (Prosa)** — Beweis von `mem_E0V_iff`, je Stelle t:
- D(t) = A₀(t) + z B₀(t) ≠ 0 kommt aus `Moves`. Darum ist (A₀(t), B₀(t)) ≠ (0, 0) an jeder Stelle, nicht nur auf Ω.
- ψ(q_z ξ)(t) = 0 auf Ω ist nach Multiplikation mit D die Gleichung A₀ pξ + B₀ q_raw ξ = 0 (`input_point_iff`).
- u_i(q_z ξ) = 0 zusammen mit dem Lift q_z ξᵢ = aᵢ q_z ξ ist auf Ω äquivalent zu den Ω-Liftgleichungen (`lift_point_omega_iff`) und auf Y, wo cᵢ = 0 ist, zu den Y-Gleichungen (`lift_point_Y_iff`).
- Jede Stelle liegt in Ω oder in Y (`mem_Y_of_not_mem_Om`, aus `scaled_basics_gen`).
- Auf Y ist aᵢ(t) = λᵢ(t). Das leitet `aVec_eq_lamY` aus cᵢ(t) = 0 und D(t) ≠ 0 her: Aus cᵢ = 0 folgt A₀Bᵢ = AᵢB₀, und dann ist aᵢ = Bᵢ/B₀ oder Aᵢ/A₀.
- Die Lifts ξ₁, ξ₂ liefert J = Bild q_z (`moving_frame_coordinates`). Umgekehrt gibt `liftSys_Q` die Lifts zurück.

## Wo die Lean-Fassung von der Prosa abweicht

**hergeleitet (Prosa)** — Ziel 2:
- **Kein Raum G₀.** Lean bildet weder G₀ als k-Raum noch G₀ ⊗ F. An die Stelle tritt das Prädikat `LiftSys` mit konstanten Koeffizienten, und „alle Hasse-Ableitungen bleiben in G₀ ⊗ F“ ist `liftSys_hasse` bzw. `hasse_mem_E0V`. Die Aussage „Projektion eines konstanten Lösungsraums und Skalenerweiterung kommutieren“ (DK §3.2) wird nicht gebraucht.
- **Keine Charakteristikannahme.** Die Prosa setzt 2 = 0 und schreibt q_raw ξ = A₀φ und q_z ξ = Dφ. Lean behält die Vorzeichen: q_raw ξ = −A₀φ, q_z ξ = −Dφ, q_raw ξᵢ = −Aᵢφ. Bei 2 = 0 stimmt das mit der Prosa überein. `mem_E0V_iff` gilt damit über jedem Körper.
- **F_Ω an allen Stellen.** `phiOm` ist an jeder Stelle definiert. Benutzt wird es nur auf Ω.
- **Herkunft der Konstanz auf Y.** Die Prosa nimmt aᵢ|_Y konstant aus FE. Lean leitet es aus cᵢ = 0 auf Y und D ≠ 0 her (`aVec_eq_lamY`).
- **Eindeutigkeit der Lifts.** Sie wird nicht als eigener Satz gebraucht. Die Äquivalenz ist mit „es gibt Lifts“ formuliert.

**hergeleitet (Prosa)** — Ziel 3:
- 𝒟₀ ist `DEprime M ⊓ E₀³`. RET definiert 𝒟₀ = 𝒟 ∩ E₀³ mit dem 𝒟 aus RET (2), dort nur mit u₁(f₁)|_Ω = u₂(f₂)|_Ω = 0. Für Tripel mit Komponenten in E₀ verschwinden die vollen ersten Fehler ohnehin. Beide Schnitte haben dann dieselben Elemente. 𝒟 selbst ist in Lean nicht definiert, darum steht das nur in Prosa.
- f^♯ ist als Existenzaussage formuliert: Es gibt g ∈ 𝒟₀ mit gᵢ = q_z ξᵢ^[1]. Das Element von H³ ist durch seine Werte festgelegt.
- Der Beweis geht nicht über die vollständige Beschreibung von 𝒟₀ durch (4) und (5) als Äquivalenz. Er zeigt die Bedingungen von `DEprime` für g einzeln:
  - Diagonalrelation auf Ω: (4) als `D0_omega_eq`, dann `hasse_one_sq_mul` (bei 2 = 0 kennt (x²f)^[1] nur den Term x²f^[1]).
  - Diagonalrelation auf Y: die konstanten Gleichungen (5) in jeder Hasse-Ordnung (`D0_Y_eqs`).
  - u_B(j(g)) = 0: Auf Y ist u_B(j(g)) = Σ aᵢ² p ξᵢ^[1] (`brentU_jDiag_Y`), und das ist null nach (5). Auf Ω liefert es `brentU_jDiag_eq_zero` aus Paket 20 (Dreieckskopplung). Die Prosa nimmt dafür π(f₀) = b₀f₀ und π(aᵢfᵢ) = bᵢfᵢ auf Ω.

**hergeleitet (Prosa)** — Ziel 4:
- **(8) auf anderem Weg.** `w_formula` benutzt `second_hasse_relation` aus `SlopeHasse.lean`. Das ist die charakteristikfreie Identität w_B(j) = Σ aᵢ q_z ζᵢ^[2] − u_B(j′) für Koordinaten ζ von j mit u_B(j) = 0. Die Koordinaten von j(f) sind ζ₀ = ξ₀ und ζᵢ = Lift-Eingabe von ξᵢ in Richtung i. Wegen `liftSys_hasse` und `liftSys_Q` ist q_z ζᵢ^[n] = aᵢ q_z ξᵢ^[n]. Damit ist j′ = j(f^♯), und u_B(j(f^♯)) = 0 nach Ziel 3. Die Annahme 2 = 0 geht in (8) nur über Ziel 3 ein. Die Prosa leitet (8) aus der zweiten Gleichung von (6) und aus (5) her.
- **Die zweite Gleichung von (6)** steht in `D_mul_w_omega`: D·w(f) = Σ Bᵢ² F_Ω(ξᵢ) auf Ω. Das ist die Formel aus RET vor H1. Benutzt werden `hasse_two_sq_mul` und `hasse_one_shear` (Aᵢ(z)^[1] = Bᵢ).
- **∇ punktweise.** `nabla_w` sagt w(f)^[1] + b₀ w(f) = w(f^♯) an jeder Stelle t, mit ^[1] = `hasse k 1`. Das ist ∇h = h′ + b₀h aus RET mit der ersten Hasse-Ableitung als Ableitung. Beweis auf Ω: Leibnizregel für D·w(f), D^[1] = B₀, b₀D = B₀, Kürzen durch D. Auf Y sind beide Seiten null. Die Aussage H1 über Unterräume ist nicht formalisiert, wie verlangt.
- **Kopierte Hilfssätze.** Die Leibnizregel zweiter Ordnung und z^[1] = 1 stehen in `SlopeHasse.lean` nur `private` oder nur existenziell (`exists_hasse_pair`). Ich habe fünf private Sätze unter gestrichenem Namen als `private` kopiert, mit unveränderten Beweisen: `shiftRatFunc_algebraMap'`, `shiftRatFunc_z'`, `constantCoeff_shiftRatFunc'`, `hasse_zero'`, `hasse_two_mul'`. Daraus folgen `hasse_one_z`, `hasse_two_z`, `hasse_two_mul_eq`. Paket 20 ist mit privaten Sätzen aus `SlopeQuadratic.lean` ebenso verfahren. Die Dateien unter `lean/` blieben unberührt.

## Braucht die Kette G₀ über k?

**hergeleitet (Prosa)** — In den gelesenen Abschnitten braucht die Kette den Raum G₀ nur in der Form aus Ziel 1:
- In Ziel 2 genügt die Hasse-Stabilität des konstanten Systems (`liftSys_hasse`).
- In den Zielen 3 und 4 genügen die Hasse-Stabilität von E₀ (`hasse_mem_E0V`), die Konstanz von F_Ω (`hasse_phiOm`) und die Konstanz von λᵢ auf Y (`hasse_const_comb`).
- Eine Dimension über k, eine Basis von G₀ oder ein Tensorprodukt kommt in keinem Beweis vor.
- Das bestätigt §1 des Bauplans für die Pakete B: RET §2.1 und §2.2 sowie DK §3.2 und §3.3 zählen Dimensionen nur über F (r_w, r_H, a_*, Kodimensionen in E).

**offen** — RET §2.3 bis §6 habe ich nicht gelesen. Ob dort G₀ als Raum über k gebraucht wird, etwa für eine Zählung, ist nicht geprüft.

## Einschätzung des Aufwands für C bis E

**hergeleitet (Prosa)** — Einschätzung, nicht belegt:
- **C (KJ, (12), Abbildung aus Bauplan §2, H2).** Die punktweisen Bausteine liegen jetzt vor: `w_formula`, `nabla_w`, die Lifts, die Hasse-Regeln erster und zweiter Ordnung. Für den Schritt κ(w(f)) − w(f^♯) ∈ J fehlt noch (9), also ∇h = q_z η′ + κ(h) für h = q_z η ∈ H. Das ist eine Rechnung der Art von `nabla_w`, mit q_z′ = −p. q_z η′ ∈ J gilt, weil J das Bild von q_z ist. KJ braucht Θ, Z ∩ K′ = 0 und die c-Paar-Injektivität. Diese liegen in der Bibliothek zum Teil vor (`c_comb_injective`). Dazu kommt das Dimensionsargument r_H ≤ dim((ℳ + J)/J) ≤ r_w − r_H. (12) habe ich nicht gelesen. Schätzung: ein bis zwei Sitzungen wie diese.
- **D ((15) bis (19), RET0).** Nicht gelesen. Ich kann den Umfang nicht belastbar schätzen. Grobe Schätzung: zwei Sitzungen.
- **E ((20) bis (22) mit 𝒟′, Einlösen der Annahme aus Paket 20, Endsatz, Aussagen-Datei, Comparator).** Der Anschluss an `weighted_Z63_two` aus Paket 20 ist vorbereitet, weil 𝒟₀ dort auf `DEprime` aufsetzt. Schätzung: ein bis zwei Sitzungen.

**hergeleitet (Prosa)** — Der größte Posten nach dem Bauplan war der konstante Eingaberaum. Er hat hier ohne Tensorprodukt und ohne Dimensionszählung über k geschlossen. Das Risiko liegt danach eher in D, das ich nicht kenne.

## Build

**übernommen (Quelle)** — Umgebung:
- `Lean (version 4.36.0, x86_64-unknown-linux-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)`.
- Mathlib wie in `lean/lake-manifest.json`. `lakefile.toml`, `lake-manifest.json` und `lean-toolchain` blieben unverändert.
- elan kam über `elan-init.sh` von `raw.githubusercontent.com`, ohne Standard-Toolchain. `lean-4.36.0-linux.tar.zst` kam von der GitHub-Release-Seite, entpackt mit Python-`zstandard`, eingebunden mit `elan toolchain link`. `lake exe cache get` lief in 56 s.

**übernommen (Quelle)** — Nur für die Läufe kopierte ich nach `lean/YangBounds/`:
- `paket-20/SlopeSixtyThree.lean` und `paket-20/SlopeSixtyThreeCharTwo.lean` unter gleichem Namen;
- `paket-21/SlopeConstantInputs.lean` unter gleichem Namen.

Keine der drei Zieldateien gab es vorher. Danach:
- alle drei Kopien mit `cmp` gegen die Quellen geprüft (gleich) und gelöscht;
- die erzeugten Bauergebnisse zu `SlopeConstantInputs*` und `SlopeSixtyThree*` unter `lean/.lake/build/` gelöscht;
- `git status --porcelain` zeigte nur `?? erkundung/steigung-150-31/lean/paket-21/`.

**übernommen (Quelle)** — Schlusslauf, nach Löschen der Bauergebnisse von `SlopeConstantInputs`:

| Befehl (in `lean/`) | Exitcode | Dauer (real) |
|---|---|---|
| `timeout 1700 lake build YangBounds.SlopeConstantInputs` | 0 | 6,9 s |
| `lake env lean <Notiz>/Probe21.lean` | 0 | 2,1 s |

Davor lief einmal der Bau der Abhängigkeiten aus dem Cache, unter 3 min. `<Notiz>` ist der Notizordner der Sitzung außerhalb des Repos. Auszug der Ausgabe des Schlusslaufs:

```
ℹ [5406/5407] Built YangBounds.SlopeConstantInputs (5.4s)
info: YangBounds/SlopeConstantInputs.lean:1012:0: 'YangBounds.Slope.Brent.hasse_mulVec_const' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopeConstantInputs.lean:1013:0: 'YangBounds.Slope.Brent.hasse_comm_of_toMatrix'' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopeConstantInputs.lean:1014:0: 'YangBounds.Slope.Brent.liftSys_hasse' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopeConstantInputs.lean:1015:0: 'YangBounds.Slope.Brent.mem_E0V_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopeConstantInputs.lean:1016:0: 'YangBounds.Slope.Brent.hasse_mem_E0V' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopeConstantInputs.lean:1017:0: 'YangBounds.Slope.Brent.sharp_mem_D0' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopeConstantInputs.lean:1018:0: 'YangBounds.Slope.Brent.w_formula' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopeConstantInputs.lean:1019:0: 'YangBounds.Slope.Brent.w_mem_Q0V' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopeConstantInputs.lean:1020:0: 'YangBounds.Slope.Brent.nabla_w' depends on axioms: [propext, Classical.choice, Quot.sound]
Build completed successfully (5407 jobs).
```

**übernommen (Quelle)** — Zur neuen Datei gibt die Ausgabe weder `error` noch `warning` aus. `grep -nE "sorry|admit|native_decide|^axiom|opaque"` auf die Datei hat keinen Treffer.

## Probe

**übernommen (Quelle)** — `Probe21.lean` im Notizordner (SHA-256 `21186bf392c0e0a8eaa8205823f0696b33f25261871115e4796b187f599b5cba`):

```lean
import YangBounds.SlopeConstantInputs

open YangBounds.Slope.Brent

#check @hasse_mulVec_const
-- … `#check` der neun Hauptsätze, Ausgabe oben unter „Sätze“ …

#print axioms hasse_mulVec_const
-- … `#print axioms` derselben neun Sätze …
```

Exitcode 0, ohne `error`, `warning` und `sorry`.

## Axiome

**übernommen (Quelle)** — Ausgabe der Probe:

```
'YangBounds.Slope.Brent.hasse_mulVec_const' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.hasse_comm_of_toMatrix'' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.mem_E0V_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.liftSys_hasse' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.hasse_mem_E0V' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.sharp_mem_D0' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.w_formula' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.w_mem_Q0V' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.nabla_w' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## Prüfsummen (SHA-256)

```
22f872d2b144f3aeab6e165364385d979e8588ed13d0c3e0e54dfbdaeaf9b4a7  erkundung/steigung-150-31/lean/paket-21/SlopeConstantInputs.lean
```

## Offen

**offen** — Diese Punkte bleiben:
- **Build in Actions.** `lean-project.yml` baut nur `lean/`. Die Datei aus `paket-21/` und ihre Abhängigkeit aus `paket-20/` kommen darin nicht vor. Gebaut ist nur lokal in dieser Sitzung.
- **Verwendung von G₀ in RET §2.3 bis §6** ist nicht geprüft (siehe oben).
- **Die neuen Sätze sind ungeprüft.** Kein Prüfer nach Abschnitt 5 des Protokolls hat sie nachvollzogen. Die Aussagen sind gegen RET §2.1 nur von mir abgeglichen.

## Verbrauch

**übernommen (Quelle)** — Keine Subagenten, keine Fremdmodell-Anfragen. Ein Block nach der Uhr des Containers. Der erste Zeitstempel (Einrichtung der Toolchain) war 08:28 UTC, der Schlusslauf lief gegen 08:49 UTC. Das Lesen davor dauerte etwa zehn Minuten und ist nicht gestempelt. Kein einzelner Lean-Lauf dauerte länger als 3 Minuten.
