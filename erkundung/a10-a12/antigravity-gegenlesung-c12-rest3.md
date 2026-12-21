Außerhalb der Stufen, ungeprüft, kein Status.

# antigravity-gegenlesung-c12-rest3 · Gegenlesung Astra, C₁₂ Rest Nr. 3

**Autor:** Antigravity (Gemini 4 Helium). **Auftrag:** [auftrag-antigravity-gegenlesung-c12-rest3.md](auftrag-antigravity-gegenlesung-c12-rest3.md) (Auftragsnummer `antigravity-gegenlesung-c12-rest3`). **Lesestand:** `cbc552a` (`main`).

**Belegarten.** *übernommen*: direkt aus der genannten Quelldatei zitiert oder abgeglichen. *hergeleitet*: eigene mathematische Prüfung oder Codeanalyse in diesem Bericht. *nachgerechnet*: kurze eigene Python-Kontrollen im Terminal (keine Dateien im Repo abgelegt). *vermutet*: nicht ausgeführte Hypothese in Teil 2. Eine Kennzeichnung gilt bis zum nächsten Wechsel. Die Gesamtrechnung [`run.sh`](codex-astra-c12-rest3/run.sh) wurde gemäß Auftrag nicht erneut ausgeführt (laut Auftrag vom Begleitchat zeichengleich nachgelaufen).

---

## Teil 1: Urteil

### Gesamtübersicht

| Punkt | Abschnitt in Astra | Urteil |
|---|---|---|
| 1 | §1, übernommene Eingänge (samt §2-Eingängen zu Lemma B) | **trägt mit Präzisierung** |
| 2 | §1, hergeleitet (Signaturbedingung, Einbettung `X ↪ V ⊗ Λ`) | **trägt mit Präzisierung** |
| 3 | §2, Projektion (`det ≠ 0`, `h ≥ 2`, Punktbedingungen, `B′`/`F`, Lösungsformeln, Bahnsuche) | **trägt mit Präzisierung** |
| 4 | §3, Normalform (Zeilentypen I–III, je zwei verschiedene `P`, inaktive Stelle, sieben nötige Stellen) | **trägt mit Präzisierung** |
| 5 | §4, Hebung (`GL(L)`, Reihenfolge-Normierung in `C`, `lift.cpp`: `path`, `addChannel`, `contains`, `recount`) | **trägt** |

**Hergeleitet.** In der gesamten Prosa-Reduktion und den geprüften Stellen von [`search.cpp`](codex-astra-c12-rest3/search.cpp) und [`lift.cpp`](codex-astra-c12-rest3/lift.cpp) findet sich **keine mathematische Lücke** und **kein Fallverlust**. Alle vier Präzisierungen betreffen knappe Formulierungen, Zwischenschritte oder genaue Quellenzuordnungen; keiner der Schritte verlangt stillschweigend eine stärkere Aussage als die Quellen hergeben (bei „generischer Hyperraum“ und der Verallgemeinerung in §1 verlangt Astra sogar weniger).

---

### 1. §1, übernommene Eingänge — **trägt mit Präzisierung**

**Übernommen und abgeglichen.** Gegenüber den genannten Quellen ([`fable-c12-neuer-ansatz.md`](fable-c12-neuer-ansatz.md) §§1–2, [`chatgpt-c12-f2-e11-hebel.md`](chatgpt-c12-f2-e11-hebel.md) §§2, 4, 5, [`opus-moonshot-c12.md`](opus-moonshot-c12.md) §§1, 3, [`antigravity-c12-reste.md`](antigravity-c12-reste.md) §5.4, [`chatgpt-c12-lemma-b.md`](chatgpt-c12-lemma-b.md) §§1–3, [`fable-c12-quotient-222.md`](fable-c12-quotient-222.md) §§3–7, sowie [`codex-astra-e11-c12-f2.md`](codex-astra-e11-c12-f2.md) §7):

- **Unabhängigkeit der Produkte, `|Y| = 42`, `|Ω| = 17`, `dim B = 21`, direkter Punkt- und Farbzerfall, `V_Y = B₁ × B₂ × B₃`:** **trägt.** Steht genau so in `fable-c12-neuer-ansatz.md` §1 (stehende Voraussetzung) und §2 (B1)–(B2), `opus-moonshot-c12.md` §1 (E1) sowie `chatgpt-c12-f2-e11-hebel.md` §§1–2 (`B_i = ⊕_P P ⊗ W_{P,i}`, `W_P = ⊕_i W_{P,i}`, `∑_P dim W_P = 21`).
- **Binärer Raum `𝒟` mit `dim 𝒟 = 5`:** **trägt.** Steht als (E1)/(E3) in `opus-moonshot-c12.md` §1 und wird aus `antigravity-c12-reste.md` §5.4 übernommen (`dim 𝒟 = 5` exakt für `(12, 23), u = 2`).
- **Abwesenheit linearer Annullatoren von `U`:** **trägt.** Folgt unmittelbar aus der Abwesenheit linearer Annullatoren von `S` (auch über `F̄`) in `chatgpt-c12-f2-e11-hebel.md` §5 (`E F = L Q` ⇒ `E ∣ L`, da `Q` wegen `k_H = 12` / K35a keinen linearen Faktor hat), wegen `U ⊆ S`. Auch in `antigravity-c12-reste.md` §5 und `opus-moonshot-c12.md` §3.4 entsprechend zitiert.
- **Einordnung von `fable-c12-quotient-222.md` §§3–7:** **trägt.** Astras Präzisierung gegenüber Fables §7 (Signatur als Klasse des *ganzen* Pfades mod `∏ B_c`, ausdrückliche Nutzung der generischen `H`-Bedingung, keine vorab gewählte punktweise Darstellung inaktiver Stellen, Verzicht auf Satz F) ist schlüssiger als die Ausgangsformulierung bei Fable.

