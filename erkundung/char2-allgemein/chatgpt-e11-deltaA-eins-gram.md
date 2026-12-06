Außerhalb der Stufen, ungeprüft, kein Status.

# E₁₁ mit Split-Flattening-Überschuss Δ_A = 1: Gram-Defektgerade und Ausschluss der kleinen Überschusszweige

## 0. Rahmen, Lesestand, Ergebnis

**übernommen (Quelle)** — Repo `Justus42/matmul-rank-n2m`, Zweig `main`, fixierter SHA `11fa62f2f5947d88d640e854fbcb2ea7bb3f4745`. Quellen: `erkundung/radar/methodentransfer-antigravity.md`, insbesondere §2.2 (Gram-Form; ergänzend §1.3 für die Faktorisierung); `erkundung/char2-allgemein/chatgpt-restprofile-9-11.md`, insbesondere §3, §6.3, ergänzend §0, §1, §2.1, §2.2, §5.2 und §9 für Notation, Kernlemmata, das Annullatorverbot und die Abzählfilter. Im Folgenden bezeichnet „Restprofile“ die zweite Datei. Keine weitere Repository-Datei geöffnet, kein Lean-Bau, keine Repo-Änderung. Tomars externe Originalarbeit nicht zusätzlich gelesen; die hier verwendete Gram-Form wird unten aus der Brent-Identität selbst hergeleitet.

**hergeleitet (Prosa)** — Ergebnis: Die Überschussformel stimmt. Die Abzählung liefert tatsächlich acht Hilfstupel bei 2 = 0 und sechs bei 2 ≠ 0, jeweils mit u = 0, ν = ε = q_Y = 1 und d_Ω + q = 1. Es gibt vier Projektionen auf (k_H,L,B,R,ν,u) bei 2 = 0 und drei bei 2 ≠ 0. Für alle diese Projektionen erhält man unter den übernommenen SC/FE-Rahmenidentitäten einen Widerspruch. Der zuerst verlangte Zweig (11,21,0,1,1,0) fällt über eine Spuridentität, die übrigen Zweige k_H ≥ 10 über einen affinen Annullator, und k_H = 9 bei 2 = 0 über einen zu großen fehlerfreien Diagonalkern. In jeder Rechnung wird die eindimensionale Gram-Defektgerade mit dem globalen Brent-Paarraum identifiziert. Der Ausschluss benutzt keine Charakteristikannahme außer im letzten Diagonalschritt, der nur für 2 = 0 benötigt wird.

**offen** — Die folgenden Ausschlüsse sind eine neue Prosa-Lesung, insbesondere unabhängig gegenzulesen. Sie betreffen ausschließlich E₁₁ mit Δ_A = 1 (am Ende auch der einfache Fall Δ_A = 0). Kein Ausschluss von E₁₁ mit größerem Überschuss. Die Rechnerrechnung ist ausschließlich die endliche Hilfsdimensionen-Abzählung in §7; keine Suche nach Brent-Verfahren.

## 1. Kontrolle von Δ_A und des Paarraums

**übernommen (Quelle)** — Es gilt der bewegte skalierte SC/FE-Rahmen über F = k(z) wie in Restprofile §0. Alle Produkte von Vektoren in V = F^r sind koordinatenweise. Profil E₁₁: (v,g,d,e,h*,n,s) = (4,0,1,0,0,4,0), m = 11, r = 54. Insbesondere dim J = 11, dim H = 4, W = V₀ = 0, S = K′ mit Dimension 21, C = K″ = K′P₁ mit Dimension 34, ρ_J = dim J³₀ = 12. Θ ist auf J³₀ injektiv und sein Bild Z liegt in F^Ω, disjunkt zu K′. Δ(H³) hat Dimension 3n−s. A = S∩L₀ hat Dimension d = 1. Bezeichne die Output-Matrizen in zyklischer Konvention als γ_t ∈ F^{11×3} (also die Transponierten bei der 3×11-Ausgabekonvention). K′ ist der Kern der Abbildung f ↦ Σ_t f_t γ_t. Für q als Dimensionsparameter verwende ich weiterhin den Namen aus Restprofile; der rechte zweite Koeffizientenslot heißt bei Bedarf q_t.

**hergeleitet (Prosa)** — Da alle α_t skaliert sind, haben sie Rang 1 auf Y und Rang 2 auf Ω. Also

\[
 \Delta_A=r+|\Omega|-6m.
\tag{G1}
\]

**hergeleitet (Prosa)** — Nach Definition ist dim(C∩F^Ω) = u+ρ_J+d_Ω. Weil q der Rang von F^Ω unter der Quotientenabbildung P:V→V/C ist, folgt unmittelbar |Ω| = u+ρ_J+d_Ω+q. Aus ρ_J = 3m−dim S = 6m−r+g erhält man durch Einsetzen in (G1)

\[
 \boxed{\Delta_A=g+u+d_\Omega+q.}
\tag{G2}
\]

**hergeleitet (Prosa)** — Für E₁₁ mit Δ_A = 1 folgt u+d_Ω+q=1 und |Ω|=13, |Y|=41. Die zweite Formel in Restprofile (15) lässt sich hier direkt prüfen: F^Y = K′_Y + b₀K′_Y, dim K′_Y = 21−u. Der Kern der Abbildung K′_Y→F^Y/K′_Y, f_Y↦b₀f_Y mod K′_Y, hat daher Dimension 2(21−u)−41. Somit

