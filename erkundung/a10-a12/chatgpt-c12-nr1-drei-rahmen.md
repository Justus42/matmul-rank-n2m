Außerhalb der Stufen, ungeprüft, kein Status.

# C₁₂ Nr. 1 über F₂: drei aktive Rahmen derselben Nullfarbe

OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Ein Ansatz: den gültigen q-Moment um den skalaren Moment desselben H-Kanals ergänzen. Repo nur gelesen.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Die q-Spalte und der skalare H-Wert eines Produkts erfüllen eine gemeinsame Momentenrelation. | hergeleitet | Es wird keine p-Relation vorausgesetzt oder gefolgert. |
| Alle 216 Listen mit drei aktiven Rahmen haben mit dem zusätzlichen skalaren Eintrag Rang drei, ohne ihn nur Rang zwei. | nachgerechnet | Exakte Minoren in \(\mathbf F_2[z]\), keine Spezialisierung; Listen zählen Treffer/Gerade, nicht verschiedene geometrische Geraden. |
| Der angefragte Teilfall fällt: gleiche Nullfarbe, drei aktive Rahmen, \(L_0\ne L\). | hergeleitet und nachgerechnet | Zwei Einzelatome, auf Grad eins reduziert. Kein weiterer C₁₂-Rest bearbeitet. |

## 1. Eingänge und Skalierung

**Übernommen.** \((k_H,L,u,d_\Omega,q_\Omega)=(12,23,0,1,1)\), \(J=HP_1\) und \(Z_4=\langle (a\times b)_i h : i=0,1,2,\ h\in H\rangle\subset Z\). Der Moment \(F\ne0\) auf Ω erfüllt \(a_iF\perp Z\) sowie \(\lambda^{-1}F\perp Z_4\). Sein Träger enthält mindestens vier verschiedene geordnete Rahmen auf einer einzigen binären Geraden \(L_0\). Quellen: [Astra §§2, 6](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/a10-a12/codex-astra-e11-c12-f2.md), [Helium, Präzisierung vor §2 und §5.2](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/a10-a12/antigravity-c12-reste.md), [Nr. 1, §1](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/a10-a12/chatgpt-c12-l0-reste.md). Ausschließlich die Eingänge aus §1 des letzten Berichts werden benutzt, nicht dessen zurückgezogene p-Relation.

**Übernommen.** [Atomreste §1](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/a10-a12/chatgpt-c12-atomreste.md) und [Helium A1a–A1e](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/a10-a12/antigravity-gegenlesung-c12-lift-atome.md): Gleiche Nullfarbe senkt bei zwei Einzelatomen auf einen primitiven Grad-eins-Stift. Im binären Fünferraum der rechten Abbildungen wird der generische Hyperraum \(H\) durch die Labellinie \(\langle x+zy\rangle\) annulliert. Der Prüfer `zwei.cpp` liefert für jeden projizierten Treffer den Matrixraum \(\langle160,1\rangle\), also \(\dim\ker M=3\). Die Bilder \(\bar x,\bar y\) in \(\Lambda/\ker M\) sind dort unabhängig, wie im angehängten Lauf zusätzlich für jede verwendete Dreierliste geprüft. Auf \(L_0\ne L=\langle2,4\rangle\) projizieren inaktive Produkte zu null; pro kompatiblem aktivem Rahmen ist das projizierte rohe rechte Paar eindeutig. Die lokalen Labelräume \(G_\sigma\) der sechs Rahmen sind direkt und liegen in \(\ker M\). Inaktive Produkte und Differenzen zweier verschiedener aktiver Rohhebungen desselben projizierten Paars liefern darin jeweils ein Nichtnullelement. Diese Direktheit und die Reduktion auf Grad eins benutzen nicht die beanstandete gemeinsame q/p-Relation.

