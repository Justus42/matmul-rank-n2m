Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: Fables Satz 1 und die Steigung 885/181 über F₂

- **Autor:** Claude Code (Opus).
- **Auftrag:** `erkundung/moonshots/claude/auftrag-opus-gegenlesung-fable-randtyp.md`, Auftragsnummer `opus-gegenlesung-fable-randtyp`.
- **Lesestand:** `main` bei `ce3be5e90370b4718fe90aa872a450765490fc09`. Das ist der Commit, der den Auftrag anlegt. Nach `main` kam er mit dem Merge von #1996 (`1f7a200`), und an diesem Stand habe ich gearbeitet. `git log ce3be5e..1f7a200` enthält nur diesen Merge. `git diff ce3be5e 1f7a200` ist leer für `lean/`, `versuche/`, `erkundung/moonshots/claude/` und die unten genannten Eingänge.
- **Gegenstand:** `erkundung/moonshots/claude/fable-randtyp-steigung.md` (Fable, #1992) mit dem Ordner `fable-randtyp-steigung/`.
- **Programme und Ausgaben:** `erkundung/moonshots/claude/opus-gegenlesung-fable-randtyp/` mit `arithmetik.py`, `kernschritt.py`, `run.sh` und `ausgaben/`. Die beiden Läufe dauern zusammen etwa zwei Minuten. `kernschritt.py` rechnet mit der Bibliothek `galois` (MIT-Lizenz). Sie ist als externe Abhängigkeit eingebunden, nicht kopiert (Protokoll 11.3). Fables Programme benutze ich nur, um seine Testverfahren zu erzeugen (`erzeuger.py`) und um seinen Lauf zu wiederholen.
- **Verbrauch:** Vier Rechenblöcke, jeder unter zwei Minuten:
  1. Fables `run.sh`;
  2. erste Läufe von `kernschritt.py`, dazu ein Versuch mit GF(4)-rationalen Farben;
  3. `arithmetik.py` und eine Gitterrechnung zu Teil 2;
  4. mein `run.sh`.
  Keine Subagenten, keine Fremdmodell-Anfragen, kein Lean-Build.
- **Kennzeichnung:**
  - *hergeleitet*: von mir hergeleitet oder Schritt für Schritt nachvollzogen;
  - *nachgerechnet*: von meinen Programmen gerechnet oder von mir neu ausgeführt;
  - *übernommen*: aus der genannten Datei, von mir nicht neu bewiesen;
  - *vermutet*: nicht belegt.

  Eine Kennzeichnung gilt bis zur nächsten. „Trägt“ heißt: Ich habe keinen Fehler gefunden. Das ist kein Status.
- **Gelesen:**
  - `CLAUDE.md` und Protokoll 11.3 (Lizenzregel).
  - Der Auftrag und der Gegenstand ganz, dazu alle Programme in `fable-randtyp-steigung/`.
  - Fables Auftrag.
  - Ganz: `char2-allgemein/chatgpt-f2-kopplungspreis-44-9.md` (Dot), `char2-allgemein/opus-gegenlesung-kopplungspreis.md` (#1977) und `char2-allgemein/chatgpt-steigung-39-8.md`.
  - `a10-a12/opus-binaerer-schritt-m10-12.md` §§1–2.2 (Lemma F).
  - Aus `versuche/`: die Liste und `V-RS-randtyp-steigung.md`.
- **Nicht gelesen:** `PROTOKOLL.md` außer 11.3, `STATUS.md` und `LOG.md`; der Auftrag liegt außerhalb der Stufen und nennt nur die Regeln 3, 5, 6, 7, 9, 11, 14 und 15. Ebenfalls nicht gelesen: `chatgpt-m18-f2-fortsetzung.md`, `chatgpt-kernungleichung.md`, `chatgpt-restprofile-9-11.md` und die Lean-Dateien selbst. Was ich daraus brauche, übernehme ich über Dot und #1977.

# Teil 1: Urteil

## 0. Urteil je Prüfpunkt

| Prüfpunkt | Urteil | Kern |
|---|---|---|
| **1.** §2: D₁ mit dim D₁ = g + d_Ω + q; alle ersten Brent-Fehler liegen darin | **trägt** | (P1) ist Schritt für Schritt richtig, auch die Surjektivität f ↦ [b₀f]. D = g + d_Ω + q folgt, weil D₁ auf Y genau Dots M_{Y,0} ist und D₁ ∩ F^Ω = U gilt. u_i(h) und u_B(j) liegen in D₁. Anmerkung zum Wortlaut: D₁ enthält die Fehler, wird aber nicht von ihnen aufgespannt. |
| **2.** §§3–5: Satz 1, besonders der Kernschritt | **trägt** | (P2), (P2′), (P3), (P4) und (P5) habe ich hergeleitet und an 688 Rahmen nachgerechnet. Der Kernschritt (Φ injektiv) ist richtig. Er braucht nur (P4), K′ ∩ Θ(J³) = 0 und (P5); Lemma F geht erst über (P5) ein. An echten Kernvektoren nachgerechnet ist er weiterhin nicht: Auch in meinen Läufen hat kein Verfahren K₂(H) ≠ 0, ebenso wenig die GF(4)-Verfahren des Repos. |
| **3.** Lineare Arithmetik zu 181·R ≥ 885·m, Randtyp | **trägt** | Das Zertifikat habe ich unabhängig nachgerechnet. Ein zulässiger Punkt mit Gleichheit in allen zehn Zeilen zeigt, dass 181/20 das genaue Optimum dieser Zeilen ist. Randtyp: dim K₂(H) = k + 2 gegen höchstens 24 (bei u = 1 höchstens 19), also k ≤ 22 (17). Meine eigene Profilzählung mit anderen Zeilen findet dieselbe erste Breite m = 209 und dieselben 105 Breiten bis 700. |
| **4.** Lage der Konstanten (§8) | **trägt mit Korrektur** | m/k ≥ 9 + 1/(β − 4), β = 6 als Grenze und 6B als ganzer Preis an der Ecke stimmen. β = 6 ist sogar aus einem zweiten Grund die Grenze: Für β ≤ 6 bindet das Profil d = 0 mit 2m = 19k, also 93/19 ohne jede Schranke für K₂. **Korrektur:** Hebel 3 („dim K₂(H) ≤ 3ρ_H + c(g + d + q − ρ_H) gäbe β nahe 6“) gilt nur für c ≤ 3. Allgemein gibt er m/k ≥ 9 + 3/(2c), denn der schlechteste Fall ist dort ρ_H = 0, nicht ρ_H = 2d. |
| **Gesamturteil** | **trägt** | Unter den Eingängen Lemma F (im binären bewegten Rahmen), q ≤ g + d (`qOm_le`), n = 3k + g + d + e mit e ≥ 0 und ρ_H ≤ u gelten Satz 1 und 181·R_{F₂}(⟨3,2,m⟩) ≥ 885·m für jedes m. Der Randtyp fällt für k ≥ 23. Ausgeführt ist der Kernschritt nur hergeleitet, nicht an echten Relationen nachgerechnet. |

## 1. Prüfpunkt 1: der Paarraum (§2)

**Hergeleitet.** Rahmen und Brent (B) wie in Fables §1; die vier Gleichungen (B) sind dasselbe wie die Brent-Identität des Verfahrens, getestet an den Matrixeinheiten x_i gᵀ, x_i g′ᵀ und w_Q yᵀ, w_π yᵀ. Daraus folgen V = K′ ⊕ Θ(J³), weil Γ∘Θ auf J³ bijektiv ist, und dim C = 3m + g + d (aus ℓ = K₀ + ρ_J + d und ρ_J = 3m − dim S).

(P1), Schritt für Schritt:
- **dim 𝔻 = D + u.** Der Kern der Projektion (f, w) ↦ f besteht aus den Paaren (0, w) mit w ∈ K′ und w = 0 auf Y, also aus 0 × U. U ⊆ D₁, denn zu f ∈ U passt w = 0.
- **Kern von δ.** δ(f, w) = b₀f + w verschwindet auf Y (Charakteristik 2), liegt also in F^Ω. δ(f, w) = 0 heißt w = b₀f ∈ K′, also f ∈ M₀. Damit ist dim δ(𝔻) = D + u − μ₀.
- **dim L₀ = g + d.** Es ist c_iQ(y) = (b_iQ(y) + a_iπ(y)) + a_i(b₀Q(y) + π(y)). Beide Klammern liegen in K′: Γ(b_iQ(y)) = e_iyᵀ = Γ(a_iπ(y)), und Γ(b₀Q(y)) = e₀yᵀ = Γ(π(y)) wegen a₀ = 1. Also liegt c_iQ(y) in K′ + a_iK′ ⊆ C, und b_iQ(y) ≡ b₀·(a_iQ(y)) modulo C, mit a_iQ(y) ∈ S ⊆ K′. Weil V = K′ + Θ(J³) und K′ ⊆ C, ist f ↦ [b₀f] von K′ nach V/C surjektiv. Es ist dim V/C = r − 3m − g − d = 2m − k − g − d und dim K′ = 2m − k, also dim L₀ = g + d.
- **D ≤ g + d + q.** Für (f, w) ∈ 𝔻 ist w ∈ K′ ⊆ C, also [b₀f] = [δ(f, w)] ∈ (F^Ω + C)/C. Der Kern von D₁ → (F^Ω + C)/C liegt in L₀.

**D = g + d_Ω + q (hergeleitet; Formel für M_{Y,0} übernommen aus Dot §4, gegengelesen in #1977).**
- Die Restriktion D₁ → K′|_Y hat das Bild M_{Y,0} = {f_Y ∈ K′|_Y : b₀f_Y ∈ K′|_Y}. Zu f_Y in M_{Y,0} hebt man f und w einzeln nach K′; dann liegt (f, w) in 𝔻.
- Ihr Kern ist D₁ ∩ F^Ω = K′ ∩ F^Ω = U. Also D = dim M_{Y,0} + u.
- Dots Formel dim M_{Y,0} = 2(dim K′ − u) − |Y| = g + d_Ω + q − u habe ich mit ρ_J = m + k + g und |Ω| = ρ_J + u + d_Ω + q nachgerechnet. Sie braucht F^Y = K′|_Y + b₀K′|_Y, und das folgt aus Θ(j)|_Y = b₀·(Σ a_i j_i)|_Y mit Σ a_i j_i ∈ S.

**Die ersten Brent-Fehler liegen in D₁ (hergeleitet).**
- **(P2):** Γ(u_i(h)) = e₀y_iᵀ + e_iyᵀ + e₀y_iᵀ + e_iyᵀ = 0. Dabei ist a_ib₀h = b₀Q(y_i). Γ(w_i(h)) = 0. b₀u_i + w_i = (b_i + a_ib₀)ψ = c_iψ, und c_i verschwindet auf Y, weil dort b = b₀a.
- **(P3):** Für j ∈ J³₀ ist Θ(j)|_Y = 0. Also ist w_B = b₀u_B auf Y, und beide liegen in K′.

**Anmerkung zum Wortlaut (hergeleitet).** Die Tafel nennt D „die Dimension des Raums aller ersten Brent-Fehler“. D₁ ist aber über die Paarbedingung erklärt. Die Fehler liegen darin, spannen D₁ aber nicht notwendig auf. Für den Satz ist nur die Inklusion nötig, und so wird sie auch benutzt.

**Nachgerechnet** (`kernschritt.py`, eigene Körperarithmetik über GF(2¹⁶) mit anderem Minimalpolynom als Fable, 688 Rahmen). Geprüft und bestätigt:
- Brent im Rahmen;
- U ⊆ D₁, dim L₀ = g + d, D ≤ g + d + q und D = g + d_Ω + q;
- u_i(h) ∈ D₁ und die Gleichung δ(u_i, w_i) = c_iψ;
- u_B ∈ D₁ für eine Basis von J³₀.

Die Läufe umfassen die binären Verfahren HK5–7, b79 und b89, sechs GF(4)-Verfahren aus `erkundung/steigung-fuenf/pappus/` (m = 13 bis 27, je zwei Zufallsrahmen und zwei GF(4)-rationale Farben) und 600 Testverfahren aus Fables Erzeuger. Spannweite: g bis 10, d bis 17, q bis 3, D bis 23, u bis 10, μ₀ bis 11.

## 2. Prüfpunkt 2: Satz 1 (§§3–5)

**(P2′), hergeleitet.**
- **Wahl von λ:** Auf Ω ist (c₁, c₂) ≠ 0, denn N = (a₁c₂ + a₂c₁, c₂, c₁) ≠ 0 auf Ω: L_t hat Rang 2 und g, g′ sind unabhängig. Über einem unendlichen Körper gibt es deshalb λ mit c_λ ≠ 0 auf ganz Ω.
- **B ≤ D + u − μ₀:** Die Abbildung h ↦ c_λψ(h) = δ(u_λ(h), w_λ(h)) hat den Rang von ψ_Ω, also B, und ihr Bild liegt in δ(𝔻).
- **EE ⊆ M₀:** Für h ∈ E ist c_iψ(h) = 0 überall, denn auf Y ist c_i = 0 und auf Ω ist ψ = 0. Also ist b₀u_i(h) = w_i(h) ∈ K′.

**(P4), hergeleitet.** p_k = u_k + a_kψ + b_kh gilt auch für k = 0 (u₀ = 0). π(j_i) = Σ_k p_k(T_ik) ist linear. Nach Multiplikation mit a_i und Addition von Σ b_ij_i folgt die Identität in Charakteristik 2. Für eine obere Dreiecksmatrix fallen die Diagonalterme links weg (2a_ib_i = 0), und es bleibt N·z mit z = (T₁₂, T₀₂, T₀₁). Ist aᵀTa = 0, so ist Ta ∈ J³₀ und ũ(T) = u_B(Ta).

**(P5), hergeleitet.**
- ζ = a × z hat Einträge in HP₁ ⊆ J, und a·ζ = 0. N·z = Θ(ζ) (Vorzeichen fallen in Charakteristik 2 weg).
- Θ ist auf ganz J³ injektiv, denn Γ∘Θ ist bijektiv. Mehr als die Injektivität auf J³₀ braucht man nicht.
- Aus a × z = 0 und a₀ = 1 folgt z = z₀a. Dann liegen z₀, a₁z₀ und a₂z₀ in H, also z₀ ∈ W = 0 (Lemma F mit κ ≠ 0).
- Der Rest ist diagonal, und Lemma F gibt T = 0.

**Der Kernschritt, hergeleitet.** Sei T ∈ K₂(E) mit Φ(T) = 0.
1. Auf Ω ist Ψ(T) = 0, weil alle Einträge in E liegen. Ebenso sind dort die e_i(T) = 0, nach Φ.
2. (P4) gibt auf Ω also N·z = u_B(Ta).
3. Auf Y ist N = 0, und u_B(Ta)|_Y = 0 nach Φ.
4. Also gilt N·z = u_B(Ta) in V. Links steht Θ(ζ) ∈ Θ(J³), rechts ein Element von K′. Wegen V = K′ ⊕ Θ(J³) sind beide null.
5. (P5) gibt T = 0.

Die Zielräume sind richtig bemessen:
- e_i(T) = u₁(T_i1) + u₂(T_i2) liegt in EE;
- u_B(Ta)|_Y liegt in D₁|_Y, und dieser Raum hat die Dimension D − u, weil der Kern der Restriktion U ist.

Mit dim K₂(H) − dim K₂(E) ≤ 6B folgt dim K₂(H) ≤ 6B + 3 dim EE + (D − u). Mit (P2′) folgt daraus 7D + 5u − 3μ₀, und mit u ≤ D und q ≤ g + d folgen 12(g + d + q) und 24(g + d). Einen Fehler habe ich nicht gefunden.

**Was der Kernschritt nicht braucht (hergeleitet).** Die Folgerung „Φ(T) = 0 ⇒ N·z = 0“ benutzt Lemma F nicht. Auch (P1)–(P4) und (P2′) brauchen es nicht: Sie gelten für jedes Verfahren der Charakteristik 2 im skalierten Rahmen. Lemma F geht nur über (P5) ein, also über W = 0 und den Diagonalteil. Deshalb prüft `kernschritt.py` auch an Verfahren, die nicht binär sind, die allgemeine Form

  dim K₂(H) ≤ 6B + 3 dim EE + (D − u) + dim ker Φ, mit ker Φ ⊆ ker(T ↦ N·z).

**Nachgerechnet.**
- (P4) gilt für drei zufällige T in jedem Rahmen, mit beliebigen Einträgen in H und ohne Relation.
- B ≤ D + u − μ₀ und EE ⊆ M₀ gelten in allen Rahmen. B > 0 kam in 17 Testverfahren vor, EE ≠ 0 in 2.
- **Grenze:** In keinem der 688 Rahmen ist K₂(H) ≠ 0, auch nicht bei den GF(4)-Verfahren. Bei ihnen gilt sogar Lemma F im Zufallsrahmen, mit g = d = 0.
- Mit den GF(4)-rationalen ersten Farben (1, ω) und (1, ω²) bleibt K₂(H) = 0. Binäre erste Farben sind nicht zulässig, weil dann ein L_t g verschwindet.
- Der Kernschritt ist also auch bei mir nur hergeleitet. Die Prüfungen auf ker Φ ⊆ ker(N·z) und auf das Bild von Φ stehen im Programm, sind aber in diesen Läufen nie ausgeführt worden, weil K₂(E) = 0 war.

**Nachgerechnet (Fables Lauf).** `run.sh` gibt alle Ausgaben zeichengleich wieder; nur die Zeilen mit den Laufzeiten unterscheiden sich. Dasselbe gilt für Fables Programme: Die Kontrolle `in_span(D1, uTa)` für Kernvektoren in `raeume.py` und die Satz-1-Zeilen in `stichprobe.py` sind wegen K₂(H) = 0 nie gegen eine echte Relation gelaufen. Fables Tafelzeile „die Teilaussagen an 600 Testverfahren nachgerechnet“ stimmt für (P1)–(P4), aber nicht für die Ungleichung des Satzes selbst.

**Hergeleitet (Nebenbefund für Prüfpunkt 4).** Die Vielfachen der linearen Relationen sind in K₂(H) unabhängig, also dim K₂(H) ≥ 3ρ_H. Das ist Dots unbelegte Bemerkung zu ℛ ⊗ P₁ → H ⊗ P₂, die #1977 nicht geprüft hat. Der Beweis:
- Aus Σ_l D_l R_l = 0 formal folgt, dass M_ij = Σ_l d_li h_lj alternierend ist (symmetrisch, Diagonale null) und Ma = 0 erfüllt.
- Dann ist z = z₀a mit z₀ ∈ W = 0, also M = 0, und alle d_li sind null.

## 3. Prüfpunkt 3: die Arithmetik und der Randtyp

**Nachgerechnet** (`arithmetik.py`, Teil A; eigene Kodierung der Zeilen, nur Standardbibliothek). Die Summe

  1·(I1) + 18·(I2) + 1·(I3) + 18·(I4) + 23·[D − u] + 30·[g + d + q − D] + 30·[g + d − q] + 3μ₀ + g + 60e

ist Koeffizient für Koeffizient gleich 20m − 181k. Dabei:
- (I1) ist 2m − 19k − 7g − 6d − 6e + K₂ ≥ 0, aus HP₂ ⊆ S, dim HP₂ = 6n − dim K₂(H), n = 3k + g + d + e und dim S = 2m − k − g.
- (I2) ist m − 9k − 3g − 3d − 3e + ρ ≥ 0, aus HP₁ ⊆ J.

Daraus folgen 181r ≥ 885m und 885/181 − 44/9 = 1/1629.

Der Punkt m = 181, k = 20, d = q = 1, g = e = μ₀ = 0, D = u = ρ = 2, K₂ = 24 erfüllt alle zehn Zeilen mit Gleichheit. Also ist 181/20 das genaue Minimum von m/k unter diesen Zeilen; Fables Satz „scharf für das lineare Programm“ stimmt. Dots (K+) schließt diesen Punkt bei g = 0 aus (ρ_H ≤ 2d − 1). Das ändert das Minimum nur um O(1/d), nicht die Steigung.

**Die Eingänge der Zeilen.**
- *Hergeleitet:* (I1), (I2) und Satz 1, siehe oben.
- *Übernommen:*
  - (I4) ρ_H ≤ u. Dot §2 zeigt ρ_H ≤ u_S, #1977 hat das gegengelesen, und U_S ⊆ U. Fables Fassung mit U habe ich Schritt für Schritt nachvollzogen: Auf Y ist ã = μ_t p mit binärem p, also ã_i² = μ_t ã_i.
  - q ≤ g + d (`qOm_le`).
  - e ≥ 0 (`koszul_defects_nonneg`).
  - Lemma F im binären bewegten Rahmen (Opus §§1.1, 2.2; Erkundungspaket `paket-lemma-f`, ungeprüft).
- **Nicht gebraucht** werden (K+), der Null-Defekt-Satz und Dots (B). Ein Verfahren mit Nulltermen wird durch Streichen kürzer, darum gilt die Aussage für R_{F₂}.

**Randtyp (hergeleitet; Teil B nachgerechnet).** Bei g = e = 0, d = 1, ρ_H = 1, n = 3k + 1 und m = 9k + 2:
- dim S = 17k + 4 und k_H = 3n − 1 = m. Also ist HP₁ = J und HP₂ = S.
- dim K₂(H) = 18k + 6 − 17k − 4 = k + 2.
- Es ist D = d_Ω + q = 2 (d_Ω = q = 1 übernommen aus Dot §6, gegengelesen in #1977 Teil E). Satz 1 erlaubt also höchstens 14 + 5u, das sind 24 bei u = 2 und 19 bei u = 1.
- Es bleiben k ≤ 22, bei u = 1 k ≤ 17. Das stimmt mit Fable überein.

**Hergeleitet (Fables Deutung des Randtyps).** Die Abbildung {T ∈ H^{3×3} : aᵀTa = 0} → J³₀, T ↦ Ta, ist surjektiv, weil J = HP₁. Ihr Kern ist ℛ³. Die alternierenden T bilden auf Δ(H³) ab, und Alt ∩ ℛ³ = 0, weil W = 0.

Also ist K₂(H) ≅ {aᵀTa = 0}/Alt, und K₂(H)/(ℛ·P₁) ≅ J³₀/Δ(H³). Dieser Raum hat die Dimension ρ_J − 3n = 10k + 2 − 9k − 3 = k − 1 = h*. Fables Satz „die übrigen k − 1 = h* entsprechen den Nicht-Koszul-Syzygien von J“ stimmt in diesem Sinn: als Quotient, nicht als Teilraum.

**Profilzählung (nachgerechnet, `arithmetik.py` Teil E).** Ich habe die Zählung mit eigenen Zeilen neu geschrieben:
- (1) mit h* ≥ 0;
- der Null-Defekt-Satz bei d = 0;
- q ≤ g + d und 0 ≤ d_Ω ≤ d;
- ρ_H ≥ 3n − m und ρ_H ≤ min(d + q, D), dazu (K+);
- als neue Zeile 6n − dim S ≤ 12D mit D = g + d_Ω + q.

Dots Filter 2g ≤ d + e und 2n ≤ m habe ich weggelassen. Das Ergebnis ist dasselbe wie bei Fable:
- Erste Verbesserung bei m = 209, mit k ≤ 22 statt 23, also R ≥ 1023.
- Bis m = 700 verbessern sich 105 Breiten um eins, zuerst 209, 218, 227, 236 und so weiter.
- Die Werte bei 218, 227, 371 und 380 stimmen mit Fables Tafel überein.

Bei m = 209 und k = 23 überlebt ohne die neue Zeile genau der Randtyp (hergeleitet). Dots Schranke (B) ist dabei nur als Vergleich eingegangen, nicht als Zeile.

## 4. Prüfpunkt 4: die Lage der Konstanten (§8)

**m/k ≥ 9 + 1/(β − 4) (hergeleitet, nachgerechnet `arithmetik.py` Teil C).**
- Aus dim K₂(H) ≤ β(g + d) und ρ_H ≤ u ≤ D ≤ g + d + q ≤ 2(g + d) folgen m ≥ 9k + g + d + 3e und 2m ≥ 19k + (7 − β)g + (6 − β)d + 6e.
- g ist in (I1) teurer als d, und e schadet nur. Der schlechteste Fall ist also g = e = 0.
- Für β > 6 schneiden sich die Zeilen bei d = k/(β − 4), mit m/k = 9 + 1/(β − 4).
- Fables Tafel stimmt: 181/20, 118/13, 73/8, 37/4 und 19/2. Eine Gitterrechnung liegt überall darüber.

**β = 6 ist die Grenze. Das stimmt, und zwar aus zwei Gründen (hergeleitet).**
1. *Fables Grund.* dim K₂(H) ≥ 3ρ_H (hergeleitet in §2 oben), und ρ_H bis 2d − 1 ist durch keinen bekannten Satz ausgeschlossen. Eine Schranke β(g + d) mit β < 6 kann also nicht allgemein gelten, solange solche Profile nicht ausgeschlossen sind.
2. *Ein zweiter, unabhängiger Grund.* Für β ≤ 6 ist die rechte Seite von (I1) in d nicht fallend. Das Minimum liegt dann bei d = 0, also bei 2m = 19k. Das d = 0-Profil g = d = e = 0 mit m/k = 19/2 erfüllt (I1), (I2) und Satz 1 (dort K₂ = 0). Mit den Zeilen (I1) und (I2) ist 93/19 deshalb die Decke, gleich welche Schranke für K₂(H) man hat. Darüber hinaus braucht es eine Zeile, die auch d = 0 trifft.

**6B ist an der Ecke der ganze Preis (hergeleitet, Teil F).**
- Bei g = e = 0, q = d, D = u = 2d und μ₀ = 0 ist 6B ≤ 6(D + u − μ₀) = 24d, 3 dim EE ≤ 3μ₀ = 0 und D − u = 0.
- Die 24 setzen sich also aus zwei Faktoren zusammen: den sechs Einträgen einer Relation und dem Paarraum in (P2′), in dem u zu D hinzukommt.
- Beide Faktoren sind gleich viel wert:
  - nur „6 → 3“ gibt β = 12, also 73/8;
  - nur B ≤ D − μ₀ gibt ebenfalls β = 12;
  - beide zusammen geben β = 6, also 93/19.
- Fables Aussage, 6B sei der teure Summand, stimmt. Genauer ist es das Produkt 6·(D + u).

**Korrektur zu Hebel 3 (hergeleitet; Gitter in Teil D).** Fable schreibt: „Gälte dim K₂(H) ≤ 3ρ_H + c·(g + d + q − ρ_H) allgemein, so wäre β nahe 6.“ Das stimmt nur für c ≤ 3. Die Rechnung:
- Bei g = e = 0, q = d und ρ_H = td sind die Zeilen m ≥ 9k + (3 − t)d und 2m ≥ 19k − (c − 3)(2 − t)d.
- Das Minimum über d ist 9 + (3 − t)/(2(3 − t) + (c − 3)(2 − t)). Dieser Ausdruck steigt in t.
- Der schlechteste Fall ist also ρ_H = 0, nicht die Ecke ρ_H = 2d. Dort ist die Zeile einfach dim K₂(H) ≤ c(g + d + q).
- Ergebnis: m/k ≥ 9 + 3/(2c). Mit c = 12, der heutigen Konstante, gibt das 73/8, nicht 19/2.

Die Verbesserung durch Hebel 3 kommt also allein daher, dass die Ecke ρ_H = 2d teurer wird. Den Rest muss die Konstante c leisten.

**Nebenbefunde.**
- *Hergeleitet:* Mit q = 0 gäben dieselben Zeilen 5m ≥ 46k, also 225/46, wie Fable schreibt.
- *Nicht geprüft:* Fables grobe Zahl zu Hebel 1 (9,050 → etwa 9,07).

## 5. Eingänge, auf denen das Urteil steht

- **Hergeleitet von mir:** §§2–5 des Gegenstands vollständig, (I1), (I2), das Zertifikat, der Randtyp und §8 Arithmetik.
- **Übernommen:**
  - `slope_dimension_identities` und `koszul_defects_nonneg` (e ≥ 0), `qOm_le` (q ≤ g + d), `decomp_finrank_Kprime` (dim K′ = r − 3m) und `finrank_Jspace` (dim J = m), alle Lean-Hauptbaum, gelesen über Dot und #1977.
  - Lemma F und κ ≠ 0 im binären bewegten Rahmen: Opus §§1.1, 2.2, `paket-lemma-f`, Erkundung, ungeprüft.
  - ρ_H ≤ u_S: Dot §2, gegengelesen in #1977.
  - dim M_{Y,0} = g + d_Ω + q − u: Dot §4, gegengelesen in #1977, von mir nachvollzogen.
  - Für den Randtyp zusätzlich d_Ω = q = 1 und u ∈ {1, 2}: Dot §§4, 6 mit (K+).
- **Rahmenwahl:** Der unendliche Körper wird für die Wahl von λ in (P2′) gebraucht. Im Lean-Rahmen (RatFunc) ist er gegeben, in den Rechnungen steht GF(2¹⁶) dafür.

# Teil 2: Was sich ergibt

Alle drei Punkte sind **vermutet**.

1. **Am meisten verspricht ein Hebel an B, und zwar an der Verdopplung D + u in (P2′), nicht an der Zahl 6.**
   - *Wert.* Beide Faktoren sind gleich viel wert (Prüfpunkt 4).
   - *Der Weg über die 6 ist versperrt.* Fables Versuch, die 6 zu halbieren, ist an einem bekannten Punkt gescheitert (`versuche/V-RS-randtyp-steigung.md`, Punkt 2: der Diagonalteil a_i²ψ).
   - *Der Weg über B ist offen.* B ist dagegen noch nicht angegriffen. An der Ecke gilt U = D₁ = F_ℛ, und dort zeigt Dots (K+)-Mechanismus, dass ψ auf Ω verschwindet: Fehler in F_ℛ³ mit a·E = 0 sind nach (NS) null, daraus folgt p(h) = bh auf Ω. Daraus folgt B = 0 in voller Sättigung.
   - *Was nicht genügt.* Eine bloß quantitative Fassung, etwa B ≤ 3(D + u − 2ρ_H), trägt wenig. Nach meiner groben Gitterrechnung hebt sie m/k nur auf etwa 9,08, weil der schlechteste Fall dann zu ρ_H ≈ 4d/3 wandert.
   - *Was gebraucht würde.* Eine Schranke B ≤ D − μ₀ + O(D − ρ_H), also ohne den Summanden u. Sie gäbe zusammen mit Satz 1 etwa 73/8, das ist Steigung 4,8904.
2. **93/19 ist die Decke der Zeilen (I1) und (I2).** Auch eine bestmögliche Schranke für K₂(H) bringt nicht über 93/19 ≈ 4,8947, weil die Profile mit d = 0 und 2m = 19k alle heutigen Zeilen erfüllen. Wer näher an 79/16 will, braucht eine neue Zeile auch für d = 0, etwa aus HP₃ ⊆ SP₁ oder aus h*. Der Randtyp ist dann nicht mehr die Engstelle.
3. **Der Kernschritt ist besser durch Lean zu sichern als durch Proben.**
   - *Warum keine Proben.* Weder binäre noch GF(4)-Verfahren noch Fables Testverfahren liefern eine quadratische Relation auf H.
   - *Warum Lean passt.* Satz 1 ist reine lineare Algebra in einem festen Rahmen, und Lemma F geht nur über (P5) ein.
   - *Was fehlt.* 𝔻 und D₁ für K′ statt S, die Identität (P4) und der Schluss Φ ⇒ N·z = 0. W = 0 und der Diagonalkern liegen in `paket-lemma-f`.
   - *Umfang.* Ich schätze den Umfang auf den von `SlopePairSpace.lean`.
