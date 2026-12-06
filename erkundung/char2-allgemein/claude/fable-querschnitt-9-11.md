Außerhalb der Stufen, ungeprüft, kein Status.

# Querschnitt der offenen Fälle m = 9, 10, 11 — Strukturkarte, Lemma-Kandidaten, Transfertest

> Einzelne Sitzung nach `erkundung/char2-allgemein/claude/auftrag-fable-querschnitt-9-11.md`. Kein Fall wird hier geschlossen. Alles Folgende ist Prosa oder Rechnerausgabe ohne Gegenlesung.

**übernommen (Quelle)** — Gelesen wurden nur Dateien, die der Auftrag nennt: `CLAUDE.md`, der Auftrag, `versuche/` (README, die drei `V-`Dateien, Köpfe einiger Rundendateien), `chatgpt-restprofile-9-11.md`, `chatgpt-a-familie-9-11.md` (§0–§3), `chatgpt-a9-uomega7-defektgerade.md`, `claude/fable-a9-interpolation.md`, `claude/chatgpt-gegenlesung-fable-a9.md` (ohne Anhang), `chatgpt-e11-deltaA-eins-gram.md`, `chatgpt-b10-b11-deltaA-zwei-gram.md`, `chatgpt-c16-char2-abschluss.md` (§0), `erkundung/steigung-150-31/quadratisch/claudecode-606-char2.md` und `chatgpt-gegenlesung-r43.md` (§0, §4–§6). Abweichung vom Auftrag: In `claudecode-606-char2.md` wurden neben §2.3 auch die Kurzfassung, §2.1, §2.2 und §3 gelesen. `PROTOKOLL.md`, `LOG.md`, `STATUS.md`, `erkundung/lage-n2m.md` und alle `pruefung-*.md` blieben ungeöffnet. Ins Projektgedächtnis wurde nichts geschrieben und nichts daraus eingeblendet. Keine Subagenten, keine Fremdmodelle.

**hergeleitet (Prosa)** — Verbrauch: drei Rechenblöcke, jeder unter einer Minute Laufzeit (Abzählung nach Gram-Überschuss; lineares Programm der Steigung; Kleinstfalltest über GF(2⁸)). Skripte und Rohausgaben stehen im Anhang. Zwei gescheiterte Ansätze liegen zusätzlich unter `versuche/V-Q1-diagonalkern-rang-drei.md` und `versuche/V-Q2-kleinstfall-strassen-bloecke.md`.

## 0. Kurzfassung

**hergeleitet (Prosa)** — Alle offenen Reste lassen sich in einer Sprache beschreiben: dem Paarraum 𝒟 = {(f,w) ∈ K′×K′ : w = b₀f auf Y} mit dim 𝒟 = Δ_A = r+|Ω|−6m und der Abbildung δ(f,w) = b₀f−w nach F^Ω. Die A-Familie ist der Fall 𝒟 = 0. Die Reste B₁₀, B₁₁, C₁₁, E₁₁ sind die Fälle, in denen 𝒟 klein, aber nicht null ist.

**hergeleitet (Prosa)** — Die Engstelle hat in beiden Gruppen dieselbe Gestalt. Solange die Ω-Stellen auf der maßgeblichen Seite linear unabhängig sind (γ-Seite: u = 0; β-Seite bei A₉: D = 0), gilt eine exakte Identität (Ratio-Sättigung beziehungsweise vollständige Inzidenz), und die vorhandenen Argumente schließen. Mit der ersten linearen Abhängigkeit auf Ω (u = 1 beziehungsweise D = Fk) gilt dieselbe Identität nur noch modulo einer Geraden (U beziehungsweise Fk), und über diese Gerade ist nur ihr Träger bekannt. Das ist die „nichtinzidente Kopplung“ bei A₉ und das „Scheitern der Sättigung an u = 1“ bei B₁₀/B₁₁ in einer Formulierung.

**hergeleitet (Prosa)** — Drei Kandidaten. K1 (Diagonalkern in Charakteristik 2): δ_T ≤ u + dim 𝒟₀ mit einem ausdrücklich beschriebenen Restkern 𝒟₀, dazu δ_T ≤ 2N−2; die erhoffte stärkere Schranke δ_T ≤ u+max(0,N−2) hängt an einem offenen Ausschluss von Rang-zwei-Tripeln. K2 (δ-Lemma): dim(c₁ℬ+c₂ℬ) + a″ ≤ Δ_A mit a″ = dim{f ∈ K′ : b₀f ∈ K′} ≥ max(R, a_b). K3 (Spektralbudget der A-Familie): 3u_Ω ≥ 2m+2 mit Schlupf 3u_Ω−2m−2; der Schritt, der das von A₉ auf A₁₀, A₁₁ überträgt, ist nur skizziert und offen.

**hergeleitet (Prosa)** — Wirkung. In der Abzählung der Hilfstupel verkleinert K2 alle vier positiven Reste geringfügig (in Charakteristik 2: B₁₀ 132→128, B₁₁ 368→360, C₁₁ 2163→2127, E₁₁ 383→378), K1 nur E₁₁ (383→365, bedingt 383→331). Kein Kandidat schließt einen Rest. In der Steigungsrechnung hat keiner der drei Kandidaten in der hergeleiteten Form eine Wirkung; die Ecke bei 402/83 bleibt. Die Empfindlichkeitsrechnung zeigt aber, wo ein Gewinn läge: Die Ecke sitzt bei u = 2d, d_Ω = q = d, ν = 0, also auf demselben Zweig „volle γ-Abhängigkeit auf Ω“, der bei B₁₀/B₁₁ als Δ_A = 4 offen ist.

## 1. Gemeinsame Sprache

**übernommen (Quelle)** — Rahmen und Bezeichnungen wie in `chatgpt-restprofile-9-11.md` §0: α_t = (a|b) mit a = (1,a₁,a₂), b = (b₀,b₁,b₂), c_i = b_i−a_ib₀, Ω die Rang-2-Stellen, Y die übrigen (dort b = b₀a). J = im Q, π(Qξ) = Pξ, K′ = ker Γ, S = JP₁, C = K′P₁, H, W, ψ(j) = (π(j)+b₀j)|Ω, E = ker ψ|H, ℬ = ψ(H), B = dim ℬ, N = n−B, U = K′∩F^Ω, u = dim U, J³₀, Θ(j) = Σb_ij_i, Z = Θ(J³₀), u_B(j) = Σa_iπ(j_i)−Θ(j), w_B(j) = Σb_iπ(j_i), gerichtete Fehler u_i, w_i mit b₀u_i(h)−w_i(h) = c_iψ(h). Aus den Gram-Dateien: Δ_A = r+|Ω|−6m = g+u+d_Ω+q und ker Y_A ≅ 𝒟.

**hergeleitet (Prosa)** — Aus den Brent-Gleichungen liest man für j ∈ J ab: a_ij ∈ K′, b_iπ(j) ∈ K′ und a_iπ(j)−b_ij ∈ K′ (i = 0,1,2). Daraus folgen alle hier benutzten Zugehörigkeiten: u_B(j), w_B(j) ∈ K′ für j ∈ J³, und für j ∈ J³₀ gilt auf Y wegen b = b₀a und Σa_ij_i = 0 die Gleichung w_B(j) = b₀u_B(j). Also (u_B(j), w_B(j)) ∈ 𝒟.

**hergeleitet (Prosa)** — Zwei Zählungen auf Ω stehen nebeneinander. Auf der γ-Seite ist u = dim(ker Γ ∩ F^Ω) = |Ω| − rk{γ_ω : ω ∈ Ω}, also die Zahl der linearen Abhängigkeiten unter den γ-Matrizen der Ω-Stellen. Auf der β-Seite ist bei A₉ die Größe u_Ω der Rang der gepaarten Ω-Zeilen (q_ω,p_ω), also |Ω|−u_Ω die Zahl der Abhängigkeiten unter den β-Matrizen der Ω-Stellen. Eine Symmetrie β↔γ wird nicht unterstellt, nur die Entsprechung der Rollen.

**hergeleitet (Prosa)** — Für die β-Seite gibt es eine J-Fassung. Setze J⁺ = J + (b₀−π)J + b₀π(J). Nach dem vorigen Absatz ist J⁺ ⊆ K′. Die Abbildung J³ → J⁺, (j₀,j₁,j₂) ↦ j₀+(b₀j₁−π(j₁))−b₀π(j₂), hat einen Kern 𝒩_J der Dimension 3m−dim J⁺. Bei r = 5m−1 ist dim K′ = 2m−1, also dim 𝒩_J = m+1+dim(K′/J⁺). Reine Elemente (β²χ, −βχ, χ) liegen genau dann in 𝒩_J, wenn (b₀−β)(π(χ)+βχ) = 0 gilt, also π(χ)+βχ auf der Faser b₀ = β getragen ist. Das entspricht der Form nach der Bedingung, die in der A₉-Gegenlesung den Raum H_β definiert. Der Dimension nach passt es zu A₉ (Σδ_β = 11 = m+1+dim D bei dim D = 1); die Gleichsetzung von (K′/J⁺)* mit dem dortigen Defektraum D = ker B habe ich nicht nachgerechnet.

## 2. Strukturkarte

### 2.1 Kenngrößen nebeneinander

**übernommen (Quelle)** — Profile (v,g,d,e,h*,n,s) und Ausschlüsse aus `chatgpt-restprofile-9-11.md`, `chatgpt-e11-deltaA-eins-gram.md`, `chatgpt-b10-b11-deltaA-zwei-gram.md` und der Tabelle des Auftrags. Die Spalten (k_H,L), u und Δ_A stammen aus der Abzählung im Anhang A.1 (Skript der Quelle, unverändert übernommen, nur nach Δ_A zerlegt).

| Rest | Profil | r, \|Ω\|, \|Y\| | Δ_A | u (γ-Abh.) | (k_H, L) | offen in |
|---|---|---|---|---|---|---|
| A₉ | (3,0,0,0,1,3,0) | 44, 10, 34 | 0 | 0 | (9,17) | Char. 2: u_Ω = 7 |
| A₁₀ | (3,0,0,0,2,3,0) | 49, 11, 38 | 0 | 0 | (9,17), (9,18) | beide |
| A₁₁ | (3,0,0,0,3,3,0) | 54, 12, 42 | 0 | 0 | (9,17), (9,18) | beide |
| B₁₀ | (3,0,1,0,0,4,1) | 49, 14–15, 35–34 | 3, 4 | 1, 2 | (8,13), (9,16) | Char. 2 |
| B₁₁ | (3,0,1,0,1,4,1) | 54, 15–16, 39–38 | 3, 4 | 1, 2 | (8,12), (8,13), (9,15), (9,16) | Char. 2 |
| C₁₁ | (3,1,1,0,0,5,2) | 54, 15–20, 39–34 | 3 … 8 | 0 … 4 | (9,14) | Char. 2 |
| E₁₁ | (4,0,1,0,0,4,0) | 54, 14–16, 40–38 | 2, 3, 4 | 0, 1, 2 | k_H = 7 … 11 | beide |

**hergeleitet (Prosa)** — Lesehilfe. Bei g = 0, d = 1 ist Δ_A = u+d_Ω+q ≤ u+2 und u ≤ d_Ω+q−ν. Die Abzählung zeigt für B₁₀ und B₁₁: Δ_A = 3 erzwingt u = 1, ν = 1, ℓ₀ = 1; Δ_A = 4 erzwingt u = 2, ν = 0, ℓ₀ = 0. Bei E₁₁ gilt dasselbe für u und ℓ₀, nur ist bei Δ_A = 3 auch ν = 0 möglich, und bei Δ_A = 2 kommen u = 0 und u = 1 vor. Die Wachstumspaare der A-Zeilen gelten für Charakteristik 2 (dort L ≥ 17). In C₁₁ (g = 1) reicht Δ_A bis 8 und u bis 4; kein Hilfstupel hat Δ_A ≤ 2. In der A-Familie ist d = g = 0, daher verschwinden alle Richtungs- und Brent-Fehler (P11 der Quelle), es ist U = 0, Z = F^Ω, ρ_J = |Ω| = m+1 und k_H = 9; bei A₉ ist also HP₁ = J, bei A₁₀ und A₁₁ hat HP₁ in J die Kodimension 1 beziehungsweise 2.

### 2.2 Welche Ungleichung nicht reicht, und um wie viel

