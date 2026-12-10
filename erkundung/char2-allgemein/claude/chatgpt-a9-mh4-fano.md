Außerhalb der Stufen, ungeprüft, kein Status.

# A₉, ρ=3: MH4 in der Nicht-Fano-Blattlage

| Schritt | Schluss ja/nein | Gebrauchte Bedingung |
|---|---|---|
| MF1: gemeinsame Fano-Koordinaten und Blattträger | ja | MH2, FR1–FR3; Nicht-Fano-Blätter als Auftragseingang |
| MF2: feste Nennerkürzung | ja | zwei Orthogonalitäten, gemeinsame Blockzähler und binäre H-Normalen |
| MF3: zwei gemeinsame Punktrelationen | ja | mindestens drei unabhängige H-Normalen außerhalb des Büschels |
| MF4: Ausschluss bei drei verschiedenen Zielen | ja, konditional | vier nichtnullige Punktkoeffizienten, verschiedene T-Werte |
| Nicht-Fano-Eigenschaft der Blätter allein aus FR1–FR3 | nicht hergeleitet | separate Kontrolle nötig, falls nicht als Eingang gegeben |

**hergeleitet (Prosa)** — Ergebnis: Unter der in Teilfrage 1 ausdrücklich genannten Nicht-Fano-Lage der Blätter entfällt MH4. Die beiden Momentgleichungen liefern nach einer Frobenius-Nennerkürzung zwei unabhängige lineare Relationen zwischen den vier Sternpunkten X,B₁,B₂,B₃. Das ist mit drei verschiedenen Sternkanten unverträglich. Die Nicht-Fano-Eigenschaft wird dabei ausdrücklich in der *primalen*, zur Fano-Normalenebene dualen Geometrie verstanden. Sie ist hier ein Auftragseingang, nicht eine neu aus FR3 abgeleitete Aussage. Falls sie lediglich als Vermutung gemeint war, bleibt die unten präzisierte Zusatzlage offen.

## 0. Lesestand

