Außerhalb der Stufen, ungeprüft, kein Status.

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| Sei \(h\) die Zahl der Terme, deren Skalar \(\lambda_r\) auf \(K_{\rm const}\) nicht identisch null ist. Seien \(a,b\) die linken und rechten Trägerdimensionen von \(K_{\rm const}\). Dann gilt \(\boldsymbol{h\ge\kappa_0+\max(a,b)}\), nicht nur \(h\ge\kappa_0\). | hergeleitet, ungekürztes Brent plus ein spurloser Schnitt | Es fehlt eine obere Schranke für \(h\) oder ein zusätzlicher Verbrauch aus demselben Termbudget. |
| Für \(\kappa_0>0\) gilt \(\kappa_0\le(a-1)(b-1)\) und insbesondere \(h\ge\kappa_0+1+\lceil\kappa_0/(n-1)\rceil\). | hergeleitet | Daraus allein folgt keine lineare Lücke unter \((n-2)m\). |
| Das auf \(K_{\rm const}^{*}\) projizierte (MM)-Argument erreicht keine aktiven Terme: Sie haben links Rang zwei, aber der spurlose innere Schnitt ist nur eindimensional. | hergeleitet | Neue Kopplung der aktiven Terme, nicht nur weitere Auswertungen desselben spurlosen Schnitts. Keine neue Steigung. |

# Eine Termzahlschranke für \(\kappa_0\)

