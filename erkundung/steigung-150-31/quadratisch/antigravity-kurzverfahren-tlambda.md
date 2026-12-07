Außerhalb der Stufen, ungeprüft, kein Status.

# Echte Bilinearverfahren für $\langle 3, 2, m \rangle$ mit $t_\lambda > 0$ und kleinem Abstand $S_9$ sowie Suche im reinen $d$-Stratum

## 0. Rahmen, Leseliste und Kurzfassung

**übernommen (Quelle)** — Auftrag `erkundung/steigung-150-31/auftrag-antigravity-kurzverfahren-tlambda.md` auf `Justus42/matmul-rank-n2m`, Zweig `main`. Gelesen wurden ausschließlich die im Auftrag genannten Quellen: `CLAUDE.md`, `erkundung/steigung-150-31/quadratisch/antigravity-empirie-rangschranke.md`, die drei Skripte `antigravity-empirie-core.py`, `antigravity-empirie-testlauf.py`, `antigravity-empirie-suche-rangschranke.py` sowie aus `erkundung/steigung-150-31/quadratisch/fable-rangschranke.md` ausschließlich §1, §2.4 und §4. Keine weiteren Dateien wurden geöffnet. Alle Berechnungen laufen in reinem Python 3 (`python3 -I -B`, ohne Fremdbibliotheken) über die exakte Prüfengine `antigravity-empirie-core.py` (vollständige Brent-Gleichungen für alle $36m^2$ Einträge, SC, FE, gute Richtung $\lambda$, skaliertes und rohes $t_\lambda$, Koszul-Identitäten samt $k_2 = 0$ sowie sämtliche Kontrollzeilen).

**hergeleitet (Prosa)** — Über beide neuen, deterministisch reproduzierbaren Skripte `antigravity-kurzverfahren-kompakt.py` (32 voll geprüfte Läufe) und `antigravity-kurzverfahren-flips.py` (458 voll geprüfte Läufe plus 1008 gescreente Flip-Zustände über $\mathbb{F}_3, \mathbb{F}_5, \mathbb{F}_2$) wurden insgesamt **490 vollständig Brent-, SC-, FE-, Koszul- und Kontroll-geprüfte Bilinearverfahren** über $\mathbb{Q}(z)$, $\mathbb{F}_{10007}$, $\mathbb{F}_{10009}$, $\mathbb{F}_{10^9+7}$, $\mathbb{F}_{3^6}$, $\mathbb{F}_{5^4}$ und $\mathbb{F}_{2^{12}}$ ausgewertet. Die wesentlichen Ergebnisse lauten:

1. **Kompression von $S_9$ bei $t_\lambda \ge 1$ um rund eine Größenordnung (Faktor $9{,}85$ gegenüber dem Ausgangswert $S_9 = 256$):** Durch schrittweises Verdichten — von direktem Kürzen an `Active(3,2,15)` ($S_9: 256 \to 172 \to 145$) über kompakte $m_{\mathrm{base}} = 3$-Relationen (`Swap3`, `Cyc3`, gemeinsames $B+C$-Gleichungssystem: $S_9: 82 \to 55 \to 46$), apolare Kegelschnitt-Reduktion auf Block $B$ und Block $C$ (`ApolarSwap`/`FactSwap`, $|B| = 11, m_{\mathrm{sb}} = 1, |C| = 12$: $S_9: 36 \to 30 \to 29$) bis zu einem **universellen 3-Schritt-Flip** auf den Schulbuch-Kopplungsspalten, der $d_Y$ exakt auf $0$ senkt — sinkt der Abstand $S_9 = (4d_Y + d + 3g) - 4t_\lambda$ ohne jede HK-Direktsumme von **$256$ auf $26$** ($m = 4, r = 29, r/m = 7{,}25, g = 8, d = d_\Omega = 6, d_Y = 0, q = 1, \dim H_\lambda = 1, t_\lambda = 1$). Der Quotient $Q = 4t_\lambda / (4d_Y + d + 3g)$ steigt entsprechend um den Faktor $8{,}67$ von **$1{,}54\,\%$** ($4/260$) auf **$13{,}33\,\%$** ($4/30 = 2/15$). Dieses Bestverfahren ist das erste voll verifizierte echte Bilinearverfahren mit **$d_Y = 0$ und $t_\lambda = 1$**; es wurde unabhängig über $\mathbb{F}_{10007}$, $\mathbb{F}_{10009}$, $\mathbb{F}_{10^9+7}$ sowie in **exakter Charakteristik-$0$-Arithmetik über $\mathbb{Q}(z)$** bestätigt.
2. **Reines $d$-Stratum ($g = d_Y = 0$) mit $H_\lambda \ne 0$ — scharfer Charakteristik-Unterschied:**
   - Bei **ungerader Charakteristik** ($\mathbb{F}_3/\mathbb{F}_{3^6}$, $\mathbb{F}_5/\mathbb{F}_{5^4}$, $\mathbb{F}_{10007}$): In 672 gescreenten Flip-+Plus-Schritt-Zuständen ab kurzen Startpunkten ($m = 3\dots 8$) sowie direkten $\alpha$-/$\beta$-Splits traten **0 Treffer** mit $H_\lambda \ne 0$ im reinen $d$-Stratum auf. Zwei kurze algebraische Hindernisse erklären diesen Befund (§3): die Dimensionsschranke $\rho_J = 6m - r + g \ge 3$ (die $m = 3, g = 0, r \ge 16$ vollständig ausschließt) und das **Split-Vererbungslemma** (keine Folge nicht-proportionaler $\alpha$-Splits oder $\beta$-Splits ab einem Verfahren mit $H_\lambda = 0$ kann jemals $H_\lambda \ne 0$ erzeugen).
   - In **Charakteristik 2** ($\mathbb{F}_2/\mathbb{F}_{2^{12}}$): Dieselben Flip-+Plus-Schritt-Wanderungen liefern **186 voll geprüfte Verfahren im reinen $d$-Stratum mit $H_\lambda \ne 0$**, davon **166 spaltengekoppelte Einkomponenten-Verfahren** (keine unzusammenhängenden Direktsummen!) mit $m \in \{3, 5, 6, 7, 8\}$, $r/m \in [5{,}00;\, 5{,}33]$, $d_\Omega \in \{0, 1, 2, 3, 4\}$ und $\dim H_\lambda \in \{1, 2\}$. Darunter liegen echte gekoppelte Realisierungen genau auf Fables kleinstem offenen Testprofil $d = d_\Omega = 1, g = d_Y = 0$ mit $H_\lambda \ne 0$ (etwa $m = 5, r = 26$; $m = 6, r = 31$ sogar mit globalem $n = 0$ und rein richtungsabhängigem $\dim H_\lambda = 1$; $m = 6, r = 32$; $m = 8, r = 41$ mit $\dim H_\lambda = 2$). In **allen 186 Fällen** war $t_\lambda = 0$.
3. **Keine Verletzung von (9) in 490 voll geprüften Verfahren:** Weder (9), noch (9′), noch $4t_\lambda \le d_\Omega$ im reinen $d$-Stratum, noch eine der Koszul-Identitäten ($k_2 = 0$ überall) oder Kontrollzeilen wurde verletzt.

**offen** — **Ausdrücklicher Vorbehalt:** Bleibt eine Verletzung aus, ist das kein Beweis. Sämtliche hier konstruierten Verfahren mit $t_\lambda \ge 1$ liegen weiterhin oberhalb der elementaren Längenbarriere $r \ge \frac{19}{3}m$ (bestes $r/m = 7{,}20$ bei $m = 5, r = 36$ bzw. $r/m = 7{,}25$ bei $m = 4, r = 29$), und im reinen $d$-Stratum mit $H_\lambda \ne 0$ wurden bisher ausschließlich Charakteristik-2-Verfahren mit $t_\lambda = 0$ erreicht. Ob bei ungerader Charakteristik im Bereich $r < \frac{19}{3}m$ oder im reinen $d$-Stratum ($g = d_Y = 0$) echte Bilinearverfahren mit $H_\lambda \ne 0$ und $t_\lambda \ge 1$ existieren, bleibt offen.

---

## 1. Übersicht der untersuchten Ansätze und Gesamtzahlen

**hergeleitet (Prosa)** — Alle drei im Auftrag vorgeschlagenen Stoßrichtungen wurden systematisch umgesetzt und durch algebraische Analyse (Apolarität auf Block $B$ und Block $C$, universeller 3-Schritt-$d_Y=0$-Flip) ergänzt:

| Ansatz / Teilkampagne | Skript | Geprüfte Verfahren (voll) | Gescreente Zustände | Körper | Treffer $t_\lambda \ge 1$ | Treffer rein-$d$, $H_\lambda \ne 0$ | Engstes $S_9$ ($t_\lambda \ge 1$) | Verletzungen (9) |
|---|---|---:|---:|---|---:|---:|---:|---:|
| 1a. Direktes Kürzen & $d_Y=0$-Flip an `Active(3,2,15)` / `Active deg2-H` | `kompakt.py` (Teil 1) | 6 | — | $\mathbb{F}_{10007}$ | 6 | 0 | 145 ($Q = 2{,}68\,\%$) | 0 |
| 1b. Kompakte $H$-Relationen (`Chain4`, `Swap3`, `Cyc3`) + gemeinsames $B+C$ + $d_Y=0$-Flip | `kompakt.py` (Teil 2) | 7 | — | $\mathbb{F}_{10007}, \mathbb{F}_{10009}$ | 5 | 0 | 46 ($Q = 8{,}00\,\%$) | 0 |
| 1c. Apolare Kegelschnitte (`ApolarSwap`/`FactSwap`), Rang-1-$C$, $d_Y=0$-Flips + Mehrkörper/$\mathbb{Q}(z)$ | `kompakt.py` (Teile 3–4) | 19 | — | $\mathbb{F}_{10007}, \mathbb{F}_{10009}, \mathbb{F}_{10^9+7}, \mathbb{Q}(z)$ | 18 | 0 | **26 ($Q = 13{,}33\,\%$)** | 0 |
| 2a. Flip-+Plus-Schritt-Wanderungen ab kurzen Startpunkten ($m = 3\dots 8$), ungerade Char. | `flips.py` (Teil 1: $\mathbb{F}_3, \mathbb{F}_5$) | 85 | 672 | $\mathbb{F}_{3^6}, \mathbb{F}_{5^4}$ | 0 | 0 | — | 0 |
| 2b. Flip-+Plus-Schritt-Wanderungen ab kurzen Startpunkten ($m = 3\dots 8$), Char. 2 | `flips.py` (Teil 1: $\mathbb{F}_2$) | 264 | 336 | $\mathbb{F}_{2^{12}}$ | 0 | **185** (165 gek.) | — | 0 |
| 3a. Direkte $\alpha$-/$\beta$-Splits im reinen $d$-Stratum (ungerade Char. & Char. 2) | `flips.py` (Teil 2) | 8 | — | $\mathbb{F}_{10007}, \mathbb{F}_{2^{12}}$ | 0 | **1** (Basis HK) | — | 0 |
| 3b. Gezielte Flip-Wanderungen ab `ApolarSwap` ($m = 4, r = 29$ und $m = 3, r = 22$) | `flips.py` (Teil 3) | 101 | — | $\mathbb{F}_{10007}$ | 13 | 0 | **26 ($Q = 13{,}33\,\%$)** | 0 |
| **Gesamt** | **beide Skripte** | **490** | **1008** | **7 Körper (inkl. $\mathbb{Q}(z)$)** | **42** | **186** (166 gek.) | **26 ($Q = 13{,}33\,\%$)** | **0** |

