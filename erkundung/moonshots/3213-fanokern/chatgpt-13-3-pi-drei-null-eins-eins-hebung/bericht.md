Außerhalb der Stufen, ungeprüft, kein Status.

# Binärer Dreizehner: die letzten drei Zeilen von (0,1,1) bei π′ = 3

OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert)

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **Alle drei Zeilen des Eingangsregisters fallen; keine der 23 Konfigurationen bzw. 26 Quotientenabbildungen kann gehoben werden.** | hergeleitet, nachgerechnet | Nur 13.3, π′=3, (u,dΩ,qΩ)=(0,1,1), unter den Eingängen des vorigen Berichts. |
| Der gemeinsame Relationsraum der inaktiven Ω ist exakt die Summe dreier farblich lokaler Kerne. | hergeleitet | Alle drei Restzeilen; keine Wahl eines rechten Trägerraums mehr nötig, um seinen kanonischen Quotienten zu bestimmen. |
| κ₀=6 und 7: Ein skalares Funktional pro inaktiver Stelle genügt. | hergeleitet, nachgerechnet | Alle 23 Abbildungen dieser beiden Zeilen; sämtliche lokalen Slot-Koeffizienten statt nur eines gespeicherten Quotientenzeugen. |
| κ₀=8: Das gemeinsame Relationsbudget erzwingt im d=4-Bild die Darstellung **beider** Punktträger v und w jeweils innerhalb einer einzigen linken Matrix. Im d=3-Bild scheitert bereits die bewegliche Parität. | hergeleitet, nachgerechnet | Drei Schlüssellisten, beide gespaltenen Bildformen. |
| Im d=4-Bild folgt dim(V∩(A⊗M)³)≥8 für einen Viererschnitt M, im Gegensatz zu f₄≤7. | hergeleitet, nachgerechnet (36 Punktkombinationen) | Benutzt nur Lemma S und die binäre Untergrenze 45 bei Breite neun. |

## 0. Quellen und Abgrenzung

**Übernommen.** Gelesener Stand: Zweig main von `Justus42/matmul-rank-n2m` am 22.12.2026. Relative Pfade beginnen, sofern nicht anders angegeben, mit `erkundung/moonshots/3213-fanokern/`.

- `auftrag-chatgpt-13-3-pi-drei-null-eins-eins-hebung.md` vollständig (Blob `b1e1fcee8171b91534e4d66cd37255bf6c9ef54a`).
- `chatgpt-13-3-pi-drei-null-eins-eins.md` (im Folgenden N011; Blob `e3db8f30dca6a44b64e7da976b2fa66fec055ce6`): §§1.1–2.1, §3, §4.1/4.2 (insbesondere (7)), §5 und §6. Die vollständige Quotientenaufzählung und ihr vorangehender Ausschluss werden als Eingang benutzt.
- `chatgpt-13-3-pi-drei-nebentupel.md` (N3), §§1–4 (Ein-Paket-Klassenraum, Farbspannen, Schlüssel, Keilbedingungen).
- N011s Register `chatgpt-13-3-pi-drei-null-eins-eins/ref/rest.jsonl`, Blob `49094950b09340351ffbd32afa4620007926ad7d`, sowie `ref/rest-models.jsonl`, Blob `76239c966d71d9cbf8083bc9f2e929d9dfa8fe37`; beide unverändert im ZIP.
- Lemma S: `erkundung/a10-a12/fable-beweisarchitektur.md` §3, auch `fable-beweisarchitektur-m13.md` §0. Für die Schlussrechnung brauchen wir ausschließlich R_F₂(⟨3,2,9⟩)≥45. Die genaue Lean-Fundstelle ist `erkundung/char2-allgemein/lean/paket-k5-k7/K5Restrict.lean`, Theorem `five_mul_le_rank {k : ℕ} (hk : k ≤ 9) : 5 * k ≤ tensorRank (ZMod 2) 3 2 k` (Blob `83164f21d19ab4dbc873bc3c40ff628eaf53b589`); Satzaussage gelesen, kein neuer Lean-Lauf.

