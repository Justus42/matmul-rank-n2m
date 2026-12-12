Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung von Fable: Umleitungsblöcke, Atome und die Grenze 6e

## 0. Ergebnis und Lesebasis

**übernommen (Quelle)** — Repository `Justus42/matmul-rank-n2m`, `main`, Stand [`d0303f6360f88ac9110a2db7ac719fe8b460716c`](https://github.com/Justus42/matmul-rank-n2m/commit/d0303f6360f88ac9110a2db7ac719fe8b460716c). Der Merge von [PR #1033](https://github.com/Justus42/matmul-rank-n2m/pull/1033) und der Stand von `main` wurden separat abgefragt; beide SHA stimmen überein. Gelesen:

- [claude/fable-umleitung.md, §§1–6](https://github.com/Justus42/matmul-rank-n2m/blob/d0303f6360f88ac9110a2db7ac719fe8b460716c/erkundung/steigung-fuenf/pappus/claude/fable-umleitung.md), einschließlich der Reichweitenhinweise in §8.
- [chatgpt-gegenlesung-fable-e4.md](https://github.com/Justus42/matmul-rank-n2m/blob/d0303f6360f88ac9110a2db7ac719fe8b460716c/erkundung/steigung-fuenf/pappus/chatgpt-gegenlesung-fable-e4.md), insbesondere §§1, 2.3, 4.5.
- [begleitchat-lesenotiz-fable-dichte-bloecke.md, §§20–22](https://github.com/Justus42/matmul-rank-n2m/blob/d0303f6360f88ac9110a2db7ac719fe8b460716c/erkundung/steigung-fuenf/pappus/begleitchat-lesenotiz-fable-dichte-bloecke.md).
- Ergänzend die Rahmenbedingungen B1/B2 aus `claude/fable-dichte-bloecke-codes.md` §2 und Satz 7 aus `claude/fable-dichte.md` §1.

**hergeleitet (Prosa)** — Unabhängige Gegenlesung durch GPT-6.2, ohne numerische Tests, Aufzählungsprogramm oder neue Suche. Die Urteile betreffen die Herleitungen, nicht den Status der Kerne.

| Aussage | Urteil | Erste Lücke bzw. Bedingung |
|---|---|---|
| Satz R′ (§1) | **trägt** | Unabhängigkeit aller Spalten je geometrischer Gerade; Normalen einheitlich normieren. |
| Kriterium T (§1) | **trägt mit Reparatur** | Reduktion auf Zusatzpunkte mit höchstens zwei tatsächlich benutzten Geraden ausdrücklich nennen. |
| Relationencode/B2 (§1) | **trägt mit Reparatur** | Direktheit innerhalb jeder Farbe und Nebenbedingungen eines Blocks ausdrücklich nennen. |
| Koordinatenmodell und B1 (§2) | **trägt mit Reparatur** | Koordinatenforderung nur an Netz-Inzidenzen und Gesamtgeradenräume, nicht an Kreuzpaar-Zusatzpunkten. |
| s = 0 je Atom (§2) | **trägt** | Unter den Voraussetzungen von T. |
| Bilanz je Atom (§2) | **trägt mit Reparatur** | Nichtnegativität der einzelnen Bilanzreste benötigt den vollen Rang des Relationencodes. |
| Abschneidelemma (§2) | **trägt mit Reparatur** | Ausschluss eines abgeschlossenen Fünferträgers ergänzen. |
| Kreuz-/Selbstpaar (§2) | **trägt mit Reparatur** | Als Bauweisen korrekt; als allgemeine Dichotomie für Rang-1-Zusatzpunkte zu eng. |
| Typenliste (§2) | **trägt mit Reparatur** | Kosten 3 sind vor Paarung möglich; Kosten 4 werden durch ein kurzes Inzidenzargument ausgeschlossen; Kosten 5 scheitern an einer ungepaarten Gerade. |
| Datenzuordnung (§3) | **trägt mit Reparatur** | Als Bauweise/Profilvergleich, nicht als Nachweis der Basen jedes gespeicherten Kerns. |
| F40 (§4) | **trägt** | Im einfachen Atommodell; geometrische Daten aus §22 übernommen, Blocknebenbedingungen separat. |
| Flip-Paarung, Bauplan und F108 (§5) | **trägt mit Reparatur** | Eindeutigkeit der Partner und lineare Unabhängigkeit je Gerade ergänzen; endliches Netz erlaubt keinen echten Baumgrenzwert. |
| Exakte Verlustrechnung (§6) | **trägt mit Reparatur** | Die bekannten Defektrelationen müssen nach Kompression als unabhängig ausgewiesen werden. |
| Spannregel in allgemeinem 𝔐 (§6) | **trägt nicht** | Eine weitere Relation in drei Geradenräumen ist nicht automatisch unabhängig von allen bereits bilanzierten Punktrelationen. Wahrheit der allgemeinen Regel bleibt offen. |
| Spannregel in einfachem 𝔎 | **trägt mit Reparatur** | Folgt aus der reparierten Atomschranke, ohne allgemeine Verlustregel. |
| ℓ ≥ 6e in einfachem 𝔎 (§6) | **trägt mit Reparatur** | Vollständiger lokaler Ausschluss von Kosten 0–5; benötigt keine allgemeine Spannregel. |

**hergeleitet (Prosa)** — Hauptbefund: Die Schranke ℓ ≥ 6e lässt sich innerhalb des angegebenen einfachen Koordinatenmodells retten. Der Beweis ist kürzer, wenn man direkt die ausgewählten Netzgeraden eines Atoms zählt, statt alle Fehlpunktmengen oder Paarungsformen vollständig zu klassifizieren. Die alte Additivitätsfrage ist davon logisch getrennt. Für das allgemeine, nicht koordinatenweise zerlegbare Modell ist die punktweise Verlustregel aus Fables §6 weiterhin nicht verfügbar.

## 1. Satz R′ und Kriterium T

### 1.1 Satz R′

**hergeleitet (Prosa) — trägt.** Sei E der Gewichtsraum, a_t die Spalte eines Terms und η_τ eine feste nichtnull Normale der geometrischen Gerade τ. Ist die ursprüngliche Termnormale h_t η_τ mit h_t≠0, absorbiert man den Faktor durch λ′_{t,c}=h_t λ_{t,c}; die Termgleichung wird nur mit einem nichtnull Skalar multipliziert.

Die Schlupfformgleichungen sind

\[
 \sum_{c\in t}\lambda_{t,c}=0,\qquad
 \sum_{t\ni c}\lambda_{t,c}a_t\otimes\eta_{\tau(t)}=0.
\]

Für jede tatsächliche Inzidenz setze w_{c,τ}=Σ_{t∈τ, t∋c} λ_{t,c}a_t. Da sämtliche a_t auf τ unabhängig sind, ist diese lokale Abbildung ein Isomorphismus auf W_{τ,c}. Die zweite Gleichung wird zur Punktgleichung aus R′. Für die erste gilt

\[
 \sum_{c\text{ auf }\tau}w_{c,\tau}
 =\sum_{t\in\tau}a_t\Bigl(\sum_{c\in t}\lambda_{t,c}\Bigr).
\]

Erneut wegen der Geradenunabhängigkeit ist dies genau dann null, wenn jede einzelne Termgleichung gilt. Die lokale Isomorphie liefert auch die eindeutige Rückrichtung. Es ist dabei unwesentlich, wie viele verschiedene Geraden an einem Punkt tatsächlich benutzt werden.

Bei zwei verschiedenen Geraden sind ihre Normalen unabhängig. Bei drei sind sie in der Ebene c^⊥ enthalten, jede zwei sind unabhängig, daher gibt es genau eine Relation mit drei nichtnull Koeffizienten κ_{c,τ}. Das ergibt die R-Form w_{c,τ}=κ_{c,τ}z_c mit z_c∈I_c. Bei mehr Geraden liefert Tensorieren der skalaren Normalenrelationen mit E die behauptete Schnittform. Bei einer einzigen Gerade verschwindet w ebenfalls.

**Reichweite:** R′ benötigt volle Spaltenunabhängigkeit je geometrischer Gerade, nicht bloß das Paarlemma auf einzelnen tatsächlichen Tripeln. Diese Voraussetzung ist in Fables Satz ausdrücklich vorhanden.

### 1.2 Kriterium T

**hergeleitet (Prosa) — trägt mit Reparatur.** Die erste Präzisierung ist der Übergang vom allgemeinen R′ zur Neun-Geraden-Form T. Für T dürfen Zusatzpunkte höchstens zwei tatsächlich benutzte Geraden haben, oder ihr lokaler Schlupfraum muss anderweitig null sein. Andernfalls bleiben zusätzliche Unbekannte aus R′ übrig und T erfasst nicht alle Schlupfformen.

Sei C die 9×9-Matrix mit Einträgen κ_{c,τ}, Zeilen Geraden, Spalten Netzpunkte. Setze U=ker C. Die vorige Gegenlesung §2.3 zeigt dim U=3 unabhängig von der Charakteristik: In der Beschriftung L_{ij}=(A_i,B_j,C_{i+j}) über Z/3Z sind die sechs Zeilen L02,L20,L22,L21,L12,L11 durch nacheinander A0,B0,C1,A2,B2,A1 unabhängig. Andererseits liegen die drei unabhängigen Spalten der skalaren Normalenauswertung im Kern von C^T. Die Normalen spannen den dreidimensionalen Normalenraum, weil nicht alle Netzgeraden durch einen gemeinsamen Punkt gehen. Folglich rank C=6.

R liefert \(\mathcal S=(U\otimes E)\cap\bigoplus_c I_c\). Die natürliche Isomorphie U⊗E≅Hom(U*,E) schickt ein Element auf eine Abbildung T, deren Wert auf dem Koordinatenfunktional u_c die c-Komponente z_c ist. Also ist s=0 genau dann, wenn nur die Nullabbildung die Bedingungen T(u_c)∈I_c erfüllt. Kein weiterer geometrischer Satz ist erforderlich.

Eine zusätzliche zufällige geometrische Inzidenz eines Zusatzpunkts ist unschädlich, solange sie keinen Term beiträgt. Für die Baupläne F27/F40/F108 ist die hier benannte Einschränkung die relevante.

### 1.3 Relationencode und Blockbedingungen

**hergeleitet (Prosa) — trägt mit Reparatur.** Bezeichne G:K^ℓ→E⊗(K³)*, G(e_t)=a_t⊗η_t. Die sternlokalen Relationen bilden Räume Dep_c⊂K^ℓ, mit Träger in den Termen des gefärbten Punkts c. R′ und die ursprünglichen Schlupfformgleichungen identifizieren s mit der Kerndimension der Summenabbildung ⊕_c Dep_c→K^ℓ. Bei B1 gilt dim Dep_c=deg(c)−2k_c.

Die richtige Aussage ist: Im übernommenen Rahmen mit vollem Gewichtsraum und den erforderlichen Blocknebenbedingungen, insbesondere N∩F_t=0 und direkten Farben, bedeutet Nullschlupf bei Nullbilanz, dass G Rang 3e hat und ker G die direkte Summe der lokalen Dep_c ist. Umgekehrt ergeben voller G-Rang und direkte vollständige Sternzerlegung bei B1 die entsprechenden Nullbilanz- und Schlupfbedingungen. Die B2-Form aus `fable-dichte-bloecke-codes.md` §2 ist die passende Formulierung.

Sternräume derselben Farbe haben disjunkte Termträger, daher ist ihre Summe innerhalb dieser Farbe direkt. Mit B1 und dieser Präzisierung ist Fables Drei-Farben-Lesart korrekt. Als nackte Charakterisierung eines tatsächlichen Tensorblocks ohne die Rahmennebenbedingungen wäre sie zu stark. Die Dimensionen ℓ−3e und Σ_c(deg−2k_c) folgen nun direkt.

## 2. Koordinatenmodell, Atombilanz und Abschneidelemma

### 2.1 Präzise Definition und B1

**hergeleitet (Prosa) — trägt mit Reparatur.** Die wörtliche Definition „alle W_{τ,c} sind Koordinatenräume“ darf nicht die tatsächlichen Zusatzpunkte einschließen: Ein Kreuzpaar besitzt dort den Rang-1-Raum ⟨e_x+e_y⟩, der in der Atombasis gerade kein Koordinatenraum ist. Gemeint sein müssen die W_{τ,c} an den neun Netzpunkten und die W_τ auf den neun Geraden. Fordere ferner die Geradenunabhängigkeit und für die hier untersuchte einfache Klasse: Jedes in W_τ vorkommende Atom fehlt an höchstens einer der drei Netz-Inzidenzen von τ.

Diese letzte Bedingung ist Fables Beschreibung „rein oder umgeleitet um c“. Sie stellt insbesondere sicher, dass W_τ=Σ_{c∈τ, Netz}W_{τ,c}. Die Zusatzpunkte dürfen nichtkoordinatenweise Gewichte tragen, haben aber zwei tatsächlich benutzte Geraden und erfüllen B1. Bei Rang 1 ist dort genau ein Term pro benutzter Gerade vorhanden; seine beiden Gewichtsspalten sind proportional.

Für einen Netzpunkt c ist V_c=Σ_{τ∋c}W_{τ,c}. Die lokale B1-Abbildung spaltet bezüglich der Atombasis in skalare Abbildungen. Für jedes vorkommende Atom e_v muss dessen Normalenspann die zweidimensionale Ebene c^⊥ ausfüllen. Das ist genau dann der Fall, wenn v an mindestens zwei der drei Netz-Inzidenzen vorkommt. An einem Fehlpunkt kommt v in keiner vor. Somit ist B1 an Netzpunkten tatsächlich atomweise äquivalent zu „0, 2 oder 3 Inzidenzen, nie 1“. B1 an Zusatzpunkten ist dagegen die separate Paarungsbedingung, nicht atomweise unabhängig.

### 2.2 Entkopplung von s

**hergeleitet (Prosa) — trägt.** In T ist I_c ein Koordinatenraum. Zerlege z_c=Σ_v z_{c,v}e_v. Die Gleichungen C z=0 zerfallen koordinatenweise, und z_{c,v}=0 außerhalb Cov_v. Damit gilt exakt

\[
 \mathcal S=\bigoplus_v\{z\in U:\operatorname{supp}z\subseteq\mathrm{Cov}_v\},\qquad s=\sum_v s_v.
\]

Für einen Block mit s=0 ist deshalb jedes s_v=0. Diese Aussage erfordert keine unabhängigen Termgewichte zwischen den Atomen, nur die Koordinatenstruktur der Inzidenzräume und R/T. Sie bedeutet nicht, dass die ursprünglichen Tensorverfahren eine direkte Summe von Ein-Atom-Verfahren sind.

### 2.3 Atombilanz: die fehlende Rangbegründung

**hergeleitet (Prosa) — trägt mit Reparatur.** Setze p_v=|P_v|, h_v=|Cov_v|, z_v=|Z_v|, d_v=red_v. B1 und die einfache Umleitung liefern zwei Zählungen der sichtbaren Netz-Inzidenzen:

\[
 3p_v-d_v=2(9-z_v)+h_v.
\]

Für die zweite Aussage ist die erste Lücke in Fables Begründung die Behauptung, ein unausgeglichenes Atom erzeuge automatisch Schlupf. Eine reine Dimensionsbilanz ohne Rangargument reicht nicht.

Ersetze diese Zeile durch Folgendes. Die Abbildung G faktorisiert über ⊕_τ W_τ, weil die Spalten auf jeder Gerade eine Basis ihres W_τ bilden. In der Atombasis zerfällt diese neue Darstellung als direkte Summe von

\[
 G_v:K^{P_v}\longrightarrow (K^3)^*,\qquad (b_\tau)\longmapsto\sum_{\tau\in P_v}b_\tau\eta_\tau.
\]

Der volle Rang 3e von G eines Blocks erzwingt rank G_v=3 für jedes v. Für c∈Cov_v ist die skalare Sternrelation κ_{c,τ} auf ihren drei Geraden ein Element von ker G_v. Die Abbildung K^{Cov_v}→ker G_v, welche diese Sternrelationen summiert, hat Kern genau S_v aus §2.2. Bei s_v=0 ist sie injektiv. Also h_v≤p_v−3 für jedes Atom, insbesondere p_v≥3.

Andererseits liefert die Nullbilanz und B1

\[
 \sum_v h_v=\sum_c\dim I_c=3\ell-2D=\ell-3e,
 \qquad \sum_v p_v=\sum_\tau\dim W_\tau=\ell.
\]

Hier verschwinden die lokalen Dep_c an den Zusatzpunkten, wie in R′ gezeigt. Es folgt Σ_v(p_v−3−h_v)=0. Alle Summanden sind nichtnegativ; jeder ist daher null. Das ist die fehlende individuelle Bilanz. Die vollständige Gleichung lautet

\[
 \boxed{h_v=p_v-3,\qquad p_v=\frac{15}{2}-z_v+\frac{d_v}{2}.}
\]

**Wichtig:** Ohne vollen G-Rang oder ohne s=0 und Nullbilanz gilt die Einzelgleichung nicht allgemein. Fables §8 formuliert eine unnötig enge Zusatzannahme (jeder umgeleitete Term bringt genau ein neues Atom). Die Dimensionsrechnung oben zählt die fehlenden Koordinaten in den Inzidenzräumen und benötigt keine Zuordnung einzelner Basisvektoren zu einzelnen Termen. Bei Geradenunabhängigkeit ist die Kodimension W_{τ,c} in W_τ gleich der Zahl der von c weg umgeleiteten Terme auf τ, auch bei gemischten Basisvektoren. Für die Anwendung auf die Baupläne ist die gewählte reine/Kreuzpaar-Basis allerdings eine besonders einfache Realisierung dieser Zählung.

### 2.4 Abschneidelemma

**hergeleitet (Prosa) — trägt mit Reparatur.** Die Geradengleichung hat auf jeder ihrer drei Inzidenzen einen nichtnull Koeffizienten. Eine Gerade mit genau einem Trägerpunkt erzwingt dort die Nullkomponente. Daher muss der exakte Träger einer nichtnull skalaren Spannung abgeschlossen sein: keine Gerade mit genau einem Trägerpunkt.

Die Behauptung Mindestgröße sechs ist korrekt, die verkürzte Inzidenzzählung in Fables Text braucht aber den Fünferfall. Für einen nichtleeren abgeschlossenen Träger S muss jeder Punkt p∈S auf seinen drei Netzgeraden je mindestens einen anderen Trägerpunkt treffen. Diese drei anderen Punkte sind verschieden und von anderen Farben. Schreibe n=|S| und n_X für die Besetzung einer Farbe X. Sobald n_X>0, gilt n−n_X≥3.

Für n≤3 ist das unmöglich. Für n=4 wären alle n_X≤1, ebenfalls unmöglich. Für n=5 ist jede Farbzahl höchstens 2, also ist die einzige Verteilung (2,2,1) bis auf Permutation. Ein Punkt einer doppelt besetzten Farbe hat genau drei Trägerpunkte anderer Farben. Diese müssen auf seinen drei Geraden getrennt liegen; somit kann keine Gerade mit drei Trägerpunkten einen solchen Punkt enthalten. Der einzige Punkt der dritten Farbe trifft jedoch alle vier übrigen Trägerpunkte auf seinen drei Geraden, sodass mindestens eine Gerade drei Trägerpunkte enthält. Widerspruch.

Also |S|≥6. Ist |Cov_v|≤5, dann s_v=0. Aus der Einzelbilanz folgt das für p_v≤8. Das Argument benutzt nur die Inzidenzen des L9-Netzes, nicht konkrete Koeffizienten außer κ≠0.

### 2.5 Was die Rang-1-Paarung wirklich erzwingt

**hergeleitet (Prosa) — trägt mit Reparatur.** Zusatzpunkte liegen im einfachen Modell an zwei verschiedenen Netzgeraden ohne gemeinsamen Netzpunkt. Die neun Geraden besitzen drei Klassen aus je drei paarweise netzdisjunkten Geraden. Diese Klassen entstehen kombinatorisch; für L_{ij}=(A_i,B_j,C_{i+j}) sind sie j−i konstant modulo 3.

B1 am Zusatzpunkt vom Rang 1 erzwingt je einen Term auf beiden Geraden und dieselbe Gewichtsrichtung bis auf Skalierung. Ein Kreuzpaar e_x+e_y bzw. Selbstpaar e_v ist damit eine gültige Bauweise. Aber der Schluss „Es gibt zwei Arten“ ist nicht allgemein aus Rang 1 ableitbar: Eine gemeinsame Gewichtsrichtung kann mehr Koordinaten enthalten (etwa zusätzlich eine auf beiden Geraden vorhandene reine Richtung). Koordinatenspanne der W_{τ,c} verbieten solche gemischten Spalten nicht. Die Unabhängigkeit je Gerade kontrolliert die gesamte Basis und nicht die Zahl nichtnull Koordinaten jeder einzelnen Spalte.

Für die Atomschranke genügt eine schwächere, tatsächlich notwendige Regel:

> Paarungsnotwendigkeit P: Ist eine Richtung v auf einer ausgewählten Gerade τ∈P_v an einem Netzpunkt c unsichtbar (präzise: e_v∈W_τ\W_{τ,c}), so gibt es eine weitere, zu τ netzdisjunkte Gerade τ′∈P_v.

Denn eine Spalte auf τ muss eine von null verschiedene v-Koordinate besitzen. Alle Spalten durch c haben dort Koordinate null. Eine solche Spalte läuft also über einen Zusatzpunkt der Farbe von c. Wegen B1 und Rang 1 gibt es auf der zweiten Gerade eine proportionale Spalte, ebenfalls mit nichtnull v-Koordinate. Da W_{τ′} ein Koordinatenraum ist, liegt e_v in W_{τ′}. Diese Notwendigkeit gilt selbst dann, wenn mehrere Richtungen in einem Kreuzgewicht gemischt sind. Für den Beweis unten ist keine vollständige Klassifikation der möglichen Paare erforderlich.

**Präzisierung:** „Eine Umleitung je Atom und Gerade“ heißt im Folgenden höchstens eine fehlende Netz-Inzidenz pro ausgewählter Atomgerade. Die Baupläne verwenden sogar nur eine umgeleitete Farbe je Term. Falls ein anderes Modell zwei fehlende Inzidenzen eines Atoms auf derselben Gerade erlaubt, ist die folgende Schranke nicht abgedeckt.

## 3. Typenliste und lückenloser Ausschluss der Kosten unter 6

### 3.1 Methode

**hergeleitet (Prosa)** — Dies ist eine lokale Reparatur von Fables §2 und §6, kein Suchlauf. Fixiere ein Atom v, schreibe p=|P_v|, h=|Cov_v|=p−3. Die ausgewählten Geraden sind P_v. Für einen Netzpunkt c bezeichne n(c) die Zahl dieser Geraden durch c, unabhängig davon, ob v an c tatsächlich sichtbar ist.

- n(c)=0: c ist ein Fehlpunkt.
- n(c)=1: B1 erzwingt, dass v an der einzigen ausgewählten Inzidenz fehlt; sie ist eine erzwungene Umleitung.
- n(c)=2: Entweder sind beide Inzidenzen sichtbar, oder beide fehlen.
- n(c)=3: Bei c∈Cov_v sind alle sichtbar; sonst sind zwei oder keine sichtbar.

Jede ausgewählte Gerade kann höchstens eine fehlende Inzidenz tragen. Insbesondere gibt es insgesamt höchstens p Punkte mit n(c)=1. Jeder Cov-Punkt benötigt sein vollständiges Dreierbüschel in P_v. Ferner muss eine Gerade mit erzwungener Umleitung nach P einen ausgewählten netzdisjunkten Partner besitzen.

Diese drei Aussagen reichen zum vollständigen Ausschluss von p<6. Die Typen niedriger Kosten werden im Folgenden nach ausgewählten Geraden klassifiziert, nicht nach hypothetischen Zusatzpunktkoordinaten.

### 3.2 Kosten 0, 1, 2 und 3

**hergeleitet (Prosa)** — p≤2 ist wegen h=p−3≥0 unmöglich (auch der volle Rang von G_v würde fehlen).

Für p=3 muss h=0 sein. Sei a die Zahl der Schnittpaare der drei ausgewählten Geraden an Netzpunkten. Ein Schnittpaar verbraucht zwei Inzidenzen, sofern am Schnittpunkt keine dritte Gerade hinzutritt. Allgemein, mit N_i=#{c:n(c)=i}, gilt N_1+2N_2+3N_3=9 und a=N_2+3N_3. Also N_1=9−2a+3N_3. Für a≤2 folgt N_1≥5>3. Bei drei konkurrenten Geraden ist N_3=1 und N_1=6>3. Übrig bleiben genau drei paarweise an verschiedenen Netzpunkten schneidende Geraden, also ein Dreieck von Geraden. Dann N_1=3, und jede der drei Geraden hat genau eine erzwungene Umleitung.

**Erste konkrete Lücke der Typenliste:** Dieser Kosten-3-Typ existiert als lokale, ausgeglichene Atombesetzung. Beispielsweise wähle L00,L01,L10 in der Beschriftung L_{ij}=(A_i,B_j,C_{i+j}), und leite jeweils um C0,B1,A1 um. Sichtbar sind A0,B0,C1 mit je zwei Inzidenzen; alle anderen sechs Punkte sind Fehlpunkte. Damit h=0, p=3, d=3, z=6; 3=15/2−6+3/2. Die drei Normalen sind unabhängig (die drei Geraden sind nicht konkurrent), also liegt auch das benötigte skalare Rangargument vor. Die lokalen Netzbedingungen und s_v=0 schließen diesen Typ nicht aus.

Er ist jedoch nicht realisierbar: Jede seiner drei ausgewählten Geraden braucht einen netzdisjunkten Partner mit demselben Atom, aber alle drei ausgewählten Geraden schneiden einander an Netzpunkten. Regel P widerspricht dem. Hier, nicht in der bloßen Bilanz, endet der Kosten-3-Fall.

### 3.3 Kosten 4

**hergeleitet (Prosa) — trägt mit Reparatur.** p=4 erzwingt h=1. Das vollständige Dreierbüschel an einem Cov-Punkt c ist ausgewählt. Die vierte Gerade τ liegt nicht durch c. Sie schneidet genau zwei der drei Büschelgeraden an Netzpunkten, und ist zur dritten netzdisjunkt. Begründung: τ besitzt einen Netzpunkt derselben Farbe wie c und je einen der zwei anderen Farben. Diese zwei anderen Netzpunkte bestimmen je eine andere Gerade durch c. Sie können nicht auf derselben Büschelgerade liegen, da sonst diese mit τ identisch wäre.

In der Vereinigung liegen deshalb ein Punkt mit n=3 und zwei Punkte mit n=2; von insgesamt zwölf Inzidenzen bleiben 12−3−4=5 Punkte mit n=1. Alle fünf Inzidenzen erfordern eine Umleitung, aber vier Geraden erlauben nur vier. Widerspruch.

Das liefert die fehlende Herleitung zu Fables Satz „Kosten 4 gibt es nicht“. Es wird hier noch keine Paarung benötigt, und auch optionale Umleitungen an Punkten mit n≥2 können den Widerspruch nicht beseitigen.

### 3.4 Kosten 5

**hergeleitet (Prosa) — trägt mit Reparatur.** p=5 erzwingt h=2. Die beiden Cov-Punkte müssen verschiedene Farben haben; gleichfarbige Punkte besitzen disjunkte Dreierbüschel und würden sechs ausgewählte Geraden benötigen. Bei zwei verschiedenfarbigen Punkten c,d ist die Vereinigung ihrer Büschel genau fünf Geraden, also bereits P_v. Nenne τ0 ihre gemeinsame Gerade. Deren dritter Netzpunkt f besitzt n(f)=1: Die beiden anderen Geraden durch f können weder durch c noch durch d gehen.

B1 erzwingt damit eine Umleitung von v auf τ0 um f. Aber jede andere ausgewählte Gerade schneidet τ0 in c oder d. Insbesondere hat τ0 keinen ausgewählten netzdisjunkten Partner. Regel P schließt diesen Fall vollständig aus. Es ist nicht erforderlich, für alle fünf Umleitungen Partner zu suchen.

Das lokale Profil stimmt mit Fables Fünferatom überein: Bei Umbenennung der Farben sei c=A0,d=B0,f=C0. Die Vereinigung der Büschel enthält zusätzlich zu c,d zwei Punkte mit n=2 (die übrigen C-Punkte), und fünf Punkte mit n=1. Alle fünf Geraden haben eine erzwungene Umleitung; es gibt keine freie weitere. Die Fehlpunkte sind f und die vier übrigen A-/B-Punkte, also die zwei anderen Netzgeraden durch f. Diese Beschreibung ist bis auf Netzautomorphismen eindeutig, denn verschiedenfarbige Punktpaare sind unter Farbpermutationen und Indexverschiebungen transitiv. In Fables Bezeichnung ist f die A-Ecke der gemeinsamen Gerade. Seine entscheidende nicht paarbare Umleitung ist somit korrekt identifiziert.

### 3.5 Kosten 6 und 7: Reichweite der Liste

**hergeleitet (Prosa)** — Bei p=6,h=3 müssen die drei Cov-Punkte verschiedene Farben haben und nicht auf einer Netzgerade liegen. Zwei gleichfarbige Cov-Punkte benötigen bereits sechs Geraden; jedes dritte Cov-Büschel würde mindestens eine zusätzliche benötigen. Drei verschiedenfarbige kollineare Cov-Punkte benötigen sieben Geraden. Drei verschiedenfarbige nichtkollineare Cov-Punkte benötigen genau sechs (drei Büschel, drei verschiedene paarweise gemeinsame Geraden). Damit ist P_v vollständig durch die drei Cov-Punkte bestimmt.

Bis auf Netzautomorphismus kann man Cov={A0,B0,C1} wählen. (Indexverschiebung macht die ersten zwei Indizes null; Negation vertauscht die beiden möglichen nichtnull C-Indizes.) Das gewählte P_v ist {L00,L01,L02,L10,L20,L22}. Es gibt genau drei n=1-Punkte A1,B1,C0 und drei n=2-Punkte A2,B2,C2. Die drei n=1-Punkte erzwingen Umleitungen auf L10,L01,L00. Die drei n=2-Punkte liegen paarweise auf einer der drei noch sauberen Geraden L02,L20,L22. Man kann keinen oder genau einen dieser drei n=2-Punkte zusätzlich vollständig umgehen; zwei davon würden eine gemeinsame Gerade zweimal umgehen. Die Cov-Punkte selbst bleiben vollständig sichtbar.

Daraus folgen genau die lokalen Typen mit (z,d)=(3,3) und (4,5). Im ersten Fall sind die Fehlpunkte ein verschiedenfarbiges nichtkollineares Dreieck; im zweiten kommt ein weiterer Punkt hinzu. Das sind Fables Dreiecks- und Viereratom. Dies ist eine vollständige Klassifikation der **lokalen** Kosten-6-Masken unter den einfachen Umleitungen, keine Behauptung, jedes Viereratom sei paarbar.

Für p=7,h=4 liefert die Tabelle sinnvolle Beispiele, aber sie ist als Liste aller lokal ausgeglichenen Masken nicht vollständig. Die vier Cov-Punkte müssen das Farbprofil (2,1,1) ohne kollineares Teiltripel besitzen: (3,1,0) benötigt neun Geraden, (2,2,0) acht; (2,1,1) benötigt mindestens sieben, bei kollinearem Teiltripel acht. Beispiel Cov={A0,A1,B0,C2}: P_v sind die sechs Geraden durch A0,A1 und L20. A2 hat n=1, die Punkte B1,B2,C0,C1 haben n=2. Neben der erzwungenen Umleitung auf L20 kann man beide B-Punkte B1,B2 vollständig umgehen: ihre je zwei ausgewählten Geraden sind disjunkt als Termgeradenmengen. Das gibt z=3,d=5,p=7,h=4 und genügt B1 und der Einzelbilanz, kommt aber in der Tabelle der Punkt-/Kantenatome nicht vor. Ob diese lokale Maske in einem weiter gefassten Paarungsmodell realisiert werden kann, wird hier nicht behauptet und nicht gesucht. Die vollständige Klassifikation realisierbarer Kosten-7-Atome ist für die Grenze 6e entbehrlich.

**Urteil zur Typenliste:** trägt mit Reparatur als Liste der für die untere Grenze entscheidenden Typen, nach Ergänzung von p=3 und dem Ausschluss von p=4; nicht als erschöpfende Liste sämtlicher vor Paarung lokal zulässiger Atommasken. Die ursprüngliche Fünferatom-Aussage lässt sich mit dem obigen kurzen Büschelargument sichern.

### 3.6 Schluss für die Breite

**hergeleitet (Prosa) — trägt mit Reparatur.** Für jedes Atom eines tatsächlichen Blocks in dem einfachen Modell gelten h=p−3, B1, die Ein-Umleitungs-Bedingung und P. Die §§3.2–3.4 schließen p≤5 aus. Daher p_v≥6 für jedes v und

\[
 \boxed{\ell=\sum_v p_v\ge 6e.}
\]

Die Reparatur ist unabhängig von der allgemeinen Spannregel in Fables §6 und unabhängig von einer erschöpfenden Paarungsmusterliste. Sie ist rein kombinatorisch und linear-algebraisch; kein Test T-3 und keine Suche werden benötigt. Rang 1 ist eine hinreichende Voraussetzung für P im betrachteten Modell. Die Argumentation könnte auch bei höheren Zusatzpunkträngen gelten, sofern P und die übrigen Bedingungen separat sichergestellt sind; eine solche Erweiterung wird hier nicht beansprucht.

## 4. F27 und F40 (§§3–4 von Fable)

**übernommen (Quelle)** — Die Lesenotiz §§20–22 dokumentiert F27 mit exakten Zertifikaten in mehreren Charakteristiken und die rechnerische Kernprüfung von F40/F108 über GF(11). Ich habe weder die JSON-Dateien eingelesen noch die Ränge oder Brent-Identitäten in diesem Auftrag neu berechnet.

**hergeleitet (Prosa) — trägt mit Reparatur (§3).** Die Zerlegung S+S des 64er und T+3S von F27 ist als Atom-Bauform konsistent. Die Aussage über einen konkreten gespeicherten Kern verlangt zusätzlich die Identifikation seiner Geradenräume in einer gemeinsamen Atombasis. Fable selbst gibt an, die Punktkoordinaten des 64ers nicht vollständig zugeordnet zu haben. Die vier auftretenden Gewichtsrichtungen schließen die Koordinatenstruktur der **Räume** nicht aus; ein voller Raum kann durch eine andere Basis erzeugt sein. Die Datenzuordnung ist daher kein allgemeiner Zerlegungssatz. Für F27 ergibt die Atombilanz 6+3·7=27, und die jeweiligen Cov-Größen sind 3 bzw. 4, also s_v=0 nach §2.4.

Der Ausschluss eines reinen **Koordinaten**-Nullbilanzblocks folgt sofort: d_v=0 würde p_v=15/2−z_v erzwingen, unmöglich ganzzahlig. Das lässt sich ohne Nachweis der gemeinsamen Atombasis nicht auf einen beliebigen reinen Kern (etwa den als 234 bezeichneten Kandidaten) übertragen. Die Bemerkungen zu T14 und zum Zeugen C sind erklärende Hypothesen, keine zusätzlich hergeleiteten Ausschlüsse; sie werden nicht weiterverfolgt.

**hergeleitet (Prosa) — trägt (§4).** F40 ist eine konkrete Instanz des Bauplans: zwei Dreiecksatome, die sich in Farbe A gegenseitig bedienen, plus vier Punktatome für die übrigen vier Umleitungen. Auf jeder Gerade stehen reine Basisvektoren und für jede neue, umgeleitete Richtung ein Vektor e_x+e_y, dessen y-Richtung auf derselben Gerade rein vorhanden ist. Auch auf den Geraden mit zwei Umleitungen sind die beiden neuen Koordinaten verschieden. Damit bilden die Spalten eine Basis des jeweiligen Koordinatenraums und die behaupteten W_{τ,c} werden erzeugt: Bei Wegfall einer umgeleiteten Spalte fehlt genau ihre neue Koordinate, alle übrigen Spalten behalten diese Koordinate null. B1 an Netzpunkten folgt aus den Atomtypen; an jedem der fünf Zusatzpunkte gibt es zwei proportionale Spalten auf verschiedenen Geraden. Aus der Tabelle folgen h=3 für die zwei T und h=4 für die vier S, mithin Σh=22=40−18 und s=0. Die Rangsumme der Netzpunkte ist 44, die der Zusatzpunkte 5, also D=49. Dies sichert die algebraischen Nullschlupf- und Bilanzbedingungen, unter den geometrischen Voraussetzungen der Tabelle.

**übernommen (Quelle)** — Der Begleitchat hat in §22 die beiden zusätzlich fraglichen Punktkoordinaten, die Kollinearitäten und die Nichtkonkurrenz in den Klassen nachgerechnet und meldet ℓ=40,e=6,D=49,σ_f=0,B1 an allen Punkten,rank N=43,m=37,dim W=71,dim U=111,x=0. Das ist eine unabhängige rechnerische Bestätigung des Kerns, keine neu ausgeführte Rechnung dieser Gegenlesung. Fables Folgerung 182=5·37−3 ist innerhalb des übernommenen Blockrahmens richtig. Die Lieferung und Kontrolle eines expliziten Tensorzertifikats ist ein separater Auftrag.

## 5. Flip-Paarung und F108 (§5 von Fable)

### 5.1 Eindeutigkeit des Flips

**hergeleitet (Prosa) — trägt mit Reparatur.** Ein Dreiecksatom T hat als Fehlmenge ein nichtkollineares Tripel verschiedener Farben Z={a,b,c}. Die drei Geraden, die jeweils zwei Fehlpunkte verbinden, sind nicht ausgewählt. Die drei Geraden mit genau einem Fehlpunkt sind ausgewählt und werden dort umgeleitet; die drei Geraden ohne Fehlpunkt sind rein. Dies folgt auch aus der lokalen Kosten-6-Klassifikation §3.5.

Betrachte den A-Flip, die übrigen Farben seien B,C. Die eindeutige A-Umleitungsgerade τ ist durch a bestimmt, enthält weder b noch c. Die Gerade υ durch b,c ist netzdisjunkt zu τ: Sie kann weder a noch einen anderen Punkt von τ enthalten (der A-Punkt von υ ist wegen Nichtkollinearität nicht a, B/C unterscheiden sich ebenfalls). In der Klasse aus drei netzdisjunkten Geraden ist υ die nicht ausgewählte Gerade und die dritte Gerade τ′ rein für T. Nur τ′ ist also ein möglicher ausgewählter Partner für eine A-Umleitung auf τ.

Für ein weiteres Dreiecksatom T′, das auf τ′ um A umleitet und auf τ rein ist, muss der A-Fehlpunkt die A-Ecke von τ′ sein. Seine B- und C-Fehlpunkte können weder auf τ noch auf τ′ liegen, sonst wäre eine der beiden Inzidenzen nicht wie gefordert rein bzw. nur in A umgeleitet. Sie müssen folglich die B-/C-Ecken von υ sein, also b,c. Umgekehrt ist diese Wahl nichtkollinear und besitzt genau die geforderte reine/umgeleitete Lage. Das liefert die behauptete notwendige und hinreichende Kreuzpaarbedingung **für die kanonischen Dreiecksatome und Kreuzgewichte**.

Der Beweis gilt farbsymmetrisch. Je T gibt es genau einen Flip jeder Farbe, und zwei verschiedene T können nicht in zwei Farben Flip-Partner sein, weil ihre Fehltripel dann identisch sein müssten. Es gibt 3³−9=18 nichtkollineare verschiedenfarbige Fehltripel und deshalb 18·3/2=27 Flip-Kanten. Umgekehrt bestimmt jedes Paar netzdisjunkter Geraden und eine Farbe genau das oben beschriebene Paar von Fehltripeln (die zwei übrigen Fehlpunkte liegen auf der dritten Klassengerade). Damit besteht eine Bijektion zu den 3·3·3=27 gefärbten Klassenschnittplätzen. Bei geometrisch nichtkonkurrenten Klassen liegen die drei Schnittpunkte einer Klasse verschieden; die Bauform setzt auch voraus, dass die benutzten gefärbten Zusatzpunkte und Termtripel zulässig sind. Eine bloße zusätzliche geometrische Inzidenz ohne Termbeitrag stört R nicht.

### 5.2 Beliebige Teilmenge der 18 Dreiecke

**hergeleitet (Prosa) — trägt mit Reparatur.** Wähle eine Teilmenge der 18 T, und verwende alle innerhalb der Teilmenge liegenden Flip-Kanten. Für jede nicht intern bediente Umleitung füge ein eigenes Punktatom S hinzu: Auf der reinen Partnergerade τ′ von T fehlt dessen gleichfarbige Netzecke für S; wähle τ′ als einzige Umleitungsgerade von S. Auf den sechs Geraden außerhalb des Büschels dieses Fehlpunkts ist S rein, insbesondere auf τ. Auf τ und τ′ benutze jeweils dasselbe Kreuzgewicht der beiden Atome. Damit bedient das S genau eine freie Umleitung.

Keine zwei dieser Operationen verlangen denselben gefärbten Zusatzpunkt mit unterschiedlichen Paarungen: Die Bijektion der Flip-Kanten zu den gefärbten Klassenschnittplätzen aus §5.1 ist der entscheidende Schritt. Ein Platz ist entweder ein interner Flip oder eine einzelne offene Halbkante der gewählten Teilmenge, nicht beides.

Wesentliche Basisprüfung: Auf jeder Gerade ist jede umgeleitete Richtung verschieden, und jede als zweite Komponente eines Kreuzgewichts verwendete Richtung ist dort rein vorhanden. Die Spalten sind daher nach Anordnung der reinen vor den umgeleiteten Richtungen eine Dreiecksbasis mit nichtnull Diagonale. Sie bilden den ganzen gewünschten Koordinatenraum W_τ. Beim Entfernen der Spalten einer umgeleiteten Farbe verschwinden genau die betreffenden neuen Koordinaten; die übrigen Spalten spannen die übrigen Koordinaten. Somit sind die Netz-Inzidenzräume wirklich koordinatenweise wie geplant. Jeder Zusatzpunkt hat zwei proportionale Spalten. B1, s=0 und die Nullbilanz folgen aus den lokalen Atomprofilen.

Seien n_T die Zahl gewählter T und f die Zahl interner Flip-Kanten (Fables E, nicht mit dem Gewichtsraum verwechseln). Der Graph ist kubisch, also gibt es 3n_T−2f freie Halbkanten. Deshalb

\[
 n_S=3n_T-2f,\quad e=n_T+n_S,\quad \ell=6n_T+7n_S.
\]

Jeder Zusatzpunkt liefert genau zwei Umleitungen und hat Rang 1. Damit gilt 2K_add=3n_T+n_S, e ist gerade, und die Netz-Inzidenzbilanz ergibt D=ℓ+3e/2. Alternativ folgt diese aus der Summe der Einzelbilanzen und B1. Die rechnerische Konsequenz für m und r ist die im Rahmen verwendete m=ℓ−e/2, r=5ℓ−3e.

**Erste zusätzliche Reichweitenlücke in der Tabelle:** Bei einem induzierten Baum mit n Dreiecken gilt f=n−1, damit e=2n+2, ℓ=13n+14, wie angegeben. Die Grenzwerte 6,5 und 59/12 für n→∞ sind aber keine aus diesem Netz realisierbare asymptotische Baumfamilie: Der Flip-Graph besitzt nur 18 Knoten. Mehrere Kopien eines festen Baums haben dieselbe endliche Dichte, nicht dessen formalen n→∞-Grenzwert. Ebenso darf man zusätzliche freie Halbkanten nicht willkürlich am selben gefärbten Schnittplatz mit unabhängigem Rang-1-Gewicht bedienen. Das korrigiert nur die Baum-Grenzwertinterpretation; F40 und F108 bleiben unberührt.

### 5.3 F108

**hergeleitet (Prosa) — trägt mit Reparatur.** Für die volle Menge aller 18 Dreiecke ist jeder Flip intern, n_S=0, e=18, ℓ=108. Fixiere einen Netzpunkt, z. B. A0. Unter den neun möglichen B/C-Paaren führen drei zu kollinearen Tripeln; genau sechs Fehltripel enthalten A0. Also besitzt jeder Netzpunkt Rang 18−6=12. Jeder T trägt drei reine und drei umgeleitete Geraden; die Netzautomorphismen wirken transitiv auf Geraden (unabhängige Verschiebung der A/B-Indizes, passende Verschiebung der C-Indizes). Folglich entfallen je sechs reine und sechs umgeleitete Richtungen auf jede Gerade. Die Basisprüfung aus §5.2 gilt für alle 27 Flips gleichzeitig, nicht nur für eine exemplarische Gerade.

Alle 27 gefärbten Zusatzpunkte haben Rang 1. Damit D=9·12+27=135=108+3·18/2. Jedes Atom besitzt h=3, also s_v=0 nach dem Abschneidelemma; somit s=0 und x=s−σ_f=0. Die linearen Kernbedingungen tragen unter den angegebenen Geometrie- und Rahmenvoraussetzungen. Insbesondere ist für die abstrakte Flip-Bauform keine Prüfung von 27 Einzelpaaren mehr nötig.

**übernommen (Quelle)** — §22 des Begleitchats meldet für F108 über GF(11) B1 an allen Punkten, σ_f=0,rank N=117,m=99,dim W=189,dim U=297,x=0, sowie die erforderlichen Kollinearitäten und Nichtkonkurrenz. Dort liegt nur der Kern vor, kein abschließend in dieser Notiz geprüftes 486-Produkte-Tensorzertifikat. Die Umrechnung r=486=5·99−9 bzw. r/m=54/11 stimmt; innerhalb des einfachen Atommodells erreicht dieser Kern ℓ/e=6. Die Existenz und Prüfung des expliziten Verfahrens wird durch die vorliegende Gegenlesung nicht ersetzt.

## 6. Exakte Verlustrechnung und Spannregel (§6 von Fable)

### 6.1 Voraussetzungen und exakte Dimensionsformel

**hergeleitet (Prosa) — trägt mit Reparatur.** Hier sind zunächst keine Koordinatenräume vorausgesetzt. Es gelten R/T (insbesondere zwei benutzte Geraden je Zusatzpunkt), B1, s=σ_f=0, voller G-Rang und Geradenunabhängigkeit. Außerdem soll jeder Term mindestens eine ursprüngliche Netzecke besitzen, damit W_τ=Σ_{c∈τ, Netz}W_{τ,c}; dies gilt im einfachen Umleitungsmodell. Schreibe X_c=V_c^⊥ und κ_c=dim X_c für die Netzpunktdefekte (nicht mit den Koeffizienten κ_{c,τ} verwechseln), K_add für die Rangsumme der Zusatzpunkte.

Aus §1.2 ist U=ker C dreidimensional. Die Geradentripel der Koordinatenfunktionale u_c∈U* erfüllen die Relation mit Koeffizienten κ_{c,τ}. Für die genaue Dimensionsrechnung fehlt bei Fable ein Nachweis, dass ihr Spann L_τ genau zweidimensional ist, nicht nur höchstens zweidimensional.

Eine kurze lokale Ergänzung: Die Einschränkung von U auf die drei Punkte einer beliebigen Gerade hat Kern höchstens eindimensional. Nach Netzautomorphismus sei die Gerade L00. Eine skalare Spannung, die auf A0,B0,C0 verschwindet, erfüllt auf den sechs Geraden, die L00 an Netzpunkten schneiden, je eine Gleichung zwischen den beiden verbleibenden Punkten. Die sechs Paarungen bilden den Zyklus B1−C1−A1−B2−C2−A2−B1. Wegen der nichtnull Koeffizienten bestimmt ein einziger Wert alle sechs. Die beiden übrigen Geradengleichungen können die Dimension nur weiter senken. Damit ist der Rang der Einschränkung mindestens zwei, wegen der Geradenrelation genau zwei. Weil sämtliche drei Koeffizienten der einzigen Relation nichtnull sind, sind je zwei der u_c einer Gerade unabhängig.

Definiere wie Fable

\[
 R_\tau=\sum_{c\in\tau} u_c\otimes W_{\tau,c}^\perp\subseteq U^*\otimes E^*.
\]

Dann ist s=3e−dim Σ_τ R_τ, da dieser Spann genau der Annihilatorraum der Bedingungen in T ist. Die Abbildung aus der direkten Summe der drei W_{τ,c}^⊥ in R_τ hat Kern

\[
 \{(\kappa_{c,\tau}\xi)_{c\in\tau}:\xi\in\bigcap_{c\in\tau}W_{\tau,c}^\perp=W_\tau^\perp\}.
\]

Daraus folgt exakt

\[
 \dim R_\tau=2e-\sum_{c\in\tau}\dim W_{\tau,c}+\dim W_\tau.
\]

Wegen Geradenunabhängigkeit ist Σ dim W_τ=ℓ. Die Summe aller Netz-Inzidenzdimensionen ist die Zahl der ursprünglichen, nicht umgeleiteten Termecken, also 3ℓ−2K_add: An jedem Zwei-Geraden-Zusatzpunkt gilt Grad=2·Rang durch B1 und Spaltenunabhängigkeit. Folglich

\[
 \sum_\tau\dim R_\tau=18e-2\ell+2K_{\rm add}.
\]

Andererseits lautet die bereits gesicherte Buchhaltung Σ κ_c=15e/2−ℓ+K_add (Nullbilanz). Einsetzen ergibt genau Fables Formel Σ dim R_τ=3e+2Σ κ_c. Bis hierher gibt es keine angenommene Additivität von Schnittverlusten. Ohne die Voraussetzung W_τ=Σ W_{τ,c} oder bei mehr als zwei benutzten Zusatzpunktgeraden ändern sich die Zwischenterme; dann ist diese exakte Formel nicht unverändert verfügbar.

### 6.2 Was sich an der alten Additivitätslücke wirklich reparieren lässt

**hergeleitet (Prosa) — trägt mit Reparatur.** Die nächste Stelle bei Fable ist „Jede Defektrichtung an c liegt in allen drei R_τ durch c und kostet genau 2.“ Präzise muss zwischen einzelnen Kopien, ihrer gemeinsamen Richtung und der Summe über verschiedene Punkte unterschieden werden. Folgende Inzidenzrechnung sichert die bekannte Gesamtzahl tatsächlich, unter dem vollen G-Rang.

Sei H^*=⊕_{(c,τ), Netz} W_{τ,c}^⊥. Bezeichne mit A den Kern der Kompression H^*→⊕_τ R_τ. Nach §6.1 besteht A aus den Familien (κ_{c,τ} ξ_τ) mit ξ_τ∈W_τ^⊥. Bezeichne mit B den punktweisen Defektraum

\[
 B=\bigoplus_c\{(b_{c,\tau})_{\tau\ni c}: b_{c,\tau}\in X_c,\ \sum_{\tau\ni c}b_{c,\tau}=0\}.
\]

Da X_c⊂W_{τ,c}^⊥ gilt, ist B ein Unterraum von H^*. Er besitzt Dimension 2Σ κ_c und liegt im Kern der gesamten Abbildung H^*→U*⊗E*. Sein Bild in ⊕R_τ beschreibt die bekannten punktweisen Verlustrelationen.

Es ist wesentlich, dass A∩B=0 gilt. Sei ein Element des Schnitts gegeben. Dann erfüllt die Familie ξ_τ zusätzlich

\[
 \sum_{\tau\ni c}\kappa_{c,\tau}\xi_\tau=0 \quad\text{für jedes }c,
\]

also (C^T⊗1)ξ=0. Wegen rank C=6 ist der skalare Kern von C^T genau die dreidimensionale Normalenauswertung (η_τ(z))_τ, z∈K³: Diese Familien liegen wegen der Normalenrelationen im Kern, und die Normalen spannen den vollen dreidimensionalen Raum. Nach Tensorieren bedeutet dies, dass eine einzige lineare Abbildung F:(K³)*→E* existiert mit ξ_τ=F(η_τ) für alle τ. Da ξ_τ∈W_τ^⊥, annihiliert die entsprechende Bilinearform alle a_t⊗η_t. Der volle G-Rang eines Blocks erzwingt F=0. Also A∩B=0.

Damit bildet B injektiv in den Kern der Summenabbildung ⊕_τ R_τ→U*⊗E* ab. Deren Kerndimension ist bei s=0 und der exakten Summenformel gerade 2Σκ_c. Es folgt die Gleichheit

\[
 \ker\bigl(\bigoplus_\tau R_\tau\to U^*\otimes E^*\bigr)=\operatorname{Bild}(B).
\]

Dies ist eine echte Reparatur des globalen Additivitätsschritts: Die kanonischen punktweisen Verlustrelationen haben zusammen genau die behauptete Dimension, und es gibt keine **von ihnen unabhängigen** weiteren Relationen. Der Schluss gilt nicht allein aufgrund der Dimensionszahl, sondern verwendet ausdrücklich den vollen G-Rang. Fable hat die nötige Injektivität nicht ausgeschrieben.

### 6.3 Warum daraus die allgemeine Spannregel noch nicht folgt

**offen — Urteil zur vorgelegten allgemeinen Herleitung: trägt nicht.** Der erste verbleibende falsche Schluss ist „Daraus: An jedem Netzpunkt spannen die W_τ seiner drei Geraden ganz E auf.“ Die exakte globale Verlustrechnung besagt nur, dass jede neue Relation im Bild von B liegen muss. Sie besagt nicht, dass eine Relation mit Träger in den drei R_τ eines Büschels ausschließlich aus dem B-Summanden am Büschelzentrum stammen muss.

Genauer: Angenommen, eine nichtnull Richtung ξ liegt in allen drei W_τ^⊥ durch c. In jedem der drei R_τ liegt dann L_τ⊗ξ. Die drei zweidimensionalen Räume L_τ⊗ξ liegen in einem dreidimensionalen Raum und teilen die Gerade ⟨u_c⟩⊗ξ. Ihre Summenabbildung hat mindestens drei Relationen. Die zwei Relationen aus der gemeinsamen c-Richtung allein reichen nicht. Fables Argument müsste nun zeigen, dass mindestens eine der übrigen Relationen **nicht** aus den Punktrelationen an anderen Punkten zusammengesetzt werden kann. Genau dieser Schritt fehlt.

Die Kompression auf den Geraden erlaubt nämlich, dass sich Beiträge anderer Punkte auf einer nicht zum Büschel gehörigen Gerade zu null addieren. In der Notation von §6.2 ist dies gerade eine Familie (κ_{d,τ}ξ_τ) auf jener Gerade mit ξ_τ∈W_τ^⊥. Aus A∩B=0 folgt lediglich, dass ein B-Element, dessen Bild auf **allen** Geraden verschwindet, null ist. Es folgt nicht die stärkere Trägerbehauptung für ein Element, dessen Bild nur außerhalb des Büschels verschwindet. Somit heilt auch die reparierte globale Injektivität nicht automatisch die punktweise Schlussfolgerung.

Die rein formale Atombesetzung aus §3.2 veranschaulicht den Unterschied: drei paarweise sich schneidende ausgewählte Geraden L00,L01,L10, je eine fehlende Inzidenz, drei sichtbare Punkte, kein Cov-Punkt. Die skalare G-Abbildung hat Rang 3, s_v=0 und die algebraische Einzelbilanz h=p−3=0 gilt. Das Büschel an A2 enthält dennoch keine ausgewählte Gerade. Sogar mit zwei getrennten Kopien dieser formalen Atombesetzung erhält man ganzzahlige Netzdimensionen e=2,ℓ=6,Σκ=12 und drei als Zusatzrang zu bilanzierende Paare; die exakte algebraische Verlustdimension ergibt Σ dim R_τ=30=3e+2Σκ und dim ΣR_τ=6. Die Kopien sind **keine tatsächlichen Blöcke**: Die nötigen sechs umgeleiteten Ecken lassen sich nicht mit proportionalen Gewichten an netzdisjunkten Geraden paaren. Das Beispiel zeigt deshalb nicht, dass die allgemeine Spannregel für tatsächliche Blöcke falsch wäre. Es zeigt, dass die von Fable benutzten globalen Dimensions- und Netzargumente allein die Spannregel nicht erzwingen. Es fehlt eine zusätzliche strukturelle Nutzung der tatsächlichen Zusatzpunktpaarung oder ein anderer lokaler Satz.

**Abbruchregel:** Die allgemeine Spannregel außerhalb des einfachen Koordinatenmodells wird nicht weiter angegriffen. Kein allgemeines Gegenbeispiel gesucht, keine Aussage über ihre Wahrheit oder Falschheit für alle realisierbaren Kerne. Der punktweise Schritt bleibt offen; die Gleichheit über die Gesamtverlustrelationen aus §6.2 dagegen trägt mit der angegebenen Reparatur.

### 6.4 Spannregel und Verlustungleichung innerhalb des einfachen Koordinatenmodells

**hergeleitet (Prosa) — trägt mit Reparatur, aber aus einem anderen Grund.** In 𝔎 lässt sich die gewünschte Spannregel nun ohne die problematische globale Schlussfolgerung ableiten. Angenommen, ein Atom v kommt in keinem der drei W_τ durch einen Netzpunkt c vor. Dann liegen seine ausgewählten Geraden in den sechs übrigen Netzgeraden. Wegen §3.6 hat es p≥6, also p=6. Kein Punkt anderer Farbe als c kann in Cov_v liegen, denn jeder solche Punkt teilt eine der ausgeschlossenen Geraden mit c. Auch c selbst liegt nicht in Cov_v. Es bleiben höchstens die zwei anderen Punkte derselben Farbe. Also h≤2. Die Einzelbilanz verlangt h=p−3=3. Widerspruch.

Somit kommt jedes Atom auf mindestens einer der drei Geraden durch c vor. Wegen der Koordinatenstruktur folgt tatsächlich

\[
 \sum_{\tau\ni c} W_\tau=E\quad\text{für jeden Netzpunkt }c.
\]

Die anschließende Verlustungleichung ist unter dieser Spannregel eine elementare Quotientenrechnung und benötigt keine weitere Additivitätsannahme. Alle Spalten, die den Netzpunkt c tatsächlich benutzen, liegen in V_c. Die übrigen Spalten der drei Geraden durch c sind genau die von c weg umgeleiteten Terme. Da die drei W_τ ganz E spannen, müssen die Bilder der letzteren Spalten den Quotienten E/V_c spannen. Daher

\[
 \kappa_c=\dim(E/V_c)\le \#\{\text{von }c\text{ weg umgeleitete Termecken}\}.
\]

Summieren ergibt Σκ_c≤2K_add, und die Nullbilanz liefert K_add≥15e/2−ℓ. Diese Folgerung gilt in jedem Modell, in dem die Spannregel separat zur Verfügung steht. Hier ist sie im einfachen 𝔎 durch §§3.6 und 6.4 abgesichert; außerhalb davon bleibt die Voraussetzung offen.

**hergeleitet (Prosa)** — Bei F40/F108 und den kanonischen T/S-Bauformen ist sogar Gleichheit je Netzpunkt sichtbar, weil jedes fehlende Atom an genau einer ausgewählten Gerade von diesem Punkt weg umgeleitet wird. Die Angabe K_add=27=3e/2 bei F108 ist daher konsistent. Die Behauptung W_τ+W_τ′=E für alle netzdisjunkten Geraden ist weder für die vorstehende Spannregel noch für 6e erforderlich. Fables spezielle Datenbeobachtung und sein allgemeiner Nichtnotwendigkeitshinweis werden ohne neues Gegenbeispiel nicht weiter geprüft.

### 6.5 Endurteil zu §6 und Reichweite

**hergeleitet (Prosa)** — Die Grenze ℓ≥6e im einfachen Koordinatenmodell trägt mit lokaler Reparatur. F108 erreicht diese Grenze im Kernmodell, unter den in §§2 und 5 genannten Voraussetzungen. Der entsprechende Quotient der Blockformeln ist bei p=ℓ/e≥6

\[
 \frac rm=\frac{5p-3}{p-1/2}=5-\frac{1}{2p-1}\ge\frac{54}{11}.
\]

Das ist eine Schranke für diese Bauklasse, keine untere Schranke für den allgemeinen Tensorrang. Aus der Existenz eines vollständigen 486-Produkte-Verfahrens ergäbe sich umgekehrt eine obere Tensorrangschranke; die Zertifikatsprüfung ist nicht Gegenstand dieses Berichts. Die kombinatorische Klassengrenze darf insbesondere nicht auf generische W_{τ,c}, andere Netze, mehr als eine fehlende Atom-Inzidenz je Gerade, andere lokale Codes oder Zusatzpunkte mit eigenem nichtverschwindendem Schlupfraum übertragen werden.

**offen** — Fables Vermutungen zu doppelten Umleitungen, (4,26), einer vollständigen Liste aller paarbaren Vierer-/Kantenatome und dem allgemeinen 𝔐 werden nicht untersucht. Ebenso keine Aussage über eine Realisierung in F₂. Für die allgemeine Spannregel wurde die erste fehlende Unabhängigkeits-/Trägerbegründung benannt, für die Klassengrenze dagegen eine vollständige lokale Reparatur angegeben.

**hergeleitet (Prosa)** — Fazit für die Weitergabe: R′, T, Atomzerlegung, Abschneidelemma und die kanonische Flip-Familie sind nach den genannten Präzisierungen miteinander vereinbar. Der neue entscheidende Punkt ist die Reparatur der individuellen Bilanz und der Ausschluss des zunächst fehlenden Kosten-3-Typs durch Paarungsnotwendigkeit. Der Kosten-4-Ausschluss benötigt fünf erzwungene Umleitungen auf nur vier Geraden; beim Kosten-5-Typ fehlt der gemeinsamen Büschelgerade ein disjunkter Partner. Damit ist die Grenze 6e ohne die allgemeine Spannregel verfügbar. Die globale Additivität der bekannten Defektrelationen ist separat hergeleitet; ihre punktweise Trägerlokalisierung in allgemeinem 𝔐 bleibt offen.

**Abgrenzung:** Keine Suchläufe, keine numerische Prüfung, keine Lean-Arbeit, kein Push, kein PR, keine Änderung des Repositorys. Die geometrischen und algebraischen Datenprüfungen in der Lesenotiz sind als übernommene Befunde gekennzeichnet. Die Urteile werden nicht als neuer Projektstatus ausgegeben.
