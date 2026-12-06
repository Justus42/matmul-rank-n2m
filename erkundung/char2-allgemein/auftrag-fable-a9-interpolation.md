Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Fable (Console): eine strukturelle Idee für A₉ in Charakteristik 2

Diese Datei ist vollständig: Prompt, Problemstellung und alle Quellen stehen darin. Sie wird als Ganzes in die Claude Console eingefügt. Einstellungen: Modell `claude-fable-5-2`, max tokens 128000, Aufwand „Hoch“, Aufgabenbudget (Beta) aktiv.

---

## Prompt

Du bist Mathematiker und arbeitest an einem offenen Fall einer unteren Schranke für den Tensorrang der Matrixmultiplikation ⟨3,2,m⟩. Die Quellen unten sind ungeprüfte Prosa anderer KI-Modelle (ChatGPT, GPT 6.2 Astra). Übernimm nichts ungeprüft, was du benutzt.

**Ziel:** Für m = 9 in Charakteristik 2 ist bei einem hypothetischen Verfahren der Länge 44 nur noch der Fall u_Ω = 7 offen. Er zerfällt nach ρ = dim⟨k, Tk, Nk⟩ in drei Zweige. Alle drei sind trotz vieler Teilausschlüsse offen, und alle drei laufen auf dasselbe gekoppelte Interpolationsproblem hinaus (Quelle C, §2.6 und §3.5; Quelle D, Bedingung (II)). Die bisherigen Werkzeuge sind lokal: Markierungszählung, Kapazitäten, Rangtests an einzelnen Blöcken und Geraden, endliche Rechnung über GF(8) und GF(16). Eine Suche über festen Körpern kann aber nie alle Körper der Charakteristik 2 abdecken.

**Gesucht ist eine globale, strukturelle Idee,** die u_Ω = 7 für alle drei Zweige zugleich ausschließt, oder wenigstens einen davon vollständig. Mögliche Richtungen, ohne Vorgabe:
- eine Invariante des ganzen Blocksystems (17-dimensionaler Raum 𝒱, Operatoren T, N, Begleitmatrix), die bei D = Fk ≠ 0 einen Widerspruch zur Kubikbedingung der zehn Normalen erzwingt;
- ein Dimensions- oder Gradargument auf der Varietät aller zulässigen Daten (zehn Normalen, Blockzerlegung, Operatoren, k), das die Bedingungen als überbestimmt erweist;
- ein Argument über den sieben-dimensionalen Quotienten V_∞/Fk und die gepaarten Zeilen, das die Ränge (11) bzw. (25) in Quelle C oder (I) in Quelle D für alle ρ gemeinsam verletzt;
- die Frobenius-Struktur (Charakteristik 2), die schon bei D = 0 den Ausschluss getragen hat.

Wenn du vermutest, dass u_Ω = 7 tatsächlich realisierbar sein könnte, sag es und begründe es. Dann wäre ein konkreter Konstruktionsansatz über einem kleinen Körper der wertvollste Beitrag, denn er würde R(⟨3,2,9⟩) = 44 in Charakteristik 2 möglich machen.

**Arbeitsweise:** Denk nicht endlos. Nach einer ersten Prüfung der Ansätze wähle den vielversprechendsten und schreib ihn aus. Wenn du merkst, dass der Denkraum knapp wird, schreib den Zwischenstand auf, statt weiterzudenken. Eine sauber formulierte Teilidee mit klarer Lücke ist mehr wert als keine Antwort.

**Form der Antwort:**
- Deutsch, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**; die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Notation wie in den Quellen, mit Verweis auf die Formelnummern.
- Am Ende eine Bilanz: welche Idee, was sie leistet, wo genau die Lücke liegt, welche endliche Rechnung sie prüfen würde.
- Höchstens etwa zwölf Seiten.

---

## Problemstellung in Kürze (Zusammenfassung des Begleitchats, nicht Teil der Quellen)

- **Rahmen:** Profil A₉ = (3,0,0,0,1,3,0), m = 9, Länge r = 44, Charakteristik 2. Nach Elimination der Y-Summanden zerfällt der Raum 𝒱 (Dimension 17) direkt in Blöcke X_P über Y-Punkten P, mit X_P ⊆ P² ⊗ (P^[2])^⊥ und dim X_P ∈ {1, 2} (Quelle A, §3; Quelle B, (C7)). T und N sind blocktreu, die Begleitmatrix [[0, I], [N, T]] ist diagonalisierbar.
- **Ω-Stellen:** Es gibt zehn Ω-Stellen mit Rohgeraden L = ℙ⟨a, b⟩ und Normalen n = a × b, deren Kubikauswertungen unabhängig sind. Ihre Pfadkoeffizienten (z, Tz, Nz) = λ(a², a⊗b + b⊗a, b²) ⊗ n^[2] spannen U_L.
- **Rangtest (Astra):** Mit B = (π₀, π₀T, π₀N) gilt u_Ω ≤ 8 − dim ker B. Bei ker B = 0 (vollständige Inzidenz) folgt ein Widerspruch (Quelle B, §2). Also ist D = ker B = Fk ≠ 0 und u_Ω ≤ 7.
- **Offener Fall u_Ω = 7:** A_n z_L = s_L k. Defekte Geraden (s_L ≠ 0) meiden den Träger K von k. ρ = dim⟨k, Tk, Nk⟩.
- **Stand nach Quellen B, C, D:**
  - ρ = 1: höchstens sieben reguläre defekte Geraden, t ≤ 9, Rangtest (11).
  - ρ = 2: K nicht kollinear, d_K ≥ 6, Rangtest (25).
  - ρ = 3: |K| ≥ 6, Quartiktest R_Φ ≤ 6 (I), über GF(8) alle Neunpunkt-Systeme ausgeschlossen.
  - Offen bleibt das gekoppelte Problem: Gibt es Daten, die zugleich die Blockgleichungen, (C21), die Kubikbedingung, den Blockrang (26) und die Diagonalisierbarkeit erfüllen?

## Quellen

- **A** — `chatgpt-a-familie-9-11.md`, §3 (ChatGPT): Blocksystem, Operatoren T, N, Eigenproblem, Umkehrung.
- **B** — `chatgpt-a9-uomega7-defektgerade.md`, §0–§3, §6, §7 (ChatGPT): Rangtest, Markierungen, Defektabrechnung (C1)–(C21). §4 und §5 (Teilausschlüsse) sind weggelassen. Die Korrekturen der Gegenlesung von Claude Code sind in Quelle C, §1, zusammengefasst; deren §1 ist hier weggelassen. Die wichtigsten: (1 : 0) ist nie Nullstelle von (C14); τ ≠ 0 bei ρ = 1; „Q kein Y-Blockpunkt“ in (C18) nur bei ρ = 2; vier kollineare Zweierblöcke spannen nur sieben Dimensionen.
- **C** — `chatgpt-a9-rho1-rho2.md`, §0, §2, §3, §5 (ChatGPT): Zweige ρ = 1 und ρ = 2, ohne die ganzzahlige Abzählung §4.
- **D** — `openrouter/astra-a9-rho3.md` (GPT 6.2 Astra), ohne Programmcode: Zweig ρ = 3, Quartiktest, Bedingung (II).

---

# Quelle A — chatgpt-a-familie-9-11.md, §3

## 3. Brent auf Y: vollständige Elimination der einzelnen Y-Summanden

### 3.1 Gemeinsamer Raum und die beiden Operatoren

**hergeleitet (Prosa)** — Setze \(\mathcal V=\mathcal X^\perp\subset E_{out}\), mit dim 𝓥=kₛ. Für jede Stelle definiere drei Zeilen

\[
 z=a\otimes q,\qquad l=b\otimes q-a\otimes p,\qquad n^{\mathrm{row}}=-b\otimes p.
\tag{18}
\]

**hergeleitet (Prosa)** — Alle drei liegen in 𝓥. Der von ihnen gebildete Polynomialpfad ist

\[
 (sa+tb)\otimes(sq-tp)=s^2 z+st l+t^2n^{\mathrm{row}}.
\tag{19}
\]

**hergeleitet (Prosa)** — Auf Ω sind die binären Gleichungen (13) gerade die Aussage, dass alle drei Koeffizienten in 𝓥 liegen. Auf Y folgt dies aus (14). Die Zeilen \(b_\omega\otimes q_\omega+\mathcal V\) bilden eine Basis von E_out/𝓥 genau dann, wenn die Θ-Matrix in (15) invertierbar ist. Das ist ein weiterer Weg, den Θ-Rang ohne Wahl der Syzygienlifts zu prüfen.

**hergeleitet (Prosa)** — Sei Zmat die Matrix der z-Zeilen, Lmat und Nmat die Matrizen der l- bzw. n^row-Zeilen (nicht zu verwechseln mit dem Raum Z=F^Ω). Dann col Zmat=S=K′ und col Lmat,col Nmat⊆K′, nach den Brent-Gruppen. Somit gibt es eindeutig bestimmte Endomorphismen T,N von 𝓥 mit

\[
Tz_t=l_t,\qquad Nz_t=n_t^{\mathrm{row}}\quad(t\in Y\cup\Omega).
\tag{20}
\]

**hergeleitet (Prosa)** — Denn jede lineare Relation der Zeilen z annihiliert die Spalten von Zmat und damit auch die beiden anderen Spaltenräume. Dies ist der direkte globale Konsistenztest auf Ω allein: Die Matrix der z_ω und die horizontale Verkettung [Zmat_Ω | Lmat_Ω | Nmat_Ω] müssen denselben Zeilenrang haben. Dieser Test prüft noch keine Y-Faser.

### 3.2 Blockzerlegung und quadratisches Eigenproblem

**übernommen (Quelle)** — W=K′|Y ist a-invariant, da C=K′⊕F^Ω a-invariant ist. Aus T8 und (2) folgt \(F^Y=W\oplus\beta W\) mit β=b₀|Y. Für jeden verschiedenen a-Punkt P auf Y sei Y_P die entsprechende Faser und W_P=W∩F^{Y_P}. Dann W=⊕ W_P. Die direkte Summe mit βW zerfällt ebenfalls nach diesen Fasern, daher |Y_P|=2d_P, d_P=dim W_P. Dies ist die bekannte Y-Struktur aus den älteren Arbeiten.

**hergeleitet (Prosa)** — In der dualen Zeilenform setze \(X_P=\operatorname{span}\{z_t:t\in Y_P\}\subset\mathcal V\). Weil die Restriktion von K′ nach Y injektiv ist, spannen die Y-Zeilen die ganze 𝓥; die W-Zerlegung dualisiert zu \(\mathcal V=\bigoplus_P X_P\), dim X_P=d_P. Die möglichen Räume liegen in

\[
\begin{aligned}
\mathcal V_P&=\{P\otimes(P\otimes h,x):F_j(P)\cdot h=\ell_j(P)\cdot x\ \forall j\},\\
X_P&\subseteq\mathcal V_P.
\end{aligned}
\tag{21}
\]

**hergeleitet (Prosa)** — P ist für tatsächliche Y-Daten mit P₀=1 normiert. (21) enthält bereits die neun Koszul-Bedingungen. Die beiden Operatoren T,N erhalten jedes X_P. Zur Nachrechnung in der Spaltenform: auf Y ist l=βz−a⊗p und n^row=−β(a⊗p), folglich β²z=βl−n^row. Für f=Zmat_Y v∈W ist die Zerlegung β²f=−Nmat_Y v+βLmat_Y v bezüglich W⊕βW eindeutig. Die so definierten Spaltenoperatoren kommutieren mit allen a-Multiplikationen auf W, weil β mit diesen kommutiert und W a-invariant ist. Dual erhält man genau T,N aus (20) und deren Blockinvarianz auf X_P.

**hergeleitet (Prosa)** — Auf einer Y-Stelle folgt deshalb

\[
 (\beta_t^2 I-\beta_t T_P+N_P)z_t=0,
 \qquad T_P=T|_{X_P},\quad N_P=N|_{X_P}.
\tag{22}
\]

**hergeleitet (Prosa)** — Definiere die Begleitmatrix auf X_P⊕X_P durch

\[
\boxed{\mathcal C_P=\begin{pmatrix}0&I\\-N_P&T_P\end{pmatrix}.}
\tag{23}
\]

**hergeleitet (Prosa)** — Die Paare (z_t,β_t z_t) für t∈Y_P bilden eine Basis von X_P²: Dies ist die duale Fassung von W_P⊕βW_P=F^{Y_P}. Sie sind Eigenvektoren der Matrix (23) zu den Eigenwerten β_t. Also muss die Begleitmatrix über F diagonalisierbar sein; bei Suche über den algebraischen Abschluss genügt, dass ihr Minimalpolynom keine mehrfachen Nullstellen hat. Verschiedene Eigenwerte sind nicht notwendig, wenn der Eigenraum die erforderliche Multiplizität besitzt. Diese Präzisierung ist wichtig bei mehrdimensionalen Fasern.

### 3.3 Umkehrung: vollständiger Ersatz der Y-Summanden

**hergeleitet (Prosa)** — Das folgende System verwendet keine einzelnen Y-Summanden, keine Ausgabevektoren und, in den Fällen von (9), keine freien Operatoren. Seine Daten sind (a) die Relationsmatrix 𝓡, (b) die m+1 Ω-Zeilen der Normalform (10), (c) eine Menge verschiedener Y-Punkte P und Räume X_P⊆𝓥_P. Prüfe:

1. 𝓡 hat Dimension t und den gewünschten reinen quadratischen H-Kern. Definiere 𝒳 als das Urbild von 𝓡 im formalen linearen Syzygienraum und 𝓥=𝒳^⊥. Auf Ω gilt (13), a₀=1, a×b≠0; die Ω-Zeilen b⊗q mod 𝓥 bilden eine Basis.
2. Die Räume X_P sind nichtnullig und 𝓥=⊕ X_P. Sei pr_P die zugehörige Projektion. Für jeden P existieren T_P,N_P auf X_P mit

\[
T_P\operatorname{pr}_P z_\omega=\operatorname{pr}_P l_\omega,
\quad N_P\operatorname{pr}_P z_\omega=\operatorname{pr}_P n_\omega^{\mathrm{row}}\qquad(\omega\in\Omega).
\tag{24}
\]

3. Jede Begleitmatrix (23) besitzt eine Eigenbasis (über dem gewählten Körper, gegebenenfalls nach Erweiterung). Falls ein SC/FE-Rahmen verlangt wird, ergänze die FE-Gleichheitsbedingungen an den a-Punkten: keine gemeinsame Ω-/Y-Faser, gleiche normierte α auf einer mehrfachen Ω-Faser. Die Y-Punkte dürfen von Anfang an entsprechend gewählt werden.

**hergeleitet (Prosa)** — Notwendigkeit wurde in §§2–3.2 hergeleitet. Zur Hinlänglichkeit: Wähle auf jedem X_P² eine Eigenbasis der Begleitmatrix. Jeder Nichtnull-Eigenvektor hat die Form (z,β z) mit z≠0. Erzeuge daraus eine Y-Stelle mit a=P, b=β P, und q,p eindeutig aus

\[
 P\otimes q=z,\qquad P\otimes p=\beta z-T_P z.
\tag{25}
\]

