Außerhalb der Stufen, ungeprüft, kein Status.

# A₉, u_Ω = 7: zwei Typ-III-Blöcke und die gemeinsame Defektquadrik

Commit von `main`: `aa1718b944d77af6e5b2eb7abbd81fe33c901a63`.

**hergeleitet (Prosa)** — Die Ω-Eigenvektorbedingungen an Υ und die zwei lokalen Typ-III-Normalformen lassen sich als exakter linearer Verträglichkeitstest formulieren; eine Schranke von höchstens einem Typ-III-Block folgt daraus noch nicht, und die unmittelbare Eliminante in den Normalen hat Grad sieben statt drei. Im geforderten Profil 10×(1,3)+1×(1,4) fallen jedoch die beiden Defektränge ρ=1 und ρ=2 vollständig: Eine gemeinsame Nullstelle der Defektquadrik würde eine gesättigte kollineare Dreierklasse beziehungsweise eine Spektralklasse mit mindestens fünf Stellen erzwingen. Für ρ=3 ergeben sich weitere gemeinsame Dreiecks- und quartische Interpolationsbedingungen, aber der Ausschluss zweier Typ-III-Blöcke bleibt offen; ein genau formulierter hinreichender fehlender Satz steht in §4.

## 0. Lesestand und Eingänge

**übernommen (Quelle)** — Fester Lesestand wie oben. Alle Pfade außer `CLAUDE.md` relativ zu `erkundung/char2-allgemein/`:

| Datei | Blob-SHA | Umfang |
|---|---|---|
| `claude/auftrag-chatgpt-a9-typ3.md` | `bb0825427ac7c5b84793728e78c4c2be14a69cb9` | ganz |
| `CLAUDE.md` | `a50ce44b9114b81d01f26ba003c4298376d18aed` | ganz |
| `claude/chatgpt-a9-saettigung.md` | `026c8970021446e595dd2b32d5dc31be536c565b` | ganz |
| `claude/opus-gegenlesung-a9-saettigung.md` | `e3460f4f98a422318acfa60b88810666c9f07876` | Urteile, Kontrollpunkte und Korrekturen |
| `claude/fable-a9-interpolation.md` | `b8ede3f5482e1b877c857161c2857d42aac18402` | §§2–3 |
| `chatgpt-a9-uomega7-defektgerade.md` | `d4f2451e9edb890d0c46014a56a4eabbe23e25d6` | ganz, insbesondere C7–C17, §4, §6 |

**hergeleitet (Prosa)** — Keine gesperrten Dateien geöffnet, keine weiteren Spektralprofile betrachtet, kein Lean, keine numerische Suche, keine Fremdmodelle oder Subagenten. Die Herleitungen sind symbolisch; kein Repository-Eingriff (die Ablage übernimmt Justus). Ein automatisch bereitgestellter Gesprächskontext zu früheren Projektarbeiten war vorhanden; die mathematischen Eingänge unten stammen aus den genannten Dateien. Die SC/FE-Präsentation und ihre vorgelagerten Aussagen werden übernommen, nicht neu abgesichert. Die neue Rechnung ist unabhängig gegenzulesen.

**übernommen (Quelle)** — Durchgehend Charakteristik 2. Bezeichnungen von SÄ = `chatgpt-a9-saettigung.md`, D = `chatgpt-a9-uomega7-defektgerade.md`. Sei V der 17-dimensionale Präsentationsraum, W=F³⊗F³, V∞=ker π₀ von Dimension acht, B=(π₀,π₀T,π₀N), ker B=Fk. Wir arbeiten in der direkten Zerlegung X_P=P²⊗G_P, P₀=1, G_P⊆(P^[2])^⊥, dim G_P≤2. T und N erhalten jeden Block. A_i=Σ_P P_i pr_P, A₀=I, π_i=π₀A_i. Die Begleitmatrix ist diagonalisierbar mit genau den 34 Y-Stellen als Eigenbasis; ihre endlichen Spektralwerte haben zehnmal Multiplizität drei und einmal Multiplizität vier, jeweils δ_β=1. M(β)=β²I+βT+N. Die gesättigten Klassen sind nach SÄ §1 und Opus' Gegenlesung nichtkollineare Dreiecke, mit einfacher lokaler Vielfachheit und η_i(h_i), η_iT_i(h_i) wie in (S3) (nur die zweite Auswertung ist zwingend nichtnullig).

