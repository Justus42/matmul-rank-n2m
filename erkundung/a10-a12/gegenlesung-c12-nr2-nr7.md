Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: C₁₂ über F₂, Nr. 2, Nr. 7 (Rang 3) und Nr. 8

Claude Code (Fable), Auftrag [`gegenlesung-c12-nr2-nr7`](auftrag-gegenlesung-c12-nr2-nr7.md). Lesestand: `43d9dd1` (erster Commit auf `main` mit dem Auftrag); gelesen auf `f58b8a0`. Die Gegenprüfer mit ihren Ausgaben liegen in [`gegenlesung-c12-nr2-nr7/`](gegenlesung-c12-nr2-nr7/).

Verbrauch: fünf Rechenblöcke, der längste gut zwei Minuten (Aufstellung am Schluss). Keine Subagenten, keine Fremdmodell-Anfragen, kein Lean. `versuche/` habe ich gelesen (`V-C12-nr7-rang3-h0-t5.md` und die übrigen C₁₂-Einträge); einen eigenen gescheiterten Ansatz gibt es nicht abzulegen.

**Belegarten.** *übernommen*: an der genannten Fundstelle nachgeschlagen, dort nicht hergeleitet. *hergeleitet*: hier von Hand nachvollzogen oder neu hergeleitet. *nachgerechnet*: eigene Programme oder Nachlauf fremder Programme. Meine eigenen Schlüsse sind höchstens **vermutet**. Einen Status setze ich nicht.

## Teil 1: Urteil

### Fallabdeckung

Unter den übernommenen Rahmeneingängen ist jeder Unterfall von Nr. 2, Nr. 7 Rang 3 und Nr. 8 von einem der Berichte erfasst. Ich habe keinen unbehandelten Unterfall gefunden und keinen Schritt, der falsch ist. Zwei Zellen ruhen allein auf Suchprogrammen ohne unabhängige Nachimplementierung, nämlich Grad eins in Nr. 2.

**Nr. 2** (`(k_H, L) = (12, 23)`, `u = 1`, ein Atom am Punkt `P`):

| Atom | Grad eins | Grad zwei | andere Grade |
|---|---|---|---|
| Einzelatom | Dot, gemeinsamer Lift §§1–3 (`projection.cpp`, `lift.cpp`). Allein programmgetragen; Nachlauf zeichengleich. | Dot, Grad zwei §§1–2. Eigener Gegenprüfer, alle drei Atomfarben. | entfallen: Büschel mit zwei Zeilen und drei Spalten, Grad null macht `H` binär (`chatgpt-c12-restfaelle.md` §1) |
| Dreieratom | Dot, Atomreste §2 (`trio.cpp`, `tl_fast.cpp`). Allein programmgetragen; Nachlauf siehe U12. | Dot, Grad zwei §§1–2. Eigener Gegenprüfer. | wie oben |

**Nr. 8** (`(11, 21)`, `u = 1`, `f ∉ HP₂`):

| Zweig | erledigt durch |
|---|---|
| `r₄ ∈ {X₀, X₁, X₀+X₁}`, Einzel- und Dreieratom | Helium, Bericht 1 §1.2–§1.3; Eindeutigkeitsschritt durch Opus A1 §1.2 |

**Nr. 7 Rang 3** (`(11, 20)`, `u = 1`; jede Zeile gilt für Einzel- und Dreieratom):

| Unterfall | Zweig | erledigt durch |
|---|---|---|
| Vorstufe | `E′` durch `P₀` oder `Q₁` | Helium, Bericht 2 §0 (Lemma `E ∩ E′ = Q₂`) |
| I | `α·Q₁ = 0`, `γ = 0` | Helium, Bericht 1 §2.2 (wörtlich wie Nr. 8) |
| II, `r₄ ≠ E′` | `r₄ = Y₂` (IIa-1), `r₄ = Y₀+Y₂` (IIa-2) | Opus A1 §2.2, Projektionstest `(L, j₀)` |
| | `r₄ = Y₀+Y₁+Y₂` (IIa-3) | Dot IIa-3 §2, Relation (3) |
| II, `r₄ = E′` | `rk(p\|_{E′}) = 2`, `s\|_{E′} = p\|_{E′}` (Heliums IIb) | Opus, Gegenlesung A4 |
| | `rk(p\|_{E′}) = 2`, `s\|_{E′} = 0` | Opus, Gegenlesung B2 mit A4 |
| | `rk(p\|_{E′}) = 1` | entfällt an `rk R = 3` (U5) |
| | `rk(p\|_{E′}) = 0` (dritte Bahn) | Dot IIa-3 §3 |
| III | `c_λ = 0`, alle drei `β` | Opus, Gegenlesung A3 |
| | `c_λ = 1`, `β = Y₀` | Opus, Gegenlesung A3 |
| | `c_λ = 1`, `β ∈ {Y₁, Y₀+Y₁}` | Opus, Gegenlesung A3 mit A4 |

Die `W₀`-Lift-Programme von Helium (`check_ii.cpp`, `check_iii.cpp`) und ihre abgewandelten Kopien tragen in dieser Tabelle keinen Fall mehr. Die ungeklärten Filter aus Opus' Gegenlesung B4.3 sind damit für die Abdeckung ohne Belang.

