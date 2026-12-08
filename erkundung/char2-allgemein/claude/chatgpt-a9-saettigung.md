Außerhalb der Stufen, ungeprüft, kein Status.

# A₉, u_Ω=7, Charakteristik 2: gesättigte Spektralklassen

**Commit von main:** `679dcd966714159110fb8bdba78120c84516019e`.

**hergeleitet (Prosa)** — Eine gesättigte Klasse mit δ_β=1 besitzt eine Dreiecksnormform mit eindeutig bestimmten Ausgabevektoren, drei expliziten lokalen Operatortypen und einer zusätzlichen kubischen Rahmenbedingung; insbesondere ist bei drei gemeinsamen linken Eigenzeilen der Rang ihrer Korangform χ mindestens zwei. Für das Profil 10×(1,3)+1×(1,4) und Rang X₀=2 folgt, dass mindestens fünf der zehn gesättigten Klassen außerhalb des gemeinsamen Nullpunkts von g₁,g₂ eine nichtgemeinsame linke Eigenzeile haben (mindestens sechs, falls dieser Punkt kein Y-Blockpunkt ist), und damit mindestens zwei dortige Zweierblöcke nichtkommutierende T_P,N_P und nichtskalare Einschränkungen von Υ_P besitzen müssen. Der skalare Υ-Fall fällt somit vollständig, auch bei Rang X₀=1, während die gekoppelte Realisierbarkeit des verbleibenden nichtskalaren Profils offen bleibt.

## 0. Lesestand und Rahmen

**übernommen (Quelle)** — Gelesen auf dem oben genannten festen Commit:

| Datei (Pfade unter `erkundung/char2-allgemein/`, außer CLAUDE.md) | Blob-SHA |
|---|---|
| `claude/auftrag-chatgpt-a9-saettigung.md` | `3817a1f80a51422c56fea5384a3cbe9389bb3789` |
| `CLAUDE.md` (Repo-Wurzel) | `a50ce44b9114b81d01f26ba003c4298376d18aed` |
| `claude/chatgpt-gegenlesung-fable-a9.md` (ganz, einschließlich Anhang) | `5e6a84342bad7e80c04e8821693cb99d847af1b2` |
| `claude/fable-a9-interpolation.md` (§1–5, mit Einleitung) | `b8ede3f5482e1b877c857161c2857d42aac18402` |
| `chatgpt-a9-uomega7-defektgerade.md` (für C2–C7, C12–C16 und die Defektfolgen) | `d4f2451e9edb890d0c46014a56a4eabbe23e25d6` |

**hergeleitet (Prosa)** — Nur diese Dateien wurden aus dem Repo abgerufen. Keine gesperrte Datei geöffnet, keine Repository-Änderung, kein Lean und keine Computersuche; alle neuen Schlüsse sind symbolische Rechnungen. Automatisch eingeblendeter Gesprächskontext zu früheren Arbeiten war vorhanden, wurde aber nicht als zusätzlicher mathematischer Eingang benutzt. Die SC/FE-Präsentation wird im gemeinsamen Rahmen übernommen, nicht neu hergeleitet.

**übernommen (Quelle)** — Schreibe V=𝒱, W=F³⊗F³, dim V=17, dim W=9, π₀:V→W surjektiv, V_∞=ker π₀, B=(π₀,π₀T,π₀N), ker B=Fk. Jeder Y-Block hat die Form X_P=P²⊗G_P, P₀=1, G_P⊆(P^[2])^⊥ von Dimension eins oder zwei. Die Begleitmatrix auf V² hat die Basis (z_s,β_s z_s) der 34 Y-Stellen. Die Operatoren T,N sind blocktreu. Für eine Ω-Stelle L gelten mit ν_L=n_L^[2]:

\[
 q_L=\lambda_L a_L\otimes\nu_L,\qquad p_L=\lambda_L b_L\otimes\nu_L,
 \qquad \lambda_L\ne0,\quad L=\mathbb P\langle a_L,b_L\rangle,
\]
\[
 Bv_L=(0,q_L,p_L),\quad B\hat z_L=(q_L,p_L,0),\quad
 U'=\langle(q_L,p_L):L\in\Omega\rangle,\quad\dim U'=7.
\]

Die zehn verschiedenen Normalen n_L sind kubisch unisolvent. Satz A gibt g₁,g₂, nicht beide null, mit g₁(a_L)+g₂(b_L)=0. Satz B gibt Υ:W→F³ und

\[
 g_1(P)T_P+g_2(P)N_P=\Upsilon_P|_{G_P},\qquad
 \Upsilon_{a_L}\nu_L=g_1(b_L)\nu_L.\tag{S0}
\]

