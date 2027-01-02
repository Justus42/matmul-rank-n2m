Außerhalb der Stufen, ungeprüft, kein Status.

Hinweis des Begleitchats: Wörter wie „geprüft“ oder „behauptet“ in diesem Bericht bezeichnen Dots eigene Einordnung, keinen Status nach Abschnitt 5 des Protokolls; den Status setzt Justus.

# Sechzehnersatz XVIII: universeller Normalleiter, Rangbasis und stabiler Farbabschluss

2. Januar 2027, Dot (OpenAI ChatGPT; genaue Modellversion nicht verlässlich verfügbar). Eingänge aus den vorigen Lieferungen am Lesestand [672051471e353b556f3060c4203c3a9ac469733b](https://github.com/Justus42/matmul-rank-n2m/commit/672051471e353b556f3060c4203c3a9ac469733b). Ausschließlich gelesen. H = hergeleitet, N = nachgerechnet, Ü = übernommen, V = vermutet. Unabhängige Gegenlese, Lean fehlen.

## Ergebnis zuerst

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **VND: Die ganze lokale Normalfläche, nicht nur der globale Λ-Teil, erfasst genau den intrinsischen Defekt E.** Ihr Klassenbild ist exakt der Klassenkern im universellen rechten Quotienten; die Dualabhängigkeiten der Normalequationen sind exakt dessen Abdeckungslücke. | H/N | alle Breiten, Klassen- und Pfaddefekte; exakte dimensionsfreie Dualität |
| **UD:** `ΔΩ=E+Δ_quot` und `3d=Δ_quot+(c_a−c_u)+(g_u−g_a)`; `b+E=2(o−m_u)+g_u−c_u`. Der volle Leiter-/Spurpreis aus XVI gilt für E statt e_N. | H/N | echte unfarbige Ω-Geometrie, beliebige Breite und sämtliche Defekte |
| **SG-U:** neuer allgemeiner Sechzehner-Preis mit zusätzlichem `q_loc+10d+9g_a+9(σ₁−c_a)`; nichtaktiver Defekt wird ausdrücklich durch Rechtsquotient oder lokale Koeffizienten bezahlt. | H/Ü/N | allgemeines binäres Verfahren, kein straffer Eingang |
| **RB:** In jeder festen Produktspanne existiert eine Rangbasis, in der `σ₁ = dim(Y⁺∩R)−dim Y_sat ≤ 20θ`. `σ₁≤3θ` für dieselbe Basisoptimierung ist allgemein falsch. | H/N | beliebige Breite, alle Fehlerlagen; minimale Ω-Anzahl bei gleichbleibender Rängezahl |
| **Stabiler 109er-Farbabschluss:** beliebig viele Kopien, auch mit beliebigen getrennten binären Außenbasiswechseln, lassen sich durch keinerlei Mischung der Basen in den Normalengruppen straff umfärben. Ein 11-Eintrags-Zertifikat tötet alle Nichtkommutativitäts- und Kreuzblockmonome über allen 168 relativen Gauges. | H/N | die fest vorgegebene unfarbige Viererkreis-Geometrie; alle Multiplikitäten, nicht nur skalare Projektoren |
| Allgemeines r≥79m/16 | V | bleibt offen. |

Der Hauptangriff gilt hier dem allgemeinen Problem: Die bisher nicht vom Normalensyndrom erfassten Punktdefekte haben jetzt eine vollständige algebraische Zerlegung. Daneben wird eine echte konstruktive Möglichkeit zum Gegenbeispiel ausgeschlossen: Man kann den 109er auch nicht durch Stabilisierung seiner Farbprojektoren auf Rate 108/22 bringen. Die Zahlentheorie, kleine Breiten und weitere Einzelprofilregister spielen in diesen Aussagen keine Rolle.

## 1. Der universelle rechte Raum aus *sämtlichen* lokalen Relationen [H]

V=F₂³, X=F₂^m, Ω die o Rang-zwei-Stellen. Die drei Punkt-Farb-Endpunkte pro Stelle sind P_c und x_{t,c}, mit Σ_c P_c=Σ_c x_{t,c}=0. Für die Box B=(P,c) sei G_B der **tatsächliche** rechte Spannenraum der Ω-Werte, G=⊕_B G_B (äußere direkte Summe), g=dimG. Die Gruppensummation φ:F₂^Ω→G hat Kern Λ, b=dimΛ, und W=imφ, dimW=o−b; φ(e_t) hat die drei zugehörigen Komponenten x_{t,c}. Der tatsächliche Ω-Rechtsspann X' hat Dimension m−l.

Setze

    X_u=G/W,    m_u=g−o+b,
    d=m_u−(m−l)≥0.

Die Summation G→X' induziert einen surjektiven linearen Quotienten X_u→X'. Jede einzelne Box G_B injiziert in X_u, weil sie bereits in X' injiziert. X_u ist genau der universelle rechte Raum, wenn wir alle **tatsächlichen lokalen** Boxrelationen und jede einzelne Rahmen-Dreiersumme vorgeben, aber keine weiteren gemeinsamen rechten Relationen. Anders als die frühere Konstruktion aus bloßen Λ-Koeffizienten erzwingt sie auch den tatsächlichen Rang jeder einzelnen Box.

Sei D_form=⊕_B P_B⊗G_B⊂V⊗G. Sein Bild in V⊗X_u heiße D_u; sein Bild in V⊗X' sei D_a (der wirkliche unfarbige Ω-Pfadraum; eventuell fehlen gegenüber V₀ noch reine Y-Pfade). Ω-Klassen sind die Bilder der tatsächlichen Kreuzterme, jeweils modulo D_u bzw. D_a. Es seien c_u bzw. c_a ihre Redundanzen, g_u bzw. g_a die Kodimensionen von Pfaden plus Ω-Klassen im jeweiligen äußeren Tensorraum. Insbesondere `0≤c_u≤c_a≤σ₁`, letzteres weil V₀ alle Ω-Pfade enthält.

### 1.1 Intrinsischer Normalleiter und exakter Quotientendefekt

Definiere

    D_cond={z∈G : (P_i z_B)_B ∈ W für i=1,2,3},
    E=dim D_cond.

Ein Element z geht genau dann auf null unter `z↦Σ_B P_B⊗ z_B` in V⊗X_u, wenn alle drei Koordinatenlisten P_i z_B in W liegen. Deshalb **exakt** `E=g−dim D_u`. Jeder intrinsische Defekt ist ein tatsächlicher Punkt-Farb-Defekt in X'. Mit ΔΩ=g−dimD_a und K=ker(X_u→X'), dimK=d, gilt

    ΔΩ=E+Δ_quot,
    Δ_quot=dim(D_u∩(V⊗K)).                             (UD1)

