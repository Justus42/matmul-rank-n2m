Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung der Werkzeuge für Korang drei bei A₉ (KD und ST, Charakteristik 2)

Gegenstand: KD = `erkundung/char2-allgemein/claude/chatgpt-a9-korang-drei.md`, ST = `erkundung/char2-allgemein/claude/chatgpt-a9-schlupftraeger.md`. Auftrag: `erkundung/char2-allgemein/claude/auftrag-opus-gegenlesung-a9-kd-st.md`. Weitere Kürzel: KV = `claude/chatgpt-a9-korang-vier.md`, OKV = `claude/opus-gegenlesung-a9-korang-vier.md`, PR = `claude/chatgpt-a9-profile.md`, OPR = `claude/opus-gegenlesung-a9-profile.md`, DQ = `chatgpt-a9-uomega7-defektgerade.md`.

## Übersicht

| Kontrollpunkt | Urteil | Korrektur oder fehlender Satz |
|---|---|---|
| 1. (KD1), (KD3), (KD4) | trägt | Keine Korrektur in der Sache. (KD1) hängt allein an (A2) für δ = 3, also an der Gleichheit in (F9) über (F10) (OPR §4). (KD4) folgt direkt aus (KD1): A_l h_L ∈ I_β wegen Blocktreue und π₀A_l h_L = π_l h_L = λ l(R_L) R_L⊗ν_L. Das gilt für jedes l ∈ R_L^⊥, auch am Fernpunkt. (KD3) ist für (KD4) entbehrlich und wird erst in (KD9) gebraucht. Ergänzen: Bei t_L = 0 ist L stets Fehlergerade. |
| 2. (KD6), (KD8) | trägt | Keine Korrektur. Die Dreipunktaussage ist (C16) für beliebige Vektoren aus V_∞. (KD7) folgt direkt aus (C12) und [A_n, M(β)] = 0. (C21) ist dessen Einschränkung auf K, kein zusätzlicher Eingang. Schranke und Tabelle (KD8) stimmen. |
| 3. (KD9) | trägt | Keine Korrektur. Ergänzen: Jeder B-Lift von ι_β(u) liegt von selbst in 𝒦_β, weil 𝒦_β = B⁻¹(ι_β(U′)). Rang 10 − m_β + e_β, alle vier Tabellenwerte stimmen. |
| 4. (KD10), (KD11) | trägt | Begründungslücke in (KD10): I_β ⊆ ker 𝓛_β braucht außer H_β ⊥ π₀I_β die Invarianz A_f I_β ⊆ I_β (Blocktreue). Die Aussage stimmt. (KD11) trägt für ε_β = 0 und 1. Der Frobenius-Schritt ist echt **Char 2**. |
| 5. (KD14) | trägt | Keine Korrektur. Die Monomzählung ist charakteristikfrei. **Char 2** geht über ν = n^[2] und die Annihilatorform (βχ,χ) ein. Die Abbildung χ ↦ Kubikkoeffizienten hat Rang 9 über GF(2) (Anhang). |
| 6. (ST3), (ST7), (ST8) | trägt | Keine Korrektur. Zusatz aus (ST7): Ein tatsächlicher Einer-Zielblock R hat G_R ≠ F w_L. Ist h_R ≠ 0, so gilt G_R = F(λρ²ν_L + w_L). Im Zweig N ist außerdem keine defekte Gerade parallel zu J. |

**hergeleitet (Prosa)** — Gesamturteil: Die sechs Kontrollpunkte tragen unter den übernommenen Eingängen. Ich habe keinen Rechen- oder Schlussfehler gefunden. Die Korrekturen betreffen eine Begründungslücke in (KD10), überflüssige Umwege und Zitate. Eine Aussage musste ich nicht ändern. Tragend sind vor allem drei Eingänge. Erstens (A2) für δ = 3, das (KD1) und (KD9) liefert. Zweitens die Blocktreue von T und N mit π_l = π₀A_l (DQ C3). Drittens (C12) mit A_{n_L}z_L = s_Lk. Alles Weitere ist lineare Algebra in der direkten Blocksumme. Die Reichweite endet bei diesen Eingängen; diese Gegenlesung prüft sie nicht erneut.

## 0. Lesestand und Offenlegung

**übernommen (Quelle)** — Gelesen auf `main` bei `817caf11acad1a2debf78f5a49f3d1c612455a24`:

| Datei | Blob | Umfang |
|---|---|---|
| `CLAUDE.md` | `1152cc52` | ganz (eingeblendet) |
| `erkundung/char2-allgemein/claude/auftrag-opus-gegenlesung-a9-kd-st.md` | `7acb2ff7` | ganz |
| `erkundung/char2-allgemein/claude/chatgpt-a9-korang-drei.md` | `4ba21022` | ganz |
| `erkundung/char2-allgemein/claude/chatgpt-a9-schlupftraeger.md` | `144c1f6c` | ganz, auch §2 und Anhang A |
| `erkundung/char2-allgemein/claude/chatgpt-a9-korang-vier.md` | `c0e690ef` | ganz |
| `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-korang-vier.md` | `975440b2` | ganz |
| `erkundung/char2-allgemein/claude/chatgpt-a9-profile.md` | `eed492cf` | Zeilen 1–170: §0–§5 und Anfang des Anhangs |
| `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-profile.md` | `902d275e` | Zeilen 1–150: Übersicht bis §6 und Anfang des Anhangs |
| `erkundung/char2-allgemein/chatgpt-a9-uomega7-defektgerade.md` | `d4f2451e` | §0–§6 |

