Außerhalb der Stufen, ungeprüft, kein Status.

# Lean-Machbarkeit der F₂-Kette zu ⟨3,2,10⟩ und Zuschnitt einer Einreichung

**Autor:** Claude Code (Opus). **Auftrag:** `erkundung/a10-a12/auftrag-opus-lean-machbarkeit-f2.md` (Auftragsnummer `opus-lean-machbarkeit-f2`).

**Lesestand:** `main` bei `77304460cd5e7ab302c4842d84cf5ebde309e68f` (Merge von Pull Request #1694). Das ist der erste Commit auf der ersten Elternlinie von `main`, der den Auftrag enthält. Die Datei selbst entstand in `9608a3e340276f4d3ef9374fadc1158e56f2af89` auf dem Seitenzweig. Ich habe keine Lean-Datei geschrieben oder gebaut und nichts unter `lean/` geändert.

**Belegarten.** *hergeleitet*: eigener Schluss oder eigene Schätzung in diesem Text. *nachgerechnet*: am Quelltext oder mit eigenem Lauf selbst geprüft. *übernommen*: aus der genannten Quelle, nicht nachgeprüft. „Lean“ heißt: ein Satz im Quelltext auf `main`, mit Fundstelle. Dass er baut, habe ich nicht selbst geprüft. Das übernehme ich davon, dass er im Hauptbaum `lean/` liegt.

---

## Kurzantwort

1. **`triangle_coupling` ist genau die Kopplung (8)** (nachgerechnet am Satzkopf). Er gilt sogar für jede 3×3-Matrix und in jeder Charakteristik. Mehr noch: Der ganze Diagonalschritt 1.8 steht schon in Lean, als `witness_kernel_diag` und `triangle_witness` in `lean/YangBounds/SlopeSixteenCharTwoClose.lean`. Für 1.8/1.9 fehlt nur ein Verbindungssatz von etwa 50 bis 150 Zeilen, dazu D_H = 0 aus Lemma F. Das bisher schwächste Glied der Kette ist damit in Lean abgedeckt.
2. **Die F₂-Kette für R_F₂(⟨3,2,10⟩) = 50 kostet etwa 5 400 bis 11 200 neue Zeilen.** Das sind etwa 10 bis 18 Formalisierungssitzungen, dazu der Stufenablauf (hergeleitet, Schätzung). Billig sind C₁₀, der Diagonalschritt und die Fano-Aussage. Teuer sind der A-Rahmen (3 bis 7 Sitzungen) und Astras §§2–4 (3 bis 5 Sitzungen).
3. **A₁₁ und A₁₂ teilen sich** Lemma F, die Verfolgung des binären Rahmens, den Diagonalschritt und, bei einer Fassung mit m als Parameter, den größten Teil des A-Rahmens (hergeleitet). Neu wären je Profil die endliche Aussage, AF (9) bei A₁₁ und die Profile E₁₁ und C₁₂.
4. **Empfehlung:** A₉ allein einreichen, ohne auf F₂ zu warten. Die F₂-Kette in der Erkundung in Etappen formalisieren, mit einem Tor nach den billigen Bausteinen. Eine Bündelung mit A₉ lohnt sich nur, wenn die F₂-Kette fertig ist, bevor die A₉-Einreichung losgeht. Die Entscheidung trifft Justus.

---

## 1. Frage 1: Liefert `triangle_coupling` den Diagonalschritt?

### 1.1 Wortlaut im Vergleich

**Prosa** (`chatgpt-restprofile-9-11.md` §2.1, (7) und (8), übernommen aus C16): Für x ∈ K₂(H) sei T_x die obere Dreiecksmatrix mit den Einträgen x₀ … x₅, dazu j = T_x**a** und G(x) = (T_x + T_xᵀ)**a**. Mit den Zeilenfehlern f_i = u₁((T_x)_{i1}) + u₂((T_x)_{i2}) gilt auf Ω

  Θ(G(x)) + u_Brent(j) = Σ_i a_i f_i.

**Lean** (`lean/YangBounds/SlopeSixteen.lean`, Z. 572–586, `triangle_coupling`): Für jede Matrix T : Fin 3 → Fin 3 → H mit ψ(T_{ik}) = 0 und jedes t ∈ Ω gilt

  Σ_i a_i (u₁(T_{i1}) + u₂(T_{i2})) = (Σ_i a_i g(j_i) − Θ(j)) + Θ(j_∇), mit j = T**a** und j_∇ = (T + Tᵀ)**a**.

`brentU_eq_ext` (ebenda, Z. 611) sagt: Für j ∈ J³₀ ist die Klammer genau u_Brent(j).

**Abgleich (nachgerechnet am Quelltext).** Die beiden Gleichungen sind dieselbe. Nur die Seiten sind vertauscht. Lean ist allgemeiner: T muss nicht obere Dreiecksgestalt haben, es gilt jede Charakteristik, und die Einträge liegen in E = ker ψ (bei d = 0 ist E = H, siehe 1.3). Dass j = T_x**a** in J³₀ liegt, zeigt `triJ_mem` (`SlopeSixteenCharTwoClose.lean`, Z. 297) für x ∈ K₂(E). Die Dreieckskopplung ist also nicht nur übernommen, sondern Lean.

### 1.2 Der Schritt von (8) zur Diagonalität steht ebenfalls in Lean

`lean/YangBounds/SlopeSixteenCharTwoClose.lean` (Quelle laut Dateikopf: `chatgpt-c16-char2-abschluss.md` (A5)–(A7)) enthält (nachgerechnet am Quelltext, Satzköpfe und Beweisgang gelesen):

| Prosa (Restprofile §2.1) | Lean | Voraussetzungen |
|---|---|---|
| G(x) = 0, weil beide Fehlerseiten verschwinden und Θ injektiv ist | `theta_grad_ker` (Z. 94) | `Scaled M`, x ∈ K₂(E), alle drei Zeilenfehler null, Y-Anteil von u_Brent(j) null |
| x₁ = a₂x₄, x₂ = a₁x₄ und x₄ = 0, also x₁ = x₂ = x₄ = 0 | `offdiag_zero` (Z. 236) | `Moves alg M`, `(2 : F) = 0`, erster Zeilenfehler null |
| der Kernvektor ist rein diagonal, (x₀, x₃, x₅) ∈ D_E | `witness_kernel_diag` (Z. 356) | wie oben |
| dim K₂(E) ≤ q_Y + 3·dim EE + dim D_E | `triangle_witness` (Z. 380) | `Moves`, `Scaled`, `(2 : F) = 0` |

Ein Unterschied im Weg (nachgerechnet): Die Prosa schließt x₄ = 0 aus x₄ ∈ W = 0. Lean benutzt dafür `degree_one_independent` (`SlopeGrowth.lean`, Z. 52), also die lineare Unabhängigkeit von h, a₁h, a₂h im bewegten Rahmen, dazu `c_comb_Kprime`. W = 0 wird nicht gebraucht. Das ist eher ein Gewinn.

### 1.3 Was für 1.8 und 1.9 fehlt

**Hergeleitet.** Bei d = 0 liefern `zero_d_brentU`, `zero_d_brentQ` (beide mit `FiberProp`) und `zero_brent_quadratic_budgets` (mit einer guten Richtung aus `exists_good_direction`) b_E = 0, EE = 0 und q_Y = 0. Dasselbe Muster steht schon im Beweis von `zero_d_s_eq_zero` (`SlopeHasse.lean`, Z. 488). Aus b_E = 0 folgt ψ = 0, also HE = H, K2E = K₂(H) und DE = DH. `triangle_witness` gibt dann

  dim K₂(H) ≤ dim D_H.

Weil HP₂ das Bild der quadratischen Auswertung auf H⁶ ist (`HP2`, `SlopeQuadratic.lean`, Z. 120), folgt mit Rang plus Nullität L = 6n − dim K₂(H) = 18 − dim K₂(H) bei n = 3.

Es fehlen also nur:

- **ein Verbindungssatz** „d = 0, Charakteristik 2 ⇒ dim K₂(H) ≤ dim D_H und L ≥ 18 − dim D_H“, etwa 50 bis 150 Zeilen (hergeleitet, Schätzung);
- **D_H = 0**, und das ist Lemma F (F4). Diesen Teil kann `triangle_coupling` nicht liefern, er braucht die Binarität.

**Antwort auf Frage 1:** Ja. `triangle_coupling` ist bei d = 0 genau die Kopplung (8), und der Schritt bis „K₂(H) ⊆ D_H“ ist mit `triangle_witness` schon Lean. Für L = 18 fehlen der Verbindungssatz und D_H = 0 aus Lemma F. Die Fußnote in der Gegenlesung, (8) sei „übernommen, nicht gelesen“, kann für den Lean-Weg entfallen.

---

## 2. Frage 2: Kosten der Bausteine

Maßstab (übernommen aus `opus-machbarkeit-a9-plus-zwei.md` B.4): 500 bis 900 neue Zeilen je Sitzung, wenn wenig kopiert wird. Die Zeilenzahlen sind Schätzungen (hergeleitet). „Vorhanden“ ist am Quelltext nachgesehen (nachgerechnet, Satzköpfe), sofern nicht anders vermerkt.

### 2.0 Hülle: Rahmen, Profile, Obergrenze, Endsatz

Dieser Baustein steht nicht in der Liste des Auftrags. Ohne ihn hängt aber keiner der anderen an einem Satz über `ZMod 2`.

| Teil | Vorhanden | Fehlt | Zeilen | Sitzungen |
|---|---|---|---|---|
| Untergrenze r ≥ 49 | `lower_all` (B-043, `lean/MatMulRank/SolutionPappus.lean`, Z. 77) | – | – | – |
| Rahmen: Skalierung, Faserbedingung, bewegter Rahmen | `frame_gen` (`FamFrame.lean`), `exists_moving_frame` (`SlopeFrame.lean`, Z. 142), Muster `rank_3_2_9_of_noCaseA` (Paket 11) | **Verfolgung der Binarität**: Im bewegten Rahmen ist α_t = c_t · α_t^bin ∘ (globaler Wechsel S, T). Lemma F und Astras §2 brauchen genau das. Lean hat es nicht, weil `frame_gen` und der Basiswechsel nur Existenz liefern. | 300–700 | 1 |
| Profilliste m = 10 | `slope_dimension_identities`, `koszul_defects_nonneg`, `s_bound_three`, `zero_d_no_positive_s` (Paket 11) | Satz „s = 0 ⇒ A₁₀ oder C₁₀“ nach dem Muster `nine_short_profile_any` | 100–200 | ⅓ |
| Obergrenze 50 | `Upper3x2x7.algorithm` (35), `appendColumns` (`Upper3x2x9.lean`, Z. 29), der Block mit 15 Termen (dort `private`) | Block kopieren oder öffentlich machen, 7 + 3 Spalten anhängen. Ein Satz `tensorRank K 3 2 10 ≤ 50` für jeden Körper. | 60–120 | ¼ |
| Endsatz `tensorRank (ZMod 2) 3 2 10 = 50` | – | Zusammensetzen | 50–100 | ¼ |

**Nachgerechnet** (Lauf von `profile_m10.py` aus der Gegenlesung, dazu ein eigener Filter): Von den 48 Tupeln bleiben mit den Lean-Sätzen „d = 0 ⇒ s = 0“ und „s ≤ 3g + 6d“ noch 18 übrig. 16 davon haben d ≥ 1. Ohne Lemma F (s = 0 für jedes Profil über F₂) fällt die Profilliste also nicht auf A₁₀ und C₁₀ zusammen. Lemma F ist in Lean unverzichtbar, nicht nur für D_H.

### 2.1 Lemma F und κ ≠ 0

| | |
|---|---|
| **Vorhanden** | Definitionen J, H = `S8.f0N`, V₀ = `Fam.V0`, n, s (`SlopeDimensions.lean`); `S8.qVec_linearIndependent` (J(·) injektiv); `S8.finrank_Jspace` (dim J = m); als Vorlage für das Nichtverschwinden eines Polynoms in z dient `shearedA_zero_ne` (`SlopeFrame.lean`). In Mathlib: `frobenius`, `CharP`. |
| **Fehlt** | (a) Frobenius auf der Brent-Identität: λ_{i,t}² = α_t(x_i^{[2]}(v^{[2]})ᵀ), weil α_t binär ist. (b) det X^{[2]} = (det X)² in Charakteristik 2. (c) κ = (v^{[2]})ᵀw ≠ 0 im Rahmen von Lean, also κ ∝ v₁v₂(v₁+v₂) mit v(z) = p + zq. (d) F1–F4: H ∩ a_i⁻¹H = 0, s = 0, 2n ≤ m, D_H = 0. |
| **Zeilen / Sitzungen** | 400–900 / 1–2 |
| **Risiko** | mittel. Der Beweis ist kurz und rein algebraisch. Kosten macht die Schnittstelle zu 2.0: Die Binarität muss als Satz über `M` vorliegen. Lean-Frobenius ist auf `RatFunc` nicht F-linear. Mit Vektoren der Form x^{[2]} muss man koordinatenweise rechnen. |

### 2.2 C₁₀-Abschluss

| | |
|---|---|
| **Vorhanden** | `zero_d_brentU`, `zero_d_brentQ`, `zero_brent_quadratic_budgets`, `exists_good_direction`, `c_comb_injective` (`SlopeFiberK52.lean`, Z. 300), `zero_d_s_eq_zero`, `S8.finrank_Jspace`. Die Gegenlesung (Schritt 1.7) hat das schon zusammengetragen (übernommen). Ich habe die Satzköpfe nachgesehen. |
| **Fehlt** | Der Satz „d = 0 ⇒ (e₀, e₁, e₂) ↦ e₀ + a₁e₁ + a₂e₂ ist auf H³ injektiv“, also K₁(H) = 0. Daraus 3n ≤ dim J = m, und bei n = 4, m = 10 ein Widerspruch. |
| **Zeilen / Sitzungen** | 100–250 / ≤ ½ |
| **Risiko** | klein. Alles ist da, nichts hängt an der Binarität oder an 2 ≠ 0. |

### 2.3 Diagonalschritt (1.8, 1.9)

| | |
|---|---|
| **Vorhanden** | `triangle_coupling`, `brentU_eq_ext`, `theta_grad_ker`, `offdiag_zero`, `witness_kernel_diag`, `triangle_witness` (siehe §1) |
| **Fehlt** | der Verbindungssatz aus §1.3. D_H = 0 kommt aus 2.1. |
| **Zeilen / Sitzungen** | 50–150 / ≤ ½ (zusammen mit 2.2 eine halbe bis ganze Sitzung) |
| **Risiko** | klein |

### 2.4 A-Rahmen mit den AF-Eingängen (6), (9), (11), (20), (21), (26) und T8

| | |
|---|---|
| **Vorhanden** | Für A₉ (m = 9, r = 44) liegt im Erkundungspaket `erkundung/steigung-150-31/lean/paket-a9-*` vieles in fester Größe vor (nachgerechnet an den Dateiköpfen): Rahmendimensionen, K″ = K′ ⊕ K^Ω, Θ bijektiv und die Werte von π auf Ω und Y (`RigidFrameA`, 386 Zeilen); das Zeilenmodell mit q, z, p, Tz, Nz, nahe (20) (`RigidRowD`, 838); Y-Blöcke mit K^Y = K″\|_Y ⊕ b₀K″\|_Y, nahe T8 (`RigidBlockD`, 654); Kontraktionen und blockskalare Operatoren (`RigidContractE`, 421); die Quotientenbasis von E/V, nahe A.10 (`RigidQuotF2`, 498). Zusammen etwa 2 800 Zeilen. Dazu im Hauptbaum `decomp_gen` (C = K′ ⊕ Z). |
| **Fehlt** | (a) Diese Teile mit m als Parameter oder für (10, 49) neu: \|Ω\| = 11, \|Y\| = 38, h* = 2, dim S = 19, dim E/V = 11. Die A₉-Dateien enthalten feste Zahlen (`Fin 44` kommt je Datei bis zu 57-mal vor, nachgerechnet per Textsuche). Zeichengleich portieren geht also nicht. (b) Die Normalform (10)–(12) und h_ω ≠ 0. Bei A₉ stützt sie sich auf den Diagonalzeugen (`RigidWitnessB`, `DiagWitness`, L = 17). Bei A₁₀ über F₂ ist L = 18, und den Zeugen gibt es nicht. Die Normalform muss nach AF §2.1 neu gebaut werden (hergeleitet aus §1 und der Gegenlesung A.4). (c) (6), (9) mit der rationalen Unabhängigkeit der zwei gemischten Relationen, (21) und (26). Für diese habe ich im A₉-Paket kein Gegenstück gefunden (Textsuche nach den Nummern ohne Treffer). (d) Restprofile (12): \|Ω\| = 11, U = 0, F^Ω = Z, J = HP₁ ⊕ G₀ mit q ≤ g + d. |
| **Zeilen / Sitzungen** | 2 500–5 000 / 3–7 |
| **Risiko** | **hoch, größter Baustein.** Die AF-Eingänge sind in der Gegenlesung zur Hälfte nur übernommen (A.4, A.6, A.7, A.8, A.10). Beim Formalisieren können Lücken auftauchen. Die Spanne ist breit, weil AF dicht geschrieben ist (816 Zeilen für drei Profile). Ich habe nur die Teile gelesen, die die Gegenlesung zitiert. |

### 2.5 Astras §§2–4 (Farben, Geradenlage, binäre Relationen)

| | |
|---|---|
| **Vorhanden** | nichts Spezifisches. Allgemein nutzbar: Mathlib-Lineare-Algebra, `Matrix.det_fin_two`, die Blockoperatoren aus `RigidContractE`. |
| **Fehlt** | §2: Farben, Rückführung auf binäre Argumente (BJBᵀ = det(B)J), Quotientenklasse bis auf Determinante, Unabhängigkeit der h je Gerade, Ausschluss von L = 17. Über F₂ fällt L = 17 aber schon mit Lemma F weg (§1.3). Diesen Teil braucht der Lean-Weg also nicht. §3: Zerlegung X_P = ⊕_c X_{P,c} mit dem Sonderfall β = ∞ (Antigravity), (6,6,7), das Geradenlage-Lemma nur für Fano-Punkte (Antigravity), Träger und Aufspannen. §4: ΣD_c = W, Rang 10, zwei binäre Relationen, Inzidenzrang 4 über F, Verkleben auf vier Geraden, die quadratische Form verschwindet auf vier Geraden und damit überall, die Alternierung, lokale Kerne der Dimension 2, lokaler Farbtest. |
| **Zeilen / Sitzungen** | 1 500–3 000 / 3–5 |
| **Risiko** | mittel. Zwei Leser fanden keinen falschen Schritt, nur zwei schließbare Präzisierungen (übernommen). In Lean teuer sind die projektive Geometrie von PG(2,2) innerhalb von A_L(F₂³) über F und der Schluss „quadratische Form null auf vier Geraden ⇒ null“, der F unendlich braucht. Billig wird es, wenn man alles in Koordinaten über `Fin 3 → ZMod 2` ablegt und über eine feste Einbettung nach F hebt. |

### 2.6 Endliche Fano-Aussage per `decide`

| | |
|---|---|
| **Vorhanden** | `decide +kernel` hat Vorbilder in `lean/YangBounds/PappusHopcroftKerr.lean` (Z. 56, 81, 111, nachgerechnet). Die Suche ist klein: Mit Pruning hat Astras Suchbaum Ebenen der Größe 28, 588, 2 100, 3 024, 756, 672, 336, 0 (übernommen aus `run.log`, von Antigravity und der Opus-Gegenlesung nachgerechnet). |
| **Fehlt** | (a) Die Kodierung: 7 Geraden, Rangvektoren (3⁷ = 2 187, davon 35 gültige), Farbbijektionen und Farbtest als entscheidbares Prädikat über `Fin 7`. (b) Ein Satz „kein Rangvektor besteht den Farbtest“ per `decide +kernel` über eine Suche mit Pruning, nicht über alle 28 · 6⁷ Belegungen ohne Pruning. (c) Die Brücke von den Objekten aus 2.5 (Λ, r_n, Farbpaare) zu diesem Prädikat. Nach der Opus-Gegenlesung (2.6) reicht der Farbtest allein, Punktbudget und §5 entfallen. |
| **Zeilen / Sitzungen** | 300–800 / ½–1 |
| **Risiko** | klein bis mittel. Die Kernauswertung muss in die Zeitgrenze passen. Fällt sie heraus, hilft die Symmetrie von GL₃(F₂): ein Dreieck genügt, 6⁷ = 279 936 Punktpaarbelegungen mit Pruning bis 0 bei Tiefe 7 (übernommen, Antigravity). Dann kommt ein kleiner Symmetriesatz dazu. `native_decide` scheidet aus, denn es fügt ein Axiom hinzu. |

### 2.7 Summe

| Baustein | Zeilen | Sitzungen |
|---|---|---|
| 2.0 Hülle (Binarität im Rahmen, Profile, ≤ 50, Endsatz) | 510–1 120 | 1–2 |
| 2.1 Lemma F, κ ≠ 0 | 400–900 | 1–2 |
| 2.2 + 2.3 C₁₀, Diagonalschritt | 150–400 | ½–1 |
| 2.4 A-Rahmen | 2 500–5 000 | 3–7 |
| 2.5 Astra §§2–4 | 1 500–3 000 | 3–5 |
| 2.6 Fano `decide` | 300–800 | ½–1 |
| **Formalisierung** | **etwa 5 400–11 200** | **etwa 9–18** |
| Stufenablauf (Portierung, Aussagen-Abgleich, Literaturwache, Schlusslauf, Nacharbeit), wie bei A₉ | – | 4–6 |
| **Gesamt allein** | | **etwa 13–24** |

(gerechnet aus den Zeilen, die Zeilen selbst hergeleitet)

**Reihenfolge (hergeleitet).** 2.0 (Binarität) → 2.1 → 2.2/2.3 ergibt schon „über F₂ ist jeder 49er ein A₁₀ mit L = 18“. Das ist ein sinnvolles Tor nach 3 bis 5 Sitzungen. 2.6 kann jederzeit parallel laufen. Erst danach lohnen sich 2.4 und 2.5.

---

## 3. Frage 3: Was A₁₁ und A₁₂ über F₂ teilen würden

Stand nach `opus-binaerer-schritt-m10-12.md` (übernommen): Über F₂ bleiben A₁₁ (L = 18) und E₁₁ bei m = 11, A₁₂ (L = 18) und C₁₂ bei m = 12.

| Baustein | geteilt? | Begründung |
|---|---|---|
| 2.0 Binarität im Rahmen | ja, unverändert | hängt nicht von m ab |
| 2.0 Profilliste | nein | je m eine eigene Liste, kurz (100–200 Zeilen) |
| 2.0 Obergrenze 55 bzw. 60 | fast | Muster wie bei 50 |
| 2.1 Lemma F, F1–F4 | ja, unverändert | Der Schritt benutzt m nur über dim J = m (übernommen, binärer Schritt, Kurzantwort 1) |
| 2.2 C₁₀ | Muster ja | dasselbe Argument tötet D₁₁ und F₁₁ (3n = 12 > m, übernommen, Restprofile §2). B₁₂ braucht L = 24 > 23, also 2.3. |
| 2.3 Diagonalschritt | ja | `triangle_witness` gilt für jedes m, der Verbindungssatz ebenso |
| 2.4 A-Rahmen | ja, **wenn mit m als Parameter gebaut** | \|Ω\| = m + 1, h* = m − 8. AF behandelt m = 9, 10, 11 gemeinsam (übernommen, Titel von AF). Bei A₁₁ offen: (9), weil die rationale Unabhängigkeit nicht automatisch gilt, und h_ω ≠ 0 (j = 2) (übernommen, Gegenlesung Teil 2, Punkt 2). |
| 2.5 Astra §3 (Farbzerlegung) | wahrscheinlich | hängt an binären Y-Punkten, (9)/(26) und \|Ω\| ≤ 3w_c − d_c (vermutet in der Gegenlesung). Die Zahlen verschieben sich. |
| 2.5 Astra §4, 2.6 Fano | Maschine ja, Aussage nein | neue Rangvektoren und ein neuer endlicher Test je Profil |
| E₁₁, C₁₂ | nein | eigene Profile mit d = 1, s = 0. Den Prosaweg gibt es noch nicht (ChatGPT-Auftrag läuft). |

**Hergeleitet.** Wenn Codex A₁₁ und A₁₂ mit derselben Maschine ausschließt und ChatGPT E₁₁ und C₁₂, dann kostet jedes weitere m grob ein Drittel bis die Hälfte von m = 10, sofern 2.4 bis 2.6 mit m als Parameter gebaut sind. Der Rest sind die Profile E₁₁ und C₁₂, deren Kosten ich ohne Prosa nicht schätzen kann. Wer A₁₀ formalisiert, sollte also von Anfang an m als Parameter nehmen. In der festen Größe 10 wäre es billiger, aber nicht wiederverwendbar. Mehraufwand etwa 10–20 % (Schätzung).

---

## 4. Frage 4: Zuschnitt einer Einreichung

| Zuschnitt | Aufwand | Risiko | Bemerkung |
|---|---|---|---|
| **(a) A₉ allein** | 4–6 Sitzungen (übernommen, `opus-machbarkeit-a9-plus-zwei.md` A.5) | **niedrig beim Bau**: Das Paket baut heute ohne `sorry` (übernommen, ebenda A.2). Der Inhalt der Kette A–N hat keinen Status. | fertig vorbereitet. Wartet auf nichts. |
| **(b) A₉ und R_F₂(⟨3,2,10⟩) = 50** | 4–6 für A₉, dazu 9–18 Formalisierung und 1–2 für die zweite Aussage im Ablauf: **etwa 14–26** | **mittel bis hoch**: A-Rahmen (2.4) und Binarität im Rahmen (2.0). Die AF-Eingänge haben je einen oder zwei Leser. Die Formalisierung kann Lücken aufdecken. | Zwei verschiedene Aussagen: A₉ über jedem Körper, ⟨3,2,10⟩ nur über F₂. Eine gemeinsame Aussagen-Datei mit zwei Sätzen geht nach dem Muster von Stufe 15. A₉ würde aber um die ganze F₂-Arbeit verzögert. |
| **(c) später auch m = 11, 12 über F₂** | (b) und je m etwa ⅓–½ von m = 10, dazu E₁₁ und C₁₂: **grob 22–40**, unsicher | **hoch**: Für A₁₁ fehlt (9), für E₁₁ und C₁₂ der Prosaweg. Nichts davon ist gegengelesen. | heute nicht planbar. Erst nach den Berichten von Codex und ChatGPT. |

(hergeleitet, Schätzungen. Die A₉-Zahlen sind übernommen.)

**Empfehlung (hergeleitet).**

1. **A₉ als eigene Einreichung, sobald Justus sie freigibt.** Sie ist bereit, und eine Bündelung bringt ihr nichts. Die Untergrenze 45 über jedem Körper ist eine andere Art Aussage als 50 nur über F₂.
2. **Die F₂-Kette in der Erkundung in Etappen**, wie das Paket `paket-stapleton`, mit m als Parameter:
   - Etappe 1 (3–5 Sitzungen): 2.0, 2.1, 2.2/2.3 und 2.6. **Tor:** Der Lean-Satz „über F₂ ist jeder Algorithmus der Länge 49 für ⟨3,2,10⟩ ein A₁₀ mit L = 18“ baut ohne `sorry`. Schon das ersetzt die übernommene Kopplung und den Teil 1a der Kette durch Lean.
   - Etappe 2 (6–12 Sitzungen): 2.4 und 2.5. Erst danach eine Stufe für Portierung und Prüfung.
3. **Bündeln nur am Ende.** Ist die F₂-Kette fertig, bevor A₉ eingereicht ist, kann man beide zusammen einreichen. Sonst wird ⟨3,2,10⟩ über F₂ ein eigener Eintrag, eventuell zusammen mit m = 11 und 12.

Die Entscheidung trifft Justus.

---

## Gelesen, Offenlegung, Verbrauch

**Gelesen.** `CLAUDE.md` (eingeblendet), der Auftrag. Ganz gelesen: `opus-gegenlesung-f2-kette.md`, `antigravity-gegenlesung-farben.md`, `opus-machbarkeit-a9-plus-zwei.md`. In Teilen: `chatgpt-restprofile-9-11.md` §2 und §2.1, `opus-binaerer-schritt-m10-12.md` (Kurzantwort, Tabelle, §1), `codex-astra-a10-f2-aufzaehlung.md` §§2–4, `auftrag-codex-astra-a11-a12-f2.md` und die Abschnittsköpfe von `chatgpt-a-familie-9-11.md`. Lean, Quelltext: `SlopeSixteen.lean` (Z. 505–620), `SlopeSixteenCharTwoClose.lean` (Z. 1–480, 900–912), `SlopePureReturn.lean` (Kopf, `brentU_jDiag_on_Om`), `SlopeSixtyThreeCharTwo.lean` (Z. 90–140), `SlopeFiberK52.lean` (Z. 155–215, 296–310), `SlopeHasse.lean` (Z. 478–495), `SlopeQuadratic.lean` (Z. 30–60), `SlopeFifteen.lean` (Z. 1170–1185), `SlopeFrame.lean` (Z. 130–160), `K327Defs.lean` (`FiberProp`, `J30`), `Upper3x2x9.lean` (Kopf und Schluss). Dazu Satzköpfe per Textsuche in `SlopeRestProfiles.lean`, `SlopeGrowth.lean`, `Upper3x2x6/7.lean` und in den Paketen `paket-11` und `paket-a9-*` (Dateiköpfe, Abschnittsköpfe, Zählung von `Fin 44`). `versuche/` habe ich nicht durchsucht: Der Auftrag ist eine Schätzung, kein Ansatz. `STATUS.md`, `LOG.md`, `pruefvermerke/` und `archiv/` habe ich nicht gelesen.

**Programme.** Ich habe `profile_m10.py` aus `opus-gegenlesung-f2-kette/` nicht neu ausgeführt, sondern seine abgelegte Ausgabe `lauf.txt` gelesen. Darauf habe ich einen eigenen Filter in Python angewandt (d = 0 ⇒ s = 0, s ≤ 3g + 6d). Ergebnis: 18 Tupel, siehe 2.0. Er liegt nicht im Repo, weil er nur diese eine Zeile hat.

**Offenlegung.** Die Gegenlesung der Kette, der binäre Schritt und die A₉-Machbarkeit stammen vom selben Modell wie ich. Ihre Zahlen habe ich als übernommen gekennzeichnet. Ihre Urteile habe ich nicht als Beleg benutzt. Den Abgleich in §1 habe ich selbst am Quelltext gemacht. Aus dem Projektgedächtnis war nichts eingeblendet.

**Verbrauch.** Eine Claude-Code-Sitzung, keine Subagenten, keine Fremdmodell-Anfragen, kein Lean-Bau. Ein Python-Filter unter einer Sekunde.
