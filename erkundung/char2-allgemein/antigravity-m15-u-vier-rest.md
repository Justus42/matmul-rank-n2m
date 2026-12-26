Außerhalb der Stufen, ungeprüft, kein Status.

# m = 15, Profil 15.10, u = 4: exakte Neun-Bit-Signatur und vollständiger Lift der letzten sechs Modelle

Auftrag: [auftrag-antigravity-m15-u-vier-rest.md](auftrag-antigravity-m15-u-vier-rest.md). Basisstand: `main` bei `9462b41`. Keine Änderung an bestehenden Dateien; alle neuen Dateien liegen in diesem Bericht und unter [antigravity-m15-u-vier-rest/](antigravity-m15-u-vier-rest/).

Kennzeichnung jeder Aussage: *hergeleitet* (eigene Herleitung), *nachgerechnet* (eigener Programm- oder Datenabgleich), *übernommen* (aus dem Repo ohne Neubeweis), *vermutet* (nur bei Ausblick/Einordnung).

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Die sechs verbleibenden Modelle der Klasse `T=(32,1024,32768)`, `B*=27`, `σ=0`, `c=3` sind unter den übernommenen Eingängen von Dots Bericht vollständig ausgeschlossen | hergeleitet und nachgerechnet | ⟨3,2,15⟩ über F₂, 15.10 (4,2,2), Qp, u=4, dim K₀=1 |
| Reduktion der 368 293 Masken aus `ref/p27-remaining.txt` auf 154 926 `GL₃(I)`-Bahnen (alle 168 Automorphismen nachgerechnet) | hergeleitet und nachgerechnet | Vertreter `fi = 125` (`27 3 125 6 2 3 \| 32 1024 32768 \| planes 0`) |
| Kein einziger dreidimensionaler Signaturraum `W_P ≤ F₂⁹` erreicht den 20-dimensionalen Zielrest (`masks_d3 = 0`, `d3_tp = 0`) | nachgerechnet | alle 154 926 Bahnen, ohne Suchgrenze |
| 1 443 685 gültige 9-Bit-Signaturräume auf 73 759 Bahnen; nach `(R4)` (`D + S ≥ 45`) verbleiben 164 984 Paare `(P₂₅, W_P)` auf 26 547 Bahnen | hergeleitet und nachgerechnet | exakte Nebenklassen-Zerlegung inkl. `s₀ = 0`-Zusatzrichtungen |
| Im exakten Lift bei festem `(P₂₅, W_P)` schließen alle 164 984 Paare ohne Suchabbruch (`lift_out = 164 984`, `lift_leaf = 0`, `lift_limit = 0`, max. 20 878 Knoten bei Grenze 2 000 000) | hergeleitet und nachgerechnet | inkl. aller 232 Fälle mit `∩ N_p ≠ 0` (exakte `I`-Verschiebungen) |

---

## 1. Eingänge und Gegenstand

**Übernommen.** Ausgangspunkt ist [chatgpt-m15-u-vier.md](chatgpt-m15-u-vier.md) samt zugehörigem Ordner `chatgpt-m15-u-vier/` sowie die eigene Gegenlesung [antigravity-gegenlesung-reste.md](antigravity-gegenlesung-reste.md), Teil C. Übernommen werden:
- die Eingänge von Dots Bericht (insbesondere `(IH₁₅)`, nicht `R₂(15)`),
- der Ausschluss von 222 der 228 Modelle,
- die Vollständigkeit von `ref/p27-remaining.txt` (368 293 verschiedene Punktmasken nach Ausschluss von `target_rk < 20` und der neun engen `D₀ = 32`-Masken in `p27target.cpp` / `fixedsig.cpp`),
- die Äquivalenz der sechs Restmodelle `(30;2,3,6)`, `(41;2,6,3)`, `(54;3,2,6)`, `(65;3,6,2)`, `(125;6,2,3)`, `(129;6,3,2)` zum Vertreter `fi = 125`, `T = (32,1024,32768)`, `planes = 0`.

**Nachgerechnet.** In `ref/input.sha256` sind die SHA256-Prüfsummen von `input/models.txt`, `ref/p27-remaining.txt`, `ref/cases.jsonl`, `ref/p27target.out` und `ref/rest.jsonl` aus `chatgpt-m15-u-vier/` festgeschrieben und werden von `run.sh` vorab kontrolliert.

