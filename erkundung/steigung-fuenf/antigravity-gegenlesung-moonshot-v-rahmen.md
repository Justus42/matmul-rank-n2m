Außerhalb der Stufen, ungeprüft, kein Status.

Gemini 4 Neon über Antigravity (Reasoning High), 13.12.2026, Auftrag aus dem Begleitchat (enge Fassung: Moonshot V §3 und §5). Von Justus in den Begleitchat kopiert, unverändert übernommen; die Links zeigen auf die Arbeitskopie von Antigravity.

Ran command: Git status and section headings (`git status --short --branch && git log -n 5 --oneline && rg -n "^#" erkundung/steigung-fuenf/chatgpt-moonshot-v-generischer-scherpunktschnitt.md erkundung/steigung-fuenf/claude/gegenlesung-fable-moonshot-iv-vi.md`)
Viewed SlopeFrame.lean:1-211
Viewed chatgpt-moonshot-v-generischer-scherpunktschnitt.md:88-105
Viewed chatgpt-moonshot-v-generischer-scherpunktschnitt.md:155-174
Viewed gegenlesung-fable-moonshot-iv-vi.md:40-60
Ran command: Find Scaled and vector defs (`rg -n "def Scaled|abbrev Scaled|structure Scaled|def scaleAlg|def aVec|def bVec|def pVec|def qVec" lean/YangBounds/`)
Viewed K327Defs.lean:45-230
Viewed S4BedingterAusschluss.lean:240-280
Ran command: Find changeBasis and BilinearAlgorithm (`rg -n "def changeBasis|BilinearAlgorithm" lean/YangBounds/YangN3Teil2.lean lean/YangBounds/YangN3Teil1.lean`)
Viewed YangN3Teil2.lean:245-285
Viewed YangN3Teil2.lean:315-360
Ran command: Search SN1 and Moves in Lean (`rg -n "def SN1|def StronglyNormalized|exists_moving_frame|Moves" lean/YangBounds/`)
Ran command: Check moving_fiberProp signature (`rg -n "theorem moving_fiberProp|def moving_fiberProp" lean/YangBounds/`)
Ran command: Check syzygy/Brent defs in Lean (`rg -n "Theta|syzMap|kappa_w|brent|J30" lean/YangBounds/SlopeQuotientKappa.lean lean/YangBounds/Fam3K3.lean lean/YangBounds/SlopeFrame.lean`)
Ran command: Locate brentQ in Lean (`rg -n "def brentQ|def brentP|brentQ" lean/YangBounds/`)
Viewed SlopeBrentMoving.lean:115-170
Viewed SlopeBrentMoving.lean:435-495
Viewed SlopeBrentFixed.lean:295-345
Ran command: Check pair space defs in Lean (`rg -n "Usp|brentPair|directionalW|directionalU|Dsp|P_H|mathscr" lean/YangBounds/SlopeOmega.lean lean/YangBounds/SlopePairSpace.lean lean/YangBounds/SlopeBrentMoving.lean`)
Ran command: Find Usp, Dsp, Gmap defs (`rg -n "def Usp|def Dsp|def Gmap" lean/YangBounds/`)
Viewed R328Defs.lean:40-65

### Frage 1: **Fehler** (im Skalierungsschritt von §3; mit Gegenbeispiel)

