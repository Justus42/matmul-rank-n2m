Außerhalb der Stufen, ungeprüft, kein Status.

# Rangabschälung aus Anthropic 211: E₁₁ als Kontrollfall (F₂)

OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Nur lesender Abgleich; keine Repo-Änderung, kein Lean-Lauf. 22.12.2026.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Über F₂ hat die gemeinsame Restecke einer linearen Matrixfamilie vom Maximalrang r nach einer Maximalrang-Pivotierung Rang ≤ ⌊r/2⌋. | hergeleitet; Abgleich mit 211 | Alle Matrixgrößen |
| Bei r=2 oder 3 lässt sich der verbleibende Rang-eins-Raum durch **eine** weitere Zeile oder **eine** weitere Spalte entfernen. | hergeleitet | Lineare Matrixfamilien, nicht nur einzelne Matrizen |
| Im E₁₁-Kontrollfall dim D=5 (u=2) haben mindestens 24 der 31 nichtnulligen binären Elemente von D Rang 3. | hergeleitet aus übernommenen Eingängen | Hypothetischer Datensatz aus Astra §4; keine konkrete Faktorliste |
| Die Rang-≤2-Lage von D ist eine Vereinigung von höchstens sieben Geraden. Höchstens eine ist eine Rang-eins-Gerade. | hergeleitet | Derselbe Datensatz; verallgemeinerbar auf fest definierte Y-Punkträume |
| Auf den ersten Fehlerkanal des letzten E₁₁-Datensatzes (u=1) liefert 211 keine neue Restriktion. | hergeleitet | Der Komponentenrang 2 schöpft die verfügbare Breite 2 bereits aus. |
| Bei 4×4-Matrizen: 1576 zulässige B zu festem Rang-zwei-A; Eckenrang 0 in 712, Eckenrang 1 in 864 Fällen. | nachgerechnet | Vollständiger exakter Kleinraumtest; kein Algorithmusdatensatz |

**Kurzfazit.** Die externe Aussage trägt als lineares Hilfslemma. Der erste konkrete Ansatz am ganzen D greift nicht, und zwar aus einem strukturellen Grund: D besteht überwiegend aus Matrizen vollen Zeilenrangs. Das ist ein nützlicher negativer Kontrollbefund. Die eigentliche Chance liegt bei einem echten Restkanal mit mindestens vier Zeilen und Spalten sowie einem **unabhängig bekannten** kleinen Maximalrang. Das Abschällemma ist weder eine Tensorrang-Untergrenze noch ein allgemeiner Satz über die Dimension von D.

## 1. Was Notiz 211 tatsächlich sagt