**übernommen (Quelle).** Lesestand: [Commit `aa100ff3d4a721e3c27de680e8e9233c174d86a6` von main](https://github.com/Justus42/matmul-rank-n2m/commit/aa100ff3d4a721e3c27de680e8e9233c174d86a6). Gelesen: [Auftrag](https://github.com/Justus42/matmul-rank-n2m/blob/aa100ff3d4a721e3c27de680e8e9233c174d86a6/erkundung/moonshots/auftrag-chatgpt-kappa0.md), [Fable §§1, 3–4, 7](https://github.com/Justus42/matmul-rank-n2m/blob/aa100ff3d4a721e3c27de680e8e9233c174d86a6/erkundung/moonshots/fable-yang-rkl.md), [Yang-Nachlese](https://github.com/Justus42/matmul-rank-n2m/blob/aa100ff3d4a721e3c27de680e8e9233c174d86a6/erkundung/moonshots/gemini-app-yang-rkl.md), [S1, insbesondere (5)](https://github.com/Justus42/matmul-rank-n2m/blob/aa100ff3d4a721e3c27de680e8e9233c174d86a6/erkundung/format-npm/chatgpt-stapleton-plus-eins.md), [(MM) §2](https://github.com/Justus42/matmul-rank-n2m/blob/aa100ff3d4a721e3c27de680e8e9233c174d86a6/erkundung/format-npm/chatgpt-mehrschnitt-delta-eins.md), [M3d §2](https://github.com/Justus42/matmul-rank-n2m/blob/aa100ff3d4a721e3c27de680e8e9233c174d86a6/erkundung/moonshots/chatgpt-m3d-restfaelle.md). (R) wird hier nur als Eingang zur Einordnung benutzt, nicht neu bewiesen.

**hergeleitet.** Autor: OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Keine Repo-Änderung, kein Lean, keine numerische Suche. Die folgende Termzahlschranke setzt weder Minimalität der Zerlegung noch eine Charakteristikannahme voraus.

## 1. Volles Brent erzwingt mehr aktive Terme

**übernommen (Quelle).** Schreibe \(X=F^n,Y=F^m\) und \(U=F^2\) für den inneren Raum. Sei \(K_0=K_{\rm const}\subset X^*\otimes Y^*\), und nenne einen Term *aktiv*, wenn in \(A_r^T t B_r^T=\lambda_r(t)I_2\) die Linearform \(\lambda_r|_{K_0}\) nicht identisch null ist. Alle aktiven Terme haben beidseitig Rang zwei, aber nicht jeder beidseitige Rang-zwei-Term muss aktiv sein. Vollständiges Brent gibt für jede Ausgabeform \(t\in K_0\) **als Identität der Bilinearformen**, vor jeder Quotientenbildung,
\[
  t\otimes\operatorname{tr}
     =\sum_{r\ {\rm aktiv}} t(C_r)\,\alpha_r\otimes\beta_r .
\]
Die Schreibweise gruppiert \(X^*,Y^*\) und die beiden inneren Faktoren; \(\operatorname{tr}\) entspricht der inneren Identität. Die Koeffizienten hier sind \(t(C_r)\), nicht \(\lambda_r(t)\). Fables andere Identität \(t=\sum_r\lambda_r(t)C_r\) (mit der entsprechenden Dualidentifikation) wird nicht für dieses Argument benötigt.

**hergeleitet.** Seien \(X_0^*\subset X^*,Y_0^*\subset Y^*\) die Träger von \(K_0\): die Spannen aller linken bzw. rechten Kontraktionen seiner Matrizen. Setze \(a=\dim X_0^*, b=\dim Y_0^*\). Aus der vorigen Identität folgt, dass der Spann der **rohen** aktiven \(\beta_r\) den ganzen Raum \(U^*\otimes Y_0^*\) enthält, und der aktive \(\alpha\)-Spann analog \(X_0^*\otimes U\). Für die rechte Behauptung kontrahiere \(t\otimes\operatorname{tr}\) mit beliebigen Eingaben des linken Faktors. Die innere Paarung ist nichtausgeartet, und die Kontraktionen aller \(t\in K_0\) spannen per Definition \(Y_0^*\) auf. Der linke Beweis ist symmetrisch. Diese Inklusionen fordern also mindestens \(2b\) bzw. \(2a\) rohe Richtungen, nicht bloß eine skalare Rekonstruktion auf \(K_0\).

**hergeleitet.** Sei \(R_{\rm akt}\) der lineare Spann der aktiven Produkttensoren. Werte an einem generischen spurlosen Schnitt aus: Wähle einen inneren Vektor \(x\ne0\) und eine nichtnullige kovariante Richtung \(y\) mit \(y(x)=0\), wie im \(\sigma_r(x)\)-Schnitt von Fable §1. Der Bildraum \(S_{\rm akt}(x)\) wird von \(a_r(x)\otimes b_r(x)\) der aktiven Terme aufgespannt. Der Kern enthält \(K_0\otimes\operatorname{tr}\) von Dimension \(\kappa_0\), weil der Schnitt die innere Identität tötet.

**hergeleitet.** Die **rechten** Faktoren der Bildgeneratoren spannen einen Raum, der \(Y_0^*\) enthält: Projiziere hierzu die rohe Inklusion \(U^*\otimes Y_0^*\subseteq\langle \beta_r:r\ {\rm aktiv}\rangle\) an der gewählten nichtnulligen inneren Richtung. Kein rechter Bildfaktor geht als Trägerrichtung verloren, weil \(a_r(x)\ne0\) für jeden aktiven Term (beidseitiger Rang zwei). Symmetrisch enthält der linke Bildträger \(X_0^*\). Ein von Rang-eins-Tensoren erzeugter Raum hat Dimension mindestens so groß wie jede seiner beiden Trägerdimensionen: Wähle eine Basis aus den Rang-eins-Generatoren; ihre jeweiligen Faktoren spannen den Träger. Somit
\[
  h\ \ge\ \dim R_{\rm akt}
      \ \ge\ \kappa_0+\dim S_{\rm akt}(x)
      \ \ge\ \kappa_0+\max(a,b).
\]
Hier wird nicht angenommen, dass die aktiven Produkttensoren unabhängig sind. Der spurlos ausgewertete Teil und das reine Brent-Urbild werden im **selben** linearen Quellraum gezählt.

**hergeleitet.** Nach Erweiterung zum algebraischen Abschluss bleibt \(\kappa_0\) gleich (Kern einer konstanten linearen Abbildung). Fables Rang-eins-Ausschluss gilt auch dort für dieselbe Zerlegung. Im tatsächlichen Träger \(X_0^*\otimes Y_0^*\) ergibt der projektive Dimensionssatz für den Segre-Raum daher \(\kappa_0\le(a-1)(b-1)\). Für \(\kappa_0>0\) und \(a\le n\) folgt \(b\ge 1+\lceil\kappa_0/(n-1)\rceil\) und somit \(h\ge\kappa_0+1+\lceil\kappa_0/(n-1)\rceil\).

## 2. Warum daraus kein Abfall unter \((n-2)m\) folgt

**gerechnet.** Setzt man nur \(h\le r\), erhält man im Bereich \(r=(n+2)m+O(1)\) höchstens \(\kappa_0\le ((n-1)(n+2)/n)m+O(1)=(n+1-2/n)m+O(1)\) aus der neuen Zählung allein. Das ist schwächer als selbst Fables Rang-eins-Schranke. Bei \(n=5\) sind beispielhaft \(a=5,\ b=m,\ \kappa_0=3m,\ h=4m,\ r=7m+1\) für \(m\ge4\) mit sämtlichen hier abgeleiteten Zählungen vereinbar. Für Fables Bündelungleichung könnte in dieser **reinen Zahlenprobe** \(s=4\), \(\dim Y_{\rm Spur}=2m\) stehen; dann \(2m+(2m+1)\le4(m+4)\), und die im Bericht eingesetzte Yang-Ungleichung \(\delta\ge s/8\) verlangt nur \(1\ge1/2\). Das ist weder ein Teilmodell für die Produkte noch ein Gegenbeispiel zur gewünschten Schranke.

**hergeleitet.** Die M3d-Idee im festen Quotienten landet hier genau an der falschen Termklasse. Quotientiere die dualen Ausgabeformen durch \(K_0^\perp\). Dort hat die \((x,y)\)-Auswertung des \(r\)-ten Produkts die auf \(K_0\) eingeschränkte Form \(t\mapsto \lambda_r(t)y(x)\). Daher verschwinden bei \(y(x)=0\) **alle** projizierten Produktzeilen, während die Auswertung mit \(y(x)=1\) die \(\kappa_0\) Richtungen des Quotienten braucht. Es gibt keinen Widerspruch: Beim Verschiebeschritt aus (MM) kann man eine Auswertung mit \(y(x)=1\) nur dann in \(y^\perp\) schieben und dabei den linken Faktor unverändert lassen, wenn dessen Abbildung einen geeigneten Kernvektor besitzt. Für die aktiven Terme ist die Abbildung aus dem zweidimensionalen inneren Raum wegen Linksrang zwei injektiv. Gerade diese Terme tragen nach Brent den ganzen nichtverschwindenden Quotienten. Die Inklusion (5) kontrolliert den Spur-null-Anteil; sie liefert in dieser Projektion keine obere Schranke für die Zahl der nichtverschiebbaren Terme. Das ist die Bruchstelle, nicht ein Gegenbeispiel gegen S1 oder (MM).

**offen.** Für eine Steigung braucht man eine neue obere Schranke auf die aktiven Terme oder eine weitere **unabhängige** lineare Belastung im selben Produktraum, die \(h\) zusammen mit \(r\) gegen \(\kappa_0\simeq(n-2)m\) zwingt. Die gefundene Stärkung ist linear für die Zahl der aktiven Terme, aber gibt keinen linearen Gewinn für die gesuchte obere Schranke auf \(\kappa_0\), auch nicht bei \(n=5\). Nach Abbruchregel endet der erste Durchgang hier; kein Teilmodell und keine neue Steigung.

