> **OpenRouter-Antwort**
>
> - Modell: openai/gpt-6.2-astra
> - Betreiber: OpenAI (laut OpenRouter)
> - Datum: 08.12.2026, 23:34
> - Batch: Auftrag openrouter:batch-1796766634-QmV6G5REe1XnQszSz3Bg, abgegeben 08.12.2026, 22:50, fertig 08.12.2026, 23:03
> - Eingelesene Dateien: speichert OpenRouter nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 32.113 · Ausgabe 17.557 (davon Denken 13.902) · gesamt 49.670
> - Kosten laut OpenRouter: 0,48 US-$
> - Datenregel: Batch: laut OpenRouter kein Training (Konto-Regel und Betreiber aus provider.only); kein ZDR, 30 Tage gespeichert, USA
> - Denkstufe: high
> - finish_reason: stop

---

Außerhalb der Stufen, ungeprüft, kein Status.

**hergeleitet (Prosa)** — Für Kopien desselben exakten Kerns gibt es ein Gegenbeispiel-Prinzip zu (LR): Ein Rahmen über einer quadratischen Erweiterung \(L/K\), dessen \(x\)- und \(y\)-Etiketten über \(K\) liegen, liefert auf zwei Kopien einen Rahmen über \(K\), selbst wenn der einzelne Kern über \(K\) keinen trägt. Über einem algebraisch abgeschlossenen Körper entfällt dieser Mechanismus: Hat der einzelne Kern keinen Rahmen, eine Summe seiner Kopien aber doch, so müssen die unten definierten Koeffizientenmatrizen jedes solchen Rahmens eine nichtkommutative Algebra erzeugen. Für zwei beliebige exakte Kerne lässt sich außerdem eine einzelne lineare Relation zwischen den gemischten Termen ohne Mehrkosten lokalisieren; ob mehrere überlappende Relationen einen echten Gewinn ermöglichen, bleibt offen.

### 1. Die Rangkosten in den ursprünglichen Faktoren messen

**übernommen (Quelle)** — Aus `begleitdatei-konik-rahmen.md` §§2–4 verwende ich die Bilanz \(r+\ell=6m+\Delta_A\), \(\Delta_A\geq0\), sowie die Äquivalenz zwischen Verfahren mit \(\Delta_A=0\) und Rahmen. Entscheidend ist dabei die Rückrichtung aus `claude/fable-rang-zwei-kosten.md` §§1.3–1.4: Die an \(W_y\) gebundene Zeile lässt sich zu einem ursprünglichen Faktor \(C_s\) heben, und die volle Biorthogonalität gibt die Tensoridentität. Die Basisfassung steht auch in `claudecode-kern-24-f4.md` §1. Für **echte** Blocksummen verwende ich die getrennte Einbettung der Gruppen aus `chatgpt-rahmen-lokalisierung.md` §§1–2 und die Fassung von (LR) mit erlaubter Neuetikettierung aus dessen §4.

**hergeleitet (Prosa)** — Ziehe vom Multiplikationstensor die vorgeschriebenen Rang-zwei-Terme ab und nenne den Rest \(F\). Schreibe \(b_s=\operatorname{vec}B_s\in K^{2m}\), \(c_s=\operatorname{vec}C_s\in K^{3m}\). Für jedes benutzte Etikett \(\lambda=(x,y)\) fixiere einen Repräsentanten \(\alpha_\lambda=xy\in K^{3\times2}\), mit \(x\) als Spalte und \(y\) als Zeile. Ein Rahmen liefert durch Zusammenfassen gleicher Etiketten
\[
 F=\sum_\lambda \alpha_\lambda\otimes H_\lambda,\qquad
 H_\lambda\in K^{2m\times3m},\qquad
 \sum_\lambda\operatorname{rk}_K H_\lambda=n,\qquad n=6m-2\ell. \tag{1}
\]
Hier ist \(H_\lambda\) die Summe der entsprechend skalierten Matrizen \(b_sc_s^{\mathsf T}\), **nicht** der Projektor zum Etikett in Rahmenkoordinaten. Die Rangsumme ist zunächst höchstens \(n\). Wäre sie kleiner, gäbe eine Rangfaktorisierung aller \(H_\lambda\) ein Verfahren mit denselben \(\ell\) Kerntermen und weniger als \(n\) Rang-eins-Termen, entgegen der Bilanz. Umgekehrt gibt jede Darstellung (1) durch Rangfaktorisierung ein Verfahren mit \(\Delta_A=0\), also einen Rahmen mit genau diesem Kern. So geht die Konikbindung (ii) nicht verloren: Man lässt sie nicht bei projizierten Zeilen fallen, sondern gewinnt sie aus der exakten lokalen Tensoridentität **und** der minimalen Rangsumme zurück.