**Nachgerechnet (Grunddaten des Vertreters `fi = 125`).**
- `P*` hat Dimension 27 (`I = span(1,2,4)` von Dimension 3); die 17 `χ = 1`-Typen liefern zusammen 208 rohe Produkte (neun Typen mit je 16, acht Typen mit je 8 Optionen); `Q_raw` (`χ = 0`) enthält 438 Produkte (insgesamt 646 Rohprodukte).
- Die Basissignatur `s₀(o) = (χN, ε(o) mod (P*)³)` hat auf den 17 `χ = 1`-Typen Rang 3 und nimmt alle 7 von null verschiedenen Werte in `F₂³` an; auf `Q_raw` gilt `s₀ = 0`.
- `dim Ymax(P*) = 108`, `dim(Ymax(P*) + Q_raw) = 120`, `dim(Ymax(P*) + Q_raw + C₁) = 129`.
- `dim(Z mod Ymax(P*)) = 18`, `dim(Z mod (Ymax(P*) + Q_raw)) = 6`.
- Unter allen 2¹⁷ Teilmengen der 17 `χ = 1`-Typen decken genau 29 204 den 6-dimensionalen Zielrest modulo `Ymax(P*) + Q_raw` ab (Mindestgröße 9 Typen; 49 von 128 nichtnulligen `s₀`-Teilmengen). **Alle 29 204 haben `rank(s₀) = 3`.**

---

## 2. Herleitung der exakten Neun-Bit-Signatur und der Kreuzung

### 2.1 Exakte Bijektion der Neun-Bit-Signatur (hergeleitet und nachgerechnet)

**Hergeleitet.** Sei `P = ker θ ⊂ P*` ein fester reiner Teilraum der Dimension 25 (`θ = (f₁, f₂): P* → F₂²` surjektiv). Dann gilt `P³ ⊂ (P*)³ ⊂ E_R` mit `codim_{(P*)³}(P³) = 6`, gegeben durch `θ³: (P*)³ → F₂⁶`, `(e₀, e₁, e₂) ↦ (θ(e₀), θ(e₁), θ(e₂))`. Wähle eine feste lineare Projektion `π_rem: E_R → E_R` mit Kern `(P*)³` (im Programm: `P3.red`), sodass `σ(ev) := ev ⊕ π_rem(ev)` eine lineare Abbildung `E_R → (P*)³` mit `σ|_{(P*)³} = id` ist. Fixiere ferner eine Basis des 3-dimensionalen Basissignaturraums `span{s₀(o)}`. Definiere auf allen 646 Rohprodukten:

```
s_P^9(o) := (s₀(o), θ³(σ(ε(o)))) ∈ F₂³ ⊕ F₂⁶ = F₂⁹.
```

Dann gilt für jede Linearkombination `x` der Rohprodukte:

```
s_P(x) = (χN(x), ε(x) mod P³) = 0  ⟺  s_P^9(x) = 0.
```

*Begründung:* Ist `s_P(x) = 0`, so ist `s₀(x) = 0` und `ε(x) ∈ P³ ⊂ (P*)³`, also `σ(ε(x)) = ε(x) ∈ P³` und damit `θ³(σ(ε(x))) = 0`. Umgekehrt folgt aus `s₀(x) = 0` zunächst `χN(x) = 0` und `ε(x) ∈ (P*)³`, sodass `σ(ε(x)) = ε(x)`; dann erzwingt `θ³(ε(x)) = 0` direkt `ε(x) ∈ ker θ³ = P³`.

**Nachgerechnet.** In `check/verify_raw.py` (Kontrolle 3) wird die exakte Bijektion zwischen `s_P^9(o)` und `(n << 162) | red(eps(z), BP3)` auf `tight0`, `m[0]`, `m[4]`, einem `∩ N_p ≠ 0`-Beispiel (`capI[0]`) sowie `m[335984]` ohne Abweichung bestätigt (24, 25, 90, 25 bzw. 111 verschiedene Signaturen).

### 2.2 Exakter 29-Bit-Quotient `R_all / Ymax(P₂₅)` (hergeleitet und nachgerechnet)