**hergeleitet (Prosa)** — Wegen (21) und der Blockinvarianz besitzen beide q,p genau die Y-Form aus (10). Die erzeugte Stelle hat l=T_P z und n^row=N_P z nach (22). Damit liegen für alle Stellen die drei Zeilen (18) in demselben Graphen der beiden globalen Endomorphismen T=⊕T_P,N=⊕N_P auf 𝓥. Da die Y-z die ganze 𝓥 spannen, hat die Matrix der w̄-Zeilen exakt Rang kₛ. Die Y-Paare (a⊗q,b⊗q) bilden eine Basis von 𝓥². Eine Relation unter allen w-Zeilen würde nach Projektion auf b⊗q mod 𝓥 wegen der Θ-Basisbedingung zunächst alle Ω-Koeffizienten null machen und danach wegen der Y-Paarbasis alle übrigen Koeffizienten. Also rk w=r. (17) liefert die Ausgabevektoren. Es gibt genau 2Σ d_P=2kₛ Y-Zeilen und m+1 Ω-Zeilen, also r=5m−1.

**hergeleitet (Prosa)** — Auch die bezeichneten Profilränge folgen für diesen skalierten Rahmen: K′=col Zmat, weil die Ausgabe Γ die drei Störspalten aus (16) annihiliert und dim K′=kₛ. S=K′, U=0 aus dem Y-Rang. Die direkte Y-Blockzerlegung impliziert C|Y=W, also dim C≤kₛ+|Ω|=3m; die Brent-Zerlegung K′⊕Θ(J³₀)⊆C erzwingt Gleichheit, somit g=d=0. Die ersten neun q-Spalten sind h_l,a₁h_l,a₂h_l; alle m q-Spalten sind unabhängig, weil aus den Brent-Gleichungen Σ ξ_i q_i=0 nur ξ=0 folgt. Also dim H≥3. Wegen D=0 (hier W⊕βW=F^Y,U=0) gilt ψ=0 auf H und u_i=0; das lineare Kernlemma (6) der Vorarbeit gibt 3 dim H≤m≤11, mithin dim H=3. Aus ψ(a_i h)=−c_i h für h∈V₀ folgt V₀=0. e=0 und h*=m−8 folgen aus den Dimensionsidentitäten. Der gewünschte L-Wert ist durch den reinen Teil von 𝓡 festgelegt, denn die Auswertung von 𝓜₂ hat Rang kₛ und enthält 𝓡 im Kern. Damit ist das System exakt für solche skalierten A-Rahmen und insbesondere notwendig für die bewegte Familie und hinreichend für ein kritisches Verfahren. Soll der konkrete generische `Moves`-Rahmen selbst zusätzlich geprüft werden, kann man die rekonstruierte Zerlegung scheren und die Profilränge rational in z testen; diese zusätzliche Prüfung ist für die Existenz eines Verfahrens der Länge r nicht erforderlich.

### 3.4 Eindeutigkeit der Operatoren und kleinste lokale Tests

**hergeleitet (Prosa)** — In den Fällen mit (9), insbesondere A₁₀ bei 2≠0, gilt notwendig

\[
\boxed{\operatorname{span}\{\operatorname{pr}_P z_\omega:\omega\in\Omega\}=X_P.}
\tag{26}
\]

**hergeleitet (Prosa)** — Andernfalls wähle ein nichtnulliges Funktional auf X_P, das alle projizierten Ω-Zeilen annihiliert, und setze es auf allen anderen Blöcken null fort. Die Auswertung dieses Funktionals auf allen z_t ergibt einen Nichtnullvektor in K′ mit Ω-Anteil null und Y-Träger ausschließlich auf P. Das widerspricht (9). Die Herleitung benötigt weder vollständige gute Graphlage noch einen der Haushalte t=8,9 aus C22.

**hergeleitet (Prosa)** — Somit sind T_P,N_P in (24) eindeutig bestimmt. In Spaltenkoordinaten auf X_P schreibe Z_P,L_P^{data},N_P^{data} für die d_P×(m+1)-Matrizen der projizierten Daten. Der lokale Test lautet

\[
\operatorname{rk} Z_P=d_P,\quad
\operatorname{rk}\begin{bmatrix}Z_P\\ L_P^{data}\\N_P^{data}\end{bmatrix}=d_P.
\tag{27}
\]

**hergeleitet (Prosa)** — Wenn (27) gilt, löse T_P Z_P=L_P^{data} und N_P Z_P=N_P^{data}; dann nur noch (23) prüfen. Falls (9) nicht zur Verfügung steht, darf (26) nicht als notwendige Bedingung unterstellt werden. In diesem Fall behalten (24) ihre allgemeine, exakte Bedeutung mit möglicherweise freien Fortsetzungen der Operatoren auf ein Komplement. Das ist der einzige Unterschied in der Block-Suchform.


---

# Quelle B — chatgpt-a9-uomega7-defektgerade.md (Auszug)

## 0. Rahmen, Lesestand und Ergebnis

**übernommen (Quelle)** — Repo `Justus42/matmul-rank-n2m`, `main` bei `cdecc732fddfeb8eb2b7325e7187972a659cb2bc`. Gelesen: `erkundung/char2-allgemein/openrouter/astra-a-familie.md`, insbesondere der Rangtest (A), (B) und §1; `erkundung/char2-allgemein/chatgpt-a-familie-9-11.md` §3, außerdem die in derselben Datei benötigten Definitionen und Eingänge in §§0, 1.3, 2. Keine weiteren Repo-Dateien oder externen Arbeiten konsultiert. Die SC/FE- und Präsentationseingänge werden als Voraussetzungen der Untersuchung verwendet.

**hergeleitet (Prosa)** — (A) und (B) stimmen, ebenso der Ausschluss der vollständigen Inzidenz aus Astras §1. Für den verlangten nächsten Zweig setze ich `u_Ω=7`, `D=Fk≠0` und unterscheide die neue Hilfsdimension

\[
\rho=\dim\langle k,Tk,Nk\rangle\in\{1,2,3\}.
\tag{C1}
\]

**hergeleitet (Prosa)** — Bei ρ=1 fällt der Fall genau einer Defektgeraden; außerdem fällt der Fall, dass alle Defektgeraden Ausnahmegeraden sind. Bei ρ=2 fällt der Fall ohne gemeinsame projektive Nullstelle der binären Vektorquadrik \(s^2k+stTk+t^2Nk\); ferner fällt der gesamte Fall eines kollinearen Trägers von k, auch mit gemeinsamer Nullstelle. Bei ρ=3 ist ein kollinearer Träger unmittelbar unmöglich. Die Anzahl gewöhnlicher Markierungen und die Dimensionskosten der Ausnahmegeraden lassen sich für jeden der drei Ränge exakt angeben.

**offen** — Der vollständige Ausschluss von u_Ω=7 ist nicht erreicht. Insbesondere fehlen die Mehrfach-Defektfälle bei ρ=1, der nichtkollineare Fall bei ρ=2 mit gemeinsamer Nullstelle und der nichtkollineare Fall bei ρ=3. Die Schranke u_Ω≤6 wird nicht behauptet. Alle Rechnungen unten sind symbolische lineare Algebra und ganzzahlige Ungleichungen in Prosa; kein Skript, keine Computersuche, kein Lean-Lauf, keine Änderung am Repo. Die neuen Teilausschlüsse benötigen unabhängige Gegenlesung.

## 1. Unabhängige Kontrolle von (A) und (B)

**übernommen (Quelle)** — `chatgpt-a-familie-9-11.md` (18)–(24): \(\mathcal V\) hat Dimension \(2m-1\), zerfällt direkt in die Blöcke \(X_P\subseteq P\otimes F^m\), \(P_0=1\), und T,N erhalten jeden Block. Für alle Stellen gelten

\[
z=a\otimes q,\qquad Tz=l=b\otimes q-a\otimes p,\qquad Nz=n^{\rm row}=-b\otimes p.
\tag{C2}
\]

**hergeleitet (Prosa)** — Sei \(\pi_i\) die Kontraktion im ersten Faktor, \(A_i=\sum_P P_i\operatorname{pr}_P\). Auf jedem Block gilt \(\pi_i=P_i\pi_0\), also auf ganz 𝓥

\[
A_0=I,\quad \pi_i=\pi_0A_i,\quad [A_i,T]=[A_i,N]=0.
\tag{C3}
\]

**hergeleitet (Prosa)** — Insbesondere ist mit \(Bv=(\pi_0v,\pi_0Tv,\pi_0Nv)\)

\[
BA_i z=(a_iq,\ b_iq-a_ip,\ -b_ip),\qquad
Bz=(q,\ b_0q-p,\ -b_0p).
\]

**hergeleitet (Prosa)** — Subtraktion ergibt genau (kein Vorzeichenverlust in beliebiger Charakteristik)

\[
B(A_i-a_iI)z=(0,c_iq,-c_ip),\quad c_i=b_i-a_i b_0.
\tag{C4}
\]

**hergeleitet (Prosa)** — Der Vektor \((A_i-a_iI)z\) liegt in \(\ker\pi_0\). Auf Ω ist mindestens eines von c₁,c₂ ungleich null. Daher liegt der Raum der gepaarten Ω-Zeilen, mit einer zusätzlichen Nullkomponente, im Bild \(B(\ker\pi_0)\). Die q-Zeilen aller Stellen spannen \(F^m\): Sonst wäre ein nichtnulliger Vektor der zweiten rechten Eingabezeile für sämtliche Summanden unsichtbar, was mit den Brent-Gleichungen unvereinbar ist. Weil \(q_t=\pi_0z_t\), folgt \(\operatorname{rk}\pi_0=m\).

\[
\dim\ker\pi_0=m-1,\qquad
u_\Omega\le\dim B(\ker\pi_0)=m-1-\dim D,
\quad D=\ker B\subseteq\ker\pi_0.
\tag{C5}
\]

**hergeleitet (Prosa)** — Das ist (A) einschließlich der ersten Hälfte von (B). Für \(n=a\times b\) gilt \(n(a)=n(b)=0\). Mit \(A_n=\sum n_iA_i\) ergibt sich aus (C2), (C3)

\[
BA_nz=(\pi_nz,\pi_nl,\pi_nn^{\rm row})=(0,0,0).
\tag{C6}
\]

**hergeleitet (Prosa)** — Also \(A_nz\in D\), die zweite Hälfte von (B). In Blockkoordinaten ist das \(\operatorname{pr}_P A_nz=n(P)\operatorname{pr}_Pz\). Bei D=0 ist dies die vollständige Inzidenz von z; die Inzidenz von Tz,Nz folgt aus der Blockinvarianz. Dieser Rangtest benutzt die vollständige Blockstruktur samt Brent-Eingang (oder die hinreichende Rekonstruktion aus §3.3), nicht bloß beliebige lokale Ω-Zeilen. Der Buchstabe D bezeichnet hier ausschließlich Astras Nichtinzidenzraum, nicht einen früheren Ergänzungskern.

## 2. Kontrolle der Markierungsrechnung bei D=0

**übernommen (Quelle)** — `astra-a-familie.md` §1 und `chatgpt-a-familie-9-11.md` (10), (13)–(15), (21): Ab jetzt A₉, Charakteristik 2. Im reinen Frobeniusfall ist

\[
\mathcal V=\ker(\mathrm{tr}:\Gamma^2F^3\otimes F^3\to F),\qquad
\dim\mathcal V=17,
\quad X_P\subseteq P^2\otimes(P^{[2]})^\perp.
\tag{C7}
\]

**hergeleitet (Prosa)** — Hier bezeichnet Γ² den Raum der symmetrischen invarianten Tensoren (dividierte Konvention), P²=P⊗P, P^[2] das koordinatenweise Quadrat und tr die Diagonalkontraktion. Jeder Block hat Dimension 1 oder 2. Auf einer Ω-Stelle mit Rohgerade \(L=\mathbb P\langle a,b\rangle\) und Normaler n gilt mit λ≠0

\[
(z,l,n^{\rm row})=\lambda\bigl(a^2,(a\otimes b+b\otimes a),b^2\bigr)\otimes n^{[2]}.
\]

**hergeleitet (Prosa)** — Die drei Vektoren sind unabhängig. Sie spannen den Raum

\[
U_L=\Gamma^2(\ker n)\otimes Fn^{[2]},\qquad \dim U_L=3.
\tag{C8}
\]

**übernommen (Quelle)** — Die zehn Normalen haben unabhängige Auswertungen auf allen ternären Kubiken. Insbesondere sind die zehn Rohgeraden verschieden; höchstens vier gehen durch einen Punkt, da fünf Auswertungen auf einer dualen Geraden auf binären Kubiken abhängig wären.

**hergeleitet (Prosa)** — Für jede Rohgerade setze \(X_L=\bigoplus_{P\in L}X_P\), \(d_L=\dim X_L\). Ein Punkt P∈L heißt für L markiert, wenn \(P^2\otimes n^{[2]}\in X_P\); ihre Anzahl sei m_L. Mit k_L bezeichne ich die Anzahl der Blöcke auf L mit nichtverschwindendem Bild bei Projektion des letzten Faktors modulo Fn^[2]. Ein Zweierblock ist stets markiert UND hat ein nichtverschwindendes Projektionsbild. Daher

\[
d_L=m_L+k_L.
\tag{C9}
\]

**hergeleitet (Prosa)** — In Koordinaten L: P=(s,t,0) ist die projizierte letzte Faktorrichtung proportional zu (t²,s²). Die projizierten Tensoren haben als Koordinaten die fünf Monome s⁴,s³t,s²t²,st³,t⁴ (mit Wiederholungen und Umordnung). Für bis zu fünf verschiedene Punkte von ℙ¹ sind diese Auswertungsvektoren unabhängig: Zu jedem gewählten Punkt nimmt man das Produkt der an den anderen Punkten verschwindenden Linearformen und ergänzt bei Bedarf auf Grad vier durch eine dort nichtverschwindende Linearform. Das Argument gilt auch am Fernpunkt und über jedem Körper. Folglich

\[
\dim(U_L\cap X_L)=d_L-\min(5,k_L).
\tag{C10}
\]

**hergeleitet (Prosa)** — Denn X_L liegt in Γ²(ker n)⊗F³; der Kern der Projektion des letzten Faktors dort ist genau U_L. Bei vollständiger Inzidenz ist die linke Seite 3. Für k_L≤5 (reguläre Gerade) folgt m_L=3. Für k_L>5 (Ausnahmegerade) folgt d_L=8. Diese Begriffe werden unten auch im Defektfall beibehalten.

**hergeleitet (Prosa)** — Nachrechnung von Astras Zählung: Drei Ausnahmegeraden kosten mindestens 24−6=18 Dimensionen. Zwei kosten mindestens 14; außerhalb ihrer Vereinigung verbleiben höchstens drei Dimensionen, also höchstens fünf Markierungen, während die übrigen acht regulären Geraden jeweils mindestens eine dort benötigen. Eine Ausnahmegerade kostet acht, außerhalb verbleiben neun Dimensionen mit Kapazität höchstens 17, während neun reguläre Geraden jeweils mindestens zwei Markierungen außerhalb brauchen. Damit dürfen keine Ausnahmegeraden vorkommen.

**hergeleitet (Prosa)** — Sei b die Anzahl der Zweierblöcke und f die Anzahl der vierfach markierten Punkte. Ein Einerblock trägt höchstens eine Markierung, ein Zweierblock höchstens vier; für einen nicht vierfach markierten Zweierblock ist die Kapazität drei. Also beträgt die Gesamtzahl höchstens