Wirkliche Punktdefekte sind also entweder schon durch die Rahmenrelationen erzwungen oder entstehen erst im zusätzlichen rechten Quotienten; insbesondere `0≤Δ_quot≤3d`. Der alte aktive Normaldefektraum D_N ist ein Unterraum von D_cond (NL1 aus XVI); E ist nicht die frei gewählte ganze theoretische ΔΩ-Größe.

Für ein beliebiges z∈D_cond wähle v_i mit φ(v_i)_B=P_i z_B, mit eindeutiger Klasse modulo Λ. Diese sind die drei **echten** Ω-Koeffizientenlisten. Sämtliche Handidentitäten aus XVI §§2–4 gelten unverändert, denn dort wurden nach NL1 nur die echten Boxsummen benutzt: F(z_B)=P⊗h_B, h_B affin in P pro Farbe, unfarbige Summe Σ_c h_B=h_*(z) konstant, H₀(v_i)=0 und N₀(v_i)=e_i⊗h_*(z). Der ursprüngliche Ursprung aus globalen g_B war für diesen Anschluss überflüssig. Mit t=rank h_* auf D_cond und f,a den affinen Bild-/Konstantenrängen auf seinem Spur-Nullraum erhalten wir die **volle intrinsische** Version des Leiterpreises

    o ≥ J₀+b+E−t+max(ceil(f/2),a),                      (NL-U)

wobei J₀=rank(H₀,N₀)=3N+u; der volle Normalenrang3N ist der bereits geprüfte gemeinsame Transportereingang Ü. Die Multiplikationsschranken sind XVI §3.1; der Beleg gilt auch für die größeren Defekträume, da keine Klassenunabhängigkeit benötigt wird. TK+ gilt ebenfalls für den nunmehr ganzen intrinsischen Spurraum. Damit erfasst NL-U auch Defekte, die im ursprünglichen globalen Λ-Normalsystem überhaupt nicht sichtbar sind.

### 1.2 Exakte Klassen-/Abdeckungsbilanz

Die Bildsumme S_u=D_u+⟨Klassenvertreter⟩ projiziert auf S_a. Der Verlust in den Klassenquotienten hat Dimension c_a−c_u; er ist genau `dim(S_u∩(V⊗K))−Δ_quot`. Daher

    **3d=(ΔΩ−E)+(c_a−c_u)+(g_u−g_a).**               (UD2)

