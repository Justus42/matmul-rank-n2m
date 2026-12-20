Außerhalb der Stufen, ungeprüft, kein Status.

# Binäres M17a: Der Normalenträger schließt die Sättigung bei u = 2 aus

OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Keine Repo-Änderung.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **\(B=3,\ a_b=1\) fällt bei \(u=2\).** | Hergeleitet, unter den übernommenen Rahmeneingängen | Binäres M17a, \((k,L)=(15,26)\), \(w=\dim I=0\); genau sechs Hilfstupel mit \(R=0\). |
| Die sieben Normalenklassen müssen zusammen mindestens sechs effektive Trägerdimensionen liefern: \(\sum_P \min(2,\dim D_P)\ge6\). | Hergeleitet | Derselbe \(u=2\)-Zweig, auch ohne Sättigung. Hier \(D=U+b_0U\), \(D_P\) ist seine Projektion auf die Klasse \(P\). |
| Bei \(u=2\) bleiben 20 der bisherigen 26 Hilfstupel. | Nachgerechnet | Nur die vier in §4 aufgelisteten Gruppen; kein Ausschluss des Profils insgesamt. |

## 1. Notation und Eingänge

**Übernommen:** [Opus, M17a und §3.3](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/char2-allgemein/opus-m17-defekt.md), [Hilfsdimensionen](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/char2-allgemein/opus-m17-defekt/profile_m17.py), [9–11, (1)–(3), (14)–(17)](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/char2-allgemein/chatgpt-restprofile-9-11.md). Der betrachtete Zweig hat \(W\) zweidimensional, \(I=0\), \(h^*=g=e=0\), \(q=d_\Omega=1\) und \(u=2\). Deshalb liegen die Richtungsfehler \(u_\lambda(h),w_\lambda(h)\) auf \(H\) in \(U=S\cap F^\Omega\), da \(\ell_0=0\) und \(K'=S\). Die Raumdimension \(\dim D=4-a_b\) folgt aus \(D=U+b_0U\); \(b_0\) kann generisch auf \(\Omega\) als nichtverschwindend gewählt werden. Schreibe \(\mathcal B=\psi(H)\), \(B=\dim\mathcal B\).

Die beiden verwendeten Liftidentitäten auf \(\Omega\) lauten
\[
 c_\lambda\psi(h)=b_0u_\lambda(h)-w_\lambda(h),\qquad
 c_\lambda h=a_\lambda\psi(h)+u_\lambda(h)-\psi(a_\lambda h)\quad(h\in W),
\]
mit \(c_\lambda\) generisch nirgends null. Der zweite Ausdruck betrifft \(h\in W\), weil dann \(a_\lambda h\in H\). Insbesondere liegt \(c_\lambda\mathcal B\subset D\) für jede generische Richtung.

## 2. Zwei getrennte Labels für die Rang-zwei-Stellen

**Hergeleitet:** Zu jeder binären linken Rang-zwei-Matrix \(A_\omega\) gehört ihre binäre Spaltenebene, also eine Fano-Gerade mit Normalenrichtung \(P\). Die bewegte Normale \(N=a\times b\) ist, bis auf einen nichtnulligen Stellenfaktor und einen festen dualen Koordinatenwechsel, dieselbe Richtung. Für zwei unabhängige generische Richtungen \(\lambda,\mu\) nimmt \(r=c_\mu/c_\lambda\) auf den sieben Normalenrichtungen sieben verschiedene Werte an: Die Quotientenbildung ist eine Projektion des dualen projektiven Raums aus einem generischen Punkt, der auf keiner Verbindungsgeraden zweier binärer Normalen liegt. Ein festes \(N_i/c_\lambda\) ist auf einer Klasse konstant.

**Hergeleitet:** Das Label \(b_0\) unterscheidet dagegen generisch die **42 geordneten binären Rang-zwei-Matrizen selbst**. Vor dem gemeinsamen inneren Basiswechsel ist es der Quotient der linearen Formen \(\ell(\beta)/\ell(\alpha)\) für die beiden unabhängigen binären Spalten \(\alpha,\beta\). Gleichheit zweier solcher rationaler Funktionen erzwingt wegen der Teilerfremdheit von Zähler und Nenner Proportionalität der geordneten Paare; binär heißt das Gleichheit. Ein gemeinsamer invertierbarer innerer Basiswechsel wirkt auf diese Quotienten nur durch eine Möbius-Transformation. Auf einem Block mit festem \(b_0\) sind damit \(a_\lambda\) und \(c_\lambda\) konstant (normalisierte Daten). Beide Unterscheidungen wurden in einem konkreten generischen Ein-Parameter-Rahmen exakt über \(\mathbb F_2[t]\) kontrolliert; die allgemeine Herleitung ist unabhängig von der Wahl dieses Beispiels.

## 3. Sechs unabhängige Normalen auf W

**Hergeleitet:** Die Abbildung \(\Theta\circ\Delta\colon W^3\to F^\Omega\) hat Rang **6**. Denn \(\Theta\) ist auf den linearen Syzygien injektiv, und \(\ker(\Delta|_{W^3})\) ist genau der durch \(I\) parametrisierte Raum. Da \(I=0\), ist auch dieser Kern null. Bis auf feste Vorzeichen und eine Permutation der drei Eingaben ist das Bild der Spann der \(N_iW\).

**Hergeleitet:** Für jede Normalenklasse \(P\) sei \(D_P\) das *Bild* von \(D\) nach Einschränkung auf \(P\), nicht sein Schnitt mit den auf \(P\) getragenen Vektoren. Wegen \(c_\lambda\mathcal B\subset D\) und der zweiten Liftidentität gilt: Wo \(D_P=0\) ist, verschwindet auch \(W|_P\). Falls \(\dim D_P=1\), hat \(U|_P\) dasselbe eindimensionale Bild; andernfalls wäre auch \((b_0U)|_P=0\). Für einen Erzeuger \(y\) von \(D_P\) liegt \(b_0y\) wieder in \(D_P\), weshalb \(b_0\) auf dem Träger von \(y\) konstant ist. Dort liegt also **ein einziger linker Rang-zwei-Faktor**. Sowohl \(\psi(W)|_P\) als auch \(\psi(a_\lambda W)|_P\) liegen in \(c_\lambda^{-1}D_P\), und \(a_\lambda,c_\lambda\) sind auf diesem Träger konstant. Die zweite Liftidentität zeigt deshalb \((c_\lambda W)|_P\subset D_P\). Wegen der konstanten Quotienten \(N_i/c_\lambda\) trägt jede solche dünne Klasse höchstens eine Dimension zum Bild der Normalen bei.

Für \(\dim D_P\ge2\) liefert der konstante Quotient \(N_i/c_\lambda\) die einfache Obergrenze zwei: Der gesamte lokale Bildraum steckt im zweidimensionalen Bild von \(c_\lambda W\). Zusammen folgt
\[
6=\dim\Theta\Delta(W^3)\ \le\ \sum_P\min(2,\dim D_P).
\]
Insbesondere kann \(D\) unter der Multiplikation mit \(r\) **nicht invariant** sein. Denn in diesem Fall zerlegt Interpolation in den verschiedenen Eigenwerten \(D\) in die direkten Normalenklassen, und die rechte Seite ist höchstens \(\sum_P\dim D_P=\dim D\le4\).

**Hergeleitet:** Bei \(B=3,\ a_b=1\) haben \(c_\lambda\mathcal B\) und \(D\) beide Dimension drei. Also \(c_\lambda\mathcal B=D=c_\mu\mathcal B\), und daraus \(rD=D\). Widerspruch. Das bisherige Paar-Sättigungslemma benötigte \(B+R=2u=4\), hier gilt hingegen \(B+R=3\). Der Ausschluss benutzt also nicht das alte Sättigungslemma; entscheidend sind die binären linken Faktoren in den dünnen Normalenklassen und \(I=0\).

## 4. Rest und nächster enger Test

**Nachgerechnet:** Von den 26 Hilfstupeln mit \(u=2\) fallen sechs, alle mit \((B,R,a_b)=(3,0,1)\). Übrig sind:

| \(B\) | \(R\) | \(a_b\) | Anzahl |
|---:|---:|---:|---:|
| 2 | 0 | 0 | 4 |
| 2 | 0 | 1 | 4 |
| 2 | 1 | 1 | 6 |
| 3 | 0 | 0 | 6 |

Die übrigen 30 Tupel mit \(u<2\) wurden nicht neu geprüft. Das Programm \`normalen.py\` reproduziert die 861 Vergleiche der linken Rahmen, die 21 Vergleiche der Normalenquotienten und den Filter der Opus-Tupel. Aufruf: \`python3 normalen.py\`. Keine Faktorrealisierung.

**Nächster konkreter Rest:** \(u=2,B=3,R=0,a_b=0\). Hier liegt \(c_\lambda\mathcal B\) mit Dimension drei in \(D\) der Dimension vier und dasselbe gilt für \(c_\mu\mathcal B\). Der Gleichheitsschluss zur Invarianz greift nicht mehr. Gesucht ist ein Nachweis, dass diese nur um eine Dimension vergrößerte Summe mit dem Sechs-Dimensionen-Budget auf den sieben Normalenklassen und der tatsächlichen Kopplung \(D=U+b_0U\) unvereinbar ist. Eine reine Dimensionsrechnung in \(D\) reicht nicht.