**übernommen (Quelle)** — A₉. Die Kapazitätsrechnung der Defektgeraden-Datei braucht bei vollständiger Inzidenz 30 Markierungen und hat höchstens 29; daher D ≠ 0 und u_Ω ≤ 7. Das Spektralbudget der Gegenlesung lautet Σδ_β = 11, m_β ≥ 3δ_β, Σm_β = 34, also Σε_β = 1 mit ε_β = m_β−3δ_β. Offen sind bei u_Ω = 7: ρ = 1 mit mindestens zwei defekten Geraden, darunter eine reguläre; ρ = 2 und ρ = 3 mit nicht kollinearem Träger K von k.

**hergeleitet (Prosa)** — A₉ in einer Zahl: Beide Budgets verfehlen den Abschluss um genau eins (29 gegen 30 Markierungen ohne Defekt; 34 gegen 33 Y-Stellen im Spektrum). Der Defekt D = Fk ist eindimensional und nimmt genau diesen Schlupf auf.

**übernommen (Quelle)** — B₁₀, B₁₁. Bei Δ_A = 2 ist u = 0, d_Ω = q = 1, ε = ν = q_Y = 2 und (B,R) ∈ {(1,1),(2,0)}. Dann ist der Fehlerraum genau c_λℬ (Ratio-Sättigung), die gemischte Koszul-Identität und der Lift auf W greifen, der Fall fällt. Das Sättigungslemma der Restprofil-Datei (§5.1) verlangt ν = 0, U_S = U, 1 ≤ u ≤ 2 und B+R = 2u.

**hergeleitet (Prosa)** — B₁₀, B₁₁ nach der Abzählung. Bei Δ_A = 3 ist stets ν = 1; die Voraussetzung ν = 0 des Sättigungslemmas fehlt also immer, nicht nur gelegentlich. Der Schlupf Δ_A−(B+R) ist 0 oder 1 (B₁₀: je 32 Tupel; B₁₁: 64 und 96). Bei Δ_A = 4 ist ν = 0 und u = 2, aber B+R ≤ 3 < 2u; der Schlupf ist 1 oder 2, nie 0. Das Sättigungslemma verfehlt Δ_A = 4 also um mindestens eins in B+R, und Δ_A = 3 um die Voraussetzung ν = 0.

**hergeleitet (Prosa)** — C₁₁. Einziges Wachstumspaar (k_H,L) = (9,14), also dim K₂(H) = 30−14 = 16 bei n = 5, s = 2. Die Tupel verteilen sich auf Δ_A = 3 … 8 mit Schwerpunkt bei 5 bis 7 (584, 613, 609 von 2163). Schlupf 0 kommt nur bei Δ_A ≤ 5 vor (44, 56, 32 Tupel). Für Δ_A ≥ 6 ist der Schlupf mindestens 1, für Δ_A = 8 mindestens 3. Der Rest ist damit der am wenigsten eingeengte; die Ungleichung B+R ≤ Δ_A ist dort überwiegend nicht scharf.

**übernommen (Quelle)** — E₁₁. Δ_A ≤ 1 fällt (Spurargument, affiner Annullator gegen das Annullatorverbot für k_H ≥ 10, Diagonalkern). Bei Δ_A = 2 bleiben 60 von 66 Hilfstupeln.

**hergeleitet (Prosa)** — E₁₁ nach der Abzählung. Charakteristik 2: 60, 161, 162 Tupel bei Δ_A = 2, 3, 4; sonst 33, 93, 96. Schlupf 0 kommt in allen drei Schichten vor (20, 40, 8 Tupel in Charakteristik 2). E₁₁ ist der einzige positive Rest mit s = 0; die Lifts auf W fehlen ganz, und das Budget 6N ≤ L+q_Y+3e_Ω+δ_T wird in Charakteristik 2 allein durch δ_T gehalten: Der Unterschied 383 gegen 222 Tupel ist im Wesentlichen der Diagonalkern.

**hergeleitet (Prosa)** — A₁₀, A₁₁. Offen ist jeweils das ganze Profil. In der Abzählung bleibt in Charakteristik 2 nur L ∈ {17,18}, also dim K₂(H) ≤ 1. Eine Zerlegung nach u_Ω wie bei A₉ liegt in den gelesenen Quellen nicht vor; Kandidat K3 unten gibt an, welche Werte u_Ω unter der Übertragung des Spektralbudgets möglich wären.

### 2.3 Rolle von Ω und Y

**hergeleitet (Prosa)** — Y trägt in allen Resten die Eigenwertdaten: Auf Y ist b = b₀a, und b₀|Y ist bei A₉ das Spektrum der Begleitmatrizen. In den positiven Resten ist Y der Ort der Bedingung w = b₀f, die 𝒟 definiert, und der Größen ν, q_Y, ℓ₀ (Y-Anteile der Fehler). Ω trägt die Inzidenzdaten: die Rohgeraden ⟨a(ω),b(ω)⟩ mit Normale n = a×b, die Ratio c₂/c₁ und den Raum U.

**hergeleitet (Prosa)** — Die Ratio hat eine geometrische Lesart. Mit r = c₂/c₁ und ϑ = a₂−ra₁ ist n proportional zu (−ϑ, −r, 1). Zwei Ω-Stellen haben dieselbe Ratio genau dann, wenn ihre Rohgeraden denselben Punkt der Geraden X₀ = 0 treffen, also im affinen Bild parallel sind. Ein ratio-invarianter Teilraum von F^Ω ist eine direkte Summe von Teilen, die je auf einem Büschel paralleler Rohgeraden leben. „Gemeinsame Bildgerade“ und „Träger auf einer Geraden“ in der Restprofil-Datei und die Markierungen auf Rohgeraden bei A₉ sind Aussagen über dieselben Geraden.

### 2.4 Dieselbe Engstelle in verschiedener Verkleidung

**hergeleitet (Prosa)** — Erste Entsprechung: exakte Identität gegen Identität modulo einer Geraden. Bei A₉ gilt A_nz_ω ∈ D. Für D = 0 ist das die vollständige Inzidenz, und die Kapazitätsrechnung schließt. Für D = Fk gilt A_nz_ω = s_ωk, und die Rechnung braucht Zusatzwissen über k (ρ, Träger K, defekte Geraden). Bei B₁₀/B₁₁ gilt für u = 0 die Gleichung D^err = c_λℬ, und die Koeffizientenübertragung zwischen Richtungen schließt. Für u = 1 enthält δ(𝒟) zusätzlich U+b₀U (Abschnitt 3.2), die Übertragung gilt nur modulo U, und man braucht Zusatzwissen über U. In beiden Fällen ist die Gerade der Raum der ersten linearen Abhängigkeit unter den Ω-Stellen (β-Seite bei A₉, γ-Seite bei B).

**hergeleitet (Prosa)** — Zweite Entsprechung: Was über die Gerade bekannt ist, ist in beiden Fällen nur eine Trägeraussage. Bei A₉: K nicht kollinear in den offenen Fällen ρ = 2, 3. Bei B, C, E: U∩F^Faser = 0 für jede a-Faser (Minimalität, (20) der Quelle), und das Lemma L1 der Quelle schließt, sobald ein Träger auf einer Geraden liegt. Offen bleibt jeweils der nicht kollineare Träger.

**hergeleitet (Prosa)** — Dritte Entsprechung: Schlupf eins. A₉ hat Σε_β = 1. B₁₀/B₁₁ haben bei Δ_A = 3 Schlupf höchstens 1 und E₁₁ bei Δ_A = 2 ebenso. In diesen Schichten ist die Struktur fast starr; die Fälle mit Schlupf 0 sind die, in denen δ(𝒟) = c_λℬ wieder exakt gilt (Abschnitt 3.2).

**hergeleitet (Prosa)** — Vierte Entsprechung, zur Steigung. Die Ecke des linearen Programms bei 402/83 hat u = 2d, d_Ω = q = d, ν = 0, ℓ₀ = 0, Δ_A = 4d = B (Anhang A.2). Für d = 1 sind das genau die Daten der Schicht Δ_A = 4 von B₁₀, B₁₁ und E₁₁ (u = 2, d_Ω = q = 1, ν = 0, ℓ₀ = 0). Die kleinen Reste bei Δ_A = 4 sind der Schatten der asymptotischen Ecke; nur ist dort B+R ≤ 3 statt 4.

## 3. Lemma-Kandidaten

### 3.1 K1 — Diagonalkern in Charakteristik 2

**übernommen (Quelle)** — Nach `chatgpt-c16-char2-abschluss.md` §0.1 ist der Kern des vollständigen Dreieckszeugen (Dimension δ_T) in Charakteristik 2 ein Raum D_* ⊆ D_E = {(e₀,e₁,e₂) ∈ E³ : e₀+a₁²e₁+a₂²e₂ = 0}. Für e ∈ D_* und j = (e₀, a₁e₁, a₂e₂) gilt u_B(j) = 0 und u_i(e_i)|Ω = 0 (i = 1,2). Bisherige Kappen: δ_T ≤ min(h*+v+B, 2v+B, 2N), dazu (C10) δ_T ≤ 2N−1.

**hergeleitet (Prosa)** — Aussage K1. (a) Die Abbildung D_* → U, e ↦ w_B(j) = −Σb_i²e_i|Ω, ist wohldefiniert; ihr Kern sei 𝒟₀. Also δ_T ≤ u + dim 𝒟₀, und 𝒟₀ ⊆ {e ∈ E³ : Σa_i²e_i = 0 überall, Σb_i²e_i = 0 auf Ω}. (b) Auf Ω ist jedes e ∈ 𝒟₀ punktweise proportional zu n^[2] = (n₀²,n₁²,n₂²). (c) Gilt K35a auch nach algebraischer Erweiterung des Grundkörpers, so ist dim D_E ≤ max(0, 2N−2), also δ_T ≤ 2N−2 für N ≥ 1. (d) Bedingt: Enthält 𝒟₀ kein Tripel vom Rang zwei, so ist dim 𝒟₀ ≤ max(0, N−2) und δ_T ≤ u+max(0, N−2).

**hergeleitet (Prosa)** — Zu (a). w_B(j) ∈ K′. Auf Y ist w_B(j) = b₀Σa_iπ(j_i) = b₀(u_B(j)+Θ(j)) = 0, weil u_B(j) = 0 und Θ(j) auf Ω getragen ist. Also w_B(j) ∈ U. Auf Ω gilt für e ∈ E die Gleichung π(a_le) = u_l(e)−b_le (Kontrollrechnung der Quelle zu (A5)), mit u_i(e_i)|Ω = 0 also π(a_ie_i) = −b_ie_i und w_B(j)|Ω = −Σb_i²e_i.

**hergeleitet (Prosa)** — Zu (b). In Charakteristik 2 ist Σa_i²n_i² = (Σa_in_i)² = 0 und ebenso für b. Die Vektoren a^[2], b^[2] sind an jeder Ω-Stelle unabhängig, ihr Orthogonalraum ist die Gerade durch n^[2].

**hergeleitet (Prosa)** — Zu (c). Ein Tripel vom Rang eins hat die Gestalt (λ₀e, λ₁e, λ₂e) mit einem Vektor e ≠ 0 aus E und Konstanten λ ≠ 0. Die Relation liest sich (λ₀+λ₁a₁²+λ₂a₂²)e = 0, eine nichttriviale quadratische Relation auf einem einzelnen Vektor aus H, entgegen K35a. Ein Raum von 3×N-Matrizen über einem algebraisch abgeschlossenen Körper, der keine Matrix vom Rang eins enthält, hat Dimension höchstens 2N−2: Die Segre-Varietät der Rang-eins-Matrizen hat projektive Dimension N+1 in ℙ^{3N−1} und trifft jeden projektiven Teilraum der Dimension mindestens 2N−2. Vorbehalt: Benutzt wird K35a für E⊗F̄; die Quellen formulieren K35a über F und erlauben Erweiterungen des Konstantenkörpers. Ob das genügt, habe ich nicht nachgerechnet. Dass die Matrixschranke ohne Abschluss falsch ist, zeigt Anhang A.3 (dreidimensionaler Raum von 3×2-Matrizen über GF(2) ohne Rang-eins-Element).

**offen** — Zu (d). Die Schranke N−2 für Räume von 3×N-Matrizen von konstantem Rang drei ist dieselbe Dimensionszählung mit der Determinantenvarietät der Kodimension N−2. Der Ausschluss von Rang-zwei-Tripeln ist mir nicht gelungen (siehe `versuche/V-Q1-diagonalkern-rang-drei.md`). Ein Rang-zwei-Tripel entspricht unabhängigen f, g ∈ E und unabhängigen Linearformen A, B in (1,a₁,a₂) über F̄ mit A²f = B²g; auf Ω ist es nach (b) auf den Stellen getragen, deren Rohgerade durch die gemeinsame Nullstelle von A und B geht (ein Büschel). K35a und die Wachstumsschranke dim XP₁ ≥ dim X+3 verbieten das nicht.