**Hergeleitet.** Sei `λ: (P*)³ → Ymax(P*)` die punktweise lineare Sektion aus Dots §2 (Wohldefiniertheit und `λ(P³) ⊆ Ymax(P)` wurden in der Gegenlesung (j) bestätigt). Für jedes Rohprodukt `o` schreibe `r(o) := o − λ(σ(ε(o)))` und zerlege den `τ⁻¹`-Anteil `wOf(r(o)) = w_⊥(o) + w_P*(o) ∈ F₂¹⁸ ⊕ P*` (45 Dimensionen). Da `s_P^9(o) = 0` genau `ε(o) ∈ P³` impliziert und dann `λ(ε(o)) ∈ Ymax(P)` sowie `r(o) = τ(wOf(r(o)))` gilt, ist die Abbildung

```
o ↦ (s_P^9(o), w_⊥(o), θ(w_P*(o))) ∈ F₂⁹ ⊕ F₂¹⁸ ⊕ F₂² = F₂²⁹
```

ein Isomorphismus auf `R_all / Ymax(P)` (`dim = 29`), unter dem der 20-dimensionale Zielrest `Z / τ(P)` exakt der Unterraum `{0} × F₂²⁰` ist. Für jeden Signaturraum `W_P ≤ F₂⁹` gilt daher:

```
Z ⊆ Ymax(P) + O₀(W_P)  ⟺  rk(span{(s, val) : s ∈ W_P}) − rk(π_s(span{(s, val) : s ∈ W_P})) = 20.
```

**Fehlerfang während der Entwicklung (nachgerechnet).** Eine erste Fassung von `p25fast.cpp` reduzierte mehrere Vektoren `(s₉, v₀), (s₉, v₁)` mit identischem `s₉ ≠ 0` so, als liege `v₁ ⊕ v₀` weiterhin in der Nebenklasse `s₉` statt im Kern `s₉ = 0`. Die direkte 29-Bit-Gegenkontrolle (`B29`) deckte diese Abweichung sofort auf (`diff = 16` bzw. `17` statt `20`). Die endgültige Zerlegung

```
span{(s₉, v₀), (s₉, v₁), …, (s₉, v_k)} = span{(s₉, v₀)} ⊕ span{(0, vᵢ ⊕ v₀) : i = 1..k}
```

ist exakt und besteht den `--verify-b29`-Abgleich auf 100 gestreuten Masken (`tp = 883`, `r4 = 82`) sowie sechs vollständige 216-Bit-Rohraumprüfungen (`check/verify_raw.py`, Kontrolle 4) ohne eine einzige Abweichung.

### 2.3 Verhältnis zur `p26sig.out`-Kreuzung (hergeleitet und nachgerechnet)

**Hergeleitet.** Jeder reine Kodimensions-zwei-Raum `P₂₅ = ker(f₁, f₂)` enthält drei Skalarformen `f₁, f₂, f₁ ⊕ f₂`. Genau dann, wenn `dim B_{fᵢ} = 26` (`m_f ≤ 4`), bildet `ker fᵢ` eine reine `P₂₆`-Hyperebene aus `p26forms.txt` (2 358 paarweise verschiedene `GL₃(I)`-Bahnen), und jedes gültige `W_P` projiziert auf einen `target-19`-Unterraum von `dim ≤ 4` modulo `Ymax(ker fᵢ)`. Bei `m_f = 5` hingegen kann eine Form direkt `dim B_{fᵢ} = 25` haben (in `ref/p27-remaining.txt` tritt das in 29 652 der 154 926 `GL₃(I)`-Bahnen auf).

**Nachgerechnet.** Ein Vorabgleich gegen `p26sig.out` zeigt:
- Alle 2 358 Hyperebenen in `p26forms.txt` sind paarweise verschiedene `GL₃(I)`-Bahnen (0 Konflikte).
- Von den 154 926 `P₂₅`-Bahnen haben 125 274 alle drei Formen als reine `P₂₆`-Hyperebenen; 117 666 bestehen alle drei `P₂₆`-Zieltests.
- In `check/verify_raw.py` (Kontrolle 5) projizieren sämtliche 18 reinen `P₂₆`-Hyperebenen der sechs nachgerechneten `(P₂₅, W_P)`-Stichproben auf Zielrang 19.

