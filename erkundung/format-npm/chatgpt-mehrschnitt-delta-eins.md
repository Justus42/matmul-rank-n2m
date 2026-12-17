Außerhalb der Stufen, ungeprüft, kein Status.

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| Alle **21 im Auftrag genannten Restprofile** von L1/L3 sind im Teilfall \(\Delta\ge1\) für \(m\ge12\) ausgeschlossen. | **hergeleitet:** Prosabeweis relativ zu S1 (5), (BLOCK) und der vorgegebenen Liste. | Unabhängige Gegenlesung der gemeinsamen Spezialisierung und des Blockpreises. |
| Für \(\Delta=1\) reichen bereits \(m\ge9\) in L1 und \(m\ge10\) in L3. | **hergeleitet:** Ein konstanter Zweierraum macht den einzigen Ausnahmeblock unsichtbar. | Gegenlesen, dass der Annullator über dem Grundkörper definiert ist. |
| Nur ein L1-Profil erlaubt \(\Delta=2\). Zwei Zweierblöcke erzwingen \(m\le7\); ein Dreierblock erzwingt \(m\le11\). | **hergeleitet:** Man quotientiert erst nach Wahl der Schnitte durch die Summe ihrer projizierten Dualräume. | Gegenlesen der beiden Dimensionsrechnungen; \(12\) ist eine hinreichende, keine als optimal bewiesene Schwelle. |

# Mehrschnitt mit beweglichen Dualräumen: L1 und L3

