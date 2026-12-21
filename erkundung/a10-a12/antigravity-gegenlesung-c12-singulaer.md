Außerhalb der Stufen, ungeprüft, kein Status.

# antigravity-gegenlesung-c12-singulaer · Gegenlesung Dot, C₁₂ singuläre Projektionen

**Autor:** Antigravity (Gemini 4 Helium). **Auftrag:** [auftrag-antigravity-gegenlesung-c12-singulaer.md](auftrag-antigravity-gegenlesung-c12-singulaer.md) (Auftragsnummer `antigravity-gegenlesung-c12-singulaer`). **Lesestand:** `59fab92` (`main`).

**Belegarten.** *übernommen*: direkt aus der genannten Quelldatei zitiert oder abgeglichen. *hergeleitet*: eigene mathematische Prüfung oder Codeanalyse in diesem Bericht. *nachgerechnet*: eigene kurze Kontrollen im Terminal (keine Dateien im Repo abgelegt; die Gesamtrechnung [`run.sh`](chatgpt-c12-singulaere-projektion/run.sh) wurde gemäß Auftrag nicht erneut ausgeführt, sie ist laut Auftrag vom Begleitchat zeichengleich nachgelaufen). *vermutet*: nicht ausgeführte Hypothese in Teil 2. Eine Kennzeichnung gilt bis zum nächsten Wechsel.

---

## Teil 1: Urteil

### Gesamtübersicht

| Punkt | Gegenstand in Dot | Urteil |
|---|---|---|
| 1 | §1: Übernahme aus Astras Rahmen; Ersatz „`U` hat keinen Annullator“ bei Nr. 5 (`L = 21`) | **trägt mit Präzisierung** |
| 2 | §2: Rangbedingung, `a₀ = 3 + j`, Sollrang, `h ≥ 2`, **Punktsumme `Σ_P (5 − h + dim D_P) ≥ 21 − j`** | **Lücke** (bei `j = 1`, `sum ∈ {18, 19}`; Rest trägt) |
| 3 | §2: Aufzählung in [`search.cpp`](chatgpt-c12-singulaere-projektion/search.cpp) und [`search4orb.cpp`](chatgpt-c12-singulaere-projektion/search4orb.cpp) (inkl. Invarianz) | **trägt** (innerhalb der Schranke `sum ≥ 20`) |
| 4 | §3: `R = (D, E, 0, 0)` bei `L = 20`; bedingter Ausschluss; `G = D(D+E)h₁` und [`beweglich-exakt.py`](chatgpt-c12-singulaere-projektion/beweglich-exakt.py) | **Lücke** (bei `E(a) = 0` auf `{D = 0}` und in der Formel `G = D(D+E)h₁` für nichtbinäres `E`; `R = (D, E, 0, 0)` trägt, die Beschreibung der Rolle von `beweglich-exakt.py` trägt) |
| 5 | §4: `dim K_uw = 3` in Nr. 1, 2, 8 und Nr. 7 (außer Rang-2-Ausnahme); Schranke `δ_Y ≤ 2ℓ₀` | **trägt mit Präzisierung** |

**Hergeleitet.** In den Abschnitten §1 und §4 sowie in der Herleitung `R = (D, E, 0, 0)` (§3) und der Bahnaufzählung/Invarianz (§2, Code) sind alle Schlüsse bis auf die unten benannten Präzisierungen tragfähig. Drei echte **Lücken** bleiben jedoch stehen:
1. Bei `j = 1` (§2) beweist Fables `(B4)` nur `Σ_{P,c} dim Ξ(W_{P,c}) ≥ 20`, **nicht** `Σ_P dim Ξ(W_P) ≥ 20`. Damit sind `sum = 18` und `sum = 19` nicht ausgeschlossen; [`search4orb.cpp`](chatgpt-c12-singulaere-projektion/search4orb.cpp) überspringt dadurch **1.110** Matrixraum-Bahnen (davon 19 bei `h = 5, sum = 18` kurz nachgerechnet: `compatible = 0`; die übrigen **1.091** Bahnen bei `h = 3, 4` bleiben offen).
2. Im bedingten Ausschluss (§3, Z. 61) erzwingt `D(a)h₁ + E(a)h₂ = 0` bei nichtbinärem `E` auf `{D = 0}` **nicht** allgemein `h₂ = 0`, weil `E(a)` dort an einer bewegten Stelle verschwinden kann (Gegenbeispiel: `D = X₀`, `E = X₁ + zX₂`, Rahmen `(4, 2, 1)`).
3. Die Formel `G = D(D + E)h₁ = E(D + E)h₂` (§3, Z. 63) gilt nur für **binäres** `E`. Am konkreten Zeugen `D = X₀, E = zX₂` von [`beweglich-exakt.py`](chatgpt-c12-singulaere-projektion/beweglich-exakt.py) lautet der echte dritte Faktor des Frobenius-Vektors `R(X^[2])` nicht `D + E = X₀ + zX₂`, sondern das binäre `D + X₂ = X₀ + X₂`.

---

### 1. §1: Übernahme aus Astras Rahmen und Nr. 5 (`L = 21`) — **trägt mit Präzisierung**

**Übernommen und abgeglichen.** Gegenüber [`codex-astra-c12-rest3.md`](codex-astra-c12-rest3.md) §§1–2 (gegengelesen in [`antigravity-gegenlesung-c12-rest3.md`](antigravity-gegenlesung-c12-rest3.md)), [`opus-moonshot-c12.md`](opus-moonshot-c12.md) §§1, 3, [`chatgpt-c12-f2-e11-hebel.md`](chatgpt-c12-f2-e11-hebel.md) §4, [`antigravity-c12-reste.md`](antigravity-c12-reste.md) §§4.1–4.3 und [`fable-c12-neuer-ansatz.md`](fable-c12-neuer-ansatz.md) §2:

