Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: ⟨3,3,m⟩ ≥ 6m + 2 bei m = 5 und m = 6 (Antigravity, 16.12.2026)

Auftrag: `erkundung/auftrag-antigravity-gegenlesung-333-m5-m6.md`.
Gegenstand: `erkundung/codex-astra-333-m5-m6.md` (GPT 6.3 Astra, #1412) und das Skript `erkundung/codex-astra-333-m5-m6/profiles.py`.
Lesestand: erster Commit auf der Hauptlinie von `main` mit der Auftragsdatei ist `136144056a94932aef0bea985cf1617de27eb890` (`1361440`, Merge #1413; Zweig-Commit der Auftragsdatei: `cf142232eadda973bb85210b369aafabb3de08b9`).
Vorgängerlesung: `erkundung/antigravity-gegenlesung-333.md` (dort wurden die aus `erkundung/fable-333-plus-eins.md` übernommenen Bausteine (Bil), (N), (Z2), (L12), (MAC2), (AS), Lemma A und Lemma B gegengelesen).

Marken in diesem Bericht: **hergeleitet** (in dieser Sitzung Schritt für Schritt nachgerechnet bzw. geprüft), **übernommen** (aus den genannten Repo-Dateien), **offen**. Kein Status im Sinne von `PROTOKOLL.md` (`CLAUDE.md` Regeln 5 und 6).

## Gesamturteil

**hergeleitet (Gegenlesung).** Alle vier Prüfpunkte aus dem Auftrag **tragen**. Eine Lücke, die den Schluss auf $R_K(\langle 3,3,5 \rangle) \ge 32$ und $R_K(\langle 3,3,6 \rangle) \ge 38$ über jedem Körper $K$ stört, habe ich nicht gefunden. Eine Datei unter `versuche/` wird daher nicht angelegt.

| # | Gegenstand | Urteil | Kernbefund |
|---:|---|---|---|
| 1 | §1, Profilliste und (Z) | **trägt** | Per Skript und von Hand bestätigt; (Z) ist über (SN) und $\bar F$ charakteristikfrei gültig und für den Endschluss überdies entbehrlich. |
| 2 | §2, Gleichheit im höheren Abschluss ($g = 2, m = 5$) | **trägt** | Homogenisierung auf volle (AS) bis Grad $k+2$ erzwingt $\dim C_k \le 1$ bei $\dim J = \binom{k+3}{2}$; gilt in jeder Charakteristik. |
| 3 | §3, projizierte Zeilen bei $t = 1$ | **trägt** | Polynomdarstellung in $K[p_1,p_2,p_3]$, Spur-eins-Auswertung und generisches $H$ über $K(t_1,\dots,t_e)$ tragen in Charakteristik 2, 3 und über endlichen Körpern. |
| 4 | §4, Ausschluss aller Profile | **trägt** | Alle fünf Zeilen aus §1 sowie die durch (Z) gestrichene Zeile $(5,3,3,3,7,6,1)$ werden ausgeschlossen. |

---

## 1. §1, Profilliste und Zeilenraumbarriere (Z) — **trägt**

**hergeleitet.** Nachrechnung von Hand und mit `python3 -I erkundung/codex-astra-333-m5-m6/profiles.py` sowie unabhängigem Kontrollskript (einschließlich $e \le 0$ und mit/ohne (Z)).

### 1.1 Nachrechnung von Hand

Nach Streichen von Nullprodukten gilt $r = 6m + e$ mit $e \le 1$, $\dim J = 2m$, $l = \dim(P/J) \le m + e$, $s = \dim C_0 = 2m - h$ ($0 \le h \le 2m$), $0 \le g = 2h - l \le 4e$, sowie
$$m - 2e + h \le d = \dim L \le \sigma_R = \dim S \le m + \lfloor l/2 \rfloor, \qquad t = 2m + l - 2\sigma_R \ge 0.$$
Aus $g = 2h - l \le 4e$ folgt $e \ge 0$, also $e \in \{0, 1\}$. Aus $l = 2h - g \le m + e$ folgt $h \le \lfloor (m + e + g)/2 \rfloor$ und damit $s = 2m - h \ge (3m - e - g)/2$.

- **Fall $g \le 2$:** Für $m \in \{5, 6\}$ gilt $\binom{6}{2} = 15 > 2m \in \{10, 12\}$. Nach (AS) ist daher $C_3 = 0$. Da nach (L12) und (MAC2) für $g \le 2$ jeder Schritt $C_0 \to C_1 \to C_2 \to C_3$ höchstens $g$ Dimensionen verliert, gilt $0 = \dim C_3 \ge s - 3g$, also $s \le 3g$.
  - $g = 0$ (insbesondere $e = 0$): $s \le 0$ gegen $s \ge (3m - 1)/2 \ge 7$. Ausgeschlossen; damit ist $e = 1$ erzwungen.
  - $g = 1$ ($e = 1$): $s \le 3$ gegen $s \ge (3m - 2)/2 \ge 6{,}5$. Ausgeschlossen.
  - $g = 2$ ($e = 1$): $s \le 6$ gegen $s \ge (3m - 3)/2$.
    - Für $m = 6$: $s \ge 15/2 \implies s \ge 8 > 6$. Ausgeschlossen.
    - Für $m = 5$: $s \ge 6$ und $s \le 6$, also $s = 6$, $h = 10 - 6 = 4$, $l = 2h - g = 6 \le 6$. Alle drei Stufenabfälle ab $C_0$ müssen exakt $2$ sein, also $(\dim C_0, \dim C_1, \dim C_2, \dim C_3) = (6, 4, 2, 0)$. Für $\sigma_R$ gilt $5 - 2 + 4 = 7 \le \sigma_R \le 5 + \lfloor 6/2 \rfloor = 8$:
      - $\sigma_R = 7$: $t = 10 + 6 - 14 = 2$, $3m - \sigma_R = 8$ (Zeile 1).
      - $\sigma_R = 8$: $t = 10 + 6 - 16 = 0$, $3m - \sigma_R = 7$; (Z) verlangt $\sigma_R \ge 7$, erfüllt (Zeile 2).
- **Fall $g \ge 3$ ($e = 1$):** Aus (Bil) $g + 2\varepsilon_1 + 2\varepsilon_2 + t_1 = 4$ mit $t_1 = 2(\sigma_R - j) + t$ folgt wegen $g \ge 3$ sofort $\varepsilon_1 = \varepsilon_2 = 0$ und $\sigma_R - j = 0$, also $\mathcal{A}L = L$, $d = j = \sigma_R = m - 2 + h$ und $t = t_1 = 4 - g \in \{0, 1\}$. Lemma A liefert $S_0 \subseteq (X_K \otimes Y_K)^*$ über $K$ mit $\dim_K S_0 = d = \sigma_R$ und $S_0 \otimes_K F \subseteq S$, aus Dimensionsgründen also $S_0 \otimes_K F = S$. Lemma B liefert $3m - (m - 2 + h) \le 8(4 - g) + \lfloor m/3 \rfloor$, zusammen mit $l \le m + 1$ also
  $$2m + 2 - 8(4 - g) - \lfloor m/3 \rfloor \le h \le \lfloor (m + 1 + g)/2 \rfloor.$$
  - $g = 4$: $m = 5$ gibt $11 \le h \le 5$, $m = 6$ gibt $12 \le h \le 5$; beide leer.
  - $g = 3$ ($t = 1$):
    - $m = 5$: $10 + 2 - 8 - 1 = 3 \le h \le \lfloor 9/2 \rfloor = 4$.
      - $h = 3$: $l = 3$, $s = 7$, $\sigma_R = 6$, $t = 1$, $3m - \sigma_R = 9$. Hier greift (Z), da $t \le 1$ aber $\sigma_R = 6 < 7 = m + 2$.
      - $h = 4$: $l = 5$, $s = 6$, $\sigma_R = 7 \ge 7$, $t = 1$, $3m - \sigma_R = 8$ (Zeile 3).
    - $m = 6$: $12 + 2 - 8 - 2 = 4 \le h \le \lfloor 10/2 \rfloor = 5$.
      - $h = 4$: $l = 5$, $s = 8$, $\sigma_R = 8 \ge 8$, $t = 1$, $3m - \sigma_R = 10$ (Zeile 4).
      - $h = 5$: $l = 7$, $s = 7$, $\sigma_R = 9 \ge 8$, $t = 1$, $3m - \sigma_R = 9$ (Zeile 5).

### 1.2 Nachrechnung mit `profiles.py`

Der Lauf von `python3 -I erkundung/codex-astra-333-m5-m6/profiles.py` ergibt exakt die fünf Tabellenzeilen (in anderer Reihenfolge) und besteht `assert len(rows) == 5 and all(exclusion(*row) for row in rows)`:
- `(5, 3, 4, 5, 6, 7, 1)` → `projected rows`
- `(5, 2, 4, 6, 6, 7, 2)` → `dim C_2 <= 1`
- `(5, 2, 4, 6, 6, 8, 0)` → `dim C_2 <= 1`
- `(6, 3, 4, 5, 8, 8, 1)` → `projected rows`
- `(6, 3, 5, 7, 7, 9, 1)` → `projected rows`

Bemerkung zu `profiles.py`: Das Skript setzt $e = 1$ voraus ($e \le 0$ ist im Text von Hand ausgeschlossen). In Zeile 20 erzwingt `range(m - 2 + h, m + ell // 2 + 1)` für $g \ge 3$ automatisch den einzigen Wert $\sigma = m - 2 + h$, da $2(m - 2 + h) = 2m + \ell + g - 4$ für $g = 3$ (ungerade $\ell$) gleich $2m + \ell - 1 = 2(m + \lfloor \ell/2 \rfloor)$ und für $g = 4$ (gerade $\ell$) gleich $2m + \ell = 2(m + \ell/2)$ ist.

### 1.3 Prüfung des Einsatzes der Zeilenraumbarriere (Z)

Die Barriere (Z) aus `erkundung/chatgpt-dimension-drei-gesamtbericht.md`, Teil I §2.1, besagt: Gilt $t \le 1$, so ist $\sigma_R \ge m + 2$. Ich habe ihre Herleitung vollständig geprüft:

1. **Nullteilerfreiheit (SN) über $F = K(z_1, z_2)$ in jeder Charakteristik:** Ist $a(x) \odot b(\eta) = 0$ für $x \in F^3$ und $\eta \in U$, so verschwindet in jeder Koordinate $t$ entweder $a(x)_t$ oder $b(\eta)_t$. Im ersten Fall ist auch $\partial_i(a(x)_t) = 0$, also gilt $b(\eta) \odot \partial_i(a(x)) = 0$ für $i = 1, 2$. Mit $\partial_i(a(x)) = a(\partial_i x) + a^i(x)$ sowie (E1) und (E2) liefert Anwenden von $W$ genau $x \otimes \pi_i(\eta) = 0$ für $i = 1, 2$. Für $x \ne 0$ folgt $\pi_1(\eta) = \pi_2(\eta) = 0$, also $\eta = 0$. Dies gilt über jedem Körper $K$ jeder Charakteristik.
2. **Erhalt von (SN) unter Körpererweiterung auf $\bar F$:** Gäbe es über $\bar F$ nichttriviale $x, \eta$ mit $a(x) \odot b(\eta) = 0$, so lösen sie die beiden über $F$ definierten homogenen linearen Systeme $a(x)_t = 0$ ($t \in I$) und $b(\eta)_t = 0$ ($t \notin I$) für $I = \{t : a(x)_t = 0\}$. Da der Rang unter Erweiterung unverändert bleibt, existieren auch über $F$ nichttriviale Lösungen, gegen (SN) über $F$.
3. **Projektiver Dimensionssatz:** Für jedes $0 \ne x \in X_{\bar F}$ ist $\operatorname{ev}_x : R_{\bar F} \to U_{\bar F}^*$ surjektiv (als Dual der nach (SN) injektiven Abbildung $\eta \mapsto M(x \otimes \eta)$). Wegen $\operatorname{ev}_x(S_{\bar F} \otimes T_{\bar F}^*) = (S_{\bar F})_x \otimes T_{\bar F}^*$ und $\operatorname{codim}(S_{\bar F} \otimes T_{\bar F}^* \subseteq R_{\bar F}) = t$ folgt $2m \le 2\dim (S_{\bar F})_x + t$. Bei $t \le 1$ erzwingt Ganzzahligkeit $\dim (S_{\bar F})_x = m$ für alle $x \ne 0$, also enthält $S_{\bar F}^\perp \subseteq X_{\bar F} \otimes Y_{\bar F}$ keinen reinen Tensor $x \otimes y \ne 0$. Da die Segre-Varietät $\mathbb{P}(X_{\bar F}) \times \mathbb{P}(Y_{\bar F}) \subseteq \mathbb{P}^{3m-1}$ die Dimension $(3-1) + (m-1) = m + 1$ hat, schneidet jeder lineare Unterraum $\mathbb{P}(S_{\bar F}^\perp)$ der Kodimension $\sigma_R \le m + 1$ die Segre-Varietät über dem algebraisch abgeschlossenen Körper $\bar F$ (gültig in jeder Charakteristik). Widerspruch, also $\sigma_R \ge m + 2$.

*Zusatzbefund:* Wie Astra am Ende von §1 bemerkt und unten in Punkt 4 bestätigt wird, ist (Z) für den Ausschluss der Fälle $m = 5, 6$ gar nicht nötig, da §3 die durch (Z) gestrichene Zeile $(5, 3, 3, 3, 7, 6, 1)$ unmittelbar mit ausschließt.

---

## 2. §2, Gleichheit im höheren Abschluss bei g = 2, m = 5 — **trägt**

**hergeleitet.**

- **Übergang von (AS) zur Injektivität bis Grad $k + 2$:** Sei $0 \ne v = u \odot b(\eta) \in C_k$ ($k \ge 0$). Da $u = a(x_0)$ keine Nullkoordinate besitzt, ist $b(\eta) \ne 0$. Für ein Polynom $f(X_1, X_2) \in F[X_1, X_2]$ vom Gesamtgrad $\le k + 2$ mit $f(q_1, q_2) \odot v = 0$ sei $\Pi(X_0, X_1, X_2) = X_0^{k+2} f(X_1/X_0, X_2/X_0)$ seine Homogenisierung vom Grad $j = k + 2$ ($1 \le j \le k + 2$). Wegen $a(x_0) = u$ und $a(x_i) = u \odot q_i$ ($i = 1, 2$) gilt
  $$b(\eta) \odot \Pi(a(x_0), a(x_1), a(x_2)) = b(\eta) \odot u^{k+2} \odot f(q_1, q_2) = u^{k+1} \odot \big(f(q_1, q_2) \odot v\big) = 0.$$
  Nach der vollen Aussage (AS) aus Fable §4.3 (dort bis Grad $k + 2$ und charakteristikfrei hergeleitet, gegengelesen in `erkundung/antigravity-gegenlesung-333.md`, Punkt 6) folgt $\Pi = 0$, also $f = 0$. Die Abbildung $f \mapsto f(q_1, q_2) \odot v$ ist mithin auf $F[X_1, X_2]_{\le k+2}$ injektiv.
- **Folgerung $\dim C_k \le 1$ bei $\dim J = \binom{k+3}{2}$:** Ist $C_k \ne 0$, wähle $0 \ne v \in C_k$. Nach Definition von $C_k$ bildet $\Phi_v : F[X_1, X_2]_{\le k+1} \to J$, $f \mapsto f(q_1, q_2) \odot v$, nach $J$ ab und ist als Einschränkung der obigen Abbildung injektiv. Wegen $\dim F[X_1, X_2]_{\le k+1} = \binom{k+3}{2} = \dim J$ ist $\Phi_v$ ein Isomorphismus.
  Sei $0 \ne w \in C_k \subseteq J$. Dann existiert ein eindeutiges $f \in F[X_1, X_2]_{\le k+1}$ mit $w = f(q_1, q_2) \odot v$. Sei $a = \deg(f) \in \{0, \dots, k+1\}$. Wäre $a \ge 1$, so läge $b := k + 2 - a$ in $\{1, \dots, k+1\}$. Wegen $w \in C_k$ und $b \le k + 1$ gilt $q_1^b \odot w \in J$, sodass wegen der Surjektivität von $\Phi_v$ ein $f' \in F[X_1, X_2]_{\le k+1}$ existiert mit $q_1^b \odot w = f'(q_1, q_2) \odot v$. Das Polynom $P(X_1, X_2) := X_1^b f(X_1, X_2) - f'(X_1, X_2)$ erfüllt $P(q_1, q_2) \odot v = 0$. Da $\deg(X_1^b f) = b + a = k + 2 > k + 1 \ge \deg(f')$ und $F[X_1, X_2]$ ein Integritätsring ist, ist der homogene Anteil vom Grad $k + 2$ von $P$ ungleich null, also $P \ne 0$ vom genauen Grad $k + 2$ — Widerspruch zur Injektivität bis Grad $k + 2$. Folglich ist $a = 0$, d. h. $w \in F \cdot v$, und somit $\dim C_k \le 1$.
- **Charakteristikunabhängigkeit:** Weder die Homogenisierung noch $\deg(X_1^b f - f') = k + 2$ noch (AS) (Frobenius-Abstieg auf $F^p$ in Charakteristik $p > 0$) stellen irgendeine Forderung an $\operatorname{char}(K)$ oder die Größe von $K$.
- **Anwendung auf $g = 2, m = 5$:** Hier ist $\dim J = 2m = 10 = \binom{5}{2}$ ($k = 2$), während die Kette ab $C_0$ die Dimensionen $(6, 4, 2, 0)$ hat, also $\dim C_2 = 2$ (letzte von null verschiedene Schicht $V_4 = C_2/C_3 \cong C_2$ hat Dimension $2$). Widerspruch zu $\dim C_2 \le 1$, unabhängig von $\sigma_R$.

---

## 3. §3, projizierte Zeilen bei t = 1 — **trägt**

**hergeleitet.** Zu zeigen ist im Rahmen von Fables Lemma B ($S_0 \subseteq (X_K \otimes Y_K)^*$ über $K$, $S_0 \otimes_K F \subseteq S$, $t_0 = 2m + l - 2\dim S_0 = 1$, $Q = (X_K \otimes Y_K)^*/S_0$):
$$\dim Q \le \max\{3 + \lfloor m/3 \rfloor, m + 2\} = m + 2 \qquad (m \ge 1).$$
Die Gleichheit $\max\{3 + \lfloor m/3 \rfloor, m + 2\} = m + 2$ gilt für jedes $m \ge 1$ (für $m = 1, 2$ ist $3 + 0 \le m + 2$; für $m \ge 3$ ist $1 + \lfloor m/3 \rfloor \le 1 + m/3 < m$).

### 3.1 Polynomiale Abhängigkeit vom Punkt (§3.1)

Sei $p = (p_1, p_2, p_3)$ ein Tripel von Unbestimmten über $K$, $R_p = K[p_1, p_2, p_3]$, $K(p) = K(p_1, p_2, p_3)$. Da $D_i(p, v) = \pi(L_i(p) \otimes B_i(v))$ bilinear in $(p, v)$ ist, liegt
$$G_i(p) = \big(p_a D_i(p, e_b) - p_b D_i(p, e_a)\big)_{1 \le a < b \le 3}$$
in $Q^3 \otimes_K R_p$ und ist homogen vom Grad $2$ in $(p_1, p_2, p_3)$.

- **Generischer Rang exakt eins:** Einbetten von $F = K(z_1, z_2) \hookrightarrow K(p_1, p_2, p_3)$ mittels $z_1 = p_2/p_1$, $z_2 = p_3/p_1$ schreibt $K(p) = F(p_1)$ als rein transzendente Erweiterung von $F$. Mit $\tilde p = (1, z_1, z_2) = p_1^{-1} p$ und $\tau_j = e_{j+1} - z_j e_1$ gilt $v_{12} := p_1 e_2 - p_2 e_1 = p_1 \tau_1$, $v_{13} := p_1 e_3 - p_3 e_1 = p_1 \tau_2$ und $v_{23} := p_2 e_3 - p_3 e_2 = z_1 v_{13} - z_2 v_{12}$. Damit bilden $v_{12}, v_{13}$ eine Basis von $\ker p$ über $K(p)$, die Auswertung auf $(v_{12}, v_{13}, v_{23})$ bettet $Q_{K(p)} \otimes_{K(p)} (\ker p)^*$ injektiv in $Q_{K(p)}^3$ ein, und die Zeilen $(D_i(p, v_{12}), D_i(p, v_{13}), D_i(p, v_{23})) = G_i(p)$ entstehen aus $(D_i(\tilde p, \tau_1), D_i(\tilde p, \tau_2))$ durch Skalierung mit $p_1^2 \ne 0$ und Hinzunahme der Linearkombination $z_1(\text{Spalte } 2) - z_2(\text{Spalte } 1)$. Nach Lemma B, Schritt 1, haben diese Zeilen über $F$ (und damit auch über $F(p_1) = K(p)$) **exakt** den Rang $t_0 = 1$. Insbesondere existiert ein Index $r$ mit $G_r(p) \ne 0$.
- **Faktorisierung in $R_p = K[p_1, p_2, p_3]$:** Nach Wahl einer festen $K$-Basis von $Q$ besteht $G_r$ aus $3\dim Q$ homogenen Polynomen vom Grad $2$ in dem faktoriellen Ring $R_p$. Da jeder Teiler eines homogenen Polynoms homogen ist, ist der größte gemeinsame Teiler $d \in R_p \setminus \{0\}$ der Einträge von $G_r$ homogen vom Grad $2 - \delta$ ($\delta \in \{0, 1, 2\}$), und $G := G_r / d \in Q^3 \otimes_K R_p$ ist homogen vom Grad $\delta$ mit teilerfremden Einträgen. Wegen Rang $1$ über $K(p)$ gilt für jedes $i$ eine Darstellung $G_i = (u_i/v_i) G$ mit teilerfremden $u_i, v_i \in R_p$. Aus $v_i G_i = u_i G$ folgt, dass $v_i$ jeden Eintrag von $G$ teilt, also $v_i \in K^\times$. Somit ist $f_i := u_i / v_i \in R_p$ ein Polynom, und jedes $f_i \ne 0$ ist homogen vom Grad $2 - \delta$.
- **Koeffizientenvergleich für $Q_0 = \sum_i D_i(\ker\operatorname{tr})$:** Für festes $a < b$ mit drittem Index $c$ liefert Ausmultiplizieren von $G_{i, ab}(p) = p_a D_i(p, e_b) - p_b D_i(p, e_a)$:
  - Koeffizient von $p_a^2$: $D_i(e_a^* \otimes e_b)$,
  - Koeffizient von $p_b^2$: $-D_i(e_b^* \otimes e_a)$,
  - Koeffizient von $p_a p_b$: $D_i(e_b^* \otimes e_b - e_a^* \otimes e_a)$,
  - Koeffizient von $p_a p_c$: $D_i(e_c^* \otimes e_b)$,
  - Koeffizient von $p_b p_c$: $-D_i(e_c^* \otimes e_a)$,
  - Koeffizient von $p_c^2$: $0$.
  Alle auftretenden Argumente liegen in $\ker\operatorname{tr}$, und die sechs Nebendiagonaltensoren zusammen mit $e_2^* \otimes e_2 - e_1^* \otimes e_1$ und $e_3^* \otimes e_3 - e_1^* \otimes e_1$ spannen $\ker\operatorname{tr}$ über $\mathbb{Z}$ und damit über **jedem** Körper $K$ (auch in Charakteristik $2$ und $3$) auf. Da $p_1, p_2, p_3$ formale Unbestimmte sind, sind die quadratischen Monome auch über endlichen Körpern (einschließlich $\mathbb{F}_2$) linear unabhängig. Somit ist $Q_0$ genau der $K$-Spann aller $Q$-wertigen Koeffizienten der $G_i$.

### 3.2 Grad höchstens eins ($\delta \le 1$, §3.2) und Charakteristik 2

Durch Einsetzen der Definition von $G_r$ prüft man direkt die Polynomidentität
$$p_1 G_{r,23} - p_2 G_{r,13} + p_3 G_{r,12} = 0$$
und nach Division durch $d \ne 0$ im Integritätsring $R_p$ ebenso $p_1 G_{23} - p_2 G_{13} + p_3 G_{12} = 0$.

- $\delta = 0$ ist unmöglich, da lineare Unabhängigkeit von $p_1, p_2, p_3$ sofort $G_{23} = G_{13} = G_{12} = 0$ erzwingt, gegen $G \ne 0$.
- Bei $\delta = 1$ schreibt sich $(G_{23}, -G_{13}, G_{12})^{\mathsf{T}} = A p$ mit einer $3 \times 3$-Matrix $A$ mit Einträgen in $Q$. Die Syzygie lautet als Polynomidentität in $Q \otimes_K R_p$:
  $$p^{\mathsf{T}} A p = \sum_{a=1}^3 A_{aa} p_a^2 + \sum_{1 \le a < b \le 3} (A_{ab} + A_{ba}) p_a p_b = 0.$$
  **Charakteristik 2:** Da es sich um einen Koeffizientenvergleich von Monomen in $K[p_1, p_2, p_3]$ handelt, tritt vor $A_{aa} p_a^2$ kein Faktor $2$ auf; es folgt auch in Charakteristik $2$ exakt $A_{aa} = 0$ für $a = 1, 2, 3$ sowie $A_{ab} = -A_{ba}$ ($= A_{ba}$ in Charakteristik $2$). Alle Einträge von $A$ liegen also im Spann der drei Elemente $A_{12}, A_{13}, A_{23} \in Q$. Da $G_i = f_i G$ mit $f_i \in K[p_1, p_2, p_3]$, liegen sämtliche $Q$-Koeffizienten aller $G_i$ ebenfalls in diesem Spann, also $\dim Q_0 \le 3$.
- Zusammen mit Lemma B, Schritte 3–4 ($\dim Q/Q_0 \le \lfloor m/3 \rfloor$, gültig in jeder Charakteristik und über jedem Körper $K$, vgl. `erkundung/antigravity-gegenlesung-333.md`, Punkt 2), folgt $\dim Q \le 3 + \lfloor m/3 \rfloor$.

### 3.3 Grad zwei ($\delta = 2$, §3.3): Spur eins, Charakteristik 2 und 3, endliche Körper

Bei $\delta = 2$ sind alle $f_i$ konstant in $K$; Normierung auf $c_i := f_i / f_r \in K$ gibt $G_i = c_i G_r$ mit $c_r = 1$.

- **Behandlung von Spur eins und Charakteristik 3:** Nach dem Koeffizientenvergleich in §3.1 verschwindet $D_i - c_i D_r$ auf $\ker\operatorname{tr}$. Da $\operatorname{tr} : V^* \otimes V \to K$ über jedem Körper surjektiv ist ($\operatorname{tr}(e_1^* \otimes e_1) = 1$), liefert die universelle Eigenschaft des Quotienten ein eindeutiges $z_i \in Q$ mit $(D_i - c_i D_r)(\omega) = \operatorname{tr}(\omega) z_i$ für alle $\omega \in V^* \otimes V$, also
  $$D_i(p, v) = c_i D_r(p, v) + p(v) z_i. \tag{2}$$
  Dies benutzt **nicht** die Zerlegung $V^* \otimes V = \ker\operatorname{tr} \oplus K \cdot I_3$ und trägt daher auch in Charakteristik $3$ (wo $I_3 \in \ker\operatorname{tr}$ liegt).
  Einsetzen von (2) in die linearisierte projizierte Brent-Gleichung (1) ergibt für jedes $\phi \in (X_K \otimes Y_K)^*$ und jedes $\omega \in V^* \otimes V$:
  $$\left(\sum_i \phi(C_i) c_i\right) D_r(\omega) + \operatorname{tr}(\omega) \left(\sum_i \phi(C_i) z_i\right) = \operatorname{tr}(\omega) \pi(\phi).$$
  Wegen $G_r \ne 0$ existiert nach §3.1 ein $\omega_0 \in \ker\operatorname{tr}$ mit $D_r(\omega_0) \ne 0$ in $Q$. Einsetzen von $\omega_0$ gibt $(\sum_i \phi(C_i) c_i) D_r(\omega_0) = 0$, also $\sum_i \phi(C_i) c_i = 0$ für jedes $\phi$. Einsetzen eines Tensors $\omega_1$ der Spur eins (etwa $\omega_1 = e_1^* \otimes e_1$, gültig in jeder Charakteristik) liefert dann $\pi(\phi) = \sum_i \phi(C_i) z_i$ für jedes $\phi$. Da $\pi$ surjektiv ist, spannen die $z_i$ ganz $Q$ über $K$ auf.
- **Matrizen $M_i(H)$ und Unterraum $E$:** Mit $Q^* = S_0^\perp \subseteq X_K \otimes Y_K \cong K^{3 \times m}$ ist $E = \{H \in S_0^\perp : \text{erste Zeile von } H \text{ ist } 0\}$ der Kern der linearen Abbildung $S_0^\perp \to K^m$ (erste Zeile), hat also $\dim_K E \ge \dim_K Q - m$. Für jedes $H \in E$ hat $H$ höchstens Rang $2$ (nur zwei möglicherweise von null verschiedene Zeilen), also hat $M_i(H)$ — definiert durch $p M_i(H) v = \langle H, D_i(p, v) \rangle = L_i(p)^{\mathsf{T}} H B_i(v)$, in Matrixform $M_i(H) = A_i^{\mathsf{T}} H \tilde B_i$ — ebenfalls Rang höchstens $2$. Paaren von (2) mit $H$ liefert wegen $p(v) = p I_3 v$ exakt
  $$M_i(H) = c_i M_r(H) + z_i(H) I_3. \tag{3}$$
- **Generisches $H$, endliche Körper, Inseparabilität:** Ist $e := \dim_K E = 0$, gilt $\dim Q - m \le 0 \le 2$ trivial. Sei $e \ge 1$, $H_1, \dots, H_e$ eine $K$-Basis von $E$, und $H = \sum_{j=1}^e t_j H_j \in E \otimes_K L_E$ über dem Funktionenkörper $L_E = K(t_1, \dots, t_e)$ in unabhängigen Unbestimmten $t_1, \dots, t_e$.
  - Auch über $L_E$ hat $H$ erste Zeile null, also $\operatorname{rk}_{L_E}(M_i(H)) \le 2$ und $\det(M_i(H)) = 0$ für alle $i$.
  - Gleichung (3) ist $K$-linear in $H$ und gilt unverändert über $L_E$.
  - Für $c_i = 0$ folgt $0 = \det(z_i(H) I_3) = z_i(H)^3$ im Körper $L_E$, also $z_i(H) = 0$.
  - Für $c_i \ne 0$ ist mit $\lambda_i := -z_i(H)/c_i \in L_E$ genau $0 = \det(M_i(H)) = (-c_i)^3 \det(\lambda_i I_3 - M_r(H))$, also ist $\lambda_i$ Nullstelle des normierten kubischen Polynoms $\chi(T) = \det(T I_3 - M_r(H)) \in L_E[T]$.
  - Da $\chi(0) = -\det(M_r(H)) = 0$ ist, teilt $T$ das Polynom $\chi(T)$: $\chi(T) = T \cdot q(T)$ mit einem normierten quadratischen Polynom $q(T) \in L_E[T]$. Jede von null verschiedene Nullstelle $\lambda_i \in L_E$ von $\chi(T)$ ist Nullstelle von $q(T)$. Über **jedem** Körper $L_E$ (unabhängig von Charakteristik, Endlichkeit von $K$ oder Separabilität von $q$; bei Inseparabilität gibt es höchstens eine Nullstelle) hat $q(T)$ höchstens **zwei** verschiedene Nullstellen in $L_E$. (Auch der Sonderfall $M_r(H) = 0$ ist abgedeckt: $\chi(T) = T^3$ hat keine Nullstelle $\ne 0$.)
  - Die Auswertung $\operatorname{ev}_H : E^* \to L_E$, $\psi \mapsto \sum_{j=1}^e \psi(H_j) t_j$, ist $K$-linear und wegen der $K$-Unabhängigkeit der Unbestimmten $t_1, \dots, t_e$ injektiv — ohne jede Voraussetzung an $|K|$ (insbesondere auch für $K = \mathbb{F}_2$).
  - Daher treten unter den Linearformen $-z_i|_E / c_i \in E^*$ ($c_i \ne 0$) höchstens zwei verschiedene von null verschiedene Elemente auf; alle übrigen $z_i|_E$ sind null. Da $\{z_i\}$ ganz $Q$ aufspannt, spannen die Einschränkungen $\{z_i|_E\}$ ganz $E^*$ auf. Folglich ist $\dim_K E = \dim_K E^* \le 2$ und damit $\dim_K Q \le m + 2$.

---

## 4. §4, Ausschluss aller Profile — **trägt**

**hergeleitet.** Prüfung aller fünf Zeilen aus §1 sowie der durch (Z) gestrichenen Zeile:

| Zeile | $(m, g, h, l, s, \sigma_R, t)$ | $\dim Q = 3m - \sigma_R$ | Ausschluss |
|---:|---|---:|---|
| 1 | $(5, 2, 4, 6, 6, 7, 2)$ | $8$ | §2: $\dim C_2 = 2 > 1$ bei $\dim J = 10 = \binom{5}{2}$ |
| 2 | $(5, 2, 4, 6, 6, 8, 0)$ | $7$ | §2: $\dim C_2 = 2 > 1$ bei $\dim J = 10 = \binom{5}{2}$ |
| 3 | $(5, 3, 4, 5, 6, 7, 1)$ | $8$ | §3: $t_0 = 1$, $\dim Q = 8 > 7 = m + 2$ |
| 4 | $(6, 3, 4, 5, 8, 8, 1)$ | $10$ | §3: $t_0 = 1$, $\dim Q = 10 > 8 = m + 2$ |
| 5 | $(6, 3, 5, 7, 7, 9, 1)$ | $9$ | §3: $t_0 = 1$, $\dim Q = 9 > 8 = m + 2$ |
| (Z) | $(5, 3, 3, 3, 7, 6, 1)$ | $9$ | §3: $t_0 = 1$, $\dim Q = 9 > 7 = m + 2$ |

Alle sechs Zeilen werden ausgeschlossen. Dabei liefert Lemma A bei $g = 3$ (und $e = 1$) ohne Rückgriff auf (Z) das konstante $S_0$ über $K$ mit $\dim S_0 = d = \sigma_R = m - 2 + h$ und $t_0 = t = 1$. In der Tat schließt §3 zusammen mit (Bil) und Lemma A für $g = 3$ bei $m \in \{5, 6\}$ sogar jedes $h \le \lfloor (m+4)/2 \rfloor$ direkt aus (für $m = 5$: $h \le 4 \implies \dim Q = 12 - h \ge 8 > 7$; für $m = 6$: $h \le 5 \implies \dim Q = 14 - h \ge 9 > 8$), sodass für $g = 3$ bei $m = 5, 6$ weder (Z) noch Lemma B als Eingangsfilter erforderlich ist.

---

## Grenzen und Offenlegung

- Eine Sitzung, keine Subagenten, keine Fremdmodelle (`CLAUDE.md` Regeln 13 und 14).
- Rechenzeit insgesamt unter 5 Sekunden (`CLAUDE.md` Regel 15).
- Die aus `erkundung/fable-333-plus-eins.md` übernommenen Bausteine wurden bereits in `erkundung/antigravity-gegenlesung-333.md` geprüft; (Z) aus `erkundung/chatgpt-dimension-drei-gesamtbericht.md`, Teil I §2.1, wurde hier direkt mitgeprüft.
- Die positiven Urteile dieses Berichts sind eine Gegenlesung außerhalb der Stufen und kein formaler Status im Sinne von `PROTOKOLL.md`.
