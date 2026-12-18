Außerhalb der Stufen, ungeprüft, kein Status.

# Gemini-App: Nachlese Yang, arXiv:2609.14393v3, rk(L)

Auftrag: `auftrag-gemini-app-yang-rkl.md`. Gemini-App (Google), drei Teile mit OK dazwischen; Justus hat das PDF von Version 3 hochgeladen. Antworten unverändert übernommen (Datei von Justus hochgeladen). Autor: Google Gemini (App; genaue Modellversion nicht verifiziert).

## Teil 1: Definitionen, Lemma 10, Lemma 11

Gelesen wurde das vollständige 8-seitige PDF von **Version 3**: Jason Yang, *New lower bounds on tensor rank of $(n, 2, m)$ matrix multiplication with GPT-6*, `arXiv:2609.14393v3 [cs.CC]`, 12. Oktober 2026.

---

### Definitionen von $r$, $L$, $H$, $\operatorname{rk}(H)$ und $\operatorname{rk}(L)$ (Abschnitte 1–4)

Das Paper baut die Größen für den Matrixmultiplikationstensor $\langle n, 2, m \rangle$ (mit $m, n \ge 3$) wie folgt auf:

* **$r$ (Rang der betrachteten Zerlegung):** In Abschnitt 1 wird eine $R$-Rang-Zerlegung von $\langle k, l, m \rangle$ als Liste linearer Abbildungen $\alpha_r : \mathbb{F}^{k \times l} \to \mathbb{F}$, $\beta_r : \mathbb{F}^{l \times m} \to \mathbb{F}$ und Matrizen $C_r \in \mathbb{F}^{k \times m}$ ($0 \le r \lt R$) mit $AB = \sum_r \alpha_r(A)\beta_r(B)C_r$ definiert, umgeschrieben zu $AB = W D(A) \mathcal{B}(B)$ mit $D(A) := \operatorname{diag}(\alpha_0(A), \dots, \alpha_{R-1}(A))$, $\mathcal{B}(B) := (\beta_0(B), \dots, \beta_{R-1}(B))^\top$ und $W(t \in \mathbb{F}^R) := \sum_r t_r C_r$. Ab Abschnitt 2 nutzt das Paper ohne gesonderte Umbenennung kleines $r$ als Rang der Zerlegung (statt $R$), etwa in $\dim(\ker(W)) = r - 2m$ für $\langle 2,2,m \rangle$ sowie in Abschnitt 4 mit $\dim(\ker(W)) = r - nm$ und $\dim(\ker(W)/J) = r - (n+1)m$.
* **Normalisierung und Basisobjekte ($U, f_i, g, J$):** Ohne Beschränkung der Allgemeinheit wird vorausgesetzt, dass $\mathbb{F}$ unendlich ist (sonst Übergang zum algebraischen Abschluss), kein $\alpha_r$ konstant $0$ ist und nach Basiswechsel $D(e_{0,0})$ invertierbar ist (in Abschnitt 3, Lemma 6, zusätzlich zur *strong normalization* verstärkt: für alle $v \in \mathbb{F}^{l \times m} \setminus \{0\}$ ist $\{f_i(v) : 0 \le i \lt k\}$ linear unabhängig). Für $\langle n, 2, m \rangle$ mit $m, n \ge 3$ werden analog zu Abschnitt 2 definiert:
* $U = \begin{bmatrix} 0 & \dots & 0 \\ * & \dots & * \end{bmatrix}$ als Raum der $2 \times m$-Matrizen mit oberer Nullzeile ($\dim(U) = m$)
* $f_i(x) = D(e_{i,0})\mathcal{B}(x)$
* $g(x) = D(e_{0,1})\mathcal{B}(x) - D(e_{0,0})\mathcal{B}(e_{0,1}x)$
* $J = f_0(U)$ (mit $f_i(U), g(U) \subseteq \ker(W)$, $f_0$ injektiv und $\dim(J) = \dim(U) = m$)


