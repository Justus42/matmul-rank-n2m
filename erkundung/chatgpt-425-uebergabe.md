# Außerhalb der Stufen, ungeprüft, kein Status

## ⟨4,2,5⟩ — Übergabe der Erkundung zu Fall 5-6 und insbesondere Fall 5-7

**Zweck:** Eigenständig lesbare Arbeitsgrundlage für eine spätere Ablage unter `erkundung/` und unabhängige Gegenlese. Dies ist eine Bündelung, keine neue Angriffsrunde und kein Prüfurteil nach dem Projektprotokoll.

**Ergebnis in Kürze.** Der ältere Transfer aus ⟨3,2,m⟩ schließt in Fall 5-6 unter seinen Voraussetzungen den Zweig dim D = 1 aus. Im hier ausführlich bearbeiteten Fall 5-7 bleibt der gesamte Fall offen. Die stärksten neuen Schritte sind:

- Nach dem ersten Brent-Produkttest gibt es für alle weiteren Tests zusammen höchstens **eine** Korrekturdimension.
- Im echten Fall 5-7 sind auf dem Komplement T des Trägers des Defektvektors **mindestens zwei Doppelknoten ausgeschlossen**. Es folgt |S| ≥ 26.
- Für die verbleibenden Dimensionstypen sind die möglichen Korrekturgeraden durch konkrete Projektorformeln identifiziert. Ein Wegfall der Gerade oder ein positiver gemeinsamer Produktranggewinn ist nicht allgemein gezeigt.

Die beiden GF(17)-Diagonalmodelle sind keine Verfahren. Sie zeigen Grenzen bestimmter abgeschwächter Rangargumente. Der echte 32er von AlphaEvolve dient ausschließlich als Kontrolle der allgemeinen Brent-Identitäten und als obere Schranke, nicht als Gegenprobe zum speziellen hypothetischen 31er mit D ≠ 0.

## 1. Lesestand, Quellen und Reichweite

