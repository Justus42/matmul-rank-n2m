Außerhalb der Stufen, ungeprüft, kein Status.

# C16 in Charakteristik 2: Abschluss der beiden Restzweige bei B = 3

**hergeleitet (Prosa)** — Die beiden im Auftrag genannten Restzweige lassen sich im gemeinsamen bewegten Rahmen ausschließen. Für w=0 wird die bereits in Lean verfügbare Kernabrechnung (16) mit dem vollständigen Dreieckszeugen der R43-Gegenlesung kombiniert. Sie erzwingt zunächst dim HP₂=18; bei R=1 folgt vollständige Diagonalsättigung. Das Normalformlemma wird unten erneut hergeleitet, einschließlich seiner Primitivitätsvoraussetzung und des Basiswechsels in Charakteristik 2. Für den Y-Linien-Zweig wird der Y-Anteil des ersten Brent-Fehlers durch eine einzige zusätzliche lineare Bedingung abgerechnet. Zwei unabhängige Quadrat-Koszulrelationen genügen dann für (24); aus (24) folgt (33), und der Rangschluss aus C16 §4 lässt sich ohne Invarianzannahme an die Y-Linie ausführen.

**übernommen (Quelle)** — Nur die im Auftrag genannten Dateien wurden als Quellen herangezogen. Die folgenden Kürzel bezeichnen die Dateien; die SHA-Werte sind die vom GitHub-Dateizugriff zurückgegebenen **Blob-SHA**, keine Commit-SHA. Stand der Lesung: 06.12.2026.

| Kürzel | Pfad relativ zu `Justus42/matmul-rank-n2m` | Zweig | Blob-SHA |
|---|---|---|---|
| Auftrag | `erkundung/char2-allgemein/auftrag-chatgpt-c16-char2-abschluss.md` | main | `083bc474f89a1da9d0ecfa60064f5fc514a64bab` |
| C16 | `erkundung/char2-allgemein/chatgpt-c16.md` | main | `200cdd6789bb3167bf2468e53c2b48fbf2b9b2c7` |
| V | `erkundung/char2-allgemein/chatgpt-restprofile-15-16.md` | main | `e26f6549f32eb41d78549416ebc3f54e8b08a979` |
| G | `erkundung/steigung-150-31/quadratisch/chatgpt-gegenlesung-r43.md` | main | `32570bc384d786af219328bb3ec82314d7c5fb7b` |
| L16 | `erkundung/steigung-150-31/lean/paket-16/bericht-16.md` | `claude/auftrag-lean-c16-22b6od` | `21ffb2c853ec0f63f8b63ac1ecd51d777a3050c5` |

**offen** — Keine erneute Lean-Ausführung; Aussagen über vorhandene Lean-Sätze beruhen ausschließlich auf L16, nicht auf einer erneuten Lesung der `.lean`-Dateien. Kein Repo-Eingriff. Das Python-Skript in Anhang A ist ausgeführt worden; es prüft die ganzzahligen Budgets und zwei symbolische Minoridentitäten, nicht die Existenz oder Nichtexistenz vollständiger Brent-Verfahren. Die nachfolgenden Schlussketten sind Prosa zur unabhängigen Gegenlesung.

## 0. Rahmen, Eingänge und gemeinsame Abrechnung

**übernommen (Quelle)** — Ein gemeinsamer SC/FE-Rahmen über F=k(z), char F=2. Koordinatenweise Produkte, a₀=1, cᵢ=bᵢ−aᵢb₀; cᵢ verschwindet auf Y, dem Komplement von Ω. Profil C16=(4,0,1,0,0,7,3), m=16, r=78. Es gelten (C16 §0; V §0, §3):

\[
\begin{gathered}
J=\operatorname{im}Q,\quad S=JP_1=K',\quad C=K'',\quad
\dim J=16,\quad \dim S=30,\quad \dim C=49,\quad \dim A=1,\\
H=\{x\in J:a_1x,a_2x\in J\},\quad
W=V_0=\{x\in H:a_1x,a_2x\in H\},\\
I=\{x\in W:a_1x,a_2x\in W\},\quad w=\dim I,\quad U=K'\cap F^\Omega,\\
n=\dim H=7,\quad s=\dim W=3,\quad v=4,\quad h^*=0,\quad
J^3_0=\Delta(H^3),\quad Z=\Theta(J^3_0),\quad Z\cap K'=0.
\end{gathered}
\tag{A1}
\]

**übernommen (Quelle)** — Pⱼ bedeutet die Polynom-Multiplikate bis Grad j (homogenisiert mit X₀=1); P ohne Index ist das Quotientenmap nach C. Die erste bzw. zweite gerichtete Fehlerabbildung ist uᵢ bzw. wᵢ; die Dimensionsvariable w ist davon verschieden. Auf J definiere ψ_J(x)=(π(x)+b₀x)|Ω. Auf H sei ψ=ψ_J|H, E=ker ψ, ℬ=ψ(H), B=dim ℬ=3, N=n−B=4, T=E∩W, t=dim T. Ferner EE=u₁(E)+u₂(E), η=dim((EE|Ω)∩Z_H), Z_H=c₁H+c₂H. Auf H gelten

\[
\begin{aligned}
 u_i(x)&=\pi(a_ix)-a_i\pi(x)+c_ix,\\
 \psi_J(a_ix)&=a_i\psi(x)+u_i(x)|_\Omega-c_ix,\\
 b_0u_i(x)-w_i(x)&=c_i\psi(x).
\end{aligned}
\tag{A2}
\]

**übernommen (Quelle)** — Die Fehler uᵢ,wᵢ liegen in K′; der erste Brent-Fehler auf J³₀ liegt in K′. EE⊆A. Auf Y gilt wᵢ=b₀uᵢ. Der Rang R einer guten Richtung auf E dominiert die beiden Koordinatenränge; entsprechendes gilt für ν, den Y-Rang auf H_λ. Für eine gute Richtung ist c_λ auf Ω invertierbar. Der erste Brent-Fehler heißt hier u_B(j)=Σaᵢπ(jᵢ)−Θ(j). Sein Y-Rang auf J³₀ heißt q_Y. Diese Konventionen und Eingänge: V §0, §3.1, C16 §0, §4, G §0. In L16: `uOnH_lin`, `rE_le_EE`, `brentU_Y_mem`, `generic_good_directions`, `uOnHE_pencil`, `uY_pencil`. Für die Zugehörigkeiten der Richtungsfehler werden die dort berichteten Bausteine benutzt.

**übernommen (Quelle)** — Die Auswertung homogener Linearformen auf einem nichtnulligen J-Vektor, von Quadriken auf einem nichtnulligen H-Vektor und von Kubiken auf einem nichtnulligen W-Vektor ist jeweils injektiv (K35a, K35b; kubische Unabhängigkeit, wie in V §3.2 beim Determinantenargument verwendet). Auf einem nichtnulligen I-Vektor sind die quartischen Multiplikate unabhängig (C16 §0). Die Wachstumsschranke für dim M≥2, M⊆H, ist dim MP₁≥dim M+3 (V §0 (2)). Die kombinierte c-Abbildung auf H² ist sogar modulo K′ injektiv:

\[
 c_1x+c_2y\in K',\quad x,y\in H\quad\Longrightarrow\quad x=y=0.
\tag{A3}
\]

**übernommen (Quelle)** — Fundstellen für (A3): V §0 (1)–(2), G §0; `c_comb_Kprime` in Paket 14, wie V berichtet. L16 nennt `degree_two_growth`, `degree_three_independent` und `cubic_form_zero` aus den Vorgängerpaketen; die exakte Signatur des kubischen Satzes wurde hier nicht separat geöffnet. Benutzt wird seine W-Fassung aus V §3.2. Die Unabhängigkeit der linearen und quadratischen Multiplikate ist auch in der Erläuterung zu L16 `support_line`, `support_two_lines` enthalten. In §1 unten sind alle diese Auswertungsinjektivitäten die übernommenen Rahmenbausteine, keine zusätzlichen Hypothesen über den Restzweig.