* **$l$, $U^{\wedge d}$ und $h$ (Abschnitt 4):**
* $l : U^{n-1} \to \ker(W) : l(u_1, \dots, u_{n-1}) = \sum_{1 \le i \lt n} f_i(u_i)$
* $U^{\wedge d} := \{ c \in U^{d \times d} : c_{i,i} = 0,\; c_{j,i} = -c_{i,j}\; \forall 1 \le i, j \le d \}$
* $h(c \in U^{\wedge (n-1)}) = (l(c_{1,:}), \dots, l(c_{n-1,:}))$, wobei $c_{i,:}$ die $i$-te Zeile von $c$ bezeichnet („We call $h$ the skew augmentation of the map $l$.“).


* **$L$ und $H$ (Abschnitt 4, wörtlich):** „For convenience, define the quotient maps $L(u) := l(u) + J$, $H(c) := h(c) +_{\mathrm{elt}} J$. The elements of $h$ and $H$ are indexed $1, \dots, n-1$.“ Dabei steht $+_{\mathrm{elt}}$ laut Abschnitt 2 für die komponentenweise Addition des Unterraums $J$, also $H(c) = (l(c_{1,:}) + J, \dots, l(c_{n-1,:}) + J)$.
* **$\operatorname{rk}(H)$ und $\operatorname{rk}(L)$:** Eine separate Definitionszeile für $\operatorname{rk}(\cdot)$ enthält das Paper nicht; $\operatorname{rk}$ steht für den linearen Rang (Bilddimension) der jeweiligen linearen Abbildung, wie im direkten Anschluss an Lemma 10 über $\dim(\operatorname{im}(L)) = \operatorname{rk}(L)$ und den Rangsatz $\dim(U^{\wedge (n-1)}) - \dim(\ker(H)) = \operatorname{rk}(H)$ (im Original mit dem Druckfehler `ker(H)` statt `\dim(\ker(H))`) verwendet wird.



---

### Lemma 10 (Abschnitt 4)

**Voraussetzungen und Definition von $\Phi$:** Im oben beschriebenen Rahmen für $\langle n, 2, m \rangle$ ($m, n \ge 3$, $\mathbb{F}$ o. B. d. A. unendlich, kein $\alpha_r \equiv 0$, $D(e_{0,0})$ invertierbar) definiert Abschnitt 4 unmittelbar vor Lemma 10 wörtlich:

> „Our new map of interest is
> 
> $$\Phi : U^{n-1} \oplus U^{\wedge (n-1)} \to \operatorname{im}(L) \oplus (\ker(W)/J)^{n-1}$$
> 
> 
> $$\Phi(u, c) = \bigl(l(u),\, \dots, -g(u_i) + h(c)_i, \dots_{1 \le i \lt n}\bigr) +_{\mathrm{elt}} J.$$
> 
> 
> “

(Hinweis zur Texttreue: Im PDF steht beim Laufindex in dieser Formelzeile $1 \le i \le n$; aus $u \in U^{n-1}$, der vorangestellten Indizierung $1, \dots, n-1$ von $h$ und der Summe $\sum_{1 \le i \lt n}$ im Beweis ergibt sich eindeutig $1 \le i \lt n$.)

**Wörtliche Aussage:**

> **Lemma 10.** $\ker(\Phi) = 0 \oplus \ker(H)$.
> 
> 

**Beweis im Paper (wörtlich zusammengefasst):**

1. Angenommen $\Phi = 0$. Indiziert man die Komponenten von $\Phi$ als $0, \dots, n-1$, so gilt $D(e_{0,1})\Phi_0 + \sum_{1 \le i \lt n} D(e_{i,0})\Phi_i = 0$, was äquivalent ist zu

$$D(e_{0,1})l(u) - \sum_{1 \le i \lt n} D(e_{i,0})g(u_i) \in D(e_{0,1})J - \sum_{1 \le i \lt n} D(e_{i,0})J,$$



da sich die $h(c)$-Terme wegheben.
2. Die linke Seite vereinfacht sich zu $\sum_{1 \le i \lt n} D(e_{i,0})D(e_{0,0})\mathcal{B}(e_{0,1}u_i)$. Herausfaktorisieren des invertierbaren $D(e_{0,0})$ und Linksmultiplikation mit $W$ liefern

$$\sum_{1 \le i \lt n} e_{i,0}(e_{0,1}u_i) \in e_{0,1}U - \sum_{1 \le i \lt n} e_{i,0}U \implies \sum_{1 \le i \lt n} e_{i,1}u_i \in e_{0,1}U \implies u = 0.$$


