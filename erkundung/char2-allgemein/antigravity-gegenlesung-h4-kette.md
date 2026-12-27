Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung der ersten vier H4-Berichte von Dot

Antigravity (Gemini 4 Helium), 27.12.2026. Auftrag `antigravity-gegenlesung-h4-kette` (`erkundung/char2-allgemein/auftrag-antigravity-gegenlesung-h4-kette.md`). Lesestand: `main` bei `c735d1d` (Merge #2145). Keine Fremdmodelle, keine Subagenten.

## Teil 1: Urteil

| Punkt | Bericht / Gegenstand | Urteil | Kernbefund |
|---|---|---|---|
| **(a)** | `chatgpt-14-3-h4-rest.md` | **trägt mit Präzisierung** | Reduktion 196 → 8 Masken (8 336 → 256 Zweige) vollständig und ohne Ausschluss aus Suchgrenzen (`price-fast`, `joint`, `refine`, `raw`, `fixed` ohne `LIMIT`). Einzelgruppenpreis, formale Relationen (`relorient.cpp`), Farbpreis `D` und `KMfit` sind notwendige Bedingungen. Präzisierungen zu `k_H = 12`, `PP.n ≥ 20` und der Abhängigkeit von Satz D (mindestens sechs Fano-Geraden). |
| **(b)** | `chatgpt-14-3-h4-transporter.md` | **trägt mit Präzisierung** | Für alle 39 Vertreter (alle 8 Masken, alle 256 Zweige) ist `dim ker ℰ = 1` (aus `-rest`) und dieselbe kanonische Bildlage `U = (A ⊗ M) ⊕ ⟨4 ⊗ 1⟩` mit `M = ⟨3, 4, 8, 16⟩` erzwungen. Die Keilkarte `1 ↦ η, 2 ↦ η+γ, 3 ↦ γ` gilt (mit `η = 1, γ = 3`, eindeutig bis `η ↦ η + γ`, was `U`, `η_X` und die Schleife über alle `m ∈ M` invariant lässt). Präzisierung zu `Frank3(U)` (Transzendenz von `z` bzw. `span_F(U) ∩ (A_F ⊗ F·1) = span_F(C)` implizit). |
| **(c)** | `chatgpt-14-3-h4-gruppencode.md` | **trägt mit Präzisierung** | Der Kern `K₃,₂` (§2), die Reduktion auf 31 Koeffizientenkerne, die scherungsfreie Eindeutigkeit des Rohlifts und der Brent-Oberraumtest der gemeinsamen affinen Lösungsmenge (38 768 Räume, alle negativ) schließen die 36 asymmetrischen Neunerzweige ohne Suchgrenze aus. Restzählung 220 Zweige, 33 Graphen, 1 075 `qregister`-Zeilen stimmt. Kleine Präzisierung zur fest einkodierten Graph-ID-Weitergabe in `brentlift.cpp`. |
| **(d)** | `chatgpt-14-3-h4-klebung.md` | **trägt** | Klebung über `φ(γ) = 0` und `φ(γ) = 1`, gemeinsamer Slotvektor `m ∈ M`, disjunkte `γ`-Zeugen an `p = 5, 6` in Farbe 2 und gemeinsamer Bildtest (`rawlift.h`) erfassen alle 75 408 Code-`γ`-`m`-Wahlen ohne `CAP` (`dead 75408, solved 0, capped 0`) und alle 25 080 gelabelten Modelle ohne Bildlösung. Alle 172 symmetrischen Neunerzweige (23 Graphen) fallen. Rest 48 Zweige, 10 Graphen, 1 036 `qregister`-Zeilen (6 542 `η`-Modelle) stimmt. |
| **(e)** | Vertreterzuordnung über alle vier Berichte | **trägt** | Bytegleiche SHA256-Übereinstimmung aller übergebenen Registerdateien (`R → T → G → K`). Lückenlose Abdeckung: 532 → 83 → 39 Vertreter → 256 Zweige → 220 Zweige → 48 Zweige; Graphinklusion `K(10) ⊂ G(33) ⊂ T(69)`. `rep.py` nutzt eine echte Symmetrie (Stabilisator von `P=1, Q=2` wirkt transitiv auf `(d₁, d₂) ∈ {0,1}²`). |
| **(f)** | Kodierung (Stichprobe) | **trägt mit Präzisierung** | 25 Quelldateien und zentrale Referenzausgaben zeilenweise kontrolliert und durch unabhängige Python-Stichproben nachgerechnet. Keine ergebniswirksamen Fehler gefunden; zwei harmlose Code-Überreste (`single.cpp`, `group9.cpp`) und eine reproduktionsrelevante Vorfilter-Konstante (`brentlift.cpp`). |

**Gesamturteil (übernommen/nachgerechnet relativ zu den Eingängen):** Alle vier Berichte tragen innerhalb ihrer deklarierten Eingänge; es wurde keine Lücke und kein Gegenbeispiel gefunden. Die vollständigen C++17-Replays (`run.sh`) habe ich in dieser Sitzung nicht neu gestartet; alle referenzierten C++-Ausgaben sind als gespeichert **übernommen**, während die Registerübergänge, Hashketten, Dimensions-/Basisbehauptungen und Gruppenaktionen unabhängig in Python **nachgerechnet** wurden.

### Stand der Eingänge in `erkundung/stand.yml`

**Übernommen** (aus `erkundung/stand.yml` bei `c735d1d`):
- Marke **`gegengelesen`**: `f2-14-3-normalendirektheit` (Sätze A, B; Opus #2076), `f2-14-3-h4` (Opus #2086), `f2-satz-k-d-allgemein` (Satz K, Satz D, K4; Antigravity Helium #2093), `f2-theta-zwei-laenge` (Antigravity Helium #2106), `f2-14-3-theta-zwei-binaer` (Satz L; Antigravity Helium #2106), `f2-14-3-h4-nichtbinaer` (Antigravity Helium #2112), `f2-saettigungsstarre` (Antigravity Helium #2126, gelesen Opus #2131), sowie die vier H5-Berichte `f2-14-3-h5-nichtbinaer`, `-rest`, `-saettigung`, `-ungesaettigt` (alle Opus #2123).
- Marke **`prosa` (noch nicht gegengelesen)**: `f2-theta-zwei-werkzeuge` (`opus-theta-zwei-allgemein.md`, u. a. KV, KM, Q, N) und `f2-theta-zwei-laenge-opus` (`opus-theta-zwei-laenge.md`, Paketgeometrie). Ebenso tragen die vier hier gelesenen H4-Berichte in `stand.yml` noch die Marke `prosa`.

Die in den Berichten benutzte Annahme `(IH₁₄)` (für Breiten `q* < 14`: `R₂(1) = 6`, `R₂(2) = 11`, sonst `≥ 5q*`) ist **übernommen**; `R₂(14) = 70` wird nirgends verwendet.

---

### (a) `chatgpt-14-3-h4-rest.md` — Reduktion 196 → 8 Masken

**Urteil: trägt mit Präzisierung.**

1. **Zwei Paketgleichungen und Skalarprüfung (§§1–2.1).**
   - **Hergeleitet:** In `scalar.cpp` kodiert `prod(p,q,x,y)` die vier Blöcke `(p⊗x, p⊗y, q⊗x, q⊗y)` mit `τ(a⊗v) = (0, a⊗v, a⊗v, 0)` (in `B.has(a*72)` mit `72 = 8 + 64`). Für alle drei Farben `c ∈ {0,1,2}` bildet `pairprod(B,c,p)` genau die beiden reinen Paarprodukte mit sichtbarem `ℓ_c ⊗ v_c = p ⊗ 1` und verschwindenden übrigen Komponenten (z. B. `c=0`: `b(p,0;1,1)` und `b(p,p;1,0)`, Summe `τ(p)`). `pack(B,p,r)` liefert genau die drei Paket-`Y`-Repräsentanten `b(0,p;r₁+r₂,r₁)`, `b(p,0;r₀,r₀+r₂)`, `b(p,p;r₀,r₁)` modulo reiner Paarprodukte.
   - **Hergeleitet:** Der Einzelgruppenpreis (`single.cpp`) ist exakt und notwendig: Sieht ein Skalarschnitt nur eine einzige Farb-Punkt-Gruppe `(c₀, pt)`, sind zwei der drei Farben null, sodass die beiden zugehörigen Bits aus `(x, y, x+y)` durch `(L)` eindeutig festgelegt sind (in `single.cpp` durch `assert(++num == 1)` geprüft) und damit beide Bits `(x, y)` bestimmt sind. Statt eines Oberraums darf deshalb die exakte Produktliste gegen `τ(A)` geprüft werden. Weil eine lineare Abbildung `L → F₂⁶` eines Teilraums `L` von Skalaren auf `Z` (mit Träger ausschließlich in `(c₀, pt)`) nur zulässige Nichtnullmuster treffen darf und `single.out` in allen 764 erlaubten Einzeltypen höchstens ein solches Muster meldet (`slot.py` prüft `all(x[2:] == (1, 1))`), folgt `dim L ≤ 1` (bzw. `0` für verbotene Gruppen).
   - **Hergeleitet:** Daraus folgen die Spaltenschranken in `slot.py` für die `δ_*`-zeilige Relationsmatrix: höchstens eine Nullspalte (nur Einzeltyp), keine doppelte Nichtnullspalte außer beim Einzeltyp, kein gleichzeitiges Auftreten einer Nullspalte und eines Doppels desselben Einzeltyps (`not z or q.count(z[0]) <= 1` bei `δ_* = 1`), sowie die konservative Obergrenze `(2^{δ_*} − 1)·cm + len(ss)` für `δ_* ≥ 2`.

2. **Formale Gruppenrelationen und Ausschluss des Zehnerrands (§2.2).**
   - **Hergeleitet / übernommen:** `relorient.cpp` prüft Gewichte `9` und `10` mit formalen `2m`-Variablen (`graw[j] ^= (1|2|3) << 2i`), voller `K4`-Unabhängigkeit (`F.r - rr == n`) und Ausschluss von Singleton-Gruppen (`one > rem[j+1][x]`). Die Beschränkung `s.size() < 6` nutzt Schritt 2 aus Satz D (`opus-satz-k-d-allgemein.md` §3.3, Zeilen 235–244), der für **jedes** Gewicht `≥ 1` gilt (nicht nur `n ≤ 8`). Bei gleichen aufeinanderfolgenden Geraden `ls[j] == ls[j-1]` ist `o >= prev` eine zulässige Symmetriereduktion.
   - **Nachgerechnet (aus `ref/rel9.out`, `ref/rel10.out`):** `v9 = 9` (6 Muster), `v10 = 11` (36 Muster). In `slot.py` ergibt `jmax = max(v10, v9+2) = 11` für `κ₀ = 10` (wegen `g = 9`, `b = j + 9 ≤ 20`, `s_* = 23 − b ≥ 3`, aber `δ_* = 0` erzwingt `s_* ≤ 1`). Bei `κ₀ = 9` mit Gruppenrelation (`g = 8, jmax = 9`): `t = 9 ⇒ δ_* = 0, s_* ≥ 5` (unmöglich); `t = 8 ⇒ δ_* = 1, s_* ≥ 6` (unmöglich, weil die zulässige `δ_* = 1`-Multimenge mit den obigen Multiplizitätsgrenzen höchstens 5 Slots hat). **Nachgerechnet** an `ref/slot-rest.jsonl`: 0 Zweige mit `κ₀ = 10`, 0 Zweige mit `(κ₀ = 9, g = 8)`, 0 Zweige mit sortiertem `β = (6,6,11)`; es verbleiben 3 220 Zweige auf 108 Masken.

3. **Farbpreis `D`, `KMfit` und Abwesenheit von Suchgrenzen (§§3–6).**
   - **Hergeleitet:** In `fit.hpp` wird `C = U ∩ (A ⊗ H)` der Dimension `5 − k` vollständig aufgezählt (`sub6(5-k)`). `W[f]` sammelt genau die Defekte derjenigen aktiven Schlüssel, bei denen genau eine Farbe in `ker f` liegt (`n == 1`). Die Bedingungen `C + Δ_4 = A ⊗ H` (da `f = 4` der Annullator von `⟨P, Q⟩ = ⟨1, 2⟩` ist), `A ⊗ f(C) ⊆ C + Δ_f`, die linearen Signaturgleichungen `(KMfit)` in den 54 Bits (`U = __uint128_t`, RHS in Bit 54 wird erst nach vollständiger Elimination von Bits `0..53` geprüft) und die Einbettung der beobachteten Bildrechte sind sämtlich notwendig und ohne Abschneidung kodiert.
   - **Nachgerechnet (aus `ref/price-fast.out`, `joint.out`, `refine.out`, `raw.out`, `fixed.out`):** In allen fünf Entscheidungsdateien kommen ausschließlich `PASS` und `OUT` vor, kein einziges `LIMIT`: `price-fast` (4 260 `PASS`, 1 288 `OUT`), `joint` (780 `PASS`, 3 480 `OUT`), `refine` (81 `PASS`, 332 `OUT`), `raw` (69 `PASS`, 240 `OUT`), `fixed` (4 `PASS`, 84 `OUT`). Der dokumentierte `LIMIT`-Lauf (`fixedexact-diagnostic.out`, 201 Knoten) wird nirgends für einen Ausschluss verwendet.
   - **Präzisierungen:**
     1. In `planepilot.py` / `fastU.cpp` wird der reine Tensorpreis `PP.n ≥ 23 − 3 = 20` mittels `p ⊗ p ⊗ ν` in `A ⊗ A ⊗ N` getestet. **Hergeleitet:** Da `B_c ⊂ A ⊗ A ⊗ X` von `p ⊗ p ⊗ W_{c,p}` aufgespannt wird (`dim B = 23`), tötet `id_A ⊗ id_A ⊗ ℰ` wegen `f₁ ≤ 1` und `dim ker ℰ = 1` sogar höchstens eine Dimension (Mindestrang 22); die benutzte Schranke `20` ist damit sicher konservativ. Auf dem kanonischen `U` ist dieser Rang unabhängig **nachgerechnet**: `25`.
     2. In `single.cpp` Zeile 15 steht eine unbenutzte Variable (`space=0; for(int r:good) space|=1;`), ohne Wirkung auf `uint64_t G` und das Ergebnis.
     3. Die vollständige Reduktion in `slot.py` hängt an den oben gelisteten Eingängen, insbesondere Satz D (`≥ 6` Geraden), `(IH₁₄)` und `f₁ ≤ 1`.

---

### (b) `chatgpt-14-3-h4-transporter.md` — Normalform `U` und Keilkarte

**Urteil: trägt mit Präzisierung.**

1. **Ist `dim ker ℰ = 1` und `U = (A ⊗ M) ⊕ ⟨4 ⊗ η⟩` für alle acht Masken erzwungen?**
   - **Nachgerechnet (aus `h4-rest/ref/refine-reps.jsonl`, `raw-reps.jsonl`, `rest-branches.jsonl`):** Alle 256 Zweige (alle 8 Masken: `215, 241, 265, 286, 656, 689, 727, 757`) haben `k = dim ker ℰ = 1` (`k = 0` und `k = 2` fallen in `refine.cpp` vollständig). Alle 8 Masken haben `a[0] = 1, a[1] = 2, a[7] = 'equal', a[10] = 5, a[11] = 6` (`h = 5`, `n₀ = 3`, `P = 1, Q = 2`, `d₁, d₂ ∈ {0, 1}`).
   - **Nachgerechnet (aus `ref/plane-rest.jsonl`):** Alle 39 Vertreter besitzen genau **einen** kanonischen `U`-Raum, und alle 39 sind identisch mit der Basis `16384, 8192, 4096, 2048, 1024, 512, 256, 128, 96, 16, 8, 4, 3`. In den drei 5-Bit-Blöcken `(p=1, p=2, p=4)` liefert das genau:
     - `p = 1`: `{3, 4, 8, 16} = M`,
     - `p = 2`: `{3, 4, 8, 16} = M`,
     - `p = 4`: `{1, 2, 4, 8, 16} = N = M ⊕ ⟨1⟩`.
     Also `U = (A ⊗ M) ⊕ ⟨4 ⊗ 1⟩` mit `dim M = 4`, `dim U = 13`.
   - **Hergeleitet:** In `planespilot.py` wird über alle vierdimensionalen `C ⊂ A ⊗ H` und alle `GL(N/H)`-Bahnen der Signaturabbildung `N/H → L` (Dimension 0–3) enumeriert; dabei bleibt `H = ⟨1, 2⟩` punktweise fest. Eine gemeinsame `GL(N)`-Abbildung, die `H` punktweise festlässt, bildet jeden tatsächlichen Raum `U` auf einen der 1 332 851 Kandidaten ab. Der Oberraumtest (`fastU.cpp`, unabhängig Python-abgeglichen laut `ref/python-comparison.out`) lässt pro Vertreter nur diesen einen Raum übrig. Damit gilt `{ν : p ⊗ ν ∈ U} = M` für `p ≠ 4` und `N` für `p = 4`; jedes inaktive `Ω` hat zwei verschiedene linke Punkte `p ≠ q`, also mindestens einen `≠ 4`, daher `ν ∈ M` und `X_in ⊆ X₀ := ℰ⁻¹(A ⊗ M)` (`dim X₀ = 12 + 1 = 13`).
   - **Nachgerechnet:** Der eindeutige Annullator von `M = ⟨3, 4, 8, 16⟩` in `N*` ist `f = 3 = 00011₂` (`par(ν & 3)`), sodass `η_X` in Rohkoordinaten exakt die Parität der Bits 10 und 11 ist.

2. **Gilt die Keilkarte `1 ↦ η, 2 ↦ η + γ, 3 ↦ γ`?**
   - **Nachgerechnet / hergeleitet:** Es gilt `H = ⟨1, 2⟩ = {0, 1, 2, 3}` und `M ∩ H = {0, 3}`. Also ist `γ = 3` das eindeutige Nichtnullelement von `H ∩ M`. Für `f = 3` gilt `f(1) = 1, f(2) = 1, f(3) = 0`. Mit `η = 1` folgt direkt:
     - `1 = η`,
     - `2 = 1 ⊕ 3 = η + γ`,
     - `3 = γ`.
   - Da `GL(N)` die Ebene `H` punktweise festlässt, bleibt diese Abbildung für alle 39 Vertreter erhalten. Eine alternative Wahl `η' = 2 = η + γ` liefert denselben Raum `U = A ⊗ M + ⟨4 ⊗ η⟩ = A ⊗ M + ⟨4 ⊗ η'⟩` (weil `4 ⊗ γ ∈ A ⊗ M`), dieselbe Form `η_X` (weil `γ ∈ M`) und in `-klebung` lediglich eine Verschiebung `m ↦ m + γ` über den ohnehin vollständig durchlaufenen Raum `M`.
   - **Hergeleitet:** In `-transporter` §4.1 ist die Aussage, dass beide `η`-Ausgabekomponenten von `T` gleich `η_X` sind (bei `g = t = 9, s_* = 1`), richtig: `d₂ = 3 = (1, 1)` gibt auf dem einzigen fehlenden Slot `(c=2, p=4)` für beide Komponenten `1`, auf ganz `X₀` wegen `ν ∈ M` jeweils `0`.

3. **Quotientenregister und `relaxed7` (§3).**
   - **Hergeleitet:** `coherent.py` erzwingt `slots[j] % 7 == 3` (entspricht Punkt `p* = 4`) für das `η`-Wort und testet den gemeinsamen `d`-dimensionalen Produktquotienten (`d ∈ {1, 2, 3}`) gegen `6 / 11 / 5d` und `τ(A ⊗ Z)`. `relaxed7.py` zählt alle drei ungeordneten Nichtnull-Spaltenklassen (inklusive leerer dritter Klasse) mit `3 ≤ s ≤ 8`, prüft alle `2^s − 1` dualen Codewörter und die paarweise `η`-Kopplung. In `qregister.py` steht `assert q in (1, 2)`, es überlebt kein `q ≥ 3`.
   - **Nachgerechnet (aus `ref/qregister.jsonl`):** 1 084 Zeilen (156 explizit + 928 expandiert), insgesamt **6 638** konkrete `η`-Modelle (`9` asym 8 + `9` asym 9 + `23` sym 9 + `6 597` sym 8/7). Bei `κ₀ = 7` explizit (`t = 8`, 7 Zeilen) hat `[17, 17]` genau 3 `η`-Modelle und die übrigen 6 Zeilen je 1, zusammen `9` (deckt sich mit `ref/qregister.out`: `((7, 'explicit', 1), 9)`).

4. **Präzisierung:** `planespilot.py` testet `Frank3(C)` (`rk_{F₂(z)} C = 3`) über polynomielle `3×3`-Determinanten in `F₂[z]`. **Hergeleitet:** Weil `N/H` eine `F`-Basis von `M_F / F·1` bildet und `C ⊂ A ⊗ H ⊂ A_F ⊗ F·1`, gilt `span_F(U) ∩ (A_F ⊗ F·1) = span_F(C)`, sodass `dim_F(span_F(U)) = 12` (Surjektivität von `ℰ: X_F → A_F ⊗ M_F`, `chatgpt-14-3-h4.md` §1) genau `rk_F C = 3` erzwingt. Dass `z` transzendent über `F₂` ist (sodass eine nichtnullige Determinante vom Grad `≤ 3` in `F₂[z]` nicht verschwindet), bleibt wie in H5/P3 implizit. Die 69 `LIMIT`-Läufe in `transport.cpp` werden im Bericht ausdrücklich nicht als Ausschluss gewertet.

---

### (c) `chatgpt-14-3-h4-gruppencode.md` — Kern `K₃,₂`, asymmetrischer Neuner und Restzählung

**Urteil: trägt mit Präzisierung.**

1. **Der Kern `K₃,₂` (§2.1–2.2).**
   - **Hergeleitet:** Bei `κ₀ = 9, β = (6,7,10), w = (6,7,9)` hat `-transporter` genau einen Slot `(2, 4)` erzwungen, also `b = (6,7,9), j = 13, t = g = 9` und `v = (6,7,8)`. Wegen `z_i = x_i + y_i` ist `W_0^{in} + W_1^{in} = X₀`; wegen `6 + 7 = 13` ist die Summe direkt. Daher `ker(Σ a_i x_i) = L₀` (`dim 3`), `ker(Σ a_i y_i) = L₁` (`dim 2`), `L₂ = 0`, und `dim(L₀ ∩ L₁) = dim ker(Σ a_i z_i) = 9 − 8 = 1`. Das einzige Nichtnullwort in `L₀ ∩ L₁` ist wegen `g = 9` eine echte Zweifarbenrelation. Mit `AG` Lemmata 2–3 und Folgerung 3a (`antigravity-saettigungsstarre.md`, in `stand.yml` `gegengelesen` durch Opus #2131) sind `(2,2)` und Gewicht `≤ 5` ausgeschlossen; es folgt exakt `(3, 2)` mit `s ≥ 6` und `K₃,₂` (drei Punkte in Farbe 0 außerhalb der Ebene der zwei Punkte in Farbe 1).
   - **Hergeleitet:** In `group9.cpp` ist die Normalisierung vollständig: Der Stabilisator von `(1, 2)` in `GL₃(F₂)` wirkt transitiv (als alle vier Translationen) auf der affinen Ebene `{4, 5, 6, 7}`, sodass die drei Punkte der Farbe 0 als `{4, 5, 6}` gewählt werden dürfen. Alle `C(s − 1, 5)` positiven Multiplizitäten auf den sechs Zellen `(4|5|6, 1|2)` (für `s = 6..9`: `1, 6, 21, 56`) und alle `42^{9−s}` geordneten Paare für die übrigen Kanten werden durchlaufen.
   - **Hergeleitet:** Da `L₀ + L₁` Dimension `3 + 2 − 1 = 4` hat, ist `F₂⁹ / (L₀ + L₁)` fünfdimensional; `group9.cpp` Zeile 49 bildet durch Löschen des höchsten gesetzten Bits `h` von `k` exakt alle `31` Quotienten `F₂⁵ / ⟨k⟩ ≅ F₂⁴` (`k = 1..31`).

2. **Scherungsfreier Rohlift und Ausschluss der 36 asymmetrischen Neuner (§§2.3–3.3).**
   - **Hergeleitet:** Im formalen Paarraum `F₂¹⁸` hat `L = (L₀, 0) + (0, L₁)` Dimension `5 = 18 − 13`, ist also der vollständige Rohkern. Bei `rk E = 12` hat `ker E` Dimension `6`, sodass das Rohkernelbit `f` auf `ker E` modulo `L` eindeutig ist; jede Erweiterung auf `F₂¹⁸` unterscheidet sich nur um eine gemeinsame Scherung auf `im E`. `canon.cpp` bildet `GL(M)`-invariante Schlüssel mit `gam` als eindeutig markierter Farbe-2-Richtung (`≥ 4` Punkte). Selbst wenn der Schlüssel feiner wäre als echte Äquivalenz, bleibt jeder Ausschluss sicher.
   - **Hergeleitet:** `brentlift.cpp` überprüft den maximalen Inaktivproduktspann (`Base`, inklusive aller Paare `(x, y)` mit gleichem `M`-Koeffizienten `a == b`, `x ≠ y`, `x + y ∈ W_{2,p^q}`, selbst bei `ν = 0`) zusammen mit allen affinen Basisvariationen `make(root) + span(make(root^k) − make(root))` der 82-Bit-Linearlösung (`30` nativ + `4` Slot + `8×6` aktiv). Die Keilkarte `tr` (`v = 0,1,2,3 ↦ 0, η, η+γ, γ`) stimmt exakt.
   - **Übernommen (aus `ref/orbitpass.out`, `ref/brentfull.out`, `ref/controls.out`):** Alle 36 asymmetrischen Neunergraphen durchlaufen alle 9 692 Bahnen in `labelkeys.cpp`; nur die Graphen `441` und `705` passieren den Bildtest (9 692-mal), und in `brentlift.cpp` bestehen alle 38 768 affinen Lösungsräume den Brent-Oberraumtest nicht (mindestens 8 fehlende Standardziele). Kein `LIMIT`.

3. **Zählung des Rests (§§4–6).**
   - **Nachgerechnet (aus `ref/rest-branches.jsonl`, `ref/rest-keptgraphs.jsonl`, `ref/rest-qregister.jsonl`):** Genau die 36 Zweige `(Masken 215, 241, 265, 286; κ₀ = 9)` und genau die 36 zugehörigen Graph-IDs (`1, 2, 17, 18, ..., 721, 722`) entfallen. Es verbleiben **220 Zweige** (172 Neuner, 44 Achter, 4 Siebener), **33 Graphen** und **1 075 `qregister`-Zeilen** (`6 629` `η`-Modelle).
   - **Übernommen (aus `ref/codecouple.err`):** Für alle 23 verbleibenden Neunervertreter (`rep-index 9..31` in der 32er-Neunerindizierung) lautet die Zahl exakt `79` Koeffizientenmuster, `354 034` geordnete Codes und `1 908 220` Code-`γ`-Wahlen.
   - **Präzisierungen:**
     1. In `brentlift.cpp` Zeile 93 sind die beiden in `orbitpass.out` übriggebliebenen Graphen fest eingetragen (`G[j].ids[0]==441 || G[j].ids[0]==705`). Das ist für das vorliegende `orbitpass.out` exakt, aber bei veränderter Eingabe zu beachten.
     2. In `group9.cpp` Zeile 23 steht eine leere Schleife als Überrest vor der eigentlichen Elimination in Zeilen 25–27; wirkungslos.

---

### (d) `chatgpt-14-3-h4-klebung.md` — Klebung der 172 Neunerzweige

**Urteil: trägt.**

1. **Skalarschnitte bei `φ(γ) = 0` und `φ(γ) = 1` (§§2.1–2.2).**
   - **Hergeleitet:** In `scalarplus.cpp` sind die 6 Bits des Quotientenraums `F₂³ ⊕ F₂² ⊕ F₂` sauber getrennt: Bits `0..2` für `(id_A ⊗ φ)ℰ(x)`, Bits `3..4` (`8, 16`) für `T_φ(x)`, Bit `5` (`32`) für `η_X(x)`. Die `BR`-Zeilen werden in `CE[c]` mit Maske `39 = 1 + 2 + 4 + 32` geprüft, also ohne `T_φ` (notwendige Relaxation). `nat[c]` addiert `h·g.nat[c]` (`h = φ(γ) ∈ {0, 1}`), die aktiven Variablen `off..off+4` geben je Schlüssel einen gemeinsamen `M`-Wert plus zwei getrennte `T_φ`-Bitpaare. Der Slot `(4a, 3a, 1)` ist exakt als `32 | (a ? (4|24) : 0)` kodiert.
   - **Übernommen (aus `ref/plus.out`, `ref/plusrest.raw`, `ref/controls.out`):** 123 921 surjektive Orientierungsmengen der Größe `2..4` vollständig durchlaufen, `plusrest.raw` enthält **15 203** Zeilen (alle 328 230 positiven `h = 0`-Inzidenzen liegen laut `controls.out` im älteren Register von `-gruppencode`). Keine Suchgrenze.

2. **Gemeinsamer Slotvektor `m ∈ M` und Klebung (§§2.3–2.4).**
   - **Hergeleitet:** `slotforced.py` bildet für jede positive Menge `V` und jede Schnittgröße `s ∈ {|V|..4}` sämtliche surjektiven Abbildungen `s → V` (einschließlich Wiederholungen) und kodiert genau das erzwungene Gleichheitsbitmuster `m`. In `joint.cpp` prüft `allowed(h, a, |S|, m)` per `(x & m) == m`, ob eine solche surjektive Abbildung die durch `L_c` erzwungenen Gruppengleichheiten einhält; die Schnittmenge `hm[a]` verlangt dasselbe `m ∈ M` gleichzeitig über alle Schnitte `|S| ≤ 4` für `φ(γ) = 0` **und** `φ(γ) = 1`.
   - **Hergeleitet:** In `joint.h` ist die Teilmengentabelle `tab[h][a][s][k][keyset(v)]` exakt: Bei `k` bereits belegten Plätzen mit `l` verschiedenen Orientierungen `v ⊆ V` existiert genau dann eine surjektive Vervollständigung nach `V`, wenn `l ≤ k ≤ s − |V| + l`. `keyset` speichert bis zu vier Werte `a + 1 ∈ 1..42` in je 6 Bit (`24 ≤ 32` Bit, kein Überlauf). Die Bedingung `nu[i] == nu[j] && v == ori[j]` ist korrekt (zwei Inaktive mit identischem `ν` und identischer Orientierung hätten Differenzen in `⟨e⟩`, gegen `f₁ ≤ 1` bzw. `g = κ`).
   - **Nachgerechnet (aus `ref/purereq.txt`):** Alle 23 Neunergraphen fordern `γ` in den Gruppen `18` und `19` (Farbe 2, Punkte `5` und `6`). `joint.h` verwaltet die disjunkten Paare der auf Farbe-2-Blöcke erweiterten minimalen `γ`-Darstellungen simultan in `bitset<1024>`.

3. **25 080 gelabelte Modelle und vollständiger Ausschluss (§2.5).**
   - **Hergeleitet:** In `rawlift.h` ist `Perm I` (Identität auf `A`) korrekt, weil `joint.h` alle `42` Orientierungen frei ohne `GL(A)`-Fixierung durchläuft. `Bcs[c]` enthält nur `M`-Bits (`0..3`), sodass `e = z & em` den eindeutigen `η`-Koeffizienten am einzigen Slot `(2, 4)` isoliert. In `Eq::add` wählt `63 - __builtin_clzll(x)` stets das höchste gesetzte Bit als Pivot; da die vier lokalen aktiven Bits `28..31` über den globalen Bits `0..27` liegen, ist das Löschen von `eq.b[28..31]` nach dem Einfügen eines Schlüssels eine exakte Elimination dieser vier Variablen unter Beibehaltung aller induzierten Bedingungen an die sechs nativen Korrekturen und den fixen Slot `m`.
   - **Übernommen (aus `ref/jointraw.err`, `ref/joint-register.txt`, `ref/controls.out`):** `75 408` Code-`γ`-Slot-Wahlen, `24 300 068` Suchknoten, `30 272` Blätter, `25 080` Rohmodelle (gegenüber `wc -l ref/image-models.txt` **nachgerechnet**: exakt 25 080 Zeilen; jeder der 23 Graphen wird zwischen 24 960- und 24 996-mal erreicht), `localfail 0`, `imagepass 0`, `rawpass 0`, `dead 75408`, `solved 0`, **`capped 0`**. `joint-register.txt` ist leer (0 Bytes). Die unabhängige Spaltenelimination in `controls.py` findet für jeden der 23 Graphen ebenfalls keine Lösung. Damit fallen wirklich alle **172** symmetrischen Neunerzweige.

4. **Asymmetrische und symmetrische Achter/Siebener (§§3–4).**
   - **Nachgerechnet (aus `ref/asym-code-rest.txt`, `ref/assemble.out`, `ref/rest-branches.jsonl`, `ref/rest-keptgraphs.jsonl`, `ref/rest-qregister.jsonl`):** `asym-code-rest.txt` enthält exakt `12 980` Einträge (`11 572` mit Kennzeichen `1 = CAP`, `1 408` mit `2 = Bildlösung`); alle 4 asymmetrischen Achterzweige bleiben erhalten. In `rawblock.h` sind die Block-Direktheit (`f₁ ≤ 1`) und Lemma S auf Ein-, Zwei- und Dreierblockspannen im formalen Paarraum `F₂^{2n}/L` gültige notwendige Bedingungen auch bei `t > g`. Es bleiben **48 Zweige** (alle 8 Masken), **10 Graphen** (`793, 794, 809, 810, 890, 898, 904, 907, 908, 909`) und **1 036 `qregister`-Zeilen** mit exakt **6 542** `η`-Modellen (`9` asym 8 + `6 597 − 64 = 6 533` sym 8/7; die 16 gestrichenen Zeilen gehören alle zu Vertreter 38 und haben je 4 `η`-Modelle, also `16 × 4 = 64`).

---

### (e) Vertreterzuordnung über die Berichte hinweg

**Urteil: trägt.**

**Nachgerechnet (SHA256- und Mengenabgleich per Python-Skript über alle vier Prüferordner):**
- **Bytegleiche Übergaben:** Alle 17 geprüften Register- und Eingabedateien sind zwischen den Ordnern SHA256-identisch: `rest-branches.jsonl` (`108ff28ba0a1`, R→T, R→G), `rest.jsonl` (`f10dcc7e0aab`, R→T), `raw-reps.jsonl` (`4cc435fef8bb`, R→T), `plane-rest.jsonl` (`8db4679a5bd7`, T→G, T→K), `qregister.jsonl` (`7343ae8ba5a5`, T→G, T→K), `keptgraphs.jsonl` (`dff29774fcaa`, T→G, T→K), sowie `G → K`: `rest-branches.jsonl` (`3c1d62a396c5`), `rest-qregister.jsonl` (`5c6d4ba60e69`), `rest-keptgraphs.jsonl` (`4edfa49567a7`), `coeff.txt`, `scalar9.in`, `scalarrest.txt`, `smallprofiles.txt`.
- **Symmetrieeigenschaft in `rep.py`:** Der Stabilisator von `P = 1, Q = 2` in `GL₃(F₂)` (`4 ↦ 4 ⊕ u`, `u ∈ {0,1,2,3}`) wirkt transitiv und treu auf den vier Normalenpaaren `(norm[2 + 4d₁], norm[1 + 4d₂])` zu `(d₁, d₂) ∈ {0,1}²`. Genau so werden `(215, 241, 265, 286)` auf `215` und `(656, 689, 727, 757)` auf `656` abgebildet (je `10` bzw. `54` Zweige pro Maske, `rep-map.jsonl`: `532` Zweige → `83` Vertreter, `refine-reps == raw-reps`: `39` Vertreter → exakt `256` Zweige in `rest-branches.jsonl`, Teilmenge von `quot-rest.jsonl` mit `3 220` Zweigen).
- **Lückenlose Vertreterbilanz:**
  - `R` (`raw-reps.jsonl`): 39 Vertreter (`0..8`: Maske 215, `κ₀ = 9`, je 4 Zweige und 4 Rohgraphen = 36/36; `9`: Maske 215, `κ₀ = 8`, 4 Zweige, 4 Graphen; `10..18, 20..26, 28..32, 34, 35`: Maske 656, `κ₀ = 9`, 23 Vertreter mit zusammen 172 Zweigen und 23 Graphen; `19, 27, 33, 36, 37`: Maske 656, `κ₀ = 8`, je 8 Zweige und 1 Graph = 40/5; `38`: Maske 656, `κ₀ = 7`, 4 Zweige, 1 Graph). Summe: **256 Zweige**, **69 Graphen**.
  - `R → G`: exakt Vertreter `0..8` fallen (36 Zweige, 36 Graphen); es bleiben Vertreter `9..38` (**220 Zweige**, **33 Graphen**, **1 075 `qregister`-Zeilen**).
  - `G → K`: exakt die 23 Neunervertreter (`10..18, 20..26, 28..32, 34, 35`) fallen (172 Zweige, 23 Graphen); es bleiben Vertreter `{9, 19, 27, 33, 36, 37, 38}` (**48 Zweige**, **10 Graphen**, **1 036 `qregister`-Zeilen**).
  - Graphinklusion: `K(10) ⊂ G(33) ⊂ T(69)`. Keine Zeile geht zwischen den Registern verloren.

---

### (f) Kodierung (Stichprobe)

**Urteil: trägt mit Präzisierung.**

Gelesen und geprüft wurden folgende Programme:
- **`h4-rest`:** `run.sh`, `src/scalar.cpp`, `src/single.cpp`, `src/slot.py`, `src/relorient.cpp`, `src/summarize.py`, `src/rep.py`, `src/fit.hpp` (plus `LIMIT`-Stichprobe in `price.cpp`, `refine.cpp`, `raw.cpp`).
- **`h4-transporter`:** `src/fastU.py`, `src/fastU.cpp`, `src/planespilot.py`, `src/coherent.py`, `src/relaxed7.py`, `src/orbitfilter.py`, `src/eta.py`, `src/qregister.py`.
- **`h4-gruppencode`:** `delivery/group9.cpp`, `delivery/canon.cpp`, `delivery/brentlift.cpp`.
- **`h4-klebung`:** `scalarplus.cpp`, `slotforced.py`, `joint.cpp`, `joint.h`, `rawlift.h`, `rawblock.h`, `prepgraph.py`, `purereq.py`, `controls.py`.

**Nachgerechnet (eigene Python-Prüfungen):**
1. Dekodierung der 13er-Basis von `U` (`16384..3`), Gleichheit `U == (A ⊗ M) ⊕ ⟨4 ⊗ 1⟩`, eindeutiger Annullator `f = 3`, `H ∩ M = {0, 3}`, `dim span{p ⊗ p ⊗ ν : p ⊗ ν ∈ U} = 25`.
2. Vollständige SHA256-Kette über 17 Dateien zwischen `R`, `T`, `G`, `K`.
3. Vollständige Mengen- und Vertreterabgleiche `slot-rest` / `quot-rest` / `rep-map` / `refine-reps` / `raw-reps` / `rest-branches` / `keptgraphs` / `qregister` inklusive `η`-Modellzählung (`6 638 → 6 629 → 6 542`).
4. Nachrechnung der Transitivität des `(P=1, Q=2)`-Stabilisators auf `(d₁, d₂) ∈ {0,1}²`.
5. Kontrolle von `ref/image-models.txt` (25 080 Zeilen, jeder der 23 Graphen abgedeckt), `ref/asym-code-rest.txt` (`12 980 = 11 572 + 1 408`), `ref/purereq.txt` (alle 23 Graphen `18, 19`), `ref/joint-register.txt` (leer) und aller Statusverteilungen in `R` (kein `LIMIT`).

**Befund:** Alle Stichproben decken sich mit den Berichtsbehauptungen. Präzisierungen betreffen nur die in (a)–(c) genannten Stellen (`single.cpp` unbenutzte Variable, `group9.cpp` leere Schleife, `brentlift.cpp` fest eingetragene IDs `441`/`705`). Nicht in der Stichprobe zeilenweise gelesen: `asymfilter.cpp`, `asymjoint.h`, `symfilter.cpp`, `symimage.cpp`, `transport.cpp`, `codecouple.cpp`, `codesmall.cpp` (deren Ergebnisse in dieser Kette jedoch keine Ausschlüsse von Masken oder Zweigen liefern, sondern lediglich Register verengen).

---

## Teil 2: Was sich ergibt

1. **Vermutet — Nicht gegengelesene Eingänge absichern:** `f2-theta-zwei-werkzeuge` (`KV`, `KM`, `Q`, `N`) und `f2-theta-zwei-laenge-opus` stehen in `erkundung/stand.yml` weiterhin auf `prosa`, bilden aber gemeinsame Eingänge sowohl für die H5- als auch für die gesamte H4-Kette. Eine gezielte Gegenlesung gerade dieser beiden Texte (einschließlich der genauen Transzendenzvoraussetzung für `z` in `Frank3(C)`) würde beide Stränge zugleich entlasten.
2. **Vermutet — Wiederverwendung der H4-Bausteine für H6 nichtbinär:** Der verschärfte Einzelgruppenpreis aus `h4-rest` §2.1 (`dim L ≤ 1` statt bloßer Existenzprüfung), die gemeinsame Slotvektor-Klebung über `φ(γ) = 0` und `1` aus `h4-klebung` §2.3 und die direkte Elimination `L_c`-erzwungener Rohblöcke aus `rawblock.h` hängen nicht an `u = 0` und könnten in ungesättigten H6-Profilen mit `β_c − w_c ≤ 1` und `k = 1` direkt einsetzbar sein.
3. **Vermutet — Einbettung in die H4-Schlussberichte:** Die drei folgenden Berichte (`-achter`, `-asym`, `-sym`, eigener Auftrag an Opus) starten genau bei dem hier abgeglichenen Restregister (`48` Zweige, `10` Graphen, `1 036` `qregister`-Zeilen, `12 980` asymmetrische `CAP`/Bildlösungs-Wahlen). Ein einziger Quervergleich der Übergangs-SHA256 von `h4-klebung/ref/` nach `h4-achter/input/` verbindet beide Gegenlesungen lückenlos.
