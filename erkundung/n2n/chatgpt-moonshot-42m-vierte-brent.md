Außerhalb der Stufen, ungeprüft, kein Status.

# Moonshot \(\langle4,2,m\rangle\): Die vierte Brent-Gleichung im gemeinsamen Dreischnitt

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| **Stärkere bedingte Allkörper-Steigung:** Bei \(r=6m+e\) gilt \(2m\le18\lambda+145e\), mit \(\lambda=\dim\ker W-\operatorname{rk}\Phi_z\). Für \(\lambda\le\alpha m,\ \alpha<1/9\), folgt für Zerlegungen in dieser Klasse die Längenuntergrenze mit Steigung \(6+(2-18\alpha)/145\). Der ältere gegengelesene Weg ergab \(2m\le36\lambda+715e\). | hergeleitet, relativ zu Astra #1274, Astra/Opus #1352/#1357, (DS)/(BUD) und Yangs Schlupfbilanz | Unabhängig gegenlesen; kein unbedingter Steigungssatz. |
| Zwei Verbesserungen tragen gemeinsam: **alle** Produktsyzygien statt nur der Rückkehrsyzygien im Minorenraum; nur **ein** Verlust außerhalb des Minorenannihilators für beide weiteren Schnitte. | hergeleitet | Insbesondere die Skalierung der zwei Dualkerne im selben Koordinatenraum prüfen. |
| Im alten lokalen Polynommodell kann man die Auswertung generisch so wählen, dass der Defekt der vierten Gleichung **vollen Rang \(4m\)** hat. Dann reichen \(o(m)\) geänderte Produktterme nicht zur Reparatur dieses Modells. | hergeleitet; anderer Gegenstand als eine echte Zerlegung | Keine Aussage über beliebige Ergänzungen des ersten Schnitts oder spezielle, nichtgenerische Auswertung. |