\[
17+b+f,\quad b\le8.
\tag{C11}
\]

**hergeleitet (Prosa)** — Zwei vierfach markierte Punkte müssen durch eine der zehn Rohgeraden verbunden sein; andernfalls würden ihre acht Geraden und die beiden übrigen (durch deren Schnittpunkt) durch drei Punktbüschel abgedeckt. Im Dualraum wäre das eine Kubik, die alle zehn Normalen annihiliert. Drei vierfach markierte Punkte können nicht auf einer der zehn Geraden liegen: Ihre Büschel würden dann sämtliche zehn Geraden abdecken, mit demselben Kubikwiderspruch. Von einem vierfach markierten Punkt aus gibt es deshalb höchstens vier weitere solche Punkte, also f≤5. Bei f=5 sind die zehn Rohgeraden genau die zehn Verbindungslinien der fünf Punkte. Jeder andere Punkt liegt auf höchstens zwei dieser Geraden (deren Endpunktpaare müssen disjunkt sein). In diesem Fall ist die Kapazität höchstens 27. Für f≤4 ergibt (C11) höchstens 29. Die 30 benötigten Markierungen sind unmöglich. Somit hält Astras (C): D≠0, u_Ω≤7.

**hergeleitet (Prosa)** — Zwei kleine Folgerungen für die spätere Zählung, unabhängig von D: (i) Vier vierfach markierte Punkte haben keine drei auf einer Rohgeraden, alle sechs Verbindungslinien kommen vor und ihre vier Büschel enthalten genau 16−6=10 verschiedene Geraden. Jede Rohgerade geht also durch mindestens einen der vier Punkte. (ii) Wenn auch nur eine Rohgerade höchstens eine Markierung hat, ist f=5 unmöglich, weil bei f=5 jede Rohgerade beide Endpunkte als Markierungen besitzt. Eine überhaupt unmarkierte Rohgerade erzwingt sogar f≤3 durch (i).

## 3. Der eindimensionale Defekt: exakte lokale Abrechnung

**hergeleitet (Prosa)** — Nehme nun u_Ω=7 an. (C5) und §2 geben D=Fk mit k≠0. Schreibe \(A_{n_\omega}z_\omega=s_\omega k\). Eine Gerade heißt *defekt*, wenn s_ω≠0; t sei deren Anzahl. Es gibt mindestens eine, sonst würde §2 greifen. Setze

\[
K=\{P:\operatorname{pr}_P k\ne0\},\qquad
X_K=\bigoplus_{P\in K}X_P,
\qquad D^+=\langle k,Tk,Nk\rangle.
\tag{C12}
\]

**hergeleitet (Prosa)** — K bezeichnet eine Menge von Y-Blockpunkten, nicht den Körper. Wegen der Blockinvarianz gilt D⁺⊆X_K. Da k∈ker B, gilt außerdem D⁺⊆ker π₀. Für jede defekte Gerade L folgt aus der Blockgleichung

\[
K\cap L=\varnothing,\qquad
A_n(U_L)=D^+,\qquad
\dim(U_L\cap X_L)=3-\rho,\quad \rho=\dim D^+.
\tag{C13}
\]

**hergeleitet (Prosa)** — Die mittlere Gleichung folgt aus den drei Pfadkoeffizienten: \(A_n z=s_\omega k, A_nl=s_\omega Tk, A_nn^{\rm row}=s_\omega Nk\). Der Kern von A_n auf ganz 𝓥 ist X_L; daher die letzte Gleichung. Für eine nichtdefekte Gerade ist die entsprechende Dimension 3. Mit (C9), (C10) erhält man die exakte Tabelle:

| Art der Geraden | Regulär k_L≤5 | Ausnahme k_L>5 |
|---|---|---|
| nichtdefekt | m_L=3, d_L=m_L+k_L | d_L=8, m_L≤2 |
| defekt, ρ=1 | m_L=2 | d_L=7, m_L≤1 |
| defekt, ρ=2 | m_L=1 | d_L=6, m_L=0 |
| defekt, ρ=3 | m_L=0 | unmöglich |

**hergeleitet (Prosa)** — Bei ρ=1 hat eine defekte Ausnahmegerade also höchstens einen Zweierblock; bei ρ=2 hat sie ausschließlich Einerblöcke. Bei ρ=3 kann eine defekte Gerade ausschließlich Einerblöcke tragen, mit d_L≤5, ohne bisherige positive untere Schranke für d_L. Die Tabelle ersetzt nicht die Kopplung der Nichtinzidenzen; sie ist eine notwendige Folgerung davon.

### 3.1 Gemeinsame Parameter-Nullstellen

**hergeleitet (Prosa)** — Setze für formale binäre Parameter x,y

\[
K_2(x,y)=x^2 k+xyTk+y^2Nk.
\tag{C14}
\]

**hergeleitet (Prosa)** — Der Name K₂ in (C14) bezeichnet hier nur die Vektorquadrik, nicht den früheren quadratischen Relationskern. Ist P∈L eine Markierung einer defekten Geraden und P∝xa+yb, dann gilt

\[
A_n(x^2z+xyl+y^2n^{\rm row})=s_\omega K_2(x,y)=0.
\tag{C15}
\]

**hergeleitet (Prosa)** — Also stammt jede solche Markierung aus einer gemeinsamen projektiven Nullstelle der drei Vektorkoeffizienten. Umgekehrt bedeutet eine gemeinsame Nullstelle, dass der zugehörige pure Tensor in U_L∩X_L liegt; bei einer Ausnahmegeraden muss er nicht selbst ein einzelner Block sein. Bei einer regulären Geraden ist U_L∩X_L gerade die direkte Summe der markierten Linien. Eine pure Quadratrichtung im Spann von zwei verschiedenen markierten Quadraten ist eine der beiden: In deren Basis erzeugt ein Punkt mit beiden Koeffizienten ungleich null einen nichtverschwindenden gemischten Tensor. Somit:

- **hergeleitet (Prosa)** — ρ=1: Tk=τk, Nk=ηk. Die Begleitmatrix auf Fk⊕Fk ist die Einschränkung der diagonalisierbaren globalen Begleitmatrix und selbst diagonalisierbar. Ihre zwei Eigenwerte sind verschieden, denn die skalare 2×2-Begleitmatrix ist nicht skalar. Die Vektorquadrik hat deshalb zwei verschiedene projektive Nullstellen (auch in Charakteristik 2, einschließlich eines möglichen Fernpunkts). Auf jeder regulären defekten Geraden sind dies genau die beiden markierten Parameterwerte, dieselben für sämtliche Geraden.
- **hergeleitet (Prosa)** — ρ=2: Der Koeffizientenraum der binären Vektorquadrik hat einen eindimensionalen Kern in F³. Daher höchstens eine projektive Nullstelle (Injektivität der Veronese-Abbildung); wenn es eine reguläre defekte Gerade gibt, existiert genau eine. Auf jeder solchen Geraden ist der markierte Punkt derjenige zu diesem gemeinsamen Parameterwert.
- **hergeleitet (Prosa)** — ρ=3: keine gemeinsame Nullstelle, keine Markierung einer defekten Geraden.

### 3.2 Trägergröße und der kollineare Fall

**hergeleitet (Prosa)** — Schreibe k_P=P²⊗g_P, g_P≠0 für P∈K. Aus π₀k=0 folgt \(\sum_{P\in K}P\otimes g_P=0\). Bei höchstens zwei verschiedenen Punkten ist das unmöglich. Bei drei nichtkollinearen Punkten ebenso. Bei drei kollinearen Punkten haben die P-Spalten eine eindimensionale Relationsmenge. Deshalb sind alle g_P proportional zu einem gemeinsamen g; aus \(g_P\perp P^{[2]}\) folgt, dass g die quadrierte Normale der Trägergeraden ist (bis auf Skalar). Für alle Vektoren in \(X_K\cap\ker\pi_0\) gilt dieselbe Beschreibung, also ist dieser Schnitt höchstens eindimensional. Bei vier nichtkollinearen Punkten hat die P-Matrix Rang drei, wieder müsste es einen gemeinsamen g geben, der diesmal alle vier quadrierten P annihiliert. Das ist unmöglich, da diese Rang drei haben. Somit

\[
|K|\ge3;\quad \rho\ge2\Rightarrow |K|\ge4;\quad
|K|\le4\Rightarrow K\text{ kollinear}.
\tag{C16}
\]

**hergeleitet (Prosa)** — Für eine defekte Gerade L ist A_n auf X_K invertierbar, da K∩L=∅. Die Nichtinzidenzkomponente des gesamten U_L ist exakt

\[
O_L=(A_n|_{X_K})^{-1}D^+,\qquad
U_L\subseteq X_L\oplus O_L,\qquad \dim O_L=\rho.
\tag{C17}
\]

**hergeleitet (Prosa)** — Für v∈O_L gilt \(\pi_nv=\pi_0A_nv=0\), da D⁺⊆ker π₀. Wegen der Symmetrie der ersten beiden Faktoren folgt \(v\in\Gamma^2(\ker n)\otimes F^3\). Das folgt etwa in einer Basis mit n als letzter Koordinate: Beide Indizes in n-Richtung verschwinden. Angenommen, K liegt auf einer Geraden L₀. Dann liegen die ersten beiden Faktoren von O_L auch auf L₀. L≠L₀ wegen K∩L=∅. Mit Q=L∩L₀ folgt deshalb

\[
O_L\subseteq Q^2\otimes(Q^{[2]})^\perp.
\tag{C18}
\]

**hergeleitet (Prosa)** — Die letzte Orthogonalität ist die Diagonalrelation in 𝓥. Der Raum rechts hat Dimension zwei; ρ=3 mit kollinearem Träger ist damit ausgeschlossen. Ist ρ=2, gilt Gleichheit in (C18). Q kann kein Y-Blockpunkt sein: Wäre ein X_Q≠0 vorhanden, läge X_Q⊆O_L⊆X_K, entgegen der direkten Blockzerlegung und Q∉K. Die Aussage gilt auch für einen Schnitt im Unendlichen, der ohnehin kein affiner Y-Punkt ist.

**hergeleitet (Prosa)** — Für ρ=2 und kollinearen Träger liefert (C18) noch mehr. Die Projektion von O_L modulo Fn^[2] ist die nichtnullige quartische Auswertungsrichtung am Punkt Q. Andererseits liegt ihr Bild im projizierten Bild von X_L: Der Raum X_L⊕O_L hat unter dieser Projektion Kern genau U_L (er enthält U_L und liegt in Γ²(ker n)⊗F³), folglich Bilddimension d_L+2−3=d_L−1. Nach (C10), (C13) hat bereits X_L dieselbe Bilddimension. Weil Q kein Blockpunkt ist, verlangt die Unabhängigkeit von bis zu fünf quartischen Auswertungen mindestens fünf projektiv verschiedene beitragende Blockpunkte auf L. Zusammen mit §3 ergibt dies

\[
\boxed{\rho=2,\ K\text{ kollinear}\ \Longrightarrow\ d_L=6\text{ für jede defekte Gerade},\quad
\text{höchstens ein Zweierblock auf ihr}.}
\tag{C19}
\]

**hergeleitet (Prosa)** — Dies gilt für reguläre Geraden (k_L=5,m_L=1) und für Ausnahmegeraden (k_L=6,m_L=0). Der entscheidende Nutzen ist die Kostenuntergrenze auch im regulären Fall, die aus (C13) allein nicht folgt.

## 6. Was an der vollständigen Zählung noch fehlt

**hergeleitet (Prosa)** — Die obigen Ausschlüsse geben die folgenden Restklassen für u_Ω=7. Bei ρ=1 sind mehrere defekte Geraden möglich, darunter reguläre Geraden mit genau zwei gemeinsamen markierten Parameterwerten. Bei ρ=2 muss K nichtkollinear sein (mindestens fünf Punkte), und mindestens eine defekte Gerade ist regulär; alle regulären defekten Geraden haben genau eine Markierung, zum selben gemeinsamen Parameterwert. Bei ρ=3 muss K ebenfalls mindestens fünf nichtkollineare Punkte enthalten; alle defekten Geraden sind regulär und haben keine Markierung. In diesem letzten Fall darf ihr Blockaufwand d_L nach den bisher erhaltenen lokalen Zahlen sogar null sein. Das ist der wesentliche Verlust gegenüber Astras vollständiger Inzidenz.

**offen** — Die bloße Ersetzung von 30 durch 30−ρt in der Kapazität (C11) für den Fall ohne Ausnahmegeraden schließt diese Klassen nicht aus. Beispielsweise verlangt die skalare Markierungsrechnung bei ρ=3,t=10 keine Markierung; die Zahlengleichungen (C9), (C10), (C13) lassen formal d_L=k_L=0 für alle diese Geraden zu. Das ist *keine* Realisierung der Tensoren oder des Operatorensystems. Es zeigt nur, weshalb die lokale Zählung ohne weitere Kopplung nicht denselben Widerspruch wie bei D=0 liefert. Insbesondere darf man D⁺ nicht durch D ersetzen: Aus k∈ker B folgen π₀Tk=π₀Nk=0, nicht aber ohne Weiteres Tk,Nk∈ker B.

**hergeleitet (Prosa)** — Ein zusätzlicher notwendiger globaler Test für eine nächste Rechnung: Für jede defekte Gerade muss mit denselben drei Vektoren k,Tk,Nk gelten

\[
\operatorname{pr}_{K}(x^2 z_\omega+xy l_\omega+y^2 n_\omega^{\rm row})
=s_\omega(A_{n_\omega}|_{X_K})^{-1}K_2(x,y).
\tag{C21}
\]

**hergeleitet (Prosa)** — Auf jedem Block P∈K sind die projizierten drei Pfadkoeffizienten aller defekten Geraden damit proportional zu demselben Tripel (k_P,T_Pk_P,N_Pk_P), mit *demselben* Skalierungsfaktor s_ω/n_ω(P) für alle drei. Insbesondere hat bei ρ=2 die einzige gemeinsame Parameter-Nullstelle auf allen regulären defekten Geraden denselben Wert in ihren jeweiligen Rohrahmen. Eine neue Kontrolle sollte (C21) und die Eigenbasis von (23) zusammen mit den quartischen Projektionen aus (C10) benutzen, nicht nur die Markierungszahlen. Die zusätzliche Rangbedingung (26) der Hauptgrundlage ist auch für A₉ verfügbar, da die rationale Unabhängigkeit in §1.3 dort gilt: Die z_ω-Projektionen müssen jeden einzelnen X_P aufspannen. Insbesondere ist ein Block außerhalb aller Rohgeraden, sofern vorhanden, notwendigerweise ein Einerblock in K (alle z_ω-Projektionen sind dort proportional zu k_P). Diese Bedingung wurde in den bisherigen Ausschlüssen nicht benötigt.

**offen** — Ein möglicher nächster Hebel ist die gemeinsame Nullstelle aus (C14): Im Rang-eins-Zweig gibt es zwei, im verbleibenden Rang-zwei-Zweig eine. Eine globale Scherung zu einem solchen Parameter trifft auf allen regulären defekten Geraden gleichzeitig eine markierte Y-Richtung. Die Auswirkungen dieser simultanen Spezialisierung auf Brent, die Eigenbasis und den affinen Rahmen müssen aber noch abgerechnet werden. Eine bloße Kollision von Ω- und Y-Punkten bei einem speziellen Parameter ist kein Widerspruch zur generischen FE-Voraussetzung.

