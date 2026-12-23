Außerhalb der Stufen, ungeprüft, kein Status.

# Profil 14.8: D=4, Sättigung der Fano-Punkte und der gemeinsame Normalenschlüssel

Dot (ChatGPT), 23.12.2026.

**Lesestand.** [b4c79357315765726aa53fe6898a9f2993041d0b](https://github.com/Justus42/matmul-rank-n2m/commit/b4c79357315765726aa53fe6898a9f2993041d0b), Merge #2020, erster Hauptliniencommit von main mit `erkundung/char2-allgemein/auftrag-chatgpt-14-8-d-vier.md`. Erster Elterncommit d5351f2ebbfbc188d3afcda5cc84a5692451bab9 ohne Datei (HTTP 404). Einführungscommit des Zweigs 768087e9136b5b21f4d212ae090f7d05f0d7c186; Tree-SHA beider Stände identisch 4aab91231c3b39ab508c121beaafb81faad74f9d. Die Auftragsdatei und die Berichte wurden am Merge gelesen. Keine Repo-Änderung, kein Lean-Lauf.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **(2,2,4) ausgeschlossen.** | hergeleitet und nachgerechnet, §§1–7 | alle zulässigen konstanten Dimensionen; tatsächlich h=6,7 als letzte Möglichkeiten |
| (2,2,1) offen | hergeleitet/nachgerechnet, §§1–3,8 | h=6 linear: 27 von 47 Bahnen nach dem letzten gelockerten lokalen Preis; h=7 noch nicht durchgezählt; h≥8 ausgeschlossen |
| (2,2,2) offen | hergeleitet/nachgerechnet, §§1–3,8 | h=6 linear: 560 von 564 Tafeln nach gemeinsamem Ausgabelift; h=7 nicht durchgezählt; h≥8 ausgeschlossen |
| (2,2,3) offen | hergeleitet/nachgerechnet, §§1–3,8 | h=6 nur lineare Bewegung mit nichtreinem Y, 564 Tafeln nach gelockertem Lift; h=7 nur Sättigungsdimension sieben; h≥8 ausgeschlossen |
| **Neuer Sättigungssatz: h≤8.** Für Sättigungsdimension ≥7 gibt es nur 1784 normalisierte notwendige F₄-Punktmuster: 1456 mit Dimension sieben, 328 mit Dimension acht. | hergeleitet/nachgerechnet, §2 | alle vier Tupel; die Muster sind keine Verfahrenszahlen und keine vollständigen Isomorphieklassen |
| **Drei lineare Syzygien in U ⇒ höchstens eine feste rohe Normalsyzygie.** | hergeleitet, §4 | straffer Kubikkern RP₂, Rang drei von R, U der Dimension vier, enthält Q_R |
| **Gemeinsame Nullfarbe:** zwei unabhängige Rang-eins-Transporterkoeffizienten mit derselben Rechtsform erzwingen in mindestens zwei Y-Blöcken verschiedene innere Formen dieser Rechtsform. | hergeleitet, §3 | jedes D=4-Tupel; keine algebraische Linearisierung des ganzen Verfahrens |
| h=7,u=4: nach der Sättigungsgeometrie nur zwei Typen aus 144 Mustern; drei kanonische binäre Außenlagen, sieben Residualmodelle; 108 letzte Polynomtafeln, danach keine zulässige gemeinsame Ω-Maske am Punkt 7. | hergeleitet/nachgerechnet, §§6–7 | voller Ausgaberang 19, mit vier sichtbaren Schlüsselkoordinaten |

**Kernaussage.** Der neue Weg beginnt nicht mit einer Aufzählung aller 7- oder 8-dimensionalen binären Transporterräume. Die 23 reinen τ-Richtungen bestimmen einen festen Raum B. Bei einer einzigen nichtbinären Farbe kann man H in eine sehr kleine Normalform bringen und sämtliche weiteren Transporter abschätzen, welche B punktweise respektieren. Das liefert eine Sättigungsdimension von höchstens acht. Die hochdimensionalen Fälle zerfallen in wenige geometrische Arten von Rang-eins-Abbildungen. Bei u=4 ist Y ganz rein; dadurch fallen fast alle höheren Koeffizientenspannen bereits in Prosa, und für den letzten Siebenerraum genügt eine binäre Polynomtafel mit zwei Fehlerkanälen. Die übrigen u haben noch echte Y-Fehler, und diese dürfen dort nicht wegquotientiert werden, als wären sie rein.

## 0. Eingänge (übernommen)

Alle Pfade ohne weiteren Vorsatz unter `erkundung/char2-allgemein/`.

- `chatgpt-14-8-bueschel.md` (D) §§0–5, `opus-gegenlesung-14-8-teil.md` (#2016), insb. K1: m=14, r=69, n=5, g=h*=s=e=0, d=2, k_H=14, S=HP₂, C=HP₃; die einzige H-Zeilenrelation R hat Rang drei generisch und an beiden F₄-Nichtbinärfarben. Quadratischer/kubischer Formalkern RP₁/RP₂ generisch. An der F₄-Farbe: 27-dimensionales S und k_H=14, also weiterhin quadratischer Formalkern RP₁; der kubische Formalkern muss dort nicht derselbe sein. j(B')≤0,1,3 für dim B'=2,3,4, sofern B'⊂HP₂ Q_R enthält, nach D §3.
- `chatgpt-14-8-d-eins.md` (DE) §§1,4,5; `chatgpt-14-8-u-zwei.md` (UZ) §§1,3,6: die Definitionen der binär festen Rohsyzygien K₀,K₁, ihre Teilbarkeit, der Normalen- und Brent-Lift. Deren Ausschlüsse der D=3-Tupel werden übernommen, nicht neu gegengelesen (laut Auftrag gehen diese zwei Berichte gebündelt zur Gegenlesung). Die neue Rechnung leitet die für D=4 geänderten Räume ab.
- `chatgpt-bueschel-14-7.md` (B) §§2.1–2.3; `chatgpt-bueschel-r2.md` §4 mit `opus-gegenlesung-bueschel-14-7.md` K1/K2: rohe Normalendecodierung, Frobeniusrelationslift, gemeinsamer quadratischer Fehler mit Rang-eins-Eigenlinienargument. Keine Annahme konstanter ξ.
- `chatgpt-restprofile-9-11.md` §0, §3 (14)–(17); `chatgpt-14-7-ziel-b.md` §2; `opus-m14-f2-lage.md` §§1–2 und `chatgpt-f2-architektur.md` §1.2: Rahmenidentitäten, F^Y=S_Y+b₀ S_Y, ℒ, U, Formalkerne. `erkundung/a10-a12/opus-binaerer-schritt-m10-12.md` §1 (Lemma F), `erkundung/a10-a12/fable-beweisarchitektur.md` §8 (Lemma D) via D/B: nichtbinäre Spezialfarben, Q_R∈U.
- `erkundung/moonshots/3213-fanokern/gegenlesung-paarzahl.md` (GP) §§3.4,4: einzige Relation der Fano-Quadriken, Hamming-Relationspreis, D₄-Blockzerlegung, Basiswechsel innerhalb gleicher Linksmatrizen. Dort gelten auch die hier benutzten Graphpaar-/Dreierformen. `fable-beweisarchitektur-m13.md` §§3–4,6: Produkt- und Pfadspann.
- B-040 in `erkundung/stand.yml`: untere Schranke 69 bei m=14 über jedem Körper. Damit sind in einem hypothetischen 69er alle 69 Produktfaktoren unabhängig. Kein exakter kleinerer binärer Rang 55, 60 oder 65 ist neuer Eingang.

Notation: F=F₂(v₁/v₀), bei Bedarf mit Konstantenkörpererweiterung. A=F₂³, X=F₂¹⁴. Ursprüngliche Faktoren A_t,B_t,C_t. ℓ_t(z)=A_t z, ρ_t(z)=B_tᵀJ₂z; J₂ tauscht die beiden Koordinaten. H(v) ist der Raum G:X→A mit ℓ_t(v)×Gρ_t(v)=0. H₀ ist der binär konstante Kern aller Koeffizientenbedingungen, c=dim H₀≤4. V_H bezeichnet den kleinsten binär festen Koeffizientenspann mit H(v)⊂V_H⊗F; h=dim V_H. K=ker([C_t]_t), U_r=K∩F₂^Ω, dim U_r=u. U ist der im bewegten Rahmen normierte Raum. W_G(z)_t=ℓ_t(z)×Gρ_t(z). P_j in §§1,4 ist der formale homogene Raum, entweder in z (zwei innere Koordinaten) oder in X₀,X₁,X₂ (drei äußere Koordinaten), wie angegeben. Die beiden Begriffe S und s werden nicht geändert. B* bezeichnet weiter unten eine reine Potentialhülle, B_pur den festen tatsächlichen reinen τ-Raum.

**Belegart:** Alle mathematischen Absätze der §§1–8 sind hergeleitet, wenn nicht ausdrücklich als übernommen, nachgerechnet oder vermutet bezeichnet. Rechnerregister sind notwendige Modelle, keine Faktorliste eines 69ers. Keine Übernahme eines vermuteten Ausschlusses aus Teil 2 der Gegenlesung.

## 1. K₁, die Y-Bilanz und der feste Raum B_pur (Ansatz I)

### 1.1 Der rohe Fehlerraum

Für jeden konstanten G gilt W_G∈K³⊗P₂(z) nach Brent: die Ausgabesumme ist die Kontraktion der mit zᵀJ₂z=0 multiplizierten Identität. Auf Y hat ℓ_t(z)=κ_t(z)p_t, κ_t binär linear, p_t binärer Fano-Punkt. Definiere binär fest wie DE §1:
```
K₀ = {k∈U_r³ : ℓ_t(z)·k_t=0 identisch}
K₁ = {T∈K³⊗P₁(z) : ℓ_t(z)·T_t(z)=0 identisch,
                         κ_t(z) | T_t(z) auf Y}.
```
Für G∈H(v) gilt W_G=(v×z)T, T∈K₁⊗F. Der Faktor κ_t auf Y bleibt nach Division erhalten (Teilerfremdheit). Auswertung T(v) liefert nach Rahmenskalierung eine lineare Syzygie von ℒ, ihr Kern ist genau (v×z)K₀; Auswertung eines konstanten k liefert injektiv eine Syzygie von U. Somit:
```
b := dim K₀ ≤ j(U);
dim K₁ ≤ j(ℒ)+b.
```
Insbesondere gilt W(V_H)⊂P₁(z)K₁ als fester Koeffizientenraum. Das folgt, weil die rechte lineare Bedingung für jedes H(v) gilt und damit auch für den kleinsten festen Spann. Für u=4 werden alle Y rein (§1.2), ℒ=U und effektiv K₁=P₁(z)K₀: T(v)_Y=0 und T_t(z)=κ_t(z)k'_t impliziert T_Y=0, dann beide Koeffizienten in K₀.

| u | Ω/Y | ℓ₀=4−u | j(U) höchstens | dim K₁ höchstens | c mindestens zunächst |
|---|---|---:|---:|---:|---:|
| 1 | 20/49 | 3 | 0 | 3 | 2 |
| 2 | 21/48 | 2 | 0 | 3 | 2 |
| 3 | 22/47 | 1 | 1 | 4 | 1 |
| 4 | 23/46 | 0 | 3 | 6 | 0 |

(D §3.3, eigene Einsetzung). Der Rang der Ausgabematrix C_Ω ist in allen Fällen 19. Eine sechsdimensionale Koeffizientenspanne folgt aus dieser Rechnung **nicht**, anders als bei D=3.

### 1.2 23 statt 24 reine Richtungen

d_Ω=2 ⇒ dim C_Y=29−u−2=27−u=dim S_Y, also direkte Punktzerlegung. GP §3.4 liefert ∩ Z̃_p=0 und die direkte Summe der lokalen Pfadspannen Z_p; GP §4 liefert Graphpaare (P), gerade Dreier (C₃) und Einzelblöcke (S₁).
```
y=50−u, dim V_Y=27−u,
2P+3C₃+S₁=50−u, P+2C₃+S₁=27−u,
P+C₃=23, C₃+S₁=4−u.                                  (1)
```
Diese Blockzahlen gelten unabhängig von einer maximalen Paarbasis. Jeder Graphpaarblock und jeder gerade Dreier liefert genau einen unabhängigen reinen τ_{p,x}, x∈X, mit Gx∥p für jedes G∈V_H (UZ §1.3, DE §2.2, polynomiale Identität in v). Die 23 sind unabhängig, weil die ursprünglichen Produktfaktoren unabhängig sind und die Blocksummen disjunkt gebildet werden. Setze
```
B_pur = span{p⊗x : diese 23 Blockrichtungen} ⊂ A⊗X,
dim B_pur=23.
```
Der Kern der Pfadabbildung auf dem Y-Produktspann ist genau τ(B_pur) nach (1). Nach Brent liegt τ(B_pur) im Bild des Annullators von C_Ω: umgekehrt liefert jede Ausgabekombination, die C_Ω annihiliert, einen τ-Vektor im Y-Spann. Beide Dimensionen sind 42−19=23. Also B_pur=(im C_Ω)^⊥ unter der üblichen Produkt-/Ausgabepaarung. Insbesondere ist er binär fest.

Für alle u definieren wir den **Sättigungsraum**
```
B_p = {x : p⊗x ∈ B_pur},
V_sat = {G∈Hom(X,A) : G(B_p) ⊂ <p> für alle p∈F₂³\0}.       (2)
```
Er ist binär fest. Die B_p sind die saturierten, nicht notwendig die wirklich gewählten farbmarkierten Paarspannen. Die Inklusion V_H⊂V_sat gilt auch für saturierte B_p: aus Normalendecodierung auf H(v), anschließend Koeffizientenvergleich, folgt im(a×G)⊂im C_Ω für alle G∈V_H. Paarung mit B_pur gibt (a×Gx)·p=0 für alle a, somit Gx∥p. Alternativ ist das direkt aus der linearen Fortsetzung der 23 reinen Blockrichtungen ersichtlich. Dies benutzt nicht, dass die Y-Stellen selbst alle rein sind.

Bei u=4 gilt C₃=S₁=0, P=23. Jedes Y-Produkt besteht aus der reinen Richtung seines Graphpaares und einer inneren Linearform, also W_{G,Y}=0 für alle G∈V_H. Für u<4 bleibt ein Zusatzblockbudget 4−u, nicht 3−u oder 5−u.

## 2. Neuer endlicher Sättigungssatz bei einer F₄-Farbe (Ansatz I, Fortsetzung)

### 2.1 Normalform und nur fünf Defizite

Spezialisiere bei v=(1,ω), ω²+ω+1=0. Nach D §2.1 samt K1 liegt dort ein fünfdimensionales H mit injektiver gemeinsamer Auswertung von X und genau einer Zeilenrelation vom Rang drei vor. Die spezielle Basis von H wird **über F₄** so gewählt, dass R=(X₀,X₁,X₂,0,0). Die äußeren Koordinaten bleiben binär; nur die fünf Labelkoordinaten werden gewechselt. Damit ist X_{F₄} der 14-dimensionale Hyperraum
```
X = { (x₁,…,x₅)∈A⁵ : (x₁)₀+(x₂)₁+(x₃)₂=0 }.
```
Auf dem Fano-Punkt p liegen die vollen reinen Rechtsmöglichkeiten p⊗D_p^max, D_p^max={l∈F₄⁵ : p·l_{1..3}=0}, dim 4.

Sei V′⊇H irgendeine weitere Transporterfamilie, die die 23 reinen Richtungen respektiert. Dann liegt B_pur in der reinen Hülle B(V′) aus p⊗p⊗D_p(V′). Die Fano-Quadriken haben genau die eine Relation, also
```
dim B(V′)=28−Σ δ_p−I,
δ_p=4−dim D_p(V′),
I=dim ∩_p D_p(V′) ≥0.                                (3)
```
Damit Σδ_p+I≤5. Mindestens zwei der sieben Punkte sind voll (δ_p=0). Für die tatsächliche Sättigung (2), und auch für zwei unabhängig gewählte zusätzliche Gs, darf man diese zwei Punkte mittels eines binären äußeren GL₃-Wechsels auf 1,2 normieren. Den R-Normalrahmen kann man anschließend durch Labelbasiswechsel wiederherstellen. Keine Wahl über einem unbekannten Funktionskörper ist für die endliche Rechnung nötig.

### 2.2 Vollständige Erzeugung von einem zusätzlichen G

Im eben genannten Modell hat Hom(X,A)/H Dimension 42−5=37. Es wird konkret durch 45 Einträge von fünf 3×3-Blockmatrizen, modulo den drei a⊗R-Vertretern und den fünf Skalarmatrizen, dargestellt. Ein zusätzliches G erzeugt an p ein 2×4-Auswertungsbild D_p^max→A/<p>. Sein Rang r_p ist die verlorene reine Punktdimension. Aus (3) folgen r_1=r_2=0 und Σ r_p≤5; r_p∈{0,1,2}.

Für r_p=0 setzt der Prüfer beide Zeilen des 2×4-Bildes null; für r_p≤1 wählt er eine der fünf möglichen F₄-Annullatorgeraden (eine lineare Gleichung auf beiden Zeilen); r_p≤2 fordert nichts. So sind alle Fälle durch lineare Gleichungen im 37er-Raum erfasst. Dabei wird eine Obergrenze des Ranges benutzt, nicht behauptet, dass jede gewählte Gleichung exakt getroffen wird. Danach wird der wirkliche Rang erneut gemessen, und (3) mit I exakt berechnet. Die Aufzählung von Elementen der resultierenden linearen Räume bis auf nichtnullige F₄-Skalare ist vollständig. Zwei volle Punkte sind in allen Fällen auf 1,2 normiert. Das umfasst sämtliche ursprünglichen Konfigurationen bis zu diesem Koordinatenwechsel, aber die Anzahlen sind keine Isomorphiezahlen.

**Nachgerechnet** (`sat/gen.py`, `enum.cpp`, `sat.cpp`): 7457 unterschiedliche Kerne der linearen Bedingungen, größte Dimension 10. Insgesamt 3 637 636 verschiedene gewählte Projektivrichtungen modulo H nach globaler Skalarnormierung; der Zählraum enthält auch Richtungen, die erst im Preisfilter fallen. Das einzige B(G)≥23 hat genau Rang 23 oder 24; es gibt 1 535 845 unterschiedliche zugelassene Punktmasken, davon 2605 mit Rang 24. Für die Masken mit Rang 23 ergibt das exakte erneute lineare Gleichungssystem (2):

| reine Hülle | dim V_sat−5 | Maskenzahl |
|---:|---:|---:|
| 23 | 1 | 1 531 456 |
| 23 | 2 | 1456 |
| 23 | 3 | 328 |
| 24 | 1 | 2605 |

Es wird hier die Sättigung der **jeweiligen ganzen Hülle** gerechnet, nicht die Sättigung irgendeiner ausgewählten Teilmenge. Reine Hülle≥25 kommt bei nichtnulligem G/H nicht vor.

### 2.3 Warum die 24er-Hülle keinen ausgelassenen größeren Rest verbirgt

Ist dim V_sat tatsächlich mindestens sieben, so sind zwei unabhängige zusätzliche Gs modulo H vorhanden. Ist B(H+G) für eines davon 23-dimensional, dann ist dieser Raum schon der tatsächliche B_pur. Andernfalls besitzen alle solchen Gs eine 24er-Hülle. Für zwei unabhängige G,G′ berechne die gemeinsame reine Hülle über den **punktweisen** Schnitten. Sie enthält B_pur. Sie kann nicht Dimension 24 haben, sonst wären beide G in der eindimensionalen Sättigung modulo H der ersten 24er-Hülle. Daher muss sie Dimension 23 haben.

**Nachgerechnet (`joint.cpp`):** Alle Paare der 2605 Masken wurden geschnitten, 6024 gemeinsame 23er-Fälle. Sie führen zu keiner einzigen neuen 23er-Maske der Dimension≥7. Damit ist die Liste 1456+328 für dim V_sat≥7 vollständig (unter der beschriebenen Normierung); kein ungeprüftes Schrumpfen einer 24er-Hülle ist benutzt. Insbesondere
```
5 < dim V_H ≤ dim V_sat ≤ 8.                          (4)
```
Die linke strikte Ungleichung folgt aus c≤4.

### 2.4 Die Geometrie der 1784 Masken

Für eine Maske bezeichne L_p^right=ann_X(Σ_{q≠p} B_q). Eine Rang-eins-Abbildung aφ liegt genau dann in V_sat, wenn φ alle B_q mit q nicht parallel a annihiliert. Für nichtbinäres a muss sie alle B_q annihilieren. Damit lässt sich der gesamte Rang-eins-Anteil aus sieben linearen Schnitten bestimmen, ohne nach Matrizen vom Rang eins zu suchen.

**Nachgerechnet (`classify.py`):**

| dim V_sat | Kodim Σ B_p in X | sortierte dim L_p^right | dim Rang-eins-Spann | Masken |
|---:|---:|---|---:|---:|
| 7 | 0 | (0,0,0,0,0,0,2) | 2 | 8 |
| 7 | 0 | (0,0,0,0,0,1,1) | 2 | 136 |
| 7 | 0 | (0,0,0,0,1,1,1) | 3 | 1312 |
| 8 | 1 | (1,1,1,1,1,1,1) | 3 | 328 |

Die beiden I-Werte in den letzten zwei Gruppen stehen getrennt in der Referenz. Für die 8er-Sättigung ist der ganze Rang-eins-Spann A⊗φ, wobei φ eine feste Rechtsform mit ker φ=Σ B_p ist. Da B_p binär, ist φ binär wählbar. Im Siebenerraum mit drei Rang-eins-Geraden ist deren Spann D₃ dreidimensional und trifft H in einer Geraden: H hat keinen Nichtnulloperator vom Rang≤2 (sonst gäbe es eine Zeilenrelation von Rang eins). D₃+H=V_sat, weil D₃∩H Dimension eins hat; die drei Erzeuger haben deshalb unabhängige Außenpunkte und unabhängige Rechtsformen: der H-Vektor in ihrem Spann hat Rang drei. Die Rank-one-Spannränge wurden als Unterraum von Hom(X,A) bestimmt, nicht als Spann möglicher Labels an nur einem Punkt.

## 3. Gemeinsame Nullfarbe und die ersten Ausschlüsse für u<4

### 3.1 Annullatorverbot für einen Normalenpunkt

Kein nichtnulliges f∈S wird von einer linearen äußeren Form annihiliert. Formal: im Modul M=F[X₀,X₁,X₂]^5/(R) ist der Rang-drei-Vektor R primitiv. M ist torsionsfrei: R∧f=0 impliziert f als polynomialer Vektor ein Polynomvielfaches von R (Nenner müsste alle Komponenten von R teilen). Der straffe Kubikkern RP₂ und Quadrikkern RP₁ erlauben genau diesen Schluss für Multiplikation S→C. Gleiches gilt für J→S. Deshalb hat U_r keinen Nichtnullvektor, der auf Ω nur an Stellen einer einzigen festen Normalenrichtung getragen ist: nach Rohskalierung liegt er in S und wird von N·a annihiliert. Diese Aussage betrifft eine ganze Linksebene, nicht bloß eine Faser gleicher Linksmatrix.

### 3.2 Nullfarbensatz

Angenommen V_H enthält aφ für a in einem festen binären Außenraum E der Dimension mindestens zwei und nichtnulliger binärer Rechtsform φ. Haben alle φρ_t(z) auf Y eine gemeinsame binäre projektive Nullfarbe z*, so ist das unmöglich.

Begründung: Für jedes G=aφ in diesem Raum schreibe W_G=z₀T₀+z₁T₁, T_i∈K₁ (Abschnitt 1.1). Auf Y ist T_{i,t}(z)=κ_t(z) k_{i,t}. Durch Kürzen von κ_t in W_G erhält man
```
z*_0 k_{0,t}+z*_1 k_{1,t}=(p_t×a) φρ_t(z*)=0.
```
Also liegt T*=z*_0T₀+z*_1T₁ ganz auf Ω, somit in P₁(z)K₀. Auswertung ergibt W_G(z*)∈K₀, auf jeder Ω-Stelle parallel N_t. Wenn φρ_t(z*)≠0, muss ℓ_t(z*)×E⊂<N_t> sein, daher E⊂im A_t. Ist dim E=3, ist dies unmöglich. Ist dim E=2, haben alle derartigen Ω-Stellen dieselbe Ebene E. Jede Koordinate von W_G(z*) liegt in U_r und ist nur auf diesem Normalenpunkt getragen. §3.1 erzwingt W_G(z*)=0 für alle a∈E. Da ℓ_t(z*) nichtnullig ist und E mindestens zweidimensional, folgt wiederum φρ_t(z*)=0. Auf Y galt dies schon. Brent nach Projektion auf die Rechtsform φ braucht aber beide inneren Koordinaten; ein einziges inneres Linearformvielfaches auf allen rechten Faktoren kann die Zielidentität nicht aufspannen. Widerspruch.

### 3.3 Konsequenzen für die drei kleineren u

Für u=3 gibt es höchstens einen nichtreinen Block. In der 8er-Sättigung annihiliert φ alle reinen Blockrichtungen; in einem geraden Dreier sind die drei φρ_t(z) identisch, weil die gemeinsame reine Differenz t von φ annihiliert wird. In einem Einzelblock gibt es ebenfalls nur eine innere Form. Folglich haben sämtliche Y-Auswertungen eine gemeinsame Nullfarbe (auch wenn die einzige Form null ist). Bei h≥7 im 8er-Sättigungsraum ist dim(V_H∩(A⊗φ))≥2, und §3.2 greift. Bei u=4 gilt es erst recht.

Für u=1,2 ist K₀=0 und dim K₁≤3. Wenn h=8, wäre V_H=V_sat und A⊗φ⊂V_H. Betrachte die linearen Quotienten T₀,T₁ aller W_{aφ} auf Y. Pro nichtreinem Block, an dem L_t(z)=φρ_t(z) nichtnullig ist, liefern sie die beiden linear kombinierten Werte p×a, mit den zwei Koeffizienten von L_t. Zwei verschiedene nichtnullige binäre L_t sind unabhängig. Bei zwei solchen Blöcken spannen ihre gemeinsamen T-Koeffizienten mindestens vier Dimensionen: die beiden a-Parameter aus A sind unabhängig, die Kreuzproduktabbildungen haben je Rang zwei. Dies widerspricht dim K₁≤3. Folglich sind alle nichtnulligen Formen auf Y dieselbe, und §3.2 widerspricht. Damit h≤7 auch bei u=1,2. Bei h=7 in einem 8er-Sättigungsraum ist nur eine zweidimensionale a-Wahl gesichert; dann müssen mindestens zwei unterschiedliche Formen auf Y vorkommen, und zwei verschiedene Formen an Außenpunkten außerhalb von E würden wiederum vier Dimensionen kosten. Das ist eine neue notwendige Bedingung, kein vollständiger Ausschluss.

## 4. U von Dimension vier kann keine drei festen Normalsyzygien tragen (Ansatz II für u=4)

Hier sind alle Y-Fehler null, damit W(V_H)⊂K₀⊗P₂(z). Auswertung bei v hat Kern genau H(v); folglich h−5≤b=dim K₀.

Ich verschärfe D §3.2 im Gleichheitsfall j(U)=3. Schreibe im formalen Grad-zwei-Modul M die Klasse Q=Q_R. D §3.1 zeigt, dass R∧Q primitiven ggT eins besitzt; insbesondere ist die Klasse Q nicht torsionsartig. Wähle eine Ergänzung f₁,f₂,f₃ von Q in U. Unter dem Keiloperator
```
F ↦ (R∧F) ∧ (R∧Q)
```
werden diese auf drei unabhängige homogene Vektorpolynome w_i abgebildet. Wie D §3.2 ist die Projektion der linearen Syzygien injektiv, da ein reines Q-Vielfaches nicht im Kubikkern liegt. Wenn j(U)=3, haben also die w_i mindestens drei unabhängige lineare Syzygien.

**Kleine Gleichheitsklassifikation.** Die w_i haben Rang eins über dem Bruchkörper. Bei Rang drei gäbe es keine Syzygie, bei Rang zwei wären alle rational proportional. Eine primitive proportionale Syzygie müsste dann Grad null haben, damit drei unabhängige lineare Multiplikate existieren; das wäre eine konstante Relation der w_i. Also Rang eins. Schreibe w_i=g f_i mit homogenen skalaren f_i ohne gemeinsamen Faktor. Zwei linear homogene Syzygien sind rational unabhängig (sonst wiederum konstante Relation). Ihr Kreuzprodukt ist ein nichtnulliges quadratisches Vektorpolynom proportional zu (f₁,f₂,f₃). Somit deg f_i≤2. Wäre der Grad zwei, wären die Kreuzprodukte mit einer dritten linearen Syzygie konstante Vielfache desselben Vektors, also wäre diese eine konstante Linearkombination der ersten zwei. Widerspruch. Der Grad ist daher eins; die drei f_i bilden nach Basiswechsel die drei Koordinaten X_i.

Die drei Koszul-Syzygien der w_i müssen sich alle zu U hochheben, da j(U)=3. Folglich gelten modulo R
```
X_j f_i + X_i f_j = L_ij Q
```
mit linearen L_ij. (Hier sind die f_i wieder die Ergänzung in U, nicht die drei skalaren Formen der vorigen Klassifikation.) Die Koszul-Dreiecksrelation liefert X₀L₁₂+X₁L₀₂+X₂L₀₁=0. Die exakte Koszul-Rechnung für drei unabhängige Variablen liefert L_ij=X_j a_i+X_i a_j, a_i Skalare; Q-Terme können daher in die f_i verschoben werden. Hebt man nun in den freien Vektorpolynomraum, lautet X_j f_i+X_i f_j=R Q_ij mit quadratischen Q_ij. Dieselbe Dreiecksrelation und der Koszul-Kern liefern Q_ij=X_j L_i+X_i L_j, L_i linear. Verschiebe entsprechende R-Vielfache. Dann gilt X_j f_i=X_i f_j im freien Modul, also f_i=X_i L für einen linearen Vektor L. Damit
```
U = <Q> ⊕ L·P₁,      L∈J\0,     (j(U)=3).             (5)
```
Alle drei Syzygien sind genau die Koszul-Syzygien von L·P₁. Für jede feste rohe k in K₀ hat ihr normierter Syzygienvektor deshalb die Gestalt L_t(a_t×r) mit einem r∈F³. Wir legen nur die Auswertung bei generischer Farbe zugrunde; r darf beweglich sein. Weil LP₁⊂U, verschwindet L auf Y. Auf dessen Ω-Träger muss wegen der zweiten Orthogonalität (zu b_t) r in jeder linken Ebene span(a_t,b_t) liegen. Könnte deren Durchschnitt Dimension zwei haben, lägen sämtliche Stellen des L-Trägers in derselben linken Ebene; das würde L durch eine lineare Form annihilieren, unzulässig nach §3.1 auf J. Also hat der Durchschnitt höchstens Dimension eins. Die Abbildung k→r ist injektiv nach (5). Folglich j(U)=3 ⇒ b≤1.

Zusammen mit j(U)≤3 folgt für u=4 stets b≤2. Also h≤7, und wenn h=7, dann b=2 und j(U)=2. Dieser Schritt verwendet keinerlei Größenannahme über Normalenklassen oder ξ.

## 5. u=4: der gesamte Sechserraum (Ansatz II, Rechnung)

Für h=6 hat W(V_H) bei generischer Auswertung Rang eins. Seine polynomialen Vektoren sind daher rational proportional. Schreibe einen gemeinsamen primitiven homogenen Vektor und skalare Polynome ab. Weil die Gesamtheit der Skalare mindestens zweidimensional ist (c≤4), hat der primitive Vektor Grad höchstens eins. Falls Grad eins: die beiden skalaren Linearformen erzeugen P₁(z); somit c=4, lineares Büschel H(v)=H₀+<v₀G₀+v₁G₁>. Falls Grad null: gemeinsame konstante k∈K₀ und unabhängige skalare Quadriken, Anzahl 2 oder 3 (c=4 bzw. 3). Bei zwei Quadriken mit gemeinsamem linearem Faktor ist die Familie wieder linear. Ein gemeinsamer quadratischer Faktor wäre mit unabhängigen Quadriken unverträglich.

Die sechs Labels ergeben die vierdimensionale Relationentafel in A*⊗F₂⁶. Die 3c konstanten Zeilenformen sind unabhängig, daher injektive Projektion der Relationentafel auf den beweglichen Teil. Wie in UZ §2 gilt für volle Punktlabelräume L_p=ker T(p),
```
B* = 36−Σ rank T(p)+rank span_p T(p),
rank T(p)≥2,
B*≥23.
```
Die letzte Schranke stammt aus (1), nicht aus einer angenommenen 24er-Paarbasis. In der Erzeugung ist daher Σ dim ker(T→T(p))≥9 (vorher 10). Die vollständige Erzeugung ist die von DE/UZ, mit diesem Preis; Bewegungsbasiswechsel wirken auf die inneren Linearen, im quadratischen Fall werden sämtliche zugehörigen geordneten Quadrikbasen getestet.

In u=4 gilt zusätzlich, für **alle** sechs Koeffizientengeneratoren: auf Ω liegt Gρ_t(z) in im A_t, da W_G(z) in K₀⊗P₂ liegt und die Kreuzprodukte deshalb normal sind; auf Y ist Gρ_t(z) parallel p_t. Die Y-Bedingung gilt auch bei binärer Nullfarbe nach Koeffizientenvergleich, nicht nur für generisches z.

**Nachgerechnet (`h6lin/search.py, check.cpp`, `h6quad/q3.cpp, search3.py, search4.py, quad.cpp`):**

| Zweig | notwendige T-Tafeln | Spezialfarb-/Quadrikfälle | voller 42er Brent-Zielspann |
|---|---:|---:|---:|
| linear | 1495 | 1495 | 0 |
| quadratisch c=4 | 1495 | 17460 | 0 |
| quadratisch c=3 | 2168 | 249360 | 12 |

Die quadratischen Modelle mit allen χ=0 werden zusätzlich verworfen: sie würden den gemeinsamen nichtnulligen Fehlerkanal gar nicht realisieren. Die Formalkerne an F₄ werden nur im erlaubten Grad benutzt; geprüft werden insbesondere die eindeutige H-Zeilenrelation und deren Rang drei. Im quadratischen Produktgenerator ist G_j B_tᵀJ₂=A_t(λ_{t,j}I+χ_t M(p_j)), M(a z₀²+b z₀z₁+c'z₁²)=[[b,c'],[a,0]]. Vor der Quadrikaufzählung wird nötigenfalls der Normalenpreis dim τ_Q(ker L_altᵀ)≤19−rank L_alt geprüft (DE §4 mit 19). Die 12 Fälle haben jeweils B*=23, Normalenrang 18.

**Voller 19er-Lift der 12 Fälle.** Wähle Y′=Y_pure aller zugelassenen reinen Y-Produkte. τ(E)∩Y′=τ(B*) mit dim B*=23. Modulo Y′ erhält der Zielraum τ_Q Dimension 19, mit expliziter Basisretraktion s. Für Normalenbilder n_t=N_t⊗λ_t (die Korrekturen heben sich wegen Σ χ_t N_{t,i} C_t=0 auf) gilt C_ΩN=L_alt. Die Normalenabbildung hängt auf dem Zielraum linear von sτ_Q ab; dies wird wie in DE §4 konstruiert. Schlüssel je Ω-Stelle:
```
z_t = (komplementärer Produktrest modulo Y′+tau,
       n_t−nmap(s(P_t)), ξ-Koeffizienten, χ_t N_t).
```
Jede Koordinatenspalte gehört zu U_r; im C_Ωᵀ hat Rang 19 und annihiliert sie. Notwendig rank span(s(P_t),z_t)−rank span z_t≥19 bei dim span z_t≤4. Der Prüfer zählt alle von Kandidatenschlüsseln erzeugten Räume bis Dimension vier. **Nachgerechnet (`h6quad/lift.cpp`):** jeweils 18 Schlüsselgruppen; je 698 bzw. 703 Räume, bei allen 12 Fällen kein Treffer. Damit ist h=6,u=4 leer. Dieser letzte quadratische Ausschluss gilt auch bei u=3: die gemeinsame konstante k erzwingt reines Y, derselbe notwendige 19er-Lift mit kleinerem Schlüsselbudget ist in ≤4 enthalten.

## 6. u=4: Reduktion des Siebenerraums (Ansatz III, Prosa)

### 6.1 Ausscheiden von drei Rang-eins-Punkten

h=7 und dim V_sat=8 fällt nach §3.2. Bleibt V_H=V_sat, dim=7. In den 1312 Masken mit drei Rang-eins-Geraden seien G_i=a_iφ_i, i=1,2,3, unabhängige Außenpunkte und Rechtsformen (Abschnitt 2.4). D₃=span G_i trifft generisches H(v) in genau einer Geraden, denn dim Schnitt≥1, und in einem mindestens zweidimensionalen Teilraum von D₃ gibt es stets einen Nichtnullvektor mit einer Nullkoordinate, also Rang≤2. Ein Erzeuger hat daher alle drei Koeffizienten nichtnullig.

An Ω liegt das Bild jedes G_i B_tᵀJ₂ in im A_t (reines Y, §5). Aktivität von φ_i auf diesem rechten Paar erzwingt a_i∈im A_t. Höchstens zwei der drei unabhängigen a_i können aktiv sein. Genau eine aktive geht nicht: der generische H-Vektor auf der eben genannten Geraden hätte dort Bild parallel einem festen a_i statt parallel der bewegten Rang-zwei-Linksdirektion; Nichtnulligkeit der Koeffizienten und φ_i(ρ_t(v)) verbietet das. Also liegen alle aktiven Ω-Stellen in den drei Ebenen <a_i,a_j>. Für ein festes G_i treten in W_{G_i} höchstens zwei unabhängige Normalen auf. Jedes Koeffiziententripel liegt in U_r³ und ist an jeder Stelle parallel seiner Normale. Kontrahiere mit einem äußeren Funktional, das eine der beiden Normalen tötet, die andere aber nicht: es entstünde eine auf nur einem Normalenpunkt getragene U-Komponente. §3.1 verbietet dies. Somit W_{G_i}=0, G_i∈H₀, widerspruch zu Rang eins. Alle 1312 Masken sind leer.

### 6.2 U wird in den übrigen 144 Masken durch genau vier sichtbare Koordinaten erzeugt

Bei den 8 Masken mit zwei Rang-eins-Abbildungen am selben Punkt a bezeichne den zugehörigen rechten Schnittraum L_a^right von Dimension zwei. Bei den 136 Masken mit zwei verschiedenen Punkten a,b hat jeder der beiden entsprechenden Schnitträume Dimension eins. Beide sind über F₂ definiert.

Für ein k∈K₀, dessen Werte an Ω in a^⊥ liegen, besteht nach generischer Rahmenskalierung eine Rang-zwei-Syzygie
```
k_t/λ_t = L_t(a_t×a), L∈J.                              (6)
```
Kurzherleitung: wähle a als dritte Außenrichtung. Die beiden nichttrivialen Komponenten f,g∈S erfüllen Xf+Yg=0. Hebe in den freien Modul: XF+YG=R P₂. Reduktion modulo (X,Y), Rang drei von R, ergibt P₂∈(X,Y). Nach Abziehen geeigneter R-Vielfacher gilt XF+YG=0 formal, also F=YL und G=XL. Ein nichtnulliges k mit nur einer Komponente (Rang eins als Relation) ist ausgeschlossen nach §3.1. Die Abbildung (6) k→L ist injektiv.

J ist die Auswertung rechter Linearformen auf ρ_t(v): aus a_i h=G_iρ_t(v) und k_H=m folgt die ganze rechte Zeilenpräsentation. Auf Y mit Punkt p≠a ist L_t=0. In u=4 sind alle Y Graphpaare, daher annihiliert die rechte Form L alle wirklichen Paarvektoren der anderen Punkte. Sie liegt sogar im saturierten L_a^right: Paarung von B_pur mit dieser Rechtsform hat Bild nur in <a>, also verschwindet sie auch auf jedem saturierten B_p für p≠a. Somit (6) bildet K₀,a injektiv in L_a^right.

Für G=aφ gilt W_G∈K₀,a⊗P₂(z), weil W_G auf jeder Ebene, die a nicht enthält, null sein muss. W_G ist nichtnullig, da sonst G∈H₀. Sind die beiden Punkte verschieden, liefern ihre Fehler zwei unabhängige Teilräume von K₀: ein gemeinsamer k wäre nur in der einen Ebene <a,b> getragen, unzulässig. Also K₀,a und K₀,b eindimensional (b=2 aus §4).

Sind sie gleich, kann K₀,a nicht Dimension eins haben. Sonst hätten alle G einer zweidimensionalen Rang-eins-Familie einen gemeinsamen nichtnulligen Fehler k·p_G. Dann gilt auf dessen Träger (k_t=N_t χ_t) der gemeinsame Zweiermatrix-Lift aus R2 §4: M_t(G)=λ_t(G)I+M(p_G). Die λ_t sind auf dem Träger Eigenwerte von M(p_G). Beide Werte müssen auftreten und verschieden sein, denn bei nur einem Wert verschwände die normalendecodierte Abbildung wegen Σχ_t N_t C_t=0. Die beiden Eigenrichtungen sind binär, da die Bilder der Rang-eins-Zweiermatrizen durch A_t auf <a> gesendet werden. Somit p_G liegt auf einer der drei festen Geraden der Quadriken mit zwei verschiedenen binären Nullfarben. Die polynomiale Fehlerabbildung ist injektiv auf der zweidimensionalen Rang-eins-Familie, auch über dem unendlichen F, und ein zweidimensionaler linearer Raum kann nicht in der Vereinigung dreier Geraden liegen. Widerspruch. (Der gleiche Beleg liefert im Fall verschiedener Punkte je eine dieser drei Quadriken.) Hierbei gilt die erweiterte Normalendecodierung für alle Koeffizienten, weil die skalaren Korrekturen aus jedem k∈K₀ separat durch Σχ_t N_t C_t=0 verschwinden.

Im gleichen Punktfall ist also K₀,a zweidimensional, im verschiedenen Punktfall sind beide eindimensional. Der injektive rechte Lift aus (6) ist in beiden Lagen ein Isomorphismus auf den entsprechenden L_p^right. Daher liegen in U alle Produkte
```
E = Σ_p L_p^right · P_p,  P_p={äußere lineare Formen, die auf p verschwinden}
```
für die zwei ausgewiesenen Rank-one-Richtungen. Diese Summe berechne ich im **formalen** quadratischen Quotienten modulo RP₁ bei F₄. Ist ihr Rang dort vier, ist er generisch mindestens vier: die feste binäre rechte Basis der L_p^right lässt sich in HP₁ lokal regulär um ω heben, weil dort k_H=14 konstant ist; formale Auswertungsmatrizen modulo RP₁ haben dort konstante Quotientendimension, ein nichtnulliger Minor bleibt generisch nichtnullig. Dies benutzt keinen straffen kubischen Kern an ω.

**Nachgerechnet (`formal.py`, `jformal.py`):** in allen 8+136 Masken hat dieser formale Raum Rang vier, enthält Q_R; der formale lineare Syzygienpreis ist zwei. Damit ist generisch E=U. Die vier sichtbaren Koordinaten der beiden konstanten k, d.h. die über den Ω-Stellen notierten Spalten von (N_t χ_{t,1}, N_t χ_{t,2}), spannen **ganz U_r**, nicht nur einen unbekannten Unterraum. Diese Folgerung ist entscheidend für den letzten Lift.

### 6.3 Binäre Normalform für die 144 Masken

Quotiere V_H nach dem zweidimensionalen Rang-eins-Spann D₂, und X nach den beiden zugehörigen Rechtsformen im Sinne X₀=ker φ₁∩ker φ₂ (dim 12). Auf X₀ wirken fünf quotientierte Generatoren. Ihre 15 Zeilen haben drei Relationen. Im normalisierten F₄-Modell sind das genau der alte R und die beiden rechten L-Formen der Schnitte, also ein berechenbarer 3-dimensionaler Raum T₀⊂A*⊗(V_H/D₂).

**Nachgerechnet (`canonical.py`):** In jedem der 144 Fälle enthält T₀ genau drei Rang-eins-Geraden. Ihre äußeren Faktoren sind binär, unabhängig. Die drei rechten Faktoren sind ebenfalls unabhängig, weil T₀ einen Rang-drei-Tensor enthält. Da T₀ im ursprünglichen Raum binär definiert ist und jedem der drei binären Außenfaktoren genau eine Linie zugeordnet ist, sind auch diese Linien binär wählbar. Wähle die drei äußeren Formen als Koordinaten und die drei entsprechenden quotientierten Generatoren als F₀,F₁,F₂, ergänze um zwei F₃,F₄. Hebe die fünf binär nach V_H. Rang-eins-Generatoren G₅=aφ₁,G₆=bφ₂. Die einzige verbleibende Form der Zeilenrelationen ist
```
e_iᵀ F_i = α_i φ₁ + β_i φ₂ (i=0,1,2),
α_i=0 falls a_i=1, β_i=0 falls b_i=1.                  (7)
```
Der zweite Teil wird durch Addieren von G₅ bzw. G₆ an F_i erreicht, ohne Quotientenrelationen zu ändern. Die gemeinsame Auswertung der fünf F_i und der zwei φ gibt 17 binäre rechte Koordinaten mit genau diesen drei unabhängigen Relationen; sie ist auf X injektiv, da V_H dies ist. Somit ist (7) eine vollständige binäre Tafel, kein über F₄ ausgewähltes binäres Faktormodell.

Die möglichen Außenpunkte nach Koordinatenpermutation:
- gleicher Punkt: a=b=7, α=β=0 (8 Masken);
- verschieden: Gewichte (2,2), a=3,b=5 (40 Masken), α⊂4, β⊂2;
- verschieden: Gewichte (2,3), a=3,b=7 (96 Masken), α⊂4, β=0.
Hier sind 1,2,4 die drei Basisbits. Alle sieben Residualmöglichkeiten in (7) werden gerechnet, ohne von Hand zu streichen. Bei vier davon ist schon die reine Potentialdimension <23.

## 7. Der eigentliche binäre Siebener-Lift (Ansatz III, Rechnerteil)

### 7.1 Gemeinsames Polynomregister

Da K₀=2, wähle eine binäre Basis k₁,k₂ mit k_{i,t}=χ_{i,t}N_t. Es gibt zwei lineare Polynomwertabbildungen P,Q:V_H→P₂(z) mit W_G=k₁P(G)+k₂Q(G). Bei Ω gilt nach Det-Koeffizientenvergleich
```
G_j B_tᵀJ₂=A_t(λ_{t,j}I₂ + χ_{1,t}M(P_j) + χ_{2,t}M(Q_j)).
```
Auf Y sind die beiden Fehler null; alle Koeffizientenwerte parallel p. P,Q sind durch binären Basiswechsel von K₀ nur bis auf GL₂ festgelegt. Die 6-Bit-Restriktion auf G₅,G₆ besitzt über dem Bruchkörper Rang zwei, auch an ω: sonst enthielte H(v) eine Nichtnullkombination dieser beiden Rang-eins-Abbildungen, also eine Abbildung vom Rang≤2. Deren Nichtnullheit als binäre Rechtsform ist in (7) explizit.

Bei verschiedenen Punkten kann die K₀-Basis so gewählt werden, dass an G₅ nur der erste, an G₆ nur der zweite Fehler aktiv ist (§6.2). Die beiden skalaren Quadriken haben je zwei verschiedene binäre Nullfarben; es gibt je drei Möglichkeiten.

Bei gleichem Punkt liefert Projektion auf A/<a> und die zwei rechten Koordinaten φ₁,φ₂ einen besonders kleinen Vorfilter. Y verschwindet in diesem Außenschnitt. An einer aktiven Ω-Stelle liegt die linke Ebene durch a und die projizierte linke Linearform ist eine der drei κ. Die zwei rechten Linearformen sind genau die beiden Quotienten
```
(P₅ χ₁+Q₅ χ₂, P₆ χ₁+Q₆ χ₂)/κ.
```
Brent verlangt beide inneren Identitätstensoren im Spann der über χ∈{01,10,11} und die gemeinsamen binären Teilfaktoren κ zugelassenen Produkte. **Nachgerechnet (`rankone2.py`):** 3744 Polynommatrizen mit nichtnulliger Determinante (F₂-Arithmetik); nur 126 bestehen, entsprechend 21 zweidimensionalen binären Werträumen. Sie haben gemeinsame lineare Faktoren; dies ist eine Diagnose, nicht ein zusätzlicher Ausschluss. Der Volltest in `h7/check.cpp` verwendet dieselbe Projektionsbedingung, zählt die 21 Räume (verschiedene Punkte: 9).

Ergänzung auf die ersten drei F_i: jeweils sechs freie Bits (P_i,Q_i). Berechne die generische Graphabbildung zu G₅,G₆ (Inverse der 2×2-Polynomwertmatrix). Bei ω muss die einzige Diagonalrelation in den drei F_i-Kanälen Rang drei haben: die drei Koeffizientenpaare der niedrigen Rechtsformen in (7) müssen paarweise unabhängig sein, damit die Nullrelation alle drei Koeffizienten nichtnullig hat. Das ist der zusätzliche Spezialfarbfilter. Für die restlichen zwei Generatoren F₃,F₄ darf man modulo der Spanne des Polynomwerts der anderen fünf eine reduzierte Basis wählen (GL₂-Wechsel zwischen F₃,F₄, Addition eines der anderen Generatoren). Damit bleiben nur Unterräume der Dimension≤2 im 6-Bit-Quotienten; alle werden erzeugt, auch Dimension null. Diese Normalisierung ändert (7) nicht.

### 7.2 Vollständiger notwendiger Produktspanntest

Für jede der 63 binären Linksmatrizen, bei Rang zwei mit Normale N, schränke beide rechten Koeffizienten auf G_j x∈N^⊥ ein. (7) gibt lineare Gleichungen. Die quadratischen Fehlerwerte P_t als 21 Bits (drei je Generator) sind darauf linear. Erzeuge für jede linke Matrix alle Fehlerwerte mit je einer Hebung und der gemeinsamen Kernbasis. W₀ ist der Spann aller reinen Y-Produkte und aller Ω-Produkte mit Fehlerwert 0. Im Quotienten modulo W₀ genügt je linke Matrix und Fehlerwert ihre einzelne Hebung. Für P,Q als zwei erzeugende Fehlerwerte müssen die möglichen Ω-Produkte in Gruppen 0,P,Q,P+Q liegen; mindestens zwei Nichtnullgruppen müssen auftreten, sonst hätte der Fehlerraum nicht Dimension zwei. Je Nichtnullgruppe führe den Schlüssel N⊗χ (sechs Bits) mit. Die Zielidentitäten mit Schlüssel null müssen im gemeinsamen Span liegen, weil die Schlüsselspalten in U_r liegen. Dies ist ein notwendiger Test und behauptet noch keine gemeinsame Ausgabe oder Y-Paarbasis.

**Nachgerechnet (`h7/check.cpp`):** Die verschiedenen Außenpunkte liefern keinen Treffer; die vier Residualmodelle von (7) mit zu kleiner B* werden bereits am Anfang anhand der reinen Potentialdimension verworfen. Bei gleichem Punkt bleiben nach 4 749 696 Polynomtafeln (nach Rank-Test und Basisnormalisierung), davon 210 312 mit genügend Kandidatengruppen für den letzten Spanntest, genau 108 Tafeln. W₀-Rang 101, Zielrest-Rang 10 in diesem Modell; das ist der gelockerte W₀-Quotient, nicht Ausgaberang 19. Für keine der 108 Tafeln ist bisher eine 69er-Faktorliste vorhanden.

### 7.3 Voller Ausgaberang und gekoppelte Punktbilanz

Jetzt wieder wie §5 im Quotienten ausschließlich modulo Y_pure (reine Potentialdimension 23). Zielrank 19; konstruiere s:tau_Q→F₂¹⁹ und nmap. C_ΩN=L_alt mit N_t⊗λ_t; die beiden gemeinsamen K₀-Korrekturen verschwinden unabhängig. Die γ-Koeffizienten der einzigartigen H-Relation werden bei der affinen inneren Farbe v=(1,z) aus den 2×2-Minoren gewonnen. Konkret im gleichen Punktmodell:
```
D = P₅ Q₆ + P₆ Q₅,
T_i = P_i Q₆ + Q_i P₆, S_i=P₅ Q_i + Q₅ P_i,
H_i* = D F_i + T_i G₅ + S_i G₆.
γ_i = T_j S_k + T_k S_j (i,j,k zyklisch).
```
Die skalare η_t(H_i*) ist **nicht** einfach Dλ_i+T_iλ₅+S_iλ₆ – im einzelnen Produkt müssen die skalaren Eigenwertbeiträge der beiden Fehlerkanäle noch hinzuaddiert werden. Für einen Kanal mit Quadriken p_j ist dieser Beitrag χ [D·(p_i>>1)+T_i·(p₅>>1)+S_i·(p₆>>1)] im affinen Polynommodell (>>1 bedeutet Entfernen des konstanten Koeffizienten, d.h. die erste Zeile der Sektionsmatrix auf (1,z)). Erst in der **Ausgabesumme** verschwindet die Korrektur. Der Code rechnet sie in jedes g_t=(γ_iη_t(H_i*))_i ein, setzt ξ_t=A_{t,1}·g_t und prüft A_{t,0}·g_t=z ξ_t identisch. Dies ist die rohe Frobeniusrelation B §2. Eine konstante ξ wird nicht angenommen.

Schlüssel wie zuvor:
```
z'_t = (N_t⊗χ_t, Produkt-Komplementrest,
        n_t−nmap(s(P_t)), sämtliche polynomialen ξ-Koeffizienten).
```
Die sichtbare erste Komponente hat Rang vier nach §6.2. Alle übrigen Koordinatenspalten liegen im selben U_r. Also ist ihr vollständiger Spann ein Graph über diesen vier Schlüsselbits. Der Prüfer erzeugt die zulässigen Schlüsselräume mittels unabhängiger sichtbarer Kandidatenschlüssel; notwendiger Rang von (s(P_t),z'_t) ist 19+4=23. **Nachgerechnet:** jede der 108 Tafeln besitzt genau zehn Schlüsselgruppen (Null plus neun sichtbare Nichtnullwerte), je einen vollständigen kompatiblen Raum; der Prüfer verifiziert zusätzlich, dass sämtliche erzeugten Schlüssel in diesem Raum liegen. Der volle Ausgabelift allein entfernt hier **keine** Tafel.

Der letzte Schritt benutzt die wirklichen 23 Paare, nicht bloß den größeren Y_pure-Spann. Im Punktquotienten nach den vollen möglichen reinen Pfaden aller anderen Fano-Punkte bleibt vom wirklichen Y-Pfadspann höchstens dim h_p (Anzahl der Paare an p) übrig. Es gilt h_p≤dim B_p, Σ h_p=23. Für jede tatsächliche Ω-Stelle sei v_{p,t} ihr Pfadbild in diesem Quotienten und k_t ihre vier sichtbaren Schlüsselkoordinaten. Aus der Brent-Gleichung π(P_Ω) C_Ωᵀ ∈ V_Y und der Annullation des Schlüssels folgt
```
dim span(v_{p,t},k_t : tatsächliche Ω) ≤ h_p+4.          (8)
```
Anders als in DE §5 gibt es hier **keinen Abzug eins** für eine quer liegende Relation der Y-Punktspannen. Das Budget kommt unmittelbar aus der Kodimension vier von im C_Ωᵀ. Der gemeinsame Rang 23 von (s(P_t),k_t) muss selbstverständlich weiterhin gelten. Die wirklichen 23 Ω-Stellen müssen also eine gemeinsame Kandidatenmaske mit diesem Rang in sieben lokalen Räumen (8) bilden.

Der Prüfer gruppiert die Kandidaten nach ihren lokalen (v_p,k)-Werten. Ein zulässiger Raum wird durch Kandidatenschlüssel erzeugt und kann auf alle darin liegenden Kandidaten geschlossen werden. Alle Räume bis dim B_p+4 werden durch sukzessives Hinzufügen unabhängiger Kandidaten erzeugt. Wenn Entfernen einer lokalen Schlüsselgruppe den gemeinsamen Rang 23 zerstört, muss die Gruppe in jedem erfolgreichen Raum liegen; diese Zwangsgruppen beschleunigen den Start. Gleiche geschlossene Schlüsselmengen entsprechen dem gleichen Spann. Die lokale Prüfung verlangt Rang 23 in der zugelassenen Maske, nicht zwei getrennte Ränge. Die Kostenuntergrenze h_p≥dim lokaler Raum−4 wird mit dem reinen Punktpreis (dimensionelle Projektion von B_p) kombiniert. Falls eine lokale Maske besteht, werden die gemeinsamen Masken geschnitten und die Summe der Kosten≤23 verlangt. Es handelt sich durchweg um notwendige Relaxationen; eine Leerheit ist endgültig für das Modell.

**Nachgerechnet (`h7/point.cpp`):** Alle 108 Tafeln (je 36 in drei lokalen Mustern) scheitern am selben Punkt p=7, dem gemeinsamen Außenpunkt der zwei Rang-eins-Abbildungen, bereits **vor** einer nötigen Sieben-Punkte-Kopplung. Die Listen der lokal zulässigen Räume an den sieben Punkten sind (1,3,3,3,3,2,0), (3,1,3,3,2,3,0) oder (3,3,2,1,3,3,0). Es gibt keinen Raum am Punkt 7 mit Dimension≤dim B_7+4, dessen Ω-Maske Rang 23 trägt. Der Prüfer verifiziert die leere Endliste und die vollständige Zahl 108. Damit fällt der letzte Siebenerraum.

Zusammen mit §§3–6 ist **das Tupel (2,2,4) ausgeschlossen** (hergeleitet und nachgerechnet; unter den genannten Eingängen). Der Ausschluss nutzt keinen binären exakten 60er oder 65er. Der wichtige letzte Schritt ist nicht eine neue Normalenzeilen-Rangsenkung, sondern die Y-Pfaddimension am gemeinsamen Außenpunkt der Fehlerkanäle.

## 8. Was für u=1,2,3 noch fehlt

### 8.1 Scharfe Koeffizienten-Liste

**Hergeleitet:** Die Größe h ist für alle drei ≤7; bei u=3 ist h=7 in dim V_sat=8 durch Nullfarbensatz ausgeschlossen. Bei u≤2 ist K₀=0, daher H(ω)∩H(ω²)=H₀: ein G mit W_G an beiden Farben null hat gemeinsamen Faktor (v×z)(w×z); wegen Y-Teilbarkeit ist der verbleibende konstante Fehler in K₀. Die beiden spezialisierten H-Räume liegen in V_H nach Erweiterung; ihr Rang ist dort fünf (keine Spezialisierungsvergrößerung). Folglich c≥10−h. Bei u=3 kann dieser Schnitt um höchstens b=1 größer werden, also c≥9−h. h=6 bedeutet W(V_H)-Auswertungsrang eins; die primitive Faktorisierung aus §5 gilt erneut. Wenn kein gemeinsamer linearer Skalarfaktor existiert, ist der primitive Vektor konstant, und der Fehler liegt ganz auf Ω (sonst hätten die skalaren Quadriken an einer Y-Stelle den gemeinsamen κ-Faktor). Damit ist das der reine quadratische Zweig aus §5, bereits leer. Der ebenfalls reine lineare Zweig steht dort auch leer. Für u≤2 kann der primitive konstante Fehler ohne gemeinsame Linearform ohnehin nicht auftreten.

| u | h=6 | h=7 | weitere notwendige Bedingungen |
|---|---|---|---|
| 1 | c=4, lineare Bewegung, nichtnulliger Y-Fehler; 3 Zusatzblöcke | c≥3; dim V_sat=7 oder 8 | K₀=0; bei dim V_sat=8 müssen mindestens zwei verschiedene nichtnullige innere Formen der gemeinsamen Rechtsform auf Y auftreten; zwei verschiedene Formen dürfen nicht beide Punkte außerhalb ihres zweidimensionalen Außenraums haben |
| 2 | c=4, lineare Bewegung, nichtnulliger Y-Fehler; 2 Zusatzblöcke | c≥3; dim V_sat=7 oder 8 | dieselbe Nullfarbbeschränkung, nun höchstens zwei Zusatzblöcke, also beide aktiv und mindestens ein Punkt im gemeinsamen Außenraum |
| 3 | c=4, lineare Bewegung, nichtnulliger Y-Fehler; 1 Zusatzblock | c≥2; nur dim V_sat=7 | K₀≤1; bei einem Rang-eins-Raum gleicher Außenrichtung muss der Zusatzblock an einem anderen Außenpunkt liegen: sonst beide Fehler auf Ω, gemeinsamer k oder k=0, widerspricht dem Rang-eins-Eigenlinienargument in §6.2 |

Der letzte Satz bei u=3 gilt, wenn V_H=V_sat mit zwei Rang-eins-Abbildungen am selben Punkt. Die ganze Sättigungsmaske kann dort sieben-dimensional sein, ohne dass man a priori die dritte Kategorie der 1312 Masken entfernen darf: die reine Ω-Argumentation von §6.1 setzt W(V_H)_Y=0 voraus.

### 8.2 Nachgerechneter Sechserraum-Rest bei den kleinen u

Hier darf nicht vorgeschrieben werden, dass sämtliche zulässigen Y-Produkte rein sind. Ich verwende daher die vollständige universelle Y_all-Hülle, mit tatsächlicher Y-Zielkerndimension 23 als Mindestbedingung. Bei den Modellen mit Y_all-Zielkern24 wird nur der 18-dimensionale Zielrest getestet; das ist bewusst eine schwächere, aber notwendige Bedingung, **kein** behaupteter voller Ausgaberang 19 in diesem vergrößerten Quotienten. Die Gleichungen von DE §4 werden mit der tatsächlich berechneten Zielrangzahl rta benutzt. U-Kapazität ist u, einschließlich möglicher nicht sichtbarer Kanäle. Der lineare rohe Y-Fehler ist nichtnullig; die auf Y_all nullen Fehlerauswertungen werden gemeinsam mit dem Normalenrest und ξ angehängt.

**Nachgerechnet (`h6other/check.cpp, full-output.cpp`):** von den 1495 linearen Relationentafeln werden 931 im universellen Brent-Spanntest entfernt, es bleiben 564. Davon 502 mit B*=23 und 62 mit B*=24. Der gemeinsame Ausgabelift im übergroßen Y_all lässt folgende notwendigen Tafeln:

| u | B*=23 / Zielrest 19 | B*=24 / Zielrest 18 | Summe |
|---:|---:|---:|---:|
| 1 | 452 | 61 | 513 |
| 2 | 498 | 62 | 560 |
| 3 | 502 | 62 | 564 |

Das vollständige Register der 564 Tafeln ist in register/h6-filter.tsv und ref.txt zeilenweise angegeben (Zeilen T … B … Y … l … ok mit drei Bits in der Reihenfolge u=1,2,3). Das 1784er-Sättigungsregister liegt ferner in register/f4-high.txt, die 47 Bahnzeilen in register/h6-u1-punktpreis.tsv. Die 564 zerfallen in 47 Bahnen unter den exakt geprüften Änderungen aus DE/BL (binäres GL₃, inneres GL₂, Konstantenbasis und Änderung der zwei beweglichen Generatoren um Konstanten). Für u=1 habe ich noch den gelockerten lokalen Preis aus (8) auf allen 47 Vertretern neu gerechnet, jetzt mit h_p≤dim L_p+4−u, Σ h_p=27−u, Σ k_p=23. Es gibt **keinen** siebenfachen Abzug eins. **Nachgerechnet (`orbits.py, simcost.cpp`):** 27/47 Vertreter bestehen die notwendige Ausgabebedingung und den lokalen Mindestpreis (Ausgabe der verbleibenden Tafeln im Referenzlauf). Es wird keine simultane Farbwahl behauptet; für u=2,3 ist dieser lokale Zusatzfilter nicht ausgeführt. Eine eventuelle Zustandszahl-Schranke im lokalen Test lässt den entsprechenden Fall ausdrücklich konservativ stehen, nie als Negativresultat. Die Hauptrechnungen des Ausschlusses u=4 haben keine solche Schranke.

### 8.3 Genaue Hängestelle der verbleibenden Tupel

- (2,2,1): Im linearen Sechserraum müssen die 27 Bahnen mit den drei tatsächlich gewählten Zusatzblöcken (C₃+S₁=3) gekoppelt werden. Insbesondere muss bei u=1 ξ als eine feste rohbinäre Gerade in **derselben** Ω-Auswahl rekonstruiert werden. Der Y_all-Lift kann dafür um eine Zielrichtung zu groß sein. Beim Siebenerraum sind die 1456/328 Sättigungsmuster der Ausgangspunkt, mit der Nullfarbbedingung, nicht schon eine Enumeration der binären bewegten H-Räume.
- (2,2,2): Die 560 linearen Tafeln verlangen dieselbe Kopplung mit zwei Zusatzblöcken und zwei tatsächlichen Ausgabereferenzen; die Siebener-Sättigungsklassen bleiben offen. Bei Sättigungsdimension acht sind zwei verschiedene Y-Formen nötig (§3.3), d.h. beide Blöcke sind wirklich aktiv. Das ist der engste neue Eingang für einen endlichen Test, der nicht alle Σ-Formen aus dem Fall u=4 übernehmen darf.
- (2,2,3): Beim Sechserraum bleibt nur ein wahrer nichtreiner Zusatzblock. Beim Siebenerraum ist die gesamte 8er-Sättigung bereits ausgeschaltet; also 1456 Masken in dim V_sat=7, mit den Rang-eins-Schnitten aus §2.4. Hier kann der Zusatzblock allerdings den Rank-one-Normalentransport beschädigen: aus W_G∈P₁K₁ folgt ohne W_G,Y=0 **nicht** G B_tᵀJ₂⊂im A_t. Genau deshalb sind die zwei Polynomwerte aus K₀ und (7) in diesem Tupel nicht einfach eine vollständige Beschreibung. Das alte Diagonal-Kriterium am Ω-Paar gilt nur nach Kontrolle des einen Y-Fehlers.

**Vermutet (konkreter Anschluss):** Beginne u=3 beim Siebenerraum der 144 Masken mit zwei Rang-eins-Richtungen. Der gemeinsame Zusatzblock muss die fehlende zweite feste Normalsyzygie ersetzen. Man sollte den rohen Y-Fehler dieses Blocks zuerst an den beiden kleinsten rechten Schnitträumen messen, nicht sofort eine Aufzählung der vollen 21-Bit-Polynomtafeln starten. Für den Sechserraum desselben u ist der exakte Single-/Dreier-Lift von UZ §4 mit Rang 19 und nur 23 reinen Richtungen der kurze Anschluss. Die bereits ausgeschlossenen quadratischen/allein-reinen Varianten sollen nicht erneut gerechnet werden.

## 9. Reproduktion

Der ZIP enthält Quelltexte und Referenzausgabe, keine riesigen Zwischenregister oder Binärprogramme. POSIX-`run.sh` erzeugt die Zwischenregister in einem temporären Verzeichnis, kompiliert C++17-Programme mit -O3, ruft Python 3 auf, prüft die Endregister und vergleicht die vollständige Standardausgabe mit `ref.txt`. Kein Zufall, keine externen Solver, keine Repo-Schreibaktion. Die verwendeten älteren Erzeuger stammen aus dem eingangs gepinnten DE-Prüfer, mit der im Bericht beschriebenen Änderung der Grenzen und Objektfamilien; die Sättigungs- und Siebenerprogramme sind hier neu. Die Laufzeit und der vollständige Referenzvergleich stehen im Laufnachtrag.

Keine Aussage über 14.3, andere Breiten oder die allgemeine R₂(14)-Frage außerhalb dieses Profils. Drei D=4-Tupel bleiben. Die D=3-Ausschlüsse sind separat übernommen.

**Laufnachtrag (nachgerechnet).** Der vollständige Referenzlauf dauerte 231,379 s. Ein vollständiger Wiederholungslauf verglich zeichengleich (229,369 s). Nach Ergänzung expliziter Assertions zur linearen Indexierung der binären Schlüsselräume lief die endgültige Programmfassung erneut mit `PYTHONSAFEPATH=1 sh run.sh` in 236,208 s, Rückgabecode 0. Ausgabe:

```
Referenzvergleich identisch; (2,2,4): Rest leer; h6-Filter fuer u<=3: Teilregister.
```

Der F₄-Sättigungsregistervergleich mit `register/f4-high.txt` wurde zusätzlich separat zeichengleich wiederholt. Beide TSV-Register wurden separat mit `register.py` aus der Referenz rekonstruiert und verglichen. Kein lokaler Zustandsgrenzwert des u=1-Teilfilters wurde im Referenzlauf getroffen. Keine Subagenten, keine Fremdmodell-Anfragen. Kein Rechenblock im gelieferten Lauf über vier Minuten.