**hergeleitet (Prosa)** — Trifft: formal B₁₀, B₁₁, C₁₁, E₁₁ in Charakteristik 2. Wirkung in der Abzählung (Anhang A.1): Teil (c) verkleinert nur E₁₁ (383→365, davon Δ_A = 3: 161→159, Δ_A = 4: 162→146). Die bedingte Fassung (d) verkleinert E₁₁ auf 331 (Δ_A = 2: 60→45, Δ_A = 3: 161→140, Δ_A = 4: 162→146); getroffen werden Tupel mit (k_H,L) = (7,9) und (9,15). Auf B₁₀, B₁₁, C₁₁ hat K1 in der Abzählung keine Wirkung; dort sind wohl die Kappen min(3, 16−L) beziehungsweise 3n−L der Quelle schon schärfer (nicht einzeln nachverfolgt). Das Kriterium „mindestens zwei Reste“ erfüllt K1 damit nur der Anwendbarkeit nach, nicht der Wirkung nach.

### 3.2 K2 — δ-Lemma: Sättigung modulo U

**hergeleitet (Prosa)** — Aussage K2. Sei δ: 𝒟 → F^Ω, δ(f,w) = b₀f−w, und A″ = {f ∈ K′ : b₀f ∈ K′}, a″ = dim A″. Dann gilt: (a) ker δ ≅ A″, also dim δ(𝒟) = Δ_A−a″. (b) Für j ∈ J³₀ ist δ(u_B(j), w_B(j)) = −c₁ψ_J(j₁)−c₂ψ_J(j₂). (c) c₁ℬ+c₂ℬ ⊆ δ(𝒟) und U+b₀U ⊆ δ(𝒟). (d) EE ⊆ A″, also a″ ≥ max(R, a_b). Zusammen:

\[
\dim(c_1\mathcal B+c_2\mathcal B)+a''\le\Delta_A,\qquad B+\beta_2+\max(R,a_b)\le\Delta_A,\qquad \beta_2:=\dim(c_1\mathcal B+c_2\mathcal B)-B\ge0 .
\]

**hergeleitet (Prosa)** — Zu (a). δ(f,w) ist auf Y null nach Definition von 𝒟. δ(f,w) = 0 heißt w = b₀f mit f, b₀f ∈ K′. Zu (b): b₀u_B−w_B = −Σc_iπ(j_i)−b₀Σb_ij_i, und Σb_ij_i = Σc_ij_i+b₀Σa_ij_i = Σc_ij_i wegen c₀ = 0 und j ∈ J³₀. Das ist eine punktweise Rechnung; der Brent-Gehalt steckt in (u_B,w_B) ∈ 𝒟 (Abschnitt 1). Zu (c): Für h ∈ H und i = 1,2 ist j = (−a_ih, …, h, …) ∈ J³₀ mit (u_B,w_B) = −(u_i(h), w_i(h)) und δ = −c_iψ(h); das ist die dritte Gleichung in (2) der Quelle. U×U ⊆ 𝒟 gibt U+b₀U. Zu (d): Für e ∈ E ist ψ(e) = 0, also b₀u_i(e) = w_i(e) ∈ K′. B ≤ dim(c₁ℬ+c₂ℬ), weil eine generische Kombination c_λ auf Ω nirgends verschwindet.

**hergeleitet (Prosa)** — Was K2 gegenüber den Quellen neu ordnet. Die skalare Folge B+R ≤ Δ_A = g+u+d_Ω+q ist mit u ≤ g+d_Ω+q−ν im Wesentlichen Q19 (B+R ≤ 2g+4d−ν); neu sind der Term a″ ≥ max(R, a_b) statt R und der Ratio-Term β₂. β₂ = 0 gilt genau dann, wenn ℬ ratio-invariant ist. Bei Schlupf 0, also B+R = Δ_A, erzwingt K2: β₂ = 0 (ℬ ratio-invariant), a″ = R, insbesondere a_b ≤ R, und δ(𝒟) = c_λℬ ⊇ U+b₀U. Das ist die Ratio-Sättigung der Fälle mit u = 0, jetzt auf der Ebene von δ statt auf der Ebene der Paare, und sie gilt auch bei u ≥ 1.

**hergeleitet (Prosa)** — Trifft B₁₀, B₁₁, C₁₁, E₁₁ in beiden Charakteristiken. Wirkung in der Abzählung (Filter B+max(a_b,R) ≤ Δ_A): Charakteristik 2: B₁₀ 132→128, B₁₁ 368→360, C₁₁ 2163→2127, E₁₁ 383→378; sonst E₁₁ 222→217. Getroffen werden nur Tupel mit B = Δ_A und a_b ≥ 1, in den B- und E-Resten ausschließlich (Δ_A,u,B,R,a_b) = (3,1,3,0,1). Schlupf-0-Tupel, für die K2 die Dichotomie liefert: B₁₀ 32 von 64 bei Δ_A = 3; B₁₁ 64 von 160; E₁₁ 20, 40, 8 bei Δ_A = 2, 3, 4.

**offen** — Der eigentliche Abschluss fehlt. Zu zeigen wäre für die Schlupf-0-Tupel: Aus δ(𝒟) = c_λℬ ratio-invariant und U ⊆ c_λℬ folgt ein Träger von U auf einem Büschel paralleler Rohgeraden und daraus mit L1 und (20) der Quelle ein Widerspruch bei s > 0. Für Schlupf 1 bräuchte man eine Aussage über den einen fehlenden Freiheitsgrad (β₂ = 1 oder a″ = R+1). Beides habe ich nicht hergeleitet. Ein zusätzlich erprobter Filter aus einem Spurargument (bei g = 0, d = R = 1 und K₁(E) ≠ 0 müsste d_Ω+q ≥ 2 sein) hatte in der Abzählung keine Wirkung und wird nicht weiter verfolgt.

### 3.3 K3 — Spektralbudget der A-Familie

**übernommen (Quelle)** — Bei A₉ (Fable Satz C mit (F9), (F10); Gegenlesung (G2), (G5), (G6)): Für jeden Wert β von b₀ auf Y sei m_β die Zahl der Y-Stellen mit b₀ = β und δ_β = dim H_β. Die Räume A_β ⊆ (U′)^⊥ summieren sich direkt, wobei U′ der Raum der gepaarten Ω-Zeilen ist (dim U′ = u_Ω) und die gepaarten Y-Zeilen F^{2m} aufspannen. Es gilt Σδ_β = 2m−u_Ω = 11, m_β ≥ 3δ_β aus den Brent-Gleichungen, und mit Σm_β = |Y| = 34 folgt Σε_β = 1.

**hergeleitet (Prosa)** — Aussage K3 (Kandidat für A₉, A₁₀, A₁₁, charakteristikfrei). Gelten für A_m die beiden Bausteine (i) Σδ_β ≥ 2m−u_Ω und (ii) m_β ≥ 3δ_β, so folgt aus Σm_β = |Y| = 4m−2:

\[
3u_\Omega\ge 2m+2,\qquad \sum_\beta\varepsilon_\beta=3u_\Omega-2m-2,\qquad u_\Omega\le m-1-\dim D .
\]

**hergeleitet (Prosa)** — Folgerungen unter (i), (ii) und der Schranke (A) der Defektgeraden-Datei. m = 9: u_Ω ∈ {7, 8}, Schlupf 1 beziehungsweise 4; u_Ω = 8 ist der dort ausgeschlossene Fall D = 0. m = 10: u_Ω ∈ {8, 9}, dim D ≤ 1, Schlupf 2 beziehungsweise 5. m = 11: u_Ω ∈ {8, 9, 10}, dim D ≤ 2, Schlupf 0, 3, 6. Der Fall m = 11, u_Ω = 8 wäre vollständig starr: Jede Eigenwertklasse hätte genau m_β = 3δ_β Stellen. Er ist enger als der offene Fall von A₉.

**offen** — Baustein (ii) ist in der Gegenlesung aus den Brent-Gleichungen ohne Bezug auf m = 9 hergeleitet und sollte sich wörtlich übertragen; nachgerechnet habe ich das nur dem Aufbau nach. Baustein (i) ist die Richtung von Fables Satz C. Beweisansatz: dieselbe Konstruktion mit M(x,y) = x²−xyT+y²N auf 𝒱 und den Bildern Bv_ω, Bẑ_ω der Ω-Stellen; in der J-Fassung aus Abschnitt 1 ist zu zeigen, dass 𝒩_J von reinen Elementen (β²χ, −βχ, χ) aufgespannt wird. Dazu braucht man die Blockstruktur von 𝒱 (Begleitmatrizen diagonalisierbar mit Eigenwerten b₀|Y), die `chatgpt-a-familie-9-11.md` für die ganze A-Familie angibt, und die Gleichheit u_Ω = m−1−dim D. Für A₉ und A₁₀ sehe ich diese Gleichheit aus der rationalen Unabhängigkeit der Relationsmatrix (dortiger §1.3); für A₁₁ nicht. Ich führe (i) für m = 10, 11 deshalb als offen.

**hergeleitet (Prosa)** — K3 schließt keinen Rest. Es würde A₁₀ und A₁₁ auf die Werte u_Ω oben einschränken und für jeden Wert das Spektralbudget mit bekanntem Schlupf liefern; damit wären die Markierungs- und Defektrechnungen von A₉ der Form nach auf A₁₀, A₁₁ anwendbar. Ob die Kapazitätsrechnung (bei A₉: 29 gegen 30) für m = 10, 11 ebenfalls knapp ausgeht, ist nicht gerechnet.

## 4. Transfertest in der Steigungsrechnung

**übernommen (Quelle)** — Zeilen des linearen Programms (m auf 1 normiert): DIM1 bis DIM3, die Kette (s ≤ t+B; 2t ≤ B+EE, B+2ν, B+2R; EE ≤ d, 2R; B+R ≤ ε+σ; ε ≤ g+2d; ν+σ ≤ g+2d; ν ≤ ε; t ≤ s, n−B; B ≤ n), R43 (s ≤ t+3κ+4ν, κ ≤ B, κ ≤ B+EE−2t), Q19 (B+R ≤ 2g+4d−ν), LPQ (6(n−B) ≤ n+5v+4ν+h*+3EE+δ_T) mit den drei Kappen für δ_T; dazu aus der Restprofil-Datei §3 die Zeilen für u, u_S, d_Ω, q. Bezugswerte der Quellen: 150/31 (nur Kette), 1806/373 (ohne R43), 402/83 (Charakteristik 2), 606/125 (δ_T = 0).

**hergeleitet (Prosa)** — Kalibrierung. Das Programm im Anhang A.2 gibt alle vier Bezugswerte wieder (150/31, 1806/373, 402/83, 606/125) und die Ecke x = 18/83, d = 9/83, n = s = 48/83, B = 36/83, t = 12/83, ε = σ = u = 18/83, d_Ω = q = 9/83, δ_T = 24/83, κ = 12/83, R = ν = EE = 0. Die Brüche sind aus Gleitkommalösungen zurückgerundet, kein exaktes Zertifikat.

**hergeleitet (Prosa)** — K1 in der Steigung: keine Wirkung. Teil (c) ist asymptotisch die schon vorhandene Kappe δ_T ≤ 2N. Die bedingte Fassung δ_T ≤ u+N ist an der Ecke nicht bindend (u+N = 30/83 gegen δ_T = 24/83). Empfindlichkeit: Ließe sich der u-Term streichen (δ_T ≤ N), stiege die Steigung auf 344/71 ≈ 4,84507. K1 wirkt also auf die Lücke zwischen 402/83 und 606/125, aber erst, wenn u aus der Schranke verschwindet oder selbst beschränkt wird.

**hergeleitet (Prosa)** — K2 in der Steigung: keine Wirkung in der hergeleiteten Form. Die Zeile B+R ≤ g+u+d_Ω+q ist an der Ecke mit Gleichheit erfüllt (36/83 = 18/83+9/83+9/83), dort ist a″ = a_b = 0 und β₂ = 0. Die Ecke ist also ein Punkt voller Ratio-Sättigung: δ(𝒟) = c_λℬ = U⊕b₀U. Empfindlichkeit (keine Lemmata, nur Rechnung): ein lineares Defizit B+R ≤ (1−θ)Δ_A gäbe 3783/781, 591/122, 63/13 für θ = 1/20, 1/10, 1/4; ein Defizit der Form B+R ≤ 2u−B/2 gäbe 732/151; eine Schranke u ≤ d gäbe 228/47 ≈ 4,85106, mehr als 606/125. K2 zielt damit auf die Steigung 402/83 selbst, und zwar über Q19; ein Gewinn verlangt eine Aussage der Art „volle Ratio-Sättigung kostet linear viel“ oder eine Schranke für u.

