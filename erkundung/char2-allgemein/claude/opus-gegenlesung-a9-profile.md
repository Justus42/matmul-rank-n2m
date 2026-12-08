Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung von `chatgpt-a9-profile.md` (A₉, u_Ω = 7, Charakteristik 2)

Gegenstand: `erkundung/char2-allgemein/claude/chatgpt-a9-profile.md` (kurz PR). Auftrag: `erkundung/char2-allgemein/claude/auftrag-opus-gegenlesung-a9-profile.md`. Weitere Kürzel: SÄ = `chatgpt-a9-saettigung.md`, OG = `opus-gegenlesung-a9-saettigung.md`, F = `fable-a9-interpolation.md`, FA = `erkundung/chatgpt-forschungsanalyse-m9-11.md`, GG = `chatgpt-gegenlesung-fable-a9.md`, T = `chatgpt-a9-typ3.md`.

## Übersicht

| Kontrollpunkt | Urteil | Korrektur oder fehlender Satz |
|---|---|---|
| 1. (E1)/(E2), §1 | trägt | keine. Zusatz: Wegen dim D = 1 ist e_β = 1 gleichwertig mit K₂(β,1) = 0. Eine Klasse (4,12) erzwingt daher außerdem K_β ⊆ E_β, also Ψ_L(β,1) = 0 für alle L, und ρ ≤ 2. Der Schluss auf ρ = 1 bei zwei Klassen (4,12) ist richtig (**Char 2**: Tk = (β+γ)k, Nk = βγk) |
| 2. Modellierung, §3 | trägt | keine. Genau eine Klasse trägt ε = 1 nach (G5)/(G6). Eine gesättigte Klasse mit δ = 0 hätte m = 0. Die Einzelklasse (0,1) lassen (G5), (G6), (F11), (E1) und (P2) zu; „zugelassen“ heißt nur „nicht gestrichen“ |
| 3. (P1)/(P2), §2 | trägt | keine. Präzisierung: (G4) steht in GG für jedes χ ∈ H_β, also gilt (P1) für jedes δ_β. Die Punktschranke δ+ε greift nur bei δ = 1; für δ ≥ 2 ist die lokale Vielfachheit ohnehin ≤ dim G_P ≤ 2. Die Kontrollkonstruktion wird nur als Zahlenkontrolle gebraucht, nirgends als Modell; sie braucht einen hinreichend großen Körper |
| 4. (A2)/(A3), §4.1 | trägt | keine. Spaltengrade (3,…,3,2), Leitkoeffizientenmatrix I, Korang 2δ_β+ε_β und die exakte Faktorisierung vom Grad 23 nachgerechnet. In der Begründung von „Gleichheit in (F9)“ fehlt der Hinweis, dass die 34 Y-Paare F¹⁸ aufspannen (F10). Ohne ihn folgt die Gleichheit nicht |
| 5. (A1), §4.1 | trägt | keine. Kapazitätsargument für fremde Zielklassen richtig (Zahl der Ursprünge ≤ m_γ je Zielklasse γ). Die Zahlen der Tabelle §4.2 nachgerechnet |

**hergeleitet (Prosa)** — Gesamturteil: (E1), (E2), (P1), (P2), (A2) und (A3) tragen im gemeinsamen SC/FE-Rahmen und unter den übernommenen Eingängen (G1)–(G7), (F7)–(F12) und T8/T9. Ich habe keinen Rechen- oder Schlussfehler gefunden. Die Korrekturen betreffen Begründungslücken in der Darstellung, keine Aussage. Der Folgeauftrag kann auf diese Aussagen aufbauen. Ihre Belastbarkeit reicht nur so weit wie die übernommenen Eingänge; diese Gegenlesung prüft sie nicht erneut.

## 0. Lesestand und Offenlegung

**übernommen (Quelle)** — Gelesen auf `main` bei `8f5c4c20f19b9203ad856620edd891d0b1f36b3b`:

| Datei | Blob-SHA | Umfang |
|---|---|---|
| `CLAUDE.md` | `1152cc52` | ganz (eingeblendet) |
| `erkundung/char2-allgemein/claude/auftrag-opus-gegenlesung-a9-profile.md` | `6bbc7159` | ganz |
| `erkundung/char2-allgemein/claude/chatgpt-a9-profile.md` | `eed492cf` | ganz |
| `erkundung/char2-allgemein/claude/chatgpt-a9-saettigung.md` | `026c8970` | ganz (über §0–§3 hinaus auch §4–§5, im selben Leseaufruf) |
| `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-saettigung.md` | `e3460f4f` | ganz |
| `erkundung/char2-allgemein/claude/fable-a9-interpolation.md` | `b8ede3f5` | Einleitung, §1–§5 |
| `erkundung/chatgpt-forschungsanalyse-m9-11.md` | `53aa4071` | §4 |
| `erkundung/char2-allgemein/claude/chatgpt-a9-typ3.md` | `6da6e916` | §2.1 |
| `erkundung/char2-allgemein/claude/chatgpt-gegenlesung-fable-a9.md` | `5e6a8434` | Ende §1.4 bis Anfang §1.6, Formeln (G2)–(G7) |

**hergeleitet (Prosa)** — Offenlegung: GG steht nicht auf der Leseliste. Ich habe dort nur den Abschnitt mit (G2)–(G7) gelesen. Nur so ließ sich klären, ob (G4) für jedes χ ∈ H_β formuliert ist (Kontrollpunkt 3). `chatgpt-a9-uomega7-defektgerade.md` habe ich nicht geöffnet. Ein Verzeichnislisting von `erkundung/char2-allgemein/claude/` zeigte Dateinamen `pruefung-*`, darunter `pruefung-chatgpt-a9-profile.md` und `.py`. Keine davon wurde geöffnet, ebenso wenig `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md` und die Übergaben. Sichtbar waren die Betreffzeilen der letzten drei Commits auf `main`. Ich habe sie nicht als mathematischen Eingang benutzt. Kein Fremdmodell, kein Subagent. Ein Rechenblock mit `python3 -I -B` (sympy 1.14.0, für den Block installiert), Laufzeit unter einer Sekunde. Code und Rohausgabe stehen im Anhang.

**übernommen (Quelle)** — Bezeichnungen wie in PR §0 und SÄ §0: dim V = 17, V_∞ = ker π₀ (dim 8), B = (π₀, π₀T, π₀N), D = ker B = Fk, M(x) = x²I + xT + N, E_β = ker M(β), m_β = dim E_β, H_β = (im π₀M(β))^⊥, δ_β = dim H_β, ε_β = m_β − 3δ_β, e_β = dim(D∩E_β), Bv_L = (0,q_L,p_L), Bẑ_L = (q_L,p_L,0), Bz_s = ι_β(q_s,p_s) mit ι_β(q,p) = (q, βq+p, βp).

## 1. Kontrollpunkt 1: (E1)/(E2)

**hergeleitet (Prosa)** — dim K_β = 8: Für w_L = βv_L + ẑ_L ist Bw_L = ι_β(q_L,p_L) (F7 mit ξ = (β,1)). ι_β ist injektiv, denn q steht im ersten Eintrag und p = (βq+p) + βq. **Char 2:** Hier wird p über p = (βq+p) + βq zurückgewonnen; sonst mit Minuszeichen. B bildet span{w_L} + D auf ι_β(U′) ab, also auf einen Raum der Dimension 7. Der Kern dieser Einschränkung ist D. Also dim K_β = 8 und dim K_β/D = 7.

**hergeleitet (Prosa)** — M(β)K_β ⊆ V_∞: π₀M(β)w_L = β²·π₀w_L + β·π₀Tw_L + π₀Nw_L = β²q_L + β(βq_L+p_L) + βp_L. **Char 2:** Die Summe verschwindet, weil sich β²q_L und βp_L jeweils doppelt aufheben. Für k folgt die Aussage aus Bk = 0. Allgemeiner verschwindet π₀M(x)(xv_L+ẑ_L) koeffizientenweise als Polynom in x, nämlich x³·0 + x²(q+q) + x(p+p) + 0 (Anhang). Das braucht auch Kontrollpunkt 4.

