Außerhalb der Stufen, ungeprüft, kein Status.

# A₉, ρ = 3: das endliche System zum Typ SD6

Auftrag: `erkundung/char2-allgemein/claude/auftrag-claudecode-a9-sd6-system.md`. Skript: `claudecode-a9-sd6-system.py` im selben Ordner. Kürzel (Pfade relativ zu `erkundung/char2-allgemein/`): SZD = `claude/chatgpt-a9-sieben-zwei-defekte.md`, OS = `claude/opus-gegenlesung-a9-sieben-zwei-defekte.md`, LR = `claude/chatgpt-a9-lambda-rho3.md`, RE = `claude/chatgpt-a9-rho3-ersatz.md`, DQ = `chatgpt-a9-uomega7-defektgerade.md`.

**hergeleitet (Prosa)** — Ergebnis in drei Sätzen. Das System ist **leer**, und zwar nicht nur für den kleinsten Kostentyp, sondern für jede Realisierung von SD6: Schon ein kleines Teilsystem ist unerfüllbar. Es besteht aus den Blockgleichungen von K₂ an den Markierungen von L₁ und L₂ und aus der Einheitsrelation c¹ an zwei Blöcken. Seine Gröbner-Basis über GF(2) ist {1}, also gibt es in keinem Körper der Charakteristik 2 eine Lösung; die Suche über GF(4) und GF(8) findet ebenfalls keine. Kostentyp, Partner, SD8, die beiden anderen Defektgeraden, kubische Unisolvenz und Begleiteigenbasis werden dafür nicht gebraucht; deshalb gilt dasselbe für den Typ mit fünf Partnern (Schritt 4).

**offen** — Die Reduktion in §2 ist kurz und neu. Sie braucht eine unabhängige Gegenlesung, bevor jemand sich auf sie stützt. Sie stützt sich außerdem auf die Eingänge SD6 und SD7 aus SZD (gegengelesen in OS, aber ohne Status).

## 0. Lesestand, Offenlegung, Verbrauch

**übernommen (Quelle: Repo)** — `main` bei `83de6491419dac332b46ebcfdc2a40f702c406b0`. Gelesen (Blob, Umfang):

| Datei | Blob | Umfang |
|---|---|---|
| `CLAUDE.md` | `1152cc52` | ganz (eingeblendet) |
| `claude/auftrag-claudecode-a9-sd6-system.md` | `d58c7ebe` | ganz |
| SZD | `d13a057f` | ganz |
| OS | `5d53e03e` | ganz bis zum Code im Anhang (Zeilen 1–250) |
| LR | `dd41799f` | §0 bis §2 bis (LR3) (Zeilen 1–75) |
| RE | `9ce2f048` | §0 bis §3 |
| DQ | `d4f2451e` | §0 (Kopf), §2 bis §5 |
| `claude/auftrag-claudecode-a9-groebner.md`, `claude/claudecode-a9-groebner.md` | `fdd4aba9`, `a56b2abe` | Auftrag ganz, Bericht Zeilen 1–80 (Form und Werkzeuge) |

**hergeleitet (Prosa)** — Offenlegung:

- Eine Volltextsuche nach „Begleiteigenbasis“ und „Begleitmatrix“ unter `erkundung/` zeigte Trefferzeilen aus Dateien außerhalb der Leseliste, darunter `claude/chatgpt-gegenlesung-fable-a9.md` Zeile 202. Diese Zeile warnt: Aus der Diagonalisierbarkeit der Begleitmatrix folgt an einem Zweierblock nicht die gemeinsame Diagonalisierbarkeit von T_P, N_P. Ich habe mich deshalb auf keine der beiden Eigenschaften gestützt. Die übrigen Trefferzeilen benutze ich nicht.
- Ein Verzeichnislisting und `git show --stat` zeigten Dateinamen von `LOG.md`, von zwei `pruefung-*.md` und von `auftrag-chatgpt-inzidenzlemma.md`. Geöffnet habe ich keine davon. `versuche/` enthält keinen Eintrag zu SD6.
- `reserve.py` und die GF(2^k)-Skripte habe ich nicht benutzt. Die Körperarithmetik im Skript ist eigenständig, mit denselben Polynomen wie in OS (t² + t + 1, t³ + t + 1).
- Außer `CLAUDE.md` und dem Sitzungsauftrag wurde mir nichts aus dem Projekt eingeblendet, insbesondere kein Projektgedächtnis und kein Prüfvermerk.