**Lesestand.** OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Öffentliches Repo [Justus42/matmul-rank-n2m, main d05bf8cf7d6328a7e88248f4b4112f8a38c82f9c](https://github.com/Justus42/matmul-rank-n2m/commit/d05bf8cf7d6328a7e88248f4b4112f8a38c82f9c). Eingänge: [alter Moonshot, §§1, 3 und 4.3](https://github.com/Justus42/matmul-rank-n2m/blob/d05bf8cf7d6328a7e88248f4b4112f8a38c82f9c/erkundung/n2n/chatgpt-moonshot-steigung-n4.md), [Fables Brücke, §§3 und 6](https://github.com/Justus42/matmul-rank-n2m/blob/d05bf8cf7d6328a7e88248f4b4112f8a38c82f9c/erkundung/fable-bruecke-schnitte.md), [Astra #1274, §4](https://github.com/Justus42/matmul-rank-n2m/blob/d05bf8cf7d6328a7e88248f4b4112f8a38c82f9c/erkundung/codex-astra-bruecke.md), [Gegenlesung #1277](https://github.com/Justus42/matmul-rank-n2m/blob/d05bf8cf7d6328a7e88248f4b4112f8a38c82f9c/erkundung/opus-gegenlesung-astra-bruecke.md), [Astra #1352, §§1–3](https://github.com/Justus42/matmul-rank-n2m/blob/d05bf8cf7d6328a7e88248f4b4112f8a38c82f9c/erkundung/codex-drei-schnitte-minoren.md), [Opus #1357, §§2–4](https://github.com/Justus42/matmul-rank-n2m/blob/d05bf8cf7d6328a7e88248f4b4112f8a38c82f9c/erkundung/opus-gegenlesung-codex-drei-schnitte.md), [Neon zu Yang 10–11](https://github.com/Justus42/matmul-rank-n2m/blob/d05bf8cf7d6328a7e88248f4b4112f8a38c82f9c/erkundung/n2n/antigravity-yang-lemmata-10-11.md). Der Leitgedanke aus [M3d](https://github.com/Justus42/matmul-rank-n2m/blob/d05bf8cf7d6328a7e88248f4b4112f8a38c82f9c/erkundung/moonshots/chatgpt-m3d-restfaelle.md) ist, die Verluste in einem gemeinsamen Quotienten zu bündeln, bevor man sie zählt. Kein Lean, keine numerische Suche, keine Repo-Änderung.

## 1. Gemeinsames Koordinatensystem

**übernommen (Quelle).** Arbeite mit einer festen Zerlegung ohne Nullsummanden, \(m\ge4,\ r=6m+e\), nach rein transzendenter generischer Erweiterung über dem unendlichen Körper \(F\). Normiere **einmal** wie in #1352. Für die generische Basis \(x_0,\dots,x_3\) von \(X\) heißen die diagonalen linken Zeilen \(A_i,C_i\), mit \(A_0=1,\ C_0=c\). Die rechten Abbildungen \(B,T:Y\to F^r\) und der Ausgabekanal \(U:F^r\to X\otimes Y\) erfüllen
\[
 UA_iB=UC_iT=0,\qquad UC_iB=UA_iT=x_i\otimes -.
\]
Insbesondere ist \(U\) surjektiv. Die drei Schnitte sind \((A,B),(C,T),(A+C,B-T)\), mit Bezeichnungen \(0,\infty,+\). Sie sind einzeln generisch und paarweise gemeinsam generisch; die Vektoren \(1,c,1+c\) sind Einheiten. Alle drei Auswertungsabbildungen \(\Phi_a:X\otimes Y\to F^r\) haben Rang \(p=m+l\).

**übernommen (Quelle).** Setze \(H=\ker U,\ R=\operatorname{row}U,\ R_a=\operatorname{row}(\Phi_aU)\), sowie
\[
 M=\sum_{i,j}(A_iC_j-A_jC_i)\bigl(B(Y)+T(Y)\bigr),\quad N=M^\perp,\quad
 V_a=(\sum_i a_i H)^\perp .
\]
Hier ist \(a=A,C,A+C\) je nach Schnitt. Die Minorenräume ändern sich unter innerem Basiswechsel nur bis auf Einheit und linearen Wechsel der rechten Erzeuger. Es gilt \(V_a\subset N\), \(\dim V_a=d_V=p-\Delta\); die \(V_a\) sind paarweise disjunkt. Mit der gemeinsamen Normierung gilt \(a_0 V_a\subset R_a\subset R\). Also \(V_0,cV_\infty,(1+c)V_+\subset R\). Diese Aussagen und ihre Verwendung der vierten Gleichung sind in Opus #1357 §§2–3 nachgerechnet. Setze \(t=\dim N-2d_V\ge0\), \(k=\dim(V_0+V_\infty+V_+)-2d_V\), also \(0\le k\le t\). \(\lambda=\dim H-p=m+e-l\).

## 2. Erster Schritt: den ganzen Syzygienraum in den Minoren nutzen

**hergeleitet.** Für einen der drei Schnitte \((a,b)\) wähle den komplementären linken Koeffizientenvektor \(a'\) so, dass \(Ua'_i b(y)=x_i\otimes y\); das geht bis auf einen invertierbaren gemeinsamen Skalar, der hier absorbiert wird. Für \(\xi=\sum_i x_i\otimes y_i\in\ker\Phi_a\) setze \(T_a\xi=\sum_i a'_i b(y_i)\). Dann gilt \(UT_a\xi=\xi\), und für **jedes** \(x\in X\) gilt
\[
 a_x T_a\xi=\sum_i(a_xa'_i-a'_x a_i)b(y_i)\in M.
\]
Die Differenz ist exakt null, weil \(\sum_i a_i b(y_i)=\Phi_a\xi=0\). Das braucht keine gemeinsame Rückkehrrichtung und keine Annahme an die Charakteristik.

**hergeleitet.** In #1352/#1357 standen dafür nur die \(3s\) speziellen Rückkehrsyzygien zur Verfügung. Hier ist \(a_0 T_a(\ker\Phi_a)\subset M\) von Dimension **\(4m-p=3m-l\)**, da \(UT_a\) die Einbettung des Kerns ist und \(a_0\) invertierbar ist. Für das Diagonalmultiplikat \(a_x/a_0\) liegt dieser ganze Raum im Kern der Multiplikation modulo \(M\). Definiere
\[
 \zeta_*=\dim M-(3m-l)\ge0,\qquad \mathrm{loss}(J)=\dim(M+JM)-\dim M .
\]
Dann ist \(\mathrm{loss}(a_x/a_0)\le\zeta_*\) für alle drei Schnitte. Insbesondere \(\zeta_*+t=\lambda+2\Delta\), genau, **ohne** die alten Zusatzterme \(\tau+3\kappa\).

**hergeleitet (Anwendung von Opus V2).** Setze \(P=A_1,\ Q=C_1/c,\ S=(A_1+C_1)/(1+c)\). Auf dem Träger \(I_2\) der links bewegten Terme gilt \(c(Q-S)=S-P\); \(Q-S\) ist dort invertierbar, denn die generische Ebene \(\langle x_0,x_1\rangle\) trennt jede der endlich vielen linken Rang-zwei-Matrizen. Außerhalb \(I_2\) verschwindet \(M\). Auf \(M'=M\cap P^{-1}M\cap Q^{-1}M\cap S^{-1}M\) liefert \(Q-S\) daher eine Injektion in \(M\cap c^{-1}M\). Es folgt
\[
 k_c:=\mathrm{loss}(c)\le\mathrm{loss}(P)+\mathrm{loss}(Q)+\mathrm{loss}(S)\le3\zeta_*.
\]
Nach orthogonaler Dualität ist \(k_c=\dim(N+cN)-\dim N\); es ist also derselbe Verlust im gemeinsamen Koordinatenquotienten nach \(N\).

## 3. Zweiter Schritt: nur eine Buchung für beide zusätzlichen Schnitte

**hergeleitet (Verfeinerung von #1352, §2).** Die Projektion von \(V_+\cap(V_0+V_\infty)\) auf \(V_\infty\) entlang \(V_0\) ist injektiv und hat Dimension \(d_V-k\). Das alte dritte-Schnitt-Argument zeigt, dass ihr Bild \(R\) nur in null trifft: ist \(u+v\in V_+\), \(u\in V_0,v\in V_\infty\cap R\), dann \(C_i u+A_i v\in R\), also \(cu\in R\). Wegen \(u\perp M\) und \(R=H^\perp\) gilt \(\langle u,C_iB(y)\rangle=\langle cu,A_iB(y)\rangle=0\). Weil \(u\in R\) und \(UC_iB(y)=x_i\otimes y\), folgt \(u=0\), dann \(v=0\). Somit \(\dim(R\cap V_\infty)\le k\), und außerhalb \(V_0+V_\infty\) kann der Schnitt \(R\cap N\) höchstens weitere \(t\) Dimensionen liefern. Insgesamt
\[
 \dim(R\cap N)\le d_V+k+t .
\]

**hergeleitet (gemeinsamer Verlust).** Setze \(J=V_0+cV_\infty+(1+c)V_+\subset R\). Da \(V_0,V_\infty,V_+\subset N\), liegt die Projektion von \(J\) modulo \(N\) ganz in \((N+cN)/N\). Insbesondere haben \(cV_\infty\) und \((1+c)V_+\) **denselben verfügbaren Zielraum** modulo \(N\): Für \(v\in V_+\) ist \((1+c)v+N=cv+N\). Ihre Dimensionen außerhalb \(N\) dürfen daher gemeinsam mit \(k_c\) statt getrennt mit \(2k_c\) belastet werden. Es folgt
\[
 \dim J\le d_V+t+k+k_c.
\]

**hergeleitet (Dreischnittbewegung).** Die drei \(R_a\) entstehen aus den drei Summanden von \(J\), indem man je höchstens \(\Delta\) Dimensionen ergänzt. Die drei Schnitte \(0,\infty,+\) spannen alle Spur-null-Schnitte: Die Koeffizienten von \(AB,\ CT,\ CB-AT\) sind linear unabhängig erzeugt, auch in Charakteristik 2. Somit ist Astras \(g=4m-p-\dim\mathfrak L\), mit \(\mathfrak L=\bigcap_a\ker\Phi_a\), genau \(\dim(R_0+R_\infty+R_+)-p\); hierbei erhält Komposition mit dem surjektiven \(U\) die Dimension. Nun
\[
 \begin{aligned}
 g &\le 2\Delta+t+k+k_c\\
 &\le2\Delta+t+k+3\zeta_*\\
 &=3\lambda+8\Delta-2t+k
 \le3\lambda+8\Delta-t.
 \end{aligned}
\tag{G}
\]
Anders als beim Weg \(g\le2b_2\) geht die gemeinsame Quotienteninformation nicht verloren. Nebenbei liefert derselbe Ansatz für zwei Schnitte \(b_2\le\Delta+t+k+k_c\le3\lambda+7\Delta-2t+k\le3\lambda+21e\).

**gerechnet (Steigung).** Astra #1274 §4 gibt \(2m\le e+4\tau+6\kappa+6g\). Die alte Schlupfbilanz gibt
\(\Delta\le\upsilon=3e+l-h\le3e-\tau/2-\delta\) und \(\kappa\le2\delta\). Einsetzen von (G) liefert
\[
 \begin{aligned}
 2m &\le18\lambda+e+4\tau+6\kappa+48\Delta-12t+6k\\
 &\le18\lambda+145e-20\tau-36\delta-12t+6k\\
 &\le18\lambda+145e-6t.
 \end{aligned}
\tag{S}
\]
Die mittlere Zeile benutzt \(6\kappa\le12\delta\); die letzte benutzt \(k\le t\). Insbesondere gilt für Zerlegungen mit \(\lambda\le\alpha m,\alpha<1/9\), die Längenuntergrenze \((6+(2-18\alpha)/145)m\). Bei \(\lambda=0\) ist der Zuschlag mindestens \(2m/145\).

**gerechnet (neuer notwendiger Rand).** Jede hypothetische Folge \(e=o(m)\) braucht \(\lambda\ge m/9-o(m)\). Aus \(\lambda=3s-2m+e+\tau+3\kappa\) folgt zugleich \(s\ge19m/27-o(m)\). Der alte gegengelesene Dreischnitt begann erst bei \(\lambda\ge m/18-o(m)\) bzw. \(s\ge37m/54-o(m)\). Das ist eine Verengung, kein Ausschluss des gesamten sublinearen Bereichs.

## 4. Dritter Schritt: wie weit verfehlt das alte Modell die vierte Gleichung?

**übernommen (Quelle).** Im Polynommodell aus altem Moonshot §4.3 sei \(q_x=x_0+\sum x_iT_i\), \(b(y)=y\in P_d\), \(\mathscr D=\sum S_i\partial_{T_i}\), \(c_x=S_0q_x+\mathscr Dq_x\), \(d_y=U_{\rm pol}y+\mathscr Dy\), \(J(f)=(S_0+U_{\rm pol})f+\mathscr D f\). Der modellierte Ausgabekern ist \(K_{\rm mod}=P_{d+1}\oplus J(P_{d+1})\); \(m=\dim P_d,\ r=4m+2\dim P_{d+1}\). Die Auswertung auf \(K_{\rm mod}+\operatorname{span}(c_xb(y))\) ist ein Isomorphismus; der dadurch bestimmte Ausgabekanal \(W\) erfüllt die ersten drei Gleichungen am Basisschnitt. Im alten Bericht wurde \(W(c_{e_0}d_1)\ne0\) gezeigt, Fable §6.4 darüber hinaus die generische Injektivität des unprojizierten zweiten Koeffizienten auf den Basissyzygien.

**hergeleitet (voller Ausgabedefekt, nicht nur Bewegung).** Setze \(Q_{\rm mod}=\operatorname{span}\{c_xd_y:x\in X,y\in P_d\}\). Wenn \(\sum_i c_{e_i}d_{y_i}\in K_{\rm mod}\), vergleiche die Koeffizienten von \(U_{\rm pol}\): Links steht \(\sum_i c_{e_i}y_i\), rechts ein \(f(T)\in P_{d+1}\). Links ist der Ausdruck homogen linear in den \(S\)-Variablen, rechts unabhängig von ihnen. Also ist \(\sum_i c_{e_i}y_i=0\). Die Koeffizienten \(S_i\) für \(i=1,2,3\) lesen die \(y_i\) ab, der Koeffizient \(S_0\) dann \(y_0\). Alle sind null. Damit ist \(\dim Q_{\rm mod}=4m\) und \(Q_{\rm mod}\cap K_{\rm mod}=0\). Weil \(\dim(K_{\rm mod}+Q_{\rm mod})=r\), kann man zusätzlich verlangen, dass die Auswertung auf diesem Raum injektiv ist: Ihr Determinant ist nicht identisch null; das Produkt mit den alten nichtnull Minoren bleibt nichtnull. Über einem unendlichen Körper ist eine gleichzeitige Wahl möglich. Folglich ist \(W(c_x d_y):X\otimes Y\to X\otimes Y\) bei solcher generischer Auswertung ein Isomorphismus, in jeder Charakteristik.

**hergeleitet (Reparaturpreis, enges Modell).** Fasst man das konkrete Modell als Liste von \(r\) Produkttripeln auf, trägt jeder Term zur vierten Gleichung eine Abbildung vom Rang höchstens eins bei. Ersetzt man \(a\) Produkttripel und hängt \(b\) neue an, so ändert sich der volle Defekt um eine Abbildung vom Rang höchstens \(2a+b\). Also verlangt eine Reparatur \(2a+b\ge4m\), selbst wenn man zunächst nur die vierte Gleichung reparieren will. Das schließt eine kleine Änderung an diesem **konkret generisch ausgewerteten** Modell aus, nicht die Wahl völlig anderer Auswertungspunkte, eines anderen Ausgabekerns oder einer anderen Fortsetzung.

## 5. Endpunkt, nächste Frage und Gegenlesung

**offen.** Eine echte Zerlegung mit \(e=o(m)\) ist nicht ausgeschlossen. Insbesondere folgt aus den lokalen Modellen weder die obere Schranke \(\lambda\le\alpha m,\ \alpha<1/9\), noch ein Gegenbeispiel zur Allkörper-Steigung. Das alte Polynommodell bleibt von der Bedingung weit entfernt (\(\lambda=m+o(m)\)); seine volle Verletzung ist aber nun explizit.

**offen (konkrete Fortsetzung).** Die stärkste Variante vor den groben Abschätzungen ist \(g\le2\Delta+t+k+\mathrm{loss}(c)\). Die erste offene Stelle ist, für große \(\lambda\) mehr zu beweisen als \(t+k+\mathrm{loss}(c)\le3\lambda+6\Delta\). Man kann versuchen, den tatsächlichen Quotientenrang \(k\) des dritten Dualschnitts an Transport innerhalb des Minorenraums zu koppeln. Eine bloße neue Obergrenze für \(\dim M\) schiebt nur Gewicht von \(\zeta_*\) nach \(t\) und löst den großen-\(\lambda\)-Zweig nicht. Den alten Polynomrahmen generisch zu flicken lohnt nicht.

**offen (Gegenlesepunkte).** Erstens die volle Kerneinbettung \(a_xT_a(\ker\Phi_a)\subset M\) in allen drei Vorzeichenkonventionen. Zweitens die gemeinsame Projektion modulo \(N\), insbesondere \(V_0,cV_\infty,(1+c)V_+\subset R\) **vor** der Projektion. Drittens \(\Delta\le3e-\tau/2-\delta\) und die Ganzzahlrechnung in (S). Viertens beim Modell der gleichzeitige nichtleere offene Auswertungsbereich. Kein Prüfstatus und keine unbedingte neue Rangschranke.