### Einzelurteile

| Nr. | Schritt | Urteil |
|---|---|---|
| U1 | Nr. 2: Nichtannullator-Lemma für ganz `S` | trägt |
| U2 | Nr. 2: Normalform in Grad zwei, beide rohen Fehler, `G = e₁ + z e₂` | trägt mit Präzisierung |
| U3 | Nr. 2: gemeinsame U-Koordinate (2), lokale Bedingung (3), Trägertests | trägt |
| U4 | Nr. 7/8: Schluss von A1 aus den formalen Budgets | trägt |
| U5 | Nr. 7: Zerlegung I/II/III und die Zweige von II | trägt mit Präzisierung |
| U6 | Nr. 7: Projektionstest für IIa-1 und IIa-2 | trägt mit Präzisierung |
| U7 | Nr. 7: Dots Relation (3) für IIa-3 | trägt mit Präzisierung |
| U8 | Nr. 7: Frobeniusfaktor für die dritte IIb-Bahn | trägt |
| U9 | Nr. 7: Opus' Ausschluss von IIb (Rang zwei) | trägt mit Präzisierung |
| U10 | Nr. 7: Opus' Ausschluss von III | trägt mit Präzisierung |
| U11 | Nr. 8 und Unterfall I | trägt (nur an den benutzten Stellen nachvollzogen) |
| U12 | Programme: Übereinstimmung mit dem Text, Ein-Programm-Stellen | trägt mit Präzisierung |

### U1. Nichtannullator-Lemma für ganz `S` — trägt

**Übernommen.** `chatgpt-c12-f2-e11-hebel.md` §5, erster Absatz: Bei `(12, 23)` ist `J = HP₁`, `S = HP₂`, `C = HP₃`. Der H-Kern in Grad zwei ist `⟨Q⟩`, in Grad drei `P₁Q`, und `Q` hat keinen gemeinsamen Linearfaktor. Die Zählung stimmt: `24 − 23 = 1` und `40 − 37 = 3`.

**Hergeleitet.** Sei `s = F(a)·h ∈ S` mit `F ∈ H ⊗ P₂` und `E ≠ 0` linear mit `E s = 0`. Dann liegt `EF` im kubischen Kern, also `EF = LQ` mit `L ∈ P₁`. Modulo `E` ist `LQ ≡ 0`. Der Restklassenring ist nullteilerfrei. Wäre `L ≢ 0`, so teilte `E` jede Komponente von `Q`. Also ist `L = cE`, dann `E(F − cQ) = 0` und `F = cQ`, das heißt `s = 0`. Der Schluss gilt über `K` und jeder Erweiterung. Die Folgerung für den Träger ist richtig: Spannen die `a_t` auf dem Träger von `s` weniger als `K³` auf, so gibt es eine Linearform, die sie alle annulliert, und sie annulliert `s`. Der Bericht braucht das Lemma tatsächlich für ganz `S` und nicht nur für `U`, weil die Trägertests auch die Hebungen der Atommasken und ihre Summen mit `v_*` betreffen.

### U2. Normalform in Grad zwei — trägt mit Präzisierung

**Hergeleitet.** Ich habe die Kette aus §1 des Berichts einzeln nachgerechnet.
- Mit `a = A/λ`, `b = β/λ`, `q = λQ_roh`, `p = λQ₁` ist `u(T) = A × T(Q₁) + (α × β) ĥ` und `w(T) = β × T(Q₁)`. In Charakteristik zwei folgt `u + z w = α × e` und `w = β × e` mit `e = T(Q₁) + β ĥ`. Das ist (1).
- `ĥ` ist ein Polynom vom Grad höchstens zwei: Ein binärer Kovektor mit Werten `(1, 0)` auf `(α, β)` gibt `ĥ` als Polynom vom Grad höchstens drei, einer mit Werten `(0, 1)` gibt dasselbe für `z ĥ`. Der Koeffizient von `z³` ist `T₂(Q₁) = β ĥ₂`. Damit verschwindet der Koeffizient von `z²` in `e`, und `e` hat Grad höchstens eins.
- Am Atom ist `(R, W) = (cG, dG)` mit `G = P × T(Q₁)`, weil dort `a × b = 0` gilt. Beim Dreier ist `G` an den drei Plätzen gleich, denn `𝒟_rel` schickt die Differenzen der rohen Zeilen in den Punkt.
- Aus `T(Q_roh) ∥ P` folgt das Querwertpaar `(zG, G)`. Die Abbildung von `𝒟_rel/H₀` auf dieses Paar ist injektiv, ihr Kern ist nach Definition `H₀`. Aus Grad zwei von `T` folgt `deg G ≤ 1`. Sind die beiden Koeffizienten von `G` abhängig, so ist `T mod H₀` ein Polynomvielfaches eines Erzeugers vom Grad höchstens eins. Das widerspricht Primitivität oder Grad.

Die Fundstelle für „Grad eins oder zwei“ (`chatgpt-c12-restfaelle.md` §1, Büschel mit zwei Zeilen und drei Spalten, Grad null ausgeschlossen) habe ich nachgeschlagen.

