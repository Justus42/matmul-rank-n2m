Außerhalb der Stufen, ungeprüft, kein Status.

# K52, Restfälle für m=10, Untergrenzen für m=14 und m=20 sowie Lean-Abhängigkeiten

*ChatGPT, 2. Dezember 2026. Eigenständige Markdown-Fassung der letzten Chatantwort. Keine Neuheitsbehauptung, keine Lean-Formalisierung und keine Änderung am Repository.*

## Ergebnis vorab

Die beiden Nebenbefunde aus Teil B sind bestätigt. Aus den vorhandenen Ungleichungen und Wachstumslemmas folgen die Prosabeweis-Kandidaten

```text
R_K(⟨3,2,14⟩) ≥ 69,
R_K(⟨3,2,20⟩) ≥ 98,
jeweils bei char K ≠ 2.
```

Für beide Aussagen ist die Beweiskette erheblich kürzer als für den exakten Rang bei m=9. Insbesondere werden weder K43 noch K45, E2 oder die Faseridentität benötigt.

Bei m=10 untersuche ich dagegen weiterhin echte algebraische Restfälle. Ich unterscheide im Folgenden zwischen vollständigen Herleitungen und verbleibenden Hindernissen.

# Teil A – Die offenen Fälle bei m=10

## A.0 Rahmen und Quellen

Ich habe die neue Prüfnotiz [`pruefung-k45-m10.md`](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/steigung-150-31/quadratisch/pruefung-k45-m10.md), die archivierte m=10-Analyse und Geminis Audit von K35 in PR 398 eingesehen.

Es bleibt bei der bereits gegengelesenen gemeinsamen Rahmenwahl: unendlicher Erweiterungskörper, SC, FE und FB, anschließend generische Scherung und erst danach Bestimmung sämtlicher Defekte.

Alle folgenden Aussagen über bewegte Fehler verwenden diesen Rahmen. Insbesondere bezeichnet L₀ weiterhin den Quotientenkern mit K″, nicht mit K′:

```text
L₀ = {u ∈ K′ : b₀u ∈ K″}.
```

Damit ist die in Claudes Prüfnotiz angesprochene Notationsabweichung beseitigt.

## A.1 Fall 5: vollständige Rekonstruktion des abgebrochenen §7.2

**Status: vollständiger Prosabeweis.**

Aus dem bisherigen Ausschluss von p=2 und K45 erhalten wir:

```text
g=1, d=0, p=1, U=0,
n=4, s=0, b_e=1,
L=H_e, dim L=3,
H=L ⊕ Kh′,
dim S=18,
E_e=0, q_Y≤1.
```

Q18 besagt

```text
dim K₂(L) ≤ 1.
```

Hier müssen formale Polynome und ihre Auswertungen sorgfältig unterschieden werden. Setze

```text
R = K[X₀,X₁,X₂],
R_j = homogener Anteil vom Grad j.
```

Die Auswertungsabbildung auf dem Koeffizientenraum L ist

```text
μ_j : L ⊗ R_j → K^r,
μ_j(l ⊗ F) = l F(1,a₁,a₂).
```

Angenommen, es existiert ein nichtnuller Vektor

```text
A ∈ ker μ₁.
```

Dann liegen die drei formalen Polynome

```text
X₀A, X₁A, X₂A
```

in `ker μ₂ = K₂(L)`.

Sie sind linear unabhängig. Denn eine Relation zwischen ihnen hätte die Form

```text
(α₀X₀ + α₁X₁ + α₂X₂) A = 0.
```

Bezüglich einer Basis von L besitzt A mindestens eine nichtverschwindende Polynomkomponente. Da der Polynomring nullteilerfrei ist, müsste

```text
α₀X₀ + α₁X₁ + α₂X₂ = 0
```

gelten. Somit verschwinden alle drei Skalare.

Also wäre `dim K₂(L) ≥ 3`, im Widerspruch zu Q18.

Damit ist vollständig bewiesen:

```text
(K50)
ker μ₁ = 0,
dim LP₁ = 3 dim L = 9.
```

Dieser Schritt benötigt weder K35 noch die spezielle Faserstruktur; er verwendet nur die quadratische Kernschranke auf L.

## A.2 Fall 5 lässt sich vollständig ausschließen – sogar mit einem kürzeren allgemeinen Argument

Ich habe beim erneuten Prüfen von K45 eine bislang übersehene stärkere Inklusion gefunden. Dadurch benötigen wir den komplizierten abschließenden Angriff auf die einzelne quadratische Relation überhaupt nicht mehr.

**Neuer Satz K52:** Im generischen bewegten Rahmen mit SC, FE und bei `char K ≠ 2` gilt:

```text
d=0  ⇒  u(J³₀)=0,
         q_Y=0,
         b_e=0,
         E_e=0.
```

Insbesondere gilt in diesem Rahmen bei d=0 allgemein die E2-artige Schranke

```text
6n ≤ dim S = k−g.
```

### Beweis

Wie bei K45 definieren wir

```text
D₁ = pr₁(D),
L₀ = {u∈K′ : b₀u∈K″}.
```

Bei d=0 gilt nach der Faseridentität

```text
K^Ω ⊆ K″.
```

Sei nun **ein beliebiger** Vektor `u ∈ D₁`. Nach Definition existiert ein Vektor `w ∈ K′`, sodass

```text
(u,w) ∈ D.
```

Damit gilt

```text
(b₀u−w)|Y = 0.
```

Also ist die gesamte Differenz auf Ω unterstützt:

```text
b₀u−w ∈ K^Ω ⊆ K″.
```

Wegen `w∈K′⊆K″` folgt unmittelbar

```text
b₀u ∈ K″.
```

Somit haben wir die stärkere Inklusion