Da die direkte 9-Bit-Auswertung auf `P₂₅` streng schärfer ist als die `P₂₆`-Projektion (Zielrang 20 statt 19 plus `(R4)` auf `P₂₅`) und auch die 29 652 `m_f = 5`-Bahnen ohne Ausnahme abdeckt, prüft das Hauptprogramm [p25_decide.cpp](antigravity-m15-u-vier-rest/src/p25_decide.cpp) sämtliche 154 926 `GL₃(I)`-Bahnen direkt im 9-Bit-Raum.

---

## 3. Symmetrie, Vollständigkeit und exakter Lift

### 3.1 `GL₃(I)`-Reduktion (hergeleitet und nachgerechnet)

**Hergeleitet.** Die Gruppe `GL₃(I)` (168 Elemente) wirkt auf `V* = F₂⁶` durch invertierbare Abbildungen der drei konstanten Bits `0, 1, 2` und hält die bewegten Bits `3, 4, 5` fest. Da `T = (32,1024,32768)` und `pfull = (0,0,0,6,2,3)` ausschließlich auf den Bits `3, 4, 5` operieren, ist `GL₃(I)` eine exakte Automorphismengruppe des Modells `fi = 125`.

**Nachgerechnet.** `check/verify_raw.py` (Kontrolle 1) prüft alle 168 Elemente von `GL₃(I)` unmittelbar auf `X′`, `Q_raw`, jedem einzelnen der 17 `χ = 1`-Typen, `Z` und `P*`. Die 368 293 Masken aus `ref/p27-remaining.txt` zerfallen dabei exakt in **154 926** `GL₃(I)`-Bahnen.

### 3.2 Vollständige Aufzählung von `W_P ≤ F₂⁹` (hergeleitet)

Sei `S_avail ⊆ F₂⁹` die Menge aller tatsächlich bei den 646 Rohprodukten auftretenden 9-Bit-Signaturen. Für jedes gültige `W_P` mit `dim W_P ≤ 4` und `Z ⊆ Ymax(P₂₅) + O₀(W_P)` kann `W_P` auf `span(S_avail ∩ W_P)` verkleinert werden. Da alle 29 204 zieldeckenden Typ-Teilmengen `rank(s₀) = 3` erzwingen, gilt:
1. `H := π₀(S_avail ∩ W_P) ⊆ {1..7}` hat Rang 3 in `F₂³`.
2. In einer beliebigen Ordnung `ord[0..6]` von `{1..7}` (gewählt: aufsteigend nach Zahl verfügbarer `c₆`-Werte) besitzt `H` eine eindeutige **gierig-erste Basis** `(b₁, b₂, b₃) = (ord[i], ord[j], ord[k])` mit `i < j < k` und `b₃ ≠ b₁ ⊕ b₂`, sodass kein Element aus `{ord[t] : t < k, t ∉ {i, j}, ord[t] ≠ b₁ ⊕ b₂}` in `H` liegt (`allowed_mask`).
3. Für `c₁ ∈ c₆(b₁)`, `c₂ ∈ c₆(b₂)`, `c₃ ∈ c₆(b₃)` ist `W₃ := span((b₁, c₁), (b₂, c₂), (b₃, c₃))` eindeutig bestimmt; im Fall `dim W_P = 3` enthält `W_P` genau die Elemente mit Residuum `r = c₆ ⊕ W₃(s₀) = 0`.
4. Im Fall `dim W_P = 4` ist `W_P ∩ ker π₀ = {0, (0, q₀)}` für ein eindeutiges `q₀ ∈ F₂⁶ \ {0}`, und `q₀` tritt als Residuum `r = c₆ ⊕ W₃(s₀)` in `S_avail` auf — **einschließlich `s₀ = 0` (`Q_raw`)**.

**Fehlerfang (nachgerechnet).** Ein Audit vor dem Vollauf zeigte, dass `q₀` ausschließlich bei `s₀ = 0` (`Q_raw`) auftreten kann. Die Ergänzung dieses Zweigs (optimiert durch die exakte Guard-Bedingung `type_viable[hit_t3]`) erhöhte in der 1 000-Masken-Stichprobe `tp` von 11 706 auf 11 765 (+59) und `r4` von 954 auf 966 (+12).

### 3.3 Vierdimensionaler Isomorphiesatz (hergeleitet)