**übernommen (Quelle)** — Für die zehn Ω-Stellen gelten die kubische Unisolvenz, a_{L,0}=1, ν_L=n_L^[2], q_L=λ_L a_L⊗ν_L, p_L=λ_L b_L⊗ν_L, λ_L≠0, n_L(a_L)=n_L(b_L)=0, a_L,b_L unabhängig. Die drei Pfadvektoren sind z_L=λ_L a_L²⊗ν_L, Tz_L=λ_L(a_L⊗b_L+b_L⊗a_L)⊗ν_L, Nz_L=λ_L b_L²⊗ν_L (D C7–C8). Für jeden gesättigten β gilt χ=χ_β≠0, χ(p_L)=βχ(q_L), sowie (S7)–(S14). Setze g_β=g₁+βg₂; Q bezeichnet den gemeinsamen projektiven Nullort von g₁,g₂ (Punkt bei Rang X₀=2, Gerade bei Rang X₀=1). (S18) verlangt mindestens zwei Typ-III-Zweierblöcke außerhalb Q in beiden Rängen.

## 1. Teilfrage 1: ein globales Υ an zwei Typ-III-Punkten

### 1.1 Was (S5) unmittelbar an Υ erzwingt

**hergeleitet (Prosa)** — Sei P ein Typ-III-Block für eine gesättigte Klasse β, η die linke Nullzeile von M_P(β) und (η,ηT_P) die duale Basis. Schreibe g=g₁(P), h=g₂(P), U=Υ_P|G_P. In den Bezeichnungen von (S5) gilt

\[
 U=\begin{pmatrix}h\beta^2&g+\beta h\\gt+hv&gu+hw\end{pmatrix}.\tag{T1}
\]

Insbesondere in **Charakteristik 2**

\[
 \eta U=h\beta^2\eta+g_\beta(P)\eta T_P.\tag{T2}
\]

Ist g_β(P)≠0, lässt sich ηT_P aus ηU rekonstruieren; ist g_β(P)=0, so ist η eine linke Eigenzeile von U, obwohl sie gerade keine linke Eigenzeile von T_P ist. Dieser zweite Fall ist kein Widerspruch. Außerhalb Q ist U nichtskalar, denn bei h≠0 wäre N_P sonst affin in T_P und bei h=0 wäre T_P skalar. Die Nichtkommutativität zeigt sich in (S5) am Eintrag βt+v≠0 des Kommutators; [T_P,U]=h[T_P,N_P].

**hergeleitet (Prosa)** — Dieselbe Rechnung gilt in der eigenen dualen Basis am zweiten Punkt P′ und für seine eigene gesättigte Klasse β′. Die beiden lokalen Basen dürfen nicht miteinander identifiziert werden. Intrinsisch ist wegen dim G_P=2 die zusätzliche Invarianzbedingung

\[
 P^{[2]}\Upsilon_P=\ell_P P^{[2]},\qquad
 (P')^{[2]}\Upsilon_{P'}=\ell_{P'}(P')^{[2]} .\tag{T3}
\]

Hier sind ℓ_P und ℓ_{P′} zwei Skalare; ihre Gleichheit ist nicht gefordert. (T3) ist eine Identität in der jeweiligen ganzen letzten Dreierkomponente, (T1) nur eine Identität auf dem jeweiligen G_P.

### 1.2 Exakter gemeinsamer linearer Test

**hergeleitet (Prosa)** — Fixiere zunächst die zehn Ω-Rahmen und g₁,g₂ aus Satz A. Setze

