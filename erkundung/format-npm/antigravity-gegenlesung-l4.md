Außerhalb der Stufen, ungeprüft, kein Status.

| Punkt | Gegenstand in `opus-ch-luecken.md` | Urteil |
|---|---|---|
| 1 | `(CH-w)` und `(CH*)` in §1 sowie Zeile für $d = 5, a = 2$: $\delta + \sigma_w + 3u + q \le 5$ | **trägt** |
| 2 | Anwendbarkeit der Kneser-Kette $2\sigma_w \ge 10 - l$ bei $d = 5, a = 2$ und $m \ge 6$ (§3, Schritt 2) | **trägt** |
| 3 | Schritte 3 bis 6 in §3 (Ausschluss aller Profile für jedes $m \ge 6$, einschl. $s > 0$ und $s = 0$) | **trägt** (relativ zu Punkten 1 und 2 sowie S1 (1), (2), (4), (7), (10) und S2 `(Q-out)`) |

# Gegenlesung Lücke L4 (`⟨6, 3, m⟩ ≥ 9m + 6`) in `opus-ch-luecken.md` §§1 und 3

**übernommen (Auftrag und Lesestand).** Leser: Antigravity (Gemini 4 Neon). Lesestand: `main` bei Commit `fb04be214ba7461533fb62d3631aaf87c83361a1` (`fb04be2`, Merge von PR #1500). Auftrag: `erkundung/format-npm/auftrag-antigravity-lesung-l4.md`. Gelesene Repo-Dateien: `CLAUDE.md`, `erkundung/format-npm/auftrag-antigravity-lesung-l4.md`, `erkundung/format-npm/opus-ch-luecken.md` (§§1 und 3) sowie als gegebene Grundlage nach Bedarf `erkundung/format-npm/chatgpt-stapleton-plus-eins.md` (**S1**: (1), (2), (4), (7), (10), (S+1)), `erkundung/format-npm/chatgpt-stapleton-plus-zwei.md` (**S2**: `(Q-out)`), `erkundung/format-npm/antigravity-stapleton-potential.md` (§2.1.1–§2.1.2: `(K-DG)` und `(K-DG-Kette)`) und `erkundung/format-npm/fable-delta-positiv.md` (§7: `(CH)`). Keine andere Gegenlesung dieses Gegenstands gelesen, keine gesperrten Dateien (`STATUS.md`, `LOG.md`, `pruefvermerke/`, `archiv/`), keine Fremdmodelle, keine Subagenten.

---

## Punkt 1: `(CH-w)` und `(CH*)` in §1 sowie Zeile für $d = 5, a = 2$

**Urteil: trägt.**

**übernommen (Fable §7, S1 §§3–4, S2 §2.1).** In der S1-Normalform zu $\langle n, p, m \rangle$ mit $d = n - 1$, $a = p - 1$, $b = am$, $r = (n + p)m + d$ ($e = d$), $\rho = d + u$, $l = \rho + q = d + u + q$, $w = j - m$, $\sigma_w = w - (h - d^2) \ge 0$ (S1 (4)) und $B_* = b + l - aj = l - aw$ gilt nach Fable §7 für $m \ge d$, jede Länge und jeden Körper:
\[
(a - 1) B_* \ge a d - \rho. \tag{CH}
\]
Für $d = 5, a = 2$ und $m \ge 6$ sind $m \ge d$ und $a \ge 2$ erfüllt.

**hergeleitet (Äquivalenz `(CH)` $\iff$ `(CH-w)`).** Einsetzen von $B_* = d + u + q - aw$ und $\rho = d + u$ in `(CH)` ergibt:
\[
(a - 1)(d + u + q - aw) \ge a d - (d + u) = (a - 1) d - u.
\]
Ausmultiplizieren links und Subtraktion von $(a - 1) d$ auf beiden Seiten liefern
\[
(a - 1) u + (a - 1) q - a(a - 1) w \ge -u \iff a(a - 1) w \le a u + (a - 1) q. \tag{CH-w}
\]
Alle Umformungsschritte sind exakte Äquivalenzen.

**hergeleitet (Herleitung von `(CH*)`).** Das Sternbudget S1 (2) lautet $h \ge (d - 1)\rho + \delta + \frac{d - 2}{2} q$. Mit $\rho = d + u$ ist $(d - 1)\rho = d^2 - d + (d - 1) u$, sodass S1 (4) ($w = h - d^2 + \sigma_w$) ergibt:
\[
w \ge -d + (d - 1) u + \delta + \frac{d - 2}{2} q + \sigma_w.
\]
Wegen $a \ge 2$ ist $a(a - 1) > 0$; Division von `(CH-w)` durch $a(a - 1)$ gibt
\[
w \le \frac{1}{a - 1} u + \frac{1}{a} q.
\]
Verknüpfung der unteren und oberen Schranke für $w$ und Umstellen nach $d$ liefert
\[
\delta + \sigma_w + \left(d - 1 - \frac{1}{a - 1}\right) u + \left(\frac{d - 2}{2} - \frac{1}{a}\right) q \le d. \tag{CH*}
\]
Dies stimmt zeichengenau mit §1 überein. *(Präzisierung ohne Lücke: In der vorangestellten Zusammenfassung von `opus-ch-luecken.md` heißt es knapp, `(CH)` und Stern seien „gleichwertig“ zu `(CH*)`; tatsächlich ist `(CH*)` die Elimination von $h$ und $w$ und damit eine Folgerung, was §1 korrekt als „ergibt sich“ formuliert und §3 Schritt 6 auch berücksichtigt, indem dort für die Ganzzahligkeit von $h$ und $w$ auf Stern und `(CH-w)` zurückgegriffen wird.)*

**hergeleitet (Zeile für $d = 5, a = 2$).** Einsetzen von $d = 5, a = 2$ in `(CH*)` gibt:
- Koeffizient von $u$: $5 - 1 - \frac{1}{2 - 1} = 3$;
- Koeffizient von $q$: $\frac{5 - 2}{2} - \frac{1}{2} = \frac{3}{2} - \frac{1}{2} = 1$;
- rechte Seite: $d = 5$.

Direkte Gegenprobe ohne die allgemeine Formel: Für $d = 5, a = 2$ lautet `(CH-w)` $2w \le 2u + q$ und Stern + S1 (4) $w \ge -5 + 4u + \delta + \frac{3}{2} q + \sigma_w$. Verdoppeln und Kombinieren ergibt $-10 + 8u + 2\delta + 3q + 2\sigma_w \le 2u + q \iff 2\delta + 2\sigma_w + 6u + 2q \le 10$, also exakt
\[
\delta + \sigma_w + 3u + q \le 5.
\]

---

## Punkt 2: Anwendbarkeit der Kneser-Kette in §3, Schritt 2

**Urteil: trägt.**

**übernommen (Antigravity §2.1.2).** Die Kneser-Kette `(K-DG-Kette)` besagt: Für $e = d$, $d \ge 4$, $a \ge 2$ und $m \ge d + 1$ gilt stets
\[
\sigma_w = w - (h - d^2) \ge d - \frac{l}{a}.
\]

**hergeleitet (Prüfung aller Voraussetzungen und der Formel bei $d = 5, a = 2, m \ge 6$).** In §3 liegen vor:
- $n = 6 \implies d = 5 \ge 4$;
- $p = 3 \implies a = 2 \ge 2$;
- getestete Länge $r = 9m + 5 = (6 + 3)m + 5 \implies e = 5 = d$;
- $m \ge 6 = d + 1$ (sowie die S1-Grundbedingungen $n \ge 4$, $p \ge 3$, $m \ge 4$, $am = 2m \ge 12 \ge 5 = d$).

Damit sind sämtliche Voraussetzungen von `(K-DG-Kette)` erfüllt. Multiplikation von $\sigma_w \ge 5 - l/2$ mit $2$ ergibt mit $l = \rho + q = 5 + u + q$:
\[
2\sigma_w \ge 10 - l = 5 - u - q.
\]

**hergeleitet (Gegenprobe der internen Ableitung aus `(K-DG)` für $d = 5, a = 2, m \ge 6$).** Zur Absicherung gegen verdeckte Randbedingungen (insbesondere den späteren Fall $s = 0$ in Schritt 6): Angenommen $2\sigma_w < 10 - l$, also $\sigma_w < 5 - l/2$.
1. Wegen $l = 5 + u + q \ge 5$ gilt $\sigma_w < 5/2$; als nichtnegative ganze Zahl (S1 (4)) erfüllt $\sigma_w$ somit $0 \le \sigma_w \le 2 \le 4 = d - 1$.
2. Aus $B_* = l - 2w \ge 0$ (S1 §4.3) folgt $w \le l/2 < 5 - \sigma_w = d - \sigma_w$.
3. Aus Stern S1 (2) und $m \ge 6$ folgt $j = m + w \ge 6 + (-5 + 4u + \delta + \frac{3}{2}q + \sigma_w) = 1 + 4u + \delta + \frac{3}{2}q + \sigma_w \ge 1$.
4. Für den zweiten Term in `(K-DG)` gilt
   \[
   \big(d - \sigma_w + (a - 1) j\big) - l = (5 - \sigma_w + j) - (5 + u + q) \ge 1 + 3u + \delta + \frac{1}{2} q \ge 1 > 0.
   \]
Beide Terme von `(K-DG)` liegen also strikt über $l$, im Widerspruch zu `(K-DG)`. Weder `(K-DG)` noch `(K-DG-Kette)` setzen $s > 0$ oder $l < ad$ voraus (für $l \ge 10$ ist $2\sigma_w \ge 0 \ge 10 - l$ zudem trivial). Die Kette ist daher bei $d = 5, a = 2$ für alle $m \ge 6$ in beiden Zweigen ($s > 0$ und $s = 0$) uneingeschränkt anwendbar.

---

## Punkt 3: Schritte 3 bis 6 in §3 (Ausschluss aller Profile für jedes $m \ge 6$)

**Urteil: trägt (relativ zu Punkten 1 und 2 sowie S1 (1), (2), (4), (7), (10) und S2 `(Q-out)`).**

**hergeleitet (Schritt 3).** Das Doppelte von Schritt 1 lautet $2\delta + 2\sigma_w + 6u + 2q \le 10$. Einsetzen von $2\sigma_w \ge 5 - u - q$ aus Schritt 2 liefert
\[
2\delta + (5 - u - q) + 6u + 2q \le 10 \iff 2\delta + 5u + q \le 5.
\]
Da $u = \rho - 5 \ge 0$ (S1 (1)), $\delta \ge 0$ und $q = l - \rho \ge 0$ nichtnegative ganze Zahlen sind, erzwingt $5u \le 5$ sofort $u \in \{0, 1\}$, und für $u = 1$ bleibt $2\delta + q \le 0$, also $\delta = q = 0$.

**hergeleitet (Schritt 4).** Angenommen $\delta = 0$. Nach S1 (1) gilt $\rho \le k \le \rho + (d - 1)\delta = \rho$, also $k = \rho = 5 + u \le 6$. Wegen $m \ge 6$ folgt $s = 2m - k \ge 12 - 6 = 6 \ge 2$. S1 (10) (Voraussetzung allein $s \ge 2$, charakteristikfrei über jedem Körper) verlangt $k \ge 2d - 1 = 9$, im Widerspruch zu $k \le 6$. Daher muss $\delta \ge 1$ gelten. Zusammen mit Schritt 3 schließt das $u = 1$ aus; es folgen $u = 0$, $\rho = 5$ und $2\delta + q \le 5$. Wegen $\delta \ge 1$ und $q \ge 0$ verbleiben genau $\delta \in \{1, 2\}$ und $q \le 5 - 2\delta$.

**hergeleitet (Vollständigkeit der Fallunterscheidung $s > 0$ und $s = 0$).** Nach Definition in S1 §3 ist $s = \dim D_R = b - k = 2m - k$ eine nichtnegative ganze Zahl ($D_R \subseteq U$, $\dim U = 2m$). Die Aufteilung in $s > 0$ (Schritt 5) und $s = 0$ (Schritt 6) ist daher vollständig.

**hergeleitet (Schritt 5: Fall $s > 0$).** Bei $s > 0$ greift `(Q-out)` aus S2 §3.1 (Voraussetzung allein $s > 0$, insbesondere auch für $s = 1$, ohne weitere Bedingung an $m$ oder die Charakteristik) und fordert
\[
k + l \ge Q_6 - 1 = \frac{5 \cdot 8}{2} = 20.
\]
Andererseits geben S1 (1) ($k \le \rho + 4\delta = 5 + 4\delta$), $l = 5 + q$ sowie Schritt 4 ($q \le 5 - 2\delta$, $\delta \le 2$):
\[
k + l \le (5 + 4\delta) + (5 + q) \le 10 + 4\delta + (5 - 2\delta) = 15 + 2\delta \le 19.
\]
Dies widerspricht $k + l \ge 20$. Damit ist der Fall $s > 0$ für alle $m \ge 6$ ausgeschlossen.

**hergeleitet (Schritt 6: Fall $s = 0$).** Bei $s = 0$ gilt $k = 2m$. Wegen $m \ge 6$ ist $k \ge 12$, während S1 (1) $k \le 5 + 4\delta$ liefert. Für $\delta = 1$ wäre $k \le 9 < 12$, unmöglich. Also ist $\delta = 2$ und $12 \le 2m = k \le 13$. Da $2m$ gerade ist, folgt zwingend $m = 6$ und $k = 12$ (für alle $m \ge 7$ tritt der Fall $s = 0$ gar nicht auf). Aus $q \le 5 - 2\delta = 1$ bleiben genau die zwei Unterfälle $q = 0$ und $q = 1$:

- **Unterfall $q = 0$ ($l = 5$):** Schritt 1 gibt $2 + \sigma_w \le 5 \implies \sigma_w \le 3$; Schritt 2 gibt $2\sigma_w \ge 5 \implies \sigma_w \ge \lceil 5/2 \rceil = 3$. Somit $\sigma_w = 3$. Das Sternbudget S1 (2) gibt $h \ge 4 \cdot 5 + 2 + 0 = 22$, also $w = h - d^2 + \sigma_w = h - 25 + 3 = h - 22 \ge 0$. Zugleich fordert `(CH-w)` bei $a = 2, u = 0, q = 0$ die Ungleichung $2w \le 0$, also $w \le 0$. Zusammen folgt $w = 0$. Da $w = 0 \le 4 = d - 1$ (äquivalent $j = m + w = 6 \le 10 = m + d - 1$), ist S1 (7) anwendbar — S1 (7) benutzt in S1 §4.4 ausschließlich $R^{\oplus a} \subseteq \operatorname{row} M$ und `(SN)` über $\overline{F}$, nicht $s > 0$ — und liefert $l \ge d + a - 1 + (a - 1) w = 5 + 2 - 1 + 0 = 6$, im Widerspruch zu $l = 5$.
- **Unterfall $q = 1$ ($l = 6$):** Schritt 1 gibt $2 + \sigma_w + 1 \le 5 \implies \sigma_w \le 2$; Schritt 2 gibt $2\sigma_w \ge 4 \implies \sigma_w \ge 2$. Somit $\sigma_w = 2$. Das Sternbudget S1 (2) gibt $h \ge 4 \cdot 5 + 2 + \frac{3}{2} = 23{,}5$, wegen der Ganzzahligkeit von $h = \operatorname{rk} H$ also $h \ge 24$, und damit $w = h - 25 + 2 = h - 23 \ge 1$. Zugleich fordert `(CH-w)` bei $a = 2, u = 0, q = 1$ die Ungleichung $2w \le 1$, im Widerspruch zu $w \ge 1$.

**hergeleitet (Gesamtschluss in §3).** Für kein $m \ge 6$ verbleibt ein Profil für die Länge $9m + 5$. Kürzere Längen $r \le 9m + 4$ schließt S1 `(S+1)` aus, da für $n = 6, p = 3, m \ge 6$ alle Voraussetzungen ($n \ge 4, p \ge 3, m \ge 4, (p - 1)m = 2m \ge 12 \ge 5 = n - 1$) erfüllt sind. Relativ zu den genannten Werkzeugen folgt daher $R_K(\langle 6, 3, m \rangle) \ge 9m + 6$ für jedes $m \ge 6$ und jeden Körper $K$.

---

## Kontrollrechnung

**hergeleitet.** Eine unabhängige ganzzahlige Vollabzählung über die in §3 verwendeten Ungleichungen (`(CH-w)`, `(K-DG-Kette)`, Stern S1 (2), S1 (1), (4), (7), (10) und S2 `(Q-out)`) für $d = 5, a = 2$ und alle $6 \le m \le 50$ bestätigt $0$ überlebende Profile.
