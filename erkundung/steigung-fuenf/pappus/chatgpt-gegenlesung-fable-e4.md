Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung von Fable e4: Sätze R, J, N und 7e

## 0. Ergebnis und Lesebasis

**übernommen (Quelle)** — Repository `Justus42/matmul-rank-n2m`, `main` nach dem Merge von [PR #1029](https://github.com/Justus42/matmul-rank-n2m/pull/1029), Stand [`3c858552d4afe3016b37d5bb1d11dd44a2e71fea`](https://github.com/Justus42/matmul-rank-n2m/commit/3c858552d4afe3016b37d5bb1d11dd44a2e71fea). Der Merge und der jüngste Commit wurden abgefragt. Lesepfade relativ zu `erkundung/steigung-fuenf/pappus/`:

- [claude/fable-e4.md, §§1–4](https://github.com/Justus42/matmul-rank-n2m/blob/3c858552d4afe3016b37d5bb1d11dd44a2e71fea/erkundung/steigung-fuenf/pappus/claude/fable-e4.md#L32-L123) (Blob `2871ee910e0f89bf075051f90f7af695eb25599c`).
- [begleitchat-lesenotiz-fable-dichte-bloecke.md, §§18–19](https://github.com/Justus42/matmul-rank-n2m/blob/3c858552d4afe3016b37d5bb1d11dd44a2e71fea/erkundung/steigung-fuenf/pappus/begleitchat-lesenotiz-fable-dichte-bloecke.md#L371-L429).
- [claude/fable-schranke-14.md](https://github.com/Justus42/matmul-rank-n2m/blob/3c858552d4afe3016b37d5bb1d11dd44a2e71fea/erkundung/steigung-fuenf/pappus/claude/fable-schranke-14.md) und [chatgpt-gegenlesung-satz-k-l.md](https://github.com/Justus42/matmul-rank-n2m/blob/3c858552d4afe3016b37d5bb1d11dd44a2e71fea/erkundung/steigung-fuenf/pappus/chatgpt-gegenlesung-satz-k-l.md) (Rahmen, F1/F2 und frühere Reparaturen).
- Ergänzend die Begriffsabschnitte in `claude/fable-dichte-bloecke-codes.md` und `claude/fable-eine-relation.md`.

**hergeleitet (Prosa)** — Gegenlesung durch GPT-6.2, unabhängig vom Claude-Modell. Die Aussagen werden innerhalb der Klasse 𝔐 und der konkreten L9-Geometrie gelesen. Bei N und 7e ist die Nullbilanz σ_f = 0 aus dem Blockrahmen wesentlich. Keine Übertragung auf allgemeine lokale Codes oder andere Netze.

| Satz | Urteil | Erster wesentlicher Befund |
|---|---|---|
| R | **trägt** | Unter der ausdrücklich vorausgesetzten Unabhängigkeit der Spalten je geometrischer Gerade. Der Verweis auf F2 allein reicht bei beliebigen Umleitungen nicht aus. |
| J | **trägt mit Reparatur** | Zeile 68: lineare Wahl der Darstellungen von j und Injektivität auf dem ganzen Tensorprodukt ergänzen; die skalare Untergrenze begründen. |
| N | **trägt mit Reparatur** | Zeile 81: Faktor 3 nicht allein aus dim U ≥ 3 ableitbar. Mit dim U statt 3 und der nachfolgenden Monotonie trägt die Schranke. Fallliste vollständig; Zahlenlisten präzisieren. |
| 7e | **trägt mit Reparatur** | Zeile 115: fehlende lokale und globale Rangbilanz für die Zusatzpunkte; Nullbilanz und (für die Breitenfolgerung) x = 0 ausdrücklich nennen. |
| Verlustregel | **offen** | Der Übergang von einzelnen Richtungen zu unabhängigen Gesamtverlusten und dann zur punktweisen Ungleichung trägt in der gegebenen Fassung nicht. Keine Reparatur versucht. |

**hergeleitet (Prosa)** — Keine der vier Hauptaussagen erfordert unter den angegebenen Voraussetzungen einen neuen globalen Beweisansatz. Die Korrekturen bleiben lokal. Das positive F27-Zertifikat und die allgemeine Verlustregel sind logisch verschiedene Sachverhalte.

## 1. Satz R — exakte Kompression der Schlupfform

### 1.1 Voraussetzungen und Normierung (Zeilen 36–50)

**übernommen (Quelle)** — E = K^e ist der Gewichtsraum, a_t die Gewichtsspalte eines Terms t. Es gibt neun geometrische Netzgeraden τ, je einen Netzpunkt jeder Farbe auf jeder Gerade und drei verschiedene Netzgeraden durch jeden Netzpunkt. Zusatzpunkte haben höchstens zwei tatsächlich benutzte Geraden, die von den Netzgeraden stammen. Die drei Ecken jedes Terms sind verschiedene projektive Punkte. In der für R genannten Voraussetzung sind sämtliche Spalten je geometrischer Gerade linear unabhängig, auch wenn sie zu unterschiedlichen gefärbten Tripeln auf dieser Gerade gehören.

**hergeleitet (Prosa)** — Wähle je geometrischer Gerade τ einen festen nichtnull Normalenvektor η_τ. Sind die ursprünglich verwendeten Normalen η_t = h_t η_τ mit h_t ≠ 0, ersetze λ_{t,c} durch h_t λ_{t,c}; die Termgleichung wird nur mit h_t multipliziert und bleibt äquivalent. Im Folgenden sind die λ bereits so normiert.

Die vollständigen Gleichungen sind

\[
 \sum_{c\text{ Ecke von }t}\lambda_{t,c}=0\quad (t\in\Omega),\qquad
 \sum_{t\ni c}\lambda_{t,c}a_t\otimes\eta_{\tau(t)}=0\quad(c\text{ Punkt}).
\]

Für alle tatsächlichen Inzidenzen definiere

\[
 w_{\tau,c}=\sum_{t\in\tau,\ t\ni c}\lambda_{t,c}a_t\in W_{\tau,c}.
\]

Ein leerer Teilträger hat Spann null. Wegen der vorausgesetzten Spaltenunabhängigkeit ist die Abbildung von den lokalen Koeffizienten zu w_{τ,c} ein Isomorphismus auf W_{τ,c}. Dies gilt auch für Zusatzpunkte.

### 1.2 Prüfpunkt (a), erster Teil: Zusatzpunkte (Zeile 52)

**hergeleitet (Prosa) — trägt.** Die Punktgleichung lautet dort

\[
 w_{\tau,c}\otimes\eta_\tau+w_{\upsilon,c}\otimes\eta_\upsilon=0.
\]

Da die beiden geometrischen Geraden verschieden sind, sind ihre Normalen unabhängig. Anwenden der beiden dualen Koordinatenfunktionale auf den Normalenfaktor ergibt w_{τ,c}=w_{υ,c}=0. Die Injektivität der jeweiligen lokalen Spaltenabbildung ergibt nun einzeln λ_{t,c}=0. Bei nur einer tatsächlich benutzten Gerade gilt dasselbe mit nur einem Summanden.

Die Normalenunabhängigkeit allein würde **nicht** das Verschwinden jedes λ ergeben: Sie liefert nur die beiden gewichteten Summen null. Der zweite Schritt benutzt zwingend die Spaltenunabhängigkeit. Fables Voraussetzung enthält sie bereits. Deshalb liegt hier kein Fehler der Aussage vor, sondern eine ausgelassene Begründungszeile.

Nicht erfasst sind Zusatzpunkte mit Termen auf drei oder mehr verschiedenen Geraden. Rein geometrische Inzidenzen ohne dort anliegende Terme sind unschädlich.

### 1.3 Netzpunkte und Termgleichungen (Zeilen 53–54)

**hergeleitet (Prosa) — trägt.** Am Netzpunkt c liegen die drei Normalen in einem zweidimensionalen Raum. Je zwei sind unabhängig. Der Kern der Abbildung von K³ in den Normalenraum ist daher eindimensional und hat einen Erzeuger (κ_{c,τ}) mit allen drei Koeffizienten ungleich null.

Tensorieren mit E liefert exakt

\[
 (w_{\tau,c})_{\tau\ni c}=(\kappa_{c,\tau}z_c)_{\tau\ni c},\qquad
 z_c\in\bigcap_{\tau\ni c}W_{\tau,c}=I_c.
\]

Auch wenn eine der drei Geraden am Netzpunkt gar keine Terme trägt, funktioniert dies: Das betreffende W_{τ,c} ist null, also ist z_c null.

**hergeleitet (Prosa) — Prüfpunkt (a), zweiter Teil.** Setze für einen Term t auf τ

\[
 q_t=\sum_{c\text{ Ecke von }t}\lambda_{t,c}.
\]

Dann gilt, ohne zusätzliche Überlappungsannahmen,

\[
 \sum_{t\in\tau}q_ta_t
 =\sum_{c\text{ tatsächliche Ecke auf }\tau}w_{\tau,c}
 =\sum_{c\text{ Netzpunkt auf }\tau}\kappa_{c,\tau}z_c.
\]

Die letzte Gleichheit benutzt den vorherigen Schritt für Zusatzpunkte. Wegen der Unabhängigkeit **aller** a_t auf τ ist die linke Seite genau dann null, wenn jedes q_t null ist. Das ist die behauptete Äquivalenz, nicht bloß eine notwendige Bedingung.

Die Rückrichtung ist ebenfalls eindeutig: Aus einer zulässigen z-Familie rekonstruiere w_{τ,c}=κ_{c,τ}z_c an Netzpunkten und w_{τ,c}=0 an Zusatzpunkten. Die lokalen Spaltenabbildungen liefern eindeutige λ. Die Punktgleichungen folgen aus der Normalenrelation und die Termgleichungen aus der gerade gezeigten Äquivalenz. Beide Abbildungen sind linear und invers.

Damit trägt die Isomorphie

\[
 \mathcal S(\Omega)\cong
 \left\{z\in\bigoplus_c I_c:\ (C\otimes1_E)z=0\right\}
 =(\ker C\otimes E)\cap\bigoplus_c I_c.
\]

### 1.4 Reichweite des Paarlemmas (Zeile 39)

**hergeleitet (Prosa)** — Erste missverständliche Stelle in §1 ist der Klammerzusatz zur Spaltenunabhängigkeit. F2 trägt im Nullschlupffall für Terme mit zwei gemeinsamen Punkten (siehe frühere Gegenlesung §1). Bei mehreren Umleitungsfarben auf derselben geometrischen Gerade müssen aber nicht alle Terme derselben Gerade ein festes Punktepaar teilen. Selbst paarweise Unabhängigkeit von Teilmengen ist keine Unabhängigkeit der Gesamtfamilie.

**Lokale Präzisierung:** Die vollständige Geradenunabhängigkeit als eigene Voraussetzung stehen lassen. F2 liefert sie automatisch, wenn alle Terme einer Gerade dasselbe Punktepaar teilen — insbesondere im reinen Netz oder bei Umleitungen ausschließlich in einer Farbe und s = 0. Andernfalls separat voraussetzen. Bei abhängigen Spalten ist insbesondere die eindeutige Rückgewinnung der λ nicht gewährleistet.

Das ist keine zusätzliche Annahme gegenüber dem ausdrücklich formulierten Satz R. Es begrenzt nur die Ableitung dieser Annahme aus F2.

### 1.5 Baufolgerung (Zeile 58)

**hergeleitet (Prosa) — trägt.** Schreibe k_c=dim V_c und δ_c=deg(c)−2k_c. Bei B1 hat die lokale Punktabbildung Rang 2k_c und ihr Kern Dimension δ_c. Die lokale Argumentation aus §1.2–1.3 identifiziert diesen Kern am Netzpunkt mit I_c, am Zusatzpunkt mit null. Folglich

\[
 \sum_{c\text{ Netz}}\dim I_c=\sum_{c\text{ alle}}\delta_c=3\ell-2D.
\]

Aus der übernommenen Identität x=s−σ_f folgt sogar, noch ohne s=0,

\[
 x=s+\ell-3e-\sum_{c\text{ Netz}}\dim I_c.
\]

Für s=0 ist dies genau Fables Formel. Sie ersetzt nicht die übrigen Bedingungen an einen tatsächlichen Tensorblock (Gewichtsrang, direkte Farben und N∩F_t=0).

**Urteil Satz R: trägt.** Keine falsche Zeile im Isomorphiebeweis unter seinen expliziten Annahmen. Die Normierung und die zweimal benötigte Spaltenunabhängigkeit sollten ausgeschrieben werden; die pauschale Lesart des F2-Verweises ist zu vermeiden.

## 2. Satz J — gemeinsamer Gewichtsraum

### 2.1 Lineare Einbettung (Zeile 68)

**hergeleitet (Prosa)** — Fables Darstellung eines einzelnen j∈J durch Spalten auf einem Tripel τ ist möglich. Bei abhängigen Spalten ist die Darstellung aber nicht eindeutig. Punktweise beliebige Wahlen definieren noch keine lineare Abbildung auf einem Tensorprodukt. Zudem zeigt die angegebene Gleichung zunächst nur die Erkennung eines reinen Tensors; für den Dimensionsschluss ist die Injektivität auf beliebigen Summen erforderlich.

**Lokale Reparatur:** Für jedes tatsächlich gefärbte Tripel τ der nichtleeren Familie 𝓛 sei A_τ:K^{T_τ}→W_τ die surjektive Spaltenabbildung, wobei T_τ genau die zu diesem Tripel gehörigen Terme bezeichnet. Wähle einmal eine lineare Sektion auf J,

\[
 B_\tau:J\longrightarrow K^{T_\tau},\qquad A_\tau B_\tau=\operatorname{incl}_J.
\]

Eine solche Sektion existiert über jedem Körper. Normiere die Normalen wie in §1.1, gegebenenfalls je tatsächlicher geometrischer Gerade gemeinsam. Für u∈S₁(𝓛) setze

\[
 \Phi(u\otimes j)_{t,c}=u_{\tau,c}(B_\tau j)_t\quad(t\in T_\tau),
\]

und außerhalb der gewählten Tripel null. Die Konstruktion ist bilinear. Die Termgleichungen folgen aus Σ_c u_{τ,c}=0. Die Punktgleichungen folgen aus Σ_{τ∋c}u_{τ,c}η_τ=0 und A_τB_τj=j.

Für ein beliebiges Element v=Σ_i u_i⊗j_i des Tensorprodukts gilt

\[
 \sum_{t\in T_\tau}\Phi(v)_{t,c}a_t=\sum_i(u_i)_{\tau,c}j_i.
\]

Die Einbettung S₁(𝓛)↪K^{Inz(𝓛)} bleibt nach Tensorieren mit J injektiv. Sind sämtliche rechten Seiten null, so ist v=0. Also ist Φ auf dem gesamten Tensorprodukt injektiv und s≥dim J·s₁(𝓛). Es ist keine Unabhängigkeit der Spalten erforderlich.

### 2.2 Skalare Untergrenze (Zeile 64)

**hergeleitet (Prosa)** — Nach den Termgleichungen hat der skalare Inzidenzkoeffizientenraum Dimension 2|𝓛|. Die Punktabbildung landet in der direkten Summe der zweidimensionalen Normalenräume c^⊥, insgesamt Dimension 2p(𝓛). Ihre Bilder erfüllen zusätzlich, dass die Summe über alle Punkte null ist: Dies folgt durch Vertauschen der beiden Summen und die Termgleichungen.

Die Summenabbildung ⊕_c c^⊥→(K³)* ist surjektiv, weil schon zwei verschiedene projektive Eckpunkte verschiedene zweidimensionale Normalenräume haben und diese zusammen den dreidimensionalen Raum aufspannen. Eine nichtleere Familie enthält solche Punkte. Der Rang der Punktabbildung ist also höchstens 2p−3. Damit folgt

\[
 s_1(\mathcal L)\ge 2|\mathcal L|-2p(\mathcal L)+3.
\]

Die nichtleere Familie muss genannt werden, wenn „jede Familie“ auch die leere einschließen soll: Für die leere Familie ist s₁=0, nicht ≥3. Der eigentlich interessante Fall ist stets nichtleer.

### 2.3 Exakte skalare Dimension des L9-Netzes (Zeilen 70–71)

**hergeleitet (Prosa)** — Die Dimensionszählung allein liefert zunächst s₁≥3, nicht die von Fable behauptete Gleichheit. Für die Untergrenze aus J genügt dies. Die Gleichheit lässt sich jedoch im vorhandenen L9-Rahmen lokal begründen, ohne geometrische Zusatzhypothese.

Die neun Geraden eines 3-Netzes lassen sich (nach Umbenennung der Punkte) als L_{ij} mit Eckpunkten A_i,B_j,C_{i+j} beschriften; Indizes in Z/3Z. Dies ist nur die Inzidenzbeschriftung des lateinischen Quadrats der Ordnung drei, keine Annahme über die Körpercharakteristik. Die Koeffizienten von C auf seinen Inzidenzen sind ungleich null.

Die sechs Zeilen von C zu

\[
 L_{02},L_{20},L_{22},L_{21},L_{12},L_{11}
\]

sind unabhängig: In einer Relation dieser Zeilen erzwingen nacheinander die Spalten A₀, B₀, C₁, A₂, B₂ und schließlich A₁ das Verschwinden des jeweiligen Zeilenkoeffizienten. An jedem Schritt ist unter den noch nicht eliminierten Zeilen genau die betreffende Zeile an diesem Punkt inzident. Also rank C≥6. Andererseits identifiziert Satz R im skalaren reinen Netz die Schlupfform mit ker C; die gerade gezeigte skalare Zählschranke liefert dim ker C≥3. Somit rank C=6 und dim ker C=s₁=3. Das Argument gilt auch in positiver Charakteristik.

Acht der neun ursprünglichen Netztripel haben höchstens neun Punkte, also s₁≥1. Ist s=0, so muss der gemeinsame Gewichtsraum dieser acht Tripel null sein.

**Wichtige Reichweitenpräzisierung:** J gruppiert nach tatsächlichen gefärbten Tripeln. Bei Umleitungen können verschiedene Tripel auf derselben geometrischen Gerade liegen. J allein erlaubt dann nicht, diese durch den größeren Gesamtspann W_τ aller Spalten der geometrischen Gerade zu ersetzen. Für die Aussage über je acht Netzgeraden ist daher der reine Fall gemeint (oder die Räume der tatsächlich vorhandenen ursprünglichen Tripel, falls diese vorhanden sind). Für die komprimierte Umleitungsgeometrie ist Satz R mit I_c maßgeblich.

**Urteil Satz J: trägt mit Reparatur.** Die linearen Sektionen, die Injektivität auf Summen und die drei globalen Rangbedingungen ergänzen den Beweis. Die exakte L9-Gleichheit trägt ebenfalls nach der obigen Ergänzung. Keine Anwendung der früher problematischen Additivität lokaler Verluste.

## 3. Satz N — reines Neun-Geraden-Netz bei e=4, ℓ=27

### 3.1 Nullbilanz und Dualisierung (Zeilen 76–80)

**übernommen (Quelle)** — σ_f=0 und damit D=33. Das ist der von Fable verwendete Blockrahmen; die Aussage x≥3 betrifft Kerne mit dieser Bilanz, also insbesondere den Ausschluss eines Blocks. Es wird nicht angenommen, dass x bereits null ist. B1 ist für die folgende Argumentation nicht nötig.

**hergeleitet (Prosa)** — Im reinen Netz ist W_{τ,c}=W_τ für jeden Netzpunkt c auf τ. Schreibe m_τ für die Anzahl der Spalten auf τ und unter der Geradenunabhängigkeit N_τ=W_τ^⊥, n_τ=4−m_τ. Ferner X_c=V_c^⊥ und κ_c=4−k_c (nicht zu verwechseln mit den Normalenkoeffizienten κ_{c,τ}).

Dann gelten Σ_τ n_τ=36−27=9 und Σ_c κ_c=36−33=3. Da W_τ⊆V_c an jeder Inzidenz, gilt X_c⊆N_τ.

Sei U=ker C, d=dim U≥3. Die Koordinatenfunktionale u_c∈U* erfüllen Σ_{c∈τ}κ_{c,τ}u_c=0. Somit ist L_τ=span{u_c:c∈τ} höchstens zweidimensional. Die Bedingungen z_c∈W_τ für alle Inzidenzen sind lineare Bedingungen auf U⊗E. Ihr gesamter dualer Spann ist exakt

\[
 \mathcal R=\sum_\tau L_\tau\otimes N_\tau\subset U^*\otimes E^*.
\]

Satz R liefert daher s=4d−dim 𝓡. Dies ist eine Annihilatorgleichung und keine Additivitätsannahme über verschiedene Geraden.

### 3.2 Prüfpunkt (b): kritische Dimensionsschranke (Zeile 81)

**hergeleitet (Prosa) — trägt mit Reparatur.** Fable schreibt dim 𝓡≤3 dim F+2(9−Σ dim F_τ), wobei F_τ=Σ_{c∈τ}X_c und F=Σ_τ F_τ. Der erste problematische Schritt ist der Faktor 3. Die unmittelbar zuvor genannte Voraussetzung d≥3 ist keine Rechtfertigung für eine Obergrenze mit 3.

Seien f=dim F und S=Σ_τ dim F_τ. Zerlege N_τ=F_τ⊕G_τ mit beliebigen linearen Komplementen. Dann gilt

\[
 \mathcal R\subset (U^*\otimes F)+\sum_\tau L_\tau\otimes G_\tau,
\]

also ohne jede Annahme über die Schnittdimensionen der Summanden

\[
 \dim\mathcal R\le df+2\sum_\tau(\dim N_\tau-\dim F_\tau)=df+2(9-S).
\]

Da f≤Σ_c κ_c=3, folgt

\[
 s\ge (4-f)d-2(9-S)\ge 3(4-f)-2(9-S)=12-[3f+2(9-S)].
\]

Dies rechtfertigt Fables nachgeschobene Monotonieaussage präzise: Für d>3 steigt die **Untergrenze für s**, nicht etwa bleibt die Obergrenze für dim 𝓡 unverändert. Alternativ darf man die ursprüngliche Dimensionsschranke im Standard-L9-Netz nach der Ergänzung in §2.3 benutzen, weil dann tatsächlich d=3 gilt. Der dimensionsrobuste Beweis benötigt diese genaue Gleichheit aber gar nicht.

### 3.3 Prüfpunkt (b): vollständige Fallliste (Zeilen 83–95)

**hergeleitet (Prosa)** — Die Partitionen der Defektsumme drei sind 3, 2+1 und 1+1+1. Zwei verschiedene Punkte gleicher Farbe teilen keine Netzgerade; zwei verschiedener Farben teilen genau eine. Drei Punkte aller drei Farben sind entweder auf derselben Netzgerade oder besitzen drei verschiedene paarweise Verbindungsgeraden. Damit ist Fables Einteilung vollständig.

Setze für die eindimensionalen Defekträume d_{ij}=dim(X_i+X_j). Dies bezeichnet nur die Dimension zweier Gewichtsdefekträume, nicht die Geometrie der Netzpunkte. Im Folgenden ist B=3f+2(9−S) die benötigte Obergrenze bei d=3 bzw. der Ausdruck in eckigen Klammern aus §3.2.

| Defektlage | S | Mögliche Werte von B | Begründung |
|---|---:|---|---|
| Ein Punkt κ=3 | 9 | 9 | Sein dreidimensionaler Defektraum tritt auf drei Geraden auf. |
| κ=2 und κ=1, gleiche Farbe | 9 | 6 oder 9 | Sechs verschiedene inzidente Geraden; f=2 oder 3. |
| κ=2 und κ=1, verschiedene Farben | f+6 | 8 oder 9 | Gemeinsame Gerade trägt beide Räume, die vier übrigen je nur einen; f=2 oder 3. |
| Drei κ=1, gleiche Farbe | 9 | 3, 6 oder 9 | Neun verschiedene Geraden; f=1,2,3. |
| Drei κ=1, genau zwei gleichfarbig | d₁₃+d₂₃+5 | 7, 8, 6 oder 9 | Zwei verschiedene gemeinsame Geraden, fünf Geraden mit je einem Defektraum. |
| Drei κ=1, drei Farben, kollinear | f+6 | 7, 8 oder 9 | Eine gemeinsame Gerade trägt alle drei Räume, sechs übrige je einen. |
| Drei κ=1, drei Farben, nicht kollinear | d₁₂+d₁₃+d₂₃+3 | 9, 8, 6 oder 9 | Drei paarweise gemeinsame Geraden und drei weitere mit je einem Raum. |

**hergeleitet (Prosa)** — Die beiden etwas heikleren Zeilen lassen sich ohne Aufzählungsprogramm vollständig prüfen:

- Genau zwei gleichfarbig (X₁,X₂): Für f=1 sind alle Defekträume gleich, also S=7 und B=7. Für f=2 ist mindestens einer von d₁₃,d₂₃ gleich zwei; der andere ist eins oder zwei. Somit S=8 oder 9 und B=8 oder 6. Für f=3 sind beide gleich zwei, S=9 und B=9.
- Drei Farben, nicht kollinear: Für f=1 sind alle d_{ij}=1, also S=6 und B=9. Für f=2 stimmen entweder zwei der Defektlinien überein (S=8, B=8), oder die drei sind paarweise verschieden und liegen im selben zweidimensionalen Raum (S=9, B=6). Für f=3 sind alle d_{ij}=2, also S=9 und B=9.

In der ersten Zeile nennt Fable 9,8,7 und in der zweiten 9,8,9. Wenn diese Listen als exakte Werte des angegebenen Ausdrucks gelesen werden, fehlt jeweils der Wert 6. Als gröbere Obergrenzen lassen sich die ursprünglichen Zahlen retten, aber die Zuordnung zu den Unterfällen sollte explizit sein. Keine geometrische Defektlage fehlt, und die erforderliche Ungleichung B≤9 gilt ausnahmslos.

Aus §3.2 folgt s≥12−9=3 und wegen σ_f=0 auch x≥3. Weder B1 noch Sättigung der lokalen Gewichtsräume wurde eingesetzt. Die allgemeine Vermutung x≥15e/2−ℓ für andere e ist davon nicht erfasst.

### 3.4 Falls Geradenabhängigkeit in „jedes reine Netz“ eingeschlossen sein soll

**hergeleitet (Prosa) — lokale Reichweitenreparatur.** Satz R setzt Geradenunabhängigkeit voraus. Satz N übernimmt diese in der Formulierung nicht ausdrücklich erneut; der Rückgriff auf F2 wäre bei x>0 nicht gerechtfertigt. Für den Ausschluss von Nullschlupfblöcken genügt die Voraussetzung, doch auch die weiter gefasste Aussage x≥3 in der Nullbilanz lässt sich innerhalb desselben Ansatzes tragen.

Im reinen Netz haben alle Terme einer Gerade dieselben drei gefärbten Eckpunkte. Setze h_τ=m_τ−dim W_τ und h=Σ h_τ. Die lokale Spaltenabbildung auf τ hat Kern der Dimension h_τ. Nach den Termgleichungen ist die Abbildung von den λ auf die drei w_{τ,c} mit Summe null surjektiv: Wähle Urbilder für zwei w und das negative ihrer Summe für das dritte. Ihr Kern hat Dimension 2h_τ. Die übrigen Punktgleichungen hängen nur von den w ab. Somit liefert genau dieselbe komprimierte Punktform

\[
 s=2h+4d-\dim\mathcal R.
\]

Jetzt ist Σ dim N_τ=9+h, während X_c, F_τ und ihre Fallliste unverändert bleiben. Die korrigierte Dimensionsschranke lautet dim 𝓡≤df+2(9+h−S). Der zusätzliche Summand 2h hebt sich in der unteren Schranke für s exakt auf. Damit bleibt s≥3 und x≥3 auch bei abhängigen Spalten auf reinen Geraden bestehen. Für Umleitungsgeraden mit verschiedenen tatsächlichen Tripeln gilt dieses Argument nicht unverändert.

**Urteil Satz N: trägt mit Reparatur.** Zeile 81 ist die erste nicht ausreichend begründete Stelle; danach ist die Fallliste vollständig und die Zielschranke korrekt. D=33 bzw. σ_f=0 muss ausdrücklich im Satz stehen. Falls „jedes reine Netz“ abhängige Geradenspalten umfassen soll, ist die vorstehende Kernkorrektur einzubauen. Kein Gebrauch von F2 außerhalb seines Nullschlupfregimes nötig.

## 4. Buchhaltung, Satz 7e und Verlustregel

### 4.1 Buchhaltung (Zeilen 104–109)

**hergeleitet (Prosa) — trägt.** Bezeichne mit K_add (bei Fable K) die Rangsumme der Zusatzpunkte, um eine Verwechslung mit dem Grundkörper zu vermeiden. Die neun Netzpunkte haben zusammen Rangsumme 9e−Σ κ_c. Daher gilt D=9e−Σ κ_c+K_add. Mit σ_f=0, also D=ℓ+3e/2, folgt unmittelbar

\[
 \sum_{c\text{ Netz}}\kappa_c=\frac{15e}{2}-\ell+K_{\mathrm{add}}.
\]

Diese Gleichung benötigt weder B1 noch Spaltenunabhängigkeit. Die zusätzliche Gleichung ℓ=9e−Σ n_τ benötigt dagegen die Unabhängigkeit, wenn n_τ als Kodimension von W_τ definiert ist; sie wird für die eigentliche Buchhaltung nicht gebraucht.

Die Gleichung ist eine notwendige Bilanz, keine Aussage darüber, welche Defektprofile realisierbar sind.

### 4.2 Gemeinsamer Annihilator (Zeilen 111–114)

**hergeleitet (Prosa) — trägt.** Zusatzpunkte liegen ausschließlich in Farbe B, jeder Netzpunkt von A und C hat Rang e. Wie in Satz R seien die Geradenspalten unabhängig und die Zusatzpunkte auf höchstens zwei benutzten Geraden. Bezeichne Q_b=I_b^⊥. Da W_{τ,b}⊆W_τ, gilt N_τ=W_τ^⊥⊆W_{τ,b}^⊥⊆Q_b für die B-Netzecke b von τ. Dies gilt auch, wenn alle Terme auf τ an b vorbeilaufen und W_{τ,b}=0 ist.

Weil es keine Umleitungen in A oder C gibt, ist an diesen Netzpunkten W_{τ,c}=W_τ für jede inzidente Gerade. Deshalb

\[
 I_c^\perp=\sum_{\tau\ni c}N_\tau\subset \sum_{b\text{ Netz in B}}Q_b.
\]

Die Annihilatoren der B-Netzpunkte liegen per Definition ebenfalls in dieser Summe. Der gemeinsame Annihilatorraum ist daher korrekt bestimmt. Der volle lokale Rang der A- und C-Punkte wird erst in der Bilanz gebraucht, nicht in diesem Inklusionsschritt.

### 4.3 Fehlende Bilanz (Zeile 115)

**hergeleitet (Prosa) — trägt mit Reparatur.** Fable überspringt die Herleitung der Gleichheit 3e−Σ δ_b=ℓ−6e. Sie gilt hier, wenn B1 und die Nullbilanz ausdrücklich übernommen werden und δ_b nur über die drei B-Netzpunkte summiert wird.

Für alle B-Punkte zusammen ist die Gradsumme ℓ, da jeder Term genau eine B-Ecke besitzt. Ihre Rangsumme ist

\[
 D_B=D-6e=\ell-\tfrac92e.
\]

Mit δ_c=deg(c)−2k_c erhält man

\[
 \sum_{c\text{ in B}}\delta_c=\ell-2D_B=9e-\ell.
\]

An jedem Zusatzpunkt ist wegen B1 und der lokalen Zwei-Geraden-Injektivität δ_c=0 (siehe §1.2 und §1.5). Also gilt dieselbe Summe bereits für die B-Netzpunkte. Dort ist wegen B1 und der lokalen Drei-Geraden-Form δ_b=dim I_b. Daher folgt

\[
 \dim\sum_b Q_b\le\sum_b\dim Q_b
 =3e-\sum_b\dim I_b=3e-(9e-\ell)=\ell-6e.
\]

Dies ist genau die benötigte obere Schranke, ohne Annahme einer direkten Summe der Q_b.

**Präzisierung zur Reichweite:** Für die quantitative Aussage bei x>0 sollte B1 als Voraussetzung genannt werden, oder man verwendet an den Netzpunkten dim I_b≥δ_b und an Zusatzpunkten δ_c≤0 (beides folgt aus der lokalen Spaltenunabhängigkeit und dem Rangmaximum 2k_c). Dann bleiben Σ_b dim I_b≥9e−ℓ und die benötigte Ungleichung auch ohne B1 gültig. Für einen Block ist die F1-Version von B1 aus der früheren Gegenlesung ohnehin verfügbar.

### 4.4 Schluss (Zeile 116)

**hergeleitet (Prosa) — trägt.** Der Raum J₀=(Σ_b Q_b)^⊥ liegt in jedem I_c und besitzt Dimension mindestens 7e−ℓ. Für ℓ<7e enthält der komprimierte Raum aus Satz R insbesondere U⊗J₀, wobei dim U≥3 nach §2.2–2.3. Somit

\[
 s\ge \dim U\cdot\dim J_0\ge3(7e-\ell).
\]

Wegen σ_f=0 ist x=s, womit die quantitative Aussage folgt. Für ℓ≥7e gilt diese untere Schranke trivial aus x=s≥0. Die behauptete Breitenbedingung ℓ≥7e folgt erst für einen Block mit x=0. Es ist nicht erforderlich, Satz J auf umgeleitete Geraden anzuwenden; der Schluss verwendet korrekt Satz R und die Räume I_c.

**Urteil Satz 7e: trägt mit Reparatur.** Die erste Lücke ist die nicht ausgeschriebene Bilanz in Zeile 115. Außerdem müssen die Voraussetzungen von R und σ_f=0 im Satz erhalten bleiben; für die Breitenfolgerung ist x=0 ausdrücklich zu nennen. Für die von Fable benannte Blockklasse ist das keine neue geometrische Einschränkung.

### 4.5 Verlustregel (Zeilen 118–125) — nur Einordnung

**offen** — Fable will aus den lokalen Defektrichtungen auf die punktweisen Ungleichungen κ_c≤u_c (hier u_c=Zahl der von c weg umgeleiteten Terme) und dann auf Σ κ_c≤2K_add schließen. Das ist nicht Bestandteil der vier oben gegengelesenen Sätze.

Der erste problematische Übergang ist schon in Zeilen 120–121 zu erkennen: Für eine einzelne Richtung ξ, die in drei N_τ liegt, ist der Spann der zugehörigen L_τ⊗ξ im Standard-L9-Netz höchstens dreidimensional. Die bloße Aufzählung von bis zu sechs Erzeugern setzt aber weder voraus, dass alle L_τ wirklich Dimension zwei haben, noch bestimmt sie die Dimensionen der Überschneidungen mit den anderen Defektrichtungen. Die Behauptung, beim Herausragen einer Gerade sei der Verlust genau zwei, braucht eine zusätzliche Schnittanalyse. Aus diesen lokalen Abschätzungen folgt insbesondere nicht ohne Weiteres eine punktweise notwendige Ungleichung an jedem c.

**offen** — Entscheidend ist die von Fable selbst benannte Additivitätslücke. Verlustbeiträge für verschiedene Netzpunkte oder verschiedene Richtungen können sich in denselben Tensorunterräumen überlagern. Globale Budgetkontrolle impliziert nicht ohne gesondertes Argument ein Budget je Punkt. Die frühere Gegenlesung von K und L hat bereits eine analoge pauschale Unabhängigkeitsaussage auf disjunkte Träger einschränken müssen; diese Reparatur überträgt sich nicht automatisch auf die hier vorliegenden Tensorunterräume.

Die anschließende Summation wäre konditional verständlich: Unter B1 und Geradenunabhängigkeit besitzt jeder Zusatzpunkt Grad 2k_c; in der konkreten Umleitungskonvention ersetzt jede umgeleitete Ecke genau eine Netzpunktecke derselben Farbe. Dann beträgt die Summe der Umleitungen 2K_add. **Wenn** die punktweisen Ungleichungen gelten, liefert die korrekte Buchhaltung in §4.1 daraus K_add≥15e/2−ℓ. Aber die entscheidende Wenn-Bedingung ist gerade nicht hergeleitet.

**Einordnung:** Die notwendige Schranke K_add≥3 bei (e,ℓ)=(4,27) ist aus §4 in der vorliegenden Form nicht verfügbar. Sie ist mit F27 verträglich, dessen Zusatzpunktrangsumme laut Begleitchat drei ist; das stützt keine allgemeine Notwendigkeit. Keine Reparatur versucht, keine zusätzlichen Fälle bearbeitet und kein Urteil über die Wahrheit der offenen Verlustregel selbst abgegeben.

## 5. Bedeutung für F27 und Abgrenzung

**übernommen (Quelle)** — Nach Begleitchat §§18–19 liegt für F27 über GF(11) ein Kern mit e=4, ℓ=27, D=33, x=σ_f=0 samt explizitem 123-Produkte-Zertifikat vor. Der dort dokumentierte unabhängige Prüfer meldet null Fehler an den 300 Matrixeinheitenpaaren. Diese Befunde wurden hier nicht neu nachgerechnet; sie sind die vorgegebene Ausgangslage.

**hergeleitet (Prosa)** — Die vier gegengelesenen Sätze sind damit verträglich: R erklärt die Kompression mit Umleitungen, J den Defekt gemeinsamer Gewichtsunterräume, N schließt das reine Netz bei gleicher Nullbilanz aus, und 7e schließt den Bautyp mit Zusatzpunkten in nur einer Farbe bei vollen Rängen der zwei anderen Farben aus. F27 benutzt Zusatzpunkte in allen drei Farben und fällt nicht unter N oder 7e. Seine Existenz ist kein Ersatz für die Herleitung dieser universellen Aussagen.

**offen** — Allgemeine untere Schranken für ℓ/e in 𝔐, die Verlustregel, Netze mit Zusatzpunkten auf drei tatsächlich benutzten Geraden sowie Erweiterungen auf beliebige lokale Codes bleiben außerhalb dieses Berichts. Ebenso wird §5 von Fable nicht neu zertifiziert. Keine Suchläufe, keine numerische Prüfung, keine Lean-Arbeit, kein Push, kein PR und keine Repository-Änderung. Die Abbruchregel wurde eingehalten: Für die vier Hauptsätze waren lokale Ergänzungen möglich; die Verlustregel wurde nur eingeordnet.