**hergeleitet (Prosa)** — Verbrauch: kein Subagent, kein Fremdmodell. Ein Rechenblock von 11:44 bis 12:02 UTC, zusammen etwa 17 Minuten. Davon dauerte der Hauptlauf 3 min 38 s. Etwa 13 Minuten gingen an eine Gegenprobe zu System F, die ich ohne Ergebnis abgebrochen habe (§3.3). Dazu kamen die Installation von SymPy und kurze Läufe unter einer Sekunde. Singular ist über den Paketmanager hier nicht verfügbar.

## 1. Aufstellen: das System für den kleinsten Kostentyp

### 1.1 Inzidenztyp

**übernommen (Quelle: SZD §2, OS §5)** — Λ = {L₁, L₂} ∪ (Λ∖S) mit S = {L₁, L₂} und J = D⁺ ∩ W = ⟨w_{L₁}, w_{L₂}⟩. Die drei Defektgeraden H₁, H₂, H₃ haben p_{H_j} = 5. Es gilt Q_{ij} = L_i ∩ H_j = [α_i a_{H_j} + b_{H_j}] und K₂(α_i) ∈ F^× w_{L_i} mit α₁ ≠ α₂ (SD7). Kleinster Kostentyp: d_{H_j} = 2, vier aktive Partner, Q₁₁ = Q₁₂, Q₂₁ = Q₂₃, Q₁₃ und Q₂₂ verschieden.

**hergeleitet (Prosa)** — Bezeichnungen: R₁ = Q₁₁ = Q₁₂, R₂ = Q₂₁ = Q₂₃, R₃ = Q₁₃, R₄ = Q₂₂. Die Partner sind m₁, …, m₄ an R₁, …, R₄, und L₀ ist die fünfte Gerade in Λ∖S. Daraus ergeben sich die Geraden H₁ = R₁R₂, H₂ = R₁R₄, H₃ = R₂R₃, L₁ = R₁R₃ und L₂ = R₂R₄. Die vier Punkte R_k liegen in allgemeiner Lage: Je drei kollineare Punkte machen zwei dieser Geraden gleich (etwa R₁, R₂, R₃ ⇒ H₁ = H₃). Die Defektvereinigung besteht aus den vier Einerblöcken R₁, …, R₄, der Rest V′ hat Dimension 13. Die Blockgestalt von V′ legt der Typ nicht fest: Die Zahl b der Zweierblöcke dort, die Lage von K und die Verteilung der übrigen 17 Λ-Markierungen bleiben offen.

### 1.2 Unbekannte und Gleichungen

**hergeleitet (Prosa)** — Liste nach SZD §2 (letzter Absatz) mit den drei Zeilen aus OS §5. Alle Rechnungen über F, Charakteristik 2; Ungleichungen über Hilfsvariablen (u·f + 1 = 0). Die Zählung gilt für die naheliegende Kodierung in Blockkoordinaten. b ist die Zahl der Zweierblöcke in V′, die Defektvereinigung ist dabei schon berücksichtigt.