- **Übernahme aus Astra §§1–2:** **trägt.** In allen drei `u = 2`-Resten mit `k_H = 11` (Nr. 4, 5, 6) gelten `ℓ₀ = 0`, `d_Ω = q_Ω = 1`, `|Y| = 42`, `|Ω| = 17`, `dim B = 21`, der punkt- und farbweise direkte Zerfall `B_c = ⊕_P P ⊗ W_{P,c}`, `B = ⊕_c B_c`, Signaturrang `2` und die Surjektivität des Zusatzkanals `a ⊗ p mod B` auf `ker σ`. Die aktiven und inaktiven Lösungsformeln (`e = 0`: `q = aη + bx, p = b(η + y) + az`; `e = 1`: `q = aη + dx, p = bη + dy`; inaktiv: `q = aη, p = bη`) sowie die Vergrößerungen `B′` und `F` benutzen weder `k_H = 12` noch die Injektivität von `Ξ`.
- **Ersatz „`U` hat keinen linearen Annullator“ für „`S` hat keinen linearen Annullator“ bei Nr. 5 (`L = 21`):** **trägt.**
  **Hergeleitet.** In [`chatgpt-c12-f2-e11-hebel.md`](chatgpt-c12-f2-e11-hebel.md) §4 (Z. 85–87) wird die Abwesenheit linearer Annullatoren von `S` an genau zwei Stellen verwendet: (i) jedes Nichtnullbild in `𝒟_{F̄}/H ↪ U_{F̄}³` hat Rang `2` (sonst hätte eine Linearkombination aus `U_{F̄} \ {0}` einen linearen Annullator in `F̄³`); (ii) ein überall rangzweies `3×2`-Pencil kann keinen konstanten linken Annullator `d` haben (sonst liefert die Determinante des verbleibenden `2×2`-Blocks eine Rang-`1`-Kombination). Beide Stellen benutzen nur `U` (nicht ganz `S`). Die Rückführung auf `J`-Syzygien außerhalb `{D = 0} ∪ {R = 0}` benutzt lediglich `C/HP₃ ≃ P₂/(DP₁)` (erzwingt `c₁ = c₂ = 0` für `D(d) ≠ 0`) und `R(d) ≠ 0` (Absorbieren von `LR`), nicht aber die Annullatorfreiheit von `S`. Auch `dim 𝒟/H = 0` und `e = 2` (`r = 1`) fallen über `Θ` ohne Verweis auf `S` (`opus-moonshot-c12.md` §3.3). Schließlich braucht die lineare Unabhängigkeit von `F₁, F₂` über `F₂(s/t)` (`chatgpt-c12-lemma-b.md` §1, Z. 24) ebenfalls nur die Annullatorfreiheit von `U`.

**Präzisierungen (drei Stellen):**
1. **Körpererweiterung `F̄`:** Dot schreibt in §1 (Z. 22) nur „`U` selbst keinen Annullator besitzt“, während die Quelle `chatgpt-c12-f2-e11-hebel.md` §4 (und `antigravity-c12-reste.md` §4.3) ausdrücklich „auch über `F̄`“ verlangt. Für `U` ist das kein Risiko: Da `U = U_roh ⊗ F` binär ist und ein generischer `Ω`-Punkt `a_t = a₀ + ζb₀` bei transzendentem `ζ` nur durch seine binäre Gerade annulliert wird (`E · (a₀ + ζb₀) = 0 ⇒ E · a₀ = E · b₀ = 0`), ist jeder lineare Annullator `E ∈ F̄³ \ {0}` eines Elements aus `U_{F̄} \ {0}` notwendig binär; die Existenz eines Elements mit Träger in dieser binären Geraden ist ein lineares System über `F₂`, sodass Annullatorfreiheit von `U` über `F₂`, `F` und `F̄` äquivalent ist. Sollte explizit vermerkt werden.
2. **Dualitäts-Versprecher in der Quelle (`chatgpt-c12-f2-e11-hebel.md` §4, Z. 87):** Bei `D(d(s, t)) = 0` liegt nicht der zu `D` gehörige Vektor `e₃` notwendig in jedem Spaltenraum von `M(s, t)`, sondern die Zeile `d(s, t)ᵀ` verschwindet auf `e₃`; dadurch hat der obere `2×2`-Block von `M(s, t)` überall Rang `≤ 1`. Die Folgerung (gemeinsamer Bild- oder Kernraum ⇒ Widerspruch zu Rang `2`) bleibt richtig; bei `rk R = 2` ist `{R = 0}` ein einzelner Punkt (weiterhin endlich).
3. **Abgrenzung zu Astra und zu `e = 2`:** Wie bereits in `antigravity-gegenlesung-c12-rest3.md` notiert, bedeutet „Kern des generischen Koeffizientenfunktionals `c(v)`“ präzise `ker(c_F(·)(1, ζ))` (nicht `ker c = K_uw`). Der Ausschluss von `e = 2` (`r = 1`) in Nr. 4–6 stammt aus Lemma B (iv) und `Θ` (in §1 nur implizit vorausgesetzt). Der Satz „wie bei Astra“ (Z. 20) darf nicht auf die Injektivität von `Ξ` bezogen werden, die in §2 erst durch `a₀ = 3 + j` angepasst wird.

---

### 2. §2, Rangbedingung — **Lücke** (Punktsumme bei `j = 1`; übrige Aussagen tragen)

**Hergeleitet.** Einzeln durchgesehen:

- **`j ≤ 1`, `a₀ = 3 + j`, `dim X′ = 3h − a₀`:** **trägt.** Wegen `H ⊆ 𝒟_F` gilt `ker 𝒟 ⊆ ker H`; da `dim(ker H) = 12 − k_H = 1` und `ker 𝒟` über `F₂` definiert ist, folgt `j = dim(ker Ξ) = dim(ker 𝒟) ∈ {0, 1}`. Damit `dim Ξ(X) = 12 − j` in `V ⊗ Λ` (`dim = 15`), also `a₀ = 15 − (12 − j) = 3 + j` linear unabhängige Gleichungen. Weil diese auf `V ⊗ ker M ⊆ Ξ(X)` identisch verschwinden, bleiben sie nach Einschränkung auf `V ⊗ D` linear unabhängig; somit ist `V ⊗ D → F₂^{a₀}` surjektiv und `dim X′ = 3h − a₀`.
- **`rk_{F₂(v)} M(c(v)) = 2` (`j = 0`) bzw. `3` (`j = 1`):** **trägt mit Präzisierung.** Für `ζ` transzendent über `F₂` ist `c(1, ζ) ≠ 0` (da `rk c ≥ 1`). Ein `x ∈ X_F` liegt in `ker H = ker(c_F(·)(1, ζ))` genau dann, wenn `Ξ_F(x) ∈ V_F ⊗ ⟨c(1, ζ)⟩`, also `Ξ_F(x) = P ⊗ c(1, ζ)` mit `M(c(1, ζ))P = 0`. Die Abbildung `x ↦ P` surjiziert `ker H` auf `ker M(c(1, ζ))` mit Kern `ker Ξ_F = (ker 𝒟)_F`. Daraus folgt `dim ker M(c(1, ζ)) = 1 − j`, also `rk M(c(1, ζ)) = 3 − (1 − j) = 2 + j`. Durch Transzendenz von `ζ` (und Nennerbeseitigung wie bei Astra) stimmt dies mit `rk_{F₂(v)} M(c(v))` überein. *(Präzisierung: `rk c ≥ 1` und Nennerbeseitigung bleiben bei Dot unausgesprochen, sind aber erfüllt.)*
- **Sollrang `2 + 9h − 3a₀ − dim F`:** **trägt.** `dim(V ⊗ X′) = 3(3h − a₀) = 9h − 3a₀`. Die Projektion `E = V ⊗ X → V ⊗ X′` ist surjektiv und schickt `B` nach `B′ ⊆ F` sowie jede inaktive Zusatzkoordinate `a ⊗ b ⊗ η` (`η ∈ D_a ∩ D_b`) nach `F`. Damit induziert sie eine Surjektion `E/B → (V ⊗ X′)/F`, und bei `rk σ = 2` lautet der Sollrang von `(σ, [a ⊗ p] mod F)` exakt `2 + 9h − 3a₀ − dim F`.
- **`h ≥ 2`:** **trägt.** Für `a₀ = 4` ist bei `h = 1` `dim(V ⊗ D) = 3 < 4`, die Kontraktion kann nicht surjektiv sein. Für `a₀ = 3` wäre `X′ = 0`, also `Ξ(X) = V ⊗ ker M` (`dim ker M = 4`), sodass ein nichtnulliges `T ∈ (ker M)^⊥ ⊆ 𝒟` ganz `X` annullierte, im Widerspruch zu `dim 𝒟 = 5`.
- **Punktsumme `Σ_P (5 − h + dim D_P) ≥ 21 − j`:**
  - Für **`j = 0`**: **trägt.** `Ξ` ist injektiv, also `Σ_P dim Ξ(W_P) = Σ_P dim W_P = 21`.
  - Für **`j = 1`**: **Lücke!** Dot schreibt (Z. 38):
    > „Falls `j = 1`, kann beim Wechsel `Ξ` insgesamt höchstens **eine** Dimension aus den Punkt-Farbräumen verschwinden: Es ist die gleiche binäre Kernlinie, und nach Fable `fable-c12-neuer-ansatz.md`, (B4), darf ein rechter Nichtnullwert in höchstens einem `W_{P,c}` vorkommen. Darum muss `Σ_P (5 − h + dim D_P) ≥ 21 − j`.“

    Fables `(B4)` für `j = 1` besagt nur, dass `x₀ ∈ ker Ξ \ {0}` in **höchstens einem Paar `(P, c)`** in `W_{P,c}` liegt. Das liefert lediglich `Σ_{P,c} dim Ξ(W_{P,c}) ≥ 20`. Verglichen mit `Σ_P dim Λ_P = Σ_P (5 − h + dim D_P)` wird aber **`Σ_P dim Ξ(W_P)`** mit `W_P = W_{P,1} ⊕ W_{P,2} ⊕ W_{P,3}`, und hier gilt `dim Ξ(W_P) = dim W_P − dim(W_P ∩ ⟨x₀⟩)`. Der Kernvektor `x₀` kann als **farbübergreifende Summe** (z. B. `w_{P,1} + w_{P,2} = x₀` mit `w_{P,c} ∈ W_{P,c}`) in `W_P` liegen, **ohne** in irgendeinem einzelnen `W_{P,c}` zu liegen.

    Setzt man `k := |{P : x₀ ∈ W_P}|`, so erzwingt die Direktheit von `B = ⊕_P P ⊗ W_P` in `V ⊗ X`, dass die Vektoren `{P ⊗ x₀ : x₀ ∈ W_P}` linear unabhängig sind, also die Punkte `{P : x₀ ∈ W_P}` in `F₂³` linear unabhängig sind. Folglich gilt `k ∈ {0, 1, 2, 3}` — **nicht** `k ≤ 1`! Die durch Dots Argument und die Direktheit von `B` allein gedeckte Schranke lautet daher nur `Σ_P (5 − h + dim D_P) ≥ Σ_P dim Ξ(W_P) = 21 − k ≥ 18`.

    **(Nachgerechnet.)** Ein Lauf von [`search4orb.cpp`](chatgpt-c12-singulaere-projektion/search4orb.cpp) (in `/tmp` mit `sum < 18` statt `sum < 20` im Zählmodus) zeigt, dass die Abschneidegrenze `sum < 20` in Z. 141 insgesamt **1.110** Matrixraum-Bahnen überspringt:

| `(h, sum)` | übersprungene Bahnen |
|---|---:|
| `(3, 19)` | 201 |
| `(4, 18)` | 575 |
| `(4, 19)` | 315 |
| `(5, 18)` | 19 |

Als Stichprobe wurden die `19` Bahnen bei `(h = 5, sum = 18)` vollständig getestet (ca. 15 s): `e = 0: 486.080` regulär, `3.402.560` Versuche, `27.264` nach Rang, **`compatible = 0`**; `e = 1: 11.376` regulär, `7.087.248` Versuche, `0` nach Rang, **`compatible = 0`**. Die **1.091** übersprungenen Bahnen bei `(3, 19)`, `(4, 18)` und `(4, 19)` bleiben offen. *(Zusatzbeobachtung, hergeleitet / nachgerechnet: Für `h < 5` gibt `(B4)` angewandt auf `U′ = V ⊗ C` zusätzlich `dim(B ∩ (F₂³ ⊗ (V ⊗ C))) ≤ 6(5 − h) − 1`; bei unserem konkreten Testraum `h = 4, sum = 19`, `mats = [1, 2, 4≪4, 8≪8]` mit `k = 3` (`P = 1, 2, 4`) blockiert diese Zusatzbedingung die naive Zerlegung mit sechs Punkten in `C` (`6 > 5`). Für `h = 5` ist `C = 0`, dort entfällt sie vollständig.)*

---

### 3. §2, Aufzählung (`search.cpp` und `search4orb.cpp`) — **trägt** (innerhalb von `sum ≥ 20`)

**Hergeleitet.** Die hier geprüfte Aufzählung, Gruppenbildung und Invarianz enthalten keinen Fehler; die Lücke aus Punkt 2 betrifft ausschließlich die Abschneidegrenze `sum < 20` in [`search4orb.cpp`](chatgpt-c12-singulaere-projektion/search4orb.cpp) Z. 141.

- **[`search.cpp`](chatgpt-c12-singulaere-projektion/search.cpp) (`a₀ = 3, j = 0`):** Der Diff gegen [`codex-astra-c12-rest3/search.cpp`](codex-astra-c12-rest3/search.cpp) ändert mathematisch nur `regular` zu `ranktwo` (und entfernt die Astra-spezifischen `assert`s). `ranktwo(a, b, c)` (Z. 35–44) prüft `!regular(a, b, c)` (Determinante in `F₂[Z]` identisch null) und berechnet über `cross` für alle drei Spaltenpaare `(j, k)` alle neun `2×2`-Minoren als Polynome vom Grad `≤ 4` in `Z`; es liefert exakt `true ⇔ rk_{F₂(Z)} M(c(1, Z)) = 2`. Die übrige Bahnsuche (`GL₃ × GL₃`) wurde bereits in `antigravity-gegenlesung-c12-rest3.md` geprüft. `sum < 21 || X.n != 3*h - 3` (Z. 117) ist für `j = 0` exakt.
- **[`search4orb.cpp`](chatgpt-c12-singulaere-projektion/search4orb.cpp) (`a₀ = 4, j = 1`):**
  - **Abdeckung durch drei Achtdimensionalräume:** Aus `Σ_P (5 − h + dim D_P) ≥ 20` folgt `Σ_P rk(m ↦ mP) ≤ 15`. Hätten höchstens einer der sieben Fano-Punkte Bildrang `≤ 2`, wäre die Summe mindestens `6 · 3 = 18 > 15`. Also haben mindestens zwei verschiedene Punkte Bildrang `≤ 2`. `GL₃(F₂)` ist 2-transitiv auf `F₂³ \ {0}` (setzt sie auf `e₀, e₁`); ihre zu Ebenen `p₀, p₁ ⊂ F₂⁴` erweiterten Bilder lassen sich unter `GL₄(F₂)` nach `dim(p₀ ∩ p₁) ∈ {0, 1, 2}` vollständig auf `(3, 12)`, `(3, 5)` und `(3, 3)` bringen. In Z. 190–195 kodiert `eb[0..7]` exakt diese drei 8-dim Räume *(nachgerechnet; `if(pat==0)eb[2]=64;` in Z. 193 ist redundanter, harmloser Code)*.
  - **Aufzählung und Kanonisierung:** `gen()` (Z. 168–186) durchläuft exakt alle RREF-Unterräume der Dimension `h ∈ {2, 3, 4, 5}` (Pivot jeweils das höchste gesetzte Bit, freie Einträge nur unterhalb des Pivots). `canon4` (Z. 111–117) reduziert nach RREF und packt `h ≤ 5` Zwölf-Bit-Zeilen in `60 < 64` Bit ohne Überlauf. `Basis::row[48]` reicht für `3 · 15 = 45` Pfad-/Koordinatenbits plus `2` Labelbits (`47 < 48`).
  - **Gruppen und Invarianz:** `makegroup(pat)` (Z. 118–129) erzeugt exakt `Stab_{GL₄}(p₀) ∩ Stab_{GL₄}(p₁)` mit den analytischen Ordnungen `36, 32, 576` *(nachgerechnet)*. Die Rechtsoperation `c ∈ {0..3}` in Z. 148 wirkt als `R_c ∈ GL₃(F₂)` (`e₀ ↦ e₀, e₁ ↦ e₁, e₂ ↦ e₂ + c₀e₀ + c₁e₁`), das Paar `(mp, c)` wirkt als `M ↦ L_mp M R_c`, erhält jeden der drei 8-dim Räume und ist eine Gruppenoperation (mit `mp` linear, sodass `mp[d ^ c₀a ^ c₁b] = mp[d] ^ c₀mp[a] ^ c₁mp[b]`). Unter `(L_mp, R_c)` sind `sum`, `X.n == 3h − 4`, `B`, `freeRows`, `target`, `rk M(c(v)) = 3` (`regular` prüft über `drop(·, i)` für `i = 0..3` exakt alle vier `3×3`-Minoren) sowie die Menge `tests[e]` (alle Ebenen in `F₂³` bzw. in `(F₂³)²` ohne generische Abhängigkeit und ohne gemeinsamen Faktor `s, t, s + t`, invariant unter `R_cᵀ`) exakt invariant *(an Stichproben für alle drei `pat` in Python nachgerechnet)*. `seen4` wird erst *nach* der Prüfung `sum < 20 || X.n != 3*h − 4` abgefragt; beide Bedingungen sind invariant, sodass pro Bahn genau ein Vertreter getestet wird. Das `break;` in Z. 81 ist zulässig, weil zwei Lösungen desselben Rahmens sich um `η ∈ D_a ∩ D_b` unterscheiden und daher Pfad mod `B′` sowie `[a ⊗ p] mod F` unverändert lassen.
  - **Parameterabruf:** `run.sh` startet `/tmp/c12-proj4 full`, also `countonly = false` (`argc == 2`). Für `e = 1` wird `(M[x], M[y], 0)` geprüft, für `e = 0` `(M[x], M[y], M[z])` über alle `x, y, z`.