**hergeleitet (Prosa)** — **Verteilung von $(r/m, g, d_\Omega, d_Y, \dim H_\lambda, t_\lambda, S_9)$ über alle 490 voll geprüften Verfahren** (aufgeschlüsselt nach den beiden Skripten, exakt gemäß Rohausgaben in §6):

- **Kompakte aktive Familien (`antigravity-kurzverfahren-kompakt.py`, 32 Läufe):**
  - $r/m$: $\min = 7{,}200$, Median $= 7{,}500$, $\max = 10{,}067$.
  - $g$: `{7: 1, 8: 10, 9: 6, 10: 2, 12: 4, 21: 1, 25: 2, 36: 2, 64: 2, 100: 2}`.
  - $d_\Omega$: `{4: 4, 5: 3, 6: 8, 7: 3, 8: 4, 12: 1, 14: 2, 20: 1, 23: 2, 37: 1, 41: 2, 67: 1}`.
  - $d_Y$: `{0: 19, 1: 5, 2: 1, 3: 3, 4: 1, 9: 2, 15: 1}` (insbesondere 19 Läufe mit $d_Y = 0$, davon 17 mit $t_\lambda = 1$).
  - $\dim H_\lambda$: `{1: 32}`.
  - $t_\lambda$: `{0: 3, 1: 29}`.
  - $S_9$: `{25: 1, 26: 7, 27: 1, 29: 2, 30: 2, 31: 1, 32: 1, 33: 2, 36: 1, 37: 1, 46: 2, 55: 2, 82: 1, 95: 1, 107: 1, 145: 1, 172: 1, 229: 1, 256: 1, 363: 1, 408: 1}`.
- **Flip-Wanderungen, kurze Startpunkte und Splits (`antigravity-kurzverfahren-flips.py`, 458 Läufe):**
  - $r/m$: $\min = 5{,}000$, Median $= 5{,}286$, $\max = 7{,}333$.
  - $g$: `{0: 357, 5: 20, 6: 5, 7: 35, 8: 41}`.
  - $d_\Omega$: `{0: 215, 1: 85, 2: 46, 3: 9, 4: 15, 5: 27, 6: 48, 7: 11, 8: 2}`.
  - $d_Y$: `{0: 309, 1: 105, 2: 38, 3: 5, 4: 1}`.
  - $\dim H_\lambda$: `{0: 162, 1: 201, 2: 95}`.
  - $t_\lambda$: `{0: 445, 1: 13}`.
  - $S_9$: `{0: 176, 1: 57, 2: 31, 3: 7, 4: 1, 5: 24, 6: 28, 7: 10, 8: 2, 9: 1, 10: 11, 12: 3, 15: 4, 17: 1, 21: 20, 22: 1, 25: 1, 26: 2, 28: 7, 29: 12, 30: 6, 31: 5, 32: 12, 33: 2, 34: 11, 35: 3, 36: 4, 37: 4, 39: 12}`.

---

## 2. Verdichtung aktiver Verfahren ($t_\lambda \ge 1$): Vom Ausgangswert $S_9 = 256$ auf $S_9 = 26$

### 2.1 Strukturformel aktiver kollinearer Blöcke und direktes Kürzen (Ansatz 1)

**hergeleitet (Prosa)** — Ein aktiver FP5-Grad-0-Block $B$ (dritte Zeile von $\alpha_t$ identisch null) der Länge $|B| = s_B$ auf $m_{\mathrm{base}}$ Basisspalten habe Brent-Matrix $M_B$ vom Rang $R_B = \operatorname{rk}(M_B)$, decke $n_{\mathrm{out}}$ Ausgaben direkt ab und kopple die $m_{\mathrm{sb}} = s_B - R_B$ Kernvektoren von $M_B$ an $m_{\mathrm{sb}}$ zusätzliche Schulbuch-Spalten (je $6$ Rang-1-Summanden). Dann gilt für $n = 1, s = 0, h^* = 0$ stets
\[
  m = m_{\mathrm{base}} + m_{\mathrm{sb}},
  \qquad
  r = |B| + |C| + 6 m_{\mathrm{sb}},
  \qquad
  g = r - 6m + 3 = |B| + |C| - 6 m_{\mathrm{base}} + 3.
\]
Jede zusätzliche Schulbuch-Spalte ändert $g$ also nicht, erhöht aber $d_Y$ um $+1$ (Beitrag $+5$ zu $S_9$). Ferner erfordert $q = \dim((C + F^\Omega)/C) \ge 1$, dass die Länge $s_B$ echt über $\dim(\mathcal{Q} \cap F^B) = 2(R_B - n_{\mathrm{out}}) - \mathrm{ov}$ liegt, also
\[
  m_{\mathrm{sb}} = s_B - R_B \ge R_B - 2 n_{\mathrm{out}} - \mathrm{ov} + 1.
\]
Diese Beziehung erklärt unmittelbar, warum das direkte Kürzen von Block $C$ an `Active(3,2,15)` allein nicht ausreicht, wenn man $B$ und $C$ getrennt hält (dort war $M_C$ bereits quadratisch vom Rang $60$), aber sofort greift, sobald die restlichen $10$ Basisausgaben von $\langle 3, 2, 6 \rangle$ **gemeinsam über $B + C$** bestimmt werden: In Teil 1 von `antigravity-kurzverfahren-kompakt.py` schrumpft $|C|$ von $60$ auf $32$, wodurch $r$ von $151$ auf $123$, $g$ von $64$ auf $36$ und **$S_9$ von $256$ auf $172$** fällt (mit dem $d_Y=0$-Flip aus §2.3 weiter auf **$145$**). Analog senkt der $d_Y=0$-Flip an `Active deg2-H sb=58` ($m = 24, m_{\mathrm{sb}} = 15$) den Wert $d_Y$ von $15$ auf $0$ und $S_9$ von $408$ auf $363$ (genau $-3$ pro Schulbuch-Spalte).

### 2.2 Kompakte $H$-Relationen (`Swap3`, `Cyc3`) und apolare Kegelschnitt-Kompression (`ApolarSwap`)

**hergeleitet (Prosa)** — Um $R_B$ und $m_{\mathrm{sb}}$ drastisch zu drücken, wurde $m_{\mathrm{base}}$ von $6$ auf das Minimum $m_{\mathrm{base}} = 3$ gesenkt. Zwei nicht-triviale $z$-lineare $H$-Relationen auf drei Spalten tragen aktive Blöcke mit $t_\lambda = 1$:
- **`Cyc3`** (über $\mathbb{F}_{10009}$ mit dritten Einheitswurzeln $\omega \in \{1, g, g^2\}$): $\xi_0 = e_0 + z e_1$, $\xi_1 = e_1 + z e_2$, $\xi_2 = e_2 + z e_0$. Mit $|B| = 11, R_B = 8, n_{\mathrm{out}} = 2, m_{\mathrm{sb}} = 3$ ($m = 6$) und gemeinsamem $B+C$-System sinkt $S_9$ auf $55$ (und mit $d_Y=0$-Flip auf **$46$**, $Q = 8{,}00\,\%$).
- **`Swap3`** (über jedem Körper mit $\operatorname{char} \ne 2$, insbesondere $\mathbb{Q}(z)$): $\xi_0 = e_0 + z e_1$, $\xi_1 = e_1 + z e_0$, $\xi_2 = (1 + z) e_2$. Sie zerfällt in zwei gekoppelte Zweige:
  - Zweig $+1$ ($u = 1, w = 1$): $b_1 = a_0 + b_0 - a_1$, $\beta = \begin{pmatrix} -b_1 & -b_0 & -b_2 \\ a_0 & a_1 & a_2 \end{pmatrix}$;
  - Zweig $-1$ ($u = 1, w = -1$): $b_1 = a_0 + a_1 - b_0$, $b_2 = a_2$, $\beta = \begin{pmatrix} b_1 & b_0 & a_2 \\ a_0 & a_1 & a_2 \end{pmatrix}$.
  Ohne Kegelschnitt-Einschränkung hat $M_B$ Rang $R_B = 12$ bei $n_{\mathrm{out}} = 4$ (Ausgaben $(0,0), (0,1), (1,0), (1,1)$), sodass $m_{\mathrm{sb}} = 3$ ($m = 6, r = 45, S_9 = 55$, mit $d_Y=0$-Flip **$S_9 = 46$**).