\[
 \ell_0=1-2u=d_\Omega+q-u\ge0.
\tag{G3}
\]

**hergeleitet (Prosa)** — Folglich u=0, d_Ω+q=1, ℓ₀=1. Also U=0, u_S=a_U=a_b=0. Der Paarraum

\[
 \mathscr D=\{(f,w)\in K′\times K′:w_Y=b_0f_Y\}
\tag{G4}
\]

**hergeleitet (Prosa)** — hat Dimension 2u+ℓ₀=1: Restriktion auf Y bestimmt wegen U=0 beide Komponenten eindeutig und ihr Bild entspricht genau M_{Y,0}. Ferner ist die Projektion auf die erste Komponente injektiv: Bei f=0 wäre w_Y=0 und w∈U, mithin w=0. Jeder Nichtnullgenerator (f,w) von 𝒟 hat also f≠0 und f_Y≠0. Der erste Fehlerraum ℒ in Restprofile (17) ist exakt Ff: S=K′, die Restriktion auf Y ist injektiv und M_{Y,0} eindimensional.

**hergeleitet (Prosa)** — Wichtig: ℒ=A folgt nicht allein aus dim ℒ=dim A=1. Im priorisierten B=0,R=1-Zweig gilt EE=A und EE⊆ℒ, also tatsächlich ℒ=A. Bei B=1,R=0 wird die Gleichheit nicht benötigt und für q=1 hier nicht unterstellt. Bei q=0 gilt sie bereits aus F^Ω⊆C und w∈K′, denn b₀f−w ist auf Ω getragen.

## 2. Zweige von E₁₁ mit Δ_A=1 unabhängig bestimmt

**hergeleitet (Prosa)** — Nach Restprofile (16) gelten σ≤u_S=0, ε−ν≤u_S=0 und ν≤ℓ₀=1; folglich σ=0, ε=ν≤1. Außerdem p=0, t=0 (s=0). Es gilt B+R≤ε+σ≤1. B=R=0 ist unmöglich: Dann E=H und EE=0, und die lineare Kernschranke (6) gibt 3n=12≤k_H≤11. Die gleiche Folgerung kommt aus dem allgemeinen Kernbudget (4), 24≤L≤21. Somit ν=ε=1 und q_Y=1, ferner genau (B,R)=(0,1) oder (1,0).

**hergeleitet (Prosa)** — Bei B=0,R=1 gilt N=4. Aus (6) folgt 12−η≤k_H≤11. Wegen η≤e_Ω≤1 ergibt dies k_H=11, L=21, η=e_Ω=1. Bei B=1,R=0 gilt N=3, η=e_Ω=0. Aus (6) folgt k_H≥9, und L=3k_H−12 ergibt L∈{15,18,21}. Bei 2≠0 fordert das alte quadratische Budget (4) zusätzlich 18≤L+q_Y=L+1, sodass k_H≥10. Bei 2=0 lässt das alte Budget mit dem dort zulässigen Diagonalverlust k_H=9 noch zu.

**hergeleitet (Prosa)** — Für jede Projektion kommen zunächst beide Möglichkeiten (d_Ω,q)=(0,1),(1,0) vor. Die restlichen Ungleichungen aus der Abzählung in Restprofile §9 liefern in diesem reduzierten System keine weitere Einschränkung. Insbesondere ℓ=1+q, ε=ν=q_Y=1, σ=p=u=u_S=a_U=a_b=t=0; bei B=0,R=1 sind e_Ω=η=1, sonst beide null. Die sechs Koordinaten und die Charakteristik ergeben daher:

| (k_H,L,B,R,ν,u) | 2=0 | 2≠0 | (d_Ω,q) |
|---|---:|---:|---|
| (11,21,0,1,1,0) | 2 | 2 | (0,1), (1,0) |
| (11,21,1,0,1,0) | 2 | 2 | (0,1), (1,0) |
| (10,18,1,0,1,0) | 2 | 2 | (0,1), (1,0) |
| (9,15,1,0,1,0) | 2 | 0 | (0,1), (1,0) |
| Summe | 8 | 6 | |

**hergeleitet (Prosa)** — Die Zahlen zählen ausschließlich Hilfsdimensionentupel der notwendigen Filter, keine algebraischen Realisierungen. §7 enthält eine selbst ausgeführte, auf Δ_A=1 spezialisierte Abzählung mit Code und Rohausgabe. Die eigentliche Zweigreduktion oben braucht für B=R=0, B=0 und k_H≥9 nur den linearen Kerntest (6); sie hängt daher nicht an der vollen noch separat gegenzulesenden charakteristikfreien Kernabschätzung in (4).

## 3. Gram-Form und exakte Identifikation der Defektgeraden

**hergeleitet (Prosa)** — Zur Unterscheidung vom Raum Y schreibe X_A,Y_A für die beiden Faktoren des Split-Flattenings. Für t∈Ω wähle L_t=α_t, R_t=I₂; für t∈Y wähle L_t=a(t), R_t=(1,b₀(t))ᵀ. Dann α_t=L_tR_tᵀ. Die Spaltenblöcke sind X_{A,t}=L_t⊗vec(β_t), Y_{A,t}=R_t⊗vec(γ_t). Die Brent-Gleichung ergibt