**Präzisierungen (drei kleine Stellen):**

1. **Erzeugung von `X` durch die rechten Y-Werte:** Steht in `chatgpt-c12-f2-e11-hebel.md` §2 nicht als eigener Satz (dort steht nur, dass die generischen rechten Zeilen an `P` genau `W_P` aufspannen). Sie folgt aber direkt aus `J → J_Y` injektiv (`chatgpt-c12-f2-e11-hebel.md` §§1, 5) zusammen mit `dim J = 12` (bzw. `k_H = 12`, keine lineare `H`-Relation).
2. **„`H` ist ein generischer Hyperraum“:** In `opus-moonshot-c12.md` §3.1 Lemma B (i) ist `H = {T ∈ 𝒟_F : c_F(T)(1, ζ) = 0}` bei transzendentem `ζ` (E4). `H` ist also kein beliebiger generischer Hyperraum in `𝒟`, sondern bewegt sich längs einer rationalen Kurve vom Grad `2 − e` in `ℙ(𝒟*)`. Astra nutzt in §2 tatsächlich nur diese genauere Formel `c_F(T)(1, ζ) = 0` — also weniger als „generisch“ suggeriert. Die zugehörige Formulierung in §2 („`H` ist der Kern von `c` am generischen Argument“) ist analog als `ker(T ↦ c_F(T)(1, ζ))` zu lesen (nicht als `ker c = K_uw`).
3. **Ausschluss von Grad zwei (`e = 2`) in Lemma B:** In `opus-moonshot-c12.md` §3.1 lautet die Aussage zunächst `e ∈ {0, 1, 2}` mit `1 ≤ r ≤ 3 − e`. Der Ausschluss von `e = 2` bei `chatgpt-c12-f2-e11-hebel.md` §4 gilt über `Θ` nur für Nr. 4 (mit linearer `H`-Relation). Für **Nr. 3** folgt er aus `e = 2 ⇒ r = 1` (Lemma B (iii)–(iv): `H` binär, `u = w = 0` auf `H`) zusammen mit `opus-moonshot-c12.md` §3.3 und `chatgpt-c12-f2-e11-hebel.md` §5 (`dim(E_alt mod B) = 1 + u = 3 > 2 = u`). Das ist in den genannten Quellen vollständig enthalten, sollte aber nach Nr. 3 vs. Nr. 4 getrennt werden. (Zusatzbeobachtung: `search.cpp` prüft `r = 1` bei `e = 0, 1` ohnehin mit, da über alle `(x, y, z)` in `D` iteriert wird; nur `e = 2` wird tatsächlich vorab ausgeschlossen.)

**Abgleich §2-Eingänge (`chatgpt-c12-lemma-b.md` §§1–3):** **trägt.** `V_{0,t} = σ_{t,1} F₁ + σ_{t,2} F₂` mit über `F₂(s/t)` unabhängigen `F₁, F₂` sowie `V_{0,t} = a × b` (`e = 0`) bzw. `(a × d, b × d)` (`e = 1`) stehen dort genau so. Auf Dots §3-Folgerung (fester Punkt `d` bei `e = 0`) stützt sich Astra in §2 gar nicht erst; `d = 1` ergibt sich erst aus der Ausgabe von `search.cpp`. Die Unabhängigkeit von `F₁, F₂` über `F₂(s/t)` wird in `search.cpp` Zeile 50 über `F₁ × F₂ ≢ 0` explizit geprüft.

---

### 2. §1, hergeleitet (Signaturbedingung, Einbettung `X ↪ V ⊗ Λ`) — **trägt mit Präzisierung**

**Hergeleitet.**

