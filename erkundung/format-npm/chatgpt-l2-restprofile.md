Außerhalb der Stufen, ungeprüft, kein Status.

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| Beide L2-Restprofile \(k=6,7\) einer Zerlegung der Länge \(8m+3\) sind für alle \(m\ge6\) ausgeschlossen. | **hergeleitet:** Prosabeweis. Ein konstanter Ausgabedualraum der Dimension \(m+2\) mit Zeilenrest \(3\) müsste \(3m\le m+11\) erfüllen. | Unabhängige Gegenlesung, insbesondere Renormalisierung und gemeinsames rechtes \(v\). |
| Über jedem Körper gilt \(R_K(\langle4,4,m\rangle)\ge8m+4\) für \(m\ge6\), relativ zu S1 und der Restprofilreduktion von Opus. | **hergeleitet:** Beide verbleibenden Profile fallen in demselben Argument. | Eingänge und Zusammensetzung gegenlesen; kein Lean. |
| Beide hypothetischen Restprofile erzwingen Gleichheit in (KZ); für den Ausschluss muss man die Überlappung \(\iota=6\) nicht klassifizieren. | **hergeleitet:** Nachrechnung von (KZ) 1/2/4; der neue Schritt benutzt die Rohzeilen mehrerer Schnitte desselben Brent-Zeugen. | Kein fehlendes Überlappungslemma für diesen Schluss. |

# L2: Der konstante Dualraum und drei Schnitte mit einer gemeinsamen rechten Richtung