**Präzisierung.** Der Bericht normiert die Farbe des Einzelatoms durch einen inneren binären Basiswechsel auf `(1, 0)` und begründet die Zulässigkeit in einem Satz. Der Wechsel wirkt als Möbius-Abbildung auf `z` und mischt die beiden Fehler. Das ist plausibel, im Text aber nicht durchgerechnet. Die Normierung ist entbehrlich: (1) und die Gestalt von `G` gelten für jede Atomfarbe `(c, d)`. Mein Gegenprüfer rechnet deshalb die Farben `10`, `01` und `11` einzeln und erhält dreimal dasselbe Ergebnis (U3).

### U3. Gemeinsame U-Koordinate und Trägertests — trägt

**Hergeleitet.** Alle sechs Komponenten von `R` und `W` liegen im binär definierten Raum `S`. Zieht man von einer Komponente die Hebung ihres Y-Teils ab, so bleibt ein Vektor in `S` ohne Y-Teil, also ein Vielfaches von `v_*`. Das ist (2). An einer Stelle hat der Vektor `v_*` genau ein Bit, und dieses Bit steht in `R` und in `W`. Die Masken des Dreiers muss man nicht eigens bestimmen: `R_Y` und `W_Y` liegen in `S_Y³`, also liegen die Masken `(c)` und `(d)` der drei Plätze in `S_Y`, und sie sind unabhängig. An einer Stelle mit `v_* = 1` sind `R`, `W` und `G` Polynome vom Grad höchstens eins, also auch `D` und `E`. Die Aufzählung aller `8⁴` Tupel `(D₀, D₁, E₀, E₁)` ist damit vollständig und hängt nicht von der Wahl der Hebung ab. Der Trägertest lässt für jedes Tupel alle Stellen zu, die (3) erlauben. Das ist eine Obermenge des wirklichen Trägers, der Test ist also notwendig.

**Nachgerechnet (eigener Prüfer [`nr2_grad.py`](gegenlesung-c12-nr2-nr7/nr2_grad.py)).** Er ist aus dem Text geschrieben, ohne Code von `local.py` oder `verify.py`. Das Bild von `e ↦ (α × e, β × e)` baut er direkt aus dem Kreuzprodukt. Den Rang über `F₂(z)` bestimmt er durch bruchfreie Elimination in `F₂[z]`, nicht durch Determinanten und nicht durch Auswertung in einem endlichen Körper.

| Atom | lokal realisierbar | bestehen den U-Test allein | Histogramm bestandener Tests | bestehen alle |
|---|---:|---:|---|---:|
| Einzel, Farbe `10` | 2774 | 212 | 0→2418, 1→162, 2→194 | 0 |
| Einzel, Farbe `01` | 2774 | 212 | 0→2418, 1→162, 2→194 | 0 |
| Einzel, Farbe `11` | 2774 | 212 | 0→2418, 1→162, 2→194 | 0 |
| Dreier | 3556 | 1072 | 0→900, 1→1584, 2→108, 4→964 | 0 |

Die Zahlen stimmen mit dem Bericht überein. Als Kontrolle läuft derselbe Filter für Grad eins (`G`, `D`, `E` konstant). Dort bestehen je 60 von 64 Paaren `(D₀, E₀)` alle Tests. Der Filter ist also nicht von selbst leer, und Grad eins braucht wirklich den Lift.

### U4. Schluss von A1 aus den formalen Budgets — trägt

**Übernommen.** Die Budgets stehen an der genannten Stelle (`chatgpt-c12-f2-e11-hebel.md` §3, Absatz „formale Budgets“): bei `L = 21` ist `dim HP₃ = 34` und `C/HP₃ ≃ P₂/(DP₁)`; bei `L = 20` ist `C = HP₃ ⊕ gP₂`, `dim HP₃ = 31`, und die Kerne sind `P₁R + KQ` und `P₂R + P₁Q`. Die Zählungen gehen auf (`37 − 34 = 6 − 3`; `24 − 20 = 3 + 1`; `40 − 31 = 6 + 3`). `R = (X, Y, Z, 0)` und `Q₄ ∝ EE′` stehen in `chatgpt-c12-restfaelle.md` §2, Rang 3. `U_F` ohne linearen Annullator steht dort in §0.

**Hergeleitet.** Beide Schlüsse von Opus (A1 §1.2) habe ich von Hand nachvollzogen.
- *Nr. 8.* `D P₁ g ⊆ HP₃` wegen `Dg = U_F`, und der Kern von `x ↦ x g mod HP₃` hat Dimension drei. Also ist er `D P₁`. Aus `q g₀ = 0` folgt `q = X₀ ℓ`, dann `ℓ U_F = 0` und `ℓ = 0`.
- *Nr. 7.* Aus `E J = Q_F + ℓ′R + cQ` gibt die vierte Komponente `J₄ = cE′`. Bei `c = 0` wäre `E J_i = R_i(R_i + ℓ′)` für `R_i = X, Y, Z`, also `ℓ′ ≡ X ≡ Y ≡ Z` modulo `E = X + Y`. Das ist falsch für `Z`. Aus `qJ = BR + LQ` gibt die vierte Komponente `c q = L E`, also `E | q`, und der Rest geht wie bei Nr. 8.