**hergeleitet (Prosa)** — Offenlegung: In ST habe ich §2 und Anhang A mitgelesen, weil sie in derselben Ausgabe standen. Für die Kontrollpunkte habe ich sie nicht gebraucht. In PR und OPR habe ich über §1–§4 hinaus Teile von §5, §6 und des Anhangs gesehen, ohne sie als Eingang zu benutzen. Ein Verzeichnislisting von `claude/` zeigte Dateinamen `pruefung-*`. Keine davon wurde geöffnet. Beim Prüfen der Ablage habe ich versehentlich die Überschrift von Abschnitt 5 in `PROTOKOLL.md` und dessen ersten Satz angezeigt. Das ist kein Eingang dieser Gegenlesung. `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md` und die Übergaben habe ich nicht geöffnet. Sichtbar war die Betreffzeile des letzten Merge-Commits auf `main`; ich habe sie nicht benutzt. Kein Fremdmodell, kein Subagent. Ein Rechenblock: `python3 -I -B` mit sympy 1.14.0, für den Block installiert, Laufzeit unter einer Sekunde. Code und Rohausgabe stehen im Anhang.

**übernommen (Quelle)** — Bezeichnungen wie KD §0. V = ⊕_P X_P, dim V = 17, X_P = P²⊗G_P, P₀ = 1, G_P ⊆ (P^[2])^⊥, d_P ∈ {1,2}. π₀: V → W surjektiv, V_∞ = ker π₀, B = (π₀, π₀T, π₀N), D = ker B = Fk. M(x) = x²I + xT + N, E_β = ker M(β), I_β = im M(β), H_β = (π₀I_β)^⊥. A_l = Σ_P l(P) pr_P, π_l = π₀A_l (DQ C3). Ω-Rahmen mit a_{L,0} = 1, R_L = βa_L + b_L, t_L = R_{L,0} = β + b_{L,0}, c_{L,i} = b_{L,i} + a_{L,i}b_{L,0}, h_L = M(β)z_L. 𝒦_β = ⟨βv_L + ẑ_L⟩ + D, ι_β(q,p) = (q, βq+p, βp). Hier stets δ_β = 3, m_β = 9 + ε_β, q_β = 11 − m_β, e_β = dim(D∩E_β).

## 1. Kontrollpunkt 1: (KD1), (KD3), (KD4)

**übernommen (Quelle)** — PR (A2) mit der Ergänzung OPR §4: dim(𝒦_β∩E_β) = m_β − δ_β. PR §1, (F8): M(β)𝒦_β ⊆ V_∞. OKV §1/§2: z_L + b_{L,0}v_L + ẑ_L ∈ D, (A_i − a_iI)z_L + c_iv_L ∈ D, und B(z_L + t_Lv_L) = ι_β(q_L,p_L).

**hergeleitet (Prosa)** — (KD1): Nach der Rangformel ist dim I_β = 17 − m_β. Ferner ist dim π₀I_β = 9 − δ_β = 6, also dim(I_β∩V_∞) = 11 − m_β. Andererseits ist dim Q_β = dim 𝒦_β − dim(𝒦_β∩E_β) = 8 − (m_β − 3) = 11 − m_β. Mit (F8) folgt Q_β ⊆ I_β∩V_∞ bei gleicher Dimension, also Gleichheit. Richtig. Dafür wird nur (A2) für δ = 3 gebraucht. (A2) braucht seinerseits die Gleichheit in (F9), also (F10) (OPR §4). Halbeinfachheit wird für dim I_β nicht gebraucht.

**hergeleitet (Prosa)** — (KD3): Addition von z + b₀v + ẑ ∈ D und βv + ẑ ∈ 𝒦_β gibt z + tv ∈ 𝒦_β. **Char 2:** 2ẑ = 0. Setze u_i = t(A_i − a_iI)z + c_iz. Modulo D ist t(A_i − a_iI)z ≡ tc_iv. **Char 2:** −tc_iv = tc_iv. Also u_i ≡ c_i(z + tv) mod D, und wegen D ⊆ 𝒦_β gilt u_i ∈ 𝒦_β. Es wird weder durch c_i noch durch t geteilt. Blocktreue gibt M(β)u_i = (tA_i + (c_i + ta_i)I)h. **Char 2:** c_i + ta_i = b_i + a_ib₀ + βa_i + b₀a_i = R_i (Anhang). Also (tA_i + R_iI)h ∈ Q_β. Richtig, auch für t = 0 oder c_i = 0.

