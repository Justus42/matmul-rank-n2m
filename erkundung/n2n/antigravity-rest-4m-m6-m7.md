Außerhalb der Stufen, ungeprüft, kein Status.

# Reste bei ⟨4,2,6⟩ (Länge 38) und ⟨4,2,7⟩ (Länge 44) aus den Paketen A und B (Antigravity)

## 0. Ergebnisübersicht und Lesestand

**Übernommen (Git).** Auftrag: `erkundung/n2n/auftrag-antigravity-rest-4m-m6-m7.md` auf Zweig `main`. Lesestand ist der erste Commit auf der ersten Elternlinie von `main`, der die Auftragsdatei enthält: `171eda9a493df94dbead60111d94efcdfcc58c2b` (Merge pull request #1349 from Justus42/begleitchat-runde-m6-m7-beweisfassung; Zweig-Commit `d620ba47aeff2283d03cdd5bc4927e2ccb75ce92`). Gelesen wurden `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11) sowie `versuche/` (insbesondere `V-R4M-astra-paket-a.md`, `V-R4M-paket-b-faser.md`, `V-R4M-astra-rueckkehr.md`, `V-R4M-runde2-scheibe.md` und `V-R4M-runde3-eigenwert.md`).

**Übernommen (Ausgangsbestand).** Gegenstand sind die 24 offenen Zustände aus den beiden noch nicht gegengelesenen Astra-Berichten:
- **Paket A** (`erkundung/n2n/codex-astra-4m-m6-m7-paket-a.md` §7): 14 Zustände (11 bei $m = 6$, 3 bei $m = 7$).
- **Paket B** (`erkundung/n2n/codex-astra-4m-m6-m7-paket-b.md` §6): 10 Zustände (5 bei $m = 6$, 5 bei $m = 7$).

Die nicht begründete pauschale Schranke $e \le 1$ bei $\gamma = 1, \dim S = 2$ aus `opus-vorsortierung-4m-m6-m7.md` §2.2 wird **nirgends** verwendet. Wo $e = 1$ bei $\gamma = 1, \dim S = 2$ genutzt wird, wird diese Schranke im konkreten Fall aus Astras $e \le l - q - 2$ (Paket A §5.1) oder explizit über VAR + CT hergeleitet.

**Hergeleitet (Hauptergebnis, relativ zu den in §1 genannten Eingängen, über jedem Körper einschließlich Charakteristik 2).** Von den 24 offenen Zuständen werden **7 vollständig ausgeschlossen** (5 von 10 aus Paket B, 2 von 14 aus Paket A); in 10 weiteren Zuständen werden wesentliche Zweige (insbesondere alle $\dim S = 1$-Zweige der betroffenen $\gamma = 1$- und $m = 7$-Profile, der gesamte $t = 2$-Zweig von `(5,8,13,0,1), γ = 1` sowie $q = 3$, $r \in \{2, 3\}$ und $\beta \ge 1$) ausgeschlossen.

**Vollständig ausgeschlossene Zustände (7):**
1. **Paket B, $m = 6$, `(4,5,10,1,1)`, $\Delta = 1, \gamma = 0$** (über Lemma L1 / Paket A §3).
2. **Paket B, $m = 7$, `(5,8,13,1,1)`, $\Delta = 1, \gamma = 0$** (über Paket B §5 + Lemma L1).
3. **Paket B, $m = 6$, `(4,6,11,1,0)`, $\Delta = 1, \gamma = 0$** (über L1, HH, GL, HROOT $\implies \dim D^+(v) = 1 > s = 0$).
4. **Paket B, $m = 6$, `(4,6,11,1,1)`, $\Delta = 1, \gamma = 0$** (über L1, HH, GL, HROOT, Lemma L2 / Q10-Hülle + $U \otimes J_0 \subseteq R^+ \implies Y_* = Y_0 \implies 7 = 6$).
5. **Paket B, $m = 6$, `(5,8,13,1,0)`, $\Delta = 1, \gamma = 1$** (über Lemma L3 / `V-Fibre` für $\dim S = 1$ sowie Lemma L4 / `T-Slice` + Paket A §5.1 für $\dim S = 2$).
6. **Paket A, $m = 6$, `(5,8,12,0,1)`, $\Delta = 1, \gamma = 1$** (über Lemma L3 / `V-Fibre`, Lemma L4 / `T-Slice`, Lemma L2 / `Q10-M4` und Paket A §5.1).
7. **Paket A, $m = 7$, `(6,9,14,0,1)`, $\Delta = 1, \gamma = 1$** (über Lemma L3 / `V-Fibre`, Lemma L4 / `T-Slice`, Lemma L2 / `Q10-M4` und Paket A §5.1).

**Offen.** Es verbleiben **17 offene Zustände** (5 aus Paket B, 12 aus Paket A), aufgeführt in §6. Alle neuen Herleitungen sind Prosa ohne unabhängige Gegenlesung und ohne Lean-Formalisierung. Gescheiterte Ansätze zu den verbleibenden Gruppen stehen nach Regel 7 in `versuche/V-R4M-m6-m7-rest.md`.

---

## 1. Eingänge, übernommene ungeprüfte Aussagen und Präzisierung von Paket A §3.1

**Übernommen (geprüfte / gegengelesene Grundlagen).** Nach Erweiterung des Konstantenkörpers zum algebraischen Abschluss $k$ arbeiten wir über $F = k(z)$ mit $X = F^4$, $Y = F^m$ ($m \in \{6, 7\}$), nulltermfreien linearen Pencils $a_t(z) = A_t + z C_t$, $b_t(z) = B_t + z J_t$ und konstanter Ausgabe $W$ mit den vier Brent-Gleichungen (B4): $W(ab) = 0$, $W(\dot a b) = I$, $W(a \dot b) = -I$, $W(\dot a \dot b) = 0$ (insbesondere $W(CB) = I$). Notation für $R_z$, $R^c$, $R^+$, $e = \dim R^+ - \dim R_z$, $\mathcal L^+ = (R^+)^\perp$, SN, FR, CS-Z ($Z \subset S^\perp$, $U = S_Z = Z^\perp$, $G_z = R_z \cap (U \otimes Y^*)$, $g_{\text{slice}} = l - q$, $N_v$, $Y_0$, $J_0 = Y_0^\perp$ mit $\dim J_0 = 2q - m$), VAR, VZ, RP, HH, HROOT, ROOT-V, FR-V, SV und CT aus `chatgpt-familie-4m-einheitlich.md` §3, `chatgpt-4210-schlupf-eins.md` §§2–3, `chatgpt-4m-paket-a8-1.md` §4, `chatgpt-4m-paket-a8-2.md` §§3, 5, `chatgpt-4m-paket-a9-1.md` §3, `chatgpt-4m-paket-a9-2.md` §§3–4. Weiter übernommen: `GL` und `AG9` aus `opus-rest-4m-m9.md` §§3, 5.1; `SPEC-t`, `SJ` und `PR` aus `antigravity-rest-4m-m8.md` Lemma 1 und `opus-rest-4m-runde2.md` §§2–3; das reparierte Zähllemma für $k \in \{0, 1\}$ und die generische Faser aus `codex-astra-rest-4m.md` §§4–5 mit `opus-gegenlesung-astra-rest-4m.md` §4.3 und `antigravity-neon-gegenlesung-astra-rest-4m.md` Prüfpunkt 4.

**Übernommen (aus den noch nicht gegengelesenen Berichten zu $m = 6$ und $m = 7$).** Da die drei Berichte `opus-vorsortierung-4m-m6-m7.md`, `codex-astra-4m-m6-m7-paket-a.md` und `codex-astra-4m-m6-m7-paket-b.md` noch nicht gegengelesen sind, werden alle aus ihnen übernommenen Bausteine explizit genannt:
1. Aus `opus-vorsortierung-4m-m6-m7.md` §5 und `ausgabe.txt`: die Restlisten, die überlebenden Zweige $(q, t, \dim S)$ der Pakete A und B sowie die Ausnahmen von Pass 1/2 (ohne die pauschale $e \le 1$-Schranke bei $\gamma = 1, \dim S = 2$).
2. Aus `codex-astra-4m-m6-m7-paket-a.md`:
   - §2: die Verschärfung für $k = 1$, $g \le d + u(\ell)$ mit $u(\ell) = \max(1, \lfloor(\ell - 1)/2\rfloor - 1)$ (aus $2b + j \le \ell$), sowie $M = 2 \implies g \le 2$;
   - §3: das $k = 2$-Zähllemma (3) für $n = 4$,
     $$g \le \max\big(2d,\, d + 4,\, d + 2u(\ell) + 1,\, d + \lfloor(\ell - 1)/2\rfloor + 1\big), \tag{3}$$
     mit unserer nachstehenden Präzisierung eines Randfalls in §3.1;
   - §4.2: die Dimensions- und Kernschranken nach Projektion modulo $P_T$ bzw. $X^* \otimes K_1$ bei $(K, t) = (3, 2)$ und $(2, 1)$;
   - §5.1: die Schranke $e \le G_0 - 2$ bei $\gamma = 1, \dim S = 2$ (auch nach einer rechten Projektion mit vollständig in $R^c$ liegendem Projektionskern, insbesondere $e \le l - q - 2$ ohne Projektion und $e \le l - q - 4$ bei konstantem $X^* \otimes \beta \subseteq R^c$);
   - §7: die Tabelle der 14 noch offenen Zustände samt `ausgabe.txt`.
3. Aus `codex-astra-4m-m6-m7-paket-b.md`:
   - §3: die Rückkehrbedingung $d + k = L \implies M - d \le s$ auf einer konstanten rechten Einschränkung $H$;
   - §5: die Faserreduktion bei $m = 7, l = 8$ (`(5,8,13,1,1)`), wonach bei $\gamma = 0$ nach Ausschluss von $r \ge 2$ und bewegtem $K_1$ genau ein konstantes $K_1$ mit $H = K_1^\perp$, $M = 6$, $L \le 7$ verbleibt;
   - §6: die Tabelle der 10 noch offenen Zustände samt `ausgabe.txt`.

**Hergeleitet (Prüfung und Präzisierung von Paket A §3.1 für den Randfall $T = L$ bei $N = 9$).** Alle Schritte von Paket A §3 wurden nachgerechnet (einschließlich Charakteristik 2: die Klassifikation singulärer $2 \times 2$-Matrizenräume, das Differentialargument in §3.1 über Koeffizientenvergleich in $\tau$, die alternierende Paarung auf $V_1 \times V_2$ durch Basiswahl $v(e_1, f_2) = v(e_2, f_1) = 1$, $v(e_1, f_1) = v(e_2, f_2) = 0$ in §3.2 sowie die $T$-Invarianz von $B + TB$). Eine kleine Formulierungslücke tritt in Paket A §3.1 (Absatz 4, Zeile 72) im Fall ohne dreifachen Schnitt auf: Dort wird eine Gerade $L$ mit höchstens $\lfloor N/2 \rfloor$ Nachbarn gewählt und mit einer generischen Ebene $H_0 \supset L$ geschnitten; die Aussage „Vier kollineare unter den übrigen $N - 1$ Punkten enthalten mindestens drei von zu $L$ windschiefen Geraden“ gilt nur für eine Gerade $T \ne L$, denn bei $N = 9$ darf $L$ genau $4$ Nachbarn besitzen, deren $4$ Schnittpunkte mit $H_0$ alle auf $L$ liegen. Die Begründung schließt sich charakteristikfrei wie folgt:
- Bezeichne $k \le \lfloor N/2 \rfloor$ die Zahl der Nachbarn von $L$ und $m = N - 1 - k \ge 4$ die Zahl der zu $L$ windschiefen Geraden, mit Schnittpunkten $P_1, \dots, P_m \in H_0 \setminus L$.
- Gibt es eine Gerade $T \ne L$ in $H_0$, die mindestens vier der $N - 1$ Punkte enthält, so liegt höchstens einer auf $L$, also mindestens drei unter $P_1, \dots, P_m$. Diese drei windschiefen Geraden sind wie in Paket A §3.1 paarweise windschief und bestimmen eine glatte Quadrik $Q$ mit veränderlichen Transversalen $T$, die $L$ in beweglichen Punkten treffen; kein fester Nachbar-Schnittpunkt auf $L$ kann also dauerhaft auf $T$ liegen. Folglich liegen mindestens vier der $P_i$ auf $T$, und zusammen mit $L$ liegen fünf Geraden auf $Q$, was den generischen Kegelschnitt eindeutig auf $Q$ festlegt.
- Gibt es keine Gerade $T \ne L$ mit vier der $N - 1$ Punkte, betrachte für ein beliebig vorgegebenes $q \in L$ die Grenzkonik $C_0$ auf $H_0$ entlang der Ebenenfamilie $f + \tau g = 0$ mit $g(q) = 0, g|_L \not\equiv 0$.
  - Bei $k \ge 3$ liegen mindestens drei der Schnittpunkte auf $L$, sodass jede Grenzkonik $C_0$ die Gerade $L$ enthält ($C_0 = L \cup L'$); dann liegen alle $m \ge 4$ Punkte $P_1, \dots, P_m \notin L$ auf $L' \ne L$, Widerspruch.
  - Bei $k \le 2$ gilt $m = N - 1 - k \ge 6$. Enthalten $P_1, \dots, P_m$ kein kollineares Tripel, bestimmen fünf von ihnen eine von $q$ unabhängige eindeutige Konik $C_0$; da $q \in L$ frei wählbar ist, folgt $L \subset C_0$, sodass $P_1, \dots, P_m$ auf der Restgeraden $L' \ne L$ liegen, Widerspruch. Enthalten $P_1, \dots, P_m$ ein kollineares Tripel auf $L' \ne L$, so enthält $C_0$ die Gerade $L'$, und die mindestens $m - 3 \ge 3$ Punkte außerhalb $L'$ liegen auf der Restgeraden $L'' \ne L$, die dadurch eindeutig (unabhängig von $q$) bestimmt ist; $C_0 = L' \cup L''$ kann nicht ganz $L$ enthalten, Widerspruch. $\square$

---

## 2. Neue Lemmata (vollständig, einschließlich Charakteristik 2)

### 2.1 Lemma L1 (Wurzelzählung bei $M = 6, \ell \le 7$)

**Aussage (hergeleitet, relativ zu Paket A §§2–3).** Sei $n = \dim X = 4$, $H \subseteq Y$ konstant der Dimension $M = 6$, und $P = R^+|_{X \otimes H}$ ein konstanter Raum mit $\dim P = 6 + \ell$, $\ell \le 7$. Dann ist die Existenz eines aktiven Wurzelsystems mit $g = 3M - \ell = 18 - \ell$ unabhängigen Klassen $C_i \otimes d_i \bmod P$ unmöglich — unabhängig von $s$ und $\rho^+$.

**Beweis (hergeleitet).** Sei $d = \dim \langle d_i \rangle \le \min(6, \ell)$ und $d + k = \dim \langle p_i \otimes d_i \rangle \le \ell$. Es gelten $g \le 3d - k$, bei $k = 0$ die Schranke $g \le d$, bei $k = 1$ die Schranke $g \le d + u(\ell)$ mit $u(\ell) = \max(1, \lfloor(\ell - 1)/2\rfloor - 1)$ (Paket A §2), und bei $k = 2$ die Schranke (3) aus Paket A §3.
- **Fall $\ell \le 6$:** Dann ist $g = 18 - \ell \ge 12$.
  - $d \le 4$: $3d - k \le 12$, also erzwingt $g \ge 12$ notwendig $d = 4, k = 0$, was $g \le 4 < 12$ widerspricht.
  - $d = 5$: $k \le \ell - d \le 1$, also $g \le 5 + u(6) = 5 + 1 = 6 < 12$.
  - $d = 6$: $k \le \ell - d = 0$, also $g \le 6 < 12$.
- **Fall $\ell = 7$:** Dann ist $g = 18 - 7 = 11$ und $u(7) = \max(1, 3 - 1) = 2$.
  - $d \le 3$: $3d - k \le 9 < 11$.
  - $d = 4$: Aus $11 \le 3d - k = 12 - k$ folgt $k \le 1$, also $g \le 4 + 2 = 6 < 11$.
  - $d = 5$: Es gilt $k \le 7 - 5 = 2$. Für $k \le 1$ ist $g \le 5 + 2 = 7 < 11$. Für $k = 2$ liefert (3):
    $$g \le \max(2 \cdot 5,\ 5 + 4,\ 5 + 2 \cdot 2 + 1,\ 5 + 3 + 1) = \max(10, 9, 10, 9) = 10 < 11.$$
  - $d = 6$: $k \le 7 - 6 = 1$, also $g \le 6 + 2 = 8 < 11$.

In allen Fällen ergibt sich ein Widerspruch. $\square$

---

### 2.2 Lemma L2 (`Q10-Hülle` auf einer konstanten Einschränkung und Ausschluss von `Q10-M4`)

**Aussage (hergeleitet, charakteristikfrei einschließlich Charakteristik 2).** Sei $H \subseteq Y$ ein konstanter Unterraum der Dimension $M$ und $P = R^+|_{X \otimes H}$ ($\dim P = M + \ell$). Besitzt der konstante Quotient $p^+ : X \otimes H \to P^*$ an einem generischen konstanten Anker $v \in X_k$ (mit $a_t(v) \ne 0$ für alle Originalzeilen $t$) einen konstanten eindimensionalen vollen Rückkehrkern $D_H(v) = k y_0 \subseteq H$ (d. h. $p^+(X, y_0) \subseteq p^+(v, H)$), so gilt:
1. Die eindeutige konstante Rückkehrabbildung $E : X \to H$ mit $p^+(x, y_0) = p^+(v, E(x))$ ist injektiv (also $M \ge 4$), und die quadratische Abbildung
   $$Q^+ : \operatorname{Sym}^2 X \longrightarrow p^+(X \otimes E(X)) \subseteq P^*,\qquad x_1 x_2 \longmapsto p^+(x_1, E(x_2)),$$
   ist injektiv über jedem Körper (einschließlich Charakteristik 2). Insbesondere gilt
   $$\dim P = M + \ell \ge 10, \qquad R^+|_{X \otimes E(X)} = \operatorname{Sym}^2 X^* \text{ (unter } E : X \xrightarrow{\sim} E(X)\text{)}.$$
2. **Folgerung (`Q10-M4`).** Gilt auf $P = R^+|_{X \otimes H}$ für das Wurzelsystem $d + k = \ell$ mit $M - d = 1$, so ist $M \ge 4$ und $M + \ell \ge 10$. Insbesondere ist $(M, \ell, d, k) = (4, 5, 3, 2)$ unmöglich, und für $(M, \ell) = (4, \le 5)$ bei $s \le 1$ existiert kein zulässiges Wurzeltupel $(d, k)$.

**Beweis (hergeleitet).**
1. *Existenz, Konstanz und Injektivität von $E$:* Da $p^+(v, -) : H \to P^*$ nach SN injektiv ist, bestimmt $p^+(x, y_0) = p^+(v, E(x))$ eine eindeutige lineare Abbildung $E : X \to H$, die über $k$ definiert ist, weil $P, v, y_0$ konstant sind. Wegen $\ker(X \otimes H \to P^*) = \mathcal L^+ \cap (X \otimes H) \subseteq \ker M_z$ gilt auf jeder Originalzeile $t$ die Identität
   $$a_t(x)\, b_t(y_0) = a_t(v)\, b_t(E(x)) \qquad (\forall x \in X).$$
   Da $a_t(v) \ne 0$ für alle $t$ gilt, ist $E : X \to H \subseteq Y$ nach FR-konstant (A8-2 §3.1, gültig in jeder Charakteristik) injektiv; somit $M = \dim H \ge 4$.
2. *Wohldefiniertheit und Injektivität von $Q^+$:* Auf jeder Originalzeile $t$ ist $\mu_t := b_t(y_0)/a_t(v)$ definiert und $a_t(x_1) b_t(E(x_2)) = \mu_t a_t(x_1) a_t(x_2)$ symmetrisch in $(x_1, x_2)$. Daher liegt $x_1 \otimes E(x_2) - x_2 \otimes E(x_1)$ für alle $z$ in $\ker M_z$, als konstanter Tensor also in $\mathcal L^+ \cap (X \otimes H) = \ker(X \otimes H \to P^*)$. Somit ist $Q^+$ wohldefiniert und konstant.
   Sei $\zeta = \sum_{1 \le i \le j \le 4} c_{ij} e_i e_j \in \ker Q^+$ eine konstante Relation in einer konstanten Basis $e_1, \dots, e_4$ von $X_k$. Dann liegt $\sum_{i \le j} c_{ij} (e_i \otimes E(e_j))$ in $\mathcal L^+ \cap (X \otimes H) \subseteq \ker M_z$, sodass auf jeder Originalzeile $t$ gilt:
   $$\sum_{i \le j} c_{ij} \mu_t a_t(e_i) a_t(e_j) = 0.$$
   - Auf links bewegten Zeilen $t$ ist $\mu_t \in k$ konstant (wie in FR8: Einsetzen von $x \in X_k$ mit $a_t(x) = 1$ und $a_t(x) = z$ macht sowohl $\mu_t$ als auch $z \mu_t$ linear-polynomial), also $\dot \mu_t = 0$.
   - Auf links statischen Zeilen $t$ gilt $a_t(z) = u_t(z) q_t$ mit $u_t \in k[z]_{\le 1} \setminus \{0\}$ und $q_t \in X_k^*$ ($q_t(v) \ne 0$). Kürzen von $u_t(z)^2$ ergibt $\mu_t \sum_{i \le j} c_{ij} q_t(e_i) q_t(e_j) = 0$; ist $\mu_t \ne 0$, so verschwindet die konstante Summe $\sum c_{ij} q_t(e_i) q_t(e_j)$, und Multiplikation mit $\dot \mu_t u_t(z)^2$ ergibt $\dot \mu_t \sum c_{ij} a_t(e_i) a_t(e_j) = 0$.
   Folglich gilt auf **allen** Originalzeilen $t$: $\sum_{i \le j} c_{ij} \dot \mu_t a_t(e_i) a_t(e_j) = 0$.
   Ableiten von $b_t(E(x_2)) = \mu_t a_t(x_2)$ nach $z$ und Multiplikation mit $a_t(x_1)$ liefert auf jeder Originalzeile
   $$a_t(x_1) \dot b_t(E(x_2)) = \dot \mu_t a_t(x_1) a_t(x_2) + \dot a_t(x_2) b_t(E(x_1)).$$
   Anwendung von $W$ mit $W(a \dot b) = -I$ und $W(\dot a b) = I$ (B4, in $X \otimes Y$ ohne jede Projektion) gibt die polare Identität
   $$W(\dot \mu\, a(x_1) a(x_2)) = -\big(x_1 \otimes E(x_2) + x_2 \otimes E(x_1)\big).$$
   Summation über $\zeta$ liefert in $X \otimes Y$:
   $$\sum_{1 \le i < j \le 4} c_{ij} \big(e_i \otimes E(e_j) + e_j \otimes E(e_i)\big) + \sum_{i=1}^4 2 c_{ii} \big(e_i \otimes E(e_i)\big) = 0.$$
   Da $E : X \to Y$ injektiv ist, sind die 16 Tensoren $e_i \otimes E(e_j)$ linear unabhängig. In jeder Charakteristik folgt $c_{ij} = 0$ für alle $i < j$ und $2 c_{ii} = 0$.
   - *Charakteristik $\ne 2$:* Sofort $c_{ii} = 0$, also $\zeta = 0$.
   - *Charakteristik $2$:* Da $k$ algebraisch abgeschlossen ist, existiert $\alpha_i \in k$ mit $\alpha_i^2 = c_{ii}$. Setze $w := \sum_{i=1}^4 \alpha_i e_i \in X_k$. Dann gilt in $\operatorname{Sym}^2 X$: $\zeta = \sum_{i=1}^4 \alpha_i^2 e_i^2 = w^2$, also $Q^+(w^2) = p^+(w, E(w)) = 0$. Folglich liegt der Rang-1-Tensor $w \otimes E(w)$ in $\mathcal L^+ \cap (X \otimes H) \subseteq \ker M_z$. Wegen der Injektivität von $E$ gilt für $w \ne 0$ auch $E(w) \ne 0$, im Widerspruch zu SN. Also $w = 0$ und $\zeta = 0$.
   Somit ist $Q^+$ injektiv, $\dim P \ge \dim \operatorname{Sym}^2 X = 10$, und dual $R^+|_{X \otimes E(X)} = \operatorname{Sym}^2 X^*$.
3. *Beweis der Folgerung (`Q10-M4`):* Gilt $d + k = \ell$, so hat $W_0 = \langle p_i \otimes d_i \rangle \subseteq P_v$ Dimension $\ell = \dim P_v$, also $P_v = W_0 \subseteq v^\perp \otimes D$ ($\dim D = d$). Für $0 \ne y_0 \in H \cap D^\perp$ (Dimension $M - d = 1$) verschwindet ganz $P_v$ auf $X \otimes y_0$, also gilt $p^+(X, y_0) \subseteq p^+(v, H)$. Nach Teil 1 folgt $M + \ell \ge 10$. Bei $M = 4, \ell \le 5, s \le 1$ ist für $\ell \le 4$ bereits Paket B §3 leer (`(4, 4, None) -> []`), und für $\ell = 5$ ($g = 7, u(5) = 1$) gilt: $d = 4 \implies k \le 1 \implies g \le 5 < 7$; $d = 3, k \le 1 \implies g \le 4 < 7$; $d = 3, k = 2 \implies d + k = 5 = \ell$ mit $M - d = 1$, widerspricht $4 + 5 = 9 < 10$; $d \le 2 \implies g \le 6 < 7$. $\square$

---

### 2.3 Lemma L3 (Dreierscheiben-Werkzeuge bei $\dim S = 1$)

Sei $\Delta = 1$, $\dim S = 1$ ($S = k \alpha_0$), $V := S^\perp \subset X$ ($\dim V = 3$). Nach CS ist $R_V := R_z|_{V \otimes Y} = R^c|_{V \otimes Y}$ konstant mit $\dim R_V = m + l_V$, wobei $l_V = l - \dim(R_z \cap (S \otimes Y^*))$. Bei $\gamma = 1$ gilt $\dim(R_z \cap (S \otimes Y^*)) \ge 2$ (`4210 Schlupf eins §3.1`), also $l_V \le l - 2$. Sei $a := \rho_V \le \rho$ der generische Paarrang auf $V$, $b := \dim D_V(v)$ die Dimension des konstanten 3-Scheiben-Rückkehrkerns am generischen Anker $v \in V_k$, $j_V := m - a - b$, und $d_V, k_V$ die Wurzelgrößen von $R_V$ auf $V \otimes Y$ ($g_V = 2m - l_V$, $d_V + k_V \le l_V$, $k_V \le l_V - a$).

**Aussage (hergeleitet, charakteristikfrei einschließlich Charakteristik 2).** Es gelten:
1. **(`Q6-V`)** $6b \le m + l_V$; allgemeiner gilt $6 b_H \le \dim H + L_H$ für jede konstante rechte Einschränkung $R_V|_{V \otimes H}$ mit Rückkehrkern $D_{V, H}(v) \subseteq H$ der Dimension $b_H \le 2$.
2. **(`WS3-V`)** $d_V \ge 2(m - a) + \mathbf 1_{j_V > 0}$.
3. **(`AG9-V`)** Ist $a = \rho$, so gilt $l - l_V \le m - 3b$.
4. **(`V-Fibre`)** Ist $\gamma = 1$, $l - \rho = 3$, $t = 2$ (Hyperebenenfall) und $(m, l) \in \{(6, 8), (7, 9)\}$, so ist $\dim S = 1$ unmöglich.
5. **(`GL-V`)** Ist $\gamma = 0$, $\dim S = 1$ (also $e = 1$) und $\rho^+ = \rho + 1$, so gilt $a \le \rho - 1$.

**Beweis (hergeleitet).**
1. *Beweis von `Q6-V`:* Für $b \le 1$ ist $6b \le 6 \le m \le m + l_V$ trivial (bei $M_H \ge 6$ analog); nach FR-V gilt $3b \le m$, sodass für $m \in \{6, 7\}$ nur $b = 2$ (bzw. $b_H = 2$ auf $H$ mit $\dim H = 6$) zu zeigen ist. Da $R_V$ konstant ist, hat $D_V(v)$ eine eindeutige konstante injektive 3-Scheiben-Rückkehr $E_V : V \otimes D_V(v) \to Y$ (FR-V, `4210 Schlupf eins §2.1`). Wähle $v \in V_k$ generisch, sodass für jede Originalzeile $t$ mit $a_t|_V \not\equiv 0$ gilt $a_t(v) \ne 0$.
   - *Wohldefiniertheit:* Auf Zeilen mit $a_t|_V \equiv 0$ verschwindet $a_t(v_1) b_t(E_V(v_2 \otimes y)) = 0$ identisch; auf Zeilen mit $a_t(v) \ne 0$ gilt $a_t(v_1) b_t(E_V(v_2 \otimes y)) = (b_t(y)/a_t(v)) a_t(v_1) a_t(v_2)$, symmetrisch in $(v_1, v_2)$. Somit ist $Q_V : \operatorname{Sym}^2 V \otimes D_V(v) \to P_V$, $v_1 v_2 \otimes y \mapsto p_V(v_1, E_V(v_2 \otimes y))$, wohldefiniert und konstant.
   - *Polare Identität (alle Charakteristiken):* Teile alle Originalzeilen $t$ bezüglich $V$ in drei Typen: (0) $a_t|_V \equiv 0$ (dann auch $\dot a_t|_V \equiv 0$); (I) $\dim L_t|_V = 2$ (dann ist $\mu_{y, t} := b_t(y)/a_t(v) \in k$ konstant, $\dot \mu_{y, t} = 0$); (II) $\dim L_t|_V = 1$, also $a_t|_V = u_t(z) q_t$ mit $q_t(v) \ne 0$. Für eine konstante Relation $\zeta = \sum_{i \le j} e_i e_j \otimes y_{ij} \in \ker Q_V$ (in einer konstanten Basis $e_1, e_2, e_3$ von $V_k$) gilt auf allen Zeilen $\sum_{i \le j} \dot \mu_{y_{ij}, t} a_t(e_i) a_t(e_j) = 0$ (bei Typ 0 identisch $0$, bei Typ I wegen $\dot \mu = 0$, bei Typ II durch Kürzen von $u_t(z)^2$ und Ersetzen durch $\dot \mu$). Die polare Identität $W(\dot \mu_y a(v_1) a(v_2)) = -(v_1 \otimes E_V(v_2 \otimes y) + v_2 \otimes E_V(v_1 \otimes y))$ gilt (da Typ-0-Zeilen links wie rechts $0$ beitragen) und liefert wegen der Injektivität von $E_V$ sofort $y_{ij} = 0$ für $i < j$ und $2 y_{ii} = 0$. In Charakteristik $\ne 2$ ist $\zeta = 0$.
   - *Charakteristik $2$ (für $b = 2$):* Wähle eine konstante Basis $d_1, d_2$ von $D_V(v)$. Da $k$ algebraisch abgeschlossen ist, schreibt sich $\zeta = \sum_{i=1}^3 e_i^2 \otimes (c_{i1} d_1 + c_{i2} d_2) = w_1^2 \otimes d_1 + w_2^2 \otimes d_2$ mit $w_1, w_2 \in V_k$.
     - Sind $w_1, w_2$ linear abhängig (etwa $w_2 = \lambda w_1$, $w_1 \ne 0$), so gibt $\zeta = w_1^2 \otimes (d_1 + \lambda^2 d_2)$ den von null verschiedenen Rang-1-Tensor $w_1 \otimes E_V(w_1 \otimes (d_1 + \lambda^2 d_2)) \in \ker M_z$, im Widerspruch zu SN.
     - Sind $w_1, w_2$ linear unabhängig, betrachte die wegen der Injektivität von $E_V$ auch in Charakteristik 2 injektive Einbettung
       $$\iota : \Lambda^2 V \otimes D_V(v) \hookrightarrow \mathcal L_V \subseteq \ker M_z,\qquad (v_1 \wedge v_2) \otimes y \longmapsto v_1 \otimes E_V(v_2 \otimes y) + v_2 \otimes E_V(v_1 \otimes y).$$
       Nach $W(CB) = I$ spannen die Einschränkungen $(C_t \otimes B_t) \circ \iota$ den gesamten Dualraum $(\Lambda^2 V \otimes D_V(v))^*$ (Dimension 6) auf. Auf Typ-0-Zeilen ist $C_t|_V = 0$; auf Typ-II-Zeilen gilt $A_t|_V = \lambda_t q_t$, $C_t|_V = \mu_t q_t$ und $B_t(E_V(x \otimes y)) = \beta_t(y) q_t(x)$, sodass $(C_t \otimes B_t) \circ \iota = 0$ wegen $q_t(v_1) q_t(v_2) + q_t(v_2) q_t(v_1) = 0$; auf Typ-I-Zeilen ist $\mu_{y, t} = \gamma_t(y) \in k$ konstant, also $B_t(E_V(x \otimes y)) = \gamma_t(y) A_t(x)$ und $(C_t \otimes B_t) \circ \iota = (C_t|_V \wedge A_t|_V) \otimes \gamma_t$.
       Auswerten von $\zeta \in \ker Q_V$ auf einer Typ-I-Zeile $t$ ergibt $\gamma_t(d_1) a_t(w_1)^2 + \gamma_t(d_2) a_t(w_2)^2 = 0$ in $k[z]$. Ziehen der Quadratwurzel in Charakteristik 2 liefert $\sqrt{\gamma_t(d_1)} a_t(w_1) + \sqrt{\gamma_t(d_2)} a_t(w_2) = 0$, also für Koeffizienten von $1$ und $z$:
       $$\sqrt{\gamma_t(d_1)} A_t(w_1) + \sqrt{\gamma_t(d_2)} A_t(w_2) = 0,\qquad \sqrt{\gamma_t(d_1)} C_t(w_1) + \sqrt{\gamma_t(d_2)} C_t(w_2) = 0.$$
       Ist $\gamma_t \ne 0$, verschwindet also $(C_t|_V \wedge A_t|_V)(w_1 \wedge w_2) = A_t(w_1) C_t(w_2) + A_t(w_2) C_t(w_1)$. Somit annulliert jedes Typ-I-Funktional den von null verschiedenen Vektor $(w_1 \wedge w_2) \otimes d_1 \in \Lambda^2 V \otimes D_V(v)$, im Widerspruch zur Surjektivität auf $(\Lambda^2 V \otimes D_V(v))^*$.
   Folglich ist $Q_V$ injektiv, also $6b = \dim(\operatorname{Sym}^2 V \otimes D_V(v)) \le \dim P_V = m + l_V$. Dieselbe Rechnung gilt unverändert auf jeder konstanten Einschränkung $R_V|_{V \otimes H}$ (da $\mathcal L_{V, H} \subseteq \ker M_z$).

2. *Beweis von `WS3-V`:* Nach `ROOT-V` (`4210 Schlupf eins §2.1`) gilt mit $T_V := \langle d_i \rangle^\perp \subset Y$ ($\dim T_V = m - d_V$), dass $p_V|_{V \otimes T_V}$ injektiv ist und jeder generische Sternkern $N_x^V = \{y \in Y : p_V(x, y) \in p_V(v, Y)\}$ ($\dim N_x^V = m - a$) in $T_V$ liegt. Für eine generische Basis $v, x_1, x_2$ von $V$ hat $K_{T_V} := \{\xi \in V \otimes T_V : p_V(\xi) \in p_V(v, Y)\}$ Dimension $\le \dim p_V(v, Y) = m$ und enthält die direkte Summe $(v \otimes T_V) \oplus (x_1 \otimes N_{x_1}^V) \oplus (x_2 \otimes N_{x_2}^V)$ der Dimension $(m - d_V) + 2(m - a)$. Das gibt $d_V \ge 2(m - a)$. Bei Gleichheit gilt $K_{T_V} = (v \otimes T_V) \oplus (x_1 \otimes N_{x_1}^V) \oplus (x_2 \otimes N_{x_2}^V)$; für generisches $x = \alpha_1 x_1 + \alpha_2 x_2$ ($\alpha_1, \alpha_2 \ne 0$) und $y \in N_x^V$ liefert $x \otimes y \in K_{T_V}$ sofort $y \in N_{x_1}^V \cap N_{x_2}^V$, also $N_x^V = N_{x_1}^V = D_V(v)$ und $j_V = m - a - b = 0$.

3. *Beweis von `AG9-V`:* Da $\dim S = 1$, gilt $R_z \cap (S \otimes Y^*) = S \otimes J_S$ mit $\dim J_S = l - l_V$. Bei $a = \rho$ hat VAR den Schlupf $\rho - a = 0$, sodass jedes $\beta \in J_S$ für alle generischen $v \in V$ den Kern $D_V(v)$ annulliert (`opus-rest-4m-m9.md` §5.1). Nach dem Scheibentransport und FR-V spannen diese Räume $E_V(V \otimes D_V(v))$ der Dimension $3b$ auf, also $l - l_V = \dim J_S \le m - 3b$.

4. *Beweis von `V-Fibre`:* Nach der generischen Faserrechnung (`codex-astra-rest-4m.md` §5, Paket A §4.2, Paket B §5) enthält $R_z$ über $\bar F$ bei $l - \rho = 3, t = 2$ entweder $X^* \otimes K_1$ ($\dim K_1 = 1$) oder $P_T = \operatorname{span}\{p \otimes Tp : p \in X^*\}$ mit $\operatorname{rk}(T) = r \in \{2, 3, 4\}$.
   - *Fall 4a: $X^* \otimes K_1 \subseteq R_z$, oder $P_T \subseteq R_z$ mit $T(\alpha_0) \ne 0$.* Im zweiten Fall liegt für jedes $p \in X^*$ der polarisierte Tensor
     $$(p + \alpha_0) \otimes T(p + \alpha_0) - p \otimes Tp - \alpha_0 \otimes T(\alpha_0) = \alpha_0 \otimes Tp + p \otimes T(\alpha_0)$$
     in $P_T \subseteq R_z$ (ohne Faktor 2, gültig auch in Charakteristik 2). Einschränkung auf $V = \ker \alpha_0$ tötet $\alpha_0 \otimes Tp$ und ergibt $\bar p \otimes T(\alpha_0) \in R_V$ für alle $\bar p \in V^*$. In beiden Fällen gilt also $V^* \otimes \beta_1 \subseteq R_V$ für ein $\beta_1 \ne 0$. Da $R_V$ konstant ist, gibt der Nullstellensatz ein konstantes $\beta_1 \in Y_k^* \setminus \{0\}$ mit $V^* \otimes \beta_1 \subseteq R_V$. Einschränkung auf $H = \ker \beta_1$ ($M_H = m - 1$) verliert $\dim(V^* \otimes \beta_1) = 3$ Dimensionen, also $L_H = l_V - 2 \le l - 4$ und $g_H = 2(m - 1) - L_H$.
     - Bei $m = 6, l = 8$: $M_H = 5, L_H \le 4, g_H \ge 6$. Mit $d_H + k_H \le L_H \le 4$: $d_H = 4 \implies k_H = 0 \implies g_H \le 4$; $d_H = 3 \implies k_H \le 1 \implies g_H \le 2 \cdot 3 - 1 = 5$; $d_H \le 2 \implies g_H \le 4$. Widerspruch.
     - Bei $m = 7, l = 9$: $M_H = 6, L_H \le 5, g_H \ge 7$. Mit $d_H + k_H \le L_H \le 5$: $d_H = 5 \implies k_H = 0 \implies g_H \le 5$; $d_H \le 3 \implies g_H \le 6$; $d_H = 4, k_H = 0 \implies g_H \le 4$. Übrig bleibt einzig $(L_H, d_H, k_H) = (5, 4, 1)$. Dort gilt $d_H + k_H = L_H$, sodass $D_{V, H}(v) = H \cap D_H^\perp$ Dimension $b_H = 6 - 4 = 2$ hat. Nach `Q6-V` (Teil 1) folgt $12 = 6 b_H \le M_H + L_H = 6 + 5 = 11$, Widerspruch.
   - *Fall 4b: $P_T \subseteq R_z$ mit $T(\alpha_0) = 0$.* Dann faktorisiert $T$ über $\bar T : V^* \to Y^*$ vom selben Rang $r \in \{2, 3\}$ ($r = 4$ ist wegen $\dim V^* = 3$ unmöglich). Zudem liefert $(p + \alpha_0) \otimes T(p + \alpha_0) - p \otimes Tp = \alpha_0 \otimes Tp \in P_T \subseteq R_z$ die Inklusion $S \otimes \operatorname{im}(T) \subseteq R_z \cap (S \otimes Y^*)$ (über $\bar F$, also auch als Dimensionsschranke über $F$):
     $$\dim_F(R_z \cap (S \otimes Y^*)) \ge r \implies l_V \le l - r.$$
     Da $R_V$ konstant ist und $P_{\bar T} \subseteq R_V$ gilt, liefert der Nullstellensatz ein konstantes $\bar T : V^* \to Y^*$ vom Rang $r$ mit $P_{\bar T} \subseteq R_V$, wobei $\dim P_{\bar T} = 3r - \binom{r}{2}$ ($5$ für $r = 2$, $6$ für $r = 3$, auch in Charakteristik 2 über Summen). Einschränkung auf $H = (\operatorname{im} \bar T)^\perp$ ($M_H = m - r$) gibt:
     - $r = 2$: $L_H = l_V - 3 \le l - 5$. Bei $m = 6, l = 8$ folgt $(M_H, L_H) = (4, \le 3)$, $g_H \ge 5$ (unmöglich: $d_H = 3 \implies k_H = 0 \implies g_H \le 3$; $d_H = 2 \implies k_H \le 1 \implies g_H \le 3$; $d_H \le 1 \implies g_H \le 2$). Bei $m = 7, l = 9$ folgt $(M_H, L_H) = (5, \le 4)$, bereits in Fall 4a ausgeschlossen.
     - $r = 3$: $L_H = l_V - 3 \le l - 6$ (hier ist die Verschärfung $l_V \le l - 3$ entscheidend!). Bei $m = 6, l = 8$ folgt $(M_H, L_H) = (3, \le 2)$, $g_H \ge 4$ (unmöglich: $d_H = 2 \implies k_H = 0 \implies g_H \le 2$; $d_H \le 1 \implies g_H \le 2$). Bei $m = 7, l = 9$ folgt $(M_H, L_H) = (4, \le 3)$, bereits oben ausgeschlossen.

5. *Beweis von `GL-V`:* Bei $\gamma = 0, \dim S = 1$ ergänzt eine Originalzeile $\alpha_0 \otimes (B + zJ)$ den Raum $R^c$, also $e = 1$. Ist $\rho^+ = \rho + 1 = \rho + e$, liefert GL (`opus-rest-4m-m9.md` §3) für jede konstante Zweierscheibe $\Pi_0 \subset V$ die Schranke $\dim(R^c \cap (\Pi_0^\perp \otimes Y^*)) \ge l - \rho$. Setze $c_S := \dim(R^c \cap (S \otimes Y^*))$. Dann gilt $\dim(R_z \cap (S \otimes Y^*)) = c_S + 1$, also $l_V = l - c_S - 1$. Die Einschränkung $R^c \cap (\Pi_0^\perp \otimes Y^*) \to (R_V)_{\Pi_0}$ hat Kern $R^c \cap (S \otimes Y^*)$ der Dimension $c_S$, also für generisches $\Pi_0 \subset V$:
   $$l_V - a = \dim (R_V)_{\Pi_0} \ge (l - \rho) - c_S = (l_V + 1) - \rho \implies a \le \rho - 1. \qquad \square$$

---

### 2.4 Lemma L4 (`T-Slice-Lemma` und Dichotomie für $P_T$ bei CS-Z)

**Aussage (hergeleitet, charakteristikfrei einschließlich Charakteristik 2).** Es gelte CS-Z ($\Delta = 1$) mit konstanter Zweierscheibe $Z \subset X$, $U = Z^\perp$ ($\dim U = 2$), $Q = R_z|_{Z \otimes Y} = R^c|_{Z \otimes Y}$ konstant, $G_z = R_z \cap (U \otimes Y^*)$ ($\dim G_z = l - q$), und $J_0 = Y_0^\perp$ ($\dim J_0 = 2q - m$).
1. *(Linienblock)* Gilt $X^* \otimes K_1 \subseteq R_z$ ($\dim K_1 = 1$), so folgt $K_1 \subseteq J_0$. Insbesondere ist $r = 1$ bei $2q = m$ ($J_0 = 0$) unmöglich.
2. *(`T-Slice`)* Gilt $P_T = \operatorname{span}\{p \otimes Tp : p \in X^*\} \subseteq R_z$ (über $\bar F$) mit $\operatorname{rk}(T) = r \ge 2$, so folgt
   $$T(Z^\perp) \subseteq J_0.$$
   Mit $r_0 := \dim T(Z^\perp) \le \min(2, r, 2q - m)$ und $k_0 := \dim(\ker T \cap Z^\perp) = 2 - r_0$ gelten:
   $$r \le 2 + r_0 \le 2 + (2q - m), \qquad \dim(P_T \cap G_z) \ge k_0 r + \binom{r_0 + 1}{2}.$$
3. *(Bewegtes $\operatorname{im}(T)$)* Ist $\operatorname{im}(T)$ nicht über $k$ definiert, so gibt es zwei konstante lineare Abbildungen $T_1, T_2 : X^* \to Y^*$ vom Rang $r$ mit $P_{T_1}, P_{T_2} \subseteq R^+$ und $I_1 := \operatorname{im}(T_1) \ne I_2 := \operatorname{im}(T_2)$. Mit $k' := \dim(I_1 + I_2) - r \in \{1, \dots, \min(r, m - r)\}$ gilt
   $$\dim(P_{T_1} + P_{T_2}) \ge \Big(4r - \binom{r}{2}\Big) + \Big(4k' - \binom{k'}{2}\Big),$$
   und die Einschränkung von $R^+$ auf $H = (I_1 + I_2)^\perp$ ($M = m - r - k'$) hat $\dim P \le m + l + e - \dim(P_{T_1} + P_{T_2})$.
4. *(Konstantes $\operatorname{im}(T)$)* Ist $I := \operatorname{im}(T)$ konstant ($\dim I = r$), so liegt genau einer von zwei Fällen vor:
   - *(4a) Erhöhter Kern:* $\dim(R^+ \cap (X^* \otimes I)) = \dim P_T + \Delta_B$ mit $\Delta_B \ge 1$ (dies schließt ein innerhalb $I$ bewegtes $P_T$ ein). Einschränkung von $R^+$ auf $H = I^\perp$ ($M = m - r$) liefert $\ell_H \le l + e - 3r + \binom{r}{2} - \Delta_B$ und $\dim P_{v, x} \le (K + e) + 2r - \dim P_T - \Delta_B$ (für $K = 3$ also $k_H \le e + \mathbf 1_{r=4} - \Delta_B$).
   - *(4b) Exaktes konstantes $P_T$:* $R^+ \cap (X^* \otimes I) = R_z \cap (X^* \otimes I) = P_T$ ist konstant ($P_T \subseteq R^c$). Dann bleibt $e$ bei Projektion modulo $I$ unverändert, und $\dim(G_z|_{X \otimes H}) = (l - q) - \dim(P_T \cap G_z) =: G_0$. Für $G_0 = 0$ wäre $R_z$ konstant, Widerspruch. Bei $\gamma = 1, \dim S = 2$ liefert Paket A §5.1 angewandt auf den projizierten Raum $R_z|_{X \otimes H}$ die Schranke
     $$e \le G_0 - 2 \le (l - q) - \Big(k_0 r + \binom{r_0 + 1}{2}\Big) - 2.$$

**Beweis (hergeleitet).**
1. Einschränkung von $X^* \otimes K_1 \subseteq R_z$ auf $Z \otimes Y$ gibt $Z^* \otimes K_1 \subseteq Q$, also $K_1 \subseteq J_0$ nach SJ Schritt (d) (`opus-rest-4m-runde2.md` §3).
2. Für beliebige $p_0 \in Z^\perp$ und $q' \in X^*$ liegt der polarisierte Tensor
   $$p_0 \otimes Tq' + q' \otimes Tp_0 = (p_0 + q') \otimes T(p_0 + q') - p_0 \otimes Tp_0 - q' \otimes Tq'$$
   in $P_T \subseteq R_z$ (gültig in jeder Charakteristik einschließlich Charakteristik 2). Einschränkung auf $Z \otimes Y$ tötet $p_0 \otimes Tq'$ und ergibt $(q'|_Z) \otimes Tp_0 \in Q$ für alle $q' \in X^*$. Da $q' \mapsto q'|_Z$ auf $Z^*$ surjektiv ist, folgt $Z^* \otimes T(Z^\perp) \subseteq Q$, nach SJ Schritt (d) also $T(Z^\perp) \subseteq J_0$.
   Da $\dim(X^*/Z^\perp) = 2$, folgt $r \le 2 + \dim T(Z^\perp) = 2 + r_0 \le 2 + (2q - m)$. Wähle eine Basis $u_1, \dots, u_{k_0}$ von $\ker T \cap Z^\perp$ und ergänze durch $w_1, \dots, w_{r_0}$ zu einer Basis von $Z^\perp$. Für jedes $u_i \in \ker T$ und jedes $q' \in X^*$ ergibt die Polarisation $u_i \otimes Tq' \in P_T \cap (Z^\perp \otimes Y^*) \subseteq G_z$, also $(\ker T \cap Z^\perp) \otimes \operatorname{im}(T) \subseteq P_T \cap G_z$ (Dimension $k_0 r$). Die weiteren Tensoren $w_i \otimes Tw_i$ ($1 \le i \le r_0$) und $w_i \otimes Tw_j + w_j \otimes Tw_i$ ($1 \le i < j \le r_0$) liegen ebenfalls in $P_T \cap G_z$ und sind modulo $(\ker T \cap Z^\perp) \otimes \operatorname{im}(T)$ linear unabhängig, da $Tw_1, \dots, Tw_{r_0}$ linear unabhängig sind (gültig auch in Charakteristik 2). Das ergibt $\dim(P_T \cap G_z) \ge k_0 r + \binom{r_0 + 1}{2}$.
3. Die Menge $\mathcal M := \{T' \in \operatorname{Hom}(X^*, Y^*) : P_{T'} \subseteq R^+,\ \operatorname{rk}(T') = r\}$ ist über $k$ lokal-abgeschlossen (Polynomgleichungen für die Inklusion der Basis- und Summentensoren sowie ein nichtverschwindender $r$-Minor, gültig auch in Charakteristik 2) und enthält den $\bar F$-Punkt $T$, also nach dem Nullstellensatz einen $k$-Punkt $T_1 \in \mathcal M(k)$. Da $I_1 = \operatorname{im}(T_1)$ über $k$ definiert ist, $\operatorname{im}(T)$ aber nicht, gilt $\operatorname{im}(T) \ne I_1$, sodass die über $k$ konstruierbare Menge $\{T' \in \mathcal M : \operatorname{im}(T') \ne I_1\}$ nichtleer ist und nach dem Nullstellensatz einen zweiten $k$-Punkt $T_2$ besitzt. Unter $\pi : X^* \otimes Y^* \to X^* \otimes (Y^*/I_1)$ geht $P_{T_1}$ auf $0$ und $P_{T_2}$ auf $P_{\bar T_2}$ mit $\bar T_2 = \pi \circ T_2$ vom Rang $k' = \dim(I_1 + I_2) - r$, also $\dim P_{\bar T_2} = 4k' - \binom{k'}{2}$ und $\dim(P_{T_1} + P_{T_2}) \ge \dim P_{T_1} + \dim P_{\bar T_2}$.
4. Sei $B := R^+ \cap (X^* \otimes I) \supseteq P_T$ ($\dim B = \dim P_T + \Delta_B$). Für die Einschränkung $P = R^+|_{X \otimes H}$ gilt $\dim P = \dim R^+ - \dim B$, also $\ell_H = l + e - (\dim P_T - r) - \Delta_B = l + e - 3r + \binom{r}{2} - \Delta_B$. Für das Paar $(v, x)$ hat $B$ auf $\langle v, x \rangle \otimes Y$ das Bild $B|_{\langle v, x \rangle \otimes Y} \subseteq \langle v, x \rangle^* \otimes I$ (Dimension $2r$) und den Kern $B_{v, x}$, wobei $\dim B_{v, x} + \dim B|_{\langle v, x \rangle \otimes Y} = \dim B$. Der Liftingdefekt eines Elements von $P_{v, x}$ zu $(R^+)_{v, x}$ beträgt höchstens $2r - \dim B|_{\langle v, x \rangle \otimes Y}$, sodass
   $$\dim P_{v, x} \le \dim (R^+)_{v, x} - \dim B_{v, x} + \big(2r - \dim B|_{\langle v, x \rangle \otimes Y}\big) = \dim (R^+)_{v, x} + 2r - \dim B \le (K + e) + 2r - \dim P_T - \Delta_B.$$
   Für $K = 3$ gibt $3 + 2r - (4r - \binom{r}{2}) = \mathbf 1_{r = 4}$ die behauptete Schranke. Im Fall (4b) ($\Delta_B = 0$) gilt $R^+ \cap (X^* \otimes I) = P_T = R_z \cap (X^* \otimes I)$, also ist $P_T$ als Schnitt zweier $k$-Räume konstant ($P_T \subseteq R^c$). Da der gesamte Projektionskern $P_T$ konstant in $R_z$ liegt, bleibt $e = \dim(R^+|_{X \otimes H}) - \dim(R_z|_{X \otimes H})$ unverändert. Bei $\gamma = 1, \dim S = 2$ gelten sämtliche Schritte von Paket A §5.1 nach Projektion modulo $I$ unverändert: $R_z|_{X \otimes H}$ wird von $R^c|_{X \otimes H}$ und $R_I|_{X \otimes H}$ erzeugt, die projizierten Ausnahmezeilen liegen in $G_z|_{X \otimes H}$ (Dimension $G_0$), die beiden Paarungsidentitäten (F) bleiben unter rechter Projektion erhalten, und Gleichheit $w = b$ erzwingt Konstanz von $R_z|_{X \otimes H}$ (auch für $w = b = 1$ mit statischem linkem und bewegtem rechtem Pencil, da dann $J_c = 0$ und die zweite Formel (F) verschwindet) und damit Konstanz von $R_z$. Es folgt $w \ge b + 1$ und $e \le 2b - w \le w - 2 \le G_0 - 2$. $\square$

---

## 3. Paket B (5 von 10 Zuständen vollständig ausgeschlossen)

Ausgangspunkt ist die Tabelle der 10 offenen Zustände aus `codex-astra-4m-m6-m7-paket-b.md` §6 (mit $\Delta = 1, \varepsilon = 0$).

### 3.1 `m = 6, (4,5,10,1,1)` und `m = 7, (5,8,13,1,1)`, jeweils $\Delta = 1, \gamma = 0$ — **ausgeschlossen**

- **`m = 6, (4,5,10,1,1)`, $\gamma = 0$, offener Zweig $(q = 4, t = 1, \dim S = 2)$ (hergeleitet):** Da $\gamma = 0$, gilt $e \le 2$. Auf $H = Y$ ($M = 6$) hat $P = R^+$ also $\ell = l + e \le 5 + 2 = 7$. Dies widerspricht unmittelbar Lemma L1. **Der Zustand fällt ganz.**
- **`m = 7, (5,8,13,1,1)`, $\gamma = 0$, offener Zweig $(q = 5, t = 2, \dim S = 2)$ (hergeleitet, relativ zu Paket B §5):** Nach Paket B §5 (Zeilen 89–97) sind bei $\gamma = 0$ ($e \le 2$) die Faserfälle $r \in \{2, 3, 4\}$ sowie eine bewegte Gerade $K_1$ bereits ausgeschlossen; es verbleibt allein eine konstante Gerade $K_1$ mit $X^* \otimes K_1 \subseteq R_z$. Einschränkung auf $H = K_1^\perp$ gibt $M = 6$ und $\ell = 8 + e - 3 \le 7$, im Widerspruch zu Lemma L1. **Der Zustand fällt ganz.**

### 3.2 `m = 6, (4,6,11,1,0)` und `(4,6,11,1,1)`, jeweils $\Delta = 1, \gamma = 0$ — **ausgeschlossen**

**Hergeleitet (beide $s \in \{0, 1\}$, offener Zweig $q = 4, t = 2, \dim S = 2$).**
1. Da $\gamma = 0$, gilt $e \le 2$. Bei $e = 1$ wäre auf $H = Y$ ($M = 6$) $\ell = 6 + 1 = 7$, ausgeschlossen nach Lemma L1. Also gilt **$e = 2$**, $\dim R^+ = 6 + 6 + 2 = 14$, $\ell = 8$, $g = 10$.
2. Nach HH (`A8-2 §5.1`) gilt $\rho^+ \ge \lceil 18/4 \rceil = 5$. Da $q = \rho = 4$, liefert die Folgerung aus GL (`opus-rest-4m-m9.md` §3) $\rho^+ \le \rho + e - 1 = 5$. Folglich gilt **$\rho^+ = 5$**, und $\dim (R^+)_{v, x} = \ell - \rho^+ = 3$.
3. Für den rechten Wurzelspan $d$ von $R^+$ gilt $d \le \rho^+ = 5$ nach HROOT.
   - $d \le 3$: $g \le 3d \le 9 < 10$.
   - $d = 4$: Aus $10 \le 3d - k = 12 - k$ folgt $k \le 2$. Für $k \le 1$ ist $g \le 4 + u(8) = 6 < 10$; für $k = 2$ liefert Paket A §3 (3) $g \le \max(8, 8, 9, 8) = 9 < 10$.
   Also gilt **$d = 5 = \rho^+$**.
4. Setze $T := \langle d_i \rangle^\perp \subset Y$ ($\dim T = 6 - 5 = 1$). Nach HROOT liegt jeder generische Hüllen-Paarkern $N_x^+ = \{y \in Y : p^+(x, y) \in p^+(v, Y)\}$ ($\dim N_x^+ = 6 - \rho^+ = 1$) in $T$, also $N_x^+ = T$ für alle generischen $x$, nach Linearität $p^+(X, T) \subseteq p^+(v, Y)$. Somit ist $D^+(v) = T$ ein konstanter eindimensionaler voller Rückkehrkern von $p^+$. Wegen $\mathcal L^+ \subseteq \ker M_z$ folgt $D^+(v) \subseteq D(v)$.
   - **Bei $s = 0$ (`(4,6,11,1,0)`):** $1 = \dim D^+(v) \le \dim D(v) = s = 0$, Widerspruch. **Der Zustand fällt ganz.**
5. **Bei $s = 1$ (`(4,6,11,1,1)`):** Nach Lemma L2 (Teil 1, mit $H = Y$) ist $E^+ : X \to Y$ injektiv, $Y_* := E^+(X)$ hat Dimension $4$, und $R^+|_{X \otimes Y_*} = \operatorname{Sym}^2 X^*$ (unter $E^+ : X \xrightarrow{\sim} Y_*$).
   - Da $q = \rho = 4$, gibt VZ (`A9-2 §3`) $G_z \subseteq U \otimes J_0$ mit $\dim U = 2$, $\dim J_0 = 2q - m = 2$ und $\dim G_z = l - q = 2$. Nach CT (`opus-rest-4m-m9.md` §2.3) gilt $R^+ \subseteq R^c + (U \otimes J_0)$ mit $\dim(R^c + U \otimes J_0) - \dim R_z = 4 - 2 = 2 = e$, also $R^+ = R^c + (U \otimes J_0)$ und insbesondere **$U \otimes J_0 \subseteq R^+$**.
   - Für jedes $\beta \in J_0$ und zwei linear unabhängige $\alpha_1, \alpha_2 \in U$ schränkt sich $\alpha_i \otimes \beta \in R^+$ auf eine symmetrische Bilinearform $\alpha_i \otimes L_\beta$ auf $X \times X$ ein (mit $L_\beta(x) = \beta(E^+(x))$). Da $\alpha_i \otimes L_\beta$ genau dann symmetrisch ist, wenn $L_\beta \in k \alpha_i$ (auch in Charakteristik 2), erzwingt die Unabhängigkeit von $\alpha_1, \alpha_2$ sofort $L_\beta = 0$, also $\beta \in Y_*^\perp$. Folglich gilt $J_0 \subseteq Y_*^\perp$; wegen $\dim J_0 = 2 = 6 - 4 = \dim Y_*^\perp$ folgt **$J_0 = Y_*^\perp$** und damit **$Y_* = Y_0$**.
   - Berechne $\dim(R^+|_{Z \otimes Y_0})$ auf zwei Wegen:
     1. Über $Y_0 = Y_*$ und $R^+|_{X \otimes Y_*} = \operatorname{Sym}^2 X^*$: Der Kern der Einschränkung $\operatorname{Sym}^2 X^* \to (Z \otimes X)^*$ ist $\{B \in \operatorname{Sym}^2 X^* : B(Z, X) = 0\} = \operatorname{Sym}^2(Z^\perp)$ (auch in Charakteristik 2 wegen Symmetrie), Dimension $\binom{2 + 1}{2} = 3$. Also $\dim(R^+|_{Z \otimes Y_0}) = 10 - 3 = \mathbf{7}$.
     2. Über CS-Z: Da $R^+ = R^c + (U \otimes J_0)$ und $U = Z^\perp$ auf $Z$ verschwindet, gilt $R^+|_{Z \otimes Y} = R^c|_{Z \otimes Y} = R_z|_{Z \otimes Y} = \mathcal L_Z^\perp$. Nach SJ Schritt (d) liegt $\mathcal L_Z$ (Dimension $2m - (m + q) = 12 - 10 = 2$) ganz in $Z \otimes Y_0$ (Dimension $8$). Also $\dim(R^+|_{Z \otimes Y_0}) = 8 - 2 = \mathbf{6}$.
   - $7 = 6$, Widerspruch. **Der Zustand fällt ganz.** $\square$

### 3.3 `m = 6, (5,8,13,1,0)`, $\Delta = 1$: $\gamma = 1$ **ausgeschlossen**, $\gamma = 0$ Teilreduktion

Hier gelten $m = 6, \rho = 5, l = 8, s = 0$, $l - \rho = 3, t = 2$ (Hyperebenenfall), $q \in \{3, 4, 5\}$, $\dim J_0 = 2q - 6 \in \{0, 2, 4\}$, $g_{\text{slice}} = 8 - q \in \{5, 4, 3\}$.

**Hergeleitet (Ausschluss von $\gamma = 1$, alle $q \in \{3, 4, 5\}$ und $\dim S \in \{1, 2\}$).**
- **$\dim S = 1$:** Ausgeschlossen durch Lemma L3 Teil 4 (`V-Fibre`).
- **$\dim S = 2$:** Nach Paket A §5.1 gilt $e \le g_{\text{slice}} - 2 = 6 - q$. Nach der generischen Faserrechnung liegt $X^* \otimes K_1 \subseteq R_z$ ($r = 1$) oder $P_T \subseteq R_z$ ($r \in \{2, 3, 4\}$) vor.
  - *Vorab für $e = 1$ (für alle $q$):* Bei $r = 1$: $M = 5, \ell \le 8 + 1 - 3 = 6, k \le 2, g \ge 9$ (für $\ell \le 5$: $d \le 5, k \le 5 - d \implies g \le 7$; für $\ell = 6$: $d = 5 \implies k \le 1 \implies g \le 6$; $d = 4, k = 2 \implies g \le \max(8, 8, 7, 7) = 8 < 9$ nach (3); $d \le 3 \implies 3d - k \le 9$, bei $k = 0$ ist $g \le 3$). Bei $r = 2$: $M = 4, \ell \le 4, g \ge 8$ (Paket B §3 leer). Bei $r = 3$: $M = 3, \ell \le 3, g \ge 6$ (leer). Bei $r = 4$: $M = 2, \ell \le 3, g \ge 3 > 2$ (widerspricht $M = 2 \implies g \le 2$). Also ist **$e = 1$ unmöglich**. Insbesondere fällt **$q = 5$** (dort $e \le 6 - 5 = 1$) vollständig.
  - *Bewegtes $\operatorname{im}(T)$ bei $q \in \{3, 4\}$ ($e \le 3$ für $q = 3$, $e \le 2$ für $q = 4$):* Nach Lemma L4 Teil 3:
    - $r = 2, e \le 3$ ($\dim R^+ \le 17$): $k' = 1 \implies \dim(P_{T_1} + P_{T_2}) \ge 7 + 4 = 11$, $M = 3, \ell \le 17 - 11 - 3 = 3, g \ge 6$ (leer); $k' = 2 \implies \dim(P_{T_1} + P_{T_2}) \ge 7 + 7 = 14$, $M = 2, \ell \le 1, g \ge 5 > 2$.
    - $r = 3, e \le 2$ ($\dim R^+ \le 16$, nur $q = 4$): $k' = 1 \implies \dim \ge 9 + 4 = 13$, $M = 2, \ell \le 1, g \ge 5 > 2$; $k' = 2 \implies \dim \ge 9 + 7 = 16$, $M = 1, \ell = 0, g = 3 > 1$; $k' = 3 \implies \dim \ge 18 > 16$.
    - $r = 4, e \le 2$ ($\dim R^+ \le 16$, nur $q = 4$): $k' = 1 \implies \dim \ge 10 + 4 = 14$, $M = 1, \ell \le 1, g \ge 2$ (unmöglich: bei $M = 1, \ell \le 1$ ist $P_v$ höchstens eindimensional, alle $p_i$ sind gleich, also $g \le 1$); $k' = 2 \implies \dim \ge 10 + 7 = 17 > 16$.
  - *Zweig $q = 3$ ($J_0 = 0, g_{\text{slice}} = 5, e \le 3$):* Nach Lemma L4 Teil 1–2 ist $r = 1$ unmöglich ($J_0 = 0$) und $r \le 2 + 0 = 2$, also einzig **$r = 2$** mit $r_0 = 0, k_0 = 2$, $\dim(P_T \cap G_z) \ge 4$.
    - Im Fall L4 (4b) (exaktes konstantes $P_T$): $e \le 5 - 4 - 2 = -1$, Widerspruch.
    - Im Fall L4 (4a) (erhöhter Kern $\Delta_B \ge 1$, konstantes $\operatorname{im}(T)$): $M = 4$, $\ell_H \le 8 + 3 - 5 - 1 = 5$, $k_H \le 3 - 1 = 2$, $s = 0$. Bei $\ell_H \le 4$ leer; bei $\ell_H = 5$ ($g_H = 7$): $d_H = 4 \implies k_H \le 1 \implies g_H \le 5$; $d_H = 3, k_H = 2 \implies d_H + k_H = 5 = \ell_H \implies M - d_H = 1 > s = 0$, Widerspruch!
  - *Zweig $q = 4$ ($\dim J_0 = 2, g_{\text{slice}} = 4, e = 2$):*
    - $r = 1$: Ist $K_1$ konstant, liefert Paket A §5.1 $e \le 8 - 4 - 4 = 0$, Widerspruch. Ist $K_1$ bewegt, liefert Doppelprojektion modulo $\tilde K$ ($\dim \tilde K = 2$) $M = 4, \ell \le 8 + 2 - 6 = 4, k \le 1$, leer.
    - $r = 2$: $M = 4, \ell_H \le 8 + 2 - 5 = 5, s = 0$, bereits oben für $(M = 4, \ell_H \le 5, s = 0)$ ausgeschlossen.
    - $r = 3$: $M = 3, \ell_H \le 8 + 2 - 6 = 4, k_H \le 2, g_H \ge 5$: bei $\ell_H = 4$ ($g_H = 5$): $d_H = 3 \implies k_H \le 1 \implies g_H \le 4$; $d_H = 2 \implies 3 d_H - k_H \ge 5 \implies k_H \le 1 \implies g_H \le 3$; bei $\ell_H \le 3$ leer.
    - $r = 4$: Nach L4 Teil 2 gilt $r_0 = 2, k_0 = 0$, $\dim(P_T \cap G_z) \ge \binom{3}{2} = 3$. Im Fall L4 (4b): $e \le 4 - 3 - 2 = -1$, Widerspruch. Im Fall L4 (4a) ($\Delta_B \ge 1$): $M = 2, \ell_H \le 8 + 2 - 6 - 1 = 3, g_H \ge 6 - 3 = 3 > 2$, Widerspruch zu $M = 2 \implies g \le 2$.

**Somit fällt `m = 6, (5,8,13,1,0), Δ = 1, γ = 1` vollständig.** $\square$

**Hergeleitet (Teilreduktion für $\gamma = 0$) / offen.** Bei $\gamma = 0$ gilt $e \le 2$; da $e = 1$ bereits oben ausgeschlossen wurde, gilt $e = 2$, also $\dim S = 2$. Wie oben sind $r \in \{2, 3\}$ (für alle $q$), bewegtes $K_1$, bewegtes $\operatorname{im}(T)$ und bei $r = 4$ der Fall L4 (4a) ausgeschlossen. Bei $q = 3$ ($J_0 = 0$) sind zudem $r = 1$ und $r = 4$ nach Lemma L4 Teil 1–2 unmöglich, also fällt **$q = 3$ ganz**. Es verbleiben bei $\gamma = 0$ nur $q \in \{4, 5\}, \dim S = 2, e = 2$ mit konstantem $K_1 \subseteq J_0$ ($r = 1$, Resttupel $(M, \ell, d, k) \in \{(5, 7, 4, 2), (5, 7, 5, 2)\}$, siehe `versuche/V-R4M-paket-b-faser.md` und `V-R4M-m6-m7-rest.md`) sowie bei $q = 4$ zusätzlich exaktes konstantes $P_T \subseteq R^c$ vom Rang $r = 4$ ($M = 2, \ell_H = 4, g_H = 2$).

### 3.4 `m = 7, (5,9,14,1,0)` und `(5,9,14,1,1)`, $\Delta = 1, \gamma \in \{0, 1\}$ — Teilreduktion (bleiben offen)

**Hergeleitet (Ausschluss aller $\dim S = 1$-Zweige, beide $\gamma$ und beide $s \in \{0, 1\}$).**
- **$\gamma = 1, \dim S = 1$:** Auf $V = S^\perp$ gilt $l_V \le l - 2 = 7$, $a \le \rho = 5$, $3b \le 7 \implies b \le 2$, `Q6-V`: $6b \le 7 + l_V$, `SV`: $14 - l_V < 2 d_V \le 2(2a + b - 7)$, `WS3-V`: $d_V \ge 2(7 - a) + \mathbf 1_{7 - a - b > 0}$, und `AG9-V`: $a = 5 \implies 9 - l_V \le 7 - 3b$.
  - Für $a \le 4$: $2a + b - 7 \le 8 + 2 - 7 = 3$, also $2(2a + b - 7) \le 6 < 7 \le 14 - l_V$, Widerspruch zu SV.
  - Also $a = 5 = \rho$. Dann gibt `AG9-V`: $2 \le 9 - l_V \le 7 - 3b \implies 3b \le 5 \implies b \le 1$.
  - Bei $b = 0$: $2a + b - 7 = 3 \implies 2(2a + b - 7) = 6 < 7 \le 14 - l_V$, Widerspruch zu SV.
  - Bei $b = 1$: $j_V = 7 - 5 - 1 = 1 > 0$, also verlangt `WS3-V` $d_V \ge 2(7 - 5) + 1 = 5$, während SV $d_V \le 2a + b - 7 = 4$ gibt. Widerspruch!
- **$\gamma = 0, \dim S = 1$:** Es gilt $e = 1$. Nach HH ist $\rho^+ \ge \lceil 21/4 \rceil = 6$, nach HR $\rho^+ \le \rho + e = 6$, also $\rho^+ = 6 = \rho + 1$. Nach Lemma L3 Teil 5 (`GL-V`) gilt $a \le 4$ auf $V$. Mit $l_V \le l - 1 = 8$ und $b \le 2$ (FR-V) widerspricht dies SV auf $V$: $6 \le 14 - l_V < 2(2a + b - 7) \le 2(8 + 2 - 7) = 6$.

**Hergeleitet (Struktur der verbleibenden $\dim S = 2$-Zweige).**
- **Bei $q = 5, \dim S = 2$ (beide $\gamma$):** VZ gibt $G_z \subseteq S \otimes J_0$ ($\dim J_0 = 3, g_{\text{slice}} = 4$), CT gibt $e \le 6 - 4 = 2$, GL gibt $\rho^+ \le \rho + e - 1 = 4 + e$, HH gibt $\rho^+ \ge 6$. Also gilt exakt **$e = 2$, $\rho^+ = 6$ und $R^+ = R^c + (S \otimes J_0)$**.
- **Bei $q = 4, \dim S = 2$ (beide $\gamma$):** Hier gilt $\rho - q = 1$, $\dim J_0 = 1$, $\dim N_v = 3$, $g_{\text{slice}} = 5$. Wir zeigen $\dim(B_z|_{N_v}) \le 1$ für generisches $v \in Z$ (charakteristikfrei für beide $\gamma$): Sei $W := \{r|_{X \otimes N_v} : r \in G_z\} \subseteq S \otimes N_v^*$. Nach VAR gilt $\dim\{r(x, -) : r \in W\} \le 1$ für alle $x \in X$. In einer Basis von $S$ schreibt sich jedes $r \in W$ als $(u_r, w_r) \in (N_v^*)^2$ mit $r(x, -) = c_1 u_r + c_2 w_r$. Für je zwei unabhängige $r_1, r_2 \in W$ verschwindet $(c_1 u_1 + c_2 w_1) \wedge (c_1 u_2 + c_2 w_2)$ für alle $(c_1, c_2)$: sind $u_1 = u_2 = 0$, so wären $w_1, w_2$ unabhängig gegen Rang $\le 1$ bei $c_2 = 1$; sonst eliminiere $u_2$ durch Abzug von $\alpha r_1$ zu $r_2' = (0, w_2')$ mit $w_2' \ne 0$, woraus $u_1 \wedge w_2' = w_1 \wedge w_2' = 0$ folgt. Also liegen alle $u_r, w_r$ in einer Geraden $k \lambda_v \subset N_v^*$, d. h. $\dim(B_z|_{N_v}) \le 1$.
  - Bei $\gamma = 1, \dim S = 2$ ist $B_z$ konstant (RP), und zwei generische $N_v, N_w$ spannen $Y_0$ auf, also $\dim B_z \le 1 + 1 + \dim J_0 = 3$.
  - Bei $\gamma = 0, \dim S = 2$ hat $G^c$ Dimension $g_{\text{slice}} - 1 = 4$, also sein konstanter rechter Träger $B^c \subseteq B_z$ Dimension $\ge 2$. Da $\dim J_0 = 1$, existiert ein konstantes $\beta \in B^c \setminus J_0$; für generische $v, w \in Z$ spannen $\beta|_{N_v} \ne 0$ und $\beta|_{N_w} \ne 0$ genau die jeweiligen Geraden $B_z|_{N_v}, B_z|_{N_w}$ auf, sodass $B_z$ in einem festen dreidimensionalen konstanten Raum $\tilde B$ (Urbild von $k(\beta|_{N_v}) \oplus k(\beta|_{N_w})$ unter $Y^* \to Y_0^*$) liegt.
  - In beiden $\gamma$ liefert CT also $e \le \dim(S \otimes \tilde B) - 5 = 6 - 5 = 1$, folglich **$e = 1$, $\rho^+ = 6 = \rho + e$** (HH + HR) und $R^+ = R^c + (S \otimes \tilde B)$ mit GL ($\dim G^c = 4$).

**Offen.** Der Ausschluss von $q \in \{4, 5\}, \dim S = 2, t = 3$ bleibt offen (gescheiterter Projektionsansatz in `versuche/V-R4M-m6-m7-rest.md` §3).

---

## 4. Paket A (2 von 14 Zuständen vollständig ausgeschlossen, Teilreduktionen in 8 weiteren)

Ausgangspunkt ist die Tabelle der 14 offenen Zustände aus `codex-astra-4m-m6-m7-paket-a.md` §7 (und `ausgabe.txt`).

### 4.1 Hyperebenen-Scheibenzustände: `m = 6, (5,8,12,0,1)`, `m = 7, (6,9,14,0,1)` und der Zweig $t = 2$ von `m = 6, (5,8,13,0,1)`

In allen drei Fällen gelten $l - \rho = 3, t = 2$, $s = 1$, $\rho = m - 1$, $l = m + 2$, $\Delta = 1$.

**Hergeleitet (Ausschluss von $\gamma = 1$ bei `(5,8,12,0,1)`, `(6,9,14,0,1)` und dem gesamten $t = 2$-Zweig von `(5,8,13,0,1)`).**
- **$\dim S = 1$:** Ausgeschlossen durch Lemma L3 Teil 4 (`V-Fibre`) für beide $m \in \{6, 7\}$. (Insbesondere entfallen damit sämtliche in Paket A offenen `V?`-Zweige bei $q = \rho$!)
- **$\dim S = 2$:** Nach Paket A §5.1 gilt $e \le l - q - 2$.
  - *Fall $m = 6$ ($q \in \{3, 4, 5\}$, $e \le 6 - q$):*
    - $e = 1$ ist bereits nach Paket A `count.py` für alle $r \in \{1, 2, 3, 4\}$ ausgeschlossen (wie in §3.3, da $s$ dort nicht genutzt wurde); insbesondere fällt **$q = 5$** ganz.
    - Bewegtes $\operatorname{im}(T)$ für $q \in \{3, 4\}$ ist mit genau denselben Zahlen wie in §3.3 (da L1, $M \le 3$ und $M = 1, \ell \le 1$ unabhängig von $s$ sind) vollständig ausgeschlossen.
    - **$q = 3$ ($J_0 = 0, g_{\text{slice}} = 5, e \le 3$):** Nach L4 Teil 1–2 ist nur $r = 2$ möglich ($r_0 = 0, k_0 = 2, \dim(P_T \cap G_z) \ge 4$). L4 (4b) gibt $e \le 5 - 4 - 2 = -1$, Widerspruch. L4 (4a) ($\Delta_B \ge 1$) gibt $M = 4, \ell_H \le 8 + 3 - 5 - 1 = 5, s = 1$, **ausgeschlossen durch Lemma L2 (`Q10-M4`)**!
    - **$q = 4$ ($\dim J_0 = 2, g_{\text{slice}} = 4, e = 2$):**
      - $r = 1$: Konstantes $K_1$ gibt $e \le 8 - 4 - 4 = 0$ nach Paket A §5.1; bewegtes $K_1$ gibt $M = 4, \ell \le 4$, leer.
      - $r = 2$: $M = 4, \ell_H \le 8 + 2 - 5 = 5, s = 1$, **ausgeschlossen durch Lemma L2 (`Q10-M4`)**!
      - $r = 3$: $M = 3, \ell_H \le 8 + 2 - 6 = 4, k_H \le 2$, bereits in §3.3 leer (unabhängig von $s$).
      - $r = 4$: L4 Teil 2 gibt $r_0 = 2, k_0 = 0, \dim(P_T \cap G_z) \ge 3$. L4 (4b) gibt $e \le 4 - 3 - 2 = -1$; L4 (4a) gibt $M = 2, \ell_H \le 3, g_H \ge 3 > 2$, Widerspruch.
  - *Fall $m = 7$ ($q \in \{4, 5, 6\}$, $\dim J_0 = 2q - 7 \in \{1, 3, 5\}$, $g_{\text{slice}} = 9 - q \in \{5, 4, 3\}$, $e \le 7 - q$):*
    - $e = 1$ ist bereits nach Paket A `count.py` für alle $r \in \{1, 2, 3, 4\}$ ausgeschlossen (konkret: $r = 1 \implies M = 6, \ell \le 7$, ausgeschlossen nach L1; $r = 2 \implies M = 5, \ell \le 5$, leer; $r = 3 \implies M = 4, \ell \le 4$, leer; $r = 4 \implies M = 3, \ell \le 4, k \le 2$, leer). Insbesondere fällt **$q = 6$** ganz.
    - Bewegtes $\operatorname{im}(T)$ (nach Lemma L4 Teil 3):
      - $r = 2, e \le 3$ ($\dim R^+ \le 19$): $k' = 1 \implies \dim \ge 7 + 4 = 11$, $M = 4, \ell \le 19 - 11 - 4 = 4$ (leer); $k' = 2 \implies \dim \ge 14$, $M = 3, \ell \le 2$ (leer).
      - $r = 3, e \le 3$ ($\dim R^+ \le 19$): $k' = 1 \implies \dim \ge 9 + 4 = 13$, $M = 3, \ell \le 3$ (leer); $k' = 2 \implies \dim \ge 16$, $M = 2, \ell \le 1, g \ge 5 > 2$; $k' = 3 \implies \dim \ge 18$, $M = 1, \ell = 0, g = 3 > 1$.
      - $r = 4, e \le 2$ ($\dim R^+ \le 18$, nur $q = 5$): $k' = 1 \implies \dim \ge 14$, $M = 2, \ell \le 2, g \ge 4 > 2$; $k' = 2 \implies \dim \ge 17$, $M = 1, \ell = 0, g = 3 > 1$; $k' = 3 \implies \dim \ge 19 > 18$.
    - **$q = 4$ ($\dim J_0 = 1, g_{\text{slice}} = 5, e \le 3$):**
      - $r = 1$: Da $\dim J_0 = 1$ und $K_1 \subseteq J_0$ (L4 Teil 1), ist **$K_1 = J_0$ konstant**! Paket A §5.1 liefert $e \le 9 - 4 - 4 = 1$, bereits ausgeschlossen!
      - $r = 4$: Unmöglich nach L4 Teil 2 ($r \le 2 + 1 = 3$).
      - $r = 2$: L4 Teil 2 gibt für $r_0 \in \{0, 1\}$ stets $\dim(P_T \cap G_z) \ge \min(4, 3) = 3$. Im Fall L4 (4b): $e \le 5 - 3 - 2 = 0$, Widerspruch. Im Fall L4 (4a) ($\Delta_B \ge 1$): $M = 5, \ell_H \le 9 + 3 - 5 - 1 = 6, k_H \le 3 - 1 = 2$, $g_H \ge 9$, ausgeschlossen wie in §3.3 für $(M = 5, \ell_H \le 6, k_H \le 2)$.
      - $r = 3$: Nach L4 Teil 2 ist $r_0 = 1, k_0 = 1$, also $\dim(P_T \cap G_z) \ge 1 \cdot 3 + 1 = 4$. Im Fall L4 (4b): $e \le 5 - 4 - 2 = -1$, Widerspruch. Im Fall L4 (4a) ($\Delta_B \ge 1$): $M = 4, \ell_H \le 9 + 3 - 6 - 1 = 5, s = 1$, **ausgeschlossen durch Lemma L2 (`Q10-M4`)**!
    - **$q = 5$ ($\dim J_0 = 3, g_{\text{slice}} = 4, e = 2$):**
      - $r = 1$: Konstantes $K_1$ gibt $e \le 9 - 5 - 4 = 0$ (Paket A §5.1); bewegtes $K_1$ gibt $M = 5, \ell \le 9 + 2 - 6 = 5, k \le 1$, leer.
      - $r = 2$: $M = 5, \ell_H \le 9 + 2 - 5 = 6, k_H \le 2$, leer (wie oben).
      - $r = 3$: $M = 4, \ell_H \le 9 + 2 - 6 = 5, s = 1$, **ausgeschlossen durch Lemma L2 (`Q10-M4`)**!
      - $r = 4$: L4 Teil 2 gibt $r_0 = 2, k_0 = 0, \dim(P_T \cap G_z) \ge 3$. Im Fall L4 (4b): $e \le 4 - 3 - 2 = -1$, Widerspruch. Im Fall L4 (4a) ($\Delta_B \ge 1$): $M = 3, \ell_H \le 9 + 2 - 6 - 1 = 4, k_H \le 2$, leer (wie in §3.3).

**Somit fallen `m = 6, (5,8,12,0,1), Δ = 1, γ = 1` und `m = 7, (6,9,14,0,1), Δ = 1, γ = 1` vollständig, ebenso der gesamte $t = 2$-Zweig von `m = 6, (5,8,13,0,1), Δ = 1, γ = 1`.** $\square$

**Hergeleitet (Teilreduktion für $\gamma = 0$) / offen.** Bei $\gamma = 0$ ist $e = 1$ (und damit $\dim S = 1$) ausgeschlossen, also $e = 2, \dim S = 2$. Ebenso entfallen mit den obigen Rechnungen (über L2/`Q10-M4` und L4) bewegtes $K_1$, bewegtes $\operatorname{im}(T)$, alle Fälle $r \in \{2, 3\}$ sowie bei $r = 4$ der Fall L4 (4a) und die Werte $q$ mit $2q - m < 2$ bzw. $g_{\text{slice}} = 3$ (denn für $r = 4$ gilt $\dim(P_T \cap G_z) \ge 3$, bei $g_{\text{slice}} = 3$ wäre $G_z \subseteq P_T \subseteq R^c$ konstant). Insbesondere fällt bei `m = 6, (5,8,12,0,1), γ = 0` der Zweig **$q = 3$ ganz** (ebenso im $t = 2$-Zweig von `(5,8,13,0,1), γ = 0`). Es verbleiben bei $\gamma = 0$ im $t = 2$-Zweig nur konstantes $K_1 \subseteq J_0$ ($r = 1$, für $q \in \{4, 5\}$ bei $m = 6$ bzw. $q \in \{4, 5, 6\}$ bei $m = 7$) sowie exaktes konstantes $P_T \subseteq R^c$ vom Rang $r = 4$ (nur bei $q = 4$ für $m = 6$ bzw. $q = 5$ für $m = 7$). Bei `(5,8,13,0,1)` bleibt zudem der Zweig $t = 3$ in beiden $\gamma$ offen.

### 4.2 `m = 6, (5,7,12,0,1)` ($\Delta = 1, \gamma \in \{0, 1\}$) und `m = 6, (5,6,11,0,1)` ($\Delta = 1, \gamma = 0$) — Teilreduktionen

- **`m = 6, (5,7,12,0,1), γ = 1` (hergeleitet / offen):** Der gesamte Zweig **$\dim S = 1$** (insbesondere **$q = 5, t = 2$**, der in Paket A allein als `V?` verblieb) fällt über Lemma L3: Auf $V = S^\perp$ gilt $l_V \le l - 2 = 5$, $g_V = 12 - l_V \ge 7$, $a \le 5$, $b \le 2$ (FR-V) und `Q6-V`: $6b \le 6 + l_V \le 11 \implies b \le 1$. Mit $d_V + k_V \le l_V \le 5$:
  - $l_V \le 4$: $g_V \ge 8$, $d_V \le 4$: $d_V = 4 \implies k_V = 0 \implies g_V \le 4$; $d_V \le 3 \implies 2 d_V \le 6 < 8$.
  - $l_V = 5$: $g_V = 7$: $d_V = 5 \implies k_V = 0 \implies g_V \le 5$; $d_V \le 3 \implies 2 d_V \le 6 < 7$; $d_V = 4, k_V = 0 \implies g_V \le 4$; einzig $(l_V, d_V, k_V) = (5, 4, 1)$ überlebt. Dort gilt $d_V + k_V = l_V$, also $b \ge 6 - 4 = 2$, im Widerspruch zu $b \le 1$ aus `Q6-V`!
  Somit verbleiben bei `(5,7,12,0,1), γ = 1` nur **$q \in \{3, 4\}, \dim S = 2, t = 2$** (wobei bei $q = 4$ nach Paket A §5.1 $e = 1$ gilt). Bei `(5,7,12,0,1), γ = 0` bleiben $q \in \{3, 4, 5\}, t = 2$ offen.
- **`m = 6, (5,6,11,0,1), γ = 0` (hergeleitet / offen):** Bei $e = 1$ (insbesondere bei $\dim S = 1$) liefert Lemma L1 ($M = 6, \ell = 7$) sofort einen Widerspruch. Es verbleiben $q \in \{3, 4, 5\}, \dim S = 2, e = 2, t = 1$ (Resttupel $(8, 5, 2), (8, 5, 3), (8, 6, 2)$ auf $R^+$).

### 4.3 `m = 6, (6,8,13,0,0)` ($\Delta = 1, \gamma = 0, t = 1$) — Teilreduktion

**Hergeleitet / offen.** Hier gilt $l - \rho = 2 = 2t$ (SPEC-t-Gleichheit).
- Nach Paket A §4.2 und PR ($2 \dim K \le 2$) gibt es eine eindeutige, über $F$ definierte Gerade $K_1 \subseteq Y^*$ mit $X^* \otimes K_1 \subseteq R_z$, und nach Lemma L4 Teil 1 gilt $K_1 \subseteq J_0$.
- Ist $K_1$ bewegt, liefert Doppelabzug modulo seiner konstanten Hülle $\tilde K$ ($\dim \tilde K = 2$) nach Paket A §5.1 $M = 4, \ell \le 4, k = 0$ gegen $g \ge 8$, Widerspruch. Also ist $K_1 = k \beta_1$ **konstant** ($X^* \otimes \beta_1 \subseteq R^c$).
- Bei $e = 1$ (insbesondere $\dim S = 1$) ergibt Einschränkung auf $H = \ker \beta_1$ ($M = 5$) die Zahlen $\ell_H = 6, k_H \le 1, g_H = 9$, gegen $g_H \le 5 + u(6) = 6$, Widerspruch. Also gilt $e = 2, \dim S = 2$.
- Bei **$q = 6$** gilt $g_{\text{slice}} = l - q = 2$, und $S \otimes \beta_1 \subseteq G^c \subseteq G_z$ hat bereits Dimension $2$, sodass $G_z = S \otimes \beta_1$ und damit $R_z$ konstant wäre. Also fällt **$q = 6$ ganz**.
- Auf $H = \ker \beta_1$ ($\dim H = 5$) gilt $\dim(R_z|_{X \otimes H}) = 10$ ($l_H = 5$), nach PR Gleichheit $\rho_H = 5 = \dim H$, und aus $h = 13 = 3 + \operatorname{rk}(\operatorname{Kos}|_{H^3})$ folgt $\dim \ker(\operatorname{Kos}|_{H^3}) = 5 = \dim H$, also $[A_2, A_3] = 0$ auf $H$ über $F$. Offen bleiben $q \in \{4, 5\}, \dim S = 2, e = 2$ (Resttupel $(5, 7, 4, 2)$ und $(5, 7, 5, 2)$ auf $P^+$; siehe `versuche/V-R4M-m6-m7-rest.md` §2).

### 4.4 Konstante Zustände ($\Delta = 0$): Teilreduktion für `m = 6, (5,8,13,0,1)` und `(5,8,14,0,1)`

**Hergeleitet (Ausschluss von $\beta \ge 1$ bei `m = 6, (5,8,13,0,1)` und `(5,8,14,0,1)`, $\Delta = 0$).**
In beiden Profilen ist $R$ konstant ($\dim R = 14$, $l = 8, \rho = 5, s = 1, \delta = 0, g = 10$). Nach Q10 gilt $Y_* = E(X \otimes D) \cong X$ ($\dim Y_* = 4$), $R|_{X \otimes Y_*} = \operatorname{Sym}^2 X^*$ ($\dim = 10$), und $R_0 := R \cap (X^* \otimes Y_*^\perp) \subseteq X^* \otimes Y_*^\perp$ ($\dim Y_*^\perp = 2$) hat Dimension $14 - 10 = 4$. Setze $\beta := \dim (R_0)_{v, x} = \dim(R_0 \cap (\langle v, x \rangle^\perp \otimes Y_*^\perp))$ für generische $v, x \in X$.
- **$\beta \ge 2$:** Für generisches $v, x$ hat die Auswertung $R_0 \to (\langle v, x \rangle \otimes Y_*^\perp)^*$ Rang höchstens $4 - 2 = 2$. Wäre $\dim R_0(v, -) = 2$, so erzwänge $\dim\{(r(v), r(x)) : r \in R_0\} \le 2$ für generisches $x$ die Implikation $r(v) = 0 \implies r(x) = 0$, also $r(v) = 0 \implies r = 0$ und $\dim R_0 = 2 \ne 4$. Daher gilt $\dim R_0(v, -) \le 1$ für alle $v \in X$, also $R_0 = X^* \otimes k \gamma$ für ein $0 \ne \gamma \in Y_*^\perp$. Einschränkung von $R$ auf $H = \ker \gamma$ gibt $M = 5, \ell = 8 - 3 = 5, g = 10$, unmöglich (Paket B §3: `(5, 5, None) -> []`).
- **$\beta = 1$:** Dann hat für generische $v, x \in X$ die Summe der beiden Ebenen $V_v, V_x \subseteq R_0^* \cong k^4$ (Bilder von $v \otimes Y_*^\perp$ und $x \otimes Y_*^\perp$) Dimension $3$, sodass je zwei generische projektive Geraden $\mathbb P(V_v), \mathbb P(V_x) \subset \mathbb P^3$ sich schneiden. Da die $V_v$ ganz $R_0^*$ aufspannen (sonst wäre $\dim R_0 < 4$), liegen die Geraden nicht in einer festen Ebene, gehen also durch einen gemeinsamen Punkt $k q_0 \subset R_0^*$. Dual hat der dreidimensionale Unterraum $R_0' := q_0^\perp \subset R_0 \subseteq X^* \otimes Y_*^\perp$ an jedem $v \in X$ Auswertungsrang $\le 1$. Da $\dim(\alpha_0 \otimes Y_*^\perp) = 2 < 3$, liegt $R_0'$ in $X^* \otimes k \gamma$ für ein $0 \ne \gamma \in Y_*^\perp$, also $H' \otimes \gamma \subseteq R_0 \subseteq R$ für einen festen Dreiraum $H' \subset X^*$.
  Einschränkung von $R$ auf $H = \ker \gamma$ ($M = 5$) verliert mindestens $3$ Dimensionen ($\dim P \le 11$, also $\ell_H \le 6, g_H \ge 9$). Für generische $v, x \in X$ (sodass $\langle v, x \rangle \not\ni (H')^\perp$) bildet $H' \otimes \gamma$ surjektiv auf $(\langle v, x \rangle \otimes k \gamma)^*$ ab (kein Liftingdefekt) und entfernt $\dim((H' \cap \langle v, x \rangle^\perp) \otimes \gamma) = 1$ Dimension aus $R_{v, x}$ (Dimension $3$), also $\dim P_{v, x} \le 3 - 1 = 2$. Wie in §3.3 ist $(M = 5, \ell_H \le 6, k_H \le 2)$ nach Paket A §3 (3) unmöglich ($d = 4, k = 2 \implies g_H \le 8 < 9$).

Folglich gilt **$\beta = 0$**, also $(R_0)_{v, x} = 0$ und $\dim (R_0)_v = 2$.

**Offen.** Alle vier konstanten Zustände aus Paket A (`(5,8,13,0,1)` mit $t = 3$, `(5,8,14,0,1)` mit $t \in \{3, 4\}$, `(6,8,14,0,0)` mit $t = 2$ bei $m = 6$, und `(6,9,15,0,1)` mit $t = 3$ bei $m = 7$) bleiben offen. Die expliziten Konstant-$R$-Modelle und die gescheiterten Wurzel-/Gradansätze sind in `versuche/V-R4M-m6-m7-rest.md` §§1–2 dokumentiert.

---

## 5. Prüfpflichten und Verweis auf gescheiterte Ansätze

**Offen (Schwerpunkte für eine unabhängige Gegenlesung).**
1. **Präzisierung von Paket A §3.1** (§1): der Fall $T = L$ bei $k \in \{3, 4\}$ Nachbarn und die Grenzkonik bei $k \le 2, m \ge 6$.
2. **Lemma L2 (`Q10-Hülle` / `Q10-M4`)** (§2.2): polare Identität in $X \otimes Y$ ohne Projektion von $W$ und der Charakteristik-2-Schluss über $w \otimes E(w) \in \ker M_z$ gegen SN.
3. **Lemma L3** (§2.3): insbesondere `Q6-V` in Charakteristik 2 (Typ-0/I/II-Zerlegung und WEDGE auf $\Lambda^2 V \otimes D_V(v)$), `V-Fibre` im Fall $T(\alpha_0) = 0 \implies l_V \le l - r$ sowie `GL-V`.
4. **Lemma L4 (`T-Slice`)** (§2.4): die charakteristikfreie Polarisation $p_0 \otimes Tq' + q' \otimes Tp_0 \in P_T$, die Nullstellensatz-Wahl von $T_2$ bei bewegtem $\operatorname{im}(T)$, die Kernschranke $\dim P_{v, x} \le (K + e) + 2r - \dim B$ im Fall (4a) sowie die Übertragung von Paket A §5.1 auf den Quotienten modulo $I$ im Fall (4b).
5. **Ausschluss von `m = 6, (4,6,11,1,s)`** (§3.2): der Schritt $U \otimes J_0 \subseteq R^+ \implies J_0 = Y_*^\perp \implies Y_* = Y_0 \implies 7 = 6$.
6. **Abhängigkeit von den noch nicht gegengelesenen Astra-Berichten** (§1): alle 7 vollständigen Ausschlüsse nutzen Paket A §3 (3); die Ausschlüsse in §§3.3 und 4.1 nutzen zusätzlich Paket A §5.1, und `(5,8,13,1,1)` nutzt Paket B §5.

**Übernommen / hergeleitet (Arbeitsumgebung, Regel 7).** Die gescheiterten Ansätze zu den verbleibenden Gruppen sind in `versuche/V-R4M-m6-m7-rest.md` abgelegt. Keine Dateien außer diesem Bericht und `versuche/V-R4M-m6-m7-rest.md` wurden geändert. Keine Mails, keine Posts, keine Einreichung.

---

## 6. Tabelle der danach noch offenen Zustände

**Offen.** Von den 24 offenen Zuständen der Pakete A und B sind 7 vollständig ausgeschlossen; es verbleiben **17 offene Zustände** (5 aus Paket B, 12 aus Paket A). Die Spalten $q, t, \dim S$ nennen nur die nach §§3–4 noch nicht ausgeschlossenen Zweige.

| Quelle | $m$ | $(\rho, l, h, \delta, s)$ | $\Delta$ | $\gamma$ | offene $q$ | offene $t$ | offene $\dim S$ | verbleibende Restlage / Zusatzbedingungen |
|---|---:|---|---:|---:|---|---|---|---|
| Paket B | 6 | `(5,8,13,1,0)` | 1 | 0 | 4, 5 | 2 | 2 | $e = 2$; nur $r = 1$ (konst. $K_1 \subseteq J_0$, $(M, \ell) = (5, 7)$) oder bei $q = 4$ auch $r = 4$ (exaktes konst. $P_T \subseteq R^c$) |
| Paket B | 7 | `(5,9,14,1,0)` | 1 | 0 | 4, 5 | 3 | 2 | bei $q = 4$: $e = 1, \rho^+ = 6 = \rho + e, S \otimes \tilde B \subseteq R^+$; bei $q = 5$: $e = 2, \rho^+ = 6, S \otimes J_0 \subseteq R^+$ |
| Paket B | 7 | `(5,9,14,1,1)` | 1 | 0 | 4, 5 | 3 | 2 | wie oben |
| Paket B | 7 | `(5,9,14,1,0)` | 1 | 1 | 4, 5 | 3 | 2 | wie oben (alle $\dim S = 1$ ausgeschlossen) |
| Paket B | 7 | `(5,9,14,1,1)` | 1 | 1 | 4, 5 | 3 | 2 | wie oben (alle $\dim S = 1$ ausgeschlossen) |
| Paket A | 6 | `(5,8,13,0,1)` | 0 | 0 | – | 3 | – | $R$ konstant, Q10, $\beta = \dim (R_0)_{v,x} = 0$, $d = 5, k \in \{2, 3\}$ |
| Paket A | 6 | `(5,8,14,0,1)` | 0 | 0 | – | 3, 4 | – | $R$ konstant, Q10, $\beta = \dim (R_0)_{v,x} = 0$, $d = 5, k \in \{2, 3\}$; Konstant-$R$-Modell für $t = 4$ existiert |
| Paket A | 6 | `(6,8,14,0,0)` | 0 | 0 | – | 2 | – | $R$ konstant, $d \in \{5, 6\}, k = 2$; Konstant-$R$-Modell existiert |
| Paket A | 6 | `(5,6,11,0,1)` | 1 | 0 | 3, 4, 5 | 1 | 2 | $e = 2$, $(M, \ell) = (6, 8)$ |
| Paket A | 6 | `(5,7,12,0,1)` | 1 | 0 | 3, 4, 5 | 2 | 1, 2 | $e \in \{1, 2\}$ |
| Paket A | 6 | `(5,7,12,0,1)` | 1 | 1 | 3, 4 | 2 | 2 | $\dim S = 1$ und $q = 5$ ausgeschlossen; bei $q = 4$ gilt $e = 1$ |
| Paket A | 6 | `(5,8,12,0,1)` | 1 | 0 | 4, 5 | 2 | 2 | $q = 3$ und $\dim S = 1$ ausgeschlossen; $e = 2$; nur $r = 1$ (konst. $K_1$) oder bei $q = 4$ auch $r = 4$ (exaktes konst. $P_T$) |
| Paket A | 6 | `(5,8,13,0,1)` | 1 | 0 | 3, 4, 5 | 2, 3 | 1, 2 | bei $t = 2$ nur $q \in \{4, 5\}, \dim S = 2, e = 2$ wie oben; $t = 3$ voll offen |
| Paket A | 6 | `(5,8,13,0,1)` | 1 | 1 | 3, 4, 5 | 3 | 1, 2 | gesamter Zweig $t = 2$ ausgeschlossen; nur $t = 3$ offen |
| Paket A | 6 | `(6,8,13,0,0)` | 1 | 0 | 4, 5 | 1 | 2 | $q = 6$ und $\dim S = 1$ ausgeschlossen; $e = 2$, konst. $K_1 \subseteq J_0$, $[A_2, A_3] = 0$ auf $\ker \beta_1$ |
| Paket A | 7 | `(6,9,15,0,1)` | 0 | 0 | – | 3 | – | $R$ konstant, Q10, $d \in \{5, 6\}, k \in \{2, 3\}$ |
| Paket A | 7 | `(6,9,14,0,1)` | 1 | 0 | 4, 5, 6 | 2 | 2 | $\dim S = 1$ ausgeschlossen; $e = 2$; nur $r = 1$ (konst. $K_1$) oder bei $q = 5$ auch $r = 4$ (exaktes konst. $P_T$) |
