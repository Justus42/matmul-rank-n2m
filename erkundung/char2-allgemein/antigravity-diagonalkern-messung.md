Außerhalb der Stufen, ungeprüft, kein Status.

# Messung des Diagonalkerns $\delta_T$ in Charakteristik 2

**Modell: Gemini 4 Neon, Reasoning hoch.**

## Urteil

**hergeleitet (Prosa)** — **Für die Hauptfrage ($\delta_T > 2v + h^*$) liegt eine Nullmessung über den gesamten abgedeckten Bereich vor — ausdrücklich ohne Ausschluss eines Gegenbeispiels außerhalb dieses Bereichs.** In allen 81 exakt Brent-geprüften Verfahren über $\mathbb{F}_{2^{12}}$, $\mathbb{F}_{2^{16}}$ und $\mathbb{F}_{10007}$ (Rechenblöcke 1 bis 4) gelten sämtliche Zielungleichungen $\delta_T \le 2v$, $\delta_T \le h^* + v$, $\delta_T \le N$, $\delta_T \le d$ und $\delta_T \le 2v + h^*$ (alle 81 Kontrollprüfungen `ctrl=1`).

**hergeleitet (Prosa)** — **Zugleich wurde der bisher unerreichte kritische Bereich ($B > 0$, $N \ge 2$, $s > 0$, $K_2 \ne 0$) erstmals durch echte Brent-Verfahren in Charakteristik 2 erschlossen, mit positivem Diagonalkern $\delta_T > 0$ und echtem, unter $\psi$ nicht in $E$ fallendem $B$-Anteil $\delta_B^{(H)} > 0$.** Über die homogenen Polynommodule `PolyD(D)` ($D = 3, 5$) und die neu konstruierte alternierende $\phi$-Familie `AltS(a, b)` erreichen die direkt Brent-verifizierten Verfahren über $\mathbb{F}_{2^{12}}$ und $\mathbb{F}_{2^{16}}$ bis zu $s = 18$, $B = 18$, $N = 28$, $\dim K_2 = 18$, $\delta_T = 18$ und $\delta_B^{(W)} = \delta_B^{(H)} = \delta_B^{(\psi)} = 12$ (`AltS(2,0)`, $m = 96$, $r = 820$, Verhältnis $\delta_T / N = 18/28 \approx 0.643$, $\delta_T / (2v + h^*) = 18/56 \approx 0.321$). Zudem liefert `PolyD5` ($m = 54$, $r = 480$) erstmals echte Rang-3-Diagonaltripel in $D_*$ (erschöpfender Scan über alle 4097 projektiven Punkte von $\mathbb{P}^1(D_*)$ über $\mathbb{F}_{2^{12}}$: 0 Punkte von Rang 1, genau 3 Punkte von Rang 2, 4094 Punkte von Rang 3).

**hergeleitet (Prosa)** — **Für die geschlossene Familie `AltS(a, b)` ergibt die Prosa-Herleitung (direkt Brent-verifiziert für $(0,0)$, $(1,0)$, $(2,0)$) die exakten Kennzahlen $N = v = \binom{a+3}{2}\binom{b+2}{2} + \binom{a+2}{2}\binom{b+3}{2}$, $t = \binom{a+2}{2}\binom{b+2}{2}$, $B = s = 3t$, $h^* = 0$, $\delta_T = 3t$ und $\delta_B^{(W)} = \delta_B^{(H)} = 2t$.** Damit wächst $\delta_T / N = \delta_T / (h^* + v) = 3 / (\frac{a+3}{a+1} + \frac{b+3}{b+1})$ gegen $3/2 > 1$ und überschreitet ab $(a, b) = (4, 3)$ ($m = 1605$, $N = v = 435$, $t = 150$, $\delta_T = 450 > 435$, $\delta_B^{(H)} = 300$) die Schranken $\delta_T \le N$ und $\delta_T \le h^* + v$; eine direkte numerische Brent-Auflösung für $m = 1605$ steht jedoch noch aus (**offen**). Selbst asymptotisch bleibt `AltS(a, b)` jedoch strikt unter $2v + h^*$ ($\delta_T / (2v + h^*) \to 3/4 < 1$), was sich direkt auf eine Brent-Obstruktion auf $Y$ zurückführen lässt.

---

## 1. Ausgangslage und Messgrößen

**übernommen (Quelle)** — Nach `erkundung/char2-allgemein/auftrag-antigravity-diagonalkern-messung.md`, `erkundung/char2-allgemein/auftrag-chatgpt-diagonalkern.md` (Abschnitt Lage), `erkundung/char2-allgemein/chatgpt-kernungleichung.md` und `erkundung/steigung-150-31/quadratisch/claudecode-606-char2.md` hängt die Steigung von $\langle 3, 2, m \rangle$-Verfahren in Charakteristik 2 am Kern $\delta_T = \dim \ker(W_T|_{K_2(E)})$ des quadratischen Dreieckszeugen $W_T$. Bekannt sind die allgemeinen Schranken
$$\delta_T \le \min\bigl(h^* + v + B,\; 2v + B,\; 2N,\; 2(N - t) + B\bigr),$$
wobei $\delta_T \le 2v$ (statt $2v + B$) über jedem Körper die Steigung $606/125$ ergäbe. Die Vormessung `erkundung/char2-allgemein/messung-p-delta.md` fand überall $\delta_T = 0$, erreichte aber nur $N \le 3$ und $K_2(E) = 0$.

**hergeleitet (Prosa)** — Das neu erstellte exakte Diagnosemodul `erkundung/char2-allgemein/antigravity-diagonalkern-diag.py` (reine Python-3-Standardbibliothek, `python3 -I -B`, schnelle Log/Antilog-Tabellen für $\mathbb{F}_{2^{12}}$ mit $x^{12}+x^6+x^4+x+1$, $\mathbb{F}_{2^{16}}$ mit $x^{16}+x^5+x^3+x^2+1$ sowie Primkörper $\mathbb{F}_p$) prüft für jedes Verfahren:
1. alle $36 m^2$ Brent-Gleichungen exakt (`verify_brent`) und die polynomielle Fasereigenschaft FE (`check_fiber_property_poly`);
2. das vollständige Profil $m, r, x, n, s, v, B, N, t, t_E, h^*, g, d, d_\Omega, d_Y, e, \nu, \varepsilon, \sigma, R, \dim \mathcal{E}_E, \dim \mathcal{E}_{E,\Omega}, q_Y, \dim K_2(E)$ in einem generischen SC/FE-Rahmen (über zwei unabhängige Zufallsrahmen `seed=7` und `seed=29` gegengetestet);
3. den Kern $\delta_T = \dim \ker(W_T|_{K_2(E)})$ des Dreieckszeugen $W_T$, getrennt in den Koszul-Anteil (`delta_T_koszul`, Koordinate $y = x_{12} \in T_E$) und den Diagonalanteil (`delta_T_diag` $= \dim D_*$, Lösungen $(e_0, e_1, e_2) \in E^3$ von $e_0 + a_1^2 e_1 + a_2^2 e_2 = 0$ mit $u_1(e_1)|_\Omega = u_2(e_2)|_\Omega = 0$ und $u_B(e_0, a_1 e_1, a_2 e_2) = 0$), zuzüglich `koszul_in_kerG` (Koszul-Anteil vor der Gleichung $f_0 = 0$) und `null_W_alt` (alter symmetrischer Zeuge);
4. beim Diagonalanteil $D_*$: den Tripelrang $\dim\operatorname{span}\{e_0, e_1, e_2\} \in \{1, 2, 3\}$ nach `versuche/V-Q1-diagonalkern-rang-drei.md` (`rk(rk1, rk2, rk3)` auf der RREF-Basis, die Koordinaten-Nullräume `e0z, e1z, e2z`, die Einzelvektor-Prüfung `K35a`, sowie in Block 4 die generische Rangverteilung auf 100 zufälligen Nichtnull-Kombinationen und der erschöpfende $\mathbb{P}^1(D_*)$-Scan auf `PolyD5`);
5. den $B$-Anteil von $D_*$, der unter $\psi$ nicht in $E = \ker \psi$ fällt:
   $$D_*^{(W)} = \{(e_0, e_1, e_2) \in D_* : e_1, e_2 \in W\} \subseteq D_*^{(H)} = \{(e_0, e_1, e_2) \in D_* : a_1 e_1, a_2 e_2 \in H\} \subseteq D_*^{(\psi)},$$
   mit Dimensionen $\delta_B^{(W)} \le \delta_B^{(H)} \le \delta_B^{(\psi)} \le B$;
6. die vier Zielungleichungen $\delta_T \le 2v$, $\delta_T \le h^* + v$, $\delta_T \le N$, $\delta_T \le d$ sowie $\delta_T \le 2v + h^*$ und die Kontrollidentitäten `DIM1`–`DIM3`, `Q19`, Kopplung `(5)`, `K2`-Schranke, bekannte Obergrenzen, Char-2-Spaltung und ungerade Nullität (`ctrl=1`).

**hergeleitet (Prosa)** — **Zwei strukturelle Vorabklärungen aus dem Diagnosemodul:**
- *Koszul-Anteil in $\ker W_T$ bei $2 = 0$:* In `quadratisch/claudecode-606-char2.md` §2.2 liefert allein $G(X) = 0$ den gemischten Anteil $(x_{01}, x_{02}, x_{12}) = (a_2 y, a_1 y, y)$ mit $y \in T_E$. Nimmt man die erste Zeilenfehler-Bedingung $f_0 = (u_1(a_2 y) + u_2(a_1 y))|_\Omega = 0$ hinzu, so gilt wegen $a_1 y, a_2 y \in E = \ker \psi$ in Charakteristik 2: $f_0 = (c_1 a_2 y + c_2 a_1 y)|_\Omega = \Theta(0, a_2 y, a_1 y)|_\Omega = 0$, was wegen $\det \ne 0$ auf $\Omega$ sofort $y|_\Omega = 0$ und damit $y = 0$ erzwingt (Übereinstimmung mit `chatgpt-kernungleichung.md`). Empirisch bestätigt sich in allen Char-2-Messungen `delta_T == delta_T_diag` und `delta_T_koszul == 0`.
- *Injektivität von $\psi$ auf dem $B$-Anteil $D_*^{(H)}$:* Für jedes $(e_0, e_1, e_2) \in D_*^{(H)}$ liegt der Lift $L = a_1 e_1 + a_2 e_2$ in $H$, und in Charakteristik 2 gilt wegen $u_1(e_1)|_\Omega = u_2(e_2)|_\Omega = 0$ exakt $\psi(a_1 e_1 + a_2 e_2) = (c_1 e_1 + c_2 e_2)|_\Omega \in \psi(H)$. Fiele ein Nichtnull-Tripel aus $D_*^{(H)}$ unter $\psi$ in $E = \ker \psi$, so wäre $(c_1 e_1 + c_2 e_2)|_\Omega = 0$, woraus mit $u_B(e_0, a_1 e_1, a_2 e_2) = 0$ und $e_0 + a_1^2 e_1 + a_2^2 e_2 = 0$ sofort $(e_0, e_1, e_2) = 0$ folgt. Das Diagnosemodul verifiziert bei jedem Fall explizit `psi_img_H_rk == delta_B_H`, sodass **kein einziges** Nichtnull-Element aus $D_*^{(H)}$ unter $\psi$ in $E$ fällt; die Quotienten erfüllen $\delta_T - \delta_B^{(H)} \le h^* + v$ und $\delta_T - \delta_B^{(W)} \le 2(N - t) \le 2v$.