**übernommen (Quelle)** — Für B=3 bleiben nach `c16_B3_branch_any` bzw. `c16_B3_branch_of_good` (L16, Nachtrag Charakteristik 2, Ziel 2 und Restzweige) w∈{0,1}, t≤1 und folgende Alternativen. Schreibe u=dim U, a_U=dim(A∩U), q=dim P(F^Ω), L=dim HP₂ (dieses L ist eine Zahl, nicht der Fehlerraum in §2.3).

| R | ν | u | q | Zusatz |
|---:|---:|---:|---:|---|
| 0 | 0 | 2 | 1 | a_U=1 |
| 0 | 1 | 1 | 1 | σ=1, ε=2 |
| 1 | 0 | 2 | 1 | a_U=a_b=1, σ=ε=2 |

**übernommen (Quelle)** — In Lean liegt auch L≤18+3w vor (`c16_HP2_le`; L16 Folgeauftrag Ziel 1), ferner (V §2.1 (16), L16 `kernel_count`, `six_n_sub_B_le`, `kernel_count_K2`):

\[
6N\le L+h^*+3B+3\eta-s.
\tag{A4}
\]

**hergeleitet (Prosa)** — In allen drei Tabellenzweigen ist η=0: bei R=0 ist EE=0 aufgrund der Güte der Richtung; bei R=1 ist ν=0, also EE⊆U, da beide ersten Fehler auf H keinen Y-Anteil haben. Damit ist der Schnitt mit Z_H⊆Z wegen Z∩K′=0 trivial. (A4) liefert 24≤L+6, also L≥18. Bei w=0 folgt sofort L=18. Dieser Schritt verwendet die bereits vorhandene charakteristikfreie Kernabrechnung und ist schärfer als der bloße Rückgriff auf das frühere δ_T-Budget.

### 0.1. Der vollständige Dreieckszeuge, mit explizitem Y-Anteil

**hergeleitet (Prosa)** — Sei K₂(E) der Kern der quadratischen Auswertung auf E⁶. Zu x=(x₀₀,x₀₁,x₀₂,x₁₁,x₁₂,x₂₂)∈K₂(E) gehöre die obere Dreiecksmatrix M mit diesen Einträgen, a=(1,a₁,a₂)^T, j=Ma und j_∇=(M+M^T)a. Beide Tripel liegen in J³₀. Setze f_i=(u₁(M_{i1})+u₂(M_{i2}))|Ω, mit Null für fehlende Einträge. Nach G §2.1 (C3), V §2.1 und dem in L16 berichteten `triangle_coupling` gilt auf Ω

\[
 u_B(j)|_\Omega=\sum_{i=0}^2 a_i f_i-\Theta(j_\nabla).
\tag{A5}
\]

**hergeleitet (Prosa)** — Zur Kontrolle von (A5): Auf E ist π(x)|Ω=−b₀x|Ω. Daher π(a_lx)|Ω=u_l(x)|Ω−b_lx|Ω für l=1,2. Bei l=0 gilt dieselbe Gleichung mit u₀=0. Einsetzen in π(j_i) und dann in u_B(j) ergibt (A5), weil die beiden Terme mit a und b zusammen Θ((M+M^T)a) sind. Die Auswertung a^Tj=0 ist gerade die gegebene Relation, a^Tj_∇=2a^Tj=0. Θ(j_∇) ist auf Ω getragen.

**hergeleitet (Prosa)** — Definiere 𝒟 als den Kern der linearen Abbildung x↦(f₀,f₁,f₂,u_B(j)|Y) auf K₂(E), δ=dim 𝒟. Das ist der **vollständige** Zeuge von G, nicht bloß ker(j_∇). Rang-Nullität gibt

\[
\dim K_2(E)\le 3\dim(EE|_\Omega)+q_Y+\delta,
\qquad
6N\le L+3\dim(EE|_\Omega)+q_Y+\delta.
\tag{A6}
\]

**hergeleitet (Prosa)** — Für x∈𝒟 ist u_B(j) auf Ω getragen und liegt in K′. Also ist (A5) die globale Gleichung u_B(j)=−Θ(j_∇)∈Z∩K′=0. Die Injektivität von Θ auf J³₀ liefert j_∇=0. Insbesondere wird nicht behauptet, dass die Ω-Projektion eines beliebigen ersten Brent-Fehlers in K′ liegt.

**hergeleitet (Prosa)** — In Charakteristik 2 liefert j_∇=0 mit y=x₁₂ zunächst x₀₁=a₂y, x₀₂=a₁y und y,a₁y,a₂y∈E. Da f₀=0, gilt auf Ω u₁(a₂y)+u₂(a₁y)=0. Die beiden Anwendungen von (A2) auf a₂y und a₁y haben links denselben Wert ψ_J(a₁a₂y) und ergeben nach Subtraktion c₁a₂y−c₂a₁y=0. (A3) liefert a₂y=a₁y=0. K35a auf y∈J liefert y=0. Somit bleiben nur die Diagonalkoeffizienten. Definiere

\[
D_M=\ker\big[M^3\longrightarrow V,\ (e_0,e_1,e_2)\mapsto e_0+a_1^2e_1+a_2^2e_2\big]\quad (M=E,H).
\tag{A7}
\]

**hergeleitet (Prosa)** — Die Einbettung x↦(x₀₀,x₁₁,x₂₂) identifiziert 𝒟 mit einem Unterraum D_* von D_E⊆D_H. Insbesondere δ≤dim D_H. Das ist G §2.2 (C5),(C6) und begründet erst die Anwendung der Diagonalschranken; eine Gleichheit D_*=D_E wird nicht vorausgesetzt.

**hergeleitet (Prosa)** — Zur Kontrolle der allgemeinen Kappen G §2.3, §3.1: D_E hat Dimension höchstens 2N, weil e₀ durch e₁,e₂ bestimmt ist. Fordert man e₁,e₂∈W, kostet dies auf D_* höchstens 2v. Wegen f₁=f₂=0 gilt dann ψ(a₁e₁)+ψ(a₂e₂)=−c₁e₁−c₂e₂∈ℬ; die Abbildung ist nach (A3) injektiv. Also δ≤2v+B. Für die stärkere Kappe schreibe j=Δ(f,g,k), mit Δ(f,g,k)=(a₁f+a₂g,−f+a₂k,−g−a₁k). Die erste Forderung j∈Δ(H³) kostet im allgemeinen Profil höchstens h*, hier nichts. Die Klasse k+W ist eindeutig (ker Δ={(a₂k,−a₁k,k):k∈W}); die Forderung k+W=0 kostet höchstens v. Dann kann k=0 gewählt werden. Aus der Diagonalgestalt folgen a₁e₁,a₂e₂∈H. Wieder injiziert ψ(a₁e₁)+ψ(a₂e₂) den Rest nach ℬ. Insgesamt

\[
\delta\le\min(h^*+v+B,2v+B,2N)=7.
\tag{A8}
\]

**hergeleitet (Prosa)** — (A5)–(A8) verwenden die korrigierte vollständige Zeugenfassung aus G, nicht die Nullität allein der Gradientenabbildung. `triangle_coupling` liegt laut L16 bereits in Lean vor; die Abrechnung mit dem vollständigen Kern, (C5) und die Kappen (A8) sind in dem gelesenen Bericht nicht als eigene Lean-Sätze vorhanden.

### 0.2. Y-Rang und zulässige Fehlerprojektionen

**übernommen (Quelle)** — V §3.1 (20),(21): Setze K′_Y=K′|Y, C_Y=C|Y und M_Y={f∈K′_Y:b₀f∈C_Y}. Dann ℓ=dim M_Y=1+q−u. Die Y-Bilder der ersten Brent- und Richtungsfehler liegen in M_Y. L16, Folgeauftrag Ziel 2: `ell_eq`, `brentU_Y_mem`, `nu_le_ell`. Die allgemeine Schranke q_Y≤min(ℓ,4ν+h*) folgt aus V §3.1 und (6) von C16 §0.