### 2. Kopien eines Kerns: Einfache Unterquotienten erben Rahmen

**hergeleitet (Prosa)** — Fixiere einen Kern mit Rest \(F_0\), Breite \(m_0\) und Budget \(n_0=6m_0-2\ell_0\). Auf \(k\) Kopien sind die beiden letzten Faktoren nach lokalen Koordinaten und Kopienindex geordnet. Damit hat jedes \(H_\lambda\) aus (1) die Form einer \(2m_0\times3m_0\)-Tafel von Matrizen \(H_{\lambda,pq}\in M_k(K)\). Die Tensoridentität lautet eintragsweise
\[
 \sum_\lambda (\alpha_\lambda)_{ab}\,H_{\lambda,pq}
       =(F_0)_{ab,pq}\,I_k . \tag{2}
\]
Sei \(\mathcal A\subseteq M_k(K)\) die von sämtlichen \(H_{\lambda,pq}\) und der Eins erzeugte Algebra. Sie gehört zum **vorgelegten Rahmen**, nicht zum Kern allein. Ein simultaner Basiswechsel im Kopienraum konjugiert sie lediglich.

**hergeleitet (Prosa)** — **Unterquotientenkriterium.** Wähle eine Kompositionsreihe des Kopienraums als \(\mathcal A\)-Modul,
\[
 0=E_0\subset E_1\subset\cdots\subset E_h=K^k,\qquad
 k_j=\dim_K(E_j/E_{j-1}).
\]
Dann tragen für **jedes** \(j\) bereits \(k_j\) Kopien des Kerns einen Rahmen über \(K\). Insbesondere genügt ein einziger eindimensionaler einfacher Unterquotient, um einen Rahmen auf dem einzelnen Kern zu erhalten. Es ist kein invariantes Komplement erforderlich.

**hergeleitet (Prosa)** — Der Grund ist eine Rangungleichung in der richtigen Richtung. Auf dem \(j\)-ten Unterquotienten induzieren die Einträge \(H_{\lambda,pq}\) eine Tafel \(H_\lambda^{[j]}\); nach (2) stellt sie den Rest auf \(k_j\) Kopien dar. In einer an die Reihe angepassten Basis ist die ganze rechteckige Matrix \(H_\lambda\), nach Kopienschichten geordnet, blockoberdreieckig. Daher gilt
\[
 \operatorname{rk} H_\lambda\ \geq\
       \sum_j\operatorname{rk} H_\lambda^{[j]}.
\]
Man kann dafür in jedem Diagonalblock einen nichtverschwindenden Minor maximaler Größe wählen; der zusammengesetzte Minor hat als Determinante deren Produkt. Andererseits verlangt die Bilanz auf der \(j\)-ten Schicht mindestens \(k_jn_0\) Ränge. Folglich
\[
 kn_0=\sum_\lambda\operatorname{rk}H_\lambda
 \ \geq\ \sum_j\sum_\lambda\operatorname{rk}H_\lambda^{[j]}
 \ \geq\ \sum_j k_jn_0=kn_0.
\]
Jede Schicht erreicht ihr Budget. Das Argument benutzt weder eine Division durch \(k\) noch eine Annahme an \(|K|\); es gilt insbesondere in Charakteristik \(2\).

**hergeleitet (Prosa)** — Ist \(k>1\) die kleinste Kopienzahl mit Rahmen, so muss \(\mathcal A\) auf \(K^k\) irreduzibel wirken: Jede echte invariante Schicht würde eine kleinere positive Kopienzahl liefern. Für \(k=2\) heißt das konkret: Eine gemeinsame invariante \(K\)-Gerade aller \(H_{\lambda,pq}\) schließt den Gewinn gegenüber dem einzelnen Kern aus. Über algebraisch abgeschlossenem \(K\) haben kommutierende Matrizen einen gemeinsamen Eigenvektor – man kann sukzessive auf einen gemeinsamen Eigenraum einschränken. Damit ist ein kommutativer Koeffizientenansatz dort für einen Gewinn auf Kopien ausgeschlossen, unabhängig davon, wie viele Etiketten er benutzt.