**Hergeleitet.** In jedem gültigen Verfahren für `P₂₅` faktorisiert `s_P: Ω_used → W_P` über den 4-dimensionalen Quotienten `E_R / E_Y` (`dim E_R = 29`, `dim E_Y = 25`), liefert also eine surjektive lineare Abbildung `E(Ω_used) / (E(Ω_used) ∩ E_Y) → W_P`. Zeigt die vollständige Aufzählung, dass **kein** 3-dimensionaler Unterraum `W_P` den 20-dimensionalen Zielrest abdeckt (`d3_tp = 0`), so folgt zwingend `dim W_P = 4`. Damit ist die Abbildung ein Isomorphismus, und für **jedes** `x ∈ span(Ω_used)` gilt exakt:

```
s_P(x) = 0  ⟺  ε(x) ∈ E_Y.
```

Ein freier Zusatzkanal `ex` im Kern von `s_P` ist damit ausgeschlossen — selbst dann, wenn die ausgewählten `χ = 1`-Produkte allein nur Rang 3 in `W_P` erreichen (weil die vierte Richtung dann von `Q_used` getragen wird).

### 3.4 Mehrfache `χ = 1`-Vertreter je `(a, b)`-Typ (hergeleitet und nachgerechnet)

**Hergeleitet.** Auch ohne die Annahme, dass `Ω_used` höchstens ein `χ = 1`-Produkt pro geordnetem Paar `(a, b)` enthält, ist die Beschränkung auf höchstens einen gewählten Vertreter je Typ `(a, b)` im Lift exakt: Liegen `o₁, o₂ ∈ Ω_used` im selben Typ `(a, b)`, so liegt ihre Differenz `q := o₁ ⊕ o₂` in `Q_raw`, und wegen `s_P(q) = s_P(o₁) ⊕ s_P(o₂) ∈ W_P` sogar in `Q_in(W_P)`. Da `st.cov` das gesamte `Q_in(W_P)` enthält, überdeckt `span({o₁}) + Q_in(W_P)` weiterhin `{o₁, o₂}`; jede `s_P`-Abhängigkeit unter den gewählten `o₁` liegt weiter in `span(Ω_used) ∩ ker s_P = span(Ω_used) ∩ ε⁻¹(E_Y)`.

**Nachgerechnet.** `check/verify_raw.py` (Kontrolle 2) prüft sämtliche 1 304 Paare `(o₁, o₂)` innerhalb desselben `(a, b)`-Typs über alle 17 Typen: Jede Differenz liegt in `Q_raw`.

### 3.5 Exakter Lift bei festem `(P₂₅, W_P)` (hergeleitet)

Für jedes `(P₂₅, W_P)` mit Zielrang 20 und `(R4)` (`D(W_P) + S(W_P) ≥ 45`) sind `P₂₅`, `E₀(W_P) ⊆ P₂₅³`, `S₀(W_P) = Σ(E₀(W_P)) ⊆ P₂₅`, `S = dim S₀(W_P)`, `D = 25 + dim(W₀(W_P) mod P₂₅)`, `rmax = D − 20` und `rem_sl = D + S − 45` fest.

Die Tiefensuche wählt aus den aktiven Typen je höchstens ein `χ = 1`-Produkt `o` mit `s_P(o) ∈ W_P` (oder überspringt den Typ):
- Jedes in `s_P` von den bisher gewählten `χ = 1`-Vertretern abhängige Produkt erzwingt ein `e = (e₀, e₁, e₂) ∈ P₂₅³`, das nach Abschnitt 3.3 in `E_Y` liegen muss.
- Für `∩ N_p = 0` ist die Zerlegung von `e_v ∈ P₂₅` in die sieben Punkte `p ∈ {1..7}` eindeutig.
- Für `∩ N_p ≠ 0` (`lift_capI = 232` Fälle) werden sämtliche `I`-Verschiebungen `d ∈ ∩ N_p` durchprobiert (bei `e_v = 0` wegen `∩ N_p = 0` im tatsächlichen `Y` nur `d = 0`). `check/verify_raw.py` (Kontrolle 6) bestätigt, dass `Σ_{p=1}^7 p² = 0` die einzige lineare Relation der sieben Fanoquadrate ist.
- Kontrolliert werden die Direktheit von `E_Y` (`P = ⊕_p p² ⊗ N_p`, `N_p = ⊕_v N_p^v`) sowie alle drei `(R4)`-Quotientenschranken:
  - `dim(P_cur ∩ S₀) ≤ S`,
  - `dim(C′ mod E₀) ≤ D − 20`,
  - `dim(C′ mod E₀) − dim(Σ C′ mod S₀) ≤ D + S − 45`.
