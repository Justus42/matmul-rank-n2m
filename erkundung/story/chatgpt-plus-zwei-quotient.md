Außerhalb der Stufen, ungeprüft, kein Status.

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| **(KD) und (K-DG) brauchen in ihrem Beweis keine Segre-Inzidenz.** Die bisherigen Schranken folgen exakt aus zwei linearen Schnitten; die Schwellenrechnung (R9) bleibt unverändert. | hergeleitet, relativ zu S1 (5), (SN) und (BLOCK); bei \(\Delta=0\) genügt die elementare Blockzerlegung | Gegenlesung der beiden Schnitte. Unabhängige Geometrie-Eingänge einzelner Anwendungen bleiben zu prüfen. |
| Für \(\Delta=0\) ersetzt der neue Weg **alle nichttrivialen Anwendungen von (DG) und S1 (7)**. Für bewegliches \(R\) gibt er einen expliziten Teilbereich. | hergeleitet | Kein allgemeiner Ersatz von (DG) vor Kontrolle von \(\Delta\). |
| Das zusätzlich aufgetauchte Profil von \(\langle5,3,5\rangle\) fällt ohne (7): verschärftes (RT) gibt \(\psi\le2\), (RI) verlangt \(B_*\ge10\) statt \(4\). Beim L1-Profil bleibt Neons vorhandener linearer Kanalbeweis der kurze Weg. | hergeleitet / gerechnet; L1 übernommen | Opus’ endliche Abzählprobe und deren übrige Eingänge separat absichern. |
| Ungekürztes Brent gibt eine allgemeine Außenterm-Ungleichung, aber bei rein gewöhnlichen Blöcken reproduziert die nackte Zählung nur \(l\le m+e\). Mit (RT)/(RI) gibt es eine einheitliche asymptotische Schranke ohne Vollblock. | hergeleitet | Vollblöcke bzw. der nicht erfasste \(\kappa=d\)-Rand brauchen zusätzliche Struktur. |

# „Plus zwei“: zwei lineare Schnitte statt der Kneser–Segre-Inzidenz

