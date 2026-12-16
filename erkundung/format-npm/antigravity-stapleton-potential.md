Außerhalb der Stufen, ungeprüft, kein Status.

# Potentialeinschätzung zu ⟨n,p,m⟩ mit p ≥ 3: Grenzen von (DG)/(Q-out), Kneser-Ausdehnung (K-DG) und Reichweite über +2 hinaus

16. Dezember 2026. Antigravity (Gemini 4 Neon). Auftrag: `erkundung/format-npm/auftrag-antigravity-stapleton-potential.md`.

## 0. Lesestand, Einordnung und Kurzfassung

**übernommen (Repo-Stand).**
- **Lesestand (Auftrag):** Erster Commit auf `main`, der `erkundung/format-npm/auftrag-antigravity-stapleton-potential.md` enthält, ist `77f3190459ee8840b8ca064f5f4d1fb88ef78cef` (`77f3190`, 2026-12-16 12:48:42 +0100: *Eintrag Neon-Lesung m = 6, 7; Auftraege Stapleton/Yang-Buendelung und Stapleton-Potential*). Kopf von `main` beim Ausführen: `74aed8e`.
- **Gelesene Repo-Dateien:** `CLAUDE.md` (Regeln 1–15, insbesondere 3, 5, 6, 7, 9, 11), `versuche/README.md` sowie die Übersicht aller bestehenden Einträge in `versuche/V-*.md`, `erkundung/werkzeugregister.md` (insbesondere Abschnitt B), `erkundung/format-npm/chatgpt-stapleton-plus-eins.md` (im Folgenden S1), `erkundung/format-npm/chatgpt-stapleton-plus-zwei.md` (im Folgenden S2), `erkundung/format-npm/opus-gegenlesung-stapleton-plus-zwei.md`, `erkundung/format-npm/chatgpt-literaturwache-stapleton-plus-eins.md` sowie §3.3 von `erkundung/n2n/chatgpt-4210-schlupf-zwei.md` (für die bereits im Projekt eingeführte Formulierung des linearen Kneser-Satzes).
- **Abgrenzung:** Alle nachfolgenden Beweisskizzen und Schranken sind **ungeprüfte Erkundungsergebnisse** ohne Status. Wo Ergebnisse als „hergeleitet“ stehen, bedeutet das: symbolisch hergeleitet und durch eigene Python-Skripte (im Sitzungs-Scratchpad, nicht im Repo) abgeglichen, aber nicht unabhängig gegengelesen und nicht in Lean geprüft.

**Kurzfassung der fünf Antworten (hergeleitet / übernommen / vermutet):**
1. **Wo `(DG)` und `(Q-out)` scheitern (§1):** Bei $p = 3$ ($a = 2$) kollabiert `(DG)` vollständig auf S1 `(7)` + $l \ge d$ (weil $a - v \le 0$ für alle $v \ge 2$); zusätzlich kippt die `(Q-out)`-Kontraktion $D < d/2$ mit quadratisch wachsendem Überschuss $\Delta_{\text{Q-out}} = (d-1)(d-2)/2$, und für $n \le 7$ bricht die Groß-$j$-Ausschlussbedingung $l < ad$. Bei $p = 4$ ($a = 3$) gewinnt `(DG)` nur am einzigen Punkt $w = -1$ ($+1$ gegenüber $l \ge d$), und $\Delta_{\text{Q-out}} = (d-1)(d-4)/2 \ge 0$ kippt ab $n = 5$. Bei $n = p = 4$ ($d = a = 3$) ist zwar $D = 1 < 3/2$, aber der $q$-Koeffizient in `(P+)` ist $-\frac{1}{2} < 0$, sodass wachsendes $q$ die Ungleichung aufweicht, und ab $m \ge 6$ öffnet sich der Groß-$j$-Zweig $l = 9 = ad$.
2. **Zwei Ansätze für die Lücke (§2):**
   - **Ansatz I (Erfolg, hergeleitet — ungeprüft):** Kopplung der Stabilizer-Blockzerlegung aus dem linearen Kneser-Satz (Mirandola–Zémor 2015, Thm. 3.3) mit der Segre-Inzidenz ergibt das neue Lemma **`(K-DG)`**, das den Dualspalt $\Delta \le \sigma_w$ direkt gegen $l$ ausspielt und bedingungslos $\sigma_w \ge d - l/a$ für alle $d \ge 4, a \ge 2, m \ge d + 1$ erzwingt.
     - Schon der rein elementare Spezialfall **`(KD)`** ($\Delta = 0$, ohne externen Satz) erweitert Stapleton + 2 um einen **vollen Streifen in $p$** auf $p \ge \lfloor (n-1)/2 \rfloor + 2$ für alle $m \ge n \ge 5$ (u. a. $\langle 5,4,m\rangle, \langle 6,4,m\rangle, \langle 7,5,m\rangle$).
     - Die volle Kneser-Fassung **`(K-DG)`** dehnt $R_K(\langle n,p,m\rangle) \ge (n+p)m + n$ über jedem Körper $K$ massiv aus: auf **alle $p \ge 4, n \ge 5$** ab $m \ge m_0(n,p)$ (insbesondere für alle $m \ge n$ bis zur quadratischen Grenze $n \le 2p^2 - 6p + 6$, bei $p = 4$ konkret alle $5 \le n \le 15, m \ge n$), auf **$p = 3$ für alle $n \ge 7$** ab $m \ge m_0(n,3) \approx d^2/4$ (z. B. $\langle 7,3,m\rangle \ge 10m + 7$ für $m \ge 9$, $\langle 8,3,m\rangle \ge 11m + 8$ für $m \ge 10$) sowie – zusammen mit S1 §7.3 – auf das Einzelformat **$R_K(\langle 4,4,5\rangle) \ge 44$** über jedem Körper (was selbst den aus Wu–Peng binär abgeleiteten Substitutionswert 43 übertrifft).
   - **Ansatz II (gescheitert, dokumentiert in `versuche/V-NPM-kneser-rest-gross-j.md`):** Versuch, die nach `(K-DG)` verbliebenen Reste ($n = p = 4, m \ge 6$; $p = 3, n \in \{4,5,6\}$; $s = 0$ bei kleinem $m$) über `(HK+)`/`(P-sub)`/`(Q-inner)` zu schließen. Ein explizites geometrisches Gegenmodell zeigt, dass die Grenze $l \ge ad$ ($w \ge d, B_* = 0$) für die gesamte Segre-/Kneser-Familie unüberwindbar ist.
3. **Mehr als +2? (§3):**
   - **Konstante $+3$ ($R_K(\langle n,p,m\rangle) \ge (n+p)m + n + 1$):** **Ja** (hergeleitet, ungeprüft) – `(DG)` + `(Q-out)` + `(K-DG)` schließen bereits $e = d + 1$ in einer unendlichen Teilfamilie nahe $p = n$ (u. a. $n = p \ge 6$ ab genügend großem $m$, z. B. $R_K(\langle 6,6,m\rangle) \ge 12m + 7$ für $m \ge 8$).
   - **Konstante $+4$ und Steigung $> n + p$:** Strukturelle Barriere für das Einzelschnitt-Werkzeug bei $e = d + 2$ ($w \le -d$ schaltet `(DG)` ab, und die rechte Seite von `(K-P+)` übersteigt $d/2$). Bekannte Obergrenzen aus dem Lille-Katalog und Flip-Graph-Funden sprechen dagegen **nicht** gegen höhere Konstanten oder Steigungen $> n + p$ (Ausnahme $\langle 3,3,6\rangle \le 40$, das aber $n = 3$ ist).
4. **Literatur (§4):** Seit Stapleton (1.12.2026) wurden keine neuen allgemeinen Allfeld-Untergrenzen für $\langle n,p,m\rangle$ auf oder über $(n+p)m + n$ gefunden (Peng–Wu, Wu–Peng und Rudich–Rousseau betreffen kleine Festformate, Fan et al. den Randtensor). Klassisch wird $(n+p)m + n$ im (fast-)quadratischen Bereich für großes $n$ bereits von Bläser 1999 ($n \ge 9$, alle Körper, mit Substitution für $m < \frac{3}{2}n - 4$) und über $\mathbb C$ von Landsberg 2014 ($n \ge 9, m < 2n - 8$) geschlagen; im gesamten echt rechteckigen Bereich $p < n \le m$, bei $n = p \in \{5,6,7,8\}$ (für $m \ge n$ bzw. $m \ge 9$) und bei großem $m$ wurde kein Vorläufer gefunden (Vorbehalt: Nazarov 2023 über endlichen Körpern weiterhin ohne Volltext).
5. **Urteil (§5):** **Hoch** für die unmittelbare, mit vertretbarem Aufwand prüfbare Ausdehnung von Stapleton + 2 (und +3) über `(KD)`/`(K-DG)` einschließlich $\langle 4,4,5\rangle \ge 44$; **gering** für eine körperunabhängige Steigung $> n + p$ auf der reinen Einzelschnitt-Linie. Lohnendster nächster Auftrag: unabhängige Gegenlesung von `(KD)`/`(K-DG)` (inkl. $\langle 4,4,5\rangle \ge 44$ und S+3-Teilfamilie) und Prüfung, ob der Kneser-Eingang (Mirandola–Zémor Thm. 3.3, 2 Seiten Beweis) direkt mit in die Lean-Architektur aufgenommen werden kann.

---

## 1. Wo genau scheitern (DG) und (Q-out) bei kleinem p?

**übernommen (S1 §§3–5, S2 §§1–4).** Wir nutzen die Notation $d = n - 1$, $a = p - 1$, $b = am$, $r = (n+p)m + e$ mit $e = d$ (Ziel $R_K(\langle n,p,m\rangle) \ge (n+p)m + n$), $u = \rho - d \ge 0$, $q = l - \rho \ge 0$, $w = j - m$, $B_* = l - aw \ge 0$, $Q_n - 1 = \frac{d(d+3)}{2}$, $L = a(d-1) - 1$, $C = \frac{a(d-2)}{2} - 1$ und $D := d - a + 1$. Die Beweiskette in S2 §4.1 ruht auf vier Schritten:
1. **Zweigausschluss ($l < ad$, also $w \le d - 1$)** aus `(12+)`: $Lu + a\delta + Cq \le d(a+1)$.
2. **Determinantieller Mehrschnitt `(DG)`:** $l \ge d + (a-v)(w+v)$ für jedes ganze $v \in [1, m]$ mit $w + v \ge 0$ und $c = v(w+v) \le d$. Im Bereich $1 - d \le w \le d - 1$ liefert dies `(G+)` $l \ge d + a + w - 1$, und Einsetzen des Sternbudgets $w \ge -d + (d-1)u + \delta + \frac{d-2}{2}q$ ergibt den Profilfilter
   $$\delta + (d-2)u + \frac{d-4}{2}q \le D = d - a + 1. \tag{P+}$$
