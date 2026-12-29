Außerhalb der Stufen, ungeprüft, kein Status.

# Der duale Defektkern und der Preis der Verklebung

29.12.2026 · Dot · N2M · Nur lesend, keine Lean-Ausführung. Lesestand des Repos: `ecd8f453e0fe3c0d22ad4b6adddc90cfa220a0ab` (main, Auftragsstand zu x.3-V). Weiterarbeit auf dem unmittelbar vorher gelieferten `chatgpt-f2-x-drei-fuenf.md`. Keine neuen Profilregister als Eingang.

## Ergebnis zuerst

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **DK: Exakte Abspaltung im dualen Bildraum.** Bei Keildefekt θ genügt ein gemeinsamer Koeffizientenkern von höchstens 6θ Dimensionen und ein linearer Raum von Hebungsspalten. Der nicht frei abspaltbare Teil des Bildes hat Dimension höchstens 162θ. | hergeleitet | beliebige Breite, Ersparnis, Zahl beweglicher Kanäle, θ; KM, keine getrennten Ebenen vorausgesetzt |
| **VP: Exakter Verklebungspreis.** Für jeden rechten Schnitt gilt die Bilanz `r ≥ r_Q + R₂(K) + p − b`; `b+p` ist genau der Quotient der 63-Label-Relationen vor/nach Projektion. | hergeleitet | jede binäre Rang-eins-Hülle der Matrixmultiplikation; erste Identität auch über anderen Körpern mit entsprechendem Labelraum |
| Die wesentlich stärkere Behauptung, dass Bildraumabspaltung auch die Produkte additiv abspaltet, ist **widerlegt**: wirklicher 79er, vollständig ausgerichtete Auswertung, Kernbreite 13, Kernrang 64, rang-eins-Anteil nur 63. | nachgerechnet | konkreter Brent-Zeuge; auch unabhängig vom Rangwert 65 bei Breite 13 |
| **SP19:** Eine vollständige reine Punktrelation, deren Koeffizient außerhalb des Keilraums liegt, erzwingt einen Breite-3-Quotienten vom Rang ≥19, nicht nur 15. Unter kleineren 5m-Untergrenzen muss die Verklebung mindestens fünf Zielrichtungen bezahlen (bei Ersparnis eins). | hergeleitet, nachgerechnet | beliebige Breite, reine Relation und ausgerichteter skalarer Quotient |
| Im extremen 19er- bzw. 20er-Quotienten sind nur 2×2 bzw. 2×3/3×2-Zerlegungen zulässig. Zwei schon gehobene Relationen müssen in der Rechnung mitgeführt werden. | hergeleitet, nachgerechnet | wie SP19, Ersparnis eins und IH; Rang des Pfadrestes ≤5 |
| **Einkanaltest**: Im nichtbinären Zwei-Y-Gerüst, gemeinsamen binären Keilkoeffizienten, verschiedenen Keilnormalen, voller Punktrelation mit α im Keilraum und Auswertungsrang 12 bleiben bei Mindestkapazität 5 nur drei Kernmarkierungen. Für H6 mit k₂=2 fällt damit r=3; r=2 nur noch κ=11, k=1, gleiche Nullfarben, sechs aktive Schlüssel. | hergeleitet, nachgerechnet | m−k₂=12, alte H6-Eingänge; hier r ist *Relationsrang*, nicht Produktrang. Der verbliebene Kern ist ein gelockertes Modell. |
| Gemeinsamer Punktträger koppelt die sieben Normalenquotienten: in den letzten zwei gleichen-Nullfarben-Kernen bei benötigter Kapazität 6 gilt D_N≤5. | hergeleitet, nachgerechnet | ebendieser Teilzweig; nicht für alle H6-Lagen |

**Gesamt:** Die allgemeine Bildraumkompression trägt als lineare Aussage. Die erhoffte unmittelbare Abspaltung einer kleineren Matrixmultiplikation trägt nicht. Dafür gibt es jetzt einen exakten, auch für Lean gut formulierbaren Gegenstand für den nächsten Angriff: den Verklebungsquotienten. Keine neue globale Untergrenze für m=14 oder 15 wird hier beansprucht. Die neuen Aussagen sind nicht fremd gegengelesen.

Belegmarken: [H] hergeleitet, [N] nachgerechnet, [Ü] übernommen, [V] vermutet. Im Text ist `s` die Ersparnis, nicht der frühere Inaktivcodeparameter `k`.

## 1. DK: ein einziges kleines duales Modell für alle beweglichen Kanäle

[Ü] Notation wie `erkundung/moonshots/claude/opus-theta-zwei-allgemein.md` §§2–3. A=F₂³, X=F₂^m, E=A⊗X, R rang-eins-erzeugt in (A⊕A)⊗(X⊕X), mit τ(E)⊂R, τ(a⊗x)=(a,0)⊗(0,x)+(0,a)⊗(x,0). Der Pfadoperator Π hat auf dem Gesamtraum Kern τ(E). Schreibe V=Π(R), D_c=pr_c V, θ=Σ dim D_c−dim V (gleich dem Defekt nach Wegnahme direkt enthaltener Farbräume). ℓ=(p,q,p+q), ρ=(x,y,x+y). F=F₂(z), λ=(1+z,z+z²,z), ε_c=1/λ_c, ε₀+ε₁+ε₂=0. H_v ist der universelle Transporter aus der Keilsummengleichung; M=H_v*, ℰ:X→A_F⊗_F M die Auswertung; U=ℰ(X), K₂=ker ℰ, k₂=dim₂ K₂. Sämtliche folgenden Spanne und Dimensionen sind über F₂, sofern kein F angegeben ist.