**hergeleitet (Prosa)** — K3 in der Steigung: ohne Wirkung. Die A-Familie hat d = g = 0 und kommt an keiner Ecke des Programms vor (die Ecke hat d = 9/83 > 0). K3 ist ein reiner Kleinfallkandidat.

**hergeleitet (Prosa)** — Was der Transfertest über die Reste sagt. Die Größe, an der bei B₁₀/B₁₁ die Sättigung scheitert, ist dieselbe, die die asymptotische Ecke hält: u. An der Ecke ist u = 2d der größte Wert, den ν ≤ ℓ₀ und d_Ω, q ≤ d zulassen. Ein Lemma, das U in den kleinen Resten bei Δ_A = 4 (u = 2, ν = 0) ausschließt und sich in d linear fortsetzt, wäre zugleich ein Steigungslemma.

## 5. Prüfbare Kleinstfälle

**hergeleitet (Prosa)** — K2, Test im Anhang A.3. Über GF(2⁸) werden echte Brent-Zerlegungen von ⟨3,2,m⟩ für m = 2, 4, 6 gebildet (Strassen-Blöcke auf zwei Zeilen, triviale Produkte für die dritte, r = 11m/2), mit zufälligem Basiswechsel versehen und auf a₀ = 1 normiert; die Brent-Gleichungen werden vor und nach dem Wechsel nachgerechnet. Zusätzlich werden einzelne Summanden aufgespalten (α = (α+ρ)+ρ mit Rang-2-Anteil), was nicht minimale Zerlegungen mit 𝒟 ≠ 0 gibt. In allen 22 Läufen gilt: dim 𝒟 = r+|Ω|−6m (Werte 0, 2, 4, 6, 8), u = |Ω|−rk γ_Ω, dim δ(𝒟) = dim 𝒟−a″, (u_B,w_B) ∈ 𝒟, Z∩K′ = 0, dim Z = ρ_J, und die Ungleichung von K2.

**hergeleitet (Prosa)** — Grenze dieses Tests, ausdrücklich: In allen Beispielen ist H = 0 und alle Brent-Fehler auf J³₀ verschwinden. Die Identität (b) wird also nur in der Form 0 = 0 getroffen, und die Ungleichung nur mit ℬ = 0. Der Test bestätigt die Dimensionsformel für 𝒟 und Teil (a) an nicht trivialen Paarräumen, nicht aber den Teil von K2, der ℬ betrifft. Ein Befund am Rand: Die reinen Strassen-Block-Zerlegungen haben Δ_A = 0, g = d = 0, U = 0, sind also der Form nach A-artig; jede Aufspaltung erhöht g, d, a″ um eins und Δ_A um zwei. Einzelheiten in `versuche/V-Q2-kleinstfall-strassen-bloecke.md`.

**hergeleitet (Prosa)** — K1, Gegenbeispiel zur Matrixschranke ohne Abschluss (Anhang A.3, letzte beiden Zeilen). Über GF(2) ist {(x, θx) : x ∈ GF(8)} ein dreidimensionaler Raum von 3×2-Matrizen, dessen sieben Nichtnullelemente alle Rang zwei haben; die Schranke 2N−2 = 2 gilt dort nicht. Ebenso geben die Multiplikationsmatrizen von GF(8) einen dreidimensionalen Raum von 3×3-Matrizen von konstantem Rang drei gegen N−2 = 1. Folge für K1: Teil (c) und die bedingte Fassung (d) brauchen K35a über dem algebraischen Abschluss; über F allein tragen sie nicht.

**offen** — K3 hat keinen Kleinstfalltest. Die Aussage betrifft Zerlegungen der Länge 5m−1 mit Δ_A = 0, und solche sind nicht bekannt. Ersatzweise ließe sich der Baustein m_β ≥ 3δ_β an den Strassen-Block-Zerlegungen (ebenfalls Δ_A = 0) nachrechnen; das ist nicht geschehen.

**offen** — Kein Test an einem Beispiel mit H ≠ 0. Dafür bräuchte man Zerlegungen nahe der Länge 5m−1; die bekannten kurzen Verfahren haben H = 0 (dieselbe Lehre wie in `versuche/V-M3-moduldefekt.md`).

## 6. Was offen bleibt

**offen** — (1) Ausschluss der Rang-zwei-Tripel in 𝒟₀ (K1 (d)) und die Gültigkeit von K35a über F̄. (2) Für K2 der Schritt von δ(𝒟) = c_λℬ ⊇ U+b₀U zu einer Trägeraussage über U bei Schlupf 0, und jede Aussage bei Schlupf 1. (3) Für K3 der Baustein (i) bei m = 10, 11 und die Kapazitätsrechnung für die dann möglichen u_Ω. (4) Ob der Raum (K′/J⁺)* aus Abschnitt 1 mit dem Defektraum D der A₉-Dateien übereinstimmt. (5) Ein Steigungslemma: eine in d lineare Schranke für u oder ein lineares Defizit der Ratio-Sättigung. (6) C₁₁ ist durch keinen der drei Kandidaten merklich eingeengt; dort fehlt weiterhin ein Zugriff auf die Schichten Δ_A ≥ 6.

**hergeleitet (Prosa)** — Einschätzung der Reihenfolge, ohne Urteil über die Fälle: Am engsten sind nach den Zahlen oben B₁₀ bei Δ_A = 3 mit Schlupf 0 (32 Tupel, zwei Wachstumspaare), E₁₁ bei Δ_A = 2 und, falls K3 trägt, A₁₁ mit u_Ω = 8 (Schlupf 0). Am weitesten ist C₁₁.

## Anhang A. Skripte und Rohausgaben

**hergeleitet (Prosa)** — Python 3.13, `numpy` 2.5.3, `scipy` 1.18.1 (nur für A.2). Jeder Lauf dauerte weniger als eine Minute. Die Skripte sind unverändert so wiedergegeben, wie sie gelaufen sind. Ein erster Lauf der Abzählung enthielt zusätzlich den Spurfilter aus Abschnitt 3.2 als Zeile `if g==0 and d==1 and R==1 and 3*N>k and dO+q<=1: continue`; er änderte keine Zahl (132, 368, 2163, 383 in Charakteristik 2) und ist in der wiedergegebenen Fassung entfernt.

### A.1 Abzählung nach Gram-Überschuss

**übernommen (Quelle)** — Das Skript importiert als `rest_orig` das unveränderte Aufzählungsskript aus `chatgpt-restprofile-9-11.md` §9 und benutzt daraus `growth`. Die Funktion `witnesses` unten ist eine Kopie der dortigen Filterkette (Stufe „after“); die Kontrollzeile `assert` stellt sicher, dass ohne Zusatzfilter dieselben Zahlen wie in der Quelle herauskommen (140, 384, 2163, 397 in Charakteristik 2; 102, 286, 1260, 228 sonst).

**hergeleitet (Prosa)** — Zusätze: Zerlegung nach Δ_A = g+u+d_Ω+q; `known_excluded` zieht die späteren Ausschlüsse ab (E₁₁ bei Δ_A ≤ 1; B₁₀, B₁₁ in Charakteristik 2 bei Δ_A ≤ 2; C₁₁ bei Δ_A ≤ 2; zwei Gruppen von E₁₁ bei Δ_A = 2 nach §7 der B-Datei); `K1a` ist δ_T ≤ 2N−2, `K1b` die bedingte Fassung δ_T ≤ u+max(0,N−2), `K2` der Filter B+max(a_b,R) ≤ Δ_A. `char 0` steht wie in der Quelle für jede Charakteristik ungleich 2. Die Zeilen für B₁₀, B₁₁, C₁₁ in `char 0` sind nur der Vollständigkeit halber ausgegeben; diese Reste gelten dort nach dem Auftrag nicht als offen.

```python
# Strukturkarte: Restprofile-Abzaehlung (chatgpt-restprofile-9-11.md, Abschnitt 9),
# zerlegt nach Gram-Ueberschuss Delta_A = g+u+dOmega+q, mit den spaeteren
# Ausschluessen und den neuen Kandidatenfiltern K1 (Diagonalkern) und K2 (delta-Lemma).
from itertools import product
from collections import defaultdict, Counter
import rest_orig as ro

def witnesses(m, pr, char, K1a=False, K1b=False, K2=False):
    """Kopie von ro.witnesses(new=True); zusaetzlich optionale Filter."""
    v,g,d,e,h,n,s=pr; cap=g+2*d
    for k,L in ro.growth(m,pr):
        if d==0 and n==3 and char==2 and L<17: continue
        for q,p,eps,sig in product(range(g+d+1),range(g+d+1),range(cap+1),range(cap+1)):
            if d==0 and any((q,p,eps,sig)): continue
            if p>min(q,sig) or sig>d+p or s>2*(eps+sig): continue
            for nu,B,R,t in product(range(eps+1),range(n+1),range(min(eps,d)+1),range(s+1)):
                if B+R>min(n,eps+sig) or nu+sig>cap: continue
                if s>t+B or t>n-B: continue
                if 2*t>B+min(d,2*R,2*nu): continue
                if R==nu==0 and B==2*t and s>t: continue
                if char!=2 and sig>eps-nu: continue
                N=n-B
                Lrel=3*n-k-2*s
                if Lrel<0: continue
                extra=0 if Lrel<=2 else Lrel//2
                if eps+sig>B+R+h+extra: continue
                for u,us,aU,ab,eo,eta,dO in product(range(g+d+q+1),range(d+q+1),range(d+1),
                                                    range(g+d+1),range(d+1),range(d+1),range(d+1)):
                    if not max(0,u-g)<=us<=u: continue
                    if aU>min(d,us) or ab>u or ab>aU+g: continue
                    ell=g+d+q-u; ell0=g+dO+q-u
                    if ell0<0 or d-aU>ell or nu>ell0: continue
                    if sig>us or eps-nu>us: continue
                    if p>us-aU: continue
                    if not max(0,sig+aU-us)<=sig-p<=aU: continue
                    if eo>min(d,2*R) or eta>eo: continue
                    if R==1 and aU==1 and eo!=1: continue
                    if aU==d and eta!=0: continue
                    if R==1 and d-aU>ell0: continue
                    if nu==0 and (B>2*u-ab or R>ab): continue
                    if 2*t>B+min(0 if aU==d else eo,2*nu): continue
                    if 6*N>L+h+3*B+3*eta-s: continue
                    qY=min(ell0,4*nu+h)
                    if nu>qY: continue
                    if eps+sig>2*u+ell0: continue
                    if 3*N-eta>k: continue
                    j=max(0,3-B) if s==1 else 0
                    if j*(j-1)//2>eta: continue
                    if s>0 and nu==0 and us==u and u in (1,2) and B+R==2*u: continue
                    if s>0 and nu==0 and u==1 and B==1 and ab==1: continue
                    if s==0 and n==4 and g==0 and k>=10 and nu==0 and us==u:
                        if (u==1 and B+R==2) or (u==2 and B==4 and R==0): continue
                    if s==2 and (R==0 or aU==1):
                        Gmax=R+qY
                        if N>=3 and Gmax<(2 if char==2 else 3): continue
                        if char!=2 and N>=2 and Gmax<1: continue
                    delta=min(2*v+B,2*N,h+v+B) if char==2 else 0
                    if d==0: delta=min(delta,h)
                    if char==2:
                        if s==1: delta=min(delta,3,16-L)
                        if s==2: delta=min(delta,3*n-L)
                        if s==0 and n==4 and k==11 and h==0: delta=0
                    DA=g+u+dO+q
                    # --- K1: delta_T <= u + max(0,N-2)  (Charakteristik 2)
                    if K1a and char==2: delta=min(delta,max(0,2*N-2))
                    if K1b and char==2: delta=min(delta,u+max(0,N-2))
                    if 6*N>L+qY+3*eo+delta: continue
                    # --- K2: dim delta(D) = Delta_A - a'' , a'' >= max(ab,R), a'' <= ell0+ab
                    if K2:
                        if B+max(ab,R)>DA: continue
                    # --- Spur-Lemma: K1(E)!=0, R=1=d, g=0  =>  dim L = dO+q >= 2
                    yield dict(k=k,L=L,q=q,p=p,eps=eps,sig=sig,nu=nu,B=B,R=R,t=t,u=u,us=us,
                               aU=aU,ab=ab,eo=eo,eta=eta,dO=dO,DA=DA,ell0=ell0,N=N)

def known_excluded(name, char, w):
    """Ausschluesse der spaeteren Quellen (Prosa, ungeprueft)."""
    DA=w['DA']
    if name=='E11' and DA<=1: return True                    # chatgpt-e11-deltaA-eins-gram.md
    if name in ('B10','B11') and char==2 and DA<=2: return True   # chatgpt-b10-b11-deltaA-zwei-gram.md
    if name=='C11' and char==2 and DA<=2: return True        # Tabelle des Auftrags
    if name=='E11' and char==2 and DA==2:                    # b10-b11 Abschnitt 7
        if w['B']==2 and w['R']==0 and w['L']<10: return True
        if w['u']==0 and w['B']==2 and w['R']==0 and w['k']>=10: return True
    return False

PROFILE={'B10':(10,(3,0,1,0,0,4,1)),'B11':(11,(3,0,1,0,1,4,1)),
         'C11':(11,(3,1,1,0,0,5,2)),'E11':(11,(4,0,1,0,0,4,0))}

def run():
    ref={('B10',2):140,('B10',0):102,('B11',2):384,('B11',0):286,
         ('C11',2):2163,('C11',0):1260,('E11',2):397,('E11',0):228}
    def cnt(ws): return ' '.join(f'{k}:{v}' for k,v in sorted(Counter(w['DA'] for w in ws).items()))
    for name,(m,pr) in PROFILE.items():
        for char in (2,0):
            ke=lambda **kw:[w for w in witnesses(m,pr,char,**kw) if not known_excluded(name,char,w)]
            base=list(witnesses(m,pr,char)); assert len(base)==ref[(name,char)]
            rest=ke(); a=ke(K1a=True); b=ke(K1b=True); c=ke(K2=True); al=ke(K1a=True,K2=True); alb=ke(K1a=True,K1b=True,K2=True)
            print(f'{name} char {char}: Quelle {len(base)} | Rest {len(rest)} [{cnt(rest)}]')
            print(f'    K1a {len(a)} [{cnt(a)}] | K1b(bedingt) {len(b)} [{cnt(b)}] | K2 {len(c)} [{cnt(c)}]')
            print(f'    K1a+K2 {len(al)} [{cnt(al)}] | K1a+K1b+K2 {len(alb)} [{cnt(alb)}]')
            sl=Counter((w['DA'],w['DA']-w['B']-w['R']) for w in rest)
            print('    Rest, (Delta_A, Schlupf Delta_A-B-R):Anzahl  '+' '.join(f'{k}:{sl[k]}' for k in sorted(sl)))
            uu=Counter((w['DA'],w['u']) for w in rest)
            print('    Rest, (Delta_A,u):Anzahl  '+' '.join(f'{k}:{uu[k]}' for k in sorted(uu)))
            gone=Counter((w['DA'],w['u'],w['B'],w['R'],w['ab']) for w in rest)-Counter((w['DA'],w['u'],w['B'],w['R'],w['ab']) for w in c)
            print('    von K2 getroffen (Delta_A,u,B,R,a_b):Anzahl  '+' '.join(f'{k}:{gone[k]}' for k in sorted(gone)))
            if char==2:
                gb=Counter((w['DA'],w['u'],w['N'],w['k'],w['L']) for w in rest)-Counter((w['DA'],w['u'],w['N'],w['k'],w['L']) for w in b)
                print('    von K1b getroffen (Delta_A,u,N,k_H,L):Anzahl  '+' '.join(f'{k}:{gb[k]}' for k in sorted(gb)))
if __name__=='__main__': run()
```