**übernommen (Quelle)** — Repo `Justus42/matmul-rank-n2m`, `main`, Commit [`50e2297196c89f31a77ffefb17c22785e460655a`](https://github.com/Justus42/matmul-rank-n2m/commit/50e2297196c89f31a77ffefb17c22785e460655a). Auftrag `auftrag-chatgpt-a9-mh4-fano.md` zuerst, ganz. Positivliste unter `erkundung/char2-allgemein/claude/`: MH `chatgpt-a9-mehrere-h.md` (ganz, 54b4dbe6), FR `chatgpt-a9-fano-reichweite.md` (FR1–FR3, 584c4a5e), LS `chatgpt-a9-loeschsatz.md` (LS1–LS3, 2ff68f17); `CLAUDE.md` (ganz, 1152cc52). Bei FR wurde auch die unmittelbar folgende Abschnittsüberschrift ausgegeben, nicht dessen Inhalt. Keine weitere oder gesperrte Datei ausgewertet. Frühere Gesprächsinhalte eingeblendet, kein zusätzlicher mathematischer Eingang. Gegenlesestände aus dem Auftrag. Spezielle Lieferform vor allgemeiner PR-Anweisung. Keine Rechnung im Sinne eines Rechenblocks, keine Feldsuche, Profilarbeit, andere Klasse oder Repository-Änderung.

## 1. Teilfrage 1: gemeinsame Blattkoordinaten

**übernommen (Quelle)** — MH/FR/LS: F hat Charakteristik 2. Die kleinste Klasse besitzt die vollständige Außenzerlegung Y=⊕Y_P mit einem Zweierblock X, drei Blättern B_i und zwei Einzelkanten L₄,L₅. Alle fünf Λ gut. Auf den Sternblöcken sind die T-Werte a am X und b_i am B_i; a≠b_i und hier sind die b_i paarweise verschieden. Für jede H gilt Z_H=A_H⊗ν_H, TZ_H=B_H⊗ν_H mit A_H,B_H unabhängig in ker n_H; der lokale Anteil außerhalb H ist s_H C(k_P)/n_H(P), s_H≠0. Die H meiden K und X, k_X≠0. L₄,L₅ meiden X geometrisch (MH mit SR3). Ihre Bildflächen U_i=ker n_i⊗Fν_i sind vollständig auf ihren beiden Einer-Enden getragen und T-invariant. Die vier H und L₄,L₅ sind die sechs Fixpunkte aus MH2. Mindestens drei H außerhalb w=span(n₄,n₅) sind je zu dritt nicht konkurrent. [2] bedeutet koordinatenweises Quadrat.

**hergeleitet (Prosa)** — (MF1) Wähle die Normalenbasis S aus drei normierten Fixvektoren der einen Matrix D_X (FR3), mit n₄,n₅ als ersten beiden Basisvektoren. Es gilt D_X S^[2]=S. In den neuen Koordinaten p=SᵀP im ersten Faktor und g=(S^[2])⁻¹g_alt im letzten Faktor ist das lokalisierte Funktional f_X auf p⊗g gerade pᵀg. Die Blockorthogonalität lautet unverändert (p^[2])ᵀg=0. Alle sechs Fano-Normalen haben nun binäre Koordinaten, die ersten beiden sind e₁,e₂, und die zugehörigen quadrierten Normalen haben dieselben binären Koordinaten im letzten Faktor. Das Büschel w ist n₃=0 in diesen Koordinaten (hier bezeichnet n₃ die dritte *Koordinate*, nicht die Normale der dritten Sternkante). Die H außerhalb w können als n=(u,v,1), u,v∈{0,1}, normiert werden. **Charakteristik 2:** die Frobeniuskoordinaten. Gemeinsame Bedingung: dieselbe Transformation für alle H, Blöcke und Kanten.

**hergeleitet (Prosa)** — Der Punkt X ist nicht primal-Fano: Wäre p_X^[2] proportional zu p_X, würde f_X auf dem ganzen Zweierblock verschwinden, gegen seine Lokalität und Nichtnulligkeit. Für jedes Blatt außerhalb K wäre das dort lokalisierte nichtnullige Funktional f_P auf allen H-Flächen mit n_H(P)≠0 null (Blocktreue, MH1/FR1), ebenso auf U₄,U₅. Meiden wenigstens drei H dieses Blatt, besitzt f_P also fünf gemeinsame Fano-Fixpunkte mit f_X. Unter fünf Fano-Punkten liegen höchstens drei auf einer Geraden; das Rangargument FR2 schließt eine singuläre Matrix aus. Die fünf enthalten einen projektiven Rahmen, daher ist die Matrix von f_P nach FR2 proportional zu D_X. Das widerspricht den verschiedenen lokalen Blockträgern. Somit muss ein Blatt außerhalb K auf mindestens zwei H liegen und wäre als Schnitt zweier Fano-Geraden ein primaler Fano-Punkt. Die in Teilfrage 1 genannte Nicht-Fano-Lage der drei Blätter erzwingt daher **B_i∈K für alle i**. In der beauftragten Lage sind folglich sämtliche vier Sternpunkte von allen H gemieden; keine Division durch einen verschwindenden Nenner. Gemeinsame Bedingung: die fünf Normalen fixieren dieselben beiden Matrizen, nicht je eine Matrix pro H.

**hergeleitet (Prosa)** — (MF2) Setze J={X,B₁,B₂,B₃}. Schreibe p=(p₁,p₂,p₃) für jeden dieser Punkte in der neuen primalen Basis. Wegen f_X(C(k_P))=0 und der Blockorthogonalität ist der letzte Faktor von C(k_P) orthogonal zu p und p^[2]. Da p nicht primal-Fano ist, sind diese beiden Vektoren unabhängig. Also gilt mit einem festen κ_P≠0, der auch die Skalierung n_E(P) aufnimmt,

    C(k_P)=κ_P p⊗(p×p^[2]),
    p×p^[2]=(p₂p₃(p₂+p₃), p₃p₁(p₃+p₁), p₁p₂(p₁+p₂)).

**hergeleitet (Prosa)** — **Charakteristik 2:** die Kreuzproduktzeichen und die quadratischen Faktoren. Für jeden P∈J sind p₁,p₂ nichtnullig. Denn bei p₁=0 würde der nichtnullige Blockvektor in ker e₁⊗Fe₁=U₄ liegen, bei p₂=0 entsprechend in U₅. Beide Bildflächen liegen ausschließlich in ihren jeweiligen Einzelkanten-Endblöcken, die von J disjunkt sind. Dies verbietet die direkte Außenzerlegung. Auch geometrische Zusatzinzidenzen mit den Einzelkantengeraden sind damit erfasst. Es wird nicht angenommen, dass deren vier Enden in K liegen.

**hergeleitet (Prosa)** — Identifiziere Y in diesen Koordinaten mit Matrizen, p⊗g mit p gᵀ. Für n=(u,v,1) außerhalb w betrachte das lineare Funktional F_u(M)=M₁₁+uM₁₃. Es annihiliert U₄ und U₅ (erste Spalte mit erster Koordinate null bzw. nur zweite Spalte), ebenso A⊗n für beliebiges A, da n^[2]=n und u+u=0. Daher liefert F_u(Z_H)=F_u(TZ_H)=0 nach Division durch das gemeinsame s_H genau zwei Summen über J; die beiden Einzelkanten verschwinden vollständig, auch wenn H deren Enden trifft. Schreibe t_P=a am X und t_P=b_i am B_i. Für g=p×p^[2] gilt identisch

    p₁(g₁+u g₃)
      =p₁p₂ [p₃(p₂+p₃)+u p₁(p₁+p₂)]
      =p₁p₂ (p₃+u p₁)(p₃+u p₁+p₂)
      =p₁p₂ n(p)(n(p)+p₂).

**hergeleitet (Prosa)** — Die zweite Gleichheit benutzt u²=u, die dritte v∈{0,1}; beide benutzen **Charakteristik 2**. Weil n(p)≠0 auf J, kürzt sich der gesamte H-Nenner. Mit c_P=κ_P p₁p₂≠0 und dem festen linearen Wechsel σ(n)=(u,v+1,1) folgt:

    Σ_{P∈J} c_P σ(n)(p_P)=0,
    Σ_{P∈J} t_P c_P σ(n)(p_P)=0.                    (MF2)

**hergeleitet (Prosa)** — Dies sind feste Bedingungen an die vier Blockzähler, in denen nur noch die binäre Normale variiert. Der Wechsel σ ist die Einschränkung der invertierbaren linearen Abbildung (n₁,n₂,n₃)↦(n₁,n₂+n₃,n₃) auf n₃=1. Das Kürzen verwendet die tatsächlichen gemeinsamen κ_P, nicht pro H neu gewählte Koeffizienten. Insbesondere wird keine einzelne Spektralgruppe als reiner Tensor vorausgesetzt. Damit liefert Teilfrage 1 eine echte Kopplung mehrerer H und erlaubt Teilfrage 2.

## 2. Teilfrage 2: Rangwiderspruch

**hergeleitet (Prosa)** — (MF3) Nach MH2 gibt es mindestens drei H außerhalb w mit unabhängigen Normalen. Ihre σ-Bilder sind ebenfalls unabhängig. Somit ist ein primaler Vektor, den alle drei σ(n) annihilieren, null. Die beiden MF2-Gleichungen für diese drei H erzwingen gleichzeitig

    Σ_{P∈J} c_P p_P=0,
    Σ_{P∈J} t_P c_P p_P=0.                           (MF3)

**hergeleitet (Prosa)** — (MF4) Beide Koeffizientenvektoren (c_P) und (t_P c_P) sind nichtnullig und unabhängig: eine Proportionalität würde wegen c_P≠0 für alle vier P die Gleichheit sämtlicher t_P erzwingen, insbesondere a=b_i. Die lineare Abbildung F⁴→F³ mit den vier Punktvektoren p_P als Spalten hätte also einen mindestens zweidimensionalen Kern, mithin Rang höchstens zwei. Aber X,B₁,B₂ sind nicht kollinear, weil L₁ und L₂ verschiedene Geraden durch X sind. Ihre drei Punktvektoren sind unabhängig. Widerspruch. Der Schluss gilt für drei oder vier H außerhalb w; die gegebenenfalls fünfte verfügbare H-Richtung auf w braucht man nicht. Die Paarverschiedenheit der b_i ist sogar stärker als nötig: Für den letzten Schritt reicht, dass wenigstens zwei der vier tatsächlich getroffenen Sternblöcke verschiedene T-Werte haben. Gemeinsame Bedingung: dieselben c_P in beiden Momenten und für alle drei unabhängigen σ(n). Keine Addition lokaler, voneinander unabhängiger Ranggewinne.

**offen** — Reichweitengrenze: MF1–MF4 schließen MH4 unter der ausdrücklich im Auftrag genannten Nicht-Fano-Blattlage. FR3 allein sagt dies für Einerblöcke nicht; sein direkter Ganzblocktest betrifft Zweierblöcke. Die Nicht-Fano-Eigenschaft von Sternnormalen allein impliziert nicht diejenige ihrer Blattpunkte. Sollte die Lageaussage im Auftrag erst herzuleiten sein, ist der verbleibende Satz exakt: In der kleinsten Klasse darf kein Blatt ein primaler Fano-Punkt sein, oder MF2–MF3 müssen mit dessen nicht durch p×p^[2] bestimmtem letzten Faktor und möglichen H-Blockanteilen einen Widerspruch liefern. MF1 zeigt bereits, dass ein Blatt außerhalb K auf mindestens zwei H liegen und primal-Fano sein müsste. An einem solchen Punkt ist p×p^[2]=0, weshalb die vorstehende Nennerkürzung nicht unverändert zulässig ist. Kein Ausschluss dieser Zusatzlage beansprucht. Keine andere Klasse untersucht. Unabhängige Gegenlesung insbesondere von MF1 (gemeinsame Fixpunkte), MF2 (Transformation, vollständige Annihilation der Einzelkanten und Nennerkürzung), MF3–MF4 (gemeinsamer Kern) und der Reichweite der Nicht-Fano-Prämisse. Beide Teilfragen für die genannte Lage abgearbeitet; Abbruch am Ziel. Kein Statuswechsel, keine Feldsuche, keine Profilarbeit, keine Repository-Änderung.
