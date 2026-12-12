Außerhalb der Stufen, ungeprüft, kein Status.

# F27: 123 Produkte für ⟨3,2,25⟩ über GF(11)

**gerechnet (Programm)** — Volltreffer. Aus dem vorgegebenen Koordinatenkern F27 wurde eine explizite Zerlegung mit 123 nichtverschwindenden Produkten über GF(11) konstruiert. Der zuerst unabhängig im formalen Fächerquotienten bestimmte Rang ist wie erwartet: `rank N=29, m=25, dim W=48, dim U=75, x=0`. Anschließend wurden alle 300 Matrixeinheitenpaare und alle 22.500 skalaren Brent-Identitäten aus dem fertigen JSON durch einen vom Konstruktor getrennten Prüfer kontrolliert. Null Fehler. Die 123 Produkte zerfallen in 27 vom Typ (2,2) und 96 vom Typ (1,1); beide Splitdefekte sind null.

**hergeleitet (Prosa)** — Insbesondere liefert die Datei die obere Schranke

$$R_{\mathbb F_{11}}(\langle 3,2,25\rangle)\le 123=5\cdot25-2.$$

Die aus dieser Breite durch direkte Summen erhaltene obere asymptotische Steigung beträgt $123/25=4{,}92$, gegenüber $64/13$ ein Gewinn von $1/325$. Das ist eine obere Schranke, keine exakte Rangbestimmung. Kein Lift und keine neue Rechnung über einem anderen Körper.

## 1. Lesestand