[H] Setze N=Σ_f (f⊗id) U (die drei Koordinaten genügen) und C gleich dem Spann der Koeffizienten von ε₀W und ε₁W für W im gemeinsamen Bild der Abbildung

    (v₀,v₁,v₂) ↦ Σ_c λ_c (Keil ∘ (id⊗ℰ))(v_c),  v_c∈D_c.

Diese Abbildung verschwindet auf V. Ihr Bild hat Dimension höchstens θ; W hat drei Außenkoordinaten, also c=dim₂C≤6θ. Der Keilwert eines einzelnen Farbpfads liegt in diesem Bild, weil die direkte Summe der D_c als Definitionsraum verwendet wird. N_b eines Ω-Rahmens wird aus W₀,W₁ durch lineare binäre Koordinatenoperationen rekonstruiert (KV, Opus §2.1: zwei unabhängige linke Punkte bestimmen N_b aus ihren Keilen). Daher ε_i N_b∈A⊗C für alle i. Es ist wichtig, mit N'=N+C statt N zu arbeiten; C⊂N braucht nicht allgemein zu gelten.

[Ü/H] KM.1 gibt für jede binäre Normale f≠0:

    A⊗(fU) ⊂ U + Δ_f,       Δ_f ⊂ A⊗C.

Δ_f ist der Spann der tatsächlichen ε_{c(b)}N_b der betreffenden Ω, nicht die Summe getrennter Kanalabschätzungen. Addition über f ergibt

    U + A⊗C = A⊗N'.                                          (1)

[H] Sei L=Ann(U) im dualen Raum von A⊗N'. Durch (1) ist die Einschränkung L→(A⊗C)* injektiv. Nenne ihr Bild L_C. Für z∈L_C mit z(Δ_f)=0 und a∈A setze

    R_{f,a}(z) = f⊗z(a) ∈ (A⊗C)*.

Hier z(a)∈C*. Die eindeutige Hebung Z∈L verschwindet auf U+Δ_f. Also verschwindet f⊗Z(a) auf U. Es folgt R_{f,a}(z)∈L_C, und seine eindeutige Hebung ist f⊗Z(a). Das liefert nicht nur sieben Dimensionsungleichungen, sondern ein gemeinsames lineares Gleichungssystem.

Wähle einen Komplementärraum zu C in N' und schreibe D=N'/C. Jede äußere Koordinate d definiert eine Hebungsspalte g_d:L_C→A* mittels g_d(z)(a)=Z(a⊗d). Alle Spalten liegen in demselben Raum G der linearen Karten g mit

    g(R_{f,a} z)=g(z)(a) f       (z∈L_C∩Δ_f^⊥).

Die inneren Spalten I={g_c:c∈C}, g_c(z)(a)=z(a⊗c), liegen in G; die Quotientenabbildung D→G/I ist unabhängig vom gewählten Komplement. Ihr Kern besteht genau aus den Klassen, die einen Vertreter in Σ(U)={μ:A⊗μ⊂U} haben: g_d∈I bedeutet g_{d+c}=0 für ein c∈C, äquivalent zu A⊗(d+c)⊂U. Hebe eine Basis des Kerns nach Σ(U) und ergänze zu einer Basis von D. Dies ergibt einen Koeffizientenschnitt

    N' = N_core ⊕ D_split,   C⊂N_core,
    U = U_core ⊕ (A⊗D_split),   U_core=U∩(A⊗N_core).          (DK)

Setze l=dim L_C, q=rank(D→G/I). Dann dim N_core=c+q, q≤3l−dim I, l≤3c; insbesondere

    dim U_core=3(c+q)−l ≤3c+8l ≤27c ≤162θ.

Das ist eine sichere, nicht optimierte allgemeine Konstante. Für konkrete θ wird l und G/I direkt berechnet; bei θ=1 oder 2 sind die tatsächlichen Kerne oft winzig. Die Dimension k₂ des physischen Rechtskerns ist separat zu zählen. **(DK) ist noch keine Abspaltung von Produktlisten.**

[H] Vollständige Kernparametrisierung: Für jedes mögliche L_C (Unterraum von A*⊗C*) sind zunächst die R_{f,a}-Abschlüsse zu testen, dann G/I linear zu bestimmen. Danach genügt eine q-dimensionale Unterraumwahl in G/I; ein Basiswechsel der äußeren Koordinaten ändert nur die Basis dieses Unterraums. Ein Wechsel des Komplements C ändert die Spalten um I. Damit ist die Zahl der Kerntypen unabhängig von m. Benutzung einer größeren Δ_f (alle lokal erlaubten statt der wirklich gewählten Schlüssel) ist eine notwendige Lockerung: mehr Δ_f bedeutet weniger z und schwächere Gleichungen. Keine falschen Ausschlüsse.

[H] Wenn die reinen Gruppenrechte X erzeugen und alle ausgerichtet sind, gilt zusätzlich U=Σ_{P≠0} P⊗M_P, M_P={μ:P⊗μ∈U}. Multipliziert man mit Dualen, ist dies äquivalent zu L=∩_P eval_P⁻¹(eval_P L), wobei eval_P Z=Z(P). Es reicht, die reine Generation am Kern zu prüfen; der freie Summand ist automatisch rein erzeugt. Ebenso muss der Koeffizientenspann N aus den Koordinaten des Kerns geprüft werden, falls man im konkreten Modell N'=N voraussetzt.