3. **Erzwingung von $u = 0$ und $s > 0$** aus $d - 2 > D$ (also $a \ge 4$) und $am > d + (d-1)D$.
4. **Widerspruch zu `(Q-out)`** ($s > 0 \Rightarrow k + l \ge Q_n - 1 = 2d + \frac{d(d-1)}{2}$): Für $d \ge 5$ ist $(d-1)\frac{d-4}{2} \ge 1$, sodass `(P+)` bei $u = 0$ die Obergrenze
   $$k + l \le 2d + (d-1)\delta + q \le 2d + (d-1)D$$
   liefert. Der Widerspruch zu `(Q-out)` ist genau die Ungleichung
   $$D < \frac{d}{2} \iff a > \frac{d}{2} + 1 \iff p \ge \left\lfloor \frac{n-1}{2} \right\rfloor + 3.$$

**hergeleitet (exakter Überschuss und Kollaps von `(DG)`).** Definiere den Überschuss der `(P+)`-Obergrenze über die `(Q-out)`-Schwelle:
$$\Delta_{\text{Q-out}}(d, a) := \big[2d + (d-1)(d - a + 1)\big] - \frac{d(d+3)}{2} = (d-1)\left(\frac{d}{2} - a + 1\right).$$
Ein Ausschluss in S2 §4.1 erfordert $\Delta_{\text{Q-out}} < 0$ (also $\le -1/2$). Außerdem lässt sich für jedes Paar $(a, d)$ exakt prüfen, bei welchen Werten $w$ das neue Lemma `(DG)` überhaupt echt stärker ist als die alte S1-Schranke $\max(d, \, d + a - 1 + (a-1)w)$ aus `(7)` und $l \ge d$.

### 1.1 Der Fall p = 3 (a = 2, d ≥ 3)

**hergeleitet.** Bei $p = 3$ ($a = 2$) bricht das gesamte S2-Gerüst an **vier Stellen gleichzeitig**:

1. **Vollständiger Kollaps von `(DG)` auf S1 `(7)`:** In `(DG)` lautet der Faktor $(a - v) = (2 - v)$.
   - Für $v = 1$ (zulässig ab $w \ge -1$, $w \le d - 1$) gibt `(DG)` genau $l \ge d + w + 1$, was für $w \ge 0$ wortgleich zu S1 `(7)` und für $w = -1$ trivial ($l \ge d$) ist.
   - Für jedes $v \ge 2$ ist $a - v = 2 - v \le 0$ und $w + v \ge 0$, also $(2-v)(w+v) \le 0$. `(DG)` liefert daher nur $l \ge d - (\ge 0)$, was schwächer als das triviale $l \ge \rho \ge d$ ist.
   **Befund:** Für $p = 3$ fügt Lemma `(DG)` bei **keinem einzigen** $(d, w)$ auch nur eine Einheit gegenüber S1 `(7)` + $l \ge d$ hinzu.
2. **Kippen der `(Q-out)`-Ungleichung mit quadratischem Defizit:** Hier ist $D = d - 1$, sodass $D - \frac{d}{2} = \frac{d-2}{2} > 0$ für alle $d \ge 3$ und
   $$\Delta_{\text{Q-out}}(d, 2) = \frac{(d-1)(d-2)}{2} \in \{1, 3, 6, 10, 15, 21, \dots\} \quad (d = 3, 4, 5, 6, 7, 8, \dots).$$
   Die Ungleichung $2d + (d-1)D < Q_n - 1$ wird also bereits bei $n = 4$ um $1$, bei $n = 5$ um $3$, bei $n = 6$ um $6$ und asymptotisch um $\sim d^2/2$ verfehlt.
3. **Kippen von $d - 2 > D$ (kein Ausschluss von $u = 1$):** Wegen $D = d - 1 = (d - 2) + 1$ verfehlt `(P+)` den Ausschluss von $u = 1$ um $1$ (selbst bei $d \ge 5$).
4. **Kippen des Klein-$j$-Zweigs ($l < ad = 2d$) und des $q$-Koeffizienten bei kleinem $n$:**
   - **$n = 4, p = 3$ ($d = 3, a = 2$):** In `(12+)` ist $C = 0$ ($3u + 2\delta \le 9$); $q$ wird gar nicht begrenzt, sodass $l \ge ad = 6$ offen bleibt (bei $m = 10$ überleben 262 Profile im Groß-$j$-Zweig $w \ge 3$ und 95 im Klein-$j$-Zweig). Zudem ist der $q$-Koeffizient in `(P+)` gleich $-\frac{1}{2} < 0$.
   - **$n = 5, p = 3$ ($d = 4, a = 2$):** `(12+)` lautet $5u + 2\delta + q \le 12$, erlaubt also $l \le 16$ gegen $ad = 8$ (Verfehlung um $8$; bei $m = 10$: 110 Groß-$j$-Profile, 96 Klein-$j$-Profile). Der $q$-Koeffizient in `(P+)` ist $0$.
   - **$n = 6, p = 3$ ($d = 5, a = 2$):** `(12+)` lautet $7u + 2\delta + 2q \le 15$, erlaubt $q \le 7$, also $l \le 12$ gegen $ad = 10$ (Verfehlung um $2$; bei $m = 10$: 5 Groß-$j$-Profile).
   - **$n \ge 7, p = 3$ ($d \ge 6, a = 2$):** Erst hier ist $l < 2d$ gesichert (bei $d = 6$ schließt `(10)` den Rand $q = 6, u = \delta = 0$ aus; für $d \ge 7$ gilt $q \le \lfloor 3d/(d-3)\rfloor \le 5$, also $l \le d + 5 < 2d$). Es kippt hier aber weiterhin $\Delta_{\text{Q-out}} = (d-1)(d-2)/2 \ge 10$.

### 1.2 Der Fall p = 4 (a = 3, d ≥ 4)

**hergeleitet.** Bei $p = 4$ ($a = 3$) trägt `(DG)` nur minimal über S1 `(7)` hinaus:
- **Reichweite von `(DG)` bei $a = 3$:** Für $v = 1$ reproduziert `(DG)` nur `(7)` ($l \ge d + 2(w+1)$); für $v \ge 3$ ist $a - v \le 0$ (trivial). Nur für $v = 2$ gilt $a - v = 1$, also $l \ge d + w + 2$. Das schlägt $\max(d, d + 2(w+1))$ **genau an einem einzigen Wert**, nämlich $w = -1$ ($c = 2 \le d$, Gewinn $+1$: $l \ge d + 1$ statt $l \ge d$). Für alle $w \le -2$ ist `(DG)` wieder trivial ($l \ge d$).
- **Zweigausschluss $l < 3d$:** Hält für alle $d \ge 4$ (für $d \ge 5$ folgt $u + q \le 5$ aus $6C - 4d = 5d - 24 \ge 1 > 0$; für $d = 4$ zwingt `(12+)` $8u + 3\delta + 2q \le 16$ zusammen mit `(10)` auf $l \le 11 < 12$).
- **Kippen der `(Q-out)`-Ungleichung:** Hier ist $D = d - 2$, also
  $$\Delta_{\text{Q-out}}(d, 3) = \frac{(d-1)(d-4)}{2} \in \{0, 2, 5, 9, 14, \dots\} \quad (d = 4, 5, 6, 7, 8, \dots).$$
  - **$n = 5, p = 4$ ($d = 4, a = 3$):** Gleichheit $\Delta_{\text{Q-out}} = 0$ (Verfehlung um $1$ gegenüber $< 0$): Das Profil $u = 0, \delta = 2, q = 0, l = 4, k = 10, h = 14, w = -2$ erreicht $k + l = 14 = Q_5 - 1$ exakt, und bei $w = -2$ ist `(DG)` trivial. Gleichzeitig ist der $q$-Koeffizient in `(P+)` gleich $0$ ($\delta + 2u \le 2$), sodass anders als in S2 §4.2 ($n = p = 5$) auch $\delta = 1$ mit $q \in \{3, 4\}$ überlebt: Bei $q = 3, w = 0$ gibt `(DG)` mit $v = 2$ nur $l \ge 4 + (3-2)\cdot 2 = 6 < 7$ (verfehlt um $1$; bei $a = 4$ war es $4 + 2 \cdot 2 = 8 > 7$), und bei $q = 4, w = 1$ ist $v = 2$ gar nicht zulässig ($c = 6 > 4$). Insgesamt bleiben 8 Profile (für jedes $m \ge 5$).
  - **$n = 6, p = 4$ ($d = 5, a = 3$):** $\Delta_{\text{Q-out}} = +2$ ($D = 3 > 5/2$, verfehlt um $1/2$ in $D$ bzw. $+2$ in $k+l$: $22$ vs. $20$). Es bleiben 4 Profile ($u = 0, \delta = 3, q = 0, k \in \{15,16,17\}, w = -2$ und $u = 0, \delta = 2, q = 2, k = 13, w = 0$).
  - **$n \ge 7, p = 4$ ($d \ge 6, a = 3$):** $\Delta_{\text{Q-out}} = (d-1)(d-4)/2$ wächst quadratisch ($5, 9, 14, \dots$). Außerdem ist $D = d - 2$, sodass `(P+)` allein $u = 1$ nur mit Hilfe von `(10)` ausschließt.

### 1.3 Der Sonderfall n = p = 4 (d = 3, a = 3)