**hergeleitet (Prosa)** — Bei ν=0 ist q_Y=0: J³₀=Δ(H³), und auf Δ(f,g,k) ist u_B=u₁(f)+u₂(g)+a₁u₂(k)−a₂u₁(k); auf Y verschwindet jeder Summand. Bei ν=1 ist u=q=1, ℓ=1, somit q_Y≤1. Für h∈H_λ ist u_λ(h)=−u_B(−a_λh,λ₁h,λ₂h); das Tripel liegt in J³₀. Deshalb q_Y≥ν=1 und insgesamt q_Y=1. Diese letzte Gleichheit setzt nicht voraus, dass der gesamte Y-Fehlerraum durch ein Fehlerbild auf H (statt H_λ) ausgeschöpft wird.

## 1. w=0, B=3

### 1.1. Diagonalsurjektivität: vollständige Ableitung aus den zwei Syzygien

**hergeleitet (Prosa)** — Wir wissen bereits L=18. Für die folgende Präsentation von H verwenden wir zusätzlich die lineare/quadratische/kubische Unabhängigkeit aus §0 und die Wachstumsschranke aus V §0. Wegen dim W=3, W⊆H, WP₁⊆H gilt 6≤dim WP₁≤7. Die Möglichkeit dim WP₁=6 würde drei F-linear unabhängige lineare Syzygien von W ergeben. Es wird gezeigt, dass sie w>0 erzwingt. Die nachfolgende algebraische Rechnung kann über einem algebraischen Abschluss von F durchgeführt werden: Es wird nur eine Skalarenweiterung der endlichdimensionalen Auswertungsmatrizen und Unterräume vorgenommen; sämtliche benutzten Injektivitäten, Dimensionen und Relationen bleiben erhalten. Es wird keine neue Brent-Zerlegung oder neue Scherung vorausgesetzt.

**hergeleitet (Prosa)** — Wähle eine Basis w₀,w₁,w₂ von W; die Symbole X₀,X₁,X₂ sind homogene Polynomvariablen, ausgewertet bei a=(1,a₁,a₂). Eine lineare Syzygie ist eine Spalte L_a(X) mit drei linearen Formen, deren Skalarprodukt mit (w₀,w₁,w₂) nach Evaluation null ist. Seien L₁,L₂,L₃ drei unabhängige Spalten. Ihre 3×3-Determinante annihiliert jeden w_j nach Evaluation (Adjunkte). Die kubische Unabhängigkeit auf W liefert, dass die Determinante als Polynom null ist. Also ist der Rang über dem Bruchkörper höchstens zwei.

**hergeleitet (Prosa)** — Ein Rang höchstens eins ist schon für zwei unabhängige Spalten unmöglich: Alle Spalten sind dann polynomiale Vielfache eines primitiven gemeinsamen homogenen Vektors p (gcd seiner Komponenten=1). Dass die Faktoren polynomial sind, folgt im Polynom-UFD aus der Primitivität durch Kürzen eines rationalen Faktors. Grad p ist 0 oder 1. Bei Grad 1 wären die Faktoren konstant und die Spalten F-proportional; bei Grad 0 wäre eine nichtnullige konstante Linearkombination der w_j von einer nichtnulligen Linearform annihiliert, entgegen K35a. Folglich ist der Bruchkörperrang der drei Spalten genau zwei.

**hergeleitet (Prosa)** — Sei q(X) der primitive Vektor, den man aus dem Kreuzprodukt zweier über dem Bruchkörper unabhängiger Spalten durch Ausklammern des gcd erhält. Alle Kreuzprodukte der Spalten sind skalare polynomiale Vielfache von q, wiederum wegen Primitivität. Hätte q Grad zwei, wären diese skalaren Faktoren konstant. Schreibt man die dritte Spalte als Linearkombination der beiden unabhängigen Spalten über dem Bruchkörper, so sind ihre zwei Faktoren dann ebenfalls konstant (Kreuzmultiplikation jeweils mit einer der beiden unabhängigen Spalten). Das widerspricht der F-Unabhängigkeit der drei Syzygien. Somit hat q Grad höchstens eins.

**hergeleitet (Prosa)** — Allgemeiner, für zwei unabhängige Spalten mit Kreuzprodukt F₀(X)q(X), gilt nach Evaluation

\[
F_0(a)\,[q_i(a)w_j-q_j(a)w_i]=0\quad\text{für alle }i,j.
\tag{A9}
\]

**hergeleitet (Prosa)** — Dies gilt koordinatenweise: Ist das Kreuzprodukt am Punkt nichtnull, ist der dort ausgewertete w-Vektor im eindimensionalen Annullator der beiden Spalten; andernfalls verschwinden die Kreuzproduktkomponenten und (A9) gilt ebenfalls. Ist grad q=0, so hat F₀ Grad zwei und die Klammer liegt in W⊆H. K35b erzwingt q_iw_j=q_jw_i, unvereinbar mit der Basis. Ist grad q=1, so hat F₀ Grad eins und die Klammer liegt in WP₁⊆H⊆J. K35a erzwingt wieder q_i(a)w_j=q_j(a)w_i. Die drei Linearformen q_i müssen unabhängig sein: Eine konstante Relation Σα_i q_i=0 würde nach Multiplikation der nichtnulligen konstanten Kombination Σα_i w_i mit einer nichtnulligen q_j die Null liefern, im Widerspruch zu K35a. Durch einen konstanten Basiswechsel der w-Vektoren können die q_i daher zu X₀,X₁,X₂ gemacht werden. Die Identitäten werden w₁=a₁w₀, w₂=a₂w₀. Dann ist W=w₀P₁, also 0≠w₀∈I, im Widerspruch zu w=0.

**hergeleitet (Prosa)** — Damit ist dim WP₁=7, H=WP₁, und der lineare Syzygienraum hat Dimension 9−7=2. Wähle eine Basis L₁,L₂. Ihr Bruchkörperrang ist zwei wie oben. Ihr Kreuzprodukt ist primitiv: Ein nichtkonstanter gemeinsamer Faktor würde den primitiven q auf Grad 0 oder 1 reduzieren und genau den Widerspruch über (A9) liefern. Seine drei quadratischen Komponenten sind außerdem unabhängig. Denn eine konstante Relation zwischen den Komponenten würde nach (A9) (jetzt ist F₀ konstant) eine nichtnullige konstante Linearkombination der w_j liefern, die von einer nichtnulligen Quadrik q_i annihiliert wird; K35b verbietet das. Diese Argumentation schließt auch einen konstanten gemeinsamen linken Kern der beiden Syzygien aus.

**hergeleitet (Prosa)** — Schreibe L_a(X)=ΣᵢXᵢdᵢᵃ, dᵢᵃ∈W, a=1,2. Die sechs dᵢᵃ spannen W, sonst gäbe es einen konstanten nichtnulligen linken Kern der beiden Spalten. Das Diagonalbild H+a₁²H+a₂²H enthält alle kubischen Monommultiplikate von W außer zunächst X₀X₁X₂W, denn H=WP₁. Für jedes i multipliziere die lineare Syzygie ΣXᵢdᵢᵃ=0 mit X_jX_l, {i,j,l}={0,1,2}. Modulo dem Diagonalbild bleibt genau X₀X₁X₂dᵢᵃ. Da diese Koeffizienten W aufspannen, gehört auch X₀X₁X₂W zum Diagonalbild. Folglich

\[
 H+a_1^2H+a_2^2H=WP_3=HP_2,\qquad \dim D_H=3n-L=3.
\tag{A10}
\]

**hergeleitet (Prosa)** — Dies rekonstruiert V §3.2 (24)–(26), wobei die Obergrenze für L bereits durch `c16_HP2_le` und die Gleichheit L=18 durch (A4) bereitgestellt sind. Die kubische Syzygienzählung aus V §3.2 (25) ist hier nicht erforderlich. Der neue Beweisbedarf gegenüber L16 liegt in WP₁=H, der primitiven Kreuzproduktform und der Diagonalsurjektivität, nicht in der Obergrenze für HP₂.

### 1.2. R=0 (beide ν-Zweige) und R=1: Diagonalsättigung

**hergeleitet (Prosa)** — Bei w=0 ist nach (A8),(A10) δ≤min(7,3)=3. Bei R=0 verschwindet EE, und (A6) verlangt 24≤18+q_Y+δ≤22, auch für ν=1. Bei R=1 ist ν=q_Y=0 und dim EE=1; (A6) verlangt 24≤18+3+δ. Also δ≥3. Wegen (A10) folgt

