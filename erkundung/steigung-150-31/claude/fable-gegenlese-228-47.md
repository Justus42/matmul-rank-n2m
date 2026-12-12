> **Claude-Antwort**
>
> - Modell: claude-fable-5-2
> - Datum: 12.12.2026, 15:33
> - Batch: Auftrag claude:msgbatch_01WNgJxLjFniDo24tqkhp11R, abgegeben 12.12.2026, 15:12, fertig 12.12.2026, 15:17
> - Eingelesene Dateien: speichert die Bridge nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 106.584 · Ausgabe 50.404 (davon Denken 42.417)
> - Geschätzte Kosten (Batch, 50 % des Standardpreises, Stand 05.12.2026): ~1,43 US-$ (Eingabe 106.584 × 4 $/M, Ausgabe inkl. Denken 50.404 × 20 $/M; Preisstand 05.12.2026); Schätzung der Bridge, Anthropic liefert keine Kosten
> - Denkstufe: high (effort)
> - Datenregel: laut Anthropic kein Training; Batch: Eingabe und Ergebnis bis 29 Tage ab Abgabe gespeichert (markierte Inhalte bis 2 Jahre); kein ZDR
> - stop_reason: end_turn

---

Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung zu `steigung-228-47.md`: Eingänge (1) und (11)

## 0. Ergebnis vorweg

- **Lemma §4.3:** Ich komme in allen vier Schritten auf dasselbe. Zugehörigkeit zu $U_S$ (gemischte Syzygie, beide zweiten Fehler), Injektivität und Dimensionszählung halten.
- **Eingang (1):** trägt mit Reparatur. Die Lücke liegt nicht im Lemma, sondern in §4.4, Satz 1: Die Schranke $\operatorname{rk}(h\in H\mapsto u_2(h)|_Y)\le\nu$ ist aus dem Vorliegenden nicht herleitbar. Sie lässt sich durch eine zusätzliche Bedingung an $t$ schließen.
- **Eingang (11):** trägt. `ret0_v` steht in der beigelegten Lean-Datei, die beiden anderen Bausteine habe ich unabhängig nachgebaut.
- **Decke 1722/355:** verträglich. Der ganze Gewinn kommt aus der neuen Zeile 15, die außerhalb des Geltungsbereichs der Decke liegt.
- Die Abbruchregel musste ich nirgends anwenden. Was offen bleibt, liegt an fehlenden Quellen.

**Was nicht vorlag:** `SlopePairSpace.lean`, `SlopePairSpacePlus.lean`, `SlopeSixtyThreeFinal.lean`, `SlopeDimensions.lean`, die Definition von `GoodDirection` und `exists_good_direction'`, sowie `brentU_mix_eq`, `c_comb_Kprime`, `brent_pair_mem`, `moving_brent_range`. Zitate daraus sind „übernommen (Quelle)“, soweit ich sie nicht selbst nachgebaut habe. Kein Lean-Bau, keine Messung an Verfahren. Die Zeilenangabe „Z. 337–390“ habe ich nicht nachgezählt.

## 1. §2 Rahmen

| Schritt | Befund | Marke |
|---|---|---|
| Übergang zum bewegten Rahmen, Länge sinkt höchstens | wie `slope_354_73_algorithm_length` | übernommen (Quelle) |
| Brent-Gleichungen, $Q$ injektiv, $\mathscr S\subset K'$ | passt zu `b_mul_sub_a_mul_piJ_mem_Kprime` und `aVec_mul_mem_Kprime` | übernommen (Quelle) |
| (2) | $j=(a_1h_1+a_2h_2,h_1,h_2)$ ist Syzygie, $\Theta(j)=c_1h_1+c_2h_2$, $\Gamma\Theta(j)$ hat die Zeilen $Q^{-1}j_i$ | hergeleitet (Prosa) |
| $H\to F^\Omega$ injektiv, $c_i^2h=0\Rightarrow h=0$ | aus (2), punktweise | hergeleitet (Prosa) |
| $u_\rho,w_\rho$ als Fehler von $(a_\rho h,\rho_1h,\rho_2h)$ | nachgerechnet, auf $H$ gilt $u_\lambda=u_1+tu_2$ | hergeleitet (Prosa) |
| $r_i\le R$ | generischer Rang des Büschels $u_1+tu_2$ auf $E$; steckt vermutlich in `GoodDirection` (sonst gäbe es `rank_EE_le` nicht) | übernommen (Quelle) |
| $\operatorname{rk}(h\in H\mapsto u_2(h)\vert_Y)\le\nu$ | aus dem Vorliegenden nicht ablesbar | **offen**, siehe Lücke L1 |

