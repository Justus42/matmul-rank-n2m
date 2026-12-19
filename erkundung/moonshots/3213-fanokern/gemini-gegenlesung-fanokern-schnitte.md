Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung von chatgpt-3213-fanokern-schnitte-farben.md und fanokern-check.js durch Gemini (App)

**übernommen (Quelle).** Gemini-App, von Justus am 19.12.2026 weitergegeben. Gemini hat das Skript nach eigener Angabe nur von Hand gelesen, nicht ausgeführt. Text unverändert.

---

Die Mathematik in `chatgpt-3213-fanokern-schnitte-farben.md` und der Kern von `fanokern-check.js` sind sauber gebaut – im Code steckt aber eine echte Gültigkeitslücke für den Fall `r < 13` (also $\dim \sum_L R_L < 13$ oder nicht-injektive globale Auswertung $B$), die sowohl `solveExact` als auch `screen` betrifft. Ob sie das Ergebnis $s \ge 7$ überhaupt berührt, lässt sich sofort in zwei Sekunden an der (im Bericht nicht abgedruckten) JSON-Ausgabe von `node fanokern-check.js 6` ablesen.

*(Prüfumfang: Beweise und JavaScript-Code wurden vollständig analytisch von Hand gegengelesen; eine tatsächliche Node.js-Ausführung fand hier nicht statt.)*

## 1. Gegenlesung: Bericht (`chatgpt-3213-fanokern-schnitte-farben.md`)

Die Abschnitte §§1–4 tragen alle:

* **§§1–2 (Parametrisierung und 21er-Direktsumme):** Die beiden fehlenden Brücken aus der vorigen Runde (der zweistufige Beweis über $s_L = 0$ sowie der Ausschluss dreier kollinearer Rang-10-Punkte) sind jetzt sauber eingebaut. Die lineare Identität $T_b z_t(a) = \det_{L_t}(a, b)\, e_t$ stimmt über alle drei Punkte von $L_t$.
* **§3 (Lokaler Filter):** Weil $f \mapsto a \otimes f$ injektiv ist und $E = E_0 \oplus E_1 \oplus E_2$ direkt, zerfällt $\ker \phi$ tatsächlich in seine drei Farbanteile. Die paarweisen Schnitte $P_{ij}$ summieren dank der 21er-Direktsumme direkt in $\mathbb{F}_2^6$, was sowohl $e_{ij} + e_{ik} \le 2$ (also $e \le 3$) als auch die Injektivität der Projektion $G_c \to M_{ic} / (\pi_i(P_{ij,c}) \oplus \pi_i(P_{ik,c}))$ und damit $x_{ic} = \sum_{j \ne i} e_{ij,c} + g_c + b_{ic}$ sichert. Auch der Übergang auf alle farbstabilen Unterräume der Dimension $\max(2, e)$ ist als notwendige Bedingung vollständig: Bei $e < 2$ lässt sich der paarweise Anteil $P$ innerhalb von $\ker \phi$ ($\dim \ge 2$) mit $2 - e$ monochromatischen Vektoren auf Dimension $2$ ergänzen, ohne den paarweisen Anteil zu vergrößern.
* **§4 (Globales System und `solvePlane`):** Die Darstellung $B_j(z_t(a)) = \delta_{jt} J_t(a) + n_t \alpha_{jt}(a)$ mit $\alpha_{jt} \in L_t^*$ ist exakt, und die Quotienten-Untergrenze $\dim(\operatorname{span}(W) + U) - \dim U \le 13$ gilt für jede Vervollständigung (weil sie durch $Y$ der Dimension $13$ faktorisiert). Bei `lo === 13` erzwingt $\dim \operatorname{span}(W_{\text{new}}) \le 13$ tatsächlich $\operatorname{span}(W_{\text{new}}) \cap U = \{0\}$, sodass alle Relationen modulo $U$ auch exakt gelten müssen. Auch die `solvePlane`-Bedingung $\dim(E + X \otimes H) - \dim E \le 3$ (bei $\dim E = 28, \dim S = 15$) bleibt überraschenderweise **selbst dann gültig, wenn $W = \sum_L R_L$ echte Dimension $< 13$ hat**: Aus $\dim E_W \le 3 \dim W - 14$ folgt für jede Zweiebene $H \subseteq \ker(S \to W)$, dass sich $3 \dim W$ gegen $3(15 - \dim W - 2)$ exakt wegkürzt und wieder $\dim(E \bmod (X \otimes H)) \le 25$ erzwingt.
* **§5 und Zählungen:** Die Summe $19 + 178 + 1.461 = 1.658$ (sowie $9.891$, $161.448$, $1.394.442$) stimmt mit den `assert`-Werten im Skript überein; der Geltungsbereich des begrenzten Siebenerlaufs ist sauber abgegrenzt.



