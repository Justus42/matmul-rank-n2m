Außerhalb der Stufen, ungeprüft, kein Status.

# ⟨4,2,m⟩: Reichweite der Dreierkette bei wachsendem m

## 0. Ergebnis und Abbruch

**[hergeleitet]** Schritt 1 trägt in der verlangten Allgemeinheit **nicht**. Die Dreierkette aus dem 425-Beweis verwendet neben der Existenz zweier gemeinsamer Kerndimensionen wesentlich die Zieldimension fünf des verkürzten rechten Auswertungsraums. Für beliebiges $m\ge5$ ergibt die Verkürzung bei $s=\dim D\ge2$ nur

$$
\dim D'=2,\qquad \dim\mathcal B'=m-s+2.
$$

Die für den bisherigen Beweis benötigte Schranke $\dim\mathcal B'\le5$ folgt daraus erst für $s\ge m-3$, nicht schon für $s\ge2$. Die erste nicht übertragbare Stelle ist (9) in §3.2 der Rechteckdatei beziehungsweise (9'–10') in §3.1 der 425-Datei. Damit fehlt anschließend (11), die Schranke $\dim(\mathcal C+M\mathcal C)\le5$.

**[offen]** Dies ist eine Grenze des bisherigen Beweises, kein Gegenbeispiel zur behaupteten Ranguntergrenze und kein Nachweis der Existenz eines echten Verfahrens mit einem solchen Kern. Gemäß Abbruchregel endet der Auftrag hier nach der Diagnose von Schritt 1. Keine vollständigen Profiltabellen für $m=5,\ldots,12$, keine neuen Ausschlüsse der Restprofile und keine neue Ranguntergrenze.

## 1. Lesestand

