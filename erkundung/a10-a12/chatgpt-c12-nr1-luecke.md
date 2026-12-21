# C₁₂ Nr. 1: Momentenschritt A1d bei \(L_0\ne L\)

OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Repo nur gelesen. Ein Ansatz: den Moment ausschließlich mit der von den Quellen gelieferten q-Relation auswerten.

| Aussage | Belegart | Reichweite |
|---|---|---|
| Der Übergang von der q- zur p-Relation in `chatgpt-c12-l0-reste.md` §3 ist nicht hergeleitet. | hergeleitet | Die frühere Behauptung einer gemeinsamen gestapelten Relation wird zurückgezogen. |
| Für \(L_0\ne L\) mit höchstens zwei tatsächlich aktiven Rahmen auf dem Momententräger trägt der Widerspruch. | hergeleitet / nachgerechnet | Nr. 1, zwei Einzelatome, Grad 1; nur der genuine q-Moment wird benutzt. |
| Offen bleiben bei \(L_0\ne L\) genau im hier betrachteten Ansatz die Konfigurationen mit drei tatsächlich aktiven Rahmen; alle drei aggregierten q-Gewichte müssen nichtnull sein. | hergeleitet / nachgerechnet | Notwendiger Rest, keine Behauptung, dass ein solcher Rahmenverbund vollständig hebbar ist. |
| Verschiedene Nullfarben bei Grad 1 fallen auch für \(L_0\ne L\). | hergeleitet / nachgerechnet | Die Dreierlisten kommen ausschließlich bei gleicher Nullfarbe vor. |
| Der bisherige Beweis für \(L_0=L\) und die Gradsenkung bei gleicher Nullfarbe werden nicht zurückgezogen. | übernommen | Helium A1c/A1e; die Gradsenkung allein schließt die offene Dreirahmenlage nicht aus. |

## 1. Was der Moment wirklich liefert

**Übernommen.** `erkundung/a10-a12/antigravity-c12-reste.md` §5.2 und Präzisierung vor §2, sowie `codex-astra-e11-c12-f2.md` §§2,6: \(a_iF\in Z^\perp\) mit \(Z_4\subset Z\), \(F/\lambda\in Z_4^\perp\), \(Z_4=\langle (a\times b)_j h:h\in H\rangle\). Momententräger: mindestens vier verschiedene geordnete Rahmen auf einer binären Geraden \(L_0\). Die dortigen linken Rang-zwei-Faktoren haben dieselbe nichtnullige rohe Normale \(N\). \(J=HP_1\) im Profil Nr. 1. Nach `chatgpt-c12-l0-reste.md` §§1,3 sind die skalierten Normalen auf der Geraden \(\kappa \lambda_t^{-2}N\), \(\kappa\ne0\) allen Stellen gemeinsam.

**Hergeleitet.** Paarung von \(a_i F\) mit den drei Normalenspalten gibt nach Auswahl einer nichtnulligen Normalkoordinate
\[
  \sum_{t\in\operatorname{supp}F}
       F_t\lambda_t^{-2}a_{ti}h_t=0
       \qquad(h\in H,\ i=0,1,2).
\]
Da die \(a_i h\) ganz \(J\) spannen, folgt \(\sum_t c_t q_t=0\) für \(c_t=F_t\lambda_t^{-2}\), nichtnull auf dem Träger. Das ist der erste, gültige Teil von `chatgpt-c12-l0-reste.md` §3.

**Hergeleitet.** Der nachfolgende Satz „durch den Wechsel zur p-Auswertung derselben rechten Koordinaten“ ist keine lineare Folgerung. Setze \(J=\operatorname{im}Q\) und \(p(y)=\pi(Q(y))\) wie in `chatgpt-c12-l0-reste.md` §1. Gezeigt wurde \(c\perp J\), benötigt würde zusätzlich \(c\perp\pi(J)\). Die Identität \(p(y)=\pi(Q(y))\) impliziert nicht, dass \(\pi^*c\) \(J\) annulliert. Auch \(F/\lambda\perp Z_4\) liefert eine weitere Paarung mit H-Spalten, nicht ohne einen zusätzlichen Schritt Orthogonalität gegen \(\pi(J)\). Insbesondere darf im C₁₂-Profil \(Z_4\) nicht mit \(Z\) identifiziert werden (\(\dim Z_4=12,\dim Z=13\), Heliums Präzisierung vor §2).

**Hergeleitet.** Die Rohskalierung schließt diese Lücke nicht. In der q-Relation genügt ein Nichtnullfaktor pro Stelle (in der Rohdarstellung ein gemeinsamer innerer Basiswechsel und stellenweise Skalare). Er lässt sich in \(c_t\) aufnehmen. Für einen **gestapelten** Schluss müsste dagegen derselbe Koeffizient gelten. Wenn man die Konvention \(q_t=\lambda_t^{-1}q_t^*, p_t=\lambda_t p_t^*\) aus `chatgpt-c12-l0-reste.md` §1 liest, ist die Gleichheit roher Gewichte aus den zwei getrennten skalierten Summen nicht einmal formal gegeben: Sie wären \(c_t\lambda_t^{-1}\) bzw. \(c_t\lambda_t\). In der physischen gemeinsamen Skalierung von `chatgpt-c12-atomreste.md` §0 ist weiterhin die zweite Summengleichung erst zu beweisen. Keine der beiden Konventionen ersetzt sie.

## 2. Exakter Test und der kleinere Ausschluss