\[
 \mathscr P=X_A Y_A^T,
 \qquad \mathscr G=Y_A^T\mathscr P^{-1}X_A,
\tag{G5}
\]

**hergeleitet (Prosa)** — wobei 𝒫 die Split-Flattening-Permutationsmatrix der Größe 66 ist. Zur Indexkontrolle: Die Zeilen von 𝒫 sind (i,j′,k′), die Spalten (j,k″,i″), und 𝒫_{(i,j′,k′),(j,k″,i″)}=δ_{ii″}δ_{jj′}δ_{k′k″}. Daher ist der Block (t,s) von 𝒢 exakt R_tᵀ β_s γ_t L_s; dies folgt durch Summation von R_t[j,a]γ_t[k,i]β_s[j,k]L_s[i,b] über i,j,k. Beide Faktoren X_A,Y_A haben vollen Zeilenrang 66; ihre Spaltenzahl ist 67. 𝒢²=𝒢, rang 𝒢=66. Damit Π=I₆₇−𝒢 ein Rang-eins-Idempotent. Schreibe Π=𝒑𝒒ᵀ mit 𝒒ᵀ𝒑=1. Dann X_A𝒑=0, Y_A𝒒=0, da Π das Projektorbild ker X_A und die transponierte Version das Bild ker Y_A besitzt. Hier sind 𝒑,𝒒 Blockvektoren, nicht die Dimensionsparameter p,q aus Restprofile.

**hergeleitet (Prosa)** — Definiere m_s=R_s𝒒_s∈F², und U_ω=𝒑_ω∈F² für ω∈Ω. Multiplizieren der (ω,s)-Blockgleichung von 𝒢=I−Π rechts mit R_sᵀ ergibt für alle ω∈Ω und alle s

\[
 \boxed{\beta_s\gamma_\omega\alpha_s
       =\delta_{s\omega}I_2-U_\omega m_s^T.}
\tag{G6}
\]

**hergeleitet (Prosa)** — Die Gleichung Y_A𝒒=0 bedeutet komponentenweise Σ_s m_{s,0}γ_s=Σ_s m_{s,1}γ_s=0. Auf Y gilt m_s=𝒒_s(1,b₀(s))ᵀ. Also ist (m_{s,0})_s,(m_{s,1})_s ein Paar in 𝒟. Umgekehrt lässt sich jedes Paar aus 𝒟 eindeutig zu einem Blockvektor im Kern von Y_A zurückheben: auf Ω ist R_s=I₂, auf Y ist m_{s,0} der Koeffizient von (1,b₀(s))ᵀ. Damit ist ker Y_A kanonisch zu 𝒟 isomorph. Insbesondere darf der Generator aus (G4) nun ohne Einschränkung als

\[
 m_s=(f_s,w_s)^T
\tag{G7}
\]

**hergeleitet (Prosa)** — gewählt werden. Dies ist die gesuchte Identifikation der Gram-Kokern-/Defektgeraden mit dem Brent-Paarraum und ihrer ersten Projektion ℒ. Nicht die linke Blockgerade ker X_A selbst ist der Raum ℒ; die Identifikation geschieht über die rechte Gram-Faktorisierung 𝒒. Die beiden Faktoren sind bis auf inverse gemeinsame Skalierung bestimmt.

### 3.1 Auswertung auf Syzygien

**hergeleitet (Prosa)** — Schreibe die globalen Fehler als u_B(j)=Σ_i a_iπ(j_i)−Θ(j), w_B(j)=Σ_i b_iπ(j_i) für j∈J³₀; Θ(j)=Σ_i b_i j_i. In der zyklischen Konvention sei Ξ die 3×11-Matrix der rechten Eingabekoordinaten ξ_i, also j_i=Qξ_i, π(j_i)=pξ_i. Die Brent-Identität für den inneren Index 1 lautet Σ_s b_i(s)q_k(s)γ_s=E_{ki}. Daraus folgt Ξᵀ=Σ_ω Θ(j)_ω γ_ω (Θ(j) ist auf Ω getragen). Andererseits ist die Sandwich-Matrix

\[
 \beta_s\Xi^T\alpha_s=
 \begin{pmatrix}\Theta(j)_s+u_B(j)_s&w_B(j)_s\\0&\Theta(j)_s\end{pmatrix}.
\tag{G8}
\]

**hergeleitet (Prosa)** — Die vier Einträge sind in dieser Reihenfolge Σ a_iπ(j_i), Σ b_iπ(j_i), Σ a_i j_i=0 und Σ b_i j_i. Mit (G6) liefert der gleiche Ausdruck

\[
 \Theta(j)_s I_2-\left(\sum_{\omega\in\Omega}\Theta(j)_\omega U_\omega\right)m_s^T.
\tag{G9}
\]

**hergeleitet (Prosa)** — Da die m_s nicht sämtlich null sind und (u_B,w_B)∈𝒟=F(f,w), gibt es ein lineares Funktional τ:J³₀→F mit

\[
 \boxed{(u_B(j),w_B(j))=\tau(j)(f,w),\qquad
 \sum_\omega\Theta(j)_\omega U_\omega=-\tau(j)(1,0)^T.}
\tag{G10}
\]