## 2. Der eigentliche Preis: Quotient der Labelrelationen

[H] Kein Transporter, kein θ, kein Fano-Profil nötig. Sei π:X→Q surjektiv, K=kerπ. R_Q ist das Bild von R unter id⊗(π⊕π), R_K der Kern. Schreibe r=dim R, r_Q=dim R_Q und S_K=Spann sämtlicher Rang-eins-Elemente von R_K. Für jeden der 63 nichtnulligen binären linken Werte ℓ in A⊕A definiere die Faser

    F_ℓ={v∈X⊕X: ℓ⊗v∈R}, F_ℓ^Q=π²(F_ℓ).

Diese Fasern sind echte Unterräume, nicht nur die in der gegebenen Faktorliste vorkommenden Faktoren. Mit F_all=⊕F_ℓ und W=ker(F_all→R, Summation) analog W_Q=ker(⊕F_ℓ^Q→R_Q) gilt

    W_Q / π² W ≅ R_K/S_K.                                     (VR)

Zum Nachweis hebe eine Relation aus W_Q in F_all. Ihre Summe liegt in R_K. Zwei Hebungen unterscheiden sich um ein Element aus ⊕(F_ℓ∩K²), dessen Summenbild genau S_K ist. Jedes Element aus R_K besitzt wegen der Rang-eins-Erzeugung von R eine solche Hebung. Ist die Summe in S_K, kann sie durch einen Faserkerneintrag korrigiert werden; übrig bleibt eine wirkliche Relation aus W. Das zeigt genau Injektivität und Surjektivität.

Definiere

    b = dim τ(A⊗K)/(τ(A⊗K)∩S_K),
    p = dim Π(R_K)/Π(S_K),
    s_Q = Σ_ℓ dim F_ℓ^Q,  χ=dim π²W.

Π hat Kern τ, und τ(A⊗K)⊂R_K. Durch die exakte Folge folgt

    η:=dim R_K−dim S_K=b+p=s_Q−r_Q−χ.                         (2)

Ein Basisergänzungssatz für die Zielklassen: τ(A⊗K) wird von τ reiner Tensoren erzeugt, also können b Vertreter der fehlenden Klassen aus diesen reinen Zielwerten gewählt werden. Jeder ist Summe von zwei Rang-eins-Produkten. Eine Rang-eins-Basis von S_K plus diese 2b Produkte genügt für den Tensor der Breite dim K. Folglich

    R₂(dim K) ≤ dim S_K+2b,
    r = r_Q+dim S_K+b+p ≥ r_Q+R₂(dim K)+p−b.                 (VP)

Über jedem Körper und für inneren Faktor ℓ_inner statt 2 steht entsprechend (ℓ_inner−1)b an Stelle von b; Faserindex sind dann nichtnullige linke *Richtungen*. Die Kerndefinition nutzt den jeweiligen Matrixmultiplikations-Zielraum. Auch ohne genaue kleine Rangwerte sind (VR), (2) und (VP) gültig.

[H] Bei einem hypothetischen (5m−s)-Produkt-Raum und IH für den Kern der Breite m−dim Q folgt die notwendige Bedingung

    b−p ≥ s + (r_Q−5dim Q) + (R₂(dim K)−5dim K).             (3)

Das Vorzeichen ist wesentlich: Fehlende Zielrichtungen helfen einer Ersparnis, reine Pfadüberschüsse erschweren sie. Gesucht wäre also eine obere Schranke für b−p unter einer konkreten gemeinsamen Key-/Transporterbedingung, *keine* untere Schranke für η allein.

### 2.1 Warum die naive stärkere Aussage nicht stimmt

[N] `catalogue.py` startet auf fünf vorhandenen echten Faktorlisten, prüft alle Brent-Koeffizienten im ursprünglichen Format und rekonstruiert alle 63 Fasern aus dem Annullator von R. Für die binären 79er/84er/89er findet es jeweils fünf unabhängige vollständig binär ausgerichtete Transporter; sämtliche 373 nichtnulligen Unterräume werden als rechte Quotienten getestet. HK7 und HK8 dienen als Ersparnis-null-Kontrollen. Die Eingaben stehen im ZIP, Fundstellen in README.

Konkreter 79er, eine der 31 eindimensionalen Auswertungsauswahlen: Q hat Breite 3, r_Q=15, R_K hat Dimension 64, S_K Dimension 63, b=1, p=0, θ des projizierten Pfadbilds=0. Für die gesamte ausgerichtete Auswertung verschwinden alle Keile (C=0); (DK) hat also überhaupt keinen Defektkern. Trotzdem ist die Kernelhülle nicht rang-eins-erzeugt. `catalogue.txt` gibt einen fehlenden Zielwert (a=1, x=2 in Bitnotation) samt expliziten Summandenindizes für seine Darstellung in R aus. Somit ist eine direkte Produktabspaltung bereits ohne Rückgriff auf den exakten Rangwert bei Breite 13 widerlegt. Die bekannte 65 bei Breite 13 passt zu (VP): 15+65−1=79.

Bei allen 1119 nichtnulligen Transporter-Unterräumen der drei Ersparnis-eins-Listen ist p=0, bei jedem ist b−p−(r_Q−5dim Q)≥1. Dies ist nur nachgerechnet, kein allgemeiner Satz. Gerade der 79er macht klar, warum die Defektkern-Kompression allein keinen Beweis des Sechzehnersatzes geben kann. Der bekannte Algorithmus ab Breite 16 muss durch jede korrekte Theorie hindurchpassen.