## 7. Bilanz

| Gegenstand | Befund | Marke |
|---|---|---|
| (A) u_Ω≤m−1 | Stimmt; (C4)–(C5), jedes gepaarte Ω-Element liegt in B(ker π₀) | hergeleitet (Prosa) |
| (B) dim D≤m−1−u_Ω und A_n z∈D | Stimmt; (C5)–(C6) | hergeleitet (Prosa) |
| Astra §1, vollständige Inzidenz | Markierungsrang und Kapazitätsrechnung stimmen; u_Ω≤7 | hergeleitet (Prosa) |
| u_Ω=7, dim D=1 | Exakte lokale Defektabrechnung (C13) und gemeinsame Vektorquadrik (C14) | hergeleitet (Prosa) |
| ρ=1, genau eine defekte Gerade | Widerspruch, auch im scharfen Kapazitätsfall 29 | hergeleitet (Prosa) |
| ρ=1, alle defekten Geraden außergewöhnlich | Widerspruch durch Dimensions- und Markierungskosten | hergeleitet (Prosa) |
| ρ=1, t≥2, mindestens eine reguläre Defektgerade | Nicht ausgeschlossen | offen |
| ρ=2, keine gemeinsame Nullstelle oder keine reguläre Defektgerade | Widerspruch (§4.1) | hergeleitet (Prosa) |
| ρ=2, K kollinear | Widerspruch (§4.2), auch mit gemeinsamer Nullstelle | hergeleitet (Prosa) |
| ρ=2, K nichtkollinear, gemeinsame Nullstelle | Nicht ausgeschlossen | offen |
| ρ=3, K kollinear | Widerspruch zu (C18) | hergeleitet (Prosa) |
| ρ=3, K nichtkollinear | Nicht ausgeschlossen | offen |
| Ziel u_Ω≤6 | Kein vollständiger Ausschluss von u_Ω=7 | offen |

---

# Quelle C — chatgpt-a9-rho1-rho2.md (Auszug)

## 0. Lesestand und Eingänge