**hergeleitet (Prosa)** — (E1): Es gilt dim im M(β) = 17 − m_β, weil die Begleitmatrix diagonalisierbar ist und ihr β-Eigenraum zu ker M(β) isomorph ist. Ferner ist dim π₀ im M(β) = 9 − δ_β, also dim(im M(β) ∩ V_∞) = 8 − m_β + δ_β. M(β) bildet K_β in diesen Raum ab, mit Kern K_β∩E_β. Daher dim(K_β∩E_β) ≥ m_β − δ_β. Die Abbildung K_β∩E_β → K_β/D hat Kern D∩E_β, denn D ⊆ K_β, und ihr Rang ist höchstens 7. Das gibt m_β − δ_β ≤ 7 + e_β mit e_β ≤ dim D = 1. Richtig.

**hergeleitet (Prosa)** — (E2): Die Begleitmatrix C(v,w) = (w, Nv+Tw) hat genau die Eigenvektoren (v,βv) mit v ∈ ker M(β); **Char 2:** ohne Vorzeichen. Für v ∈ D∩E_β liegen sie in D⊕D. Eigenvektoren zu verschiedenen Eigenwerten sind unabhängig, also Σe_β ≤ 2. Kürzer: Wegen dim D = 1 gilt e_β = 1 genau dann, wenn K₂(β,1) = M(β)k = 0. K₂(x,1) = x²k + xTk + Nk ist quadratisch mit Leitkoeffizient k ≠ 0 und hat höchstens zwei Wurzeln. Mit 2δ+ε = m−δ folgt b_β ≤ e_β ≤ 1 und Σb_β ≤ 2. Die Tabelle im Anhang zeigt: b > 0 genau bei (4,12) (b = 1), (4,13) (b = 2) und δ ≥ 5. Daraus folgen die Ausschlüsse in PR §1 und die Bedingung a ≤ 3: Schlupf mit δ = 3 gibt b = 0, mit δ = 4 gibt b = 2. Drei Klassen (4,12) brauchen Σδ ≥ 12. Die Summenschranke streicht also nichts Weiteres.

**hergeleitet (Prosa)** — Zwei Klassen (4,12) mit Werten β ≠ γ: Beide haben e = 1, also M(β)k = M(γ)k = 0. Die Differenz ist (β+γ)((β+γ)k + Tk) = 0 (Anhang). Also Tk = (β+γ)k und dann Nk = β²k + βTk = βγk. **Char 2:** Hier gilt β²+γ² = (β+γ)², und β²k + β²k verschwindet. In anderer Charakteristik stehen Minuszeichen, die Folgerung ρ = 1 bleibt. Damit ist ρ = dim⟨k,Tk,Nk⟩ = 1, und die beiden Werte sind genau die beiden Wurzeln von K₂. Richtig. Wie PR sagt, ist das eine Typbedingung, kein Ausschluss.

**hergeleitet (Prosa)** — Zusatz, für den Folgeauftrag nützlich: Bei einer Klasse (4,12) gibt (G3) dim(K_β∩E_β) = m−δ = 8 = dim K_β, also K_β ⊆ E_β. Dann ist M(β)K_β = 0, und damit Ψ_L(β,1) = 0 für alle L sowie K₂(β,1) = 0. Das steht schon in GG §1.5. **übernommen (Quelle)** — GG §1.5 (Tabelle) und T §2.1: Bei ρ = 3 hat K₂ keine Nullstelle, also gibt es dann keine Klasse (4,12). Nach T8/T9 trägt jeder Punkt von K = supp k eine β-Stelle, und m_β ≥ |K|.

**Urteil: trägt.**

## 2. Kontrollpunkt 2: Modellierung der Profile, §3

**hergeleitet (Prosa)** — Nach (G5) ist ε_β ≥ 0 ganzzahlig für jedes β, nach (G6) ist Σε_β = 1. Also hat genau eine Klasse ε = 1, alle anderen haben ε = 0. Die Summen laufen über tatsächliche Eigenwerte. Für einen Nichteigenwert ist M(β) invertierbar und δ_β = 0, die Summen ändern sich also nicht. Eine gesättigte Klasse mit δ = 0 hätte m = 0 und ist keine Klasse. Die gesättigten Klassen sind daher genau die Paare (d,3d) mit d ≥ 1. Der Schlupfträger ist (a,3a+1) mit a ≥ 0.

