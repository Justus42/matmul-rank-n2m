Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung der Naht B23 der 14.8-Kette und von Opus' Normalformen (32), (42)

Auftrag: `auftrag-antigravity-gegenlesung-naht-b-dreiundzwanzig` (`erkundung/char2-allgemein/auftrag-antigravity-gegenlesung-naht-b-dreiundzwanzig.md`). Lesestand: `main` bei `3478d29` (Merge #2245). Alle Pfade ohne Präfix liegen unter `erkundung/char2-allgemein/`.

Abkürzungen wie in den Berichten:
- DV = `chatgpt-14-8-d-vier.md` mit Prüferordner `chatgpt-14-8-d-vier/`;
- DVR = `chatgpt-14-8-d-vier-rest.md` mit Prüferordner `chatgpt-14-8-d-vier-rest/`;
- Opus = `opus-f2-14-8-b-gleich-j.md` mit Prüferordner `opus-f2-14-8-b-gleich-j/`;
- LÜ = `chatgpt-f2-14-8-luecke.md`;
- OGS = `opus-gegenlesung-eingaenge-siebzig.md` (#2233);
- OGL = `opus-gegenlesung-14-8-luecke.md`;
- AGL = `antigravity-gegenlesung-14-8-eingaenge.md` (#2228).

Kennzeichnung: **[H]** hergeleitet (Schritt für Schritt selbst nachvollzogen); **[N]** nachgerechnet (durch Prüferlauf, eigenen Diagnoselauf oder lokalen Reparaturlauf in dieser Sitzung); **[Ü]** übernommen (mit Quelle, nicht neu hergeleitet); **[V]** vermutet. In Urteilsspalten stehen ausschließlich „trägt“, „trägt mit Präzisierung“ und „trägt nicht“.

---

## Teil 1: Urteil

### 1.0 Urteilstafel

| Nr. | Abschnitt / Gegenstand | Urteil | Belegart |
|---|---|---|---|
| DV-1 | DV §6.2 (vier sichtbare Koordinaten spannen $U_r$ bei $u = 4, h = 7, b = 2$) | trägt mit Präzisierung | [H], [N], [Ü] |
| DV-2 | DV §7.1 (Polynomregister $P, Q$, Filter `rankone2.py`, Spezialfarbfilter, $F_3, F_4$-Normierung) | trägt mit Präzisierung | [H], [N] |
| DV-3 | DV §7.2 (notwendiger Produktspanntest `h7/check.cpp`, 108 Tafeln bei gleichem Außenpunkt) | trägt | [H], [N] |
| DV-4 | DV §7.3 (19er-Ausgabelift, rohes $\xi$, Punktpreis (8) `h7/point.cpp` am Punkt 7) | trägt | [H], [N] |
| DVR-1 | DVR §3.1 (Herleitung der drei $D_3$-Normalformen, `h7/classify3.py`) | trägt mit Präzisierung | [H], [N], [Ü] |
| DVR-2 | DVR §5.2 ($L$-Zeilen, $P$-Normalisierung, `rank1-gen.py`, `rank1-seeds.py`) | trägt mit Präzisierung | [H], [N] |
| DVR-3 | DVR §5.3 (exakter Schnittfilter `actual-cut.py`, `checkcut.cpp`) | trägt | [H], [N] |
| DVR-4 | DVR §6.1 (volle $\Omega$-Produkte, Koloopfilter, $H(\omega)$-Test, `rank1.cpp`) | trägt | [H], [N] |
| DVR-5 | DVR §6.2 (19er-Ausgabelift `rank1-lift.cpp` und Bahnenreduktion `rank1-orbits.py`) | trägt nicht | [H], [N] |
| DVR-6 | DVR §7 (Punktpreis `rank1-point.cpp`, Farbauswahl `rank1-color.cpp`, `rank1-color-check.cpp`) | trägt nicht | [N] |
| OP-1 | Opus S1 (Lemma A, Normalform (32), $u = 3, b = j(U) = 1$) | trägt | [H], [Ü] |
| OP-2 | Opus S2 (Lemma A, Normalform (42), $u = 4, b = j(U) = 2$) | trägt mit Präzisierung | [H], [Ü] |
| OP-3 | Opus S7 (welche Abschnitte von DV/DVR entbehrlich werden) | trägt mit Präzisierung | [H], [Ü] |
| OP-4 | Prüferordner `opus-f2-14-8-b-gleich-j/` (Code-Diffs gegen LÜ und Teilreproduktion bis 30-min-Grenze) | trägt mit Präzisierung | [H], [N] |

**Konkrete Stellen bei „trägt nicht“:**
- **DVR-5:** `chatgpt-14-8-d-vier-rest/h7/rank1-orbits.py:12` überschreibt durch `for i in sorted(bb):` die in Zeile 7 eingelesene Seed-ID `i`. Zeile 22 schreibt damit für **68 der 237 Bahnenvertreter** (60 in `same`, 8 in `diff23`) eine falsche Seed-ID nach `rank1-point-input.txt` ([N], §1.3).
- **DVR-6:** Folge von DVR-5: Im gelieferten Prüferlauf überspringt `rank1-point.cpp` (Zeilen 28, 43) diese 68 Vertreter still (`KEY`-Zeilen: **169 statt 237**; `same`: 82 statt 114 eindeutige `(id, P)`-Paare; `diff23`: 24 statt 28, davon 8 Überlebende statt **12**). Die Tabelle der „letzten acht“ in DVR §7 ist daher unvollständig. **Nach lokaler Reparatur** (`for pi in sorted(bb):` in einer Arbeitskopie außerhalb des Repos) laufen alle 237 Vertreter durch `rank1-point.cpp`, es überleben **12** in `diff23` (dieselben vier Seeds 1164, 1168, 1173, 1180 mit je einer dritten `P`-Tafel), und alle 12 fallen sowohl in `rank1-color.cpp` als auch in `rank1-color-check.cpp` (alle 28 Basen), ohne `LARGE`/`SMALL`/`relaxed` ([N], §1.3).

### 1.1 Zentrale Frage: Gebrauch von $K_1^\Omega \subset P_1(z)K_0$ (OGS A2) und Ersatz durch Opus' Normalformen

1. **[H] DV §6.2** (Zeilen 244, 246, 248): **Ja**, der Originaltext benutzt A2/A8 an vier Stellen: „Für $G = a\varphi$ gilt $W_G \in K_{0,a} \otimes P_2(z)$“, „($b = 2$ aus §4)“, „Sonst hätten alle $G$ einer zweidimensionalen Rang-eins-Familie einen gemeinsamen nichtnulligen Fehler $k \cdot p_G$“ und die Folgerung $\dim K_{0,a} = 2$ bzw. $\dim K_{0,a} = \dim K_{0,b} = 1$.
   **Ersetzt Opus' Normalform (42) den Schritt?** **Ja** (im Zweig $b = j(U) = 2$): $b = 2$ ist die Zweigannahme selbst (komplementär zu $b < j(U) = 2$ aus LÜ), $j(U) = 2$ kommt aus LÜ §3.1 [Ü, mit OGL P6], und Opus S2 liefert ohne A2/A8 die Darstellung $W_G = P_G k_1 + Q_G k_2$. Daraus folgt für $G = a\varphi$: Auf allen $\Omega$-Stellen mit $a \cdot N_t \neq 0$ gilt $W_{G,t} = 0$ (weil $G\rho_t \subset \operatorname{im} A_t$ aus reinem $Y$), also $(\chi_{1,t} P_G + \chi_{2,t} Q_G) = 0$. Sind $P_G, Q_G$ über $\mathbb{F}_2$ unabhängig, liegt ganz $K_0$ in $K_{0,a}$ (was bei verschiedenen Punkten $a \neq b$ wegen $K_{0,b} \neq 0$ und $K_{0,a} \cap K_{0,b} = 0$ nach DV §3.1 ausscheidet; bei gleichem Punkt ist $K_{0,a} = K_0$ gerade das Ziel). Sind $P_G, Q_G$ abhängig, gibt es einen Nichtnullvektor $k_G \in K_{0,a}$ mit $W_G = p_G k_G$ (im Gleichpunktfall bei $\dim K_{0,a} = 1$ also ein gemeinsames $k$ für alle $G \in a L_a^{\text{right}}$, das durch das Eigenlinienargument in DV §6.2 ausgeschlossen wird).
2. **[H] DV §7.1** (Zeile 277): **Ja**, der erste Absatz („Da $K_0 = 2$ … $W_G = k_1 P(G) + k_2 Q(G)$“) beruht auf A2/A8.
   **Ersetzt Opus' Normalform (42) den Schritt?** **Ja** (wörtlich dieselbe Darstellung im Zweig $b = j(U) = 2$).
3. **[H] DV §§7.2–7.3:** Benutzen A2/A8 nicht mehr eigenständig; sie setzen nur (42) aus §7.1 und die Sichtbarkeit von $U_r$ (dim 4) aus §6.2 voraus.
4. **[H] DVR §§5.2–7:** Benutzen $K_1^\Omega \subset P_1(z)K_0$ **nirgends** mehr eigenständig. Sie nehmen nur die Normalform DVR (4) ($W_G = L_G T + P_G k$ mit $T \in K_1$, $T_Y = \kappa d$, $k \in K_0 \setminus \{0\}$, $b = 1$) als Eingang, lassen für $T_t$ ausdrücklich alle acht lokalen Werte mit $\ell_t \cdot T_t = 0$ zu und verlangen nur $k \in K_0$ (Definition). Nur **DVR §5.1** benutzte A2/A14/A18 zur Herleitung von (4).
   **Ersetzt Opus' Normalform (32) den Schritt?** **Ja** (im Zweig $b = j(U) = 1$, S1). Die Darstellung (32) ist identisch mit DVR (4) und steht ohne A2 auf Lemma A und dem $b$-freien Teil von LÜ §3.1.

### 1.2 Prüferordner-Läufe

Umgebung: Linux, Python 3.12.16, `c++` (g++) 13.3.0, 4 Kerne, 15 GiB RAM, `PYTHONSAFEPATH=1`. Alle drei Skripte liefen außerhalb des Repos in `mktemp -d`.

| Ordner | Rückgabecode | Wanduhrzeit | Referenzvergleich / Befund |
|---|---:|---:|---|
| `chatgpt-14-8-d-vier/run.sh` | 0 | 478,07 s (`user 458,68`, `sys 8,20`) | `Referenzvergleich identisch; (2,2,4): Rest leer; h6-Filter fuer u<=3: Teilregister.` ([N]) |
| `chatgpt-14-8-d-vier-rest/run.sh` | 0 | 328,50 s (`user 310,94`, `sys 7,73`) | `Referenzvergleich identisch; (2,2,3): h=6 und h=7 Rest leer.` ([N]; enthält jedoch den Bug in `rank1-orbits.py:12`) |
| `chatgpt-14-8-d-vier-rest` (Arbeitskopie, `rank1-orbits.py:12` repariert: `for pi in sorted(bb):`, dann `rank1-point`, `rank1-color`, `rank1-color-check`) | 0 | < 2 min | alle 237 Bahnenvertreter erreichen `KEY` (statt 169); `same` 114/114 → 0, `diff22` 11/11 → 0, `diff23` 28/28 → **12** (statt 8); `rank1-color` und `rank1-color-check`: 12 → **0**, kein `LARGE`/`SMALL`/`relaxed` ([N]) |
| `opus-f2-14-8-b-gleich-j/run.sh` | abgebrochen bei 30-min-Grenze (vorzeitig getrennt bei `08:29:21Z`, Start `07:59:22Z`) | ~1800 s (Limit) | `SHA256SUMS` ok; Regression `alt-fullgen`, `alt-full0`, `alt-full1`, `alt-refine`, `alt-key`: alle **identisch mit Dots Referenz**; `fullgen 32 42`: **identisch**. `full 2 0`/`full 2 1` liefen noch bei ~23:45 min CPU je Job (in `full1` waren `same 32` mit 14 208, `same 42` mit 9 216 und `diff22 32` mit 1 088 PASS-Zeilen erreicht; in `full0` `same 32` mit 12 288 und `same 42` bei 15 311/18 432). `refine`, `key`, `strict-b`, `witness` wurden innerhalb der 30-min-Grenze nicht mehr erreicht ([N]). |

Die **Eingangs-SHA-256** von DVR (`h6/h6-filter.tsv`: `034aa36e…cbd5e`, `h7/f4-high.txt`: `91972534…6d93a`) stimmen bitgleich mit `chatgpt-14-8-d-vier/register/` überein ([N]).

### 1.3 Einzelheiten

#### DV §§6.2, 7.1–7.3

- **DV-1 (§6.2), trägt mit Präzisierung:**
  - **[H]** Gleichung (6) ($k_t/\lambda_t = L_t(a_t \times a)$ mit $L \in J$) folgt aus $R$ vom Rang 3, der Torsionsfreiheit (DV §3.1 [Ü]) und $k_H = m$ ohne A2. Im $u = 4$-Rahmen sind alle $Y$ Graphpaare, daher liegt $L$ in $L_a^{\text{right}}$.
  - **[H]** Der Ersatz für den A2/A8-Gebrauch in Zeilen 244–248 steht in §1.1. **Präzisierung 1:** Im Eigenlinienargument (Zeile 246) ist die Schreibweise „über dem unendlichen $F$“ unnötig knapp: Für $M(p_G) = \begin{pmatrix}\beta & \gamma \\ \alpha & 0\end{pmatrix}$ erzwingt $\operatorname{im}(A_t(\lambda_t I + M(p_G))) \subset \langle a \rangle$ binäre Eigenvektoren; tritt nur ein Eigenwert $\lambda_0$ auf, gilt $\lambda_t = \lambda_0 \chi_t$ und damit $L_{\text{alt}}(G) = \sum_t \lambda_t N_t C_t = 0$ (weil $m_{11} = 0$ und $\sum \chi_t N_t C_t = 0$), im Widerspruch zu $L_{\text{alt}}(a\varphi) \neq 0$ für $\varphi \neq 0$. Die beiden verschiedenen Eigenwerte liefern wegen $m_{11} = 0$ genau $p_G \in F \cdot \{z_0 z_1, z_0(z_0+z_1), z_1(z_0+z_1)\}$ (Codes `{2, 3, 6}`); auch rein binär ist kein zweidimensionaler Unterraum in $\{0, 2, 3, 6\}$ enthalten ($2\oplus 3 = 1$, $2\oplus 6 = 4$, $3\oplus 6 = 5$).
  - **[H]** `sat/formal.py` kodiert $D_p(V')$ als Kern der in `pure_space.py` gespeicherten Gleichungen (`ls = m.null(..., 5)`), spannt $M = \operatorname{span}_{q \neq p}(q \otimes B_q)$ und erhält `L = null(M, 15)` $= L_p^{\text{right}} \oplus \langle R \rangle$. Da $\dim(HP_1/\langle R \rangle) = 14$ und $\dim(HP_2/RP_1) = 27$ generisch und an $\omega$ gleich sind (DV §0 [Ü]), überträgt sich der Rang 4 eines $4\times 4$-Minors modulo $RP_1$ von $\omega$ nach generisch ohne kubischen Kern an $\omega$.
  - **[N]** In `ref.txt` (im DV-Lauf identisch reproduziert): alle 8 Masken `(0,0,0,0,0,0,2)` und 136 Masken `(0,0,0,0,0,1,1)` haben `de = 4`, `Q_R ∈ E = True` und formal `j = 2` (`jformal.py`). **Präzisierung 2:** Für `b = j(U) = 2` ist die Ableitung von `j(U) = 2` nicht mehr aus `jformal.py` nötig (sie kommt aus LÜ §3.1 [Ü]). `canonical.py` liefert `((2,3), False): 96`, `((2,2), False): 40`, `((3,3), True): 8` ([N]).

- **DV-2 (§7.1), trägt mit Präzisierung:**
  - **[H]** Der Einstieg $W_G = k_1 P(G) + k_2 Q(G)$ benutzt A2/A8 und ist durch Opus S2 / (42) zu ersetzen (**Präzisierung**).
  - **[H]** Die `lowAllowed`-Filter in `h7/check.cpp:52–57` stimmen mit der Theorie überein: bei verschiedenen Punkten `u, v ∈ {2, 3, 6}`; bei gleichem Punkt der Projektionstest auf $A/\langle a \rangle$ wie in `h7/rankone2.py:23–36` (126 Paare = 21 zweidimensionale Räume [N]).
  - **[H]** Der Spezialfarbfilter in `h7/check.cpp:66–77` prüft korrekt $\det(P, Q)(\omega) \neq 0$ auf $(G_5, G_6)$, die Cramersche Eliminierung $H_i(\omega) = F_i + f G_5 + g G_6$ und die paarweise lineare Unabhängigkeit der drei Paare $(\alpha_i + f A_i, \beta_i + g B_i)$ über $\mathbb{F}_4$ (nötig für Rang 3 von $R$ an $\omega$). Die Quotientenbildung auf $(F_3, F_4)$ (`subs[free.size()]`) ist korrekt, da $F_3, F_4$ in (7) nicht vorkommen.

- **DV-3 (§7.2), trägt:**
  - **[H]** In `h7/check.cpp:29–43` werden für alle 42 Rang-zwei-$A$ die vollständigen Fehlerwerte samt je einer Hebung erzeugt; Kernvektoren gehen in $W_0$ ein. Die Filterung `num < 2` ist zulässig, da $k_1, k_2$ in $K_0$ unabhängig sind (ein einziges aktives $\chi \in \{1, 2, 3\}$ würde eine lineare Abhängigkeit von $k_1, k_2$ erzwingen). Der 6-Bit-Schlüssel `N ⊗ χ` liegt in $U_r$ und wird kollisionsfrei in `w[3]` (Bits 12–17) abgelegt.
  - **[N]** Lauf identisch mit `ref.txt`: `7 7 0 0` → 108 (4 749 696 Formen, 210 312 getestet); `3 5 0 0` → 0; `3 7 0 0` → 0; übrige vier Residualmodelle wegen `B = 22, 22, 21, 22 < 23` verworfen.

- **DV-4 (§7.3), trägt:**
  - **[H]** Die Identität $M(r)\begin{pmatrix}1\\z\end{pmatrix} = (\beta + \gamma z)\begin{pmatrix}1\\z\end{pmatrix} + r(z)\begin{pmatrix}0\\1\end{pmatrix}$ für $r(z) = \alpha + \beta z + \gamma z^2$ bestätigt die $\eta_t(H_i^*)$-Formel in `h7/point.cpp:45` (`r[i] >> 1` ist exakt $\beta + \gamma z$). Die Gradabschätzung für $\xi = A_{t,1} \cdot g_t$ ergibt $\deg \gamma_i \le 8$ und wegen $D p_i + T_i p_5 + S_i p_6 = 0$ auch $\deg(D(p_i\gg 1)+T_i(p_5\gg 1)+S_i(p_6\gg 1)) \le 3$, insgesamt $\deg \eta \le 4$ und $\deg \xi \le 12$ (`xi < 8192`).
  - **[H]** Die Bitbereiche in `z[3]` (`point.cpp:52`) überlappen nicht: Produkt bis Bit 203 (`z[3]` Bits 0–11), `key` Bits 12–17, `xi` Bits 18–30, `n ^ ni` Bits 31–51.
  - **[H]** `point.cpp:72` asseriert `sol[i^j] == xx(sol[i], sol[j])` (16-elementiger Unterraum, injektiv auf dem sichtbaren 4-Bit-Schlüssel) und dass **alle** Kandidatengruppen `groups` in `sol` liegen. Da $\dim U_r = 4$ (DV §6.2), ist `sol` der einzige mögliche 4-dimensionale Schlüsselraum.
  - **[H]** Punktpreis (8): Mit $W_0 = \operatorname{im}(C_\Omega^T) \subset W = \mathbb{F}_2^{23}$ ($\operatorname{codim} W_0 = 4$) gilt $K|_{W_0} = 0$ und $\dim M(W_0) \le h_p$, also $\dim \Phi(W) \le h_p + 4$. Die Pfadabbildung `path` (`point.cpp:73`, max. Bit 152, `v[3]` frei für den 4-Bit-Schlüssel) und die Zwangsgruppen (`forced`, Zeile 91) sind exakt.
  - **[N]** Alle 108 Tafeln scheitern am Punkt $p = 7$ (`local lists`: je 36-mal `(1,3,3,3,3,2,0)`, `(3,1,3,3,2,3,0)`, `(3,3,2,1,3,3,0)`, `mincost[6] = 99`, `lift cases 108 pass 108 point pass 0`).

#### DVR §3.1 und §§5.2–7

- **DVR-1 (§3.1, `classify3.py`), trägt mit Präzisierung:**
  - **[H]** Die Berechnung der eindeutigen Relation $\sum_{h=0}^4 h_h H_h + \sum_{k=1}^3 g_k G_k + \sum_{i=0}^2 r_i (e_i \otimes R) = 0$ auf $\mathbb{F}_4^{45}$ und der Quotientenrank von $\tilde{R} = \sum_{i=0}^2 \pi(H_i) \otimes e_i^* \in (V/D_3) \otimes A^*$ stimmen: $\operatorname{rk}(\tilde{R}) = 2$ genau dann, wenn $h \in \langle H_0, H_1, H_2 \rangle$, d. h. $h_3 = h_4 = 0$ (`g >> 6 == 0`); dann ist der linke Annullator in $A$ genau $\langle (h_0, h_1, h_2) \rangle$, und weil $V/D_3$ und $X_0 = \bigcap \ker \varphi_k$ binär sind, ist er bis auf $\mathbb{F}_4^\times$ binär.
  - **[H]** Im Rang-2-Fall hat der Annullator `w` in der Basis $(p_1, p_2, p_3)$ laut `classify3.py` nur Gewicht 2 (24) oder 3 (8), nie 1; damit hat jedes $i \in \{1, 2, 3\}$ ein $j \in \{0, 1\}$ mit $u_j(e_i) = 1$, sodass sich die $\varphi_i$-Korrekturen auf der rechten Seite der gehobenen Relation durch Addition von $G_i = e_i \varphi_i$ an $F_j$ restlos beseitigen lassen. `model3` in `pencil-gen.py:45–52` gibt genau `D3-3`, `D3-2-3`, `D3-2-7` samt `shifts`.
  - **[N]** **Präzisierung:** `classify3.py:19` prüft nur paarweise Unabhängigkeit `rank([R, x]) == 2`, nicht explizit `rank([R] + phis) == 4` ($\dim X_0 = 11$) und nicht explizit $g_1, g_2, g_3 \neq 0$. Ein separates Skript über alle 1312 $D_3$-Masken in `f4-high.txt` bestätigt jedoch durchgehend `min rank(R + phis) = 4` und `min nonzero g_k = 3` ([N]). Eingang: `f4-high.txt` aus DV §2 ([Ü], AGL).

- **DVR-2 (§5.2, `rank1-gen.py`, `rank1-seeds.py`), trägt mit Präzisierung:**
  - **[H]** Die Identität $p \times v = (a \cdot v) d$ gilt für alle $v \in d^\perp$ und alle $a \in p^\perp \setminus \{0, d\}$ über $\mathbb{F}_2^3$. Die $\operatorname{GL}_2$-Normierung auf `nz`, die Quotientenbildung modulo `sh` und modulo $P \mapsto P + a(z) L$ sowie die $\det(L_i, P_j)(\omega) \neq 0$-Prüfung sind exakt.
  - **[H]** **Präzisierung:** `rank1-seeds.py:16` schränkt `same` ($a = b = 7$) auf `p in (1, 3)` ein. Dies ist verlustfrei, sollte aber explizit vermerkt sein: $p = 7$ erzwingt $p \times a = p \times b = 0$, also $r_Y = 0$ (ausgeschlossen nach DVR §3.2 / OGS §1.1 Punkt 4; `rank1-gen.py:22` verwirft es ohnehin); Gewichte 1 und 2 sind unter $S_3$ durch 1 und 3 vertreten. Bei `D3-3`/`D3-2-7` (`p = 3`) und `D3-2-3` (`p != 6`) sind die Permutationsreduktionen ebenso verlustfrei.

- **DVR-3 (§5.3, `actual-cut.py`, `checkcut.cpp`), trägt:**
  - **[H]** `actual-cut.py` prüft alle 8 lokalen $T_t(z)$ mit $\ell_t \cdot T_t = 0$ und $\chi \in \{0, 1\}$, sowohl für Einzel- (`kap ∈ {1, 2, 3}`) als auch für Dreierzusatzblock (`kap = 3`), modulo reiner $Y$-Hülle und `Er`. Kein Rückgriff auf A2. **[N]** Im DVR-Lauf identisch reproduziert (7680 → 732).

- **DVR-4 (§6.1, `rank1.cpp`), trägt:**
  - **[H]** Vollständige Urbilderzeugung für $W_A(B) = L_G T_t + P_G \chi N_t$, iterativer Koloopfilter (DV §3.1 [Ü]) und Spezialfarbtest `spec(L, P)` ($h = 7, k_H(\omega) = 14, \operatorname{rk} R(\omega) = 3$). Kein A2. **[N]** Identisch reproduziert (`same`: 4992, `diff22`: 704, `diff23`: 1280, alle drei `D3`: 0).

- **DVR-5 (§6.2, `rank1-lift.cpp`, `rank1-orbits.py`), trägt nicht:**
  - **[H]** `rank1-lift.cpp` selbst ist korrekt (Zielrang 19, Schlüssel `(complement, T mod Er, χ N_t)`, `L.rk - K.rk >= 19`), ebenso die mathematische Bahnenbildung in `rank1-orbits.py` (GL₂-Wechsel und Additionen aus `span(fix)` auf $F_3, F_4$, mit explizitem Assert in Zeile 21).
  - **[N]** **Bug an `chatgpt-14-8-d-vier-rest/h7/rank1-orbits.py:12`:** Die Schleife `for i in sorted(bb):` überschreibt die Seed-ID `i` (Zeile 7) durch den letzten Pivotbitindex aus `bb`, sobald `bb` nicht leer ist. Zeile 22 schreibt damit die verfälschte Seed-ID in `rank1-point-input.txt`. Betroffen sind **68 von 237** Zeilen (**60 in `same`**, **8 in `diff23`**; `diff22`: 0). Keine dieser 68 `(name, id, P, side)`-Zeilen existiert in `rank1-lift.out` (nach Umbenennung `i → pi` in einer Arbeitskopie: 0 fehlend).

- **DVR-6 (§7, `rank1-point.cpp`, `rank1-color.cpp`, `rank1-color-check.cpp`), trägt nicht (als gelieferter Lauf):**
  - **[H]** Die Programmlogik selbst ist korrekt:
    - `rank1-point.cpp:75–77`: `cap = dim B_p + 1 + 3` am Zusatzpunkt (für Einzel- wie Dreierblock: beim Dreier deckt `dim B_p` bereits die eine reine Dreierdirektion ab, sodass höchstens `dim B_p + 1` $Y$-Pfade an $p$ sitzen), `low <= 24`.
    - `rank1-color.cpp:91–105`: `budget = d - (q == p)`, Dreierverschiebung `t = a ^ b ^ w` mit `t ≠ 0` und `t ∉ gs`, Zielrang `>= 22` (= 19 + 3), `k == 22 && c == 1` (Labelschnitt `{0}`).
    - `rank1-color-check.cpp`: entfernt die Beschleunigung auf `forced`-Tripel und prüft alle 28 Schlüsselbasen.
  - **[N]** Wegen DVR-5 wurden im gelieferten Lauf **68 von 237** Bahnenvertretern in `rank1-point.cpp` übersprungen (`KEY`: 169 statt 237; `same`: `82 80 80 78 78 0` statt `114 114 114 114 114 0`; `diff23`: `24 20 20 20 20 8` statt `28 28 28 28 28 12`). Die 4 zusätzlich überlebenden `diff23`-Tafeln im reparierten Lauf sind:
    - `diff23 1164 P=527052` (`L=162, x₀=4104, x₁=2, p=7, Dreier`) → fällt in `rank1-color` am Punkt 2 (`choices 0`);
    - `diff23 1168 P=789133` (`L=163, x₀=4106, x₁=2, p=7, Dreier`) → fällt am Punkt 2 (`choices 0`);
    - `diff23 1173 P=527073` (`L=289, x₀=4098, x₁=8, p=7, Dreier`) → fällt am Punkt 1 (`choices 0`);
    - `diff23 1180 P=789161` (`L=291, x₀=4106, x₁=8, p=7, Dreier`) → fällt am Punkt 1 (`choices 0`).
    Alle 12 haben `PRICE (7,7,7,7,7,5,5)` bei `caps (7,7,7,7,7,6,6)` und `LOW 24`. In `rank1-color.cpp` und `rank1-color-check.cpp` (alle 28 Basen) fallen **alle 12** (6 am Punkt 1, 6 am Punkt 2); kein `LARGE`/`SMALL`/`relaxed`. Der mathematische Ausschluss bleibt nach Reparatur also bestehen, der gelieferte Lauf und die Achter-Tabelle in DVR §7 tragen aber nicht.

#### Opus S1, S2, S7 und Prüferordner

- **OP-1 (S1, Normalform (32)), trägt:** **[H]** Lemma A ($\dim P_1 K_0 = 2b$ wegen unabhängiger $z_0, z_1$, zusammen mit $P_1 K_0 \subset K_1^\Omega$ und $\dim K_1^\Omega \le j(U) + b = 2b$) und die Ableitung von (32) aus dem $b$-freien Teil von LÜ §3.1 [Ü] sind lückenlos. Eindeutigkeit, Freiheit $T' = T + \ell k$, lokale Werte, Minoren bei $\omega$, Schlüssel und lokale Schranken stimmen.
- **OP-2 (S2, Normalform (42)), trägt mit Präzisierung:** **[H]** Lemma A und $W(V) \subset P_1 K_1^\Omega$ (OGL (b1) [Ü]) liefern $W_G = P_G k_1 + Q_G k_2$ vollständig ohne DV §4 / A2/A8. Eindeutigkeit, $\operatorname{GL}_2(\mathbb{F}_2)$-Freiheit, lokale Werte, Minoren bei $\omega$, 6-Bit-Schlüssel und `active`-Bedingung (`k >> 6`) stimmen. **Präzisierung:** Der Eingang $j(U) = 2$ aus LÜ §3.1 trägt die Identifikation normierter und roher Syzygien (OGL P6 [Ü], in Opus §0 bereits benannt).
- **OP-3 (S7), trägt mit Präzisierung:** **[H]** Die Abgrenzung „DV §6.1, DV §7.2 (verschiedene Außenpunkte), $D_3$-Zeilen von DVR §6.1 und DVR §5.1 entbehrlich; DV §§6.2, 7.1–7.3 (gleicher Außenpunkt) und DVR §§5.2–7 ($D_2$-Modelle) weiter nötig“ ist im Kern richtig (die vier Residualmodelle von (7) mit $\alpha, \beta \neq 0$ fallen nach LÜ `normalcheck.py` / DV `check.cpp` bereits über $B^* < 23$). **Präzisierung:**
  1. Analog zu DVR §5.1 ersetzt S2 auch den **A2/A8-Rückgriff in DV §6.2** (Zeilen 244–248, $W_G \in K_{0,a} \otimes P_2(z)$, $b = 2$ aus §4) und die **Eröffnung von DV §7.1** (Herleitung von $W_G = k_1 P(G) + k_2 Q(G)$), und nur der *Gleichpunkt*-Teil von DV §6.2 bleibt noch nötig.
  2. Die Entbehrlichkeit der genannten Abschnitte hängt an der Gegenlesung/Reproduktion der neuen Modi 32/42 (siehe OP-4).
- **OP-4 (`opus-f2-14-8-b-gleich-j/`), trägt mit Präzisierung:**
  - **[H]** Diff gegen `chatgpt-f2-14-8-luecke/`: alle Änderungen in `fullgen.py` (Modi 32/42, Breiten `lw`/`hw`, die sechs Elemente `(9,6,11,13,7,14)` von $\operatorname{GL}_2(\mathbb{F}_2)$), `base.hpp`/`full.cpp` (`16` statt `8` Komplementwerte), `key.cpp` (`bmax`/`jmax`/`umax`, Schalter `strict-b`), `refine.py` (`lw`, `range(5)` für Grad-4-Determinanten in Modus 42, `ybasis` auch in 32) und `witness.py` entsprechen exakt §2.1 des Berichts.
  - **[N]** **Präzisierung:** Im hiesigen Lauf wurde die Regression gegen Dots Referenzen (`alt-*`) und `fullgen 32 42` bitgleich reproduziert; die beiden `full`-Jobs der neuen Modi erreichten die 30-min-Grenze des Auftrags (23:45 min CPU je Job, parallel mit DV/DVR auf 4 Kernen), sodass `refine`, `key`, `strict-b` und `witness` in dieser Sitzung nicht abgeschlossen wurden. Ihre Referenzen in `opus-f2-14-8-b-gleich-j/ref/` wurden nur abgelesen ([Ü]), nicht vollständig neu erzeugt.

### 1.4 Schlusszeile

**Ist 14.8 danach relativ zu gegengelesenen Eingängen ausgeschlossen? Nein.** Die inhaltliche Naht B23 (DV §§6.2, 7.1–7.3 unter Ersatz von A2/A8 durch Opus S2 / (42)) sowie DVR §3.1 und die Mathematik/Logik von DVR §§5.2–7 (unter Ersatz von A2/A18 durch Opus S1 / (32)) sind damit gegengelesen; es fehlen noch:
1. ein **Repo-Patch** für `chatgpt-14-8-d-vier-rest/h7/rank1-orbits.py:12` samt aktualisierter Referenzen (`rank1-point-input.txt`, `rank1-point.out`, `rank1-color.out`, `rank1-color-check.out`) und Korrektur „8 → 12“ in DVR §7;
2. ein **abgeschlossener eigener Lauf** von `opus-f2-14-8-b-gleich-j/run.sh` (hier wegen der 30-min-Grenze unter Parallellast bei `full` gestoppt), falls DV §6.1 / DV §7.2 (verschiedene Punkte) / DVR §6.1 ($D_3$) über Modi 32/42 statt über die ältere Kette ersetzt werden sollen;
3. die weiterhin **ungelesenen bzw. nur übernommenen Rahmeneingänge** außerhalb von B23: **GP** (`fk/gegenlesung-paarzahl.md` §§3.4, 4; Rang 2 in `erkundung/weg-siebzig.md` §3), die Identifikation normierter und roher Syzygien (OGL P6) sowie die in früheren Gegenlesungen bereits gelesenen, hier nur übernommenen Eingänge (D §§2–3 / #2016, DV §2 und §6.3 / AGL, `opus-14-8-sat8.md` §1 / #2073).

---

## Teil 2: Was sich ergibt (vermutet)

1. **[V] `rank1-orbits.py` sollte um eine Abdeckungs-Assertion ergänzt werden.** Die stille Überschreibung von Seed-IDs in `rank1-orbits.py:12` konnte nur unbemerkt bleiben, weil `rank1-point.cpp` nicht kontrolliert, ob alle Zeilen aus `rank1-point-input.txt` tatsächlich einem gültigen `(name, id, P)`-Datensatz in `rank1.in` entsprechen (z. B. `assert matched_rows == input_rows`, wie hier mit 237 = 237 nachgezählt). Auch in anderen `orbits.py`-/`lift.cpp`-Skripten der 14.8- und 14.3-Kette lohnt ein kurzer AST-Abgleich auf Schleifenvariablen-Überschreibung und ungesicherte `selected[id]`-Filter.
2. **[V] Für die Wiederholung von `opus-f2-14-8-b-gleich-j/run.sh` reicht eine 4-fach-Zerlegung von `full` auf vier Kernen.** Da `full 2 0` / `full 2 1` hier allein an der parallelen Last und dem 30-min-Limit scheiterten (während `full1` schon bis `diff22 32` und `full0` bis >80 % von `same 42` kam), dürfte ein einzelner Lauf von `opus-f2-14-8-b-gleich-j/run.sh` ohne konkurrierende Last (oder mit `full 4 0..3`) deutlich unter 20 min liegen.
3. **[V] Für die Wegdatei `erkundung/weg-siebzig.md` lässt sich Naht B23 damit weitgehend abräumen.** Nach dem kleinen Patch an `rank1-orbits.py:12` und dem Abschlusslauf von `opus-f2-14-8-b-gleich-j/run.sh` bliebe in der gesamten 14.8-Kette als wesentlicher ungelesener Eingang praktisch nur noch GP (Rang 2) zusammen mit der expliziten Fassung von OGL P6.

---

## Verbrauch und Offenlegung

- Eine Sitzung, keine Subagenten, keine Fremdmodell-Anfragen.
- Rechenzeit: DV-Lauf 478,07 s (exit 0); DVR-Lauf 328,50 s (exit 0); Opus-Lauf parallel gestartet, bei `08:29:21Z` (knapp unter 30 min) sauber beendet; kleiner Diagnoselauf zu `classify3.py` (~8 s) und lokaler Reparaturlauf `rank1-orbits` → `rank1-point` → `rank1-color` / `rank1-color-check` (< 2 min). Kein Rechenblock über 30 Minuten.
- Gelesen: Auftrag; `erkundung/weg-siebzig.md` §§1–3; `opus-gegenlesung-eingaenge-siebzig.md`; `opus-gegenlesung-14-8-luecke.md`; `opus-f2-14-8-b-gleich-j.md`; `chatgpt-14-8-d-vier.md` ganz; `chatgpt-14-8-d-vier-rest.md` ganz; zugehörige Prüferquellen (`sat/pure_space.py`, `sat/formal.py`, `sat/jformal.py`, `sat/canonical.py`, `h7/rankone2.py`, `h7/check.cpp`, `h7/point.cpp`, `h7/classify3.py`, `h7/pencil-gen.py`, `h7/rank1-gen.py`, `h7/actual-cut.py`, `h7/checkcut.cpp`, `h7/rank1.cpp`, `h7/rank1-lift.cpp`, `h7/rank1-orbits.py`, `h7/rank1-seeds.py`, `h7/rank1-point.cpp`, `h7/rank1-color.cpp`, `h7/rank1-color-check.cpp`, Diffs in `opus-f2-14-8-b-gleich-j/`).
- Diese Datei ändert weder `rank1-orbits.py` noch `stand.yml` noch einen Status.