| Nr. | Gruppe | Unbekannte | Gleichungen | Ungleichungen | Quelle |
|---|---|---|---|---|---|
| U1 | Blockpunkte P (affin, P₀ = 1) | 2(17 − b) | – | Punkte paarweise verschieden | LR §0, DQ (C7) |
| U2 | Richtung G_P an Einerblöcken | 17 − 2b | an R_k: G = Fν_{m_k} (4) | – | DQ §2 vor (C9) |
| U3 | Normalen n_L, zehn Geraden | 20 | Inzidenzen der R_k: 14 | kubische Unisolvenz (10×10-Determinante) | DQ §2, SZD §2 |
| U4 | Rahmen a_L, b_L, λ_L | 40 | – | λ_L ≠ 0; FE: a_L ist kein Blockpunkt | RE §0 |
| U5 | Blockoperatoren T_P, N_P | 34 + 4b | – | – | LR §0 |
| U6 | k in Blockkoordinaten | 17 | B k = 0: 27 | rk B = 16 (ein 16er-Minor); rk(k, Tk, Nk) = 3 | DQ (C12), RE §0 |
| U7 | Blockkoordinaten von z_L | 170 (Hilfsgrößen) | Zerlegung λa²⊗ν: 10 × 18 | – | – |
| G1 | Rohpfadidentitäten M(x)z_L = h_L(x) | – | T z_L, N z_L: 10 × 34 = 340 | – | SZD §2 |
| G2 | Defekt / nichtdefekt | s₁, s₂, s₃ | A_{n_j}z_{H_j} = s_j k: 51; A_{n_L}z_L = 0 auf Λ: 119 | s_j ≠ 0 | DQ (C13) |
| G3 | volle Begleiteigenbasis | Eigenvektoren, Eigenwerte je Block | Eigengleichungen | Basisdeterminante ≠ 0 je Block | RE §2.1, DQ §5.1 |
| G4 | SD7 | α₁, α₂, η₁, η₂ | K₂(α_i) = η_i w_{L_i}: 34 | α₁ ≠ α₂, η_i ≠ 0 | SZD (SD7), OS §5 |
| G5 | Zielpunkte | – | Q_{ij} = [α_i a_j + b_j]: 12 | – | SZD (SD7) |
| G6 | Einheitsrelationen c^j | c^j_L: 21, d_j: 6 | SD1 je Block und Koeffizient: 3 × 2 × 17 = 102 | – | SZD (SD1), RE1 |
| G7 | SD8 | – | c^j_L ψ̃_L(α_i) = 0, L ≠ L_i: 36 (folgt aus G6) | – | SZD (SD8), OS §5 |
| G8 | Zusatzzeilen OS | – | τ_{m,Q_{ij}} = α_i: 6; k-Koeffizient von K₂ = (x + α₁)(x + α₂) (folgt) | Aktivität der Partner an R₁ in c¹, c² und an R₂ in c¹, c³: 4 | OS §5 |

**hergeleitet (Prosa)** — Summe: 196 Unbekannte, unabhängig von b, dazu 170 Hilfsgrößen. In dieser Kodierung kommen rund 930 Gleichungen zusammen; G3 ist dabei nicht mitgezählt, weil seine Größe von der Blockgestalt abhängt. Den Grad des vollen Systems habe ich nicht bestimmt. Ein festes Blockmuster legt zusätzlich fest, welche der übrigen 17 Λ-Markierungen an welchem Punkt von V′ sitzen. Diese Zuordnungen bilden eine endliche, aber große Fallliste. Ich stelle sie nicht auf; das wäre die ausgeschlossene Profil-für-Profil-Arbeit. §2 zeigt, dass ein Teilsystem genügt, das von diesen Zuordnungen nicht abhängt.

**hergeleitet (Prosa)** — Eingänge und wie sie eingehen:

- **Paarbasis aus LR10** (V∞ = Fk ⊕ ⟨w_L : L ∈ Λ⟩). Sie steckt in SD6 selbst und geht in §2 genau einmal ein: k, w_{L₁}, w_{L₂} sind unabhängig. Damit ist der Koeffizientenvergleich in D⁺ = Fk ⊕ J erlaubt (R1 unten). Als eigene Gleichung wird sie nicht gebraucht.
- **Operatorfortsetzung** (T, N auf allen Blöcken). Im Teilsystem kommen T_P, N_P nur an den Markierungsblöcken von L₁ und L₂ vor. Fortsetzbarkeit auf die übrigen Blöcke wird nicht verlangt. Das Teilsystem ist damit schwächer als das volle. Seine Leere überträgt sich, ein nichtleeres Teilsystem hätte nichts gezeigt.
- **SD6, SD7, SD1, RE8, FL/EI** werden übernommen, nicht neu hergeleitet (Liste in §2.1).

## 2. Reduzieren

### 2.1 Übernommene Eingänge

**übernommen (Quelle: SZD, OS, RE, DQ, LR)** —

