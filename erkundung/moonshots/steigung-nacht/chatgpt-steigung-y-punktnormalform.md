Außerhalb der Stufen, ungeprüft, kein Status.

# Nachtangriff XII: Das bewegte Ausgabepencil lokalisiert die Y-Stellen

2.1.2027, Dot (OpenAI ChatGPT; genaue Modellversion nicht verlässlich verfügbar). Lesestand wie X/XI: [1b40159cfdfad9308a8846a4c681a8365b2fa6b7](https://github.com/Justus42/matmul-rank-n2m/commit/1b40159cfdfad9308a8846a4c681a8365b2fa6b7). Nur lesend, keine Statussetzung, Gegenlese offen, kein Lean. H = hergeleitet, N = nachgerechnet, Ü = übernommen, V = vermutet.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Das lineare Ausgabepencil \(W(s,t)\) trifft den Zielkoeffizientenraum für nichtbinäre innere Farbe nur in null; sein rationaler Graph über dem Pfadtupelraum hat genau drei einfache innere Pole (mit bekanntem Wachstum im unnormierten Rahmen). | H/N | Beliebig breite binäre Verfahren mit unabhängigen Produkten |
| **Y-Lokalisierung:** Für den Raum T_Y der Y-gestützten Zielkoeffizienten kostet die Sättigung unter den drei binären Punktmultiplikatoren exakt \(d-d_\Omega\). Ein punktlokaler Zielteil hat Kodimension höchstens \(7(d-d_\Omega)\). Insbesondere im extremen LP-Profil \(d_\Omega=d\) ist der gesamte Y-Zielraum punktweise direkt zerlegt. | H/N/Ü | Nicht nur straff; unabhängige Produkte |
| Sind außerdem \(\xi=\sigma_3=0\), sind alle Y-Pfadspannen punkt- und farbdirekt und es gibt eine **exakte lokale Normalform aus Zweier-, Dreier- und Extra-Einzelblöcken**. Die Zahl der nichttrivialen Extra-Richtungen ist exakt \(D-u\); ihre rechten Zusatzwerte sind punktweise unabhängig. | H/N | Eben die bisher numerisch kritischste Fehlerfamilie, beliebige Breite |
| Die Y-only-Ausgabepencilkerne haben minimalen Index 1 oder 2. In der Normalform ist Index 2 exakt die Zahl der lokalen Dreierblöcke. | H/N | Sättigung; ohne Sättigung gilt die allgemeine Gradformel in §3 |
| Die drei Zielräume, deren Koeffizienten von einer binären linken Farbe in Zielkoeffizienten überführt werden, sind **direkt**. Im vollen generischen Rahmen scheidet je Farbe höchstens der Ausgabepencil-Defekt viele Pfadrichtungen von diesem Zielraum. | H/N | Allgemeine Fehlerlage, präziser generischer Defekt |
| Inneres quadratisches Pencil: mindestens \(\theta-2\xi\) lineare bewegte Kanäle; die gemeinsame Schnittdimension aller drei **binären** Pfadbilder ist mindestens \(u-\sigma_3-2\xi\). | H/N/Ü | Allgemeine Lage, insbesondere erzwungene volle gemeinsame Schnittmenge im extremen Profil |
| Die feste Singer-Kerninjektion zur stärkeren Farbungleichung aus XI hält **nicht** allein bei Klassenunabhängigkeit. Expliziter universeller 345D-Zeuge; ihm fehlen auch nach Sättigung 196 Klassen zur Vollständigkeit. | N/H | Abstraktes Klassenmodell; kein Brent-Gegenbeispiel |
| Keine neue unbedingte Steigungszahl. | Grenze | Nachtwert bleibt 4317539/882847; Körperabstand und exakte Steigung offen |

**Urteil zuerst.** Der interessanteste Gewinn dieser Runde ist nicht eine neue LP-Dezimalstelle. Die bisher abstrakten Defekte \(d_\Omega=d,\sigma_3=\xi=0\) an der extremen arithmetischen Ecke bedeuten eine sehr starre geometrische Normalform für **sämtliche Y-Stellen**, nicht nur für eine Farbgruppe. Genau die fehlenden globalen Übergänge aus den Rang-zwei-Stellen lassen sich jetzt isolieren: lokale Y-Paar-/Dreierformen plus ein gemeinsamer u-dimensionaler dreifarbiger Rest. Die neue Normalform benötigt keine Aufzählung der 42/63 linken Labels. Unbedingte Körpertrennung noch nicht erreicht.

## 1. Zwei Koeffizientenpencils [H/Ü]

Wie in Fables [Wörterbuch W0–W3, §1–2](https://github.com/Justus42/matmul-rank-n2m/blob/1b40159cfdfad9308a8846a4c681a8365b2fa6b7/erkundung/a10-a12/fable-beweisarchitektur.md): p_t,q_t linke Spalten, x_t,y_t vertauschte rechte Zeilen; r=5m−k. E=V⊗X (dim3m), T⊂F₂^r ist der Zielkoeffizientenraum mit dim T=3m (Bild der Ausgabedualabbildung Z=C*), Π die Pfadtupelabbildung, V_path ihr Bild mit dim v=r−3m=2m−k. Wir setzen hier unabhängige Produkte A_t⊗B_t voraus, wie bei einem Minimalverfahren, also ker Π=T. N(w) ist für w∈T die zugehörige Zielmatrix, und Z(N(w))=w. Rechte und linke Rang-eins-Nullterme sind bereits gestrichen.

Seien U(w),B(w),C(w),D(w) die vier unnormierten äußeren Matrizen der Koeffizientenkombination w, in dieser Reihenfolge Σw p⊗x, Σw p⊗y, Σw q⊗x, Σw q⊗y. Bei Zielkoeffizienten U=D=0, B=C=N(w). Die drei Pfadtupelkoordinaten sind (U,D,U+D+B+C).

Definiere für innere Farbe (s,t) den **Ausgabepencilraum**

    W(s,t)={w∈F₂(s/t)^r : (s p_i+t q_i)w ∈ T für i=1,2,3}.

Produkte auf der Stellenmenge sind koordinateweise. Hier handelt es sich nicht um das H oder W der ersten Eingabetransporter. Im skalierten Rahmen von Fables [Randtyp §1–2](https://github.com/Justus42/matmul-rank-n2m/blob/1b40159cfdfad9308a8846a4c681a8365b2fa6b7/erkundung/moonshots/claude/fable-randtyp-steigung.md) ist dieser Raum das unnormierte C^⊥ (die skalierte Form ist durch Multiplikation mit dem Quadrat des äußeren Normierers erhalten). Damit dim W=v−g−d, Rang seiner Ω-Projektion q. Bei generischem bewegten (s,t) bezeichne h_gen=v−dim W(s,t); wenn g,d generisch gemessen werden, h_gen=g+d. An einem besonderen F₄-Punkt kann der Rang kleiner sein: h_gen≥g+d dieses Punktes. Die folgenden Pol-Rangschranken benutzen den generischen h_gen, nicht stillschweigend den eventuell kleineren F₄-Wert.

### 1.1 Der kubische Graph

Für w∈W(s,t) gilt für sämtliche i,j aus der Zielrelation von (s p_i+t q_i)w:

    Σ_t w_t(s p_{ti}+t q_{ti})(s p_{tj}+t q_{tj})(s x_t+t y_t)=0.

Nehme i=j, benutze die ursprüngliche Binarität p_i²=p_i, q_i²=q_i. Dies ist die Matrixgleichung

    s³ U(w)+s²t B(w)+st² C(w)+t³ D(w)=0.              (Cub)

Für einen Zielkoeffizienten wird sie zu st(s+t) N(w)=0. Bei nichtbinärer innerer Farbe ist der Faktor nicht null. Daher W∩T=0. Dieser letzte Schluss gilt auch für nichtminimale korrekte Darstellungen, denn N|T ist injektiv.

Setze für d=(d₁,d₂,d₃)=Π(w) und st(s+t)≠0:

    B(w)= ((s+t)/t)d₁ + (t/s)d₂ + (t/(s+t))d₃.       (Graph)

Das folgt aus (Cub) nach C=B+d₁+d₂+d₃. Weil T alle Zielmatrizen erzeugt, kann man eine lineare Sektion d↦w_d mit B(w_d)=0 wählen. Dann ist W(s,t) eine Untermenge des Graphen

    w_v(d)=w_d+Z(((s+t)/t)d₁+(t/s)d₂+(t/(s+t))d₃)

von Kodimension h_gen. Dies ist eine neue explizite Graphform für das Ausgabepencil. Als Gleichung ist (Cub) notwendig, nicht automatisch hinreichend für W. Die noch fehlenden Bedingungen sind genau Π((s p_i+t q_i)w_v(d))=0.

## 2. Y-Lokalisation mit **exaktem** Fehlerpreis [H/Ü]

T_Y={w∈T: Träger⊆Y}. Schreibe v=2m−k, ε=|Ω|−m−k=D+u und h_Y=d−d_Ω≥0 (das Profil-d_Ω, nicht der Pfadrang aus X). Nach den früheren allgemeinen Identitäten ist Rang C_Ω=|Ω|−u; daher

    t_Y=dim T_Y=3m−|Ω|+u=v−D.

Auf Y hat die linke Matrix Rang eins und ist P_t⊗a_t, P_t ein nichtnulliger binärer äußerer Punkt, a_t einer der drei inneren Rang-eins-Werte. Definiere die skalarwertige Eigenfarbe \(\lambda_t(s,t)\) durch s p_t+t q_t=λ_t P_t. Sie ist auf jeder der drei Y-Klassen eines der Polynome s,t,s+t.

Setze

    L_Y={y∈F₂^Y : P_i y∈T_Y für i=1,2,3}.

Multiplikation mit der Diagonalen λ_t identifiziert W(s,t)∩F^Y isomorph mit L_Y nach Körpererweiterung. Deshalb ist L_Y selbst binär definiert und dim L_Y= v−g−d−q.

**Behauptung.** L_Y⊂T_Y. Denn für jede Farbe c hat der linke Pfadwert auf Y die Form μ_c(t)P_t, mit μ_c(t)∈F₂; aus P_i y∈T_Y folgt Σ y_t P_{ti} μ_c(t) P_t⊗ρ_c(t)=0. Die i-te äußere Zeile davon ist wegen P_{ti}²=P_{ti} genau die i-te Zeile der Pfadgleichung für y. Summation über die drei Zeilen ergibt Π(y)=0. Produktunabhängigkeit gibt y∈T_Y. Damit der exakte Preis

    **dim T_Y−dim L_Y=d−d_Ω=h_Y.**                    (YL)

Hier benutzen wir D=g+d_Ω+q, Ü aus Fables Randtyp und Dots Kopplungspreis. Diese Identität ist nicht gültig für absichtlich abhängige A⊗B-Produktlisten; die Gegenprobe q_example demonstriert den Unterschied.

Sei T_loc=⊕_{P≠0}(T_Y∩F^{Y(P)}), wobei Y(P) die Y-Terme mit linkem äußerem Punkt P bezeichnet. Wähle zunächst y∈L_Y (Kosten h_Y), erzwinge zusätzlich P_i y∈L_Y (drei weitere Kosten je h_Y, da P_i y bereits in T_Y), dann P_iP_j y∈L_Y für i<j (weitere höchstens 3h_Y). Jetzt liegen alle quadratfreien Punktmonomprodukte bis Grad3 mit y in T_Y. Die sieben binären Punktindikatoren sind Linearkombinationen dieser Monome, also liegt jedes punktweise abgeschnittene y in T_Y. Somit

    **t_Y−dim T_loc≤7 h_Y.**                         (YL7)

Bei h_Y=0 gilt T_loc=T_Y genau. Dieser Schluss ist kein asymptotischer, sondern gilt in jeder Breite. Schreibe s_P=dim(T_Y∩F^{Y(P)}), s=Σs_P. Für jedes P enthält der Produktspann der Y(P)-Terme die Target-Blockmatrizen I₂⊗X_P, dim X_P=s_P, denn N(w)=P⊗x. Die rechte Spanne hat mindestens Dimension2s_P im Raum F₂²⊗X. Ist q_P die Anzahl der Y(P)-Terme, folgt q_P≥2s_P. Setze e_P=q_P−2s_P. Nun

    **Σ_P e_P=|Y|−2s=D−u+2(t_Y−s)≤D−u+14h_Y.**      (YS)

Außerdem ist der Y-Pfadtupelspann von Dimension |Y|−t_Y=v−u, d.h. die Ω-Terme haben nur u zusätzliche Pfadtupeldimensionen.

## 3. Ausgabegrad der Y-only-Kerne [H]

Für ein homogenes polynomiales w(s,t) vom Grad j mit Y-Träger und w(s,t)∈W(s,t) setze y(s,t)=diag(λ_t(s,t))w(s,t). Es hat Grad j+1, alle Koeffizienten liegen in L_Y. Umgekehrt entsteht jedes derartige y mit den passenden Nullwerten in seiner Y-Klasse durch Division: der jeweilige Koordinatenblock muss durch s, t bzw. s+t teilbar sein. Nennt man b_c den Rang der Projektion von L_Y auf Y_c und L=dim L_Y, so sind für j≥1 die drei Spezialauswertungen des homogenen Polynoms vom Grad j+1 unabhängig vorgebbar. Die Dimension der Y-only-Kernelpolynome ist genau

    (j+2)L − Σ_c b_c  (j≥1).

Bei j=0 ist der Kernel null. In der Tat: ein w mit p_i w,q_i w∈T für alle i führt durch die oben benutzten Diagonalgleichungen zunächst zu Σw p⊗x=Σw q⊗y=0. Die Gleichheit der gemischten Blöcke von q_i w und p_i w und die binäre Diagonale liefern außerdem Σ w p⊗y=Σw q⊗x=0; Produktunabhängigkeit macht w=0. Alternativ gilt auf Y, wo beide inneren Farben skalare Vielfache eines P sind, direkt die entsprechende Pfad- und Zielrechnung.

Die sukzessiven Dimensionszuwächse sind damit 0, 3L−Σ b_c, L,L,… . In der üblichen Terminologie hat dieser Teil **nur die bewegten Minimalindizes 1 und 2**, mit Anzahlen 3L−Σ b_c und Σ b_c−2L. Diese Aussage über Y-only ist nicht ohne weiteres auf W übertragbar. Selbst ohne Terminologie sind die Dimensionsformeln exakt.

## 4. Exakter Y-Normalform-Satz am bisherigen härtesten Profil [H]

Annahmen dieses Abschnitts: h_Y=0, ξ=0 (die drei D_c direkt), σ₃=0 (Y_c-Basis des Farbnullraums V^(c)). Dies ist gerade die alte mögliche Gleichheitsecke mit d_Ω=d, σ₁=2ε. Keine Annahme über feste Breite.

### 4.1 Punkt- und Farbdirektheit der Y-Pfade

T_Y=T_loc. Folglich sind die V_P (Pfadtupelspannen der Y(P)-Terme) direkt: eine Relation ihrer Tupel entspricht einem Y-Zielkoeffizienten, der punktweise ein Zielkoeffizient sein muss. dim V_P=q_P−s_P=s_P+e_P. Wegen σ₃=0 ist V^(c) vollständig durch Y_c erzeugt. Die pfadweisen Projektionskerne der V_P liegen in V^(c), und die Y(P)∩Y_c-Terme liefern dort unabhängige Vektoren nach W2. Aufsummieren über P ergibt beiderseits genau |Y_c|, daher Gleichheit in jedem Block. Die lokale Farbprojektion hat also Dimension

    r_{P,c}=s_P+e_P−q_{P,c}.

Ihre Summendimension ist s_P+2e_P. Da die globalen Farbräume direkt sind, und die Farbprojektionen der verschiedenen P ebenfalls direkt sind (Σ_P r_{P,c}=dim V_Y−|Y_c|), ist der Y-Pfadspann ganz punktfarbdirekt. Insbesondere sei X̃_P die Summe der lokalen rechten Farbräume, dann dim X̃_P=s_P+2e_P. X_P⊂X̃_P, denn ein Y-Zielwert ist eine Pfadkombination (W3, für jede Y-Stelle). Sämtliche rechten Zeilen der Y(P)-Terme liegen in X̃_P, da die beiden nichtnulligen linken Farben zwei unabhängige innere Auswertungen ihrer rechten Zeilen liefern.

### 4.2 Unabhängigkeit aller rechten 2×m-Faktoren im Punktblock

Der Spann B_P sämtlicher rechter Faktoren der Y(P)-Terme enthält F₂²⊗X_P, indem man die beiden inneren Komponenten des enthaltenen Zielblocks herausprojiziert. Hat B_P Dimension b_P, entstehen modulo F₂²⊗X_P aus den b_P−2s_P zusätzlichen Matrizen höchstens 2(b_P−2s_P) zusätzliche rechte Zeilenrichtungen. Diese müssen X̃_P/X_P (dim2e_P) erzeugen. Also b_P≥2s_P+e_P=q_P, und umgekehrt b_P≤q_P. Somit sind die rechten Faktoren des Punktblocks unabhängig.

### 4.3 Kanonische innere Paare / Dreier / Einzelreste

Im Zielblock X_P ist die Inklusion F₂²⊗X_P→F₂²⊗X̃_P durch die Familie der rechten B_t und durch die linken inneren Vektoren a_t mit den Zielkoeffizientenfunktionen c_t∈X_P^* gegeben. Die Matrix mit Zeilen a_t⊗c_t hat vollen Rang2s_P. Es gibt genau drei mögliche a (zwei unabhängige und ihre Summe). Schreibe U_a=span{c_t:a_t=a}. Für drei solche inneren Vektoren ist der Rang Σ dim U_a−dim∩ U_a (eine Relation der drei a entspricht genau drei gleichen Koeffizienten). Also Σ dim U_a−dim∩ U_a=2s_P. Mit K_a=U_a^⊥ in X_P folgt, dass Σ K_a direkt ist. Wähle entsprechend eine gemeinsame Zerlegung von X_P^*: ein gemeinsamer Sektor U_*=∩ U_a und drei Ausnahme-Sektoren, von denen U_a genau seinen eigenen auslässt.

Innerhalb jeder gleichen linken inneren Richtung a (und gleichen P) sind invertierbare Basiswechsel der rechten Faktoren und inverse Wechsel der Zielfaktoren zulässig: Produktspanne und tatsächlicher Brent-Tensor ändern sich nicht. Normalisiere die c_t so auf eine Basis von U_a und weitere Nullzeilen. Jetzt für eine duale Zielrichtung x:

- **Paar:** x gehört zu genau zwei a-Gruppen. Die zwei a sind unabhängig. Aus Σ a⊗B_t=I₂⊗x folgen die beiden rechten Faktoren allein aus den zwei dualen inneren Richtungen und x; keine rechte Zusatzrichtung.
- **Dreier:** x gehört zum gemeinsamen Sektor. Wähle a₁,a₂ unabhängig, a₃=a₁+a₂. Die Lösung der Zielgleichung besteht aus den beiden rechten Paarfaktoren ergänzt um einen gemeinsamen freien rechten Faktor Z, und dem dritten Faktor Z selbst. Die beiden Zeilen von Z liefern zwei zusätzliche rechte Richtungen.
- **Einzelrest:** ein Term mit c_t=0 trägt zur lokalen Zielmatrix nichts bei; sein rechter Faktor ist frei.

Zahl Dreier + Zahl Einzelreste ist e_P=q_P−2s_P. Alle 2e_P zusätzlichen rechten Zeilen dieser Dreier-Z und Einzelreste sind modulo X_P unabhängig: sie erzeugen X̃_P/X_P, das genau Dimension2e_P hat. Damit ist das eine exakte Normalform des **lokalen Punktblocks**. Die rechten Räume verschiedener P dürfen im X weiterhin überlappen; die Normalform behauptet hierzu keine globale Direktheit im rechten Raum.

**Zusatz.** Bei h_Y=0 ist L_Y=T_Y und die Projektionen auf Y_c haben Ränge b_c=Σ_P dim U_{a(c),P}. Deshalb Σ b_c=2t_Y+Anzahl Dreier. §3 liefert genau Index2-Zahl gleich Anzahl Dreier, Index1-Zahl t_Y−Anzahl Dreier. Dies macht einen der beiden bewegten Pencilindizes geometrisch sichtbar. Im äußeren Y-Pfadspan gibt es s_P+e_P Tupeldimensionen; die drei Farbräume haben zusammen s_P+2e_P. Die globale Restkopplung von V/V_Y hat Dimension u und alle drei Projektionen darauf sind Isomorphismen (weil der Kern der Farbe c bereits Y_c ist, also jede Vorstufe mit Farbe c in V_Y modulo V_Y null ist). Der Pfadtupeldefekt teilt sich somit exakt in

    θ = (D−u) + 2u.

Der lokale Anteil D−u stammt aus Dreiern und Einzelresten, der globale Anteil 2u aus der **gemeinsamen** Ω-Quotientenkoordinate. Deshalb ist die arithmetische Gleichheit θ=ε in diesem Profil geometrisch möglich als abstrakte Normalform; sie fällt nicht durch erneutes Zählen allein.

## 5. Drei direkte binäre Zielräume und der Residuenpreis [H]

Setze W_c=W(v_c), v_c=e₁,e₂,e₁+e₂, und E_c=Z⁻¹(W_c∩T)⊂E. Behauptung: **E₁+E₂+E₃ ist direkt.** Sei w₁+w₂+w₃=0, w_c∈W_c∩T. Dann p_i w₁,q_i w₂,(p_i+q_i)(w₁+w₂) sind Zielkoeffizienten; folglich auch q_i w₁+p_i w₂. Die erste Pfadgleichung dieser letzten Relation gibt bei äußerer Zeile i

    Σ w₁ p_i q_i x + Σ w₂ p_i² x =0.

Der zweite Summand verschwindet, weil w₂∈T und p_i²=p_i. Aus der Gleichheit der gemischten Blöcke von p_i w₁ folgt dann Σ w₁ p_i² y=Σ w₁ p_i q_i x=0. Das sind sämtliche Zeilen von N(w₁); daher w₁=0. Symmetrisch w₂=0, dann w₃=0. Die Injektivität N|T folgt aus Brent. Die Direktheit ist unabhängig von Straffheit.

Nun chart s=1, t=z, und schreibe A_i(N)=Π(p_i Z(N)), B_i(N)=Π(q_i Z(N)). Die noch fehlende Bedingung für den Graphen aus §1.1 ist der Kern der rationalen Abbildung

    d ↦ (Π((p_i+zq_i)w_d)
        +(1+1/z)(A_i+z B_i)(d₁)
        +z(A_i+z B_i)(d₂)
        +z/(1+z)(A_i+z B_i)(d₃))_i.

Ihr generischer Rang ist h_gen. Das Residuum bei z=0 ist (A_i(d₁))_i; der Koeffizient z² im führenden Term am Unendlichen ist (B_i(d₂))_i; das Residuum bei z=1 ist ((A_i+B_i)(d₃))_i. In allen drei Fällen kann der Rang beim Auswerten des durch den entsprechenden Polfaktor multiplizierten rationalen Operators nicht steigen. Die drei Projektionen V_path→D_c sind surjektiv. Daher

    **dim D_c−dim(D_c∩E_c) ≤ h_gen** für jede Farbe c. (RP)

Bei g=d=0 generisch gilt beispielsweise D_c⊂E_c. Beim 79er sind beide sogar gleich (Dimensionen 11,11,9). Die heterogenen Zielräume E_c sind unabhängig, wie gerade gezeigt. (RP) ist eine neue Möglichkeit, Pfad-/Zielkopplung außerhalb der Straffheit zu bepreisen, ohne einen Sonderfall von minimaler Breite. Für die Beispiele im Prüfer gilt die stärkere numerische Zeile mit h_F4; das ist kein Ersatz des generischen Eingangsrangs im Satz.

## 6. Inneres quadratisches Pencil: die harte Ecke zwingt lineare Kerne [H/Ü]

Nun das andere Pencil S(s,t) aus X auf äußeren Matrizen N. Seine drei binären Auswertungsbilder seien S₁,S₂,S₃ (unnormiert, also in ker C statt K′). Ihre Dimensionen sind dim D_c, ihre Summe hat Rang v. Eine formale Kandidatenrelation ist (a,b) mit a∈S₁, b∈S₂, a+b∈S₃. Die Dimension ist exakt θ. Für einen echten linearen bewegten Kern sN₀+tN₁ lauten die drei binären Auswertungslisten von N₀ bzw. N₁

    (0,b,a+b) und (a,0,a+b).

Jede solche Liste kann genau dann gleichzeitig durch eine äußere Matrix dargestellt werden, wenn sie im Bild der drei Pfadoperatoren zusammen liegt. Dieses Bild hat Kodimension ξ im Produkt der drei Bilder (Transponieren der gemeinsamen Pfadspanne). Die beiden Listen kosten also zusammen höchstens 2ξ Bedingungen. Modulo konstante gemeinsame Kerne gibt es damit mindestens **θ−2ξ lineare bewegte Kanäle**. Dies ist exakt bei ξ=0 (dann alle θ); höhere Kanäle werden nicht generell ausgeschlossen.

Wähle die beiden konjugierten inneren F₄-Farben φ=(1,ω), ψ=(1,ω²), ω²+ω+1=0. Die normierte Auswertung von N₀ ergibt für jede Kandidatenrelation f=(ωa+ω²b)/λ und w=(ω²a+ωb)/(ωλ), λ_t äußerer nichtnulliger Normierer zu φ. Beide liegen in K′. Auf Y gilt w=b₀f: bei q=0 gilt b=0 und b₀=1; bei p=0 gilt a=0 und b₀=ω; bei p=q gilt a=b und b₀=ω². Somit ist (f,w) in Fables Paarraum 𝔻 (Randtyp §2), dim 𝔻=D+u=ε (Ü). Die Abbildung aus den zwei unnormierten Kandidatenkoeffizienten a,b ist invertierbar über F₄.

Der erhaltene Unterraum von 𝔻 hat Kodimension höchstens ε−θ+2ξ=σ₃+2ξ. Schneide ihn mit dem u-dimensionalen Unterraum 0×U, U=K′∩F^Ω. Bei f=0 gilt a=ω b; alle drei a,b,a+b sind nichtnullige Skalierungsvielfache desselben b. Dieser liegt folglich im gemeinsamen unnormierten Schnitt I=S₁∩S₂∩S₃. Die w-Abbildung dort ist injektiv. Daraus

    **u−σ₃−2ξ ≤ dim I ≤ u.**                         (IP)

Die obere Schranke gilt, weil auf jeder Y-Stelle eine der drei binären Farben null ist, also I nur Ω-Träger hat und unnormiert in ker C liegt. Weitere Schranke 2 dim I≤θ, weil die Kandidaten (a,0),(0,b) für a,b∈I zwei direkte Räume im θ-dimensionalen Relationsraum sind. Insbesondere gilt im extremen Profil σ₃=ξ=0: I=λU, und die θ=ε linearen Kanäle füllen den gesamten alten Paarraum 𝔻. Die übrig bleibende Breitenfrage ist somit keine abstrakte hohe Pencilrelation, sondern die konkrete gemeinsame binäre Pfadbild-Sättigung zusammen mit dem Y-Normalform-Satz.

## 7. Gegenproben und Reproduktion [N]

`y_structure.py` berechnet Brent, Zielraum T, unnormierte F₄-Spannen S und C=Σ α_i K (die Normierung ist für die Ränge unerheblich), g,d,q,D,d_Ω, die exakten punktlokalen Anteile, E_c und Residuen. Die Unabhängigkeit der A⊗B-Produkte wird ausdrücklich geprüft. Beispiele:

| Darstellung | g,d,q,d_Ω | lokal fehlende Dimension in T_Y | ξ,σ₃ | Residuenränge |
|---|---|---:|---|---|
| 79er | 0,0,0,0 | 0 | 0,0 | 0,0,0 |
| 86er-Gadget (abhängig) | 6,1,0,1 | 0 | 12,8 | 4,4,5 |
| unabhängiger, nichtminimaler 121er | 34,25,0,23 | 2 | 34,49 | 10,34,24 |
| unabhängiger, nichtminimaler 46er | 16,6,0,6 | 0 | 16,22 | 8,8,6 |
| unabhängiger, nichtminimaler verdrillter 77er | 38,9,0,9 | 0 | 47,48 | 23,24,18 |
| 81er mit wiederholtem rechten Faktor auf einer Fano-Geraden, abhängig | 1,3,1,1 | 6 | 1,4 | 2,3,3 |

Der abhängige letzte 81er wurde aus einem echten 79er durch Ergänzen zweier identischer, wegkürzender Produkte mit linker Bitmaske45, rechter Bitmaske5242884 und Ausgabemaske160115380824439 konstruiert (siehe `q_example12.json`, alle Brent-Koeffizienten geprüft). Er ist eine konkrete Gegenprobe gegen q=0 **ohne unabhängige Produkte**. Für ihn ist der Gleichheitsschluss (YL) nicht anwendbar, und tatsächlich beträgt die direkt gemessene Kodimension von L_Y innerhalb T_Y 3 statt der unberechtigt eingesetzten 2. Der Test lässt daher die Unabhängigkeitsvoraussetzung nicht weg. Sein Ausgabepencil hat generische Dimension29, Y-only-Dimension28, also q=1; Grad1-Kerne haben Dimensionen25 bzw.23. Damit halten insbesondere weder „alle Ausgabeindizes sind 1“ noch „kein Ω-Anteil im linearen Ausgabepencil“ ohne weitere Hypothesen. `outdegree.py` rechnet die Grade0–4 exakt.

Der echte 79er hat in seiner Y-Normalform genau 31 lokale Zweierblöcke, keinen Dreier und keinen Einzelrest. Sein Ausgabepencil hat 31 Index-1-Kanäle. Der elementare lokale Dreier-Prüfstein `local_modes.py` (kein vollständiger Brent-Tensor der Form ⟨3,2,m⟩) zeigt explizit einen unabhängigen Y-Punktblock mit s_P=1, q_P=3, e_P=1 und ξ_P=σ₃,P=0: keine reine Zählung darf diesen Dreier ausschließen. `inner_degree.py` prüft die Grad1-Formeln des **inneren quadratischen** Pencils samt (IP), getrennt vom linearen Ausgabepencil.

**Zusätzliche Kontrolle des letzten Angriffs XI:** Der neu getestete feste Singer-Fehlermorphismus F_S von XI (noch nicht in dessen geliefertem Bericht beansprucht) versagt als universelle Injektionsmethode: `singer_universal.py` baut aus der universellen farbigen Fano-Flussfamilie (64D, 105 Pfaddimensionen, 42 unabhängige Rahmenklassen) einen Raum mit 3 x- und 7 z-Koeffizientenparametern. Pro Rahmen werden z_p−x(p), z_q−x(Sp), z_r getötet, S=[2,4,3] ist der Singer-Multiplikator. Die erste Klassenrechnung liefert eine zusätzliche Relation, äquivalent zu Σ z_P. Quotientiere nach ihr. Danach sind alle 252 erwarteten Rahmenklassen unabhängig; die reale Quotientenbreite ist 345, der Pfadspanngrad 587. Es gibt eine nichtnullige feste-S-Kernrichtung (Rang26 statt27 der entsprechenden Fehlerabbildung auf dem 9D-Koeffizientenraum). 47 andere Singer-Wahlen haben Rang27; dieser spezielle Test fällt also nur für die gewählte Karte. Aber sämtliche möglichen Dreier aus den gesättigten Punkträumen spannen nur 252 von 448 benötigten Klassen. Kein Brent-Verfahren, kein Gegenbeispiel zur stärkeren **Rang**-Vermutung Δ≥3λ₀. Die Abbildung auf den 10D-Parameterraum, der Klassenverschluss und der vollständige Sättigungstest werden exakt nachgerechnet. Dies erklärt, warum auch in XI einzelne feste Koordinatenkarten nicht die allgemeine Lösung liefern. Neue 3D-Perturbationsstichprobe (30.000 gerichtete Läufe, 2.738 notwendige Normalenträger bestanden, 1.208 volle Klassenunabhängigkeit): L₀ᶜ mindestens30, kein Gegenzeuge zur eigentlichen λ₀=3-Rangvermutung; rein heuristischer Pilot.

## 8. Was sich ergibt

1. Die bisher schwierigste Ecke des kontinuierlichen Profils hat jetzt eine vollständig elementare **Y-Punktnormalform** und ein exaktes u-dimensionales gemeinsames Ω-Restsystem. Man sollte dieses System statt weiterer punktweiser Hilfssätze direkt mit der normal-/farbmarkierten Ω-Flussgeometrie aus XI koppeln. Die dreierweisen Y-Zusatzrichtungen sind unabhängig pro Punkt und die regulären Paaranteile exakt Zieldimensionen; das ist für jeden p=2-Breite ein baulicher Vorteil.
2. Die inneren und äußeren bewegten Pencils sind verschiedene Objekte. (Graph), (YL), (RP) und (IP) machen ihr Verhältnis am extremen σ₃=ξ=0-Profil konkreter. Der Y-pointwise-Typ folgt schon aus d=d_Ω und braucht keine Straffheit. Die Normalform ist nicht voreilig auf gemischte Punktstützen oder auf abhängige Produkte auszudehnen.
3. Es ist nicht gelungen, aus den lokalen Dreier-/Einzelresten und der gemeinsamen Ω-Sättigung I=λU einen weiteren **unbedingten** LP-Preis zu gewinnen. Der integrierte sichere Nacht-LP mit den neuen allgemeinen Hilbert- und Flusszeilen hat weiterhin dieselbe Ecke; insbesondere darf man n=3k+g+d+e nicht als 3(k+g+d)+e einsetzen. Exakte Steigung weiter offen. Ein gezielter nächster Ansatz ist, die Ω-Klassen modulo der jetzt beschriebenen punktfarbdirekten Y-Pfade auf den u-Quotienten zu normieren, örtliche gemeinsame Zielrichtungen durch die Zweier-/Dreiernormalform zu trennen und die Fano-Fluss-Kompatibilität aus XI auf diesen Quotienten anzuwenden.

ZIP: Python-Standardbibliothek, POSIX run.sh, SHA256SUMS, Referenzausgabe ohne Zeiten, weitere exakt reproduzierbare Gegenproben. Kein Repo-Eingriff, keine Statussetzung, Gegenlese/Lean offen.
