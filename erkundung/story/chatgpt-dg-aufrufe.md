Außerhalb der Stufen, ungeprüft, kein Status.

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| Die bisherigen DG/G+-Aufrufe vor Kontrolle von \(\Delta\) sind unten verzeichnet. Der neue Beweis ersetzt ihre **Ausschlüsse**, nicht das Lemma (DG) für beliebige Profile. | übernommen (Quelle) / hergeleitet | Abhängigkeitsliste und neuen Beweis unabhängig gegenlesen. |
| **Der ganze „plus zwei“-Satz** \(R_K(\langle n,p,m\rangle)\ge(n+p)m+n\) für \(n\ge4,\ p\ge3,\ m\ge n\) hat damit einen Prosabeweis ohne Segre-Schnitt oder determinantiellen Rangabfallort. Keine Schwellen oder Restlisten. | hergeleitet, relativ zu B-044, S1 (SN),(5),(9),(10), (CH)/(KZ), (BLOCK) und dem linearen (K-DG) | Kein formaler Status. Insbesondere die Blocksumme und den letzten kleinen Kanal gegenlesen. |
| Auch \(\langle4,3,4\rangle\) und \(\langle4,4,4\rangle\) sind im neuen Weg enthalten. Für \(\langle4,3,4\rangle\) reicht im letzten Profil der gewichtete quadratische Preis S1 §5.1 in **einem** Kanal: \(10>7\). | hergeleitet | Für die Schranke 32 bzw. 36 ist kein Peng–Wu-Eingang nötig; keine Aussage zur bereits stärkeren Schranke 37 für \(\langle4,4,4\rangle\). |
| Die neuen Eingänge sind nicht „nur Dimensionsarithmetik“: Lineares Kneser bleibt bei (BLOCK), S1s gewichtete Quadriken bleiben für (10) und den einzelnen kleinen Kanal. | übernommen (Quelle) / hergeleitet | Nicht mit einem Kurzbeweis ohne sämtliche Strukturlemmata verwechseln. |

# Aufrufe von (DG)/(G+) und ein gemeinsamer Ersatzbeweis