### 3. Wann Körpererweiterung tatsächlich als Mischung wirkt

**hergeleitet (Prosa)** — Zum kommutativen Fall gibt es auch die Gegenrichtung. Sei \(L/K\) endlich vom Grad \(k\), und habe der einzelne Kern über \(L\) eine Darstellung (1) mit \(n_0\) Rängen und mit \(\alpha_\lambda\) über \(K\). Ersetze jeden Eintrag \(a\) der Tafeln \(H_\lambda\) durch die \(k\times k\)-Matrix der Multiplikation mit \(a\) auf \(L\). Da die Etiketten über \(K\) liegen, ergibt sich exakt (2). Eine \(L\)-Matrix vom Rang \(r\) hat als \(K\)-lineare Abbildung Rang \(kr\); die neue Rangsumme ist also \(kn_0\). Das ist ein Rahmen über \(K\) auf \(k\) Kopien, und seine Koeffizientenmatrizen kommutieren. Bei \(k=2\) ist dies unmittelbar die in (LR) gefragte Summe zweier Kerne. Die Rationalität der **beiden projektiven Etiketten** ist wesentlich: Bei einem nicht über \(K\) definierten \(\alpha_\lambda\) wird dessen Koeffizient selbst zu einer Matrix im Kopienindex, statt ein zulässiger skalarer erster Faktor zu bleiben.

**hergeleitet (Prosa)** — Umgekehrt nehme man einen Kopienrahmen mit kommutativer \(\mathcal A\). Auf einem einfachen Unterquotienten wirkt \(\mathcal A\) durch einen endlichen Erweiterungskörper \(L\) von \(K\): Für einen von null verschiedenen Vektor ist die Abbildung \(a\mapsto av\) surjektiv, ihr Kern ein maximales Ideal, und der Quotient ist der einfache Modul selbst. Auf dieser Schicht sind die \(H_{\lambda,pq}^{[j]}\) also Multiplikationen mit Skalaren aus \(L\). Die Ranggleichheit aus §2, geteilt als **Ganzzahlgleichheit** durch \([L:K]\), gibt eine Darstellung des einzelnen Rests über \(L\) mit Rangsumme \(n_0\) und denselben \(K\)-Etiketten. Damit beschreibt Erweiterung des Koeffizientenkörpers den kommutativen Kopienmechanismus in beiden Richtungen.

**offen** — Ein echter Gegenzeuge zu (LR) nach diesem Prinzip braucht zwei verschiedene Aussagen über denselben exakten Kern: **keinen** Rahmen über \(K\), auch nicht mit anderen Etiketten, und einen Rahmen über \(L\) mit \(K\)-rationalen Etiketten. Ein solcher Kern liegt hier nicht vor. Größeres \(|K|\) allein besagt nichts über diese Lücke. Für eine geometrische Verletzung von \(K_0\) ist die Einschränkung noch schärfer: Ist schon \(\ell_0>m_0\), dann wäre der vorausgesetzte Rahmen über \(L\) selbst bereits die Verletzung über \(L\). Restriktion der Skalare erklärt, wie sie auf eine Blocksumme über \(K\) übergehen könnte, nicht, warum sie über \(L\) existiert.

### 4. Zwei verschiedene Kerne: Eine isolierte Relation spart keinen Rang

**hergeleitet (Prosa)** — Hier braucht man keine identischen Kopien. Betrachte die einzelnen Terme eines globalen Rahmens, vor dem Zusammenfassen in (1), und schreibe \(b_s=(b_{s1},b_{s2})\), \(c_s=(c_{s1},c_{s2})\). Für den Kreuzanteil setze
\[
 z_s=\bigl(b_{s1}c_{s2}^{\mathsf T},\,b_{s2}c_{s1}^{\mathsf T}\bigr).
\]
Weil der Rest einer echten Blocksumme in den beiden letzten Faktoren blockdiagonal ist, gilt \(\sum_s\alpha_s\otimes z_s=0\). Terme mit \(z_s=0\) kosten diagonal höchstens einen Rang. Betrachte nun ein Paket \(J\) mit \(z_s\ne0\), dessen Kreuzsumme für sich verschwindet und dessen Liste \((\alpha_s)_{s\in J}\), **mit Wiederholungen gezählt**, nur eine unabhängige lineare Relation hat. Dann lassen sich die beiden Diagonalbeiträge dieses Pakets mit zusammen höchstens \(|J|\) lokalen Rang-eins-Termen darstellen.

