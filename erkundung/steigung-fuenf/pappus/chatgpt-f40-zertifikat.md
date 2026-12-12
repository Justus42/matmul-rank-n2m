Außerhalb der Stufen, ungeprüft, kein Status.

# F40 – 182 Produkte für ⟨3,2,37⟩ über GF(11)

**gerechnet (Programm)** — Volltreffer. Der unveränderte Kern F40 liefert nach unabhängiger Rangprüfung und derselben Ergänzung wie F27 ein explizites Verfahren mit 182 nichtverschwindenden Produkten. Ein getrenntes Prüfprogramm hat alle 444 Matrixeinheitenpaare und 49.284 skalaren Brent-Identitäten des geschriebenen JSON exakt geprüft: null Fehler. Termtypen: 142 × (1,1), 40 × (2,2), keine gemischten Typen; Δ_A = Δ_B = 0.

**hergeleitet (Prosa)** — Damit gilt als obere Schranke

$$R_{\mathbb F_{11}}(\langle3,2,37\rangle)\le182=5\cdot37-3.$$

Direkte Summen liefern eine asymptotische obere Steigung von $182/37\approx4{,}9189189$. Der Gewinn gegenüber F27 beträgt $123/25-182/37=1/925$. Keine Aussage über die Optimalität.

## 1. Lesestand und Datenintegrität