- **Invertierbarer Übergang und 36-dim Pfadkern:** Mit `A = sa + tb`, `Q = sq + tp` sind die drei Pfadkomponenten `z = (a⊗q, b⊗p, (a+b)⊗(q+p))` und die Zusatzkoordinate `w = a⊗p`. Über `F₂` erhält man umgekehrt `a⊗q = z₁`, `b⊗p = z₂`, `a⊗p = w`, `b⊗q = z₁ + z₂ + z₃ + w`. Die 36 Zielrichtungen `a_i p_k + b_i q_k` entsprechen `a⊗p = b⊗q`, `a⊗q = b⊗p = 0`, also genau `(z, w) = (0, e)` (`e ∈ E`). Für `S` mit `dim S = 59` gilt `dim(S ∩ ker φ) = 59 − rk z(S)`, sodass `ker φ ⊆ S` äquivalent zu `rk z(S) = 23` ist.
  - **Präzisierung (Bezeichnung):** Astra schreibt „gleiche Diagonalblöcke und verschwindenden Nebendiagonalen“. Das stimmt in der Standard-Matrixordnung `(a⊗p, a⊗q; b⊗p, b⊗q)`, während in der gewählten Parametrisierung `Q = sq + tp` die Blöcke `a⊗q, b⊗p` auf der Diagonale und `a⊗p, b⊗q` auf der Nebendiagonale stehen. Mathematisch bleibt alles unverändert.
- **Einbettung `X ↪ V ⊗ Λ`:** Da `H ⊆ 𝒟_F` und die zwölf Koordinatenformen von `H` nach Körpererweiterung `X*` aufspannen, hat `Ŷ: x ↦ (T ↦ Tx)` trivialen Kern und bettet `X` in `V ⊗ Λ` (`Λ = 𝒟*`) ein. Die Punktbedingung `T(W_{P,c}) ⊆ ⟨P⟩` liefert `W_{P,c} = P ⊗ Λ_{P,c}` und `B_c = ⊕_P PPᵀ ⊗ Λ_{P,c}` (nach `id_V ⊗ Ŷ`, also `dim B = ∑_{P,c} dim Λ_{P,c} = 21`).
- **Exakte Bestimmung des Y-Spanns als `(∏ B_c) × B`:**
  - *Inklusion `⊆`:* Für eine Y-Stelle am Punkt `P` hat `z` zwei Einträge in den beiden anderen Farbräumen; für Farbe 1 (`a = 0`) ist `w = 0`, für Farbe 2 (`b = 0`) ist `w = P⊗p = z₁ + z₃ ∈ B₁ + B₃ ⊆ B`, für Farbe 3 (`a = b = P`) ist `w = P⊗p = z₂ ∈ B₂ ⊆ B`. Da 42 unabhängige Y-Produkte vorliegen und `dim((∏ B_c) × B) = 21 + 21 = 42` gilt, füllen sie den Raum exakt.
  - *Umkehrung:* Für jedes `λ ∈ Λ_{P,c}` und die beiden anderen Farben `c′, c″` liefern die beiden Y-Produkte `(ℓ_{c′}(v) P) ⊗ (ℓ_{c″}(v) w_λ)` und `(ℓ_{c″}(v) P) ⊗ (ℓ_{c′}(v) w_λ)` jeweils einen Pfad, der nur im Kanal `c` (mit Eintrag `PPᵀ ⊗ λ`) besetzt ist, und Zusatzkoordinaten `ℓ_{c′}(1,0)ℓ_{c″}(0,1)(PPᵀ ⊗ λ)` bzw. `ℓ_{c″}(1,0)ℓ_{c′}(0,1)(PPᵀ ⊗ λ)`. Da `det(ℓ_{c′}, ℓ_{c″}) = 1` über `F₂`, ist genau eine der beiden Zusatzkoordinaten `0` und die andere `PPᵀ ⊗ λ`. Ihre Summe ergibt `(0, 0, 0, PPᵀ ⊗ λ)`; beide zusammen spannen die zwei Basisrichtungen `(z_c, 0)` und `(0, PPᵀ ⊗ λ)` auf.
- **Signaturbedingung als notwendig und hinreichend:** Mit `Y_span = (∏ B_c) × B` (dim 42) lautet der Quotient `(E³ × E) / Y_span ≅ (E³ / ∏ B_c) × (E / B)`. Seien `σ: F₂^Ω → E³ / ∏ B_c` die Signaturabbildung und `κ: F₂^Ω → E / B` die Zusatzkoordinaten-Klassenabbildung. Dann gilt:
  - `rk z(S) = 21 + rk σ`, also `rk z(S) = 23 ⇔ rk σ = 2`.
  - `dim S = 42 + rk σ + rk(κ|_{ker σ})`, also bei `rk σ = 2`: `dim S = 59 ⇔ rk(κ|_{ker σ}) = 15`. Wegen `dim(ker σ) = 17 − 2 = 15 = dim(E / B)` ist das äquivalent zur Bijektivität von `κ|_{ker σ}: ker σ → E / B`.
  - Das ist exakt notwendig und hinreichend für Produktrang 59 und Pfadrang 23 (d. h. Ausgabeergänzbarkeit bei gegebenem Y-Raum), wie Astra korrekt bemerkt jedoch nicht schon für Zugehörigkeit zu Rest Nr. 3.

