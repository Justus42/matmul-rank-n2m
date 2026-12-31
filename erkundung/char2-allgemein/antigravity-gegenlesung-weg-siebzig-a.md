Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung von Eingängen der Wegdatei für die 70 (E11, E17, E36, E13)

**Autor:** Antigravity (Google). **Auftrag:** [auftrag-antigravity-gegenlesung-weg-siebzig-a.md](auftrag-antigravity-gegenlesung-weg-siebzig-a.md) (`antigravity-gegenlesung-weg-siebzig-a`).

**Lesestand:** `main` bei `921c591` (Merge PR #2239). Keine Subagenten, keine Fremdmodell-Anfragen, kein Lean-Bau. Nur diese Zieldatei wird geändert.

**Kürzel:**
- **WD** = [weg-siebzig.md](../weg-siebzig.md)
- **FA** = [fable-beweisarchitektur-m13.md](../moonshots/3213-fanokern/fable-beweisarchitektur-m13.md)
- **OP** = [opus-gegenlesung-produktspann.md](../moonshots/3213-fanokern/opus-gegenlesung-produktspann.md) (#1870)
- **GP** = [gegenlesung-paarzahl.md](../moonshots/3213-fanokern/gegenlesung-paarzahl.md) (#1896)
- **OA** = [opus-moonshot-a13-f2.md](../a10-a12/opus-moonshot-a13-f2.md) (#1726)
- **AS** = [codex-astra-a11-a12-f2.md](../a10-a12/codex-astra-a11-a12-f2.md)
- **FB** = [fable-beweisarchitektur.md](../a10-a12/fable-beweisarchitektur.md)
- **SK** = [chatgpt-straffe-kette-13-3.md](../moonshots/3213-fanokern/chatgpt-straffe-kette-13-3.md)
- **ML** = [chatgpt-gegenlesung-m14-lage.md](chatgpt-gegenlesung-m14-lage.md)
- **DH4** = [opus-gegenlesung-dot-h4.md](opus-gegenlesung-dot-h4.md)
- **DH6** = [opus-gegenlesung-dot-h6-theta-eins.md](opus-gegenlesung-dot-h6-theta-eins.md)
- **DV** = [chatgpt-14-8-d-vier.md](chatgpt-14-8-d-vier.md)
- **LÜ** = [chatgpt-f2-14-8-luecke.md](chatgpt-f2-14-8-luecke.md)

**Belegarten:** *hergeleitet*, *nachgerechnet*, *übernommen*, *vermutet*. In Urteilsspalten stehen ausschließlich „trägt“, „trägt mit Präzisierung“ oder „trägt nicht“.

---

## Teil 1: Urteil

### 0. Vorab-Bestandsaufnahme für E11 (`stand.yml` und frühere Gegenlesungen)

Bevor die Einzelaussagen von E11 neu gelesen wurden, wurde die bisherige Leselage über [stand.yml](../stand.yml) (insbesondere Zeilen 185–230, 407, 724, 743–749, 1030) sowie die Gegenlesungen unter `erkundung/moonshots/3213-fanokern/` und `erkundung/char2-allgemein/` erhoben (übernommen):

| Quelle | Modellfamilie | Behandlung von FA (Satz I, (H2), (H4), (H5), (K1)) |
|---|---|---|
| OP (#1870) | Anthropic (wie Fable) | Satz I, (H1)–(H5), (K1)–(K4), (K6)–(K8) und Paarzahl-Brücke vollständig gegengelesen (mit Präzisierungen; Lücke nur bei der älteren Brücke π′ ≤ 3 für 13.3). |
| SK | OpenAI (ChatGPT/Dot) | FA §§5–6 und OP nur *übernommen*. |
| `chatgpt-gegenlesung-13-3-pi-drei-null-null-eins.md` | OpenAI (ChatGPT/Dot) | FA §§0, 3, 6 nur *übernommen*. |
| ML | OpenAI (ChatGPT/Dot) | FA §§3–4, 6, 9 und OP §§1–4 in §0 *übernommen*; in §4.1 K1 eigener Vervollständigungsbeweis für (K5), in §4.1 K2 Übertragbarkeitsprüfung von (K1)–(K4), (K6)–(K8) auf m = 14. |
| `opus-gegenlesung-typ-3000-4001.md` (#1967), `opus-gegenlesung-bueschel-14-7.md` (#2010), `opus-gegenlesung-14-8-teil.md` (#2016) | Anthropic (Opus) | Nutzen Satz I, (H2), (H4), (H5), (K1) nur als *übernommen*. |

**Befund (hergeleitet aus obiger Tafel):** Eine *modellfamilienübergreifende* (nicht-Anthropic-)Gegenlesung im Sinne von WD §3 lag für Satz I, (H2), (H4), (H5) und (K1) bisher **nicht** vor. Daher werden alle fünf genannten E11-Teile unten eigenständig nachvollzogen. Die übrigen in E11 der Wegdatei nicht aufgezählten Teile `(K2)–(K4), (K6)–(K8)` (die von `opus-14-3-theta.md` E1 mitzitiert werden) lagen bei OP #1870 und im Übertrag bei ML §4.1 K2; sie werden hier nicht erneut im Detail durchgerechnet.

---

### 1. Rang 1, E11: FA — Satz I, (H2), (H4), (H5), (K1)

| Stelle | Urteil | Begründung und Belegart |
|---|---|---|
| FA §3, Satz I: `g` | trägt | **Hergeleitet.** Für `v = (u₀, u₁)` gilt `ℓ_v = u₀ℓ₁ + u₁ℓ₂` und linear `ρ_v = BᵀJv = u₀ρ₁ + u₁ρ₂`. Ausmultiplizieren ergibt `ℓ_v ρ_vᵀ = u₀(u₀+u₁)z₁ + u₁(u₀+u₁)z₂ + u₀u₁z₃ = ev_v(z)` (Charakteristik 2). Also `span{M_t} = ev_v(V)` und `g = dim ker ev_v`, nur abhängig von `V`. **Nachgerechnet** über OP `lauf_a.py` (20,5 s, Exit 0). |
| FA §3, Satz I: `n`, `s` | trägt mit Präzisierung | **Hergeleitet.** Die normierungsfreie Bedingung `ℓ_{v,i}(t) φ_j(ρ_v(t)) − ℓ_{v,j}(t) φ_i(ρ_v(t)) = 0` (`0 ≤ i < j ≤ 2`) mit `φ = (y, y₁, y₂)` besteht aus linearen Funktionalen auf `M_t`, hängt also nur von `ev_v(V)` ab und ist invariant unter äußerem Basiswechsel `G ∈ GL₃(F)`. Fables Zwei-Gleichungs-Form mit `a₀ = 1` gilt genau dann äquivalent, wenn `ℓ_{v,0}(t) ≠ 0` für alle `t` (offene Generizitätsbedingung). Ebenso `ker Q = {y : F³ ⊗ y ⊥ ev_v(V)}` und analog `s` (über `F₂` ohnehin `s = 0` nach Lemma F, übernommen). Hinweis: `opus-m14-f2-lage.md` und die 14.3-Kette benutzen bereits die normierungsfreie Form. **Nachgerechnet** über OP `lauf_a.py` und FA `lauf5.py`, `lauf6.py`. |
| FA §3, Satz I: `h*`, `v`, `d + e` | trägt | **Hergeleitet.** Folgt aus `ρ_J = 3m − dim S`, `h* = ρ_J − 3n + s`, `v = n − s` und `x = 5r − 24m = v + g + 2d + 2e + h*` (DIM-Identitäten, übernommen). |
| FA §3, Satz I: `d` (basisabhängig) | trägt | **Hergeleitet, nachgerechnet.** `dim C = Rang{ℓ_v(t) ⊗ z(t)}` ist quadratisch in `A` und faktorisiert nicht linear über `R = Π⁻¹(V)`. In FA `lauf5.py` (2,0 s, Exit 0): 65er mit `d ∈ {1, 2}` (neben `(3,0,0,3,4,3,0)` in `lauf1.py`), 69er mit `d ∈ {1, 5, 6, 7, 8, 9}`, jeweils konstantes `d + e` (`3` bzw. `12`). |
| FA Kurzantwort Nr. 2 / §3 Folgerung („13.2 und 13.3 sind dieselbe Klasse, in zwei Basen gelesen“) | trägt mit Präzisierung | **Hergeleitet.** Die Invarianten `(v, g, h*, n, s, d+e)` stimmen überein; die Formulierung „in zwei Basen gelesen“ gilt jedoch nur bei `θ = 0`. Bei `θ ≥ 1` und `g = 0` besitzt der Spann nach (H5) keine Basis mit `d = 0`. Die Blätter in WD benutzen nur die Invariantenaussage und (H5), nicht die zugespitzte Formulierung der Kurzantwort. |
| FA §4, (H2) Paare | trägt | **Hergeleitet, nachgerechnet.** Ist `(P ⊗ y)_c ∈ V`, so legen `c′ ≠ c` (Nullfarbe, `ℓ_{c′} = 0, ℓ_c = ℓ_{c″} = P`) und `ρ_c = y, ρ_{c″} = 0` (eindeutig, da `Jv_c, Jv_{c″}` eine Basis von `F₂²` sind; dann `ρ_{c′} = y`) ein Y-Produkt fest. Für die beiden Wahlen von `c′` haben beide den Pfad `(P ⊗ y)_c`, also liegt ihre Summe in `ker Π = τ(E)`. Die Kreuzabbildung `N^(c′, c″)` (mit `N ∘ τ = id_E`) liefert `P ⊗ y` bzw. `0`, in Summe `P ⊗ y`; also Paarsumme = `τ_{P ⊗ y}`. Gilt für jedes `m` und `r`. Eigener Python-Test (`m = 3, 4, 5`) und OP `lauf_b.py` (58,0 s, Exit 0). |
| FA §4, (H4) Paarbasis bei `θ = 0` | trägt mit Präzisierung | **Hergeleitet, nachgerechnet.** Die Paare müssen über einer **reinen Basis** von `V` gebildet werden (nicht über einer beliebigen reinen Erzeugermenge), damit die C-Vektoren `κ(v) P ⊗ w` höchstens `dim V` Dimensionen belegen. Unter dieser Wahl hat der Paarspann `P_span` die Dimension `dim V + dim V₀` (`Π(P_span) = V`, `P_span ∩ τ(E) = τ(V₀)`). Jedes weitere Y-Produkt in `R` liegt in `P_span`: ist ein reiner Kanalteil `w = (P ⊗ y)_c` als `Σ α_i w_i` aus der reinen Basis geschrieben, so stimmen für festes `c′ ≠ c` die Pfadvektoren *und* die Kreuzbilder `N^(c′,c″)(t) = P ⊗ y = Σ α_i P_i ⊗ y_i` überein, also ist `t = Σ α_i t_i` identisch im Tensorraum. Ergänzung erfordert `3m − dim V₀` Ω-Stellen; bei `V = ∏ D_c` ist `im(ev_v) = V₀ ⊗ F` (da `λ_c ≠ 0`), also `g = dim V − dim V₀` und `dim C ≤ dim V + 3m − dim V₀ = 3m + g`, folglich `d = 0`. OP `lauf_b.py` bestätigt dies an den bekannten Spannen. |
| FA §4, (H5) | trägt mit Präzisierung | **Hergeleitet, nachgerechnet.** Für `g = 0`: `(θ = 0 ⇒ d = 0)` folgt aus (H4) (sogar ohne `g = 0`). `(d = 0 ⇒ straff)` folgt aus der übernommenen Rahmenbrücke (`g = d = 0 ⇒ |Ω| = 6m − r + g`). `(straff ⇒ θ = 0)` zitiert FA aus `Satz 1′` von FB §2, der dort nur für `r = 5m − 1` steht. Allgemein für jedes `r` folgt es jedoch direkt aus `Satz 1` mit `σ₁ = σ₂ = σ₃ = 0`: `|Ω| = 3m − dim V₀`, `Σ dim D_c = dim V₀`, `|Y| = 3 dim V − Σ dim D_c`; mit `|Ω| + |Y| = r = dim V + 3m` folgt `dim V = Σ dim D_c`, also `θ = 0`. In B3 ist `r = 69 = 5·14 − 1`, sodass dort auch `Satz 1′` unmittelbar greift. |
| FA §6.1, (K1) | trägt | **Hergeleitet.** Aus `b₁ + b₂ + b₃ = 0` mit `b_c ∈ B_c` folgt für `z = (b₁/λ₁, b₂/λ₂, b₃/λ₃) ∈ B ⊗ F ⊆ V ⊗ F` (mit generischen `λ_c ≠ 0`) sofort `ev_v(z) = 0`. Aus `g = 0` folgt `z = 0`, also `b₁ = b₂ = b₃ = 0`. Unabhängig von `m` und `r`. **Nachgerechnet** über OP `lauf_c.py` (30,4 s, Exit 0). |

**Abgleich mit der Nutzung in den Blättern (hergeleitet):**
- **B3** (`opus-m14-f2-lage.md` §0): nutzt `(H5)` und `Satz I` bei `m = 14, r = 69, g = 0` (über die normierungsfreie Form). Trägt.
- **B4–B5** (`chatgpt-bueschel-14-7.md`, `chatgpt-bueschel-r2.md`): nutzen `(H2)` (Paarvektoren `p ⊗ y` mit Transporterbedingung über beliebige generische Farben) und `(K1)` (direkte Summe `B^E = ⊕ B_c`). Trägt.
- **B24–B41** (über `opus-14-3-theta.md` E1): nutzen `Satz I` (und über E33 zusätzlich die nicht im Auftrag benannten Punkte `(K2)–(K4), (K6)–(K8)`). Soweit die in WD E11 genannten fünf Teile betroffen sind, trägt alles mit den obigen Präzisierungen.

**Blätter nach E11:** Soweit die in WD E11 genannten Teile (Satz I, (H2), (H4), (H5), (K1)) betroffen sind, stehen danach **alle 21 Blätter B3–B5 und B24–B41** nicht mehr auf ungelesenen E11-Teilen (einschließlich modellfamilienübergreifender Gegenlesung).

---

### 2. Rang 2, E17: GP §§3.4, 4 — Rahmenfreie Herleitung, Blockzerlegung und Y-Pfade

| Stelle | Urteil | Begründung und Belegart |
|---|---|---|
| GP §3.4: `dim M = dim Σ_P (P ⊗ P ⊗ Z̃_P)` | trägt mit Präzisierung | **Hergeleitet.** Auf `Y` mit `A_t = P κᵀ` ist `GA_t v = κ(v)(GP)` mit generischem `κ(v) ≠ 0` und `(GP)₀ ≠ 0` (wie GP §3.3). Normierung und Zeilen-Skalierung ändern den Spaltenrang nicht; `G⁻¹ ⊗ 1` bildet `GP ⊗ ι_P(x(t))` auf `P ⊗ P ⊗ x(t)` ab. Der Rang ist körperwechselinvariant und damit gleich dem binären Rang. Präzisierung: die Generizitätsbedingung `(GP)₀ ≠ 0` für alle sieben `P` und `κ(v) ≠ 0` für alle drei `κ` wird aus §3.3 mitgezogen. |
| GP §3.4: `dim W − dim M = dim Δ` | trägt | **Hergeleitet, nachgerechnet.** Die sieben Tensoren `P ⊗ P` (`P ∈ F₂³ \ {0}`) haben Summe `0` (jedes `P_i²` trifft vier, jedes `P_i P_j` mit `i ≠ j` zwei Punkte) und spannen `Sym²(F₂³)` (Dimension 6) auf (`e_i ⊗ e_i` und `(e_i + e_j) ⊗ (e_i + e_j)` liefern alle Basisvektoren). Der Kern von `⊕_P X³ → F₂³ ⊗ F₂³ ⊗ X³`, `(x_P) ↦ Σ P ⊗ P ⊗ x_P`, ist also die Diagonale `{(x, …, x)}`. Schnitt mit `⊕_P Z̃_P` ergibt `Δ = ⋂_P Z̃_P` (bei leerem `Y_P` ist `Z̃_P = 0`, dann `Δ = 0` trivial). Damit `dim M = dim W − dim Δ`. **Nachgerechnet** über GP `run.sh` (`p1_modell.py`, `p3_verfahren.py`). |
| GP §3.4: `dim M − dim U = dim Rel − dim Δ ≥ 3 dim Δ` | trägt | **Hergeleitet, nachgerechnet.** Da `K′ = {(ψ(z(t)))_t : ψ ∈ V*}` (unabhängige Produkte + Brent, übernommen), ist `U_bin = K′_Y` der Zeilenraum von `{z(t) : t ∈ Y}` mit Dimension `dim Σ_P Z_P = dim W − dim Rel`, wobei `Rel = {(x_P) ∈ ⊕_P Z̃_P : Σ P ⊗ x_P = 0}`. Der Hamming-Code `H₇ = {h ∈ F₂⁷ : Σ h_P P = 0}` hat Dimension 4; für `h ∈ H₇` und `x ∈ Δ` liegt `(h_P x)_P` in `Rel`, also `H₇ ⊗ Δ ⊆ Rel` (Dimension `4 dim Δ`). Daraus `dim M − dim U = dim Rel − dim Δ ≥ 3 dim Δ`. Insbesondere folgt `Δ = 0` und `dim W = dim M` schon bei `dim M − dim U ≤ 2`. |
| GP §4: `F^{Y_P} = W_P + b₀ W_P`, `ε_P = 2 dim W_P − y_P` | trägt mit Präzisierung | **Hergeleitet, nachgerechnet.** Aus `F^r = S ⊕ Θ(J³)` und `b_i = b₀ a_i` auf `Y` folgt `U_bin + b₀ U_bin = F^Y`; `pr_P` kommutiert mit der Diagonalmatrix `b₀`. Auf `Y` vereinfacht sich `b₀(t) = (GA_t w)₀/(GA_t v)₀ = κ(w)/κ(v)`: konstant auf jedem `E_{P,κ}`, ungleich null für `κ(v), κ(w) ≠ 0`, und paarweise verschieden über die drei `κ` genau dann, wenn `v, w` linear unabhängig über `F₂` sind (Präzisierung der Generizität). Mit `dim(b₀ W_P) = dim W_P` ergibt Grassmann `ε_P = dim(W_P ∩ b₀ W_P) = 2 dim W_P − y_P ≥ 0`. |
| GP §4: Einzelfasern, `Σ dim W′_{ij} = dim W′ + ε′`, Injektion der Dreifachrelationen | trägt | **Hergeleitet.** Nach Quotientenbildung modulo `S_P = ⊕_i (W_P ∩ F^{E_i})` (invariant unter `b₀`, da skalar auf jedem `E_i`) gilt `W′_P ∩ E′_i = 0` und `W′_P + b₀ W′_P = ⊕_i E′_i`. Daher sind alle Projektionen `pr_i: W′_P → E′_i` surjektiv, also `dim W′_{ij} = dim W′_P − e′_k` und `Σ_{i<j} dim W′_{ij} = 3 dim W′_P − (2 dim W′_P − ε′_P) = dim W′_P + ε′_P`. Für eine Dreifachrelation `u_{23} + u_{13} + u_{12} = 0` mit `u_{23} = (0, e₂, e₃)`, `u_{13} = (e₁, 0, e₃)`, `u_{12} = (e₁, e₂, 0) ∈ W′_P` erzwingt `W′_P ∩ E′_i = 0`, dass aus `(e₁, e₂, e₃) ≠ 0` alle `e_i ≠ 0` folgen. Mit `μ₁ = β₂⁻¹ + β₃⁻¹`, `μ₂ = β₁⁻¹ + β₃⁻¹`, `μ₃ = β₁⁻¹ + β₂⁻¹` (alle `≠ 0`, da `β_i` verschieden) gelten in Charakteristik 2 sowohl `Σ μ_i = 0` als auch `Σ μ_i/β_i = 0`; dann liegen `w = μ₁u_{23} + μ₂u_{13} + μ₃u_{12} = (μ₁e₁, μ₂e₂, μ₃e₃)` und `b₀⁻¹w = (μ₁/β₁)u_{23} + (μ₂/β₂)u_{13} + (μ₃/β₃)u_{12}` beide in `W′_P`, also `w ∈ W′_P ∩ b₀ W′_P`. Daraus folgt `dim(Rel) = ε′_P` und `W′_P = W′_{12} + W′_{13} + W′_{23}`. |
| GP §4: Zerlegung (a) Komplemente und (b) Köcher `D₄` | trägt | **Hergeleitet, nachgerechnet.** Weg (a): `A_{ij} ∩ A_{ik} = T_i` (ist `e₁ ∈ A_{12} ∩ A_{13}` mit `(e₁, e₂, 0), (e₁, 0, e₃) ∈ W′_P`, so liegt `(0, e₂, e₃) ∈ W′_{23}`, also `e₁ ∈ T₁`) und `A_{ij} + A_{ik} = E′_i` (wegen `W′_P = Σ W′_{ij}` und Surjektivität von `pr_i`). Der Graph von `W′_{ij}` ist bijektiv (`W′_P ∩ E′_i = W′_P ∩ E′_j = 0`) und bildet `T_i` auf `T_j` ab; Komplemente `C_{ij}` von `T_i` in `A_{ij}` schließen daher sauber zu `E′_i = T_i ⊕ C_{ij} ⊕ C_{ik}`. Alle Räume (`S_i, W′_{ij}, A_{ij}, T_i, C_{ij}`) sind **rein über `F₂`** definiert (`b₀` wird nur für die Dimensionsgleichheit benötigt); die Basiswechsel innerhalb `E_{P,κ_i}` sind daher binär. Weg (b): Alle zwölf positiven Wurzeln von `D₄` sind korrekt klassifiziert: drei äußere Einfache ausgeschlossen (`W + b₀W = E`), eine zentrale Einfache ausgeschlossen (`W ↪ ⊕ E_i`), `(1; 1,1,1)` ausgeschlossen (`2·1 < 3`); es bleiben genau `(1; 1)` (Einzelblock, `ε = 1`), `(1; 1,1)` (Graphpaar, `ε = 0`) und `(2; 1,1,1)` (gerader Dreier, `ε = 1`). |
| GP §4: Graphpaare ⇒ reine Pfade, `β ≥ p`, Zählformel `p = 24 − q_Ω − c` | trägt | **Hergeleitet, nachgerechnet.** Für jedes Graphpaar zwischen `κ_i` und `κ_j` an `P` sind die beiden Koordinaten in `W_P = pr_P(K′_Y)` gleich; also stimmen die beiden Linearkombinationen von Pfaden `z_1 ∈ Z_{P,i}` und `z_2 ∈ Z_{P,j}` unter allen `ψ ∈ V*` überein, somit `z_1 = z_2 ∈ Z_{P,i} ∩ Z_{P,j}` (in zwei Kanälen null, also rein). Da `W = ⊕_P W_P` die Punkte trennt und die Dualvektoren der `C_{ij}` auf `W_P` unabhängig sind, sind die `p` reinen Pfade linear unabhängig in `B`, also `β ≥ p` (auch über OP §4). Mit `y = 2p + s + 3c` und `ε = s + c` folgt allgemein `p = (y − ε)/2 − c = y − dim W − c`, bei `m = 13` genau `p = 24 − q_Ω − c`. **Nachgerechnet:** GP `run.sh` (7,0 s, Exit 0, `0` Diff-Zeilen gegen `stichproben.txt`). |

**Abgleich mit der Nutzung in den Blättern (hergeleitet):**
- **B4–B5 (14.7, `m = 14, r = 69, g = 0, d = 1`):** `dim M − dim U = d − d_Ω = 1 − d_Ω ≤ 1 ≤ 2`, also liefert GP §3.4 `dim W = dim M`; GP §4 liefert die Graphpaar-/Einzel-/Dreierzerlegung mit `P + C₃ = 26 − q_Ω` und `C₃ + S₁ = 2 − u − d_Ω + q_Ω`. Trägt.
- **B15–B23 (14.8, `m = 14, r = 69, g = 0, d = 2`) über DV §1.2 und LÜ §0:** Auch für allgemeines `d_Ω ∈ {0, 1, 2}` gilt `dim M − dim U = d − d_Ω = 2 − d_Ω ≤ 2`, sodass GP §3.4 greift und `dim W = dim M` liefert. Für `(d_Ω, q_Ω) = (2, 2)` in DV §1.2 (`y = 50 − u, dim V_Y = 27 − u`) ergibt GP §4 exakt `ε = 2(27 − u) − (50 − u) = 4 − u = C₃ + S₁` und `P + C₃ = (50 − u) − (27 − u) = 23`. Hinweis zur Abgrenzung: Jeder gerade Dreier `(2; 1,1,1)` hat `z(t₁) + z(t₂) + z(t₃) = 0`, also ist die Produktsumme `t₁ + t₂ + t₃ = τ_{P ⊗ (y₁ + y₂ + y₃)}` ein reiner `τ`-Tensor (ungleich null wegen Produktunabhängigkeit aus B-040), sodass `P + C₃ = 23` in DV §1.2 für `B_pur ⊆ E` trägt, während `β = dim B ≥ P` nur die Graphpaare zählt (GP §4 unterscheidet das korrekt). Trägt.

**Blätter nach E17:** **Alle 11 Blätter B4–B5 und B15–B23** stehen danach nicht mehr auf ungelesenen E17-Teilen (andere nicht zu E17 gehörende Eingänge wie LÜ oder die B23-Naht bleiben davon unberührt).

---

### 3. Rang 5, E36: K5 (`κ₀ ≤ 14`), FA §9 und DH4 Q3

| Stelle | Urteil | Begründung und Belegart |
|---|---|---|
| DH4 Q3: B31 §6 braucht K5 nicht | trägt | **Hergeleitet, übernommen (DH4 §1.6).** Für `dim Z = 9` und Mindestabstand `d ≥ 7` gibt die Griesmer-Schranke `g(b) = b + 10` für alle `b ≥ 3`; ab `κ₀ ≥ 12` ist `b ≥ κ₀ − 9 ≥ 3`, also verlangt Griesmer `κ₀ ≥ b + 10 ≥ κ₀ + 1`, Widerspruch ohne jede obere Schranke an `κ₀`. |
| FA §9 / E36: `K5 (κ₀ ≤ 14)` bei `m = 14, r = 69, g = 0` | trägt mit Präzisierung | **Hergeleitet (Anschluss an ML §4.1 K1), algebraische Teilschritte nachgerechnet.** FA §9 formuliert `(K5)` unter der Bedingung, dass es bei `(14, 15)` keinen Astra-Datensatz gibt. Wie in ML §4.1 K1 angegeben und hier Schritt für Schritt nachvollzogen, ist kein eigener Ausschluss *partieller* Datensätze nötig — es genügt der Ausschluss *straffer* binärer 69er (B1–B2, `typ-3000` und `typ-4001`): Hätte eine Paarbasis `k₀ ≥ 15` inaktive Kernterme, so wählt man 15 davon (`Ω`-Terme nach `(K3)` mit modulo `B^E` unabhängigen Kreuzklassen `C_cl`, `dim C_cl = 15`, nach `(K4)`). Da `E = A ⊗ X` von reinen Tensoren aufgespannt wird, ergänzt man `B^E` (`dim β ≤ 27`, direkt nach `(K1)`) gierig um `27 − β` reine Tensoren zu `B_new^E` (`dim 27`) mit `B_new^E ∩ C_cl = 0`; die neuen Tensoren werden einer beliebigen Farbe zugeordnet, sodass `B_new = ∏ B_c^new` weiter direkt in `E` liegt (`dim B_new = 27`). Die `2·27 = 54` Paarprodukte über einer reinen Basis von `B_new` plus die 15 ausgewählten `Ω`-Terme ergeben `69` Rang-eins-Tensoren mit Spann `R_new`: der Paarspann `P_new` hat `Π(P_new) = B_new` und `N(P_new) = B_new^E`, `P_new ∩ τ(E) = τ(B_new^E)`. Jedes ausgewählte `Ω_j` hat `Π(Ω_j) ∈ B ⊆ B_new`, also existiert `p_j ∈ P_new` mit `Ω_j + p_j = τ(e_j)` und `e_j ≡ N(Ω_j) (mod B_new^E)`. Wegen `B_new^E ⊕ C_cl = E` liegt ganz `τ(E)` in `R_new`; aus Dimensionsgründen ist `dim R_new = 69`, also bilden die 69 Produkte eine Basis eines echten binären 69ers (Ausgabematrizen `C_t` eindeutig aus `τ(E) ⊆ R_new`). Direktheit von `B_new^E` über `F₂` bleibt nach Skalierung mit `λ_c ≠ 0` über `F` erhalten, also `g_new = 0`; zudem `θ_new = 0` und nach `(H4)` `d_new = 0` (sowie `|Ω_new| = 15`, also straff). Nach der Profilliste (`E10`) liegt das Verfahren in `14.1` oder `14.2`, gegen B1–B2. Eigener Python-Check für `m = 3, 4, 5` bestätigt `dim P_new = 2(2m−1)`, `dim N(P_new) = 2m−1`, `τ(B_new^E) ⊆ P_new` und `g_new = 0`. **Präzisierung:** `E36` ist damit relativ zu `B1–B2` (und `E10`, `E11`, `E8`) abgeleitet; in WD **B37** (`chatgpt-14-3-h6.md` §§1, 5.2, 6.1, 6.3, DH6 R1) wird `κ₀ ≤ 14` tatsächlich gebraucht (z. B. `|Ω| = 17 ⇒ ≥ 3` aktive `Ω` in §6.3, `|Ω| = 16 ⇒ ≥ 2` aktive `Ω` in §6.1). Da `B1–B2` unabhängig von `B37` sind, entsteht kein Zirkel. |

**Blätter nach E36:** **B37** steht danach nicht mehr auf einem ungelesenen E36-Teil (bedingt auf B1–B2, E10, E11, E8; **B31** §6 braucht E36 nach DH4 Q3 nicht).

---

### 4. Rang 12, E13: OA §§1–2 — Verlängerung des Abstiegs und Rahmentest

| Stelle | Urteil | Begründung und Belegart |
|---|---|---|
| OA §1, §1.1: unveränderter Abstieg, Anker `m = 8` | trägt | **Hergeleitet, nachgerechnet.** Im Quotienten nach `u ∈ D_{Pc} ∩ D_{Qc}` mit `t = dim(V_* ∩ (A ⊗ u)) ∈ {2, 3}` gilt `k′ = k − 3 + t`, also `k − 1 ≤ k′ ≤ k ≤ 14` und `k′ ≥ m = m′ + 1`. Die Farbränge fallen um mindestens `2`, `dim(Σ T_c)` um höchstens `t`, sodass die Überlappungsschranke `k′ − (m′ + 1)` erhalten bleibt. Die schärfere Summe `Σ r_c ≤ 2m − 1 − 3l` gilt erst am terminalen Datensatz (wie SK Teil 1 anmerkt). Anker `m = 8`: `ungleichungen.py` bestätigt `0` überlebende Fälle für `k ∈ {9, …, 14}` (bei `k = 9, 10` erzwingt `r = (5,5,5)` `bmin = 2` bzw. `3` und verletzt `7b ≤ 3k − D`; ab `k = 11` ist `3⌈k/2⌉ = 18 > 15`). |
| OA §1.2: Defektschranken | trägt | **Hergeleitet, nachgerechnet.** `r_c − w_c ≤ ⌊(2r_c − k)/3⌋` liefert in `ungleichungen.py` höchstens Defekt `2` bei `(13, 14)` (`r_c ∈ {10, 11}`) und `(11, 12)` (`r_c = 9`), in allen neuen Hilfsfällen `(m, 14)` mit `m ∈ {11, 12}` höchstens `1`. Das Argument `Defekt ≤ 1 ⇒ e_c = 0`, `Defekt 2 ⇒ e_c ≤ 1` (AS §3) hängt nur an `dim K = r_c − w_c ≤ 2`, trivialen Punktschnitten und Fano-Geometrie, nicht an `m, k`. Zwei Defekt-2-Farben bei `(13, 14)` sind wegen `10 + 10 + 7 = 27 > 25` ausgeschlossen, also `Σ e_c ≤ 1`. |
| OA §1.3: Stellenbilanz `7b ≤ S ≤ 3k − D` | trägt mit Präzisierung | **Hergeleitet, nachgerechnet.** Aus `7b ≤ S ≤ 3k − D` und `b ≥ k − D + m − l` folgt `6b ≤ 2k − m + l`. Mit `b ≥ k − m + 1 + 2l − Σ e_c` ergibt `e = 0` und `k = m + j` die Schranke `m ≥ 4j + 6 + 11l`: für `j = 1` also `l = 0` ab `m ≤ 13`; für `j ≥ 2` erst `m ≥ 14`. Da `e = 1` nach §1.2 nur bei `j = 1` auftritt, entfallen alle Hilfsfälle `k > m + 1` bis `m = 13`, und bei `(13, 14)` gilt `l = 0, b ≤ 2`. **Tabellenfehler (wie SK Teil 1):** In OA Z. 73 ist `(7,7,10)` fälschlich auch mit `e = 0, D = 25` gelistet (`7 + 7 + 10 = 24`); es tritt nur mit `e = 1, b = 2, D = 25` auf. `ungleichungen.py` liefert genau die korrekten 9 Fälle. |
| OA §§1.4–1.5: Zweierkern (`e = 0` und `Σ e_c ≤ 1`) | trägt | **Hergeleitet.** Bei `Σ e_c ≤ 1` hat `ker(⊕ P ⊗ D′_{Pc} → A ⊗ W′)` Dimension höchstens `1`, also `ρ ≥ D′ − 1`. Aus `N ≤ 3w′ − D′ + 1` und `3(N − 2) ≤ 3(D′ − w′)` folgt `4N − 7 ≤ 2D′`, wegen Ganzzahligkeit `D′ ≥ 2N − 3`; mit `D′ ≤ 3N − S` wieder `N ≥ S − 3`. Für `(13, 14)` ist `S ≤ 42 − 25 = 17` (bei `e = 1` höchstens `17` bzw. `16`). |
| OA §1.6: Einerkern (`b = 1`) | trägt | **Hergeleitet, nachgerechnet.** `1 = b ≥ 27 − D − l` und `D ≤ 26 − 3l` erzwingen `l = 0, D = 26, Σ r_c = 25, e = 1` in `c₀`. Eine Relation trifft mindestens 6 Geraden, also in `c₀` mindestens 3 Punkte (zwei Punkte decken höchstens 5 Geraden), mit disjunkten lokalen Kernvektoren. Kerndimension `14 − (r_{c₀} + 1)` gibt `2 < 3` für `r_{c₀} = 11` (fällt) und `3` für `r_{c₀} = 10`, Farben `(7, 8)` (offen, in `RF` #1962 geschlossen). `rest_b1.py` bestätigt 208 Treffer (10,1 s, Exit 0). |
| OA §2: Rahmentest `S = 14..17` | trägt | **Hergeleitet (Code gelesen), nachgerechnet (reduziert).** Die Symmetriereduktion in `rahmen.py` (`GL₃(F₂)` auf Kostenvektoren, `S₃ × GL₂(F₂)` auf Punkt 1) ist korrekt, da `line_data` alle sechs Farbpermutationen zählt und `cost` invariant unter `S₃ × GL₂(F₂)` ist. Ergebnis von `rahmen.py 17` (2 min 18 s, Exit 0): `S = 14` leer, `S = 15` max. `11` (28), `S = 16` max. `11` (372), `S = 17` max. `12` (6208) — alle `< S − 3`. `kontrolle.py` (0,4 s) und AS `test.py` (8,4 s, 0 Diff-Zeilen gegen `run.log`) bestanden. **Grenze:** `rahmen.py 17 --full` (~10–15 min) wurde hier nicht ausgeführt. |

**Abgleich mit der Nutzung in den Blättern (hergeleitet):**
- **B1** (`chatgpt-typ-3000.md`): §1 nutzt OA §4 + `RF` bei `j = 1`, §3 nutzt OA §1.5 (`N ≥ S − 3` mit `Σ e_c ≤ 1`), §4 nutzt OA §1.3 (Ausschluss des Hilfsfalls `(12, 14)`). Trägt.
- **B2** (`chatgpt-typ-4001.md` §1) und **B3** (`opus-m14-f2-lage.md` §0) erben denselben Ausschluss. Trägt.

**Blätter nach E13:** **Alle 3 Blätter B1–B3** stehen danach nicht mehr auf ungelesenen Teilen von OA §§1–2 (die übrigen E13-Teile `AS §§3–6` und `RF` waren bereits in #1699 bzw. #1962 gegengelesen; `rahmen.py 17 --full` lief hier nicht).

---

### 5. Ausgeführte Prüferläufe (nachgerechnet)

Alle Läufe erfolgten ohne Repo-Änderungen (Ausgaben in den Scratch-Ordner umgeleitet). Python 3.12, Standardbibliothek.

| Ordner / Programm | Rückgabecode | Laufzeit | Vergleich / Referenz |
|---|---:|---:|---|
| `erkundung/moonshots/3213-fanokern/gegenlesung-paarzahl/run.sh` | 0 | 7,0 s | `0` Diff-Zeilen gegen `stichproben.txt` |
| `erkundung/moonshots/3213-fanokern/opus-gegenlesung-produktspann/lauf_a.py 1` | 0 | 20,5 s | identisch zu `lauf_a.txt` bis auf Laufzeitangaben (`(4s)`→`(8s)` usw.) |
| `erkundung/moonshots/3213-fanokern/opus-gegenlesung-produktspann/lauf_b.py 1` | 0 | 58,0 s | identisch zu `lauf_b.txt` bis auf Laufzeitangabe (`(25s)`→`(58s)`) |
| `erkundung/moonshots/3213-fanokern/opus-gegenlesung-produktspann/lauf_c.py 1` | 0 | 30,4 s | identisch zu `lauf_c.txt` bis auf Laufzeitangabe (`(14s)`→`(30s)`) |
| `erkundung/moonshots/3213-fanokern/fable-beweisarchitektur-m13/lauf1.py`, `lauf5.py 1`, `lauf6.py 1` | 0 | 0,8 s / 2,0 s / 4,4 s | `lauf1` identisch zu `lauf.txt`; `lauf5` und `lauf6` Asserts bestanden (`lauf7.py` für vermutetes `Q(m)` nicht gestartet) |
| `erkundung/a10-a12/opus-moonshot-a13-f2/ungleichungen.py` | 0 | 0,6 s | bestätigt 9 Fälle bei `(13, 14)` und 0 bei `m = 8` bzw. `m ≤ 12, k ≥ m + 2` |
| `erkundung/a10-a12/opus-moonshot-a13-f2/rahmen.py 17` | 0 | 138,2 s | `S = 14` leer, `15`: 11 (28), `16`: 11 (372), `17`: 12 (6208) (`--full` nicht gestartet) |
| `erkundung/a10-a12/opus-moonshot-a13-f2/kontrolle.py` | 0 | 0,4 s | Negativkontrolle 79er/84er/89er bestanden (`M = 18, 18, 21`) |
| `erkundung/a10-a12/opus-moonshot-a13-f2/rest_b1.py` | 0 | 10,1 s | `208` Treffer (125 kollinear, 83 nichtkollinear) |
| `erkundung/a10-a12/codex-astra-a11-a12-f2/test.py` | 0 | 8,4 s | `0` Diff-Zeilen gegen `run.log` |
| Eigenes Python-Skript (Scratch) | 0 | 0,3 s | `N ∘ τ = id_E`, Paarprodukte, `dim P_new = 2(2m−1)`, `dim N(P_new) = 2m−1`, `g_new = 0` für `m = 3, 4, 5` |

*Technischer Hinweis (nachgerechnet):* Ein erster Aufruf von `lauf_a/b/c` und `lauf1/5/6` mit `python3 -I` schlug wegen `ModuleNotFoundError` fehl (weil `-I` das Skriptverzeichnis aus `sys.path` entfernt); die Läufe in der Tabelle liefen mit `Cwd` im jeweiligen Skriptordner ohne `-I`.

---

## Teil 2: Was sich ergibt (höchstens drei vermutete Punkte)

1. **Einheitliche K5-Fassung ohne `(14, 15)`-Sonderbedingung (vermutet).** Der Vervollständigungsbeweis aus ML §4.1 K1 reduziert `κ₀ ≤ m` für beliebige `m` direkt auf den Ausschluss straffer `(5m − 1)`-Verfahren. In der Wegdatei und einem künftigen Lean-Zuschnitt könnte `E36` dadurch unabhängig von Astra-Datensätzen formuliert und bei Bedarf auf `m = 15` übertragen werden.
2. **Günstige Lean-Bausteine ohne bewegten Rahmen (vermutet).** Die rahmenfreie Paarzahl-Herleitung GP §3.4 (`Sym²(F₂³)`-Relation, Hamming-Code `H₇`, `dim M − dim U ≥ 3 dim Δ`) sowie FA `(H2)` und `(K1)` verwenden nur endliche lineare Algebra über `F₂` und generische Skalare `λ_c`. Sie eignen sich als kompakte eigenständige Lean-Module für die 14.7/14.8-Kette.
3. **Abgrenzung der übrigen FA-Punkte in `B24–B41` (vermutet).** `opus-14-3-theta.md` E1 zitiert neben Satz I auch `(K2)–(K4), (K6)–(K8)` aus FA, die in WD E11 nicht einzeln benannt sind. Für die Restliste sollte kurz entschieden werden, ob die bestehende Abdeckung durch OP #1870 und ML §4.1 K2 ausreicht oder ob `(K2)–(K4), (K6)–(K8)` als eigener kleiner Kreuzfamilien-Posten eingetragen werden.

---

## Offenlegung

- Eine Sitzung, keine Subagenten, keine Fremdmodell-Anfragen, kein Lean-Bau.
- Gelesen: `CLAUDE.md`, der Auftrag, `erkundung/weg-siebzig.md`, relevante Einträge aus `erkundung/stand.yml`, `FA` ganz, `GP` ganz, `OA` ganz, `AS` §§5–6, `FB` §§1–8, `OP` ganz, `SK` ganz, `ML` ganz, `DH4` ganz, `DH6` §§0–2.2, `opus-gegenlesung-typ-3000-4001.md` §§0–1.3, `opus-gegenlesung-bueschel-14-7.md` §§0–2, `opus-gegenlesung-14-8-teil.md` §§0–1.1, `chatgpt-gegenlesung-13-3-pi-drei-null-null-eins.md` §§0–1.4, relevante Auszüge aus `DV` (§1.2, §3.3, §6–7), `LÜ` (§0–1.3), `chatgpt-14-3-h6.md` (§§5.2–6.3), `chatgpt-typ-3000.md`, `opus-14-3-theta.md`, `chatgpt-bueschel-14-7.md`, `chatgpt-bueschel-r2.md` sowie die Prüferprogramme `GP/p1_modell.py`, `p2_schritte.py`, `p3_verfahren.py`, `OA/ungleichungen.py`, `rahmen.py` und die `run.sh`-Skripte.
- Nicht ausgeführt: `FA/lauf7.py` (betrifft nur vermutetes `Q(m)`) und `OA/rahmen.py 17 --full` (~10–15 min; Symmetriereduktion im Code nachvollzogen).
- Aus dem Projektgedächtnis war nichts eingeblendet. `PROTOKOLL.md`, `STATUS.md`, `LOG.md`, `pruefvermerke/` und `archiv/` wurden für diesen Auftrag außerhalb der Stufen nicht geöffnet.