\[
 \delta=3=\dim D_H,\qquad D_*=D_H\subseteq E^3,\qquad \dim E=4.
\tag{A11}
\]

**hergeleitet (Prosa)** — Dies ist die volle Diagonalsättigung, mit dem korrigierten D_* aus G. Sie folgt aus dem vollständigen Zeugen, nicht aus einer behaupteten Gleichheit von ker(j_∇) und D_E. Die allgemeine Kappe 7 allein reicht für den Ausschluss nicht; die spezifische Kappe 3 aus der Surjektivität (A10) ist entscheidend. Die vollständige ganzzahlige Abrechnung steht in Anhang A.

### 1.3. Normalformlemma: der Koeffizientenraum von D_H hat Dimension mindestens fünf

**hergeleitet (Prosa)** — Wir zeigen nun unabhängig von den Fehlerabbildungen: Unter der in §1.1 hergeleiteten Präsentation von H mit genau zwei linearen Syzygien, primitivem Kreuzprodukt aus drei unabhängigen Quadriken und dᵢᵃ, die W aufspannen, hat der von allen drei Komponenten aller Tripel in D_H erzeugte Unterraum von H Dimension mindestens fünf. Dann widerspricht (A11) der Dimension vier von E. Fundstelle der zu prüfenden Vorlage: V §4.3.

**hergeleitet (Prosa)** — Seien M_a die 3×3-Koeffizientenmatrizen der Syzygien L_a(X)=M_aX, in der W-Basis. Der Kern des 3×6-Blocks [M₁|M₂] hat Dimension drei. Für r=(r¹,r²) aus diesem Kern setze Q_a=Σᵢrᵃᵢ X_jX_l, wobei {i,j,l}={0,1,2}. Multipliziert man L_a mit Q_a und addiert, so verschwindet der Koeffizient des Monoms X₀X₁X₂, denn er ist M₁r¹+M₂r². Alle übrigen Terme haben genau einen Quadratfaktor und können eindeutig entsprechend diesem Quadrat gruppiert werden. Der Koeffizient zu X_i² ist die W-wertige Linearform

\[
 \mathcal H_i(r)=\sum_{a=1}^2\sum_{j\ne i} r^a_{k(i,j)} X_j d_i^a,
 \qquad \{i,j,k(i,j)\}=\{0,1,2\}.
\tag{A12}
\]

**hergeleitet (Prosa)** — Daher liegt (ℋ₀(r)(a),ℋ₁(r)(a),ℋ₂(r)(a)) in D_H. Die Evaluation des freien 9-dimensionalen Raums W⊗P₁ nach H hat exakt den Kern span(L₁,L₂). Um fünf unabhängige Komponenten in H zu erhalten, genügt es, fünf der in (A12) erzeugten Linearformen zu finden, die zusammen mit L₁,L₂ im freien Raum unabhängig sind.

**hergeleitet (Prosa)** — Zulässige Basiswechsel: W-Basis, homogene Variablenbasis und Syzygienbasis dürfen geändert werden. Der Variablenwechsel ist zunächst nur ein Wechsel der Basis des dreidimensionalen Raums formaler Linearformen; die Evaluation erfolgt weiterhin auf demselben Rahmen. In Charakteristik 2 ist (Σ tᵢXᵢ)²=Σtᵢ²Xᵢ². Eine invertierbare Variablenmatrix T liefert eine invertierbare quadrierte Matrix, deren Determinante det(T)² ist. Deshalb transformieren die drei Komponenten einer Diagonalrelation durch eine invertierbare konstante 3×3-Matrix, und ihr gemeinsamer Koeffizientenspann in H bleibt gleich. Wir dürfen die Normalform über dem algebraischen Abschluss bestimmen: Dimensionen des Diagonalkerns und seines Koeffizientenspanns bleiben bei der Skalarenweiterung erhalten. Primitivität und Komponentenunabhängigkeit gelten dort durch die in §1.1 über diesem Körper ausgeführte Argumentation, also ohne einen ungeprüften gcd-Abstieg.

#### Regulärer Matrixbüschel

**hergeleitet (Prosa)** — Enthält span(M₁,M₂) einen invertierbaren Operator, normiere diesen als M₁=Id und M₂=T₀. Dann muss T₀ zyklisch sein, d.h. ein Minimalpolynom vom Grad drei haben. Andernfalls gilt über dem algebraischen Abschluss eine der folgenden Möglichkeiten: T₀ ist skalar; T₀ ist diagonalisierbar mit einer Eigenebene und einer Eigenlinie; oder T₀=λId+N₀ mit N₀²=0 und Rang N₀≤1. Im ersten Fall ist X×T₀X null. Im zweiten ist jede Komponente durch die Koordinate auf der Eigenlinie teilbar (in einer Eigenbasis T₀=diag(λ,λ,μ)). Im dritten nichtskalaren Fall schreibe N₀X=e·ℓ(X); das Kreuzprodukt ist ℓ(X)(X×e), also ebenfalls nicht primitiv. Alle Möglichkeiten widersprechen §1.1. Für einen Operator auf einem dreidimensionalen Raum mit Minimalpolynom vom Grad drei gibt es eine zyklische Basis, etwa über die Jordansche Normalform. In dieser Basis

\[
 M_1=\mathrm{Id},\qquad M_2=T_0=\begin{pmatrix}0&0&\alpha\\1&0&\beta\\0&1&\gamma\end{pmatrix}.
\tag{A13}
\]

**hergeleitet (Prosa)** — In Charakteristik 2 gilt für r im Blockkern r¹=T₀r². Für r²=e₀,e₁,e₂ liefern die Komponenten (A12), in der Reihenfolge (r²-Index,i)=(0,0),(0,1),(1,0),(1,1),(2,0), die fünf Linearformen

\[
 X_2w_0,\quad X_2w_2,\quad X_1w_0+X_2w_1,\quad X_0w_1,\quad
 \gamma X_1w_0+X_1w_1+\beta X_2w_0.
\tag{A14}
\]

**hergeleitet (Prosa)** — Sie sind frei unabhängig für alle α,β,γ: In einer Relation tötet die Koordinate X₁w₁ den letzten Faktor, X₂w₁ den dritten, X₀w₁ den vierten und die beiden verbleibenden Koordinaten die ersten beiden. Ferner enthält L₁ die Koordinate X₀w₀, die weder in L₂ noch in (A14) vorkommt; L₂ enthält X₁w₂, die in (A14) und L₁ fehlt. Also sind (A14) auch modulo span(L₁,L₂) unabhängig. Der symbolische 7×7-Minor in Anhang A ist in F₂[α,β,γ] identisch eins, nicht nur für einige Spezialisierungen. Die Koeffizientendimension ist mindestens fünf.

#### Singulärer Matrixbüschel

**hergeleitet (Prosa)** — Sind alle Büscheloperatoren singulär, besitzt wenigstens einer Rang zwei, da andernfalls die beiden Generatoren je Rang≤1 und der Block [M₁|M₂] Rang≤2 hätten. Normiere diesen Operator als M₁=diag(1,1,0) und schreibe M₂=(B₀,b;c^T,d₀) in Blockform mit B₀ der Größe 2×2. Das Determinantenpolynom det(xM₁+yM₂) verschwindet identisch über dem unendlichen algebraisch abgeschlossenen Körper. Sein Koeffizient bei x²y liefert d₀=0, bei xy² liefert er c^Tb=0; der Koeffizient bei y³ ergibt c^T adj(B₀)b=0 und daher c^TB₀b=0 (adj(B₀)=tr(B₀)Id−B₀). Wegen Rang[M₁|M₂]=3 ist c≠0.

**hergeleitet (Prosa)** — Angenommen b≠0. Durch Basiswechsel in den ersten zwei Koordinaten, die M₁ erhalten, und Skalierung der dritten Zeile darf b=e₀, c^T=(0,1) gewählt werden. Die Bedingung c^TB₀b=0 macht B₀ obere Dreiecksmatrix. Dann lauten die beiden Spalten (X₀,X₁,0)^T und (αX₀+βX₁+X₂,γX₁,X₁)^T. Alle Komponenten des Kreuzprodukts sind durch X₁ teilbar; das widerspricht §1.1. Somit b=0 und beide Operatoren besitzen die gemeinsame rechte Kernrichtung e₂.

