Außerhalb der Stufen, ungeprüft, kein Status.

# ⟨4,2,13⟩: Ausschluss der vier Restprofile bei Länge 80

## 0. Ergebnis

**hergeleitet — alle vier Restprofile fallen (relativ zu den bezeichneten Eingängen).** Für jeden Körper K gilt damit

$$R_K(\langle4,2,13\rangle)\ge81.$$

Der gesättigte Fall scheitert an der freien Rückkehr, der Fall mit Schlupf eins an einer konstanten Zweierscheibe mit vollem Sternrang. Die beiden Fälle mit Schlupf zwei erzwingen dieselbe gekoppelte Konduktorkette wie in der m=10-Arbeit, aber mit Anfangsdimensionen 14,8 bzw. 14,9. Der dortige Endschritt ist auch hier wirksam: Die Ketten erreichen einen Raum der Dimension 6 bzw. 7, der gewichtete Quadriken eines echten Eingabevektors enthalten müsste.

**offen.** Dies ist ein neuer Ausschlussbericht, keine unabhängige Gegenlesung, keine Lean-Formalisierung und kein Statuswechsel. Die Vollständigkeit der vorgegebenen Restliste und die allgemeine Untergrenze 6m+2 werden übernommen. Insbesondere wird kein exakter Rang 81 behauptet.

## 1. Lesestand und Eingänge