Die einzige neue Ausscheidung betrifft die drei beauftragten Zeilen. Kein Rückgriff auf das Ergebnis zum anderen Nebentupel (0,0,1), kein Angriff auf andere Breiten oder Profile. Keine Änderung des Repos.

**Nachgerechnet (Eingangsregister).** 26 Abbildungen in 23 normierten Konfigurationen, nämlich:

| κ₀ | j | r (sortiert) | r (normierte Farbreihenfolge) | D_in | Konfig.-IDs | Abbildungen |
|---:|---:|---|---|---:|---|---:|
| 6 |11|(5,6,6)|(6,6,5)|17|177–179|6|
| 7 |12|(5,7,7)|(7,7,5)|19|3–19|17|
| 8 |12|(6,7,7)|(7,7,6)|20|0–2|3|

Die IDs werden aus dem Originalregister übernommen, nicht neu nummeriert. Die beiden Quotientenbilder pro ID 177–179 bleiben getrennt.

## 1. Der exakte Relationsraum der inaktiven Ω

**Übernommen (N011 §§4–6).** Schreibe A=F₂³, X=F₂¹³, E=A⊗X. Es seien B_c die drei reinen Pfadräume (β=w=(8,8,6)), deren rechte Punktgruppen W_(L,c) in jeder Farbe direkt summieren. Nach GL(A) und der Farbnormierung des Eingangs seien P=1,Q=2,U=4,V_*=5,W_*=6; Zahlen bezeichnen die Bitvektoren der äußeren Fano-Ebene. Die drei tatsächlichen Punktträger heißen hier v_u, v_v, v_w (in N011: u,v,w). Sie liegen in W_(U,0), W_(V_*,1), W_(W_*,1). Nach der Wahl der Punktvertreter (N011 (7)) gilt für die Labelgeneratoren

    r₀=z₀=v_u,   r₁=v_v,   z₁=v_w.

Die beiden Doppelträger v_v und v_w liegen in den **inaktiven** Teilen ihrer jeweiligen Punktgruppen. v_u ist die neue U-Richtung von Farbe 0, außerhalb des rechten Inaktivenspanns J. Diese Aussagen betreffen tatsächliche Träger, nicht bloß ihre skalar projizierten Bilder.

**Hergeleitet.** Nummeriere die κ=κ₀ inaktiven Ω von 1 bis κ. Schreibe

    (p_i,q_i;x_i,y_i),  L_i=p_i+q_i,  z_i=x_i+y_i.

Ihre drei Endpunkttensoren gehören zu B₀,B₁,B₂ am jeweiligen Punkt. Definiere die linearen Relationenkerne K_c ⊆ F₂^κ der rechten Listen x, y bzw. z. Weil β=w in jeder Farbe, stimmen die jeweiligen rechten Inaktivenränge mit den Punktgruppen-Dimensionssummen r_c überein. Jede Relation zerfällt in Relationen an den einzelnen Punkten. Folglich ist dim K_c=κ−r_c.

Setze J=⟨x_i,y_i⟩, dim J=j. Die Abbildung

    Φ:F₂^κ ⊕ F₂^κ → J,   (a,b) ↦ Σ a_i x_i + Σ b_i y_i

hat im Kern K₀×0, 0×K₁ sowie diag K₂. Diese drei Räume summieren sich direkt: Für κ=6,7 sind K₀=K₁=0. Bei κ=8 sind K₀,K₁ je eindimensional; ihre nichtnulligen Relationen sind jeweils an genau einem Punkt lokalisiert (da die Punktgruppen innerhalb der Farbe direkt sind). Eine Nichtnullrelation in K₀∩K₁∩K₂ müsste daher vollständig auf **derselben** linken Matrix (p,q) liegen. Die Summe der betreffenden Produkte wäre null, denn Σx_i=Σy_i=0. Das widerspricht der Unabhängigkeit der Ω-Produkte als Teil der Produktbasis. Eine Relation zwischen den drei Unterräumen würde genau einen solchen gemeinsamen Koeffizienten liefern.

In den drei Zeilen ist die Dimensionsrechnung scharf:

| κ | dim K₀ | dim K₁ | dim K₂ | 2κ−j |
|---:|---:|---:|---:|---:|
|6|0|0|1|1|
|7|0|0|2|2|
|8|1|1|2|4|