3. Damit ist $\Phi = (0, h(c)) + J$, was $H(c) = 0$ erzwingt.



(Beachte: Der Beweis von Lemma 10 nutzt nur die Invertierbarkeit von $D(e_{0,0})$ und nicht die stärkere Normalisierung aus Lemma 6.)

**Unmittelbare Folgerung (Gleichungen (1) und (2) im Paper):** Dimensionsvergleich auf $\Phi$ mit dem Rangsatz $\dim(U^{\wedge (n-1)}) - \dim(\ker(H)) = \operatorname{rk}(H)$ ergibt


$$(n-1)\dim(U) + \operatorname{rk}(H) \le \operatorname{rk}(L) + (n-1)\dim(\ker(W)/J) \tag{1}$$


und durch Einsetzen von $\dim(U) = m$ sowie $\dim(\ker(W)/J) = r - (n+1)m$:


$$r \ge (n+2)m + \frac{\operatorname{rk}(H) - \operatorname{rk}(L)}{n-1}. \tag{2}$$



---

### Lemma 11 (Abschnitt 4)

**Wörtliche Aussage:**

> **Lemma 11.** Let $V$ and $W$ be vector spaces, $d$ be a positive integer, and $l : V^d \to W$ be a linear map. Define $h : V^{\wedge d} \to W^d$, $h(c) := (l(c_{1,:}), \dots, l(c_{d,:}))$. Then $\operatorname{rk}(h) \ge \frac{d-1}{2}\operatorname{rk}(l)$.
> 
> 

**Voraussetzungen:**

* $V$ und $W$ sind Vektorräume (über demselben Grundkörper; stillschweigend wird im Beweis endliche Dimension von $V$ genutzt, um aus Injektivität der Abbildung $\mu$ über Dimensionsgleichheit $d(d-1)\dim(V)$ deren Surjektivität zu folgern).
* $d$ ist eine positive ganze Zahl.
* $l : V^d \to W$ ist linear; $V^{\wedge d} = \{ c \in V^{d \times d} : c_{i,i} = 0,\; c_{j,i} = -c_{i,j}\; \forall 1 \le i, j \le d \}$ und $h(c) := (l(c_{1,:}), \dots, l(c_{d,:}))$.



**Beweis im Paper (wörtlich zusammengefasst):**