```text
D₁ ⊆ L₀.
```

In K45 hatten wir lediglich `U⊆L₀` verwendet. Hier liegt der eigentliche neue Schritt.

Die Dimensionsrechnung liefert sogar

```text
dim D₁ = g = dim L₀,
also D₁ = L₀.
```

Im bewegten Rahmen liegt nach L2 das gesamte erste Syzygienfehlerbild in S. Da alle Fehlerpaare in D liegen, gilt gleichzeitig

```text
u(J³₀) ⊆ S ∩ D₁
        = S ∩ L₀.
```

Aber L1 liefert exakt

```text
dim(S ∩ L₀) = d = 0.
```

Daher

```text
u(J³₀) = 0.
```

Die bewegte Kopplung L4 auf dem gesamten Syzygienraum liefert bei `2≠0`

```text
Q(ker u) ⊆ im u ∩ U.
```

Da `u=0`, folgt unmittelbar auch

```text
Q(J³₀)=0.
```

Über die gerichteten Koszul-Syzygien erhalten wir somit

```text
F₁(H)=F₂(H)=0.
```

Aus D2* und der Nichtnullheit von `(c₁,c₂)` auf Ω folgt

```text
ψ(H)=0,
H_e=H,
b_e=0.
```

Schließlich liefert Q18 wegen `q_Y=0` und `E_e=0` die Injektivität der quadratischen Auswertung auf ganz H:

```text
dim K₂(H)=0,
6n = dim HP₂ ≤ dim S.
```

Damit ist K52 vollständig hergeleitet.

### Anwendung auf Fall 5

Dort gelten

```text
d=0, n=4, dim S=18.
```

K52 liefert

```text
24 ≤ 18.
```

Widerspruch.

**Fall 5 ist damit durch einen vollständigen neuen Prosabeweis ausgeschlossen.**

Das widerlegt auch die zuvor hergeleitete notwendige Struktur mit `b_e=1` und einer einzelnen quadratischen Relation: Sie ist bereits mit der bewegten Kopplung und der Modulstruktur unvereinbar.

Der Beweis benötigt weder `s>0` noch FB. FE genügt für die Faseridentität; die übrigen Schritte nutzen SC, den bewegten Rahmen und `2≠0`.

### Wichtige allgemeine Konsequenz

K52 impliziert darüber hinaus

```text
d=0 ⇒ s=0.
```

Denn für `h∈V₀` lägen die drei Vektoren `h,a₁h,a₂h` in H und würden eine nichttriviale lineare, damit auch quadratische Relation auf H erzeugen. Das widerspricht der soeben bewiesenen Injektivität.

Daher können die Fälle 3 und 4 bei m=10 sogar ohne ihre speziellen Zielraumabschätzungen ausgeschlossen werden.

**Prüfstatus:** Dieser neue Beweis verwendet bereits vorhandene L1, L2, L4 und die Faseridentität, ist aber als Kombination noch nicht unabhängig gegengelesen. Ich würde ihn wegen seiner großen Vereinfachung als Erstes Claude zur Prüfung vorlegen.

## A.3 Fall 1: Was die Lokalisierung auf Ω leisten kann

In diesem Fall gelten bereits

```text
g=d=p=0,
n=3, s=0,
dim J=10,
dim S=19,
dim HP₂=18,
|Ω|=11.
```

K52 liefert hier nichts zusätzlich, weil sämtliche Fehler ohnehin null sind.

Eine weitere nützliche Konsequenz der bewegten Kopplung lässt sich aber herleiten.

### Bewiesen: Die linearen Relationsräume sind im bewegten Koeffizientenraum konstant

Schreibe die unskalierte bewegte Relation als

```text
R(X; ξ) = Σᵢ (Aᵢ+XBᵢ)(q−Xp)ξᵢ.
```

Für einen Syzygienvektor im generischen Rahmen gilt

```text
R(z; ξ)=0.
```

Nach K52 verschwinden zudem beide Brent-Fehler. Die bereits in Paket 2 formalisierten Jet-Identitäten ergeben damit

```text
R′(z; ξ)=0,
R″(z; ξ)=0.
```

Da R in X höchstens quadratisch ist und `2≠0`, folgt

```text
R(X; ξ) ≡ 0.
```

Das bedeutet: Der Syzygienraum in den ursprünglichen Eingabekoeffizienten ist die Lösung eines linearen Gleichungssystems mit konstanten Koeffizienten. Man kann somit eine Basis dieses Raumes über dem konstanten Grundkörper wählen.

Dasselbe gilt für die beiden gerichteten Relationen, welche H definieren.

**Das ist eine stärkere Struktur als bloße Dimensionskonstanz.** Der bewegte Rahmen liefert bei d=0 keine tatsächlich bewegten Relationskoeffizienten mehr, nachdem man zu den ursprünglichen Eingabekoordinaten zurückkehrt.

### Warum der unmittelbare K35-Beweis auf Ω nicht funktioniert

Der wesentliche Schritt des ursprünglichen Beweises lautet:

```text
h F(a)=0
⇒ Θ(j)=−h · ∂_z F(a) ∈ K′ ∩ Z
⇒ Θ(j)=0.
```

Wenn wir dagegen nur

```text
(h F(a))|Ω=0
```

wissen, erhalten wir zunächst lediglich eine auf Ω gültige Identität.

Der Vektor

```text
jᵢ=h ∂ᵢF(a)
```

ist dann nicht notwendigerweise eine globale Syzygie. Es gilt lediglich

```text
(Σᵢ aᵢjᵢ)|Ω=0.
```

Damit ist schon die Zugehörigkeit zu `J³₀` nicht mehr gesichert. Folglich dürfen wir weder die Trägeraussage über Θ auf Syzygien noch den disjunkten Schnitt `K′∩Z=0` in derselben Weise einsetzen.