- (E1) SD6: J = ⟨w_{L₁}, w_{L₂}⟩ ⊆ D⁺, dim D⁺ = 3; nach LR10 ist D⁺ = Fk ⊕ Fw_{L₁} ⊕ Fw_{L₂}.
- (E2) SD7: K₂(α_i) ∈ F^× w_{L_i}, α₁ ≠ α₂. Dabei ist K₂(x) = M(x)k = x²k + xTk + Nk.
- (E3) FL/EI: w_L (L ∈ Λ) hat genau an den drei Markierungen P von L nichtnullige Komponenten ω_{L,P} e_{L,P}, mit e_{L,P} = P²⊗ν_L. Die Markierungsparameter τ_{L,P} (P ∝ τ_{L,P} a_L + b_L) sind verschieden und endlich (FE).
- (E4) DQ §5.1: e_{L,P} ist gemeinsamer Eigenvektor von T_P, N_P, und M_P(x)e_{L,P} = r_{L,P}(x)e_{L,P} mit r_{L,P}(x) = ∏_{Q≠P}(x + τ_{L,Q}). Q läuft dabei über die beiden anderen Markierungen von L. Begründung in einem Satz: h_L(x) = M(x)z_L liegt in der direkten Summe der drei markierten Linien, die P-Komponente ist M_P(x)z_{L,P} = q_P(x)e_{L,P}, und q_P verschwindet an den beiden anderen Parametern. Monisch ist r, weil M(x) = x²I + xT + N.
- (E5) SD1/RE1 für die Einheitsrelation c^j (c^j_{H_j} = 1, die beiden anderen Defektkoeffizienten null). An jedem Block P ∈ K gilt Σ_{L∈Λ} c^j_L F_{L,P}(x)z_{L,P} = (d_j(x) + s_j F_{H_j,P}(x)/n_j(P))k_P. Dabei ist F_{H,P}(x) = 1 + (x + b_{H,0})(P_i + a_{H,i})/c_i mit fester Liftkoordinate i und c_i = b_{H,i} + a_{H,i}b_{H,0} ≠ 0. Nur Markierungen tragen bei, denn z_L liegt in der Summe der markierten Linien.
- (E6) RE8: Für affine Punkte P, Q außerhalb H folgt aus F_{H,P}/n_H(P) = F_{H,Q}/n_H(Q), dass P = Q. Grund: Die Linearformen e₀, n_H, ℓ mit ℓ(a) = 0, ℓ(b) = 1 sind unabhängig.
- (E7) Verschiedene Geraden haben an einem gemeinsamen Markierungspunkt nicht proportionale Markierungsrichtungen, denn ihre ν_L sind nicht proportional (Frobeniusinjektivität, **Charakteristik 2**). Defektgeraden sind bei ρ = 3 unmarkiert, Ausnahmegeraden gibt es im Tripel (7, 3, 0) nicht. Ein Einerblock trägt höchstens eine Markierung.

### 2.2 Die Reduktion

**hergeleitet (Prosa)** — (R1) Gestalt von K₂. Nach (E1) schreibe K₂(x) = p₀(x)k + p₁(x)w_{L₁} + p₂(x)w_{L₂}. p₀ ist monisch vom Grad zwei, p₁ und p₂ haben Grad höchstens eins. Nach (E2) verschwindet p₀ bei α₁ und α₂, p₂ bei α₁ und p₁ bei α₂. Also

  K₂(x) = (x + α₁)(x + α₂)k + θ₁(x + α₂)w_{L₁} + θ₂(x + α₁)w_{L₂},  θ₁θ₂ ≠ 0,

denn K₂(α₁) = θ₁(α₁ + α₂)w_{L₁} ≠ 0 nach (E2). Das ist die Zusatzzeile „k-Koeffizient“ aus OS §5. Blockweise gilt mit T, N blocktreu an jeder Markierung P von L₁:

  M_P(x)k_P = (x + α₁)(x + α₂)k_P + c_P(x + α₂)e_P + θ₂(x + α₁)(w_{L₂})_P,  c_P = θ₁ω_{L₁,P} ≠ 0.

Der letzte Summand ist null, wenn L₂ nicht in P markiert. **Charakteristik 2:** Alle Vorzeichen sind Plus.

**hergeleitet (Prosa)** — (R2) Sonderblöcke. Eine Markierung P von L₁ heißt *Sonderblock*, wenn r_P(α₂) ≠ 0 ist (r_P = r_{L₁,P}). Für einen Sonderblock gilt:

- Er ist kein Einerblock. Sonst wäre k_P = κe_P, und L₂ markiert P nicht (E7). (R1) bei x = α₂ und x = α₁ ergibt r_P(α₂)κ = 0 und r_P(α₁)κ = c_P(α₁ + α₂) ≠ 0. Also κ ≠ 0 und r_P(α₂) = 0, Widerspruch. *(System B)*
- Er trägt keine zweite Markierung. Sonst sei e′ die zweite Markierungsrichtung, und zwar die von L₂, wenn L₂ in P markiert. e′ ist nach (E4) ebenfalls Eigenvektor, also ist M_P in der Basis (e_P, e′) diagonal. (w_{L₂})_P liegt in Fe′. Die e_P-Komponente von (R1) ist dieselbe Gleichung wie beim Einerblock, mit demselben Widerspruch. Sind es drei oder mehr Markierungen, ist M_P skalar, und das Argument gilt in jeder Basis. *(System C)*
- Er ist also ein Zweierblock mit L₁ als einziger Markierung. In einer Basis (e_P, f) ist M_P(x) = [[r_P, n],[0, m]], n vom Grad ≤ 1. Mit k_P = κe_P + κ′f ist κ′ ≠ 0: Bei κ′ = 0 entstünde wieder die Einerblockgleichung. Also k_P ∉ Fe_P. *(System D)* Diagonalisierbarkeit von T_P, N_P oder der Begleitmatrix wird dabei nicht benutzt. Ohne κ′ = 0 ist System D lösbar (§3.3), der Sonderblock ist lokal also nicht ausgeschlossen.

