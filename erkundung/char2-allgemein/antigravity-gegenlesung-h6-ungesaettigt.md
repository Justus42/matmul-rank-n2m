Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung von `opus-14-3-h6-ungesaettigt` (`antigravity-gegenlesung-h6-ungesaettigt`)

Auftrag: `auftrag-antigravity-gegenlesung-h6-ungesaettigt.md`. Lesestand: `main` bei `6625dfb` (Merge von Pull Request #2121).

Gegengelesen wurden `opus-14-3-h6-ungesaettigt.md` sowie der zugehörige Ordner `erkundung/char2-allgemein/opus-14-3-h6-ungesaettigt/` (insbesondere `core.hpp`, `search.cpp`, `evtab.cpp`, `ev.hpp`, `mkev.py`, `lines.py`, `types.py`, `gen.py`, `regsub.py`, `par2.sh`, `run.sh` und `ref/`). Als Bezüge wurden `antigravity-gegenlesung-reste.md` (Teil B), `opus-14-3-h6-theta-zwei.md` (OTZ), `chatgpt-14-3-theta-zwei-binaer.md` (TZB) und `V-OH6UG-h6-ungesaettigt.md` herangezogen.

Kennzeichnung jeder Aussage: *hergeleitet*, *nachgerechnet* oder *übernommen*; in Teil 2 zusätzlich *vermutet*.

## Teil 1: Urteil

| Punkt | Gegenstand | Urteil |
|---|---|---|
| (a) | §2.2: Satz B″ ohne Direktheit, Reduktion auf B′ bei ε = 0 | **trägt mit Präzisierung** |
| (b) | §2.3–2.5: Inzidenztafeln für ε ≤ 4 und Zählschranke für ε = 5 | **trägt** |
| (c) | §2.6: Injektivitätsdefekt und Kernvervollständigung | **trägt mit Präzisierung** |
| (d) | §3–4: Einbau in die Suche, θ = 2, θ = 3, Grenze zu θ = 4 und §5.2 | **trägt mit Präzisierung** |
| (e) | Kodierung als Stichprobe (`search.cpp`, `evtab.cpp`, `core.hpp`) | **Lücke** (im Code; Ergebnis auf den 312 Zeilen unverändert) |

Die mathematische Herleitung von Satz B″, der Inzidenztafeln, der Zählschranke für ε = 5 und der Rang-eins-Reduktion in §2.6 ist tragfähig. Im Beweistext von §2.2 steht eine falsche gliedweise Quadratidentität, die das Programm nicht verwendet und die sich über die korrekte Sieben-Punkte-Relation schließen lässt. In `core.hpp` liegen zwei echte Implementierungslücken bei der Behandlung von `full` (Dominanzregel Zeile 111 und Cache-Schlüssel Zeile 261); ein eigener korrigierter Nachlauf über alle 312 Zeilen (θ ≤ 3) reproduziert dennoch zeichengleich denselben Ergebnis-Hash (`74825ca7…`).

---

### (a) §2.2: Satz B″ — trägt mit Präzisierung

- **Aussage ohne Direktheit (*hergeleitet*):** Aus dem Rahmen in §1 (*übernommen*: $\mathcal{E}: X \to A \otimes M$ binär und surjektiv, $A = \mathbb{F}_2^3$, $M = \mathbb{F}_2^4$, $\dim S = 6$ mit der einzigen Relation $\sum_{p \neq 0} p^2 = 0$, $U_c = \sum_p p^2 \otimes M_{c,p}$, $\sum U_c = S \otimes M$) folgt $\dim N = \varepsilon = \sum u_c - 24 = 3 + \theta - \sum \kappa_c$ und $u_c + s_c = \sum_p \dim M_{c,p}$. Für festes $p$ hat $F_p: \bigoplus_{q \neq p} Z_{p,q} \to p^\perp \otimes M_{0,p}$, $(\alpha_q)_q \mapsto \sum_q n(p,q) \otimes \alpha_q$, Bilddimension höchstens $2 \dim M_{0,p}$, also $\sum_{q \neq p} \dim Z_{p,q} \le 2 \dim M_{0,p} + \dim \ker F_p$. Da die drei Geraden durch $p$ als Normalen die drei Nichtnullvektoren von $p^\perp$ besitzen (Summe null, je zwei eine Basis), besteht $\ker F_p$ genau aus den Familien $(\alpha_q)_{q \neq p}$ mit $\alpha_q + \alpha_{p+q} = k \in M$ konstant über die drei Geraden durch $p$.
- **Präzisierung 1 — falsche gliedweise Quadratidentität im Beweistext (§2.2, Z. 94 und Z. 98, *hergeleitet* / *nachgerechnet*):** Der Bericht beruft sich auf eine „Fano-Identität $p^2 + q^2 + (p+q)^2 = 0$ in $S$“ und schreibt, die Summe der drei Komponenten von $\nu(\alpha)$ sei $\sum_q (p^2 + q^2 + (p+q)^2) \otimes \alpha_q = 0$. In $S \subset A \otimes A$ ist $p^2 + q^2 + (p+q)^2 = p \otimes q + q \otimes p \neq 0$ (Gegenbeispiel *nachgerechnet*: für $p = 1, q = 2$ ergibt `sq(1) ^ sq(2) ^ sq(3)` die Bitmaske `0b1010` = 10, nicht 0; ebenso `68`, `78`, `160`, `170`, `228`, `238` für die übrigen sechs Geraden). Die Nullsumme von
  $$\nu(\alpha) := \left(p^2 \otimes k,\ \sum_{q \neq p} q^2 \otimes \alpha_q,\ \sum_{q \neq p} (p+q)^2 \otimes \alpha_q\right)$$
  gilt trotzdem (*hergeleitet*): Paarbildung der sechs Punkte $q \neq p$ in die drei Geraden $\{p, q_i, p+q_i\}$ und Einsetzen von $\alpha_{q_i} + \alpha_{p+q_i} = k$ liefert
  $$\sum_{q \neq p} q^2 \otimes \alpha_q + \sum_{q \neq p} (p+q)^2 \otimes \alpha_q = \sum_{i=1}^3 \bigl(q_i^2 + (p+q_i)^2\bigr) \otimes (\alpha_{q_i} + \alpha_{p+q_i}) = \left(\sum_{q \neq p} q^2\right) \otimes k = p^2 \otimes k,$$
  weil $\sum_{s \neq 0} s^2 = 0$ in $S$ gilt (für alle $r \in \{1,\dots,7\}$ *nachgerechnet*: $\sum_{s \neq r} s^2 = r^2$). Da zudem $\sum_{q \neq p} \alpha_q = 3k = k$ in $\mathbb{F}_2$, stimmt die Gesamtsumme null — nur die gliedweise Begründung im Text ist ungenau. Die Programme `evtab.cpp` und `types.py` verwenden bereits die korrekten Erzeuger $(0, s^2 + t^2, s^2 + t^2)$ und $(r^2, X, Y)$ mit $X + Y = r^2$.
- **Präzisierung 2 — Zugehörigkeit, Injektivität und Farbsymmetrie (*hergeleitet*):** Auf einer Geraden $\{p, q, p+q\}$ ohne $\Omega$ an $(p,q)$ und $(p,p+q)$ ist $k = 0 \in M_{0,p}$ trivial; existiert mindestens ein $\Omega$, liegt dessen $\alpha$ in $M_{0,p}$, also auch $k = \alpha_q + \alpha_{p+q} \in M_{0,p}$. Damit liegt $\nu(\alpha)$ in $U_0 \oplus U_1 \oplus U_2$, also in $N \cap (\mathrm{Im}_p^{(0)} \otimes M)$. Aus $\nu(\alpha) = 0$ folgt $\sum_{q \neq p} q^2 \otimes \alpha_q = 0$ über sechs Punkte $q \neq p$; da die einzige Relation unter den sieben Quadraten alle sieben braucht, folgt $\alpha_q = 0$ für alle $q \neq p$ ($\nu$ injektiv). Die drei Geradenpaar-Erzeuger und der Konstanten-Erzeuger von $\mathrm{Im}_r^{(c)}$ sind aus demselben Grund linear unabhängig, also $\dim \mathrm{Im}_r^{(c)} = 4$. Für $c = 1$ und $c = 2$ verläuft der Schluss analog mit $n(p,q) = n(p+q,q)$ bzw. $n(p,p+r) = n(p+r,r)$. Direktheit der Farbhüllen wird nirgends benötigt.
- **Präzisierung 3 — Reduktion auf B′ bei ε = 0 (§2.2, Z. 102, *hergeleitet*):** Bei $\varepsilon = 0$ gilt $N = 0$ und $E_c(N) = 0$, sodass B″ zu $|\Omega| \le 2 \min_c(u_c + s_c) + d$ wird. Genau unter der Zusatzbedingung $d = 0$ (Injektivität von $\alpha$ an jeder festen linken Matrix, wie sie TZB §3 für B′ voraussetzt) fällt das exakt mit B′ zusammen.

---

### (b) §2.3–2.5: Inzidenztafeln (ε ≤ 4) und Zählschranke (ε = 5) — trägt

- **§2.3 Gestalt der Inzidenzen (*nachgerechnet* / *hergeleitet*):** Eigene Läufe von `lines.py` und `types.py` reproduzieren `ref/lines.txt` und `ref/types.txt` zeichengleich (`dim S 6`, `max |R(X)| 3`, `shapes [(0, 'empty'), (1, 'point'), (3, 'line')]`; `273` Sonderelemente $\neq 0$: $3 \cdot (7 + 28) + 3 \cdot 56$). Der Übergang auf $M$-wertige $n \in N \subset Z \otimes M$ über $R_c(n) = \bigcap_i R_c(n^{(i)})$ ist *hergeleitet* korrekt. (Nebenbefund zu `types.py` Z. 18–33: `reduce` in Einfügereihenfolge ist korrekt, weil jedes später hinzugefügte Basisbit-Element an allen früheren Pivotpositionen `0` trägt.)
- **§2.4 Exakte Inzidenztafeln für ε ≤ 4 (*hergeleitet* / *nachgerechnet*):**
  - Die Filtration von $M$ liefert $0 \to N' \to N \to N'' \to 0$ mit $\dim N' + \dim N'' = \varepsilon$ und komponentenweise $E(N) \le E(N') + E(N'')$. Viermalige Anwendung begrenzt jedes $M$-wertige $E(N)$ durch eine Summe von höchstens vier skalaren Vektoren $E(N_i)$ mit $\sum \dim N_i = \varepsilon$. Da $\dim M = 4$, wird jede solche Summe durch $\bigoplus_i (N_i \otimes e_i) \subset Z \otimes M$ auch tatsächlich angenommen (insbesondere $(17,0,0)$ bei $\varepsilon = 4$ als $(14,0,0) + (3,0,0)$). Die $M$-wertige Tafel ist somit für $N \subset Z \otimes M$ bei $\varepsilon \le 4$ exakt (und für reale $U_c$-Tripel eine gültige obere Schranke).
  - Die Beschränkung auf von Sonderelementen aufgespannte Teilräume $N_s$ mit $\dim N_s \le \dim N$ und die monotone Hülle in $\varepsilon$ sind korrekt.
  - Eine unabhängige vollständige Neuberechnung von `evtab.cpp` mit Argument `4` (3 min 51 s) stimmt zeichengleich mit `ref/evtab.txt` überein (`special elements 273`), und `mkev.py` erzeugt daraus zeichengleich `ev.hpp`.
  - Unabhängige duale Aufzählung aller `651` vierdimensionalen Unterräume von $S$ (sowie aller `1 395` dreidimensionalen und aller fünfdimensionalen Unterräume) bestätigt (*nachgerechnet*): für $N_0 = \{(0, X, X) : X \in W\}$ ist $\max E_0(W) = 14$ bei $\dim W = 3$, $\max E_0(W) = 15$ bei $\dim W = 4$ (Verteilung `[(7, 168), (8, 504), (9, 504), (10, 294), (11, 462), (15, 21)]`, dreifach gezählt je Unterraum; alle `15`-Vektoren haben Punktprofile `(2,2,2,2,2,2,3)`) und $\max E_0(W) = 17$ bei $\dim W = 5$. Das erklärt unmittelbar, warum $(17,0,0)$ in der skalaren Tafel bei $\varepsilon = 4$ fehlt und erst $M$-wertig erscheint.
- **§2.5 Zählschranke für ε = 5 (*hergeleitet* / *nachgerechnet*):**
  - Die Räume $N_c^0 = \{n \in N : n_c = 0\}$ schneiden sich paarweise trivial ($g_c + g_d \le \varepsilon$). Mit $z_c = 2^{g_c} - 1$ und $f_c$ Inzidenzen freier Elemente ($\sum z_c + \sum f_c \le 2^\varepsilon - 1$) gilt $\sum_r (2^{k_r} - 1) \le 3z_c + f_c$, $k_r \le \varepsilon$, also $E_c \le g(3z_c + f_c, \varepsilon)$. (Für $\varepsilon = 5$ ist $3z_c + f_c \le 93 < 127$, sodass das Memo-Limit `127` in `gfun` ausreicht.)
  - Zweite Schranke: Mit $a_r = \dim(V_r \cap N_c^0)$ und $b_r = k_r - a_r = \dim \mathrm{pr}_c(V_r)$ gilt $\sum_r (2^{a_r} - 1) \le 3z_c$, $a_r \le g_c$, also $\sum a_r \le g(3z_c, g_c)$. Für den Summenkern der sieben $r^2 \otimes M \to S \otimes M$ (die Diagonale) gilt $d_{\ker} \le \min_r b_r$; wären alle sieben $b_r \ge 1$, so folgte $6 \le \sum b_r - \min_r b_r \le \dim(\sum \mathrm{pr}_c(V_r)) \le \varepsilon - g_c$, unmöglich bei $\varepsilon - g_c \le 5$. Also ist mindestens ein $b_r = 0$, die Summe ist direkt und $\sum b_r \le \varepsilon - g_c$. Zudem gilt $\sum b_r \le \sum (2^{b_r} - 1) \le \sum 2^{a_r}(2^{b_r} - 1) \le f_c$, da freie Elemente höchstens ein $V_r$ treffen. Zusammen $E_c \le g(3z_c, g_c) + \min(\varepsilon - g_c, f_c)$.
  - `boundB2` als Maximum über $\varepsilon' \le \varepsilon$ ist gültig und monoton in $\varepsilon$ sowie in jedem $u_c \ge 6$. Eigener Volllauf (*nachgerechnet*) über alle $6 \le u_0 \le u_1 \le u_2 \le 16$ und $\varepsilon \in \{0,\dots,5\}$ bestätigt: `boundB2raw != boundB2` tritt `0`-mal auf.

---

### (c) §2.6: Injektivitätsdefekt und Kernvervollständigung — trägt mit Präzisierung

- **Injektivitätsdefekt $d \le \sum_{(p,q)} \dim W_{p,q}$ (*hergeleitet*):** An fester linker Matrix $(p, q)$ ($p \neq q$) liefert jedes Kernelement $\sum c_\omega \omega$ von $\alpha$ auf $\operatorname{span}(\Omega_{p,q})$ einen Vektor $(x, y) \in K^2$ mit $p \otimes x \in E_0$, $q \otimes y \in E_1$, $(p+q) \otimes (x+y) \in E_2$ und kompatiblem Labeltripel in $D$. Die Zuordnung ist linear und (da die $\Pi(\omega)$ in $V$ linear unabhängig sind) injektiv; $W_{p,q}$ ist ein Teilraum von $K^2$. Auch die Randfälle $x = 0, y \neq 0$ und $x \neq 0, y = 0$ sind enthalten und entsprechen zulässigen Kern-$\Omega$-Vektoren.
- **Rang-eins-Erweiterungen genügen (*hergeleitet*):** Ist $E$ eine zulässige Erweiterung von $F$ und $E'_c = F_c + \operatorname{span}\{p \otimes k \in E_c\}$, so gilt $F_c \subset E'_c \subset E_c$. Alle K-Schnitt-Bedingungen (direkte reine Spanne, $\dim V_K^0 \le 3$, Geradenschnitte $f_1 \le 1$) vererben sich auf Teilräume; $W_{p,q}(E') = W_{p,q}(E)$, da alle beteiligten Tensoren $p \otimes x, q \otimes y, (p+q) \otimes (x+y)$ null oder von Rang eins sind und die Labelabbildung übereinstimmt; $\kappa'_c \le \kappa_c \le \text{cap}_c$ ergibt $u'_c \ge u_c \ge 6$ und $\varepsilon' \ge \varepsilon \ge 0$, und wegen der Monotonie von `boundB2` gilt `boundB2(E') >= boundB2(E)`. Das schrittweise Hinzufügen einzelner Rang-eins-Erzeuger $p \otimes k$ mit Labels in `C.labs[c]` (entspricht der vollen Projektion von $D$ auf $T_c$) ist vollständig.
- **Präzisierung 1 — Beschneidungsschranke `d ≤ 2^{min(3, v₀+e)} − 1` (Z. 153, *hergeleitet*):** Die Schranke ist gültig; im Text fehlt der kurze Zwischenschritt, dass (i) für zwei verschiedene Tupel $((p,q), (x,y))$ und $((p',q'), (x',y'))$ mit $(x,y), (x',y') \neq 0$ die Bilder $(p \otimes x, q \otimes y, (p+q) \otimes (x+y)) \in V_K^0 \setminus \{0\}$ stets verschieden sind (einschließlich der Randfälle $x = 0$ und $y = 0$, weil je zwei der drei Punkte den dritten festlegen), (ii) $\dim W_{p,q} \le 2^{\dim W_{p,q}} - 1$ gilt, und (iii) das Erweitern von $F$ um $e$ Dimensionen $\dim V_K^0$ um höchstens $e$ erhöhen kann.
- **Präzisierung 2 — Verweis auf die Kappenregel $\kappa_c \le \dim D_c - 11$ (Z. 149, *hergeleitet*):** Mathematisch gilt die Kappe $\kappa_c \le \dim D_c - 11$ für eine Farbe mit voller reiner Relation (Modi 1 und 3) oder für eine untere Darstellung, die *ausschließlich* über einen vollen Labelvergleich ($h \neq 0$) erreichbar ist. In der Umsetzung von `core.hpp` wird diese Kappe jedoch irrtümlich auch auf `h = 0`-Zweige angewandt — siehe Punkt (e).

---

### (d) §3–4: Einbau in die Suche, θ = 2, θ = 3, Grenze zu θ = 4 und §5.2 — trägt mit Präzisierung

- **Zeilenbasis und Tabellen (*nachgerechnet*):** `gen.py` erzeugt denselben SHA-256-Hash `f9fa1c5fb1c0f0eb7960bae5d8d733c93b9952d9128683a0ef59b57cea0bfee1` wie in `ref/sha256-rows.txt`. Die 321 OTZ-Überlebenden zerfallen exakt in `150` Zeilen bei θ = 2 (`dim D ∈ {(8,8,13): 90, (9,9,11): 60}`), `162` Zeilen bei θ = 3 (`dim D ∈ {(8,9,13): 72, (8,8,14): 36, (9,10,11): 24, (9,9,12): 18, (8,11,11): 12}`) und `9` Zeilen bei θ = 4 (`(9,9,13)`). Alle `321` Zeilen haben `11 ≤ D_c ≤ 14` und `gap_c ≥ 1` in mindestens einer Farbe; keine der 321 Zeilen hat `max gap ≥ 4`, `sum(gap//2) ≥ 2` oder `D_c ≥ 15`.
- **Überprüfung der Zahlen in §0, §4.1 und §4.2 (*nachgerechnet* / *hergeleitet*):**
  - Die Zahlen der Tabellen in §0 und `ref/register.txt` stimmen mit den 24 Einträgen von `ref/survivors.txt` und den 9 θ = 4-Zeilen aus OTZ überein; alle 24 θ = 3-Überlebenden überleben ausschließlich in `variant300`, `variant030` oder `variant003` (Farbe mit `β_c = 11`, `(w,t) = (9,1)`, `dim D_c = 13`, `gap_c = 2`, übrige Farben `dim D = 9, 8` mit `gap = 0`).
  - Beispielzeile 160 (§4.1): eigene Rechnung mit korrigiertem `core.hpp` ergibt `160 EXCL 176` (`jcalls 12`, `b2calls 42`, `b2ext 3834`); die Handrechnung bei `κ = (2,2,0)`, `ε = 1`, `u = (7,7,11)` (`2(u+s) ≤ (14,14,24)`, alle drei Tafelwerte liefern `min = 14 < 17`) stimmt.
  - Beispielzeile 15207 (§4.2, Z. 197): `B2DEBUG=1` bestätigt u. a. `kappa 0 0 0 eps 6 bound 1000` und `kappa 2 0 0 eps 4 bound 22` (`O = 18`); die Handrechnung für `κ = (3,0,0)`, `ε = 3`, `E = (8,3,3)` ergibt `min(12+8, 28+3, 16+3) = 19 ≥ 18`.
- **Unabhängiger Nachlauf mit behobenen `core.hpp`-Stellen (*nachgerechnet*):** Mit beiden Korrekturen aus (e) (Dominanzregel Z. 111 und `b2cache`-Schlüssel Z. 261) liefern:
  - alle **150 θ = 2-Zeilen**: `excluded 150 survivors 0` (`33,7 s` ein Prozess; `b2calls` steigt von `77 028` auf `77 712`, `b2ext` bleibt `1 644 228`);
  - alle **162 θ = 3-Zeilen**: `138` ausgeschlossen, exakt dieselben **24 Überlebenden** wie in `ref/survivors.txt` (aufgeteilt auf 67 Zeilen mit zwei Prozessen und 95 Zeilen mit vier Prozessen);
  - alle **312 Zeilen zusammen**: exakt derselbe SHA-256-Ergebnis-Hash `74825ca7b525a1cc64155697ed4c353e82555cead2af9df564c93c2770d7850f` wie in `ref/sha256-result.txt`.
- **Präzisierung — Monotonie in der Suche und Abgrenzung (§3, §4.3, §5.2, *hergeleitet*):**
  - Die Monotonie von `joint` in der Labelmaske `CL` gilt mathematisch (eine Einschränkung von `h` auf `CL ⊂ CL'` bleibt entweder `0` oder wird `0`, die Kappe wird also nicht schärfer), wird im unveränderten Code aber ebenfalls durch die Lücke in `core.hpp` Z. 111 berührt (auf den 312 Zeilen ohne Ergebnisänderung).
  - Die Grenze zu **θ = 4** ist sauber gezogen: `run.sh` trennt `$3<4` und `$3>=4` sauber ab, die 9 Zeilen bei θ = 4 bleiben im Restregister und werden nirgends als ausgeschlossen bezeichnet.
  - Die Grenze zur bedingten Rechnung in **§5.2 (`R1STRICT`)** ist sauber gezogen: ausdrücklich als `[N, bedingt]` und `[V]` gekennzeichnet, nicht in `run.sh`, mit offen ausgewiesenem Zeitabbruch bei θ = 4.
  - Wie im Bericht §1 und §8 offengelegt (*übernommen*), gelten die Ausschlüsse relativ zu TZB (Satz L, L1, K-Schnitt, nicht gegengelesen), `(IH₁₄)` und den übrigen Eingängen aus OTZ.

---

### (e) Kodierung (`search.cpp`, `evtab.cpp`, `core.hpp`) als Stichprobe — Lücke

Geprüft wurden vollständig `core.hpp`, `search.cpp`, `evtab.cpp`, `mkev.py`, `lines.py`, `types.py`, `regsub.py`, `par2.sh` und `run.sh` sowie der Diff gegen OTZ. Nicht erneut ausgeführt wurden `run.sh` als Ganzes (die verfälschte Gegenprobe `b2mode 1`) und der bedingte `R1STRICT`-Lauf.

Es finden sich **zwei konkrete Lücken** in `core.hpp`, die bei der Auswertung des neuen Flags `a[c]->full` (das in OTZ noch ungenutzt war) entstanden sind:

1. **Lücke 1 — Dominanzprüfung in `models()` (`core.hpp`, *hergeleitet* / *nachgerechnet*):**
   ```cpp
   if(b.k>=a.k)break;bool incl=true;for(int l=0;l<4;l++)if((a.g[l]&b.g[l])!=b.g[l])incl=false;if(incl){red=true;break;}
   ```
   Die Prüfung vergisst `if(b.full && !a.full) continue;`. Ein kleinerer Graph `b` mit `b.full == true` (Kappe `D_c - 11` in `b2feasible`, Z. 265–266) verdrängt dadurch einen größeren Graphen `a` mit `a.full == false` (Kappe `D_c - 6`).
   - **Gegenbeispiel (*nachgerechnet*):** `L = slot(1,1) | slot(2,1)` (Label `1` an den Punkten `1` und `2`), `gap = 1`, `budget = 5`, `mode = 0`. Für `D = 9` und `D = 10` liefert `models()` Modelle mit `(k=2, full=0)` (und bei `D = 10` auch `k=4, full=0`). Für `D ∈ {11, 12, 13, 14}` liefert `models()` **nur noch** `(k=0, full=1)` und verwirft die `h = 0`-Modelle mit `(k=2, full=0)`. In `b2feasible` wird daraufhin `C.cap[c] = D[c] - 11` angesetzt — bei `D = 11` wird jede Erweiterung mit `κ_c ≥ 1` abgeschnitten, obwohl bei `h = 0` bis `κ_c ≤ 5` zulässig wäre.
   - **Auswirkung auf die 312 Zeilen (*nachgerechnet*):** Auf θ = 2 erhöht das alleinige Ergänzen von `if(b.full && !a.full) continue;` den Zähler `b2calls` von `77 028` auf `77 712` (+684 Aufrufe; die Lücke wurde also real getroffen), lässt `b2ext` (`1 644 228`) und den Ausschluss aller 150 Zeilen aber unverändert. Zusammen mit Lücke 2 bleibt der Ergebnis-Hash aller 312 Zeilen (θ ≤ 3) identisch. Vor jeder Weiterverwendung von `core.hpp` (insbesondere für θ = 4 oder `R1STRICT`) sollte Z. 111 korrigiert werden.

2. **Lücke 2 — fehlendes `full` im `b2cache`-Schlüssel (`core.hpp`, *hergeleitet* / *nachgerechnet*):**
   Der globale Cache-Schlüssel `(a[0]->g, a[1]->g, a[2]->g, D, md, bud, O, cm)` enthält die drei `full`-Flags nicht, obwohl `b2feasible` sie in Z. 265 auswertet. Ein unter `full = true` gecachtes `false` kann daher einen späteren Aufruf zu denselben Graphen `(g₀, g₁, g₂)` mit `full = false` (größere Kappe) fälschlich ablehnen. Auf den 150 θ = 2-Zeilen ändert das alleinige Hinzufügen von `fl = {a[0]->full, a[1]->full, a[2]->full}` zum Schlüssel keinen Zähler (`jcalls`, `nodes`, `localtypes`, `b2calls`, `b2ext` unverändert).

3. **Übrige geprüfte Stellen (*hergeleitet* / *nachgerechnet*):**
   - `boundB2raw`, `gfun`, `boundB2`, `wdim`, `kcutok`, `extend`, `b2eval`, `b2rec` und der Einbau in `joint` (Z. 290–306) setzen B″ wie in §§2.4–2.6 beschrieben um. Insbesondere prüft `wdim` korrekt alle `x, y ∈ K` mit `(x || y)` einschließlich `x = 0` und `y = 0` und verifiziert `(1<<d) == n+1`.
   - `search.cpp` setzt `puremode` (Z. 65), die `ρ = 0/1/2`-Varianten (Z. 57–71), `GL₃`-Kanonisierung (Z. 82–84) und `b2mode` (Z. 47) wie beschrieben um.
   - `evtab.cpp` zählt korrekt die von Sonderelementen aufgespannten Teilräume (Basis in aufsteigender Indexreihenfolge) und die Summen über bis zu vier Koordinatenteile (`parts[4][e]`).
   - **Kleinere Kommentar-Ungenauigkeiten:** `core.hpp` Z. 133 enthält noch den überholten Kommentar `eps + 6 gamma_c` (früherer Ansatz aus §6); `core.hpp` Z. 155, `ev.hpp` Z. 1 und `evtab.cpp` Z. 2 verweisen auf `report 2.5` statt `§2.4`.

---

## Teil 2: Was sich ergibt (vermutet)

1. **Vermutet — `B″`-Analogie im nichtbinären Teil und bei den H4-Resten:** Im nichtbinären Teil von H6 (und in den H4-Resten mit $r_\sigma \ge 1$) fehlen die durchgehende binäre Ausrichtung $\mathcal{E}(x) = p \otimes \alpha$ und das gemeinsame $\alpha \in M$, sodass Satz B″ nicht unmittelbar übertragbar ist. Im Fall $r_\sigma = 1$ mit Keilpunkt $a_0$ (FTZ Lemma S1) könnte jedoch die Projektion auf den Quotienten nach dem Keilanteil (bzw. auf die von $a_0 \wedge A$ freien Richtungen) eine abgeschwächte Version von $F_p$ liefern, deren Kern sich wieder über den Dimensionsexzess eines gemeinsamen Hüllenkerns $N$ zählen lässt.
2. **Vermutet — oberes Budget für ε bei den 24 θ = 3-Zeilen (und 9 θ = 4-Zeilen):** Alle 24 überlebenden θ = 3-Zeilen scheitern daran, dass B″ fast kernlose Erweiterungen ($\varepsilon \ge 3$) erlaubt, bei denen ein einziges Element von $N$ entlang einer Geraden drei Inzidenzen erzeugt. Neben einer Herleitung der `(R1′)`-Vermutung für $\dim D_c \in \{13, 14\}$ wäre daher eine unabhängige obere Schranke für $\varepsilon$ (oder eine untere Schranke für $\kappa_c$ in der `mode-3`-Farbe) aus dem Normalenrang zwölf bzw. den Punktblockbedingungen ein direkter Hebel, ohne die starke Form der `(R1′)`-Vermutung voraussetzen zu müssen.
3. **Vermutet — Ausnutzung der Starrheit von `E₀(W)` für ε = 5 und θ = 4:** Die duale Auswertung auf den `651` vierdimensionalen Unterräumen von $S$ zeigt, dass `E₀(W)` extrem dünn besetzt ist (nur Werte in `{7, 8, 9, 10, 11, 15}`). Eine `GL₃(F₂)`-symmetrisierte Aufzählung (getrennt nach den Nullkomponenten-Dimensionen `(g₀, g₁, g₂)`) könnte die grobe Zählschranke bei ε = 5 schärfen und gleichzeitig die Suche bei θ = 4 deutlich verkürzen — wobei zuvor die beiden `core.hpp`-Lücken (Z. 111 und Z. 261) zu beheben wären.

---

## Offenlegung und Verbrauch

- **Gelesen:** `CLAUDE.md`, Auftrag, `opus-14-3-h6-ungesaettigt.md` samt genanntem Ordner, `antigravity-gegenlesung-reste.md`, `opus-14-3-h6-theta-zwei.md`, `chatgpt-14-3-theta-zwei-binaer.md` und `V-OH6UG-h6-ungesaettigt.md`. `PROTOKOLL.md`, `STATUS.md` und `LOG.md` wurden nicht gelesen (Prüfauftrag außerhalb der Stufen).
- **Projektgedächtnis:** Nichts eingeblendet, nichts hineingeschrieben.
- **Verbrauch:** Eine Sitzung, keine Subagenten, keine Fremdmodell-Anfragen. Längster Rechenblock: korrigierter θ = 3-Lauf (erster Block ca. 10 min auf zwei Kernen, zweiter Block ca. 9 min 30 s auf vier Kernen; `evtab 4` 3 min 51 s; θ = 2-Läufe je ca. 33 s).