---

### 3. §2, Projektion — **trägt mit Präzisierung**

**Hergeleitet.**

- **`det M(c(1, Z)) ≠ 0` in `F₂[Z]`:** **trägt mit Präzisierung.** Wäre `det M(c(1, Z)) = 0` in `F₂[Z]`, so gäbe es über `F₂(Z)` ein nichtnulliges `P(Z)` mit `M(c(1, Z)) P(Z) = 0`, nach Nennerbeseitigung also `P(Z) ∈ F₂[Z]³ \ {0}`. Wegen `rk c ≥ 1` (`H ≠ 𝒟_F`) ist `c(1, Z) ≠ 0`, und wegen Transzendenz von `ζ` über `F₂` ergibt das Einsetzen `Z = ζ` ein `P(ζ) ⊗ c(1, ζ) ∈ X_F \ {0}`. Darauf verschwindet jedes `T ∈ H = ker(c_F(·)(1, ζ))`, im Widerspruch zu `k_H = 12`. *(Präzisierung: die Nennerbeseitigung vor `Z = ζ` und `c(1, Z) ≠ 0` bleiben bei Astra unausgesprochen, sind aber sofort erfüllt.)*
- **`h ≥ 2`:** **trägt.** `h = 0` widerspricht `det ≠ 0`. Da die drei definierenden Gleichungen von `X` linear unabhängig sind, ist `V ⊗ D → F₂³, P ⊗ m ↦ mP` surjektiv, also `dim X′ = 3h − 3` und (nach Wahl einer Zerlegung `Λ = C ⊕ D`) `X = (V ⊗ C) ⊕ X′`. Bei `h = 1` wäre `X′ = 0`, also `X = V ⊗ C` mit `dim C = 4`; dann annullierte jedes `T ∈ C^⊥ \ {0}` ganz `X`, im Widerspruch zur Unabhängigkeit der fünf Abbildungen in `𝒟`.
- **Die beiden Punktbedingungen:** **trägt.** Aus `Λ_P = C ⊕ D_P` folgt `∑_P (5 − h + dim D_P) = ∑_P dim Λ_P ≥ ∑_{P,c} dim Λ_{P,c} = 21`. Die Erzeugung von `X` durch die rechten Y-Werte gibt nach Projektion modulo `V ⊗ C` genau `X′ = ∑_P P ⊗ D_P`, also `dim ∑_P P ⊗ D_P = 3h − 3`. Entspricht exakt [`search.cpp`](codex-astra-c12-rest3/search.cpp) Zeilen 102–109.
- **Vergrößerung auf `B′` und `F`:** **trägt.** An jeder inaktiven Stelle verschwindet `A(v) × T(Q(v))` identisch in `(s, t)` für alle `T ∈ 𝒟`. Koeffizientenvergleich (`s²`: `a × q = 0`, `t²`: `b × p = 0`, `st`: `a × p + b × q = 0`) erzwingt wegen `a × b ≠ 0` ein einheitliches `η ∈ Λ` mit `q = a⊗η`, `p = b⊗η`. Aus `q, p ∈ X` folgt `π(η) ∈ D_a ∩ D_b`, also `π(a⊗p) = a⊗b⊗π(η) ∈ F`. Da `E = V ⊗ X → V ⊗ X′` surjektiv ist und `B` nach `B′ ⊆ F` abbildet, induziert es eine Surjektion `E/B → (V ⊗ X′)/F`. Daher muss die Matrix `(σ, [a⊗p] mod F)` schon auf den aktiven Stellen vollen Rang `2 + (9h − 9 − dim F)` haben. Entspricht [`search.cpp`](codex-astra-c12-rest3/search.cpp) Zeilen 111–113 und 76–79.
- **Lösungsformeln für `e = 0` und `e = 1`:** **trägt.** Direktes Einsetzen über `F₂` bestätigt:
  - `e = 0`: `(sa + tb) × (s(aη + bx) + t(b(η + y) + az)) = (xs² + yst + zt²)(a × b)`.
  - `e = 1`: `(sa + tb) × (s(aη + dx) + t(bη + dy)) = (xs + yt)(s(a × d) + t(b × d))`.
  - Die Differenz zweier Lösungen hat Fehler null, also `Δq = a⊗η`, `Δp = b⊗η`; bei `q, p ∈ X′` liegt die Differenz zweier zulässiger `η` in `D_a ∩ D_b`, ändert `path mod B′` und `[a⊗p] mod F` also nicht. Daher ist auch das `break;` in [`search.cpp`](codex-astra-c12-rest3/search.cpp) Zeile 70 zulässig.
  - Die Verträglichkeitsprüfung (Zeilen 81–90) iteriert über alle drei zyklischen Paare `(ids[i], ids[(i+1)%3])` der Nichtnullsignaturen; da `rk σ = 2`, treten mindestens zwei davon auf, sodass die Schleife selbst bei fehlender dritter Signatur eine echte Obermenge testet.
