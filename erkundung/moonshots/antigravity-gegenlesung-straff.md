Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung der straffen Seite des Sechzehner-Satzes

**Auftragsnummer:** `antigravity-gegenlesung-straff` (`erkundung/moonshots/auftrag-antigravity-gegenlesung-straff.md`).
**Lesestand:** `main` bei `4986332`.
**Positivliste (ausschließlich diese fünf Berichte und ihre Programmordner):**
1. `erkundung/moonshots/claude/fable-sechzehner-satz.md` (Aussagen A–E, Satz G, §§2–6)
2. `erkundung/moonshots/claude/opus-sechzehner-keimpaare.md` (Satz G bis m = 15)
3. `erkundung/moonshots/claude/opus-sechzehner-schlupf.md` (S1–S4, P1–P5)
4. `erkundung/moonshots/claude/opus-sechzehner-defekt.md` (drei Profile mit b = 1, Lemma B)
5. `erkundung/moonshots/claude/opus-sechzehner-theta-karte.md` (nur T1–T3)

Alle fünf Berichte haben keinen Status; die folgenden Einschätzungen sind eine Gegenlesung außerhalb der Stufen. Externe Dateien außerhalb der Positivliste wurden nicht gelesen; übernommene Eingänge (z. B. Wörterbuch, Satz 1′, Lemma F, Lemma H, Lemma P, (L), (14), (15), (H5), Satz I, Q0, Filterliste) sind hier als vorausgesetzte Eingänge behandelt.

---

## Teil 1: Urteil

### Übersicht der Urteile

