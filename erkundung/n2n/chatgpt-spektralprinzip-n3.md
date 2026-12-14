Außerhalb der Stufen, ungeprüft, kein Status.

# Spektralprinzip bei n = 3: binäre Rückkehrkosten und die Grenze der Körpertrennung

**[übernommen (Quelle)]** Lesestand: `Justus42/matmul-rank-n2m`, `main`, fixiert auf [`513cecd2f71d953ef165190b31ed83064e0a4144`](https://github.com/Justus42/matmul-rank-n2m/commit/513cecd2f71d953ef165190b31ed83064e0a4144), Merge PR #1146. [Vorarbeit n=6, §§3–4](https://github.com/Justus42/matmul-rank-n2m/blob/513cecd2f71d953ef165190b31ed83064e0a4144/erkundung/n2n/chatgpt-n6-steigung-kernstabilitaet.md), Blob `9e76b919f25f57a8e9f8938ca417e63a2819b941`; [ChallengePappus.lean](https://github.com/Justus42/matmul-rank-n2m/blob/513cecd2f71d953ef165190b31ed83064e0a4144/lean/MatMulRank/ChallengePappus.lean), Blob `43f490d63db8e5528eb4b1942a458a21bdb2d6f7`, Z. 121–160. Die angeforderte Datei `erkundung/n2n/chatgpt-spektralschranke-reichweite.md` ergab am fixierten Commit einen HTTP-404; gelesen wurde stattdessen die unmittelbar vorher in diesem Chat erstellte und noch vorhandene Originaldatei `/mnt/data/chatgpt-spektralschranke-reichweite.md`, §§1, 2.1 (zusätzlich §2.3 zum Vergleich). Deren eigener Lesestand ist `9f8064535a33cfa23b5c96734ab65466dd0b285b`. Keine Gleichheit mit einer späteren Repo-Fassung unterstellt. Extern: Jason Yang, [arXiv:2609.14393v3](https://arxiv.org/html/2609.14393v3), Fassung vom 12.10.2026, Satz 1, Lemmata 6–12 und §4.1, Abruf 14.12.2026. Nur gelesen; sämtliche Rechnungen symbolisch. Kein Lean-Lauf, keine Änderung, keine Kontaktaufnahme, keine Einreichung.

## 0. Ergebnis und Reichweite

**[hergeleitet]** Das Spektralprinzip lässt sich bei n=3 auf Yangs Rückkehrraum anwenden. Es liefert eine von der Größe des endlichen Koeffizientenvorrats abhängige lineare Zusatzbedingung. Die unmittelbare Spektralkette gibt über F₂ die Untergrenze 77m/16 = 4,8125m. Ein stärkeres, speziell auf die binären linken Pencils zugeschnittenes Produktargument liefert

\[
 \boxed{R_{\mathbb F_2}(\langle3,2,m\rangle)\ge
 \left\lceil\frac{135}{28}m\right\rceil,\qquad m\ge3.}
\]

**[hergeleitet]** Die Schranke ist schwächer als die bereits geprüfte universelle Schranke 165m/34. Es ist daher **keine neue Rangrekordschranke und keine nachgewiesene Körperabhängigkeit des Grenzwerts**. Die neu hergeleitete körperabhängige Aussage betrifft die Rückkehrkosten in der Normalform. Eine bloß mit F₂ begründete Zahlenschranke ist nicht dasselbe wie eine Zahlenschranke, die über größeren Körpern falsch ist; die obige Zahl gilt kraft B-043 bereits über jedem Körper.

**[offen]** Die gesuchte Trennung L(F₂)>L(K) für K mit mehr als zwei Elementen ist nicht erreicht. Die genaue Barriere: Auch das binäre Produktargument gibt nur eine zu kleine untere Schranke für den Direktheits-/Rückkehrdefekt Δ=2h−l relativ zur gemeinsamen Kerndimension d=m−h. Bei 165/34 lassen alle hier gewonnenen Ungleichungen noch ein lineares Zahlenprofil zu (§3). Eine konkrete zusätzliche Träger-Rang-Bedingung für eine mögliche Flip-Graph-Auswertung steht in §4. Keine Suche nach einzelnen Rängen.

## 1. Normalform und exakte Rückkehrbilanz

**[übernommen (Quelle)]** Yangs Satz 1 gibt r≥ceil((24m+2)/5) für m≥3. Aus der Vorarbeit übernehmen wir nur die starke Normalisierung, das Spektralkettenlemma und seine Zählung, nicht die positive Defektbilanz für n≥4. B-043 wird entsprechend dem Auftrag als geprüft vorausgesetzt. `ChallengePappus.lean` formuliert `upper_floor16`, `upper_floor25`, `lower_all` und `limit_bounds`; die gelesene Challenge-Datei ist eine Aussagendatei mit `sorry`, nicht der Lösungsbeweis. Die Aussagen werden hier nicht erneut formalisiert oder geprüft. Insbesondere gelten nach dem vorgegebenen Status 165/34≤L≤79/16, und L≤54/11 bei Existenz eines Elements außer 0 und 1. `upper_floor25` allein liefert die schwächere asymptotische Obergrenze 123/25, nicht 54/11.

**[hergeleitet]** Sei K ein Körper und r die Länge einer minimalen Zerlegung. Setze F=K(z), X=F³, Y=F^m, p=(1,z), v=(-z,1)^T, a_t(x)=α_t(xp), B_t(y)=β_t(vy^T), f_x(y)=a(x)⊙B(y). Die ursprünglichen α,β sind über K konstant. W(c)=Σ c_t C_t ist surjektiv auf F^{3×m}, und Wf_x(y)=0. Starke Normalisierung: f_x(y)≠0 für x,y≠0. Tatsächlich gilt das Träger-Minorenargument aus der Vorarbeit über F selbst: für jeden realisierten Träger einer nichtnull β-Auswertung liefert eine innere Zeile q mit qB≠0 einen nichtnull maximalen Minor in q; dessen homogenes Polynom bleibt bei (1,z) nichtnull. Keine Ersetzung der ursprünglichen Koeffizienten durch beliebige Elemente eines algebraischen Abschlusses.

**[hergeleitet]** Wähle x₀ mit allen a_t(x₀)≠0, ergänze um x₁,x₂. Minimalität garantiert α_t≠0; daher ist die Vollträgerwahl über dem unendlichen F möglich. Schreibe f_i=f_{x_i}, J=f₀(Y), Q=ker W/J, F_i=f_i mod J (i=1,2), L(y₁,y₂)=F₁(y₁)+F₂(y₂), H(y)=(−F₂(y),F₁(y)). Setze l=rk L, h=rk H, ρ=max_x rk(f_x mod J), e=r−5m, M=dim Q=m+e=r−4m. Dann dim J=m, l≤M, ρ≤l, l≤2ρ, h≤m und h≥ρ. Das Vorzeichen von e wird nicht festgelegt. Aus Yangs Lemma 10 folgt

\[
 2m+h\le l+2M,\qquad 2e\ge h-l.\tag{1}
\]

**[hergeleitet]** Für die Sternformel kann man x₁ mit maximalem Rang ρ wählen. Mit δ=dim F₂(ker F₁) gilt exakt h=ρ+δ. Der gemeinsame Kern N=ker H=ker F₁∩ker F₂ hat Dimension d=m−h. Bei n=3 misst δ tatsächlich codim_{ker F₁}N, weil nur eine weitere Abbildung vorkommt; dies ist eine Besonderheit von n=3 und nicht die falsche Identifikation aus dem allgemeinen n-Fall. Es folgt exakt

\[
 2e\ge \delta-(l-\rho).\tag{2}
\]

**[hergeleitet]** Setze Δ=2h−l≥0 (denn beide F_i haben Rang höchstens h). Δ ist ein anderer Defekt als δ. Die gemeinsame Rückkehrfamilie ist für alle x∈X und y∈N wohldefiniert durch E_x y=f₀^{-1}f_x(y). Normiere den Diagonaloperator T_x=diag(a_t(x)/a_t(x₀)); dann T_x f₀(y)=f₀(E_x y) für y∈N. Für V=f₀(N) gilt T_x V⊆J, und T_x ist auf J für jedes x≠0 injektiv (SN). Die Operatoren kommutieren in F^r, auch wenn sie V nicht erhalten.

**[hergeleitet]** Definiere S={y∈N:E_{x₁}y,E_{x₂}y∈N}; wegen Linearität in x ist das die Bedingung E_x y∈N für alle x∈X. Sie hängt bei festem x₀ nicht von der Basisergänzung ab. Die Rückkehrrelation

\[
 F_2(E_{x_1}y)=F_1(E_{x_2}y)
\]

folgt aus der Kommutativität der beiden Diagonaloperatoren. Also liegt (E_{x₂}y,−E_{x₁}y) in ker L, und S ist das Urbild von N² unter dieser Abbildung. Da N²⊆ker L, kostet der Schnitt höchstens

\[
 \dim\ker L-2\dim N=2m-l-2(m-h)=\Delta.
\]

Folglich (Yangs Lemma 12, hier direkt nachgerechnet)

\[
 \boxed{\dim S\ge d-\Delta.}\tag{3}
\]

**[hergeleitet]** In Auswertungskoordinaten sei V₁=f₀(S)⊆V. Dann codim_V V₁≤Δ und T_x V₁⊆V für alle x. Auf ganz V gilt dagegen nur T_x V⊆J. Die Unterscheidung ist für die folgenden Schnitte wesentlich. Eine generische Wahl von x₀ darf die Spektralzählung für ein festes ursprüngliches Paar nicht ersetzen.

## 2. Teilfrage 1: zwei endliche-Körper-Abschätzungen

### 2.1 Direkte Spektralkette auf Yangs Rückkehrraum

**[hergeleitet]** Wähle zwei unabhängige ursprüngliche Vektoren u,w∈K³, zum Beispiel die ersten beiden Standardbasisvektoren, und K=F_q. Da S durch alle Rückkehrbedingungen definiert ist, liegen f_u(S), f_w(S) beide in f₀(N). Es ist nicht erforderlich, u oder w als x₀ zu nehmen. Das Spektralkettenlemma aus der Vorarbeit gilt für jeden Unterraum U'⊆Y: Auf dem vereinigten Träger der beiden linken Auswertungen wähle u*=u+τw ohne Nullkoordinaten (τ∈F generisch). Für V'=f_{u*}(U') und T=diag(a_t(w)/a_t(u*)) gibt es keinen nichtnull T-Eigenvektor in V', sonst wäre f_{w−λu*}(y)=0 mit unabhängigen linken Vektoren und y≠0. Das Spektrum hat höchstens q³+1 Werte: q+1 konstante projektive Quotienten und q(q²−1) projektive Quotienten aus unabhängigen linearen Polynompaaren. Der generische Basiswechsel ist eine injektive projektive Transformation, kein neuer Koeffizientenvorrat.

**[hergeleitet]** Zur Kontrolle des Kettenlemmas: Für einen diagonalen T mit s verschiedenen Werten und einen Unterraum V' ohne Eigenvektor sei k=dim(V'+TV')−dim V'. Die Forderung T^i v∈V' für 1≤i≤j kostet höchstens jk Dimensionen. Wäre dim V'>(s−1)k, gäbe es einen nichtnull zyklischen T-invarianten Unterraum in V', da das Minimalpolynom Grad s hat; seine Spektralprojektion ergäbe einen Eigenvektor. Also dim V'≤(s−1)k. Angewandt auf das feste Paar und U'=S ergibt sich

\[
 \dim S\le q^3\bigl(\dim(f_u(S)+f_w(S))-\dim S\bigr)
 \le q^3(d-\dim S).
\]

**[hergeleitet]** Mit (3) folgt

\[
 \boxed{d\le(q^3+1)\Delta.}\tag{4}
\]

Bei S=0 gilt Δ≥d bereits nach (3), sodass kein Ausnahmefall fehlt. Die Zählung betrifft nur das ursprüngliche Paar u,w, nicht die beiden nach Normalisierung rationalen Koeffizientenformen. Für q=2 ergibt (4) d≤9Δ. Dies ist eine echte lineare Zusatzbedingung zu (2), nicht lediglich ρ≥m/8. Letztere folgt wie in der Vorarbeit durch den generischen Minorenübergang, würde bei n=3 aber allein nichts verbessern.

### 2.2 Stärkeres Produktargument aus den sieben binären Richtungen

**[hergeleitet]** Die Pencils besitzen eine zusätzliche Eigenschaft, die eine bloße Zählung der paarweisen Quotienten nicht nutzt. Sei K=F₂. Für jede Produktkoordinate t gilt

\[
 a_t(x)=A_t\cdot x+z C_t\cdot x,\qquad A_t,C_t\in\mathbb F_2^3.
\]

Die Buchstaben A_t,C_t in dieser Zeile bezeichnen die beiden linken Koeffizientenvektoren, nicht die Ausgabematrix C_t der Zerlegung. Die Abbildung F₂³→F₂², x↦(A_t·x,C_t·x), hat einen nichtnull binären Kernvektor. Daher ist jeder Koordinate mindestens einer der sieben Vektoren aus U₂=F₂³\{0} zugeordnet, dessen a_t-Auswertung identisch null in F₂(z) ist. Somit gilt als Gleichung diagonaler Operatoren im gesamten F^r

\[
 \boxed{\prod_{u\in U_2}T_u=0.}\tag{5}
\]

Jeder einzelne T_u ist dennoch auf J injektiv. Dies ist die binäre Form eines endlichen Spektralhindernisses, jetzt als annihilierendes Produkt mehrerer kommutierender Operatoren statt eines Minimalpolynoms eines einzelnen Operators.

**[hergeleitet]** Nummeriere die sieben Richtungen u₁,…,u₇. Angenommen d>5Δ. Starte mit v∈V und verlange, dass die ersten fünf sukzessiven Multiplikationen mit T_{u₁},…,T_{u₅} in V bleiben. Es genügt in jedem Schritt, dass der bisherige Zwischenvektor in V₁ liegt; das sind höchstens Δ neue lineare Bedingungen auf den bis dahin zulässigen Anfangsvektoren. Induktiv hat der Raum zulässiger Anfangsvektoren Dimension mindestens d−5Δ>0. Wähle v≠0 daraus. Alle fünf Zwischenvektoren sind nichtnull, weil jeder T_u auf J injektiv ist und die vorherigen Vektoren in V⊆J liegen. Der fünfte Zwischenvektor liegt in V. Die sechste Multiplikation führt ihn in J (nicht notwendig V) und bleibt nichtnull. Die siebte ist auf J injektiv, bleibt daher nichtnull. Widerspruch zu (5). Folglich

\[
 \boxed{d\le5\Delta\quad(K=\mathbb F_2).}\tag{6}
\]

**[hergeleitet]** Genau fünf und nicht sechs Schnitte sind nötig, weil T_u V⊆J bereits ohne S-Bedingung gilt und der letzte Faktor nur auf J injektiv sein muss. Der Beweis setzt weder eine Invarianz von V noch eine Vollträgerbedingung an die sieben binären Vektoren voraus. Nullkoordinaten sind sogar der Kern von (5). Die Vollträgerwahl betrifft allein x₀. Der gleiche Beweis über F_q mit einem Repräsentanten jeder projektiven Richtung in P²(F_q) ergibt d≤(q²+q−1)Δ, weil jede lineare Abbildung F_q³→F_q² einen nichtnull Kern hat. Diese Verallgemeinerung braucht keine Charakteristik-2-Vorzeichenidentität; der binäre Vorteil ist die geringe Zahl von sieben Richtungen. Über beliebigen Körpern kann man keine feste solche Überdeckung voraussetzen.

### 2.3 Elimination und explizite Rangschranke

**[hergeleitet]** Allgemein liefere eine der beiden Routen d≤AΔ mit A>0. Dann

\[
 m-h\le A(2h-l),\qquad
 (2A+1)h\ge m+A l.
\]

Dies beschränkt tatsächlich den negativen Sternterm von oben: wegen h=ρ+δ gilt

\[
 A(l-\rho)\le(A+1)\rho+(2A+1)\delta-m.\tag{7}
\]

Die Kombination mit (1), also h≤l+2e, und l≤m+e ergibt

\[
 \begin{aligned}
 m+A l&\le(2A+1)(l+2e),\\
 m&\le(A+1)l+(4A+2)e\\
 &\le(A+1)m+(5A+3)e.
 \end{aligned}
\]

Also e≥−A m/(5A+3) und

\[
 \boxed{r\ge\left(5-\frac{A}{5A+3}\right)m.}\tag{8}
\]

**[hergeleitet]** Für den direkten Spektralschluss A=q³+1, über F₂ A=9, liefert (8) 5−9/48=77/16. Für das Produktargument A=q²+q−1, über F₂ A=5, liefert (8) 5−5/28=135/28. Beide sind gültige symbolische Folgerungen, vorbehaltlich der unabhängigen Prüfung. Sie werden nicht zu Yangs oder B-043s Untergrenze addiert. Das Maximum mit den bereits bekannten Schranken bleibt mindestens 165/34.

## 3. Teilfrage 2: Vergleich, scharfe Profile und genaue Barriere

**[hergeleitet]** Die beiden relevanten Vergleichswerte sind

| Schranke | Steigung |
|---|---:|
| Yang, asymptotisch | 24/5 = 4,800000 |
| direkte Spektralkette, F₂ | 77/16 = 4,812500 |
| binäres Produktargument, F₂ | 135/28 = 4,821429 |
| B-043, universell | 165/34 = 4,852941 |
| B-043, obere Schranke bei mehr als zwei Elementen | 54/11 = 4,909091 |
| B-043, universelle obere Schranke | 79/16 = 4,937500 |

**[hergeleitet]** Die neue Zahl ist um 15/476≈0,031513 kleiner als 165/34 und um 27/308≈0,087662 kleiner als 54/11. Eine echte Körpertrennung ist damit nicht bewiesen. Sogar die Gleichheit in (8) bei A=5 ist für echte Verfahren durch lower_all ausgeschlossen. Als formales Profil des reduzierten Ungleichungssystems würde sie l=M=23m/28, h=13m/28, d=15m/28, Δ=3m/28 und S-Kodimension Δ verlangen. Die fünf Schnitte müssten ihre maximalen Kosten ausschöpfen; ein echter Algorithmus mit dieser Steigung kann aber wegen B-043 nicht existieren. Es gibt deshalb keine reale Scharfheitsstruktur für c₂=135/28 zu klassifizieren.

**[hergeleitet]** Konkrete Barriere bei der bereits geprüften Steigung: Für m=34k setze r=165k, e=−5k, M=l=29k, h=ρ=19k, δ=0, d=15k, Δ=9k. Dann h−l=−10k=2e, l≤2ρ, h≤m, h=ρ+δ und d≤5Δ. Auch ρ≥m/8 sowie die Maximalrangbedingung δ≤ρ sind erfüllt. Die beiden Quotientenabbildungen können als bloße lineare Maps sogar mit demselben Kern von Dimension 15k und Bildern der Dimension 19k mit Überlappung 9k in einem 29k-dimensionalen Zielraum gewählt werden: beide faktorisieren durch denselben 19k-dimensionalen Quotienten; damit bleibt ihr Pencilrang höchstens 19k. Weder die Diagonalmultiplikatoren noch die Brent-Identitäten werden durch diese Konstruktion realisiert. Es ist nur ein Zahlen-/Abbildungsprofil, kein Verfahren. Insbesondere folgt aus den hier bewiesenen Rangungleichungen keine strikte Verbesserung von lower_all.

**[hergeleitet]** Quantitativ müsste eine Zusatzungleichung d≤AΔ mit A<5/3 nach (8) gelten, damit diese Art der Elimination 165/34 strikt übertrifft. Der aktuelle Wert A=5 ist davon weit entfernt. Um 54/11 zu übertreffen, bräuchte man sogar A<1/2. Eine bloße Verbesserung der Yang-Rückkehrraum-Methode, die nur ausschließt, dass S nichtnull ist, gibt höchstens d≤Δ (A=1); diese allein liefert 39/8=4,875<54/11. Das zeigt, warum selbst der vollständige Ausschluss eines zweiten Rückkehrraums noch keine Körpertrennung über die bekannte obere Schranke liefern würde. Eine stärkere Aussage müsste zusätzliche Kosten außerhalb von S bzw. bei den tatsächlichen gemischten Rückkehrgleichungen erfassen.

## 4. Konkrete zusätzliche Information für eine Flip-Graph-Auswertung

**[hergeleitet]** Das Produktargument lässt sich zu einem messbaren Träger-Rang-Test verfeinern. Für k≥2 feste nichtnull binäre Richtungen u₁,…,u_k definiere den Restträger

\[
 R_U=\{t:a_t(u_j)\ne0\text{ in }F\text{ für alle }1\le j\le k\},\qquad
 \lambda_U=\operatorname{rk}_F(B|_{R_U}).
\]

Hier ist B|_{R_U}:Y→F^{R_U} die rechte Auswertung auf den verbleibenden Produktkoordinaten, also eine konkret aus den Original-β-Pencils berechenbare Matrix über F₂(z). Keine Ersetzung dieses Ranges durch eine Anzahl von Koordinaten (die Anzahl ist nur eine obere Schranke).

**[hergeleitet]** Führe für die ersten k−2 Multiplikationen dieselben Schnitte wie in §2.2 aus. Ein Anfangsraum in V der Dimension mindestens d−(k−2)Δ bleibt nach diesen Multiplikationen in V. Die (k−1)-te führt in J, die k-te ist auf J injektiv. Das Gesamtprodukt ist also auf diesem Anfangsraum injektiv und sein Bild ist auf R_U getragen. Da v=f₀(y)=a(x₀)⊙B(y), ist das Produkt auf R_U eine invertierbare Koordinatenskalierung von B(y)|_{R_U}; außerhalb verschwindet es. Daher

\[
 \boxed{d\le(k-2)\Delta+\lambda_U.}\tag{9}
\]

Diese Aussage ist unabhängig von der Wahl des generischen Bezugspunktes x₀, soweit λ_U betroffen ist. Für alle sieben Richtungen ist R_U leer und (9) wird zu (6). Auch leere Anfangsräume sind durch die Ungleichung abgedeckt.

**[hergeleitet]** Zwei konkrete, bedingte quantitative Ziele für die weitere Arbeit:

- Dreiermenge U: Wenn sich für alle hinreichend günstigen binären Zerlegungen eine solche Menge mit λ_U≤ηm und η<3/17 nachweisen ließe, dann ergäbe d≤Δ+ηm aus (9) und (1) die neue Steigung r≥(39−η)m/8>165m/34. Herleitung: (1−η)m+l≤3h≤3l+6e, l≤m+e, also e≥−(1+η)m/8. Bereits eine vollständige Überdeckung aller linken Pencils durch drei binäre Richtungen würde η=0 liefern. Das ist eine hinreichende, nicht als notwendig behauptete Struktur. Bei einem günstigen Verfahren müssen die Restträgerränge tatsächlich untersucht werden.
- Zweiermenge U: Wenn eine solche Menge λ_U≤ηm hätte, dann ergäbe d≤ηm und h≤m+3e die Steigung r≥(5−η/3)m. Bei η<15/34 wäre dies besser als lower_all; bei η<3/11 sogar besser als 54/11. Diese strenge Bedingung ist nicht bewiesen. Die drei-/zweirichtungsbezogenen Sätze gelten konditional für Zerlegungen, die sie erfüllen; wenn nur Zerlegungen unterhalb eines vorgegebenen Zielrangs analysiert werden, muss der bedingte Schluss selbstverständlich mit diesem Zielrang als Minimum kombiniert werden.

**[offen]** Vorschlag für eine rein diagnostische Gegenüberstellung von vorhandenen Flip-Graph-Verfahren über GF(2) und GF(3), ohne Suche nach neuen Einzelrängen: (i) klassifiziere die linken 3×2-Koeffizientenmatrizen nach Rang 1/2 und nach ihrer Menge projektiver annihilierender Richtungen; bei Rang 2 über F₂ ist dies genau eine der sieben Richtungen, bei Rang 1 sind es drei. (ii) Bilde für jede zwei- und dreielementige Richtungsmenge den Restträger und den exakten generischen Rang λ_U. (iii) Ermittle am selben Verfahren die tatsächlichen Größen l,h,Δ und d in einer generisch voll getragenen Normalform (generische Ränge nicht durch eine einzelne Spezialisierung ersetzen). (iv) Vergleiche die Schlupfe in (9) und die Verteilung der Richtungs-/Trägerklassen zwischen den Körpern. Über F₃ stehen 13 projektive Richtungen statt sieben zur Verfügung. Bloße Häufigkeitszählungen der linken Klassen reichen nicht; λ_U misst die Kopplung mit den rechten Faktoren. Selbst eine durchgehend positive Beobachtung an vorhandenen Verfahren wäre noch kein universeller Beweis. Gesucht wäre insbesondere ein von der Breite unabhängiger Grund, weshalb günstige binäre Verfahren eine der kleinen Restträgerrangbedingungen erfüllen müssen, oder eine zusätzliche globale Kostenstelle in den gemischten Brent-Identitäten.

## 5. Schluss und Abbruch

**[hergeleitet]** Teilfrage 1 ist im schwachen, explizit verlangten Sinn geschlossen: Das endliche Spektralprinzip liefert eine lineare Zusatzbedingung für l−ρ und eine numerische Untergrenze über F₂. Das stärkere binäre Produktargument verbessert deren Konstante. Teilfrage 2 zeigt jedoch, dass beide Werte durch lower_all dominiert werden. Die mathematische Frage, ob L(F₂) von L(GF(3)), L(GF(4)) oder L(F₂(t)) abweicht, bleibt offen. Es wird insbesondere nicht behauptet, die hergeleitete Zahl sei über diesen Körpern falsch.

**[offen]** Unabhängig gegenzulesen: (3), die gleichzeitige Rückkehrbedingung für alle linken Richtungen; das fünf-Schnitt-Argument in (6), besonders der Übergang V→J→F^r am Ende; die Elimination (8) und der Träger-Rang-Test (9). Keine Optimierung der Konstanten behauptet. Keine neue universelle oder körpertrennende Steigung, kein Angriff auf einzelne Breiten, keine Flip-Graph-Suche ausgeführt. Hier endet der Auftrag. Die Datei ist zur Übergabe bestimmt; keine Ablage im Repository vorgenommen.