**hergeleitet (Prosa)** — (R3) Existenz. L₁ hat einen Sonderblock. Andernfalls wäre r_P(α₂) = 0 für alle drei Markierungen. Insbesondere ist α₂ dann ein Markierungsparameter τ_{P₀}, und r_{P₀}(α₂) = ∏_{Q≠P₀}(τ_{P₀} + τ_Q) ≠ 0, weil die Parameter verschieden sind. Widerspruch *(System A)*. Genauer: Ist α₂ ein Markierungsparameter von L₁, so ist genau diese Markierung der Sonderblock, sonst sind es alle drei. Mit vertauschten Rollen (α₁ ↔ α₂, L₁ ↔ L₂, θ₁ ↔ θ₂) hat L₂ einen Sonderblock P′, eine Markierung mit r_{L₂,P′}(α₁) ≠ 0. Nach (R2) ist P nur von L₁ und P′ nur von L₂ markiert, also P ≠ P′. Beide liegen in K, denn M_P(α₁)k_P ≠ 0.

**hergeleitet (Prosa)** — (R4) Einheitsrelation am Sonderblock. In (E5) an P steht links nur c^j_{L₁}F_{L₁,P}(x)z_{L₁,P}. Dieser Term liegt in F[x]e_P. Rechts steht (d_j + s_jF_{H_j,P}/n_j(P))k_P mit k_P ∉ Fe_P. Die f-Komponente ergibt

  d_j(x) = s_j F_{H_j,P}(x)/n_j(P)  (**Charakteristik 2**), und dann c^j_{L₁} = 0.

Das gilt für jedes j, schon j = 1 genügt. Dasselbe am Block P′ ergibt d_j = s_jF_{H_j,P′}/n_j(P′). Mit s_j ≠ 0 folgt F_{H_j,P}/n_j(P) = F_{H_j,P′}/n_j(P′). Nach (E6) ist dann P = P′, im Widerspruch zu (R3). *(System E; System F fasst R2 bis R4 zu einem System zusammen)*

**hergeleitet (Prosa)** — Damit ist SD6 unerfüllbar. Benutzt werden nur (E1) bis (E7) und eine einzige Einheitsrelation. Nicht benutzt werden: d_{H_j}, die Partner und ihre Parameter, SD8, H₂ und H₃, die Blockgestalt von V′ außerhalb der Sonderblöcke, kubische Unisolvenz, FE außer der Endlichkeit der τ, und die Begleiteigenbasis. Ein Abgleich mit SZD ergibt keinen Widerspruch zu dessen Aussagen. SZD lässt c^j_{L_i} offen, hier folgt c^j_{L₁} = c^j_{L₂} = 0. SZD verlangt, dass die Markierungen von L_i in K liegen, und das ist hier erfüllt.

### 2.3 Normierung und Größe der Teilsysteme

**hergeleitet (Prosa)** — Normierung:

- **Parameter.** x ↦ (α₁ + α₂)x̃ + α₁ ist eine Symmetrie der Blockgleichungen: M̃(x̃) = M(x)/(α₁ + α₂)² ist wieder monisch, mit T̃ = T/λ und Ñ = (N + μT + μ²)/λ² (λ = α₁ + α₂, μ = α₁). Sie bringt (R1) in die Form x̃(x̃ + 1)k + c̃(x̃ + 1)e. Also darf man α₁ = 0, α₂ = 1 setzen. In Teil 2 des Skripts wird so normiert; die Gröbner-Rechnungen behalten α₁, α₂ allgemein, mit (α₁ + α₂)y = 1.
- **Ebene.** Die vier Punkte R₁, …, R₄ liegen in allgemeiner Lage (§1.1). Das System ist aber nur unter der affinen Gruppe invariant, nicht unter PGL₃: π₀, V∞ = ker π₀ und die Normierung P₀ = 1 zeichnen die Ferngerade aus. Normieren lassen sich deshalb nur drei der vier Punkte, etwa R₁ = (1,0,0), R₂ = (1,1,0), R₃ = (1,0,1). R₄ = (1, e₁, e₂) bleibt frei. Die Normierung mit vier Punkten aus dem Auftrag ist daher nicht anwendbar. Das Teilsystem braucht sie auch nicht: In ihm kommen nur H₁ (Rahmen a, b) und zwei Punkte vor, und die Gröbner-Rechnung läuft ohne Normierung.
- **Elimination.** Die Λ-Terme an P und P′ werden durch freie lineare Polynome g(x), h(x) ersetzt (schwächer als c^j_L F_{L,P}(x)ζ). Für die Suche in E wird s durch Übergang zu d/s eliminiert, d₀ und d₁ linear.