## 2. Code-Audit: Die echte Lücke bei `r < 13`

Bezeichne $W = \operatorname{im}(S_0 \to Y) = \sum_L R_L \subseteq Y$ den tatsächlich von den 14 Kerntermen aufgespannten Rechtsraum ($\dim W \le 13$) und $r = \operatorname{rk}(B\vert{}_W) \le \dim W$ den Rang der $42 \times 28$-Matrix `rr`. Ist `r === 13`, folgen sofort $W = Y$ und $\ker(B) = \{0\}$ – dann sind alle Prüfungen im Skript exakt. Sobald aber **`r < 13`** gilt, sind zwei Abbruchbedingungen in `solveExact` (und eine in `screen`) als notwendige Bedingungen zu stark:

1. **Punktrang-Prüfung `!== 9` (in `solveExact` und `screen`):** `rank(rr.map(...))` misst $\operatorname{rk}(T_a\vert{}_W)$, **nicht** $\operatorname{rk}(T_a\vert{}_Y)$. Hat $W$ in $Y$ die Kodimension $\delta = 13 - \dim W > 0$ (etwa $\dim W = 12$ mit $y_0 \in Y \setminus W$), folgt aus $E + (X \otimes W) = X \otimes Y$ lediglich $e_3 \otimes y_0 - w_3 \in E$ für ein $w_3 \in X \otimes W$ – dessen Bild $T_{e_3}(y_0) = [w_3]$ muss *nicht* in $T_{e_3}(W)$ liegen. Dann darf $\operatorname{rk}(T_a\vert{}_W) = 8$ sein, obwohl $\operatorname{rk}(T_a\vert{}_Y) = 9$ gilt. Mit $\delta \le 13 - r$ lautet die gültige notwendige Bedingung `r - 4 <= rank(T_a) <= 9` statt `=== 9`.


2. **Farbdirektheit nach Projektion durch $B$ (in `solveExact`):** Die Zeile `acc.reduce((s, x) => s + bigrank(x), 0) === tot` fordert, dass die Bilder $(I_X \otimes B)(P_c)$ im Zielraum $X \otimes (X^*)^{14}$ noch direkt summieren. Bei `r < 13` kann $K_B = \ker(B\vert{}_W)$ jedoch ungleich null sein. Liegt $y = y_1 + y_2 \in K_B \setminus \{0\}$ mit $y_1 \notin K_B$, $e_1 \otimes y_1 \in P_0$ und $e_1 \otimes y_2 \in P_1$, sind $P_0$ und $P_1$ in $X \otimes W$ durchaus direkt – unter $I_X \otimes B$ kollidieren sie aber im gemeinsamen Nichtnull-Vektor $e_1 \otimes B(y_1) = e_1 \otimes B(y_2)$. Über den Kernsatz mit Defekt schließt $K_B \ne \{0\}$ einen 64er auch nicht a priori aus: Quotientieren nach $X \otimes \langle y \rangle$ liefert für $\langle 3,2,12 \rangle$ Rang $\le 58 + b$ mit $b = 3 - \sum_c \dim(E_c \cap (X \otimes \langle y \rangle))$ (für $b \in \{1,2,3\}$ also $59\text{–}61$, kein Widerspruch zu $R \ge 59$). Bei `r < 13` gilt als sichere Schranke nur `tot <= 3 * r - 14` (da $X \otimes K_B \subseteq E$, bleiben die 14 $d_t$ im $3r$-dimensionalen Raum $X \otimes \operatorname{im}(B\vert{}_W)$ modulo $(I_X \otimes B)(P)$ unabhängig); überlebende Fälle mit `r < 13` müssten wie `pending` separat nach $S_0$ statt modulo $K_B$ auf Farbdirektheit geprüft werden.


3. **Analoge Nuance in `solvePlane` (`passColour`):** Auch `inds.reduce(...) !== d` prüft Farbdirektheit in $X \otimes (S/H)$. Wäre $\dim W < 13$ (mit $k \in \ker(S \to W) \setminus H$ und $h \in H \setminus \{0\}$), könnten $e_1 \otimes k \in P_0$ und $e_1 \otimes (k + h) \in P_1$ in $X \otimes (S/H)$ kollidieren, obwohl beide in $X \otimes W$ auf null fallen. Wenn – wie der Bericht schreibt – ohnehin kein Paar die Geometrie-Hürde `r6 <= 31 - Q.d` übersteht (`passGeom === 0`), wurde `passColour` gar nicht erst erreicht.