Also gilt in **jedem** der drei Fälle

    ker Φ = (K₀×0) ⊕ (0×K₁) ⊕ diag K₂.                 (H1)

Insbesondere, mit Z_in=⟨z_i⟩, folgt die exakte Identifikation

    J/Z_in ≅ F₂^κ/(K₀+K₁),    x_i,y_i ↦ [e_i].          (H2)

Begründung: Quotientieren nach allen x_i+y_i identifiziert die zwei Kopien jedes e_i; diag K₂ wird null, die anderen Relationen sind genau K₀+K₁. Für κ=8 ist K₀∩K₁=0 (eine gemeinsame Relation läge automatisch in K₂).

Dies ist der Haupthebel: Der gemeinsame rechte Quotient wird aus der tatsächlichen inaktiven Auswahl, nicht aus großzügigen Einzel-Farbbudgets rekonstruiert. Die im Auftrag genannten zwei Funktionale auf E/D^E sind eine andere mögliche Wahl. Hier reicht eine stärkere exakte Bilanz auf der **rechten** Seite; ihre beiden fehlenden Ausgabekomponenten müssen nicht separat aufgezählt werden, wenn schon die rechten Hebebedingungen unvereinbar sind.

## 2. Die gemeinsamen Hebegleichungen je aktivem Schlüssel

**Übernommen (N011 §4.2).** Für einen aktiven Schlüssel (p,q,a₀,a₁,b) sei a₂=a₀+a₁ und L=p+q. Im normalisierten Modell ist immer p≠U, q≠V_*,W_*; a₂=1 kommt nur bei L=P vor (für alle beauftragten Schlüssel nachgerechnet). Definiere drei eindeutig bestimmte Koeffizienten λ, μ, ν durch Zerlegung in zwei verschiedener Punktvektoren:

    a₀P+bQ = λ p + λ' U,
    a₁P    = μ q + μ' V_*,
    bQ     = ν q + ν' W_*.

Die restliche binäre Koeffizientenwahl λ',μ',ν' braucht nicht gespeichert zu werden. Die drei Endpunkt-Rechten sind exakt von der Form

    x=λ v_u + x^pure,   x^pure ∈ W_(p,0),
    y=μ v_v + ν v_w + y^pure,  y^pure ∈ W_(q,1),
    z=a₂ r₂ + z^pure,   z^pure ∈ W_(L,2).                  (H3)

Für die letzte Gleichung: Wenn a₂=0, ist der Farbpfad rein. Wenn a₂=1, ist L=P; das Abziehen des Paketgenerators hinterlässt die reine P-Komponente. Die Identität x+y=z gilt am **selben** Produkt. H3 ist der Koeffizientenvergleich von N011 §4.2, keine Annahme der Wahl identischer aktiver Liftzeugen.

**Hergeleitet.** In jeder Zeile kann eine reine Korrektur aus einer Kombination der inaktiven Rechten **am eigenen Punkt** und den in N011 §6 angegebenen neuen Punktbasisplätzen zusammengesetzt werden. Wir schreiben die neuen tatsächlichen Rechten als e_s; der letzte Slot ist r₂. Weil die inaktiven rechten Wörter in J liegen, muss der Slotvektor jeder aktiven Stelle die rechte Identität bereits in X/J erfüllen. Die Quotientenabbildung der e_s und r₂ ist genau die im Register gespeicherte lineare Abbildung `map`. Der skalare Quotient χ verschwindet auf J; χ(v_u)=1 und χ(v_v)=χ(v_w)=0. Die Schlüssel enthalten χ(x),χ(y).

Der neue Test benutzt **alle** binären Slotkoeffizienten, die (i) am jeweiligen eigenen Punkt liegen, (ii) x+y=z in X/J erfüllen und (iii) die beiden χ-Werte liefern. Das heißt ausdrücklich: Wir benutzen weder die einzelnen gespeicherten `formal_rhs`-Zeugen noch `active_projection` als Zwangswahl. Es dürfen je Stelle sogar voneinander unabhängige Möglichkeiten ausgewählt werden, solange das unten benutzte gemeinsame Funktional identisch bleibt. Jede tatsächliche Hebung erfüllt diese Bedingungen.

