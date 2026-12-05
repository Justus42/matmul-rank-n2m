Außerhalb der Stufen, ungeprüft, kein Status.

Das ist tatsächlich der gesuchte vollständige Artikel. Ich habe ihn gelesen. **Für n2m ist die Beweismethode interessanter als die eigentliche Rangschranke.** Sie liefert einen zusätzlichen kombinatorischen Ansatz speziell über endlichen Körpern.

## **1. Was Nazarov erreicht**

Unter Ausnutzung der Symmetrie des Matrixmultiplikationstensors lässt sich sein Hauptsatz auf unser Format \\(\langle 3,2,m\rangle\\) anwenden.

Für einen endlichen Körper \\(\mathbb F_q\\) erhält man unmittelbar:

\\[ \boxed{R\_{\mathbb F_q}(\langle3,2,m\rangle) \geq \left\lceil4m(1+q^{-3})\right\rceil} \\]

Das folgt aus dem Hauptsatz auf Seite 42 mit Nazarovs Parametern \\(n=2,\ s=3,\ K=q\\).&#x20;

41_53.pdf



Über \\(\mathbb F_2\\) ergibt sich also die Untergrenze \\(4{,}5m\\).

| \\(m\\) | Nazarov über \\(\mathbb F_2\\) | HK-Ziel |
| ------- | ------------------------------ | ------- |
| 9       | 41                             | 45      |
| 10      | 45                             | 50      |
| 11      | 50                             | 55      |
| 15      | 68                             | 75      |
| 16      | 72                             | 80      |
| 20      | 90                             | 100     |

Nazarov über F₂Hopcroft–Kerr-Ziel

25507510012591011151620

Numerisch bringt uns der Hauptsatz somit nicht entscheidend weiter. Über größeren Körpern wird die Schranke sogar schwächer.

## **2. Der interessante Beweishebel**

Nazarov betrachtet die Koeffizientenmatrizen \\(A_t\\) einer hypothetischen Rangzerlegung und sucht gezielt nach Unterräumen, die möglichst viele dieser Matrizen enthalten.

Seine Methode verbindet drei Werkzeuge:

- **Substitution:** Durch Einschränkung eines Tensorfaktors verschwinden gezielt Summanden der Rangzerlegung.
- **Ranguntergrenzen für den verbleibenden Tensor:** Trotz der Einschränkung muss eine gewisse Mindestanzahl an Summanden erhalten bleiben.
- **Endliche Geometrie:** Durch Mittelung über die Wirkung der allgemeinen linearen Gruppen findet man Unterräume mit vielen verschwindenden Summanden.

Das entscheidende Lemma 4 lautet, spezialisiert auf unser Format:

Enthält ein Unterraum eines der beiden von Nazarov konstruierten Typen genau \\(k\\) Koeffizientenmatrizen einer Zerlegung der Länge \\(r\\), so gilt

\\[ \boxed{r\geq 4m+k.} \\]

Das ist eine lokale notwendige Bedingung für jede hypothetische Rangzerlegung, nicht bloß eine asymptotische Schranke.&#x20;

41_53.pdf



## **3. Anwendung auf unseren offenen Fall&#x20;**\\(m=9\\)

**Hergeleitet (Prosa):** Für eine hypothetische Zerlegung der Länge \\(44\\) über \\(\mathbb F_2\\) ergibt sich aus Nazarovs Lemma:

\\[ k\leq44-4\cdot9=8. \\]

Die beiden Unterraumtypen haben, in seiner \\(2\times3\\)-Darstellung, folgende Gestalt:

\\[ L^\*=\left\\{ \begin{pmatrix} a&b&c\\\ -c&0&0 \end{pmatrix} \right\\}, \\]

\\[ L^@=\left\\{ \begin{pmatrix} b&c&0\\\ a&-b&-c \end{pmatrix} \right\\}. \\]

Einschließlich sämtlicher Links- und Rechtstransformationen durch invertierbare Matrizen.

Die Rangverteilung dieser Unterräume über \\(\mathbb F_2\\) ist:

| Raum       | Rang 1 | Rang 2 |
| ---------- | ------ | ------ |
| Gesamtraum | 21     | 42     |
| \\(L^\*\\) | 3      | 4      |
| \\(L^@\\)  | 1      | 6      |

Hier zeigt sich allerdings auch die Grenze des Ansatzes: Jeder dieser Unterräume besitzt nur sieben von null verschiedene Elemente. Sind die 44 Koeffizientenmatrizen paarweise verschieden, ist die Bedingung \\(k\leq8\\) automatisch erfüllt.

**Nazarovs Bedingungen allein können also unseren Fall nicht ausschließen.** Sie könnten aber zusätzliche Einschränkungen liefern, wenn unsere bisherige Strukturtheorie Häufungen oder Wiederholungen von Koeffizientenmatrizen erzwingt.

## **4. Mögliche Weiterentwicklung**

**Skizze:** Statt nur Nazarovs zwei ausgewählte Unterraumtypen zu betrachten, könnte man sämtliche Unterräume des sechsdimensionalen Koeffizientenraumes über \\(\mathbb F_2\\) untersuchen.

Das ist eine überschaubare endliche Geometrie:

Nichtnullvektoren

# **63**

Zweidimensionale Unterräume

# **651**

Dreidimensionale Unterräume

# **1.395**

Unterräume insgesamt

# **2.825**

Man könnte für jeden Unterraum \\(L\\) eine möglichst scharfe Ranguntergrenze \\(\rho_m(L)\\) für den eingeschränkten Tensor ermitteln und daraus ganzzahlige Bedingungen der Form

\\[ \sum\_{A\in L\setminus\\{0\\}}w_A \leq r-\rho_m(L) \\]

ableiten. Dabei bezeichnet \\(w_A\\) die Häufigkeit der jeweiligen Koeffizientenmatrix.

Diese Bedingungen ließen sich anschließend mit unseren bestehenden Strukturbedingungen kombinieren.

**Offen:** Ob diese Erweiterung tatsächlich neue Ausschlüsse liefert. Außerdem wäre das zunächst nur ein Ansatz über \\(\mathbb F_2\\), nicht über sämtlichen Körpern der Charakteristik 2.

## **5. Meine Bewertung für n2m**

| Aspekt                                  | Relevanz         |
| --------------------------------------- | ---------------- |
| Veröffentlichte Rangschranke            | Gering           |
| Substitutionsmethode, Lemmata 7 und 8   | Mittel           |
| Endlich-geometrische Mittelung          | Interessant      |
| Kombination mit unserer Strukturtheorie | Erkundungswürdig |
| Unmittelbarer Durchbruch                | Nein             |

Ich würde die Arbeit unbedingt in unsere Literaturbasis aufnehmen, dafür aber noch keinen laufenden Beweisstrang unterbrechen. Besonders die Lemmata 4, 7 und 8 verdienen Beachtung.

Die vorliegende Auswertung ist eine mathematische Erstlesung, keine vollständige unabhängige Beweisprüfung. Einen Abgleich mit dem aktuellen Repository habe ich noch nicht vorgenommen.