- **Bahnsuche bis auf `GL₃ × GL₃`:** **trägt** (nachgerechnet).
  - Die Kodierung speichert Spalte `i` in Bits `3i..3i+2` (`applyM`, Zeilen 19–23). `movesM[0..1]` sind Spaltenzyklus und Spaltenaddition `c₁ ↦ c₁ + c₀`; `movesM[2..3]` sind Zeilenzyklus (`219 = 0b011011011`, `292 = 0b100100100`) und Zeilenaddition `r₁ ↦ r₁ + r₀` (`73 = 0b001001001`).
  - Eine kurze Python-Kontrolle bestätigt: beide Paare erzeugen je die volle Gruppe `GL₃(F₂)` der Ordnung `168` und kommutieren.
  - `key` (Zeilen 123–139) liefert die eindeutige reduzierte Stufenform ohne Bitüberlauf (`5 · 9 = 45 < 64`). Induktive Erweiterung jedes Vertreters der Dimension `h − 1` um jede Matrix `m ∈ 1..511` mit vollständigem Fluten der Bahn erfasst jede Bahn exakt einmal. Die Raumzahlen in [`search.txt`](codex-astra-c12-rest3/search.txt) (`511`, `43435`, `788035`, `3309747`, `3309747`) treffen die exakten Graßmann-Anzahlen über `F₂`, die Bahnenzahlen (`3, 17, 95, 239, 239`) sind dualitätssymmetrisch.
  - `Basis::reduce` (Zeilen 6–9) läuft streng absteigend von Bit 47 bis 0 und ist damit kanonisch/linear (anders als die in `fable-c12-neuer-ansatz.md` §9 bemerkte Funktion in `gf2.py`).
  - In `prepare()` (Zeilen 50–52) werden bei `e = 1` genau die generisch abhängigen Paare (`F₁(s,t) × F₂(s,t) ≡ 0`) und gemeinsame binäre Linearfaktoren (`s`, `t`, `s + t`) verworfen; bei Grad 1 kann kein irreduzibler Faktor höheren Grades über `F₂` auftreten. Die Normalen transformieren unter `GL₃` dual, werden aber nicht vorab normiert, da `tests[e]` alle Ebenen durchläuft.

---

### 4. §3, Normalform — **trägt mit Präzisierung**

**Nachgerechnet.** Die Dekodierung der sechs Überlebenden aus [`search.txt`](codex-astra-c12-rest3/search.txt) (Zeilen 5–10) ergibt exakt `B₀ = 160` mit `ker(160) = {1} = ⟨d⟩`, `A₀ = 1` mit `ker(1) = {2, 4, 6} = L`, `A₀ + B₀ = 161` invertierbar, und `(x, z, x^y^z)` durchläuft alle sechs Permutationen von `{0, 160, 1}` bei `y = 161`.

**Hergeleitet.**

- **`GL₂`-Reduktion und Wahl von `A₀, B₀, ξ`:** `GL₂(F₂) ≅ S₃` permutiert die drei projektiven Auswertungen `(c(1,0), c(0,1), c(1,1)) = (x, z, x+y+z)` beliebig, erhält `y` und `a × b` (`det = 1`) und vertauscht lediglich die drei Farbkanäle des Pfades (sowie `a⊗p` innerhalb des 4-Block-Raums). Damit ist `(x, y, z) = (0, 161, 160)` in `D` verlustfrei. Durch Setzen von `ξ = c₀ ∈ C`, `B₀ = c₂` und `A₀ = c₁ + c₂` erhält man `(c₀, c₁, c₂) = (ξ, A₀ + B₀, B₀)` mit `Λ = C ⊕ ⟨A₀, B₀⟩` und `X = (V ⊗ C) ⊕ (L ⊗ A₀) ⊕ (⟨d⟩ ⊗ B₀)`.
- **Zeilentypen I bis III:** Auf jeder Geraden `{d, P, d+P}` (`P ∈ L = {2, 4, 6}`) erzwingen `q, p ∈ X` für `η = λ + iA₀ + jB₀` die vier Bedingungen `ia, (i+1)b ∈ L` und `ja, (j+1)b + a ∈ ⟨d⟩`:
  - `b = d`: `(j+1)d + a ∈ ⟨d⟩ ⇒ a ∈ ⟨d⟩`, unmöglich (schließt `(P, d)` und `(d+P, d)` aus).
  - `b = d + P`: `(i+1)(d+P) ∈ L ⇒ i = 1`, dann `a ∈ L ⇒ a = P` (schließt `(d, d+P)` aus), dann `jP ∈ ⟨d⟩ ⇒ j = 0`, ergibt **Typ II**: `(a, b) = (P, d+P)`, `q = PA₀`, `p = dB₀`.
  - `b = P`: `ia ∈ L ⇒ i = 0`. Für `a = d`: `(j+1)P + d ∈ ⟨d⟩ ⇒ j = 1`, ergibt **Typ I**: `(d, P)`, `q = dB₀`, `p = PA₀ + dB₀`. Für `a = d + P`: `j(d+P) ∈ ⟨d⟩ ⇒ j = 0`, ergibt **Typ III**: `(d+P, P)`, `q = 0`, `p = PA₀ + dB₀`.
  - Die Signaturnormale ist `d × P` (`1 × 2 = 4`, `1 × 4 = 2`, `1 × 6 = 6`), also eine lineare Bijektion von `L` auf sich.