Der Schluss ist kurz und vollständig. Er hängt allein an den übernommenen Budgets. Deren eigene Herleitung habe ich auftragsgemäß nicht geprüft.

### U5. Zerlegung I/II/III und die Zweige von II — trägt mit Präzisierung

**Hergeleitet.** Die 13 binären Formen (`T_{j,i}`, `j₀`, `t₀`, `t₁`, `t₂`) liegen in einem Raum der Dimension höchstens elf. Jede Relation `α·T₅ = s·T + c_g j₀` übersetzt sich in `α(a) h₄′ + Σ s_j(a) h_j = γ j₀` mit `γ = c_g + ζ α·Q₁`. Die drei Unterfälle sind vollständig und disjunkt. In II ist `r₄ = (a₀, a₁, 1)`, das sind vier Formen, eine davon `E′`.

**Präzisierung 1 (Wahl von `E′`).** Bericht 2 §0 führt die Wahl `E′ = Y₁ + Y₂` auf die Symmetrie `M` zurück. `M` lässt aber beide Geraden durch `Q₂` fest. Die Wahl ist trotzdem zulässig: Die Koordinate `Y₂` ist durch `P₀` und `Q₁` nur bis auf `Y₀` bestimmt, und `Y₂ ↦ Y₂ + Y₀` tauscht die beiden Geraden. Dabei bleiben `E`, `ℒ`, `e₂ = Q₁` und `T₄` fest. Auf `M` stützt sich danach kein tragender Schritt mehr.

**Präzisierung 2 (Normalformen ohne Bahnaufzählung).** Die Zweige von II lassen sich von Hand trennen. An den drei vollen Punkten von `E′ = 0` gilt `L′(P) ∈ K R′(P)`, das heißt: `p(P) = 0`, falls `r₄(P) = 1`; und `s(P) ∈ F₂ p(P)`, falls `r₄(P) = 0` und `p(P) ≠ 0`.
- *`r₄ ≠ E′`.* Zwei Punkte der Geraden haben `r₄ = 1`. Also verschwindet `p` auf der Geraden, `p = bE′`, und nach binärem Wechsel in `H₀` ist `p = (E′, 0, 0)`. Eine Normalform für `s` wird nicht gebraucht (U6, U7).
- *`r₄ = E′`, `rk(p|_{E′}) = 1`.* `p` verschwindet an einem Punkt und nimmt an den beiden anderen denselben Wert `u` an. Dort ist `R′(P) = ((c_P + ζ) u, 0)`. `R′` hat auf der Geraden Rang höchstens eins. Das widerspricht `rk R = 3`. Helium nennt diesen Zweig „vertauschte Fälle“ und verwirft ihn über die Rahmenzählung; Opus' Aufzählung findet ihn nicht. Beides passt dazu.
- *`r₄ = E′`, `rk(p|_{E′}) = 2`.* Linearität auf drei Punkten gibt `s = c p + E′ w` mit `c ∈ F₂` und binärem `w`.

Damit hängt die Abdeckung von II nicht mehr an `iia_normalformen.py`. Dessen Bahnen (je eine für die drei `r₄ ≠ E′`, drei für `r₄ = E′`) stimmen mit der Handrechnung überein.

### U6. Projektionstest für IIa-1 und IIa-2 — trägt mit Präzisierung

**Hergeleitet (der Test).** Kontrahiert man den Tensor mit einer Außenform `L` und einer Rechtsform `r`, so bleibt `I₂ ⊗ Z` mit `Z ≠ 0`. Also enthält der `F₂`-Spann der Matrizen `L(A_t) ⊗ r(Q_t)` eine invertierbare. Für `r = j₀` und `L ∈ ⟨Y₀, Y₁⟩` tragen bei: das Atom bei `P₀` mit `x ⊗ s` (Normierung `m = s`), die Trägerstellen und Stellen vom Typ 0. Die Stellen bei `Q₁` fallen wegen `L(Q₁) = 0` weg, die guten Paare bei `P₀` wegen `j₀ = 0`.

**Hergeleitet (zwei Teilschritte von Hand).**
- *Keine Stellen vom Typ 0.* Außerhalb des Trägers ist `F_* = 0`, also `d = det(r₄(A), g) = 0`. Bei Typ 0 ist `h₁ = 1`, `g = E′(A)`, und `d = (r₄ × E′)·N`. Aus `Y₀(A) = 0` folgt `N = (1, 0, 0)`. Für `r₄ = Y₂` ist `r₄ × E′ = (1, 0, 0)`, für `r₄ = Y₀ + Y₂` ist es `(1, 1, 1)`. In beiden Fällen ist `d = 1`. Für `r₄ = Y₀+Y₁+Y₂` ist `r₄ × E′ = (0, 1, 1)` und `d = 0`; dort gibt es Typ 0, wie Opus und Dot zählen.
- *Farbe 1 bei `κ = 1 + ζ`.* Aus `κL = (1+ζ)(c + ζd)` und `d = L_s` folgt `L ∈ {0, s+t}`. `L = 0` scheidet aus, weil `S_*² + ζ³ = ζ + ζ²` keine Lösung hat. Mit `E′(A) = t` und `r₄(A) = s + t` ist der Rahmen eindeutig: `111|001` in IIa-1 mit `(Y₀+Y₁)(A) = 0`, `100|001` in IIa-2 mit `Y₁(A) = 0`.

