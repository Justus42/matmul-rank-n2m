> **OpenRouter-Antwort**
>
> - Modell: openai/gpt-6.2-astra
> - Betreiber: OpenAI (laut OpenRouter)
> - Datum: 05.12.2026, 14:58
> - Batch: Auftrag openrouter:batch-1796467194-7jzEJBIueWoFCYlaPw6s, abgegeben 05.12.2026, 11:39, fertig 05.12.2026, 14:55
> - Eingelesene Dateien: speichert OpenRouter nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 55.548 · Ausgabe 11.284 (davon Denken 8.627) · gesamt 66.832
> - Kosten laut OpenRouter: 0,45 US-$
> - Datenregel: Batch: laut OpenRouter kein Training (Konto-Regel und Betreiber aus provider.only); kein ZDR, 30 Tage gespeichert, USA
> - Denkstufe: xhigh
> - finish_reason: stop

---

Außerhalb der Stufen, ungeprüft, kein Status.

**hergeleitet (Prosa)** — **Fall B lässt sich durch eine Hasse-Ableitung der Ordnung zwei ausschließen.** Der Ersatz für `moving_second_brent_range` hat einen anderen Zielraum: Auf dem Kern des ersten Brent-Fehlers liegt der zweite in \(S\cap U\), nicht notwendig nach diesem Argument in \(\operatorname{im}(\mathrm{brentU})\cap U\). Das genügt: Bei \(d=0\) ist \(S\cap U=0\). Aus dem Verschwinden beider Fehler folgt dann charakteristikfrei die Profilschranke **\(d=0\Rightarrow s=0\)**. Sie widerspricht Fall B, aber nicht Fall A. Die neue Herleitung ist nicht in Lean geprüft.

