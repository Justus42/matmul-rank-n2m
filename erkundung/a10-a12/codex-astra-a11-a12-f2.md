Außerhalb der Stufen, ungeprüft, kein Status.

# A₁₁ und A₁₂ über F₂ durch lokale Relationsräume

**Hergeleitet und nachgerechnet, bedingt auf §1.** Beide Profile scheiden aus. Für A₁₁ erlaubt der Farbtest höchstens elf Stellen nach Zusammenfassung gleicher Rahmen, erforderlich sind mindestens zwölf. Für A₁₂ verlangt er mindestens zwölf oder dreizehn und erlaubt wieder höchstens elf. E₁₁ und C₁₂ bleiben außerhalb der Aussage.

**Nachgerechnet.** Lesestand [77304460cd5e7ab302c4842d84cf5ebde309e68f](https://github.com/Justus42/matmul-rank-n2m/commit/77304460cd5e7ab302c4842d84cf5ebde309e68f), erster Commit auf der ersten Elternlinie von main mit dem [Auftrag](auftrag-codex-astra-a11-a12-f2.md). Die Kennzeichnung am Absatzanfang gilt auch für anschließende Formeln, Listen und Tabellen bis zur nächsten Kennzeichnung.

## 1. Vollständige Liste der übernommenen Eingänge

**Übernommen.** Ich verwende die folgenden allgemeinen Prosa-Eingänge im gemeinsamen bewegten SC/FE-Rahmen für kritische Verfahren der Länge 5m−1. Quellen sind [Restprofile](../char2-allgemein/chatgpt-restprofile-9-11.md) §0 (1),(3) und §2, [AF](../char2-allgemein/chatgpt-a-familie-9-11.md) §§0, 2–3 und für die Parameter bei m=12 [Defektreduktion](../chatgpt-m12-defektreduktion.md) §§2,3,7. Die allgemeinen Rahmenidentitäten aus Restprofile §0, insbesondere die beiden Aussagen über b₀ und q unten, verwende ich auch bei m=12. AF selbst behandelt nur m bis 11.

* Für A gilt g=d=e=s=0, n=v=3, h*=m−8. Mit a₀=1, linken Spalten a,b und rechten Zeilen p,q ist J der Spaltenraum der q-Matrix, dim J=m. Es gilt S=JP₁=K′=ker Γ der Dimension 2m−1, C=K′P₁ der Dimension 3m. Γ ist die Ausgabematrix, P₁ bezeichnet die linearen a-Monomiale.
* Auf dem Kern der Summenabbildung J³→S mit Koeffizienten a ist Θ mit Koeffizienten b injektiv, sein Bild Z liegt auf den linken Rang-zwei-Stellen Ω und schneidet K′ trivial. Auf Y, dem Komplement von Ω, gilt b=b₀a.
* Für die Projektion π modulo C gelten q_Def=dim π(F^Ω) ≤ g+d und dim ker(π b₀|K′)=g+d. Hier bezeichnet b₀ die koordinatenweise Multiplikation.
* Die Rückführung auf binäre Argumente und Vertreter folgt dem [A₁₀-Bericht](codex-astra-a10-f2-aufzaehlung.md) §2. Die [Gegenlesung](antigravity-gegenlesung-farben.md) Teil 2 regt die Synchronisation an, [Opus](opus-gegenlesung-f2-kette.md) Teil 1, 2.6 die lokale Rangsumme. Für die Positivkontrolle übernehme ich die Funktionen bis einschließlich control aus [enumerate_fano.py](codex-astra-a10-f2-aufzaehlung/enumerate_fano.py) und die Eingabefaktoren aus [HK](../../verfahren/3x2x5-r25-hk71.json).

**Hergeleitet.** Weder ein Wert von L noch AF (9),(26), rationale Unabhängigkeit, h_ω≠0 oder ein kleinerer Rangsatz werden im Folgenden benötigt. Der Abstieg betrifft allein binäre Räume. Er setzt keine Profilklassifikation für kleinere m voraus.

## 2. Von den Profilen zu drei unabhängigen Farben

**Hergeleitet.** Es gilt F^Ω⊆C, somit auch b₀(K′∩F^Ω)⊆C und K′∩F^Ω=0. Weil dim Z=3m−(2m−1)=m+1, folgt C=K′⊕Z und Z=F^Ω. Also |Ω|=m+1=9+h* und |Y|=2(2m−1). Für B=K′|Y ist die Einschränkung injektiv und B⊕b₀B=F^Y, denn b₀f|Y∈B für f∈K′ impliziert b₀f∈C und damit f=0.

**Hergeleitet.** In E=A⊗W mit Dimensionen 3 und m sei V der Zeilenspann der z=a⊗q. Die Spalten dieser Matrix spannen K′. Die anderen Koeffizienten des Pfades
\[
 (sa+tb)⊗(sq+tp)=s²z+st(b⊗q+a⊗p)+t²b⊗p
\]
haben Spalten in K′ durch die Brent-Gleichungen (gleiche Diagonalen und verschwindende Nebendiagonalen). Die Koeffizienten sind deshalb feste lineare Bilder von z in V. Die Klassen von b⊗q auf Ω bilden eine Basis von E/V, denn die Paarung mit dem Annullator von V ist genau Θ unter der Identifikation der Eingabespalten mit J.

**Hergeleitet.** Die drei Farben sind die drei ursprünglichen binären Argumente ungleich null. Beim inneren Basiswechsel D werden beide Faktoren mit demselben Argument transformiert, bis auf einen gemeinsamen Skalar, da für die Vertauschungsmatrix J₂ in Charakteristik zwei DJ₂Dᵀ=det(D)J₂ gilt. Äußere Wechsel werden zurückgenommen, ebenso stellenweise gemeinsame Skalare. Auf Ω bezeichnet P den binären linken Wert einer Farbe, R(P) den rechten. Die drei P durchlaufen eine Fano-Gerade bijektiv, R ist linear auf ihr. Für jede binäre Basis P,Q dieser Geraden ist [Q⊗R(P)] dieselbe Klasse, weil die bilineare Abbildung modulo V alternierend ist (alle drei Pfadwerte liegen in V). Gegenüber der bewegten Basis ändert sich nur ein Nichtnullfaktor. V selbst ist über F₂ definiert, da die drei Auswertungen alle Koeffizienten durch Interpolation zurückgeben. Ränge und Direktheit gehen daher auf F₂ zurück.

**Hergeleitet.** Es genügt die globale Farbzerlegung. Die Paare (z,b₀z) auf Y bilden nach der Aussage über B eine Basis von V². Gruppiere die z nach der Farbe c, an der der linke Faktor verschwindet, und nenne ihre Spanne U_c. Bei festem c ist b₀ eindeutig, also sind diese z unabhängig. Für ein transformiertes Argument (s,0) ist die Gruppe leer, da a₀=1. Somit Σ dim U_c=2 dim V. Die Auswertung bei c annulliert U_c, der Dreifachschnitt ist durch Interpolation null. Die drei paarweisen Schnitte sind direkt in Summe (jeder schneidet die Summe der beiden anderen trivial) und haben zusammen mindestens dim V Dimensionen. Sie zerlegen V. Auf dem Schnitt der beiden anderen U ist die verbleibende Auswertung ein festes Vielfaches der Identität, da der Anfangswert z und zwei Nullwerte den Pfad bestimmen. Bei einem nichttrivialen Schnitt kann der Anfangswert nicht an einer dieser Nullstellen liegen. Damit sind insbesondere die drei Spanne der tatsächlichen Ω-Endpunkttensoren nach Farben direkt in Summe.

## 3. Abstieg und mögliche Abhängigkeiten

**Hergeleitet.** Wir widerlegen induktiv für 8≤m≤12 folgende Daten über F₂. V⊆A⊗W hat Kodimension k mit m+1≤k≤13. Es gibt k farbig bijektiv belegte Geraden mit Wiederholung und linearen R wie in §2, alle Endpunkttensoren liegen in V und die k Klassen bilden eine Basis. Die Spanne der Endpunkttensoren je Farbe haben Dimension r_c mit Σr_c≤2m−1. Nur für k=m+1 fordern wir zusätzlich ihre direkte Summe. Die Hilfsfälle k>m+1 fangen einen möglichen zusätzlichen Dimensionsverlust ab.

**Hergeleitet.** Genauer fordern wir für alle Daten
\[
 \sum r_c-\dim\big(\sum_c\operatorname{span}\{P⊗D_{Pc}:P\}\big)≤k-(m+1).
\]
Dies enthält die ursprüngliche Direktheit und gilt am Start. Beim Abstieg sinkt die Rangsumme um mindestens zwei und der Gesamtrang um höchstens t vor Auswahl der Stellen. Die Differenz wächst also um höchstens t−2, genau der Zuwachs der rechten Seite. Weglassen von Stellen kann die Differenz nur senken (Einschränkung der Summenabbildung).

**Hergeleitet.** Sei D_{Pc} der Spann der rechten Endpunkte an P bei c, w_c=dim Σ_P D_{Pc}. Jede Klasse lässt sich bei jeder Farbe darstellen. Daher
\[
 k≤3w_c-r_c,\qquad w_c≤r_c,\qquad r_c≥\lceil k/2\rceil .
\]
Hier folgt w_c≤r_c etwa durch Wahl einer Basis aus Endpunkttensoren und Kontraktion am linken Faktor. Für m=8 sind alle r_c=5 und w_c=5 (oder die Schranken schon unmöglich). Für m=9,10,11,12 ist das Maximum von r_c jeweils 7,7,9,9. Es gilt r_c−w_c≤⌊(2r_c−k)/3⌋, also höchstens eins außer bei m=11, k=12 und r_c=9. Dort ist zwei möglich.

**Hergeleitet.** Liegt u≠0 in zwei D_{Pc}, D_{Qc} derselben Farbe an verschiedenen Punkten, projiziere W modulo u. Für t=dim(V∩(A⊗u)) gilt t=2 oder 3. Das Bild von V hat Kodimension k′=k−3+t, und aus den projizierten Klassen wählen wir eine Basis und behalten nur diese Stellen. Die Rangsumme fällt um mindestens zwei, weil P⊗u und Q⊗u in derselben Farbe liegen. Wenn k′=(m−1)+1, galt zuvor k=m+1 und t=2. Dann liegt der ganze Projektionskern auf V in dieser einen Farbe, also bleibt die Direktheit erhalten. Damit greifen die Induktionsannahmen bei m−1. Bei m=8 ist der Schnitt unmöglich, da w_c=r_c und die rechten Faktoren einer Tensorbasis unabhängig sind (ein reiner Tensor an P kann dann nur Basisglieder an P benutzen, durch Kontraktion mit P annullierenden Formen).

**Hergeleitet.** Es bleiben paarweise triviale Schnitte je Farbe. Setze D_c^+ = Σ_P dim D_{Pc}, e_c=D_c^+−r_c (lokale Hilfszahl unabhängig vom Profilparameter e). Im Kern der Summation der rechten Räume (Dimension D_c^+−w_c) liefert jede Tensorrelation Σ P⊗u_P=0 durch Kontraktion Relationen (f(P)u_P)_P. Um den möglichen Überschuss e_c zu begrenzen, wähle zunächst eine Tensorbasis aus den Endpunkten. Ihre rechten Faktoren haben Relationsraum K der Dimension r_c−w_c. Schreibe einen weiteren Endpunkt P⊗u in dieser Basis. Kontraktion mit P-annullierenden Formen liefert in K einen Raum vom Rang der beteiligten anderen Punkte modulo P. Rang eins würde zwei andere Punkte auf einer Geraden mit P und gleiche nichtverschwindende rechte Teilsummen verlangen, entgegen den trivialen Schnitten. Rang null gibt nur Basisglieder an P. Es bleibt Rang zwei im einzigen Ausnahmefall oben.

**Hergeleitet.** Im Ausnahmefall ist e_c≤1. Fixiere eine Basis von K und betrachte ihre zwei Zeilen als Matrix. Für einen Endpunkt, der eine zusätzliche lokale Richtung an P liefert, bilden die beiden Kontraktionen schon ganz K. Die Nichtnullspalten markieren genau die verwendeten Basisglieder außerhalb P (Koeffizienten über F₂). Zwei markierte Glieder haben genau dann dieselbe Spalte, wenn ihre Punkte modulo P gleich sind. Mindestens eine Spaltenart muss an zwei verschiedenen Punkten vorkommen. Sonst lägen die markierten Glieder an höchstens drei Punkten, und die zwei unabhängigen Relationen unter deren nichtverschwindenden rechten Teilsummen würden bei drei Punkten alle drei Summen gleich machen, bei weniger eine Summe null erzwingen. Beides ist unmöglich. Die Summe der beiden verschiedenen Punkte gleicher Spalte legt also P eindeutig fest. Die Markierung legt zugleich alle Koeffizienten außerhalb P fest. Zwei solche Endpunkte unterscheiden sich damit nur um Basisglieder an P. Das gibt die behauptete Schranke.

## 4. Relationen ohne Bedingung an h

**Hergeleitet.** Sei D=Σ D_c^+, W′ der gesamte rechte Endpunktspann, l=m−dim W′. Die Abbildung von den k Stellen in die äußere direkte Summe der D_{Pc}, welche je Stelle die drei rechten Endpunkte einträgt, habe Kern Λ der Dimension b. Ihre Bilder liegen im Kern der Summation nach W′, da R linear ist. Ferner projiziert V surjektiv auf A⊗(W/W′), da alle Quotientenklassen Vertreter über W′ haben. Folglich
\[
 b≥k-D+m-l,\qquad
 \sum r_c≤2m-1,\qquad
 \dim(V∩(A⊗W′))=3m-k-3l.
\]
Bei k=m+1 gilt durch Direktheit also b≥2+2l−Σe_c. Für k>m+1 nutzen wir die Schranke aus §3 für die Differenz der Ränge.

**Hergeleitet.** Damit gilt immer Σr_c≤2m−1−3l und
\[
 b≥2+(k-m-1)+2l-Σe_c.
\]

**Hergeleitet.** Jede Nichtnullrelation lässt höchstens eine Gerade aus. Summiere dazu die ausgewählten R je Gerade. Eine nichtleere Auswahl auf derselben Geraden hat an jedem ihrer Punkte einen nichtverschwindenden Summenwert, sonst verschwände die Summe der zugehörigen Basisklassen. An jedem Punkt summieren sich die Geradenwerte zu null, sogar getrennt nach Farben vor der Geradensummation. Fehlen zwei Geraden, fehlt am Schnittpunkt auch die dritte. Von den vier übrigen muss dann jede auftreten, denn je zwei schneiden sich an einem Punkt mit nur diesen beiden möglichen Beiträgen. Dort stimmen die Werte überein. Wie in [A₁₀ §4](codex-astra-a10-f2-aufzaehlung.md) verkleben sie zu einem linearen R auf A über die drei unabhängigen Ecken eines Dreiecks. Die vier Geraden überdecken sechs Punkte. Jede skalare Komponente von [v⊗R(v)] ist eine Quadrik und verschwindet dort, also überall (auf den sieben binären Punkten hat jedes quadratische Monom gerade Gewichtssumme). Die alternierende Abbildung [w⊗R(v)] faktorisiert somit über die äußere zweite Potenz. Die vier Normalen summieren sich zu null, also auch die ausgewählten Klassen, ein Widerspruch.

**Hergeleitet und nachgerechnet.** Für einen b′-dimensionalen Teilraum der Relationen mit Einschränkungsrängen s_n je Gerade gilt
\[
 Σ_n(2^{b′-s_n}-1)≤2^{b′}-1,\qquad Σ_n s_n≤k .
\]
Die minimalen Rangsummen für b′=2,3 sind 11,14 (jede Absenkung um eins kostet mindestens eine Auslassung, die Schranke wird mit einfachen Absenkungen erreicht). Damit b≤2. In den Hilfsfällen k>m+1 gilt e_c=0, also b≥3, unmöglich. Für k=m+1 ohne Ausnahme folgt b=2, l=0 und Σr_c=2m−1. Insbesondere erledigt das m=8,9.

**Hergeleitet.** Falls e_c=1 bei m=11, k=12 und r_c=9, ist b≥1. In dieser Farbe haben die zwölf Endpunkte in der äußeren Punktsumme Rang zehn, also nur zwei Kerndimensionen. Jede Nichtnullrelation müsste in dieser Farbe mindestens drei Punkte treffen, weil zwei Punkte höchstens fünf Geraden überdecken. An jedem getroffenen Punkt liefert sie eine eigene lokale Relation mit disjunktem Koordinatenträger. Das ist unmöglich. Damit ist der Induktionsschritt bis auf den folgenden Test vollständig.

## 5. Synchronisierte Farben und Zusammenfassung gleicher Rahmen

**Hergeleitet.** Wähle eine Basis der zwei Relationen und schreibe an jede Stelle ihre Spalte in F₂². Sei B_{Pc} der Spann der Spalten an P bei Farbe c. Die drei Räume an P spannen zusammen F₂², weil keine Nichtnullrelation alle drei Geraden durch P auslässt. Ihre Dimensionen zählen unabhängige lokale Relationen in den jeweiligen Endpunktgruppen. Für die Summe S dieser Dimensionen gilt
\[
 14≤S≤3k-D=3(m+1)-(2m-1)=m+4=12+h^*.
\]
Hier steht h* für die ursprünglichen Profile. Die Budgets sind 14 bei m=10, 15 bei A₁₁ und 16 bei A₁₂. Eine gemeinsame Basiswahl für alle Punkte erzwingt die in der Gegenlesung angeregte Synchronisation.

**Hergeleitet.** Eine Gerade mit einer festen Bijektion ihrer Punkte auf die Farben heiße Rahmen. Seine Spalten liegen im Schnitt der drei zugewiesenen B. Summiere die Dimensionen dieser Schnitte über alle 42 Rahmen zu M. Wir zeigen M≥S−3. Innerhalb jedes Rahmens führen wir invertierbare Zeilenoperationen an der Liste der R aus, mit inverser Transformation der Relationskoeffizienten. Dadurch bleiben die Klassen unabhängig, alle lokalen Spaltenräume unverändert und der Kern wird isomorph transportiert. So viele Stellen wie der Spaltenrang des Rahmens tragen jetzt die gesamten Spalten, alle übrigen haben Nullspalten. Streiche diese übrigen Stellen. Für die verbleibende Anzahl N gilt N≤M. Der Relationskern hat weiter Dimension zwei, da sämtliche Relationen auf den behaltenen Stellen getragen sind und jede neue durch Nullfortsetzung eine alte wäre.

**Hergeleitet.** Nenne die neuen Summen der lokalen rechten Dimensionen D′ und den neuen rechten Gesamtrang w′. Die Endpunkttensoren haben zusammen Rang D′, denn zuvor waren alle lokalen Räume nach Einsetzen des linken Punktes direkt (e_c=0 und Direktheit der Farben), und die neuen sind Teilräume. Die N unabhängigen Klassen haben Vertreter über dem neuen rechten Spann. Wie in §4 und durch lokale Relationen folgt
\[
 N≤3w′-D′,\qquad N-2≤D′-w′,\qquad D′≤3N-S.
\]
Einsetzen ergibt 2N−3≤D′≤3N−S, also N≥S−3. Diese Schranke behandelt auch Nullspalten und beliebige Wiederholungen.

## 6. Endlicher Test und Kontrollen

**Nachgerechnet.** [run.sh](codex-astra-a11-a12-f2/run.sh) führt [test.py](codex-astra-a11-a12-f2/test.py) mit Python 3.10+ und Standardbibliothek aus und erzeugt [run.log](codex-astra-a11-a12-f2/run.log). Ein Block mit Abbruch nach 1700 Sekunden. Zuerst rekonstruiert die Kontrolle aus den HK-Eingaben modulo zwei unter 7776 Neubelegungen genau eine mit Pfadrang höchstens zehn und allen Ausgaben. Zwei Kopien haben Produktrang 50 und Pfadrang 20. Alle 3600 Gleichungen der 30 rekonstruierten Ausgaben stimmen. Diese Kontrolle betrifft die Pfad- und Ergänzungsrechnung. Die zehn Ω-Pfade haben Nullität null.

**Hergeleitet.** Die Punktkosten sind bis auf Reihenfolge genau die unten getesteten Möglichkeiten. GL₃(F₂) bringt einen oder zwei ausgezeichnete Punkte auf 1 bzw. 1,2. Bei Punkt 1 verwerfen wir bis auf den lexikographisch kleinsten Vertreter die Umbenennungen der Farben und der drei Nichtnullspalten (GL₂). Die Masken 0,1,2,4,7 stellen Teilräume durch ihre Nichtnullvektoren dar. Für jede abgeschlossene Gerade berechnet options die sechs Schnitte per bitweisem Und und deren gemeinsamen Spann. Bei Spann null fehlen alle drei Nichtnullrelationen, bei einer Richtung fehlt die Relation mit dieser Richtung als Kern, bei vollem Spann keine zwingend. Zweimaliges Fehlen derselben Relation verwirft den Ast. Dies testet nur notwendige Bedingungen. Die Summe der sechs Schnittränge geht in M ein.

**Nachgerechnet.** Die Zahlen zählen normierte Raumbelegungen nach diesem Auslassungstest. Die Knotenzahlen jeder Tiefe stehen im Laufprotokoll.

| Kosten an sieben Punkten | S | Belegungen | M bei allen Treffern | nötig |
|---|---:|---:|---:|---:|
| siebenmal 2 | 14 | 0 | – | 11 |
| einmal 3, sonst 2 | 15 | 24 | 11 | 12 |
| einmal 4, sonst 2 | 16 | 24 | 11 | 13 |
| zweimal 3, sonst 2 | 16 | 184 | 11 | 13 |

**Hergeleitet.** Damit endet die Induktion zuerst für m=10 mit der ersten Zeile, dann für A₁₁ mit den ersten beiden und für A₁₂ mit allen vier. Die Aussage bleibt bedingt auf §1. Keine Lean-Ausführung und keine Aussage über den Gesamtrang bei m=11 oder 12.