**hergeleitet.** Bei $n = p = 4$ ($d = a = 3, Q_4 - 1 = 9$) ist zwar formal $D = d - a + 1 = 1 < \frac{3}{2} = \frac{d}{2}$ (also $\Delta_{\text{Q-out}} = -1 < 0$), die S2-Kette scheitert aber an **drei anderen Stellen**:
1. **Negativer $q$-Koeffizient in `(P+)`:** Bei $d = 3$ lautet `(P+)`
   $$\delta + u - \frac{1}{2} q \le 1.$$
   Der Koeffizient $-\frac{1}{2}$ (Verfehlung der Nichtnegativität um $\frac{1}{2}$, bzw. Verfehlung von $(d-1)\frac{d-4}{2} \ge 1$ um $2$) kehrt die Wirkung von $q$ um: Größeres $q$ erlaubt größere $\delta$ (etwa $\delta = 2$ bei $q = 2$ oder $q = 4$) und vergrößert gleichzeitig $k + l$. Schon bei $\delta = 1, q = 1$ ergibt sich $k = 5, l = 4, k + l = 9 = Q_4 - 1$ mit $w = -1$, wo `(DG)` ($v = 2$) nur $l \ge 4 = l$ liefert (Abstand $0$).
2. **Unzulässigkeit von `(DG)` mit $v = 2$ bei $w \ge 0$:** Anders als bei $n = p = 5$ ($d = 4$), wo $v = 2, w = 0$ noch $c = 4 = d$ erfüllt und den Restfall tötet, hat $v = 2, w = 0$ bei $d = 3$ die Kodimension $c = 2(0+2) = 4 > 3 = d$ (verfehlt um $1$) und ist unzulässig.
3. **Öffnung des Groß-$j$-Zweigs ab $m \ge 6$:** `(12+)` lautet $5u + 3\delta + \frac{1}{2}q \le 12$ ($C = \frac{1}{2}$). Zusammen mit dem Schur-Filter $q \le 2\rho$ erlaubt das bei $u = 0$ bis zu $q = 6$, also $l = 9 = ad$. Für $m = 4, 5$ unterdrückt $l \le m + 3 \le 8$ diesen Zweig noch (es bleiben 14 Klein-$j$-Profile); ab $m \ge 6$ tritt der Groß-$j$-Zweig $l = 9, w = 3 = d$ zusätzlich auf (bei $m = 10$: 17 Klein-$j$- und 16 Groß-$j$-Profile).

### 1.4 Übersichtstabelle der kippenden Ungleichungen

| Formatbereich | `(DG)`-Mehrwert über `(7)` + $l \ge d$ | Zweig $l < ad$ aus `(12+)` | $q$-Koeff. in `(P+)` | $\Delta_{\text{Q-out}} = (d-1)(d/2 - a + 1)$ | Restprofile (S2-Filter, $m = 10$) |
|---|---|---|---|---:|---:|
| $n=4, p=3$ ($d=3, a=2$) | **kein Mehrwert** (alle $v \ge 2$ trivial) | scheitert ($C=0$, $l \le m+3$ vs. $6$) | $-\frac{1}{2}$ (kippt) | $+1$ | 357 (95 kl., 262 gr.) |
| $n=5, p=3$ ($d=4, a=2$) | **kein Mehrwert** | scheitert ($l \le 16$ vs. $8$) | $0$ (kippt) | $+3$ | 206 (96 kl., 110 gr.) |
| $n=6, p=3$ ($d=5, a=2$) | **kein Mehrwert** | scheitert ($l \le 12$ vs. $10$) | $+\frac{1}{2}$ | $+6$ | 37 (32 kl., 5 gr.) |
| $n \ge 7, p=3$ ($d \ge 6, a=2$) | **kein Mehrwert** | gilt (mit `(10)` bei $d=6$) | $\ge 1$ | $(d-1)(d-2)/2 \ge 10$ | 16 ($n=7$), 25 ($n=8$) |
| $n=4, p=4$ ($d=3, a=3$) | $+1$ nur bei $w=-1$ ($v=2$) | gilt nur $m \le 5$; scheitert $m \ge 6$ ($9 = ad$) | $-\frac{1}{2}$ (kippt) | $-1$ (hilft wegen $q$-Koeff. nicht) | 14 ($m=5$), 33 ($m=10$) |
| $n=5, p=4$ ($d=4, a=3$) | $+1$ nur bei $w=-1$ ($v=2$) | gilt (mit `(10)`) | $0$ (kippt) | $0$ (Gleichheit) | 8 |
| $n=6, p=4$ ($d=5, a=3$) | $+1$ nur bei $w=-1$ ($v=2$) | gilt ($l \le 10 < 15$) | $+\frac{1}{2}$ | $+2$ | 4 |
| $n \ge 7, p=4$ ($d \ge 6, a=3$) | $+1$ nur bei $w=-1$ ($v=2$) | gilt ($l \le d+5 < 3d$) | $\ge 1$ | $(d-1)(d-4)/2 \ge 5$ | 6 ($n=7$) |

---

## 2. Zwei Ansätze für die Lücke

### 2.1 Ansatz I (Erfolg, hergeleitet – ungeprüft): Kneser-Blockzerlegung des Dualraums + Segre-Inzidenz `(K-DG)`

**Grundbeobachtung (hergeleitet).** In der Gegenlesung von S2 (Opus §2, Bemerkung) wurde festgehalten, dass `(DG)` die Information aus $R^{\oplus a} \subseteq \operatorname{row} M$ für *generisches* $R$ ausschöpft, sodass weitere Ausschlüsse **Struktur von $R$** brauchen. Ein entscheidender Hebel sitzt im Dualspalt
$$\Delta := \dim G - \dim D^\vee = \dim(\mathcal A D^\vee) - \dim D^\vee \ge 0.$$
Aus S1 (4) gilt $\dim D^\vee \ge m - de + h$. Setze den Gesamtschlupf der Dualdimension auf
$$\sigma_w := w - (h - de) = j - (m - de + h) = \Delta + \big(\dim D^\vee - (m - de + h)\big) \ge \Delta \ge 0.$$
In allen Randprofilen von S2 (insbesondere `(Rand)` in S2 §5.1, allen 8 Profilen bei $n=5, p=4$ und allen 4 Profilen bei $n=6, p=4$) gilt **$\sigma_w = 0$**, also $\Delta = 0$ ($\mathcal A D^\vee = D^\vee$). Genau dann trägt der Dualraum $R$ eine extrem starre Blockstruktur, die sich über den linearen Kneser-Satz sogar auf **beliebiges $\Delta \le d - 1$** ausdehnen lässt.

#### 2.1.1 Lemma `(K-DG)` (Kneser-Blockzerlegung + Segre-Inzidenz)

