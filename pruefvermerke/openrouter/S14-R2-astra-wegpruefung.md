> **OpenRouter-Antwort**
>
> - Modell: openai/gpt-6.2-astra
> - Betreiber: OpenAI (laut OpenRouter)
> - Datum: 07.12.2026, 10:07
> - Batch: Auftrag openrouter:batch-1796631901-M1CkY4lP0xVbVfPOMU3H, abgegeben 07.12.2026, 09:25, fertig 07.12.2026, 09:55
> - Eingelesene Dateien: speichert OpenRouter nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 36.179 · Ausgabe 5.953 (davon Denken 4.016) · gesamt 42.132
> - Kosten laut OpenRouter: 0,26 US-$
> - Datenregel: Batch: laut OpenRouter kein Training (Konto-Regel und Betreiber aus provider.only); kein ZDR, 30 Tage gespeichert, USA
> - Denkstufe: high
> - finish_reason: stop

---

**In den Schlussketten zu den beiden Endsätzen finde ich keine Stelle der Art (1): Beide Endsätze folgen aus den angegebenen Voraussetzungen.** Dabei nehme ich die vorausgesetzten Tatsachen G1–G19 und die in der Yang-Übersicht zitierten Restklassensätze in ihrem angegebenen Wortlaut. Zwei Formulierungen sind von einer stärkeren Behauptung zu unterscheiden, die jeweils **nicht** folgt.

## (1) Was nicht folgt

- **`s14_steigung_weg.md`, Schritt 15d:** „Das Bild enthält \(u_\lambda(H_\lambda)|_Y\) […]; seine Dimension ist \(\nu(\lambda)\).“ Die Dimensionsgleichheit gilt definitionsgemäß für den **enthaltenen Unterraum** \(u_\lambda(H_\lambda)|_Y\). Bezieht man „seine“ auf das **gesamte Bild** der Einschränkung \(f\mapsto f|_Y\) auf \(\operatorname{pr}_1(\mathcal D_S)\), folgt die Gleichheit nicht: Die Inklusion liefert nur die Untergrenze \(\dim(\text{Bild})\ge\nu(\lambda)\). Genau diese Untergrenze braucht 15d; seine behauptete Ungleichung folgt.
- **`s14_yang_plus_one_uebersicht.md`, §2.3:** „In dieser Restklasse ist B-037 um eins stärker als die Aussage.“ Das stimmt für die **rechte Seite beim Vergleich mit \(5R\)**: B-037 liefert \(5R\ge120k+80\), verlangt ist \(5R\ge120k+79\). Als Behauptung einer **logisch stärkeren Rangschranke** folgt es nicht. Weil \(5R\) durch fünf teilbar ist, impliziert umgekehrt schon \(5R\ge120k+79\) die Schranke \(5R\ge120k+80\). Beide Aussagen sind für ganzzahliges \(R\) äquivalent. Die im Beweis benutzte Folgerungsrichtung ist richtig.

## (2) Knapp begründete Schritte, die folgen

**Benutzte Grundlage aus `s13_steigung_weg.md`:**