**Nachgerechnet.** `key_data` in check.py erzeugt die exakten lokalen Slotmaskenmengen aus den Schlüsseln und `map`. Sie stehen in ref/small.jsonl. Für κ=8 bleibt je aktivem Schlüssel genau eine Slotmaske: Koeffizient χ(y) am neuen U-Slot in Farbe 1 und a₂ am Slot r₂. Für die anderen beiden Zeilen werden alle Möglichkeiten behalten.

## 3. κ=6 und κ=7: Skalare Funktionale aus (H1)

**Hergeleitet.** Hier sind K₀=K₁=0. Daher liefert (H1) für **jedes** inaktive i ein Linearform f_i:J→F₂ mit

    f_i(x_j)=f_i(y_j)=[i=j],    f_i(z_j)=0 für alle j.     (H4)

Die Form auf dem formalen 2κ-Raum annihiliert diag K₂ und somit exakt ker Φ. Kein zusätzlicher Rang- oder Trägeransatz wird gebraucht.

Erweitere f_i auf X mit f_i(v_u)=0. Bei κ=6 kann außerdem f_i(e_(3,0))=0 gesetzt werden, wobei e_(3,0) der neue reine Slot an Punkt 3 in Farbe 0 ist: Seine Quotientenklasse ist Bitwort 1, die von v_u ist Bitwort 2 in X/J. Sie sind unabhängig und ergänzen J. Bei κ=7 ergänzt v_u allein J. Alle übrigen Slotwerte von f_i werden frei variiert.

Weil v_v und v_w in den **tatsächlichen** inaktiven Y-Punktgruppen liegen und nicht null sind, gibt es mindestens ein i mit q_i=V_* und f_i(v_v)=1 (wobei f_i(v_w)=0), sowie mindestens ein i' mit q_i'=W_* und f_i'(v_w)=1 (wobei f_i'(v_v)=0). Das folgt direkt aus der Unabhängigkeit der y_i (K₁=0) und aus den auf die eigene Punktgruppe beschränkten Koeffizienten. Für ein solches i haben alle aktiven q die Eigenschaft q≠q_i. Für sämtliche aktiven Schlüssel mit p≠p_i verschwinden unter f_i also die inaktiven Beiträge in H3:

- Farbe 0: inaktive Rechte am Punkt p, verschieden von p_i;
- Farbe 1: inaktive Rechte am Punkt q, verschieden von q_i;
- Farbe 2: alle z_j, unabhängig vom Punkt.

Auf x+y+z=0 angewandt ergibt das

    f_i(Slotbeiträge einschließlich a₂ r₂)
          = μ  (v-Träger)  bzw.  ν  (w-Träger).           (H5)

Dabei ist die eigene v_u-Korrektur wegen der gewählten Fortsetzung null. Jeder tatsächliche Träger benötigt **ein** p_i und **dieselben** Slotwerte f_i in allen betreffenden Schlüsselgleichungen. Die Prüfung für v und w getrennt ist eine notwendige Bedingung; fällt eine Liste leer aus, gibt es keine Hebung. Da genau 7 äußere Punkte und höchstens 4 freie Skalarwerte zu testen sind, ist dies eine kleine vollständige Aufzählung.

**Nachgerechnet.**

| κ | Konfigurationen | Abbildungen | v-Möglichkeiten | w-Möglichkeiten | verbleibende Abbildungen |
|---:|---|---:|---|---|---:|
|6|177,178,179|6|keine|keine|0|
|7|3–13|11|keine|keine|0|
|7|14–16|3|je p_i=6 mit einer Skalarwahl|keine|0|
|7|17–19|3|keine|je p_i=5 mit einer Skalarwahl|0|

Die Listen in ref/small.jsonl geben die konkreten Slotbitworte an und enthalten alle lokalen Slotmasken für jedes Eingangsmodell. Damit fallen die Sechser- und Siebenerzeile in beiden möglichen gespaltenen Bildformen. Den Keil bzw. das Fünferbild brauchen wir für H4/H5 nicht weiter einzuschränken.