**übernommen (Quelle)** — Repository `Justus42/matmul-rank-n2m`, `main`, fixierter SHA [`2b085e03defb8fa782a71c18c9ec7c0a2583c69a`](https://github.com/Justus42/matmul-rank-n2m/commit/2b085e03defb8fa782a71c18c9ec7c0a2583c69a). Auftrag `erkundung/char2-allgemein/auftrag-chatgpt-a9-rho1-rho2.md`. Gelesen wurden nur die dort genannten Dateien: `chatgpt-a9-uomega7-defektgerade.md` (im Folgenden Vorarbeit, Nummern C1–C21), `gegenlesung-b10-a9-claude.md` §2 und die einschlägigen Aussagen zu §3.3, `openrouter/astra-a-familie.md` (A), (B), §1 und `chatgpt-a-familie-9-11.md` §§0,1.3,2,3 (im Folgenden Familie, insbesondere (9), (18)–(27)). Keine externen Quellen, keine Änderung des Repositories, keine Wiederholung der Fälle ρ=3.

**hergeleitet (Prosa)** — Ergebnis: Die fünf Korrekturpunkte aus Teil 0 tragen. Im Mehrfachdefekt bei ρ=1 liefert die Auswertung an den beiden gemeinsamen Parameterwerten einen neuen Rang-sieben-Test, insbesondere höchstens sieben reguläre defekte Geraden. Zusätzlich müssen die Farben der beiden Parameter an den Zweierblöcken strikte Inzidenzbedingungen erfüllen. Bei ρ=2, nichtkollinearem Träger, kostet X_K mindestens sechs Dimensionen; ein neuer Rang-sieben-Test verwendet die gemeinsame Nullstelle UND die Ableitung, wobei die Ableitung modulo F Tk zu nehmen ist. Die simultane Scherung lässt sich exakt als Matrixbüschel-Transformation schreiben; sie liefert nicht unmittelbar einen Widerspruch. Die ganzzahlige Abzählung in §4 schränkt die Restklassen ein, beseitigt aber nicht sämtliche notwendigen Hilfstupel. Die verbliebene algebraische Kopplung wird in §§2.6,3.5 konkret formuliert. Keine Suche nach Brent-Verfahren.

**übernommen (Quelle)** — A₉ in Charakteristik 2, mit voller SC/FE-Normalform. Sei F der Körper des gemeinsamen Rahmens (bei Bedarf Körpererweiterung). In der Frobenius-Basis ist

\[
 \mathcal V=\ker(\mathrm{tr}:\Gamma^2 F^3\otimes F^3\to F),\quad
 \dim\mathcal V=17,\quad
 \mathcal V=\bigoplus_P X_P,\quad
 X_P\subseteq P^2\otimes(P^{[2]})^\perp,\quad d_P=\dim X_P\in\{1,2\}.
\tag{1}
\]

**übernommen (Quelle)** — Alle Y-Punkte sind als P=(1,P₁,P₂) normiert; P² bedeutet P⊗P, [2] eintragsweises Quadrieren. Die zehn verschiedenen Ω-Geraden L haben a,b als Basis der Vektorebene, n=a×b als Normale, und nichtnullige Faktoren λ. Die zehn Normalen haben unabhängige Kubikauswertungen. Insbesondere gehen höchstens vier der Geraden durch einen Punkt, und keine drei Punktbüschel decken sämtliche zehn Geraden ab. Die Pfadkoeffizienten einer Ω-Stelle sind

\[
 z_L=\lambda a^2\otimes n^{[2]},\quad Tz_L=l_L=\lambda(a\otimes b+b\otimes a)\otimes n^{[2]},\quad
 Nz_L=\lambda b^2\otimes n^{[2]}.
\tag{2}
\]

**übernommen (Quelle)** — π_i bezeichnet die Kontraktion im ersten Faktor. A_i=Σ_P P_i pr_P, π_i=π₀ A_i; T,N,A_i sind blocktreu, A_i kommutieren mit T,N. Keine allgemeine Kommutativität zwischen T und N vorausgesetzt. Setze B=(π₀,π₀T,π₀N), V_∞=ker π₀. Aus (C4)–(C6) und u_Ω=7 folgt

\[
 \dim V_\infty=8,\quad D=\ker B=Fk\ne0,\quad \dim B(V_\infty)=7,
 \quad A_n z_L=s_Lk,
 \quad D^+=\langle k,Tk,Nk\rangle,\quad \rho=\dim D^+.
\tag{3}
\]

**übernommen (Quelle)** — K=supp_blocks(k), X_K=⊕_{P∈K}X_P, D⁺⊆X_K∩V_∞. Für defekte L (s_L≠0) gilt K∩L=∅. Die auf L liegenden Blöcke bilden X_L; m_L ist die Markierungszahl, k_L die Anzahl der dort modulo Fn^[2] beitragenden Blöcke. Nach (C9),(C10),(C13): d_L=m_L+k_L und dim(U_L∩X_L)=d_L−min(5,k_L), mit U_L=Γ²(ker n)⊗Fn^[2]. Bei regulären Geraden k_L≤5 hat man m_L=3−ρ für defekte, m_L=3 für nichtdefekte; bei außergewöhnlichen Geraden k_L>5 sind die Dimensionskosten 8−ρ bzw. 8. Jeder Zweierblock auf L ist markiert. Außerdem gilt der volle Blockrang (Familie (26)):

\[
 \operatorname{span}\{\operatorname{pr}_P z_L:L\in\Omega\}=X_P.
\tag{4}
\]

**übernommen (Quelle)** — Auf jedem Block ist die Begleitmatrix C_P=[[0,I],[−N_P,T_P]] diagonalisierbar. Der globale direkte Summenoperator ist es ebenfalls. Das ist eine notwendige Bedingung, nicht allein ein Ersatz für die Ω-Kopplung. Alle folgenden Ränge sind über F; Aussagen nach Körpererweiterung sind zulässig, weil die benutzten Injektivitäten, direkten Summen, Dimensionen und Diagonalisierbarkeit erhalten bleiben.

## 2. Teil 1: ρ=1, t≥2, reguläre Defektgerade

### 2.1 Der 7-dimensionale Quotient und die zwei Nullstellen

**hergeleitet (Prosa)** — Für jede Ω-Stelle wähle i∈{1,2} mit c_i=b_i−a_i b₀≠0 und setze

\[
 v_L=c_i^{-1}(A_i-a_iI)z_L\in V_\infty.
\tag{8}
\]

**hergeleitet (Prosa)** — Nach (C4) ist Bv_L=(0,q_L,−p_L). Daher spannen die Klassen [v_L] ganz V_∞/Fk, denn die gepaarten Ω-Zeilen haben Rang sieben. Eine andere Wahl von i liefert dieselbe Klasse. Dies ist ein exakter Quotient, nicht bloß eine obere Dimensionsschranke.

**hergeleitet (Prosa)** — Schreibe M(x,y)=x²I+xyT+y²N und M_j=M(β_j,1) für j=1,2. Der gemeinsame Kern auf ganz 𝓥 ist

\[
 E_* =\ker M_1\cap\ker M_2
      =\ker(T-\tau I)\cap\ker(N-\eta I).
\tag{9}
\]

**hergeleitet (Prosa)** — Denn M₁−M₂=(β₁−β₂)(T−(β₁+β₂)I) in Charakteristik 2, und β₁−β₂=τ≠0. Einsetzen liefert dann N=ηI auf diesem Kern. E_* ist direkte Summe seiner Blockanteile E_{*,P}. Wegen (3) gilt

\[
 E_*\cap V_\infty=Fk,\qquad
 \operatorname{rk}\big[v\mapsto(M_1v,M_2v)\big]|_{V_\infty}=7.
\tag{10}
\]

**hergeleitet (Prosa)** — Die erste Gleichheit folgt, weil auf E_* die drei Komponenten von B proportionale Kontraktionen sind, also für π₀v=0 sämtlich null. Umgekehrt liegt k in E_*. Insbesondere ist der neue Rangtest exakt:

\[
 \boxed{\operatorname{rk}[(M_1v_L,M_2v_L)]_{L\in\Omega}=7.}
\tag{11}
\]

**hergeleitet (Prosa)** — Hier werden die Paare als Spalten in 𝓥⊕𝓥 aufgefasst. Die Klassenwahl ist belanglos, da M_jk=0. Die Formel nutzt τ≠0 wesentlich. Für ρ=1 steht damit eine lineare, feldunabhängige Rangprüfung des ganzen gemeinsamen Parametersystems zur Verfügung.

### 2.2 Reguläre Defektgeraden als zweifarbig markierte Kanten

**hergeleitet (Prosa)** — Auf einer regulären defekten Geraden L seien P_j(L) die beiden Markierungen, P_j=(β_j a+b)/(β_j+b₀). Der Nenner ist nichtnull, weil diese Markierungen affine Y-Punkte sind. Aus (2), Blocktreue und (8) folgt

\[
 M_jz_L=\lambda(\beta_j a+b)^2\otimes n^{[2]}\in X_{P_j},
 \qquad M_jv_L=\frac{1}{\beta_j+b_0}M_jz_L\ne0.
\tag{12}
\]

**hergeleitet (Prosa)** — Für den zweiten Ausdruck gilt auf X_{P_j} genau (P_{j,i}−a_i)/c_i=1/(β_j+b₀). Beide Komponenten des Spaltenpaars liegen daher jeweils in *einem* markierten Block. Man kann jede reguläre defekte Gerade als eine Kante zwischen einer Kopie der Punkte für Parameter β₁ und einer Kopie für β₂ behandeln. Zwei Kanten mit denselben beiden Endpunkten sind unmöglich, weil zwei verschiedene Punkte eine eindeutige Gerade bestimmen. Auch wenn ein geometrischer Punkt in beiden Kopien vorkommt, handelt es sich in dieser Rechnung um zwei verschiedene Summanden des Paars.

**hergeleitet (Prosa)** — Jede lineare Abhängigkeit zwischen solchen Spalten hat auf ihrem nichtnulligen Träger an jedem aktiven Endpunkt mindestens drei Kanten: Bei einer Kante kann kein Nichtnullvektor verschwinden, bei zwei sind die beiden quadrierten Normalenrichtungen verschieden und daher unabhängig. Der Frobenius-Schritt braucht keine Quadratwurzeln im Körper; zwei quadrierte Vektoren sind proportional nur dann, wenn die ursprünglichen Richtungen proportional sind, wie die quadrierten Zweierminoren zeigen. Der zugehörige einfache bipartite Graph einer Abhängigkeit hat also auf beiden Seiten Mindestgrad drei, folglich mindestens drei Knoten pro Seite und mindestens neun Kanten. Jede Menge von höchstens acht regulären defekten Geraden gibt unabhängige Spalten in (11). Bezeichne ihre Anzahl mit R_d. Da der Gesamtrang sieben ist, folgt

\[
 \boxed{1\le R_d\le7.}
\tag{13}
\]

**hergeleitet (Prosa)** — Dies schließt insbesondere acht oder mehr reguläre defekte Geraden unabhängig von den Kapazitäten aus. Es ist nicht die unzulässige Behauptung, dass die ursprünglichen gepaarten q,p-Zeilen allein aufgrund ihrer Normalenrichtung bei verschiedenen Punkten direkt wären. Die Direktheit wird erst nach der Auswertung M₁,M₂ in (12) und mittels (1) benutzt.

### 2.3 Lokale Spektralrestriktion an den Markierungen

**hergeleitet (Prosa)** — Ist P die β₁-Markierung einer defekten regulären Geraden, so hat auf X_P der Vektor pr_P z_L nichtnulliges M₁-Bild und M₂-Bild null (da die β₂-Markierung auf einem anderen Punkt liegt). Gibt es zwei verschiedene solche Geraden durch P, sind ihre M₁-Bilder wegen der verschiedenen Normalen unabhängig. Dann hat X_P Dimension zwei, ker M₂|X_P Dimension zwei, M₂|X_P=0, M₁|X_P invertierbar. Insbesondere kann P nicht zugleich β₂-Markierung einer anderen regulären defekten Geraden sein. Entsprechendes gilt mit den Farben vertauscht.

**hergeleitet (Prosa)** — An einem Einerblock ist höchstens eine Markierung möglich. An einem Zweierblock sind daher entweder Markierungen nur einer Farbe (höchstens vier), oder genau eine jeder Farbe möglich. Im zweiten Fall haben die beiden M_j Rang eins und verschiedene Kerne. Im ersten Fall mit mindestens zwei Markierungen gleicher Farbe gilt sogar M_other=0 und M_active invertierbar. Bei M_other=0 ist wegen (5) M_active=τ(T−τI) auf dem Block (mit Vorzeichen gemäß Charakteristik 2). Die Diagonalisierbarkeit der Begleitmatrix verlangt zusätzlich, dass T auf dem Block invertierbar ist: Für das Matrixpolynom β²I+β T+N ist die Ableitung T; bei M_other=0 wäre andernfalls die Eigenwurzel nicht semisimpel. Ein genauer allgemeiner Nachweis der Ableitungsbedingung steht in §3.2.

**hergeleitet (Prosa)** — Diese Farbregel ist ein eigener, sehr kleiner Filter für eine Inzidenzsuche. Sie ist nicht bereits in der bloßen Markierungszahl m_L=2 enthalten. Die Abzählung in §4 verwendet nur (13), nicht die gesamte Farbinzidenz, und ist deshalb bewusst eine Relaxation.

### 2.4 Träger K und Blockrang (26)

**hergeleitet (Prosa)** — Für P∈K gilt nach (C21) bei jeder defekten Geraden

\[
 \operatorname{pr}_P z_L=s_L n_L(P)^{-1}k_P,\quad
 \operatorname{pr}_P Tz_L=s_L n_L(P)^{-1}T_Pk_P,\quad
 \operatorname{pr}_P Nz_L=s_L n_L(P)^{-1}N_Pk_P.
\tag{14}
\]

**hergeleitet (Prosa)** — Also liefern die defekten Geraden auf K im z-Slot nur eine Linie. Jeder Zweierblock in K benötigt nach (4) mindestens eine nichtdefekte Gerade durch P, die eine unabhängige z-Projektion liefert. Bei einer regulären nichtdefekten Geraden ist ihre z-Projektion genau auf ihren drei Markierungen nichtnull, und jeder markierte Vektor ist ein gemeinsamer Eigenvektor von T_P,N_P (Interpolation wie §5.1 der Vorarbeit). Die drei Eigenwertpaare einer solchen Geraden sind verschieden, denn die drei Koeffizientenquadriken besitzen unterschiedliche Nullstellenpaare, und ihr Koeffizient bei (1:0) ist nichtnull durch FE. Daher kann jede reguläre nichtdefekte Gerade höchstens eine E_*-Markierung besitzen.

**hergeleitet (Prosa)** — Sei p=|K|, b_K die Anzahl seiner Zweierblöcke, b_s die Anzahl derjenigen, auf denen T_P=τI,N_P=ηI gelten. Jeder K-Einerblock liegt in E_*; jeder der übrigen b_K−b_s Zweierblöcke besitzt E_{*,P}=Fk_P und höchstens eine reguläre nichtdefekte Markierung außerhalb E_*: Zwei verschiedene solche Markierungsrichtungen plus Fk_P wären drei gemeinsame Eigenlinien und würden beide Operatoren skalar machen. Bezeichne R_n die Zahl regulärer nichtdefekter Geraden, E_n die Zahl nichtdefekter Ausnahmegeraden. Da eine solche Ausnahmegerade höchstens zwei Markierungen und zwei Zweierblöcke hat, folgen die notwendigen Zahlenbedingungen

\[
 \begin{gathered}
 d_K=p+b_K,\quad b_K\le3R_n+2E_n,\quad b_s\le R_n+2E_n,\\
 M_K\le R_n+(b_K-b_s)+2E_n,\qquad
 \dim E_*\cap X_K=p+b_s,\quad \dim E_*\le10.
 \end{gathered}
\tag{15}
\]

**hergeleitet (Prosa)** — M_K ist die Gesamtzahl aller Markierungen auf K; auf K liegen keine defekten Geraden. Die letzte Dimensionsschranke benutzt (10) und Rang π₀=9. Die Kapazität d_K+2b_K gilt daneben.

**hergeleitet (Prosa)** — Hier ist noch eine Konsequenz der Präsentation besonders nützlich. Für jede projektive Gerade G ist die Projektion

\[
 \boxed{\operatorname{pr}_{X_G}V_\infty=X_G.}
\tag{16}
\]

**hergeleitet (Prosa)** — Zum Nachweis: Wäre π₀ auf der Summe der Blöcke außerhalb G nicht surjektiv nach F⁹, gäbe es ein nichtnulliges Funktional ξ auf F⁹, das die q-Zeilen dort annihiliert. Der entsprechende Vektor j=Qξ∈J ist nichtnull. Sein Y-Teil ist auf G getragen. Für die Linearform D_G der Geraden gilt D_G(a)j∈S und sein Y-Teil ist null. Wegen U=0 also D_G(a)j=0. Das ist unmöglich: In A₉ ist J=HP₁ mit injektiver formaler linearer Auswertung; eine lineare H-Polynomspalte L für j würde D_G L in den quadratischen Kern F·(X₀²,X₁²,X₂²) bringen. Eine nichtnullige Linearform kann nicht alle drei Koordinatenquadrate teilen; somit D_G L=0 formal, L=0, j=0. Daher ist π₀ auf dem Komplement von X_G surjektiv. Jeder beliebige Vektor in X_G lässt sich durch einen Vektor im Komplement zu π₀=0 ergänzen. Das zeigt (16). Es reicht, eine Gerade durch einen gegebenen Punkt bzw. zwei Punkte zu nehmen; die entsprechende Projektion auf Teilblöcke ist ebenfalls surjektiv.

**hergeleitet (Prosa)** — Insbesondere muss jede nichtdefekte Ausnahmegerade G den Träger K treffen: Wäre K∩G=∅, so wäre die surjektive Projektion in (16) auf den sieben-dimensionalen Quotienten V_∞/Fk faktorisiert, obwohl d_G=8. Diese Inzidenzbedingung ist unabhängig von der Anzahl ihrer Markierungen. Für eine solche Ausnahmegerade ist die Projektion V_∞→X_G sogar ein Isomorphismus.

**hergeleitet (Prosa)** — Für ρ=1 ist der Paaroperator aus (10) auf einem nichtskalaren K-Zweierblock von Rang eins. Die R_d unabhängigen Spalten der regulären defekten Geraden aus (12) haben auf K beide Komponenten null. Deshalb muss für jeden auf einer Geraden liegenden Teil von K die Zahl der dortigen nichtskalaren Zweierblöcke noch zusätzlich in den Rang sieben hineinpassen. (16) gibt insbesondere

\[
 R_d+\begin{cases}
 b_K-b_s,&K\text{ kollinear},\\
 \min(2,b_K-b_s),&K\text{ nichtkollinear}
 \end{cases}\le7.
\tag{17}
\]

**hergeleitet (Prosa)** — Für nichtkollineares K darf man die zwei beliebigen ausgewählten Punkte nehmen, aber nicht pauschal Surjektivität der Projektion auf ganz K unterstellen. Für den kollinearen Fall ist (17) exakt die zusätzliche Ranguntergrenze auf X_K. Damit wird (26) nicht nur lokal, sondern in einer gemeinsamen Rangabrechnung benutzt.

### 2.5 Kollineare Träger und billige defekte Geraden

**hergeleitet (Prosa)** — Liegt K auf L₀, ist π₀ auf der Summe der maximalen Blöcke dieser Geraden von Rang höchstens sechs: In Koordinaten (s,t,0) hat der letzte Faktor modulo Fn₀^[2] die Form (t²,s²) mal einen Skalar, und P⊗(t²,s²) liefert nur die vier binären kubischen Monome. Der Anteil mit letztem Faktor n₀^[2] kostet höchstens zwei weitere Dimensionen. Weil E_*∩V_∞ exakt eine Linie ist, folgt p+b_s≤7. Die Schranke d_K≤8 stammt aus §1.4.

**hergeleitet (Prosa)** — Für p≤4 sind die g_P in k_P=P²⊗g_P sogar sämtlich proportional zu n₀^[2]. Denn modulo dieser Richtung lautet π₀k=0 gerade eine Relation der binären kubischen Auswertungen an p≤4 verschiedenen Punkten; diese sind unabhängig. Somit ist der projizierte Faktor an jedem Punkt null. Bei p=4 wären dann die vier k_P vier unabhängige Linien in E_* (Blockdirektheit), ihre π₀-Bilder hätten Rang zwei, also mindestens zwei Relationen in E_*∩V_∞, im Widerspruch zu (10). Folglich sind kollinear bei ρ=1 nur p∈{3,5,6,7} möglich.

**hergeleitet (Prosa)** — Sei insbesondere p=3 kollinear. Dann gilt (C20) für *jede* defekte Gerade, weil alle drei Komponenten die Richtung n₀^[2] haben. Für eine reguläre defekte Gerade mit k_L≤4 (also d_L≤6) liegt die nichtnullige Projektion von O_L in der gemeinsamen Projektion von X_L; aus der Unabhängigkeit von bis zu fünf quartischen Auswertungen folgt, dass Q=L∩L₀ tatsächlich ein beitragender Blockpunkt sein muss. Er ist ein Einerblock und unmarkiert: Ein Zweierblock würde O_L enthalten (unmöglich), ein markierter Einerblock hätte Projektionsbild null. Außerdem gehört X_Q zu E_*. Denn U_L⊆X_L⊕O_L, und beide Nullstellenauswertungen von U_L sind auf den beiden markierten Blöcken, nicht auf Q, getragen. Die Projektion des U_L-Pfades auf Q ist nichtnull, da andernfalls das Bild von O_L nicht aus den übrigen projizierten Blöcken kompensiert werden könnte (quartische Unabhängigkeit). Somit ist pr_Q z_L≠0: T,N erhalten X_Q und würden sonst alle drei Koeffizienten null machen. Die Gleichungen M_j pr_Q z_L=0 für beide j ergeben X_Q⊆E_*.

**hergeleitet (Prosa)** — Bezeichne solche regulären Geraden mit d_L≤6 als billig, alle übrigen defekten Geraden als teuer. Für ρ=1 kostet jede teure Gerade sieben Dimensionen, auch eine defekte Ausnahmegerade. Drei solche Geraden kosten zusammen mindestens 21−6=15; K disjunkt davon kostet mindestens drei, also mehr als 17. Höchstens zwei defekte Geraden sind teuer. Für p=3 ist jeder billige Defekt mit einem Einerblock Q auf L₀ außerhalb K verknüpft. Die Anzahl solcher Q ist beschränkt durch 8−d_K (Dimension auf L₀), 7−p−b_s (E_* auf L₀) und die Anzahl der Einerblöcke außerhalb K. Jeder Q trifft höchstens vier der zehn Geraden. Somit, mit b_out als Zahl der Zweierblöcke außerhalb K und E_d als Zahl defekter Ausnahmegeraden,

\[
 R_d+E_d\le2+4\min(8-d_K,7-p-b_s,17-d_K-2b_{out})\qquad(p=3, K\text{ kollinear}).
\tag{18}
\]

**hergeleitet (Prosa)** — Die Projektion von O_L modulo Fn^[2] ist in dieser Rechnung notwendig nichtnull, weil der letzte Faktor n₀^[2] ist und L≠L₀. Ich übertrage (18) deshalb nicht unbesehen auf kollineare K mit mindestens fünf Punkten, bei denen der letzte Faktor von O_L am Schnittpunkt auch die Richtung n^[2] annehmen könnte.

### 2.6 Was noch für einen Ausschluss fehlt

**hergeleitet (Prosa)** — (11), (13), (15)–(18) reduzieren die Kapazitäten; §4 enthält die nach diesen notwendigen Bedingungen verbleibenden ganzzahligen Gruppen. Insbesondere t=10 ist unmöglich: Bei R_d≤7 müssten mindestens drei defekte Ausnahmegeraden vorkommen, die allein mindestens 21−4=17 Dimensionen verbrauchen (oder schon 21−6=15, ausreichend zusammen mit K). Für t=9 verbleibt eine enge Gruppe mit zwei defekten Ausnahmegeraden und sieben regulären defekten Geraden. Die Abzählung ist keine Aussage, dass diese Gruppe realisiert werden kann.

**offen** — Für R_d≤7 fehlt die Unverträglichkeit der Spalten aus den regulären **nichtdefekten** und den Ausnahmegeraden mit dem bereits erzeugten Rangraum aus (12). Ein bloßes Minimum von drei Inzidenzen je aktiver Stelle einer möglichen Abhängigkeit reicht nicht: Bei nichtdefekten regulären Geraden können die beiden Nullstellenauswertungen auf mehreren der drei markierten Blöcke liegen. Das bipartite Argument aus §2.2 gilt nur für die regulären defekten Geraden. Ebenso darf bei einer Ausnahmegeraden der quartische Projektionskern nicht als Summe der einzelnen markierten Linien behandelt werden.

**hergeleitet (Prosa)** — Konkretes nächstes Matrixproblem: Wähle die zehn kubisch unabhängigen Normalen, die direkten Blöcke (1), deren Operatoren und k. Für jede reguläre nichtdefekte Gerade interpoliere die drei quadratischen Koeffizienten in ihren drei markierten Quadratrichtungen; (8) multipliziert auf jedem markierten Block mit dem nichtnulligen Faktor (P_i−a_i)/c_i. Für die regulären defekten Geraden verwende die exakten Spaltenpaare (12); für die Ausnahmegeraden die gesamte lokale Gleichung (14) mit X_L und dem quartischen Projektionskern. Verlange, dass die zusammengefügte Matrix in (11) Rang sieben hat, dass die Bildprojektionen auf K die zusätzlichen Ränge (17) besitzen, dass die Begleitmatrizen diagonalisierbar sind, und dass (4) erfüllt ist. Die fehlende Aussage wäre, dass diese gemeinsame Matrix unter der Kubikbedingung entweder Rang mindestens acht hat oder einen Blockrang bzw. Spektraltest verletzt. Die neue Formulierung hat keinen freien Defektvektor pro Gerade: Es ist derselbe k, und die Parameter β₁,β₂ sind global fest. Die Einträge sind daher exakt prüfbar, auch über Körpererweiterungen. Ein Rangwiderspruch für alle verbleibenden Konfigurationen ist hier nicht hergeleitet.

## 3. Teil 2: ρ=2, K nichtkollinear, gemeinsame Nullstelle

### 3.1 Nullstelle ohne singuläre Scherung normieren

**übernommen (Quelle)** — Vorarbeit §4: Ohne gemeinsame Nullstelle sowie bei kollinearem K tritt bereits ein Widerspruch ein. Hier also mindestens eine reguläre defekte Gerade, K nichtkollinear und |K|≥5. Die einzige gemeinsame Nullstelle von (C14) sei (β:1); der Parameter (1:0) ist wegen k≠0 ausgeschlossen. Aus der Nullstelle folgt in Charakteristik 2

\[
 Nk=\beta^2 k+\beta Tk,\qquad k,Tk\text{ unabhängig},\qquad
 K_2(x,y)=(x+\beta y)\big((x+\beta y)k+yTk\big).
\tag{19}
\]

**hergeleitet (Prosa)** — Die Unabhängigkeit ist nötig: Wäre Tk proportional zu k, wäre auch Nk proportional zu k und ρ=1. Die Nullstelle ist einfach als gemeinsame Vektornullstelle, da Tk≠0. Man kann sie ohne Änderung der a-Punkte auf (0:1) legen: Ersetze in allen lokalen Rahmen b durch b+βa und p durch p+βq, belasse a,q. Dies ist ein gemeinsamer invertierbarer innerer Koordinatenwechsel, der das Matrixmultiplikationstensorformat erhält; in Charakteristik 2 ist das Vorzeichen in der rechten Transformation dasselbe. Die drei Koeffizienten aus Familie (18) transformieren zu

\[
 z'=z,\qquad l'=l,\qquad n^{\mathrm{row}\prime}=n^{\mathrm{row}}+\beta l+\beta^2z.
\tag{20}
\]

**hergeleitet (Prosa)** — Damit T'=T, N'=N+βT+β²I. Die Begleitmatrix wird durch den Basiswechsel (v,w)↦(v,w+βv) konjugiert; ihre Eigenwerte werden um β verschoben. B' hat denselben Kern wie B, da die drei Kontraktionen durch eine invertierbare Dreiecksmatrix transformiert werden. Der Vektor k, die Blockzerlegung, K, A_i, die a-Punkte sowie die Defektkoeffizienten s_L bleiben unverändert. Auch die Ω-Normalen bleiben unverändert. Der Übergang bewahrt die FE-Bedingung, denn a bleibt und gleiche b-Daten werden durch dieselbe Addition verändert. Im Folgenden schreibe ich daher ohne Striche

\[
 \boxed{Nk=0,\qquad k,Tk\text{ unabhängig},\qquad
  k,Tk\in V_\infty,\qquad K_2(x,y)=x(xk+yTk).}
\tag{21}
\]

**hergeleitet (Prosa)** — Auf jeder regulären defekten Geraden ist der markierte Punkt P_L nun proportional zu b_L (mit b_{0,L}≠0, weil P_L ein affiner Y-Punkt ist). Das ist der gemeinsame Parameter als *zweite* Spalte, nicht als erste. Anders als bei der direkten Scherung zum ersten Spaltenparameter braucht dabei kein Y-Term aus der skalierten Karte entfernt zu werden.

### 3.2 Semisimplizität am gemeinsamen Parameter und Blockkosten

**hergeleitet (Prosa)** — Für jedes Block-Matrixpolynom M_P(x)=x²I−xT_P+N_P und jede Eigenwurzel α hat die Begleitmatrix den Eigenraum {(v,αv):M_P(α)v=0}. Ein verallgemeinerter Eigenvektor (w,u) mit (C_P−αI)(w,u)=(v,αv) existiert genau dann, wenn M_P(α)w=(T_P−2αI)v: Die erste Zeile liefert u=αw+v, die zweite diese Gleichung. Diagonalisierbarkeit schließt dies für v≠0 im Eigenraum aus. Da Kern und Kokern von M_P(α) gleichdimensioniert sind, ergibt sich in Charakteristik 2 der notwendige Isomorphismus

\[
 T_P:\ker M_P(\alpha)\longrightarrow X_P/\operatorname{im}M_P(\alpha)
 \quad\text{(nach Projektion)}.
\tag{22}
\]

**hergeleitet (Prosa)** — In der Normierung (21) heißt das insbesondere: Auf jedem P∈K gilt N_P k_P=0 und T_P k_P∉im N_P. Das gilt auch bei nichtkommutierenden T_P,N_P. Ein K-Einerblock hat N_P=0 und T_P≠0. Ein K-Zweierblock hat entweder N_P=0 und T_P invertierbar, oder rk N_P=1, ker N_P=Fk_P und T_P k_P∉im N_P. Im zweiten Fall, wenn T_P k_P nicht proportional zu k_P ist, kann eine reguläre nichtdefekte Gerade nur eine gemeinsame Eigenlinie markieren, die nicht Fk_P ist. Zwei verschiedene reguläre nichtdefekte Markierungen würden T_P,N_P simultan in diesen Eigenlinien diagonalisieren und damit ker N_P invariant machen, Widerspruch. Falls alle nichtdefekten Geraden regulär sind, ist auf einem solchen Block wegen (4) genau eine entsprechende Markierung nötig. Ein nichtdefekter Ausnahmeblock darf hier nicht durch das reguläre Interpolationsargument ersetzt werden.

**hergeleitet (Prosa)** — Eine weitere Verschärfung der Trägerkosten: Für K nichtkollinear ist

\[
 \operatorname{rk}\pi_0|_{X_K}\ge4,
 \qquad \boxed{d_K\ge6.}
\tag{23}
\]

**hergeleitet (Prosa)** — Begründung: Wähle drei nichtkollineare Punkte P₁,P₂,P₃ in K. Schreibe q_P=π₀k_P=P⊗g_P, mit g_P≠0. Ihre drei q_P sind unabhängig (P₁,P₂,P₃ als Basis im ersten Faktor). Angenommen, der Rang aller q_P wäre nur drei. Dann ist für jeden weiteren P die reine Tensorform P⊗g_P eine Linearkombination der drei q_{P_i}. Da P_i eine Basis bilden, müssen alle g_{P_i}, deren Koeffizienten in der P-Entwicklung nichtnull sind, zu g_P proportional sein. Alle drei g_{P_i} können nicht proportional sein, denn ein gemeinsamer letzter Faktor müsste die drei unabhängigen P_i^[2] annihilieren. Es kann also höchstens ein Paar unter ihnen proportional sein. Gibt es kein solches Paar, kann kein weiterer Punkt vorkommen. Gibt es genau eines, liegen alle zusätzlichen Punkte auf dessen Verbindungsgerade, und die Komponente des dritten Basisvektors q_{P_j} tritt in keinem weiteren q_P auf. Das widerspricht der Relation Σ_{P∈K}q_P=π₀k=0 mit vollem Träger. Somit haben schon die q_P Rang mindestens vier, folglich auch π₀|X_K. Da das unabhängige Paar k,Tk in dessen Kern liegt, folgt (23).

**hergeleitet (Prosa)** — Speziell d_K=6, p=5 bedeutet vier Einerblöcke und einen Zweierblock. Auf diesem muss T_P k_P nichtproportional zu k_P sein: Sonst lägen k,Tk in der fünfdimensionalen direkten Summe der Linien Fk_P, deren π₀-Kern nach dem obigen Rang-vier-Argument höchstens eindimensional ist. Dies ist ein zusätzlicher exakter Strukturtest, den die bloße Kostenzählung in §4 nicht als weitere Fallverzweigung enthält.

### 3.3 Der exakte Rang-sieben-Test mit Ableitung

**hergeleitet (Prosa)** — Verwende die Repräsentanten v_L aus (8) im normierten Rahmen. Das Verschieben b↦b+βa verändert c_i nicht und lässt v_L unverändert; die gepaarten q,p-Zeilen ändern sich nur durch einen gemeinsamen invertierbaren Spaltenoperator. Somit spannen [v_L] weiter V_∞/Fk. In der Normierung (21) ist die gemeinsame Nullstelle der Wert N, und die Ableitung in der Koordinate x bei x=0 ist T. Betrachte die lineare Abbildung

\[
 \mathcal M:V_\infty\longrightarrow\mathcal V\oplus(\mathcal V/F Tk),
 \qquad v\longmapsto(Nv,Tv+F Tk).
\tag{24}
\]

**hergeleitet (Prosa)** — Ihr Kern ist exakt Fk: Bei Nv=0 und Tv=αTk hat v−αk alle drei B-Kontraktionen null, da es in V_∞ liegt und seine T- und N-Bilder null sind. Also ist v−αk∈Fk. Wegen Tk≠0 und T(v−αk)=0 ist v−αk=0. Umgekehrt liegt k im Kern. Damit folgt der genaue gemeinsame Rangtest

\[
 \boxed{\operatorname{rk}[(Nv_L,Tv_L+F Tk)]_{L\in\Omega}=7.}
\tag{25}
\]

**hergeleitet (Prosa)** — Die Quotientenbildung im zweiten Slot ist wesentlich. Bei ρ=2 wird k durch die Ableitung nicht annihiliert; zwei Repräsentanten derselben Klasse können T-Bilder mit Differenz in F Tk haben. Deshalb ist ein Test mit dem ungequotientierten Paar und Sollrang sieben nicht zulässig. Tatsächlich hat v↦(Nv,Tv) auf V_∞ den Kern null und Rang acht: B(v)=0 würde v∈Fk liefern und Tk≠0. Dies betrifft den ganzen Definitionsraum, nicht notwendig den Rang der zehn gewählten Repräsentanten ohne k.

**hergeleitet (Prosa)** — Für eine reguläre defekte Gerade L gilt in (21) wie in (12)

\[
 Nz_L=\lambda b_L^2\otimes n_L^{[2]}\in X_{P_L},\qquad
 Nv_L=b_{0,L}^{-1}Nz_L\ne0.
\tag{26}
\]

**hergeleitet (Prosa)** — Auf K ist pr_K Nv_L=0, dagegen gilt für die Ableitung nach (14)

\[
 \operatorname{pr}_P Tv_L=
 \frac{s_L(P_i-a_i)}{c_i n_L(P)}T_P k_P\qquad(P\in K),
\tag{27}
\]

**hergeleitet (Prosa)** — wobei i die Wahl aus (8) bezeichnet. Bei Wechsel von i ändert sich das ganze T-Bild höchstens um ein Vielfaches von Tk. Die lokale Nichtinzidenz bleibt im Ableitungsslot also gerade erhalten; sie wird durch die gemeinsame Nullstelle nicht aus dem ganzen System entfernt.

**hergeleitet (Prosa)** — Sei m_P^d die Anzahl der regulären defekten Geraden, die bei P ihre einzige Markierung haben. Dann Σ_P m_P^d=R_d und m_P^d≤4, bei Einerblöcken ≤1. Wegen verschiedener Normalen hat der Rang der Spalten (26) innerhalb X_P den Wert min(d_P,m_P^d). Die Summe dieser Ränge ist der Rang der N-Bilder der regulären defekten Geraden. Ist b_r die Anzahl K-Zweierblöcke mit rk N_P=1, liefert (16) bei zwei beliebig ausgewählten solchen Punkten mindestens min(2,b_r) weitere Dimensionen im auf K projizierten N-Bild von V_∞. Die Spalten (26) liegen außerhalb K. Wegen k∈ker N gilt dim N(V_∞)≤7, daher

\[
 \boxed{\sum_P\min(d_P,m_P^d)+\min(2,b_r)\le7.}
\tag{28}
\]

**hergeleitet (Prosa)** — Wenn zwei verschiedene reguläre Defektgeraden dieselbe Markierung haben, muss N_P sogar invertierbar sein (Rang der beiden unabhängigen Markierungsrichtungen ist zwei). Bei einem Einerblock mit einer solchen Markierung ist N_P≠0. Keiner dieser Blöcke liefert also einen Eigenvektor zum gemeinsamen Parameter. (28) ist bereits ein konkreter, über jedem Körper gültiger Rangfilter; er ist schwächer als (25), weil er die gemeinsame Ableitung und die Rangkopplung zu den nichtdefekten Geraden weglässt.

**hergeleitet (Prosa)** — Auf K fordert (4) wie in Teil 1, dass jeder Zweierblock mindestens eine nichtdefekte Gerade mit einer vom k_P unabhängigen z-Projektion besitzt. Damit b_K≤3R_n+2E_n. Anders als bei ρ=1 sind die k_P nicht notwendig gemeinsame Eigenvektoren von T und N; daher darf man die gemeinsame Eigenwertpaar-Abrechnung (15) für M_K nicht übernehmen. Im Programm benutze ich für ρ=2 nur die Kapazität d_K+2b_K und M_K≤3R_n+2E_n.

### 3.4 Kontrolle der simultanen Scherung zum gemeinsamen Parameter

**hergeleitet (Prosa)** — Um den in §6 der Vorarbeit vorgeschlagenen Hebel genau zu prüfen, verwende ich hier zunächst die ursprüngliche Nullstelle (β:1), nicht die verschobene Normierung (21). Für einen formalen Parameter w sei a' = a+w b, b'=b, q'=q−wp, p'=p. In Charakteristik zwei sind die neuen Koeffizienten des homogenen Pfades

\[
 z'=M(1,w)z,\qquad l'=l,\qquad n^{\mathrm{row}\prime}=n^{\mathrm{row}},
 \quad M(1,w)=I+wT+w^2N.
\tag{29}
\]

**hergeleitet (Prosa)** — Diese Rechnung erfolgt zunächst vor der stellenweisen skalierenden Normierung. Über F(w) ist M(1,w) invertierbar (Wert bei w=0 ist I). Daher lautet die neue Blockoperator-Darstellung, mit denselben direkten Blockräumen,

\[
 T'=T M(1,w)^{-1},\quad N'=N M(1,w)^{-1}.
\tag{30}
\]

**hergeleitet (Prosa)** — Bei generischem w kann man die erste Spalte skalieren, weil ihre nullte Komponente nicht identisch null ist. Die stellenweise Normierung multipliziert die drei Pfadkoeffizienten derselben Stelle mit demselben Nichtnullskalar und ändert deshalb (30) nicht. Die Y-Punkte bleiben die Punkte P ihrer Rang-eins-Geraden; die Ω-Pfade werden durch den gemeinsamen inneren Basiswechsel umparametrisiert. Es wird keine Vertauschbarkeit von T und N gebraucht, die Reihenfolge in (30) ist die richtige.

**hergeleitet (Prosa)** — Mit B'=(π₀,π₀T',π₀N') gilt über dem generischen Körper

\[
 B'(M(1,w)v)=(\pi_0M(1,w)v,\pi_0Tv,\pi_0Nv),\qquad D'=M(1,w)D.
\tag{31}
\]

**hergeleitet (Prosa)** — Der generische Rangverlust bleibt also eine Linie, nicht automatisch null. Insbesondere ergibt (19)

\[
 M(1,w)k=(1+w\beta)\big((1+w\beta)k+wTk\big).
\tag{32}
\]

**hergeleitet (Prosa)** — Falls β≠0, ist der gemeinsame Parameter als erste Spalte die Spezialisierung w=β^{-1}; dort wird M(1,w)k=0. Entfernt man vor der Spezialisierung den gemeinsamen Linearfaktor, bleibt aber der Nichtnullvektor β^{-1}Tk übrig. Das ist eine rein algebraische Spezialisierung eines polynomialen Repräsentanten; man darf daraus nicht B' am speziellen Parameter mittels (30) definieren, denn M ist dort singulär. Bei β=0 kann man den Parameter zunächst durch eine Translation der zweiten Spalte zu einem nichtnulligen β verschieben oder den homogenen Ausdruck M(x,y) verwenden. Der Sachverhalt ist derselbe.

**hergeleitet (Prosa)** — Für jeden P∈K enthält ker M_P(β,1) mindestens Fk_P. Nach (22) gibt es dort mindestens einen Begleitmatrix-Eigenvektor zum Eigenwert β. In der rekonstruierten Y-Eigenbasis ist damit mindestens ein Y-Summand je K-Block vorhanden, dessen innere Zeilenrichtung (1,β) bei w=β^{-1} die erste α-Spalte zum Nullvektor macht. Das ist unabhängig davon, welche Eigenbasis innerhalb des Eigenraums gewählt wird; mindestens seine Dimension viele Y-Summanden besitzen diesen Eigenwert. Somit verletzt die spezialisierte Zerlegung die Voraussetzung a₀=1 auf allen Summanden. Auf einer regulären defekten Ω-Geraden trifft die erste Spalte zwar gleichzeitig die markierte Y-Richtung, aber dies geschieht in genau diesem singulären Rahmen. Die FE-Aussage der *generischen* skalierten Zerlegung verbietet diese spezialisierte Kollision nicht. Ein outer GL₃-Wechsel kann eine vollständig verschwindende erste α-Spalte nicht wieder nichtnull machen.

**offen** — Die Scherung liefert also keinen unmittelbaren Ausschluss. Der konkrete Verlust ist der singuläre Operator M und die fehlende generische SC-Voraussetzung auf den betreffenden Y-Summanden. Ein Argument, das diese Terme gesondert behandelt und trotzdem eine neue vollrangige Projektion auf 𝓥 erzwingt, wäre nötig. Die Verschiebung (20) ist für den ersten prüfbaren Schritt vorzuziehen: Sie gibt eine gemeinsame Wurzel, ohne eine singuläre inverse Matrix einzuführen, und führt direkt zu (25) und (28).

### 3.5 Das verbleibende Matrixproblem

**hergeleitet (Prosa)** — Für ρ=2 bleibt nach (23),(28) und §4 insbesondere noch der Fall ohne Ausnahmegeraden übrig. Die Rangbedingung an der gemeinsamen Nullstelle allein kann bei mehreren Markierungen auf einem Zweierblock weniger Rang als Markierungszahl liefern. Anders als bei ρ=1 gibt es nur eine markierte Nullstelle pro regulärer defekter Gerade, also keine zweite Endpunktfarbe für das bipartite Argument. Die zweite Information ist (27), die aber *modulo F Tk* gerechnet werden muss. Diese Zusatzinformation ist nicht durch eine zweite frei markierbare Gerade ersetzbar.

**offen** — Der genaue fehlende Schritt ist die Unverträglichkeit der gekoppelten Matrix (25) mit (14), den zehn Kubikauswertungen und der Blocksemisimplizität (22). Ein Rechner kann in der Normierung Nk=0 die Matrizen der Blöcke in der Größe eins oder zwei ansetzen, k mit vollem K-Träger wählen, π₀k=π₀Tk=0 und rk[k,Tk]=2 prüfen, und für jede defekte Gerade den einen markierten Punkt P_L=b_L/b_{0,L} festlegen. Danach sind die N-Spalten (26) explizit, die T-Spalten auf K durch (27) gekoppelt, und außerhalb K müssen die ganzen lokalen Pfade (2),(14) erfüllt werden. Der gemeinsame Rang sieben von (25) ist erforderlich, ebenso (4), dim ker B=1 und der volle Θ-/Kubikrang zehn. Derivate auf K sind nicht unabhängig je Gerade. Die hier verwendeten skalaren Kapazitäts- und Ranguntergrenzen ergeben keinen allgemeinen Widerspruch; ein solcher für die verbleibende Matrixkonfiguration wird nicht behauptet.

## 5. Bilanztabelle

| Gegenstand | Befund | Marke |
|---|---|---|
| Teil 0.1: gemeinsame Parameter ρ=1 | (1:0) nie Nullstelle; τ=β₁+β₂≠0 | hergeleitet (Prosa) |
| Teil 0.2: Q kein Y-Blockpunkt | Nur bei ρ=2; (C19) und seine Anwendungen korrekt eingeschränkt | hergeleitet (Prosa) |
| Teil 0.3: vier Trägerpunkte | Beide Unterfälle explizit; »mindestens vier« | hergeleitet (Prosa) |
| Teil 0.4: vier kollineare Zweierblöcke | Exakter Rang 7 über jedem Körper der Charakteristik 2, daher nicht direkt | hergeleitet (Prosa) |
| Teil 0.5: drei vierfach markierte kollineare Punkte | Nichtnullige reduzible Kubik verschwindet an allen zehn Normalen | hergeleitet (Prosa) |
| Teil 1: ρ=1, Mehrfachdefekt | Zwei gemeinsame Parameter, exakter Rangtest (11), höchstens sieben reguläre Defektgeraden, Farbregel, zusätzliche K-Kosten | hergeleitet (Prosa) |
| Teil 1: t=10 | Unvereinbar mit Rang- und Ausnahmekosten | hergeleitet (Prosa) |
| Teil 1: vollständiger Ausschluss | 2.880 aggregierte Tupel nach Relaxation; gekoppelte Matrix (11) bleibt zu entscheiden | offen |
| Teil 2: ρ=2, K nichtkollinear | d_K≥6; gemeinsame Wurzel ohne singuläre Scherung auf (0:1); Semisimplizitätstest (22) | hergeleitet (Prosa) |
| Teil 2: gemeinsame Nullstelle und Ableitung | Exakter Rang sieben modulo F Tk, (25); zusätzliche Markierungsrangschranke (28) | hergeleitet (Prosa) |
| Teil 2: simultane Scherung | Generisch exakt (29)–(32); an der Wurzel singulär, SC nicht mehr verfügbar | hergeleitet (Prosa) |
| Teil 2: vollständiger Ausschluss | 11.356 aggregierte Tupel nach Relaxation; gemeinsame Ableitungskopplung bleibt zu entscheiden | offen |
| ρ=3 | Nicht Gegenstand dieses Auftrags | offen |
| Gesamtziel u_Ω≤6 | Noch nicht erreicht; unabhängige Gegenlesung der neuen Argumente ausstehend | offen |

---

# Quelle D — openrouter/astra-a9-rho3.md (ohne Programmcode)

# Der nichtkollineare Träger bei $\rho=3$ in $A_9$

**hergeleitet (Prosa)** — Der mittlere Pfadkoeffizient liefert eine ternäre Vektorquartik $\Phi$, die nur von der direkten Y-Zerlegung abhängt. Für den verlangten Zweig muss ihr Koeffizientenrang höchstens sechs sein. Das schließt über $\mathrm{GF}(8)$ sämtliche Systeme mit neun Y-Punkten aus. Über $\mathrm{GF}(16)$ gibt es dagegen ein direktes Blocksystem vom Quartikrang fünf mit neun vollständig inzidenten Geraden und einer leeren Defektgeraden auf der Ebene der gekoppelten Pfadbilder. Dort scheitert die Fortsetzung an den Operatoren. Für den allgemeinen Fall bleibt eine simultane Interpolation binärer Quadriken an den Blöcken offen.

## Eingänge und Träger

**übernommen (Quelle)** — Voraussetzungen sind der bewegte SC/FE-Rahmen und das Profil aus §0 von [A-Familie](../chatgpt-a-familie-9-11.md). Ich benutze dort §1.3, §§2–3, ferner [(A), (B) und den Inzidenzausschluss](astra-a-familie.md), [(C7)–(C14), (C21)](../chatgpt-a9-uomega7-defektgerade.md) und [§2 der Gegenlesung](../gegenlesung-b10-a9-claude.md). Es geht ausschließlich um $u_\Omega=7,\ D=Fk,\ \rho=3$ mit nichtkollinearem $K$. Die Normalen der zehn Rohgeraden sind auf ternären Kubiken unisolvent, d. h. die zehn Auswertungen sind unabhängig. In (15) sind die zehn Spalten bis auf die von null verschiedenen Zeilengewichte genau die Monome $n_i n_j^2$ und $n_0n_1n_2$.

**hergeleitet (Prosa)** — Schreibe $P^2=P\otimes P$, $P^{[2]}=(P_i^2)_i$. Es gilt $\mathcal V=\bigoplus_P X_P$ von Dimension 17 mit $X_P\subset P^2\otimes(P^{[2]})^\perp$. Die Koeffizienten des Pfades auf $L=\mathbb P\ker n$ spannen $U_L=\Gamma^2(\ker n)\otimes Fn^{[2]}$. In einem Rohrahmen $a,b$ ist der Pfad $\lambda(xa+yb)^2\otimes n^{[2]}$. Mit $A_n=\sum n(P)\operatorname{pr}_P$ und $P_0=1$ gilt $\pi_0 A_n=\pi_n$. Die Blockinvarianz von $T,N$ und $A_nz=s_\omega k$ geben für die drei Koeffizienten die Bilder $s_\omega(k,Tk,Nk)$. Auf jeder Defektgeraden ($s_\omega\ne0$) ist $J_L=A_n|_{U_L}$ also injektiv. Ihr Kern ist $U_L\cap\bigoplus_{P\in L}X_P$. Damit ist jede Markierung dort unmöglich. Die Blockgleichung $n(P)z_{\omega,P}=s_\omega k_P$ gibt $K\cap L=\varnothing$. Auf allen nichtdefekten Rohgeraden ist $J_L=0$. Mindestens eine Gerade ist defekt nach dem Inzidenzausschluss. Diese Schlüsse benutzen keine Aussage aus (C18) über einen Schnittpunkt.

**hergeleitet (Prosa)** — Zur Kontrolle der benutzten Inzidenzgrenze: Bei $J_L=0$ auf allen zehn Geraden liefert die quartische Projektion auf jeder regulären Geraden drei Markierungen, auf jeder Ausnahmegeraden acht Blockdimensionen (Bildrang fünf, Kernrang drei). Drei Ausnahmen kosten mindestens $24-6>17$. Bei zwei Ausnahmen bleiben außerhalb höchstens drei Dimensionen für mindestens acht Markierungen, bei einer höchstens neun für mindestens 18. Die jeweiligen Kapazitäten sind fünf und 17, da ein Einerblock höchstens eine, ein Zweierblock höchstens vier Markierungen trägt (fünf konkurrente Geraden verletzen den Kubikrang). Ohne Ausnahme sind 30 Markierungen nötig. Mit $b\le8$ Zweierblöcken und $f$ vierfach markierten Punkten sind höchstens $17+b+f$ verfügbar. Zwei vierfach markierte Punkte müssen eine Rohgerade teilen, sonst decken ihre Büschel und ein drittes für die beiden Restgeraden alle zehn ab, im Dualraum eine verschwindende Kubik. Drei solche Punkte auf derselben Rohgeraden sind aus demselben Grund unmöglich. Daher $f\le5$. Bei $f=5$ sind alle zehn Geraden die Paarverbindungen der fünf Punkte; jeder weitere Punkt sieht höchstens zwei disjunkte Paare. Die Kapazität ist dann höchstens $20+7$, sonst höchstens 29. Der folgende Defekttest nutzt zusätzlich die Tensoren selbst.

**hergeleitet (Prosa)** — Es gilt sogar $\lvert K\rvert\ge6$. Alle drei unabhängigen Vektoren $k,Tk,Nk$ liegen in $X_K\cap\ker\pi_0$, weil $k\in\ker(\pi_0,\pi_0T,\pi_0N)$. Schreibe ihre Blockkomponenten als $P^2\otimes g_P$. Die Kontraktion ist die Abbildung
$$
  (g_P)_P\longmapsto\sum_{P\in K}P\otimes g_P,\qquad
  g_P\in(P^{[2]})^\perp .
$$
$K$ enthält einen projektiven Rahmen. Tatsächlich kann kein Punkt allein außerhalb einer Geraden mit allen übrigen liegen, denn die Kontraktion der Gleichung für $k$ mit der Geradennormalen würde seine Komponente töten. Ein nichtkollineares Dreieck allein ist aus demselben Grund unmöglich. Sind drei Punkte kollinear, wähle zwei äußere Punkte und auf der Geraden zwei Punkte verschieden von ihrem Verbindungsschnitt. Sonst genügen beliebige vier Punkte. Auf den **vollen** Fasern eines Rahmens hat die Abbildung Rang acht. Ein annihilierendes Matrixfunktional $B$ muss $BP\in FP^{[2]}$ an allen vier Punkten erfüllen. In Rahmenkoordinaten $e_0,e_1,e_2,(1,1,1)$ ist $B$ zunächst diagonal, dann skalar. Bei höchstens fünf Trägerpunkten hätte deshalb selbst der Kern auf den vollen Fasern Dimension höchstens $2\lvert K\rvert-8\le2$.

**hergeleitet (Prosa)** — Für eine **leere** Defektgerade ($d_L=0$) folgt $\lvert K\rvert\ge8$. Dann liegt $U_L$ nach der Blockgleichung ganz in $X_K$. Eine Quadrik $f$, die auf $K$ verschwindet, annihiliert durch Paarung mit den ersten beiden Faktoren auch $U_L$. Ihre Einschränkung auf $L$ ist also als binäre Form null. Damit wäre $f=n h$ mit $h$ linear, und $h$ müsste auf dem nichtkollinearen $K$ außerhalb von $L$ verschwinden. Folglich hat die Matrix der Spalten $P^2$ für $P\in K$ Rang sechs. Projiziere nun die Darstellung jedes $u\in U_L$ blockweise im letzten Faktor modulo $Fn^{[2]}$. Auf jeder beteiligten Faser ist diese Projektion injektiv, da $n(P)^2\ne0$. Die projizierten Komponententupel der drei Basisvektoren von $U_L$ bleiben unabhängig, ihre Tensorsummen sind null. Sie liegen also im Kern der Spaltenmatrix $(P^2)_P$ tensoriell mit dem zweidimensionalen Quotienten. Das gibt $3\le2(\lvert K\rvert-6)$.

## Ein Quartiktest ohne Rohrahmen

**hergeleitet (Prosa)** — Bezeichne mit $E_0,E_1,E_2$ die gemischten Tensoren $e_j\otimes e_k+e_k\otimes e_j$ zum jeweiligen komplementären Indexpaar. Setze in festen Koordinaten
$$
  m(n)=\Big(\sum_i n_i E_i\Big)\otimes n^{[2]},\qquad
  \Phi(n)=A_n m(n),\qquad
  R_\Phi=\dim\langle\text{die 15 Koeffizientenvektoren von }\Phi\rangle .
$$
Für $n=a\times b$ ist $m(n)=(a\otimes b+b\otimes a)\otimes n^{[2]}$. Bei anderer Normierung ändert sich die Richtung nicht. Das ist der Nucleus des Veronesekegelschnitts in $\mathbb P U_L$, also die gemeinsame Richtung seiner Tangenten in Charakteristik zwei. Für die Rechnung genügt die explizite Formel. $\Phi$ ist homogen vom Grad vier und $\pi_0\Phi(n)=\pi_n m(n)=0$. Auf einer nichtdefekten Rohgeraden ist ihr Wert null. Auf einer defekten ist er ein von null verschiedenes Vielfaches von $Tk$. Gerade hier zählt, dass **derselbe** Vektor $Tk$ auf allen Blöcken und für alle Normalen auftritt.

**hergeleitet (Prosa)** — Die zehn Quartikauswertungen haben Rang zehn. Zu jeder Stelle wähle ihre kubische Lagrangeform und multipliziere sie mit einer dort nichtverschwindenden Linearform. Das liefert zehn unabhängige Auswertungsbilder auch über endlichen Körpern. Der Raum verschwindender Quartiken hat folglich Dimension $15-10=5$. Die skalaren Koordinatenquartiken von $\Phi$ spannen einen Raum der Dimension $R_\Phi$, dessen Auswertung nach dem vorigen Absatz Rang eins hat. Damit
$$
                         R_\Phi\le 5+1=6. \tag{I}
$$
Das ist eine Schranke vor der Wahl von $K$, $a_\omega,b_\omega$, $T_P,N_P$ oder den $\beta_t$. Sie ist auch bei nur einer Defektgeraden erforderlich.

**hergeleitet (Prosa)** — Projektive Punktvertreter sind im Test zulässig. Ein Ersatz $P\mapsto c_P P$ multipliziert $\Phi$ mit dem festen invertierbaren Blockoperator $\bigoplus_P c_P I$. Ein Koordinatenwechsel $C$ wirkt auf den ersten beiden Faktoren mit $C$ und auf dem letzten mit $(C^{[2]})^{-T}$; die Darstellung des gemischten Tensors durch das Kreuzprodukt ändert sich zusätzlich um einen gemeinsamen Determinantenfaktor. Die Variablen der Quartik erfahren einen invertierbaren linearen Wechsel. Alle diese Operationen erhalten $R_\Phi$.

## Was von den Operatoren übrig bleibt

**hergeleitet (Prosa)** — Für festes $X_\bullet$ und feste Normalen lässt sich der **ganze Vergleich der defekten Pfade** ohne lokale Operatorunbekannte vornehmen. Berechne $J_L$ sowie den algebraischen Kegelschnitt
$$
  C_L=\{[\,J_L(v^2\otimes n^{[2]})\,]:[v]\in L\}
     \ \subset\mathbb P(\operatorname{im}J_L)
$$
bei Rang drei. Verglichen werden die Ebenen und ihre quadratischen Gleichungen. (C21) verlangt für alle Defektgeraden dieselbe Ebene und denselben Kegelschnitt. Umgekehrt reicht diese Gleichheit für die gemeinsame Parametrisierung ihrer **Bilder**. Jeder $J_L$ identifiziert die eingebettete Veronese mit dem gemeinsamen glatten, gespaltenen Kegelschnitt. Zwei solche Parametrisierungen unterscheiden sich durch einen projektiven Automorphismus von $\mathbb P^1$, also ein Element von $\mathrm{PGL}_2(F)$. Nach diesem Rahmenwechsel sind die drei Vektorkoeffizienten auf jeder Geraden bis auf *einen* gemeinsamen Skalar dieselben. Denn zwei Basen quadratischer Formen mit derselben projektiven Parametrisierung unterscheiden sich nur durch einen Gesamtfaktor. Rückprojektion auf $P\in K$ teilt alle drei Koeffizienten durch dasselbe $n(P)$. Bei nur einer Defektgeraden ist der Vergleich zwischen Geraden leer. Die Fortsetzung auf die übrigen Pfade ist in beiden Fällen eine eigene Bedingung.

**hergeleitet (Prosa)** — Ein lokaler Test dafür ist oft sofort entscheidend. Hat $\operatorname{pr}_P U_L$ Dimension eins, muss die Linie unter $T_P,N_P$ invariant sein. Wäre der führende Pfadkoeffizient dort null, müssten nach (24) auch beide anderen null sein. Drei verschiedene solche Bildlinien in einem Zweierblock erzwingen daher, dass beide Operatoren dort skalar sind. Dann muss $\dim\operatorname{pr}_P U_M\le1$ für **jede** weitere Rohgerade $M$ gelten. Auf einer regulären nichtdefekten Geraden sind diese Bildlinien an den drei Markierungen tatsächlich die Markierungsrichtungen. Modulo $Fn^{[2]}$ entstehen die fünf Quartikmonome auf $L$; an höchstens fünf beitragenden Punkten sind ihre Auswertungen unabhängig. Der Projektionskern ist damit die direkte Summe der markierten Linien. Er enthält das dreidimensionale $U_L$ und liegt in $U_L$, hat also genau drei Summanden. Auf drei verschiedenen Markierungspunkten bilden die Quadrate eine Basis von $\Gamma^2(\ker n)$.

**offen** — Die verbleibende Teilfrage lässt sich als **ein simultanes Interpolationsproblem** stellen. Wähle für den gemeinsamen Defektkegelschnitt eine Parametrisierung, auf jeder nichtdefekten Geraden eine Projektivität von der Parametergeraden auf $L$. Schreibe $w_L(x,y)=(xa_L+yb_L)^2\otimes n_L^{[2]}$ für die so festgelegten Pfade, bis auf geradenweise von null verschiedene Faktoren. Für einen Block bilde
$$
  S_P=\operatorname{span}_{L}\{\operatorname{pr}_P w_L(x,y)\}
               \subset X_P\otimes F[x,y]_2,\qquad e_\xi=\operatorname{ev}_\xi|_{S_P}.
$$
Existiert eine einzige zulässige Rahmenwahl, bei der auf **jedem** Block
$$
 e_{(1,0)}: S_P\xrightarrow{\sim}X_P,\qquad
 \sum_{\beta\in F}\dim\ker e_{(\beta,1)}=2\dim X_P               \tag{II}
$$
gilt? Der führende Punkt muss die FE-Bedingungen erfüllen, die zu (10) gehörenden gepaarten Zeilen $(a_L\otimes n_L^{[2]},b_L\otimes n_L^{[2]})$ müssen gemeinsam Rang sieben haben. Auf den Defektgeraden bleibt nur **eine gemeinsame** Parameterwahl. Bei $P\in K$ genügt zur Bildung von $S_P$ deshalb eine einzige Defektspalte. Vor Anwendung von (II) müssen die ausgewählten zehn Normalen den Kubiktest bestehen, nichtdefekte Geraden $J_L=0$ und die übrigen den obigen Rang- und Kegelschnitttest erfüllen. Der Träger des gemeinsamen führenden Bildes muss nichtkollinear sein.

**hergeleitet (Prosa)** — (II) ist für den Operator- und Eigenbasisteil notwendig **und** hinreichend. Die Surjektivität der führenden Auswertung ist (26). Sie folgt aus (9), da ein fehlendes Funktional auf $X_P$, auf die anderen Blöcke mit null fortgesetzt, einen von null verschiedenen Vektor in $K'$ mit Träger in einer einzigen Y-Faser ergäbe. (9) benutzt in $A_9$ die rationale Unabhängigkeit der einzigen, nichtverschwindenden Relationsspalte $\mathscr R$: Für einen auf der Faser getragenen Repräsentanten $Q$ liefern zwei unabhängige Linearformen durch $P$ Gleichungen $D_iQ=\mathscr R A_i$ mit linearen $A_i$. Kreuzmultiplikation und Teilerfremdheit ergeben $A_i=cD_i$, also die Nullklasse $Q=c\mathscr R$. Bei (24) ist jedes Element von $S_P$ durch seinen führenden Koeffizienten bestimmt. Umgekehrt liefert die inverse führende Auswertung zu $v$ das eindeutige Polynom $x^2v+xy T_Pv+y^2N_Pv$; so erhält man beide linearen Operatoren auf ganz $X_P$. Der Eigenraum der Begleitmatrix zu $\beta$ besteht aus $(v,\beta v)$ mit $(\beta^2I+\beta T_P+N_P)v=0$. Seine Dimension ist genau der Summand in (II). Eigenräume verschiedener Eigenwerte sind direkt, ihre Dimensionssumme prüft die volle Eigenbasis über dem gewählten Körper. Damit ist präzise angegeben, welche Kompatibilität zum Ausschluss noch fehlt. Eine leere Gerade allein verletzt sie nicht aus Dimensionsgründen.

## Exakte Rechnungen

**hergeleitet (Prosa)** — Über $\mathrm{GF}(4)$ reicht für den vollständig rationalen FE-Rahmen schon die affine Punktzahl. Es gibt mindestens $\lceil17/2\rceil=9$ Y-Punkte und zehn verschiedene $\Omega$-Punkte. Eine gemeinsame Y-/$\Omega$-Faser ist verboten, und zwei $\Omega$-Stellen mit gleichem $a$ hätten nach FE dasselbe normierte $\alpha$, also dieselbe Rohgerade. Die affine Ebene besitzt nur 16 Punkte. Diese Überlegung betrifft rationale Daten im gewählten Rahmen.

### Alle minimalen Y-Punktmengen über GF(8)

**hergeleitet (Prosa)** — Bei neun Y-Punkten müssen acht Blöcke zweidimensional und einer eindimensional sein. Keine vier der acht vollen Blöcke dürfen kollinear sein. Auf einer solchen Geraden mit Normaler $n$ enthielten sie vier Vektoren $P^2\otimes n^{[2]}$ im dreidimensionalen $U_L$, entgegen der direkten Summe. Die acht Punkte enthalten daher einen projektiven Rahmen. Das Programm fixiert diesen als die drei Koordinatenpunkte und $(1,1,1)$ und ergänzt ihn in allen möglichen Weisen. Zur Bahnreduktion normiert es **jeden geordneten Rahmen** einer gefundenen Menge auf diesen Standardrahmen. Die drei Kreuzprodukte berechnen die Koordinaten bezüglich der ersten drei Eckpunkte, die Division durch die Koordinaten des vierten schickt ihn auf $(1,1,1)$. Damit wird genau die Äquivalenz unter projektiven linearen Koordinatenwechseln benutzt. Eine separate Zählung aller verankerten Mengen kontrolliert die Abdeckung.

**hergeleitet (Prosa)** — An jedem übrigen Punkt werden alle neun Geraden seiner zweidimensionalen letzten Faktorfaser als Einerblock versucht. Für jede direkte Ergänzung berechnet das Programm die Blockkoordinaten von $m(n)$ durch Gauß-Elimination und multipliziert mit $n(P)$. Fünfzehn unabhängig auf Quartiken auswertende Normalen genügen zur Bestimmung des formalen Koeffizientenrangs. Das Programm konstruiert sie selbst. Gezählt sind Ergänzungen je Vertreter der Achtpunktmengen, ohne weiteren Quotienten nach dessen Stabilisator.

**hergeleitet (Prosa)** — Rohausgabe des folgenden C++17-Programms ($\mathrm{GF}(8)=\mathbf F_2[t]/(t^3+t+1)$, Aufruf `g++ -std=c++17 -O3 probe.cpp -o probe && ./probe`).

```text
anchored 545550 orbits 507 independent 501 bases 243600
quartic-rank 7 776
quartic-rank 8 242824
```

**hergeleitet (Prosa)** — Sämtliche direkten Ergänzungen verletzen (I). Sogar nach Körpererweiterung kann eine dieser Y-Zerlegungen keine zehn passenden Rohgeraden tragen, da sich ihr formaler Quartikrang bei Erweiterung erhält.

[Programmcode im Repo, hier weggelassen]

### Eine Grenze des Quartiktests und die Fortsetzung auf Y

**hergeleitet (Prosa)** — Ein feldunabhängiger Versuch, $R_\Phi\ge7$ aus der direkten Zerlegung abzuleiten, scheitert. Für eine Gegenrechnung verwende ich die neun projektiven Punkte $H=\{P\in\mathbb P^2(\mathrm{GF}(4)):\sum P_i^3=0\}$ im Körper $\mathrm{GF}(16)$. Bei $P=(0,1,1)$ nehme ich den Einerblock mit letztem Faktor $(1,0,0)$, sonst die vollen Blöcke. Der größere Körper erlaubt eine affine Karte außerhalb aller neun Punkte. Die Rechnung umfasst alle 273 Normalen und benutzt für jede $J_L$ drei explizite Spalten.

**hergeleitet (Prosa)** — Die neun Geraden mit $J_L=0$ haben unabhängige Kubikauswertungen. Von den 144 Geraden ohne Blockpunkt ergänzen 132 den Kubikrang auf zehn. Für $n=(1,0,2)$ und $a=(1,0,9)$ hat $J_L(a^2\otimes n^{[2]})$ vollen, nichtkollinearen Träger; $J_L$ hat Rang drei. Die neun Nullgeraden sichern bereits (26): Jede hat genau drei Markierungen, und an jedem Zweierblock gibt es mindestens drei verschiedene Markierungsrichtungen. Wählt man den führenden Punkt auf jeder Nullgeraden außerhalb der Markierungen, hat sein Quadrat an allen drei Markierungen von null verschiedene Interpolationskoeffizienten (ihre Nullstellen sind genau die beiden jeweils anderen Markierungen). Eine gemeinsame affine Karte lässt sich auch außerhalb von $a$ wählen. Darin können die neun führenden Punkte nacheinander verschieden von $a$, den Y-Punkten und ihren Vorgängern gewählt werden, da jede Gerade 17 projektive Punkte hat. Hier kann man also eine leere Gerade als einzigen Defekt an alle neun inzidenten Geraden anfügen, wenn man zunächst nur die gemeinsamen Pfadbilder, den Kubikrang und (26) verlangt.

**hergeleitet (Prosa)** — Für dieses feste Y-System scheitert sogar jede Wahl der zehn Geraden über $\mathrm{GF}(16)$ im betrachteten Zweig. Eine Defektgerade muss alle Zweierblöcke meiden. Unter diesen Normalen kommen 157 dreidimensionale Bilder von $J_L$ vor, jedes nur einmal. Wegen des notwendigen gemeinsamen Bildes kann es daher höchstens eine Defektgerade geben. Die neun Nullgeraden sind dann alle erzwungen und machen alle Zweierblockoperatoren skalar. Die Rechnung verwirft nach Kubikrang und dem lokalen Bildrangtest sämtliche verbleibenden Kandidaten. Beim angegebenen leeren $L$ sieht man unmittelbar warum: Seine Projektion hat auf **jedem** Zweierblock Rang zwei. Der Quartikrang des Systems beträgt fünf. Das Beispiel trennt somit die geometrische Kopplung von der simultanen Interpolation (II); es beansprucht keinen realisierten Wert von $u_\Omega$.

**hergeleitet (Prosa)** — Code und Rohausgabe verwenden die Polynombasis modulo $t^4+t+1$; die Zahlen in $n,a$ sind Bitmuster. Der Unterkörper wird durch $x^4=x$ bestimmt. Für die Gleichheit der Bildräume dient ihre reduzierte Zeilenstufenform. Die gemischte Spalte aus einer beliebigen Basis von $\ker n$ unterscheidet sich von $m(n)$ nur um einen von null verschiedenen Faktor; ihr Auswertungsrang ist derselbe. Die Rohgeraden sind hier vollständig aufgezählt, die Y-Zerlegung ist fest.

```text
simple (0, 1, 1) direction (1, 0, 0) zero 9 cubic 9
empty 144 with ten 132
quartic rank 5 marks [1, 3, 3, 3, 3, 3, 3, 4, 4] scalar filter 0
planes 157 max multiplicity 1
groups left 0
full support: n (1, 0, 2) a (1, 0, 9) local ranks [1, 2, 2, 2, 2, 2, 2, 2, 2]
```

[Programmcode im Repo, hier weggelassen]

## Bilanz

**hergeleitet (Prosa)** — Ausgeschlossen sind $\lvert K\rvert\le5$, bei einer leeren Defektgeraden auch $\lvert K\rvert\le7$, ein vollständig rationaler FE-Rahmen über $\mathrm{GF}(4)$ und über $\mathrm{GF}(8)$ sämtliche Y-Zerlegungen mit neun Punkten. Für das einzelne angegebene Y-System über $\mathrm{GF}(16)$ entscheidet erst der Blockoperatortest den Fall.

**offen** — Für allgemeine Körper der Charakteristik zwei bleibt der nichtkollineare Zweig $\rho=3$ offen, über $\mathrm{GF}(8)$ insbesondere die Systeme mit mindestens zehn Y-Punkten. Die konkrete Restfrage ist die Existenz gemeinsamer Parameter mit (II) bei gepaartem Rang sieben nach dem Ebenen- und Kegelschnittvergleich. Für eine endliche Rechnung lassen sich bei festem Körper erst die direkten Blocksysteme, dann pro System die Normalen nach $J_L=0$ oder gleichem Bildkegelschnitt gruppieren. Nur Gruppen, die zusammen mit den Nullgeraden Kubikrang zehn erreichen, benötigen die Auswahl von zehn Geraden und den endlichen Parameter- und Auswertungstest. Die angegebene Aufzählung über $\mathrm{GF}(8)$ umfasst genau den Neunpunktfall.

**offen** — Eine Gegenlesung sollte den Übergang von (C21) zur formalen Quartikschranke (I), die Trägerschranke bei $d_L=0$, die Vollständigkeit der projektiven Bahnreduktion und die Identifikation der Begleiteigenräume mit den Auswertungskernen in (II) kontrollieren.