**hergeleitet (Prosa)** — Hieraus folgen die exakten Gram-Bedingungen auf dem zwölfdimensionalen Unterraum Z⊂F^Ω (Ω hat 13 Stellen): Die zweite Komponente der U_ω-Familie liegt in Z^⊥, und die erste Komponente schränkt sich auf Z zum nichtnulligen Funktional −τ∘Θ⁻¹ ein. Nichtnulligkeit folgt aus ν=1 und der Faktorisierung gerichteter Fehler durch die Brent-Fehler. Die Normierungsbedingung 𝒒ᵀ𝒑=1 bleibt bestehen. Für die folgenden Ausschlüsse werden nur (G10) und die durch (G7) gewonnene Fehlergerade gebraucht, keine Annahme an die Größe des Trägers von U_ω.

**hergeleitet (Prosa)** — Der eigentliche Gewinn gegenüber Restprofile §6.3 ist die exakte Eindimensionalität des *gesamten Paarraums*, nicht nur die dortige Abschätzung dim ℒ≤2. Die Gleichung (G10) macht transparent, dass derselbe skalare Fehlerkoeffizient sowohl u_B als auch w_B steuert. Dieser Sachverhalt folgt alternativ bereits aus (G4); die Gram-Form liefert zusätzlich die konkrete Funktionaldarstellung auf Z.

## 4. Priorisierter Zweig (11,21,0,1,1,0): Spurwiderspruch

**hergeleitet (Prosa)** — Hier E=H und EE=A=ℒ=Ff. Schreibe u_i(h)=φ_i(h)f (i=1,2); φ_i sind lineare Funktionale auf H. Da dim K₁(H)=12−11=1, wähle eine Nichtnullrelation j=(e₀,e₁,e₂)∈H³ mit Σ_i a_i e_i=0. Die ψ-Identität (Restprofile (2)) ergibt auf Ω

\[
 \Theta(j)=c_1e_1+c_2e_2=\alpha f|_\Omega,
 \quad \alpha=\varphi_1(e_1)+\varphi_2(e_2).
\tag{G11}
\]

**hergeleitet (Prosa)** — Da j≠0 und Θ injektiv, ist α≠0 und f|Ω≠0. Die drei Syzygien j,a₁j,a₂j liegen in J³₀, weil die e_i in H liegen. Sie sind unabhängig: Eine Abhängigkeit würde eine nichtnullige Linearform mal einer nichtnulligen e_i∈J annullieren, entgegen K35a. Ihre Θ-Bilder sind α f|Ω, α a₁f|Ω, α a₂f|Ω; folglich sind f,a₁f,a₂f unabhängig. Dies ist genau der tragende Teil von Restprofile (32).

**hergeleitet (Prosa)** — Wegen ψ(e_i)=0 ist auf Ω Σ a_iπ(e_i)=−b₀Σ a_i e_i=0. Also u_B(j)|Ω=−Θ(j)=−α f|Ω. Da u_B(j)∈Ff und f|Ω≠0, gilt global u_B(j)=−α f. Die gerichtete Fehlerformel auf H lautet π(a_i e_k)=a_iπ(e_k)−c_i e_k+φ_i(e_k)f. Summation liefert, ohne Division durch 2,

\[
 u_B(a_i j)
 =a_i u_B(j)+f\sum_{k=0}^2 a_k\varphi_i(e_k)
 =f\left(\sum_{k=0}^2a_k\varphi_i(e_k)-\alpha a_i\right).
\tag{G12}
\]

**hergeleitet (Prosa)** — Dies bestätigt (33) von Restprofile mit den Vorzeichen. Nach (G10) liegt aber jeder dieser beiden Fehler in Ff, nicht lediglich in einem höchstens zweidimensionalen Raum. Wegen der Unabhängigkeit von f,a₁f,a₂f verschwinden die beiden nichtkonstanten Koeffizienten in (G12). Daher

\[
 \begin{pmatrix}\varphi_1(e_1)&\varphi_1(e_2)\\
                 \varphi_2(e_1)&\varphi_2(e_2)\end{pmatrix}
 =\alpha I_2.
\tag{G13}
\]

**hergeleitet (Prosa)** — Die Spur der linken Seite ist definitionsgemäß α, die Spur der rechten Seite 2α. Aus α=2α folgt α=0 in jeder Charakteristik, im Widerspruch zu (G11). Insbesondere ist der Schluss in Charakteristik 2 zulässig: Dort ist die rechte Spur gerade null. Die in Restprofile §6.3 zusätzlich hergeleitete Proportionalität der beiden Funktionale φ₁,φ₂ ist nicht einmal erforderlich.

**hergeleitet (Prosa)** — Damit sind beide Hilfstupel des priorisierten Zweigs, (d_Ω,q)=(0,1) und (1,0), charakteristikfrei unvereinbar mit den Rahmenidentitäten. Der Widerspruch benutzt Gram nur über die Defektgerade (G10); er lässt sich auch rein aus der exakten Paarraumdimension (G4) ableiten.

## 5. Die B=1,R=0-Zweige mit k_H≥10

**hergeleitet (Prosa)** — Nun ist E=ker ψ|H dreidimensional. Wähle χ∈H* mit ker χ=E. Weil R=0 (generische Richtung) und EE=0, verschwinden u₁,u₂ auf E. Die gerichteten Paare gehören ebenfalls zu 𝒟: Sie sind bis auf das gemeinsame Vorzeichen globale Brent-Paare auf den Richtungssyzygien. Auf E gilt w_i=0, entweder aus (2) oder aus Injektivität der ersten Projektion von 𝒟. Für zwei Skalare κ₁,κ₂ gilt somit