*(Hinweis zur Übertragbarkeit der Lücke aus Punkt 2: Auch wenn `sum` auf `≥ 18` gesenkt wird, gilt das Taubenschlag-Argument weiter! Bei `Σ_P rk(m ↦ mP) ≤ 17` haben mindestens vier Punkte Bildrang `≤ 2`, denn `6 · 3 = 18 > 17`; die drei 8-dim Räume decken also auch `sum ∈ {18, 19}` vollständig ab.)*

---

### 4. §3: `R = (D, E, 0, 0)`, bedingter Ausschluss und `beweglich-exakt.py` — **Lücke** (zwei Stellen in Z. 61 und Z. 63)

**Hergeleitet.**

- **Herleitung `R = (D, E, 0, 0)` in Nr. 6 (`L = 20`) bei annullierbarem `U` (Z. 59):** **trägt mit kleiner Präzisierung.** Sei `f = F(a) ≠ 0` (`F ∈ H ⊗ P₂`) und `Df = 0` (`D ∈ P₁ \ {0}`). Aus `ker₃ = P₂R + P₁Q` (`chatgpt-c12-f2-e11-hebel.md` §3) folgt `DF = BR + LQ` (`B ∈ P₂, L ∈ P₁`).
  - Bei `D ∣ L` (`L = cD`) ersetzt man `F` durch `F′ = F − cQ`; aus `DF′ = BR` und `R mod D ≠ 0` (`rk R ≥ 2`) folgt im Integritätsring `F[X₀, X₁, X₂]/(D)` `D ∣ B`, nach Kürzen `F′ ∈ P₁R`, also `f = 0`, Widerspruch.
  - Bei `D ∤ L`: Hat `R mod D` Komponentenrang `≥ 2`, teilt die irreduzible Linearform `L̄` im faktoriellen Ring `F[X₀, X₁, X₂]/(D)` nicht alle Komponenten von `R̄`. Aus `B̄R̄ + L̄Q̄ = 0` folgt `L̄ ∣ B̄`, also `B = LM + DB₁` mit **`M ∈ P₁`** *(Präzisierung: Grad 1 bei Dot implizit)*, damit `L(Q − MR) = D(F − B₁R)`, also `Q − MR = Dℋ` (`ℋ ∈ H ⊗ P₁`). Nach Auswertung ist `D(a)ℋ(a) = 0`, per K35a `ℋ(a) = 0`, also `ℋ ∈ FR` und `Q ∈ P₁R`, Widerspruch.
  - Folglich hat `R mod D` Rang `1`; wegen `rk R ≥ 2` gilt `rk R = 2` und `D ∈ span(R)`, nach Basiswechsel `R = (D, E, 0, 0)`. `D` wird hierbei nicht als binär vorausgesetzt, was Dot ausdrücklich trennt.