**gerechnet (Abruf)** — Nur lesender Zugriff auf [Justus42/matmul-rank-n2m, PR #1033](https://github.com/Justus42/matmul-rank-n2m/pull/1033), gemergt am 12.12.2026 um 21:59:08 UTC. Sämtliche Dateien am [Merge-Commit d0303f6360f88ac9110a2db7ac719fe8b460716c](https://github.com/Justus42/matmul-rank-n2m/commit/d0303f6360f88ac9110a2db7ac719fe8b460716c), unter `erkundung/steigung-fuenf/pappus/`:

| Datei | Git-Blob-SHA | Rolle |
|---|---|---|
| `claude/fable-umleitung.md` | `b4032a0e481db68cfcc030f49516250d1e825ee6` | §4, F40 |
| `begleitchat-f40-f108-bau.py` | `af47152a70dc0b3e99327cba47ec110739861caa` | Herkunft, nur gelesen |
| `begleitchat-f40-kern-gf11.json` | `3e15ce6e26bd99854ad85a6cc697305c11319cb4` | einzige Recheneingabe |
| `chatgpt-f27-zertifikat.md` | `fa9e885156543e4a998e73294dcb6e1e61af24d1` | Ergänzung, §2–4 |
| `3x2x25-r123-gf11-f27.json` | `3744f49949608310fa525b1bbdb558f36dae90c6` | nur Anfang, Formatvorbild |

**gerechnet (Programm)** — Der Kern wurde über die GitHub-Schnittstelle gelesen und lokal bytegetreu abgelegt (direkter Raw-Download im Rechencontainer wegen fehlender DNS-Auflösung nicht möglich). `git hash-object` und die unabhängige SHA-1-Berechnung des Konstruktors stimmen beide exakt mit dem oben angegebenen Blob-SHA überein. Kein Aufruf oder Import des Begleitchat-Bauskripts; keine neue Geometrie, keine neue Gewichtung. SHA-256 der Eingabe:

`2d20b4121c0a6ed55128a45336147f0d038ca4ac1bc5198ffdb0bb8148d6335a`

## 2. Unabhängige Kernprüfung vor der Ergänzung

**hergeleitet (Prosa)** — Für jeden der 40 Terme mit drei gespeicherten projektiven Punkten $(a_t,b_t,c_t)$ werden die eindeutigen Nichtnullskalare $\alpha_t,\beta_t$ gesucht, so dass $g_t=\alpha_t a_t$, $h_t=\beta_t b_t$ und $g_t+h_t=c_t$. Der formale rechte Raum $F=K^{80}$ besitzt die Basis $\rho_t,s_t$ je Term. Für jeden farbigen Punkt und jede der sechs Gewichtszeilen wird die gewichtete Summe der entsprechenden Eckzeilen $s_t,-\rho_t,\rho_t-s_t$ in den Relationsraum $N$ eingefügt. Farben sind Bestandteil der Punktidentität; alle 84 Zeilen, auch Nullzeilen und redundante Relationen, gehen in die Rangrechnung ein. $D$ ist die Summe der lokalen Ränge der Gewichtsmatrizen. Mit $\eta_t=g_t\times h_t$ wird zusätzlich der lokale Rang der Spalten $a^{\mathrm{Gewicht}}_t\otimes\eta_t$ berechnet (B1).

**gerechnet (Programm)** — Lokale Rangbilanz, in Farbreihenfolge und lexikographisch nach Punkt:

| Farbe | Punkt | Grad | Rang Gewicht | B1-Rang |
|---|---|---:|---:|---:|
| 1 | (0,0,1) | 11 | 5 | 10 |
| 1 | (1,0,0) | 11 | 5 | 10 |
| 1 | (1,1,10) | 2 | 1 | 2 |
| 1 | (1,5,9) | 16 | 6 | 12 |
| 2 | (0,1,0) | 10 | 4 | 8 |
| 2 | (0,1,5) | 2 | 1 | 2 |
| 2 | (1,1,2) | 13 | 5 | 10 |
| 2 | (1,3,0) | 2 | 1 | 2 |
| 2 | (1,10,1) | 13 | 5 | 10 |
| 3 | (0,1,10) | 13 | 5 | 10 |
| 3 | (1,1,0) | 13 | 5 | 10 |
| 3 | (1,9,7) | 2 | 1 | 2 |
| 3 | (1,10,4) | 2 | 1 | 2 |
| 3 | (1,10,9) | 10 | 4 | 8 |
| Summe | | 120 | 49 | 98 |

**hergeleitet (Prosa)** — Die erste Prüfung findet ausdrücklich im formalen 240-dimensionalen Raum $K^3\otimes F$ statt, ohne vorher eine Quotientenbasis zu wählen. Mit $L=K^3\otimes N$ und den folgenden Erzeugerfamilien werden Rangzuwächse über $L$ bestimmt:

$$\begin{aligned}
w_{1t}&=g_t\otimes s_t,\\
w_{2t}&=h_t\otimes\rho_t,\\
w_{3t}&=(g_t+h_t)\otimes(\rho_t-s_t),\\
q_t&=g_t\otimes\rho_t.
\end{aligned}$$

$P_i$ ist der Spann der jeweiligen $w_{it}$ im Quotienten; $W=P_1+P_2+P_3$, $U=W+\langle q_t\rangle$. Die verwendeten Bilanzgrößen sind $e=D-\operatorname{rk}N$, $m=2\ell-\operatorname{rk}N$, $x=4\ell-D-\dim U$, $\sigma_f=2\ell-2D+3e$, $\sigma_{actual}=3m-\dim U$.

**gerechnet (Programm)** — Separate Ausführung `python build.py begleitchat-f40-kern-gf11.json --rank-only` vor der Konstruktion:

| Größe | Soll | Ist |
|---|---:|---:|
| ℓ | 40 | 40 |
| Rang Gewichtsmatrix | 6 | 6 |
| D | 49 | 49 |
| B1-Rang gesamt | 98 | 98 |
| Rang N | 43 | 43 |
| Rang L | 129 | 129 |
| e | 6 | 6 |
| m | 37 | 37 |
| dim W | 71 | 71 |
| dim U | 111 | 111 |
| x | 0 | 0 |
| σ_f | 0 | 0 |
| σ_actual | 0 | 0 |

Die Farbdimensionen sind (23,24,24), ihre Summe ist dim W. Die formalen Ränge von L+W und L+U betragen 200 und 240. Die 40 Q-Generatoren bringen genau 40 neue Richtungen. Keine Abweichung, erste Abbruchregel greift nicht. Alle linken Rahmen sind von Rang 2, alle drei Punkte jedes Terms paarweise projektiv verschieden.

## 3. Ergänzung nach F27

**hergeleitet (Prosa)** — Aus einer Basis des Annihilators $N^\perp$ entsteht die 80×37-Matrix H; die Zeilenvektoren werden durch Rechtsmultiplikation mit H in $F/N\simeq K^{37}$ abgebildet. Nach der Quotientenbildung wird die Unabhängigkeit von $\rho_t,s_t$ nochmals für jeden Term kontrolliert. Für die Basis $\mathcal B$ werden zuerst alle 40 Q-Generatoren, anschließend 23, 24 und 24 ursprüngliche Eckgeneratoren der Farben 1, 2 und 3 ausgewählt. Die Auswahl erfolgt deterministisch durch Pivotspalten der transponierten Erzeugermatrizen in ursprünglicher Termreihenfolge. Aus der 111×111-Basismatrix B (Basisvektoren als Zeilen) werden die Ausgabematrizen $d_j$ als Spalten von $B^{-1}$, zeilenweise in 3×37 umgeformt, gewonnen. Alle 12.321 dualen Paarungen werden exakt kontrolliert. Die Koeffizienten jedes Eckgenerators sind in Q und in beiden anderen Farben null; dies wird ausdrücklich geprüft.

**hergeleitet (Prosa)** — Die Identität für den inneren 2×2-Block des Kernterms lautet unverändert wie bei F27:

$$\begin{pmatrix}q_t&w_{1t}\\w_{2t}&q_t+w_{2t}-w_{1t}-w_{3t}\end{pmatrix}.$$

Der Kernterm verwendet $[g_t\ h_t]$, $[\rho_t;s_t]$ und Ausgabe $d_t$. Für die Q-Basis liefert er bereits die nötige Einheitsmatrix im inneren Index. Die Eckbeiträge besitzen die Koeffizientenmatrizen

$$M_1=\begin{pmatrix}0&1\\0&-1\end{pmatrix},\quad M_2=\begin{pmatrix}0&0\\1&1\end{pmatrix},\quad M_3=\begin{pmatrix}0&0\\0&-1\end{pmatrix}.$$

Für einen Eckbasisvektor $b_j=a\otimes b$ in Farbe $k$ wird $z_j=\sum_{t=1}^{40}\langle w_{kt},d_j\rangle d_t$ gebildet. Zu ergänzen ist $I_2d_j-M_kz_j$. Dieselben rank-eins-Faktoren wie F27 werden eingesetzt:

| Farbe | S | R | Ergänzung |
|---|---|---|---|
| 1 | $(1,0)^T(1,1)$ | $(-1,1)^T(0,1)$ | $Sd_j+R(d_j+z_j)$ |
| 2 | $(1,-1)^T(1,0)$ | $(0,1)^T(1,1)$ | $Sd_j+R(d_j-z_j)$ |
| 3 | $(1,0)^T(1,0)$ | $(0,1)^T(0,1)$ | $Sd_j+R(d_j+z_j)$ |

Dabei $S+R=I_2$, $R_1=-M_1$, $R_2=M_2$, $R_3=-M_3$. Ein innerer Faktor $uv^T$ gibt die Eingabematrizen $au^T$ und $vb^T$; die Ausgabematrix ist die in der Ergänzung angegebene. Somit entstehen 2·71 = 142 Ergänzungsterme und insgesamt 182 Produkte. Die Wahl der konkreten Quotientenbasis, Eckbasis und Reihenfolge ist eine eigene deterministische Implementierungsentscheidung, keine Veränderung des Kerns.

**gerechnet (Programm)** — Alle 40 rechten Kernfaktoren haben Rang 2, alle dualen Paarungen stimmen, keine verbotenen Koeffizienten, alle Eingabe- und Ausgabefaktoren nichtnull. Der Konstruktor benutzt NumPy mit int64 ausschließlich für ganzzahlige modulare Elimination und Matrixoperationen, ohne Gleitkomma-Rangbestimmung. Bei maximaler innerer Summenlänge von 240 bleiben die Zwischenwerte weit unter der int64-Grenze. Das JSON entspricht dem Schema des F27-Vorbilds: `format_version`, `id`, `n`, `k`, `m`, `rank`, `ring`, `products` mit `u`, `v`, `w`; alle Körpereinträge kanonische Dezimalstrings 0 bis 10. Die ersten 40 Produkte sind die Kernterme, anschließend zwei Produkte je Eckbasisvektor.

## 4. Vollständige unabhängige Brent-Prüfung

**gerechnet (Programm)** — `verify.py` liest die endgültig geschriebene JSON-Datei erneut ein, verwendet ausschließlich die Python-Standardbibliothek und importiert nichts aus dem Konstruktor. Die Termränge werden durch inkrementelle Spaltenelimination bestimmt. Für jedes Matrixeinheitenpaar werden alle Ausgabeeinträge mit Python-Ganzzahlen summiert und exakt modulo 11 geprüft:

$$\sum_{t=1}^{182} u_t[i,a]v_t[b,j]w_t[h,k]\equiv\delta_{ab}\delta_{ih}\delta_{jk}\pmod {11}.$$

Dabei $i,h\in\{0,1,2\}$, $a,b\in\{0,1\}$ und $j,k\in\{0,\ldots,36\}$. Keine Stichprobe, keine Rundung und keine numerische Toleranz.

| Kontrolle | Ergebnis |
|---|---:|
| Produkte | 182 |
| Matrixeinheitenpaare | 444 |
| Fehlerhafte Paare | 0 |
| Skalare Brent-Identitäten | 49.284 |
| Fehlerhafte Identitäten | 0 |
| Erste Abweichung | keine |

| Typ (Rang u, Rang v) | Anzahl |
|---|---:|
| (1,1) | 142 |
| (1,2) | 0 |
| (2,1) | 0 |
| (2,2) | 40 |

Ausgabematrizen: 32 mit Rang 2, 150 mit Rang 3. Splitdefekte:

$$\Delta_A=r+n_{21}+n_{22}-6m=182+40-222=0,$$
$$\Delta_B=r+n_{12}+n_{22}-6m=182+40-222=0.$$

**gerechnet (Programm)** — Unveränderte Ausgabe des separaten Prüfers:

```text
file 3x2x37-r182-gf11-f40.json sha256 c95963f0d1c8cf0003db37c6f1ce378167024dfb2cea6452459c28123b87abbc
matrix-unit pairs 444 failed pairs 0 Brent equations 49284 errors 0
types {(1, 1): 142, (2, 2): 40} output ranks {2: 32, 3: 150}
Delta_A 0 Delta_B 0 first discrepancy None
PASS
```

## 5. Dateien und Reproduktion

**gerechnet (Programm)** — SHA-256 des Zertifikats `3x2x37-r182-gf11-f40.json`:

`c95963f0d1c8cf0003db37c6f1ce378167024dfb2cea6452459c28123b87abbc`

ZIP-Inhalt: dieser Bericht, Zertifikat, byteidentischer Eingangskern, `build.py`, `verify.py`, `rank-check.txt`, `build-log.txt`, `verify-log.txt`, `requirements.txt`.

**hergeleitet (Prosa)** — Reproduktion aus dem entpackten Verzeichnis, Python 3.8+ und NumPy für den Konstruktor (Prüfer ohne Drittbibliotheken):

```sh
python3 -m pip install -r requirements.txt
python3 build.py begleitchat-f40-kern-gf11.json --rank-only
python3 build.py begleitchat-f40-kern-gf11.json
python3 verify.py 3x2x37-r182-gf11-f40.json
sha256sum 3x2x37-r182-gf11-f40.json
```

## 6. Abschluss und Grenzen

**gerechnet (Programm)** — Ziel erreicht, Abbruch nach vollständiger Brent-Prüfung. Keine scheiternde Ergänzungsbedingung. Kein weiterer Kern, kein Lift, kein Lean, keine Änderung im Repository, kein Push, kein PR.

**offen** — Keine Aussage zu anderen Körpern, anderen Kernen, zur allgemeinen Theorie der Umleitungsblöcke, zur Rangoptimalität oder zur externen Neuheit. Keine separate Gegenlesung der allgemeinen Fable-Sätze. Die direkte exakte Zertifikatsprüfung benötigt diese Aussagen nicht. Kein Statuswechsel; zur unabhängigen Gegenprüfung bestimmt.