\[
 u_i(h)=\kappa_i\chi(h) f,\qquad
 w_i(h)=\kappa_i\chi(h) w \quad(i=1,2).
\tag{G14}
\]

**hergeleitet (Prosa)** — Nicht beide κ_i sind null. Denn bei B=1 und einer guten Richtung mit c_λ auf Ω überall ungleich null ist c_λψ(H)≠0, also mindestens ein gerichteter Paarfehler ungleich null. Da die erste Paarprojektion injektiv und der Richtungsfehler linear in der Richtung ist (auf H), folgt die Behauptung.

**hergeleitet (Prosa)** — Wähle h∈H mit χ(h)=1 und die gemischte Koszul-Syzygie j=(0,a₂h,−a₁h). Aus der Fehlerdefinition folgt direkt

\[
 u_B(j)=a_1u_2(h)-a_2u_1(h)
       =(\kappa_2 a_1-\kappa_1 a_2)f.
\tag{G15}
\]

**hergeleitet (Prosa)** — Zur Vorzeichenkontrolle: Θ(j)=(b₁a₂−b₂a₁)h=(c₁a₂−c₂a₁)h, und genau dieser Ausdruck tritt bei Expansion von a₁π(a₂h)−a₂π(a₁h) zusätzlich zur rechten Fehlerdifferenz auf. Wegen (G10) ist die rechte Seite in Ff. Also existiert κ₀∈F mit

\[
 D(a)f=0,
 \qquad D=\kappa_2X_1-\kappa_1X_2-\kappa_0X_0\ne0.
\tag{G16}
\]

**hergeleitet (Prosa)** — Dabei f∈K′ ist nicht null. Das widerspricht dem Annullatorverbot (25) aus Restprofile §5.2 für k_H≥10. Bemerkenswert: ν=1 verhindert zwar die dortige alte U-Sättigungsrechnung für ν=0, aber die gemischte Koszul-Identität liegt trotzdem in ℒ, welche hier eindimensional ist. Deshalb ist die frühere Einschränkung ν=0 nicht nötig. Auch die mögliche Ungleichheit A≠ℒ bei q=1 ändert nichts.

### 5.1 Eigenständige Kontrolle des verwendeten Annullatorverbots

**hergeleitet (Prosa)** — Diese Kontrolle erfolgt, um den Ausschluss nicht nur auf ein zitiertes neues Prosalemma zu stützen. Schreibe P=F[X₀,X₁,X₂], P_j für die homogenen formalen Formen. Setze j_H=12−k_H∈{1,2}; dann dim G₀=j_H−1 bei J=HP₁⊕G₀. Die Präsentationen aus Restprofile (24) haben Quellen (H⊗P₂)⊕(G₀⊗P₁) für S und (H⊗P₃)⊕(G₀⊗P₂) für C. Ihre Kerndimensionen sind 3j_H bzw. 6j_H, da dim H=4, dim S=21, dim C=34. Der lineare H-Relationsraum hat Basis R₁,...,R_{j_H} aus homogenen linearen Spalten in P⁴.

**hergeleitet (Prosa)** — Jede nichtnullige lineare Relationsspalte ist primitiv: Hätte sie einen gemeinsamen nichtkonstanten Faktor, wäre sie eine nichtnullige konstante Spalte mal einer Linearform. Das würde eine nichtnullige H-Linearkombination durch diese Linearform annullieren, entgegen K35a. Zwei primitive gleichgradige Spalten, die über dem Quotientenkörper proportional sind, sind bereits über F proportional (Kürzen des Bruchs im faktoriellen Ring P). Daher sind die R_i über dem Quotientenkörper unabhängig. Ihre linearen und quadratischen Polynom-Multiplikate füllen folglich bereits die gesamten Kerne der beiden Präsentationen; insbesondere gibt es dort keine Relation mit nichtnulliger G₀-Komponente.

**hergeleitet (Prosa)** — Behauptung: Für jede nichtnullige homogene Linearform D sind die Bilder der R_i modulo D über dem Quotientenkörper von P/(D) unabhängig. Bei j_H=1 ist dies Primitivität. Bei j_H=2 sind beide Restspalten nicht null. Bei Abhängigkeit kann man eine Restzeile wählen, in der mindestens ein Eintrag ungleich null ist; die beiden dortigen Einträge liefern lineare A,B mit A R₁+B R₂≡0 mod D, nicht beide durch D teilbar (Vorzeichen entgegengesetzt wählen). Dann ist R=(A R₁+B R₂)/D eine homogene lineare Spalte. Ihre Auswertung gehört zu HP₁⊆J und wird von D(a) annulliert. Nach K35a muss die Auswertung null sein, also R eine konstante Kombination c₁R₁+c₂R₂. Quotientenkörperunabhängigkeit liefert A=Dc₁ und B=Dc₂, Widerspruch. Die Argumentation ist charakteristikfrei.