\[
 W_q=\langle q_L:L\in\Omega\rangle,\qquad
 Z_{P,P'}=(P\otimes G_P)\oplus(P'\otimes G_{P'}).\tag{T4}
\]

Die zweite Summe ist direkt, da P,P′ verschiedene projektive Punkte sind. dim Z_{P,P′}=4. Weil dim U′=7 und W_q dessen Projektion auf die erste Komponente ist, gilt dim W_q≤7. Die Ω-Gleichungen bestimmen Υ auf W_q, nämlich

\[
 U_q(q_L)=\lambda_L g_1(b_L)\nu_L.\tag{T5}
\]

Die Vorschrift ist genau dann wohldefiniert, wenn jede Relation der q_L auch eine Relation der rechten Seiten ist. Satz B liefert im tatsächlichen Modell diese Wohldefiniertheit. Für ein bloßes Kandidatenmodell ist sie ein eigener Test.

**hergeleitet (Prosa)** — Definiere auf Z_{P,P′} die Abbildung U_Z durch U_Z(P⊗h)=U h und U_Z(P′⊗h′)=U′_loc h′, mit U und U′_loc aus (T1) am jeweiligen Punkt. (Der Index loc unterscheidet den lokalen Endomorphismus vom gepaarten Ω-Raum U′.) Dann existiert eine lineare Abbildung Υ:W→F³, die gleichzeitig (T5) und die beiden lokalen Identitäten erfüllt, genau dann, wenn

\[
 \boxed{\left.U_q\right|_{W_q\cap Z_{P,P'}}=
 \left.U_Z\right|_{W_q\cap Z_{P,P'}}.}\tag{T6}
\]

Notwendigkeit folgt durch Einschränkung. Hinreichend definiert man die Abbildung auf der Summe W_q+Z_{P,P′} durch Addition der beiden Vorschriften und erweitert sie über ein Komplement. Die Werte auf dem Komplement sind frei. Die Invarianz von G_P und G_{P′} ist bereits in U_Z enthalten. Die Zahl der Erweiterungsparameter ist 3(9−dim(W_q+Z_{P,P′})), falls (T6) gilt. Vor den beiden Blockbedingungen besitzen die Ω-Gleichungen allein mindestens sechs Erweiterungsparameter. Diese Aussage gibt keine Freiheit mehr, sobald die weiteren Y-Blöcke und die übrigen Brent-Gleichungen festgelegt sind.

**hergeleitet (Prosa)** — Als explizite Relation für den Test: Ist

\[
 \sum_L r_Lq_L=P\otimes h_0+P'\otimes h_0',
 \quad h_0\in G_P,\ h_0'\in G_{P'},
\]

so muss

\[
 \sum_L r_L\lambda_Lg_1(b_L)\nu_L=Uh_0+U'_{\rm loc}h_0'
\]

gelten. Dies sind gemeinsam zu prüfende lineare Gleichungen, nicht zwei voneinander unabhängige lokale Eigenvektortests. Insbesondere wäre es unzulässig, aus zwei verschiedenen Punkten mit nichtskalarer Einschränkung allein eine Verletzung der zehn Ω-Eigenvektorbedingungen zu folgern. (T6) enthält noch keine Rangschranke für die Zahl dieser Punkte.

### 1.3 Warum der direkte Normalen-Kubiktest hier nicht schließt

**hergeleitet (Prosa)** — Schreibe C(n) für die 3×3-Matrix, deren i-te Spalte Υ_{e_i}n^[2] ist. Ihre Einträge sind quadratische Polynome in n. An jeder Ω-Stelle gilt C(n_L)a_L=g₁(b_L)n_L^[2], n_L(a_L)=0. Also besitzt die Abbildung

\[
 \ker n_L\longrightarrow F^3/Fn_L^{[2]},\quad a\longmapsto C(n_L)a\bmod Fn_L^{[2]}
\]

einen nichtnulligen Kern und damit Rang höchstens eins. Für die Cofaktormatrix cof(C), so dass C u×C v=cof(C)(u×v), folgt

\[
 R_\Upsilon(n_L)=0,\qquad R_\Upsilon(n)=(n^{[2]})^\top\operatorname{cof}(C(n))n.\tag{T7}
\]

Begründung: Für eine Basis a,b von ker n ist a×b proportional n; die drei Spalten n^[2], C(n)a, C(n)b sind abhängig. (T7) ist homogen vom Grad sieben (2+4+1), nicht drei. Im Rang-zwei-Fall von X₀ bestimmen auf einer Rohgeraden, die Q meidet, g₁ und g₂ den Vektor b aus g₂(b)=g₁(a) und g₁(b) eindeutig. Die Bedingung, dass b von a unabhängig ist, bleibt dabei zusätzlich nötig. Für eine durch Q gehende Gerade oder Rang X₀=1 gilt diese Eindeutigkeit nicht.

**hergeleitet (Prosa)** — Der Unterschied zu (S10)–(S12) ist wesentlich: Dort tritt die Kubik n×χ^{n^[2]} mit konstantem χ auf, deren Wert sich durch die Relation χ(p)=βχ(q) ausdrückt. In (T7) ist die gesuchte Eigenrichtung a_L gerade nicht als lineare Funktion von n_L gegeben. Die Existenz einer Richtung in ker n ergibt eine Determinante höheren Grades. Kubische Unisolvenz macht die Auswertung von Kubiken injektiv, nicht diejenige von Septiken. Eine Reduktion von (T7) zu einer nichttrivialen Kubik durch (T1), (T3) und Satz A habe ich nicht gefunden. Dies ist die konkrete Lücke des direkten Eliminationswegs, keine Behauptung, dass ein solcher Kubiktest unmöglich wäre.

**offen** — Teilfrage 1 schließt nicht. Der lineare Test (T6) und die Eliminante (T7) sind notwendige, bzw. (T6) für die isolierte Erweiterungsaufgabe notwendige und hinreichende Bedingungen. Sie berücksichtigen noch nicht die gemeinsame Nichtinzidenz und den Rang sieben sämtlicher Ω-Paare in einer vollständigen Realisierung. Daher weiter mit Teilfrage 2 nach der Abbruchregel.

## 2. Teilfrage 2: Defektquadrik und Spektralprofil

### 2.1 Die beiden kleinen Defektränge fallen

**übernommen (Quelle)** — D C12–C16: Schreibe K=supp k, D⁺=⟨k,Tk,Nk⟩, ρ=dim D⁺. K umfasst mindestens drei Punkte. Bei ρ≥2 sind mindestens vier nötig; falls |K|≤4, liegt K auf einer Geraden. D §4.1–4.2 schließt für ρ=2 sowohl den Fall ohne gemeinsame projektive Nullstelle von K₂(x,y)=x²k+xyTk+y²Nk als auch den kollinearen Fall aus. Somit braucht ρ=2 mindestens fünf Trägerpunkte und eine gemeinsame Nullstelle. Diese beiden früheren Ausschlüsse werden hier benutzt, nicht wiederholt. Bei ρ=1 hat K₂ zwei verschiedene endliche F-rationale Nullstellen (monisches quadratisches Polynom; Diagonalisierbarkeit der Begleitmatrix auf Fk⊕Fk); bei ρ=3 hat K₂ keine gemeinsame projektive Nullstelle. Für eine defekte Gerade gilt K∩L=∅. Es gibt mindestens eine defekte Gerade.

**hergeleitet (Prosa)** — Neues Spektralträgerlemma: Ist K₂(β,1)=0, dann gilt für jeden Punkt P∈K

\[
 M_P(\beta)k_P=0,\qquad k_P\ne0.\tag{T8}
\]

Denn T,N sind blocktreu. Die lokale Begleitmatrix besitzt folglich mindestens eine β-Stelle an P; in der Eigenbasis zählen diese an verschiedenen Punkten getrennt. Damit gilt

\[
 m_\beta\ge |K|.\tag{T9}
\]

Ist β eine gesättigte Dreierklasse, so ist K eine Teilmenge ihres nichtkollinearen Dreiecks. Das Lemma benutzt keine Aussage über Υ und keine Gleichheit von rechten und linken Eigenvektoren. Es gilt für jeden gemeinsamen Nullstellenwert von K₂. Der Fernpunkt (1:0) ist wegen k≠0 keine Nullstelle.

**hergeleitet (Prosa)** — **Ausschluss ρ=1.** Seien β,γ die beiden verschiedenen Wurzeln. Beide gehören durch (T8) zum tatsächlichen Spektrum. Von den elf Klassen hat nur eine vier Stellen; daher ist mindestens eine der beiden Klassen gesättigt mit drei Stellen. (T9) und |K|≥3 erzwingen |K|=3. Nach D C16 ist K dann kollinear. Nach (S1) bildet die gesättigte Klasse, welche alle drei K-Punkte enthalten muss, aber ein nichtkollineares Dreieck. Widerspruch. Man benötigt hier weder Markierungszählung für den Mehrfachdefekt noch eine Annahme an die Zahl der Typ-III-Blöcke.

**hergeleitet (Prosa)** — **Ausschluss ρ=2.** Nach den übernommenen Ausschlüssen aus D §4 besitzt K₂ einen gemeinsamen Nullstellenwert β und |K|≥5. (T9) liefert m_β≥5, während jede der elf Klassen höchstens vier Stellen trägt. Widerspruch. Auch dieser Schluss benötigt keine Skalarannahme an Υ.

**hergeleitet (Prosa)** — Somit gilt unter den Eingängen des Auftrags im einzigen untersuchten Spektralprofil für beide Ränge von X₀ zwingend

\[
 \boxed{\rho=3,\quad |K|\ge5,\quad K\text{ nichtkollinear}.}\tag{T10}
\]

Insbesondere ist k,Tk,Nk linear unabhängig. D C13 und die dortige Tabelle geben jetzt für jede defekte Gerade: regulär, keine Markierung und kein Zweierblock auf ihr. Jeder Y-Zweierblock meidet also sämtliche defekten Geraden (unabhängig davon, ob er zu K gehört). Dieser Ausschluss von ρ=1,2 gilt nur für das vorgegebene Spektralprofil und die übernommenen D-Eingänge; er ist keine allgemeine Aussage über u_Ω=7.

### 2.2 Gemeinsame Dreieckskomponenten im Restfall ρ=3

**hergeleitet (Prosa)** — Fixiere ein gesättigtes Dreieck P₁,P₂,P₃ mit Korangform χ, dualen Zeilen D_i und η_i=χ_{P_i}|G_{P_i}. Setze u_i=η_i(k_i), v_i=η_i(T_i k_i), w_i=η_i(N_i k_i). Für diese fest gewählte Klasse ist in **Charakteristik 2**

\[
 w_i=\beta^2u_i+\beta v_i,\qquad
 \sum_i u_i=\sum_i v_i=\sum_i w_i=0.\tag{T11}
\]

Die erste Identität folgt aus η_iM_i(β)=0, die Summen aus Bk=0 und dem Träger von χ. Aus (S14) folgen für sämtliche L, mit d_L=χ(q_L),

\[
 \begin{aligned}
 n_L(P_i)D_i(a_L)d_L&=s_Lu_i,\\
 n_L(P_i)D_i(b_L)d_L&=s_L(v_i+\beta u_i),\\
 n_L(P_i)D_i(b_L+\beta a_L)d_L&=s_Lv_i .
 \end{aligned}\tag{T12}
\]

Die dritte Gleichung von (S14) liefert hier keine weitere unabhängige skalare Bedingung; sie folgt durch (T11) aus den ersten beiden. Dies gilt auch bei β=0 (nicht durch β dividieren).

**hergeleitet (Prosa)** — Hat ein Typ-III-Punkt dieses Dreiecks k_i≠0, so sind (u_i,v_i) nicht beide null, denn (η_i,η_iT_i) ist eine Basis. Damit ist jede defekte Gerade aktiv für diese Klasse (sonst würde (T12) mit s_L≠0 beide Werte null machen). Allgemeiner: Sobald irgendein u_i oder v_i nichtnullig ist, sind alle defekten Geraden für χ aktiv.

**hergeleitet (Prosa)** — Der umgekehrte Fall hat eine scharfe geometrische Restriktion. Sind alle u_i,v_i null (insbesondere wenn eine defekte Gerade inaktiv ist), müssen für jede aktive Ω-Gerade a_L und b_L im Spann derjenigen Dreieckspunkte liegen, die auf L liegen. Wegen ihrer Unabhängigkeit ist L eine Dreiecksseite. Es gibt dann höchstens drei aktive L. Die Ränge eins und zwei von χ sind ausgeschlossen: Rang eins liefert mindestens fünf aktive nach (S10)(ii); bei Rang zwei gilt C_χ(n)=0 genau dann, wenn χ^{n^[2]}=0 oder χ^{n^[2]} proportional zu n ist. Im zweiten Fall liegt [n] in der projektiven Bildgeraden von χ (höchstens vier der zehn Normalen), im ersten Fall gibt es über dem algebraischen Abschluss höchstens einen projektiven Punkt (der Frobenius-Urbildkern). Also hat auch Rang zwei mindestens fünf aktive L. Bei Rang drei spannen die Werte der Kubik nach (S10)(i) F³; es müssen folglich genau drei aktive L vorhanden sein, und dies sind alle drei Dreiecksseiten. Dieser Schluss benutzt Charakteristik 2 bei den Frobeniusquadraten und keine Perfektheit des Grundkörpers.

**hergeleitet (Prosa)** — Für ein Dreieck mit Typ-III-Punkt in K müssen mindestens zwei seiner Punkte zu K gehören. Wäre genau einer in K, würden die Summen in (T11) u_i=v_i=0 erzwingen. Sind genau zwei in K und der dritte ist P_j∉K, muss jede defekte Gerade durch P_j gehen: sie ist aktiv, meidet die beiden K-Punkte, und wenn sie auch P_j miede, ergäbe (T12) D_j(a_L)=D_j(b_L)=0. Dann wäre L die Gerade durch die beiden K-Punkte, ein Widerspruch. Im Restfall (T10) ist P_j dabei zwingend ein Einerblock, weil kein Zweierblock auf einer defekten Geraden liegt. Insbesondere gilt:

\[
 \boxed{\begin{array}{l}
 \text{Sind die defekten Geraden nicht konkurrent, dann liegt jedes}\
 \text{gesättigte Dreieck mit einem Typ-III-Punkt in K vollständig in K.}
 \end{array}}\tag{T13}
\]

Sind sie konkurrent, ist der dritte Punkt eines solchen gemischten Dreiecks ihr gemeinsamer Schnittpunkt (bei mindestens zwei verschiedenen Defektgeraden). Kubische Unisolvenz erlaubt höchstens vier Geraden durch einen Punkt. Es folgt daraus noch keine obere Schranke von eins für die Anzahl der Typ-III-Blöcke.

### 2.3 Ein quadratischer Test bei Dreiecken ganz in K

**hergeleitet (Prosa)** — Für ein solches Dreieck mit nichtnulligem (u,v) ist jede defekte Gerade aktiv und meidet sämtliche P_i. Für sie liefert Satz A zusammen mit (T12) nach Division durch s_L

\[
 \sum_{i=1}^3\frac{A_i^\beta}{n_L(P_i)}=0,
 \qquad A_i^\beta=g_\beta(P_i)u_i+g_2(P_i)v_i.\tag{T14}
\]

Hier sind A_i^β Skalare, nicht die Blockoperatoren A_i. Also verschwindet die ternäre Quadrik

\[
 H_\beta(n)=\sum_i A_i^\beta\prod_{j\ne i}n(P_j)\tag{T15}
\]

an allen defekten Normalen. Ist H_β identisch null, sind die drei Koeffizienten A_i^β=0, weil P₁,P₂,P₃ eine Basis sind. Dies folgt z.B. wenn die Vektoren (1/n_L(P_i))_{i=1}^3 über alle defekten L den Rang drei haben. Auch mindestens acht defekte Geraden erzwingen H_β=0: Eine nichtnullige Quadrik durch acht der zehn Normalen würde nach Multiplikation mit einer Linearform durch die beiden übrigen eine nichtnullige Kubik durch alle zehn liefern. Bei weniger Geraden ist der Rangtest weiterhin anwendbar, aber der Schluss folgt nicht aus der Anzahl allein.

**hergeleitet (Prosa)** — Vergleich mit Υ: Kontrahiert man Υ auf die erste Komponente des symmetrischen Tensors z_L mittels der linearen Abbildung L_Υ:P²⊗h↦P⊗Υ_Ph, so gilt nach (S0) χ(L_Υ(z_L))=g₁(b_L)d_L. Andererseits ist der Blockausdruck für eine defekte L, die das ganze Dreieck meidet,

\[
 s_L\sum_i\frac{g_1(P_i)v_i+g_2(P_i)w_i}{n_L(P_i)}=g_1(b_L)d_L.
\]

Einsetzen von (T11) und (T12) macht dies zu β mal (T14), in **Charakteristik 2**. Diese spezielle Kontraktion der Ω-Eigenbedingung liefert also keinen zweiten unabhängigen Test. Insbesondere darf man hier nicht aus T1 und S14 zwei unabhängige Quadriken zählen. Die vollständige vektorwertige Ω-Eigenbedingung bleibt natürlich bestehen.

## 3. Gemeinsame quartische Interpolation aller Dreiecke

**hergeleitet (Prosa)** — Normiere n_L=a_L×b_L; wegen Charakteristik 2 sind die Vorzeichen der Kreuzproduktmatrix plus. Bei Wechsel von einer vorherigen Normalennormierung sind λ_L und s_L entsprechend anzupassen (ν_L=n_L^[2]); in den folgenden Formeln bezeichnet λ_L den Koeffizienten bei dieser Normierung. Sei alt(n) der symmetrische Tensor mit Diagonale null und gemischten Einträgen alt(n)_{12}=n₀, alt(n)_{02}=n₁, alt(n)_{01}=n₂. Setze

\[
 W_3(n)=\operatorname{alt}(n)\otimes n^{[2]},\quad
 F_4(n)=A_n W_3(n),\quad A_n=\sum_i n_i A_i .\tag{T16}
\]

W_3(n) liegt in V nach C7. Für n_L gilt Tz_L=λ_L W_3(n_L). Wegen A_{n_L}Tz_L=s_LT k folgt

\[
 \boxed{F_4(n_L)=\sigma_L Tk,\qquad \sigma_L=s_L/\lambda_L.}\tag{T17}
\]

Die σ_L sind für alle Dreiecke und alle Blöcke dieselben. Nichtdefekte L haben σ_L=0. Diese Identität ist nicht bloß eine skalare Konsequenz von S14, sondern die ganze mittlere Blockgleichung von C12 in polynomialer Form.

**hergeleitet (Prosa)** — Die neun Koordinaten von W_3(n) in der natürlichen Basis des diagonalfreien symmetrischen Tensorraums sind die neun verschiedenen Monome n_i n_j², also genau die ternären Kubikmonome außer n₀n₁n₂. Daher spannen W_3(n_L) wegen kubischer Unisolvenz den gesamten neun-dimensionalen diagonalfreien Raum in V. Die zehn Tz_L haben genau eine lineare Relation (λ_L≠0). Bezeichne mit α_L die eindeutigen Gewichte der Koeffizientenfunktional-Auswertung des Monoms n₀n₁n₂ in der Kubikinterpolation, d.h. [n₀n₁n₂]f=Σ_Lα_L f(n_L). Dann gilt Σ_Lα_L W_3(n_L)=0, und Σ_L(α_L/λ_L)Tz_L=0. Nicht alle einzelnen α_L müssen nichtnullig sein.

**hergeleitet (Prosa)** — Für jeden P sei R_P(n)=pr_P W_3(n), in der Identifikation X_P≅G_P. (T17) ergibt die gemeinsame Bedingung

\[
 n_L(P)R_P(n_L)=\sigma_L T_Pk_P.\tag{T18}
\]

Für alle L, die P meiden, ist R_P(n_L) damit explizit vorgegeben. Die restlichen Werte (höchstens vier) sind auf Inzidenzstellen konzentriert und müssen der einzigen Kubikrelation genügen:

\[
 \sum_{L:P\in L}\alpha_L R_P(n_L)=
 T_Pk_P\sum_{L:P\notin L}\frac{\alpha_L\sigma_L}{n_L(P)}.\tag{T19}
\]

Plus statt Minus gilt hier in Charakteristik 2. Für jede lineare Form η auf G_P mit η(T_Pk_P)=0 ist die kubische Funktion ηR_P an allen nichtinzidenten Normalen null. Liegt P beispielsweise auf genau einer der zehn Rohgeraden L₀ mit α_{L₀}≠0, verschwindet sie auch dort nach (T19) und damit identisch nach Unisolvenz. In diesem Sonderfall hat die Projektion des gesamten diagonalfreien Raums nach G_P Bild in F T_Pk_P. Für einen Zweierblock wäre eine zusätzliche Aussage über die Surjektivität gerade dieser Projektion nötig, um dies zum Widerspruch zu machen; die Spannbedingung für z_L-Projektionen aus D §6 ist nicht automatisch dieselbe Aussage über Tz_L.

**hergeleitet (Prosa)** — Auf Dreiecksebene ist (T18) genau der folgende gemeinsame quartische Test. Schreibe C_χ(n)=n×χ^{n^[2]} wie in (S9) und

\[
 f_{\beta i}(n)=n(P_i)D_i(C_{\chi_\beta}(n)).\tag{T20}
\]

Dann gilt für alle zehn gesättigten β, für i=1,2,3 und alle zehn L

\[
 f_{\beta i}(n_L)=\sigma_L v_i.\tag{T21}
\]

Denn C_χ(n_L)=(d_L/λ_L)(b_L+βa_L), und (T12) liefert (T21). Die Auswertungsvektoren sämtlicher dreißig Quartiken f_{βi} liegen somit in derselben höchstens eindimensionalen Geraden F(σ_L)_L; sie sind nicht pro Dreieck frei. Schon die Summe Σ_i f_{βi}=n(C_χ(n))=0 gilt identisch und liefert keinen neuen Ranggewinn.

**hergeleitet (Prosa)** — Sei S_d der Raum homogener ternärer Polynome vom Grad d. Der Auswertungsoperator ev₄:S₄→F^{10} ist surjektiv und sein Kern hat Dimension fünf. Zum Nachweis darf man den Körper erweitern und eine Linearform l wählen, die an keiner der zehn Normalen verschwindet: Auf lS₃ ist ev₄ dann das Produkt der bijektiven Kubikauswertung und einer invertierbaren Diagonalmatrix. Ränge bleiben bei Körpererweiterung gleich. Damit folgt aus (T21)

\[
 \dim\langle f_{\beta i}:\beta\text{ gesättigt},\ i=1,2,3\rangle\le6.\tag{T22}
\]

Dies ist eine echte globale Kopplung aller Dreiecke und nicht eine Addition ihrer lokalen Rangtests. Die Schranke sechs ist 1+dim ker ev₄; die kubische Unisolvenz erlaubt keinesfalls, die fünf Kerndimensionen der Quartikauswertung stillschweigend zu streichen.

**hergeleitet (Prosa)** — Stärker auf dem ganzen Blockraum: F_4(n)∈V∞ identisch, da π₀ A_n W_3=π_n W_3=0 (Kontraktion von alt(n) mit n ergibt in Charakteristik 2 null). Sei C₄⊆V∞ der Spann der fünfzehn Koeffizientenvektoren des Vektorpolynoms F_4. Für jede lineare Form ℓ auf V∞ liegt ℓ∘F_4 in S₄ und seine Auswertungen sind nach (T17) proportional zu σ. Der Rang der Abbildung ℓ↦ℓ∘F_4 ist gerade dim C₄ (Transposition der Koeffizientenmatrix). Also

\[
 \boxed{\dim C_4\le6,\qquad \dim(V_\infty/C_4)\ge2.}\tag{T23}
\]

Im Restfall ρ=3 ist Tk≠0, σ nichtnullig, so dass die Auswertungsgerade tatsächlich Dimension eins hat. (T23) gilt bereits unabhängig von der Anzahl der Typ-III-Blöcke, sobald die Defektgleichungen erfüllt sind. Für eine feste Blockzerlegung ist C₄ durch (T16) rein linear-algebraisch berechenbar, ohne die unbekannten Ω-Rohrahmen oder die Spektralwerte zu parametrisieren. Das macht (T23) zu einem ergänzenden Test für künftige Herleitungen.

## 4. Restfrage und Abbruch

**hergeleitet (Prosa)** — Der Rest ist kleiner als in SÄ §5: Neben (S18), (T1)–(T6), den vollständigen Ω-Eigenvektorbedingungen und (S20) müssen (T10)–(T23) gelten. Insbesondere sind ρ=1 und ρ=2 ausgeschieden, sämtliche defekten Geraden sind unmarkiert, alle Zweierblöcke liegen außerhalb ihrer Vereinigung, und ein gesättigtes Dreieck mit Typ-III-Punkt im Träger K unterliegt der zusätzlichen Dreiecksträgerbedingung (T13). Bei einem Typ-III-Punkt in K ist jede defekte Gerade für seine Korangform aktiv. Bei einer Korangform mit einer inaktiven defekten Gerade dagegen ist χ invertierbar und genau die drei Dreiecksseiten sind aktiv.

**offen** — Der präzise noch fehlende Satz für den hier gefundenen quartischen Weg wäre folgende bedingte untere Schranke: *In der A₉-Präsentation mit dem Spektralprofil 10×(1,3)+1×(1,4), ρ=3, und den aus Satz A/B, S1–S13 sowie T6, T10–T15 folgenden Rahmen- und Blockbedingungen erzwingt die Existenz zweier Typ-III-Zweierblöcke außerhalb Q, dass der Koeffizientenspann C₄ von A_n(alt(n)⊗n^[2]) mindestens Dimension sieben hat.* Zusammen mit (T23) würde dieser Satz sofort die gewünschte Kappe von eins liefern. Alternativ genügte bereits ein unterer Rang von sieben für den gemeinsamen Raum der f_{βi} in (T22). Das sind hinreichende Ziele, keine als gültig vorausgesetzten Hilfssätze. Die untere Schranke müsste insbesondere aus der direkten Blockzerlegung und den gemeinsamen Einschränkungen an Υ beziehungsweise an χ hergeleitet werden; sie folgt nicht allein aus dem Grad oder der Unisolvenz. Ich habe sie nicht herleiten können. Auch der Fall von Typ-III-Blöcken außerhalb K wird durch (T13) nicht erledigt. Ein Gegenmodell zum Auftrag wird nicht beansprucht.

**offen** — Teilfrage 1 liefert den Verträglichkeitstest, aber nicht die Obergrenze; Teilfrage 2 schließt zwei der drei Defektränge aus und liefert im verbleibenden Rang zusätzliche notwendige gemeinsame Bedingungen, aber ebenfalls noch nicht die Obergrenze. Nach der Abbruchregel endet der Auftrag hier. Keine Untersuchung anderer Spektralprofile.