| Aussage | Quelle | Urteil | Kernbegründung / Einschränkung |
|---|---|---|---|
| **S1** | `opus-sechzehner-schlupf.md` §2 | **trägt** | `\|Ω\| + Σ \|Y_c\| = r` (bei unabhängigen Produkten gilt `A_t ≠ 0`, also genau ein Kanal null bei linkem Rang 1), Zählidentität und `im(ev_v) ⊆ V₀ ⊗ K` geben exakt `θ = (σ₁ + σ₂ − σ₃)/2`, `\|Ω\| = m + k + θ + σ₃`, `σ₂ = θ + g − e₀ ≤ θ + g` und Spanninvarianz von `σ₂, θ, g, σ₁ − σ₃`. |
| **S2** | `opus-sechzehner-schlupf.md` §2 | **trägt** | Aus `g = 0` folgt `σ₂ ≤ θ`, also `σ₁ = 2θ − σ₂ + σ₃ ≥ θ + σ₃ ≥ 0` (da `σ₃ ≥ 0` nach (W2)). Aus `σ₁ = 0` folgt `θ = σ₃ = 0` und wegen `0 ≤ σ₂ ≤ θ` auch `σ₂ = 0`. |
| **S3** | `opus-sechzehner-schlupf.md` §3 | **trägt** | Für `θ = g = 0` gilt `σ₂ = 0`, `V₀ = D₁ ⊕ D₂ ⊕ D₃` und `V = D₁ × D₂ × D₃`. Die Paarprodukte erzeugen `V` und über ihre Differenzen `p₁ + p₂ = τ_{P⊗y}` ganz `{τ_N : N ∈ V₀}` (für alle drei Farben mit `J = [[0,1],[1,0]]` nachgerechnet). Die `codim V₀` Ω-Stellen ergänzen wegen `ℓ₁(p)ρ₂(p)ᵀ ∈ D_c ⊆ V₀` zu einer Basis von `E / V₀`. Länge `2 dim V + (3m − dim V) = dim V + 3m = r` und Gültigkeit bleiben erhalten (Details s. u.). Voraussetzung sind unabhängige Produkte (`dim R = r`). |
| **S4** | `opus-sechzehner-schlupf.md` §4 | **trägt** | Aus den übernommenen Eingängen `m − 8k = h* + 2g + 3(d + e)` (`h* ≥ 0`) und `2g ≤ d + e` folgt für `k = 1` und `g ≥ 1` unmittelbar `m ≥ 16`. Für `m ≤ 15` ist also `g = 0`; `θ = 0` liefert mit S3 eine straffe Basis, `θ ≥ 1` erzwingt mit S2 und S1 in jeder Basis `σ₁ ≥ θ ≥ 1` und `\|Ω\| ≥ m + 2`. Setzt wie S1–S3 unabhängige Produkte (`dim R = r = 5m − 1`) voraus. |
| **P1** | `opus-sechzehner-schlupf.md` §5 | **trägt** | Alle 417 199 Unterräume `K ⊆ F₂⁸` werden in reduzierter Zeilenstufenform durchlaufen; wegen reduzierter Form ist `reduce(g, K)` aus `gf2.py` hier tatsächlich linear und exakt. Die Bedingungen `x₀^a, x₀^b, x₀^{a+b} ≠ 0` und injektive Linearteile schließen `Lin` (Lemma S, `j = 3`) und abhängige Paare korrekt aus; `G′_P ∩ G′_Q = 0` folgt aus S2 (`j = 1`). Kleiner redaktioneller Hinweis: `defekt.py` Zeile 127 prüft im Rückgabewert nur `best[0] >= 3`, das ausgegebene und in `referenz.txt` festgehaltene Minimum ist aber korrekt `4`. |
| **P2** | `opus-sechzehner-schlupf.md` §5 | **trägt** | Monotonie von `r − w` ist exakt (`y ∉ Σ G_Q ⇒ P ⊗ y ∉ F₂³ ⊗ Σ G_Q`). Astras Zählung `m + 1 ≤ 3w_c − r_c` folgt direkt aus `E = V₀ + F₂³ ⊗ W_c`. Zusammen mit P1 und `Σ r_c ≤ 2m − 1` liefern die Aufrundungsschranken `r_c ≥ ⌈(m+1)/2⌉`, `⌈(m+7)/2⌉`, `⌈(m+13)/2⌉` für alle `m ≤ 16`: `e_c ≤ 1`, höchstens eine Defektfarbe, und für `m ∈ {10, 12}` gar kein Defekt. (Unter `(IH_m)` mit `m ≥ 6` sind `m − 1 < m` und `m − 3 < m` zulässig.) |
| **P3** | `opus-sechzehner-schlupf.md` §6 | **trägt** | `δ_c = m + 1 − r_c − e_c`, Singleton-Schranke `b ≥ 1 ⇒ b ≤ δ_c − 2` (zwei von `T ∈ Λ \ {0}` getroffene Blöcke streichen; nach (L) trifft `T` in jeder Farbe mindestens drei Punkte) und untere Schranke `b ≥ 2m + 1 − l − Σ r_c − e_tot` (mit `Σ r_c ≤ dim(V₀ ∩ F₂³ ⊗ X′) = 2m − 1 − 3l`) sind lückenlos. `tafel.py` prüft alle symmetrischen Dreiertupel mit `e ∈ {0, 1, 2}` und alle `l ≥ 0` und liefert für `10 ≤ m ≤ 15` genau die sieben genannten Profile (alle `l = 0`). |
| **P4** | `opus-sechzehner-schlupf.md` §7 | **trägt** | Alle fünf Punkte sind sauber nachvollzogen: (1) `dim Dep_all = 2\|Ω\| − m = m + 2 = Σ δ_c − b`, Kern von `⊕ ker φ_c → Dep_all` ist `{(u, u, u) : u ∈ Λ} ≅ Λ`, also Surjektivität auf `K_Σ` und auf `Dep_all`; (2) `δ_c = 3` und (L) erzwingen genau drei T-Punkte mit `dim K_{P,c} = 1`; (3) ein Defekt in `T` wäre ein globaler Defekt auf ≤ 3 Punkten, gegen Lemma H/P (≥ 6 Punkte), daher ist `T` in sich punktdirekt, und `(S)` greift (wegen globaler Produktgestalt `V = ∏ D_c` und `e^T = 0`); (4) `Σ_P (x(P) + x₀) = x₀ ≠ 0`, also `d ∉ K_Σ` und `b_Ω = b = 1`; (5) `Σ_{v·P=1} w_P = 0` liefert `S_v` mit Rang-2-Tensor `u₁ ⊗ x(u₂) + u₂ ⊗ x(u₁) ≠ 0`. |
| **P5** | `opus-sechzehner-schlupf.md` Tafel | **trägt** | Folgt unmittelbar aus P3 (für `m ≤ 13` mit Defekt nur `(10,8,1)(8,8)(7,7)` bei `m = 13`, `b = 1`) und Fables Satz G (für `m ≤ 13`, straff, punktdirekt). |
| **Satz G (bis m = 15)** | `fable-sechzehner-satz.md` §§4–6 & `opus-sechzehner-keimpaare.md` | **trägt** | Griesmer (`9 + 5 + 3 = 17 > 16`) erzwingt `b = 2, l = 0`, und `\|Ω\| ≤ 16 < 9 + 9` erzwingt Minimalität aller drei Relationen `T₁, T₂, T₃` sowie `M₁ + M₂ + M₃ = 2M ≤ 32`. Verschmelzen gleicher `(Rahmen, Muster)`-Paare erhält Gruppenrang und `(T2)`. Die Ordnung `\|F₁\| ≤ 10, \|F₂\| ≤ 11, \|F₃\| ≤ 14` und alle fünf Mustermengen `{C}, {A,B}, {A,C}, {B,C}, {A,B,C}` sind vollständig. Der universelle Test bildet über `id ⊗ π` korrekt auf `E` ab. `typen.py`, `paare.py`, `abgleich_fable.py` und die unabhängige C-Gegenrechnung (`gegen.c E` ohne Ordnung, `gegen.c relaxed` ohne `\|T*\| ≥ γ − 1`) sind vollständig und stimmig. Fables Satz F wird dadurch für `m ≤ 15` gar nicht mehr benötigt. |
| **Lemma B** | `opus-sechzehner-defekt.md` §§4–5 | **trägt** | `dim Dep = (m − 2) − (m − 5) = 3`, Injektivität von `v ↦ ((v·P)w_P)_P` (wegen ≥ 6 Punkten mit `w_P ≠ 0`), Zerlegung `W_c = W_w ⊕ ⊕ G′_P`, Projektion auf `A = ⊕ (F₂³/P) ⊗ G′_P` für (B4), Dimension `dim B = 4`, Linearität von `ε_P(v) = η_P·v`, Normierung (`b_t = 0` an erster T-Stelle je T-Punkt, `η = 0` am ersten T-Punkt), (B1)–(B3), Reduktion auf `S₁`, `\|T\| ≤ m − 2` und `GL₃(F₂) × S₃`-Invarianz der T-Listen sind lückenlos. Auch das Pruning in `bsuche.c` und `braum.py` (`n_bad(i) <= left`, `WNEED - NWPT <= S - NCH`, Mehrfachkopien in `S₁`, `MAXBOX = 24`) ist korrekt. Kleine Präzisierung: in §5.1 ist wegen `dim B = 4` tatsächlich `B′ = B` (nicht bloß Teilraum). |