**hergeleitet (Prosa)** — Die Syzygien hängen also nur von X₀,X₁ ab. Das Kreuzprodukt besteht aus drei unabhängigen binären Quadriken, also einer Basis des dreidimensionalen Raums der binären Quadriken. Durch W-Basiswechsel kann seine primitive Richtung zu (X₁²,X₀X₁,X₀²)^T gebracht werden. Deren binär-lineare Syzygien haben Dimension zwei: Die Abbildung aus den sechs linearen Koeffizienten auf die vier kubischen Monome hat Rang vier, weil alle vier Monome als Produkte mit den drei Quadriken auftreten. In Charakteristik 2 sind daher als Syzygienbasis möglich

\[
 L_1=(X_0,X_1,0)^T,\qquad L_2=(0,X_0,X_1)^T.
\tag{A15}
\]

**hergeleitet (Prosa)** — In (A12) setze nacheinander (r¹,r²)=(e₂,0),(0,e₂),(e₁,e₀). Diese Tripel erfüllen die Blockkernbedingung. Die jeweils ersten beiden Komponenten ℋ₀,ℋ₁ liefern insgesamt

\[
 X_1w_0,\ X_0w_1,\ X_1w_1,\ X_0w_2,\ X_2w_0,\ X_2w_2.
\tag{A16}
\]

**hergeleitet (Prosa)** — Es sind sechs verschiedene Koordinaten des freien Raums W⊗P₁. Die Koordinaten X₀w₀ und X₁w₂, die in L₁ bzw. L₂ vorkommen und in den sechs Vektoren fehlen, sichern ihre Unabhängigkeit modulo span(L₁,L₂). Der 8×8-Minor in Anhang A ist ebenfalls eins modulo zwei. In diesem Fall ist die Koeffizientendimension sogar mindestens sechs.

### 1.4. Schluss für w=0

**hergeleitet (Prosa)** — Beide Büscheltypen liefern einen Koeffizientenspann von D_H von Dimension ≥5. (A11) würde ihn in E von Dimension 4 einschließen. Widerspruch. Zusammen mit §1.2 sind alle drei Zweige für w=0, B=3 in Charakteristik 2 ausgeschlossen. Das Normalformlemma ist damit aus den in §1.1 explizit hergeleiteten Eingängen rekonstruiert. Es wird nicht als bereits vorhandener Lean-Satz ausgegeben.

## 2. w=1, B=3, R=0, ν=1: der Y-Linien-Zweig

### 2.1. Der verbleibende erste Fehler wird wirklich abgerechnet

**hergeleitet (Prosa)** — Nach der Restliste in §0 sind u=q=ν=1, σ=1, ε=2; nach §0.2 ist q_Y=1. R=0 liefert u₁(E)=u₂(E)=0 **global**, also EE=0. Daher sind alle f_i in (A5) für jedes x∈K₂(E) null. Mit den Inklusionen i_Ω,i_Y der beiden Koordinatenräume gilt global

\[
 u_B(j)=-\Theta(j_\nabla)+i_Y(u_B(j)|_Y).
\tag{A17}
\]

**hergeleitet (Prosa)** — Der zweite Summand in (A17) liegt im Y-getragenen Raum i_Y(M_Y) von Dimension eins. Er liegt aber nicht automatisch in K′. Insbesondere wäre es unzulässig, allein aus (A17) Θ(j_∇)∈K′ oder j_∇=0 auf ganz K₂(E) zu folgern. Stattdessen wird die lineare Abbildung x↦u_B(Ma)|Y auf K₂(E) betrachtet. Ihr Rang ist höchstens q_Y=1, weil Ma∈J³₀. Auf ihrem Kern verschwindet der zweite Summand tatsächlich. Genau dort gelten die Schlusskette aus §0.1 und D_*⊆D_E⊆D_H. Insbesondere ist δ≥dim K₂(E)−1≥24−L−1. Dies ist der Ersatz für `theta_grad_E0`, der im Bericht 16 q_Y=0 verlangt. Es ist keine Erweiterung dieses Satzes auf ganz K₂(E), sondern ein Unterraumsatz mit kontrollierter Kodimension.

### 2.2. Zwei Quadrat-Koszulrelationen genügen: Herleitung von C16 (24)

**hergeleitet (Prosa)** — Wähle 0≠h∈I. Wegen hP₁⊆W und K35a ist W=hP₁. Ebenso hP₂⊆H, und K35b gibt dim hP₂=6. Wähle h′∈H\hP₂. Dann H=hP₂⊕Fh′, wie in V §3.3. Insbesondere HP₂=hP₄+h′P₂. Die Diagonalauswertung H³→V hat Bild H+a₁²H+a₂²H. Dieses enthält hP₄: Jedes homogene Monom vom Grad vier in drei Variablen ist durch mindestens ein X_i² teilbar. Die Quotientendimension von HP₂ modulo diesem Bild ist daher höchstens drei, weil von den sechs Monommultiplikaten in h′P₂ die drei Quadratmonome bereits enthalten sind. Somit

\[
 \dim D_H\le 3n-(L-3)=24-L.
\tag{A18}
\]

**hergeleitet (Prosa)** — (A18) rekonstruiert den für diesen Zweig nötigen Teil von V §3.3 (28); die dortige zusätzliche Kappe 6 und die genaue Bestimmung von k=dim HP₁ sind für den Schluss nicht erforderlich. Mit (A17) und (A6) ergibt sich

\[
 24-L-1\le\delta=\dim D_*\le\dim D_H\le24-L,
 \qquad \operatorname{codim}_{D_H}D_*\le1.
\tag{A19}
\]

**hergeleitet (Prosa)** — Setze g₀=h, g₁=a₁²h, g₂=a₂²h, G₂=span(g₀,g₁,g₂); diese drei sind nach K35b unabhängig. Im Diagonalkern D_H liegen die drei unabhängigen Tripel

\[
 (g_1,g_0,0),\qquad (g_2,0,g_0),\qquad (0,g_2,g_1).
\tag{A20}
\]

**hergeleitet (Prosa)** — Die Auswertung des ersten Tripels ist g₁+a₁²g₀=0, die des zweiten ebenso, die des dritten ist a₁²a₂²h+a₂²a₁²h=0. Die drei Tripel sind unabhängig wegen der Unabhängigkeit der g_i. Ihr Spann K_sq hat Dimension drei. Nach (A19) besitzt K_sq∩D_* Dimension mindestens zwei. Es wird nicht angenommen, dass alle drei Tripel oder gar die ganze Quadrat-Koszul-Ebene in D_* liegen.

**hergeleitet (Prosa)** — Lineares Kongruenzlemma (char 2). Identifiziere G₂ mit F³ über die Basis (g₀,g₁,g₂); ein Tripel aus G₂³ wird als Matrix mit den drei Koeffizientenvektoren als Spalten dargestellt. K_sq entspricht exakt den alternierenden 3×3-Matrizen, d.h. den symmetrischen Matrizen mit Null auf der Diagonalen. Für zwei unabhängige Matrizen A,B dieses Raums gilt Bild A+Bild B=F³. Andernfalls wäre die gemeinsame Bildsumme in einem Unterraum der Dimension höchstens zwei. Wähle P∈GL₃(F), der diesen Raum in F²×0 überführt. Die Matrizen PAP^T und PBP^T bleiben alternierend, denn für jeden Vektor x gilt x^TPAP^Tx=0 und ebenso für B; ihre Bilder liegen in F²×0. Daher verschwinden jeweils die letzte Zeile und (durch Symmetrie) die letzte Spalte. Eine alternierende 2×2-Matrix hat nur einen freien Eintrag. Der Raum solcher Matrizen ist höchstens eindimensional, im Widerspruch zur erhaltenen Unabhängigkeit. Dieser Schluss gilt ohne Perfektheit, algebraischen Abschluss oder Division durch zwei.