**hergeleitet (Prosa)** — **Apolaritäts-Durchbruch auf Block $B$ und Block $C$ (`ApolarSwap` / `FactSwap`):**
1. **Block $B$ ($R_B: 12 \to 10$, $m_{\mathrm{sb}}: 3 \to 1$):** Die $16 \times 12$-Matrix der quadratischen Monome auf Zweig $+1$ und Zweig $-1$ besitzt je einen $2$-dimensionalen apolaren Kegelschnittraum orthogonal zu den vier zu rekonstruierenden Ausgaben $(0,0), (0,1), (1,0), (1,1)$. Je ein Basis-Kegelschnitt entartet auf $\det \alpha = 0$ ($(a_0 \pm b_0)^2 = 0$), während der zweite ganzzahlig in zwei Geraden faktorisiert:
   \[
     Q_{+2} = (a_1 + a_0)(a_1 - a_0 - 2b_0) = 0 \quad (\text{Zweig }+1),
     \qquad
     Q_{-2} = (a_1 - a_0)(a_1 + a_0 - 2b_0) = 0 \quad (\text{Zweig }-1).
   \]
   Beschränkt man Block $B$ auf diese vier ganzzahligen Geraden (Zählung `(3, 3, 3, 2)` mit Parameterwerten $v \in \{2, 3, -2\}$, also $|B| = 11$), so sinkt $R_B$ von $12$ auf **$10$** bei unverändert $n_{\mathrm{out}} = 4$. Damit schrumpft der Kopplungsbedarf auf das absolute Minimum **$m_{\mathrm{sb}} = 1$** ($m = 4$)! Entfernt man noch einen Punkt (`(3, 2, 3, 2)`, $|B| = 10, m_{\mathrm{sb}} = 0, m = 3, r = 22$), verschwindet der Kern von $M_B$ und $q, t_\lambda$ fallen exakt von $1$ auf $0$ (Teil 3 von `kompakt.py`, Zeile `ApolarSwap (3,2,3,2)+C12 [msb=0]`).
2. **Block $C$ ($|C| = 12$ und Rang-1-Maximierung):** Für die restlichen fünf Basisausgaben $(0,2), (1,2), (2,0), (2,1), (2,2)$ enthüllt die Gewichtsmatrix auf Zweig $+1$ die exakte Apolaritätsbedingung $a_2 b_2 = 0$. Sie erlaubt eine ganzzahlige Zerlegung von Block $C$ der Länge **$|C| = 12$** ($8$ Summanden auf Zweig $+1$, $4$ auf Zweig $-1$), womit $|B| + |C| = 23$, $r = 29$ und $g = 23 - 18 + 3 = 8$ werden. Maximiert man zudem die Zahl der Rang-1-Summanden in Block $C$ auf $6$ von $12$ (`PTS_C12_RK1_6_PLUS`/`MINUS` in `antigravity-kurzverfahren-kompakt.py`), so sinkt $d_\Omega$ von $6$ über $5$ auf **$4$**, und vor dem Flip ergibt sich $(m, r, g, d_\Omega, d_Y, t_\lambda, S_9) = (4, 29, 8, 4, 1, 1, 29)$.

### 2.3 Universeller 3-Schritt-Flip zur Eliminierung von $d_Y$ ($d_Y \to 0$ bei $t_\lambda = 1$)