---

## 2. Rechenblock 1: Startpunkte des Auftrags (`HK`, `4Om+k·HK`, Kurzverfahren)

**hergeleitet (Prosa)** — Rechenblock 1 (`erkundung/char2-allgemein/antigravity-diagonalkern-block1-startpunkte.py`, Laufzeit `7.72 s`, 52 exakt Brent- und 2-Seed-geprüfte Verfahren über $\mathbb{F}_{2^{12}}$, $\mathbb{F}_{2^{16}}$ und $\mathbb{F}_{10007}$) misst alle im Auftrag genannten Startpunkte: `HK(3,2,3)` ($m=3, r=15$) samt direkten Summen (`2*HK`, `3*HK`), $\alpha$-gekoppelten Kopien, redundanten Paaren (`2*HK+2pairs`), gekoppelten reinen $d$-Flip-Walks aus `antigravity-kurzverfahren-tlambda.md`, die Familie `4Om + k·HK` ($k = 1, 2, 3$) und `4Om+2Y`, `4Om+St`, `4Om+HK+Y` aus `antigravity-ausnahmegerade.md`, die aktiven Kurzverfahren (`SPREAD_3Om6Y`, `Active_3Om6Y_Comp`, `Active(3,2,15)`, `Active_FP5_grad1`, `ApolarSwap C12+dY0`) sowie deren Kombinationen `Active_3Om6Y + k·HK` ($k = 2, 3$).

| Verfahren (Auswahl Block 1) | Körper | $m$ | $r$ | $n$ | $s$ | $v$ | $B$ | $N$ | $t$ | $h^*$ | $d$ | $\nu$ | $\dim K_2$ | $\delta_T$ | $\delta_B^{(H)}$ | Alle Schranken |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|:---:|
| `HK(3,2,3)` | $\mathbb{F}_{2^{12}}, \mathbb{F}_{2^{16}}$ | 3 | 15 | 1 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | ja |
| `HK(3,2,3)` (Kontrolle) | $\mathbb{F}_{10007}$ | 3 | 15 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | ja |
| `3*HK` (direkt & $\alpha$-gekop.) | $\mathbb{F}_{2^{12}}, \mathbb{F}_{2^{16}}$ | 9 | 45 | 3 | 0 | 3 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | ja |
| `Walk:HK2+St2(R0,S20)` | $\mathbb{F}_{2^{12}}$ | 8 | 41 | 2 | 0 | 2 | 0 | 2 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | ja |
| `4Om+3HK(coup)` | $\mathbb{F}_{2^{12}}, \mathbb{F}_{2^{16}}$ | 10 | 51 | 3 | 0 | 3 | 0 | 3 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | ja |
| `4Om+3HK(coup)` (Kontrolle) | $\mathbb{F}_{10007}$ | 10 | 51 | 0 | 0 | 0 | 0 | 0 | 0 | 9 | 1 | 0 | 0 | 0 | 0 | ja |
| `Active_3Om6Y_Comp` | $\mathbb{F}_{2^{12}}, \mathbb{F}_{10007}$ | 8 | 87 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 20 | 1 | 0 | 0 | 0 | ja |
| `Active(3,2,15)` | $\mathbb{F}_{2^{12}}, \mathbb{F}_{10007}$ | 15 | 151 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 32 | 1 | 0 | 0 | 0 | ja |
| `Active_FP5_grad1` | $\mathbb{F}_{2^{12}}, \mathbb{F}_{10007}$ | 22 | 193 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 57 | 1 | 0 | 0 | 0 | ja |
| `Active_3Om6Y + 2HK` | $\mathbb{F}_{2^{12}}$ | 14 | 117 | 3 | 0 | 3 | 1 | 2 | 0 | 0 | 20 | 1 | 0 | 0 | 0 | ja |
| `Active_3Om6Y + 3HK` | $\mathbb{F}_{2^{12}}$ | 17 | 132 | 4 | 0 | 4 | 1 | 3 | 0 | 0 | 20 | 1 | 0 | 0 | 0 | ja |
| `Active_3Om6Y + 3HK` (Kontr.) | $\mathbb{F}_{10007}$ | 17 | 132 | 1 | 0 | 1 | 1 | 0 | 0 | 9 | 20 | 1 | 0 | 0 | 0 | ja |
| `ApolarSwap C12+dY0` | $\mathbb{F}_{10007}$ | 4 | 29 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 6 | 0 | 0 | 0 | 0 | ja |

**hergeleitet (Prosa)** — **Befund aus Block 1:** Sämtliche 52 Startpunkt-Verfahren liefern $s = 0$, $\dim K_2(E) = 0$ und $\delta_T = 0$. Insbesondere hat `4Om + k·HK` in Charakteristik 2 zwar $n = k$ (im Gegensatz zu $n = 0$ in $\mathbb{F}_{10007}$), aber $B = 0$ und $N = k$ (weil die $k$ Basisvektoren von $H$ aus den $k$ HK-Blöcken stammen und im Kern von $\psi$ liegen, mit disjunktem Träger, sodass keine quadratische Relation in $K_2(E)$ entsteht). Erst die Kopplung `Active_3Om6Y + k·HK` erreicht in Charakteristik 2 zugleich $B = 1$ und $N \in \{2, 3\}$, bleibt aber wegen der disjunkten HK-Träger weiterhin bei $s = 0$ und $K_2(E) = 0$.

---

## 3. Gezielte Konstruktion in Charakteristik 2: Polynommodule `PolyD(D)` und alternierende Familie `AltS(a, b)`

**hergeleitet (Prosa)** — Um echte Brent-Verfahren mit $B > 0$, $N \ge 2$, $s > 0$, $K_2(E) \ne 0$ und $\delta_T > 0$ zu konstruieren, nutzen wir den charakteristik-2-spezifischen Mechanismus $(A_i(z)^2)' = 0$: Setzt man $A_i(z) = A_{i0} + z A_{i1}$ und $Q_i(z) = A_i(z)^2 = x_i + z^2 y_i$ mit $x_i = A_{i0}^2$, $y_i = A_{i1}^2$, so hat jede Spaltenfamilie mit $q_{M,r} = g_t \cdot M(x, y) \cdot A_{r0}$ und $p_{M,r} = g_t \cdot M(x, y) \cdot A_{r1}$ auf $\Omega$ das Bild $q_z(\operatorname{col}_{M,r}) = g_t \cdot M(x, y) \cdot A_r(z)$. Für $r = 0$ gilt exakt $\psi(\operatorname{col}_{M,0}) = p + b_0 q_z = g_t M A_{01} + \frac{A_{01}}{A_0(z)} g_t M A_0(z) = 0$, sodass **alle** $M(x, y) A_0(z)$ in $E = \ker \psi$ liegen und zusätzlich $u_1(e)|_\Omega = u_2(e)|_\Omega = 0$ erfüllen.

**hergeleitet (Prosa)** — **Zwei Konstruktionsfamilien in Charakteristik 2:**
1. **Ungeradgradige homogene Polynommodule `PolyD(D)` ($D = 2\ell + 1$):** Auf $\Omega$ werden zu jedem Monom $M(z) = A_0(z)^{d_0} A_1(z)^{d_1} A_2(z)^{d_2}$ vom Grad $D$ die nicht-identisch-verschwindenden Spalten $(q_{M,j}, p_{M,j}) = (g_t c_{2j}, g_t c_{2j+1})$ in $\beta$ eingetragen. Auf $Y$ ($\alpha_t = v_t w_t^T$ vom Rang 1) setzt man $q_{M,j} = v_t^d g_{t,2j}$, $p_{M,j} = v_t^d g_{t,2j+1}$ mit einem zufälligen Grad-$D$-Polynom $g_t(z)$ pro Summand $t \in Y$. Dadurch werden alle fehlerhaften Brent-Relationen gebrochen (`bad = 0`), während $a_i M$ und $u_B|_Y = 0$ erhalten bleiben:
   - Für $D = 3$ (`PolyD3`, $m = 20$) ergibt sich $n = 9$, $s = 3$, $v = 6$, $B = 3$, $N = 6$, $t = 1$, $h^* = 0$, $\dim K_2 = 3$, $\delta_T = 3$ (die drei Koszul-Tripel $(Q_1 A_0, Q_0 A_0, 0)$, $(Q_2 A_0, 0, Q_0 A_0)$, $(0, Q_2 A_0, Q_1 A_0)$) und $\delta_B^{(W)} = \delta_B^{(H)} = \delta_B^{(\psi)} = 2$ (die ersten beiden Tripel liegen in $D_*^{(W)}$ wegen $Q_0 A_0 = A_0^3 \in T = W \cap E$).
   - Für $D = 5$ (`PolyD5`, $m = 54$, nach Streichen der 9 identisch verschwindenden $z^2$-Spalten von $A_i^4 A_k$) überleben auf $Y$ genau die 2 Relationen unter $Q_0 Q_1, Q_0 Q_2, Q_1 Q_2$, deren $z^2 g_2$-Anteile sich wegheben: $n = 18$, $s = 1$, $v = 17$, $B = 3$, $N = 15$, $t = 0$, $\dim K_2 = 2$, $\delta_T = 2$, $\delta_B = 0$ — mit **generischem Tripelrang 3**.
