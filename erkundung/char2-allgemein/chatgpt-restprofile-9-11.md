Außerhalb der Stufen, ungeprüft, kein Status.

> Abgelegt vom Begleitchat. Antwort von ChatGPT (Fenster der Restprofile) zu m = 9, 10, 11, von Justus übergeben.

# Kleine Restprofile m = 9, 10, 11 — Kern, Richtungssättigung und Polynomstruktur

**übernommen (Quelle)** — Repository `Justus42/matmul-rank-n2m`, `main`, Lesestand [`9e85e50c5d008834aeef5d802ef33395b352778d`](https://github.com/Justus42/matmul-rank-n2m/commit/9e85e50c5d008834aeef5d802ef33395b352778d). Grundlage sind die bisherigen Arbeiten in `erkundung/char2-allgemein/`, insbesondere `chatgpt-restprofile-15-16.md`, `chatgpt-c16.md`, die Berichte der Pakete 14 und 15 (`erkundung/steigung-150-31/lean/paket-15/bericht-15.md`), Fables `erkundung/fable-char2/fable-char2-fallA-antwort.md`, `erkundung/fable-m11/fable-m11-rho-antwort.md`, `erkundung/astra-lage-10/chatgpt-m11-kegelschnitt.md` sowie die unten gesondert bezeichneten älteren Restfallarbeiten. DIM1/DIM2 und Rahmenkonventionen wie in der Vorarbeit und `erkundung/steigung-150-31/uebergabe-chatgpt.md` sowie `SlopeDimensionsIntegrated.lean`.

**hergeleitet (Prosa)** — Ergebnis: Die ganzzahlige Restliste umfasst nach den hier entwickelten Filtern in Charakteristik 2 noch ein, zwei bzw. vier Profile für m=9,10,11. In anderer Charakteristik sind es zunächst null, zwei bzw. vier; unter zusätzlicher Übernahme der bereits vorhandenen älteren Prosaausschlüsse verbleiben null, eins bzw. zwei. Die neuen Filter sind nicht bloß eine Wiederholung der C16-Rechnung. Insbesondere erhalten wir für die drei Null-Defekt-Profile mit n=3 eine einheitliche Schranke dim K₂(H)≤1 in Charakteristik 2, einen verbesserten Richtungsabschluss für die kleinen positiven Profile und einen Sättigungsausschluss unter Minimalität. Für den s=2-Fall bei m=11 ergibt der Gradientensatz eine zusätzliche konkrete Bedingung im fünf-dimensionalen Quadrikideal.

**offen** — Kein vollständiger Ausschluss eines der drei noch offenen Rangziele. Keine tatsächliche Brent-Zerlegung für einen Restzweig gefunden oder gesucht. Die Aufzählung zählt notwendige Hilfsdimensionen, keine Algorithmen. Die allgemeine Fassung von (16), die neue Kopplungsrechnung und die hier ergänzten Prosaargumente benötigen Gegenlesung; laut Bericht 15 wurde von (16) bislang der Spezialfall B=0, EE=0, h*=0 in Lean umgesetzt. Keine Repo-Änderung, kein Lean-Lauf, keine Wiederholung der laufenden C16-Aufträge. Ältere Ausschlüsse werden nicht stillschweigend auf Charakteristik 2 übertragen.

## 0. Rahmen und Notation

**übernommen (Quelle)** — Unendlicher bewegter SC/FE-Rahmen F=k(z), bei Bedarf Erweiterung des Konstantenkörpers. Alle Vektorprodukte sind koordinatenweise. a=(1,a₁,a₂), b=(b₀,b₁,b₂), c_i=b_i−a_i b₀, Ω der Rang-2-Träger, Y sein Komplement. V=F^r, J=im Q, π(Qξ)=pξ, H={h∈J:a₁h,a₂h∈J}, W=V₀={h∈H:a₁h,a₂h∈H}, I={h∈W:a₁h,a₂h∈W}. K′=ker Γ, S=JP₁, C=K″=K′P₁, P:V→V/C. P_j bezeichnet die ausgewerteten homogenen Formen vom Grad j in X₀,X₁,X₂ mit X₀=1. U=K′∩F^Ω, U_S=S∩U, L₀=ker(Pb₀|K′), A=S∩L₀. Schreibe k_H=dim HP₁, L=dim HP₂ (im Skript k,L), n=dim H, s=dim W, v=n−s.

**übernommen (Quelle)** — Mit ρ_J=dim J³₀, Z=Θ(J³₀), Θ(j)=Σ b_i j_i, gelten

\[
\begin{aligned}
&\dim K'=r-3m,\quad \dim S=r-3m-g,\quad \rho_J=3m-\dim S,\\
&Z\subset F^\Omega,\quad Z\cap K'=0,\quad \Theta|_{J^3_0}\text{ injektiv},\\
&\dim C=\dim K'+\rho_J+d=3m+g+d,\quad \dim A=d,\quad\dim L_0=g+d,\\
&\Delta(f,g,k)=(a_1f+a_2g,-f+a_2k,-g-a_1k),\\
&\dim\Delta(H^3)=3n-s,\quad h^*=\rho_J-3n+s.
\end{aligned}
\tag{1}
\]

**übernommen (Quelle)** — K35a, K35b, Paket 15: Für jeden Nichtnullvektor in J bzw. H bzw. W bzw. I sind die Monommultiplikate vom Grad 1 bzw. 2 bzw. 3 bzw. 4 unabhängig, mit Dimensionen 3,6,10,15. Für H-Teilräume X der Dimension mindestens zwei gilt dim XP₁≥dim X+3. Die Abbildung (x,y)↦c₁x+c₂y auf H² ist injektiv und bleibt es modulo K′. Setze Z_H=c₁H+c₂H⊆Z.

**übernommen (Quelle)** — ψ(j)=(π(j)+b₀j)|Ω, E=ker(ψ|H), ℬ=ψ(H), B=dim ℬ, N=n−B, T=W∩E, t=dim T. EE=u₁(E)+u₂(E), η=dim((EE|Ω)∩Z_H), e_Ω=dim EE|Ω. Nullfortsetzung von Einschränkungen ist jeweils gemeint. Für eine Richtung λ sei H_λ=J∩a_λ⁻¹J. Die gerichteten Fehler und Liftidentität sind

\[
\begin{aligned}
u_\lambda(h)&=\pi(a_\lambda h)-a_\lambda\pi(h)+c_\lambda h,\\
w_\lambda(h)&=b_0\pi(a_\lambda h)-b_\lambda\pi(h),\\
b_0u_\lambda(h)-w_\lambda(h)&=c_\lambda\psi(h),\\
\psi(a_i h)&=a_i\psi(h)+u_i(h)|_\Omega-c_i h\quad(h\in H).
\end{aligned}
\tag{2}
\]

**übernommen (Quelle)** — In der dritten Gleichung wird ψ auf J benutzt, c_λ ist auf Y null. Eine gute Richtung wird zusätzlich generisch gewählt, insbesondere mit c_λ überall ungleich null auf Ω, maximalen beteiligten Rängen und a_λ trennend auf den verschiedenen a-Punkten von Ω. Die endlich vielen Ausnahmerichtungen werden nach einer Konstantenkörpererweiterung vermieden. Es seien R=rk(u_λ|E), ε=rk(u_λ|H_λ), ν=rk(u_λ|_Y auf H_λ), W_λ=w_λ(ker u_λ), σ=dim W_λ, p=dim P(b₀W_λ), q=dim P(F^Ω), q_Y=rk(u_Brent|Y). R=0 bedeutet insbesondere EE=0; R=1,d=1 bedeutet EE=A. Das Paarbild auf H hat Rang B+R, das auf H_λ Rang ε+σ.

**übernommen (Quelle)** — Die bisherigen skalaren Schranken (Paket 14 und frühere Arbeiten) sind

\[
\begin{gathered}
x=5r-24m=v+g+2d+2e+h^*,\\
5s=3m-8x+10g+15d+15e+5h^*,\\
s>0\Rightarrow v\ge2,\quad s\ge2\Rightarrow v\ge3,\quad s\le3g+6d,\\
s\le2(\epsilon+\sigma),\quad \epsilon\le g+2d,\quad \sigma\le d+p,\quad p\le q\le g+d,\\
\nu+\sigma\le g+2d,\quad B+R\le\epsilon+\sigma,\quad s\le t+B,\\
2t\le B+\min(d,2R,2\nu),\quad EE\subset A.
\end{gathered}
\tag{3}
\]

**übernommen (Quelle)** — Bei d=0 mit FE gelten s=B=q=0 und alle Brent-/Richtungsfehler verschwinden (P11); bei R=ν=0,B=2t folgt s≤t. Bei 2≠0 gilt zusätzlich σ≤ε−ν. Das alte bzw. modifizierte quadratische Budget und die allgemeine neue Kernabrechnung sind

\[
\begin{aligned}
6N&\le L+q_Y+3e_\Omega+\delta_T,&q_Y&\le4\nu+h^*,\\
\delta_T&\le\min(2v+B,2N,h^*+v+B)\quad(2=0),&\delta_T&=0\quad(2\ne0),\\
\dim K_2(E)&\le h^*+3B+3\eta-s,&6N&\le L+h^*+3B+3\eta-s.
\end{aligned}
\tag{4}
\]

**übernommen (Quelle)** — Hier ist δ_T die Nullität des Dreieckszeugen in der früheren Fassung; die letzte Zeile ist (16) von `chatgpt-restprofile-15-16.md`. Sie ist eine charakteristikfreie Prosaabschätzung, nicht in der vollen Allgemeinheit ein Satz von Paket 15. Zudem δ_T≤dim D_H mit D_H=ker[H|a₁²H|a₂²H] auf H³, da der Restkern des Dreieckszeugen aus reinen Diagonalrelationen besteht. Die alte quadratische Kernschranke in Charakteristik ≠2 hat keinen Diagonalverlust.

## 1. Vollständige ganzzahlige Ausgangsliste

**hergeleitet (Prosa)** — Für m=9,10,11 ist die Yang-Untergrenze jeweils r=44,49,54, also r=5m−1. Die Werte x sind 4,5,6. Ein Verfahren kürzerer Länge ist bereits durch Yang ausgeschlossen. Deshalb ist die Aufzählung am einzigen kritischen r ausreichend. Ein Verfahren dieser Länge ist, falls es existiert, in jedem betrachteten Erweiterungskörper minimal. Insbesondere darf kein Summand gestrichen werden können. Das wird im Sättigungsargument wichtig.

**hergeleitet (Prosa)** — Die Enumeration aus DIM1/DIM2, Nichtnegativität, K39a/b, P11 und s≤3g+6d liefert folgende Ausgangsliste. Die Profilreihenfolge bleibt (v,g,d,e,h*,n,s). Namen A_m usw. sind nur lokale Bezeichner dieses Dokuments; A₉ entspricht Fables Fall A.

| m | Name | Profil |
|---:|---|---|
| 9 | A₉ | (3,0,0,0,1,3,0) |
| 10 | A₁₀ | (3,0,0,0,2,3,0) |
| 10 | B₁₀ | (3,0,1,0,0,4,1) |
| 10 | C₁₀ | (4,1,0,0,0,4,0) |
| 11 | A₁₁ | (3,0,0,0,3,3,0) |
| 11 | B₁₁ | (3,0,1,0,1,4,1) |
| 11 | C₁₁ | (3,1,1,0,0,5,2) |
| 11 | D₁₁ | (4,0,0,1,0,4,0) |
| 11 | E₁₁ | (4,0,1,0,0,4,0) |
| 11 | F₁₁ | (4,1,0,0,1,4,0) |

**hergeleitet (Prosa)** — In sämtlichen Profilen s≤2, also I=0: für 0≠h∈I läge hP₁ mit Dimension 3 in W. Der Innenraumfilter (7) liefert k_H≤3v, außerdem n+3≤k_H≤m. Die quartische Unabhängigkeit auf I ist deshalb nicht direkt einsetzbar; das ist ein wesentlicher Unterschied zu den größeren Fällen. Aus der Summenabbildung (HP₁)³→HP₂, deren Kern in J³₀ liegt und Δ(H³) enthält, folgt

\[
3k_H-\rho_J\le L\le3k_H-\rho_J+h^*,\qquad L\le\min(\dim S,n+5v).
\tag{5}
\]

**hergeleitet (Prosa)** — Die Aufzählung im Anhang enthält diese Schranken, (3), (4) und die in den folgenden Abschnitten hergeleiteten weiteren notwendigen Bedingungen. Vorher/Nachher in der Ausgabe sind zwei Filterstufen desselben Programms (die exakten Wachstumsintervalle werden in beiden benutzt), nicht eine historische Zählung aus Paket 15. Die Zählwerte beziehen sich auf das volle Hilfsdimensionentupel; Projektionen der ausgegebenen Mengen sind nicht unabhängig kombinierbar.

## 2. Neues lineares Kernlemma und die d=0-Profile

**hergeleitet (Prosa)** — Definiere K₁(E)=ker[(e₀,e₁,e₂)↦e₀+a₁e₁+a₂e₂] auf E³. Anwendung von ψ_J auf die Relation unter Benutzung von (2) liefert

\[
c_1e_1+c_2e_2=(u_1(e_1)+u_2(e_2))|_\Omega.
\]

**hergeleitet (Prosa)** — Die kombinierte c-Injektivität macht diese Abbildung auf K₁(E) injektiv: Bei null sind e₁=e₂=0, dann e₀=0. Ihr Bild liegt in (EE|Ω)∩Z_H. Also

\[
\boxed{\dim K_1(E)\le\eta,\qquad 3(n-B)-\eta\le k_H.}
\tag{6}
\]

**hergeleitet (Prosa)** — Für d=0 sind E=H, EE=0, η=0, also HP₁=H⊕a₁H⊕a₂H und k_H=3n. Damit fallen C₁₀, D₁₁, F₁₁ charakteristikfrei, da 3n=12>m. Alternativ liefert (4) für diese Profile 6n≤dim S+h*, ebenfalls ein Widerspruch. Das sind die drei n=4-Profile mit d=0.

### 2.1 Der diagonale Kern für n=3 in Charakteristik 2

**hergeleitet (Prosa)** — Es bleiben die Null-Defekt-Profile A₉,A₁₀,A₁₁ mit n=3, s=g=d=e=0, h*=m−8. In Charakteristik ≠2 ergibt das alte Budget L=18; bei m=9 ist dim S=17, also fällt A₉. Für Charakteristik 2 geben wir eine gemeinsame schärfere Kernschranke als die bloße Anwendung von (16).

**hergeleitet (Prosa)** — Für x=(x₀,x₁,x₂,x₃,x₄,x₅)∈K₂(H), also x₀+a₁x₁+a₂x₂+a₁²x₃+a₁a₂x₄+a₂²x₅=0, setze

\[
T_x=\begin{pmatrix}x_0&x_1&x_2\\0&x_3&x_4\\0&0&x_5\end{pmatrix},\quad
\mathbf a=(1,a_1,a_2)^T,\quad j=T_x\mathbf a,\quad G(x)=(T_x+T_x^T)\mathbf a.
\tag{7}
\]

**übernommen (Quelle)** — Die Dreieckskopplung von C16, mit Zeilenfehlern f_i=u₁((T_x)_{i1})+u₂((T_x)_{i2}), lautet auf Ω

\[
\Theta(G(x))+u_{\rm Brent}(j)=\sum_i a_i f_i.
\tag{8}
\]

**hergeleitet (Prosa)** — Bei d=0 verschwinden beide Fehlerseiten; Θ ist injektiv und trägt auf Ω. Also G(x)=0. In Charakteristik 2 folgen aus den letzten beiden Zeilen x₁=a₂x₄, x₂=a₁x₄. Weil x₁,x₂,x₄∈H, liegt x₄∈W=0. Daher x₁=x₂=x₄=0. Jeder quadratische Kernvektor ist rein diagonal. Schreibe ihn als (h₀,h₁,h₂)∈H³ mit Σa_i²h_i=0. Aus w_Brent=0 für (h₀,a₁h₁,a₂h₂) und π(a_i h)=−b_i h auf Ω (2, ψ=u_i=0) folgt

\[
\sum_i b_i^2 h_i=0\quad\text{auf }\Omega.
\tag{9}
\]

**hergeleitet (Prosa)** — Schreibe \(\mathbf n=a\times b=(a_1b_2-a_2b_1,-c_2,c_1)\). Auf Ω sind a,b unabhängig, deshalb auch a^[2],b^[2] (nichtverschwindender Minor und Frobenius). Die beiden Gleichungen implizieren punktweise

\[
(h_0(\omega),h_1(\omega),h_2(\omega))=\lambda_\omega\mathbf n_\omega^{[2]}.
\tag{10}
\]

**hergeleitet (Prosa)** — Der entscheidende Zusatz ist, dass die drei Komponenten jedes von null verschiedenen Diagonalkernvektors unabhängig in H sind. Angenommen, Σ l_i h_i=0 mit l≠0. Erweitere den Körper, sodass die l_i Quadratwurzeln besitzen (lineare Kerne, Ränge, s und Θ-Injektivität bleiben erhalten). Aus (10) folgt auf jeder Stelle von Ω, auf der mindestens ein h_i nicht null ist, Σ√l_i n_i=0. Auf Y gilt n_i=0. Wähle eine nichtverschwindende Komponente h_j. Dann ist

\[
\sum_i n_i(\sqrt{l_i}\,h_j)=0.
\]

**hergeleitet (Prosa)** — Aber die Abbildung H³→F^Ω, (z_i)↦Σ n_i z_i, ist injektiv: bis zu Vorzeichen und Permutation ist sie Θ∘Δ; Δ|H³ hat Kern W=0, Θ ist injektiv auf J³₀. Widerspruch. Dies schließt eine abhängige Komponententripel auch nach algebraischer Körpererweiterung aus.

**hergeleitet (Prosa)** — Fixiere eine Basis von H (n=3) und identifiziere jedes Diagonaltripel mit seiner 3×3-Koeffizientenmatrix. Der Kernraum ist ein linearer Raum solcher Matrizen, dessen jede Nichtnullmatrix invertierbar ist, auch nach Übergang zum algebraischen Abschluss. Hätte er zwei unabhängige Matrizen M,N, wäre det(M+tN) ein Polynom vom Grad drei mit nichtverschwindendem Leitkoeffizienten det N. An einer Nullstelle ergäbe sich eine nichtnullige singuläre Matrix im Kernraum. Also

\[
\boxed{\dim K_2(H)\le1,\qquad L=18-\dim K_2(H)\in\{17,18\}.}
\tag{11}
\]

**hergeleitet (Prosa)** — Dies ist eine neue gemeinsame Kerneinschränkung für die drei kleinen d=0-Profile. Sie benutzt die Dreieckskopplung, die Frobenius-Struktur und die volle Koszul-Injektivität bei s=0; keine zusätzliche Rangannahme an ein konkretes Verfahren. Bei m=9 muss der Kern genau eindimensional sein. Bei m=10 und 11 sind beide Dimensionen mit der bisherigen Abrechnung verträglich. Insbesondere liefert (16) allein bei n=3 nur 18≤dim S+h*, also keinen Ausschluss.

### 2.2 Brücke zu Fables Fall A und prüfbare Normalform

**übernommen (Quelle)** — `erkundung/fable-char2/fable-char2-fallA-antwort.md` beschreibt in Fall A bei m=9 die Frobenius-Ebene, die zehn Ω-Stellen und einen Diagonalkern von Dimension eins. Die Profilparameter sind (3,0,0,0,1,3,0). Unsere Rechnung reproduziert die dafür erforderliche Kerndimension ohne zusätzliche Behandlung der einzelnen α-Typen. Sie erweitert diese Schranke auf A₁₀ und A₁₁. Die Normalform und der offene Rangsystem-Ausschluss bei m=9 stammen jedoch bereits aus Fables Arbeit; (11) ist kein neuer Widerspruch dazu.

**hergeleitet (Prosa)** — Für alle drei A_m sind q=0,U⊆L₀=0 und folglich U=0. Aus Z⊆F^Ω⊆C und C=K′⊕Z ergibt sich F^Ω=Z, also

\[
|\Omega|=\rho_J=m+1,\quad |Y|=4m-2,\quad
\dim S=2m-1,\quad C=K'\oplus F^\Omega.
\tag{12}
\]

**hergeleitet (Prosa)** — Wähle J=HP₁⊕G₀ mit dim G₀=m−9. Bei L=17 wähle das eindeutige Diagonaltripel aus (11) als Basis h=(h₀,h₁,h₂) von H. Auf Ω gilt (10); auf Y gilt h·a^[2]=0 und π(h)·a^[2]=0. Die letzte Gleichung folgt aus u_Brent=0 des Diagonaltripels und π(a_i h_i)=a_iπ(h_i) auf Y. In den neun HP₁-Koordinaten haben die Q-Zeilen daher Gestalt a⊗h und die π-Zeilen auf Ω Gestalt −b⊗h, auf Y Gestalt a⊗π(h). Die übrigen m−9 Koordinaten bleiben eigenständige Ergänzungsdaten.

**hergeleitet (Prosa)** — Weiter: Für J_b=HP₁ hat J_b³₀ Dimension 27−L=10, und Δ(H³) darin Dimension 9. Die Syzygie j=(h₀,a₁h₁,a₂h₂) der Diagonalrelation liegt nicht in Δ(H³): Wenn j=Δ(f,g,k), liefern die ψ_J-Identitäten der drei Zeilen wegen EE=0 nacheinander k=h₂=0, h₁=0, f=g=0, h₀=0. Das widerspricht der Basiswahl. Ihre Θ-Bilder zusammen mit denen von Δ(H³) sind unabhängig. Auf Ω sind diese Bilder (bis zu nichtverschwindenden Skalaren und Vorzeichen) die neun Spalten λ n_i n_j² und die zusätzliche Spalte λ n₀n₁n₂; die letztere Identität folgt durch Einsetzen von (10) in Θ(j)=Σ b_i a_i h_i. Damit müssen die zehn gewichteten Kubikspalten der Normalen Rang zehn haben. Mindestens zehn Ω-Stellen haben λ_ω≠0; bei A₉ betrifft das alle zehn. Bei A₁₀,A₁₁ sind bis zu einer bzw. zwei Nullstellen des gemeinsamen H-Trägers noch möglich. Dieser Test gilt für den Zweig L=17, nicht automatisch für L=18.

**hergeleitet (Prosa)** — Unabhängig von L müssen folgende beiden Präsentationen exakt die angegebenen Ränge besitzen (H und G₀ werden hier als formale Koeffizientenräume benutzt):

\[
\begin{array}{c|c|c|c}
\text{Raum}&\text{formale Quelle}&\text{Rang}&\text{Kerndim.}\\\hline
S&(H\otimes\mathcal P_2)\oplus(G_0\otimes\mathcal P_1)&2m-1&m-8\\
C&(H\otimes\mathcal P_3)\oplus(G_0\otimes\mathcal P_2)&3m&3(m-8)
\end{array}
\tag{13}
\]

**hergeleitet (Prosa)** — In der ersten Präsentation hat der reine H-Teil Kern 18−L, der restliche Kern somit Dimension m−8−(18−L). Bei L=18 sind alle dort auftretenden Relationen gemischt; bei L=17 gibt es genau eine reine H-Relation. Das sind konkrete Matrixprüfungen, die über eine bloße Profilzahl hinausgehen.

**übernommen (Quelle)** — Speziell für A₉ ohne Ergänzungskoordinaten ist zusätzlich Fables Rangsystem §3 prüfbar. In seiner Notation lauten die Tensorzeilen auf Y: a⊗a⊗(g,h,b₀g,b₀h), auf Ω: (a⊗b,a⊗a,b⊗b,b⊗a)⊗h, wobei h auf Ω aus (10) kommt. Die Zeile \bar w fasst die 00- und 11-Komponente zusammen und behält die 01- und 10-Komponente. Gefordert sind rk(w_t)=44 und rk(\bar w_t)=17. Die dortige Frage nach der Existenz solcher Zeilen bleibt offen. Ein exakter Test über endlichen Erweiterungen von GF(2), wie in Fables Normalform, ist sinnvoll, aber ein erfolgloser begrenzter Test wäre kein allgemeiner Ausschluss.

## 3. Exaktes Ω-/Y-Budget für d=1

**hergeleitet (Prosa)** — Schreibe u=dim U, u_S=dim U_S, a_U=dim(A∩U), a_b=dim{f∈U:b₀f∈U}. Setze d_Ω=dim(C∩F^Ω)−u−ρ_J. Wegen U⊕Z⊆C∩F^Ω und dim(C/(K′⊕Z))=d gilt 0≤d_Ω≤d. Es folgen

\[
|\Omega|=\rho_J+u+d_\Omega+q,\qquad u-g\le u_S\le\min(u,d+q).
\tag{14}
\]

**hergeleitet (Prosa)** — Für Restriktionsbilder auf Y setze

\[
M_Y=\{f\in K'_Y:b_0f\in C_Y\},\qquad M_{Y,0}=\{f\in K'_Y:b_0f\in K'_Y\}.
\]

**hergeleitet (Prosa)** — Aus V=C+b₀K′ folgt F^Y=C_Y+b₀K′_Y. Stärker gilt V=K′⊕Θ(J³) und auf Y ist Θ(j)=b₀Σ a_i j_i, also F^Y=K′_Y+b₀K′_Y. Beide Gleichungen liefern durch Rang-Nullität

\[
\ell=\dim M_Y=g+d+q-u,\qquad \ell_0=\dim M_{Y,0}=g+d_\Omega+q-u.
\tag{15}
\]

**hergeleitet (Prosa)** — Hier ist die zweite Identität nicht lediglich eine Abschätzung. Insbesondere sind sämtliche ersten Brent-Fehler auf Y in M_{Y,0}, denn ihr zweiter Fehler liegt in K′ und ist auf Y gleich b₀u. Der ganze Paarraum {(f,g)∈K′²:g_Y=b₀f_Y} hat Dimension 2u+ℓ₀: wähle f_Y in M_{Y,0}, dann frei die beiden U-Komponenten. Daher

\[
\begin{gathered}
\nu\le q_Y\le\min(\ell_0,4\nu+h^*),\qquad \epsilon+\sigma\le2u+\ell_0,\\
d-a_U\le\ell,\quad R=1,d=1\Rightarrow d-a_U\le\ell_0,\\
\sigma,\epsilon-\nu\le u_S,\quad p\le u_S-a_U,\\
\max(0,\sigma+a_U-u_S)\le\sigma-p\le a_U,\quad a_b\le a_U+g.
\end{gathered}
\tag{16}
\]

**hergeleitet (Prosa)** — Die Bedingung d−a_U≤ℓ₀ bei R=1,d=1 folgt aus EE=A und b₀u_i(e)=w_i(e)∈K′ für e∈E. Die Schranken mit p sind Rang-Nullität von Pb₀ auf U_S und W_λ, einschließlich der Grassmann-Untergrenze für W_λ∩A. Bei ν=0 gilt u_i(H)⊆U_S,w_i(H)⊆U und daher B≤2u−a_b, R≤a_b. Auch gilt e_Ω≤min(d,2R), η≤e_Ω; A⊆U impliziert η=0, weil Z_H∩U=0. Bei R=1,A⊆U ist e_Ω=1.

**hergeleitet (Prosa)** — Der Lift-Rangtest auf T lässt sich zusätzlich modulo U schreiben. Das Bild c₁T+c₂T hat modulo U Dimension 2t und liegt in ℬ+EE|Ω. Folglich 2t≤B+min(e_Ω,2ν), und falls A⊆U, gilt 2t≤B auch ohne den e_Ω-Term. Diese Fassung und (16) sind in der Enumeration benutzt. Wir bezeichnen den globalen möglichen ersten Fehlerraum als

\[
\mathcal L=\{f\in S:f_Y\in M_{Y,0}\},\qquad
\dim\mathcal L\le u_S+\ell_0.
\tag{17}
\]

**hergeleitet (Prosa)** — Bei g=0,d=1 ist insbesondere dim ℒ≤d_Ω+q≤2. Wenn q_Y tatsächlich kleiner als ℓ₀ ist, kann der reale Fehlerraum noch kleiner sein. Die Aufzählung benutzt konservativ das obere Budget, ohne Gleichheit zu unterstellen.

## 4. Richtungsabschluss für die kleinen positiven Profile

**hergeleitet (Prosa)** — Sei D_λ(H)={x∈H:a_λx∈H}. Betrachte den Raum

\[
\mathcal R_H=\{(x,y)\in H^2:a_1x+a_2y\in H\}.
\]

**hergeleitet (Prosa)** — Er ist zum linearen Relationsraum auf H isomorph (der nullte Koeffizient ist durch x,y bestimmt), also dim ℛ_H=3n−k_H. Er enthält W². Modulo W² liegt er in (H/W)² und hat Dimension j_H=3n−k_H−2s. Für jede Richtung λ bildet D_λ(H)/W darin einen Raum von Rang-eins-Paaren (λ₁x̄,λ₂x̄). Für zwei unabhängige Richtungen sind diese Räume disjunkt; daher gilt generisch 2(dim D_λ(H)−s)≤j_H.

**hergeleitet (Prosa)** — Wenn j_H≤2, gilt sogar generisch D_λ(H)=W. Bei j_H=0,1 folgt dies sofort. Bei j_H=2 würde ein positiver generischer Überschuss drei nichtverschwindende Rang-eins-Paare in drei verschiedenen Richtungen liefern. Die ersten beiden spannen den zweidimensionalen Quotientenraum. Dass ihre Linearkombination mit beiden Koeffizienten ungleich null wieder Rang eins hat, zwingt ihre Faktoren in H/W zur Proportionalität. Dann gibt es eine gemeinsame nichtnullige Klasse in D_λ(H)/W und D_μ(H)/W für zwei unabhängige Richtungen. Weil W in beiden liegt, kann derselbe Repräsentant genommen werden; er liegt in D_λ(H)∩D_μ(H)=W, ein Widerspruch. Somit

\[
\dim D_\lambda(H)-s\le
\begin{cases}0&j_H\le2,\\\lfloor j_H/2\rfloor&j_H>2\end{cases}
\quad\text{generisch}.
\tag{18}
\]

**hergeleitet (Prosa)** — Zum Übergang auf H_λ verwende die linear gewechselten a-Koordinaten λ,μ und die Syzygie (−a_λh,h,0) für h∈H_λ. Ihr Bild modulo Δ_{λμ}(H³) hat Dimension höchstens h*. Der Kern besteht genau aus H+a_μD_λ(H): In der Koszul-Darstellung erzwingt die letzte Nullkomponente, dass der dritte Koszul-Koeffizient k∈H auch a_λk∈H hat, die zweite ergibt h=−f+a_μk; die Umkehrung folgt mit denselben Zeilen. Der Kern hat modulo H Dimension höchstens dim D_λ(H)−s, da a_μW⊆H. Damit

\[
\boxed{\dim H_\lambda/H\le h^*+\dim D_\lambda(H)-s,
\quad\epsilon+\sigma\le B+R+h^*+\dim D_\lambda(H)-s.}
\tag{19}
\]

**hergeleitet (Prosa)** — Die Ränge der Fehlerabbildung auf H und H_λ erklären die letzte Ungleichung. Für B₁₀ und C₁₁ ergibt sich H_λ=H; bei B₁₁ ist der Überschuss höchstens eins; bei E₁₁ mit k_H≥10 gilt H_λ=H. Diese Abschätzung schränkt auch in Charakteristik 2 die zulässigen Paarbilder ein. Bei e=g=0 ergibt der Dimensionsvergleich ker(S³→C)=Δ(J³); derselbe Richtungsabschluss auf S liefert dann D_λ(S)=J, sofern H_λ=H.

## 5. Sättigung, Trägerlemmata und Minimalität

**übernommen (Quelle)** — Die Trägerlemmata L1–L3 aus `chatgpt-c16.md` werden hier in folgender Form benutzt. L1: Ist h≠0 in W und eine nichtnullige affine Linearform L_a(a) verschwindet auf einem Teil des Ω-Trägers von h, während c_μ/c_λ auf dem übrigen Träger konstant r₀ ist, dann gilt (c_μ−r₀c_λ)L_a(a)h=0. Weil L_a(a)h∈H, erzwingt die kombinierte c-Injektivität L_a(a)h=0, entgegen K35a. Ist der übrige Träger leer, genügt c_λL_a(a)h=0. L2: In Charakteristik 2 sind c_λ²h,c_μ²h für h≠0 in H unabhängig (Frobenius auf einem nichtverschwindenden 2×2-Minor der c-Spalten, nach Division der Zeilen auf dem Träger durch h). Für f=(α+β(c_μ/c_λ)²)c_λ²h≠0 mit h∈W kann der Träger von f nicht auf einer Geraden liegen: Die außerhalb dieses Trägers verbleibenden Quotientenwerte auf supp h|Ω bilden höchstens einen Wert, und L1 greift. L3: Nach FE sind die b_i auf jeder Ω-Faser des a-Punkts konstant. Eine trennende Richtung a_λ erlaubt Interpolation dieser Werte in a_λ. Wir benutzen dies nur auf Ω, nicht als Invarianzbehauptung für ganz C.

**hergeleitet (Prosa)** — Zusätzlicher Minimalitätshebel bei den jetzigen kritischen Längen r=5m−1: Auf jeder einzelnen Ω-Faser \(\mathcal F\) sind nach SC und FE die α-Matrizen identisch. Die zugehörigen Γ-Spalten müssen linear unabhängig sein, denn eine Abhängigkeit würde einen Summanden mit diesem gemeinsamen linken Faktor durch Kombination der β-Formen in den anderen Summanden beseitigen. Das ergäbe ein Verfahren der Länge höchstens r−1, im Widerspruch zur Yang-Untergrenze. Somit

\[
\boxed{U\cap F^{\mathcal F}=0\quad\text{für jede einzelne Ω-Faser }\mathcal F.}
\tag{20}
\]

**hergeleitet (Prosa)** — Diese Aussage ist charakteristikfrei, bleibt unter den zulässigen Körpererweiterungen gültig und benötigt keine Aussage über die Anzahl der Stellen pro Faser. Sie verstärkt L3 in den Fällen, in denen eine einzelne Faser einen U-Vektor tragen müsste.

### 5.1 Gemeinsames Sättigungslemma für u≤2

**hergeleitet (Prosa)** — Annahmen: d=1, ν=0, U_S=U, 1≤u=dim U≤2 und B+R=2u. Bei jeder generischen Richtung ist das Paarbild auf H dann genau U×U. Mit D=U+b₀U und a_b wie in §3 folgt aus (2)

\[
 c_\lambda\mathcal B=D,\quad \dim D=B=2u-a_b,\quad a_b=R\le1.
\tag{21}
\]

**hergeleitet (Prosa)** — Für zwei unabhängige generische Richtungen λ,μ setze r_c=c_μ/c_λ auf Ω. D ist unter r_c invariant. Die Liftgleichung zeigt für h∈W, dass c_λh auf supp U getragen ist: ψ(h),ψ(a_λh) sind wegen (21) auf diesem Träger, ebenso u_λ(h). Da c_λ auf Ω invertierbar ist, gilt supp(h|Ω)⊆supp U. Aus den gemischten Koszul-Fehlern folgt außerdem für jedes h∈H

\[
 a_\lambda u_\mu(h)-a_\mu u_\lambda(h)\in U.
\tag{22}
\]

**hergeleitet (Prosa)** — Denn diese Differenz ist bis auf das Vorzeichen der erste Fehler einer gemischten Koszul-Syzygie; sie liegt in S. Bei ν=0 verschwinden beide gerichteten Y-Fehler auf H und deshalb auch der gemischte Y-Fehler. Dafür ist h*=0 nicht nötig.

**hergeleitet (Prosa)** — Fall 1: U ist ratio-invariant. Die Diagonalmultiplikation zerlegt U in höchstens u Quotientenwertklassen, da jede nichtleere Klasse eine nichtnullige Eigenkomponente in U hat (Polynominterpolation in r_c). Bei einer einzigen Klasse widerspricht W≠0 bereits der c-Injektivität. Bei zwei Klassen (u=2) sind beide eindimensional. Der Raum A_b={f∈U:b₀f∈U} ist ebenfalls ratio-invariant und hat Dimension R≤1. Wähle eine Klasse Ff_j außerhalb A_b. Aus der Differenz der Gleichungen (2) für die beiden Richtungen folgt

\[
 u_\mu(h)-r_cu_\lambda(h)\in A_b.
\]

**hergeleitet (Prosa)** — Auf der gewählten Klasse gilt daher u_μ=r_j u_λ. Die λ-Paarabbildung ist surjektiv auf U²; durch (22) wird folglich (a_μ−r_j a_λ)f_j proportional zu f_j. Der betreffende Träger liegt auf einer affinen Geraden mit Gleichung a_μ−r_j a_λ−β=0. Der restliche Träger von U hat einen einzigen Ratio-Wert. Für h≠0 in W greift L1. Das schließt diese Alternative charakteristikfrei aus, wenn s>0.

**hergeleitet (Prosa)** — Fall 2: U ist für kein unabhängiges generisches Richtungspaar ratio-invariant. Für jede generische λ und eine zweite solche Richtung μ wähle x∈U mit r_cx∉U. Die Sättigung liefert h∈H mit u_λ(h)=0,w_λ(h)=x. Wäre u_μ(h)=0, läge r_cx∈U; also y=u_μ(h)≠0. Gleichung (22) gibt a_λy∈U. Für u=1 ist U damit von der trennenden Richtung stabilisiert und auf einer einzelnen Faser getragen; Widerspruch zu (20). Für u=2 hat das Büschel der Abbildungen

\[
 M_i:U\longrightarrow F^\Omega/U,\qquad f\mapsto a_i f+U
\tag{23}
\]

**hergeleitet (Prosa)** — generisch Rang höchstens eins, somit überall (2×2-Minoren sind Polynome im Richtungsparameter). Zwei Rang-eins-Operatoren mit einem solchen Büschel besitzen entweder einen gemeinsamen Kernvektor oder eine gemeinsame Bildgerade: Schreiben sie sich als x_i φ_i, würden unabhängige x_i und unabhängige φ_i eine Rang-zwei-Summe liefern. Der Fall eines Nulloperators ist darin eingeschlossen.

**hergeleitet (Prosa)** — Bei gemeinsamem Kernvektor f≠0 gilt fP₁⊆U. Für eine trennende Richtung a=a_λ ist af nicht proportional zu f nach (20). Somit U=span(f,af), supp U=supp f. Die drei Vektoren f,a₁f,a₂f sind abhängig, also liegt dieser Träger auf einer Geraden. Mit W≠0 ergibt sich L1.

**hergeleitet (Prosa)** — Bei gemeinsamer Bildgerade gilt dim UP₁≤3. Der generische Operator M_λ ist nicht null, denn sonst würde a_λ den Raum U stabilisieren und nach L3 auch b₀, entgegen a_b≤1<2. Wähle f≠0 im Kern von M_λ. Wieder gilt U=span(f,af); f,af,a²f sind unabhängig (sonst wäre U unter a stabil). Für a′=a_μ existieren univariate Polynome P,Q vom Grad höchstens zwei mit a′f=P(a)f und aa′f=Q(a)f. Bei mindestens vier verschiedenen a-Werten auf supp f folgt XP−Q=0 als Polynom, also deg P≤1. Der Träger liegt auf der Geraden a′−P(a)=0. Bei höchstens drei a-Werten sind es höchstens drei a-Fasern; mindestens zwei kann eine nichtnullige affine Gerade enthalten, und auf der verbleibenden Faser ist r_c konstant nach FE. In beiden Fällen greift L1 bei s>0.

**hergeleitet (Prosa)** — Damit ist unter den Annahmen von §5.1 die volle Paar-Sättigung bei s>0 ausgeschlossen, auch für R=1. Außerdem fällt bei u=1,a_b=1,B=1,ν=0,s>0 die nicht notwendig volle Paarabbildung: D=U ist eine Gerade, die Bildgleichung c_λℬ=D folgt schon aus B=1; folglich ist U ratio-invariant, supp h|Ω⊆supp U und die Ratio konstant. Dieser Zusatz ist ebenfalls im Skript enthalten. Die ganze Rechnung stützt sich auf (20), nicht auf eine Wiederholung der früheren speziellen C16-Gradientenkonstruktion.

### 5.2 Zusätzliche Tests im s=0-Fall

**hergeleitet (Prosa)** — Ein Trägerlemma mit h∈W liefert bei s=0 nichts. Stattdessen kann im Profil E₁₁ mit k_H=10,11 ein stärkeres Annullatorverbot genutzt werden. Der algebraische Teil folgt dem Ansatz in `erkundung/sol-m11-zwei/herleitung.md`; die folgende Ableitung benötigt für diese konkrete Präsentation keine Division durch zwei.

**hergeleitet (Prosa)** — Hier sind n=4,g=0,e=0,h*=0, dim S=21, dim C=34. Setze j_H=12−k_H∈{1,2} und J=HP₁⊕G₀, dim G₀=j_H−1. Die formalen Präsentationen

\[
 (H\otimes\mathcal P_2)\oplus(G_0\otimes\mathcal P_1)\longrightarrow S,
\qquad
 (H\otimes\mathcal P_3)\oplus(G_0\otimes\mathcal P_2)\longrightarrow C
\tag{24}
\]

**hergeleitet (Prosa)** — haben Kerne der Dimensionen 3j_H und 6j_H. Sei R₁,...,R_{j_H} eine Basis der linearen H-Relationen, als Polynomspalten in F[X₀,X₁,X₂]^4 vom Grad eins. Sie sind primitiv: Ein gemeinsamer linearer Faktor würde eine nichtnullige konstante H-Linearkombination von einer Linearform annullieren, entgegen K35a. Bei zwei Spalten sind sie über dem Quotientenkörper unabhängig (sonst wären primitive gleichgradige Spalten konstant proportional). Daher liefern ihre linearen bzw. quadratischen Multiplikate bereits die vollen Kerne der angegebenen Dimension. Insbesondere gibt es in (24) keine Relation mit nichtnulliger G₀-Komponente.

**hergeleitet (Prosa)** — Für jede nichtnullige homogene Linearform D sind die reduzierten Spalten R_i modulo D über dem Quotientenkörper von F[X]/(D) unabhängig. Bei einer Spalte ist dies Primitivität. Bei zwei Spalten würde eine Abhängigkeit eine Relation A R₁+B R₂≡0 mod D mit linearen A,B liefern, nicht beide durch D teilbar (nimm zwei Einträge einer nichtverschwindenden Restzeile). Wären beide Restspalten null, wäre Primitivität verletzt. Nach Division durch D ist die resultierende Spalte linear; ihre Auswertung liegt in HP₁⊆J und wird von D(a) annulliert. K35a erzwingt die Auswertung null. Dann ist (A R₁+B R₂)/D eine konstante Kombination der R_i, mithin sind wegen Quotientenkörperunabhängigkeit A,B beide durch D teilbar. Widerspruch.

**hergeleitet (Prosa)** — Nun sei x∈S=K′ und D(a)x=0. Multipliziere seine formale quadratische Darstellung in (24) mit D. Die kubische Kernbeschreibung ergibt D G-Komponente=0, also G-Komponente=0, und DQ=Σ P_i R_i mit quadratischen P_i. Modulo D folgt D|P_i für alle i, daher Q=Σ(P_i/D)R_i. Die quadratische Auswertung von Q ist null. Somit

\[
\boxed{x\in K',\ D\in\mathcal P_1\setminus\{0\},\ D(a)x=0\quad\Longrightarrow\quad x=0}
\tag{25}
\]

**hergeleitet (Prosa)** — für E₁₁,k_H≥10. Das ist nicht für k_H≤9 behauptet. Bei k_H=11 gilt zusätzlich in Charakteristik 2 D_H=0: Alle quadratischen H-Relationen sind lineare Multiplikate der einen primitiven Spalte R=Σ X_i d_i. Soll PR für P=Σ p_i X_i rein diagonal sein, müssen p_i d_j+p_j d_i=0 für i≠j gelten. Ein p_i≠0 erzwingt Proportionalität aller d_j; das widerspricht Primitivität. Also gibt es keine nichtnullige solche Relation; δ_T=0.

**hergeleitet (Prosa)** — Mit (25) lässt sich §5.1 auch für s=0 teilweise abschließen. Für u=1, B+R=2, ν=0 und U_S=U ist die nichtinvariante Alternative schon durch (20) ausgeschlossen. In der invarianten Alternative ist r_c auf supp U konstant. Bei R=0 folgt aus (22) und der Ratio-Identität für die surjektiven ersten Fehler eine affine Annullatorrelation auf U. Bei R=1 wähle stattdessen e∈E mit u_λ(e)≠0; beide Richtungsfehler sind Vielfache desselben f∈U, und (22) gibt ebenfalls eine nichtnullige affine Linearform, die f annulliert. Beide widersprechen (25).

**hergeleitet (Prosa)** — Für u=2,B=4,R=0 folgt in der ratio-invarianten Alternative wie oben die gemeinsame Stabilität von U unter r_c und a_μ−r_ca_λ. Eine gemeinsame Eigenlinie liefert den Widerspruch zu (25). Im nichtinvarianten Fall liefern der gemeinsame Kern oder die ≥4-Faser-Alternative aus (23) wiederum einen linearen Annullator. Bei höchstens drei Fasern ist U=span(f,af), und ein nichtnulliger Vektor aus U kann auf einer dieser Fasern zum Verschwinden gebracht werden (beide Vektoren sind dort proportional); er ist auf höchstens zwei a-Punkten getragen, also durch eine nichtnullige Linearform annulliert. Das widerspricht ebenfalls (25). Somit fällt diese Sättigung bei E₁₁,k_H≥10, aber nicht pauschal bei allen k_H.

**hergeleitet (Prosa)** — Für B=3,R=1,u=2,s=0,k_H≥10 bleibt aus derselben Rechnung nur die ratio-invariante Alternative mit einem einzigen Ratio-Wert auf supp U: Zwei Klassen würden auf der Klasse außerhalb A_b einen linearen Annullator liefern, der nichtinvariante Fall ist wie eben unmöglich. Dieser zusätzliche Strukturtest ist nicht als Ausschluss des ganzen Zweigs codiert. Gerade hier fehlt W≠0 für den letzten L1-Widerspruch.

## 6. Die positiven Profile einzeln

### 6.1 B₁₀ und B₁₁: H hat einen linearen Polynomblock

**hergeleitet (Prosa)** — Beide haben n=4,s=1,g=0,d=1. Wähle 0≠h∈W. K35a gibt H=hP₁⊕Fh′. Für h′∉hP₁ beträgt dim(hP₂∩h′P₁)≤1: Zwei unabhängige Schnittrelationen hQ_i=h′L_i würden durch Kreuzmultiplikation und kubische Unabhängigkeit auf h (Paket 15, (10)) zu Q₁L₂=Q₂L₁ als Polynomidentität führen. Die nichtproportionalen linearen Formen L_i sind teilerfremd, also Q_i=L_iL für eine Linearform L. K35a auf h′−L(a)h∈J gibt dann h′∈hP₁, Widerspruch. Das ist der Schnitthebel (11) in der passenden kleineren Dimension. Es folgt

\[
 k_H\in\{8,9\},\qquad HP_2=hP_3+h'P_2.
\tag{26}
\]

**hergeleitet (Prosa)** — Bei B₁₀ ist ρ_J=11,h*=0, also L=13 oder 16; bei B₁₁ ist ρ_J=12,h*=1, somit L=12,13,15 oder 16. Die Diagonalauswertung H³→HP₂ enthält die neun kubischen Monommultiplikate von h, außer X₀X₁X₂; insgesamt fehlen gegenüber HP₂ höchstens vier Generatoren (dieser eine und die drei gemischten h′-Multiplikate). Deshalb

\[
 \dim D_H\le\min(3,16-L),\qquad \delta_T\le\min(3,16-L).
\tag{27}
\]

**hergeleitet (Prosa)** — Ferner enthält E∩hP₁ mindestens 3−B unabhängige lineare Vielfache von h. Die alternierenden Koszul-Relationen zwischen diesen linearen Formen liefern mindestens \(\binom{\max(0,3-B)}{2}\) unabhängige lineare E-Relationen. Nach (6) gilt daher η≥diese Zahl. Insbesondere ist bei B=1 zwingend η=R=1, A nicht in U und ν≥1; E∩hP₁ hat dann exakt Dimension zwei. Der B=0-Zweig ist unmöglich (alle drei linearen Vielfache lägen in E und η≤1).

**hergeleitet (Prosa)** — Die neuen Filter in (14)–(19), (20)–(23), (26)–(27) ergeben für beide Profile d_Ω=1, B∈{1,2,3} und (B,R)∈{(1,1),(2,0),(2,1),(3,0)}. Insbesondere fallen die vollen 4-dimensionalen Paarbilder B=4 und B=3,R=1. Bei B₁₀ ist das gerichtete Paarbild wegen (19) genau von Rang B+R; bei B₁₁ darf noch eine weitere Dimension außerhalb H auftreten. Der Gradientensatz für einen ganzen Quadrikblock hP₂ (wie in C16) ist nicht direkt auf E∩hP₁ übertragbar: Dieser Block besteht aus linearen Formen, die zusätzliche Multiplikation kann eine Relation erzeugen, ohne dass genügend Koeffizienten in E liegen. Es bleibt eine gekoppelte Untersuchung mit dem h′-Teil.

**übernommen (Quelle)** — Für Charakteristik ≠2 sind ältere speziellere Ausschlüsse verfügbar: `erkundung/steigung-150-31/quadratisch/pruefung-m10-bewegter-block.md` (B₁₀, Kette bis C21) und `erkundung/steigung-150-31/quadratisch/pruefung-sol-m11.md`, `erkundung/sol-m11/herleitung.md` (B₁₁). Die dortigen Prosaargumente werden hier als separate Eingänge vermerkt; sie wurden nicht vollständig neu hergeleitet. Sie verwenden eine weitergehende Struktur des bewegten Blocks und sind in Charakteristik ≠2 formuliert. Insbesondere ersetzt (26) allein diese Argumente nicht. Für Charakteristik 2 bleiben beide Profile offen.

### 6.2 C₁₁: ein zweierzeugtes lineares Ideal, exakter quadratischer Rang 14

**hergeleitet (Prosa)** — Hier n=5,s=2,g=1,d=1,h*=0, ρ_J=13. Für eine Basis h,h′ von W folgt aus der Grad-eins-Wachstumsschranke H=WP₁, dim H=5. Beide dreidimensionalen Räume hP₁,h′P₁ schneiden sich exakt in Dimension eins. Die Schnittrelation lautet ℓ(a)h=ℓ′(a)h′ für nichtproportionale homogene Linearformen ℓ,ℓ′ (Proportionalität würde K35a auf einer Nichtnullkombination von h,h′ verletzen). Jede quadratische Schnittrelation Q(a)h=Q′(a)h′ ergibt nach Kreuzmultiplikation \(\ell'Q-\ell Q'=0\) als Polynomidentität durch kubische Unabhängigkeit auf h. Also Q=ℓL, Q′=ℓ′L mit L linear. Die drei linearen Multiplikate der einzigen Relation liefern genau alle drei Schnittdimensionen. Daher

\[
\boxed{k_H=\dim WP_2=9,\qquad L=3k_H-\rho_J=14.}
\tag{28}
\]

**hergeleitet (Prosa)** — Insbesondere ist das frühere Intervall für HP₂ hier durch einen exakten Wert ersetzt. Die Formel (12) aus der Vorarbeit wird in ihrer Schnittidee, nicht mit der Voraussetzung dim I≥2 angewandt. Die formale Zuordnung h↦ℓ′, h′↦ℓ identifiziert W, H, HP₁, HP₂ mit den homogenen Teilen des Ideals (ℓ,ℓ′) in den Graden 1,2,3,4 (Dimensionen 2,5,9,14). Präzise: Der Auswertungskern auf W⊗𝒫_j wird für j=1,2,3 von den entsprechenden Polynomvielfachen der einzigen linearen Syzygie erzeugt, da deren Dimensionen genau die Differenzen zwischen Quelldimension und Rang sind. Daher ist die Zuordnung wohldefiniert und injektiv in diesen Graden; es wird nicht punktweise durch ℓ oder ℓ′ dividiert.

**hergeleitet (Prosa)** — Auch die Diagonalauswertung auf H³ ist surjektiv auf HP₂. Bei H=WP₁ enthält ihr Bild alle Grad-drei-Monommultiplikate von W außer dem gemischten Monom X₀X₁X₂. Schreibe die lineare Relation als ΣX_i d_i=0 mit d_i∈W. Die d_i spannen W (andernfalls hätte die Relation einen linearen Annullator in J). Multipliziere für jedes i mit X_jX_l, wobei {i,j,l}={0,1,2}. Außer dem gemischten Monom mal d_i sind alle Terme im Diagonalbild. Weil die d_i W erzeugen, sind auch sämtliche fehlenden Terme im Bild. Folglich

\[
 \dim D_H=3n-L=1,\qquad \delta_T\le1.
\tag{29}
\]

**hergeleitet (Prosa)** — Jetzt kann der Gradientensatz aus C16 auf den Quadrikteil E des Ideals (ℓ,ℓ′) angewandt werden. Für zwei zu E gehörige Quadriken Q,Q′ liegt die durch Q′(a)e−Q(a)e′=0 definierte Koszul-Relation in K₂(E); ihr Gradientenbild entspricht in HP₁ bis auf Vorzeichen

\[
 Q\partial_i Q'-Q'\partial_i Q,\qquad i=0,1,2.
\tag{30}
\]

**hergeleitet (Prosa)** — Diese kubischen Polynome gehören zum Ideal (ℓ,ℓ′), dessen Grad-drei-Teil injektiv mit HP₁ identifiziert ist. Somit kann man ihr Verschwinden formal testen. Für unabhängige Q,Q′ kürze den ggT. Wenn alle (30) null sind, teilt jeder der beiden teilerfremden Faktoren seine eigenen partiellen Ableitungen; diese sind von kleinerem Grad und damit null. Bei 2≠0 ist das für unabhängige homogene Faktoren gleichen Grades ≤2 unmöglich. Bei 2=0 müssen die beiden Faktoren Grad zwei haben und reine Quadratpolynome sein, der ggT ist konstant. Also liegen Q,Q′ selbst im reinen Quadratteil des Ideals. Dieser Teil hat Dimension zwei, da genau eine unabhängige Bedingung, Auswertung am projektiven Punkt ℓ=ℓ′=0, an die drei Quadratkoeffizienten gestellt wird. Diese Dimensionsaussage erfordert keinen perfekten Körper.

**hergeleitet (Prosa)** — Auf jedem dreidimensionalen Teilraum von E sind alle Nichtnullkeile in ∧²E des Teilraums zerlegbar. Bei 2≠0 ist der Gradient auf diesem dreidimensionalen Keilraum injektiv; bei 2=0 hat sein Kern Dimension höchstens eins, denn jeder Kernkeil muss in der zweiten äußeren Potenz des höchstens zweidimensionalen reinen Quadratteils liegen. Somit ist der Gradientenrang mindestens drei bzw. zwei, sobald N=dim E≥3. Bei N≥2 und 2≠0 ist er mindestens eins.

**hergeleitet (Prosa)** — Dem steht die Dreieckskopplung (8) gegenüber. Auf dem Kern der Y-Fehlerabbildung x↦u_Brent(T_xa)|Y (Kodimension höchstens q_Y) liegt Θ(G(x)) in U+(EE|Ω)P₁. Für R=0 ist der Gradientenrang dort null. Für R=1,A⊆U wähle f als Erzeuger von A. Die gemischte Koszul-Relation auf einem e∈E mit u_λ(e)≠0 liefert eine nichttriviale Abhängigkeit der Klassen a₁f,a₂f modulo U; beide gerichteten ersten Fehler auf E liegen in A, und ihr Y-Anteil ist null. Daher kostet (EE|Ω)P₁ modulo U höchstens eine Dimension. Weil Z∩U=0, folgt in beiden Fällen

\[
\boxed{\operatorname{rk}G\le R+q_Y\quad(R=0\text{ oder }A\subset U).}
\tag{31}
\]

**hergeleitet (Prosa)** — Bei ν=0 und h*=0 ist q_Y=0. Für diese Fälle fordert (31) also N≤2 (B≥3) in Charakteristik 2, und bei R=0 sogar N≤1 (B≥4) in Charakteristik ≠2. Bei R=1,A⊆U gilt auch in Charakteristik ≠2 N≤2. Wenn 2=0,ν=R=0,B=3, muss E genau dem reinen Quadratteil von (ℓ,ℓ′) entsprechen. Diese neue algebraische Forderung ist ein besonders einfacher Rechnerfilter: In einer Basis des Ideals werden die drei gemischten Koeffizienten der beiden E-Quadriken auf null getestet. Die Aufzählung codiert die numerische Form (31), nicht bereits alle Konsequenzen für diese Koeffizienten.

**offen** — Für ν>0 bzw. A nicht in U ist der Gradientenrang nicht notwendig auf höchstens eins beschränkt; die Y-Kopplung kann zusätzliche Dimensionen verbrauchen. Auch die Paar-Sättigung von §5 greift nur bei U_S=U und den angegebenen Rängen. Für g=1 stehen weitere Möglichkeiten mit u_S<u oder u>2 offen. C₁₁ wird durch (28)–(31) nicht vollständig ausgeschlossen. Der ältere spezielle Ausschluss in Charakteristik ≠2 steht ebenfalls in `pruefung-sol-m11.md` und `erkundung/sol-m11/herleitung.md` und kann separat übernommen werden. Für Charakteristik 2 ist der Ideal-/Gradientenansatz eine neue, noch unvollständige Route.

### 6.3 E₁₁: s=0, positive Defektgerade

**hergeleitet (Prosa)** — Hier n=4,s=0,g=0,d=1,h*=0, ρ_J=12. Der Innenraum ist null; es gibt keinen nichtnulligen h∈W für einen kubischen Polynomblock. Der lineare Rang liegt in 7≤k_H≤11, und (5) ergibt L=3k_H−12, also L∈{9,12,15,18,21}. Für k_H≥10 gelten die Präsentationen (24), das Annullatorverbot (25) und die Sättigungsfolgen von §5.2. Für k_H=11 ist auch in Charakteristik 2 kein Diagonalkern möglich. Die alte quadratische Kernschranke reicht für sich allein nicht aus, und (16) kann bei B>0 den Verlust durch B nicht kompensieren.

**hergeleitet (Prosa)** — Ein gemeinsamer zusätzlicher Koeffiziententest für die g=0,d=1-Profile ist möglich, wenn K₁(E)≠0. Wähle eine Nichtnullrelation j=(e₀,e₁,e₂)∈K₁(E); nach (6) müssen η=R=1 gelten. Schreibe A=Ff und u_i(e)=φ_i(e)f auf E. Setze α=φ₁(e₁)+φ₂(e₂)≠0. Dann

\[
 \Theta(j)=c_1e_1+c_2e_2=\alpha f|_\Omega.
\tag{32}
\]

**hergeleitet (Prosa)** — Wegen e_i∈H liegen a₁j,a₂j in J³₀, und Θ(a_i j)=a_iΘ(j). Die drei Syzygien j,a₁j,a₂j sind unabhängig (K35a auf einer nichtnulligen J-Komponente). Also sind f|Ω,a₁f|Ω,a₂f|Ω unabhängig, insbesondere auch f,a₁f,a₂f. Alle ersten Brent-Fehler liegen in ℒ aus (17) von Dimension höchstens zwei. Die Fehlerformeln für j und a_i j lauten (durch Einsetzen in u_Brent=Σa_jπ(j_j)−Θ(j))

\[
\begin{aligned}
u_{\rm Brent}(j)&=-\alpha f,\\
u_{\rm Brent}(a_i j)&=f\left(\sum_{k=0}^2 a_k\phi_i(e_k)-\alpha a_i\right).
\end{aligned}
\tag{33}
\]

**hergeleitet (Prosa)** — Somit haben die drei zugehörigen formalen linearen Formen Rang höchstens zwei. Die nichtkonstanten Koeffizienten der letzten beiden Formen bilden M−αI₂ mit M=(φ_i(e_k))_{i,k=1,2}. Da tr M=α, gilt det(M−αI₂)=det M; folglich det M=0 und rk M=1 (α≠0). Dies ist eine neue gemeinsame notwendige Kopplung, auch in den B=1-Zweigen von B₁₀/B₁₁. Sie ist ein exakter 2×2-Minor-Test und wurde nicht als zusätzlicher numerischer Filter in den Zählwerten verrechnet.

**hergeleitet (Prosa)** — In E₁₁ ist nach der Enumeration B=0 nur bei k_H=11,L=21,R=1,ν=1 möglich. Dann ist E=H und K₁(H) eindimensional, also gilt (32)–(33). Die Funktionale φ₁,φ₂ müssen auf H proportional sein: Sonst könnte man h in (22) bzw. in der gemischten Koszul-Fehlerformel so wählen, dass einmal a₁f und einmal a₂f in ℒ liegen, zusammen mit f. Das widerspräche der Unabhängigkeit in (32) und dim ℒ≤2. Dies ist eine konkrete verbleibende Form des B=0-Zweigs, kein vollständiger Ausschluss.

**übernommen (Quelle)** — In Charakteristik ≠2 gibt es zu E₁₁ bereits speziellere Blockrechnungen in `pruefung-sol-m11-zwei.md`, `pruefung-m11-restprofile.md` und `pruefung-m11-bewegte-restprofile.md`. In der älteren Notation bleiben dort insbesondere Fälle der Form (1,1,1,1,1), (1,1,1,1,2), (1,1,0,1,2) für (R_alt,t_all,t_λ,ε_H,ρ_H), unter den jeweiligen weiteren Voraussetzungen der früheren Rechnung. R_alt ist dort ein Projektionsrang, nicht unser r_E. Diese alte, engere Unterteilung ist nicht als vollständiger charakteristikfreier Filter in die neue Enumeration eingebaut. Sie soll mit den neuen Bedingungen (25), (32), (33) auf tatsächlichen Basismatrizen abgeglichen werden. Eine Gleichsetzung beider R-Notationen würde falsche Ausschlüsse erzeugen.

**offen** — E₁₁ bleibt in jeder Charakteristik offen. Besonders in den k_H≤9-Fällen fehlt eine hinreichend enge Beschreibung der linearen Relationsmatrix (mehr als zwei Spalten); die Primitivität einzelner Spalten reicht nicht für (25). In den k_H≥10-Fällen ist dagegen die Präsentation vollständig beschrieben, aber die nichtgesättigten Paarbilder sind mit den bisherigen Schranken noch verträglich.

## 7. Brücke zur ρ-Frage bei m=11

**übernommen (Quelle)** — `erkundung/fable-m11/fable-m11-rho-antwort.md`, `erkundung/steigung-150-31/quadratisch/claudecode-m11-dinv.md` und `erkundung/astra-lage-10/chatgpt-m11-kegelschnitt.md`: Der alte ungeteilte (11,14)-Zweig mit u_alt=3 verlangt dim D_inv≥12, wobei dim D_inv=9+rk ρ_alt. Der notwendige Widerspruch entsteht dort zur Obergrenze 11. Die Kegelschnittrechnung liefert dies unter der entsprechenden Normalenbedingung, einschließlich der dort behandelten Ausnahmen; sie liefert nicht die allgemeine Rangaussage für beliebige Normalenkonfigurationen.

**hergeleitet (Prosa)** — A₁₁ hat ρ_J=12, U=0, dim H=3. Das sind andere Größen als ρ_alt und U_max in der alten inversen Ω-Paarabbildung. In Charakteristik ≠2 ergibt unsere Rechnung L=18, also genau den bereits im alten Zweig benutzten quadratischen Rang. Der neue Diagonalkernschritt verbessert diesen Wert dort nicht. In Charakteristik 2 gibt es zusätzlich L=17; für diesen Zweig muss erst überprüft werden, welche der alten Haushaltsannahmen übertragen werden dürfen. Deshalb ist die Antwort auf die Brückenfrage negativ: Der Profilweg hat die allgemeine ρ-Schranke noch nicht umgangen. Er kann die neue Frobenius-Teillage L=17 separat behandeln und in den übrigen Profilen andere Teilfragen vermeiden.

**übernommen (Quelle)** — Für eine konkrete Matrixprüfung des alten ungeteilten Zweigs, sofern seine Voraussetzungen nachgerechnet sind, verwende die dortige Bezeichnung: A_alt,B_alt∈(F^{12})³ mit unabhängigen Punktpaaren, n_alt=A_alt×B_alt, V_alt⊆F^{12} von Dimension acht. Die Abbildung \(\mathcal L_{alt}:V_{alt}^3\to(F^{12})^2, f\mapsto(A_{alt}\cdot f,B_{alt}\cdot f)\) ist bijektiv. Es sind U_max={x:A_i x,B_i x∈V_alt für alle i}, 𝒯={t:t×A_alt,t×B_alt∈V_alt³}, dim 𝒯=12. Der Nennerraum 𝒦=U_max³⊕n_alt F^{12} hat bei dim U_max=3 Dimension 21. Mit Standardbasis e_i von F³ lautet der exakte Rangtest

\[
\operatorname{rk}\rho_{alt}=\operatorname{rk}[\mathcal K\mid e_0\times\mathcal T\mid e_1\times\mathcal T\mid e_2\times\mathcal T]-21.
\tag{34}
\]

**hergeleitet (Prosa)** — In (34) stehen jeweils Spaltenbasis-Matrizen. Ein verbleibender alter Kandidat müsste den Rang höchstens zwei haben. Die konkrete Basis von V_alt und die Normalen müssen aus dem Verfahren im alten Haushalt konstruiert werden; sie sind nicht durch die Profilzahlen allein bestimmt. Die Kegelschnittbedingung kann durch Auswertung der quadratischen Formen an den Normalen geprüft werden. Dies ist eine zusätzliche, nicht durch (11) ersetzte notwendige Bedingung.

## 8. Rechnerprüfung der überlebenden Profile

**hergeleitet (Prosa)** — Allgemeine Eingabe: eine Liste der r Tripel α_t∈F^{3×2}, β_t∈F^{2×m}, γ_t∈F^{3×m} (Ausgabekoordinaten, passend zur Tensor-Konvention des Repos). Prüfe zuerst die vollständigen Brent-Gleichungen des Matrixmultiplikationstensors, alle Nichtnullbedingungen und SC/FE. Für eine Eingabe über einem endlichen Körper wird für die Profiltests der Konstantenkörper nötigenfalls erweitert und der bewegte Rahmen über F=k(z) konstruiert. Exakte lineare Algebra über F, keine zufällige Spezialisierung von z als Ersatz für den generischen Rang. Beispielsweise sind für Charakteristik 2 Eingaben über GF(2^k), für 2≠0 Eingaben über ℚ oder endlichen Körpern ungerader Charakteristik sinnvoll. Ein Ausschluss in einem einzelnen endlichen Körper genügt nicht für die allgemeine Aussage.

**hergeleitet (Prosa)** — Aus den Q- und p-Koeffizientenmatrizen bestimme J, π und über lineare Schnittgleichungen H,W,E,T. K′=ker Γ, S=span[J|a₁J|a₂J], C=span[K′|a₁K′|a₂K′], P eine volle Quotientenmatrix mit Kern C. Dann berechne Ω,Y,U,U_S,A,L₀,ρ_J,Z und Δ(H³); kontrolliere (1) und DIM1/DIM2. Benutze Basismatrizen H, E und die sechs Monomblöcke für die Kernräume:

\[
\begin{aligned}
K_1(E)&=\ker[E\mid a_1E\mid a_2E],\\
K_2(E)&=\ker[E\mid a_1E\mid a_2E\mid a_1^2E\mid a_1a_2E\mid a_2^2E],\\
D_H&=\ker[H\mid a_1^2H\mid a_2^2H].
\end{aligned}
\tag{35}
\]

**hergeleitet (Prosa)** — Die Kerne in (35) sind auf Koeffizientenspalten zu nehmen und dann in H bzw. E zurückzusetzen. Auf einer Basis von K₂(E) bilde T_x und G(x) aus (7), prüfe die Identität (8) und bestimme ihren tatsächlichen Gradientenrang. Bestimme mit (2) für zwei unabhängige gute Richtungen sowie generisch über einen zusätzlichen Richtungsparameter das Paarbild auf H und H_λ, die Räume EE,W_λ und alle im Skript benannten Ränge. Prüfe (14)–(19) exakt. Bei der Sättigungsanalyse sind die Ränge von [U|r_cU], [U|a₁U|a₂U] und der Quotientenabbildungen M_i aus (23) sowie das Faserverbot (20) die entscheidenden Matrixgrößen. Für den diagonalen Kern ist δ_T zusätzlich die wirkliche Nullität des Dreieckszeugen (nicht automatisch dim D_H).

**hergeleitet (Prosa)** — Profilbezogene Mindesttests, zusätzlich zur gemeinsamen Prüfung:

| Profil | Exakte zusätzliche Teststruktur |
|---|---|
| A₉, char 2 | U=0, Ω=10, Y=34, k_H=9,L=17, Diagonalkern genau 1D, Koeffizientenmatrix invertierbar, (10), zehn gewichtete Kubiken unabhängig, Fables Zeilenränge 44 und 17. |
| A₁₀ | U=0, Ω=11, Y=38, k_H=9, L=18 bei 2≠0 bzw. 17 oder 18 bei 2=0. G₀ eindimensional; die Präsentationen (13) haben Kerne 2 und 6. Bei L=17 zusätzlich (10) und Kubikrang zehn. |
| A₁₁ | U=0, Ω=12,Y=42, k_H=9, dieselben L-Werte. G₀ zweidimensional; Kerne 3 und 9 in (13). Bei L=17 Frobenius-Test wie A₁₀. Im alten (11,14)-Haushalt zusätzlich (34). |
| B₁₀, B₁₁ | Basis H=(h,a₁h,a₂h,h′), k_H=8 oder 9, Schnittmatrix [hP₂|h′P₁], (26),(27); d_Ω=1 und Paarbilder wie §6.1; H_λ/H hat Dimension 0 bzw. ≤1. Bei B=1 genau zwei lineare H-Blockformen in E, η=R=1, ν≥1 und (32)–(33). |
| C₁₁ | W-Basis mit ℓh=ℓ′h′, nichtproportionale ℓ,ℓ′. H/HP₁/HP₂ als Idealteile der Dimensionen 5,9,14; D_H eindimensional; H_λ=H. Quadriken aus E im Ideal bestimmen und die drei Gradientenkomponenten (30) sowie (31) prüfen. Bei 2=0,ν=R=0,B=3 ausschließlich reine Quadrate in E. |
| E₁₁ | L=3k_H−12, k_H=7,…,11. Bei k_H≥10 Präsentationen (24) vollständig durch 1 bzw. 2 primitive lineare Relationen erzeugt; Annullatorverbot (25); bei k_H=11,D_H=0 in char 2. B=0 nur k_H=11,R=ν=1, die Funktionale φ_i proportional, (32)–(33). Bei voller Sättigung u=2,B=3,R=1,ν=0,k_H≥10 muss der Ratio-Operator auf supp U einen einzigen Wert haben. |

**offen** — Die Tests sind notwendige, nicht hinreichende Bedingungen. Ein abstraktes erfülltes Profil oder ein isolierter Raum mit passenden Dimensionen realisiert noch kein Matrixmultiplikationsverfahren. Es wurde hier keine solche Realisierung behauptet. Insbesondere bedeutet eine positive Anzahl im Skript lediglich, dass ein Tupel von Hilfsdimensionen die dort explizit geprüften Ungleichungen übersteht.

## 9. Reproduzierbare Aufzählung

**hergeleitet (Prosa)** — Python 3, nur Standardbibliothek, vollständig ausgeführtes Skript. `char=0` bezeichnet sämtliche Charakteristiken ≠2, nicht nur den Körper ℚ. `before` verwendet bereits die präzisen Wachstumsintervalle von §1 und §6; `after` ergänzt die neuen Kern-, Sättigungs- und Richtungsfilter. Es handelt sich nicht um eine Zählung aller algebraischen Möglichkeiten: Nicht sämtliche alten speziellen Haushaltsausschlüsse und nicht alle neuen Koeffiziententests aus §8 sind darin codiert. Die ausgegebenen Projektionen `(k,L):B`, `(B,R):nu`, `dOmega` sind getrennte Projektionen derselben Menge vollständiger Hilfstupel, keine freien kartesischen Produkte.

```python
from itertools import product
from collections import defaultdict

def profiles(m):
    r=5*m-1; x=5*r-24*m
    assert r == (24*m+6)//5  # ceil((24*m+2)/5) for m=9,10,11
    for v,g,d,e in product(range(x+1),repeat=4):
        h=x-v-g-2*d-2*e
        if h<0: continue
        z=3*m-8*x+10*g+15*d+15*e+5*h
        if z<0 or z%5: continue
        s=z//5; n=s+v
        if (s>0 and v<2) or (s>=2 and v<3): continue
        if d==0 and s>0 or s>3*g+6*d: continue
        yield v,g,d,e,h,n,s

def growth(m,pr):
    v,g,d,e,h,n,s=pr; S=2*m-1-g; rho=3*m-S
    # d=0 => u_i=psi=0, HP1 is direct (new linear-kernel test).
    # Every listed positive profile has s<=2, hence I=0.
    if n+3>3*v or (s and s>=3): return
    for k in range(n+3,min(m,3*v)+1):
        if d==0 and k!=3*n: continue
        if s==1 and k<8: continue  # hP2 cap h'P1 <= 1
        if s==2 and k!=9: continue # exact two-generator presentation
        for L in range(max(3*k-rho,10 if s else 6),
                       min(S,3*k-rho+h,n+5*v)+1):
            if s==2 and L!=14: continue
            yield k,L

def witnesses(m,pr,char,new):
    v,g,d,e,h,n,s=pr; cap=g+2*d
    for k,L in growth(m,pr):
        # char=0 means every characteristic different from two.
        if new and d==0 and n==3 and char==2 and L<17: continue
        for q,p,eps,sig in product(range(g+d+1),range(g+d+1),
                                   range(cap+1),range(cap+1)):
            if d==0 and any((q,p,eps,sig)): continue
            if p>min(q,sig) or sig>d+p or s>2*(eps+sig): continue
            for nu,B,R,t in product(range(eps+1),range(n+1),
                                     range(min(eps,d)+1),range(s+1)):
                if B+R>min(n,eps+sig) or nu+sig>cap: continue
                if s>t+B or t>n-B: continue
                if 2*t>B+min(d,2*R,2*nu): continue
                if R==nu==0 and B==2*t and s>t: continue
                if char!=2 and sig>eps-nu: continue
                N=n-B
                # Generic directional closure: quotient of linear
                # relation space by V0^2 has dimension Lrel.
                Lrel=3*n-k-2*s
                if Lrel<0: continue
                extra=0 if Lrel<=2 else Lrel//2
                if new and eps+sig>B+R+h+extra: continue
                for u,us,aU,ab,eo,eta,dO in product(
                    range(g+d+q+1),range(d+q+1),range(d+1),
                    range(g+d+1),range(d+1),range(d+1),range(d+1)):
                    # us=dim(S cap U), ab=dim{x in U:b0*x in U}
                    if not max(0,u-g)<=us<=u: continue
                    if aU>min(d,us) or ab>u or ab>aU+g: continue
                    ell=g+d+q-u
                    ell0=g+dO+q-u if new else ell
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
                    if new:
                        # linear E-syzygies inject into (EE|Omega) cap Z_H
                        if 3*N-eta>k: continue
                        j=max(0,3-B) if s==1 else 0
                        if j*(j-1)//2>eta: continue
                        # full U^2 pair saturation, W nonzero, minimality, FE
                        if s>0 and nu==0 and us==u and u in (1,2) and B+R==2*u:
                            continue
                        # D=c_lambda psi(H) is a line if u=1 and ab=1
                        if s>0 and nu==0 and u==1 and B==1 and ab==1:
                            continue
                        # s=0, g=0, k>=10: K' has no affine annihilator.
                        # Full line saturation or B=4 saturation is impossible.
                        if s==0 and n==4 and g==0 and k>=10 and nu==0 and us==u:
                            if (u==1 and B+R==2) or (u==2 and B==4 and R==0):
                                continue
                        # gradient on the two-generator polynomial module
                        if s==2 and (R==0 or aU==1):
                            Gmax=R+qY
                            if N>=3 and Gmax < (2 if char==2 else 3): continue
                            if char!=2 and N>=2 and Gmax<1: continue
                    delta=min(2*v+B,2*N,h+v+B) if char==2 else 0
                    if d==0: delta=min(delta,h)
                    if char==2 and new:
                        if s==1: delta=min(delta,3,16-L)
                        if s==2: delta=min(delta,3*n-L)
                        if s==0 and n==4 and k==11 and h==0:
                            delta=0 # one primitive linear relation
                    if 6*N>L+qY+3*eo+delta: continue
                    yield (k,L,q,p,eps,sig,nu,B,R,t,u,us,aU,ab,eo,eta,dO)

def main():
    for m in (9,10,11):
        print('m',m,'r',5*m-1)
        for pr in profiles(m):
            print(' profile',pr)
            for char in (2,0):
                before=sum(1 for _ in witnesses(m,pr,char,False))
                after=list(witnesses(m,pr,char,True))
                print('  char',char,'before',before,'after',len(after))
                group=defaultdict(set)
                for a in after:
                    k,L,q,p,eps,sig,nu,B,R,t,u,us,aU,ab,eo,eta,dO=a
                    group[(k,L)].add(B)
                print('   (k,L):B',[(kl,sorted(bs)) for kl,bs in sorted(group.items())])
                print('   (B,R):nu',[(br,sorted({a[6] for a in after if a[7:9]==br}))
                                    for br in sorted({a[7:9] for a in after})])
                print('   dOmega',sorted({a[-1] for a in after}))
if __name__=='__main__': main()
```

**hergeleitet (Prosa)** — Vollständige Rohausgabe des ausgeführten Skripts:

```text
m 9 r 44
 profile (3, 0, 0, 0, 1, 3, 0)
  char 2 before 1 after 1
   (k,L):B [((9, 17), [0])]
   (B,R):nu [((0, 0), [0])]
   dOmega [0]
  char 0 before 0 after 0
   (k,L):B []
   (B,R):nu []
   dOmega []
m 10 r 49
 profile (3, 0, 0, 0, 2, 3, 0)
  char 2 before 3 after 2
   (k,L):B [((9, 17), [0]), ((9, 18), [0])]
   (B,R):nu [((0, 0), [0])]
   dOmega [0]
  char 0 before 1 after 1
   (k,L):B [((9, 18), [0])]
   (B,R):nu [((0, 0), [0])]
   dOmega [0]
 profile (3, 0, 1, 0, 0, 4, 1)
  char 2 before 594 after 140
   (k,L):B [((8, 13), [1, 2, 3]), ((9, 16), [1, 2, 3])]
   (B,R):nu [((1, 1), [1, 2]), ((2, 0), [0, 1, 2]), ((2, 1), [0, 1]), ((3, 0), [0, 1])]
   dOmega [1]
  char 0 before 382 after 102
   (k,L):B [((8, 13), [1, 2, 3]), ((9, 16), [1, 2, 3])]
   (B,R):nu [((1, 1), [1, 2]), ((2, 0), [0, 1, 2]), ((2, 1), [0, 1]), ((3, 0), [0, 1])]
   dOmega [1]
 profile (4, 1, 0, 0, 0, 4, 0)
  char 2 before 0 after 0
   (k,L):B []
   (B,R):nu []
   dOmega []
  char 0 before 0 after 0
   (k,L):B []
   (B,R):nu []
   dOmega []
m 11 r 54
 profile (3, 0, 0, 0, 3, 3, 0)
  char 2 before 4 after 2
   (k,L):B [((9, 17), [0]), ((9, 18), [0])]
   (B,R):nu [((0, 0), [0])]
   dOmega [0]
  char 0 before 1 after 1
   (k,L):B [((9, 18), [0])]
   (B,R):nu [((0, 0), [0])]
   dOmega [0]
 profile (3, 0, 1, 0, 1, 4, 1)
  char 2 before 1188 after 384
   (k,L):B [((8, 12), [1, 2, 3]), ((8, 13), [1, 2, 3]), ((9, 15), [1, 2, 3]), ((9, 16), [1, 2, 3])]
   (B,R):nu [((1, 1), [1, 2]), ((2, 0), [0, 1, 2]), ((2, 1), [0, 1]), ((3, 0), [0, 1])]
   dOmega [1]
  char 0 before 754 after 286
   (k,L):B [((8, 12), [2, 3]), ((8, 13), [1, 2, 3]), ((9, 15), [1, 2, 3]), ((9, 16), [1, 2, 3])]
   (B,R):nu [((1, 1), [1, 2]), ((2, 0), [0, 1, 2]), ((2, 1), [0, 1]), ((3, 0), [0, 1])]
   dOmega [1]
 profile (3, 1, 1, 0, 0, 5, 2)
  char 2 before 7534 after 2163
   (k,L):B [((9, 14), [2, 3, 4, 5])]
   (B,R):nu [((2, 0), [1, 2]), ((2, 1), [0, 1, 2, 3]), ((3, 0), [0, 1, 2, 3]), ((3, 1), [0, 1, 2]), ((4, 0), [0, 1, 2]), ((4, 1), [0, 1]), ((5, 0), [0, 1])]
   dOmega [0, 1]
  char 0 before 3624 after 1260
   (k,L):B [((9, 14), [2, 3, 4, 5])]
   (B,R):nu [((2, 0), [2]), ((2, 1), [1, 2, 3]), ((3, 0), [1, 2, 3]), ((3, 1), [0, 1, 2]), ((4, 0), [0, 1, 2]), ((4, 1), [0, 1]), ((5, 0), [0, 1])]
   dOmega [0, 1]
 profile (4, 0, 0, 1, 0, 4, 0)
  char 2 before 0 after 0
   (k,L):B []
   (B,R):nu []
   dOmega []
  char 0 before 0 after 0
   (k,L):B []
   (B,R):nu []
   dOmega []
 profile (4, 0, 1, 0, 0, 4, 0)
  char 2 before 1006 after 397
   (k,L):B [((7, 9), [2, 3, 4]), ((8, 12), [1, 2, 3, 4]), ((9, 15), [1, 2, 3, 4]), ((10, 18), [1, 2, 3]), ((11, 21), [0, 1, 2, 3])]
   (B,R):nu [((0, 1), [1]), ((1, 0), [0, 1, 2]), ((1, 1), [0, 1, 2]), ((2, 0), [0, 1, 2]), ((2, 1), [0, 1]), ((3, 0), [0, 1]), ((3, 1), [0]), ((4, 0), [0])]
   dOmega [0, 1]
  char 0 before 640 after 228
   (k,L):B [((7, 9), [2, 3, 4]), ((8, 12), [2, 3, 4]), ((9, 15), [1, 2, 3, 4]), ((10, 18), [1, 2, 3]), ((11, 21), [0, 1, 2, 3])]
   (B,R):nu [((0, 1), [1]), ((1, 0), [0, 1]), ((1, 1), [0, 1, 2]), ((2, 0), [0, 1, 2]), ((2, 1), [0, 1]), ((3, 0), [0, 1]), ((3, 1), [0]), ((4, 0), [0])]
   dOmega [0, 1]
 profile (4, 1, 0, 0, 1, 4, 0)
  char 2 before 0 after 0
   (k,L):B []
   (B,R):nu []
   dOmega []
  char 0 before 0 after 0
   (k,L):B []
   (B,R):nu []
   dOmega []
```

**hergeleitet (Prosa)** — Die alte Liste von drei bzw. sechs Profilen bei m=10,11 enthält damit nach den gemeinsamen Filtern nur noch zwei bzw. vier positive Treffer in beiden Charakteristikklassen. Die Null-Defekt-Profile C₁₀,D₁₁,F₁₁ fallen schon im Wachstumsfilter. Die neue Rechnung reduziert die Hilfstupel in den verbleibenden positiven Fällen, sie schließt diese nicht vollständig aus. Die alten speziellen Prosaergebnisse in Charakteristik ≠2 reduzieren zusätzlich B₁₀,B₁₁,C₁₁; ihre Gültigkeitsbedingungen sind gesondert beizubehalten.

## 10. Abschlusstabelle

| m | Profil (v,g,d,e,h*,n,s) | 2=0 | 2≠0 | Haupthebel / offene Stelle |
|---:|---|---|---|---|
| 9 | A₉=(3,0,0,0,1,3,0) | **offen**, 1 Hilfstupel | **hergeleitet (Prosa):** 0 | Fall A; neuer einheitlicher Diagonalkernrang ≤1; Fables Normalform bleibt nötig. |
| 10 | A₁₀=(3,0,0,0,2,3,0) | **offen**, 2 | **offen**, 1 | L=17/18 bzw. 18; Ergänzung G₀, alter d=0-Haushalt. |
| 10 | B₁₀=(3,0,1,0,0,4,1) | **offen**, 140 | **übernommen (Quelle):** älterer Prosaausschluss, neuer Filter 102 | d_Ω=1, k_H=8/9, keine volle U²-Sättigung; gekoppelte Restfehler. |
| 10 | C₁₀=(4,1,0,0,0,4,0) | **hergeleitet (Prosa):** 0 | **hergeleitet (Prosa):** 0 | Lineares Kernlemma: k_H=12>m. |
| 11 | A₁₁=(3,0,0,0,3,3,0) | **offen**, 2 | **offen**, 1 | L=17/18 bzw. 18; ρ_alt-Frage im alten ungeteilten Zweig nicht umgangen. |
| 11 | B₁₁=(3,0,1,0,1,4,1) | **offen**, 384 | **übernommen (Quelle):** älterer Prosaausschluss, neuer Filter 286 | Wie B₁₀, höchstens eine zusätzliche Richtungskern-Dimension. |
| 11 | C₁₁=(3,1,1,0,0,5,2) | **offen**, 2163 | **übernommen (Quelle):** älterer Prosaausschluss, neuer Filter 1260 | k_H=9,L=14, Ideal (ℓ,ℓ′), D_H-Dimension 1, neue Gradientenkopplung. |
| 11 | D₁₁=(4,0,0,1,0,4,0) | **hergeleitet (Prosa):** 0 | **hergeleitet (Prosa):** 0 | k_H=12>m. |
| 11 | E₁₁=(4,0,1,0,0,4,0) | **offen**, 397 | **offen**, 228 | Annullatorverbot bei k_H≥10, Teil-Sättigungsausschlüsse, ältere feinere Blockfälle. |
| 11 | F₁₁=(4,1,0,0,1,4,0) | **hergeleitet (Prosa):** 0 | **hergeleitet (Prosa):** 0 | k_H=12>m. |
| Gesamt | neue gemeinsame Filter | 1 / 2 / 4 Profile | 0 / 2 / 4 Profile | Die Zählwerte sind keine Realisierungszahlen. |
| Gesamt | mit älteren speziellen Eingängen für 2≠0 | 1 / 2 / 4 Profile | 0 / 1 / 2 Profile | Ältere Prosaabhängigkeiten separat; keine automatische Übertragung auf 2=0. |
| Prüfung | neue Argumente und vollständige Restfallstruktur | **offen** | **offen** | Kein Lean-Lauf, keine Repo-Änderung, keine allgemeine Ranglösung für die noch offenen m. |