- Ferner wird in jedem Knoten kontrolliert, ob `st.cov` plus sämtliche verbleibenden `χ = 1`-Optionen (und `Q_in`) den 20-dimensionalen Zielrest im 29-Bit-Quotienten noch erreichen.

---

## 4. Ergebnisse des Gesamtlaufs (nachgerechnet)

### 4.1 Stichproben- und Vorlaufabgleich

Im ersten vollständigen Vorlauf auf 4 Threads (`p25_full_s0.cpp`, Basis von `P*` aus Dots `work/search.txt`) ergab sich:

| Größe | Wert |
|---|---:|
| Eingabemasken `ref/p27-remaining.txt` | 368 293 |
| `GL₃(I)`-Bahnen | 154 926 |
| untersuchte `(b₁, b₂, b₃)`-Tripel (`c3`) | 2 058 975 613 |
| Bahnen mit `target = 20` (`masks_tp`) | 73 759 |
| Signaturräume mit `target = 20` (`tp`) | 1 443 685 |
| Bahnen / Räume mit `dim W_P = 3` (`masks_d3` / `d3_tp`) | **0 / 0** |
| Bahnen mit `(R4)` (`masks_r4`) | 26 547 |
| Paare `(P₂₅, W_P)` mit `(R4)` (`r4`) | 164 984 |
| davon `∩ N_p ≠ 0` (`lift_capI`) | 232 |
| `lift_out` / `lift_leaf` / `lift_limit` | **164 984 / 0 / 0** |
| maximale / gesamte Knotenzahl im Lift | 20 878 / 36 406 837 |
| Rechenzeit (4 Threads, Vorlauf) | 15,3 s + 491,5 s |

Der Sicherheitsabstand zur Knotengrenze `2 000 000` beträgt damit Faktor **96**. Im Durchschnitt benötigt ein `(P₂₅, W_P)`-Lift **221 Knoten**.

Die Verteilungsdaten einer gestreuten 1 000-Masken-Stichprobe (ohne `s = 0`-Zusatz, `p25exact.cpp`) zeigen die Schärfe von `(R4)`: Von 11 706 Zieltreffern entfielen 10 auf `D + S = 39`, 330 auf `40`, 2 930 auf `41`, 3 208 auf `42`, 3 126 auf `43`, 1 148 auf `44`, 750 auf `45`, 134 auf `46` und 70 auf `47` (kein einziger Fall erreichte `48`).

### 4.2 Unabhängiger Gesamtlauf `run.sh` (2 Kerne)

Der reproduzierbare Lauf `sh erkundung/char2-allgemein/antigravity-m15-u-vier-rest/run.sh` verwendet eine **eigenständig direkt aus `T` aufgebaute Basis von `P*`** (ohne Rückgriff auf Dots `work/search.txt`) und läuft auf **2 Kernen** in **`prep_sec = 12,317 s` + `run_sec = 594,593 s`** (rund 10 Minuten gesamt, deutlich unter der 30-Minuten-Grenze; Rückgabecode `0`, Protokoll in `ref/full-run.txt`).

Sämtliche Zähler (`raw_masks = 368 293`, `gl3_orbits = 154 926`, `c3 = 2 058 975 613`, `masks_tp = 73 759`, `tp = 1 443 685`, `masks_d3 = 0`, `d3_tp = 0`, `masks_r4 = 26 547`, `r4 = 164 984`, `lift_capI = 232`, `lift_out = 164 984`, `lift_leaf = 0`, `lift_limit = 0`, `max_nodes = 20 878`, `sum_nodes = 36 406 837`) stimmen zwischen dem Vorlauf (4 Threads, Dots `P*`-Basis) und `run.sh` (2 Kerne, eigenständige `P*`-Basis) zifferngenau überein.

---

## 5. Reproduzierbarkeit und Gegenproben

Ordner: [antigravity-m15-u-vier-rest/](antigravity-m15-u-vier-rest/) mit `run.sh`, `src/p25_decide.cpp`, `check/verify_raw.py`, `ref/input.sha256` und `ref/full-run.txt`.

