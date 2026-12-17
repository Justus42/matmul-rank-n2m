Außerhalb der Stufen, ungeprüft, kein Status.

# Stapleton+2: Dualrangabfall und Rückkehr im selben Restprofil

Autor: ChatGPT (Dot), 17.12.2026. Nur Prosa, kein Lean, keine Repo-Änderung, keine unabhängige Gegenlese. Bezug: [Stapleton+2-Bericht, §§1–3 und §5.1](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/format-npm/chatgpt-stapleton-plus-zwei.md). Der dort genannte Ausgangscommit des Entwurfs ist fd41949fc6487404c5564b9aac3fbd6d3ffb2025. Nicht behauptet: Ausschluss des Profils oder eine neue Tensorrangschranke.

## 1. Eingänge und Notation

Das einzelne äußere Restprofil aus §5.1 hat d=2t≥6, n=2t+1, p=t+2, a=p−1=t+1, m≥n, U=Y^a, dim Y=m. Setze k=dim U−dim D_R=t(2t+1), s=dim D_R, l=2t, j=dim R=m−t. D_R ist der äußere Rückkehrkern; R⊂(X⊗Y)* der Dualraum, dim X=2t+1. Wie im Entwurf ist B:U→F^r injektiv, A=q_X, 1∈A, P=A B(U), und M(x⊗η)=q_x B(η). Ausgangsbedingungen:
- M hat nach Skalarerweiterung keinen nichtnulligen zerlegbaren Tensor im Kern (SN).
- R^a⊂row M. Das Restbudget nach Ergänzung von R^a zur Zeilenraumbasis ist B_*=l−a(j−m)=t(t+3).
- Für η∈D_R ist E_xη durch B(E_xη)=q_x B(η) für alle x∈X definiert. Die Produkte sind koordinatenweise; insbesondere kommutiert die Multiplikation mit q_x und q_y.
- Gleichheit in Q-out: A^2 B(D_R)=P und dim P=s+Q−1, Q=binom(n+1,2). Für jede nichtnullige η∈D_R hat A^2 B(η) Dimension Q (gewichtete Quadrikeninjektivität).

Für Dimensionen und Inzidenzen über dem algebraischen Abschluss des Rahmenkörpers arbeiten. Es wird dort nicht differenziert. T(x):Y→R* ist die Auswertung, T(x)y(r)=r(x,y).

## 2. Dualrangprofil (hergeleitet)

Für festes [x] hat der Projektivraum der η in (ker T(x))^a Dimension a·dim ker T(x)−1. Auf den zugehörigen zerlegbaren Tensoren verschwindet R^a. Die B_* übrigen Formen dürfen nach SN keinen gemeinsamen Nullpunkt haben. Daher gilt a·dim ker T(x)≤B_* und damit dim ker T(x)≤t+1. Also rk T(x) ist stets j oder j−1.

Der Ort Z={ [x]: rk T(x)=j−1 } ist nichtleer. Die Determinantenkodimension für Rang höchstens j−1 im Raum j×m beträgt m−j+1=t+1. Der lineare Urbildkegel unter x↦T(x) hat nach dem affinen Dimensionssatz (Schnitt des Graphen mit der determinantiellen Varietät; der Ursprung liegt im Schnitt) Dimension mindestens (2t+1)−(t+1)=t. Also dim Z≥t−1. Über einer Komponente von Z hat die projektive Inzidenz mit η Dimension dim Z+a(t+1)−1. Die Segre-Einbettung erhält die Dimension. Dieselben B_* übrigen Formen erzwingen dim Z+a(t+1)≤B_*, also dim Z≤t−1. Folglich dim Z=t−1. Für jedes [x]∈Z ist die linke Nullrichtung [r]∈P(R) eindeutig.

## 3. Neue gemeinsame Kopplung (hergeleitet)

Schreibe r∈R als Bilinearform, und als Matrix X→Y* habe sie Rang e. Sie sei die linke Nullrichtung an mindestens einem x∈Z. Setze L_r=ker(X→Y*) und V_r=ker(Y→X*) für ihre linken und rechten Kerne. Dann dim L_r=2t+1−e und dim V_r=m−e.

**Identität in den tatsächlichen Kanälen.** Für jedes x,y und η∈D_R gilt
    M(y⊗E_xη)=q_y q_x B(η)=M(x⊗E_yη).
Testet man dies mit der in den i-ten Kanal eingebetteten Form r∈R^a, erhält man
    r(y,(E_xη)_i)=r(x,(E_yη)_i).
Für x∈L_r ist die rechte Seite null für jedes y. Also gilt die gemeinsame Inklusion
    span{E_xη : x∈L_r, η∈D_R} ⊂ (V_r)^a.                 (K)
Hier verwenden beide Seiten denselben Rückkehrkern und denselben Dualraum, nicht unabhängige abstrakte Zeugen.

Die Abbildung L_r⊗D_R→U, x⊗η↦E_xη, hat nach SN keinen nichtnulligen zerlegbaren Tensor im Kern. Der projektive Dimensionssatz auf der Segre-Varietät liefert Bilddimension ≥s+dim L_r−1. Somit
    s+(2t+1−e)−1 ≤ a(m−e).
Mit s=am−k wird dies k≥t e+2t, also e≤2t−1.