1. Betrachte $\mu : (V^{\wedge d})^2 \to (V^d)^{d-1}$, $\mu(c, c') := (c_{1,:} + c'_{2,:}, \dots, c_{d-1,:} + c'_{d,:})$.
2. Injektivität von $\mu$: Aus $\mu(c, c') = 0$ folgt $c_{i,j} + c'_{i+1,j} = 0$ für alle $1 \le i \lt d$ und $1 \le j \le d$ (im PDF fehlt das „$= 0$“ im Text). Mit $c_{i,i} = 0$ und $c'_{i,i} = 0$ erzwingt Einsetzen von $j = i$ bzw. $j = i+1$ zunächst $c'_{i+1,i} = 0$ und $c_{i,i+1} = 0$; durch Antisymmetrie folgen $c_{i+1,i} = 0$ und $c'_{i,i+1} = 0$. Einsetzen von $j = i-1, i+2$ erzwingt $c_{i,i+2} = c'_{i,i+2} = 0$, und Wiederholung dieses Schritts erzwingt $c = c' = 0$.
3. Da Definitions- und Zielraum von $\mu$ beide Dimension $d(d-1)\dim(V)$ haben, ist $\mu$ auch surjektiv.
4. Es gilt $(\dots, h(c)_i + h(c')_{i+1}, \dots_{1 \le i \lt d}) = l_{\mathrm{elt}}(\mu(c, c'))$; eine feste lineare Transformation angewendet auf $(h(c), h(c'))$ nimmt daher alle Werte in $l(V^d)^{d-1}$ an, sodass $2\operatorname{rk}(h) \ge (d-1)\operatorname{rk}(l)$ folgt.



**Unmittelbare Anwendung im Paper:** Angewendet auf $H, L$ mit $d = n-1$ liefert Lemma 11 die Ungleichung $\operatorname{rk}(H) \ge \frac{n-2}{2}\operatorname{rk}(L)$.

---

Ich warte auf dein OK für Teil 2.

## Teil 2: die kombinierte Ungleichung

### Schrittweise Rechnung

Ausgangspunkt sind die beiden Ungleichungen


$$r \ge (n+2)m + \frac{\operatorname{rk}(H) - \operatorname{rk}(L)}{n-1} \qquad \text{und} \qquad \operatorname{rk}(H) \ge \frac{n-2}{2}\operatorname{rk}(L).$$

1. **Subtraktion von $\operatorname{rk}(L)$** auf beiden Seiten der zweiten Ungleichung:

$$\operatorname{rk}(H) - \operatorname{rk}(L) \ge \frac{n-2}{2}\operatorname{rk}(L) - \operatorname{rk}(L) = \left(\frac{n-2}{2} - \frac{2}{2}\right)\operatorname{rk}(L) = \frac{n-4}{2}\operatorname{rk}(L).$$


2. **Division durch $n-1$** (erhält die Ungleichungsrichtung genau für $n-1 > 0$, also $n \ge 2$):

$$\frac{\operatorname{rk}(H) - \operatorname{rk}(L)}{n-1} \ge \frac{n-4}{2(n-1)}\operatorname{rk}(L).$$


3. **Einsetzen in die erste Ungleichung:**

$$r \ge (n+2)m + \frac{\operatorname{rk}(H) - \operatorname{rk}(L)}{n-1} \ge (n+2)m + \frac{n-4}{2(n-1)}\operatorname{rk}(L).$$



---

### Textabgleich: Stehen die beiden Lemmata so im Paper?

Beide Angaben der Sekundärquelle sind verkürzte Wiedergaben der jeweiligen unmittelbaren Folgerungen, nicht der wörtliche Inhalt von Lemma 10 und Lemma 11:

* **Lemma 10:** Im Paper lautet Lemma 10 wörtlich nur $\ker(\Phi) = 0 \oplus \ker(H)$. Die Ungleichung $r \ge (n+2)m + \frac{\operatorname{rk}(H) - \operatorname{rk}(L)}{n-1}$ erscheint erst unmittelbar danach als **Gleichung (2)** – abgeleitet aus Lemma 10 per Dimensionsvergleich für $\Phi$, Rangsatz $\dim(U^{\wedge(n-1)}) - \dim(\ker(H)) = \operatorname{rk}(H)$ sowie Einsetzen von $\dim(U) = m$ und $\dim(\ker(W)/J) = r - (n+1)m$.
* **Lemma 11:** Im Paper ist Lemma 11 allgemein für Vektorräume $V, W$, eine positive ganze Zahl $d$ und eine lineare Abbildung $l : V^d \to W$ mit $h(c) := (l(c_{1,:}), \dots, l(c_{d,:}))$ formuliert und besagt $\operatorname{rk}(h) \ge \frac{d-1}{2}\operatorname{rk}(l)$. Die Ungleichung $\operatorname{rk}(H) \ge \frac{n-2}{2}\operatorname{rk}(L)$ ist die direkt nach dem Beweis stehende Anwendung auf $H, L$ mit $d = n-1$.
* **Zwischenschritt im Paper:** Die kombinierte Ungleichung $r \ge (n+2)m + \frac{n-4}{2(n-1)}\operatorname{rk}(L)$ wird im Paper selbst nicht als eigene Zeile ausgeschrieben; zu Beginn von Abschnitt 4.2 ($n \ge 4$) kombiniert das Paper stattdessen direkt Gleichung (2), Lemma 11 und die aus Lemma 8 (*strong normalization*) folgende Schranke $\operatorname{rk}(L) \ge n-1$ zu $r \ge (n+2)m + \frac{n-4}{2}$.



---

### Genaue Voraussetzungen ($n$, $m$, Grundkörper)

* **Parameter $n$:** Das Paper stellt Abschnitt 4 pauschal unter $n \ge 3$ (und trennt in 4.1 $n = 3$ sowie 4.2 $n \ge 4$). Rechnerisch und beweislogisch gilt die Ungleichung $r \ge (n+2)m + \frac{n-4}{2(n-1)}\operatorname{rk}(L)$ jedoch bereits für alle **$n \ge 2$** (benötigt werden nur $d = n-1 \ge 1$ für Lemma 11 und $n-1 > 0$ für die Division; für $n = 2$ ist $U^{\wedge 1} = 0$, $H = 0$, und die Ungleichung reduziert sich auf $r \ge 4m - \operatorname{rk}(L)$). Die Bedingung **$n \ge 5$** der Sekundärquelle ist für die Gültigkeit der Ungleichung nicht erforderlich, markiert aber genau den Bereich, in dem der Koeffizient $\frac{n-4}{2(n-1)}$ **echt positiv** ist (für $n = 4$ ist er $0$, was $r \ge 6m$ ergibt; für $n = 3$ ist er $-\frac{1}{4}$). Erst wenn man im nächsten Schritt eine untere Schranke für $\operatorname{rk}(L)$ (wie $\operatorname{rk}(L) \ge n-1$) einsetzen möchte, wird $\frac{n-4}{2(n-1)} \ge 0$, also $n \ge 4$ (bzw. $n \ge 5$ für einen strikten Zuwachs über $(n+2)m$) relevant.
* **Parameter $m$:** Abschnitt 4 beginnt im Paper pauschal mit $m, n \ge 3$. Weder Lemma 10 noch Gleichung (2) noch Lemma 11 verwenden jedoch $m \ge 3$ oder $m \ge n$: Für die Konstruktion von $U, J, L, H$ und den Beweis genügt **$m \ge 1$** (mit $\dim(U) = m$, $\dim(\ker(W)) = r - nm$). Die stärkere Voraussetzung $m \ge n$ wird im Paper erst später in Lemma 14 ($\rho \ge n-1$) und Theorem 2 benötigt.
* **Grundkörper $\mathbb{F}$:** Die Schranke gilt über **beliebigen Körpern $\mathbb{F}$** jeder Charakteristik (einschließlich $\operatorname{char}(\mathbb{F}) = 2$), mit einer präzisen Präzisierung zur Normalisierung: Die Abbildungen $L$ und $H$ setzen voraus, dass keine $\alpha_r \equiv 0$ vorkommen und $D(e_{0,0})$ nach Basiswechsel invertierbar ist. Über endlichen Körpern ist ein solcher Basiswechsel im Allgemeinen erst nach Übergang zu einer unendlichen Körpererweiterung $\mathbb{K} \supseteq \mathbb{F}$ (im Paper: algebraischer Abschluss $\overline{\mathbb{F}}$) garantiert; die Ungleichung gilt dann für die über $\mathbb{K}$ normalisierte Zerlegung vom Rang $\le r$ und überträgt sich als Rangschranke auf $\mathbb{F}$, da Körpererweiterung den Tensorrang nicht vergrößert. Weder Lemma 10 noch Lemma 11 scheitern in $\operatorname{char}(\mathbb{F}) = 2$: Da $c_{i,i} = 0$ explizit in der Definition von $U^{\wedge d}$ gefordert wird, gilt $\dim(U^{\wedge d}) = \frac{d(d-1)}{2}\dim(U)$ in jeder Charakteristik, die $h(c)$-Terme in Lemma 10 heben sich wegen $c_{i,j} + c_{j,i} = 0$ und $c_{i,i} = 0$ auch in Charakteristik $2$ weg, und die Division durch $2$ in Lemma 11 erfolgt auf Ebene der ganzzahligen Dimensionen ($2\operatorname{rk}(h) \ge (d-1)\operatorname{rk}(l)$), nicht im Grundkörper. Starke Normalisierung (Lemma 6/8) oder algebraische Abgeschlossenheit (Lemma 9) werden für diesen Schritt noch nicht benötigt.



---

Die abgeleitete Ungleichung der Sekundärquelle ist damit **korrekt** – sie gilt sogar bereits für alle $n \ge 2$ und $m \ge 1$ über beliebigen Körpern (nach dem Basiswechsel mit invertierbarem $D(e_{0,0})$, ggf. über einer unendlichen Körpererweiterung), wobei $n \ge 5$ genau den Bereich mit echt positivem Vorfaktor von $\operatorname{rk}(L)$ auszeichnet. Ungenau ist nur die Etikettierung als „Lemma 10“ und „Lemma 11“, da die Sekundärquelle jeweils nicht den Lemma-Wortlaut selbst, sondern dessen unmittelbare Folgerung (Gleichung (2) bzw. die Spezialisierung $d = n-1$) zitiert.

Ich warte auf dein OK für Teil 3.

## Teil 3: was über rk(L) bekannt ist

## 1. Was im Paper steht (mit Stellenangaben)

Alle Aussagen zu $\operatorname{rk}(L)$ und zur Hilfsgröße $\rho := \max_{\gamma \in \mathbb{F}^{n-1}} \operatorname{rk}\!\left(\sum_i \gamma_i F_i\right)$ in `arXiv:2609.14393v3` lassen sich wie folgt verorten:

* **Einzige direkte untere Schranke für $\operatorname{rk}(L)$ ($\operatorname{rk}(L) \ge n - 1$):** Das Paper beweist in Abschnitt 3 (S. 3, Lemma 8) mithilfe der starken Normalisierung (Lemma 6), dass für jeden nichttrivialen Unterraum $S \subseteq \mathbb{F}^{l \times m}$ gilt: $\dim(f_0(S) + \dots + f_{k-1}(S)) \ge \dim(S) + (k - 1)$. In Abschnitt 4.2 (S. 6, erster Satz, sowie S. 7, unmittelbar vor Abschnitt 4.2.1) wird daraus direkt $\operatorname{rk}(L) \ge n - 1$ abgelesen. Diese untere Schranke ist unabhängig von $m$.
* **Rolle von Lemma 13 (S. 6–7):** Lemma 13 liefert keine untere Schranke für $\operatorname{rk}(L)$, sondern verschärft die *skew-augmentation*-Schranke für $\operatorname{rk}(H)$ zu $\operatorname{rk}(H) \ge \frac{n-1}{2}\rho + \frac{n-3}{2}\operatorname{rk}(L)$.
* **Rolle von Lemma 14 (S. 7):** Lemma 14 beweist für $m \ge n$ die untere Schranke $\rho \ge n - 1$ (über eine Linearkombination $M$ der Diagonalmatrizen $D(e_{0,0}), \dots, D(e_{n-1,0})$, die auf $n-1$ Indizes verschwindet, auf denen $J$ ganz $\mathbb{F}^I$ überdeckt). Für die Herleitung von Theorem 2 bei $n \ge 5, m \ge n$ (S. 7) setzt das Paper in $r \ge (n+2)m + \frac{1}{n-1}\bigl(\frac{n-1}{2}\rho + \frac{n-5}{2}\operatorname{rk}(L)\bigr)$ schlicht $\rho \ge n - 1$ (Lemma 14) und $\operatorname{rk}(L) \ge n - 1$ (Lemma 8) ein und erhält $r \ge (n+2)m + (n - 3)$.
* **Obere Schranken und der Spezialfall $n = 4$ (Abschnitt 4.1, S. 5–6; Abschnitt 4.2.1, S. 7):** An oberen Schranken nutzt das Paper die triviale Ungleichung $\operatorname{rk}(L) \le \dim(\ker(W)/J) = r - (n+1)m$ (S. 5, 6, 7) sowie in Lemma 15 (S. 7) die Ungleichung $\operatorname{rk}(L) \le (n-1)\rho$ mit dem Zusatz, dass Gleichheit für $n \ge 3$ (über algebraisch abgeschlossenem Körper via Lemma 9) $\operatorname{rk}(L) = (n-1)m$ erzwingt. Für $n = 4$ führt die Annahme $r = 6m$ über Gleichung (2), Lemma 11 und Lemma 13 auf $\operatorname{rk}(L) = 3\rho$, per Lemma 15 auf $\operatorname{rk}(L) = 3m$ und damit zum Widerspruch zu $\operatorname{rk}(L) \le r - 5m = m$.
* **Keine Bemerkung zum Wachstum in $m$ und kein Beispiel für $\operatorname{rk}(L) = O(1)$:** Das Paper enthält an keiner Stelle (S. 1–8) eine Bemerkung, Vermutung oder Analyse dazu, ob $\operatorname{rk}(L)$ bei festem $n$ mit $m$ wachsen muss oder beschränkt bleiben kann; es gibt weder ein Beispiel noch einen Diskussions- oder Ausblicksabschnitt.



---

## 2. Was sich daraus folgern lässt

* **Kein $m$-Wachstum aus Lemma 14:** Da jede Linearkombination $\sum_{i=1}^{n-1} \gamma_i F_i$ ihr Bild in $\operatorname{im}(L)$ hat, gilt trivial $\operatorname{rk}(L) \ge \rho$. Lemma 14 ($\rho \ge n - 1$ für $m \ge n$) erzwingt daher ebenfalls nur $\operatorname{rk}(L) \ge n - 1$ – also keine stärkere und insbesondere keine mit $m$ wachsende untere Schranke für $\operatorname{rk}(L)$. Der Gewinn von Lemma 13 + 14 gegenüber Lemma 8 + 11 liegt ausschließlich in der besseren Konstante bei festem $n$ (nämlich $n - 3$ statt $\frac{n-4}{2}$).
* **Steigungseffekt für $n \ge 5$:** Da in der Ungleichung aus Teil 2 der Koeffizient $\frac{n-4}{2(n-1)}$ für $n \ge 5$ echt positiv ist (ebenso der Koeffizient $\frac{1}{2}$ vor $\rho$ in Lemma 13 und $\frac{n-5}{2(n-1)}$ vor $\operatorname{rk}(L)$ für $n \ge 6$), würde jeder Nachweis von $\operatorname{rk}(L) = \Omega_n(m)$ (oder $\rho = \Omega_n(m)$) sofort die führende Steigung in $m$ strikt über $n + 2$ anheben. Jede von $m$ unabhängige Schranke $\operatorname{rk}(L) = O_n(1)$ liefert in dieser Ungleichung hingegen grundsätzlich nur einen additiven Gewinn über $(n+2)m$.
* **Obstruktion für die reine Normalisierungs-Ebene (Krylov-Modell):** Betrachtet man nur die Eigenschaften der Diagonalmatrizen $P_i := D(e_{i,0})D(e_{0,0})^{-1}$ auf dem $m$-dimensionalen Unterraum $J = f_0(U) \subseteq \mathbb{F}^r$ (also den Rahmen von Lemma 6, 8, 9, 14 und 15), so ist $\operatorname{rk}(L) = \dim(J + P_1 J + \dots + P_{n-1} J) - m$. Wählt man über einem unendlichen Körper $r \ge m + n - 1$, eine Diagonalmatrix $P_1 = \operatorname{diag}(\lambda_1, \dots, \lambda_r)$ derart, dass für jedes $1 \le i \le n - 1$ die Potenzen $\lambda_1^i, \dots, \lambda_r^i$ paarweise verschieden sind, setzt $P_i := P_1^i$, $v := (1, \dots, 1)^\top$ und $J := \operatorname{span}\{v, P_1 v, \dots, P_1^{m-1} v\}$, so gilt:
1. $\dim(J) = m$, und jeder Vektor $0 \ne w = q(P_1)v \in J$ ($\deg q \le m - 1$) hat mindestens $r - (m - 1) \ge n$ von Null verschiedene Einträge.
2. Wegen der Vandermonde-Struktur sind $\{w, P_1 w, \dots, P_{n-1} w\}$ für jedes $w \in J \setminus \{0\}$ linear unabhängig (starke Normalisierung auf $U$, Lemma 6), und da jeder Eigenvektor von $P_i$ Trägergröße $1 < n$ hat, enthält $J$ keinen nichttrivialen $P_i$-invarianten Unterraum (Lemma 9 gilt auf $U$).
3. Dennoch gilt $J + P_1 J + \dots + P_{n-1} J = \operatorname{span}\{v, P_1 v, \dots, P_1^{m+n-2} v\}$ und damit **$\operatorname{rk}(L) = \rho = n - 1 = O_n(1)$** für beliebig großes $m$.


*Folgerung:* Allein aus starker Normalisierung (Lemma 6), Lemma 8, Lemma 9 und den darauf aufbauenden Rangargumenten für $(J, P_1, \dots, P_{n-1})$ lässt sich **keine** mit $m$ wachsende untere Schranke für $\operatorname{rk}(L)$ beweisen. Ein Beweis für $\operatorname{rk}(L) = \omega_n(1)$ müsste zwingend zusätzliche Struktur der Matrixmultiplikationszerlegung ausnutzen (etwa die Rolle von $W$, die Abbildung $g$ bzw. $D(e_{i,1})$ oder die Kopplung zwischen oberer und unterer Zeile von $B$).
* **Kontrast zu Block-/Direktsummen-Zerlegungen:** Das obige Krylov-Modell ist nur ein abstraktes Unterraum-Modell, keine echte Zerlegung von $\langle n, 2, m \rangle$. Bildet man hingegen eine echte Zerlegung von $\langle n, 2, k m_0 \rangle$ als direkte Summe aus $k$ unabhängigen Blöcken einer stark normalisierten Zerlegung von $\langle n, 2, m_0 \rangle$ (mit derselben $A$-Basisnormalisierung), so zerfallen $U$, $J$ und $\operatorname{im}(L)$ blockweise in $k$ Summanden, und man erhält $\operatorname{rk}(L) = k \cdot \operatorname{rk}(L_0) \ge \frac{n-1}{m_0} m = \Theta_n(m)$. Eine echte kurze Zerlegung mit $\operatorname{rk}(L) = O_n(1)$ könnte also nicht blockweise zerfallen, sondern müsste alle $m$ Spalten von $B$ global koppeln.

---

## 3. Was offen ist und Literaturbefund

* **Offene Kernfrage:** Es ist offen, ob für eine tatsächliche (insbesondere optimale oder nahe-optimale) bilineare Zerlegung von $\langle n, 2, m \rangle$ (nach starker Normalisierung) $\operatorname{rk}(L)$ mit $m$ wachsen muss – etwa $\operatorname{rk}(L) = \Omega_n(m)$ – oder ob es Familien echter Zerlegungen mit $\operatorname{rk}(L) = O_n(1)$ gibt.
* **Befund zu späteren Arbeiten (Stand Dezember 2026):** In der öffentlichen Literatur zu `arXiv:2609.14393` findet sich kein Beispiel und kein Argument, das $\operatorname{rk}(L) = O(1)$ bei echten kurzen Zerlegungen von $\langle n, 2, m \rangle$ belegt oder konstruiert. Die Arbeit von Tsyganov, Parkina, Samsonov und Rakhuba (`arXiv:2609.22054`, eingereicht am 18. September 2026 und in Version 3 von Yang bereits als [7] zitiert) behandelt ausschließlich $n = 3$ und schließt dort die Gleichheit $r = \frac{24m}{5}$ aus; auch die seither veröffentlichten Lean-Formalisierungen und Verschärfungen betreffen die Fälle $n = 3$ und $n = 4$ und liefern kein Beispiel mit $\operatorname{rk}(L) = O(1)$ für $n \ge 5$.



---

Jason Yangs Paper beweist für $\operatorname{rk}(L)$ ausschließlich die von $m$ unabhängige Schranke $\operatorname{rk}(L) \ge n - 1$ aus Lemma 8 (sowie $\rho \ge n - 1$ aus Lemma 14 für $m \ge n$) und äußert sich überhaupt nicht dazu, ob $\operatorname{rk}(L)$ mit $m$ wachsen muss oder beschränkt bleiben kann. Auf der rein abstrakten Ebene der starken Normalisierung (Diagonalmatrizen $P_i$ auf dem Unterraum $J$) zeigt ein einfaches Krylov-Modell, dass $\operatorname{rk}(L) = \rho = n - 1 = O_n(1)$ mit allen Voraussetzungen der Lemmata 6, 8, 9, 14 und 15 verträglich ist, sodass jedes Wachstum in $m$ echte bilineare Struktur jenseits von $(J, P_i)$ erfordern würde. Ob es tatsächlich kurze bilineare Zerlegungen von $\langle n, 2, m \rangle$ mit $\operatorname{rk}(L) = O_n(1)$ gibt oder ob sich stattdessen $\operatorname{rk}(L) = \Omega_n(m)$ erzwingen lässt (was für $n \ge 5$ unmittelbar die Steigung in $m$ über $n + 2$ anheben würde), ist nach gegenwärtigem Stand offen und weder im Paper noch in späteren Arbeiten geklärt.