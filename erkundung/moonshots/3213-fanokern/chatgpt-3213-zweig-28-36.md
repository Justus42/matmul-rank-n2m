Außerhalb der Stufen, ungeprüft, kein Status.

# Binärer Dreizehner: der feste Zweig 28/36

OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Nur lesend, keine Repo-Änderung. Lesestand: [bc9d616](https://github.com/Justus42/matmul-rank-n2m/tree/bc9d616411e29495660b4cb7f931e707118784bc/erkundung/moonshots/3213-fanokern).

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Die gekoppelten Normalteilwerte bilden einen affinen Raum mit genau 52(10−K) freien Bits. | hergeleitet, Ränge für alle 48 Profile nachgerechnet | Je festem G_i und festem erlaubten Normalgraphen; K=Σk_i |
| Alle drei Gruppen lassen sich aus einem Normaldatensatz exakt über ihre Rang-eins-Scheiben testen und im Trefferfall anheben. | hergeleitet; verwendet den Gruppentest aus dem Vorbericht | Einschließlich überlappender Normalzeilen |
| Kein Außenmodell mit einem unabhängigen Dreispaltenbaustein je K-Basisvektor und Helfern ausschließlich außerhalb der U-Projektionen. | nachgerechnet, vollständig in dieser Familie | Alle 24 Profile mit K=5; insgesamt 1.203 Helferbelegungen |
| Kein vollständiges Breiten-/Kernprofil ausgeschieden; kein 64er gefunden. | Geltungsbereich | 48 Profile insgesamt; genaue Protokollierung in `profile.csv` |

## 1. Raum der Normalteilwerte (hergeleitet)

**Übernommen:** Exakte Außenspaltung, Y=R₁⊕R₂⊕R₃, Y_j=⊕_{i≠j}R_i, G=H⊗U. U hat Dimension 5, K_j=ker(p_j|_U), und die K_j summieren direkt. Die Zahl der Außenterme in Gruppe j ist d_j+g_j mit d_j=dim Y_j und g_j=dim G_j. Die Produkte auf (B_0=\mathbb F_2^2\otimes U) kommen vollständig aus den Außengruppen. Quelle: Rand-25-Reparatur und Ausgabequotient im Lesestand.

Weil β in den drei direkten Gruppen liegt, zerfällt der rechte Raum in die drei Eingaberäume ξ_j⊗Y_j. Schreibe q_j:B₀→Y_j für die Projektion in dieser Zerlegung. Für (i≠j) gilt (q_j(ξ_i\otimes u)=p_i(u)); die dritte Richtung ergibt sich durch Addition. Damit ist der sichtbare Eingaberaum in Gruppe j

`E_j=p_i(U)⊕p_k(U),  dim E_j=10−K+k_j`.

Für eine Normal-Ausgabekoordinate in R_h sind nur die beiden Gruppen j,k≠h frei veränderlich: ihre reinen Normalräume enthalten R_h, der reine Normalraum von Gruppe h nicht. Nach Fixierung eines Normalgraphen über jedem G_i lautet die Gleichung für diese Koordinate und eine linke H-Basisform

`f_j ∘ q_j + f_k ∘ q_k = vorgegebene lineare Form auf B₀`.

Die gemeinsame Projektion (q_j,q_k) hat Kern ξ_h⊗K_h und deshalb Rang 10−k_h. Die rechte Seite verschwindet auf diesem Kern: dort ist nur Gruppe h aktiv und der innere Wert liegt in H⊗K_h. Der Normalgraph von Gruppe h darf dort keinen Anteil außerhalb von Y_h haben, weil die reinen inneren Ausgaben H⊗K_h bereits im Gruppenraum liegen. Somit ist **jede dieser linearen Gleichungen lösbar**. Die Differenz zweier Lösungen hat Dimension

`dim E_j + dim E_k − (10−k_h) = 10−K`.

Die 13 Normal-Ausgabekoordinaten und vier linken H-Koordinaten können in diesem linearen Schritt getrennt gewählt werden. Das gibt 52(10−K) freie Bits. Anschließend kommen die nichtlinearen Rang-eins-Bedingungen. Man kann den 28/36-Zweig also nicht dadurch leeren, dass man nur die Lösbarkeit der Normalgleichungen prüft.

**Nachgerechnet:** Die Ränge der Projektionen und ihrer paarweisen Stapel stimmen in sämtlichen kanonischen Profilen. Für K=2,3,4,5 gibt es 2,6,16,24 Profile und 416,364,312,260 freie Normalbits. Bei K=2 ist jedes E_j bereits gleich Y_j; für K>2 sind insgesamt 2K−4 rechte Dimensionen in den drei Gruppen noch nicht durch den Schnitt erfasst. Auch bei K=2 bleiben allerdings die Wahl von G_i und die Rang-eins-Bedingungen bestehen.

## 2. Erzeugung und Prüfung (hergeleitet)

Für K=5 ist G_j=H⊗K_j zwingend: die drei enthaltenen Räume füllen G schon aus. Der Gruppenausgaberaum ist hier genau der direkte Summenraum aus reiner Normalebene Y_j und H⊗K_j; es bleibt kein Normalgraph modulo Y_j.

`normal.py` erzeugt die Normalteilwerte, indem es je R_h-Koordinate die binären Kerne der gemeinsamen Projektionen auf den beiden beteiligten Gruppen benutzt. Der Prüfer testet die gekoppelte Gleichung erneut. Zur Faktorisierung bildet er den dualen Scheibenraum der partiellen Gruppe und schneidet ihn mit den 16 Räumen fester binärer Linksform mit Normalanteil 1. Deren Rang-eins-Scheiben müssen den ganzen partiellen Scheibenraum aufspannen. `lift.py` hebt im Trefferfall eine Basis dieser Scheiben an: Der Rechtsfaktor der Anhebung ist die Einschränkung des dualen Vektors auf die reine Normalebene. Auf E_j stimmt er bereits mit der Normalzeile der Scheibe überein. Kernvektoren können durch Addition eines zulässigen Nichtnull-Lifts zu einer Basis ergänzt werden, ohne ihre Spannwirkung zu verlieren.

Danach löst `check.py` die partielle Brent-Gleichung erneut allein aus den 36 Links-rechts-Produkten. D=0 bedeutet Eindeutigkeit. Der Code beginnt anschließend den inneren Test: Bei Ausgabescheibenrang 28 entscheidet der Rang-eins-Spann; bei Rang 27 gibt es zusätzlich einen exakten Nebenklassen-Ausschluss. Eine aus internen Rang-eins-Produkten gewonnene Ergänzung würde der Code auf alle Brent-Koeffizienten testen. Dieser Codepfad wurde im 28/36-Lauf **nicht** erreicht, weil kein Außenmodell die Gruppentests für alle drei Farben zugleich bestand. Es gibt keinen negativen inneren Test zu einem angeblichen neuen Außenmodell.

## 3. Abbruch und Reichweite (nachgerechnet)

Die Dreispaltenfamilie verwendet je Basisrichtung aus K_i einen bekannten lokalen Außenbaustein. Seine beiden aktiven Koordinaten liegen in R_j,R_k; die dritte ist eine Helferkoordinate in einer dieser beiden Farben. Die Beiträge jedes Bausteins werden nur auf seinen partiellen Eingaben übernommen, dann werden die drei Gruppen **gemeinsam** aus ihren Scheiben neu faktorisiert. Damit ist der Test nicht auf direktes Ankleben der ursprünglichen Produkte beschränkt.

- **Vollständig:** Für alle 24 K=5-Profile beide Orientierungen und sämtliche Helferkoordinaten außerhalb der aktiven Projektionen ausprobiert (1.203 Datensätze, einschließlich leerer Kandidatenfamilien pro Profil). Kein gemeinsamer Rang-eins-Spann. Es wurde kein ganzes Breiten-/Kernprofil ausgeschlossen.
- **Vollständig für fünf Profile:** Für die IDs 0–4 auch alle 77.442 Motivdatensätze mit Helfern auf beliebigen anderen Koordinaten der vorgesehenen Farbe geprüft. Keiner trägt alle Gruppen. In den übrigen Profilen Helfer auch in anderen aktiven Plätzen eingesetzt; die vollständig geprüften Motivlisten und die begrenzten Stichproben sind je Profil getrennt in `profile.csv` und den Ausgaben erfasst. Zusätzlich wurden für K=5 Normaldatensätze direkt variiert und Boolesche Suchläufe mit Zeitlimit gestartet. Ein `unknown` ist **kein** Negativbefund.
- **Offen:** alle 48 Breiten-/Kernprofile. Bei den 24 Profilen K≤4 wurde kein vollständiger Gruppenlauf über die möglichen G_i und Normalgraphen gemacht. Bei K=5 ist die Bausteinfamilie mit inaktiven Helfern leer, nicht die Gesamtheit der 260 Normalbits und der Hebungen.

Damit endet der Versuch in δ=10. Programme, Rohprotokolle, Profil-CSV und Reproduktionsbefehle liegen im ZIP.