```text
B10 char 2: Quelle 140 | Rest 132 [3:64 4:68]
    K1a 132 [3:64 4:68] | K1b(bedingt) 132 [3:64 4:68] | K2 128 [3:60 4:68]
    K1a+K2 128 [3:60 4:68] | K1a+K1b+K2 128 [3:60 4:68]
    Rest, (Delta_A, Schlupf Delta_A-B-R):Anzahl  (3, 0):32 (3, 1):32 (4, 1):36 (4, 2):32
    Rest, (Delta_A,u):Anzahl  (3, 1):64 (4, 2):68
    von K2 getroffen (Delta_A,u,B,R,a_b):Anzahl  (3, 1, 3, 0, 1):4
    von K1b getroffen (Delta_A,u,N,k_H,L):Anzahl  
B10 char 0: Quelle 102 | Rest 102 [2:8 3:46 4:48]
    K1a 102 [2:8 3:46 4:48] | K1b(bedingt) 102 [2:8 3:46 4:48] | K2 98 [2:8 3:42 4:48]
    K1a+K2 98 [2:8 3:42 4:48] | K1a+K1b+K2 98 [2:8 3:42 4:48]
    Rest, (Delta_A, Schlupf Delta_A-B-R):Anzahl  (2, 0):8 (3, 0):32 (3, 1):14 (4, 1):24 (4, 2):24
    Rest, (Delta_A,u):Anzahl  (2, 0):8 (3, 1):46 (4, 2):48
    von K2 getroffen (Delta_A,u,B,R,a_b):Anzahl  (3, 1, 3, 0, 1):4
B11 char 2: Quelle 384 | Rest 368 [3:160 4:208]
    K1a 368 [3:160 4:208] | K1b(bedingt) 368 [3:160 4:208] | K2 360 [3:152 4:208]
    K1a+K2 360 [3:152 4:208] | K1a+K1b+K2 360 [3:152 4:208]
    Rest, (Delta_A, Schlupf Delta_A-B-R):Anzahl  (3, 0):64 (3, 1):96 (4, 1):96 (4, 2):112
    Rest, (Delta_A,u):Anzahl  (3, 1):160 (4, 2):208
    von K2 getroffen (Delta_A,u,B,R,a_b):Anzahl  (3, 1, 3, 0, 1):8
    von K1b getroffen (Delta_A,u,N,k_H,L):Anzahl  
B11 char 0: Quelle 286 | Rest 286 [2:14 3:120 4:152]
    K1a 286 [2:14 3:120 4:152] | K1b(bedingt) 286 [2:14 3:120 4:152] | K2 278 [2:14 3:112 4:152]
    K1a+K2 278 [2:14 3:112 4:152] | K1a+K1b+K2 278 [2:14 3:112 4:152]
    Rest, (Delta_A, Schlupf Delta_A-B-R):Anzahl  (2, 0):14 (3, 0):64 (3, 1):56 (4, 1):72 (4, 2):80
    Rest, (Delta_A,u):Anzahl  (2, 0):14 (3, 1):120 (4, 2):152
    von K2 getroffen (Delta_A,u,B,R,a_b):Anzahl  (3, 1, 3, 0, 1):8
C11 char 2: Quelle 2163 | Rest 2163 [3:48 4:202 5:584 6:613 7:609 8:107]
    K1a 2163 [3:48 4:202 5:584 6:613 7:609 8:107] | K1b(bedingt) 2163 [3:48 4:202 5:584 6:613 7:609 8:107] | K2 2127 [3:42 4:194 5:563 6:612 7:609 8:107]
    K1a+K2 2127 [3:42 4:194 5:563 6:612 7:609 8:107] | K1a+K1b+K2 2127 [3:42 4:194 5:563 6:612 7:609 8:107]
    Rest, (Delta_A, Schlupf Delta_A-B-R):Anzahl  (3, 0):44 (3, 1):4 (4, 0):56 (4, 1):144 (4, 2):2 (5, 0):32 (5, 1):160 (5, 2):364 (5, 3):28 (6, 1):43 (6, 2):234 (6, 3):336 (7, 2):81 (7, 3):254 (7, 4):274 (8, 3):21 (8, 4):50 (8, 5):36
    Rest, (Delta_A,u):Anzahl  (3, 0):20 (3, 1):28 (4, 0):10 (4, 1):176 (4, 2):16 (5, 1):168 (5, 2):416 (6, 2):419 (6, 3):194 (7, 3):609 (8, 4):107
    von K2 getroffen (Delta_A,u,B,R,a_b):Anzahl  (3, 1, 3, 0, 1):6 (4, 1, 4, 0, 1):8 (5, 2, 4, 0, 2):12 (5, 2, 4, 1, 2):4 (5, 2, 5, 0, 1):3 (5, 2, 5, 0, 2):2 (6, 2, 5, 0, 2):1
    von K1b getroffen (Delta_A,u,N,k_H,L):Anzahl  
C11 char 0: Quelle 1260 | Rest 1260 [3:32 4:146 5:340 6:361 7:327 8:54]
    K1a 1260 [3:32 4:146 5:340 6:361 7:327 8:54] | K1b(bedingt) 1260 [3:32 4:146 5:340 6:361 7:327 8:54] | K2 1228 [3:26 4:138 5:323 6:360 7:327 8:54]
    K1a+K2 1228 [3:26 4:138 5:323 6:360 7:327 8:54] | K1a+K1b+K2 1228 [3:26 4:138 5:323 6:360 7:327 8:54]
    Rest, (Delta_A, Schlupf Delta_A-B-R):Anzahl  (3, 0):32 (4, 0):56 (4, 1):88 (4, 2):2 (5, 0):32 (5, 1):116 (5, 2):192 (6, 1):37 (6, 2):192 (6, 3):132 (7, 2):75 (7, 3):168 (7, 4):84 (8, 3):14 (8, 4):40
    Rest, (Delta_A,u):Anzahl  (3, 0):12 (3, 1):20 (4, 0):10 (4, 1):136 (5, 1):100 (5, 2):240 (6, 2):275 (6, 3):86 (7, 3):327 (8, 4):54
    von K2 getroffen (Delta_A,u,B,R,a_b):Anzahl  (3, 1, 3, 0, 1):6 (4, 1, 4, 0, 1):8 (5, 2, 4, 0, 2):8 (5, 2, 4, 1, 2):4 (5, 2, 5, 0, 1):3 (5, 2, 5, 0, 2):2 (6, 2, 5, 0, 2):1
E11 char 2: Quelle 397 | Rest 383 [2:60 3:161 4:162]
    K1a 365 [2:60 3:159 4:146] | K1b(bedingt) 331 [2:45 3:140 4:146] | K2 378 [2:60 3:156 4:162]
    K1a+K2 360 [2:60 3:154 4:146] | K1a+K1b+K2 326 [2:45 3:135 4:146]
    Rest, (Delta_A, Schlupf Delta_A-B-R):Anzahl  (2, 0):20 (2, 1):40 (3, 0):40 (3, 1):84 (3, 2):37 (4, 0):8 (4, 1):54 (4, 2):74 (4, 3):26
    Rest, (Delta_A,u):Anzahl  (2, 0):17 (2, 1):43 (3, 1):161 (4, 2):162
    von K2 getroffen (Delta_A,u,B,R,a_b):Anzahl  (3, 1, 3, 0, 1):5
    von K1b getroffen (Delta_A,u,N,k_H,L):Anzahl  (2, 1, 3, 9, 15):15 (3, 1, 2, 7, 9):12 (3, 1, 3, 9, 15):9 (4, 2, 2, 7, 9):16
E11 char 0: Quelle 228 | Rest 222 [2:33 3:93 4:96]
    K1a 222 [2:33 3:93 4:96] | K1b(bedingt) 222 [2:33 3:93 4:96] | K2 217 [2:33 3:88 4:96]
    K1a+K2 217 [2:33 3:88 4:96] | K1a+K1b+K2 217 [2:33 3:88 4:96]
    Rest, (Delta_A, Schlupf Delta_A-B-R):Anzahl  (2, 0):20 (2, 1):13 (3, 0):39 (3, 1):41 (3, 2):13 (4, 0):8 (4, 1):39 (4, 2):45 (4, 3):4
    Rest, (Delta_A,u):Anzahl  (2, 0):15 (2, 1):18 (3, 1):93 (4, 2):96
    von K2 getroffen (Delta_A,u,B,R,a_b):Anzahl  (3, 1, 3, 0, 1):5
```

**hergeleitet (Prosa)** — Wachstumspaare der A-Profile aus `rest_orig.growth`:

```text
A9 growth (k_H,L): [(9, 17)]
A10 growth (k_H,L): [(9, 16), (9, 17), (9, 18)]
A11 growth (k_H,L): [(9, 15), (9, 16), (9, 17), (9, 18)]
```

### A.2 Lineares Programm der Steigung

