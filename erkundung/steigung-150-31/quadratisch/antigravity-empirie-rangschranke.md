Außerhalb der Stufen, ungeprüft, kein Status.

# Empirie zur projizierten Rangschranke (9) und zur nächsten Koszul-Schicht an echten Bilinearverfahren

## 0. Rahmen, Leseliste und Kurzfassung

**übernommen (Quelle)** — Auftrag `erkundung/steigung-150-31/auftrag-antigravity-empirie-rangschranke.md` auf `Justus42/matmul-rank-n2m`, Zweig `main`. Gelesen wurden ausschließlich die im Auftrag genannten Dateien: `CLAUDE.md`, `erkundung/steigung-150-31/quadratisch/chatgpt-grenzanalyse-steigung.md` (§0, §1.5, §1.6, §3.1, §5, Anhang B), `erkundung/steigung-150-31/quadratisch/antigravity-rangschranke.md` (mit eingebetteten Skripten), `erkundung/steigung-150-31/quadratisch/chatgpt-8-rangschranke.md` (§A) und `erkundung/steigung-150-31/quadratisch/antigravity-gegenlesung-ecke.md` (Anhang C). Keine weiteren Dateien wurden geöffnet. Alle Rechnungen laufen mit reinem Python 3 (`python3 -I -B`, ohne Fremdbibliotheken) in exakter Arithmetik über $\mathbb{Q}(z)$ (Charakteristik $0$), $\mathbb{F}_5 / \mathbb{F}_{5^4}$, $\mathbb{F}_{10007}$, $\mathbb{F}_{1000000007}$ sowie in Charakteristik $2$ über $\mathbb{F}_{2^8} = \mathbb{F}_2[x]/(x^8+x^4+x^3+x+1)$ und $\mathbb{F}_{2^{12}} = \mathbb{F}_2[x]/(x^{12}+x^6+x^4+x+1)$.

**hergeleitet (Prosa)** — Gesamtergebnis über **163 vollständig Brent-, SC- und FE-geprüfte Bilinearverfahren** für $\langle 3, 2, m \rangle$ (108 im systematischen Testlauf `antigravity-empirie-testlauf.py` und 55 in der gezielten Suche `antigravity-empirie-suche-rangschranke.py`; davon 122 bei $\operatorname{char} \ne 2$ einschließlich 9 exakter $\mathbb{Q}(z)$-Läufe und 41 bei $\operatorname{char} = 2$):
1. **Keine Verletzung von (9), (9′) oder $t_\lambda \le d_\Omega / 4$ im reinen $d$-Stratum ($g = d_Y = 0$):** In sämtlichen 163 Verfahren — sowohl bei $2 \ne 0$ als auch bei $2 = 0$, einschließlich 18 echter Verfahren mit $t_\lambda > 0$ (16 mit $t_\lambda = 1$, 2 mit $t_\lambda = 2$) und 58 Verfahren im reinen $d$-Stratum (davon 20 mit $d_\Omega \ge 1$) — tritt **0-mal** eine Verletzung auf.
2. **Keine Verletzung der beiden neuen Koszul-Identitäten (Grenzanalyse §5.2), und exakte Verschärfung $k_2 \equiv 0$:** Sowohl $\dim HP_1 = 3v + i - h_1$ als auch $L = 6n - 8s + 3i + k_2 - h_2$ halten in allen 163 Verfahren mit $h_1, k_2, h_2 \ge 0$, einschließlich echter Polynomketten-Verfahren mit $n \in \{1, 2, 3, 6\}$, $s \in \{0, 1, 3\}$, $i \in \{0, 1\}$, $h_1 \in \{0, 1\}$ und $h_2 \in \{0, 3\}$. Zudem war $k_2$ in jedem einzelnen Testfall gleich $0$; eine elementare charakteristikfreie Rechnung aus den sechs Komponentengleichungen von $D_2 = 0$ zeigt, dass **$k_2 \equiv 0$ identisch** für jede Kette $I \subseteq W \subseteq H$ gilt (§3.2), sodass sich die zweite Identität unbedingt zu $L = 6n - 8s + 3i - h_2 = (n + 5v) - 3(s - i) - h_2$ verschärft.
3. **Keine Verletzung der Kontrollzeilen:** `DIM1`, `DIM2`, `DIM3`, `Q19`, `R43` (samt aller drei $\kappa$-Kappen), `(N0)` (samt $D_S = u + d_\Omega + q$), die Übereinstimmung von skaliertem und rohem $t_\lambda$ nach (6) sowie `L4`, $p \le t_\lambda$, `(7a)` und `(7b)` bestehen in allen 163 Verfahren ohne Ausnahme.
4. **Elementare Reichweitengrenze für (9) bei redundanten Verfahren:** Aus $\dim S \le 3m - \dim H_\lambda$ folgt $g \ge r - 6m + \dim H_\lambda \ge r - 6m + t_\lambda$ und damit automatisch $4t_\lambda \le 4d_Y + d + 3g$, sobald $r \ge \frac{19}{3}m$ (§2.2). Das erklärt, warum stark redundante $t_\lambda > 0$-Konstruktionen stets großen Überschuss in (9) aufweisen.
5. **Charakteristik-2-Befund an $\mathrm{HK}(3, 2, 3)$:** Die expliziten Hopcroft–Kerr-Formen aus Grenzanalyse Anhang B lösen die Brent-Gleichungen auch über $\mathbb{F}_2$ (geprüft über $\mathbb{F}_{2^8}$ und $\mathbb{F}_{2^{12}}$), verschieben dabei aber das Defektprofil bei unverändertem $x = 3, g = d = 0$ von $(n, v, e, h^*, L) = (0, 0, 0, 3, 0)$ (Charakteristik $0$ / ungerades $p$) nach $(1, 1, 1, 0, 6)$ (Charakteristik $2$).

**offen** — **Ausdrücklicher Vorbehalt zur Aussagekraft:** Die gesamte Testmenge besteht aus realisierbaren Bilinearverfahren nahe oder über der Yang-Schranke ($r \ge 5m$, bis $r \approx 10{,}1m$), nicht aus hypothetischen Kurzverfahren unterhalb von $\frac{39}{8}m$. Das Ausbleiben einer Verletzung stützt (9) und (9′) daher lediglich empirisch auf dem zugänglichen Bereich und stellt keinen Beweis dar. Insbesondere bleibt offen, ob im Sub-$\frac{39}{8}$-Kegel oder am atomaren Restprofil $(d, d_\Omega, d_Y, g) = (1, 1, 0, 0)$ bei $(m, r) = (10, 49)$ bzw. $(15, 73)$ ein echtes Verfahren mit $t_\lambda > 0$ existiert. Ebenso war $p = t_W = 0$ in allen 163 Verfahren (einschließlich aller 18 Verfahren mit $t_\lambda > 0$, da dort stets $\ker(u_\lambda|_{H_\lambda}) = 0$ galt).

---

## 1. Geltungsbereich von (9) laut den Quellen und Prüfaufbau

**übernommen (Quelle)** — **Für welche Verfahren ist (9) behauptet?** Die drei maßgeblichen Quellen formulieren (9) einheitlich als Kandidatenungleichung im **allgemeinen** bewegten SC/FE-Rahmen bei $2 \ne 0$, also für **alle** gültigen Bilinearzerlegungen von $\langle 3, 2, m \rangle$ beliebiger Länge $r$ (ohne Nullsummanden $\alpha_t = 0$) nach generischem konstantem Zeilenwechsel $G \in \mathrm{GL}_3$, generischer Scherung $A_i(z) = A_i + zB_i$, $q_z = q - zp_\beta$ und generischer konstanter Richtung $\lambda$:
- `chatgpt-8-rangschranke.md` (§A, §B, §C): „Rahmen: ein einziges skaliertes Verfahren über $F = F_0(z)$, nach geeigneter konstanter Erweiterung; FE, generische Scherung und generische, bezüglich $z$ konstante Richtung $\lambda$“; „Bedingungen an $t_\lambda$ oder $t_W$ müssen in einem gemeinsamen, zulässigen generischen Rahmen für jedes Verfahren gelten, um eine *allgemeine* Tensorrangschranke zu liefern.“
- `antigravity-rangschranke.md` (§0, §1, §3): Ausgangspunkt ist eine gültige Bilinearzerlegung beliebiger Länge $r$ ohne Nullsummanden bei $\operatorname{char} F_0 \ne 2$; entsprechend wird (9) in §3 auch direkt am nichtminimalen Verfahren $(m, r) = (15, 151)$ geprüft.
- `chatgpt-grenzanalyse-steigung.md` (§0, §1.6, §4.2, §5.1): In §1.6 wird (9) als „offen im allgemeinen Rahmen“ geführt; zugleich bemerkt §4.2 (dort für $d \ge \gamma n$, sinngemäß ebenso für (9)), dass für das Steigungsziel $r/m \ge 39/8$ logisch bereits eine Einschränkung auf hypothetische Kurzverfahren ($x < \frac{3}{8}m$) ausreichen würde.

**hergeleitet (Prosa)** — Unsere Empirie prüft daher **genau die allgemeine SC/FE-Klasse** (beliebige gültige Bilinearzerlegungen ohne Nullsummanden mit verifiziertem SC, FE und generischer Richtung $\lambda$) — sowohl an minimalen bzw. fast-minimalen Bausteinen ($r = 5m$ für HK und direkte Summen, $r = 5{,}5m$ für Strassen-Blöcke, $r = 5m + 1$ im reinen $d$-Stratum durch Splits) als auch an stark redundanten Verfahren (aktive $t_\lambda > 0$-Konstruktionen, zufällige Zerlegungen und Polynomketten mit $n, s, i > 0$). Jedes einzelne Verfahren durchläuft vor der Messung die vollständige exakte Brent-Prüfung $\sum_{t=0}^{r-1} \alpha_t[i_1, l_1]\,\beta_t[l_2, j_1]\,\gamma_t[i_2, j_2] = \delta_{l_1, l_2}\delta_{i_1, i_2}\delta_{j_1, j_2}$ für alle $36m^2$ Einträge sowie die explizite Prüfung von SC ($D_t \ne 0$ für alle $t$), $\Omega = \{t : \operatorname{rk}\alpha_t = 2\}$, $Y = \{t : \operatorname{rk}\alpha_t = 1\}$, FE (Faserkonstanz von $b_i$ auf $\Omega$ und Disjunktheit von $a(\Omega)$ und $a(Y)$) und der guten Richtung ($c_\lambda(t) \ne 0$ auf ganz $\Omega$, bei endlichen Körpern zusätzlich über eine zweite unabhängige Zufallsrichtung auf Generizität geprüft).

**hergeleitet (Prosa)** — **Präzisierung der berechneten Größen in `antigravity-empirie-core.py`:**
- *Grundgrößen:* $x = 5r - 24m$, $k = \dim K' = r - 3m$, $S = JP_1$, $g = k - \dim S$, $\rho_J = \dim Z = 3m - \dim S$, $C = K'' = K'P_1$, $d = \dim C - k - \rho_J$, $H = J_1$, $W = J_2$, $I = J_3$, $n = \dim H$, $s = \dim W$, $v = n - s$, $i = \dim I$, $h^* = \rho_J - 3n + s$, $e = 3k - \dim C - 3m + n$.
- *$\Omega$/$Y$- und projizierte Ränge:* $U = K' \cap F^\Omega$ ($u = \dim U$), $U_S = S \cap F^\Omega$ ($u_S = \dim U_S$), $M_\Omega = C \cap F^\Omega$, $d_\Omega = \dim M_\Omega - u - \rho_J$, $d_Y = \dim(C|_Y) - \dim(K'|_Y)$ (mit Kontrolle $d_\Omega + d_Y = d$), $q = \tau = |\Omega| - \dim M_\Omega = \dim((C + F^\Omega)/C)$, $t_\lambda = \dim((C + b_0 u_\lambda(H_\lambda))/C)$ mit Gegenprüfung gegen die Rohformel (6) $\dim((\mathcal{Q} + B_0 \Delta_\lambda \mathcal{F}_\lambda)/\mathcal{Q})$, sowie $p = t_W = \dim((C + b_0 W_\lambda)/C)$ für $W_\lambda = w_\lambda(\ker(u_\lambda|_{H_\lambda}))$.
- *Nächste Koszul-Schicht (Grenzanalyse §5.2):* Explizite Matrizen der Abbildungen $\Delta_1: W^3 \to \ker(H^3 \to HP_1)$ und $D_2: (W \otimes P_1)^3 \to K_2(H) \subseteq H \otimes P_2$ samt Prüfung von $\operatorname{im}\Delta_1 \subseteq \ker(H^3 \to HP_1)$, $\dim\ker\Delta_1 = i$, $\operatorname{im}D_2 \subseteq K_2(H)$, der linearen Unabhängigkeit und Kernzugehörigkeit der $s + 3i$ sichtbaren Koszul-Relationen sowie $h_1 = (3n - \dim HP_1) - \operatorname{rk}\Delta_1$, $L = \dim HP_2$, $k_2 = (9s - \operatorname{rk}D_2) - s - 3i$, $h_2 = (6n - L) - \operatorname{rk}D_2$.
- *Kontrollgrößen für Q19, R43 und (N0):* $\psi(h) = (\pi(h) + b_0 h)|_\Omega$ auf $H$, $\mathcal{B} = \psi(H)$ ($B = \dim\mathcal{B}$), $E = \ker(\psi|_H)$, $T = W \cap E$ ($t = \dim T$), $EE = \dim(u_1(E) + u_2(E))$, $R = \operatorname{rk}(u_\lambda|_E)$, $\nu = \operatorname{rk}(u_\lambda|_{H_\lambda}|_Y)$, $\kappa = \dim(\mathcal{B} + c_1 T + c_2 T) - \dim(c_1 T + c_2 T)$ (mit Kontrolle $\dim(c_1 T + c_2 T) = 2t$ und $B - 2t \le \kappa \le \min(B, B + EE - 2t)$), $D_S = \dim\{(f, w) \in S \times K' : w|_Y = b_0 f|_Y\}$ (mit Kontrolle $D_S = u + d_\Omega + q$) und $a''_S = \dim\{f \in S : b_0 f \in K'\}$.