**Übernommen.** `chatgpt-c12-atomreste.md` §1, Gegenlese `antigravity-gegenlesung-c12-lift-atome.md` A1b–A1d: Auf \(L_0\ne L\) projizieren inaktive Produkte zu null; pro kompatiblem aktivem Rahmen \(\sigma\) gibt es genau ein mögliches projiziertes Rohpaar \((q^0_\sigma,p^0_\sigma)\). Die sechs lokalen Labelräume \(G_\sigma\) sind direkt und liegen auf einer solchen Geraden in \(\ker M\) der Dimension drei. Ein inaktives Produkt liefert ein Nichtnullelement von \(G_\sigma\); zwei verschiedene aktive Hebungen desselben Rahmens liefern über die Differenz ebenfalls ein Nichtnullelement. Dieser Schritt benutzt die Eindeutigkeit des projizierten Paars und die Nichtwiederholung von Produkten, nicht die angefochtene Momentenrelation.

**Nachgerechnet.** Der ZIP-Prüfer ergänzt das unveränderte Kandidatenmodell von `erkundung/a10-a12/chatgpt-c12-atomreste/zwei.cpp` um die direkte Rechnung aller Minoren in \(\mathbf F_2[z]\) für \(v_\sigma(z)=q^0_\sigma+zp^0_\sigma\). Kein Ausweichen auf eine Körperprobe. Es sind 648 Listen an Geraden aus 216 Treffern; das sind keine 648 geometrisch verschiedenen Geraden. 72 Listen haben einen Rahmen, 360 haben zwei, 216 haben drei. In allen 216 Dreierlisten ist der Rang genau zwei; jedes der insgesamt 1.008 getesteten Paare ist unabhängig. Die Aufteilung nach Nullfarben ist zusätzlich: bei verschiedenen Nullfarben 72 Einer-, 144 Zweier- und **keine** Dreierlisten; bei gleicher Nullfarbe keine Einer-, 216 Zweier- und alle 216 Dreierlisten. Damit bestätigt die exakte Rechnung Heliums Befund A1d und lokalisiert ihn auf gleiche Nullfarbe. Die ausgegebene alte Zeile `rank 0` ist ein unbenutzter Zähler aus `zwei.cpp`, nicht der geprüfte Feldrang. Der separat geprüfte dortige Beispielvektor hat \(q\)-Summe \((z,0,2z^2)\) und \(p\)-Summe \((1,0,2z)\), beide nichtnull (2 benennt die zweite binäre Labelrichtung, nicht den Skalar 2). Die kombinierte Summe verschwindet. Das Beispiel ist kein vollständiger Brent-Zeuge.

**Hergeleitet.** Pro Rahmen fasse nach Auswertung und Projektion der q-Relation die Gewichte der aktiven Produkte zu \(u_\sigma\) zusammen, wobei der Nichtnull-Rohfaktor einbezogen ist. Ein einziges aktives Produkt hat \(u_\sigma\ne0\); die Inaktiven projizieren zu null. Es folgt
\[
                    \sum_\sigma u_\sigma\,v_\sigma(z)=0.
\]
Bei höchstens zwei tatsächlich aktiven Rahmen zwingt die genaue Unabhängigkeit \(u_\sigma=0\) für alle. Jeder Rahmen auf dem Momententräger ist dann entweder durch ein inaktives Produkt vertreten oder hat mindestens zwei aktive Hebungen. Aus jeder der mindestens vier Rahmenrichtungen folgt damit ein Nichtnullelement in einem eigenen \(G_\sigma\subseteq\ker M\), Widerspruch. Insbesondere fällt bei Grad 1 der ganze Teilfall mit verschiedenen Nullfarben: Es gibt dort nach obiger Aufteilung höchstens zwei Kandidatenrahmen auf einer Geraden. Derselbe Schluss gilt, wenn alle drei aggregierten Gewichte null sind. Im verbleibenden Dreierfall ist der Kern der drei \(v_\sigma(z)\) eindimensional und wegen paarweiser Unabhängigkeit hat jeder Nichtnull-Kernvektor alle drei Koordinaten nichtnull.

**Hergeleitet.** Gibt es \(r\in\{4,5,6\}\) verschiedene Rahmen im Momententräger, müssen mindestens \(r-3\) davon mit jeweils **genau einem aktiven Produkt und keinem inaktiven Produkt des Trägers** vertreten sein: Die anderen Rahmen verbrauchen jeweils eine unabhängige Dimension in \(\ker M\). Das ist eine notwendige Bedingung, kein Ausschluss des Dreierfalls.

## 3. Abbruch und Rücknahme

**Hergeleitet.** Ich ziehe den angekündigten Ausschluss in `chatgpt-c12-atomreste.md` §1 für **Nr. 1, zwei Einzelatome gleicher Nullfarbe, Grad 1, \(L_0\ne L\), drei aktive Rahmen mit nichtnulligen aggregierten Gewichten** zurück. Für gleiche Nullfarbe bleibt die Reduktion aus §1 bzw. Helium A1e erhalten, landet aber gegebenenfalls genau in diesem Rest. Der \(L_0=L\)-Teil der Gegenlese (A1c/A1d) ist unberührt. Für verschiedene Nullfarben in höherem Grad wurde hier nichts geprüft. Die zusätzliche gemeinsame p-Relation beziehungsweise eine andere Unvereinbarkeit der drei verbleibenden Rahmen mit den vollen Brent-Daten ist durch diesen einen Ansatz nicht hergeleitet.

**Nachrechnung.** ZIP entpacken und `./run.sh` ausführen; `ausgabe.txt` enthält den Lauf. C++17 und Python 3, keine Zusatzbibliotheken. Es wurde ausschließlich Nr. 1 behandelt.