Dann liegt jeder Beitrag in `{x ⊗ s}`, und dieser Raum enthält keine invertierbare Matrix.

**Nachgerechnet (eigener Prüfer [`nr7_lokal.py`](gegenlesung-c12-nr2-nr7/nr7_lokal.py)).** Dass `κ = 1 + ζ` der einzige gemeinsame Wert ist, folgt nicht aus der Formel allein; es braucht die `T₅`-Identität an den 42 Rahmen. Mein Prüfer zählt alle 136 lokalen Tripel (Rahmen, `g`, `T₅(Q)`) mit dieser Identität auf, rechnet `F_*` direkt als `Σ R′_j(A^[2]) h_j` und hält `κ` als gekürzten Bruch. Er läuft mit `p = (E′, 0, 0)` über **alle 512 Tripel `s`**, nicht nur über einen Bahnvertreter.

| `r₄` | kein gemeinsames `κ` | fällt am Projektionstest | besteht | Farbe-1-Rahmen |
|---|---:|---:|---:|---|
| `Y₂` | 64 | 448 (alle an `L = Y₀+Y₁`) | 0 | nur `111\|001` |
| `Y₀+Y₂` | 64 | 448 (alle an `L = Y₁`) | 0 | nur `100\|001` |

Einziger gemeinsamer Wert ist `1 + ζ`, Typ 0 kommt nicht vor.

**Präzisierung.** Opus stuft den Schluss als vermutet ein und stützt ihn auf die Normalform `s = (0, Y₀, Y₁)`. Die Normalform von `s` ist nach dieser Rechnung entbehrlich. Der Schluss hängt an: der `T₅`-Identität mit `m = s` (also an A1, U4), an `h_{j,t} ∈ F₂` auf `Ω`, an `p = (E′, 0, 0)` (U5) und am Träger von `j₀` auf `Y`.

### U7. Dots Relation (3) für IIa-3 — trägt mit Präzisierung

**Hergeleitet.** Ich habe (1), (2) und (3) nachgerechnet.
- `F_* = S_*² + ζg² + L²H₄` und `L H₄ = S_* + ζ g` stimmen; die zweite Gleichung ist `R′(a)·h = 0` mit `r₄(Q₁) = 1`. Daraus `L F_* = L S_*(L + S_*) + ζ L g(L + g) = ζ(1+ζ)(c + ζ d)`.
- In IIa-3 ist `r₄ = E + E′` und `g = E′(A) h₁`. Auf dem Träger sind `E(A)` und `g` die Formen `s` und `t` in einer der beiden Reihenfolgen. Also ist `L = s + t` in beiden Farben und `d = 1`. Es folgt `κ = c + ζ`, also ist `c = c_*` auf dem Träger konstant. Außerhalb des Trägers ist `c = d = 0`. Damit gilt `det(L, S_* + c_* g) = 0` auf ganz `Ω`.
- Die Kreuzprodukte: `r₄ × E′ = (0,1,1)`, `r₄ × Y₁ = (1,0,1)`, `r₄ × Y₂ = (1,1,0)`. Das gibt genau (3).
- Die Zeilen von `Z₄` sind `N ⊗ (h₁, h₂, h₃, H₄)`; die Faktoren `λ` kürzen sich. (3) ist eine Relation mit konstanten binären Koeffizienten zwischen Spalten von `Z₄`.

**Übernommen.** Die Unabhängigkeit der zwölf Normalenspalten steht in `chatgpt-c12-restfaelle.md` §0. **Hergeleitet** als Gegenprobe: Eine Relation `n · M(h) = 0` macht `a × M(h)` zu einem Element von `T` mit `Θ = 0`, also zu null in `J³`. Bei `k_H = 11` hieße das `X × M_j = R_j(X) c` für alle `j`. Links steht eine Abbildung vom Rang zwei, rechts vom Rang höchstens eins. Also `M = 0`.

**Präzisierung.** Die Normalform `s = (0, Y₁, Y₂)` wird nicht gebraucht. Für beliebiges `s` lautet die Relation `Σ_j h_j (r₄ × (s_j + c_* δ_{j1} E′))·N = 0`. Sie ist nur dann trivial, wenn alle `s_j + c_* δ_{j1} E′` in `{0, r₄}` liegen. Dann liegen alle Komponenten von `R′` in `⟨E′, r₄⟩`, und `R′` hat Rang höchstens zwei. Der Widerspruch gilt also für jedes `s` und hängt nicht an der Bahnaufzählung.

**Nachgerechnet.** Mein Prüfer bestätigt für alle 512 Tripel `s`, dass `det(L, S_* + c_* g)` auf jeder zulässigen Stelle verschwindet. Für die Normalform zählt er 4, 8, 4 und 96 Stellen (Farbe 1, Farbe 2, Typ 0, `g = 0`), `κ = 1 + ζ`, und Rang 11 der projizierten Normalenmatrix. Das sind Dots Zahlen.

