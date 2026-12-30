Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: Dots x.3-Teile VIII, IX und X

- Auftrag: [auftrag-antigravity-gegenlesung-x-drei-acht-bis-zehn.md](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/auftrag-antigravity-gegenlesung-x-drei-acht-bis-zehn.md)
- Gegenstand:
  - Teil VIII: [chatgpt-f2-x-drei-acht.md](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/chatgpt-f2-x-drei-acht.md), Prüferordner `chatgpt-f2-x-drei-acht/`
  - Teil IX: [chatgpt-f2-x-drei-neun.md](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/chatgpt-f2-x-drei-neun.md), Prüferordner `chatgpt-f2-nachtsitzung/` (ohne die Programme zum Verdrehungspreis)
  - Teil X: [chatgpt-f2-x-drei-zehn.md](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/chatgpt-f2-x-drei-zehn.md), Prüferordner `chatgpt-f2-x-drei-zehn/`
- Lesestand: `main` bei `d83193e`.
- Nachschlagequellen: [chatgpt-f2-x-drei-sieben.md](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/chatgpt-f2-x-drei-sieben.md) (VII), [chatgpt-f2-x-drei-fuenf.md](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/chatgpt-f2-x-drei-fuenf.md) (V), [opus-14-3-h6-budget.md](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/opus-14-3-h6-budget.md) (OBU), [opus-14-3-h6-u-null-rest.md](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/opus-14-3-h6-u-null-rest.md) (OUR), [opus-14-3-h6-rho-eins-rest.md](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/opus-14-3-h6-rho-eins-rest.md) (ORR), [opus-14-3-h6-gleichheit.md](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/opus-14-3-h6-gleichheit.md) (OGL), [opus-14-3-h6-codewort-inzidenz.md](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/opus-14-3-h6-codewort-inzidenz.md) (I), [opus-14-3-h6-fall-zwei.md](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/opus-14-3-h6-fall-zwei.md) (OFZ), [chatgpt-f2-normalen-relationspreis.md](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/chatgpt-f2-normalen-relationspreis.md) (NR), [opus-gegenlesung-normalen-relationspreis.md](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/opus-gegenlesung-normalen-relationspreis.md) (GNR), [antigravity-gegenlesung-x-drei-sechs-sieben.md](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/antigravity-gegenlesung-x-drei-sechs-sieben.md).

Kennzeichnung jeder Aussage: **hergeleitet**, **nachgerechnet**, **übernommen** oder **vermutet**.

---

## Teil 1: Urteil

### Übersicht

| Punkt | Gegenstand | Urteil |
|---|---|---|
| (a) | Teil VIII: LQ8, CQ8, E8 (einschl. direkte Farbteilung bei `k₂ = 0`) und G8 (`k = 1, r = 2` fällt) | trägt mit Präzisierung |
| (b) | Teil VIII: Übergang zu den 235 Formen im Fünferraum (Vollständigkeit) | trägt mit Präzisierung |
| (c) | Teil IX: FC9 und FS9 — Ausschluss der 24er-Familie | trägt mit Präzisierung |
| (d) | Teil IX: `J_*`-Quotient (§4.1) und die 38 Quotientenregister | trägt mit Präzisierung |
| (e) | Teil X §1: B10 und GL10 (Relationsblock auf `g ≥ 2`, Gewicht `≤ 2` bei `dim K = 2`) | trägt |
| (f) | Teil X §2: IQ10 (`b_in`, `j ∈ {11, 12}`, Breite 3 bzw. 2) | trägt |
| (g) | Teil X §3: Rest von 153 Formen (`ρ′ = 0, Σ_c g_c ≤ 1`) und die drei Relaxierungen | trägt mit Präzisierung |
| (h) | Die Kette: Abhängigkeiten und übergebene Zahlen (`235`, `211`, `153`) | trägt mit Präzisierung |
| (i) | Prüferordner: Läufe von `run.sh`, Referenzen und Gegenproben | geprüft (mit Zeitlimit-Befund bei IX) |