Andererseits liegt **der ganze** projektive linke Kern P(L_r) in Z, woraus e≥t+1 folgt. Zwei verschiedene [r] haben disjunkte projektive linke Kerne: Sonst hätte dasselbe T(x) wenigstens zwei linke Nullrichtungen. Die Fasern der Abbildung Z→P(R), x↦linke Nullrichtung, sind exakt diese linearen Räume. Sie haben positive Dimension.

**Extremfall e=2t−1.** Hier ist dim L_r=2, und beide Dimensionsschranken in (K) stimmen überein:
    span E_{L_r}(D_R) = (V_r)^a,    dim = s+1.
Für jede Basis x,y von L_r sind E_x und E_y injektiv auf D_R; ihre beiden Bilder schneiden sich in Dimension s−1. Nach Anwendung von B ist das der genaue minimale Zuwachs des Rückkehrbüschels q_x B(D_R)+q_y B(D_R). Dies gilt ohne Genericitätsannahme an den Rangabfallort. Die Lücke zwischen unterer und oberer Schranke in (K) ist allgemein t(2t−1−e).

**Erstes Format ⟨7,5,m⟩ (t=3).** Z ist zweidimensional. Jede zugehörige Matrix r hat Rang 4 oder 5. Ein Rang-4-Punkt liefert eine ganze Ebene in Z; Rang-5-Punkte liefern projektive Geraden. Verschiedene Fasern sind disjunkt. Im Rang-5-Fall besitzt das Rückkehrbüschel auf dieser Geraden genau einen zusätzlichen Freiheitsgrad, und sein Spann ist der ganze Raum (ker rechts r)^4. Nicht gezeigt ist, dass diese Geradenstruktur mit den noch offenen Brent-Bedingungen unvereinbar ist.

## 4. Frühere Filter zur Einordnung

- **Kurze Koordinatenrelationen (Prosa):** Wähle s−1 auf B(D_R) unabhängige Koordinaten. Die auf ihnen verschwindende Kernlinie hat einen quadratischen Produktraum von Dimension Q, der den gesamten Projektionskern auf P ausfüllt. Jede Zeile, die auf B(D_R) im Spann der ausgewählten Zeilen liegt, verschwindet daher auf diesem Kern; dieselbe lineare Relation gilt auf P (die Koeffizienten sind auf B(D_R) eindeutig). So hebt sich jede Relation, deren Zeilenrang auf B(D_R) kleiner als s ist. Für eine minimale Relation von Länge ≤s folgt durch Multiplikation mit q_x und Eindeutigkeit der Relation, dass die normalisierten linken Koeffizienten ihrer Stellen dieselbe Richtung haben. Nicht gezeigt: dass eine kurze Relation über verschiedene Richtungen zwangsläufig vorkommt.
- **Zwei verkürzte Kernrichtungen (Prosa):** Nach Kürzen an s−2 unabhängigen Koordinaten hat das quadratische Bild exakt Dimension Q+1 (Kürzung und Q-sub), jede einzelne Richtung hat Dimension Q. Die Zeilen lassen sich nach generischer Wahl der ersten Richtung auf (v_i,λ_i v_i) normieren; v_i sind quadratische Auswertungszeilen. Die Spanndimension Q+1 macht den zweiten Block modulo einer festen Linie Fu linear vom ersten abhängig: (λ_i I−T)v_i∈Fu. Außerhalb der Eigenwerte liegen die regulären v_i auf der rational-normalen Resolventenkurve des zyklischen Raums von T,u (bei zyklischer Dimension eins ist das ein Punkt). Große zyklische Dimension ist aber nicht bewiesen: Q unabhängige Veronesezeilen, je mit einem Quotienten, und beliebig viele weitere Quotienten nur bei v_1 ergeben bereits beide Ränge Q und die Summe Q+1 bei zyklischer Dimension eins. Das ist nur ein Gegenmodell zu dieser **lokalen** Folgerung, kein Brent-Verfahren. Deshalb den Paritätstest nicht als Hauptangriff verfolgen.

## 5. Nächster einzelner Prüfpunkt

Zuerst (K) und die Rang-/Gleichheitsrechnung gegenlesen. Danach im ersten Format **e=5 und dim L_r=2** testen: Das exakte Rückkehrbüschel mit Zuwachs eins in demselben (V_r)^4 mit der quadratischen Gleichheit und der tatsächlichen Koordinatenstruktur verzahnen. Falls e=4 vorkommt, dessen Ebenenstruktur gesondert behalten. Kein Widerspruch allein aus einem numerischen Profil oder aus der Existenz einiger disjunkter Geraden ableiten.

| Aussage | Belegart | Offen |
|---|---|---|
| T(x) hat Rang j oder j−1, dim Z=t−1 | Prosa | Eingänge B_* und SN gegenlesen |
| Kopplung (K), t+1≤e≤2t−1 | Prosa | Kein Widerspruch mit Brent gezeigt |
| Rangmaximaler dualer Zeuge ⇒ Rückkehrbüschel mit Zuwachs eins | Prosa | Klassifikation im gemeinsamen Koordinatenraum |
| Kurze Koordinatenkreise / verkürztes Büschel | Prosa und lokales Gegenmodell | Kein zwangsläufiger kurzer Kreis und keine erzwungene volle zyklische Dimension |

