Außerhalb der Stufen, ungeprüft, kein Status.

# Rechnerkontrollen zu rk ρ bei m = 11: Kegelschnittlage und die Abbildung J_{c,d}

## §0. Lesestand und Ergebnis

**übernommen (Quelle)** — Lesestand: `main` bei b27d91f. Gelesen wurden `CLAUDE.md`, die Gliederung und Abschnitt 5 von `PROTOKOLL.md`, der Auftrag `erkundung/astra-lage-10/auftrag-m11-kegelschnitt.md`, `erkundung/astra-lage-10/openrouter/astra-m11-rho.md` (Astra), `erkundung/fable-m11/fable-m11-rho-antwort.md` (Fable), `erkundung/fable-m11/pruefung-instanz.py` sowie `claudecode-m11-dinv.py` und `claudecode-m11-dinv.md` unter `erkundung/steigung-150-31/quadratisch/`. In `versuche/` gibt es keinen Eintrag zu diesem Gegenstand. `STATUS.md`, `LOG.md`, `pruefvermerke/` und die Prüfungsdateien unter `erkundung/astra-lage-10/` und `erkundung/fable-m11/` wurden nicht gelesen. Die Prosa von Astra und Fable ist ungeprüft. Sie wird hier nur als Quelle der Definitionen und der Instanz benutzt.

**offen** — Ergebnis in Kürze, alles Rechnerbefunde und kein Argument:

1. Fables Instanz: Die zwölf projektiven Normalen liegen auf **keinem** Kegelschnitt, weder glatt noch singulär. Elf liegen auf dem glatten Kegelschnitt $n_0n_2=n_1^2$, die Normale der Stelle β (∝ $e_1$) nicht. Über ℚ, GF(32003), GF(2⁴) und GF(2⁸) gilt jeweils $(u,\dim D_{\rm inv},\operatorname{rk}\rho)=(3,12,3)$. Die Instanz ist also ein Beispiel außerhalb der Kegelschnittlage mit $\operatorname{rk}\rho=3$.
2. Positivkontrolle bestanden: 51 zulässige Lagen mit Normalen auf einem glatten Kegelschnitt, alle mit $u=3$ und $\dim D_{\rm inv}=15\ge12$. Die vorhandenen Funktionen bestätigen das über GF(32003) in allen 20 Lagen.
3. 1490 zulässige Lagen mit $u=3$, Normalen auf keinem Kegelschnitt: $\operatorname{rk}\rho\in\{3,4,5,6,7\}$, nie $\le2$. $\operatorname{rk}J_{c,d}\le8$ kommt vor, über großen Körpern selten, über kleinen Körpern häufig. Ein gemeinsamer Kern von $L_c,L_d$ trat in genau einer Ebene einer einzigen Lage auf (GF(3)). Dort ist $\operatorname{rk}J\le8$. Eine Verletzung von Astras Relation (1) trat nicht auf.
4. Die vorhandenen Funktionen decken die Fassung mit sechs Stellen nicht ab. Mit den verallgemeinerten Funktionen des neuen Skripts: 1269 zulässige (2,1)-Systeme, $\operatorname{rk}\rho\in\{4,5\}$, nie $\le2$.

Eine Lage mit $\operatorname{rk}\rho\le2$ trat nicht auf. Der Schritt „stoppen und mit einem zweiten Rangprogramm nachrechnen“ wurde daher nicht ausgelöst.

## §1. Verfahren

**offen** — Befehl aus dem Wurzelverzeichnis:

```
python3 -B erkundung/astra-lage-10/m11-kontrollen.py
```

Exitcode 0, Laufzeit 5 min 24 s (ein Rechenblock), sha256 der Skriptdatei `f42c9b2537bc9c1a64bebfb4a45ca71417e769e33b54940773f65c7a72b9721d`. Das Skript nutzt nur die Standardbibliothek und feste Startwerte. Mit dem Argument `1`, `2`, `3` oder `4` (auch kombiniert, etwa `13`) läuft nur der jeweilige Teil.

**hergeleitet (Prosa)** — Rechenweise. Alle Ränge werden exakt durch Gauß-Elimination bestimmt, über ℚ mit `fractions.Fraction`, über GF(p) mit Restklassen und über GF(2^k) mit Log-Tabellen zum primitiven Modul $x^4+x+1$ bzw. $x^8+x^4+x^3+x^2+1$. Gleitkomma kommt nicht vor. Die Körper sind ℚ, GF(32003) (mittleres p), GF(2⁴) und GF(2⁸); in Teil 3 zusätzlich GF(3) und GF(5), in Teil 4 zusätzlich GF(2³) und GF(3).

**hergeleitet (Prosa)** — Die Objekte sind wie in `claudecode-m11-dinv.md` erklärt, für $N$ Stellen und $\dim V=2N/3$. Zulässigkeit wird wie in `check()` geprüft: Paare unabhängig, $\dim V$ richtig, $\mathcal L$ bijektiv, die $n_iu_l$ unabhängig. Dabei ist $U_H:=U_{\max}$ mit vorgeschriebener Dimension. Je Lage berechnet das Skript $D_{\rm inv}$ aus $\mathcal L^{-1}$, dazu $\mathcal T$ und $\mathcal K=U^3\oplus nF^N$. $\operatorname{rk}\rho$ wird auf zwei Wegen bestimmt: als $\operatorname{rk}(\mathcal K+\{e_i\times t\})-\operatorname{rk}\mathcal K$ und als Rang der Blockmatrix $[L_0\,|\,L_1\,|\,L_2]$. Dabei ist $L_i$ die Matrix von $[t]\mapsto e_i\times t$ von einem Komplement von $U^3$ in $\mathcal T$ nach $(F^N)^3/\mathcal K$, in Koordinaten über eine Basis des Annullators von $\mathcal K$. Geprüft werden in jeder Lage $\dim\mathcal T=N$, die Bijektivität von $n\cdot$ auf $\mathcal T$, $\dim\mathcal K=3u+N$, die Formel $\dim D_{\rm inv}=3u+\operatorname{rk}\rho$ und die Gleichheit beider ρ-Ränge. Die Spalte „Kontrollfehler“ zählt Abweichungen.

**hergeleitet (Prosa)** — Weiter gilt $L_c=\sum_ic_iL_i$, und $\dim(\ker L_c\cap\ker L_d)$ ist der Kerndefekt der gestapelten Matrix $\binom{L_c}{L_d}$. $J_{c,d}$ ist die $N\times 3u$-Matrix mit den Spalten $n_d^2u_l$, $-n_cn_du_l$, $n_c^2u_l$. Ihr Rang hängt nur von der Ebene $\langle c,d\rangle$ ab: $n_c^2,n_cn_d,n_d^2$ und die entsprechenden Monome zu einer anderen Basis der Ebene gehen durch eine invertierbare Matrix auseinander hervor, in jeder Charakteristik. Dasselbe gilt für $\ker L_c\cap\ker L_d$, denn ein gemeinsamer Kern liegt im Kern jeder Kombination. Die Paare aus einem Raster werden daher nach der Ebene (normierte Normale $c\times d$) zusammengefasst. Gezählt werden die Ebenen.

**hergeleitet (Prosa)** — Raster der Richtungen $c$ (projektive Punkte, erster von null verschiedener Eintrag 1):
- ℚ und GF(32003): Einträge in $\{-2,\dots,2\}$; 31 Richtungen, 465 Paare, 153 Ebenen.
- GF(2⁸): Einträge aus den Elementen mit Bitmuster 0 bis 3; 21 Richtungen, 210 Paare, 61 Ebenen.
- GF(2³), GF(3), GF(2⁴), GF(5): **alle** rationalen Punkte von $\mathbb P^2$ und damit alle rationalen Ebenen (73, 13, 273, 31).

Dazu kommen je Lage zehn zufällige Paare (in Teil 1 zwanzig). Für jede Ebene prüft das Skript Astras Relation (1): Ist $\ker L_c\cap\ker L_d\neq0$, muss $\operatorname{rk}J_{c,d}<3u$ sein.

**hergeleitet (Prosa)** — Kegelschnitt-Test: Die zwölf Normalen gehen als Zeilen $(x^2,y^2,z^2,xy,xz,yz)$ in eine Matrix. Ihr Kern ist der Raum der Kegelschnitte durch alle Normalen. Bei Kerndimension 1 ist der Kegelschnitt $ax^2+by^2+cz^2+dxy+exz+fyz$ genau dann glatt, wenn $4abc+def-af^2-be^2-cd^2\ne0$. Das ist die halbe Diskriminante und gilt auch in Charakteristik 2. Bei Kerndimension ≥ 2 testet das Skript kleine Kombinationen. Der Fall trat nur in Teil 4 über kleinen Körpern auf und spielt dort keine Rolle.

**hergeleitet (Prosa)** — Die vorhandenen Funktionen aus `claudecode-m11-dinv.py` werden wie in `pruefung-instanz.py` geladen. Sie dienen über Primkörpern als unabhängige Gegenrechnung von $(u,\dim D_{\rm inv},\operatorname{rk}\rho)$. Das betrifft Fables Instanz über GF(32003) und GF(2³¹−1), die Positivkontrolle über GF(32003) und alle Lagen aus Teil 3 über GF(32003), GF(3) und GF(5). Über ℚ und GF(2^k) können sie nicht rechnen, weil sie auf ganzzahlige Restklassen modulo einer Primzahl festgelegt sind. Dort rechnen nur die neuen, körperunabhängigen Funktionen.

## §2. Kontrolle 1: Fables Instanz

**offen** — Instanz nach Fable §2 mit $x_\omega=1,\dots,9$ und $p=q=1$. Über ℚ und GF(32003) ist $r=2$. In Charakteristik 2 ist $2=0$; dort sind $x_\omega$ die Elemente mit Bitmuster 1 bis 9, und $r$ ist das Element mit Bitmuster 2 (also $x$), damit $p\ne qr$. Befund:

| Körper | $(u,\dim D_{\rm inv},\operatorname{rk}\rho)$ | verschiedene Normalen | Kegelschnitte durch alle 12 | größte Teilmenge auf einem Kegelschnitt |
|---|---|---|---|---|
| ℚ | (3, 12, 3) | 12 | keiner | 11 (ohne β), glatt |
| GF(32003) | (3, 12, 3) | 12 | keiner | 11 (ohne β), glatt |
| GF(2⁴) | (3, 12, 3) | 8 | keiner | 11 (ohne β), glatt |
| GF(2⁸) | (3, 12, 3) | 12 | keiner | 11 (ohne β), glatt |

Die vorhandenen Funktionen geben über GF(32003) und GF(2³¹−1) ebenfalls (3, 12, 3).

**hergeleitet (Prosa)** — Das passt zur Handrechnung. Die neun Normalen $(1,-x^3,x^6)$ liegen auf dem glatten Kegelschnitt $C:n_0n_2=n_1^2$. Von den Normalen $-pe_0,-qe_1,re_2$ des Dreierblocks liegen $e_0$ und $e_2$ auf $C$, $e_1$ nicht. Jeder Kegelschnitt durch alle zwölf Normalen enthält mindestens fünf verschiedene Punkte von $C$. Nach Bézout ist er dann gleich $C$, weil $C$ irreduzibel ist. Er kann also $e_1$ nicht enthalten. Mindestens fünf verschiedene Punkte gibt es in allen vier Körpern: über ℚ, GF(32003) und GF(2⁸) zwölf verschiedene Normalen, über GF(2⁴) fünf verschiedene Werte von $x^3$ und dazu $e_0,e_2$.

**offen** — Antwort auf Kontrolle 1: **nein**. Die Instanz liegt außerhalb der Kegelschnittlage und hat $\operatorname{rk}\rho=3$, in Charakteristik 0, in ungerader Charakteristik und in Charakteristik 2. Astras Kegelschnitt-Schranke ist auf diese Instanz nicht anwendbar. Ob die Schranke innerhalb der Kegelschnittlage scharf ist, bleibt offen. Alle Kegelschnittlagen aus §3 haben $\operatorname{rk}\rho=6$.

**offen** — $J_{c,d}$ und $L_c$ bei dieser Instanz:
- Richtungen mit $\ker L_c\ne0$: über ℚ und GF(32003) genau 15 der 31 Rasterrichtungen. Das sind genau die Rasterpunkte mit einer Nullkoordinate, passend zu Fables Angabe, dass (L) genau auf den drei Ebenen $c_0c_1c_2=0$ scheitert. Über GF(2⁴) sind es 48 von 273, über GF(2⁸) 12 von 21.
- Ein gemeinsamer Kern von $L_c$ und $L_d$ kam in keiner Rasterebene vor, auch nicht über GF(2⁴) mit allen 273 Ebenen. Der Kern von $L_c$ wandert also innerhalb jeder Ausnahmeebene mit $c$.
- $\operatorname{rk}J_{c,d}$: über ℚ und GF(32003) 9 in 152 Ebenen und 8 in einer, der Ebene mit Normale $(1,-1,1)$. Über GF(2⁸) ist der Rang 8 in 3 von 61 Ebenen. Über GF(2⁴) verteilt er sich auf die Werte 6/7/8/9 mit 1/34/52/186 Ebenen.

## §3. Kontrolle 2: Positivkontrolle

**hergeleitet (Prosa)** — Konstruktion (Familie `gen_conic`). Zwölf verschiedene Stellen $t_\omega$, ein Polynom $a(t)$ vom Grad 4, Polynome $\alpha,\beta,\gamma,\delta$ vom Grad ≤ 1 und Stellengewichte $\mu_\omega,\lambda_\omega\ne0$. Damit
$$A=\mu\,(\alpha P_0+\beta P_1),\quad B=\mu\,(\gamma P_0+\delta P_1),\qquad P_0=(a,-1,0),\ P_1=(0,a,-1),$$
$U_H=\lambda\cdot\{\deg\le2\}$ und $V=\mu\lambda\cdot\{\deg\le7\}$. Es gilt $P_0\times P_1=(1,a,a^2)$, also $n=\mu^2(\alpha\delta-\beta\gamma)\,(1,a,a^2)$. Die Ebene an der Stelle ω ist $x_0+a_\omega x_1+a_\omega^2x_2=0$, Astras Beispiel, und die Normalen liegen auf dem glatten Kegelschnitt $n_0n_2=n_1^2$. Bei jeder zweiten Lage wird zusätzlich ein konstantes $G\in GL_3$ angewandt. Dann ist $n'=\det G\cdot G^{-\mathsf T}n$, und die Normalen liegen auf dem Bild des Kegelschnitts, wieder glatt. Ob $\mathcal L$ bijektiv ist und $u=3$ gilt, prüft das Skript in jeder Lage. Grad 4 für $a$ und Grad 1 für $\alpha,\dots,\delta$ sind so gewählt, dass $\kappa$ bijektiv sein kann ($g_0+ag_1+a^2g_2$ mit $\deg g_j\le3$ füllt die Polynome vom Grad ≤ 11) und $U_{\max}$ nicht automatisch vierdimensional wird.

**offen** — Befund (Startwerte fest):

| Körper | Versuche | zulässig | $(u,\dim D_{\rm inv},\operatorname{rk}\rho)$ | Kegelschnitt-Test | vorhandene Funktionen |
|---|---|---|---|---|---|
| ℚ | 6 | 6 | (3, 15, 6) ×6 | eindeutig, glatt ×6 | – |
| GF(32003) | 20 | 20 | (3, 15, 6) ×20 | eindeutig, glatt ×20 | (3, 15, 6) ×20 |
| GF(2⁴) | 20 | 7 | (3, 15, 6) ×7 | eindeutig, glatt ×7 | – |
| GF(2⁸) | 20 | 18 | (3, 15, 6) ×18 | eindeutig, glatt ×18 | – |

Die nicht zulässigen Versuche über GF(2^k) scheiterten an „Paar abhängig“: $\alpha\delta-\beta\gamma$ hat dort eine Nullstelle unter den $t_\omega$. Kontrollfehler: 0.

**offen** — Antwort auf Kontrolle 2: bestanden. $\dim D_{\rm inv}\ge12$ gilt in allen 51 zulässigen Kegelschnittlagen, auch in Charakteristik 2. Die Rechnung wurde fortgesetzt. Die Kontrolle prüft Astras Ungleichung nur in einer Familie. Gleichheit $\dim D_{\rm inv}=12$ kam in dieser Familie nicht vor. $J_{c,d}$ hat in diesen Lagen über ℚ, GF(32003) und GF(2⁸) in allen Rasterebenen Rang 9. Über GF(2⁴) hat es in 6 von 1911 Ebenen Rang 8. Gemeinsame Kerne von $L_c,L_d$: keine.

## §4. Kontrolle 3: Rang von $J_{c,d}$ außerhalb der Kegelschnittlage

**hergeleitet (Prosa)** — Familien, nachgebaut aus `claudecode-m11-dinv.py` und körperunabhängig geschrieben:
- Fable-Familie: Fables 9+3-Konstruktion mit zufälligen verschiedenen $x_\omega$, zufälligen $p,q,r\ne0$ mit $p\ne qr$ und einem zufälligen konstanten $G$.
- G3a, G3b: Segre-Punktmodelle mit einer bzw. zwei bilinearen Relationen.
- R526, R425: Kurvenmodelle.
- „Grade (…)“: Polynommodelle mit vorgeschriebenen Graden; sie erzwingen $U^{(0)}\supsetneq U_{\max}$.
- Segre-Schnitte: Zufallsschnitte der Segre-Varietät, nur über kleinen Körpern.

Nur Lagen mit $u=\dim U_{\max}=3$ zählen als zulässig.

**offen** — Ergebnis: In allen 1490 zulässigen Lagen liegen die Normalen auf **keinem** Kegelschnitt. Kontrollfehler: 0. Über GF(32003), GF(3) und GF(5) stimmt $(u,\dim D_{\rm inv},\operatorname{rk}\rho)$ in allen 520 Lagen mit den vorhandenen Funktionen überein. Lagen mit $\operatorname{rk}\rho\le2$: keine.

| Körper | Lagen | rk ρ (Anzahl Lagen) | rk J über alle Rasterebenen (Anzahl Ebenen) | Ebenen mit gemeinsamem Kern |
|---|---|---|---|---|
| ℚ | 70 | 3: 10, 6: 20, 7: 40 | 8: 1, 9: 10709 | 0 |
| GF(32003) | 420 | 3: 60, 6: 120, 7: 240 | 9: 64260 | 0 |
| GF(2⁴), alle 273 Ebenen | 480 | 3: 60, 5: 3, 6: 165, 7: 252 | 6: 244, 7: 1551, 8: 3661, 9: 125584 | 0 |
| GF(2⁸) | 420 | 3: 60, 6: 120, 7: 240 | 8: 15, 9: 25605 | 0 |
| GF(3), alle 13 Ebenen | 40 | 4: 7, 5: 15, 6: 17, 7: 1 | 6: 6, 7: 76, 8: 264, 9: 174 | 1 |
| GF(5), alle 31 Ebenen | 60 | 4: 1, 5: 15, 6: 39, 7: 5 | 6: 2, 7: 18, 8: 248, 9: 1592 | 0 |
| Summe | 1490 | 3: 190, 4: 8, 5: 33, 6: 481, 7: 778 | 6: 252, 7: 1645, 8: 4189, 9: 227924 | 1 |

Je Familie (Lagen je Körper ℚ / GF(32003) / GF(2⁴) / GF(2⁸)): Fable-Familie 10/60/60/60, immer $\operatorname{rk}\rho=3$. G3a und G3b je 10/60/60/60, $\operatorname{rk}\rho=6$, über GF(2⁴) je einmal 5. R526, R425 und beide Gradmodelle je 10/60/60/60, immer $\operatorname{rk}\rho=7$. Segre-Schnitte: 60 über GF(2⁴), 40 über GF(3) und 60 über GF(5). Bei den zufälligen Paaren hat $J$ über ℚ und GF(32003) stets Rang 9. Über GF(2⁸) ist das bis auf 3 Paare der Fable-Familie so. Über GF(2⁴) kommen Ränge 6 bis 8 vor allem in der Fable-Familie vor (203 von 598 Paaren), in G3b und R526 nur bei 2 bzw. 1 Paar. Über GF(3) und GF(5) sind sie häufig. Gemeinsamer Kern bei zufälligen Paaren: nie.