## 2. §3 Erster Angriff

- **§3.1.** Unter den Eckdaten ($R=T=0$, $E_0=E$, $\kappa_w=N$) komme ich Schritt für Schritt auf denselben Widerspruch. **hergeleitet (Prosa)**
  - Beide Projektionen von $\ker w$ sind injektiv, bei $\kappa_w=N$ also bijektiv auf $E$.
  - Auf dem Träger $I$ sind $c_1,c_2\neq0$, und $p_*=c_2/c_1$ liegt in $k$.
  - $E|_\Omega$ ist unter $p_*^2$ stabil. Frobenius ist injektiv, also trennt Interpolation die Niveaumengen.
  - Ein Stück $h$ zum Wert $\beta$ erfüllt $(c_2+\beta c_1)h=0$ überall, und (2) für $(\beta h,h)$ gibt $h=0$.
- Die Eckdaten selbst brauchen $2\nu\le S$ aus §5.2 und $r_w\le6v$ aus #1000. Das ist kein Zirkel, denn §5.2 benutzt §3 nicht.
- **§3.2.** Das Modell habe ich nachgerechnet: $c_1=C$, $c_2=CX$, $a_1c_2+a_2c_1=CT$, und die Tripel $(T^2f,X^2f,f)$ erfüllen Diagonalrelation und Quadratgleichung. Es ist nur ein Modell, wie die Notiz selbst sagt. **hergeleitet (Prosa)**

§3 geht in (1), (11) und (14) nicht ein.

## 3. §4.1 und §4.2