**hergeleitet (Prosa)** — In der Tat sei \((a_s)\) ein Erzeuger des Relationenraums. In jeder Koordinate der Kreuzsumme stehen die Koeffizienten in dieser einen Relation. Daher gibt es feste Matrizen \(U,V\) mit
\[
 b_{s1}c_{s2}^{\mathsf T}=a_sU,\qquad
 b_{s2}c_{s1}^{\mathsf T}=a_sV \qquad(s\in J).
\]
Alle \(a_s\) sind ungleich null. Verschwindet \(U\) oder \(V\), hat jeder Term höchstens einen nichtverschwindenden Diagonalbeitrag und ist einzeln zum Preis eins zu ersetzen. Sind beide ungleich null, fixieren Bild und Zeilenraum dieser zwei Rang-eins-Matrizen **alle vier** lokalen Faktorrichtungen. In Gruppe \(i\) hat die Summe der Diagonalbeiträge somit die Form
\[
 D_i\otimes b_i\otimes c_i,\qquad
 D_i=\sum_{s\in J}t_{si}\alpha_s\in K^{3\times2}.
\]
Ihr lokaler Preis ist genau \(\operatorname{rk}D_i\): Eine Rangzerlegung von \(D_i\) reicht aus; Kontraktion gegen Funktionale mit Wert eins auf \(b_i,c_i\) gibt die umgekehrte Schranke. Die neuen Etiketten müssen nicht in der alten Liste stehen. Für \(|J|\geq4\) ist der Gesamtpreis also höchstens \(2+2\leq |J|\).

**hergeleitet (Prosa)** — Auch kürzere Relationen geben keinen Gewinn. Zwei beteiligte \(\alpha_s\) sind proportional, sodass beide \(D_i\) Rang höchstens eins haben. Bei drei beteiligten \(\alpha_s\) ist eine nichttriviale Kombination der ersten beiden mit beiden Koeffizienten ungleich null wieder vom Rang eins. Zwei unabhängige Rang-eins-Matrizen mit verschiedenen linken **und** verschiedenen rechten Richtungen hätten bei einer solchen Kombination Rang zwei. Alle drei teilen daher eine Faktorrichtung; wieder haben beide \(D_i\) Rang höchstens eins. Diese Reparatur ist charakteristikfrei und braucht keine zusätzlichen Punkte des Körpers.

**hergeleitet (Prosa)** — **Konsequenz für (LR).** Zerfallen die gemischten Terme in getrennt kreuzsummenfreie Pakete mit jeweils nur einer unabhängigen Relation, dann gilt (LR) für den vorgelegten Rahmen. Nach der Reparatur ist jede lokale Tensoridentität erfüllt, und die Summe der lokalen Kosten ist höchstens \(n_1+n_2\). Da jede lokale Identität mindestens \(n_i\) kostet, sind beide Budgets exakt, also gilt lokal auch (ii). Dies unterscheidet die Aussage vom Projektionsfehler in `chatgpt-rahmen-lokalisierung.md` §§2–4: Selbst wenn unveränderte Projektoren zu teuer sind, kann eine einzelne Relation die Mehrkosten nicht gegen die erlaubte Neuetikettierung verteidigen.

**offen** — **Fehlende Aussage und Abbruch.** Für beliebige Summanden bleibt der Fall, dass in \(\sum_s\alpha_s\otimes z_s=0\) mehrere Relationen dieselben Terme benutzen. Dann müssen die beiden Kreuzmatrizen nicht mehr je in einer festen Richtung liegen; gerade der Schluss auf \(D_i\otimes b_i\otimes c_i\) entfällt. Benötigt wird entweder eine rangbudgettreue Ersetzung der **gesamten** Diagonalbeiträge solcher überlappenden Pakete unter Benutzung der exakten Kerne, oder ein Kernpaar, für das jede lokale Darstellung (1) in mindestens einer Gruppe ihr Budget überschreitet. Bei identischen Kopien kann man die Suche nach dem zweiten Fall auf irreduzible Koeffizientenalgebren bei minimaler Kopienzahl beschränken; Irreduzibilität allein schließt einen anders etikettierten lokalen Rahmen nicht aus. Damit schließt Teilfrage 1 nicht. Auf den angebauten Kern \(m=24,\ell=25\) und seinen sechsdimensionalen Rest übertrage ich keines der Kriterien; eine Rechnung wurde nicht durchgeführt.
