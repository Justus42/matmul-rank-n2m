Außerhalb der Stufen, ungeprüft, kein Status.

# F40 und F108 auf der affinen Ebene über GF(3)

**gerechnet (Programm)** — Beide Verfahren für $3\times 2$ mal $2\times m$ erfüllen $25r<123m$. Die kleinere Steigung ist $486/99=54/11$. Die beiden JSON-Dateien enthalten die vollständigen bilinearen Verfahren.

| Bau | $m$ | $r$ | $25r$ | $123m$ | $123m-25r$ |
|---|---:|---:|---:|---:|---:|
| F40 | 37 | 182 | 4550 | 4551 | 1 |
| F108 | 99 | 486 | 12150 | 12177 | 27 |

**hergeleitet (Prosa)** — Durch Aufteilen der rechten Matrix in Blöcke von 99 Spalten und direkte Multiplikation der höchstens 98 Restspalten ergibt sich über GF(3) die asymptotische obere Steigung $54/11$. Der Abstand zu $123/25$ ist $3/275$. Da alle Koeffizienten im Primkörper liegen, gelten die Identitäten über jedem Körper der Charakteristik drei.

## Geometrie und Kollisionen

**übernommen (Quelle)** — Ausgangspunkt ist `main` bei `bd36f6cd1e32db5e5eb13f350cac3b31122e6764`. Die Termlisten und Gewichte aus `begleitchat-f40-kern-gf11.json` und `begleitchat-f108-kern-gf11.json` stammen aus `begleitchat-f40-f108-bau.py` nach `claude/fable-umleitung.md` §§4–5. Die strenge Realisierung in `chatgpt-f108-q-char3.md` verlangt neun verschiedene Zusatzorte und schließt einen gemeinsamen Schnittpunkt aller Geraden derselben Klasse aus. Die Lesenotiz `begleitchat-lesenotiz-fable-dichte-bloecke.md` §§21–24 beschreibt auch die zusätzliche Inzidenz je Zusatzpunkt bei F27 über GF(3).

**hergeleitet (Prosa)** — Die alten Koordinaten dienen als Namen. Nummeriere die Indizes ab null, sodass $A_i,B_j,C_k$ für $k=i+j$ ein Netztripel bilden. Setze in homogenen Koordinaten über GF(3)
$$
A_i=(1,0,i),\qquad B_j=(1,1,j),\qquad C_k=(1,2,-k).
$$

**hergeleitet (Prosa)** — Die Gerade hat im affinen Teil die Gleichung $y=i+dx$ mit $d=j-i$, denn $i+2d=-i-j$. Die drei Geraden einer Klasse haben dieselbe Steigung und schneiden sich im Fernpunkt $H_d=(0,1,d)$. Ersetze bei jeder Umleitung die betroffene Ecke durch $H_d$. Die beiden anderen Ecken bestimmen die Gerade eindeutig. Jedes benutzte Tripel besteht weiter aus drei verschiedenen kollinearen Punkten. Insgesamt genügen neun affine Orte und drei Fernpunkte.

**hergeleitet (Prosa)** — Jede Farbe erhält am selben geometrischen Ort eigene Gleichungen. Bei F40 fallen nur Zusatzpunkte verschiedener Farben zusammen. Bei F108 treffen an jedem $H_d$ je Farbe drei Paare von Termen zusammen. Ein Paar trägt zweimal dasselbe Gewicht $e_v+e_w$. Da der Flip in einer festen Farbe die Dreiecke paarweise vertauscht, haben verschiedene Paare dieser Farbe disjunkte Gewichtsträger. Die lokale gewichtete Summe lässt sich daher durch Auswahl je einer Koordinate wieder in die drei ursprünglichen Paarsummen zerlegen. Umgekehrt ist jede neue Zeile eine Summe alter Zeilen. So bleibt der formale Relationenraum $N$ erhalten. Die Unabhängigkeit der späteren Tensorbasis muss zusätzlich kontrolliert werden, da sich die Punktvektoren ändern.

**gerechnet (Programm)** — Beispiel F108, Farbe A bei $H_0$. Die Gewichtsträger in der Reihenfolge der Kernterme sind $\{3,15\},\{5,10\},\{6,12\},\{5,10\},\{6,12\},\{3,15\}$ bei Zählung der Gewichtszeilen ab null. Dieser farbige Punkt hat Grad sechs und Gewichtsrang drei. `codex-gf3/bau.py` vergleicht für beide Kerne die reduzierten Zeilenstufenformen von $N$ vor und nach Zusammenlegung der Punkte, jeweils über GF(3). Sie stimmen in beiden Fällen überein.

## Vom Kern zu den Produkten

