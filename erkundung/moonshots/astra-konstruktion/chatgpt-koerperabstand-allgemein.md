Außerhalb der Stufen, ungeprüft, kein Status.

# Körperabstand für ⟨n,2,m⟩ über F_q und Übertragung auf p ≥ 2

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| Für n ≥ 5: R_{F_q}(⟨n,2,m⟩) ≥ ⌈(n+2+c_n(q))m⌉, mit c_n(q) = [(n−3)/(n−1)] [(q^{n−2}−1)/(q^n−1)]. | hergeleitet | Unabhängige Gegenlesung und Neuheitsabgleich; keine Aussage über Optimalität. |
| Für n=4: Die Buchung auf ρ allein reicht nicht. Eine getrennte Produktrechnung mit zwei Maximalrangpartnern liefert c₄(q)=4/[27(q²+q)−1]. | hergeleitet, einschließlich der Nachrechnung des schon zuvor vorgeschlagenen Zwei-Partner-Schritts | Gegenlesung dieses Schritts und des Viererzweigs. |
| Für alle p≥2 und n≥4 bleibt c_n(q) als Zuschlag über n+p erhalten. Nach Vertauschen der festen Dimensionen kann man c_{max(n,p)}(q) nehmen. | hergeleitet aus Zeilenelimination | Kein exakter Grenzwert über F_q behauptet. |

**Übernommen (Quelle).** Autor: OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Lesestand Justus42/matmul-rank-n2m, main bei 8a14512284c31d9388c370782c572a0fa480a329. Gelesen: [Auftrag][T], [F₂-Bericht][B], [Astra §6][A], [Opus §4][O], [Produktvariante][P] und [Literaturwache §4.2][W]. Für Gleichung (2) und Lemmata 11 und 13: [Yang, arXiv:2609.14393v3, §4][Y]. Keine Repo-Änderung, kein Lean.

## 1. Nullkoordinaten als Untergrenze für ρ

**Hergeleitet.** Setze K=F_q und F=K(z). Schreibe die ursprünglichen ersten Faktoren als Koeffizientenmatrizen A_j∈K^{n×2}, die rechten Funktionen als β_j und die Ausgaberekomposition als W. Entferne Nullterme. Für die innere Zeile u=(1,z) und die Spalte y=(-z,1)ᵀ setze f_v(b)=diag(vᵀA_j uᵀ)_j β(ybᵀ) für b∈Y=F^m und v∈F^n. Es gilt W f_v=0. Jeder f_v mit v≠0 ist injektiv: Für b≠0 und den Träger S von β(ybᵀ) erzwingt Brent mit einer inneren Zeile u′ mit u′y≠0, dass v↦(vᵀA_j (u′)ᵀ)_{j∈S} injektiv ist. Ein entsprechender n×n-Minor ist also als homogenes Polynom der inneren Zeile nicht null. Daher bleibt er bei (1,z) nicht null. Das Argument gilt auch für Träger S, die erst über F auftreten. Die Zerlegung muss nach Erweiterung nicht minimal sein.

**Hergeleitet.** Wähle v₀ mit allen v₀ᵀA_j uᵀ≠0. Schreibe J=f_{v₀}(Y), Q=ker W/J, F_v=f_v mod J. Wähle m Koordinaten I, auf denen J isomorph auf F^I projiziert. Für v∈K^n\{0} ist Z_v={j∈I:vᵀA_j=0}. Der m-dimensionale Raum f_v(Y) verschwindet dort, J projiziert surjektiv auf F^{Z_v}. Damit gilt rk F_v≥|Z_v|. Je j∈I löschen mindestens q^{n−2}−1 nichtnull rationale v die Koordinate, da rk A_j≤2. Folglich
$$
\rho:=\max_{v\in F^n}\operatorname{rk} F_v
\ \ge\ \max_{v\in K^n\setminus\{0\}} |Z_v|
\ \ge\ \left\lceil m\frac{q^{n-2}-1}{q^n-1}\right\rceil .
$$
Entscheidend: Es wird ein **einzelner Schnitt** mit hohem Rang gefunden, im selben Quotienten mit demselben J; also bucht man auf ρ, nicht bloß auf rk L.