- **Bedingter Ausschluss ohne gemischte Syzygie (Z. 61):** **Lücke** (auf `Ω` in `{D = 0}` bei nichtbinärem `E`; Rest trägt mit Präzisierung).
  - Mit `U = ⟨f, G⟩`, `G = U_F` ohne linearen Annullator und ohne gemischte Syzygie `LG + Mf = 0` (`L ≠ 0`) folgt aus `a · u(h) = 0` tatsächlich `u(h) = λDf`. *(Präzisierung: Für `L = 20` sollte die Eindeutigkeit von `D` bis auf Skalar begründet werden: Zwei unabhängige Annullatoren `D₁, D₂` erzwängen `R = (D₁, D₂, 0, 0)`, sodass `f` auf `Ω` höchstens an einer Stelle getragen wäre, was bei `rk α = 2` ausgeschlossen ist.)*
  - Weil `D` binär ist, folgt aus `D(a) = 0` an jeder Stelle in `supp(f)` auch `D(b) = 0`, also `a · w(h) = b · u(h) = λD(b)f = 0`, und ebenso `w(h) = μDf`.
  - Auf `Ω` außerhalb `{D = 0}` ist `u(h) = w(h) = 0`, also `p(h) = bh`; Anwenden von `π` auf `D(a)h₁ + E(a)h₂ = 0` liefert dort `D · p(h₁) + E · p(h₂) = D(b)h₁ + E(b)h₂ = 0`.
  - **Lücke auf `Ω` in `{D = 0}`:** Dot folgert: „`D(b) = 0` und `E(a) ≠ 0` im bewegten Rahmen erzwingen `h₂ = 0`.“ Das gilt nur, wenn der Schnittpunkt `p_{DE} = {D = E = 0}` keine bewegte Stelle `a_t` auf `{D = 0}` trifft (z. B. wenn auch `E` binär ist). Ist `E` nicht binär, **kann** `E(a_t) = 0` auf `{D = 0}` eintreten. **Konkretes Gegenbeispiel:** `D = X₀` (binär), `E = X₁ + zX₂`, binärer Rahmen `(a, b, N) = (4, 2, 1)`, also `X = a + zb = (0, z, 1)`. Dort gilt `D(X) = D(b) = 0`, **`E(X) = z + z = 0`** und `E(b) = 1 ≠ 0` *(nachgerechnet)*. An einer solchen Stelle folgt aus `D(a)h₁ + E(a)h₂ = 0` nicht `h₂ = 0`, sondern aus `E · p(h₂) = 0` lediglich `h₂ = λ₂ c f` (mit `D = c(a × b)`). Ohne `λ₂ = 0` oder `E(a_t) ≠ 0` schließt das Argument `Θ(r) = 0` nicht.

- **Formel `G = D(D + E)h₁ = E(D + E)h₂` und [`beweglich-exakt.py`](chatgpt-c12-singulaere-projektion/beweglich-exakt.py) (Z. 63–65):**
  - `LG + Mf = 0` (`L ≠ 0`) und `Df = 0` ergeben exakt `DLG = 0`. Die Fünfer-Schranke (`1 + 1 + 1 + 2 = 5 < 6`) bei vier fest binären Geraden `D, E, D + E, L` trägt (auf jeder der drei ersten Geraden ist `N` eindimensional und `(h₁, h₂)` eindimensional, auf `L` ist `N` eindimensional und `(h₁, h₂)` höchstens zweidimensional).
  - **Lücke in der Formel `G = D(D + E)h₁ = E(D + E)h₂`:** Nach `chatgpt-c12-f2-e11-hebel.md` §3 ist `G = U_F = R(X^[2]) = D(X^[2])h₁ + E(X^[2])h₂` (`F`-linear in `R`). Mit `D` binär (`D(X^[2]) = D(X)²`) und `D(X)h₁ = E(X)h₂` erhält man `E(X) · G = D(X) · (D(X)E(X) + E(X^[2])) · h₂`. Das kürzt sich **nur** dann zu `G = D(D + E)h₁ = E(D + E)h₂`, wenn **auch `E` binär ist** (`E(X^[2]) = E(X)²`).
  - **Gegenbeispiel am Zeugen von [`beweglich-exakt.py`](chatgpt-c12-singulaere-projektion/beweglich-exakt.py) (`D = X₀, E = zX₂`):** *(nachgerechnet)* Dort ist `E(X^[2]) = zX₂(X)² ≠ z²X₂(X)² = E(X)²`. Der echte dritte Faktor von `G` ist das **binäre** `D + X₂ = X₀ + X₂`, nicht `D + E = X₀ + zX₂`. An den beiden Rahmen `(4, 3, 3)` (`X = (z, z, 1)`) und `(6, 1, 6)` (`X = (z, 1, 1)`) gilt zwar `D(X) + E(X) = 0` (also `h₁ = h₂`), aber `G = z²X₂(X)²h₁ + zX₂(X)²h₂ = z(z + 1)X₂(X)²h₁ ≠ 0`. Für `R = (X₀, zX₂)` wären alle vier echten Nullgeraden `X₀, X₂, X₀ + X₂, X₁` binär, sodass dort die Fünfer-Schranke tatsächlich noch greifen würde. *(Für ein wirklich bewegliches `E = X₁ + zX₂` gilt dies nicht mehr: bereits `E(X) = 0` trifft die vier binären Rahmen `(4, 2, 1), (4, 3, 3), (5, 2, 5), (5, 3, 7)` mit den Normalen `1, 3, 5, 7`, nachgerechnet; die Warnung vor der Fünfer-Schranke ohne Binarität bleibt also im Grundsatz richtig.)*
  - **Aussagekraft von [`beweglich-exakt.py`](chatgpt-c12-singulaere-projektion/beweglich-exakt.py):** **trägt.** Das Skript prüft exakt `cross(a, b) = N`, `DEL(D + E)(X) = 0` und `det(A) = 128` (`z⁷ ≠ 0`) in `F₂[z]` *(nachgerechnet)* und bezeugt wie von Dot ausdrücklich vermerkt **nur** das Normalenmodell, keine gemischte Syzygie und keine Brent-Gleichungen.

---

### 5. §4: `dim K_uw = 3` und `δ_Y ≤ 2ℓ₀` — **trägt mit Präzisierung**

**Hergeleitet.**