**übernommen (Quelle)** — Quotient und Ergänzung folgen `chatgpt-f27-char3.md` §§3–4 und `chatgpt-f108-zertifikat.md` §§2–3. Für $\ell$ Kernterme hat der formale Raum Dimension $2\ell$. Mit den Basisvektoren $\rho_t,s_t$ je Kernterm bilde für die Farben A, B, C die Eckzeilen $s_t,-\rho_t,\rho_t-s_t$. Summiere sie je farbigem Punkt mit jeder Zeile der Gewichtsmatrix als Koeffizienten. Ihr Spann ist $N$. Im Quotienten der Dimension $m=2\ell-\dim N$ bezeichnen $\rho_t,s_t$ nun die Bilder der Basisvektoren. Skaliere die ersten beiden Punktvertreter zu $g_t,h_t$, sodass ihre Summe den dritten ergibt.

**gerechnet (Programm)** — Wähle alle $q_t=g_t\otimes\rho_t$ und pro Farbe eine Basis aus den Zeilen $w_{At}=g_t\otimes s_t$, $w_{Bt}=h_t\otimes\rho_t$, $w_{Ct}=(g_t+h_t)\otimes(\rho_t-s_t)$. Die so gestapelte Matrix $B$ ist jeweils quadratisch. Das Programm kontrolliert $BB^{-1}=I_{3m}$ modulo drei. Die Tabelle gibt die Dimensionen der drei Eckräume und des Gesamtraums $U$ an.

| Bau | $\ell$ | $\dim N$ | $m$ | A | B | C | $\dim U$ | skalare Brent-Gleichungen | Fehler |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| F40 | 40 | 43 | 37 | 23 | 24 | 24 | 111 | 49 284 | 0 |
| F108 | 108 | 117 | 99 | 63 | 63 | 63 | 297 | 352 836 | 0 |

**hergeleitet (Prosa)** — Lies die Spalten $d_j$ von $B^{-1}$ als $3\times m$-Ausgaben. Zu $q_t$ gehören die Eingaben $[g_t\ h_t]$ und $\begin{bmatrix}\rho_t\\s_t\end{bmatrix}$ sowie die Ausgabe $d_t$. Die vier inneren Blöcke ergeben pro Term die Matrix
$$
\begin{pmatrix}q_t&w_{At}\\ w_{Bt}&q_t+w_{Bt}-w_{At}-w_{Ct}\end{pmatrix}.
$$

**hergeleitet (Prosa)** — Für eine gewählte Eckzeile $b_j$ der Farbe $X$ ist $z_j=\sum_t(w_{Xt}d_j)d_t$ der zugehörige Ausgabeanteil, wobei $w_{Xt}d_j$ die Zeilen-Spalten-Paarung meint. Die beiden Rang-eins-Produkte aus der Tabelle in `chatgpt-f108-zertifikat.md` §3 ergänzen diesen Anteil zu $I_2d_j$. Damit kosten die $3m-\ell$ Eckzeilen je zwei Produkte. Insgesamt ist $r=\ell+2(3m-\ell)=6m-\ell$.

## Reproduktion und Prüfausgaben

**gerechnet (Programm)** — Aufrufe aus `erkundung/steigung-fuenf/pappus/` mit Python 3.12.14 und NumPy 2.3.5. Der Konstruktor prüft für jedes innere Indexpaar $(a,b)$ die gesamte Koeffizientenmatrix gegen $\delta_{ab} I_{3m}$ modulo drei. Der separate Prüfer liest die JSON-Dateien neu ein. Beim erneuten Bau blieben die SHA-256-Werte gleich. Der letzte Lauf dauerte rund 0,7 Sekunden für den Bau beider Dateien und rund 0,9 bzw. 9,5 Sekunden für die Prüfer. Es gab keine längere Suche.

```sh
python3 -I codex-gf3/bau.py
python3 -I begleitchat-pruefung-json.py 3x2x37-r182-gf3-codex.json 3
python3 -I begleitchat-pruefung-json.py 3x2x99-r486-gf3-codex.json 3
```

**gerechnet (Programm)** — Die Ausgabe von `begleitchat-pruefung-json.py` mit $p=3$ enthält die SHA-256-Werte beider Dateien.

```text
file 3x2x37-r182-gf3-codex.json sha256 47c57c5b5eba356e7c5efbd03082d8dc31206cfe9f06f54d05a6ffbed6f6e729
n,k,m,r,p 3 2 37 182 3  zero terms 0
unit-pair checks 444 failed 0  random checks 200 failed 0
types [((1, 1), 142), ((2, 2), 40)]  Delta_A 0  Delta_B 0  5m - r = 3
file 3x2x99-r486-gf3-codex.json sha256 6b14c27cd5245ce7cdb06e85ce01a0ce72e6ab7f9a7f6110ea3c1cc5aa6da392
n,k,m,r,p 3 2 99 486 3  zero terms 0
unit-pair checks 1188 failed 0  random checks 200 failed 0
types [((1, 1), 378), ((2, 2), 108)]  Delta_A 0  Delta_B 0  5m - r = 9
```

**offen** — Ob über GF(3) eine kleinere Steigung als $54/11$ erreichbar ist, bleibt offen. Die Rechnungen liefern obere Schranken und keine Minimalität der Produktzahlen.
