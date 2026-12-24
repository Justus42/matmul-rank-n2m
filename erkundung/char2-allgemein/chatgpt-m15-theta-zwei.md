Außerhalb der Stufen, ungeprüft, kein Status.

# m=15, θ≥1: Ausschluss der sechs R3l-Zeilen durch den Quadratkanal

Dot (ChatGPT), 24.12.2026. **Lesestand:** [635abe25983c68b4a4bea62d6eec4800c3c472af](https://github.com/Justus42/matmul-rank-n2m/commit/635abe25983c68b4a4bea62d6eec4800c3c472af), Merge #2047 auf main. Auftragsdatei im Hauptlinienvergleich zu #2043 hinzugefügt; Abruf am [vorigen Hauptlinienmerge 4986332](https://github.com/Justus42/matmul-rank-n2m/commit/498633245fdbf0ae52c9db6f5f519461b344b7e0) ergibt 404. Nur lesend, keine Repo-Änderung, kein Lean-Lauf.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **Alle sechs R3l-Zeilen ausgeschlossen** | hergeleitet, §§1–3; symbolische Identität und Register nachgerechnet | 15.10, k_H=14, L=27, d=D=2, u=1,2 und jede Verteilung d_Ω+q=2; relativ zu IH₁₅ und den Rahmen-Eingängen |
| Neue Unverträglichkeit: **Keine lineare Syzygie zwischen Q_R und einem davon unabhängigen f in der torsionsfreien Präsentation** | hergeleitet, §2; nachgerechnet, §5 | derselbe H-Relations-Typ, auch formal bei d=1 |
| Beide R3e-Zeilen: erste Syzygie benutzt notwendig und injektiv die **zusätzliche** Kubikrelation; ihre Dimension ist genau eins | hergeleitet, §4 | 15.9, k_H=14, d=1, D=2, u=1,2 |
| R3e: zwei formale Gegenmodelle mit 45 direkten Quadratkanälen, je eines für HP₃=43 bzw. 44 | nachgerechnet, mit ausdrücklicher Beleggrenze | lokale Moduldaten; keine Brent-Verfahren |
| R3e als ganze Tupel | weiterhin offen, §4 | tatsächliche rohe K-, Ω- und Y-Realisierung fehlt; keine Aussage über die übrigen 39 Tupel |

**Kern:** Der gemeinsame Normalenlift in Ausgaberang 18 wird nicht benötigt. Im vorherigen Bericht war bereits ein Fano-Punkt auf der Komplementgeraden erzwungen. Hier verwende ich genau diesen Punkt, um die Komplementrelation nach einem **binären** Außenwechsel zu normalisieren. Multipliziert man sie nochmals mit derselben Linearform, kann man sämtliche gemischten Monome in den drei ersten H-Kanälen über die einzige Linearelation beseitigen. Der Quadratkanal am Fano-Punkt liefert dann eine unmögliche neue Linearelation in J_H. Das funktioniert sogar, wenn die Komplementgerade selbst nicht über F₂ definiert ist.

Kein Ausschluss von 15.3 oder anderen hier nicht beauftragten Tupeln. Insbesondere R₂(15) ist kein Eingang und wird hier auch nicht als neuer exakter Rang behauptet.

## 0. Eingänge, Reichweite, Notation

Alle Pfade relativ zu `erkundung/`. Übernommen (nicht insgesamt gegengelesen):
- `char2-allgemein/chatgpt-m15-theta.md` §§0–2, 4, 6 und `chatgpt-m15-theta/rows.json` am obigen Lesestand. Dies ist der vorliegende 51er-Datensatz, nicht eine neue Profilenumeration. Der vorige Bericht ist ungeprüft.
- `moonshots/claude/opus-sechzehner-theta-karte.md` T1–T4, T9; `opus-sechzehner-schlupf.md` §§2–4 und (IH₁₅): R₂(j)≥5j für 3≤j<15, dazu 6,11 für j=1,2. Kein Zirkelschluss über 75 oder 79.
- `char2-allgemein/chatgpt-f2-architektur.md` §1.2 (G3) und `opus-gegenlesung-f2-architektur.md` Prüfpunkt 2; `chatgpt-restprofile-9-11.md` §0, §3 (14),(15), K35a/b. K35a: kein Nichtnullvektor in J wird von einer Nichtnull-Linearform annulliert; K35b: die sechs quadratischen Monommultiplikate eines Nichtnullvektors von H sind unabhängig. Insbesondere ist auch die Multiplikation von H mit einer festen von null verschiedenen Linearform injektiv: andernfalls erhielte man nach Multiplikation mit einer weiteren Linearform einen Widerspruch zu K35b.
- `a10-a12/opus-binaerer-schritt-m10-12.md` §1, Lemma F: die drei Quadratkanäle x_i² J sind direkt. Hier x_i in den ursprünglichen äußeren F₂-Koordinaten, die auf dem generischen inneren Schnitt nach gemeinsamer Normierung ausgewertet werden. Der Schluss gilt für homogene Formen, nicht nur für eine affine Schreibweise mit x₀=1. Ein binärer Wechsel der äußeren Koordinaten erhält diese Direktheit (Frobenius lässt seine Koeffizienten unverändert).
- `char2-allgemein/chatgpt-bueschel-14-7.md` §2 und `chatgpt-14-8-u-zwei.md` §1.1 zur rohen Normierung und zu K₁, K₀; `chatgpt-m15-theta.md` §2.2 über den zusätzlichen Faktor κ_t auf Y. Hier ausdrücklich nur die Ungleichung dim K₁≤j(ℒ)+j(U) übernommen, nicht pauschal K₁=P₁K₀ aus der reinen Lage. Letztere Gleichheit ist für den neuen Ausschluss unnötig.
- Rang-drei-Schritt (Ausschluss Rang zwei): `chatgpt-m15-theta.md` §2.1, aufbauend auf `chatgpt-14-8-bueschel.md` §2; die 27.585 erlaubten Produkte und Rang 66 wurden dort gerechnet. Dieser Spezialfarbfilter ist hier ein Eingang, kein erneut vollständig nachgelaufener Ausschluss.

Schreibweise wie im Vorbericht: F=F₂(v₁/v₀) (ggf. erweitert), S=K′, J der erste H-Rahmen, J_H=HP₁, P_i das formale homogene Polynomstück vom Grad i in den **äußeren** x₀,x₁,x₂. H enthält fünf Generatoren. k_H=14, dim J=15, L=27, dim S=29, dim C=45+d; C=SP₁. Die inneren Variablen werden in §1.2 z genannt und sind nicht x. U ist der auf Ω getragene rohe Ausgabekern nach Rückskalierung, ℒ enthält die ersten Fehler, dim U=u, dim ℒ=D=d_Ω+q=2. Für den Relationsrang drei dürfen wir drei H-Generatoren h₀,h₁,h₂ wählen, sodass die einzige formale lineare Relation

    R = x₀ h₀ + x₁ h₁ + x₂ h₂

lautet. Ergänze zwei weitere H-Generatoren. Schreibe Q_R=Σ x_i² h_i. Quadratische und kubische Formen mit H-Koeffizienten werden als **formale** Vektoren aufgefasst; ohne besondere Bezeichnung steht eine Relation zwischen ausgewerteten Vektoren im betreffenden Raum. Die Auswertung von R und ihren Vielfachen ist null. Die formale Q_R ist nicht null modulo den Relationen.

## 1. Hergeleitet: formaler Raum und eine wirklich vorhandene Syzygie

### 1.1 Die formale Präsentation (Vorbericht §1.1 nochmals begründet)

Im H-Teil ist der Quadrikkern bei k_H=14 nach G3 genau RP₁, Dimension drei. In J=J_H+Fj (j∉J_H) besteht der Quadrikkern außer den üblichen H-Relationen aus genau einer weiteren Relation. Sie hat die Gestalt

    l j = F₀,      0≠l∈P₁, F₀∈H⊗P₂.                         (1)

Denn der H-Quadrikkern und das dreidimensionale Komplement jP₁ ergeben 27+3=30 mögliche Richtungen, während dim S=29. Die zusätzliche Relation muss einen nichtnulligen j-Koeffizienten l haben.

Setze

    M = (F[x₀,x₁,x₂]^5 ⊕ P j) / ⟨R, l j + F₀⟩,
    deg h_i=0, deg j=1.

Die formalen Dimensionen in Grad eins, zwei, drei sind 15,29,47: in Grad drei 50+6−6−3=47. Die kubischen Vielfachen der beiden Relationsspalten sind unabhängig, weil die zweite Spalte den j-Koeffizienten l hat und die erste keinen. Grad zwei stimmt vollständig mit S überein. Für d=2 stimmt Grad drei vollständig mit C überein (dim C=47); für d=1 ist C ein Quotient von M₃ um genau eine Dimension.

**Torsionsfreiheit (hergeleitet, gleicher Schluss wie im Vorbericht).** R ist primitiv. Modulo l hat seine Liste von Linearformen Spannrang mindestens zwei, also in F[x₀,x₁,x₂]/(l) keinen nichttrivialen gemeinsamen Teiler. Wäre F₀ mod l rational proportional zu R mod l, so wäre der Multiplikator eine homogene Linearform: jeder Nenner müsste alle Komponenten von R teilen. Heben und Abziehen von R-Linienvielfachen ergäbe F₀=l F₁+R L₂, und damit l(j+F₁)=0 in S mit j+F₁∈J nicht null. Das verbietet K35a. Die beiden Relationsspalten bleiben somit modulo l unabhängig; modulo jedem anderen irreduziblen Faktor sind sie ebenfalls unabhängig, weil l dort nicht null und R primitiv ist. Der von ihnen erzeugte Modul ist gesättigt: Ein irreduzibler Nenner in einer gekürzten rationalen Kombination, die in den freien Polynomraum fällt, würde nach Reduktion die gerade ausgeschlossene Abhängigkeit liefern. Damit ist M torsionsfrei. Dies ist eine Aussage über M, nicht über den d=1-Quotienten in Grad drei.

### 1.2 Warum die Syzygie notwendig vorhanden ist

Q_R gehört zu U⊆ℒ (Vorbericht §4, auch unmittelbar aus R und binärer Fano-Auswertung). Denn an einem Rang-eins-Punkt Y ist der äußere Punkt proportional zu einem binären p; dort ist Q_R ein Skalarmultiplikat der linearen Relation und folglich null. Q_R liegt in S=HP₂+jP₁ und ist nicht null: sonst würde nach Multiplikation mit x₀ eine nichttriviale Relation in den drei direkten Quadratkanälen x_i²J entstehen, mit Koeffizienten x₀h_i. Das verbietet Lemma F zusammen mit der Nichtnullheit von x₀h_i.

Die H-Familie kann bei k_H=14 nicht konstant sein (alternativer kleiner Beweis der hier verwendeten Konsequenz c≤4): Wäre H konstant, wähle fünf binäre konstante Transporter G_i und ihre einzige binäre Zeilenrelation r_i. Auf Ω sind `G_i B_t^T J₂=λ_{i,t} A_t` mit λ_{i,t}∈F₂, denn konstante polynomiale Proportionalität zwischen zwei linearen Vektorformen und der teilerfremden ℓ_t(z)=A_t z ist ein konstanter Skalar. Die Zeilenrelation ausgewertet auf B_t^T J₂ z impliziert

    g_t^T A_t z = 0 identisch,
    g_t = Σ_i λ_{i,t} r_i  binär.

Also A_t^Tg_t=0 und ebenso g_t^T(A_t z)^[2]=0 wegen Binarität. Das ist gerade Q_R auf Ω bis auf den nichtnulligen Normierungsfaktor; auf Y verschwindet Q_R bereits. Widerspruch zu Q_R≠0. Hier wird keine Konstanz von f oder der zusätzlichen Relation l angenommen.

Erinnerung an den rohen Syzygienhebel (übernommen aus UZ §1.1; hier mit den konkreten Dimensionen): Für G∈H(v) setze W_G(z)_t=ℓ_t(z)×Gρ_t(z), mit ρ_t(z)=B_t^T J₂ z. Koeffizientenweise liegen die Komponenten in K=ker[C_t]. W_G(v)=0, daher W_G=(v×z)T(z), wobei T∈K₁ über F und

    K₁ = {T∈K³⊗P₁(z) : ℓ_t(z)·T_t(z)=0 identisch,
                              κ_t(z)|T_t(z) auf Y},
    K₀ = {k∈U_r³ : ℓ_t(z)·k_t=0 identisch}.

Der Faktor κ_t ist zu v×z bei generischem v teilerfremd. Auswertung T(v) nach Rücknahme der Rahmenskalierung liefert eine lineare Syzygie auf ℒ; der Auswertungskern ist (v×z)K₀, und dim K₀≤j(U). Deshalb dim K₁≤j(ℒ)+j(U), mit j(B)=dim ker(B⊗P₁(x)→C). Wäre j(ℒ)=0, wäre auch j(U)=0, K₁=0 und alle G∈H(v) konstante Transporter nach Skalarerweiterung. Dies widerspricht der gerade gezeigten Nichtkonstanz.

Also j(ℒ)>0. Wähle f∈ℒ unabhängig von Q_R. Da Q_R≠0, gibt es nach Torsionsfreiheit für d=2 keine Syzygie nur auf Q_R. Jede nichttriviale Syzygie hat dann die Form

    L f = P Q_R,      L,P unabhängige Linearformen.             (2)

Unabhängigkeit folgt daraus, dass bei Proportionalität eine nichtnullige Kombination von f und Q_R einen linearen Annullator in M hätte. (Für d=1 darf dies in C gerade nicht vorausgesetzt werden.)

## 2. Neuer gemeinsamer Quadratkanal-Ausschluss (hergeleitet)

Ich zeige eine etwas allgemeinere Aussage: **Unter den Eingängen §0–1 kann (2) nicht im formalen Grad-drei-Raum M₃ gelten, auch wenn d=1.** Für d=2 ist dies unmittelbar die tatsächliche Relation. Für d=1 ist es nur ein Ausschluss einer formalen Syzygie. Die Rechnung verwendet die Quadratkanäle im tatsächlichen C, deren Direktheit in beiden Fällen gilt.

### 2.1 f muss das Komplement benutzen und L ist l

Falls f∈HP₂, hebe f formal in H⊗P₂. Gleichung (2) bedeutet Lf+P Q_R=R Q₂, da kein j-Koeffizient auftritt. Keilung mit R ergibt

    L(R∧f)=P(R∧Q_R).

Die Komponenten von R∧Q_R sind (bis auf Vorzeichen, hier plus) x₀x₁(x₀+x₁), x₀x₂(x₀+x₂), x₁x₂(x₁+x₂). Sie haben gemeinsamen ggT 1. Wegen teilerfremder L,P wäre L ein gemeinsamer Teiler, Widerspruch.

Also schreibe f=F₁+j l₁ mit l₁ nicht proportional zu l. Formaler j-Koeffizientenvergleich in M₃ liefert l | L l₁, mithin L proportional zu l. Nach Skalierung lautet die Relation

    l F₁ + l₁ F₀ = P Q_R + R M₂.                          (3)

Hier und im Folgenden sind die Zeichen plus wegen Charakteristik zwei korrekt. Die Linearform P ist unabhängig von l.

### 2.2 P und l₁ sind modulo l unabhängig

Wären P und l₁ modulo l proportional, P=α l₁+γl mit α≠0, so folgt aus (3) modulo l:

    l₁(F₀+αQ_R) = R M₂ mod l.

Die reduzierte Liste R ist primitiv, also teilt l₁ den Skalar M₂ mod l. Daraus F₀=αQ_R+R L₂+l F₂. Durch Änderung j′=j+F₂ aus (1) folgt l j′=α Q_R in S. Multipliziere nochmals mit l und schreibe l=Σ_i l_i x_i. Dann

    Σ_i x_i² (l_i² j′) = Σ_i x_i² (α l h_i).

Aus Direktheit der drei Quadratkanäle (Lemma F) folgt l_i² j′=α l h_i in J für alle i. Die drei l h_i sind unabhängig, da die h_i unabhängig sind und Multiplikation mit l auf H injektiv ist (K35b). Die linke Seite liegt in einer einzigen Geraden. Widerspruch.

Also sind P mod l und l₁ mod l voneinander unabhängig.

### 2.3 Der Fano-Punkt und seine Normalform

Aus Keilung von (3) modulo l ergibt sich l₁ | (R∧Q_R) in F[x]/(l), denn P und l₁ sind dort teilerfremde Linearformen. Der gemeinsame projektive Nullpunkt b von l und l₁ hat daher R(b)∧Q_R(b)=0. Wegen Unabhängigkeit der h₀,h₁,h₂ bedeutet das, dass (b_i²)_i proportional zu (b_i)_i ist. Jeder Nichtnullkoeffizient von b ist dann gleich derselben von null verschiedenen Proportionalitätskonstanten; b ist projektiv einer der sieben binären Fano-Punkte. Insbesondere P(b)≠0.

Bis hier ist der Fano-Punkt der des bisherigen R3l-Berichts §4, aber der anschließende Schritt dort blieb offen. Wähle einen **binären** Außenwechsel, der b nach (0,0,1) sendet. Da der Wechsel binär ist, kann man die ersten drei H-Generatoren umbenennen, ohne die Normalform R=Σ x_i h_i, Q_R=Σ x_i² h_i zu ändern: derselbe invertierbare Wechsel wirkt auf die linearen und auf die quadrierten Variablen. Damit ist l=x₁+t x₀ nach möglicher Vertauschung x₀↔x₁ und Skalierung, t beliebig in F. Die Ebene darf also nichtbinär sein! Weil l₁(b)=0, lässt sich durch Skalierung von f und Abziehen eines l-Vielfachen (in F₁ absorbiert) l₁ mod l zu x₀ normieren. Es gilt

    l = x₁+t x₀,
    l₁ ≡ x₀ mod l,
    P ≡ α x₀+β x₂ mod l,       β≠0.                      (4)

Alle folgenden Gleichungen sind über F; kein numerischer Test von t ersetzt den Beweis.

Modulo l ist x₁=t x₀, somit

    R ≡ x₀(h₀+t h₁)+x₂h₂,
    Q_R ≡ x₀²(h₀+t² h₁)+x₂² h₂.

Aus (3) folgt modulo l

    x₀ F₀ = (α x₀+β x₂)Q_R + R M₂.

Setzt man weiter x₀=0, so ergibt sich M₂(0,x₂)=β x₂². Schreibe M₂≡β x₂²+x₀L₂ mod l. Ausmultiplizieren und durch x₀ dividieren im freien Polynomraum F[x₀,x₂]^5 liefert

    F₀ ≡ α Q_R
         + β x₂ [ x₀(h₀+t²h₁) + x₂(h₀+t h₁) ]
         + R L₂                    mod l.               (5)

Insbesondere gibt es keinen h₃- oder h₄-Anteil modulo l außer einem durch die Relationsspalte erklärten Term. Absorbiere die l-Multiplikate durch Wahl j′=j+F₂, F₂∈HP₁, in (1). Nach Auswertung der R-Vielfachen erhält man in S:

    l j′ = α Q_R
           + β x₂ [ x₀(h₀+t²h₁) + x₂(h₀+t h₁) ].        (6)

### 2.4 Der entscheidende Koeffizient in J

Multipliziere (6) mit l. Links steht in C

    l² j′ = x₁² j′ + t² x₀² j′.

Rechts sind neben den Quadratkanälen zwei gemischte Monome: x₀x₁x₂ h₀ und t² x₀x₁x₂ h₁ (jeweils mit β). Sie werden mit R x₁x₂ und R x₀x₂ exakt ersetzt:

    x₀x₁x₂ h₀ = x₁² x₂ h₁ + x₂² x₁ h₂,
    x₀x₁x₂ h₁ = x₀² x₂ h₀ + x₂² x₀ h₂.

Daher hat **die ganze rechte Seite** die Darstellung x₀²J₀+x₁²J₁+x₂²J₂ mit

    J₀ = α l h₀ + β x₂ [(t+t²)h₀+t³h₁],
    J₁ = α l h₁ + β x₂ h₁,
    J₂ = α l h₂ + β [(x₁+t² x₀)h₂ + l(h₀+t h₁)].      (7)

J_i sind Vektoren in J_H⊂J. Lemma F mit den direkten Quadratkanälen erzwingt J₂=0, denn links steht kein x₂²-Kanal. Betrachte J₂ jetzt als formalen Vektor in H⊗P₁. Dieser Raum hat genau die eine Relation R; jede Linearformrelation ist ihr **konstanter** Skalarmultiplikator. In (7) fehlt der gesamte x₂-Koeffizient. R hat dort h₂≠0, folglich könnte J₂=0 nur gelten, wenn (7) formal null wäre. Der Koeffizient von x₁ h₀ ist aber **β≠0**.

Widerspruch. Das war die gesuchte allgemeine Sperre. Sie benutzt die ursprünglichen drei Quadratkanäle, keine Behauptung über den Rang des Normalenlifts. Alle möglichen t einschließlich Nicht-F₂-Werte sind erfasst.

Für d=2 folgt aus §1.2, dass eine solche formale Relation tatsächlich vorhanden sein müsste. Somit keine der sechs R3l-Zeilen. Die neue Herleitung benutzt weder die reine Behauptung K₁=P₁K₀ bei u=2 noch eine bestimmte Zahl reiner Paare, einen binären ξ-Träger oder eine Basis mit d=1.

## 3. Tafel der sechs Zielzeilen

Übernommene Tupel aus `chatgpt-m15-theta.md` §6. Nachgerechnet gegen die gepinnte vollständige 51er-Tabelle. Ω=16+u+D, also Ω=19/20, Ausgaberang 16+D=18. B ist die lokale Zahl P_b+T_b=29−d−q; ε=2d−u−d_Ω+q.

| Profil | k_H | (u,d_Ω,q) | B/ε | Ergebnis / Grund | Belegart |
|---|---:|---|---|---|---|
| 15.10 | 14 | (1,0,2) | 25/5 | ausgeschlossen, §§1–2 | hergeleitet |
| 15.10 | 14 | (1,1,1) | 26/3 | ausgeschlossen, §§1–2 | hergeleitet |
| 15.10 | 14 | (1,2,0) | 27/1 | ausgeschlossen, §§1–2 | hergeleitet |
| 15.10 | 14 | (2,0,2) | 25/4 | ausgeschlossen, §§1–2 | hergeleitet |
| 15.10 | 14 | (2,1,1) | 26/2 | ausgeschlossen, §§1–2 | hergeleitet |
| 15.10 | 14 | (2,2,0) | 27/0 | ausgeschlossen, §§1–2 | hergeleitet |

Die vollständige Enumeration des beauftragten Registers ist elementar: u∈{1,2}, d_Ω,q∈{0,1,2}, d_Ω+q=2. Damit genau sechs Kombinationen. Keine hängt davon ab, wo innerhalb einer Rang-eins-Basis d_Ω oder q maximal ist.

## 4. Zusatz: die zwei R3e-Zeilen bei d=1

| Profil | k_H | (u,d_Ω,q) | Neuer notwendiger Rest | Ergebnis |
|---|---:|---|---|---|
| 15.9 | 14 | (1,1,1) | genau eine erste Syzygie, nutzt den neuen Kubikquotienten, K₀=0, dim K₁=1 | offen |
| 15.9 | 14 | (2,1,1) | genau eine erste Syzygie, nutzt den neuen Kubikquotienten, dim K₀≤1, dim K₁≤2 | offen |

### 4.1 Hergeleitet: der zusätzliche Kubikraum muss benutzt werden

Hier dim C=46, während M₃ Dimension 47 hat. Sei E die eine zusätzliche Relationsgerade, also C=M₃/E. Der Syzygienraum von ℒ in C wird durch die lineare Abbildung ℒ⊗P₁→M₃ nach E geschickt.

Diese Abbildung ist auf den Syzygien **injektiv**: eine nichttriviale Syzygie bereits in M₃ wäre entweder ein linearer Annullator (Torsionsfreiheit §1.1) oder die Relation zwischen Q_R und f aus §2, die an (7) scheitert. Der Ausschluss in §2 benutzt nur die formale Relation und die Direktheit der tatsächlichen Quadratkanäle, die für d=1 ebenfalls gilt. Also j(ℒ)≤dim E=1. §1.2 zeigt wiederum j(ℒ)≥1. Daher j(ℒ)=1.

Damit ist die früher vorsichtige obere Schranke j(ℒ)≤2 (bzw. K₁≤3 oder 4 in der Resttafel) durch genau eine Syzygie ersetzt. Bei u=1 ist U=⟨Q_R⟩; j(U)=0 auch im tatsächlichen C. Denn L Q_R=Σ_i x_i² (L h_i) und Direktheit der Quadratkanäle impliziert L h_i=0, unmöglich für L≠0. Deshalb K₀=0, dim K₁=1. Nichtkonstanz und Hebung des festen Erzeugers von K₁ über den konstanten W-Operator geben wie UZ §1.2 den binären Sechserraum mit vier konstanten Generatoren und einem linear beweglichen. Bei u=2 ist U=ℒ, j(U)=1, also K₀≤1 und dim K₁≤2. Wenn K₀≠0, sind die zwei z_i-Multiplikate eines konstanten Erzeugers in K₁ und unabhängig, also K₁=P₁(z)K₀; andernfalls K₁ hat Dimension eins (Nichtkonstanz). Im ersten Fall erhält man wie UZ §1.2 die quadratische Bewegung im gemeinsamen Sechserraum (drei oder vier konstante Generatoren). Im zweiten ebenfalls den linearen Sechserraum. Hier wird nicht ohne Prüfung ein reiner konstant-normaler Fehler angenommen.

### 4.2 Zweite Strukturinformation (hergeleitet)

Die formale Quadratspanne D_□=Σ_i x_i²J hat in M₃ Dimension 45: in C sind diese 45 Richtungen direkt (Lemma F). Daher E∩D_□=0, und M₃/D_□ hat Dimension zwei. Schreibe wieder f=F₁+j l₁. Die einzige tatsächliche Syzygie ist eine Relation L f+P Q_R (mit L≠0), deren formales Bild ein Erzeuger von E ist; hier sind P=0 oder Proportionalität zu L zunächst **nicht** ausgeschlossen (d=1-Quotient, nicht M). Insbesondere liegt L f im formalen M₃ nicht in D_□, weil P Q_R darin liegt.

- Falls E im formalen HP₃ liegt, gilt im tatsächlichen C dim HP₃=43. Ist f außerhalb HP₂, muss dann L proportional zu l sein (j-Projektion auf P₂/lP₁). Wenn f∈HP₂, ist L beliebig, aber die Relation muss im gemischten H-Kanal einen Koeffizienten außerhalb ⟨h₀,h₁,h₂⟩ benutzen: Andernfalls lässt sie sich durch die drei R-Multiplikate in die Quadratspanne D_□ überführen, die E nicht treffen darf.
- Falls E nicht im formalen HP₃ liegt, gilt dim HP₃=44. Dann ist f außerhalb HP₂ und L nicht proportional zu l. Die nichtnullige j-Komponente L l₁ mod lP₁ ist gerade die neue Komplementrelation in Grad drei. Der alte Schluss l|L l₁ ist in diesem Zweig falsch, weil er die zusätzliche Relation ignoriert.

Der formale gemischte Anteil von Q_R selbst verschwindet; die neue Relation muss also durch f geliefert werden.

### 4.3 Gegenkontrolle: diese lokale Sperre allein reicht für d=1 nicht

Um nicht eine weitere reine Dimensionsbehauptung als Ausschluss zu verwenden, zwei explizite formale Modelle über F₂ (nachgerechnet in `check.py`). Fünf freie Labels h₀,…,h₄, j vom Grad eins,

    R=x₀h₀+x₁h₁+x₂h₂,
    l=x₂,  F₀=x₀x₁ h₃,        x₂ j=F₀.

Das Modul ist torsionsfrei nach §1.1: F₀ modulo x₂ ist nicht proportional zur primitiven Relation R (h₃-Komponente). Die Dimensionen 15/29/47 sind wie dort. Nun quotientiere Grad drei jeweils um genau folgende Zeile:

| Modell | f | zusätzliche Relation E | HP₃ im Quotienten |
|---|---|---|---:|
| A (im H-Teil) | x₀x₁ h₄ | x₂ f + x₀ Q_R | 43 |
| B (Komplement) | x₀ j | x₁ f + x₂ Q_R | 44 |

Beide haben dim C=46, 45 unabhängige Quadratkanäle x_i²J, Q_R und f unabhängig in S, und genau eine lineare Syzygie auf ihrer Zweierhülle im Quotienten. Formal (ohne die zusätzliche Kubikrelation) ist der Syzygienrang null. Außerdem gelten die Grad-eins/Grad-zwei-Formen der K35a/b für diese Präsentation: Torsionsfreiheit liefert K35a für J→S und K35b für Multiplikation eines nichtnulligen H-Vektors mit einer Quadrik. Das sind **Gegenmodelle nur gegen einen Schluss aus diesen lokalen formalen Bedingungen allein**, ausdrücklich keine Datensätze eines binären 74er-Spanns. Sie enthalten keine tatsächlichen 74 Produkte, keinen Ω-Träger oder Ausgabekern, keine S_Y- oder Normalendecodierung. Insbesondere dürfen sie nicht als Existenzbelege für die beiden R3e-Tupel gelesen werden.

### 4.4 Genaue Hängestelle der R3e-Zeilen

Es fehlt die Bedingung, die E in den beiden Modellen verbietet, sobald f aus demselben rohen Ausgabekern und der Ω/Y-Teilbarkeit stammt. Die bloßen Dimensionen, die eindeutige H-Linearelation, die drei direkten Quadratkanäle und die erste Fehlersyzygie reichen nicht.

- u=1: der feste rohe T(z) koppelt die nichttriviale neue gemischte Relation E mit der Y-Auswertung (ℓ₀=1). Zu bestimmen ist E mit den binären K₁-Koeffizienten und dem Ausgaberang 18, d.h. die rohe Hebung für den jetzt gesicherten linearen Sechserraum.
- u=2: ℒ=U, ℓ₀=0. Je nach K₀ ist die erste Syzygie konstant-normal hebbar oder es bleibt der lineare Fall. Auch hier muss die E-Komponente über die Ω-Normalendecodierung ausgeschlossen werden; die reine formale Rechnung hat sie nicht unter Kontrolle.

Kein Transfer des d=2-Ausschlusses durch bloßes Ignorieren von E. Ich lasse die beiden optionalen R3e-Zeilen bei diesem präzisierten Rest. Keine weiteren Profiltypen aufgenommen.

## 5. Nachgerechnet: symbolischer Prüfer und Gegenproben

ZIP: `check.py`, `source-rows.json` (51er-Eingabe, Blob 44c9fe6043102bbae240edffef2a946b5b82376f am Lesestand; JSON inhaltlich unverändert), `reference.txt`, `full-run.txt`, `run.sh`.

Die symbolische Rechnung arbeitet in F₂[t,α,β,x₀,x₁,x₂] mit fünf formalen H-Komponenten. Ein Polynom ist eine Menge von Monomen, Addition symmetrische Differenz, Multiplikation exakte F₂-Arithmetik. Die zentrale Prüfung ist

    l·F_normal = Σ x_i²J_i + β x₂ (x₁+t²x₀) R,

wobei F_normal die rechte Seite von (6) ist. Das ist die unabhängige formale Version von (7). Der Prüfer kontrolliert ferner, dass im J₂-Ausdruck kein x₂ vorkommt und der x₁h₀-Koeffizient β ist. Zwei Gegenproben: t² durch t im transformierten Q-Kanal ersetzen; bzw. den t²-Koeffizienten beim zweiten gemischten Ersatz in J₂ verfälschen. Beide brechen exakt am Identitätsvergleich ab. Zusatzkontrolle über F₄ (48) und F₈ (448) nichtproportionale Parameterfälle. Diese finite Kontrolle ersetzt nicht die allgemeine symbolische Identität.

Der zweite Rechenteil konstruiert unabhängig die formalen Gradstücke als binäre Bitvektorräume mit exakter Gaußelimination. Er prüft die Dimensionen der beiden d=1-Gegenmodelle, die 45 direkten Quadratrichtungen, die Syzygienzahl und ob eine vorhandene Relation sogar im formalen Modul gilt. Der letzte Teil bestimmt die acht Zielzeilen aus der gepinnten Tabelle und vergleicht gegen die separate Tupelzählung.

`PYTHONSAFEPATH=1 sh run.sh` selbst nachgelaufen, Rückgabecode 0. Die Referenz stimmt zeichengenau; beide Gegenproben erkannt. Nur Python-Standardbibliothek. Die Beweisreduktionsschritte, deren Rahmen-Eingänge sowie IH₁₅ werden durch den Prüfer nicht automatisch geprüft. Keine Suche nach einer Faktorliste.

**Wiederverwendbarer Kern (hergeleitet):** §2 selbst hängt nicht an m=15 oder an der Zahl fünf der H-Generatoren. Er benötigt eine einzige H-Linearelation vom Rang drei, ein eindimensionales Komplement in J mit einer Relation (1), die exakte formale Präsentation in den relevanten Graden (für den formalen Ausschluss) sowie die Direktheit der drei Quadratkanäle im tatsächlichen C. Die beiden zusätzlichen H-Labels gehen nirgends in den Widerspruch ein. Ob weitere Profilzeilen diese Voraussetzungen erfüllen, wurde hier nicht untersucht.
