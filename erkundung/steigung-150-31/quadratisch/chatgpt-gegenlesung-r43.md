Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung R43, Dreieckszeuge und Steigung 402/83

**übernommen (Quelle)** — Repository `Justus42/matmul-rank-n2m`, `main`, fixierter Lesestand [`aedfa6a71ca5c96bc7f2bf45eafa71ccfadde58d`](https://github.com/Justus42/matmul-rank-n2m/commit/aedfa6a71ca5c96bc7f2bf45eafa71ccfadde58d), 06.12.2026. Auftrag `erkundung/steigung-150-31/auftrag-chatgpt-gegenlesung-r43.md`. Unabhängige Lesung durch ChatGPT, nicht durch Claude Code. Keine Änderung des Repositories.

**übernommen (Quelle)** — Leseliste (alle Pfade am genannten SHA): `erkundung/steigung-150-31/quadratisch/claudecode-606-char2.md`, `char2_lp.py`, `char2_lp.out.txt`, `chatgpt-2-606-125.md` (jeweils im selben quadratischen Ordner), `erkundung/steigung-150-31/uebergabe-chatgpt.md`, `erkundung/steigung-150-31/lean/paket-14/bericht-14.md` (insbesondere Ergebnis bis Befunde zur Prosa), `erkundung/char2-allgemein/chatgpt-restprofile-9-11.md` (§0, §9 und die zu den dortigen Kappen gehörenden §§1, 2, 4–6). Keine weitere Repo-Datei geöffnet. Die Lean-Aussagen sind Eingänge aus Bericht 14, nicht aus selbst gelesenen oder ausgeführten Lean-Dateien. Die im Auftrag nicht genannten GF-Prüfskripte wurden nicht geöffnet.

## Ergebnis in Kürze

**hergeleitet (Prosa)** — R43 trägt vollständig und charakteristikfrei. Eine direkte Elimination ohne LP ergibt sogar die gewichtete Form

\[
\boxed{18m+35v+15g+160e+65h^*+20\nu+10R\le83x.}\tag{C1}
\]

Damit steht unter den übernommenen Eingängen die Steigung **402/83 über jedem Körper**.

**hergeleitet (Prosa)** — Entscheidender neuer Befund: Claude Code unterscheidet in §2.2 nicht ausreichend zwischen dem Kern von G und dem Kern des vollständigen Dreieckszeugen. Für G allein ist der beschriebene Koszul-Anteil möglich. Im vollständigen Zeugen verschwindet zusätzlich der erste Zeilenfehler. Zusammen mit zwei Anwendungen von (14) und der c-Paar-Injektivität zwingt dies den Koszul-Anteil y bereits zu null, **ohne T_E=0 vorauszusetzen**. Daher trägt die Aussage der älteren Vorlage über den rein diagonalen Restkern. Das Argument für (D) trägt, lässt sich aber zu

\[
\boxed{\delta_T\le\min(h^*+v+B,\;2v+B,\;2N)}\qquad(2=0)\tag{C2}
\]

verschärfen. Die frühere Kappe h*+v+B ist nicht bedingt durch T_E=0.

**hergeleitet (Prosa)** — Die Ersatzrechnung für Q19 trägt ebenfalls charakteristikfrei. Alle acht LP-Werte S0–S7 sind als rationale Relaxationen korrekt; die primalen und dualen Zertifikate wurden unabhängig mit exakter Arithmetik kontrolliert (Anhang). Mit (C2) erhält man sogar ohne R43 in Charakteristik 2 die Steigung **1806/373** (stärker als 702/145, schwächer als 402/83). In Charakteristik ≠2 bleibt 606/125. Mit R43 bleibt das homogene LP auch nach (C2) bei 402/83. Die tatsächliche S4-Ecke fällt durch die alte Wachstumsbedingung v≥3 bei s≥2 sowie einen zusätzlichen affinen Diagonalkernfilter; eine strikt stärkere asymptotische Steigung aus diesen Filtern folgt nicht.

## 0. Konventionen und Eingänge

**übernommen (Quelle)** — Ein gemeinsamer bewegter Rahmen über F=RatFunc k, gegebenenfalls mit Erweiterung des Konstantenkörpers. Koordinatenweise Produkte, a₀=1, c_i=b_i−a_i b₀, c_i|Y=0. J=im q, H={h∈J:a₁h,a₂h∈J}, W=V₀={h∈H:a₁h,a₂h∈H}; n=dim H, s=dim W, v=n−s. J³₀ ist der Kern der linearen a-Auswertung auf J³. Z=Θ(J³₀)⊆F^Ω, Θ(j)=Σ b_i j_i, Θ injektiv auf J³₀, Z∩K′=0. S=JP₁⊆K′, U=K′∩F^Ω. Die erste Brent-Abbildung u_B(j)=Σ a_iπ(j_i)−Θ(j) hat Bild in K′ (im bewegten Rahmen sogar in S). Quellen: Übergabe §§1.1, 2.2, 5.2; Restprofile §0(1)–(2).

**übernommen (Quelle)** — ψ(j)=(π(j)+b₀j)|Ω auf ganz J; E=ker(ψ|H), ℬ=ψ(H), B=dim ℬ, N=n−B, T=E∩W, t=dim T, EE=u₁(E)+u₂(E). Im Folgenden ist D_EE=dim EE, in den LP-Zeilen heißt diese Zahl einfach EE. Alle Einschränkungen auf Ω werden durch null auf Y fortgesetzt. Es gelten

\[
\begin{aligned}
 u_i(h)&=\pi(a_i h)-a_i\pi(h)+c_i h,\\
 \psi(a_i h)&=a_i\psi(h)+u_i(h)|_\Omega-c_i h\quad(h\in H),\\
 b_0u_\lambda(h)-w_\lambda(h)&=c_\lambda\psi(h)\quad(h\in H_\lambda).
\end{aligned}\tag{I}
\]

Die zweite Gleichung ist (14), wobei ψ links auf J definiert ist; soll der Wert in ℬ liegen, braucht man zusätzlich a_i h∈H. Die Paarränge R, ε, ν, σ sind diejenigen aus dem Auftrag: R=rk(u_λ|E), ε=rk(u_λ|H_λ), ν=rk(u_λ|H_λ auf Y), σ=dim w_λ(ker u_λ).

**hergeleitet (Prosa)** — Die Liftformel folgt direkt aus der Definition: ψ(a_i h)−a_iψ(h)=[π(a_i h)−a_iπ(h)]|Ω=u_i(h)|Ω−c_i h. Kein Vorzeichen- oder Charakteristikproblem. Für h∈H ist j_i(h)=(-a_i h,h,0) bzw. (-a_i h,0,h) in J³₀. Es gilt u_i(h)=−u_B(j_i(h))∈K′, insbesondere für h∈T. Für h₁,h₂∈H ist

\[
 c_1h_1+c_2h_2=\Theta(-a_1h_1-a_2h_2,h_1,h_2)\in Z.
\]

Liegt diese Summe in K′, so ist sie null, und Θ-Injektivität ergibt h₁=h₂=0. Das ist die hier verwendete c-Paar-Injektivität modulo K′, nicht bloß eine punktweise Nichtnullannahme für c_i.

## 1. Kontrollpunkt 1 — R43 (§2.3)

**hergeleitet (Prosa)** — Urteil: **trägt** (in jeder Charakteristik). Nachfolgend vollständige Rang- und Definitionsbereichskontrolle.

### 1.1 κ und die sieben Bedingungen

**hergeleitet (Prosa)** — C_T=c₁T+c₂T hat Dimension 2t. Für x∈T gilt ψ(x)=0 und a_i x∈H, mithin c_i x=u_i(x)|Ω−ψ(a_i x). Also C_T⊆ℬ+EE|Ω. Setze κ=dim((ℬ+C_T)/C_T). Dann

\[
0\le\kappa\le B,\qquad \kappa\le B+\dim(EE|_\Omega)-2t\le B+D_{EE}-2t.
\]

Insbesondere ist die rechte Seite nicht negativ. Der Quotient ist wohldefiniert, ohne ℬ⊆C_T zu fordern.

**hergeleitet (Prosa)** — Auf W sind ψ, ψ∘a₁, ψ∘a₂ lineare Abbildungen mit Werten in ℬ. Komposition mit der Projektion (ℬ+C_T)→(ℬ+C_T)/C_T ergibt je Rang höchstens κ. Die Bedingungen C1–C3 (die drei Werte liegen in C_T) kosten somit zusammen höchstens 3κ. C4–C5 sind Kerne der Abbildungen h↦u_i(h)|Y, eingeschränkt auf diesen Unterraum. Der Rang auf ganz H ist je ≤ν, denn H ist richtungsunabhängig, u_i(H)|Y sind die Koordinatenrichtungen des Büschels auf H und die gute Richtung hat mindestens deren Ränge. Die Vergrößerung des Definitionsraums von H zu H_λ kann den Rang nur erhöhen. Also zusammen höchstens 2ν.

**hergeleitet (Prosa)** — Der Isomorphismus T²→C_T, (x,y)↦c₁x+c₂y, ist linear und injektiv wie in §0. Auf dem C1-Unterraum ist daher h↦(x(h),y(h))=(c-Paar)⁻¹ψ(h) linear. Die Abbildungen h↦u₁(y(h))|Y und h↦u₂(x(h))|Y sind Kompositionen mit Abbildungen auf T⊆H, deren Ränge je höchstens ν sind. Das gilt auch nach Einschränkung auf die ersten fünf Bedingungen. C6 und C7 kosten daher je höchstens ν, nicht etwa t oder dim C_T. Der gemeinsame Unterraum W* hat Dimension mindestens s−3κ−4ν. Keine unabhängigen Bedingungen werden behauptet: Es genügt die obere Schranke für die Summe der Kodimensionen.

### 1.2 Kernauswertung auf W*

**hergeleitet (Prosa)** — Sei h∈W*. Schreibe ψ(h)=c₁x+c₂y und ψ(a₁h)=c₁x′+c₂y′ mit x,y,x′,y′∈T. Liftformel (I) liefert exakt

\[
 c_1(x'-a_1x+h)+c_2(y'-a_1y)=u_1(h)|_\Omega.
\]

Beide Klammern gehören zu H, da T⊆W und h∈W. C4 liefert u₁(h)|Y=0, also ist die rechte Seite der ganze Vektor u₁(h)∈K′, nicht nur dessen möglicherweise außerhalb von K′ liegende Ω-Projektion. Die Paar-Injektivität modulo K′ liefert x′−a₁x+h=0 und y′=a₁y. Insbesondere a₁y∈E. Da y∈E, gibt (I) c₁y=u₁(y)|Ω; C6 macht daraus c₁y=u₁(y)∈K′. Erneut Paar-Injektivität (zweiter Eingang null): y=0.

**hergeleitet (Prosa)** — Schreibe nun ψ(a₂h)=c₁x″+c₂y″. Ebenso folgt aus C5

\[
 c_1(x''-a_2x)+c_2(y''-a_2y+h)=u_2(h)\in K',
\]

also a₂x=x″∈E. C7 und (I) liefern c₂x=u₂(x)∈K′ und damit x=0. Somit ψ(h)=0, h∈T. Also

\[
\boxed{s\le t+3\kappa+4\nu.}
\]

Die Rechnung benutzt nur lineare Abbildungen, Injektivitäten, Rang-Nullität und (I); keine Division durch 2 und kein Frobeniusargument. Bei R=ν=0 und B=2t gilt EE=0, ℬ=C_T, κ=0, und R43 spezialisiert korrekt zu s≤t aus Paket 14.

## 2. Kontrollpunkt 2 — (D) und der Dreieckszeuge (§2.2)

**hergeleitet (Prosa)** — Urteil: **trägt mit Präzisierung und Verschärfung**. (D) und seine Schritte 1–7 sind als obere Schranke gültig. Die Beschreibung des vollständigen Restkerns ist jedoch zu weit: der Koszul-Anteil verschwindet zwingend durch f₀=0. Dieser Unterschied ist für die Interpretation von S3/S7 wesentlich.

### 2.1 Dreieckskopplung

**hergeleitet (Prosa)** — Sei X=(x_{00},x_{01},x_{02},x_{11},x_{12},x_{22})∈K₂(E), d.h. Σ_{i≤j}a_i a_j x_{ij}=0. M sei die zugehörige obere Dreiecksmatrix, a=(1,a₁,a₂)^T, j=Ma und G=(M+M^T)a. Weil x_{ij}∈E⊆H, liegen alle Zeilensummen in J. Beide Tripel gehören zu J³₀ (für G ist die a-Auswertung zweimal die Nullrelation). Definiere f_i=[u₁(M_{i1})+u₂(M_{i2})]|Ω. Auf E gilt π(a_l x)|Ω=u_l(x)|Ω−b_l x; für l=0 gilt π(x)|Ω=−b₀x. Also π(j_i)|Ω=f_i−Σ_l b_l M_{il}. Folglich

\[
 u_B(j)|_\Omega=\sum_i a_i f_i-\Theta(G).\tag{C3}
\]

Damit trägt die angegebene Kopplung in jeder Charakteristik.

**hergeleitet (Prosa)** — Setze \(\mathcal D=\ker[X\mapsto(f_0,f_1,f_2,u_B(j)|_Y)]\), δ_T=dim 𝒟. Für X∈𝒟 liegt u_B(j) wegen des Y-Kerns in U⊆K′. C3 ergibt u_B(j)=−Θ(G)∈Z, also G=0 und auch u_B(j)=0. Daraus folgt charakteristikfrei durch Rang-Nullität

\[
\dim K_2(E)\le3\dim(EE|_\Omega)+q_Y+\delta_T\le3D_{EE}+q_Y+\delta_T.\tag{C4}
\]

### 2.2 Der entscheidende fehlende Schritt: f₀=0

**hergeleitet (Prosa)** — In Charakteristik 2 ist aus G=0 korrekt

\[
 x_{01}=a_2y,\quad x_{02}=a_1y,\quad y=x_{12}\in T_E:=\{y\in E:a_1y,a_2y\in E\},
\]

und die Nullrelation reduziert sich auf x₀₀+a₁²x₁₁+a₂²x₂₂+a₁a₂y=0. Das ist die notwendige Form des Kerns **von G**, noch nicht die vollständige Beschreibung von 𝒟. Die Zugehörigkeit zu 𝒟 liefert darüber hinaus

\[
0=f_0=(u_1(a_2y)+u_2(a_1y))|_\Omega.\tag{C5}
\]

**hergeleitet (Prosa)** — Weil a₁y,a₂y∈E⊆H, liegen ihre beiden gemischten Lifts in J; sie sind derselbe Vektor a₁a₂y. Die Liftformel (I) ist auf beiden Eingängen zulässig, auch wenn a₁a₂y nicht in H liegt. Aus ψ(a_i y)=0 folgt

\[
\begin{aligned}
 \psi(a_1a_2y)&=u_1(a_2y)|_\Omega-c_1a_2y,\\
 \psi(a_2a_1y)&=u_2(a_1y)|_\Omega-c_2a_1y.
\end{aligned}
\]

Subtrahieren und C5 bei 2=0 ergibt

\[
 c_1a_2y-c_2a_1y=0.
\]

Da a₂y,a₁y∈H, folgt durch die c-Paar-Injektivität a₂y=a₁y=0. Wäre y≠0, wäre schon die lineare Unabhängigkeit von y,a₁y,a₂y auf J (K35a, Restprofile §0) verletzt. Somit y=0. Insbesondere sind **alle drei gemischten Koeffizienten von X null**. Der Beweis verlangt weder T_E=0 noch R=0 noch s=0 und benutzt keinerlei Division.

**hergeleitet (Prosa)** — Damit gilt für den vollständigen Zeugen die Inklusion (via die drei Diagonalkoeffizienten)

\[
\mathcal D\hookrightarrow D_E:=\ker[(e_0,e_1,e_2)\mapsto e_0+a_1^2e_1+a_2^2e_2]\subset E^3,
\qquad D_E\subset D_H.
\tag{C6}
\]

Die Inklusion braucht keine Gleichheit: eine Diagonalrelation muss nicht alle Zeugenfehler töten. Claude Codes Aussage, nur T_E=0 garantiere den rein diagonalen Restkern, ist daher für diesen Zeugen zu korrigieren. Seine punktweisen Tests von ker G stehen dazu nicht im Widerspruch; C5 plus die globale c-Injektivität wurden in solchen Tests nicht abgebildet.

### 2.3 Δ, Kosten und (D)

**hergeleitet (Prosa)** — Zur Kontrolle der ursprünglichen Schritte schreibe Δ(f,g,k)=(a₁f+a₂g,−f+a₂k,−g−a₁k) auf H³. Die letzten beiden Komponenten im Kern ergeben f=a₂k und g=−a₁k, also k∈W; die erste ist dann automatisch null. In Charakteristik 2 genau ker Δ={(a₂w,a₁w,w):w∈W}. Damit dim Δ(H³)=3n−s und dessen Kodimension in J³₀ ist h*, wie in (1). Dieser Teil von (D) stimmt.

**hergeleitet (Prosa)** — Schritt 1: Die lineare Abbildung X↦j(X) mod Δ(H³) kostet höchstens h*. Auf ihrem Kern ist in j=Δ(f,g,k) die Klasse k+W eindeutig und linear, da zwei Urbilder sich in ker Δ unterscheiden. Schritt 2 kostet daher höchstens dim(H/W)=v. Ist k+W=0, subtrahiert man Δ-Kerntupel (a₂k,a₁k,k), sodass k=0. Bei 2=0 gilt dann f′=j₁=a₁x₁₁+a₂y∈H, g′=j₂=a₂x₂₂∈H, j₀=x₀₀=a₁f′+a₂g′. Schritt 3: Anwendung von (I) auf x₁₁,y,x₂₂∈E ergibt wegen f₁=f₂=0 die Gleichungen ψ(f′)=−c₁x₁₁−c₂y und ψ(g′)=−c₂x₂₂. Alle Definitionsbereiche stimmen. Schritt 4: Das Urbild Λ₀ von ℬ unter dem injektiven c-Paar auf H² hat Dimension ≤B; es liegt auch im größeren Λ aus `finrank_Lam_le` (Bericht 14), das ℬ+U als Zielbedingung verwendet.

**hergeleitet (Prosa)** — Schritte 5–7 der Vorlage: Zwei Paare in Λ₀ kosten zusammen höchstens 2B. Alternativ kostet die Abbildung X↦ψ(f′)+ψ(g′) höchstens B; in ihrem Kern gilt x₁₁=0 und x₂₂=y∈T_E. Dieser Kern hat Dimension ≤dim T_E, weil x₀₀ und die gemischten Koeffizienten durch die restlichen bestimmt sind. Auch dieser schwächere Abschluss trägt. Zusammen ergibt er tatsächlich δ_T≤h*+v+B+min(B,dim T_E). Die linearen Abbildungen und ihre Kosten sind korrekt; nur der mögliche Restverlust ist überschätzt.

**hergeleitet (Prosa)** — Mit §2.2 ist bereits y=0. Nach den beiden ersten Schritten ist die Abbildung X↦ψ(f′)+ψ(g′)=−c₁x₁₁−c₂x₂₂ injektiv: c-Paar-Injektivität tötet die beiden Diagonalkoeffizienten, dann die Nullrelation auch x₀₀. Daraus folgt ohne Zusatzannahme

\[
\boxed{\delta_T\le h^*+v+B.}\tag{C7}
\]

Die selbe Rechnung lässt sich verkürzen: Nach Schritt 2 reichen die beiden diagonal zugehörigen Lifts f′,g′∈H und deren summiertes ψ-Bild. Kein Min-Term und keine Abschätzung von T_E werden gebraucht.

**offen** — Die zusätzliche Erklärung der Vorlage zur „unsichtbaren Diagonalrelation“ mit u_i(a_i e_i) ist für eine beliebige Diagonalrelation ohne weitere Einzel-Liftbedingungen nicht unmittelbar wohldefiniert: a_i²e_i∈J folgt nicht aus e₀+a₁²e₁+a₂²e₂=0 allein. Auch die Angabe eines allgemein vollrangigen N×3-Matrizenraumes ist nicht aus dieser Relation allein abzuleiten; die kleine n=3, d=0, s=0-Situation der Restprofile hat zusätzliche Hypothesen. Keine dieser Bemerkungen wird für C3–C7 benötigt.

**übernommen (Quelle)** — Für 2≠0 wird die Nullverlust-Ungleichung Q18 aus der ursprünglichen symmetrischen Zeugenform Q17/Q18 (`chatgpt-2-606-125.md`) benutzt. **offen** — Ich identifiziere nicht ohne gesonderten Nachweis den Kern des hier benutzten oberen Dreieckszeugen mit dem Kern des symmetrischen Zeugen in anderer Charakteristik. Für das LP S0/S6 ist diese Identifikation nicht erforderlich: dort steht unmittelbar das alte Q18-Budget (Verlustvariable null).

## 3. Kontrollpunkt 3 — Kappen der Vorlage und die kleinen Profile

**hergeleitet (Prosa)** — Urteil: **trägt nicht** für Claude Codes Einwand gegen die rein diagonale Form des vollständigen Zeugen; **die Kappen der älteren Vorlage tragen** unter den angegebenen Rahmen- bzw. Profilannahmen. C5 ist die entscheidende zusätzliche Zeilenbedingung. Die folgenden Ableitungen rekonstruieren die übrigen Kappen, anstatt sie bloß aus §0(4) zu übernehmen.

### 3.1 Allgemeine Kappen 2v+B, 2N und h*+v+B

**hergeleitet (Prosa)** — Aus C6 ergibt sich δ_T≤2N unmittelbar: x₀₀ ist durch x₁₁,x₂₂∈E bestimmt. Für die andere Kappe fordere auf 𝒟, dass x₁₁,x₂₂∈W, also in T liegen. Die beiden Quotientenabbildungen nach H/W kosten je ≤v (sogar je ≤N−t). Danach liegen a₁x₁₁,a₂x₂₂ in H. Die Liftformel und f₁=f₂=0 liefern

\[
 \psi(a_1x_{11})+\psi(a_2x_{22})=-c_1x_{11}-c_2x_{22}\in\mathcal B.
\]

Diese Abbildung ist auf dem verbleibenden Kern injektiv. Daher δ_T≤2v+B; sogar δ_T≤2(N−t)+B. Zusammen mit C7 genau C2. Charakteristik 2, Θ-/c-Injektivität und der vollständige Zeuge sind wesentliche Voraussetzungen. Die Δ-Kosten h* werden für die Kappe 2v+B nicht benötigt.

**hergeleitet (Prosa)** — Zusatz: Bei d=0 mit den in Restprofile §0 genannten FE-Eingängen gilt B=s=0, E=H, EE=0. Auf dem Unterraum von 𝒟 mit j=Δ(f,g,k) gibt Anwendung von ψ auf j₁=a₁x₁₁=−f+a₂k die Gleichung c₁x₁₁=c₂k. Paar-Injektivität ergibt x₁₁=k=0; aus j₂ analog x₂₂=0. Also injiziert 𝒟 bereits in J³₀/Δ(H³), δ_T≤h*. Das erklärt den gesonderten `d==0`-Filter im Skript der Restprofile.

### 3.2 s=1: B₁₀ und B₁₁

**hergeleitet (Prosa)** — Der in §9 kodierte Term min(3,16−L) ist kein allgemeiner Satz für beliebiges s=1. In den dortigen Profilen n=4,s=1 gilt H=hP₁⊕Fh′ für h≠0 in W; hP₁ hat nach K35a Dimension 3. Es folgt HP₂=hP₃+h′P₂ mit L=dim HP₂. Setze M_diag=H+a₁²H+a₂²H. Die neun Monome vom Grad 3 in hP₃, die einen quadratischen Faktor X_i² besitzen (X₀=1), liegen in M_diag und sind nach der kubischen Unabhängigkeit auf W linear unabhängig. Nur das Monom X₀X₁X₂ fehlt. Von h′P₂ sind höchstens die drei gemischten Monome zusätzlich nötig. Daher dim M_diag≥9 und dim M_diag≥L−4. Die Quelle der Diagonalauswertung hat Dimension 3n=12, also

\[
 \dim D_H\le\min(3,16-L),\qquad\delta_T\le\dim D_H.
\]

Genau die in §9 verwendete Kappe. Sie ist durch C6 auch bei möglicherweise nichtnulligem T_E gerechtfertigt.

### 3.3 s=2: C₁₁

**hergeleitet (Prosa)** — In diesem konkreten Profil n=5,s=2. Die Grad-eins-Wachstumsschranke für den zweidimensionalen Raum W⊆H gibt dim WP₁≥5; wegen WP₁⊆H Gleichheit. Für eine Basis h,h′ von W schneiden hP₁,h′P₁ sich in einer Dimension. Die einzige lineare Relation hat nichtproportionale Linearformfaktoren: sonst wäre ein Nichtnullvektor in W durch eine Linearform annulliert. Die kubische Unabhängigkeit und Kreuzmultiplikation geben die in Restprofile §6.2 erläuterte quadratische Schnittdimension 3. Daher k_H=9, und (5) bei ρ_J=13,h*=0 ergibt L=14. Für die Diagonalauswertung auf H=WP₁ sind wiederum alle Grad-drei-Monommultiplikate von W bis auf X₀X₁X₂ enthalten. Schreibe die lineare Relation als Σ X_i d_i=0, d_i∈W. Die d_i spannen W (bei eindimensionalem Spann erhielte man einen linearen Annullator eines Nichtnullvektors). Multiplikation der Relation mit X_jX_l, {i,j,l}={0,1,2}, stellt auch X₀X₁X₂d_i im Diagonalbild dar. Somit M_diag=HP₂ und dim D_H=3n−L=1. Der Filter δ_T≤3n−L gilt hier, ohne eine allgemeine Surjektivität der Diagonalauswertung auf HP₂ zu behaupten.

**hergeleitet (Prosa)** — Auch die gesonderte Nullkappe für E₁₁ bei s=0,n=4,k_H=11,h*=0 beruht auf einer spezifischen Präsentation: Es gibt genau eine primitive lineare Relationsspalte R_lin=Σ X_i d_i, und deren lineare Multiplikate bilden den gesamten quadratischen Relationskern (Restprofile §5.2: L=21, somit Dimension 24−21=3). Ist P R_lin rein diagonal für P=Σ p_i X_i≠0, dann p_i d_j+p_j d_i=0 für i≠j. Ein p_i≠0 zwingt sämtliche d_j in eine gemeinsame Gerade (oder alle null); das widerspricht der Primitivität bzw. Nichtnullheit. Also D_H=0. Die Kappe in §9 ist folglich ebenfalls mit C6 verträglich.

**offen** — Die sonstigen Filter und die veröffentlichten Zählwerte des Restprofilskripts werden hier nicht neu ausgeführt; dieser Auftrag betrifft die Kappen, nicht eine neue vollständige Enumeration von m=9,10,11. Die Kappen werden nicht durch Claude Codes neuen Einwand widerlegt. Die volle allgemeine Kernabrechnung (16) aus einer weiteren, nicht in der Leseliste stehenden Datei bleibt übernommener Eingang; sie wird hier weder neu hergeleitet noch zur Steigung benötigt.

## 4. Kontrollpunkt 4 — Ersatz von Q19

**hergeleitet (Prosa)** — Urteil: **trägt** charakteristikfrei. Die Paarranggleichung lässt sich unabhängig von L4 nachrechnen. Für die gute Richtung ist c_λ an jeder Ω-Stelle ungleich null. Aus D2* bzw. (I) gilt für h∈H

\[
 F_\lambda(h)=0\quad\Longleftrightarrow\quad u_\lambda(h)=0,\ \psi(h)=0.
\]

Damit rk F_λ|H=B+R. Für die erste Projektion des Paarbildes auf H_λ ist der Rang ε und die Kerndimension genau σ (die zweite Komponente auf ker u_λ). Also rk F_λ|H≤rk F_λ|H_λ=ε+σ; eine Schranke ≤ genügt. L3b der Übergabe gibt ε≤g+2d. Diese Argumente sind charakteristikfrei; in der älteren L5-Zeile ist nur die dort anschließende Schranke ≤2ε an L4 gebunden.

**übernommen (Quelle)** — `nu_add_sigma_le`, Bericht 14, SlopeTwentyOne.lean:555, liefert im gleichen bewegten Rahmen ν+σ≤g+2d. Der berichtete Grund ist X_λ={f∈S:P(b₀f)∈P(c_λV)}, dim X_λ≤g+2d. Beide Räume im u_λ und W_λ=w_λ(ker u_λ) liegen darin, W_λ⊆S∩U wird von der Y-Restriktion getötet. Der Y-Rang von X_λ ist mindestens ν, der Kern enthält W_λ der Dimension σ; folglich die Summe ≤dim X_λ. Die X_λ-Inklusionen und die Dimensionsschranke sind die übernommenen Bausteine aus Paket 13/14; ihre Lean-Implementierung ist hier nicht gelesen.

**hergeleitet (Prosa)** — Somit unmittelbar

\[
\boxed{B+R\le\epsilon+\sigma\le2g+4d-\nu.}\tag{Q19}
\]

Die alte stärkere Zwischenbehauptung σ≤ε−ν ist nicht nötig und wird für 2=0 nicht benutzt. Insbesondere wird W_λ nicht mit dem Schnitt im u_λ∩U identifiziert. Die Ersetzung im LP ist korrekt.

## 5. Kontrollpunkt 5 — LP, gemeinsamer Rahmen und die S4-Ecke

**hergeleitet (Prosa)** — Urteil: **trägt mit Korrektur der Interpretation und Ergänzung des LP**. Die acht angegebenen Optima gelten für genau die modellierten Zeilen. Die neue Steigung 402/83 braucht nur die charakteristikfreie Kette und R43. S3 und S7 benötigen für ihren Verlustterm tatsächlich keine Zusatzannahme T_E=0; weitere allgemeine Kappen fehlen im LP. Der Unterschied zwischen einer Ecke des homogenen Relaxationsproblems und einem tatsächlich realisierbaren Profil ist wesentlich.

### 5.1 Zeilenkontrolle und gemeinsamer Richtungsparameter

**übernommen (Quelle)** — DIM1, DIM2 sowie die Nichtnegativität der Defekte stammen aus der Übergabe §1.2 und werden von Bericht 14 im selben bewegten Rahmen benutzt. Es gilt n=s+v, x=5r−24m und DIM3: 5n=3m−3x+5g+5d+5e. Alle LP-Variablen sind nichtnegativ. Die Normierung m=1 ist für die homogenen Ungleichungen bei m>0 erlaubt; m=0 ist für den abschließenden Rangvergleich trivial.

**hergeleitet (Prosa)** — Die Zuordnung der vollständigen `free_chain()` ist wie folgt; alle genannten Paket-14-Sätze sind hier aus dem Bericht übernommen, nicht aus ihrer Lean-Implementierung.

| LP-Zeile | Herkunft / Kontrolle | Bemerkung |
|---|---|---|
| s≤t+B | Rang von ψ auf W; `finrank_V0_le_T_add_bE` | s−t=rk ψ|W≤B |
| 2t≤B+D_EE | C_T⊆ℬ+EE|Ω; `two_T_le_bE_add_EE` | in jeder Richtung |
| 2t≤B+2ν | `two_T_le_bE_add_two_nu` | gute Richtung, Paar modulo U |
| 2t≤B+2R | `two_T_le_bE_add_two_rE` | gute Richtung |
| D_EE≤d | `EE_le_A`, `finrank_EE_le_d` | A=S∩L₀ |
| D_EE≤2R | Übergabe §6, generisches Büschel auf E | Rang jeder Koordinatenrichtung ≤R |
| B+R≤ε+σ | L5-Ranggleichung + `pair_rank_bound` | c_λ auf Ω überall nichtnull |
| ε≤g+2d | L3b, `moving_direction_bound` | bewegter Rahmen |
| ν+σ≤g+2d | `nu_add_sigma_le` | gemeinsamer Raum X_λ |
| ν≤ε | Rang einer nachgeschalteten Restriktion | unmittelbar |
| t≤s, t≤n−B, B≤n | T=W∩E, dim E=n−B | unmittelbar |

**hergeleitet (Prosa)** — Die erste Paarschranke folgt auch direkt aus §1. Die ν-Version kann man aus C_T⊆ℬ+EE|Ω nach Projektion modulo U erhalten: Das c-Paar bleibt injektiv modulo U, und wenn u_i(h)|Y=0, liegt u_i(h)|Ω=u_i(h) in U. Somit kosten beide gerichteten Fehler modulo U zusammen höchstens 2ν. Die R-Version folgt aus D_EE≤2R. Diese Argumente stimmen mit Bericht 14 überein.

**hergeleitet (Prosa)** — Dieselbe gute Richtung genügt. H, W, E, T und die Defekte hängen nicht von λ ab. Für die Rangmaxima der beiden Büschel u_λ|E sowie u_λ|H auf Y genügen jeweils nichtverschwindende Minoren des entsprechenden Büschels. Die zusätzliche Bedingung c_λ(ω)≠0 für alle ω∈Ω schließt endlich viele Richtungen aus. Über dem unendlichen bewegten Rahmen (oder nach Erweiterung der Konstanten) wählt man λ außerhalb der Vereinigung dieser endlichen Mengen und mit den weiteren im Paket berichteten GoodDirection-Bedingungen. Der auf H erzielte Y-Rang ist höchstens ν auf H_λ. Man muss keine unterschiedlichen Richtungen für R43, Q19 oder Q20 vermischen; auch die Achsen e₁,e₂ werden nicht als selbst gut vorausgesetzt.

**hergeleitet (Prosa)** — Q12 lässt sich direkt charakteristikfrei kontrollieren. Wähle eine Ergänzung V_H zu W in H der Dimension v. Da a_i W⊆H, ist HP₁=H+a₁V_H+a₂V_H. Ebenso liegen a_i a_j W in HP₁, also HP₂=HP₁+a₁²V_H+a₁a₂V_H+a₂²V_H. Somit L≤n+5v. Für Q20 liefern die drei Koszul-Familien auf H die Y-Fehler −u₁, −u₂ und a₂u₁−a₁u₂ auf Y. Ihre Bilder kosten zusammen höchstens 4ν, die Ergänzung zu Δ(H³) höchstens h*. Folglich q_Y≤4ν+h*. Das feinere Q24 aus der Quelle kostet auf W für die gemischte Familie keine weiteren Dimensionen, da dort (a₂u₁(h)−a₁u₂(h))|Y=(u₁(a₂h)−u₂(a₁h))|Y gilt. Die Identität folgt durch Einsetzen der Definitionen (c_i verschwinden auf Y). Daher q_Y≤h*+min(4ν,2ν+v), ebenfalls charakteristikfrei.

**hergeleitet (Prosa)** — Mit Rang-Nullität der Auswertung E⁶→HP₂, Q12, C4 und Q20 erhält man

\[
6(n-B)\le n+5v+4\nu+h^*+3D_{EE}+\delta_T.\tag{LPQ}
\]

Die Zeile `quadratic` ist exakt LPQ, nicht die bereits eliminierte Q21. Das Beibehalten von B, R und D_EE ist korrekt und für die Relaxation mindestens so informativ wie die Elimination. Mit D_EE≤2R und Q19 folgt 5n≤5v+12g+24d+h*−2ν+δ_T; DIM1/DIM3 liefern

\[
6m+9v+5g+48e+17h^*+4\nu\le25x+2\delta_T.
\]

Das ist Q21₂; bei 2≠0 verwendet man Q18 in der symmetrischen Fassung, also den Term δ=0, und erhält Q21. Die Formeln und Vorzeichen stimmen.

**hergeleitet (Prosa)** — R43 mit κ≤B+D_EE−2t ergibt s≤3B+3D_EE−5t+4ν (R43a); mit κ≤B ergibt es s≤t+3B+4ν (R43b). Beide Zeilen sind korrekt. Das LP verwendet die obere Kappe für κ, nicht die Annahme, dass κ diese Kappe erreicht. Für die Verlustschranken `D1` ist das Ersetzen von dim T_E durch t eine gültige Abschwächung; die beiden Zeilen δ≤h*+v+2B und δ≤h*+v+B+t kodieren das Minimum korrekt.

### 5.2 Direkte Steigungsrechnung ohne Simplex

**hergeleitet (Prosa)** — R43a und s≤t+B geben durch t≥s−B

\[
6s\le 8B+3D_{EE}+4\nu.
\]

Mit Q19 und D_EE≤2R folgt

\[
\begin{aligned}
6s&\le8(2g+4d-\nu-R)+6R+4\nu\\
&=16g+32d-4\nu-2R,\\
3s&\le8g+16d-2\nu-R.\tag{C8}
\end{aligned}
\]

Insbesondere werden hier weder der quadratische Zeuge noch ein Charakteristikargument benötigt. DIM2 liefert nach Multiplikation mit 3 und Einsetzen von C8

\[
9m\le24x+10g+35d-45e-15h^*-10\nu-5R.
\]

Verdoppeln und 2d=x−v−g−2e−h* einsetzen ergibt die stärkere gewichtete Form (C1):

\[
18m+35v+15g+160e+65h^*+20\nu+10R\le83x.
\]

**hergeleitet (Prosa)** — Der zusätzliche Term 35v ist gegenüber dem in `char2_lp.out.txt` gewählten S4-Zertifikat ein Gewinn (dessen dualer Rest hat keinen v-Term). Er entsteht dadurch, dass t≥s−B ausreicht und t≤n−B in dieser Elimination nicht benötigt wird. Nichtnegativität gibt 18m≤83x; mit x=5r−24m folgt 2010m≤415r, also 402m≤83r. Rangbrücke: Für jedes Verfahren über K nach Entfernen von Nullsummanden Körperwechsel und bewegter Rahmen wie in Bericht 14; Länge steigt nicht. Für ein Verfahren minimaler Länge folgt daher 402m≤83R_K(⟨3,2,m⟩). Keine Gleichheit des Tensorranges nach Körperwechsel wird vorausgesetzt.

### 5.3 Was im LP fehlt — neuer Verlustterm und zweite Steigungsroute

**hergeleitet (Prosa)** — Das LP ist eine Relaxation, keine vollständige Profilcharakterisierung. Nicht kodiert sind u.a. B+R≤n (R≤N), R≤ε, s>0⇒v≥2, s≥2⇒v≥3, P11 (d=0 mit FE), Q24, die volle Ω-/Y-Abrechnung sowie die diagonalen Zusatzkappen C2. Die S0/S1-Reproduktion bestätigt die Arithmetik, nicht die mathematische Vollständigkeit des Modells. Die fehlenden Zeilen schwächen das LP, machen seine Untergrenzen aber nicht ungültig. Eine zu starke Zeile in der für S4 verwendeten Kette wurde nicht gefunden. Im Gegenteil wird `hvB` bei 2=0 durch C7 ohne die im Skript vermerkte Zusatzannahme gültig.

**hergeleitet (Prosa)** — Als eigenständige Folge von C7 ohne R43 gilt

\[
5n\le5v+6B+4\nu+h^*+3D_{EE}+\delta_T
\le6v+14g+28d+2h^*-3\nu-R.
\]

DIM3 und DIM1 ergeben

\[
6m+11v+5g+56e+19h^*+6\nu+2R\le29x.
\]

Daraus folgt 702/145 in Charakteristik 2 (also zusammen mit dem alten 606/125 eine Schranke über jedem Körper), ohne T_E=0 und ohne R43. S3 ist daher nicht nur ein bedingtes Szenario.

**hergeleitet (Prosa)** — Ein stärkerer linearer Abschluss ergibt sich aus den beiden gültigen Kappen δ_T≤h*+v+B und δ_T≤2(n−B). Mit Gewichten 2/3 und 1/3 folgt 3δ_T≤2(h*+v+n). In LPQ nach Q19/EE-Elimination eingesetzt:

\[
\begin{aligned}
5n&\le 5v+12g+24d+h^*-2\nu+\delta_T,\\
13n&\le17v+36g+72d+5h^*-6\nu.
\end{aligned}
\]

DIM3, Multiplikation mit 5 und anschließende Verdopplung/Elimination von d liefern

\[
\boxed{78m+125v+65g+720e+245h^*+60\nu\le373x.}\tag{C9}
\]

Also 1806m≤373r. Dies entspricht der Steigung 1806/373=4,841823… in Charakteristik 2, wiederum ohne R43 (über allen anderen Charakteristiken gibt das alte Q21 mehr). Die exakte Relaxation mit den drei C2-Kappen und ohne R43 hat gerade dieses Optimum, wie das zusätzliche Primal-/Dual-Zertifikat im Anhang zeigt. Es bleibt unter 402/83; mit R43 ist C1 der stärkere globale Schluss. Die ebenfalls gültige Kappe 2(N−t)+B aus §3.1 ist in diesem Zusatz-LP nicht als eigene Zeile aufgenommen; an den ausgewiesenen beiden neuen Ecken erfüllt sie den Verlustterm ebenfalls.

### 5.4 Die S4-Ecke im Einzelnen

**hergeleitet (Prosa)** — Zur Vermeidung von Rundungen skaliere die Eckdaten mit m=83. Dann lauten sie

| Größe | Wert |
|---|---:|
| m, r, x | 83, 402, 18 |
| v,g,e,h* | 0,0,0,0 |
| d | 9 |
| n=s, B, N=n−B, t | 48,36,12,12 |
| R,ν,D_EE | 0,0,0 |
| ε,σ | 18,18 |
| κ | 12 |

**hergeleitet (Prosa)** — κ=12 ist hier durch EE=0 und C_T⊆ℬ festgelegt. R43 ist gleich: s=t+3κ=48. Ebenso B+R=ε+σ=36, ε=ν+σ=g+2d=18, s=t+B=48 und t=N. DIM1/DIM2 und C1 sind gleich. Das LPQ in Charakteristik 2 verlangt mit L≤48 und q_Y=0 (Q20 und Q24) mindestens δ_T=24. Die neue Kappe δ_T≤2N=24 macht daraus genau δ_T=24; auch C7 und 2v+B geben 36 als obere Schranke, also keinen zusätzlichen Widerspruch. Der vom Original-S5-Simplex ausgegebene Wert δ=48 ist keine notwendige Gleichheit und kann in der Relaxation durch 24 ersetzt werden. Die neue relaxierte Ecke ist daher weiterhin zulässig. In Charakteristik ≠2 schneidet schon Q21 die Ecke ab.

**hergeleitet (Prosa)** — Weitere skalare Kontrollen aus Restprofile §0(1)–(4) und den angegebenen Quellen: dim K′=153, dim S=153, ρ_J=96, dim C=258. Δ(H³) hätte Rang 96, sodass h*=0 passt. Der bloße Quotientenrangfilter 3N−η≤k_H verträgt η=0,k_H=48; L=48 verträgt (5) und Q12 (sogar Gleichheit). Die allgemeine neue Kernabrechnung aus (4) wäre 6N=72≤L+h*+3B+3η−s=108. Auch s≤3g+6d (48≤54), s≤2(ε+σ) (48≤72), B+R≤n, R≤N, R≤ε und d>0 passen. Für das Ω-/Y-Budget aus §3 der Restprofile ist beispielsweise die rein skalare Wahl dim U=dim(S∩U)=18, a_U=9, a_b=0, d_Ω=9, q=9, p=9 (hier p=dim P(b₀W_λ), nicht p=2k−|Y| aus der älteren Übergabe), ℓ=ℓ₀=0 verträglich: |Ω|=132, |Y|=270, B=2dim U−a_b, σ−p=a_U. Diese Zahlen sind keine Konstruktion von Unterräumen; sie zeigen nur, dass die betreffenden Rangbudgets keinen Widerspruch liefern. Die Kleinprofilfilter mit d=1 oder s≤2 sind nicht auf diese Ecke zu übertragen.

**hergeleitet (Prosa)** — Die Ecke ist dennoch kein wirkliches endliches Profil. Schon die in Restprofile §0(3) und Bericht 14 als K39b / `large_s_defect` angegebene Bedingung 2≤s⇒3≤v widerspricht v=0. Bei jeder ganzzahligen Skalierung der Ecke mit m>0 ist s≥2. Die direkte gewichtete Form C1 liefert sogar den konkreten affinen Zusatz 83x≥18m+105 für s≥2. Diese Bedingung ist im Original-LP nicht enthalten. Sie ist bei festem m und entsprechender s-Teilmenge stärker, doch der Zusatz 105/m verschwindet in der asymptotischen Normierung. Darum schneidet sie die reale Gleichheitsecke ab, ohne für sich allein eine größere homogene Steigung zu liefern.

### 5.5 Neuer unabhängiger affiner Schnitt aus dem Diagonalkern

**hergeleitet (Prosa)** — In Charakteristik 2 und bei N>0 gilt sogar

\[
\boxed{\delta_T\le2N-1.}\tag{C10}
\]

Denn C6 liefert δ_T≤dim D_E=3N−dim(E+a₁²E+a₂²E). Hätte die Summe Dimension N, so wäre insbesondere E invariant unter der Diagonalmultiplikation a₁². Nach Erweiterung zu einem algebraisch abgeschlossenen Körper hat deren Einschränkung auf E einen Nichtnulleigenvektor h mit a₁²h=αh. Wähle β mit β²=α. Dann (a₁−β)²h=0 punktweise, also (a₁−β)h=0, da die Koordinaten in einem Körper liegen. Das widerspricht der Grad-eins-Unabhängigkeit auf J⊇E, die nach Körpererweiterung weiterhin gilt (K35a im erweiterten Rahmen; die Ränge ändern sich nicht). Also dim(E+a₁²E+a₂²E)≥N+1 und C10 folgt. Kein Perfektheitsaxiom über dem Ausgangskörper ist nötig.

**hergeleitet (Prosa)** — Kombination von C10 und LPQ ergibt als zusätzliche notwendige Ungleichung auf dem Zweig N>0

\[
\boxed{3n+1\le4B+5v+4\nu+h^*+3D_{EE}.}\tag{C11}
\]

Am S4-Profil mit m=83 ergibt sie 145≤144, also Widerspruch. Dies ist ein vom K39b-Schnitt unabhängiger Gewinn, der auf dem korrigierten Diagonalkern beruht. Auch C11 ist affin, nicht homogen. Für N=0 bleibt δ_T=0 separat. Ich habe keinen zusätzlichen homogenen linearen Schnitt gefunden, der den normalisierten S4-Grenzpunkt nach den Kappen C2 ausschließt; die exakte Relaxation behält diesen Punkt. Eine asymptotische Verbesserung über 402/83 wird deshalb nicht beansprucht.

### 5.6 Rechnerische Kontrolle der LP-Zertifikate

**hergeleitet (Prosa)** — Anstatt den originalen Simplex neu zu starten, habe ich ein unabhängiges, wesentlich kürzeres Zertifikatsprüfskript geschrieben. Es überträgt sämtliche Zeilen von `char2_lp.py`, die angegebenen Primalvektoren und die Multiplikatoren aus `char2_lp.out.txt`. Für jeden Fall prüft es mit `fractions.Fraction` die Nichtnegativität, jede Primalzeile, die Vorzeichen der Dualmultiplikatoren, die komponentenweise Dualungleichung und die Gleichheit von Primal- und Dualwert. Damit hängt das Ergebnis nicht von der Pivotregel oder der Simplex-Implementierung ab. Das Originalskript prüft den Dualrest und die Wertgleichheit, aber nicht ausdrücklich jede primale Zeile; die unabhängige Prüfung ergänzt genau dies. Vollständiger eigener Code und Rohausgabe stehen im Anhang. Der Originalcode wurde gelesen, nicht ausgeführt oder verändert.

| Szenario | x*/m | Steigung | Gegenlesung |
|---|---:|---:|---|
| S0 | 6/25 | 606/125 | Zertifikate stimmen |
| S1 | 6/31 | 150/31 | Zertifikate stimmen |
| S2 | 6/31 | 150/31 | Zertifikate stimmen, aber schwächere Verlustkappe |
| S3 | 6/29 | 702/145 | Zertifikate stimmen, Verlustkappe tatsächlich allgemein in char 2 |
| S4 | 18/83 | 402/83 | Zertifikate stimmen |
| S5 | 18/83 | 402/83 | Zertifikate stimmen |
| S6 | 6/25 | 606/125 | Zertifikate stimmen |
| S7 | 18/83 | 402/83 | Zertifikate stimmen, Zusatzannahme entbehrlich |
| S4 + LPQ + C2 | 18/83 | 402/83 | neues Primalzeugnis, altes Dualzeugnis |
| Kette + LPQ + C2, ohne R43 | 78/373 | 1806/373 | neues Primal- und Dualzeugnis |

## 6. Bilanz und Lean-Bauplan

| Kontrollpunkt | Urteil | Maßgeblicher Befund |
|---|---|---|
| 1 — R43 | trägt | alle Kosten, K′-Zugehörigkeit und Injektivität korrekt; charakteristikfrei |
| 2 — (D) | trägt mit Korrektur | G-Kern allein erlaubt y, vollständiger Zeuge erzwingt y=0; C7 stärker |
| 3 — Einwand gegen frühere Kappen | trägt nicht | rein diagonaler Restkern und alle drei allgemeinen Kappen gelten; s=1/2-Kappen sind profilspezifisch |
| 4 — Q19 | trägt | Paarrang und ν+σ≤g+2d reichen, keine Halbierung |
| 5 — LP | trägt mit Korrektur | acht Optima stimmen; ergänzte Kappen und affine Schnitte; gewichtete Form C1; zusätzliche Route C9 |

**hergeleitet (Prosa)** — Antwort auf die Hauptfrage: Unter den übernommenen Eingängen steht 402m≤83R_K(⟨3,2,m⟩) über jedem Körper. Der kürzeste Weg ist R43 + Q19 + D_EE≤2R + s≤t+B + DIM1/DIM2, gefolgt von der Rangbrücke. C1 gibt dabei mehr als die reine Steigung. In Charakteristik ≠2 bleibt die separat vorhandene Schranke 606/125 stärker. Die korrigierte C2-Abrechnung ergibt 1806/373 auch ohne R43 in Charakteristik 2 und erhält die früheren Kappen für die kleinen Restprofile. Die S4-Gleichheit ist als tatsächliches Profil ausgeschlossen, nicht jedoch als Grenzpunkt der homogenen Relaxation.

**hergeleitet (Prosa)** — Minimaler Lean-Weg zu 402/83: (i) C_T als Bild von T×T definieren und `c_comb_Kprime` zur Injektivität verwenden; (ii) κ als Quotientendimension, am besten mit expliziter Quotientenprojektion und den Schranken κ≤B, κ≤B+D_EE−2t; (iii) C1–C3 des R43-Beweises als Kerne dreier Quotientenabbildungen, C4–C5 als Y-Fehlerkerne und C6–C7 nach linearer Inversion des c-Paars auf C_T als zwei weitere Kerne; (iv) die zwei Liftrechnungen aus §1.2 mit `psi_liftH_eq` und `c_comb_Kprime`; (v) die ganzzahlige Elimination C8/C1, ohne einen Simplex in Lean zu implementieren; (vi) die bereits berichtete Rangbrücke aus Paket 14 und einen neuen charakteristikfreien Satzkopf `402 * m ≤ 83 * tensorRank K 3 2 m`. Die neuen R43-Schritte benötigen keine Charakteristikannahme. Für diesen Weg sind die Dreieckszeugen nicht auf dem kritischen Pfad.

**hergeleitet (Prosa)** — Separater Lean-Weg für C2/C9 und für die Restprofile: Dreieckskoeffizienten explizit in sechs Kopien von E, Zeugenabbildung mit drei Ω-Zeilen und Y-Fehler, Identität C3, der Kernschluss über Z∩K′, dann bei 2=0 die zwei gemischten Lifts (C5–C6). Danach Quotientenabbildung nach Δ(H³) und k+W für C7 sowie Projektion der Diagonalkoeffizienten nach H/W für 2v+B. Die Kappe 2N ist Rang-Nullität auf E². Für C9 genügt die lineare ganzzahlige Elimination, nicht das LP. C10 ist optional und benötigt für die hier gegebene Variante eine zusätzliche Körpererweiterungs-/Eigenwertbrücke.

**offen** — Kein eigener Lean-Lauf, keine Prüfung der tatsächlichen Lean-Satzkörper, keine neue numerische Gegenprobe an echten Verfahren, kein neuer vollständiger Lauf des Restprofilskripts. Die allgemeine Behauptung über die Identität des symmetrischen und des oberen Dreieckszeugen in Charakteristik ≠2 bleibt separat zu klären, ist für 402/83 und für das alte Q18-Budget entbehrlich. Keine neue homogene Schranke oberhalb 402/83. Die zusätzlichen affinen Schnitte und die korrigierte C2-Kette sind Prosa zur Gegenlesung, nicht Einträge in den Projektstand. Nur die vom Auftrag genannten Dateien wurden geöffnet; die in diesen Dateien verlinkten anderen Quellen wurden nicht geöffnet.

## Anhang A — unabhängiger exakter Zertifikatscheck

**hergeleitet (Prosa)** — Vollständiger eigener Prüfcode (Python 3, Standardbibliothek; Aufruf `python /tmp/r43audit/check.py`). Die Zeilennamen a,b,… sind lokale Abkürzungen für die direkt im Code ausgeschriebenen Zeilen. Die Quelle und die beiden neuen Fälle werden im selben Format geprüft. Es wurde kein Simplex aufgerufen. Die rationalen Primal-/Dualwerte sind exakte Zertifikate der genannten Relaxationen, nicht von Verfahren.

```python
from fractions import Fraction as F

# Rows: (kind, rhs, coefficients). Nonnegative variables, m=1.
V = 'v g d e h s n x B R nu eps sig t EE dl'.split()
rows = {}
def add(label, kind='le', rhs=0, **a):
    rows[label] = (kind, F(rhs), [F(a.get(j, 0)) for j in V])
add('D1','eq',x=1,v=-1,g=-1,d=-2,e=-2,h=-1)
add('D2','eq',3,s=5,x=8,g=-10,d=-15,e=-15,h=-5)
add('N','eq',n=1,s=-1,v=-1)
add('a',s=1,t=-1,B=-1)
add('b',t=2,B=-1,EE=-1)
add('c',t=2,B=-1,nu=-2)
add('d',t=2,B=-1,R=-2)
add('e',EE=1,d=-1)
add('f',EE=1,R=-2)
add('g',B=1,R=1,eps=-1,sig=-1)
add('i',eps=1,g=-1,d=-2)
add('j',nu=1,sig=1,g=-1,d=-2)
add('k',nu=1,eps=-1)
add('l',t=1,s=-1)
add('m',t=1,n=-1,B=1)
add('n',B=1,n=-1)
add('r',s=1,B=-3,EE=-3,t=5,nu=-4)
add('r2',s=1,t=-1,B=-3,nu=-4)
add('Q',n=5,B=-6,v=-5,nu=-4,h=-1,EE=-3,dl=-1)
add('Z',dl=1)
add('L1',dl=1,h=-1,v=-1,B=-2)
add('L2',dl=1,h=-1,v=-1,B=-1,t=-1)
add('L3',dl=1,h=-1,v=-1,B=-1)
add('L4',dl=1,v=-2,B=-1)
add('L5',dl=1,n=-2,B=2)
base = 'D1 D2 N a b c d e f g i j k l m n'.split()
r43 = ['r','r2']
# Vertices from char2_lp.out.txt, with common denominators.
def vertex(den, **z):
    return [F(z.get(j,0),den) for j in V]
z0 = vertex(250,d=30,s=144,n=144,x=60,B=105,R=15,eps=60,sig=60,t=39,EE=30)
z1 = vertex(31,d=3,s=18,n=18,x=6,B=12,eps=6,sig=6,t=6)
z2 = z1.copy(); z2[V.index('dl')] = F(18,31)
z3 = vertex(145,d=15,s=84,n=84,x=30,B=60,eps=30,sig=30,t=24,dl=60)
z4 = vertex(83,d=9,s=48,n=48,x=18,B=36,eps=18,sig=18,t=12)
z5 = z4.copy(); z5[V.index('dl')] = F(48,83)
z7 = z4.copy(); z7[V.index('dl')] = F(36,83)
# Positive multipliers for <= rows are subtracted; equality multipliers signed.
def cert(den, **p):
    return {j:F(k,den) for j,k in p.items()}
c0 = cert(25,a=9,f=6,g=12,i=12,j=12,m=9,Q=2,Z=2,D1=9,D2=2,N=1)
c1 = cert(31,a=25,c=5,g=15,i=15,j=15,m=15,D1=15,D2=2,N=-15)
c2 = cert(62,a=20,f=15,g=30,i=30,j=30,m=25,Q=5,L2=5,D1=30,D2=4)
c3 = cert(29,a=11,f=6,g=14,i=14,j=14,m=11,Q=2,L3=2,D1=13,D2=2,N=-1)
c4 = cert(83,a=60,f=15,g=40,i=40,j=40,m=35,r=5,D1=35,D2=6,N=-35)
def dot(a,b):
    return sum(x*y for x,y in zip(a,b))
def feasible(z, labels):
    assert all(x>=0 for x in z)
    for j in labels:
        k,b,a = rows[j]
        assert (dot(a,z)==b if k=='eq' else dot(a,z)<=b), (j,dot(a,z),b)
def check(name, z, extra, c):
    labels=base+extra
    feasible(z,labels)
    comb=[F(0)]*len(V); bound=F(0)
    for j,p in c.items():
        assert j in labels
        k,b,a=rows[j]
        if k=='le':
            assert p>=0
            p=-p
        comb=[x+p*y for x,y in zip(comb,a)]
        bound+=p*b
    slack=[F(j=='x')-a for j,a in zip(V,comb)]
    assert all(x>=0 for x in slack)
    assert bound==z[V.index('x')]
    print(name, 'primal=dual', bound, 'slope', (24+bound)/5,
          'dual_slack', ' '.join(f'{j}:{a}' for j,a in zip(V,slack) if a) or '-')
check('S0',z0,['Q','Z'],c0)
check('S1',z1,[],c1)
check('S2',z2,['Q','L1','L2'],c2)
check('S3',z3,['Q','L3'],c3)
check('S4',z4,r43,c4)
check('S5',z5,r43+['Q','L1','L2'],c4)
check('S6',z0,r43+['Q','Z'],c0)
check('S7',z7,r43+['Q','L3'],c4)
# All three corrected loss caps, original S4 coordinates, adjusted dl.
z8=z4.copy(); z8[V.index('dl')]=F(24,83)
check('S4+Q+corrected caps',z8,r43+['Q','L3','L4','L5'],c4)
# Without R43: all corrected caps. Exact primal point for 78/373.
# common denominator 1865: x=390, d=195, n=s=1080, B=720, R=60, t=360.
z9=vertex(1865,d=195,s=1080,n=1080,x=390,B=720,R=60,eps=390,sig=390,t=360,EE=120,dl=720)
# Obtain certificate directly from the algebraic proof in the text.
# 3Q + 2L3 + L5 + 18(g+i+j) + 9f gives 13n-17v-36g-72d+6nu-5h <= 0.
# Signs/weights in direct dual certificate, denominator 373:
c9=cert(373,Q=30,L3=20,L5=10,g=180,i=180,j=180,f=90,D1=165,D2=26,N=130)
check('no R43 + corrected caps',z9,['Q','L3','L4','L5'],c9)
```

**hergeleitet (Prosa)** — Vollständige Rohausgabe des abschließenden Laufs (Exitcode 0):

```text
S0 primal=dual 6/25 slope 606/125 dual_slack g:1/5 e:48/25 h:17/25 nu:4/25
S1 primal=dual 6/31 slope 150/31 dual_slack g:5/31 e:60/31 h:25/31 R:15/31 nu:5/31
S2 primal=dual 6/31 slope 150/31 dual_slack g:5/31 e:60/31 h:20/31 nu:5/31
S3 primal=dual 6/29 slope 702/145 dual_slack g:5/29 e:56/29 h:19/29 R:2/29 nu:6/29
S4 primal=dual 18/83 slope 402/83 dual_slack g:15/83 e:160/83 h:65/83 R:10/83 nu:20/83
S5 primal=dual 18/83 slope 402/83 dual_slack g:15/83 e:160/83 h:65/83 R:10/83 nu:20/83
S6 primal=dual 6/25 slope 606/125 dual_slack g:1/5 e:48/25 h:17/25 nu:4/25
S7 primal=dual 18/83 slope 402/83 dual_slack g:15/83 e:160/83 h:65/83 R:10/83 nu:20/83
S4+Q+corrected caps primal=dual 18/83 slope 402/83 dual_slack g:15/83 e:160/83 h:65/83 R:10/83 nu:20/83
no R43 + corrected caps primal=dual 78/373 slope 1806/373 dual_slack v:125/373 g:65/373 e:720/373 h:245/373 nu:60/373
```

**offen** — Der Zertifikatscheck überprüft die rationalen LP-Aussagen, nicht die mathematischen Rauminklusionen. Diese sind in §§1–5 separat als Prosa hergeleitet oder als Eingänge aus den zugelassenen Quellen bezeichnet.