**hergeleitet (Prosa)** — Die Einzelklasse (0,1): (G5) und (G6) lassen sie zu, und GG §1.5 nennt sie ausdrücklich als Alternative. (F11) gibt δ = 0 für m ≤ 2, also verträglich. (E1) gibt 1 ≤ 7, (P2) gibt |I| ≤ 0 + 1. Nach (A2) gilt dann Π_β ⊆ U′. Keiner der Filter streicht sie. Sie ist richtig zugelassen, als Zahlentyp und nicht als realisierbar. Eine nicht gesättigte Klasse mit δ = 0 und m ≥ 2 hätte ε ≥ 2 und ist ausgeschlossen. Unendliche Eigenwerte treten nicht auf, weil die Begleitmatrix zum monischen x²I + xT + N gehört. Die Zuordnung (a;p) ↔ Profil ist bijektiv, denn der Schlupfträger ist eindeutig. Die Aufzählung selbst gehört nicht zum Auftrag.

**Urteil: trägt.**

## 3. Kontrollpunkt 3: (P1)/(P2), §2

**übernommen (Quelle)** — GG (G4): Für jedes χ ∈ H_β und jedes X ∈ F^{3×2} gilt XY_χ = Σ_{s∈Y_β} ⟨P_s, X(1,β)ᵀ⟩ f_{β,χ}(q_s,p_s) Γ_s mit f_{β,χ}(q,p) = χ(βq+p) und XY_χ = (X(1,β)ᵀ)⊗χ. GG lässt χ danach ausdrücklich durch ganz H_β laufen.

**hergeleitet (Prosa)** — (P1): Setze u = X(1,β)ᵀ. u durchläuft ganz F³. Mit ℓ_s(χ) = χ(βq_s+p_s), linear in χ, ist das genau (P1), für jedes δ_β und nicht nur für δ = 1. **Char 2:** Für z_s = P²⊗h gilt βq_s + p_s = P⊗T_Ph (S3). Die lokale Schranke unten braucht davon nur βq_s + p_s ∈ P⊗G_P, und das gilt in jeder Charakteristik.

**hergeleitet (Prosa)** — (P2): Die Abbildung F³⊗H_β → F^{Y_β}, u⊗χ ↦ (P_s(u)ℓ_s(χ))_s, gefolgt von e_s ↦ Γ_s, ist die Inklusion F³⊗H_β ⊆ F³⊗(F⁹)*. Die erste Abbildung ist also injektiv. Ihre m_β Zeilen P_s⊗ℓ_s haben Rang genau 3δ_β. Für I ⊆ Y_β liegen die Zeilen aus I in span{P_s}⊗span{ℓ_s}, haben also Rang ≤ r_P(I)r_ℓ(I). Die übrigen Zeilen tragen höchstens m_β − |I| bei. Aus 3δ ≤ r_P r_ℓ + m − |I| folgt |I| ≤ r_P r_ℓ + ε. Richtig. Bei Sättigung bilden die 3δ Zeilen eine Basis, also ist kein ℓ_s null.

**hergeleitet (Prosa)** — Die einzelnen Schranken: Punkt: r_P = 1, r_ℓ ≤ δ, also ≤ δ+ε. Gerade: r_P ≤ 2, also ≤ 2δ+ε. Das ist (F11) in der Form max_G m_{β,G} ≤ m−δ. Lokal: ℓ_s(χ) = χ_P(T_Ph_s) hängt nur von χ_P|_{G_P} ab. Alle ℓ_s am Punkt P liegen daher im Bild von G_P → H_β*, also r_ℓ(I) ≤ dim G_P. Alle drei sind richtig. Präzisierung: Wegen der Halbeinfachheit trägt ein Block ohnehin höchstens dim G_P ≤ 2 Stellen derselben Klasse. Die Punktschranke δ+ε schneidet deshalb nur bei δ = 1. Für δ ≥ 2 sind Punkt- und lokale Schranke wirkungslos, nur die Geraden- und Ebenenteilmengen zählen. Gesättigte Dreierklasse: Punktschranke 1 und Geradenschranke 2 geben drei verschiedene, nichtkollineare Punkte, wie S1. Für δ = 0 ist H_β = 0, alle ℓ_s = 0 und |I| ≤ ε = 1. Richtig.