**hergeleitet (Prosa)** — (KD4) über (KD3): Für l_i(P) = tP_i + R_iP₀ ist A_{l_i} = tA_i + R_iI und l_i(R) = tR_i + R_it = 0, wegen R₀ = t (**Char 2**). Die 2×2-Minoren der Koeffizientenmatrix von (l₁; l₂) sind tR₂, tR₁ und t² (Anhang). Also bilden l₁, l₂ genau für t ≠ 0 eine Basis von R^⊥, und (KD4) folgt aus der Linearität von l ↦ A_l.

**hergeleitet (Prosa)** — (KD4) direkt, einheitlich auch am Fernpunkt: Für jedes l gilt A_lh = M(β)A_lz ∈ I_β, weil A_l mit T und N vertauscht. Ferner ist π₀A_lh = π_lh = λ l(R) R⊗ν, Kontraktion des ersten Faktors von λR⊗R⊗ν. Für l ∈ R^⊥ verschwindet das. Also A_lh ∈ I_β∩V_∞ = Q_β nach (KD1). Das ist die „direkte Kontrolle“ in KD §1.1. Sie ist die kürzere Begründung, deckt t = 0 mit ab und braucht (KD3) nicht. (KD3) bleibt nötig, weil es in (KD9) den Fehler modulo Fg_β als c_if_β(q_L,p_L) bestimmt (Kontrollpunkt 3).

**hergeleitet (Prosa)** — Fernpunkt t = 0: π₀h = λR₀R⊗ν = 0, also h ∈ Q_β. Wegen h ≠ 0 hat h nach §2 mindestens drei Trägerpunkte. Ergänzen: Eine Gerade mit t_L = 0 ist nie lokalisiert, also stets Fehlergerade. KD sagt das nur mittelbar („kein affiner Zielblock“).

**hergeleitet (Prosa)** — Lokalisierung und (KD5): Liegt λR⊗R⊗ν in einem einzigen X_P = P²⊗G_P, so folgt aus dem Vergleich der ersten Faktoren R ∝ P. Wegen P₀ = 1 ist dann t = R₀ ≠ 0. Ferner gilt h = pr_Ph = M_P(β)pr_Pz, also ν ∈ im M_P(β). Die Umkehrung über die direkte Blocksumme stimmt ebenfalls.

**Urteil: trägt.**

## 2. Kontrollpunkt 2: (KD6), (KD8)

**hergeleitet (Prosa)** — (KD6): F_L(l) = Σ_P l(P)h_P. Der Kern besteht aus den l ∈ R^⊥ mit l(P) = 0 für alle P ∈ S_L, ist also ⟨R, S_L⟩^⊥. Damit rk F_L = 2 − (3 − dim⟨R,S_L⟩) = dim⟨R,S_L⟩ − 1. Ein P ∈ S_L liegt genau dann im Träger von im F_L, wenn es ein l ∈ R^⊥ mit l(P) ≠ 0 gibt, also wenn P projektiv von R verschieden ist. Richtig, auch wenn [R] kein Y-Punkt ist oder im Unendlichen liegt.

**hergeleitet (Prosa)** — Drei Trägerpunkte: Für v = Σ P²⊗g_P ∈ V_∞ ist π₀v = Σ P⊗g_P = 0. Zwei verschiedene affine Punkte sind linear unabhängig, drei nichtkollineare ebenso. In beiden Fällen folgt g_P = 0 für alle P. Also hat jeder Vektor v ≠ 0 in V_∞, insbesondere in Q_β, mindestens drei Trägerpunkte. Ein genau dreipunktiger Träger ist kollinear. Das ist (C16), dort für k formuliert, hier für beliebige Vektoren aus V_∞. Richtig.

**hergeleitet (Prosa)** — Folgerungen in KD §1.2: Für (3,10) ist jede Fehlergerade vom Rang 1, mit im F_L = Q_β, also S_L∖{[R]} = Z_β auf einer Geraden J durch [R]. Für (3,9) mit zwei Trägergeraden J₁, J₂ und F_L(l_i) = q_i gilt: An den mindestens zwei Punkten von supp q₁ außerhalb J₂ ist h_P ≠ 0 und (q₂)_P = 0, also l₂(P) = 0. Daher ker l₂ = J₁ ∋ [R], ebenso J₂ ∋ [R]. Richtig.

**hergeleitet (Prosa)** — (KD7): Aus (C12) A_nz = s_Lk und [A_n, M(β)] = 0 folgt A_nh = s_LM(β)k = s_Lg_β, blockweise n(P)h_P = s_Lg_P. Für P ∉ L ist das die zweite Formel, auch für s_L = 0. (C21) bei (x,y) = (β,1) ist die Einschränkung dieser Gleichung auf K. Das Zitat „Spezialisierung von C21“ ist daher richtig, aber (C12) reicht. Nebenbei folgt supp g_β ⊆ K. Folgerungen: Für g_β = 0 ist jedes h_L inzident. Für g_β ≠ 0 ist jedes nichtdefekte h_L inzident. Eine defekte Gerade ist dann nicht lokalisiert, denn ein lokalisiertes h liegt in X_{[R]} mit n(R) = 0, hätte also A_nh = 0 ≠ s_Lg_β. Richtig.