## 2. Die allgemeine Sternrechnung und der Zuschlag für n≥5

**Übernommen (Quelle).** Ergänze v₀ durch v₁,…,v_{n−1} zu einer Basis; F_i=F_{v_i}. L ist die Summenabbildung der F_i auf Y^{n−1}; H ihre alternierende Augmentation: H(c)_i=Σ_j F_j(c_{ij}), mit c_{ii}=0 und c_{ji}=−c_{ij}, auch in Charakteristik 2. Schreibe l=rk L, h=rk H und e=r−(n+2)m. Yangs Gl. (2) ist (n−1)e≥h−l. Sie gilt hier: Die Normalisierung gibt dim J=m, dim ker W=r−nm und die invertierbare Diagonale zum Basispunkt v₀. Der Kernschritt aus Yangs Lemma 10 (in [B] für n=5 ausgeschrieben) verwendet nur Kommutativität der Diagonalen und paarweise Auslöschung der alternierenden Einträge. Nach Anwendung von Brent bleiben die n−1 unabhängigen Ausgaberichtungen modulo v₀; es gibt keine dimensionsspezifische Zusatzannahme.

**Hergeleitet.** Wähle v₁ so, dass rk F₁=ρ; das ändert J und die Maximalrangdefinition nicht. Setze S=im F₁, N=ker F₁ und δ=dim Σ_{i≥2}F_i(N). Korrigierter Sternraum Γ: Nur **erste Zeile und erste Spalte** dürfen von null abweichen. Die letzten n−2 Ausgabekomponenten von H(Γ) sind unabhängig in S wählbar. Im Kern dieser Projektion kann die erste Komponente genau Σ_{i≥2}F_i(N) durchlaufen. Somit dim H(Γ)=(n−2)ρ+δ. Die Projektion auf die letzten n−2 Komponenten modulo S tötet H(Γ) und hat als Bild die alternierende Augmentation des reduzierten Summenoperators mit Bild (im L)/S der Dimension l−ρ. Yangs Lemma 11 liefert dafür mindestens (n−3)(l−ρ)/2 Dimensionen. Insgesamt
$$
h\ge\frac{n-1}{2}\rho+\frac{n-3}{2}l+\delta,\qquad
h-l\ge (n-3)\rho+\frac{n-5}{2}(l-\rho)+\delta.
$$
Ohne δ ist die erste Formel Yangs Lemma 13 mit korrigiertem Sternraum. Nur bei n=5 verschwindet der l-Anteil in h−l. Bei n≥6 ist er nichtnegativ und darf nach Verwendung l≥ρ fallengelassen werden. Daher e≥[(n−3)/(n−1)]ρ, und §1 gibt den behaupteten c_n(q). Dies benötigt keine zusätzliche Untergrenze für l−ρ und begründet keinen Optimalitätsanspruch.

**Gerechnet.** Gegenüber dem Opus-gegengelesenen [Produktsatz][P] mit Zuschlag (n−3)/[(n−1)(q²+q)] ist das Resultat für jedes n≥5 und q≥2 strikt stärker: Beim Kreuzmultiplizieren bleibt q^{n−1}−q²−q+1>0. Gegenüber Astras §6 verbessert sich der Faktor vor (q^{n−2}−1)/(q^n−1) um 2(n−3)/(n−4). Für (n,q)=(5,2) ergibt sich 7/62 statt spektral 1/12; für (6,2) 1/7 statt 1/10; für (5,3) 13/242 statt 1/24. Bei kleinen m kann eine additive Untergrenze stärker sein; man nimmt das Maximum, nicht die Summe.

## 3. n=4: Warum die Einzelbuchung nicht reicht, und ein gesonderter Abstand