#### Ergänzende Sicht auf die weiteren Aussagen der Positivliste
- **`fable-sechzehner-satz.md` (A–E):** **C** (`h* ≥ b_Ω ≥ 2k + 2l − e_tot`, `Z = Zᵀ ⇒ Σ x_t y_t N_t = 0`), **D** (Preisbilanz `ρ(Λ) ≤ m + 2k + l`, `(S)` für verschmolzene Stellen) und **E** (Siebener ausgeschlossen durch `m − 6 ≤ 9`, Keim einziges Zehn-Gruppen-Atom, `|T*| ≥ γ − 1`) sind rechnerisch nachvollzogen und tragen unter ihren genannten Eingängen. **B** (Flaggenlemma) läuft in `flaggen.py` mit Code 0; **A** konnte wegen fehlendem `numpy` in `zweiter_rahmen.py` hier nicht nachgerechnet werden (für die Kette ab S4 wird A nicht benötigt).
- **`opus-sechzehner-theta-karte.md` (T1–T3):** **T1** (`θ + σ₃ = g + u + d_Ω + q ≤ 4(g + d)`), **T2** (`(0,0,0)` unmöglich bei `g = 0, θ ≥ 1`; `θ ≤ u + d_Ω + q`; bei Summe 1 gilt `θ = 1, σ₃ = 0` und farbweise `|Y_c| = dim V − dim D_c`) und **T3** (Klassen `θ ≥ 1` bei `m = 13, 14, 15`: `13.3`, `14.3 ∪ {14.7, 14.8}`, `15.3 ∪ {15.9, 15.10}`) tragen unter den ausgewiesenen externen Eingängen `(14)`, `(15)`, `d_Ω ≤ d`, `q ≤ g + d`, `(H5)`, Satz I, Q0 und der Filterliste aus `chatgpt-f2-architektur.md`. `rahmen.py` und `karte.py` liefen mit Code 0; wie der Bericht selbst anmerkt, ist `q > 0` im Testmaterial von `rahmen.py` nicht vorgekommen.

---

### Prüfung der vier Leitfragen

1. **Zusammenhang der Kette `S4 → straffe Basis → (punktdirekt: Satz G; Defekt: P2/P3 → sieben Profile)`:**
   - Die Kette hängt für `k = 1`, `m ≤ 15` (mit linear unabhängigen Produkten `dim R = 5m − 1`) lückenlos zusammen.
   - `S4` erzwingt `g = 0` und spaltet exakt in `θ = 0` (über `S3` straffe Basis desselben Spanns und derselben Länge) und `θ ≥ 1` (in jeder Basis `σ₁ ≥ θ ≥ 1`, `|Ω| ≥ m + 2`; nach `T3` genau die dort benannten Zweige).
   - Im straffen Zweig spaltet `e_tot` exakt in `e_tot = 0` (für `m ≤ 9` durch die Eingänge, für `10 ≤ m ≤ 15` durch Satz G in `opus-sechzehner-keimpaare` ausgeschlossen) und `e_tot ≥ 1` (unter `(IH_m)` durch `P2`/`P3` auf genau sieben Profile reduziert: die drei `b = 1`-Profile schließt `opus-sechzehner-defekt` über Lemma B aus; die vier `b ≥ 2`-Profile bei `m = 15` liegen außerhalb dieser Gegenlesung).