**übernommen (Quelle: GitHub, main).** Fixierter Lesestand [`fd41949fc6487404c5564b9aac3fbd6d3ffb2025`](https://github.com/Justus42/matmul-rank-n2m/commit/fd41949fc6487404c5564b9aac3fbd6d3ffb2025). Der [Auftrag](https://github.com/Justus42/matmul-rank-n2m/blob/fd41949fc6487404c5564b9aac3fbd6d3ffb2025/erkundung/n2n/auftrag-chatgpt-4213-rest.md) wurde an diesem Commit gelesen. Sämtliche folgenden Dateipfade beziehen sich auf `erkundung/n2n/` an diesem Commit; es ist der abgerufene main-Kopf, nicht ein behaupteter Erstaufnahme-Commit.

**übernommen (Quellen und verwendete Reichweite).**

- `chatgpt-familie-4m-einheitlich.md`, §§1–3, besonders (ZB), (SB), (RH), (BLOCK), (ENV), (PZ+_m), Lemma 2; `opus-gegenlesung-familie-4m.md`: Urteil trägt. Die dimensionsallgemeinen Fassungen werden benutzt, nicht Lemma 1 als Satz für m=13 (es setzt m≥15 voraus).
- `chatgpt-4215-letztes-profil.md` §3, `opus-gegenlesung-4215.md`, `begleitchat-hk-teilraum/ausgabe.txt`: (HK), Teilraumwachstum und die vier Restprofile. Die Zählung wird nicht neu ausgeführt.
- `chatgpt-4210-gesaettigt.md` §§2.1–2.3: Konstanz und freie Rückkehr; keine Verwendung des m=10-spezifischen letzten Profils.
- `chatgpt-4210-schlupf-eins.md` §§3.1–3.4, 3.6: Konstanz auf einer Scheibe, lokalisierte freie Rückkehr; `chatgpt-4210-rho7.md` §§2–3 als Vergleich. Der dortige spezielle q=5/6-Fallbaum ist nicht erforderlich.
- `chatgpt-4210-schlupf-zwei.md` §§2–3 sowie `chatgpt-4210-rest14.md` (Scheiben- und Gleichheitswerkzeuge als Vergleich): verwendet wird die bereits gegengelesene m-Fassung von (ENV)/(PZ+), nicht der KT-Gleichheitsfall oder die alte 14er-Liste.
- `chatgpt-4210-rest6-kopplung.md` §§1–2.9: (KL), (R3), beide Konduktoren, (KR)/(KQ), (W2), (K7). Die hier benötigte m-Fassung wird in §4 ausgerechnet und die entscheidenden Schritte werden dort begründet. Keine Übernahme der Behauptung, dass m=10 damit insgesamt abgeschlossen sei.

**übernommen (Familie §1, G1).** Für m≥10 liegt bereits die Untergrenze 6m+2 über jedem Körper vor (`n4_rank_ge`). Eine hypothetische Zerlegung der Länge 80 ist deshalb minimal und hat keine Nullterme. Nach Erweiterung der Konstanten zum algebraischen Abschluss k und Übergang zu F=k(z) gelten die Normalform und (SN)/(B4). Ein Ausschluss über F schließt die ursprüngliche Zerlegung aus.

**übernommen (Familie §§1, 3.1).** Bezeichnungen: X=F⁴, Y=F^m, m=13, r=6m+2. Die ursprünglichen Pencils sind a_i(z)=A_i+zC_i, b_i(z)=B_i+zJ_i; der Ausgabekanal W ist konstant. Es gelten

$$W(ab)=0,\quad W(\dot a b)=I,\quad W(a\dot b)=-I,\quad W(\dot a\dot b)=0.$$

Normiere mit einer generischen Einheitsrichtung x₀, u=a(x₀), q_x=a(x)/u, A=q_X, B=b(Y), P=AB, Kcal=ker(W diag(u)), Ncal=Kcal^⊥. Produkte sind komponentenweise, bei Räumen linear aufgespannt. Insbesondere 1∈A, dim A=4, dim B=m, dim P=m+l, dim Kcal=2m+2, dim Ncal=4m. (SN): kein Produkt zweier Nichtnullvektoren aus A und B verschwindet. Diese Aussage wird nicht auf erweiterte Konduktoren übertragen.

Seien L=P/B, D der gemeinsame Rückkehrkern in Y, U=Y/D, s=dim D, k_U=m−s, V=X/Fx₀, f_x:U→L die Sterne. Für generisches x gilt rk f_x=ρ, j=dim ker f_x=k_U−ρ, δ=dim f(V,ker f_x). Die Sterne haben gemeinsamen Kern null; ihre Bilder spannen L. Der Koszul-Rang h gehört zu

$$H(v_1,v_2,v_3)=(f_2v_1+f_3v_2,-f_1v_1+f_3v_3,-f_1v_2-f_2v_3).$$

Die Dualräume sind D^∨=(A Kcal)^⊥ und H^∨=row(M W diag(u)), wobei M die normalisierte Produktauswertung ist. Mit λ=m+2−l gelten

$$D^\vee\subset AD^\vee\subset H^\vee,\quad \dim H^\vee=m+l,$$
$$\Delta=\dim H^\vee-\dim D^\vee,\quad \gamma=\dim AD^\vee-\dim D^\vee,$$
$$\Delta+\eta_1+\eta_2=\upsilon=l+6-h,$$

wobei η₁,η₂ die nichtnegativen Defekte der beiden Multiplikationsbudgets sind. Ferner R_z=(ker M_z)^⊥ für die ursprüngliche Produktauswertung M_z=ab; R_z hat Dimension m+l und ist mit H^∨ über den Ausgabekanal identifiziert. R^c bezeichnet den konstanten Anteil von R_z, nicht seine konstante Hülle.

## 2. Zustände der vier Profile

**hergeleitet.** Setze q₀=l−ρ und t wie in (ZB). Aus q₀≤2t und h≥2ρ+δ+t folgen jeweils die eindeutigen t-Werte in der Tabelle. Für eine nach Lemma 2 gewählte konstante Zweierscheibe Z setze q=dim R_Z−m, ε=dim R_Z⁺−dim R_Z, R_Z=R_z|_{Z⊗Y}. Es gelten

$$q+\epsilon\ge7,\quad l-q\le4\rho-26+4\epsilon,\quad q\le\rho,$$
$$0\le\epsilon\le\Delta-\gamma\le\upsilon.$$

Bei Δ≤1 darf Z mit ε=0 gewählt werden. Aus l≤5ρ−26+4ε folgt die untere Schranke für ε. Die folgenden Zustände sind die nach diesen notwendigen Zahltests verbleibenden Zustände, keine Existenzbehauptung.

| Profil (ρ,l,h,δ,s) | υ | k_U | j | q₀ | t | (Δ,γ,ε) auf gewählter Scheibe | q |
|---|---:|---:|---:|---:|---:|---|---|
| A=(7,15,19,1,4) | 2 | 9 | 2 | 8 | 4 | (2,0,2) | 5,6,7 |
| B=(9,15,21,0,4) | 0 | 9 | 0 | 6 | 3 | (0,0,0) | 7,8,9 |
| C=(6,12,16,1,5) | 2 | 8 | 2 | 6 | 3 | (2,0,2) | 6 |
| D=(8,14,19,0,5) | 1 | 8 | 0 | 6 | 3 | (0,0,0), (1,0,0), (1,1,0) | 8 |

**hergeleitet.** A: 15≤35−26+4ε, somit ε≥2. C: 12≤30−26+4ε, somit ebenfalls ε≥2. Also sind für A und C Δ=2, γ=0, ε=2 und η₁=η₂=0 erzwungen. B: υ=0 erzwingt alle Defekte null. D: Bei Δ≤1 wählen wir ε=0; dann ist 14−q≤6, also q=8. Rein aus ENV (ohne die besondere Scheibenwahl) wäre bei D zusätzlich (1,0,1) als Zustand einer anderen Scheibe möglich. Er ist nicht als genereller algebraischer Zustand ausgeschlossen, aber nicht als eigener Zweig nötig: Eine Scheibe mit ε=0 existiert in demselben Dualzustand.

**übernommen (Opus 4215, Prüfpunkt 4).** Die HK-Teilraumprüfung lässt genau die vier obigen Fünftupel bei m=13 übrig. Es wird nicht angenommen, dass D₀=0 ist. Die folgende Argumentation braucht überhaupt keinen Wert von dim D₀.

## 3. Profile B und D: je ein Ansatz mit konstanter Rückkehr

### 3.1 Profil B: υ=0

**übernommen (Familie Lemma 2 und RH; Gesättigt §2.3).** Bei Δ=0 ist R_z konstant. Die konstante Hüllenrückkehr auf V=X ist frei, d.h. 4 dim D≤m. Beide Aussagen sind in der Familie dimensionsallgemein begründet. Die freie Rückkehr wird dort aus den Wurzelauswertungen der ursprünglichen linearen Pencils und W(CB)=I gewonnen. Es ist keine Aussage nur für m=10 und auch keine Annahme D₀=0.

**hergeleitet.** Für B wäre 16=4s≤13. Widerspruch. Das Profil B fällt. Der strengere Wurzeltest 3m−l<3ρ ist hier nicht nötig (24<27 allein wäre verträglich). Kein zweiter Ansatz.

### 3.2 Profil D: υ=1, eine besondere konstante Scheibe

**hergeleitet.** Falls Δ=0, liefert dieselbe volle freie Rückkehr 20≤13, Widerspruch. Für Δ=1 müssen η₁=η₂=0 sein. Es genügt nun, eine konstante Zweierscheibe Z zu finden, für die nicht nur R_Z konstant ist, sondern

$$R_Z=R^c|_{Z\otimes Y}.\tag{CS-Z}$$

Der Unterschied ist wesentlich: Die Konstanz einer Restriktion allein erzwingt nicht notwendig eine konstante volle Rückkehr.

**übernommen (Familie §3.4: BLOCK, RP links, statische Restriktion; Schlupf eins §3.1).** T=AD^∨ zerfällt auf seinem Träger in die Stabilisatorblöcke T_I. Es gilt Σ_I(dim A_I−1)≤γ. Für einen Block ist V_{I,z}=span_F{a_i(z):i∈I}, dim V_{I,z}=dim A_I. Die von T_I getragenen Funktionale haben linken Träger S_I, den konstanten Anteil von V_{I,z}. Bei einem eindimensionalen Block muss S_I≠0 sein, sonst wäre der Funktionalraum null (RP links). Daher ist diese linke Punktklasse statisch; ihre Funktionale liegen global in R^c (statische Restriktion mit Z=X). Diese Sätze sind unabhängig von m und D₀.

**hergeleitet (CS-Z für beide γ).**

- γ=0: Alle Blöcke sind eindimensional und statisch. Der zu T gehörige Funktionalraum R_T liegt in R^c und hat Kodimension Δ−γ=1 in R_z. Ergänze ihn durch eine originale Produktzeile. Deren feste linke Koeffizientenebene hat Dimension höchstens zwei. Wähle eine konstante Zweierscheibe im Annulator dieser Ebene. Die Ergänzungszeile verschwindet auf Z; folglich (CS-Z).
- γ=1: T=H^∨. Nach BLOCK gibt es höchstens einen Block mit dim A_I=2; alle anderen sind statisch. Wähle Z im Annulator des konstanten Anteils S_I dieses Blocks (Dimension höchstens zwei); falls kein solcher Block existiert, ist jede konstante Zweierscheibe zulässig. Die zugehörigen Funktionale verschwinden auf Z, und die restlichen liegen in R^c. Wieder folgt (CS-Z).

Damit ist ε=0 in beiden Fällen hergestellt, ohne den m=10-spezifischen Ausschluss einer echt bewegten Ausnahmegerade oder die Klassifikation in `rho7` zu benötigen. Insbesondere wird nicht unterstellt, dass eine beliebige bewegte Ausnahmeebene selbst konstant sei.

**hergeleitet.** Für diese Z gilt (PZ+_m) in der Form (PZ+-a) mit ε=0: 14−q≤4·8−26=6, q≤8. Also q=8. Für jedes konstante v∈Z\{0} ist der Zweischeibenkern N_v={y:M_z(Z,y)⊆M_z(v,Y)} von Dimension m−q=5. Er ist konstant, weil R_Z nach (CS-Z) konstant ist und M_z(v,−) nach (SN) injektiv ist. Der volle Kern D(v)={y:M_z(X,y)⊆M_z(v,Y)} liegt in N_v. Für jede Nichtnullrichtung gilt dim D(v)≥s=5: Die Rangbedingung für die volle Rückkehr ist ein System in den Quotienten nach M_z(v,Y), deren Dimension wegen SN konstant bleibt; der generische Rang ist maximal (Rangminoren). Diese Aussage gilt auch für Richtungen, an denen a(v) Nullkoordinaten hat. Somit D(v)=N_v, insbesondere konstant.

**hergeleitet (Konstanz der vollen Rückkehr).** Für konstante y∈N_v, x∈X sei E_y^v x die eindeutige Rückkehr in Y, also M_z(x,y)=M_z(v,E_y^v x). Die Gleichungen an jedem konstanten r∈R^c lauten r(x,y)=r(v,E_y^v x) und haben konstante Koeffizienten. Wegen (CS-Z) und SN spannen die Formen r(v,−) für r∈R^c ganz Y* auf: Die Restriktion des vollen Produktdualraums an v ist surjektiv, und die von R^c stimmt damit überein. Daher bestimmen diese konstanten Gleichungen E_y^v x eindeutig, also ist E konstant. Hier ist keine Division durch a_i(v) erforderlich.

**hergeleitet (freie volle Rückkehr; Nachvollzug Schlupf eins §3.4).** Die Abbildung T_v:X⊗N_v→Y, x⊗y↦E_y^v x, ist konstant. Für einen konstanten Tensor ζ=Σ_i x_i⊗y_i∈ker T_v gilt M_zζ=0. Wir zeigen, dass auch (dot a b)(ζ)=0 ist. Betrachte eine ursprüngliche Koordinate t und schreibe u_t=a_t(v).

1. Ist u_t identisch null, so folgt aus a_t(x)b_t(y)=u_t b_t(E_y^v x) und der Nichtnullheit von a_t, dass b_t(y)=0 für alle y∈N_v.
2. Ist die linke Zeile statisch, ist dot a_t proportional zu a_t; die gemischte Auswertung auf ζ verschwindet wegen M_zζ=0.
3. Sonst ist u_t≠0 und die beiden linken Koeffizienten sind unabhängig. Für konstantes y∈N_v ist θ_t(y)=b_t(y)/u_t konstant: Die Gleichung b_t(E_y^v x)=θ_t(y)a_t(x) ist links linear-polynomial in z für konstantes x. Durch Wahl zweier konstanter x mit a_t-Auswertungen 1 und z sind θ_t(y) und zθ_t(y) beide linear-polynomial, also θ_t(y) konstant. Aus T_vζ=0 folgt a_t(z)(Σ_i θ_t(y_i)x_i)=0. Das Argument ist konstant und wird daher auch von dot a_t annulliert. Multiplikation mit u_t zeigt, dass die gemischte Auswertung auf ζ null ist.

In allen Fällen verschwindet die gemischte Auswertung, und W(dot a b)=I erzwingt ζ=0. Da der Kern von T_v konstant ist, gilt dies für seinen ganzen F-Spann. Also ist T_v injektiv. Damit müsste 4·5=20≤13 gelten. Widerspruch.

**hergeleitet.** Profil D fällt vollständig. Dies ist der Nullverlust-Fall der konstanten Scheibenmethode, nicht der schwierige q<ρ-Fall aus `rho7`. Die Dimensionsrechnung und die Begründung der freien Rückkehr sind charakteristikfrei und verlangen keinen Wert für D₀. Kein zweiter Ansatz.

## 4. Profile A und C: ein gemeinsamer Ansatz mit gekoppelten Konduktoren

### 4.1 Gemeinsame Bildgerade und Quotientensterne

**übernommen (Rest6 §2.1, KL).** Für δ=1, j=2 und dim V=3 existiert eine feste Gerade C_line⊂L mit U_C=V*⊗C_line⊂U, dim U_C=3, so dass für generisches x der Kern von f_x in U_C liegt und f_x(U_C)=C_line. Hierbei wird U mit seinem injektiven Bild in V*⊗L identifiziert. Der Beweis von KL benutzt ausschließlich diese Dimensionen: N_x=x^⊥⊗C_x, der Spann c der generischen Bildgeraden liefert einen Teilraum der Dimension c+2, der mindestens 2c Dimensionen enthält. Also c≤2; c=2 würde für generische x die Projektion von x^⊥ in eine der zwei festen Hyperflächen x_i^⊥ erzwingen, unmöglich. Daher c=1. Keine Annahme m=10 oder D₀=0.

**hergeleitet (Rest6 §2.2 in allgemeiner Dimension).** Im Quotienten U'=U/U_C, L'=L/C_line ist f'_x für generisches x injektiv (ziehe bei f_x(v)∈C_line ein geeignetes Element aus U_C ab). Es gilt dim U'=ρ−1. Auf U_C³ hat H Bild C_line³, denn U_C ist der volle Raum der drei linearen Funktionale auf V mit Werten in C_line. Somit h'=rk H'=h−3 auf U'³. Für eine generische Basis des Richtungsraums sei d_pair der Rang von f'_2 modulo im f'_1, und τ der Rang der gestapelten f'_2,f'_3 modulo im f'_1. Dann

$$\lceil(l-\rho)/2\rceil\le d_{pair}\le\tau\le h-3-2(\rho-1)=l-2\rho+3.$$

Die erste Schranke folgt aus der Erzeugung von L' durch drei Sternbilder und der generischen Gleichheit der beiden Paarverluste. Die letzte folgt, da im Kern von H' die dritte Komponente die ersten beiden eindeutig bestimmt und selbst im Kern der gestapelten Abbildung liegt. h=l+4 wurde in der letzten Gleichheit eingesetzt. Für A sind beide Enden 4; für C beide 3. Also d_pair=4 bzw. 3, in beiden Fällen d_pair=l−2ρ+3. Für generische erste und zweite Richtung gilt dim(I₁+I₂)=ρ+d_pair. Das Symbol d_pair ist weder dim D₀ noch der Dualdefekt.

### 4.2 Zwei gesättigte Multiplikationsbudgets und die Dreiebene

**hergeleitet.** In A,C erzwingt §2 η₁=η₂=0. Nach (SB) und den Definitionen der Defekte gelten daher exakt

$$AP/P\simeq L^3/\operatorname{im}H,\qquad A\otimes(Kcal/P)\simeq AKcal/AP.$$

Dies sind die zwei Sättigungen aus Rest6 §1, nicht eine Modellannahme. Für M=span{1,q₁,q₂} folgt M Kcal∩AP=MP: In der zweiten Isomorphie muss der Ursprung eines Schnittvektors in M⊗(Kcal/P) null sein. Ferner dim((M Kcal+AP)/AP)=3λ. In der ersten Isomorphie tötet Quotientierung nach MP/P die ersten beiden L-Komponenten; die dritte Projektion von im H ist I₁+I₂. Folglich

$$\dim(AP/MP)=l-\rho-d_{pair}.$$

Schreibe (J:M)={v:Mv⊆J}. Mit d_M=dim(Ncal:M)=r−dim(M Kcal), dim D^∨=m+l−2, λ=m+2−l folgt

$$d_M=(m+l-2)+\lambda+l-\rho-d_{pair}=2m+\rho-3.\tag{DM_m}$$

**hergeleitet.** Das ist die m-Fassung von Rest6 §2.3 (dort 17+ρ). Insbesondere d_M=30 für A und 29 für C. In A ist λ=0, in C λ=3; die Rechnung ist in beiden Fällen gültig, ohne durch λ zu teilen.

### 4.3 Die erweiterte zweite Konduktorseite hat genau eine Zusatzdimension

**hergeleitet.** Aus C_line³⊂im H=ker Θ (Θ:L³→AP/P) folgt für einen Lift g∈P eines Erzeugers von C_line: Ag⊆P. Somit enthält E₀=(P:A) den Raum B+Fg. Setze c=dim E₀−m≥1. Wegen 1∈A liegt E₀⊆P. M E₀⊆P⊆Ncal^⊥.

**hergeleitet (PW* in m-Form, Rest6 §2.4).** Setze z_M=dim(E₀:M). Die beiden Quotienten J=Ncal^⊥/E₀ und J'=E₀^⊥/Ncal sind perfekt gepaart, Dimension r−4m−(m+c)=m+2−c. Die gestapelten Abbildungen

$$E_0\to J^2,\quad t\mapsto(q_1t,q_2t)\bmod E_0,$$
$$Ncal\to (J')^2,\quad n\mapsto(q_1n,q_2n)\bmod Ncal$$

haben orthogonale Bilder unter der perfekten Kreuzpaarung, da ⟨q₁t,q₂n⟩−⟨q₂t,q₁n⟩=0. Ihre Kerne sind (E₀:M) und (Ncal:M). Rangsumme ≤2 dim J ergibt

$$d_M+z_M\ge3m-4+3c.\tag{PW_m}$$

Dieser Beweis benutzt Kommutativität und die Paarung, nicht SN für E₀.

**hergeleitet.** Für generisches x sei Z_x={t∈E₀:q_xt∈E₀}. Dann dim(Z_x∩B)≤m−ρ+c (Urbild von E₀/B unter dem Rang-ρ-Stern auf B). Da B in E₀ Kodimension c hat, folgt z_M≤dim Z_x≤m−ρ+2c. Mit (DM_m) und (PW_m):

$$3m-4+3c\le3m-3+2c.$$

Also c≤1; da c≥1, folgt c=1 und Gleichheit überall. Insbesondere E₀=B+Fg und z_M=m+2−ρ=:n. Für ein generisches Paar x,w ist dim(Z_x∩Z_w)=n, während beide Räume Dimension höchstens n haben; daher sind sie gleich. Fixiere generisches x mit dichter Menge solcher w und benutze Linearität in w. Dann E₁=(E₀:A)=Z_x, dim E₁=n. Wegen C_line=E₀/B⊂im f_x gilt dim(E₁∩B)=m+1−ρ=n−1; dieser Schnitt ist das Urbild von U_C in B unter B→U. Außerdem E₀=B+E₁. Die induzierten Sterne E₀/E₁→P/E₀ sind also exakt f'_x unter E₀/E₁≅U', P/E₀≅L'.

**hergeleitet.** Beide Profile haben dim E₀=14. A: n=8; C: n=9. Damit ist der Transfer der zweiten Konduktorseite vollständig, einschließlich der entscheidenden Kodimension eins. Die m=10-spezifischen Konstanten 26 und 27 in Rest6 werden nicht übernommen.

### 4.4 Iteration: bis E₄ fällt die Dimension jeweils um zwei

**hergeleitet (Rest6 §§2.5–2.7 in m-Form).** Setze E_{−1}=P und E_{i+1}=(E_i:A) für i≥0. Wegen 1∈A ist die Kette absteigend und AE_{i+1}⊆E_i. Für i≥1 setze V_i=E_{i−1}/E_i; Multiplikation mit q_j liefert g_{j,i}:V_i→V_{i−1}. Diese drei Abbildungen haben gemeinsamen Kern null. Für t∈E_i erfüllen die Rückkehrbilder G_j(t)=q_jt mod E_i die Gleichungen g_{j,i}G_k=g_{k,i}G_j. Ihr gemeinsamer Kern ist E_{i+1}. Folglich

$$\dim E_i-\dim E_{i+1}\le\dim\mathcal S_i,$$

wobei S_i der Raum der Lösungstupel ist, isomorph zum Koszul-Kern der drei g_{j,i}. Ist ein g_{1,i} injektiv, bestimmt G₁ das ganze Lösungstupel. Dann dim S_i≤dim V_i. Liegt außerdem ein Bild im g_{j,i} nicht in im g_{1,i}, so muss G₁ in einem echten Unterraum liegen; dann dim S_i≤dim V_i−1.

**übernommen (Rest6 §2.5, elementares Produktwachstum W).** Für jeden Nichtnullraum B'⊆B gilt dim AB'≥dim B'+3. Der Induktionsbeweis benutzt eine Koordinatenauswertung mit nichtnull Produkt, deren Kern auf A eine Hyperebene ist; die Induktion auf deren Produkten liefert die Schranke dank SN. Insbesondere wird W nur für echte Eingabevektoren benutzt.

**hergeleitet (W2).** Ist d=dim E_{i+1}≥2, so dim(E_{i+1}∩B)≥d−1≥1, weil E_{i+1}⊆E₀ und E₀/B eindimensional ist. Also

$$\dim E_i\ge\dim A(E_{i+1}\cap B)\ge d+2.$$

Bei Gleichheit gilt dim(E_{i+1}∩B)=d−1 und A(E_{i+1}∩B)=E_i, somit auch AE_{i+1}=E_i. Dies ist der einzige Wachstumszwang auf der erweiterten Kette.

**hergeleitet. Erster Schritt.** Auf V₁ sind die g_{j,1} die Quotientensterne f'_j aus §4.3. Daher dim S₁=3(ρ−1)−(h−3)=3ρ−h=2 in beiden Profilen. Also dim E₂≥n−2≥6; W2 erzwingt Gleichheit und AE₂=E₁.

**hergeleitet. Zweiter Schritt.** V₂=E₁/E₂ hat Dimension zwei. Die Bilder der drei g_{j,2} spannen AE₁/E₁, dessen Dimension mindestens zwei ist: dim(E₁∩B)=n−1 liefert dim AE₁≥n+2 nach W. Die drei g haben gemeinsamen Kern null. Ein linearer Raum von Rang-≤1-Abbildungen hat eine gemeinsame Bildgerade oder einen gemeinsamen Kern von Kodimension höchstens eins (Summe zweier reiner Tensoren mit beiden Faktoren unabhängig hat Rang zwei). Beides ist hier ausgeschlossen. Also ist ein generisches g_{1,2} injektiv. Wäre dim AE₁/E₁>2, so wäre dim S₂≤1 und dim E₃≥dim E₂−1≥5, im Widerspruch zu W2. Also dim AE₁/E₁=2. Jedenfalls dim S₂≤2, womit dim E₃≥n−4≥4. W2 erzwingt Gleichheit und AE₃=E₂.

**hergeleitet. Dritter Schritt.** V₃=E₂/E₃ hat Dimension zwei; die Bilder der drei g_{j,3} spannen AE₂/E₂=E₁/E₂, Dimension zwei. Wieder gemeinsamer Kern null, somit mittels desselben Rang-eins-Lemmas ein injektives g_{1,3}. Es folgt dim S₃≤2 und dim E₄≥n−6≥2. W2 erzwingt Gleichheit, dim(E₄∩B)=n−7 sowie AE₄=E₃. Die vollständige erzwungene Dimensionskette lautet:

| Profil | dim E₀ | dim E₁ | dim E₂ | dim E₃ | dim E₄ | dim(E₄∩B) |
|---|---:|---:|---:|---:|---:|---:|
| A | 14 | 8 | 6 | 4 | 2 | 1 |
| C | 14 | 9 | 7 | 5 | 3 | 2 |

Für jeden b∈E₄∩B gilt A²b⊆E₂⊆E₀. Die letzte Ketteninklusion folgt durch zweimalige Multiplikation, nicht aus einer angenommenen Veronese-Struktur.

### 4.5 Lokale Quadrikenschranke K7 und die beiden Endwidersprüche

**übernommen (Rest6 §2.8, K7; externer Eingang: linearer Kneser-Satz nach Mirandola–Zémor, Theorem 3.3, [arXiv:1501.06419v2](https://arxiv.org/abs/1501.06419v2), wie in der Familie und ihrer Gegenlesung verwendet).** Ist E₀/B eindimensional und 0≠b∈B mit A²b⊆E₀, so gilt dim A²b≥7. Der lineare Kneser-Satz ist hier ein dokumentierter Eingang, nicht neu extern geprüft.

**hergeleitet (Reichweite von K7, kurzer Nachvollzug).** Auf S=supp(b) hat A_S Dimension 4 nach SN. Multiplikation mit b identifiziert T=A_S² mit A²b. Angenommen dim T≤6. Linearer Kneser erzwingt dim Stab(T)≥8−dim T≥2. Über dem unendlichen F ist der unitale Stabilisator in F^S durch eine Partition in mindestens zwei Blöcke gegeben (Diagonalinterpolation). T zerfällt in T_I=A_I² mit skalarem Stabilisator je Block. Daher dim T_I≥2 dim A_I−1, also dim A_I≤3. Wäre dim T_I≥2, so träfe der blockgestützte Raum bT_I⊆E₀ den Raum B nichttrivial. Ein nichtnull a∈A, das auf I verschwindet, annullierte diesen echten Eingabevektor, Widerspruch zu SN. Also ist jedes T_I eindimensional und ebenso A_I (weil 1∈A). Zwei Blöcke liefern wiederum einen zweidimensionalen Teilraum bT_I⊕bT_J⊆E₀, der B nichttrivial trifft. Die Restriktion von A auf I∪J hat Rang höchstens zwei, so dass SN erneut verletzt ist. Widerspruch. Der Beweis benutzt genau dim A=4, SN auf B und dim E₀/B=1, aber weder m=10 noch D₀=0. Es wird keine Nullteilerfreiheit für A×A oder A×E₀ angenommen.

**hergeleitet. Profil A=(7,15,19,1,4).** Wähle 0≠b∈E₄∩B. Dann A²b⊆E₂ und dim E₂=6, im Widerspruch zu K7. Profil A fällt.

**hergeleitet. Profil C=(6,12,16,1,5).** Hier dim(E₄∩B)=2 und dim E₂=7. Für jedes 0≠b∈E₄∩B folgt aus K7 und A²b⊆E₂ sogar A²b=E₂. Wähle eine Koordinate, an der E₂ nicht identisch verschwindet. Im zweidimensionalen Raum E₄∩B gibt es einen nichtnull Vektor b, der an dieser Koordinate verschwindet. Dann verschwindet dort auch A²b=E₂, Widerspruch. Profil C fällt.

**hergeleitet.** Dies ist ein einziger gemeinsamer Konduktoransatz für A und C. Der m=10-Bericht benötigte bei n=8 bereits den dritten Rückkehrschritt, während sein Koordinatenargument bei n=7 nach zwei Schritten einsetzte. Hier erscheint dasselbe Koordinatenargument um eine Schicht verschoben (n=9, E₄∩B statt E₃∩B, E₂ statt E₁). Die zusätzliche Schicht wird durch die Rang-eins-Beobachtung in §4.4 gerechtfertigt, nicht extrapoliert. Kein zweiter Ansatz für eines der beiden Profile.

## 5. Endbilanz, Abhängigkeiten und Prüfpflicht

**hergeleitet.**

| Profil | verbleibender Dual-/Scheibenzustand | Ausschlusswerkzeug | Ergebnis |
|---|---|---|---|
| (7,15,19,1,4) | (2,0,2) | KL → SAT → PW_m → KR/KQ → K7 in Dimension 6 | ausgeschlossen |
| (9,15,21,0,4) | (0,0,0) | globale Konstanz, freie Rückkehr | ausgeschlossen |
| (6,12,16,1,5) | (2,0,2) | KL → SAT → PW_m → KR/KQ → K7 und Koordinatenargument in Dimension 7 | ausgeschlossen |
| (8,14,19,0,5) | Δ=0 oder Δ=1, ε=0 auf gewählter Scheibe | CS-Z, q=ρ, konstante volle Rückkehr, B4 | ausgeschlossen |

**hergeleitet (Schluss).** Unter der übernommenen vollständigen Restliste gibt es keine Zerlegung der Länge 80. Mit der übernommenen Untergrenze 80 folgt R_K(⟨4,2,13⟩)≥81 für jeden Körper K. Für dieses m bleiben keine Restprofile. Aussagen über m=11,12,14 werden hier nicht bewiesen.

**offen (Prüfpflicht).** Für die unabhängige Gegenlesung besonders wichtig:

1. §3.2: Bei Δ=1, γ=1 liefert BLOCK plus RP links tatsächlich (CS-Z), nicht bloß eine konstante Hülle. Die Zweitschnittkonstanz statischer Blockfunktionale ist der verwendete Eingang. Danach sind die Minimaldimension von D(v) auch an speziellen Richtungen, die Surjektivität der Kontraktion von R^c an v und die Konstanz der vollen Rückkehr zu prüfen. Der Fall u_t=0 ist gesondert behandelt.
2. §§4.1–4.3: KL und die generische Paarverlustrechnung, das exakte Quotientieren nach MP und der m-Transfer der zwei orthogonalen Konduktoren, insbesondere die Identifizierung E₀/E₁≅U' und die Gleichheit c=1. Kein Rückgriff auf den m=10-Profilfilter für diese Übertragung.
3. §§4.4–4.5: W2 nur auf E_i∩B; gemeinsame Kernfreiheit der g; Rang-eins-Argument bei i=2,3; K7 mit dem linearen Kneser-Satz und dem Stabilisatorargument; der Koordinatenwiderspruch für C bei n=9. Beide Sättigungen werden benötigt, aber durch die Zahlseite §2 erzwungen.
4. Die gegenständlichen alten Beweiseingänge werden nicht als neu geprüft ausgegeben. Besonders die Restliste, SN/B4, der allgemeine n4-Lean-Eingang und die externe Kneser-Quelle wurden hier nicht unabhängig formal verifiziert. Die neue Anwendung ist zu diesen Eingängen relativ.

**hergeleitet (Abbruch und Offenlegung).** Ein Ansatz je Profil (A/C gemeinsamer gekoppelter Ansatz, B volle Konstanz, D konstante Scheibe einschließlich des Δ=0-Unterfalls). Alle schließen; keine dritte Methode, kein weiterer Suchlauf, keine numerische Enumeration oder Lean-Ausführung. Die Zahlen sind als ganzzahlige Dimensionsrechnungen ausgeschrieben. Nur lesender Zugriff; keine Repo-Änderung, keine Kontaktaufnahme, keine Einreichung. Kein Statuswechsel.