**hergeleitet (Prosa)** — (KD8): Ist L inzident und nicht lokalisiert, so liegt ⟨R, S_L⟩ in ⟨a,b⟩, also rk F_L = 1. Die Fehlerlinie wird von u_L mit supp u_L = S_L∖{[R]} ⊆ L erzeugt, mit mindestens drei Punkten. L ist damit die einzige Trägergerade von u_L. Bei q_β + 1 solchen Geraden hat jedes u_L einen Trägerpunkt außerhalb der übrigen höchstens zwei Geraden, denn jede schneidet L in höchstens einem Punkt. Die u_L sind daher unabhängig, Widerspruch zu dim Q_β = q_β. Also höchstens q_β inzidente Fehlergeraden. Wegen D = Fk ist e_β = 1 gleichwertig mit g_β = 0. Für e_β = 1 sind alle zehn Geraden inzident, also N_β ≥ 10 − q_β. Für e_β = 0 sind die t defekten Geraden nicht lokalisiert und die übrigen inzident, also 10 − t − q_β ≤ N_β ≤ 10 − t. Tabellenwerte: (3,9) 8 bzw. 8 − t, (3,10) 9 bzw. 9 − t. Richtig. Ebenso der Absatz nach der Tabelle: Für (3,10), e_β = 0 liegt Z_β auf J, und ein nichtdefekter Fehler hat Z_β ⊆ L, also L = J.

**Urteil: trägt.**

## 3. Kontrollpunkt 3: (KD9)

**hergeleitet (Prosa)** — Wohldefiniert: B(𝒦_β) = ι_β(U′) und D ⊆ 𝒦_β, also 𝒦_β = B⁻¹(ι_β(U′)). Jeder B-Lift von ι_β(u) liegt daher von selbst in 𝒦_β. Zwei Lifts unterscheiden sich um ein Element von D = Fk, und M(β)k = g_β. Also ist f_β modulo Fg_β wohldefiniert. Linear ist es, wenn man die Lifts auf einer Basis von U′ wählt und linear fortsetzt. Surjektiv ist es, weil jedes w ∈ 𝒦_β Lift von ι_β⁻¹(Bw) ist.

**hergeleitet (Prosa)** — Kern: f_β(u) = 0 heißt M(β)w = cg_β für ein c, also w + ck ∈ E_β, also ι_β(u) ∈ B(E_β). Nach OPR §4 ist Π_β = ι_β⁻¹B(E_β), aufgespannt von den (q_s,p_s), s ∈ Y_β, weil Bz_s = ι_β(q_s,p_s) und die z_s eine Basis von E_β sind. Also ker f_β = U′∩Π_β. Das ist die Urbildrechnung (A2); 𝒦_β ⊆ E_β wird nirgends benutzt. Richtig.

**hergeleitet (Prosa)** — Rang: Nach (A2) ist dim(U′∩Π_β) = m_β − 3 − e_β, also rk f_β = 7 − (m_β − 3 − e_β) = 10 − m_β + e_β. Gegenprobe über die Surjektivität: dim Q_β/Fg_β = (11 − m_β) − (1 − e_β) = 10 − m_β + e_β. Tabelle:

| Klasse | e_β = 0 | e_β = 1 |
|---|---|---|
| (3,9) | Rang 1, Kern 6 | Rang 2, Kern 5 |
| (3,10) | Rang 0, Kern 7 | Rang 1, Kern 6 |

Stimmt mit KD überein. Beide Werte von e_β sind nach (E2) zulässig, denn b_β = max(0, 2δ + ε − 7) = 0.

**hergeleitet (Prosa)** — Kopplung an (KD3): Nach Kontrollpunkt 1 ist (tA_i + R_iI)h = M(β)u_i mit u_i ≡ c_i(z + tv) mod D und B(z + tv) = ι_β(q_L,p_L) (OKV Anhang). Also (tA_i + R_iI)h ≡ c_if_β(q_L,p_L) mod Fg_β. **Char 2:** Die Lifts werden mit Plus kombiniert. Für (3,10), e_β = 0 gibt das (tA_i + R_iI)h ∈ Fg_β, im Einklang mit (ST1).

**Urteil: trägt.**

## 4. Kontrollpunkt 4: (KD10), (KD11)

**übernommen (Quelle)** — PR (P1) mit OPR §3: Die m_β Formen P_s⊗ℓ_s, ℓ_s(χ) = χ(βq_s + p_s), haben Rang 3δ_β, spannen also (F³⊗H_β)* ≅ F³⊗H_β^* auf.

**hergeleitet (Prosa)** — Rang von 𝓛_β: Aus Bz_s = ι_β(q_s,p_s) folgt βq_s + p_s = π₀Tz_s = P_s⊗T_{P_s}h_s. Also 𝓛_β(Tz_s) = P_s⊗ℓ_s. Mit (P1) ist 𝓛_β surjektiv auf den neundimensionalen Raum, dim ker 𝓛_β = 8. Richtig.