**hergeleitet (Prosa)** — Wähle zwei unabhängige Tripel aus K_sq∩D_*. Alle ihre Komponenten liegen in E, weil D_*⊆E³. Nach dem Kongruenzlemma spannen diese Komponenten ganz G₂. Also G₂⊆E. Da R=0 bereits u_i(E)=0 liefert, ist C16 §4 (24) nun innerhalb dieses Zweiges hergeleitet:

\[
 \boxed{G_2=\operatorname{span}(h,a_1^2h,a_2^2h)\subseteq E,
 \qquad\dim E=4,\qquad u_1(E)=u_2(E)=0.}
\tag{A21}
\]

**hergeleitet (Prosa)** — Außerdem h∈E∩W, also t≥1; die Restliste liefert t≤1. Die Aussage t=1 wird hier nur als Kontrolle mitgeführt. (A19)–(A21) stellen die benötigte Fassung von `koszul_squares` dar: nicht alle drei Koszul-Paare müssen verfügbar sein, es genügen zwei unabhängige Linearkombinationen der drei festen Quadrat-Koszultripel. Für q_Y=1 ist es im vorliegenden Block nicht nötig, den allgemeineren Gradientensatz für zwei beliebige Quadriken erneut zu formalisieren. Fundstellen: V §4.5 (32), G §2.1–2.2; L16 `theta_grad_E0`, `koszul_squares` haben noch die im Bericht beschriebenen stärkeren Voraussetzungen.

### 2.3. Herleitung von (33) der Vorarbeit, ohne Y-Invarianzannahme

**hergeleitet (Prosa)** — Sei jetzt 𝓛={f∈K′:f|Y∈M_Y}. Die Restriktion 𝓛→M_Y ist surjektiv, weil M_Y⊆K′_Y; ihr Kern ist U. Daher dim 𝓛=u+ℓ=2. Sämtliche ersten Brent- und Richtungsfehler liegen in 𝓛 (V §3.1; L16 `brentU_Y_mem`). Das ist vorerst nur eine Aussage über ihre Y-Projektion. Weder 𝓛=U⊕Y₀ noch i_Y(M_Y)⊆K′ wird vorausgesetzt.

**hergeleitet (Prosa)** — Wir dürfen für die nachfolgende Rechnung zwei unabhängige gute konstante Richtungen wählen (`generic_good_directions`, L16; C16 §0). Ihre neuen Koordinaten werden wieder mit 1,2 bezeichnet. Der Wechsel erhält W,I,H, den Quadratspann G₂ (wegen char 2 und invertierbarer quadrierter Wechselmatrix), die Injektivität (A3) und die Fehlerformeln. Die guten Richtungen können erforderlichenfalls nach Erweiterung der Konstanten gewählt werden; es genügt eine unendliche Auswahl im bewegten Rahmen. Die beiden c_i sind dann auf Ω invertierbar. Der Rang der Y-Projektion jedes ersten Fehlers auf H ist weiterhin höchstens eins, entweder aus dem generischen Rang oder aus dem gemeinsamen Bild M_Y.

**hergeleitet (Prosa)** — Aus (A21) und (A2) an h folgt ψ(a_i h)=−c_i h. Anwenden von (A2) an a_i h∈H ergibt wegen 2=0 und ψ(a_i²h)=0:

\[
 \psi(a_i h)=-c_i h,\quad u_i(a_i h)|_\Omega=0,\quad
 e_i:=u_i(a_i h)\in\mathcal L\cap F^Y,\quad
 w_i(a_i h)=b_0e_i+c_i^2h.
\tag{A22}
\]

**hergeleitet (Prosa)** — Die letzte Gleichung ist global, da c_i auf Y null ist. Die zwei Vektoren c₁²h,c₂²h sind unabhängig: Aus (A3) sind c₁h,c₂h unabhängig. Auf dem Träger von h gibt es deshalb einen nichtverschwindenden 2×2-Minor der beiden Spalten c₁,c₂ nach Division durch die dortigen h-Koordinaten. Quadrieren dieses Minors (Frobenius in char 2) und Wiedereinsetzen der nichtnulligen h-Koordinaten liefert einen nichtverschwindenden Minor für c₁²h,c₂²h. Dies ist `sq_minors_independent` (L16; C16 §0 L2), hier für die zwei gewählten Richtungen.

**hergeleitet (Prosa)** — Wären beide e_i null, lägen die beiden unabhängigen Quadrate aus (A22) in U: w_i(a_i h)∈K′ und wäre auf Ω getragen. Das ist bei dim U=1 unmöglich. Folglich 𝓛∩F^Y≠0. Da U⊆𝓛, U∩F^Y=0 und dim 𝓛=2, folgt zwingend

\[
 \boxed{Y_0=\mathcal L\cap F^Y,\quad \dim Y_0=1,\quad
 \mathcal L=U\oplus Y_0.}
\tag{A23}
\]

**hergeleitet (Prosa)** — Das ist (33) aus V §4.5, nicht (33) aus C16 §5.3 (anderer Zweig). Insbesondere liegt jetzt der Ω-Teil jedes ersten Brent- und Richtungsfehlers in U. Diese Feststellung wird erst **nach** (A21),(A22) benutzt. Es wird weiterhin keine Invarianz b₀Y₀⊆K′ verlangt; (A23) besagt nur die direkte Summe der beiden Trägerteile der ersten Fehler.

### 2.4. Der gemischte Ω-Fehler und der abschließende Rangwiderspruch

**hergeleitet (Prosa)** — Wähle 0≠y₀∈Y₀ und schreibe e₁=αy₀,e₂=βy₀. Nach §2.3 ist (α,β)≠(0,0). Der kombinierte Vektor

\[
 \beta w_1(a_1h)-\alpha w_2(a_2h)=
 \beta c_1^2h-\alpha c_2^2h
\tag{A24}
\]

**hergeleitet (Prosa)** — liegt in K′, da beide zweiten Fehler darin liegen; die b₀y₀-Terme heben sich exakt auf. Die rechte Seite ist auf Ω getragen und nach der Unabhängigkeit der Quadrate nicht null, also ist sie eine Basis von U. Dies rekonstruiert C16 §4.2 (27). Es wurde dabei nicht gefolgert, dass die beiden einzelnen Vektoren b₀e_i zu K′ gehören.

**hergeleitet (Prosa)** — Auf W gilt die Vertauschungsidentität aus C16 §0 (4), L16 `uOnH_liftH_comm`:

\[
 u_i(a_jx)-u_j(a_ix)=a_ju_i(x)-a_iu_j(x).
\tag{A25}
\]

**hergeleitet (Prosa)** — Sie folgt direkt durch Ausmultiplizieren der Definition u_i in (A2); beide gemischten π-Terme stimmen überein. Da u₁(h)=u₂(h)=0, folgt global f₁₂:=u₁(a₂h)=u₂(a₁h). Setze f=f₁₂|Ω, mit Nullfortsetzung. Aus (A23) ist f∈U. Die Identität (A25) ist auch an a₁h,a₂h∈W anwendbar, weil h∈I. Da u_i(a_j²h)=0 nach (A21), liefert sie auf Ω

\[
 u_1(a_1a_2h)|_\Omega=-a_1f,\qquad
 u_2(a_1a_2h)|_\Omega=-a_2f.
\tag{A26}
\]

**hergeleitet (Prosa)** — Alle linken Seiten sind in U nach (A23). Also fP₁⊆U. Wäre f≠0, wäre nach (A24) f eine nichtnullige Kombination der beiden Quadrate. Auf Ω schreibe r_c=c₂/c₁; dann hat f die Form (A,B₀ nicht beide null)

\[
 f=(A+B_0 r_c^2)c_1^2h.
\tag{A27}
\]