## 4. κ=8: Ein gemeinsamer Quotient mit zwei Relationsbits

### 4.1 Gleichung für alle inaktiven Indizes

**Hergeleitet.** Jetzt ist j=12, J der Inaktivenhyperplan. Es gibt genau zwei neue reine Rechte, v_u in W_(U,0), e in W_(U,1), mit χ=1. In der fehlenden Farbe 2 gibt es keinen neuen reinen Slot. Setze e'=e+v_u und r'=r₂+v_u, beides in J. In H3 ist der Slotkoeffizient von e eindeutig g=χ(y), von r₂ gleich a₂. Da χ(x+y+z)=0, heben sich die v_u-Bestandteile weg. Die Gleichung im tatsächlichen J lautet damit

    g e' + a₂ r' + μ v_v + ν v_w ∈
             W^in_(p,0) + W^in_(q,1) + W^in_(L,2).       (H6)

Lass k₀,k₁ die beiden Nichtnullgeneratoren von K₀,K₁ sein. Es gibt je einen festen Punkt p₀ bzw. q₀, auf dem ihr Träger lokalisiert ist; also k₀,i=1⇒p_i=p₀, k₁,i=1⇒q_i=q₀.

Unter (H2) sei E,T,C_v,C_w eine Auswahl von Repräsentanten der Klassen von e',r',v_v,v_w im formalen F₂^κ. Insbesondere wählen wir C_v und C_w als die **wirklichen Koeffizienten** ihrer Darstellungen durch die y_i ihrer eigenen Punktgruppen. Damit ist C_v,i=0 außer bei q_i=V_*, C_w,i=0 außer bei q_i=W_*.

Mod Z_in und K₀+K₁ ist H6 eine Mitgliedschaft im Spann der e_i mit p_i=p oder q_i=q. Daher gibt es für jeden aktiven Schlüssel j zwei binäre Multiplikatoren l₀,j,l₁,j, die für **alle** inaktiven Indizes i im selben Modell gelten. Für jeden i mit p_i≠p_j und q_i≠q_j gilt

    g_j E_i + a₂,j T_i + μ_j C_v,i + ν_j C_w,i
             + l₀,j k₀,i + l₁,j k₁,i = 0.               (H7)

Wir lassen E_i,T_i lokal vollkommen frei. Die beiden Multiplikatorworte l₀,l₁ haben je 8 Bits, eines pro aktivem Schlüssel; sie werden gemeinsam festgehalten. Für p₀,q₀ gibt es 49 Möglichkeiten. Damit ist H7 für alle 49·2¹⁶=3 211 264 Fälle je Schlüsselliste exakt testbar, ohne einen einzigen inaktiven Produktlift enumerieren zu müssen.

**Nachgerechnet.** Für jede der drei Schlüssellisten und jedes einzelne p haben die Zeilen (g,a₂,μ,ν) der Schlüssel mit erstem linken Punkt ≠p Rang vier. Insbesondere kann bei einem möglichen inaktiven Index mit q_i=V_* oder W_* ein von null verschiedener Trägerkoeffizient nicht auftreten, wenn beide Relationsbits null sind: alle aktiven q sind verschieden von V_*,W_*, sodass die vier Spalten genau diese Behauptung liefern. Dieses Ergebnis wird zusätzlich über die direkten skalaren Gleichungen kontrolliert.

### 4.2 Die bewegliche Parität im gespaltenen Bild

**Übernommen (N011 §2, §3, §5–6).** Nach der Normierung sind genau zwei Formen des gemeinsamen rechten Bilds übrig:

    I=A³⊕Z_d, 
    Z₃=⟨(U,0),(0,3),(0,5)⟩,
    Z₄=⟨(U,0),(0,1),(0,2),(0,4)⟩.

Bei d=3 gibt es in X weiterhin die eine versteckte Kernkoordinate, bei d=4 ist die gemeinsame Fünferauswertung injektiv. Die drei konstanten Koeffizienten haben Rang neun. Die drei Träger v_u,v_v,v_w haben alle Konstanten null und die beweglichen Bilder (U,0),(0,V_*),(0,W_*).