- **Nr. 1 und 2 (`(12, 23)`, Z. 71):** **trägt mit Präzisierung.** Für zwei Syzygien `DᵢF₁ + EᵢF₂ = LᵢQ` (`ker₃ = P₁Q`) liefert `Δ = D₁E₂ − D₂E₁ ≠ 0` nach Cramer `ΔF₁ = (E₂L₁ − E₁L₂)Q`. Da `Q` primitiv ist, folgt `Δ ∣ (E₂L₁ − E₁L₂)`, wegen Gradgleichheit `(2 = 2)` konstant, also `f₁ = 0`. *(Präzisierung: Primitivität von `Q` braucht über „kein Linearfaktor“ hinaus auch, dass `Q` kein Skalarvielfaches einer irreduziblen Quadrik `q₀` ist; sonst verschwände `h ∈ H` auf ganz `Ω`, weil `q₀` keine binäre Gerade identisch annulliert.)* Bei `Δ = 0` sind `D₁, E₁` unabhängig (sonst linearer Annullator in `S`), also teilerfremd, somit `(D₂, E₂) = c(D₁, E₁)`.
- **Nr. 8 (`(11, 21)`, `f ∉ HP₂`, Z. 71):** **trägt.** In `C/HP₃ ≃ P₂/(DP₁)` erzwingt `EᵢU_F + D′ᵢf = 0` wegen `D ∤ ℓ` sofort `D ∣ D′ᵢ`, also `D′ᵢ = cᵢD`. Eine nichttriviale Linearkombination eliminiert `f` und ergäbe einen linearen Annullator von `U_F`, Widerspruch.
- **Nr. 7 (`(11, 20)`, `ℒ ⊆ HP₂`, Z. 73):** **trägt mit Präzisierung.**
  - Bei `rk R ≥ 3` (auch `rk R = 4` als `(X₀, X₁, X₂, L₃)`) enthält `R ∧ Q_F` die drei Fano-Kubiken `(X₁X₂(X₁+X₂), X₂X₀(X₂+X₀), X₀X₁(X₀+X₁))` mit `gcd = 1`. Aus `Q = (p/q)Q_F + βR` folgt `q ∣ gcd(R ∧ Q_F) = 1`, aus Gradgründen `p/q = c ∈ F`, dann `β = L ∈ P₁` (`gcd(R) = 1`), also `Q = cQ_F + LR`; `Q ∉ P₁R` erzwingt `c ≠ 0` gegen `U_F ≠ 0`. Damit sind `R, Q_F, Q` über `K = F(X₀, X₁, X₂)` unabhängig; Elimination von `F₁` (der Quadrik für `f`) in zwei Syzygien liefert `Δ = D₁E₂ − D₂E₁ = 0`. *(Präzisierung: Dot schreibt in Z. 73 für die zweite Quadrik `F₁` und für die formale Relation beide Male `Q`.)* Wegen `rk R ≥ 3` hat nach §3 kein `f′ ∈ HP₂ \ {0}` einen linearen Annullator, also sind `D₁, E₁` teilerfremd und `dim Σ ≤ 1`.
  - **Präzisierung bei `rk R = 2`, `Q ∉ (*, *, 0, 0)`:** Hier liefert `Δ = 0` die Proportionalität erst, wenn ausgeschlossen ist, dass **alle** Syzygien proportionales Paar `(Dᵢ, cDᵢ)` haben (d. h. dass `f′ = f + cU_F ≠ 0` zwei unabhängige lineare Annullatoren `D₁, D₂` besitzt). Das lässt sich in drei Zeilen schließen: Nach §3 gilt `⟨D₁, D₂⟩ = span(R) = ⟨X₀, X₁⟩`. Aus `X₀F′ = B₀R + L₀Q` und `X₁F′ = B₁R + L₁Q` folgt mit `X₀ ∤ L₀`, `X₁ ∤ L₁` (sonst `f′ = 0`) in den Komponenten `k ∈ {3, 4}` zugleich `X₀F′_k = L₀Q_k` und `X₁F′_k = L₁Q_k`, also `X₀X₁ ∣ Q_k`; bei `Q_k = c_k X₀X₁ ≠ 0` erzwänge `L₀X₁ = L₁X₀` das ausgeschlossene `X₀ ∣ L₀`. Daher `Q₃ = Q₄ = 0`, im Widerspruch zu `Q ∉ (*, *, 0, 0)`.
- **Folgerung `dim K_uw = 3` (Z. 71):** **trägt mit Präzisierung.** Da `u` auf `H` (`dim = 4`) nicht null ist und in den höchstens eindimensionalen Syzygieraum `Σ` abbildet, gilt `dim ker(u) = 3`. Für `h ∈ ker(u)` ist `u(h) = 0`, und aus `w_Y = b₀u_Y = 0` (`chatgpt-c12-f2-e11-hebel.md` §1) folgt **`w(h) ∈ U³`** (trotz `ℓ₀ > 0` — *dieser Zwischenschritt sollte explizit stehen*). Mit `a · w(h) = b · u(h) = 0` ergibt `U = 0` (Nr. 1) bzw. die Annullatorfreiheit des eindimensionalen `U` (Nr. 2, 7, 8) sofort `w(h) = 0`.
- **Skalarlift der `9` Koordinatenformen (Z. 75):** **trägt.** `K_uw` entspricht binärem `𝒟` (`dim_F₂ 𝒟 = 3`), weil ein binäres `T ∈ 𝒟` wegen `a × T(q) ∈ U³` (und `a · (a × T(q)) = 0`) in `H` liegt und als binäres Polynom durch Verschwinden bei `(1, ζ)` identisch verschwindet. Die `9` Koordinatenformen sind bei `k_H = 12` direkt und bei `k_H = 11` per `Θ` unabhängig.
- **Schranke `δ_Y ≤ 2ℓ₀` (Z. 77):** **trägt.** Aus `dim D_c^Y + dim V_Y^{(c)} = d_Y` und `Σ_c dim V_Y^{(c)} ≥ |Y|` (`(W2)`) folgt `Σ_c dim D_c^Y ≤ 3d_Y − |Y| = d_Y + ℓ₀`. Da an jeder `Y`-Stelle der Nullfarbe `c₀` die beiden anderen Linksvektoren gleich `P_t` sind und `ρ_{c₀} = ρ_{c₁} + ρ_{c₂}`, liegt auch `P_t ρ_{c₀}^T` in `D_{c₁}^Y + D_{c₂}^Y`; somit ist `E_Y^+ = D₁^Y + D₂^Y + D₃^Y`, also `dim E_Y^+ ≤ d_Y + ℓ₀`. Mit `dim E_Y = |Y| − d_Y = d_Y − ℓ₀` (`(A2)`) ergibt sich `δ_Y = dim E_Y^+ − dim E_Y ≤ 2ℓ₀`.