**hergeleitet (Prosa)** — Sei jetzt x∈S=K′ mit D(a)x=0. Wähle seine formale quadratische Darstellung Q mit G₀-Komponente Q₀ (vom Grad eins). Dann ist (DQ,DQ₀) eine kubische Kernrelation. Die Kernbeschreibung zwingt DQ₀=0 und somit Q₀=0. Außerdem DQ=Σ_i P_i R_i mit P_i quadratisch. Modulo D folgt aus der eben gezeigten Unabhängigkeit D|P_i für alle i. Daher Q=Σ_i(P_i/D)R_i und x=0. Das kontrolliert (25) in der benötigten Allgemeinheit, ohne sich auf 2≠0 zu stützen.

**hergeleitet (Prosa)** — Anwendung auf (G16) schließt die Projektionen (11,21,1,0,1,0) und (10,18,1,0,1,0) mit jeweils beiden (d_Ω,q)-Verteilungen und in beiden Charakteristiken aus.

## 6. Letzter Zweig (9,15,1,0,1,0), Charakteristik zwei

**hergeleitet (Prosa)** — Für k_H=9 gibt es drei lineare H-Relationsspalten. Das Annullatorverbot aus §5.1 ist dafür nicht verfügbar; seine Erweiterung auf drei Spalten wird nicht unterstellt. Stattdessen benutze ich die zweite Komponente der Gram-Fehlergeraden zusammen mit dem Diagonalkern. Es gilt dim E=3, EE=0, W=0 und L=15. Bezeichne mit K₂(E) den Kern der quadratischen Auswertung auf E⁶ in der Reihenfolge (0,1,2,11,12,22). Sein Bild ist in HP₂ enthalten; daher

\[
 \dim K_2(E)\ge 6\dim E-L=18-15=3.
\tag{G17}
\]

### 6.1 Der fehlerfreie Teil des quadratischen Kerns

**hergeleitet (Prosa)** — Für x∈K₂(E) setze wie in Restprofile (7)

\[
 T_x=\begin{pmatrix}x_0&x_1&x_2\\0&x_3&x_4\\0&0&x_5\end{pmatrix},
 \quad j(x)=T_xa,\quad G(x)=(T_x+T_x^T)a.
\tag{G18}
\]

**hergeleitet (Prosa)** — Hier ist a=(1,a₁,a₂)ᵀ, alle Produkte punktweise. Sowohl j(x) als auch G(x) liegen in J³₀, weil ihre Komponenten in J liegen und aᵀT_xa=0 bzw. aᵀ(T_x+T_xᵀ)a=2aᵀT_xa=0. Die beiden Abbildungen sind linear. Auf E sind ψ=u₁=u₂=0, weshalb auf Ω für e∈E, i=0,1,2 gilt π(a_i e)=−b_i e. Für i=0 ist dies ψ=0, für i=1,2 folgt es aus (2).

**hergeleitet (Prosa)** — Direktes Einsetzen in die globale Fehlerformel ergibt auf Ω

\[
 u_B(j(x))|_\Omega=-b^T(T_x+T_x^T)a|_\Omega
                  =-\Theta(G(x)).
\tag{G19}
\]

**hergeleitet (Prosa)** — Im Detail: π(j_i(x))|Ω=−Σ_k b_k(T_x)_{ik}|Ω. Damit ist Σ_i a_iπ(j_i(x))|Ω=−aᵀT_x b|Ω=−bᵀT_xᵀa|Ω; Subtraktion von Θ(j(x))=bᵀT_xa liefert (G19). Das stimmt mit (8) im Spezialfall EE=0 überein und benötigt dessen allgemeine Fassung nicht.

**hergeleitet (Prosa)** — Betrachte nun das lineare Funktional τ∘j aus (G10) auf K₂(E). Sein Kern 𝒟₀ erfüllt

\[
 \dim\mathscr D_0\ge\dim K_2(E)-1\ge2.
\tag{G20}
\]

**hergeleitet (Prosa)** — Für x∈𝒟₀ verschwinden gleichzeitig u_B(j(x)) und w_B(j(x)), nicht nur der erste Fehler auf Ω. Aus (G19) und Θ-Injektivität folgt G(x)=0. Dies ist der neue entscheidende Schritt: Ein einziger verlorener Skalar im Gram-Defekt genügt, um beide globalen Fehler zu entfernen. Es braucht keine Annahme f|Ω≠0.

**hergeleitet (Prosa)** — In Charakteristik zwei geben die letzten beiden Zeilen von G(x)=0 die Gleichungen x₁+a₂x₄=0 und x₂+a₁x₄=0. Da x₁,x₂,x₄∈E⊆H, ist x₄∈W=0. Also x₁=x₂=x₄=0. Somit bestehen sämtliche x∈𝒟₀ ausschließlich aus den Diagonalkomponenten (e₀,e₁,e₂)=(x₀,x₃,x₅)∈E³ mit

\[
 \sum_i a_i^2 e_i=0,\qquad \sum_i b_i^2 e_i=0\quad\text{auf }\Omega.
\tag{G21}
\]

**hergeleitet (Prosa)** — Die erste Gleichung gilt global aus der quadratischen Relation. Die zweite folgt direkt aus w_B(j(x))=0 und π(a_i e_i)|Ω=−b_i e_i|Ω, da j(x)=(e₀,a₁e₁,a₂e₂). Also ist (G21) keine zusätzliche Annahme an den quadratischen Kern.

### 6.2 Diagonalkern über einem dreidimensionalen E hat höchstens Dimension eins