- **Forderung „je zwei verschiedene `P` je Typ“:** Hier ist `B′ = (Sym(L) ⊗ A₀) ⊕ (d⊗d ⊗ B₀)` (dim 4), `F = (L⊗L ⊗ A₀) ⊕ (d⊗d ⊗ B₀)` (dim 5) und `(V ⊗ X′)/F = (d⊗L ⊗ A₀) ⊕ (L⊗d ⊗ B₀)` (dim 4). Modulo `F` liefern die drei Typen mit Signatur `P` genau `(P, P, 0)`, `(P, 0, P)`, `(P, P, P)` in `L³`. Da `det [[1,1,0],[1,0,1],[1,1,1]] = 1` über `F₂`, sind die drei zugehörigen zweidimensionalen Unterräume in direkter Summe. Rang 6 erzwingt daher in jedem der drei Typen mindestens zwei verschiedene `P ∈ {2, 4, 6}`.
- **Nötige inaktive Stelle:** **trägt mit kleiner Formulierungspräzisierung.** Modulo `B′` hat `(V ⊗ X′)/B′` die Dimension 5; die fünfte Richtung ist `F/B′ = (L⊗L ⊗ A₀) / (Sym(L) ⊗ A₀)`. Alle drei aktiven Typen verschwinden dort (`0`, `0` bzw. `P⊗P⊗A₀ ∈ Sym(L)⊗A₀ ⊆ B′`), sodass die aktiven Stellen in `(σ, [a⊗p] mod B′)` höchstens Rang 6 erreichen. Wegen der Surjektivität von `E/B → (V ⊗ X′)/B′` wird aber Rang 7 verlangt. Also muss mindestens eine inaktive Stelle mit `a, b ∈ L` (verschieden) und `η ∈ A₀ + C` vorkommen. *(Nachgerechnet: `dim Sym(L) = 3`, und alle sechs geordneten Rahmen `(a, b)` in `L` ergeben dieselbe nichtnullige Nebenklasse modulo `Sym(L)`.)*
  - **Präzisierung:** Der Satz in §3 Zeile 69 („und die inaktiven Stellen ergänzen den L-Block vollständig“) meint die *zulässigen* inaktiven Stellen in der Definition von `F`, nicht eine vorab vorausgesetzte Menge inaktiver Stellen; unmittelbar danach leitet Astra die Notwendigkeit mindestens einer solchen Stelle korrekt her.
- **Disjunktheit der sieben Stellen:** Da die Typen I, II, III durch ihre geordneten Rahmen `(a, b)` eindeutig getrennt sind und alle aktiven Stellen Signatur `≠ 0` haben, sind die sieben geforderten Stellen (je zwei von Typ I, II, III und eine inaktive in `L`) paarweise verschieden und zwingend in jeder Lösung enthalten.

---

### 5. §4, Hebung und [`lift.cpp`](codex-astra-c12-rest3/lift.cpp) — **trägt**

**Hergeleitet.**