Keiner der Punkte (a)–(i) erhält das Urteil „trägt nicht“. Die Kette trägt relativ zu den übernommenen Eingängen aus VI/VII, V, OBU, OUR, ORR, OGL, I, OFZ und NR/GNR. Die Präzisierungen betreffen eine nicht explizit benannte Quellenverknüpfung bei den Fall-I-Ausschlüssen (VIII §3 → IX), eine ungenaue Formulierung bei den Kreuzmatrizen in IX §4.1, eine zu enge Schranke in der wirkungslosen Nebenbedingung [directforce.py](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/chatgpt-f2-x-drei-zehn/directforce.py#L29) sowie nicht explizit mit `assert` versehene Code-Annahmen in `colour1.cpp`/`colour.cpp`.

---

### (a) Teil VIII: LQ8, CQ8, E8 und G8 — trägt mit Präzisierung

**LQ8 und CQ8:**
- **hergeleitet:** Unter KV, festen gemeinsamen Referenzkeilen und ausgerichteten reinen Gruppen (OBU Lemma A) liegt jede farbweise korrigierte Labelgleichung `g_c` in `(id ⊗ ℰ) B_c ⊂ S_U`. Zwei KV-zulässige Rechte zu festem `(p, q; t)` unterscheiden sich um `(p ⊗ μ, q ⊗ μ)` mit `μ ∈ M_p ∩ M_q`; ihre Pfaddifferenzen liegen in `S_U`. Ebenso verschieben Änderungen der sichtbaren `Y`-Rechten bei festem Keil `g_c` nur um Summanden in `S_U`. Die drei Klassen `[g_c]` in `(A ⊗ U)/S_U` sind daher vertreterunabhängig.
- **hergeleitet:** Bei einem Inaktiven liegen die Rechten in `p ⊗ ν, q ⊗ ν, (p+q) ⊗ ν` mit `ν ∈ M_p ∩ M_q ∩ M_{p+q}`; die Kreuzklasse `q ⊗ (x+y)` unterscheidet sich von `q ⊗ x` um `q ⊗ q ⊗ ν ∈ S_U`, liegt also in `S_U + I_max`. Ebenso ist die Projektion `e_b mod (S_U + I_max)` eines aktiven Schlüssels vertreterunabhängig (`q ⊗ (p+q) ⊗ μ ∈ S_U + I_max`). OST Satz 1′ erzwingt `A ⊗ U = S_U + I_max + ⟨e_b : b ∈ M_LQ⟩`.
- **nachgerechnet:** [slot.py](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/chatgpt-f2-x-drei-acht/slot.py#L6-L45) hebt alle komprimierten Kerne auf volle fünf Koeffizientenachsen (Zeile 8), prüft die Vertreterunabhängigkeit per `assert` (Zeile 43) und wird in [audit.py](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/chatgpt-f2-x-drei-acht/audit.py#L13-L54) mit transponierter Indexierung und unabhängigem `local`-Erzeuger gegengeprüft.
- **Präzisierung:** In [slot.py](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/chatgpt-f2-x-drei-acht/slot.py#L13) schneidet `I_max` nur `M_p ∩ M_q` statt `M_p ∩ M_q ∩ M_{p+q}`. Das vergrößert `I_max` und bleibt damit eine gültige notwendige Lockerung.

**E8 (einschl. direkte Farbteilung bei `k₂ = 0`):**
- **hergeleitet:** Bei festem Punkt `P` ist `V_P = ⊕_c W′_{c,P}` wegen Farbdirektheit in `E` direkt. Aus `dim V_P = dim Ω_P + t_P` und `dim W′_{c,P} = dim M_{cP} + dim K_{cP}` folgt exakt `(E8a): t_P = k_P + o_P ≤ k₂`.
- **hergeleitet:** Weil die sieben Quadrate `P ⊗ P` nur ihre Gesamtsummenrelation haben, ist `ker(⊕_P Ω_P → S_U)` exakt die Diagonalkopie von `∩_P Ω_P` (`dim = j₀`), also `rank (id ⊗ ℰ) B^E = Σ_P dim Ω_P − j₀`. Zusammen mit `Σ_P dim V_P = β + ρ′` und `dim B^E = β = 25` folgen exakt `(E8b): a = Σ_P t_P + j₀ − ρ′` und durch Differenz zu `b_U = Σ_P dim M_P − j_*` exakt `(E8c): Σ_P b_P = g + j_* − j₀`.
- **hergeleitet:** In `(E8d)` ist `Λ: R_M → (A ⊗ K₂)/S_K^0` wohldefiniert (Vertreterwechsel der `ξ̃_{cP}` liegen in `S_K^0`). Die Abbildung `G = ⊕_{c,P} W′_{c,P} → (A ⊗ U) ⊕ (A ⊗ K₂)` bildet genau `R_M`-Urbilder in `A ⊗ K₂` ab; daher `B^E ∩ (A ⊗ K₂) = Urbild(im Λ)`, `a = dim S_K^0 + rank Λ` und `ρ_total = Σ dim K_{cP} − dim S_K^0 + dim ker Λ` (die Projektion des Relationsraums nach `R_M` hat Bild `ker Λ` und Kern `ker(⊕ K_{cP} → A ⊗ K₂)`). Analog rekonstruiert `Λ_f` alle `W_f ∩ K₂` und `e_f`.
- **hergeleitet:** In [ownership.py](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/chatgpt-f2-x-drei-acht/ownership.py#L22-L59) ist `Σ_c dim F_{cP} − dim Σ_c F_{cP} ≤ k₂ + j_*` tragfähig: Die Projektion `π: V_P → M_P / J_*` hat `dim ker π ≤ k₂ + j_*`, sodass `dim ker(⊕_c π(W′_{cP}) → M_P/J_*) ≤ k₂ + j_*`; der Übergang zu Unterräumen `F_{cP} ⊂ π(W′_{cP})` kann diesen Kern nur verkleinern.
- **hergeleitet / übernommen:** Bei `k₂ = 0` ist `K₂ = 0`; aus `PR⁺` (V §2: `ρ′ = 1` erzwingt ein `d ≠ 0` in `K₂`) folgt `ρ′ = 0`, damit `t_P = k_P = o_P = 0`, `j₀ = 0` und direkte Farbteilung `Ω_P = ⊕_c M_{cP}`.
- **Präzisierung:** Die Direktheit von `P ⊗ (V_P ∩ K₂)` (`Σ_P t_P ≤ 3k₂`) in VIII §4.1 (Zeile 151) benötigt tatsächlich nicht `k₂ ≤ 2`, sondern nur `ρ′ ≤ 1` und `PR⁺` (die einzige mögliche Punktrelation hat an jedem Punkt `α ≠ 0`, kann also nicht in `A ⊗ K₂` liegen).

**G8 und `k = 1, r = 2`:**
- **hergeleitet:** Der Beweis von G8 (VIII §5.1) ist lückenlos. Bei `Σ_c(dim L_c − dim C_c) ≤ 1` ist wegen der direkten Summe `L_c = ⊕_P L_{c,P}` höchstens eine Gruppe `(c, v)` verändert. Ist `(c, v)` in `G_{ab}` (o.B.d.A. `c = a`), bleibt `G_{ab} − v` nach Voraussetzung zusammenhängend mit `≥ 2` Knoten und erzwingt dort einen konstanten Wert; jede zu `v` inzidente Kante `e ∈ I` hat ihren zweiten Endpunkt in einem unveränderten Knoten von `G_{ab} − v` (Bipartitheit), trägt also denselben Wert. Daher `L_a ∩ L_b = ⟨M⟩`.
- **hergeleitet:** Mit `SP` (V §2.1: `v′_i = v_i + η(p_i) s_i`, `v ∈ L₁ ∩ L₂`, `v′ ∈ L₀`) folgt für jeden Punkt `P` mit `η(P) = 1`: `v|_{(0,P)} ∈ {0, M|_{(0,P)}} ⊂ C_{0,P} ⊂ L_{0,P}` (auch wenn `(0, P)` nicht von `M` getroffen wird), also `s|_{(0,P)} = v′|_{(0,P)} + v|_{(0,P)} ∈ L_{0,P}`, gegen `⟨λ, s|_{(0,P)}⟩ = 1`.
- **nachgerechnet:** [supports.cpp](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/chatgpt-f2-x-drei-acht/supports.cpp#L51-L67) erzeugt alle `132` kanonischen Klassen unabhängig (`10.377` Tripelvertreter, `11.996` Blätter mit C3 bzw. `191.304` ohne C3, `1.554` rohes K4; `Basis::a` der Größe `72` reicht für `3·2w ≤ 66`). Eigene Prüfung an `ref/support-own.txt` ergibt alle `2.748` Knotenlöschungen mit `min |V − v| = 5` und Zusammenhang. Eine eigene Nachrechnung von `Δ_M = 3·Kosten − R_M` auf den `132` Klassen liefert exakt `[(11, 3), (12, 78), (13, 51)]` (übereinstimmend mit I §3).
- **nachgerechnet:** Die drei Opus-Restzeilen `(10,1,2,II,11)` (`Tot = 10`, `Kosten = 10`), `(11,1,2,II,12)` (`Tot = 11`, `Kosten ∈ {10, 11}`) und `(11,1,2,II,13)` (`Tot = 10`, `Kosten = 10`) erfüllen alle `Tot − Kosten ≤ 1` und fallen durch G8+SP. [spalten.py](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/chatgpt-f2-x-drei-acht/spalten.py#L66-L90) reproduziert dies unabhängig (`264`, `50.544`, `5.982` Codewahlen, null mit zweiter Dimension in `L₁ ∩ L₂`).
- **Präzisierung:** Die Formulierung in VIII §5.2 (Zeile 246), G8+SP schließe „den gesamten Fall II bei `r ≤ 2`“, gilt wie im selben Absatz und in der Tafel angegeben nur unter Voraussetzung eines nichtnulligen `M` (`k ≥ 1`) und `Tot − Kosten ≤ 1`; der `k = 0`-Zweig wird nicht berührt.

---

### (b) Teil VIII: Übergang zu den 235 Formen im Fünferraum — trägt mit Präzisierung

- **hergeleitet / übernommen:** Aus VII (UQ7) folgt `h = 5, n = 1, ell = 1 + k₂, l ≤ 1`. Bei `k₂ = 1, l = 1` erzwingt die Rang-eins-Karte `P ⊗ ζ ∈ T` sofort `L = P^⊥ ⊗ ζ`, also `s_L = 1, Σ l_P = 6` und `b_U = 25 ≥ 24` (schon im alten Register). Die neuen Formen (`b_U < 24` für `k₂ = 1` bzw. `b_U < 22` für `k₂ = 2`) haben nach `(N7)` und `b_U ≥ 25 − 3k₂` genau die in VII §5 aufgezählten Parameterfenster:
  - `k₂ = 1, l = 0`: `δ ∈ {1, 2}`, `(s_L, D_N^U) ∈ {(3,5), (4,2), (4,6), (5,3)}`;
  - `k₂ = 2, l = 0`: `(δ, s_L) ∈ {(0,3), (1,5)}` (`δ = 0` über VII FS);
  - `k₂ = 2, l = 1`: `δ = 1, s_L ∈ {3,4,5}` oder `δ = 2, s_L = 5` (`δ ≥ 3` ergibt `D_N^U ≥ 8 > 6`).
  Die Neuläufe von `h5prepare.py`/`h5.cpp`/`pencil.py` decken alle `2.479 + 20 = 2.499` neuen Formen ab (`k₂ = 2, δ = 0`, `k₂ = 2, δ = 2` und `k₂ = 2, l = 1, δ = 1, s_L = 5` sind leer).
- **nachgerechnet:** Aus [ref/slot.txt](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/chatgpt-f2-x-drei-acht/ref/slot.txt) ergeben sich exakt:
  - `new, k₂ = 2`: `20 → 0` (`14` Kapazität, `6` Kreuzspann);
  - `new, k₂ = 1`: `2.479 → 24` (`2.311` Kapazität, `144` Kreuzspann; alle `b_U = 23, l = 0, δ = 1, s_L = 4, D_N^U = 2`, `16` mit Kapazität `6`, `8` mit Kapazität `7`; `dim I_max = dim(S_U + I_max) = 34`, `dim(A ⊗ U) = 39`);
  - `old, k₂ = 1`: `54 → 54`; `old, k₂ = 2`: `5 → 5`;
  - `zero (k₂ = 0)`: `548 → 159` (`217` Kapazität, `172` Kreuzspann); Abzug der `7` Formen mit Kapazität `5` (erfordert `κ = 12` bei `ρ′ = 0`, ausgeschlossen nach OST/OUNa) liefert `152`.
  - Summe: `24 + 0 + 54 + 5 + 152 = 235`.
- **nachgerechnet:** Die Folgerung in VIII §3 (Zeilen 108–112) für die `24` neuen Formen bei `ρ′ = 1` ist arithmetisch richtig: `cap ≤ 7` erzwingt `κ ≥ 10`. Bei `(κ, k, r) = (10, 1, 3)` (`k = 0` ist wegen `r ≤ 12 − κ + k` unmöglich) gilt `Tot = 21 − j − e` mit `b′_in = j + 9 + e ≤ f_j`; für `e ≥ 1` folgt `Tot ≤ 9 < 10` (gegen `Kosten ≥ 10`), also `e = 0, t = 3` (aus `e ≥ r − t`). Mit `Δ_M ≥ 11` ergibt die MPreis-Formel `D_N ≥ 7·14 − 4·25 − 7·1 + 11 + 4 − 2^0 = 5 > 2` (gegen `D_N ≤ 2` aus `ref/normnew.txt`).
- **Präzisierungen:**
  1. Die Vollständigkeit der `235` Formen ist **relativ zu den aus VI/VII übernommenen Generatoren** (`model.py`/`pointbudget.py`, `h5injective.py`, `h5.cpp`/`pencil.py`); VIII führt diese erneut aus, leitet die dahinterliegende Klassifikation aus VI/VII aber nicht neu her.
  2. VIII §3 und §7 nennen „geerbte Fall-I-Ausschlüsse“ ohne explizite Quellenangabe. OFZ §6 hatte nur `k = 1, Fall I` ausgeschlossen; die vier übrigen `k = 0, Fall-I`-Zeilen (darunter `(10, 0, 2, I, 13)`, die ohnehin `7` Aktive hätte) wurden erst in [NR](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/chatgpt-f2-normalen-relationspreis.md) (gegengelesen in [GNR](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/opus-gegenlesung-normalen-relationspreis.md)) ausgeschlossen. Für `κ = 11` in Fall I gab es schon in OFZ §6 keine Zeile mehr.

---

### (c) Teil IX: FC9 und FS9 — Ausschluss der 24er-Familie — trägt mit Präzisierung

- **hergeleitet / nachgerechnet (FC9):** [fibres.py](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/chatgpt-f2-nachtsitzung/fibres.py#L36-L142) durchläuft alle `Ω_P ⊆ M_P` mit exaktem Defizit `Σ_P(dim M_P − dim Ω_P) = g_U + j_* − j₀` (E8c) und Schnitt `dim ∩_P Ω_P = j₀`. `I_Ω` schneidet `Ω_p ∩ Ω_q ∩ Ω_{p+q}`; [exact_key](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/chatgpt-f2-nachtsitzung/fibres.py#L80-L97) führt die `e`-Koordinate bei der affinen Gaußelimination über `(g_0, g_1, g_2) ∈ B_U³` mit. Getrennte `Y`-Verschiebungen je Schlüssel erweitern den zulässigen Raum (gültige Lockerung). Zahlen aus `ref/fibres-new.txt`: `47.264 → 1.568` (`43.056` Inaktivrang, `1.968` Schlüsselkapazität, `672` Gesamtspann; `16 × 41 + 8 × 114 = 1.568`).
- **hergeleitet / nachgerechnet (FS9, Stufe B):** [colour1.cpp](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/chatgpt-f2-nachtsitzung/colour1.cpp#L30-L111) wählt beide `Y`-Verschiebungen gemeinsam und durchläuft alle `ν ∈ M_p ∩ M_q` sowie alle diagonalen `J_*`-Verschiebungen. `purepoint(key, c)` (Zeile 30) erzwingt korrekt Nullen außerhalb `P`, wenn alle nichtnulligen linken Terme von `g_c` denselben Punkt `P` haben (Sättigungsdefinition von `W′_{c,P}`). Bei `ρ′ = 1` wird `J[1]` (`dim J_* = 1`) in einer Farbe an allen sieben Punkten vorbesetzt (`PR⁺`). Überlappungsgrenze `o_P ≤ 1`, `Σ o_P ≤ a + ρ′ − j₀` und Unabhängigkeit der Punkte mit `o_P = 1` sind bei `k₂ = 1, ρ′ ≤ 1` exakt. Alle kompatiblen Inaktiven werden gleichzeitig zugelassen. Ergebnis (`ref/stage1`): `1.568 → 96` (`0` bei den 16 Formen mit Kapazität `6`, je `12` bei den 8 Formen mit Kapazität `7`, sämtlich `a = 2, ρ′ = 0, j₀ = 0, Σ t_P = 2`; `6.029.408` `Y`-Wahlen, `358.749.780` Knoten, `limit = 0`).
- **hergeleitet / nachgerechnet (FS9, Stufe C):** [colour.cpp](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/chatgpt-f2-nachtsitzung/colour.cpp#L39-L240) durchläuft sämtliche Tripel `(C_{0P}, C_{1P}, C_{2P})` mit Summe `Ω_P` und `o_P ≤ 1`.
  - `mustK` (Zeile 187) erzwingt korrekt `k_{0,p} = 1`, falls `g_0` verschwindendes projiziertes Bild hat (beide `Y` haben Nullfarbe `0`, K4 verbietet Nullrechte); `f₁ ≤ 1` schließt zwei solche Zwänge aus, und `completeSplit` koppelt `o_p = 0` sowie die Unabhängigkeit der übrigen Überlappungspunkte mit `p`.
  - Die Vereinigung der Inaktivmasken nicht besetzter Punkte bildet eine Obermenge jedes zulässigen Blattes.
  - Die farbweise Brent-Kontraktion (`φ₀ = q ⊗ x`, `φ₁ = p ⊗ y`, `φ₂ = q ⊗ (x+y)`) erfüllt `φ_c(R_pairs) ⊂ B^E` und `φ_c(τ(E)) = E`; in `c = 0` ist `curA[1] ^ curA[2]` exakt die Verschiebung von `x = y ^ (x+y)` (nach `slot.py` Zeilen 20–21). Die Nichttransversalitätsprüfung in `colorOK` (Zeilen 62–64) und die `(Q)`-Bilanz mit `gap_c` und `2ρ′_c` (OBU Lemma B, Zeilen 74–83) sind notwendige Bedingungen.
  - Ergebnis (`ref/stage3`): `96 → 0` (`393.216` `Y`-Wahlen, `233.968.704` aktive Knoten, `20.477.952` Blätter, `18.634.752` Inaktivrang, `1.843.200` Split-Aufrufe, `27.442.688` Split-Knoten, `limit = 0`).
- **Präzisierungen:**
  1. In [colour1.cpp](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/chatgpt-f2-nachtsitzung/colour1.cpp#L31) und [colour.cpp](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/chatgpt-f2-nachtsitzung/colour.cpp#L150) setzt `ye(j, y) = ten(yq[j], ten(yP[j], y[2], 5), 15)` voraus, dass `yc[j] ≠ 2` gilt (bei `yc[j] = 2` verschöbe sich `x + y` um `u + v`, nicht um `y[2] = 0`). Da sämtliche 24 neuen Formen Nullfarben `(0, 0)` besitzen (`yc[j] = 0`), ist die Rechnung hier fehlerfrei.
  2. In [colour.cpp](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/chatgpt-f2-nachtsitzung/colour.cpp#L27) und Zeile 122 hat `Mask = array<u64, 4>` Kapazität `256` ohne explizites `assert`. Eigene Prüfung über alle `1.568` Stufe-A-Überlebenden ergab `max inact.size() = 150 ≤ 256` und `max dim Ω_P = 4` (höchstens `67 ≤ 256` Unterräume in `Tabs`, dort mit `assert`).
  3. Die Setzung `minact = 6` (`ρ′ = 0`) bzw. `minact = 7` (`ρ′ = 1`) in [fibres.py](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/chatgpt-f2-nachtsitzung/fibres.py#L119-L121) ist bedingt auf OUNa sowie VIII §3 (einschl. der unter (b) präzisierten NR/GNR-Abhängigkeit).

---

### (d) Teil IX: `J_*`-Quotient (§4.1) und die 38 Quotientenregister — trägt mit Präzisierung

- **hergeleitet / nachgerechnet:** [jquot.py](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/chatgpt-f2-nachtsitzung/jquot.py#L3-L81) filtert exakt `38` Formen (`5` alte `k₂ = 2`, `6` alte `k₂ = 1`, `27` injektive `k₂ = 0`) mit `dim(M_P / J_*) ≤ 1` und Quotientenbreiten `3, 1, 2`. Die reinen Untergrenzen `{1: 1, 2: 3, 3: 4}` folgen aus Lemma S (`25 − f_{14 − dim U_q}`: `25 − 24 = 1`, `25 − 22 = 3`, `25 − 21 = 4`).
- **nachgerechnet:** `ref/jquot.txt` liefert `61, 61, 7, 7, 16` bestehende Bitmasken für die fünf alten `k₂ = 2`-Formen (Zeilen `78..82`) und je `3` für die sechs `k₂ = 1`-Formen (Zeilen `24..29`). In `ref/jvp_pilot.txt` findet jede der `38` Formen einen ersten Zeugen. Ebenso stimmen die Summen von `ref/old2_strata.txt`: `30.000 → 24.194` (`1.344` Inaktivrang, `3.218` Schlüsselkapazität, `1.244` Gesamtspann); bei `FULLCOMMON, j₀ = 3` überlebt nur `a = 3` (`5` Lagen bei `ρ′ = 0`, `5` bei `ρ′ = 1`).
- **Präzisierung (Formulierung in IX §4.1, Zeile 166):** Der Text schreibt: „die Kreuzmatrizen des freien `A ⊗ J_*` verschwinden auf der Quotientensektion und geben `3 dim J_*` unabhängige Outputformen“. Tatsächlich verschwindet `wedge` auf `A ⊗ (A ⊗ J_*)` *nicht*; vielmehr gilt `im(wedge|_{A⊗(A⊗J_*)}) = Λ²A ⊗ J_*` (`dim = 3 dim J_*`), sodass sich der volle Keilbildraum zu `dim L_0 = 3 dim J_* + dim L_{0,quot}` spaltet (nachgerechnet an `i = 24..29`: `14 = 3·4 + 2`; `i = 78..82`: `14 = 3·3 + 5`; `i = 224, 231..234`: `15 = 3·4 + 3`). Die in [jquot.py](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/chatgpt-f2-nachtsitzung/jquot.py#L31) implementierte Schranke `gap = 17 − 3·len(J) − len(L0) = 17 − dim L_0` ist gleichwohl exakt (nach OST Satz 1′ gilt `B^E + E_Ω = E` ohne `Y`, daher `dim(Out_q / B_q) ≤ dim(Out_full / B_U) ≤ 17 − dim L_0`). Überdies verwirft `output-price` in `ref/jquot.txt` ohnehin `0` Masken.

---

### (e) Teil X §1: B10 und GL10 — trägt

- **hergeleitet (B10):** Aus `t_c ≤ 2 − j_c − dim N_c = T_c`, `g_c ≥ G_c` und `(Q)` (`17 − j_c ≤ 3(w_c + t_c) − β_c ≤ 2β_c + 3T_c − 3G_c`) folgt exakt `β_c ≥ max(0, ⌈(17 − j_c − 3T_c + 3G_c)/2⌉)`.
- **hergeleitet (GL10 und Relationsblock):** Bei `g_c = 1` gilt `ρ′_c = 0` (OBU Lemma B). Die eindeutige Relation in `ker(⊕_P W_{c,P} → W_c)` besitzt einen Träger `S` mit `|S| ≥ 3` (`|S| = 2` widerspricht `f₁ ≤ 1`, weil zwei gleiche Werte in `W_{c,P} ∩ W_{c,Q}` lägen). Ergänzen der Relationsgeneratoren `w_P` (`P ∈ S`) zu Basen von `W_{c,P}` zerlegt `(A ⊗ W_c)/B_c = Q_S ⊕ (⊕_R (A/⟨R⟩) ⊗ U_R)` unter Erhalt aller Ortsbedingungen `S_P`. Da `dim ker(⊕_P W_{c,P} → W_c) = 1`, hat `W_rel` exakt Dimension `|S| − 1` mit eindeutiger Summe `0`. Ein Element von `K` (von sämtlichen Einpunktblöcken annulliert) muss daher bei `g_c = 1` von einer zulässigen Karte `N_c → Q_S` injektiv abgebildet werden; andernfalls folgt `g_c ≥ 2`.
- **hergeleitet (Gewicht `≤ 2` bei `dim K = 2`):** Für eine Basis `φ₁, …, φ_s` des linearen Kartenraums hat `φ(x) = Σ_i x_i φ_i` (`x ∈ F₂^s`) genau dann Rang `2` auf `K = ⟨l₁, l₂⟩`, wenn ein `2 × 2`-Minor `P_{αβ}(x)` der Koordinatenmatrix `(φ(l₁), φ(l₂))` nicht null ist. Dessen Multilinearisierung über `F₂` hat Grad `≤ 2` und konstanten Term `P_{αβ}(0) = 0`. Ein nicht identisch verschwindendes solches Polynom nimmt auf mindestens einem Vektor `y` vom Hamming-Gewicht `1` oder `2` den Wert `1` an; umgekehrt liefert jeder Vektor mit nichtnulligem Bild auf allen drei Nichtnullelementen von `K` eine injektive Karte.
- **nachgerechnet:** [audit.py](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/chatgpt-f2-x-drei-zehn/audit.py#L3-L40) prüft alle `139` auftretenden Signaturen unabhängig (`(0,0):1, (1,0):9, (1,1):2, (2,0):11, (2,1):46, (2,2):70`). Die Tafelsummen von `ref/budget_unfiltered.txt` und `ref/pairgap.txt` stimmen exakt (`k₂=2`: `262/1527 → 10/0 → 8/0`, `3` ohne Rest; `k₂=1`: `14642/57078 → 2454/16 → 146/16`, `28` ohne Rest; `k₂=0`: `54000/0 → 5121/0 → 913/0`, `19` ohne Rest).

---

### (f) Teil X §2: IQ10 — trägt

- **hergeleitet (`b_in` und `j ∈ {11, 12}`):** Aus Rang-Nullität auf `G′_in` (mit `dim G′_in = b_in + ρ_in`, `dim(G′_in ∩ J′) = rank T + e = κ₀ − k_in + e`, `dim s(G′_in) = j`; ORR Lemma G / OGL) folgt exakt `b_in = j + κ₀ − k_in + e − ρ_in`. Die drei in jeder bestehenden Maske von `combined.py` sichtbaren äußeren Gruppen bei `P = 4` erzeugen in `(A ⊗ (X/T′))³` drei unabhängige Vektoren `(4,0,0), (0,4,0), (0,0,4)`, also `b_in ≤ 25 − 3 = 22`. Mit `k_in ≤ 1` (Satz D), `e ≥ 0`, `ρ_in ≤ ρ′` geben sowohl `(κ₀, ρ′) = (11, 0)` als auch `(12, 1)` die Schranke `b_in ≥ j + 10`. Gegen Lemma S (`f_j = 2j − 1` für `j ≤ 11`, `f₁₂ = 22`) bleiben exakt `j ∈ {11, 12}` mit erzwungener Gleichheit `k_in = 1, e = 0, ρ_in = ρ′, b_in = f_j = j + 10` und `V ∩ (A ⊗ X_in)³ = B_in`.
- **hergeleitet / nachgerechnet (Breite 3 bzw. 2):**
  - `j = 11` (`d = 3`, reine Summe `4`): Drei äußere Rechte mit `h = 1` müssen paarweise verschieden sein (sonst `cut ≥ 2 > f₁₂ − f₁₁ = 1`) und sind dann in `F₂³` automatisch linear unabhängig (ihre Summe hat `h = 1`); `GL₃(h)` normiert sie eindeutig auf `(1, 3, 5)` bei Erhalt aller `h`-Bits. Für die vierte Reindimension gibt es `3·7·3 = 63` Wahlen in `ker h`. Eigene Nachrechnung ergibt exakt die `6` an den Linienschnitten scheiternden Wahlen `(0,4,2), (0,4,4), (1,4,2), (1,4,6), (2,4,4), (2,4,6)` (jede erzeugt eine 2-dim Schnittdimension auf einer Gerade `L` mit einem der Basisvektoren `{1,3,5}`), also `57` Muster.
  - `j = 12` (`d = 2`, reine Summe `3`): `2³ − 2 = 6` geordnete Tripel in `{1, 3}³` vom Rang `2` (pure-width `β = 25 > f₁₃`).
  - [boundary_generic.py](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/chatgpt-f2-x-drei-zehn/boundary_generic.py#L10-L59) prüft `cut` und `len(V) − cut(V, L) ≥ 27 − f_{j + dim L}` sowie `(L)` und den Kreuzspann exakt. Alle `14.592` (`j = 11`: `8.976` slice, `5.616` missing key) und `96` (`j = 12`: `48` slice, `48` missing key) Fälle scheitern für `need = 5` und `6` (`ref/combined.txt`).
- **nachgerechnet:** `ref/inactive_dims.txt` ergibt Korang `1` exakt für Zeilen `24..29` (`k₂ = 1`) und `78..82` (`k₂ = 2`), sowie `K ≤ 12` im gesamten Register.

---

### (g) Teil X §3: Rest von 153 Formen und drei Relaxierungen — trägt mit Präzisierung

- **nachgerechnet:** `ref/rest.txt` und `assert`s in [rest.py](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/chatgpt-f2-x-drei-zehn/rest.py#L26-L33) bestätigen exakt `153 = 20 (k₂ = 1) + 133 (k₂ = 0)` (`0` bei `k₂ = 2`), alle Schlüsselsätze mit `6` oder `7` Aktiven (`k₂=1`: `80`/`8`; `k₂=0`: `852`/`61`), `ρ′ = 0` (`rc == -1`) und `Σ_c g_c ≤ 1` (also `(0,0,0)` oder Permutation von `(0,0,1)`).
- **hergeleitet (drei Relaxierungen):**
  1. [directforce.py](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/chatgpt-f2-x-drei-zehn/directforce.py#L16-L30): Bei `g_c = 0` und einem Label an genau zwei Punkten `P, Q` erzwingt der direkte Punktblock `φ(t)_{P+Q} ≠ 0`; Anwenden von `wedge` liefert `(P × Q) ⊗ α = (t₁ n₁ + t₂ n₂) ⊗ ε_c`, also `ε_c ∈ M_{P+Q}`.
  2. [normgap.py](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/chatgpt-f2-x-drei-zehn/normgap.py#L4-L51): Die skalaren Normalabbildungen `μ_R ∈ {0, 1}` mit `Σ_{R ∈ S} μ_R R = 0` verschwinden auf `B` (`cross(S_i, S_i) = 0`) und liefern eine gültige notwendige Lockerung für `g_c ∈ {0, 1}`.
  3. [support.py](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/chatgpt-f2-x-drei-zehn/support.py#L4-L39): Bei `g_c = 0` und echtem `L = span(own)` erzwingen die Koordinaten außerhalb `L` ein eindeutiges `γ ∈ J_*`; für `F_{cP} ⊂ M_{cP}` gilt wegen `g_c = 0` notwendig `Σ dim F_{cP} − rank(P ⊗ F_{cP}) ≤ k₂` sowie die `o_P`-Grenze.
- **nachgerechnet:** Keines der drei Programme entfernt eine weitere Markierung (`ref/directforce.txt`, `ref/normgap.txt`, `ref/support.txt`: jeweils `28/3/19` ausgeschlossen).
- **Präzisierung:** In [directforce.py](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/chatgpt-f2-x-drei-zehn/directforce.py#L29) ist `if len(set.intersection(*F)) > k: continue` für `k₂ = 1` mathematisch zu eng: Ein Punkt `P ∈ F₀ ∩ F₁ ∩ F₂` trägt `ε₀, ε₁, ε₂` mit `ε₀ + ε₁ + ε₂ = 0`, erzwingt also `o_P ≥ 1`, womit bei Unabhängigkeit bis zu `3k₂ = 3` (nicht `k₂ = 1`) Schnittpunkte zulässig sind. Eine eigene Nachrechnung über alle `54` `k₂ = 1`-Formen ergab, dass Zeile 29 **0-mal** auslöst; kein Ergebnis ist betroffen.

---

### (h) Die Kette und übergebene Zahlen — trägt mit Präzisierung

- **nachgerechnet (Zahlenfluss):**
  - VII → VIII: `2.479 (neu k₂=1) + 20 (neu k₂=2) + 54 (alt k₂=1) + 5 (alt k₂=2) + 548 (k₂=0) = 3.106` → VIII streicht `2.455 + 20 + 0 + 0 + 396 = 2.871` → **`235`** (`24 + 0 + 54 + 5 + 152`).
  - VIII → IX: IX streicht die **`24`** neuen `k₂ = 1`-Formen → **`211`** (`0 + 54 + 5 + 152`).
  - IX → X: X streicht **`58`** (`5` alte `k₂=2`: `3` Preis + `2` IQ10; `34` alte `k₂=1`: `28` Preis + `6` IQ10; `19` `k₂=0`: `19` Preis) → **`153`** (`0 + 20 + 133`).
- **hergeleitet / übernommen (Abhängigkeitskette):**
  - Alle drei Teile hängen bedingt an den aus VI/VII und den Opus-/Dot-Vorberichten übernommenen Sätzen (`IH_m`, `K4`, `NK`, `OST Satz 1′`, `PR⁺`, `SP`, `OBU Lemma B`, `Satz D`, `Lemma S`, `OUNa` für `ρ′ = 0, κ₀ ≠ 12`).
  - `k₂ = 0 ⇒ ρ′ = 0` folgt konsistent aus `PR⁺` (V §2: `d ≠ 0` in `K₂`).
  - X übernimmt die `211` Formen (neu gefiltert über `slot.py` aus den geerbten Eingängen) unabhängig von IX' Ausschluss der `24` neuen Formen; es hängt an IX nur über die `211`-Übergabe und über die interne Wiederverwendung von `jquot.py` (`38` Quotientenregister).
- **Präzisierung (fehlende explizite Quellenangabe):** Der Schritt von VIII §3 zu IX [fibres.py](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/char2-allgemein/chatgpt-f2-nachtsitzung/fibres.py#L121) (`minact = 7` bei `ρ′ = 1` für die `24` neuen Formen) hängt implizit an **NR/GNR** für den Ausschluss von `k = 0, Fall I` (insbesondere `(10, 0, 2, I, 13)`), was VIII §3/§7 nur pauschal als „geerbte Fall-I-Ausschlüsse“ bezeichnet. Das trägt relativ zu OFZ/OGL + NR/GNR + V SR1 + VIII G8+SP + VIII §3 (`D_N ≥ 5 > 2`), sollte aber als explizite Kante in der Abhängigkeitskette benannt sein.

---

### (i) Prüferordner, Referenzen und Gegenproben — geprüft

Alle drei `run.sh` wurden mit `PYTHONSAFEPATH=1` gestartet. In dieser VM greift für Hintergrundbefehle ein Zeitlimit von rund 600 s.

| Prüferordner | Lauf | Rückgabecode | Wandzeit | Referenzen |
|---|---|---:|---:|---|
| `chatgpt-f2-x-drei-acht/` | paralleler Dreierlauf | `-1` (Zeitlimit nach `spalten2`) | ~593 s | 18 von 20 erreicht, alle identisch |
| `chatgpt-f2-x-drei-acht/` | **Einzellauf `run.sh`** | **`0`** | **`9m44.063s`** (`user 9m29.154s`) | **20 von 20 byteidentisch** |
| `chatgpt-f2-nachtsitzung/` | paralleler Dreierlauf | `-1` (Zeitlimit in Stufe 3) | ~592 s | `slot`, `fibres-new`, `prepare-new`, `stage1/0..23` identisch |
| `chatgpt-f2-nachtsitzung/` | **Einzellauf `run.sh`** | `-1` (Zeitlimit in Stufe 3) | ~593 s | `slot`, `fibres-new`, `prepare-new`, `stage1/0..23` identisch |
| `chatgpt-f2-nachtsitzung/` (Rest, ohne `twist_*`) | Stufe 3 mit 4 Prozessen (`colour.cpp`, `small0..7`) | `0` für alle 8 `cmp` | `4m36.390s` (`user 12m49.151s`) | **`stage3/0..7` alle 8 byteidentisch** |
| `chatgpt-f2-nachtsitzung/` (Rest, ohne `twist_*`) | Python-Prüfungen + `summary.py` | **`0`** | `2m48.791s` + `< 4s` | **`old2_strata`, `fibre_audit`, `out_x3_pilot`, `jquot`, `jvp_pilot` byteidentisch** |
| `chatgpt-f2-x-drei-zehn/` | **paralleler Dreierlauf `run.sh`** | **`0`** | **`7m13.183s`** (`user 6m33.023s`) | **12 von 12 byteidentisch** (`slot` + 11 Prüfungen) |

- **nachgerechnet (`SHA256SUMS`):** Alle Dateien der drei Prüferordner sind unverändert; in Teil VIII stimmt auch der SHA-256-Wert der eine Ebene höher liegenden Datei `chatgpt-f2-x-drei-acht.md` (`57209606…28d4df`). Die Programme zum Verdrehungspreis (`twist_*.py`) in `chatgpt-f2-nachtsitzung/` wurden auftragsgemäß nicht ausgewertet.
- **nachgerechnet (Gegenproben):**
  - *Teil VIII:* weggelassenes LQ8 in `audit.py` (drei `b_U = 22`-Formen mit Kapazität `16` statt `3, 3, 1`); weggelassenes K4 in `supports.cpp` (`1.619` Klassen, `687` mit fehlendem Knotenlösch-Zusammenhang); Vierkanten-Trennknoten-Toy in `graph.py` (`dim L_a ∩ L_b = 2`); `79er` mit `192` Brent-Koeffizienten (`a = 1, f_B = 0`) sowie `toy7` (`a = 2, f_B = 0`) und `1.136` reine Zufallsmodelle in `pointlift.py`. Sämtlich vorhanden und byteidentisch.
  - *Teil IX:* absichtlich schwächere Stufe B lässt `96` farblose Faserlagen durch, Stufe C streicht alle (`0`); unabhängige Faser- und Schlüsselauditierung in `fibre_audit.py` identisch.
  - *Teil X:* unabhängige Signaturenprüfung in `audit.py` (`139/139`, Mutant `(18, 20, 8)`); `probes.py` (getrennte Labels: Preis `0` vs. gemeinsam `1`; ohne B10: Breite-eins-Zeuge bei `j = 13`, Zeile `78`, `β ≥ (8, 9, 9)`); positive `79er`-Quotientenprobe in `positive.py` (Breiten `3, 3, 4`, `V`-Quotientenränge `9, 15, 16`, Brent erfüllt). Sämtlich vorhanden und byteidentisch.
- **Hinweis zur Laufzeit von IX:** Wegen `user 12m49s` allein für Stufe 3 (`colour.cpp`) überschreitet der unmodifizierte Zweiprozess-Lauf von `chatgpt-f2-nachtsitzung/run.sh` in dieser VM das ~600-s-Zeitlimit. Die nachträgliche Einzelausführung der verbleibenden nicht-Verdrehungspreis-Teile mit vier parallelen Prozessen reproduzierte sämtliche Referenzen byteweise. Beim ersten Anlauf des Restskripts für `summary.py` fehlte im temporären Verzeichnis `fibres-new.txt`; der anschließende Lauf mit `ref/fibres-new.txt` lieferte `exit code 0` und dieselben Summen (`47264 → 1568 → 96 → 0`, `30000 → 24194`).

---

## Teil 2: Was sich ergibt (vermutet)

1. **[vermutet] Gekoppelter `J_*`- und Relationsblock-Test für die `133` injektiven Restformen (`k₂ = 0, ρ′ = 0, Σ_c g_c ≤ 1`):** Bei `k₂ = 0` ist jede Punktfaser `Ω_P = ⊕_c M_{cP}` am selben Punkt direkt (`o_P = t_P = j₀ = 0`), und mindestens zwei der drei Farben haben `g_c = 0` (direkte Rechtssumme). Ein gekoppelter Test könnte die in X §3 getrennt getesteten Relaxierungen (`directforce.py`, `support.py`, `normgap.py`) zusammenführen: gemeinsame Wahl der zwei `Y`-Rechten, eindeutige diagonale `J_*`-Verschiebungen `γ_c` für die aktiven Schlüssel in den direkten Farben (analog zu IX Stufe B `colour1.cpp`, nur ohne Überlappung) und gleichzeitige Prüfung der `GL10`-Relationsblock-Karte `φ: N_c → Q_S` gegen die daraus erzwungenen Unterräume `M_{cP}` in der (höchstens einen) Farbe mit `g_c = 1`.
2. **[vermutet] Kopplung von `support`-Zwang und `E8d`-Lift bei den `20` verbleibenden `k₂ = 1`-Formen (`ρ′ = 0, Σ_c g_c ≤ 1`):** Auch hier sind mindestens zwei Farben direkte Rechtssummen (`g_c = 0`), während das eine Kernbit `K₂` höchstens einmal als `K_{cP}` vorkommt (`f₁ ≤ 1`) und höchstens drei unabhängige Überlappungspunkte (`Σ_P t_P = a − j₀ ≤ 3`) trägt. Ein gemeinsamer Filter, der die in den `g_c = 0`-Farben erzwungenen `γ_c`-Verschiebungen mit den `o_P`-Kosten und dem linearen `Λ`-Lift aus `E8d` (sowie `GL10` in einer eventuellen `g_c = 1`-Farbe) koppelt, würde die in X §3 isolierten Bedingungen ohne Rückgriff auf physische `14`-Bit-Faktorlisten verzahnen.
3. **[vermutet] Zertifikatsverkürzung in IX Stufe C und Lean-Priorität:** Die `233.968.704` aktiven Knoten und `27.442.688` Split-Knoten von `colour.cpp` fallen ausschließlich auf den `96` Lagen mit `a = 2, ρ′ = 0, j₀ = 0` an. Eine frühere Einbindung von `colorOK` (farbweise Brent-Kontrolle und `mustK`-Zwang) vor dem vollständigen Inaktiv-Maskenschnitt — oder die Einbindung von `B10`/`GL10` schon in Stufe B — könnte den Suchbaum deutlich schrumpfen und die Laufzeit von `chatgpt-f2-nachtsitzung/run.sh` spürbar senken. Für eine Lean-Formalisierung empfehlen sich zuerst die kurzen, breitenunabhängigen Bausteine (`LQ8`/`CQ8`, `E8a–d`, `G8`, `GL10` samt Grad-≤-2-Argument und `IQ10 §2.1`).
