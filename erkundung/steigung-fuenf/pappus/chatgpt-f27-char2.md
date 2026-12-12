Außerhalb der Stufen, ungeprüft, kein Status.

# F27 in Charakteristik 2: 123 Produkte bei m = 25

**gerechnet (Programm) — Volltreffer.** Das F27-Netz einschließlich aller drei Zusatzpunkte und der unveränderten 27 Gewichtsspalten besitzt eine Realisierung über GF(4) mit $x=0$. Daraus wurde ein vollständiges Verfahren mit 123 Produkten konstruiert. Anschließend wurde derselbe Kern nach $\mathbb F_2(t)$ gehoben und nochmals ergänzt. Beide ausgelieferten JSON-Dateien bestehen alle 300 Matrixeinheitenpaare bzw. 22.500 skalaren Brent-Identitäten ohne Fehler. Die Spezialisierung des symbolischen Verfahrens bei $t=X\in\mathrm{GF}(4)$ reproduziert sämtliche Koeffizienten des GF(4)-Verfahrens exakt.

**hergeleitet (Prosa).** Der gemeinsame Nenner des symbolischen Verfahrens ist exakt

$$L(t)=t^2(t+1)^2=t^4+t^2.$$

Seine einzigen Nullstellen im algebraischen Abschluss sind 0 und 1, jeweils mit Vielfachheit 2. Folglich gilt für jeden Körper $K$ der Charakteristik 2 mit mehr als zwei Elementen

$$R_K(\langle 3,2,25\rangle)\le 123=5\cdot25-2.$$

Dies schließt insbesondere GF(4), GF(8), GF(16) sowie sämtliche größeren endlichen und unendlichen Körper der Charakteristik 2 ein. Die obere asymptotische Steigung aus direkter Wiederholung des 25er-Blocks ist $123/25=4{,}92$, eine Verbesserung um $1/325$ gegenüber $64/13$. Keine Aussage zur exakten Rangbestimmung oder zu GF(2).

## 1. Lesestand

