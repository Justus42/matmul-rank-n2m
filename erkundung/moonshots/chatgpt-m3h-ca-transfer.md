Außerhalb der Stufen, ungeprüft, kein Status.

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| Der M3h-Zweig mit 29 Linksrang-drei-Termen und rechtem Rang \(d=14\) fällt. | hergeleitet, relativ zu M3h | Unabhängig gegenlesen: Überlagerung der Zweigeraden-Überdeckungen, dann Konstanzargument. |
| \(d=15\) sowie \(N=28,d=14\) sind nicht ausgeschlossen. | offen | Dort können Sektorgruppen ein Defizit haben; die hier verwendete vollständige Sättigung fehlt. |

# CA → n2m: Überlagerung der Zeugen im gesättigten M3h-Zweig

**übernommen (Quelle).** Lesestand: [n2m main bei ea2b915a0fc0371264d5f24557494258e4bef41a7](https://github.com/Justus42/matmul-rank-n2m/commit/ea2b915a0fc0371264d5f24557494258e4bef41a7), [M3h §§1–3](https://github.com/Justus42/matmul-rank-n2m/blob/ea2b915a0fc0371264d5f24557494258e4bef41a7/erkundung/moonshots/chatgpt-m3h-gradbilanzen.md), [M3g §§1–2](https://github.com/Justus42/matmul-rank-n2m/blob/ea2b915a0fc0371264d5f24557494258e4bef41a7/erkundung/moonshots/chatgpt-m3g-rang-drei.md), [M3f §2](https://github.com/Justus42/matmul-rank-n2m/blob/ea2b915a0fc0371264d5f24557494258e4bef41a7/erkundung/moonshots/chatgpt-m3f-gesaettigt.md). Transferidee: Beim [CA-Viererwürfel](https://github.com/Justus42/covering-arrays-theory/blob/3e529fb7cb00cc3ef99a35172aeed09513427dd4/docs/fernziel/R3_TQ_LEERE_ECKEN_DOT.md#4-überlagerung-der-viererwürfel-lokaler-kostenschritt-und-bruchstelle) nicht dieselben Zeugen je Schnitt neu bezahlen. Hier werden die Zeugen der verschiedenen Rechtskoordinaten als Überdeckungen **derselben 21 linken Punkte** verglichen, statt die Wiederholungen bloß zu summieren.

**hergeleitet.** Autor: OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Hier nur \(N=29,d=14\). Keine numerische Suche, keine Repo-Änderung. Generische Auswertungen und Vergleiche bei zwei generischen Richtungen erfolgen über einem gemeinsamen Erweiterungskörper.

## 1. Das gemeinsame Bezugsobjekt

**übernommen (Quelle).** In M3h gilt die direkte Sektorzerlegung \(S(v)=\bigoplus_\lambda S_\lambda(v)\), \(\dim S(v)=14\), mit \(\lambda=[L_i]\). Für jede gewöhnliche Klasse \(\gamma\) werden die Typen nach der Richtung \(K L_i^{-1}\ell_\gamma\) gruppiert. Sei \(G_\gamma(\lambda)\) die Gruppe, die \(\lambda\) enthält. Vollständige Sättigung (M3h (6), Gesamtdefizit null) heißt: Für jede Gruppe \(G\) ist \(S_G(v)+K\psi_\gamma\) als Unterraum von \(Y^*\) fest, wobei \(S_G(v)=\bigoplus_{\lambda\subset G}S_\lambda(v)\). Dabei liegt kein \(\psi_\gamma\) in \(S(v)\). Die 21 Punkte \(K\ell_\gamma\) sind verschieden; auf einer projektiven Geraden liegen höchstens elf (M3h §1, eindimensionaler Mehrschnitt). Zwei verschiedene Typen können bei einem Punkt nur zusammenfallen, wenn dieser eine Eigenlinie von \(L_\mu L_\lambda^{-1}\) ist.

## 2. Die Überlagerung erzwingt einen festen rechten Hyperraum

**hergeleitet.** Angenommen, \(S(v')\ne S(v)\) für zwei generische Richtungen. Wähle einen Typ \(\lambda\) und \(x\in S_\lambda(v')\setminus S(v)\); das geht wegen der direkten Sektorsumme. Setze \(S=S(v)\) und verwende \(x\) als letzte Rechtsbasisrichtung. Normiere jeden \(\psi_\gamma\) zu \(\tilde\psi_\gamma\) mit \(x\)-Koeffizient eins. Wegen der festen Gruppenhüllen gilt gleichzeitig
\[
            \tilde\psi_\gamma-x\ \in S_{G_\gamma(\lambda)}(v)
            \qquad\text{für alle }\gamma. \tag{A}
\]
Denn \(x\in S_{G_\gamma(\lambda)}(v')\subseteq S_{G_\gamma(\lambda)}(v)+K\psi_\gamma\); der äußere Koeffizient bestimmt den Skalar vor \(\psi_\gamma\).

**übernommen (Quelle).** Wähle die rechte Basis wie in M3h §2: fünf Basisrichtungen spannen \(T(v)\), die neun übrigen in \(S\) stammen aus neun verschiedenen Typen. Im Quotienten nach \(T(v)\) enthält \(D_T\) die direkte Summe der neun Ebenen \(P_j(v)\otimes K[y_j]\), \(P_j(v)=\ker f_j\), \(f_j(z)=v(L_j^{-1}z)\). Diese Summe ist genau der Kern der Projektion von \(D_T\) auf die äußere linke \(x\)-Koordinate. Folglich hat die \(j\)-te Koordinate des gewöhnlichen Generators \(\ell_\gamma\otimes\tilde\psi_\gamma\) die Form \(\ell_\gamma a_{j\gamma}\) mit
\[
                   a_{j\gamma}=\frac{g_j(\ell_\gamma)}{f_j(\ell_\gamma)}
\]
für eine feste lineare Form \(g_j\) am gewählten \(v\). Die Nenner sind generisch alle nichtnull. Hier ist \(g_j\ne0\): Sonst wäre diese Koordinate auf allen gewöhnlichen Generatoren null, obwohl \(D_T\) in ihr die Ebene \(P_j(v)\) enthält.

**hergeleitet.** Betrachte einen der mindestens acht Außenindizes \(j\) mit Typ \(\mu\ne\lambda\). Wenn \(\lambda\) und \(\mu\) bei \(\gamma\) nicht zusammenfallen, erzwingt (A) \(a_{j\gamma}=0\). Somit liegen alle Nicht-Zusammenfälle auf der Geraden \(\ker g_j\). Die Zusammenfälle liegen in der Eigenlinienmenge von \(L_\mu L_\lambda^{-1}\). Ohne zweidimensionalen Eigenraum wären das höchstens drei Punkte, zusammen also höchstens \(11+3<21\). Daher besitzt jeder dieser Typen eine Eigenebene \(E_j\) (projektiv eine Gerade) und höchstens einen Eigenpunkt außerhalb davon. Die 21 gewöhnlichen Punkte liegen somit auf den beiden verschiedenen Geraden \(\mathbb P(E_j)\), \(\mathbb P(\ker g_j)\) und höchstens einem weiteren Punkt. Auf jeder der beiden Geraden liegen mindestens \(21-11-1=9\) gewöhnliche Punkte.

**hergeleitet.** Jetzt kommt der CA-Schritt: Alle diese Überdeckungen benutzen **dasselbe ungeordnete Geradenpaar**. Wäre eine der beiden Geraden einer Überdeckung in einer anderen nicht enthalten, könnten die zwei anderen Geraden und der eine weitere Punkt auf ihr zusammen höchstens drei ihrer mindestens neun gewöhnlichen Punkte treffen. Unter den mindestens acht Typen haben folglich zwei Außenindizes \(j,k\) dieselbe Eigenebene \(E\) und dieselbe andere Gerade \(\ker g_j=\ker g_k\). Daher sind \(g_j,g_k\) proportional. Auf \(E\) sind auch \(L_j^{-1},L_k^{-1}\) beide zu \(L_\lambda^{-1}|_E\) proportional, also \(f_j|_E\sim f_k|_E\). Es gibt deshalb ein festes \(c\ne0\) mit \(a_{j\gamma}-c a_{k\gamma}=0\) auf beiden Geraden: auf der ersten durch die beiden Proportionalitäten, auf der zweiten, weil beide Zähler null sind. Außerhalb beider Geraden gibt es höchstens einen gewöhnlichen Punkt.

**hergeleitet.** Die Kontraktion von \(D_T\) mit der rechten Koordinatenform „\(j-c k\)“ hätte damit höchstens eindimensionales Bild, da unter den gewöhnlichen Generatoren höchstens einer etwas beiträgt. Aber dieselbe Kontraktion bildet den enthaltenen Kanal \(P_j(v)\otimes K[y_j]\) auf die ganze Ebene \(P_j(v)\) ab: zwei Dimensionen. Widerspruch. Somit ist \(S(v)\) fest.

## 3. Auch der feste Hyperraum ist unmöglich

**hergeleitet.** Ist \(S\) fest, identifiziert Projektion entlang \(\psi_\gamma\) in \(S\) jede feste Gruppenhülle aus §1 mit dem tatsächlichen \(S_G(v)\). Nun ist auch jeder einzelne Sektor fest:
\[
          S_\lambda(v)=\bigcap_{\gamma} S_{G_\gamma(\lambda)}(v).
\]
Diese Gleichheit folgt aus der Direktsumme: Für jeden anderen Typ gibt es mindestens eine Klasse, die ihn von \(\lambda\) trennt. Andernfalls lägen alle 21 gewöhnlichen Punkte in einer Eigenlinienmenge eines nichtskalaren Operators; möglich sind aber höchstens elf Punkte auf einer Eigenebene plus ein weiterer, oder höchstens drei Eigenpunkte ohne Ebene.

**hergeleitet.** Am generischen \(v\) enthält \(\Pi^{-1}(R(v))\) die rohen Kanäle \(\bigoplus_\lambda P_\lambda(v)\otimes S_\lambda\) von Gesamtdimension 28. Der Raum \(\Pi^{-1}(R(v))\) hat Dimension \(21+10=31\), und sein Bild außerhalb \(X^*\otimes S\) hat Dimension drei: Die gewöhnlichen \(\psi_\gamma\) haben dort nichtnullige Koordinate und die \(\ell_\gamma\) spannen \(X^*\). Somit ist der 28er-Raum genau \(\Pi^{-1}(R(v))\cap(X^*\otimes S)\). Insbesondere enthält er den festen Raum \(D\cap(X^*\otimes S)\) von Dimension 18. Weil jetzt die Sektoren fest sind, müsste dessen Projektion auf jeden Sektor in \(\bigcap_v P_\lambda(v)\otimes S_\lambda=0\) liegen. Hier ist \(\bigcap_v P_\lambda(v)=0\), da \(L_\lambda\) invertierbar ist und die rechten Richtungen generisch variieren. Das widerspricht der Dimension 18.

**offen.** Damit fällt nur \(N=29,d=14\). Bei \(N=28,d=14\) kann eine Gruppe pro Klasse ein Defizit haben; bei \(d=15\) hat der entsprechende rechte Quotient eine andere, mit einer Relation behaftete Struktur. Der Beweis überträgt (A) deshalb nicht automatisch. Kein Anspruch auf Rang \(\ge93\), keine Statusänderung.