2. **Alternierende $\phi$-Bigrad-Familie `AltS(a, b)`:** Für festes $(a, b) \in \mathbb{Z}_{\ge 0}^2$ sei $G = \operatorname{Sym}^a(x) \otimes \operatorname{Sym}^b(y)$ ($\dim G = t = \binom{a+2}{2}\binom{b+2}{2}$) und $V = (\operatorname{Sym}^{a+1}(x) \otimes \operatorname{Sym}^b(y)) \oplus (\operatorname{Sym}^a(x) \otimes \operatorname{Sym}^{b+1}(y))$ ($\dim V = N$). Die $m = 3 N + 2 t$ Spalten von $\beta$ entsprechen auf $\Omega$ den Funktionen $V \cdot A_r(z)$ ($r \in \{0, 1, 2\}$) und $G \cdot A_0(z) A_1(z) A_2(z)$ (2 Spalten pro $g \in G$). Auf $Y$ wird für jeden Summanden zusätzlich ein unabhängiger Zufallsvektor $u_t \in \mathbb{F}^3$ gewählt und die Auswertung **alternierend** gesetzt:
   $$\phi_t(x^\alpha y^\beta) = \begin{cases} v_t^{2\alpha} u_t^\beta & \text{im Bigrad } (a+1, b), \\ u_t^\alpha v_t^{2\beta} & \text{im Bigrad } (a, b+1). \end{cases}$$
   Dadurch gilt für jedes $g \in G$ auf $Y$ sowohl $v_0^2 \phi_t(x_1 g) + v_1^2 \phi_t(x_0 g) = 0$ (Bigrad $(a+1,b)$) als auch $v_0^2 \phi_t(y_1 g) + v_1^2 \phi_t(y_0 g) = 0$ (Bigrad $(a,b+1)$), sodass sämtliche $3t$ Koszul-Syzygien $(g_2 Q_1 + g_1 Q_2, g_2 Q_0 + g_0 Q_2, g_1 Q_0 + g_0 Q_1)$ auf $\Omega \cup Y$ in $D_*$ liegen (mit $g_0 = 0 \iff (e_0, e_1, e_2) \in D_*^{(W)} = D_*^{(H)}$, Dimension $2t$), **ohne** dass die $2 \times 2$-Minoren $D_{ij} = x_i y_j + x_j y_i$ auf $Y$ verschwinden (da $\phi_t(x_i y_j) + \phi_t(x_j y_i) = u_i v_j^2 + u_j v_i^2 \ne 0$). Eine elementare Koeffizientenanalyse in den unabhängigen $Y$-Variablen $w_0, w_1, g_0, g_1, g_2, g_3$ zeigt `bad = 0` für alle $(a, b) \ge (0, 0)$.

---

## 4. Messergebnisse aus Rechenblöcken 2, 3 und 4

**hergeleitet (Prosa)** — Die folgende Tabelle fasst alle zentralen Messungen aus Rechenblock 2 (`antigravity-diagonalkern-block2-polynommodul.py`, `513.19 s`, 18 Fälle, 2-Seed-geprüft) und Rechenblock 3 (`antigravity-diagonalkern-block3-grenzsuche.py`, `332.83 s`, `AltS(2,0)` und exaktes Minimalrang-Pruning auf `PolyD3`) zusammen. In jedem einzelnen Fall gilt `ctrl = 1`, `delta_T_koszul = 0`, `delta_T = delta_T_diag`, `k35a_ok = True` und `psi_img_H_rk = delta_B_H`.

| Verfahren | Körper | $m$ | $r$ | $n$ | $s$ | $v$ | $B$ | $N$ | $t$ | $h^*$ | $d$ | $\nu$ | $K_2$ | $\delta_T$ ($K,D$) | Basis-rk `(1,2,3)` | $\delta_B$ `(W,H,ψ)` | $\delta_T / N$ | $\delta_T / (2v+h^*)$ | Alle 5 Schranken |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|:---:|:---:|---:|---:|:---:|
| `PolyD1(20+20)` | $\mathbb{F}_{2^{12}}, \mathbb{F}_{2^{16}}$ | 3 | 40 | 1 | 0 | 1 | 0 | 1 | 0 | 0 | 6 | 0 | 0 | 0 `(0,0)` | `(0,0,0)` | `(0,0,0)` | 0.000 | 0.000 | ja |
| `PolyD3(100+100)` | $\mathbb{F}_{2^{12}}, \mathbb{F}_{2^{16}}$ | 20 | 200 | 9 | 3 | 6 | 3 | 6 | 1 | 0 | 36 | 0 | 3 | 3 `(0,3)` | `(0,3,0)` | `(2,2,2)` | 0.500 | 0.250 | ja |
| `PolyD3(80+80)` | $\mathbb{F}_{2^{12}}$ | 20 | 160 | 9 | 3 | 6 | 3 | 6 | 1 | 0 | 36 | 0 | 3 | 3 `(0,3)` | `(0,3,0)` | `(2,2,2)` | 0.500 | 0.250 | ja |
| `PolyD3` (Pruned $r_{\min}$) | $\mathbb{F}_{2^{12}}$ | 20 | 156 | 9 | 3 | 6 | 3 | 6 | 1 | 0 | 36 | 0 | 3 | 3 `(0,3)` | `(0,3,0)` | `(2,2,2)` | 0.500 | 0.250 | ja |
| `PolyD3` (Kontrolle) | $\mathbb{F}_{10007}$ | 20 | 200 | 6 | 3 | 3 | 6 | 0 | 0 | 0 | 45 | 0 | 0 | 0 `(0,0)` | `(0,0,0)` | `(0,0,0)` | — | 0.000 | ja |
| `PolyD5(240+240)` | $\mathbb{F}_{2^{12}}$ | 54 | 480 | 18 | 1 | 17 | 3 | 15 | 0 | 0 | 109 | 0 | 2 | 2 `(0,2)` | `(0,0,2)` | `(0,0,0)` | 0.133 | 0.059 | ja |
| `AltS(0,0)` | $\mathbb{F}_{2^{12}}, \mathbb{F}_{2^{16}}$ | 20 | 200 | 9 | 3 | 6 | 3 | 6 | 1 | 0 | 36 | 0 | 3 | 3 `(0,3)` | `(0,3,0)` | `(2,2,2)` | 0.500 | 0.250 | ja |
| `AltS(1,0)` | $\mathbb{F}_{2^{12}}, \mathbb{F}_{2^{16}}$ | 51 | 420 | 24 | 9 | 15 | 9 | 15 | 3 | 0 | 90 | 0 | 9 | 9 `(0,9)` | `(0,3,6)` | `(6,6,6)` | 0.600 | 0.300 | ja |
| `AltS_2(even)` full | $\mathbb{F}_{2^{12}}$ | 69 | 560 | 30 | 9 | 21 | 9 | 21 | 3 | 0 | 126 | 0 | 9 | 9 `(0,9)` | `(0,3,6)` | `(6,6,6)` | 0.429 | 0.214 | ja |
| `AltS(2,0)` | $\mathbb{F}_{2^{12}}$ | 96 | 820 | 46 | 18 | 28 | 18 | 28 | 6 | 0 | 168 | 0 | 18 | 18 `(0,18)` | `(0,6,12)` | `(12,12,12)` | 0.643 | 0.321 | ja |
| `PolyD3 + HK` | $\mathbb{F}_{2^{12}}$ | 23 | 215 | 10 | 3 | 7 | 3 | 7 | 1 | 0 | 36 | 0 | 3 | 3 `(0,3)` | `(0,3,0)` | `(2,2,2)` | 0.429 | 0.214 | ja |
| `PolyD3 + 4Om+2Y` | $\mathbb{F}_{2^{12}}$ | 23 | 218 | 9 | 3 | 6 | 3 | 6 | 1 | 0 | 37 | 0 | 3 | 3 `(0,3)` | `(0,3,0)` | `(2,2,2)` | 0.500 | 0.250 | ja |
| `2x PolyD3` | $\mathbb{F}_{2^{12}}$ | 40 | 400 | 18 | 6 | 12 | 6 | 12 | 2 | 0 | 72 | 0 | 6 | 6 `(0,6)` | `(0,6,0)` | `(4,4,4)` | 0.500 | 0.250 | ja |
| `EvenDeg2_Sym` | $\mathbb{F}_{2^{12}}, \mathbb{F}_{10007}$ | 12 | 160 | 3 | 1 | 2 | 2 | 1 | 0 | 0 | 28 | 3 | 0 | 0 `(0,0)` | `(0,0,0)` | `(0,0,0)` | 0.000 | 0.000 | ja |
| `OddQuadS1` (Kontrolle) | $\mathbb{F}_{10007}$ | 29 | 300 | 12 | 3 | 9 | 3 | 9 | 0 | 0 | 54 | 3 | 3 | 0 `(0,0)` | `(0,0,0)` | `(0,0,0)` | 0.000 | 0.000 | ja |