- **$\dim\mathcal P=D_S-A$.** Der Kern von $(f,g)\mapsto b_0f+g$ auf $\mathscr D_S$ ist $\{(f,b_0f): f\in\mathscr S,\ b_0f\in K'\}$. **hergeleitet (Prosa)**
- **Paarzugehörigkeit.** Mit der Syzygie gilt allgemein
  $$b_0u_B(j)+w_B(j)=c_1(\pi(j_1)+b_0j_1)+c_2(\pi(j_2)+b_0j_2),$$
  also null auf $Y$. $u_B(j)\in\mathscr S$ folgt aus der ersten Ableitung (`total_value`, `moving_brent_range`). **übernommen (Quelle)**, die Formel **hergeleitet (Prosa)**
- **Zweiter Fehler auf dem Kern des ersten.** `moving_second_brent_range'` sagt in der beigelegten Datei genau $w_B(\ker u_B)\subseteq\mathscr S\cap U$, ohne Voraussetzung an die Charakteristik. **übernommen (Quelle)**
- **(3) und (4).** (3) folgt aus der Formel oben mit $j=(a_\rho h,\rho_1h,\rho_2h)$. In (4) heben sich auf $\Omega$ die $b_0$-Terme auf, auf $Y$ sind beide Seiten null. **hergeleitet (Prosa)**
- **(5).** Ausmultipliziert bleibt $a_1\pi(a_2h)+a_2\pi(a_1h)+(a_1c_2+a_2c_1)h$, und $a_1c_2+a_2c_1=a_1b_2+a_2b_1$. **hergeleitet (Prosa)**
- **(6).** $c_\lambda^2h$ und $c_2c_\lambda h$ sind Bilder von $(c_\lambda\psi(a_\lambda h),c_\lambda\psi(h),u_\lambda(h),0)$ und $(c_2\psi(a_\lambda h),c_2\psi(h),0,u_\lambda(h))$. Die Abbildung $(h,g,f)\mapsto c_\lambda(c_\lambda h+c_2g+f)$ auf $W'\oplus W'\oplus U_S$ ist injektiv: Kürzen auf $\Omega$, Null auf $Y$, dann (2) für $(h,th+g)$. **hergeleitet (Prosa)**

## 4. §4.3 Lemma, Schritt für Schritt

**Schritt 1, gemischte Syzygie.**
- $j_\times(h)=(0,a_2h,a_1h)$ liegt in $J^3$, weil $h\in H$, und ist Syzygie wegen $2a_1a_2h=0$.
- $f=u_2(h)$ ist erster Fehler von $(a_2h,0,h)$, liegt also in $\mathscr S\cap K'$. Mit $f|_Y=0$ ist $f\in U_S$.
- Wegen $u_\lambda(h)=0$ gibt (5) $a_\lambda f=u_B(j_\times(h))\in\mathscr S\cap K'$. Der $Y$-Teil ist $a_\lambda\cdot f|_Y=0$, also $a_\lambda f\in U_S\subseteq\mathcal P$.
- $\Phi(a_\lambda f,f,0,0)=2a_\lambda f=0$.

**hergeleitet (Prosa)**

**Schritt 2, beide zweiten Fehler.**
- Für $k\in P_0$ verschwinden $u_2(k)$ und $u_\lambda(k)$ global. Das sind die ersten Fehler von $(a_2k,0,k)$ und $(a_\lambda k,k,tk)$, beide in $J^3_0$.
- Nach `moving_second_brent_range'` liegen $w_2(k)$ und $w_\lambda(k)$ in $U_S$.
- (3) gibt $w_\rho(k)=c_\rho\psi(k)$ mit demselben $p=\psi(k)$ in beiden Richtungen.
- $\Phi(0,0,c_2p,c_\lambda p)=0$.

**hergeleitet (Prosa)** auf **übernommen (Quelle)**

**Schritt 3, Injektivität.** $\iota$ ist direkt auf $(f,p)$ definiert. Die Urbilder dienen nur der Zugehörigkeit, die Abbildung ist also wohldefiniert und linear. Die Koordinaten 2 und 4 sind $(f,c_\lambda p)$. Da $p$ auf $\Omega$ getragen ist und $c_\lambda$ dort nirgends verschwindet, folgt Injektivität. **hergeleitet (Prosa)**

**Schritt 4, Dimension.** $P_0=\{h\in H:u_1(h)=u_2(h)=0\}$, also $P_0\cap E=E_0$. Dafür genügt $\lambda_1\neq0$. Die Zählung $\dim P-\dim P_0+\dim P_0-\dim E_0$ stimmt. **hergeleitet (Prosa)**

Rang und Kern werden in derselben äußeren Summe der Dimension $2(D_S-A)+2u_S$ gezählt. Eine Doppelzählung finde ich nicht.

## 5. §4.4 Paarraumzeile

- $\dim E_0=N-a_*$ und $a_*\ge R$. **hergeleitet (Prosa)**
- Der Schnitt mit $\ker u_\lambda$ kostet auf $H$ höchstens $\epsilon$. **hergeleitet (Prosa)**
- „Danach höchstens $\nu$“ für $u_2(h)|_Y=0$: hier liegt **Lücke L1**.
- Gegeben $\dim P\ge n-\epsilon-\nu$ folgt (7) aus (6) und dem Lemma. Die Rechnung stimmt, und (1) folgt mit $a_*\ge R$. **hergeleitet (Prosa)**

## 6. §5

**§5.1.**
- (8) und (9) stimmen zeilenweise mit `zertifikat_354_73.py` überein. **übernommen (Quelle)**
- $B+R\le\epsilon+u_S$ und (10) habe ich nachgerechnet. **hergeleitet (Prosa)**
- $R\le A$ folgt direkt: für $h\in E$ ist $b_0u_\lambda(h)=w_\lambda(h)\in K'$. **hergeleitet (Prosa)**

**§5.2, Eingang (11).**
- **$k_0\le N-a_*+4v+q_Y$.** Das ist `ret0_v` in der beigelegten Datei, mit $N_0=\dim E_0$. Die Kette `ret15` bis `ret19`, `H2_of_moves`, `alphaE_le_v` habe ich in der Datei mitgelesen. **übernommen (Quelle)**
- **$\delta+p_r\le k_0+3a_*$.** $\mathscr D_0$ ist der Kern von $f\mapsto((u_1f_0,u_2f_0),u_2f_1,u_1f_2)$ auf $\mathscr D'$. Die Ränge sind höchstens $a_*$, $a_*-r_1$, $a_*-r_2$. **hergeleitet (Prosa)**
- **$a_*+T\le R+p_r$.** Der Kern von $(x_1,x_2)\mapsto x_1+tx_2$ auf dem Bild von $(u_1,u_2)|_E$ bettet über $x_2$ in $u_1(E)\cap u_2(E)$ ein. Das braucht $t\ne0$. **hergeleitet (Prosa)**
- Mit $p_r\le2R$ folgt (11). Die alte Zeile 11 hat also Rest mindestens $2\nu$. Sie hat Gewicht 5 in $5S$, also $2\nu\le S$. Das passt zur C1-Korrektur: die 14 Zeilen allein erzwingen $\nu=0$ nicht, (11) tut es bei $S=0$. **hergeleitet (Prosa)**
- (12) habe ich nachgerechnet. **hergeleitet (Prosa)**

**§5.3.**
- (13), die Elimination und (14) habe ich von Hand nachgerechnet.
- Die 19 Gewichte habe ich spaltenweise summiert und erhalte $94x-24m-5v-180e-70h_*-5\nu-15A$.
- Der LP-Punkt in Einheiten $m/47$ erfüllt alle Zeilen, nur N0+ hat Rest 6.
- $S\ge6m/47$ und die Differenzen $6/3431$, $6/16685$ stimmen.

**hergeleitet (Prosa)**

**§6.** Der Rest am alten Rand ist $-6m/73-v/2$, und $73v\le94S-12m$ folgt aus (14). **hergeleitet (Prosa)**

## 7. Lücken mit Ort und Reparatur

**L1. Richtungsbedingung für $u_2|_Y$.** Ort: §2, letzter Absatz, benutzt in §4.4, Satz 1. **offen**

Die Aussage ist eine Bedingung an $t$, keine Folge der übrigen Eigenschaften. Zwei Reparaturen:

- **(a) Zusätzliche Bedingung an $t$.** Sei $\rho_2=\operatorname{rk}(u_2|_Y$ auf $H)$. Ein $\rho_2$-Minor von $u_2|_Y$, der nicht verschwindet, ist der Leitkoeffizient des entsprechenden Minors von $(u_1+tu_2)|_Y$ als Polynom in $t$. Außerhalb endlich vieler $t$ gilt also $\operatorname{rk}(u_\lambda|_Y$ auf $H)\ge\rho_2$, und $H\subseteq H_\lambda$ gibt $\rho_2\le\nu$. Dasselbe Argument liefert $r_i\le R$.
- **(b) Zweite Richtung statt $e_2$.** Die Form $a_\rho u_\sigma+a_\sigma u_\rho$ ist alternierend, also gleich $\det(\rho,\sigma)\,u_B(j_\times)$. Man kann $u_2,c_2$ durch $u_\mu,c_\mu$ mit generischem $\mu$ ersetzen. (2) trägt weiter, weil $(c_\lambda,c_\mu)$ eine invertierbare Kombination von $(c_1,c_2)$ ist.

Offen bleibt, ob `GoodDirection` die Bedingung schon enthält und ob die alten Zeilen für alle $t$ außerhalb einer endlichen Menge gelten. Davon gehe ich aus, kann es aber nicht einsehen. Für Lean heißt das: `GoodDirection` erweitern oder eine eigene Hypothese führen.

**L2. Abgleich von $D_S$ und $A$ mit `dS` und `aS`.** Ort: §4.1 und Skriptzeile 15. **offen**

Die Prosa ist in sich geschlossen, wenn $A$ die Kerndimension aus §4.1 ist; $R\le A$ gilt dann direkt (siehe §6 oben). Für $D_S$ ist die Definition mit $D_S\le u+d+q$ verträglich, über $\dim\{f\in\mathscr S:b_0f\in K''\}=d$. Der wörtliche Abgleich mit `SlopePairSpace.lean` steht aus.

**L3. `ret20` und `ret21`.** Ort: §5.2. Die Datei lag nicht vor. Die Aussagen sind in §6 oben nachgebaut. Die Voraussetzungen $t\ne0$ und $r_i\le R$ gehören ausdrücklich in den Text.

**L4. Redaktionell.**
- $\mathcal P$, $P$, $p$ (Wert von $\psi$), $p$ (Abbildung), $p_r$, $p_*$ sowie $k$ (Körper und Element von $P_0$) kollidieren.
- In §4.3 fehlt der Satz, dass $\iota$ unabhängig von den Urbildern definiert ist.
- §3.1 sollte den Vorgriff auf §5.2 als solchen kennzeichnen.

## 8. Verträglichkeit mit der Decke 1722/355

- **Geltungsbereich.** Meine Decke betrifft die 14 alten Zeilen bei beliebiger Verschärfung von Zeile 11. (★) ist eine Identität dieser Zeilen und bleibt bestehen.
- **(11) allein bringt keine Steigung.** Die alte Randstrecke mit $\nu=0$ erfüllt die verschärfte Zeile 11 mit Rest null. Es bleibt bei 354/73.
- **Der Deckenpunkt verletzt Zeile 15.** In Einheiten $m/355$ ist $2s+B=612$ gegen $2D_S+u_S+\epsilon=588$, also Rest $-24$. Der Gewinn über 1722/355 kommt allein aus der neuen Zeile. **hergeleitet (Prosa)**
- **(★) am neuen LP-Punkt.** In Einheiten $m/47$: $355r-1722m=6$, $4\delta=24$, rechts $k_{12}t_{12}=5\cdot6=30$. Stimmt.
- **(K) als Route.** Mit $\eta=24/73$, $C=188/73$ gibt meine Formel aus §5 nur $354/73+48/75409\approx4{,}84995$, also unter der Decke. Der Satz „durch 1722/355 gedeckelt“ in meiner Notiz gilt für diese Route weiter. Für die Steigung in Charakteristik 2 insgesamt gilt er nicht mehr, sobald Zeile 15 dazukommt.

## 9. Beobachtung: (1) scheint nicht an Charakteristik 2 zu hängen

Die Vorzeichenbuchhaltung habe ich nur skizziert:
- $j_\times=(0,-a_2h,a_1h)$,
- $a_\rho u_\sigma-a_\sigma u_\rho$ ist antisymmetrisch,
- Kernelemente $(-a_\lambda f,f,0,0)$ und $(0,0,-c_2p,c_\lambda p)$,
- (4) mit Vorzeichen; `moving_second_brent_range'` ist ohnehin frei von der Charakteristik.

Wenn das trägt, gilt Zeile 15 auch bei $2\ne0$. Dort ist $\delta=0$, und der neue LP-Punkt verletzt LPQ ($36\le30$). Das LP aus Zeile 15 und $\delta=0$ läge dann über 1722/355. Den Wert habe ich nicht berechnet. **offen.** Das wäre zugleich ein billiger Test gegen die oberen Schranken.

## 10. Vorschläge

- **Messung.** Zeile (7) ist vollständig berechenbar. Am 69er, am 79er und an kleinen $m$ getrennt ausgeben:
  - $n,s,B,a_*,A,D_S,u_S,\epsilon,\nu$,
  - $\dim P$, $\dim E_0$, $\operatorname{rk}\Phi$, $\dim\ker\Phi$,
  - $\operatorname{rk}(u_2|_Y$ auf $H)$ zur Kontrolle von L1,
  - für (11): $\delta,N,v,q_Y,R,T$.
- **Lean.** Das Lemma als Injektion in $\ker\Phi$, davor L1 als eigene Aussage über die Richtung.
- **LP.** Zeile 15 mit $\delta=0$ für Charakteristik $\ne2$ (Abschnitt 9).

## 11. Urteil je Eingang

- **Eingang (1), Paarraumzeile:** **trägt mit Reparatur.** Das Lemma §4.3 und die Rechnung in §4.4 halten. Zu schließen ist L1, die Schranke für $u_2|_Y$ auf $H$; die Reparatur ist Variante (a) oder (b). L2 ist ein Abgleich, keine inhaltliche Lücke.
- **Eingang (11), RET ohne $2\nu$:** **trägt.** Voraussetzungen sind `ret0_v` (übernommen (Quelle)), $t\ne0$ und $r_i\le R$.
- **Folgerung $47r\ge228m$:** folgt aus (1), (11) und den übernommenen alten Zeilen durch die Rechnung in §5.3. Sie hängt an L1 und am Abgleich L2 und ist nicht an Verfahren gemessen.