**übernommen (Quelle)** — Setze M(x,y)=x²I+xyT+y²N, E_β=ker M(β,1), H_β=(im π₀M(β,1))^⊥. Dann gelten (G2)–(G6) der Gegenlesung: Σδ_β=11, m_β≥3δ_β, Σ(m_β−3δ_β)=1, (U')^⊥=⊕_β{(βχ,χ):χ∈H_β}. Bei Sättigung ist der Ausgabespan exakt F³⊗H_β. Alle Rechnungen ab hier stehen in Charakteristik 2; die besonders wesentlichen Stellen sind zusätzlich markiert.

## 1. Teilfrage 1: Dreiecksnormform

### 1.1 Die drei Stellen und ihre Ausgabevektoren

**hergeleitet (Prosa)** — Fixiere δ_β=1, m_β=3 und einen Erzeuger χ=χ_β≠0 von H_β. Schreibe χ_P(h)=χ(P⊗h) und

\[
 c_s=\chi(\beta q_s+p_s),\qquad s\in Y_\beta.
\]

Nach (G4) gilt für jedes u∈F³

\[
 u\otimes\chi=\sum_{s\in Y_\beta}P_s(u)c_s\Gamma_s.\tag{S1}
\]

Hier und unten bezeichnet P_s(u) die Paarung zwischen linkem Erstfaktor und Eingabespalte; P_s als Punkt wird daneben als Spaltenvektor geschrieben. Da der Rang der linken Abbildung drei ist, sind alle c_s≠0 und die drei P_s linear unabhängig. Insbesondere liegen sie an drei verschiedenen, nichtkollinearen Blockpunkten P₁,P₂,P₃; die lokale β-Vielfachheit an jedem ist eins. Sei D_i die zu P_i duale Basis (D_i(P_j)=δ_ij), zugleich in (S1) als Ausgabespaltenvektor mittels derselben Paarung gelesen. Dann ist zwingend

\[
 \boxed{\Gamma_i=c_i^{-1}D_i\otimes\chi.}\tag{S2}
\]

**hergeleitet (Prosa)** — (G7) ist nun exakt die Entwicklung von g_β=g₁+βg₂ in der dualen Dreiecksbasis: g_β=Σ_i g_β(P_i)D_i. Ein einzelner Koeffizient darf null sein. Bei Rang X₀=2 ist g_β nichtnullig; höchstens zwei der drei Koeffizienten sind null. Es wäre falsch, aus (G7) für sich schon eine weitere Inzidenz oder Nichtnulligkeit aller g_β(P_i) zu folgern.

### 1.2 Die lokale linke Nullzeile

**hergeleitet (Prosa)** — Identifiziere X_P mit G_P. Für eine β-Stelle am Punkt P_i schreibe z_i=P_i²⊗h_i, h_i≠0. Aus der Y-Präsentation folgt (Charakteristik 2)

\[
 q_i=P_i\otimes h_i,\quad p_i=P_i\otimes(\beta I+T_{P_i})h_i,\quad
 (\beta^2 I+\beta T_{P_i}+N_{P_i})h_i=0.
\]

Setze η_i=χ_{P_i}|_{G_{P_i}}. Da χπ₀M(β,1)=0 und π₀ auf X_P als h↦P⊗h wirkt, gilt an jedem Block

\[
 \chi_P|_{G_P}\,M_P(\beta,1)=0.
\]

Außerhalb des Dreiecks ist M_P(β,1) invertierbar, also χ_P|_{G_P}=0. Innerhalb ist die linke Nullität eins. Ferner (Charakteristik 2)

\[
 c_i=\eta_iT_{P_i}h_i\ne0.\tag{S3}
\]

**hergeleitet (Prosa)** — Daher ist η_i eine Erzeugerin der lokalen linken Nullzeile. Nenne sie *gemeinsam*, falls η_i T_P=t_iη_i für einen Skalar t_i; dann folgt aus der Nullzeilengleichung automatisch η_i N_P=(β²+βt_i)η_i. Diese Terminologie betrifft linke, nicht rechte Eigenvektoren. Es gibt im Folgenden keinen allgemeinen Übergang von diagonalisierbarer Begleitmatrix zu gemeinsam diagonalisierbaren T,N.

### 1.3 Vollständige lokale Operatortypen an einer einfachen β-Stelle

**hergeleitet (Prosa)** — Für alle drei Typen gilt U_i:=Υ_{P_i}|_{G_{P_i}}=g₁(P_i)T_i+g₂(P_i)N_i. Die Erweiterung auf F³ muss G_{P_i} erhalten. An einem Zweierblock ist deshalb P_i^[2] linke Eigenzeile von Υ_{P_i}. Die folgenden Matrizen beschreiben T_i,N_i auf G_{P_i}; eine Änderung der Basis dort verändert weder P_i noch χ.

**Typ I (Einerblock).** T_i=t_i I, N_i=βγ_i I mit t_i=β+γ_i≠0 und γ_i∈F, γ_i≠β. Die zweite Wurzel ist eine tatsächliche Y-Stelle am selben Punkt. η_i(h_i)≠0. Es gilt

\[
 U_i=((\beta+\gamma_i)g_1(P_i)+\beta\gamma_i g_2(P_i))I.
\]

**Typ II (Zweierblock, gemeinsame linke Zeile).** Aus (S3) folgt t_i≠0 und η_i(h_i)≠0. Wähle die erste Basisrichtung als h_i/η_i(h_i), die zweite in ker η_i. Mit γ=β+t, t≠0, erhält man (Charakteristik 2)

\[
 T_i=\begin{pmatrix}t&0\\r&s\end{pmatrix},\qquad
 N_i=\begin{pmatrix}\beta\gamma&0\\\beta r&n\end{pmatrix},\qquad
 \eta_i=(1,0).\tag{S4}
\]

Dabei ist β eine einfache Nullstelle des Determinantenpolynoms, also ist β keine Nullstelle von Q(X)=X²+sX+n. Q zerfällt in zwei verschiedene F-rationale Nullstellen. Falls γ ebenfalls Nullstelle von Q ist, muss r=0 gelten: M_i(γ,1) muss dann wegen der zweifachen semisimplen Eigenwertvielfachheit Null sein, insbesondere ist (β+γ)r=0. Umgekehrt geben diese Bedingungen die diagonalisierbare Begleitmatrix (entweder vier einfache Wurzeln oder an der gemeinsamen Wurzel zweidimensionaler Nullraum). Der lokale Partner γ ist immer vorhanden, auch wenn r≠0 und h_i kein gemeinsamer rechter Eigenvektor ist.

**Typ III (Zweierblock, nichtgemeinsame linke Zeile).** Wähle (η_i,η_i T_i) als duale Basis. Dann (Charakteristik 2)

\[
 T_i=\begin{pmatrix}0&1\\t&u\end{pmatrix},\qquad
 N_i=\begin{pmatrix}\beta^2&\beta\\v&w\end{pmatrix},\qquad h_i=(a,c_i)^T,
\]
\[
 (\beta t+v)a+(\beta^2+\beta u+w)c_i=0,\qquad
 c_i\ne0,\quad \beta t+v\ne0.\tag{S5}
\]

Die letzte Nichtnulligkeit folgt aus dem Rang eins von M_i(β,1) und c_i≠0. Die Determinante ist

\[
 \det M_i(X,1)=(X+\beta)\big[(X+\beta)(X^2+uX+w)+tX+v\big].\tag{S6}
\]

Der kubische Faktor muss drei verschiedene F-rationale Wurzeln haben, sämtlich ungleich β. Tatsächlich ist sein Wert bei β gleich βt+v≠0; an jeder anderen Wurzel hat M_i(X,1) wegen seines Eintrags X+β Rang mindestens eins. Eine mehrfache andere Wurzel wäre daher nicht semisimpel. Umgekehrt genügt die angegebene Zerfällung für die Begleitmatrix. Der Typ III ist nichtkommutierend: Wenn T_i,N_i kommutierten, wäre die eindimensionale linke Nullzeile von M_i(β,1) unter T_i invariant.

**hergeleitet (Prosa)** — Damit ist die lokale Operatorfrage parametrisiert, nicht nur durch eine Rangungleichung ersetzt. Für ein vorgegebenes Dreieck und χ müssen die η_i tatsächlich die Einschränkungen derselben linearen Form auf W sein. Wählt man die drei Erweiterungen Υ_{P_i}:F³→F³ mit den vorgegebenen U_i und G_i-Invarianzen, bestimmen sie genau eine lineare Abbildung P↦Υ_P, weil die P_i eine Basis sind. Die restlichen Y- und Ω-Gleichungen für diese eine Abbildung bleiben zusätzlich zu erfüllen. Für Typen I und II gilt bei skalarer Υ insbesondere (G8); bei Typ III folgt aus (S0), dass g₁(P_i)=g₂(P_i)=0 sein muss, falls U_i skalar ist (sonst ist einer der Operatoren Linearkombination des anderen und der Identität, mithin kommutieren sie).

## 2. Neue Kopplung an sämtliche Ω-Rahmen

### 2.1 Dreiecksprojektion

**hergeleitet (Prosa)** — Nenne eine Ω-Gerade L für β *aktiv*, wenn d_L:=χ(q_L)≠0 (d_L ist nur in diesem Abschnitt eine skalare Auswertung, nicht die Blockdimension aus C9). Nach (G1) gilt χ(p_L)=βχ(q_L) für alle L. Für X_P-Komponenten werden die Identifikationen mit G_P unterdrückt. Aus C2–C3 (alle drei Kontraktionen π_j) folgt

\[
 \boxed{\begin{aligned}
 \eta_i(\operatorname{pr}_{P_i}z_L)&=D_i(a_L)d_L,\\
 \eta_i(T_i\operatorname{pr}_{P_i}z_L)&=D_i(b_L+\beta a_L)d_L,\\
 \eta_i(N_i\operatorname{pr}_{P_i}z_L)&=\beta D_i(b_L)d_L.
 \end{aligned}}\tag{S7}
\]

**hergeleitet (Prosa)** — Zum Nachweis: Der Vektor mit j-ter Komponente χπ_j z_L ist a_L χ(q_L). Auf der Y-Blockzerlegung ist derselbe Vektor Σ_i P_i η_i(pr_{P_i}z_L), da χ_P auf allen übrigen G_P verschwindet. Koeffizientenvergleich in der Basis P_i liefert die erste Zeile. Für Tz_L lautet der Vektor b_Lχ(q_L)+a_Lχ(p_L), für Nz_L b_Lχ(p_L); hier werden die Vorzeichen in Charakteristik 2 plus. Das liefert die anderen beiden Zeilen. Insbesondere gilt an jeder gemeinsamen linken Zeile für alle aktiven L

\[
 \boxed{D_i(b_L)=\gamma_iD_i(a_L),\qquad \gamma_i=\beta+t_i\ne\beta.}\tag{S8}
\]

### 2.2 Kubischer Hebel: Rang von χ und Partnerrelation

**hergeleitet (Prosa)** — Identifiziere χ mit der linearen Abbildung h↦χ^h, χ^h(P)=χ(P⊗h), von F³ in den Kovektorraum. Setze C_χ(n)=n×χ^{n^[2]}, mit einem festen Volumen zur Identifikation der äußeren Produkte. Dies ist eine Vektorkubik. Wähle vorübergehend n_L=a_L×b_L; andere Normalisierungen ändern nur nichtnullige Faktoren. In Charakteristik 2 liefert die Dreifachproduktidentität und (G1)

\[
 C_\chi(n_L)=\chi^{\nu_L}(a_L)(\beta a_L+b_L).\tag{S9}
\]

Damit ist C_χ(n_L)≠0 genau für aktive L. Die Aussage ist projektiv unabhängig von der Wahl der Normierung.

**hergeleitet (Prosa)** — Zwei elementare Kubiktests:

(i) Wenn eine Linearform l auf F³ die zehn Werte C_χ(n_L) annihiliert, so ist l(C_χ(n)) als Polynom identisch null (kubische Unisolvenz). Ist l≠0, wähle Kovektorkoordinaten mit l als drittem Basisvektor. Die Identität lautet n₁(χ^{n^[2]})₂+n₂(χ^{n^[2]})₁=0. Die sechs Monome n₁n_j²,n₂n_j² (j=1,2,3) sind verschieden; die beiden betreffenden Zeilen von χ verschwinden. Somit im χ⊆Fl. Die Frobeniusquadrate sind hier entscheidend. Insbesondere gilt:

\[
 \begin{cases}
 \operatorname{rk}\chi\ge2: & l=0,\\
 \operatorname{rk}\chi=1,\ \chi(P\otimes h)=r(P)t(h): & l\in Fr.
 \end{cases}\tag{S10}
\]

Auch gibt es mindestens eine aktive Gerade: Sonst könnte jedes l eingesetzt werden und χ wäre null.

(ii) Ist χ=r⊗t vom Rang eins, dann sind die inaktiven Normalen genau diejenigen mit t(n^[2])=0 oder n∝r. Über dem algebraischen Abschluss ist t(n^[2]) das Quadrat einer nichtnulligen Linearform τ(n). Kubische Unisolvenz bleibt bei Körpererweiterung erhalten. Höchstens vier der zehn Normalen liegen auf τ=0 und höchstens eine weitere bei [r]; folglich sind mindestens fünf L aktiv. Hier wird keine Perfektheit von F vorausgesetzt.

**hergeleitet (Prosa)** — **Ausschluss von Rang eins bei drei gemeinsamen linken Zeilen.** Sind alle drei η_i gemeinsam, definiere A durch A P_i=γ_i P_i. Nach (S8) gilt b_L=Aa_L für alle aktiven L. Angenommen χ=r⊗t hat Rang eins. Die Linearform l=r(βI+A) ist nichtnullig, da β+γ_i≠0 für alle i. Für aktive L folgt l(a_L)=0 aus χ(p_L)=βχ(q_L). Außerdem n_L(a_L)=n_L(Aa_L)=0. Folglich verschwindet die Quadrik

\[
 Q_A(n)=\det\begin{pmatrix}n\\ nA\\ l\end{pmatrix}\tag{S11}
\]

an sämtlichen aktiven Normalen. Bei n=r verschwindet sie ebenfalls, denn l=rA+βr. Die übrigen inaktiven Normalen liegen auf τ=0. Somit verschwindet die ternäre Kubik τ Q_A an allen zehn Normalen; nach Unisolvenz muss Q_A identisch null sein.

**hergeleitet (Prosa)** — Allgemeiner elementarer Determinantentest: Für l≠0 ist det(n,nA,l) identisch null genau dann, wenn A=αI+v l für α∈F und einen Spaltenvektor v. In Koordinaten l=(0,0,1) ist die Identität n₁(nA)₂+n₂(nA)₁=0. Koeffizientenvergleich ergibt A₁₂=A₂₁=A₃₁=A₃₂=0, A₁₁=A₂₂; das ist die behauptete Form. Ein solches A wirkt auf ker l skalar. An jeder aktiven L wäre daher b_L=Aa_L=αa_L, entgegen dem Rang-zwei-Rahmen. Es gibt mindestens eine aktive L. Widerspruch. Somit

\[
 \boxed{\text{Drei gemeinsame linke Zeilen in einer gesättigten Dreierklasse}\ \Longrightarrow\ \operatorname{rk}\chi\ge2.}\tag{S12}
\]

Dieser Schluss braucht weder skalare Υ noch Rang X₀=2.

**hergeleitet (Prosa)** — Für drei gemeinsame linke Zeilen liefert Satz A nun einen zweiten Kubiktest: Mit A wie oben setze l=(g₁+g₂A)(βI+A)^{-1}. Aus (S8), (S9) und g₁(a_L)+g₂(b_L)=0 folgt l(C_χ(n_L))=0 auf aktiven L, auf inaktiven automatisch. Wegen (S10) und (S12) ist l=0. Also

\[
 \boxed{g_1(P_i)+\gamma_i g_2(P_i)=0\quad (i=1,2,3).}\tag{S13}
\]

**hergeleitet (Prosa)** — Zusatz für eine noch offene lokale Klasse: Ist χ vom Rang eins und genau eine der drei η_i nichtgemeinsam, kann man A trotzdem eindeutig festlegen, indem seine beiden gemeinsamen Zeilen durch (S8) vorgeschrieben und die dritte Zeile durch rA=βr ergänzt wird (der betreffende Koeffizient r(P_i) ist nichtnullig, denn η_i≠0). Dann b_L=Aa_L auf allen aktiven L. Falls l=g₁+g₂A≠0, liefert (S11) erneut eine Quadrik, die aktive Normalen und n=r enthält; τQ_A widerspricht der Unisolvenz bzw. dem Rang-zwei-Rahmen wie oben. Daher gilt in diesem Resttyp zwingend g₁+g₂A=0. Dies ist nur eine zusätzliche notwendige Bedingung; ein Ausschluss wird nicht behauptet.

### 2.3 Defektkopplung (zusätzlicher notwendiger Test)

**übernommen (Quelle)** — C6 und C12: A_{n_L}z_L=s_L k, A_{n_L}Tz_L=s_L Tk, A_{n_L}Nz_L=s_L Nk. Für eine defekte Gerade s_L≠0; sie meidet K=supp k.

**hergeleitet (Prosa)** — Setze u_i=η_i(k_i), v_i^*=η_i(T_i k_i), w_i^*=η_i(N_i k_i), k_i=pr_{P_i}k. Dann folgt aus (S7)

\[
 \begin{aligned}
 n_L(P_i) D_i(a_L)d_L &= s_L u_i,\\
 n_L(P_i) D_i(b_L+\beta a_L)d_L &= s_L v_i^*,\\
 \beta n_L(P_i) D_i(b_L)d_L &= s_L w_i^*.
 \end{aligned}\tag{S14}
\]

Es gelten Σ_i u_i=Σ_i v_i^*=Σ_i w_i^*=0 wegen Bk=0 und des Trägers von χ_P. Für eine nichtdefekte aktive L erzwingen die ersten beiden Gleichungen, dass a_L und b_L im Spann der Dreieckspunkte auf L liegen. Wegen ihrer Unabhängigkeit muss L eine der drei Dreiecksseiten sein. Ist χ vom Rang eins, sind mindestens fünf L aktiv, also mindestens zwei aktive L keine Dreiecksseiten und daher defekt. Eine inaktive defekte L würde in (S14) alle u_i,v_i^*,w_i^* zu null machen; dann müssten wiederum alle aktiven L Dreiecksseiten sein. Daher sind für jede gesättigte Rang-eins-Korangform sämtliche defekten L aktiv, und mindestens eines der drei Tripel in (S14) ist nichtnullig. Dies ist ein Test für die verbleibenden nichtgemeinsamen Typen.

**hergeleitet (Prosa)** — Zwischenurteil Teilfrage 1: Die lokale Normalform ist S1–S8; S12–S14 liefern zusätzliche notwendige Rahmenkopplungen, die über die bloße Sättigung hinausgehen. Insbesondere ist der Rang-eins-Korangformtyp mit drei gemeinsamen linken Zeilen unverträglich. Die Typen mit nichtgemeinsamen linken Zeilen sind nicht sämtlich ausgeschlossen. Eine vollständige Ω/Y-Realisierung wird nicht behauptet. Da die verlangte Alternative einer expliziten lokalen Normalform erreicht ist, gehe ich zu Teilfrage 2 über, aber untersuche keine anderen Spektralprofile.

## 3. Teilfrage 2: das Profil 10×(1,3)+1×(1,4), Rang X₀=2

### 3.1 Nullpunkt und erweitertes Partnerlemma

**hergeleitet (Prosa)** — Fixiere zunächst Rang X₀=2. Die beiden Formen g₁,g₂ haben genau einen gemeinsamen projektiven Nullpunkt Q. Dieser kann im Unendlichen liegen oder kein Y-Blockpunkt sein. Eine gesättigte Klasse nenne ich *gut außerhalb Q*, wenn ihre η_i an sämtlichen Dreieckspunkten P_i≠Q gemeinsam sind. An Q selbst wird nichts über die Zeilen verlangt.

**hergeleitet (Prosa)** — Für jede solche Klasse gilt das folgende verschärfte (S13) auch dann, wenn die Zeile an Q nichtgemeinsam ist:

\[
 \boxed{g_{\gamma_i}(P_i)=0\quad\text{für jeden ihrer Punkte }P_i\ne Q.}\tag{S15}
\]

Zum Nachweis definiere die Linearform l in der dualen Dreiecksbasis durch

\[
 l(P_i)=\begin{cases}
 \dfrac{g_1(P_i)+\gamma_i g_2(P_i)}{\beta+\gamma_i},&P_i\ne Q,\\
 0,&P_i=Q.
 \end{cases}
\]

Für aktive Ω-Geraden liefert (S9) zusammen mit (S8) an den Punkten außerhalb Q

\[
 l(C_\chi(n_L))=\chi^{\nu_L}(a_L)\big(g_1(a_L)+g_2(b_L)\big)=0,
\]

wobei die Q-Koordinaten beider Formen wegen g₁(Q)=g₂(Q)=0 keinen Beitrag leisten. Bei inaktiven L ist die Gleichung automatisch erfüllt. Nach (S10) ist l=0, wenn χ Rang mindestens zwei hat. Bei Rang eins ist l∈Fr. Falls das Dreieck Q enthält, ist r(Q)≠0, denn η_Q≠0; da l(Q)=0 gilt wieder l=0. Falls das Dreieck Q nicht enthält, wären alle drei Zeilen gemeinsam, was bei Rang eins nach (S12) ausgeschlossen ist. Das erledigt alle Fälle und ergibt (S15).

**hergeleitet (Prosa)** — Der Beweis von (S15) benutzt Satz A und die kubische Unisolvenz, nicht die Skalardarstellung von Υ. Er gilt auch an nichtkommutierenden Blöcken vom Typ II. Dies ist wichtig: Gemeinsame linke Zeilen sind nicht dasselbe wie gemeinsam diagonalisierbare Blockoperatoren.

### 3.2 Zählung mit Partnerstellen

**hergeleitet (Prosa)** — Sei β eine gesättigte Klasse mit gemeinsamer linker Zeile an P, und γ=β+t ihr lokaler Partner. Wegen η_i T_P=tη_i und η_i N_P=βγ η_i annihiliert dieselbe Zeile sowohl M_P(β,1) als auch M_P(γ,1). Der Partner existiert also im Spektrum des Blocks. Falls γ ebenfalls gesättigt ist, ist dessen lokale γ-Vielfachheit eins; seine Korangzeile an P muss proportional zu η_i sein. Sie ist gemeinsam, und ihr Partner ist wieder β. Diese Reziprozität benötigt keine gemeinsame rechte Eigenbasis.

**hergeleitet (Prosa)** — Für zwei Klassen, die beide gut außerhalb Q sind, kann es an P≠Q keine solche Paarung geben. Denn (S15) für β liefert g_γ(P)=0 und für γ liefert es g_β(P)=0. Da β≠γ, folgt g₂(P)=g₁(P)=0, also P=Q, Widerspruch. Somit muss jede Stelle einer guten Klasse außerhalb Q einen Partner entweder in einer nichtguten gesättigten Klasse oder in der einzigen nichtgesättigten Viererklasse haben.

**hergeleitet (Prosa)** — Partnerkapazität: Eine Zielstelle in einer gesättigten Klasse kann höchstens einen solchen Ursprung haben. Am betreffenden P ist ihre linke Nullzeile eindeutig, und deren T-Eigenwert bestimmt den Partner eindeutig. Eine nichtgemeinsame Zielzeile kann überhaupt nicht als Partner einer gemeinsamen Zeile auftreten. Für die Viererklasse gilt dieselbe Eindeutigkeit an Blöcken mit lokaler Vielfachheit eins; bei lokaler Vielfachheit zwei können höchstens zwei andere Stellen an diesem Block vorhanden sein (Gesamtkapazität 2 dim G_P≤4). Dort dürfen wir zwei Zielplätze anrechnen. Die gesamte Viererklasse hat also höchstens vier Partnerplätze, auch wenn ihre ursprüngliche Eigenbasis in einem mehrfachen Eigenraum nicht kanonisch ist.

**hergeleitet (Prosa)** — Sei b die Anzahl der zehn gesättigten Klassen, die **nicht** gut außerhalb Q sind. Jede von ihnen hat mindestens eine nichtgemeinsame Zeile an P≠Q, also höchstens zwei ihrer drei Stellen als mögliche Partnerplätze für gemeinsame Zeilen. Die guten Klassen haben 3(10−b) Stellen, davon höchstens vier insgesamt an Q (2 dim G_Q≤4). Folglich

\[
 3(10-b)-4\ \le\ 2b+4,\qquad\text{also }b\ge5.\tag{S16}
\]

Ist Q kein Y-Blockpunkt, entfällt der Abzug vier links:

\[
 3(10-b)\le2b+4,\qquad\text{also }b\ge6.\tag{S17}
\]

**hergeleitet (Prosa)** — Jede der b Klassen besitzt somit mindestens eine Typ-III-Stelle außerhalb Q. Typ III verlangt einen Zweierblock, vier verschiedene lokale Eigenwerte und nichtkommutierende T_P,N_P. Ein Zweierblock hat höchstens vier Stellen. Bereits b≥5 erzwingt mindestens zwei verschiedene solche Zweierblöcke außerhalb Q. An diesen Punkten ist nach (S0) auch Υ_P|G_P nichtskalar: Weil g₁(P),g₂(P) nicht beide null sind, würde eine skalare Linearkombination die Kommutativität von T_P,N_P erzwingen. Es folgt

\[
 \boxed{\begin{gathered}
 \text{mindestens zwei Zweierblöcke außerhalb Q mit }[T_P,N_P]\ne0,\\
 \text{je vier verschiedenen lokalen Spektralwerten und }\Upsilon_P|G_P\text{ nichtskalar}.\end{gathered}}\tag{S18}
\]

**hergeleitet (Prosa)** — Insbesondere ist der gesamte Sonderfall Υ_P=ℓ(P)I für dieses Profil ausgeschlossen. Stärker: Auch jede nichtskalare globale Υ, deren Einschränkung auf G_P an allen bis auf höchstens einem Zweierblock außerhalb Q skalar ist, reicht nicht. Ebenso ausgeschlossen ist der Ansatz, T_P,N_P an allen bis auf höchstens einem solchen Block kommutierend zu wählen. Dies gilt unabhängig von ρ=dim⟨k,Tk,Nk⟩.

### 3.3 Genauere Restbedingungen für die Ausnahme-Viererklasse

**hergeleitet (Prosa)** — Für die einzige Klasse β_* mit m=4, δ=1 wähle χ_*≠0, c_s=χ_*(β_*q_s+p_s). Schreibe C:F³→F⁴ für u↦(c_s P_s(u))_s und J:F⁴→F^{3×9} für den Operator mit Spalten Γ_s. (G4) lautet JC=(u↦u⊗χ_*). C hat Rang drei; insbesondere tragen mindestens drei Stellen mit c_s≠0 nichtkollinear. Anders als bei den gesättigten Klassen darf ein c_s null sein. Wähle eine Linksinverse C^− von C und eine nichtnullige Linearform α auf F⁴ mit ker α=im C. Die gesamte Lösung dieser lokalen Brent-Gleichung ist

\[
 J=(u\mapsto u\otimes\chi_*)\,C^-+\Delta\otimes\alpha,\qquad \Delta\in F^{3\times9}.\tag{S19}
\]

Dies beschreibt die einzige zusätzliche Ausgaberichtung. (S19) erlaubt weder eine beliebige vierte unabhängige Spektralform noch vier freie Ausgabespalten. Für die Partnerzählung oben wurde lediglich die Stellenzahl vier benutzt; (S19) ist ein zusätzlicher Test bei der Rekonstruktion.

### 3.4 Die Kubik (F12) im verbleibenden Profil: exakte Determinante

**hergeleitet (Prosa)** — Wähle sieben Ω-Paare (q_L,p_L), die eine Basis von U' bilden, und nummeriere sie mit j=1,…,7. Die zugehörigen v_j zusammen mit k sind eine Basis von V_∞, denn Bv_j=(0,q_j,p_j) und ker B=Fk. Für einen endlichen Parameter x setze

\[
 \mathcal D(x)=[\Psi_1(x,1),\ldots,\Psi_7(x,1),K_2(x,1)]
\]

als 8×8-Matrix in der Basis (v₁,…,v₇,k) von V_∞. Hier Ψ_j(x,1)=M(x,1)(xv_j+\hat z_j) und K₂(x,1)=M(x,1)k. Nach (F8) liegen die Spalten in V_∞. Für die übrigen drei Ω-Stellen liefert (F12) exakt die entsprechenden Linearkombinationen der sieben gewählten Kubiken plus einem linearen Vielfachen von K₂; die Gewichte sind in der Konvention der tatsächlichen (q_L,p_L) zu verwenden, nicht mit versehentlich absorbiertem λ_L.

**hergeleitet (Prosa)** — Für jedes x sind die Vektoren xv_j+\hat z_j und k eine Basis von 𝒦(x,1) (Injektivität von ι_(x,1)). Nach (G3) gilt am Spektralwert β

\[
 \operatorname{rk}\mathcal D(\beta)=8-m_\beta+\delta_\beta.
\]

Daher hat 𝒟 an den zehn gesättigten Klassen Rang sechs und an β_* Rang fünf. Die ersten sieben Spalten haben Leitkoeffizienten x³v_j und die letzte x²k. Die Determinante ist monisch vom Grad 7·3+2=23. An einem Parameter, an dem die Korangzahl r beträgt, ist die Determinante durch (x+β)^r teilbar: konstante invertierbare Zeilenoperationen machen r Zeilen an dieser Stelle zu Nullzeilen. Die zehn Koränge zwei und der Korang drei summieren sich schon zum vollen Grad 23. Somit

\[
 \boxed{\det\mathcal D(x)=(x+\beta_*)^3\prod_{\beta\ne\beta_*}(x+\beta)^2.}\tag{S20}
\]

**hergeleitet (Prosa)** — In Charakteristik 2 ist insbesondere die formale Ableitung (det 𝒟)'=∏_β(x+β)^2. Dies ist ein kurzer zusätzlicher symbolischer Konsistenztest für jeden verbleibenden Operator- und Ω-Kandidaten, keine Computersuche. An der gesättigten Klasse gilt zudem E_β∩Fk=0: π₀ ist auf E_β injektiv, da die drei Punkte unabhängig sind und die drei h_i nichtnullig. Der zweidimensionale Schnitt 𝒦(β,1)∩E_β ist genau die durch Σ_i c_i x_i=0 beschriebene Ebene in der Basis z_i von E_β, nach (G2),(G3) und der Definition von c_i. Diese Ebene und die Koränge in (S20) sind in einer Kandidatenprüfung gemeinsam zu verwenden.

## 4. Rang X₀=1 (Zusatz nach Abschluss des Rang-zwei-Falls)

**hergeleitet (Prosa)** — Jetzt seien g₁,g₂ proportional, nicht beide null. Ihr gemeinsamer projektiver Nullort ist eine Gerade Q₀ (auch dann, wenn eine der Formen null ist). Es gibt höchstens einen endlichen Parameter β₀ mit g₁+β₀g₂=0 als Linearform; bei g₂=0 gibt es keinen. Eine gesättigte Klasse sei gut außerhalb Q₀, wenn an allen ihren Punkten außerhalb dieser Geraden die Zeilen gemeinsam sind. Jeder ihrer Dreiecke hat mindestens einen Punkt außerhalb Q₀.

**hergeleitet (Prosa)** — (S15) gilt mit Q₀ anstelle Q: Setze l(P_i)=0 an allen Dreieckspunkten auf Q₀, sonst verwende denselben Quotienten wie in §3.1. Die Rahmenrelation ergibt erneut l(C_χ(n_L))=0. Bei Rang χ≥2 folgt l=0; bei Rang χ=1 und einem Dreieckspunkt auf Q₀ folgt l=0 wegen r(P_i)≠0 und l(P_i)=0. Bei Rang χ=1 ohne einen solchen Punkt greift wieder (S12). Also gilt g_γ(P)=0 an jedem gemeinsamen Partner außerhalb Q₀; dort ist das genau dann möglich, wenn γ=β₀. Ist kein solcher endlicher Wert vorhanden, gibt es überhaupt keine gute Klasse außerhalb Q₀.

**hergeleitet (Prosa)** — Existiert β₀, benötigt jede gute Klasse mindestens einen Partnerplatz in der einzigen Klasse β₀ (β₀ selbst kann nicht gut sein, wenn sie gesättigt ist, weil sie sich nicht selbst als verschiedenen Partner haben kann). Dieselbe Partnerkapazitätsrechnung wie in §3.2 gibt höchstens m_{β₀}≤4 gute Klassen. Also haben mindestens sechs der zehn gesättigten Klassen eine nichtgemeinsame Zeile außerhalb Q₀ (alle zehn, falls β₀ nicht existiert). Das erzwingt mindestens zwei Typ-III-Zweierblöcke außerhalb Q₀, bzw. mindestens drei ohne β₀. Dort ist Υ_P|G_P wiederum nichtskalar. Der skalare Υ-Fall ist daher auch für Rang X₀=1 ausgeschlossen.

## 5. Was im nichtskalaren Profil noch exakt übrig bleibt

**hergeleitet (Prosa)** — Für das verlangte Profil ist folgende reduzierte Kandidatenbeschreibung notwendig:

- Elf verschiedene endliche F-rationale Spektralwerte; zehn Dreiecke mit genau drei Stellen und eine Viererklasse; die Paarungen und Ausgaben der zehn Dreiecke sind nach (S1)–(S3) festgelegt, die Viererklasse nach (S19).
- An jeder Dreiecksstelle gilt genau einer der Typen I–III. In Rang X₀=2 sind mindestens fünf (bzw. sechs ohne Q-Block) verschiedene Dreiecke an einem Punkt außerhalb Q vom Typ III. In Rang X₀=1 sind es mindestens sechs (bzw. zehn ohne β₀). Die mindestens zwei erzwungenen nichtkommutierenden Blöcke haben vier verschiedene Spektralwerte und müssen dieselbe globale Υ erfüllen.
- Für jede Korangform χ muss ihre blockweise Einschränkung außerhalb ihres Spektralträgers null sein; im Dreieck ist sie die nichtnullige linke Nullzeile und erfüllt (S3). Die elf Paare (βχ_β,χ_β) müssen unabhängig sein und genau (U')^⊥ aufspannen. Insbesondere bleiben die χ nicht frei pro Block wählbar.
- Die zehn Ω-Rahmen haben unabhängige Kubikauswertungen der Normalen, gepaarten Rang sieben und erfüllen die beiden globalen Rahmenrelationen aus (S0) und Satz A sowie alle χ_β(βq_L+p_L)=0. Für jedes Dreieck gelten (S7)–(S15); die Defektkoeffizienten in (S14) müssen über sämtliche Dreiecke aus denselben Blockkomponenten von k,Tk,Nk und denselben s_L kommen.
- Die vollständige Blockzerlegung von V und die Ω-Liftbedingungen (F1), (F12), C6 müssen gemeinsam realisiert werden. Die Determinanten- und Schnitttests (S20) sind dabei notwendig. Die sonstigen Brent-Gleichungen des gemeinsamen SC/FE-Rahmens sind nicht durch die reduzierte lokale Identität (G4) ersetzt.

**offen** — Der verbleibende Schritt ist ein Widerspruch (oder eine vollständige Realisierung) dieses Systems mit mindestens zwei nichtkommutierenden Zweierblöcken außerhalb des gemeinsamen Nullorts von g₁,g₂. Insbesondere fehlt eine Schranke, die aus den Ω-Eigenvektorbedingungen Υ_{a_L}ν_L=g₁(b_L)ν_L, den gemeinsamen Kubikrelationen und der Nichtinzidenz die Zahl solcher Typ-III-Blöcke auf höchstens eins drückt, oder eine andere Unverträglichkeit der nichtskalaren Υ mit (S14). Die vorliegende Rechnung liefert diese Schranke nicht. Die lokalen Normalformen allein sind keine Existenzbehauptung für die zehn kubisch unisolventen Ω-Rahmen mit u_Ω=7.

**hergeleitet (Prosa)** — Bilanz: Teilfrage 1 ist in der verlangten Normalform-Alternative bearbeitet, mit den zusätzlichen Ausschlüssen (S12) und Partnerzwängen (S13). Teilfrage 2 ist für beide Ränge von X₀ im gesamten skalaren Υ-Sonderfall ausgeschlossen und für das nichtskalare Profil wesentlich eingeschränkt, aber nicht vollständig entschieden. Keine anderen Spektralprofile untersucht; keine numerischen Rechnungen oder Skripte nötig. Die neuen Schlüsse benötigen unabhängige Gegenlesung.