**übernommen (Quelle: eigene Rechnung)** — Größe der Teilsysteme (Ungleichungen als Hilfsvariablen mitgezählt, Grad = höchster Totalgrad):

| System | Inhalt | Variablen | Gleichungen | davon Ungleichungen | Grad |
|---|---|---:|---:|---:|---:|
| A | drei verschiedene τ, alle r_i(α₂) = 0 | 7 | 6 | 3 | 2 |
| B | Einerblock, r(α₂) ≠ 0 | 9 | 5 | 3 | 3 |
| C | Zweierblock mit zweiter Markierung | 13 | 7 | 3 | 3 |
| D | Zweierblock nur L₁, κ′ = 0 | 14 | 8 | 3 | 3 |
| E | SD1 (f-Komponente) an P und P′, Liftindex i = 1 bzw. 2 | 22 | 11 | 7 | 7 |
| F | zwei volle Sonderblöcke, SD1 ganz, Geometrie von H₁ | 47 | 26 | 10 | 7 |

**hergeleitet (Prosa)** — Liftindex i = 0 kommt nicht vor, denn c₀ = b₀ + a₀b₀ = 0 (**Charakteristik 2**, a₀ = 1).

## 3. Entscheiden

### 3.1 Gröbner-Basen über GF(2)

**übernommen (Quelle: eigene Rechnung)** — SymPy 1.14.0, `groebner(..., modulus=2, order='grevlex')`. Kontrolle: GB(x² + 1, x + 1) ist mod 2 gleich [x + 1] und über ℚ gleich [1]. Das Programm rechnet also in Charakteristik 2. Ergebnisse:

| System | GB = {1} | Zeit | Zertifikat |
|---|---|---:|---|
| A | ja | 0,01 s | Kofaktoren, mod 2 nachgerechnet |
| B | ja | 0,01 s | Kofaktoren, mod 2 nachgerechnet |
| C | ja | 0,01 s | Kofaktoren (die von B), mod 2 nachgerechnet |
| D | ja | 0,01 s | Kofaktoren, mod 2 nachgerechnet |
| E, i = 1 / i = 2 | ja / ja | 6,1 s / 4,6 s | nur GB |
| F, i = 1 / i = 2 | ja / ja | 94 s / 87 s | nur GB |

**hergeleitet (Prosa)** — GB = {1} über GF(2) heißt: 1 liegt im Ideal. Dann hat das System nach dem Nullstellensatz über dem algebraischen Abschluss von GF(2) keine Nullstelle, also in keinem Körper der Charakteristik 2. Die Kofaktoren von A bis D stehen im Skript (`A_cof`, `B_cof`, `C_cof`, `D_cof`). Ihre Summe Σh_i f_i − 1 wird unabhängig von der Gröbner-Rechnung ausmultipliziert und mod 2 als null kontrolliert. Für E und F gibt es keine Kofaktoren, SymPy liefert keine Lift-Funktion.

### 3.2 Erschöpfende Suche über GF(4) und GF(8)

**übernommen (Quelle: eigene Rechnung)** — Unabhängig von der Gröbner-Rechnung: vollständige Aufzählung mit Tabellenarithmetik (numpy).

| Körper | B (s₁, s₂, α₁, α₂, κ, c) | D (α normiert; 9 Variablen) | E (9 Geometrievariablen, je Liftindex) |
|---|---|---|---|
| GF(4) | 0 Lösungen (4⁶ Fälle) | 0 Lösungen mit κ′ = 0 (4⁹ Fälle) | 0 Lösungen mit P ≠ P′, i = 1 und i = 2 (je 4⁹ Fälle) |
| GF(8) | 0 Lösungen (8⁶ Fälle) | 0 Lösungen mit κ′ = 0 (8⁹ Fälle) | 0 Lösungen mit P ≠ P′, i = 1 und i = 2 (je 8⁹ Fälle) |

