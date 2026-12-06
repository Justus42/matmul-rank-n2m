Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung zu Fable A₉: Sätze C, A, B und Kubik

## 0. Rahmen und Lesestand

**übernommen (Quelle)** — Repo `Justus42/matmul-rank-n2m`, Zweig `claude/fable-console-vermerk`, nach der im Auftrag genannten Zusammenführung von PR #554. Gelesen wurden der Auftrag `erkundung/char2-allgemein/claude/auftrag-chatgpt-gegenlesung-fable-a9.md`, der Gegenstand `claude/fable-a9-interpolation.md` und die dort zugelassenen Grundlagen `chatgpt-a9-uomega7-defektgerade.md`, `chatgpt-a9-rho1-rho2.md`, `openrouter/astra-a9-rho3.md` und für die Y-Präsentation `chatgpt-a-familie-9-11.md` §3 (Pfade jeweils relativ zu `erkundung/char2-allgemein/`). Keine der ausgeschlossenen Dateien geöffnet. Kein Lean, keine Änderung am Repo. Die abgerufenen Blob-SHAs sind unten angegeben; ein Commit-SHA des Zweigkopfes wurde nicht separat abgefragt. Die Gegenlesung ist eine Prüfung im gemeinsamen SC/FE-Rahmen und übernimmt dessen Eingänge.

| Datei | Blob-SHA |
|---|---|
| `claude/auftrag-chatgpt-gegenlesung-fable-a9.md` | `3dd4448baaef00039f8bade6a1e096722f967473` |
| `claude/fable-a9-interpolation.md` | `b8ede3f5482e1b877c857161c2857d42aac18402` |
| `chatgpt-a9-uomega7-defektgerade.md` | `d4f2451e9edb890d0c46014a56a4eabbe23e25d6` |
| `chatgpt-a9-rho1-rho2.md` | `f35154582d39acc171004c1d972bb7bf3374f9cf` |
| `openrouter/astra-a9-rho3.md` | `f6e008541a3e47b36d4bbb5dbb197c2836c70308` |
| `chatgpt-a-familie-9-11.md` | `8ff42f23bb5a88fdf1d750a7d03d31bca3ee5eea` |

**hergeleitet (Prosa)** — Ergebnis vorweg, in der verlangten Reihenfolge: Satz C trägt. Mehr noch: Die Korangsumme ist **exakt elf**, und jede Klasse benötigt mindestens drei Y-Stellen pro Korang-Einheit. Es gibt höchstens zwölf verschiedene Eigenwerte (statt 22), jede Klasse hat höchstens zwölf Stellen, und die einzelnen Koränge sind höchstens vier. Satz A trägt mit einer expliziten Normalisierungskorrektur in (F2), Satz B trägt, (F12) trägt bei konsistenter Relationsgewichtung. Ein vollständiger Ausschluss des Zweiges u_Ω=7 ist nicht erreicht. Die neue Spektralklassifikation ist eine notwendige Bedingung, keine Existenzbehauptung.

## 1. Kontrollpunkt 1 — Satz C zuerst

### 1.1 (F7), (F8), Schnittdimension und (F9)

**übernommen (Quelle)** — Im Profil A₉ mit Charakteristik 2 und u_Ω=7 gilt dim 𝒱=17, rk π₀=9, V_∞=ker π₀ von Dimension acht, B=(π₀,π₀T,π₀N) und ker B=Fk, k≠0. Die Y-Blockzerlegung ist direkt und T,N sind blocktreu. Für die Ω-Stellen schreibe ich q_L=λ_L a_L⊗ν_L, p_L=λ_L b_L⊗ν_L, ν_L=n_L^[2]. Setze U′=span{(q_L,p_L)} von Dimension sieben. Für die in Fable verwendeten Lifts v_L, ẑ_L gilt Bv_L=(0,q_L,p_L), Bẑ_L=(q_L,p_L,0). Diese Gleichungen sind genau (C4), (8) der Vorarbeiten nach Umstellung in Charakteristik 2 und der Scherung ẑ_L=z_L+b₀,L v_L.

**hergeleitet (Prosa)** — Setze M(x,y)=x²I+xyT+y²N. Für ξ=(x,y)≠0 ist die Abbildung ι_ξ(q,p)=(yq,xq+yp,xp) injektiv: Für y≠0 bestimmt die erste Komponente q und die zweite p; für y=0 bestimmt die zweite q und die dritte p. Also hat B auf 𝒦(ξ)=span{xv_L+yẑ_L}+Fk Bilddimension sieben und Kern exakt Fk. Damit dim 𝒦(ξ)=8, einschließlich der beiden Koordinatenparameter. Die Berechnung

\[
 \pi_0M(x,y)(xv_L+y\hat z_L)
 = x^2yq_L+xy(xq_L+yp_L)+xy^2p_L=0
\]

**hergeleitet (Prosa)** — gilt in Charakteristik 2. Außerdem π₀M(x,y)k=0 wegen Bk=0. Also (F7) und (F8) ohne weitere Voraussetzung an ρ.

**hergeleitet (Prosa)** — Die Begleitmatrix C_P auf X_P² besitzt nach §3.2 der A-Familie die Eigenbasis (z_s,β_s z_s). Für einen Eigenwert β identifiziert der erste Eintrag den β-Eigenraum mit E_β=ker M(β,1). Deshalb dim E_β=m_β (Anzahl der Y-Stellen mit β_s=β), auch bei mehrfachen Eigenwerten und unabhängig davon, ob T,N gemeinsam diagonalisierbar sind. Mit δ_β=9−rk(π₀M(β,1)) gilt

\[
 \dim(V_\infty+\operatorname{im}M)=8+9-\delta_\beta=17-\delta_\beta,
\]
\[
 \dim(V_\infty\cap\operatorname{im}M)=8-m_\beta+\delta_\beta.
\]

**hergeleitet (Prosa)** — Da M𝒦⊆V_∞∩im M und dim 𝒦=8, folgt dim(𝒦∩E_β)≥m_β−δ_β. Insbesondere m_β−δ_β≤8. Diese Dimensionsrechnung enthält keinen generischen Rangvorbehalt.

**hergeleitet (Prosa)** — Für s∈Y mit β_s=β gilt Bz_s=(q_s,βq_s+p_s,βp_s)=ι_(β,1)(q_s,p_s). Setze Π_β=span{(q_s,p_s):s∈Y_β}, e_β=dim(E_β∩Fk)∈{0,1}. Die lineare Abbildung E_β→Π_β, e↦ι_(β,1)⁻¹Be, ist wohldefiniert, surjektiv und hat Kern E_β∩Fk. Also dim Π_β=m_β−e_β. Auf 𝒦∩E_β liegt ihr Bild in U′∩Π_β; ihr dortiger Kern ist ebenfalls E_β∩Fk, weil k∈𝒦. Daraus folgt