---

### Wo `F₂` gebraucht wird (und stillschweigende Mehrannahmen)

**Hergeleitet.**
- **§1:** Binäre Zerlegung `B_c = ⊕_P P ⊗ W_{P,c}` (sieben Fano-Punkte, Lemma F), drei Farben (`u = 2`, `|Y| = 42`, `|Ω| = 17`), und für Nr. 5 die Äquivalenz der Annullatorfreiheit von `U` über `F₂`, `F` und `F̄` (binäres `U` und transzendentes `ζ`).
- **§2:** Endliche Aufzählung über `GL₃(F₂)` (2-transitiv), `GL₄(F₂)` (drei Ebenenpaare), `GL_h(F₂)`-RREF und `sum_P` über sieben Punkte; Charakteristik `2` in `cross`, `regular`, `ranktwo`, den Lösungsformeln und der Invarianz `det R_c = 1`. Das Taubenschlag-Argument `6 · 3 = 18 > 17` nutzt `|PG(2, F₂)| = 7`. Für `k ≤ 3` bei `j = 1` wird `dim F₂³ = 3` genutzt.
- **§3:** Die Herleitung `R = (D, E, 0, 0)` ist körperunabhängig (nutzt nur `F[X₀, X₁, X₂]` als UFD und K35a). Der bedingte Ausschluss und die Fünfer-Schranke nutzen Charakteristik `2` (Frobenius `X^[2]`, `D(X^[2]) = D(X)²` für binäres `D`) und die Fano-Binarität von `D` (sowie stillschweigend auch von `E` an den zwei oben benannten Lückenstellen).
- **§4:** Die Syzygie-Elimination (`Nr. 1, 2, 7, 8`) ist weitgehend körperunabhängig (die drei Fano-Kubiken in `R ∧ Q_F` haben `gcd = 1` auch über `F̄`, nutzen aber in `X_i X_j (X_i + X_j)` die Form `R(X^[2])` in Charakteristik `2`). Der Skalarlift von `K_uw` nutzt Transzendenz von `ζ` über `F₂` und binäre `W_P`. Die Schranke `δ_Y ≤ 2ℓ₀` nutzt drei Farben (`ℓ₁ + ℓ₂ + ℓ₃ = 0`, `ρ₁ + ρ₂ + ρ₃ = 0`).

Stillschweigend stärkere Annahmen als die Quellen hergeben wurden an den drei oben benannten Stellen gefunden: (1) `k ≤ 1` statt `k ≤ 3` bei `j = 1` in §2, (2) `E(a) ≠ 0` auf `{D = 0}` in §3 Z. 61 und (3) Binarität von `E` in der Formel `G = D(D + E)h₁ = E(D + E)h₂` in §3 Z. 63 (sowie im engeren Sinne `F̄` in §1 Z. 22 und die Eindeutigkeit von `D` bei `L = 20` in §3 Z. 61).

---

## Teil 2: Was sich ergibt (vermutet, keine ausgeführten Beweise)

1. **Schließen der `sum ∈ {18, 19}`-Lücke bei `j = 1` (`vermutet`).** Die noch offenen `1.091` Bahnen bei `(h = 3, sum = 19)` und `(h = 4, sum = 18, 19)` lassen sich mit derselben `search4orb.cpp`-Logik (Grenze `sum < 18`) unmittelbar durchlaufen; zudem liefert `(B4)` auf `U′ = V ⊗ C` die noch ungenutzte Zusatzschranke `dim(B ∩ (F₂³ ⊗ (V ⊗ C))) ≤ 6(5 − h) − 1`, die bei `h = 3, 4` viele dieser Räume vorab einschränken dürfte.
2. **Korrekte Frobenius-Formel für die gemischte Syzygie bei nichtbinärem `E` (`vermutet`).** Im Fall `D` binär, `E` nicht zu einer binären Form proportional und `LG + Mf = 0` liefert die echte Bedingung `D(X)E(X) + E(X^[2]) = 0` (statt `D + E = 0`) eine stärkere Kopplung zwischen den Normalen auf `E = 0`, `L = 0` und dieser Quadratik. Ein überarbeiteter Test, der zudem `R(X^[2])` statt nur `N ⊗ (E(X), D(X))` einbezieht, könnte klären, ob die Fünfer-Schranke — oder zumindest eine verschärfte Normalenbedingung — dort tatsächlich bricht.
3. **Verbindung von `dim_F₂ 𝒟 = 3` und `δ_Y ≤ 2ℓ₀` in Nr. 1, 2, 7, 8 (`vermutet`).** Die neun unabhängigen Koordinatenformen des binären Raums `𝒟` aus §4 drücken den `Y`-Raum in `Sym²(F₂³) ⊗ 𝒟*` (Dimension `18`, gegenüber `dim E_Y = 21`). Kombiniert mit der durch `δ_Y ≤ 2ℓ₀ ≤ 4` begrenzten Abhängigkeitszahl unter den `Ω₀`-Klassen könnte sich ein kompakterer Test ergeben, der den vierten `H`-Generator nicht vorab eliminieren muss.