### U8. Frobeniusfaktor für die dritte IIb-Bahn — trägt

**Hergeleitet.** Aus `p|_{E′} = 0` folgt `p = (E′, 0, 0)` nach binärem Wechsel. Auf dem Träger ist `g = E′(A) = L`, also `d = 0`, und (2) gibt `κ g = (1+ζ) c` mit `c = 1`. In Farbe 1 ist `g = ζ`, in Farbe 2 ist `g = 1`. Die beiden Werte von `κ` sind verschieden. Der Schluss braucht weder die `T₅`-Identität noch eine Normalform für `s`. Er benutzt nur (2), `E(A) g = st` und dass beide Farben vorkommen.

**Nachgerechnet.** Über alle 512 Tripel `s`: Keines hat ein gemeinsames `κ`. 504 erlauben lokal Farbe 2, keines Farbe 1. Das sind Dots Zahlen.

### U9. Opus' Ausschluss von IIb im Rang zwei — trägt mit Präzisierung

**Hergeleitet.** Mit `s = c p + E′ w` wird die Relation zu `(c + ζ) j₀ = E′(a)(h₄′ + Σ w_j h_j)`. Also ist `k₀ = T_{5,0} + Σ w_j T_{j,0}` eine binäre Rechtsform mit `E′(a) k₀(q) = (c + ζ) E(a) j₀(q)`. Auf `Y` verschwindet die rechte Seite, also trägt `Y` nichts zur Projektion auf `(E′, k₀)` bei. Auf dem Träger gilt als Polynomgleichung `E′(A) k₀(Q) = t (c s + t)`.
- *`c = 0`.* Das Produkt ist `t²`. Jeder Beitrag ist `t ⊗ t`. Der Projektionstest fällt ohne weitere Rechnung.
- *`c = 1`.* Das Produkt ist `t(s+t)`. Gebraucht werden Trägerstellen mit `E′(A) = t` und solche mit `E′(A) = s + t`. Aus `S_* = g + L ω` folgt `c_t = d_t`, und (2) gibt `κ L = (1+ζ)²`. Für `L = t` ist `κ = (1+ζ)²/ζ`, für `L = s + t` ist `κ = 1 + ζ`. Beide Typen können nicht dasselbe `κ` haben.

**Präzisierung.** Opus' Text (A4) liest sich, als hänge der Ausschluss am Lauf `./check_ii_exact proj` mit null Blättern, also am `W₀`-Lift mit den ungeklärten Filtern. Das ist nicht nötig: Der Ausschluss ist lokal und von Hand führbar, ohne Lift und ohne `T₅`-Aufzählung. Den Fall `c = 0` behandelt Opus nur in einem Halbsatz (B2); er fällt wie oben.

**Nachgerechnet.** Mein Prüfer findet für `c = 0` kein gemeinsames `κ` und nur `E′(A) = t`. Für `c = 1` findet er `κ = 1 + ζ` und auf dem Träger nur `E′(A) = s + t`, für Opus' Vertreter und für Heliums Normalform.

### U10. Opus' Ausschluss von III — trägt mit Präzisierung

**Hergeleitet (Reduktion).** Heliums Reduktion (Bericht 2 §2.1) habe ich nachgerechnet: zwei Relationen mit `(α·Q₁, c_g) = (1, 0)` und `(0, 1)`; `R′ = (s + ζs′, α + ζβ)`; `r_E ∈ {0, 1}` entfällt; bei `r_E = 2` ist `R′ = ((c_λ + ζ)s′, (c_λ + ζ)β + E′)` mit `E′·T₅ = c_λ j₀` und `β·T₅ = s′·T + j₀`.

**Hergeleitet (Ausschluss).** Hier ist `k₀ = T_{5,0}` binär mit `E′(a) k₀(q) = (c_λ + ζ) E(a) j₀(q)`, also `E′(A) k₀(Q) = t(c_λ s + t)` auf dem Träger.
- *`c_λ = 0`.* Das Produkt ist `t²`, der Projektionstest auf `(E′, k₀)` fällt.
- *`c_λ = 1`.* Mit `L = E′(A)`, `B = β(A)`, `u = 1 + ζ` gelten `L H₄ = u g` und `B H₄ = S′ + g`. Daraus `u B g = L(S′ + g)` und `F_* = u [S′² + BS′ + Bg + Lg]`. Für `L = t` bleiben `κ ∈ {(1+ζ)²/ζ, (1+ζ)²}`, für `L = s + t` bleiben `κ ∈ {1+ζ, ζ(1+ζ)}`. Die Mengen sind disjunkt. Der Projektionstest verlangt aber beide Typen.

Damit fällt III für jedes `β` und jedes `s′`.

**Präzisierung.** Opus begründet `c_λ = 0` und `(c_λ, β) = (1, Y₀)` mit dem κ-Test aus der Aufzählung und nur den Rest mit der Projektion; er nennt beides vermutet. Die Handrechnung oben braucht die Aufzählung nicht, auch nicht `rk s′ = 3` und die Normalform von `s′`. Sie setzt A1 voraus, weil `h₄′ = T₅ + ζT₄` daran hängt.