\[
 \dim(U'\cap\Pi_\beta)\ge m_\beta-\delta_\beta-e_\beta,
 \qquad \dim\Pi_\beta-\dim(U'\cap\Pi_\beta)\le\delta_\beta.
\]

**hergeleitet (Prosa)** — Damit ist (F9) richtig; insbesondere muss e_β nicht null sein und wird auf beiden Seiten korrekt abgezogen.

### 1.2 Die 34 gepaarten Y-Zeilen und (F10)

**übernommen (Quelle)** — A-Familie §3.2: W⊕βW=F^Y, |Y|=34=2 dim 𝒱; die 34 Paare (z_s,β_s z_s) sind eine Basis von 𝒱². Dies ist stärker als die bloße Aussage, dass die z_s 𝒱 aufspannen.

**hergeleitet (Prosa)** — Die Abbildung L:𝒱²→F⁹⊕F⁹, L(v,w)=(π₀v,π₀w+π₀Tv), ist surjektiv: Zuerst wähle v für die gewünschte erste Komponente, dann w für die zweite. Auf der genannten Basis hat sie Werte (q_s,β_s q_s+π₀Tz_s)=(q_s,p_s). Folglich spannen die 34 gepaarten Zeilen wirklich F¹⁸. Im Quotienten F¹⁸/U′ von Dimension elf spannen die Bilder der Π_β. Mit (F9) folgt ∑δ_β≥11. Dies ist (F10).

### 1.3 (16) und (F11)

**hergeleitet (Prosa)** — Ich überprüfe (16) in der zugelassenen Vorarbeit `chatgpt-a9-rho1-rho2.md`, §2.4. Sei G eine beliebige projektive Gerade. Angenommen π₀ auf der Summe der Blöcke außerhalb G wäre nicht surjektiv. Dann existiert ξ≠0 auf F⁹, sodass der zugehörige J-Vektor j=Qξ auf Y nur auf G getragen ist. Multipliziert man mit einer Geradengleichung ℓ_G(a), so liegt das Ergebnis in S, verschwindet auf Y und ist wegen U=0 null. Die formale Präsentation J=HP₁ ist injektiv und der quadratische Kern ist genau die reine Diagonalrelation F·(X₀²,X₁²,X₂²). Also müsste ℓ_G die drei Koordinatenquadrate zugleich teilen, falls ℓ_Gj ein nichtnulliges Vielfaches dieser Relation wäre. Das ist unmöglich; im Nullfall folgt j=0, ebenso unmöglich. Daher ist π₀ auf dem Komplement von X_G surjektiv. Durch Ergänzen einer beliebigen Komponente in X_G erhält man einen Vektor aus V_∞. Dies liefert pr_X_G V_∞=X_G.

**hergeleitet (Prosa)** — Für M=M(β,1) sei L_β=(im M)^⊥⊆𝒱* der linke Nullraum, von Dimension m_β. Die Linearformen aus L_β, welche auf V_∞ verschwinden, sind genau diejenigen der Form χπ₀ mit χπ₀M=0; ihre Dimension ist δ_β. Weil M blocktreu ist, ist der Teil von L_β mit Träger auf G von Dimension m_β,G: Auf jedem Block entspricht die linke Nullität der rechten, letztere ist die lokale Eigenwertvielfachheit der Begleitmatrix. Nach (16) bleibt die Restriktion dieses Teilraums auf V_∞ injektiv. Daher rk(L_β→V_∞*)≥m_β,G für jede G, also δ_β≤m_β−max_G m_β,G. Das ist (F11). Entscheidend ist die Anzahl der Stellen mit β auf den Blöcken der Geraden, nicht bloß die Anzahl verschiedener Punkte.

**hergeleitet (Prosa)** — Jede Klasse mit höchstens zwei Stellen ist auf einer Geraden getragen, auch wenn beide im selben Block liegen. Für diese Klassen ist δ_β=0. Dasselbe gilt für jede kollinear getragene Klasse. Eine beitragende Klasse benötigt mindestens drei verschiedene nichtkollineare Punkte. Bei 34 verschiedenen β sind alle m_β=1, also δ_β=0 für alle β, im Widerspruch zu (F10). Der Ausschluss benutzt ρ nirgends. Fables Folgerung von höchstens 22 Werten ist ebenfalls richtig: Bei Σ_{m≥3}(m−2)≥11 gibt es mindestens eine beitragende Klasse und daher insgesamt mindestens zwölf Wiederholungen Σ(m−1). Im Folgenden wird diese Grenze wesentlich verschärft.

### 1.4 Neue Verschärfung I: exakte Korangsumme und Quotientenzerlegung

**hergeleitet (Prosa)** — Definiere H_β={χ∈(F⁹)*:χπ₀M(β,1)=0}, dim H_β=δ_β. Die folgende lineare Funktionalabbildung auf dem gepaarten Zeilenraum ist injektiv in χ:

\[
 f_{\beta,\chi}(q,p)=\chi(\beta q+p),\qquad \chi\in H_\beta. \tag{G1}
\]

**hergeleitet (Prosa)** — Für Y-Stellen gilt π₀M(β,1)z_s=(β+β_s)(βq_s+p_s). Deshalb annihiliert f_β,χ alle Π_γ für γ≠β. Fable benutzt für Ω in §4 nur die Gleichung auf z_L, welche beim Parameter b₀,L=β keine Information liefert. Stattdessen darf man auf v_L aus (F1) auswerten:

\[
 \pi_0M(\beta,1)v_L=\beta q_L+p_L.
\]

**hergeleitet (Prosa)** — Also annihiliert f_β,χ **sämtliche Ω-Paare**, auch wenn b₀,L=β. Mit A_β={f_β,χ:χ∈H_β} gilt A_β⊆(U′)^⊥. Diese Teilräume summieren sich direkt: Aus Σ f_β,χβ=0 folgt durch Auswertung auf Π_γ, dass f_γ,χγ auch Π_γ annihiliert. Es annihiliert damit alle Y-Paare, welche F¹⁸ aufspannen; also f_γ,χγ=0. Damit Σδ_β≤dim (U′)^⊥=11. Zusammen mit (F10) folgt

\[
 \boxed{\sum_\beta\delta_\beta=11,\qquad (U')^\perp=\bigoplus_\beta A_\beta.} \tag{G2}
\]

**hergeleitet (Prosa)** — Dual wird F¹⁸/U′ zur direkten Summe der Bilder Q_β=(Π_β+U′)/U′, und dim Q_β=δ_β. Denn diese Räume spannen den Quotienten und die Summe ihrer Dimensionen ist nach (F9) höchstens elf. Damit hält (F9) sogar mit Gleichheit. Die in §1.1 verwendeten Dimensionsabschätzungen werden ebenfalls Gleichheiten:

\[
 \dim(\mathcal K(\beta,1)\cap E_\beta)=m_\beta-\delta_\beta,
 \qquad M(\beta,1)\mathcal K(\beta,1)=V_\infty\cap\operatorname{im}M(\beta,1). \tag{G3}
\]

**hergeleitet (Prosa)** — Nachweis der ersten Gleichheit: Das Bild von 𝒦∩E_β hat Dimension mindestens m_β−δ_β−e_β und liegt in U′∩Π_β, dessen Dimension jetzt genau dieser Zahl entspricht. Sein Kern ist e_β-dimensional. Die zweite Gleichheit folgt durch Rang-Nullität und die Schnittdimension. Eine Klasse mit δ_β=0 hat also Π_β⊆U′, nicht bloß eine schwache Rangbedingung.

### 1.5 Neue Verschärfung II: Brent liefert m_β≥3δ_β

**hergeleitet (Prosa)** — Dies ist die direkte Ausführung des in Fables Lücke (a) vorgeschlagenen Rechtsinputs, ohne dass G aus Satz A benötigt wird. Identifiziere χ∈H_β mit einem Zeilenvektor der Länge neun. In der Brent-Konvention der A-Familie wird die rechte Eingabe einer Stelle durch p_s auf der ersten und q_s auf der zweiten Zeile ausgewertet. Für die Matrix

\[
 Y_\chi=\begin{pmatrix}\chi\\ \beta\chi\end{pmatrix}
\]

**hergeleitet (Prosa)** — ist der rechte Skalarfaktor genau f_β,χ(q_s,p_s). Nach (G1) verschwinden alle Summanden außerhalb Y_β, einschließlich aller Ω-Summanden. Bezeichne den Ausgabevektor der Stelle mit Γ_s∈F^{3×9}. Für beliebige linke Eingaben X∈F^{3×2} gilt daher die originale Matrixmultiplikationsidentität

\[
 X Y_\chi=\sum_{s\in Y_\beta}\langle P_s,X(1,\beta)^T\rangle
                 f_{\beta,\chi}(q_s,p_s)\,\Gamma_s. \tag{G4}
\]

**hergeleitet (Prosa)** — Auf der linken Seite steht (X(1,β)^T)⊗χ. Der Vektor X(1,β)^T durchläuft ganz F³. Lässt man außerdem χ durch H_β laufen, so spannen die linken Seiten einen Raum der Dimension 3δ_β. Die rechte Seite liegt im Span von m_β Ausgabevektoren. Also

\[
 \boxed{m_\beta\ge 3\delta_\beta.} \tag{G5}
\]

**hergeleitet (Prosa)** — Diese Argumentation verwendet die tatsächlichen Brent-Gleichungen des Profils, nicht nur den isolierten Y-Begleitmatrixansatz. Die rechte Parametrisierung ist bei der hier verwendeten p,q-Konvention (1,β)^T⊗χ; Fables Schreibweise (β,1)^T⊗χ entspricht der umgekehrten Zeilenordnung. Entscheidend ist die explizite Paarung βq+p.

**hergeleitet (Prosa)** — Definiere ε_β=m_β−3δ_β≥0. Mit Σm_β=34 und (G2) folgt exakt

\[
 \boxed{\sum_\beta\varepsilon_\beta=1.} \tag{G6}
\]

**hergeleitet (Prosa)** — Die gesamte Spektralstruktur reduziert sich damit auf folgende Alternativen. Jede beitragende Klasse hat m_β=3δ_β, bis auf höchstens eine Klasse mit m_β=3δ_β+1. Entweder liegt die einzige zusätzliche Stelle in einer solchen beitragenden Klasse, oder es gibt genau eine nichtbeitragende Klasse mit m_β=1 und alle beitragenden Klassen haben m_β=3δ_β. Insgesamt gibt es höchstens zwölf verschiedene Werte. Für jede gesättigte Klasse (ε_β=0) sind ihre Γ_s eine Basis von F³⊗H_β: (G4) zeigt, dass sie diesen Raum enthalten, und die Anzahl der Vektoren ist gleich dessen Dimension. Im Ausnahmefall ε_β=1 hat ihr Span höchstens eine zusätzliche Dimension. Diese Aussage über die Ausgabevektoren ist stärker als eine reine Häufigkeitszählung.

**hergeleitet (Prosa)** — Aus der Schnittdimension in §1.1 folgt 2δ_β+ε_β=m_β−δ_β≤8. Also δ_β≤4 und m_β≤12 (bei δ_β=4 muss ε_β=0 gelten). Ferner: Wenn M(β,1)k≠0, liegt k nicht im Schnitt 𝒦∩E_β und dessen Dimension ist höchstens sieben. Dann gilt δ_β≤3. Ein Korang vier erfordert nach (G3) sogar 𝒦(β,1)⊆E_β, d.h. M(β,1)k=0 und Ψ_L(β,1)=0 für sämtliche L. Das ergibt folgende zusätzliche Verzweigung ohne Computersuche:

| ρ | Mögliche gemeinsame Nullstellen von M(x,y)k | Spektralfolge |
|---:|---|---|
| 1 | höchstens zwei | höchstens zwei Klassen mit δ=4; mindestens drei beitragende Klassen |
| 2 | höchstens eine | höchstens eine Klasse mit δ=4; mindestens vier beitragende Klassen |
| 3 | keine | δ≤3 für jede Klasse; mindestens vier beitragende Klassen |

**hergeleitet (Prosa)** — Für die Nullstellenzahl gilt: k≠0 schließt (1:0) aus; bei ρ=1 ist M(x,y)k ein nichtnulliges skalares homogenes Polynom zweiten Grades mal k, bei ρ=2 spannen seine skalaren Komponenten einen zweidimensionalen Raum von binären Quadriken und können höchstens eine gemeinsame projektive Nullstelle haben; bei ρ=3 ist der Koeffizientenraum voll. Die Mindestanzahl der Klassen folgt aus Σδ=11. Bei ρ=2 könnten drei Klassen höchstens 4+3+3=10 liefern. Insbesondere sind bei genau drei beitragenden Klassen notwendig ρ=1 und das Korangprofil (4,4,3); ihre Stellenzahlen sind (12,12,9), mit einer zusätzlichen Stelle entweder bei der dritten Klasse oder in einer Einerklasse. Keine solche Zahlenverteilung wird als realisierbar behauptet.

### 1.6 Lücke (a): reicht die Verschärfung für den vollständigen Ausschluss?

**hergeleitet (Prosa)** — Für G=(g₁,g₂) aus (F5) setze X₀=[g₁ g₂] und g_β=g₁+βg₂. Die Kombination von (G4) mit Satz A ergibt für jede χ∈H_β

\[
 g_\beta\otimes\chi=\sum_{s\in Y_\beta}g_\beta(P_s)f_{\beta,\chi}(q_s,p_s)\Gamma_s. \tag{G7}
\]

**hergeleitet (Prosa)** — Bei Rang X₀=2 ist g_β≠0 für alle β; bei Rang eins kann es für höchstens einen endlichen Parameter verschwinden. Für gesättigte Klassen ist (G7) die Entwicklung im oben gefundenen Ausgabebasisraum. Dies ist eine zusätzliche exakte Verknüpfung der globalen Rahmenrelation mit den Spektralklassen, jedoch noch kein Widerspruch.

**hergeleitet (Prosa)** — Im Sonderfall Υ_P=ℓ(P)I aus Satz B erhält man für einen gemeinsamen lokalen T_P,N_P-Eigenvektor mit den zwei verschiedenen Begleitwurzeln β,γ die Geradengleichung

\[
 (\beta+\gamma)g_1(P)+\beta\gamma g_2(P)=\ell(P). \tag{G8}
\]

**hergeleitet (Prosa)** — Falls diese Linearform nicht identisch null ist, liegen alle solchen Richtungen zum selben Wurzelpaar auf der entsprechenden Geraden. Das gilt insbesondere an Einerblöcken und bei skalaren Zweierblockoperatoren. Für nicht gemeinsam diagonalisierbare T_P,N_P darf man diese Zuordnung zu Wurzelpaaren nicht voraussetzen. Auch kann (G8) eine identisch verschwindende Linearform sein. Eine Klassifikation über (G6), (G8), (16) und die zehn kubisch unabhängigen Normalen wäre ein nächster Test, aber aus den gelesenen Bedingungen folgt hier keine fertige Unverträglichkeit.

**offen** — Lücke (a) ist damit in ihrer ursprünglichen Form erheblich verkleinert: Es reicht nicht mehr, beliebige große nichtkollineare Klassen zu untersuchen; fast jede Klasse muss den minimalen Brent-Ausgabebudgetwert exakt treffen. Noch fehlt ein Nachweis, dass diese gesättigten Klassen mit (F6), der Kubikbedingung und der lokalen Ω-Interpolation unverträglich sind. Schon numerisch ist z.B. das Profil mit elf beitragenden Klassen, jeweils δ=1, und Stellenzahlen zehnmal 3, einmal 4, mit (G2), (G5), (G6) und den elementaren Dimensionsgrenzen verträglich. Das ist kein geometrisches Beispiel und kein Gegenbeispiel, sondern zeigt nur, weshalb diese Zahlenungleichungen allein keinen Widerspruch liefern. Ich benutze keine zusätzlichen FE/SC-Beschränkungen, die in den zugelassenen Grundlagen nicht ausgeführt sind.

**hergeleitet (Prosa)** — **Urteil Kontrollpunkt 1: trägt.** (F7)–(F11) halten einschließlich der Folgerung für 34 verschiedene β bei allen ρ. Die Verbesserung (G2)–(G6) ist neu in dieser Gegenlesung. Fables Aussage über die Ω-Stellen mit b₀≠β lässt sich zu allen Ω-Stellen verschärfen. Die vollständige Lücke (a) bleibt offen.

## 2. Kontrollpunkt 2 — Satz A, Viererfall und Hopf

### 2.1 Der Viererfall (F2), (F3)

**hergeleitet (Prosa)** — Betrachte einen minimalen nichtnulligen Relationsträger in einer Menge konkurrenter Geraden. Die Geraden sind verschieden, ihre Normalen liegen in einer zweidimensionalen Ebene; dasselbe gilt für ihre Frobeniusbilder. Bei ein oder zwei Stellen verhindert die Unabhängigkeit der ν_i die Relation. Bei drei Stellen liefert der Koeffizientenvergleich bei einer Basis ν₁,ν₂ proportionale M_i, unmöglich wegen verschiedener Kerne. Höchstens vier Stellen sind erlaubt (Kubikbedingung, auch nach Erweiterung zum algebraischen Abschluss).

**hergeleitet (Prosa)** — Im Viererfall sei jeder μ_i≠0. Die vier ν_i sind paarweise nicht proportional; beim Auflösen der Relation nach M₁,M₂ bezüglich M₃,M₄ entstehen M_i=u_iM₃+w_iM₄ (i=1,2), alle u_i,w_i≠0. Zur Rechtfertigung: Schreibe ν₃,ν₄ in der Basis ν₁,ν₂, ihre vier Koeffizienten sind nichtnullig; der Vergleich ergibt u_i,w_i durch Multiplikation mit μ₃/μ_i bzw. μ₄/μ_i (Vorzeichen in Charakteristik 2 ohne Wirkung). M₃ und M₄ sind linear unabhängig, da sie Rang zwei und verschiedene Kerne haben.

**hergeleitet (Prosa)** — Wähle eine Basis im dreidimensionalen Punktraum so, dass der gemeinsame Schnittpunkt e₂ ist und die Kovektoren n₃=(0,1,0), n₄=(1,0,0) sind. Die Normalen transformieren kontragradient, und die ν transformieren durch das entsprechende quadrierte invertierbare Koordinatenwechselmatrix-System; die Tensorrelation bleibt gültig. Dann

\[
 M_3^T\xi=(\alpha(\xi),0,\gamma(\xi)),\quad
 M_4^T\xi=(0,\alpha'(\xi),\gamma'(\xi)).
\]

**hergeleitet (Prosa)** — Wegen Rang zwei sind α und α′ nichtnullig. Für i=1,2 ist n_i=(s_i,t_i,0) bis auf Skalar mit s_it_i≠0. Die Kerngleichung für M₁ lautet s₁u₁α+t₁w₁α′=0, also α′=cα mit c≠0. Damit folgt für beide i die Gleichung s_i u_i+c t_i w_i=0. In Charakteristik zwei ergibt dies n_i ∝ (c w_i,u_i,0). **Die Gleichheit (F2) setzt hier eine Normierung der Normalen voraus.** Schreibe zunächst n_i=d_i(c w_i,u_i,0), d_i≠0. Dann

\[
 \nu_i=d_i^2(u_i^2\nu_3+c^2w_i^2\nu_4).
\]

**hergeleitet (Prosa)** — Ersetze in der Tensorrelation μ_i durch μ_i d_i² für i=1,2 bzw. normiere n_i um und absorbriere den inversen Faktor in das jeweilige Zeilengewicht. Da die Produkte μ_iν_i unverändert bleiben, ändert sich die Relation nicht; insbesondere bleiben u_i,w_i als Koeffizienten der unveränderten M_i dieselben. Erst mit dieser expliziten Konvention gilt (F2) wörtlich. Für i=3,4 kann die Normierung analog vor dem Koeffizientenvergleich erfolgen.

**hergeleitet (Prosa)** — Bei M₃⊗ν₄ ergibt sich, nach Division durch c², Σ_{i=1,2} μ_i u_i w_i²=0; bei M₄⊗ν₃ ergibt sich Σ μ_i w_i u_i²=0. Hier bezeichnet μ_i bereits die umnormierten Gewichte. Mit X_i=μ_i u_i w_i sind dies exakt (F3). Die vier Basistensoren M_j⊗ν_k, j,k∈{3,4}, sind unabhängig. Die Determinante w₁u₂+w₂u₁ ist nichtnullig: Wäre sie null, so wären (w₁,u₁) und (w₂,u₂) proportional und daher n₁ und n₂ proportional, entgegen der Verschiedenheit. Das homogene System hat nur X₁=X₂=0; da alle u_i,w_i≠0, folgt der Widerspruch zu μ_i≠0. Die Frobeniusquadrate sind in diesem Schritt wesentlich. Ohne sie liefert der entsprechende Vergleich nur dieselbe gemischte Gleichung zweimal.

### 2.2 (F4): Hopf-Schritt ohne externes Lemma

**hergeleitet (Prosa)** — Setze R=ker[μ↦Σ μ_L M_L⊗ν_L], dim R=3 (die Faktoren λ_L sind in R absorbiert), κ=ker[μ′↦Σ μ′_L M_L]. Für θ∈(F³)* und μ∈R gehört das komponentenweise Produkt (θ(ν_L)μ_L)_L zu κ durch Kontraktion der Relationsgleichung. Nach Körpererweiterung zum algebraischen Abschluss ist diese bilineare Abbildung nullteilerfrei: Sind θ,μ beide nichtnullig und alle Produkte null, liegt der Träger von μ in der Menge θ(n_L^[2])=0. Da dort θ(n^[2])=(p·n)² mit p≠0, sind die betreffenden Geraden konkurrent. Lemma 1 schließt eine solche Relation aus. Das gilt über dem Abschluss, weil Kubik-Unisolvenz und Rangbedingungen unter Körpererweiterung erhalten bleiben. Die Verwendung des Abschlusses ist wesentlich; es wird nicht angenommen, dass F selbst perfekt ist.

**hergeleitet (Prosa)** — Hopf hier direkt: Die linearisierte Abbildung von S₁⊗R nach κ hat einen Kern, dessen Projektivierung die Segre-Varietät der nichtnulligen zerlegbaren Tensoren nicht trifft. Diese hat Dimension dim S₁+dim R−2=4 in P⁸. Wäre der Bildrang höchstens vier, hätte der projektive Kern Dimension mindestens vier, und nach der projektiven Dimensionsungleichung müssten sich die beiden abgeschlossenen Mengen über dem algebraischen Abschluss treffen. Also ist der Bildrang mindestens fünf. Dieselbe Dimensionsrechnung gibt im allgemeinen Fall R≠0 Bildrang ≥dim S₁+dim R−1. Folglich dim κ≥5 und rk{M_L}≤10−5=5, bzw. allgemein rk{M_L}≤u_Ω−2 unter denselben Lemma-Voraussetzungen. Der Rang wird wieder über F gelesen, da alle Matrizen über F definiert sind. Damit (F5), insbesondere die Existenz eines nichtnulligen F-rationalen G.

**hergeleitet (Prosa)** — **Urteil Kontrollpunkt 2: trägt mit Korrektur.** (F2) braucht die ausdrücklich beschriebene projektive Normierung bzw. Aufnahme der Faktoren d_i² in μ_i. Danach sind (F3), die Determinante und der Hopf-Schritt richtig. Die Korrektur ändert das Resultat nicht. Keine Aussage, dass Rahmenrang ≤5 allein hinreichend ist.

## 3. Kontrollpunkt 3 — Satz B, (F6)

**hergeleitet (Prosa)** — Für Λ(v)=g₁⌟π₀Tv+g₂⌟π₀Nv liefert (F1) Λ(v_L)=λ_L(g₁(a_L)+g₂(b_L))ν_L=0. Ferner Λ(k)=0 wegen Bk=0. Die v_L modulo Fk spannen V_∞/Fk, damit verschwindet Λ auf ganz V_∞. Da π₀:𝒱→F⁹ surjektiv ist, existiert genau eine lineare Abbildung Υ:F⁹→F³ mit Λ=Υπ₀. Dies ist der elementare Quotientenfaktor, ohne zusätzliche Wahl von Lifts.

**hergeleitet (Prosa)** — In einem Y-Block X_P schreibe v=P²⊗g, g∈G_P, P₀=1. Dann π₀v=P⊗g und π₀Tv=P⊗T_Pg, entsprechend für N. Die Identifikation von X_P mit G_P wird im Folgenden stillschweigend benutzt. Einsetzen ergibt g₁(P)T_Pg+g₂(P)N_Pg=Υ_Pg, mit Υ_Pg=Υ(P⊗g). Weil T_P,N_P G_P erhalten, erhält Υ_P ebenfalls G_P. Ferner ist P↦Υ_P linear.

**hergeleitet (Prosa)** — Auf ẑ_L ergibt (F1) Λ(ẑ_L)=g₁⌟p_L=λ_L g₁(b_L)ν_L und π₀ẑ_L=q_L=λ_L a_L⊗ν_L. Division durch λ_L≠0 liefert Υ_{a_L}ν_L=g₁(b_L)ν_L. Auch der Eigenwert null ist erlaubt. Die zweite Gleichung in (F6) ist also richtig.

**hergeleitet (Prosa)** — Am Zweierblock ist G_P=(P^[2])^⊥, daher folgt aus der Invarianz unmittelbar (P^[2])^T Υ_P=c_P(P^[2])^T in Spaltenkonvention; die Koeffizienten können null sein. Am Einerblock G_P=Fg_P sind T_P=t_P I und N_P=n_P I. Wegen der Begleitmatrixdiagonalisierbarkeit besitzt X_P² zwei verschiedene Eigenwerte β,β′ (eine Begleitmatrix eines monischen quadratischen Polynoms ist bei einer doppelten Nullstelle nicht skalar). Daher t_P=β+β′, n_P=ββ′ in Charakteristik zwei. Die Einschränkung von Υ_P hat genau den behaupteten Eigenwert. Bei einem Zweierblock darf man dagegen nicht ohne weitere Prüfung aus Begleitmatrixdiagonalisierbarkeit gemeinsame Diagonalisierbarkeit von T_P,N_P folgern. Fables eigentliche Zweierblockaussage tut das nicht.

**hergeleitet (Prosa)** — Auch die zusätzliche parameterabhängige Λ₁-Aussage stimmt mit der angegebenen Rangvoraussetzung. Für w_L=xv_L+yẑ_L ist π₀w_L=yq_L, π₀Tw_L=xq_L+yp_L. Daher Λ₁^ξ(w_L)=y²(g₁⌟q_L+g₂⌟p_L)+2xy g₂⌟q_L=0. Auf k verschwindet sie ebenfalls. Ist rk π₀M(ξ)=9, so gilt wegen (F8) und dim 𝒦=8 bereits ker π₀M(ξ)=𝒦(ξ). Folglich faktorisiert Λ₁^ξ eindeutig über die surjektive π₀M(ξ), nicht notwendig über π₀ allein. Für Rangabfälle ist diese Behauptung ohne weitere Rechnung nicht zulässig. Da π₀M(1,0)=π₀, existiert jedenfalls ein Parameter mit dem erforderlichen Rang.

**hergeleitet (Prosa)** — **Urteil Kontrollpunkt 3: trägt.** Die Faktorisation und sämtliche genannten Einer- und Zweierblockfolgerungen sind richtig. Die Zusatzfamilie muss wie bei Fable auf den Rang-neun-Bereich beschränkt bleiben. Ob Υ skalar sein muss, entscheidet die reine Invarianz nicht allgemein; siehe §5.2.

## 4. Kontrollpunkt 4 — Kubik (F12)

**hergeleitet (Prosa)** — Für Ψ_L(x,y)=M(x,y)(xv_L+yẑ_L) folgt aus (F8), dass die kubischen Werte in V_∞ liegen. Die von Fable ausdrücklich vorausgesetzten Relationen Σ μ_L v_L=c k, Σ μ_Lẑ_L=c′ k liefern durch Linearität

\[
 \sum_L\mu_L\Psi_L(x,y)=M(x,y)((cx+c'y)k)=(cx+c'y)K_2(x,y),
 \qquad K_2(x,y)=M(x,y)k.
\]

**hergeleitet (Prosa)** — Das ist (F12). Zur Gewichtung: Wird R wie in §1 Fables mit absorbiertem λ_L definiert, muss für diese beiden Liftsummen das Gewicht μ_L/λ_L verwendet werden. Alternativ definiere den Relationsraum direkt als ker[(μ_L)↦Σ μ_L(q_L,p_L)] und verwende μ_L durchgehend. Dann folgen beide Voraussetzungen aus (F1) und ker B=Fk. Bei zusätzlicher Umnormierung der Normalen wie in §2.1 sind die Gewichte entsprechend mitzutransformieren. Ich prüfe hier wie verlangt nur (F12), nicht die danach behauptete weitergehende Parameterkopplung an Markierungen.

**hergeleitet (Prosa)** — **Urteil Kontrollpunkt 4: trägt mit notationaler Korrektur.** Die Gleichung selbst ist exakt. Die Relation muss in der Gewichtskonvention der tatsächlichen q_L,p_L und Lifts gelesen werden; die absorbierten λ-Gewichte dürfen nicht unverändert als Liftgewichte benutzt werden.

## 5. Kontrollpunkt 5 — endliche Rechnungen

**hergeleitet (Prosa)** — Alle folgenden Rechnungen sind ausgeführte Python-Tests ohne Zusatzpakete. Feldarithmetik über binäre Polynombasen, Addition XOR, Multiplikation modulo t²+t+1, t³+t+1 bzw. t⁴+t+1. Rang durch exakte Elimination im jeweiligen endlichen Körper. Der vollständige Code und die unveränderte Rohausgabe stehen im Anhang. Die Stichproben sind mit festen Seeds reproduzierbar, keine vollständigen Aufzählungen. Es wurden keine Dateien außerhalb des Auftrags als Datenquelle benutzt.

### 5.1 Isoliertes Rahmenproblem GF(4), GF(8)

**hergeleitet (Prosa)** — Je Körper zwei Serien mit je 1200 akzeptierten Mengen von zehn verschiedenen projektiven Normalen, deren Kubikauswertungsmatrix Rang zehn hat. Die Spaltenmonome sind die neun n_i n_j² sowie n₀n₁n₂. Modus 0 wählt auf jeder Normalenebene zwei zufällige unabhängige Vektoren und skaliert sie unabhängig. Modus 1 erzwingt zusätzlich eine feste Rang-zwei-Hyperebenenrelation a₀+b₁=0 (die a₀=1-Normierung wird beim isolierten Rahmenproblem absichtlich nicht verlangt). Getestet wird der Rang der zehn M_L⊗ν_L sowie der zehn M_L. Dieses Vorgehen sucht zufällige Rahmen, nicht sämtliche Lösungen der Rang-sieben-Bedingung.

**hergeleitet (Prosa)** — Die Rohausgabe im Anhang enthält in beiden Körpern und beiden Serien ausschließlich gepaarten Rang zehn. In der unbeschränkten GF(4)-Serie tritt zweimal Rahmenrang fünf und sonst sechs auf; in den eingeschränkten Serien ist der Rahmenrang jeweils fünf. Insgesamt wurde kein Beispiel mit gepaartem Rang sieben gefunden. Damit liegt kein Gegenbeispiel zu Satz A vor, aber auch keine nichtvakuose numerische Instanz seines kritischen Eingangs. Das negative Ergebnis ist insbesondere **kein** Nachweis, dass das isolierte Rahmenproblem unlösbar ist. Eine gezielte Suche im Rang-sieben-Ort oder eine vollständige algebraische Eliminierung bleibt offen.

**übernommen (Quelle)** — Für einen vollständig rationalen FE-Rahmen über GF(4) greift unabhängig davon bereits Astras Punktzählung: mindestens neun Y-Punkte und zehn verschiedene Ω-Punkte, keine gemeinsame Faser, aber nur 16 affine Punkte. Dies betrifft nicht das isolierte Rahmenproblem, in dem jene Zusatzbedingungen fehlen.

### 5.2 Υ-Test für Y-Blocksysteme

**hergeleitet (Prosa)** — Für jeden Block X_P=P²⊗G_P werden die linearen Gleichungen h^TΥ_Pg=0 für eine Basis g von G_P und alle h∈G_P^⊥ aufgestellt. Die 27 Unbekannten sind die Koeffizienten von P↦Υ_P∈Mat₃. Die Skalarlösungen Υ_P=ℓ(P)I bilden stets einen dreidimensionalen Teilraum. Jeder Einer- und Zweierblock liefert höchstens dim G_P(3−dim G_P)=2 unabhängige Gleichungen, also ist dim Lösungsraum≥27−2·#P. Insbesondere kann bei neun oder zehn Blöcken der reine Invarianztest niemals nur Skalarlösungen liefern. Das gilt ohne Feldspezialisierung.

**übernommen (Quelle)** — Astras GF(16)-System ist die Menge der neun Punkte des Fermat-Hermiteschen Systems ΣP_i³=0 über dem Unterkörper GF(4), im GF(16)-Feld realisiert, mit Einerblock am Punkt (0,1,1) und Richtung (1,0,0); sonst volle Zweierblöcke. Ich rekonstruiere diese Daten unmittelbar aus dieser Definition, nicht aus weiteren Dateien. Die Normalisierung der übrigen projektiven Repräsentanten entspricht der im Code verwendeten Projektivebenenliste.

**hergeleitet (Prosa)** — Die Rechnung liefert für dieses System dim 𝒱=17, Rang der gekoppelten q-Blockbilder neun und Minimum neun für die q-Ränge auf den Komplementen sämtlicher projektiver Geraden (entspricht (16)). Der Υ-Lösungsraum hat Dimension neun, also sechs Dimensionen über den Skalarlösungen hinaus. Für GF(8) habe ich zusätzlich je ein direktes System mit zehn, zwölf und siebzehn verschiedenen affinen Punkten erzeugt, jeweils 17 Blockdimensionen und mit Komplement-Rang neun an jeder Geraden. Die Υ-Dimensionen sind sieben, drei und drei. In den letzten beiden Beispielen bleiben exakt Skalarlösungen; im Zehnpunktfall ist das unmöglich. Diese drei Beispiele sind keine vollständige Klassifikation der GF(8)-Blocksysteme.

**hergeleitet (Prosa)** — Zum projektiven GF(16)-System: Die Codeberechnung verwendet P⊗g statt einer Kontraktion in einem Chart, der einzelne P₀=0 enthalten könnte. Dies ist zulässig für diese Rangtests: Es existiert eine Gerade ohne einen der neun Punkte (273 Geraden, jeder Punkt auf 17, also höchstens 153 getroffene Geraden). Nach Wechsel zu diesem affinen Chart ändern sich die P⊗g-Räume durch gemeinsame invertierbare Transformationen auf den Tensorfaktoren und nichtnullige Skalierungen je Punkt. Ebenso werden Υ-Variablen invertierbar transformiert. Damit sind die getesteten Rang- und Invarianzbedingungen chartunabhängig. Keine affine FE-Ω-Ergänzung wird dadurch behauptet.

**offen** — Der Test prüft allein die Invarianz Υ_P G_P⊆G_P. Die zusätzliche Gleichung in (F6) an Ω und die Gleichung g₁(P)T_P+g₂(P)N_P=Υ_P|G_P mit demselben G wurden nicht in eine vollständige Operatorinterpolation integriert. Astra beschreibt sein GF(16)-System ausdrücklich als nicht fortsetzbaren Zwischenkandidaten; das neue Ergebnis widerspricht dem nicht.

### 5.3 Spektraltest

**hergeleitet (Prosa)** — Für die vier oben beschriebenen direkten Blocksysteme wähle ich in jeder Basisrichtung von G_P zufällig zwei verschiedene Wurzeln β₁,β₂ im jeweiligen Körper. Setze T,N diagonal in dieser Basis mit Einträgen β₁+β₂ bzw. β₁β₂. Damit sind alle Begleitmatrizen über dem Körper diagonalisierbar (auf jeder Richtung zwei verschiedene Wurzeln), und der lokale Spektraltest wird exakt erfüllt. Für jeden Eigenwert β wird δ_β aus den q-Zeilen aller Basisrichtungen berechnet, die β nicht als eine ihrer beiden Wurzeln besitzen: M(β,1) wirkt auf jeder dieser Richtungen mit einem nichtnulligen Skalar und auf den anderen mit null. m_β ist die Anzahl der Richtungen mit Wurzel β, was hier genau der Stellenvielfachheit entspricht. (F11) wird durch vollständige Auswertung aller projektiven Geraden getestet. Das ist eine spezialisierte, gemeinsam diagonal realisierte Operatorstichprobe, nicht die Gesamtheit aller diagonalisierbaren Begleitmatrizen.

**hergeleitet (Prosa)** — Je System 100 Spektren. Insgesamt keine Verletzung von (F11). Die jeweiligen Summenverteilungen von Σδ_β sind in der Rohausgabe angegeben; ihr größter Wert ist drei. Kein Beispiel erfüllt Σδ≥11. Zusätzlich wurde min(m_β−3δ_β) berechnet (hier in allen vier Stichproben eins). Das ist nur eine Diagnose für diese künstlichen Daten: Ohne eine gekoppelte Ω-Lösung von Rang sieben kann (F10) oder (G5) nicht als vorausgesetzte Bedingung dieser isolierten Y-Systeme gelten. Das Nichtbestehen von (F10) schließt jedes der getesteten Spektren als Fortsetzung des kritischen Profils aus, nicht aber die gesamte jeweilige Blockgeometrie.

**hergeleitet (Prosa)** — **Urteil Kontrollpunkt 5: trägt mit Einschränkung des Prüfbereichs.** Die drei verlangten endlichen Teiltests sind reproduzierbar ausgeführt; die Υ-Invarianz liefert eine nichtvakuose Unterscheidung der Systeme und (F11) hält in sämtlichen Stichproben. Kein vollständiger endlicher Suchlauf über Rang-sieben-Rahmen, kein vollständiger Test aller GF(8)-Systeme ab zehn Punkten und keine vollständige Ω/Y-Spektralkopplung. Die endlichen Rechnungen ersetzen keine der symbolischen Herleitungen.

## 6. Bilanz und nächste Schritte

| Kontrollpunkt | Urteil | Inhalt und verbleibende Grenze |
|---|---|---|
| C, (F7)–(F11) | trägt | Dimensionen, Y-Paarspan, (16), Ausschluss aller 34 verschiedenen β für alle ρ. Neue Gleichheit Σδ=11 und Klassenbudget m≥3δ. |
| A, (F2)–(F5) | trägt mit Korrektur | Normierung von n₁,n₂ bzw. Gewichtsfaktoren d_i² explizit ergänzen. Determinante und Hopf richtig. |
| B, (F6) | trägt | Globale Faktorisation, Blockinvarianz, Eigenvektoren. Keine allgemeine Skalardarstellung von Υ. |
| Kubik (F12) | trägt mit Korrektur | Lift- und Relationsgewichtung konsistent verwenden. Nachfolgende Markierungsbehauptung nicht Gegenstand dieses Kontrollpunktes. |
| Endliche Rechnungen | trägt mit Einschränkung | Reproduzierbare isolierte Stichproben, keine Gesamtklassifikation. |

**hergeleitet (Prosa)** — Neuer konkreter Prüfauftrag aus Satz C: Suche nur noch nach Spektralklassen mit δ_β∈{0,1,2,3,4}, Σδ=11, m_β=3δ_β+ε_β, Σε=1; δ=4 ausschließlich an einer gemeinsamen Nullstelle von M(ξ)k. An allen gesättigten Klassen muss der zugehörige Ausgabespan exakt F³⊗H_β sein. Das kann vor der vollständigen Ω/Y-Interpolation und vor einer Suche nach Ausgabevektoren als notwendige Bedingung verwendet werden. Zudem gilt die direkte Zerlegung F¹⁸/U′=⊕Q_β mit dim Q_β=δ_β. In einer vollständigen Kandidatenprüfung sollte (G2) nicht bloß als Untergrenze implementiert werden.

**offen** — Nicht geschlossen: die vollständige Lücke (a), die Verträglichkeit der gesättigten Klassen mit Υ und den kubisch unisolventen Ω-Rahmen, die in Fables Bilanz genannte Frage nach weiteren FE/SC-Beschränkungen und die gesonderte Behandlung des Rahmenrangs ≤4 bzw. entarteter Υ. Ein ganzer **Spektralzweig** (34 verschiedene Eigenwerte; stärker: mehr als zwölf Werte oder Verletzung des neuen exakten Klassenbudgets) ist für jedes ρ ausgeschlossen. Kein vollständiger ρ-Zweig und insbesondere nicht das gesamte Profil u_Ω=7 sind hier ausgeschlossen. Die Folgerung u_Ω≤6 wird nicht gezogen.

## Anhang A — vollständiger Code und Rohausgabe

**hergeleitet (Prosa)** — Der folgende eigenständige Python-Code wurde unverändert ausgeführt. Er enthält alle Eingabedaten, Feldoperationen, Seeds und Rangtests der endlichen Rechnungen in §5. Er benötigt nur die Standardbibliothek.

```python
import random
from collections import Counter
from itertools import product
class FF:
 def __init__(self,q,poly):
  self.q=q; self.mul=[[self._mul(a,b,poly) for b in range(q)] for a in range(q)]; self.inv=[0]+[self.mul[a].index(1) for a in range(1,q)]
 def _mul(self,a,b,p):
  r=0
  while b:
   if b&1:r^=a
   b>>=1;a<<=1
   if a&self.q:a^=p
  return r
 def dot(self,a,b):
  r=0
  for x,y in zip(a,b):r^=self.mul[x][y]
  return r
 def tensor(self,*vs):
  a=[1]
  for v in vs:a=[self.mul[x][y] for x in a for y in v]
  return a
 def rk(self,rows):
  B={};m=self.mul
  for r in rows:
   r=list(r)
   for i in range(len(r)):
    if not r[i]:continue
    if i in B:
     c=r[i];s=B[i];r=[x^m[c][y] for x,y in zip(r,s)]
    else:
     B[i]=[m[self.inv[r[i]]][x] for x in r];break
  return len(B)
 def plane(self):return [(1,x,y) for x in range(self.q) for y in range(self.q)]+[(0,1,x) for x in range(self.q)]+[(0,0,1)]
 def perp(self,n):return [p for p in self.plane() if self.dot(p,n)==0]
 def sq(self,p):return tuple(self.mul[x][x] for x in p)
 def cube(self,n):return self.tensor(n,self.sq(n))+[self.mul[self.mul[n[0]][n[1]]][n[2]]]
 def scale(self,c,a):return [self.mul[c][x] for x in a]
 def qrow(self,p,g):return self.tensor(p,g)
 def zrow(self,p,g):return self.tensor([p[0],p[1],p[2],self.mul[p[0]][p[1]],self.mul[p[0]][p[2]],self.mul[p[1]][p[2]]],g) # not used
 def sym(self,p,g):return self.tensor([self.mul[p[i]][p[j]] for i,j in [(0,0),(1,1),(2,2),(0,1),(0,2),(1,2)]],g)

def frame_test(F,seed=20261206,N=1200):
 rng=random.Random(seed+F.q); P=F.plane(); stats=Counter(); trials=0
 # half unrestricted, half restricted to a fixed rank-two G: a0+b1=0
 for mode in [0,1]:
  done=0; tries=0
  while done<N:
   tries+=1; ns=rng.sample(P,10)
   if F.rk([F.cube(n) for n in ns])!=10:continue
   M=[]
   for n in ns:
    pts=F.perp(n); a,b=rng.sample(pts,2)
    if mode:
     # choose random independent ordered vectors obeying a0=b1, without a0=1 restriction
     vs=[tuple(F.scale(c,p)) for p in pts for c in range(1,F.q)]
     aa=[a for a in vs if any(b[1]==a[0] and F.rk([a,b])==2 for b in vs)]
     a=rng.choice(aa); b=rng.choice([b for b in vs if b[1]==a[0] and F.rk([a,b])==2])
    else:a=F.scale(rng.randrange(1,F.q),a);b=F.scale(rng.randrange(1,F.q),b)
    M.append(tuple(a)+tuple(b))
   r=F.rk([F.tensor(m,F.sq(n)) for m,n in zip(M,ns)]);s=F.rk(M)
   stats[mode,r,s]+=1;done+=1
  print('frame GF',F.q,'mode',mode,'accepted',done,'normal draws',tries,'(paired,frame):',sorted((r,s,c) for (a,r,s),c in stats.items() if a==mode))
 print('rank7 count',sum(c for (a,r,s),c in stats.items() if r==7))

def full(F,p):
 pts=F.perp(F.sq(p));return pts[:2]
def y_test(F,blocks,label,seed):
 pts=[p for p,gs in blocks];pairs=[(p,g) for p,gs in blocks for g in gs];qrows=[F.qrow(p,g) for p,g in pairs]
 rankV=F.rk([F.sym(p,g) for p,g in pairs]); rankpi=F.rk(qrows)
 comp=[F.rk([F.qrow(p,g) for p,g in pairs if F.dot(n,p)]) for n in F.plane()]
 eq=[]
 for p,gs in blocks:
  for h in F.plane():
   if all(F.dot(h,g)==0 for g in gs):
    for g in gs:eq.append(F.tensor(p,h,g))
 u=27-F.rk(eq)
 print(label,'points',len(pts),'V',rankV,'pi',rankpi,'complement min',min(comp),'Upsilon dim',u,'non-scalar dim',u-3)
 rng=random.Random(seed); good=0; sums=Counter(); minslack=100; count33=0
 for t in range(100):
  spec=[tuple(rng.sample(range(F.q),2)) for p,g in pairs]; deltas=[]
  for b in range(F.q):
   idx=[i for i,sp in enumerate(spec) if b in sp]; m=len(idx)
   if not m:continue
   d=9-F.rk([r for r,sp in zip(qrows,spec) if b not in sp]);deltas.append(d)
   mx=max(sum(F.dot(n,pairs[i][0])==0 for i in idx) for n in F.plane())
   if d>m-mx:good+=1
   minslack=min(minslack,m-3*d)
  sums[sum(deltas)]+=1
  count33+=sum(deltas)>=11
 print('spectra 100: sums',sorted(sums.items()),'F11 violations',good,'min(m-3delta)',minslack,'sum>=11',count33)

def random_blocks(F,k,seed):
 rng=random.Random(seed);aff=[p for p in F.plane() if p[0]==1];d=17-k
 for t in range(10000):
  ps=rng.sample(aff,k);blocks=[(p,full(F,p) if i<d else [rng.choice(F.perp(F.sq(p)))]) for i,p in enumerate(ps)]
  if F.rk([F.sym(p,g) for p,gs in blocks for g in gs])==17 and all(F.rk([F.qrow(p,g) for p,gs in blocks if F.dot(n,p) for g in gs])==9 for n in F.plane()):
   print('accepted draw',t+1,'blocks',blocks);return blocks
 raise RuntimeError('no blocks')
if __name__=='__main__':
 for q,poly in [(4,7),(8,11)]:frame_test(FF(q,poly))
 F=FF(16,19); H=[p for p in F.plane() if all(F.mul[F.mul[x][x]][F.mul[x][x]]==x for x in p) and F.dot(p,F.sq(p))==0]; B=[(p,[(1,0,0)] if p==(0,1,1) else full(F,p)) for p in H];print('GF16 blocks',B);y_test(F,B,'Astra GF16',20261206)
 F=FF(8,11)
 for k in [10,12,17]:y_test(F,random_blocks(F,k,20261206+k),'GF8 k='+str(k),20261206+k)
```

**hergeleitet (Prosa)** — Unveränderte Rohausgabe des Laufs:

```text
frame GF 4 mode 0 accepted 1200 normal draws 1865 (paired,frame): [(10, 5, 2), (10, 6, 1198)]
frame GF 4 mode 1 accepted 1200 normal draws 1909 (paired,frame): [(10, 5, 1200)]
rank7 count 0
frame GF 8 mode 0 accepted 1200 normal draws 1494 (paired,frame): [(10, 6, 1200)]
frame GF 8 mode 1 accepted 1200 normal draws 1524 (paired,frame): [(10, 5, 1200)]
rank7 count 0
GF16 blocks [((1, 0, 1), [(1, 0, 1), (1, 1, 1)]), ((1, 0, 6), [(1, 0, 6), (1, 1, 6)]), ((1, 0, 7), [(1, 0, 7), (1, 1, 7)]), ((1, 1, 0), [(1, 1, 0), (1, 1, 1)]), ((1, 6, 0), [(1, 6, 0), (1, 6, 1)]), ((1, 7, 0), [(1, 7, 0), (1, 7, 1)]), ((0, 1, 1), [(1, 0, 0)]), ((0, 1, 6), [(1, 0, 0), (1, 1, 6)]), ((0, 1, 7), [(1, 0, 0), (1, 1, 7)])]
Astra GF16 points 9 V 17 pi 9 complement min 9 Upsilon dim 9 non-scalar dim 6
spectra 100: sums [(0, 96), (1, 4)] F11 violations 0 min(m-3delta) 1 sum>=11 0
accepted draw 1 blocks [((1, 1, 1), [(1, 0, 1), (1, 1, 0)]), ((1, 3, 4), [(1, 0, 3), (1, 1, 7)]), ((1, 1, 5), [(1, 0, 4), (1, 1, 0)]), ((1, 6, 0), [(1, 5, 0), (1, 5, 1)]), ((1, 4, 3), [(1, 0, 2), (1, 1, 5)]), ((1, 4, 1), [(1, 0, 1), (1, 1, 7)]), ((1, 5, 0), [(1, 4, 0), (1, 4, 1)]), ((1, 6, 2), [(1, 7, 1)]), ((1, 5, 6), [(1, 2, 2)]), ((1, 3, 7), [(1, 4, 1)])]
GF8 k=10 points 10 V 17 pi 9 complement min 9 Upsilon dim 7 non-scalar dim 4
spectra 100: sums [(0, 83), (1, 15), (2, 2)] F11 violations 0 min(m-3delta) 1 sum>=11 0
accepted draw 1 blocks [((1, 6, 1), [(1, 0, 1), (1, 1, 3)]), ((1, 0, 0), [(0, 1, 0), (0, 1, 1)]), ((1, 6, 6), [(1, 0, 5), (1, 1, 4)]), ((1, 4, 4), [(1, 0, 3), (1, 1, 2)]), ((1, 2, 1), [(1, 0, 1), (1, 1, 5)]), ((1, 7, 3), [(1, 2, 5)]), ((1, 0, 2), [(1, 4, 7)]), ((1, 6, 2), [(1, 6, 4)]), ((1, 2, 2), [(1, 7, 0)]), ((1, 3, 4), [(1, 6, 6)]), ((1, 5, 2), [(1, 3, 2)]), ((1, 3, 5), [(0, 1, 2)])]
GF8 k=12 points 12 V 17 pi 9 complement min 9 Upsilon dim 3 non-scalar dim 0
spectra 100: sums [(0, 81), (1, 14), (2, 4), (3, 1)] F11 violations 0 min(m-3delta) 1 sum>=11 0
accepted draw 2 blocks [((1, 0, 2), [(1, 4, 7)]), ((1, 0, 6), [(1, 4, 5)]), ((1, 5, 1), [(1, 1, 6)]), ((1, 5, 7), [(1, 0, 6)]), ((1, 6, 7), [(1, 0, 6)]), ((1, 3, 7), [(1, 4, 1)]), ((1, 0, 4), [(1, 1, 3)]), ((1, 5, 0), [(0, 0, 1)]), ((1, 3, 5), [(1, 1, 6)]), ((1, 0, 0), [(0, 1, 2)]), ((1, 0, 1), [(1, 7, 1)]), ((1, 7, 3), [(1, 6, 0)]), ((1, 1, 5), [(1, 7, 5)]), ((1, 4, 4), [(0, 1, 1)]), ((1, 2, 6), [(1, 3, 3)]), ((1, 7, 5), [(1, 6, 0)]), ((1, 3, 2), [(1, 6, 5)])]
GF8 k=17 points 17 V 17 pi 9 complement min 9 Upsilon dim 3 non-scalar dim 0
spectra 100: sums [(0, 88), (1, 9), (2, 3)] F11 violations 0 min(m-3delta) 1 sum>=11 0
```