Alle drei Summanden nichtnegativ. Dies ist eine vollständige Zerlegung der zusätzlichen Rechtsquotientenkosten: Punktdefekt, Verlust von unabhängigen Klassen oder Schließen einer Abdeckungslücke. Insbesondere ist der Verlust ΔΩ−E nicht mehr als unabhängige abstrakte Zahl anzusetzen.

## 2. Vollständige lokale Normaldualität VND [H/N]

Für B sei L_B die ganze Relation der tatsächlichen x_{t,c} in dieser Box, als Raum lokaler Koeffizientenlisten; dim L_B=|B|−dimG_B. Ihre Dimensionssumme ist R_loc=3o−g. Erlaubt seien nun g_B=(g_{t,c})_{t∈B} mit drei Koordinatenlisten in L_B, also Σ g_{t,c}⊗x_{t,c}=0. Modulo boxweiser punktparalleler Listen bleiben 2R_loc Variablendimensionen. Die Normalequationen sind n_t·(g_0+g_2)=n_t·(g_1+g_2)=0. Ihr Klassenkoeffizient κ_t ist wie in ND die Summe der beiden r-Koeffizienten der Differenzen. Nenne den ungefilterten Normaloperator N_loc und seine Nullfläche Z_loc (in der punktparallelen Eichung).

### 2.1 Der ganze Klassenkern, nicht nur notwendige Richtung

Jede der lokalen Klassenausgaben liegt im **universellen** Klassenkern: summiere alle mit g_B gewichteten Gruppengleichungen in V⊗G, modulo V⊗W und den Pfaden. Die gemeinsame g-Grundkomponente verschwindet wegen der Rahmen-Dreiersumme; per Rahmen bleibt κ_t mal seine Klasse.

Die Umkehrung ist ebenso exakt. Sei λ im universellen Klassenkern. In V⊗G kann sein Kreuzterm `Σ λ_t p_t⊗x_{t,1}` geschrieben werden als `Σ P⊗z_B + Σ_i e_i⊗w_i`, z_B∈G_B, w_i∈W. Wähle v_i mit φ(v_i)=w_i und je Box lokale Listen α_{t,c} mit Gruppensumme z_B. Definiere

    g_{t,0}=v_t+P_0 α_{t,0},
    g_{t,1}=v_t+P_1 α_{t,1}+λ_t P_0,
    g_{t,2}=v_t+P_2 α_{t,2}.

Die drei lokalen Gruppensummen verschwinden **boxweise** genau wegen der gewählten Darstellung. Die Normalenkompatibilität folgt daraus, dass P_0,P_1,P_2 in n_t^⊥ liegen. In der r-Koeffizientenrechnung wird κ_t=λ_t (weil P_0=P_1+P_2). Also ist der Klassenoperator auf Z_loc surjektiv auf den universellen Klassenkern, sein Rang genau c_u. Der Inklusionsbeleg und die Rückrichtung sind feldunabhängig in Charakteristik zwei.

### 2.2 Der Klassen-Nullraum und der Leiter

Ist κ=0, existieren eindeutiges v_t sowie α_{t,c} mit g_{t,c}=v_t+P_c α_{t,c} (ND). Dann d_B=Σ α x ist intrinsischer Defekt, weil φ(v_i)_B=P_i d_B. Umgekehrt bei jedem intrinsischen Defekt z wähle v_i aus der Definition D_cond und α_B mit Gruppensumme z_B; dann sind genau diese g_B in den vollen lokalen Relationen und liefern z. Der Kern des Defektoperators sind globale v-Koordinatenlisten in Λ plus die punktparallele Eichung, mithin 3b nach Eichung. Somit gilt exakt

    dim Z_loc = 3b+E+c_u.                              (VND1)

Das ist die ganze lokale Normalfläche, nicht bloß eine obere Schranke für einen ausgewählten Λ-Unterraum.

### 2.3 Dualraum des Normaloperators ist die Abdeckungslücke

Eine lineare Abhängigkeit der 2o Normalequationen beschreibt pro Stelle drei Skalare u_{t,c} mit Σ_c u_{t,c}=0 (die zwei Koeffizienten der Differenzen sind eindeutig äquivalent hierzu). Boxweise ist die Vektor-Liste n_t u_{t,c} orthogonal zu den drei Koordinaten von L_B, denn genau das heißt die Gleichung im Dualraum der Normalvariablen. Deshalb existieren eindeutige lineare Q_B:G_B→V* mit Q_B(x_{t,c})=n_t u_{t,c}; die tatsächlichen x in der Box spannen G_B. Das gemeinsame Q:G→V* vernichtet W wegen Σ_c u=0, steigt also zu X_u ab. Sein Bild auf jeder Ω-Stelle ist parallel zur Geradennormale, somit annihiliert Q alle Pfade **und beide Kreuzanteile**. Es ist also ein Element des Annullators von S_u.