**Nachgerechnet.** Mein Prüfer setzt `S′ = σ(A)` mit beliebigem Kovektor `σ`, also eine Obermenge jeder Normalform. Er findet genau die Werte der Handrechnung: bei `c_λ = 0` nur `(E′(A), k₀(Q)) = (t, t)` und kein gemeinsames `κ`; bei `c_λ = 1` für `E′(A) = t` nur `κ = (1+ζ)²`, für `E′(A) = s+t` nur `κ ∈ {1+ζ, ζ+ζ²}`. Ein gemeinsames `κ = 1 + ζ` gibt es nur für `β ∈ {Y₁, Y₀+Y₁}`, und dann nur mit `E′(A) = s + t`. Das deckt sich mit Opus' Gegenprüfer Teil C.

### U11. Nr. 8 und Unterfall I — trägt

Heliums Kette (Bericht 1 §1.2–§1.3) hat Opus Schritt für Schritt gelesen. **Hergeleitet** habe ich daraus die Teile, die meine Rechnungen benutzen: `a × T(q) = φ(T) V₀` für `T ∈ 𝒟_rel`, die Auswertung am Atom (`x₀ ≡ 0`, `φ(T₅) = x₂/m`), `m ∈ {s, t}`, die Polynomidentität `s (A × T₅(Q)) = t V₀` und ihre Gleichwertigkeit mit `T₅(q) + ζ e₂ j₀(q) ∥ a`. **Nachgerechnet:** Mein Prüfer lässt `g` frei und `S_* = σ(A)` beliebig. Für `r₄ ∈ {Y₀, Y₁, Y₀+Y₁}` hat Farbe 1 nur `κ = 1 + ζ`, und Farbe 2 hat keine einzige zulässige Trägerstelle. Ein gemeinsames `κ` gibt es nicht. Das bestätigt den Endausschluss auf einem dritten Weg neben `verify_nr8.py` und Opus' Gegenprüfer Teil A.

### U12. Programme — trägt mit Präzisierung

| Programm | prüft, was der Text sagt | Nachlauf | unabhängiger Gegenprüfer |
|---|---|---|---|
| `chatgpt-c12-nr2-grad2/local.py`, `verify.py` | ja, selbst gelesen | zeichengleich | `nr2_grad.py` |
| `chatgpt-c12-gemeinsamer-lift/projection.cpp`, `lift.cpp` | nicht selbst gelesen (Helium L2, L3) | zeichengleich, ganzer Lauf | keiner |
| `chatgpt-c12-atomreste/trio.cpp`, `tl_fast.cpp` | nicht selbst gelesen (Helium A2a, A2b) | `trio` zeichengleich; `tl_fast` als ein Lauf über alle 126 Seeds: kein voller Rang, höchstens 19 Kandidaten und Ausgaberang 10, wie berichtet | keiner |
| `antigravity-c12-nr7-nr8/verify_nr8.py`, `verify_nr7_r3.py` | nicht selbst gelesen (Opus: ja, mit Befund A2 zur Beschriftung) | zeichengleich | Opus Teil A, `nr7_lokal.py` |
| `antigravity-c12-nr7-unterfaelle/verify_reductions.py` | trägt keinen Fall mehr | zeichengleich | entbehrlich |
| `opus-gegenlesung-c12-nr7-nr8/gegenpruefer.py` | nicht zeilenweise gelesen; alle Ergebnisse der Teile A bis C mit `nr7_lokal.py` wiedergefunden | zeichengleich | `nr7_lokal.py` |
| `opus-c12-nr7-a1/` (sieben Programme) | wie vorige Zeile; `a1_formal.py` deckt sich mit der Handrechnung in U4 | alle zeichengleich | `nr7_lokal.py`; `iia_normalformen.py` durch U5 entbehrlich |
| `chatgpt-c12-nr7-iia3/pruefer.py` | ja, selbst gelesen (`rows`, `iia`, `iib`) | zeichengleich | `nr7_lokal.py` |

Die `W₀`-Lift-Programme (`check_ii*.cpp`, `check_iii.cpp`) habe ich nicht nachlaufen lassen; sie tragen keinen Fall.

**Verbleibende Ein-Programm-Stellen.** Grad eins in Nr. 2 ruht für das Einzelatom auf `projection.cpp` und `lift.cpp`, für das Dreieratom auf `trio.cpp` und `tl_fast.cpp`. Helium hat beide Texte gelesen und die Programme nachlaufen lassen (`antigravity-gegenlesung-c12-lift-atome.md`, L1–L3, A2a, A2b), den Dreier-Lift dort nur für einen Seed. Eine unabhängige Nachimplementierung gibt es nicht, auch nicht von mir. Meine Kontrolle in U3 zeigt, dass der lokale Filter aus Grad zwei den Grad eins nicht ersetzt.