**hergeleitet (Prosa)** — Kontrollkonstruktion: Die Klassen haben höchstens 12 Stellen, daher gehören die Plätze i und i+17 zu verschiedenen Klassen. Jede Klasse hat also höchstens eine Stelle pro Punkt. Liegen die 17 Punkte in allgemeiner Lage, so sind die drei Punkte jeder Dreiergruppe unabhängig. Die Zeilen P_s⊗e_j haben Rang 3δ, und (P2) folgt dann von selbst, weil (P2) eine Folge des Gesamtrangs ist. Die Konstruktion braucht 17 Punkte ohne drei kollineare, also einen genügend großen Körper. PR sagt „unendlich“; das genügt. Gebrauch: PR §2, Absatz **offen**, nennt sie ausdrücklich kein SC/FE-Modell. §4 und §5 benutzen sie nicht als Modell, und in §5 dient sie nur der Aussage, dass (P2) numerisch nichts streicht. **Ja, sie wird nur als Zahlenkontrolle gebraucht.** Sie realisiert weder ein gemeinsames H_β noch h_s, T, N, k oder die Ω-Gleichungen. Über kleinen Körpern sagt sie nichts.

**Urteil: trägt.**

## 4. Kontrollpunkt 4: (A2)/(A3), §4.1

**hergeleitet (Prosa)** — Basis: Bv_j = (0,q_j,p_j) sind für sieben Ω-Paare, die U′ aufspannen, unabhängig. Bk = 0 und dim V_∞ = 8, also ist (v₁,…,v₇,k) eine Basis von V_∞. Spalten: Ψ_j(x) = x³v_j + x²(Tv_j + ẑ_j) + x(Nv_j + Tẑ_j) + Nẑ_j. Nach Kontrollpunkt 1 liegt jeder Koeffizient in V_∞ (**Char 2**). K₂(x,1) = x²k + xTk + Nk, und k, Tk, Nk ∈ V_∞ wegen Bk = 0. Spaltengrade (3,…,3,2), Leitkoeffizienten v_j bzw. k, Leitkoeffizientenmatrix also I. Eine spaltenreduzierte Polynommatrix mit invertierbarer Leitkoeffizientenmatrix hat Determinante vom Grad Σ Spaltengrade, mit Leitkoeffizient det I. Also ist det Dmat monisch vom Grad 7·3 + 2 = 23 (Spielzeugkontrolle im Anhang). Richtig.

**hergeleitet (Prosa)** — (A2): Die Abbildung E_β → F¹⁸, e ↦ ι_β⁻¹(Be), sendet z_s auf (q_s,p_s). Ihr Bild ist Π_β, ihr Kern E_β∩D, also dim Π_β = m_β − e_β. Weiter gilt e ∈ K_β genau dann, wenn Be ∈ B(K_β) = ι_β(U′), denn D ⊆ K_β. Also ist K_β∩E_β genau das Urbild von Π_β∩U′. Gleichheit in (F9): Die Bilder Q_β = (Π_β+U′)/U′ haben dim Q_β ≤ δ_β. **Sie spannen F¹⁸/U′ auf, weil die 34 Y-Paare F¹⁸ aufspannen (F10).** Aus 11 ≤ Σ dim Q_β ≤ Σδ_β = 11 folgt dim Q_β = δ_β für jede Klasse. PR nennt nur „Gleichheit der Korangsumme mit dim(F¹⁸/U′)“; der fett gesetzte Schritt fehlt dort als Begründung und ist zu ergänzen. Damit gilt dim(Π_β∩U′) = m−e−δ und dim(K_β∩E_β) = m−δ. Das sind (A2) und (G3).

**hergeleitet (Prosa)** — Korang: Die Spalten von Dmat(β) sind M(β) angewandt auf eine Basis von K_β, denn die sieben βv_j + ẑ_j und k spannen K_β. Also ist der Korang dim(K_β∩E_β) = m_β − δ_β = 2δ_β + ε_β, auch für δ = 0: dort ist er 1. (A3): Bei Korang r macht eine konstante invertierbare Spaltenoperation r Spalten von Dmat(β) zu null. Diese Spalten von Dmat(x) sind dann durch (x+β) teilbar, also (x+β)^r | det. Die (x+β) zu verschiedenen β sind teilerfremd. Die Summe der Koränge ist Σ(2δ+ε) = 22 + 1 = 23 = Grad. Beide Seiten sind monisch, also gilt det Dmat = ∏_β(x+β)^{2δ_β+ε_β} = (x+β_*)∏_β(x+β)^{2δ_β}. Das gilt in allen Fällen, auch wenn der Schlupf bei a ≥ 1 liegt (Exponent 2a+1) oder bei (0,1). Ableitung: **Char 2:** ((x+β_*)S²)′ = S² + 2(x+β_*)SS′ = S² mit S = ∏(x+β)^{δ_β} (Anhang). Richtig. Die Korangmultimengen der fünf Profile in §4.2 stimmen (Anhang).