**hergeleitet (Prosa)** — Nur lesender Zugriff auf [Justus42/matmul-rank-n2m, Commit `d76db74d63f0546a8f0095fc141637e658c1578e`](https://github.com/Justus42/matmul-rank-n2m/commit/d76db74d63f0546a8f0095fc141637e658c1578e). Alle nachstehenden Pfade liegen unter `erkundung/steigung-fuenf/pappus/` dieses Commits. Die Git-Blob-SHAs sind die beim Abruf gemeldeten Werte.

| Datei | Blob-SHA | Rolle |
|---|---|---|
| `auftrag-chatgpt-f27-zertifikat.md` | `7e7e0d82e7545d5f225fbee057df7b2e455db8cc` | Auftrag und Abbruchregel |
| `claude/fable-e4.md` | `2871ee910e0f89bf075051f90f7af695eb25599c` | §§1,5, Bauplan und Rahmen |
| `begleitchat-f27-kern-gf11.json` | `b2647beeefee224caf8c6d6f9871744317796de8` | Einzige Recheneingabe |
| `begleitchat-f27-kern-gf11-zufall.json` | `d84e657b9a014d755a84ff77fabea6ad3a199115` | Nur gelesen, nicht gerechnet |
| `begleitchat-f27-bau.py` | `7801c949370e66f3d249a354a75de8c2659ece7f` | Herkunft der Daten, nicht importiert |
| `chatgpt-g2-klein.md` | `bd463f1f70a9e42ce1c9ce7d1b0ebcdeba52cbaa` | Vorbild für Blockprüfung und Ergänzung |
| `chatgpt-pappus-g2.md` | `8f4ba0ac9b5bc37def0de4858b785cb00c764004` | Vorbild für duale Ausgabebasis |
| `3x2x13-r64-gf11-g2-small.json` | `0536bd7e81a4e00abd887f4ef2234efc475724f7` | JSON-Schema und Beispielprodukte |

**gerechnet (Programm)** — Die lokal abgelegte Koordinaten-Eingabe besitzt exakt den angegebenen Git-Blob-SHA (mit `git hash-object` kontrolliert); sie wurde nicht neu gewichtet oder geometrisch verändert. Das Zufallsbasis-JSON ist nicht Teil der Rechnungen. Der Konstruktor `build.py` und der separate Prüfer `verify.py` sind eigenständige Python-3-Programme ohne Drittbibliotheken; insbesondere wird der Prüfer des Begleitchats nicht importiert.

## 2. Erste Stufe: unabhängige Rangprüfung des Kerns

**hergeleitet (Prosa)** — Für jeden Term $t$ seien $g_t,h_t\in K^3$ die skalierten Vertreter der ersten und zweiten Farbe, so dass $g_t+h_t=c_t$ genau der gespeicherte normierte Vertreter der dritten Farbe ist. Der Konstruktor löst diese Gleichung über GF(11) durch endliche Suche der beiden Nichtnullskalare. Alle 27 Rahmen besitzen drei verschiedene projektive Punkte, die beiden linken Spalten sind unabhängig. Der formale rechte Raum $F=K^{54}$ hat die Basis $\rho_t,s_t$ in dieser Reihenfolge je Term. Zu den drei Farben gehören die Eckzeilen $s_t,-\rho_t,\rho_t-s_t$. Für jeden farbigen Punkt und jede der vier vorgegebenen Gewichtszeilen wird die entsprechende gewichtete Summe der Eckzeilen als Relation in $N\subset F$ eingefügt. Farben sind Bestandteil der Punktidentität. Alle 48 Ausgangsrelationen (auch redundante) werden bei der Elimination berücksichtigt.

**gerechnet (Programm)** — Zunächst wurde nur die Rangprüfung gestartet (`python build.py begleitchat-f27-kern-gf11.json --rank-only`), noch ohne Ergänzung. Lokale Ränge und B1, mit $\eta_t=g_t\times h_t$ und $a_t$ der Gewichtsspalte:

| Farbe | Punkt | Grad | $\dim V_c$ | $\operatorname{rk}(a_t\otimes\eta_t)$ |
|---|---|---:|---:|---:|
| 1 | (0,0,1) | 7 | 3 | 6 |
| 1 | (1,0,0) | 7 | 3 | 6 |
| 1 | (1,1,10) | 2 | 1 | 2 |
| 1 | (1,5,9) | 11 | 4 | 8 |
| 2 | (0,1,0) | 7 | 3 | 6 |
| 2 | (1,1,2) | 7 | 3 | 6 |
| 2 | (1,3,0) | 2 | 1 | 2 |
| 2 | (1,10,1) | 11 | 4 | 8 |
| 3 | (0,1,10) | 11 | 4 | 8 |
| 3 | (1,1,0) | 7 | 3 | 6 |
| 3 | (1,9,7) | 2 | 1 | 2 |
| 3 | (1,10,9) | 7 | 3 | 6 |
| Summe | | 81 | 33 | 66 |

**hergeleitet (Prosa)** — Für die erste Rangprüfung von $W$ und $U$ wird ausdrücklich noch keine Basis des rechten Quotienten gewählt. Im 162-dimensionalen Raum $K^3\otimes F$ werden die Relationen $K^3\otimes N$ zusammen mit den jeweiligen Eckgeneratoren und schließlich den Q-Generatoren eliminiert. Es gelten

$$\begin{aligned}
P_1&=\langle g_t\otimes s_t\rangle,\\
P_2&=\langle h_t\otimes\rho_t\rangle,\\
P_3&=\langle (g_t+h_t)\otimes(\rho_t-s_t)\rangle,\\
W&=P_1+P_2+P_3,\qquad U=W+Q,\qquad Q=\langle g_t\otimes\rho_t\rangle.
\end{aligned}$$

Die angegebenen Dimensionen sind diejenigen modulo $K^3\otimes N$, also die formalen Rangzuwächse über dem Relationsraum der Dimension $3\cdot29=87$. Das Vorzeichen der zweiten Ecke ändert ihren Spann nicht.

**gerechnet (Programm)** — Ergebnis:

| Größe | Soll | Ist |
|---|---:|---:|
| $\ell$ | 27 | 27 |
| Rang der Gewichtsmatrix | 4 | 4 |
| $D$ | 33 | 33 |
| $\widetilde D$ | 66 | 66 |
| $\operatorname{rk}N$ | 29 | 29 |
| $e=D-\operatorname{rk}N$ | 4 | 4 |
| $m=54-\operatorname{rk}N$ | 25 | 25 |
| $(\dim P_1,\dim P_2,\dim P_3)$ | Summe 48 | (16,16,16) |
| $\dim W$ | 48 | 48 |
| $\dim U$ | 75 | 75 |
| $x=4\ell-D-\dim U$ | 0 | 0 |
| $\sigma_f=2\ell-2D+3e$ | 0 | 0 |
| $\sigma_{actual}=3m-\dim U$ | 0 | 0 |

Die Farbräume sind direkt, und Q liefert genau 27 neue Richtungen. Bei der anschließenden Konstruktion wurde zusätzlich für alle 27 Terme die Zweidimensionalität des rechten Termraums im Quotienten geprüft. Keine Abweichung. Die erste Abbruchbedingung greift nicht.

## 3. Zweite Stufe: explizite Ergänzung zu 123 Produkten

**hergeleitet (Prosa)** — Der rechte Quotient $F/N$ wird mittels einer Basis des Annihilators $N^\perp$ als $K^{25}$ realisiert. Die Bilder der formalen Zeilen heißen weiterhin $\rho_t,s_t$. Es wird die volle Basis $\mathcal B$ aus allen 27 Q-Generatoren $q_t=g_t\otimes\rho_t$ und je 16 ausgewählten ursprünglichen Eckgeneratoren jeder Farbe gebildet. Die Auswahl erfolgt deterministisch in der ursprünglichen Termreihenfolge, mit exakter Rangprüfung. Sei $B$ die 75×75-Matrix mit diesen Basisvektoren als Zeilen. Die Ausgabematrizen $d_j$ sind die Spalten von $B^{-1}$, als 3×25-Matrizen zeilenweise gelesen. Die Paarung erfüllt $\langle b_i,d_j\rangle=\delta_{ij}$; alle 5.625 Paarungen wurden geprüft. Für jeden Term sind die Koeffizienten seiner drei Eckgeneratoren in $\mathcal B$ direkt bestimmt. Sie haben weder einen Q-Anteil noch einen Anteil in einer anderen Farbe; das Programm kontrolliert beides.

**hergeleitet (Prosa)** — Schreibe

$$w_{1t}=g_t\otimes s_t,\quad w_{2t}=h_t\otimes\rho_t,\quad w_{3t}=(g_t+h_t)\otimes(\rho_t-s_t).$$

Der Kernterm mit linker Matrix $[g_t\ h_t]$, rechter Matrix $[\rho_t;s_t]$ und Ausgabe $d_t$ trägt in den vier inneren Indexblöcken $(k,l)\in\{0,1\}^2$ die Koeffizienten

$$\begin{pmatrix}q_t&w_{1t}\\w_{2t}&q_t+w_{2t}-w_{1t}-w_{3t}\end{pmatrix}.$$

Dies ergibt für den Q-Anteil bereits die benötigte 2×2-Einheitsmatrix. Die drei Eckfarben haben die inneren Koeffizientenmatrizen

$$M_1=\begin{pmatrix}0&1\\0&-1\end{pmatrix},\quad M_2=\begin{pmatrix}0&0\\1&1\end{pmatrix},\quad M_3=\begin{pmatrix}0&0\\0&-1\end{pmatrix}.$$

Für einen ausgewählten Eckbasisvektor $b_j=a\otimes b$ in Farbe $k$ sei $z_j=\sum_t\langle w_{kt},d_j\rangle d_t$ der bisherige Ausgabeanteil der Kernterme. Zu ergänzen ist der Residualblock $I_2d_j-M_k z_j$. Für jede Farbe besitzt er eine Zerlegung in zwei rank-eins-Faktoren in den inneren Indizes:

| Farbe | $S_k$ | $R_k$ | Ergänzung |
|---|---|---|---|
| 1 | $(1,0)^T(1,1)$ | $(-1,1)^T(0,1)$ | $S_1d_j+R_1(d_j+z_j)$ |
| 2 | $(1,-1)^T(1,0)$ | $(0,1)^T(1,1)$ | $S_2d_j+R_2(d_j-z_j)$ |
| 3 | $(1,0)^T(1,0)$ | $(0,1)^T(0,1)$ | $S_3d_j+R_3(d_j+z_j)$ |

Dabei ist jeweils $S_k+R_k=I_2$; $R_1=-M_1$, $R_2=M_2$, $R_3=-M_3$. Ein innerer Faktor $uv^T$ liefert die beiden Eingabematrizen $au^T$ und $vb^T$. Die zugehörige Ausgabematrix steht in der letzten Spalte. Somit benötigt jeder der 48 Eckbasisvektoren genau zwei Ergänzungsterme. Die Ausgabematrizen sind nichtnull: $d_j$ gehört zur dualen Eckbasis, während $z_j$ im Spann der dualen Q-Basis liegt. Die Wahl der konkreten Quotientenbasis und der Reihenfolge der Eckbasisvektoren ist eine eigene deterministische Implementierungsentscheidung; sie verändert nicht die Eingabedaten des Kerns.

**gerechnet (Programm)** — Alle 27 Kernterme und 96 Ergänzungsterme wurden erzeugt; sämtliche linken, rechten und Ausgabematrizen sind nichtnull. Der JSON-Aufbau folgt dem Schema des 64ers (Schlüssel `format_version`, `id`, `n`, `k`, `m`, `rank`, `ring`, `products`, je Produkt `u`, `v`, `w`; alle Einträge kanonische Dezimalstrings von 0 bis 10). Die ersten 27 Produkte sind die Kernterme. Keine Bedingung scheiterte beim Übergang vom Kern zum Verfahren.

## 4. Unabhängige vollständige Brent-Prüfung

**gerechnet (Programm)** — `verify.py` liest die endgültig geschriebene JSON-Datei erneut ein und importiert keinerlei Code aus `build.py`. Der Prüfer bestimmt die Matrixränge der Termfaktoren durch inkrementelle Spaltenelimination statt durch den RREF-Code des Konstruktors. Für jedes $i,a,b,j$ mit $0\le i<3$, $0\le a,b<2$, $0\le j<25$ berechnet er das gesamte Produkt der beiden Matrixeinheiten $E_{ia}$ und $E_{bj}$. Alle 75 Ausgabeeinträge werden mit $\delta_{ab}E_{ij}$ verglichen. Explizit lautet jede Brent-Gleichung

$$\sum_{t=0}^{122} u_t[i,a]v_t[b,j]w_t[h,k]\equiv\delta_{ab}\delta_{ih}\delta_{jk}\pmod {11},$$

für alle sechs Indizes in ihren jeweiligen Bereichen. Die Summen werden mit Python-Ganzzahlen gebildet, dann wird exakt modulo 11 reduziert. Keine Rundung, keine numerische Toleranz, keine Stichprobe.

| Kontrolle | Ergebnis |
|---|---:|
| Produkte | 123 |
| Matrixeinheitenpaare | $6\cdot50=300$ |
| Fehlerhafte Paare | 0 |
| Skalare Brent-Gleichungen | $300\cdot75=22.500$ |
| Fehlerhafte Gleichungen | 0 |
| Erste Abweichung | keine |

**gerechnet (Programm)** — Termtypen nach Eingaberängen:

| $(\operatorname{rk}u,\operatorname{rk}v)$ | Zahl |
|---|---:|
| (1,1) | 96 |
| (1,2) | 0 |
| (2,1) | 0 |
| (2,2) | 27 |

Die Ausgabematrizen haben unabhängig davon 18-mal Rang 2 und 105-mal Rang 3. Für die Splitbilanz ist die Rangzählung der beiden Eingabematrizen entscheidend.

$$\Delta_A=r+(n_{21}+n_{22})-6m=123+27-150=0,$$
$$\Delta_B=r+(n_{12}+n_{22})-6m=123+27-150=0.$$

**gerechnet (Programm)** — Unveränderte Ausgabe des separaten Prüfers:

```text
file 3x2x25-r123-gf11-f27.json sha256 1f4037fbe8cf7978a3522817564cc1ec8aa60d0a567775a738330fbac955f8cc
matrix-unit pairs 300 failed pairs 0 Brent equations 22500 errors 0
types {(1, 1): 96, (2, 2): 27} output ranks {2: 18, 3: 105}
Delta_A 0 Delta_B 0 first discrepancy None
PASS
```

## 5. Dateien und Reproduktion

**gerechnet (Programm)** — ZIP-Inhalt:

- `begleitchat-f27-kern-gf11.json`: byteidentische Recheneingabe (Git-Blob-SHA wie oben).
- `build.py`: Rangprüfung, Konstruktion und Erzeugung des vollständigen Zertifikats.
- `verify.py`: unabhängiger skalarer Brent- und Termtypenprüfer.
- `3x2x25-r123-gf11-f27.json`: vollständiges Verfahren.
- `rank-check.txt`, `build-log.txt`, `verify-log.txt`: originale Programmausgaben.
- `chatgpt-f27-zertifikat.md`: dieser Bericht.

SHA-256 des Eingangskerns: `fe3e23b80314000947b831b1ab9a2b635fbc3420414b0ec5c0cb5f5f444f145b`.

SHA-256 des Tensorzertifikats: `1f4037fbe8cf7978a3522817564cc1ec8aa60d0a567775a738330fbac955f8cc`.

**hergeleitet (Prosa)** — Reproduktion in einem entpackten Verzeichnis mit Python 3.8 oder neuer (modulare Inversion mittels `pow(a,-1,p)`):

```sh
python3 build.py begleitchat-f27-kern-gf11.json --rank-only
python3 build.py begleitchat-f27-kern-gf11.json
python3 verify.py 3x2x25-r123-gf11-f27.json
sha256sum 3x2x25-r123-gf11-f27.json
```

## 6. Abschluss und Grenzen

**gerechnet (Programm)** — Ziel erreicht. Abbruch nach erfolgreicher Konstruktion und unabhängiger vollständiger Brent-Prüfung. Kein anderer Kern gerechnet, keine Suche, kein Lift, kein Lean, keine Änderung im Repository, kein Push, kein PR.

**offen** — Keine erneute vollständige H-Aufzählung und keine erneute GKS-/Hyperebenen-Analyse; diese sind für die direkte Verifikation des fertigen Tensorzertifikats nicht erforderlich und waren nicht Teil des Auftrags. Keine Aussage über die Optimalität der 123 Produkte, über andere Körper oder über die minimale Blockbreite außerhalb der vorgegebenen Konstruktion. Keine externe Neuheitsprüfung und keine Prüfung nach Abschnitt 5 des Projektprotokolls. Die rechnerischen Rang- und Brent-Befunde sind zur unabhängigen Gegenprüfung bestimmt; kein Statuswechsel.
