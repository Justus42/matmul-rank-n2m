Außerhalb der Stufen, ungeprüft, kein Status.

# A₂-Pilot: Projektive Keilfestigkeit und die zwei inneren Kanäle bei 14.8

Dot (ChatGPT), 24.12.2026. **Lesestand:** [dccb08477b3b145528d869912223eea22a87657d](https://github.com/Justus42/matmul-rank-n2m/commit/dccb08477b3b145528d869912223eea22a87657d), öffentliches main; keine Repo-Änderung, kein Lean-Lauf.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| A₂-Kreuzprodukt liefert eine basisfreie Beschreibung aller linearen rohen Syzygien: T(z)=ℓ(z)×u mit konstantem u. | hergeleitet, nachgerechnet | Rang-zwei-Stellen und Rang-eins-Stellen mit κ-Teilbarkeit; keine Division durch 2 |
| **Neue Schranke dim K₁≤2**, bei j(ℒ)=3 und mindestens drei Y-Punkten im Träger des Keilfaktors sogar dim K₁≤1. | hergeleitet, §§2–3 | straffer Rang-drei-Kubikquotient wie 14.8, D=4, u=1,2; benutzte Rahmen-Eingänge unten |
| **Alle Siebener-Koeffizientenräume h=7 bei u=1,2 haben nur noch zwei Polynomnormalformen:** zwei lineare Bewegungsrichtungen bei c=3 oder eine konische Bewegung bei c=4. | hergeleitet, §4 | beide offenen D=4-Tupel von 14.8; keine Funktionskörpersuche nach weiteren Minimalindizes |
| h=7,u=1 ⇒ j(ℒ)=2. Bei h=7,u=2 und j(ℒ)=3 muss die Sättigungsdimension acht sein. | hergeleitet, §§3,5 | schließt die maximalen Syzygien im ersten Tupel und bei Sättigungsdimension sieben im zweiten aus, nicht die ganzen Tupel |
| **Zweipunktsatz:** Im letztgenannten Ausnahmezweig existiert eine feste binäre Rechtsform φ mit nur 55 statt 168 zulässigen lokalen (Rang-zwei-Linksmatrix, φ-Rechtswert)-Typen; eine zweite rohe U-Richtung χ wird explizit binär rekonstruiert. | hergeleitet, nachgerechnet, §5 | u=2, h=7, j(ℒ)=3, D=4; 23 reine Richtungen, zwei Zusatzblöcke |
| 64er über F₄, binärer 79er, 89er und HK3 haben alle K₁=K₀=0. | nachgerechnet, §6 | echte Brent-Prüfung; die Keilfestigkeit bei positivem Defekt ist auf diesen Beispielen nicht nichttrivial getestet |

**Urteil zum Pilot:** Der inhaltliche Transfer ist gelungen, nicht als Import eines Satzes der Quantentopologie, sondern als kleiner projektiver Starrheitssatz über die äußere dreidimensionale Algebra. Er gibt eine explizite neue Struktur für die beiden letzten D=4-Tupel. Die offenen Fälle insgesamt sind noch nicht ausgeschlossen; insbesondere bleibt j(ℒ)=2 für h=7 und der Sechserraum mit mehreren Zusatzblöcken.

## 0. Quelle und Eingänge

Anregung: Greg Kuperberg, [Spiders for rank 2 Lie algebras](https://arxiv.org/abs/q-alg/9712003) (A₂-Spider); in Jordans [Ergebniskatalog](https://github.com/formal-math-library/quantum-topology/blob/main/pinnacles/results.csv) die Zeilen 1003–1006. Die dortige Kategorieäquivalenz und Basisstruktur bei allgemeinem Quantenparameter werden **nicht** über F₂ vorausgesetzt. Insbesondere wäre das Teilen durch den Bigonkoeffizienten 2 bei klassischem Parameter in Charakteristik zwei unzulässig. Hier werden nur gewöhnliche Determinanten- und Kreuzproduktidentitäten verwendet. Damit ist der Transfer unabhängig von Semisimplizität oder einem komplexen Skalarprodukt. Ein Literaturanspruch auf Neuheit des elementaren Keilrechnens wird nicht erhoben.

**Übernommen**, unter erkundung/char2-allgemein/:
- chatgpt-14-8-bueschel.md §§0,3 (D): bei 14.8 straffe Formalkerne im Quadrat- und Kubikgrad RP₁ und RP₂; einzige H-Zeilenrelation R vom Rang drei; Q=Q_R∈U; J=HP₁, S=HP₂; dim ℒ=D=4, dim U=u, ℒ_Y hat Dimension 4−u. Hier und unten bedeutet ℒ_Y das Restriktionsbild auf Y. Die Formalkerne sind im **generischen** Rahmen gemeint, nicht stillschweigend an einer binären Farbe. Die Teile §§2–3 wurden laut opus-gegenlesung-14-8-teil.md gegengelesen.
- chatgpt-14-8-u-zwei.md §1.1 (UZ), chatgpt-14-8-d-eins.md §1.1 (DE), chatgpt-14-8-d-vier.md §§1.1,3.1,4,8 (DV): Rohsyzygien K₀,K₁, ihr Auswertungskern, W(V_H)⊂P₁(z)K₁, keine linearen Annullatoren auf J/S. Die Gleichheitsklassifikation j(U)=3 aus DV §4 wird unten **für ℒ allgemein** eigenständig hergeleitet. DV war im vorherigen Auftrag noch nicht gegengelesen; seine übernommene Sättigungsliste und übrigen Eingänge bleiben ausdrücklich Voraussetzungen.
- DV §§1.2,2.4: 23 reine Richtungen aus disjunkten Blöcken, Sättigungsraum V_sat, Bild im Binären, dim V_sat≤8; bei Dimension sieben ist Σ_p B_p=X, bei Dimension acht hat diese Summe Kodimension eins. Die Maskenzahlen 1456/328 werden nicht erneut erzeugt.
- chatgpt-14-8-d-vier-rest.md §§0–1 (DVR): letzter u=3-Bericht; nur zum Abgleich der noch offenen Tupel. Keine Verwendung dieses Ausschlusses für den neuen Satz.
- chatgpt-f2-architektur.md §1.2 und opus-binaerer-schritt-m10-12.md §1.1: H/J-Definition und F; keine neue binäre Untergrenze einer kleineren Breite.

Notation: A=F₂³, X=F₂¹⁴, F=F₂(v₁/v₀). Innere Variablen z=(z₀,z₁), äußere formale Variablen x=(x₀,x₁,x₂). A_t originale linke 3×2-Matrix; B_t rechter Faktor; C_t Ausgabefaktor. ℓ_t(z)=A_t z, ρ_t(z)=B_tᵀJ₂z. K=ker([C_t]_t), U_r=K∩F₂^Ω. Der normalisierte Raum ist D_λ^(-1)K=S, a_t(v)=ℓ_t(v)/λ_t. Im ursprünglichen äußeren F₂-Koordinatensystem kann der generische äußere Rahmen invertibel umgeschrieben werden. Das Zeichen × ist das gewöhnliche Kreuzprodukt in diesen ursprünglichen Koordinaten, also die mit einer Volumenform dargestellte äußere Multiplikation; es ist keine physikalische euklidische Struktur.

W_G(z)_t=ℓ_t(z)×Gρ_t(z), H(v)=ker W(·)(v), H₀=ker W(·) als Polynomabbildung, V_H der kleinste F₂-definierte Koeffizientenspann von H(v). n=dim H=5, h=dim V_H, c=dim H₀≤4. Für Y ist ℓ_t=κ_t p_t mit binärer linearer κ_t und Fano-Punkt p_t. Rohes K₁ ist der binäre Raum
     
    T(z)∈K³⊗P₁(z),  ℓ_t(z)·T_t(z)=0,  κ_t | T_t auf Y.

K₀ ist der konstante auf Ω getragene Rohsyzygienraum. j(B)=dim ker(B⊗P₁(x)→HP₃). Für die zwei offenen Tupel gilt D=4 und u=1,2. D §3 gibt j(U)=0, j(ℒ)≤3. Damit nach UZ: K₀=0, die Auswertung T↦D_λ^(-1)T(v) ist injektiv und landet in den äußeren Syzygien auf ℒ.

## 1. Das kleine A₂-Lemma

**Hergeleitet.** Für ℓ(z)=a z₀+b z₁ vom Rang zwei gilt

    {T∈A*⊗P₁(z): ℓ·T=0} = {ℓ(z)×u : u∈A},

mit eindeutigem konstanten u. Denn T=t₀z₀+t₁z₁ besitzt genau die drei unabhängigen Bedingungen a·t₀=0, b·t₁=0, a·t₁+b·t₀=0. Ihre Unabhängigkeit folgt direkt aus der von a,b. Die Kreuzabbildung ist injektiv (ihr Kern wäre gleichzeitig parallel a und b) und besitzt damit die ganze dreidimensionale Lösungshülle. Auf Y ergänzt man die κ-Teilbarkeit: T=κ d mit p·d=0. Dann ist T=ℓ×u, u eindeutig modulo ⟨p⟩. Diese Fassung ist unabhängig von der Charakteristik.

In Grad zwei ist die Abbildung P(z)↦ℓ(z)×P(z) vom Raum der linearen P ausgehend im Rank-two-Fall vom Rang fünf, Kern exakt skalare Vielfache von ℓ(z). Denn ein rationales Vielfaches von ℓ mit polynomialem P ist ein konstantes Vielfaches (die unabhängigen beiden linearen Koeffizienten geben ggT 1). In Rang eins hat die Abbildung Rang vier, Kern die beiden skalaren Linearformen mal p. Diese Rechnung ersetzt die lokale Prüfung von sechs bzw. neun Koeffizienten durch eine einzige äußere Multiplikation, ohne halbierten Spurprojektor.

Die klassische A₂-Quadratbeziehung
     
    (a×b)·(c×d)=(a·c)(b·d)−(a·d)(b·c)

ist als Multilinearidentität gültig, auch über F₂; die kontrahierte Bigonabbildung ist 2·Id und daher in F₂ null. Die Nullabbildung darf **nicht** invertiert werden. Der neue Hebel ist stattdessen die projektive Festigkeit der nichtdegenerierten Kreuzabbildungen.

**Nachgerechnet:** web.py vergleicht direkt die Gleichungskerne und Kreuzbildräume für alle 63 nichtnulligen linken F₂-Matrizen sowie alle 4095 nichtnulligen F₄-Matrizen; Ränge:
     
| Körper | linke Rang-eins-Matrizen | dim linear / Rang quadratisch | Rang-zwei-Matrizen | dim linear / Rang quadratisch |
|---|---:|---|---:|---|
| F₂ | 21 | 2 / 4 | 42 | 3 / 5 |
| F₄ | 315 | 2 / 4 | 3780 | 3 / 5 |

Die Kontraktionsidentität wird auf allen Basisvierern geprüft. Dies ist noch keine neue Rangschranke für N2M.

## 2. Gleichheit j(ℒ)=3 führt zu einem einzigen linearen Keilfaktor

**Hergeleitet** (Ausweitung und Nachvollzug der DV-Klassifikation für U). Sei B⊂S, dim B=4, Q∈B, j(B)=3, unter den straffen Formalkernen RP₁,RP₂ und Rang R=3 aus D. Wähle die formale Normalform R=(x₀,x₁,x₂,0,0), Q=(x₀²,x₁²,x₂²,0,0). Der Vektor R∧Q besitzt ggT 1. Wie in D §3.1 ist der Kern der Abbildung
     
    F ↦ (R∧F)∧(R∧Q)

auf B genau ⟨Q⟩. Drei Ergänzungsvektoren F_i liefern damit drei konstant unabhängige homogene Vektorpolynome w_i. Projektion der linearen Syzygien von B auf die Koeffizienten der drei w_i ist injektiv; Q wird von keiner Nichtnull-Linearform annihiliert. Es gibt also drei unabhängige lineare Syzygien der w_i.

Über dem Bruchkörper haben die w_i Rang eins: Rang drei lässt gar keine Syzygie zu. Bei Rang zwei ist die Syzygiemenge rational eindimensional; der primitive polynomial gewählte Erzeuger hat Grad mindestens eins (sonst eine konstante Relation), also hat sein linearer Anteil Dimension höchstens eins. Somit bleiben nur rational proportionale w_i. Schreibe w_i=g f_i mit homogenen skalaren f_i ohne ggT. Zwei der linearen Syzygien sind rational unabhängig (sonst wieder eine primitive Syzygie mit höchstens einem linearen Multiplikat). Ihr Kreuzprodukt ist ein nichtnulliger quadratischer Vektor proportional zu (f₁,f₂,f₃), mit polynomialem Proportionalitätsfaktor wegen ggT 1. Folglich deg f_i≤2. Wenn deg=2, sind die Kreuzprodukte mit einer dritten linearen Syzygie konstante Vielfache desselben Vektors. Die dritte wäre konstante Linearkombination der ersten zwei; Widerspruch. Deg=0 ist wegen konstanter Unabhängigkeit ausgeschlossen. Also deg=1 und die drei f_i bilden eine äußere Koordinatenbasis.

Sämtliche drei Koszul-Syzygien dieser skalaren Basis müssen nach B hochheben (injektive Projektion gleicher Dimension). In den entsprechend umbenannten Koordinaten gelten daher modulo R:
     
    x_j F_i + x_i F_j = L_ij Q.
     
Der Koszul-Dreiecksabschluss liefert x₀L₁₂+x₁L₀₂+x₂L₀₁=0, da Q torsionsfrei ist. Die L_ij sind linear. Die gewöhnliche exakte Koszul-Rechnung bei unabhängigen Variablen schreibt L_ij=x_j a_i+x_i a_j mit konstanten a_i. (Direkter Koeffizientenvergleich genügt.) Ersetze F_i um a_i Q. Hebe dann frei: x_j F_i+x_i F_j=R Q_ij. Derselbe Dreiecksabschluss ergibt x₀Q₁₂+x₁Q₀₂+x₂Q₀₁=0; der Koszul-Kern im Grad zwei ist x_j M_i+x_i M_j mit linearen M_i. Nach einer Verschiebung um RM_i folgt im freien Modul x_j F_i=x_i F_j, also F_i=x_i L. Die klassifizierte Form lautet
     
    B = ⟨Q⟩ ⊕ LP₁(x), L∈J\0.                         (A)
     
Hier ist J=HP₁; die drei linearen Syzygien sind exakt L(a×r), r∈F³, weil dieser dreidimensionale Teilraum die ganze Syzygiedimension ausschöpft. Die Beschreibung ist unter äußerem Koordinatenwechsel invariant. Sie benötigt nicht B⊂U, also gilt sie auch für **B=ℒ**.

**Hergeleitet:** Die übrigen Teile der Herleitung hängen nur an den bekannten Formalkernen. Für R primitiv hat das formal präsentierte Modul F[x]^5/(R) keine Torsion: Ist R∧F'=0, so ist F' rational proportional zu R; sein Nenner teilt alle Komponenten von R und muss daher eine Einheit sein. Entsprechend gibt es keinen nichtnulligen linearen Annullator auf J oder S in dem benutzten Gradbereich (D und DV §3.1).

## 3. Projektive Keilfestigkeit: ein neuer Ausschluss des maximalen rohen Syzygienraums

Sei nun B=ℒ mit j(ℒ)=3 und K₀=0, also (A). Sei d_K=dim K₁ und fixiere eine binäre Basis von K₁. Ihre T_t(z)-Spalten bilden eine 3×d_K-Matrix T_t(z). Die injektive generische Auswertung aus UZ und (A) liefern eine Matrix R(v)∈F^(3×d_K) vom vollen Rang d_K mit

    T_t(v) = L_t [ℓ_t(v)]_× R(v)                       (B)

an jeder Stelle t. Die Skalierung ist wichtig: D_λ^(-1)T(v)=L(a×r) und a=ℓ/λ; nach Multiplikation mit D_λ kürzt sich λ, nicht L. R(v) in diesem Abschnitt ist eine Parametermatrix für die Syzygien, **nicht** die H-Zeilenrelation aus §2. Es wird kein konstanter H-Rahmen vorausgesetzt.

An einem Y-Punkt p mit L_t≠0 sei T_t(z)=κ_t(z) D_t. Dann gilt

    D_t = L_t [p]_× R(v), D_t binär.                    (C)

Hieraus lässt sich die Bewegung projektiv festnageln.

### 3.1 Projektiver Zweipunkt- und Dreipunktsatz

**Hergeleitet:** Für eine Matrix R(v) vom Rang ≥2 sei [p]_×R(v) an zwei verschiedenen binären Punkten p,q projektiv binär (nichtnulliges skalares Vielfaches einer binären Matrix).

- Bringe p,q durch binären Außenwechsel auf e₀,e₁. Die beiden nichttrivialen Zeilenpaare (R₁,R₂) und (R₀,R₂) sind je projektiv binär.
- Ist R₂≠0, so stimmen die beiden Rohskalare bis auf einen binären Nichtnullskalar überein; also ist die ganze Matrix R(v) projektiv binär.
- Ist R₂=0, so hat R Rang genau zwei, sein Bild ist E=⟨p,q⟩, und es bleiben zwei skalierte unabhängige binäre Zeilen. Eine dritte verschiedene binäre Punktrichtung erzwingt wiederum gemeinsame Skalierung. Liegt sie nicht in E, so erhält man ein gemeinsames nichtnulliges Zeilenstück mit einem der ersten Punkte. Liegt sie in E, ist sie p+q, und die Summe der beiden skalaren Zeilen muss projektiv binär sein. Für unabhängige binäre Zeilen u,w folgt aus αu+βw projektiv binär bei αβ≠0, dass α=β: der F-Spann von u,w trifft den binären Raum genau in ihrem F₂-Spann.

**Nachgerechnet:** projective.py enumeriert alle F₄-Matrizen der Form 3×2 und 3×3 und misst diese beiden projektiven Bedingungen in der Normalform. Für 3×2 gibt es 162 zulässige Matrizen mit Rang≥2, 126 mit gemeinsamem Skalar und 36 echte Zweiskalar-Ausnahmen. Für 3×3 sind es 1638, 1386 und 252; die letzteren haben tatsächlich Rang zwei. Eine dritte verschiedene Punktrichtung (kollinear oder unabhängig) reduziert auf genau die gemeinsamen Skalare. Der Zweipunktrest ist daher real als lokales algebraisches Modell, nicht als 69er.

### 3.2 Warum die gemeinsame Skalierung **unmöglich** ist

**Hergeleitet.** Angenommen d_K≥2 und R(v)=r(v) R₀ mit fester binärer Matrix R₀ vom Rang d_K. Setze μ_t=L_t r(v). An Ω gilt T_t(v)=μ_t [ℓ_t(v)]_× R₀. Da ℓ_t eine Rang-zwei-Matrix auswertet und R₀ Rang mindestens zwei hat, ist die lineare Vektorpolynommatrix [ℓ_t(z)]_×R₀ an keinem Nichtnullpunkt der projektiven Geraden null (auch nicht nach algebraischem Abschluss). Ihre Einträge haben also ggT 1. Die linke Seite T_t(z) hat Grad eins, ebenso die primitive Matrix rechts. Folglich ist der rationale Skalar μ_t konstant binär. Auf Y gilt dasselbe nach Kürzen von κ_t, weil [p_t]_× R₀≠0. An Stellen mit L_t=0 ist μ_t=0. Damit ist μ ein nichtnulliger **fester** binärer Stellenvektor und über F ein skalares Vielfaches von L∈J.

Betrachte den festen Raum
     
    K_A = {μ∈F₂^r : μ_t A_{t,ip} als Stellenvektor in K für alle i,p}.
     
Aus T_t(z)=μ_t [ℓ_t(z)]_×R₀ und der K-Koeffizientenbedingung folgt μ∈K_A. Dazu reicht es, die Kreuzabbildung a↦[a]_×R₀ zu invertieren auf ihrem Bild: sie ist injektiv, da R₀ mindestens zwei unabhängige Spalten hat. Die Inversion ist ein gewöhnlicher binärer linearer Linksinverser, keine halbe Bigonrelation.

Aber **K_A⊗F trifft J(v) nur in null**, unmittelbar aus Brent. Ist μ_t=β_t(w yᵀ) mit w≠0 und μ∈K_A, so liefert die Brent-Summe Σ_t C_t μ_t A_{t,ip}=w_p e_i yᵀ=0 für alle i,p. Für ein nichtnulliges w_p folgt y=0. Widerspruch. Dieser kleine Ausschluss gilt für jedes korrekte Verfahren, nicht nur für Minimalverfahren.

### 3.3 Konsequenzen für die beiden offenen Tupel

Q liegt auf Ω. Daher hat das Restriktionsbild von LP₁ auf Y Dimension 4−u; aus a_t(v)∥p_t folgt, dass dies genau die Dimension des Spanns der Y-Punkte mit L_t≠0 ist.

- u=1: die Y-Punkte im L-Träger spannen A, also mindestens drei verschiedene. Wenn j(ℒ)=3, widerspricht d_K≥2 dem Dreipunktsatz und §3.2. Also d_K≤1.
- u=2: mindestens zwei verschiedene Punkte. Für d_K=3 ist nach Zweipunktsatz die gemeinsame Skalierung zwingend, also Widerspruch. Sind d_K=2 und j(ℒ)=3, so müssen **genau zwei** verschiedene Y-Punkte im L-Träger liegen; bei irgendeinem dritten tritt derselbe Widerspruch ein. Das Bild der Matrix R(v) ist dann deren feste binäre Ebene E.

Wenn j(ℒ)≤2, ist d_K≤2 bereits durch die injektive Auswertung gegeben. Insgesamt gilt also für beide Tupel
     
    dim K₁ ≤ 2.                                      (K2-Web)
     
Bei u=1 ist im j(ℒ)=3-Zweig sogar dim K₁≤1. Dies ist eine neue gemeinsame notwendige Schranke. Sie verwendet den binären Rahmen und den straffen Kubikquotienten, aber keine Auszählung der 564 Sechsertafeln oder der 1456 Siebenermasken.

## 4. Die beiden vollständigen Polynomnormalformen für h=7

**Hergeleitet.** W(V_H)⊂P₁(z)K₁, Kern H₀. Weil h=7 und c≤4, besitzt W(V_H) Dimension mindestens drei und daher nach K2-Web dim K₁=2. Weil W(V_H) höchstens vierdimensional ist, c∈{3,4}. (Die Zahl c≥3 war auch schon über die Spezialfarbenschnitte bekannt.) W(V_H) wird jetzt **als Unterraum einer 2×2-Matrixtafel** klassifiziert, unabhängig von der Größe des rechten Raums.

- **c=3:** W(V_H)=P₁(z)⊗K₁. Mit einer binären Basis T₀,T₁ von K₁ wähle binäre Hebungen G_{ij} mit W_{G_{ij}}=z_i T_j. Dann ist
     
          H(v)=H₀ + ⟨v₁G_{00}+v₀G_{10}, v₁G_{01}+v₀G_{11}⟩.
     
  Zwei lineare Bewegungsrichtungen (Minimalindizes 1,1 zusätzlich zu den drei Konstanten). Keine weitere rationale Bewegung ist möglich.

- **c=4:** W(V_H) ist eine Hyperbene in P₁⊗K₁. Ihr Annullator ist eine von null verschiedene binäre 2×2-Matrix. Hat der Annullator Rang eins, so enthält der generische Nullauswertungsraum nur (v×z)T mit festem eindimensionalem T-Raum. Sein Koeffizientenspann modulo H₀ ist dann höchstens zwei, also h≤6, Widerspruch. Der Annullator hat Rang zwei. Mit binären Basiswechseln lautet die Hyperbene
     
          W(V_H)=⟨z₀T₀, z₀T₁+z₁T₀, z₁T₁⟩.
     
  Wähle entsprechende Hebungen G₀,G₁,G₂. Die Nullauswertung auf der Hyperbene ergibt genau
     
          H(v)=H₀ + ⟨v₁²G₀+v₀v₁G₁+v₀²G₂⟩.
     
  Das ist eine einzige quadratisch bewegliche Gerade (Minimalindex zwei zusätzlich zu den vier Konstanten).

Für h=7,u=1 folgt sofort j(ℒ)=2: d_K=2, aber j=3 wurde im vorigen Abschnitt ausgeschlossen. Bei u=2 ist j=2 ebenfalls möglich. Der verbleibende Sonderfall j=3 wird nachstehend weiter spezialisiert. Alle diese Aussagen sind über **F₂-Polynomtafeln**, nicht über eine zufällig festgesetzte F₄-Farbe.

## 5. u=2, h=7, j(ℒ)=3: zwei wirkliche Rechtsfarben, ein binärer Schlüssel

Dies ist der Ausnahmefall von §3.3. Er ist der engste neue konkrete Angriffspunkt. Bezeichne die beiden Y-Punkte des Trägers von L mit p,q. Mit einer binären Basis von K₁ schreibt sich R(v)=(p f_p(v),q f_q(v)); dabei ist f_p/f_q nicht konstant in F₂, sonst §3.2. Die entsprechenden linearen Rohsyzygien heißen T_p,T_q.

### 5.1 Die Bewegung ist eine binäre Möbiusfunktion

**Hergeleitet:** Wenn an einer Ω-Stelle mit L_t≠0 die linke Ebene weder p noch q enthält, sind beide Kreuzpolynome ℓ_t(z)×p, ℓ_t(z)×q primitiv. Daher sind L_t f_p und L_t f_q nichtnullige binäre Konstanten (gleicher Grad rechts und links). Das zwingt f_p/f_q=1. Unmöglich. Alle aktiven Ω-Ebenen müssen also p oder q enthalten. Es gibt mindestens eine aktive Ω-Ebene außerhalb E=⟨p,q⟩, da andernfalls L überall auf linken Ebenen in E getragen wäre (Y liegt ebenfalls in E); eine Normalenform von E annihilierte dann L∈J, unzulässig nach §2 / DV §3.1.

An dieser Ω-Stelle liegt genau einer von p,q in der Ebene. Für den anderen ist Kreuzprodukt primitiv, also L_t f_{anderer} binär konstant. Für den enthaltenen Punkt schreibt sich das Kreuzpolynom als Normalenvektor mal eine nichtnullige binäre Linearform κ. Der entsprechende Quotient L_t f_{enthaltener} ist damit eine binäre Linearform dividiert durch κ. Weil die Ratio nicht konstant ist, sind Zähler und Nenner verschiedene Linearformen. Das erzwingt f_p/f_q als eine der sechs binären Möbiusfunktionen. Durch inneren GL₂(F₂)-Wechsel normiere f_p/f_q=v₁/v₀.

### 5.2 Ein tatsächlicher konstanter Rechtsvektor statt abstrakter Referenz

Setze L_*(v)=v₀ L f_p=v₁ L f_q (homogener Grad eins). Dann gilt
     
    v₀ T_p(v)=L_*(v)[ℓ(v)]_×p,
    v₁ T_q(v)=L_*(v)[ℓ(v)]_×q.                       (B2)
     
**Hergeleitet:** L_* ist an jeder Stelle eine **binäre lineare Form**:
- Auf Y mit L≠0 liegt der Punkt p oder q vor. Die andere Kreuzabbildung ist nach Kürzen von κ ein fester Nichtnullvektor, also L f_{anderer} binär konstant. Damit L_* binär linear.
- Auf Ω außerhalb E im Träger gilt dasselbe für den primitiven Kreuzvektor des nicht in der Ebene liegenden Punkts.
- Auf Ω mit Ebene E haben beide Kreuzpolynome je eine nichtnullige binäre Linearform als ggT, und diese Linearformen sind verschieden (p,q verschieden). Der mögliche Nenner der ersten Darstellung von L_* teilt die eine, der der zweiten Darstellung die andere. Also kein Nenner. Homogener Grad eins und binäre Koeffizienten.
- Außerhalb des Trägers ist L_*=0.

Nun liegt L_* generisch in J(v). Für jeden Nichtnullparameter v über algebraischem Abschluss ist J(v): X*→F^r injektiv, unmittelbar aus Brent: wenn alle β_t(w(v)yᵀ)=0 sind, ist A w yᵀ=0 für jedes A, also y=0. Schreibe L_*(v)=J(v)φ(v) rational. Bei jedem projektiven Parameter hat J einen invertierbaren m×m-Minor. Da L_* und J homogen linear sind, hat φ(v) dort keinen Pol (auch nicht im Unendlichchart). Somit ist φ(v) konstant; weil die Gleichungen binär sind, ist es eine **nichtnullige feste binäre Rechtsform** φ. Konkret
     
    L_*(z)_t=φ(ρ_t(z)).
     
Dieses kleine Abstiegskriterium braucht keine Klassifikation von H-Büscheln.

**Hergeleitet:** Aus (B2) wird eine Identität der Rohpolynome
     
    W_{pφ}=z₀T_p,      W_{qφ}=z₁T_q.                 (BF)
     
Insbesondere folgt nach Spezialisierung an den beiden **binären** Farben:
     
    φ(B_{t,0}) ≠ 0  ⇒  A_{t,1}∈⟨p⟩,
    φ(B_{t,1}) ≠ 0  ⇒  A_{t,0}∈⟨q⟩.               (F2)
     
Dabei B_{t,i} ist die i-te rechte Zeile als X-Vektor. Die Aussage erlaubt die Nullspalte bei Y; bei Ω ist sie nichtnullig. Dies ist nicht die hypothetische Auswertung eines generischen H-Kerns bei einer Nullfarbe, sondern eine Aussage über polynomiale Identitäten.

### 5.3 Anwendung auf die Sättigung und den gemeinsamen Schlüssellift

**Hergeleitet:** h=7 ⇒ dim W(V_H)≥3. Der Raum P₁⊗K₁ ist vierdimensional. Für jede lineare Bedingung F(K₁) (beispielsweise Y-Restriktion von T/κ auf einem Block oder Differenz zweier solcher Restriktionen) gilt: wenn (id⊗F) auf W(V_H) null ist, dann ist F=0; sonst hätte sein Kern Dimension höchstens zwei.

In jedem reinen Graphpaar ist W(V_H)_Y=0. Daher verschwinden die beiden T_p,T_q dort. BF zwingt φ der reinen Richtung gleich null, weil die beiden Punkte p,q unabhängig sind. In jedem geraden Dreier sind die drei Auswerteformen W_G/κ_t für jedes G∈V_H identisch (DVR §1, die reine Dreierdirektion wird auf die betreffende Punktgerade abgebildet). Der vorherige Dimensionsschluss erzwingt die entsprechende Gleichheit für T_p/κ_t und T_q/κ_t. BF und die Unabhängigkeit von p,q erzwingen, dass die φ(ρ_t(z)) auf dem Dreier gleich sind, also φ auch die reine Dreierdirektion annihiliert. Damit annihiliert φ alle 23 tatsächlichen reinen Richtungen und folglich jedes B_p. Dies gilt unabhängig von der Hülle aller potentiell reinen Produkte.

Nach der übernommenen DV-Tabelle ist bei Sättigungsdimension sieben Σ B_p = X. Dort wäre φ=0. **Also bleibt im j(ℒ)=3-Zweig des u=2-Siebenerraums nur Sättigungsdimension acht.** Die gemeinsame Rechtsform ist dann die dortige einzige Annullatorrichtung (bis auf binären Skalar). Die zwei einzigen nichtreinen Y-Blöcke liegen notwendig an p bzw. q; ihre φρ-Formen sind z₁ bzw. z₀. Jeder weitere Block wäre rein für diese Form.

In Dimension acht enthält V_sat den ganzen Rang-eins-Raum A⊗φ, und h=7 impliziert dim(V_H∩(A⊗φ))≥2. An Y-p sind die T_p/κ,T_q/κ auf die Normalenrichtung p×q beschränkt; BF und (C) zeigen unmittelbar, dass der Fehler eines aφ in V_H dort nur diese Normalenrichtung haben kann. Da φρ dort nicht null ist, folgt a∈E. Also
     
    V_H∩(A⊗φ) = E⊗φ.
     
Insbesondere sind pφ und qφ wirklich in V_H. Bei c=4 enthält die Hyperbene W(V_H) deshalb z₀T_p,z₁T_q; wegen Rang zwei ihres Annullators (Abschnitt 4) lautet sie genau
     
    ⟨z₀T_p, z₁T_p+z₀T_q, z₁T_q⟩.
     
Die beiden Eckgeneratoren sind nun durch pφ und qφ festgelegt, nur der mittlere Generator bleibt zu bestimmen. Das ist eine deutliche Verengung der neuen Normalform, nicht der endgültige Ausschluss.

**Nachgerechnet (projective.py):** Unter F2 bleiben für die 42 Rang-zwei-Matrizen und die vier möglichen Paarwerte (φ(B₀),φ(B₁)) lokal nur:

| Wertpaar | erlaubte linke Matrizen |
|---|---:|
| (0,0) | 42 |
| (0,1) | 6 |
| (1,0) | 6 |
| (1,1) | 1 |

Summe 55 statt 168. Ein Modell, das diese Bedingungen erfüllt, ist noch kein Verfahren. Die Beschränkung ist zusätzlich zu den tatsächlichen Ausgabeschlüsseln anzuwenden.

**Hergeleitet (explizite neue Schlüsselrichtung):** Sei N=p×q der feste Normalenvektor. Der Vektor L_* · (N·a(v)) liegt in LP₁⊂ℒ, verschwindet auf Y und ist nichtnullig (kein Annullator auf J). Daher liegt er in U. Durch Rückskalierung mit D_λ erhält man
     
    L_*(v) (N·ℓ_t(v)) = v₀v₁ χ_t,
    χ_t = φ(B_{t,0})(N·A_{t,0}) + φ(B_{t,1})(N·A_{t,1}).
     
Die reinen Quadratterme verschwinden durch F2. Weil χ binär und auf Ω getragen ist, folgt χ∈U_r; χ≠0. Diese Richtung ist von der generischen rückskalierten Q_R-Richtung unabhängig, weil Q_R in der direkten Ergänzung von LP₁ liegt. Sie nimmt in U_r (Dimension zwei) also bereits eine komplette feste Schlüsselrichtung ein. Im lokalen Register sind genau acht der 55 Rang-zwei-Typen aktiv für χ, je vier mit Wertpaar (0,1) und (1,0); der Typ (1,1) hat χ=0. Wie jede Nichtnullrichtung in U darf χ nicht auf nur einer einzigen Normalenebene getragen sein (DV §3.1).

Damit kann man in einem späteren simultanen Ausgabelift für diesen Zweig direkt mit **χ plus einer weiteren gemeinsamen U-Koordinate** rechnen, anstatt zwei beliebige bewegliche Referenzen zu postulieren.

## 6. Kontrollen an tatsächlichen Verfahren und Grenzen

**Nachgerechnet:** web.py benutzt die vier öffentlichen Faktorlisten aus erkundung/katalog-export/bausteine/ und dieselbe exakte F₂⁸-Arithmetik wie der Jordan-Pilot. Für die nichtbinären Koeffizienten des 64ers wird t²+t+1=0 ausgewertet. Jede komplette Brent-Identität wird an allen Eingabebasiselementen geprüft. Der Rohraum K₁ wird durch die lokale A₂-Beschreibung in §1 (3 Parameter je Ω, 2 je Y) und anschließenden Ausgabekoeffizientenvergleich berechnet. K₀ ist der Kern der gemeinsamen Normalenausgaben. H₀ folgt durch Koeffizientenvergleich von W_G(z), nicht aus einer angenommenen Konstanz. K_A wird explizit berechnet und K_A∩J an vier gültigen inneren Richtungen geprüft.

| Verfahren | Ω | dim H₀ | dim K₀ | dim K₁ | dim K_A |
|---|---:|---:|---:|---:|---:|
| 64er m13 F₄ | 14 | 3 | 0 | 0 | 0 |
| 79er m16 F₂ | 17 | 5 | 0 | 0 | 0 |
| 89er m18 F₂ | 19 | 5 | 0 | 0 | 0 |
| HK3 modulo 2 | 3 | 1 | 0 | 0 | 0 |

Alle Prüfungen stimmen. Beim F₄-Verfahren ist K₁ hier über dem Erweiterungskörper als Analogie berechnet; der neue binäre Projektivsatz wird nicht als F₄-Satz ausgegeben. Die alten echten oberen Schranken besitzen nur konstante Rohtransporterräume. Also liefert diese Bilanz allein keine Unterscheidung 64 vs. 65. Als nichttriviale Negativkontrolle des Programms wird HK3 durch zwei zusätzliche Kopien eines Rang-eins-Produkts ergänzt (bewusst nicht minimal, weiterhin Brent-korrekt). Dann K₀=0, K₁=4, K_A=2. K_A∩J bleibt null. Dies zeigt, dass die neue Schranke dim K₁≤2 **nicht** allgemein für korrekte Verfahren ohne die straffen Profilbedingungen gilt; die Hypothesen sind wesentlich.

**Offen:** Die h=6-Tafeln bei den beiden u sowie h=7 mit j(ℒ)=2 werden hier nicht aufgezählt. Für h=7,u=2,j(ℒ)=3 verbleibt nur der 8er-Sättigungstyp mit dem Zweipunktmodell aus §5. Die nächste endliche Prüfung wäre:
1. nur in den 328 bekannten 8er-Sättigungsmustern den Zweipunktträger und die beiden Normalformen von §4 einsetzen;
2. die beiden Y-Zusatzblöcke mit exakt z₁ bzw. z₀-φ-Formen wählen;
3. die 55 lokalen Klassen und die fest berechenbare χ-Koordinate gemeinsam im vollständigen 19er-Ausgabelift mit u=2 verwenden. Bei c=4 sind zudem beide Eckgeneratoren fest. Kein neuer globaler Ausschluss behauptet.

## Reproduktion

chatgpt-a2-webs-f2-pruefer.zip enthält die beiden eigenständigen Testprogramme, das wiederverwendete endliche-Körper-/Brent-Modul des Jordan-Piloten, die vier Eingabe-JSONs und Referenzen. Aufruf PYTHONSAFEPATH=1 sh run.sh; voller Lauf ca. 0,6 s, Rückgabecode 0. Es wird keine Zufallsauswahl verwendet. Die neuen allgemeinen Aussagen in §§2–5 sind Prosaherleitungen, die Rechnungen überprüfen die angegebenen lokalen Identitäten und Kontrollfälle, nicht die komplette hypothetische 69er-Kette. Keine Lean-Ausführung; keine Änderung am Repo.