2. **Zulässigkeit von `(IH_m)`, Verwendung von `R₂(m) = 5m` für `m ≥ 10`, Zirkelschluss:**
   - **Kein Zirkelschluss** innerhalb der hier geprüften fünf Berichte, sofern man in der kleinsten Breite `m₀` argumentiert, in der *überhaupt* gespart wird (`R₂(j) ≥ 5j` für alle `3 ≤ j < m₀`, dazu `R(⟨3,2,1⟩) = 6`, `R(⟨3,2,2⟩) = 11`).
   - Im Einzelnen: `P1`/`P2` wenden Lemma S nur bei `j = 1` und `j = 3` an, brauchen also `R₂(m − 1) ≥ 5(m − 1)` und `R₂(m − 3) ≥ 5(m − 3)` — beides strikt unterhalb von `m` (aber für `m = 11..15` durchaus Breiten `10..14`, also nicht ohne Induktionsrahmen übertragbar!).
   - `fable-sechzehner-satz.md` und `opus-sechzehner-keimpaare.md` verwenden `R₂(j) = 5j` nur für `3 ≤ j ≤ 9` sowie in `E` noch `R₂(j) ≥ 5j − 1` für `j ≤ 15` (B-040/B-043). Unter `(IH_m)` ist Letzteres entbehrlich (für `T` gilt `j′ ≥ 2`, also `m − j′ < m` und `κ ≤ 0`), und `gegen.c relaxed` zeigt, dass `Satz G` bis `m = 15` sogar ganz ohne `|T*| ≥ γ − 1` gilt.
   - `R₂(m) = 5m` für `m ≥ 10` wird in keinem der fünf Berichte als Eingang für dieselbe Breite `m` benutzt. (Für die in `T3` übernommenen externen Filter aus `chatgpt-f2-architektur.md` wurde das hier wegen der Positivliste nicht geprüft.)
   - **Wichtige Abgrenzung:** Ein Induktionsschritt „aus `(IH_m)` folgt `R₂(m) ≥ 5m`“ braucht zusätzlich den Ausschluss von `k ≥ 2` bei `m` (sowie `θ ≥ 1` und die vier `b ≥ 2`-Profile bei `m = 15`).

3. **Vollständigkeit der Profilliste aus P3:**
   - Ja, für straffe Verfahren mit `k = 1`, `e_tot ≥ 1` und `10 ≤ m ≤ 15` (unter `(IH_m)` und den Eingängen Lemma H, Lemma P, `(L)`) deckt `P3` alle möglichen Profile ab: `e_c = 2` wird von `tafel.py` mitgeprüft und durch `P2` verworfen, `l ≥ 0` wird vollständig durchlaufen, `e_tot = 1` erzwingt `b ≥ 2 + 2l − 1 ≥ 1`, und die Singleton-Schranke `b ≤ δ_c − 2` lässt genau die sieben Profile (alle `l = 0`) übrig. Die Breiten `m ≤ 9` sind bereits durch die Eingänge `R₂(j) = 5j` (`3 ≤ j ≤ 9`), `R(⟨3,2,1⟩) = 6` und `R(⟨3,2,2⟩) = 11` ausgeschlossen.

4. **Ausreichen von S3 (Basiswechsel):**
   - Ja, unter der Voraussetzung linear unabhängiger Produkte (`dim R = r`). Da für jedes gültige Verfahren `ker Π = {τ_N : N ∈ F₂^{3×m}} ⊆ R` gilt, legt der Spann `R = Π⁻¹(V)` die Gültigkeit fest: Jede andere Basis `F` von `R` aus `r` binären Rang-1-Tensoren liefert über die eindeutige Darstellung der `τ_{E_{ij}}` in `F` eindeutige binäre Ausgabematrizen `C′_s`, also ein gültiges binäres `⟨3,2,m⟩`-Verfahren derselben Länge `r` und desselben Produktspanns `R`. Weder Länge noch Gültigkeit ändern sich.

---

### Laufberichte der Programme

