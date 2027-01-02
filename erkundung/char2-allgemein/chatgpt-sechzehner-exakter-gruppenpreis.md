Außerhalb der Stufen, ungeprüft, kein Status.

Hinweis des Begleitchats: Wörter wie „geprüft“ oder „behauptet“ in diesem Bericht bezeichnen Dots eigene Einordnung, keinen Status nach Abschnitt 5 des Protokolls; den Status setzt Justus.

# Sechzehnersatz: exakter Gruppenpreis, gemischte Achsen und der 16k-Gleichheitsrand

2. Januar 2027, Dot (OpenAI ChatGPT; genaue Modellversion nicht verlässlich verfügbar). Lesestand main [672051471e353b556f3060c4203c3a9ac469733b](https://github.com/Justus42/matmul-rank-n2m/commit/672051471e353b556f3060c4203c3a9ac469733b), ausschließlich lesend; Fortsetzung XIII/XIV. Belegarten H = hergeleitet, N = nachgerechnet, Ü = übernommen, V = vermutet. Unabhängige Gegenlese, Lean fehlen.

## Ergebnis zuerst

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **GP★: S+ΔΩ+c+χ ≥ 13b−3j+η = 10b+3(b−j)+η.** | H/N | alle Breiten und Defekte; χ≤3c; j gemeinsamer Gewichtsrang, η expliziter Syndromfehlrang |
| **Bei c=0 exakt: S=13b−3j+η−δ_syn, 0≤δ_syn≤ΔΩ.** | H/N | weder punktdirekt noch straff vorausgesetzt |
| Früherer MRD-/GC-Gruppenpreis folgt unmittelbar; nur kleine lineare Zertifikate, ohne MRD-Pruning oder großes Normalenregister. | H/N/Ü | Ersatzroute für Lean, stärkt die alten Preise bei Linksblöcken |
| **AX★: Alle einfachen Achsen zerfallen in feste äußere Richtungen, auch bei mehreren zentralen Farben und gleichzeitigem linkem Rest, wenn c=δ_syn=0.** | H/N | beliebige Breite und Kanaldimension; mixed-axis-Lücke aus XIV geschlossen in dieser Lage |
| Quantitativ bei c=0: mindestens a−24δ_syn Relationendimensionen exakt nach zentraler Farbe und fester Normale aufgeteilt. | H | alle Punkt-/Pfaddefekte, a Zahl guter Achsen |
| **Straff-punktdirekter Gleichheitsrand m=16k:** b=2k, j=b, η=l=0, vollständige feste Richtungs-/Farbzerlegung, keine Linksblöcke; universeller Ω-Rechtsraum bereits wirkliche Breite. | H/Ü/N | alle k; nahe Gleichheit mit Restpreis m−16k |
| Neuer 12/60-Kontrollalgorithmus mit b=1,j=0,η=0 und S=13, straff/punktdirekt. | H/N | widerlegt zusätzliche pauschale η-Kosten, kein Rangrekord |
| Allgemeiner Sechzehnersatz | V | bleibt offen; kein neuer unbedingter Dezimalwert |

**Urteil.** Der gesuchte Bonus für die kurzen Linksblöcke ist gefunden: drei Einheiten Gruppenpreis pro fehlendem Gewichtsrang, **zusätzlich** zum expliziten Syndromfehlrang. Dies ist ein exakter Strukturzusammenhang, nicht eine numerische LP-Verfeinerung. Zwei bisherige Baustellen werden gemeinsam einfacher: der MRD-Gruppenpreis und die fehlende Invarianz gemischter Achsen. Der volle 16er ist weiterhin nicht erreicht, weil δ_syn und die gewöhnlichen Punktdefekte auch in der nichtstraffen Lage noch bezahlt werden müssen.

## 1. Notation [Ü]

Wie XIII/XIV: V=F₂³, b=dimΛ des vollen Ω-Punkt-Farb-Gruppenrelationsraums. H=Λ*, für jede Stelle f_t∈H ihre Koordinatenfunktion. U_B=span(f_t:t in Box B=(P,c)), M_B=ann U_B⊂Λ. S=Σ_B dim U_B, ρ=S−b. Der Defektraum der punktfarbigen rechten Spannen hat Dimension ΔΩ. C=Λ∩K_cl, c=dim C. Für P∈F₂³\{0} ist C_P der Raum der λ∈Λ, die auf allen Rahmen durch P null sind; C_P⊂C (Fehlpunktsatz, Runde VII/XIII). Setze

    χ=Σ_P dim C_P−dim(Σ_P C_P) ≤3c.

Die letzte Schranke folgt durch Auswahl einer Pivotkoordinatenmenge von Σ C_P: jede Pivotstelle kann höchstens vier C_P beisteuern, daher Σdim C_P≤4dim Σ C_P. Die Klassenrelationen werden stets im Quotienten E/V₀ mit allen tatsächlichen Pfadspannen gebildet.

Wie XIV: K′={z∈Λ³ : w₀(z),w₁(z)∈Λ}, w_c(z)_t=P_{t,c}·z_t, w₂=w₀+w₁. Die beiden Gewichtsausgaben bestimmen den Raum

    J=im (w₀,w₁)|K′ ⊂ Λ², j=dim J, d′=b−j.

Damit ist j=dim K′−d₀ mit d₀ gemeinsamer Gewichtskern. Die ältere F4E-Abschätzung gab dim K′≤b+c+d₀, daher j≤b+c, d′≥−c. Bei c=0 gilt d₀=0 und d′≥0. Die **Rohkompensatorabbildung R=(Πw₀,Πw₁,Πw₂)** unterscheidet sich von den Gewichten; letztere sind hier auf K′ echte Λ-Listen, nicht notwendigerweise null.

## 2. Der ganze Syndromkern statt eines MRD-Schnitts [H/N]

### 2.1 Acht-Syndrom und primärer globaler Klassenfehler

Verwende den bereits bekannten Normalenoperator L: für jede der 42 binären Rahmen zwei Bedingungen n·(g₀+g₁)=0, n·(g₀+g₂)=0. L hat Rang39. Modulo der punktparallelen Richtungen der 21 Kästen genügen 42 Spalten, weiterhin Rang39. Dieselben Residualspalten r_B wie in Runde III/VII werden benutzt: an den sechs inzidenten Rahmen Off-Maske (1,2,1) je Farbe, mit Eigenlinienmaske (3,1,2) addiert entsprechend den sechs Bits von (0x16,0x15,0x15). Sonst null. Die Syndromspalten im Kokern von L haben exakt den Kern der 21 Spalten (1,P)⊗C_c, C_c=(1,0),(0,1),(1,1). `group_certificate.py` prüft vollständige Kerngleichheit erneut.

Bezeichne den **tatsächlichen** Syndromkern

    A_syn={a_B∈M_B : Σ_B (1,P_B)⊗C_c⊗a_B=0}.

Sein Zielraum für die sechs affine Farbdifferenzen ist Λ⁶:

    a_{P,0}+a_{P,2}=P·z₀, a_{P,1}+a_{P,2}=P·z₁
    (z₀,z₁∈Λ³),

weil der Kernel der vier affinen Fano-Zeilen genau die linearen Punktfunktionen sind. Sei η=8b−rank der Syndromabbildung auf ⊕M_B (≥0). Dann **exakt**

    dim A_syn = 13b−S+η.                                  (C0)

Wähle zu a∈A_syn linear eine Lösung Lg=Σ r_B⊗a_B. Auf U_e verschwinden die drei a des Rahmens, also sind die g dort normal-kompatibel. Schreibe g₀+g₂=αp+γr, g₁+g₂=βq+γ′r. Klassenkoeffizient an Stelle t ist κ_t=γ+γ′. Die Gruppenrelationen der g_B lassen Σ_{t,c}g_c(f_t)⊗x_{t,c}=0 werden, weshalb κ∈K_cl.

**Erste neue feste Bescheinigung:** Im *ganzen* primären skalaren Raum (kein MRD-Schnitt) ist der Klassenkoeffizient eine globale lineare Form. Der Kern [L_red|R] hat Dimension16; für jede der 42 Flächen erzwingen wir nur die drei a-Nullbedingungen, Flächendimension13. Der Rang der 546 Basiszustände ist 16 und der mit Klassenkoeffizienten augmentierte Rang ebenfalls 16. Der Prüfer löst die globale Form Γ und prüft auf der Basis erneut, sowie gesondert auf z₀=z₁=0:

    Γ = Σ_P a_P   falls a_{P,0}=a_{P,1}=a_{P,2}=a_P.       (Γ0)

Damit ist tatsächliches κ eine Λ-Relation, nicht nur eine Klassenrelation, also κ∈C. Der Schnitt κ=0 kostet höchstens c Dimensionen. Das ist der erste Fehlerpreis und braucht **nicht** die volle Klassenunabhängigkeit.

### 2.2 Der stille Vollraum liefert genau die gewichteten Masken [H/N]

Nach κ=0 gelten ND und seine lokale Zerlegung: es gibt je Stelle v_t und α_{t,c}, so dass g_c(f_t)=v_t+P_c α_{t,c}. Die Fehler d_B=Σ_{t∈B} α_{t,c} x_{t,c} bilden eine wirkliche Punkt-Farb-Tensorrelation (Σ P⊗d_B=0), also einen Vektor im Defektraum ΔΩ. Schneide auf d=0 (rangmäßig höchstens ΔΩ). Dann bilden die drei Koordinatenlisten der v_t Λ-Relationen, weil die Gruppensummen der g_B und der α verschwinden. Durch Subtraktion der globalen und punktparallelen trivialen Anteile erhält man h_B, deren zwei lokalen Koordinaten in M_B liegen; weiterhin Lh=Σ r_B⊗a_B.

Hier liegt der entscheidende Unterschied zur früheren aufwändigen MRD-Rechnung: Man braucht weder NK-Pruning noch den 12-dimensionalen reduzierten Silent-Raum. Die **vollen** 42 stillen Flächen E_e⊂F₂¹⁶ schneiden je Rahmen alle neun h-/a-Koordinaten der drei Kästen auf null (Dimension9). Auf ihnen gilt eine feste lineare Verlängerungsidentität:

    Für i=1,2,3 gibt es Z_i:F₂¹⁶→V, sodass an jedem Rahmen
    p·Z_i = (z₁)_i, q·Z_i = (z₀)_i auf sämtlichen E_e.      (SL)

Im Prüfer haben die drei 48-Unbekannten-Systeme jeweils Rang45 und augmentierten Rang45. Explizite Lösung, anschließend **21.504** skalare Zustände je i (alle 42·2⁹) direkt geprüft. Eine tatsächliche stille Lösung liefert eine Abbildung Λ*→F₂¹⁶; per Komposition mit Z_i entstehen drei tatsächliche Z_i∈Λ³, deren beiden Gewichtsmasken (z₁)_i bzw. (z₀)_i sind. Deshalb gehört das Bild (z₀,z₁) des geschnittenen A_syn in das dreifache Produkt J³, mit vertauschter Koordinatenreihenfolge. Dimension höchstens 3j.

Für ein stilles a mit z₀=z₁=0 haben alle Farben denselben a_P∈C_P (Fehlpunkt). Nach Γ0 ist Σ a_P=0. Der Kern der z-Abbildung innerhalb des geschnittenen Raums hat daher Dimension höchstens χ, unabhängig von m und b. Somit

    dim A_syn ≤ 3j + χ + c + ΔΩ.                         (S1)

### 2.3 Exakte Umkehrung in der Gewichtskomponente [H/N]

Sei z∈K′, ℓ∈V*. Definiere

    a_{P,c}(ℓ,z)=ℓ(P)(P·z+w_c(z))∈M_{P,c}.

Die Zugehörigkeit folgt, weil auf U_{P,c} die Maskengleichung P·z=w_c gilt. Die Farbdifferenzen sind ℓ(P)w₁ bzw. ℓ(P)w₀, also liegt a in A_syn. Den Spann dieser Elemente nennen wir T_syn. Seine z-Projektion ist gerade J³ (vertauschte Reihenfolge), Rang 3j; mithin dim T_syn≥3j.

Es gibt für jede der drei ℓ-Basisformen sogar eine explizite *stille* Lösung Lh=Σ r_B a_B: pro Box ist h_B eine feste punktparallelenbereinigte Zweikoordinate mal (P·z+w_c(z)). Der Prüfer berechnet die 42 Koeffizienten mit Rang42 und setzt sie auf allen 32 skalaren Zuständen (drei z-Koordinaten, zwei w-Koordinaten) ein. Auf U_B ist h_B null. Daher liegt T_syn im gemeinsamen primären Klassen- und Defektnullraum. Diese Umkehrung benötigt nicht, dass die Gewichtsmasken an jeder Stelle weiter unabhängig sind.

Aus C0 und S1 ergibt sich die neue allgemeine Preiszeile:

    **S+ΔΩ+c+χ ≥ 13b−3j+η = 10b+3d′+η.**                (GP★)

Da j≤b+c und χ≤3c, folgt sofort S+ΔΩ+7c≥10b+η≥10b. Der alte GC-Preis ist also enthalten; der früher verwendete MRD-Körperwechsel und die größere Pruning-Kette sind für diesen Basissatz entbehrlich. Der stärkere Preis GP4 mit zusätzlichen Normalenkernrängen wird damit nicht als obsolet bezeichnet.

**Exakt bei c=0:** Die z-Abbildung auf A_syn ist injektiv, weil gemeinsame a_P nach Fehlpunktsatz verschwinden. Γ ist immer null; der Defekt d ist eine wohldefinierte lineare Abbildung auf A_syn (zwei Urbilder von L unterscheiden sich nur um die 21 punktparallelen und die drei globalen trivialen Lösungen, Rang L=39). T_syn liegt in ker d; SL und die Injektivität der z-Projektion geben die Umkehrung. Somit ker d=T_syn und dim T_syn=3j. Setze δ_syn=rank d, dann

    **S=13b−3j+η−δ_syn,   0≤δ_syn≤ΔΩ.**                 (GC★)

Insbesondere bei c=ΔΩ=0 ist der *gesamte* A_syn genau der tensorisierte Gewichtsbüschelraum T_syn. Das ist stärker als nur eine Dimensionenschranke für A_syn.

## 3. Einsetzpreis für den Sechzehnersatz [H/Ü]

Schreibe wie frühere Runde VII Einsparung k=5m−r, l=Codim der Ω-Rechtsbreite, σ₁ Klassenredundanz, σ₂ Farbüberlappung, σ₃ Y-Ergänzungsdefekt. Verwendet werden die früher hergeleiteten Zählzeilen

    b ≥ 2k+σ₂+σ₃+2l−ΔΩ,
    ρ ≤ m+2k+l+σ₁+σ₂+σ₃.

Mit GP★, ρ=S−b folgt

    **m ≥16k+17l+8(σ₂+σ₃)−σ₁−10ΔΩ−c−χ+3d′+η.**       (SG★)

Bei c=0 kann die exakt bezahlte Defektdimension δ_syn anstelle des letzten ΔΩ benutzt werden:

    **m ≥16k+17l+8(σ₂+σ₃)−σ₁−9ΔΩ−δ_syn+3d′+η.**        (SG0)

Damit ist der Bonus für kurze linke Blöcke endlich explizit: j<b kostet drei Einheiten pro fehlendem Gewichtsrang. Bei c=0 mit Achsendimension a aus XIV liefert 3d′≥b−a, also S≥11b−a+η−δ_syn. Beispielsweise für straff-punktdirekte Verfahren **ohne Achsen** folgt m≥18k+19l+η. Das ist nicht der allgemeine Fall. Wenn zusätzlich im minimalen straffen Fall der ältere P*-Eingang m≥10k+2ΔΩ+3g₂+2l+s nach dem Rechteckabspaltungsargument greift, folgt für a=0 aus m≥18k+19l−11ΔΩ+η der bedingte Preis 13m≥146k+60l+2η+33g₂+11s. Keine Anwendung dieser konditionalen Zeile auf die gesamte nichtstraffe Klasse.

## 4. Gemischte Achsen: die bisher fehlende Invarianz [H]

**Voraussetzung in diesem Abschnitt c=0**, aber weder ΔΩ=0 noch Straffheit noch j=b werden verlangt. Verwende die exakte Aufspaltung aus XIV:

    Λ = (⊕_{i=0}² L_i) ⊕ Λ_r,
    K′ = (⊕ K_i) ⊕ K_r.

Auf K_i ist w_i null und jedes andere w_c identifiziert K_i isomorph mit L_i. Auf dem Rest K_r sind alle drei w_c injektiv. Die Bildräume im Ziel Λ resp. Λ² spalten entsprechend. Setze a=Σ dim L_i. Identifiziere jedes K_i mit L_i; die drei Koordinaten des zu λ∈L_i gehörenden z bestimmen Endomorphismen Z_j:⊕ L_i→Λ, erweitert durch null auf Λ_r. Definiere W_c auf der gesamten Λ als Identität auf den beiden anderen Achsen, null auf der c-Achse und auf Λ_r. Diese drei Endomorphismen sind idempotent und erfüllen ΣW_c=0. Für die Box (P,c) setze

    F_{P,c}=Z(P)+W_c,     Z(P)=Σ_j P_j Z_j.

Jedes Bild von F_{P,c} liegt in M_{P,c}, denn auf einer guten Achse ist die gewichtete Maskengleichung genau P·z=w_c, und auf Λ_r ist F null. Die entscheidende neue nichtlineare, aber **in x lineare** Abbildung ist

    a_{P,c}(x)=(F_{P,c}²+F_{P,c})x.

Sie liegt in M_{P,c}, da F_{P,c} die ganze Λ in M_{P,c} abbildet. Wegen W_c²=W_c gilt

    F_{P,c}²+F_{P,c}=Z(P)²+Z(P)+[Z(P),W_c],
    a_{P,0}+a_{P,2}=[Z(P),W₁]x, a_{P,1}+a_{P,2}=[Z(P),W₀]x.

Die Differenzen sind linear in P. Folglich gehört a(x) in A_syn (nicht bloß in die Normalenrelaxation). Dies ist genau die Stelle, an der der neue exakte Syndromkern die bisher gescheiterten nichtkommutativen Worttests ersetzt. Es braucht keinen allgemeinen Matrixpolynom-Klassifikationssatz.

### 4.1 Exakte Richtungszerlegung auf dem stillen Anteil [H]

Schneide je Achse i auf

    G_i = {x∈L_i : a(x)∈T_syn}.

Nach GC★ hat G_i Kodimension q_i≤δ_syn. Für x∈G_i gehören alle drei Paare

    ([Z_j,W₀]x, [Z_j,W₁]x)∈J.

Schreibe Z_j x als Summe der drei Achsenkomponenten y_k und einer Restkomponente y_r. Auf L_i ist (W₀,W₁) das binäre Nichtnullpaar s_i=(0,1),(1,0) oder (1,1). Auf L_k, k≠i, ist die Kommutator-Paarkomponente (s_i+s_k)y_k; in J muss sie aber das Paar s_k mal einem Element von L_k sein. Da s_i+s_k und s_k verschiedene Nichtnullpaare sind, folgt y_k=0. In Λ_r hat die Kommutatorkomponente die Form s_i y_r. Kein nichtnulliges solches Paar liegt im Restbild J_r, denn dort sind alle drei w_c injektiv. Also y_r=0. Deshalb **Z_j x∈L_i für alle x∈G_i**. Jetzt verschwinden sämtliche Kommutatoren auf x; a_{P,c}(x) ist unabhängig von c. Fehlpunktsatz bei c=0 erzwingt a_{P,c}(x)=0. Es folgt Z(P)²x=Z(P)x für jedes P und durch Vergleich bei P,Q,P+Q auch [Z(P),Z(Q)]x=0.

Im Fall δ_syn=0 gilt G_i=L_i. Die drei Z_j erhalten jede Achse und sind dort kommutierende Idempotente. Sie zerfallen simultan in binäre Eigenrichtungen v. Eine nichtnullige Relation λ aus einem solchen Eigenraum erfüllt punktweise für alle t mit λ_t≠0:

    P_{t,i}·v=0 und P_{t,j}·v=1 für die beiden anderen Farben j.

Die Richtung v=0 tritt nicht auf. Jeder solcher Sektor hat deshalb eine feste zentrale Farbe i und eine fehlende Normale v. **Alle Achsen sind bei c=δ_syn=0 in feste Richtungen zerlegt, auch bei gleichzeitigem linken Rest, ohne vorher eine gemeinsame Farbe oder Normalenrichtung zu postulieren.**

### 4.2 Quantitative Stabilitätsversion [H]

Für allgemeines δ_syn, c=0, sei B_j=π_i Z_j|L_i die auf L_i projizierte Abbildung. Auf G_i sind die B_j idempotent und kommutieren paarweise (weil bereits Z_j auf G_i in L_i bleiben). Schneide L_i auf alle acht Bedingungen, dass die geordneten Produkte B_I(x)∈G_i für jede Teilmenge I⊂{1,2,3} (auch leere). Das kostet höchstens 8q_i Dimensionen. Für jedes solche x kann man jede Produktfolge von Länge≤4 durch Vertauschen benachbarter Faktoren und Streichen gleicher Faktoren reduzieren: die hinter der jeweils vertauschten oder gestrichenen Stelle verbleibenden Produkte haben Länge≤2 und liegen nach Induktion in G_i. Somit sind die acht Produkte aus B_j oder I+B_j simultane Eigenvektoren, liegen in G_i und summieren sich zu x. Dort stimmen B_j und Z_j überein. Folglich erhält man feste Richtungs-/Farbsektoren von Gesamtdimension mindestens

    **a−8Σ_i q_i ≥ a−24δ_syn.**                          (AX★)

Dies ist grob quantitativ, aber vollständig breitenunabhängig. Insbesondere ist der gemeinsame Normalenkernpreis g_N≥a−24δ_syn, da die Sektoren mit jeweils fehlender Normale v in K_v liegen und deren Summen im Λ direkt sind. Der letzte g_N-Preis ist eine Strukturaussage, kein unmittelbarer Ersatz für GP4, wo das Vorzeichen anders zu beachten ist. Für c>0 folgt die quantitative gemischte Invarianz nicht einfach; GP★ und SG★ gelten dort weiterhin.

## 5. Der 16k-Gleichheitsrand und seine Stabilität [H/Ü]

Für ein straffes punktdirektes Verfahren (σ_i=ΔΩ=0, damit c=0) gilt aus SG0

    m≥16k+17l+3d′+η.

Alle vier Zusatzparameter sind nichtnegativ. Bei m=16k, k>0, folgt l=d′=η=0. Da j=b, sind nach XIV alle Relationendimensionen einfache Achsen und nach AX★ (δ_syn=0) feste Richtungs-/Farbsektoren, ohne linke Ketten. GC★ liefert S=10b, also ρ=9b. Die beiden allgemeinen Zählzeilen geben b≥2k und 9b≤m+2k=18k, also **b=2k**. Weiter o=m+k=17k, der universelle Ω-Rechtsraum hat Dimension 2o−ρ=34k−18k=16k, genau die wirkliche Breite w=m (l=0). Daher hat dieser spezielle Gleichheitsrand keine zusätzlichen Rechtsquotientenverluste. Das klassifiziert nicht die einzelnen Optimalalgorithmen, sondern ihre Relationensektoren und exakte Breitenbilanz.

Stabilität in derselben straff-punktdirekten Lage: bei h=m−16k gelten 17l+3d′+η≤h; aus XIV a≥b−3d′≥b−h. AX★ zerlegt alle diese a Relationendimensionen exakt nach Richtung und Farbe. Nahe dem punktdirekten Rand bleibt also höchstens h Dimensionen linker Rest. Im allgemeinen Punktdefektrand lautet nur die sichere Version SG0 (bei c=0); die δ_syn- und ΔΩ-Kosten dürfen dort nicht weggelassen werden.

## 6. Nachrechnung und Gegenproben [N]

Alle echten Daten werden vollständig über die Brent-Koeffizienten und Produktunabhängigkeit geprüft. Die Programme `group_price.py` bestimmen S, den tatsächlichen Syndromkern, J, η, χ und ΔΩ, verifizieren die Einbettung des erzeugten T_syn, die Rangintervalle und SG★. `mixed_axis.py` konstruiert explizit das Büschel, die Achsenoperatoren, F²+F und die festen Richtungssektoren, prüft zusätzlich die echten Kommutatoren/Idempotenz auf den geschnittenen Räumen. Kein Test in größerer Breite wird als allgemeiner Beleg ausgegeben. Die Belege für GP★ und AX★ stehen oben.

| m/r | b | j | ΔΩ | dim A_syn | η | S | GP★-Untere Grenze für S |
|---|---:|---:|---:|---:|---:|---:|---:|
|16/79|2|2|0|6|0|20|20|
|17/84|2|2|0|6|0|20|20|
|18/89|2|2|0|6|1|21|21|
|22/109|3|3|1|10|0|29|29|
|38/189|3|2|0|6|3|36|36|
|12/60 (neu)|1|0|0|0|0|13|13|
|16/81 mit c=1 (nichtminimal)|2|2|0|6|0|20|19|

**Präzise neue Gegenprobe zu einem zusätzlichen η-Preis:** Eine echte straffe und punktdirekte 12/60-Darstellung aus einer skalaren Gruppenrelation (Rahmenmaske 584656160394 in lexikographischer normal/rahmen-Ordnung). Der formale Rechtsquotient hat Breite12, Ω-Anzahl12, D_Ω-Klassen-Spann Kodimension1. Ergänze einen Punktgenerator außerhalb des Klassen-Spanns und die reinen Y-Generatoren; rekonstruiere vollständige Brent-Koeffizienten. Ergebnis b=1,j=0,η=0,ΔΩ=0 und S=13. Somit ist **η≥b−j falsch**, selbst bei straff-punktdirekter Klasse. Der 12/60 hat keine Einsparung k, ist kein Rangrekord und widerlegt nur den zu starken Hilfssatz. Durch direkte Summe mit 79ern ist ein positiv einsparendes Gegenmodell zu dieser pauschalen Hilfsaussage möglich, nicht notwendigerweise ein minimaler Algorithmus. Die bekannten 38/189- und 31/155-Gegenproben für tatsächliche Linksblöcke aus XIV sind unverändert; GP★ trifft insbesondere beim 38/189 den gesamten Gruppenrang exakt.

**Gemischte Positiveingänge:** Drei unabhängig zyklisch in den inneren Farben gedrehte 79er, m48/r237, b=j=a=6 und δ_syn=0, zerlegen sich in drei zentrale Farben je zwei Kanäle, jeweils die feste Richtung 4. Ebenso zwei gedrehte 79er plus 38/189: b7,j6,a4,δ_syn0; die beiden Achsen werden exakt zerlegt, der linke Zweierrest bleibt bestehen. Alle Brent-Koeffizienten der zusammengesetzten Verfahren nochmals geprüft. Diese echte gemischte Kontrolle ist wichtiger als eine künstlich maximal gefärbte Fano-Tafel.

## 7. Nächster Hebel [V]

Die Rangverteilung der kurzen Linksblöcke ist nun mit einem echten 3d′-Preis verbunden; gleichzeitig ist die gemischte Achsenstarrheit bei c=δ_syn=0 geklärt. Das Hauptproblem ist jetzt sichtbar: ein hypothetischer schlechter nichtstraffer Rand kann d′=η=0 nehmen und einen positiven, teuren physischen Punktdefekt ΔΩ tragen. Die neue exakte Identität unterscheidet dessen tatsächlich vom Syndrom getragenen Anteil δ_syn vom allgemeinen Punktdefekt und liefert hierzu die quantitative AX★-Ausrichtung. Gesucht ist ein **zusätzlicher Preis für δ_syn im tatsächlichen affinen Y-Transport UT oder im rechten Quotienten**, statt weiterer kleiner Rahmenkataloge. Ein reines η≥d′-Argument ist durch 12/60 widerlegt; die richtige Schranke muss echte Breitenminimalität oder vollständige Klassenabdeckung benutzen. Der straff-punktdirekte Gleichheitsrand ist jetzt strukturell viel schärfer, aber der allgemeine 16er bleibt offen.

Quellen: Fable [binäres Wörterbuch](https://github.com/Justus42/matmul-rank-n2m/blob/672051471e353b556f3060c4203c3a9ac469733b/erkundung/a10-a12/fable-beweisarchitektur.md), [Sechzehner-Satz](https://github.com/Justus42/matmul-rank-n2m/blob/672051471e353b556f3060c4203c3a9ac469733b/erkundung/moonshots/claude/fable-sechzehner-satz.md); eigene Runden II, III, VII (ND, Acht-Syndrom, Fehlpunkt-/GC-Eingang), XIII (LT, F4E), XIV (K3, AP, UT). Die neue feste Vollraumrechnung und die neue Konstruktion werden vollständig im ZIP wiederholt. Keine Repo-Änderung, keine Veröffentlichung, kein Lean-Lauf. Prüfer Standardbibliothek Python3, POSIX-run.sh (auch PYTHONSAFEPATH=1), Referenzausgabe ohne Zeiten und SHA256SUMS. Ende des Berichts.