**Kleinere Befunde.**
- Bericht Grad zwei §2 nennt die drei Einzeltests `g₁, v_*, g₁ + v_*`. Beide Programme rechnen genau diese Masken (`1, 4, 5`) und beim Dreier alle sieben. `verify.py` importiert `gen` und `spans` aus `local.py` nur für den Abgleich; sein eigener Rang läuft über `F₁₆`.
- Die Blattzahlen je Seed in meinem Lauf von `tl_fast` weichen von den abgelegten `shards/` ab (Seed 5: 629 statt 1293). Helium hat das unter A2b beschrieben: Die Shards stammen sehr wahrscheinlich aus `tl.cpp`. Die Endwerte stimmen überein.
- Dots Prüfer zu IIa-3 druckt `κ` als Paar `(3, 1)`. Das ist Zähler und Nenner als Bitmaske, also `1 + z`.
- In Heliums Bericht 1 bleibt Opus' Befund A2 bestehen (falsche Beschriftung der Farbe-2-Rahmen). Für die Abdeckung ist er ohne Folgen, weil kein Fall mehr an dieser Zählung hängt.

### Wovon das Urteil abhängt

Alle Ausschlüsse stehen unter den Rahmeneingängen, die ich nur an den Fundstellen nachgeschlagen habe:
- für Nr. 2: die Kerne `⟨Q⟩` und `P₁Q` und `Q` ohne Linearfaktor (E₁₁-Hebel §5), die Atomzerlegung, `𝒟_rel`, `H₀` und das Büschel (Restfälle §1), `u(T), w(T) ∈ S³` (E₁₁-Hebel §1);
- für Nr. 7 und Nr. 8: die formalen Budgets (E₁₁-Hebel §3), `R = (X, Y, Z, 0)`, zwei Ausnahmen, `Q₄ ∝ EE′`, `Q = cQ_F + EL + B′R`, `j₀` binär auf zwei Punkten (Restfälle §2), `Dg = U_F`, `f = D′g`, `g` binär (Restfälle §3), die Unabhängigkeit der Normalenspalten und `U_F` ohne Annullator (Restfälle §0), `Θ` injektiv (Opus Moonshot §1).

Die Stellen sagen, was die Berichte ihnen zuschreiben. Eine Abweichung habe ich nicht gefunden.

## Teil 2: Was sich ergibt (vermutet)

1. **Ein Lemma statt dreier Unterfälle (vermutet).** In II mit `r₄ = E′` und in III entsteht der Widerspruch jedes Mal gleich: Die Relation liefert eine binäre Rechtsform `k₀` mit `E′ k₀ ∝ U_F`. Die Projektion auf `(E′, k₀)` verlangt zwei Faktorreihenfolgen, und der Frobeniusfaktor `κ` unterscheidet sie. Das braucht keine Rahmenaufzählung. Nächste Frage: Lässt sich auch IIa-1 und IIa-2 so fassen, etwa über `k₀ = T_{1,0}` zusammen mit der dritten Komponente der `T₅`-Identität? Dann wäre Nr. 7 Rang 3 ganz ohne Programm lesbar und ein kleiner Lean-Gegenstand: endlich viele Identitäten in `F₂[ζ]` über binären Linearformen.
2. **Grad eins in Nr. 2 ohne Lift (vermutet).** Dort sind `G`, `D`, `E` konstant und binär. Mein Kontrolllauf lässt 60 von 64 Paaren `(D₀, E₀)` durch, davon nur 6 mit `E₀ = 0`. Dots Projektion landet bei `W ≡ 0` auf `Ω`. Nächste Frage: Fallen die 54 Paare mit `E₀ ≠ 0` schon an einer konstanten Spaltenrelation in `Z₄` nach dem Muster von Dots (3), oder am Budget der binären H-Kanäle aus Nr. 1? Das ersetzte den ersten Teil von `projection.cpp` durch eine Handrechnung und ließe für die unabhängige Nachimplementierung nur den eigentlichen Lift übrig.
3. **Die Eingänge sind jetzt der dünnste Teil (vermutet).** Nach dieser Lesung hängt Nr. 7 und Nr. 8 an wenigen Sätzen: den formalen Budgets in E₁₁-Hebel §3 und der Rang-3-Normalform in Restfälle §2 (genau zwei Ausnahmen, `Q₄ ∝ EE′`, `Q = cQ_F + EL + B′R`). Beide sind bisher nur als Fundstellen nachgeschlagen, auch von Opus. Eine Gegenlesung dieser beiden Absätze wäre der nächste sinnvolle Auftrag, zusammen mit einer unabhängigen Nachimplementierung der beiden Grad-eins-Lifts.

## Nachrechnung

`bash gegenlesung-c12-nr2-nr7/run.sh` (Python 3, Standardbibliothek) lässt beide Gegenprüfer laufen und vergleicht mit `nr2_grad.txt` und `nr7_lokal.txt`. Laufzeit wenige Sekunden.

Rechenblöcke:
1. `nr2_grad.py` und Nachlauf von `chatgpt-c12-nr2-grad2/run.sh`;
2. `nr7_lokal.py`;
3. zweiter Lauf beider Gegenprüfer nach Kürzung der Ausgabe, dazu Nachlauf der Programme von Opus, Dot und Helium zu Nr. 7 und Nr. 8;
4. Nachlauf von `chatgpt-c12-gemeinsamer-lift/run.sh`;
5. Nachlauf von `trio` und `tl_fast` aus `chatgpt-c12-atomreste/`.