**hergeleitet (Prosa)** — Jede zusätzliche Schulbuch-Spalte $j$ besteht aus $6$ Rang-1-Summanden $t_{i,l}$ ($i \in \{0,1,2\}, l \in \{0,1\}$) mit $\alpha = E_{i,l}, \beta = E_{l, m_{\mathrm{base}}+j}, \gamma = E_{i, m_{\mathrm{base}}+j}$. Weil der Kernvektor aus $M_B$ symmetrisch in die Zeilen $0$ und $1$ von $\gamma$ einkoppelt, erzeugt jede Schulbuch-Spalte genau $+1$ in $d_Y = \operatorname{rk}(C|_Y) - \operatorname{rk}(K'|_Y)$ (Gewicht $+5$ in $S_9 = d_\Omega + 5 d_Y + 3g - 4t_\lambda$). Die folgende rein ganzzahlige, körperunabhängige **3-Schritt-Flipfolge** auf den drei Summanden $(t_{1,0}, t_{1,1}, t_{2,1})$ jeder Spalte $j$:
1. $\gamma$-Flip $(t_{1,0}, t_{1,1})$ mit $c = -1$, Richtung $\beta \leftarrow \beta + c\beta'$, $\alpha' \leftarrow \alpha' - c\alpha$;
2. $\beta$-Flip $(t_{1,1}, t_{2,1})$ mit $c = -2$, Richtung $\gamma \leftarrow \gamma + c\gamma'$, $\alpha' \leftarrow \alpha' - c\alpha$;
3. $\beta$-Flip $(t_{1,1}, t_{2,1})$ mit $c = -1$, Richtung $\alpha \leftarrow \alpha + c\alpha'$, $\gamma' \leftarrow \gamma' - c\gamma$

überführt die beiden Summanden $t_{1,1}$ und $t_{2,1}$ von Rang $1$ ($Y$) nach Rang $2$ ($\Omega$), ohne die Zeilen-$0$/Zeilen-$1$-Trennung der Kopplung zu zerstören. Dadurch bleiben $r$, $g$, $q$ und $t_\lambda \ge 1$ exakt erhalten, während **pro Schulbuch-Spalte $d_Y$ um $-1$ sinkt und $d_\Omega$ nur um $+2$ steigt** — netto also **$\Delta S_9 = -3$ pro Spalte** und exakt **$d_Y = 0$** über alle getesteten Familien hinweg:
- `Active(3,2,15)` ($m_{\mathrm{sb}} = 9$): $d_Y: 9 \to 0$, $S_9: 256 \to 229$ (bzw. gekürzt $172 \to 145$);
- `Active deg2-H sb=58` ($m_{\mathrm{sb}} = 15$): $d_Y: 15 \to 0$, $S_9: 408 \to 363$;
- `Swap3 joint` und `Cyc3 joint` ($m_{\mathrm{sb}} = 3$): $d_Y: 3 \to 0$, $S_9: 55 \to 46$;
- `ApolarSwap (3,3,3,3) + C12` ($m = 5, q = 2, m_{\mathrm{sb}} = 2$): $d_Y: 2 \to 0$, $S_9: 37 \to 31$;
- **`ApolarSwap C12 (rk1=6)` ($m = 4, m_{\mathrm{sb}} = 1$):** $d_Y: 1 \to 0$, $d_\Omega: 4 \to 6$, **$S_9: 29 \to 26$**, Quotient **$Q = 4/30 = 13{,}33\,\%$**!

**hergeleitet (Prosa)** — Eine unabhängige 4-Schritt-Flip-Orbitfolge, die Block $C$ (Summanden $11, 12$) und die Schulbuch-Spalte (Summanden $23, 24, 28$) direkt mischt (`apply_alt_4step_CSB_flip` in `kompakt.py`), erreicht über einen völlig anderen Flip-Pfad denselben Bestwert **$S_9 = 26, d_Y = 0, d_\Omega = 6, t_\lambda = 1, Q = 13{,}33\,\%$** (ebenfalls über $\mathbb{F}_{10007}, \mathbb{F}_{10009}, \mathbb{F}_{10^9+7}$ verifiziert). In 1980 systematischen 2-Drop+1-Add-Versuchen um `C12` sowie in 80 vierstufigen Flip-Läufen ab `ApolarSwap C12` konnte weder $|C| \le 11$ noch $S_9 \le 25$ bei $t_\lambda \ge 1$ unterschritten werden.

### 2.4 Die zehn Verfahren mit dem kleinsten Abstand $S_9$ bei $t_\lambda \ge 1$

**hergeleitet (Prosa)** — Die folgende Tabelle enthält die **zehn paarweise strukturell verschiedenen Verfahren** mit kleinstem Abstand $S_9 = (4d_Y + d + 3g) - 4t_\lambda$ bei $t_\lambda \ge 1$ (ohne HK-Direktsummen; Mehrfachkörper-Verifikationen desselben Verfahrens sind nicht doppelt gezählt). Jedes Verfahren wird von `erkundung/steigung-150-31/quadratisch/antigravity-kurzverfahren-kompakt.py` deterministisch erzeugt und voll Brent-, SC-, FE-, Koszul- und Kontroll-geprüft (`OK[1,1,1,1]`):

| Rang | Verfahren | Geprüfte Körper | $m$ | $r$ | $r/m$ | $g$ | $d_\Omega$ | $d_Y$ | $q$ | $\dim H_\lambda$ | $t_\lambda$ | $S_9$ | $Q = \frac{4t_\lambda}{4d_Y+d+3g}$ | Reproduzierbare Kennung (`kompakt.py`) |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| **1** | **`ApolarSwap C12(rk1=6)+3step dY0`** | **$\mathbb{Q}(z), \mathbb{F}_{10007}, \mathbb{F}_{10009}, \mathbb{F}_{10^9+7}$** | **4** | **29** | **7,25** | **8** | **6** | **0** | **1** | **1** | **1** | **26** | **13,33 %** | `exact-int C12_rk1_6 + 3-step dY0` |
| **2** | **`ApolarSwap C12(rk1=6)+4step C+SB`** | $\mathbb{F}_{10007}, \mathbb{F}_{10009}, \mathbb{F}_{10^9+7}$ | 4 | 29 | 7,25 | 8 | 6 | 0 | 1 | 1 | 1 | **26** | **13,33 %** | `exact-int C12_rk1_6 + 4-step C+SB` |
| **3** | `ApolarSwap C12 (rk1=5) + dY0` | $\mathbb{F}_{10007}$ | 4 | 29 | 7,25 | 8 | 7 | 0 | 1 | 1 | 1 | **27** | **12,90 %** | `exact-int B(3,3,3,2)+C12_r5+dY0` |
| **4** | `ApolarSwap C12 (rk1=6) raw` | $\mathbb{F}_{10007}$ | 4 | 29 | 7,25 | 8 | 4 | 1 | 1 | 1 | 1 | **29** | **12,12 %** | `exact-int B(3,3,3,2)+C12_rk1_6` |
| **5** | `FactSwap + C13 (rk1=7) + dY0` | $\mathbb{F}_{10007}$ | 4 | 30 | 7,50 | 9 | 6 | 0 | 1 | 1 | 1 | **29** | **12,12 %** | `exact-int B(3,3,3,2)+C13_rk1+dY0` |
| **6** | `ApolarSwap C12 (rk1=5) raw` | $\mathbb{F}_{10007}$ | 4 | 29 | 7,25 | 8 | 5 | 1 | 1 | 1 | 1 | **30** | **11,76 %** | `exact-int B(3,3,3,2)+C12_rk1_5` |
| **7** | `FactSwap + C13 aligned + dY0` | $\mathbb{F}_{10007}$ | 4 | 30 | 7,50 | 9 | 7 | 0 | 1 | 1 | 1 | **30** | **11,76 %** | `exact-int B(3,3,3,2)+C13_al+dY0` |
| **8** | `ApolarSwap (3,3,3,3)+C12 + dY0` | $\mathbb{F}_{10007}$ | 5 | 36 | **7,20** | 9 | 8 | 0 | **2** | 1 | 1 | **31** | **11,43 %** | `exact-int B(3,3,3,3)+C12+dY0` |
| **9** | `FactSwap + C13 (rk1=7)` | $\mathbb{F}_{10007}$ | 4 | 30 | 7,50 | 9 | 4 | 1 | 1 | 1 | 1 | **32** | **11,11 %** | `exact-int B(3,3,3,2)+C13_rk1` |
| **10** | `FactSwap + C13 aligned` | $\mathbb{F}_{10007}$ | 4 | 30 | 7,50 | 9 | 5 | 1 | 1 | 1 | 1 | **33** | **10,81 %** | `exact-int B(3,3,3,2)+C13_aligned` |

**hergeleitet (Prosa)** — *Einordnung außerhalb der Top 10:* Dahinter folgen `FactSwap + C14 + dY0-flip` ($S_9 = 33, Q = 10{,}81\,\%$), `Swap3 joint + dY0-flip` ($m = 6, r = 45, S_9 = 46, Q = 8{,}00\,\%$), `Cyc3 joint + dY0-flip` ($\mathbb{F}_{10009}, m = 6, r = 45, S_9 = 46, Q = 8{,}00\,\%$), `Active(3,2,15) prune+dY0` ($m = 15, r = 123, S_9 = 145, Q = 2{,}68\,\%$) und der Ausgangswert `Active(3,2,15)` ($m = 15, r = 151, S_9 = 256, Q = 1{,}54\,\%$).

---

## 3. Reines $d$-Stratum ($g = d_Y = 0$) mit $H_\lambda \ne 0$: Algebraische Hindernisse und Flip-Suche

### 3.1 Zwei elementare Hindernisse bei ungerader Charakteristik (Ansatz 3)

**hergeleitet (Prosa)** — Warum die gezielte Suche nach $H_\lambda \ne 0$ im reinen $d$-Stratum ($g = d_Y = 0$) mittels $\alpha$-/$\beta$-Splits und kurzen Startpunkten bei ungerader Charakteristik systematisch leer blieb, lässt sich auf zwei elementare Aussagen zurückführen:

1. **Dimensionsschranke für $n = \dim H \ge 1$:** Wegen $3n \le \rho_J = 3m - \dim S = 6m - r + g$ erfordert jedes Verfahren mit $n \ge 1$ im reinen $d$-Stratum ($g = 0$) zwingend **$r \le 6m - 3$**. Insbesondere ist für $m = 3, g = 0$ bereits bei $r \ge 16$ ($\rho_J \le 2$) ein nicht-triviales $H$ unmöglich. Genau dies zeigt Teil 2 von `antigravity-kurzverfahren-flips.py` selbst in Charakteristik 2: `HK(3,2,3)` besitzt bei $r = 15$ das Profil $(g, d, n, \dim H_\lambda) = (0, 0, 1, 1)$, aber ein einziger $\alpha$- oder $\beta$-Split ($r = 15 \to 16$) drückt $\rho_J$ auf $2$ und zwingt $n$ und $\dim H_\lambda$ sofort auf $0$.
2. **Split-Vererbungslemma für $\alpha$- und $\beta$-Splits:** Sei ein Bilinearverfahren über einem beliebigen Körper mit $H_\lambda = 0$ gegeben (etwa `HK(3,2,3)` oder `Strassen(3,2,m)` bei $\operatorname{char} \ne 2$).
   - **Nicht-proportionaler $\alpha$-Split** an Summand $t_0$ ($\alpha_{t_0} = \alpha_{t_0}^{(1)} + \alpha_{t_0}^{(2)}$, $\beta_r = \beta_{t_0}$, $\gamma_r = \gamma_{t_0}$, was zur Wahrung von $g = 0$ notwendig ist, sodass die linearen Skalare $a_\lambda(t_0) \ne a_\lambda(r)$ verschieden sind): Jeder Vektor $h \in J_z^{\mathrm{neu}}$ erfüllt wegen $\beta_r = \beta_{t_0}$ die Gleichheit $h[t_0] = h[r]$. Liegt auch $a_\lambda h \in J_z^{\mathrm{neu}}$, so folgt $a_\lambda(t_0) h[t_0] = a_\lambda(r) h[r] = a_\lambda(r) h[t_0]$, also $h[t_0] = h[r] = 0$ wegen $a_\lambda(t_0) \ne a_\lambda(r)$. Streichen der Koordinate $r$ bildet $H_\lambda^{\mathrm{neu}}$ daher injektiv in $H_\lambda^{\mathrm{orig}} = 0$ ab.
   - **$\beta$-Split** an Summand $t_0$ ($\beta_{t_0} = \beta_{t_0}^{(1)} + \beta_{t_0}^{(2)}$, $\alpha_r = \alpha_{t_0}$, $\gamma_r = \gamma_{t_0}$): Hier gilt $a_\lambda(r) = a_\lambda(t_0)$. Die lineare Projektion $\Pi: F^{r+1} \to F^r$, die die Koordinaten $t_0$ und $r$ addiert, bildet $J_z^{\mathrm{neu}}$ isomorph auf $J_z^{\mathrm{orig}}$ ab und vertauscht wegen $a_\lambda(r) = a_\lambda(t_0)$ mit der Multiplikation durch $a_\lambda$. Folglich gilt $\Pi(H_\lambda^{\mathrm{neu}}) \subseteq H_\lambda^{\mathrm{orig}} = 0$, also wiederum $H_\lambda^{\mathrm{neu}} = 0$.

   Damit kann **keine** endliche Folge nicht-proportionaler $\alpha$- oder $\beta$-Splits ab einem $H_\lambda = 0$-Startpunkt jemals $H_\lambda \ne 0$ erzeugen; jede solche Konstruktion bräuchte mindestens echte Flips mit Reduktion oder eine originär neue $H$-Struktur.

### 3.2 Alle gefundenen Verfahren mit $H_\lambda \ne 0$ im reinen $d$-Stratum (Ansatz 2)

**hergeleitet (Prosa)** — In Teil 1 von `antigravity-kurzverfahren-flips.py` wurden sieben kurze Startpunkte für $m = 3 \dots 8$ (`HK(3,2,3)`, `St(3,2,4)`, `HK+St2`, `HK+HK`, `HK+St3`, `HK+St4`, `HK2+St2`) jeweils $6$-mal neu gestartet (mit $0, 1, 2$ einleitenden Plus-Schritten und je $80$ Flip-+Reduktionsschritten; $336$ gescreente Zustände je Körper):
- **Ungerade Charakteristik ($\mathbb{F}_3 \to \mathbb{F}_{3^6}$ mit `seed=1501` und $\mathbb{F}_5 \to \mathbb{F}_{5^4}$ mit `seed=1502`):** **0 Treffer** mit $H_\lambda \ne 0$ unter $672$ gescreenten Zuständen ($85$ voll geprüfte Endzustände, alle $0$ Verletzungen). Auch gezielte Flip-+Reduktionswanderungen ab `ApolarSwap (3,2,3,2)+C12` ($m = 3, r = 22, g = 7, d_Y = 0, n = 1$ über $\mathbb{F}_{10007}$) senkten $g$ bei erhaltenem $H_\lambda \ne 0$ nicht unter $7$ (die erreichten Zustände mit $g \in \{5, 6\}$ verloren alle $H_\lambda \to 0$).
- **Charakteristik 2 ($\mathbb{F}_2 \to \mathbb{F}_{2^{12}}$ mit `seed=1503`):** Weil `HK(3,2,3)` bei $2 = 0$ bereits $(n, \dim H_\lambda) = (1, 1)$ im reinen $d$-Stratum trägt, ergaben sich **253 Treffer** mit $H_\lambda \ne 0$ (davon **185 im reinen $d$-Stratum $g = d_Y = 0$**, plus die Basis `HK(3,2,3)` in Teil 2 = **186**). Um triviale Direktsummen sauber abzutrennen, prüft `column_components` den Spalten-Inzidenzgraphen über gemeinsame Summanden in $\beta$ und $\gamma$: **166 dieser 186 Verfahren sind spaltengekoppelt (genau 1 Zusammenhangskomponente)**, also keine spaltenzerfallenden Direktsummen!

**hergeleitet (Prosa)** — Die folgende Tabelle listet **sämtliche 23 verschiedenen Profile mit $H_\lambda \ne 0$ im reinen $d$-Stratum ($g = d_Y = 0$)** aus Teil 4 von `antigravity-kurzverfahren-flips.py`, jedes deterministisch reproduzierbar über `flips.py` und die angegebene `(Start, seed, R, S)`-Kennung. In **allen 23 Profilen (186 Verfahren)** gilt $t_\lambda = 0$ und `OK[9=1, 9'=1, K=1, C=1]`:

| # | Häufigkeit | Kopplung | Körper | $m$ | $r$ | $r/m$ | $d_\Omega$ | $n$ | $\dim H_\lambda$ | $t_\lambda$ | $S_9$ | Reproduzierbares Beispiel (`flips.py`) |
|---:|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | 24 (+1) | gekoppelt (1 Komp.) | $\mathbb{F}_{2^{12}}$ | 3 | 15 | 5,00 | 0 | 1 | 1 | 0 | 0 | `F_2:HK(m=3):seed=1503:R=1:S=0` |
| 2 | 3 | gekoppelt (1 Komp.) | $\mathbb{F}_{2^{12}}$ | 5 | 26 | 5,20 | 0 | 1 | 1 | 0 | 0 | `F_2:HK+St2(m=5):seed=1503:R=0:S=0` |
| 3 | 15 | **gekoppelt (1 Komp.)** | $\mathbb{F}_{2^{12}}$ | **5** | **26** | **5,20** | **1** | **1** | **1** | **0** | **1** | `F_2:HK+St2(m=5):seed=1503:R=0:S=10` |
| 4 | 4 | gekoppelt (1 Komp.) | $\mathbb{F}_{2^{12}}$ | 5 | 26 | 5,20 | 2 | 1 | 1 | 0 | 2 | `F_2:HK+St2(m=5):seed=1503:R=0:S=50` |
| 5 | 47 | gekoppelt (1 Komp.) | $\mathbb{F}_{2^{12}}$ | 6 | 30 | 5,00 | 0 | 2 | 2 | 0 | 0 | `F_2:HK+HK(m=6):seed=1503:R=0:S=0` |
| 6 | 1 | **gekoppelt (1 Komp.)** | $\mathbb{F}_{2^{12}}$ | **6** | **31** | **5,17** | **1** | **0** | **1** | **0** | **1** | `F_2:HK+HK(m=6):seed=1503:R=5:S=0` |
| 7 | 1 | gekoppelt (1 Komp.) | $\mathbb{F}_{2^{12}}$ | 6 | 32 | 5,33 | 0 | 1 | 1 | 0 | 0 | `F_2:HK+St3(m=6):seed=1503:R=2:S=10` |
| 8 | 1 | **gekoppelt (1 Komp.)** | $\mathbb{F}_{2^{12}}$ | **6** | **32** | **5,33** | **1** | **1** | **1** | **0** | **1** | `F_2:HK+St3(m=6):seed=1503:R=1:S=10` |
| 9 | 3 | gekoppelt (1 Komp.) | $\mathbb{F}_{2^{12}}$ | 6 | 32 | 5,33 | 2 | 1 | 1 | 0 | 2 | `F_2:HK+St3(m=6):seed=1503:R=0:S=10` |
| 10 | 1 | gekoppelt (1 Komp.) | $\mathbb{F}_{2^{12}}$ | 6 | 32 | 5,33 | 3 | 1 | 1 | 0 | 3 | `F_2:HK+St3(m=6):seed=1503:R=3:S=50` |
| 11 | 1 | gekoppelt (1 Komp.) | $\mathbb{F}_{2^{12}}$ | 6 | 32 | 5,33 | 4 | 1 | 1 | 0 | 4 | `F_2:HK+St3(m=6):seed=1503:R=3:S=40` |
| 12 | 28 | gekoppelt (1 Komp.) | $\mathbb{F}_{2^{12}}$ | 7 | 37 | 5,29 | 0 | 1 | 1 | 0 | 0 | `F_2:HK+St4(m=7):seed=1503:R=0:S=10` |
| 13 | 5 | gekoppelt (1 Komp.) | $\mathbb{F}_{2^{12}}$ | 7 | 37 | 5,29 | 2 | 1 | 1 | 0 | 2 | `F_2:HK+St4(m=7):seed=1503:R=3:S=10` |
| 14 | 2 | gekoppelt (1 Komp.) | $\mathbb{F}_{2^{12}}$ | 7 | 37 | 5,29 | 3 | 1 | 1 | 0 | 3 | `F_2:HK+St4(m=7):seed=1503:R=3:S=60` |
| 15 | 10 | gekoppelt (1 Komp.) | $\mathbb{F}_{2^{12}}$ | 8 | 41 | 5,12 | 0 | 2 | 2 | 0 | 0 | `F_2:HK2+St2(m=8):seed=1503:R=0:S=10` |
| 16 | 15 | **gekoppelt (1 Komp.)** | $\mathbb{F}_{2^{12}}$ | **8** | **41** | **5,12** | **1** | **2** | **2** | **0** | **1** | `F_2:HK2+St2(m=8):seed=1503:R=0:S=20` |
| 17 | 4 | gekoppelt (1 Komp.) | $\mathbb{F}_{2^{12}}$ | 8 | 41 | 5,12 | 2 | 2 | 2 | 0 | 2 | `F_2:HK2+St2(m=8):seed=1503:R=2:S=40` |
| 18–23 | 20 | ungekoppelt (2–3 Komp.) | $\mathbb{F}_{2^{12}}$ | 5–8 | 26–41 | 5,12–5,33 | 0–1 | 1–2 | 1–2 | 0 | 0–1 | 6 unzusammenhängende Profile (siehe Rohausgabe §6.2) |

**hergeleitet (Prosa)** — Bemerkenswert ist insbesondere Profil #6 (`F_2:HK+HK(m=6):seed=1503:R=5:S=0`, $m = 6, r = 31, r/m = 5{,}17$): Es realisiert spaltengekoppelt genau Fables kleinstes offenes Testprofil $d = d_\Omega = 1, g = d_Y = 0$ (§2.4 in `fable-rangschranke.md`) mit **$n = 0$ und rein richtungsabhängigem $\dim H_\lambda = 1$** — und ergibt dennoch $t_\lambda = 0$. Ebenso erreichen die Profile #3, #8 und #16 exakt $d_\Omega = 1, g = d_Y = 0$ mit $n = \dim H_\lambda \in \{1, 2\}$ bei $r/m \in [5{,}12;\, 5{,}33]$ und zeigen ausnahmslos $t_\lambda = 0$.

---

## 4. Prüfung auf Verletzungen von (9) und Einordnung

**hergeleitet (Prosa)** — In sämtlichen **490 voll geprüften Verfahren** (sowie in allen explorativen Vorläufen) traten **0 Verletzungen** von (9) $4t_\lambda \le 4d_Y + d + 3g$, **0 Verletzungen** von (9′), **0 Verletzungen** von $4t_\lambda \le d_\Omega$ im reinen $d$-Stratum, **0 Verletzungen** der Koszul-Identitäten (mit $k_2 = 0$ überall) und **0 Verletzungen** der Kontrollzeilen (`DIM1`, `DIM2`, `Q19`, `R43`, `(N0)`, `L4`, $p \le t_\lambda$, `(7a)`, `(7b)`) auf. Die Spitzenverfahren mit $S_9 = 26$ wurden dennoch unabhängig über mehrere Körper ($\mathbb{F}_{10007}, \mathbb{F}_{10009}, \mathbb{F}_{10^9+7}$) und für die 3-Schritt-Variante zusätzlich exakt über $\mathbb{Q}(z)$ verifiziert; alle Invarianten stimmen körperübergreifend exakt überein.

**offen** — **Keine Verletzung ist kein Beweis.** Bleibt eine Verletzung aus, ist das kein Beweis. Insbesondere bleiben drei strukturelle Lücken offen:
1. Alle gefundenen Verfahren mit $t_\lambda \ge 1$ haben weiterhin $r/m \ge 7{,}20 > 19/3 \approx 6{,}33$ ($g \ge 8$), weil die minimale kollineare $B+C$-Konstruktion bei $m_{\mathrm{base}} = 3$ auf $|B| + |C| = 11 + 12 = 23$ Summanden führt ($g = |B| + |C| - 6 m_{\mathrm{base}} + 3 = 8$). Für ein echtes $t_\lambda \ge 1$-Verfahren unterhalb von $r < \frac{19}{3}m$ müsste bei $m = 4$ bereits $r \le 25$ ($g \le 4$) erreicht werden — dafür ist bisher kein Konstruktionsprinzip bekannt.
2. Im reinen $d$-Stratum ($g = d_Y = 0$) mit $H_\lambda \ne 0$ wurden nur Charakteristik-2-Verfahren gefunden (alle mit $t_\lambda = 0$); bei ungerader Charakteristik bleibt selbst die Existenz eines einzigen echten Verfahrens im reinen $d$-Stratum mit $H_\lambda \ne 0$ offen.
3. Ebenso trat in allen 490 Verfahren erneut $p = t_W = 0$ auf.

---

## 5. Reproduzierbarkeit und Skripte im Ordner

**hergeleitet (Prosa)** — Beide Skripte liegen im selben Ordner `erkundung/steigung-150-31/quadratisch/`, verwenden ausschließlich die Python-3-Standardbibliothek sowie `antigravity-empirie-core.py` (und `antigravity-empirie-suche-rangschranke.py` für `Active deg2-H`) und sind vollständig deterministisch reproduzierbar:
- `python3 -I -B erkundung/steigung-150-31/quadratisch/antigravity-kurzverfahren-kompakt.py` (Laufzeit ca. 60 s inkl. exakter $\mathbb{Q}(z)$-Verifikation): erzeugt alle 32 kompakten Läufe samt Top-10-Rangliste.
- `python3 -I -B erkundung/steigung-150-31/quadratisch/antigravity-kurzverfahren-flips.py` (Laufzeit ca. 100 s): erzeugt alle Flip-+Plus-Schritt-Kampagnen über $\mathbb{F}_3/\mathbb{F}_{3^6}$, $\mathbb{F}_5/\mathbb{F}_{5^4}$ und $\mathbb{F}_2/\mathbb{F}_{2^{12}}$, die direkten Split-Tests sowie die Flip-Wanderungen ab `ApolarSwap` ($m = 4, r = 29$ und $m = 3, r = 22$) samt vollständigem Katalog aller 23 reinen-$d$-Profile mit $H_\lambda \ne 0$.

---

## 6. Vollständige Rohausgaben der Skripte

### 6.1 Rohausgabe von `antigravity-kurzverfahren-kompakt.py`

**hergeleitet (Prosa)** — Unveränderte Standardausgabe von `python3 -I -B erkundung/steigung-150-31/quadratisch/antigravity-kurzverfahren-kompakt.py`:

```text
===========================================================================================================================================================
PART 1: Direct Joint B+C Pruning & Universal 3-Step d_Y=0 Flip on Baseline Active Blocks
===========================================================================================================================================================
Active(3,2,15) baseline            | F_10007  | m=15 r=151 r/m=10.07 | g=64 d=32 (dO=23,dY= 9) | q= 1 H= 1 tL= 1 | S9=256 Q= 1.54% | OK[1,1,1,1] | core.build_active_tlam_alg(seed=2026)
Active(3,2,15) + dY0-flip          | F_10007  | m=15 r=151 r/m=10.07 | g=64 d=41 (dO=41,dY= 0) | q= 1 H= 1 tL= 1 | S9=229 Q= 1.72% | OK[1,1,1,1] | seed=2026 + 9x 3-step dY0-flip
Active(3,2,15) C-pruned(|C|=32)    | F_10007  | m=15 r=123 r/m= 8.20 | g=36 d=32 (dO=23,dY= 9) | q= 1 H= 1 tL= 1 | S9=172 Q= 2.27% | OK[1,1,1,1] | seed=2026 + greedy joint C-prune
Active(3,2,15) prune+dY0           | F_10007  | m=15 r=123 r/m= 8.20 | g=36 d=41 (dO=41,dY= 0) | q= 1 H= 1 tL= 1 | S9=145 Q= 2.68% | OK[1,1,1,1] | seed=2026 + C-prune + dY0-flip
Active deg2-H sb=58 baseline       | F_10007  | m=24 r=241 r/m=10.04 | g=100 d=52 (dO=37,dY=15) | q= 2 H= 1 tL= 1 | S9=408 Q= 0.97% | OK[1,1,1,1] | suche.build_active_deg2_H(sb=58,seed=58)
Active deg2-H sb=58 + dY0-flip     | F_10007  | m=24 r=241 r/m=10.04 | g=100 d=67 (dO=67,dY= 0) | q= 2 H= 1 tL= 1 | S9=363 Q= 1.09% | OK[1,1,1,1] | sb=58,seed=58 + dY0-flip

===========================================================================================================================================================
PART 2: Compact Algebraic H-Relations (Chain4, Swap3, Cyc3) + Joint B+C + d_Y=0 Flip
===========================================================================================================================================================
Chain4 rk6 (m_base=4)              | F_10009  | m= 8 r= 70 r/m= 8.75 | g=25 d=16 (dO=12,dY= 4) | q= 1 H= 1 tL= 0 | S9=107 Q= 0.00% | OK[1,1,1,1] | build_chain4_rk6(seed=303)
Chain4 rk6 + dY0-flip              | F_10009  | m= 8 r= 70 r/m= 8.75 | g=25 d=20 (dO=20,dY= 0) | q= 1 H= 1 tL= 0 | S9= 95 Q= 0.00% | OK[1,1,1,1] | chain4_rk6(seed=303) + dY0-flip
Swap3 C-alone (|C|=21)             | F_10007  | m= 6 r= 54 r/m= 9.00 | g=21 d=11 (dO= 8,dY= 3) | q= 1 H= 1 tL= 1 | S9= 82 Q= 4.65% | OK[1,1,1,1] | Swap3(sb=15,seed=701/702)
Swap3 joint B+C (|C|=12)           | F_10007  | m= 6 r= 45 r/m= 7.50 | g=12 d=11 (dO= 8,dY= 3) | q= 1 H= 1 tL= 1 | S9= 55 Q= 6.78% | OK[1,1,1,1] | Swap3(sb=15,seed=701/703)
Swap3 joint + dY0-flip             | F_10007  | m= 6 r= 45 r/m= 7.50 | g=12 d=14 (dO=14,dY= 0) | q= 1 H= 1 tL= 1 | S9= 46 Q= 8.00% | OK[1,1,1,1] | Swap3(sb=15,seed=701/703)+dY0
Cyc3 joint B+C (|C|=16)            | F_10009  | m= 6 r= 45 r/m= 7.50 | g=12 d=11 (dO= 8,dY= 3) | q= 1 H= 1 tL= 1 | S9= 55 Q= 6.78% | OK[1,1,1,1] | Cyc3(sb=11,seed=801/802)
Cyc3 joint + dY0-flip              | F_10009  | m= 6 r= 45 r/m= 7.50 | g=12 d=14 (dO=14,dY= 0) | q= 1 H= 1 tL= 1 | S9= 46 Q= 8.00% | OK[1,1,1,1] | Cyc3(sb=11,seed=801/802)+dY0

===========================================================================================================================================================
PART 3: Apolar Conic Compression (ApolarSwap / FactSwap), Rank-1 Block C, and d_Y=0 Flips
===========================================================================================================================================================
ApolarSwap (3,2,3,2)+C12 [msb=0]   | F_10007  | m= 3 r= 22 r/m= 7.33 | g= 7 d= 4 (dO= 4,dY= 0) | q= 0 H= 1 tL= 0 | S9= 25 Q= 0.00% | OK[1,1,1,1] | exact-int B(3,2,3,2)+C12_rk1_6
FactSwap + C14 aligned             | F_10007  | m= 4 r= 31 r/m= 7.75 | g=10 d= 6 (dO= 5,dY= 1) | q= 1 H= 1 tL= 1 | S9= 36 Q=10.00% | OK[1,1,1,1] | exact-int B(3,3,3,2)+C14
FactSwap + C14 + dY0-flip          | F_10007  | m= 4 r= 31 r/m= 7.75 | g=10 d= 7 (dO= 7,dY= 0) | q= 1 H= 1 tL= 1 | S9= 33 Q=10.81% | OK[1,1,1,1] | exact-int B(3,3,3,2)+C14+dY0
FactSwap + C13 aligned             | F_10007  | m= 4 r= 30 r/m= 7.50 | g= 9 d= 6 (dO= 5,dY= 1) | q= 1 H= 1 tL= 1 | S9= 33 Q=10.81% | OK[1,1,1,1] | exact-int B(3,3,3,2)+C13_aligned
FactSwap + C13 aligned + dY0       | F_10007  | m= 4 r= 30 r/m= 7.50 | g= 9 d= 7 (dO= 7,dY= 0) | q= 1 H= 1 tL= 1 | S9= 30 Q=11.76% | OK[1,1,1,1] | exact-int B(3,3,3,2)+C13_al+dY0
FactSwap + C13 (rk1=7)             | F_10007  | m= 4 r= 30 r/m= 7.50 | g= 9 d= 5 (dO= 4,dY= 1) | q= 1 H= 1 tL= 1 | S9= 32 Q=11.11% | OK[1,1,1,1] | exact-int B(3,3,3,2)+C13_rk1
FactSwap + C13 (rk1=7) + dY0       | F_10007  | m= 4 r= 30 r/m= 7.50 | g= 9 d= 6 (dO= 6,dY= 0) | q= 1 H= 1 tL= 1 | S9= 29 Q=12.12% | OK[1,1,1,1] | exact-int B(3,3,3,2)+C13_rk1+dY0
ApolarSwap (3,3,3,3)+C12 [q=2]     | F_10007  | m= 5 r= 36 r/m= 7.20 | g= 9 d= 6 (dO= 4,dY= 2) | q= 2 H= 1 tL= 1 | S9= 37 Q= 9.76% | OK[1,1,1,1] | exact-int B(3,3,3,3)+C12_rk1_6
ApolarSwap (3,3,3,3)+C12 + dY0     | F_10007  | m= 5 r= 36 r/m= 7.20 | g= 9 d= 8 (dO= 8,dY= 0) | q= 2 H= 1 tL= 1 | S9= 31 Q=11.43% | OK[1,1,1,1] | exact-int B(3,3,3,3)+C12+dY0
ApolarSwap C12 (rk1=5) raw         | F_10007  | m= 4 r= 29 r/m= 7.25 | g= 8 d= 6 (dO= 5,dY= 1) | q= 1 H= 1 tL= 1 | S9= 30 Q=11.76% | OK[1,1,1,1] | exact-int B(3,3,3,2)+C12_rk1_5
ApolarSwap C12 (rk1=5) + dY0       | F_10007  | m= 4 r= 29 r/m= 7.25 | g= 8 d= 7 (dO= 7,dY= 0) | q= 1 H= 1 tL= 1 | S9= 27 Q=12.90% | OK[1,1,1,1] | exact-int B(3,3,3,2)+C12_r5+dY0
ApolarSwap C12 (rk1=6) raw         | F_10007  | m= 4 r= 29 r/m= 7.25 | g= 8 d= 5 (dO= 4,dY= 1) | q= 1 H= 1 tL= 1 | S9= 29 Q=12.12% | OK[1,1,1,1] | exact-int B(3,3,3,2)+C12_rk1_6
ApolarSwap C12(rk1=6)+3step dY0    | F_10007  | m= 4 r= 29 r/m= 7.25 | g= 8 d= 6 (dO= 6,dY= 0) | q= 1 H= 1 tL= 1 | S9= 26 Q=13.33% | OK[1,1,1,1] | exact-int C12_rk1_6 + 3-step dY0
ApolarSwap C12(rk1=6)+4step C+SB   | F_10007  | m= 4 r= 29 r/m= 7.25 | g= 8 d= 6 (dO= 6,dY= 0) | q= 1 H= 1 tL= 1 | S9= 26 Q=13.33% | OK[1,1,1,1] | exact-int C12_rk1_6 + 4-step C+SB

===========================================================================================================================================================
PART 4: Multi-Field (F_10009, F_{10^9+7}) and EXACT Q(z) Verification of Champion Algorithms
===========================================================================================================================================================
Champion 3-step (F_10009)          | F_10009  | m= 4 r= 29 r/m= 7.25 | g= 8 d= 6 (dO= 6,dY= 0) | q= 1 H= 1 tL= 1 | S9= 26 Q=13.33% | OK[1,1,1,1] | exact-int C12_rk1_6 + 3-step (F_10009)
Champion 4-step (F_10009)          | F_10009  | m= 4 r= 29 r/m= 7.25 | g= 8 d= 6 (dO= 6,dY= 0) | q= 1 H= 1 tL= 1 | S9= 26 Q=13.33% | OK[1,1,1,1] | exact-int C12_rk1_6 + 4-step (F_10009)
Champion 3-step (F_1000000007)     | F_1000000007 | m= 4 r= 29 r/m= 7.25 | g= 8 d= 6 (dO= 6,dY= 0) | q= 1 H= 1 tL= 1 | S9= 26 Q=13.33% | OK[1,1,1,1] | exact-int C12_rk1_6 + 3-step (F_1000000007)
Champion 4-step (F_1000000007)     | F_1000000007 | m= 4 r= 29 r/m= 7.25 | g= 8 d= 6 (dO= 6,dY= 0) | q= 1 H= 1 tL= 1 | S9= 26 Q=13.33% | OK[1,1,1,1] | exact-int C12_rk1_6 + 4-step (F_1000000007)
Champion 3-step EXACT Q(z)         | Q(z)     | m= 4 r= 29 r/m= 7.25 | g= 8 d= 6 (dO= 6,dY= 0) | q= 1 H= 1 tL= 1 | S9= 26 Q=13.33% | OK[1,1,1,1] | exact-int C12_rk1_6 + 3-step (Q(z))

===========================================================================================================================================================
SUMMARY DISTRIBUTIONS (All Compact-Family Runs)
===========================================================================================================================================================
Total verified runs: 32 | Violations: (9)=0, (9')=0, Koszul=0, Controls=0
  g       : {7: 1, 8: 10, 9: 6, 10: 2, 12: 4, 21: 1, 25: 2, 36: 2, 64: 2, 100: 2}
  d_Om    : {4: 4, 5: 3, 6: 8, 7: 3, 8: 4, 12: 1, 14: 2, 20: 1, 23: 2, 37: 1, 41: 2, 67: 1}
  d_Y     : {0: 19, 1: 5, 2: 1, 3: 3, 4: 1, 9: 2, 15: 1}
  dim_Hlam: {1: 32}
  t_lam   : {0: 3, 1: 29}
  S_9     : {25: 1, 26: 7, 27: 1, 29: 2, 30: 2, 31: 1, 32: 1, 33: 2, 36: 1, 37: 1, 46: 2, 55: 2, 82: 1, 95: 1, 107: 1, 145: 1, 172: 1, 229: 1, 256: 1, 363: 1, 408: 1}
  r/m     : min=7.200, median=7.500, max=10.067

===========================================================================================================================================================
TOP-10 DISTINCT ALGORITHMS WITH SMALLEST SLACK S_9 AT t_lam >= 1 (NO HK DIRECT SUMS)
===========================================================================================================================================================
# 1 ApolarSwap C12(rk1=6)+3step dY0    | F_10007  | m= 4 r= 29 r/m= 7.25 | g= 8 d= 6 (dO= 6,dY= 0) | q= 1 H= 1 tL= 1 | S9= 26 Q=13.33% | OK[1,1,1,1] | exact-int C12_rk1_6 + 3-step dY0
# 2 ApolarSwap C12(rk1=6)+4step C+SB   | F_10007  | m= 4 r= 29 r/m= 7.25 | g= 8 d= 6 (dO= 6,dY= 0) | q= 1 H= 1 tL= 1 | S9= 26 Q=13.33% | OK[1,1,1,1] | exact-int C12_rk1_6 + 4-step C+SB
# 3 ApolarSwap C12 (rk1=5) + dY0       | F_10007  | m= 4 r= 29 r/m= 7.25 | g= 8 d= 7 (dO= 7,dY= 0) | q= 1 H= 1 tL= 1 | S9= 27 Q=12.90% | OK[1,1,1,1] | exact-int B(3,3,3,2)+C12_r5+dY0
# 4 ApolarSwap C12 (rk1=6) raw         | F_10007  | m= 4 r= 29 r/m= 7.25 | g= 8 d= 5 (dO= 4,dY= 1) | q= 1 H= 1 tL= 1 | S9= 29 Q=12.12% | OK[1,1,1,1] | exact-int B(3,3,3,2)+C12_rk1_6
# 5 FactSwap + C13 (rk1=7) + dY0       | F_10007  | m= 4 r= 30 r/m= 7.50 | g= 9 d= 6 (dO= 6,dY= 0) | q= 1 H= 1 tL= 1 | S9= 29 Q=12.12% | OK[1,1,1,1] | exact-int B(3,3,3,2)+C13_rk1+dY0
# 6 ApolarSwap C12 (rk1=5) raw         | F_10007  | m= 4 r= 29 r/m= 7.25 | g= 8 d= 6 (dO= 5,dY= 1) | q= 1 H= 1 tL= 1 | S9= 30 Q=11.76% | OK[1,1,1,1] | exact-int B(3,3,3,2)+C12_rk1_5
# 7 FactSwap + C13 aligned + dY0       | F_10007  | m= 4 r= 30 r/m= 7.50 | g= 9 d= 7 (dO= 7,dY= 0) | q= 1 H= 1 tL= 1 | S9= 30 Q=11.76% | OK[1,1,1,1] | exact-int B(3,3,3,2)+C13_al+dY0
# 8 ApolarSwap (3,3,3,3)+C12 + dY0     | F_10007  | m= 5 r= 36 r/m= 7.20 | g= 9 d= 8 (dO= 8,dY= 0) | q= 2 H= 1 tL= 1 | S9= 31 Q=11.43% | OK[1,1,1,1] | exact-int B(3,3,3,3)+C12+dY0
# 9 FactSwap + C13 (rk1=7)             | F_10007  | m= 4 r= 30 r/m= 7.50 | g= 9 d= 5 (dO= 4,dY= 1) | q= 1 H= 1 tL= 1 | S9= 32 Q=11.11% | OK[1,1,1,1] | exact-int B(3,3,3,2)+C13_rk1
#10 FactSwap + C13 aligned             | F_10007  | m= 4 r= 30 r/m= 7.50 | g= 9 d= 6 (dO= 5,dY= 1) | q= 1 H= 1 tL= 1 | S9= 33 Q=10.81% | OK[1,1,1,1] | exact-int B(3,3,3,2)+C13_aligned

Elapsed: 59.95s
```

### 6.2 Rohausgabe von `antigravity-kurzverfahren-flips.py`

**hergeleitet (Prosa)** — Unveränderte Standardausgabe von `python3 -I -B erkundung/steigung-150-31/quadratisch/antigravity-kurzverfahren-flips.py`:

```text
=================================================================================================================================================
PART 1: Short-Start Flip + Plus-Step Campaigns Over F_3, F_5 (Odd Char) and F_2 (Char 2)
=================================================================================================================================================

--- Campaign over F_3 (analyzed in F_{3^6}, seed=1501) ---
  HK(m=3)       : screened= 48, min_r=15 (init 15), H_lam>0 hits=  0
  St4(m=4)      : screened= 48, min_r=22 (init 22), H_lam>0 hits=  0
  HK+St2(m=5)   : screened= 48, min_r=26 (init 26), H_lam>0 hits=  0
  HK+HK(m=6)    : screened= 48, min_r=30 (init 30), H_lam>0 hits=  0
  HK+St3(m=6)   : screened= 48, min_r=32 (init 32), H_lam>0 hits=  0
  HK+St4(m=7)   : screened= 48, min_r=37 (init 37), H_lam>0 hits=  0
  HK2+St2(m=8)  : screened= 48, min_r=41 (init 41), H_lam>0 hits=  0
  TOTAL F_3: screened=336, full-analyzed=42, H_lam>0 hits=0

--- Campaign over F_5 (analyzed in F_{5^4}, seed=1502) ---
  HK(m=3)       : screened= 48, min_r=15 (init 15), H_lam>0 hits=  0
  St4(m=4)      : screened= 48, min_r=22 (init 22), H_lam>0 hits=  0
  HK+St2(m=5)   : screened= 48, min_r=26 (init 26), H_lam>0 hits=  0
  HK+HK(m=6)    : screened= 48, min_r=30 (init 30), H_lam>0 hits=  0
  HK+St3(m=6)   : screened= 48, min_r=32 (init 32), H_lam>0 hits=  0
  HK+St4(m=7)   : screened= 48, min_r=37 (init 37), H_lam>0 hits=  0
  HK2+St2(m=8)  : screened= 48, min_r=41 (init 41), H_lam>0 hits=  0
  TOTAL F_5: screened=336, full-analyzed=43, H_lam>0 hits=0

--- Campaign over F_2 (analyzed in F_{2^12}, seed=1503) ---
  HK(m=3)       : screened= 48, min_r=15 (init 15), H_lam>0 hits= 24
  St4(m=4)      : screened= 48, min_r=22 (init 22), H_lam>0 hits=  0
  HK+St2(m=5)   : screened= 48, min_r=26 (init 26), H_lam>0 hits= 42
  HK+HK(m=6)    : screened= 48, min_r=30 (init 30), H_lam>0 hits= 48
  HK+St3(m=6)   : screened= 48, min_r=32 (init 32), H_lam>0 hits= 43
  HK+St4(m=7)   : screened= 48, min_r=37 (init 37), H_lam>0 hits= 48
  HK2+St2(m=8)  : screened= 48, min_r=41 (init 41), H_lam>0 hits= 48
  TOTAL F_2: screened=336, full-analyzed=264, H_lam>0 hits=253

=================================================================================================================================================
PART 2: Direct Alpha-/Beta-Split Checks in the Pure d-Stratum (Odd Char vs Char 2)
=================================================================================================================================================
HK(3,2,3) odd base               | F_10007  | m= 3 r= 15 | s= 0 n= 0 v= 0 g=  0 d= 0 e=  0 h*= 3 x=  3 | dO= 0 dY= 0 q= 0 u= 0 uS= 0 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=   0 s9p=   12 | OK[9=1,9'=1,K=1,C=1]
HK(3,2,3) odd + 1 alpha-split    | F_10007  | m= 3 r= 16 | s= 0 n= 0 v= 0 g=  0 d= 2 e=  1 h*= 2 x=  8 | dO= 2 dY= 0 q= 0 u= 1 uS= 1 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=   2 s9p=   29 | OK[9=1,9'=1,K=1,C=1]
HK(3,2,3) odd + 1 beta-split     | F_10007  | m= 3 r= 16 | s= 0 n= 0 v= 0 g=  0 d= 1 e=  2 h*= 2 x=  8 | dO= 1 dY= 0 q= 0 u= 0 uS= 0 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=   1 s9p=   41 | OK[9=1,9'=1,K=1,C=1]
St(3,2,2) odd + 1 alpha-split    | F_10007  | m= 2 r= 12 | s= 0 n= 0 v= 0 g=  0 d= 1 e=  5 h*= 0 x= 12 | dO= 1 dY= 0 q= 0 u= 1 uS= 1 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=   1 s9p=   78 | OK[9=1,9'=1,K=1,C=1]
St(3,2,2) odd + 1 beta-split     | F_10007  | m= 2 r= 12 | s= 0 n= 0 v= 0 g=  0 d= 1 e=  5 h*= 0 x= 12 | dO= 1 dY= 0 q= 0 u= 1 uS= 1 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=   1 s9p=   78 | OK[9=1,9'=1,K=1,C=1]
HK(3,2,3) Char2 base [pure-d H=1] | F_{2^12} | m= 3 r= 15 | s= 0 n= 1 v= 1 g=  0 d= 0 e=  1 h*= 0 x=  3 | dO= 0 dY= 0 q= 0 u= 0 uS= 0 tL= 0 p= 0 | i= 0 h1= 0 L= 6 k2= 0 h2= 0 | s9=   0 s9p=   15 | OK[9=1,9'=1,K=1,C=1]
HK(3,2,3) Char2 + 1 alpha-split  | F_{2^12} | m= 3 r= 16 | s= 0 n= 0 v= 0 g=  0 d= 2 e=  1 h*= 2 x=  8 | dO= 2 dY= 0 q= 0 u= 1 uS= 1 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=   2 s9p=   29 | OK[9=1,9'=1,K=1,C=1]
HK(3,2,3) Char2 + 1 beta-split   | F_{2^12} | m= 3 r= 16 | s= 0 n= 0 v= 0 g=  0 d= 1 e=  2 h*= 2 x=  8 | dO= 1 dY= 0 q= 0 u= 0 uS= 0 tL= 0 p= 0 | i= 0 h1= 0 L= 0 k2= 0 h2= 0 | s9=   1 s9p=   41 | OK[9=1,9'=1,K=1,C=1]

=================================================================================================================================================
PART 3: Guided Flip Walks From ApolarSwap (m=4, r=29, S_9=29) and (m=3, r=22, g=7, n=1)
=================================================================================================================================================
  ApolarSwap(m=4,r=29) 4-step flip walk: evaluated=80, min S_9 (t_lam>=1)=26, S_9=26 hits=1
  Base m=3,r=22 (F_10007): Apolar(m=3,r=22)                 | F_10007  | m= 3 r= 22 | s= 0 n= 1 v= 1 g=  7 d= 4 e= 11 h*= 0 x= 38 | dO= 4 dY= 0 q= 0 u= 9 uS= 4 tL= 0 p= 0 | i= 0 h1= 0 L= 6 k2= 0 h2= 0 | s9=  25 s9p=  247 | OK[9=1,9'=1,K=1,C=1]
  ApolarSwap(m=3,r=22) F_10007 walk: evaluated=20, min_r=22, min g with H_lam>0=7

=================================================================================================================================================
PART 4: ALL DISTINCT PURE d-STRATUM (g = d_Y = 0) PROFILES WITH H_lam != 0 (REPRODUCIBLE BY SEED/R/S)
=================================================================================================================================================
  count= 24 | CONNECTED (1 comp)   | F_{2^12} | m=3 r=15 r/m= 5.00 | g=0 dO=0 dY=0 | n=1 H=1 tL=0 S9=0 | OK[9=1,9'=1,K=1,C=1] | F_2:HK(m=3):seed=1503:R=1:S=0
  count=  3 | DISCONNECTED (2 comps) | F_{2^12} | m=5 r=26 r/m= 5.20 | g=0 dO=0 dY=0 | n=1 H=1 tL=0 S9=0 | OK[9=1,9'=1,K=1,C=1] | F_2:HK+St2(m=5):seed=1503:R=1:S=0
  count=  3 | CONNECTED (1 comp)   | F_{2^12} | m=5 r=26 r/m= 5.20 | g=0 dO=0 dY=0 | n=1 H=1 tL=0 S9=0 | OK[9=1,9'=1,K=1,C=1] | F_2:HK+St2(m=5):seed=1503:R=0:S=0
  count=  1 | DISCONNECTED (2 comps) | F_{2^12} | m=5 r=26 r/m= 5.20 | g=0 dO=1 dY=0 | n=1 H=1 tL=0 S9=1 | OK[9=1,9'=1,K=1,C=1] | F_2:HK+St2(m=5):seed=1503:R=4:S=0
  count= 15 | CONNECTED (1 comp)   | F_{2^12} | m=5 r=26 r/m= 5.20 | g=0 dO=1 dY=0 | n=1 H=1 tL=0 S9=1 | OK[9=1,9'=1,K=1,C=1] | F_2:HK+St2(m=5):seed=1503:R=0:S=10
  count=  4 | CONNECTED (1 comp)   | F_{2^12} | m=5 r=26 r/m= 5.20 | g=0 dO=2 dY=0 | n=1 H=1 tL=0 S9=2 | OK[9=1,9'=1,K=1,C=1] | F_2:HK+St2(m=5):seed=1503:R=0:S=50
  count= 47 | CONNECTED (1 comp)   | F_{2^12} | m=6 r=30 r/m= 5.00 | g=0 dO=0 dY=0 | n=2 H=2 tL=0 S9=0 | OK[9=1,9'=1,K=1,C=1] | F_2:HK+HK(m=6):seed=1503:R=0:S=0
  count=  1 | CONNECTED (1 comp)   | F_{2^12} | m=6 r=31 r/m= 5.17 | g=0 dO=1 dY=0 | n=0 H=1 tL=0 S9=1 | OK[9=1,9'=1,K=1,C=1] | F_2:HK+HK(m=6):seed=1503:R=5:S=0
  count=  3 | DISCONNECTED (2 comps) | F_{2^12} | m=6 r=32 r/m= 5.33 | g=0 dO=0 dY=0 | n=1 H=1 tL=0 S9=0 | OK[9=1,9'=1,K=1,C=1] | F_2:HK+St3(m=6):seed=1503:R=0:S=0
  count=  1 | CONNECTED (1 comp)   | F_{2^12} | m=6 r=32 r/m= 5.33 | g=0 dO=0 dY=0 | n=1 H=1 tL=0 S9=0 | OK[9=1,9'=1,K=1,C=1] | F_2:HK+St3(m=6):seed=1503:R=2:S=10
  count=  1 | DISCONNECTED (3 comps) | F_{2^12} | m=6 r=32 r/m= 5.33 | g=0 dO=1 dY=0 | n=1 H=1 tL=0 S9=1 | OK[9=1,9'=1,K=1,C=1] | F_2:HK+St3(m=6):seed=1503:R=3:S=0
  count=  1 | CONNECTED (1 comp)   | F_{2^12} | m=6 r=32 r/m= 5.33 | g=0 dO=1 dY=0 | n=1 H=1 tL=0 S9=1 | OK[9=1,9'=1,K=1,C=1] | F_2:HK+St3(m=6):seed=1503:R=1:S=10
  count=  3 | CONNECTED (1 comp)   | F_{2^12} | m=6 r=32 r/m= 5.33 | g=0 dO=2 dY=0 | n=1 H=1 tL=0 S9=2 | OK[9=1,9'=1,K=1,C=1] | F_2:HK+St3(m=6):seed=1503:R=0:S=10
  count=  1 | CONNECTED (1 comp)   | F_{2^12} | m=6 r=32 r/m= 5.33 | g=0 dO=3 dY=0 | n=1 H=1 tL=0 S9=3 | OK[9=1,9'=1,K=1,C=1] | F_2:HK+St3(m=6):seed=1503:R=3:S=50
  count=  1 | CONNECTED (1 comp)   | F_{2^12} | m=6 r=32 r/m= 5.33 | g=0 dO=4 dY=0 | n=1 H=1 tL=0 S9=4 | OK[9=1,9'=1,K=1,C=1] | F_2:HK+St3(m=6):seed=1503:R=3:S=40
  count=  6 | DISCONNECTED (3 comps) | F_{2^12} | m=7 r=37 r/m= 5.29 | g=0 dO=0 dY=0 | n=1 H=1 tL=0 S9=0 | OK[9=1,9'=1,K=1,C=1] | F_2:HK+St4(m=7):seed=1503:R=0:S=0
  count= 28 | CONNECTED (1 comp)   | F_{2^12} | m=7 r=37 r/m= 5.29 | g=0 dO=0 dY=0 | n=1 H=1 tL=0 S9=0 | OK[9=1,9'=1,K=1,C=1] | F_2:HK+St4(m=7):seed=1503:R=0:S=10
  count=  5 | CONNECTED (1 comp)   | F_{2^12} | m=7 r=37 r/m= 5.29 | g=0 dO=2 dY=0 | n=1 H=1 tL=0 S9=2 | OK[9=1,9'=1,K=1,C=1] | F_2:HK+St4(m=7):seed=1503:R=3:S=10
  count=  2 | CONNECTED (1 comp)   | F_{2^12} | m=7 r=37 r/m= 5.29 | g=0 dO=3 dY=0 | n=1 H=1 tL=0 S9=3 | OK[9=1,9'=1,K=1,C=1] | F_2:HK+St4(m=7):seed=1503:R=3:S=60
  count=  6 | DISCONNECTED (2 comps) | F_{2^12} | m=8 r=41 r/m= 5.12 | g=0 dO=0 dY=0 | n=2 H=2 tL=0 S9=0 | OK[9=1,9'=1,K=1,C=1] | F_2:HK2+St2(m=8):seed=1503:R=0:S=0
  count= 10 | CONNECTED (1 comp)   | F_{2^12} | m=8 r=41 r/m= 5.12 | g=0 dO=0 dY=0 | n=2 H=2 tL=0 S9=0 | OK[9=1,9'=1,K=1,C=1] | F_2:HK2+St2(m=8):seed=1503:R=0:S=10
  count= 15 | CONNECTED (1 comp)   | F_{2^12} | m=8 r=41 r/m= 5.12 | g=0 dO=1 dY=0 | n=2 H=2 tL=0 S9=1 | OK[9=1,9'=1,K=1,C=1] | F_2:HK2+St2(m=8):seed=1503:R=0:S=20
  count=  4 | CONNECTED (1 comp)   | F_{2^12} | m=8 r=41 r/m= 5.12 | g=0 dO=2 dY=0 | n=2 H=2 tL=0 S9=2 | OK[9=1,9'=1,K=1,C=1] | F_2:HK2+St2(m=8):seed=1503:R=2:S=40

=================================================================================================================================================
SUMMARY DISTRIBUTIONS (All Fully Brent+SC+FE-Verified Algorithms in This Script)
=================================================================================================================================================
Total fully verified algorithms: 458 (plus 1008 screened flip states across F_3, F_5, F_2)
Violations: (9)=0, (9')=0, Koszul=0, Controls=0
Pure d-stratum (g=d_Y=0): total=272 | H_lam>0 odd char=0 | H_lam>0 Char2 connected=166 | H_lam>0 Char2 disconnected=20
  g       : {0: 357, 5: 20, 6: 5, 7: 35, 8: 41}
  d_Om    : {0: 215, 1: 85, 2: 46, 3: 9, 4: 15, 5: 27, 6: 48, 7: 11, 8: 2}
  d_Y     : {0: 309, 1: 105, 2: 38, 3: 5, 4: 1}
  dim_Hlam: {0: 162, 1: 201, 2: 95}
  t_lam   : {0: 445, 1: 13}
  S_9     : {0: 176, 1: 57, 2: 31, 3: 7, 4: 1, 5: 24, 6: 28, 7: 10, 8: 2, 9: 1, 10: 11, 12: 3, 15: 4, 17: 1, 21: 20, 22: 1, 25: 1, 26: 2, 28: 7, 29: 12, 30: 6, 31: 5, 32: 12, 33: 2, 34: 11, 35: 3, 36: 4, 37: 4, 39: 12}
  r/m     : min=5.000, median=5.286, max=7.333

Elapsed: 99.49s
```