**hergeleitet (Prosa)** — Das Argument von Restprofile §2.1 lässt sich hier auf E übertragen, obwohl d=1 und ψ(H) nicht null sind. Entscheidend sind nur W=0, Θ-Injektivität und (G21). Über Ω sind a,b unabhängig, also auch a^[2],b^[2]. Schreibe n_ω=a_ω×b_ω. Aus (G21) folgt an jeder Ω-Stelle

\[
 (e_0,e_1,e_2)(\omega)=\lambda_\omega n_\omega^{[2]},
\tag{G22}
\]

**hergeleitet (Prosa)** — wobei λ_ω=0 zulässig ist. Die Abbildung H³→F^Ω, (h₀,h₁,h₂)↦Σ_i n_i h_i, ist injektiv: Sie ist bis auf Vorzeichen und Permutation Θ∘Δ, und dim Δ(H³)=3n−s=12=dim H³. Die n_i verschwinden auf Y. Die Injektivität bleibt bei Körpererweiterung erhalten.

**hergeleitet (Prosa)** — Erweitere den Körper für diesen linearen Kerntest zum algebraischen Abschluss. Alle Räume und Bedingungen hier sind durch lineare Gleichungen gegeben; ihre Dimensionen, W=0 und die Injektivitäten bleiben erhalten. Angenommen, ein nichtnulliges Tripel in 𝒟₀ habe linear abhängige Komponenten, also Σ_i l_i e_i=0 mit l≠0. Wähle Quadratwurzeln √l_i im erweiterten Körper. An jeder Ω-Stelle, an der mindestens eine Komponente e_i nicht null ist, liefert (G22) die Gleichung Σ_i √l_i n_i=0 (Quadrat gleich null im Körper). Wähle eine global nichtnullige Komponente e_j. Dann ist

\[
 \sum_i n_i(\sqrt{l_i}\,e_j)=0
\tag{G23}
\]

**hergeleitet (Prosa)** — global: auf Ω folgt es aus der letzten Gleichung oder aus e_j=0, auf Y aus n_i=0. Das widerspricht der gerade kontrollierten Injektivität auf H³, denn e_j≠0 und mindestens ein √l_i≠0. Somit hat jedes Nichtnulltripel in 𝒟₀ drei unabhängige Komponenten in E, auch über dem algebraischen Abschluss.

**hergeleitet (Prosa)** — Fixiere eine Basis von E. Die Tripel entsprechen 3×3-Koeffizientenmatrizen. Jede Nichtnullmatrix des linearen Raums 𝒟₀ ist nach (G23) invertierbar. Hätte der Raum zwei unabhängige Matrizen A,B, so wäre det(A+tB) ein Polynom vom Grad drei mit nichtverschwindendem Leitkoeffizienten det B. Es hat über dem algebraischen Abschluss eine Nullstelle, an der A+tB nicht null ist (Unabhängigkeit), aber singulär. Widerspruch. Also

\[
 \boxed{\dim\mathscr D_0\le1.}
\tag{G24}
\]

**hergeleitet (Prosa)** — (G24) widerspricht (G20). Damit fällt auch (9,15,1,0,1,0) bei 2=0, und zwar für beide Verteilungen (d_Ω,q). Der Schluss ist eine neue Verwendung des Diagonalkernarguments von §2.1: Statt d=0 braucht man auf E nur die gerichteten ersten Fehler null und einen höchstens eindimensionalen globalen Paarfehler. In dieser Situation mit dim E=3, W=0 folgt allgemeiner in Charakteristik 2 bereits dim K₂(E)≤2, also dim EP₂≥16. Die Schranke folgt unmittelbar aus (G20) in der Form dim K₂(E)−1≤dim 𝒟₀ und (G24). Sie gilt hier auch, wenn L≥18; nur L=15 führt zum Widerspruch.

## 7. Endliche Abzählung: vollständiger Code und Rohausgabe

**hergeleitet (Prosa)** — Die folgende reduzierte Schleife wurde mit Python 3 ausgeführt. Sie benutzt die in §2 abgeleiteten Bedingungen und die einschlägigen alten/neuen Kernbudgets aus Restprofile §0 und §9. Sie ist keine algebraische Suche; die weiter oben hergeleiteten Ausschlüsse werden absichtlich nicht als Filter angewendet, damit die acht bzw. sechs Ausgangstupel sichtbar sind. `delta` ist der in Restprofile §9 für E₁₁ benutzte obere Diagonalverlust; bei k_H=11 ist er null. Die Nullparameter werden nicht nochmals durchlaufen.

```python
from itertools import product

# Reduced system derived from (3), (4), (5), (6), (14)-(17)
# for E11 = (4,0,1,0,0,4,0), Delta_A=1.
# qY is forced to 1; p,sigma,uS,aU,ab,t are forced to 0.
for char2 in (True, False):
    out = []
    for k, u, dO, q, nu, eps, B, R, eo, eta in product(
            range(7,12), range(2), range(2), range(2),
            range(2), range(2), range(2), range(2), range(2), range(2)):
        L = 3*k-12
        if u+dO+q != 1: continue
        ell0 = dO+q-u
        if ell0 < 0: continue
        # u=0 by ell0 >= 0; then sigma=0 and eps=nu.
        if u != 0 or eps != nu or nu > ell0: continue
        if B+R > eps: continue
        if R and ell0 < 1: continue
        if eo > min(1,2*R) or eta > eo: continue
        N = 4-B
        if 3*N-eta > k: continue
        if 6*N > L+3*B+3*eta: continue
        qY = min(ell0,4*nu)
        delta = min(8+B,2*N,4+B) if char2 and k != 11 else 0
        if 6*N > L+qY+3*eo+delta: continue
        out.append((k,L,B,R,nu,u,dO,q,eps,eo,eta,qY))
    print('2=0' if char2 else '2!=0')
    print('(k_H,L,B,R,nu,u,dOmega,q,epsilon,eOmega,eta,qY)')
    for a in out: print(a)
    print('count =',len(out))
```