Hinzu kommt ein zweites Problem: Selbst wenn man eine auf Ω gestützte Gleichheit zwischen einem Θ-Bild und der Einschränkung eines Vektors aus K′ gewinnt, ist das noch keine Gleichheit im globalen Raum K′.

Der Schnitt der **eingeschränkten** Räume

```text
(K′|Ω) ∩ (Z|Ω)
```

ist keineswegs trivial. Bei `d=p=0` gilt sogar `Z=K^Ω`.

**Status:** Der direkte Lokalisierungsversuch scheitert an zwei konkreten Stellen. Das widerlegt noch keine schwächere, speziell auf echte Brent-Verfahren zugeschnittene Wachstumsaussage auf Ω.

### Ein echtes Gegenbeispiel zur unveränderten Ω-Version von K35

Ich habe die Frage zusätzlich an einem tatsächlichen Matrixmultiplikationsverfahren geprüft. Das Ergebnis ist eindeutig:

**K35 lässt sich nicht unverändert auf Ω einschränken – selbst bei g=d=p=0.**

Als Gegenbeispiel dient das im Repository vorhandene [Hopcroft–Kerr-Verfahren für m=5, r=25](https://github.com/Justus42/matmul-rank-n2m/blob/main/verfahren/3x2x5-r25-hk71.json).

Ich habe sämtliche 900 Tensor-Koeffizientengleichungen dieses Verfahrens nochmals exakt überprüft. Keine Abweichung.

Anschließend habe ich über Q(z) einen geeigneten bewegten Rahmen hergestellt. Die verwendeten konstanten Basistransformationen sind:

```text
Links:
[ 5  −4  −5 ]
[−1  −2  −2 ]
[−3  −4   5 ]

Rechts:
[3  −4]
[4   1]
```

Die erste Faktorform wird entsprechend links und rechts transformiert, der zweite Faktor mit der inversen rechten Matrix und der Ausgabefaktor kompensierend mit der inversen transponierten linken Matrix.

Nach Skalierung auf SC und generischer Scherung ergeben sich exakt:

```text
Ω = {11,16,17,22,25}
|Ω| = 5

dim J = 5
dim JP₁ = 10
dim JP₂ = 15

g=d=p=0.
```

Für einen nichtnullen Vektor aus H erhält man folgende konstanten Eingabekoeffizienten:

```text
ξ  = ( 5, 4,  5,  1, −9)
η₁ = (−1, 2,  2, −3, −4)
η₂ = (−3, 4, −5, −7,  1)
```

Sie erfüllen identisch die beiden unskalierten Relationspolynome

```text
Aᵢ(X) (q−Xp) ξ
  − A₀(X) (q−Xp) ηᵢ = 0,
i=1,2.
```

Damit ist h=q_z ξ ein nichtnuller Vektor aus H.

Die exakte Rangrechnung über dem rationalen Funktionenkörper ergibt:

```text
dim(hP₂) = 6,
dim((hP₂)|Ω) = 5.
```

Für die Rechnung habe ich die Normalisierung durch kompensierende Skalierung des zweiten Faktors vorgenommen. Der Übergang zur Normalisierung aus `SlopeFrame.Moves` erfolgt durch invertierbare diagonale Koordinatenskalierung und ändert diese Dimensionen nicht.

Damit liegt ein echtes Gegenbeispiel vor zur naheliegenden Behauptung:

```text
h≠0, hP₁⊆J
⇒ dim((hP₂)|Ω)=6.
```

Es handelt sich ausdrücklich nicht um ein abstraktes Ersatzmodell ohne Brent-Gleichungen.

**Status: exakt gerechnetes Gegenbeispiel.** Es widerlegt die unveränderte Lokalisierung, aber noch keine speziell für den Restfall m=10 formulierte schwächere Aussage.

### Was von einer lokalisierten Wachstumsaussage übrig bleibt

Eine schwächere allgemeine Lokalisierung ist immerhin beweisbar.

Die Einschränkung auf Ω ist auf H injektiv. Denn wäre h∈H auf Ω null, dann wäre auch

```text
c₁h=0.
```

Die Syzygie

```text
(−a₁h,h,0)
```

hätte damit verschwindendes Θ-Bild. Aus der Brent-Injektivität folgt h=0.

Somit gilt allgemeiner:

```text
(K53)

h≠0, hP_j ⊆ H
⇒ dim((hP_j)|Ω) = binom(j+2,2).
```

Hier wird zunächst K35 für die globale Unabhängigkeit verwendet und anschließend die Injektivität der Ω-Einschränkung auf H.

Der entscheidende Unterschied ist aber die Voraussetzung `hP_j⊆H`, nicht lediglich `hP_(j−1)⊆J`.

Für Fall 1 bei m=10 reicht diese schwächere Aussage nicht.

## A.4 Präziser verbleibender Engpass in Fall 1

Wir können jetzt folgende notwendige Bedingungen zusammenstellen:

```text
m=10, r=49,
g=d=e=p=0,
n=3, s=0,
h*=2,

K′=S=JP₁,
K″=JP₂,
dim K′=19,
dim K″=30,

dim HP₁=9,
dim HP₂=18,

J=HP₁ ⊕ Kj*,
S=HP₂ ⊕ Kt*.
```

Ferner:

```text
K^Ω=Z,
dim Z=11,

dim(c₁H + c₂H + ω₁₂H)=9.
```

Die letzte Summe ist sogar direkt, weil s=0 den Koszul-Kern trivial macht und Θ injektiv ist.

Auf Ω gelten wegen der verschwundenen Fehler:

```text
π(aᵢh) = −bᵢh,
für alle h∈H und i=0,1,2.
```

Folglich enthält der Raum

```text
M_Ω = (J + π(J))|Ω
```

insbesondere die sechs Multiplikationsfamilien

```text
h, a₁h, a₂h,
b₀h, b₁h, b₂h,
h∈H.
```

Die vorhandene Graphschranke verlangt dennoch:

```text
dim M_Ω ≤ k−m = 9.
```

Es besteht also die sehr konkrete Aufgabe:

```text
Aus der direkten Summe
c₁H ⊕ c₂H ⊕ ω₁₂H
von Dimension 9

und der vollständigen Brent-Struktur

eine untere Schranke
dim M_Ω ≥ 10
ableiten.
```

Die bloße Unabhängigkeit der Minorenfamilien reicht dafür nicht offensichtlich aus. Man muss zusätzlich ihre Beziehung zu den ursprünglichen sechs Koeffizientenfamilien und den beiden ergänzenden Syzygien ausnutzen.

**Offen:** Ich habe die erforderliche zehnte Dimension nicht erzwungen.

**Skizze eines möglichen Folgeangriffs:** Die Bedingung e=0 bedeutet, dass sämtliche linearen Syzygien auf K′ durch die Koszul-Abbildung auf J erzeugt werden. Diese vollständige Syzygienstruktur könnte mit der Graphabbildung auf Ω gekoppelt werden. Das wäre wesentlich spezifischer als eine weitere allgemeine Polynomwachstumsschranke. Ein abgeschlossener Beweis ergibt sich daraus bislang nicht.

## A.5 Konsequenz für Fall 2

Da Fall 1 weiterhin offen ist, habe ich Fall 2 entsprechend deiner Priorisierung nicht erneut vertieft.

Der aktuelle Stand für m=10 ist damit:

| Fall | Ergebnis |
|---|---|
| 1: g=d=0, n=3 | Offen; unveränderte Ω-Lokalisierung widerlegt |
| 2: g=0, d=1, n=4 | Offen; diesmal nicht weiterbearbeitet |
| 3: g=1, d=0, n=4 | Ausgeschlossen |
| 4: g=2, d=0, n=5 | Ausgeschlossen |
| 5: g=1, d=0, n=4 | **Durch K52 ausgeschlossen** |

Der eigentliche allgemeine Gewinn aus Teil A ist K52. Er liefert für d=0 sogar unmittelbar die Steigungsungleichung

```text
6n ≤ k−g.
```

Zusammen mit DIM3 ergibt das:

```text
(K54)
9m + 35g + 30e ≤ 19x.
```

Insbesondere gilt in diesem gesamten Defektstratum:

```text
r ≥ (93/19)m,
also r/m ≥ 4,894736842…
```

Das ist bereits stärker als 44/9. Es handelt sich aber ausdrücklich um eine **Schranke unter d=0**, nicht um eine neue allgemeine Steigung.

---

# Teil B – Die Nebenbefunde m=14 und m=20

Beide Aufzählungen stimmen. Man kann ihre Vollständigkeit sogar sehr kurz algebraisch beweisen.

## B.1 Gemeinsame reduzierte Ungleichung

Wir verwenden DIM1, DIM3 und die Kernungleichung mit ν≥0:

```text
v+g+2d+2e+h*=x,

5n=3m−3x+5(g+d+e),

s=n−v,

5s≤12g+24d+h*.
```

Einsetzen von n und anschließendes Eliminieren von v liefert exakt:

```text
(B1)
3m−8x ≤ 2g+9d−15e−4h*.
```

Damit können beide Falllisten fast ohne Enumeration überprüft werden.

## B.2 m=14, r=68

Hier gilt:

```text
x=4,
k=26,
n=6+g+d+e.
```

B1 verlangt:

```text
10 ≤ 2g+9d−15e−4h*.
```

Wegen DIM1 sind nur d=0,1,2 möglich.

| d | Prüfung |
|---:|---|
| 0 | Rechte Seite höchstens 8; unmöglich |
| 1 | Notwendig g=1 oder 2, e=h*=0 |
| 2 | DIM1 erzwingt v=g=e=h*=0 |

Die verbleibenden Tupel lauten daher exakt:

| v | g | d | e | h* | n | s |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 2 | 0 | 0 | 8 | 8 |
| 0 | 2 | 1 | 0 | 0 | 9 | 9 |
| 1 | 1 | 1 | 0 | 0 | 8 | 7 |

Die ersten beiden widersprechen dem Invarianzsatz:

```text
v=0 ⇒ n=0.
```

Das dritte widerspricht bereits der ersten Hälfte von K39:

```text
s>0 ⇒ v≥2.
```

Damit sind alle drei Fälle ausgeschlossen.

Die separate Python-Enumeration liefert:

```text
DIM1, DIM3, Nichtnegativität: 30 Tupel
zusätzlich Kernungleichung:    3 Tupel
zusätzlich Invarianz und K39:  0 Tupel
```

Yang liefert bereits über jedem Körper:

```text
R(⟨3,2,14⟩) ≥ ceil((24·14+2)/5) = 68.
```

Da Länge 68 in Charakteristik ungleich 2 ausgeschlossen ist, folgt:

```text
SATZKANDIDAT

char K ≠ 2
⇒ R_K(⟨3,2,14⟩) ≥ 69.
```

**Status: vollständige Prosaherleitung aus den angegebenen Bausteinen.** Keine neue offene mathematische Zwischenbehauptung erforderlich.

## B.3 m=20, r=97

Hier gilt:

```text
x=5,
k=37,
n=9+g+d+e.
```

B1 verlangt:

```text
20 ≤ 2g+9d−15e−4h*.
```

Aus DIM1 folgt:

```text
g+2d ≤ 5.
```

Damit gilt:

```text
2g+9d
= 2(g+2d)+5d
≤ 10+5d
≤ 20.
```

Die letzte Ungleichung verwendet d≤2.

Somit müssen sämtliche Ungleichungen Gleichheiten sein. Es folgt zwingend:

```text
d=2,
g=1,
v=e=h*=0.
```

DIM3 liefert:

```text
n=s=12.
```

Das ist genau Claudes einziges Tupel:

```text
(v,g,d,e,h*,n,s)=(0,1,2,0,0,12,12).
```

Der Invarianzsatz schließt es aus.

Die separate Python-Enumeration ergibt:

```text
DIM1, DIM3, Nichtnegativität: 50 Tupel
zusätzlich Kernungleichung:    1 Tupel
zusätzlich Invarianzsatz:      0 Tupel
```

Yang liefert:

```text
R(⟨3,2,20⟩) ≥ ceil((24·20+2)/5) = 97.
```

Damit folgt:

```text
SATZKANDIDAT

char K ≠ 2
⇒ R_K(⟨3,2,20⟩) ≥ 98.
```

**Status: vollständige Prosaherleitung.**

## B.4 Sind zusätzliche Rahmenannahmen erforderlich?

Nein, abgesehen vom bewegten skalierten Rahmen, den ohnehin die Kernungleichung benötigt.

Für beide Beweise genügen:

```text
SC,
generischer bewegter Rahmen,
char K ≠ 2.
```

Insbesondere werden nicht benötigt:

```text
FE,
FB,
SN2 im endgültigen bewegten Rahmen,
die Faseridentität,
K43,
K45,
K52,
E2,
K33,
K42.
```

Man kann sogar den Invarianzsatz als separaten Baustein einsparen. Denn die erste Hälfte von K39,

```text
s>0 ⇒ v≥2,
```

schließt sämtliche drei Tupel für m=14 und das einzige Tupel für m=20 unmittelbar aus.

**Für die Lean-Formalisierung ist das eine erhebliche Vereinfachung.**

---

# Teil C – Abhängigkeitsliste für Lean

Ich unterscheide hier drei Stände:

- **Lean-Bestand:** Satz bereits unter `lean/YangBounds/` vorhanden.
- **Lean-Erkundung:** Satz in einem der erfolgreich geladenen Pakete vorhanden, aber noch nicht vollständig in den offiziellen Beweisstand integriert.
- **Neu:** Prosabeweis oder noch fehlende formale Zusammensetzung.

Die Paketberichte aus PR 386, 389 und 391 bestätigen erfolgreiche Dateiläufe für die jeweiligen Bausteine. Paket 4 mit dem allgemeinen Endsatz 606/125 bleibt nach dem eingesehenen Stand offen.

## C.1 Gemeinsame Grundlagen für m=9 und m=14

Diese Bausteine benötigen beide Beweise.

| Nr. | Name und genaue Aussage | Fundstelle | Stand |
|---:|---|---|---|
| 1 | Rangannahme: Ein Algorithmus minimaler Länge `r=tensorRank` existiert. | `Basic.lean`, `tensorRank_attained` | Lean-Bestand |
| 2 | Yang: `ceil((24m+2)/5) ≤ tensorRank K 3 2 m` für m≥3. | `YangN3.lean`, `yang_theorem_one_proof` | Lean-Bestand |
| 3 | Körperwechsel: Ein Algorithmus bleibt über einem Erweiterungskörper gültig; seine Länge wächst nicht. | `YangN3Teil1.lean`, `BilinearAlgorithm.baseChange`, `tensorRank_baseChange_le` | Lean-Bestand |
| 4 | Nullformen entfernen: Existenz eines Verfahrens ohne Null-α-Formen und ohne Längenzuwachs. | `YangN3Teil2.lean`, `removeZeroAlpha_alpha_ne_zero`, `removeZeroAlpha_length_le` | Lean-Bestand |
| 5 | Skalierter Rahmen: Über unendlichem Körper existiert bei nichtnulligen α-Formen ein gleich langes Verfahren mit SC, SN2 und FE. | `FamFrame.lean`, `frame_gen` | Lean-Bestand |
| 6 | Bewegter Rahmen: Existenz von `Moves alg M` mit `aᵢ=(Aᵢ+zBᵢ)/(A₀+zB₀)`. | `SlopeFrame.lean`, `exists_moving_frame`, Paket B aus PR 370 | Lean-Erkundung |
| 7 | Bewegte Eingabekoordinaten: q_z ist injektiv, sein Bild ist J; π(q_zξ)=pξ. | `SlopeFrame.lean`, `moving_frame_coordinates` | Lean-Erkundung |
| 8 | Parameterderivation: Existenz einer Derivation auf dem rationalen Funktionenkörper mit D(z)=1. | `SlopePolynomial.lean`, `exists_parameter_derivation`, Paket A | Lean-Erkundung |
| 9 | Rang- und Brent-Grundlagen: `dim K′=r−3m`, `dim J=m`, `S⊆K′`. | `FamBrent.lean`, `FamBasics.lean`, `SlopeErrorSpace.lean` | Lean-Bestand bzw. Erkundung |
| 10 | Vollständige Θ-Zerlegung: `K^r=K′⊕Θ(J³)`, Θ injektiv. | `FamBrent.lean`, `brent_groups_gen`; Paket 1, `xi_range_ker` | Lean-Bestand bzw. Erkundung |
| 11 | Syzygien: `dim J³₀ + dim S=3m`. | `SlopeErrorSpace.lean`, `syzygy_dimension` | Lean-Erkundung |
| 12 | K1: `K′⊕Z⊆K″`, `aᵢZ⊆K″`. | `Fam3K1.lean`, `k1` | Lean-Bestand |
| 13 | DIM1 und DIM2. | `SlopeDimensionsIntegrated.lean`, `slope_dimension_identities`, PR 370 | Lean-Erkundung |
| 14 | Nichtnegativität sämtlicher fünf Defekte. | `SlopeDimensionsIntegrated.lean`, `koszul_defects_nonneg` | Lean-Erkundung |
| 15 | DIM3: `5n=3m−3x+5(g+d+e)`. | Aus DIM1/DIM2; T-50 in `bauplan-606.md` | Neu als eigener Satz, Typ bereits elaboriert |

Zu Nr. 4: Bei den konkreten hypothetischen Längen kann man alternativ direkt Yang verwenden. Eine Null-α-Form könnte entfernt werden und würde bereits die bekannte Yang-Untergrenze verletzen.

## C.2 Brent-Kopplung und Kernungleichung

Die folgende Tabelle enthält die für die Kernungleichung maßgeblichen Bausteine aus den Paketen 1–3, einschließlich ihrer wichtigen Hilfssätze.

Die tatsächlichen Satzköpfe stehen in [`bauplan.md`](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/steigung-150-31/lean/bauplan.md) und [`bauplan-606.md`](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/steigung-150-31/lean/bauplan-606.md).

### Paket 1 – PR 386

| T-Nr. | Name | Aussage |
|---|---|---|
| T-01 | `xi_range_ker` | `im Ξ=S`, `ker Ξ=K′⊕Z` |
| T-02 | `minor_mul_mem_Kpp` | Jeder α-Minor multipliziert J nach K″. |
| T-03 | `a_mul_Z_le` | `aᵢZ⊆K″` |
| T-04 | `xi_map_Kpp` | `Ξ(K″)=S∩L₀` |
| T-05 | `finrank_S_inf_L0` | `dim(S∩L₀)=d` |
| T-06 | `projected_direction_on_S` | Das projizierte Bild von `c_λS` liegt im projizierten Bild von `ℓ_λK″`. |
| T-07 | `projected_direction_bound` | `dim P(c_λK′)≤g+d` |
| T-08 | `brent_pair_mem` | `(u(j),Q(j))∈D` für alle Syzygien j. |
| T-09 | `directional_factor` | Das gerichtete Fehlerpaar ist das negative Brent-Fehlerpaar der gerichteten Koszul-Syzygie. |
| T-10 | `directional_d2` | `F_λ(h)∈D` und `b₀u_λ(h)−w_λ(h)=c_λ(π(h)+b₀h)` auf H_λ. |
| T-11 | `f0N_le_HLambda` | `H⊆H_λ` |
| T-12 | `directionalF_restrict` | Die Einschränkung des erweiterten Fehlers auf H ist F_λ. |
| T-13 | `directional_projected` | `P(b₀u_λ(h))=−P(c_λκ(h))` |

**Stand sämtlicher T-01 bis T-13:** Lean-Erkundung, erfolgreich geladene Beweisterme in `paket-1/SlopeBrentFixed.lean`.

### Paket 2 – PR 389

| T-Nr. | Name | Aussage |
|---|---|---|
| T-14 | `moving_brent_range` | Im bewegten Rahmen: `u(J³₀)⊆S`. |
| T-16 | `moving_direction_bound` | `ε_λ≤g+2d` |
| T-17 | `moving_second_brent_range` | Bei `2≠0`: `Q(ker u)⊆im u∩U`. |
| T-18 | `moving_second_direction_range` | Bei `2≠0` und konstanter Richtung: `w_λ(ker u_λ)⊆E_λ∩U`. |

**Stand:** Lean-Erkundung in `paket-2/SlopeBrentMoving.lean`.

T-17 wird für den neuen K52 benötigt. Die bisherige Kernungleichung verwendet insbesondere T-16 und T-18.

T-15, die allgemeine Schranke `rk u≤2g+3d`, ist für die beiden konkreten Rangbeweise nicht notwendig.

### Paket 3 – PR 391

| T-Nr. | Name | Aussage |
|---|---|---|
| T-40 | `quadratic_target_bound` | `dim HP₂≤n+5v` |
| T-41 | `quadratic_witness_injective` | Bei `2≠0` erkennt der quadratische Zeuge aus drei Ω-Zeilenfehlern und dem Y-Syzygienfehler jede Nullrelation. |
| T-42 | `quadratic_kernel_bound` | `dim K₂(H_e)≤q_Y+3dim E_e` |
| T-43 | `rank_directional_H_eq` | Für geeignete Richtung: `b_e+r_e=rk(F_λ\|H)` |
| T-44 | `directional_omega_rank` | `dim(E_λ∩U)=ε_λ−ν` |
| T-45 | `moving_joint_budget` | `b_e+r_e≤2ε_λ−ν` |
| T-46 | `rank_EE_le` | `dim E_e≤2r_e` |
| T-47 | `Y_error_bound` | `q_Y≤4ν+h*` |
| T-48 | `exists_good_direction` | Gemeinsame konstante Richtung für Nichtnullheit von c_λ auf Ω und beide generischen Rangbedingungen. |

**Stand:** Alle diese Bausteine liegen mit erfolgreichen Dateiläufen in `paket-3/SlopeQuadratic.lean` vor.

### Noch fehlende Zusammensetzung

Für m=9 und m=14 benötigen wir lediglich die Kernungleichung, nicht den vollständigen allgemeinen Endsatz aus Paket 4.

| Name | Aussage | Stand |
|---|---|---|
| T-49 | `6(n−b_e)≤dim HP₂+q_Y+3dim E_e` | Neu; Satztyp elaboriert |
| Kernungleichung | `5s≤12g+24d+h*−2ν` | Neu als eigener Satz |
| T-50 | DIM3 | Neu als eigener Satz |
| B1 | `3m−8x≤2g+9d−15e−4h*` | Neu; reine Arithmetik |

Die Kernungleichung folgt durch:

```text
6(n−b_e)
≤ n+5v+q_Y+3dim E_e

5n
≤ 5v+6b_e+4ν+h*+6r_e

≤ 5v+12ε_λ+h*−2ν

≤ 5v+12g+24d+h*−2ν.

Mit s=n−v:

5s≤12g+24d+h*−2ν.
```

Diese Zusammensetzung benötigt keine weitere mathematische Idee.

## C.3 Neue Wachstumssätze

Hier liegt der wichtigste noch fehlende mathematische Formalisierungsblock.

| Name | Genaue Aussage | Prosafundstelle | Stand |
|---|---|---|---|
| Ableitungsformel | `∂_z aᵢ=cᵢ` | K35-Beweis, `chatgpt-4-kette.md` | Kurze neue Folgerung aus vorhandenen Rahmenformeln |
| K35 | `h≠0, hP_(D−1)⊆J ⇒ dim hP_D=binom(D+2,2)` | `chatgpt-4-kette.md`; unabhängiger Audit in `gemini-10-pruefung-k35.md` | Neu |
| Wachstumslemma I | `0≠W⊆J ⇒ dim WP₁≥dim W+2` | `chatgpt-5-m9.md`, A.1 | Neu bzw. Anpassung des vorhandenen Wachstumsarguments |
| Wachstumslemma II | `W⊆H, dim W≥2 ⇒ dim WP₁≥dim W+3` | `chatgpt-5-m9.md`, A.1 | Neu |
| K39a | `s>0 ⇒ v≥2` | Anwendung von Wachstumslemma I auf V₀ | Neu |
| K39b | `s≥2 ⇒ v≥3` | Anwendung von Wachstumslemma II auf V₀ | Neu |

### Wichtige Vereinfachung für Codex

Ich würde zunächst **nicht den vollständigen charakteristikfreien Satz K35 für beliebiges D formalisieren**.

Für die Rangbeweise m=9 und m=14 genügen seine beiden Spezialfälle:

```text
K35a:
h∈J, h≠0
⇒ dim hP₁=3.

K35b:
h∈H, h≠0
⇒ dim hP₂=6.
```

Für m=14 und m=20 genügt sogar ausschließlich K35a.

Bei Charakteristik ungleich 2 können wir für beide Spezialfälle ganz auf den allgemeinen Frobenius- und Wurzelabstieg aus K35 verzichten. Ein nichtnulles homogenes Polynom vom Grad eins oder zwei kann dann nicht sämtliche partiellen Ableitungen identisch null haben.

Dadurch wird der erste Lean-Auftrag erheblich kleiner.

K33, K36, K37 und K42 müssen für diese konkreten Rangbeweise ebenfalls nicht formalisiert werden: K39 erledigt bereits sämtliche betreffenden Fallgruppen.

## C.4 Zusätzliche Abhängigkeiten ausschließlich für m=9

Hier würde ich inzwischen den kürzeren Weg über K52 bevorzugen, sofern Claude den neuen Satz bestätigt.

### Rahmen und Modulstruktur

| Name | Aussage | Fundstelle | Stand |
|---|---|---|---|
| `frame_b0` | Existenz eines gleich langen Rahmens mit SC, SN2, FE und FB. | `R328Frame.lean` | Lean-Bestand |
| Erhalt von FE | FE bleibt bei generischer Scherung erhalten. | `chatgpt-5-m9.md`, A.0; Audit in PR 395 | Neu |
| Erhalt von FB | FB bleibt bei generischer Scherung erhalten. | Ebenda | Neu; nur für den alten K43-Weg erforderlich |
| K1-Gleichheitsfall | `d=0 ⇒ K″=K′⊕Z` und K″ ist a-invariant. | `Fam3K1.lean`, `k1` | Lean-Bestand |
| T8 | `K^r=K″+b₀K′` | `FamBrent.lean`, `decomp_gen` | Lean-Bestand |
| Faserinklusion | `d=0, FE ⇒ K^Ω⊆K″` | `buendel.md`, §2 | Neu |

Für den neuen K52-Weg genügt sogar `Fam.frame_gen` anstelle von `R328.frame_b0`, weil FB nicht mehr benötigt wird.

Die Faserinklusion ist bereits der gesamte benötigte neue modulbezogene Satz:

```text
Für jede Ω-Faser T gilt wegen FE:

K^T
= χ_T K″ + b₀(T) χ_T K′
= χ_T K″
⊆ K″.
```

Die weitergehende Dimensionsidentität `dim U=p−g` braucht man für K52 nicht.

### Neuer K52-Weg

| Name | Aussage | Fundstelle | Stand |
|---|---|---|---|
| K52a | `d=0 ⇒ pr₁(D)⊆L₀` | Teil A.2 dieser Antwort | Neu |
| K52b | `d=0 ⇒ u(J³₀)=0` im bewegten Rahmen | K52a + T-05 + T-08 + T-14 | Neu, kurze Zusammensetzung |
| K52c | `d=0 ⇒ Q(J³₀)=0` bei `2≠0` | K52b + T-17 | Neu, kurze Zusammensetzung |
| K52d | `d=0 ⇒ H_e=H, E_e=0, q_Y=0` | T-09, T-10 und K52b/c | Neu |
| K52e | `d=0 ⇒ 6n≤k−g` | K52d + Q18 + Rang-Nullität | Neu |

Der neue Beweis vermeidet damit eine ganze Reihe früher benötigter Spezialargumente.

### Der alte, bereits gegengelesene K43-Weg

Für den ursprünglichen Beweis aus PR 395 wären stattdessen folgende zusätzliche Bausteine erforderlich:

| Name | Aussage | Fundstelle | Stand |
|---|---|---|---|
| D1 | `p+\|Y\|=2k` | `R328D.lean`, `d1` | Lean-Bestand |
| Faseridentität | `d=0 ⇒ K^Ω=U⊕Z`, `dim U=p−g`, `g≤p≤2g` | `buendel.md`, §2 | Neu |
| Sättigung | `d=0, p=2g ⇒ D=U²` | Faseridentität | Neu |
| E2 | `2≠0, \|Y\|=2k ⇒ 6n≤dim S` | `R328E2.lean`, `e2`, PR 372 | Lean-Erkundung |
| K43 | `dim U=1, D=U², s>0 ⇒ b_e≤1` bei gemeinsamem Rahmen mit FE, FB und K35a | `chatgpt-5-m9.md`, B.2; Audit PR 395 | Neu |

PR 372 ist daher **vorhanden und verwendbar**, aber mit K52 nicht mehr zwingend erforderlich.

Das würde ich in der Abhängigkeitsliste ausdrücklich so markieren, damit Codex nicht beide Wege formalisiert, ohne dass es einen Nutzen gibt.

## C.5 Schlussarithmetik für m=9

Die Enumeration mit DIM1, DIM3 und Kernungleichung liefert:

```text
29 Tupel vor der Kernungleichung,
16 Tupel danach,
9 Tupel nach Ausschluss von v=0,
2 Tupel nach K39.
```

Die beiden verbleibenden Tupel sind:

```text
(v,g,d,e,h*,n,s)

(3,0,0,0,1,3,0),
(3,1,0,0,0,4,1).
```

In beiden Fällen gilt d=0. K52 verlangt damit:

```text
Fall 1: 18 ≤ 17.
Fall 2: 24 ≤ 16.
```

Beides unmöglich.

Der vollständige neue untere Satzkopf lautet:

```text
Für jeden Körper K:

(2 : K) ≠ 0
⇒ 45 ≤ tensorRank K 3 2 9.
```

Für die Ranggleichheit kommt die bekannte Hopcroft–Kerr-Obergrenze hinzu:

```text
tensorRank K 3 2 9 ≤ 45.
```

**Formaler Vorbehalt zur Obergrenze:** Im eingesehenen Repository-Bestand habe ich noch keinen eigenen Lean-Satz `Upper3x2x9` gefunden. Für einen vollständig selbständigen Lean-Endsatz mit Gleichheit benötigt man daher zusätzlich ein entsprechend verifiziertes Verfahren der Länge 45 oder einen formalisierten allgemeinen Hopcroft–Kerr-Bauplan.

Für die neue Untergrenze ist das nicht erforderlich.

---

# Empfohlene Reihenfolge der Formalisierung

Ich würde den bisherigen Auftrag jetzt in drei kleine, aufeinander aufbauende Blöcke teilen:

| Block | Inhalt | Unmittelbares Resultat |
|---|---|---|
| 1 | Kernungleichung, B1, K35a, Wachstumslemma I, K39a | **m=14: Rang ≥69; m=20: Rang ≥98** |
| 2 | K35b, Schnittlemma und Wachstumslemma II | m=9: nur noch zwei Defekttupel |
| 3 | Faserinklusion und K52 | **m=9: Rang ≥45** |

Der erste Block dürfte der deutlich einfachste sein. Er benötigt keine Faserindikatoren, keine eindimensionalen Fehlerraumargumente, keine vollständige Kettentheorie und keine quadratische Polynomwachstumsaussage.

Der dritte Block liefert dafür einen besonders nützlichen allgemeinen Satz:

```text
d=0 ⇒ 6n≤k−g.
```

Er ist nicht auf eines der kleinen Formate zugeschnitten und dürfte zahlreiche weitere Falllisten verkürzen.

## Gesamtergebnis

| Forschungsziel | Ergebnis dieses Auftrags |
|---|---|
| m=10, Fall 5 | **Ausgeschlossen durch K52** |
| m=10, Fall 1 | Offen; echte Gegenprobe gegen unveränderte Ω-Lokalisierung |
| m=10, Fall 2 | Nicht erneut untersucht |
| m=14 | **Neue Untergrenze 69 als geschlossener Prosabeweis-Kandidat** |
| m=20 | **Neue Untergrenze 98 als geschlossener Prosabeweis-Kandidat** |
| m=9 | Kürzerer alternativer Prosabeweis über K52 |
| Allgemeine Theorie | Neue Schranke `d=0 ⇒ r≥(93/19)m` |

**Mein wichtigster Befund ist K52.** Die bisherige Behandlung von d=0 hat noch Fehler zugelassen, die im bewegten Rahmen durch die Faserinklusion und L1/L2/L4 tatsächlich vollständig verschwinden müssen. Das vereinfacht einen ganzen Zweig unserer Theorie.

Prüfstatus: K52 und seine Konsequenzen sind neue Prosaherleitungen und benötigen unabhängiges Gegenlesen. Die beiden Fallenumerationen sowie das Hopcroft–Kerr-Gegenbeispiel wurden in der vorangegangenen Untersuchung als exakt gerechnet berichtet. Die Lean-Abhängigkeitsliste ist mit den vorhandenen Satzköpfen und Paketberichten abgeglichen. Es wurde kein neuer Lean-Lauf ausgeführt, keine Repository-Datei verändert und keine Neuheitsbehauptung aufgestellt.

*Hinweis zur Archivfassung: Die mathematischen Aussagen und Prüfstände entsprechen der vorangegangenen Chatantwort. Bei der Erstellung dieser Markdown-Datei wurde keine erneute mathematische Prüfung oder Rechnung vorgenommen.*