**hergeleitet (Prosa)** — In E verlangt die Zählung c_i ≠ 0 und n(P), n(P′) ≠ 0. Die beiden Verträglichkeitsbedingungen für d₁/s und d₀/s sind n(P′)(P_i + a_i) = n(P)(P′_i + a_i) und n(P′)(c_i + b₀(P_i + a_i)) = n(P)(c_i + b₀(P′_i + a_i)).

### 3.3 Gegenproben

**übernommen (Quelle: eigene Rechnung)** — Ohne die jeweils entscheidende Voraussetzung werden die Systeme lösbar:

- B ohne r(α₂) ≠ 0: 180 Lösungen über GF(4), 5096 über GF(8).
- D ohne κ′ = 0: GB ≠ {1} (12 Elemente). 324 Lösungen mit κ′ ≠ 0 über GF(4), 19208 über GF(8). Der Sonderblock ist lokal also verträglich, ausgeschlossen wird er erst durch SD1 an zwei Blöcken.
- E ohne P ≠ P′: GB ≠ {1} (21 Elemente). 9216 Lösungen über GF(4) und 1605632 über GF(8), je Liftindex, alle mit P = P′.
- F ohne P ≠ P′ und F ohne r_{P′}(α₁) ≠ 0: Die Gröbner-Rechnung zur ersten der beiden hat nach 13 Minuten nicht abgeschlossen, ich habe den Lauf abgebrochen. Diese beiden Gegenproben fehlen. Sie sind nicht Teil des Skripts.

### 3.4 Ergebnis je Körper

| Körper | Ergebnis |
|---|---|
| jeder Körper der Charakteristik 2 (Gröbner über GF(2)) | leer |
| GF(4) (Suche) | leer |
| GF(8) (Suche) | leer |

**hergeleitet (Prosa)** — Meldung nach Schritt 3: **leer**. Die Rechnung entscheidet das Teilsystem. Die Leere des vollen Systems folgt aus der Reduktion §2, also aus Prosa. Die Rechnung ersetzt diese Reduktion nicht; sie kontrolliert nur deren Rechenschritte.

## 4. Typ mit fünf Partnern

**hergeleitet (Prosa)** — Das Teilsystem aus §2 enthält weder d_{H_j} noch die Partner. Für den Typ mit fünf Partnern (d_H-Summe fünf) ergibt die Reduktion dasselbe Teilsystem A bis F, also auch **leer**. Ein eigenes volles System für diesen Typ habe ich nicht aufgestellt. Die Liste aus §1.2 ändert sich dort nur in U1 bis U3 und G8.

## 5. Offene Punkte für eine Gegenlesung

**offen** —

1. (E4) an Markierungen, die in K liegen: Ist M_P(x)e_{L,P} = r_{L,P}(x)e_{L,P} mit monischem r dort unverändert gültig? DQ §5.1 leitet das für nichtdefekte reguläre Geraden her, ohne Bezug auf K.
2. (E5) an einem Block P ∈ K, den genau eine Λ-Gerade markiert: Tragen dort wirklich nur c^j_{L₁}F_{L₁,P}z_{L₁,P} und der Defektterm von H_j bei? Insbesondere keine Beiträge von H₂, H₃ (c^1_{H₂} = c^1_{H₃} = 0) und keine unmarkierten Komponenten von Λ-Geraden.
3. (R1): Ist der Leitkoeffizient von p₀ wirklich 1? Das braucht die Zerlegung von k in der Basis (k, w_{L₁}, w_{L₂}), also LR10.
4. Reichweite: Das Ergebnis reicht weiter als der Auftrag (ganz SD6 statt des kleinsten Kostentyps). Für die übrigen Typen des Tripels (7, 3, 0) oder für (7, 2, 1) sagt es nichts. Zusammen mit SZD §1.4 schließt es das Tripel (7, 3, 0) nur, wenn SZD und diese Reduktion beide tragen.
5. Kein Statuswechsel. Die Prosa ist knapp und von mir allein, eine unabhängige Gegenlesung steht aus.

## Anhang: Aufruf, Laufzeit, Rohausgabe