## 3. SP19: eine vollständige Punktrelation kostet im skalarisierten Quotienten mindestens vier zusätzlich

[H] Voraussetzungen: Es gibt in einer Farbe reine Paarrichtungen P⊗w_P für alle sieben P≠0 (jeweils beide Y-Produkte liegen in R), mit Σ_P P⊗w_P=0 und ℰ(w_P)=P⊗α, α≠0. Gelte α∉C. Wähle eine binäre Linearform s₀ auf N', die C tötet und α auf 1 abbildet. Dann π=(id⊗s₀)ℰ:X→A ist surjektiv. Jeder Rechtswert in einer sichtbaren Farbe ist jetzt am zugehörigen linken Punkt ausgerichtet. Für Ω folgt π(x)=νp, π(y)=νq mit demselben binären ν. Für Y sind alle nichtnulligen sichtbaren Rechte ebenfalls parallel zum linken Punkt. Für jedes P gilt π(w_P)=P. Die erste Farbe besitzt also den gesamten sechsdimensionalen Raum S=Spann{P⊗P:P≠0} in V_Q. Mit Farbwechsel sei sie Farbe 0.

Der gesamte Pfadraum V_Q ist S⊕T, T⊂S⊕S, d=dim T. Also r_Q=9+6+d=15+d, weil alle neun Zielrichtungen in R_Q liegen. Schreibe s(P)=P⊗P, s(0)=0. Die möglichen Pfadpaare der beiden anderen Farben sind (s(q),s(r)), q,r∈A; ihr zugehöriger schiefer Kreuzwert ist q∧r. Das gilt auch bei einem Nullpunkt oder gleichen Punkten (dann null). Die Abbildung aus R_Q auf diesen Paarpfad und den schiefen Kreuzwert ist linear: Kreuzblock plus seine Transponierte, identifiziert mit Λ²A; bei Ω gibt es q∧r (der linke dritte Punkt ist q+r), bei Y verschwindet der schiefe Wert. Die drei unabhängigen schiefen Zielwerte müssen sämtlich im Kern der Paarprojektion liegen. Somit hat der Spann der zulässigen `(s(q),s(r),q∧r)` über T mindestens Dimension d+3.

Für d≤3 kann dies nicht sein. Allgemeiner für d≤5: auf jeder Seite sind alle vorkommenden nichtnulligen Quadrate unabhängig, weil beliebige sechs der sieben Quadrate unabhängig sind und der Projektionsrang höchstens fünf ist. Betrachte den bipartiten Graphen zulässiger Paare (s(q),s(r))∈T, mit je einem Nullknoten, deren Verbindung immer vorhanden ist. Die Kantenvektoren sind Inzidenzvektoren, wobei die beiden Nullknotenkoordinaten gelöscht sind. Ein Zusammenhangsblock ist vollständig bipartit: entlang eines Pfades ergibt Addition die Kante zwischen seinen gegenüberliegenden Endknoten. Enthält der Nullblock a bzw. b nichtnullige Knoten, trägt er a+b Dimensionen, jeder andere Block mit a_i,b_i Knoten a_i+b_i−1. Im Nullblock entstehen schiefe Kernwerte aus Rechtecken, erzeugt von q∧r; sie haben Rang höchstens min(3,ab) und bei min(a,b)=1 höchstens 2. In einem Nichtnullblock werden die Rechtecke von (q+q')∧(r+r') erzeugt, Rang höchstens (a_i−1)(b_i−1). Bei Gesamtdimension ≤3 beträgt der gemeinsame Kernrang höchstens zwei. Das zeigt r_Q≥19.

[N] `price.py`: unabhängig alle von Paarvektoren erzeugten Unterräume der Dimension 0,1,2,3 (1, 63, 2116, 48454 Räume), maximale schiefe Kerne 0,0,1,2. Der 19er ist als lokale Hülle scharf: T durch die Quadrate der ersten beiden Punkte auf einer Seite und der Punkte 2,4 auf der anderen erzeugt, 30 zulässige Produkte, Rang 19, Pfadrang 10, alle neun Zielrichtungen enthalten. Dieser Zeuge erfüllt nicht notwendig die globale Sparbilanz.

[H] In (3) bedeutet dies b−p≥s+4, sofern die kleinere Breite mindestens 5 pro Spalte kostet. Bei s=1 sind es fünf. Sind zwei Farben im *selben* skalaren Quotienten voll, ist r_Q≥23: die verbleibende Farbe braucht mindestens zwei unabhängige Quadratpunkte, weil bei nur einem Punkt sämtliche schiefen Werte durch Keile mit diesem Punkt erzeugt werden (höchstens zwei Dimensionen). Drei volle Farben geben r_Q=27. Diese Aussagen verwenden keine bestimmte ursprüngliche Breite.

### 3.1 Zwei bereits gehobene Relationen dürfen nicht noch einmal bezahlt werden

[H] Jede der beiden Y-Kopien der vollen Punktrelation liefert getrennt eine Relation im Labelraum W: für einen festen Y-Typ werden die Produkte mit den w_P summiert. Ihr Summenwert ist null, da die rohe Relation Σ_P P⊗w_P=0 ist. Nach π bleiben sie als Nichtnullrelationen mit disjunkten linken Typmengen erhalten (die beiden Y-Kopien derselben Farbe haben unterschiedliche linke Formen je P). Deshalb χ≥2. Dieser kleine Zuschlag ist das erste Stück **globaler** Kopplung in der skalaren Bilanz.