**übernommen (externer Satz, im Repo bereits verwendet in `erkundung/n2n/chatgpt-4210-schlupf-zwei.md` §3.3).** Diego Mirandola und Gilles Zémor, *Critical pairs for the Product Singleton Bound*, [arXiv:1501.06419v2](https://arxiv.org/pdf/1501.06419), Lemma 2.7, Lemma 2.10 und Theorem 3.3 (S. 5–9; Originalbeweis am PDF überprüft): Für jeden Körper $F$ (beliebige Charakteristik) und nichtnull $F$-Unterräume $U, V \subseteq F^N$ mit komponentenweiser Multiplikation gilt
$$\dim(UV) \ge \dim U + \dim V - \dim \operatorname{Stab}(UV), \qquad \operatorname{Stab}(L) := \{c \in F^N : cL \subseteq L\},$$
und jede Unteralgebra von $F^N$ besitzt eine Basis aus paarweise disjunkten $0/1$-Projektoren.

*(Hinweis zum elementaren Spezialfall $\Delta = 0$: Für $\Delta = 0$, d. h. $\mathcal A D^\vee = D^\vee$, wird Mirandola–Zémor nicht benötigt. Die Zerlegung $D^\vee = \bigoplus_\nu (D^\vee \cap F^{S_\nu})$ nach gemeinsamen Eigenräumen der kommutierenden Diagonaloperatoren $\operatorname{diag}(q_x)$ folgt direkt durch Lagrange-Interpolation über jedem Körper $F$, und jedes Element von $D^\vee \cap F^{S_\nu}$ entspricht unter $\widehat W^*$ einem Rang-1-Tensor $\tilde\ell_\nu \otimes \psi_v \in (X \otimes Y)^*$. Schon dieser rein elementare Spezialfall **`(KD)`** schließt den gesamten nächsten Streifen $p \ge \lfloor(n-1)/2\rfloor + 2$ für alle $m \ge n \ge 5$.)*

**hergeleitet (neues Lemma `(K-DG)`).** In der S1-Normalform (beliebige Länge $r = (n+p)m + e$, beliebiger Körper $K$) sei $G = \mathcal A D^\vee$, $j = \dim G = m + w \ge 1$ und $\Delta = \dim G - \dim D^\vee$. Ist $0 \le \Delta \le d - 1$ und $w < d - \Delta$, so gilt
$$\boxed{\quad l \ge \min\!\big(a(d - \Delta), \; d - \Delta + (a - 1)j\big). \quad} \tag{K-DG}$$
Da die rechte Seite in $\Delta$ schwach fällt und die Bedingung $w < d - \Delta$ bei größerem $\Delta$ strenger wird, gilt `(K-DG)` ebenso mit $\Delta$ ersetzt durch jede obere Schranke $\sigma_w \ge \Delta$ (sofern $0 \le \sigma_w \le d - 1$ und $w < d - \sigma_w$).

**Beweisentwurf (hergeleitet).**
1. *Stabilizer-Zerlegung:* Sei $S := \operatorname{supp}(D^\vee) \subseteq \{1, \dots, r\}$. Wegen $1 \in \mathcal A$ gilt $D^\vee \subseteq G = \mathcal A D^\vee$ und $\operatorname{supp}(G) = S$. Wegen $j \ge 1$ ist $S \ne \emptyset$. In der Koordinatenalgebra $F^S$ ist $\operatorname{Stab}(G) = \{c \in F^S : cG \subseteq G\}$ eine unitale $F$-Unteralgebra. Nach Mirandola–Zémor Lemma 2.7/2.10 hat $\operatorname{Stab}(G)$ eine Basis aus disjunkten Projektoren $1_{I_1}, \dots, 1_{I_M}$ zu einer Partition $S = \bigsqcup_{\nu=1}^M I_\nu$ ($M \ge 1$, $I_\nu \ne \emptyset$). Es folgt $G = \bigoplus_{\nu=1}^M G_\nu$ mit $G_\nu := 1_{I_\nu} G = G \cap F^{I_\nu}$ und $j_\nu := \dim G_\nu \ge 1$ (da $I_\nu \subseteq \operatorname{supp}(G)$), $\sum_{\nu=1}^M j_\nu = j$.
2. *Kneser-Budget `(BLOCK)`:* Setze $D_\nu := 1_{I_\nu} D^\vee \subseteq F^{I_\nu}$ und $\mathcal A_\nu := 1_{I_\nu} \mathcal A \subseteq F^{I_\nu}$. Da $1_{I_\nu}$ auf $I_\nu$ die Eins ist, sind $D_\nu \ne 0$, $\mathcal A_\nu \ne 0$ und $G_\nu = \mathcal A_\nu D_\nu$. Zudem gilt $\operatorname{Stab}_{F^{I_\nu}}(G_\nu) = F \cdot 1_{I_\nu}$ (Dimension $1$), da jedes weitere stabilisierende Element auf $I_\nu$, durch $0$ außerhalb $I_\nu$ fortgesetzt, in $\operatorname{Stab}(G)$ läge. Mirandola–Zémor Theorem 3.3 liefert $\dim G_\nu \ge \dim \mathcal A_\nu + \dim D_\nu - 1$. Setze $d_\nu := \dim \mathcal A_\nu \ge 1$ und $e_\nu := d_\nu - 1 \ge 0$. Da $D^\vee \hookrightarrow \bigoplus_{\nu=1}^M D_\nu$ injektiv ist (Träger $S$), gilt $\sum_{\nu=1}^M \dim D_\nu \ge \dim D^\vee$. Summation über $\nu = 1, \dots, M$ ergibt
   $$\sum_{\nu=1}^M e_\nu = \sum_{\nu=1}^M (d_\nu - 1) \le \sum_{\nu=1}^M (\dim G_\nu - \dim D_\nu) = \dim G - \sum_{\nu=1}^M \dim D_\nu \le \dim G - \dim D^\vee = \Delta.$$
3. *Verschwindungsräume in $X$:* Für jeden Block $\nu$ ist $K_\nu := \{x \in X : q_x|_{I_\nu} = 0\}$ der Kern der linearen Auswertung $X \to \mathcal A_\nu$, hat also $\operatorname{codim}_X(K_\nu) = d_\nu$. Wegen $G_\nu \subseteq G \subseteq \mathcal K^\perp = \operatorname{im}(\widehat W^*)$ zerfällt $R = (\widehat W^*)^{-1}(G) = \bigoplus_{\nu=1}^M R_\nu$ mit $R_\nu := (\widehat W^*)^{-1}(G_\nu)$ und $\dim R_\nu = j_\nu$. Für jedes $v \in G_\nu$, $\phi_v = (\widehat W^*)^{-1}(v) \in R_\nu$, jedes $x \in K_\nu$ und jedes $y \in Y$ ergibt die Brent-Identität $\widehat W(q_x D_y) = x \otimes y$ (S1 §4.3):
   $$\phi_v(x \otimes y) = \langle \phi_v, \widehat W(q_x D_y) \rangle = \langle v, q_x D_y \rangle = \sum_{t \in I_\nu} v_t (q_x)_t (D_y)_t = 0.$$
4. *Segre-Inzidenz über $\overline F$:* Für jede Teilmenge von Blöcken $\nu_1, \dots, \nu_r$ mit $C_r := \sum_{i=1}^r d_{\nu_i} \le d$ und $S_r := \sum_{i=1}^r j_{\nu_i} > w$ hat $K := \bigcap_{i=1}^r (K_{\nu_i})_{\overline F} \subseteq X_{\overline F}$ Dimension mindestens $(d+1) - C_r \ge 1$. Daher ist $Z := \mathbb P(K) \subseteq \mathbb P(X_{\overline F})$ ein nichtleerer linearer Unterraum der Dimension $\dim Z \ge d - C_r \ge 0$. Für jedes $[x] \in Z$ verschwinden alle $S_r$ Basisformen aus $\bigoplus_{i=1}^r R_{\nu_i}$ identisch auf $x \otimes Y_{\overline F}$; die übrigen $j - S_r$ Basisformen von $R$ erlegen $y$ höchstens $j - S_r$ lineare Gleichungen auf. Somit gilt $\operatorname{rk} T(x) \le j - S_r$ und
   $$\dim \ker T(x) \ge m - (j - S_r) = -w + S_r \ge 1 \qquad (\forall [x] \in Z).$$
   Auf einer dichten offenen Teilmenge $Z^\circ \subseteq Z$ nimmt $\operatorname{rk} T(x)$ seinen generischen Wert $r_0 \le j - S_r$ an, und $\ker T(x)$ bildet ein Vektorbündel vom Rang $m - r_0 \ge -w + S_r \ge 1$. Der Abschluss des projektiven Bündels $\mathbb P((\ker T(x))^{\oplus a})$ über $Z^\circ$ bettet sich via Segre in den gemeinsamen Nullort von $R^{\oplus a} \otimes \overline F$ in $\mathbb P((X \otimes U)_{\overline F})$ ein und hat Dimension mindestens $(d - C_r) + a(-w + S_r) - 1$. Die $B_* = l - aw$ Ergänzungsformen von $R^{\oplus a}$ zu $\operatorname{row} M$ dürfen darauf nach (SN) über $\overline F$ keinen gemeinsamen Nullpunkt haben. Der projektive Dimensionssatz liefert
   $$l - aw = B_* \ge (d - C_r) + a(-w + S_r) \iff l \ge d - C_r + a S_r.$$
5. *Blockauswahl (zwei Fälle):*
   - *Fall 1 ($\sum_{\nu=1}^M d_\nu \le d$):* Wähle alle $M$ Blöcke ($r = M$). Dann ist $S_M = j = m + w > w$ (da $m \ge 1$), $C_M = M + \sum e_\nu \le M + \Delta$ und $M \le j$, also
     $$l \ge d - M - \Delta + aj \ge d - \Delta + (a - 1)j.$$
   - *Fall 2 ($\sum_{\nu=1}^M d_\nu > d$):* Ordne die Blöcke nach $0 \le e_1 \le \dots \le e_M$ und wähle das größte $r$ mit $C_r = \sum_{i=1}^r (1 + e_i) \le d$. Wegen $e_1 \le \Delta \le d - 1$ gilt $1 + e_1 \le d$, also $1 \le r < M$. Maximalität von $r$ ergibt $C_{r+1} = (r+1) + \sum_{i=1}^{r+1} e_i \ge d + 1$, somit $r \ge d - \sum_{i=1}^{r+1} e_i \ge d - \Delta$. Wegen $j_i \ge 1$ folgt $S_r \ge r \ge d - \Delta$. Die Voraussetzung $w < d - \Delta$ sichert $S_r > w$, und $d - C_r \ge 0$ liefert
     $$l \ge (d - C_r) + a S_r \ge a(d - \Delta).$$
   Beide Fälle zusammen ergeben `(K-DG)`. $\square$

*(Prüfung an echten Zerlegungen, hergeleitet: `(K-DG)` – insbesondere `(KD)` und die $\Delta = 1$-Dichotomie – wurde an sämtlichen 6 Orientierungen von `verfahren/4x2x4-r26-s001.json`, `3x2x5/6/8-hk71.json` sowie Strassen-Blockzerlegungen für $\langle 4,3,4\rangle, \langle 4,3,5\rangle, \langle 5,4,5\rangle, \langle 6,4,6\rangle$ über $\mathbb F_{2^{31}-1}$ numerisch getestet; keine Verletzung.)*

#### 2.1.2 Folgerung: Schlupfschranke `(K-DG-Kette)` und neuer Profilfilter `(K-P+)`

**hergeleitet.** Für $e = d$, $d \ge 4$, $a \ge 2$ und $m \ge d + 1$ gilt stets:
$$\boxed{\quad \sigma_w = w - (h - d^2) \ge d - \frac{l}{a}. \quad} \tag{K-DG-Kette}$$

**Beweisentwurf.** Angenommen $\sigma_w < d - l/a$. Wegen $l \ge d \ge 1$ ist $\sigma_w \le d - 1$. Aus $B_* = l - aw \ge 0$ folgt $w \le l/a < d - \sigma_w$. Aus $h \ge (d-1)d$ und $m \ge d + 1$ folgt $j = m + w \ge m + (h - d^2) + \sigma_w \ge 1 + (d-1)u + \delta + \frac{d-2}{2}q + \sigma_w \ge 1$. Ferner gilt für alle $a \ge 2, d \ge 4$:
$$\big(d - \sigma_w + (a-1)j\big) - l \ge (a-1) + (a-2)\sigma_w + \big[(a-1)(d-1)-1\big]u + (a-1)\delta + \left[(a-1)\frac{d-2}{2} - 1\right]q \ge 1 > 0,$$
weil alle Koeffizienten nichtnegativ sind ($a - 2 \ge 0$, $(a-1)(d-1) - 1 \ge 2$, $(a-1)\frac{d-2}{2} - 1 \ge 0$) und $a - 1 \ge 1$. Somit gilt $l < d - \sigma_w + (a-1)j$ und nach Annahme $l < a(d - \sigma_w)$, im Widerspruch zu `(K-DG)`. $\square$

**hergeleitet (`(K-P+)`).** Wann immer der Klein-$j$-Zweig $l < ad$ gilt, kombiniert sich `(G+)` $l \ge d + a - 1 + (h - d^2 + \sigma_w)$ mit dem Sternbudget zu
$$\delta + (d-2)u + \frac{d-4}{2}q + \sigma_w \le d - a + 1. \tag{P+ mit Schlupf}$$
Einsetzen von `(K-DG-Kette)` $\sigma_w \ge d - (d + u + q)/a$ kürzt $d$ heraus und ergibt den **Kneser-Profilfilter**:
$$\boxed{\quad \delta + \left(d - 2 - \frac{1}{a}\right)u + \left(\frac{d-4}{2} - \frac{1}{a}\right)q \le \frac{d}{a} - a + 1. \quad} \tag{K-P+}$$

#### 2.1.3 Massiv erweiterter Bereich für Stapleton + 2 (Beweisentwurf, ungeprüft)

**hergeleitet (relativ zum gegengelesenen S1-Eingang, über jedem Körper $K$).** Es gilt $R_K(\langle n, p, m \rangle) \ge (n + p)m + n$ in folgenden neuen Bereichen:

1. **Elementarer Zwischenschritt (nur `(KD)` bei $\Delta = 0$, ohne Mirandola–Zémor):** Alle $m \ge n \ge 5$ mit $\lfloor (n-1)/2 \rfloor + 2 \le p \le n$ (ein voller neuer Streifen in $p$, inklusive $n = 5, p = 4$ und $n = 6, p = 4$).
   *Beweisskizze:* Für gerades $d \ge 6, a = d/2 + 1$ bleibt nach S2 §5.1 nur `(Rand)` mit $\sigma_w = 0, l = d, j \ge d/2 + 1$, was sofort `(KD)` widerspricht. Für ungerades $d \ge 5, a = (d+1)/2$ ergibt `(P+ mit Schlupf)` mit $D = (d+1)/2$: bei $\sigma_w \ge 1$ folgt $\delta + \frac{d-4}{2}q \le (d-1)/2 < d/2$, Widerspruch zu `(Q-out)` wie in S2 §4.1; bei $\sigma_w = 0$ widerspricht $l \le d + 5$ dem Lemma `(KD)` (da $j \ge (d+3)/2 \Rightarrow d + (a-1)j \ge d + 8 > l$). Der Fall $d = 4, a = 3$ ($n = 5, p = 4, m \ge 5$) steht direkt in Punkt 2 unten.

2. **Gesamter Bereich $p \ge 4, n \ge 5$ (`(K-DG)`):** Für alle $p \ge 4$ ($a \ge 3$), $n \ge 5$ ($d \ge 4$) und alle
   $$m \ge m_0(n, p) := \max\!\left(n, \; \left\lfloor \frac{d + (d-1)\max\!\big(0, \lfloor d/a - a + 1 \rfloor\big)}{a} \right\rfloor + 1\right).$$
   Insbesondere gilt $m_0(n, p) = n$ (also **alle $m \ge n$**), sobald $n \le 2p^2 - 6p + 6$ (bei $p = 4$ dank Abrundung sogar für alle **$5 \le n \le 15$ und alle $m \ge n$**!).
   *Beweisentwurf:*
   - *Fall $d = 4, a = 3$ ($n = 5, p = 4, m \ge 5$):* Aus `(12+)` $8u + 3\delta + 2q \le 16$ und `(10)` folgt $l \le 11 < 12 = ad$. `(P+ mit Schlupf)` lautet $2u + \delta + \sigma_w \le 2$. Aus `(10)` folgt $u = 0$ und $\delta \ge 1$, also $(\delta, \sigma_w) \in \{(1, 1), (1, 0), (2, 0)\}$. Bei $(\delta, \sigma_w) = (1, 1)$ zwingt `(10)` $k = 7$, `(Q-out)` $q \ge 3$, also $w \ge q - 2 \ge 1$, was `(7)` $4 + q \ge 4 + 2(w+1) \ge 2q + 2$ ($q \le 2$) widerspricht. Bei $\sigma_w = 0$ folgt aus `(K-DG-Kette)` $l \ge 12$, Widerspruch zu $l \le 11$.
   - *Fall $d \ge 5, a \ge 3$:* Aus $6C - d(a+1) = (2a-1)d - 6a - 6 \ge 5d - 24 \ge 1$ folgt $u + q \le 5$, also $l \le d + 5 < 3d \le ad$. Damit gilt `(K-P+)`.
     - Ist $d < a(a-1)$ (insbesondere stets bei $d = 5, a \ge 3$), so ist die rechte Seite $\frac{d}{a} - a + 1 < 0$, während links alle drei Koeffizienten ($1$, $d - 2 - \frac{1}{a} > 0$, $\frac{d-4}{2} - \frac{1}{a} \ge \frac{1}{6} > 0$) positiv sind: **sofortiger Widerspruch ohne `(Q-out)`**.
     - Ist $d \ge a(a-1)$, so gilt automatisch $d \ge 6$. Wegen $d - 2 - \frac{1}{a} > \frac{d}{a} - a + 1$ erzwingt `(K-P+)` sofort $u = 0$. Dann gilt $\delta \le \lfloor d/a - a + 1 \rfloor$, also $k \le d + (d-1)\lfloor d/a - a + 1 \rfloor < am$ wegen $m \ge m_0(n,p)$, somit $s > 0$ und `(Q-out)` greift. Wegen $(d-1)(\frac{d-4}{2} - \frac{1}{a}) \ge 5 \cdot \frac{2}{3} = \frac{10}{3} > 1$ und $\frac{d}{a} - a + 1 \le \frac{d}{3} - 2 < \frac{d}{2}$ folgt
       $$k + l \le 2d + (d-1)\delta + q \le 2d + (d-1)\left(\frac{d}{a} - a + 1\right) < 2d + \frac{d(d-1)}{2} = Q_n - 1,$$
       Widerspruch zu `(Q-out)`. $\square$

3. **Bereich $p = 3, n \ge 7$ (`(K-DG)`):** Für alle $n \ge 7$ ($d \ge 6, a = 2$) und alle
   $$m \ge m_0(n, 3) := \left\lfloor \frac{d + (d-1)(\lfloor d/2 \rfloor - 1)}{2} \right\rfloor + 1$$
   (konkret: $n = 7 \Rightarrow m \ge 9$, $n = 8 \Rightarrow m \ge 10$, $n = 9 \Rightarrow m \ge 15$, $n = 10 \Rightarrow m \ge 17$, $n = 11 \Rightarrow m \ge 24$).
   *Beweisentwurf:* Für $d \ge 7$ gilt $6C - 3d = 3d - 18 \ge 3 > 0$, also $l \le d + 5 < 2d$; für $d = 6$ gibt `(12+)` $9u + 2\delta + 3q \le 18$ und `(10)` schließt $u = \delta = 0, q = 6$ aus, also $l \le 11 < 12 = 2d$. Damit gilt `(K-P+)` mit $a = 2$:
   $$\delta + \left(d - \frac{5}{2}\right)u + \frac{d - 5}{2}q \le \frac{d}{2} - 1.$$
   Wegen $d - \frac{5}{2} > \frac{d}{2} - 1$ folgt $u = 0$, also $\delta \le \lfloor d/2 \rfloor - 1$. Die Bedingung $m \ge m_0(n,3)$ erzwingt $2m > d + (d-1)(\lfloor d/2 \rfloor - 1) \ge k$, also $s > 0$. Wegen $(d-1)\frac{d-5}{2} \ge \frac{5}{2} > 1$ gibt `(K-P+)`
   $$k + l \le 2d + (d-1)\delta + q \le 2d + (d-1)\left(\frac{d}{2} - 1\right) = Q_n - d < Q_n - 1,$$
   Widerspruch zu `(Q-out)`. $\square$

4. **Einzelformat $n = p = 4, m = 5$ (also $R_K(\langle 4,4,5\rangle) \ge 44$ über jedem Körper $K$):**
   *Beweisentwurf:* Setze $d = a = 3, m = 5, e = 3$ ($r = 43, b = 15, Q_4 - 1 = 9$). Wegen $l \le m + e = 8 < 9 = ad$ gilt $w \le 2$. Aus `(12+)` $5u + 3\delta + \frac{1}{2}q \le 12$ folgt $k \le 3 + u + 2\delta \le 11$, also $s = 15 - k \ge 4 \ge 2$, sodass `(10)` ($k \ge 5$, also $\delta \ge 1$ bei $u = 0$) und `(Q-out)` gelten. Aus $h \ge 6 + 2u + \delta + \lceil q/2 \rceil$ folgt $w \ge -3 + 2u + \delta + \lceil q/2 \rceil + \sigma_w$, also $j = 5 + w \ge 2 + 2u + \delta + \lceil q/2 \rceil + \sigma_w \ge 2$ und
   $$(3 - \sigma_w + 2j) - l \ge 4 + \sigma_w + 3u + 2\delta + (2\lceil q/2 \rceil - q) \ge 4 > 0.$$
   Daher erzwingt `(K-DG)` wie oben $\sigma_w \ge 3 - l/3$. Wegen $l \le 8$ gilt stets $\sigma_w \ge 1$ (für $l \le 5$ sogar $\sigma_w \ge 2$). Wäre $w \le -1$, so müsste $2u + \delta + \lceil q/2 \rceil + \sigma_w \le 2$ gelten; mit $\sigma_w \ge 1$ erzwingt das $u = 0$ und $(\delta, q, \sigma_w) = (1, 0, 1)$, also $l = 3$, im Widerspruch zu $\sigma_w \ge 2$ (bzw. $\delta = 0$, im Widerspruch zu $k \ge 5$). Also gilt $w \ge 0$, und `(7)` liefert $l \ge 5 + 2w$, d. h. $l \in \{5, 6, 7, 8\}$ und $w \le \lfloor (l-5)/2 \rfloor$:
   - $l = 5 \Rightarrow w = 0, \sigma_w \ge 2 \Rightarrow 2u + \delta + \lceil q/2 \rceil \le 1$, unmöglich bei $u + q = 2$;
   - $l = 6 \Rightarrow w = 0, \sigma_w \ge 1 \Rightarrow 2u + \delta + \lceil q/2 \rceil \le 2$, unmöglich bei $u + q = 3$ und $k \ge 5$;
   - $l = 8 \Rightarrow w \le 1, \sigma_w \ge 1 \Rightarrow 2u + \delta + \lceil q/2 \rceil \le 3$, unmöglich bei $u + q = 5$ und $k \ge 5$;
   - $l = 7 \Rightarrow w \in \{0, 1\}, \sigma_w \ge 1$: Bei $w = 0$ unmöglich wie oben; bei $w = 1$ bleibt bei $u + q = 4$ und $k \ge 5$ **genau ein Profil**: $u = 0, \delta = 1, q = 4, l = 7, k = 5 = 2d - 1, h = 9, w = 1, s = 10$.
   Dieses Profil hat $\rho = 3, \delta = 1, k = 5 = 2d - 1, s \ge 2, q = 4$ und wird **wörtlich durch S1 §7.3** (Büschel-Normalform mit disjunkten Rang-2-Bildern von $C_2, C_3$ und Rückkehrkopplung `(11)`) ausgeschlossen. $\square$
   *(Derselbe Schluss liefert für $m = 4$ auch $R_K(\langle 4,4,4\rangle) \ge 36$, dort gilt nach Peng–Wu bereits 37.)*

*(Numerische Gegenprobe, hergeleitet: Vollständige Abzählung der rohen ganzzahligen Profile ohne `(W)`, `(P+)` oder `(K-P+)` bestätigt alle obigen Nullbereiche für $4 \le d \le 16$, $2 \le a \le d$ sowie exakt den Übergang $m_0 - 1 \to m_0$ bei $p = 3, 6 \le d \le 11$ und $p = 4, d \in \{15, 16\}$.)*

### 2.2 Ansatz II (gescheitert): Reste bei $n = p = 4$ ($m \ge 6$), $p = 3$ ($n \le 6$) und $s = 0$ über `(HK+)`/`(P-sub)`/`(Q-inner)`

**hergeleitet (vollständig abgelegt unter `versuche/V-NPM-kneser-rest-gross-j.md`).** Der zweite Ansatz versuchte, die nach `(K-DG)` verbleibende Restlücke – nämlich $n = p = 4$ für $m \ge 6$, $p = 3$ für $n \in \{4, 5, 6\}$ sowie die $s = 0$-Profile unterhalb $m_0(n,p)$ – durch die innere Rückkehrkopplung `(HK+)` + `(P-sub)` + `(Q-inner)` (S2 §5.2–5.3) und eine Verschärfung im Groß-$j$-Zweig $l \ge ad$ zu schließen.

**Befund „so geht es nicht“:**
1. **Scharfe geometrische Barriere $l = ad, w = d, B_* = 0$:** Im Groß-$j$-Zweig $w \ge d$ existiert ein explizites Gegenmodell für die gesamte Segre-/Kneser-Schnittfamilie: Wähle $j = m + d$ generische Rang-1-Funktionale $\tilde\ell_\nu \otimes \psi_\nu \in X^* \otimes Y^*$ (keine $d+1$ der $\tilde\ell_\nu$ haben eine gemeinsame Nullstelle, je $m$ der $\psi_\nu$ spannen $Y^*$ auf) und $R = \bigoplus_{\nu=1}^{m+d} \langle \tilde\ell_\nu \otimes \psi_\nu \rangle$. Dann gilt $\Delta = 0$, $B_* = 0$ ($l = ad$) und dennoch $\ker T(x) = \{0\}$ für **jedes** $x \in X_{\overline F} \setminus \{0\}$, also gilt (SN) über $\overline F$. Keine reine Verschärfung von `(DG)` oder `(K-DG)` aus $R^{\oplus a} \subseteq \operatorname{row} M$ und $\Delta$ kann daher $l \ge ad$ ausschließen. Genau in diesem Zweig liegen alle verbliebenen Profile bei $n = 6, p = 3$ ($w = 5 = d, l \in \{10, 11\}$) und bei $n = p = 4, m \ge 6$ ($l = 9 = ad, w \in \{2, 3\}$).
2. **`(HK+)` + `(P-sub)` + `(Q-inner)` lassen alle Restfälle offen:** Nach Zuschalten aller inneren Filter bleiben bei $n = p = 4, m = 6$ noch 12 Profile (bei $m = 10$: 13), bei $n = 6, p = 3$ unverändert 4–5 Profile, bei $n = 5, p = 3$ 94–155 Profile und bei $n = 4, p = 3$ 135–221 Profile. Bei den $s = 0$-Restprofilen unterhalb $m_0(n,p)$ (etwa $\langle 7,3,8\rangle$ mit $k = 16 = 2m$) sind `(Q-out)`, `(10)` und `(HK+)` sämtlich leer.

---

## 3. Gibt es mehr als +2?

### 3.1 Höhere Konstanten (+3 vs. +4) im neuen Werkzeugkasten

**hergeleitet (Stapleton + 3 in einer Teilfamilie, ungeprüft).** Setze $e = d + c$ ($c \ge 0$; $c = 0$ ist S+2, $c = 1$ ist **S+3**, d. h. $R_K(\langle n,p,m\rangle) \ge (n+p)m + n + 1$). Dann verschiebt sich das Sternbudget zu $w = h - d(d+c) + \sigma_w = h - d^2 - cd + \sigma_w$.
- Solange $m$ groß genug ist (grob $m \ge (c+1)d + O(1)$), bleibt $j = m + w$ groß genug für $l < d - \sigma_w + (a-1)j$, sodass **`(K-DG)` weiterhin $\sigma_w \ge d - l/a$ erzwingt**.
- Zusammen mit `(Q-out)` ($\delta + \frac{q}{d-1} \ge \frac{d}{2}$) folgt für $c = 1$:
  $$w \ge -d - \frac{d}{a} + \frac{d}{2} = -\frac{d}{2} - \frac{d}{a}.$$
  Für $a \ge 3$ ($p \ge 4$) ist das strikt größer als $-d$, sodass $w \ge 1 - d$ weiterhin gilt und **`(DG)` aktiv bleibt**!
- Einsetzen in `(P+ mit Schlupf)` bei $e = d + c$ liefert
  $$\delta + \left(d - 2 - \frac{1}{a}\right)u + \left(\frac{d-4}{2} - \frac{1}{a}\right)q \le \frac{d}{a} - a + 1 + cd.$$
  Für einen `(Q-out)`-Widerspruch braucht man $\frac{d}{a} - a + 1 + cd < \frac{d}{2}$, also
  $$a - \frac{d}{a} - 1 > \left(c - \frac{1}{2}\right)d.$$
  - **Bei $c = 1$ (Stapleton + 3):** Die Bedingung lautet $a - \frac{d}{a} - 1 > \frac{d}{2}$, was in optimaler Orientierung $a \le d$ ab **$d \ge 5$ ($n \ge 6$) für $p$ nahe $n$** erfüllt ist (insbesondere für $a = d$, also $n = p \ge 6$: rechte Seite $= 2 < d/2$!). Die ganzzahlige Profilabzählung mit `(DG)` + `(Q-out)` + `(K-DG)` bestätigt **0 verbleibende Profile** bei $e = d + 1$ u. a. für:
    - $n = p = 6$ ($d = a = 5$): alle $m \ge 8$ (also $R_K(\langle 6,6,m\rangle) \ge 12m + 7$, bei $m = 6, 7$ überleben $j = 0$-Profile);
    - $n = p = 7$ ($d = a = 6$, $m = 12$); $n = 8, p \in \{7, 8\}$ ($m = 14$); $n = 9, p \in \{8, 9\}$ ($m = 16$); $n = 10, p \in \{8, 9, 10\}$ ($m = 18$).
  - **Bei $c = 2$ (Stapleton + 4):** Die Bedingung $a - \frac{d}{a} - 1 > \frac{3}{2}d$ ist für $a \le d$ **stets unerfüllbar** ($a - d/a - 1 < d < \frac{3}{2}d$), und gleichzeitig fällt $w$ unter $-d$, sodass `(DG)` komplett abschaltet. In der Abzählung bei $a = d, m = 3d$ überleben hunderte bis über tausend Profile ($d = 4$: 1648, $d = 5$: 661, $d = 6$: 664, $d = 9$: 1201).

**Zwischenbefund (hergeleitet):** Mit den bisherigen Einzelschnitt-Werkzeugen plus `(K-DG)` wächst die Konstante in einer unendlichen Teilfamilie tatsächlich noch bis **Stapleton + 3** ($(n+p)m + n + 1$), stößt aber bei **Stapleton + 4** an eine harte strukturelle Mauer.

### 3.2 Steigung über n + p hinaus?

**hergeleitet (methodische Grenze) / übernommen (S1 §9).**
- **Über beliebigem Körper $K$ (körperuniform):** Mit reinen Einzelschnitt-Argumenten vom Typ `(DG)` + `(Q-out)` + `(K-DG)` ist eine Steigung $> n + p$ **nicht** erreichbar. Bei $e = \varepsilon m$ ($\varepsilon > 0$) wächst $de = d\varepsilon m$ linear in $m$, sodass $w \approx h - d\varepsilon m \to -\infty$ fällt; `(DG)` wird leer, und `(K-DG)` liefert höchstens $\sigma_w \ge d - l/a \le d$, was $O(1)$ gegenüber $d\varepsilon m$ ist. Dies spiegelt exakt das lokale Auswertungsmodell bei $\langle 4,2,m\rangle$ (`erkundung/werkzeugregister.md` §C), das alle Einzelschnitt-Bedingungen bis $e = O(m^{2/3})$ erfüllt. Eine körperunabhängige Steigung $> n + p$ erfordert ein **Mehrschnitt-Bewegungsmaß** (analog zu `(ZW)` in $\langle 4,2,m\rangle$), das die Variation von $R_z$ in $z_1, \dots, z_a$ koppelt – bislang für $p \ge 3$ nicht ausgearbeitet.
- **Über festem endlichen Körper $\mathbb F_q$:** Hier übersteigt die Produktmethode in S1 §9 `(F+)` (ungeprüft) bereits die Steigung $n + p$ für alle $n \ge 4, p \ge 3$, allerdings mit feldabhängiger Konstante (z. B. $\lceil(7 + 1/14)m\rceil$ für $\langle 4,3,m\rangle$ über $\mathbb F_2$).

### 3.3 Abgleich mit bekannten Obergrenzen (Lille-Katalog und Flip-Graph-Funde)

**übernommen (Quellen: Lille-Katalog `sedoglavic/fmm_digest/fmm_sota.json`, Stand 15.12.2026 23:10 UTC, Quelle [fmm.univ-lille.fr](https://fmm.univ-lille.fr/); Perminov 2026, *Meta Flip Graph meets Serendipitous Product*, [arXiv:2606.02480](https://arxiv.org/pdf/2606.02480); Kauers–Wood 2025, [arXiv:2510.19787](https://arxiv.org/pdf/2510.19787)).**

| Formatfamilie $\langle p, n, m \rangle$ | S+2-Formel $(n+p)m + n$ | Konkrete Lille-/Flip-Graph-Obergrenzen (S+2 in Klammern) | Kleinste bekannte Katalogsteigung $R/m$ (für $m \le 32$) | Abstand zu Steigung $n+p$ |
|---|---|---|---|---:|
| $\langle 3,3,m\rangle$ ($n=3$!) | $6m + 3$ *(außerhalb $n \ge 4$)* | $m=3$: 23 (21); $m=4$: 29 (27); $m=6$: **40** (39) | $40/6 = 6{,}667$ (Smirnov 2013) | $+0{,}667$ |
| $\langle 3,4,m\rangle$ | $7m + 4$ | $m=4$: 38 (32); $m=5$: 47 (39); $m=6$: 54 (46) | $54/6 = 9{,}000$ | $+2{,}000$ |
| $\langle 3,5,m\rangle$ | $8m + 5$ | $m=5$: 58 (45); $m=6$: 68 (53); $m=8$: 90 (69) | $90/8 = 11{,}250$ | $+3{,}250$ |
| $\langle 3,6,m\rangle$ | $9m + 6$ | $m=6$: 80 (60); $m=7$: 94 (69); $m=9$: 120 (87) | $80/6 = 13{,}333$ | $+4{,}333$ |
| $\langle 4,4,m\rangle$ | $8m + 4$ | $m=4$: 48 (36; $\mathbb F_2$: 47); $m=5$: **60**\* / 61 (44); $m=8$: 95 (68) | $115/10 = 11{,}500$ | $+3{,}500$ |
| $\langle 4,5,m\rangle$ | $9m + 5$ | $m=5$: **73**\* / 76 (50); $m=6$: 90 (59); $m=8$: 118 (77) | $174/12 = 14{,}500$ | $+5{,}500$ |
| $\langle 5,5,m\rangle$ | $10m + 5$ | $m=5$: 93 (55); $m=6$: 110 (65); $m=8$: 144 (85) | $204/12 = 17{,}000$ | $+7{,}000$ |
| $\langle 6,6,m\rangle$ | $12m + 6$ (S+3: $12m+7$) | $m=6$: 153 (78); $m=8$: 203 (102; S+3: 103) | $280/12 = 23{,}333$ | $+11{,}333$ |

*(\* Perminov 2026, [arXiv:2606.02480](https://arxiv.org/pdf/2606.02480), verbessert Lille für $\langle 4,4,5\rangle$ auf $60$ und $\langle 4,5,5\rangle$ auf $73$.)*

**Befund (hergeleitet):**
- Im gesamten Bereich $n \ge 4, p \ge 3$ sprechen die bekannten Obergrenzen **nicht** gegen höhere Konstanten oder gegen eine echte Steigung $> n + p$. Im Gegenteil klafft selbst bei den kleinsten Formaten eine breite Lücke (bei $\langle 3,4,m\rangle$ mindestens $+2m$, bei $\langle 4,4,m\rangle$ mindestens $+3{,}5m$, bei $\langle 5,5,m\rangle$ mindestens $+7m$, bei $\langle 6,6,m\rangle$ über $+11m$).
- Nur bei $n = p = 3$ ($\langle 3,3,6\rangle \le 40$) ist der Abstand zu $6m + 3 = 39$ so eng, dass dort über alle Körper keine additive Konstante $\ge 5$ über $6m$ möglich ist (wohl aber noch Steigung bis $20/3$).

---

## 4. Literatur seit Stapleton und Neuheitslage von (n+p)m + n

### 4.1 Literatur seit Stapleton (1.12.2026 bis 16.12.2026)

**übernommen / recherchiert am 16.12.2026** (Websuche, GitHub-API, arXiv, Hexagon, Palomar; nur direkt aufgefundene Quellen mit Link):

| Datum | Quelle | Inhalt und Relevanz für allgemeine $\langle n,p,m\rangle$-Untergrenzen ($p \ge 3$) |
|---|---|---|
| 1.12.2026 | M. D. Stapleton, *Universal Arbitrary-Field Matrix Multiplication Tensor Rank Lower Bounds* (Paper 68), [Interplane](https://interplane.io/drakestapleton/paper68-matmul-universal-lb), [Zenodo 24732045](https://zenodo.org/records/24732045) | Beansprucht $R_K(\langle 3,3,m\rangle) \ge 6m+1$ und $R_K(\langle n,p,m\rangle) \ge (n+p)m + n - 2$ ($n \ge 4, p \ge 3, (p-1)m \ge n-1$). Intern nicht reproduzierbar gebaut (`erkundung/literatur/begleitchat-pruefung-stapleton-24732045.md`). |
| 1.12.2026 | M. D. Stapleton, Paper 102, [Interplane](https://interplane.io/drakestapleton/paper102-matmul-tensor-rank-and-lower-bound-breakthrough) | Vergleich zu Paper 68 / Koszul / Bläser und Flip-Graph-Konstruktionen; keine stärkere allgemeine Schranke auf Niveau $(n+p)m + n$ nachgewiesen. |
| 4./5.12.2026 | P. Wu, Q. Peng, *Lower bounds of 32 and 39 for binary matrix multiplication*, [Hexagon 2612.00461v1](https://hexagonmath.org/2612.00461v1), [GitHub v1.1.0](https://github.com/zxcipo753/binary-matmul-lower-bounds/tree/v1.1.0) | Nur über $\mathbb F_2$ (und $\mathbb Z$), nur Festformate: $R_{\mathbb F_2}(344) \ge 32$, $R_{\mathbb F_2}(444) \ge 39$. Mit Substitution folgt $R_{\mathbb F_2}(445) \ge 43$ – unser `(K-DG)`+S1-§7.3-Entwurf $R_K(445) \ge 44$ liegt darüber und gilt über jedem Körper. |
| 6.12.2026 | S. Fan et al., *Exact Rank of the One-Layer Boundary of Matrix Multiplication*, [arXiv:2612.09548v1](https://arxiv.org/html/2612.09548v1) | Exakter Tensorrang der einschichtigen Randdifferenz $\langle a+1,b+1,c+1\rangle - \langle a,b,c\rangle$ über jedem Körper ($ab+bc+ca+\max(a+b,b+c,c+a)+1$). Keine allgemeine Untergrenze für das volle Matrixprodukt $\langle n,p,m\rangle$. |
| 8./9.12.2026 | Q. Peng, P. Wu, *All-field lower bounds for three small matrix multiplication tensors*, [GitHub](https://github.com/zxcipo753/all-field-matmul-lower-bounds) (Commit `46e9f51` v1.0.0 vom 8.12.2026, geprüft via GitHub-API: keine neueren Commits bis 16.12.2026) | Über jedem Körper $K$: $R_K(334) \ge 26$, $R_K(344) \ge 32$, $R_K(444) \ge 37$. Drei kleine Festformate, keine allgemeine Formel für $\langle n,p,m\rangle$. Mit Substitution ergeben sich für $\langle 4,4,5\rangle$ nur 41, für $\langle 4,5,5\rangle$ nur 45 (weit unter 44 bzw. 50). |
| 10.12.2026 | Eriksson, [AIRR ARR-2026-2RB6E9VZMG86RT9Z](https://airr.science/papers/ARR-2026-2RB6E9VZMG86RT9Z/versions/v1/) *(übernommen aus `chatgpt-literaturwache-stapleton-plus-eins.md` §5)* | Betrifft $\langle 3,2,m\rangle$ (innere Dimension 2, $\operatorname{char} \ne 2$), keine $p \ge 3$-Familie. |
| 10.12.2026 | Palomar-Eintrag dieses Projekts, [PALOMAR-2026-12-10-000009](https://palomar-registry.org/entry?id=PALOMAR-2026-12-10-000009&version=1) | Betrifft $\langle 3,2,m\rangle$ (innere Dimension 2). |
| 12.12.2026 | I. Rudich, L.-M. Rousseau, *Optimal $3\times 3$ Matrix Multiplication over $\mathbb Z$*, [arXiv:2612.19539v1](https://arxiv.org/html/2612.19539v1) | Formalisierte Untergrenzen 22 und 23 für $\langle 3,3,3\rangle$ über $\mathbb F_2$ bzw. $\mathbb Z$. Festes Kleinformat, keine allgemeine $\langle n,p,m\rangle$-Schranke. |

*(Hinweis: Die im November/Dezember 2026 diskutierten Exponenten-Preprints – etwa OpenAI zu $\omega = 9/4$ oder [LeanMMBound auf Palomar](https://palomar-registry.org/subject?kind=msc&code=15A69) mit $\omega < 2{,}3710449$ – betreffen den asymptotischen Exponenten $\omega$, keine expliziten unteren Schranken für den exakten Rang kleiner/rechteckiger Formate.)*

**Befund (offen, kein Neuheitszertifikat):** Seit Stapleton (1.12.2026) wurde **keine** neue allgemeine Untergrenze für $\langle n,p,m\rangle$ ($p \ge 3$) auf oder über $(n+p)m + n - 1$ gefunden.

### 4.2 Ist (n+p)m + n in der Teilfamilie schon bekannt?

**hergeleitet (Vergleich mit klassischer Literatur; Quellen übernommen aus `chatgpt-literaturwache-stapleton-plus-eins.md` §2 und `opus-gegenlesung-stapleton-plus-zwei.md` §7, direkt verifiziert an den Formeln):**

Die Antwort ist **zweigeteilt** (in optimaler Orientierung $p \le n \le m$):

1. **Bereits übertroffen / bekannt im (fast-)quadratischen Bereich für großes $n$:**
   - **M. Bläser (FOCS 1999, alle Körper $K$, [DBLP](https://dblp.org/rec/conf/focs/Blaser99.html)):** $R_K(\langle n,n,n\rangle) \ge \lceil \frac{5}{2}n^2 - 3n \rceil$.
     - Auf dem Quadrat $m = n$ ergibt sich gegenüber $2n^2 + n$: bei $n = 8$ Gleichstand ($136 = 136$), ab **$n \ge 9$ strikter Sieg von Bläser** (z. B. $n = 9$: $176 > 171$; $n = 10$: $220 > 210$).
     - Durch elementare Substitution (Sub) liefert dies $R_K(\langle n,n,m\rangle) \ge \lceil \frac{5}{2}n^2 - 3n \rceil + (m-n)n = \lceil \frac{3}{2}n^2 + nm - 3n \rceil$, was $2nm + n$ strikt schlägt für **$m < \frac{3}{2}n - 4$** (erster nichtquadratischer Sieg bei $\langle 11,11,12\rangle$: $281 > 275$; Gleichstand bei $\langle 10,10,11\rangle$: $230 = 230$).
   - **J. M. Landsberg (SIAM J. Comput. 2014, [arXiv:1206.1530](https://arxiv.org/pdf/1206.1530), nur über $\mathbb C$ / Charakteristik 0):** Theorem 1.1 gibt mit $k = 1$ die Schranke $R_{\mathbb C}(\langle n,n,m\rangle) \ge \lceil \frac{3}{2}nm + n^2 - 3n \rceil$, die $2nm + n$ strikt schlägt für **$n \ge 9$ und $n \le m < 2n - 8$** (z. B. $\langle 10,10,11\rangle$: $235 > 230$; bei $\langle 9,9,10\rangle$ Gleichstand $189 = 189$). Für festes $n$ und wachsendes $m$ bleibt jede feste Landsberg-Schranke jedoch bei Steigung $\frac{2k+1}{k+1}n < 2n$, fällt also ab $m \ge 2n - 8$ unter $2nm + n$.
   - **A. Massarenti, E. Raviolo ([arXiv:1211.6320](https://arxiv.org/abs/1211.6320), nur über $\mathbb C$ / Char. 0):** Nur quadratische Formate $\langle n,n,n\rangle$ (asymptotisch $3n^2 - o(n^2)$).
2. **Kein bekannter Vorläufer im Hauptbereich von S+2 (und unserer `(K-DG)`-Erweiterung):**
   - **Rechteckige Bläser-Schranken** ([B1, Comp. Compl. 1999](https://doi.org/10.1007/s000370050028): $(n+p)m + n + p - m - 3$; [B3, J. Complexity 2003](https://www.sciencedirect.com/science/article/pii/S0885064X02000079): $2nm + 2n - m - 2$) erreichen $(n+p)m + n$ **niemals** (Abstand mindestens $m - p + 3 \ge 3$ bzw. $m - n + 2 \ge 2$).
   - **Yang 2026 ([arXiv:2609.14393](https://arxiv.org/abs/2609.14393)) + Substitution** liefert nur $(n+p)m + n - 3$ (Abstand $3$).
   - Daher wurde im gesamten **echt rechteckigen Bereich $p < n \le m$** (z. B. $\langle 5,4,m\rangle, \langle 6,4,m\rangle, \langle 6,5,m\rangle, \langle 7,4,m\rangle, \langle 7,5,m\rangle, \langle 7,3,m\rangle$ ab $m \ge 9$), im Bereich **$n = p \in \{5, 6, 7\}$ ($m \ge n$)** und **$n = p = 8$ ($m \ge 9$)**, im Bereich **$n = p \ge 9$ mit $m \ge 2n - 8$** (über beliebiger Charakteristik sogar ab $m \ge \frac{3}{2}n - 4$) sowie für das Einzelformat **$\langle 4,4,5\rangle \ge 44$** keine frühere allgemeine Schranke auf Niveau $(n+p)m + n$ gefunden.
   - **Offener Vorbehalt (übernommen):** A. A. Nazarov (2023, *Moscow Univ. Comput. Math. Cybern.* 47(4), 218–231, [Abstract](https://www.pleiades.online/cgi-perl/search.pl?name=cmatcmgu&number=4&page=218&type=abstract&year=23)) zu allgemeinen Untergrenzen über endlichen Körpern bleibt mangels zugänglichem Volltext ein offener Prüfposten für endliche Körper.

---

## 5. Urteil und lohnendster nächster Auftrag

### 5.1 Gesamturteil zum Potential

**vermutet / hergeleitet (differenziert nach Zielhöhe):**

| Zielrichtung | Potential | Begründung |
|---|---|---|
| **Stapleton + 2 deutlich über die bisherige Teilfamilie hinaus ausdehnen** (via `(KD)` / `(K-DG)`) | **hoch** | Der Beweisentwurf in §2.1 ist kurz (knapp eine Seite), charakteristikfrei und dehnt $(n+p)m + n$ von $p \ge \lfloor(n-1)/2\rfloor + 3$ auf praktisch den gesamten Bereich $p \ge 4, n \ge 5$ (ab $m \ge m_0$, bei $p = 4$ für alle $5 \le n \le 15, m \ge n$), auf $p = 3, n \ge 7$ (ab $m \ge m_0$) sowie auf $\langle 4,4,5\rangle \ge 44$ aus. Die einzige neue externe Zutat (Mirandola–Zémor Thm. 3.3) ist im Repo bereits etabliert und hat einen 2-seitigen elementaren Beweis; selbst ohne sie liefert `(KD)` bereits einen vollen neuen Streifen in $p$. |
| **Stapleton + 3 in einer Teilfamilie** (z. B. $n = p \ge 6$ ab $m \ge 2n$) | **mittel bis hoch** | Fällt aus genau demselben Werkzeug `(DG)` + `(Q-out)` + `(K-DG)` heraus (§3.1), verlangt aber $m \ge 2n$ (und steht für $m < 2n - 8$ über $\mathbb C$ bzw. $m < \frac{3}{2}n - 4$ in Konkurrenz zu Landsberg/Bläser; bei $m \ge 2n$ und bei $n \in \{6, 7, 8\}$ dagegen neu). |
| **Vollständiges Schließen von $p = 3, n \in \{4, 5, 6\}$ und $n = p = 4, m \ge 6$** | **gering bis mittel** | Strukturelle Barriere $l \ge ad$ (§2.2, `versuche/V-NPM-kneser-rest-gross-j.md`): keine reine Segre-/Kneser-Technik greift dort; man braucht ein neues Strukturargument für den Zweig $B_* = 0$ bzw. $q \ge (a-1)d$ (Verallgemeinerung von S1 §7 auf $\delta \ge 2$). |
| **Stapleton + 4 oder körperunabhängige Steigung $> n + p$** | **gering** (auf dieser Linie) | Scheitert strukturell am Abschalten von `(DG)` bei $w \le -d$ und am Einzelschnitt-Horizont (§3.1–3.2). Erfordert eine echte Mehrschnitt-Bewegungstheorie (Analog zu `(ZW)` in $\langle 4,2,m\rangle$), nicht eine Verfeinerung von `(DG)`/`(Q-out)`. |

**Gesamturteil (ein Wort gemäß Auftrag):** **hoch** (für ein klares, weit über S2 hinausgehendes Ergebnis auf der `(K-DG)`-Linie: breite Ausdehnung von Stapleton + 2 inkl. $p = 4$, $p = 3$ ab $n \ge 7$ und $\langle 4,4,5\rangle \ge 44$, sowie Stapleton + 3 in einer unendlichen Teilfamilie).

### 5.2 Lohnendster nächster Auftrag

**Empfehlung (vermutet):** **Unabhängige Gegenlesung von Lemma `(K-DG)` und den darauf aufbauenden Sätzen in §2.1 und §3.1** (in einem klar abgegrenzten Prüfauftrag):
1. Prüfung des Beweises von `(K-DG)` (Stabilizer-Zerlegung, Kneser-Anwendung Mirandola–Zémor Thm. 3.3, Verschwindungsräume $K_\nu$, Segre-Inzidenz, greedy Blockauswahl in Fall 2).
2. Prüfung der elementaren Variante `(KD)` ($\Delta = 0$) als eigenständige, völlig bibliotheksfreie Alternative für den Streifen $p \ge \lfloor(n-1)/2\rfloor + 2$ (relevant für eine spätere Lean-Formalisierung, weil `(KD)` nicht einmal den Kneser-Satz in Lean braucht!).
3. Prüfung der konkreten Fallrechnungen:
   - $p \ge 4, n \ge 5, m \ge m_0(n,p)$ (insbesondere $5 \le n \le 15, p = 4, m \ge n$);
   - $p = 3, n \ge 7, m \ge m_0(n,3)$ (insbesondere $\langle 7,3,m\rangle \ge 10m + 7$ für $m \ge 9$);
   - Einzelformat $R_K(\langle 4,4,5\rangle) \ge 44$ (Kombination `(K-DG)` + S1 §7.3 – besonders attraktiv als potenziell neuer Bestwert über jedem Körper, sogar über $\mathbb F_2$);
   - Stapleton + 3 für $n = p \ge 6$ ab $m \ge 2n$ (insbesondere $\langle 6,6,m\rangle \ge 12m + 7$ für $m \ge 8$).
4. Parallel (kleiner Recherche-Posten): Volltextbeschaffung bzw. Klärung von Nazarov (2023) für endliche Körper, bevor für $\langle 4,4,5\rangle \ge 44$ über $\mathbb F_2$ ein Neuheitsanspruch erhoben wird.

### 5.3 Vorschlag für Einträge im Werkzeugregister (nur zur Ablage durch den Begleitchat)

*(Hinweis: `erkundung/werkzeugregister.md` wurde gemäß Auftragsregel nicht geändert.)*

| Werkzeug | Herkunft | Gegenstück bei kleinster Dimension $\ge 3$ | Bruchstelle | Marke | Quelle |
|---|---|---|---|---|---|
| Konstanter Dualraum `(KD)` ($\Delta = 0$, Eigenraumzerlegung + Segre) | neu, hier | $l \ge \min(ad, d + (a-1)j)$ bei $\Delta = 0, w < d$; erweitert S+2 um vollen Streifen auf $p \ge \lfloor(n-1)/2\rfloor + 2$ ($m \ge n \ge 5$) | greift nicht bei $\Delta \ge 1$ oder $l \ge ad$ | nur Prosa; an `verfahren/`- und Strassen-Zerlegungen numerisch getestet | `erkundung/format-npm/antigravity-stapleton-potential.md` §2.1 |
| Kneser-Blockzerlegung + Segre-Inzidenz `(K-DG)` | `(BLOCK)` aus $\langle 4,2,10\rangle$ + `(DG)` | $l \ge \min(a(d-\Delta), d-\Delta+(a-1)j)$ für $w < d-\Delta$; erzwingt $\sigma_w \ge d - l/a$; erweitert S+2 auf $p \ge 4, n \ge 5$ ($m \ge m_0$), $p = 3, n \ge 7$ ($m \ge m_0$), $\langle 4,4,5\rangle \ge 44$ sowie S+3 bei $n = p \ge 6$ ($m \ge 2n$) | scharfe geometrische Barriere bei $l \ge ad$ ($w \ge d, B_* = 0$; Gegenmodell in `versuche/V-NPM-kneser-rest-gross-j.md`); kein Ausschluss bei $s = 0$ oder $e \ge d + 2$ | nur Prosa; Mirandola–Zémor Thm. 3.3 am PDF geprüft; Rohprofil-Abzählung bestätigt | `erkundung/format-npm/antigravity-stapleton-potential.md` §§2.1, 3.1 |