**übernommen (Quelle: eigene Rechnung)** — Python 3.13.18, SymPy 1.14.0 (`pip install sympy`), numpy. Keine Zufallszahlen. Aufruf aus dem Ordner `erkundung/char2-allgemein/claude/`:

```
python3 claudecode-a9-sd6-system.py
```

Laufzeit 3 min 38 s (real), davon Teil 1 194 s, Teil 2 23 s. SHA-256 des Skripts: `3b206e35654f0bdb84eb982f506c86233a636f302f3e54cbf28a20739b6a0741`.

Rohausgabe:

```
Part 0: control (characteristic 2 versus 0)
  GB(x^2+1, x+1) mod 2 = [x + 1]   over Q = [1]
Part 1: Groebner bases over GF(2)
  A (all three r_i(al2) = 0): vars=7 eqs=6 maxdeg=2  GB=[1]: True  (0.01s)  OK
     certificate A: True
  B (one-block, r(al2) != 0): vars=9 eqs=5 maxdeg=3  GB=[1]: True  (0.01s)  OK
     certificate B: True
  C (two-block, second marking): vars=13 eqs=7 maxdeg=3  GB=[1]: True  (0.01s)  OK
     certificate C: True
  D (two-block, only L1, kp = 0): vars=14 eqs=8 maxdeg=3  GB=[1]: True  (0.01s)  OK
     certificate D: True
  D without kp = 0 (counter-check): vars=14 eqs=7 maxdeg=3  GB=[1]: False  (0.08s)  OK
     GB size 12  first elements: [al2*kap*t12*y + kap*n12*y + kap*t12 + kp*n12**2*w*y + kp*n12*t12*w + kp*n22*t12**2*w*y, al2*kap*t12 + kap*n12 + kap*t12*t22 + kp*n12**2*w + kp*n12*t12*t22*w + kp*n22*t12**2*w, al2*c*s1 + al2*c*s2 + al2*c*t22 + c*n22 + c*s1*s2 + kp*n12*s1 + kp*n12*s2 + kp*n12*t22 + kp*n22*t12 + kp*s1*s2*t12, al2*kp*t12*w + kap + kp*n12*w]
  E (SD1 f-component at P and Q, lift index 1): vars=22 eqs=11 maxdeg=7  GB=[1]: True  (6.10s)  OK
  E (SD1 f-component at P and Q, lift index 2): vars=22 eqs=11 maxdeg=7  GB=[1]: True  (4.59s)  OK
  E without P != Q (counter-check): vars=20 eqs=10 maxdeg=7  GB=[1]: False  (1.39s)  OK
     GB size 21  first elements: [a1**2*b2*dd1*wc + a1**2*s*wc**2 + a1*a2*b1*dd1*wc + a1*b2*dd1*q1*wc + a1*dd1*q2 + a1*q1*s*wc**2 + a2*b1*dd1*q1*wc + a2*dd1*q1, b1*dd1*wQ*wc*ws + dd0*dd1*ws**2 + dd0*q1*wQ*wc*ws + q1*wQ**2*wc, a1**2*dd0*wc + a1*b1*dd1*wc + a1*dd0*q1*wc + b1*dd1*q1*wc + dd1*q1, a1*a2*dd0*wc + a1*b2*dd1*wc + a1*dd0*q2*wc + a1*s*wc**2 + b1*dd1*q2*wc + dd1*q2]
  F (combined, lift index 1): vars=47 eqs=26 maxdeg=7  GB=[1]: True  (94.08s)  OK
  F (combined, lift index 2): vars=47 eqs=26 maxdeg=7  GB=[1]: True  (87.44s)  OK
  Part 1 time 194.1s
Part 2: exhaustive search over GF(4) and GF(8)
  GF(4) B: solutions 0 (expected 0); without r(al2) != 0: 180
  GF(4) D (al1=0, al2=1): solutions with kp = 0: 0 (expected 0); with kp != 0: 324
  GF(4) E: solutions with P != Q: index1 0, index2 0 (expected 0); including P = Q: 9216, 9216
  GF(4) time 0.1s
  GF(8) B: solutions 0 (expected 0); without r(al2) != 0: 5096
  GF(8) D (al1=0, al2=1): solutions with kp = 0: 0 (expected 0); with kp != 0: 19208
  GF(8) E: solutions with P != Q: index1 0, index2 0 (expected 0); including P = Q: 1605632, 1605632
  GF(8) time 23.2s
total time 217.3s

real	3m38.070s
user	3m35.786s
sys	0m0.199s
```