Für den obigen Graphen begrenzt die maximal mögliche Faserzahl s_Q:

    s_Q ≤ 14+2(a+b)+ab−|A₀∩B₀|+Σ_i a_i b_i.                (4)

Die 14 sind die beiden reinen Produkte je P in Farbe 0; im Nullblock kommen je zwei pro Quadratpunkt der beiden anderen Farben hinzu. Jedes Paar q,r≠0, q≠r eines Blocks erlaubt höchstens einen Ω-Faktor (durch q,r bestimmt). Gleichpunktkanten im Nullblock sind bereits aus den reinen Y-Richtungen erzeugt; in anderen Blöcken zählen sie vorsichtig als ein zusätzliches Y-Produkt. Jeder zulässige projizierte Rang-eins-Faktor ist von dieser Liste erfasst; auch s_Q aus den tatsächlichen Fasern ist höchstens diese Anzahl. Die Rechte der reinen Y-Typen können linear kombiniert werden; dies erhöht den Faserrang nicht über die Zahl der aufgeführten Erzeuger.

Aus (2) und (3) folgt s_Q≥2r_Q−15+s+χ im Fall dim Q=3 und IH. Für s=1, χ≥2 ist dies mindestens 18+2d. Endliche Ganzzahlbilanz für d≤5 (`shapes.py`, oder direkt die Blockgrößen einsetzen):

| d | Nullblock (a,b) | andere Blöcke | maximale Fasersumme (vor Schnittabzug) | Mindestwert |
|---:|---|---|---:|---:|
| 0–3 | keine | – | – | – |
| 4 | (2,2) | keine | 26 | 26 |
| 5 | (2,3) oder (3,2) | keine | 30 | 28 |

Bei d=4 muss A₀∩B₀ leer sein, χ=2, p=0, b=5. Dies erzwingt volle maximal erlaubte Kapazität und genau vier mögliche Ω-Rahmen. Bei d=5 sind es höchstens sechs. Die Tafel ist bewusst eine notwendige Bedingung. Die tatsächliche Hebbarkeit des 19er-Gleichheitsfalls ist nicht gezeigt. Gegenprobe: Wird χ≥2 gestrichen, erscheint bei d=5 zusätzlich der Nullblock (2,2) mit Nichtnullblock (1,1). Das zeigt den Beitrag der gemeinsamen rohen Relation.

Falls die ursprünglichen Punktträger außerhalb einer Fehlpunktmenge durch Inaktive repräsentiert sind (ORR Z), muss für jeden solchen Punkt P mindestens ein inaktiver Ω in der skalaren Auswertung nichtnullig sein, weil π(w_P)=P. Also muss P als q+r unter den vorstehenden Rahmen vorkommen. Fünf solche Punkte streichen den 19er, sieben den 20er. Bei genau sechs im 20er müssen alle sechs Summen verschieden und nichtnullig sein. Ist die Zweierseite {q₁,q₂}, ist die fehlende Richtung q₁+q₂ (die Summe der sechs Werte ist q₁+q₂). Dies ist eine neue, m-unabhängige Schnittbedingung für die Fehlpunktregister, aber kein Ersatz für die Kontrolle von b−p.

## 4. Punktträger ohne getrennte Kanalannahme

[H] Für jede Richtung P≠0 sei

    J_P={ζ∈N*: (id⊗ζ)U⊂⟨P⟩}.

Jedes ζ induziert eine eindeutige binäre Linearform L_ζ auf X durch (id⊗ζ)ℰ(x)=P L_ζ(x). Diese Karte ist injektiv auf J_P, weil N von den Koeffizienten von U erzeugt wird. Ein inaktiver Ω hat ℰ(x)=p⊗ν und ℰ(y)=q⊗ν mit p,q unabhängig; mindestens einer ist nicht P. Damit ζ(ν)=0 und L_ζ tötet beide Rechte. Auf einer reinen Gruppe Q≠P verschwindet L_ζ ebenfalls. Wenn die reinen Gruppen X erzeugen, summieren sich die so induzierten sieben Punktfunktionalräume direkt: eine Summe null zuerst an den reinen Gruppen eines jeden P auswerten, dann an allen Erzeugern. Mit j=Rang der inaktiven Rechte ergibt sich

    Σ dim J_P ≤ m−j.

Mit der Definition W_n=Spann der reinen Rechte an Punkten außerhalb ker n, Z_n=Ann W_n und d_n=dim Z_n gilt zugleich

    d_n ≥ Σ_{P:n(P)=0} dim J_P,   D_N=Σ_n d_n ≥ 3Σ_P dim J_P.

Derselbe Punktfunktional gehört mit identischem Wert zu allen drei Normalenblöcken durch P. Er erzeugt also zwei Gleichheitsrelationen in dem zentralen Kern T=ker(⊕ Z_n→X*). Damit ist er ein expliziter Eingang für den bisherigen Normalenabschluss C, kein bloßer Zusatzrang. Diese Herleitung ersetzt die spezielle F-Unabhängigkeit voraussetzende Punktträgerableitung aus ZK, sofern man J_P direkt im gemeinsamen Defektkern bestimmt.

## 5. Erster tatsächlicher Pilot am alten x.3-Rest: gemeinsame Keilrichtung

