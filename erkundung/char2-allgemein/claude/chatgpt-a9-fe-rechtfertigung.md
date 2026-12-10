Außerhalb der Stufen, ungeprüft, kein Status.

# A₉ — Rechtfertigung von SC und FE im bewegten Rahmen

**Charakteristik 2**; die geometrische Rahmenrechnung ist charakteristikfrei.

| Gegenstand | Einordnung | Ergebnis |
|---|---|---|
| SC: gemeinsame affine Karte, Rangträger | **hergeleitet (Prosa)** | Einheitlich durch gemeinsame Koordinatenwahl und Normierung erreichbar. |
| FE: Trennung von Ω und Y | **hergeleitet (Prosa)** | Eine gemeinsame transzendente Scherung genügt. |
| FE: Gleichheit normierter erster Eingabematrizen in Ω-Fasern | **hergeleitet (Prosa)** | Ebenfalls durch dieselbe Scherung erreichbar; keine unabhängigen Stellenscherungen. |
| Übertragung von Rahmendimensionen | **hergeleitet (Prosa)** | Skalare Erweiterung und generische Umparametrisierung sind zulässig; eine beliebige Scherung eines fest spezialisierten Profils ist etwas anderes. |
| Blockzerlegung und kubische Unisolvenz | **hergeleitet (Prosa)** | Die einschlägigen bereits bestehenden Eigenschaften sind erweiterungsinvariant; im generischen Rahmen auch unter Umparametrisierung. |
| Anschluss an P11 | **offen** | P11 wird in der Lesebasis nur als Folgerung aus einer nicht definierten FE-Annahme übernommen. Die Identität dieser Annahme mit dem hier präzisierten geometrischen FE ist nicht unabhängig belegt. |
| Teilfrage 2 | **offen** | Abbruch an der Quellenbrücke zu P11; keine neue Profilarbeit. |