**hergeleitet (Prosa)** — Die Brüche sind mit `limit_denominator(5000)` aus Gleitkommalösungen zurückgewonnen. Die Zeilen „Was-waere-wenn“ sind Empfindlichkeitsrechnungen, keine hergeleiteten Ungleichungen.

```python
# Transfertest: lineares Programm der Steigungsrechnung (m normiert auf 1, Charakteristik 2).
# Zeilen: Kette, DIM1-DIM3, R43, Q19, LPQ mit Kappen fuer delta_T (Quellen siehe Bericht).
# Ausgabe: min x = 5r/m - 24 und Steigung (24+x)/5, je Zusatzzeile.
from fractions import Fraction as Fr
import numpy as np
from scipy.optimize import linprog

V=['x','v','g','d','e','h','n','s','t','B','R','EE','eps','sig','nu','dT','kap','u','dO','q','us']
ix={k:i for i,k in enumerate(V)}
def row(**kw):
    r=np.zeros(len(V))
    for k,c in kw.items(): r[ix[k]]=c
    return r
def model(r43=True,q19=True,lpq=True,extra=()):
    Aeq,beq,A,b=[],[],[],[]
    eq=lambda r,c:(Aeq.append(r),beq.append(c)); le=lambda r,c:(A.append(r),b.append(c))
    eq(row(x=1,v=-1,g=-1,d=-2,e=-2,h=-1),0)                 # DIM1
    eq(row(s=5,x=8,g=-10,d=-15,e=-15,h=-5),3)               # DIM2
    eq(row(n=5,x=3,g=-5,d=-5,e=-5),3)                       # DIM3
    eq(row(v=1,n=-1,s=1),0)                                 # v=n-s
    le(row(s=1,t=-1,B=-1),0); le(row(t=2,B=-1,EE=-1),0); le(row(t=2,B=-1,nu=-2),0); le(row(t=2,B=-1,R=-2),0)
    le(row(EE=1,d=-1),0); le(row(EE=1,R=-2),0); le(row(B=1,R=1,eps=-1,sig=-1),0)
    le(row(eps=1,g=-1,d=-2),0); le(row(nu=1,sig=1,g=-1,d=-2),0); le(row(nu=1,eps=-1),0)
    le(row(t=1,s=-1),0); le(row(t=1,n=-1,B=1),0); le(row(B=1,n=-1),0); le(row(R=1,d=-1),0)
    if r43:
        le(row(s=1,t=-1,kap=-3,nu=-4),0); le(row(kap=1,B=-1),0); le(row(kap=1,B=-1,EE=-1,t=2),0)
    if q19: le(row(B=1,R=1,g=-2,d=-4,nu=1),0)
    if lpq:
        le(row(n=5,B=-6,v=-5,nu=-4,h=-1,EE=-3,dT=-1),0)
        le(row(dT=1,h=-1,v=-1,B=-1),0); le(row(dT=1,v=-2,B=-1),0); le(row(dT=1,n=-2,B=2),0)
    else: eq(row(dT=1),0)
    # Hilfsgroessen des Paarraums (Restprofile Abschnitt 3): u, d_Omega, q, u_S
    le(row(dO=1,d=-1),0); le(row(q=1,g=-1,d=-1),0)
    le(row(u=1,nu=1,g=-1,dO=-1,q=-1),0)                     # nu <= ell0 = g+dO+q-u
    le(row(us=1,u=-1),0); le(row(us=1,d=-1,q=-1),0)
    le(row(sig=1,us=-1),0); le(row(eps=1,nu=-1,us=-1),0)
    le(row(eps=1,sig=1,u=-1,g=-1,dO=-1,q=-1),0)             # eps+sig <= 2u+ell0
    for r,c in extra: le(r,c)
    return Aeq,beq,A,b
def solve(label,**kw):
    Aeq,beq,A,b=model(**kw)
    c=row(x=1)
    res=linprog(c,A_ub=np.array(A),b_ub=np.array(b),A_eq=np.array(Aeq),b_eq=np.array(beq),bounds=[(0,None)]*len(V),method='highs')
    x=res.fun; fx=Fr(x).limit_denominator(5000); sl=(24+fx)/5
    pt={k:str(Fr(float(res.x[ix[k]])).limit_denominator(5000)) for k in V if abs(res.x[ix[k]])>1e-9}
    print(f'{label}: min x = {x:.9f} ~ {fx}, Steigung ~ {sl} = {float(sl):.6f}')
    print('      Ecke:',pt)
    return res
solve('Kalibrierung, nur Kette',r43=False,q19=False,lpq=False)
solve('Kalibrierung, Kette+Q19+LPQ (ohne R43)',r43=False)
solve('Bezug: Kette+Q19+LPQ+R43')
print('--- Kandidat K1 ---')
solve('K1a: delta_T <= 2N',extra=[(row(dT=1,n=-2,B=2),0)])
solve('K1b (bedingt): delta_T <= u+N',extra=[(row(dT=1,u=-1,n=-1,B=1),0)])
solve('Was-waere-wenn: delta_T <= N',extra=[(row(dT=1,n=-1,B=1),0)])
solve('Was-waere-wenn: delta_T = 0',extra=[(row(dT=1),0)])
print('--- Kandidat K2 ---')
solve('K2: B+R <= Delta_A = g+u+dO+q',extra=[(row(B=1,R=1,g=-1,u=-1,dO=-1,q=-1),0)])
for th in (Fr(1,20),Fr(1,10),Fr(1,4)):
    solve(f'Was-waere-wenn: B+R <= (1-{th})*(g+u+dO+q)',extra=[(row(B=1,R=1,g=-float(1-th),u=-float(1-th),dO=-float(1-th),q=-float(1-th)),0)])
solve('Was-waere-wenn: B+R <= 2u-1/2*(B) (Saettigungsdefizit linear in B)',extra=[(row(B=1.5,R=1,u=-2),0)])
solve('Was-waere-wenn: u <= d (statt u <= g+dO+q-nu)',extra=[(row(u=1,d=-1),0)])
```

```text
Kalibrierung, nur Kette: min x = 0.193548387 ~ 6/31, Steigung ~ 150/31 = 4.838710
      Ecke: {'x': '6/31', 'd': '3/31', 'n': '18/31', 's': '18/31', 't': '6/31', 'B': '12/31', 'eps': '6/31', 'sig': '6/31', 'u': '6/31', 'dO': '3/31', 'q': '3/31', 'us': '6/31'}
Kalibrierung, Kette+Q19+LPQ (ohne R43): min x = 0.209115282 ~ 78/373, Steigung ~ 1806/373 = 4.841823
      Ecke: {'x': '78/373', 'd': '39/373', 'n': '216/373', 's': '216/373', 't': '72/373', 'B': '144/373', 'R': '12/373', 'EE': '24/373', 'eps': '78/373', 'sig': '78/373', 'dT': '144/373', 'u': '78/373', 'dO': '39/373', 'q': '39/373', 'us': '78/373'}
Bezug: Kette+Q19+LPQ+R43: min x = 0.216867470 ~ 18/83, Steigung ~ 402/83 = 4.843373
      Ecke: {'x': '18/83', 'd': '9/83', 'n': '48/83', 's': '48/83', 't': '12/83', 'B': '36/83', 'eps': '18/83', 'sig': '18/83', 'dT': '24/83', 'kap': '12/83', 'u': '18/83', 'dO': '9/83', 'q': '9/83', 'us': '18/83'}
--- Kandidat K1 ---
K1a: delta_T <= 2N: min x = 0.216867470 ~ 18/83, Steigung ~ 402/83 = 4.843373
      Ecke: {'x': '18/83', 'd': '9/83', 'n': '48/83', 's': '48/83', 't': '12/83', 'B': '36/83', 'eps': '18/83', 'sig': '18/83', 'dT': '24/83', 'kap': '12/83', 'u': '18/83', 'dO': '9/83', 'q': '9/83', 'us': '18/83'}
K1b (bedingt): delta_T <= u+N: min x = 0.216867470 ~ 18/83, Steigung ~ 402/83 = 4.843373
      Ecke: {'x': '18/83', 'd': '9/83', 'n': '48/83', 's': '48/83', 't': '12/83', 'B': '36/83', 'eps': '18/83', 'sig': '18/83', 'dT': '24/83', 'kap': '12/83', 'u': '18/83', 'dO': '9/83', 'q': '9/83', 'us': '18/83'}
Was-waere-wenn: delta_T <= N: min x = 0.225352113 ~ 16/71, Steigung ~ 344/71 = 4.845070
      Ecke: {'x': '16/71', 'd': '8/71', 'n': '41/71', 's': '41/71', 't': '13/71', 'B': '28/71', 'R': '4/71', 'EE': '8/71', 'eps': '16/71', 'sig': '16/71', 'dT': '13/71', 'kap': '28/213', 'u': '16/71', 'dO': '8/71', 'q': '8/71', 'us': '16/71'}
Was-waere-wenn: delta_T = 0: min x = 0.240000000 ~ 6/25, Steigung ~ 606/125 = 4.848000
      Ecke: {'x': '6/25', 'd': '3/25', 'n': '72/125', 's': '72/125', 't': '12/125', 'B': '12/25', 'eps': '6/25', 'sig': '6/25', 'kap': '4/25', 'u': '6/25', 'dO': '3/25', 'q': '3/25', 'us': '6/25'}
--- Kandidat K2 ---
K2: B+R <= Delta_A = g+u+dO+q: min x = 0.216867470 ~ 18/83, Steigung ~ 402/83 = 4.843373
      Ecke: {'x': '18/83', 'd': '9/83', 'n': '48/83', 's': '48/83', 't': '12/83', 'B': '36/83', 'eps': '18/83', 'sig': '18/83', 'dT': '24/83', 'kap': '12/83', 'u': '18/83', 'dO': '9/83', 'q': '9/83', 'us': '18/83'}
Was-waere-wenn: B+R <= (1-1/20)*(g+u+dO+q): min x = 0.218950064 ~ 171/781, Steigung ~ 3783/781 = 4.843790
      Ecke: {'x': '171/781', 'g': '9/781', 'd': '81/781', 'n': '456/781', 's': '456/781', 't': '114/781', 'B': '342/781', 'eps': '171/781', 'sig': '171/781', 'dT': '228/781', 'kap': '114/781', 'u': '180/781', 'dO': '81/781', 'q': '90/781', 'us': '171/781'}
Was-waere-wenn: B+R <= (1-1/10)*(g+u+dO+q): min x = 0.221311475 ~ 27/122, Steigung ~ 591/122 = 4.844262
      Ecke: {'x': '27/122', 'g': '3/122', 'd': '6/61', 'n': '36/61', 's': '36/61', 't': '9/61', 'B': '27/61', 'eps': '27/122', 'sig': '27/122', 'dT': '18/61', 'kap': '9/61', 'u': '15/61', 'dO': '6/61', 'q': '15/122', 'us': '27/122'}
Was-waere-wenn: B+R <= (1-1/4)*(g+u+dO+q): min x = 0.230769231 ~ 3/13, Steigung ~ 63/13 = 4.846154
      Ecke: {'x': '3/13', 'g': '1/13', 'd': '1/13', 'n': '8/13', 's': '8/13', 't': '2/13', 'B': '6/13', 'eps': '3/13', 'sig': '3/13', 'dT': '4/13', 'kap': '2/13', 'u': '4/13', 'dO': '1/13', 'q': '2/13', 'us': '3/13'}
Was-waere-wenn: B+R <= 2u-1/2*(B) (Saettigungsdefizit linear in B): min x = 0.238410596 ~ 36/151, Steigung ~ 732/151 = 4.847682
      Ecke: {'x': '36/151', 'g': '18/151', 'd': '9/151', 'n': '96/151', 's': '96/151', 't': '24/151', 'B': '72/151', 'eps': '36/151', 'sig': '36/151', 'dT': '48/151', 'kap': '24/151', 'u': '54/151', 'dO': '9/151', 'q': '27/151', 'us': '36/151'}
Was-waere-wenn: u <= d (statt u <= g+dO+q-nu): min x = 0.255319149 ~ 12/47, Steigung ~ 228/47 = 4.851064
      Ecke: {'x': '12/47', 'd': '6/47', 'n': '27/47', 's': '27/47', 't': '9/47', 'B': '18/47', 'eps': '12/47', 'sig': '6/47', 'nu': '6/47', 'dT': '3/47', 'u': '6/47', 'dO': '6/47', 'q': '6/47', 'us': '6/47'}
```

### A.3 Kleinstfalltest über GF(2⁸) und Matrixräume über GF(2)