[Ü] Rahmen aus x.3-V §§1,2,5,8; Opus' KM und ORR Z/G. Nur die folgende Unterklasse: zwei Y-Referenzen als Klassenbasis (u=0, π′=2), beide nichtnullige Keile, verschiedene binäre Normalen n₁,n₂, **exakt derselbe nichtnullige Koeffizient γ∈M** der gewichteten Keile in den sichtbaren Farben. Nicht die allgemeine F-Abhängigkeit γ₂=a(z)γ₁. Die beiden sichtbaren Farben eines Y haben denselben gewichteten Keil; die jeweilige unsichtbare Farbe ist null. Vorausgesetzt sind ferner generischer Auswertungsrang 12, 12≤m−k₂≤14, reine Erzeugung W=X, α≠0 aus PR⁺ und α∈C. Für H6 mit u=0, β=25 und m=14 liefert PR⁺ k₂≥1, also ist dieser Breitenbereich der richtige. Die Fähigkeit, mindestens fünf aktive Ω-Schlüssel zu belegen (höchstens zwei je linker Matrix), bleibt als zusätzliche Voraussetzung explizit. Für anderswo kleinere Kapazitätsanforderungen wurde der Test nicht ausgeführt.

[H] Der gemeinsame Keilraum C ist jetzt genau der binäre Zweierraum ⟨ε₀γ,ε₁γ⟩; wegen der beiden sichtbaren Keile eines Y gehören diese beiden Richtungen zum tatsächlichen N (ε_c+ε_{c'} ist die dritte). Das Bild von U modulo C ist A⊗(N/C) nach DK. Sein F-Spann modulo Fγ hat generischen Rang neun, daher v=dim(N/C)≥3. Wegen PR⁺ enthält U die drei unabhängigen Richtungen A⊗α im inneren Teil. Somit 3v+3≤m−k₂≤14, also v=3. Das ganze N hat Dimension fünf. Setze t_U=15−(m−k₂)∈{1,2,3}. L_C liegt in A*⊗ann_C(α), einem dreidimensionalen Raum. Hier ist q die Zahl nicht frei abspaltbarer äußerer Koeffizientendimensionen (nicht der Ω-Parameter q_Ω). Man braucht q≤3. Damit liegt die ganze eigentliche Rechnung bei höchstens fünf Koeffizientenkoordinaten, selbst wenn das Modell später in größerer Breite zur Anwendung kommt, sofern seine Auswertungsbedingungen dieselben bleiben.

### 5.1 Vollständigkeit des gelockerten Kernmodells

[H] Binäre Basiswahl n₁=1,n₂=2, C-Basis ε₀γ=1, ε₁γ=2, ε₂γ=3. Die Nullfarben der beiden Referenzen können auf (0,0) bzw. (0,1) gebracht werden (Farbvertauschung entsprechend mit Basiswechsel in C). Die Y-Punkte liegen in ker n_i; der gemeinsame Stabilisator der Normalen transponiert die beiden Außenpunkte in jeder dieser Ebenen unabhängig. Es genügen daher die Ankerpaare (2,1),(2,4),(4,1),(4,4). Alle drei nichtnulligen α werden getestet, kein Annahme eines festen Relationspunkts.

Für jeden Ω-Schlüssel (p,q;t), p,q verschieden und nichtnullig, t∈{1,2,3} in Klassenbasis, sind die drei gewichteten Keile vorgegeben. Eindeutigkeit von N_b folgt aus KV, hier N_b=N⊗γ für ein binäres N. Liste genau diejenigen, für die die drei Gleichungen p∧N, q∧N, (p+q)∧N die vorgeschriebenen Keile sind. Daraus kommt die maximale zulässige Δ_f in §1 (alle keys, nicht nur eine ausgewählte Teilmenge). `prepare.py` bildet alle L_C≤A*⊗ann α und verlangt DK-Abschluss, berechnet lineare Gleichungen der Hebungsspalten und eine Basis des Quotienten G/I. Es entstehen 72 Fälle. `lift.cpp` erzeugt zu jedem alle Unterräume der Dimension q≤3 von G/I in Zeilenstufenform. Die äußeren q Koordinaten werden als Basis der Hebungen genommen; die anderen 3−q sind frei abspaltbar. Das ist vollständig modulo den beschriebenen Basiswechseln, nicht modulo einer unbekannten Faktorfamilie.

Im Kern mit d=2+q rechne U_core=Ann(L). Teste reine Erzeugung und vollen Koeffizientenspann. Für einen aktiven Ω muss es ν∈F₂^d geben mit

    x=p⊗ν+N⊗1 ∈ U_core,
    y=q⊗ν+N⊗2 ∈ U_core.

Für die Y-Referenzen an P_i gilt in jeder sichtbaren Farbe die entsprechende affine Form P_i⊗ν+Q_i⊗ε_c, Q_i ein beliebiger Punkt mit P_i∧Q_i=n_i. Die dritte (unsichtbare) Rechte ist die Summe der beiden sichtbaren. Die Wahl der ersten Lösung genügt bei Ω und bei Y: die Differenz zweier Lösungen ist im Raum der inaktiven Ω mit denselben Linken bzw. im entsprechenden reinen Y-Raum enthalten. Alle inaktiven und reinen Produkte im Kern werden zugelassen. Bei jedem aktiven Produkt und jeder Referenz wird seine zweibitige Klasse als zusätzliche Koordinate angehängt. Nur Zielvektoren (τ(a⊗x),0) dürfen im gemeinsamen Spann liegen. Der Test verlangt dies für alle a und x∈U_core. Die zusätzlichen Klassen dürfen also nicht beliebig für den Zielteil benutzt werden. Jeder tatsächliche Produktlift muss diese Bedingungen nach Projektion erfüllen. Der Test ist eine Lockerung, weil weder eine vollständige Liftliste über X noch das gesamte ursprüngliche Budget verlangt wird.

### 5.2 Resultate

[N] Tafel der maximalen Kapazität unter den überlebenden Kernmarkierungen (max über α und Anker); „–“ heißt kein Kern mit Kapazität ≥5 und allen bisherigen Tests. Ausführliche Zählstufen, Anker und Masken in `ref/lift.txt`.

| t_U | Nullfarben | q=0 | q=1 | q=2 | q=3 |
|---:|---|---:|---:|---:|---:|
| 1 | gleich | 12 | 18 | 18 | – |
| 1 | verschieden | 9 | 16 | 16 | – |
| 2 | gleich | 12 | 8 | 12 | 12 |
| 2 | verschieden | 12 | – | – | – |
| 3 | gleich | – | 6 | – | – |
| 3 | verschieden | – | 5 | – | – |

Für t_U=3 im gleichen-Nullfarben-Fall: 3+765+32385+291465 Kern-Unterraumwahlen (q=0,1,2,3), reine Erzeugung reduziert sie auf 3+84+2814+77574, nach Kapazität und Zielspan bleiben genau zwei Markierungen. Bei verschiedenen Nullfarben: 3+21+21+3, nach allen Tests eine Markierung. Alle drei haben Anker (2,1), P*=4; Annulator-Zeilen (mit d=3, je drei Koeffizientenbits pro linker Koordinate):

| Nullfarben | α | L | Kapazität | Rang des gelockerten Produkt- und Labelspanns |
|---|---:|---|---:|---:|
| gleich | 2 | 100,40,5 | 6 | 50 |
| gleich | 3 | 228,56,7 | 6 | 50 |
| verschieden | 3 | 228,56,7 | 5 | 50 |

`verify.py` rekonstruiert unabhängig in Python die **sämtlichen** lokalen Produkte und deren Labelspannen für diese drei sowie die drei t_U=2,q=0-Modelle, nicht nur die vom C++ gewählten ersten Lösungen. Die Ränge und Kapazitäten stimmen. Das sind konkrete Kernmodelle, kein vollständiger 69er. Es wäre falsch, sie bereits als Faktorlisten des ursprünglichen Tensors zu bezeichnen.

[H/N] **Anwendung auf H6 bei k₂=2:** t_U=3. Der alte ORR-Relationsrang r erfüllt r≤12−κ+k, 0≤k≤1, #Ω=17, aktive Zahl 17−κ. Aus dem vorangehenden Bericht fallen r=0,1 relativ zu den dort genannten Eingängen (r=1 in Fall II); für r≥2 gilt: verschiedene Nullfarben erfordern κ≥12, damit r≤1, Widerspruch. Gleiche Nullfarben erfordern κ≥11, damit r≤2. Folglich fallen **alle r=3** in dieser Unterklasse, und für r=2 bleibt ausschließlich (κ,k)=(11,1), sechs tatsächlich benötigte aktive Schlüssel. Dies ist ein einheitlicher Kernfilter, keine Wiederholung der 78 Fall-II-Zeilen. Die Behauptung für r≥2 braucht die r≤12−κ+k-Bilanz; keine Behauptung für andere Inputprofile.

[H/N] **Punktträger-Kopplung.** Alle sechs mit `POINTMODEL` markierten Kerne haben genau einen Punktfunktional J_P, P=4. In den t_U=3-Modellen tötet er alle inaktiven Ω, also j≤m−1; freie vollständig ausgerichtete Summanden ändern dies nicht (ζ dort auf null erweitern). Für jeden aktiven Schlüssel sind die beiden skalaren Werte dieses Funktionals eindeutig, unabhängig von ν; zwei Lösungen unterscheiden sich im inaktiven Bild. Dasselbe gilt für die beiden Y-Referenzen, da P_i≠P*. `pointjoin.py` bestimmt diese Werte aus allen lokalen Lösungen, prüft die Eindeutigkeit, legt in den drei Normalen durch P* die erste duale Koordinate auf dieses Funktional und fügt zwei Gleichheitsvektoren als Start von C hinzu. Unsichtbare Referenzen bekommen nur dieses eine Bit, ihre sonstigen Koordinaten bleiben offen. Alle möglichen d_n≤n(P₁)+n(P₂) und alle lokalen Rechtswerte bis GL(d_n) werden wie in NR durchlaufen. C bildet den kleinsten notwendigen Abschluss; Schlüssel können nur wegfallen. Daher gibt ein negativer Test einen Ausschluss, ein positiver Test nur einen notwendigen Träger.

[N] Bei benötigter Kapazität 6 und t_U=3 bleibt in beiden gleichen-Nullfarben-Modellen maximal D_N=5, jeweils nur der d-Vektor (1,1,1,0,0,0,2) bei maximalem D_N (Normalen in Bitreihenfolge 1…7). Ohne gemeinsame Punktfunktionalrelationen erzielt derselbe Maskentest bei Ziel 5 noch D_N=6; die stärkere Tafel bei Ziel 6 steht in `pointjoin.txt`. Bei t_U=2,q=0 ist D_N≤6, bei t_U=2,q≥1 und gleichen Nullfarben ergibt der gemeinsame Maskentest D_N≤5. Die beiden Gleichheitsrelationen müssen beim nächsten Lift mit der wirklichen Inaktivcodebilanz und dem fehlenden Zielquotienten (VR) auf derselben Schlüsselmenge verbunden werden. Es ist nicht gezeigt, dass D_N≤5 allein den verbleibenden r=2-Fall streicht.

## 6. Was an der Architektur allgemeiner geworden ist – und nächste Hängestelle

[H] Die bisherige Rechnung mit mehreren kleinen H-Räumen, getrennten Auswertungszeilen und Farbquotienten lässt sich jetzt durch **einen** Annulator auf C, einen linearen Hebungsraum und reine Faserquotienten ersetzen. Die schwierige Wahl ist nicht mehr prinzipiell die rechte Breite m. Der nicht abspaltbare Teil ist durch den Defekt beschränkt; der frei abspaltbare Teil ist exakt bekannt. Was noch fehlt, ist die Bilanz für Zielrichtungen im ursprünglichen Produktraum, nicht für das Bild allein. Die korrekte Zielaussage ist eine Obergrenze für b−p aus (VR), relativ zum Defektkern und zur Projektion; für eine Ersparnis-eins-Hülle muss sie der Untergrenze (3) widersprechen. Eine allgemeine Obergrenze, die auch die vollständig ausgerichteten legalen 79er trifft, wäre falsch.

[V] Priorität 1: Für die kleinen Kerne in §5 nicht mehr Faktorlifte in der Originalbreite enumerieren, sondern die **schon gehobenen Labelrelationen χ** aus den gemeinsamen Inaktiv-, Punkt- und Normalenrelationen bestimmen. (2) liefert dann eine obere Schranke für η und damit b−p≤η. Bei voller Punktrelation außerhalb C ist der notwendige Preis bereits 5 bzw. 6 oder 7. Ob die bekannten Rohrelationscodes eine genügend große χ erzwingen, ist offen. Der 79er liefert einen unerlässlichen Positivtest der Buchführung.

[V] Priorität 2: Bei α∈C und mehreren beweglichen Kanälen dieselbe G/I-Parametrisierung statt neuer θ-Register einsetzen. Für zwei F-abhängige, aber nicht gleiche γ_i muss zunächst der tatsächliche binäre Raum der ε_cγ_i bestimmt werden; nicht immer Dimension zwei. DK gilt unverändert. Die numerische Tafel aus §5 dagegen nicht. Ebenfalls nicht geprüft: mehr als zwei Referenzen, α=0 bei größerem k₂ und α∉C mit größeren skalaren Quotientenrängen.

[H/V] Lean-Reihenfolge: (i) (VR), (2), (VP) als kurzer allgemeiner Satz über Fasersummen/Quotienten; (ii) DK durch duale Restriktion und Wahl eines Komplements; (iii) Punktträger und SP19 (kleiner Graph-/Wedgepreis, d≤5); (iv) erst danach Kerntypen als endliche Unterraumzertifikate. Das sind mehrere Bausteine für alle m. Es gibt noch keinen Anlass, sämtliche alten geprüften Profile durch eine stärkere, aber falsche Abspaltungsaussage zu ersetzen. Der 79er weist exakt auf die mathematische Grenze des neuen Angriffs hin.

## 7. Reproduktion und Eingänge

[N] ZIP mit acht Referenzausgaben, POSIX `sh run.sh`, eigenem Brent-Test, unabhängiger Python-Prüfung der sechs Punktmodelle, 19er-Schärfezeuge und zwei ausdrücklichen Gegenproben (79er gegen Rangadditivität; d5 ohne χ). Keine Downloads, keine Lean-Installation. Voller Referenzlauf mit `PYTHONSAFEPATH=1 taskset -c 0,1 sh run.sh`: 16,636 s Wandzeit, Rückgabecode 0, sämtliche acht Dateien identisch. G++17 und Python 3 Standardbibliothek. Die Normalenabschlussroutine C ist aus meinem unmittelbar vorherigen x.3-V-ZIP übernommen (zusätzlich Startrelationen), nicht fremd nachimplementiert; die neue Punktdatenermittlung und die Kopplung sind hiesige Programme.

[Ü] Quellen im angegebenen Lesestand:
- `erkundung/moonshots/claude/opus-theta-zwei-allgemein.md` §§2–3 (KM/KV, Q), `erkundung/moonshots/claude/fable-sechzehner-eins.md` §§2,6 (frühere Schnittrechnung), `erkundung/moonshots/claude/fable-ersparnis-und-steigung.md` (Ersparnisrahmen).
- `erkundung/char2-allgemein/opus-14-3-h6-r-alpha.md`, `opus-14-3-h6-budget.md`, frühere H6-Punktrelation und Normalenrechnung. Mein zuletzt gelieferter Bericht `chatgpt-f2-x-drei-fuenf.md`, §§1–2, 5–8, hier als bereits gelieferter, noch nicht fremd gegengelesener Eingang.
- Faktordaten: `erkundung/char2-allgemein/chatgpt-guan-transfer/pappus79.json`, `erkundung/katalog-export/bausteine/3x2x17-r84-gf2-terms17.json`, `erkundung/katalog-export/bausteine/3x2x18-r89-gf2-binaryTerms18.json`, `verfahren/3x2x7-r35-hk71.json`, `verfahren/3x2x8-r40-hk71.json` (auch an anderen Fundstellen vorhanden).

Die historischen Ränge bzw. IH werden hier nur dort gebraucht, wo aus (VP) ein zusätzlicher Preis in einer hypothetischen Ersparnis-Hülle abgeleitet wird. Die algebraischen Aussagen DK, VR, VP, Punktträger und der skalare 19er-Preis selbst brauchen keine ungesicherten kleineren exakten Rangwerte. Keine Aussage über die vollständige Nichtexistenz binärer 69er/74er aus diesem Bericht allein.