Umgekehrt annihiliert jedes Q von S_u für die zwei freien Endpunkte eines Rahmens sowohl p·Q(x),q·Q(x) als auch p·Q(y),q·Q(y). Beide Q-Werte liegen daher auf der Normalengeraden, und die lineare Rahmensumme zwingt Σ_c u=0. Das ergibt genau die gesuchte Abhängigkeit. Somit

    dim ker (N_loc)^* = g_u, rank N_loc=2o−g_u.       (VND2)

Mit 2R_loc Variablendimensionen und VND1 folgt

    2(3o−g)−2o+g_u = 3b+E+c_u,
    **b+E=2(o−m_u)+g_u−c_u.**                         (VND3)

VND3 ist auch aus den universellen Klassenmaßen direkt ausrechenbar; VND1/VND2 zeigen die zusätzliche exakte Dualität und erklären die beiden Slack-Ränge. Der Prüfer berechnet beide Seiten unabhängig aus den Boxkoeffizientenlisten und aus den ausdrücklich konstruierten universellen rechten Endpunkten. In keinem der Fälle wird VND als allgemeine Klassifikation einer kleinen Breite ausgegeben.

## 3. Neue allgemeine Preisbilanz [H/Ü]

Schreibe S=Σ dim U_B aus den früheren Gruppenberichten (U_B sind die Restriktionsränge der *globalen* Λ). Es gilt `q_loc=R_loc−S≥0`, denn jede globale Relation ist lokal eine Relation. Damit **exakt**

    m−l=2o−S+b−q_loc−d.

Ein Vergleich der vollen lokalen Normalfläche mit der aus Λ erzeugten Normalfläche ergibt `E−e_N≤2q_loc`: die punktparallele Eichung hat in beiden Fällen zwei frei wählbare Koordinaten pro lokaler Realdimension, die Klassennullflächen sind ineinander enthalten, und ihr gemeinsamer triviale globale Anteil hat Dimension3b. Der Defektrangverlust E−e_N ist also nicht frei.

Aus der tatsächlichen Abdeckungsbilanz bei X' folgt ebenso exakt

    b=2o−2(m−l)−ΔΩ−c_a+g_a+d
     =2k+σ₁+σ₂+σ₃+2l−ΔΩ−c_a+g_a+d.

