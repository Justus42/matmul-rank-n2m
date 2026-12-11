Außerhalb der Stufen, ungeprüft, kein Status.

# ChatGPT: A₁₁, Rang zwei mit zwei verschiedenen Determinantenfaktoren

**übernommen (Quelle)** — Antwort von ChatGPT im Abo auf Auftrag 2 des Begleitchats vom 11.12.2026. Justus hat sie in den Begleitchat kopiert; sie ist unverändert. Beim Kopieren sind Formelstellen verloren gegangen, dort steht nichts.

---

2m 11s nachgedacht

### A₁₁ – Rang zwei mit zwei verschiedenen Determinantenfaktoren

Außerhalb der Stufen, ungeprüft, kein Statuswechsel.

Ergebnis: Der Bézout-Mechanismus aus R2.1 überträgt sich nicht unmittelbar auf den Typ mit verschiedenen Linearformen. Die entscheidende gemeinsame Gradientenrichtung der beiden Quartiken geht bereits im diagonalen Untertyp verloren. Ich kann diese Bruchstelle durch ein explizites lokales Beispiel belegen.

Lesestand: `Justus42/matmul-rank-n2m`, `main`, Commit [`ae03e4883e854d86ece0dd97e18f1a1617a719d3`](https://github.com/Justus42/matmul-rank-n2m/commit/ae03e4883e854d86ece0dd97e18f1a1617a719d3).

Lesebasis: [AF §§1–3](https://github.com/Justus42/matmul-rank-n2m/blob/ae03e4883e854d86ece0dd97e18f1a1617a719d3/erkundung/char2-allgemein/chatgpt-a-familie-9-11.md) und R2.1 aus `chatgpt-a11-rang2-operatorstarrheit.md`. Letztere Datei ist am gelesenen Commit noch nicht vorhanden; ich habe sie vollständig für den relevanten Abschnitt aus der Dateibibliothek abgerufen.

### 1\. Teilfrage: Welche Gleichungen liefert die reduzible Determinante?

Hergeleitet. Über dem algebraischen Abschluss gibt es bis auf konstante Zeilen- und Spaltenwechsel sowie homogene Koordinatenwechsel zwei Normalformen:

M_{\\mathrm D}(X)=
\\begin{pmatrix}
X_0&0\\\\
0&X_1
\\end{pmatrix},
\\qquad
M_{\\mathrm T}(X)=
\\begin{pmatrix}
X_0&X_2\\\\
0&X_1
\\end{pmatrix}.

Die erste entspricht einem zweidimensionalen, die zweite einem dreidimensionalen Raum von Koeffizientenmatrizen. Im dreidimensionalen Fall muss das definierende Spurpaarungsfunktional Rang eins haben, da andernfalls die Determinantenquadrik glatt wäre.

Für eine aktive Ω-Gerade mit Normale gilt weiterhin

h=\\lambda n^{\[2\]},\\qquad \\lambda\\ne0.

Ihre beiden Schnittpunkte mit der Determinantenkurve sind

P_0=(0,n_2,n_1),\\qquad
P_1=(n_2,0,n_0).

Für sind diese verschieden.

### Diagonaler Typ

Aus der binären Relationsgleichung AF (13) folgen zwei Quartiken:

D_1(n)=n^{\[2\]}\\cdot F_1(P_0)=0,D_2(n)=n^{\[2\]}\\cdot F_2(P_1)=0.

Anders als in R2.1 haben diese die Gestalt

\\begin{aligned}
D_1&=Q_1^2+n_1n_2R_1^2,\\\\
D_2&=Q_2^2+n_0n_2R_2^2.
\\end{aligned}

Daher gilt in Charakteristik zwei:

\\begin{aligned}
\\nabla D_1&=R_1^2(0,n_2,n_1),\\\\
\\nabla D_2&=R_2^2(n_2,0,n_0).
\\end{aligned}

Genau hier bricht R2.1: Die Gradienten sind außerhalb im Allgemeinen unabhängig, sofern beide nicht verschwinden.

### Dreieckiger Typ

Hier liefert der Linkskern von statt einer Quartik eine Quintik:

D_1(n)=n^{\[2\]}\\cdot
\\bigl(n_2F_1(P_0)+n_1F_2(P_0)\\bigr).

Die zweite Gleichung bleibt eine Quartik:

D_2(n)=n^{\[2\]}\\cdot F_2(P_1).

Für gewöhnliche Sekanten mit sind die jeweiligen beiden Gleichungen sogar hinreichend für die binäre Teilbarkeit: Die beiden Nullstellen der eingeschränkten Determinante sind einfach, und die Linkskernbedingungen gewährleisten die Teilbarkeit des adjungierten Zählers.

Damit ist der lokale Teilbarkeitstest reduziert. Eine globale Rangschranke folgt daraus noch nicht.

### 2\. Teilfrage: Schließt die Bézout-Zählung trotzdem?

Nein, jedenfalls nicht mit dem Schnittmultiplizitätsargument aus R2.1.

Dort wurde jeder isolierte gemeinsame Nullpunkt mindestens doppelt gezählt. Im diagonalen Typ ist diese Verdopplung nicht mehr gerechtfertigt.

Für zwei nichtproportionale Quartiken ergibt sich bei Anwendung derselben Gcd-Zerlegung wie in R2.1 lediglich:

| Gcd-Grad | Kubikrang auf dem Gcd | Restpunkte höchstens | Gesamtrang höchstens |
| -------- | --------------------- | -------------------- | -------------------- |
| 0        | 0                     | 16                   | 16                   |
| 1        | 4                     | 9                    | 13                   |
| 2        | 7                     | 4                    | 11                   |
| 3        | 9                     | 1                    | 10                   |

Keine dieser Abschätzungen widerspricht dem notwendigen Kubikrang zehn aus AF §2.3. Selbst Gcd-Grad drei liefert nur Gleichheit statt Widerspruch.

Im dreieckigen Typ ist bereits die gewöhnliche Schnittzahl der teilerfremden Kurven mit zu groß.

### Expliziter Nachweis der Bruchstelle

Die fehlende Schnittmultiplizität ist nicht bloß eine Beweislücke in der Abschätzung. Wähle im diagonalen Typ

F_1=(X_1X_2,X_2^2,0),F_2=(X_2^2,X_0X_2,0).

Dann erhält man

D_1=n_0^2n_1n_2+n_1^4,D_2=n_1^2n_0n_2+n_0^4.

Am Normalenpunkt verschwinden beide Quartiken. Ihre Gradienten sind dort jedoch

\\nabla D_1=(0,1,1),\\qquad
\\nabla D_2=(1,0,1).

Der Schnitt ist transversal und besitzt folglich Schnittmultiplizität genau eins.

Die zugehörige Rohgerade erfüllt auch die binäre Teilbarkeitsbedingung, da sie die beiden Determinantenkomponenten in verschiedenen Punkten schneidet.

Das Beispiel ist ausdrücklich nur lokal. Es behauptet weder vollen Θ-Rang zwölf noch globale Operator- oder Y-Realisierbarkeit.

### Abschluss gemäß Abbruchregel

| Aussage                                 | Status                                |
| --------------------------------------- | ------------------------------------- |
| Zwei Normalformen der reduziblen Matrix | Hergeleitet                           |
| Quartik–Quartik-Test im diagonalen Typ  | Hergeleitet                           |
| Quintik–Quartik-Test im dreieckigen Typ | Hergeleitet                           |
| Doppelte Schnittzählung wie in R2.1     | Durch lokales Gegenbeispiel widerlegt |
| Ausschluss des reduziblen Typs          | Offen                                 |

Der fehlende Hebel ist eine zusätzliche globale Bedingung, die einfache Schnittpunkte beschränkt oder ihre gemeinsame Kubikauswertung degenerieren lässt. Die binären Relationsgleichungen allein erzwingen die dafür benötigte Schnittmultiplizität nicht.

Abbruch an dieser Stelle. Keine weitere Profilrechnung, kein Angriff auf das Operatorbudget, kein Lean-Lauf und keine Repo-Änderung.