**hergeleitet (Prosa)** — Die Bemerkung in PR, dass (A3) mit allen 83 Profilen verträglich ist, stimmt trivial, denn Σ(2δ+ε) = 23 für jedes Profil. (A3) ist ein Test für Kandidaten, kein Filter auf Zahlentypen. Die Wahl der sieben Paare ändert det Dmat nicht, weil beide Seiten monisch sind und die Faktorisierung erzwungen ist.

**Urteil: trägt** (Begründung von „Gleichheit in (F9)“ um (F10) ergänzen).

## 5. Kontrollpunkt 5: (A1), nachrangig

**hergeleitet (Prosa)** — Ursprünge: Jede Stelle einer guten (1,3)-Klasse an P ≠ Q hat eine gemeinsame Zeile, Typ I oder II, und damit einen lokalen Partner γ = β+t ≠ β an P (SÄ §3.2, OG §6). Höchstens vier Stellen liegen an Q. Es gibt also mindestens 3(n−b) − 4 Ursprünge. (S15) ist eine Aussage je Klasse und braucht das Profil 10×(1,3)+1×(1,4) nicht. Deshalb gilt sie für jede gute (1,3)-Klasse in jedem Profil. Zwei gute Klassen können sich bei P ≠ Q nicht gegenseitig als Partner dienen, sonst g_β(P) = g_γ(P) = 0, also P = Q. Richtig.

**hergeleitet (Prosa)** — Ziele: Eine nichtgute (1,3)-Klasse hat an einer nichtgemeinsamen Zeile kein Ziel, also höchstens 2 Zielplätze. Für eine andere Zielklasse γ am Block P: Bei lokaler γ-Vielfachheit 1 ist die linke Nullzeile von M_P(γ) eindimensional. Die Zeile η des Ursprungs liegt darin, und ihr T-Eigenwert legt β = γ + t fest. Also höchstens ein Ursprung. Bei Vielfachheit 2 ist dim G_P = 2, der Block hat vier Stellen, und höchstens zwei sind Ursprünge. In beiden Fällen ist die Zahl der Ursprünge, die γ an P treffen, höchstens m_{γ,P}. Summiert über P sind es höchstens m_γ, über alle anderen Klassen höchstens R. Jeder Ursprung hat genau eine Zielklasse. Damit gilt 3(n−b) − 4 ≤ 2b + R, und mit R = 34 − 3n folgt b ≥ ⌈(6n−38)/5⌉, ohne Q-Block b ≥ ⌈(6n−34)/5⌉. Richtig.

**hergeleitet (Prosa)** — Rang X₀ = 1: Jede gute Klasse hat einen Punkt außerhalb Q₀, dort einen Ursprung mit Partner β₀ und damit ein eigenes Ziel in β₀. Also gibt es höchstens m_{β₀} ≤ M_max gute Klassen, und b ≥ n − M_max. Richtig, wenn auch grob. Ist β₀ selbst eine (1,3)-Klasse, wird die Schranke schärfer (OG §7). Die Tabelle in §4.2 (n, R, b) ist nachgerechnet, einmal über die Formel und einmal direkt über die Ungleichung (Anhang): I 6/7; 8, II 4/4; 3, III 2/3; 2, IV 4/4; 2, V 1/2; 1. Sie stimmt. Die Zahl ⌈b/4⌉ der Typ-III-Blöcke folgt wie in OG §6.

**Urteil: trägt.**

## 6. Tragweite für den Folgeauftrag (δ_β ≥ 2)

**hergeleitet (Prosa)** — Was der Folgeauftrag ohne weiteren Nachweis benutzen kann, unter den übernommenen Eingängen:

- (E1)/(E2): Für gesättigte Klassen mit δ ≤ 3 gibt es keine lokale Schranke. Eine Klasse (4,12) erzwingt K₂(β,1) = 0, K_β ⊆ E_β, Ψ_L(β,1) = 0 für alle L und ρ ≤ 2. Zwei Klassen (4,12) erzwingen ρ = 1, und dann sind sie die beiden Wurzeln von K₂. Mit T8/T9 trägt jeder Punkt von K eine Stelle jeder Wurzelklasse.
- (P1)/(P2): Für eine gesättigte Klasse ist {P_s⊗ℓ_s} eine Basis von (F³⊗H_β)*, und auf jeder Geraden liegen höchstens 2δ Stellen. Für δ ≥ 2 sind nur Geraden- und Ebenenteilmengen wirksam, keine Punktschranke.
- (A2)/(A3): Für jede Klasse gilt dim(Π_β∩U′) = 3δ_β + ε_β − δ_β − e_β = 2δ_β + ε_β − e_β. Dmat(β) hat Korang 2δ_β + ε_β, und det Dmat = (x+β_*)∏(x+β)^{2δ_β}.

**offen** — Wie PR §4.3 sagt, schließt keines dieser Werkzeuge allein eine gesättigte Klasse mit δ ≥ 2 aus. Die Kopplung von H_β und den Produktbasen an (F12) und die Ω-Kubik bleibt der fehlende Schritt.

## Anhang: Code und Rohausgabe

Aufruf: `python3 -I -B kontrolle_profile.py` (sympy 1.14.0).

```python
# Symbolic checks for chatgpt-a9-profile.md (characteristic 2).
# Polynomial identities are computed over Z and reduced mod 2.
from itertools import product
from sympy import symbols, Poly, expand, Matrix, randMatrix, eye, zeros

def mod2(e, gens):
    p = Poly(expand(e), *gens)
    t = {m: c % 2 for m, c in p.terms() if c % 2}
    return Poly(t, *gens).as_expr() if t else 0

x, be, ga, bs, q, p = symbols('x beta gamma bstar q p')
G = (x, be, ga, bs, q, p)

print("== (E1)/(F8): pi0 M(x)(x v + zhat), components of B as scalars ==")
# B v = (pi0 v, pi0 T v, pi0 N v) = (0, q, p); B zhat = (q, p, 0)
Bv, Bz = (0, q, p), (q, p, 0)
coeffs = [Bv[0], Bv[1] + Bz[0], Bv[2] + Bz[1], Bz[2]]   # x^3, x^2, x^1, x^0
print("coefficients mod 2:", [mod2(c, G) for c in coeffs])
print("iota(q,p) = (q, beta q + p, beta p); recover p from 2nd entry: p = 2nd + beta*q (mod 2)")

print("== (E2): two roots of K2 force rho = 1 ==")
k = symbols('k')
Tk, Nk = (be + ga) * k, be * ga * k
print("beta^2 k + beta Tk + Nk =", mod2(be**2 * k + be * Tk + Nk, G + (k,)))
print("gamma^2 k + gamma Tk + Nk =", mod2(ga**2 * k + ga * Tk + Nk, G + (k,)))
# uniqueness: difference of the two equations is (beta+gamma)((beta+gamma)k + Tk)
T_, N_ = symbols('T_k N_k')
diff = (be**2 * k + be * T_ + N_) - (ga**2 * k + ga * T_ + N_)
print("difference + (beta+gamma)((beta+gamma)k + Tk) =",
      mod2(diff - (be + ga) * ((be + ga) * k + T_), G + (k, T_, N_)))

print("== (E2): local bound b = max(0, 2d+eps-7) ==")
for d in range(0, 6):
    for eps in (0, 1):
        print(f"  d={d} eps={eps} m={3*d+eps} b={max(0, 2*d+eps-7)}")

print("== (A3): derivative in char 2 ==")
c0, c1, c2 = symbols('c0 c1 c2')
S = (x + bs) * (x + c0)**2 * (x + c1) * (x + c2)**3
det = (x + bs) * S**2
print("det' + S^2 mod 2 =", mod2(det.diff(x) - S**2, (x, bs, c0, c1, c2)))

print("== (A3): column-reduced 3x3 toy, degrees (3,3,2), leading matrix I ==")
import random
random.seed(1)
def rpoly(deg, lead):
    return lead * x**deg + sum(random.randint(-3, 3) * x**i for i in range(deg))
Dm = Matrix(3, 3, lambda i, j: rpoly((3, 3, 2)[j], 1 if i == j else 0))
dp = Poly(expand(Dm.det()), x)
print("degree", dp.degree(), "leading coefficient", dp.LC())

print("== (A1) for profiles I-V ==")
def ceil_div(a, b):
    return -((-a) // b)
profiles = {
    "I":   [(0, 1)] + [(1, 3)] * 11,
    "II":  [(0, 1), (2, 6)] + [(1, 3)] * 9,
    "III": [(1, 4), (2, 6)] + [(1, 3)] * 8,
    "IV":  [(2, 7)] + [(1, 3)] * 9,
    "V":   [(0, 1), (2, 6), (2, 6)] + [(1, 3)] * 7,
}
for name, pr in profiles.items():
    assert sum(d for d, m in pr) == 11 and sum(m for d, m in pr) == 34
    n = sum(1 for c in pr if c == (1, 3)); R = 34 - 3 * n
    Mmax = max(m for d, m in pr)
    bQ = max(0, ceil_div(6 * n - 38, 5)); bnoQ = max(0, ceil_div(6 * n - 34, 5))
    # direct check against the unreduced inequality 3(n-b)-c <= 2b+R
    chk = (min(b for b in range(n + 1) if 3 * (n - b) - 4 <= 2 * b + R),
           min(b for b in range(n + 1) if 3 * (n - b) <= 2 * b + R))
    cor = sorted((2 * d + (m - 3 * d) for d, m in pr), reverse=True)
    print(f"  {name}: n={n} R={R} b>= {bQ}/{bnoQ} (direct {chk}); rank1: {max(0, n - Mmax)};"
          f" coranks sum={sum(cor)} multiset={cor}")
```