**übernommen (Quelle).** Lesestand: [main bei 132ce02020da2c94cddf85c14214a6641bf874b2](https://github.com/Justus42/matmul-rank-n2m/commit/132ce02020da2c94cddf85c14214a6641bf874b2). Eingänge: [Auftrag](https://github.com/Justus42/matmul-rank-n2m/blob/132ce02020da2c94cddf85c14214a6641bf874b2/erkundung/story/auftrag-chatgpt-plus-zwei-quotient.md), [Gesamtdarstellung §§1–4](https://github.com/Justus42/matmul-rank-n2m/blob/132ce02020da2c94cddf85c14214a6641bf874b2/erkundung/story/opus-gesamtdarstellung-plus-zwei.md), [S1 §§3–5, 7](https://github.com/Justus42/matmul-rank-n2m/blob/132ce02020da2c94cddf85c14214a6641bf874b2/erkundung/format-npm/chatgpt-stapleton-plus-eins.md), [S2 §§1–4](https://github.com/Justus42/matmul-rank-n2m/blob/132ce02020da2c94cddf85c14214a6641bf874b2/erkundung/format-npm/chatgpt-stapleton-plus-zwei.md), [Neon, (KD)/(K-DG) §§2.1.1–2.1.3](https://github.com/Justus42/matmul-rank-n2m/blob/132ce02020da2c94cddf85c14214a6641bf874b2/erkundung/format-npm/antigravity-stapleton-potential.md), [Fable, (RT)/(RI) §5](https://github.com/Justus42/matmul-rank-n2m/blob/132ce02020da2c94cddf85c14214a6641bf874b2/erkundung/format-npm/fable-critical-pairs.md), [verschärftes (RT) für L5/L6](https://github.com/Justus42/matmul-rank-n2m/blob/132ce02020da2c94cddf85c14214a6641bf874b2/erkundung/format-npm/chatgpt-rt-verschaerfung-l5-l6.md), [M3c](https://github.com/Justus42/matmul-rank-n2m/blob/132ce02020da2c94cddf85c14214a6641bf874b2/erkundung/moonshots/chatgpt-m3c-kopplung.md), [M3d](https://github.com/Justus42/matmul-rank-n2m/blob/132ce02020da2c94cddf85c14214a6641bf874b2/erkundung/moonshots/chatgpt-m3d-restfaelle.md), [M3e](https://github.com/Justus42/matmul-rank-n2m/blob/132ce02020da2c94cddf85c14214a6641bf874b2/erkundung/moonshots/chatgpt-m3e-delta-null.md), [Neons Bündelgegenlesung, Punkt 1](https://github.com/Justus42/matmul-rank-n2m/blob/132ce02020da2c94cddf85c14214a6641bf874b2/erkundung/format-npm/antigravity-gegenlesung-buendel-1218.md).

**hergeleitet.** Autor: OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Kein Lean, keine erneute Profilsuche, keine Repo-Änderung. „Linear“ bezeichnet hier die neue Rangargumentation; für positive Dualspalte wird (BLOCK) wie bisher vorausgesetzt.

## 1. Ersatz für den geometrischen Schritt in R8

**übernommen (Quelle).** Notation S1 und Neon: \(a=p-1\), \(d=n-1\), \(r=(n+p)m+e\), \(F=K(z_1,\ldots,z_a)\), \(U=Y^a\), \(B=B(U)\), \(P=\mathcal A B\), \(l=\dim(P/B)\), \(j=m+w=\dim R\), \(B_*=am+l-aj=l-aw\). Die Zeilen von \(M:(x,\eta)\mapsto q_x B_\eta\) enthalten \(R^{\oplus a}\) mit Kodimension \(B_*\) (S1 (5)); (SN) garantiert \(q_xB_\eta\ne0\) für \(x,\eta\ne0\). Für die disjunkten Blöcke von \(G=\mathcal A D^\vee\) seien \(d_\nu=\dim\mathcal A|_{I_\nu}\), \(j_\nu=\dim R_\nu\ge1\), \(\sum j_\nu=j\), \(\sum(d_\nu-1)\le\Delta\). Die Formen aus \(R_\nu\) verschwinden auf \(N_\nu\otimes Y\), wo \(N_\nu=\ker(x\mapsto q_x|_{I_\nu})\) die Kodimension \(d_\nu\) hat. Letzteres ist der Spur-eins-Schritt aus ungekürztem Brent, Neon §2.1.1 Schritt 3.

**hergeleitet.** Für eine Auswahl \(\mathcal C\) der Blöcke setze \(C=\sum_{\mathcal C}d_\nu\le d\), \(S=\sum_{\mathcal C}j_\nu>w\). Wähle **einen** Nichtnullvektor \(x\in\bigcap_{\mathcal C}N_\nu\). Auf \(x\otimes Y\) bleiben höchstens \(j-S\) Gleichungen aus \(R\). Ihr gemeinsamer Kern \(Y_x\) hat Dimension mindestens \(m-j+S=S-w\). Auf \(x\otimes Y_x^a\) verschwinden alle Zeilen aus \(R^{\oplus a}\), also ist der Rang von \(M\) dort höchstens \(B_*\). Nach (SN) ist \(M(x,-)\) injektiv; darum
\[
           B_*\ge a(S-w),\qquad l\ge a S. \tag{Q1}
\]
Das ist eine einzelne Auswertung im Zeilenquotienten. Es wird kein Bündel über allen \(x\) gebraucht.

**hergeleitet.** Für den anderen Zweig, \(\sum_\nu d_\nu=C\le d\), wähle **alle** Blöcke. Der gemeinsame Kern \(N\) hat Dimension \(h_N\ge d+1-C\). Jetzt ist der ganze Raum \(N\otimes U\) ein fester Nullraum von \(R^{\oplus a}\). Der Rang von \(M|_{N\otimes U}\) ist höchstens \(B_*\) und mindestens \(am+h_N-1\). Für diese Untergrenze verwende folgenden elementaren Hadamard-Schritt: Für zwei Koordinatenräume der Dimensionen \(s,t\ge1\), deren nichtnullige Faktoren niemals Produkt null haben, ist der Produktspann mindestens \(s+t-1\) dimensional. Vertausche nötigenfalls die Faktoren, damit \(s\le t\). Für einen festen nichtnulligen Vektor im ersten Raum hat sein Produktbild Dimension \(t\). Wähle \(s-1\) Koordinaten, auf die dieses Bild surjektiv projiziert. Im ersten Raum gibt es einen nichtnulligen Vektor, der auf diesen Koordinaten verschwindet. Sein Produktbild hat wiederum Dimension \(t\) und ist dort null; der Schnitt der beiden Bilder hat daher Dimension höchstens \(t-(s-1)\). Hier sind die Räume \(q_N\) und \(B\), mit der Nichtnull-Eigenschaft aus (SN). Die Rechnung ergibt
\[
           B_*\ge am+d-C,\qquad l\ge aj+d-C. \tag{Q2}
\]
Keines der beiden Argumente braucht einen algebraischen Abschluss.

**hergeleitet.** Zusammensetzung für \(j>0,\ 0\le\Delta\le d-1,\ w<d-\Delta\). Sind alle Blöcke in \(C\le d\) unterzubringen, gilt \(C\le \#\{\nu\}+\Delta\le j+\Delta\), also aus (Q2) \(l\ge d-\Delta+(a-1)j\). Andernfalls wähle in aufsteigender Ordnung der \(d_\nu\) die längste Anfangsliste mit Kostensumme \(\le d\). Für ihre Länge \(t\) gilt \(d+1\le t+1+\Delta\), weil der nächste Block das Budget sprengt und alle Blocküberschüsse zusammen höchstens \(\Delta\) betragen. Also \(S\ge t\ge d-\Delta>w\). (Q1) gibt \(l\ge a(d-\Delta)\). Somit folgt exakt
\[
       l\ge \min\{a(d-\Delta),\ d-\Delta+(a-1)j\}.
\]
Die Ersetzung von \(\Delta\) durch \(\sigma_w\) bleibt dieselbe. Für \(\Delta=0\) liefert die simultane Diagonalzerlegung aus Neon §2.1.1 das Blockbudget ohne Kneser. Für \(\Delta>0\) bleibt (BLOCK) ein Eingang.

**hergeleitet.** Der alte Schritt 4 lieferte für **jede** Auswahl \(l\ge aS+d-C\). (Q1) behauptet für beliebige Teilmengen nicht den Summanden \(d-C\), denn der rechte Kern \(Y_x\) darf mit \(x\) wechseln. In der Zweigauswahl von (K-DG) wird der Summand aber ausschließlich dann in voller Stärke benötigt, wenn alle Blöcke verschwinden. Dann gibt es in (Q2) den festen rechten Raum \(Y\). Deshalb bleibt **die ganze Aussage von (K-DG)** erhalten, obwohl nicht die ganze alte Zwischenformel ersetzt wird.

## 2. Abhängigkeiten R2, R3, R8, R9 und Schwellenrand

**gerechnet.** Schreibe \(g_v=d+(a-v)(w+v)\) für die (DG)-Schranke mit zulässigem \(v\). Bei \(v\ge a\) ist \(g_v\le d\le l\) ohnehin klar. Sonst liefert \(v(w+v)\le d\) sowohl \(w<d\) als auch \(g_v\le ad\). Außerdem
\[
 d+(a-1)j-g_v=(a-1)(m-v)+(v-1)(w+v)\ \ge0 .
\]
Bei \(\Delta=0\) sind beide Zweige des elementaren (KD) mindestens \(g_v\): **jede (DG)-Abschätzung in diesem Zweig fällt ohne determinantiellen Ort an**, einschließlich S1 (7) für \(v=1\). Ist \(j=0\), ist S1 (7) direkt die Hadamard-Schranke auf ganz \(X\otimes U\); auch (DG) ist dann trivial oder folgt daraus (\(w=-m\), zulässig nur \(v=m\)).

**hergeleitet.** Bei positivem \(\Delta\) gibt derselbe Vergleich einen expliziten Anwendungscheck: \(w<d-\Delta\) und beide Zweige von (K-DG) mindestens \(g_v\) genügen. Für S1 (7) insbesondere reicht bei \(m\ge n,\ j>0\) zusätzlich \(a\Delta\le(a-1)(d-1-w)\). Ohne einen solchen Eingang liefert eine einzelne Auswertung nur \(B_*\ge a\dim\ker T(x)\), nicht die Existenz eines \(x\) mit vorgeschriebenem Rangabfall und nicht den Dimensionszuschlag für eine Familie solcher \(x\). Das ist die fehlende Information in R2/R3, wenn (DG) zur *ersten* Profilreduktion vor jeder ausreichenden Kontrolle von \(\Delta\) eingesetzt wird (insbesondere S2 §4). Auch der (G+)-Anteil von (K-P+) ist nicht automatisch gestrichen. Der (W)-Schritt in S2 §2.3 dagegen war bereits elementar aus Sternbudget und (10).

**hergeleitet.** In R8 ersetzt §1 den geometrischen Beweis von (KD)/(K-DG); die Ableitung der (K-DG-Kette) und die Schwellenarithmetik in R9 können die **identische** Ungleichung weiterbenutzen. Das ersetzt keine separaten (DG)/(G+)-Aufrufe in den Anwendungen, etwa wenn im ungeraden KD-Streifen erst die Fälle mit Schlupf ausgeschlossen werden. Ebenso bleibt die vorgelagerte Reduktion der Restprofile in L5/L6 (R17) gesondert zu prüfen.

**hergeleitet.** Für das **bereits reduzierte** Schwellenprofil von L5/L6 (\(\rho=l=d,\ \delta\ge a\), R19) lässt sich selbst dessen unmittelbarer (G+)-Eingang entfernen: (CH*) gibt bei \(u=q=0\) die Schranke \(\delta+\sigma_w\le d\), also \(\Delta\le\sigma_w<d\). (CH) gibt \((a-1)B_*\ge ad-\rho=(a-1)d\), also \(w\le0\). Die vorhandene verschärfte (RT)-Schranke ergibt dann \(a\psi\le j\), weil kein Vollblock vorkommt. Damit ist \(a(m-\psi)\ge am-j=(a-1)m-w\ge d+1\). (RI) fordert \(d-aw\ge am-j+d\), also \(j\le0\), obwohl \(j\ge m-d+\delta>0\) aus dem Sternbudget. Das betrifft nur den Schluss **nach** R17, nicht den Beweis der Reduktion.

## 3. Allgemeine Außenterm-Ungleichung aus ungekürztem Brent

**hergeleitet.** Für eine feste innere Zeile \(P_0\ne0\) schreibe \(Z_i(P_0)=L_i(P_0)\otimes\beta_i\), mit Umordnung in \(E\otimes V^*\), \(E=(X\otimes Y)^*\). Sei \(W\subset E\) ein gewählter fester Ausgabedualraum, \(Q=E/W\). Die projizierten Termzeilen enthalten im Spann \(Q\otimes KP_0\), denn Brent gibt für jede Ausgabeform \(\phi\) die Identität \([\phi]\otimes P_0=\sum_i\phi(O_i)[Z_i(P_0)]\). Schreibe \(\tau\) für die Dimension des weiteren Bildes dieses Spanns in \(Q\otimes(V^*/KP_0)\). Für disjunkte Termblöcke \(I_\nu\) mit unprojiziertem Zeilenspann \(\mathscr U_\nu\) und bekannten \(\kappa_\nu\le\dim(\mathscr U_\nu\cap(W\otimes V^*))\) folgt
\[
 \#\{\text{Terme außerhalb der Blöcke}\}
       +\sum_\nu (|I_\nu|-\kappa_\nu)
        \ \ge\ nm-\dim W+\tau. \tag{A}
\]
Ein komplett getöteter Block kostet links null (direkt seine Bilddimension einsetzen). Die Ungleichung folgt durch Rang–Nullität und kann auch dann angewandt werden, wenn die Blockbilder sich schneiden. Für den generischen S1-Schnitt gilt zusätzlich \(\tau\ge a(j-\dim(R\cap W_F))\) aus (5).

**hergeleitet.** Für einen gewöhnlichen Block mit \(b_\nu\)-dimensionalem Ausgabedual \(D_\nu\) und gemeinsamer roher Linkslinie \(\ell_\nu\) kann man bei \(D_\nu\subset W\) genau den M3d-Typ von Zertifikat benutzen: \(D_\nu=\ell_\nu\otimes U_\nu^*\) und Block-Brent mit beliebigen inneren Zeilen gibt \(V^*\otimes U_\nu^*\) im rechten Zeilenspann. Bei generischem \(P_0\) sind die nichtnulligen linken Skalare invertierbar, also \(\kappa_\nu\ge p b_\nu\). Wenn \(\Delta=0\) und \(W=R=\bigoplus D_\nu\), ist \(\tau=B_*\) exakt, da auf der Spurnullseite genau \(R^{\oplus a}\) abgezogen wird. (A) gibt dann \(r-pj\ge nm-j+B_*\), also nur \(l\le m+e\). Die Tatsache, dass man einen Quotienten bilden kann, erzeugt hier keine zusätzliche Reserve. M3d gewinnt gerade durch das **zusätzliche** Töten des ganzen Ausnahmeblocks mit einem festen Ausgabeanteil, nicht durch Abziehen der gewöhnlichen Formen allein.

**hergeleitet.** Ein einheitlicher, hinreichender asymptotischer Test ohne Vollblock folgt aus demselben Brent-Trägerprinzip plus (RT)/(RI). Setze \(e=d\),
\[
 \rho_0=d+\left\lfloor\frac{d(a+1)}{a(d-1)-1}\right\rfloor,\quad
 L_0=d\rho_0,\quad \kappa_0=\lfloor\rho_0/a\rfloor.
\]
S2 (12+) folgt schon aus (2),(6), ohne (DG): seine Koeffizienten von \(\delta,q\) sind nichtnegativ für \(a\ge2,d\ge3\), also \(\rho\le\rho_0\). Da die \(d\) Rückkehrbilder \(P/B\) aufspannen, \(l\le d\rho\le L_0\). S1 (4) und das Sternbudget geben \(w\ge-d\), also \(B_*\le L_0+ad\). Ist \(\Delta<d\) und \(\kappa_0\le d-1\), gibt es keinen Vollblock und höchstens \(d-1\) Ausnahmeblöcke. Der gemeinsame gewöhnliche Träger hat nach Fable §5.3 höchstens \(\kappa_0\) Dimensionen; jeder Ausnahmeblock für sich nach (RT) ebenso. Also \(\psi\le d\kappa_0\), und (RI) schließt die Länge spätestens für
\[
        m\ge\max\{n,\,d\kappa_0+\lfloor L_0/a\rfloor+d+1\}
\]
aus, denn bereits \(a(m-\psi)>L_0+ad\). \(\kappa_0\le d-1\) gilt außer bei \((d,a)=(3,2)\): Für \(d\ge4,a\ge2\) oder \(d=3,a\ge3\) gilt \(d(a+1)/(a(d-1)-1)<d(a-1)\), direkt nach Multiplikation mit dem positiven Nenner. Der Test ist nicht optimal und **nicht** der allgemeine Satz für jedes \(\Delta\): (RT) kann einen Vollblock mit \(d_\nu=n\) nicht mit einem gemeinsamen Nichtnull-\(x\) töten, und (A) allein liefert dafür keinen Ersatz. Umorientierung aus B-044 bleibt davon unberührt.

## 4. Die zwei Profile aus Opus’ Probe

**übernommen (Quelle).** L1, \((u,\delta,q,l,k,h,w)=(3,0,0,6,6,12,3)\), hat \(B_*=0,\ \sigma_w=0,\ \kappa=d=3\). Neons Gegenlesung, Punkt 1, benutzt (KZ) 5: die zwei Kanäle haben jeweils \(k^i=3,\ s^i=m-3\) und \(\dim B^i=m\). S1 §5.2 auf \(D^i\) verlangt \(m\ge s^i+2d-1=m+2\) für \(m\ge5\). Das ist schon ein Ausschluss ohne (7)/(DG), keine neue Konsequenz der reinen Außentermzählung (A). Die Hilfsrechnung für \(\Delta=0\) in §3 erklärt, warum bloßes Abziehen der gewöhnlichen Blöcke das Profil nicht trifft.

**gerechnet.** L3 bei \(m=5\), \((0,2,0,4,10,14,0)\), hat \(a=2,\ d=\rho=4,\ am=10,\ j=5,\ B_*=4,\ \Delta\le\sigma_w=0-14+16=2\). Somit hat jeder Block \(d_\nu\le3\); es gibt höchstens zwei Ausnahmeblöcke. Das verschärfte (RT) aus dem L5/L6-Bericht ist hier **ohne dessen Profilreduktion** anwendbar: Für einen Block mit linkem Rang \(c=d_\nu\le d\) kann man auf \(B\) genau \(\min\{d-c,am-\operatorname{rk}\operatorname{pr}_{I_\nu}B\}\) unabhängige Koordinatennullen ergänzen. Links bleibt der Rang höchstens \(d\), also liefert (RT) \(\rho\ge\min\{am,\operatorname{rk}\operatorname{pr}_{I_\nu}B+d-c\}\). Weil \(am>\rho=d\), folgt \(a k_\nu\le \operatorname{rk}\operatorname{pr}_{I_\nu}B\le c\). Daher kann ein gewöhnlicher Block keinen nichtnulligen rechten Träger haben, und jeder Ausnahmeblock trägt höchstens eine Dimension. Folglich \(\psi\le2\) (auch leerer Blockfall erfasst). (RI) fordert \(4=B_*\ge2(5-2)+\min(4,6)=10\): Widerspruch. Das ersetzt genau den früheren Einsatz von S1 (7) an diesem Restprofil.

**offen.** Damit sind beide in Opus §4.3 ausdrücklich genannten Nachzügler ohne Segre erledigt, der eine mit dem vorhandenen Kanalargument, der andere mit einer Brent-Trägerzählung. Es wurde weder der Lauf \(m\le45\) wiederholt noch eine vollständige Geometriefreiheit seiner Eingänge behauptet. Insbesondere macht dieser Bericht aus der Abzählprobe keinen neuen, für alle \(m\) geprüften Satz über L1–L3. Nächster Prüfpunkt für die Gesamtfassung ist die genaue Liste der Aufrufe von (DG)/(G+) **mit noch unkontrolliertem \(\Delta\)**; der Kneser–Segre-Schritt selbst kann nach Gegenlesung entfallen.