**hergeleitet (Prosa)** — Rohausgabe des Aufrufs `python /tmp/e11_delta1.py; printf 'exitcode=%s\n' "$?"`:

```text
2=0
(k_H,L,B,R,nu,u,dOmega,q,epsilon,eOmega,eta,qY)
(9, 15, 1, 0, 1, 0, 0, 1, 1, 0, 0, 1)
(9, 15, 1, 0, 1, 0, 1, 0, 1, 0, 0, 1)
(10, 18, 1, 0, 1, 0, 0, 1, 1, 0, 0, 1)
(10, 18, 1, 0, 1, 0, 1, 0, 1, 0, 0, 1)
(11, 21, 0, 1, 1, 0, 0, 1, 1, 1, 1, 1)
(11, 21, 1, 0, 1, 0, 0, 1, 1, 0, 0, 1)
(11, 21, 0, 1, 1, 0, 1, 0, 1, 1, 1, 1)
(11, 21, 1, 0, 1, 0, 1, 0, 1, 0, 0, 1)
count = 8
2!=0
(k_H,L,B,R,nu,u,dOmega,q,epsilon,eOmega,eta,qY)
(10, 18, 1, 0, 1, 0, 0, 1, 1, 0, 0, 1)
(10, 18, 1, 0, 1, 0, 1, 0, 1, 0, 0, 1)
(11, 21, 0, 1, 1, 0, 0, 1, 1, 1, 1, 1)
(11, 21, 1, 0, 1, 0, 0, 1, 1, 0, 0, 1)
(11, 21, 0, 1, 1, 0, 1, 0, 1, 1, 1, 1)
(11, 21, 1, 0, 1, 0, 1, 0, 1, 0, 0, 1)
count = 6
exitcode=0
```

## 8. Folgerung und Prüfgrenzen

**hergeleitet (Prosa)** — Unter den übernommenen Rahmenidentitäten führt jede Möglichkeit Δ_A=1 in E₁₁ zum Widerspruch. Auch Δ_A=0 ist unmittelbar unmöglich: Dann u=d_Ω=q=0, ℓ₀=0 und der Paarraum 𝒟 null. Folglich B=R=0 und der lineare Kerntest (6) erzwingt k_H≥12>11. Damit lautet die gewonnene notwendige Bedingung für E₁₁, falls ein solches Verfahren existiert, Δ_A≥2, also |Ω|≥14. Kein Schluss auf einen Ausschluss des gesamten Profils.

**offen** — Für die Gegenlesung besonders wichtig: (i) (G6)–(G10), insbesondere welche Gram-Faktorgerade zu K′ gehört; (ii) in (G12) der globale Vergleich der Koeffizienten, der f|Ω≠0 nur in B=0,R=1 benötigt; (iii) die Kernpräsentationen für das Annullatorverbot und ihre Reduktion modulo D; (iv) in (G19)–(G24) die gleichzeitige Fehlerfreiheit durch nur eine lineare Bedingung und die Anwendung der vollen Koszul-Injektivität nach Körpererweiterung. Die früheren globalen SC/FE-Identitäten, K35a, Θ-Injektivität und dim Δ(H³)=3n−s wurden als Eingänge aus Restprofile benutzt, nicht aus allen vorgelagerten Lean-Dateien neu geprüft. Keine Aussage über die anderen Profile oder über Δ_A≥2.

**hergeleitet (Prosa)** — Abschlusstabelle (die Kennzeichnung „Widerspruch“ ist nur das Ergebnis dieser Prosa-Lesung, keine Stufeneinordnung):

| Teilaufgabe/Zweig | 2=0 | 2≠0 | Ergebnis bzw. tragender Schritt |
|---|---:|---:|---|
| Δ_A=g+u+d_Ω+q | — | — | (G1)–(G3), stimmt |
| Gram-Form und Fehlergerade | — | — | (G6)–(G10), 𝒟≅ker Y_A, ℒ=Ff |
| (11,21,0,1,1,0) | 2 | 2 | Widerspruch: Spur α=2α, α≠0 (§4) |
| (11,21,1,0,1,0) | 2 | 2 | Widerspruch: nichtnulliger affiner Annullator in K′ (§5) |
| (10,18,1,0,1,0) | 2 | 2 | derselbe Widerspruch (§5) |
| (9,15,1,0,1,0) | 2 | 0 | Widerspruch: dim 𝒟₀≥2 und ≤1 (§6) |
| Summe der Δ_A=1-Hilfstupel | 8 | 6 | alle obigen Zweige erhalten einen Widerspruch, Gegenlesung ausstehend |
| E₁₁ mit Δ_A≥2 | — | — | offen in dieser Lesung; nicht untersucht |