**Hergeleitet.** Schreibe \(K=\mathbf F_2(z)\) für den Rahmenkörper. Auf dem Momententräger verwende rohe binäre Linksrahmen \((\alpha_t,\beta_t)\) und rohe Rechtszeilen \((Q_{0,t},Q_{1,t})\). Bis auf gemeinsame Basiswechsel gilt
\[
 a_t=\lambda_t^{-1}A_t(z),\quad A_t(z)=\alpha_t+z\beta_t,\qquad
 q_t=\lambda_t^{-1}Q_t(z),\quad Q_t(z)=Q_{0,t}+zQ_{1,t}.
\]
Dies ist die Normierung der **q-Auswertung**, nicht die Zeilenskalierung einer p-Relation. Für \(t\in\operatorname{supp}F\) gilt \((a_t\times b_t)=\lambda_t^{-2}\kappa N\), mit der gemeinsamen rohen Normalen \(N\ne0\) von \(L_0\) und \(\kappa\ne0\) unabhängig von \(t\). Definiere \(w_t=F_t/\lambda_t^3\). Diese Gewichte sind auf dem Träger sämtlich von null verschieden. Paarung des ersten Moments mit einer nichtnulligen Normalkoordinate und mit \(h\) gibt
\[
 \sum_t w_t A_t(z)h_t=0\qquad (h\in H).
\]
Da die Koordinaten \(a_i h\) ganz \(J\) spannen und \(J\) die Auswertung **aller** rechten Koordinaten an \(q_t\) ist, folgt äquivalent \(\sum_t w_t Q_t(z)=0\). Paarung des **zweiten** Moments \(\lambda^{-1}F\) mit derselben Normalkoordinate und \(h\) gibt
\[
 \sum_t w_t h_t=0\qquad (h\in H).
\]
Damit gilt **dasselbe** Gewicht \(w_t\) in beiden Gleichungen. Der zusätzliche Faktor \(1/\lambda_t\) stammt einmal aus \(a_i=A_i/\lambda_t\), einmal unmittelbar aus \(\lambda^{-1}F\). Insbesondere ist keine gemeinsame Skalierung mit einer p-Auswertung zu zeigen. Vergleiche [Helium A1d](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/a10-a12/antigravity-gegenlesung-c12-lift-atome.md), der die gemeinsame \((1,X)\)-Form bereits benennt.

## 2. Die zusätzliche Zeile ist im selben projizierten Rahmen sichtbar

**Hergeleitet.** Verwende die rohe Grad-eins-Darstellung von [gemeinsamer Lift §§1–2](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/a10-a12/chatgpt-c12-gemeinsamer-lift.md), die für die Ω-Produkte in [Atomreste §1](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/a10-a12/chatgpt-c12-atomreste.md) mit zwei Einzelatomen benutzt wird:
\[
 Q_{0,t}=\alpha_t\otimes\eta_t+d_t\otimes x,\qquad
 Q_{1,t}=\beta_t\otimes\eta_t+d_t\otimes y .
\]
Hier ist die Kopplung mit **demselben** \(\eta_t,d_t\) eine Identität der rohen rechten Faktoren, keine Aussage über Momentengewichte. Wähle den auf \(\ker M\) verschwindenden \(K\)-linearen Skalar \(\ell_z\) auf \(\Lambda_K\) mit \(\ell_z(x)=z,\ \ell_z(y)=1\). Er ist wohldefiniert durch die Unabhängigkeit von \(\bar x,\bar y\) und annulliert \(x+zy\). Deswegen ist \(\ell_z\) selbst ein Element des generischen Hyperraums der Abbildungen \(H\): \(\Lambda\) ist der Dualraum der fünf verwendeten binären Abbildungen; Auswertung des Label-Faktors mit \(\ell_z\) ist die zugehörige Abbildung \(T_{\ell_z}\!:\ W_K\to V_K\). Für dieses Element \(h\) der H-Kanäle gilt
\[
 T_{\ell_z}(Q_t(z))=A_t(z)\ell_z(\eta_t),\qquad
 T_{\ell_z}(q_t)=a_t h_t .
\]
Daraus folgt \(h_t=\ell_z(\eta_t)\), da \(A_t(z)\ne0\). Für inaktive Produkte auf \(L_0\ne L\) ist \(\bar\eta_t=0\), also ist dieser Eintrag null wie die projizierte q-Spalte.