Repositorium: [Justus42/matmul-rank-n2m](https://github.com/Justus42/matmul-rank-n2m). Nur lesend gearbeitet. Für diese Bündelung wurden die sieben vorhandenen Berichte erneut gelesen; es wurde kein neuer Branch-Head abgerufen. Die folgenden vollständigen Commits dokumentieren die ursprünglichen Lesestände (nicht notwendig den heutigen Stand von main):

| Kürzel | Bericht bzw. Transfer | Gelesener Commit |
|---|---|---|
| T | `erkundung/chatgpt-transfer-32m-auf-425.md` (ursprünglicher Transfer) | `24ee9c0232543999717041fbfffe88213bee515d` |
| R2 | `chatgpt-425-fall57-brent-rueckkehr.md` | `649f91d3e0b6afda82a9ae5825409f0fec4cfb54` |
| R3 | `chatgpt-425-fall57-drei-rueckkehren.md` | `5820d6268720e25400e09ed13558be7ab4d2c55e` |
| K | `chatgpt-425-fall57-theta-kubischer-rang.md` | `e82df5050e90f5b3335c107758f3f64f0155b105` |
| B | `chatgpt-425-fall57-gemeinsame-bi.md` | `bd36f6cd1e32db5e5eb13f350cac3b31122e6764` |
| E1 | `chatgpt-425-fall57-paarfreier-produkttest.md` | `bd36f6cd1e32db5e5eb13f350cac3b31122e6764` |
| E5 | `chatgpt-425-fall57-gemeinsamer-fuenfprodukttest.md` | `5f25a2422ff51b71af532efc0b61f524e92ad44a` |
| DK | `chatgpt-425-fall57-komplement-korrekturgerade.md` | `4fe888a22e38e7d711633ea0fc7c316b7c481803` |

Wesentliche Repo-Quellen: [S10-06, Definitionen, G2–G9, Lemma U, Falltabelle und §4](https://github.com/Justus42/matmul-rank-n2m/blob/4fe888a22e38e7d711633ea0fc7c316b7c481803/erkundung/s10-06-n4-laenge-6m1.md); [Transfernotiz T](https://github.com/Justus42/matmul-rank-n2m/blob/5820d6268720e25400e09ed13558be7ab4d2c55e/erkundung/chatgpt-transfer-32m-auf-425.md); [Astra 558/115, §§3–4](https://github.com/Justus42/matmul-rank-n2m/blob/649f91d3e0b6afda82a9ae5825409f0fec4cfb54/erkundung/steigung-150-31/astra-steigung-558-115.md) ausschließlich als methodische Anregung (zweiten Fehler auf dem Kern des ersten zählen); [S10-01, §1.2](https://github.com/Justus42/matmul-rank-n2m/blob/5820d6268720e25400e09ed13558be7ab4d2c55e/erkundung/s10-01-lemma-ungleichung.md) zur Abgrenzung von FE.

**Körper und Normalform.** Ziel ist der hypothetische 31-Produkte-Fall in Charakteristik ≠ 2. Die Fallliste in S10-06 verwendet Yangs Normalform über einem algebraisch abgeschlossenen Körper, insbesondere (SC) und (SN2). Bei einem behaupteten Verfahren über einem beliebigen Körper kann zunächst skalarerweitert werden; die Erreichbarkeit der benötigten Normalform und die Eingänge des Transfers werden hier jedoch nicht neu bewiesen. (SC) bedeutet a₀=1. (SN2) bedeutet, dass für jedes j≠0 in J die vier Vektoren j,a₁j,a₂j,a₃j unabhängig sind. Die nachfolgenden lokalen linearen Rechnungen verwenden keine Division durch 2 und benötigen keine zusätzliche Faserannahme (FE). Dies ist kein Anspruch, die gesamte Fallanalyse auf Charakteristik 2 übertragen zu haben. Die GF(17)-Kontrollen sind exakt in diesem endlichen Körper; die 32er-Kontrolle beginnt über ℤ[1/2].

**Kennzeichnung:** „Übernommen“ bezeichnet Eingänge aus S10-06/T bzw. ältere eigene Resultate, die nicht erneut unabhängig bewiesen wurden. „Hergeleitet“ bezeichnet Beweise aus den sieben Berichten, hier mit ihren Hypothesen gebündelt. „Modell“ bezeichnet eine exakt beschriebene abgeschwächte Struktur. „Offen“ bezeichnet fehlende Aussagen. Alle Resultate einschließlich der beiden stärksten Schritte sind weiterhin ungeprüft im Sinne des Projektprotokolls. Keine Repo-Änderung, kein Lean, kein LP, keine neue Modell- oder Verfahrenssuche, keine neue Rechnung an den früheren Modellen.

## 2. Übernommene Strukturresultate und Fallbilanz

### 2.1 Brent-Gleichungen und exakte Ausgabeinjektivität

Sei E=K³¹, alle Produkte von Vektoren koordinatenweise. Die α-Koeffizienten eines bilinearen Verfahrens seien aᵢ,bᵢ (0≤i≤3) für die beiden Spalten der linken Eingabe, die β-Koeffizienten pₖ,qₖ (1≤k≤5) für die beiden Zeilen der rechten Eingabe. Die Ausgabeabbildung Γ:E→K^{4×5} summiert die Ausgabematrizen mit den jeweiligen Koeffizienten. Setze

$$
J=\langle q_1,\ldots,q_5\rangle,\quad K'=\ker\Gamma,\quad
K''=\sum_{i=0}^3a_iK',\quad a_0=1,\quad c_i=b_i-a_ib_0.
$$

Die Vektoren qₖ sind unabhängig. Für h=Σyₖqₖ definiere ξ(h)=(yₖ)∈K⁵ und die eine lineare Abbildung π(h)=Σyₖpₖ. Mit εᵢ als Standardbasis der vier Ausgabezeilen lauten die echten Brent-Gleichungen:

$$
\Gamma(a_i h)=\Gamma(b_i\pi(h))=0,\qquad
\Gamma(b_i h)=\Gamma(a_i\pi(h))=\varepsilon_i\otimes\xi(h).
\tag{B}
$$

**Nicht verwechseln:** Die Kerngleichungen (Kern) sind nur

$$
a_i h\in K',\quad d_i(h):=b_i h-a_i\pi(h)\in K',\quad v_i(h):=b_i\pi(h)\in K',\quad u(h):=\pi(h)-b_0h\in K'.
\tag{Kern}
$$

Sie sichern z.B. cᵢh=aᵢu(h)+dᵢ(h)∈K″. Sie garantieren nicht, dass die Ausgabe von bᵢh überhaupt von null verschieden ist. Die zweite Hälfte von (B) verlangt vielmehr die konkreten unabhängigen Ausgaben. Für

$$
\mathcal Y=J^4_0=\{(j_i)_{i=0}^3:\sum_i a_i j_i=0\},\qquad
\Theta(j)=\sum_i b_i j_i
$$

folgt Θ(𝒴)⊂K″ aus den Kerngleichungen, denn Θ(j)=Σ_{i≥1}cᵢjᵢ. Aus den **echten Ausgaben** folgt zusätzlich, dass Θ modulo K′ auf 𝒴 injektiv ist: ΓΘ(j)=Σ εᵢ⊗ξ(jᵢ), daher ΓΘ(j)=0 ⇒ j=0. Diese Aussage darf keinem bloßen Diagonalmodell auferlegt oder durch die Definition eines Quotienten ersetzt werden.

### 2.2 Fallränge und Transfer

Die Yang-Größen sind hier durch die Abbildungen Fᵢ:J→K′/J, h↦[aᵢh], bestimmt: ρ ist der maximale Rang einer linearen Kombination der drei Fᵢ, L_Yang:J³→K′/J deren gemeinsame Summenabbildung, H_Yang:J³→(K′/J)³ die schiefsymmetrische Koszul-Abbildung mit Komponenten F₂h₁₂+F₃h₁₃, −F₁h₁₂+F₃h₂₃, −F₁h₁₃−F₂h₂₃. Setze D=∩ker Fᵢ.

Fall 5-7 hat nach S10-06:

$$
(\rho,\operatorname{rk}L_{\rm Yang},\operatorname{rk}H_{\rm Yang})=(4,6,9),\quad
\dim J=5,\ \dim K'=11,\ \dim K''=20,\ \dim Z_2=6,
$$

wobei Z₂ der zu ker H_Yang isomorphe Raum der drei schiefen J-Relationen vor Quotientierung ist. Es gelten D=Kw mit w≠0, K′=JP_{≤1}, K″=JP_{≤2} und E=K″⊕b₀K′. Dabei ist P_{≤s} die Menge der Auswertungen formaler Polynome vom Gesamtgrad ≤s in a=(a₁,a₂,a₃). Die formale Polynommenge wird im Folgenden mit 𝒫_s bezeichnet. Insbesondere dim 𝒫₁=4, dim 𝒫₂=10. K′ hat die volle mögliche Yang-Quotientendimension, und dim 𝒴=3·5−6=9. Die Ausgabeinjektivität und dim K″−dim K′=9 liefern die scharfe Ergänzung

$$
K''=K'\oplus\Theta(\mathcal Y).\tag{U}
$$

Daneben gilt die rein diagonale Gleichheit ker σ=δ₁(J⁶), wobei σ(x₀,…,x₃)=Σaᵢxᵢ auf (K′)⁴ und δ₁ die Koszul-Abbildung der sechs J-Komponenten ist (S10-06 §2); beide Räume haben Dimension 24. Diese Gleichheit enthält keine Ausgabeinjektivität.

**Transfer T (übernommen, nicht unabhängig nachbewiesen):** W=wP_{≤1} ist vierdimensional, J=W⊕Ke für einen Ergänzungsvektor e. Die sechs homogenen quadratischen Produkte mit w haben modulo J Rang 3. Der dreidimensionale homogene Relationsraum besitzt zwei unabhängige lineare Syzygien. Alle drei quadratischen Relationen kehren in W zurück, nicht nur in J. Das bedeutet für jede homogene Relation f, dass f(a)w=ℓ(a)w mit ℓ affin ist, und nicht, dass eine spezielle Momentenkurvenrelation allgemein gilt. Die sieben unabhängigen linearen Vielfachen der homogenen Relationsquadriken reduzieren sieben der zehn homogenen Kubiken auf Grad ≤2. Folglich dim(wP_{≤3})≤10. Auf die in T verwendete Argumentation über lineare Syzygien und den generischen Richtungsrang muss bei der Gegenlese ausdrücklich zurückgegangen werden; diese Strukturresultate sind die Voraussetzungen der späteren Beweise.

**Älterer Zweig 5-6:** Nach S10-06 gilt dim D≤1. T schließt dim D=1 aus: Mit W wie oben, dem Bild B der homogenen quadratischen Produkte modulo J, b=dim B und der Zahl s_R der linearen Syzygien des quadratischen Relationsraums ist der Koszul-Rang auf W gleich 8−s_R. Die Ergänzung e trägt nach Projektion modulo B bei b=5 mindestens 2, bei b=4 mindestens 3 weitere Rangdimensionen bei; beides widerspricht Rang H_Yang=9. Der Zweig b=6 scheitert nach T an der Koszul-Relation der drei kubischen Komponenten (Rang 1 wäre unmöglich); der verbleibende Zweig b=3 besitzt s_R=2. T leitet dann aus den zwei Syzygien und dem fehlenden gemeinsamen Faktor ab, dass eine generische Richtungsform auf W modulo J Rang 3 liefert. Die e-Spalte liefert eine vierte Dimension außerhalb B. Das widerspricht ρ=3 in 5-6. **Dieser ältere Ausschluss ist ein Transferresultat unter den dortigen Voraussetzungen, nicht ein neuer Beweis in den sieben 5-7-Berichten.** Die Details insbesondere des Ausschlusses b=6 und der generischen Geradenrestriktion bleiben Gegenleseaufgabe. In 5-6 verbleibt D=0.

### 2.3 Falltabelle

| Fall | (ρ, rk L_Yang, rk H_Yang) | Tatsächlich bearbeitet bzw. ausgeschlossen (ungeprüfte Herleitungen unter den Eingängen) | Offen |
|---|---|---|---|
| 5-1 | (3,3,6) | Nicht bearbeitet | Ganzer Fall |
| 5-2 | (3,4,7) | Nicht bearbeitet | Ganzer Fall |
| 5-3 | (3,5,7) | Nicht bearbeitet | Ganzer Fall |
| 5-4 | (3,5,8) | Nicht bearbeitet | Ganzer Fall |
| 5-5 | (3,6,8) | Nicht bearbeitet | Ganzer Fall |
| 5-6 | (3,6,9) | dim D=1 nach T ausgeschlossen; in den sieben späteren Berichten nicht erneut untersucht | D=0 |
| 5-7 | (4,6,9) | dim D=1 erzwungen (Eingang); zwei oder mehr Doppelknoten auf T ausgeschlossen (§6); Korrekturdimension ≤1 (§5), bei (d,k)=(4,4) null | Null/ein Doppelknoten in den möglichen Dimensionstypen; gemeinsamer Produktranggewinn nicht bewiesen |

Die Eliminierung eines Korrekturraums in (4,4) ist **kein Ausschluss dieses Dimensionstyps**. Weder Fall 5-6 noch Fall 5-7 ist vollständig geschlossen. Aus der Übergabe folgt keine Rang-32-Untergrenze.

## 3. Trägerbilanz und notwendige Rückkehrbedingungen (R2, R3)

### 3.1 Zwei und drei Richtungen

Für i=1,2,3 sei xᵢ=cᵢw. Setze S=supp(w), T=Sᶜ, E_S und E_T die getragenen Koordinatenräume, r_S,r_T die Restriktionen. M₀=K″∩E_S, N₀=K′∩E_S. Aus (Kern) folgt xᵢ∈M₀ und für jedes l=1,2,3

$$
a_lx_i=c_i(a_lw)=a_i u(a_lw)+d_i(a_lw)\in K''.
$$

Setze M_j={x∈M₀:a_lx∈K″ für 1≤l≤j}. Aus (B) folgt Γ(xᵢ)=εᵢ⊗ξ(w)−ε₀⊗ξ(aᵢw); die Zeilen i=1,2,3 zeigen die Unabhängigkeit dieser drei Klassen. Weil N₀⊂M_j, folgt

$$
\dim(M_2/N_0)\ge2,\qquad \dim(M_3/N_0)\ge3.\tag{BR2/BR3}
$$

Die zweite Rückkehr wird auf dem Kern der ersten gezählt, nicht durch Addition zweier voller Bildränge. Für eine konkrete Relation f(a)w=ℓ(a)w∈W gilt f(a)xᵢ=cᵢℓ(a)w∈K″. Der Vergleich zweier algebraisch gleicher Wege liefert keine Nichtkommutativität; die zusätzliche Information liegt in der verlangten Rückkehr in K″. (BR2/BR3) gelten bereits in der genannten Normalform mit einem gemeinsamen Defektvektor, ohne die speziellen Rangzahlen des 31ers. Der Bedarf an unabhängigen Klassen benutzt echte Ausgaben.

### 3.2 Direkte Summen und die sechs C-Klassen

Definiere A_j=wP_{≤j}, B_j=eP_{≤j}. Aus der quadratischen Rückkehr folgt dim A₂=7. Aus dem Transfer dim A₃≤10. Wegen dim B₁≤4, dim B₂≤10, K′=A₂+B₁, K″=A₃+B₂ und den Dimensionen 11,20 sind alle Schranken ausgeschöpft:

$$
K'=A_2\oplus B_1,\quad K''=A_3\oplus B_2,\quad
(\dim A_2,\dim A_3,\dim B_1,\dim B_2)=(7,10,4,10).\tag{A}
$$

Die Summen sind keine Trägerzerlegungen. Da die Auswertung mit e in den formalen Graden ≤1,≤2 injektiv ist, erzwingt die Syzygie Σ aᵢjᵢ=0 für jᵢ=hᵢ+λᵢe (hᵢ∈W), dass alle λᵢ=0: Die beiden Beiträge liegen in den direkten Summanden A₂,B₁ und e,a₁e,a₂e,a₃e sind unabhängig. Also 𝒴⊂W⁴ und Θ(𝒴)⊂E_S. (U) ergibt

$$
r_T(K')=r_T(K''),\quad d:=\dim r_T(K')=\dim r_T(B_1)=\dim r_T(B_2)\le4.\tag{T}
$$

Setze C_j=B_j∩E_S. Dann

$$
N_0=A_2\oplus C_1,\quad M_0=A_3\oplus C_2=N_0\oplus\Theta(\mathcal Y),\quad
\dim C_1=4-d,\quad \dim C_2=10-d.
\tag{C}
$$

Insbesondere M₀/N₀≅(A₃/A₂)⊕(C₂/C₁) mit Dimensionen **3 und 6**. Die sechs weiteren Klassen entstehen durch Auslöschungen auf T; sie dürfen nicht null gesetzt werden. Die direkte Ergänzung auf E impliziert K^T=r_T(K′)+b₀,T r_T(K′), also |T|≤2d≤8 und zunächst |S|≥23.

Der gemeinsame diagonale Rückkehrtest [x]↦([a₁x],[a₂x],[a₃x]) auf M₀/N₀ hat Kern M₃/N₀. Sein Rang müsste für einen Ausschluss ≥7 sein, während (BR3) höchstens 6 verlangt. Das neue GF(17)-Modell in §8 hat trotz (A), (T), der direkten Ergänzung und der Fallränge Rang 0. Daher folgt die gewünschte Untergrenze nicht aus diesen abgeschwächten Daten.

## 4. Gemeinsame Brent-Fehler, Funktionaltest und Produktbedingungen (K, B, E1)

### 4.1 Eindeutigkeit von π und Rückkehr eines einzigen Vektors

P:E→K′ bezeichne ausschließlich den Koeffizientenprojektor der direkten Ergänzung E=K″⊕b₀K′, also P(x+b₀y)=y für x∈K″,y∈K′. Multiplikation mit b₀ ist auf K′ injektiv. D₀=P∘m_{b₀} ist eine Projektion auf K′, m_b bezeichnet Multiplikation mit b. Aus b₀π(h)=b₀²h+b₀u(h)∈K′⊂K″ ergibt sich

$$
u(h)=-P(b_0^2h),\qquad \pi(h)=b_0h-P(b_0^2h).\tag{P}
$$

Für feste diagonale Daten und festes b₀ ist π damit eindeutig. Die Formel allein garantiert nur b₀π(h)∈K″. Die stärkere Bedingung muss separat erfüllt sein:

$$
b_0\pi(J)\subseteq K'\quad\Longleftrightarrow\quad b_0^2J\subseteq K'+b_0K'.\tag{P+}
$$

Setze p=π(w)=b₀w+z, z=u(w). Da b₀p∈K′, folgt für eine affine Form ℓ aus b₀²ℓw=ℓ b₀p−b₀ℓ z und ℓ b₀p∈K″:

$$
u(\ell w)=D_0(\ell z),\qquad \pi(\ell w)=\ell p-(1-D_0)(\ell z).\tag{Z}
$$

Insbesondere pᵢ=π(aᵢw), zᵢ=u(aᵢw)=D₀(aᵢz), rᵢ=aᵢp−pᵢ=aᵢz−zᵢ (1≤i≤3). Die Projektion D₀ darf nicht mit aᵢ vertauscht werden. In einem echten Verfahren gilt z∉W: Falls z∈W, folgt u(ℓw)=ℓz. Für jᵢ=ℓᵢw∈𝒴 verschwindet Σaᵢℓᵢ auf S; z wäre dort getragen. Dann Θ(j)=Σaᵢu(jᵢ)+Σdᵢ(jᵢ)∈K′, im Widerspruch zu (U). Allgemeiner gilt derselbe Widerspruch bei z∈E_S und aᵢz∈K′ für alle i.

### 4.2 Exakte Eliminierung derselben bᵢ und quadratische Rückkehr

Für h₀=w,h₁=a₁w,h₂=a₂w,h₃=a₃w und pₖ=π(hₖ) (nur hier bezeichnet pₖ diese vier Vektoren) setze N=(K′)^⊥ unter der nichtentarteten Koordinatenpaarung. Für jeden i ist der gemeinsame lineare Operator

$$
\mathcal B:E\to(E/K')^4\oplus(E/K')^4,\quad b\mapsto (([bh_k])_k,([bp_k])_k)
$$

mit rechter Seite (([aᵢpₖ])ₖ,0). Sein dualer Operator ist 𝓑*(u,v)=Σ(hₖuₖ+pₖvₖ), uₖ,vₖ∈N. Wegen im 𝓑=(ker 𝓑*)^⊥ ist die Existenz **desselben** bᵢ für beide Kerngleichungen auf W äquivalent zu

$$
\sum_k(h_ku_k+p_kv_k)=0\quad\Longrightarrow\quad\sum_k\langle u_k,a_i p_k\rangle=0.\tag{Elim}
$$

Dies gilt für jeden i. Der fest vorgegebene b₀ muss zusätzlich (P+) erfüllen; die Existenz irgendeines b für i=0 ersetzt das nicht. Die Bedingungen auf e und die Ausgabeinjektivität fehlen im reinen Test (Elim).

Wähle für k≥1 und η∈(K′+aₖK′)^⊥ die Relation u₀=aₖη,uₖ=−η, andere Komponenten null,v=0. Dann folgt ⟨η,aᵢrₖ⟩=0, also aᵢrₖ∈K′+aₖK′. Die gemeinsame erste Kerngleichung liefert sogar direkt

$$
a_i r_k+a_k d_i(w)=d_i(a_kw)\in K'.
$$

Daraus und aus (Z), aᵢK′⊂K″ folgt die wichtige **quadratische Rückkehr**:

$$
\boxed{P_{\le2}z\subseteq K''.}\tag{ZR}
$$

Die gemischten Relationen mit v≠0 ergeben ferner für h,h′∈W (und durch dieselbe direkte Rechnung für alle h,h′∈J)

$$
a_i\pi(h)\pi(h')\in \pi(h')K'+hK',\qquad b_i r_k\in K''.
$$

Die erste Inklusion folgt durch Multiplikation von aᵢπ(h)−bᵢh∈K′ mit π(h′) und Addition von h bᵢπ(h′)∈hK′. Die zweite aus bᵢrₖ=aₖbᵢp−bᵢpₖ. In beiden Rechnungen ist bᵢ gemeinsam. Es folgt daraus nicht automatisch ein Ranggewinn.

### 4.3 Exakter Funktionaltest für den kubischen Anteil

Setze U=A₂/W, G=A₃/A₂ (je Dimension 3). Definiere f(h)=[pr_{A₂}u(h)] in U für h∈W, μᵢ:U→G durch [x]↦[aᵢx], Fᵢ^W:W→U durch h↦[aᵢh]. pr_{A₂} ist die Projektion in (A). Die kubische Projektion von Θ lautet

$$
\Phi(j)=\sum_{i=1}^3\mu_i f(j_i),\quad f(\ell w)=[\operatorname{pr}_{A_2}D_0(\ell z)].
$$

Für ein Funktional λ∈G* gilt λΦ=0 auf 𝒴 genau dann, wenn das Funktional auf W⁴ mit Komponenten (0,λμ₁f,λμ₂f,λμ₃f) über die surjektive Multiplikationsabbildung m:W⁴→A₂, j↦Σ aᵢjᵢ, faktorisiert (ker m=𝒴). Die nullte Komponente erzwingt, dass das Faktorfunktional W vernichtet. Damit lautet der exakte Test

$$
\lambda\ne0,\qquad \lambda\mu_i f=g_0F_i^W\quad(i=1,2,3),\quad g_0\in U^*.\tag{F}
$$

Dies sind zwölf homogene skalare Gleichungen in sechs Unbekannten; λ=0 würde g₀=0 erzwingen, da die Fᵢ^W zusammen U erzeugen. Rang ≤5 der 12×6-Matrix ist exakt äquivalent zu rk Φ≤2. Das widerspräche der Ausgabeinjektivität (U),(C), da insgesamt höchstens 2+6=8 Θ-Klassen möglich wären. Dieser Rangabfall ist **offen**.

Brücke von (Elim) zu (F) aus B §3.5: Setze 𝒱=ΣpₖN, H(u)=[Σhₖuₖ]∈E/𝒱. (Elim) liefert Faktorfunktionale ℓᵢ auf im H mit ℓᵢ(H(u))=Σ⟨uₖ,aᵢpₖ⟩. Für η∈𝓛=(A₂+B₂)^⊥ induziert die Einschränkung auf A₃ ein λ∈G*, nichtnullig genau für η∉(K″)^⊥. Für jede Syzygie j gilt

$$
\sum_i\ell_i([j_i\eta])=\langle\eta,\sum_i a_i\pi(j_i)\rangle=\lambda\Phi(j).
$$

Die b₀-Terme fallen durch die Syzygie weg, die B₂- und A₂-Terme durch η∈𝓛. Eine hinreichende, nicht als notwendig behauptete Wahl wäre η∈𝓛 mit Wη⊂𝒱 und η∉(K″)^⊥; dann verschwinden alle Summanden. Die Existenz eines solchen η ist nicht gezeigt. Die Syzygie allein erlaubt keine Multiplikation durch aᵢ im Quotienten E/𝒱 (Stabilität von 𝒱 fehlt). So ist die Eliminierung tatsächlich mit (F) verbunden, ohne den fehlenden Rangabfall zu behaupten.

### 4.4 Paarfreier Einzelprodukttest

Für R=r_S(K″), Q=K^S/R und h∈J definiere

$$
L_h:M_0\to Q,\qquad L_h(x)=[\pi(h)_S x_S/w_S].\tag{L}
$$

Division ausschließlich auf S, R ist die Projektion des **gesamten** K″. Für jᵢ=ℓᵢw∈𝒴 folgt aus denselben bᵢ und der zweiten Kerngleichung

$$
\pi(h)\Theta(j)=w\sum_i\ell_i(a)b_i\pi(h)\in wK''\quad(h\in J).\tag{Prod}
$$

Also L_hΘ=0. Ein ausreichender kubischer Einzeltest wäre L_w(A₃)⊄L_w(A₂+C₂). Wichtig: Nicht separate Korrekturen und nicht C₂=0 annehmen.

Aus (ZR) folgt für x=wf∈A₂, f∈𝒫₂, dass P(pf)=x; also L_w(A₂)=[r_S(b₀A₂)]. Mit β=pr_{B₁}∘P, V_*=B₁/β(E_T), β̄:E→V_* erhält man

$$
Q/L_w(A_2)\simeq E/(K''+E_T+b_0A_2)\simeq V_*,\qquad
\dim V_*\le4-|T|+d\le4.
$$

Die Schranke folgt, weil auf β(E_T) die Abbildung y↦[r_T(b₀y)] auf K^T/r_T(K″) surjektiv ist (direkte Ergänzung). Sei m=(p/w)_S, bei getragenen Produkten außerhalb S durch null fortgesetzt, U_C=β̄(m C₂). Für drei Vertreter wf_ν einer Basis von G sind die kubischen Spalten β̄(p f_ν) wohldefiniert modulo A₂ und E_T. Ein Gewinn läge genau dann vor, wenn ihr gemeinsames Bild nicht in U_C liegt.

Die echten Kerngleichungen liefern zusätzlich p(cᵢw)=w(bᵢp−aᵢb₀p)∈wK″. Schreibe z=z_A+z_B,d_i(w)=d_{i,A}+d_{i,B} nach (A), z_A=w f_z. Dann aᵢz_B+d_{i,B}=:c_i^*∈C₂ (weil die anderen Anteile auf S getragen sind). Somit

$$
\overline\beta(p a_i f_z)=-\overline\beta(m c_i^*)\in U_C.
$$

Mit M_z=span{[aᵢz_A]:1≤i≤3}⊂G hat der Resttest G→V_*/U_C Rang ≤3−dim M_z. Wenn dim M_z=3, ist gerade dieser Einzeltest sicher nicht trennend. Ob das erzwungen ist, bleibt offen. Ebenso offen ist, ob ein kubischer Rest außerhalb des C-Bildes liegt. Dieser bedingte Einwand gegen den Einzeltest widerlegt nicht die gemeinsamen Tests.

## 5. Vollständiger Beweis I: höchstens eine gemeinsame Korrekturdimension (E5)

### 5.1 Die richtige gemeinsame Rangdifferenz

Verwende (L) für die fünf Basisvektoren w,a₁w,a₂w,a₃w,e. Setze

$$
F_W^+=(L_{a_1w},L_{a_2w},L_{a_3w}),\quad G_+=(F_W^+,L_e),\quad
F=(L_w,G_+).
$$

Aus (Prod) folgt FΘ=0 bereits aus den Kerngleichungen. **Erst** die Ausgabeinjektivität (C) liefert die notwendige Bedingung F(M₀)=F(N₀). Diese Bedingung wird nicht in den Beweis einer positiven Rangdifferenz eingesetzt.

Setze X=M₀∩ker L_w und H₀=N₀∩ker L_w. Projektion der Bilder von F auf die erste Komponente und Rangsatz liefern exakt

$$
\begin{aligned}
\Delta&=\dim F(M_0)-\dim F(N_0)\\
&=\dim L_w(M_0)-\dim L_w(N_0)
+\dim G_+(X)-\dim G_+(H_0).
\end{aligned}\tag{Rang1}
$$

Die Summanden sind nichtnegativ. Wenn der erste positiv ist, ist der Fall ausgeschlossen. Ist er null, gilt M₀=N₀+X: Zu jedem x∈M₀ gibt es n∈N₀ mit L_w(n)=L_w(x). Alle so korrigierten Vertreter x−n∈X einer Klasse modulo N₀ unterscheiden sich um H₀. Die verbleibenden vier Komponenten verwenden genau **denselben** Vertreter; vier getrennte Korrekturen wären unzulässig.

### 5.2 Die drei Relationen auf T

Die Abbildung 𝒫₂→A₂, f↦wf(a), hat zehn Dimensionen in der Quelle und sieben im Bild. Setze

$$
\mathcal R_2=\ker(f\mapsto wf(a)),\quad \dim\mathcal R_2=3.
$$

Das sind die drei vollständigen Relationen einschließlich ihrer niederen Rückkehrterme, nicht nur homogene Leitanteile. Weil w auf S nirgends null ist, verschwinden alle f(a) mit f∈𝓡₂ auf S.

Die Abbildung 𝒫₂→B₂, f↦ef(a), ist dagegen wegen dim B₂=10 injektiv. Deshalb bilden die drei Produkte mit e einen dreidimensionalen Unterraum, vollständig auf T getragen:

$$
e\mathcal R_2(a)\subseteq K''\cap E_T,\qquad \dim(e\mathcal R_2(a))=3.
\tag{RelT}
$$

Definiere k=dim(K″∩E_T). Die Restriktion r_T ist auf diesem Schnitt injektiv und sein Bild liegt in r_T(K″), welches Dimension d hat. Also

$$
3\le k\le d\le4.
\tag{dk}
$$

Insbesondere sind d=3,4 die einzigen Möglichkeiten. Dieser Schritt verwendet weder spezielle Punktdaten noch Modulstabilität.

### 5.3 Exakter Abzug der auf S unsichtbaren Projektorkomponenten

Setze D_T=P(E_T)⊂K′. P hat Kern K″. Daraus folgen

$$
Q=K^S/r_S(K'')\simeq E/(K''+E_T)\simeq K'/D_T,
\qquad \dim D_T=|T|-k.
$$

Die Isomorphie wird durch P auf Nullfortsetzungen von S induziert. Für x=wf∈A₂ ist pf=b₀x+zf und zf∈K″ nach (ZR). P(pf)=x. Der Vektor pf auf ganz E darf hier verwendet werden, da seine Abweichung von der Nullfortsetzung seines S-Anteils in E_T liegt. Somit entspricht L_w|A₂ genau x↦[x] in K′/D_T. Insbesondere

$$
H_0\cap A_2=A_2\cap D_T.\tag{Aker}
$$

Der Schnitt wird **nicht** als null vorausgesetzt.

Definiere γ_T:K′→K^T/r_T(K″), y↦[r_T(b₀y)]. Für jeden t∈E_T liefert t−b₀P(t)∈K″, also γ_T(P(t))=[t_T]. Folglich ist γ_T auf D_T surjektiv und sein Rang dort ist |T|−d. Auf A₂ ist γ_T null, da A₂ auf S getragen ist. Daraus folgt per Rangsatz

$$
\dim(A_2\cap D_T)\le \dim\ker(\gamma_T|_{D_T})=(|T|-k)-(|T|-d)=d-k.
$$

Projiziere nun H₀⊂N₀=A₂⊕C₁ auf C₁. Der Kern ist H₀∩A₂, das Bild hat Dimension höchstens dim C₁=4−d. Damit ergibt sich die beanspruchte Schranke vollständig:

$$
\boxed{\dim H_0\le (d-k)+(4-d)=4-k\le1.}\tag{H0}
$$

Dieser Beweis benutzt die Trägerbilanz (C), die direkte Ergänzung und die quadratische Rückkehr (ZR); er benutzt weder die zu widerlegende Gleichheit F(M₀)=F(N₀) noch die Gleichheit der ersten Produktbilder. (C) selbst benötigt natürlich die echte Ausgabeinjektivität, wie in §3 ausdrücklich gezeigt. Die Rechnung ist damit nicht zirkulär.

| (d,k) | dim C₁ | dim(A₂∩D_T) höchstens | Korrekturdimension dim H₀ höchstens |
|---|---:|---:|---:|
| (3,3) | 1 | 0 | 1; H₀ injiziert in C₁ |
| (4,3) | 0 | 1 | 1; H₀⊂A₂∩D_T |
| (4,4) | 0 | 0 | 0 |

### 5.4 Die fünfte Komponente und was noch fehlt

Schreibe p_e=π(e), g=e_S/w_S und δ=p_{e,S}−g p_S. g,δ sind nur auf S definiert. Die gemeinsamen Kerngleichungen auf e und w liefern exakt

$$
a_{i,S}\delta=g\,d_i(w)_S-d_i(e)_S,\qquad
b_{i,S}\delta=v_i(e)_S-g\,v_i(w)_S.\tag{Mix}
$$

Die bᵢ fallen in der ersten Gleichung gerade deshalb weg, weil es dieselben Vektoren auf W und e sind. Daraus folgt 𝒫₁(a_S)δ⊂r_S(K′)+g r_S(K′), 𝒫₂(a_S)δ⊂R+gR, bᵢ,Sδ∈r_S(K′)+g r_S(K′). Da g r_S(A₂)⊂r_S(B₂)⊂R, gilt im Quotienten Q sogar

$$
[a_{i,S}\delta]=[g\,d_i(w)_{B,S}],\qquad [b_{i,S}\delta]=-[g\,v_i(w)_{B,S}],
$$

mit B-Anteilen nach (A). Insbesondere [δ]=−[g z_{B,S}]. Die fünfte π-Komponente ist durch (P) eindeutig bestimmt, aber diese Gleichungen beweisen noch nicht ihre lineare Unabhängigkeit von den W-Komponenten.

Für x∈X sei y=x_S/w_S. Wähle k_x∈K″ mit r_S(k_x)=p_S y; nur seine S-Restriktion ist relevant. Die gemeinsame Restabbildung ist

$$
L_{a_iw}(x)=[a_{i,S}r_S(k_x)-r_{i,S}y],\qquad
L_e(x)=[g r_S(k_x)+\delta y].\tag{Rest}
$$

Hier stehen in allen vier Komponenten derselbe y und dieselbe Rückkehrrestriktion. Weder aᵢ noch g wird als wohldefinierte Multiplikation auf Q behandelt. Setze Y=X∩ker F_W^+ und H_W=H₀∩ker F_W^+. Ein weiterer Rangsatz liefert

$$
\dim G_+(X)-\dim G_+(H_0)=\dim F_W^+(X)-\dim F_W^+(H_0)+\dim L_e(Y)-\dim L_e(H_W).
\tag{Rang2}
$$

Sind die ersten vier Ranggewinne null, gilt M₀=N₀+Y und Y/H_W≅M₀/N₀ (neun Dimensionen). Der fehlende Test ist dann (E5 (25)/(26)):

$$
[g r_S(k_x)+\delta y]\notin L_e(H_W)\quad\text{für wenigstens ein }x\in Y.\tag{Offen-e}
$$

Zum Beispiel für c=ef(a)∈C₂, n∈N₀ mit x=c−n∈Y, ist y=g f(a_S)−n_S/w_S. Es muss der konkrete Ausdruck aus (Offen-e) außerhalb des gemeinsamen Korrekturbildes liegen. Die Inklusion δ f∈R+gR reicht dafür nicht; nach Multiplikation mit g liegt der Ausdruck nur in gR+g²R. Die Rückkehrvektoren werden nicht als modulstabil vorausgesetzt.

**Warum eine eindeutige Korrektur allein noch keinen Ranggewinn beweist:** Falls H₀=0 ist der Vertreter in X eindeutig, *sofern* die erste Bildgleichheit gilt. Falls H_W=0 ist der Vertreter in Y eindeutig, *sofern* die ersten vier Bildgleichheiten gelten. Dann ist der betreffende letzte Abzug null, aber es ist immer noch möglich, dass alle Restwerte selbst null sind. Die bloße Größe oder Eindeutigkeit des Korrekturraums gibt keine positive Untergrenze für den Bildrang auf X oder Y. Ein einziger nichtverschwindender Restwert bei H_W=0 würde dagegen genügen. Bei einer verbleibenden Geraden reicht ein Wert außerhalb ihres Bildes (zwei unabhängige Werte sind hinreichend). Dies ist der genaue Unterschied zwischen Fixierung einer Korrektur und Ausschluss des Falls.

## 6. Vollständiger Beweis II: Ausschluss von mindestens zwei Doppelknoten (DK)

### 6.1 Lokale Knotenstruktur auf T

Weil w_T=0, würde e_t=0 an einer Stelle t∈T nach (A) zum Verschwinden von K′, K″ und b₀K′ an dieser Stelle führen. Das widerspricht E=K″⊕b₀K′. Also e_t≠0 für alle t∈T. Nach Division durch e_T und Verwendung von (T) bilden die affinen Auswertungen auf T einen unter Produkten abgeschlossenen Raum mit Eins: Die Auswertungsbilder von 𝒫₁ und 𝒫₂ stimmen überein. Dieser Raum trennt alle verschiedenen Tripel a(t). Für einen Knoten λ (ein bestimmtes Tripel) und jeden anderen Knoten μ wähle einen affinen Faktor, der bei λ den Wert 1, bei μ den Wert 0 hat. Das Produkt dieser Faktoren ist die charakteristische Funktion von λ und gehört wegen Produktabschluss zum affinen Auswertungsraum. Damit ist dieser Raum der volle Funktionenraum auf den verschiedenen Tripeln, und die Anzahl der Knoten ist genau d.

Sei T_λ die Fasermenge des Knotens λ, τ_λ=e·1_{T_λ} auf ganz E nullfortgesetzt, U_T=span{τ_λ}⊂E_T. Beide Restriktionsbilder r_T(K′),r_T(K″) werden mit U_T identifiziert. Achtung: U_T⊂K″ gilt erst bei k=d. Die direkte Ergänzung impliziert E_T=U_T+b₀U_T. Auf jeder Faser wird der volle Koordinatenraum also von τ_λ,b₀τ_λ aufgespannt. Somit hat jeder Knoten höchstens zwei Stellen; an einem Doppelknoten müssen die Werte β,β′ von b₀ verschieden sein.

Da u(e)∈K′, hat u(e)/e auf einem Doppelknoten den konstanten Wert s_λ. Aus b₀π(e)∈K′ und π(e)=b₀e+u(e) folgt dort

$$
\beta(\beta+s_\lambda)=\beta'(\beta'+s_\lambda).
$$

Wegen β≠β′ gilt s_λ=−(β+β′). Daher sind die zwei Werte von π(e)/e gleich (−β′,−β), und die beiden Werte von b₀π(e)/e sind −ββ′. Aus d_i(e)/e knotenkonstant folgt, dass cᵢ=bᵢ−aᵢb₀ dort einen konstanten Wert c besitzt. Die Differenz der zwei Werte von v_i(e)/e=bᵢπ(e)/e ist dann c(β−β′), da der Anteil aᵢb₀π(e)/e konstant ist. Da auch v_i(e)∈K′, gilt c=0. Also

$$
(\pi(e)/e)|_{T_\lambda}=(-\beta',-\beta),\qquad b_i|_{T_\lambda}=a_i(\lambda)b_0|_{T_\lambda}.
\tag{DK-e}
$$

Es wurde nicht durch β, β′ oder ihre Summe geteilt; beide Einzelwerte dürfen null sein.

Für h∈W ist h_T=0. Damit ist π(h)_T=u(h)_T∈U_T. Auf dem Doppelknoten hat π(h)/e einen gemeinsamen Wert t; b₀π(h)∈K′ verlangt βt=β′t, also t=0. Daraus folgen auf **jedem** Doppelknoten auf T die lokalen Nullwerte

$$
\pi(h)=u(h)=d_i(h)=v_i(h)=0\quad(h\in W).
\tag{DK-W}
$$

Für π(h)=0 genügt bereits die starke Kerngleichung bei i=0. Keine Annahme über doppelte Auswertungspunkte auf S. An einem Einfachknoten folgt diese Nullwertbedingung nicht.

### 6.2 Quadratische Mischklasse und Funktional auf C₂/C₁

Angenommen, λ und μ seien zwei verschiedene Doppelknoten auf T. Wähle affine Interpolationsformen ℓ_λ,ℓ_μ mit Werten der entsprechenden Indikatorfunktionen auf allen T-Knoten (Existenz gerade bewiesen). Das quadratische Produkt verschwindet auf ganz T. Also

$$
c=e\ell_\lambda(a)\ell_\mu(a)\in C_2.
$$

Homogenisiere f∈𝒫₂ im Grad 2 mit der zusätzlichen Variablen X₀ zu einer homogenen Quadrik q. Schreibe v_λ=(1,a(λ)), v_μ=(1,a(μ)). Definiere das lineare Kreuzfunktional

$$
\mathfrak b(q)=q(v_\lambda+v_\mu)-q(v_\lambda)-q(v_\mu).
\tag{Kreuz}
$$

Für homogene Linearformen L,M gilt 𝔟(LM)=L(v_λ)M(v_μ)+L(v_μ)M(v_λ). Dies folgt durch Ausmultiplizieren, ohne Faktor 1/2. Wenn ein Faktor an beiden Knoten null ist, ist der Wert null. Für die homogenisierten Formen von ℓ_λ,ℓ_μ ist der Wert dagegen genau 1.

Weil die Auswertung f↦ef(a) auf 𝒫₂ injektiv ist, definiert (Kreuz) ein wohldefiniertes Funktional auf B₂ und insbesondere C₂. Auf C₁ verschwindet es: Ein Element ef∈C₁ hat f affin und f_T=0 (e_T≠0); seine Homogenisierung im Grad 2 ist X₀ mal eine Linearform, die an beiden Knoten null ist. Es entsteht somit ein **nichtnulliges Funktional auf C₂/C₁**, da die Mischklasse c+C₁ den Wert 1 hat. Insbesondere ist diese Mischklasse nicht null modulo C₁. Es wird nicht behauptet, dass das Funktional auf beliebigem B₁ verschwindet.

### 6.3 Alle Θ-Klassen liegen im Funktionalkern — Widerspruch erst mit den Ausgaben

Für j∈𝒴 ist jᵢ∈W nach §3. Mit u(jᵢ)=π(jᵢ)−b₀jᵢ und dᵢ(jᵢ)=bᵢjᵢ−aᵢπ(jᵢ) gilt

$$
\Theta(j)=\sum_i a_i u(j_i)+\sum_i d_i(j_i),
$$

weil Σaᵢjᵢ=0. Zerlege u(jᵢ),dᵢ(jᵢ) nach K′=A₂⊕B₁. Die A₂-Anteile sind auf S getragen. Durch (DK-W) müssen die B₁-Anteile an beiden Doppelknoten null sein. Da e_T≠0, sind diese B₁-Anteile von der Form e mal einer affinen Form, die an beiden Knoten null ist. In K″=A₃⊕B₂ ist die B₂-Komponente der obigen Summe also eine Summe von Produkten e·aᵢ·affine Form und e·affine Form. Bei Homogenisierung im Grad 2 hat jeder Summand einen Linearformfaktor, der an beiden Knoten null ist. Also ist der Kreuzfunktionalwert null.

Ferner ist Θ(j) auf S getragen, sodass seine B₂-Komponente wegen des ebenfalls getragenen A₃-Anteils tatsächlich in C₂ liegt. Damit vernichtet das Kreuzfunktional die C₂/C₁-Komponente jeder Θ-Klasse. Bis hierher handelt es sich um Kerngleichungen plus die übernommenen Strukturbedingungen.

Nun verlangt die **echte Ausgabeinjektivität** (U),(C), dass Θ(𝒴) modulo N₀ alle neun unabhängigen Klassen in M₀/N₀≅A₃/A₂⊕C₂/C₁ erzeugt. Insbesondere müsste jede C₂/C₁-Klasse erreichbar sein. Das widerspricht der Klasse c+C₁ mit Funktionalwert 1. Äquivalent hat Θ unter diesen lokalen Voraussetzungen höchstens 3+5=8 unabhängige Klassen statt 9.

$$
\boxed{\text{Ein echter Fall 5-7 hat auf }T\text{ höchstens einen Doppelknoten.}}
\tag{DK-Ausschluss}
$$

Der Beweis benötigt keine zusätzliche Annahme der fünf Produktbildgleichheiten und keine Modulstabilität. Er ist ein Teilzweigausschluss, kein allgemeiner Ausschluss von Fall 5-7. Mit m_D als Zahl der Doppelknoten gilt |T|=d+m_D. Daher |T|≤5 und |S|≥26. Die noch nicht ausgeschlossenen numerischen Möglichkeiten sind:

| d | k | m_D | Anzahl T-Stellen | Anzahl S-Stellen | H₀ |
|---:|---:|---:|---:|---:|---|
| 3 | 3 | 0 oder 1 | 3 oder 4 | 28 oder 27 | ≤1 |
| 4 | 3 | 0 oder 1 | 4 oder 5 | 27 oder 26 | ≤1 |
| 4 | 4 | 0 oder 1 | 4 oder 5 | 27 oder 26 | 0 |

Das sind nur noch offene notwendige Dimensionstypen, keine Existenzbehauptung.

## 7. Offene Tests bei null/einem Doppelknoten (DK (28)/(31), (33)/(37))

Die Nummern DK (28), (31), (33), (37) bezeichnen im Folgenden die Originalgleichungen des letzten Einzelberichts, hier mit vollständigen Definitionen. Ein Hut über einer nur auf S definierten Funktion bezeichnet ihre Nullfortsetzung auf E. Für einen Vektor v bezeichnen v^S bzw. v^T die Nullfortsetzungen der beiden Restriktionen. Alle Divisionen auf S erfolgen durch w_S, auf T nur durch e_T.

### 7.1 Gemeinsamer Transport über P: was wirklich auf S folgt

Setze H_T=K″∩E_T⊂U_T. Für t∈E_T folgt γ_T(P(t))=[t_T], und damit exakt

$$
\dim P(U_T)=d-k,\qquad \ker(\gamma_T|_{D_T})=P(U_T).
$$

Für jeden Knoten λ setze x_λ=P(τ_λ), y_λ=P(b₀τ_λ). Auf jedem Doppelknoten ist x_λ/e auf T null. Für einen doppelten λ hat y_λ/e an den Doppelknoten den Wert 1 bei λ, sonst 0. Das folgt, weil auf der lokalen Quotientenrichtung E_{T_λ}/Kτ_λ der Multiplikator b₀ eine Isomorphie von der konstanten Richtung induziert. Die y_λ der Doppelknoten sind modulo P(U_T) unabhängig und erzeugen zusammen mit P(U_T) den Raum D_T. Auf Einfachknoten sind diese Werte hierdurch nicht bestimmt.

Die echte Brücke auf S sind die globalen Vektoren

$$
k_\lambda=\tau_\lambda-b_0x_\lambda\in K'',\quad
k'_\lambda=b_0\tau_\lambda-b_0y_\lambda\in K'',\qquad
r_S(k_\lambda)=-b_{0,S}r_S(x_\lambda),\quad r_S(k'_\lambda)=-b_{0,S}r_S(y_\lambda).
$$

P kommutiert nicht nachgewiesen mit aᵢ. Für affine Interpolation ℓ_λ wie in §6 und doppelten λ liefert (DK-e) die T-Anteile

$$
(\ell_\lambda p_e)^T=b_0\tau_\lambda-(\beta+\beta')\tau_\lambda,\qquad
(\ell_\lambda b_ip_e)^T=-a_i(\lambda)\beta\beta'\tau_\lambda.
$$

Da ℓ_λ bᵢp_e und ℓ_λ dᵢ(e) in K″ liegen, ergeben sich durch Anwenden von P und Abziehen der T-Anteile die S-Identitäten (DK (17)–(19)):

$$
\begin{aligned}
P((\ell_\lambda b_ip_e)^S)&=a_i(\lambda)\beta\beta' x_\lambda,\\
P((\ell_\lambda d_i(e))^S)&=-a_i(\lambda)(\beta+\beta')x_\lambda,\\
P((b_0\ell_\lambda e)^S)&=\ell_\lambda e-y_\lambda.
\end{aligned}
$$

In den ersten beiden Gleichungen liegen die rechten Seiten schon in D_T, also verschwinden sie im eigentlichen Produktquotienten Q≅K′/D_T. Aus (DK-W) folgt ferner ℓ_λπ(h)∈E_S und P(ℓ_λ bᵢπ(h))=0 für h∈W. Dies sind tatsächliche Aussagen auf S, aber keine Kontrolle der Multiplikation dieser Rückkehrvektoren mit einem unbekannten x/w_S aus H₀.

### 7.2 Typ (3,3): der gemischte Fehler bestimmt den möglichen Erzeuger

Hier ist H_T=U_T, P(U_T)=0 und K″=M₀⊕U_T, daher R=r_S(M₀). D_T hat Dimension m_D (0 oder 1) und H₀∩A₂=0. Der Kern der formalen affinen Auswertung auf T hat Dimension eins. Wähle eine nichtnullige affine Form ℓ_* darin; c_*=eℓ_*∈C₁ ist nicht null und C₁=Kc_*.

Mit g=e_S/w_S, δ=p_{e,S}−g p_S definiere

$$
s_c=\widehat{p_S(c_{*,S}/w_S)}=\ell_*p_e-\widehat{\ell_*\delta}.
$$

Die zweite Gleichheit gilt auf ganz E, weil ℓ_* auf T null ist. Wegen H₀∩A₂=0 muss jeder nichtnullige Erzeuger von H₀ nach Normierung seiner C₁-Komponente die Form wf+c_* mit f∈𝒫₂ haben. Da p_T∈U_T, hat pf seinen T-Anteil in U_T⊂K″. Daher

$$
L_w(wf+c_*)=0\iff pf+s_c\in K''\iff P(s_c)=-wf.
$$

Hier gilt P(pf)=wf nach (ZR). Ferner P(ℓ_*p_e)=c_*, da ℓ_*u(e)∈K″. Damit ist der Kandidat eindeutig normiert:

$$
\boxed{x_*:=P(\widehat{\ell_*\delta}),\qquad
H_0\ne0\iff x_*\in c_*+A_2;\quad H_0=Kx_*\ \text{dann}.}\tag{DK 28}
$$

Offen ist, ob der B₁-Anteil dieses Projektorbildes gleich c_* sein kann bzw. muss. Die globalen gemischten Kerngleichungen sind

$$
a_i(wp_e-ep)=e d_i(w)-w d_i(e),\qquad
b_i(wp_e-ep)=w v_i(e)-e v_i(w).
$$

Sie liefern auf S den Fehler wδ, bestimmen aber nicht die in (DK 28) erforderliche A₂/B₁-Zerlegung von P(\widehat{ℓ_*δ}).

Falls H₀=Kx_*≠0, schreibe x_*=wf+c_*, s₀=pf+s_c∈K″. Aus pᵢ=aᵢp−rᵢ folgt

$$
p_i f+\widehat{p_{i,S}c_{*,S}/w_S}=a_i s_0-f r_i-\widehat{g\ell_*r_{i,S}}.
$$

Da π(W)_T⊂U_T⊂K″, ist der T-Anteil links für den Quotiententest unschädlich. Somit

$$
\boxed{H_W=0\iff\text{mindestens ein }P(a_i s_0-f r_i-\widehat{g\ell_*r_{i,S}})\ne0\quad(i=1,2,3).}\tag{DK 31}
$$

Die Nichtnullaussage ist offen. s₀∈K″ impliziert nicht aᵢs₀∈K″. Die lokalen Doppelknotenbindungen liefern nicht die Produkte mit g oder f auf S. Ohne Doppelknoten gilt D_T=0, die beiden Tests bleiben gültig, jedoch fehlen die lokalen Paaridentitäten völlig. Für beide Varianten ist weder der Wegfall der Korrekturgerade noch ihre Erkennung durch W bewiesen.

### 7.3 Typ (4,3): die fehlende knotenkonstante Richtung bestimmt die mögliche Gerade

Hier C₁=0, N₀=A₂, H_T=e𝓡₂(a) ist eine Hyperbene in U_T, P(U_T) eine Gerade. Aus (Aker) und ker(γ_T|D_T)=P(U_T) folgt H₀=A₂∩P(U_T). Schreibe H_T=ker ν für ν∈U_T*\{0}. Wähle λ mit ν(τ_λ)≠0 und normiere ν so, dass ν(τ_λ)=1. Dann x_*=P(τ_λ)≠0 und P(t)=ν(t)x_* für t∈U_T. Exakt gilt

$$
\boxed{H_0=Kx_*\ \text{genau dann, wenn }r_T(x_*)=0;\qquad H_0=0\ \text{sonst}.}\tag{DK 33}
$$

Die Knotenbindung erzwingt r_T(x_*)/e=0 an den Doppelknoten, aber nicht an den Einfachknoten (mindestens drei). Insbesondere kann ν am einzigen Doppelknoten null sein. Die für (DK 33) fehlende Aussage betrifft die Einfachknotenwerte.

Eine weitere notwendige, bereits hergeleitete Bindung: Schreibe z=z_A+eℓ_z, ℓ_z affin. Für f∈𝓡₂ gilt f(a)z=ℓ_z(a)e f(a)∈H_T, da f auf S verschwindet und fz∈K″ nach (ZR). Der knotenkonstante Multiplikator ℓ_z lässt daher H_T invariant. Es gibt α∈K mit

$$
\nu\circ m_{\ell_z}=\alpha\nu,\qquad P(\ell_z t)=\alpha P(t)\quad(t\in U_T).
$$

Insbesondere ℓ_z(μ)=α an allen Knoten mit ν(τ_μ)≠0. Ist ν am Doppelknoten nicht null, ist α=0 wegen (DK-W). Dies ist eine globale Projektorbindung, aber keine Aussage über das Produkt mit x_*/w_S.

Falls r_T(x_*)=0, schreibe x_*=wf (f∈𝒫₂) und k_λ=τ_λ−b₀x_*∈K″ wie oben. Dann

$$
p_i f=a_i\tau_\lambda-a_i k_\lambda+f z_i.
$$

Der erste Term ist rein auf T getragen. Da aᵢ(λ)k_λ∈K″, ist die gesuchte Erkennung auf S äquivalent zu

$$
\boxed{H_W=0\iff\text{mindestens ein }P\big(f z_i-(a_i-a_i(\lambda))k_\lambda\big)\notin D_T\quad(i=1,2,3).}\tag{DK 37}
$$

Der Test ist unabhängig von der Wahl des formalen Vertreters f, da sich das Produkt auf S nicht ändert. Die Nichtzugehörigkeit ist offen: fz_i ist nicht durch lokale Werte von e oder ℓ_z bestimmt, und die Zugehörigkeit von k_λ zu K″ kontrolliert nicht (aᵢ−aᵢ(λ))k_λ. Ohne Doppelknoten ist D_T=P(U_T)=Kx_*. Die Tests gelten weiterhin, aber die lokalen Paarbindungen und die mögliche Verschärfung α=0 fehlen.

### 7.4 Typ (4,4) und Schluss des gemeinsamen Angriffs

H₀=0 folgt schon aus (H0), somit auch H_W=0. Dieser Dimensionstyp wurde im letzten Bericht nicht weiter untersucht. In allen Typen ist weiterhin offen, ob es überhaupt einen positiven gemeinsamen Produktranggewinn gibt. Selbst wenn die Korrektur nach den vier W-Tests eindeutig ist, ist (Offen-e) noch zu zeigen (oder ein früherer Gewinn nachzuweisen). Bei null/einem Doppelknoten behaupten wir weder die Existenz eines echten Verfahrens noch einen Ausschluss. Der spezielle Ausschluss bei mindestens zwei Doppelknoten kommt unabhängig von der fünfteiligen Rangrechnung zustande.

## 8. Gegenmodelle zu abgeschwächten Bedingungen und frühere exakte Kontrollen

### 8.1 Altes GF(17)-Diagonalmodell aus T und R2

Arbeite über GF(17) und setze für die ersten 17 Koordinaten (a₁,a₂,a₃)=(t,t²,t³), t=0,…,16. Für die hinteren 14 Koordinaten wähle in dieser Reihenfolge 0, die drei Standardbasisvektoren uᵢ∈K³, die drei 2uᵢ, die drei uᵢ+uⱼ (i<j), die drei 3uᵢ und 4u₁. Die beiden Vektoren w,e sind die Indikatoren des vorderen bzw. hinteren Blocks. W=wP_{≤1}, J=W+Ke, K′=JP_{≤1}, K″=JP_{≤2}; b₀ vorne t¹⁰ und hinten zehnmal null, viermal eins. Das sind sämtliche Modelldaten; es fehlen b₁,b₂,b₃, π und die echte Ausgabeabbildung.

Die drei Rückkehrrelationen lauten a₁²w=a₂w, a₁a₂w=a₃w, a₁a₃w=a₂²w. Die sechs homogenen Produkte modulo J haben Rang 3. Bezeichnet T_j den auf S getragenen Vektor t^j, so ist N₀=span(T₀,…,T₆), M₀=span(T₀,…,T₉). Die unabhängigen Monomauswertungen bis Grad 16 auf GF(17) erlauben die Rechnung ohne Reduktion der in den Tests auftretenden Exponenten. Die erste Rückkehr eliminiert T₉, die zweite auf dem Kern der ersten T₈, die dritte T₇. In der zweiten Gleichung ist der konkrete Fehler für einen Vertreter mit T₈-Koeffizient 1 die Klasse [T₁₀]≠0 in E/K″; sie ergibt sich ebenso aus zweimaliger Multiplikation mit a₁, da a₁²=a₂ auf S.

Somit dim(M₂/N₀)=1 und dim(M₃/N₀)=0. Die echten Ausgaben würden (BR2/BR3) verlangen. Dieses feste Modell lässt sich also nicht ergänzen. Es widerlegt zugleich einen rein diagonalen Versuch, aus den ursprünglichen Rang- und Rückkehrdaten Modulstabilität abzuleiten: dim JP_{≤2}=20 wächst auf dim JP_{≤3}=26. Darüber hinaus verletzt es die erst später aus echten Ausgaben abgeleitete Restriktionsgleichheit (T): d₁=dim r_T(K′)=4, d₂=dim r_T(K″)=10. Der Träger hat nur 17 Stellen. Es ist deshalb **kein Gegenmodell zu den späteren vollständigen Strukturbedingungen**.

### 8.2 Neues GF(17)-Diagonalmodell aus R3

Die folgenden fünf Gruppen beschreiben die 31 Koordinaten vollständig; jede angegebene Stelle wird genau einmal pro Zeile angelegt. Alle Zahlen modulo 17. Die Buchstaben A/B/C in dieser Tabelle sind Gruppenbezeichnungen, nicht die Unterräume A_j/B_j/C_j.

| Gruppe | Punkte (a₁,a₂,a₃) | w | e | b₀ | Anzahl |
|---|---|---:|---:|---:|---:|
| A | (t,t²,t³), t=1,…,10 | 1 | 0 | 0 | 10 |
| B | (t,t²,t³), t=1,…,7 | 1 | 0 | 1 | 7 |
| C | (t,t²,t³), t=1,…,6 | 1 | 1 | 0 | 6 |
| T0 | 0,u₁,u₂,u₃ | 0 | 1 | 0 | 4 |
| T1 | dieselben vier Punkte | 0 | 1 | 1 | 4 |

S=A∪B∪C (23 Stellen), T=T0∪T1 (8 Stellen); W,J,K′,K″ wie im alten Modell. Die drei quadratischen Rückkehrrelationen sind dieselben. Die homogenen Relationserzeuger sind X₁², X₁X₂, X₁X₃−X₂² mit den beiden unabhängigen linearen Syzygien (X₂,−X₁,0) und (X₃,−X₂,−X₁); ihre neun linearen Vielfachen haben Rang sieben.

Auf S ist A₂ durch die Polynome bis Grad 6 in t gegeben, A₃ durch die Polynome bis Grad 9. Die zehn verschiedenen t-Werte machen A₃ zum vollen knotenkonstanten Raum auf diesen zehn Werten. C₁=0 (die vier hinteren Punkte sind affin unabhängig). Der Raum der formalen Polynome bis Grad 2, die auf allen vier T-Knoten verschwinden, wird von X₁²−X₁,X₂²−X₂,X₃²−X₃,X₁X₂,X₁X₃,X₂X₃ erzeugt. Auf der Momentenkurve erzeugen diese sechs Polynome t,…,t⁶, deren Auswertung auf t=1,…,6 invertierbar ist. Daher C₂ ist der volle sechs-dimensionale Koordinatenraum der Gruppe C. Es gilt N₀=A₂, M₀=A₃⊕C₂, und beide Summanden von M₀ sind unter den drei Diagonaloperatoren stabil. Also dim(M₃/N₀)=9 und gemeinsamer diagonaler Rückkehrrang null.

Die A- und B-Räume sind direkt, weil an den zehn A-Stellen e=0 und die A-Polynome dort eindeutig bestimmt sind. Zur direkten Ergänzung: Sei x+b₀y=0 mit x∈K″,y∈K′. Auf Gruppe A verschwindet der gesamte A₃-Anteil von x; auf T0 und C verschwindet sein verbliebener B₂-Anteil, also x=0. Aus b₀y=0 folgt auf Gruppe B das Verschwinden des A₂-Polynoms an sieben Stellen, also seines ganzen A₂-Anteils; auf T1 folgt das Verschwinden des affinen B₁-Anteils. Also y=0. Wegen der Dimensionen ergibt sich E=K″⊕b₀K′.

### 8.3 Exakte Resultate und Grenzen beider Modelle

Die folgenden Werte stammen aus den früher ausgeführten exakten Gaußrechnungen (Reproduktionscode in §8.5). Es wurde für diese Übergabe nicht neu gerechnet.

| Größe / abgeschwächte Bedingung | Alt | Neu |
|---|---:|---:|
| r, char K≠2, a₀=1 | 31, ja | 31, ja |
| dim J,K′,K″ | 5,11,20 | 5,11,20 |
| ρ, rk L_Yang, rk H_Yang | 4,6,9 | 4,6,9 |
| D=Kw, dim W=4 | ja | ja |
| Drei quadratische Relationen kehren in W zurück | ja | ja |
| dim A₂,A₃,B₁,B₂ | 7,10,4,10 | 7,10,4,10 |
| K′=JP_{≤1}, K″=JP_{≤2} | ja | ja |
| dim JP_{≤3} | 26 | 20 |
| E=K″⊕b₀K′ | ja | ja |
| dim Z₂, dim ker σ=dim δ₁(J⁶) | 6, 24=24 | 6, 24=24 |
| SN2 über GF(17) | ja | ja |
| d₁,d₂ | 4,10 | 4,4 |
| Restriktionsgleichheit (T), Trägergrenze | nein | ja |
| dim(M₀/N₀) | 3 | 9 |
| dim(M₁/N₀), dim(M₂/N₀), dim(M₃/N₀) | 2,1,0 | 9,9,9 |
| Rang der gemeinsamen diagonalen Rückkehr auf M₀/N₀ | 3 | 0 |

Für das neue Modell gilt SN2 auch über einer algebraischen Erweiterung: Auf Gruppe A ist ein Element von J ein Polynom vom Grad ≤3. Multipliziert mit einer nichtnulligen affinen Richtungsform ergibt dies ein Polynom vom Grad ≤6, das auf den zehn verschiedenen Werten nur dann verschwindet, wenn der erste Faktor null ist. Das J-Element ist dann ein Vielfaches von e; auf den vier affin unabhängigen T-Punkten kann eine nichtnullige affine Richtungsform nicht überall verschwinden. Daher kann das Produkt nur für das Nullelement von J null sein. Auch ρ bleibt 4 nach Körpererweiterung, da w stets im Kern liegt und eine Richtung mit Rang vier bereits über GF(17) existiert. Die Gleichheit der Koszul-Räume folgt aus σδ₁=0 und den gleichen Dimensionen. Die stärkere echte Ergänzung (U) wird **nicht** als Modelleigenschaft behauptet, ebenso wenig FE. Die Bezeichnung „Gegenmodell“ betrifft nur die in der Tabelle aufgeführten abgeschwächten Bedingungen, nicht eine echte Zerlegung der Matrixmultiplikation.

### 8.4 Warum auch das neue Modell kein Verfahren ist

**Erste Kontrolle (R3 §4.4):** Für die festgelegten b₀-Werte 0/1 an den sieben A/B-Paaren mit gleichem t besitzt u(w)∈K′ dort gleiche Werte U(t), ein Polynom vom Grad ≤6. Die zweite Kerngleichung b₀π(w)∈K′ zwingt auf den Paaren U(t)=−1, damit auf allen zehn A-Werten. Nach (Kern) liegt cᵢw in K″ und hat auf den Paaren ebenfalls gleiche Werte. Aus bᵢπ(w)∈K′ folgt cᵢ=0 an den Paaren. Auf A besitzt cᵢw=aᵢu(w)+dᵢ(w) eine Darstellung vom Grad ≤6, also erzwingen sieben Nullstellen das Verschwinden auf allen A-Werten. Somit cᵢw nur auf C getragen, Θ(𝒴) ebenfalls auf C getragen. Höchstens sechs Ausgabeklassen widersprechen neun. Diese Rechnung ist modellspezifisch; sie verwendet die Paare und den Momentenkurvengrad.

**Kürzere, stärkere Kontrolle (K §4):** Für die vorgegebenen Werte des neuen Modells gilt b₀²=b₀. (P) liefert für h∈J sogar u(h)=−h und π(h)=(b₀−1)h; b₀π(h)=0. Dann cᵢh=aᵢu(h)+dᵢ(h)∈K′. Es folgt Θ(𝒴)⊂K′, also Rang null statt neun. Auch dies ist kein allgemeiner Satz über b₀. Ein quadratisches Verhältnis b₀²=λb₀+μ genügte auf S ebenfalls, denn es lieferte u(h)=−λh für h∈W. Allgemeiner würde b₀²w=b₀ℓ(a)w+f(a)w mit ℓ affin und f vom Grad ≤2 zu z∈W und damit zum Widerspruch aus §4.1 führen. Eine solche Relation ist nicht allgemein gezeigt.

Ein späterer Nutzerhinweis zum Ausschluss beliebiger b₀-Wahlen im speziellen Paarmodell diente im Einzelbericht E1 nur als Motivation und wurde dort nicht eigenständig nachgerechnet. Hier wird er nicht als zusätzlich geprüftes Resultat aufgenommen. Die oben beschriebenen Nicht-Ergänzbarkeitsbeweise beziehen sich auf die festen angegebenen Modelldaten. Der allgemeine Ausschluss von mindestens zwei T-Doppelknoten in §6 betrifft allerdings auch die vier T-Doppelknoten dieses neuen Modells, sobald die echte Fallstruktur vorausgesetzt wird. Das Modell erklärt deshalb, warum frühere diagonale Tests allein nicht reichten; es ist **kein** Gegenmodell zu den stärkeren späteren Brent-Bedingungen.

### 8.5 Reproduktionscode der früheren Gaußkontrollen (unverändert aus R3)

Der folgende Code ist der in R3 dokumentierte, bereits ausgeführte Python/NumPy-Test für beide festen Modelle. Die Schleifen über Richtungen prüfen ρ und SN2, suchen keine Verfahren. Alle Rangrechnungen modulo 17; keine Toleranz.

```python
import numpy as np
from itertools import product,combinations
p=17
def rref(A):
 A=np.asarray(A,dtype=np.int64).copy()%p;i=0; piv=[]
 for j in range(A.shape[1]):
  k=next((k for k in range(i,len(A)) if A[k,j]),None)
  if k is None:continue
  A[[i,k]]=A[[k,i]];A[i]=A[i]*pow(int(A[i,j]),-1,p)%p
  for k in range(len(A)):
   if k!=i:A[k]=(A[k]-A[k,j]*A[i])%p
  piv.append(j);i+=1
  if i==len(A):break
 return A,piv
def rank(A):return len(rref(A)[1])
def basis(A):
 R,P=rref(A);return R[:len(P)]
def ker(A):
 R,P=rref(A); out=[]
 for j in range(R.shape[1]):
  if j not in P:
   x=np.zeros(R.shape[1],dtype=np.int64);x[j]=1
   for i,k in enumerate(P):x[k]=-R[i,j]%p
   out.append(x)
 return np.array(out,dtype=np.int64).reshape(-1,R.shape[1])
def calc(rows):
 arr=np.array(rows)%p;a=arr[:,:3].T;w,e,b0=arr[:,3:].T
 J=np.array([w,*(a*w),e]); W=J[:4];S=np.flatnonzero(w);T=np.flatnonzero(w==0)
 def ext(A):return basis(np.vstack([A,*[A*x for x in a]]))
 K=ext(J); L=ext(K); L3=ext(L)
 N=ker(J); NL=ker(L)
 F=[(J*x)@N.T%p for x in a]; Z=np.zeros_like(F[0]); H=np.block([[F[1],-F[0],Z],[F[2],Z,-F[0]],[Z,F[2],-F[1]]]);
 rho=max(rank(sum(c*f for c,f in zip(cc,F))) for cc in product(range(17),repeat=3) if any(cc))
 E_S=np.eye(len(w),dtype=np.int64)[S];M0=ker(NL@E_S.T)@E_S%p
 Ms=[M0]
 for ai in a: Ms.append(ker(NL@(Ms[-1]*ai).T)@Ms[-1]%p)
 Q=np.vstack([NL@(M0*ai).T for ai in a]);
 A2=ext(W);A3=ext(A2); B1=ext(e[None,:]);B2=ext(B1)
 print('n,S,T',len(w),len(S),len(T),'dims',rank(J),len(K),len(L),len(L3),'sum',rank(np.vstack([L,b0*K])))
 print('H',rank(H),'D',5-rank(np.hstack(F)),'rho',rho,'L',rank(np.vstack(F)))
 print('A2,A3,B1,B2',len(A2),len(A3),len(B1),len(B2),'d1,d2',rank(K[:,T]),rank(L[:,T]))
 print('M dims',[(len(M),rank(np.vstack([K,M]))-len(K)) for M in Ms],'joint rank',rank(Q))
 print('relations', [np.all(x%p==0) for x in [a[0]**2*w-a[1]*w,a[0]*a[1]*w-a[2]*w,a[0]*a[2]*w-a[1]**2*w]])
 # syzygy equality rank of delta via dimension 30 - (15-H), sigma nullity 44-20
 print('delta, sigma kernel',30-(15-rank(H)),4*len(K)-len(L))
 # SN2: verify for each nonzero projective affine multiplier rank(J times multiplier) = 5
 # projective representatives by first nonzero coordinate normalized to 1
 print('SN2',all(rank(J*(cc[0]+np.array(cc[1:])@a))==5 for i in range(4) for tail in product(range(p),repeat=3-i) for cc in [tuple([0]*i+[1]+list(tail))]))
 return a,w,e,b0,J,K,L,Ms
rows=[]
for t in range(1,11):
 x=(t,t*t,t**3)
 rows.append((*x,1,0,0))
 if t<=7:rows.append((*x,1,0,1))
 if t<=6:rows.append((*x,1,1,0))
for x in [(0,0,0),(1,0,0),(0,1,0),(0,0,1)]:
 for b in (0,1):rows.append((*x,0,1,b))
calc(rows)
rows0=[(t,t*t,t**3,1,0,pow(t,10,p)) for t in range(17)]
I=np.eye(3,dtype=int)
tail=[np.zeros(3,dtype=int),*I,*(2*I),*[I[i]+I[j] for i,j in combinations(range(3),2)],*(3*I),4*I[0]]
rows0 += [(*x,0,1,int(i>=10)) for i,x in enumerate(tail)]
calc(rows0)
```

Ausgabe (neues Modell zuerst, altes danach; `M dims` enthält jeweils Dimension und Dimension modulo $K'$ nach 0,1,2,3 Rückkehrtests):

```text
n,S,T 31 23 8 dims 5 11 20 20 sum 31
H 9 D 1 rho 4 L 6
A2,A3,B1,B2 7 10 4 10 d1,d2 4 4
M dims [(16, 9), (16, 9), (16, 9), (16, 9)] joint rank 0
relations [True, True, True]
delta, sigma kernel 24 24
SN2 True
n,S,T 31 17 14 dims 5 11 20 26 sum 31
H 9 D 1 rho 4 L 6
A2,A3,B1,B2 7 10 4 10 d1,d2 4 10
M dims [(10, 3), (9, 2), (8, 1), (7, 0)] joint rank 3
relations [True, True, True]
delta, sigma kernel 24 24
SN2 True
```

Die Ausgabe `relations` wurde hier nur um die NumPy-Typdarstellung `np.True_` bereinigt, nicht inhaltlich verändert. $D=Kw$ folgt aus dem berechneten Rang und $a_iw\in J$; die Relationenschar ist aufgrund von $\dim A_2=7$ und $\dim W=4$ vollständig. Der `joint rank` ist der Rang der vertikal gestapelten drei Annihilator-Matrizen auf einer Basis von $M_0$; weil $N_0$ im Kern liegt, ist dies zugleich der Rang der in §3.2 beschriebene gemeinsame Quotientenabbildung.

## 9. Echter AlphaEvolve-32er: Reichweite der Kontrolle (R2 §4.4)

Quelle: [Sedoglavics Katalog ⟨2,4,5:32⟩](https://fmm.univ-lille.fr/2x4x5.html), dort AlphaEvolve zugeordnet. Die beiden komprimierten Maple-Datendateien waren bei R2 nicht abrufbar. Stattdessen wurde das offizielle [AlphaEvolve-Verifikationsnotebook](https://github.com/google-deepmind/alphaevolve/blob/main/matmul_tensor_decompositions/verification_rank.ipynb) gelesen (Blob-SHA `aede9fc1d9a0d0446168fd27ade9cbcc90eeae94`, Datenzelle `decomposition_245`). Eine Übereinstimmung mit den Maple-Dateien Term für Term ist nicht verifiziert.

Die drei Faktoren A,B,Z des Notebooks haben Formate 8×32, 20×32 und 10×32, Einträge in (1/2)ℤ; Z speichert die transponierte Ausgabe. Für ⟨4,2,5⟩ wurden die Faktoren permutiert, Indizes ab 0:

$$
\alpha_{ij,t}=A_{4j+i,t},\quad \beta_{jk,t}=Z_{2k+j,t},\quad C_{ik,t}=B_{5i+k,t}.
$$

Alle 1600 skalaren Brent-Identitäten wurden durch Multiplikation aller Faktoren mit 2 und Summation ganzzahliger Dreifachprodukte geprüft; Sollwert jeweils 0 oder 8, keine Abweichung. Damit liegt ein Verfahren der Länge 32 über ℤ[1/2] vor, insbesondere über Körpern der Charakteristik ≠2. Das ist eine obere Schranke, kein Minimalitätsbeweis.

Für eine Kontrolle der allgemeinen Kerngleichungen wurde über GF(17) zusätzlich folgender Rahmen gewählt:

$$
S_*=\begin{pmatrix}1&0&0&0\\0&1&0&0\\2&0&1&0\\3&0&0&1\end{pmatrix},\qquad T_*=\begin{pmatrix}1&2\\0&1\end{pmatrix}.
$$

Dabei A_alt=S_* A_neu T_*, B_alt=T_*^{-1}B_neu, C_neu=S_*^{-1}C_alt. Anschließend wurde jeder Term durch Teilen seiner α-Form durch ihren nichtnulligen e₀₀-Koeffizienten λ_t und Multiplizieren der β-Form mit λ_t auf (SC) gebracht. Alle 1600 Brent-Identitäten wurden erneut modulo 17 geprüft (keine Abweichung). Für fünf j=qₖ und drei i wurden je drei weitere Tests durchgeführt: cᵢj=aᵢu(j)+dᵢ(j), die Kernzugehörigkeit der Fehler u(j),dᵢ(j) sowie cᵢj∈K″. 45 zusammengefasste Tests, keine Abweichung. Die tatsächlichen Rangdaten in diesem Rahmen: dim J=5, dim K′=12, dim K″=20, dim D=0.

**Reproduktionsschema** (die Originaldaten aus der angegebenen Zelle, nicht erneut in dieser Übergabe eingebettet):

```text
A,B,Z = decomposition_245, alle Einträge zunächst mit 2 multipliziert
alpha[i,j,t] = A[4*j+i,t]
beta[j,k,t]  = Z[2*k+j,t]
C[i,k,t]     = B[5*i+k,t]
für alle i,j,l,k,u,v:
    sum_t alpha[i,j,t]*beta[l,k,t]*C[u,v,t]
      == 8*(j==l)*(i==u)*(k==v)
# danach durch 2 in GF(17) teilen, S_*,T_* anwenden,
# auf SC skalieren, obige Schleife mit Sollwert 1 statt 8
# K' = ker Gamma (20 x 32), K'' = sum a_i K'
# J = span q_k, D = ker(j -> ([a_1j],[a_2j],[a_3j]) modulo J)
# für j=q_k, i=1..3: die drei oben genannten Kerntests
```

Die Prüfung geschah mit ganzzahligen JavaScript-Zahlen innerhalb der exakten Ganzzahlgrenze und modularer Gaußelimination. Es wurde kein externes Notebook ausgeführt. Die Spezialannahmen des hypothetischen 31ers (insbesondere D=Kw≠0, dim K′=11, neun unabhängige Θ-Klassen in K″/K′, die direkte Ergänzung mit b₀K′) wurden dem 32er nicht auferlegt. Weil D=0 im geprüften Rahmen ist, sind (BR2/BR3) mit w≠0 und alle späteren Spezialtests nicht instanziierbar. Der 32er eignet sich zur Kontrolle von Vorzeichen, Indizierung und allgemeinen Brent-Gleichungen, nicht als nichtvakuose Positivkontrolle der besonderen quadratischen Rückkehr oder der Doppelknotenargumente. Es folgt nichts über D in anderen Rahmen. Die 32er-Rechnung wurde in den Folgeaufträgen nicht wiederholt.

## 10. Offene Aussagen, genaue Reichweite und drei Prüffragen für die Gegenlese

Die frühere Erkundung hat die notwendigen Bedingungen schrittweise verschärft, nicht die Existenz eines 31ers entschieden. Insbesondere fehlen eine allgemeine kubische Rangabschätzung (F), eine positive gemeinsame Produktbilddifferenz (Rang1)/(Rang2), die Entscheidung der Tests (DK 28)/(DK 33) und, falls eine Korrekturgerade existiert, der Nachweis ihrer Erkennung durch (DK 31)/(DK 37). Auch bei H_W=0 bleibt ein Nichtnullwert aus (Rest)/(Offen-e) zu zeigen. Eine Festlegung des Korrekturvektors oder die Unmöglichkeit der früheren GF(17)-Modelle reicht nicht. Die 5-6-Transferrechnung bleibt unabhängig gegenzulesen. Es wurde weder der ganze Fall 5-7 noch der ganze Fall 5-6 ausgeschlossen.

**Drei konkrete Prüffragen an ein unabhängiges Modell (Gegenlese, nicht neuer Auftrag zur Suche):**

1. Tragen die Strukturvoraussetzungen aus S10-06/T unter genau den angegebenen Normalform- und Körperannahmen? Prüfe insbesondere den Transfer-Ausschluss in 5-6 (b=6 und generischer Richtungsrang) sowie in 5-7 die Rückkehr der drei quadratischen Relationen nach W und dim A₃≤10. Prüfe darauf aufbauend die direkte Zerlegung (A) und die Ausgabeinjektivität (U),(C); nenne gegebenenfalls den ersten nicht folgenden Schritt.
2. Trägt der Beweis der Korrekturschranke (H0) in §5 vollständig, einschließlich (ZR), der Identifikation Q≅K′/P(E_T) und des Rangs von γ_T auf D_T? Prüfe für null/einen Doppelknoten die beiden Erzeugertests (DK 28)/(DK 33) und die Resttests (DK 31)/(DK 37) auf Äquivalenz, Vorzeichen und korrekte Träger. Gibt es irgendwo eine unzulässige Annahme der Stabilität oder eine übersehene zusätzliche Korrekturfreiheit?
3. Trägt der Teilzweigausschluss (DK-Ausschluss) in §6 aus den tatsächlichen Kerngleichungen und den unabhängigen Brent-Ausgaben? Prüfe die lokalen Nullwerte (DK-W), die Injektivität der e-Auswertung, die Wohldefiniertheit und Nichtnulligkeit des Kreuzfunktionals auf C₂/C₁ und sein Verschwinden auf allen Θ-Klassen. Ist die Schlussfolgerung |S|≥26 für jeden der angegebenen Dimensionstypen gerechtfertigt, ohne die zu verletzende Produktbildgleichheit vorauszusetzen?