Aufruf: `sh run.sh` (POSIX, `LC_ALL=C PYTHONSAFEPATH=1`, `unset PIP_TARGET`, kein `pip` nötig, Rückgabecode `0`, 2 Kerne, unter 30 Minuten).

**Unabhängige Kontrollen (`check/verify_raw.py` und `--verify-b29`):**
1. Alle 168 `GL₃(I)`-Automorphismen erhalten `X′`, `Q_raw`, alle 17 `χ = 1`-Typen, `Z` und `P*`.
2. Alle 1 304 Differenzen zweier `χ = 1`-Produkte desselben `(a, b)`-Typs liegen in `Q_raw`.
3. Die 9-Bit-Signaturbijektion stimmt auf `tight0` (24), `m[0]` (25), `m[4]` (90), `capI[0]` (25) und `m[335984]` (111) exakt mit `(n << 162) | red(eps(z), BP3)` überein.
4. Alle sechs Stichproben-Paare `(P₂₅, W_P)` (`m[335984]`, `m[320160]`, `m[353280]`, `m[358432]`, `m[303968]`, `m[354752]`) liefern im vollen 216-Bit-Rohraum exakt dieselben Werte `(D, S, tar_rk)`.
5. Sämtliche 18 reinen `P₂₆`-Hyperebenen-Projektionen dieser sechs Paare erreichen Zielrang 19.
6. Die sieben Fanoquadrate `p²` erfüllen genau die eine Relation `Σ_{p=1}^7 p² = 0`.
7. `--verify-b29` bestätigt auf 100 gestreuten Masken (`tp = 883`, `r4 = 82`) die 29-Bit-Zielrangbedingung durch unabhängige direkte Basisbildung.

**Drei absichtlich verfälschte Gegenproben (erwarteter Rückgabecode je `7`):**
1. `--false-r4` auf `m[335984]`: Weglassen von `(R4)` (`D + S ≥ 45` und Quotientenschranken im Lift) lässt zwei verbotene Räume durch (`r4: 24 → 26`; Rückgabecode `7`).
2. `--false-r4 --false-direct` auf `m[335984]`: Gleichzeitiges Weglassen von `(R4)` und `E_Y`-Direktheit erzeugt 26 Scheinblätter (`leaf = 26`; Rückgabecode `7`).
3. `--false-sig` auf `m[353280]`: Weglassen der `s_P`-Signatur-Erzwingung im Lift erzeugt 16 Scheinblätter (`leaf = 16`; Rückgabecode `7`).

(Einzelnes Weglassen von `(R4)` *oder* `E_Y`-Direktheit allein lieferte auf `m[335984]` und `m[354752]` jeweils noch `leaf = 0` — ein Hinweis darauf, wie eng beide Bedingungen jeweils für sich schneiden.)

---

## 6. Fazit und Grenzen

Unter den übernommenen Eingängen von [chatgpt-m15-u-vier.md](chatgpt-m15-u-vier.md) (einschließlich `(IH₁₅)`, ohne `R₂(15)`) und der Vollständigkeit von `ref/p27-remaining.txt` entfallen auch die letzten sechs Modelle `(30;2,3,6)`, `(41;2,6,3)`, `(54;3,2,6)`, `(65;3,6,2)`, `(125;6,2,3)`, `(129;6,3,2)` der Symmetrieklasse `T = (32,1024,32768)`, `B* = 27`, `σ = 0`, `c = 3` vollständig ohne Suchgrenze.

**Einordnung / Grenzen:**
- Dieser Bericht liegt außerhalb der Stufen, ist ungeprüft und setzt keinen Status.
- Die übernommenen Voreingänge (Fables Rohgleichungen, `(IH₁₅)`, Dots `p27target.cpp` / `fixedsig.cpp` und die Reduktion auf `fi = 125`) wurden nicht neu hergeleitet; nur die Symmetrie `GL₃(I)`, die Typdifferenzen, die 9-Bit-Signatur, die `(P₂₅, W_P)`-Kreuzung und der vollständige Lift wurden hier hergeleitet und nachgerechnet.
- Andere Profile oder Modelle von `m = 15` sind nicht Gegenstand.
- **Verbrauch:** Eine Sitzung, keine Subagenten, keine Fremdmodell-Anfragen, alle Rechenläufe unter 30 Minuten.