**hergeleitet (Prosa)** — Fester Startwert des Zufallsgenerators (`random.seed(20261206)`). `split` ist die Zahl der aufgespaltenen Summanden, `lauf` zählt die Basiswechsel. „alle Pruefungen“ fasst zusammen: u = |Ω|−rk γ_Ω, (u_B,w_B) ∈ 𝒟, die Identität (b), dim δ(𝒟) = dim 𝒟−a″, beide Ungleichungen, Z∩K′ = 0 und dim Z = ρ_J.

```python
# Kleinstfalltest ueber GF(2^8): echte Brent-Zerlegungen von <3,2,m> (Strassen-Bloecke auf den
# Zeilen 0,1 und triviale Produkte fuer Zeile 2), zufaelliger Basiswechsel, Normierung a_0 = 1.
# Geprueft wird die lineare Algebra von Kandidat K2 (Paarraum, delta-Abbildung, Identitaet).
import random, itertools
random.seed(20261206)
# --- GF(256), Polynom x^8+x^4+x^3+x+1
EXP=[0]*512; LOG=[0]*256; x=1
for i in range(255):
    EXP[i]=x; LOG[x]=i
    x^=(x<<1); x^=0x11b if x&0x100 else 0
    # obige Zeile: Multiplikation mit 3 (Erzeuger)
for i in range(255,512): EXP[i]=EXP[i-255]
def mul(a,b): return 0 if a==0 or b==0 else EXP[LOG[a]+LOG[b]]
def inv(a): return EXP[255-LOG[a]]
def rref(rows):
    rows=[r[:] for r in rows]; piv=[]; rk=0
    ncol=len(rows[0]) if rows else 0
    for c in range(ncol):
        p=next((i for i in range(rk,len(rows)) if rows[i][c]),None)
        if p is None: continue
        rows[rk],rows[p]=rows[p],rows[rk]
        iv=inv(rows[rk][c]); rows[rk]=[mul(iv,v) for v in rows[rk]]
        for i in range(len(rows)):
            if i!=rk and rows[i][c]:
                f=rows[i][c]; rows[i]=[v^mul(f,w) for v,w in zip(rows[i],rows[rk])]
        piv.append(c); rk+=1
    return rows[:rk],piv
def rank(rows): return len(rref(rows)[1]) if rows else 0
def kernel(M,ncol):
    """Basis von {x: M x = 0}, M als Liste von Zeilen."""
    if not M: return [[1 if i==j else 0 for i in range(ncol)] for j in range(ncol)]
    R,piv=rref(M); free=[c for c in range(ncol) if c not in piv]; out=[]
    for f in free:
        v=[0]*ncol; v[f]=1
        for r,c in zip(R,piv): v[c]=r[f]
        out.append(v)
    return out
def matmul(A,B): return [[__import__('functools').reduce(lambda s,k:s^mul(A[i][k],B[k][j]),range(len(B)),0) for j in range(len(B[0]))] for i in range(len(A))]
def T(A): return [list(r) for r in zip(*A)]
def minv(A):
    n=len(A); M=[A[i][:]+[1 if i==j else 0 for j in range(n)] for i in range(n)]
    R,piv=rref(M); assert piv[:n]==list(range(n)); return [r[n:] for r in R]
def rnd_gl(n):
    while True:
        A=[[random.randrange(256) for _ in range(n)] for _ in range(n)]
        if rank(A)==n: return A
def cw(u,v): return [mul(a,b) for a,b in zip(u,v)]
def add(u,v): return [a^b for a,b in zip(u,v)]
def span_dim(vs): return rank([v for v in vs]) if vs else 0
def in_span(v,basis): return span_dim(basis+[v])==span_dim(basis)

def base_decomposition(m,splits=0):
    """Liste (alpha 3x2, beta 2xm, gamma mx3) ueber GF(2); m gerade."""
    out=[]
    def E(r,c,i,j):
        M=[[0]*c for _ in range(r)]
        for (a,b) in zip(i,j): M[a][b]^=1
        return M
    for blk in range(m//2):
        k0,k1=2*blk,2*blk+1
        A=lambda *ij:E(3,2,[p for p,_ in ij],[q for _,q in ij])
        Bm=lambda *jk:E(2,m,[p for p,_ in jk],[(k0,k1)[q] for _,q in jk])
        Cm=lambda *ik:E(m,3,[(k0,k1)[q] for _,q in ik],[p for p,_ in ik])   # gamma[k][i] fuer C_ik
        out+= [(A((0,0),(1,1)),Bm((0,0),(1,1)),Cm((0,0),(1,1))),      # M1 -> C00,C11
               (A((1,0),(1,1)),Bm((0,0)),      Cm((1,0),(1,1))),      # M2 -> C10,C11
               (A((0,0)),      Bm((0,1),(1,1)),Cm((0,1),(1,1))),      # M3 -> C01,C11
               (A((1,1)),      Bm((1,0),(0,0)),Cm((0,0),(1,0))),      # M4 -> C00,C10
               (A((0,0),(0,1)),Bm((1,1)),      Cm((0,0),(0,1))),      # M5 -> C00,C01
               (A((1,0),(0,0)),Bm((0,0),(0,1)),Cm((1,1))),            # M6 -> C11
               (A((0,1),(1,1)),Bm((1,0),(1,1)),Cm((0,0)))]            # M7 -> C00
    for j in range(2):
        for k in range(m):
            out.append((E(3,2,[2],[j]),E(2,m,[j],[k]),E(m,3,[k],[2])))
    # Aufspaltung (nicht minimal): alpha = (alpha+rho) + rho mit Rang(alpha+rho) = 2
    base=len(out)
    for sidx in range(splits):
        al,be,ga=out[base-1-sidx]; j=next(jj for jj in range(2) if al[2][jj])
        rho=E(3,2,[sidx%2],[1-j]); al2=[[al[i][jj]^rho[i][jj] for jj in range(2)] for i in range(3)]
        out[base-1-sidx]=(al2,be,ga); out.append((rho,be,ga))
    return out
def brent_ok(dec,m):
    for i,j,j2,k,k2,i2 in itertools.product(range(3),range(2),range(2),range(m),range(m),range(3)):
        s=0
        for al,be,ga in dec: s^=mul(mul(al[i][j],be[j2][k]),ga[k2][i2])
        if s!=(1 if (j==j2 and k==k2 and i==i2) else 0): return False
    return True

def run(m,trial,splits=0):
    dec=base_decomposition(m,splits); assert brent_ok(dec,m)
    while True:
        X,Y,Z=rnd_gl(3),rnd_gl(2),rnd_gl(m)
        Xi,Yi,Zi=minv(X),minv(Y),minv(Z)
        d2=[(matmul(matmul(T(X),al),T(Y)),matmul(matmul(T(Yi),be),T(Z)),matmul(matmul(T(Zi),ga),T(Xi))) for al,be,ga in dec]
        if all(al[0][0] for al,_,_ in d2): break
    dec=[]
    for al,be,ga in d2:
        s=al[0][0]; si=inv(s)
        dec.append(([[mul(si,v) for v in r] for r in al],[[mul(s,v) for v in r] for r in be],ga))
    assert brent_ok(dec,m)
    r=len(dec)
    a=[[al[i][0] for al,_,_ in dec] for i in range(3)]; b=[[al[i][1] for al,_,_ in dec] for i in range(3)]
    Om=[t for t in range(r) if any(b[i][t]!=mul(b[0][t],a[i][t]) for i in (1,2))]; Y_=[t for t in range(r) if t not in Om]
    c=[add(b[i],cw(a[i],b[0])) for i in range(3)]
    ind=lambda S:[1 if t in S else 0 for t in range(r)]
    resO=lambda v:[v[t] if t in Om else 0 for t in range(r)]
    Q=[[be[1][k] for _,be,_ in dec] for k in range(m)]   # Basis von J: Q e_k
    P=[[be[0][k] for _,be,_ in dec] for k in range(m)]   # pi(Q e_k)
    assert rank(Q)==m
    Gam=[[dec[t][2][k][i] for t in range(r)] for k in range(m) for i in range(3)]   # 3m Zeilen, r Spalten
    Kp=kernel(Gam,r); assert len(Kp)==r-3*m
    for i in range(3):
        for k in range(m): assert not any(sum_ for sum_ in [__import__('functools').reduce(lambda s,t:s^mul(row[t],cw(a[i],Q[k])[t]),range(r),0) for row in Gam])
    # U = K' cap F^Omega
    M=[[v[t] for v in Kp] for t in Y_]; U=kernel(M,len(Kp)); u=len(U)
    rkgam=rank([[dec[t][2][k][i] for k in range(m) for i in range(3)] for t in Om]) if Om else 0
    # Paarraum D = {(f,w) in K'^2 : w = b0 f auf Y}
    M=[[mul(b[0][t],v[t]) for v in Kp]+[v[t] for v in Kp] for t in Y_]
    Dk=kernel(M,2*len(Kp))
    comb=lambda co:[__import__('functools').reduce(lambda s,i:s^mul(co[i],Kp[i][t]),range(len(Kp)),0) for t in range(r)]
    Dpairs=[(comb(x[:len(Kp)]),comb(x[len(Kp):])) for x in Dk]
    delta=lambda f,w:add(cw(b[0],f),w)
    dimD=len(Dk); img=[delta(f,w) for f,w in Dpairs]; dim_img=span_dim(img)
    assert all(all(v[t]==0 for t in Y_) for v in img)
    # A'' = {f in K' : b0 f in K'}
    M=[[__import__('functools').reduce(lambda s,t:s^mul(row[t],mul(b[0][t],v[t])),range(r),0) for v in Kp] for row in Gam]
    a2=len(kernel(M,len(Kp)))
    # J^3_0 und Dreiecksfehler
    M=[[mul(a[i][t],Q[k][t]) for i in range(3) for k in range(m)] for t in range(r)]
    J0=kernel(M,3*m); rhoJ=len(J0)
    ident=True; inD=True; Psi=[]; Zs=[]
    for x in J0:
        j=[[__import__('functools').reduce(lambda s,k:s^mul(x[i*m+k],Q[k][t]),range(m),0) for t in range(r)] for i in range(3)]
        pj=[[__import__('functools').reduce(lambda s,k:s^mul(x[i*m+k],P[k][t]),range(m),0) for t in range(r)] for i in range(3)]
        th=[0]*r; uB=[0]*r; wB=[0]*r
        for i in range(3):
            th=add(th,cw(b[i],j[i])); uB=add(uB,cw(a[i],pj[i])); wB=add(wB,cw(b[i],pj[i]))
        uB=add(uB,th)
        inD&=in_span(uB,Kp) and in_span(wB,Kp) and all(wB[t]==mul(b[0][t],uB[t]) for t in Y_)
        psi=lambda i:resO(add(pj[i],cw(b[0],j[i])))
        rhs=add(cw(c[1],psi(1)),cw(c[2],psi(2)))
        ident&=(delta(uB,wB)==rhs); Psi.append(rhs); Zs.append(th)
    dimPsi=span_dim(Psi); dimZ=span_dim(Zs); ZcapK=dimZ+len(Kp)-span_dim(Zs+Kp)
    # H, B = dim psi(H), c1 B + c2 B
    M=[]
    Jc=kernel(Q,r)   # Annullator von J: Zeilen l mit l.j=0
    for l in Jc:
        for i in (1,2): M.append([__import__('functools').reduce(lambda s,t:s^mul(l[t],mul(a[i][t],Q[k][t])),range(r),0) for k in range(m)])
    Hc=kernel(M,m); n=len(Hc)
    psiH=[]; cB=[]
    for x in Hc:
        h=[__import__('functools').reduce(lambda s,k:s^mul(x[k],Q[k][t]),range(m),0) for t in range(r)]
        ph=[__import__('functools').reduce(lambda s,k:s^mul(x[k],P[k][t]),range(m),0) for t in range(r)]
        ps=resO(add(ph,cw(b[0],h))); psiH.append(ps); cB+= [cw(c[1],ps),cw(c[2],ps)]
    B=span_dim(psiH); dimcB=span_dim(cB)
    # g = dim K' - dim S, d = dim C - dim K' - rho_J  (S = J P_1, C = K' P_1)
    S=[cw(a[i],Q[k]) for i in range(3) for k in range(m)]; dS=span_dim(S)
    C=[cw(a[i],v) for i in range(3) for v in Kp]; dC=span_dim(C)
    g=len(Kp)-dS; d=dC-len(Kp)-rhoJ
    nzerr=sum(1 for v in Psi if any(v))
    ok=(u==len(Om)-rkgam) and inD and ident and dim_img==dimD-a2 and dimPsi+a2<=dimD and dimcB+a2<=dimD and ZcapK==0 and dimZ==rhoJ
    print(f"m={m} split={splits} lauf={trial}: r={r} |Om|={len(Om)} dimK'={len(Kp)} g={g} d={d} rhoJ={rhoJ} u={u} "
          f"dimD={dimD} r+|Om|-6m={r+len(Om)-6*m} a''={a2} dim delta(D)={dim_img} dimPsi0={dimPsi} (J30-Elemente mit Fehler ungleich 0: {nzerr}) "
          f"n={n} B={B} dim(c1B+c2B)={dimcB} dimZ={dimZ} dim(Z cap K')={ZcapK} alle Pruefungen: {ok}")
for m,splits in ((2,0),(4,0),(6,0),(2,1),(2,2),(4,1),(4,2),(4,3),(6,1),(6,2),(6,4)):
    for trial in range(2): run(m,trial,splits)

# --- Zusatz zu K1: die Matrixraum-Schranken brauchen den algebraischen Abschluss.
# GF(8) = GF(2)[x]/(x^3+x+1); Elemente als Bitmasken.
def m8(a,b):
    r=0
    for i in range(3):
        if (b>>i)&1: r^=a<<i
    for i in (4,3):
        if (r>>i)&1: r^=0b1011<<(i-3)
    return r
def rk2(rows):   # Rang ueber GF(2), Zeilen als Bitmasken
    rows=list(rows); rk=0
    for bit in range(8):
        p=next((i for i in range(rk,len(rows)) if (rows[i]>>bit)&1),None)
        if p is None: continue
        rows[rk],rows[p]=rows[p],rows[rk]
        for i in range(len(rows)):
            if i!=rk and (rows[i]>>bit)&1: rows[i]^=rows[rk]
        rk+=1
    return rk
theta=2
# Raum {(x, theta x)}: 3x2-Matrizen ueber GF(2) (Spalten = Koordinaten von x und theta x), Dimension 3
ranks=[]
for xx in range(1,8):
    c1,c2=xx,m8(theta,xx); cols=[c1,c2]
    rowsM=[sum(((cols[j]>>i)&1)<<j for j in range(2)) for i in range(3)]
    ranks.append(rk2(rowsM))
print('GF(2), 3x2-Matrizen {(x,theta x)}: Dimension 3, Raenge der sieben Nichtnullelemente:',ranks,'; Schranke ueber dem Abschluss waere 2N-2 = 2')
ranks=[]
for xx in range(1,8):
    cols=[m8(xx,1),m8(xx,2),m8(xx,4)]
    rowsM=[sum(((cols[j]>>i)&1)<<j for j in range(3)) for i in range(3)]
    ranks.append(rk2(rowsM))
print('GF(2), 3x3-Multiplikationsmatrizen von GF(8): Dimension 3, Raenge:',ranks,'; Schranke ueber dem Abschluss fuer konstanten Rang 3 waere N-2 = 1')
```