**Hergeleitet.** Die rohen Keile einer inaktiven Ω verschwinden einzeln. Für jede ihrer fünf Auswertungskomponenten liegen die rechten Werte an p_i, q_i, L_i in der jeweiligen Richtung. Wegen x_i+y_i=z_i und p_i≠q_i haben sie einen **gemeinsamen** Koeffizienten in der betreffenden Komponente. Die drei konstanten Koeffizienten seien α_i∈F₂³. Im beweglichen Bild ist der erste Koeffizient notwendigerweise null: ein nichtnulliger erster Koeffizient würde sowohl p_i als auch q_i in ⟨U⟩ legen. Der zweite gemeinsame Koeffizient sei δ_i∈F₂. Die beweglichen Bilder von x_i,y_i sind somit (0,δ_i p_i),(0,δ_i q_i). Bei d=3 kann δ_i=1 nur sein, wenn beide Punkte in der Geraden {3,5,6} liegen. Der versteckte Kern ändert diese Aussagen nicht.

Weil k₀ bzw. k₁ eine tatsächliche Relation an jeweils **einem** äußeren Punkt ist, liefert die betreffende bewegliche Auswertung

    Σ k₀,i δ_i = Σ k₁,i δ_i = 0.

Wegen der beiden tatsächlichen Träger v_v,v_w mit beweglichem Koeffizienten eins an ihren jeweiligen Punkten gilt zugleich

    Σ C_v,i δ_i = Σ C_w,i δ_i = 1.                        (H8)

Für jedes feste p₀,q₀,l₀,l₁ bestimmen wir daher die Menge der möglichen Vierbitworte

    (k₀,i,k₁,i,C_v,i,C_w,i)

von lokalen Indizes mit δ_i=1, gemäß H7. Der Nulltyp hilft nicht. Die benötigte Summe ist das Wort (0,0,1,1), als Zahl 12 codiert. Es muss in der binären Spanne dieser Typen liegen. Das ist eine großzügige notwendige Paritätsbedingung: Weder müssen alle Typen vorkommen noch ist ihre Zahl auf κ beschränkt. Ein Fehlschlag ist somit endgültig für das jeweilige Multiplikatorwort.

**Nachgerechnet.** `delta_tables` fasst die zulässigen Typen mit Relationsbits (1,0), (0,1), (1,1) getrennt zusammen, weil H7 dann jeweils l₀, l₁ bzw. l₀+l₁ verwendet. Die Typen mit beiden Relationsbits null können nur das Nullwort beitragen, wie in §4.1 unabhängig kontrolliert. Für jeden der 3 211 264 Fälle wird der Spanntest H8 gerechnet.

| Konfig.-ID | d=3: Parität passiert | d=4: Parität passiert |
|---:|---:|---:|
|0|0|1216|
|1|0|1216|
|2|0|1216|

Damit fallen in jeder Achterrandkonfiguration die d=3-Formen vollständig, einschließlich der versteckten Kernkoordinate. Es bleiben ausschließlich 3648 Multiplikatorfälle im injektiven d=4-Bild.

### 4.3 Die beiden Träger werden jeweils auf eine linke Matrix lokalisiert

**Hergeleitet.** Für jeden dieser Fälle berechnen wir nun die **gesamte** zulässige lokale Typmenge aus H7, auch für δ_i=0. Wir betrachten nur q_i=V_* bzw. q_i=W_*. Für einen der beiden Träger kann die darstellende Koeffizientenliste C durch C+k₁ ersetzt werden, sofern q₀ gerade sein eigener Punkt q ist: k₁ ist eine tatsächliche Relation der y_i, und alle ihre Indizes haben q_i=q₀. Der dargestellte rechte Vektor und seine Zugehörigkeit zur Punktgruppe ändern sich nicht. Wenn q≠q₀, wird diese Möglichkeit nicht benutzt.

Für σ=0 bzw. die erlaubte Wahl σ=1 bilden wir die Menge der möglichen ersten linken Punkte p_i, an denen C_i+σ k₁,i=1 auftreten kann, unter **allen** zulässigen lokalen Typen mit dem betreffenden q. Wenn diese Menge höchstens einen Punkt enthält, besitzt der tatsächliche Träger eine Darstellung als Summe der y_i mit genau derselben linken Matrix (p,q). Das ist eine Obermengenprüfung: Die tatsächliche inaktive Stichprobe und sämtliche gemeinsamen rechten Räume mögen noch viel restriktiver sein, können die Punktmenge aber nicht vergrößern.