**hergeleitet (Prosa)** — Weil dim U=1 und fP₁⊆U, sind f,a₁f,a₂f linear abhängig; es gibt also eine nichtnullige affine Linearform L₀ mit L₀f=0. Auf dem Teil des Ω-Trägers von h, wo f nicht null ist, verschwindet L₀. Auf dem verbleibenden Teil gilt A+B₀r_c²=0, weil c₁ auf Ω invertierbar ist. Eine nichtnullige Kombination A+B₀X² besitzt in Charakteristik 2 höchstens eine verschiedene Nullstelle. Ist dieser verbleibende Teil nicht leer, so ist r_c dort konstant gleich r₀; damit (c₂−r₀c₁)L₀h=0. Außerhalb Ω ist die Gleichung automatisch null. Wegen h∈W liegt L₀h in H. (A3) erzwingt L₀h=0, im Widerspruch zu K35a. Ist der verbleibende Teil leer, gilt stattdessen c₁L₀h=0, mit demselben Widerspruch. Daher f=0. Das ist die in diesem Zweig nötige eindimensionale Fassung von C16 §0 L1/L2 und §4.2; sie benutzt keine Aussage über den Y-Teil von f₁₂.

**hergeleitet (Prosa)** — Aus (A21), (A22), (A25), (A26) und f=0 verschwinden nun beide ersten Fehler **auf Ω** auf allen sechs Basisvektoren von hP₂: auf h,a₁²h,a₂²h wegen (A21); auf aᵢh für den gleichgerichteten Fehler wegen (A22), für den anderen wegen f=0; auf a₁a₂h wegen (A26). Auf Y dürfen die Fehler weiterhin nichtnull sein. Mit (A2) erhält man auf diesem Block

\[
 \psi(hP_2)=\operatorname{span}(c_1h,c_2h,(a_1c_2+a_2c_1)h).
\tag{A28}
\]

**hergeleitet (Prosa)** — Hier sind die ψ-Werte auf h und den Quadraten null, auf aᵢh gleich −cᵢh, und auf a₁a₂h folgt (A28) durch Anwendung der Liftformel an a₂h mit u₁(a₂h)|Ω=0. Die drei Erzeuger sind unabhängig: Eine Relation mit Koeffizienten A,B₀,C₀ wäre eine c-Kombination von (A h+C₀a₂h) und (B₀h+C₀a₁h) in H. Nach (A3) sind beide Klammern null, und K35a liefert A=B₀=C₀=0. Also hat ψ auf hP₂ Rang 3. Insbesondere E∩hP₂=G₂; die ganze ℬ hat wegen B=3 diesen Block als Bild.

**hergeleitet (Prosa)** — Für eine gute Richtung λ gilt auf hP₂ nach dem Verschwinden der ersten Ω-Fehler und (A2)

\[
 w_\lambda(x)|_\Omega=-c_\lambda\psi(x),\qquad
 \operatorname{rk}(w_\lambda|_{hP_2}\text{ auf }\Omega)=3.
\tag{A29}
\]

**hergeleitet (Prosa)** — Dagegen liegt das ganze Bild w_λ(hP₂) in K′. Der Kern seiner Restriktion auf Y ist daher ein Unterraum von U, also höchstens eindimensional. Das Y-Bild hat Dimension höchstens eins, weil w_λ(x)|Y=b₀u_λ(x)|Y und der erste Y-Fehler Rang höchstens ν=1 hat. Somit

\[
 \operatorname{rk}(w_\lambda|_{hP_2})
 \le\dim U+\nu=2,
\tag{A30}
\]

**hergeleitet (Prosa)** — im Widerspruch zu (A29). Der Y-Linien-Zweig ist ausgeschlossen. Dies schließt C16 §4.2/§4.3 mit der in diesem Text selbst hergeleiteten (24) und (33); die Fehler auf Y wurden weder global auf null gesetzt noch als separat in K′ liegend vorausgesetzt, bevor (A23) dies für die erste Fehlerlinie erzwang.

## Anhang A — Ausgeführte exakte Python-Kontrolle

**hergeleitet (Prosa)** — Das folgende Skript wurde mit Python 3 und SymPy ausgeführt. Es prüft die ganzzahligen Schritte in §§0,1.2,2.2 und die Koeffizienten-Matrixrechnung (A12)–(A16). Im regulären Fall ist die Rechnung symbolisch über dem Polynomring F₂[α,β,γ]. Die ausgegebenen Minorzeilen sind nullbasiert in der zeilenweisen Vektorisierung der 3×3-Koeffizientenmatrizen; Spalten sind die beiden Syzygien und danach die ausgewählten Komponenten. Die Prüfung umfasst alle Parameterwerte in jedem Körper der Charakteristik 2, nicht nur kleine endliche Körper. Die Normalformklassifikation selbst ist das Prosaargument in §1.3.

```python
from itertools import product
import sympy as sp

n, B, s, v, hstar = 7, 3, 3, 4, 0
N = n-B
cap = min(hstar+v+B, 2*v+B, 2*N)
print('N =', N, '; allgemeine Kappe =', cap)
print('w=0: (16) + L<=18, eta=0 ->',
      [L for L in range(19) if 6*N <= L+3*B-s])
for R, nu, qY in [(0,0,0),(0,1,1),(1,0,0)]:
    L = 18
    lower = 6*N-L-3*R-qY
    upper = min(cap, 3*n-L)
    ds = [d for d in range(cap+1) if lower<=d<=upper]
    print(f'w=0 R={R} nu={nu}: delta_min={lower}, delta_max={upper}, delta={ds}')
print('w=1, R=0, nu=1, qY=1:')
for L in range(18,22):
    lower = 6*N-L-1
    upper_DH = 24-L
    print(f'L={L}: delta>={lower}, dim_DH<={upper_DH}, codim<={upper_DH-lower}')

alpha, beta, gamma = sp.symbols('alpha beta gamma')
I = sp.eye(3)
T = sp.Matrix([[0,0,alpha],[1,0,beta],[0,1,gamma]])
Z = sp.zeros(3,1)
def H(M1,M2,r1,r2,i):
    return sp.Matrix(3,3,lambda u,j:
        0 if i==j else r1[3-i-j]*M1[u,i]+r2[3-i-j]*M2[u,i])
def vec(M):
    return sp.Matrix(list(M)) # Zeilenweise, Index 3*u+j

def mod2(p):
    return sp.Poly(p,alpha,beta,gamma,modulus=2).as_expr()

R = [H(I,T,T*I[:,k],I[:,k],i)
     for k,i in [(0,0),(0,1),(1,0),(1,1),(2,0)]]
RM = sp.Matrix.hstack(*map(vec,[I,T]+R))
rows = [0,1,2,3,4,7,8]
minor = mod2(RM[rows,:].det())
assert minor == 1
print('regulaer: Minorzeilen', rows, '; Determinante mod 2 =', minor)

M1 = sp.diag(1,1,0)
M2 = sp.Matrix([[0,0,0],[1,0,0],[0,1,0]])
S = []
for r1,r2 in [(I[:,2],Z),(Z,I[:,2]),(I[:,1],I[:,0])]:
    assert all(mod2(x)==0 for x in M1*r1+M2*r2)
    S += [H(M1,M2,r1,r2,i) for i in [0,1]]
SM = sp.Matrix.hstack(*map(vec,[M1,M2]+S))
rows = [0,1,2,3,4,6,7,8]
minor = mod2(SM[rows,:].det())
assert minor == 1
print('singulaer: Minorzeilen', rows, '; Determinante mod 2 =', minor)
```

**hergeleitet (Prosa)** — Vollständige Rohausgabe (Exitcode 0):

```text
N = 4 ; allgemeine Kappe = 7
w=0: (16) + L<=18, eta=0 -> [18]
w=0 R=0 nu=0: delta_min=6, delta_max=3, delta=[]
w=0 R=0 nu=1: delta_min=5, delta_max=3, delta=[]
w=0 R=1 nu=0: delta_min=3, delta_max=3, delta=[3]
w=1, R=0, nu=1, qY=1:
L=18: delta>=5, dim_DH<=6, codim<=1
L=19: delta>=4, dim_DH<=5, codim<=1
L=20: delta>=3, dim_DH<=4, codim<=1
L=21: delta>=2, dim_DH<=3, codim<=1
regulaer: Minorzeilen [0, 1, 2, 3, 4, 7, 8] ; Determinante mod 2 = 1
singulaer: Minorzeilen [0, 1, 2, 3, 4, 6, 7, 8] ; Determinante mod 2 = 1
```