**offen** — Befunde zu $J_{c,d}$:
1. Lagen, in denen $J_{c,d}$ für mindestens eine Rasterebene Rang ≤ 8 hat, gibt es. Über ℚ ist es eine von 70 (Fable-Familie). Über GF(32003) ist es keine von 420, über GF(2⁸) sind es 15 von 420 (alle aus der Fable-Familie). Über den kleinen Körpern sind es viele. Keine dieser Lagen hat $\operatorname{rk}\rho\le2$. Der kleinste Wert in diesen Lagen ist $\operatorname{rk}\rho=3$ (Fable-Familie).
2. Der Rangabfall von $J_{c,d}$ geht fast nie mit einem gemeinsamen Kern einher: 6086 Ebenen mit $\operatorname{rk}J\le8$, aber nur eine mit $\ker L_c\cap\ker L_d\ne0$. Als Kandidatenkriterium für $\operatorname{rk}\rho\le2$ ist $\operatorname{rk}J\le8$ daher sehr grob.
3. Die einzige Ebene mit gemeinsamem Kern liegt in einer Lage über GF(3) mit $\operatorname{rk}\rho=4$. Sie ist eine von sieben Ebenen dieser Lage mit $\operatorname{rk}J\le8$. Dort ist $\dim(\ker L_c\cap\ker L_d)=1$ und $\operatorname{rk}J\le8$, wie (1) verlangt. Das ist der einzige Fall, in dem die Prämisse von (1) eintrat. Verletzungen von (1): 0 in allen Teilen.
4. Für $\operatorname{rk}\rho\le1$ müsste $J_{c,d}$ nach Astra für **jede** Ebene Rang ≤ 8 haben. Über ℚ, GF(32003) und GF(2⁸) kam das nie vor. Über GF(2⁴) hatten höchstens 104 von 273 Ebenen Rangabfall. Über GF(3) hatten zwei Lagen in allen 13 rationalen Ebenen Rangabfall, beide mit $\operatorname{rk}\rho=5$. Über so kleinen Körpern ist der Test über rationale Ebenen also kein Ersatz für die Bedingung über dem algebraischen Abschluss.

**offen** — Grenzen. Die Raster über ℚ, GF(32003) und GF(2⁸) erfassen nur endlich viele Ebenen. Eine Ebene mit Rangabfall, die nur über einer Körpererweiterung existiert, sieht die Rechnung nicht. Die Familien sind dieselben Modellklassen wie in den früheren Suchen. Lagen mit $\operatorname{rk}\rho=3$ entstanden nur aus der Fable-Familie, also aus Blocksummen. Unzerlegbare Lagen mit $\operatorname{rk}\rho\le4$ gab es nur über GF(3) und GF(5).

## §5. Kontrolle 4: sechs Stellen, $\dim V=4$, $u=1$

**hergeleitet (Prosa)** — Die vorhandenen Funktionen decken diese Fassung nicht ab. In `claudecode-m11-dinv.py` sind zwölf Stellen und $\dim V=8$ fest eingebaut: `pair_matrix` (24×24, Index `8*i+c`), `u_max` und `space_T` (Länge 12 bzw. 36), `check` (verlangt $\operatorname{rk}U_H=3$ und $\operatorname{rk}V=8$) und `analyse`. Außerdem rechnen sie nur modulo einer Primzahl. Es fehlen also Funktionen mit beliebiger Stellenzahl $N$, $\dim V=2N/3$ und vorgeschriebenem $\dim U_{\max}$. Das neue Skript enthält solche Funktionen (`admissible`, `analyse`, `space_T`, `u_max` mit Parameter $N$). Mit ihnen wurde Kontrolle 3 für (2,1) wiederholt. Diese Funktionen sind dieselben, die in Teil 3 bei $N=12$ mit den vorhandenen Funktionen übereinstimmen. Bei $N=6$ hat sie niemand gegengerechnet.

**hergeleitet (Prosa)** — Erzeugung (`gen_21`): $V$ ist ein zufälliger vierdimensionaler Teilraum von $F^6$. $A_j,B_j$ werden zufällig in $V$ gewählt, also $1\in U_{\max}$. In der Hälfte der Fälle folgt eine Umskalierung $V\mapsto\lambda V$ mit Stellengewichten $\lambda$. Zulässig heißt hier: Paare unabhängig, $\mathcal L:V^3\to F^{12}$ bijektiv, $\dim U_{\max}=1$ und $n_0u,n_1u,n_2u$ unabhängig. Nach Fable §3 lässt sich jedes (2,1)-System, dessen $U_{\max}$ von einem Vektor ohne Nullkoordinate erzeugt wird, durch Umskalieren auf $u_0=1$ bringen. Eine stellenweise Umskalierung ändert keine der gemessenen Dimensionen. Die Stichprobe erfasst damit diese Klasse, Systeme mit Nullkoordinate in $u_0$ dagegen nicht. Hier ist $\dim\mathcal T/U^3=3$, $\rho$ geht von $F^9$ nach $F^9$, $\dim D_{\rm inv}=3+\operatorname{rk}\rho$, und $J_{c,d}$ geht von $F^3$ nach $F^6$. Das Gegenstück zu „Rang ≤ 8“ ist hier $\operatorname{rk}J\le2$. Dass Relation (1) auch bei $N=6$ gilt, ist nicht hergeleitet. Gezählt wurden nur Verletzungen.

**offen** — Befund. Kontrollfehler: 0, Verletzungen von (1): 0, Systeme mit $\operatorname{rk}\rho\le2$: keine.

| Körper | Ebenen | zulässige Systeme | rk ρ | rk J über alle Rasterebenen | gemeinsamer Kern |
|---|---|---|---|---|---|
| ℚ | 153 | 20 | 5: 20 | 3: 3060 | 0 |
| GF(32003) | 153 | 200 | 5: 200 | 3: 30600 | 0 |
| GF(2⁴) | alle 273 | 300 | 4: 17, 5: 283 | 2: 15, 3: 81885 | 0 |
| GF(2⁸) | 61 | 200 | 5: 200 | 3: 12200 | 0 |
| GF(2³) | alle 73 | 300 | 4: 53, 5: 247 | 2: 80, 3: 21820 | 0 |
| GF(3) | alle 13 | 249 | 4: 162, 5: 87 | 2: 261, 3: 2976 | 0 |

Über GF(3) brach die Suche nach 3000 Versuchen ab, mit 249 statt 300 Systemen.

**offen** — Die Aussage (2,1) ist damit nicht entschieden. Zufällige Systeme sind allgemeine Lagen. Ein Gegenbeispiel müsste nach Fable §6 und Astra eine Sonderlage sein, und gezielte Sonderlagen wurden für (2,1) nicht erzeugt.

## §6. Zusammenfassung der Laufzeit und des Verbrauchs

**offen** — Ein Rechenblock: Gesamtlauf 324 s, davon Teil 3 etwa 300 s. Dazu kamen Vorläufe der einzelnen Teile beim Schreiben des Skripts, zusammen unter zehn Minuten. Keine Subagenten, keine Fremdmodelle.

## §7. Rohausgabe

