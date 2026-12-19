Außerhalb der Stufen, kein Status.

# Gegenlesung der Schnittgeraden-Konstruktion

Autor: Antigravity (Gemini 4 Helium)

**Grundlage (`übernommen (Quelle)`).** Repo `Justus42/matmul-rank-n2m`, Stand `main` (`e2ea244`, nach Merge von #1652). Ausschließlich gelesene Dateien:

- `erkundung/moonshots/astra-konstruktion/chatgpt-zweiter-term-schnittgeraden.md` (§1 und §2 sowie der Python-Anhang zur Einordnung),
- `erkundung/moonshots/astra-konstruktion/schnittgeraden-ergaenzung-k-gleich-q.md` ($t$-Fassung mit $t = 0$).

**Untersuchte Behauptung.** Für $n, p \ge 2$, $h = np - 1$, $m = \binom{k}{h}$ und $k \ge h$ paarweise verschiedene Parameter gilt über jedem Körper $K$:
$$R_K(\langle n, p, m \rangle) \le (n+p)m + \binom{k}{h-1}.$$
In der $t$-Fassung sind alle $q$ Elemente von $\mathbb{F}_q$ (einschließlich $t = 0$) zulässig, also gilt über $\mathbb{F}_q$ für $q \ge h$ die Steigungsschranke $L_{\mathbb{F}_q}(n, p) \le n + p + h/(q - h + 1)$.

## Kurztabelle

| Prüfpunkt | Urteil | Belegart | Anmerkung |
|---|---|---|---|
| 1. Identität (1) und Dualbasen ($z$- und $t$-Fassung, $t = 0$, Char. 2) | trägt | hergeleitet / gerechnet | In der $t$-Fassung sind $0^0 = 1$, die homogenisierte Paarung $f \mapsto \sum_{\ell=0}^h f_\ell t^{h-\ell}$ und $\delta_{IJ} = t_j - t_i$ implizit vorausgesetzt (im Prüfer der Ergänzung benannt). |
| 2. Blockidentität $AB = (PD_A - D_A Q)b + \sum_S \text{Geradenprodukte}$ | trägt | hergeleitet / gerechnet | Vorzeichen, eindeutige Aufhebung außerhalb der Diagonale, Rang-1-Eigenschaft jedes Geradenprodukts und $A$-Unabhängigkeit von $P, Q$ sind exakt; Vorzeichen auch in ungerader Charakteristik ($\mathbb{F}_5, \mathbb{F}_7$) nachgerechnet. |
| 3. Produktzählung $pm + nm + \binom{k}{h-1}$ | trägt | hergeleitet / gerechnet | $PD_A b$ liefert $pm$ bilineare Produkte (lineare Nachverarbeitung $P$), $D_A Qb$ liefert $nm$ bilineare Produkte (lineare Vorverarbeitung $Q$), jede Gerade genau eines. |
| 4. Endlicher Körper: Wiederholungsschluss mit $k = q$ | trägt | hergeleitet / gerechnet | $\binom{q}{h-1}/\binom{q}{h} = h/(q-h+1)$ für $q \ge h$; direkte Blocksumme über $s$ Blöcke plus Restbehandlung liefert die Steigungsschranke für jede Breite $M \to \infty$. |
| §2-Arithmetik und Tabellenwerte der Ergänzung | — | gerechnet | Binomialidentität $N_{d+1}-N_d = \binom{k}{h-1}$, $(4,2,26)$, $(4,4,18)$, $(4,4,19)$ sowie die Tabelle $(n,p,q)$ stimmen überein. |
| Astra-Quelltext, Chao–Yu Satz 1.2, §3/§5, Literaturabgrenzung | — | offen | Nicht gelesen bzw. außerhalb des Auftrags. |

---

## Prüfpunkt 1: Identität (1) und Dualbasen

**Urteil: trägt** (`hergeleitet` / `gerechnet`).

Identifiziere $K^{n \times p}$ zeilenweise über $\ell = pr + c$ ($0 \le r < n$, $0 \le c < p$) bijektiv mit $K[Z]_{\le h}$, wobei $h = np - 1$ und $\dim_K K^{n \times p} = h + 1$. Die Paarung ist $\langle f, g \rangle = \sum_{\ell=0}^h f_\ell g_\ell$ ohne Transposition. Es ist $J_0$ die Elementarmatrix an $(0,0)$ ($\ell = 0$), sodass $\langle f, J_0 \rangle = f_0 = f(0)$.

### $z$-Fassung ($z_1, \dots, z_k \in K^\times$ paarweise verschieden, $k \ge h$)

Für $|I| = h$ und $|S| = h - 1$ sind
$$a_I(Z) = \prod_{i \in I} (1 - Z/z_i), \qquad d_S(Z) = Z \prod_{s \in S} (1 - Z/z_s)$$
Polynome in $K[Z]_{\le h}$ mit $a_I(0) = 1$ und $d_S(0) = 0$. Die Matrix $(B_i)_{r,c} = z_i^{pr+c} = u_i[r] v_i[c]$ mit $u_i[r] = z_i^{pr}$, $v_i[c] = z_i^c$ hat Rang $1$ und erfüllt $\langle f, B_i \rangle = \sum_{\ell=0}^h f_\ell z_i^\ell = f(z_i)$.

Fixiere $I$ mit $|I| = h$ und bilde die beiden $(h+1)$-Tupel
$$\mathcal{L}_I = \bigl(a_I,\ (d_{I \setminus \{i\}})_{i \in I}\bigr), \qquad \mathcal{R}_I = \Bigl(J_0,\ \Bigl(\frac{B_j}{d_{I \setminus \{j\}}(z_j)}\Bigr)_{j \in I}\Bigr).$$

1. **Nichtverschwindende Nenner:** Für $j \in I$ ist $d_{I \setminus \{j\}}(z_j) = z_j \prod_{s \in I \setminus \{j\}} (1 - z_j / z_s) \ne 0$, weil alle $z_i$ von null und paarweise voneinander verschieden sind. Es wird keine Division durch eine ganze Zahl benötigt; dies gilt auch in Charakteristik $2$.
2. **Paarungsmatrix:**
   - $\langle a_I, J_0 \rangle = a_I(0) = 1$,
   - $\langle d_{I \setminus \{i\}}, J_0 \rangle = d_{I \setminus \{i\}}(0) = 0$ für alle $i \in I$,
   - $\langle a_I, B_j \rangle = a_I(z_j) = 0$ für alle $j \in I$,
   - $\langle d_{I \setminus \{i\}}, B_j \rangle = d_{I \setminus \{i\}}(z_j)$: für $i \ne j$ liegt $j$ in $I \setminus \{i\}$, also ist der Wert $0$; für $i = j$ kürzt sich der Nenner genau zu $1$.

Die Paarungsmatrix ist folglich die $(h+1) \times (h+1)$-Einheitsmatrix $I_{h+1}$ über jedem Körper $K$. Da beide Tupel Länge $h + 1 = \dim_K K^{n \times p}$ haben, sind $\mathcal{L}_I$ und $\mathcal{R}_I$ ein Paar dualer Basen. Die Basisentwicklung eines beliebigen $A \in K^{n \times p}$ in $\mathcal{R}_I$ liefert exakt Identität (1):
$$A = \langle A, a_I \rangle J_0 + \sum_{i \in I} \langle A, d_{I \setminus \{i\}} \rangle \frac{B_i}{d_{I \setminus \{i\}}(z_i)}.$$

### $t$-Fassung ($t_1, \dots, t_k \in K$ paarweise verschieden, $t = 0$ erlaubt, $k \ge h$)

Hier sind
$$a_I(Z) = \prod_{i \in I} (1 - t_i Z), \qquad d_S(Z) = Z \prod_{s \in S} (1 - t_s Z).$$
Auch wenn $0 \in I$ oder $0 \in S$ liegt (der entsprechende Faktor $(1 - 0 \cdot Z) = 1$ senkt den Grad um $1$), bleiben $a_I, d_S \in K[Z]_{\le h}$, $a_I(0) = 1$ und $d_S(0) = 0$ erhalten.

Mit der Konvention $0^0 = 1$ definiert man
$$u_t[r] = t^{p(n-1-r)}, \qquad v_t[c] = t^{p-1-c}, \qquad (B_t)_{r,c} = u_t[r] v_t[c] = t^{p(n-1-r)+p-1-c} = t^{h - \ell}.$$
Bei $t = 0$ ist $t^{h-\ell} = 1$ genau für $\ell = h$, also $(r,c) = (n-1, p-1)$, und $0$ sonst. Damit hat $B_t$ für alle $t \in K$ (auch $t = 0$) Rang $1$.

Für ein $f(Z) = \sum_{\ell=0}^h f_\ell Z^\ell \in K[Z]_{\le h}$ ist $\langle f, B_t \rangle = \sum_{\ell=0}^h f_\ell t^{h-\ell} = F(t, 1)$ die Auswertung der Homogenisierung $F(X, Z) = X^h f(Z/X)$ vom Grad $h$ bei $(X, Z) = (t, 1)$. Für $a_I$ und $d_S$ ergibt sich:
$$A_I(X, Z) = \prod_{i \in I} (X - t_i Z), \qquad D_S(X, Z) = Z \prod_{s \in S} (X - t_s Z),$$
also für jedes $t \in K$ (einschließlich $t = 0$):
$$\langle a_I, B_t \rangle = \prod_{i \in I} (t - t_i), \qquad \langle d_S, B_t \rangle = \prod_{s \in S} (t - t_s).$$
Kontrolle des Sonderfalls $t = 0$:
- Liegt $0 \in I$, so hat $a_I$ Grad $h - 1$, also ist $\langle a_I, B_0 \rangle = (a_I)_h = 0 = \prod_{i \in I} (0 - t_i)$.
- Liegt $0 \in S$, so hat $d_S$ Grad $h - 1$, also ist $\langle d_S, B_0 \rangle = (d_S)_h = 0 = \prod_{s \in S} (0 - t_s)$.
- Liegt $0 \notin S$, so ist der Leitkoeffizient von $d_S$ gleich $\prod_{s \in S} (-t_s) = \langle d_S, B_0 \rangle \ne 0$, da alle $t_s \ne 0$.
- Liegt $0 \in S$ und $t_j \ne 0$ ($j \notin S$), so ist $\langle d_S, B_{t_j} \rangle = t_j \prod_{s \in S \setminus \{0\}} (t_j - t_s) \ne 0$.

Für jedes $I$ mit $|I| = h$ und $j \in I$ ist der Nenner $\langle d_{I \setminus \{j\}}, B_{t_j} \rangle = \prod_{s \in I \setminus \{j\}} (t_j - t_s)$ daher in jedem Körper $K$ (auch in Charakteristik $2$ und mit $0 \in I$) von null verschieden. Die Paarungsmatrix zwischen
$$\mathcal{L}_I = \bigl(a_I,\ (d_{I \setminus \{i\}})_{i \in I}\bigr) \qquad \text{und} \qquad \mathcal{R}_I = \Bigl(J_0,\ \Bigl(\frac{B_{t_j}}{\prod_{s \in I \setminus \{j\}} (t_j - t_s)}\Bigr)_{j \in I}\Bigr)$$
ist erneut $I_{h+1}$. Zudem stimmen $z$- und $t$-Fassung für $t_i = z_i^{-1} \ne 0$ überein, weil sich der Faktor $t_i^{-h}$ in $B_i = t_i^{-h} B_{t_i}$ und $d_S(z_i) = t_i^{-h} \prod_{s \in S} (t_i - t_s)$ wegkürzt.

*Kleinere Implizitheit in der Ergänzung:* In `schnittgeraden-ergaenzung-k-gleich-q.md` wird die Konvention $0^0 = 1$ nicht ausdrücklich notiert (ist aber durch „bei $t = 0$ also genau den letzten Matrixeintrag“ festgelegt), und im Satz zur $t$-Fassung wird $d_S(z_j)$ durch $\langle d_S, B_{t_j} \rangle = \prod_{s \in S}(t_j - t_s)$ ersetzt (im Abschnitt „Nachrechnung“ über die umgekehrte Auswertung beschrieben). Das erfordert keine mathematische Reparatur.

---

## Prüfpunkt 2: Blockidentität $AB = (PD_A - D_A Q)b + \text{Summe der Geradenprodukte}$

**Urteil: trägt** (`hergeleitet` / `gerechnet`).

Fasse $B \in K^{p \times m}$ als Blockspaltenvektor $b = (b_I)_I \in (K^p)^m$ und $AB \in K^{n \times m}$ als $(A b_I)_I \in (K^n)^m$ auf. Die Soll-Blockmatrix hat $(I, J)$-Block $A$ für $I = J$ und $0$ für $I \ne J$.

### Geradenprodukte

Für jede $(h-1)$-Teilmenge $S$ sei
$$\pi_S(A, b) := \langle A, d_S \rangle \left(\sum_{j \notin S} \frac{v_j^\top b_{S \cup \{j\}}}{\mu_{S, j}}\right),$$
mit $\mu_{S, j} = d_S(z_j)$ in der $z$-Fassung bzw. $\mu_{S, j} = \langle d_S, B_{t_j} \rangle = \prod_{s \in S}(t_j - t_s)$ (und $v_{t_j}$) in der $t$-Fassung.

- Der linke Faktor $\langle A, d_S \rangle \in K$ ist eine feste Linearform in $A$, unabhängig von $B$.
- Der rechte Faktor $\sum_{j \notin S} \mu_{S,j}^{-1} v_j^\top b_{S \cup \{j\}} \in K$ ist eine feste Linearform in $B$, unabhängig von $A$.
- Damit ist $\pi_S(A, b)$ genau **ein** skalares bilineares Produkt.

Ausgegeben wird $u_i \cdot \pi_S(A, b) \in K^n$ in Spalte $I = S \cup \{i\}$ für jedes $i \notin S$. Der Beitrag von $\pi_S$ zum $(I, J)$-Block ($I = S \cup \{i\}$, $J = S \cup \{j\}$) ist
$$\langle A, d_S \rangle \frac{u_i v_j^\top}{\mu_{S, j}} = \langle A, d_S \rangle C_{IJ}, \qquad C_{IJ} := \frac{u_i v_j^\top}{\mu_{S, j}} \in K^{n \times p}.$$

- **Diagonale ($I = J$):** Ein Punkt $I$ liegt auf genau den $h$ Geraden $S = I \setminus \{i\}$ ($i \in I$), jeweils mit $j = i$. Da $u_i v_i^\top = B_i$ (bzw. $B_{t_i}$, auch für $t_i = 0$), liefert die Summe aller Geradenprodukte auf Block $(I, I)$ genau $\sum_{i \in I} \langle A, d_{I \setminus \{i\}} \rangle B_i / \mu_{I \setminus \{i\}, i}$.
- **Außerhalb der Diagonale ($I \ne J$):** Da $|I| = |J| = h$, gibt es eine gemeinsame $(h-1)$-Teilmenge $S \subset I \cap J$ genau dann, wenn $|I \cap J| = h - 1$. In diesem Fall sind $S = I \cap J$, $i \in I \setminus J$ und $j \in J \setminus I$ **eindeutig** bestimmt. Andernfalls ist der Beitrag $0$.

### Differenzenoperator $PD_A - D_A Q$ und Vorzeichen

Setze $\lambda_I(A) = \langle A, a_I \rangle$. Der Operator $D_A$ skaliert Block $J$ im Eingaberaum $(K^p)^m$ mit $\lambda_J(A)$ bzw. Block $I$ im Ausgaberaum $(K^n)^m$ mit $\lambda_I(A)$. Damit ist der $(I, J)$-Block von $PD_A - D_A Q$:
$$(PD_A - D_A Q)_{IJ} = \lambda_J(A) P_{IJ} - \lambda_I(A) Q_{IJ}.$$

Die Definition lautet:
- $P_{II} = J_0$, $Q_{II} = 0$,
- für $I \ne J$ mit $|I \cap J| = h - 1$: $P_{IJ} = Q_{IJ} = C_{IJ} / \delta_{IJ}$,
- sonst: $P_{IJ} = Q_{IJ} = 0$,

wobei für $I = S \cup \{i\}$ und $J = S \cup \{j\}$ ($i \ne j$):
- **$z$-Fassung:** $a_I(Z) - a_J(Z) = \bigl((1 - Z/z_i) - (1 - Z/z_j)\bigr) \prod_{s \in S}(1 - Z/z_s) = (z_j^{-1} - z_i^{-1}) d_S(Z)$, also $\delta_{IJ} = z_j^{-1} - z_i^{-1} \ne 0$.
- **$t$-Fassung:** $a_I(Z) - a_J(Z) = \bigl((1 - t_i Z) - (1 - t_j Z)\bigr) \prod_{s \in S}(1 - t_s Z) = (t_j - t_i) d_S(Z)$, also $\delta_{IJ} = t_j - t_i \ne 0$ (auch wenn $t_i = 0$ oder $t_j = 0$).

In beiden Fassungen gilt $\lambda_I(A) - \lambda_J(A) = \delta_{IJ} \langle A, d_S \rangle$ (und $\delta_{IJ}$ stimmt mit dem $Z^1$-Koeffizienten von $a_I - a_J$ überein).

- **Unabhängigkeit von $A$:** $J_0$, $C_{IJ}$ und $\delta_{IJ}$ hängen ausschließlich von $(I, J)$ und den festen Körperparametern ab. Also sind $P$ und $Q$ vollständig unabhängig von $A$ und $B$.
- **Orientierung $(I, J)$ vs. $(J, I)$:** $C_{IJ}$ ist nicht symmetrisch und $\delta_{JI} = -\delta_{IJ}$; das ist ohne Belang, da jedes geordnete Paar $(I, J)$ sein eigenes $C_{IJ} / \delta_{IJ}$ verwendet.
- **Aufhebung außerhalb der Diagonale:** Für $I \ne J$ mit $|I \cap J| = h - 1$ liefert
  $$(PD_A - D_A Q)_{IJ} + \langle A, d_S \rangle C_{IJ} = \bigl(\lambda_J(A) - \lambda_I(A)\bigr) \frac{C_{IJ}}{\delta_{IJ}} + \langle A, d_S \rangle C_{IJ} = -\delta_{IJ} \langle A, d_S \rangle \frac{C_{IJ}}{\delta_{IJ}} + \langle A, d_S \rangle C_{IJ} = 0.$$
  In Charakteristik $2$ gilt $-1 = 1$ und die Aufhebung bleibt ebenso exakt. Für $|I \cap J| < h - 1$ sind beide Summanden $0$.
- **Diagonale:** $(PD_A - D_A Q)_{II} + \sum_{i \in I} \langle A, d_{I \setminus \{i\}} \rangle B_i / \mu_{I \setminus \{i\}, i} = \lambda_I(A) J_0 + \sum_{i \in I} \langle A, d_{I \setminus \{i\}} \rangle B_i / \mu_{I \setminus \{i\}, i} = A$ nach Identität (1).

Das Vorzeichen von $PD_A - D_A Q$ ist somit exakt. (Zusätzlich zu den Charakteristik-$2$-Läufen wurde das Vorzeichen im Anhang auch über $\mathbb{F}_5$ und $\mathbb{F}_7$ nachgerechnet, wo $-1 \ne 1$ ist.)

---

## Prüfpunkt 3: Produktzählung $pm + nm + \binom{k}{h-1}$

**Urteil: trägt** (`hergeleitet` / `gerechnet`).

Die Blockidentität lässt sich unmittelbar als explizite bilineare Tensorzerlegung $\sum_{\nu=1}^R \alpha_\nu(A) \beta_\nu(B) \gamma_\nu$ von $\langle n, p, m \rangle$ über $K$ mit $R = pm + nm + \binom{k}{h-1}$ anschreiben:

1. **Term $PD_A b$ ($pm$ Produkte):** Bilde für jedes Paar $(I, c)$ mit $|I| = h$ und $0 \le c < p$ das eine bilineare Produkt $\alpha_{I, c}(A) \beta_{I, c}(B) = \lambda_I(A) \cdot b_{I, c}$. Der feste, von $A$ und $B$ unabhängige Operator $P : (K^p)^m \to (K^n)^m$ wirkt erst danach als lineare Kombination der Ergebnisse ($\gamma_{I,c}$ hat in Spalte $J$ und Zeile $r$ den Eintrag $(P_{JI})_{r, c}$). Das kostet keine weiteren bilinearen Produkte.
2. **Term $-D_A Qb$ ($nm$ Produkte):** Berechne vorab die festen Linearformen $y_{I, r}(B) = (Qb)_{I, r} = \sum_{J, c} (Q_{IJ})_{r, c} b_{J, c}$, unabhängig von $A$ (keine bilinearen Produkte). Bilde danach für jedes Paar $(I, r)$ mit $|I| = h$ und $0 \le r < n$ das eine bilineare Produkt $\lambda_I(A) \cdot y_{I, r}(B)$ und addiere es mit Ausgabefaktor $-1$ ($\gamma_{I, r} = -E_{r, I}$) in Eintrag $(r, I)$ von $AB$.
3. **Geradenprodukte ($\binom{k}{h-1}$ Produkte):** Es gibt genau $\binom{k}{h-1}$ Teilmengen $S$ der Größe $h - 1$ aus $k$ Parametern; jede liefert nach Prüfpunkt 2 genau ein bilineares Produkt $\pi_S(A, b)$ mit festem Ausgabetensor $\gamma_S$ (Spalte $S \cup \{i\}$ ist $u_i$ für $i \notin S$, sonst $0$).

Mehrfachverwendung derselben Linearform $\lambda_I(A)$ in $p + n$ Termen ist im bilinearen Rangmodell zulässig. Die Summe ist $pm + nm + \binom{k}{h-1} = (n+p)m + \binom{k}{h-1}$. Über Additionen, Koeffizientengröße oder Laufzeit sagt die Zählung nichts aus (wie in der Quelle selbst festgehalten).

---

## Prüfpunkt 4: Endlicher Körper (Wiederholungsschluss mit $k = q$)

**Urteil: trägt** (`hergeleitet` / `gerechnet`).

Über $K = \mathbb{F}_q$ mit $q \ge h = np - 1$ liefert die $t$-Fassung mit allen $q$ Körperelementen ($k = q$) für die Blockbreite $m = \binom{q}{h} \ge 1$:
$$R_{\mathbb{F}_q}(\langle n, p, m \rangle) \le (n+p)m + \binom{q}{h-1}.$$
Das Verhältnis der Binomialkoeffizienten ist (mit $q - h + 1 \ge 1$)
$$\frac{\binom{q}{h-1}}{\binom{q}{h}} = \frac{h!}{(h-1)!} \cdot \frac{(q-h)!}{(q-h+1)!} = \frac{h}{q - h + 1}.$$
Für jede Breite $M \ge 1$ schreibe $M = sm + r_0$ mit $s = \lfloor M/m \rfloor$ und $0 \le r_0 < m$. Blocksumme über $s$ unabhängige $\langle n, p, m \rangle$-Blöcke sowie triviale Behandlung der restlichen $r_0$ Spalten (höchstens $np r_0 \le np m$ Produkte) ergibt
$$R_{\mathbb{F}_q}(\langle n, p, M \rangle) \le s\Bigl((n+p)m + \binom{q}{h-1}\Bigr) + np m \le M\Bigl(n + p + \frac{h}{q - h + 1}\Bigr) + np m.$$
Division durch $M$ und $M \to \infty$ gibt
$$\limsup_{M \to \infty} \frac{R_{\mathbb{F}_q}(\langle n, p, M \rangle)}{M} \le n + p + \frac{h}{q - h + 1},$$
also insbesondere $L_{\mathbb{F}_q}(n, p) \le n + p + h/(q - h + 1)$ für alle $q \ge h$.

(Im Grenzfall $q = h$ gilt $m = 1$ und die Schranke $n + p + h = n + p + np - 1$ ist gültig, wenn auch schwächer als das triviale $np$. Entsprechend ergibt die $z$-Fassung mit $k = q - 1$ für $q > h$ die Schranke $n + p + h/(q - h)$.)

---

## Kurze Gegenrechnung zu §2 und der Ergänzungstabelle (`gerechnet`)

- $N_d = \binom{d+h}{h} = \binom{k}{h}$ (für $d = k - h$), $N_{d+1} - N_d = \binom{k+1}{h} - \binom{k}{h} = \binom{k}{h-1}$, Zuschlag pro Spalte $h/(k-h+1)$.
- $(4, 2, 26)$: $m = 657800$, $r = 4177030$, Rate $6 + 7/20 = 6{,}35 < 108/17 \approx 6{,}3529$ (bei $k = 25$: $m = 480700$, Rate $6 + 7/19 \approx 6{,}3684$).
- $(4, 4, 18)$: $m = 816$, $r = 9588 < 9792 = 12m$.
- $(4, 4, 19)$: $m = 3876$, $r = 42636 = 11m$.
- Tabelle in `schnittgeraden-ergaenzung-k-gleich-q.md`: alle sechs Einträge $(n,p,q) \in \{(2,2,3),(2,2,5),(2,2,7),(3,2,5),(3,2,7),(4,2,11)\}$ stimmen in $m$, Produktzahl und $h/(q-h+1)$ überein.
- Restabschätzung über unendlichen Körpern in §2: für $\binom{k}{h} = M \le m < \binom{k+1}{h}$ gilt $m - M < \binom{k}{h-1} = O_{n,p}(m^{1-1/h})$, und der Restterm skaliert als $O_{n,p}((m-M)^{1-1/h}) = O_{n,p}(m^{(1-1/h)^2})$ (mit $1 - 2/h < (1-1/h)^2$).

Nicht nachgerechnet bzw. nicht gelesen (`offen`): Astras Originaldatei, Chao–Yu Satz 1.2, §§3 und 5 von `chatgpt-zweiter-term-schnittgeraden.md`, Literatur- und Prioritätsfragen.

---

## Nachrechnung in Charakteristik 2 (und Vorzeichentest über $\mathbb{F}_5, \mathbb{F}_7$) (`gerechnet`)

Der Python-Prüfer im Anhang konstruiert $\mathbb{F}_4 = \mathbb{F}_2[x]/(x^2+x+1)$ und $\mathbb{F}_8 = \mathbb{F}_2[x]/(x^3+x+1)$ (inklusive Körperaxiom-Assertions) sowie zur Vorzeichenkontrolle $\mathbb{F}_5$ und $\mathbb{F}_7$. Geprüft werden für jede Instanz sowohl in der $z$-Fassung ($k = q - 1$) als auch in der $t$-Fassung ($k = q$, inklusive $t = 0$):

1. Die komplette $(h+1) \times (h+1)$-Dualitätsmatrix und Identität (1) für jeden Punkt $I$ und jeden Basisvektor $A = E_\ell$.
2. Jeder einzelne Koeffizient der Blockidentität $(PD_A - D_A Q)b + \sum_S \text{Geradenprodukte} = Ab$ sowie $\delta_{IJ} = z_j^{-1} - z_i^{-1}$ bzw. $\delta_{IJ} = t_j - t_i$ und in der $t$-Fassung $\langle d_S, B_{t_x} \rangle = \prod_{s \in S}(t_x - t_s)$.
3. Die explizite Auswertung der bilinearen Zerlegung an je $20$ zufälligen Matrixpaaren $(A, B)$ gegen die direkte Multiplikation $AB$.

Ergebnis ohne Verletzung (Tupel: Körper, Fassung, $n$, $p$, $k$, $m$, Geradenzahl, Produkte, Koeffizienten):

| Körper | Fassung | $(n,p)$ | $k$ | $m$ | $\binom{k}{h-1}$ | Produkte | Koeffizienten |
|---|---|---|---:|---:|---:|---:|---:|
| $\mathbb{F}_4$ | $z$ | $(2,2)$ | 3 | 1 | 3 | 7 | 16 |
| $\mathbb{F}_4$ | $t$ | $(2,2)$ | 4 | 4 | 6 | 22 | 256 |
| $\mathbb{F}_8$ | $z$ | $(2,2)$ | 7 | 35 | 21 | 161 | 19600 |
| $\mathbb{F}_8$ | $t$ | $(2,2)$ | 8 | 56 | 28 | 252 | 50176 |
| $\mathbb{F}_8$ | $z$ | $(3,2)$ | 7 | 21 | 35 | 140 | 15876 |
| $\mathbb{F}_8$ | $t$ | $(3,2)$ | 8 | 56 | 70 | 350 | 112896 |
| $\mathbb{F}_8$ | $t$ | $(4,2)$ | 8 | 8 | 28 | 76 | 4096 |
| $\mathbb{F}_5$ | $z$ | $(2,2)$ | 4 | 4 | 6 | 22 | 256 |
| $\mathbb{F}_5$ | $t$ | $(2,2)$ | 5 | 10 | 10 | 50 | 1600 |
| $\mathbb{F}_7$ | $t$ | $(3,2)$ | 7 | 21 | 35 | 140 | 15876 |

---

## Anhang: Python-Programm zur Nachrechnung

```python
from itertools import combinations
import random


class GF2m:
    """Endlicher Körper GF(2^deg) = GF(2)[x]/(mod_poly)."""

    def __init__(self, deg: int, mod_poly: int):
        self.deg = deg
        self.mod_poly = mod_poly
        self.q = 1 << deg
        self.elems = list(range(self.q))
        self.mul_tbl = [[self._raw_mul(a, b) for b in self.elems] for a in self.elems]
        self.inv_tbl = [0] * self.q
        for a in range(1, self.q):
            for b in range(1, self.q):
                if self.mul_tbl[a][b] == 1:
                    self.inv_tbl[a] = b
                    break
            assert self.inv_tbl[a] != 0
        for a in self.elems:
            assert self.add(a, a) == 0
            for b in self.elems:
                assert self.mul(a, b) == self.mul(b, a)
                if a != 0:
                    assert self.mul(a, self.inv(a)) == 1
                for c in self.elems:
                    assert self.mul(a, self.add(b, c)) == self.add(
                        self.mul(a, b), self.mul(a, c)
                    )

    def _raw_mul(self, a: int, b: int) -> int:
        res = 0
        while b:
            if b & 1:
                res ^= a
            b >>= 1
            a <<= 1
            if a & (1 << self.deg):
                a ^= self.mod_poly
        return res

    def add(self, a: int, b: int) -> int:
        return a ^ b

    def sub(self, a: int, b: int) -> int:
        return a ^ b

    def mul(self, a: int, b: int) -> int:
        return self.mul_tbl[a][b]

    def inv(self, a: int) -> int:
        assert a != 0
        return self.inv_tbl[a]

    def pow(self, a: int, e: int) -> int:
        # Konvention: 0**0 = 1
        res = 1
        base = a
        while e > 0:
            if e & 1:
                res = self.mul(res, base)
            base = self.mul(base, base)
            e >>= 1
        return res


class GFp:
    """Primkörper GF(p)."""

    def __init__(self, p: int):
        self.q = p
        self.elems = list(range(p))

    def add(self, a: int, b: int) -> int:
        return (a + b) % self.q

    def sub(self, a: int, b: int) -> int:
        return (a - b) % self.q

    def mul(self, a: int, b: int) -> int:
        return (a * b) % self.q

    def inv(self, a: int) -> int:
        assert a != 0
        return pow(a, -1, self.q)

    def pow(self, a: int, e: int) -> int:
        return 1 if e == 0 else pow(a, e, self.q)


def poly_prod(F, coeffs: list[int], length: int) -> list[int]:
    """Koeffizienten von prod_{c in coeffs} (1 - c*Z), aufgefüllt auf length."""
    v = [1]
    for c in coeffs:
        w = [0] * (len(v) + 1)
        for i, a in enumerate(v):
            w[i] = F.add(w[i], a)
            w[i + 1] = F.sub(w[i + 1], F.mul(a, c))
        v = w
    assert len(v) <= length
    return v + [0] * (length - len(v))


def dot(F, x: list[int], y: list[int]) -> int:
    s = 0
    for a, b in zip(x, y):
        s = F.add(s, F.mul(a, b))
    return s


def verify_case(F, n: int, p: int, mode: str, trials: int = 20):
    assert mode in ("z", "t")
    h = n * p - 1
    dim = h + 1
    params = F.elems[1:] if mode == "z" else list(F.elems)
    k = len(params)
    assert k >= h

    points = list(combinations(params, h))
    lines = list(combinations(params, h - 1))
    m = len(points)

    a_vec = {}
    for I in points:
        cs = [F.inv(x) for x in I] if mode == "z" else list(I)
        a_vec[I] = poly_prod(F, cs, dim)

    d_vec = {}
    for S in lines:
        cs = [F.inv(x) for x in S] if mode == "z" else list(S)
        d_vec[S] = [0] + poly_prod(F, cs, h)

    u_vec, v_vec, B_vec = {}, {}, {}
    for x in params:
        if mode == "z":
            u = [F.pow(x, p * r) for r in range(n)]
            v = [F.pow(x, c) for c in range(p)]
        else:
            u = [F.pow(x, p * (n - 1 - r)) for r in range(n)]
            v = [F.pow(x, p - 1 - c) for c in range(p)]
        u_vec[x], v_vec[x] = u, v
        B_vec[x] = [F.mul(u[r], v[c]) for r in range(n) for c in range(p)]

    J0 = [1] + [0] * h

    # 1. Dualitätsmatrix = I_{h+1} und Identität (1) für jeden Punkt I
    for I in points:
        L = [a_vec[I]] + [d_vec[tuple(y for y in I if y != x)] for x in I]
        R = [J0]
        for x in I:
            S = tuple(y for y in I if y != x)
            denom = dot(F, d_vec[S], B_vec[x])
            if mode == "t":
                prod_diff = 1
                for s in S:
                    prod_diff = F.mul(prod_diff, F.sub(x, s))
                assert denom == prod_diff
            assert denom != 0
            inv_d = F.inv(denom)
            R.append([F.mul(b, inv_d) for b in B_vec[x]])
        for ri, lv in enumerate(L):
            for cj, rv in enumerate(R):
                assert dot(F, lv, rv) == (1 if ri == cj else 0)
        for ell in range(dim):
            for pos in range(dim):
                rhs = 0
                for lv, rv in zip(L, R):
                    rhs = F.add(rhs, F.mul(lv[ell], rv[pos]))
                assert rhs == (1 if ell == pos else 0)

    # 2. Blockidentität (P D_A - D_A Q) b + Summe der Geradenprodukte = A b
    line_blocks = {}
    for S in lines:
        inc = [x for x in params if x not in S]
        for j in inc:
            J = tuple(sorted(S + (j,)))
            denom = dot(F, d_vec[S], B_vec[j])
            assert denom != 0
            inv_d = F.inv(denom)
            for i in inc:
                I = tuple(sorted(S + (i,)))
                C_IJ = [
                    F.mul(F.mul(u_vec[i][r], v_vec[j][c]), inv_d)
                    for r in range(n)
                    for c in range(p)
                ]
                line_blocks.setdefault((I, J), []).append((d_vec[S], C_IJ))

    P_blocks, Q_blocks = {}, {}
    zero_blk = [0] * dim
    coeff_checks = 0
    for I in points:
        aI = a_vec[I]
        for J in points:
            aJ = a_vec[J]
            pieces = line_blocks.get((I, J), [])
            if I == J:
                P, Q = J0, zero_blk
            elif pieces:
                assert len(pieces) == 1
                dS, C_IJ = pieces[0]
                delta = F.sub(aI[1], aJ[1])
                i_only = [x for x in I if x not in J][0]
                j_only = [x for x in J if x not in I][0]
                expected_delta = (
                    F.sub(F.inv(j_only), F.inv(i_only))
                    if mode == "z"
                    else F.sub(j_only, i_only)
                )
                assert delta == expected_delta and delta != 0
                for u_val, v_val, w_val in zip(aI, aJ, dS):
                    assert F.sub(u_val, v_val) == F.mul(delta, w_val)
                inv_delta = F.inv(delta)
                P = Q = [F.mul(val, inv_delta) for val in C_IJ]
            else:
                P = Q = zero_blk
            P_blocks[(I, J)], Q_blocks[(I, J)] = P, Q

            for ell in range(dim):
                for pos in range(dim):
                    line_sum = 0
                    for dS, C_IJ in pieces:
                        line_sum = F.add(line_sum, F.mul(dS[ell], C_IJ[pos]))
                    term = F.sub(F.mul(aJ[ell], P[pos]), F.mul(aI[ell], Q[pos]))
                    assert F.add(term, line_sum) == (1 if (I == J and ell == pos) else 0)
                    coeff_checks += 1

    # 3. Explizite Produktzählung und Stichprobe AB = zerlegtes Produkt
    line_terms = []
    for S in lines:
        inc = [x for x in params if x not in S]
        w_in = [
            (
                tuple(sorted(S + (j,))),
                [F.mul(x, F.inv(dot(F, d_vec[S], B_vec[j]))) for x in v_vec[j]],
            )
            for j in inc
        ]
        w_out = [(tuple(sorted(S + (i,))), u_vec[i]) for i in inc]
        line_terms.append((d_vec[S], w_in, w_out))

    total_products = p * m + n * m + len(line_terms)
    assert total_products == (n + p) * m + len(lines)

    rng = random.Random(20261219)
    for _ in range(trials):
        A = [rng.randrange(F.q) for _ in range(dim)]
        B = {J: [rng.randrange(F.q) for _ in range(p)] for J in points}
        exact = {
            I: [
                dot(F, A[p * r : p * (r + 1)], B[I])
                for r in range(n)
            ]
            for I in points
        }
        got = {I: [0] * n for I in points}
        # P D_A b (p*m bilineare Produkte)
        w_buf = {J: [F.mul(dot(F, a_vec[J], A), B[J][c]) for c in range(p)] for J in points}
        for I in points:
            for J in points:
                P = P_blocks[(I, J)]
                if any(P):
                    for r in range(n):
                        for c in range(p):
                            got[I][r] = F.add(got[I][r], F.mul(P[p * r + c], w_buf[J][c]))
        # -D_A Q b (n*m bilineare Produkte)
        for I in points:
            lam_I = dot(F, a_vec[I], A)
            q_col = [0] * n
            for J in points:
                Q = Q_blocks[(I, J)]
                if any(Q):
                    for r in range(n):
                        for c in range(p):
                            q_col[r] = F.add(q_col[r], F.mul(Q[p * r + c], B[J][c]))
            for r in range(n):
                got[I][r] = F.sub(got[I][r], F.mul(lam_I, q_col[r]))
        # Geradenprodukte (C(k, h-1) bilineare Produkte)
        for dS, w_in, w_out in line_terms:
            a_sc = dot(F, dS, A)
            b_sc = 0
            for J, vj in w_in:
                b_sc = F.add(b_sc, dot(F, vj, B[J]))
            prod_sc = F.mul(a_sc, b_sc)
            for I, ui in w_out:
                for r in range(n):
                    got[I][r] = F.add(got[I][r], F.mul(ui[r], prod_sc))
        assert got == exact

    return (f"GF({F.q})", mode, n, p, k, m, len(lines), total_products, coeff_checks)


if __name__ == "__main__":
    gf4 = GF2m(2, 0b111)   # x^2 + x + 1
    gf8 = GF2m(3, 0b1011)  # x^3 + x + 1
    cases = [
        (gf4, 2, 2, "z"),
        (gf4, 2, 2, "t"),
        (gf8, 2, 2, "z"),
        (gf8, 2, 2, "t"),
        (gf8, 3, 2, "z"),
        (gf8, 3, 2, "t"),
        (gf8, 4, 2, "t"),
        (GFp(5), 2, 2, "z"),
        (GFp(5), 2, 2, "t"),
        (GFp(7), 3, 2, "t"),
    ]
    for F, n, p, mode in cases:
        print(verify_case(F, n, p, mode))
```

Ausgabe:

```text
('GF(4)', 'z', 2, 2, 3, 1, 3, 7, 16)
('GF(4)', 't', 2, 2, 4, 4, 6, 22, 256)
('GF(8)', 'z', 2, 2, 7, 35, 21, 161, 19600)
('GF(8)', 't', 2, 2, 8, 56, 28, 252, 50176)
('GF(8)', 'z', 3, 2, 7, 21, 35, 140, 15876)
('GF(8)', 't', 3, 2, 8, 56, 70, 350, 112896)
('GF(8)', 't', 4, 2, 8, 8, 28, 76, 4096)
('GF(5)', 'z', 2, 2, 4, 4, 6, 22, 256)
('GF(5)', 't', 2, 2, 5, 10, 10, 50, 1600)
('GF(7)', 't', 3, 2, 7, 21, 35, 140, 15876)
```
