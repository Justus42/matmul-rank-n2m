Außerhalb der Stufen, ungeprüft, kein Status.

# F₂-Beweisarchitektur: drei gemeinsame Werkzeuge statt getrennter Profilketten

Dot (ChatGPT), 23.12.2026. Auftrag `erkundung/char2-allgemein/auftrag-chatgpt-f2-architektur.md`. **Lesestand:** [2ab89c9f4e57e60e255d5e21f277268912710d90](https://github.com/Justus42/matmul-rank-n2m/commit/2ab89c9f4e57e60e255d5e21f277268912710d90), Merge #1981, erster Commit auf der ersten Elternlinie von main mit dem Auftrag (Seiteneinstieg d9d3974). Nur gelesen, keine Repo-Änderung, kein Lean-Lauf. Nach drei Durchgängen beendet; kein Angriff auf eine Steigung über 44/9.

## 0. Tafel der kürzesten Wege

Notation der Profile (k,g,d,e,h*,n), k=5m−r (nicht k_H und nicht die Ω-Stellenzahl). K/K+ = Kopplungspreis/Syzygienfreiheit; Q0 = Null-Defekt-Satz; SK = Frobenius-Koszul-Ungleichung 2g≤d+e. IDs wie `chatgpt-f2-kubik-m12-15.md` §2. Bei 10–15 kritische Länge 5m−1, bei 19 Länge 93.

| m | Restprofile nach K/K+/Q0; nach SK | Kürzester Weg | Belegart und Reichweite |
|---:|---|---|---|
| 10 | A₁₀; gleich | **Neuer kompakter Alternativweg:** binärer partieller Quadriklift, vier Bildräume, je 81 Ω-Basen, Matroid-Farbgraph widerspricht. | hergeleitet / nachgerechnet; bisheriger vollständiger Lean-Weg bleibt als sichere Alternative |
| 11 | A₁₁, E₁₁; gleich | A: einheitlicher straffer Farbabstieg (AS). E: nur k_H=11,L=21,u=1 oder 2; fester Y-Träger bei u=2. | AS und alte E₁₁-Schlüsse übernommen; neue Kurzreduktion hergeleitet; E₁₁-Schluss muss weiter in Lean übertragen werden |
| 12 | 12.1, 12.3; gleich | A: AS ohne 55. C: **(11,20) fällt allgemein**, damit Nr. 6 und 7 nicht nötig; übrige Fälle über alte C₁₂-Kette und #1974. | hergeleitet / übernommen; keine vollständige neue C₁₂-Kette |
| 13 | 13.1, .2, .3, .5, .7; nach SK nur .1, .2, .3 | .1/.2: gemeinsamer straffer Abstieg OA+RF. .3: neue Quadrikreduktion, alter beweglicher π′-Weg weiterhin nötig. | übernommen / hergeleitet; alter Gesamtweg mit Programmen gegengelesen, nicht in Lean |
| 14 | 14.1, .2, .3, .5, .7, .8, .9; nach SK nur .1,.2,.3,.7,.8 | .1/.2 gemeinsame straffe Maschine. .3 θ≥1. **.7/.8 beide k_H=14,L=27,ρ_H=1.** | hergeleitet / übernommen; .3, beide positiven n=5-Basen benötigen einen weiteren strukturellen Schluss |
| 15 | 15.1,.2,.3,.6,.9,.10,.12,.17; nach SK nur .1,.2,.3,.9,.10 | .1 Einrelationenrest (62 markierte Zeilen); .2 alter Vierstellen-Lift, Gegenlesung noch erforderlich; .3/.9/.10 positive Defekte, gemeinsame Reduktion. | übernommen / nachgerechnet / hergeleitet; kein vollständiger Ausschluss der Länge 74 |
| 19 | (2,0,0,0,3,6); gleich | K+ eliminiert alle positiven Defekte. Gemeinsamer binärer Abstieg plus Bildraumtest, Rang 20 statt 21. | übernommen / erneut nachgerechnet; kein kleinerer exakter Rang als Eingang |

**Kurzfazit.** Die drei Werkzeuge ergeben mehr als eine Bestandsliste. Im ersten Durchgang kommt ein bisher ungenutzter allgemeiner Quadrikpreis hinzu: In **jedem** verbleibenden kritischen Profil mit g=0, k=1 und d+e≤2 ist ρ_H≤1. Falls ρ_H=1, ist der quadratische H-Kern genau aus der einzigen linearen Relation erzeugt. Dadurch fällt ein früher viel bearbeiteter Teil von C₁₂ und der große k_H-Spielraum bei 14.8/15.10. Im zweiten Durchgang lässt sich der binäre Abstieg auf unsaturierte Null-Defekt-Fälle erweitern; A₁₀ erhält einen kurzen Alternativweg. Die alte 13.3-Kette wird noch nicht im Ganzen ersetzt.

---

## 1. Durchgang I: gemeinsamer arithmetischer und quadratischer Filter

### 1.1. Eingänge und volle Restliste

**Übernommen:**
- `chatgpt-f2-kopplungspreis-44-9.md` §§1–5, mit `opus-gegenlesung-kopplungspreis.md` #1977. Darin DIM bei s=0,
  m−8k=2g+3d+3e+h*, n=3k+g+d+e, dim S=2m−k−g;
  ρ_H=3n−k_H≤u_S≤d+q−ν, q≤g+d; k_H≤m.
  K+ bei g=0,ρ_H>0: ρ_H<d_Ω+q≤2d.
- Lemma F aus `a10-a12/opus-binaerer-schritt-m10-12.md` §§1–2 und `paket-lemma-f`: s=0, 2n≤m, direkte Quadratfaser J⊕a₁²J⊕a₂²J. Q0: d=0 ⇒ 6n=dim HP₂≤dim S; dann HP₁ hat Dimension 3n.
- `chatgpt-m15-frobenius-koszul.md` §1 und `opus-gegenlesung-frobenius-koszul.md` #1865: 3m≤dim SP₁≤3m+d+e−2g. Hier ist SK kein vierter selbständiger Spezialapparat, sondern die Zählung des Koszul-Multiplikationskerns zusammen mit Lemma F.

**Hergeleitet / nachgerechnet.** Vollständige Enumeration für k≥1 (bei 19 k≥2); DIM erzwingt k≤⌊m/8⌋. Die reine K/K+/Q0-Liste und ihre noch reichere SK-Fassung sind bewusst getrennt. Bei d>0,g=0 und ρ_H=0 gilt ρ_H≤2d−1 ebenfalls trivial. K allein enthält schon m≥9k+2g+d+3e. Im d=0-Fall Q0 liefert 2m≥19k+7g+6e. Alle Zahlen in `architecture.py`; keine Annahme eines kleineren binären exakten Ranges. Die arithmetische Enumeration startet bereits mit s=0, deshalb unterscheiden sich die Startzahlen von den alten Kubik-DIM-Tabellen.

| m | k,g,d,e,h*,n nach K, K+, Q0 und Lemma-F-Basis | SK entfällt? |
|---:|---|---|
| 10 | (1,0,0,0,2,3) | bleibt |
| 11 | (1,0,0,0,3,3); (1,0,1,0,0,4) | beide bleiben |
| 12 | (1,0,0,0,4,3); (1,0,1,0,1,4) | beide bleiben |
| 13 | (1,0,0,0,5,3); (1,0,0,1,2,4); (1,0,1,0,2,4); (1,1,0,0,3,4); (1,1,1,0,0,5) | die letzten zwei fallen |
| 14 | (1,0,0,0,6,3); (1,0,0,1,3,4); (1,0,1,0,3,4); (1,0,1,1,0,5); (1,0,2,0,0,5); (1,1,0,0,4,4); (1,1,1,0,1,5) | die letzten zwei fallen |
| 15 | (1,0,0,0,7,3); (1,0,0,1,4,4); (1,0,1,0,4,4); (1,0,1,1,1,5); (1,0,2,0,1,5); (1,1,0,0,5,4); (1,1,1,0,2,5); (1,2,1,0,0,6) | die letzten drei fallen |
| 19 | (2,0,0,0,3,6) | bleibt |

**Nachgerechnet:** Anzahl nach K/K+/Q0: 1,2,2,5,7,8,1; nach SK: 1,2,2,3,5,5,1. Alle verbleibenden Profile haben g=0. Insbesondere braucht man für die sieben Breiten keinen aufwendigen Sonderfilter für positive g. Das gilt nicht allgemein für größere Breiten. In den betrachteten Profilen mit k=1 ist d+e≤2.

### 1.2. Neuer H-Quadrikpreis für die kritischen positiven Profile (kurze Herleitung)

**Übernommen:** allgemeine Rahmennotation und Θ-Injektivität aus `chatgpt-restprofile-9-11.md` §0; Normalenkanäle und Fano-Kubiken aus #1977 §§2–3; formale Rangrechnung SK aus 15.1 oben. Sei g=0. Schreibe
```
k_H=dim HP₁, L=dim HP₂, ρ_H=3n−k_H,
c=m−k_H, T=ker(J⊗P₁→S), dim T=m+k,
T_H=T∩(HP₁⊗P₁), dim T_H=3k_H−L.
```
P_j bezeichnet jeweils den formalen homogenen Polynomraum an den Stellen, wo multipliziert wird; HP_j sind die ausgewerteten Räume.

**Hergeleitet.** Das Bild der formalen Multiplikation T⊗P₁→J⊗P₂ hat Dimension 3(m+k)−n (Kern genau die alternierenden Kreuzmatrizen eines h∈H). S=K′, daher C=SP₁ hat Dimension 3m+d. Der gesamte formale Grad-zwei-Kern auf J hat somit Dimension 6m−(3m+d)=3m−d. Da n=3k+d+e, liegen **genau e** zusätzliche Relationen außerhalb des Bildes von T⊗P₁.

Projiziere J⊗P₂ auf (J/HP₁)⊗P₂. Die Projektion des formalen Relationskerns hat Dimension höchstens
```
 3(dim T−dim T_H)+e,
```
weil die Vielfachen von T_H verschwinden und der zusätzliche Raum Dimension e hat. Daher gilt
```
 dim C ≥ dim HP₃ + 6c − 3(m+k−3k_H+L) − e.       (G)
```
Die linke Seite ist 3m+d. Entscheidend ist jetzt **dim HP₃≥3k_H**: Die drei Quadratmultiplikate von HP₁ sind Teilräume von HP₃ und direkt nach Lemma F, da HP₁⊆J. Das ist stärker als die bloße Fano-Schätzung in Astras alten Fällen, ohne einen weiteren geometrischen Eingang.

Einsetzen in (G) liefert
```
 3L ≥ 6k_H−3k−d−e,
 L ≥ 2k_H−k−⌊(d+e)/3⌋.                         (G1)
```
Andererseits liegen die 3n unabhängigen Koszul-Syzygien (s=0) in T_H, daher
```
 L ≤ 3k_H−3n.                                  (G2)
```
Speziell bei k=1 und d+e≤2:
```
 2k_H−1 ≤ L ≤ 3k_H−3n,
 also ρ_H=3n−k_H ≤1.                            (G3)
```
und deshalb

- bei ρ_H=1 ist L=6n−3 exakt; der gesamte quadratische H-Relationsraum ist R·P₁, dimensioniert durch die einzige lineare Relation R (Multiplikation eines nichtnulligen formalen Vektors mit Linearformen ist injektiv);
- bei ρ_H=0 ist L∈{6n−1,6n}; es gibt höchstens eine eigenständige quadratische H-Relation.

Das ist eine kurze gemeinsame **Polynompräsentation**, nicht nur eine numerische Verbesserung. Sie benötigt keine kleineren Ränge und keinen festen H-Raum. Die Herleitung benutzt keinen neuen Steigungsangriff; nur die kritischen Profile k=1 werden hier gefolgert.

Ergänzung (hergeleitet): Für allgemeines ρ_H ist das Bild der formalen Multiplikation ℛ⊗P₁→H⊗P₂ injektiv: Matrixform, jede Zeile eine H-Relation, formaler quadratischer Koeffizientenvergleich erzwingt Alternierung; Ma=0 ⇒ M=a×z mit z=f a und f∈W=0. Dies ist die Bemerkung nach (NS) im Kopplungspreis; #1977 hat diese Bemerkung nicht eigens gegengelesen. Im neuen Kernschluss (G3) wird sie nicht gebraucht, denn er benutzt nur die Dimension von Δ(H³). In der Arithmetikkontrolle darf sie als zusätzlicher Filter L≤6n−3ρ_H verwendet werden.

### 1.3. Konkrete Registernutzen (Pass I abgeschlossen)

**Hergeleitet.** Für g=0 gilt ℓ₀=d_Ω+q−u (Paarraum auf Y), 0≤d_Ω,q≤d. Bei d=1 und ρ_H=1 erzwingt K+ automatisch (d_Ω,q)=(1,1) und u∈{1,2}. Also genau dieselben zwei Fehlerlagen in E₁₁, C₁₂, bei 13.3,14.3,15.3 sowie 14.7 und 15.9, sofern ρ_H=1.

**Nachgerechnet** (`architecture.py`, local: zusätzliche notwendige, nicht hinreichende Filter durch T_H, (G), HP₃≥max(3k_H,L−u+3n), HP₃≤min(10n,3L,dim C), bei ρ_H>0 ≤10n−6, und k_H=m ⇒ HP₂=S, HP₃=C). Die Fano-Kubiken geben 3n über dem Y-Bild; dies bedeutet nicht, dass ihr normierter Standraum disjunkt zu S ist.

| Profil | k_H,L | zusätzliche Ω-Tupel (Anzahl, keine Zerlegungen) | Wirkung |
|---|---|---:|---|
| E₁₁ | (11,21) | 2 | (10,18) und u=0 fallen ohne alten Punktmomenttest |
| C₁₂ | (11,21), (12,23) | 2,8 | (10,18) **und (11,20)** fallen; letztere zwei alten Fälle Nr. 6 und 7 entfallen komplett |
| 13.3/14.3/15.3 | (11,21), (12,23), (12,24) | jeweils 2,8,8 | gemeinsame H-Präsentation; bei k_H=11 keine zusätzliche Grad-zwei-Relation, bei k_H=12 höchstens eine |
| 14.7 | (14,27) | 2 | exakt die zwei in Ziel B verbleibenden Hilfstupel; alter δ≤2-Sonderbeweis nicht nötig |
| 14.8 | (14,27) | 16 | **k_H=12,13 fallen**. Gleiche einzige lineare H-Relation wie 14.7; d=2 belässt größere Ω-Budgets |
| 15.9 | (14,27), (15,29) | 2,8 | einrelationaler bzw. relationsfreier Fall |
| 15.10 | (14,27), (15,29) | 16,27 | k_H=12,13 fallen ebenso wie bei 14.8 |

Die Tupelzählung vor den älteren Fehlerfiltern kann künstliche Tupel enthalten. Beispiel C₁₂: Das Paar (12,23) hat in dieser Rechnung acht notwendige Tupel, darunter einige, die bereits in `antigravity-c12-reste.md` §§4–5 entfernt werden. Die alte Nummernliste der tatsächlich nach diesen Eingängen verbleibenden C₁₂-Unterfälle bleibt für die Schlusskette verbindlich, nun ohne Nr. 6 und 7. (G3) erspart weder Nr. 1–5 noch Nr. 8.

---

## 2. Durchgang II: ein gemeinsamer binärer Abstieg, auch ohne HP₂=S

### 2.1. Null-Defekt-Satz und partieller Quadriklift (neue allgemeine Kurzform)

**Übernommen:** 13.5 §2 aus `moonshots/3213-fanokern/chatgpt-3213-modulprofil-13-5-ausschluss.md` und `opus-gegenlesung-binaerer-abstieg.md` Punkte 1–4. Bei d=0 gelten beide Brent-Fehlerfreiheiten und die gleiche Proportionalität der H-Pfade auf Ω; s=0; injektive H-Quadrikauswertung; S∩F^Ω=0. Beide ursprünglichen Faktoren α und β sind binär. Das Lean-Prädikat BinaryFrame benötigt hierfür eine β-Erweiterung; eine formale Basiswahl allein ersetzt diese nicht.

**Übernommen / hergeleitet.** Der H-Raum stammt aus dem folgenden linearen System über F₂, ganz unabhängig von HP₂=S:
```
 B_ν R_t(x)=η_t(B_ν)L_t(x) auf Ω (derselbe Skalar in beiden Richtungen);
 B_ν R_t(x)=P_t ρ_t(B_ν)(x) auf Y.
```
L_t(x), R_t(x) sind die ursprünglichen linken bzw. vertauschten rechten Pfadabbildungen. Die erste Richtung ist die Definition von H, die zweite folgt aus den Null-Defekt-Fehleridentitäten. Umgekehrt reicht die erste Richtung. Daher kann die Basis B_ν von H binär gewählt werden. Die 3n Zeilen ihrer Abbildungen sind unabhängig: ihre q-Auswertungen sind die 3n unabhängigen Elemente HP₁. Ergänze sie zu einer binären Rechtsdatenbasis J=HP₁⊕⟨τ_1,…,τ_c⟩ mit c=m−3n.

Definiere den **partiellen Liftsraum** B₀⊆A^*⊗F₂^c der Relationen des Komplements in S/HP₂. Für b=(b_{ij}) gilt
```
 ∑_{i,j} b_{ij} a_i τ_j = Q_b(a),   Q_b∈H⊗P₂.
```
Weil die H-Quadrikauswertung injektiv ist, ist Q_b eindeutig. Der Raum (b,Q_b) ist schon binär definiert. **Begründung (hergeleitet):** Hebe jedes Monom von Q_b zu einem J-Syzygie-Tripel mit den a_i h_ν∈J. Ausgangsgleichung plus die zwei fehlerfreien Brent-Identitäten ergeben auf Ω alle drei Koeffizienten der quadratischen Identität
```
 Σ_ν η_t(B_ν) Q_{b,ν}(L_t(X))
       = Σ_{i,j} b_ij L_{t,i}(X) R_t(X)(τ_j^right).
```
Auf Y ergibt der erste Fehler analog zur schon gegengelesenen 13.5-Konstruktion die zweite innere Richtung in der linearen Identität, nach Kürzen des linken Skalaren:
```
 Σ_ν ρ_t(B_ν)(X) Q_{b,ν}(P_t)
       = Σ_{i,j} b_ij P_{t,i} R_t(X)(τ_j^right).
```
Alle Koeffizienten dieser Gleichungen sind binär. Umgekehrt reicht Auswertung bei der generischen inneren Richtung, damit b eine Relation im Quotienten S/HP₂ ist; injektive H-Quadrikauswertung erzwingt Q_b. Es ist also derselbe lineare Abstieg wie 13.5, aber für **alle partiellen Komplementrelationen zugleich**. Dimension:
```
 δ=dim S−6n=2c−k−g,
 dim B₀=3c−δ=c+k+g=h*.
```
Die letzte Identität gilt bei d=0 aus DIM. Kein Satz verlangt, dass jedes a_iτ_j einzeln in HP₂ liegt. Für jedes b die Q_b linear zu wählen genügt.

**Augmentierte Ω-Zeilen (hergeleitet):** Auf einer binären Geraden mit Basis a,b′, Normalen N, H-Zeile η und binären Komplementwerten t(a),t(b′)∈F₂^c prüfe für jede Basisrelation b∈B₀ die obige quadratische Identität. Die zugehörige Liftkoordinate ist
```
 Σ_{i,j} b_ij b′_i t_j(a) + bil(Q_b^η)(b′,a).
```
Die Bilinearform ist durch die polynomialen Identitäten auf L alternierend. Die ganze Zeile enthält N⊗η und h* Liftkoordinaten, insgesamt 3n+h*=m+k+g. Θ-Injektivität verlangt diesen Vollrang. Für g=d=0 ist dies genau |Ω|=m+k. Die Punktkerne K_P (beide rohen Richtungen) sind direkt durch die alte Paritätsargumentation, auch wenn HP₂ ein echter Teil von S ist. Aus der Y-Identität folgen die entsprechenden Punktbedingungen für die Quadrikbilder modulo des linearen Komplementbildes am Punkt P.

### 2.2. Anwendung auf alle d=0-Reste

**Nachgerechnet.**

| Profil | n | c | δ | h*=dim B₀ |
|---|---:|---:|---:|---:|
| A₁₀ | 3 | 1 | 1 | 2 |
| A₁₁ | 3 | 2 | 3 | 3 |
| A₁₂ | 3 | 3 | 5 | 4 |
| 13.1 | 3 | 4 | 7 | 5 |
| 13.2 | 4 | 1 | 1 | 2 |
| 14.1 | 3 | 5 | 9 | 6 |
| 14.2 | 4 | 2 | 3 | 3 |
| 15.1 | 3 | 6 | 11 | 7 |
| 15.2 | 4 | 3 | 5 | 4 |
| 19.straff | 6 | 1 | 0 | 3 |

**Hergeleitet.** Bei 19 ist B₀=A^*, das ist der schon vorgelegte Bildraumtest. Bei A₁₀ und 13.2 ist B₀ eine Zweiebene in A^*, also binär in die Normalform ⟨X₀,X₁⟩ bringbar. Bei c≥2 ist B₀ ein Unterraum von 3×c-Matrizen: Eine neue vollständige Klassifikation dieser Räume wäre erforderlich (keine stillschweigende Beschränkung auf einzelne τ-Spalten). Die obige Form ist eine Spezifikation für einen späteren Bildraumtest, **nicht** der Ausschluss aller straffen Fälle.

### 2.3. Ein gemeinsames Festigkeitslemma für positive Defekte

**Übernommen:** Astra `codex-astra-e11-c12-f2.md` §4 sowie `chatgpt-c12-f2-e11-hebel.md` §§1–2. Dort wird der feste rechte Y-Raum für ℓ₀=0 und d_Ω=1 benutzt. Die folgende Form hängt weder an m noch n.

**Hergeleitet.** Sei g=0 und d_Ω=d. Dann C|_Y=S|_Y; die a-Multiplikatoren erhalten S|_Y. Interpolation nach den sieben Fano-Punkten zerlegt den Raum direkt. Das Paarbild (z,b₀z) der Y-Werte ist voll auf Y, weil S_Y+b₀S_Y=F^Y. Setze M_Y={f∈S_Y:b₀f∈S_Y}; dieser Raum zerfällt ebenfalls nach Punkten. Die lokale Dimension ℓ_P≥0 summiert sich zu ℓ₀=d_Ω+q−u.

Für einen Punkt mit ℓ_P=0 gilt die alte, aber jetzt punktweise formulierte Festigkeit: Die drei Teilräume U_c der generischen Zeilen seiner drei Rang-eins-Farbgruppen haben Dimensionssumme zweimal der Dimension D des Punktbildes. Innerhalb einer Gruppe sind die Zeilen unabhängig durch die vollrangige Paarabbildung. Aus Brent sind die drei rohen Pfadauswertungen wohldefinierte lineare Abbildungen auf diesem generischen Bild, und der jeweilige Kanal annulliert U_c. Keine Zeile liegt in allen drei Kernen, weil die drei binären Auswertungen die Quadratikkoeffizienten bestimmen. Die paarweisen Schnitte sind direkt in Summe (jede Schnittkomponente trägt genau in einem verbleibenden Kanal); ihre Dimensionssumme ist mindestens 2∑dim U_c−3D=D. Also zerlegen sie das Punktbild vollständig. Der rohe Pfadraum ist somit ein direktes Produkt der drei Kanalräume. Diese Kanalräume sind binäre Koordinatenschnitte; an einem festen P liefern sie einen **binären festen rechten Raum W_P**, dessen Skalarerweiterung die generischen rechten Zeilen an P spannt. Dasselbe beweist die globale Farbfassung bei ℓ₀=0 auch ohne d_Ω=d, dann aber ohne Einzelpunktfestigkeit.

Folgen:
- ℓ₀=0: alle W_P fest. Aus den enthaltenen H-Abbildungen ergibt sich ein einziger fester Raum D aller Abbildungen, die W_P auf P abbilden. Für E₁₁ u=2 ist die alte symmetrische Matrix N daher ein Element eines linearen Systems über F₂ (Astra §4); ein nichtnulliges Element kann schon über F₂ gewählt werden. Der bislang in Lean vorausgesetzte `IsConstMat` ist genau eine Instanz dieses Abstiegs. Anschließend erst die Fallunterscheidung nach dem Rang von N anwenden; sie entfällt durch das Lemma allein nicht.
- ℓ₀=1: **alle W_P außer einem** sind fest. Der Ausnahmeblock ist der einzige Ort des beweglichen Fehlers.
- Allgemein höchstens ℓ₀ außergewöhnliche Fano-Punkte. Bei d=1,ρ_H=1 erzwingt (G3)+K+ die Voraussetzungen d_Ω=d und ℓ₀∈{0,1} in allen kritischen Breiten automatisch. Für d=2 darf d_Ω=d nicht aus ρ_H=1 gefolgert werden.

Das ist die gemeinsame mathematische Fassung für die bisher einzeln beschriebenen festen Y-Räume. Kein neuer Abschluss von E₁₁ oder von 14.7/14.8 wird allein daraus behauptet. In der Lean-Architektur zuerst dieses Lemma schreiben und daraus `IsConstMat` mit der alten Dimensionsargumentation ableiten.

---

## 3. Durchgang III: Bildräume, zehnte Breite und Anschluss der alten Ketten

### 3.1. Neuer kurzer Alternativweg bei m=10

**Hergeleitet aus §2.1:** Bei c=1, h*=2 normalisiere B₀=⟨X₀,X₁⟩. Eine skalare Komponente der beiden Vektorquadriken ist nun Q=(Q₀,Q₁), modulo Eichung (X₀ℓ,X₁ℓ). Der Quotient hat Dimension 12−3=9. Eichung: die drei durch X₀ teilbaren Monome in Q₀ herausnehmen. Definiere W₀ als Raum mit Q(P)∈⟨(P₀,P₁)⟩ an allen sieben Punkten, W_P gestattet nur bei P einen Verstoß. Wegen der direkten K_P ist das Bild der sechs bzw. hier drei H-Koordinaten eine Summe von Teilräumen der W_P und eventuell W₀. Am Nullpunkt P=(0,0,1) heißt die Bedingung tatsächlich Q(P)=0, nicht „parallel zu einem beliebigen Punkt“.

**Nachgerechnet** (`partial_image.py`, alle 512 Quadriken): dim W₀=1, dim W_P=2 an sechs Punkten, am Nullpunkt 3. Die Quotienten nach W₀ sind genau die sieben disjunkten Fehlerkoordinatenräume, insgesamt Dimension acht. Daher lässt man in jedem lokalen Ein- oder Zweiraum alle Unterräume zu; ist W₀ nicht im Bild, zusätzlich alle Graphen zum W₀-Anteil. Ist W₀ enthalten, sind die Graphen unerheblich. Vollständigkeit wie beim m19-Bildraumtest.

Vor dem Rangtest: X₁Q₀+X₀Q₁ ist als H-Quadriklift-Kreuzrelation eine nichtnullige formale Kubik, da τ∉HP₁ und Lemma F jede lineare Annullierung eines J-Elements verbietet. Weil der Neun-Monom-Quadratteil injektiv auswertet, muss der gemischte Koeffizient irgendwo nichtnull sein. Der Programmfilter ist genau dieser Koeffizient. Nach Kompression auf Bilddimension j ergänzen Nullkoordinaten 3(n−j) Normalendimensionen wie bei m19.

**Nachgerechnet:** Bei n=3 (A₁₀) bleiben nach gemischtem Filter und Vollrang 3j+2 genau vier Bildräume der Dimension drei. Bei n=4 (13.2) bleiben 138 Bildräume (vier von Dimension drei und 134 von Dimension vier). Alle 142 Bildräume bestehen sogar die entspannte Zulässigkeit der vollständigen Zielscheiben im Spann aller möglichen Links-Rechts-Produkte. Der bloße Produktraumtest ist also zu schwach. Die vollständige mögliche H-Abbildungsschar hat erwartungsgemäß Dimension n.

**Kurzer Schluss A₁₀ (hergeleitet und nachgerechnet).** Bei d=g=0 ist das Verfahren straff (FB Satz 1′; Rahmenbrücke). Also |Ω|=11, drei Farben haben direkte Spannen. Jede Ω-Stelle hat links/rechts Rang zwei. Die neuen festen Rechtskoordinaten sind die 3n selbständigen Zeilen von B_ν und τ; deshalb sind auf einer binären Geraden mit kanonischer Basis a,b die beiden rechten Werte **vollständig bestimmt** durch η und die zwei τ-Werte u,v. Die polynomialen Gleichungen lauten
```
 Q^η(a)=(a₀,a₁)u,
 Q^η(b)=(b₀,b₁)v,
 pol(Q^η)(a,b)=(a₀,a₁)v+(b₀,b₁)u .
```
Da die Einschränkung von B₀ auf keine Fano-Gerade null ist, sind u,v eindeutig, wenn sie existieren. η=0 ist unmöglich: beide rechten Werte lägen dann in der eindimensionalen τ-Richtung, obwohl die Stelle rechts Rang zwei hat. Die augmentierte Zeile ist vom Rahmen unabhängig; Wiederholung desselben (Gerade,η) ist durch Θ-Injektivität ausgeschlossen.

Bei jedem der vier Bilder erzeugt das genau 15 mögliche Ω-Typen ohne Farbreihenfolge. Jede tatsächliche Liste von 11 Typen muss eine Basis der elf augmentierten Zeilen sein. Von den 1.365 Teilmengen je Bild haben jeweils 81 Vollrang. Sämtliche 324 Vollranglisten haben Endpunktrang 19 und Klassenrang 11. Die nackten Dimensionen tragen also noch keinen Widerspruch.

**Neues kleines Matroid-Lemma (hergeleitet).** Gegeben seien Endpunkttensoren e_i, und man suche eine Zuordnung zu den drei Farben, deren Tensorräume direkt summieren. Dann muss jede minimale lineare Relation der e_i monochrom sein: Würde sie mehrere Farben treffen, hätte jede Farbe für sich Summe null, also gäbe es eine nichttriviale echte Teilrelation. Insbesondere müssen die Elemente jedes Fundamentalkreises bezüglich einer greedily ausgewählten Vektorbasis dieselbe Farbe haben. Identifiziere sie (Union-Find). In einer Ω-Stelle müssen die drei Endpunkttensoren drei verschiedene Farben haben. Nach den Identifikationen bleibt also ein gewöhnlicher Graph, dessen Dreiecke zu drei verschiedenen Farben gefärbt werden müssen. Hat er eine Schleife oder ist er nicht 3-färbbar, ist die straffe Farbdirektheit unmöglich. Nur diese notwendige Richtung wird hier gebraucht.

**Nachgerechnet:** Bei **jeder** der 324 Vollranglisten scheitert der exakte Farbkonsistenztest (`partial_image.py`, drei Farben, kein Solver). Damit fällt A₁₀ durch den neuen Weg ohne Exaktheit irgendeiner kleineren Breite. Der Bericht ist eine Alternative zum bereits in Lean stehenden A₁₀-Weg; keine Forderung, dessen vorhandenen Formalisierungsbestand wegzuwerfen.

Für 13.2 ist derselbe kurze Filter vorbereitet (138 Bilder, 23–37 Ω-Typen pro Bild), aber deutlich mehr Vollrang-Teilmengen. `color4.cpp` ist der explorative Backtracking-Ansatz mit monotonen Rang-/Matroid-Filtern; der Lauf wurde im ersten Bild abgebrochen, keine vollständige Aussage daraus. Hier bleibt OA+RF der kurze vorhandene Weg relativ zu den vorhandenen Belegen. Der neue A₁₀-Weg demonstriert, dass derselbe Teilabstieg und Bildraumtest auch bei HP₂≠S sinnvoll ist.

### 3.2. Alte Abschlüsse, die derzeit bleiben

**Übernommen (Fundstellen und Abhängigkeiten):**
- **A₁₁/A₁₂:** Astra `a10-a12/codex-astra-a11-a12-f2.md` (AS) §§2–6, Rahmenbrücke `opus-lean-rahmenbruecke.md`, #1699, #1974. Ein straffer Farbabstieg erledigt die abstrakten Daten für 8≤m≤12. Keine Untergrenze R₂(11)=55 oder ähnliche Induktionshypothese im Test; der alternative Fable-Satz-3-Weg braucht sie, daher für einen gemeinsamen Eintrag hier nicht wählen.
- **A₁₃/13.2:** AS + OA (`opus-moonshot-a13-f2.md` §§1–2,4) + RF (`chatgpt-a13-restfall.md`; #1962), straffe Kette #`chatgpt-straffe-kette-13-3.md` Teil 1. Dies behandelt die **straffen** Daten unabhängig von n. Die alte gesonderte Modulprofilrechnung 13.5 entfällt ohnehin mit SK. 
- **14.1/14.2 und θ=0 von 14.3:** `chatgpt-typ-3000.md` §§1–4, `chatgpt-typ-4001.md` §1, Gegenlesung #1967. S1 über Schnittstabilität (straffer Quotient bleibt straff bei g′=0), B-040 und die abstrakten straffen Ausschlüsse bei 11–13. Keine 55, 60, 65 nötig. Für kleinere Breiten bis 10 bleiben die entsprechenden bekannten Ränge bzw. straffen Ausschlüsse als Eingänge; Restbreite 2 verwendet die Literaturzahl 11. Der Kapazitäts-/Einrelationentest bleibt, da c>1 und B₀≠A^*.
- **E₁₁:** Astra `codex-astra-e11-c12-f2.md` §§4–6 (u=2), Nachtrag E.6–E.8 mit Opus #1733; u=1 über `chatgpt-e11-f2-letzter-datensatz.md` §§2–5. Der neue K/G3-Einstieg ersetzt §3 (k_H=10), die u=0-Fälle und überzählige Ω-Unterfälle. Festigkeit aus §2.3 ersetzt die separate Rekonstruktion des konstanten N. Der Rang-eins- und Rang-drei-Schluss, sowie der Dreirechtsformen-Projektionstest (216 Muster) bleiben.
- **C₁₂:** K/G3 löscht Nr. 6 und Nr. 7; die alte E₁₁-Methode bleibt bei Nr. 4,5,8 und der Projektion auf ⟨2,2,3⟩ relevant. Für Nr. 1–5,8 weiter die Fallkette, die in `opus-gegenlesung-m12-ohne-e11.md` K5a–g nachgeführt ist; zwei korrigierte Einsetzstellen. K5e: Restbreite 2 statt angeblich 55; K5f: neue Schranke 18 im j1-Lauf. Eingänge R(9)≥45, R(2)=11 (Literatur, in Lean derzeit nur 10), R(1)=6. Nach #1974 ist die C₁₂-Kette logisch unabhängig von der Nichtexistenz E₁₁; die gemeinsame lokale Methode wird dennoch benötigt. Der Projektionsschritt der zwei C₁₂-Lifts ist nur nachgelaufen. Einzelne andere Fallprogramme unabhängiger Nachbau #1956.
- **13.3 θ≥1:** Alle π′=1–5 im Stand #1947/#1952 und der Gegenlesung von Opus' π′=3-Zweig (0,0,1) behandelt. `chatgpt-13-3-ohne-fuenfundfuenfzig.md` und `chatgpt-13-3-punktdirektheit.md` mit #1942 entfernen 55 und 60 als genaue Rangeingänge; die profilweisen C₁₂-Schlüsse bleiben als Struktureingang. Neuer (G3)-Einstieg und die feste Ausnahme-Punktform verkleinern die Liste der H-Relationen, **ersetzen nicht** die Paarzählung, die Defektklassifikation oder die gemeinsamen Ω-Hebungen. Diese Register müssen aus der kleineren Eingabeliste neu generiert und auf Vereinfachung geprüft werden, bevor man sie in Lean portiert.
- **15.1:** straffer Einrelationenrest aus `chatgpt-typ-3000.md` §5 und `opus56-moonshot-m14-m15.md` §7: 62 markierte Datensätze nach (Q). Kein neues Ende. **15.2:** `chatgpt-typ-4001.md` §§2–5, zwei Rang-12-Bedingungen und Vierstellen-Lift, 96 affine Familien je Datensatz, kein Treffer. #1967 hat die Programme nachgelaufen, aber die 15er-Herleitung ausdrücklich nicht gegengelesen. Unter dieser Übernahme fällt auch die θ=0-Lage von 15.3. **15.3,15.9,15.10** bleiben im Nichtstraffheitszweig.
- **14.3 θ≥1, 14.7/14.8:** Die Abhängigkeiten in `opus-m14-f2-lage.md` §§3–5 bleiben für die positive Kette. 14.3 besitzt eine Kernebene statt der Kerngerade bei 13.3; zwei alte Abschlussbilanzen haben nur Gleichheit. Für 14.7/14.8 ist k_H jetzt einheitlich 14; die binäre Auswertung in 15 Normalenkoordinaten ist nicht surjektiv. Ziel B (`chatgpt-14-7-ziel-b.md` §6) verlangt rechten Ω-Rang ≥15 bzw.16 je Fall; der lineare H-Preis löst dies nicht. Die 14.8-Variante braucht ein korrektes Ω-Fehlerbudget bei d=2; darf nicht wie d=1 behandelt werden. Für 14.7 und 14.8 genügt beim Linienschnitt das kleinere Profilbudget; die alte 65- und 60-Abhängigkeit kann dort reduziert werden, beim Dreierschnitt ist die 55 nach aktueller Karte nicht ersetzt.
- **19:** `chatgpt-m19-f2-kopplungspreis-abschluss.md` §§2–4 (im Pin vorhanden, Gegenlesung dieses Gesamtberichts noch nicht übernommen). Gemeinsamer binärer Abstieg, voller Bildraumtest: 1.372.947 Bilder, 1.325.212 mit gemischtem Rang drei, Rang höchstens 20 statt 21. Der Prüfer `m19-image.cpp` läuft erneut gegen die Referenz. Keine kleinere Breite als Rang-Eingang. Die 39 alten positiven Hilfszeilen müssen nicht formalisiert werden.

### 3.3. Genaues Abhängigkeitsbild für den Eintrag

**Hergeleitet / übernommen.** Es ist günstiger, nicht eine einzige Rang-Induktion zu formalisieren. Gemeinsame Rahmenmodule gefolgt von drei unabhängigen Pfaden:

```
Frobenius-Rahmen + DIM + K/K+/Q0/SK + (G3)
    ├─ straffe Typen: binäre Farbräume / partieller Lift
    │      ├─ A10 (alter Lean-Weg oder neuer Bildraum+Matroid-Test)
    │      ├─ A11/A12 (AS), A13/13.2 (OA+RF), 14.1/14.2 (Typ + Schnittstabilität)
    │      └─ 15.2 (Vierstellen-Lift; Gegenlesung), 15.1 (62 Zeilen)
    ├─ positive Typen: ρ≤1, H-Quadrikbudget, fester Y-Träger / Ausnahmeblock
    │      ├─ E11 (alter Schluss), C12 (Nr. 1–5,8; Nr.6,7 entfallen)
    │      ├─ 13.3 (π′-Kette, keine 55/60 als Rangvoraussetzung)
    │      └─ 14.3/14.7/14.8, 15.3/15.9/15.10 (weitere Lücken)
    └─ 19 (K+ + voller Null-Defekt-Abstieg + unabhängiger Bildraumtest)
```
Ränge 11/12 dürfen im Code-Paket separat kommen. Der allgemeine Preis und der 19er brauchen keine der langen E11/C12/13.3-Ketten. Die straffen m≤14-Wege können über die abstrakten AS/OA-Daten abgesichert werden, ohne E₁₁ zu einem globalen Flaschenhals zu machen. Die kritischen Schnitte bei 15 bleiben profilabhängig; eine weitere Abhängigkeitsinventur empfiehlt sich dort nach dem mathematischen Anschluss, nicht vorher.

---

## 4. Gemeinsame Lean-Lemmata, nach geschätztem Aufwand

**Vermutet (Aufwand, nicht gemessene Zahl laufender Sitzungen).** Einziger gemeinsamer Definitionssatz: dieselbe generische Rahmung und dieselben Größen in allen Modulen. Vermeide parallele Definitionen von u und u_S und von β-/α-Binarität.

| Reihenfolge | Modul / kurzer Satz | Lean-Aufwand und Verwendung |
|---:|---|---|
| 1 | **Arithmetik aus DIM, K, K+, Q0, SK**. Profile als notwendige endliche Liste, nicht als große Tabellendatei. | gering nach Portierung der Analysissätze; die Endlichkeit ergibt sich aus m−8k≥0. Ein gemeinsamer Filter für alle sieben Breiten. |
| 2 | **Formaler Multiplikationskern** im Grad zwei; projizierter Relationspreis (G), HP₃≥3k_H aus Lemma F; (G3). | gering bis mittel: Rang-Nullität, Komplementprojektion, alternierende 3×3-Matrix; sehr viel lokale Algebra entfällt (C12 Nr.6/7 und k_H-Register). |
| 3 | **Frobenius-Relationsabbildung**, Injektivität, K; allgemeine Syzygienfreiheit NS, K+. | K mittel (#1977 Teil 2 nennt vier Bausteine), NS/K+ mittel bis höher: Koeffizientenvergleich, binäre Fano-Kubiken, beide Brent-Fehlertripel. Macht 19 und alle d1-Relationenränder kurz. Ist parallel beauftragt. |
| 4 | **BinaryFrame mit β**, Null-Defekt-H-Abstieg und partieller Liftsraum B₀. | mittel: ein einziges skalarerweiterbares lineares Gleichungssystem und ein allgemeines Hebungslemma (polynomiale Koeffizienten, nicht Spezialisierung). Danach dieselbe Schnittstelle für A10, alle straffen Typen und 19. |
| 5 | **Lokale feste Y-Träger / Ausnahmeblock** aus d_Ω=d und ℓ_P=0. | mittel: drei Farbprojektionen, direkte Paarschnitte, Interpolation; ersetzt das bewegliche N-Argument in E11 durch ein binäres lineares System. Für ℓ₀=1 unmittelbare Lokalisierung, kein neuer Satz über den fehlenden Block. |
| 6 | **Bildraum-Kompression** (Eichung, Kernkoordinaten, sieben lokale Räume plus gemeinsame Linie), Linienrestriktion und augmentierte Zeile. | mittel: ein dimensionsparametrisches endliches Ranglemma und danach zwei konkrete Checker-Instanzen (A10 und 19). Bei A10 kommt der Matroid-Farbgraph hinzu, dessen Rechenzertifikat nur 324 Listen umfasst. A10 muss nicht neu formalisiert werden, weil der bestehende Lean-Weg bereits da ist. |
| 7 | **Straffer Farbraum und Schnittstabilität**; abstrakter AS/OA-Abstieg und Quotientenlemma Q. | höher: gebraucht für A11–A15 ohne neue Bildraumtests bei c≥2. Ein gemeinsames Modul statt fünf fast gleicher Profile. |
| 8 | **Positiver Klassen-/Hebungsraum** für d1 und d2; E11/C12 lokale Fehlerklassifikation, Paarbasis/K5, Satz P/P′, gemeinsame Auswertung. | am höchsten: weiterhin der Kern der 13.3-Kette und der 14/15-Reste. Erst mit den schärferen einrelationalen / quadratischen Eingängen neu schneiden. Keine Vollständigkeit einer vereinheitlichten Fallmaschine behauptet. |

Ziel für den nächsten Lean-Schritt: (G1)–(G3) sehr früh als gemeinsames Lemma formalisieren, dann den bisherigen E11/C12-Kubiktest gegen dieses Lemma austauschen. In der mathematischen Forschung zuerst die ρ_H=1-Fälle mit d=1 gemeinsam an der einzigen Y-Ausnahme bzw. an den festen W_P angreifen. Die d=2-Fälle haben jetzt dieselbe kleine H-Präsentation, aber brauchen zusätzlich die größeren Ω-Budgets. Für 15.1 bleibt die alte straffe Einrelation als eigenständige Lücke.

## 5. Reproduktion und Abbruch

**Nachgerechnet.** ZIP enthält `architecture.py` mit vollständiger Profil-/lokaler Budgetenumeration, `partial_image.py` mit allen partiellen Bildraumtests und A10-Farbgraph, den übernommenen m19-C++-Bildraumprüfer als separate Datei, zugehörige Referenzen und `run.sh`. Voller Lauf mit gesetztem PYTHONSAFEPATH=1 und Referenzvergleich: 4,139 s, Rückgabecode 0. `architecture.json` und `options4.txt` werden deterministisch erzeugt. Der nicht abgeschlossene explorative `color4.cpp`-Lauf für 13.2 ist im ZIP als optionaler, nicht in run.sh enthaltener Versuch dokumentiert; kein Ergebnis daraus verwendet. Alte beweistragende Prosa-Eingänge stehen mit Fundstellen im Bericht und werden nicht als neue Rechenläufe ausgegeben.

Nach den drei Durchgängen: neuer A10-Alternativweg, scharfer gemeinsamer H-Relationsfilter, binärer partieller Abstieg und punktweises Festigkeitslemma. Für die weiterhin fehlenden mathematischen Abschnitte bei 14/15 und für die lange formale C12/13.3-Kette kein Anspruch auf eine Ersetzung, bevor die neuen Register und Hebungslemmata vollständig gegengelesen sind.