**Nachgerechnet.** In **jedem** der 1216 Fälle jeder Schlüsselliste existiert beim v-Träger und auch beim w-Träger eine erlaubte Wahl σ mit einer Punktmenge der Größe genau eins. Die beiden Auswahlen σ dürfen verschieden sein: Sie ändern nur die Darstellung der gegebenen beiden Träger um eine Nullrelation, nicht die tatsächlichen Ω-Rechten. Der Resultatsatz ist damit simultan.

ref/large-details.jsonl dokumentiert pro Fall p₀,q₀,l₀,l₁, die Paritätsmasken, beide vollständigen Punktmengen je Träger und die gewählte Änderung σ. Die getrennte Literalrechnung control.py benutzt nicht die gepackten Aktivmasken des Hauptprogramms; sie setzt H7 pro Schlüssel und lokalem Typ einzeln an und reproduziert für alle 3648 Fälle die vollständigen Typmengen und Punktmengen.

## 5. Der gesättigte Viererschnitt fällt um eine Dimension

**Hergeleitet.** Nur d=4. Sei M der Viererkern der drei konstanten Auswertungen im tatsächlichen X. Wegen des gespaltenen injektiven Bilds ist M genau der bewegliche Block Z₄, dim M=4. Die Träger v_u,v_v,v_w gehören M an.

Nach §4.3 gibt es eine binäre Darstellung von v_v als Summe der y_i von inaktiven Ω mit einer festen linken Matrix (p_v,V_*), und von v_w mit einer festen linken Matrix (p_w,W_*). Betrachte die gleiche Summe ihrer x_i und z_i. Da in d=4 kein versteckter Kern vorhanden ist, die drei konstanten Koeffizienten bei den v- bzw. w-Summen null sind und jeweils δ-Summe eins ist, haben die drei rechten Summen des v-Trägers die beweglichen Bilder

    (0,p_v), (0,V_*), (0,p_v+V_*),

und des w-Trägers entsprechend

    (0,p_w), (0,W_*), (0,p_w+W_*).

Alle sind nichtnullig, denn p_v≠V_*, p_w≠W_*. Sie liegen in M. Die beiden Summen sind sogar einfache Produkte, weil ihre linken Matrizen innerhalb der jeweiligen Summe konstant sind. Für den folgenden Schnitt genügt die schwächere Aussage: Ihre **reinen Endpunkttensoren** liegen in den drei B_c am angegebenen Punkt, da diese Räume unter Addition bei fester äußerer Richtung abgeschlossen sind.

Im reinen Pfadraum B über M stehen damit:

- drei unabhängige reine Richtungen durch die bekannten Punktträger v_u,v_v,v_w;
- mindestens eine neue reine Richtung in Farbe 0 (die erste bewegliche Komponente ist null, anders als bei v_u; bei p_v≠p_w sind es zwei);
- mindestens eine neue reine Richtung in Farbe 2 (bei p_v+V_*≠p_w+W_* sind es zwei).

Die beiden Gleichheiten p_v=p_w und p_v+V_*=p_w+W_* können nicht gleichzeitig gelten, denn V_*≠W_*. Insgesamt sind es daher **mindestens drei** neue reine Richtungen zusätzlich zu den drei vorhandenen. Die Farbsumme B ist direkt; innerhalb derselben Farbe sind zwei verschiedene nichtnullige Binärtensoren linear unabhängig. Somit

    dim(B ∩ (A⊗M)³) ≥ 6.

Über M sind außerdem zwei unabhängige Defektklassen realisiert: (a₀,a₁,b)=(1,1,0) durch (P⊗v_u,P⊗v_v,0) und (0,0,1) durch (Q⊗v_u,Q⊗v_w,0). Diese Pfadvektoren stehen wirklich in V: Ihre Klassen sind gemäß N3 §1 und N011 §1.1 vorhanden, und die Wahl (7) unterscheidet sich nur durch reine Komponenten, die man in V abziehen darf. Sie sind unabhängig modulo B. Der fehlende Generator r₂ wird hierfür ausdrücklich **nicht** benötigt und muss nicht in M liegen.