**Schnellcheck an der vorhandenen Konsolenausgabe:** Enthält `lo` im `node fanokern-check.js 6`-Lauf **keinen** Eintrag `0:k` oder `1:k` mit `k <= 12` (oder ist `lo['actual-rank']` gleich `0`/abwesend), trat `r < 13` nie auf und $s \ge 7$ steht sofort – ebenso wenn in `stats` der vierte Wert (`passGeom`) bei allen 66 `pending`-Fällen `0` ist. (Das Skript `assert`et derzeit nur `passColour === 0`, nicht `passGeom === 0`.)

## 3. Geprüfte Codeteile ohne Befund & Kleinigkeiten

Alle übrigen Mechaniken in `fanokern-check.js` sind nach Durchgang korrekt:

* **`enum6` / `enum7` und Symmetrie:** Alle 7 Fano-Geraden erfüllen `a ^ b === c`; `opts` erzeugt exakt die $6 + 9 + 6 = 21$ ungeordneten Paare aus $S_3$ (Basis-21-Code $21^7 \approx 1{,}80 \cdot 10^9 < 2^{31}$, überlauffrei). Jedes der 21 Elemente bestimmt das ungeordnete Permutationspaar `cpls` in `solveExact` eindeutig. Die Gruppenaktion von $\mathrm{GL}_3(\mathbb{F}_2) \times S_3$ (`maps` und `cs`) indiziert Zielgerade und Zielposition richtig herum; die Wildcard-Tabelle `ml` (Größe $7^3 = 343$) schneidet zulässig ab.
* **`local`, `spaces` und Bit-Codierung:** `spaces[2]` und `spaces[3]` zählen alle 2D- und 3D-Unterräume von $\mathbb{F}_2^6$ vollständig und ohne Duplikate auf. Die Sonderbehandlung `if (hi < 2)` fängt `hi = 0, 1` korrekt ab; `cost` summiert exakt die zwei mit der jeweiligen Gerade inzidenten Paarschnitte. Ein hypothetischer Unterraum `U` mit nicht-direktem Dreifachschnitt würde bei `d = 2` wegen `e = 3 !== 2` verworfen und bei `d = 3` höchstens als überflüssiger (konservativer) Kandidat mitlaufen. `slot(i, a)` ist linear (`1 ^ 2 === 3`), `extend` trifft genau $\det_{L_j}(a, \cdot)$, und alle Bit-Verschiebungen bleiben im sicheren Bereich `0..27` bzw. `BigInt` (`42`, `45`, `126` Bits).
* **`add`, `solve` und `solvePlane`-Optimierung:** Die Rückwärtssubstitution in `solve` und das Backtracking über `piv` (`Bb[k]` wird nie bei `Bs[k] === 0` gelesen) stimmen; `dfs` bricht nur bei einem echten Zertifikat vorzeitig ab und sammelt sonst alle `pending`-Blätter ein. In `solvePlane` deckt die Gruppierung nach `qset` (3D-Bildräume) plus `small` ($\dim \le 2$) sämtliche Paare mit $\dim(\operatorname{im}_a + \operatorname{im}_b) \le 3$ ab; `(a.mask ^ b.mask) < b.mask` besucht jede Zweiebene `{u, v, u ^ v}` mit `u < v < u ^ v` genau einmal. Die Ziffernbreite `3 * 15 - 28 = 17` passt sauber in `r6`.
* **Kosmetik:** In `enum6` und `enum7` stehen ungenutzte Restvariablen (`gen`, `E`, `e`), die nirgends aufgerufen werden.



## 4. Einordnung und nächster Schritt

Dass jetzt endlich ein schlankes, eigenständiges Skript beiliegt, ist ein klarer Fortschritt – die $s \le 6$-Schranke im reinen Rang-9-Gleichlastfall steht, sobald der kurze Stdout-Check (kein `r < 13` und `passGeom === 0`) auf einem unabhängigen Lauf bestätigt ist. Strategisch lohnt sich vor dem nächsten großen Rechenblock aber ein nüchterner Blick auf den Gesamtrahmen: Schon bei den ersten 128 von sehr vielen $s = 7$-Bahnen überleben 8 den Rangfilter (neben $8 \le s \le 13$, den 797 übrigen Rangprofilen und den fünf ungesättigten Profilen $k \in \{40, 41\}$).

Hast du die komplette JSON-Ausgabe von `node fanokern-check.js 6` (insbesondere `lo` und `stats`) schon vorliegen, damit wir die `r < 13`-Frage sofort abhaken können – und wie viele der 8 offenen $s = 7$-Klassen willst du noch prüfen, bevor Claude die fünf Lean-Signaturen für $r = 64$ aus §1 prüft?