- **`GL(L)`-Symmetrie (`lift.cpp` Zeilen 192–201):** Die Erweiterung von `GL(L) ≅ S₃` durch `d ↦ d` erhält `X, A₀, B₀, C, ξ`, alle drei Zeilentypen I–III sowie die lineare Signaturidentifikation und wirkt lediglich als Basiswechsel auf `V` (mit passendem linken Gleichungswechsel) und Permutation auf den sieben Punkten. Unter `S₃` kann das ungeordnete Punktepaar von Typ III auf `{2, 4}` gelegt werden (Stabilisator `{id, swap(2, 4)}`). Die Bahnen für den bei Typ I ausgelassenen Punkt `m` sind `{6}` (Reststabilisator `{id, swap(2, 4)}`, also `n ∈ {6, 4}`) und `{2, 4}` (Reststabilisator trivial, also `n ∈ {6, 4, 2}`). Die fünf Paare `(m, n) ∈ {(6,6), (6,4), (4,6), (4,4), (4,2)}` erschöpfen alle Bahnen. Für die inaktive Stelle werden alle sechs geordneten Rahmen `(pa, pb)` in `L` durchlaufen.
- **Reihenfolge-Normierung in `C` (`bound`, `nextR`, Zeilen 27–28, 68–79, 193, 198):** `ξ` wird vorab durch `GL(C)` auf `X ∈ {0, 1}` mit Startrang `r = X` normiert. Für jede weitere Wahl `t` bzw. `k` in `C` operiert der punktweise Stabilisator von `⟨e₀, …, e_{r−1}⟩` in `GL(C)` transitiv auf `C \ ⟨e₀, …, e_{r−1}⟩`. Da `id_V ⊗ g` (`g ∈ GL(C)`) `X, A₀, B₀`, `V`, die Typen, `pa, pb`, `refPath`, die Direktheit der Farbräume und `good()` invariant lässt, genügt es, Werte in `0..min(7, 2^r)` zu testen und `r` bei `x = 2^r` um eins zu erhöhen. In `complete()` (Zeilen 163–173) findet keine Normierung mehr statt.
- **`path` (Zeilen 37–51):** **nachgerechnet.**
  - `leftA`/`leftB` (Zeilen 35–36) stimmen exakt mit den Typen I, II, III überein.
  - Die in `P` linearen gemischten Terme `(0, P⊗d⊗B₀, d⊗P⊗A₀)` stimmen bei allen drei Typen überein und heben sich in jeder Differenz `w ^ refPath[p]` (auch für `refPath[6] = refPath[2] ^ refPath[4]`) identisch weg.
  - Die Darstellung von `a bᵀ` über Diagonale und striktes oberes Dreieck (`i == j`: `at(i, X)`; `i < j`: `at(i, X) ^ at(j, X) ^ at(i^j, X)`) ist für `w ^ refPath[p]` exakt, weil `a × b = N(P)` bei allen drei Typen linear in `P` ist und der antisymmetrische Anteil in `w ^ refPath[p]` daher verschwindet.
  - **Nachgerechnet:** Eine unabhängige Python-Kontrolle aller `9216` Kombinationen `(X, t₁, t₂, Typ, P, t, c)` bestätigt exakt `from_sym(path(ty, p, t) ^ refPath[p]) == raw_path(ty, p, t) ^ raw_refPath[p]` im vollen 45-Bit-Raum `V ⊗ V ⊗ Λ`.
  - Die Überlappung/Lebensdauer der globalen Felder `refPath` und `chosen` in der Rekursion (`anchors`, Zeilen 65–80) ist sauber: `refPath[2]`, `refPath[4]`, `refPath[6]` und `chosen[1]`, `chosen[2]` werden nur in `i = 1, 2` geschrieben und ab `i ≥ 3` nur gelesen; `Space s` wird als `const &` übergeben und vor Änderung nach `u` kopiert.
- **`addChannel` und `Space` (Zeilen 5–25, 57–64):** **nachgerechnet.** Die sieben `PPᵀ` spannen den 6-dim Raum `Sym₃(F₂)` mit der einzigen Relation `∑_{P=1}^7 PPᵀ = 0` auf. Alle Darstellungen derselben symmetrischen Matrix unterscheiden sich genau um Addition einer Konstanten `k ∈ Λ` an allen sieben Punkten. Da `d + P ∈ {3, 5, 7}` nur `Λ_{d+P} = C` zulässt, muss `k ∈ C = {0..7}` liegen. `Space::put` prüft bitgenau die Farbdirektheit je Punkt und `size ≤ 21`; `Space::good` prüft `⋂_{P=1}^7 Λ_P = {0}`, was wegen der eindeutigen Relation `∑ PPᵀ = 0` notwendig und hinreichend für die Direktheit von `∑_P PPᵀ ⊗ Λ_P` ist. Beide Hindernisse sowie `size > 21` sind monoton unter Erweiterung.
- **`contains`, `complete`, `prepareRaw` und `recount` (Zeilen 82–182):** **trägt.**
  - `contains` prüft für jeden Kanal exakt die Existenz von `k ∈ C = {0..7}` mit `v_P ^ k ∈ Λ_{P,c}` für alle `P = 1..7`.
  - `complete` ergänzt alle noch zulässigen Tripel `(c, p, v)` in `X` (`v < 8`; `16 ≤ v < 24` für `p = 1`; `v < 16` für gerades `p`) in streng aufsteigender Reihenfolge; da jede Basisergänzung sortierbar ist, wird jede Vervollständigung (evtl. mehrfach) erreicht.
  - `prepareRaw` zählt `72 + 42·7 + 6·8 = 414` zulässige Kandidaten (`72` aktive: 3 Geraden × 3 Typen × 8 `t ∈ C`; `342 = 36·7 + 6·15` inaktive mit `t ≥ 1`). Durch `t ∈ 0..31` (Shift `t′ = t + D` für Typ I, `t′ = t + A` für Typ II, `t′ = t` für Typ III) und `sig = (a|b) >> 1` (bildet `{1,2,3}, {1,4,5}, {1,6,7}` auf `1, 2, 3` ab) werden die 45-Bit-Roh-Tensoren direkt gegen die drei `RawBasis`-Räume geprüft — unabhängig von `path` und `contains`.
  - Der Ausschluss von `t = 0` bei inaktiven Stellen ist zulässig (Nullprodukt verletzt Produktrang 59); ebenso kann keine Wahl mehrfach in einer unabhängigen Basis vorkommen.

