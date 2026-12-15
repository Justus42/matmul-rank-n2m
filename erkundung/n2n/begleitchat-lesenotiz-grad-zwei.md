Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz des Begleitchats: Polynommodell bei Grad 2 (ChatGPT) und Abgleich (Opus), 15.12.2026

Gelesen: `erkundung/n2n/chatgpt-grad-zwei.md` vollständig (Lesestand `1c22d317…`, Merge von #1190, existiert auf `main`). Zum Abgleich: die Zusammenfassung von `erkundung/n2n/opus-polynommodell-abgleich.md` (PR #1191).

## Was ChatGPT liefert

**übernommen (ChatGPT):** Keine Zerlegung von ⟨4,2,10⟩ mit 62 Produkten gefunden. Zwei Ansätze, dann Abbruch nach der Regel.

- Ansatz 1 (Lemma 1): Mit konstanter Identifikation J₀ von Sym² X mit Y ist das Modell nicht ergänzbar, in jeder Charakteristik. Eine bewegte linke Zeile gibt rechts drei unabhängige Funktionen μ, μz, μz², eine lineare Pencil hat nur zwei; ohne bewegte linke Zeilen faktorisiert die gemischte Familie und hat nach W höchstens Rang 20 statt 40.
- Ansatz 2 (beliebiges bewegtes J(z)): notwendige Bedingungen, kein Widerspruch.
  - Satz 2: Die gemischte Summe E(f) = d_f + c₀ b_f liegt im Ausgabekern 𝒦, und Θ(Σ xᵢ ⊗ fᵢ) = Σ qᵢ E(fᵢ) erfüllt 𝒲Θ = −id auf dem Syzygienraum L = ker(X ⊗ 𝒫₂ → 𝒫₃), dim L = 20.
  - (Q4): 20 ≤ dim 𝒲(P₄) + 3k ≤ 15 + 3k erzwingt k = 2, also 𝒦 = P + E(Y). Daraus (Q4+): 34 ≤ dim P₄ ≤ 35, 14 ≤ dim 𝒲(P₄) ≤ 15, höchstens eine Quartikrelation auf der Punktliste, 𝒦 ⊄ P₄.
  - Beispiel: abgeschnittenes 4×4×4-Gitter mit 62 Punkten, unisolvent bis Grad 3, aber drei Quartiken verschwinden; fällt an (Q4+).
  - (Vel): mindestens 20 projektiv bewegte Punktklassen, auch relativ zu jeder gemeinsamen projektiven Bewegung.
  - (Exact62): Für einen konkreten Pencil-Kandidaten ist die Ergänzbarkeit genau rk N = 22 und rk [N | G] = 62; W ist dann eindeutig. Ein exakter linearer Filter, kein ausgeführter Fund.
- Offen nach ChatGPT: Der Fall dim P₄ = 35 mit zwei passenden Zusatzrichtungen ist nicht ausgeschlossen; das bewegte J(z) bleibt das Hindernis.

## Nachgerechnet

**hergeleitet (Begleitchat, im Kopf):**

- Lemma 1 trägt. Der Schritt „drei Funktionen μ, μz, μz² im Spann von {1, z}“ ist sauber; ohne bewegte linke Zeile liegt der gemischte Raum in c ⊙ ev(𝒫₃), Dimension höchstens 20.
- Satz 2 trägt: Aus (N4) mit q₀ = 1 folgt E(f) ∈ 𝒦; für ein Element von L verschwindet Σ qᵢ b_{fᵢ} punktweise, also bleibt nur −Σ xᵢ ⊗ fᵢ. Die Elemente qᵢ E(fᵢ) liegen in A ⊙ 𝒦.
- (Q4) und (Q4+) folgen daraus durch Zählen: A ⊙ P = ev(𝒫₄), dim 𝒫₄/𝒫₃ = 15, dim ker W = 62 − 40 = 22.
- (Exact62): rk N ≤ 22 folgt schon aus WN = 0. Neu ist nur, dass Gleichheit gelten muss (weil im N ganz 𝒦 enthält).

**gerechnet (Begleitchat, exakt über ℚ, sympy):** Gitter {0,…,3}³ ohne (3,3,3) und (3,3,2): 62 Punkte, Rang der Auswertung von 𝒫₃ gleich 20, von 𝒫₄ gleich 32 (< 34). Multiplikation 𝒫₁ ⊗ 𝒫₂ → 𝒫₃ hat Rang 20, also dim L = 20. Beides wie im Text.

**offen (nicht nachgerechnet):**

- Die Äquivalenz (V) in §1 (Modellbedingung ⇔ quadratische Veronese-Auswertung über ein gemeinsames J(z)) ist als „hergeleitet“ markiert, aber nicht bewiesen. Ansatz 2 hängt an der Normierung, die (V) liefert. Erster Punkt für eine Gegenlesung.
- §3.4 (Vel) und die Formel cᵢ = ∂_z qᵢ + c₀ qᵢ bei bewegtem J(z): nicht Zeile für Zeile gelesen.
- §5: Dass im N nach Normierung ganz 𝒦 enthält, stützt sich auf §3.2 und eine Körpererweiterung; plausibel, nicht geprüft.

## Einordnung

- Opus (#1191) zeigt, dass das Modell keinen Eingang der vier n2n-Texte verletzt. Die fehlende Bedingung muss deshalb aus den Eingängen kommen, die das Modell nicht hat: W mit der Brent-Identität, die Ableitungsgleichungen (8) und (R), die starke Normalisierung und die z-Gestalt. ChatGPTs (Q4) ist genau eine solche Bedingung: Sie lebt von W und den Ableitungsdaten über die gemischte Summe E(f). Die beiden Berichte zeigen unabhängig auf dieselbe Stelle.
- Damit ist Grad 2 weder gefunden noch ausgeschlossen. Was neu ist: Die fehlende Bedingung hat jetzt eine erste konkrete Gestalt (Quartikbudget und Mischrang), und ein Teil der Punktlisten fällt.
- (Exact62) ist ein guter Filter für jeden späteren Kandidaten: exakte lineare Algebra, kein Suchen nach W.
- Keine Folgerung für Rangschranken. Kein Fund, also keine Prüfung und kein Abgleich mit Lille und Katalog nötig.

## Vorschlag

1. Gegenlesung durch ein Nicht-ChatGPT-Modell, Schwerpunkt (V) in §1 und die Normierung in §3.1, dann Satz 2 und (Q4).
2. Danach, falls (V) trägt: kleiner Auftrag, der den offenen Fall dim P₄ = 35 angreift (Punktliste mit genau einer Quartikrelation) und (Exact62) an einem strukturierten Kandidaten ausführt. Rechnung an Claude Code, Beweis getrennt.

## Nachtrag 15.12.2026: Gegenlesung durch Gemini 4 Neon (Antigravity)

Gelesen: `erkundung/n2n/antigravity-gegenlesung-grad-zwei.md` vollständig. Antigravity las nur Fable §3.6 und ChatGPT §1, §3.1, §3.2 am Lesestand `94f2cd53…` (lokal bytegleich geprüft).

**übernommen (Neon):**

- §1, Äquivalenz zu (V): **trägt mit Reparatur.** Die Hinrichtung (Fables Auswertungsstruktur ⇒ (V)) gilt in jeder Charakteristik, mit J = β⁻¹ ∘ m_𝒫 ∘ Sym² α und μ_t = v_t/u_t². Die Rückrichtung liefert nur den Auswertungsteil; für das volle Modell müssen die Unendlichkeit von F = K(z) (gemeinsames x₀), die kubische Nichtverschwindung (Rang 20 der kubischen Veronese-Auswertung) und die Kernbedingung aus (B4) dazukommen. Gegenbeispiel mit lauter Punkten (0, 0, 0) zeigt, dass (V) allein dim ev(𝒫₃) = 20 nicht erzwingt. Wichtig für Charakteristik 2: (V) ist bilinear in (x, x') gestellt; eine reine Quadratbedingung würde dort die gemischten Werte nicht festlegen.
- §3.1, (N4) aus (B4) und E(f) ∈ 𝒦: **trägt**, mit ausgeschriebenem 𝒲 = (id ⊗ ι_Y⁻¹) ∘ W ∘ D_{u⊙v}.
- §3.2, Satz 2 und k = 2: **trägt**; auch (Q4+) und (Qsym) rechnerisch konsistent.

**hergeleitet (Begleitchat):** Die Reparatur ist eine der Darstellung. Satz 2 und (Q4) leiten notwendige Bedingungen ab und brauchen nur die Hinrichtung samt dim P = 20, die ChatGPT in §1 schon mitführt. Die Kette (V) → Normierung → Satz 2 → (Q4) ist damit von einem Modell außerhalb von ChatGPT und Claude gelesen. Nicht gelesen: §2 (Lemma 1), §3.3 bis §5, insbesondere (Vel) und die Formel c_i = ∂_z q_i + c₀ q_i.

**Folgeauftrag:** `erkundung/n2n/auftrag-chatgpt-grad-zwei-vierte-gleichung.md` (die in Satz 2 ungenutzte vierte Gleichung gegen den Restfall).

## Nachtrag 15.12.2026: vierte Gleichung (ChatGPT)

Gelesen: `erkundung/n2n/chatgpt-grad-zwei-vierte-gleichung.md` vollständig (Lesestand `6374834e…`, Merge von #1197).

**übernommen (ChatGPT):** Kein Ausschluss und kein Restsystem; Abbruch nach Teilfrage 1. Neue notwendige Bedingungen:

- (E4): 𝒲(c_i ⊙ E(f)) = 𝒲(c_i ⊙ c₀ ⊙ b_f) für alle i, f, direkt aus der vierten Gleichung.
- (RE4): bei invertierbarem c₀ gilt rk E ≥ 5 und dim E(H_E) ≥ 3, H_E = ker(E mod P) mit dim 8.
- (S4), (Sy4): Die zweite Nullfamilie modulo P wird über zwei Abbildungen σ, τ: Sym³ X → 𝒦/P (Hasse-Koeffizienten) und den bewegten Rahmen H = J⁻¹J′ gesteuert; sie ist nicht frei wählbar.
- (Z2): Für eine generisch umgewählte zweite innere Richtung gilt 𝒦 = P + C ⊙ Δ = P + c₀ ⊙ Δ, mit dim(P ∩ C ⊙ Δ) = 18 und dim(P ∩ c₀ ⊙ Δ) = 8.
- Die Formel c_i = ∂_z q_i + c₀ q_i aus dem ersten Bericht ist jetzt bewiesen, auch bei bewegtem J(z); für die rechte Familie kommt der Zusatzterm −b_{Hf} hinzu (D).

**hergeleitet (Begleitchat, im Kopf):**

- §2 (Ableitungsformel) und §3 (E4, RE4) tragen. Die Zahl 10 in (RE4) folgt aus der gemischten Injektivität: C ⊙ b(H_E) hat Dimension 4 · 8 = 32, der Kern 22, also mindestens 10 Ausgaberichtungen; mit dim C = 4 folgt dim E(H_E) ≥ 3.
- §1: Für eine z-unabhängige normierende Richtung erweitert ChatGPT den Konstantenkörper (K_c). Das ist zulässig, weil eine Zerlegung über K auch über jeder Erweiterung eine ist; notwendige Bedingungen über K_c(z) gelten also auch für das ursprüngliche Problem.
- (Z2) ab §5 hängt an der Ersetzung J(z) → J(w) mit neuer Variable w und an Dimension 20 des umgewählten Nullproduktraums. Das ist der heikelste Schritt.

**offen (nicht nachgerechnet):** §4 (Hasse-Entwicklung, (H4), (Sy4)) und der Übergang J(z) → J(w) in §5.

**Einordnung:** Zwei Runden haben jetzt nur notwendige Bedingungen gebracht, jede scharf, aber keine schließt den Restfall. ChatGPT benennt selbst, was fehlt: ein Argument, das die Bedingungen über Produkte mit A (statt mit C) zu einem Widerspruch zwischen den beiden Zusatzrichtungen verdichtet. Vor einer dritten Runde: Gegenlesung von §4 und §5 (Auftrag `erkundung/n2n/auftrag-antigravity-gegenlesung-vierte-gleichung.md`).

## Nachtrag 15.12.2026: Gegenlesung der vierten Gleichung (Gemini 4 Neon)

Gelesen: `erkundung/n2n/antigravity-gegenlesung-vierte-gleichung.md` (PR #1202, Lesestand `c294ac58…`; erstmals von Antigravity selbst abgelegt).

**übernommen (Neon):** §4 trägt: (H4) folgt aus der Hasse-Entwicklung von T(z + t) über F[[t]], ohne Division durch ganze Zahlen, bei beliebig bewegtem J(z); (Sy4) folgt durch Aufsummieren über eine Produktsyzygie. §5 trägt: (Shift) für jedes λ; (Span2) für transzendentes λ über det(A₀ + λI) mit Leitkoeffizient 1; der Wechsel zu J(w) über den Körperisomorphismus z ↦ w, der die konstanten Koeffizienten festhält, gibt dim(C^(λ) ⊙ Δ^(λ)) = 20 und damit die Schnittdimension 18.

**hergeleitet (Begleitchat):** Die Lesung rechnet die Schritte nach, statt sie nur zu bestätigen. Damit sind (V), Normierung, Satz 2, (Q4), (S4), (Sy4) und (Z2) von einem Modell außerhalb von ChatGPT und Claude gelesen. §2 und §3 der vierten Gleichung (Ableitungsformel, (E4), (RE4)) hat der Begleitchat nachvollzogen; Lemma 1 und (Vel) bleiben ungelesen.

**Einordnung:** Die notwendigen Bedingungen stehen jetzt auf gelesenem Grund. Der Restfall bleibt offen. Nächster Schritt nach Absprache mit Justus: Codex mit Astra 6.3 (`erkundung/n2n/auftrag-codex-astra-grad-zwei.md`), Rechnung und Beweis, statt einer dritten Prosa-Runde.