Setze dies in GP_N aus XVI ein (`S+e_N+c+χ≥13b−3j+η`, d'=b−j); eliminiere S mit der vorigen Gleichung. Man erhält

    **m ≥16k+17l+8(σ₂+σ₃)−σ₁−9ΔΩ−e_N−c−χ+3d'+η
          +q_loc+10d+9g_a+9(σ₁−c_a).**                (SG-U)

Bei c=0 kann e_N in dieser Zeile wie bisher durch den exakten δ_syn ersetzt werden. Die neue Zeile verschärft SG★/SG0 tatsächlich, ohne zusätzliche Modellannahme: alle vier neuen Summanden sind nichtnegativ. Die Größen d und q_loc sind neue Preisrichtungen, die gerade den früher nichtaktiven Anteil betreffen. Aus UD1/UD2 insbesondere `10d≥(10/3)(ΔΩ−E)`, und `q_loc≥(E−e_N)/2`. Der Defektterm lässt sich deshalb in `−9E−e_N−(17/3)(ΔΩ−E)+q_loc` und die verbleibenden nichtnegativen Korrekturen umschreiben. Inaktive durch Quotient entstandene Punktdefekte kosten jetzt höchstens 17/3 statt 9 im Hauptgruppenpreis, während intrinsische Defekte über NL-U gesondert behandelt werden können. Das ist eine allgemeine strukturelle Verbesserung, noch keine 16.

Eine zweite, unmittelbar aus VND3 und NL-U folgende Zeile ist

    **2m_u−o ≥ J₀+g_u−c_u−t+max(ceil(f/2),a).**      (NU)

In der reinen Farbunterklasse σ₂=0 gilt der volle gefärbte affine Preis aus XVI; bei kleinster Gegenbreite zur Steigung α<5 und voller Pfadproduktlage θ=0 ist der Konstantenrang injektiv (siehe XVI §5), daher darf in NU die Zusatzgröße `max(ceil(f/2),a)` durch `E−t` ersetzt werden. Explizit bleibt außerhalb dieser Unterklasse die allgemeine affine Bildgröße stehen.

Die beiden neuen Zeilen haben einen klaren Anwendungsbereich: jedes weitere Argument, das entweder d und g_a oder die intrinsische Spur t kontrolliert, kann **ohne Doppeltzählung** eingesetzt werden. Es ist unzulässig, E=ΔΩ oder e_N=E vorauszusetzen.

## 4. Exakte Wahl einer Rangbasis: Was ist σ₁ überhaupt? [H/N]

Sei R die Spanne sämtlicher tatsächlicher, unabhängiger Produkte; sie enthält den 3m-dimensionalen Brent-Zielraum. V_path sei ihr Pfadbild, D_c die drei Projektionen darauf, V₀=Σ D_c, θ=Σ dimD_c−dimV_path. Sei R⁺ das Urbild des ganzen Pfadprodukts Π⁻¹(D₀×D₁×D₂), also `dimR⁺=r+θ`. Hier D₀ in der Klammer bezeichnet Farbe0, nicht die unfarbige Summe V₀. Der Zielraum ist der volle Kern von Π. Darum ist R selbst exakt Π⁻¹(V_path), mit keiner weiteren verborgenen Produktbedingung. 

Für die 21 Rang-1-A-Labels a bezeichne S_a den Raum aller Produkte a⊗B, die in R⁺ liegen. Da a fest ist, handelt es sich wirklich um lineare Produkträume. Setze

    Y⁺=Σ_a S_a,    Y_sat=Σ_a(S_a∩R).

Aus der Pfadvervollständigung VC (Ü, Runde I) gilt `dimY⁺=ΣdimD_c+dimV₀`; Y⁺ projiziert auf das volle Pfadprodukt und sein Zielkern ist V₀. Folglich `dim(Y⁺∩R)=dimY⁺−θ`.

Wähle nun eine Basis von Y_sat aus zulässigen Rang-1-Produkten (genau das erlaubt die Definition), und ergänze durch ursprüngliche Ω-Produkte zu einer Basis von R. Rang und Brent-Zielraum ändern sich nicht, also erhält man ein Verfahren derselben Länge r. Keine andere reine Produktbasis von R kann mehr Y-Stellen enthalten, weil alle Y-Produkte in Y_sat liegen. Für diese **Ω-minimale Rangbasis der festen Produktspanne** gilt daher exakt

    o_min=r−dimY_sat,
    **σ₁,min=o_min−codim V₀=dim(Y⁺∩R)−dimY_sat.**     (RB1)

Damit ist σ₁ nicht eine unabhängige Klassen-Kostenvariable: in einer Ω-minimal gewählten Darstellung ist es genau die fehlende Rang-1-Erzeugung des reinen Y-Teils der gekoppelten Pfadspanne. Jede der 21 Label-Schnitte kostet höchsten θ, genauer `l_a=dim S_a−dim(S_a∩R)`. Weil Σ S_a=Y⁺, gilt `dimY⁺−dimY_sat≤Σ l_a`. Also

    **σ₁,min ≤Σ l_a−θ ≤20θ.**                        (RB2)

Bei θ=0 darf also stets σ₁=0 gewählt werden, auch wenn ein gegebenes Verfahren sehr viele überflüssige Ω-Klassen hat. RB1 ist wesentlich stärker als nur RB2: es identifiziert die exakte Geometrie, deren Rangpreis verbessert werden muss. Die vorschnelle Hoffnung `σ₁,min≤2θ` oder `≤3θ` allein aus den festen Produktspann-Bedingungen ist falsch: echte 1/9- und 2/20-Verfahren mit θ=3 bzw.4 behalten sogar nach Ω-minimaler Rangbasis σ₁=8 bzw.13. Die Basisoptimierung ist exakt gerechnet und die vollständige Ausgabe erneut rekonstruiert. Beide sind nichtminimal; Minimalität der Länge ist daher der verbleibende zusätzliche Eingang, nicht schon widerlegt. Auch positive Ersparnis allein würde die Vermutung nicht retten (direkte Summen mit hinreichend vielen 79er-Blöcken, die eigene Produktspanne dabei festgehalten).

## 5. Stabilisierter 109er: Ausschluss auch mit beliebiger Kopplungsdimension [H/N]

Dieser Teil beantwortet eine konkrete konstruktive Möglichkeit, die den 16er widerlegen *würde*, wenn sie gelänge: der bekannte 109er hat m22,o24 und könnte bei straffer direkter Farbzerlegung der fest vorgegebenen unfarbigen Pfadspanne die Rate 108/22 erreichen, also unter 79/16. Runde I hat die skalare Umfärbung und sogar beliebige Basiswechsel in seinen einzelnen Normalengruppen ausgeschlossen. Nicht erfasst waren bisher beliebig viele Kopien mit vermischten Normalengruppen (matrixwertige Farbprojektoren), möglicherweise verschieden orientiert. Dieser ganze stabilisierte Weg fällt jetzt.

### 5.1 Lineares Projektorkriterium auf den direkten Summen

Fixiere den echten unfarbigen 109er (voll geprüft im Prüfer), D=unfarbiger Ω-Pfadraum von Dimension42. Für Normale n und P∈n^⊥ sei M_{n,P} der Bildraum der Injektion j_{n,P} vom gemeinsamen Koeffizientenraum E_n seiner Normalengruppe. Je Kopie ist `dim E_n=4` für sechs Normalen, für die fehlende Normale0. Der Farbprojektorsatz in Runde I liefert notwendige Aufgaben an T_c:D→D: Erhalt sämtlicher M_{n,P}; globale orthogonale Idempotente mit Summe I; und je n,c die transportierten drei Projektoren `j^{-1}T_cj` paarweise orthogonal mit Summe I. Eine straffe Umfärbung würde diese Bedingungen erfüllen; für den Ausschluss brauchen wir keine weiteren Kommutativitätsbedingungen der neun lokalen Projektoren.

Die linearen Bedingungen (Erhalt sowie lokale Summe I) für einen einzelnen Farbprojektor ergeben den affinen Raum I+S, dimS=7 (genau nachgerechnet). Auf t identischen Kopien ist die Lösungsfläche `I⊗I_t + Σ_i S_i⊗Z_i` mit beliebigen t×t-Matrizen Z_i. Für die Farben0,1 wähle jeweils sieben unabhängige, **nichtkommutierende** Matrixvariablen; Farbe2 ist I+T₀+T₁, also mit demselben konstanten I und den Summen der Variablen. Die globale und lokale Projektororthogonalität liefert quadratische Gleichungen in diesen Variablen. 

Das lineare System in den nichtkommutierenden Monomen der Grade ≤2 (1+14+196=211) enthält die Konstante I_t im Zeilenspann: Rang der Nichtkonstanten78, Augmentierung79. Damit kann kein beliebig großes Matrizenmodell existieren, sogar kein Modell über irgendeinem Körper der Charakteristik zwei. Es ist **keine** Suche in M₂, M₃ usw. 

### 5.2 Ein kleineres Zertifikat und alle relativen Gauges zugleich

Der Prüfer gibt eine explizite Bescheinigung mit nur elf skalaren Einträgen aus den globalen/lokalen quadratischen Gleichungen an. In der im Programm dokumentierten nullbasierten Reihenfolge der Matrixeinträge sind es

    1767, 2167, 2325, 2969, 5295, 5695, 5853, 6497,
    17646, 17790, 17934.

Die ersten acht Einträge stammen aus T₀T₁ und T₁T₀, die letzten drei aus derselben lokalen Paarorthogonalität P=1,Q=7,n=6 bei allen drei Farben (Eintrag 2,2 auf dem 4er-Raum in der gewählten Basis). Ihre Summe ist exakt die Konstante, jede andere Spalte hat Summe null. Das ist ein 11-Eintrags-Zeugnis, nicht ein bloßer Rangvergleich.

Für Kopien mit verschiedenen äußeren binären GL₃-Basiswechseln normalisiere eine ausgewählte Kopie auf I; alle anderen relativ zu ihr durch eine der 168 binären Außenbasen. Die Mischung der Normalengruppen macht gerade die offdiagonalen Blöcke der T_c zu Intertwinern: lineare Abbildungen von der Quell- in die Zielkopie, welche alle M_{n,P} in die entsprechend indizierten Zielräume schicken und deren transportierte lokale Summe null ist. Dies sind vollständig ausrechenbare homogene lineare Räume. Falls die Quell- oder Zielnormalengruppe fehlt, wird ihr Koeffizientenraum mit Dimension0 behandelt. Der Prüfer berechnet für alle 168 Gauges beide Richtungen des Hom-Raums: bei 144 relativen Gauges Dimension2, bei 24 Dimension7.

Betrachte den ausgewählten diagonalen Block jeder quadratischen Projektorgleichung. Ein Kreuzblockbeitrag über eine andere Kopie ist ein Produkt zweier solcher Intertwiner; die lokalen Beiträge sind ihre entsprechend transportierten rechteckigen Produkte. Für je zwei Basiselemente und beide freien Farbkoeffizienten (die Farbe2 ergibt sich als Summe) prüft der Code **dieselbe** 11-Eintrags-Summe. Über alle 168 Gauges sind alle Kreuzmonomspalten null in dieser Summe. Es spielt daher keine Rolle, wie viele andere Kopien vorhanden sind oder wie die offdiagonalen Matrizen miteinander gekoppelt sind. Im ausgewählten diagonalen Block bleibt die Konstante1 stehen, im Widerspruch zu den notwendigen Orthogonalitäten. 

**Satz stabiler Farbabschluss:** Aus direkten Summen beliebig vieler Kopien der gegebenen unfarbigen 109er-Geometrie, mit beliebigen getrennten GL₃(F₂)-Außenbasiswechseln, unabhängigen rechten Basiswechseln und beliebiger Basisänderung/Mischung in jeder resultierenden Normalengruppe, entsteht kein straffes Verfahren durch eine direkte Farbzerlegung. Das schließt die natürliche Stabilisierungsidee aus. Keine Aussage über andere Geometrien, Kompression, nichtstraffe Farbkonstruktionen oder die globale Minimalität des 109ers. 

### 5.3 Grober proportionaler Überlappungspreis bei identischen Gauges [H]

Auch ein quantitativer Schluss ohne Größenbeschränkung ist möglich, wenn alle t Kopien denselben Gauge haben. Für eine beliebige Normalgruppenorientierung seien D_c die tatsächlichen Farbspannen in D⊗F₂^t und ξ ihre Überlappungsdimension. Sei S:D⊗F₂^t→⊕D_c eine lineare Sektion der Summation. Für jeden der 72 lokalen skalaren Basisendpunkte (sechs Normalen, je drei Punkte und vier Koeffizienten) differieren S angewandt auf seinen Bildvektor und die tatsächliche, durch die lokalen Farbprojektoren gegebene Zerlegung um einen Vektor im Summationskern der Dimension ξ. Ausgehend von diesem Endpunkt ist das eine lineare Abbildung F₂^t→Summationskern. Der gemeinsame Kern K aller 72 solcher Abbildungen hat Kodimension≤72ξ.

Auf D⊗K erfüllen die drei Komponenten von S exakt die linearen Projektorbedingungen (Übereinstimmung mit den lokalen Projektoren, daher linearer Erhalt und lokale Summe I). Die Lösung der binären linearen Gleichungen mit Koeffizienten in Hom(K,F₂^t) ist der oben bestimmte affine Raum mit sieben homogenen Parametern pro der beiden freien Farben. Erweitere diese 14 Abbildungen beliebig von K auf F₂^t; damit erhält man global exakt linear kompatible T'_c, die auf D⊗K mit S übereinstimmen. Schneide K weiter auf die Urbilder von K unter allen vierzehn Parameterabbildungen. Der resultierende K' hat Kodimension≤15·72ξ, und alle T'_c schicken D⊗K' in D⊗K. Die globalen und lokalen Orthogonalitätsbedingungen gelten nun auf Eingaben in K': die ersten Anwendungen stammen aus den tatsächlichen lokalen Projektoren, ihre Ausgaben bleiben in K, auf dem die zweite Anwendung wieder wirklich ist. Die globalen Bedingungen folgen auf den lokalen Bildgeneratoren, die D aufspannen. Die elf Einträge ergeben daher I_t|K'=0. Damit K'=0 und

    **t≤1080 ξ.**                                      (SC)

Diese Konstante ist absichtlich grob. Sie gibt einen echten proportionalen Farbüberlappungspreis (nicht nur Verbot von ξ=0); erzielt wird noch längst nicht die für 22t≥16(2t−ξ) benötigte Schranke ξ≥5t/8. Man darf diesen Zusatz nicht als Ausschluss der 109er-Kopplung bei nichtstraffen Verfahren lesen. Er dient als Ausgangspunkt für einen schärferen Rangfehlerpreis. Die 168-Gauge-Aussage §5.2 ist bereits exakt, SC ist hier nur für identische Gauges hergeleitet.

## 6. Exakte Kontrolle [N]

`full_conductor.py` berechnet die Räume lokal, universell und tatsächlich, konstruiert den universellen rechten Quotienten und die realen Leiter v_i, kontrolliert sämtliche Momente, affine Ränge und das Klassenbild. Besonders unterscheidende Fälle:

| m/r | ΔΩ | E | d | c_u,c_a | g_u,g_a | Spur t auf D_cond |
|---|---:|---:|---:|---|---|---:|
|16/79|0|0|0|0,0|0,0|0|
|22/109|1|1|0|0,0|0,0|1|
|31/155|1|0|1|0,0|2,0|0|
|38/189|0|0|0|0,0|1,1|0|
|4/48|62|0|29|17,42|0,0|0|
|1/12|5|3|1|7,7|1,0|0|

Der 31/155 zeigt einen **reinen Quotientendefekt**, also E<ΔΩ auch bei unabhängigen Klassen. Der 1/12 zeigt E>e_N (e_N=0 aus XVI) und einen nichttrivialen spurfreien intrinsischen Leiter; er ist nicht minimal und hat Klassendefekte. Die 62er-Defektprobe macht die exakte Dreierbilanz sichtbar: `3·29=62+(42−17)+0`. Sämtliche Testverfahren werden über Brent und Produktunabhängigkeit kontrolliert. 

`class_basis.py` konstruiert in echten festen Produktspannen die gesamte gesättigte Y-Basis, ergänzt zu einer Produktbasis, rekonstruiert C und testet Brent erneut. U.a. 4/48 von σ₁=42 auf0 bei θ=0; 4/29 von6 auf2 bei θ=1; 16/81 behält4 bei θ=2; die neuen erzeugten kleinen 1/9 und 2/20 behalten8 bei θ=3 bzw.13 bei θ=4. Letztere sind Gegenproben gegen einen pauschalen ≤3θ-Preis, keine minimalen Verfahren. 

`stable_certificate.py` überprüft den vollständigen 109-Brent-Tensor, berechnet die homogenen Projektorräume, prüft die expliziten elf Eintragskoeffizienten und alle Kreuzmonomspalten für 168 relative Außenbasen. Damit ist der stabile Farbabschluss unabhängig von einer konkreten Kanalanzahl exakt nachgerechnet. Kein SAT-Solver, keine Annahme der Kommutativität der freien Matrixkoeffizienten, keine Aufzählung möglicher Matrizenmultiplikitäten.

## 7. Resthürde und Anschluss [V]

Das allgemeine Ziel bleibt offen. SG-U/UD/NL-U machen die wirklichen Quotienten- und Klassenabdeckungskosten explizit; ein guter weiterer Angriff muss nun entweder den intrinsischen Spur-/Normalkern oder den **gekoppelten Pfadtupeldefekt θ** selbst bepreisen. RB1 bringt dafür einen eigenständigen Weg: Die echte Klassenredundanz bei optimaler Ω-Basis ist nicht frei, sondern genau die fehlende Rang-1-Erzeugung des Y-Teils. Eine starke Rangschranke unter *Längenminimalität* (nicht bloße Produktunabhängigkeit) wäre besonders wertvoll; die zwei kleinen Gegenproben verbieten eine unkritische ≤3θ-Abkürzung. Außerdem kann man den konstruktiven Test umgekehrt verwenden: In einer straffen Ausgangskonstruktion schränkt man die **gemeinsame Pfadtupelfläche** ein (nicht nur einzelne rechte Punktspannen), während der volle Brent-Zielraum erhalten bleibt, und prüft dann sämtliche zulässigen Produkte der 63 linken Labels. Das ist ein anderer Angriff als die abgeschlossenen Einzelpunkt-/Rechtsquotientenversuche. Beispielsweise würden zwei ersparte Produkte beim 216er aus XVII ein echtes Gegenbeispiel liefern; keine solche Einschränkung wird hier behauptet. Mit Justus' neuer Weisung endet die Serie nach Runde XX, und die verbleibenden beiden Angriffe sollen auf diese allgemeinen Defekt-/Pfadmechanismen gerichtet sein, nicht auf weitere kleinteilige Register.

Quellen: Fable [binäres Wörterbuch](https://github.com/Justus42/matmul-rank-n2m/blob/672051471e353b556f3060c4203c3a9ac469733b/erkundung/a10-a12/fable-beweisarchitektur.md), [Sechzehner-Satz](https://github.com/Justus42/matmul-rank-n2m/blob/672051471e353b556f3060c4203c3a9ac469733b/erkundung/moonshots/claude/fable-sechzehner-satz.md); eigene Berichte I (VC, Farbprojektortest, 109er), XV (GP★), XVI (NL,TK+) und XVII (Mischachsen-Gegenproben). Neue Herleitungen §§1–5, getrennt von übernommenen Zähl-/Transportereingängen. Prüfer Standardbibliothek Python3 mit POSIX-run.sh, Referenzausgabe ohne Zeiten und SHA256SUMS. Ende des Berichts.
