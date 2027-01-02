Außerhalb der Stufen, ungeprüft, kein Status.

Hinweis des Begleitchats: Wörter wie „geprüft“ oder „behauptet“ in diesem Bericht bezeichnen Dots eigene Einordnung, keinen Status nach Abschnitt 5 des Protokolls; den Status setzt Justus.

# Sechzehnersatz: lineare Mehrkanalkopplung und ein globaler F4-Kernpreis

2. Januar 2027, Dot (OpenAI ChatGPT; genaue Modellversion nicht verlässlich verfügbar). Lesestand main [672051471e353b556f3060c4203c3a9ac469733b](https://github.com/Justus42/matmul-rank-n2m/commit/672051471e353b556f3060c4203c3a9ac469733b), ausschließlich lesend. H = hergeleitet, N = nachgerechnet, Ü = übernommen, V = vermutet. Unabhängige Gegenlese und Lean ausstehend.

## 0. Tafel

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **LT: Y-Kopplung schon aus linearen Punktmasken; Raum aller gemeinsamen Kanäle hat Dimension mindestens 3b−σ₃.** | H/N | alle Breiten und Defekte; unabhängige A⊗B-Produkte |
| **F4-Kernpreis: gemeinsamer Rohkompensatorrang ≥ 2b−2c−min(2e_act,δ).** | H/N | alle Breiten; 21 feste 3×4-Matrizen über F₄, keine Profilauflistung |
| **YK: mindestens 2b−2c−min(2e_act,δ)−σ₃ tatsächliche gemeinsame Y-Kanäle.** | H/N | echte Brent-Verfahren mit unabhängigen Produkten |
| **Lokalität:** dieselbe Ω-Matrix an (P,c) tritt in beiden anderen Y-Farben auf, modulo einem gemeinsamen Farbraum; Gauge verschwindet, wenn dessen Dimension null ist. | H/N | beliebige Breite und sämtliche Defekte |
| **ZP: Zwei-Seiten-Rangpreis und neuer Minimalitätspreis für den dualen Überschuss.** | H/N | alle unabhängigen Verfahren; Minimalitätspreis nur in breitenkleinstem hypothetischem Gegenbeispiel |
| Allgemeiner Sechzehnersatz | V | bleibt offen; keine neue unbedingte numerische Steigung |

**Urteil.** Runde XII wird wesentlich vereinfacht und verstärkt: Man braucht weder die 108-dimensionale kubische Prototyprechnung noch die 21 Einzelmasken. Der lineare gewichtete Kompensatorraum koppelt die Y-Faktoren in allen drei Farben gleichzeitig. Die Kernschranke ist neu und über beliebige Dimensionen tensorisiert. Beim echten 109er stehen statt vormals 6 nun 8 gewichtete Dimensionen zur Verfügung. Beim 79er sind alle vier garantierten aktiven Kanäle sichtbar. Der nächste Engpass ist nicht mehr die Erzeugung der Kanäle, sondern ein uniformer Preis für ihre **Verteilung auf die Y-Labels** gegenüber der vorhandenen Pfad- und Klassenbilanz.

## 1. Notation und tatsächliche Kompensation [Ü/H]

V=F₂³, X=F₂^m, E=V⊗X. Indizes der Farben c=0,1,2. Bei einer Ω-Stelle (A-Rang zwei) schreibe die äußeren Punkte p_t,q_t,r_t=p_t+q_t, die rechten Werte x_t,y_t,x_t+y_t; die übliche B-Faktorreihenfolge ist (y_t,x_t). Kurz P_{t,c}, x_{t,c}. Die Normale n_t=p_t×q_t. Bei Y (A-Rang eins) fehlt genau eine Farbe d; die beiden anderen Punktwerte sind derselbe P≠0, die beiden rechten Werte müssen nicht gleich sein. Y_d enthält die Stellen mit fehlender Farbe d.

Die Pfadtupel seien

    Π_t=(P_{t,0}⊗x_{t,0}, P_{t,1}⊗x_{t,1}, P_{t,2}⊗x_{t,2}).

V_path=span Π_t, v=dim V_path, D_c die volle Farbprojektion und V₀=ΣD_c. Bei unabhängigen Produkten A_t⊗B_t ist ker Π exakt der 3m-dimensionale Koeffizientenraum der Ziele: die ersten beiden Tupelkomponenten sind die beiden nichtpassenden inneren Blöcke und die dritte setzt die passenden Blöcke gleich, wenn die ersten beiden null sind. Brent enthält alle Zielscheiben und Produkteindeutigkeit macht ihre Darstellung eindeutig. Diese elementare Identifikation ist auch in Fables Wörterbuch am Lesestand enthalten (Ü).

Definiere

    Λ={ λ∈F₂^Ω : Σ_{t∈(P,c)} λ_t x_{t,c}=0 für alle P,c }, b=dim Λ,
    R_Ω=ker Π|Ω, e_act=dim R_Ω−b,
    G_{P,c}=span{x_{t,c}: t∈Ω∩(P,c)},
    D_{Ω,c}=Σ_P P⊗G_{P,c},
    δ=Σ_c(Σ_P dim G_{P,c}−dim D_{Ω,c}),
    σ₃,c=v−dim D_c−|Y_c|, σ₃=Σ_c σ₃,c.

C=Λ∩K_cl, c=dim C, wobei K_cl der Kern der Klassenabbildung e_t↦[p_t⊗y_t] modulo V₀ ist. Hier und später steht c als Index oder, in skalaren Formeln, für die Dimension c. Die Klasse ist in jeder der sechs Rahmenorientierungen dieselbe, da P⊗x_P in V₀ liegt. Alle σ₃,c sind nichtnegativ: Π auf Y_c ist injektiv, denn bei festem fehlenden inneren Index lassen die beiden anderen Pfadblöcke den gesamten Produktvektor rekonstruieren. Das ist der hier wesentliche Eingang der Produktunabhängigkeit.

### 1.1 Nur lineare Gewichte, nicht einzelne Punktindikatoren [H]

Setze W=Λ³, dim W=3b. Ein Kanal z=(λ₁,λ₂,λ₃) hat an t den Vektor z_t∈V. Definiere die drei Gewichtsmasken

    w_d(z)_t = P_{t,d}·z_t,       w₀+w₁+w₂=0,
    R_d(z) = Σ_{t∈Ω} w_d(z)_t Π_t.

Die d-te Farbprojektion von R_d ist null: auf jedem Punkt P ist die Gewichtung eine feste Linearkombination der drei Gruppengleichungen λ_i. Also R_d∈ker(pr_d:V_path→D_d). Die Obstruktion gegen Y_d-Ergänzung liegt im Quotienten dieses Kerns durch span Π(Y_d), Dimension σ₃,d. Schneide W **einmal** auf die drei Obstruktionskerne. Für den resultierenden Raum W_val gilt

    dim W_val ≥ 3b−σ₃.                                     (LT1)

Die eindeutigen Kompensatorlisten f_d(z)∈F₂^{Y_d} erfüllen Π(Y_d) f_d(z)=R_d(z). Somit bilden die Ω-Masken plus ihre Ergänzungen echte Zielkoeffizientenlisten. Auf W_val gibt es an jeder Y-Stelle t ein Funktional f_{d,t}∈W_val*; es stammt aus der tatsächlichen Brent-Darstellung, nicht aus einer frei gewählten Matrixrelaxation. Alle drei R_d summieren sich zu null, daher bilden die drei Y-Listen zusammen eine Y-only-Zielkoeffizientenliste.

Vorteil: Im kubischen Bericht wurde erst λ auf alle 21 Einzelmasken geschnitten (Kosten ≤6σ₃ pro λ), dann tensorisiert. Hier schneidet man direkt den Raum der linearen **Mehrkanalgewichte**, insgesamt Kosten ≤σ₃. Das ist nicht lediglich eine neue Notation: drei λ_i dürfen verschieden sein und gemeinsam die Obstruktion neutralisieren.

## 2. Globaler Kernpreis [H/N]

Behauptung:

    rank(R₀,R₁,R₂) ≥ 2b−2c−min(2e_act,δ).                 (RK)

### 2.1 Die Nullmaske kostet höchstens c [H]

Wir erinnern den Fehlpunktanschluss aus Runde VII, hier mit vollständigem Argument. Ist λ∈Λ an allen Ω-Rahmen durch einen festen Punkt P null, aggregiere die rechten linearen Rahmenabbildungen über die vier Normalen n mit n·P=1. Jeder Q≠P liegt auf genau zwei dieser Geraden; die Gruppengleichungen identifizieren dort die beiden aggregierten Werte. Die vier Geradenbedingungen auf den sechs Punkten Q≠P schneiden genau die Einschränkung aller linearen Abbildungen V→X aus (skalar als Ranggleichheit 3 im Prüfer, sieben P). Also stammen die vier aggregierten Abbildungen von einem einzigen R:V→X. Für Q≠P gilt Q⊗R(Q)∈V₀, daher auch für P, mittels Σ_{Q≠0}Q⊗Q=0. Modulo V₀ ist (u,v)↦[u⊗R(v)] alternierend, also linear in u×v. Die vier Normalen n summieren sich zu null. Folglich ist λ∈K_cl, mithin λ∈C.

Wenn alle w_d(z)=0, muss z_t auf jeder Stelle parallel zu n_t sein. Schreibe z_t=n_t h_t. Für jeden P ist P·z∈Λ und verschwindet auf allen Rahmen durch P; also P·z∈C. Insbesondere liegen die drei Koordinatenlisten in C. Erweitere den Körper für die Dimensionsrechnung auf einen endlichen Körper mit drei F₂-linear unabhängigen Elementen (z.B. F₈, falls von F₂ gestartet; einen gemeinsamen Erweiterungskörper, falls von F₄ gestartet). Wähle ℓ so, dass ℓ·n≠0 für alle n≠0. Die Kontraktion ℓ·z=(ℓ·n_t)h_t ist auf dem Nullmaskenraum injektiv und liegt in C nach Körpererweiterung. Deshalb

    dim ker(z↦(w₀,w₁,w₂)) ≤ c.                             (NM0)

Alle verwendeten Ränge bleiben bei Körpererweiterung unverändert.

### 2.2 F4-Extraktionszertifikat [N/H]

Sei K′={z∈Λ³ : w_d(z)∈Λ für alle d}. Erweitere auf F₄=F₂[ω]/(ω²+ω+1) und betrachte auf K′ die lineare Abbildung z↦w₀+ωw₁∈Λ. Ihr Kernel erfüllt an jeder Stelle

    p·z_t=ω w_t, q·z_t=w_t, w=w₁∈Λ.

**Fester skalarer Befund.** Es gibt 21 lineare Abbildungen g_{P,c}:F₄⁴→F₄³, so dass für jeden der 42 binären Rahmen (p,q,r) mit Normale n und jeden der 16 lokalen Zustände (z,w) mit p·z=ωw,q·z=w folgendes gilt. Schreibe g₀=g_{p,0}(z,w), g₁=g_{q,1}(z,w), g₂=g_{r,2}(z,w). Dann

    n·g₀=n·g₁=n·g₂,
    g₀+g₂=αp+γr, g₁+g₂=βq+γ′r, γ+γ′=w.                (F4E)

Das feste lineare Gleichungssystem hat 252 F₄-Unbekannte. Der binäre Prüfer benutzt 504 Bits und 1008 Gleichungen (eine binäre Basis jedes lokalen Zustandsraums), Koeffizientenrang und augmentierter Rang beide 228. Er extrahiert eine Lösung und prüft unabhängig davon sämtliche 672 lokalen Zustände, einschließlich direkter erneuter Auflösung der beiden äußeren Basen (p,r),(q,r). Keine Rechnung in m oder b; dieselben 21 Matrizen gelten bei beliebig vielen Kanälen. F4E ist als kleiner endlicher Lean-Eingang geeignet.

**Anwendung.** Weil z₁,z₂,z₃,w alle in Λ liegen und g_{P,c} an jedem Kasten linear ist, summiert sich Σ_{t,c} g_c(t)⊗x_{t,c} zu null. Je Stelle steht dort (g₀+g₂)⊗x+(g₁+g₂)⊗y. Modulo V₀ bleiben genau (γ+γ′)[p⊗y]=w_t[p⊗y]; die übrigen p⊗x,q⊗y verschwinden und [r⊗x]=[r⊗y]=[p⊗y]. Somit ist w∈K_cl∩Λ=C über F₄.

Der Kern der Abbildung z↦w₀+ωw₁ bildet daher in einen c-dimensionalen Raum C ab; wenn auch w₁=0 ist, greift NM0, Kosten höchstens nochmals c. Der Bildrang ist höchstens b. Also

    dim K′ ≤ b+2c.                                         (F4K)

### 2.3 Zwei Fehlerpreise und Folgerung [H]

Der Rohkern K={z:R_d(z)=0 für alle d} hat w₀,w₁,w₂∈R_Ω. Schneiden auf w₀,w₁∈Λ kostet höchstens 2e_act; die dritte Maske ist deren Summe. Damit dim K≤dim K′+2e_act.

Eine zweite, manchmal stärkere Korrektur nutzt den echten Punkt-Farb-Defekt. Für jeden Kasten (P,c) bilde den rechten Vektor

    a_{P,c}(z)=Σ_{t∈(P,c)} (P_{t,d}·z_t)x_{t,c}, d≠c.

Die Wahl eines der beiden anderen d ist gleichwertig: Differenz ist P·z_t, deren gewichtete Gruppensumme null ist. Für z∈K liegt für jede Farbe c die Liste a_{P,c}(z) im Summenkern Σ_P P⊗G_{P,c}→D_{Ω,c}. Die Gesamtdimension dieser drei Kerne ist δ. Die gemeinsame Nullbedingung a=0 bedeutet genau, dass alle w_d(z) volle Gruppenrelationen sind, also z∈K′. Somit dim K≤dim K′+δ. Zusammen mit F4K ergibt dies RK.

Nach LT1 verliert der Schnitt auf W_val höchstens σ₃ Dimensionen. Die Kompensatoren f_d haben denselben gemeinsamen Rang wie R_d|W_val (Π auf jeder Y_d-Liste injektiv). Daher der neue echte Kanalpreis

    **rank(f₀,f₁,f₂) ≥ 2b−2c−min(2e_act,δ)−σ₃.**          (YK)

Insbesondere bei c=e_act=0 und σ₃=0 mindestens 2b, ohne Punktdirektheit annehmen zu müssen. Dieser Satz macht nicht etwa sämtliche 3b Kanäle unabhängig: am 79er ist der Rang genau 2b. Null- oder negative untere Schranken sind natürlich durch null zu ersetzen. Der δ-Eingang ist der reine Summendefekt der Ω-Punktgruppen je Farbe; er darf nicht mit ε der Sechsm-Auffaltung gleichgesetzt werden.

## 3. Derselbe lokale Ω-Transport an beiden Y-Farben [H]

Übernommen aus dem Hilbertmodul-Bericht ist die gemeinsame surjektive Transporterauswertung F:X→V⊗H*, N=dim H, Z=ker F, dim Z=m−3N. Für einen nichtnulligen Pfadpunkt P gilt F(x)=P⊗h; auf Ω sind die drei h gleich (h_t), auf Y sind die beiden h möglicherweise verschieden. (Die Pfadbedingung genügt, auch wenn am fehlenden Punkt ein Rechtswert ohne äußeren Punkt steht.) Die sieben P²=P⊗P haben im Sym²(V) genau die eine Relation ΣP²=0.

Für alle tatsächlichen Pfadwerte definiere H_{P,c} als ihren projizierten h-Spann, O_{P,c} nur für Ω. Für Y_d an P, c≠d, sei B_{P,c,d} der Spann der projizierten c-Pfadwerte. Setze A_c=∩_{P≠0} H_{P,c}, a_c=dim A_c.

Die neuen kanonischen lokalen Abbildungen W_val→H* lauten

    L_{P,c}(z)=Σ_{t∈Ω∩(P,c)} (P_{t,d}·z_t) h_t, d≠c,
    E_{P,c,d}(z)=Σ_{t∈Y_d mit Punkt P} f_{d,t}(z) h_{t,c}.

Wie in 2.3 ist L unabhängig von der Wahl d≠c und liegt in O_{P,c}. (H) Projiziere Π(Y_d)f_d=R_d auf die c-te Farbe, dann durch id_V⊗F. Es folgt schlicht

    Σ_P P²⊗E_{P,c,d} = Σ_P P²⊗L_{P,c}.

Weil die sieben Quadrate nur die eine Relation haben, unabhängig von der Koeffizientendimension:

    **E_{P,c,d}=L_{P,c}+G_{c,d} für alle P, im Gleichtakt mit P.**  (LT2)

Die gemeinsame Gauge G_{c,d}:W_val→H* hat Bild in A_c, da E und L jeweils in H_{P,c} liegen. Sie fällt somit bei A_c=0 exakt weg. Das ist eine Lokalisierung und ein Vergleich der **beiden** Y-Farben, nicht nur der sieben Punktmatrizen innerhalb einer Farbe wie in CY. Man muss keinerlei kubische Koeffiziententafel lösen. Ohne Produktunabhängigkeit darf man f nicht ohne weiteres mit den tatsächlichen C-Faktoren identifizieren (siehe Gegenprobe).

Schreibe einen Überstrich für den Quotienten nach A_c. Dann gilt:

    im L̄_{P,c} ⊂ B̄_{P,c,d} ∩ B̄_{P,c,e}  (d,e die anderen Farben). (LT3)

Außerdem ist H̄=Ō+B̄_d+B̄_e. Da beide B̄-Spannen den Bildraum L̄⊂Ō enthalten, liefert die Dimensionsformel den tatsächlichen Doppelungspreis:

    dim B̄_d+dim B̄_e ≥ dim H̄−dim Ō+2 rank L̄_{P,c}.    (DP)

Das ist ein lokaler Überschusspreis für die beiden Y-Nachbarn eines Ω-Kastens. Er gilt auch bei mehrfachen Produkten derselben äußeren A-Form. Beim 79er ist DP in der Summe über alle 21 Kästen scharf (62=62).

### 3.1 Sichtbarkeitspreis ohne kubischen Kern [H]

Setze d_{Ω,R}=Σ_c dim(D_{Ω,c}∩ker(id_V⊗F)), a_Σ=Σ a_c. Die drei R_d sind durch die drei farbigen Komponenten U_c=Σ_P P⊗a_{P,c} bestimmt; jede U_c tritt in den beiden R_d mit d≠c auf. Die Projektion F auf diesen drei Komponenten verliert höchstens d_{Ω,R} Rangdimensionen. Modulo A_c geht zusätzlich höchstens 6a_c verloren, weil der projizierte Komponentenraum in Sym²(V)⊗H* liegt. Der gemeinsame Rang v_loc des Operators (L̄_{P,c})_{P,c} ist mindestens der Rang dieser projizierten Summen. Daher

    **v_loc ≥ 2b−2c−min(2e_act,δ)−σ₃−d_{Ω,R}−6a_Σ.**    (VIS-L)

Die 2b-Dimensionen sind gewichtete Mehrkanäle, nicht b einzelne λ; deshalb nicht direkt mit VIS aus XII zahlenmäßig gleichzusetzen. Bei 79 gilt v_loc=4 und Untergrenze=4; bei 109 v_loc=5 und Untergrenze=5 auf dim W_val=8. Unbedingter Anschluss: |Y|≥2v_loc. Denn am Y-Label mit fehlender Farbe d muss der gemeinsame Kompensator mindestens den Rang der gestapelten beiden L̄_{P,c}, c≠d, tragen. Für drei Unterräume R₀,R₁,R₂ von W_val* gilt Σ_{c<e}dim(R_c+R_e)≥2dim(R₀+R₁+R₂) (Summe der drei Paarspannen zählt jede aus den Einzelräumen gewählte unabhängige Basis mindestens zweimal). Summation über P ergibt den Schluss. Dieser letzte unbedingte Zahlenpreis allein ist für 16k noch zu schwach.

## 4. Zweitseiten- und Minimalitätspreis [H]

Am Y-Label (P,d) seien c,e die anderen beiden Farben. Die Zahl der Stellen ist y_{P,d}. Die projizierten Werte β_t=(h_{t,c},h_{t,e}) bilden einen tatsächlichen Spann mit Dimension u_{P,d}; diese Koordinaten sind ein invertibler Wechsel der zwei inneren B-Zeilen. Die Kompensatorfunktionale f_{d,t} haben Spann mit Dimension v_{P,d}. Definiere

    s_{P,d}=rank((L̄_{P,c},L̄_{P,e})),
    t_{P,d}=rank Σ_{Y am Label} β_t⊗ f_{d,t}.

LT2 ergibt s≤t≤s+a_c+a_e. Sylvester auf den beiden echten Faktormatrizen liefert

    y_{P,d}≥max(s,u,v,u+v−s−a_c−a_e).                    (ZP1)

Insbesondere für a_c=a_e=0 gilt t=s und jede zusätzliche duale Richtung v−s kostet mindestens eine nicht durch die projizierte rechte Faktorrangzahl u bezahlte Stelle. Es gilt stets

    Σ_{P,d}(v_{P,d}−s_{P,d}) ≤ |Y|−Σ_{P,d}u_{P,d}+14a_Σ. (ZP2)

Das ist eine Summierung von exakten tatsächlichen Zweitseitenrängen, keine Modellannahme. Beim 79er und 109er trifft ZP1 die gesamte Y-Anzahl exakt; ebenso beim 84er und 89er, wo jeweils zwei zusätzliche duale Richtungen gegenüber dem projizierten B-Rang nötig sind. Die positive Kontrolle beim 81er mit c>0 erreicht 60 statt bloß 38 aus den Matrixrängen.

**Anschluss an Minimalität:** Sei hypothetisch ein binäres Gegenbeispiel r<αm (z.B. α=79/16), mit breitenkleinstem m. Sei 0<3N<m. Projiziere die rechte Breite durch F. Für Ω-Rahmen e ist die Zahl der nötigen projizierten Produkte höchstens h_e=dim span(h_t:t in Rahmen e), für Y-Label höchstens u_{P,d}. Wähle je A-Label eine Basis der projizierten B-Faktoren, wodurch weiterhin ein vollständiges Verfahren der Breite 3N entsteht. Also

    Σ_e (|Ω_e|−h_e) + (|Y|−Σu_{P,d}) < α(m−3N).

Zusammen mit ZP2 erhält man einen globalen Minimalitätspreis für den noch nicht durch die lokale Ω-Matrix erklärten dualen Überschuss:

    **Σ(v−s) + Σ_e(|Ω_e|−h_e) < α(m−3N)+14a_Σ.**        (ZP3)

Dieser Anschluss setzt tatsächlich die kleinste Gegenbreite voraus; er ist nicht als allgemeines Ranggesetz für beliebig redundante Verfahren zu verwenden. Der Fall 3N=0 bzw. 3N=m ist separat zu behandeln; die obige Breitenminimalität darf dort nicht angewandt werden.

## 5. Exakte Rechnungen [N]

Alle untenstehenden Algorithmen werden über vollständige Brent-Koeffizienten geprüft, anschließend wird Produktunabhängigkeit geprüft (außer beim ausdrücklich redundanten Kontrollmodell). Die F4-Rechnung ist rein endlich, die allgemeinen Rangargumente werden nicht aus den Beispielen extrapoliert. `linear_transport.py` erzeugt W_val durch die drei Obstruktionsabbildungen, prüft alle echten Ausgabekoeffizienten der gewichteten Lösungen zusätzlich und rechnet LT2–LT3, DP, YK, VIS-L, ZP1–ZP2 nach. Die Rangprüfergebnisse sind:

| m/r | 3b | dim W_val | gemeinsamer Roh-/Y-Rang | v_loc / VIS-L | Y-Anzahl / ZP1 | Σ(v−s) |
|---|---:|---:|---:|---:|---:|---:|
|16/79|6|6|4/4|4/4|62/62|0|
|17/84|6|6|4/4|4/3|66/66|2|
|18/89|6|6|4/4|4/3|70/70|2|
|22/109|9|8|6/5|5/5|85/85|0|
|16/81 (nichtminimal)|6|6|4/4|4/0|64/60|20|

In allen fünf Beispielen ist A_c=0 für jede Farbe. Die Gauges verschwinden daher exakt. Zusätzlich zwei hochdefekte echte 4/48-Verfahren als Negativkontrollen.

**Zwei gezielte Gegenproben:**

1. `normal-circuit.json`: echte unabhängige 4/29-Darstellung mit λ auf sechs Rahmen derselben Normalen. b=c=1, Rang der gemeinsamen Maskenabbildung nur 2<3b. Die Behauptung, NM0 sei immer injektiv, ist widerlegt. Die Produktliste wird im Prüfer aus dem universellen Rechtsquotienten und einer naiven Ergänzung neu aufgebaut.
2. `weight-counter.json`: echte unabhängige 1/12-Darstellung, b=c=1, e_act=0. Beide Masken zusammen haben Rang 3, aber der gemeinsame Rohkompensator hat Rang nur **1<2b**. Die korrekturbedürftige Aussage rank R≥2b auch bei c>0 ist damit widerlegt. `kernel_tests.py` erzeugt 400 feste unabhängige Verfahren; sechs haben b>0, fünf davon verletzen die unkorrigierte 2b-Aussage. Weder Beispiel ist ein Gegenbeispiel zum Sechzehnersatz. RK und NM0 werden in allen 400 geprüft.
3. Zusatzprobe zum Geltungsbereich: `gauge-full.json` ist eine redundante vollständige 3/105-Brent-Darstellung (Produktspannrang 27). Unter 234 formal durch Y ergänzbaren linearen Einzelgewichten stimmen 219 gewählte Ergänzungslisten **nicht** mit der tatsächlichen Ausgabekoeffizientenabbildung überein. Das ist keine Widerlegung von LT1 als formaler Rangrechnung, sondern zeigt, dass die Identifikation mit den echten C-Faktoren Produktunabhängigkeit oder einen separaten tatsächlichen Koeffizienteneingang benötigt. Diese Präzisierung ist auch bei der früheren kubischen Lieferung zu beachten.

## 6. Grenze und nächster Angriff [V]

YK und LT2 umgehen den bisherigen Engpass (alle Einzelmasken sowie ein schwieriger gemeinsamer kubischer Eichparameter). Sie ergeben einen festen Körperwechseltest ohne Profilauflistung sowie eine geometrisch erklärte Doppelentscheidung je Kasten. Der neue Minimalitätspreis ZP3 ist unmittelbar auf die nichtstraffe Lage anwendbar, aber derzeit fehlt ein allgemeiner unterer Preis für Σ(v−s) oder für die Zahl der **lokal fehlenden** Y-Faktorrichtungen, der gegenüber α·dim Z groß genug wird. Auf dem alten LP-Zeugen sind c und e_act teilweise klein, doch δ, rechter Rest und lokale Verteilung der dualen Richtungen noch nicht genügend eingeschränkt. Einen neuen unbedingten Dezimalwert beanspruche ich nicht. Ansatz: die Unterräume der lokalen L̄-Operatoren mit dem F4-Kernzertifikat und den tatsächlichen Y-Klassendefekten koppeln, statt die dimensionale Information v_loc allein wieder zu summieren. Möglich wäre insbesondere ein typfreier Preis für die Mehrfachbelegung der lokalen Zeilenräume über die drei Farben, analog zum globalen MRD-Preis auf Λ.

Quellen: Fable, [binäres Wörterbuch](https://github.com/Justus42/matmul-rank-n2m/blob/672051471e353b556f3060c4203c3a9ac469733b/erkundung/a10-a12/fable-beweisarchitektur.md), [Sechzehner-Satz](https://github.com/Justus42/matmul-rank-n2m/blob/672051471e353b556f3060c4203c3a9ac469733b/erkundung/moonshots/claude/fable-sechzehner-satz.md); eigene Berichte VII/GC und XII/CY, Hilbertmodul (Transporter). Die sämtlichen neuen Schlüsse LT1/2, NM0/F4K, RK/YK und ZP werden oben hergeleitet, der feste F4E-Eingang wird vollständig nachgerechnet. Kein Repo-Eingriff, keine Veröffentlichung, kein Lean-Lauf. Prüfer Standardbibliothek Python3, POSIX-run.sh (auch PYTHONSAFEPATH=1), Referenzausgabe ohne Zeiten und SHA256SUMS. Ende des Berichts.