**[übernommen]** Repository `Justus42/matmul-rank-n2m`, `main`, fixierter Lesestand [`f213d4923e379dc99abbe16e1299b56af62d5f90`](https://github.com/Justus42/matmul-rank-n2m/commit/f213d4923e379dc99abbe16e1299b56af62d5f90), nur gelesen. Maßgebliche Dateien:

- [`erkundung/chatgpt-425-dreierkette.md`](https://github.com/Justus42/matmul-rank-n2m/blob/f213d4923e379dc99abbe16e1299b56af62d5f90/erkundung/chatgpt-425-dreierkette.md), insbesondere §§2.2–2.3, 3.1–3.3 und 4.
- [`erkundung/chatgpt-425-sternprofile.md`](https://github.com/Justus42/matmul-rank-n2m/blob/f213d4923e379dc99abbe16e1299b56af62d5f90/erkundung/chatgpt-425-sternprofile.md), §§2–3, insbesondere die Definition von $D$, $N$ und $\delta$.
- [`erkundung/n2n/chatgpt-rechteck-dreierkette.md`](https://github.com/Justus42/matmul-rank-n2m/blob/f213d4923e379dc99abbe16e1299b56af62d5f90/erkundung/n2n/chatgpt-rechteck-dreierkette.md), §§1.3, 2 und 3.2–3.4, insbesondere (5), (9), (11), (12).

**[übernommen]** Yang, [arXiv:2609.14393v3](https://arxiv.org/html/2609.14393v3), Satz 2 und Gleichung (1), wie im Auftrag und den Repo-Dateien angegeben. Die Untergrenze $6m+1$ und die Profilungleichungen werden hier nur als Eingänge benutzt; die externe Quelle wurde nicht erneut geprüft. Die Abbruchdiagnose selbst benötigt keine neue Anwendung von Yangs Satz.

## 2. Exakte Stelle des Dimensionsverlusts

**[übernommen]** Arbeite in der generischen Normalform über $F=K(z)$ mit $X=F^4$, $Y=F^m$. Wie in der 425-Datei seien $a,b$ die Auswertungsabbildungen, $x_0$ die linke Richtung mit vollständig nichtverschwindendem Auswertungsvektor, und

$$
\mathcal A=\{a(x)\oslash a(x_0):x\in X\},\qquad
\mathcal B=b(Y),\qquad \mathcal N=b(D).
$$

Es gelten $\dim\mathcal A=4$, $\dim\mathcal B=m$, $\dim\mathcal N=s=\dim D$, $1\in\mathcal A$, die starke Normalisierung (SN) und die Produktinklusion

$$
\mathcal A\odot\mathcal N\subseteq\mathcal B.
$$

Hier bedeutet das Produkt zweier Räume den linearen Spann ihrer koordinatenweisen Produkte. Die Herleitung von $(S_y)$ mit injektivem $E_y:X\to Y$ setzt keine spezielle rechte Dimension fünf voraus.

**[hergeleitet]** Sei $s\ge2$. Wähle $s-2$ Produktkoordinaten $Z$, auf welche $\mathcal N$ surjektiv projiziert. Wegen der Inklusion $\mathcal N\subseteq\mathcal B$ ist auch die Projektion von $\mathcal B$ auf $Z$ surjektiv. Definiere

$$
D'=\{y\in D:b(y)_t=0\text{ für alle }t\in Z\},\quad
\mathcal B'=\{u\in\mathcal B:u_t=0\text{ für alle }t\in Z\}.
$$

Rang-Nullität und die Produktinklusion ergeben genau

$$
\boxed{\dim D'=2,\quad\dim\mathcal B'=m-s+2,\quad
\mathcal A\odot b(D')\subseteq\mathcal B'.}\tag{V}
$$

**[hergeleitet]** In der Rechteckdatei ist in (5) bereits $s=m-n+1$ erzwungen. Erst durch Einsetzen dieser Gleichheit in (V) folgt dort (9): $\dim\mathcal B'=n+1$. Für $n=4$ lautet diese Voraussetzung $s=m-3$. In der 425-Datei gilt sie automatisch bei $m=5$ und $s=2$; sogar bei größerem $s$ kann man dort einfach einen zweidimensionalen Teilraum wählen, denn schon $\mathcal B$ hat Dimension fünf. Für allgemeines $m$ ist die Gleichheit hingegen kein Bestandteil von $s\ge2$.

**[hergeleitet]** Alle weiteren Schritte bis zur Wahl von $y_0,y_1$ in $D'$, zur Injektivität von $X\to\mathcal C$ und zum Eigenvektorausschluss (12) sind dimensionsunabhängig. Aber die Einschränkung auf den gemeinsamen Träger und die Division durch $b(y_0)$ liefern aus (V) nur

$$
\dim\mathcal C=4,\qquad
\dim(\mathcal C+M\mathcal C)\le m-s+2.
$$

Setze $k=\dim(\mathcal C+M\mathcal C)-4$. Das Kettenlemma zählt dann mit denselben Abbildungen wie bisher

$$
\dim\mathcal C_1=4-k,\qquad
\dim\mathcal C_2\ge \dim\mathcal C_1-\dim(\mathcal C/\mathcal C_1)=4-2k.
$$

Die bisherige Abschätzung erzwingt $k\le m-s-2$. Bei $s=m-3$ gilt also $k\le1$ und $\dim\mathcal C_2\ge2$. Bereits bei $m=6,s=2$ gibt sie nur $k\le2$, also $\dim\mathcal C_2\ge0$ im ungünstigsten Fall. Ein Nichtnullvektor für die unabhängige Dreierkette ist damit nicht mehr garantiert. Die Rückkehridentität (R) und der Schluss (14) wären bei gegebener Dreierkette weiterhin gültig; gerade die Erzeugung dieser Kette ist nicht gesichert.

## 3. Konkrete numerische Diagnose (keine neue Fallanalyse)

**[hergeleitet]** Das Problem lässt sich schon bei $m=6$ innerhalb der vorgegebenen Zahlenungleichungen sehen. Bei hypothetischer Länge $6m+1$ gelten $\dim Q=m+1$ und wie zuvor

$$
3\le\rho\le\min(m,l),\quad l\le m+1,\quad h\le l+3,\quad
2h\ge3\rho+l+2\delta.
$$

Der folgende einzelne Zahlenzeuge dient ausschließlich der Identifikation der fehlenden Voraussetzung in Schritt 1; er ist keine Enumeration oder neue Ausschlussrechnung.

| m | ρ | l | h | δ | dim N | dim D | dim verkürzter rechter Raum |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 6 | 4 | 6 | 9 | 0 | 2 | 2 | 6 |

**[hergeleitet]** Die Schranken sind erfüllt: $h-l=3$, $2h=18=3\rho+l+2\delta$, $l=6\le7$. Weil $\delta=0$, ist $D=N$ und $\dim D=6-4=2$ exakt. Somit ist sogar unter den im Auftrag verlangten Profilbedingungen die für die alte Kette nötige Gleichheit $s=m-3=3$ nicht aus der bloßen Zweikernbedingung ableitbar. Es wird nicht behauptet, dass dieser Zahlenzeuge durch ein echtes Matrixmultiplikationsverfahren realisiert wird.

## 4. Abbruchentscheidung und korrigierte Schnittstelle

**[hergeleitet]** Die richtige hinreichende Schnittstelle des unveränderten verkürzenden Dreierkettenbeweises bei $n=4$ ist $\dim D\ge m-3$ (für $m\ge5$); allgemeiner genügt ein zweidimensionaler Teilkern mit gemeinsamem Produktrang höchstens fünf. Die bloße Aussage $\dim D\ge2$ reicht als Eingang der bisherigen Dimensionsargumentation nur bei $m=5$. Dies korrigiert die vorgeschlagene Verallgemeinerung, nicht den ursprünglichen Ausschluss der fünf 425-Profile. Keine der Rechnungen hängt von der Charakteristik ab.

**[offen]** Ob ein stärkeres Strukturargument die fehlende Paarraumschranke dennoch erzwingt oder eine andere Quadrik liefert, wird hier nicht untersucht. Ebenso wird nicht ermittelt, für welche $m$ alle zulässigen Profile eine stärkere Kernbedingung erfüllen. Der Auftrag verlangt ausdrücklich den Abbruch, falls Schritt 1 nicht trägt. Deshalb werden Schritt 2 und die angeforderten vollständigen Profiltabellen nicht ausgeführt. Keine Repo-Änderung, kein Lean, keine Verfahrenssuche, keine numerische Enumeration; nur symbolische Dimensionsrechnung.