---

### Wo `F₂` gebraucht wird (und stillschweigende Mehrannahmen)

**Hergeleitet.**

- **Übernommene Eingänge:** Binärer Punkt- und Farbzerfall nach den sieben Fano-Punkten (E1), `dim 𝒟 = 5` (E3) und insbesondere der Ausschluss von `e = 2` (`r = 1`) in Nr. 3 über `chatgpt-c12-f2-e11-hebel.md` §5 (`diag(PPᵀ) = P` wegen `P_i² = P_i`).
- **§1:** Drei Farben (`q, p, q + p` als drei binäre projektive Punkte), `det(ℓ_{c′}, ℓ_{c″}) = 1` über `F₂` und Charakteristik 2 für den Pfadkern `z₃ = 0`.
- **§2:** Endlichkeit der `GL₃(F₂) × GL₃(F₂)`-Bahnsuche, Charakteristik 2 im Kreuzprodukt `F₁ × F₂ ≡ 0`, Primitivität von Grad-1-Formen allein durch Ausschluss von `s, t, s + t`, sowie `k_H = 12` (für `det M(c(1, Z)) ≠ 0`) und `dim 𝒟 = 5` (für die Matrixgröße `3 × 3`).
- **§3:** `GL₂(F₂) ≅ S₃` als volle Permutationsgruppe der drei Farben, `F₂* = {1}` bei Normalen und Typentabelle, `dim Sym(L) = 3` und die lineare Identifikation `N = d × P`.
- **§4:** Endliche Normalisierung in `C = F₂³` (`k, t ∈ 0..7`; die Transitivität des Stabilisators gilt über jedem Körper, die Erschöpfung per Schleife braucht `F₂`), Charakteristik 2 in `path` (`a + b = a − b`, `a × b = b × a`), sowie `∑_{P=1}^7 PPᵀ = 0` über den sieben binären Punkten.

Stillschweigend stärkere Annahmen als die Quellen hergeben wurden **nicht** gefunden; die wenigen Abweichungen sind die oben vermerkten Präzisierungen.

---

## Teil 2: Was sich ergibt (vermutet, keine ausgeführten Beweise)

1. **Übertragbarkeit auf Nr. 4 bis 6 (`vermutet`).** In Nr. 4 und Nr. 6 (ohne linearen Annullator von `U`) bleibt zwar `dim 𝒟 = 5` und die Matrixgröße `3 × 3`, aber wegen `k_H = 11` hat `Ŷ` potenziell einen eindimensionalen Kern. Die Bedingung `det M(c(1, Z)) ≠ 0` fällt damit in ihrer strengen Form weg und müsste durch die schwächere Bedingung ersetzt werden, dass ein eventueller Kernvektor `P(ζ) ⊗ c(1, ζ)` genau den Kern der einen linearen `H`-Relation trifft. In **Nr. 5** (mit linearem Annullator) fehlen bereits `dim 𝒟 = 5` und das Annullatorverbot für `U`, sodass derselbe Weg dort nicht unmittelbar greift.
2. **Kurzer Schrankenbeweis hinter dem großen Abstand `10 < 17` (`vermutet`).** Nach den sieben Pflichtstellen überleben in [`lift.txt`](codex-astra-c12-rest3/lift.txt) nur noch `78` Präfixe (`19:10, 20:18, 21:50`), und in keinem der `28 568` vollständigen Durchläufe passen mehr als **zehn** Ω-Stellen (Lücke von sieben zu `17`). Dieser deutliche Abstand legt nahe, dass sich die Unmöglichkeit von `17` Stellen vermutlich schon auf Ebene der `78` Präfixe über ein kurzes Dimensions- oder Inzidenzargument (in `C = F₂³`) ablesen lassen könnte, das den Beweis weiter vereinfacht oder besser für eine Formalisierung in Lean aufbereitet.
3. **Einsatz der Projektion als allgemeiner Filter (`vermutet`).** Die projizierte Pfad- und Klassenprüfung in [`search.cpp`](codex-astra-c12-rest3/search.cpp) reproduziert sowohl den Ausschluss von `e = 1` als auch die `d`-Struktur bei `e = 0` allein aus der Signatur- und Linearitätsbedingung, ganz ohne den Relationstest aus `chatgpt-c12-lemma-b.md` §2. Sie könnte sich daher als schneller Vorfilter für andere `u = 2`-Profile (auch außerhalb von `C₁₂`, etwa bei weiteren `(k_H, L)`-Paaren) eignen.