**Übernommen (Quelle).** Anthropic, [000211-partition-rank-vs-analytic-rank](https://github.com/anthropics/crypto-notes/tree/a9d52cd52f439085d5bcb306a8c318cd258878e9/notes/000211-partition-rank-vs-analytic-rank), §2.1 der Notiz; formale Datei [Examples/Peeling.lean](https://github.com/anthropics/crypto-notes/blob/a9d52cd52f439085d5bcb306a8c318cd258878e9/notes/000211-partition-rank-vs-analytic-rank/lean/PartitionRank/Examples/Peeling.lean), insbesondere card_mul_rank_corner_le und exists_cover. Den Lean-Quelltext habe ich gelesen, aber nicht gebaut. Die folgende elementare Herleitung ist unabhängig vom allgemeinen Hauptsatz über Partitionsrang.

**Hergeleitet.** Sei V eine lineare Untermenge des Raums a×b-Matrizen über F₂, und r der größte Rang in V. Wähle A∈V vom Rang r; Links- und Rechtsbasiswechsel bringen A auf diag(I_r,0). Schreibe jedes B∈V blockweise, mit der unteren rechten Ecke C. Sei s=rank C. Man kann innerhalb der unteren Zeilen und rechten Spalten einen s×s-Einheitsblock isolieren (bei s=0 ist der Schluss unmittelbar).

Betrachte die in B und B+A jeweils von den ersten r und diesen s Zeilen/Spalten gebildeten Untermatrizen. Nach dem Schurkomplement am I_s-Block haben sie Ränge s+rank T und s+rank(T+I_r) für dieselbe r×r-Matrix T. Beide Ränge sind ≤r. Deshalb

    rank T + rank(T+I_r) ≥ rank I_r = r,
    2(r−s) ≥ r,
    2s ≤ r.

Dies ist genau die benötigte Abschälung. Wiederholung am Resteckenraum ist erlaubt, denn die Projektion in die Ecke ist linear. Insgesamt genügen je Seite r+⌊r/2⌋+⌊r/4⌋+… ≤ 2r Zeilen bzw. Spalten. Wichtig: Die so erhaltene Null-Ecke ist **gemeinsam für alle Matrizen**. Die beiden gewöhnlichen Matrixränge sind keine Produktanzahlen in einer Brent-Zerlegung.

**Kleine Präzisierung für unsere Fälle.** Ist r=1, dann hat ein linearer Raum vom Maximalrang eins entweder eine gemeinsame eindimensionale Bildrichtung oder eine gemeinsame eindimensionale Zeilenrichtung. Denn bei zwei Rang-eins-Matrizen uvᵀ und xyᵀ würde Unabhängigkeit von u,x und von v,y gleichzeitig die Summe auf Rang zwei bringen. Wähle eine nichtnullige Matrix; gäbe es sowohl einen Partner mit nur gemeinsamem Bild als auch einen Partner mit nur gemeinsamer Zeilenrichtung, hätten gerade diese Partner eine Summe vom Rang zwei. Folglich gilt eine der beiden Alternativen im ganzen Raum.

Insbesondere bei r=2 oder 3: nach r Zeilen und r Spalten hat die Ecke Maximalrang ≤1. Sie lässt sich durch höchstens **eine zusätzliche Zeile ODER eine zusätzliche Spalte** beseitigen. Über zugehörige gemeinsame Links-/Rechtsannullatoren gesprochen: Kodimensionen höchstens (r+1,r) oder (r,r+1). Diese Fassung ist für unsere Defektkanäle besser als die grobe gemeinsame Schranke (2r,2r).

Eine Voraussetzung bleibt unverhandelbar: Der Rang muss für alle B des linearen Raums einschließlich aller Summen beschränkt sein. Rang-eins-Erzeuger, Rangschranken nur auf einzelnen Stellen oder nur auf Projektivpunkten eines nichtlinearen Trägers reichen nicht.

## 2. Der von Claude vorgeschlagene E₁₁-Prüfstein: D mit dim D=5

**Übernommen:** [Astra E₁₁/C₁₂, §4](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/a10-a12/codex-astra-e11-c12-f2.md), und dort §2 (Injektivität von J→J_Y), sowie K35a, wie in §4 und [Dots letztem E₁₁-Datensatz, §1](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/a10-a12/chatgpt-e11-f2-letzter-datensatz.md) verwendet.

Eine wichtige Zuordnung: D mit Dimension fünf gehört in Astra §4 zur Lage (k_H,L,u)=(11,21,2). Der letzte von Dot entschiedene Datensatz hat dagegen u=1. Das ist dieselbe Profilfamilie E₁₁ bei m=11, nicht der eigentliche Dreizehner.

In der u=2-Lage sind W_P feste binäre rechte Punkträume über den sieben Fano-Punkten P. Sie spannen W. Der Raum

    D = { T: W → F³ linear : T(W_P) ⊆ FP für alle P }

ist binär definiert und hat Dimension 5, weil seine Bedingungen lineare Gleichungen mit binären Koeffizienten sind. F ist der bewegte Erweiterungskörper; D₂ bezeichnet die binären Matrizen, deren Skalarerweiterung D ist. Der Raum H⊆D hat Dimension 4; seine Abbildungen T_h wirken auf Y mit den Werten a h.

Astra verwendet diese Lage zur Analyse eines symmetrischen Matrixtensors M mit Spalten in D. **D selbst ist aber nicht vom Maximalrang zwei.**

### 2.1. Rangdefizit-Linien in D

**Hergeleitet.** Sei G eine der sieben binären Fano-Geraden, als zweidimensionaler Vektorraum im dreidimensionalen Ziel. Setze

    D_G = { T∈D : im T ⊆ F G }.

Dieser Raum ist binär definiert. Ist T_h∈H∩D_G, so annulliert ein von null verschiedenes lineares Funktional ℓ auf dem Ziel die Abbildung. Auf Y gilt somit ℓ(a)h=0. Da ℓ(a)h∈J und J→J_Y injektiv ist, verschwindet ℓ(a)h überall. K35a erzwingt h=0. Also H∩D_G=0 und

    dim D_G ≤ dim D − dim H = 1.

Jede Abbildung aus D hat ein Bild, das durch diejenigen Fano-Punkte P erzeugt wird, für die T(W_P)≠0 ist. Das folgt aus Σ_P W_P=W und der Definition von D. Hat die Abbildung Rang kleiner als drei, liegt ihr Bild daher in einer Fano-Geraden (über F aufgespannt). Also

    {T∈D : rank T≤2} = ⋃_{G Fano-Gerade} D_G.

Umgekehrt hat jedes Element eines D_G Rang höchstens zwei. Über F₂ gibt es pro D_G höchstens eine nichtnullige Matrix, insgesamt also höchstens sieben. D₂ hat 2⁵−1=31 nichtnullige Matrizen; mindestens 24 haben Rang drei. Die Abschälung an einem Maximalrang-Pivot in D₂ entfernt schon sämtliche drei Zielzeilen. Es bleibt kein echter Restblock. Das ist keine Rechenlücke, sondern der falsche Ansatzraum.

**Weitere Folgerung.** Zwei verschiedene nichtnullige binäre Rang-eins-Abbildungen wären in einem gemeinsamen D_G, denn die beiden Bildpunkte liegen gemeinsam auf einer Fano-Geraden (auch wenn sie gleich sind). Da dim D_G≤1, ist das unmöglich. Es gibt also höchstens eine solche Matrix. Falls sie existiert, gehört sie zu drei der sieben D_G. Damit gibt es in diesem Fall höchstens fünf statt sieben verschiedene nichtnullige Matrizen vom Rang≤2.

Der Sonderfall eines punktgetragenen j ist somit tatsächlich ein isolierter Rang-eins-Fall. Das ist mit Astras §5.1 kompatibel; es ersetzt dort nicht den Projektionswiderspruch.

### 2.2. Allgemeine Variante für zukünftige Profile

**Hergeleitet.** Derselbe Schluss funktioniert mit dim D−dim H=e, vorausgesetzt:

- die W_P sind fest, über F₂ definiert und spannen W;
- T(W_P) liegt in der jeweiligen Fano-Richtung für jedes T∈D;
- für H gilt derselbe Annullator-Ausschluss.

Dann hat jedes D_G Dimension ≤e. Höchstens 7(2ᵉ−1) nichtnullige binäre Abbildungen haben Rang≤2, und die niedrig-rangigen Kandidaten liegen in sieben explizit berechenbaren kleinen linearen Teilräumen. Im Erweiterungskörper hat jede einzelne affine H-Nebenklasse höchstens einen Punkt in jedem D_G (aus H∩D_G=0), also höchstens sieben Rang-≤2-Vertreter.

Dieser Fano-Schluss ist keine Folge von 211. Er ist der für D passende Ersatz und könnte bei einem künftigen Profil mit kleiner Differenz e direkte Suche einsparen. Er gilt **nicht** automatisch bei wandernden oder nichtbinären Punkträumen.

## 3. Gegenprobe an den ersten Fehlern des letzten E₁₁-Datensatzes u=1

**Übernommen:** [Dot, E₁₁ letzter Datensatz, §§1–3](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/a10-a12/chatgpt-e11-f2-letzter-datensatz.md) und Astra §6.

Die Komponenten der ersten Fehlertripel u(h) liegen im gemeinsamen Raum ℒ der Dimension 2. In einer Basis von ℒ sind u(h) daher 3×2-Matrizen, linear in h über F. Ein nichtnulliges Tripel hat Rang 2 (Annullatorverbot). Die spätere Syzygie zeigt sogar, dass alle Tripel proportional sind. Das Lemma aus §1 kann den Rang des Komponentenraums zwar halbieren, doch nach Entfernen der zwei Pivot-Spalten gibt es gar keine verbleibende Spalte mehr. Es liefert die Proportionalität also nicht. Der zweite Fehler kanal ist an den ersten über die Gleichheiten auf Y und die Annullatorargumente gekoppelt; diese Kopplung übernimmt 211 ebenfalls nicht. Kein Ersatz der bestehenden E₁₁-Kette.

Ebenso sind punktweise Ränge von M(w) im Astra-Abschnitt §4 kein Maximalrang des globalen Matrixraums M(W). Bei zwei verschiedenen Punkten mit nichtverschwindendem M(w_i)=c_i P_i P_iᵀ besitzt die Summe bereits Rang 2. Bei drei unabhängigen Punkten Rang 3. Eine lokale Rang-eins-Schranke kann daher nicht in 211 eingesetzt werden.

## 4. Was danach zu testen ist (vermutet)

Kein neuer Profilangriff im Kontrollauftrag. Nach Opus' m=14-Bestandsaufnahme lohnt die Prüfung **einer** wirklich geeigneten Matrixfamilie:

1. Formuliere den gleichzeitigen rohen Fehlerkanal als lineare Abbildung in einen Matrixraum nach einem gemeinsamen Quotienten.
2. Zeige den Maximalrang des ganzen Bildraumes (nicht seiner Erzeuger) aus den bereits gesicherten Profilbedingungen. Ziel: r=2 oder r=3, beide Matrixmaße >r. Das kann bei kleinen binären Parameterdimensionen exakt über alle 2^k Auswertungen geschehen.
3. Pivotieren und den gemeinsamen Restblock berechnen. Ist er Rang eins, muss eine gemeinsame Zeilen- **oder** Spaltenrichtung vorliegen; diese beiden Alternativen getrennt mit den Normalen- und Relationsbudgets koppeln. Die Abschälung muss nach Rücknahme des Basiswechsels ein benutzbares Annullator-/Bildbudget ergeben.

Abbruch, wenn nur voller Rang oder nur ein bereits trivialer Eckblock herauskommt. Kein blindes Durchprobieren von D oder aller Profile. Für das aktuelle E₁₁ ist kein neuer Ausschluss nötig.

## Anhang: unabhängige exakte Rechnung

Der folgende Python-Prüfer testet alle B∈Mat_n(F₂) für n=3 und n=4 bei A=diag(1,1,0,…). Der Ansatz ist bis auf gemeinsame Links-/Rechtsbasiswechsel vollständig für einen Rang-zwei-Pivot. Die Rechnungen prüfen den kleinen Rangabschälsatz und zeigen, dass die Restecke wirklich Rang eins annehmen kann. Sie stellen keine E₁₁-Faktorliste dar; der D-Befund oben ist hergeleitet.

~~~python
def rank(rows, width):
    a = list(rows)
    r = 0
    for j in range(width):
        i = next((i for i in range(r, len(a)) if (a[i] >> j) & 1), None)
        if i is None:
            continue
        a[r], a[i] = a[i], a[r]
        for k in range(r+1, len(a)):
            if (a[k] >> j) & 1:
                a[k] ^= a[r]
        r += 1
    return r

for n, expected in [(3,[136,96]), (4,[712,864])]:
    def rows(x):
        return [(x >> (i*n)) & ((1<<n)-1) for i in range(n)]
    A = 1 | (1 << (n+1))
    counts = [0,0]
    for b in range(1 << (n*n)):
        B = rows(b)
        if rank(B,n)>2 or rank(rows(b^A),n)>2:
            continue
        s = rank([x>>2 for x in B[2:]],n-2)
        assert s <= 1
        counts[s] += 1
    assert counts == expected
    print(n, sum(counts), counts)

# Sieben Fano-Geraden als die Kerne der sieben binären Linearformen.
points = list(range(1,8))
lines = [{p for p in points if (p & ell).bit_count()%2 == 0}
         for ell in points]
assert len(lines)==7 and all(len(L)==3 for L in lines)
assert all(sum(p in L for L in lines)==3 for p in points)
assert all(sum(p in L and q in L for L in lines)==1
           for p in points for q in points if p!=q)
print("Fano: 7 Geraden; pro Punkt 3; pro Punktpaar 1.")
~~~

Ausgabe:
~~~text
3 232 [136, 96]
4 1576 [712, 864]
Fano: 7 Geraden; pro Punkt 3; pro Punktpaar 1.
~~~

Die bekannte scharfe Zweierfamilie diag(a,b,a+b) zeigt außerdem direkt, dass die Restecke über F₂ im Allgemeinen nicht null sein muss. Sie hat maximalen Rang zwei, aber bezüglich A=diag(1,1,0) besitzt B=diag(1,0,1) die Ecke 1.