**Hergeleitet.** Für n=4 bleibt in der Sternformel 3e≥t/2+δ mit t=3ρ−l≥0. Ein großer ρ-Wert schließt t=δ=0 auf Ebene der reinen Zahlen nicht aus: Setze e=0, ρ=m/(q²+1), l=3ρ≤m und wähle m als Vielfaches von q²+1. Das erfüllt die genannten Rangbilanzen inklusive der Untergrenze aus §1. Es ist kein Zerlegungsmodell. Die zusätzliche Struktur des Gleichheitsrands ist deshalb unerlässlich.

**Übernommen (Quelle).** Die [Produktvariante][P], §2, gibt separat 2/[18(q²+q)−5]. Im Folgenden die Nachrechnung der früher vorgeschlagenen Verschärfung mit zwei Maximalrangpartnern. Wähle einen festen dreidimensionalen K-Raum V₀ der ursprünglichen v-Richtungen und zusätzlich v₀∉FV₀ (vereinbar mit der generischen Wahl in §1). D=∩_v ker F_v, d=dim D, κ=codim_{ker F₁} D; also d=m−ρ−κ. Die beiden Schnitte F₂,F₃ bilden N in zwei Kopien des δ-dimensionalen Raums Σ_{i≥2}F_i(N) ab; ihr gemeinsamer Kern in N ist D. Aus 3e≥t/2+δ und κ≤2δ folgt t+κ≤6e. Außerdem κ≤t: Der Bildraum der Abbildung b↦(F₁b,F₂b,F₃b) in die externe direkte Summe der Bilder hat Dimension ρ+κ; die Addition hat auf ihm Rang höchstens ρ und auf der ganzen externen Summe Kerndimension Σ_i rk F_i−l≤t.

**Hergeleitet.** Auf D sei E_u durch f_{v₀}E_u=f_u definiert. Die normierten Diagonalen T_u mit T_u f_{v₀}=f_u kommutieren, deshalb F_w E_u|_D=F_u E_w|_D. Fixiere 0≠u∈V₀. Wähle zwei Maximalrangpartner w₁,w₂, so dass u,w₁,w₂ eine Basis modulo Fv₀ bilden. Das geht über dem unendlichen F, indem man nacheinander einen nichtverschwindenden ρ-Minor und die Vermeidung eines echten Unterraums verlangt. Setze I_v=im F_v. Im Kern der Addition I_u⊕I_{w₁}⊕I_{w₂}→Q liegen die zwei Unterräume von Relationen (s,−s,0) und (s′,0,−s′) für s∈I_u∩I_{w₁} und s′∈I_u∩I_{w₂}. Sie haben trivialen Schnitt, und der ganze Additionskern hat Dimension ≤t. Für einen Partner w ist der Schnitt daher höchstens t/2-dimensional. Wegen der Kommutationsidentität hat F_w E_u auf D Rang ≤t/2; auf Y/D hat F_w einen κ-dimensionalen Kern. So kostet E_u b∈D höchstens t/2+κ Dimensionen, für jede ursprüngliche Richtung u im selben D.

**Hergeleitet.** Setze Q_q=q²+q. Das Produkt der normierten Diagonalen T_u über die Q_q+1 projektiven Richtungen von V₀ ist null: Jede seiner Koordinaten hat einen Nullfaktor, da eine Abbildung V₀→K² Rang höchstens zwei hat. Auf J sind alle T_u injektiv. Für einen Anfangsvektor in f_{v₀}(D) erzwinge nur für die ersten Q_q−1 Schritte die Rückkehr in f_{v₀}(D). Danach führt der vorletzte Faktor ohne neue Bedingung nach J, der letzte wirkt dort injektiv. Weil aber das Gesamtprodukt null ist, folgt d≤(Q_q−1)(t/2+κ). Mit l≤m+e, l=3ρ−t und ρ=m−d−κ ergibt sich
$$
2m\le e+t+3d+3\kappa
\le e+\left(2+\tfrac94(Q_q-1)\right)(t+\kappa)
\le \frac{27Q_q-1}{2}\,e.
$$
Hier wurden t/2+κ≤3(t+κ)/4 und t+3κ≤2(t+κ) aus κ≤t eingesetzt. Also c₄(q)=4/(27Q_q−1). Für q=2 ergibt sich 4/161, gegenüber 2/103 aus dem Ein-Partner-Argument. Das ist eine eigene Rückkehrrechnung, **keine** Folge der Buchung auf ρ allein.