**hergeleitet (Prosa)** — Begründungslücke: KD begründet I_β ⊆ ker 𝓛_β nur damit, dass H_β das kontrahierte Operatorbild annihiliert. Das reicht nicht. Die Paarung von 𝓛_β(v) mit f⊗χ ist Σ_P f(P)χ(P⊗g_P) = χ(π_fv) = χ(π₀A_fv). Erst wegen A_fI_β ⊆ I_β (Blocktreue) liegt π₀A_fv in π₀I_β und wird von χ ∈ H_β annihiliert. Mit diesem Satz stimmt die Inklusion. Wegen dim I_β = 17 − m_β = 8 − ε_β folgt dim(ker 𝓛_β/I_β) = ε_β. Richtig.

**hergeleitet (Prosa)** — Blockweise Folgerungen: ker 𝓛_β ∩ X_P = P²⊗ker η_{β,P} und ker 𝓛_β ⊇ ⊕_P P²⊗ker η_{β,P} ⊇ ⊕_P P²⊗J_{β,P} = I_β. Ferner ist dim ker 𝓛_β = Σ_P dim ker η_{β,P} plus die Relationsdimension der Bilder P⊗η_{β,P}(G_P). Bei (3,9) gilt überall Gleichheit, bei (3,10) ist die Summe der Überschüsse eins. Richtig.

**hergeleitet (Prosa)** — (KD11): Ein voller Bildblock hat d_P = 2 und J_P = G_P = (P^[2])^⊥, denn dieser Raum ist zweidimensional. Für nichtkollineare P₁, P₂, P₃ ist (P_j) eine Basis von F³. Die Summe ⊕_j P_j⊗G_{P_j} ist direkt, hat Dimension 6 und liegt in π₀I_β, ist also gleich π₀I_β. Für die Dualbasis f_j und χ_j(u⊗g) = f_j(u)(P_j^[2]·g) verschwindet χ_j auf P_k⊗G_{P_k}: für k ≠ j wegen f_j(P_k) = 0, für k = j wegen G_{P_j} ⊥ P_j^[2]. Die χ_j = f_j⊗P_j^[2] sind unabhängig, also eine Basis von H_β.

**hergeleitet (Prosa)** — Widerspruch: Θ = Σ_j f_j⊗χ_j ist ein nichtnulliges Element von (F³)*⊗H_β = (F³⊗H_β^*)*. Für jede Stelle s ∈ Y_β gilt ⟨Θ, P_s⊗ℓ_s⟩ = Σ_j f_j(P_s)²(P_j^[2]·T_{P_s}h_s). **Char 2:** Σ_j c_j²P_j^[2] = (Σ_j c_jP_j)^[2] koordinatenweise (Anhang). Mit c_j = f_j(P_s) ist das P_s^[2]·T_{P_s}h_s = 0, denn T_{P_s}h_s ∈ G_{P_s} ⊥ P_s^[2]. Θ annihiliert also alle P_s⊗ℓ_s, obwohl diese nach (P1) den Raum aufspannen. Das gilt für 9 wie für 10 Formen, also auch beim Schlupfträger. Richtig. In ungerader Charakteristik blieben die gemischten Terme 2c_jc_kP_jP_k stehen; der Schritt ist echt **Char 2**.

**hergeleitet (Prosa)** — Die anschließenden Aussagen in KD §2 stimmen ebenfalls. Vier kollineare volle Blöcke auf J enthielten vier unabhängige P_j²⊗n_J^[2] im dreidimensionalen Γ²(ker n_J)⊗Fn_J^[2]. Also b₂ ≤ 3. Drei kollineare volle Blöcke ergeben einen Vektor aus Q_β mit genau drei Trägerpunkten. Die Kapazitäten c(b₂) = 4, 7, 9 sind 10 − dim(ℓ₁⋯ℓ_{b₂}·S_{3−b₂}) (Anhang).

**Urteil: trägt**, mit dem ergänzten Satz zur A_f-Invarianz.

## 5. Kontrollpunkt 5: (KD14)

**übernommen (Quelle)** — PR §0 nach SÄ §0: (U′)^⊥ = ⊕_β {(βχ,χ) : χ ∈ H_β}, mit (βχ,χ)(q,p) = χ(βq + p).

**hergeleitet (Prosa)** — Sei χ ∈ H_β∩H_γ mit β ≠ γ. Dann gilt χ(βq_L + p_L) = χ(γq_L + p_L) = 0 für alle L. Die Summe gibt (β+γ)χ(q_L) = 0 (**Char 2**: Differenz gleich Summe), also χ(q_L) = χ(p_L) = 0. Wegen λ_L ≠ 0 folgt χ(a_L⊗ν_L) = χ(b_L⊗ν_L) = 0. Der Kovektor χ^ν(u) = χ(u⊗ν) verschwindet für ν = ν_L auf ⟨a_L,b_L⟩ = ker n_L, liegt also in Fn_L. Das heißt n_L ∧ χ^{ν_L} = 0. Mit χ_{jk} = χ(e_j⊗e_k) und ν = n^[2] ist die Komponente (i,j) die ternäre Kubik C_{ij}(n) = Σ_k χ_{jk}n_in_k² + Σ_k χ_{ik}n_jn_k². Das Vorzeichen spielt in Char 2 keine Rolle. C_{ij} verschwindet an den zehn Normalen, nach kubischer Unisolvenz identisch. Für i ≠ j sind die sechs Monome n_in_k², n_jn_k² verschieden (Anhang listet sie). Also verschwinden die Zeilen i und j von (χ_{jk}). Mit den Paaren (0,1) und (1,2) folgt χ = 0. Richtig. Die Gleichungen sind homogen in n; die Wahl des Repräsentanten der Normalen spielt keine Rolle.