**übernommen (Quelle)** — **Wo die \(2\) eingeht.** Schreibe \(u=\mathrm{brentU}\), \(w=\mathrm{brentQ}\) und \(U=\mathrm{Usp}\); insbesondere ist \(u=0\) nicht dasselbe wie \(U=0\). In `SlopeBrentMoving.lean`, `total_first`, entstehen beim Differenzieren von `unscaledFirst` zwei gleiche Beiträge \(-\sum_i B_i p(\xi_i)\). `differentiated_second` erhält daraus für \(j\in\ker u\) eine weitere Syzygie \(j'\) mit \(2w(j)=-u(j')\). **Die Division** erfolgt in `mem_of_two_smul_mem` durch `E.smul_mem (2 : F)⁻¹ hw`, aufgerufen in der ersten Komponente von `moving_second_brent_range`. In Charakteristik zwei bleibt von dieser Gleichung nur \(u(j')=0\), ohne Information über \(w(j)\). Die zweite Komponente, `second_mem_U`, bleibt dagegen gültig: \(w(j)\in U\).

**übernommen (Quelle)** — In `SlopeFiberK52.lean`, `zero_brentU_brentQ`, wird nicht nochmals dividiert; dort wird `moving_second_brent_range hm hs hTwo` bei \(u=0\) umgeschrieben. `zero_d_quadratic_bound` hat daneben einen **zweiten, unabhängigen** Aufruf mit `hTwo`, nämlich `quadratic_dimension_budget M hs hTwo`. In `SlopeQuadraticBound.lean` ist dessen genaue Verwendungsstelle `have hKer := quadratic_kernel_bound M hs hTwo`; Rang-Nullität davor ist charakteristikfrei. Der Körper des aufgerufenen `quadratic_kernel_bound` ist nicht mitgeliefert. In `SmallRanksNine.lean` dient die Kernungleichung zur Profilreduktion; den letzten Widerspruch für **beide** Profile liefert K52. Die nackte Kernungleichung selbst liest sich für A als \(0\le1\) und für B als \(5\le12\); eine Abschwächung davon kann keines der beiden Profile ausschließen.

**übernommen (Quelle)** — `SlopeGrowthTwo.lean` ist im mitgelieferten Stand bereits weiter als der Bauplan. In `degree_two_independent` verliert der Gradient bei \(2=0\) die drei Diagonalkoeffizienten, nicht die drei gemischten. Der Zweig `by_cases hTwo : (2 : F) = 0` gewinnt die Diagonalen mit `square_columns_independent` zurück: Für \(f=(h,a_1h,a_2h)\) gibt es einen invertierbaren Dreierminor \(P\); sein eintragsweise quadrierter Minor hat Determinante \((\det P)^2\ne0\). Nach Multiplikation der verbliebenen Relation mit \(h\) ist genau dieser Minor anwendbar. Das benötigt keine Quadratwurzeln in \(F=k(z)\). `large_s_defect` hat deshalb keine `hTwo`-Hypothese.

**hergeleitet (Prosa)** — **Die Ersatzidentität.** Arbeite im bewegten Rahmen über \(F=k(z)\). Seien \(A_i,B_i\in k^r\) die ursprünglichen Alpha-Spalten und \(q,p:k^m\to k^r\) die ursprünglichen Beta-Abbildungen, jeweils nach \(F\) erweitert. Bilde die Polynommatrix \(L(X)\), die auf Tripel \(\eta=(\eta_0,\eta_1,\eta_2)\) wirkt durch
\[
 L(X)\eta=\sum_{i=0}^2 (A_i+XB_i)\,(q-Xp)\eta_i .
\]
Produkte im Ziel sind koordinatenweise. Sei \(C=\operatorname{diag}(A_0+zB_0)\), invertierbar nach `hm.a0_ne_zero`. Dann ist \(C^{-1}L(z)\eta=\sum_i a_i(q-zp)\eta_i\), also \(\operatorname{im}(C^{-1}L(z))=S\), weil \(q-zp\) Bild \(J\) hat. Schreibe
\[
 L(z+T)=L(z)+T L_{[1]}+T^2 L_{[2]} .
\]
Für \(j\in J^3_0\) wähle Koordinaten \(\xi\) mit \(j_i=(q-zp)\xi_i\). Die Syzygiebedingung und die beiden Normalisierungen `first_normalized`, `second_normalized` geben
\[
 L(z)\xi=0,\qquad L_{[1]}\xi=-C u(j),\qquad L_{[2]}\xi=-C w(j).
\]
Insbesondere steht in der letzten Gleichung **kein** Faktor zwei: Der Koeffizient von \(T^2\) ist die Abbildung \(\eta\mapsto-\sum_i B_i p\eta_i\).

**hergeleitet (Prosa)** — Entscheidend ist, auch die **rationalen Syzygiekoordinaten** mitzubewegen. Die Substitution \(z\mapsto z+T\) definiert einen \(k\)-Algebrenhomomorphismus \(F\to F[T]/(T^3)\), da jeder von null verschiedene Nenner einen invertierbaren konstanten Term in \(F\) hat. Schreibe \(\xi(z+T)=\xi+T\xi^{[1]}+T^2\xi^{[2]}\bmod T^3\). Aus der Identität \(L(z)\xi(z)=0\) folgen durch Koeffizientenvergleich
\[
 L(z)\xi^{[1]}+L_{[1]}\xi=0,\qquad
 L(z)\xi^{[2]}+L_{[1]}\xi^{[1]}+L_{[2]}\xi=0.
\]
Ist \(j\in\ker u\), so gibt die erste Gleichung \(L(z)\xi^{[1]}=0\). Also stellt \(\xi^{[1]}\) eine Syzygie \(j'\) dar. Setzt man die Normalisierungen in die zweite Gleichung ein, erhält man
\[
 \boxed{\quad w(j)=C^{-1}L(z)\xi^{[2]}-u(j').\quad}
\]
Der erste Summand liegt in \(S\) nach der Bildbeschreibung, der zweite nach `moving_brent_range`. Mit `second_mem_U` ergibt das charakteristikfrei
\[
                         w(\ker u)\ \subseteq\ S\cap U .
\]
Der Versuch, durch bloßen Austausch der Ableitung die **ursprüngliche** Bildinklusion herzuleiten, scheitert an \(C^{-1}L(z)\xi^{[2]}\): Für diesen Term hat man Zugehörigkeit zu \(S\), nicht zum Bild von \(u\).

**hergeleitet (Prosa)** — **Spezialisierung auf \(d=0\).** Unter Skalierung und Faserinklusion gibt `zero_d_brentU` bereits \(u=0\). Für \(x\in U\) gilt \(x\in K'\), und \(b_0x\) ist auf \(\Omega\) getragen. Wegen `zero_d_omega_le_Kpp` folgt \(b_0x\in K''\), also \(x\in L_0\). Andererseits gibt `finrank_S_inf_L0` bei \(d=0\) die Gleichheit \(S\cap L_0=0\). Das ist genau der Schnitt-Schritt im mitgelieferten `usp_le_g`. Somit
\[
                     w(J^3_0)=w(\ker u)\subseteq S\cap U=0 .
\]
In Fall A war \(w=0\) schon aus \(U=0\) erhältlich. Der Gewinn liegt in Fall B: **Auch eine nichtverschwindende Fehlergerade \(U\) kann keinen Wert von \(w\) aufnehmen**, weil dieser Wert zugleich in \(S\) liegen müsste.

**hergeleitet (Prosa)** — **Vom Verschwinden der Fehler zu \(s=0\), ohne quadratisches Dimensionsbudget.** Setze \(a=a_1\), \(c=c_1\) und \(\rho(h)=\pi_N(h)+b_0h\) für \(h\in H\). Nach `zero_brent_directional` verschwinden für die Richtung \((1,0)\) beide gerichteten Fehler. Aus `directional_d2` folgt daher \(c\,\rho(h)=0\) für jedes \(h\in H\). Sei nun \(h\in V_0\); dann liegen \(h\) und \(ah\) in \(H\). Für dieses \(h\) ist `piAlong` gleich \(\pi_N(ah)\), sodass der erste gerichtete Fehler genau die Gleichung \(\pi_N(ah)-a\pi_N(h)+ch=0\) liefert. Folglich
\[
 \rho(ah)=a\rho(h)-ch,\qquad
 0=c\rho(ah)=a\,c\rho(h)-c^2h=-c^2h .
\]
Koordinatenweise über einem Körper folgt \(ch=0\). Jetzt greift `c_comb_injective` mit den beiden \(H\)-Eingaben \((h,0)\): Aus \(c_1h+c_2\,0=0\) folgt \(h=0\). Damit ist \(V_0=0\) und \(s=0\). Hier wird weder eine \(2\) gekürzt noch eine Aussage über den Kern der quadratischen Auswertung benötigt.

**hergeleitet (Prosa)** — **Profilrechnung.** In B fordert das Profil bei \(d=0\) die Dimension \(s=1\); der Ersatz gibt \(s=0\). Das schließt B aus, ohne die acht Relationen in \(K_2(H)\) anzutasten. Ein endliches Gleichungssystem nach (b) ist für diesen Ast daher nicht nötig. In A fordert das Profil bei \(d=0\) bereits \(s=0\); hier entsteht kein Widerspruch. Der quadratische Auswertungsraum hat dort Quelle der Dimension \(6\cdot3=18\) und Bild in einem \(17\)-dimensionalen \(S\). Schon ein einziger nicht erfasster Kerndimensionsbeitrag verbraucht also den gesamten Abstand: \(18\le17+1\).

**offen** — Für A fehlt weiterhin ein Argument, das diesen einen Kernplatz ausschließt. Der Frobenius-Minor aus `SlopeGrowthTwo` behandelt sechs Monome auf **einem festen** \(h\ne0\). Bei der Auswertung auf \(H^6\) können schon in einer reinen Diagonalrelation \(h_{00}+a_1^2 h_{11}+a_2^2 h_{22}=0\) drei verschiedene \(H\)-Eingaben auftreten. Weder der Minor für ein gemeinsames \(h\) noch die Polarisation, die alle drei Quadratterme verliert, liefert dafür Injektivität. Die Hasse-Rechnung oben ersetzt den zweiten Brent-Bildschluss, nicht `quadratic_kernel_bound`; für Fall A ergibt sich aus ihr keine untere Schranke \(18\le\dim S\).
