Außerhalb der Stufen, ungeprüft, kein Status.

# Rang-zwei-B-Spalten: Defektschranke für die Paarannullatoren (B2)

## Urteil

**hergeleitet (Prosa)** — Für jeden Konik-Rahmen mit p ≥ 2 benutzten Punkten und b₂ Rang-zwei-B-Spalten gilt

$$\dim\bigcap_{i<k}(W_{y_i}+W_{y_k})\ \le\ \binom{p-2}{2}\lfloor b_2/2\rfloor,$$

wobei der Faktor für p=2,3 null ist; dieselbe rechte Seite begrenzt den Fehlbetrag $d-\sum_{i<k}c_{ik}$ (also (B2) mit $\kappa=\tfrac12\binom{p-2}{2}$).
**hergeleitet (Prosa)** — Am konkreten Kern 24 über F₄ erzwingt die übernommene Schnittdimension 8 damit mindestens sechs Rang-zwei-B-Spalten, also Δ_B ≥ 6 bei Δ_A = 0.
**offen** — Die Länge 119 wird durch diese notwendige Bedingung nicht ausgeschlossen: Die B-Abflachungsbilanz ist damit verträglich, und es fehlt eine weitere strukturelle Schranke gegen Rahmen mit positivem Δ_B.

## 0. Lesebasis und Abgrenzung