**hergeleitet (Prosa)** — Der Eintrag L=19 oder L=20 im zweiten Tabellenblock ist nur eine konservative ganzzahlige Zwischenprüfung; die Rechnung benutzt L∈[18,21] und ist sogar ohne die engere Restliste L∈{18,21} hinreichend. Sie behauptet nicht, dass die Zwischenwerte durch Verfahren realisiert werden.

## 3. Bilanz und Anschluss für Lean

| Restzweig | Ergebnis | Entscheidender Schritt |
|---|---|---|
| w=0, R=0, ν=0 | **hergeleitet (Prosa)** — ausgeschlossen | (A4), (A10), 24≤18+3 unmöglich |
| w=0, R=0, ν=1 | **hergeleitet (Prosa)** — ausgeschlossen | q_Y=1, (A6), (A10), 24≤18+1+3 unmöglich |
| w=0, R=1, ν=0 | **hergeleitet (Prosa)** — ausgeschlossen | (A11) gegen Koeffizientendimension ≥5 in §1.3 |
| w=1, R=0, ν=1 | **hergeleitet (Prosa)** — ausgeschlossen | (A19)–(A23), dann Ω-Rang 3 gegen globalen Rang ≤2 |
| w=1, ν=0, R=0 oder 1; B=4; übrige Fälle | **übernommen (Quelle)** — nicht erneut geprüft | L16, Nachträge Charakteristik 2 und Restzweige |
| Formale Zusammenführung über jedem Körper | **offen** | Neue Lean-Sätze für die obigen vier Zeilen und Anschluss an vorhandene Restliste |

**hergeleitet (Prosa)** — Für die beiden hier beauftragten Restteile bleibt unter den übernommenen Rahmenbausteinen keine weitere mathematische Teilfrage erforderlich. Der kleinste noch nicht formal umgesetzte Schritt im w=0-Zweig ist nicht die Obergrenze für L, sondern die Syzygienpräsentation mit primitivem Kreuzprodukt und der anschließende Koeffizientenspann-Satz. Für den Y-Zweig ist der neue Kernbaustein (A19) und das Kongruenzlemma; der restliche Fehlerlift ist direkt linear. Eine Suche nach einem endlichen Brent-Kandidaten ist für diese Schlussketten nicht nötig.

**hergeleitet (Prosa)** — Vorschlag zur Übertragung in Lean (Bezeichnungen für neue Lemmata sind Arbeitsnamen, keine Behauptung ihrer Existenz):

1. **`triangle_witness_diag` / `triangle_witness_budget`.** K₂(E), Ma und (M+Mᵀ)a wie in §0.1 definieren, als vollständigen Kern der drei Ω-Zeilenfehler und des Y-Teils des ersten Brent-Fehlers. Anschluss an `triangle_coupling`, `syzygy_zero_of_Theta_mem` (wie in L16 `theta_grad_E0`), `uOnH_lin`, `c_comb_Kprime` sowie die lineare Auswertungsinjektivität. (A6) ist Rang-Nullität; (C5) von G killt die gemischten Koeffizienten. Danach Kappen (A8) über `finrank_inf_ker_add` und den Δ-Kern. Wichtig: Nicht `theta_grad_E0` mit unverändertem globalem Schluss bei q_Y=1 aufrufen.
2. **`c16_B3_L_eq_eighteen_of_w0`.** `c16_B3_branch_any` bzw. `c16_B3_branch_of_good`, `c16_HP2_le`, `six_n_sub_B_le`; EE=0 für R=0, für R=1 und ν=0 EE⊆U über `Y_zero_of_good`; daraus η=0. Die Rechnung ist `omega` nach Umformung (A4).
3. **`W_linear_syzygies_w0` / `diag_surj_of_W_syzygies`.** (A9) aus den Kreuzproduktidentitäten, Rang über dem Polynombruchkörper und K35a/K35b, Determinantenargument mit kubischer Unabhängigkeit auf W (V §3.2; L16 verweist auf `degree_three_independent`/`cubic_form_zero`). Die konkrete Signatur dieses Eingangs in Paket 15 ist vor dem Anschluss zu kontrollieren. Die Surjektivität (A10) danach als elementarer Monomfall: nur das Produkt der drei verschiedenen Variablen fehlt. L16 `finrank_HP2_add_le` und `c16_HP2_le` vermeiden eine weitere kubische Syzygienzählung. R=0 fällt dann durch (A6), bei R=1 ergibt Ranggleichheit D_*=D_H.
4. **`diag_coeff_span_ge_five_w0`.** Übertragung von §1.3, zunächst rein für 3×3-Matrixbüschel und die Evaluation von W⊗P₁. Die beiden Minoridentitäten können direkt als sieben bzw. acht Koordinatengleichungen geschrieben werden (Anhang A), kein CAS-Aufruf in Lean nötig. Bei algebraischem Abschluss nur Skalarenweiterung der endlichdimensionalen linearen Daten; Injektivität des Auswertungsoperators für Grad 1,2,3 sowie die beiden Dimensionen müssen übertragen werden. Regulären Fall über zyklischen Operator, singulären über Determinantenkoeffizienten und binäre Quadriken. (A11) widerspricht diesem Satz. Das ist der größere noch ausstehende Formalisierungsteil.
5. **`two_square_koszul_span` / `c16_Yline_square_plane`.** `c16_B3_w1_Yline` oder `c16_B3_w1_Yline_of_alg`, `ell_eq`, `brentU_Y_mem`, `nu_le_ell`, `HP2_le_of_inner`, die Quadrat-Monomrechnungen (`quad_mul_quad`, `quadP_single`). (A18) kann durch die Grad-vier-Monomliste und die drei fehlenden gemischten Multiplikate von h′ umgesetzt werden. Mit `triangle_witness_diag`, (A6), EE=0 und q_Y=1 folgt (A19). Die drei festen Quadrat-Koszultripel (A20) haben einen mindestens zweidimensionalen Schnitt mit D_*. Alternierende Matrizen mit gemeinsamer Bildsumme in einer Ebene haben nach Kongruenz Dimension≤1. Ergebnis (A21) liefert die fehlende Quadrat-Ebene, ohne die q_Y=0-Voraussetzung von `theta_grad_E0` oder `koszul_squares` zu verwenden.
6. **`c16_Yline_split` / `c16_Yline_false`.** `ell_eq`, `brentU_Y_mem`, `sq_minors_independent`, `uOnH_liftH_comm`, `generic_good_directions`. Rang-Nullität der Restriktion auf 𝓛 und (A22) ergeben (A23). Der in C16 §4.2 verwendete Trägerschluss lässt sich aus `support_line_ratio`, `support_line` und `sq_minors_independent` ableiten; `f_zero_of_sq_span` im Bericht betrifft U als ganzen Quadratraum und sollte hier nicht ohne Anpassung auf die eindimensionale Linie angewendet werden. Für (A30) die Rangformel der Y-Restriktion auf dem Bild des zweiten Fehlers verwenden. `rank_contra_of_u_zero` ist in seiner berichteten bisherigen Fassung für global verschwindende erste Fehler formuliert; hier wird lediglich das Verschwinden ihrer Ω-Teile gebraucht, dafür die explizite Rangobergrenze dim U+ν. Die Modifikation ist genau (A28)–(A30).
7. **Zusammenbau.** Mit `c16_B3_w1_Yline_of_alg` die bereits formal ausgeschlossenen w=1-Zweige anschließen, w=0 aus Schritt 4; B=4 und B≠2 aus den bestehenden Paketen. Erst nach dieser Umsetzung, Gegenlesung, vollständigem Aussagen-Abgleich und dem üblichen Axiom-/Build-Lauf kann die neue charakteristikfreie Hauptaussage geprüft werden. Keine Änderung der vorhandenen Challenge-/Solution-Dateien durch diesen Text.

**offen** — Für die unabhängige Abnahme besonders zu prüfen: die genaue Schnittstelle der kubischen Unabhängigkeit auf W in den vorhandenen Lean-Paketen, die Skalarenweiterung und Basiswechsel in §1.3, sowie die Trägerprojektionen in §2.3/§2.4. Die beiden symbolischen Minoren und die ganzzahligen Rechnungen sind als zusätzliche reproduzierbare Kontrollen ausgeführt. Dieser Text ist keine Statusänderung.
