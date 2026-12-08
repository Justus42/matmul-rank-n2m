Außerhalb der Stufen, ungeprüft, kein Status.

# Notiz: Übertragung der Werkzeuge aus ⟨3,2,m⟩ auf ⟨4,2,5⟩ (ChatGPT, 08.12.2026)

Antwort von ChatGPT im Chat auf die Frage von Justus, ob sich Werkzeuge aus der Arbeit an ⟨3,2,m⟩ (quadratische Relationen, Relationsrang, quadratische Rückkehr) auf die alten Restfälle zu ⟨4,2,5⟩ übertragen lassen. Von Justus übergeben, unten unverändert. Abgelegt als Merkposten für eine spätere Arbeit an ⟨4,2,m⟩, nicht als Auftrag.

**offen** — Nicht gegengelesen, nichts nachgerechnet, auch nicht das GF(17)-Modell. Bezug: die alten Restfälle in `erkundung/s10-06-n4-laenge-6m1.md`. Lesestand von ChatGPT: `main` bei `24ee9c0`.

**übernommen (Quelle)** — Kurzfassung:
- ⟨4,2,4⟩ als Gegenprobe: Das Relationsargument schließt Fall 4‑3 kurz aus, Fall 4‑4 nicht.
- ⟨4,2,5⟩, Fall 5‑6: Der Zweig mit dim D = 1 ist ausgeschlossen; übrig bleibt D = 0.
- ⟨4,2,5⟩, Fall 5‑7: dim D = 1 ist erzwungen; die drei quadratischen Relationen kehren nach W zurück, nicht nur nach J. Ein Diagonalmodell über GF(17) zeigt, dass das allein die Modulstabilität nicht erzwingt.
- Empfehlung von ChatGPT: ⟨4,2,5⟩ nicht breit aufmachen; wenn, dann gezielt Fall 5‑7 mit der Frage, welche Brent-Identität W stärker bindet.

---

## Antwort von ChatGPT (unverändert)