**hergeleitet.** Autor: OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Lesestand: `main` bei [fb04be214ba7461533fb62d3631aaf87c83361a1](https://github.com/Justus42/matmul-rank-n2m/tree/fb04be214ba7461533fb62d3631aaf87c83361a1). [Auftrag](https://github.com/Justus42/matmul-rank-n2m/blob/fb04be214ba7461533fb62d3631aaf87c83361a1/erkundung/format-npm/auftrag-chatgpt-mehrschnitt-delta-eins.md). Nur gelesen. Kein Lean, keine Repo-Änderung, keine neue Vollauflistung und kein Angriff auf kleine \(m\).

## 1. Eingang und Blocknotation

**übernommen (Quelle).** [S1, §§3 und 4.3 (5)](https://github.com/Justus42/matmul-rank-n2m/blob/fb04be214ba7461533fb62d3631aaf87c83361a1/erkundung/format-npm/chatgpt-stapleton-plus-eins.md) liefert \(G=\mathcal A D^\vee\), \(D^\vee=(\mathcal A\ker\widehat W)^\perp\), \(j=\dim G=m+w\) und \(S'_F=(\widehat W^*)^{-1}G\). Der generische Zeilenraum \(\mathscr R\) enthält \(S'_F\otimes T^*\); sein Rang beträgt \(2j+B_*\). Hier ist \(K\) beliebig, \(F=K(z_1,z_2)\), \(T=\ker p\) für die generische innere Zeile \(p=(1,z_1,z_2)\), \(X_K=K^n\), \(Y_K=K^m\) und \(V_K=K^3\) (innere Dimension). Die Indizes der Produkte sind \(i=1,\ldots,r\). Nur \(n=4\) (L1) und \(n=5\) (L3) werden ausgewertet.

**übernommen (Quelle).** [Antigravity §2.1.1, (BLOCK)](https://github.com/Justus42/matmul-rank-n2m/blob/fb04be214ba7461533fb62d3631aaf87c83361a1/erkundung/format-npm/antigravity-stapleton-potential.md) zerlegt \(G\) über die Koordinatenblöcke \(I_\nu\) seines Stabilisators in \(\bigoplus_\nu G_\nu\). Schreibe \(b_\nu=\dim G_\nu\), \(d_\nu=\dim(\mathcal A|_{I_\nu})\). Dann gelten \(\sum_\nu(d_\nu-1)\le\Delta\le\sigma_w\) und \(b_\nu\ge d_\nu\): Genauer ist \(b_\nu\ge d_\nu+\dim(\operatorname{pr}_{I_\nu}D^\vee)-1\), und die letzte Projektion ist nicht null, da sie \(G_\nu\) beim Multiplizieren erzeugt. Die Zerlegung von \(G\) verlangt bei \(\Delta>0\) **nicht**, dass auch \(D^\vee\) in Blockteile zerfällt.

**hergeleitet.** Nenne \(d_\nu=1\) gewöhnlich und \(d_\nu>1\) außergewöhnlich. Sei \(W_0:K^r\to X_K\otimes Y_K\) die unnormierte Ausgabeabbildung; dann \(\widehat W=W_0\operatorname{diag}(u_0)\) über \(F\), mit der invertierbaren Koordinatennormierung \(u_0\). Setze
\[
H_\nu=(W_0^*)^{-1}\bigl((\ker W_0)^\perp\cap K^{I_\nu}\bigr)\subset(X_K\otimes Y_K)^*,\qquad S'_\nu=(\widehat W^*)^{-1}G_\nu .
\]
Es gilt \(S'_\nu\subseteq H_\nu\otimes F\), weil die beiden Dualabbildungen nur durch einen invertierbaren Diagonalfaktor auseinanderliegen und damit dieselben Träger definieren. \(H_\nu\) ist über \(K\) definiert. Bei einem gewöhnlichen Block gilt sogar Gleichheit: Jeder über \(F\) auf \(I_\nu\) getragene Vektor aus \(\operatorname{im}\widehat W^*\) gehört zu \(D^\vee\), weil er dort unter jedem \(q_x\in\mathcal A\) nur skaliert wird und deshalb auch \(\mathcal A\ker\widehat W\) annulliert. Er liegt somit in \(G_\nu\). Sind alle Blöcke gewöhnlich, folgt \(G=D^\vee\), also \(\Delta=0\). Die Summe \(S_{\mathrm{ord}}\) der gewöhnlichen \(H_\nu\) ist konstant und hat Dimension \(j-\sum_{d_\nu>1}b_\nu\); die Summe ist direkt durch die disjunkten Träger unter \(W_0^*\).

**hergeleitet.** **Konstanter Annullator eines außergewöhnlichen Blocks.** Es gibt einen \(K\)-Raum \(E_\nu\subset X_K\) mit \(\dim E_\nu\ge n-d_\nu\), auf dessen Produkt mit \(Y_K\) alle Formen aus \(H_\nu\) verschwinden. Dafür setze
\[
E_\nu=\bigcap_{\phi\in H_\nu,\ y\in Y_K}\ker\bigl(x\mapsto \phi(x\otimes y)\bigr).
\]
Am generischen \(p\) besitzt die linke Auswertung auf \(I_\nu\) einen Kern \(N_\nu\subset X_F\) der Dimension \(n-d_\nu\); die Normierung ändert den Kern nicht. Für \(x\in N_\nu\) liefert die volle Brent-Identität am Paar \((p,v_0)\) mit \(pv_0=1\) für jede \(\phi\in H_\nu\otimes F\) den Wert \(\phi(x\otimes y)=0\): Auf \(I_\nu\) verschwinden die linken Produktfaktoren, außerhalb davon verschwinden \(\phi(O_i)\). Also \(N_\nu\subset E_\nu\otimes F\), denn der konstante Kern kann mit K-Basen von \(H_\nu,Y_K\) gebildet und anschließend skalarerweitert werden. Es ist **nicht** nötig, dass die generischen Nullrichtungen selbst konstant sind.

## 2. (MM): Schnittquotient erst nach Wahl der Schnitte

**übernommen (Quelle).** Im [L2-Bericht, §2 (MS4)](https://github.com/Justus42/matmul-rank-n2m/blob/fb04be214ba7461533fb62d3631aaf87c83361a1/erkundung/format-npm/chatgpt-l2-restprofile.md) und den Gegenlesen [Opus §8](https://github.com/Justus42/matmul-rank-n2m/blob/fb04be214ba7461533fb62d3631aaf87c83361a1/erkundung/format-npm/opus-gegenlesung-l4-ms4.md) sowie [Neon](https://github.com/Justus42/matmul-rank-n2m/blob/fb04be214ba7461533fb62d3631aaf87c83361a1/erkundung/format-npm/antigravity-gegenlesung-ms4.md) ist der Mehrschnitt mit einem konstanten Quotienten geprüft. Die dortige Spezialisierung eines **festen** Quotienten darf nicht einfach auf den beweglichen \(S'_F\) übertragen werden.

**hergeleitet.** Sei \(E\subset X_K\) konstant, \(c=\dim E\in\{1,2\}\). Schreibe \(A_i(p)=L_i(p)|_E\) für \(x\mapsto\alpha_i(xp)\) auf \(E\), \(B_i(v)(y)=\beta_i(vy^{\mathsf T})\). Wähle im gemeinsamen rationalen Erweiterungskörper \(L=K(s,t,z,z')\)
\[
v=(s,t,1)^{\mathsf T},\quad p_1=(1,z,-s-tz),\quad p_2=(1,z',-s-tz').
\]
Die \(p_j\) liegen in \(v^\perp\), sind unabhängig und jeder für sich ist generisch über \(K\): Die Abbildungen \(K(z_1,z_2)\to L\), \((z_1,z_2)\mapsto(z,-s-tz)\) bzw. \((z',-s-tz')\), sind injektiv (in beiden Fällen sind die zwei Bilder algebraisch unabhängig über \(K\)). Bei \(c=1\) benutzen wir nur \(p_1\). Dies ist keine Spezialisierung auf einen möglicherweise schlechten geschlossenen Punkt.

**hergeleitet.** Transportiere den generischen Dualraum und jeden seiner Blockteile über die jeweilige Einbettung nach \(L\); nenne das Ergebnis \(S'_j\). Setze im selben Raum \((E_L\otimes Y_L)^*\)
\[
D=\sum_{j=1}^c S'_j|_{E_L\otimes Y_L},\qquad Q=(E_L\otimes Y_L)^*/D.
\]
Dann gilt **(MM)**: \(\dim_L Q=cm-\dim_L D\le cB_*\). In jedem der \(c\) Schnitte wird nämlich die jeweils **eigene** Kopie \(S'_j\otimes(\ker p_j)^*\) durch Einschränkung auf \(E\) und anschließende Projektion modulo \(D\) getötet. Die Zeilenrauminklusion und das Restbudget gelten durch die injektive Einbettung unverändert. Auswertung bei \(v\in\ker p_j\) ergibt daher \(\dim_L\operatorname{span}_i[A_i(p_j)\otimes B_i(v)]\le B_*\), jeweils modulo demselben \(D\). Die rohe Produktmatrix hat denselben Zeilenraum wie die normierte (invertierbare Zeilenskalierung), wie bei (MS4).

**hergeleitet.** Wähle \(p_0\) mit \(p_0v=1\). Bei \(c=2\) besitzt jede Abbildung \(A_i:V_K^*\to E^*\) einen nichtnulligen konstanten Kernvektor \(\kappa_i\). Da \(s,t\) generisch sind, ist \(\kappa_i(v)\ne0\). Verschiebe \(p_0\) pro Produkt um \(-\kappa_i/\kappa_i(v)\) nach \(v^\perp\), ohne \(A_i(p_0)\) zu ändern. Die gemeinsame Basis \(p_1,p_2\) von \(v^\perp\) zeigt \([A_i(p_0)\otimes B_i(v)]\) als Summe aus den beiden Schnittspannen. Bei \(c=1\) genügt \(p_1\), da für jedes nichttriviale \(A_i\) die generische Auswertung \(A_i(p_1)\) nichtnull ist und denselben eindimensionalen Zielraum aufspannt. Brent bei \(p_0v=1\) erzeugt mit diesen Zeilen den ganzen Quotienten \(Q\), wie im L2-Bericht. Das beweist (MM). Der Quotient muss nur **für diese Schnitte gemeinsam** sein, nicht über \(K\) konstant.

**hergeleitet.** **Preis der Bewegung.** Für eine Menge \(J\) außergewöhnlicher Blöcke, deren \(H_\nu\) auf \(E\otimes Y_K\) annullieren, folgt
\[
\dim D\ \le\ j-\sum_{\nu\ {\rm außergewöhnlich}} b_\nu
              +c\sum_{\nu\ {\rm außergewöhnlich},\ \nu\notin J} b_\nu . \tag{M}
\]
Gewöhnliche Blöcke kosten nur einmal ihre Dimension, weil ihre Beiträge konstant sind. Die Blöcke in \(J\) kosten null, und jeder andere kostet höchstens \(b_\nu\) pro Schnitt, auch wenn seine Kopien verschieden sind. In der Hülle über \(K\) kann ein außergewöhnlicher Block viel größer als \(b_\nu\) sein. (M) benutzt für ihn den Spann von höchstens zwei **gewählten** Kopien und setzt keine kleine volle konstante Hülle voraus.

## 3. Anwendung auf alle aufgelisteten Profile

**hergeleitet.** **Nur ein Zweierblock** (\(d_I=2\)): Hier kann \(E\subset E_I\) zweidimensional gewählt werden, da \(n\ge4\). Dann liefern (MM) und (M) \(2m\le j-b_I+2B_*\), also \(m\le w+2B_*-b_I\le w+2B_*-2\). Dies deckt jedes Profil mit \(\Delta=1\) sowie den Fall ab, dass \(\Delta=2\) nur einen Zweierblock zulässt. Andere gewöhnliche Blöcke sind in \(j-b_I\) bereits enthalten.

**hergeleitet.** **Zwei Zweierblöcke** (\(\Delta=2\)): Beschrifte \(b_1\ge b_2\) und wähle \(E\) zweidimensional in \(E_1\), um den größeren Block zu töten. Für den kleineren werden beide Kopien bezahlt. Es folgt \(2m\le j-b_1-b_2+2b_2+2B_*\le j+2B_*\), also \(m\le w+2B_*\).

**hergeleitet.** **Ein Dreierblock** (\(\Delta=2\)): Wähle zunächst \(E\subset E_I\) eindimensional, möglich auch bei \(n=4\). Der Einschnitt liefert \(m\le j-b_I+B_*\) und damit \(b_I\le w+B_*\). Wähle danach irgendeinen konstanten Zweierraum und verrechne beide Kopien des Dreierblocks: \(2m\le j-b_I+2b_I+2B_*=j+b_I+2B_*\). Zusammen gilt \(m\le w+b_I+2B_*\le2w+3B_*\). Beide Rechnungen betreffen denselben generischen Block, also dieselbe Zahl \(b_I\); ihre Hilfsschnitte dürfen verschieden sein.

**hergeleitet.** Das Blockbudget lässt für \(1\le\Delta\le2\) keine weitere Verteilung zu. Die folgende Tabelle setzt nur die im Auftrag gegebenen Daten ein; ein Intervall für \(k\) bündelt mehrere ursprünglich aufgelistete Profile. Die Einträge sind notwendige **Obergrenzen an \(m\)**, keine Behauptungen über existierende Zerlegungen unterhalb davon.

| Lücke | Schlüssel \((u,\delta,q,h,w)\); \(k\) | \(\sigma_w,B_*\) | Anzahl | \(m\le\) bei \(\Delta=1\) | \(m\le\) bei \(\Delta=2\), falls zulässig |
|---|---|---:|---:|---:|---:|
| L1 | (0,1,1,8,0); 5 | 1,4 | 1 | 6 | – |
| L1 | (0,1,2,8,0); 5 | 1,5 | 1 | 8 | – |
| L1 | (0,1,2,8,1); 5 | 2,3 | 1 | 5 | 11 |
| L1 | (0,1,2,9,1); 5 | 1,3 | 1 | 5 | – |
| L1 | (0,2,2,9,1); 5–7 | 1,3 | 3 | 5 | – |
| L1 | (0,2,4,10,2); 5–7 | 1,3 | 3 | 6 | – |
| L1 | (0,2,6,11,3); 6–7 | 1,3 | 2 | 7 | – |
| L1 | (1,1,2,10,2); 5–6 | 1,2 | 2 | 4 | – |
| L1 | (1,1,4,11,3); 6 | 1,2 | 1 | 5 | – |
| L1 | (1,1,6,12,4); 6 | 1,2 | 1 | 6 | – |
| L3 | (0,1,3,16,1); 7 | 1,5 | 1 | 9 | – |
| L3 | (0,1,4,17,2); 7 | 1,4 | 1 | 8 | – |
| L3 | (0,2,2,16,1); 8–10 | 1,4 | 3 | 7 | – |

**hergeleitet.** Summe: 16 Profile in L1, 5 in L3. Das einzige Profil mit \(\sigma_w=2\) hat \(w=1,B_*=3\): Bei zwei Zweierblöcken ist \(m\le7\), beim Dreierblock \(m\le11\), bei nur einem Zweierblock \(m\le5\). Also fällt der gesamte angeforderte Teilfall einheitlich ab **\(m_0=12\)**. Für L3 alleine reicht \(m_0=10\). Die \(\Delta=0\)-Filter und die Profile mit \(\sigma_w=0\) habe ich nicht neu gerechnet. Zur Zusammensetzung mit ihnen müssen die schon vorliegenden Schwellen separat eingesetzt werden.

**offen.** Bitte zuerst (i) den gemeinsamen Erweiterungskörper und den Transport **jedes** \(S'_j\) mitsamt (5), (ii) den konstanten Annullator \(E_\nu\) und (iii) den getrennten Einschnitt zur Schranke \(b_I\le w+B_*\) prüfen. Die Methode setzt keine Konstanz der außergewöhnlichen Blöcke voraus. Für beliebig große \(\Delta\) liefert (M) zwar ein Budget, aber hier wird kein Ausschluss über \(\Delta\le2\) hinaus behauptet. Mit dem Ausschluss der aufgelisteten Profile endet der erste Durchgang.