**übernommen (Quelle).** Lesestand: [Commit 69fa99199a86abbe7580e3584260f82fbadffa0c von main](https://github.com/Justus42/matmul-rank-n2m/commit/69fa99199a86abbe7580e3584260f82fbadffa0c). Geprüfte Kette: [Auftrag](https://github.com/Justus42/matmul-rank-n2m/blob/69fa99199a86abbe7580e3584260f82fbadffa0c/erkundung/story/auftrag-chatgpt-dg-aufrufe.md), [Bausteintabelle](https://github.com/Justus42/matmul-rank-n2m/blob/69fa99199a86abbe7580e3584260f82fbadffa0c/erkundung/story/opus-gesamtdarstellung-plus-zwei.md), [Quotientenbericht (Q1)/(Q2)](https://github.com/Justus42/matmul-rank-n2m/blob/69fa99199a86abbe7580e3584260f82fbadffa0c/erkundung/story/chatgpt-plus-zwei-quotient.md), [S1](https://github.com/Justus42/matmul-rank-n2m/blob/69fa99199a86abbe7580e3584260f82fbadffa0c/erkundung/format-npm/chatgpt-stapleton-plus-eins.md), [S2](https://github.com/Justus42/matmul-rank-n2m/blob/69fa99199a86abbe7580e3584260f82fbadffa0c/erkundung/format-npm/chatgpt-stapleton-plus-zwei.md), [Neon §2.1](https://github.com/Justus42/matmul-rank-n2m/blob/69fa99199a86abbe7580e3584260f82fbadffa0c/erkundung/format-npm/antigravity-stapleton-potential.md), [Opus’ K-DG-Gegenlesung](https://github.com/Justus42/matmul-rank-n2m/blob/69fa99199a86abbe7580e3584260f82fbadffa0c/erkundung/format-npm/opus-gegenlesung-stapleton-kdg.md), [(CH*), §§1–7 und Anhänge](https://github.com/Justus42/matmul-rank-n2m/blob/69fa99199a86abbe7580e3584260f82fbadffa0c/erkundung/format-npm/opus-ch-luecken.md), [Lückenkarte und Randreduktion](https://github.com/Justus42/matmul-rank-n2m/blob/69fa99199a86abbe7580e3584260f82fbadffa0c/erkundung/format-npm/opus-plus-zwei-ueberall.md), [Schwellenrand](https://github.com/Justus42/matmul-rank-n2m/blob/69fa99199a86abbe7580e3584260f82fbadffa0c/erkundung/format-npm/chatgpt-schwellenrand.md), [(RT)/(RI) §5](https://github.com/Justus42/matmul-rank-n2m/blob/69fa99199a86abbe7580e3584260f82fbadffa0c/erkundung/format-npm/fable-critical-pairs.md), [verschärftes (RT)](https://github.com/Justus42/matmul-rank-n2m/blob/69fa99199a86abbe7580e3584260f82fbadffa0c/erkundung/format-npm/chatgpt-rt-verschaerfung-l5-l6.md), [(KZ)/(CH), §§2 und 7](https://github.com/Justus42/matmul-rank-n2m/blob/69fa99199a86abbe7580e3584260f82fbadffa0c/erkundung/format-npm/fable-delta-positiv.md), [Neons Bündelgegenlesung](https://github.com/Justus42/matmul-rank-n2m/blob/69fa99199a86abbe7580e3584260f82fbadffa0c/erkundung/format-npm/antigravity-gegenlesung-buendel-1218.md).

**hergeleitet.** Autor: OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Keine Repo-Änderung, keine Lean-Arbeit und keine neue Profilsuche. „Ohne Geometrie“ meint ohne die in R2/R3/R8 aufgerufenen Segre- und determinantiellen Dimensionssätze, nicht ohne Ableitungen, gewöhnliche Ränge oder lineares Kneser. B-044 bleibt der Eingang für kürzere Längen.

## 1. Aufrufliste der bisherigen Kette

**hergeleitet.** „Kontrolliert“ meint \(\Delta=0\) oder eine belegte obere Schranke, bei der beide Zweige des linearen (K-DG) die benötigte rechte Seite liefern. Für S1 (7) bei \(0\le w\le d-1,\ m\ge n\) genügt \(w<d-\Delta\) und \(a\Delta\le(a-1)(d-1-w)\). Für (G+) bei \(w<0\) ist der korrekte Vergleich hingegen mit \(d+a+w-1\), nicht mit dem Ausdruck der S1-(7)-Fassung. Allgemein kann man bei einem (DG)-Aufruf mit Parameter \(v\) direkt beide Zweige mit \(d+(a-v)(w+v)\) vergleichen. Die Tabelle erfasst die tragenden Pfade, daneben die doppelten Filteraufrufe und die historischen Eingangsfassungen; bloße Literaturvergleiche und die ausgeschlossenen Nebenthemen zählen nicht als Beweisschritte.

| Ort, Baustein | Profil/Bereich und genau verwendeter Aufruf | \(\Delta\) **vor diesem Aufruf** | Status im Ersatzweg |
|---|---|---|---|
| S1 §4.4 (R2) | Beweis von (7), allgemein; bei \(w\le-1\) ist dessen rechte Seite für \(l\) höchstens \(d\) | keine Kontrolle | Allgemeines Lemma nicht neu bewiesen; nicht mehr benötigt. |
| S1 §6 und §7.2 (R0/R1) | Prosa für kürzere Länge \(e=d-1\): (7) im kleinen \(j\)-Zweig bzw. zum Ausschluss \(q\le2\) bei \(d=3,a=2\) | in der ursprünglichen Prosa keine Kontrolle | B-044 als vorhandenen Eingang verwenden; die Gesamtdarstellung R2/§3 nennt dort den Ersatz über (7w) und Kopplung. S1 §7.3/§7.4 enthalten keinen weiteren (7)-Aufruf. |
| S2 §2.1 (R2) | S1 (7) als (G1), dann (G-alt) im kleinen \(j\)-Zweig | keine | Definition/Profilfilter, nicht mehr aufrufen. |
| S2 §2.2–2.3 (R3) | Allgemeines (DG); für (G+) \(v=1-w\) bei \(1-d\le w\le0\), \(v=1\) bei \(0\le w\le d-1\); daraus (P+) | keine; (W) ist unabhängig von (DG) | (G+)/(P+) im Schluss nicht mehr nötig. |
| S2 §4.1 (R3/R6) | (P+) vor \(u=0\) und (Q-out) im Streifen \(d\ge5,\ a\ge\lfloor d/2\rfloor+2\) | keine zum Zeitpunkt des (P+)-Aufrufs | Gleichmäßiger Ersatz §3. |
| S2 §4.2 (R3/R6) | Bei \(d=a=4\) erst (P+); danach (DG) \(v=1\) für \(q\le3,w=0\), zuletzt \(v=2\) bei \(q=3,w=0\) | beim ersten (P+) unkontrolliert. Nach \(u=0,\delta=1,q\ge3\) ergibt (CH*) bereits \(\sigma_w\le4-1-3(3/4)=3/4\), also \(\Delta=0\), bevor \(v=1,2\) gebraucht werden | Die zwei späten (DG)-Aufrufe wären durch (QD) schon ersetzbar; §3 umgeht auch den frühen Aufruf. |
| S2 §5.1; Neon §2.1.3 Punkt 1 (R8/R9) | Gerader KD-Rand: (P+) erzeugt zunächst \(q=0\), (G+) fixiert \(w=-d/2\); danach KD. Ungerader Streifen: (P+ mit Schlupf) für \(\sigma_w\ge1\) bzw. KD im Nullschlupfzweig | gerade: vor (G+) noch nicht null, **nach** der Randeinengung \(\sigma_w=0\). Ungerade: \(\sigma_w\ge1\) kontrolliert den Spalt nicht nach oben; bei Nullschlupf \(\Delta=0\) | Frühe Aufrufe entfallen durch §3. Der eigentliche KD-Schluss war schon linear ersetzt. |
| Neon §§2.1.1–2.1.2 Schritt 4 / §2.1.3 (R8/R9) | Kneser–Segre-Schritt im alten (KD)/(K-DG), danach (K-DG-Kette) | ursprüngliche explizite Spaltbedingung; für die Kette nur im angenommenen Gegenfall \(\sigma_w<d-l/a\) | Exakt (Q1)/(Q2); die Kette bleibt unverändert. |
| Neon §2.1.2 nach der Kette; §2.1.3 Punkte 2–3 und Opus §§3.3–3.5 (R8/R9) | (G+) steckt in (P+ mit Schlupf) und (K-P+); verwendet für \(d\ge5,a\ge3\) bzw. \(d\ge6,a=2\) und die Schwellen \(m_0\) | die Kette gibt eine **untere**, keine für (G+) geeignete obere Schlupfschranke | §3 ersetzt die Schwellenbeweise einheitlich bis \(m=n\). |
| Neon §2.1.3 Punkt 2, \(d=4,a=3\); Opus §3.5 | (P+ mit Schlupf), später (7) im Zweig \((\delta,\sigma_w)=(1,1)\); der Nullschlupfzweig benutzt die Kette | beim ersten Aufruf nicht ausreichend kontrolliert. Spät \(\Delta\le1\); mit (CH-w), \(q\ge3\), \(w\ge q-2\) folgt \(q=3,w=1\), und \(3\Delta\le4\) | Spätes (7) linear ersetzbar; der gesamte Sonderfall fällt unter §3. |
| Neon §2.1.3 Punkt 4 / Opus §4.1 (R10) | S1 (7) nach der Kneser-Kette für \(d=a=3,m=5\); wählt aus \(l=5,6,7,8\) den §7.3-Rand | \(\sigma_w\ge1\) ist keine obere Kontrolle; weder \(\Delta=0\) noch der Test ist im ganzen Filterzweig belegt | §4.1 ersetzt den ganzen Filter und den §7.3-Transfer. |
| Opus, CH-Lücken §§2, 4–6, Anhang A/B (R13–R15); Gesamtdarstellung §4.3 | Skript: (7)/(G1), (DG) für jeden zulässigen \(v\) und (K-DG) mit \(\sigma_w\); (P+) als Folgerungsfilter notiert. L1: bei \(a=2\) ist (DG) über (7) hinaus leer. L2: die beiden letzten Profile haben \(\sigma_w=0\). L3 §4 Punkt 6 streicht \(q=0,w=0\) mit (7). | im Vorfilter nicht allgemein kontrolliert; L3 hat konkret \(\sigma_w=2\) und der einfache Vergleich mit \(\Delta\le2\) reicht nicht | L3-Rand schon im Quotientenbericht via (RT)/(RI) entfernt. Hier werden sämtliche Listen für den Satz entbehrlich. |
| Opus, CH-Lücken §3 Punkt 6 (R13, L4) | direkter (7)-Aufruf bei \(m=6,q=0,l=5,w=0,\sigma_w=3\) | \(\Delta\le3\), aber bei \(a=2,d=5\) wäre für den einfachen Test \(\Delta\le2\) nötig | §3, auch im Endprofil direkt: \(\rho=d,\Delta<d\), (RT)/(RI) reichen. Der \(q=1\)-Zweig nutzt schon (CH-w). |
| Opus, Lückenkarte §3; Schwellenrand §1 (R17/R18) | Skript benutzt (7)/(DG); im analytischen Weg (K-P+) für \(u=0\), vor \(s=0\), und erneut für \(q=0,\delta_{\max}\); der gewichtete Preis übernimmt diese Reduktion | vor dem ersten (K-P+) keine geeignete Kontrolle; \(u=q=0\) darf nicht zur Rechtfertigung seines eigenen Eingangs verwendet werden | §3 ersetzt Reduktion und Schluss gemeinsam; kein (Q)-Preis des Schwellenrands mehr nötig. |
| Verschärftes (RT) L5/L6, Eingänge (R19) | nach der Reduktion (G+) zum Nachweis \(w\le1-a\) und \(\Delta<d\) | \(\Delta\) wird dort gerade erst mit (G+) beschränkt | Schon im Quotientenbericht ohne (G+) aus (CH)/(CH*) ersetzbar; §3 benötigt keine Randreduktion. |

## 2. Gemeinsame Eingänge und verschärfte Trägerbilanz

**übernommen (Quelle).** Wir prüfen die Länge \(r=(n+p)m+d\), \(d=n-1\ge3,\ a=p-1\ge2,\ m\ge d+1\). Schreibe \(u=\rho-d,\ l=d+u+q,\ k=am-s,\ w=j-m,\ \sigma=\sigma_w=w-h+d^2\ge\Delta\), \(B_*=l-aw\). Wie in (CH*) setze \(H(q)=(d-2)q/2\) für \(d\ge4\), \(H(q)=\lceil q/2\rceil\) für \(d=3\). Stern, (CH) und (CH*) liefern ohne (DG):
\[
 j\ge m-d+(d-1)u+\delta+H(q)+\sigma,\qquad
 w\le \frac{u}{a-1}+\frac q a,\qquad
 \delta+\sigma+\left(d-1-\frac1{a-1}\right)u+H(q)-\frac q a\le d. \tag{C}
\]
Aus S1 (1),(10) gilt \(\rho\le k\le\rho+(d-1)\delta\), und \(s\ge2\) erzwingt \(k\ge2d-1\). Insbesondere ist \(j\ge1\).

**hergeleitet.** Bereits (C) ergibt \(\Delta\le\sigma\le d-1\) in **allen** betrachteten Formaten: Die \(u\)-Koeffizienten sind positiv, \(H(q)-q/a\ge0\). Bei \(\sigma=d\) wäre \(u=\delta=0\), daher \(k=d,\ s=am-d\ge2\), gegen (10). Somit hat kein Stabilisatorblock linke Dimension \(d_\nu=n\), denn der allein verbrauchte \(d\) aus (BLOCK). Das kontrolliert den Spalt früher als die bisherige Kette, reicht aber für den einfachen (DG)-Vergleich nicht in jedem Einzelprofil.

**hergeleitet.** Verstärktes (RT) in der allgemeinen Fassung: Hat eine Vereinigung \(I\) von Blöcken linke Auswertungsdimension \(c\le d\), ergänze bis zu \(d-c\) auf \(B\) unabhängige Koordinaten außerhalb von \(I\). Es bleiben höchstens \(d\) linke Nullbedingungen. (RT) gibt
\[
 \rho\ \ge\ \min(am,\operatorname{rk}\operatorname{pr}_I B+d-c).
\]
Bei \(am>\rho\) folgt für den rechten Träger \(k(I)\) daher \(a\,k(I)\le u+c\). Insbesondere gilt bei \(u=0\) für jeden Block \(a k_\nu\le d_\nu\le j_\nu\). Die zweite Ungleichung folgt durch Multiplikation von \(\mathcal A|_{I_\nu}\) mit einer voll getragenen Einschränkung eines Vektors aus \(D^\vee\) und anschließende Projektion auf \(G_\nu\). Existenz dieses Vektors folgt durch Vermeiden endlich vieler Koordinatenhyperebenen über dem S1-Funktionenkörper. Trägerbedingungen für Ausgabeformen kommen aus konstanten Gleichungen und überleben die S1-Diagonalnormalisierung. Jeder aktive Block hat \(k_\nu\ge1\), weil sein Ausgabedualteil \(R_\nu\ne0\) ist. Somit
\[
 a\psi\le j,\qquad (a-1)\psi\le\Delta\le\sigma,\qquad \sigma\ge1 \quad(u=0). \tag{T}
\]
Denn aus \(a k_\nu\le d_\nu\) und \(k_\nu\ge1\) folgt \((a-1)k_\nu\le d_\nu-1\), und mindestens ein Block ist aktiv. Mit \(b'=a(m-\psi)\ge am-j\) ergibt (RI), **falls \(b'\ge d\)**,
\[
                 l\ge d+(a-1)j. \tag{R}
\]
Die untere Schranke \(b'\ge d\) wird in jedem Einsatz unten ausdrücklich gezeigt.

## 3. Ein gemeinsamer Beweis für \(n\ge5\)

**übernommen (Quelle).** Für \(d\ge4\) liefert Neons (K-DG-Kette) §2.1.2, mit dem linearen Ersatz (Q1)/(Q2), \(\sigma\ge d-l/a\). Ihre Herleitung benutzt (2), (4), \(B_*\ge0\) und (K-DG), nicht (G+). Kombiniert mit (C) gibt das
\[
 \delta+\left(d-1-\frac1{a-1}-\frac1a\right)u
             +\left(\frac{d-2}{2}-\frac2a\right)q\le \frac d a. \tag{E}
\]

**gerechnet.** Für \(a\ge3,d\ge4\) ist der \(u\)-Koeffizient mindestens \(d-11/6>d/3\ge d/a\); der \(q\)-Koeffizient ist nichtnegativ. Also \(u=0\). Bei \(a=2,d\ge6\) ist der \(u\)-Koeffizient \(d-5/2>d/2\), wieder \(u=0\). In den zwei Fällen \(a=2,d=4,5\) würde \(u>0\) nach (E) \(u=1,\delta=0\) erzwingen. Dann \(k=d+1<2d-1,\ s=2m-d-1\ge2\), Widerspruch. Somit gilt stets \(u=0,\ \rho=d<am\). Auch \(\delta\ge1\), da bei \(\delta=0\) wieder \(k=d,\ s\ge2\) wäre. (T) ist nun verfügbar.

**gerechnet.** Für \(a\ge3\) gibt (C) und \(\delta\ge1\) die Schranke \(w\le q/a\le(d-1)/2\), weil \(a((d-2)/2-1/a)\ge2\). Also \(b'\ge (a-1)m-w\ge d\). Für \(a=2,\ w\le1\) gilt \(b'\ge m-w\ge d\). Für \(a=2,\ w\ge2\) ist \(q\ge4\), und (C) gibt \(\sigma\le d-1-2(d-3)=5-d\le1\) (ein negativer Wert wäre schon unmöglich). Aus (T) folgt \(\psi\le1\), also \(b'\ge2(m-1)\ge d\).

**hergeleitet.** Damit gilt (R). Aber aus (C), \(u=0\) und \(d\ge4\) folgt \(j\ge m-d+\delta+H(q)+\sigma>q\), weil \(H(q)\ge q\). Also \(l=d+q<d+(a-1)j\). Widerspruch. Das ersetzt S2 §4, die KD-Streifen, L3/L4 und die gesamte analytische Route L5/L6, und zwar ohne (Q-out), Schwellenreduktion oder Aufzählung. (Q1)/(Q2) treten über die Kette ein; die unkontrollierten Aufrufe von (G+) werden nicht punktweise nachgespielt.

## 4. Die beiden Viererformate

### 4.1 \(d=a=3,\ m\ge4\)

**übernommen (Quelle).** Die geometriefreie Kneser-Kette \(\sigma\ge3-l/3\) ist für diesen Fall die Rechnung aus Opus, CH-Lücken §1, nach Ersetzen von (K-DG) durch (Q1)/(Q2): im angenommenen Gegenfall liegt \(3-\sigma+2j-l\) nach Stern mindestens bei \(2m-6+\sigma+3u+2\delta+(2\lceil q/2\rceil-q)>0\); der andere Zweig liegt ebenfalls über \(l\). (C) lautet hier \(3u/2+\delta+\sigma+\lceil q/2\rceil-q/3\le3\).

**gerechnet.** \(u\ge2\) würde \(u=2,\delta=q=\sigma=0\) erzwingen und widerspricht \(3\sigma\ge9-l\). Bei \(u=1\) ist \(\delta\ge1\) nach (10), weil sonst \(k=4,\ s\ge2\). Es folgt \(\sigma=0\) und \(q\in\{0,2\}\) aus \(\lceil q/2\rceil-q/3\le1/2\). Dann \(l\le6<9\), ebenfalls unmöglich. Bei \(u=0\) gilt \(\delta\ge1\); (C) liefert \(q/6\le2\), also \(w\le q/3\le4\). Mit (T) folgt \(b'\ge2m-w\ge4>d\). (R) müsste \(l\ge d+2j\) geben, während (C) \(2j\ge2(m-3+\delta+\sigma)+2\lceil q/2\rceil>q\) erzwingt. Widerspruch. Das erfasst \(m=4,5\) und alle größeren \(m\).

### 4.2 \(d=3,a=2,\ m\ge4\)

**übernommen (Quelle).** Hier benutzen wir die Kneser-Kette nicht. (C) gibt
\(\delta+\sigma+u+\lceil q/2\rceil-q/2\le3\) und
\(w\ge-3+2u+\delta+\lceil q/2\rceil+\sigma\).
Insbesondere \(0\le u\le3\); die globale Kontrolle \(\Delta\le\sigma\le2\) aus §2 gilt weiterhin. Zudem \(am=2m\ge8>\rho\).

**gerechnet.** **\(u=0\):** Nach (10) gilt \(\delta\ge1\), und (T) gibt \(\psi\le\sigma\le2\) sowie \(\sigma\ge1\). Also \(b'\ge2(m-2)\ge4\), und (R) fordert \(l\ge3+j\). Doch \(l\le m+3\) gibt \(q\le m\), und \(j\ge m-1+\lceil q/2\rceil>q\) für \(m\ge4\). Widerspruch.

**gerechnet.** **\(u=1\):** Nach (10) gilt \(\delta\ge1\) und daher \(\sigma\le1\). Der gemeinsame gewöhnliche rechte Träger hat Dimension höchstens eins: Andernfalls würden höchstens zwei gewöhnliche Blöcke zwei Dimensionen liefern, entgegen \(2k(I)\le1+c\le3\) aus dem verschärften (RT). Höchstens ein Zweierblock kommt hinzu; sein rechter Träger hat ebenfalls Dimension höchstens eins. Somit \(\psi\le2\). Die Sternuntergrenze in (C) gibt \(B_*\le4-2\sigma\le4\), (RI) dagegen \(B_*\ge4+3=7\).

**gerechnet.** **\(u=2\):** Hier \(\delta+\sigma\le1\), \(B_*\le3-2(\delta+\sigma)\le3\). Mit \(\kappa=\lfloor5/2\rfloor=2\) hat der gemeinsame gewöhnliche Träger nach (RT) höchstens zwei Dimensionen. Es gibt höchstens einen Zweierblock. Hat er rechten Rang zwei, muss jede gewöhnliche Richtung in ihm liegen: Sonst hätte deren Vereinigung mit dem Zweierblock linke Kosten \(\le3\) und rechten Rang mindestens drei, gegen (RT). Hat er Rang höchstens eins, ist die Summe ohnehin höchstens drei. In allen Fällen \(\psi\le3\), also \(b'\ge2\) und (RI) verlangt \(B_*\ge4\).

**hergeleitet.** **\(u=3\):** (C) verlangt \(\delta=\sigma=0\) und gerades \(q\); die obere und untere Schranke für \(w\) fallen bei \(3+q/2\) zusammen, also \(B_*=0\). Nach (1) ist \(k=\rho=6\). (KZ) 5 zerlegt in zwei isomorphe Kanäle: \(k^i=3,\ s^i=m-3\), \(\mathcal A B(D^i)\subseteq B^i\), \(\dim B^i=m\), \(\dim P^i=j=m+3+q/2\). Für \(m\ge5\) greift Neons vorhandener Kanalbeweis: (10) in seiner Unterraumfassung aus S1 §5.2 gibt \(\dim\mathcal A B(D^i)\ge s^i+2d-1=m+2>m\). Für \(m=4\) erzwingt \(6+q=l\le7\) und die Parität \(q=0\). Nimm \(0\ne\eta\in D^i\) (Dimension eins). Weil \(\mathcal A B_\eta\subseteq B^i\), liegt \(\mathcal A^2 B_\eta\subseteq P^i\). S1 §5.1 gibt \(\dim(\mathcal A^2 B_\eta)=\binom{5}{2}=10\): Die dort gewichtete Auswertung \(\mu_\eta Q(A)\) unterscheidet sich von \(B_\eta Q(q_X)\) nur um die invertierbare diagonale Skalierung mit S1s Normalisierungsvektor. Die Quadrikeninjektivität gilt auch in Charakteristik zwei. Aber \(\dim P^i=7\). Widerspruch. So fällt auch die Länge \(31\) bei \(\langle4,3,4\rangle\) relativ zu B-044.

## 5. Reichweite und Gegenlesung

**hergeleitet.** Für \(p>n\) genügt wie bisher B-044 in der umorientierten Form: Falls \(p\le m\), verwende \(\langle p,n,m\rangle\); falls \(p>m\), verwende \(\langle m,n,p\rangle\). Zusammen mit §§3–4 und B-044 zum Ausschluss kürzerer Längen ist im **neuen Pfad** kein Aufruf von (DG), (G+), S1 (7) oder des (G+)-Anteils von (K-P+) übrig. Insbesondere ist der frühere Profillauf keine Prämisse.

**offen.** Dies ist kein Beweis des allgemeinen geometrischen Lemmas (DG) durch (Q1)/(Q2). Stattdessen ersetzt der neue Pfad dessen Funktion in genau dieser Länge durch (CH*) und die Trägerbilanz (T). Gegenlesen: (i) den Übergang von Blockträgern zu beiden Schranken in (T), (ii) die \(b'\ge d\)-Fälle vor (R), (iii) den gewichteten Preis im einzelnen Kanal bei \(m=4\). Kein Prüf- oder Publikationsstatus geändert.