**hergeleitet (Prosa)** — Zur Frage nach Char 2: Die Monomzählung selbst ist charakteristikfrei. Charakteristik 2 geht über ν_L = n_L^[2] (DQ C8) und die Form (βχ,χ) des Annihilators ein. Als unabhängige Gegenprobe hat die lineare Abbildung χ ↦ (Koeffizienten von C₀₁, C₀₂, C₁₂) Rang 9 über ℚ und über GF(2) (Anhang). Mit der Unisolvenz ist sie injektiv.

**hergeleitet (Prosa)** — (KD14): π₀I_β∩π₀I_γ = (H_β + H_γ)^⊥ hat Dimension 9 − 6 = 3. Zwei gemeinsame volle Bildblöcke P ≠ P′ gäben die vierdimensionale direkte Summe P⊗G_P ⊕ P′⊗G_{P′} darin. Widerspruch, also höchstens ein gemeinsamer voller Bildblock. Richtig. (KD15) stimmt ebenfalls: Der Schnitt zweier blocktreuer Räume zerfällt blockweise, und π₀ hat auf I_β∩I_γ den Kern Q_β∩Q_γ nach (KD1).

**Urteil: trägt.**

## 6. Kontrollpunkt 6: (ST3), (ST7), (ST8)

**übernommen (Quelle)** — Zweig von ST: (δ,m) = (3,10), e_β = 0, g = M(β)k ≠ 0, Q_β = Fg (ST1, aus (KD1) und Kontrollpunkt 3). Nach KD §1.3 liegt Z = supp g ⊆ K auf einer Geraden J, keine defekte Gerade ist J, und jedes defekte L hat [R_L] = L∩J. DQ (C7), (C13): V ⊆ ker tr, K∩L = ∅ für defektes L.

**hergeleitet (Prosa)** — (ST3): J enthält affine Y-Punkte, ist also nicht die Ferngerade. Sei U = ker j mit Basis A (A₀ = 1) und F_J (F_{J,0} = 0). Die symmetrischen Tensoren in U⊗U haben die Basis A⊗A, A⊗F_J + F_J⊗A, F_J⊗F_J. Jeder X_P mit P ∈ Z liegt in Γ²U⊗F³, also auch g. π₀ bildet α₁A²⊗w₁ + (A⊗F_J + F_J⊗A)⊗w₂ + F_J²⊗w₃ auf A⊗w₁ + F_J⊗w₂ ab. Das verschwindet genau für w₁ = w₂ = 0 (Anhang: Rang 6, Kern der Dimension 3). Also g = F_J²⊗w mit w ≠ 0. Jede Blockkomponente liegt in ker tr (C7), also tr g = F_J^[2]·w = 0. **Char 2** geht nur über (C7) ein. Richtig.

**hergeleitet (Prosa)** — (ST7): Nach (KD7) sind die Komponenten von h_L außerhalb L gleich (s_L/n_L(P))g_P, also genau auf Z nicht null. Wegen K∩L = ∅ ist O = pr_Kh_L = Σ_{P∈Z}(s_L/n_L(P))g_P ≠ 0. O liegt in Γ²U⊗F³, weil Z ⊆ J. Ferner ist π_{n_L}O = π₀A_{n_L}O = s_Lπ₀g = 0. Wegen der Symmetrie der ersten beiden Indizes folgt O ∈ Γ²(ker n_L)⊗F³; das Koordinatenargument von DQ §3.2 ist charakteristikfrei. Es gilt (U⊗U)∩(U′⊗U′) = (U∩U′)⊗(U∩U′), und U∩ker n_L = FR, weil L ≠ J. Also O = R²⊗w_L mit w_L ≠ 0, und die Spur gibt w_L ⊥ R^[2]. Ist R ein Y-Punkt mit d_R = 2, so ist X_R = R²⊗(R^[2])^⊥ ∋ O. Zugleich ist O ∈ X_K und R ∉ K, weil R ∈ L. Das widerspricht X_R∩X_K = 0. Also ist jeder tatsächliche Zielpunkt [R_L] = L∩J einer defekten Geraden ein Einerblock außerhalb K. Richtig.

**hergeleitet (Prosa)** — Zusatz, mit demselben Argument: Auch für d_R = 1 ist G_R ≠ Fw_L, sonst O ∈ X_R∩X_K. Im Zweig N ist das bereits (ST5), im Zweig T ist es eine neue Bedingung. Hat h_L bei R eine Komponente h_R ≠ 0, so gilt wegen S_L ⊆ Z ∪ {R} und R_L = ρR die Gleichung h_L = λρ²R²⊗ν_L = h_R + O. Also h_R = R²⊗(λρ²ν_L + w_L) (**Char 2**: Minus gleich Plus) und G_R = F(λρ²ν_L + w_L). Diese Gleichung legt den Einerblock fest; sie kann in (S16) von ST zusätzlich eingesetzt werden.

