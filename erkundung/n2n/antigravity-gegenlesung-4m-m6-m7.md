Außerhalb der Stufen, ungeprüft, kein Status.

# Gebündelte Gegenlesung ⟨4,2,6⟩ und ⟨4,2,7⟩: Teil Opus und Astra (Antigravity)

Auftrag: `erkundung/n2n/auftrag-antigravity-gegenlesung-4m-m6-m7.md`.

## 0. Gesamturteil und Lesestand

**Lesestand (Git).** Erster Commit auf der ersten Elternlinie von `main`, der die Auftragsdatei enthält, ist `3f5c7adacf79024c5aff5e1687144a9c0ea2d9dd` (`3f5c7ad`, Merge pull request #1355; Anlage der Auftragsdatei im Seitenzweig `8e85cedcf3ca87efced5afc96ef23eb19051987f`). Alle vier Gegenstandsberichte und ihre Programme wurden an diesem Stand gelesen und geprüft. Dateien mit dem Präfix `begleitchat-`, andere Gegenlesungen dieser vier Berichte sowie `antigravity-rest-4m-m6-m7.md` wurden nicht gelesen. Aus dem Projektgedächtnis war nichts eingeblendet.

**Gesamturteil: trägt mit Reparatur.**

Alle **125 behaupteten Zustandsausschlüsse** der vier gegengelesenen Berichte (**71 bei m = 6**, Länge 38, und **54 bei m = 7**, Länge 44; zusammen mit den als Eingang übernommenen 41 + 40 Pass-1-Zuständen insgesamt 112 + 94 Zustände) schließen nach drei eng begrenzten lokalen Reparaturen und einem fehlenden Querverweis zwischen Paket B und Paket A; kein einziger behaupteter Ausschluss bleibt mit einer offenen Lücke zurück. Alle neuen Lemmata tragen auch in Charakteristik 2.

Überblick der Befunde je Bericht:

| Bericht | Behauptete Ausschlüsse (m = 6 / m = 7) | Urteil | Kernbefund |
|---|---:|---|---|
| `opus-vorsortierung-4m-m6-m7.md` (Pass 2, §2) | 17 / 2 | **trägt mit Reparatur** | `AZ` trägt wörtlich; `VAR1+HH` trägt nach Ausschreiben der m = 6-Übertragung und expliziter SV-Prüfung für konstantes $R_z$. Die unbegründete Schranke $e \le 1$ bei $\gamma = 1, \dim S = 2$ ist in §2.2 und `vorsortierung.py` eingebaut: sie beeinflusst keinen gefallenen Zustand, streicht aber bei je 10 offenen $\gamma = 1$-Zuständen zu Unrecht den Zweig $q = \rho, \dim S = 2$. |
| `opus-4m-m6-m7-sat2.md` (SAT2) | 14 / 20 | **trägt** | Alle 34 SAT2-Zustände tragen, auch in Charakteristik 2; beide angepassten Stellen (§4.1 Kettenende bei `(3,3,7,1,1)` mit zwei unabhängigen Wegen und §4.2 $n = 4, s = 0$ bei `(4,7,11,1,0)`) sind lückenlos. |
| `codex-astra-4m-m6-m7-paket-a.md` | 16 / 8 | **trägt mit Reparatur** | §§2, 4, 5.1 tragen wörtlich und in Charakteristik 2; keine Verwendung von $e \le 1$. Kleine Reparatur in §3.1 (Fall $L$ mit 4 Nachbarn auf $L$ und Ausschluss einer Nachbargeraden als vierter Punkt auf $R \ne L$). |
| `codex-astra-4m-m6-m7-paket-b.md` | 24 / 24 | **trägt mit Reparatur** | §§3, 5 und die Rücknahme von $e \le 1$ in `branches.py` tragen wörtlich und in Charakteristik 2. Lokale Reparatur in §4 Z. 85 (bewegtes $K$ bei $m = 6$, Fall $D \ne 0$: $\dim D(Z^* \otimes J_0)$ kann 2 statt 1 sein, repariert über $\sigma(Z^* \otimes J_0) \oplus G$ mit $\dim P \le 8$). Fehlender Querverweis auf Paket A §4.1 für konstantes $R_z$ bei $m = 6$, `(5,7,12,1,0)`. |

**Querschnittsbefund zur Schranke $e \le 1$ bei $\gamma = 1, \dim S = 2$.**

- In `opus-vorsortierung-4m-m6-m7.md` (§2.2, Z. 60) steht `γ = 1 und dim S = 2: e ≤ 1` als wörtlich geltend (`W`) und ist in `vorsortierung.py` (`e_bound`, Z. 125–126) kodiert. Ein direkter Gegenlauf von `vorsortierung.py` ohne diese Zeile zeigt:
  - **Kein einziger** der 41 + 17 = 58 gefallenen Zustände bei $m = 6$ und 40 + 2 = 42 gefallenen Zustände bei $m = 7$ (weder Pass 1 noch Pass 2) hängt von $e \le 1$ ab. Bei `VAR1+HH` liefert CT allein $e \le 2(2q - m) - g = 4 - 3 = 1$ bei $q = 4 = \rho$.
  - **Betroffen sind jedoch 10 offene $\gamma = 1$-Zustände bei $m = 6$ und 10 bei $m = 7$**, nämlich bei $m = 6$ die Zustände `(1,1,0)` von `(4,4,9,1,s)`, `(4,5,10,1,s)`, `(4,6,10,1,s)`, `(4,6,11,1,s)`, `(4,6,11,2,s)` ($s = 0,1$) und bei $m = 7$ von `(5,7,12,1,s)`, `(5,8,13,1,s)`, `(5,9,13,1,s)`, `(5,9,14,1,s)`, `(5,9,14,2,s)` ($s = 0,1$): dort streicht `vorsortierung.py` fälschlich den Unterzweig $q = \rho, \dim S = 2$ (je 12 Tripel $(q, t, \dim S)$ bei $m = 6$ und $m = 7$). Alle 20 betroffenen Zustände liegen in Paket B.
- `opus-4m-m6-m7-sat2.md` behandelt nur $\Delta = 2$ und verwendet $e \le 1$ nirgends.
- `codex-astra-4m-m6-m7-paket-a.md` weist $e \le 1$ ausdrücklich zurück (§5, Z. 120), ersetzt sie durch $e \le l - q - 2$ (§5.1), und keiner der Paket-A-Zustände war in `vorsortierung.py` von $e \le 1$ betroffen.
- `codex-astra-4m-m6-m7-paket-b.md` weist $e \le 1$ ebenfalls ausdrücklich zurück (§1, Z. 20), überschreibt `e_bound` in `branches.py` (Z. 10–11), holt sämtliche 12 + 12 zu Unrecht gestrichenen Tripel zurück (`+` in `ausgabe.txt`) und schließt alle betroffenen Zweige ohne $e \le 1$.

---

## 1. Bericht 1: `opus-vorsortierung-4m-m6-m7.md`

Prüfgegenstand: Pass 2 (§3.2: `AZ` und `VAR1`), die dafür angepassten Werkzeuge (§2), die Verwendung von $e \le 1$ sowie Programm und Zahlentabellen. Pass 1 gilt auftragsgemäß als Eingang.

### Prüfpunkt 1.1: `AZ` (§3.2, 5 Zustände bei m = 6, 2 bei m = 7) — **trägt**

- **Voraussetzungen und Anwendung von Astra §4.1.** Bei $\Delta = 0$ ist $H^\vee$ stabil und nach `(KON)` (4210 Schlupf eins §2.2) der Produktdualraum $R = R_z \subset X^* \otimes Y^*$ konstant von Dimension $m + l$. Mit $P = R$ und $H = Y$ gilt nach SN $\dim R_v = l$ und für generisches Paar $(v, x)$ vom Paarrang $\rho$ exakt $\dim R_{v,x} = (m + l) - (m + \rho) = l - \rho$.
- **Wurzeln und Gleichung $g = 3m - l$.** Da $R$ konstant ist, liegen alle drei Koeffizienten jeder Originalzeile $(A_t + z C_t) \otimes (B_t + z J_t)$ in $R$. Nach `W(CB) = I` spannen die Klassen $[C_t \otimes B_t] \in (X^* \otimes Y^*)/R = \mathcal L^*$ den gesamten Raum $\mathcal L^*$ der Dimension $4m - (m + l) = 3m - l$ auf. Jeder aktive Index ($C_t \otimes B_t \notin R$) hat sowohl links als auch rechts projektiv bewegte Pencils (andernfalls kürzt man den skalaren Faktor und erhält $C_t \otimes B_t \in R$ durch Koeffizientenvergleich). Daher sind $L_t = \langle A_t, C_t \rangle \subset X^*$ feste Ebenen unabhängig von $v, x$; für generisches $v$ liefert $z_t = -A_t(v)/C_t(v)$ die Produkte $p_t \otimes d_t \in R_v$ mit $0 \ne p_t \in L_t \cap v^\perp$ und $C_t \otimes d_t \equiv C_t \otimes B_t \pmod R$ (wegen $C_t \otimes J_t \in R$). Damit ist $g = 3m - l$ exakt.
- **Rechter Spann und Charakteristik 2.** Nach SV (4210 Schlupf eins §2.1) ist $d = \dim \langle d_t : t \text{ aktiv} \rangle \le \rho - \delta$. Das Zähllemma aus Astra §4.1 (`codex-astra-rest-4m.md` §4.1) gilt über jedem algebraisch abgeschlossenen Konstantenkörper einschließlich Charakteristik 2 und liefert bei $l - \rho = 0$ die Ungleichung $3m - l \le d \le \rho - \delta$ und bei $l - \rho = 1$ die Ungleichung $3m - l \le 2d \le 2(\rho - \delta)$.
- **Nachrechnung der sieben Ausschlüsse.**
  - $m = 6$, $l - \rho = 0$: `(5,5,10,0,1)` und `(5,5,11,0,1)` geben $13 \le d \le 5$; `(6,6,12,0,0)` gibt $12 \le d \le 6$.
  - $m = 6$, $l - \rho = 1$: `(5,6,11,0,1)` und `(5,6,12,0,1)` geben $12 \le 2d \le 10$.
  - $m = 7$, $l - \rho = 0$: `(6,6,12,0,1)` gibt $15 \le d \le 6$.
  - $m = 7$, $l - \rho = 1$: `(6,7,13,0,1)` gibt $14 \le 2d \le 12$.

### Prüfpunkt 1.2: `VAR1` + `HH` (§2.2, §3.2, 12 Zustände bei m = 6) — **trägt mit Reparatur**

Betroffen sind die zwölf $\Delta = 1$-Zustände (`(1,0,0)` und `(1,1,0)`) der sechs Profile `(4,7,11,1,s)`, `(4,7,12,1,s)` und `(4,7,12,2,s)` ($s \in \{0,1\}$) bei $m = 6$.

- **Erste Lücke (Darstellung und Code-Abgrenzung).** Der Bericht übernimmt Rang-eins-VAR aus A8-2 §6.1 in §2.2 als „angepasst“ (`q = 3, ρ = 4`), ohne die Übertragung auf $m = 6$ im Text auszuschreiben; zudem streicht `vorsortierung.py` (Z. 157–159) bei `g >= 4` den Zweig unmittelbar, ohne innerhalb von `delta1_branch` nochmals zu prüfen, dass konstantes $R_z$ für das Profil ausgeschlossen ist.
- **Reparatur (vollständig, auch in Charakteristik 2).**
  1. *Konstantes $R_z$ ist ausgeschlossen:* Für alle sechs Profile gilt $\rho = 4, l = 7, \delta \in \{1, 2\}$, also $3m - l = 11 > 3(\rho - \delta) \in \{9, 6\}$, was SV bereits verbietet (ebenso war $\Delta = 0$ schon im Vorfilter `restlisten.py` durch SV gefallen).
  2. *Zweig $q = 4 = \rho$:* Es gilt $g = l - q = 3$, $\dim J_0 = 2q - m = 2$, also $G_z \subseteq S_Z \otimes J_0$ (Dimension 4) nach VZ. CT liefert $e \le 4 - 3 = 1$ (unabhängig von $\gamma$ und $\dim S$, insbesondere ohne die unbegründete Schranke $e \le 1$). Mit $e \ge 1$ folgt $e = 1$. GL (`opus-rest-4m-m9.md` §3, $m$-frei und charakteristikfrei) ergibt bei $q = \rho$ die Ungleichung $\rho^+ \le \rho + e - 1 = 4$. Dagegen erzwingt HH Teile 1–2 (`A8-2 §5.1`, `opus-rest-4m-m9.md` §2.2: $(m - d) + 3(m - \rho^+) \le m \Rightarrow 4\rho^+ \ge 3m$) ohne Q20 bereits $\rho^+ \ge \lceil 18/4 \rceil = 5$. Widerspruch.
  3. *Zweig $q = 3 < \rho$:* Hier ist $2q = 6 = m$, $\dim N_v = 3$, $Y_0 = Y = Z \otimes D_3$, $J_0 = 0$, $g = 7 - 3 = 4$ und $\rho - q = 1$. Der Beweis aus A8-2 §6.1 überträgt sich wörtlich (charakteristikfrei, über unendlichem $F$): Projektion von $G_z$ auf $H_v \subset S_Z \otimes N_v^*$ erfüllt punktweise $\dim \{r(x,-) : r \in H_v\} \le 1$ (VAR). Da $Y = N_v \oplus N_w$ für zwei unabhängige $v, w \in Z$, liefert $\dim H_v \le 1$ generisch $g \le 2$, gegen $g = 4$. Also $\dim H_v = 2$ generisch, folglich $\dim(B_z|_{N_v}) \le 1$ überall (über Rangminoren), somit $2 = \lceil g/2 \rceil \le b_* \le 1 + 1 = 2$, also $b_* = 2$, $G_z = S_Z \otimes B_z$ und per EXT $B_z = Z^* \otimes T_z$ mit $\dim T_z = 1$. Konstanz von $T_z$ folgt in allen drei Unterfällen: bei $\gamma = 0$ wegen $\dim G^c = g - 1 = 3 > 0$ aus $G^c \subseteq S_Z \otimes (B_z \cap B_w)$ an zwei unabhängigen Parametern; bei $\gamma = 1, \dim S = 2$ durch RP; bei $\gamma = 1, \dim S \le 1$ aus $G_z = G^c + H$ mit $H \subseteq S \otimes B_z$, $\dim H \le 1 \cdot 2 = 2 < 4 = g$, also $G^c \ne 0$ und demselben Schnittschluss. Mit konstantem $T_z$ ist $B_z$ konstant, $G_z = S_Z \otimes B_z$ konstant und damit $R_z = R^c + G_z$ konstant — im Widerspruch zu Schritt 1.

### Prüfpunkt 1.3: Schranke $e \le 1$ bei $\gamma = 1, \dim S = 2$ (§2.2, `vorsortierung.py`) — **Lücke (nur in Vorfilterung offener Zweige)**

- **Erste Lücke:** `opus-vorsortierung-4m-m6-m7.md` §2.2 Z. 60 und `vorsortierung.py` Z. 125–126 wenden `γ = 1 und dim S = 2 => e ≤ 1` pauschal als wörtliche Regel (`W`) an. Eine solche allgemeine Schranke folgt aus der zitierten Quelle `opus-rest-4m-runde3.md` §3 nicht (dort entsteht $e \le 1$ aus einem speziellen Behälter der Dimension 6 bei $g = 5$).
- **Auswirkung (durch Gegenlauf geprüft):** Keiner der 58 ($m = 6$) bzw. 42 ($m = 7$) gefallenen Zustände aus Pass 1 und Pass 2 ist betroffen. Betroffen sind ausschließlich die ausgegebenen Restzweige `surv(q,t,dimS)` von je 10 offenen $\gamma = 1$-Zuständen bei $m = 6$ und $m = 7$ (alle in Paket B; dort fehlt in `ausgabe.txt` fälschlich der Zweig $q = \rho, \dim S = 2$). Für die Vorsortierung als Liste geschlossener Zustände bleibt Pass 2 damit gültig; als Eingangsfilter für nachgelagerte Berichte muss Z. 125–126 von `vorsortierung.py` entfernt werden (wie es Paket B in `branches.py` tatsächlich tut).

### Prüfpunkt 1.4: Programm und Zahlentabellen (§0, §3) — **trägt**

- `python3 -I vorsortierung.py` und `python3 -I vorsortierung.py 8 9` laufen in unter einer Sekunde fehlerfrei durch und reproduzieren `ausgabe.txt` sowie `kalibrierung-m8-m9.txt` bytegleich.
- Sämtliche Zähler in §0 (`m = 6`: 66 Profile, 183 Zustände, Pass 1: 41 / 12, Pass 2: +17 / +7, offen: 125 / 47, Klassen 27 / 2 / 96; `m = 7`: 56 Profile, 127 Zustände, Pass 1: 40 / 16, Pass 2: +2 / +2, offen: 85 / 38, Klassen 27 / 8 / 50) stimmen mit der Ausgabe überein.

---

## 2. Bericht 2: `opus-4m-m6-m7-sat2.md`

Prüfgegenstand: alle 34 Zustände der Gruppe SAT2 (14 bei $m = 6$, 20 bei $m = 7$), insbesondere die beiden angepassten Stellen in §4.

### Prüfpunkt 2.1: Allgemeine m-Formeln (§2) und die 28 wörtlichen Zustände (§3) — **trägt**

- **Sättigung und Parameterabhängigkeit.** Bei allen 34 Zuständen gilt $\Delta = \upsilon = 2$, also $\eta_1 = \eta_2 = 0$ und beide Sättigungen `(SAT)` gelten unabhängig von $\gamma$. Die Formeln in §2 (`H'`, `R3`, `DM_m`, `PW_m`, `UP_m`, `KQ`, `W2`, `K7`, `P5`, `SL`, Bildebene) hängen nur algebraisch von $m$ ab:
  - Kette/SL-Gerade: Mit $r = 6m + 2$, $\lambda = m + 2 - l$, $h = l + 4$ und scharfem R3 ($d_{\text{pair}} = l - 2\rho + 3$) gilt $d_M = 2m + l - \rho - d_{\text{pair}} = 2m + \rho - 3$, $d_M + z_M \ge 3m - 4 + 3c$ (`PW_m`, Kreuzpaarung auch in Charakteristik 2 perfekt), $z_M \le m - \rho + 2c$ (`UP_m`), also $c \le 1$, mit $c \ge 1$ Gleichheit $c = 1$, $\dim E_0 = m + 1$, $n = \dim E_1 = m - \rho + 2$, $\dim(E_1 \cap B) = n - 1 = s + \dim U_C$.
  - Bildebene ($\delta = 2, j \ge 3, l = 3\rho - 4, h = 3\rho$): $d_M = 2m + \rho - 2$, aus `PW_m` und `UP_m` folgt $c \le 2$, mit $c \ge 2$ Gleichheit $c = 2$, $\dim E_0 = m + 2$, $\dim E_1 = m - \rho + 4 \in \{7, 8\} \ge 3$, $\dim(E_1 \cap B) = m - \rho + 2$; `INV` und Blocklemma greifen wörtlich (einschließlich $s = 0$, wie in A8-4 Nr. 3 / A9-4 §3.2).
  - `P5` bei $s = 2$ und $s = 3$: Nach `P_s` (`chatgpt-n4-beweisfassung.md` §3.4) gilt für jedes $s \ge 2$ die Schranke $\dim(A \odot b(D)) \ge s + 5$, also $p_* = \dim \sum G_i(D) = \dim(A \odot b(D)) - s \ge 5$ auch bei $s = 3$ (`(3,5,9,1,3)` bei $m = 7$). In jeder Zeile mit `P5` ist $s \in \{2, 3\}$ und $\dim U_C \in \{2, 3\} < 5$.
  - `SL`-Fallunterscheidung $c' \in \{1, 2\}$: Die Ungleichung $l - \rho \le 2(\rho - c')$ schließt $c' \ge 3$ in allen fünf SL-Profilen aus (`1 ≤ 2(3-c')`, `2 ≤ 2(3-c')`, `3 ≤ 2(4-c')`, `4 ≤ 2(4-c')`), und im Ebenenfall $c' = 2$ gilt jeweils $\lceil (l - \rho)/2 \rceil = \rho - 2$, also $\ker H' = 0$.
- **Charakteristik 2 und Schranke $e \le 1$.** Kein Schritt teilt durch 2; `K7` benutzt den linearen Kneser-Satz über dem unendlichen Körper $F = k(z)$ (übernommener Eingang Rest6 §2.8). Da $\Delta = 2$, wird $e \le 1$ nirgends verwendet.

### Prüfpunkt 2.2: Kettenende bei $m = 6$, `(3,3,7,1,1)` (§4.1, 3 Zustände) — **trägt**

- Kettenanfang: $c = 1$, $\dim E_0 = 7$, $n = \dim E_1 = 5$, $\dim(E_1 \cap B) = 4$, $\kappa = 2$, `KQ` gibt $\dim E_2 \ge 3$, `W2` ($d = 3 \ge 2$) gibt $\dim E_2 = 3$, $\dim(E_2 \cap B) = 2$, $A E_2 = E_1$.
- **Weg 1 (K7 + Koordinate auf $E_0$):** Für jedes $0 \ne b \in E_2 \cap B$ folgt aus $E_2 = (E_1 : A)$ und $E_1 = (E_0 : A)$ unmittelbar $A b \subseteq E_1$ und $A^2 b = A(A b) \subseteq A E_1 \subseteq E_0$. Die Voraussetzungen von `K7` ($0 \ne b \in B$, $A^2 b \subseteq E_0$, $\dim E_0 / B = 1$, $\dim A = 4$, `SN` auf $A \times B$) sind exakt erfüllt; `K7` erzwingt $\dim A^2 b \ge 7 = \dim E_0$, also $A^2 b = E_0$. An einer Koordinate $k$, an der $E_0 \supseteq B \ne 0$ nicht verschwindet, besitzt die Auswertung auf dem zweidimensionalen Raum $E_2 \cap B$ einen nichttrivialen Kernvektor $0 \ne b$ mit $b_k = 0$. Koordinatenweise Multiplikation ergibt $(A^2 b)_k = 0$, im Widerspruch zu $A^2 b = E_0$. Lückenlos und charakteristikfrei.
- **Weg 2 (Kurzkettenbarriere A8-3 §6.2):** Nach `W` gilt $\dim A(E_1 \cap B) \ge 4 + 4 - 1 = 7 = \dim E_0$, also $A E_1 = E_0$. Auf dem zweidimensionalen Raum $V_2 = E_1 / E_2$ haben die induzierten Sterne nach Definition von $E_2$ gemeinsamen Kern 0 und Bildsumme $E_0 / E_1$ der Dimension 2. Nach der charakteristikfreien Rang-eins-Alternative existiert ein injektiver Stern auf $V_2$, sodass `KQ` $\dim E_3 \ge 3 - 2 = 1$, also $E_3 \ne 0$ erzwingt. Damit sind sämtliche Voraussetzungen von A8-3 §6.2 ($\dim E_1 = 5, \dim E_2 = 3, \dim(E_2 \cap B) = 2, A E_2 = E_1, E_3 \ne 0$) erfüllt. Beide Wege sind vollständig stichhaltig.

### Prüfpunkt 2.3: $n = 4$ und $s = 0$ bei $m = 6$, `(4,7,11,1,0)` (§4.2, 3 Zustände) — **trägt**

- Hier gilt $s = 0$, also $D = 0$ und $U = Y / D = Y \cong B$. Alle Schritte bis zum Kettenende sind unabhängig von $s \ge 1$:
  - `KL` arbeitet auf $U$ mit gemeinsamem Sternkern 0 (für $s = 0$ erfüllt) und $j = 2, \delta = 1$, liefert $\dim C = 1, \dim U_C = 3, \dim U' = 3, \dim L' = 6$.
  - `H'` gibt $\operatorname{rk} H' = 8, \kappa = 1$; `R3` ist scharf mit $d_{\text{pair}} = 2$; `DM_6` gibt $d_M = 11 + 1 + 1 = 13$; `PW_6` und `UP_6` erzwingen $c = 1, \dim E_0 = 7, n = \dim E_1 = 4, \dim(E_1 \cap B) = 3$ (Urbild von $U_C$ in $B$).
  - `KQ` mit $\kappa = 1$ gibt $\dim E_2 \ge n - 1 = 3$. Da $\operatorname{codim}_{E_0} B = 1$, folgt $\dim(E_2 \cap B) \ge 2$, also nach `W` $\dim A(E_2 \cap B) \ge 4 + 2 - 1 = 5 > 4 = \dim E_1$ (also genau `W2` bei $d = 3 \ge 2$). Widerspruch. Auch in Charakteristik 2 lückenlos.

### Prüfpunkt 2.4: Zahlentabellen und Anhangsskript — **trägt**

- Das Python-Skript im Anhang läuft mit `python3 -I` ohne Fehler durch; sämtliche Assertionen (`dM == 2*m+rho-3`, `dM == 2*m+rho-2`, `W2ok`) greifen. Alle Tabellenwerte in §3.1 und §3.2 und die 14 + 20 = 34 Zustände stimmen exakt mit `opus-vorsortierung-4m-m6-m7/ausgabe.txt` überein.

---

## 3. Bericht 3: `codex-astra-4m-m6-m7-paket-a.md`

Prüfgegenstand: Kegelschnittschluss (§3), Projektion ohne Rückkehrkern (§4), $e \le l - q - 2$ (§5.1) sowie §2, Charakteristik 2, Umgang mit $e \le 1$ und Programme.

### Prüfpunkt 3.1: Zählen mit zusätzlichem Rang (§2) — **trägt**

- Die Grundschranken $d + k \le \ell$, $k \le \dim P_{v,x}$, $g \le (n - 1)d - k$ sind unmittelbar.
- **Schranke $g \le 2$ bei $n = 4, M = 2$ (Z. 29):** Der Dualtensor $\xi_1 \in P^\perp \subset X \otimes Y$ zur ersten Basisklasse annulliert bei $i \ge 2$ sowohl die drei Koeffizienten in $P$ als auch $C_i \otimes B_i$, also das gesamte Rechteck $L_i \otimes Y^*$ (da $B_i, J_i$ den zweidimensionalen Raum $Y^*$ spannen). Nach SN hat $\xi_1$ als Abbildung $Y^* \to X$ Rang 2, also $L_i = (\operatorname{im} \xi_1)^\perp$ für alle $i \ge 2$; analog liefert $\xi_2$ bei $g \ge 3$ die Gleichheit aller $L_i = L$, wonach $L \otimes Y^*$ (Dimension 4) schon drei unabhängige Koeffizienten in $P$ enthält und höchstens eine Klasse beitragen kann. Lückenlos und charakteristikfrei.
- **Verschärfte Schranke (1) bei $k = 1$ und (2) $2b + j \le \ell$ (Z. 32–42):**
  - Bei $k = 1$ mit zwei verschiedenen Geraden $p_j + \langle q_j \rangle$ ($q_j \ne 0$) schneiden sich diese in höchstens einem Punkt $p_*$; aus $h_{ij}(p_* - p_j) = \lambda_i q_j$ sind die Koeffizienten $h_{ij}$ für alle $q_j \ne 0$ bis auf den gemeinsamen Faktor $\lambda_i$ eindeutig festgelegt, während $q_j = 0$ nur Basisvektoren am selben Punkt $p_j = p_*$ (mit derselben Ebene $L_*$) zulässt. Alle Indizes mit $\lambda_i \ne 0$ liefern zusammen also wirklich höchstens **eine** Zusatzdimension ($g \le d + 1$).
  - Bei einer gemeinsamen Geraden mit höchstens zwei Punkten ist $(p^{(1)} \otimes D^{(1)}) \oplus (p^{(2)} \otimes D^{(2)}) \subseteq W_0$ direkt, sodass beide Punkte zusammen höchstens $b + 1$ Klassen tragen.
  - Bei mindestens drei kollinearen Punkten liegen die Ebenen $L_i$ nach Astra §4.1 in einem festen Dreiraum $U \subset X^*$. Für $P_U = P \cap (U \otimes Y^*)$ gilt $\dim P_U = \dim P - M = \ell$ (SN am Annullator $U^\perp$). Die Auswertung von $P_U$ an generischem $v \notin U^\perp$ hat Kern $\supseteq W_{\text{Gruppe}}$ (Dimension $\ge b + j$) und Bild $\supseteq \langle d_i \rangle$ (Dimension $\ge b$, denn für jede Zeile mit $L_i \subseteq U$ liegt das Polynom $a_i(v) b_i(z)$ im Bild und Kürzen des nichtverschwindenden linearen Polynoms $a_i(v)$ liefert $B_i, J_i$, also $d_i$). Rang-Nullität ergibt $2b + j \le \ell$. Alles charakteristikfrei.

### Prüfpunkt 3.2: Kegelschnittschluss bei $k = 2$ (§3, §§3.1–3.2, Ungleichung (3)) — **trägt mit Reparatur**

- **Fall kollineare Relation (Z. 50–52):** Alle Schritte tragen wörtlich und charakteristikfrei: Mindestens 3 verschiedene Punkte auf der Geraden (am selben Punkt sind die $d_i$ unabhängig); $j \ge 1$ (sonst liefert (1) für $k = 0$ keine Produktrelation); Projektion modulo der Geraden gibt $j + f \le 2$; die drei Unterfälle $j = 2$ ($f = h = 0$), $j = 1, h \le 1$ ($g \le d + 2u + 1$) und $j = 1, h = 2$ ($f = 1$, $W_A \cap W_B = \Pi \otimes \beta$, Projektion modulo $\beta$ mit $\ell' \le \ell - 1$, $k' \le 1$, $g \le d + u + 1$) sind lückenlos.
- **Fall ohne kollineare Relation bis zum ebenen Kegelschnitt (Z. 54–62):** Sämtliche Schritte sind einwandfrei und charakteristikfrei: $\dim(p B) \ge \dim B + 2$ für $0 \ne B \subseteq A$ (Multiplikation mit der Geradengleichung zweier Trägerpunkte ist injektiv auf $B$, zwei weitere Linearformen geben zwei Zusatzdimensionen); $p A = R_d$; Entfernen unbenutzter Indizes; $b + 5 \le N \le 3b - 2 \Rightarrow b \ge 4, N \ge 9$; Rangschranke $\operatorname{rk}(\operatorname{res}_{L_*} p A) \le 2$; paarweise Unabhängigkeit der Koordinatenfunktionale an verschiedenen Punkten; Zusammenfassen wiederholter Punkte; keine drei kollinearen Punkte; sukzessives Punktieren um $a - 2$ Stellen auf eine zweidimensionale Schar $A_2$ auf $b + 4 \ge 8$ Punkten; nichttrivialer Determinantekegelschnitt $\det M(p) = 0$ (Rang-eins-Matrixraum-Lemma gilt auch in Charakteristik 2); Glattheit und Eindeutigkeit durch 5 Punkte ohne kollineares Tripel gelten auch in Charakteristik 2 über algebraisch abgeschlossenem $k$.
- **Erste Lücke in §3.1 (Z. 72 und Z. 74):**
  - Die Fälle $\ge 5$ Geraden durch $O$ (Z. 68) und 3 oder 4 Geraden durch $O$ (Z. 68–70, inklusive Grenzkegelschnitt als Geradenpaar durch $O$ in Charakteristik 2 über Koeffizientenvergleich der linearen Terme in $\tau$ und Gruppierung nach Ebenen $\langle O, L_j \rangle$) sind lückenlos.
  - Im Fall ohne Dreifachschnitt (Z. 72) ist der Schnittgraph dreiecksfrei und eine Gerade $L$ hat höchstens $\lfloor N/2 \rfloor$ Nachbarn, also mindestens $\lceil N/2 \rceil - 1 \ge 4$ windschiefe Geraden. Die Behauptung in Z. 72 *„Vier kollineare darunter würden mindestens drei Punkte von zu L windschiefen Geraden enthalten“* ist jedoch **unvollständig**, weil $L$ selbst 4 Nachbarn besitzen kann (z. B. bei $N = 9$: 4 Nachbarn auf $L$ und 4 windschiefe Geraden außerhalb von $L$); deren 4 Schnittpunkte auf $L$ sind kollinear und enthalten keinen Punkt einer windschiefen Geraden. Ferner schließt Z. 74 bei einer Geraden $R \ne L$ mit drei zu $L$ windschiefen Geraden und einer vierten Geraden $L_4$ nicht ausdrücklich aus, dass $L_4$ ein Nachbar von $L$ sein könnte (dann wäre $P_4 = L_4 \cap L$ fest statt variabel).
- **Reparatur zu §3.1 (charakteristikfrei):** Formuliere die Fallunterscheidung auf einer generischen Ebene $H_0$ durch $L$ nach der Existenz einer Geraden **$R \ne L$** mit mindestens 4 der $N - 1$ Schnittpunkte:
  1. *Fall keine Gerade $R \ne L$ enthält $\ge 4$ Punkte:* Hat $L$ mindestens 3 Nachbarn, so enthält jeder Grenzkegelschnitt $Q_0$ (entlang einer beliebigen Einparameterfamilie $H_\tau \to H_0$) mindestens 3 Punkte auf $L$, also $L$ als Komponente ($Q_0 = L \cdot R$). Dann liegen alle $\ge 4$ Punkte der zu $L$ windschiefen Geraden auf der Restgeraden $R \ne L$, Widerspruch. Hat $L$ höchstens 2 Nachbarn, enthält überhaupt keine Gerade (auch $L$ nicht) 4 der $N - 1 \ge 8$ Punkte; dann gibt es höchstens einen Kegelschnitt durch diese $N - 1$ Punkte (ohne kollineares Tripel reichen 5 Punkte; bei einem kollinearen Tripel auf $R_1$ müssten alle $\ge 5$ übrigen Punkte auf der Restgeraden $R_2$ liegen, unmöglich). Damit greift Z. 76 wörtlich: freies Vorgeben des Grenzpunkts auf $L$ erzwingt $Q_0 = L \cdot R$, und die $\ge 4$ Punkte außerhalb von $L$ liegen auf $R \ne L$, Widerspruch.
  2. *Fall eine Gerade $R \ne L$ enthält $\ge 4$ Punkte:* Da $|R \cap L| \le 1$, stammen mindestens drei dieser Punkte von zu $L$ windschiefen Geraden $L_1, L_2, L_3$, die wie in Z. 72 begründet paarweise windschief sind. Die vierte Gerade $L_4$ kann kein Nachbar von $L$ sein: Wäre $P_4 = L_4 \cap L$ fest, so müsste die veränderliche Transversale $R(H_0)$ von $L_1, L_2, L_3$ beim Variieren von $H_0$ um $L$ stets durch den festen Punkt $P_4$ laufen; doch die Transversalen dreier paarweise windschiefer Geraden sind paarweise disjunkt (bzw. durch einen Punkt außerhalb von $L_1 \cup L_2$ geht höchstens eine Transversale von $L_1, L_2$). Also ist auch $L_4$ windschief zu $L$, die Transversale $R(H_0)$ trifft sowohl $L$ als auch $L_4$ in variablen Punkten, und alle 5 Geraden $L, L_1, L_2, L_3, L_4$ (und damit alle $N$ Geraden) liegen auf der glatten Determinantenquadrik $Q_{123}$.
- **Zählung auf der Quadrik (§3.2, Z. 78–82):** Lückenlos auch in Charakteristik 2. Im Quadrikfall ist die nichtausgeartete alternierende Paarung $\langle(a, b), (c, d)\rangle = a d - b c$ auch in Charakteristik 2 nichtausgeartet mit $\langle w, w \rangle = 0$, sodass $Q \cap v^\perp = \{w \otimes w\}$. Die drei Tensoren $e_1 \otimes e_1$, $e_1 \otimes e_2 + e_2 \otimes e_1$, $e_2 \otimes e_2$ sind in jeder Charakteristik linear unabhängig, also $\dim W_0 = \dim(B + T B + T^2 B) = b + 2$ und $\dim D = \dim(B + T B) \le b + 1$ (sonst wäre $B + T B$ $T$-invariant und per Interpolation gleich $k^N$, gegen $N > b + 2$). Beide Scharen tragen je höchstens $2(b + 1) - (b + 2) = b$ Klassen bei, zusammen $N \le 2b$, Widerspruch.

### Prüfpunkt 3.3: Projektion ohne Rückkehrkern (§4.1 und §4.2) — **trägt**

- **§4.1 ($m = 6, \delta = 1, s = 0, \Delta = 0$, vier Zustände):** Bei $l \in \{7, 8\}$ gilt $g = 18 - l \in \{10, 11\}$ und $d \le \rho - \delta = 4$; aus STR folgt $d = 4$, $\dim T = 2$, $p|_{X \otimes T}$ injektiv. Die Sterne $F_x|_T$ haben generisch Rang 1, überall Rang $\le 1$ und wegen $s = 0$ gemeinsamen Kern 0, teilen also nach dem charakteristikfreien Rang-eins-Lemma eine gemeinsame Bildgerade. Somit werden mindestens $8 - 1 = 7$ Dimensionen aus $X \otimes T$ injektiv in $p(v, Y)$ (Dimension 6) abgebildet, Widerspruch.
- **§4.2 (Faser und rechte Projektion ohne Rückkehrkern):**
  - Sowohl $(K, t) = (2, 1)$ (Grad 0 auf generischen Geraden $\Rightarrow X^* \otimes \beta \subseteq R_z$) als auch $(K, t) = (3, 2)$ (Hyperebene in $U \otimes K_U \Rightarrow$ Grad $\le 1 \Rightarrow X^* \otimes \beta$ oder $P_T$ mit $\operatorname{rk} T = r \in \{2,3,4\}$) benötigen weder $s = 1$ noch Konstanz von $R_z$.
  - Nullstellensatz-Übergang zu konstantem $T_0$ in $R^+$ (inkl. Charakteristik 2 durch Summen $e_i + e_j$ für die Kreuzterme) und die Formeln $\dim P_{T_0} = 4r - \binom{r}{2}$, $\dim (P_{T_0})_{v,x} = 2$ ($r = 1$) bzw. $3$ ($r \ge 2$) sind exakt: die Paarauswertung hat Rang $2, 4, 6, 7$, also genau bei $r = 4$ den Defekt 1 gegenüber $2r$. Mit $\dim R^+_{v,x} = l - \rho^+ + e \le K + e$ folgen $\ell \le l + e - 3r + \binom{r}{2}$ und $\dim P_{v,x} \le e + [r = 4] + [K = 3 \wedge r = 1]$. Die Zahlentabelle (Z. 107–112) stimmt vollständig.

### Prüfpunkt 3.4: Schranke $e \le l - q - 2$ (§5.1) und bewegte Räume (§5) — **trägt**

- **Beweis von $e \le l - q - 2$ und $e \le l - q - 4$ (§5.1, Z. 124–142):**
  - Bei Projektion modulo einem konstanten Block $X^* \otimes \beta \subseteq R_z$ bleibt $e$ unverändert (Projektionskern liegt konstant in $R_z$), $G_0 = \dim G$ sinkt um 2 (Korrektur eines Lifts mit dem vollen Block), und $\pi(R_I) \subseteq S \otimes (\pi(J))_c$.
  - Kernbehauptung $w \ge b + 1$: Bei $w = b$ ist die Anker-Auswertung $W_I \to J$ ein Isomorphismus, jede andere Auswertung liefert einen Endomorphismus von $J$ mit Eigenvektoren $b_i$ und Eigenwerten $a_i(x)/u_i$, sodass $J = \bigoplus_\alpha J_\alpha$ direkt nach linken Punktklassen zerfällt. Damit verschwindet $\sum_{i \in I_\alpha} h_i b_i(z)$ klassenweise. Für eine unabhängige Variable $w$ folgt $\sum_{i \in I_\alpha} h_i b_i(w) = (w - z) \sum_{i \in I_\alpha} h_i J_i$, per Zweitschnitt also $\xi_\alpha := \sum_{i \in I_\alpha} h_i J_i \in (J_\alpha)^c \subseteq J_\alpha$. Wegen der direkten Summe $S \otimes J = \bigoplus_\alpha (S \otimes J_\alpha)$ stimmen erste und zweite Formel von `(F)` klassenweise überein. Bewegte Klassen geben in der ersten Formel 0; statische Klassen geben in der zweiten Formel $-q_\alpha \otimes \xi_\alpha \in q_\alpha \otimes (J_\alpha)^c \subseteq R^c$. Damit wäre $R_I \subseteq R^c$, gegen $e \ge 1$. Nullspalten nach Projektion tragen in allen Formeln identisch 0 bei.
  - Die Ungleichungskette $e \le \dim(S \otimes J_c) - \dim(W_I \cap (S \otimes J_c)) \le 2c - (w - 2(b - c)) = 2b - w \le w - 2 \le G_0 - 2$ ist exakt und charakteristikfrei.
- **Bewegter Block bei $(K, t) = (2, 1)$ (Z. 144) und Dreierscheibe $\dim S = 1$ (Z. 118):** Bei $(K, t) = (2, 1)$ ist die Gerade $F \beta$ eindeutig (sonst vier Kerndimensionen in $R_{v,x}$ statt zwei), also über $F$ definiert; bewegt liefert sie zwei unabhängige Spezialisierungen $X^* \otimes \langle \beta_1, \beta_2 \rangle \subseteq R^+$, damit $e \ge 2$ und nach Projektion $M = m - 2, \ell \le l + e - 6, \dim P_{v,x} \le e - 2$. Bei $\gamma = 1, \dim S = 1$ hat $R_V$ auf $V = S^\perp$ Dimension $\le m + l - 2$, enthält bei $(K, t) = (2, 1)$ nach Nullstellensatz einen konstanten Block $V^* \otimes \beta_0$ (Dimension 3), sodass nach Projektion $M = m - 1, \ell \le l - 4$ und der Paarrang sogar auf $\rho_V - 1 \le \rho - 1 < \rho$ fällt.

### Prüfpunkt 3.5: Zahlentabellen und Programme (`count.py`, `verify.py`) — **trägt**

- `python3 -I verify.py` läuft fehlerfrei durch (`distinct states: 38 open branches: 41`), und `python3 -I count.py` reproduziert `ausgabe.txt` bytegleich. Alle 16 + 8 = 24 Ausschlüsse und die 11 + 3 = 14 offenen Zustände in §7 stimmen.
- *Code-Hinweis ohne Auswirkung:* In `count.py` Z. 48 steht `min(m, rho+e)-defect` auch im Fall `delta == 1`, obwohl SV ($d \le \rho - \delta$) nur bei $\Delta = 0$ gilt. Da in Paket A sämtliche $\Delta = 1$-Zustände aus `S1` stammen und $\delta = 0$ haben, ist `defect` dort stets 0 und kein Ergebnis wird beeinflusst.

---

## 4. Bericht 4: `codex-astra-4m-m6-m7-paket-b.md`

Prüfgegenstand: verschärfte Wurzelzählung (§3), kleine Ränge und volle Produktblöcke (§4), Hyperebene bei $m = 7, l = 8$ (§5), außerdem Scheibenstruktur (§2), Kontrolle von $e \le 1$, Charakteristik 2 und Programme.

### Prüfpunkt 4.1: Scheibenstruktur und kleine Ausnahmeblöcke (§2) — **trägt mit Reparatur**

- Alle sieben Argumente (`CS`, `FR`, `Return`, `SPEC`, `V`, `GL`, `Diagonal`) sind in sich und in Charakteristik 2 schlüssig:
  - `FR` ($s = 2, \dim S = 1$): Auf $V = S^\perp$ gilt $2 \le \dim D_V(v) \le \lfloor m/3 \rfloor = 2$, also $D(v) = D_V(v)$ konstant, Rückkehr konstant nach DC, Widerspruch $8 \le m$ nach FR.
  - `Return` ($s = 2, \gamma = 0, \dim S = 2, q = m - 3$): $\dim N_v = 3$; wegen FR kein konstanter Zweikern, also $T = N_v$ und Koeffizienten von $\beta$ unabhängig; der Minorenschritt aus `codex-astra-rest-4m.md` §3 erzwingt Paarrang $\ge q + 1 = m - 2 = \rho$, also exakt $m - 2$; `codex-astra-rest-4m.md` §2.1 gibt $\dim \ker E \le 2$ gegen $12 - m \in \{6, 5\}$.
  - `SPEC` ($q = \rho, l - \rho = 2t > 0$): `antigravity-rest-4m-m8.md` Lemma 1(3) gibt $G = U \otimes B$ mit $\dim B = t$ über $F$; Konstanz von $B$ folgt bei $\gamma = 0$ aus $\dim G^c = 2t - 1 > 2(t - 1)$, bei $\gamma = 1, \dim S = 2$ aus RP, und bei $\gamma = 1, \dim S = 1$ durch Auswertung an konstantem $v_3 \in S^\perp \setminus Z$ (die $S \otimes Y^*$ tötet und $G \cap R^c$ auf ganz $B$ surjektiv abbildet). Damit wäre $R_z$ konstant.
  - `V` ($\gamma = 1, \dim S = 1$): $2m - L < 2(2a - m + b) \le 2a \le 2\rho$ schließt $m = 6, \rho = 4, l \le 6$ sofort aus ($8 < 8$) und erzwingt bei $m = 7, \rho = 5, l = 8$ exakt $a = 5 = \rho, b = 2$, sodass VAR mit Schlupf 0 und Scheibentransport $\dim(R_z \cap (S \otimes Y^*)) \le 7 - 6 = 1 < 2$ ergeben.
  - `GL` ($\gamma = 0, \dim S = 1, q = \rho = m - 2$): $e \le 1$, GL gibt $\rho^+ \le m - 2$, HH verlangt $\lceil 3m/4 \rceil = m - 1$.
  - `Diagonal` ($\gamma = 1, \dim S = 2$: $g = 2$ unmöglich, $g = 3 \Rightarrow e \le 2$): Direkte Zerlegung von $D$ nach linken Punktklassen bei $\dim M = r$, Verschwinden bewegter Klassen in der ersten Paarung `(F)`, Konstanz rein statischer Blöcke über Zweitschnitt, Schranke $e \le 2$ aus höchstens zwei statischen Basisprodukten bei $r = 3$, und CT $e \le 4 - 3 = 1$ bei $\dim M = 3, r = 2$ sind charakteristikfrei und lückenlos.
- **Erste Lücke (fehlender Querverweis bei $m = 6$, `(5,7,12,1,0)`):** §1 (Z. 14) setzt pauschal $e \ge 1$ voraus (Nichtkonstanz von $R_z$), und §2 `SPEC` schließt bei $m = 6$, `(5,7,12,1,0)` den Zweig $q = 5$ durch „Damit wäre $G$ konstant“. Im Unterschied zu allen anderen geschlossenen Profilen aus Paket B (wo FR, SV oder STR aus der Vorsortierung konstantes $R_z$ bereits ausschließen) ist konstantes $R_z$ bei `(5,7,12,1,0)` durch `vorsortierung.py` noch **nicht** ausgeschlossen (SV gibt nur $18 - 7 = 11 \le 12$).
- **Reparatur:** Paket A §4.1 schließt konstantes $R_z$ für `(5,7,12,1,0)` (unabhängig von $\Delta$, allein aus Konstanz von $R_z$ und SV) vollständig aus. Mit diesem Querverweis auf Paket A §4.1 gilt $e \ge 1$ auch für `(5,7,12,1,0)`, und beide $\Delta = 1$-Zustände von `(5,7,12,1,0)` schließen.

### Prüfpunkt 4.2: Verschärfte Wurzelzählung und Rand `(7,5,2)` (§3) — **trägt**

- Die Verschärfung $u \le d + \max(1, \lfloor (L - 1)/2 \rfloor - 1)$ bei $k = 1$ ist identisch mit Paket A §2 (1)–(2) und oben geprüft.
- Bei $d + k = L$ gilt $P_v = W_0 \subseteq X^* \otimes \langle d_i \rangle$; wegen Surjektivität von $\operatorname{ev}_v : P \to H^*$ hat jeder Vektor $y \in \langle d_i \rangle^\perp \subseteq H$ eine eindeutige konstante Rückkehr $E_y : X \to H$ mit $x \otimes y - v \otimes E_y x \in P^\perp \subseteq \ker M_z$, also $\langle d_i \rangle^\perp \subseteq D(v)$ und somit $n - d \le s$.
- **Randfall `(n, L, d, k) = (6, 7, 5, 2)` bei $s = 1$ (Z. 71):** Der eindimensionale Rückkehrkern $k y \subseteq H$ liefert konstantes, nach FR injektives $E : X \to H$ ($\dim Y_* = 4$, $Y_* = E(X)$). Die symmetrische Auswertung $P|_{X \otimes Y_*}$ hat Dimension 10 nach Q10 — auch in Charakteristik 2 (eine konstante reine Quadratrelation $w^2$ im Kern wäre bei $s = 1$ ein einzelner Rang-eins-Tensor $w \otimes E(w) \in \ker M_z$, direkt im Widerspruch zu SN). Jede Form $\beta \in B$ eines Blocks $U \otimes B \subseteq P$ ($\dim U = \dim B = 2$) zieht sich auf $X \otimes Y_* \cong X \otimes X$ mit zwei unabhängigen $u_1, u_2 \in U$ zu symmetrischen Rang-$\le 1$-Formen $u_i \otimes (\beta \circ E)$ zurück, was $\beta \circ E = 0$ erzwingt (auch in Charakteristik 2). Dann liegt $U \otimes B$ (Dimension 4) im Restriktionskern der Dimension $13 - 10 = 3$, Widerspruch.

### Prüfpunkt 4.3: Kleine Ränge und volle Produktblöcke (§4) — **trägt mit Reparatur**

- **`Roots` (Z. 75), `Container` bei $g = 3$ (Z. 77), `Container` bei $g = 2$ (Z. 79):** Alle drei Argumente sind lückenlos und charakteristikfrei. Insbesondere bei $g = 2$ ($m = 6, l = 5, q = 3, \gamma = 0, e = 2$): Wegen $Y = N_v \oplus N_w$ verschwindet weder die konstante Form $\varphi_0 \in G^c$ noch $b$ generisch auf $N_v$; VAR ($\rho - q = 1$) zwingt $B|_{N_v}$ ($\dim B = 2$ wegen $e = 2$) auf die Gerade $\varphi_0(x,-)|_{N_v}$ und umgekehrt alle $\varphi_0(x',-)|_{N_v}$ in $B|_{N_v}$, also $B = B|_{N_v} \oplus B|_{N_w}$ und $G \subseteq U \otimes B$, sodass die Hülle von $G$ wegen $g + e = 4$ den Viererblock $U \otimes B$ ausfüllt, gegen §3 Rand `(7,5,2)`.
- **`Block` bei konstantem $K$ (Z. 81–83):** Bei $m = 7, q = 4$ erzwingt SJ $X^* \otimes J_0 \subseteq R^c$ ($\dim J_0 = 1$); bei $m = 6, q = 4$ liefert BT (oder Paket A §4.2) $X^* \otimes K \subseteq R_z$ mit $K \subseteq J_0$. Ist $K$ konstant, liegen in $G$ (Dimension 3) schon 2 konstante Dimensionen $U \otimes K$, also ergänzt höchstens eine Originalzeile $R^c$ ($e \le 2$ in beiden $\gamma$-Zweigen); Projektion auf $H = K^\perp$ gibt $n = m - 1, L \le 6$, ausgeschlossen durch §3 (`(6,6,1)` bei $m = 7$, `(5,6,0)` bei $m = 6, s = 0$).
- **Erste Lücke in §4 Z. 85 (bewegtes $K$ bei $m = 6$, Profil `(5,7,12,1,0)`, $q = 4, t = 1, s = 0$):** Im Fall $D \ne 0$ schreibt der Bericht: *„Der Einschränkungskern in $R_z$ hat Dimension mindestens $4 + 2 - 1 = 5$ (vier Liftkoordinaten, höchstens eine Bilddimension und zwei Dimensionen in $G$). Somit $\dim P \le 13 - 5 + 1 = 9$.“* Diese Zwischenrechnung greift zu kurz: Zwar hat $D(Z^* \otimes K) = G|_H$ Dimension 1, doch die konstante Abbildung $D : Z^* \otimes J_0 \to U \otimes H^*$ kann auf ganz $Z^* \otimes J_0$ Bilddimension **2** haben (wenn $D_1 = D(- \otimes j_1)$ und $D_2 = D(- \otimes j_2)$ einen gemeinsamen eindimensionalen Kern in $Z^*$ teilen und unabhängige eindimensionale Bilder in $U \otimes H^*$ besitzen — genau der Fall, in dem die Hülle von $D_\zeta(K)$ tatsächlich Dimension 2 hat). Auf dem sechsdimensionalen Raum $\sigma(Z^* \otimes J_0) \oplus (U \otimes K)$ ist der Kern dann nur mindestens $4 + 2 - 2 = 4$, nicht $5$.
- **Reparatur zu §4 Z. 85 (charakteristikfrei):** Betrachte statt $\sigma(Z^* \otimes J_0) \oplus (U \otimes K)$ (Dimension 6) den gesamten **siebendimensionalen** direkten Summenraum $\sigma(Z^* \otimes J_0) \oplus G \subseteq R_z$ (direkt, weil $\sigma$ ein Schnitt der Restriktion auf $Z \otimes Y$ ist und $G$ auf $Z \otimes Y$ verschwindet):
  1. Für ein bewegtes $K = F(j_1 + z j_2) \subseteq J_0$ hat $D_1 + z D_2 : Z^* \to U \otimes H^*$ über $F$ Rang $\le \dim G|_H \le 1$. Nach dem charakteristikfreien Rang-eins-Büschellemma haben $D_1, D_2$ entweder ein gemeinsames eindimensionales Bild ($\dim D(Z^* \otimes J_0) = 1$) oder einen gemeinsamen eindimensionalen Kern in $Z^*$ ($\dim D(Z^* \otimes J_0) \le 1 + 1 = 2$). In jedem Fall gilt $\dim D(Z^* \otimes J_0) \le 2$.
  2. Da $G|_H = D(Z^* \otimes K) \subseteq D(Z^* \otimes J_0)$, ist das Restriktionsbild des gesamten Raums $\sigma(Z^* \otimes J_0) \oplus G$ in $X^* \otimes H^*$ gleich $D(Z^* \otimes J_0)$ (Dimension $\le 2$). Also hat der Restriktionskern in $R_z$ Dimension mindestens $7 - 2 = 5$, sodass $\dim(R_z|_H) \le 13 - 5 = 8$.
  3. Außerdem gilt $G|_H \subseteq D(Z^* \otimes J_0) = \sigma(Z^* \otimes J_0)|_H \subseteq R^c|_H$, also ist $R_z|_H = R^c|_H + G|_H = R^c|_H$ bereits **konstant** (Hüllenzuwachs 0 statt +1). Somit folgt sogar $\dim P = \dim(R_z|_H) \le 8$ und $L \le 4 < 5$, im Widerspruch zu §3 (`(4,5,0)`).
  - Der Fall $D = 0$ in Z. 85 ($\dim \ker \ge 4 + 2 = 6$, eine ergänzende Originalzeile modulo $R^c|_H$, $\dim P \le 13 - 6 + 2 = 9$, $L \le 5$) trägt bereits wörtlich.

### Prüfpunkt 4.4: Hyperebene bei $m = 7, l = 8$ (§5) — **trägt**

- **`e ≤ 2` (Z. 89):** $\gamma = 0$ klar; $\gamma = 1, \dim S = 1$ fällt nach `V`; $q = 5, \gamma = 1$ hat $g = 3$, also $e \le 2$ nach `Diagonal`; $q = 4, \gamma = 1, \dim S = 2$ hat ein Blockprodukt mit $b \notin J_0$ (sonst $R_I = S \otimes J_0$ konstant), VAR ($\rho - q = 1$) zwingt $B_z|_{N_v}$ auf eine Gerade, also $\dim B_z \le 2 + 1 = 3$ (konstant nach RP), und CT gibt $e \le 6 - 4 = 2$.
- **Faser $r \ge 2$ (Z. 91–95):** Wie in Paket A §4.2 liefert der Nullstellensatz konstantes $T_0$ vom Rang $r \in \{2,3,4\}$ mit $P_{T_0} \subseteq R^+$ (auch in Charakteristik 2); Abzug auf $H = (\operatorname{im} T_0)^\perp$ ergibt bei $\dim R^+ \le 17$ die Paare $(n, L_{\max}) = (5,5), (4,4), (3,4)$, alle durch §3 ausgeschlossen.
- **Gerade $X^* \otimes K_1 \subseteq R_z$ (Z. 97):** Nach PR ($\dim J \le 1$) eindeutig und über $F$ definiert, nach SJ Schritt (d) in $J_0$. Bewegtes $K_1$ gibt $X^* \otimes W \subseteq R^+$ ($\dim W = 2$), also $n = 5, L \le 17 - 8 - 5 = 4$ (fällt nach §3). Konstantes $K_1$ gibt $n = 6, L = 5 + e \le 7$; damit fallen $e = 1$ (`(6,6,1)`) — einschließlich des Zweigs $\gamma = 0, \dim S = 1$ — und $s = 0$ (`(6,7,0)`). Nur $s = 1, e = 2$ bleibt.
- **$q = 4$ (Z. 99) und $q = 5, \gamma = 1$ (Z. 101):** Bei $q = 4$ ist $K_1 = J_0$, $H = Y_0$, $\dim(G|_H) = 2$, Hülle mindestens 4; bei $\gamma = 0$ greift `Container bei g = 2` auf $Y_0 = N_v \oplus N_w$, bei $\gamma = 1$ hat $B_z|_H$ Dimension $\le 2$, beides liefert einen Viererblock in $P$ gegen §3 Rand `(7,5,2)`. Bei $q = 5, \gamma = 1, \dim S = 2$ hat $\pi(G)$ Dimension 1; alle überlebenden Blockprodukte haben dieselbe linke Richtung $F a_*$; bewegt ergibt die erste Paarung `(F)` nach Projektion $\pi(R_I) = 0$, also $R_I \subseteq U \otimes K_1 \subseteq R^c$ gegen $e = 2$; statisch wächst $\pi(G)$ beim Hüllenübergang um höchstens 1, gegen $e = 2$. Lückenlos und charakteristikfrei.

### Prüfpunkt 4.5: Programme und Zahlentabellen (`branches.py`, `roots.py`, §6) — **trägt**

- `python3 -I branches.py` und `python3 -I roots.py` laufen fehlerfrei durch und reproduzieren `ausgabe.txt` bytegleich.
- Alle 29 + 29 Zustände, die 12 + 12 wiederhergestellten Tripel (`+`), die 24 + 24 geschlossenen Zustände, die 5 + 5 offenen Zustände in der Schlusstabelle (§6) und die acht Zeilen der Wurzelzählung in §3 stimmen exakt überein.

---

## 5. Nach dieser Lesung geschlossene Zustände

Die folgende Tabelle listet sämtliche **125 Zustände** (**71 bei $m = 6$**, **54 bei $m = 7$**), die in den vier gegengelesenen Berichten geschlossen sind (paarweise disjunkt; zusätzlich gelten die 41 bzw. 40 Pass-1-Zustände aus `opus-vorsortierung-4m-m6-m7.md` auftragsgemäß als Eingang). Bei „trägt mit Reparatur“ ist jeweils die in §§1–4 angegebene geschlossene Reparatur benannt.

### 5.1 $m = 6$, Länge 38 (71 geschlossene Zustände aus den vier Berichten)

| m | Profil $(\rho,l,h,\delta,s)$ | Zustand $(\Delta,\gamma,\epsilon)$ | Bericht und Argument | Urteil |
|---:|---|---|---|---|
| 6 | (3, 3, 7, 1, 1) | (2,0,2) | Opus SAT2 (§4.1: K7+Koordinate auf $E_0$ / A8-3 §6.2) | trägt |
| 6 | (3, 3, 7, 1, 1) | (2,1,1) | Opus SAT2 (§4.1: K7+Koordinate auf $E_0$ / A8-3 §6.2) | trägt |
| 6 | (3, 3, 7, 1, 1) | (2,2,0) | Opus SAT2 (§4.1: K7+Koordinate auf $E_0$ / A8-3 §6.2) | trägt |
| 6 | (3, 4, 8, 1, 1) | (2,0,2) | Opus SAT2 (KL, KQ/W2) | trägt |
| 6 | (3, 4, 8, 1, 1) | (2,1,1) | Opus SAT2 (KL, KQ/W2) | trägt |
| 6 | (3, 4, 8, 1, 2) | (2,0,2) | Opus SAT2 (SL: Gerade KQ/W2, Ebene P5) | trägt |
| 6 | (3, 4, 8, 1, 2) | (2,1,1) | Opus SAT2 (SL: Gerade KQ/W2, Ebene P5) | trägt |
| 6 | (3, 5, 9, 1, 2) | (2,0,2) | Opus SAT2 (SL: Gerade/Ebene P5) | trägt |
| 6 | (3, 5, 9, 1, 2) | (2,1,1) | Opus SAT2 (SL: Gerade/Ebene P5) | trägt |
| 6 | (3, 5, 9, 2, 0) | (2,0,2) | Opus SAT2 (Bildebene) | trägt |
| 6 | (3, 5, 9, 2, 0) | (2,1,1) | Opus SAT2 (Bildebene) | trägt |
| 6 | (4, 4, 9, 0, 2) | (1,0,0) | Astra Paket B (FR+Return) | trägt |
| 6 | (4, 4, 9, 0, 2) | (1,1,0) | Astra Paket B (FR) | trägt |
| 6 | (4, 4, 9, 1, 0) | (1,0,0) | Astra Paket B (CS+Roots) | trägt |
| 6 | (4, 4, 9, 1, 0) | (1,1,0) | Astra Paket B (CS) | trägt |
| 6 | (4, 4, 9, 1, 1) | (1,0,0) | Astra Paket B (CS+Roots) | trägt |
| 6 | (4, 4, 9, 1, 1) | (1,1,0) | Astra Paket B (CS) | trägt |
| 6 | (4, 5, 9, 0, 2) | (1,1,0) | Astra Paket B (FR) | trägt |
| 6 | (4, 5, 10, 0, 2) | (1,1,0) | Astra Paket B (FR) | trägt |
| 6 | (4, 5, 10, 1, 0) | (1,0,0) | Astra Paket B (GL+Roots) | trägt |
| 6 | (4, 5, 10, 1, 0) | (1,1,0) | Astra Paket B (CS+Diagonal+V) | trägt |
| 6 | (4, 5, 10, 1, 1) | (1,1,0) | Astra Paket B (CS+Diagonal+V) | trägt |
| 6 | (4, 6, 10, 0, 2) | (1,1,0) | Astra Paket B (FR) | trägt |
| 6 | (4, 6, 10, 1, 0) | (1,0,0) | Astra Paket B (SPEC) | trägt |
| 6 | (4, 6, 10, 1, 0) | (1,1,0) | Astra Paket B (SPEC) | trägt |
| 6 | (4, 6, 10, 1, 1) | (1,0,0) | Astra Paket B (SPEC) | trägt |
| 6 | (4, 6, 10, 1, 1) | (1,1,0) | Astra Paket B (SPEC) | trägt |
| 6 | (4, 6, 11, 1, 0) | (1,1,0) | Astra Paket B (Container+Diagonal+SPEC+V) | trägt |
| 6 | (4, 6, 11, 1, 1) | (1,1,0) | Astra Paket B (Container+Diagonal+SPEC+V) | trägt |
| 6 | (4, 6, 11, 2, 0) | (1,0,0) | Astra Paket B (SPEC) | trägt |
| 6 | (4, 6, 11, 2, 0) | (1,1,0) | Astra Paket B (SPEC) | trägt |
| 6 | (4, 6, 11, 2, 1) | (1,0,0) | Astra Paket B (SPEC) | trägt |
| 6 | (4, 6, 11, 2, 1) | (1,1,0) | Astra Paket B (SPEC) | trägt |
| 6 | (4, 7, 11, 1, 0) | (1,0,0) | Vorsortierung Pass 2 (VAR1+HH) | trägt mit Reparatur (§1.2) |
| 6 | (4, 7, 11, 1, 0) | (1,1,0) | Vorsortierung Pass 2 (VAR1+HH) | trägt mit Reparatur (§1.2) |
| 6 | (4, 7, 11, 1, 0) | (2,0,2) | Opus SAT2 (§4.2: $n = 4, s = 0$) | trägt |
| 6 | (4, 7, 11, 1, 0) | (2,1,1) | Opus SAT2 (§4.2: $n = 4, s = 0$) | trägt |
| 6 | (4, 7, 11, 1, 0) | (2,2,0) | Opus SAT2 (§4.2: $n = 4, s = 0$) | trägt |
| 6 | (4, 7, 11, 1, 1) | (1,0,0) | Vorsortierung Pass 2 (VAR1+HH) | trägt mit Reparatur (§1.2) |
| 6 | (4, 7, 11, 1, 1) | (1,1,0) | Vorsortierung Pass 2 (VAR1+HH) | trägt mit Reparatur (§1.2) |
| 6 | (4, 7, 12, 1, 0) | (1,0,0) | Vorsortierung Pass 2 (VAR1+HH) | trägt mit Reparatur (§1.2) |
| 6 | (4, 7, 12, 1, 0) | (1,1,0) | Vorsortierung Pass 2 (VAR1+HH) | trägt mit Reparatur (§1.2) |
| 6 | (4, 7, 12, 1, 1) | (1,0,0) | Vorsortierung Pass 2 (VAR1+HH) | trägt mit Reparatur (§1.2) |
| 6 | (4, 7, 12, 1, 1) | (1,1,0) | Vorsortierung Pass 2 (VAR1+HH) | trägt mit Reparatur (§1.2) |
| 6 | (4, 7, 12, 2, 0) | (1,0,0) | Vorsortierung Pass 2 (VAR1+HH) | trägt mit Reparatur (§1.2) |
| 6 | (4, 7, 12, 2, 0) | (1,1,0) | Vorsortierung Pass 2 (VAR1+HH) | trägt mit Reparatur (§1.2) |
| 6 | (4, 7, 12, 2, 1) | (1,0,0) | Vorsortierung Pass 2 (VAR1+HH) | trägt mit Reparatur (§1.2) |
| 6 | (4, 7, 12, 2, 1) | (1,1,0) | Vorsortierung Pass 2 (VAR1+HH) | trägt mit Reparatur (§1.2) |
| 6 | (5, 5, 10, 0, 1) | (0,0,0) | Vorsortierung Pass 2 (AZ0) | trägt |
| 6 | (5, 5, 10, 0, 1) | (1,0,0) | Astra Paket A (Z) | trägt mit Reparatur (§3.2) |
| 6 | (5, 5, 10, 0, 1) | (1,1,0) | Astra Paket A (Z) | trägt |
| 6 | (5, 5, 11, 0, 1) | (0,0,0) | Vorsortierung Pass 2 (AZ0) | trägt |
| 6 | (5, 6, 11, 0, 1) | (0,0,0) | Vorsortierung Pass 2 (AZ1) | trägt |
| 6 | (5, 6, 11, 0, 1) | (1,1,0) | Astra Paket A (Z) | trägt mit Reparatur (§3.2) |
| 6 | (5, 6, 12, 0, 1) | (0,0,0) | Vorsortierung Pass 2 (AZ1) | trägt |
| 6 | (5, 7, 11, 0, 1) | (0,0,0) | Astra Paket A (F) | trägt |
| 6 | (5, 7, 11, 0, 1) | (1,0,0) | Astra Paket A (F) | trägt mit Reparatur (§3.2) |
| 6 | (5, 7, 11, 0, 1) | (1,1,0) | Astra Paket A (F) | trägt |
| 6 | (5, 7, 12, 0, 1) | (0,0,0) | Astra Paket A (F+Z) | trägt mit Reparatur (§3.2) |
| 6 | (5, 7, 12, 1, 0) | (0,0,0) | Astra Paket A (T, §4.1) | trägt |
| 6 | (5, 7, 12, 1, 0) | (1,0,0) | Astra Paket B (Block+SPEC) | trägt mit Reparatur (§4.1 + §4.3) |
| 6 | (5, 7, 12, 1, 0) | (1,1,0) | Astra Paket B (Block+SPEC) | trägt mit Reparatur (§4.1 + §4.3) |
| 6 | (5, 7, 13, 0, 1) | (0,0,0) | Astra Paket A (F+Z) | trägt mit Reparatur (§3.2) |
| 6 | (5, 7, 13, 1, 0) | (0,0,0) | Astra Paket A (T, §4.1) | trägt |
| 6 | (5, 8, 12, 0, 1) | (0,0,0) | Astra Paket A (F) | trägt |
| 6 | (5, 8, 13, 1, 0) | (0,0,0) | Astra Paket A (T, §4.1) | trägt |
| 6 | (5, 8, 14, 1, 0) | (0,0,0) | Astra Paket A (T, §4.1) | trägt |
| 6 | (6, 6, 12, 0, 0) | (0,0,0) | Vorsortierung Pass 2 (AZ0) | trägt |
| 6 | (6, 7, 13, 0, 0) | (0,0,0) | Astra Paket A (Z) | trägt |
| 6 | (6, 8, 13, 0, 0) | (0,0,0) | Astra Paket A (F) | trägt |
| 6 | (6, 8, 13, 0, 0) | (1,1,0) | Astra Paket A (F) | trägt |

### 5.2 $m = 7$, Länge 44 (54 geschlossene Zustände aus den vier Berichten)

| m | Profil $(\rho,l,h,\delta,s)$ | Zustand $(\Delta,\gamma,\epsilon)$ | Bericht und Argument | Urteil |
|---:|---|---|---|---|
| 7 | (3, 3, 7, 1, 2) | (2,0,2) | Opus SAT2 (Kette, K7) | trägt |
| 7 | (3, 3, 7, 1, 2) | (2,1,1) | Opus SAT2 (Kette, K7) | trägt |
| 7 | (3, 4, 8, 1, 2) | (2,0,2) | Opus SAT2 (KL, KQ/W2) | trägt |
| 7 | (3, 4, 8, 1, 2) | (2,1,1) | Opus SAT2 (KL, KQ/W2) | trägt |
| 7 | (3, 5, 9, 1, 2) | (2,0,2) | Opus SAT2 (KL, $\ker H' = 0$, P5) | trägt |
| 7 | (3, 5, 9, 1, 2) | (2,1,1) | Opus SAT2 (KL, $\ker H' = 0$, P5) | trägt |
| 7 | (3, 5, 9, 1, 3) | (2,0,2) | Opus SAT2 (SL: Gerade/Ebene P5) | trägt |
| 7 | (3, 5, 9, 1, 3) | (2,1,1) | Opus SAT2 (SL: Gerade/Ebene P5) | trägt |
| 7 | (3, 5, 9, 2, 0) | (2,0,2) | Opus SAT2 (Bildebene) | trägt |
| 7 | (3, 5, 9, 2, 0) | (2,1,1) | Opus SAT2 (Bildebene) | trägt |
| 7 | (3, 5, 9, 2, 1) | (2,0,2) | Opus SAT2 (Bildebene) | trägt |
| 7 | (3, 5, 9, 2, 1) | (2,1,1) | Opus SAT2 (Bildebene) | trägt |
| 7 | (4, 7, 11, 1, 1) | (2,0,2) | Opus SAT2 (KL, KQ/W2) | trägt |
| 7 | (4, 7, 11, 1, 1) | (2,1,1) | Opus SAT2 (KL, KQ/W2) | trägt |
| 7 | (4, 7, 11, 1, 2) | (2,0,2) | Opus SAT2 (SL: Gerade KQ/W2, Ebene P5) | trägt |
| 7 | (4, 7, 11, 1, 2) | (2,1,1) | Opus SAT2 (SL: Gerade KQ/W2, Ebene P5) | trägt |
| 7 | (4, 8, 12, 1, 2) | (2,0,2) | Opus SAT2 (SL: Gerade/Ebene P5) | trägt |
| 7 | (4, 8, 12, 1, 2) | (2,1,1) | Opus SAT2 (SL: Gerade/Ebene P5) | trägt |
| 7 | (4, 8, 12, 2, 0) | (2,0,2) | Opus SAT2 (Bildebene) | trägt |
| 7 | (4, 8, 12, 2, 0) | (2,1,1) | Opus SAT2 (Bildebene) | trägt |
| 7 | (5, 5, 10, 0, 2) | (1,0,0) | Astra Paket B (FR+Return) | trägt |
| 7 | (5, 5, 10, 0, 2) | (1,1,0) | Astra Paket B (FR) | trägt |
| 7 | (5, 6, 11, 0, 2) | (1,0,0) | Astra Paket B (FR+Return) | trägt |
| 7 | (5, 6, 11, 0, 2) | (1,1,0) | Astra Paket B (FR) | trägt |
| 7 | (5, 7, 12, 0, 2) | (1,0,0) | Astra Paket B (FR+Return) | trägt |
| 7 | (5, 7, 12, 0, 2) | (1,1,0) | Astra Paket B (FR) | trägt |
| 7 | (5, 7, 12, 1, 0) | (1,0,0) | Astra Paket B (Block+SPEC) | trägt |
| 7 | (5, 7, 12, 1, 0) | (1,1,0) | Astra Paket B (Block+SPEC) | trägt |
| 7 | (5, 7, 12, 1, 1) | (1,0,0) | Astra Paket B (Block+SPEC) | trägt |
| 7 | (5, 7, 12, 1, 1) | (1,1,0) | Astra Paket B (Block+SPEC) | trägt |
| 7 | (5, 8, 12, 0, 2) | (1,1,0) | Astra Paket B (FR) | trägt |
| 7 | (5, 8, 13, 0, 2) | (1,1,0) | Astra Paket B (FR) | trägt |
| 7 | (5, 8, 13, 1, 0) | (1,0,0) | Astra Paket B (Fibre+GL) | trägt |
| 7 | (5, 8, 13, 1, 0) | (1,1,0) | Astra Paket B (Fibre+V) | trägt |
| 7 | (5, 8, 13, 1, 1) | (1,1,0) | Astra Paket B (Fibre+V) | trägt |
| 7 | (5, 9, 13, 0, 2) | (1,1,0) | Astra Paket B (FR) | trägt |
| 7 | (5, 9, 13, 1, 0) | (1,0,0) | Astra Paket B (SPEC) | trägt |
| 7 | (5, 9, 13, 1, 0) | (1,1,0) | Astra Paket B (SPEC) | trägt |
| 7 | (5, 9, 13, 1, 1) | (1,0,0) | Astra Paket B (SPEC) | trägt |
| 7 | (5, 9, 13, 1, 1) | (1,1,0) | Astra Paket B (SPEC) | trägt |
| 7 | (5, 9, 14, 2, 0) | (1,0,0) | Astra Paket B (SPEC) | trägt |
| 7 | (5, 9, 14, 2, 0) | (1,1,0) | Astra Paket B (SPEC) | trägt |
| 7 | (5, 9, 14, 2, 1) | (1,0,0) | Astra Paket B (SPEC) | trägt |
| 7 | (5, 9, 14, 2, 1) | (1,1,0) | Astra Paket B (SPEC) | trägt |
| 7 | (6, 6, 12, 0, 1) | (0,0,0) | Vorsortierung Pass 2 (AZ0) | trägt |
| 7 | (6, 7, 13, 0, 1) | (0,0,0) | Vorsortierung Pass 2 (AZ1) | trägt |
| 7 | (6, 8, 13, 0, 1) | (0,0,0) | Astra Paket A (F) | trägt |
| 7 | (6, 8, 13, 0, 1) | (1,0,0) | Astra Paket A (F) | trägt mit Reparatur (§3.2) |
| 7 | (6, 8, 13, 0, 1) | (1,1,0) | Astra Paket A (F) | trägt |
| 7 | (6, 8, 14, 0, 1) | (0,0,0) | Astra Paket A (F+Z) | trägt mit Reparatur (§3.2) |
| 7 | (6, 8, 14, 1, 0) | (0,0,0) | Astra Paket A (F) | trägt |
| 7 | (6, 9, 14, 0, 1) | (0,0,0) | Astra Paket A (F) | trägt |
| 7 | (6, 9, 15, 1, 0) | (0,0,0) | Astra Paket A (F) | trägt |
| 7 | (7, 9, 15, 0, 0) | (0,0,0) | Astra Paket A (F) | trägt |

## 6. Abgrenzung und Verbrauch

Keine Subagenten, keine Fremdmodell-Anfragen, ein Rechenblock unter einer Minute (Nachlauf der vier Programme sowie Gegenlauf von `vorsortierung.py` ohne $e \le 1$ und von `count.py` ohne $k = 2$-Schranke zur exakten Zuordnung). Keine Statusänderung, keine Lean-Formalisierung, keine Mails, Posts oder Einreichungen. Geändert wurde ausschließlich diese Berichtsdatei.
