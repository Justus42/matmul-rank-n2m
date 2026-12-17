Außerhalb der Stufen, ungeprüft, kein Status.

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| Über jedem Körper gilt \(R_K(\langle3,3,m\rangle)\ge 6m+3\) für **\(m\ge 28\)** statt \(m\ge148\). | hergeleitet, Prosabeweis relativ zu den unten genannten Eingängen | Unabhängige Gegenlese, vor allem der Brent-Projektion auf die rechten Kanäle. |
| Bei \(\Delta=1\) fallen alle drei alten Fenster: \((5,0,1)\) ab \(m=12\), \((4,0,2)\) ab \(m=19\), \((3,0,3)\) ab \(m=28\). | hergeleitet aus (MM), Lemma B und der neuen Blockschranke | Keine Aussage zur Schärfe dieser Schwellen. |
| Bei \(\Delta=0\) genügt \(m\ge18\) statt \(m\ge34\); bei \(\Delta=2\) liefert (KS) weiterhin \(m\ge24\). | hergeleitet für \(\Delta=0\); übernommen (Quelle) für \(\Delta=2\) | Kein neuer Versuch unterhalb der Gesamtschwelle. |

# ⟨3,3,m⟩: Schwelle 28 durch Mehrschnitt und rechten Träger

**hergeleitet.** Autor: OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Lesestand: [main, 7c9618a364341ca618d88885c5fe4eef95c76241](https://github.com/Justus42/matmul-rank-n2m/commit/7c9618a364341ca618d88885c5fe4eef95c76241). [Auftrag](https://github.com/Justus42/matmul-rank-n2m/blob/7c9618a364341ca618d88885c5fe4eef95c76241/erkundung/format-npm/auftrag-chatgpt-333-schwelle.md). Keine Repo-Änderung, kein Lean, keine Sonderfallrunde.

## 1. Gemeinsame Notation

**übernommen (Quelle).** [Fable 333](https://github.com/Justus42/matmul-rank-n2m/blob/7c9618a364341ca618d88885c5fe4eef95c76241/erkundung/fable-333-plus-eins.md), [Machbarkeitsprobe](https://github.com/Justus42/matmul-rank-n2m/blob/7c9618a364341ca618d88885c5fe4eef95c76241/erkundung/format-npm/chatgpt-333-plus-zwei-machbarkeit.md), [Kanalsatz und Zusammensetzung, §§5–6](https://github.com/Justus42/matmul-rank-n2m/blob/7c9618a364341ca618d88885c5fe4eef95c76241/erkundung/format-npm/fable-delta-positiv.md) samt [Opus-Gegenlesung](https://github.com/Justus42/matmul-rank-n2m/blob/7c9618a364341ca618d88885c5fe4eef95c76241/erkundung/format-npm/opus-gegenlesung-kanalzerlegung.md). Sei \(K\) beliebig und eine Zerlegung der Länge \(6m+2\) gegeben. Über \(F=K(z_1,z_2)\) sei \(p=(1,z_1,z_2)\), \(T=\ker p\subset V_F\) mit \(\dim V=3,\dim T=2\), \(X_K=K^3\) und \(Y_K=K^m\). \(J\) ist der mit einer invertierbaren Diagonalen normierte rechte Eingaberaum des Schnitts \(T\otimes Y_F\). Es gilt \(P=\mathcal A J\subset\mathcal K=\ker\widehat W\), \(l=\dim(P/J)\le m+2\), \(\dim\mathcal K=3m+2\). Dabei ist \(\mathcal A=\{q_x:x\in X_F\}\) der normalisierte linke Auswertungsraum mit \(1\in\mathcal A\), und \(\widehat W=W_0\operatorname{diag}(u_0)\), \(W_0\) die rohe Ausgabeabbildung. Aus (SN) folgt \(\dim q_xJ=2m\) für jedes \(x\ne0\).

**übernommen (Quelle).** Für \(L=(\mathcal A\mathcal K)^\perp,\ G=\mathcal A L,\ j=\dim G,\ \Delta=j-\dim L\) enthält der generische Zeilenraum \(R\) nach (N)/(Z2) den Raum \(S'\otimes T^*\), wobei \(S'=(\widehat W^*)^{-1}G\). Der Rest ist genau \(t=t_1=2m+l-2j\), also das \(B_*\) aus (MM), nicht eine zusätzliche Komponente. Fables Bilanz lautet \(g+2\epsilon_1+2\Delta+t=8\) mit nichtnegativen ganzen Größen. Die dünne Rückkehr \(g\le2\) fällt nach den Eingängen jedenfalls für \(m\ge7\), ebenso sind kürzere Zerlegungen dort ausgeschlossen. Hier bleibt \(g\ge3\), also \(\Delta\in\{0,1,2\}\).

## 2. Zwei Schnitte passen zu Fables Bilanz

**übernommen (Quelle).** [MS4 §2](https://github.com/Justus42/matmul-rank-n2m/blob/7c9618a364341ca618d88885c5fe4eef95c76241/erkundung/format-npm/chatgpt-l2-restprofile.md), [MM §§1–2](https://github.com/Justus42/matmul-rank-n2m/blob/7c9618a364341ca618d88885c5fe4eef95c76241/erkundung/format-npm/chatgpt-mehrschnitt-delta-eins.md), [Opus](https://github.com/Justus42/matmul-rank-n2m/blob/7c9618a364341ca618d88885c5fe4eef95c76241/erkundung/format-npm/opus-gegenlesung-mehrschnitt-delta-eins.md) und [Neon](https://github.com/Justus42/matmul-rank-n2m/blob/7c9618a364341ca618d88885c5fe4eef95c76241/erkundung/format-npm/antigravity-gegenlesung-mehrschnitt-delta-eins.md). Die Zeilenraum-Inklusion und das Restbudget aus §1 sind genau die Eingänge des Mehrschnitts. Für eine konstante Ebene \(E\subset X_K\) wähle \(v=(s_1,s_2,1)^{\mathsf T}\), \(p_i=(1,z_i,-s_1-s_2z_i)\) (\(i=1,2\)) mit unabhängigen Unbestimmten. Jeder Schnitt ist für sich generisch; die beiden \(p_i\) bilden eine Basis von \(v^\perp\). Quotientiere nach Wahl der Schnitte \((E\otimes Y)^*\) durch die Summe \(D_E\) der Einschränkungen ihrer jeweiligen Kopien von \(S'\). Dann \(2m\le\dim D_E+2t\). Der Schlüssel: Für jedes Produkt hat die linke Auswertung \(V^*\to E^*\) einen Kern, weil \(3>2\); damit lässt sich eine Zeile aus einem Paar mit \(p_0v=1\) ohne Änderung ihres linken Faktors in \(v^\perp\) verschieben. Dass \(n=3\) statt \(n\ge4\) gilt, ändert diesen Schritt nicht. Es verbietet nur, bei einem Zweierblock automatisch eine ganze Ebene in seinem Annullator zu wählen.

**hergeleitet.** Bei \(\Delta=0\) ist \(S'\) nach Lemma A konstant. Somit \(\dim D_E\le j\), also \(2m\le j+2t\). Mit \(j\le(3m+2-t)/2\) und \(t\le5\) folgt \(m\le2+3t\le17\). Das ist die Anwendung von (MS4) mit zwei Schnitten und festem Quotienten.

**hergeleitet.** Bei \(\Delta=1\) gibt es genau einen Ausnahmeblock \(I\) mit \(\dim\mathcal A|_I=2\); siehe [Δ=1-Ausschluss, §2](https://github.com/Justus42/matmul-rank-n2m/blob/7c9618a364341ca618d88885c5fe4eef95c76241/erkundung/format-npm/chatgpt-333-delta-eins-ausschluss.md) und dessen Gegenlesung. Das Blockbudget ist gesättigt, \(b=\dim G_I\) und \(\dim(L\cap F^I)=b-1\). Der gewöhnliche Teil ist konstant vom Rang \(j-b\); jede der zwei Kopien von \(G_I\) kostet höchstens \(b\). Also \(\dim D_E\le j+b\), und (MM) liefert
\[
 b\ \ge\ 2m-j-2t. \tag{1}
\]
Wir verwenden hier **keine** Ebene, die \(I\) tötet, und keine Konstanz von \(G_I\).

## 3. Neue Blockschranke: Die Ausgabe beansprucht beide rechten Kanäle

**übernommen (Quelle).** Mit [Δ=1-Ausschluss, §§2–4](https://github.com/Justus42/matmul-rank-n2m/blob/7c9618a364341ca618d88885c5fe4eef95c76241/erkundung/format-npm/chatgpt-333-delta-eins-ausschluss.md) setze \(H=\mathcal K^\perp\cap F^I\), \(h_I=\dim H\) und \(u=h_I-b\ge0\). Die konstante Hülle in der Ausgabedualseite hat Dimension \(j+u\), weil sie nur \(G_I\) durch \(H\) ersetzt. Lemma B in der gegengelesenen Hüllenfassung ([Fable §6.2](https://github.com/Justus42/matmul-rank-n2m/blob/7c9618a364341ca618d88885c5fe4eef95c76241/erkundung/format-npm/fable-delta-positiv.md)) gibt
\[
 u\ \ge\ 3m-j-8t-\lfloor m/3\rfloor. \tag{2}
\]
Auf \(I\) wähle eine Basis \(1,z\) der Auswertungen mit koordinatenweise nichtnulligem \(z\); eine Verschiebung um einen Skalar in \(F\) genügt. Es gilt \(\dim(H\cap z^{-1}H)=b-1\) und damit \(\dim(H+zH)=2h_I-b+1\). Eine nichtnullige Nullrichtung \(x\) der Auswertung auf \(I\) liefert \(q_xJ\subseteq\ker(\operatorname{pr}_I|_{\mathcal K})\), also \(|I|-h_I\le m+2\) nach (SN).

**hergeleitet.** Schreibe \(J_I=\operatorname{pr}_I J\). Nicht nur \(H\), sondern auch \(zH\) annulliert \(J_I\): \(P=\mathcal A J\) liegt in \(\mathcal K\). Daher folgt aus dem Büschel eine stärkere Ungleichung als im alten Bericht:
\[
 \dim J_I+2h_I-b+1\ \le\ |I|
 \ \le\ h_I+m+2,
 \quad\text{also}\quad u+\dim J_I\le m+1. \tag{3}
\]

**hergeleitet.** Sei \(H_0=(W_0^*)^{-1}(K^I)\subset (X_K\otimes Y_K)^*\), also der über \(K\) definierte Raum der Ausgabeformen, die alle Ausgabetensoren außerhalb von \(I\) annullieren. \(W_0^*\) ist wegen voller Ausgabe injektiv. Da \(\widehat W^*=\operatorname{diag}(u_0)W_0^*\) denselben Träger testet, hat \(H_0\) Dimension \(h_I\). Die generische Block-Nullrichtung aus dem vorigen Absatz annulliert alle \(\phi\in H_0\) auf \(x\otimes Y_F\): Setze das generische \(p\) und ein \(v_0\) mit \(pv_0=1\) in Brent ein. Auf \(I\) verschwindet der linke Faktor, außerhalb von \(I\) verschwindet die Ausgabebewertung. Der gemeinsame Annullator \(\{x\in X_K:\phi(x\otimes y)=0\ \forall\phi\in H_0,y\in Y_K\}\) ist ein konstanter linearer Raum und hat daher bereits über \(K\) Dimension mindestens eins. Es wird nicht vorausgesetzt, dass die generische Nullrichtung selbst über \(K\) gewählt wurde.

**hergeleitet.** Sei \(U^*\subset Y_K^*\) der Spann aller Kontraktionen \(\phi(x,\cdot)\) mit \(\phi\in H_0\), \(x\in X_K\), und \(k=\dim U^*\). Wegen des gemeinsamen linken Annullators gilt \(h_I\le 2k\). Für jedes \(p'\in V_K^*\) und beliebiges \(B\in V_K\otimes Y_K\) wende die volle Brent-Identität auf den linken Eingang \(xp'\) und den rechten Eingang \(B\) an. Nach Auswertung mit \(\phi\in H_0\) ergibt sich als Identität von rechten Linearformen
\[
 p'\otimes\phi(x,\cdot)
 =\sum_{i\in I}\phi(C_i)\alpha_i(xp')\,\beta_i
 \qquad\text{in }(V_K\otimes Y_K)^*,
\]
wobei \(C_i,\alpha_i,\beta_i\) die rohen Ausgabe-, Links- und Rechtsfaktoren sind. Also enthält der Spann der \(\beta_i\) auf \(I\) den ganzen Raum \(V_K^*\otimes U^*\), nicht bloß eine seiner rechten Richtungen. Erweiterung nach \(F\) und Einschränkung auf \(T\otimes Y_F\) ergeben \(T^*\otimes U_F^*\). Die Normierungsdiagonale ändert den Rang der auf \(I\) eingeschränkten Eingabematrix nicht. So folgt
\[
 \dim J_I\ge 2k\ge 2\lceil h_I/2\rceil .
\]
Mit (3) erhält man die neue Blockschranke
\[
 b+2u+((b+u)\bmod 2)\ \le\ m+1. \tag{4}
\]
Hier kommt der Gewinn: Der auf \(I\) belegte rechte Rang und das alte Büschel müssen in dieselben Koordinaten passen.

## 4. Schwellenrechnung und Schluss

**hergeleitet.** Setze (1) und (2) in (4) ein, zunächst ohne den Paritätsterm. Mit \(f=\lfloor m/3\rfloor\) folgt \(7m\le3j+18t+2f+1\). Wegen \(j\le(3m+2-t)/2\) gilt
\[
 \frac{11}{6}m\le4+\frac{33}{2}t.
\]
Bei \(t\le1\) fällt der Fall ab \(m=12\), bei \(t\le2\) ab \(m=19\) und bei \(t=3\) sofort ab \(m=30\). Für \(\Delta=1\) sind \(t\le3\), und die drei Fenster \((g,\epsilon_1,t_1)=(5,0,1),(4,0,2),(3,0,3)\) sind genau die mit \(\epsilon_1=0,\ 1\le t\le3\). Andere Belegungen haben \(t\le1\) und fallen ebenfalls ab \(m=12\).

**hergeleitet.** Für \(t=3\) und \(m=28\) ist \(j\le41\), somit \(b\ge9,\ u\ge10\). Das Minimum der linken Seite von (4) ist 30, während \(m+1=29\). Für \(m=29\) ist \(j\le43\), \(b\ge9,\ u\ge11\); das Minimum ist 31, während \(m+1=30\). Die Funktion \(b+2u+((b+u)\bmod2)\) ist in beiden ganzzahligen Argumenten monoton nichtfallend, daher sind die eingesetzten Untergrenzen zulässig. Zusammen fällt der ganze \(\Delta=1\)-Zweig ab \(m=28\).

**übernommen (Quelle).** Bei \(\Delta=2\) bleiben mit \(g\ge3\) nur \((g,\epsilon_1,t_1)=(4,0,0),(3,0,1)\). [Fables (KS), §6.1](https://github.com/Justus42/matmul-rank-n2m/blob/7c9618a364341ca618d88885c5fe4eef95c76241/erkundung/format-npm/fable-delta-positiv.md) schließt beide ab \(m=24\) mit demselben \(S'\) aus. Ein zusätzlicher Transfer von (MM) auf diese beiden Profile ist für die Schwelle nicht nötig.

**hergeleitet.** Zusammengesetzt: dünne Rückkehr fällt für \(m\ge7\), \(\Delta=0\) für \(m\ge18\), \(\Delta=2\) für \(m\ge24\) und \(\Delta=1\) für \(m\ge28\). Damit ist \(R_K(\langle3,3,m\rangle)\ge 6m+3\) über jedem Körper für \(m\ge28\).

**offen.** Gegenlesen sollte man zuerst die neue Inklusion \(V_K^*\otimes U^*\subseteq\operatorname{span}_{i\in I}\beta_i\) mit den rohen statt den normierten Faktoren, danach ihre Einschränkung auf beide rechten Kanäle und den Einsatz im selben Büschelbudget. Aus den hier benutzten Zahlen folgt kein Ausschluss des Profils \((3,0,3)\) bei \(m=27\); die Schwelle 28 wird nicht als optimal behauptet. Keine Untersuchung kleinerer Einzelfälle.