---

## 2. Auswertung zu (9), (9′) und dem reinen $d$-Stratum

### 2.1 Gesamtbefund, engste Fälle und Verteilung von $t_\lambda$ und $d_\Omega$

**hergeleitet (Prosa)** — Über beide Rechenläufe hinweg (**163 Verfahren**: 108 in `antigravity-empirie-testlauf.py` und 55 in `antigravity-empirie-suche-rangschranke.py`) ergeben sich **0 Verletzungen** von (9), **0 Verletzungen** von (9′) und **0 Verletzungen** von $4t_\lambda \le d_\Omega$ im reinen $d$-Stratum ($g = d_Y = 0$). Dabei bezeichnet $S_9 = (4d_Y + d + 3g) - 4t_\lambda = (d_\Omega + 5d_Y + 3g) - 4t_\lambda$ den ganzzahligen Überschuss (Slack) von (9) und $S_{9'} = (3d + 10g + 15e + 4h^* + 2\nu) - 12(t_\lambda - d_Y)$ den Überschuss von (9′).

| Teilklasse | Anzahl | Verletzungen (9) / (9′) / rein-$d$ | Engster Slack $S_9$ | Engstes Beispiel |
|---|---:|---:|---:|---|
| Alle Verfahren gesamt | 163 | 0 / 0 / 0 | 0 | `HK(3,2,3)` ($\mathbb{Q}(z)$), `Strassen(3,2,m)` ($d=g=t_\lambda=0$) |
| Ungerade Char. / Char. $0$ | 122 | 0 / 0 / 0 | 0 | `HK(3,2,3)` ($\mathbb{Q}(z)$, $\mathbb{F}_{10007}$, $\mathbb{F}_{10^9+7}$) |
| Charakteristik $2$ ($\mathbb{F}_{2^8}, \mathbb{F}_{2^{12}}$) | 41 | 0 / 0 / 0 | 0 | `HK(3,2,3)`, `Strassen(3,2,m)` ($\mathbb{F}_{2^8}, \mathbb{F}_{2^{12}}$) |
| Reines $d$-Stratum ($g = d_Y = 0$), gesamt | 58 | 0 / 0 / 0 | 0 | `HK(3,2,3)` ($d_\Omega = 0$) |
| Reines $d$-Stratum mit $d_\Omega > 0$ | 20 | 0 / 0 / 0 | **1** | `HK(3,2,3) alpha-split Q(z)` ($d_\Omega=1, t_\lambda=0$, $0 \le 1$) |
| Alle Verfahren mit $d > 0$ | 125 | 0 / 0 / 0 | **1** | `HK(3,2,3) alpha-split Q(z)`, `HK + 1 beta-split`, `St2 + 1 alpha-split` |
| Alle Verfahren mit $t_\lambda > 0$ | 18 | 0 / 0 / 0 | **256** | `Active(3,2,15)` ($4t_\lambda = 4 \le 260$, Quotient $1/65$) |
| Verfahren mit $t_\lambda = 2$ | 2 | 0 / 0 / 0 | **512** | `Active(15)+Active(15)+GL` ($8 \le 520$, Quotient $1/65$) |

**hergeleitet (Prosa)** — **Verteilung von $t_\lambda$, $d_\Omega$, $q$ und $p = t_W$ in der Gesamtmenge (163 Verfahren):**
- **$t_\lambda$:** $t_\lambda = 0$ in **145** Fällen (89,0 %), $t_\lambda = 1$ in **16** Fällen (9,8 %: `Active(3,2,15)` über $\mathbb{F}_{5^4}$, $\mathbb{F}_{10007}$, $\mathbb{F}_{10^9+7}$, $\mathbb{F}_{2^{12}}$, GL-Transformationen, `sb=38/40`, direkte Summen mit HK/Strassen, sowie drei `Active deg2-H`-Konstruktionen mit Grad-2-Relation in $z$), $t_\lambda = 2$ in **2** Fällen (1,2 %: `Active multi-H K=2 (sb=74)` auf einem einzigen kollinearen Block und `Active(15)+Active(15)+GL` als direkte Summe).
- **$d_\Omega$:** Werte von $0$ bis $105$ treten auf — im Einzelnen (kombinierte Häufigkeiten über Testlauf + Suche):
  - $d_\Omega = 0$: **41** (ungestörte HK-, Strassen- und direkte Summen-Verfahren sowie reine $\gamma$-Splits);
  - $d_\Omega = 1$: **43** (einzelne $\alpha$-/$\beta$-Splits im reinen $d$-Stratum sowie Strassen/HK mit einem aufhebenden Paar);
  - $d_\Omega = 2$: **24**; $d_\Omega = 3$: **11**; $d_\Omega = 4$: **1**; $d_\Omega = 5$: **4**; $d_\Omega = 6$: **5**;
  - $d_\Omega \in \{9, 12, 15, 16, 20\}$: **8** (zufällige redundante Verfahren, kompakte aktive Blöcke, `PolyChain D=1`);
  - $d_\Omega = 23$: **13** (`Active(3,2,15)`-Familie); $d_\Omega = 24$: **3** (`Active FP5-Grad1`);
  - $d_\Omega \in \{37, 39, 42, 46, 105\}$: **10** (`Active deg2-H`, `PolyChain D=2-a2^2`, `Active K=2`, `PolyChain D=2`, `Active(15)^2`, `PolyChain D=3`).
- **$q = \tau$:** $q = 0$ in **101** Fällen, $q = 1$ in **46**, $q = 2$ in **10**, $q = 4$ in **2**, $q = 6$ in **2**, $q = 8$ in **1**, $q = 9$ in **1** (insbesondere gibt es echte Verfahren mit großem $q \in \{4, 6, 8\}$ und $t_\lambda = 0$ bei FP5 Grad 1 sowie $q = 9, t_\lambda = 1$ bei `Active deg2-H`).
- **$p = t_W$:** $p = 0$ in sämtlichen **163** Fällen (in allen 18 Verfahren mit $t_\lambda > 0$ ist $\dim H_\lambda = \varepsilon_\lambda \in \{1, 2\}$, sodass $\ker(u_\lambda|_{H_\lambda}) = 0$).

**hergeleitet (Prosa)** — **Invarianz unter zulässigen Basiswechseln $\mathrm{GL}_3 \times \mathrm{GL}_2 \times \mathrm{GL}_m$ und Rahmenwahl:** Sowohl über $\mathbb{Q}(z)$ (`HK(3,2,3)` unter zwei expliziten Basiswechseln) als auch in Teil A von `antigravity-empirie-suche-rangschranke.py` (je 5 unabhängige zufällige $\mathrm{GL}_3 \times \mathrm{GL}_2 \times \mathrm{GL}_m$-Transformationen und zufällige Rahmen $(G, z, \lambda)$ auf `HK(3,2,3)`, `Strassen(3,2,2)+1` und `Active(3,2,15)`) blieb das vollständige 20-Tupel aller gemessenen Größen **exakt invariant** (jeweils genau 1 eindeutiges Tupel über alle 5 Läufe). Auch unter direkter Summe addieren sich sämtliche Größen blockweise exakt (etwa $\mathrm{HK}^{\oplus k}$ mit $h^* = 3k, x = 3k$; $\mathrm{Active}(15)^{\oplus 2}$ mit $t_\lambda = 2, d_\Omega = 46, d_Y = 18, g = 128, L = 12$).

### 2.2 Warum stark redundante Verfahren (9) automatisch erfüllen und Beobachtungen an FP5 Grad 0 / Grad 1

**hergeleitet (Prosa)** — **Elementare Längenbarriere $r \ge \frac{19}{3}m \implies (9)$:** In jedem SC/FE-Rahmen gilt für eine Basis $(\lambda, \mu)$ von $F_0^2$
\[
  \dim(J + a_\lambda J) = 2m - \dim H_\lambda,
  \qquad
  \dim S = \dim(J + a_\lambda J + a_\mu J) \le 3m - \dim H_\lambda,
\]
und daher
\[
  g = (r - 3m) - \dim S \ge r - 6m + \dim H_\lambda.
\]
Wegen $t_\lambda \le \varepsilon_\lambda \le \dim H_\lambda \le m$ folgt daraus unmittelbar
\[
  4t_\lambda - (4d_Y + d + 3g)
  \le 4\dim H_\lambda - 3(r - 6m + \dim H_\lambda) - d - 4d_Y
  = \dim H_\lambda - 3(r - 6m) - d - 4d_Y.
\]
Sobald also $r \ge \frac{19}{3}m$ gilt (wegen $3(r - 6m) \ge m \ge \dim H_\lambda$), ist (9) **automatisch** charakteristikfrei erfüllt. Das erklärt quantitativ, warum kein stark redundantes Verfahren ($r > 6{,}33m$, darunter `Active(3,2,15)` mit $r/m = 151/15 \approx 10{,}07$ und die Polynomketten mit $r/m \approx 9{,}75\text{–}10$) ein Gegenbeispiel zu (9) liefern kann und warum jeder ernsthafte Gegenbeispielversuch im engen Bereich $r < \frac{19}{3}m$ bleiben muss.

**hergeleitet (Prosa)** — **Reines $d$-Stratum durch $\alpha$-/$\beta$-Splits und kollineare Splits:** Im Bereich $r \le 6m$ erzeugen $\alpha$- und $\beta$-Splits von `HK(3,2,3)` ($r = 15 \to 16, 17, 18$) und `Strassen(3,2,2)` ($r = 11 \to 12$) echte Verfahren im **reinen $d$-Stratum** ($g = d_Y = 0$, $d = d_\Omega \in \{1, 2, 3, 5\}$), einschließlich kollinearer $\alpha$-Splits in Teil B von `antigravity-empirie-suche-rangschranke.py` (`HK col-split (1x..3x)`, `HK^2 col-split (3x, 5x)`). In allen diesen Verfahren bleibt $n = \dim H_\lambda = 0$ und $q = t_\lambda = 0$, sodass $4t_\lambda = 0 < d_\Omega$ mit engstem Slack $S_9 = 1$ bei $d_\Omega = 1$ (auch exakt über $\mathbb{Q}(z)$ in `HK(3,2,3) alpha-split Q(z)`).

**hergeleitet (Prosa)** — **Vergleich von FP5 Grad 0 und FP5 Grad 1 bei aktiven Blöcken:**
- Bei **FP5 Grad 0** (Zeile 2 identisch null auf Block $B$) liefert ein einzelner kollinearer Block mit $K = 2$ unabhängigen $z$-linearen $H$-Relationen (`Active multi-H K=2 (sb=74)`, $m = 30, r = 302$) erstmals **$t_\lambda = t_{\rm all} = q = 2$** auf *einem* Block (ohne direkte Summe). Eine Grad-2-$z$-Relation (`Active deg2-H`, $s_{\rm block} \in \{58, 62, 65\}$) ergibt wachsendes $q \in \{2, 6, 9\}$ bei $t_\lambda = t_{\rm all} = 1$.
- Bei **FP5 Grad 1** ($\alpha_t = \begin{pmatrix} 0 & -a_t \\ a_t & 0 \\ \beta_t & \gamma_t \end{pmatrix}$ mit linkem Nullvektor $\rho(z) = (1, z, 0)^{\mathsf t}$) erzwingt die Identität $\alpha_t[0, 1] = -\alpha_t[1, 0]$ auf einem isolierten Block $B$ für jede Eingabespalte $j$ die Kollision der $(l_1 = 0, l_2 = 0)$-Gleichung auf Zeile 1 mit der $(l_1 = 1, l_2 = 0)$-Nullgleichung auf Zeile 0. Daher sind auf einem isolierten FP5-Grad-1-Block nur die Zeile-2-Ausgaben $(2, 2)$ und $(2, 5)$ lösbar (`Active FP5-Grad1 sb=35/37/39`); sie erzeugen echtes $q \in \{4, 6, 8\}$ bei $d_\Omega = 24, n = 1$, liefern wegen $A_1(z) p_j|_B \in C_B$ aber $t_{\rm all} = t_\lambda = 0$.

---

## 3. Auswertung zu den beiden Koszul-Identitäten (§5.2) und Kontrollzeilen

### 3.1 Empirische Prüfung der Koszul-Schicht an nichttrivialen Ketten ($n, s, i, h_1, h_2 > 0$)

**hergeleitet (Prosa)** — Da Standardbausteine wie $\mathrm{HK}(3, 2, 3)$ (bei $2 \ne 0$) und Strassen-Blöcke $n = s = i = 0$ haben, wurden in Block 6 von `antigravity-empirie-testlauf.py` zusätzlich echte Brent-Zerlegungen mit gezielt eingebetteten Polynomketten $P_{\le D}(a_1, a_2) f(z) \subseteq J_z$ (mit $\deg_z f = 1$) konstruiert und voll Brent-, SC- und FE-geprüft. Die folgende Tabelle sammelt sämtliche nichttrivialen ($n > 0$) Koszul-Profile aus beiden Skripten:

| Verfahren | Körper | $m$ | $r$ | $n$ | $s$ | $v$ | $i$ | $\dim HP_1$ | $h_1$ | $L = \dim HP_2$ | $k_2$ | $h_2$ | $3v+i-h_1$ | $6n-8s+3i+k_2-h_2$ |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `HK(3,2,3)` (Char 2) | $\mathbb{F}_{2^8}, \mathbb{F}_{2^{12}}$ | 3 | 15 | 1 | 0 | 1 | 0 | 3 | 0 | 6 | 0 | 0 | 3 | 6 |
| `HK + HK` (Char 2) | $\mathbb{F}_{2^{12}}$ | 6 | 30 | 2 | 0 | 2 | 0 | 6 | 0 | 12 | 0 | 0 | 6 | 12 |
| `Active(3,2,15)` | $\mathbb{F}_{5^4}, \mathbb{F}_{10007}, \mathbb{F}_{10^9+7}, \mathbb{F}_{2^{12}}$ | 15 | 151 | 1 | 0 | 1 | 0 | 3 | 0 | 6 | 0 | 0 | 3 | 6 |
| `Active multi-H K=2` | $\mathbb{F}_{10007}$ | 30 | 302 | 2 | 0 | 2 | 0 | 6 | 0 | 12 | 0 | 0 | 6 | 12 |
| `PolyChain D=1` | $\mathbb{F}_{10007}, \mathbb{F}_{2^{12}}$ | 6 | 60 | 1 | 0 | 1 | 0 | 3 | 0 | 6 | 0 | 0 | 3 | 6 |
| `PolyChain D=2-a2^2` | $\mathbb{F}_{10007}, \mathbb{F}_{2^{12}}$ | 15 | 150 | 2 | 0 | 2 | 0 | 5 | **1** | 9 | **0** | **3** | 5 | 9 |
| `PolyChain D=2` | $\mathbb{F}_{10007}, \mathbb{F}_{2^{12}}$ | 18 | 176 | 3 | **1** | 2 | 0 | 6 | 0 | 10 | **0** | 0 | 6 | 10 |
| `PolyChain D=3 (i=1)` | $\mathbb{F}_{10007}$ | 40 | 390 | **6** | **3** | **3** | **1** | **10** | 0 | **15** | **0** | 0 | **10** | **15** |

**hergeleitet (Prosa)** — Beide Identitäten aus Grenzanalyse §5.2 sind in allen 163 Verfahren exakt erfüllt, einschließlich der Fälle mit gleichzeitig $s > 0, i > 0$ (`PolyChain D=3`: $n = 6, s = 3, v = 3, i = 1, \dim HP_1 = 10, L = 15$) und mit echt positiven Homologiedefekten $h_1 = 1 > 0, h_2 = 3 > 0$ (`PolyChain D=2-a2^2`, sowohl in ungerader Charakteristik als auch in Charakteristik 2). Zudem fällt die Charakteristik-2-Verschiebung bei `HK(3,2,3)` auf: Über $\mathbb{Q}(z)$, $\mathbb{F}_{10007}$ und $\mathbb{F}_{10^9+7}$ hat `HK(3,2,3)` das Profil $(n, s, v, g, d, e, h^*, L) = (0, 0, 0, 0, 0, 0, 3, 0)$, während dieselben Formen über $\mathbb{F}_{2^8}$ und $\mathbb{F}_{2^{12}}$ (wo $-1 = 1$ die drei Syzygien zu einem Koszul-Tripel macht) das Profil $(1, 0, 1, 0, 0, 1, 0, 6)$ liefern — mit $x = 1 + 0 + 0 + 2 \cdot 1 + 0 = 3$ unverändert.

### 3.2 Charakteristikfreie Herleitung: $k_2 \equiv 0$ identisch

**hergeleitet (Prosa)** — In sämtlichen 163 realen Verfahren (und zusätzlich in abstrakten Tests mit kollinearen und lückenhaften Unterräumen $J \subseteq F^r$) war $k_2 = 0$. Tatsächlich ist $k_2$ **identisch null** über jedem Körper (auch bei $2 = 0$), rein aus den Definitionen $H = \{h \in J : a_1 h, a_2 h \in J\}$, $W = \{h \in H : a_1 h, a_2 h \in H\}$, $I = \{h \in W : a_1 h, a_2 h \in W\}$:

Sei $(f_{01}, f_{02}, f_{12}) \in \ker D_2 \subseteq (W \otimes P_1)^3$ mit $f_{ab} = c_{ab, 0} X_0 + c_{ab, 1} X_1 + c_{ab, 2} X_2$ ($c_{ab, k} \in W$). Ausmultiplizieren von
\[
  D_2(f_{01}, f_{02}, f_{12})
  = (X_1 - a_1 X_0) f_{01} + (X_2 - a_2 X_0) f_{02} + (a_1 X_2 - a_2 X_1) f_{12} = 0
\]
in $H \otimes P_2 \subseteq F^r \otimes P_2$ liefert genau die sechs Koeffizientengleichungen in $F^r$:
1. $(X_0^2)$: $-a_1 c_{01, 0} - a_2 c_{02, 0} = 0$,
2. $(X_1^2)$: $c_{01, 1} - a_2 c_{12, 1} = 0$,
3. $(X_2^2)$: $c_{02, 2} + a_1 c_{12, 2} = 0$,
4. $(X_0 X_1)$: $c_{01, 0} - a_1 c_{01, 1} - a_2 c_{02, 1} - a_2 c_{12, 0} = 0$,
5. $(X_0 X_2)$: $c_{02, 0} - a_1 c_{01, 2} - a_2 c_{02, 2} + a_1 c_{12, 0} = 0$,
6. $(X_1 X_2)$: $c_{01, 2} + c_{02, 1} + a_1 c_{12, 1} - a_2 c_{12, 2} = 0$.

Setze $g_1 := c_{12, 1} \in W$ und $g_2 := c_{12, 2} \in W$. Dann geben (2) und (3) sofort $c_{01, 1} = a_2 g_1 \in W$ und $c_{02, 2} = -a_1 g_2 \in W$. Definiere weiter
\[
  u := -(c_{02, 1} + a_1 g_1) \in H,
  \qquad
  g_0 := c_{12, 0} - u \in H
\]
(denn $c_{02, 1}, c_{12, 0} \in W \subseteq H$ und $a_1 g_1 \in a_1 W \subseteq H$). Nach (6) gilt $c_{01, 2} = u + a_2 g_2$. Einsetzen in (4) und (5) kürzt die gemischten Terme ohne jeden Faktor $2$ heraus:
\[
  c_{01, 0} = a_1(a_2 g_1) + a_2(-u - a_1 g_1) + a_2(u + g_0) = a_2 g_0 \in W,
\]
\[
  c_{02, 0} = a_1(u + a_2 g_2) + a_2(-a_1 g_2) - a_1(u + g_0) = -a_1 g_0 \in W.
\]
Weil $g_0 \in H$ sowie $a_1 g_0, a_2 g_0 \in W \subseteq H$ liegen, erzwingt die Definition von $W$ zunächst $g_0 \in W$, und dann wegen $a_1 g_0, a_2 g_0 \in W$ sogar **$g_0 \in I$**. Damit ist $u = c_{12, 0} - g_0 \in W$, woraus weiter $a_1 g_1 = -u - c_{02, 1} \in W$ und $a_2 g_2 = c_{01, 2} - u \in W$ folgen — also auch **$g_1, g_2 \in I$**. Einsetzen der neun Koeffizienten ergibt exakt
\[
  (f_{01}, f_{02}, f_{12})
  = u\cdot (X_2, -X_1, X_0) + (g_0 X_0 + g_1 X_1 + g_2 X_2)\cdot (a_2, -a_1, 1),
\]
also liegt jedes Element von $\ker D_2$ bereits im sichtbaren $(s + 3i)$-dimensionalen Koszul-Kern. Somit gilt charakteristikfrei **$k_2 = 0$** und damit als unbedingte Verschärfung der zweiten Identität aus Grenzanalyse §5.2:
\[
  \boxed{\; L = \dim HP_2 = 6n - 8s + 3i - h_2 = (n + 5v) - 3(s - i) - h_2 \le (n + 5v) - 3(s - i) \;}
\]
mit $h_2 \ge 0$ über jedem Körper.

### 3.3 Bekannte Kontrollzeilen

**hergeleitet (Prosa)** — Alle geforderten Kontrollzeilen (`DIM1`, `DIM2`, `Q19`, `R43`, `(N0)`) sowie `DIM3`, die Zusatzidentität $D_S = u + d_\Omega + q$ aus `antigravity-gegenlesung-ecke.md`, die Übereinstimmung von skaliertem $t_\lambda$ und rohem $t_\lambda$ nach (6) sowie `L4` ($\sigma \le \varepsilon - \nu$), $p \le t_\lambda$, `(7a)` und `(7b)` wurden an sämtlichen 163 Verfahren geprüft: **0 Verletzungen** in jeder einzelnen Zeile. Insbesondere hielten auch bei allen nichttrivialen Ketten mit $n, s, i > 0$ und $B > 0$ (`PolyChain D=1/2/3`, `Active`) sämtliche Paarraum- und R43-Schranken exakt.

---

## 4. Skripte und vollständige Rohausgaben

**hergeleitet (Prosa)** — Alle drei Skripte liegen im Ordner `erkundung/steigung-150-31/quadratisch/` und laufen reproduzierbar mit `python3 -I -B` (Python 3.12.16, nur Standardbibliothek):
1. `antigravity-empirie-core.py` — Exakte Körperarithmetik ($\mathbb{Q}(z)$, $\mathbb{F}_p$, $\mathbb{F}_{5^4}$, $\mathbb{F}_{2^k}$), exakte lineare Algebra, volle Brent-Prüfung, zulässige $\mathrm{GL}_3 \times \mathrm{GL}_2 \times \mathrm{GL}_m$-Transformationen, direkte Summen, vollständige SC/FE-Invarianten- und Koszul-Analyse sowie Bausteine (`HK(3,2,3)`, `Strassen(3,2,m)`, `Active(3,2,15)`).
2. `antigravity-empirie-testlauf.py` — Systematischer Testlauf über 6 Blöcke (108 Verfahren, Laufzeit 210,78 s, Exitcode 0).
3. `antigravity-empirie-suche-rangschranke.py` — Gezielte Prüfung von $\mathrm{GL}$-/Rahmeninvarianz, kollinearen Splits im reinen $d$-Stratum, FP5-Grad-0-(Grad-2-$H$)- und FP5-Grad-1-Blöcken sowie 40 zufälligen Störungsläufen in ungerader Charakteristik und Charakteristik 2 (55 Verfahren, Laufzeit 12,04 s, Exitcode 0).

### 4.1 Rohausgabe von `antigravity-empirie-core.py` (Selbsttest)

**hergeleitet (Prosa)** — Aufruf: `python3 -I -B erkundung/steigung-150-31/quadratisch/antigravity-empirie-core.py` (Exitcode 0):

```text
HK(3,2,3) exact Q(z)             | Q(z)     | m= 3 r= 15 | s= 0 n= 0 v= 0 g=  0 d= 0 e=  0 h*= 3 x=  3 | dO= 0 dY= 0 q= 0 u= 0 uS= 0 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=   0 s9p=   12 | OK[9=1,9'=1,K=1,C=1]
Strassen(3,2,2)+1 F_2^8          | F_{2^8}  | m= 2 r= 13 | s= 0 n= 0 v= 0 g=  1 d= 3 e=  5 h*= 0 x= 17 | dO= 1 dY= 2 q= 1 u= 1 uS= 1 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=  14 s9p=  118 | OK[9=1,9'=1,K=1,C=1]
Active(3,2,15) F_10007           | F_10007  | m=15 r=151 | s= 0 n= 1 v= 1 g= 64 d=32 e=133 h*= 0 x=395 | dO=23 dY= 9 q= 1 u=25 uS= 0 tL= 1 p= 0 | i= 0 h1= 0 L= 6 k2= 0 h2= 0 | s9= 256 s9p= 2829 | OK[9=1,9'=1,K=1,C=1]
```

### 4.2 Rohausgabe von `antigravity-empirie-testlauf.py` (108 Verfahren)

**hergeleitet (Prosa)** — Aufruf: `python3 -I -B erkundung/steigung-150-31/quadratisch/antigravity-empirie-testlauf.py` (Exitcode 0, 210,78 s):

```text
=====================================================================================================================================================================
BLOCK 1: Exact Q(z) runs (Characteristic 0)
=====================================================================================================================================================================
HK(3,2,3)                        | Q(z)     | m= 3 r= 15 | s= 0 n= 0 v= 0 g=  0 d= 0 e=  0 h*= 3 x=  3 | dO= 0 dY= 0 q= 0 u= 0 uS= 0 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=   0 s9p=   12 | OK[9=1,9'=1,K=1,C=1]
HK(3,2,3) GL-change #1           | Q(z)     | m= 3 r= 15 | s= 0 n= 0 v= 0 g=  0 d= 0 e=  0 h*= 3 x=  3 | dO= 0 dY= 0 q= 0 u= 0 uS= 0 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=   0 s9p=   12 | OK[9=1,9'=1,K=1,C=1]
HK(3,2,3) GL-change #2           | Q(z)     | m= 3 r= 15 | s= 0 n= 0 v= 0 g=  0 d= 0 e=  0 h*= 3 x=  3 | dO= 0 dY= 0 q= 0 u= 0 uS= 0 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=   0 s9p=   12 | OK[9=1,9'=1,K=1,C=1]
HK(3,2,3) alpha-split Q(z)       | Q(z)     | m= 3 r= 16 | s= 0 n= 0 v= 0 g=  0 d= 1 e=  2 h*= 2 x=  8 | dO= 1 dY= 0 q= 0 u= 1 uS= 1 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=   1 s9p=   41 | OK[9=1,9'=1,K=1,C=1]
Strassen(3,2,2)                  | Q(z)     | m= 2 r= 11 | s= 0 n= 0 v= 0 g=  0 d= 0 e=  3 h*= 1 x=  7 | dO= 0 dY= 0 q= 0 u= 0 uS= 0 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=   0 s9p=   49 | OK[9=1,9'=1,K=1,C=1]
Strassen(3,2,3)                  | Q(z)     | m= 3 r= 17 | s= 0 n= 0 v= 0 g=  0 d= 0 e=  6 h*= 1 x= 13 | dO= 0 dY= 0 q= 0 u= 0 uS= 0 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=   0 s9p=   94 | OK[9=1,9'=1,K=1,C=1]
Strassen(3,2,4)                  | Q(z)     | m= 4 r= 22 | s= 0 n= 0 v= 0 g=  0 d= 0 e=  6 h*= 2 x= 14 | dO= 0 dY= 0 q= 0 u= 0 uS= 0 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=   0 s9p=   98 | OK[9=1,9'=1,K=1,C=1]
HK(3,2,3) + HK(3,2,3)            | Q(z)     | m= 6 r= 30 | s= 0 n= 0 v= 0 g=  0 d= 0 e=  0 h*= 6 x=  6 | dO= 0 dY= 0 q= 0 u= 0 uS= 0 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=   0 s9p=   24 | OK[9=1,9'=1,K=1,C=1]
HK(3,2,3) + Strassen(3,2,2)      | Q(z)     | m= 5 r= 26 | s= 0 n= 0 v= 0 g=  0 d= 0 e=  3 h*= 4 x= 10 | dO= 0 dY= 0 q= 0 u= 0 uS= 0 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=   0 s9p=   61 | OK[9=1,9'=1,K=1,C=1]

=====================================================================================================================================================================
BLOCK 2: Active t_lam > 0 example (antigravity-rangschranke.md §3) and variants
=====================================================================================================================================================================
Active(3,2,15) F_5/F_{5^4}       | F_{5^4}  | m=15 r=151 | s= 0 n= 1 v= 1 g= 64 d=32 e=133 h*= 0 x=395 | dO=23 dY= 9 q= 1 u=25 uS= 0 tL= 1 p= 0 | i= 0 h1= 0 L= 6 k2= 0 h2= 0 | s9= 256 s9p= 2829 | OK[9=1,9'=1,K=1,C=1]
Active(3,2,15) F_10007           | F_10007  | m=15 r=151 | s= 0 n= 1 v= 1 g= 64 d=32 e=133 h*= 0 x=395 | dO=23 dY= 9 q= 1 u=25 uS= 0 tL= 1 p= 0 | i= 0 h1= 0 L= 6 k2= 0 h2= 0 | s9= 256 s9p= 2829 | OK[9=1,9'=1,K=1,C=1]
Active(3,2,15) F_1e9+7           | F_1000000007 | m=15 r=151 | s= 0 n= 1 v= 1 g= 64 d=32 e=133 h*= 0 x=395 | dO=23 dY= 9 q= 1 u=25 uS= 0 tL= 1 p= 0 | i= 0 h1= 0 L= 6 k2= 0 h2= 0 | s9= 256 s9p= 2829 | OK[9=1,9'=1,K=1,C=1]
Active(3,2,15) GL #1             | F_10007  | m=15 r=151 | s= 0 n= 1 v= 1 g= 64 d=32 e=133 h*= 0 x=395 | dO=23 dY= 9 q= 1 u=25 uS= 0 tL= 1 p= 0 | i= 0 h1= 0 L= 6 k2= 0 h2= 0 | s9= 256 s9p= 2829 | OK[9=1,9'=1,K=1,C=1]
Active(3,2,15) GL #2             | F_10007  | m=15 r=151 | s= 0 n= 1 v= 1 g= 64 d=32 e=133 h*= 0 x=395 | dO=23 dY= 9 q= 1 u=25 uS= 0 tL= 1 p= 0 | i= 0 h1= 0 L= 6 k2= 0 h2= 0 | s9= 256 s9p= 2829 | OK[9=1,9'=1,K=1,C=1]
Active(3,2,15) GL #3             | F_10007  | m=15 r=151 | s= 0 n= 1 v= 1 g= 64 d=32 e=133 h*= 0 x=395 | dO=23 dY= 9 q= 1 u=25 uS= 0 tL= 1 p= 0 | i= 0 h1= 0 L= 6 k2= 0 h2= 0 | s9= 256 s9p= 2829 | OK[9=1,9'=1,K=1,C=1]
Active sb=29 (m=7)               | F_10007  | m= 7 r= 95 | s= 0 n= 1 v= 1 g= 56 d=17 e=108 h*= 0 x=307 | dO=16 dY= 1 q= 0 u=25 uS= 0 tL= 0 p= 0 | i= 0 h1= 0 L= 6 k2= 0 h2= 0 | s9= 189 s9p= 2245 | OK[9=1,9'=1,K=1,C=1]
Active sb=33 (m=11)              | F_10007  | m=11 r=123 | s= 0 n= 1 v= 1 g= 60 d=25 e=120 h*= 0 x=351 | dO=20 dY= 5 q= 0 u=25 uS= 0 tL= 0 p= 0 | i= 0 h1= 0 L= 6 k2= 0 h2= 0 | s9= 225 s9p= 2537 | OK[9=1,9'=1,K=1,C=1]
Active sb=38 (m=16)              | F_10007  | m=16 r=158 | s= 0 n= 1 v= 1 g= 65 d=33 e=137 h*= 0 x=406 | dO=23 dY=10 q= 2 u=25 uS= 0 tL= 1 p= 0 | i= 0 h1= 0 L= 6 k2= 0 h2= 0 | s9= 264 s9p= 2914 | OK[9=1,9'=1,K=1,C=1]
Active sb=40 (m=18)              | F_10007  | m=18 r=172 | s= 0 n= 1 v= 1 g= 67 d=35 e=145 h*= 0 x=428 | dO=23 dY=12 q= 4 u=25 uS= 0 tL= 1 p= 0 | i= 0 h1= 0 L= 6 k2= 0 h2= 0 | s9= 280 s9p= 3084 | OK[9=1,9'=1,K=1,C=1]
Active multi-H K=2 (sb=74)       | F_10007  | m=30 r=302 | s= 0 n= 2 v= 2 g=128 d=64 e=266 h*= 0 x=790 | dO=42 dY=22 q= 2 u=44 uS= 0 tL= 2 p= 0 | i= 0 h1= 0 L=12 k2= 0 h2= 0 | s9= 528 s9p= 5706 | OK[9=1,9'=1,K=1,C=1]
Active(3,2,15) char 2 F_{2^12}   | F_{2^12} | m=15 r=151 | s= 0 n= 1 v= 1 g= 64 d=32 e=133 h*= 0 x=395 | dO=23 dY= 9 q= 1 u=25 uS= 0 tL= 1 p= 0 | i= 0 h1= 0 L= 6 k2= 0 h2= 0 | s9= 256 s9p= 2829 | OK[9=1,9'=1,K=1,C=1]

=====================================================================================================================================================================
BLOCK 3: Moving decompositions from antigravity-gegenlesung-ecke.md Anhang C (odd & char 2)
=====================================================================================================================================================================
HK(3,2,3) F_10007                | F_10007  | m= 3 r= 15 | s= 0 n= 0 v= 0 g=  0 d= 0 e=  0 h*= 3 x=  3 | dO= 0 dY= 0 q= 0 u= 0 uS= 0 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=   0 s9p=   12 | OK[9=1,9'=1,K=1,C=1]
Strassen(3,2,2)+0 F_10007        | F_10007  | m= 2 r= 11 | s= 0 n= 0 v= 0 g=  0 d= 0 e=  3 h*= 1 x=  7 | dO= 0 dY= 0 q= 0 u= 0 uS= 0 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=   0 s9p=   49 | OK[9=1,9'=1,K=1,C=1]
Strassen(3,2,2)+1 F_10007        | F_10007  | m= 2 r= 13 | s= 0 n= 0 v= 0 g=  1 d= 3 e=  5 h*= 0 x= 17 | dO= 1 dY= 2 q= 1 u= 1 uS= 1 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=  14 s9p=  118 | OK[9=1,9'=1,K=1,C=1]
Strassen(3,2,2)+2 F_10007        | F_10007  | m= 2 r= 15 | s= 0 n= 0 v= 0 g=  3 d= 5 e=  7 h*= 0 x= 27 | dO= 2 dY= 3 q= 1 u= 2 uS= 1 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=  26 s9p=  186 | OK[9=1,9'=1,K=1,C=1]
Strassen(3,2,3)+0 F_10007        | F_10007  | m= 3 r= 17 | s= 0 n= 0 v= 0 g=  0 d= 0 e=  6 h*= 1 x= 13 | dO= 0 dY= 0 q= 0 u= 0 uS= 0 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=   0 s9p=   94 | OK[9=1,9'=1,K=1,C=1]
Strassen(3,2,3)+1 F_10007        | F_10007  | m= 3 r= 19 | s= 0 n= 0 v= 0 g=  1 d= 3 e=  8 h*= 0 x= 23 | dO= 1 dY= 2 q= 1 u= 1 uS= 1 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=  14 s9p=  163 | OK[9=1,9'=1,K=1,C=1]
Strassen(3,2,3)+2 F_10007        | F_10007  | m= 3 r= 21 | s= 0 n= 0 v= 0 g=  3 d= 5 e= 10 h*= 0 x= 33 | dO= 1 dY= 4 q= 2 u= 2 uS= 1 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=  30 s9p=  243 | OK[9=1,9'=1,K=1,C=1]
Strassen(3,2,4)+0 F_10007        | F_10007  | m= 4 r= 22 | s= 0 n= 0 v= 0 g=  0 d= 0 e=  6 h*= 2 x= 14 | dO= 0 dY= 0 q= 0 u= 0 uS= 0 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=   0 s9p=   98 | OK[9=1,9'=1,K=1,C=1]
Strassen(3,2,4)+1 F_10007        | F_10007  | m= 4 r= 24 | s= 0 n= 0 v= 0 g=  1 d= 3 e=  8 h*= 1 x= 24 | dO= 1 dY= 2 q= 1 u= 1 uS= 1 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=  14 s9p=  167 | OK[9=1,9'=1,K=1,C=1]
Strassen(3,2,5)+0 F_10007        | F_10007  | m= 5 r= 28 | s= 0 n= 0 v= 0 g=  0 d= 0 e=  9 h*= 2 x= 20 | dO= 0 dY= 0 q= 0 u= 0 uS= 0 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=   0 s9p=  143 | OK[9=1,9'=1,K=1,C=1]
Strassen(3,2,5)+1 F_10007        | F_10007  | m= 5 r= 30 | s= 0 n= 0 v= 0 g=  1 d= 3 e= 11 h*= 1 x= 30 | dO= 1 dY= 2 q= 1 u= 1 uS= 1 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=  14 s9p=  212 | OK[9=1,9'=1,K=1,C=1]
Strassen(3,2,6)+0 F_10007        | F_10007  | m= 6 r= 33 | s= 0 n= 0 v= 0 g=  0 d= 0 e=  9 h*= 3 x= 21 | dO= 0 dY= 0 q= 0 u= 0 uS= 0 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=   0 s9p=  147 | OK[9=1,9'=1,K=1,C=1]
Strassen(3,2,6)+1 F_10007        | F_10007  | m= 6 r= 35 | s= 0 n= 0 v= 0 g=  1 d= 3 e= 11 h*= 2 x= 31 | dO= 1 dY= 2 q= 1 u= 1 uS= 1 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=  14 s9p=  216 | OK[9=1,9'=1,K=1,C=1]
HK(3,2,3) F_1e9+7                | F_1000000007 | m= 3 r= 15 | s= 0 n= 0 v= 0 g=  0 d= 0 e=  0 h*= 3 x=  3 | dO= 0 dY= 0 q= 0 u= 0 uS= 0 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=   0 s9p=   12 | OK[9=1,9'=1,K=1,C=1]
Strassen(3,2,2)+0 F_1e9+7        | F_1000000007 | m= 2 r= 11 | s= 0 n= 0 v= 0 g=  0 d= 0 e=  3 h*= 1 x=  7 | dO= 0 dY= 0 q= 0 u= 0 uS= 0 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=   0 s9p=   49 | OK[9=1,9'=1,K=1,C=1]
Strassen(3,2,2)+1 F_1e9+7        | F_1000000007 | m= 2 r= 13 | s= 0 n= 0 v= 0 g=  1 d= 3 e=  5 h*= 0 x= 17 | dO= 1 dY= 2 q= 1 u= 1 uS= 1 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=  14 s9p=  118 | OK[9=1,9'=1,K=1,C=1]
Strassen(3,2,2)+2 F_1e9+7        | F_1000000007 | m= 2 r= 15 | s= 0 n= 0 v= 0 g=  3 d= 5 e=  7 h*= 0 x= 27 | dO= 2 dY= 3 q= 1 u= 2 uS= 1 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=  26 s9p=  186 | OK[9=1,9'=1,K=1,C=1]
Strassen(3,2,3)+0 F_1e9+7        | F_1000000007 | m= 3 r= 17 | s= 0 n= 0 v= 0 g=  0 d= 0 e=  6 h*= 1 x= 13 | dO= 0 dY= 0 q= 0 u= 0 uS= 0 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=   0 s9p=   94 | OK[9=1,9'=1,K=1,C=1]
Strassen(3,2,3)+1 F_1e9+7        | F_1000000007 | m= 3 r= 19 | s= 0 n= 0 v= 0 g=  1 d= 3 e=  8 h*= 0 x= 23 | dO= 1 dY= 2 q= 1 u= 1 uS= 1 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=  14 s9p=  163 | OK[9=1,9'=1,K=1,C=1]
Strassen(3,2,3)+2 F_1e9+7        | F_1000000007 | m= 3 r= 21 | s= 0 n= 0 v= 0 g=  3 d= 5 e= 10 h*= 0 x= 33 | dO= 1 dY= 4 q= 2 u= 2 uS= 1 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=  30 s9p=  243 | OK[9=1,9'=1,K=1,C=1]
Strassen(3,2,4)+0 F_1e9+7        | F_1000000007 | m= 4 r= 22 | s= 0 n= 0 v= 0 g=  0 d= 0 e=  6 h*= 2 x= 14 | dO= 0 dY= 0 q= 0 u= 0 uS= 0 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=   0 s9p=   98 | OK[9=1,9'=1,K=1,C=1]
Strassen(3,2,4)+1 F_1e9+7        | F_1000000007 | m= 4 r= 24 | s= 0 n= 0 v= 0 g=  1 d= 3 e=  8 h*= 1 x= 24 | dO= 1 dY= 2 q= 1 u= 1 uS= 1 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=  14 s9p=  167 | OK[9=1,9'=1,K=1,C=1]
HK(3,2,3) F_{2^8}                | F_{2^8}  | m= 3 r= 15 | s= 0 n= 1 v= 1 g=  0 d= 0 e=  1 h*= 0 x=  3 | dO= 0 dY= 0 q= 0 u= 0 uS= 0 tL= 0 p= 0 | i= 0 h1= 0 L= 6 k2= 0 h2= 0 | s9=   0 s9p=   15 | OK[9=1,9'=1,K=1,C=1]
Strassen(3,2,2)+0 F_{2^8}        | F_{2^8}  | m= 2 r= 11 | s= 0 n= 0 v= 0 g=  0 d= 0 e=  3 h*= 1 x=  7 | dO= 0 dY= 0 q= 0 u= 0 uS= 0 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=   0 s9p=   49 | OK[9=1,9'=1,K=1,C=1]
Strassen(3,2,2)+1 F_{2^8}        | F_{2^8}  | m= 2 r= 13 | s= 0 n= 0 v= 0 g=  1 d= 3 e=  5 h*= 0 x= 17 | dO= 1 dY= 2 q= 1 u= 1 uS= 1 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=  14 s9p=  118 | OK[9=1,9'=1,K=1,C=1]
Strassen(3,2,2)+2 F_{2^8}        | F_{2^8}  | m= 2 r= 15 | s= 0 n= 0 v= 0 g=  3 d= 5 e=  7 h*= 0 x= 27 | dO= 2 dY= 3 q= 1 u= 2 uS= 1 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=  26 s9p=  186 | OK[9=1,9'=1,K=1,C=1]
Strassen(3,2,3)+0 F_{2^8}        | F_{2^8}  | m= 3 r= 17 | s= 0 n= 0 v= 0 g=  0 d= 0 e=  6 h*= 1 x= 13 | dO= 0 dY= 0 q= 0 u= 0 uS= 0 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=   0 s9p=   94 | OK[9=1,9'=1,K=1,C=1]
Strassen(3,2,3)+1 F_{2^8}        | F_{2^8}  | m= 3 r= 19 | s= 0 n= 0 v= 0 g=  1 d= 3 e=  8 h*= 0 x= 23 | dO= 1 dY= 2 q= 1 u= 1 uS= 1 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=  14 s9p=  163 | OK[9=1,9'=1,K=1,C=1]
Strassen(3,2,3)+2 F_{2^8}        | F_{2^8}  | m= 3 r= 21 | s= 0 n= 0 v= 0 g=  3 d= 5 e= 10 h*= 0 x= 33 | dO= 1 dY= 4 q= 2 u= 2 uS= 1 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=  30 s9p=  243 | OK[9=1,9'=1,K=1,C=1]
Strassen(3,2,4)+0 F_{2^8}        | F_{2^8}  | m= 4 r= 22 | s= 0 n= 0 v= 0 g=  0 d= 0 e=  6 h*= 2 x= 14 | dO= 0 dY= 0 q= 0 u= 0 uS= 0 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=   0 s9p=   98 | OK[9=1,9'=1,K=1,C=1]
Strassen(3,2,4)+1 F_{2^8}        | F_{2^8}  | m= 4 r= 24 | s= 0 n= 0 v= 0 g=  1 d= 3 e=  8 h*= 1 x= 24 | dO= 1 dY= 2 q= 1 u= 1 uS= 1 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=  14 s9p=  167 | OK[9=1,9'=1,K=1,C=1]
HK(3,2,3) F_{2^12}               | F_{2^12} | m= 3 r= 15 | s= 0 n= 1 v= 1 g=  0 d= 0 e=  1 h*= 0 x=  3 | dO= 0 dY= 0 q= 0 u= 0 uS= 0 tL= 0 p= 0 | i= 0 h1= 0 L= 6 k2= 0 h2= 0 | s9=   0 s9p=   15 | OK[9=1,9'=1,K=1,C=1]
Strassen(3,2,2)+0 F_{2^12}       | F_{2^12} | m= 2 r= 11 | s= 0 n= 0 v= 0 g=  0 d= 0 e=  3 h*= 1 x=  7 | dO= 0 dY= 0 q= 0 u= 0 uS= 0 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=   0 s9p=   49 | OK[9=1,9'=1,K=1,C=1]
Strassen(3,2,2)+1 F_{2^12}       | F_{2^12} | m= 2 r= 13 | s= 0 n= 0 v= 0 g=  1 d= 3 e=  5 h*= 0 x= 17 | dO= 1 dY= 2 q= 1 u= 1 uS= 1 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=  14 s9p=  118 | OK[9=1,9'=1,K=1,C=1]
Strassen(3,2,2)+2 F_{2^12}       | F_{2^12} | m= 2 r= 15 | s= 0 n= 0 v= 0 g=  3 d= 5 e=  7 h*= 0 x= 27 | dO= 2 dY= 3 q= 1 u= 2 uS= 1 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=  26 s9p=  186 | OK[9=1,9'=1,K=1,C=1]
Strassen(3,2,3)+0 F_{2^12}       | F_{2^12} | m= 3 r= 17 | s= 0 n= 0 v= 0 g=  0 d= 0 e=  6 h*= 1 x= 13 | dO= 0 dY= 0 q= 0 u= 0 uS= 0 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=   0 s9p=   94 | OK[9=1,9'=1,K=1,C=1]
Strassen(3,2,3)+1 F_{2^12}       | F_{2^12} | m= 3 r= 19 | s= 0 n= 0 v= 0 g=  1 d= 3 e=  8 h*= 0 x= 23 | dO= 1 dY= 2 q= 1 u= 1 uS= 1 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=  14 s9p=  163 | OK[9=1,9'=1,K=1,C=1]
Strassen(3,2,3)+2 F_{2^12}       | F_{2^12} | m= 3 r= 21 | s= 0 n= 0 v= 0 g=  3 d= 5 e= 10 h*= 0 x= 33 | dO= 1 dY= 4 q= 2 u= 2 uS= 1 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=  30 s9p=  243 | OK[9=1,9'=1,K=1,C=1]
Strassen(3,2,4)+0 F_{2^12}       | F_{2^12} | m= 4 r= 22 | s= 0 n= 0 v= 0 g=  0 d= 0 e=  6 h*= 2 x= 14 | dO= 0 dY= 0 q= 0 u= 0 uS= 0 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=   0 s9p=   98 | OK[9=1,9'=1,K=1,C=1]
Strassen(3,2,4)+1 F_{2^12}       | F_{2^12} | m= 4 r= 24 | s= 0 n= 0 v= 0 g=  1 d= 3 e=  8 h*= 1 x= 24 | dO= 1 dY= 2 q= 1 u= 1 uS= 1 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=  14 s9p=  167 | OK[9=1,9'=1,K=1,C=1]
Strassen(3,2,5)+0 F_{2^12}       | F_{2^12} | m= 5 r= 28 | s= 0 n= 0 v= 0 g=  0 d= 0 e=  9 h*= 2 x= 20 | dO= 0 dY= 0 q= 0 u= 0 uS= 0 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=   0 s9p=  143 | OK[9=1,9'=1,K=1,C=1]
Strassen(3,2,5)+1 F_{2^12}       | F_{2^12} | m= 5 r= 30 | s= 0 n= 0 v= 0 g=  1 d= 3 e= 11 h*= 1 x= 30 | dO= 1 dY= 2 q= 1 u= 1 uS= 1 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=  14 s9p=  212 | OK[9=1,9'=1,K=1,C=1]
Strassen(3,2,6)+0 F_{2^12}       | F_{2^12} | m= 6 r= 33 | s= 0 n= 0 v= 0 g=  0 d= 0 e=  9 h*= 3 x= 21 | dO= 0 dY= 0 q= 0 u= 0 uS= 0 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=   0 s9p=  147 | OK[9=1,9'=1,K=1,C=1]
Strassen(3,2,6)+1 F_{2^12}       | F_{2^12} | m= 6 r= 35 | s= 0 n= 0 v= 0 g=  1 d= 3 e= 11 h*= 2 x= 31 | dO= 1 dY= 2 q= 1 u= 1 uS= 1 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=  14 s9p=  216 | OK[9=1,9'=1,K=1,C=1]

=====================================================================================================================================================================
BLOCK 4: Direct sums (block decompositions for larger m, with/without GL mixing)
=====================================================================================================================================================================
HK^2 (m=6)                       | F_10007  | m= 6 r= 30 | s= 0 n= 0 v= 0 g=  0 d= 0 e=  0 h*= 6 x=  6 | dO= 0 dY= 0 q= 0 u= 0 uS= 0 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=   0 s9p=   24 | OK[9=1,9'=1,K=1,C=1]
HK^2 + GL (m=6)                  | F_10007  | m= 6 r= 30 | s= 0 n= 0 v= 0 g=  0 d= 0 e=  0 h*= 6 x=  6 | dO= 0 dY= 0 q= 0 u= 0 uS= 0 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=   0 s9p=   24 | OK[9=1,9'=1,K=1,C=1]
HK^3 (m=9)                       | F_10007  | m= 9 r= 45 | s= 0 n= 0 v= 0 g=  0 d= 0 e=  0 h*= 9 x=  9 | dO= 0 dY= 0 q= 0 u= 0 uS= 0 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=   0 s9p=   36 | OK[9=1,9'=1,K=1,C=1]
HK^3 + GL (m=9)                  | F_10007  | m= 9 r= 45 | s= 0 n= 0 v= 0 g=  0 d= 0 e=  0 h*= 9 x=  9 | dO= 0 dY= 0 q= 0 u= 0 uS= 0 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=   0 s9p=   36 | OK[9=1,9'=1,K=1,C=1]
HK^4 (m=12)                      | F_10007  | m=12 r= 60 | s= 0 n= 0 v= 0 g=  0 d= 0 e=  0 h*=12 x= 12 | dO= 0 dY= 0 q= 0 u= 0 uS= 0 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=   0 s9p=   48 | OK[9=1,9'=1,K=1,C=1]
HK^4 + GL (m=12)                 | F_10007  | m=12 r= 60 | s= 0 n= 0 v= 0 g=  0 d= 0 e=  0 h*=12 x= 12 | dO= 0 dY= 0 q= 0 u= 0 uS= 0 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=   0 s9p=   48 | OK[9=1,9'=1,K=1,C=1]
HK + Strassen(2)                 | F_10007  | m= 5 r= 26 | s= 0 n= 0 v= 0 g=  0 d= 0 e=  3 h*= 4 x= 10 | dO= 0 dY= 0 q= 0 u= 0 uS= 0 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=   0 s9p=   61 | OK[9=1,9'=1,K=1,C=1]
HK + Strassen(2)+1               | F_10007  | m= 5 r= 28 | s= 0 n= 0 v= 0 g=  1 d= 3 e=  5 h*= 3 x= 20 | dO= 1 dY= 2 q= 1 u= 1 uS= 1 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=  14 s9p=  130 | OK[9=1,9'=1,K=1,C=1]
HK + Active(15)                  | F_10007  | m=18 r=166 | s= 0 n= 1 v= 1 g= 64 d=32 e=133 h*= 3 x=398 | dO=23 dY= 9 q= 1 u=25 uS= 0 tL= 1 p= 0 | i= 0 h1= 0 L= 6 k2= 0 h2= 0 | s9= 256 s9p= 2841 | OK[9=1,9'=1,K=1,C=1]
Strassen(2) + Active(15)         | F_10007  | m=17 r=162 | s= 0 n= 1 v= 1 g= 64 d=32 e=136 h*= 1 x=402 | dO=23 dY= 9 q= 1 u=25 uS= 0 tL= 1 p= 0 | i= 0 h1= 0 L= 6 k2= 0 h2= 0 | s9= 256 s9p= 2878 | OK[9=1,9'=1,K=1,C=1]
Active(15)+Active(15)+GL         | F_10007  | m=30 r=302 | s= 0 n= 2 v= 2 g=128 d=64 e=266 h*= 0 x=790 | dO=46 dY=18 q= 2 u=50 uS= 0 tL= 2 p= 0 | i= 0 h1= 0 L=12 k2= 0 h2= 0 | s9= 512 s9p= 5658 | OK[9=1,9'=1,K=1,C=1]
HK + HK (char 2)                 | F_{2^12} | m= 6 r= 30 | s= 0 n= 2 v= 2 g=  0 d= 0 e=  2 h*= 0 x=  6 | dO= 0 dY= 0 q= 0 u= 0 uS= 0 tL= 0 p= 0 | i= 0 h1= 0 L=12 k2= 0 h2= 0 | s9=   0 s9p=   30 | OK[9=1,9'=1,K=1,C=1]
HK + Strassen(2) (char 2)        | F_{2^12} | m= 5 r= 26 | s= 0 n= 1 v= 1 g=  0 d= 0 e=  4 h*= 1 x= 10 | dO= 0 dY= 0 q= 0 u= 0 uS= 0 tL= 0 p= 0 | i= 0 h1= 0 L= 6 k2= 0 h2= 0 | s9=   0 s9p=   64 | OK[9=1,9'=1,K=1,C=1]
Strassen(2)+Active(15) c2        | F_{2^12} | m=17 r=162 | s= 0 n= 1 v= 1 g= 64 d=32 e=136 h*= 1 x=402 | dO=23 dY= 9 q= 1 u=25 uS= 0 tL= 1 p= 0 | i= 0 h1= 0 L= 6 k2= 0 h2= 0 | s9= 256 s9p= 2878 | OK[9=1,9'=1,K=1,C=1]

=====================================================================================================================================================================
BLOCK 5: Random GL changes, extra summands beyond r_min, and pure d-stratum
=====================================================================================================================================================================
HK + 1 alpha-split (rk2)         | F_10007  | m= 3 r= 16 | s= 0 n= 0 v= 0 g=  0 d= 1 e=  2 h*= 2 x=  8 | dO= 1 dY= 0 q= 0 u= 1 uS= 1 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=   1 s9p=   41 | OK[9=1,9'=1,K=1,C=1]
HK + 1 alpha-split (rk1)         | F_10007  | m= 3 r= 16 | s= 0 n= 0 v= 0 g=  0 d= 2 e=  1 h*= 2 x=  8 | dO= 2 dY= 0 q= 0 u= 1 uS= 1 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=   2 s9p=   29 | OK[9=1,9'=1,K=1,C=1]
HK + 2 alpha-splits              | F_10007  | m= 3 r= 17 | s= 0 n= 0 v= 0 g=  0 d= 3 e=  3 h*= 1 x= 13 | dO= 3 dY= 0 q= 0 u= 3 uS= 3 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=   3 s9p=   58 | OK[9=1,9'=1,K=1,C=1]
HK + 3 alpha-splits              | F_10007  | m= 3 r= 18 | s= 0 n= 0 v= 0 g=  0 d= 5 e=  4 h*= 0 x= 18 | dO= 5 dY= 0 q= 0 u= 4 uS= 4 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=   5 s9p=   75 | OK[9=1,9'=1,K=1,C=1]
HK + 1 beta-split                | F_10007  | m= 3 r= 16 | s= 0 n= 0 v= 0 g=  0 d= 1 e=  2 h*= 2 x=  8 | dO= 1 dY= 0 q= 0 u= 1 uS= 1 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=   1 s9p=   41 | OK[9=1,9'=1,K=1,C=1]
HK + 1 gamma-split               | F_10007  | m= 3 r= 16 | s= 0 n= 0 v= 0 g=  1 d= 2 e=  0 h*= 3 x=  8 | dO= 0 dY= 2 q= 1 u= 0 uS= 0 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=  13 s9p=   52 | OK[9=1,9'=1,K=1,C=1]
Strassen(2) + 1 alpha-split      | F_10007  | m= 2 r= 12 | s= 0 n= 0 v= 0 g=  0 d= 1 e=  5 h*= 0 x= 12 | dO= 1 dY= 0 q= 0 u= 1 uS= 1 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=   1 s9p=   78 | OK[9=1,9'=1,K=1,C=1]
Strassen(4) + 2 alpha-splits     | F_10007  | m= 4 r= 24 | s= 0 n= 0 v= 0 g=  1 d= 2 e=  9 h*= 1 x= 24 | dO= 2 dY= 0 q= 0 u= 2 uS= 1 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=   5 s9p=  155 | OK[9=1,9'=1,K=1,C=1]
HK + 1 rk2-pair                  | F_10007  | m= 3 r= 17 | s= 0 n= 0 v= 0 g=  1 d= 3 e=  2 h*= 2 x= 13 | dO= 1 dY= 2 q= 1 u= 1 uS= 1 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=  14 s9p=   81 | OK[9=1,9'=1,K=1,C=1]
HK + 2 rk2-pairs                 | F_10007  | m= 3 r= 19 | s= 0 n= 0 v= 0 g=  2 d= 6 e=  4 h*= 1 x= 23 | dO= 2 dY= 4 q= 2 u= 2 uS= 2 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=  28 s9p=  150 | OK[9=1,9'=1,K=1,C=1]
HK + 1 rk1-pair                  | F_10007  | m= 3 r= 17 | s= 0 n= 0 v= 0 g=  1 d= 3 e=  2 h*= 2 x= 13 | dO= 1 dY= 2 q= 0 u= 0 uS= 0 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=  14 s9p=   81 | OK[9=1,9'=1,K=1,C=1]
HK + collinear zero-triple       | F_10007  | m= 3 r= 18 | s= 0 n= 0 v= 0 g=  1 d= 5 e=  3 h*= 1 x= 18 | dO= 3 dY= 2 q= 0 u= 2 uS= 2 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=  16 s9p=   98 | OK[9=1,9'=1,K=1,C=1]
HK + 2 col. zero-triples         | F_10007  | m= 3 r= 21 | s= 0 n= 0 v= 0 g=  3 d= 9 e=  6 h*= 0 x= 33 | dO= 5 dY= 4 q= 0 u= 4 uS= 3 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=  34 s9p=  195 | OK[9=1,9'=1,K=1,C=1]
HK + 1 alpha-split (c2)          | F_{2^12} | m= 3 r= 16 | s= 0 n= 0 v= 0 g=  0 d= 1 e=  2 h*= 2 x=  8 | dO= 1 dY= 0 q= 0 u= 1 uS= 1 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=   1 s9p=   41 | OK[9=1,9'=1,K=1,C=1]
HK + col. zero-triple (c2)       | F_{2^12} | m= 3 r= 18 | s= 0 n= 0 v= 0 g=  1 d= 5 e=  3 h*= 1 x= 18 | dO= 3 dY= 2 q= 0 u= 2 uS= 2 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=  16 s9p=   98 | OK[9=1,9'=1,K=1,C=1]
Rand(2,r=24,rk2=100%) F_10007    | F_10007  | m= 2 r= 24 | s= 0 n= 0 v= 0 g= 12 d= 6 e= 24 h*= 0 x= 72 | dO= 6 dY= 0 q= 0 u=18 uS= 6 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=  42 s9p=  498 | OK[9=1,9'=1,K=1,C=1]
Rand(2,r=28,rk2=70%) F_10007     | F_10007  | m= 2 r= 28 | s= 0 n= 0 v= 0 g= 16 d= 6 e= 32 h*= 0 x= 92 | dO= 6 dY= 0 q= 0 u=13 uS= 0 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=  54 s9p=  658 | OK[9=1,9'=1,K=1,C=1]
Rand(3,r=36,rk2=100%) F_10007    | F_10007  | m= 3 r= 36 | s= 0 n= 0 v= 0 g= 18 d= 9 e= 36 h*= 0 x=108 | dO= 9 dY= 0 q= 0 u=27 uS= 9 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=  63 s9p=  747 | OK[9=1,9'=1,K=1,C=1]
Rand(3,r=40,rk2=50%) F_10007     | F_10007  | m= 3 r= 40 | s= 0 n= 0 v= 0 g= 22 d= 9 e= 44 h*= 0 x=128 | dO= 9 dY= 0 q= 0 u=11 uS= 0 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=  75 s9p=  907 | OK[9=1,9'=1,K=1,C=1]
Rand(4,r=52,rk2=75%) F_10007     | F_10007  | m= 4 r= 52 | s= 0 n= 0 v= 0 g= 28 d=12 e= 56 h*= 0 x=164 | dO=12 dY= 0 q= 0 u=27 uS= 0 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=  96 s9p= 1156 | OK[9=1,9'=1,K=1,C=1]
Rand(2,r=24,rk2=100%) F_{2^12}   | F_{2^12} | m= 2 r= 24 | s= 0 n= 0 v= 0 g= 12 d= 6 e= 24 h*= 0 x= 72 | dO= 6 dY= 0 q= 0 u=18 uS= 6 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=  42 s9p=  498 | OK[9=1,9'=1,K=1,C=1]
Rand(3,r=38,rk2=60%) F_{2^12}    | F_{2^12} | m= 3 r= 38 | s= 0 n= 0 v= 0 g= 20 d= 9 e= 40 h*= 0 x=118 | dO= 9 dY= 0 q= 0 u=13 uS= 0 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=  69 s9p=  827 | OK[9=1,9'=1,K=1,C=1]

=====================================================================================================================================================================
BLOCK 6: Koszul-active polynomial-chain algorithms (n, s, i, h1, h2 > 0)
=====================================================================================================================================================================
PolyChain D=1 F_10007            | F_10007  | m= 6 r= 60 | s= 0 n= 1 v= 1 g= 27 d=15 e= 49 h*= 0 x=156 | dO=15 dY= 0 q= 0 u=34 uS= 7 tL= 0 p= 0 | i= 0 h1= 0 L= 6 k2= 0 h2= 0 | s9=  96 s9p= 1052 | OK[9=1,9'=1,K=1,C=1]
PolyChain D=2 F_10007            | F_10007  | m=18 r=176 | s= 1 n= 3 v= 2 g= 76 d=46 e=139 h*= 0 x=448 | dO=46 dY= 0 q= 0 u=94 uS=18 tL= 0 p= 0 | i= 0 h1= 0 L=10 k2= 0 h2= 0 | s9= 274 s9p= 2989 | OK[9=1,9'=1,K=1,C=1]
PolyChain D=2-a2^2 F_10007       | F_10007  | m=15 r=150 | s= 0 n= 2 v= 2 g= 66 d=39 e=122 h*= 0 x=390 | dO=39 dY= 0 q= 0 u=79 uS=13 tL= 0 p= 0 | i= 0 h1= 1 L= 9 k2= 0 h2= 3 | s9= 237 s9p= 2611 | OK[9=1,9'=1,K=1,C=1]
PolyChain D=1 F_{2^12}           | F_{2^12} | m= 6 r= 60 | s= 0 n= 1 v= 1 g= 27 d=15 e= 49 h*= 0 x=156 | dO=15 dY= 0 q= 0 u=34 uS= 7 tL= 0 p= 0 | i= 0 h1= 0 L= 6 k2= 0 h2= 0 | s9=  96 s9p= 1052 | OK[9=1,9'=1,K=1,C=1]
PolyChain D=2 F_{2^12}           | F_{2^12} | m=18 r=176 | s= 1 n= 3 v= 2 g= 76 d=46 e=139 h*= 0 x=448 | dO=46 dY= 0 q= 0 u=94 uS=18 tL= 0 p= 0 | i= 0 h1= 0 L=10 k2= 0 h2= 0 | s9= 274 s9p= 2989 | OK[9=1,9'=1,K=1,C=1]
PolyChain D=2-a2^2 F_{2^12}      | F_{2^12} | m=15 r=150 | s= 0 n= 2 v= 2 g= 66 d=39 e=122 h*= 0 x=390 | dO=39 dY= 0 q= 0 u=79 uS=13 tL= 0 p= 0 | i= 0 h1= 1 L= 9 k2= 0 h2= 3 | s9= 237 s9p= 2611 | OK[9=1,9'=1,K=1,C=1]
PolyChain D=3 (i=1) F_10007      | F_10007  | m=40 r=390 | s= 3 n= 6 v= 3 g=165 d=105 e=306 h*= 0 x=990 | dO=105 dY= 0 q= 0 u=140 uS= 0 tL= 0 p= 0 | i= 1 h1= 0 L=15 k2= 0 h2= 0 | s9= 600 s9p= 6567 | OK[9=1,9'=1,K=1,C=1]

=====================================================================================================================================================================
SUMMARY
=====================================================================================================================================================================
Total algorithms verified (full Brent + SC + FE): 108 (odd/char0: 75, char 2: 33)
Violations of (9):      0
Violations of (9'):     0
Violations of pure-d:   0 (tested 45 pure-d, 8 with d_Om > 0)
Violations of Koszul 1: 0 (h1 < 0: 0)
Violations of Koszul 2: 0 (k2 < 0: 0, h2 < 0: 0, k2 > 0: 0)
Violations of DIM1:     0
Violations of DIM2:     0
Violations of Q19:      0
Violations of R43:      0
Violations of (N0):     0
Odd-char L4 / 7a / 7b:  L4_bad=0, p>tL=0, 7a_bad=0, 7b_bad=0
Char-2   L4 / 7a / 7b:  L4_bad=0, p>tL=0, 7a_bad=0, 7b_bad=0

Distribution of t_lam: [(0, 94), (1, 12), (2, 2)]
Distribution of d_Om:  [(0, 38), (1, 28), (2, 7), (3, 3), (5, 2), (6, 3), (9, 3), (12, 1), (15, 2), (16, 1), (20, 1), (23, 12), (39, 2), (42, 1), (46, 3), (105, 1)]
Distribution of q:     [(0, 66), (1, 33), (2, 8), (4, 1)]

Tightest cases for (9) (overall):
  HK(3,2,3)                        (Q(z)    ): 4*tL=0 <= 4*dY+d+3*g=0 (slack=0, dO=0, dY=0, g=0)
  HK(3,2,3) GL-change #1           (Q(z)    ): 4*tL=0 <= 4*dY+d+3*g=0 (slack=0, dO=0, dY=0, g=0)
  HK(3,2,3) GL-change #2           (Q(z)    ): 4*tL=0 <= 4*dY+d+3*g=0 (slack=0, dO=0, dY=0, g=0)
  Strassen(3,2,2)                  (Q(z)    ): 4*tL=0 <= 4*dY+d+3*g=0 (slack=0, dO=0, dY=0, g=0)
  Strassen(3,2,3)                  (Q(z)    ): 4*tL=0 <= 4*dY+d+3*g=0 (slack=0, dO=0, dY=0, g=0)
  Strassen(3,2,4)                  (Q(z)    ): 4*tL=0 <= 4*dY+d+3*g=0 (slack=0, dO=0, dY=0, g=0)
Tightest cases for (9) with d > 0:
  HK(3,2,3) alpha-split Q(z)       (Q(z)    ): 4*tL=0 <= 4*dY+d+3*g=1 (slack=1, dO=1, dY=0, g=0)
  HK + 1 alpha-split (rk2)         (F_10007 ): 4*tL=0 <= 4*dY+d+3*g=1 (slack=1, dO=1, dY=0, g=0)
  HK + 1 beta-split                (F_10007 ): 4*tL=0 <= 4*dY+d+3*g=1 (slack=1, dO=1, dY=0, g=0)
  Strassen(2) + 1 alpha-split      (F_10007 ): 4*tL=0 <= 4*dY+d+3*g=1 (slack=1, dO=1, dY=0, g=0)
  HK + 1 alpha-split (c2)          (F_{2^12}): 4*tL=0 <= 4*dY+d+3*g=1 (slack=1, dO=1, dY=0, g=0)
  HK + 1 alpha-split (rk1)         (F_10007 ): 4*tL=0 <= 4*dY+d+3*g=2 (slack=2, dO=2, dY=0, g=0)
Tightest cases for (9) with t_lam > 0:
  Active(3,2,15) F_5/F_{5^4}       (F_{5^4} ): 4*tL=4 <= 4*dY+d+3*g=260 (slack=256, dO=23, dY=9, g=64, q=1, t_all=1)
  Active(3,2,15) F_10007           (F_10007 ): 4*tL=4 <= 4*dY+d+3*g=260 (slack=256, dO=23, dY=9, g=64, q=1, t_all=1)
  Active(3,2,15) F_1e9+7           (F_1000000007): 4*tL=4 <= 4*dY+d+3*g=260 (slack=256, dO=23, dY=9, g=64, q=1, t_all=1)
  Active(3,2,15) GL #1             (F_10007 ): 4*tL=4 <= 4*dY+d+3*g=260 (slack=256, dO=23, dY=9, g=64, q=1, t_all=1)
  Active(3,2,15) GL #2             (F_10007 ): 4*tL=4 <= 4*dY+d+3*g=260 (slack=256, dO=23, dY=9, g=64, q=1, t_all=1)
  Active(3,2,15) GL #3             (F_10007 ): 4*tL=4 <= 4*dY+d+3*g=260 (slack=256, dO=23, dY=9, g=64, q=1, t_all=1)

Elapsed time: 210.78 s
```

### 4.3 Rohausgabe von `antigravity-empirie-suche-rangschranke.py` (55 Verfahren)

**hergeleitet (Prosa)** — Aufruf: `python3 -I -B erkundung/steigung-150-31/quadratisch/antigravity-empirie-suche-rangschranke.py` (Exitcode 0, 12,04 s):

```text
=====================================================================================================================================================================
PART A: Frame & GL_3 x GL_2 x GL_m invariance check (5 random frames each)
=====================================================================================================================================================================
GL-inv HK(3,2,3) (5x)            | F_10007  | m= 3 r= 15 | s= 0 n= 0 v= 0 g=  0 d= 0 e=  0 h*= 3 x=  3 | dO= 0 dY= 0 q= 0 u= 0 uS= 0 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=   0 s9p=   12 | OK[9=1,9'=1,K=1,C=1]
  -> HK(3,2,3): distinct invariant tuples across 5 random GL+frame runs = 1
GL-inv Strassen(3,2,2)+1 (5x)    | F_10007  | m= 2 r= 13 | s= 0 n= 0 v= 0 g=  1 d= 3 e=  5 h*= 0 x= 17 | dO= 1 dY= 2 q= 1 u= 1 uS= 1 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=  14 s9p=  118 | OK[9=1,9'=1,K=1,C=1]
  -> Strassen(3,2,2)+1: distinct invariant tuples across 5 random GL+frame runs = 1
GL-inv Active(3,2,15) (5x)       | F_10007  | m=15 r=151 | s= 0 n= 1 v= 1 g= 64 d=32 e=133 h*= 0 x=395 | dO=23 dY= 9 q= 1 u=25 uS= 0 tL= 1 p= 0 | i= 0 h1= 0 L= 6 k2= 0 h2= 0 | s9= 256 s9p= 2829 | OK[9=1,9'=1,K=1,C=1]
  -> Active(3,2,15): distinct invariant tuples across 5 random GL+frame runs = 1

=====================================================================================================================================================================
PART B: Pure d-stratum (g = d_Y = 0) collinear-split stress test
=====================================================================================================================================================================
HK col-split (1x)                | F_10007  | m= 3 r= 16 | s= 0 n= 0 v= 0 g=  0 d= 1 e=  2 h*= 2 x=  8 | dO= 1 dY= 0 q= 0 u= 1 uS= 1 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=   1 s9p=   41 | OK[9=1,9'=1,K=1,C=1]
HK col-split (2x)                | F_10007  | m= 3 r= 17 | s= 0 n= 0 v= 0 g=  0 d= 2 e=  4 h*= 1 x= 13 | dO= 2 dY= 0 q= 0 u= 2 uS= 2 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=   2 s9p=   70 | OK[9=1,9'=1,K=1,C=1]
HK col-split (3x)                | F_10007  | m= 3 r= 18 | s= 0 n= 0 v= 0 g=  0 d= 3 e=  6 h*= 0 x= 18 | dO= 3 dY= 0 q= 0 u= 3 uS= 3 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=   3 s9p=   99 | OK[9=1,9'=1,K=1,C=1]
HK^2 col-split (3x)              | F_10007  | m= 6 r= 33 | s= 0 n= 0 v= 0 g=  0 d= 3 e=  6 h*= 3 x= 21 | dO= 3 dY= 0 q= 0 u= 3 uS= 3 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=   3 s9p=  111 | OK[9=1,9'=1,K=1,C=1]
HK^2 col-split (5x)              | F_10007  | m= 6 r= 35 | s= 0 n= 0 v= 0 g=  0 d= 5 e= 10 h*= 1 x= 31 | dO= 5 dY= 0 q= 0 u= 5 uS= 5 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=   5 s9p=  169 | OK[9=1,9'=1,K=1,C=1]
HK^2 col-split (6x)              | F_10007  | m= 6 r= 36 | s= 0 n= 0 v= 0 g=  1 d= 6 e= 11 h*= 1 x= 36 | dO= 6 dY= 0 q= 0 u= 6 uS= 5 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=   9 s9p=  197 | OK[9=1,9'=1,K=1,C=1]

=====================================================================================================================================================================
PART C: Active FP5 Grad-0 (deg-2 H) & FP5 Grad-1 collinear blocks
=====================================================================================================================================================================
Active deg2-H sb=58              | F_10007  | m=24 r=241 | s= 0 n= 1 v= 1 g=100 d=52 e=212 h*= 0 x=629 | dO=37 dY=15 q= 2 u=36 uS= 0 tL= 1 p= 0 | i= 0 h1= 0 L= 6 k2= 0 h2= 0 | s9= 408 s9p= 4506 | OK[9=1,9'=1,K=1,C=1]
   details: dim_Hlam=1, eps=1, sig=0, nu=1, t_all=1, q=2, p=0
Active deg2-H sb=62              | F_10007  | m=28 r=269 | s= 0 n= 1 v= 1 g=104 d=56 e=228 h*= 0 x=673 | dO=37 dY=19 q= 6 u=36 uS= 0 tL= 1 p= 0 | i= 0 h1= 0 L= 6 k2= 0 h2= 0 | s9= 440 s9p= 4846 | OK[9=1,9'=1,K=1,C=1]
   details: dim_Hlam=1, eps=1, sig=0, nu=1, t_all=1, q=6, p=0
Active deg2-H sb=65              | F_10007  | m=31 r=290 | s= 0 n= 1 v= 1 g=107 d=59 e=240 h*= 0 x=706 | dO=37 dY=22 q= 9 u=36 uS= 0 tL= 1 p= 0 | i= 0 h1= 0 L= 6 k2= 0 h2= 0 | s9= 464 s9p= 5101 | OK[9=1,9'=1,K=1,C=1]
   details: dim_Hlam=1, eps=1, sig=0, nu=1, t_all=1, q=9, p=0
Active FP5-Grad1 sb=35           | F_10007  | m=20 r=179 | s= 0 n= 1 v= 1 g= 62 d=53 e=123 h*= 0 x=415 | dO=24 dY=29 q= 4 u=19 uS= 0 tL= 0 p= 0 | i= 0 h1= 0 L= 6 k2= 0 h2= 0 | s9= 355 s9p= 2974 | OK[9=1,9'=1,K=1,C=1]
   details: dim_Hlam=1, eps=1, sig=0, nu=1, t_all=0, q=4, p=0
Active FP5-Grad1 sb=37           | F_10007  | m=22 r=193 | s= 0 n= 1 v= 1 g= 64 d=57 e=129 h*= 0 x=437 | dO=24 dY=33 q= 6 u=19 uS= 0 tL= 0 p= 0 | i= 0 h1= 0 L= 6 k2= 0 h2= 0 | s9= 381 s9p= 3144 | OK[9=1,9'=1,K=1,C=1]
   details: dim_Hlam=1, eps=1, sig=0, nu=1, t_all=0, q=6, p=0
Active FP5-Grad1 sb=39           | F_10007  | m=24 r=207 | s= 0 n= 1 v= 1 g= 66 d=61 e=135 h*= 0 x=459 | dO=24 dY=37 q= 8 u=19 uS= 0 tL= 0 p= 0 | i= 0 h1= 0 L= 6 k2= 0 h2= 0 | s9= 407 s9p= 3314 | OK[9=1,9'=1,K=1,C=1]
   details: dim_Hlam=1, eps=1, sig=0, nu=1, t_all=0, q=8, p=0

=====================================================================================================================================================================
PART D: Randomized perturbation sweep (40 real Brent decompositions, odd & char 2)
=====================================================================================================================================================================
Sw#01 HK(beta)                   | F_10007  | m= 3 r= 16 | s= 0 n= 0 v= 0 g=  0 d= 1 e=  2 h*= 2 x=  8 | dO= 1 dY= 0 q= 0 u= 1 uS= 1 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=   1 s9p=   41 | OK[9=1,9'=1,K=1,C=1]
Sw#02 St2(col3,gamma)            | F_10007  | m= 2 r= 15 | s= 0 n= 0 v= 0 g=  3 d= 5 e=  7 h*= 0 x= 27 | dO= 2 dY= 3 q= 0 u= 2 uS= 1 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=  26 s9p=  186 | OK[9=1,9'=1,K=1,C=1]
Sw#03 St3(pair2,gamma,beta)      | F_10007  | m= 3 r= 21 | s= 0 n= 0 v= 0 g=  3 d= 5 e= 10 h*= 0 x= 33 | dO= 1 dY= 4 q= 1 u= 1 uS= 0 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=  30 s9p=  243 | OK[9=1,9'=1,K=1,C=1]
Sw#04 HK+St2(pair2)              | F_1000000007 | m= 5 r= 28 | s= 0 n= 0 v= 0 g=  1 d= 3 e=  5 h*= 3 x= 20 | dO= 1 dY= 2 q= 1 u= 1 uS= 1 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=  14 s9p=  130 | OK[9=1,9'=1,K=1,C=1]
Sw#05 HK(beta,pair2)             | F_{2^12} | m= 3 r= 18 | s= 0 n= 0 v= 0 g=  1 d= 4 e=  4 h*= 1 x= 18 | dO= 2 dY= 2 q= 1 u= 1 uS= 1 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=  15 s9p=  110 | OK[9=1,9'=1,K=1,C=1]
Sw#06 St2(beta,pair2,col3)       | F_10007  | m= 2 r= 17 | s= 0 n= 0 v= 0 g=  5 d= 6 e= 10 h*= 0 x= 37 | dO= 3 dY= 3 q= 0 u= 3 uS= 0 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=  33 s9p=  254 | OK[9=1,9'=1,K=1,C=1]
Sw#07 St3(gamma)                 | F_10007  | m= 3 r= 18 | s= 0 n= 0 v= 0 g=  1 d= 2 e=  6 h*= 1 x= 18 | dO= 0 dY= 2 q= 0 u= 0 uS= 0 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=  13 s9p=  134 | OK[9=1,9'=1,K=1,C=1]
Sw#08 HK+St2(col3,col3)          | F_10007  | m= 5 r= 32 | s= 0 n= 0 v= 0 g=  2 d=10 e=  9 h*= 0 x= 40 | dO= 6 dY= 4 q= 0 u= 4 uS= 4 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=  32 s9p=  233 | OK[9=1,9'=1,K=1,C=1]
Sw#09 HK(alpha,alpha,pair2)      | F_1000000007 | m= 3 r= 19 | s= 0 n= 0 v= 0 g=  1 d= 7 e=  4 h*= 0 x= 23 | dO= 5 dY= 2 q= 1 u= 3 uS= 3 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=  18 s9p=  115 | OK[9=1,9'=1,K=1,C=1]
Sw#10 St2(pair2)                 | F_{2^12} | m= 2 r= 13 | s= 0 n= 0 v= 0 g=  1 d= 3 e=  5 h*= 0 x= 17 | dO= 1 dY= 2 q= 1 u= 1 uS= 1 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=  14 s9p=  118 | OK[9=1,9'=1,K=1,C=1]
Sw#11 St3(alpha,alpha)           | F_10007  | m= 3 r= 19 | s= 0 n= 0 v= 0 g=  1 d= 2 e=  9 h*= 0 x= 23 | dO= 2 dY= 0 q= 0 u= 2 uS= 1 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=   5 s9p=  151 | OK[9=1,9'=1,K=1,C=1]
Sw#12 HK+St2(pair2,pair2,pair1)  | F_10007  | m= 5 r= 32 | s= 0 n= 0 v= 0 g=  3 d= 9 e=  9 h*= 1 x= 40 | dO= 3 dY= 6 q= 2 u= 2 uS= 2 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=  42 s9p=  268 | OK[9=1,9'=1,K=1,C=1]
Sw#13 HK(alpha)                  | F_10007  | m= 3 r= 16 | s= 0 n= 0 v= 0 g=  0 d= 2 e=  1 h*= 2 x=  8 | dO= 2 dY= 0 q= 0 u= 1 uS= 1 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=   2 s9p=   29 | OK[9=1,9'=1,K=1,C=1]
Sw#14 St2(pair1,col3)            | F_1000000007 | m= 2 r= 16 | s= 0 n= 0 v= 0 g=  4 d= 6 e=  8 h*= 0 x= 32 | dO= 2 dY= 4 q= 0 u= 2 uS= 0 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=  34 s9p=  226 | OK[9=1,9'=1,K=1,C=1]
Sw#15 St3(pair1,gamma,pair2)     | F_{2^12} | m= 3 r= 22 | s= 0 n= 0 v= 0 g=  4 d= 7 e= 10 h*= 0 x= 38 | dO= 1 dY= 6 q= 1 u= 1 uS= 0 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=  43 s9p=  283 | OK[9=1,9'=1,K=1,C=1]
Sw#16 HK+St2(pair1)              | F_10007  | m= 5 r= 28 | s= 0 n= 0 v= 0 g=  1 d= 3 e=  5 h*= 3 x= 20 | dO= 1 dY= 2 q= 0 u= 0 uS= 0 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=  14 s9p=  130 | OK[9=1,9'=1,K=1,C=1]
Sw#17 HK(pair1,gamma)            | F_10007  | m= 3 r= 18 | s= 0 n= 0 v= 0 g=  2 d= 5 e=  2 h*= 2 x= 18 | dO= 1 dY= 4 q= 0 u= 0 uS= 0 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=  27 s9p=  121 | OK[9=1,9'=1,K=1,C=1]
Sw#18 St2(alpha,col3,pair2)      | F_10007  | m= 2 r= 17 | s= 0 n= 0 v= 0 g=  5 d= 6 e= 10 h*= 0 x= 37 | dO= 4 dY= 2 q= 0 u= 4 uS= 1 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=  29 s9p=  242 | OK[9=1,9'=1,K=1,C=1]
Sw#19 St3(col3)                  | F_1000000007 | m= 3 r= 20 | s= 0 n= 0 v= 0 g=  2 d= 4 e=  9 h*= 0 x= 28 | dO= 2 dY= 2 q= 0 u= 2 uS= 1 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=  18 s9p=  191 | OK[9=1,9'=1,K=1,C=1]
Sw#20 HK+St2(beta,alpha)         | F_{2^12} | m= 5 r= 28 | s= 0 n= 0 v= 0 g=  0 d= 2 e=  7 h*= 2 x= 20 | dO= 2 dY= 0 q= 0 u= 1 uS= 1 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=   2 s9p=  119 | OK[9=1,9'=1,K=1,C=1]
Sw#21 HK(gamma,gamma,alpha)      | F_10007  | m= 3 r= 18 | s= 0 n= 0 v= 0 g=  2 d= 6 e=  1 h*= 2 x= 18 | dO= 2 dY= 4 q= 0 u= 1 uS= 1 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=  28 s9p=  109 | OK[9=1,9'=1,K=1,C=1]
Sw#22 St2(col3)                  | F_10007  | m= 2 r= 14 | s= 0 n= 0 v= 0 g=  2 d= 4 e=  6 h*= 0 x= 22 | dO= 2 dY= 2 q= 0 u= 2 uS= 1 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=  18 s9p=  146 | OK[9=1,9'=1,K=1,C=1]
Sw#23 St3(pair2,col3)            | F_10007  | m= 3 r= 22 | s= 0 n= 0 v= 0 g=  4 d= 6 e= 11 h*= 0 x= 38 | dO= 2 dY= 4 q= 1 u= 3 uS= 1 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=  34 s9p=  271 | OK[9=1,9'=1,K=1,C=1]
Sw#24 HK+St2(pair1,pair1,pair1)  | F_1000000007 | m= 5 r= 32 | s= 0 n= 0 v= 0 g=  3 d= 9 e=  9 h*= 1 x= 40 | dO= 3 dY= 6 q= 0 u= 0 uS= 0 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=  42 s9p=  268 | OK[9=1,9'=1,K=1,C=1]
Sw#25 HK(col3)                   | F_{2^12} | m= 3 r= 18 | s= 0 n= 0 v= 0 g=  1 d= 5 e=  3 h*= 1 x= 18 | dO= 3 dY= 2 q= 0 u= 2 uS= 2 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=  16 s9p=   98 | OK[9=1,9'=1,K=1,C=1]
Sw#26 St2(gamma,gamma)           | F_10007  | m= 2 r= 13 | s= 0 n= 0 v= 0 g=  2 d= 4 e=  3 h*= 1 x= 17 | dO= 0 dY= 4 q= 0 u= 0 uS= 0 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=  26 s9p=  129 | OK[9=1,9'=1,K=1,C=1]
Sw#27 St3(pair2,pair1,alpha)     | F_10007  | m= 3 r= 22 | s= 0 n= 0 v= 0 g=  4 d= 6 e= 11 h*= 0 x= 38 | dO= 2 dY= 4 q= 1 u= 2 uS= 0 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=  34 s9p=  271 | OK[9=1,9'=1,K=1,C=1]
Sw#28 HK+St2(beta)               | F_10007  | m= 5 r= 27 | s= 0 n= 0 v= 0 g=  0 d= 1 e=  5 h*= 3 x= 15 | dO= 1 dY= 0 q= 0 u= 0 uS= 0 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=   1 s9p=   90 | OK[9=1,9'=1,K=1,C=1]
Sw#29 HK(alpha,pair2)            | F_1000000007 | m= 3 r= 18 | s= 0 n= 0 v= 0 g=  1 d= 5 e=  3 h*= 1 x= 18 | dO= 3 dY= 2 q= 1 u= 2 uS= 2 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=  16 s9p=   98 | OK[9=1,9'=1,K=1,C=1]
Sw#30 St2(gamma,col3,gamma)      | F_{2^12} | m= 2 r= 16 | s= 0 n= 0 v= 0 g=  4 d= 6 e=  8 h*= 0 x= 32 | dO= 2 dY= 4 q= 0 u= 2 uS= 1 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=  34 s9p=  226 | OK[9=1,9'=1,K=1,C=1]
Sw#31 St3(beta)                  | F_10007  | m= 3 r= 18 | s= 0 n= 0 v= 0 g=  0 d= 1 e=  8 h*= 0 x= 18 | dO= 1 dY= 0 q= 0 u= 0 uS= 0 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=   1 s9p=  123 | OK[9=1,9'=1,K=1,C=1]
Sw#32 HK+St2(alpha,alpha)        | F_10007  | m= 5 r= 28 | s= 0 n= 0 v= 0 g=  0 d= 3 e=  6 h*= 2 x= 20 | dO= 3 dY= 0 q= 0 u= 2 uS= 2 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=   3 s9p=  107 | OK[9=1,9'=1,K=1,C=1]
Sw#33 HK(beta,gamma,pair1)       | F_10007  | m= 3 r= 19 | s= 0 n= 0 v= 0 g=  2 d= 6 e=  4 h*= 1 x= 23 | dO= 2 dY= 4 q= 0 u= 1 uS= 1 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=  28 s9p=  150 | OK[9=1,9'=1,K=1,C=1]
Sw#34 St2(col3)                  | F_1000000007 | m= 2 r= 14 | s= 0 n= 0 v= 0 g=  2 d= 4 e=  6 h*= 0 x= 22 | dO= 2 dY= 2 q= 0 u= 2 uS= 1 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=  18 s9p=  146 | OK[9=1,9'=1,K=1,C=1]
Sw#35 St3(pair2,pair1)           | F_{2^12} | m= 3 r= 21 | s= 0 n= 0 v= 0 g=  3 d= 5 e= 10 h*= 0 x= 33 | dO= 1 dY= 4 q= 1 u= 1 uS= 0 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=  30 s9p=  243 | OK[9=1,9'=1,K=1,C=1]
Sw#36 HK+St2(beta,pair1,gamma)   | F_10007  | m= 5 r= 30 | s= 0 n= 0 v= 0 g=  2 d= 6 e=  7 h*= 2 x= 30 | dO= 2 dY= 4 q= 0 u= 1 uS= 1 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=  28 s9p=  199 | OK[9=1,9'=1,K=1,C=1]
Sw#37 HK(pair1)                  | F_10007  | m= 3 r= 17 | s= 0 n= 0 v= 0 g=  1 d= 3 e=  2 h*= 2 x= 13 | dO= 1 dY= 2 q= 0 u= 0 uS= 0 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=  14 s9p=   81 | OK[9=1,9'=1,K=1,C=1]
Sw#38 St2(beta,pair1)            | F_10007  | m= 2 r= 14 | s= 0 n= 0 v= 0 g=  2 d= 3 e=  7 h*= 0 x= 22 | dO= 1 dY= 2 q= 0 u= 0 uS= 0 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=  17 s9p=  158 | OK[9=1,9'=1,K=1,C=1]
Sw#39 St3(pair1,pair2,col3)      | F_1000000007 | m= 3 r= 24 | s= 0 n= 0 v= 0 g=  6 d= 8 e= 13 h*= 0 x= 48 | dO= 2 dY= 6 q= 1 u= 3 uS= 0 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=  50 s9p=  351 | OK[9=1,9'=1,K=1,C=1]
Sw#40 HK+St2(beta)               | F_{2^12} | m= 5 r= 27 | s= 0 n= 0 v= 0 g=  0 d= 1 e=  5 h*= 3 x= 15 | dO= 1 dY= 0 q= 0 u= 0 uS= 0 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=   1 s9p=   90 | OK[9=1,9'=1,K=1,C=1]

=====================================================================================================================================================================
SEARCH SUMMARY
=====================================================================================================================================================================
Total algorithms in search: 55
Violations of (9):      0
Violations of (9'):     0
Violations of pure-d:   0
Violations of Koszul:   0 (any k2 != 0: 0)
Violations of Controls: 0
Distribution of t_lam: [(0, 51), (1, 4)]
Distribution of d_Om:  [(0, 3), (1, 15), (2, 17), (3, 8), (4, 1), (5, 2), (6, 2), (23, 1), (24, 3), (37, 3)]
Distribution of p=tW:  [(0, 55)]
Elapsed time: 12.04 s
```

---

## 5. Fazit und offene Punkte

**hergeleitet (Prosa)** — Die empirische Prüfung über 163 vollständig Brent-, SC- und FE-verifizierte Bilinearverfahren (in Charakteristik $0$ über $\mathbb{Q}(z)$, über großen Primkörpern und in Charakteristik $2$) liefert keinerlei Gegenbeispiel zu (9), (9′) oder zur reinen $d$-Stratum-Schranke $4t_\lambda \le d_\Omega$ und bestätigt sämtliche bekannten Kontrollzeilen (`DIM1`, `DIM2`, `Q19`, `R43`, `(N0)`) sowie beide neuen Koszul-Identitäten aus Grenzanalyse §5.2. Darüber hinaus ergaben sich zwei exakte algebraische Nebenbefunde: (i) $k_2 \equiv 0$ charakteristikfrei für jede innere Kette $I \subseteq W \subseteq H$, wodurch $L = 6n - 8s + 3i - h_2 \le (n + 5v) - 3(s - i)$ folgt; (ii) jedes SC/FE-Verfahren mit $r \ge \frac{19}{3}m$ erfüllt (9) automatisch.

**offen** — Da sämtliche untersuchten realen Verfahren bei oder über der Yang-Schranke liegen ($r \ge 5m$), stützt das Ergebnis (9) lediglich empirisch und ersetzt keinen allgemeinen Beweis. Offen bleiben insbesondere: (a) die Gültigkeit von (9) auf hypothetischen Kurzverfahren mit $r < \frac{39}{8}m$ bzw. im engen Fenster $r < \frac{19}{3}m$ mit gleichzeitigem $t_\lambda > 0$; (b) ein echtes Verfahren mit $t_\lambda > 0$ und $\ker(u_\lambda|_{H_\lambda}) \ne 0$ zur nichttrivialen Prüfung von $p = t_W$; (c) eine unabhängige Gegenlesung der Prosaherleitung $k_2 \equiv 0$ und der Längenbarriere $r \ge \frac{19}{3}m$.