**übernommen (Quelle)** — Repo `Justus42/matmul-rank-n2m`, Zweig `main`, festgehaltener Commit [`6bb43b7c8069592d6cb2b459fbff6eacd536ac2a`](https://github.com/Justus42/matmul-rank-n2m/commit/6bb43b7c8069592d6cb2b459fbff6eacd536ac2a). Lesebasis: Auftrag `erkundung/steigung-fuenf/auftrag-chatgpt-rang-zwei-spalten.md`; `CLAUDE.md`; unter `erkundung/steigung-fuenf/` die Abschnitte 0, 3, 4, 6 von `claude/fable-biorthogonalitaet.md`, die Abschnitte 3, 4 von `chatgpt-gegenlesung-fable-paarzerlegung.md`, die Abschnitte 1, 2 von `gemini-app-konik-rahmen.md`, `begleitdatei-konik-rahmen.md` und das Urteil sowie die einschlägigen Ergebnisse (§3) von `claudecode-paartest-f4.md`. Keine weiteren Dateien als mathematische Quellen herangezogen. Die frühere Gegenlesung lag auch im Gesprächskontext vor; weitere frühere Projektzusammenfassungen wurden eingeblendet, aber nicht als Eingangsannahmen verwendet. Keine Rangrechnung, kein Code, keine Fremdmodelle, keine Repo-Änderung. Nur die in Teilfrage 2 verlangte elementare Auswertung der hergeleiteten Schranke anhand der übernommenen Zahlen.

**übernommen (Quelle)** — Notation wie bei Fable: H = K², V = H ⊗ X, d = dim X = 3m − ℓ; κ_i = κ_{y_i}, w_i ∈ ker y_i \ {0}; Y = {y₁,…,y_p} die benutzten projektiven Punkte. Ein Rahmen hat eine Basis (c_s) von V mit c_s ∈ P_{x_s}; die dualen Funktionale haben die Form y_i ⊗ γ_s mit γ_s ∈ W_{y_i}^⊥, wobei i das Etikett der Spalte ist. Es seien U_i die nach i gruppierten Spaltenräume, G_i = κ_i(U_i), X_i = κ_i(⊕_{j≠i} U_j), Γ_i = X_i^⊥ und f_i = dim U_i. Nach (KR) gilt X = X_i ⊕ G_i, W_{y_i} ⊂ X_i und κ_i|_{U_i} ist injektiv. Die Paarungleichungen (P1), (P2) für b₂ = 0 werden in der früheren Gegenlesung §3–4 hergeleitet.

## 1. Allgemein: Teilfrage 1

### 1.1. Die vollständigen rechten Paarstücke und ihr Rest

**hergeleitet (Prosa)** — Die Rahmenbasis und ihre duale Basis liefern

$$V=\bigoplus_i U_i,\qquad V^*=\bigoplus_i y_i\otimes\Gamma_i,\qquad \sum_i f_i=2d.$$

Tatsächlich ist der Annullator der anderen Spaltengruppen genau der Spann der dualen Funktionale der Gruppe i; wegen der Form y_i ⊗ γ_s und der Definition von X_i ist dieser Raum y_i ⊗ Γ_i. Somit dim Γ_i = f_i. Durch Annullatorbildung gilt ferner

$$U_i=\bigcap_{j\ne i}\kappa_j^{-1}(X_j),\qquad \bigcap_{j\ne i}X_j=0.$$

Für die zweite Aussage: Ein g im Schnitt würde w_i ⊗ g ∈ U_i liefern, obwohl κ_i(w_i ⊗ g)=0; also g=0. Diese Aussagen setzen keine Rang-eins-Annahme an die B_s voraus.

**hergeleitet (Prosa)** — Für jedes ungeordnete Paar e={i,k} setze wie Fable

$$Y_e=Y_{ik}=\bigcap_{j\notin\{i,k\}}X_j,\qquad a_e=\dim Y_e.$$

Dabei ist der Schnitt einer leeren Familie X. Unabhängig von b₂ gelten w_k ⊗ Y_{ik} ⊂ U_i und w_i ⊗ Y_{ik} ⊂ U_k. Das folgt direkt aus der Schnittform von U_i: Für j=k verschwindet die Kontraktion der ersten Inklusion, für die anderen j≠i gilt g∈X_j. Die zweite Inklusion ist symmetrisch. Da y_i und y_k verschieden sind, spannen w_i,w_k den Raum H auf.

**hergeleitet (Prosa)** — Für festes i stehen die Y_{ik} (k≠i) in direkter Summe: Aus Σ g_k=0, g_k∈Y_{ik}, folgt für k₀≠i, dass g_{k₀}∈X_{k₀}, da alle anderen Summanden dort liegen. Dann liegt g_{k₀} im trivialen Schnitt aller X_j mit j≠i. Also sind auch die Räume w_k ⊗ Y_{ik} innerhalb U_i unabhängig (κ_i schickt sie auf die jeweiligen Y_{ik}, bis auf nichtverschwindende Skalare).

**hergeleitet (Prosa)** — Die Direktheit gilt sogar global ohne Rang-eins-Annahme. Jeder Raum H ⊗ Y_{ik} zerfällt in seinen beiden Beiträgen w_k ⊗ Y_{ik} und w_i ⊗ Y_{ik}. Alle diese Beiträge stehen zusammen direkt, da erst die U_i direkt stehen und innerhalb jedes U_i die eben beschriebenen Beiträge direkt stehen. Daraus folgt die direkte Summe der H ⊗ Y_{ik} und nach Tensorieren mit einem festen von null verschiedenen h∈H auch die direkte Summe der Y_{ik}. Definiere

$$L=\bigoplus_{i<k}Y_{ik}\subset X,\qquad D=\dim L=\sum_{i<k}a_{ik},\qquad h=d-D.$$

Hier bezeichnet h nun die ganzzahlige Restdimension, nicht einen Vektor aus H.

**hergeleitet (Prosa)** — Jede Rang-eins-B-Spalte mit Etikett i ist u ⊗ g mit u≠0, g≠0. Für jedes j≠i gilt (y_j u)g∈X_j. Gäbe es kein k≠i mit y_k u=0, so läge g im trivialen Schnitt der X_j, j≠i. Es gibt genau ein solches k, da die Kerne verschiedener y_j verschiedene Geraden in H sind; zudem y_i u≠0 wegen der Injektivität von κ_i auf U_i. Damit liegt die Spalte in w_k⊗Y_{ik}⊂H⊗L. Die 2d−b₂ Rang-eins-B-Spalten sind als Teil einer Rahmenbasis unabhängig und liegen alle in diesem Raum der Dimension 2D. Folglich

$$2h\le b_2,\qquad h\le\lfloor b_2/2\rfloor.\tag{1}$$

Das präzisiert die in Fable §3, Kandidat 2, bereits enthaltene Defektbilanz. Die Paarstücke dürfen hier beliebige Unterräume sein; insbesondere wird nicht behauptet, dass sie sämtlich von Rang-eins-Matrizen aufgespannt sind.

### 1.2. Linke Paarstücke: der entscheidende zusätzliche Schritt

**hergeleitet (Prosa)** — Für jedes i setze

$$a_i=\sum_{k\ne i}a_{ik},\qquad L_{\neg i}=\bigoplus_{\{j,k\}\not\ni i}Y_{jk},\qquad L_i=\bigoplus_{k\ne i}Y_{ik}.$$

Dann L = L_{¬i} ⊕ L_i, L_{¬i}⊂X_i und L_i⊂G_i (letzteres wegen κ_i(w_k⊗Y_{ik})=Y_{ik}). Wegen X_i∩G_i=0 folgt die genaue Identität

$$X_i\cap L=L_{\neg i}.\tag{2}$$

Sei res:X*→L* die Einschränkung und R=L^⊥=ker res, dim R=h. Die Einschränkung von Γ_i=X_i^⊥ hat als Bild den Annullator von X_i∩L in L*. Denn jedes Funktional auf L, das auf X_i∩L verschwindet, lässt sich durch null auf X_i zu L+X_i und anschließend zu X fortsetzen. Aus (2) folgt damit

$$\operatorname{res}(\Gamma_i)=\bigoplus_{k\ne i}Y_{ik}^*\subset L^*,$$

wobei jedes Y_{ik}* durch null auf den übrigen Paarstücken von L fortgesetzt wird. Schreibe E_i=Γ_i∩R und e_i=dim E_i. Dann

$$e_i=f_i-a_i,\qquad \sum_i e_i=2d-2D=2h.\tag{3}$$

Die Gleichheit (3), nicht bloß eine einzelne Schranke e_i≤h, ist für die Konstante wesentlich.

**hergeleitet (Prosa)** — Fixiere ein Paar {i,k}. Ein Funktional α∈Y_{ik}*⊂L* lässt sich sowohl in Γ_i als auch in Γ_k heben; wähle Hebungen γ_i,γ_k. Ihre Differenz liegt in R. Der Restklassenwert

$$\delta_{ik}(\alpha)=[\gamma_i-\gamma_k]\in R/(E_i+E_k)\tag{4}$$

ist unabhängig von den Hebungen, da deren mögliche Änderungen genau E_i bzw. E_k sind. Die Abbildung ist linear. Der Kern besteht genau aus den Einschränkungen gemeinsamer Hebungen: Ist die Differenz in E_i+E_k, können die Hebungen um Elemente ihrer jeweiligen Kerne so geändert werden, dass sie übereinstimmen. Umgekehrt liefert eine gemeinsame Hebung Differenz null. Da die Schnittmenge der beiden Einschränkungsbilder genau Y_{ik}* ist, gilt

$$\operatorname{res}(\Gamma_i\cap\Gamma_k)=\ker\delta_{ik}.$$

Schreibe z_{ik}=dim(E_i∩E_k). Auf Γ_i∩Γ_k hat res genau diesen Kernelraum E_i∩E_k. Deshalb

$$\begin{aligned}
\dim(\Gamma_i\cap\Gamma_k)
 &= a_{ik}-\operatorname{rank}\delta_{ik}+z_{ik}\\
 &\ge a_{ik}-(h-e_i-e_k+z_{ik})+z_{ik}\\
 &=a_{ik}-h+e_i+e_k.\tag{5}
\end{aligned}$$

Der Ausdruck h−e_i−e_k+z_{ik} ist die Dimension des Zielraums von (4). Insbesondere ist (5) auch bei Nullpaaren zulässig; eine eventuell negative untere Schranke verursacht kein Problem. Die z_{ik} heben sich in der unteren Schranke weg. Der fehlende Übergang von den rechten Paarstücken zu den linken Paarannullatoren wird somit durch eine explizite Hebungsstörung kontrolliert.

### 1.3. Warum die linken Paarräume global direkt stehen

**hergeleitet (Prosa)** — Setze Z_{ik}^{\mathrm{pair}}=Γ_i∩Γ_k (nicht mit den Z_y aus der Begleitdatei verwechseln). Für festes i seien ζ_k∈Z_{ik}^{pair} mit Σ_{k≠i} ζ_k=0. Wähle eine Zeilenrichtung q∈H* unabhängig von y_i. Für jedes k≠i gibt es Skalare α_k,β_k mit q=α_k y_i+β_k y_k, β_k≠0. Tensorieren der Relation mit q ergibt

$$0=y_i\otimes\sum_{k\ne i}\alpha_k\zeta_k+\sum_{k\ne i}\beta_k y_k\otimes\zeta_k.$$

Die Terme stehen in der direkten Zerlegung V*=⊕_j y_j⊗Γ_j. Daher β_k y_k⊗ζ_k=0 für jedes k≠i und folglich ζ_k=0. Damit stehen die linken Paarstücke innerhalb Γ_i direkt.

**hergeleitet (Prosa)** — Da H*⊗Z_{ik}^{pair} = (y_i⊗Z_{ik}^{pair}) ⊕ (y_k⊗Z_{ik}^{pair}), stehen diese vollen zweidimensionalen Tensoranteile über alle Paare direkt: gruppiert nach Endpunkt folgt dies aus dem vorigen Absatz und der direkten Zerlegung von V*. Durch Tensorieren einer möglichen Relation mit einer festen von null verschiedenen Zeile folgt die globale Direktheit schon in X*:

$$\sum_{i<k}(\Gamma_i\cap\Gamma_k)=\bigoplus_{i<k}(\Gamma_i\cap\Gamma_k).\tag{6}$$

Damit kann (5) ohne Verlust durch unbekannte Überlappungen über alle Paare summiert werden. Insbesondere wäre es nicht ausreichend, einfach die rechten Paarstücke Y_{ik} mit den linken Γ_i∩Γ_k zu identifizieren: (4) macht den Unterschied sichtbar.

### 1.4. Die Schranken für (P1) und (P2)

**hergeleitet (Prosa)** — Aus (3), (5), (6), mit P=binom(p,2), folgt

$$\begin{aligned}
\dim\sum_{i<k}(\Gamma_i\cap\Gamma_k)
 &\ge D-Ph+(p-1)\sum_i e_i\\
 &=d-[1+P-2(p-1)]h\\
 &=d-\binom{p-2}{2}h.\tag{7}
\end{aligned}$$

Für p≥2 ist der Faktor nichtnegativ; für p=2,3 ist er null. Der Fall p<2 ist bei d>0 unmöglich, weil eine einzige Gruppe y_i⊗Γ_i höchstens Dimension d haben kann; X=0 ist trivial. Die Aussage (7) kontrolliert den linken Paarraum auch dann, wenn die gemeinsame rechte Paarzerlegung nur einen Teil von X erfasst.

**hergeleitet (Prosa)** — Aus W_{y_i}⊂X_i folgt

$$\Gamma_i\cap\Gamma_k=(X_i+X_k)^\perp\subset(W_{y_i}+W_{y_k})^\perp.$$

Der Annullator einer endlichen Schnittmenge von Unterräumen ist die Summe ihrer Annullatoren. Setze J_Y=∩_{i<k}(W_{y_i}+W_{y_k}). Gleichung (7) und anschließend (1) liefern die gesuchte Verallgemeinerung von (P1):

$$\boxed{\dim J_Y\le\binom{p-2}{2}h\le\binom{p-2}{2}\lfloor b_2/2\rfloor.}\tag{B2-P1}$$

Sogar der Schnitt der X_i+X_k erfüllt die erste Schranke. Da die Summe der Dimensionen der Paarsummenannullatoren mindestens ihre Spanndimension ist, erhält man ebenso

$$\boxed{d\le\sum_{i<k} c_{ik}+\binom{p-2}{2}\lfloor b_2/2\rfloor,\qquad c_{ik}=\operatorname{codim}_X(W_{y_i}+W_{y_k}).}\tag{B2}$$

Beide Aussagen gelten für sämtliche Paare der benutzten Punkte (auch bei Y_{ik}=0). Bei b₂=0 ergeben sie (P1)/(P2) über diese Paare. Die Aussage für eine beliebig ausgedünnte Paarmenge bei b₂>0 wird nicht behauptet.

**hergeleitet (Prosa)** — Insbesondere ist der explizite Koeffizient κ = (p−2)(p−3)/4 zulässig für beide geforderten Formen mit κ·b₂. Der Rest kann nur in ganzzahligen Schritten wachsen: Eine einzelne Rang-zwei-Spalte bei b₂=1 erzeugt noch keinen Ausfall h und damit keine Verletzung der beiden Bedingungen. Bei p=4 lautet die Schranke dim J_Y≤floor(b₂/2), bei p=5 lautet sie dim J_Y≤3 floor(b₂/2). Die Aussage ist eine obere Schranke pro Defektbudget, keine Behauptung, dass jede einzelne Spalte unabhängig einen maximalen Ausfall realisiert. Eine optimale oder p-unabhängige Konstante wird hier nicht beansprucht.

**hergeleitet (Prosa)** — **Charakteristik 2:** Das ganze Argument verwendet nur Dualität, direkte Summen, Dimensionen und zwei unabhängige Zeilenrichtungen. Die Differenz in (4) darf in Charakteristik 2 als Summe gelesen werden; die Aussage über gemeinsame Hebungen bleibt unverändert. Die Division durch zwei in (1) betrifft gewöhnliche ganzzahlige Dimensionen, nicht ein Element von K. Es wird keine Körpererweiterung und keine Division durch 2 in K benutzt.

**hergeleitet (Prosa)** — **|K|:** Für einen endlichen Körper mit q Elementen gilt p≤q+1. Damit ist etwa κ≤(q−1)(q−2)/4; über F₂ liefert die Schranke dim J_Y=0 für jeden Rahmen, über F₄ gilt κ≤3/2. Über unendlichen Körpern ist p endlich für jeden endlichen Rahmen, aber der hier gelieferte Koeffizient hängt von p ab. Das ist eine Einschränkung für ein uniformes Skalierungsargument bei beliebig vielen Punkten.

**hergeleitet (Prosa)** — Bezug zu Gemini §2: Dessen rechte simultane Eigenräume sind in der affinen Begleitoperatorform die Y_{ik}, die linken simultanen Eigenräume sind die Γ_i∩Γ_k. Man braucht für die Abschätzung weder eine zusätzliche Kommutativität noch die Starrheitsgleichung für Q(λ). Der Rest h misst gerade den Ausfall der vollständigen rechten Paarzerlegung; (4) kontrolliert den Übergang zu den linken Eigenräumen, auch wenn die rechten Eigenräume nicht direkt durch linke Eigenfunktionale ergänzt werden können. Der bei Gemini beschriebene nichtkommutative Fall ab vier Punkten wird somit nicht ignoriert. Teilfrage 1 liefert eine Ungleichung, die ausdrücklich auch für positive b₂ gilt; daher wird nach der Abbruchregel Teilfrage 2 bearbeitet.

## 2. Anwendung auf den konkreten Kern 24 über F₄

**übernommen (Quelle)** — Begleitdatei §5 und Auftrag: m=24, ℓ=25, d=47; ein hypothetischer Rahmen über F₄ benutzt alle fünf Punkte. Paartest, Urteil und §3: Der Schnitt der zehn Paarsummen hat Dimension 8, während Σ c_{ik}=74≥47. Diese Zahlen sind ausschließlich übernommen. Die Ungleichung (B2) allein über die Kapazitäten ist deshalb hier leer; entscheidend ist (B2-P1).

**hergeleitet (Prosa)** — **Charakteristik 2, |K|=4:** Für p=5 ergibt (B2-P1)

$$8\le 3\lfloor b_2/2\rfloor.$$

Damit ist h≥3 und b₂≥6 notwendig. Insbesondere sind b₂=0,1,2,3,4,5 ausgeschlossen. Selbst ohne die Aussage, dass alle fünf Punkte benutzt werden müssen, wäre der Schluss gültig: Der Schnitt über alle verfügbaren Paare ist im Schnitt über die Paare der benutzten Punkte enthalten, und der Koeffizient aus (B2-P1) ist für p≤5 höchstens 3. Es handelt sich um die von der vorliegenden Ungleichung erzwungene Mindestzahl, nicht um eine Existenzbehauptung bei sechs Rang-zwei-Spalten.

**hergeleitet (Prosa)** — Bilanz: Bei Δ_A=0 gilt r+ℓ=6m. Jedes der ℓ Kerntripel hat B_t vom Rang zwei, denn B_t C_t A_t=I₂ erzwingt dies. Dazu kommen genau die b₂ Rang-zwei-B_s der Rahmenspalten. Also ist ℓ_B=ℓ+b₂ und aus r+ℓ_B=6m+Δ_B folgt Δ_B=b₂, wie bei Fable §3 angegeben. Der neue Schluss ist daher Δ_B≥6 und ℓ_B≥31. Die Länge r=119 bleibt möglich im Sinne der Bilanzen: Für jedes b₂ gilt

$$r+\ell_B=(6m-\ell)+(\ell+b_2)=6m+b_2=6m+\Delta_B.$$

Insbesondere liefert das positive Δ_B keine zusätzliche Überlänge über 119; es ist ein Defekt der B-Abflachung bei unveränderter A-exakter Länge. Auch der bloße Umstand, dass ℓ_B>m, widerspricht der angegebenen B-Bilanz nicht. Für die gewünschte 5m-Schranke müsste beispielsweise eine eigenständige Kappe ℓ_B≤m+Δ_B für diesen Fall gelten; eine solche Kappe ist nicht Eingang dieses Auftrags und folgt nicht aus (B2-P1).

## 3. Reichweite und genau verbleibendes Hindernis

**offen** — Der konkrete Kern 24 ist über F₄ noch nicht insgesamt ausgeschlossen. Die Rechnung des Paartests zusammen mit der neuen Prosa schließt nun die Rahmen mit weniger als sechs Rang-zwei-B-Spalten aus, nicht die mit mindestens sechs. Es fehlt eine unabhängige Kontrolle des Rests bzw. der Anzahl der Rang-zwei-B-Spalten, die beim konkreten Kern h≤2 oder b₂≤5 erzwingt (oder ein anderer Widerspruch für h≥3, b₂≥6). Insbesondere muss dabei mehr benutzt werden als die reine Längenbilanz. Ob eine solche obere Schranke überhaupt zutrifft, ist hier offen. Die ursprüngliche Aufgabe, eine explizite B2-artige Ungleichung zu gewinnen und die daraus folgende Mindestzahl samt Bilanzverträglichkeit zu bestimmen, ist von dieser weitergehenden Ausschlussfrage zu unterscheiden.

**offen** — Die Abhängigkeit von p ist nicht optimiert; insbesondere liefert der Text keine körperunabhängige feste Konstante κ. Auch wird kein Schluss über Δ_A>0 oder einen allgemeinen Ausschluss von Gegenverfahren der Länge 5m−1 gezogen. Keine neue endliche Suche. Kein Statuswechsel.