Rohausgabe:

```
== (E1)/(F8): pi0 M(x)(x v + zhat), components of B as scalars ==
coefficients mod 2: [0, 0, 0, 0]
iota(q,p) = (q, beta q + p, beta p); recover p from 2nd entry: p = 2nd + beta*q (mod 2)
== (E2): two roots of K2 force rho = 1 ==
beta^2 k + beta Tk + Nk = 0
gamma^2 k + gamma Tk + Nk = 0
difference + (beta+gamma)((beta+gamma)k + Tk) = 0
== (E2): local bound b = max(0, 2d+eps-7) ==
  d=0 eps=0 m=0 b=0
  d=0 eps=1 m=1 b=0
  d=1 eps=0 m=3 b=0
  d=1 eps=1 m=4 b=0
  d=2 eps=0 m=6 b=0
  d=2 eps=1 m=7 b=0
  d=3 eps=0 m=9 b=0
  d=3 eps=1 m=10 b=0
  d=4 eps=0 m=12 b=1
  d=4 eps=1 m=13 b=2
  d=5 eps=0 m=15 b=3
  d=5 eps=1 m=16 b=4
== (A3): derivative in char 2 ==
det' + S^2 mod 2 = 0
== (A3): column-reduced 3x3 toy, degrees (3,3,2), leading matrix I ==
degree 8 leading coefficient 1
== (A1) for profiles I-V ==
  I: n=11 R=1 b>= 6/7 (direct (6, 7)); rank1: 8; coranks sum=23 multiset=[2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 1]
  II: n=9 R=7 b>= 4/4 (direct (4, 4)); rank1: 3; coranks sum=23 multiset=[4, 2, 2, 2, 2, 2, 2, 2, 2, 2, 1]
  III: n=8 R=10 b>= 2/3 (direct (2, 3)); rank1: 2; coranks sum=23 multiset=[4, 3, 2, 2, 2, 2, 2, 2, 2, 2]
  IV: n=9 R=7 b>= 4/4 (direct (4, 4)); rank1: 2; coranks sum=23 multiset=[5, 2, 2, 2, 2, 2, 2, 2, 2, 2]
  V: n=7 R=13 b>= 1/2 (direct (1, 2)); rank1: 1; coranks sum=23 multiset=[4, 4, 2, 2, 2, 2, 2, 2, 2, 1]
```

**hergeleitet (Prosa)** — Lesehinweis: Der erste Block rechnet nur die Koeffizienten von π₀M(x)(xv+ẑ) aus den B-Komponenten nach, nicht den Rahmen selbst. Die Spielzeugdeterminante bestätigt den Gradsatz für spaltenreduzierte Matrizen an einem Beispiel über ℤ. Er ist charakteristikfrei.