| Ordner / Skript | Ausführung | Rückgabecode | Ergebnis |
|---|---|---:|---|
| `opus-sechzehner-keimpaare/run.sh` | vollständig (`sh run.sh`) | **0** | `output equals referenz.txt`; alle 10 Gegenproben erkannt |
| `opus-sechzehner-schlupf/run.sh` | vollständig (`sh run.sh`) | **0** | `output equals referenz.txt` |
| `opus-sechzehner-theta-karte/run.sh` | vollständig (`sh run.sh`) | **0** | `output equals referenz.txt` |
| `fable-sechzehner-satz/run.sh` | vollständig (`sh run.sh`) | **1** | Abbruch in `zweiter_rahmen.py` (`ModuleNotFoundError: No module named 'numpy'`); die drei `numpy`-freien Skripte `atome.py`, `straff.py`, `flaggen.py` einzeln ausgeführt: Rückgabecode **0**, alle `all checks passed` |
| `opus-sechzehner-defekt/run.sh` | erster Lauf (`sh run.sh`) | **−1** | Abbruch nach ~592 s ohne Ausgabe (wohl 10-Minuten-Zeitlimit; `run.sh` dokumentiert selbst ~11 min Laufzeit, lief anfangs parallel zu den anderen drei Jobs) |
| `opus-sechzehner-defekt` (Einzelschritte von `run.sh`) | alle identischen Einzelschritte in vier parallelen Blöcken in `/tmp/defekt_check` ausgeführt (`tlisten.py 13/14/15`, `kontrolle.py`, `bsuche 13/14/15`, `braum.py 13`, `suche.py 13`, alle 6 Gegenproben) | **0** (jeder Block) | Zusammengefügte Ausgabe bytegenau identisch zu `referenz.txt` (`cmp -s`); alle 6 Gegenproben erkannt (`coloop-off`, `budget+1`, `w5`, `excess+1` in `bsuche`, `coloop-off` in `braum.py`, `class-wrong` in `kontrolle.py`) |

---

## Teil 2: Was sich ergibt

Die folgenden drei Punkte sind **vermutet** (keine ausgeführten Beweise):

1. **Übersehene Abgrenzung im Induktionsschritt (`k ≥ 2` / Produktabhängigkeit bei `m₀`):** `(IH_m)` wird als kleinste Breite formuliert, in der *überhaupt* gespart wird (`R₂(m₀) ≤ 5m₀ − 1`). Alle fünf Berichte fixieren jedoch `k = 1` mit linear unabhängigen Produkten (`dim R = 5m − 1`). Für den vollen Induktionsschritt `R₂(m) ≥ 5m` fehlt in dieser Kette der Ausschluss von `k ≥ 2` an `m₀` (ein `5m₀ − 1`-Verfahren mit abhängigen Produkten ließe sich sonst zu `k ≥ 2` kürzen und verließe den Geltungsbereich von `S1–S4`).
2. **Vereinfachung bei `E` und potenzieller Handbeweis für `(B3)`:** Unter `(IH_m)` sind die Eingänge `B-040`/`B-043` in Aussage `E` überflüssig (`j′ ≥ 2 ⇒ m − j′ < m ⇒ κ ≤ 0`), und für `Satz G` bis `m = 15` reicht nach `gegen.c relaxed` ohnehin `|T*| ≥ 9`. Auf der Defektseite erreicht in allen drei `b = 1`-Profilen kein einziger Knoten sechs Defektpunkte `(B3)` unter dem Rangbudget `(B2)` — auch nicht bei Lockerung von `(B1)` und `(B4)` (wie `opus-sechzehner-defekt.md` §6 berichtet). Ein kurzes reines Rangbudget-/Zählargument für „`(B2)` schließt `(B3)` aus“ könnte die `9,7·10⁷`-Knoten-Suche bei `m = 15` und ein aufwendiges Lean-Zertifikat ersetzen.
3. **Absicherung der externen Eingänge von `T1–T3` und ein `q > 0`-Testfall:** Die Gleichung in `T1` ist unmittelbar, aber die Ungleichung `θ + σ₃ ≤ 4(g + d)` und die Zuordnung `T3` stützen sich auf externe Eingänge außerhalb der Positivliste (`(14)`, `(15)`, `q ≤ g + d`, `d_Ω ≤ d`, `(H5)`, `Q0`, Filter aus `chatgpt-f2-architektur.md`). Da in `rahmen.py` kein einziges Beispiel mit `q > 0` auftrat, wären ein echtes `q > 0`-Testverfahren sowie die unabhängige Prüfung der externen Filterkette auf etwaige `R₂(j)`-Eingänge (`j ≥ 10`) sinnvolle nächste Schritte.
