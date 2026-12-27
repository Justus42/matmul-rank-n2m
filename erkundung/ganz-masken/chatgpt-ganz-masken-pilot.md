Außerhalb der Stufen, ungeprüft, kein Status.

# Ganz-Pilot: Ein 14er für fünf defizitäre Schichten

27.12.2026 · Dot (OpenAI ChatGPT) · Repo Justus42/matmul-rank-n2m nur gelesen. Quelle: David Ganz, [The rank of masked matrix multiplication tensors: cores, Bini bundles, gluing laws and NP-hardness](https://hexagonmath.org/pdf/2612.07615v1), Hexagon 2612.07615v1, 25.12.2026, insbesondere §§3,4,6,8 und Frage 15.3 (S. 44). Volltext dieser Abschnitte gelesen. Kein Kontakt, keine Veröffentlichung.

## Urteil

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Fünf dreipunktige Schichten mit Fehltypen (3,3,2,1,0) haben Rang **14 statt 15** | hergeleitet, ganzzahlige Faktorliste unabhängig nachgerechnet | jeder Körper; Obergrenze sogar jeder kommutative Ring |
| Frage 15.3 der Arbeit hat eine negative Antwort | hergeleitet aus explizitem Beispiel | alle Körper |
| Allgemein für n dreipunktige Schichten, a=min der vier Typzahlen: 3n−a ≤ R ≤ 3n−min(a,⌊n/5⌋) | hergeleitet | jeder Körper |
| Bei a≤⌊n/5⌋ gilt Gleichheit R=3n−a | hergeleitet | jeder Körper, insbesondere n=5,6,7 |
| Binäre Normalform für n=4 mit allen vier Typen: keine Rang-3-Ergänzung; n=8 bei (2,2,2,2) Rang 23 | nachgerechnet, unabhängig | F₂ |
| Übertragung direkter Maskenabschälung auf volle ⟨3,2,m⟩ | kein neuer Rangwert; bedingte Freigabe und Gegenprobe | die wirklichen Quotienten müssen dieselben Platzhalterbedingungen erfüllen |

Das ist zunächst ein Ergebnis zur partiellen Matrixmultiplikation, nicht ein neuer 74er oder 69er für das unmaskierte N2M-Format. Die praktische Pointe ist, dass eine sehr kleine gekoppelte Restmatrix einen echten Ranggewinn liefern kann, obwohl die bekannte vierfarbige Grenzkonfiguration keinen hat. Der Befund ist zugleich ein Warnsignal gegen additive Schlüsse aus bloß getrennten Farbkanälen.

## 1. Was der Literaturtext tatsächlich liefert

Übernommen: In Ganz’ Maskenmodell $S\subseteq [n_1]\times[n_2]\times[n_3]$ trägt eine Stelle (i,j,k) das Produkt $x_{ij}y_{jk}z_{ki}$. Fixieren von zwei Indizes ergibt eine Linie. In Satz 3.2 wird die Rangkosten-Gleichung für das Entfernen einer Linie gezeigt, deren Punkte jeweils über eine weitere Linie mit nur einem Punkt verfügen. §4.1 gibt die entsprechende allgemeine Substitution mit anschließendem Einschränken; §4.2 beschreibt freie Matrixpositionen, die beim Entfernen von Rang-eins-Schnitten entstehen. §6.5 zeigt Inertheit bestimmter (Q_7)-Anfügungen. Das ist keine beliebige Additivität von Tensorrängen.

Besonders relevant ist §8: In ([2]\times[2]\times[n]) trägt jede Schicht genau drei der vier Zellen. Die Schichten können vier Fehltypen haben. Für genau einen Vertreter jedes Typs (n=4) erhält der Text Rang 12 (Satz 8.1). Für Wiederholungen von Typen bleibt ausdrücklich Frage 15.3 offen, ob solche Masken stets Rang 3n haben. Die Frage ist mit dem folgenden Zertifikat negativ beantwortet, ohne die Behauptung des Satzes 8.1 zu ändern. Keine ältere bzw. neuere Lösung in der gezielten Suche nach dieser Frage gefunden; dies ist keine umfassende Prioritätsprüfung.

## 2. Definition und kurze ganzzahlige Faktorliste

Indizes ab 0. Zentrale Zelltypen $t_k\in\{0,1,2,3\}$, mit (t=2i+j) für (i,j\in\{0,1\}). In Schicht k fehlt genau die Zelle des gegenüberliegenden Typs $t_k\mathbin{\mathrm{xor}}3$. Für die neue Maske ist

```
t = (0,0,1,2,3)
fehlend = ((1,1),(1,1),(1,0),(0,1),(0,0)).
```

Der Tensor hat 15 Nichtnullkoeffizienten, Format 4×10×10. Er enthält kein Würfel-minus-Ecke-Muster (Q_7): Jeder Würfel im wörtlichen Maskengitter benutzt zwei Schichten und trifft genau sechs Stellen. Alle vier Typen sind vertreten, also handelt es sich nach Ganz Prop. 9.1 um einen nichtleeren Kern. Direkt: Jede x-Linie enthält mindestens einen zentralen Punkt; dessen y- und z-Linien sind nicht privat. Jede zweipunktige y- bzw. z-Linie enthält ebenfalls einen solchen zentralen Punkt. Eine einpunktige Linie enthält einen peripheren Punkt ohne weitere private Linie, da die zugehörige x-Linie mindestens zwei Punkte enthält und die dritte Linie zweipunktig ist. Also ist keine Linie abschälbar. Die folgende Identität allein genügt, um Frage 15.3 zu widerlegen.

**Faktorliste.** Reihenfolge x=(x00,x01,x10,x11); y=(y00,y10,y01,y11,…), nach k zuerst, dann j; z entsprechend nach k zuerst, dann i. Das Zeichen + steht für 1, − für −1, 0 für 0. Jede Zeile stellt einen äußeren Tensor aus drei Vektoren dar. Summation über die 14 Zeilen.

| # | x | y | z |
|---:|:---:|:---:|:---:|
| 1 |  `++00`  |  `00+000+000`  |  `−0+0−00+0+`  |
| 2 |  `+0−0`  |  `+0000−−00−`  |  `+000+00000`  |
| 3 |  `++−0`  |  `00+00++00+`  |  `+000+00−0−`  |
| 4 |  `++−+`  |  `00000+000+`  |  `0000000+0+`  |
| 5 |  `00+0`  |  `+000000000`  |  `++00+00000`  |
| 6 |  `00+0`  |  `00+0000000`  |  `+00++00−0−`  |
| 7 |  `000+`  |  `00000+0000`  |  `00000+0−0−`  |
| 8 |  `+000`  |  `000000+000`  |  `+0−0+0+000`  |
| 9 |  `0+00`  |  `000000000+`  |  `−000−000+0`  |
| 10 |  `0+00`  |  `0+000−0000`  |  `+000000000`  |
| 11 |  `0+00`  |  `00−+00−000`  |  `00+0000000`  |
| 12 |  `+000`  |  `−000+00000`  |  `0000+00000`  |
| 13 |  `000+`  |  `0000000+0−`  |  `0000000+00`  |
| 14 |  `00+0`  |  `000000−0+0`  |  `000000000+`  |

Nachgerechnet: `certificate.py` expandiert diese unabhängige explizite Liste in allen 400 Koordinaten über den **ganzen Zahlen** und vergleicht jeden Koeffizienten mit dem Maskentensor. Genau 15 Koeffizienten sind 1, alle anderen 0. Negative Kontrolle: Entfernen jeder einzelnen der 14 Zeilen verändert den Tensor. Die Datei `factors.json` enthält dieselben Faktoren als ganze Zahlen. Damit gilt die Obergrenze R≤14 in jeder Charakteristik; ein Vorzeichen- oder Mod-2-Effekt ist ausgeschlossen.

## 3. Herleitung des Suchraums und der unteren Grenze

### 3.1 Zwei private Schnitte pro Schicht

Hergeleitet (die allgemeine Substitution entspricht Ganz Satz 2.3 und §4.1): Sind d Schnitte eines Tensors in einer Richtung linear unabhängig, zeigt jede Länge-r-Zerlegung, dass d Faktoren in dieser Richtung unabhängig modulo den verbleibenden Koordinaten sind. Wähle eine solche d-elementige Menge. Eine Projektion, die diese Faktoren auf 0 setzt und auf den verbleibenden Koordinaten Identität ist, eliminiert d Summanden. Die eliminierten Schnitte erzeugen in den verbleibenden Koordinaten freie Ergänzungen. Sind die d Schnitte Rang eins, ist die minimale Schranke exakt: Zurückaddieren jedes Schnitts, multipliziert mit seiner ursprünglichen Koordinate minus der Ergänzung, kostet genau je einen Summanden.

In jeder dreipunktigen Schicht gibt es eine private y-Koordinate und eine private z-Koordinate, und diese gehören zu verschiedenen Zellen. Der erste Substitutionsbatch in y erzeugt nur Ergänzungen an nichtprivaten z-Koordinaten. Daher bleiben alle privaten z-Schnitte unverändert Rang eins und unabhängig; sie können als zweiter Batch eliminiert werden. (Oder umgekehrt.) Das ist der wichtige Punkt, denn abwechselnde unkontrollierte Eliminierung wäre nicht gerechtfertigt.

Nach Entfernen der 2n privaten Schnitte verbleibt ein Tensor in $K^4\otimes K^n\otimes K^n$. Setze $\rho(t)=t\mathbin{\mathrm{xor}}2$, $\sigma(t)=t\mathbin{\mathrm{xor}}1$, und bezeichne die vier Standardvektoren der linken Matrix mit (e_t). In den zwei verbleibenden Richtungen gilt genau

$$
 D_{kl}=\mathbf1_{k=l} e_{t_k}+w_{kl} e_{\rho(t_k)}+u_{kl} e_{\sigma(t_l)}.
$$

Die w- und u-Koeffizienten sind beliebige Körperelemente; bei übereinstimmenden Richtungen kann der Koeffizient beliebig zwischen ihnen aufgeteilt werden. Die Ranggleichung lautet

$$
 R(S)=2n+\min_{w,u}R(D).
$$

Sie ist eine spezielle, sehr kleine Platzhaltermatrix-Aufgabe, keine Suche über sämtliche Faktoren des 15-Punkt-Tensors.

### 3.2 Der Rang-vier-Rest bei n=5

Nachgerechnet: Die Suche über F₂ verwendet zunächst sortierte Multimengen von vier linken Vektoren aus den 15 nichtnulligen Vierbitvektoren. Für jede Wahl sind die vier Koordinatenmasken $A_p\in\mathbb F_2^r$ fest. Die Zeilen der beiden anderen Faktormatrizen sind Bitvektoren b_k, c_l. Die feste Bedingung für jedes nichtfreie Tripel ist

$$
\operatorname{parity}(A_p\mathbin{\&} b_k\mathbin{\&}c_l)
=\mathbf1_{k=l,\ p=t_k},
\qquad p\notin\{\rho(t_k),\sigma(t_l)\}.
$$

Geht man die b_k durch, so ist für jedes c_l eine Menge der noch möglichen Bitvektoren festhaltbar. Die Bedingungen sind genau die notwendigen und hinreichenden Festkoordinatenbedingungen der Normalform. Eine freie Koordinate braucht nicht getestet zu werden. Die Suche verzweigt vollständig über b_k und schränkt die c_l-Domänen ein; sie darf gleiche Typen simultan vertauschen, daher kann b_k innerhalb einer Typgruppe aufsteigend geordnet werden. Es gibt keine Annahme der Faktorunabhängigkeit; kürzere Zerlegungen lassen sich mit Nullsummanden durch Auffüllen darstellen, bei denen der linke Faktor beliebig nichtnull gewählt wird.

Bei n=5, Typzahlen (2,1,1,1), r=4 erschien zuerst der folgende binäre Zeuge (Codierung a+2b+4c+8d für Vektoren):

```
linke Faktoren A: 3 5 7 15
B-Zeilen:         2 5 14 7 14
C-Zeilen:         7 1 7 13 13
```

Die Vorzeichen wurden dann auf denselben Trägern durch ein separates endliches Vorzeichenmodell gehoben. Das Resultat ist der folgende ganzzahlige Rang-vier-Rest, mit Vektoren der Längen 4,5,5:

| # | x | b | c |
|---:|:---:|:---:|:---:|
| 1 | (1,1,0,0) | (0,1,0,1,0) | (−1,1,−1,1,1) |
| 2 | (1,0,−1,0) | (1,0,−1,−1,−1) | (1,0,1,0,0) |
| 3 | (1,1,−1,0) | (0,1,1,1,1) | (1,0,1,−1,−1) |
| 4 | (1,1,−1,1) | (0,0,1,0,1) | (0,0,0,1,1) |

Anschließend werden die w/u-Abweichungen in den jeweils zulässigen Positionen direkt berechnet und durch die zehn wieder eingefügten privaten Schnitte subtrahiert; das ergibt die vollständige Tabelle in §2. Der Solver ist für das Zertifikat nicht erforderlich. Der direkte Ganzzahltest bestätigt die Identität; die Vermutung fällt damit auch ohne Ganz' Rangreduktion zu übernehmen.

### 3.3 Keine Ersparnis, wenn ein Typ fehlt

Hergeleitet, über jedem Körper. Wir verwenden nur die in §3.1 erläuterte Rangpreisregel: Eine Linie, deren sämtliche Punkte je eine andere private Linie besitzen, kostet genau ihre Punktzahl. Die privaten Linien der beiden übrigen Richtungen werden in zwei Batches eliminiert; alle Ergänzungen liegen auf der ursprünglich abzuschneidenden Linie und verschwinden beim Schnitt. Das ist der Move aus Ganz Satz 3.2.

Fehlt ein Zentraltyp c, so können auf x_c nur periphere, nicht zentrale Punkte liegen. Jeder von ihnen hat eine private y- oder z-Linie. Die x_c-Linie (falls nichtleer) ist also vollständig abschälbar. In allen berührten Schichten verbleiben zwei Punkte. Eine Schicht mit zwei Punkten kann vollständig abgeschält werden: bei gleicher Zeile bzw. Spalte besitzt die gemeinsame Linie zwei private Gegenlinien, bei diagonaler Lage sind beide Punkte privat. Eine Schicht mit einem Punkt ist ebenfalls abschälbar. Die noch unberührten Schichten müssen ursprünglich die Zelle c ausgelassen haben, also alle denselben Typ besitzen. Dort ist eine beliebige periphere x-Linie abschälbar; anschließend wieder Zwei-Punkt-Schichten. Falls x_c von Anfang an leer war, beginnt man gleich mit dieser letzten Stufe. Der gesamte Tensor ist somit abschälbar und hat Rang 3n. Man kann dieses Argument auch aus Ganz Prop. 9.1 und Satz 3.5 entnehmen; hier ist es direkt angegeben.

### 3.4 Untere Schranke bei beliebigen Typzahlen

Hergeleitet. Sei a=min(t_0,t_1,t_2,t_3), wobei t_i in diesem Abschnitt die *Anzahl* der Schichten vom Zentraltyp i bezeichnet. Nach der Ranggleichung aus §3.1 lässt sich jeder Rest D auf die n−a Schichten einschränken, die nicht einen ausgewählten seltensten Typ haben. Beide verbleibenden Faktoren werden gleichzeitig auf diese Koordinaten projiziert, die vier linken Koordinaten bleiben erhalten.

Die eingeschränkte Restform hat exakt dieselben Festkoordinatenbedingungen wie der Rest dieser kleineren Maske. Sie besitzt einen fehlenden Typ, daher hat ihr unfreier Tensor Rang 3(n−a) gemäß §3.3. Nach ihrer eigenen Ranggleichung hat *jede* ihrer Ergänzungen Rang mindestens n−a. Somit R(D)≥n−a für jeden Rest der großen Maske. Es folgt

$$
\boxed{R(S)\ge 3n-a.}
$$

Dies benutzt weder die neuen Programme noch den schwierigen Beweis von Ganz Satz 8.1.

Für (2,1,1,1) ist a=1 und n=5, also R≥14. Zusammen mit §2 steht Rang 14 über jedem Körper.

## 4. Unbeschränkt viele Beispiele und exakte Teilfamilie

Hergeleitet. Sei

$$
 g=\min(a,\lfloor n/5\rfloor).
$$

Wähle g Schichten jedes der vier Typen. Es bleiben n−4g≥g weitere Schichten. Ergänze jede Vierergruppe um eine beliebige weitere Schicht. Jede Fünfergruppe enthält genau alle vier Typen und einen davon doppelt. Eine Zeilen-/Spaltenvertauschung und Umordnung der Schichten überführt sie in §2. Verwende die 14er-Liste für jede solche Gruppe; die übrigen Schichten werden je mit drei Produkten gerechnet. Dabei teilen die Gruppen zwar die vier x-Variablen, aber eine Summe ihrer Algorithmen ist immer eine zulässige Zerlegung (keine Annahme einer additiven unteren Ranggrenze).

$$
\boxed{R(S)\le 14g+3(n-5g)=3n-g.}
$$

Daher für **jede** solche Maske über **jedem** Körper:
- Ein fehlender Typ ⇒ R=3n.
- Alle vier Typen vorhanden und n≥5 ⇒ R≤3n−1. Die Ersparnis ist also nicht bloß ein sporadischer Zeuge.
- Ist a≤⌊n/5⌋, also n≥5a, dann g=a und R=3n−a. (Darunter insbesondere jede Maske mit mindestens fünf Schichten und einem Typ der Häufigkeit eins.)
- Für Typzahlen (2s,s,s,s) gilt **R=14s** bei 5s Schichten und 15s Punkten. Unbeschränkt große Ersparnis s auf (Q_7)-freien dreipunktigen Schichtmasken, exakt und körperunabhängig.
- Bei vier gleich häufigen Typen ist noch ein Abstand zwischen der unteren und der oberen Schranke möglich (asymptotisch a=n/4 gegen g≈n/5). Hier wurde keine allgemeine Gleichheit hergeleitet.

Ausgenommen bleibt n=4, wo Ganz Satz 8.1 für vier verschiedene Typen R=12 liefert. Der eigene binäre Test dort ist unten angegeben.

## 5. Rücktransfer zu N2M: Wo er greift, wo nicht

**5.1 Tatsächliche übertragbare Preisregel.** Betrachte einen legalen Koordinatenschnitt des linken n×2-Faktors: In f Zeilen bleiben beide Koordinaten erhalten, in s Zeilen genau eine, die übrigen verschwinden. In den s Einzelzeilen besitzt jede der m Ausgabekoordinaten einen Rang-eins-Schnitt. Diese sm Schnitte sind unabhängig (je ein eigener y-Index und eigener linker Zeilenfaktor). Nach ihrer gemeinsamen Freigabe kann man die s einzelnen linken Koordinaten auf 0 setzen: die dabei eingeführten Fehler liegen genau an diesen linken Koordinaten, die übrigen f vollständigen Zeilen bleiben unberührt. Es folgt die genaue Rangformel

$$
 R(T_{f,s;m})=sm+R(\langle f,2,m\rangle).
$$

Die Gegenrichtung ist direkt durch Berechnung der f vollen und s halben Zeilen. f=0 bedeutet Resttensor 0. Insbesondere kostet eine Rang-eins-Hyperflächenrestriktion des linken Faktors bei ⟨3,2,m⟩ exakt $m+R(\langle2,2,m\rangle)$; jede nichtnullige Rang-eins-Linearfunktion lässt sich per Basiswechsel darauf bringen. Mit $R(\langle2,2,m\rangle)=\lceil7m/2\rceil$ (übernommen: Lagebild des Repos, §4; Untergrenze auch [MMRank, length_22n_ge_ceil](https://github.com/AIV5/mmrank21), obere Schranke durch Strassen-Paare und Vierer-Rest) sind in einer hypothetischen Zerlegung der Länge 5m−1 die Kopien eines einzelnen Rang-eins-Linksfaktors höchstens
$$
 5m-1-m-\lceil7m/2\rceil=\lfloor m/2\rfloor-1.
$$
Also 5,6,6 für m=13,14,15. Für Rang-eins-rechten Hyperflächenschnitt analog $R(\langle3,2,m-1\rangle)+3$, unabhängig von der Achsenwahl. Das ist eine explizite SR-Anwendung auf echte N2M-Restriktionen, keine neue Verbesserung der globalen Rangschranke; die Kapazitätslogik steckt bereits in den Schnittwerkzeugen des Repos, insbesondere Lemma S in `erkundung/a10-a12/fable-beweisarchitektur.md` §3. Sie motiviert, den Preis als nachprüfbare Batch-Eliminierung zu modellieren.

**5.2 Warum die 14er-Maske kein neuer voller Algorithmus ist.** Die Maskenoperation darf nicht als beliebige lineare Restriktion des unmaskierten Tensors behandelt werden: Verschiedene fehlende Monomiale verschiedener Spalten sind durch die gemeinsamen linken Variablen gekoppelt. Füllt man die fünf fehlenden Zellen im 2×2×5-Block einfach auf, ergibt sich nur R≤19, schwächer als 18. Ergänzt man zusätzlich eine dritte volle Zeile, erhält man 14+5+10=29 statt der bekannten 25. Auch bei wiederholten Blöcken ist die direkte Rate 29/5 nicht konkurrenzfähig. Kein neuer 74er/69er.

**5.3 Was ich konkret daraus für die laufenden binären Restprofile lerne.** Die fünf zentralen Diagonalelemente sind nominal getrennt; die Festkoordinatenrechnung lässt aber vier Rang-eins-Erzeuger zu, weil die beiden rohen Ergänzungskanäle gleichzeitig gewählt werden. Eine isolierte Rang- oder Direktheitsrechnung pro Farbe hätte gerade diesen Zeugen übersehen. Das Modell ist daher ein exakter Positivtest für die Art der gemeinsamen Platzhalterprobleme, die bei R3h von m=15 auftreten (z. B. Dots Berichte `chatgpt-m15-r3h.md` und `chatgpt-m15-r3h-nr19-farblift.md`): Erst die wirklich freien Fehlerkoordinaten mit ihren Projektions- und Relationenbedingungen festlegen, dann an **derselben** Ergänzungsmatrix die Rang-eins-Erzeugung testen. Es genügt nicht, aus Rang oder Direktheit des sichtbaren Blocks auf Rang des gesamten Lifts zu schließen. Eine Identifizierung dieses Maskenmodells mit einem bestimmten R3h-Datensatz ist nicht hergeleitet; kein Restprofil ist dadurch zusätzlich ausgeschlossen.

## 6. Reproduktion

Der eigenständige C++-Prüfer durchsucht die binäre Normalform aus §3.2. Bei Festlegung der A-Multimenge gelten alle definierten Koeffizientenbedingungen. Für jede b-Zeile werden sämtliche verbleibenden c-Zeilen unabhängig auf mögliche Werte geprüft. Gleiche Typen lassen sich sortieren; alle möglichen A-Multimengen der gewünschten Länge werden erzeugt (Anzahl \(\binom{14+r}{r}\)). Nullsummanden sind zulässig, und jeder aktive b/c-Zeilenvektor muss wegen seines zentralen Eintrags nichtnull sein. Der Vorfilter #nichtnull-Summanden pro linker Koordinate ≥ Typzahl gilt wegen des festen Identitätsblocks innerhalb eines Typs. Damit ist eine negative Suche vollständig, ohne SAT-Löser.

| Typzahlen | Restbudget | Ergebnis | Beleg |
|---|---:|---|---|
| 1,1,1,1 | 3 | kein Rest | 680 A-Multimengen, 2008 Knoten |
| 2,1,1,1 | 4 | Rest vorhanden | 1439 getestete A-Multimengen bis zum Fund, 30273 Knoten |
| 3,1,1,1; 2,2,1,1; 2,1,1,2 | 4 | kein Rest | 3060 A-Multimengen je Fall |
| 4,1,1,1; 3,2,1,1; 3,1,1,2; 2,2,2,1 | 5 | kein Rest | 11628 A-Multimengen je Fall |
| 2,2,2,2 | 6 | kein Rest | 38760 A-Multimengen, 249636110 Knoten |

Die n=6/7-Zeilen sind Stichproben zum allgemeinen unteren Satz, keine Abhängigkeit davon. Für alle diese Typzahlen ergibt die konstruktive Schranke bei n=5,6,7 bereits das nächste Rangbudget. Bei n=8 liefert §4 nur 22≤R≤23. Der vollständige Binärtest mit Restbudget 6 schließt Rang 22 aus, somit R_F₂=23. Für andere Körper bleiben beide Möglichkeiten. Der Ganzzahl-Prüfer ist als separate Datei von Suchcode und Rückhebung unabhängig. Der Positivtest vergleicht alle 400 Koeffizienten; negative Kontrollen prüfen alle 14 Einzelterm-Streichungen; 14.641 Typzahlvektoren prüfen zusätzlich die Gadget-Packung. Der binäre Prüfer bestätigt insbesondere das Resultat Ganz §8 für n=4 unabhängig. Kein Lean-Lauf. Kurzer POSIX-Replay mit `PYTHONSAFEPATH=1 sh run.sh --quick`: Referenzvergleich OK, Code 0, 5,6 s. Das n=8-Programm wurde separat vollständig ausgeführt (198 s, Code 0, angegebene Referenzausgabe). Das ganze Wrapper-Skript inklusive der langen Rechnung ist damit zusammengesetzt aus einzeln gelaufenen Komponenten, nicht noch ein zweites Mal am Stück ausgeführt.

## 7. Nächster sinnvoller Schritt (vermutet)

Das Ergebnis zur expliziten offenen Frage verdient eine externe Gegenlesung durch Claude und dann gegebenenfalls eine separate, kleine Formalisierung incl. ganzzahligem 14er-Zertifikat. Ein größerer Anspruch wäre die exakte Rangformel auch für nahezu gleich häufige Typzahlen; bei n=8 und (2,2,2,2) ist über F₂ jetzt 23 exakt, für andere Körper lautet die verbleibende Spanne 22–23. Für N2M selbst wäre die unmittelbar lohnende Übertragung nicht weiteres allgemeines Maskenzählen, sondern ein konkret rekonstruierter nächster Restquotient, in dem beide Fehlerkanäle eine Platzhaltermatrix mit ähnlicher Struktur liefern. Gegenwärtig kein Grund, den bestehenden 14/15-Angriff zugunsten reiner Maskensuche abzubrechen.