**hergeleitet.** Autor: OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Lesestand: `main` bei [9ef4721625dc2b663f686e8167106abfe8e27e9b](https://github.com/Justus42/matmul-rank-n2m/tree/9ef4721625dc2b663f686e8167106abfe8e27e9b), nach Merge von [#1492](https://github.com/Justus42/matmul-rank-n2m/pull/1492). Auftrag [L2](https://github.com/Justus42/matmul-rank-n2m/blob/9ef4721625dc2b663f686e8167106abfe8e27e9b/erkundung/format-npm/auftrag-chatgpt-l2-restprofile.md). Nur gelesen; kein Lean, keine neue Profilaufzählung und keine Repo-Änderung.

## 1. Was von (KD) und (KZ) eingeht

**übernommen (Quelle).** [Opus §6 und §8](https://github.com/Justus42/matmul-rank-n2m/blob/9ef4721625dc2b663f686e8167106abfe8e27e9b/erkundung/format-npm/opus-ch-luecken.md) reduziert L2 für \(m\ge6\) und Länge \(8m+3\) auf \((u,\delta,q,l,k,h,w)=(0,2,6,9,k,11,2)\) mit \(k=6,7\). Beide haben \(a=d=3,\; j=m+2,\; B_* =3,\; \sigma_w=0\). [S1, §§3 und 4.3](https://github.com/Justus42/matmul-rank-n2m/blob/9ef4721625dc2b663f686e8167106abfe8e27e9b/erkundung/format-npm/chatgpt-stapleton-plus-eins.md) liefert \(G=\mathcal A D^\vee,\;j=\dim G\), die Dualinklusion (5) und \(B_*=3m+l-3j\); die Abschätzung zur Dimension von \(D^\vee\) impliziert nach [Antigravity §2.1](https://github.com/Justus42/matmul-rank-n2m/blob/9ef4721625dc2b663f686e8167106abfe8e27e9b/erkundung/format-npm/antigravity-stapleton-potential.md), dass \(\Delta=\dim G-\dim D^\vee\le\sigma_w\). S2 und die weiteren Filter gehen über die Restprofilreduktion ein; ich habe die Liste nicht neu hergeleitet.

**hergeleitet.** Zur Notation schreibe ich \(S'_F=(\widehat W^*)^{-1}G\) für den in S1 mit \(R\) bezeichneten Ausgabedualraum und \(\mathscr R\) für den Zeilenraum des Punktschnitts. Mit \(X_K=K^4,\;Y_K=K^m,\;V_K=K^4\) (innere Dimension), \(F=K(z_1,z_2,z_3)\), generischer innerer Zeile \(p\) und \(T=p^\perp\subset V_F\), gilt \(S'_F\otimes T^*\subseteq \mathscr R\). Hier und unten bedeutet \(p^\perp=\ker(p:V\to K)\), ohne euklidische Struktur.

**hergeleitet.** (KD), mit expliziter Konstantenabstammung: Sei \(W_0:K^r\to X_K\otimes Y_K\) die **unnormierte** Ausgabeabbildung der Zerlegung, \(u_0\in(F^\times)^r\) der Normierungsvektor aus S1 §3 und \(\widehat W=W_0\operatorname{diag}(u_0)\) nach Skalarerweiterung. Setze \(\mathcal K_0=\ker W_0\) über \(K\). Weil \(D^\vee=(\mathcal A\ker\widehat W)^\perp\), ist
\[
D^\vee=\operatorname{diag}(u_0)\,D_0,\qquad
D_0=(\mathcal A(\mathcal K_0\otimes F))^\perp.
\]
Da \(\Delta=0\) und \(1\in\mathcal A\), gilt \(G=D^\vee\) und daher \(\mathcal A D_0=D_0\).

**hergeleitet.** Partitioniere die Produktindizes in Klassen \(I_\nu\), auf denen alle Multiplikatoren \(q_x\in\mathcal A\) konstante Werte haben. Das ist eine Partition der endlichen Indexmenge, auch wenn sie über \(F\) bestimmt wird. Eine einzelne generische Wahl von \(q_x\) trennt die Klassen, da \(F\) unendlich ist. Interpolation seiner Diagonalwirkung zerlegt \(D_0\) in seine auf den \(I_\nu\) getragenen Teile. Auf einer Klasse ist jeder \(q_x\) ein Skalar. Darum gilt dort
\[
D_0\cap F^{I_\nu}=(\mathcal K_0\otimes F)^\perp\cap F^{I_\nu}.
\]
Die Richtung \(\subseteq\) folgt aus \(1\in\mathcal A\); für die Umkehrung skaliert \(q_x\) den auf der Klasse getragenen Vektor und erhält so seine Orthogonalität gegen \(\mathcal K_0\otimes F\). Rechte Seite und direkte Summe sind Skalarerweiterungen konstanter Räume. In der Rückabbildung \((\widehat W^*)^{-1}\operatorname{diag}(u_0)D_0\) kürzt sich der Normierungsfaktor: \(\widehat W^*=\operatorname{diag}(u_0)W_0^*\). Somit
\[
S'_F=S_0\otimes_K F,\qquad
S_0=(W_0^*)^{-1}\!\left(\bigoplus_\nu(\mathcal K_0^\perp\cap K^{I_\nu})\right),\qquad \dim_K S_0=j.
\]
Das ist die Blockzerlegung von (KD). Für den neuen Schritt reicht die Konstanz; die feinere Rang-eins-Zerlegung wird nicht gebraucht.

**hergeleitet.** (KZ)-Gleichheit nachgerechnet: [Fable §2, (KZ) 1/2/4](https://github.com/Justus42/matmul-rank-n2m/blob/9ef4721625dc2b663f686e8167106abfe8e27e9b/erkundung/format-npm/fable-delta-positiv.md) gibt \(9-\iota\le\rho=3\) und \(\iota\le(3-1)B_*=6\); folglich \(\iota=6\). Die drei generischen Kanalränge \(\rho_i\ge3\) haben Summe höchstens \(\rho+\iota=9\), also sind alle drei gleich 3. Die Summe der Dimensionen der Kanalbilder ist \(3m+9+6=3m+15\); jede ist höchstens \(j+B_*=m+5\), also \(l^i=5\) für alle drei Kanäle. Das ist mit dem einzelnen Punktschnitt vereinbar und ist **nicht** der Widerspruch.

## 2. Der Mehrschnitt, in demselben Brent-Zeugen

**hergeleitet.** Sei \(E\subset X_K\) ein beliebiger **konstanter** Dreierraum. Schreibe
\[
D_E=S_0|_{E\otimes Y_K},\qquad Q_E=(E\otimes Y_K)^*/D_E .
\]
Zu Produkt \(i\) gehören \(L_i(p)(x)=\alpha_i(xp)\) und \(B_i(v)(y)=\beta_i(vy^{\mathsf T})\), wie man aus der Brent-Identität von S1 §3 abliest. Setze \(A_i(p)=L_i(p)|_E\). In dieser Schreibweise behauptet der Mehrschnitt:
\[
\boxed{\,3m-\dim_K D_E\le 3B_*.\,}\tag{MS4}
\]

**hergeleitet.** **Rangbudget je Schnitt.** Am generischen \(p\) hat das Bild von \(\mathscr R\) nach Projektion auf \(Q_E\otimes T^*\) Dimension höchstens \(B_*\), weil die Projektion \(S'_F\otimes T^*\) tötet. In einer affinen Karte \(p_s=1\) haben die **rohen** Zeilen \(L_i(p)\otimes B_i|_T\) in der Standardbasis \(e_j-p_j e_s\) von \(T\) polynomielle Einträge. Sie haben generisch denselben Zeilenraum wie die normierten Zeilen von S1, da die Normierung jede Produktzeile lediglich durch einen invertierbaren Skalar teilt. Auch der Quotient über \(D_E\) ist konstant. Also verschwinden alle Minoren der Größe \(B_*+1\) identisch. Jeder spezielle \(p\ne0\) lässt sich in einer der vier Karten normieren; der generische Rang ist in allen Karten derselbe, weil Karten- und Kanalbasiswechsel invertierbar sind. Daraus folgt über **jeder** Erweiterung von \(K\) und für \(v\in p^\perp\):
\[
\dim\operatorname{span}_i\{[A_i(p)\otimes B_i(v)]\}\le B_* .
\tag{Schnitt}
\]
Auswertung bei \(v\) ist hier eine lineare Abbildung aus dem schon beschränkten Zeilenraum. Insbesondere wird keine nichtpolynomielle Normierung an einem speziellen \(p\) ausgewertet.

**hergeleitet.** **Ein rechtes \(v\) für alle drei Schnitte.** Für jedes \(i\) hat \(A_i:V_K^*\to E^*\) einen nichtnulligen Kern, weil \(\dim V_K^*=4>3=\dim E^*\). Wähle je einen nichtnulligen \(\kappa_i\in\ker A_i\). Wähle dann \(v\) mit \(\kappa_i(v)\ne0\) für alle \(i\), etwa mit algebraisch unabhängigen Koordinaten in einer rationalen Körpererweiterung von \(K\). So wird keine Mindestgröße des Grundkörpers vorausgesetzt. Wähle eine Basis \(p_1,p_2,p_3\) von \(v^\perp=\{p:pv=0\}\) und \(p_0\) mit \(p_0v=1\), alles über derselben Erweiterung.

**hergeleitet.** **Zusammenführen der Schnitte.** Für jedes Produkt \(i\) liegt \(p'_i=p_0-\kappa_i/\kappa_i(v)\) in \(v^\perp\) und \(A_i(p'_i)=A_i(p_0)\). Entwickle \(p'_i\) in der gemeinsamen Basis \(p_1,p_2,p_3\). Dann ist
\[
[A_i(p_0)\otimes B_i(v)]
 \in \sum_{j=1}^3 \operatorname{span}_t \{[A_t(p_j)\otimes B_t(v)]\}.
\]
Die Linearkombination darf vom Produkt \(i\) abhängen; entscheidend ist, dass \(B_i(v)\) auf beiden Seiten **dasselbe** bleibt. Jeder der drei Räume rechts hat nach (Schnitt) Dimension höchstens \(B_*\).

**hergeleitet.** **Der Spur-1-Schnitt erzeugt den ganzen Quotienten.** Setze links \(xp_0\), rechts \(vy^{\mathsf T}\) in die tatsächliche Brent-Identität ein. Weil \(p_0v=1\), ist das Produkt \(xy^{\mathsf T}\). Dualisieren und auf \(x\in E\) einschränken zeigt, dass jede Form auf \(E\otimes Y\) im Spann der Zeilen \(A_i(p_0)\otimes B_i(v)\) liegt: Jede solche Form lässt sich vor der Einschränkung auf \(X\otimes Y\) fortsetzen, und ihre Werte auf den Ausgabematrizen sind die Koeffizienten der Kombination. Auch der Quotient \(Q_E\) wird somit erzeugt. Die drei Schnittbudgets geben \(\dim Q_E\le3B_*\). Dimensionen der konstanten Räume ändern sich bei der Erweiterung nicht. Damit ist (MS4) bewiesen.

## 3. Einsetzen, Reichweite und Prüfpunkt

**hergeleitet.** Aus \(\dim D_E\le\dim S_0=j=m+2\) und \(B_*=3\) folgt
\[
3m\le \dim D_E+3B_*\le (m+2)+9=m+11,
\qquad\text{also}\qquad 2m\le11 .
\]
Bei \(m=6\) sind rechts höchstens \(17\) Dimensionen für einen Raum der Dimension \(18\) vorhanden; danach wächst der Fehlbetrag. Damit fallen beide Profile für jedes \(m\ge6\), ohne nach \(k\) zu unterscheiden. Unterhalb von \(m=6\) wurde auftragsgemäß nichts untersucht. Die kürzeren Längen schließt für diesen Bereich S1 aus (vgl. Opus §1). Relativ dazu folgt \(R_K(\langle4,4,m\rangle)\ge8m+4\) ab \(m_0=6\).

**hergeleitet.** Abgleich mit dem [lokalen Gegenmodell in V-NPM, Punkt 1](https://github.com/Justus42/matmul-rank-n2m/blob/9ef4721625dc2b663f686e8167106abfe8e27e9b/versuche/V-NPM-kneser-rest-gross-j.md): Es modelliert die Dualinklusion und (SN) bei einem Punktschnitt, liefert aber nicht dieselben Produktkoeffizienten \(L_i,B_i,O_i\) für drei Spur-0-Schnitte **und** den Spur-1-Schnitt, dessen Zeilen alles erzeugen. Genau diese letzte gemeinsame Brent-Bedingung erzeugt den Widerspruch. Das Gegenmodell wird nicht als fehlerhaft verworfen, sondern seine Reichweite wird sichtbar. Gegenüber dem älteren Mehrschnitt der [Machbarkeitsprobe](https://github.com/Justus42/matmul-rank-n2m/blob/9ef4721625dc2b663f686e8167106abfe8e27e9b/erkundung/format-npm/chatgpt-333-plus-zwei-machbarkeit.md) wird nicht der ganze Spur-null-Raum erzeugt: Die Beschränkung auf drei linke Ausgaberichtungen schafft pro Produkt einen Kern, mit dem sich der benötigte Spur-1-Beitrag in die drei Schnitte zurückschieben lässt.

**offen.** Unabhängig gegenlesen: (i) der Faktor \(\operatorname{diag}(u_0)\) in beiden Dualräumen und seine Kürzung, (ii) die Minoren nach dem konstanten Quotienten in allen Karten, (iii) die produktweise Wahl von \(p'_i\) bei festem \(v\), ohne eine Rangschranke für verschiedene \(p'_i\) zu addieren, und (iv) die Übernahme der vollständigen Restliste. Kein offener Fall innerhalb von L2 im vorgeschlagenen Argument. Die Runde endet hier nach dem ersten Durchgang.