**Hergeleitet.** Für einen aktiven Rahmen \(\sigma\) ist \(\bar\eta\) durch \((\bar Q_0,\bar Q_1)\) eindeutig bestimmt. Zwei Darstellungen hätten \(\alpha\otimes\Delta\bar\eta=\Delta d\otimes\bar x\), \(\beta\otimes\Delta\bar\eta=\Delta d\otimes\bar y\); bei \(\Delta d\ne0\) müsste es parallel zu den beiden unabhängigen Rahmenrichtungen liegen, unmöglich. Daher ist der **erweiterte Rahmenvektor**
\[
 \widetilde v_\sigma(z)=
 \bigl(\bar Q_{0,\sigma}+z\bar Q_{1,\sigma},\ \ell_z(\bar\eta_\sigma)\bigr)
\]
unabhängig von der Wahl der rohen Hebung. Die beiden Gleichungen aus §1 liefern \(\sum_\sigma u_\sigma\widetilde v_\sigma(z)=0\), mit \(u_\sigma=\sum_{t\ \mathrm{aktiv\ auf}\ \sigma}w_t\) über die Stellen des Momententrägers. Inaktive Stellen tragen in beiden Komponenten null bei.

## 3. Exakter Test und Schluss

**Nachgerechnet.** Der ZIP-Prüfer übernimmt die Kandidaten- und Orbitaufzählung von [`zwei.cpp`](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/a10-a12/chatgpt-c12-atomreste/zwei.cpp) unverändert und ergänzt je Dreierliste den Rangtest. Er rekonstruiert \(\bar\eta\) durch Durchlauf der vier Labels und sieben möglichen \(d\), prüft Eindeutigkeit und hängt \(0,z,1,1+z\) an. Die Arithmetik ist \(\mathbf F_2[z]\) mit Bitpolynomen und XOR; alle Minoren haben Grad höchstens drei. Ergebnisse:

| Größe | Zahl |
|---|---:|
| Raumvertreter nach den Punktfiltern | 65 |
| Reguläre Koeffizientenpaare | 951 |
| Getestete Ankerkombinationen | 608 364 |
| Kompatible Treffer nach dem übernommenen Filter | 216 |
| Geradenlisten mit 1 / 2 / 3 möglichen aktiven Rahmen | 72 / 360 / 216 |
| Dreierlisten: Rang 2 der reinen q-Spalten | 216 |
| Dreierlisten: Rang 3 **mit** der H-Skalarzeile | 216 |
| Dreierlisten, die beide Momente überleben | **0** |

**Nachgerechnet / hergeleitet.** Im Beispiel aus Helium A1d, \(L_0=\{1,4,5\}\), \((x,y)=(1,2)\), ist der q-Kern in der dortigen Rahmenreihenfolge proportional zu \((1+z+z^2,\ z(1+z),\ 1+z)\). Die drei \(\bar\eta\) sind \(3,1,2\), somit die neuen Werte \(1+z,z,1\). Die Paarung des Kernvektors mit der neuen Zeile ist \(z+z^2\ne0\). Die q-Abhängigkeit, die den alten Beweis zu Fall brachte, ist also echt; sie verletzt aber den ebenfalls zwingenden skalaren Moment.

**Hergeleitet.** Rang drei erzwingt \(u_\sigma=0\) für jeden der drei aktiven Rahmen. Ein Rahmen im Träger mit genau einer aktiven Stelle und keiner inaktiven Stelle wäre damit unmöglich, weil \(w_t\ne0\). Jeder der mindestens vier vertretenen Rahmen hat also eine inaktive Stelle oder mindestens zwei verschiedene aktive Hebungen desselben projizierten Paars. In beiden Fällen liefert er nach der übernommenen Direktheit ein Nichtnullelement seines eigenen \(G_\sigma\subseteq\ker M\). Mindestens vier direkte Richtungen passen nicht in \(\dim\ker M=3\). Der angefragte Teilfall ist damit ausgeschlossen. Kein Anspruch auf einen Ausschluss der anderen C₁₂-Reste.

**Reproduktion.** ZIP entpacken und `./run.sh` ausführen (GNU C++17). Das Skript vergleicht den Lauf mit `ausgabe.txt`. `zwei-original.cpp` und `aenderungen.diff` trennen den übernommenen Code von der zusätzlichen Zeile und dem neuen Minorenprüfer. Die alten Ausgabezeilen `survivor` und der alte Zähler `rank 0` stammen aus der vorherigen Projektion: Für das Endergebnis ist ausschließlich `three 216 excluded by augmented moment 216 left 0` maßgebend.