Ja, ich gehe die alten 425-Restfälle gegen die neueren 32m-Lemmata durch. Den besten Kandidaten teste ich an der bekannten 424-Gegenprobe, bevor ich ihn auf 425 anwende.
Der Transfer greift schon enger als die alte Zählung: Im 425-Fall 5‑6 lässt sich der Zweig mit eindimensionalem gemeinsamem Kern ausschließen. Für 5‑7 prüfe ich gerade die Grenze: Erzwingen die neuen Relationen schon Modulstabilität, oder fehlt dafür noch eine Brent-Bedingung?
Ja. Aus 32m lässt sich die Arbeit mit quadratischen Relationen auf 425 übertragen. Sie schließt einen echten Teilzweig, aber noch keinen der sieben Hauptfälle vollständig. Gelesen habe ich auf main bei 24ee9c0 (https://github.com/Justus42/matmul-rank-n2m/commit/24ee9c0232543999717041fbfffe88213bee515d), insbesondere die alten Restfälle (https://github.com/Justus42/matmul-rank-n2m/blob/24ee9c0232543999717041fbfffe88213bee515d/erkundung/s10-06-n4-laenge-6m1.md) und die neueren 32m-Arbeiten zum Relationsrang und zur quadratischen Rückkehr. Der Transfer benutzt die Struktur dieser Beweise, nicht den Endsatz 63/13.
- 424 als Gegenprobe: Das Relationsargument schließt 4‑3 auf kurzem Weg aus. Es schließt 4‑4 nicht; dort ist die alte Hürde tatsächlich noch da.
- 425, Fall 5‑6: Der Zweig mit eindimensionalem gemeinsamem Kern D ist ausgeschlossen. Nach der alten Dimensionsschranke bleibt in diesem Fall also D=0.
- 425, Fall 5‑7: Hier ist dim D=1 schon erzwungen. Für einen Erzeuger w spannen w und die drei aᵢw einen Viererraum W auf. Die sechs quadratischen Produkte aᵢaⱼw haben modulo J genau Rang 3. Noch besser: Jede ihrer drei Relationen kehrt nach W zurück, nicht bloß nach J. Das ist der brauchbare Teil der 32m-Rückkehridee.
Die Grenze habe ich exakt getestet: Über GF(17) gibt es ein 31-Koordinaten-Diagonalmodell mit den Rängen (ρ, rk L, rk H)=(4,6,9), dim D=1 und sogar der direkten Ergänzung K″ ⊕ b₀K′. Trotzdem wächst dim JP₂=20 auf dim JP₃=26. Das ist keine 31-Term-Zerlegung; es zeigt, dass selbst dieses stärkere Relationspaket die Modulstabilität ohne weitere Brent-Identitäten nicht erzwingt.

Meine Empfehlung: 425 nicht breit aufmachen. Wenn ihr eine kurze Gegenlese investiert, dann in 5‑7: Dort kann man jetzt gezielt fragen, welche Brent-Identität den echten Viererraum W stärker bindet als das Diagonalmodell. Das ist deutlich konkreter als die alte Frage, ob ganz K″ stabil sein muss. Der Befund ist Prosa, nicht in Lean und noch nicht unabhängig gegengelesen.
Beweiskern für die Gegenlese

Sei V der Raum der drei Richtungen, B das Bild von Sym²V → K′/J, p ↦ [p(a)w], und R der Kern dieser Abbildung. Setze b=dim B und s=dim ker(V⊗R → Sym³V), also die Zahl der linearen Syzygien zwischen den quadratischen Relationen. Auf W hat Yangs Koszul-Abbildung H exakt Rang 8−s: Vor der Quotientierung ist ihr Bild der achtdimensionale Kern der Multiplikation V⊗Sym²V → Sym³V; beim Übergang zu B gehen genau die s Syzygien verloren. So liefert 424, Fall 4‑3, b=5 und s=0 und damit Rang 8 statt der geforderten 7.

Für 425 mit dim D=1 schreibe J=W⊕Ke. Bei rk L=6 hat die Abbildung v ↦ [v(a)e] modulo B Rang 6−b. Der zusätzliche Koszul-Anteil hat dort Rang 2 bei 6−b=1 und Rang 3 bei 6−b≥2. Damit:
- b=5 ergäbe rk H≥8+2; b=4 ergäbe rk H≥7+3, weil zwei unabhängige Quadriken höchstens eine lineare Syzygie haben.
- Bei b=6 müsste der zusätzliche Anteil Rang 1 haben. Das ist unmöglich: Seine drei kubischen Komponenten erfüllen die Koszul-Relation mit den drei unabhängigen Variablen als Koeffizienten. Wären sie alle skalare Vielfache einer einzigen nichtnulligen Kubik, müssten alle drei Skalare null sein.
- Übrig bleibt b=3 mit s=2. Die drei Quadriken haben keinen gemeinsamen Faktor: Sonst wäre R=ℓV und s=3. Zwei unabhängige lineare Syzygien bleiben auf einer generischen projektiven Geraden ohne Basispunkte unabhängig. Dort können die drei binären Quadriken nicht linear abhängig sein: Zwei unabhängige teilerfreie binäre Quadriken haben keine lineare Syzygie. Also hat Multiplikation mit einer generischen Richtung modulo R Rang 3. Die e-Spalte liefert eine vierte Dimension außerhalb B. Das widerspricht ρ=3 in 5‑6. Als Rechenkontrolle hatten auch alle 176 dreidimensionalen binären Relationsräume mit s=2 diesen generischen Rang, geprüft über GF(4).
Für 5‑7: Projiziere p(a)w∈J auf Ke und nenne seinen Koeffizienten τ(p). Wendet man eine lineare Syzygie auf w an und reduziert modulo J und B, muss die zugehörige Linearkombination der τ(p) verschwinden, weil v ↦ [v(a)e] modulo B injektiv ist. Wäre τ≠0, lägen beide Syzygien in denselben zwei Komponenten. Dort sind sie über dem Funktionenkörper proportional, ein Widerspruch. Daher τ=0 und R(a)w⊆W. Insbesondere hat der Raum W·P₃ Dimension höchstens 10: Von den zehn homogenen Kubiken reduzieren sieben über V·R zu niedrigerem Grad.
Das GF(17)-Gegenmodell zum Nachrechnen: Für die ersten 17 Koordinaten nimm die Punkte (t,t²,t³) für alle t∈GF(17). Für die übrigen 14 nimm 0, eᵢ, 2eᵢ, eᵢ+eⱼ (i<j), 3eᵢ und 4e₁. Die aᵢ sind die drei Koordinatenfunktionen. Sei w der Indikator der ersten 17 Stellen und e der Indikator der übrigen 14. Setze J=⟨w,a₁w,a₂w,a₃w,e⟩, K′=JP₁ und K″=JP₂. Für b₀ nimm vorne t¹⁰ und hinten 0 auf den ersten zehn Punkten, 1 auf den letzten vier. Exakte Gaußrechnung ergibt (dim JP₁, dim JP₂, dim JP₃)=(11,20,26) und dim(K″+b₀K′)=31. Das ist die Negativkontrolle für die Stabilitätsfrage, kein Gegenbeispiel zur 425-Rangschranke.