**hergeleitet (Prosa)** — (ST8): Im Zweig N ist g_P ∥ ν_J für alle P ∈ Z, also O ∈ Γ²U⊗Fν_J und w_L ∥ ν_J. Wegen S_L ⊆ Z ∪ {[R_L]} gilt: Ist [R_L] kein Y-Punkt oder verschwindet h dort, so ist h_L = O. Dann folgt λρ²R²⊗ν_L = R²⊗w_L, also ν_L ∥ ν_J. Nach der Frobenius-Injektivität (KV §1.3, OKV §4; **Char 2**) folgt n_L ∥ j, also L = J. Das widerspricht K∩L = ∅ und Z ⊆ K∩J. Also ist R = L∩J ein Y-Punkt, damit affin, mit h_R ≠ 0. Nach (ST7) ist d_R = 1 und R ∉ K. Aus h_R = M_R(β)pr_Rz ≠ 0 folgt r_R = 1. Wäre ν_L ∈ G_R, so läge h_L ganz in X_R und O = 0. Also ν_L ∉ G_R. Richtig. Folgerung: Im Zweig N ist L∩J für jede defekte Gerade affin, also ist keine defekte Gerade parallel zu J.

**offen** — Nicht nachgesehen habe ich (ST4)/(ST5), die nach dem Auftrag schon nachgerechnet sind, sowie §1.4 bis §2 und Anhang A von ST. Ebenso wenig die übernommenen Eingänge (A2), (F10), (P1), die Annihilatorzerlegung von (U′)^⊥, die kubische Unisolvenz und den SC/FE-Rahmen. Die Urteile oben sind konditional auf sie.

**Urteil: trägt.**

## Anhang: Rechenblock

Aufruf: `python3 -I -B -u kontrolle_kd_st.py` (sympy 1.14.0). Identitäten über ℤ[Symbole], reduziert mod 2; Ränge über ℚ und GF(2).

```python
# Symbolic checks for chatgpt-a9-korang-drei.md (KD) and chatgpt-a9-schlupftraeger.md (ST).
# Identities over Z[symbols], reduced mod 2; ranks over GF(2) and over Q.
from itertools import product
from sympy import symbols, Poly, expand, Matrix, GF, binomial
from sympy.polys.matrices import DomainMatrix

def mod2(e, gens):
    e = expand(e)
    if e == 0:
        return 0
    p = Poly(e, *gens)
    t = {m: c % 2 for m, c in p.terms() if c % 2}
    return Poly(t, *gens).as_expr() if t else 0

be, a1, a2, b0, b1, b2 = symbols('beta a1 a2 b0 b1 b2')
G = (be, a1, a2, b0, b1, b2)
a = [1, a1, a2]
b = [b0, b1, b2]
R = [be * a[i] + b[i] for i in range(3)]
t = be + b0

print("== (KD3): c_i + t a_i = R_i, l_i(R) = 0 for l_i(P) = t P_i + R_i P_0 ==")
for i in (1, 2):
    ci = b[i] + a[i] * b0
    li = [R[i], t if i == 1 else 0, t if i == 2 else 0]
    print(f"  i={i}: c_i + t a_i - R_i =", mod2(ci + t * a[i] - R[i], G),
          "; l_i(R) =", mod2(sum(li[k] * R[k] for k in range(3)), G))
print("  R_0 - t =", mod2(R[0] - t, G))
L = Matrix([[R[1], t, 0], [R[2], 0, t]])
print("  2x2 minors of (l_1; l_2):", [mod2(L.extract([0, 1], list(c)).det(), G)
                                     for c in ((0, 1), (0, 2), (1, 2))])

print("== (KD11): sum_j c_j^2 P_j^[2] = (sum_j c_j P_j)^[2] mod 2 ==")
c = symbols('c1:4')
Pj = [symbols(f'p{j}_0:3') for j in range(3)]
g = symbols('g0:3')
GG = tuple(c) + tuple(x for P in Pj for x in P) + tuple(g)
P = [sum(c[j] * Pj[j][k] for j in range(3)) for k in range(3)]
print("  coordinatewise:", [mod2(sum(c[j]**2 * Pj[j][k]**2 for j in range(3)) - P[k]**2, GG)
                            for k in range(3)])
lhs = sum(c[j]**2 * sum(Pj[j][k]**2 * g[k] for k in range(3)) for j in range(3))
rhs = sum(P[k]**2 * g[k] for k in range(3))
print("  sum_j f_j(P)^2 (P_j^[2].g) - P^[2].g =", mod2(lhs - rhs, GG))

print("== (KD14): chi -> coefficients of n_i chi^{n^[2]}_j + n_j chi^{n^[2]}_i ==")
n = symbols('n0:3')
X = symbols('x0:9')            # chi_{jk} = X[3j+k], chi(u (x) v) = sum chi_{jk} u_j v_k
chi = lambda j, k: X[3 * j + k]
cnu = [sum(chi(j, k) * n[k]**2 for k in range(3)) for j in range(3)]
mons = [m for m in product(range(4), repeat=3) if sum(m) == 3]
rows = []
for i, j in ((0, 1), (0, 2), (1, 2)):
    comp = Poly(expand(n[i] * cnu[j] + n[j] * cnu[i]), *n)
    used = sorted({m for m, _ in comp.terms()})
    print(f"  (i,j)=({i},{j}): {len(used)} distinct monomials:", used)
    for m in mons:
        coeff = comp.coeff_monomial(m)
        rows.append([Poly(coeff, *X).coeff_monomial(x) if coeff != 0 else 0 for x in X])
M = Matrix(rows)
print("  rank over Q:", M.rank(),
      "; rank over GF(2):", DomainMatrix.from_Matrix(M).convert_to(GF(2)).rank())

print("== (KD12): capacity c(b2) = 10 - dim(l_1...l_b2 * S_{3-b2}) ==")
print("  ", {b2_: 10 - binomial(5 - b2_, 2) for b2_ in (1, 2, 3)})

print("== (ST3): pi_0 on Gamma^2(U) (x) F^3, U = <A, F_J>, A_0 = 1, F_J0 = 0 ==")
A = [1] + list(symbols('A1:3'))
Fj = [0] + list(symbols('F1:3'))
w = [symbols(f'w{r}_0:3') for r in range(3)]
basis = [lambda i, j: A[i] * A[j], lambda i, j: A[i] * Fj[j] + Fj[i] * A[j], lambda i, j: Fj[i] * Fj[j]]
tensor = {(i, j, k): sum(basis[r](i, j) * w[r][k] for r in range(3)) for i, j, k in product(range(3), repeat=3)}
pi0 = [tensor[(0, j, k)] for j, k in product(range(3), repeat=2)]
WV = tuple(x for r in w for x in r)
J = Matrix([[Poly(expand(e), *WV).coeff_monomial(x) for x in WV] for e in pi0])
print("  rank of pi_0 on the 9-dim space:", J.rank(), "-> kernel dim", 9 - J.rank(),
      "; kernel vectors have w_0 = w_1 = 0:", all(v[:6, 0] == Matrix.zeros(6, 1) for v in J.nullspace()))
print("  trace of F_J (x) F_J (x) w equals F_J^[2].w:",
      expand(sum(Fj[i] * Fj[i] * w[2][i] for i in range(3)) - sum(Fj[i]**2 * w[2][i] for i in range(3))) == 0)
```