```text
m=2 split=0 lauf=0: r=11 |Om|=1 dimK'=5 g=0 d=0 rhoJ=1 u=0 dimD=0 r+|Om|-6m=0 a''=0 dim delta(D)=0 dimPsi0=0 (J30-Elemente mit Fehler ungleich 0: 0) n=0 B=0 dim(c1B+c2B)=0 dimZ=1 dim(Z cap K')=0 alle Pruefungen: True
m=2 split=0 lauf=1: r=11 |Om|=1 dimK'=5 g=0 d=0 rhoJ=1 u=0 dimD=0 r+|Om|-6m=0 a''=0 dim delta(D)=0 dimPsi0=0 (J30-Elemente mit Fehler ungleich 0: 0) n=0 B=0 dim(c1B+c2B)=0 dimZ=1 dim(Z cap K')=0 alle Pruefungen: True
m=4 split=0 lauf=0: r=22 |Om|=2 dimK'=10 g=0 d=0 rhoJ=2 u=0 dimD=0 r+|Om|-6m=0 a''=0 dim delta(D)=0 dimPsi0=0 (J30-Elemente mit Fehler ungleich 0: 0) n=0 B=0 dim(c1B+c2B)=0 dimZ=2 dim(Z cap K')=0 alle Pruefungen: True
m=4 split=0 lauf=1: r=22 |Om|=2 dimK'=10 g=0 d=0 rhoJ=2 u=0 dimD=0 r+|Om|-6m=0 a''=0 dim delta(D)=0 dimPsi0=0 (J30-Elemente mit Fehler ungleich 0: 0) n=0 B=0 dim(c1B+c2B)=0 dimZ=2 dim(Z cap K')=0 alle Pruefungen: True
m=6 split=0 lauf=0: r=33 |Om|=3 dimK'=15 g=0 d=0 rhoJ=3 u=0 dimD=0 r+|Om|-6m=0 a''=0 dim delta(D)=0 dimPsi0=0 (J30-Elemente mit Fehler ungleich 0: 0) n=0 B=0 dim(c1B+c2B)=0 dimZ=3 dim(Z cap K')=0 alle Pruefungen: True
m=6 split=0 lauf=1: r=33 |Om|=3 dimK'=15 g=0 d=0 rhoJ=3 u=0 dimD=0 r+|Om|-6m=0 a''=0 dim delta(D)=0 dimPsi0=0 (J30-Elemente mit Fehler ungleich 0: 0) n=0 B=0 dim(c1B+c2B)=0 dimZ=3 dim(Z cap K')=0 alle Pruefungen: True
m=2 split=1 lauf=0: r=12 |Om|=2 dimK'=6 g=1 d=1 rhoJ=1 u=0 dimD=2 r+|Om|-6m=2 a''=1 dim delta(D)=1 dimPsi0=0 (J30-Elemente mit Fehler ungleich 0: 0) n=0 B=0 dim(c1B+c2B)=0 dimZ=1 dim(Z cap K')=0 alle Pruefungen: True
m=2 split=1 lauf=1: r=12 |Om|=2 dimK'=6 g=1 d=1 rhoJ=1 u=0 dimD=2 r+|Om|-6m=2 a''=1 dim delta(D)=1 dimPsi0=0 (J30-Elemente mit Fehler ungleich 0: 0) n=0 B=0 dim(c1B+c2B)=0 dimZ=1 dim(Z cap K')=0 alle Pruefungen: True
m=2 split=2 lauf=0: r=13 |Om|=3 dimK'=7 g=2 d=2 rhoJ=1 u=0 dimD=4 r+|Om|-6m=4 a''=2 dim delta(D)=2 dimPsi0=0 (J30-Elemente mit Fehler ungleich 0: 0) n=0 B=0 dim(c1B+c2B)=0 dimZ=1 dim(Z cap K')=0 alle Pruefungen: True
m=2 split=2 lauf=1: r=13 |Om|=3 dimK'=7 g=2 d=2 rhoJ=1 u=0 dimD=4 r+|Om|-6m=4 a''=2 dim delta(D)=2 dimPsi0=0 (J30-Elemente mit Fehler ungleich 0: 0) n=0 B=0 dim(c1B+c2B)=0 dimZ=1 dim(Z cap K')=0 alle Pruefungen: True
m=4 split=1 lauf=0: r=23 |Om|=3 dimK'=11 g=1 d=1 rhoJ=2 u=0 dimD=2 r+|Om|-6m=2 a''=1 dim delta(D)=1 dimPsi0=0 (J30-Elemente mit Fehler ungleich 0: 0) n=0 B=0 dim(c1B+c2B)=0 dimZ=2 dim(Z cap K')=0 alle Pruefungen: True
m=4 split=1 lauf=1: r=23 |Om|=3 dimK'=11 g=1 d=1 rhoJ=2 u=0 dimD=2 r+|Om|-6m=2 a''=1 dim delta(D)=1 dimPsi0=0 (J30-Elemente mit Fehler ungleich 0: 0) n=0 B=0 dim(c1B+c2B)=0 dimZ=2 dim(Z cap K')=0 alle Pruefungen: True
m=4 split=2 lauf=0: r=24 |Om|=4 dimK'=12 g=2 d=2 rhoJ=2 u=0 dimD=4 r+|Om|-6m=4 a''=2 dim delta(D)=2 dimPsi0=0 (J30-Elemente mit Fehler ungleich 0: 0) n=0 B=0 dim(c1B+c2B)=0 dimZ=2 dim(Z cap K')=0 alle Pruefungen: True
m=4 split=2 lauf=1: r=24 |Om|=4 dimK'=12 g=2 d=2 rhoJ=2 u=0 dimD=4 r+|Om|-6m=4 a''=2 dim delta(D)=2 dimPsi0=0 (J30-Elemente mit Fehler ungleich 0: 0) n=0 B=0 dim(c1B+c2B)=0 dimZ=2 dim(Z cap K')=0 alle Pruefungen: True
m=4 split=3 lauf=0: r=25 |Om|=5 dimK'=13 g=3 d=3 rhoJ=2 u=0 dimD=6 r+|Om|-6m=6 a''=3 dim delta(D)=3 dimPsi0=0 (J30-Elemente mit Fehler ungleich 0: 0) n=0 B=0 dim(c1B+c2B)=0 dimZ=2 dim(Z cap K')=0 alle Pruefungen: True
m=4 split=3 lauf=1: r=25 |Om|=5 dimK'=13 g=3 d=3 rhoJ=2 u=0 dimD=6 r+|Om|-6m=6 a''=3 dim delta(D)=3 dimPsi0=0 (J30-Elemente mit Fehler ungleich 0: 0) n=0 B=0 dim(c1B+c2B)=0 dimZ=2 dim(Z cap K')=0 alle Pruefungen: True
m=6 split=1 lauf=0: r=34 |Om|=4 dimK'=16 g=1 d=1 rhoJ=3 u=0 dimD=2 r+|Om|-6m=2 a''=1 dim delta(D)=1 dimPsi0=0 (J30-Elemente mit Fehler ungleich 0: 0) n=0 B=0 dim(c1B+c2B)=0 dimZ=3 dim(Z cap K')=0 alle Pruefungen: True
m=6 split=1 lauf=1: r=34 |Om|=4 dimK'=16 g=1 d=1 rhoJ=3 u=0 dimD=2 r+|Om|-6m=2 a''=1 dim delta(D)=1 dimPsi0=0 (J30-Elemente mit Fehler ungleich 0: 0) n=0 B=0 dim(c1B+c2B)=0 dimZ=3 dim(Z cap K')=0 alle Pruefungen: True
m=6 split=2 lauf=0: r=35 |Om|=5 dimK'=17 g=2 d=2 rhoJ=3 u=0 dimD=4 r+|Om|-6m=4 a''=2 dim delta(D)=2 dimPsi0=0 (J30-Elemente mit Fehler ungleich 0: 0) n=0 B=0 dim(c1B+c2B)=0 dimZ=3 dim(Z cap K')=0 alle Pruefungen: True
m=6 split=2 lauf=1: r=35 |Om|=5 dimK'=17 g=2 d=2 rhoJ=3 u=0 dimD=4 r+|Om|-6m=4 a''=2 dim delta(D)=2 dimPsi0=0 (J30-Elemente mit Fehler ungleich 0: 0) n=0 B=0 dim(c1B+c2B)=0 dimZ=3 dim(Z cap K')=0 alle Pruefungen: True
m=6 split=4 lauf=0: r=37 |Om|=7 dimK'=19 g=4 d=4 rhoJ=3 u=0 dimD=8 r+|Om|-6m=8 a''=4 dim delta(D)=4 dimPsi0=0 (J30-Elemente mit Fehler ungleich 0: 0) n=0 B=0 dim(c1B+c2B)=0 dimZ=3 dim(Z cap K')=0 alle Pruefungen: True
m=6 split=4 lauf=1: r=37 |Om|=7 dimK'=19 g=4 d=4 rhoJ=3 u=0 dimD=8 r+|Om|-6m=8 a''=4 dim delta(D)=4 dimPsi0=0 (J30-Elemente mit Fehler ungleich 0: 0) n=0 B=0 dim(c1B+c2B)=0 dimZ=3 dim(Z cap K')=0 alle Pruefungen: True
GF(2), 3x2-Matrizen {(x,theta x)}: Dimension 3, Raenge der sieben Nichtnullelemente: [2, 2, 2, 2, 2, 2, 2] ; Schranke ueber dem Abschluss waere 2N-2 = 2
GF(2), 3x3-Multiplikationsmatrizen von GF(8): Dimension 3, Raenge: [3, 3, 3, 3, 3, 3, 3] ; Schranke ueber dem Abschluss fuer konstanten Rang 3 waere N-2 = 1
```