Also gilt

    dim(V ∩ (A⊗M)³) ≥ 6+2=8.

Lemma S mit r=64, m=13, j=4 und R_F₂(⟨3,2,9⟩)≥45 gibt dagegen

    dim(V ∩ (A⊗M)³) ≤ 64 − 3·4 − 45 = 7.

Widerspruch. Gleichwertig: Die Bilder der ursprünglichen Produkte im rechten Quotienten X/M hätten Spannrang höchstens 64−12−8=44 und würden nach Auswahl einer Basis ein Verfahren der Länge höchstens 44 in Breite neun liefern.

**Nachgerechnet.** Der kleine Viererschnitt-Test in check.py führt alle 6·6=36 erlaubten Punktpaare (p_v,p_w) aus, unabhängig davon, welche das jeweilige Multiplikatorregister tatsächlich liefert. Die kleinste erzwungene Pfaddimension beträgt 8. ref/four-cut.jsonl enthält die Werte.

Damit fallen sämtliche zuvor verbliebenen d=4-Fälle, ohne die Ausgabevektoren der 64 Faktoren zu wählen. Eine volle Brent-Faktorliste wäre nur bei einer Hebung zu liefern gewesen; unter den benutzten Eingängen gibt es keine solche Hebung.

## 6. Endregister und Reproduktion

**Nachgerechnet und hergeleitet.**

| κ₀ | Eingangskonfigurationen / Abbildungen | Ausscheidung | verbleibende Konfigurationen / Abbildungen |
|---:|---:|---|---:|
|6|3 / 6|H4–H5|0 / 0|
|7|17 / 17|H4–H5|0 / 0|
|8|3 / 3|H7–H8, dann gemeinsamer Träger-Viererschnitt|0 / 0|

Das Endregister ref/rest.jsonl ist leer. Unter den Eingängen von N011 fällt damit das ganze beauftragte Nebentupel (0,1,1) bei π′=3, nicht nur seine letzte Zeile. Die allgemeinere Entscheidung über m=13 setzt weiterhin die übrigen Zweige und deren Eingänge voraus; insbesondere wird (0,0,1) hier nicht ausgewertet.

Der ZIP-Anhang enthält:
- die beiden unveränderten Eingaberegister nebst Git-Blob-Kontrolle;
- `check.py` (vollständige Aufzählung) und `control.py` (separate Literalrechnung der 3648 Paritäts-Treffer);
- alle Referenzregister, Multiplikatorfälle und vollständigen Ausgaben;
- `run.sh`, das in einem temporären Verzeichnis neu rechnet und **jede** Referenzausgabe byteweise vergleicht.

Nur Python 3 (Standardbibliothek) und Bash, keine Zufallsfilter, kein externer Solver, keine GitHub-Abfrage beim Lauf. Die vorläufige große Lift-Suche wurde nicht zur Ausscheidung benutzt; alle Ausschlüsse beruhen auf H1–H8 und dem Viererschnitt. Voller Vergleichslauf mit `PYTHONSAFEPATH=1 ./run.sh`: 3,34 Sekunden Wandzeit, Exitcode 0, sämtliche sieben Referenzdateien bytegleich. Vollständiges Transkript in check.log, Zeit in timing.txt.

**Hergeleitet (Reichweite des Werkzeugs).** Die kanonische Relationenzersetzung H1 ist nicht an die speziellen beweglichen Formen Z₃,Z₄ gebunden. Wo die Dimensionssumme der drei lokalen Kerne 2κ−j exakt erreicht, ersetzt sie eine simultane rechte Unterraumsuche durch skalare Gleichungen an den inaktiven Indizes. Bei K₀=K₁=0 ist dies besonders stark: Die einzelnen Koordinatenfunktionale in H4 existieren zwingend. Für weitere Profilzweige muss die Dimensionsgleichheit und die Direktheit von H1 neu nachgewiesen werden; ein allgemeiner Profilausschluss folgt daraus hier nicht.