**hergeleitet (Prosa)** — **Zentrale Detailbefunde aus Blöcken 2, 3 und 4:**
1. **Unabhängigkeit vom Körpergrad in Charakteristik 2:** `PolyD3`, `AltS(0,0)` und `AltS(1,0)` zeigen über $\mathbb{F}_{2^{12}}$ und $\mathbb{F}_{2^{16}}$ bitidentische Invarianten (einschließlich $\delta_T$, $\delta_B$, Tripelrängen und $d$).
2. **Direkter Vergleich Charakteristik 2 gegen $\mathbb{F}_{10007}$ (Ziel 4):**
   - Bei identischer Bauvorschrift `PolyD3(100+100)` kippt der Kern in $\mathbb{F}_{10007}$ vollständig: $B$ springt von $3$ auf $6$, $N$ fällt von $6$ auf $0$ (weil $(A_i^2)' = 2 A_{i1} A_i \ne 0$), und $\delta_T = 0$.
   - Um auch in ungerader Charakteristik den vollen kritischen Bereich ($B > 0$, $N \ge 2$, $s > 0$, $K_2 \ne 0$) gegenzuprüfen, ergänzt `OddQuadS1` ($m = 29$, $r = 300$) die drei Kreuzterme $A_{i0} A_{i1}$ mit $Y$-Verschiebungen $h_1, h_2$. Das Verfahren erreicht über $\mathbb{F}_{10007}$ exakt $B = 3$, $N = 9$, $s = 3$, $\nu = 3$, $\dim K_2 = 3$, und liefert dort wie erwartet $\delta_T = 0$ sowie `null_W_alt = 0` (bei $q_Y = 6$).
3. **Tripelränge im Diagonalanteil $D_*$ (Bezug zu `versuche/V-Q1-diagonalkern-rang-drei.md`, Block 4 Teil 1):**
   - In `PolyD3` ($\dim D_* = 3$) haben **alle 100** getesteten Zufallskombinationen exakt **Rang 2** (`basis_rk=(0,3,0)`, `rand100_rk=(0,100,0)`): Jedes Element von $D_*$ ist eine alternierende $3 \times 3$-Matrix angewandt auf $(Q_0, Q_1, Q_2)^T$ und hat daher stets Rang $\le 2$, während `K35a` Rang 1 ausschließt.
   - In `PolyD5` ($\dim D_* = 2$) haben **alle 100** Zufallskombinationen **Rang 3** (`basis_rk=(0,0,2)`, `rand100_rk=(0,0,100)`). Der erschöpfende Scan über alle `4097` Punkte von $\mathbb{P}^1(D_*)$ über $\mathbb{F}_{2^{12}}$ ergibt exakt `rk1 = 0`, `rk2 = 3` (die drei projektiven Linien $(Q_1 Q_2, Q_0 Q_2, 0)$, $(Q_1 Q_2, 0, Q_0 Q_1)$, $(0, Q_0 Q_2, Q_0 Q_1)$) und `rk3 = 4094`. Damit existieren echte Rang-3-Diagonaltripel in gültigen Brent-Verfahren in Charakteristik 2.
   - In `AltS(1,0)` ($\dim D_* = 9$) enthält die RREF-Basis 3 Rang-2-Tripel und 6 Rang-3-Tripel (`basis_rk=(0,3,6)`), während `100/100` zufällige Linearkombinationen generisch Rang 3 aufweisen (`rand100_rk=(0,0,100)`).
4. **Minimalrang-Pruning, affine $\gamma$-Störungen und Split/Flip-Störungen (Block 3 Teil 2 & Block 4 Teil 2):**
   - Auf `PolyD3(100+100)` beträgt der exakte Rang der Brent-Koeffizientenmatrix $\operatorname{rk}(M_{AB}) = 156$. Exaktes Spalten-Pruning auf $r = 156$ in drei Reihenfolgen (`Om=100, Y=56`; `Om=56, Y=100`; gemischt `Om=83, Y=73`) senkt $g$ von $104$ auf $60$ und $e$ von $169$ auf $81$, lässt aber $d = 36$ ($= \dim S$), $K_2 = 3$, $\delta_T = 3$ und $\delta_B = 2$ unverändert.
   - Fünf zufällige Störungen von $\gamma$ im 14-dimensionalen Kern von $M_{AB}$ bei $r = 170$ sowie exakte Split/$\alpha$-Flip-Störungen auf $\Omega$ und $Y$ ($r = 161$) lassen $(d, \delta_T, \delta_B)$ ebenfalls bei $(36, 3, 2)$ unverändert.

---

## 5. Strukturelle Analyse: Warum `AltS(a, b)` die Schranken $N$ und $h^* + v$ asymptotisch überwindet, aber an $2v + h^*$ scheitert

**hergeleitet (Prosa)** — Für jedes Bigrad-Modul `AltS(a, b)` gelten nach Konstruktion $t = \binom{a+2}{2}\binom{b+2}{2}$, $N = v = \binom{a+3}{2}\binom{b+2}{2} + \binom{a+2}{2}\binom{b+3}{2}$, $B = s = 3t$, $h^* = 0$, $\delta_T = 3t$ und $\delta_B^{(W)} = \delta_B^{(H)} = 2t$ (exakt bestätigt durch die direkt Brent-verifizierten Messungen bei $(0,0)$, $(1,0)$ und $(2,0)$). Die Verhältnisse lauten:
$$\frac{\delta_T}{N} = \frac{\delta_T}{h^* + v} = \frac{3}{\frac{a+3}{a+1} + \frac{b+3}{b+1}} \xrightarrow{a,b\to\infty} \frac{3}{2} > 1, \qquad \frac{\delta_T}{2v + h^*} = \frac{\delta_T}{2N} \xrightarrow{a,b\to\infty} \frac{3}{4} < 1.$$
Bereits bei $(a, b) = (3, 3)$ ($m = 1100$, $N = v = 300$, $t = 100$) erreicht die Formel exakt $\delta_T = 300 = N = h^* + v$; bei $(a, b) = (4, 3)$ ($m = 1605$, $N = v = 435$, $t = 150$, $B = s = 450$, $\delta_B^{(H)} = 300$) ergibt sie $\delta_T = 450 > 435 = N = h^* + v$ bei zugleich $\delta_T = 450 < 870 = 2v$.

**hergeleitet (Prosa)** — **Warum alle Versuche, $\delta_T > 2v + h^*$ zu erzwingen, auf dieselbe Brent-Obstruktion auf $Y$ stießen (Block 4 Teil 3):**
Für ein allgemeines Polynommodul $(V, G)$ mit $Q_i G \subseteq V$ und $h^* = 0$ gilt $v = N - t_2$ und $\delta_T = 3t - t_2$ (wobei $t_2 = \dim\{h : Q_0 h, Q_1 h, Q_2 h \in G\}$ die Elemente in $G \cdot A_0 A_1 A_2 \cap W$ zählt). Damit ist $\delta_T > 2v$ äquivalent zu $3t + t_2 > 2N$.
1. **Notwendigkeit von $Y \ne \emptyset$:** Für jedes $e \in E$ mit $u_1(e)|_\Omega = 0$ gilt auf $\Omega$ die Relation $A_{11} q(e) + A_{00} p(a_1 e) = 0$, deren Brent-Rechte-Seite $E_{1,e} + E_{0,a_1 e} \ne 0$ ist. Daher darf kein solches Nichtnull-$e$ auf $Y$ verschwinden (Block 4, Obstruktion 1: reines $\Omega$-`PolyD3` mit $r_Y = 0$ hat `bad = 36`).
2. **Zerfall der Überlappung $x \cdot G \cap y \cdot G$:** Würde man im vollen symmetrischen Modul $S_d = \operatorname{Sym}^d(x, y)$ (wo asymptotisch $\delta_T \sim d^5/60 \gg 2v \sim d^4/6$ wäre) für denselben Bigrad $(a, b)$ auf $Y$ sowohl $x$-Proportionalität $\phi(x_i m) \propto v_i^2$ als auch $y$-Proportionalität $\phi(y_i m) \propto v_i^2$ verlangen, so erzwänge dies $\phi(x_i y_j) = c v_i^2 v_j^2 = \phi(x_j y_i)$ und damit $D_{ij}|_Y = (x_i y_j + x_j y_i)|_Y = 0$, was wegen Punkt 1 sofort Brent bricht (Block 4, Obstruktion 2: nicht-alternierendes volles $S_2$, $m = 75$, hat `bad = 18`). Durch das Alternieren in `AltS(a, b)` bleiben $x \cdot G$ und $y \cdot G$ disjunkt, was $N > 2t$ und $t_2 = 0$ erzwingt und damit $3t + t_2 = 3t < \frac{3}{2} N < 2N$ festlegt.
3. **Verbot algebraischer Restriktionen auf $x$ und $y$:** Schranken an die Dimension von $V$ durch Varietäten (Kegelschnitt `Alt-2Quad` $x_0 x_1 + x_1 x_2 + x_2 x_0 = 0$ oder 4 Punkte `Alt-4Pts`) erzeugen auf $\Omega \cup Y$ Polynomrelationen $\sum_i A_{i0} f_i(x) A_{r1} = 0$ rein im Brent-Block $(0, 0)$ und brechen Brent ebenfalls (Block 4, Obstruktion 3: `Alt-2Quad`, $m = 48$, `bad = 125`; Obstruktion 4: `Alt-4Pts`, $m = 45$, `bad = 218`).

---

## 6. Offene Punkte

**offen** — 1. **Direkte Brent-Auflösung für `AltS(4, 3)` ($m = 1605$):** Die Prosa-Herleitung zeigt `bad = 0` und $\delta_T = 450 > 435 = N = h^* + v$ für `AltS(4, 3)`; eine explizite numerische Lösung des $19260$-zeiligen Gleichungssystems und direkte Brent-Prüfung über $\mathbb{F}_{2^{12}}$ lag außerhalb des reinen Python-Dense-RREF-Rahmens und steht noch aus.

**offen** — 2. **Hauptfrage $\delta_T > 2v + h^*$ außerhalb des abgedeckten Bereichs:** Ob es außerhalb der hier untersuchten Startpunkt-Familien, Kopplungen, Polynommodule `PolyD(D)` und alternierenden Bigrad-Module `AltS(a, b)` — etwa über nicht-polynomielle Konstruktionen, nichtverschwindendes $h^* > 0$, oder eine Umgehung der $D_{ij}|_Y$-Obstruktion durch mehrstufige $z$-Verschiebungen — ein gültiges Brent-Verfahren in Charakteristik 2 mit $\delta_T > 2v$ oder $\delta_T > 2v + h^*$ gibt, bleibt offen. Die vorliegende Nullmessung schließt ein solches Verfahren ausdrücklich nicht aus.

**offen** — 3. **Minimaler Wert von $d$ bei $\delta_T > 0$ und nichtverschwindendes $t_E > 0$:** In allen gemessenen Fällen mit $\delta_T > 0$ blieb $d \ge \dim S \gg \delta_T$ (z. B. $d = 36$ gegenüber $\delta_T = 3$ auf `PolyD3` selbst bei minimalem Rang $r = 156$), und in allen gemessenen Fällen war $t_E = 0$. Ob ein gültiges Brent-Verfahren mit $t_E > 0$ (und `koszul_in_kerG > 0` bei `delta_T_koszul = 0`) oder mit $\delta_T > d$ existiert, bleibt offen.

---

## 7. Leseprotokoll, Skripte und Offenlegung

**übernommen (Quelle)** — **Gelesene Dateien (streng nach Positivliste des Auftrags):**
- `CLAUDE.md`, `versuche/README.md`, `versuche/V-Q1-diagonalkern-rang-drei.md`
- `erkundung/char2-allgemein/auftrag-antigravity-diagonalkern-messung.md`
- `erkundung/char2-allgemein/auftrag-chatgpt-diagonalkern.md` (nur Abschnitt Lage, Zeilen 1–40)
- `erkundung/char2-allgemein/messung-p-delta.md`, `erkundung/char2-allgemein/messung-p-delta.py`, `erkundung/char2-allgemein/chatgpt-kernungleichung.md`
- `erkundung/steigung-150-31/quadratisch/claudecode-606-char2.md`
- `erkundung/steigung-150-31/quadratisch/antigravity-ausnahmegerade.md` sowie die dortigen eigenen Skripte (`antigravity-empirie-core.py`, `antigravity-ausnahmegerade-block1-handbau.py`, `antigravity-ausnahmegerade-block2-char2.py`, `antigravity-ausnahmegerade-diag.py`, `antigravity-empirie-suche-rangschranke.py`, `antigravity-kurzverfahren-flips.py`, `antigravity-kurzverfahren-kompakt.py`)
- `erkundung/steigung-150-31/quadratisch/antigravity-kurzverfahren-tlambda.md`

**hergeleitet (Prosa)** — **Offenlegung:** Keine der gesperrten Dateien (`pruefung-*.md`, `opus-gegenlesung-*.md`, `LOG.md`, `STATUS.md`, `erkundung/lage-n2m.md`, `erkundung/begleitchat-uebergabe.md`) wurde geöffnet. Es wurden keine Subagenten gestartet und keine Fremdmodelle angefragt. Alle Rechnungen liefen mit `python3 -I -B` (reine Python-3-Standardbibliothek, exakte Körperarithmetik) in 4 Rechenblöcken unter dem 30-Minuten-Limit:
- `erkundung/char2-allgemein/antigravity-diagonalkern-diag.py` (Diagnosemodul)
- Block 1: `erkundung/char2-allgemein/antigravity-diagonalkern-block1-startpunkte.py` (`7.72 s`)
- Block 2: `erkundung/char2-allgemein/antigravity-diagonalkern-block2-polynommodul.py` (`513.19 s`)
- Block 3: `erkundung/char2-allgemein/antigravity-diagonalkern-block3-grenzsuche.py` (`332.83 s`)
- Block 4: `erkundung/char2-allgemein/antigravity-diagonalkern-block4-audits.py` (`336.57 s`)

---

## Anhang: Unveränderte Rohausgaben (`python3 -I -B`)

### A.1 Rechenblock 1: `python3 -I -B erkundung/char2-allgemein/antigravity-diagonalkern-block1-startpunkte.py`

```text
==============================================================================================================================================================================================
COMPUTE BLOCK 1 / PART 1: HK(3,2,3) COPIES, COUPLINGS, REDUNDANCY & FLIP-WALKS (CHAR 2 vs ODD CHAR)
==============================================================================================================================================================================================
HK(3,2,3)                    | F_{2^12} | m=  3 r=  15 | n=  1 s=  0 v=  1 B=  0 N=  1 t= 0(tE= 0) h*= 0 d=  0 nu= 0 | K2=  0 dT=  0(K=0,D=  0) rk(0,0,0) dB(W= 0,H= 0,psi= 0) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | block1:HK:F_{2^12}
2*HK (direct sum)            | F_{2^12} | m=  6 r=  30 | n=  2 s=  0 v=  2 B=  0 N=  2 t= 0(tE= 0) h*= 0 d=  0 nu= 0 | K2=  0 dT=  0(K=0,D=  0) rk(0,0,0) dB(W= 0,H= 0,psi= 0) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | block1:2HK_ds:F_{2^12}
3*HK (direct sum)            | F_{2^12} | m=  9 r=  45 | n=  3 s=  0 v=  3 B=  0 N=  3 t= 0(tE= 0) h*= 0 d=  0 nu= 0 | K2=  0 dT=  0(K=0,D=  0) rk(0,0,0) dB(W= 0,H= 0,psi= 0) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | block1:3HK_ds:F_{2^12}
2*HK (alpha-coupled)         | F_{2^12} | m=  6 r=  30 | n=  2 s=  0 v=  2 B=  0 N=  2 t= 0(tE= 0) h*= 0 d=  0 nu= 0 | K2=  0 dT=  0(K=0,D=  0) rk(0,0,0) dB(W= 0,H= 0,psi= 0) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | block1:2HK_coup:F_{2^12}
3*HK (alpha-coupled)         | F_{2^12} | m=  9 r=  45 | n=  3 s=  0 v=  3 B=  0 N=  3 t= 0(tE= 0) h*= 0 d=  0 nu= 0 | K2=  0 dT=  0(K=0,D=  0) rk(0,0,0) dB(W= 0,H= 0,psi= 0) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | block1:3HK_coup:F_{2^12}
2*HK+2pairs                  | F_{2^12} | m=  6 r=  34 | n=  0 s=  0 v=  0 B=  0 N=  0 t= 0(tE= 0) h*= 4 d=  6 nu= 0 | K2=  0 dT=  0(K=0,D=  0) rk(0,0,0) dB(W= 0,H= 0,psi= 0) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | block1:2HK_2p:F_{2^12}
HK(3,2,3)                    | F_{2^16} | m=  3 r=  15 | n=  1 s=  0 v=  1 B=  0 N=  1 t= 0(tE= 0) h*= 0 d=  0 nu= 0 | K2=  0 dT=  0(K=0,D=  0) rk(0,0,0) dB(W= 0,H= 0,psi= 0) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | block1:HK:F_{2^16}
2*HK (direct sum)            | F_{2^16} | m=  6 r=  30 | n=  2 s=  0 v=  2 B=  0 N=  2 t= 0(tE= 0) h*= 0 d=  0 nu= 0 | K2=  0 dT=  0(K=0,D=  0) rk(0,0,0) dB(W= 0,H= 0,psi= 0) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | block1:2HK_ds:F_{2^16}
3*HK (direct sum)            | F_{2^16} | m=  9 r=  45 | n=  3 s=  0 v=  3 B=  0 N=  3 t= 0(tE= 0) h*= 0 d=  0 nu= 0 | K2=  0 dT=  0(K=0,D=  0) rk(0,0,0) dB(W= 0,H= 0,psi= 0) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | block1:3HK_ds:F_{2^16}
2*HK (alpha-coupled)         | F_{2^16} | m=  6 r=  30 | n=  2 s=  0 v=  2 B=  0 N=  2 t= 0(tE= 0) h*= 0 d=  0 nu= 0 | K2=  0 dT=  0(K=0,D=  0) rk(0,0,0) dB(W= 0,H= 0,psi= 0) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | block1:2HK_coup:F_{2^16}
3*HK (alpha-coupled)         | F_{2^16} | m=  9 r=  45 | n=  3 s=  0 v=  3 B=  0 N=  3 t= 0(tE= 0) h*= 0 d=  0 nu= 0 | K2=  0 dT=  0(K=0,D=  0) rk(0,0,0) dB(W= 0,H= 0,psi= 0) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | block1:3HK_coup:F_{2^16}
2*HK+2pairs                  | F_{2^16} | m=  6 r=  34 | n=  0 s=  0 v=  0 B=  0 N=  0 t= 0(tE= 0) h*= 4 d=  6 nu= 0 | K2=  0 dT=  0(K=0,D=  0) rk(0,0,0) dB(W= 0,H= 0,psi= 0) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | block1:2HK_2p:F_{2^16}
HK(3,2,3)                    | F_10007  | m=  3 r=  15 | n=  0 s=  0 v=  0 B=  0 N=  0 t= 0(tE= 0) h*= 3 d=  0 nu= 0 | K2=  0 dT=  0(K=0,D=  0) rk(0,0,0) dB(W= 0,H= 0,psi= 0) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | block1:HK:F_10007
2*HK (direct sum)            | F_10007  | m=  6 r=  30 | n=  0 s=  0 v=  0 B=  0 N=  0 t= 0(tE= 0) h*= 6 d=  0 nu= 0 | K2=  0 dT=  0(K=0,D=  0) rk(0,0,0) dB(W= 0,H= 0,psi= 0) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | block1:2HK_ds:F_10007
3*HK (direct sum)            | F_10007  | m=  9 r=  45 | n=  0 s=  0 v=  0 B=  0 N=  0 t= 0(tE= 0) h*= 9 d=  0 nu= 0 | K2=  0 dT=  0(K=0,D=  0) rk(0,0,0) dB(W= 0,H= 0,psi= 0) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | block1:3HK_ds:F_10007
2*HK (alpha-coupled)         | F_10007  | m=  6 r=  30 | n=  0 s=  0 v=  0 B=  0 N=  0 t= 0(tE= 0) h*= 6 d=  0 nu= 0 | K2=  0 dT=  0(K=0,D=  0) rk(0,0,0) dB(W= 0,H= 0,psi= 0) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | block1:2HK_coup:F_10007
3*HK (alpha-coupled)         | F_10007  | m=  9 r=  45 | n=  0 s=  0 v=  0 B=  0 N=  0 t= 0(tE= 0) h*= 9 d=  0 nu= 0 | K2=  0 dT=  0(K=0,D=  0) rk(0,0,0) dB(W= 0,H= 0,psi= 0) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | block1:3HK_coup:F_10007
2*HK+2pairs                  | F_10007  | m=  6 r=  34 | n=  0 s=  0 v=  0 B=  0 N=  0 t= 0(tE= 0) h*= 4 d=  6 nu= 0 | K2=  0 dT=  0(K=0,D=  0) rk(0,0,0) dB(W= 0,H= 0,psi= 0) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | block1:2HK_2p:F_10007
Walk:HK+St2(R0,S10)          | F_{2^12} | m=  5 r=  26 | n=  1 s=  0 v=  1 B=  0 N=  1 t= 0(tE= 0) h*= 1 d=  0 nu= 0 | K2=  0 dT=  0(K=0,D=  0) rk(0,0,0) dB(W= 0,H= 0,psi= 0) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | tlambda:F_2:HK+St2:seed=1503:R=0:S=10
Walk:HK+HK(R5,S0)            | F_{2^12} | m=  6 r=  32 | n=  1 s=  0 v=  1 B=  0 N=  1 t= 0(tE= 0) h*= 2 d=  3 nu= 0 | K2=  0 dT=  0(K=0,D=  0) rk(0,0,0) dB(W= 0,H= 0,psi= 0) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | tlambda:F_2:HK+HK:seed=1503:R=5:S=0
Walk:HK2+St2(R0,S20)         | F_{2^12} | m=  8 r=  41 | n=  2 s=  0 v=  2 B=  0 N=  2 t= 0(tE= 0) h*= 1 d=  0 nu= 0 | K2=  0 dT=  0(K=0,D=  0) rk(0,0,0) dB(W= 0,H= 0,psi= 0) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | tlambda:F_2:HK2+St2:seed=1503:R=0:S=20

==============================================================================================================================================================================================
COMPUTE BLOCK 1 / PART 2: 4Om + k*HK FAMILY (antigravity-ausnahmegerade.md, CHAR 2 vs ODD CHAR)
==============================================================================================================================================================================================
4Om+2Y                       | F_{2^12} | m=  3 r=  18 | n=  0 s=  0 v=  0 B=  0 N=  0 t= 0(tE= 0) h*= 0 d=  1 nu= 0 | K2=  0 dT=  0(K=0,D=  0) rk(0,0,0) dB(W= 0,H= 0,psi= 0) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | block1:4Om+2Y:F_{2^12}
4Om+St(coup)                 | F_{2^12} | m=  3 r=  17 | n=  0 s=  0 v=  0 B=  0 N=  0 t= 0(tE= 0) h*= 1 d=  1 nu= 0 | K2=  0 dT=  0(K=0,D=  0) rk(0,0,0) dB(W= 0,H= 0,psi= 0) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | block1:4Om+St:F_{2^12}
4Om+HK(coup)                 | F_{2^12} | m=  4 r=  21 | n=  1 s=  0 v=  1 B=  0 N=  1 t= 0(tE= 0) h*= 0 d=  1 nu= 0 | K2=  0 dT=  0(K=0,D=  0) rk(0,0,0) dB(W= 0,H= 0,psi= 0) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | block1:4Om+HK:F_{2^12}
4Om+HK+Y(coup)               | F_{2^12} | m=  5 r=  27 | n=  1 s=  0 v=  1 B=  0 N=  1 t= 0(tE= 0) h*= 0 d=  1 nu= 0 | K2=  0 dT=  0(K=0,D=  0) rk(0,0,0) dB(W= 0,H= 0,psi= 0) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | block1:4Om+HK+Y:F_{2^12}
4Om+2HK(coup)                | F_{2^12} | m=  7 r=  36 | n=  2 s=  0 v=  2 B=  0 N=  2 t= 0(tE= 0) h*= 0 d=  1 nu= 0 | K2=  0 dT=  0(K=0,D=  0) rk(0,0,0) dB(W= 0,H= 0,psi= 0) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | block1:4Om+2HK:F_{2^12}
4Om+3HK(coup)                | F_{2^12} | m= 10 r=  51 | n=  3 s=  0 v=  3 B=  0 N=  3 t= 0(tE= 0) h*= 0 d=  1 nu= 0 | K2=  0 dT=  0(K=0,D=  0) rk(0,0,0) dB(W= 0,H= 0,psi= 0) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | block1:4Om+3HK:F_{2^12}
4Om+2Y                       | F_{2^16} | m=  3 r=  18 | n=  0 s=  0 v=  0 B=  0 N=  0 t= 0(tE= 0) h*= 0 d=  1 nu= 0 | K2=  0 dT=  0(K=0,D=  0) rk(0,0,0) dB(W= 0,H= 0,psi= 0) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | block1:4Om+2Y:F_{2^16}
4Om+St(coup)                 | F_{2^16} | m=  3 r=  17 | n=  0 s=  0 v=  0 B=  0 N=  0 t= 0(tE= 0) h*= 1 d=  1 nu= 0 | K2=  0 dT=  0(K=0,D=  0) rk(0,0,0) dB(W= 0,H= 0,psi= 0) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | block1:4Om+St:F_{2^16}
4Om+HK(coup)                 | F_{2^16} | m=  4 r=  21 | n=  1 s=  0 v=  1 B=  0 N=  1 t= 0(tE= 0) h*= 0 d=  1 nu= 0 | K2=  0 dT=  0(K=0,D=  0) rk(0,0,0) dB(W= 0,H= 0,psi= 0) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | block1:4Om+HK:F_{2^16}
4Om+HK+Y(coup)               | F_{2^16} | m=  5 r=  27 | n=  1 s=  0 v=  1 B=  0 N=  1 t= 0(tE= 0) h*= 0 d=  1 nu= 0 | K2=  0 dT=  0(K=0,D=  0) rk(0,0,0) dB(W= 0,H= 0,psi= 0) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | block1:4Om+HK+Y:F_{2^16}
4Om+2HK(coup)                | F_{2^16} | m=  7 r=  36 | n=  2 s=  0 v=  2 B=  0 N=  2 t= 0(tE= 0) h*= 0 d=  1 nu= 0 | K2=  0 dT=  0(K=0,D=  0) rk(0,0,0) dB(W= 0,H= 0,psi= 0) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | block1:4Om+2HK:F_{2^16}
4Om+3HK(coup)                | F_{2^16} | m= 10 r=  51 | n=  3 s=  0 v=  3 B=  0 N=  3 t= 0(tE= 0) h*= 0 d=  1 nu= 0 | K2=  0 dT=  0(K=0,D=  0) rk(0,0,0) dB(W= 0,H= 0,psi= 0) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | block1:4Om+3HK:F_{2^16}
4Om+2Y                       | F_10007  | m=  3 r=  18 | n=  0 s=  0 v=  0 B=  0 N=  0 t= 0(tE= 0) h*= 0 d=  1 nu= 0 | K2=  0 dT=  0(K=0,D=  0) rk(0,0,0) dB(W= 0,H= 0,psi= 0) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | block1:4Om+2Y:F_10007
4Om+St(coup)                 | F_10007  | m=  3 r=  17 | n=  0 s=  0 v=  0 B=  0 N=  0 t= 0(tE= 0) h*= 1 d=  1 nu= 0 | K2=  0 dT=  0(K=0,D=  0) rk(0,0,0) dB(W= 0,H= 0,psi= 0) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | block1:4Om+St:F_10007
4Om+HK(coup)                 | F_10007  | m=  4 r=  21 | n=  0 s=  0 v=  0 B=  0 N=  0 t= 0(tE= 0) h*= 3 d=  1 nu= 0 | K2=  0 dT=  0(K=0,D=  0) rk(0,0,0) dB(W= 0,H= 0,psi= 0) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | block1:4Om+HK:F_10007
4Om+HK+Y(coup)               | F_10007  | m=  5 r=  27 | n=  0 s=  0 v=  0 B=  0 N=  0 t= 0(tE= 0) h*= 3 d=  1 nu= 0 | K2=  0 dT=  0(K=0,D=  0) rk(0,0,0) dB(W= 0,H= 0,psi= 0) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | block1:4Om+HK+Y:F_10007
4Om+2HK(coup)                | F_10007  | m=  7 r=  36 | n=  0 s=  0 v=  0 B=  0 N=  0 t= 0(tE= 0) h*= 6 d=  1 nu= 0 | K2=  0 dT=  0(K=0,D=  0) rk(0,0,0) dB(W= 0,H= 0,psi= 0) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | block1:4Om+2HK:F_10007
4Om+3HK(coup)                | F_10007  | m= 10 r=  51 | n=  0 s=  0 v=  0 B=  0 N=  0 t= 0(tE= 0) h*= 9 d=  1 nu= 0 | K2=  0 dT=  0(K=0,D=  0) rk(0,0,0) dB(W= 0,H= 0,psi= 0) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | block1:4Om+3HK:F_10007

==============================================================================================================================================================================================
COMPUTE BLOCK 1 / PART 3: KURZVERFAHREN ACTIVE FAMILIES & B>0, N>=2 COMBINATIONS (CHAR 2 vs ODD CHAR)
==============================================================================================================================================================================================
SPREAD_3Om6Y(nSt=4)          | F_{2^12} | m= 10 r=  59 | n=  0 s=  0 v=  0 B=  0 N=  0 t= 0(tE= 0) h*= 1 d=  5 nu= 0 | K2=  0 dT=  0(K=0,D=  0) rk(0,0,0) dB(W= 0,H= 0,psi= 0) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | block1:spread3Om6Y:F_{2^12}
Active_3Om6Y_Comp            | F_{2^12} | m=  8 r=  87 | n=  1 s=  0 v=  1 B=  1 N=  0 t= 0(tE= 0) h*= 0 d= 20 nu= 1 | K2=  0 dT=  0(K=0,D=  0) rk(0,0,0) dB(W= 0,H= 0,psi= 0) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | block1:active3Om6Y:F_{2^12}
Active(3,2,15)               | F_{2^12} | m= 15 r= 151 | n=  1 s=  0 v=  1 B=  1 N=  0 t= 0(tE= 0) h*= 0 d= 32 nu= 1 | K2=  0 dT=  0(K=0,D=  0) rk(0,0,0) dB(W= 0,H= 0,psi= 0) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | block1:Active15:F_{2^12}
Active_FP5_grad1             | F_{2^12} | m= 22 r= 193 | n=  1 s=  0 v=  1 B=  1 N=  0 t= 0(tE= 0) h*= 0 d= 57 nu= 1 | K2=  0 dT=  0(K=0,D=  0) rk(0,0,0) dB(W= 0,H= 0,psi= 0) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | block1:ActiveGrad1:F_{2^12}
Active_3Om6Y + 2HK           | F_{2^12} | m= 14 r= 117 | n=  3 s=  0 v=  3 B=  1 N=  2 t= 0(tE= 0) h*= 0 d= 20 nu= 1 | K2=  0 dT=  0(K=0,D=  0) rk(0,0,0) dB(W= 0,H= 0,psi= 0) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | block1:Act3Om6Y+2HK:F_{2^12}
Active_3Om6Y + 3HK           | F_{2^12} | m= 17 r= 132 | n=  4 s=  0 v=  4 B=  1 N=  3 t= 0(tE= 0) h*= 0 d= 20 nu= 1 | K2=  0 dT=  0(K=0,D=  0) rk(0,0,0) dB(W= 0,H= 0,psi= 0) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | block1:Act3Om6Y+3HK:F_{2^12}
SPREAD_3Om6Y(nSt=4)          | F_10007  | m= 10 r=  59 | n=  0 s=  0 v=  0 B=  0 N=  0 t= 0(tE= 0) h*= 1 d=  5 nu= 0 | K2=  0 dT=  0(K=0,D=  0) rk(0,0,0) dB(W= 0,H= 0,psi= 0) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | block1:spread3Om6Y:F_10007
Active_3Om6Y_Comp            | F_10007  | m=  8 r=  87 | n=  1 s=  0 v=  1 B=  1 N=  0 t= 0(tE= 0) h*= 0 d= 20 nu= 1 | K2=  0 dT=  0(K=0,D=  0) rk(0,0,0) dB(W= 0,H= 0,psi= 0) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | block1:active3Om6Y:F_10007
Active(3,2,15)               | F_10007  | m= 15 r= 151 | n=  1 s=  0 v=  1 B=  1 N=  0 t= 0(tE= 0) h*= 0 d= 32 nu= 1 | K2=  0 dT=  0(K=0,D=  0) rk(0,0,0) dB(W= 0,H= 0,psi= 0) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | block1:Active15:F_10007
Active_FP5_grad1             | F_10007  | m= 22 r= 193 | n=  1 s=  0 v=  1 B=  1 N=  0 t= 0(tE= 0) h*= 0 d= 57 nu= 1 | K2=  0 dT=  0(K=0,D=  0) rk(0,0,0) dB(W= 0,H= 0,psi= 0) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | block1:ActiveGrad1:F_10007
Active_3Om6Y + 2HK           | F_10007  | m= 14 r= 117 | n=  1 s=  0 v=  1 B=  1 N=  0 t= 0(tE= 0) h*= 6 d= 20 nu= 1 | K2=  0 dT=  0(K=0,D=  0) rk(0,0,0) dB(W= 0,H= 0,psi= 0) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | block1:Act3Om6Y+2HK:F_10007
Active_3Om6Y + 3HK           | F_10007  | m= 17 r= 132 | n=  1 s=  0 v=  1 B=  1 N=  0 t= 0(tE= 0) h*= 9 d= 20 nu= 1 | K2=  0 dT=  0(K=0,D=  0) rk(0,0,0) dB(W= 0,H= 0,psi= 0) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | block1:Act3Om6Y+3HK:F_10007
ApolarSwap C12+dY0           | F_10007  | m=  4 r=  29 | n=  1 s=  0 v=  1 B=  1 N=  0 t= 0(tE= 0) h*= 0 d=  6 nu= 0 | K2=  0 dT=  0(K=0,D=  0) rk(0,0,0) dB(W= 0,H= 0,psi= 0) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | tlambda:ApolarSwap_C12_rk1_6+3step:F_10007

==============================================================================================================================================================================================
BLOCK 1 SUMMARY: total=52, any_ineq_viol=0, elapsed=7.72s
  max dim_K2 = 0, max delta_T = 0, cases with (B>0, N>=2): 2
    ('Active_3Om6Y + 2HK', 'F_{2^12}', 1, 2, 0, 0)
    ('Active_3Om6Y + 3HK', 'F_{2^12}', 1, 3, 0, 0)
```

### A.2 Rechenblock 2: `python3 -I -B erkundung/char2-allgemein/antigravity-diagonalkern-block2-polynommodul.py`

```text
==============================================================================================================================================================================================
COMPUTE BLOCK 2 / PART 1: ODD-DEGREE HOMOGENEOUS POLYNOMIAL MODULES PolyD(D)
==============================================================================================================================================================================================
PolyD1(20+20)                | F_{2^12} | m=  3 r=  40 | n=  1 s=  0 v=  1 B=  0 N=  1 t= 0(tE= 0) h*= 0 d=  6 nu= 0 | K2=  0 dT=  0(K=0,D=  0) rk(0,0,0) dB(W= 0,H= 0,psi= 0) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | block2:PolyD1:20+20:s42:F_{2^12} (0.0s)
PolyD1(20+20)                | F_{2^16} | m=  3 r=  40 | n=  1 s=  0 v=  1 B=  0 N=  1 t= 0(tE= 0) h*= 0 d=  6 nu= 0 | K2=  0 dT=  0(K=0,D=  0) rk(0,0,0) dB(W= 0,H= 0,psi= 0) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | block2:PolyD1:20+20:s42:F_{2^16} (0.0s)
PolyD3(100+100)              | F_{2^12} | m= 20 r= 200 | n=  9 s=  3 v=  6 B=  3 N=  6 t= 1(tE= 0) h*= 0 d= 36 nu= 0 | K2=  3 dT=  3(K=0,D=  3) rk(0,3,0) dB(W= 2,H= 2,psi= 2) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | block2:PolyD3:100+100:s42:F_{2^12} (3.1s)
    detail: g=104 d=36(Om=36,Y=0) e=169 qY=0 EE_Om=0 null_W_alt=3 kerD=3 koszG=0 e0z=1 e1z=1 e2z=1 k35a=True ratio(dT/N=0.500, dT/(2v+h*)=0.250)
PolyD3(100+100)              | F_{2^16} | m= 20 r= 200 | n=  9 s=  3 v=  6 B=  3 N=  6 t= 1(tE= 0) h*= 0 d= 36 nu= 0 | K2=  3 dT=  3(K=0,D=  3) rk(0,3,0) dB(W= 2,H= 2,psi= 2) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | block2:PolyD3:100+100:s42:F_{2^16} (5.5s)
    detail: g=104 d=36(Om=36,Y=0) e=169 qY=0 EE_Om=0 null_W_alt=3 kerD=3 koszG=0 e0z=1 e1z=1 e2z=1 k35a=True ratio(dT/N=0.500, dT/(2v+h*)=0.250)
PolyD3(100+100)              | F_10007  | m= 20 r= 200 | n=  6 s=  3 v=  3 B=  6 N=  0 t= 0(tE= 0) h*= 0 d= 45 nu= 0 | K2=  0 dT=  0(K=0,D=  0) rk(0,0,0) dB(W= 0,H= 0,psi= 0) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | block2:PolyD3:100+100:s42:F_10007 (3.8s)
PolyD3(80+80) min-r          | F_{2^12} | m= 20 r= 160 | n=  9 s=  3 v=  6 B=  3 N=  6 t= 1(tE= 0) h*= 0 d= 36 nu= 0 | K2=  3 dT=  3(K=0,D=  3) rk(0,3,0) dB(W= 2,H= 2,psi= 2) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | block2:PolyD3:80+80:s42:F_{2^12} (2.8s)
    detail: g=64 d=36(Om=36,Y=0) e=89 qY=0 EE_Om=0 null_W_alt=3 kerD=3 koszG=0 e0z=1 e1z=1 e2z=1 k35a=True ratio(dT/N=0.500, dT/(2v+h*)=0.250)
PolyD5(240+240)              | F_{2^12} | m= 54 r= 480 | n= 18 s=  1 v= 17 B=  3 N= 15 t= 0(tE= 0) h*= 0 d=109 nu= 0 | K2=  2 dT=  2(K=0,D=  2) rk(0,0,2) dB(W= 0,H= 0,psi= 0) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | block2:PolyD5:240+240:s42:F_{2^12} (61.7s)
    detail: g=209 d=109(Om=109,Y=0) e=330 qY=0 EE_Om=0 null_W_alt=2 kerD=2 koszG=0 e0z=0 e1z=0 e2z=0 k35a=True ratio(dT/N=0.133, dT/(2v+h*)=0.059)

==============================================================================================================================================================================================
COMPUTE BLOCK 2 / PART 2: ALTERNATING-PHI BI-DEGREE FAMILY AltS(a, b) IN CHAR 2
==============================================================================================================================================================================================
AltS(0,0)                    | F_{2^12} | m= 20 r= 200 | n=  9 s=  3 v=  6 B=  3 N=  6 t= 1(tE= 0) h*= 0 d= 36 nu= 0 | K2=  3 dT=  3(K=0,D=  3) rk(0,3,0) dB(W= 2,H= 2,psi= 2) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | block2:AltS(0,0):100+100:s42:F_{2^12} (3.3s)
    detail: g=104 d=36(Om=36,Y=0) e=169 qY=0 EE_Om=0 null_W_alt=3 kerD=3 koszG=0 e0z=1 e1z=1 e2z=1 k35a=True ratio(dT/N=0.500, dT/(2v+h*)=0.250)
AltS(0,0)                    | F_{2^16} | m= 20 r= 200 | n=  9 s=  3 v=  6 B=  3 N=  6 t= 1(tE= 0) h*= 0 d= 36 nu= 0 | K2=  3 dT=  3(K=0,D=  3) rk(0,3,0) dB(W= 2,H= 2,psi= 2) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | block2:AltS(0,0):100+100:s42:F_{2^16} (5.2s)
    detail: g=104 d=36(Om=36,Y=0) e=169 qY=0 EE_Om=0 null_W_alt=3 kerD=3 koszG=0 e0z=1 e1z=1 e2z=1 k35a=True ratio(dT/N=0.500, dT/(2v+h*)=0.250)
AltS(1,0)                    | F_{2^12} | m= 51 r= 420 | n= 24 s=  9 v= 15 B=  9 N= 15 t= 3(tE= 0) h*= 0 d= 90 nu= 0 | K2=  9 dT=  9(K=0,D=  9) rk(0,3,6) dB(W= 6,H= 6,psi= 6) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | block2:AltS(1,0):210+210:s42:F_{2^12} (50.2s)
    detail: g=177 d=90(Om=90,Y=0) e=252 qY=0 EE_Om=0 null_W_alt=9 kerD=9 koszG=0 e0z=3 e1z=3 e2z=3 k35a=True ratio(dT/N=0.600, dT/(2v+h*)=0.300)
AltS(1,0)                    | F_{2^16} | m= 51 r= 420 | n= 24 s=  9 v= 15 B=  9 N= 15 t= 3(tE= 0) h*= 0 d= 90 nu= 0 | K2=  9 dT=  9(K=0,D=  9) rk(0,3,6) dB(W= 6,H= 6,psi= 6) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | block2:AltS(1,0):210+210:s42:F_{2^16} (87.3s)
    detail: g=177 d=90(Om=90,Y=0) e=252 qY=0 EE_Om=0 null_W_alt=9 kerD=9 koszG=0 e0z=3 e1z=3 e2z=3 k35a=True ratio(dT/N=0.600, dT/(2v+h*)=0.300)
AltS_2(even) full            | F_{2^12} | m= 69 r= 560 | n= 30 s=  9 v= 21 B=  9 N= 21 t= 3(tE= 0) h*= 0 d=126 nu= 0 | K2=  9 dT=  9(K=0,D=  9) rk(0,3,6) dB(W= 6,H= 6,psi= 6) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | block2:AltS2full:280+280:s42:F_{2^12} (155.8s)
    detail: g=227 d=126(Om=126,Y=0) e=322 qY=0 EE_Om=0 null_W_alt=9 kerD=9 koszG=0 e0z=3 e1z=3 e2z=3 k35a=True ratio(dT/N=0.429, dT/(2v+h*)=0.214)

==============================================================================================================================================================================================
COMPUTE BLOCK 2 / PART 3: DIRECT SUMS & COUPLINGS WITH PolyD3 IN CHAR 2
==============================================================================================================================================================================================
PolyD3 + HK                  | F_{2^12} | m= 23 r= 215 | n= 10 s=  3 v=  7 B=  3 N=  7 t= 1(tE= 0) h*= 0 d= 36 nu= 0 | K2=  3 dT=  3(K=0,D=  3) rk(0,3,0) dB(W= 2,H= 2,psi= 2) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | block2:PolyD3+HK:F_{2^12} (4.7s)
    detail: g=104 d=36(Om=36,Y=0) e=170 qY=0 EE_Om=0 null_W_alt=3 kerD=3 koszG=0 e0z=1 e1z=1 e2z=1 k35a=True ratio(dT/N=0.429, dT/(2v+h*)=0.214)
PolyD3 + 4Om+2Y              | F_{2^12} | m= 23 r= 218 | n=  9 s=  3 v=  6 B=  3 N=  6 t= 1(tE= 0) h*= 0 d= 37 nu= 0 | K2=  3 dT=  3(K=0,D=  3) rk(0,3,0) dB(W= 2,H= 2,psi= 2) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | block2:PolyD3+4Om2Y:F_{2^12} (5.3s)
    detail: g=104 d=37(Om=37,Y=0) e=177 qY=0 EE_Om=0 null_W_alt=3 kerD=3 koszG=0 e0z=1 e1z=1 e2z=1 k35a=True ratio(dT/N=0.500, dT/(2v+h*)=0.250)
PolyD3 + PolyD3 (2x)         | F_{2^12} | m= 40 r= 400 | n= 18 s=  6 v= 12 B=  6 N= 12 t= 2(tE= 0) h*= 0 d= 72 nu= 0 | K2=  6 dT=  6(K=0,D=  6) rk(0,6,0) dB(W= 4,H= 4,psi= 4) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | block2:2xPolyD3:s42+s99:F_{2^12} (12.4s)
    detail: g=208 d=72(Om=72,Y=0) e=338 qY=0 EE_Om=0 null_W_alt=6 kerD=6 koszG=0 e0z=2 e1z=2 e2z=2 k35a=True ratio(dT/N=0.500, dT/(2v+h*)=0.250)

==============================================================================================================================================================================================
COMPUTE BLOCK 2 / PART 4: ODD-CHARACTERISTIC CRITICAL-REGIME CONTROLS (F_10007)
==============================================================================================================================================================================================
EvenDeg2_Sym                 | F_{2^12} | m= 12 r= 160 | n=  3 s=  1 v=  2 B=  2 N=  1 t= 0(tE= 0) h*= 0 d= 28 nu= 3 | K2=  0 dT=  0(K=0,D=  0) rk(0,0,0) dB(W= 0,H= 0,psi= 0) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | block2:EvenDeg2:80+80:s42:F_{2^12} (1.6s)
EvenDeg2_Sym                 | F_10007  | m= 12 r= 160 | n=  3 s=  1 v=  2 B=  2 N=  1 t= 0(tE= 0) h*= 0 d= 28 nu= 3 | K2=  0 dT=  0(K=0,D=  0) rk(0,0,0) dB(W= 0,H= 0,psi= 0) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | block2:EvenDeg2:80+80:s42:F_10007 (1.7s)
OddQuadS1 (crit ctrl)        | F_10007  | m= 29 r= 300 | n= 12 s=  3 v=  9 B=  3 N=  9 t= 0(tE= 0) h*= 0 d= 54 nu= 3 | K2=  3 dT=  0(K=0,D=  0) rk(0,0,0) dB(W= 0,H= 0,psi= 0) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | block2:OddQuadS1:150+150:s42:F_10007 (22.3s)
    detail: g=159 d=54(Om=54,Y=0) e=264 qY=6 EE_Om=0 null_W_alt=0 kerD=0 koszG=0 e0z=0 e1z=0 e2z=0 k35a=True ratio(dT/N=0.000, dT/(2v+h*)=0.000)

==============================================================================================================================================================================================
BLOCK 2 SUMMARY: total=18, ineq_viols=0, ctrl_bad=0, elapsed=513.19s
  Critical-regime (B>0, N>=2, K2>0) cases: 13
    ('PolyD3(100+100)', 'F_{2^12}', 3, 6, 3, 3, 3, 2)
    ('PolyD3(100+100)', 'F_{2^16}', 3, 6, 3, 3, 3, 2)
    ('PolyD3(80+80) min-r', 'F_{2^12}', 3, 6, 3, 3, 3, 2)
    ('PolyD5(240+240)', 'F_{2^12}', 3, 15, 1, 2, 2, 0)
    ('AltS(0,0)', 'F_{2^12}', 3, 6, 3, 3, 3, 2)
    ('AltS(0,0)', 'F_{2^16}', 3, 6, 3, 3, 3, 2)
    ('AltS(1,0)', 'F_{2^12}', 9, 15, 9, 9, 9, 6)
    ('AltS(1,0)', 'F_{2^16}', 9, 15, 9, 9, 9, 6)
    ('AltS_2(even) full', 'F_{2^12}', 9, 21, 9, 9, 9, 6)
    ('PolyD3 + HK', 'F_{2^12}', 3, 7, 3, 3, 3, 2)
    ('PolyD3 + 4Om+2Y', 'F_{2^12}', 3, 6, 3, 3, 3, 2)
    ('PolyD3 + PolyD3 (2x)', 'F_{2^12}', 6, 12, 6, 6, 6, 4)
    ('OddQuadS1 (crit ctrl)', 'F_10007', 3, 9, 3, 3, 0, 0)
```

### A.3 Rechenblock 3: `python3 -I -B erkundung/char2-allgemein/antigravity-diagonalkern-block3-grenzsuche.py`

```text
==============================================================================================================================================================================================
COMPUTE BLOCK 3 / PART 1: SCALING AltS(a, b) TO (2, 0) IN F_{2^12}
==============================================================================================================================================================================================
  Built & solved AltS(2,0) (m=96, r=820) in 85.9s
AltS(2,0)                    | F_{2^12} | m= 96 r= 820 | n= 46 s= 18 v= 28 B= 18 N= 28 t= 6(tE= 0) h*= 0 d=168 nu= 0 | K2= 18 dT= 18(K=0,D= 18) rk(0,6,12) dB(W=12,H=12,psi=12) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | block3:AltS(2,0):410+410:s42:F_{2^12} (224.4s)
    detail: g=364 d=168(Om=168,Y=0) e=534 qY=0 EE_Om=0 null_W_alt=18 kerD=18 koszG=0 e0z=6 e1z=6 e2z=6 k35a=True ratio(dT/N=0.643, dT/(2v+h*)=0.321)

  Exact closed-form scaling table for AltS(a, b) (empirically verified on (0,0), (1,0), (2,0)):
    (a,b) |     m   N=v     t   B=s dT=3t dB=2t |    dT/N dT/(2v) |  dT>N? dT>2v?
   (0, 0) |    20     6     1     3     3     2 |  0.5000  0.2500 |     no     no
   (1, 0) |    51    15     3     9     9     6 |  0.6000  0.3000 |     no     no
   (2, 0) |    96    28     6    18    18    12 |  0.6429  0.3214 |     no     no
   (1, 1) |   126    36     9    27    27    18 |  0.7500  0.3750 |     no     no
   (2, 1) |   234    66    18    54    54    36 |  0.8182  0.4091 |     no     no
   (2, 2) |   432   120    36   108   108    72 |  0.9000  0.4500 |     no     no
   (3, 2) |   690   190    60   180   180   120 |  0.9474  0.4737 |     no     no
   (3, 3) |  1100   300   100   300   300   200 |  1.0000  0.5000 |     no     no
   (4, 3) |  1605   435   150   450   450   300 |  1.0345  0.5172 |    YES     no
   (4, 4) |  2340   630   225   675   675   450 |  1.0714  0.5357 |    YES     no

==============================================================================================================================================================================================
COMPUTE BLOCK 3 / PART 2: EXACT MINIMAL-RANK PRUNING & GAMMA-SPACE PERTURBATION ON PolyD3
==============================================================================================================================================================================================
  PolyD3(100+100): m=20, r=200, exact rank(M_AB) = 156
  Pruned:Om-first (min Y)      | F_{2^12} | m= 20 r= 156 | n=  9 s=  3 v=  6 B=  3 N=  6 t= 1(tE= 0) h*= 0 d= 36 nu= 0 | K2=  3 dT=  3(K=0,D=  3) rk(0,3,0) dB(W= 2,H= 2,psi= 2) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | Om=100 Y=56 g=60 e=81
  Pruned:Y-first (min Om)      | F_{2^12} | m= 20 r= 156 | n=  9 s=  3 v=  6 B=  3 N=  6 t= 1(tE= 0) h*= 0 d= 36 nu= 0 | K2=  3 dT=  3(K=0,D=  3) rk(0,3,0) dB(W= 2,H= 2,psi= 2) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | Om=56 Y=100 g=60 e=81
  Pruned:Shuffled (s=77)       | F_{2^12} | m= 20 r= 156 | n=  9 s=  3 v=  6 B=  3 N=  6 t= 1(tE= 0) h*= 0 d= 36 nu= 0 | K2=  3 dT=  3(K=0,D=  3) rk(0,3,0) dB(W= 2,H= 2,psi= 2) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | Om=83 Y=73 g=60 e=81
  Affine gamma perturbations on PolyD3(85+85) (ker_dim=14, 5 trials): observed (d,g,e,dT) = [(36, 74, 109, 3)]

==============================================================================================================================================================================================
BLOCK 3 SUMMARY: AltS(2,0) m=96 r=820 n=46 s=18 v=28 B=18 N=28 dT=18 dB_H=12 ctrl=1, elapsed=332.83s
```

### A.4 Rechenblock 4: `python3 -I -B erkundung/char2-allgemein/antigravity-diagonalkern-block4-audits.py`

```text
==============================================================================================================================================================================================
COMPUTE BLOCK 4 / PART 1: EXACT DIAGONAL TRIPLE-RANK AUDIT (BASIS, 100 RANDOM COMBOS, EXHAUSTIVE P^1)
==============================================================================================================================================================================================
  TripleAudit PolyD3           | dim D_*= 3 | basis_rk=(0,3,0) | rand100_rk=(0,100,0)
  TripleAudit PolyD5           | dim D_*= 2 | basis_rk=(0,0,2) | rand100_rk=(0,0,100) | exhaustive P^1(D_*) (4097 pts): rk1=0, rk2=3, rk3=4094
  TripleAudit AltS(1,0)        | dim D_*= 9 | basis_rk=(0,3,6) | rand100_rk=(0,0,100)

==============================================================================================================================================================================================
COMPUTE BLOCK 4 / PART 2: EXACT SPLIT/FLIP PERTURBATIONS ON PolyD3(80+80)
==============================================================================================================================================================================================
  PolyD3 + split/flip(Om0)     | F_{2^12} | m= 20 r= 161 | n=  9 s=  3 v=  6 B=  3 N=  6 t= 1(tE= 0) h*= 0 d= 36 nu= 0 | K2=  3 dT=  3(K=0,D=  3) rk(0,3,0) dB(W= 2,H= 2,psi= 2) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | g=65 e=91
  PolyD3 + split/flip(Y0)      | F_{2^12} | m= 20 r= 161 | n=  9 s=  3 v=  6 B=  3 N=  6 t= 1(tE= 0) h*= 0 d= 36 nu= 0 | K2=  3 dT=  3(K=0,D=  3) rk(0,3,0) dB(W= 2,H= 2,psi= 2) | [2v=1,hv=1,N=1,d=1,2vh=1] ctrl=1 | g=65 e=91

==============================================================================================================================================================================================
COMPUTE BLOCK 4 / PART 3: REPRODUCIBLE BRENT-OBSTRUCTION AUDIT (F_{2^12})
==============================================================================================================================================================================================
  Obstruction 1 [PolyD3 pure-Omega, r_Y=0]      : m=20 r=220 rows=240 left_null=120 bad= 36
  Obstruction 2 [Full S_2 non-alt, D_ij|_Y=0]   : m=75 r=640 rows=900 left_null=371 bad= 18
  Obstruction 3 [Alt-2Quad conic, d=2]          : m=48 r=440 rows=576 left_null=339 bad=125
  Obstruction 4 [Alt-4Pts, d=2]                 : m=45 r=420 rows=540 left_null=444 bad=218

==============================================================================================================================================================================================
BLOCK 4 SUMMARY: completed cleanly in 336.57s
```
