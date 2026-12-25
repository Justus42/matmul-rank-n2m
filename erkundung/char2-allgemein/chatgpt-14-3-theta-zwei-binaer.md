Außerhalb der Stufen, ungeprüft, kein Status.

# Profil 14.3: gemeinsame Labelrelationen im binären θ≥2-Zweig

Dot (OpenAI ChatGPT; genaue Modellversion nicht verifiziert), 25.12.2026.

**Lesestand:** [7b3f1fbd4155b21fd5a2b7051f1941373e18584e](https://github.com/Justus42/matmul-rank-n2m/commit/7b3f1fbd4155b21fd5a2b7051f1941373e18584e), „Ablage: Fable-Bericht und weitere Aufträge“. Die Dateihistorie auf main liefert diesen einzigen Commit zur Auftragsdatei; der Abruf dort liefert HTTP 200, am ersten Elterncommit 1f671c2df94bc5b3ae62fbe7f0152aa67223fd14 HTTP 404. Nur lesend, keine Repo-Änderung.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **H4 außen (r_σ=0): alle 2.108 Maskenzeilen ausgeschlossen.** | hergeleitet, nachgerechnet | θ=2, 900 gleiche und 1.208 verschiedene Paketpunkte |
| **H5 u=0 (r_σ=0): alle 54.180 Maskenzeilen ausgeschlossen.** | hergeleitet, nachgerechnet | θ=2, 39.840 gleiche und 14.340 verschiedene Punkte |
| **H5 u=1 (r_σ=0): alle 55.965 Maskenzeilen ausgeschlossen.** | hergeleitet, nachgerechnet | θ=2: 41.635; θ=3: 14.330; wirkliche Zusatz-Ω und alle Farbreihenfolgen |
| **Neuer Labelrelationssatz L:** Alle vollen Relationen einer Farbe liefern höchstens eine gemeinsame α-Richtung; alle übrigen Relationen erzwingen gleichzeitig K-einfache Labelvertreter und deren Summen im reinen K-Spann. | hergeleitet (§2) | binäre Auswertung mit dim K=2, dim M=4, dim D_c<15; gemeinsame Normalen voll |
| **Affiner Preis:** Für jede volle Labelrelation r ist β_c−w_c ≥ Zahl ihrer labelnulligen Punktstellen minus Rang der zugehörigen affinen Punktzeilen. | hergeleitet (§2.3), unabhängige Kontrollrechnung | insbesondere voller Vergleich zweier einzelner Label-Orte kostet mindestens eins; reine volle Punktrelation mindestens zwei |
| **Alle noch gekoppelten K-Modelle sind saturiert:** θ=2, Σκ_c=5, keine verträgliche Ω über K²; θ=3 kommt schon nicht bis hier. | nachgerechnet (§4) | H4: 1.104; H5 u=0: 17.232; H5 u=1: 21.384 terminale Graphtripel (mit Wiederholungen) |
| **Keines der Register bleibt übrig.** | hergeleitet aus A, B′, D, K und Lemma S sowie den endlichen Tests | relativ zu (IH₁₄) und den angegebenen Rahmen-Eingängen; H6 und nichtbinäre Masken nicht bearbeitet |

**Kernaussage – hergeleitet/nachgerechnet.** Der neue Test hält die tatsächlichen aktiven Schlüssel als Teilmengen der Masken fest und berechnet alle ihre Labelrelationen **gemeinsam**. Es ist nicht erforderlich, Satz E einzeln für jedes θ=2-Label zu erweitern. Der Raum der vollen Relationen ist höchstens eindimensional; für seinen ganzen Kern werden die K-einfachen Labelrepräsentanten zugleich verlangt. In jedem noch kompatiblen Modell ist das K-Budget ausgeschöpft. Das erzwingt Farbdirektheit; der Punktpreis liefert dann höchstens 16 Ω, obwohl 17 bzw. 18 nötig sind. Die binären drei Auftragsregister fallen vollständig; die nichtbinären Analysen von Fable, insbesondere Satz M, bleiben unberührt.

## 1. Eingänge, Klassen und Schlüssel

**Übernommen.** Pfade ohne weiteres Präfix unter `erkundung/char2-allgemein/`.

- `chatgpt-14-3-h4.md` (H4) §§1, 2, 5–8, insbesondere (IH₁₄), Lemma S (f₁≤1, f₂≤3), g=0, Paketformen, K-Klassen und das Eingangsregister. Präzisierungen Q1–Q3 aus `opus-gegenlesung-dot-h4.md`. Benötigt wird nur der binäre Zweig, also kein nichtbinärer Kontraktionsschluss. Ein tatsächliches Außenmodell hat in jeder Ebene durch die Paketpunkte mindestens eine aktive Ω außerhalb.
- `chatgpt-14-3-h5.md` (H5) §§1–3,5–6, Klassenbudgets und die binären Register. `chatgpt-14-3-h5-theta-eins.md` §2 (affiner Viererträger) und `chatgpt-14-3-h5-gleichpunktig.md` (Satz E, nur Kontext). Gegenlesung `opus-gegenlesung-dot-h5-theta-eins.md`: Teil 2 Punkte 2–3 sind Anregungen; der dortige vermutete Übertrag von E wird **nicht** als Eingang benutzt.
- `chatgpt-14-3-acht.md` §§2–3 (A, B), `opus-14-3-normalen.md` §§1–2 (Normalenrang 12, (N), A*, B′ einschließlich nichttrivialer Ganzpunkt-Überschneidungen).
- `erkundung/moonshots/claude/opus-satz-k-d-allgemein.md` §§1–3: Satz K (B,C), Satz D und Relationscode samt reiner Relationspreis §3.5. Aus `erkundung/moonshots/3213-fanokern/chatgpt-13-3-pi-drei.md` §§1–2: reine Paarglieder, Defekt und Basiswechsel. Reine Paare und K4 gelten in der hier benutzten maximal inaktiven Paarbasis wie in H4/H5.
- `erkundung/moonshots/claude/fable-theta-zwei.md` §8: Abgrenzung des nichtbinären Teils. Der dortige Satz M ist kein Eingang für einen Ausschluss.
- (IH₁₄): R₂(j)≥5j für 3≤j≤13, R₂(1)=6 und R₂(2)=11. R₂(14) ist **kein** Eingang.

**Nachgerechnet.** Die binären Teile der drei Eingaberegister wurden nicht neu geraten, sondern byteweise gegen ihren Inhalt am festgelegten Commit verglichen. SHA-256 der drei Datenregister und Blob-SHA der Lesedateien liegen im ZIP. Die Programme behandeln ausschließlich die im Auftrag genannten binären Zeilen (H4: Feld „bin“; H5 u=0 und u=1: θ≥2). Der Ausgangsregisterstand wird als notwendige Obermenge übernommen. Es wird nicht behauptet, die frühere Reduktion der ganzen 14.3-Kette neu gegengelesen zu haben.

**Übernommen / hergeleitet.** A=F₂³, X=F₂¹⁴, E=A⊗X und Π((p,q)⊗(x,y))=(p⊗x,q⊗y,(p+q)⊗(x+y)). V=Π(R), dim V=27, R enthält τ(E) (Brent), B=⊕_c B_c der reine Anteil, B^E=Σ_c B_c direkt in E. D=V/B. D_c ist die ganze Farbprojektion von V und nicht der Defektraum D; T_c=D_c/B_c, δ_c=dim T_c. β_c=dim B_c, W_c der reine Rechtsspann, w_c=dim W_c.

Wegen r_σ=0, Satz K(C) und k_H≥12−u folgt stets eine binäre surjektive ℰ:X→A⊗M, M=F₂⁴, K=ker ℰ zweidimensional. Auch jede nichtreine einfache Farbkomponente ist ausgerichtet. H5 u=1 darf daher nicht mit einem zusätzlichen Rang-11-Bild fortgesetzt werden. Für jede Ω an (p,q,p+q) haben alle drei Rechte dasselbe α∈M in ihren Auswertungen. Die Normalen n(p,q)⊗α erzeugen den gesamten 12-dimensionalen Raum A*⊗M (E2).

**Übernommen.** Die Klassenformen und Zahlen:

| Register | β | Anzahl Ω | Labeldimensionen δ_c | kompatible Klassentupel |
|---|---:|---:|---|---|
| H4 | 23 | 17 | (2,2,2) | (a,b,a+b), a,b∈F₂² |
| H5 u=0 | 24 | 17 | (2,2,1) | H5-Klasse (a₀,a₁,b), a₂=a₀+a₁, e=(2,2,0) |
| H5 u=1 | 24 | 18 | δ_c=1+[e_c=2] | H5-Klasse (a₀,a₁,b) mit e_c∈{0,1,2}, Referenzschlüssel b=1,a₀=a₁=0 an Q |

Hier und im Programm steht e für lokale Labeltypen, nicht den ursprünglichen Profilparameter. Bei H4 sind e₁,e₂ die nativen Paketlabels an P,Q. Bei H5 ist Label 1 nativ an P; die echte Zusatzkomponente an Q_c hat Label 0,1 oder 2 nach e_c. Bei gleichem Label an zwei Punkten sind **beide** Orte verpflichtend. θ=Σδ_c−dim D, also θ=2 bzw. θ=3 im letzten Register.

**Hergeleitet.** Alle 112.253 Eingangszeilen haben 0≤β_c−w_c≤1; unten nachgerechnet. Reine Relationsfreiheit folgt bereits aus dem reinen Preis H5θ §2 und KD §3.5: Eine Kernrelation über K hätte höchstens drei verschiedene Nichtnull-k (f₁); eine Relation dieser drei Tensoren erzwingt gleiche Punkte, nicht eine Relation zwischen verschiedenen Punktgruppen. Bei einer vollen reinen Relation liegen sechs unabhängige Tensoren über höchstens vier Rechten, was β_c−w_c≥2 ergibt. Somit ρ=Σρ_c=0. Der reine Rechtsspann ΣW_c ist X: H4 §2 über die äußere Kontraktion, H5 §1 über den optimalen Einerquotienten. Satz D liefert einen binären Relationscode der κ₀ inaktiven Ω mit Mindestgewicht ≥9 und Dimension ≥κ₀−(β−14). Der Griesmer-Wert für Dimension b≥2 ist mindestens b+12. Daher gilt:
 
- H4: κ₀≤10 (β−14=9), mindestens 7 aktive Ω.
- H5: κ₀≤11 (β−14=10), mindestens 6 bzw. 7 aktive Ω.

Der Schluss benutzt keine Vollrelation in einer nichtreinen Farbklasse und braucht K5 nicht. Insbesondere wäre es zu schwach, weiter bloß κ₀≤14 zu verwenden.

**Übernommen / hergeleitet.** Jeder wirkliche aktive Schlüssel besteht aus linker Matrix (p,q) und tatsächlichem Nichtnulldefekt. An fester linker Matrix sind die Defektvektoren der aktiven Ω unabhängig: eine nichttriviale Nullkombination könnte als Rang-eins-Produkt mit derselben Linken einen inaktiven Basistausch liefern. Die Werte der alten Quotiententests sind je Schlüssel festgelegt. Daher genügt es, in jeder Eingangsmaske alle Teilmengen zu zählen, welche die genannte untere Anzahl, die lokale Unabhängigkeit, den ggf. obligatorischen Zusatzschlüssel, die H4-Außenbedingung und alle Quotientenränge erreichen. Bei H4 sind für jede Farbe c und jede andere Farbe e die Ränge von ℓ_e⊗ρ̄_c mindestens max(0,17+β_c−3w_c). Die beiden H5-Quotientenränge stammen aus den korrigierten n_c (H5 §1) mit b als eigener Koordinate im fehlenden bzw. Zusatzkanal. Es ist hier wesentlich, nicht einen beliebigen der beiden b-Korrektoren zu streichen. `prepare.py` reproduziert diese Werte aus den festen Eingabedaten; `filter.cpp` summiert nicht unabhängig die Ränge verschiedener Auswahlmengen.

## 2. Neuer gemeinsamer Labelrelationssatz L

### 2.1 Punkt-Labelrelationen

**Hergeleitet.** In einer Farbe c sei L_p≤T_c der Spann der Labelwerte aller ausgewählten aktiven einfachen Vertreter am Punkt p zusammen mit den verpflichtenden nativen Vertretern am Punkt p. Die Dimensionen sind höchstens zwei. Nicht benutzte weitere einfache Vertreter können existieren, L_p muss also nicht die ganze Labelhülle sein. Definiere

    R_L = { (t_p)∈⊕_{p≠0} L_p : Σ_p t_p=0 }.

Alle diese Tupel sind echte Relationen modulo B_c. Wähle linear je Punkt einfache Repräsentanten p⊗x_p(t_p)∈D_c. Wähle ferner einen linearen Schnitt der Summationsabbildung von der äußeren direkten Summe der reinen Punktstücke nach B_c. Für jede Relation r aus R_L ziehe den so erhaltenen reinen Anteil ihrer Summe ab und gruppiere am jeweiligen Punkt. Das ergibt linear in r sieben Tensoren

    p⊗v_p(r) ∈ D_c,  [p⊗v_p(r)]=t_p,
    Σ_p p⊗v_p(r)=0.

An Punkten mit t_p=0 sind sie rein. Wegen binärer Ausrichtung der Repräsentanten und reinen Stücke gilt ℰ(v_p(r))=p⊗α_p(r). Nach ℰ-Einsetzung folgt

    Σ_p p²⊗α_p(r)=0.

Die sieben p² besitzen genau die eine Summenrelation; folglich sind alle α_p(r) gleich einem α(r)∈M. Die gewählten Schnitte machen α:R_L→M linear. Wichtig: Das sind nicht unabhängig gewählte Vergleichsrichtungen für verschiedene Labelorte.

**Hergeleitet.** Schreibe U_c=id⊗ℰ(D_c), κ_c=dim(D_c∩(A⊗K)), u_c=dim D_c−κ_c. M_{c,p} der Punktkoeffizientenraum der einfachen Vertreter; es gilt U_c=Σ_p p²⊗M_{c,p}, und die folgende Rechnung benutzt diese Definition. Jede volle α(r)≠0 liegt in sämtlichen **wirklichen** Punktkoeffizientenräumen. Somit s_c=dim⋂_p M_{c,p}≥rank α und die Normalenungleichung

    12 ≤ 2u_c − 9s_c

aus H6 §2 / normalen E2 impliziert rank α≤1, denn dim D_c<15 in sämtlichen behandelten Registern. Ist α=0, dann genügt zur unteren Dimensionsbilanz u_c≥6. Ist α≠0, so u_c≥11. Also sind alle Möglichkeiten für den Kern der linearen α-Abbildung erfasst, wenn wir alle linearen Funktionale h:R_L→F₂ aufzählen, einschließlich h=0. Bei h≠0 wird **kein** bestimmter Wert α₀ gewählt; die Folge für κ_c ist κ_c≤dim D_c−11. Bei h=0 gilt κ_c≤dim D_c−6.

Diese Rangbeschränkung verwendet nur den vollen Normalenrang und die kleine Farbhülle, nicht θ=1. Gerade deshalb erfasst sie gleichzeitig die gemischten Labels, für die Satz E in der alten Form nicht anwendbar war.

### 2.2 Der ganze billige Relationskern erzwingt eine gemeinsame K-Graphstruktur

**Hergeleitet.** Setze C_L=ker h und J_p=pr_p(C_L). Für jedes t∈J_p existiert ein einfacher K-Vertreter p⊗k mit diesem Label: wähle r∈C_L mit r_p=t; dann ist v_p(r)∈K. Wähle linear solche K-Vertreter j_p:J_p→K. Für t≠0 kann j_p(t) nicht null sein; insbesondere ist j_p injektiv. Für jede billige Relation r∈C_L sind die Differenzen j_p(t_p)+v_p(r) reine K-Rechte am selben Punkt. Daher folgt die **gemeinsame** Bedingung

    Σ_p p⊗j_p(t_p) ∈ B_c^K,
    B_c^K=span{p⊗k : p⊗k∈B_c, k∈K}.

Es genügt, sie für eine Basis von C_L zu testen. Das ist stärker als bloße Existenz eines K-Vertreters eines einzelnen Labels. Insbesondere geht ein gemischtes Label in beiden billigen Vergleichsrichtungen mit demselben j_p ein.

Die reinen K-Pfade in einer Farbe sind vollständig beschreibbar durch eine Wahl für jedes der drei k∈K∖0: kein Punkt oder genau einer der sieben Punkte. Zwei verschiedene Punktorte desselben k wären zwei unabhängige reine Elemente von V∩(A⊗⟨k⟩)³ und widersprächen f₁≤1. Zwischen den Farben gilt derselbe Preis; die gemeinsame Prüfung erfolgt unten.

Wir erzeugen den Graphen G_c der Labelabbildung auf dem Spann dieser gewählten K-Vertreter und der nötigen reinen K-Pfade:

    G_c ⊂ (A⊗K) ⊕ T_c,
    G_c = span{ (p⊗j_p(t),t), (p⊗k,0) aus den reinen K-Pfaden }.

Notwendig ist, dass die Projektion des Graphen auf A⊗K injektiv ist (eine Tensorlage hat genau ein Label). Dieser Graph ist ein **unterer** Raum des wirklichen K-Anteils D_c∩(A⊗K), nicht automatisch der ganze Raum. Auch bei h=0 darf er leer bis auf null sein. Bei h≠0 darf es K-Vertreter in einzelnen Labelslots geben; der Test unterstellt gerade nicht, jede volle Vergleichsrelation sei isoliert.

**Vollständigkeit der unteren Modelle (hergeleitet).** Für ein tatsächliches Verfahren liefert jede gewählte Schlüsselauswahl die obigen R_L, h, J_p. Die im Beweis gewählten linearen K-Vertreter werden vollständig erfasst (bei eindimensionalem J_p drei, bei zweidimensionalem sechs zulässige Basiseinsetzungen). Wähle dann alle tatsächlichen reinen K-Pfade. Die Summenbedingung ist erfüllt. Der Test darf den reinen K-Spann durch einen minimalen darin enthaltenen, weiterhin ausreichenden zulässigen Spann ersetzen. Er unterlässt weitere K-Vektoren auf freiwilliger Basis; kleinere untere Graphen sind zulässig, weil man aus einem wirklichen Verfahren gerade einen solchen auswählen kann. Kein argumentativer Rückschluss „Maske ⇒ Verfahren“ wird benötigt.

### 2.3 Der affine Preis für volle Relationen

**Hergeleitet.** Ist h(r)=1, so α(r)=a≠0. Schreibe ℰ(v_p)=p⊗a und wähle eine lineare Sektion j für die drei Rechtseingänge A⊗⟨a⟩. Dann v_p=j(p⊗a)+k_p. Aus Σ p⊗v_p=0 folgt Σ p⊗k_p=0. Diese Abbildung aus K⁷ auf A⊗K ist surjektiv (die p spannen A) und hat Kerndimension 14−6=8. Alle affinen Folgen k_p=k_*+T(p), T:A→K linear, liegen im Kern, weil Σp=0 und Σp_i p_j=0. Ihre acht Parameter werden auf den sieben Nichtnullpunkten injektiv ausgewertet. Das sind daher genau die Lösungen.

Insbesondere ist v_p eine affine lineare Funktion von p. Setze P₀(r)={p:t_p=0}. Die reinen Tensoren p⊗v_p auf diesen Punktstellen haben unabhängige Bilder p²⊗a, solange |P₀|≤6 (r≠0 für h(r)=1). Ihr Rechtsspann ist höchstens

    rank_{F₂}{ (p,1) : p∈P₀ }.

Durch Ergänzung der unabhängigen reinen Tensoren zu einer reinen Basis von B_c erhält man somit für **jedes** r mit h(r)=1:

    β_c − w_c ≥ |P₀(r)| − rank{(p,1):p∈P₀(r)}.        (L1)

Das erfasst auch Relationen mit einem gemischten Label am dritten Punkt. Bei zwei verschiedenen Nichtnull-Labelorten sind mindestens fünf reine Punkte vorhanden, die affine Rangzahl ist höchstens vier: der von Opus vermutete allgemeine Einserpreis folgt. Bei drei kollinearen Nichtnull-Labelorten sind die vier reinen Punkte gerade eine affine Ebene; ihre affinen Zeilen summieren sich zu null, der Preis ist ebenfalls mindestens eins. Bei drei nichtkollinearen Orten muss der Preis nicht positiv sein. Es wäre daher falsch, jede volle Mischrelation in einer rechten direkten Farbe allein aus β_c=w_c zu streichen. L1 hält diese Unterscheidung exakt.

**Nachgerechnet.** Im direkten Kleinraumtest in §5 wird L1 nicht durch eine fest kodierte Zahl ersetzt, sondern die affine Zeilenhülle aus den konkreten P₀ berechnet. Die spezielle Gegenprobe L mit Label 1 an zwei verschiedenen Punkten, D_c=11, K-Budget null: bei β−w=0 kein Graph; bei β−w=1 ist der Nullgraph zulässig (voller Vergleich). Dies ist keine behauptete Faktorliste.

## 3. Gemeinsamer K-Schnitt und Endschluss mit dem Punktpreis

**Hergeleitet.** Für jeden gewählten Graphen G_c sei F_c⊂A⊗K sein Tensorraum (dim k_c), B_c^0⊂F_c der Labelnullraum, l_c:F_c→T_c die Labelabbildung. Aus der Klassendefinition und B⊂V folgt zwingend

    V_K^0 = { (v₀,v₁,v₂)∈F₀⊕F₁⊕F₂ :
              (l₀(v₀),l₁(v₁),l₂(v₂)) ∈ D } ⊂ V∩(A⊗K)³.

Es ist derselbe Klassenraum D in allen drei Farben, einschließlich der echten b-Klasse für u=1. Sei C_img die Untermenge der kompatiblen Klassentupel in den drei Labelbildern. Die Dimension links ist

    dim V_K^0 = Σ_c dim ker(l_c) + dim C_img ≤ 3.

Dieselbe Formel auf F_c∩(A⊗⟨k⟩) für jedes k≠0 liefert ≤1. Zusätzlich muss die Summe der drei B_c^0 in A⊗K direkt sein (g=0, B^E direkt). Diese Prüfungen benötigen weder eine vollständige Wahl der X-Rechten noch eine Annahme der Direktheit von D_c.

**Hergeleitet.** Aus A ohne Dimensionsobergrenze folgt ΣU_c=S⊗M, Rang 24, also Σu_c≥24. Somit

    Σ_c k_c ≤ Σκ_c ≤ Σdim D_c−24 = 3+θ.

Die Kombination testet genau diese vier Budgets (Summen-K, f₂, drei f₁ und direkte B-Kerne). Bemerkenswert ist, was die endliche Aufzählung danach erzwingt: Bei **jedem** verträglichen unteren Modell gilt θ=2, Σ k_c=5. Bei θ=3 gelangt kein Modell in diese Schlussstufe. Sättigung bedeutet, dass k_c=κ_c in jeder Farbe und daher F_c der tatsächliche ganze K-Anteil ist. Insbesondere sind U₀,U₁,U₂ **direkt** (Summe der Dimensionen genau 24). Das ist eine Folgerung des endlichen Tests und keine vorausgesetzte Direktheit.

**Hergeleitet.** Bei vollständigem F_c ist die folgende endliche Prüfung exakt: Für jede linke Matrix p,q unabhängig und jedes (x,y)∈K²∖{(0,0)} muss ein Ω-förmiges Produkt über dem Kern die drei Tensoren p⊗x, q⊗y, (p+q)⊗(x+y) in F_c haben und ihre Labeltupel müssen zu D gehören. Der Test prüft **alle 42·15=630** Möglichkeiten. Eine Variante von Opus' Injektivitätskriterium (I) darf diese zusätzliche Klassenverträglichkeit benutzen: Ist kein solcher Vektor vorhanden, so ist α an jeder festen linken Matrix auf dem Spann der wirklichen Ω-Rechten injektiv. Denn der Kern einer nichttrivialen Linearkombination an derselben Matrix hätte genau die obige Form und sein Pfad läge in V. Die ursprüngliche Produktbasis ist unabhängig. Wir brauchen nicht auszuschließen, dass an anderer Stelle desselben K-Modells irgendein Y vorhanden ist.

**Hergeleitet (Endschluss aus B′).** Sei Z_{p,q} der Spann der tatsächlichen α-Werte bei (p,q). Dann liefert die Injektivität

    |Ω| = Σ_{p,q} dim Z_{p,q}.

Bei direkter Lage der drei U_c greift Opus' B′ auch für s_c>0. Für jedes p ist die Abbildung der Summe über q nach p^⊥⊗M_{0,p} injektiv: ein Kernelement würde mit der Fano-Identität n↦p²+q²+(p+q)² eine Nullsumme in den drei direkten Farbhüllen ergeben. Der Farbblock 1 enthält nur sechs verschiedene q, also müssen seine Koeffizienten null sein (die einzige Quadratrelation braucht sieben Punkte). Daraus

    |Ω| ≤ 2 min_c Σ_p dim M_{c,p}
         = 2 min_c(u_c+s_c) ≤ 16.

Die letzte Ungleichung gilt auch bei s_c≥1: dann braucht diese Farbe u_c≥11, die beiden anderen zusammen höchstens 13, beide haben s=0 und mindestens eine u≤6. Falls alle s=0, ist min u≤8 aus Σu=24. Das ist exakt die Variante normalen §2.2. Das Programm benutzt zusätzlich den individuellen oberen Wert s_c≤floor((2u_c−12)/9), also ggf. die stärkere 14. Es prüft die Klassenverträglichkeit des Kern-Ω und die Farbdirektheit auf demselben zuvor erzeugten Graphtripel.

Alle terminal verträglichen Graphtripel in den drei Registern haben tatsächlich null Kern-Ω (nicht nur eine kleine Zahl). Damit ergibt sich |Ω|≤16 im Widerspruch zu 17 bzw. 18. Keine Annahme über einen neuen R₂-Wert, keine Suche nach 69er-Faktorlisten.

## 4. Endlicher Test und Resultate

**Hergeleitet.** Reihenfolge der Aufzählung:
1. `prepare.py` übersetzt jede notwendige Maske mit ihren wirklichen Schlüsseln, Quotientwerten und nativen Labelorten. Die Schlüsseltupel und die Klassenmaps werden direkt nachgerechnet; nichtbinäre und θ=1-Zeilen werden übergangen.
2. `filter.cpp` zählt alle Teilmengen der maskierten Schlüssel, die die notwendige Aktivzahl und die Bedingungen in §1 erreichen; gleiche Labelorte werden linear geschlossen. Für jedes Tripel L_c werden R_L und alle h gebildet. Für jede h-Wahl: L1 für sämtliche vollen Elemente, dann alle j_p zu den J_p (K-Basiseinsetzungen), gemeinsame Summen im reinen K-Spann, κ-Schranken, Graphinjektivität. Reine K-Spannen werden vollständig erzeugt (je k an keinem oder einem der sieben Punkte), bis auf enthaltene redundante Räume. Der Hauptlauf kann minimal ausreichende reine Spanne und enthaltene kleinere Graphen behalten. Der unbeschnittene Gegenlauf lässt **beide** Reduktionen weg und vergleicht sämtliche Endregister und sortierten terminalen Graphtripel. Dieses Verwerfen größerer unterer Räume ist nicht nötig für die Aussagen.
3. Das Tripel derselben drei lokalen Graphen wird nach §3 gemeinsam geprüft. Bei Sättigung wird die exakte K-Ω-Möglichkeit geprüft; fehlt sie, greift B′. Für ein Verfahren müssen genau seine aktive Schlüsselauswahl und geeignete untere Räume überlebt haben. Ein Ausschluss der kompletten notwendigen Obermenge ist deshalb ein Ausschluss des Verfahrens im betrachteten Register.

**Nachgerechnet.** Anzahl Eingangszeilen, nach den Teststufen (eine Zeile überlebt eine Stufe, wenn mindestens eine Schlüsselauswahl die Stufe erreicht). Der Lauf ohne Punktpreis benutzt tatsächlich noch sämtliche K-Kopplungen; der Lauf ohne gemeinsame K-Prüfung prüft nur die Schlüsselauswahl.

| Register | Eingang | Schlüssel-/Querfilter allein | mit L und gekoppeltem K, ohne B′ | voller Test |
|---|---:|---:|---:|---:|
| H4 | 2.108 | 1.916 | 376 | **0** |
| H5 u=0 | 54.180 | 43.200 | 4.424 | **0** |
| H5 u=1 | 55.965 | 37.957 | 3.696 | **0** |

| Register | Teilmengen im vollen Lauf (ab Mindestaktivzahl) | Teilmengen mit unabhängigen Schlüsseln etc. verworfen | danach am Querrang verworfen | verschiedene lokale Typen | verschiedene gemeinsame Typen |
|---|---:|---:|---:|---:|---:|
| H4 | 2.445.660 | 447.484 | 1.711.244 | 800 | 3.260 |
| H5 u=0 | 2.564.692 | 597.870 | 660.944 | 1.910 | 49.048 |
| H5 u=1 | 3.306.100 | 1.828.848 | 551.658 | 4.103 | 43.055 |

**Nachgerechnet.** Terminale kompatible K-Graphtripel (Zählung mit Wiederholung über verschiedene gemeinsame Typen; nicht unterschiedliche Verfahren). Sämtliche erfüllen θ=2, Σk_c=5 und null kompatible K-Ω.

| Register | Schranke | Graphtripel |
|---|---:|---:|
| H4 | 14 | 672 |
| H4 | 16 | 432 |
| H5 u=0 | 14 | 12.192 |
| H5 u=0 | 16 | 5.040 |
| H5 u=1 | 14 | 12.540 |
| H5 u=1 | 16 | 8.844 |

Die u=1-Graphtripel betreffen ausschließlich θ=2: alle 14.330 Masken mit θ=3 haben den K-Schnitt bereits nicht erreicht. Aus den sortierten Endzertifikaten ergeben sich 480 / 5.472 / 9.552 verschiedene Graphdaten (mit Farbdimensionen und kompatiblen Klassen). Die K-Dimensionen sind bis auf Reihenfolge stets (5,0,0) oder (3,2,0), nicht alle drei Farben zugleich nichtnull. Der Endtest zählt jedoch die exakte Kompatibilität, nicht nur diese Muster. Alle verbleibenden Klassen- und Punktreihenfolgen sind berücksichtigt. Kein Restregister mit Nichtnullzeilen.

## 5. Unabhängige Kontrollen, Abgrenzung und Reproduktion

**Nachgerechnet (unabhängige lokale Repräsentation).** `direct.cpp` erzeugt ohne die j_p-Aufzählung sämtliche 2.825 Teilräume von F₂⁶ und bei 32 deterministisch ausgewählten lokalen Typen sämtliche linearen Labelabbildungen auf ihnen. Er prüft für jede Wahl des Relationsfunktionals h die billige Summenbedingung direkt im ganzen Graphen: In einem fixierten Labelslot kann man den ersten K-Vertreter wählen, weil eine andere Wahl sich um einen reinen K-Pfad am selben Punkt unterscheidet. Die volle affine Bedingung wird aus der Größe der affinen Punktspanne berechnet, die lokale f₁-Bedingung direkt gezählt. Für jeden guten vollständigen Graphen verlangt der Gegenprüfer einen in ihm enthaltenen vom Hauptlauf erzeugten unteren Graphen. Umgekehrt muss jeder erzeugte untere Graph im direkten Test zulässig sein. Alle 32 Checks bestanden. Der Test läuft auf Vertretern verschiedener Dimension-, Preis-, Budget- und Ergebnisgruppen; er ersetzt nicht die Vollaufzählung des Hauptlaufs.

**Nachgerechnet (zweite Schlusskodierung).** `check_cert.py` liest jede verschiedene terminale Graphzeile. Es bildet V_K^0 durch explizites kartesisches Produkt statt per Dimensionsformel, testet alle drei Geradenschnitte, die Summen-Direktheit der reinen K-Spanne, die Sättigung und zählt unabhängig alle 630 möglichen K-Ω. Es überprüft ferner die Arithmetik von B′. Alle 480 + 5.472 + 9.552 verschiedenen terminalen Datensätze bestehen die Kontrolle und haben keinen Kern-Ω. Die direkte lokale Kontrollsuche und der explizite Graphprodukt-Check sind voneinander verschieden.

**Nachgerechnet (unbeschnittener Gegenlauf).** Weglassen der Inklusionsreduktionen bei den reinen K-Spannen und bei den unteren Graphen ergibt genau dieselben sortierten Zertifikate, dieselben Zähltafeln und dieselben leeren Restregister. Insbesondere beruht die Leere nicht auf einer heuristischen Minimalitätswahl.

**Gegenproben (nachgerechnet).** Der POSIX-Lauf verlangt, dass die absichtlich falsche Behauptung „das Register ist auch ohne B′ leer“ mit Rückgabecode 7 erkannt wird; die konkreten 376 / 4.424 / 3.696 Zeilen ohne Punktpreis sind als Referenzen enthalten. Zweite Verfälschung: Weglassen des gesamten gemeinsamen K-Tests ergibt 1.916 / 43.200 / 37.957 Zeilen; dieselbe falsche Leere wird wieder mit Code 7 erkannt. In der dritten Kontrolle des affinen Preises (zwei Labelorte bei K-Budget null) ist exakt der Fall β−w=1 zulässig, während β−w=0 leer ist (Lokaltyp 9 in `ref/direct.out`). Der Hauptlauf verlangt ausdrücklich die beabsichtigten Fehlercodes, beendet sich selbst aber mit 0.

**Reproduktion (nachgerechnet).** Im ZIP: `src/prepare.py`, `src/filter.cpp`, `src/direct.cpp`, `src/check_cert.py`, `src/check_empty.py`, originale Maschinenregister und Referenzen. `run.sh` (POSIX, Python3-Standardbibliothek, C++17-Compiler und sha256sum), Vergleich der Ausgaben, sortierten Zertifikate und Restregister, kein Zufall, keine Netzwerkverbindung erforderlich. Die Datenregister enthalten technisch auch nichtbeauftragte Zeilen; `prepare.py` filtert diese aus, sie gehen nicht in die Resultate ein. Keine Kopie von CLAUDE.md oder fremden Berichten. Die Eingangs- und Lesedateien sind durch SHA-256 bzw. Git-Blob-SHA festgehalten. Kein Lean-Lauf, keine fremden Modellabfragen. Ausschlüsse sind neu und nicht gegengelesen.

**Hergeleitet (Grenze).** Damit sind die drei aufgeführten binären Register von H4/H5 leer. Es folgt kein Ausschluss des nichtbinären θ≥2-Teils, bei dem der gemeinsame binäre α-Wert und die zweidimensionale K-Ebene fehlen können. H6 bei θ≥2 ist nicht in den drei Registern des Auftrags enthalten und wurde nicht bearbeitet. Die Kette bleibt relativ zu (IH₁₄) und den bisherigen Eingängen. Vor einer Übertragung in Lean sollten insbesondere die vollständige Linearisierung des Labelrelationsraums in §2 und der gemeinsame K-Schnitt in §3 gegengelesen werden.

**Vermutet (Übertrag, nicht benutzt).** Das Verfahren der gemeinsamen Relation h ersetzt die vielen Einzellabel-Kollisionen auch in anderen binären θ≥2-Zweigen, sofern der Normalenpreis die volle Relationsrichtung auf höchstens eine Dimension begrenzt. Für breitere Kerne müssen die K-Repräsentanten und f_j-Schnitte neu modelliert werden; eine blinde Übertragung der hier einzeln kontrollierten 32 lokalen Typen wäre nicht zulässig.

**Nachgerechnet (voller Lauf).** Aus /tmp mit `taskset -c 0,1 env PYTHONSAFEPATH=1 sh .../run.sh`, 73 Sekunden, Rückgabecode 0. Sämtliche Referenzvergleiche und alle sechs absichtlich verfälschten Leerebehauptungen (jeweils Code 7) wie erwartet. Der komplette Lauf steht in `ref/full-run.txt`.