Rohausgabe:

```
== (KD3): c_i + t a_i = R_i, l_i(R) = 0 for l_i(P) = t P_i + R_i P_0 ==
  i=1: c_i + t a_i - R_i = 0 ; l_i(R) = 0
  i=2: c_i + t a_i - R_i = 0 ; l_i(R) = 0
  R_0 - t = 0
  2x2 minors of (l_1; l_2): [a2*b0*beta + a2*beta**2 + b0*b2 + b2*beta, a1*b0*beta + a1*beta**2 + b0*b1 + b1*beta, b0**2 + beta**2]
== (KD11): sum_j c_j^2 P_j^[2] = (sum_j c_j P_j)^[2] mod 2 ==
  coordinatewise: [0, 0, 0]
  sum_j f_j(P)^2 (P_j^[2].g) - P^[2].g = 0
== (KD14): chi -> coefficients of n_i chi^{n^[2]}_j + n_j chi^{n^[2]}_i ==
  (i,j)=(0,1): 6 distinct monomials: [(0, 1, 2), (0, 3, 0), (1, 0, 2), (1, 2, 0), (2, 1, 0), (3, 0, 0)]
  (i,j)=(0,2): 6 distinct monomials: [(0, 0, 3), (0, 2, 1), (1, 0, 2), (1, 2, 0), (2, 0, 1), (3, 0, 0)]
  (i,j)=(1,2): 6 distinct monomials: [(0, 0, 3), (0, 1, 2), (0, 2, 1), (0, 3, 0), (2, 0, 1), (2, 1, 0)]
  rank over Q: 9 ; rank over GF(2): 9
== (KD12): capacity c(b2) = 10 - dim(l_1...l_b2 * S_{3-b2}) ==
   {1: 4, 2: 7, 3: 9}
== (ST3): pi_0 on Gamma^2(U) (x) F^3, U = <A, F_J>, A_0 = 1, F_J0 = 0 ==
  rank of pi_0 on the 9-dim space: 6 -> kernel dim 3 ; kernel vectors have w_0 = w_1 = 0: True
  trace of F_J (x) F_J (x) w equals F_J^[2].w: True
```

**hergeleitet (Prosa)** — Lesehinweis: Die drei Minoren sind mod 2 gleich tR₂, tR₁ und t², mit t = β + b₀. Der Block prüft Identitäten und Ränge, nicht den Rahmen. (A2), (P1), die Annihilatorzerlegung und die Unisolvenz sind Eingänge und werden nicht nachgerechnet. Die Rangrechnung zu (ST3) ist generisch in den Symbolen A_i, F_i. Sie gilt für unabhängige A, F_J, wie die Herleitung in §6 zeigt.
