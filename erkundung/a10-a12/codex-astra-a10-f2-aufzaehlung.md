Außerhalb der Stufen, ungeprüft, kein Status.

# A₁₀ über F₂ durch drei Pfadauswertungen und Fano-Inzidenz

**Hergeleitet und nachgerechnet, bedingt auf die unten genannten Prosa-Eingänge.** Für A₁₀ bleibt in beiden Haushalten kein Zweig. Bei L = 18 zerlegen die drei binären Richtungen den Raum der Y-Zeilen in Summanden der Dimensionen 6, 6 und 7. Zwei binäre Relationen erzwingen dann drei einfache und vier doppelte Fano-Geraden. Die letzte einfache Gerade scheitert im endlichen Test. Die Reduktion der gesamten Rangfrage auf A₁₀ ist ein separater Eingang.

**Lesestand.** [cfad04eb3cd8bff75ae98c58fe731994aa4e489d](https://github.com/Justus42/matmul-rank-n2m/commit/cfad04eb3cd8bff75ae98c58fe731994aa4e489d), erster Commit auf der ersten Elternlinie von main mit dem Auftrag. Der binäre Opus-Bericht fehlte dort. Ergänzend gelesen am Stand 914e6d74 ist sein stärkerer Diagonalkernausschluss für den Test entbehrlich. Der ausdrücklich nachgereichte [Kartenbericht](chatgpt-a10-binaere-kartenblaetter.md) (GitHub-Blob e34d9710c81fd77ef2a8993d7a95c05eb06be9da) geht in §5 ein. Zu den Grenzen früherer Ansätze siehe die beiden A10-Einträge unter `versuche/` am Lesestand und die [Bestandsaufnahme](opus-bestandsaufnahme-a10-a12.md) §§2, 7.3, 8.3, 9.2.

## 1. Positivkontrolle vor dem Ausschlusslauf

**Nachgerechnet.** [run.sh](codex-astra-a10-f2-aufzaehlung/run.sh) startet [Python](codex-astra-a10-f2-aufzaehlung/enumerate_fano.py) mit Standardbibliothek und schreibt [run.log](codex-astra-a10-f2-aufzaehlung/run.log). Ein Block, hier rund eine Sekunde, Abbruch nach 1700 Sekunden. Aus [HK](../../verfahren/3x2x5-r25-hk71.json) modulo zwei liest das Programm nur u und v. Es vergisst an den fünf Rang-zwei-Stellen die geordneten Spalten und behält ihre Geraden. Von 6⁵ = 7776 Neubelegungen hat genau eine Pfadrang höchstens 25−15 = 10. Sie stimmt mit HK überein. Gauß-Elimination findet alle 15 Ausgabescheiben. Aus zwei Kopien auf getrennten Spalten gewinnt dieselbe Rechnung die 30 Ausgaben eines 50ers zurück. Produktrang 50, Pfadrang 20, 3600 einzeln nachgerechnete Gleichungen, null Fehler.

**Hergeleitet.** Für Linksspalten a,b und rechte Zeilen p,q ist der Pfad
\[
 Z(s,t)=(sa+tb)\otimes(sq+tp).
\]
Seine Auswertungen an (1,0),(0,1),(1,1) bestimmen alle drei Koeffizienten. Ihr verketteter Zeilenrang ist der Rang der Nebenbedingungen auf die Produktkombinationen, weil die beiden Nebendiagonalblöcke und die Summe der Diagonalblöcke verschwinden müssen. Die 3m unabhängigen Ausgaben brauchen also mindestens 3m Kerndimensionen. Die Kontrolle testet die Rahmensuche, Pfadränge und lineare Ergänzung. Der 50er hat zehn Ω-Stellen mit Pfadnullität null. Die speziellen A₁₀-Schlüsse ab §2 gelten für ihn nicht.

## 2. Eingänge und Koordinaten

**Übernommen.** Aus [Restprofile](../char2-allgemein/chatgpt-restprofile-9-11.md) §§0, 2, 10 und [AF](../char2-allgemein/chatgpt-a-familie-9-11.md) (2), (3), (6), (9)–(15), (18)–(26) verwende ich im bewegten Körper F der Charakteristik zwei folgende notwendige Bedingungen. Die Haushaltsnamen folgen der [Landkarte](../char2-allgemein/chatgpt-a10-chart-landkarte.md) §1.1.

* A hat Dimension drei, W hat Dimension zehn und zerfällt als (A ⊗ F³) ⊕ F. In E = A ⊗ W liegt V der Dimension 19. Es gibt elf Ω- und 38 Y-Stellen. Die Y-Punkte P liefern V = ⊕ X_P mit X_P in P ⊗ W, d_P = dim X_P und |Y_P| = 2d_P. Fehlende Punkte erhalten den Nullraum.
* Im bewegten Rahmen sind die Pfadkoeffizienten z, Tz, Nz mit z = a ⊗ q. T und N erhalten jeden Block. Für die Y-Stellen eines Blocks bilden (z,βz) eine Basis von X_P², wobei b = βa. Die Projektionen aller z auf Ω spannen blockweise X_P nach AF (26). Dafür wird AF (9) benötigt. Das Argument dort benutzt bei L = 18 die rationale Unabhängigkeit der beiden gemischten Relationen und (6).
* Auf Ω ist der Pfad auf der Rohgeraden mit Vektorraum B als v ⊗ R(v) geschrieben, R(v) = (v ⊗ h,G(v)) mit G linear auf B. Für jede Stelle ist die Klasse von b ⊗ R(a) modulo V Teil einer gemeinsamen Basis von E/V. Die neun Spalten n ⊗ h mit n = a × b haben Rang neun.
* Bei L = 18 gelten zwei Relationen F_i(v)·h = ℓ_i(v)G(v) identisch auf B. Die ℓ_i sind unabhängige Linearformen. Auch für P ⊗ (P ⊗ h,x) in V gelten F_i(P)·h = ℓ_i(P)x. Insbesondere kann ein reiner Ergänzungsvektor nur am gemeinsamen Nullpunkt P_* auftreten.

**Hergeleitet.** Wir ziehen die äußeren Koordinaten auf die ursprüngliche binäre Basis zurück. Für die inneren Richtungen verwenden wir die drei ursprünglichen binären Argumente c des Pfades, im bewegten Rahmen entsprechend transformiert. Denn bei α ↦ αB und rechter Matrix β ↦ B⁻¹β gilt für die Vertauschungsmatrix J in Charakteristik zwei BJBᵀ = det(B)J. Somit transformiert die rechte Pfadzeile cᵀJβ zum selben Argument wie die linke Spalte, bis auf einen gemeinsamen Faktor. Äußere Basiswechsel wirken simultan, stellenweise Normierungen multiplizieren alle drei Werte einer Stelle mit demselben Skalar. Wir nehmen diese Skalare zurück. Die drei verketteten Pfadwerte sind damit bis auf gemeinsame invertierbare Koordinatenwechsel binär. Insbesondere dürfen wir ihren Relationsraum über F₂ bestimmen. Die h und die gemischten Formen bleiben über F.

Auf einer Ω-Geraden heißen die drei Argumente Farben. Sie markieren ihre drei verschiedenen Fano-Punkte bijektiv. Für jede Basis P,Q der Geraden stellt Q ⊗ R(P) dieselbe Quotientenklasse bis auf Determinante dar, denn der ganze quadratische Pfad liegt in V. Das folgt durch Ausmultiplizieren. In binären Basen ist die Determinante eins. Auf derselben Geraden sind die h unabhängig, denn eine Kombination mit h = 0 hat auch G = 0 wegen mindestens einer nicht identisch verschwindenden ℓ_i, also verschwindende Quotientenklasse.

**Hergeleitet für L = 17.** Die reine Relation aus Restprofile §2 hat drei unabhängige Koeffizienten in H. In passender Basis ist sie Σ X_i² h_i = 0. An jedem Y-Punkt liegen die lokalen H-Zeilen somit in einer Ebene. Der Rang von HP₂ auf Y ist höchstens 7·2 = 14, da der quadratische Monomvektor je Punkt projektiv fest ist. Aber HP₂ liegt in S und die Einschränkung von S auf Y ist injektiv nach AF (2), also wäre dieser Rang 17. Ab hier gilt L = 18.

## 3. Drei Farben erzwingen Geradenlage

**Hergeleitet.** Im Block X_P sei U_c der Spann der z derjenigen Y-Stellen, deren linke Spalte bei Farbe c verschwindet. Diese Stellen haben denselben β-Wert, die drei möglichen Werte sind verschieden. Die Paarbasis liefert Σ dim U_c = 2d_P. Der Pfadoperator bei c annulliert U_c. Der Dreifachschnitt ist null, da drei Nullwerte den ganzen Pfad und damit z annullieren. Die drei paarweisen Schnitte sind direkt in Summe (jeder schneidet die Summe der beiden anderen trivial) und haben zusammen mindestens Σdim U_c·2 − 3d_P = d_P Dimensionen. Also zerlegen sie X_P. Auf dem Schnitt der beiden anderen U ist nur die Auswertung bei c möglich, dort ein festes von null verschiedenes Vielfaches der Identität durch quadratische Interpolation mit Anfangswert z. Nenne diesen Schnitt X_{P,c}. Damit liegt jeder Pfadwert bei c in V_c = ⊕_P X_{P,c}.

Schreibe X_{P,c} = P ⊗ D_{P,c}, D_c = Σ_P D_{P,c}, w_c = dim D_c und d_c = dim V_c. Alle elf Quotientenklassen lassen sich bei Farbe c darstellen. Daher
\[
 11 \le 3w_c-d_c,\qquad w_c\le d_c,\qquad \sum_c d_c=19.
\]
Folglich sind die d_c bis auf Reihenfolge 6,6,7. Die Summenabbildung ⊕_P D_{P,c} → D_c hat Kern höchstens eins, bei d_c = 6 sogar null.

**Hergeleitet, entscheidender Schritt.** Liegt P ⊗ u in V_c, schreibe es als Σ_Q Q ⊗ u_Q. Für jedes Funktional f mit f(P) = 0 ist (f(Q)u_Q)_Q eine Relation in diesem höchstens eindimensionalen Kern. Also spannen die beteiligten Q ungleich P modulo P höchstens eine Dimension (Rang der Auswertung von f an diesen Q). Sie liegen mit P auf einer Fano-Geraden. Es gibt höchstens zwei solche Q, und eine nichtleere Aufhebung erfordert zwei proportionale Nichtnullvektoren u_Q. Das ist unmöglich. Ihre ersten neun Koordinaten liegen in verschiedenen Räumen Q ⊗ F³ mit trivialem Schnitt, und reine Ergänzung ist nur an einem einzigen Punkt möglich. Somit liegt P ⊗ u in X_{P,c}.

Jede Ω-Stelle hat also genau ihre drei farbigen Punkte als Träger, durch Interpolation und h ≠ 0. Die Endpunkte spannen jedes X_{P,c}, da die projizierten Anfangswerte X_P spannen und jeder Anfangswert eine Linearkombination seiner Endpunkte ist. Dies umgeht die gesonderte Defektannahme auch bei (8,1).

## 4. Zwei binäre Relationen

**Hergeleitet.** Die Summe aller D_c ist W. Sonst lägen V und alle Repräsentanten der Quotientenbasis in A ⊗ ΣD_c, einem echten Teilraum von E. Auf ⊕ V_c definiere die lineare Abbildung nach W durch Weglassen des festen binären P in jedem direkten Summanden P ⊗ D_{P,c} und Summieren. Sie hat Rang zehn. Die verketteten Ω-Pfade liegen in ihrem Kern, weil die rechten Zeilen an den drei binären Argumenten Summe null haben. Ihr Rang ist höchstens 19−10 = 9. Wähle zwei unabhängige binäre Relationen und nenne ihren binären Spann Λ. Die folgenden lokalen Dimensionsvergleiche benutzen auch dessen F-Spann.

Für λ in Λ summiere auf jeder Geraden n die ausgewählten R zu R_n mit H-Anteil h_n. An jedem Punkt P gilt je Farbe die Summe der ausgewählten rechten Endpunkte null, wegen der direkten Zerlegung. Nach Summation über Farben folgt
\[
 \sum_{n\cdot P=0} R_n(P)=0,\qquad \sum_{n\cdot P=0}h_n=0.
\]
Die Inzidenzmatrix hat Rang vier, ihr Kern besteht aus den linearen Funktionen n ↦ Mn (komponentenweise, denn die drei Normalen durch P summieren sich zu null). Dies gilt durch Skalarerweiterung auch über F.

**Hergeleitet.** Eine Nichtnullrelation kann höchstens eine Gerade auslassen. Sonst verschwinden h_n auf zwei unabhängigen Normalen und deren Summe. Dann bleiben genau vier Geraden mit demselben nichtverschwindenden h, da h auf jeder Geraden die Koeffizienten eindeutig bestimmt. Keine drei der vier sind konkurrent. An den sechs Schnittpunkten stimmen die beiden jeweiligen R_n überein. Sie verkleben zu einer linearen Abbildung R auf A. Dazu genügen die drei Eckwerte eines Dreiecks, die vierte Gerade ist durch zwei Schnittwerte festgelegt. Nun liegt v ⊗ R(v) für alle v in V, denn jede skalare Quotientenquadrik verschwindet identisch auf vier Geraden. Also faktorisiert (v,w) ↦ [w ⊗ R(v)] über die äußere zweite Potenz. Die vier binären Normalen summieren sich zu null. Damit summieren sich auch die ausgewählten Quotientenklassen zu null, ein Widerspruch.

**Hergeleitet.** Sei r_n der Rang der Einschränkung von Λ auf die Koeffizienten der Geraden n. Dann Σr_n ≤ 11 und Σ(2^(2−r_n)−1) ≤ 3 durch Zählen der ausgelassenen Geraden für die drei Nichtnullrelationen. Von 3⁷ Rangvektoren bleiben 35, jeweils drei Einsen und vier Zweien. Wegen Gleichheit mit der Stellenzahl sind das genau die Belegungen. Jede einfache Gerade wird von einer anderen Nichtnullrelation ausgelassen.

Am Punkt P hat die Abbildung von den t_P inzidenten Stellen auf ihre farbigen Endpunkte Rang d_P. Die beiden Relationen bleiben lokal unabhängig, da keine Nichtnullrelation drei Geraden auslässt. Das gilt auch über F durch binären Rang. Die lokalen Kerne haben zusammen Dimension Σ(t_P−d_P) = 33−19 = 14. Also ist jeder genau zweidimensional und wird von den beiden Einschränkungen erzeugt.

**Hergeleitet, lokaler Farbtest.** Der lokale Kern zerfällt als direkte Summe nach Farben, denn die Bilder liegen in verschiedenen X_{P,c}. Jede auftretende Farbe trägt mindestens eine Kerndimension, da jede Stelle in einer der beiden Relationen vorkommt. Es gibt also eine oder zwei Farben. Die Projektion des lokalen Kerns auf die zwei Koordinaten jeder doppelten Geraden durch P ist surjektiv (r_n = 2). Bei zwei Farben muss jede der beiden eindimensionalen Farbkomponenten dort beitragen. Bei einer Farbe haben beide Stellen diese Farbe. Folglich haben an P alle doppelten Geraden dasselbe ungeordnete Farbpaar mit Wiederholung. Jede einfache Gerade verwendet eine darin enthaltene Farbe, sofern eine doppelte durch P geht.

## 5. Vorfilter aus dem Nachtrag

**Übernommen und nachgerechnet** aus dem Kartenbericht §§3–4. Die folgenden Kontrollen der Herleitung beziehen sich auf L = 18. Sie verwenden die Geradenlage aus §3 dieses Berichts.

* Das Punktbudget folgt, indem man die t_P Klassen bei P darstellt. Ihre Repräsentanten stammen aus (A/FP) ⊗ D_P mit X_P = P ⊗ D_P, also t_P ≤ 2d_P. Die Endpunkte spannen X_P, daher d_P ≤ t_P. Für κ = ℓ₂F₁ + ℓ₁F₂ liefert Elimination von x außerhalb P_* bei κ(P) ≠ 0 höchstens zwei Dimensionen, sonst drei. Am Basispunkt bleiben höchstens 4−ρ mit ρ = Rang der zwei F_i(P_*). Die Summe der Untergrenzen darf 19 nicht übersteigen, die Summe der Obergrenzen muss 19 erreichen.
* κ ist nicht identisch null. Sonst wäre wegen der teilerfremden ℓ_i jeweils F_i = ℓ_i G mit gemeinsamem linearem G, entgegen der Injektivität der linearen Relationsmultiplikation AF (6). Die zehn Kubikmonome ergeben auf binären Punkten alle sieben nichtleeren quadratfreien Monome, unabhängig durch die dreieckige Teilmengenmatrix. Die drei unabhängigen Komponenten von X × X^[2] bilden also den Kern. Bei sieben Nullwerten wäre κ = M(X × X^[2]) mit M ≠ 0. Einsetzen von su+tv ergibt st(s+t)M(u × v). Die Pfadidentität ergäbe hᵀMn = 0 auf ganz Ω entgegen Rang neun. Mindestens ein regulärer Punkt ist nötig. Eine Dreiergerade trägt drei unabhängige h, also verschwindet κ auf ihr. Für die schwächsten Kapazitätsgrenzen genügt es, einen einzigen regulären Punkt außerhalb dieser Geraden und des Basispunktes auszuprobieren. Jede größere reguläre Menge senkt nur Kapazitäten.
* Bei vier belegten Geraden ist die Verteilung 3,3,3,2. Konkurrente Dreiergeraden gäben höchstens 2·3+2 = 8 Koszul-Dimensionen. Auf jeder Dreiergeraden geben die drei unabhängigen h eine vektorwertige lineare Ergänzung G mit F_i = ℓ_i G dort. An den Dreiecksecken stimmen die Ergänzungen überein, sofern dort ein ℓ_i nicht null ist. Ohne Basispunkt an einer Ecke würden die drei Eckwerte eine gemeinsame lineare Ergänzung liefern. Die Differenzquadriken verschwänden auf drei Geraden, also identisch, im Widerspruch zu κ ≠ 0. An der Basisecke verschwinden beide F_i, also ρ = 0.
* Der Defektträgerfilter für echte Nichtinzidenz wird nicht benötigt. §3 erzwingt die Inzidenz direkt für jeden Pfadwert, unabhängig von D.

**Nachgerechnet.** Von 63 nichtverschwindenden binären Linksformen haben 21 Rang eins und 42 Rang zwei, sechs je Gerade. Unter den 4⁷ Vektoren mit Einträgen 0 bis 3 haben 2128 Summe elf. Die Spalten zählen beschriftete Belegungen nach dem jeweiligen Filter, keine Verfahren. Bei binärem Basispunkt genügt durch Basiswechsel Punkt 1. Die Zeilen überlappen.

| P_* | ρ | Viergeradenfilter | regulärer Punkt möglich | Punktkapazitäten | zusätzlich Geradenlage |
|---|---|---:|---:|---:|---:|
| außerhalb | – | 1988 | 1946 | 497 | 490 |
| 1 | 0 | 2036 | 1970 | 700 | 661 |
| 1 | 1 | 1988 | 1922 | 496 | 478 |
| 1 | 2 | 1988 | 1922 | 174 | 150 |

**Hergeleitet.** Für den letzten Schritt genügt sogar das Punktbudget allein. Bei drei konkurrenten einfachen Geraden sind die t_P am gemeinsamen Punkt drei und sonst fünf. Dann ist Σ ceil(t_P/2) = 20. Damit entfallen sieben der 35 Vektoren aus §4. Die anderen 28 haben einfache Geraden mit unabhängigen Normalen. Jeder Punkt liegt auf mindestens einer doppelten Geraden. Das Programm durchläuft diese 28 vollständig, auch wenn man die übrigen Vorfilter weglässt.

## 6. Endliche Aufzählung und Reichweite

**Nachgerechnet.** Die Inzidenzmatrix hat Rang vier. Von 128 binären Worten liegen acht im Kern, darunter sieben vom Gewicht vier. Für jedes solche Wort prüft das Programm die Unabhängigkeit aller Normalentripel im Träger und den quadratischen Auswertungsrang sechs auf der Punktvereinigung.

Für die 28 Dreiecke belegt das Programm zuerst die vier doppelten, dann die drei einfachen Geraden, innerhalb jeder Gruppe nach aufsteigender Bitmaske der Normalen. Pro Doppelgerade gibt es 21 ungeordnete Paare der sechs Bijektionen einschließlich identischer Paare. An jedem Punkt wird der Farbtest aus §4 sofort angewandt. Die Zählung der verbleibenden Teilbelegungen lautet

| Tiefe | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Geradenweise | 28 | 588 | 2100 | 3024 | 756 | 672 | 336 | 0 |
| Punktweise Gegenrechnung | 279936 | 27216 | 2700 | 273 | 27 | 12 | 3 | 0 |

**Hergeleitet und nachgerechnet.** Für die zweite Zeile sind die drei einfachen Normalen durch GL₃ auf 1,2,4 gesetzt. Jeder der sieben Punkte erhält unabhängig eines von sechs ungeordneten Farbpaaren. Auf den Doppelgeraden 3,5,6,7 muss jede Farbe genau zweimal vorkommen. Auf jeder einfachen Geraden 1,2,4 müssen sich drei verschiedene Vertreter wählen lassen. Selbst diese notwendigen Bedingungen lassen keinen Fall übrig. Damit hängt das Ende weder an der Reihenfolge der Rahmensuche noch an den zusätzlichen kubischen Filtern.

| Zweig | Ausschluss unter den Eingängen | übrig |
|---|---|---|
| C17-9 und C17-8 einschließlich G1* | Rang auf Y höchstens 14 statt 17 | keiner |
| C18-8 mit echter Nichtinzidenz | direkte Farbzerlegung und höchstens eine Relation der rechten Räume je Farbe | keiner |
| C18-9 und inzidentes C18-8, einschließlich Sonderpunkten und Sondergeraden | lokaler Relationsrang, Punktbudget und beide Farbzählungen | keiner |

**Reichweite.** Für A₁₀ ist keine konkrete Ergänzung mit rechten Faktoren mehr zu testen. Der lineare Test schließt bereits die nötigen Endpunkträume aus. Die Rechnung ist keine unabhängige Überprüfung der Profilreduktion, der SC/FE-Eingänge oder aller Aussagen von AF. Erst mit der Reduktion jedes binären 49ers auf A₁₀ und den bekannten Ranggrenzen folgt daraus der Zielwert 50. Keine Lean-Ausführung.