- **Schritte 1–5:** Insbesondere ist in 4b der erneute Einsatz von 4a zulässig: Aus \(V(\xi)=0\) und \(F_1(\xi)=0\) folgt über die erste Ableitungsidentität \(V(D_1\xi)=0\). Somit ist \(j'=(Q(D_1\xi_i))_i\) tatsächlich wieder eine Syzygie. Die Identität zweiter Ordnung benutzt die Hasse-Produktregel, keine Division durch zwei.
- **Schritt 6a:** Hinter „\(w-\Theta(j)\in K'\)“ steht die Verfahrensidentität an Matrixeinheiten: \(W(b_iq_k)=e_{ik}\). Sind \(j_i\) die in \(J\) dargestellten Zeilen von \(W(w)\), so ist also \(W(\Theta(j))=W(w)\). Damit folgt auch die knapp angegebene Kernformel: \(\Xi(w)=0\) bedeutet \(j\in J^3_0\), also \(w\in K'+Z\); umgekehrt werden beide Summanden annulliert. Die Summe ist nach G6 direkt.
- **Schritt 6c:** Für die Schranke auf ganz \(K^r\) ist wichtig, dass **derselbe** Raum der Dimension höchstens \(g+d\) alle Bilder auffängt. Setze \(b_\lambda=\lambda_0b_1+\lambda_1b_2\). Dann
  \[
  c_\lambda a_i p_k=a_i b_\lambda p_k-a_\lambda(a_i b_0p_k).
  \]
  Der erste Term liegt nach G4/G5 in \(K''\), und \(a_i b_0p_k\in K''\). Damit liegt \(P(c_\lambda a_i p_k)\) in \(P(a_\lambda K'')\). Wegen \(a_i p_k-b_iq_k\in K'\) liegen auch die Bilder der zusätzlichen Erzeuger \(b_iq_k\) in \(P(a_\lambda K'')+P(c_\lambda G)\), wobei \(G\) das gewählte Komplement von \(S\) in \(K'\) ist. Es fällt kein zweites \(d\) an.
- **Schritte 6d–10:** Die Rangbudgets unterscheiden korrekt zwischen \(H\) und \(H_\lambda\). Die gute Richtung kann in \(F\) gewählt werden: Die Ableitungsargumente in Schritt 4 gelten für jede Syzygie, verlangen also nicht, dass die später gewählte Richtung unter der Parameterableitung konstant ist. In Schritt 10 wird die Paarinjektivität jeweils auf Elemente von \(H\) angewandt; dafür reicht \(T\subseteq V_0\) und \(a_iV_0\subseteq H\).

**`s14_steigung_weg.md`, der Reihe nach:**

- **13–14:** Die gemischten Identitäten folgen durch Einsetzen mit \(\lambda_0=1\). In 14c wird zweimal Rang-Nullität angewandt: zuerst auf \(P\circ\delta\) mit Bilddimension höchstens \(q\), dann auf die erste Projektion seines Kerns mit Bilddimension höchstens \(d\) und Kerndimension höchstens \(u\). Das ergibt \(D_S\le q+d+u\).
- **15–16:** Mit der oben präzisierten Untergrenze folgt 15d. In 16b muss \(c_2\) auf \(\Omega\) nicht nullstellenfrei sein: Aus den beiden verschwindenden \(Y\)-Fehlern folgt \(m(h)|_Y=0\) durch 13b. Daher ist \((m(h),0)\in\mathcal D_S\). Ebenso folgt \(w_2(h)|_Y=0\) aus der Paarrelation und \(u_2(h)|_Y=0\), also \(w_2(h)=-\delta(0,w_2(h))\in\mathcal M\).
- **17, Punkte 1–6:** In Punkt 2 identifiziert die erste Projektion den Schnitt mit \(U_S\times0\) injektiv mit einem Unterraum von \(u_\lambda(A_1)\). In Punkt 3 kostet der Übergang von \(A_1\) zu \(A_2\) auch **im Bild** höchstens \(\nu\), denn \(A_1/A_2\) bildet surjektiv auf \(u_\lambda(A_1)/u_\lambda(A_2)\) ab. In Punkt 5 wird nur der äußere Faktor \(c_\lambda\) auf \(\Omega\) gekürzt; außerhalb \(\Omega\) verschwindet die innere Summe ohnehin. Danach greift V6 auf das Paar \((h,\lambda_1h+k)\). Damit sind sowohl die Bildschranke in Punkt 4 als auch der Faktor \(2\dim W'\) in der Schlusszählung gerechtfertigt.
- **18–19:** In 18b darf die zur Abschätzung von \(q\) gewählte gute Richtung \(\mu\) von \(\lambda\) verschieden sein. Das Zertifikat in 19 stimmt auch im Vorzeichen: Die zehn gewichteten Ungleichungszeilen summieren sich zu
  \[
  50s+26R+24\nu-156g-262d.
  \]
  Einsetzen in die angegebene Identität mit DIM1 und DIM2 ergibt genau die behauptete Schranke.
- **20–21:** Nach Weglassen der nichtnegativen Terme bleibt \(15m\le68(5r-24m)\), also \(1647m\le340r\). Beim Körperwechsel wird keine Ranggleichheit zwischen den Körpern vorausgesetzt: Die Längenschranke gilt für das erhaltene Verfahren der Länge \(r'\le r\) und damit für die ursprüngliche Länge \(r\). Erst danach wird ein Verfahren minimaler Länge eingesetzt.

**`s14_yang_plus_one_uebersicht.md`, §§1–3:** Die Rangbrücke hat die benötigte Richtung. In §2.0 und §2.1 sind nach den Einzelwerten \(15\) und \(16\) die nächsten zulässigen Werte \(20\) und \(21\), also beide mindestens \(17\). In §2.2 und §2.3 gilt jeweils \(k\ge2\); die Umrechnungen ergeben \(120k+55\) beziehungsweise \(120k+79\) als Zielwert. In §2.4 ist \(14\) der erste zulässige Wert. Damit sind alle fünf Reste einschließlich der Randwerte erfasst. Die internen Beweise der zitierten Restklassensätze werden für diese Folgerungen nicht benötigt.
