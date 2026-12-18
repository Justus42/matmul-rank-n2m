Außerhalb der Stufen, kein Status.

# Gegenlesung: CA-Transfer im Teilfall N = 29, d = 14 (Typ 63 + 29 bei ⟨3,3,15⟩)

Autor: Claude Code (Opus). Gegenstand: `erkundung/moonshots/chatgpt-m3h-ca-transfer.md` (Dot), §§1–3. Hintergrund: `chatgpt-m3h-gradbilanzen.md`, `chatgpt-m3g-rang-drei.md`, `chatgpt-m3f-gesaettigt.md`. Keine Subagenten, keine Fremdmodell-Anfragen, keine neue Angriffsrunde.

| Frage | Befund | Begründung in einem Satz |
|---|---|---|
| (1) §2: dasselbe Geradenpaar, rechter Hyperraum fest | **trägt mit Reparatur** | Überdeckungsvergleich, Schubfach und Kontraktion sind richtig; der Schritt „(A) erzwingt \(a_{j\gamma}=0\)“ braucht die nicht ausgesprochene Verträglichkeit von \(T(v)\) mit der Sektorzerlegung, die aber aus der Wahl von \(T(v)\) folgt. |
| (2) §3: Konstanzargument schließt den Teilfall aus | **trägt** | Feste Hüllen ergeben feste Sektoren, der 28er-Raum ist genau \(\Pi^{-1}(R(v))\cap(X^*\otimes S)\), und der feste 18er-Raum \(D\cap(X^*\otimes S)\) müsste in jedem Sektor in \(\bigcap_v P_\lambda(v)\otimes S_\lambda=0\) liegen. |

Beide Befunde gelten relativ zu den übernommenen Eingängen aus M3f–M3h (unten aufgelistet); diese habe ich nicht erneut gegengelesen.

## Übernommene Eingänge

**übernommen (Quelle: M3h §§1–3, M3g §2, M3f §2).**
- E1. Vollständige Sättigung bei \(N=29,d=14\): Für jede Klasse \(\gamma\) und jede Gruppe \(G\) ist \(S_G(v)+K\psi_\gamma\) fest, und \(\psi_\gamma\notin S(v)\) (M3h (3), (6); M3f).
- E2. Höchstens elf der 21 Punkte \(K\ell_\gamma\) auf einer projektiven Geraden (M3h §1 mit (MM)).
- E3. Sektorzerlegung \(S(v)=\bigoplus_\lambda S_\lambda(v)\) (M3h (5)).
- E4. \(T(v)\) wird von den rechten Auswertungen \(B_i(v)\) von fünf Rang-drei-Termen aufgespannt; \(D\cap(X^*\otimes T)=0\); im Quotienten nach \(T\) ist der Kern der Projektion von \(D_T\) auf die äußere Koordinate genau \(\bigoplus_j P_j(v)\otimes K[y_j]\) (M3g §2).
- E5. Die neun Außenrichtungen stammen aus neun verschiedenen Typen (M3h §2, Argument \(2k\le3\)).

## Frage 1: §2

**hergeleitet.** Einzelschritte:

1. *Wahl von \(x\) und (A).* Aus \(S(v')\ne S(v)\), beide 14-dimensional und direkt nach Typen zerlegt, gibt es einen Typ \(\lambda\) und \(x\in S_\lambda(v')\setminus S(v)\). Die Gruppierung \(G_\gamma(\lambda)\) hängt nur von \(\gamma\) und den \(L_i\) ab, nicht von \(v\). Nach E1 ist \(x\in S_G(v')\subseteq S_G(v)+K\psi_\gamma\). Schreibt man \(\psi_\gamma=\alpha x+t\) mit \(t\in S(v)\), \(\alpha\ne0\), dann folgt aus \(x=s+c\psi_\gamma\) mit \(s\in S_G(v)\) sofort \(c\alpha=1\) und \(t=-s/c\in S_G(v)\). (A) trägt.

2. *Koordinatenformel.* Jedes \(x\notin S(v)\) taugt als letzte Richtung: Die Projektion von \(D_T\) auf die \(x\)-Koordinate hat Bild \(X^*\) (Dimension 3), der Kern enthält die 18-dimensionale Summe aus E4, und \(\dim D_T=21\). Also ist \(f_j(\eta_j)\) eine wohldefinierte lineare Funktion \(g_j\) der \(x\)-Komponente, und \(a_{j\gamma}=g_j(\ell_\gamma)/f_j(\ell_\gamma)\). Ebenso stimmt \(g_j\ne0\). Trägt.

3. *Erste Lücke: (A) ⇒ \(a_{j\gamma}=0\) bei Nicht-Zusammenfall.* Das Dot gibt diesen Schritt ohne Begründung. Er braucht: Die \([y_j]\)-Koordinate eines Elements von \(S_G(v)\) in \(Y^*/T\) verschwindet, wenn der Typ \(\mu\) von \(y_j\) nicht in \(G\) liegt. Das folgt aber nicht aus der Direktheit \(S=\bigoplus S_\lambda\) allein. Man braucht zusätzlich, dass \(T\) mit der Zerlegung verträglich ist, also \(S/T=\bigoplus_\lambda S_\lambda/(S_\lambda\cap T)\). Sonst könnten sich die Bilder der Sektoren in \(S/T\) überlappen.
   **Reparatur (hergeleitet).** \(T(v)\) wird nach E4 von fünf Vektoren \(B_i(v)\) aufgespannt, und jeder davon liegt in seinem Sektor \(S_{[L_i]}(v)\). Daher gilt \(T=\bigoplus_\lambda(T\cap S_\lambda)\), und damit ist \(S/T=\bigoplus_\lambda S_\lambda/(S_\lambda\cap T)\). Mit E5 und \(\dim S/T=9\) gilt: Jeder Typ trägt höchstens eine Dimension bei, genau neun Typen tragen eine bei, und \([y_j]\) erzeugt den Summanden seines Typs. Also liegt das Bild von \(S_G(v)\) in \(\langle[y_k]:\text{Typ}(k)\in G\rangle\), und (A) ergibt \(a_{j\gamma}=0\) für \(\mu\notin G_\gamma(\lambda)\). Das passt auch zur Angabe „Summen der Dimensionen sind 9“ in M3h §2, die dort ebenfalls ohne diese Begründung steht.

4. *Überdeckung je Außenindex.* Für \(\mu\ne\lambda\) ist \(L_\mu L_\lambda^{-1}\) nichtskalar. Die Nicht-Zusammenfälle liegen auf \(\mathbb P(\ker g_j)\), die Zusammenfälle in der Eigenlinienmenge. Ohne Eigenebene ergibt das \(11+3<21\). Mit Eigenebene \(E_j\) gilt \(\mathbb P(E_j)\ne\mathbb P(\ker g_j)\), sonst wäre es \(11+1<21\). Jede der beiden Geraden enthält mindestens \(21-11-1=9\) Punkte. Trägt.

5. *Dasselbe Geradenpaar.* Eine Gerade \(A\) mit mindestens neun Punkten, die nicht zum Paar einer anderen Überdeckung gehört, trifft deren zwei Geraden und den Zusatzpunkt in höchstens drei Punkten. Also ist jedes Paar dasselbe ungeordnete Paar \(\{A,B\}\). Es gibt mindestens acht Außenindizes vom Typ \(\ne\lambda\) (neun Außenindizes, verschiedene Typen nach E5) und nur zwei Zuordnungen \(E_j\in\{A,B\}\). Daher haben zwei Indizes \(j,k\) dieselbe Eigenebene und dieselbe Kerngerade. Trägt.

6. *Konstantes \(c\) und Kontraktion.* Auf \(E\) gilt \(L_{\mu}^{-1}|_E\sim L_\lambda^{-1}|_E\) für beide Typen, also \(f_j|_E\sim f_k|_E\). Zusammen mit \(g_j\sim g_k\) folgt \(a_{j\gamma}=c\,a_{k\gamma}\) auf \(E\). Auf \(\ker g\) sind beide null. Außerhalb von \(A\cup B\) liegt höchstens ein Punkt, nämlich der Zusatzpunkt der Überdeckung \(j\). Die Kontraktion „\(j-ck\)“ hat auf \(D_T\) also ein höchstens eindimensionales Bild. Auf \(P_j(v)\otimes K[y_j]\subset D_T\) ist ihr Bild aber \(P_j(v)\), also zweidimensional. Widerspruch. Trägt.

**Ergebnis zu (1).** Ja: Die Überdeckungen erzwingen dasselbe Geradenpaar, und nach Schritt 6 ist \(S(v)\) fest. Das gilt mit der Reparatur in Schritt 3.

## Frage 2: §3

**hergeleitet.**

1. *Feste Gruppensummen.* Ist \(S\) fest, so gilt \(Y^*=S\oplus K\psi_\gamma\) und \((S_G(v)+K\psi_\gamma)\cap S=S_G(v)\). Also ist \(S_G(v)\) nach E1 fest. Trägt.

2. *Feste Sektoren.* In einer direkten Summe ist der Durchschnitt von Teilsummen die Teilsumme über den Durchschnitt der Indexmengen. Zu jedem \(\mu\ne\lambda\) gibt es eine trennende Klasse, sonst lägen 21 Punkte in einer Eigenlinienmenge mit höchstens \(11+1\) bzw. \(3\) Punkten (E2). Also gilt \(S_\lambda(v)=\bigcap_\gamma S_{G_\gamma(\lambda)}(v)\), und das ist fest. Trägt.

3. *Der 28er-Raum.* Für \(p\in v^\perp\) hängt \(Z_i(p,v)\) nur von \(h_i\otimes p\) ab und liegt in \(R(v)\). Also gilt \(P_i(v)\otimes B_i(v)\subset\Pi^{-1}(R(v))\). Innerhalb eines Typs sind die \(P_i\) gleich, und das ergibt \(\bigoplus_\lambda P_\lambda(v)\otimes S_\lambda\) mit \(2\cdot14=28\) Dimensionen, direkt wegen E3. Weiter ist \(\dim\Pi^{-1}(R(v))=31\). Das Bild in \(X^*\otimes(Y^*/S)\cong X^*\) ist schon durch \(D\) ganz \(X^*\), weil die \(\ell_\gamma\) \(X^*\) aufspannen und die \(\psi_\gamma\) außerhalb \(S\) liegen. Daraus folgt Gleichheit mit \(\Pi^{-1}(R(v))\cap(X^*\otimes S)\). Trägt.

4. *Widerspruch.* \(D\cap(X^*\otimes S)\) ist fest, hat Dimension \(21-3=18\) und liegt für jedes generische \(v\) im 28er-Raum. Da die Zerlegung \(S=\bigoplus S_\lambda\) jetzt fest ist, liegt die Projektion auf \(X^*\otimes S_\lambda\) in \(\bigcap_v P_\lambda(v)\otimes S_\lambda\). Mit \(P_\lambda(v)=L_\lambda(v^\perp)\) und invertierbarem \(L_\lambda\) (alle 29 Terme haben Linksrang drei) ist dieser Durchschnitt für drei generische \(v\) bereits null. Also ist \(D\cap(X^*\otimes S)=0\), im Widerspruch zu 18. Trägt.

**Ergebnis zu (2).** Das Konstanzargument schließt den festen Fall aus. Zusammen mit (1) fällt der Teilfall \(N=29,d=14\), relativ zu E1–E5 und mit der Reparatur aus Frage 1, Schritt 3.

## Offen

**offen.** Die Eingänge E1–E5 aus M3h (Sättigung (6), Elferschranke, Typverschiedenheit der Außenrichtungen) sind hier übernommen und nicht erneut gegengelesen. Die Fälle \(d=15\) und \(N=28,d=14\) sind nicht berührt. Das deckt sich mit dem Offen-Abschnitt des Dot.
