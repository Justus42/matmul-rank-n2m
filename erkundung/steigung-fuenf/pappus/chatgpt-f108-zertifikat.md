Außerhalb der Stufen, ungeprüft, kein Status.

# F108: 486 Produkte für ⟨3,2,99⟩ über GF(11)

**gerechnet (Programm)** — Volltreffer. Der vorgegebene F108-Kern erfüllt die unabhängig nachgerechneten Dimensionsbedingungen. Die F27-Ergänzung liefert 486 nichtverschwindende Produkte. Der getrennte Prüfer liest das fertige JSON neu ein und meldet null Fehler an sämtlichen 1188 Matrixeinheitenpaaren bzw. 352836 skalaren Brent-Identitäten. Beide Splitdefekte sind null.

**hergeleitet (Prosa)** — Daraus folgt die obere Schranke $R_{\mathbb F_{11}}(\langle3,2,99\rangle)\le486=5\cdot99-9$ und durch direkte Summen die asymptotische obere Steigung $486/99=54/11\approx4{,}909091$. Gegenüber F27 beträgt der Gewinn $123/25-54/11=3/275$. Keine Aussage über die Optimalität.

## 1. Lesestand und Eingabe

**übernommen** — Nur lesender Zugriff auf [Justus42/matmul-rank-n2m, main](https://github.com/Justus42/matmul-rank-n2m). [PR #1033](https://github.com/Justus42/matmul-rank-n2m/pull/1033) ist gemergt (Merge-Commit `d0303f6360f88ac9110a2db7ac719fe8b460716c`). Die nachstehenden Dateien wurden über main abgerufen; der Branch-HEAD selbst wurde nicht separat fixiert. Alle Pfade relativ zu `erkundung/steigung-fuenf/pappus/`.

| Datei | Git-Blob-SHA |
|---|---|
| `claude/fable-umleitung.md` (§5) | `b4032a0e481db68cfcc030f49516250d1e825ee6` |
| `begleitchat-f40-f108-bau.py` | `af47152a70dc0b3e99327cba47ec110739861caa` |
| `begleitchat-f108-kern-gf11.json` | `df138a120c905f8fee08d08f340546edb20e9812` |
| `chatgpt-f27-zertifikat.md` | `fa9e885156543e4a998e73294dcb6e1e61af24d1` |
| `3x2x25-r123-gf11-f27.json` (Kopf, Format) | `3744f49949608310fa525b1bbdb558f36dae90c6` |

**gerechnet (Programm)** — Da der direkte Netzwerkzugriff aus der Rechenumgebung nicht verfügbar war, wurde die abgerufene Eingabe mittels der gelesenen Bauvorschrift lokal serialisiert (`reconstruct.py`). Die 9802 Bytes besitzen exakt den vom GitHub-Abruf gemeldeten Git-Blob-SHA. Damit wird derselbe Kern gerechnet, ohne neue Gewichtswahl oder andere Geometrie. SHA-256 der Eingabe: `c4a82134663fe0c34601f13d76706dc6072aa1b8ba2bd05d77d414b2febf2e5a`. Der nachfolgende Konstruktor importiert weder das Begleitchat-Skript noch dessen Rangroutine.

## 2. Unabhängige Rangprüfung vor der Ergänzung

**hergeleitet (Prosa)** — Für jeden Term werden die skalierten Vertreter $g_t,h_t$ der ersten beiden Punkte so bestimmt, dass $g_t+h_t=c_t$, der gespeicherte Vertreter der dritten Farbe. Die Skalare werden durch vollständige Suche in $\mathbb F_{11}^*$ bestimmt. Der formale Raum $F=K^{216}$ besitzt die Basis $\rho_t,s_t$ je Term. Zu den drei Farben gehören $s_t,-\rho_t,\rho_t-s_t$. Pro farbigem Punkt und Gewichtszeile wird die entsprechende Summe dieser Eckzeilen als Relation in $N\subset F$ eingesetzt. Die Farbe ist Teil der Punktidentität. Für B1 wird je Punkt der Rang der Spalten $a_t\otimes(g_t\times h_t)$ gegen das Doppelte des lokalen Gewichtsrangs geprüft.

**hergeleitet (Prosa)** — Die Ränge von $P_1,P_2,P_3,W,U$ werden zunächst im formalen Raum $K^3\otimes F$ modulo $K^3\otimes N$ bestimmt, noch ohne Koordinatenwahl im Quotienten. Hierbei

$$P_1=\langle g_t\otimes s_t\rangle,\quad P_2=\langle h_t\otimes\rho_t\rangle,\quad P_3=\langle(g_t+h_t)\otimes(\rho_t-s_t)\rangle,$$
$$W=P_1+P_2+P_3,\quad Q=\langle g_t\otimes\rho_t\rangle,\quad U=W+Q.$$

Nichtnullskalierung und Vorzeichen der formalen Eckgeneratoren beeinflussen die Ränge nicht. Alle Eliminationen sind modular mit ganzzahligen NumPy-Arrays (`int64`); keine Gleitkommaarithmetik.

**gerechnet (Programm)** — Separater erster Lauf `python build.py begleitchat-f108-kern-gf11.json --rank-only`:

| Größe | Soll | Ist |
|---|---:|---:|
| ℓ | 108 | 108 |
| Gewichtsraumrang | 18 | 18 |
| D | 135 | 135 |
| D̃ | 270 | 270 |
| rank N | 117 | 117 |
| e = D − rank N | 18 | 18 |
| m = 2ℓ − rank N | 99 | 99 |
| dim P₁, P₂, P₃ | Summe 189 | 63, 63, 63 |
| dim W | 189 | 189 |
| dim U | 297 | 297 |
| x = 4ℓ − D − dim U | 0 | 0 |
| σ_f = 2ℓ − 2D + 3e | 0 | 0 |
| σ_actual = 3m − dim U | 0 | 0 |

**gerechnet (Programm)** — 36 farbige Punkte (9 Netzpunkte mit Grad 30 und Rang 12, 27 Zusatzpunkte mit Grad 2 und Rang 1); B1 überall erfüllt. Alle Rahmen besitzen zwei unabhängige linke Spalten. Die drei Farbräume sind direkt, Q liefert 108 neue Richtungen. Keine erste Abweichung. Vollständiges lokales Profil in `rank-check.txt`. Die erste Abbruchbedingung greift nicht.

## 3. F27-Ergänzung

**hergeleitet (Prosa)** — Der Quotient $F/N$ wird mittels einer Basis des Annihilators als $K^{99}$ realisiert. Es wird eine Basis $\mathcal B$ aus sämtlichen 108 Q-Generatoren $q_t=g_t\otimes\rho_t$ und je 63 unabhängigen ursprünglichen Eckgeneratoren jeder Farbe ausgewählt. Die Basiszeilen werden deterministisch in Termreihenfolge ausgewählt. Sei B die 297×297-Matrix dieser Zeilen. Die Ausgabematrizen $d_j$ sind die Spalten von $B^{-1}$, als 3×99-Matrizen zeilenweise gelesen. Die Paarung erfüllt $\langle b_i,d_j\rangle=\delta_{ij}$.

**hergeleitet (Prosa)** — Mit $w_{1t}=g_t\otimes s_t$, $w_{2t}=h_t\otimes\rho_t$, $w_{3t}=(g_t+h_t)\otimes(\rho_t-s_t)$ hat der Kernterm in den vier inneren Indexblöcken die Koeffizienten

$$\begin{pmatrix}q_t&w_{1t}\\w_{2t}&q_t+w_{2t}-w_{1t}-w_{3t}\end{pmatrix}.$$

Der Q-Anteil ist bereits die innere Einheitsmatrix. Die Eckfarben haben die Matrizen $M_1=\left(\begin{smallmatrix}0&1\\0&-1\end{smallmatrix}\right)$, $M_2=\left(\begin{smallmatrix}0&0\\1&1\end{smallmatrix}\right)$, $M_3=\left(\begin{smallmatrix}0&0\\0&-1\end{smallmatrix}\right)$.

Für einen ausgewählten Eckbasisvektor $b_j=a\otimes b$ der Farbe k sei $z_j=\sum_t\langle w_{kt},d_j\rangle d_t$ der bisherige Ausgabeanteil. Die erforderliche Ergänzung $I_2d_j-M_kz_j$ wird genau wie bei F27 zerlegt:

| Farbe | S = uvᵀ | R = u′v′ᵀ | Ergänzung |
|---|---|---|---|
| 1 | (1,0)ᵀ(1,1) | (−1,1)ᵀ(0,1) | S d_j + R(d_j+z_j) |
| 2 | (1,−1)ᵀ(1,0) | (0,1)ᵀ(1,1) | S d_j + R(d_j−z_j) |
| 3 | (1,0)ᵀ(1,0) | (0,1)ᵀ(0,1) | S d_j + R(d_j+z_j) |

Ein innerer Faktor $uv^T$ gibt die Eingabematrizen $au^T$ und $vb^T$. Die erste Ausgabe ist $d_j$, die zweite $d_j\pm z_j$. Damit werden zwei Ergänzungsterme je Eckbasisvektor benötigt, also $108+2\cdot189=486$ Produkte insgesamt.

**gerechnet (Programm)** — Alle 108 rechten Termräume sind im Quotienten zweidimensional. Alle 88209 dualen Paarungen sind korrekt. Die Eckkoordinaten enthalten weder Q-Anteile noch fremde Farbanteile. Alle 486 Faktortripel sind nichtnull. Keine scheiternde Ergänzungsbedingung. Die ersten 108 Produkte im JSON sind Kernterme, anschließend 378 Ergänzungsterme. Die Quotientenbasis und die deterministische Auswahl der Eckbasis sind eigene Implementierungsentscheidungen; die Eingangsdaten werden dadurch nicht verändert.

## 4. Vollständige unabhängige Brent-Prüfung

**gerechnet (Programm)** — `verify.py` importiert keinen Code des Konstruktors und liest die endgültige JSON-Datei erneut. Schema wie F27: `format_version`, `id`, `n`, `k`, `m`, `rank`, `ring`, `products` mit `u`, `v`, `w`; kanonische Dezimalstrings 0 bis 10. Die Ränge der Faktoren werden mit einer eigenständigen inkrementellen Zeilenelimination ermittelt. Für jedes $i,a,b,j$ (i=0..2, a,b=0..1, j=0..98) wird das volle Ergebnis für $E_{ia},E_{bj}$ berechnet und jeder Eintrag mit $\delta_{ab}E_{ij}$ verglichen. Jede Brent-Gleichung lautet

$$\sum_{t=0}^{485}u_t[i,a]v_t[b,j]w_t[h,l]\equiv\delta_{ab}\delta_{ih}\delta_{jl}\pmod{11}.$$

Die Summen werden als exakte `int64`-Skalarprodukte berechnet. Die maximale nichtreduzierte Summe ist höchstens $486\cdot10^3=486000$, also weit unter der Überlaufgrenze. Keine Rundung, Toleranz oder Stichprobe. Die gemeinsame Nutzung von NumPy als Integer-Bibliothek ist keine vollständig unabhängige Softwareumgebung; Konstruktions- und Prüflogik sind getrennt.

| Kontrolle | Ergebnis |
|---|---:|
| Produkte | 486 |
| Matrixeinheitenpaare | 1188 |
| Fehlerhafte Paare | 0 |
| Skalare Brent-Identitäten | 352836 |
| Fehlerhafte Gleichungen | 0 |
| Erste Abweichung | keine |

| (rank u, rank v) | Anzahl |
|---|---:|
| (1,1) | 378 |
| (1,2) | 0 |
| (2,1) | 0 |
| (2,2) | 108 |

Ausgaberänge: 44-mal Rang 2, 442-mal Rang 3.

$$\Delta_A=r+n_{21}+n_{22}-6m=486+108-594=0,$$
$$\Delta_B=r+n_{12}+n_{22}-6m=486+108-594=0.$$

**gerechnet (Programm)** — Originalausgabe:

```text
file 3x2x99-r486-gf11-f108.json sha256 8959a98dc2a27908ab0e142d431776013a4181ad01acd879dc91cc3958afaa99
matrix-unit pairs 1188 failed pairs 0 Brent equations 352836 errors 0
types {(1, 1): 378, (2, 2): 108} output ranks {2: 44, 3: 442}
Delta_A 0 Delta_B 0 first discrepancy None
PASS
```

## 5. Reproduktion und Lieferdateien

**gerechnet (Programm)** — SHA-256 des Zertifikats `3x2x99-r486-gf11-f108.json`:

`8959a98dc2a27908ab0e142d431776013a4181ad01acd879dc91cc3958afaa99`

ZIP enthält Eingabe, Konstruktor, unabhängigen Prüfer, Rekonstruktionsskript, Originalprotokolle, Zertifikat und Bericht. Reproduktion mit Python ≥3.8 und NumPy:

```sh
python3 reconstruct.py # optional, reproduziert Eingabe
git hash-object begleitchat-f108-kern-gf11.json
python3 build.py begleitchat-f108-kern-gf11.json --rank-only
python3 build.py begleitchat-f108-kern-gf11.json
python3 verify.py 3x2x99-r486-gf11-f108.json
sha256sum 3x2x99-r486-gf11-f108.json
```

## 6. Abschluss und Grenzen

**gerechnet (Programm)** — Ziel erreicht. Abbruch nach erfolgreicher Konstruktion und vollständiger Brent-Prüfung. Kein anderer Kern gerechnet, kein Lift, kein Lean, keine Änderung im Repository, kein Push, kein PR.

**offen** — Keine erneute geometrische Vollanalyse der Netzklassen oder der allgemeinen Sätze aus Fables Umleitungsbericht; keine Neuheitsprüfung, keine Optimalitätsaussage, keine Übertragung auf andere Körper. Die direkte Brent-Prüfung ist nicht von diesen weiteren Aussagen abhängig. Keine externe Gegenprüfung, kein Statuswechsel.