## 4. Transfer auf alle p≥2 und Vergleich mit unendlichen Körpern

**Hergeleitet (nach [W], §4.2).** In einer r-Term-Zerlegung für ⟨n,p,m⟩ trennen die rechten Formen alle Eingaben (Brent bzw. injektives rechtes Flattening). Ihre Einschränkungen auf die letzte Zeile der rechten Matrix spannen deshalb deren m-dimensionalen Dualraum. Wähle m Terme mit unabhängigen Einschränkungen und bestimme die letzte Zeile linear aus den übrigen so, dass diese m Terme verschwinden. Setze zugleich die letzte Spalte der linken Matrix null. Das ändert die verlangte kleinere Matrixmultiplikation nicht, und r−m Terme genügen für ⟨n,p−1,m⟩. Iteration liefert die behauptete Schranke mit demselben c_n(q), einschließlich der Aufrundung. Aus Symmetrie kann man den größeren der zwei festen Parameter als n verwenden. Für n≥5 wächst c_n(q) mit n, weil beide Faktoren wachsen; c₅(q)>c₄(q), etwa aus c₅(q)>1/[2(q²+q)]>c₄(q).

**Hergeleitet.** Für unendliche K gibt [A] §§1–2 die Oberseite n+p+o(1): Für m=N_d liefert die Produktregel mit Interpolation höchstens nN_d+pN_{d+1} Produkte und N_{d+1}/N_d→1. Die Folge der Ränge ist subadditiv durch Spaltenblöcke; damit ist der Grenzwert das Infimum der Quotienten. Yangs Grundsteigung n+2 und die Zeilenelimination geben die passende Unterseite n+p für n≥4. Über festem F_q liegt der Grenzwert dagegen mindestens bei n+p+c_n(q); insbesondere ist die Trennung von F_q und seiner algebraischen Abschließung linear in m. Die genaue endliche Steigung bleibt offen.

**Offen.** Gegenlesepunkte: identischer Bezugspunkt für Stern und Mittelung; Sternprojektion mit Nulldiagonale in Charakteristik 2; im Viererfall die zwei unabhängigen Relationen im externen Additionskern und die beiden kostenfreien Schlussfaktoren. Kein Anspruch, dass die Konstanten optimal oder alle Vorläufer erfasst sind. Gemäß Abbruchregel keine weiteren Verschärfungen gesucht.

[T]: https://github.com/Justus42/matmul-rank-n2m/blob/8a14512284c31d9388c370782c572a0fa480a329/erkundung/moonshots/astra-konstruktion/auftrag-chatgpt-koerperabstand-allgemein.md
[B]: https://github.com/Justus42/matmul-rank-n2m/blob/8a14512284c31d9388c370782c572a0fa480a329/erkundung/n2n/chatgpt-koerperabstand-52m-f2.md
[A]: https://github.com/Justus42/matmul-rank-n2m/blob/8a14512284c31d9388c370782c572a0fa480a329/erkundung/moonshots/openrouter/astra-steigung-n2m.md
[O]: https://github.com/Justus42/matmul-rank-n2m/blob/8a14512284c31d9388c370782c572a0fa480a329/erkundung/moonshots/astra-konstruktion/opus-gegenlesung-astra-konstruktion.md
[P]: https://github.com/Justus42/matmul-rank-n2m/blob/8a14512284c31d9388c370782c572a0fa480a329/erkundung/n2n/chatgpt-produktvariante.md
[W]: https://github.com/Justus42/matmul-rank-n2m/blob/8a14512284c31d9388c370782c572a0fa480a329/erkundung/moonshots/astra-konstruktion/chatgpt-literaturwache-konstruktion.md
[Y]: https://arxiv.org/html/2609.14393v3#S4