Der innere Basiswechsel über $k(\tau)$ mit $T = \begin{pmatrix} 0 & 1 \\ 1 & \tau \end{pmatrix}$ ($\det T = -1$, $T^{-1} = \begin{pmatrix} -\tau & 1 \\ 1 & 0 \end{pmatrix}$) liefert per [`changeBasis`](file:///home/antigravity/Justus42/matmul-rank-n2m/lean/YangBounds/YangN3Teil2.lean#L248-L270) tatsächlich die gültige Zerlegung $\widetilde{\mathrm{alg}}$ gleicher Länge mit $\widetilde A = B$, $\widetilde B = A + \tau B$, $\widetilde p = q - \tau p$, $\widetilde q = p$ und $\widetilde P(z) = -z^2 P(\tau + 1/z)$, $\widetilde P_2 = -P(\tau)$.

**Fehler in §3 (und in Fables Abschnitt 3 „Skalierung mit $1/B_0$“):** §3 skaliert $\widetilde{\mathrm{alg}}$ mit $1/\widetilde A_0(t) = 1/B_0(t)$, um [`Scaled`](file:///home/antigravity/Justus42/matmul-rank-n2m/lean/YangBounds/K327Defs.lean#L55) für die Ausgangszerlegung herzustellen und dann [`exists_moving_frame`](file:///home/antigravity/Justus42/matmul-rank-n2m/lean/YangBounds/SlopeFrame.lean#L142-L205) aufzurufen. Doch weder `Scaled` noch [`StronglyNormalized`](file:///home/antigravity/Justus42/matmul-rank-n2m/lean/YangBounds/YangN3Teil2.lean#L323-L326) noch [`FiberProp`](file:///home/antigravity/Justus42/matmul-rank-n2m/lean/YangBounds/K327Defs.lean#L80-L83) schließen $B_0(t) = 0$ aus.

- **Gegenbeispiel:** Man nehme die Schulmethode für $\langle 3, 2, 1\rangle$ ($r = 6$) und transformiere sie mit $S = \begin{pmatrix} 1 & 0 & 0 \\ 1 & 1 & 0 \\ 1 & 0 & 1 \end{pmatrix}$, $T_0 = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$. Dann ist $S e_{00} T_0$ die Einsmatrix (also gilt `Scaled` über jedem Körper $k$), während $S e_{01} T_0$ in Spalte 0 verschwindet, sodass $B_0(i, 0) = 0$ für $i = 0, 1, 2$. Allgemeiner erzeugt $T_c = \begin{pmatrix} 1 & 0 \\ -B_0(t_0) & 1 \end{pmatrix}$ aus jeder `Scaled`-, `StronglyNormalized`- und `FiberProp`-Zerlegung eine solche mit $B'_0(t_0) = 0$, ohne diese drei Eigenschaften zu zerstören. Dort ist $\widetilde A_0(t_0) = B'_0(t_0) = 0$: die $1/B_0(t)$-Skalierung teilt durch $0$, `Scaled` gilt für $\widetilde{\mathrm{alg}}$ nicht, und `exists_moving_frame` (mit Vorbedingung `hs : Scaled alg`) sowie nachgelagerte Lemmas wie [`moving_fiberProp`](file:///home/antigravity/Justus42/matmul-rank-n2m/lean/YangBounds/SlopeFiberK52.lean#L66) sind auf $\widetilde{\mathrm{alg}}$ nicht anwendbar.

**Präzisierung und Reparatur:**
- Für den bewegten Rahmen $M$ selbst gelten [`Moves`](file:///home/antigravity/Justus42/matmul-rank-n2m/lean/YangBounds/SlopeFrame.lean#L49-L55) $\widetilde{\mathrm{alg}}$ $M$ und `Scaled M` **ohne** vorherige $1/B_0$-Skalierung: Ist die Ausgangszerlegung `alg` `Scaled` ($A_0(t) = 1$), so gilt für alle $t$
  $$\operatorname{shearedA}\ \widetilde{\mathrm{alg}}\ 0\ t = B_0(t) + z(1 + \tau B_0(t)) \ne 0 \quad \text{in } \mathrm{RatFunc}(k(\tau)),$$
  da $1 + \tau B_0(t) \ne 0$ in $k(\tau)$. Damit lässt sich die Konstruktion in `exists_moving_frame` ohne `Scaled` an $\widetilde{\mathrm{alg}}$ durchführen (genügt `∀ t, aVec alg 0 t ≠ 0 ∨ bVec alg 0 t ≠ 0`).
- Soll auch die konstante Basiszerlegung `Scaled` sein (für `exists_moving_frame` unverändert und für `moving_fiberProp`), muss vorab $B_0(t) \ne 0$ hergestellt werden — etwa durch $B' = B + c A$ (über unendlichem $k$ mit $c \notin \{-B_0(t)\}$) oder direkt über $k(\sigma, \tau)$ mit $T = \begin{pmatrix} 1 & \sigma \\ 1 & \tau \end{pmatrix}$. Dann ist $\widetilde A_0(t) = 1 + \sigma B_0(t) \ne 0$ für alle $t$, die Skalierung $1/\widetilde A_0(t)$ existiert, und $\widetilde P_2 = \frac{1}{\tau - \sigma} P(\tau)$ behält denselben Kern $\ker P(\tau)$.

---

### Frage 2: **trägt** (unter Voraussetzung von G2 und einem nach Frage 1 reparierten Rahmen)

1. **Folgerung $\xi_0, \xi_1 \in L \cap L_\infty$:** Für $\xi \in \mathcal L_\Omega \subset \mathcal L$ gelten $\widetilde P(z)\xi = 0$ und $\xi_2 = 0$, also $\xi_0, \xi_1 \in L = L(\tau + 1/z)$ nach G2. Aus [`second_normalized`](file:///home/antigravity/Justus42/matmul-rank-n2m/lean/YangBounds/SlopeBrentMoving.lean#L136-L140) (das nur `Moves`, nicht `Scaled` an $\widetilde{\mathrm{alg}}$ benötigt) folgt punktweise für jedes $t \in \mathrm{Fin}\ r$
   $$\operatorname{shearedA}\ \widetilde{\mathrm{alg}}\ 0\ t \cdot (\operatorname{brentQ}\ M\ j)_t = \sum_{i=0}^{2} \widetilde B_i(t) \widetilde p(\xi_i)_t = -(\widetilde P_2 \xi)_t = \big(P(\tau)\xi\big)_t$$
   (bei konstanter invertierbarer Linksskalierung $d_t \in k(\tau)^\times$ bzw. bei $T = \begin{pmatrix} 1 & \sigma \\ 1 & \tau \end{pmatrix}$ bis auf einen nichtverschwindenden konstanten Faktor je Index $t$). Wegen `Moves.a0_ne_zero` ist $w(\xi) = 0$ in $F^r$ äquivalent zu $\widetilde P_2 \xi = 0$, also zu $P(\tau)\xi = 0$. (Selbst wenn $w(\xi)$ nur auf $\Omega$ verschwände, erzwingt $f(\xi) \in U = K' \cap F^\Omega$ wegen $f(\xi)|_Y = 0$ über die Brent-Paar-Identität $b_0 f(\xi) - w(\xi) = 0$ auf $Y$ aus [`Dsp`](file:///home/antigravity/Justus42/matmul-rank-n2m/lean/YangBounds/R328Defs.lean#L50-L51) und [`brent_pair_mem`](file:///home/antigravity/Justus42/matmul-rank-n2m/lean/YangBounds/SlopeBrentFixed.lean#L334-L355) ebenfalls $w(\xi)|_Y = 0$, wobei $\mathrm{Fin}\ r = \Omega \sqcup Y$ aus `Scaled M` folgt.) Da $P(\tau)$ Koeffizienten in $k(\tau)$ hat, gilt $\ker_F P(\tau) = \ker_{k(\tau)} P(\tau) \otimes_{k(\tau)} F$; zusammen mit $\xi_2 = 0$ liefert G2 über $k(\tau) \cong k(X)$ nach Skalarenerweiterung nach $F = k(\tau)(z)$ die Mitgliedschaft $\xi_0, \xi_1 \in L(\tau) \otimes_{k(\tau)} F = L_\infty$, insgesamt also $\xi_0, \xi_1 \in L \cap L_\infty$.

2. **Nur Schnitt mit $U \times 0$:** Ja. Da [`Q`](file:///home/antigravity/Justus42/matmul-rank-n2m/lean/YangBounds/SlopeFrame.lean#L62-L63) nach [`moving_frame_coordinates`](file:///home/antigravity/Justus42/matmul-rank-n2m/lean/YangBounds/SlopeFrame.lean#L98-L102) ein Isomorphismus auf `Jspace M` ist, parametrisiert $\mathcal L$ genau den Richtungsraum $H_1(M)$, und $\mathscr P_H$ ist das Bild von $\mathcal L$ unter $\xi \mapsto (f(\xi), w(\xi))$. Damit ist $\mathcal L_\Omega$ das Urbild von $\mathscr P_H \cap (U \times 0)$, $\operatorname{pr}_1$ ist auf $U \times 0$ injektiv mit Bild $F_\Omega^{\mathrm{err}} = f(\mathcal L_\Omega)$, und die Ableitung $P(z)\xi' = -P'(z)\xi = Df(\xi)$ für die Schranke (Q-V) wird ausschließlich auf $\xi \in \mathcal L_\Omega$ angewandt; $w = 0$ wird außerhalb von $\mathcal L_\Omega$ nirgends benutzt. Fables Befund zu (C) und (Q-V) in Abschnitt 3 trifft zu.