```
Teil 1: Fables Instanz (x = 1..9, p = q = 1, r = 2; in GF(2^k) r = Element 2)
  Q: (u, dim D_inv, rk rho) = (3, 12, 3), rk rho zweiter Weg 3, verschiedene projektive Normalen 12
    Kegelschnitte durch alle zwoelf Normalen: Dimension 0; groesste Teilmenge auf einem Kegelschnitt: 11 Normalen (ohne Stellen (10,), glatt: True)
    Raster int2: 31 Richtungen, 465 Paare, 153 Ebenen; rk J: {8: 1, 9: 152}
    Ebenen mit rk J <= 8 (Normale c x d): [('1', '-1', '1')]
    Ebenen mit gemeinsamem Kern von L_c, L_d: []
    Richtungen mit ker L_c != 0 im Raster: {15: 1}  Verletzungen von (1): 0  Zeit 0.2 s
  GF(32003): (u, dim D_inv, rk rho) = (3, 12, 3), rk rho zweiter Weg 3, verschiedene projektive Normalen 12
    Kegelschnitte durch alle zwoelf Normalen: Dimension 0; groesste Teilmenge auf einem Kegelschnitt: 11 Normalen (ohne Stellen (10,), glatt: True)
    Raster int2: 31 Richtungen, 465 Paare, 153 Ebenen; rk J: {8: 1, 9: 152}
    Ebenen mit rk J <= 8 (Normale c x d): [('1', '32002', '1')]
    Ebenen mit gemeinsamem Kern von L_c, L_d: []
    Richtungen mit ker L_c != 0 im Raster: {15: 1}  Verletzungen von (1): 0  Zeit 0.1 s
    vorhandene Funktionen (GF(32003)): (True, 'zulaessig', (3, 12, 3))
  GF(2^4): (u, dim D_inv, rk rho) = (3, 12, 3), rk rho zweiter Weg 3, verschiedene projektive Normalen 8
    Kegelschnitte durch alle zwoelf Normalen: Dimension 0; groesste Teilmenge auf einem Kegelschnitt: 11 Normalen (ohne Stellen (10,), glatt: True)
    Raster all: 273 Richtungen, 37128 Paare, 273 Ebenen; rk J: {6: 1, 7: 34, 8: 52, 9: 186}
    Ebenen mit rk J <= 8 (Normale c x d): [('1', 'd', '0'), ('1', '2', '0'), ('1', '5', '0'), ('1', '4', '0'), ('1', '3', '0'), ('1', '0', 'f'), ('1', '0', 'c'), ('1', '0', 'a'), ('1', '0', '8'), ('1', '1', '1'), ('1', 'b', 'b'), ('1', 'a', 'a'), ('1', '3', '3'), ('0', '1', '9'), ('1', '1', '9'), ('1', '5', 'b'), ('1', '4', '2'), ('1', '3', '8'), ('0', '1', 'e'), ('1', '4', 'd'), ('1', '9', '7'), ('1', '2', 'f'), ('1', '5', '3'), ('1', 'b', '8'), ('0', '1', 'd'), ('1', '4', '1'), ('1', '2', '9'), ('1', '8', '2'), ('1', '5', 'c'), ('1', '3', '4'), ('0', '1', 'b'), ('1', '3', 'e'), ('1', '2', '5'), ('1', '4', 'a'), ('1', '7', '4'), ('1', '6', '1'), ('1', '8', 'd'), ('1', 'f', 'b'), ('1', 'd', '5'), ('1', 'b', '4'), ('1', 'a', '9'), ('1', 'c', 'e'), ('1', '4', 'b'), ('1', 'e', '2'), ('1', '9', '3'), ('1', 'd', '7'), ('1', 'f', 'a'), ('1', '6', '4'), ('1', 'b', '3'), ('1', '7', 'e'), ('1', 'f', 'd'), ('1', 'c', 'b'), ('1', 'a', '7'), ('1', 'e', 'f'), ('1', 'b', 'd'), ('1', '9', '6'), ('1', 'c', 'f'), ('1', '7', '2'), ('1', '1', 'c'), ('1', 'e', '4'), ('0', '1', '5'), ('1', '8', 'e'), ('1', '6', 'd'), ('1', 'f', '6'), ('1', '3', 'f'), ('1', 'd', 'c'), ('1', '1', '5'), ('1', 'e', '6'), ('1', '9', '5'), ('1', '7', '3'), ('1', 'a', '8'), ('1', 'f', '9'), ('1', '6', 'b'), ('1', '8', '6'), ('1', 'c', '5'), ('1', 'b', 'a'), ('1', '7', '9'), ('1', 'a', 'd'), ('1', 'c', '7'), ('1', '2', '6'), ('1', '9', '8'), ('1', '5', 'e'), ('1', 'b', '7'), ('1', 'd', '2'), ('1', '8', 'c'), ('1', '6', '5'), ('1', '9', '4')]
    Ebenen mit gemeinsamem Kern von L_c, L_d: []
    Richtungen mit ker L_c != 0 im Raster: {48: 1}  Verletzungen von (1): 0  Zeit 0.2 s
  GF(2^8): (u, dim D_inv, rk rho) = (3, 12, 3), rk rho zweiter Weg 3, verschiedene projektive Normalen 12
    Kegelschnitte durch alle zwoelf Normalen: Dimension 0; groesste Teilmenge auf einem Kegelschnitt: 11 Normalen (ohne Stellen (10,), glatt: True)
    Raster lab4: 21 Richtungen, 210 Paare, 61 Ebenen; rk J: {8: 3, 9: 58}
    Ebenen mit rk J <= 8 (Normale c x d): [('1', '1', '1'), ('1', '2', '1'), ('1', '7a', 'f4')]
    Ebenen mit gemeinsamem Kern von L_c, L_d: []
    Richtungen mit ker L_c != 0 im Raster: {12: 1}  Verletzungen von (1): 0  Zeit 0.0 s
  vorhandene Funktionen, GF(2^31-1): (True, 'zulaessig', (3, 12, 3))

Teil 2: Positivkontrolle, Normalen auf einem glatten Kegelschnitt
  Q: (u, dim D_inv, rk rho): {(3, 15, 6): 6}; Kegelschnitt (Dimension, glatt): {(1, True): 6}; Zeit 6.1 s
  J_{c,d} in diesen Lagen, Raster int2 (153 Ebenen)
    Versuche: {'zulaessig': 6}
    zulaessige Lagen: 6  rk rho: {6: 6}  dim D_inv: {15: 6}
    Normalen: {'Kegelschnitt, glatt': 6}  Kontrollfehler: 0
    Rasterrichtungen c mit ker L_c != 0 (Zahl je Lage): {0: 6}
    rk J, zufaellige Paare: {9: 60}  dim(ker L_c cap ker L_d): {0: 60}
    rk J, Rasterebenen: {9: 918}  dim(ker L_c cap ker L_d): {0: 918}
    Ebenen mit Rangabfall von J je Lage: {0: 6}
    (rk rho, Ebenen mit Rangabfall von J, Ebenen mit gemeinsamem Kern): {(6, 0, 0): 6}
    Verletzungen von (1): 0  Lagen mit rk rho <= 2: 0
  GF(32003): (u, dim D_inv, rk rho): {(3, 15, 6): 20}; Kegelschnitt (Dimension, glatt): {(1, True): 20}; Zeit 2.1 s
  J_{c,d} in diesen Lagen, Raster int2 (153 Ebenen)
    Versuche: {'zulaessig': 20}
    zulaessige Lagen: 20  rk rho: {6: 20}  dim D_inv: {15: 20}
    Normalen: {'Kegelschnitt, glatt': 20}  Kontrollfehler: 0
    Rasterrichtungen c mit ker L_c != 0 (Zahl je Lage): {0: 20}
    rk J, zufaellige Paare: {9: 200}  dim(ker L_c cap ker L_d): {0: 200}
    rk J, Rasterebenen: {9: 3060}  dim(ker L_c cap ker L_d): {0: 3060}
    Ebenen mit Rangabfall von J je Lage: {0: 20}
    (rk rho, Ebenen mit Rangabfall von J, Ebenen mit gemeinsamem Kern): {(6, 0, 0): 20}
    Verletzungen von (1): 0  Lagen mit rk rho <= 2: 0
    vorhandene Funktionen (u, dim D_inv, rk rho): {(3, 15, 6): 20}
  GF(2^4): (u, dim D_inv, rk rho): {'nicht zulaessig: Paar abhaengig': 13, (3, 15, 6): 7}; Kegelschnitt (Dimension, glatt): {(1, True): 7}; Zeit 0.7 s
  J_{c,d} in diesen Lagen, Raster all (273 Ebenen)
    Versuche: {'zulaessig': 7}
    zulaessige Lagen: 7  rk rho: {6: 7}  dim D_inv: {15: 7}
    Normalen: {'Kegelschnitt, glatt': 7}  Kontrollfehler: 0
    Rasterrichtungen c mit ker L_c != 0 (Zahl je Lage): {1: 5, 2: 1, 3: 1}
    rk J, zufaellige Paare: {9: 70}  dim(ker L_c cap ker L_d): {0: 70}
    rk J, Rasterebenen: {8: 6, 9: 1905}  dim(ker L_c cap ker L_d): {0: 1911}
    Ebenen mit Rangabfall von J je Lage: {0: 5, 2: 1, 4: 1}
    (rk rho, Ebenen mit Rangabfall von J, Ebenen mit gemeinsamem Kern): {(6, 0, 0): 5, (6, 2, 0): 1, (6, 4, 0): 1}
    Verletzungen von (1): 0  Lagen mit rk rho <= 2: 0
  GF(2^8): (u, dim D_inv, rk rho): {(3, 15, 6): 18, 'nicht zulaessig: Paar abhaengig': 2}; Kegelschnitt (Dimension, glatt): {(1, True): 18}; Zeit 0.7 s
  J_{c,d} in diesen Lagen, Raster lab4 (61 Ebenen)
    Versuche: {'zulaessig': 18}
    zulaessige Lagen: 18  rk rho: {6: 18}  dim D_inv: {15: 18}
    Normalen: {'Kegelschnitt, glatt': 18}  Kontrollfehler: 0
    Rasterrichtungen c mit ker L_c != 0 (Zahl je Lage): {0: 18}
    rk J, zufaellige Paare: {9: 180}  dim(ker L_c cap ker L_d): {0: 180}
    rk J, Rasterebenen: {9: 1098}  dim(ker L_c cap ker L_d): {0: 1098}
    Ebenen mit Rangabfall von J je Lage: {0: 18}
    (rk rho, Ebenen mit Rangabfall von J, Ebenen mit gemeinsamem Kern): {(6, 0, 0): 18}
    Verletzungen von (1): 0  Lagen mit rk rho <= 2: 0
  Positivkontrolle bestanden: True

Teil 3: Rang von J_{c,d} fuer zufaellige zulaessige Lagen mit u = 3
 Q: Raster int2, 31 Richtungen, 465 Paare, 153 Ebenen
  Fable-Familie (9+3, zufaellig, G)  (Zeit 4.0 s)
    Versuche: {'zulaessig': 10}
    zulaessige Lagen: 10  rk rho: {3: 10}  dim D_inv: {12: 10}
    Normalen: {'keiner': 10}  Kontrollfehler: 0
    Rasterrichtungen c mit ker L_c != 0 (Zahl je Lage): {0: 6, 1: 2, 5: 2}
    rk J, zufaellige Paare: {9: 100}  dim(ker L_c cap ker L_d): {0: 100}
    rk J, Rasterebenen: {8: 1, 9: 1529}  dim(ker L_c cap ker L_d): {0: 1530}
    Ebenen mit Rangabfall von J je Lage: {0: 9, 1: 1}
    (rk rho, Ebenen mit Rangabfall von J, Ebenen mit gemeinsamem Kern): {(3, 0, 0): 9, (3, 1, 0): 1}
    Verletzungen von (1): 0  Lagen mit rk rho <= 2: 0
  G3a  (Zeit 13.4 s)
    Versuche: {'zulaessig': 10}
    zulaessige Lagen: 10  rk rho: {6: 10}  dim D_inv: {15: 10}
    Normalen: {'keiner': 10}  Kontrollfehler: 0
    Rasterrichtungen c mit ker L_c != 0 (Zahl je Lage): {0: 10}
    rk J, zufaellige Paare: {9: 100}  dim(ker L_c cap ker L_d): {0: 100}
    rk J, Rasterebenen: {9: 1530}  dim(ker L_c cap ker L_d): {0: 1530}
    Ebenen mit Rangabfall von J je Lage: {0: 10}
    (rk rho, Ebenen mit Rangabfall von J, Ebenen mit gemeinsamem Kern): {(6, 0, 0): 10}
    Verletzungen von (1): 0  Lagen mit rk rho <= 2: 0
  G3b  (Zeit 14.4 s)
    Versuche: {'zulaessig': 10}
    zulaessige Lagen: 10  rk rho: {6: 10}  dim D_inv: {15: 10}
    Normalen: {'keiner': 10}  Kontrollfehler: 0
    Rasterrichtungen c mit ker L_c != 0 (Zahl je Lage): {0: 10}
    rk J, zufaellige Paare: {9: 100}  dim(ker L_c cap ker L_d): {0: 100}
    rk J, Rasterebenen: {9: 1530}  dim(ker L_c cap ker L_d): {0: 1530}
    Ebenen mit Rangabfall von J je Lage: {0: 10}
    (rk rho, Ebenen mit Rangabfall von J, Ebenen mit gemeinsamem Kern): {(6, 0, 0): 10}
    Verletzungen von (1): 0  Lagen mit rk rho <= 2: 0
  R526  (Zeit 13.7 s)
    Versuche: {'zulaessig': 10}
    zulaessige Lagen: 10  rk rho: {7: 10}  dim D_inv: {16: 10}
    Normalen: {'keiner': 10}  Kontrollfehler: 0
    Rasterrichtungen c mit ker L_c != 0 (Zahl je Lage): {0: 10}
    rk J, zufaellige Paare: {9: 100}  dim(ker L_c cap ker L_d): {0: 100}
    rk J, Rasterebenen: {9: 1530}  dim(ker L_c cap ker L_d): {0: 1530}
    Ebenen mit Rangabfall von J je Lage: {0: 10}
    (rk rho, Ebenen mit Rangabfall von J, Ebenen mit gemeinsamem Kern): {(7, 0, 0): 10}
    Verletzungen von (1): 0  Lagen mit rk rho <= 2: 0
  R425  (Zeit 17.9 s)
    Versuche: {'zulaessig': 10}
    zulaessige Lagen: 10  rk rho: {7: 10}  dim D_inv: {16: 10}
    Normalen: {'keiner': 10}  Kontrollfehler: 0
    Rasterrichtungen c mit ker L_c != 0 (Zahl je Lage): {0: 10}
    rk J, zufaellige Paare: {9: 100}  dim(ker L_c cap ker L_d): {0: 100}
    rk J, Rasterebenen: {9: 1530}  dim(ker L_c cap ker L_d): {0: 1530}
    Ebenen mit Rangabfall von J je Lage: {0: 10}
    (rk rho, Ebenen mit Rangabfall von J, Ebenen mit gemeinsamem Kern): {(7, 0, 0): 10}
    Verletzungen von (1): 0  Lagen mit rk rho <= 2: 0
  Grade (5,4,4,5,4,4)  (Zeit 10.0 s)
    Versuche: {'zulaessig': 10}
    zulaessige Lagen: 10  rk rho: {7: 10}  dim D_inv: {16: 10}
    Normalen: {'keiner': 10}  Kontrollfehler: 0
    Rasterrichtungen c mit ker L_c != 0 (Zahl je Lage): {1: 10}
    rk J, zufaellige Paare: {9: 100}  dim(ker L_c cap ker L_d): {0: 100}
    rk J, Rasterebenen: {9: 1530}  dim(ker L_c cap ker L_d): {0: 1530}
    Ebenen mit Rangabfall von J je Lage: {0: 10}
    (rk rho, Ebenen mit Rangabfall von J, Ebenen mit gemeinsamem Kern): {(7, 0, 0): 10}
    Verletzungen von (1): 0  Lagen mit rk rho <= 2: 0
  Grade (5,3,4,5,4,3)  (Zeit 9.9 s)
    Versuche: {'zulaessig': 10}
    zulaessige Lagen: 10  rk rho: {7: 10}  dim D_inv: {16: 10}
    Normalen: {'keiner': 10}  Kontrollfehler: 0
    Rasterrichtungen c mit ker L_c != 0 (Zahl je Lage): {1: 10}
    rk J, zufaellige Paare: {9: 100}  dim(ker L_c cap ker L_d): {0: 100}
    rk J, Rasterebenen: {9: 1530}  dim(ker L_c cap ker L_d): {0: 1530}
    Ebenen mit Rangabfall von J je Lage: {0: 10}
    (rk rho, Ebenen mit Rangabfall von J, Ebenen mit gemeinsamem Kern): {(7, 0, 0): 10}
    Verletzungen von (1): 0  Lagen mit rk rho <= 2: 0
 GF(32003): Raster int2, 31 Richtungen, 465 Paare, 153 Ebenen
  Fable-Familie (9+3, zufaellig, G)  (Zeit 3.5 s)
    Versuche: {'zulaessig': 60}
    zulaessige Lagen: 60  rk rho: {3: 60}  dim D_inv: {12: 60}
    Normalen: {'keiner': 60}  Kontrollfehler: 0
    Abgleich mit den vorhandenen Funktionen (gleiches (u, dim D_inv, rk rho)): {True: 60}
    Rasterrichtungen c mit ker L_c != 0 (Zahl je Lage): {0: 59, 1: 1}
    rk J, zufaellige Paare: {9: 600}  dim(ker L_c cap ker L_d): {0: 600}
    rk J, Rasterebenen: {9: 9180}  dim(ker L_c cap ker L_d): {0: 9180}
    Ebenen mit Rangabfall von J je Lage: {0: 60}
    (rk rho, Ebenen mit Rangabfall von J, Ebenen mit gemeinsamem Kern): {(3, 0, 0): 60}
    Verletzungen von (1): 0  Lagen mit rk rho <= 2: 0
  G3a  (Zeit 5.3 s)
    Versuche: {'zulaessig': 60}
    zulaessige Lagen: 60  rk rho: {6: 60}  dim D_inv: {15: 60}
    Normalen: {'keiner': 60}  Kontrollfehler: 0
    Abgleich mit den vorhandenen Funktionen (gleiches (u, dim D_inv, rk rho)): {True: 60}
    Rasterrichtungen c mit ker L_c != 0 (Zahl je Lage): {0: 60}
    rk J, zufaellige Paare: {9: 600}  dim(ker L_c cap ker L_d): {0: 600}
    rk J, Rasterebenen: {9: 9180}  dim(ker L_c cap ker L_d): {0: 9180}
    Ebenen mit Rangabfall von J je Lage: {0: 60}
    (rk rho, Ebenen mit Rangabfall von J, Ebenen mit gemeinsamem Kern): {(6, 0, 0): 60}
    Verletzungen von (1): 0  Lagen mit rk rho <= 2: 0
  G3b  (Zeit 5.6 s)
    Versuche: {'zulaessig': 60}
    zulaessige Lagen: 60  rk rho: {6: 60}  dim D_inv: {15: 60}
    Normalen: {'keiner': 60}  Kontrollfehler: 0
    Abgleich mit den vorhandenen Funktionen (gleiches (u, dim D_inv, rk rho)): {True: 60}
    Rasterrichtungen c mit ker L_c != 0 (Zahl je Lage): {0: 60}
    rk J, zufaellige Paare: {9: 600}  dim(ker L_c cap ker L_d): {0: 600}
    rk J, Rasterebenen: {9: 9180}  dim(ker L_c cap ker L_d): {0: 9180}
    Ebenen mit Rangabfall von J je Lage: {0: 60}
    (rk rho, Ebenen mit Rangabfall von J, Ebenen mit gemeinsamem Kern): {(6, 0, 0): 60}
    Verletzungen von (1): 0  Lagen mit rk rho <= 2: 0
  R526  (Zeit 5.1 s)
    Versuche: {'zulaessig': 60}
    zulaessige Lagen: 60  rk rho: {7: 60}  dim D_inv: {16: 60}
    Normalen: {'keiner': 60}  Kontrollfehler: 0
    Abgleich mit den vorhandenen Funktionen (gleiches (u, dim D_inv, rk rho)): {True: 60}
    Rasterrichtungen c mit ker L_c != 0 (Zahl je Lage): {0: 60}
    rk J, zufaellige Paare: {9: 600}  dim(ker L_c cap ker L_d): {0: 600}
    rk J, Rasterebenen: {9: 9180}  dim(ker L_c cap ker L_d): {0: 9180}
    Ebenen mit Rangabfall von J je Lage: {0: 60}
    (rk rho, Ebenen mit Rangabfall von J, Ebenen mit gemeinsamem Kern): {(7, 0, 0): 60}
    Verletzungen von (1): 0  Lagen mit rk rho <= 2: 0
  R425  (Zeit 5.5 s)
    Versuche: {'zulaessig': 60}
    zulaessige Lagen: 60  rk rho: {7: 60}  dim D_inv: {16: 60}
    Normalen: {'keiner': 60}  Kontrollfehler: 0
    Abgleich mit den vorhandenen Funktionen (gleiches (u, dim D_inv, rk rho)): {True: 60}
    Rasterrichtungen c mit ker L_c != 0 (Zahl je Lage): {0: 60}
    rk J, zufaellige Paare: {9: 600}  dim(ker L_c cap ker L_d): {0: 600}
    rk J, Rasterebenen: {9: 9180}  dim(ker L_c cap ker L_d): {0: 9180}
    Ebenen mit Rangabfall von J je Lage: {0: 60}
    (rk rho, Ebenen mit Rangabfall von J, Ebenen mit gemeinsamem Kern): {(7, 0, 0): 60}
    Verletzungen von (1): 0  Lagen mit rk rho <= 2: 0
  Grade (5,4,4,5,4,4)  (Zeit 5.9 s)
    Versuche: {'zulaessig': 60}
    zulaessige Lagen: 60  rk rho: {7: 60}  dim D_inv: {16: 60}
    Normalen: {'keiner': 60}  Kontrollfehler: 0
    Abgleich mit den vorhandenen Funktionen (gleiches (u, dim D_inv, rk rho)): {True: 60}
    Rasterrichtungen c mit ker L_c != 0 (Zahl je Lage): {1: 60}
    rk J, zufaellige Paare: {9: 600}  dim(ker L_c cap ker L_d): {0: 600}
    rk J, Rasterebenen: {9: 9180}  dim(ker L_c cap ker L_d): {0: 9180}
    Ebenen mit Rangabfall von J je Lage: {0: 60}
    (rk rho, Ebenen mit Rangabfall von J, Ebenen mit gemeinsamem Kern): {(7, 0, 0): 60}
    Verletzungen von (1): 0  Lagen mit rk rho <= 2: 0
  Grade (5,3,4,5,4,3)  (Zeit 5.5 s)
    Versuche: {'zulaessig': 60}
    zulaessige Lagen: 60  rk rho: {7: 60}  dim D_inv: {16: 60}
    Normalen: {'keiner': 60}  Kontrollfehler: 0
    Abgleich mit den vorhandenen Funktionen (gleiches (u, dim D_inv, rk rho)): {True: 60}
    Rasterrichtungen c mit ker L_c != 0 (Zahl je Lage): {1: 60}
    rk J, zufaellige Paare: {9: 600}  dim(ker L_c cap ker L_d): {0: 600}
    rk J, Rasterebenen: {9: 9180}  dim(ker L_c cap ker L_d): {0: 9180}
    Ebenen mit Rangabfall von J je Lage: {0: 60}
    (rk rho, Ebenen mit Rangabfall von J, Ebenen mit gemeinsamem Kern): {(7, 0, 0): 60}
    Verletzungen von (1): 0  Lagen mit rk rho <= 2: 0
 GF(2^4): Raster all, 273 Richtungen, 37128 Paare, 273 Ebenen
  Fable-Familie (9+3, zufaellig, G)  (Zeit 3.3 s)
    Versuche: {'zulaessig': 60}
    zulaessige Lagen: 60  rk rho: {3: 60}  dim D_inv: {12: 60}
    Normalen: {'keiner': 60}  Kontrollfehler: 0
    Rasterrichtungen c mit ker L_c != 0 (Zahl je Lage): {48: 60}
    rk J, zufaellige Paare: {6: 15, 7: 64, 8: 124, 9: 395}  dim(ker L_c cap ker L_d): {0: 598}
    rk J, Rasterebenen: {6: 244, 7: 1551, 8: 3627, 9: 10958}  dim(ker L_c cap ker L_d): {0: 16380}
    Ebenen mit Rangabfall von J je Lage: {48: 1, 77: 4, 87: 27, 90: 5, 91: 5, 98: 4, 100: 8, 102: 2, 104: 4}
    (rk rho, Ebenen mit Rangabfall von J, Ebenen mit gemeinsamem Kern): {(3, 48, 0): 1, (3, 77, 0): 4, (3, 87, 0): 27, (3, 90, 0): 5, (3, 91, 0): 5, (3, 98, 0): 4, (3, 100, 0): 8, (3, 102, 0): 2, (3, 104, 0): 4}
    Verletzungen von (1): 0  Lagen mit rk rho <= 2: 0
  G3a  (Zeit 4.9 s)
    Versuche: {'zulaessig': 60, 'Paar abhaengig': 4, 'L nicht bijektiv': 14}
    zulaessige Lagen: 60  rk rho: {5: 1, 6: 59}  dim D_inv: {14: 1, 15: 59}
    Normalen: {'keiner': 60}  Kontrollfehler: 0
    Rasterrichtungen c mit ker L_c != 0 (Zahl je Lage): {0: 15, 1: 30, 2: 6, 3: 8, 18: 1}
    rk J, zufaellige Paare: {9: 600}  dim(ker L_c cap ker L_d): {0: 600}
    rk J, Rasterebenen: {8: 7, 9: 16373}  dim(ker L_c cap ker L_d): {0: 16380}
    Ebenen mit Rangabfall von J je Lage: {0: 56, 1: 2, 2: 1, 3: 1}
    (rk rho, Ebenen mit Rangabfall von J, Ebenen mit gemeinsamem Kern): {(5, 2, 0): 1, (6, 0, 0): 56, (6, 1, 0): 2, (6, 3, 0): 1}
    Verletzungen von (1): 0  Lagen mit rk rho <= 2: 0
  G3b  (Zeit 5.0 s)
    Versuche: {'zulaessig': 60, 'L nicht bijektiv': 5, 'Paar abhaengig': 1}
    zulaessige Lagen: 60  rk rho: {5: 1, 6: 59}  dim D_inv: {14: 1, 15: 59}
    Normalen: {'keiner': 60}  Kontrollfehler: 0
    Rasterrichtungen c mit ker L_c != 0 (Zahl je Lage): {0: 22, 1: 26, 2: 3, 3: 8, 18: 1}
    rk J, zufaellige Paare: {8: 2, 9: 596}  dim(ker L_c cap ker L_d): {0: 598}
    rk J, Rasterebenen: {8: 7, 9: 16373}  dim(ker L_c cap ker L_d): {0: 16380}
    Ebenen mit Rangabfall von J je Lage: {0: 53, 1: 7}
    (rk rho, Ebenen mit Rangabfall von J, Ebenen mit gemeinsamem Kern): {(5, 0, 0): 1, (6, 0, 0): 52, (6, 1, 0): 7}
    Verletzungen von (1): 0  Lagen mit rk rho <= 2: 0
  R526  (Zeit 5.0 s)
    Versuche: {'zulaessig': 60, 'Paar abhaengig': 3, 'L nicht bijektiv': 5}
    zulaessige Lagen: 60  rk rho: {7: 60}  dim D_inv: {16: 60}
    Normalen: {'keiner': 60}  Kontrollfehler: 0
    Rasterrichtungen c mit ker L_c != 0 (Zahl je Lage): {0: 58, 1: 2}
    rk J, zufaellige Paare: {8: 1, 9: 598}  dim(ker L_c cap ker L_d): {0: 599}
    rk J, Rasterebenen: {8: 4, 9: 16376}  dim(ker L_c cap ker L_d): {0: 16380}
    Ebenen mit Rangabfall von J je Lage: {0: 56, 1: 4}
    (rk rho, Ebenen mit Rangabfall von J, Ebenen mit gemeinsamem Kern): {(7, 0, 0): 56, (7, 1, 0): 4}
    Verletzungen von (1): 0  Lagen mit rk rho <= 2: 0
  R425  (Zeit 4.9 s)
    Versuche: {'zulaessig': 60, 'Paar abhaengig': 3, 'L nicht bijektiv': 8}
    zulaessige Lagen: 60  rk rho: {7: 60}  dim D_inv: {16: 60}
    Normalen: {'keiner': 60}  Kontrollfehler: 0
    Rasterrichtungen c mit ker L_c != 0 (Zahl je Lage): {0: 58, 1: 2}
    rk J, zufaellige Paare: {9: 599}  dim(ker L_c cap ker L_d): {0: 599}
    rk J, Rasterebenen: {8: 2, 9: 16378}  dim(ker L_c cap ker L_d): {0: 16380}
    Ebenen mit Rangabfall von J je Lage: {0: 58, 1: 2}
    (rk rho, Ebenen mit Rangabfall von J, Ebenen mit gemeinsamem Kern): {(7, 0, 0): 58, (7, 1, 0): 2}
    Verletzungen von (1): 0  Lagen mit rk rho <= 2: 0
  Grade (5,4,4,5,4,4)  (Zeit 4.9 s)
    Versuche: {'zulaessig': 60, 'Paar abhaengig': 2, 'L nicht bijektiv': 1}
    zulaessige Lagen: 60  rk rho: {7: 60}  dim D_inv: {16: 60}
    Normalen: {'keiner': 60}  Kontrollfehler: 0
    Rasterrichtungen c mit ker L_c != 0 (Zahl je Lage): {1: 60}
    rk J, zufaellige Paare: {9: 599}  dim(ker L_c cap ker L_d): {0: 599}
    rk J, Rasterebenen: {8: 1, 9: 16379}  dim(ker L_c cap ker L_d): {0: 16380}
    Ebenen mit Rangabfall von J je Lage: {0: 59, 1: 1}
    (rk rho, Ebenen mit Rangabfall von J, Ebenen mit gemeinsamem Kern): {(7, 0, 0): 59, (7, 1, 0): 1}
    Verletzungen von (1): 0  Lagen mit rk rho <= 2: 0
  Grade (5,3,4,5,4,3)  (Zeit 5.1 s)
    Versuche: {'zulaessig': 60, 'L nicht bijektiv': 7, 'Paar abhaengig': 2}
    zulaessige Lagen: 60  rk rho: {7: 60}  dim D_inv: {16: 60}
    Normalen: {'keiner': 60}  Kontrollfehler: 0
    Rasterrichtungen c mit ker L_c != 0 (Zahl je Lage): {1: 58, 2: 2}
    rk J, zufaellige Paare: {9: 599}  dim(ker L_c cap ker L_d): {0: 599}
    rk J, Rasterebenen: {8: 4, 9: 16376}  dim(ker L_c cap ker L_d): {0: 16380}
    Ebenen mit Rangabfall von J je Lage: {0: 56, 1: 4}
    (rk rho, Ebenen mit Rangabfall von J, Ebenen mit gemeinsamem Kern): {(7, 0, 0): 56, (7, 1, 0): 4}
    Verletzungen von (1): 0  Lagen mit rk rho <= 2: 0
  Segre-Schnitte, k in [2, 3, 4]  (Zeit 13.9 s)
    Versuche: {'dim U_max = 4': 99, 'zulaessig': 60, 'keine Daten': 90, 'L nicht bijektiv': 13, 'dim U_max = 5': 2, 'Paar abhaengig': 10, 'n_i u_l abhaengig': 1}
    zulaessige Lagen: 60  rk rho: {5: 1, 6: 47, 7: 12}  dim D_inv: {14: 1, 15: 47, 16: 12}
    Normalen: {'keiner': 60}  Kontrollfehler: 0
    Rasterrichtungen c mit ker L_c != 0 (Zahl je Lage): {0: 29, 1: 20, 2: 3, 3: 8}
    rk J, zufaellige Paare: {9: 596}  dim(ker L_c cap ker L_d): {0: 596}
    rk J, Rasterebenen: {8: 9, 9: 16371}  dim(ker L_c cap ker L_d): {0: 16380}
    Ebenen mit Rangabfall von J je Lage: {0: 54, 1: 4, 2: 1, 3: 1}
    (rk rho, Ebenen mit Rangabfall von J, Ebenen mit gemeinsamem Kern): {(5, 2, 0): 1, (6, 0, 0): 42, (6, 1, 0): 4, (6, 3, 0): 1, (7, 0, 0): 12}
    Verletzungen von (1): 0  Lagen mit rk rho <= 2: 0
 GF(2^8): Raster lab4, 21 Richtungen, 210 Paare, 61 Ebenen
  Fable-Familie (9+3, zufaellig, G)  (Zeit 1.2 s)
    Versuche: {'zulaessig': 60}
    zulaessige Lagen: 60  rk rho: {3: 60}  dim D_inv: {12: 60}
    Normalen: {'keiner': 60}  Kontrollfehler: 0
    Rasterrichtungen c mit ker L_c != 0 (Zahl je Lage): {0: 47, 1: 10, 2: 2, 5: 1}
    rk J, zufaellige Paare: {8: 3, 9: 597}  dim(ker L_c cap ker L_d): {0: 600}
    rk J, Rasterebenen: {8: 15, 9: 3645}  dim(ker L_c cap ker L_d): {0: 3660}
    Ebenen mit Rangabfall von J je Lage: {0: 45, 1: 15}
    (rk rho, Ebenen mit Rangabfall von J, Ebenen mit gemeinsamem Kern): {(3, 0, 0): 45, (3, 1, 0): 15}
    Verletzungen von (1): 0  Lagen mit rk rho <= 2: 0
  G3a  (Zeit 1.7 s)
    Versuche: {'zulaessig': 60, 'L nicht bijektiv': 1}
    zulaessige Lagen: 60  rk rho: {6: 60}  dim D_inv: {15: 60}
    Normalen: {'keiner': 60}  Kontrollfehler: 0
    Rasterrichtungen c mit ker L_c != 0 (Zahl je Lage): {0: 60}
    rk J, zufaellige Paare: {9: 600}  dim(ker L_c cap ker L_d): {0: 600}
    rk J, Rasterebenen: {9: 3660}  dim(ker L_c cap ker L_d): {0: 3660}
    Ebenen mit Rangabfall von J je Lage: {0: 60}
    (rk rho, Ebenen mit Rangabfall von J, Ebenen mit gemeinsamem Kern): {(6, 0, 0): 60}
    Verletzungen von (1): 0  Lagen mit rk rho <= 2: 0
  G3b  (Zeit 1.6 s)
    Versuche: {'zulaessig': 60}
    zulaessige Lagen: 60  rk rho: {6: 60}  dim D_inv: {15: 60}
    Normalen: {'keiner': 60}  Kontrollfehler: 0
    Rasterrichtungen c mit ker L_c != 0 (Zahl je Lage): {0: 60}
    rk J, zufaellige Paare: {9: 600}  dim(ker L_c cap ker L_d): {0: 600}
    rk J, Rasterebenen: {9: 3660}  dim(ker L_c cap ker L_d): {0: 3660}
    Ebenen mit Rangabfall von J je Lage: {0: 60}
    (rk rho, Ebenen mit Rangabfall von J, Ebenen mit gemeinsamem Kern): {(6, 0, 0): 60}
    Verletzungen von (1): 0  Lagen mit rk rho <= 2: 0
  R526  (Zeit 1.6 s)
    Versuche: {'zulaessig': 60}
    zulaessige Lagen: 60  rk rho: {7: 60}  dim D_inv: {16: 60}
    Normalen: {'keiner': 60}  Kontrollfehler: 0
    Rasterrichtungen c mit ker L_c != 0 (Zahl je Lage): {0: 60}
    rk J, zufaellige Paare: {9: 600}  dim(ker L_c cap ker L_d): {0: 600}
    rk J, Rasterebenen: {9: 3660}  dim(ker L_c cap ker L_d): {0: 3660}
    Ebenen mit Rangabfall von J je Lage: {0: 60}
    (rk rho, Ebenen mit Rangabfall von J, Ebenen mit gemeinsamem Kern): {(7, 0, 0): 60}
    Verletzungen von (1): 0  Lagen mit rk rho <= 2: 0
  R425  (Zeit 1.7 s)
    Versuche: {'zulaessig': 60}
    zulaessige Lagen: 60  rk rho: {7: 60}  dim D_inv: {16: 60}
    Normalen: {'keiner': 60}  Kontrollfehler: 0
    Rasterrichtungen c mit ker L_c != 0 (Zahl je Lage): {0: 60}
    rk J, zufaellige Paare: {9: 600}  dim(ker L_c cap ker L_d): {0: 600}
    rk J, Rasterebenen: {9: 3660}  dim(ker L_c cap ker L_d): {0: 3660}
    Ebenen mit Rangabfall von J je Lage: {0: 60}
    (rk rho, Ebenen mit Rangabfall von J, Ebenen mit gemeinsamem Kern): {(7, 0, 0): 60}
    Verletzungen von (1): 0  Lagen mit rk rho <= 2: 0
  Grade (5,4,4,5,4,4)  (Zeit 1.6 s)
    Versuche: {'zulaessig': 60}
    zulaessige Lagen: 60  rk rho: {7: 60}  dim D_inv: {16: 60}
    Normalen: {'keiner': 60}  Kontrollfehler: 0
    Rasterrichtungen c mit ker L_c != 0 (Zahl je Lage): {1: 60}
    rk J, zufaellige Paare: {9: 600}  dim(ker L_c cap ker L_d): {0: 600}
    rk J, Rasterebenen: {9: 3660}  dim(ker L_c cap ker L_d): {0: 3660}
    Ebenen mit Rangabfall von J je Lage: {0: 60}
    (rk rho, Ebenen mit Rangabfall von J, Ebenen mit gemeinsamem Kern): {(7, 0, 0): 60}
    Verletzungen von (1): 0  Lagen mit rk rho <= 2: 0
  Grade (5,3,4,5,4,3)  (Zeit 1.7 s)
    Versuche: {'zulaessig': 60}
    zulaessige Lagen: 60  rk rho: {7: 60}  dim D_inv: {16: 60}
    Normalen: {'keiner': 60}  Kontrollfehler: 0
    Rasterrichtungen c mit ker L_c != 0 (Zahl je Lage): {1: 60}
    rk J, zufaellige Paare: {9: 600}  dim(ker L_c cap ker L_d): {0: 600}
    rk J, Rasterebenen: {9: 3660}  dim(ker L_c cap ker L_d): {0: 3660}
    Ebenen mit Rangabfall von J je Lage: {0: 60}
    (rk rho, Ebenen mit Rangabfall von J, Ebenen mit gemeinsamem Kern): {(7, 0, 0): 60}
    Verletzungen von (1): 0  Lagen mit rk rho <= 2: 0
 GF(3): Raster all, 13 Richtungen, 78 Paare, 13 Ebenen
  Segre-Schnitte, k in [2, 3, 4, 5, 6]  (Zeit 41.3 s)
    Versuche: {'dim U_max = 5': 165, 'dim U_max = 4': 452, 'keine Daten': 7185, 'Paar abhaengig': 2410, 'L nicht bijektiv': 68, 'n_i u_l abhaengig': 84, 'dim U_max = 2': 25, 'zulaessig': 40, 'dim U_max = 6': 50}
    zulaessige Lagen: 40  rk rho: {4: 7, 5: 15, 6: 17, 7: 1}  dim D_inv: {13: 7, 14: 15, 15: 17, 16: 1}
    Normalen: {'keiner': 39, 'Kegelschnitt, nicht glatt': 1}  Kontrollfehler: 0
    Abgleich mit den vorhandenen Funktionen (gleiches (u, dim D_inv, rk rho)): {True: 40}
    Rasterrichtungen c mit ker L_c != 0 (Zahl je Lage): {0: 13, 1: 10, 2: 6, 4: 3, 5: 3, 6: 3, 7: 2}
    rk J, zufaellige Paare: {6: 4, 7: 48, 8: 181, 9: 103}  dim(ker L_c cap ker L_d): {0: 336}
    rk J, Rasterebenen: {6: 6, 7: 76, 8: 264, 9: 174}  dim(ker L_c cap ker L_d): {0: 519, 1: 1}
    Ebenen mit Rangabfall von J je Lage: {1: 1, 3: 2, 4: 2, 5: 5, 6: 1, 7: 1, 8: 1, 9: 6, 10: 7, 11: 9, 12: 3, 13: 2}
    (rk rho, Ebenen mit Rangabfall von J, Ebenen mit gemeinsamem Kern): {(4, 4, 0): 1, (4, 5, 0): 2, (4, 7, 1): 1, (4, 9, 0): 2, (4, 12, 0): 1, (5, 5, 0): 2, (5, 9, 0): 3, (5, 10, 0): 1, (5, 11, 0): 5, (5, 12, 0): 2, (5, 13, 0): 2, (6, 1, 0): 1, (6, 3, 0): 2, (6, 4, 0): 1, (6, 5, 0): 1, (6, 6, 0): 1, (6, 8, 0): 1, (6, 9, 0): 1, (6, 10, 0): 5, (6, 11, 0): 4, (7, 10, 0): 1}
    Verletzungen von (1): 0  Lagen mit rk rho <= 2: 0
 GF(5): Raster all, 31 Richtungen, 465 Paare, 31 Ebenen
  Segre-Schnitte, k in [2, 3, 4, 5, 6]  (Zeit 72.3 s)
    Versuche: {'dim U_max = 4': 223, 'Paar abhaengig': 246, 'keine Daten': 969, 'dim U_max = 7': 28, 'zulaessig': 60, 'dim U_max = 5': 33, 'L nicht bijektiv': 61, 'dim U_max = 2': 8, 'n_i u_l abhaengig': 34, 'dim U_max = 6': 8, 'dim U_max = 1': 2}
    zulaessige Lagen: 60  rk rho: {4: 1, 5: 15, 6: 39, 7: 5}  dim D_inv: {13: 1, 14: 15, 15: 39, 16: 5}
    Normalen: {'keiner': 60}  Kontrollfehler: 0
    Abgleich mit den vorhandenen Funktionen (gleiches (u, dim D_inv, rk rho)): {True: 60}
    Rasterrichtungen c mit ker L_c != 0 (Zahl je Lage): {0: 21, 1: 20, 2: 7, 3: 5, 4: 1, 6: 1, 7: 5}
    rk J, zufaellige Paare: {6: 2, 7: 1, 8: 73, 9: 506}  dim(ker L_c cap ker L_d): {0: 582}
    rk J, Rasterebenen: {6: 2, 7: 18, 8: 248, 9: 1592}  dim(ker L_c cap ker L_d): {0: 1860}
    Ebenen mit Rangabfall von J je Lage: {0: 14, 1: 14, 2: 6, 3: 5, 4: 3, 5: 1, 6: 1, 7: 3, 8: 2, 9: 1, 10: 1, 14: 1, 15: 1, 16: 3, 17: 1, 18: 3}
    (rk rho, Ebenen mit Rangabfall von J, Ebenen mit gemeinsamem Kern): {(4, 5, 0): 1, (5, 0, 0): 1, (5, 1, 0): 3, (5, 2, 0): 1, (5, 3, 0): 2, (5, 6, 0): 1, (5, 7, 0): 1, (5, 8, 0): 1, (5, 10, 0): 1, (5, 14, 0): 1, (5, 15, 0): 1, (5, 17, 0): 1, (5, 18, 0): 1, (6, 0, 0): 12, (6, 1, 0): 8, (6, 2, 0): 4, (6, 3, 0): 3, (6, 4, 0): 3, (6, 7, 0): 2, (6, 8, 0): 1, (6, 9, 0): 1, (6, 16, 0): 3, (6, 18, 0): 2, (7, 0, 0): 1, (7, 1, 0): 3, (7, 2, 0): 1}
    Verletzungen von (1): 0  Lagen mit rk rho <= 2: 0
  Summe rk rho: {3: 190, 4: 8, 5: 33, 6: 481, 7: 778}  Summe rk J ueber Rasterebenen: {6: 252, 7: 1645, 8: 4189, 9: 227924}
  Lagen je Koerper: {'Q': 70, 'GF(32003)': 420, 'GF(2^4)': 480, 'GF(2^8)': 420, 'GF(3)': 40, 'GF(5)': 60}

Teil 4: sechs Stellen, dim V = 4, u = 1 (eigene Funktionen)
  Q, Raster int2 (153 Ebenen)  (Zeit 3.6 s)
    Versuche: {'zulaessig': 20}
    zulaessige Lagen: 20  rk rho: {5: 20}  dim D_inv: {8: 20}
    Normalen: {'keiner': 20}  Kontrollfehler: 0
    Rasterrichtungen c mit ker L_c != 0 (Zahl je Lage): {0: 20}
    rk J, zufaellige Paare: {3: 200}  dim(ker L_c cap ker L_d): {0: 200}
    rk J, Rasterebenen: {3: 3060}  dim(ker L_c cap ker L_d): {0: 3060}
    Ebenen mit Rangabfall von J je Lage: {0: 20}
    (rk rho, Ebenen mit Rangabfall von J, Ebenen mit gemeinsamem Kern): {(5, 0, 0): 20}
    Verletzungen von (1): 0  Lagen mit rk rho <= 2: 0
  GF(32003), Raster int2 (153 Ebenen)  (Zeit 3.9 s)
    Versuche: {'zulaessig': 200}
    zulaessige Lagen: 200  rk rho: {5: 200}  dim D_inv: {8: 200}
    Normalen: {'keiner': 200}  Kontrollfehler: 0
    Rasterrichtungen c mit ker L_c != 0 (Zahl je Lage): {0: 200}
    rk J, zufaellige Paare: {3: 2000}  dim(ker L_c cap ker L_d): {0: 2000}
    rk J, Rasterebenen: {3: 30600}  dim(ker L_c cap ker L_d): {0: 30600}
    Ebenen mit Rangabfall von J je Lage: {0: 200}
    (rk rho, Ebenen mit Rangabfall von J, Ebenen mit gemeinsamem Kern): {(5, 0, 0): 200}
    Verletzungen von (1): 0  Lagen mit rk rho <= 2: 0
  GF(2^4), Raster all (273 Ebenen)  (Zeit 9.9 s)
    Versuche: {'zulaessig': 300, 'dim U_max = 2': 10, 'L nicht bijektiv': 28, 'Paar abhaengig': 10}
    zulaessige Lagen: 300  rk rho: {4: 17, 5: 283}  dim D_inv: {7: 17, 8: 283}
    Normalen: {'Kegelschnitt, glatt': 17, 'keiner': 268, 'Kegelschnitt, nicht glatt': 15}  Kontrollfehler: 0
    Rasterrichtungen c mit ker L_c != 0 (Zahl je Lage): {0: 216, 1: 55, 2: 8, 3: 8, 4: 8, 5: 1, 17: 1, 19: 3}
    rk J, zufaellige Paare: {3: 2985}  dim(ker L_c cap ker L_d): {0: 2985}
    rk J, Rasterebenen: {2: 15, 3: 81885}  dim(ker L_c cap ker L_d): {0: 81900}
    Ebenen mit Rangabfall von J je Lage: {0: 285, 1: 15}
    (rk rho, Ebenen mit Rangabfall von J, Ebenen mit gemeinsamem Kern): {(4, 0, 0): 17, (5, 0, 0): 268, (5, 1, 0): 15}
    Verletzungen von (1): 0  Lagen mit rk rho <= 2: 0
  GF(2^8), Raster lab4 (61 Ebenen)  (Zeit 1.7 s)
    Versuche: {'zulaessig': 200}
    zulaessige Lagen: 200  rk rho: {5: 200}  dim D_inv: {8: 200}
    Normalen: {'keiner': 198, 'Kegelschnitt, glatt': 2}  Kontrollfehler: 0
    Rasterrichtungen c mit ker L_c != 0 (Zahl je Lage): {0: 200}
    rk J, zufaellige Paare: {3: 2000}  dim(ker L_c cap ker L_d): {0: 2000}
    rk J, Rasterebenen: {3: 12200}  dim(ker L_c cap ker L_d): {0: 12200}
    Ebenen mit Rangabfall von J je Lage: {0: 200}
    (rk rho, Ebenen mit Rangabfall von J, Ebenen mit gemeinsamem Kern): {(5, 0, 0): 200}
    Verletzungen von (1): 0  Lagen mit rk rho <= 2: 0
  GF(2^3), Raster all (73 Ebenen)  (Zeit 2.7 s)
    Versuche: {'Paar abhaengig': 57, 'zulaessig': 300, 'L nicht bijektiv': 60, 'dim U_max = 2': 29, 'dim U_max = 3': 3, 'dim V falsch': 1}
    zulaessige Lagen: 300  rk rho: {4: 53, 5: 247}  dim D_inv: {7: 53, 8: 247}
    Normalen: {'keiner': 225, 'Kegelschnitt, nicht glatt': 61, 'Kegelschnitt, glatt': 14}  Kontrollfehler: 0
    Rasterrichtungen c mit ker L_c != 0 (Zahl je Lage): {0: 115, 1: 75, 2: 42, 3: 24, 4: 11, 5: 5, 6: 4, 9: 5, 10: 4, 11: 13, 17: 2}
    rk J, zufaellige Paare: {2: 13, 3: 2946}  dim(ker L_c cap ker L_d): {0: 2959}
    rk J, Rasterebenen: {2: 80, 3: 21820}  dim(ker L_c cap ker L_d): {0: 21900}
    Ebenen mit Rangabfall von J je Lage: {0: 238, 1: 59, 3: 1, 9: 2}
    (rk rho, Ebenen mit Rangabfall von J, Ebenen mit gemeinsamem Kern): {(4, 0, 0): 42, (4, 1, 0): 11, (5, 0, 0): 196, (5, 1, 0): 48, (5, 3, 0): 1, (5, 9, 0): 2}
    Verletzungen von (1): 0  Lagen mit rk rho <= 2: 0
  GF(3), Raster all (13 Ebenen)  (Zeit 0.8 s)
    Versuche: {'Paar abhaengig': 1831, 'dim U_max = 3': 161, 'zulaessig': 249, 'dim U_max = 2': 400, 'dim U_max = 4': 42, 'L nicht bijektiv': 256, 'dim V falsch': 54, 'n_i u_l abhaengig': 7}
    zulaessige Lagen: 249  rk rho: {4: 162, 5: 87}  dim D_inv: {7: 162, 8: 87}
    Normalen: {'Kegelschnitt, nicht glatt': 162, 'keiner': 71, 'Kegelschnitt, glatt': 16}  Kontrollfehler: 0
    Rasterrichtungen c mit ker L_c != 0 (Zahl je Lage): {0: 7, 1: 15, 2: 24, 3: 62, 4: 43, 5: 29, 6: 54, 7: 15}
    rk J, zufaellige Paare: {2: 151, 3: 1977}  dim(ker L_c cap ker L_d): {0: 2128}
    rk J, Rasterebenen: {2: 261, 3: 2976}  dim(ker L_c cap ker L_d): {0: 3237}
    Ebenen mit Rangabfall von J je Lage: {0: 71, 1: 151, 3: 13, 4: 11, 9: 3}
    (rk rho, Ebenen mit Rangabfall von J, Ebenen mit gemeinsamem Kern): {(4, 0, 0): 49, (4, 1, 0): 96, (4, 3, 0): 7, (4, 4, 0): 8, (4, 9, 0): 2, (5, 0, 0): 22, (5, 1, 0): 55, (5, 3, 0): 6, (5, 4, 0): 3, (5, 9, 0): 1}
    Verletzungen von (1): 0  Lagen mit rk rho <= 2: 0

Gesamtlaufzeit 324 s
```