**übernommen (Quelle)** — Repository `Justus42/matmul-rank-n2m`, Zweig `main`, Lesestand [a1839d6a3143d720c2a11251cb3e4a8dd7c789cd](https://github.com/Justus42/matmul-rank-n2m/commit/a1839d6a3143d720c2a11251cb3e4a8dd7c789cd). Lesebasis: der [Auftrag](https://github.com/Justus42/matmul-rank-n2m/blob/a1839d6a3143d720c2a11251cb3e4a8dd7c789cd/erkundung/char2-allgemein/claude/auftrag-chatgpt-a9-fe-rechtfertigung.md), `CLAUDE.md` und die beiden Fable-Gegenlesungen vollständig; aus den beiden ChatGPT-Vorarbeiten nur die verlangten Abschnitte inhaltlich gelesen. Keine weiteren Repo-Dateien geöffnet, keine Rechnung ausgeführt, keine Repo-Änderung. Die generellen Arbeitsregeln in `CLAUDE.md` wurden der ausdrücklichen Positivliste und der Abgabe als lokale Datei untergeordnet. Aus früherem Kontext waren mir allgemeine A₉-Projektangaben bekannt; sie werden hier nicht als mathematische Eingaben verwendet.

## 1. Definition und Rahmen

### 1.1 Präzise Arbeitsdefinition und Herkunft

**übernommen (Quelle)** — `chatgpt-restprofile-9-11.md`, §0, erster Absatz, bezeichnet den Rahmen als „Unendlicher bewegter SC/FE-Rahmen F=k(z)“ und setzt a=(1,a₁,a₂), b=(b₀,b₁,b₂), cᵢ=bᵢ−aᵢb₀, Ω als Rang-2-Träger, Y als Komplement. `chatgpt-a-familie-9-11.md`, §0, übernimmt denselben Rahmen. Beide definieren die Kürzel nicht. `claude/fable-gegenlesung-a-familie.md`, Tabelle 1a/1b und Absatz A, erschließt SC aus dieser Normierung und FE aus der dort berichteten Zusatzbedingung in §3.3 Nr. 3: keine gemeinsame Ω-/Y-Faser und gleiche normierte α auf mehrfacher Ω-Faser. `claude/fable-gegenlesung-restprofile-9-11.md`, Absatz E, dokumentiert die Folgen P11, L3 und die Aussage über α-Matrizen. Der Bezug auf §3.3 ist indirekt über Fables Gegenlesung, wie von der Positivliste verlangt. Die ältere Originaldefinition der Kürzel ist damit nicht lokalisiert.

**hergeleitet (Prosa)** — Folgende Arbeitsdefinition ist die präzise geometrische Lesart dieser Angaben. Indexiere die Summanden durch L; α_L bezeichnet hier die erste Eingabematrix mit Spalten a_L und b_L (bis zur gemeinsamen Skalierung). Die Faser zu einem projektiven Punkt P ist die Menge der L mit [a_L]=P.

- **SC:** Alle a_L liegen in derselben affinen Karte und sind durch a_{0,L}=1 normiert. Ω besteht genau aus den Stellen mit unabhängigen a_L,b_L, äquivalent (c_{1,L},c_{2,L})≠(0,0). Auf Y gilt b_L=b_{0,L}a_L. Eine „gute Richtung“ im Sinne von restprofile §0 wird separat generisch gewählt: c_λ ist überall auf Ω ungleich null, a_λ trennt die verschiedenen a-Punkte von Ω, und die dort verlangten Richtungsränge sind maximal.
- **FE₁:** Für alle L∈Ω und M∈Y gilt [a_L]≠[a_M].
- **FE₂:** Für L,M∈Ω mit [a_L]=[a_M] stimmen die normierten α-Matrizen überein, d.h. (a_L,b_L)=(a_M,b_M) in der gemeinsamen Karte. Insbesondere sind die bᵢ auf jeder Ω-Faser konstant.

FE_geom bedeutet FE₁ und FE₂ gemeinsam. FE₂ fordert nicht die Verschiedenheit aller Ω-Punkte. Auf Y wird gerade nicht gefordert, dass b₀ auf jeder Faser konstant sei. Diese Definition betrifft nur die erste Eingabematrix, nicht die zweite Eingabematrix oder den Ausgabefaktor. Eine stärkere historische Bedeutung von SC/FE wird damit weder vorausgesetzt noch ausgeschlossen.

### 1.2 Eine gemeinsame generische Scherung reicht geometrisch aus

**hergeleitet (Prosa)** — Beginne mit einem hypothetischen vollständigen Rang-r-Verfahren über k. Die Summanden seien nicht null. Falls nötig, vergrößere den Konstantenkörper und wähle eine gemeinsame Basis in der inneren Zweierdimension so, dass die erste Spalte a_L an jeder Stelle von null verschieden ist. Das ist möglich, weil für jede nichtverschwindende Eingabematrix nur ein echter linearer Unterraum von inneren Richtungen unzulässig ist. Über einem unendlichen Körper vermeidet eine gemeinsame Richtung die endlich vielen solchen Unterräume. Ebenso gibt es eine gemeinsame lineare Koordinate in der Dreierdimension, die auf allen diesen a_L nicht verschwindet. Diese Änderungen sind Basisänderungen der Matrixmultiplikation, mit den jeweils kontragradienten Änderungen der anderen Faktoren. Sie ändern die Länge des Verfahrens nicht.

Sei z transzendent über diesem Konstantenkörper k, und setze F=k(z). Für jede Stelle verwende dieselbe Scherung

    (a,b) ↦ (a+zb,b),     (p,q) ↦ (p,q−zp).

Dies ist die gemeinsame innere GL₂-Transformation und ihre inverse Wirkung auf der zweiten Eingabe, nicht eine freie Änderung einzelner Summanden. Die beiden inneren Kontraktionen bleiben identisch; der Ausgabefaktor bleibt fest. Die Transformationsregel steht in `chatgpt-a-familie-9-11.md`, Anhang A, Kommentar „A global shear replaces (a,q) by (a+t*b,q-t*p)“ (dort im Sonderfall b₀=0 und an lokalen Daten).

Für die affine Normierung teile beide transformierten ersten Spalten durch f_L=a_{0,L}+z b_{0,L} und multipliziere beide transformierten zweiten Spalten mit f_L. Das ist eine zulässige gegenläufige Summandenskalierung. Wegen der Wahl a_{0,L}≠0 ist f_L in F nicht null. Im Folgenden sind a(z),b(z) diese normierten Spalten.

Der Rang jeder ersten Eingabematrix ist unverändert. Insbesondere bleiben die Indexmengen Ω und Y fest. Auf Y ist b proportional zu a; deshalb bleibt dort der projektive a-Punkt fest. Auf Ω sind die beiden ursprünglichen Spalten unabhängig.

**FE₁.** Wäre [a_L+zb_L] für L∈Ω gleich einem k-rationalen Punkt [y], so wäre das Polynom (a_L+zb_L)∧y identisch null. Seine beiden Koeffizienten besagen a_L∧y=b_L∧y=0. Das widerspricht der Unabhängigkeit von a_L,b_L. Alle Y-Punkte sind k-rational und bleiben es. Also gilt FE₁ simultan für sämtliche Ω-Stellen. Dasselbe Argument funktioniert in Charakteristik 2.

**FE₂.** Seien L,M∈Ω und [a_L+zb_L]=[a_M+zb_M]. Dann verschwindet das äußere Produkt der beiden linearen Vektorpolynome identisch. Konstanter und quadratischer Koeffizient liefern a_M=λa_L und b_M=μb_L mit λ,μ∈k×. Der gemischte Koeffizient ist (μ−λ)a_L∧b_L; wegen der Unabhängigkeit ist μ=λ. Die ursprünglichen ersten Eingabematrizen sind also bereits proportional. Nach gemeinsamer Scherung und affiner Normierung stimmen sie vollständig überein. Das gilt auch in Charakteristik 2, wo μ−λ=μ+λ dieselbe Gleichheit ausdrückt.

Damit sind die generischen Ω-Fasern exakt die Klassen proportionaler erster Eingabematrizen. Spezialisierte Ω-Fasern können sich aufspalten, aber die generische Scherung erzeugt keine zufällige neue Gleichheit. Die Normalenrichtungen [a_L×b_L] bleiben unverändert. Nach eventuell weiterer Erweiterung des Konstantenkörpers lassen sich die finit vielen Ausnahmerichtungen für die gute Richtung vermeiden; Maximalrangbedingungen werden durch nichtidentisch verschwindende Minoren auf einer nichtleeren offenen Menge realisiert. Das geometrische FE_geom gilt somit ohne Verlust eines vollständigen hypothetischen Verfahrens.

### 1.3 Was sich tatsächlich überträgt

**hergeleitet (Prosa)** — Zwei verschiedene Invarianzaussagen sind zu trennen.

Erstens: Bei einer reinen Körpererweiterung einer fest gegebenen Rahmenmatrix bleiben lineare Ränge erhalten. Kerne, Bilder, Summen, Schnitte und Quotienten der in restprofile §0 definierten linearen Räume kommutieren mit dieser Erweiterung. Dies gilt auch für die Multiplikationsabbildungen, die H, W, S, C, Z und die Fehlerbilder definieren, sofern dieselben Koeffizienten und Richtungen verwendet werden. Alle daraus gebildeten Profildimensionen bleiben erhalten. Die Länge r des hypothetischen Verfahrens bleibt erhalten, nicht notwendig der minimale Tensorrang eines beliebigen Tensors. Für das kritische r=5m−1 gibt die in restprofile §1 übernommene Yang-Untergrenze die benötigte Minimalität auch über dem Erweiterungskörper.

Zweitens: Eine Scherung ist nicht bloß eine skalare Erweiterung. Sie ändert unter anderem Q und die ausgewerteten a-Koordinaten und damit die Definition von J und den Produktraum JP₁. Aus Ranginvarianz unter Körpererweiterung folgt deshalb keine Invarianz eines beliebigen fest spezialisierten Profils unter anschließender Scherung. Anhang A der A-Familie illustriert diesen Unterschied bereits an lokalen, ausdrücklich nicht zu einem vollen Algorithmus ergänzten Daten. Diese lokalen Daten sind kein Gegenbeispiel für einen vollständigen Brent-Rahmen.

Im echten generischen bewegten Rahmen gibt es jedoch eine saubere Ersatzargumentation. Führe für die ursprünglichen k-Daten von Anfang an die obige Scherung mit z durch und definiere die Rahmendimensionen über k(z). Eine weitere gemeinsame Scherung mit einem unabhängigen Transzendenten w ist nach Normierung dieselbe Rahmenkonstruktion mit Parameter z+w. Der Körperautomorphismus von k(w)(z), der z auf z+w abbildet, transportiert sämtliche Rahmenkoeffizienten mitsamt ihren linearen Beziehungen. Damit bleiben alle entsprechenden generischen Dimensionen, Relationen und Rangbedingungen erhalten. Eine mittransportierte gute Richtung bleibt gut. Die Aussage gilt für jeden aus konstanten Daten in dieser Weise erzeugten bewegten Rahmen, nicht für beliebige Daten, die zufällig in k(z) liegen.

Für eine vollständige Profilliste, die von Anfang an im bewegten Rahmen hergeleitet ist, muss man also nicht das ursprüngliche spezialisierte Profil konservieren: Man klassifiziert das neu gewonnene generische Profil. Das ist die richtige Ohne-Verlust-Aussage. `chatgpt-restprofile-9-11.md`, §0–§1, und `chatgpt-a-familie-9-11.md`, §0, geben den bewegten Rahmen ausdrücklich als ihre Voraussetzung an. Sie geben aber die allgemeine Herleitung der Rahmenaussagen nicht noch einmal an.

**Blockzerlegung.** Auf Y ändern sich die projektiven a-Punkte und die zugehörigen Faserindexmengen nicht. In der gewählten Summandenskalierung bleibt die Ausgabematrix fest, also K′ und W_Y=K′|_Y (nicht mit V₀ zu verwechseln). Falls vor einer zulässigen Scherung bereits F^Y=W_Y⊕βW_Y gilt, mit β=b₀|_Y, ist nach der Scherung β′=β/(1+zβ). Der invertierbare Diagonaloperator D=1+zβ bildet W_Y+β′W_Y auf W_Y+βW_Y ab: Sein Bild ist (W_Y+zβW_Y)+βW_Y. Die direkte Summe bleibt daher direkt und vollständig. Die Zerlegung in a-Faserblöcke bleibt erhalten, sofern die ursprüngliche a-Invarianz von W_Y vorliegt. Für die Blockoperatoren im generischen Rahmen genügt zusätzlich der vorstehende Automorphismus, der ihre definierenden Gleichungen transportiert. Die Eingaben U=0, T8 und C=K′⊕F^Ω sind dabei nicht neu hergeleitet (Fable, Gegenlesung A-Familie, Tabelle 2b und Absatz E). Insbesondere wird die A-Familien-Zerlegung nicht auf das andere Restprofil übertragen.

**Kubische Unisolvenz (Charakteristik 2).** Die Normalenrichtung bleibt bei der Scherung fest; durch die affine Summandennormierung wird ihre Repräsentante nur mit einem Nichtnullskalar multipliziert. Homogene Kubikauswertung an einer Normale erhält damit lediglich einen Nichtnull-Zeilenskalierungsfaktor. Die Unisolvenz einer bereits unisolventen Normalenkonfiguration bleibt unter Scherung und Körpererweiterung erhalten. Fables Gegenlesung A-Familie, Absatz D, begründet die Unisolvenz für A₉ relativ zu Θ-Bijektivität, Diagonalrelation und den Rahmendaten. Die dortige Herleitung ist nicht als Voraussetzung für beliebige andere Profile verfügbar. Auch hier ist die Invarianz einer vorhandenen Eigenschaft etwas anderes als ihre erstmalige Herleitung.

### 1.4 Die noch fehlende Quellenbrücke: P11

**übernommen (Quelle)** — `chatgpt-restprofile-9-11.md`, §0, unmittelbar nach (3): „Bei d=0 mit FE gelten s=B=q=0 und alle Brent-/Richtungsfehler verschwinden (P11)“. `chatgpt-a-familie-9-11.md`, §0, übernimmt die Fehlerfreiheit und setzt sie in (3) um. Die Herkunft von P11 wird in der erlaubten Lesebasis nicht durch einen vollständigen Satz samt Definitionen und Herleitung belegt. Fable, Gegenlesung Restprofile, Absatz E, bezeichnet SC/FE ausdrücklich als nicht definiert und die tatsächlichen Abhängigkeiten der übrigen Eingaben als unentscheidbar aus den gelesenen Dateien.

**offen** — Die vorstehende Scherungsargumentation rechtfertigt FE_geom einschließlich der normierten α-Gleichheit einheitlich. Es fehlt nicht etwa die simultane Vermeidung der Y-Punkte, auch nicht die Möglichkeit mehrerer Ω-Stellen in einer Faser. Die noch fehlende Aussage für den vollständigen Auftrag lautet vielmehr:

> P11 gilt für einen vollständigen, durch die gemeinsame generische innere Scherung und gegenläufige Summandennormierung aus einem k-Verfahren erzeugten Rahmen, dessen SC/FE-Voraussetzungen genau durch die in §1.1 präzisierten geometrischen Bedingungen (samt der guten Richtung) erfüllt sind; es sind keine weiteren Faser- oder Rahmenvoraussetzungen erforderlich.

Dazu genügte eine eindeutige Originalfundstelle von P11 einschließlich seiner SC/FE-Definitionen und der generischen Rahmenvoraussetzungen, mit Abgleich gegen §1.1–1.3. Alternativ wäre P11 in genau diesem Rahmen neu herzuleiten. Beides liegt außerhalb der hier erlaubten Lesebasis. Insbesondere darf die neue Arbeitsdefinition nicht rückwirkend als dokumentierte Definition eines älteren importierten Satzes ausgegeben werden.

Wenn P11 in genau der geometrischen Lesart als Quellenaussage übernommen werden darf, ist die generische Scherung als Rechtfertigung seiner FE-Voraussetzung ausreichend. Das ist eine klare bedingte positive Antwort; eine uneingeschränkte Übertragung des gesamten Rahmens allein aus der Ranginvarianz unter Körpererweiterung ist hingegen nicht hergeleitet.

## 2. Abbruchregel

**offen** — Teilfrage 1 ist geometrisch positiv beantwortet und die generische Umparametrisierung rechtfertigt die entsprechende Invarianz der Rahmenbedingungen. Die Quellenidentität von FE_geom und der tatsächlichen P11-Voraussetzung bleibt offen. Deshalb keine uneingeschränkte Freigabe der Teilfrage 1 und gemäß Abbruchregel keine neue Untersuchung von (3,1,0,0,0,4,1). Die bereits in der Aufgabenstellung und Fables Gegenlesung Restprofile, Absatz D, genannte Abhängigkeit von P11 bleibt bestehen. Der Bericht ist kein neuer Ausschluss dieses Profils.

## Fundstellen (alle am genannten Lesestand)

- [CLAUDE.md](https://github.com/Justus42/matmul-rank-n2m/blob/a1839d6a3143d720c2a11251cb3e4a8dd7c789cd/CLAUDE.md)
- [Fable: Gegenlesung Restprofile 9–11](https://github.com/Justus42/matmul-rank-n2m/blob/a1839d6a3143d720c2a11251cb3e4a8dd7c789cd/erkundung/char2-allgemein/claude/fable-gegenlesung-restprofile-9-11.md), insbesondere D und E.
- [Fable: Gegenlesung A-Familie](https://github.com/Justus42/matmul-rank-n2m/blob/a1839d6a3143d720c2a11251cb3e4a8dd7c789cd/erkundung/char2-allgemein/claude/fable-gegenlesung-a-familie.md), insbesondere Tabelle und A, D, E.
- [Restprofile 9–11, §0–§2](https://github.com/Justus42/matmul-rank-n2m/blob/a1839d6a3143d720c2a11251cb3e4a8dd7c789cd/erkundung/char2-allgemein/chatgpt-restprofile-9-11.md#L13-L198).
- [A-Familie 9–11, §0](https://github.com/Justus42/matmul-rank-n2m/blob/a1839d6a3143d720c2a11251cb3e4a8dd7c789cd/erkundung/char2-allgemein/chatgpt-a-familie-9-11.md#L15-L46) und [Anhang A](https://github.com/Justus42/matmul-rank-n2m/blob/a1839d6a3143d720c2a11251cb3e4a8dd7c789cd/erkundung/char2-allgemein/chatgpt-a-familie-9-11.md#L531-L678).