**hergeleitet (Prosa).** Nur lesender Zugriff auf [Justus42/matmul-rank-n2m, Commit `3c858552d4afe3016b37d5bb1d11dd44a2e71fea`](https://github.com/Justus42/matmul-rank-n2m/commit/3c858552d4afe3016b37d5bb1d11dd44a2e71fea), den beim Abruf gemeldeten main-Kopf. Commit-Nachricht: `Merge pull request #1029 from Justus42/begleitchat-b89` (Binäres Verfahren bei achtzehn Spalten und Familienschranke). Alle folgenden Dateien liegen unter `erkundung/steigung-fuenf/pappus/`.

| Datei | Git-Blob-SHA (Abruf) | Verwendung |
|---|---|---|
| `claude/fable-e4.md` | `2871ee910e0f89bf075051f90f7af695eb25599c` | §5, F27-Geometrie und Gewichte |
| `begleitchat-f27-kern-gf11.json` | `b2647beeefee224caf8c6d6f9871744317796de8` | Beschriftete 27 Termtripel und Gewichtsmatrix |
| `begleitchat-f27-bau.py` | `7801c949370e66f3d249a354a75de8c2659ece7f` | Herkunft der Koordinaten und Gewichte |
| `chatgpt-f27-zertifikat.md` | `fa9e885156543e4a998e73294dcb6e1e61af24d1` | Fächerquotient, Rangtest, Ergänzung |
| `3x2x25-r123-gf11-f27.json` | `3744f49949608310fa525b1bbdb558f36dae90c6` | JSON-Schema und Vergleichsmetadaten |
| `chatgpt-g2-klein-f2t.md` | `a5f09d4b61535375024bfc9ecdd696824f6e7769` | Vorbild für symbolischen Lift und Nennerprüfung |
| `3x2x13-r64-gf4-new.json` | `dc2619c9d6606d01fbc291918fbecff3bfa404a5` | GF(4)-Kodierung |
| `3x2x13-r64-f2t-g2-readable.json` | `84b7ca26a61397fd1b32e1d445f29d03393989db` | Polynombruchformat und Metadaten |

**hergeleitet (Prosa).** Die F27- und 64er-Zertifikate wurden beim Abruf hinsichtlich Schema und Beispielprodukt inspiziert, nicht erneut vollständig geprüft. Der neue Konstruktor ist eigenständig implementiert. Die Gewichtsmatrix und die Reihenfolge der 27 Terme werden aus Fables Bauplan mit den Koordinatenbasen übernommen, nicht durch eine neue Mutationssuche verändert.

## 2. Eine parametrisierte Realisierung des Netzes

**hergeleitet (Prosa).** Wähle die projektiven Koordinaten in Charakteristik 2 so, dass $A_1=(1,0,0)$, $A_2=(0,0,1)$, $B_1=(0,1,0)$, $C_1=(1,1,0)$ und $C_2=(0,1,1)$. Zwei Parameter $w,s$ liefern die restlichen Netzpunkte:

$$\begin{aligned}
B_2&=(1,w,w),& B_3&=(1,1,s),\\
C_3&=(1,w,ws),& A_3&=(1,1+(w+1)s,ws).
\end{aligned}$$

Die neun Solltripel sind $(A_1,B_1,C_1)$, $(A_1,B_2,C_2)$, $(A_1,B_3,C_3)$, $(A_2,B_3,C_1)$, $(A_2,B_1,C_2)$, $(A_2,B_2,C_3)$, $(A_3,B_2,C_1)$, $(A_3,B_3,C_2)$, $(A_3,B_1,C_3)$. Die Formeln ergeben sich aus den entsprechenden Geradenschnitten: $B_2$ liegt auf $A_1C_2$ und $A_2C_3$, $B_3$ auf $A_1C_3$ und $A_2C_1$, $A_3$ auf $B_1C_3$ und $B_2C_1$; die letzte Inzidenz $A_3,B_3,C_2$ ist dann ebenfalls erfüllt. Die Zusatzpunkte sind dieselben beschrifteten Geradenschnitte wie bei F27:

$$\begin{aligned}
a'&=A_2C_1\cap A_1C_2,\\
b'&=A_1C_1\cap A_3C_2,\\
c'&=A_1C_3\cap A_3C_1.
\end{aligned}$$

**gerechnet (Programm).** Schon der erste getestete Parameterwert $w=s=X$ in $K=\mathbb F_2[X]/(X^2+X+1)$ ergibt den vollständigen Treffer. Danach wird genau diese Wahl durch $w=s=t$ symbolisch angehoben. Die zwölf normierten Punkte lauten (GF(4)-Kodierung: 0,1,2=X,3=X+1):

| Punkt | GF(4) | F₂(t) |
|---|---|---|
| A1 | (1,0,0) | (1,0,0) |
| A2 | (0,0,1) | (0,0,1) |
| A3 | (1,0,3) | (1,t²+t+1,t²) |
| a′ | (1,1,1) | (1,1,1) |
| B1 | (0,1,0) | (0,1,0) |
| B2 | (1,2,2) | (1,t,t) |
| B3 | (1,1,2) | (1,1,t) |
| b′ | (1,3,0) | (1,t+1,0) |
| C1 | (1,1,0) | (1,1,0) |
| C2 | (0,1,1) | (0,1,1) |
| C3 | (1,2,3) | (1,t,t²) |
| c′ | (1,3,1) | (1,1/t,1) |

**gerechnet (Programm).** Alle zwölf Punkte sind projektiv verschieden, alle neun Sollgeraden sind verschieden, und jedes der 27 Termtripel besteht aus drei verschiedenen kollinearen Punkten. `geometry.py` vergleicht zusätzlich alle 108 beschrifteten Punkt-Geraden-Inzidenzen (12 Punkte × 9 Geraden) mit der GF(11)-Referenz aus §5. In beiden neuen Realisierungen gibt es exakt dieselben 33 Inzidenzen, keine fehlende und keine zusätzliche Inzidenz auf den neun Netzgeraden. Das gilt auch für alle drei Zusatzpunkte. Der Test betrifft dieses Netz, nicht sämtliche denkbaren anderen Geraden durch die zwölf Punkte.

## 3. Rangprüfung des Kerns vor der Ergänzung

**hergeleitet (Prosa).** Die Gewichtsspalten werden exakt wie im GF(11)-Kern gewählt: Koordinatenbasen von $H=\langle e_A,e_B,e_C\rangle$, $H_A=\langle e_0,e_B,e_C\rangle$, $H_B=\langle e_0,e_A,e_C\rangle$, $H_C=\langle e_0,e_A,e_B\rangle$ und die drei Umlenkungsgewichte $e_0+e_A$, $e_0+e_B$, $e_0+e_C$. Die 27 Spalten und ihre beschrifteten Tripel stehen in den beiden Kernel-JSON-Dateien im ZIP.

**hergeleitet (Prosa).** Für jeden Term $j$ skaliere ich die ersten beiden Punktvertreter zu $g_j,h_j$, so dass $g_j+h_j$ der normierte dritte Vertreter ist. Die Skalare werden aus einem nichtverschwindenden 2×2-Minor bestimmt. Im formalen 54-dimensionalen Raum $F$ mit Basis $\rho_j,s_j$ sind die farbigen Eckzeilen $s_j,\rho_j,\rho_j+s_j$. Für jeden der zwölf farbigen Punkte und jede der vier Gewichtskomponenten wird die entsprechende gewichtete Summe als Relation in $N\subset F$ eingefügt. Die 48 Ausgangsrelationen werden sämtlich eliminiert.

**gerechnet (Programm).** Lokale Kontrolle der Bedingung B1 mittels $\eta_j=g_j\times h_j$ und Gewicht $a_j$. Die folgenden Werte stimmen über GF(4) und $\mathbb F_2(t)$ exakt überein:

| Punkte | Anzahl | Grad je Punkt | Gewichtsrang je Punkt | Rang der $a_j\otimes\eta_j$ je Punkt |
|---|---:|---:|---:|---:|
| A1, A2, B1, B3, C1, C3 | 6 | 7 | 3 | 6 |
| A3, B2, C2 | 3 | 11 | 4 | 8 |
| a′, b′, c′ | 3 | 2 | 1 | 2 |
| Summe | 12 | 81 | 33 | 66 |

**hergeleitet (Prosa).** Die Rangrechnung für $W$ und $U$ findet zunächst direkt im formalen 162-dimensionalen Raum $K^3\otimes F$ modulo $K^3\otimes N$ statt, noch ohne Wahl einer Quotientenbasis. Hier sind

$$P_1=\langle g_j\otimes s_j\rangle,\quad P_2=\langle h_j\otimes\rho_j\rangle,\quad P_3=\langle(g_j+h_j)\otimes(\rho_j+s_j)\rangle,$$

$$W=P_1+P_2+P_3,\qquad U=W+\langle g_j\otimes\rho_j\rangle.$$

**gerechnet (Programm).** Die Resultate der unabhängigen Rangrechnung, jeweils vor der Tensorergänzung:

| Größe | GF(4) | F₂(t) |
|---|---:|---:|
| ℓ | 27 | 27 |
| Gewichtsmatrixrang | 4 | 4 |
| D | 33 | 33 |
| B1-Rangsumme | 66 | 66 |
| rank N | 29 | 29 |
| e = D − rank N | 4 | 4 |
| m = 54 − rank N | 25 | 25 |
| Farbränge | (16,16,16) | (16,16,16) |
| dim W | 48 | 48 |
| dim U | 75 | 75 |
| x = 4ℓ − D − dim U | 0 | 0 |
| σ_f = 2ℓ − 2D + 3e | 0 | 0 |
| 3m − dim U | 0 | 0 |

Die Farbräume sind direkt und die 27 Q-Generatoren liefern genau 27 weitere Richtungen. Die rechten Termräume aller 27 Kernterme haben im Quotienten Rang 2. Damit greift keine Abbruchbedingung auf dieser Stufe.

## 4. Ergänzung auf 123 Produkte

**hergeleitet (Prosa).** Ich realisiere $F/N$ durch die Nullraumbasis der Relationmatrix, gewonnen durch exakte Elimination mit freien Spalten in aufsteigender Reihenfolge. Alle 27 $q_j=g_j\otimes\rho_j$ und je 16 ursprüngliche Eckgeneratoren pro Farbe werden zur 75-dimensionalen Ausgabebasis gewählt. Die inverse Basismatrix liefert die dualen Ausgabematrizen $d_i$; alle 5.625 dualen Paarungen werden kontrolliert.

Die ersten 27 Produkte besitzen die Eingabematrizen $[g_j\ h_j]$, $[\rho_j;s_j]$ und Ausgabe $d_j$. Für einen ausgewählten Eckgenerator $a\otimes b$ in Farbe $k$ mit Dualmatrix $d_i$ sei $z_i$ der entsprechende bisherige Ausgabeanteil der Kernprodukte. In Charakteristik 2 lautet die Ergänzung in den inneren Indizes $S_kd_i+R_k(d_i+z_i)$, wobei die folgenden äußeren Produkte Rang 1 haben und $S_k+R_k=I_2$:

| Farbe | S_k | R_k |
|---|---|---|
| 1 | (1,0)^T(1,1) | (1,1)^T(0,1) |
| 2 | (1,1)^T(1,0) | (0,1)^T(1,1) |
| 3 | (1,0)^T(1,0) | (0,1)^T(0,1) |

Jeder innere Faktor $uv^T$ gibt die Eingabematrizen $au^T$ und $vb^T$. Das ist die Ergänzungsroutine des GF(11)-Zertifikats, mit sämtlichen Minuszeichen in Pluszeichen überführt. Somit entstehen 27 Kernprodukte und 96 Ergänzungsprodukte. Die Wahl der Quotientenbasis, der Projektivnormalisierung und der Eckbasis ist eine eigene Implementierungsentscheidung.

**gerechnet (Programm).** Beide vollständigen Zertifikate wurden geschrieben; alle Eingabe- und Ausgabematrizen sind nichtnull. JSON-Schema wie im Repository: `format_version`, `id`, `n`, `k`, `m`, `rank`, `ring`, `products`, und je Produkt `u`, `v`, `w`. GF(4)-Koeffizienten sind Dezimalstrings 0 bis 3; symbolische Koeffizienten sind gekürzte Polynombruchstrings mit `^` als Potenzzeichen. Die ersten 27 Produkte bilden den F27-Kern.

## 5. Unabhängige Brent-Prüfung und Nenner

**gerechnet (Programm).** `verify.py` liest die endgültig geschriebenen JSON-Dateien neu und importiert nichts aus `build.py`. Über GF(4) wird eine feste, separat ausgeschriebene Multiplikationstabelle verwendet. Für $\mathbb F_2(t)$ werden die Koeffizienten mit SymPy als Polynomquotienten gelesen, modulo 2 gekürzt und ihre Nenner zum kgV $L$ vereinigt. Dann wird jeder Koeffizient mit $L$ multipliziert; die 22.500 Gleichungen sind nun Polynomgleichungen mit Zielwert 0 oder $L^3$. Die Summation erfolgt mit XOR, die Multiplikation durch binäre Polynomfaltung. Keine Punktstichprobe als Ersatz für die symbolische Identität.

Explizit wird für alle sechs Indizes die Gleichung

$$\sum_{j=1}^{123} u_j[i,a]v_j[b,c]w_j[h,d]=\delta_{ab}\delta_{ih}\delta_{cd}$$

geprüft, mit $0\le i,h<3$, $0\le a,b<2$, $0\le c,d<25$. Die Eingaberänge werden unabhängig über alle 2×2-Minoren bestimmt.

| Kontrolle | GF(4) | F₂(t) |
|---|---:|---:|
| Produkte | 123 | 123 |
| Matrixeinheitenpaare | 300 | 300 |
| Fehlerhafte Paare | 0 | 0 |
| Skalare Brent-Identitäten | 22.500 | 22.500 |
| Fehlerhafte Identitäten | 0 | 0 |
| Termtyp (2,2) | 27 | 27 |
| Termtyp (1,1) | 96 | 96 |
| Andere Termtypen | 0 | 0 |
| Δ_A, Δ_B | 0,0 | 0,0 |

**gerechnet (Programm).** Vollständige Faktorisierung des kgV aller gekürzten Koeffizientennenner:

| Faktor | Grad | Vielfachheit |
|---|---:|---:|
| t | 1 | 2 |
| t+1 | 1 | 2 |

Keine weiteren Faktoren. Somit $L=t^2(t+1)^2$. Der Prüfer bestimmt das kgV direkt aus allen serialisierten Koeffizienten, nicht aus einer angenommenen Parameterbedingung.

**gerechnet (Programm).** Beim Spezialisierungstest werden die 123 Produkte des symbolischen Zertifikats bei $t=X$ mit den 123 Produkten des separat konstruierten GF(4)-Zertifikats in derselben Reihenfolge verglichen. Anzahl verglichener Koeffizienten: $123(6+50+75)=16.113$. Abweichungen: 0. Es handelt sich nicht nur um zwei Verfahren gleicher Breite, sondern um einen Lift genau des gefundenen GF(4)-Verfahrens.

**hergeleitet (Prosa).** Für jedes $a\in K\setminus\{0,1\}$ mit char $K=2$ sind sämtliche Koeffizienten definiert. Die polynomiale Brent-Identität nach Nennerbeseitigung spezialisiert sich und kann durch $L(a)^3\ne0$ dividiert werden. Daraus folgt die oben angegebene Schranke für sämtliche Körper der Charakteristik 2 außer GF(2). Eventuelles Verschwinden einzelner Produkte bei anderen Spezialisierungen schadet einer oberen Schranke nicht.

## 6. Dateien, SHA-256 und Reproduktion

**gerechnet (Programm).** SHA-256 der beiden endgültigen Tensorzertifikate:

```text
b8c8ab3e08ebd46777a03205af0db38b3e0770a68fd7ff9ad35d22c386f84bdd  3x2x25-r123-gf4-f27.json
906050142ce4e91b1533f5c527f7faa5b00af8cf202e2d1d776106b2866fcf99  3x2x25-r123-f2t-f27.json
```

Das ZIP `f27-char2-skripte.zip` enthält `build.py` (Konstruktor), `verify.py` (separater Brent-Prüfer), `geometry.py` (Inzidenzvergleich), beide Kernel-JSONs, beide Tensorzertifikate, die Programmlogs, `SHA256SUMS` und diesen Bericht. Reproduktion aus dem entpackten Verzeichnis mit Python 3 und SymPy (getestet mit SymPy 1.14.0):

```sh
python3 build.py gf4
python3 build.py f2t same
python3 geometry.py
python3 verify.py 3x2x25-r123-gf4-f27.json
python3 verify.py 3x2x25-r123-f2t-f27.json 3x2x25-r123-gf4-f27.json
sha256sum -c SHA256SUMS
```

**gerechnet (Programm).** Beide Brent-Prüfungen enden mit `PASS`. Der symbolische Prüflauf meldet zusätzlich `denominator LCM t**4 + t**2 factors [('t', 2), ('t + 1', 2)]` sowie `GF4 specialization at X: coefficient mismatches 0`. SymPy 1.14 meldete bei der Faktorsortierung eine DeprecationWarning zu Vergleichen modularer Ganzzahlen; die Rechnung und beide Prüfungen liefen vollständig durch. Keine numerische Approximation.

## 7. Abbruch und Grenzen

**gerechnet (Programm).** Ziel erreicht beim ersten GF(4)-Parameterpaar und anschließend beim ersten symbolischen Lift. Keine separate Suche oder explizite Ausgabe von GF(8)- und GF(16)-Zertifikaten, da die nachfolgende Nennerrechnung beide Körper ohnehin erfasst. GF(2) wurde auftragsgemäß nicht verfolgt. Kein Lean, keine Änderung am Repository, kein Push, kein PR.

**offen.** Kein Anspruch auf Optimalität, keine vollständige Enumeration aller F27-Realisierungen, keine externe Neuheitsprüfung, keine erneute H-/GKS-Aufzählung und keine Prüfung nach Abschnitt 5 des Projektprotokolls. Die vollständige Brent-Prüfung der fertigen Tensorzerlegungen ist davon unabhängig. Die Ergebnisse sind für eine unabhängige Gegenrechnung bestimmt. Kein Statuswechsel.
