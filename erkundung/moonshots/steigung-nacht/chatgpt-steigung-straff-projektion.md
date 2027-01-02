Außerhalb der Stufen, ungeprüft, kein Status.

# Nachtangriff V: Straffe Projektionen und exakte duale Quadrathebungen

2.1.2027, Dot (OpenAI ChatGPT; genaue Modellversion nicht verlässlich verfügbar). Repo nur lesend, Referenz [1b40159cfdfad9308a8846a4c681a8365b2fa6b7](https://github.com/Justus42/matmul-rank-n2m/commit/1b40159cfdfad9308a8846a4c681a8365b2fa6b7). Anschluss an Nachtbericht IV. H=hergeleitet, N=nachgerechnet, Ü=übernommen, V=vermutet. Kein Lean, keine Statussetzung, Gegenlese offen.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **Projektordefekt ε**: die A-Auffaltung ist eine Identitätszerlegung mit einer globalen Fehlermatrix vom Rang ε=r+\|Ω\|−6m. | H/N | Jedes binäre Verfahren |
| **Dualer Normalenpreis:** 3u_B−dim(N U_B)≤ε; bei Straffheit sind die drei normalen Koeffizientenslots gemeinsam direkt. | H/N | Beliebige Breite und Ersparnis |
| **Quadratlift jeder dualen Relation bei Straffheit**; allgemein Verlust ≤2σ₁+ε Dimensionen, wobei σ₁ der Ω-Klassendefekt ist. | H/N | Binär; kein Punktdirektheitseingang |
| Bei Straffheit: **F_v = Kern exakt dreier normierter Endpunktmomente in U_B**, und der gemeinsame Schnitt über alle v ist Fables Λ. Bei punktdirekten Farbspannen gilt F_v=Λ für jede gültige v. | H/N | Unabhängige A⊗B-Produkte, insbesondere minimal |
| Gemeinsamer erster Rahmen: die konstanten Teile dieser drei Hamming-Relationen liegen im Residualraum der ersten Transporter; das ist eine neue feste Kopplung mit dem Zweitrahmen. | H | Beliebige Breite, auch im unstraffen Fall |
| Y-Rang-eins-Normalisierung: jedes straffe Verfahren lässt sich mit gleichen Ω-Linksfaktoren und -Rechtsfaktoren so neu darstellen, dass die Y-Rechtsfaktoren ebenfalls Rang eins haben. | H/N | Straff, unabhängige A⊗B-Produkte |
| Keine neue unbedingte Steigungszahl. | Grenze | Nachtwert bleibt 541341/110693, Gegenlese offen |

**Urteil zuerst.** Die Bedingung u_B=2k lässt sich noch nicht erzwingen. Es gibt jetzt aber eine exakte Beschreibung, warum die zweite Transportstufe kleiner sein kann: nicht mehr unbestimmte bewegte Räume, sondern drei rationale Endpunktmomente mit sieben bekannten Polstellen. Überdies ist der normale Dreifachrang des dualen Ω-Kerns im straffen Fall maximal. Diese Aussagen koppeln mehrere der bisherigen Teilmethoden und sind breitenunabhängig. Keine weitere riesige Aufzählung.

Korrektur zu Nachtbericht III §5: Die dort genannte Größe 8t/15 ist eine **Untergrenze** für den nichtrein erzeugten Relationsquotienten am neuen Rand (Gesamtrelationsdimension 23t/15, rein erzeugter Teil höchstens t), nicht dessen Obergrenze. Das Steigungszertifikat bleibt unverändert.

## 1. Notation und Eingänge [Ü]

Verwendet werden [Fables binäres Wörterbuch §§1–5](https://github.com/Justus42/matmul-rank-n2m/blob/1b40159cfdfad9308a8846a4c681a8365b2fa6b7/erkundung/a10-a12/fable-beweisarchitektur.md), insbesondere Pfadraum und Ω-Klassen, und Nachtbericht IV zur zweiten Frobenius-Stufe und Vier-Klassen-Brücke. Bezeichnungen wie dort: A_t=(p_t,q_t), p_t,q_t∈F₂³, n_t=p_t×q_t. Ω sind die linken Rang-zwei-Stellen, Y die übrigen. r=5m−k. Alle Faktoren seien nichtnull. U_B=ker Γ_B∩F^Ω, u_B=dim U_B (nicht mit dem ersten U aus Γ_C verwechseln).
N=span{n_i} bezeichnet die drei skalaren Normalenfunktionen.
R_t(p_t)=B_tᵀJe₀, R_t(q_t)=B_tᵀJe₁ (auf Ω); auf jeder Stelle schreiben wir die drei Pfadwerte (P_c,R_t(P_c)) für c=e₀,e₁,e₀+e₁. Die drei Farbspannen D_c werden von P_c⊗R_t(P_c) erzeugt, V₀=Σ D_c, E=F^{3×m}. L:F^Ω→E/V₀ ist Klassenabbildung, L(e_t)=[p_t R_t(q_t)ᵀ]=[q_t R_t(p_t)ᵀ]. Sie ist surjektiv (Fable W3); σ₁=dim ker L.

Wähle v mit v,v²,v⁴ unabhängig, a=v·p,b=v·q, w=v×v², D_v=v⁴·w, d=ab²+a²b=w·n. Auf Ω sind a,b,a+b,d nichtnull; auf Y sind a,b nicht zugleich null. Sei (w₀,w₁,w₂) die duale Spaltenbasis zu (v,v²,v⁴), also w₂=w/D_v. P_v=C*({Z:vᵀZ=0}), T_v={f:a²f,abf,b²f∈P_v}, F_v=d T_v⊆U_B mit dim F_v≥2k, nach Bericht IV. Dabei C* ist injektiv und bildet Zielmatrixscheiben auf Verfahrensrelationen ab. Die für die Misch-Umkehr verwendete Unabhängigkeit der A⊗B-Faktoren ist bei einem Minimalverfahren automatisch.

## 2. Die straffe Auffaltung ist eine Projektorzerlegung [H]

Ordne die drei äußeren A-Koordinaten und sämtliche B-Koordinaten auf die erste Seite einer quadratischen Auffaltung (6m Dimensionen). Die zweite Seite besteht aus innerem A-Index und C-Index, identifiziert durch die übliche Permutation mit dem Dualraum. Das Ziel ist die Identität I_{6m}.

Für Ω-Stelle t faktorisiere ihren Beitrag in U_t V_t mit U_t:F²→F^{6m}, Spalten p_t⊗B_t,q_t⊗B_t; V_t:F^{6m}→F², auf v'⊗B' gleich B' C_tᵀ v'. Dabei B' als 2×m-Matrix. Für Y mit A_t=P_t c_tᵀ besitzt U_t die einzige Spalte P_t⊗B_t und V_t(v'⊗B')=c_tᵀB'C_tᵀv'. (Frobeniusfreie lineare Identität; V_t hat zur jeweiligen Spaltenzahl passende Zeilen.) Sammle alle Blöcke in U,V. Dann UV=I_{6m}, und

    ε=r+|Ω|−6m≥0,
    E_flat=I_{r+|Ω|}−VU ist Projektor vom Rang ε.

Insbesondere bei ε=0 gilt V_t U_s=δ_ts I innerhalb der Blöcke. Für t∈Y,s∈Ω lautet der Offdiagonalblock c_tᵀ B_s C_tᵀ A_s (1×2). Im straffen Fall ist er null, sonst Teil EINER globalen Fehlermatrix mit Rang ε, nicht 42 ungekoppelter Fehler. Ebenso folgt bei Straffheit für Ω jedes B_t C_tᵀ A_t=I₂. Bei t,s∈Ω auf derselben Normalengerade sind daher alle 2|Ω_p| rechten Zeilen zusammen unabhängig, indem man mit C_tᵀA_t multipliziert.

**Dualer Normalenpreis.** Die Summe der Ω-Bildräume L_t⊗B_t hat Dimension

    2|Ω| − dim{z∈U_B³:Σ n_i z_i=0}
    =2|Ω|−3u_B+dim N U_B.

Denn jede Relation der Bildräume hat äußere Komponenten in U_B, und ihre Koeffiziente an Stelle t muss in L_t=n_t^⊥ liegen. Die übrigen |Y| Beiträge haben Rang eins. Die Auffaltungsidentität liefert daher

    **3u_B−dim N U_B≤ε.**                  (F)

In straffer Lage also dim N U_B=3u_B und insbesondere 3u_B≤|Ω|. Auch außerhalb der Straffheit gilt 3u_B≤|Ω|+ε. Dieser Preis stammt unmittelbar aus einer einzigen Auffaltung und braucht keine Transporter- oder Minimalitätsannahme.

## 3. Quadratlift und linearer Lift des dualen Kerns [H]

Bericht IV (V4) liefert für jedes u∈U_B die Klassenidentitäten

    L((a²/d)u)=[N_a],   N_a=w₂ (Σ_Ω d_t u_t R_t(p_t))ᵀ,
    L((b²/d)u)=[N_b],   N_b=w₂ (Σ_Ω d_t u_t R_t(q_t))ᵀ.

Damit liegen N_a,N_b im gleichen äußeren Schnitt w₂⊗F^m. Da C* N eine echte Verfahrensrelation ist, gilt L((C* N)|Ω)=[N]. Folglich misst jede der zwei Ω-Abweichungen von a²u/d,b²u/d eine Abbildung in ker L, Rang höchstens σ₁. Ihre gemeinsame Nullfläche kostet höchstens 2σ₁.

### 3.1 Y-Verträglichkeit kostet höchstens ε

Schreibe X_a=C* N_a, X_b=C* N_b. An Y-Stelle t mit A_t=P_t c_tᵀ soll X_a:X_b=c_{t,0}:c_{t,1} gelten, denn a_t,b_t haben diese binäre Richtung. Die Fehlerspalte ist

    c_{t,1} X_a(t)+c_{t,0} X_b(t)
    =Σ_{s∈Ω} d_s u_s c_tᵀ B_s C_tᵀ w₂.

Zerlege die Zeile r_{ts}=c_tᵀ B_s C_tᵀ als z_s n_sᵀ+f_s vᵀ+g_s v²ᵀ (für jedes t separat). Die drei Zeilen sind unabhängig, weil d_s≠0. Schreibe E_{ts,0},E_{ts,1} für die beiden Einträge des Offdiagonalblocks E_flat[t,s] (Vorzeichen in char2 irrelevant). Dann

    f_s=(b_s² E_{ts,0}+a_s² E_{ts,1})/d_s,
    g_s=(b_s E_{ts,0}+a_s E_{ts,1})/d_s.

Aus ∑ u_s B_s=0 folgt ∑ u_s r_{ts}=0. Kontraktion mit w²=v²×v⁴, w²·v=D_v, w²·v²=0, ergibt

    Σ d_s² u_s z_s=D_v Σ u_s f_s.

Hier ist w²·n_s=d_s² wegen binärem n_s. Da r_{ts}w₂=z_s d_s/D_v, ist daher die gesamte Y-Fehlerspalte gleich dem Y-Block von E_flat angewendet auf den Ω-Koeffizientenvektor (b²u/d,a²u/d). Ihr Rang ist höchstens ε.

**Satz QL.** Es gibt einen kanonischen Unterraum U_B^sq⊆U_B, definiert durch Nullheit der zwei Ω-Abweichungen und dieser Y-Abweichung, mit

    dim U_B^sq≥u_B−2σ₁−ε.

Für jedes u in diesem Raum gibt es eindeutig f (auf Ω f=u/d) mit a²f=C* N_a, b²f=C* N_b. Auf Y wird f durch die nichtnullige Quadratkoordinate eindeutig bestimmt. Beide Quadratkomponenten liegen in C*(w₂⊗F^m). Bei ε=0 ist auch σ₁=0 (Fables Zählung oder separate Pfadgleichheit), also **jede** duale Ω-Relation besitzt den Quadrat-Lift. Noch nicht automatisch den gemischten ab-Lift.

Die zwei Quadratslots sind gemeinsam direkt auch für diesen vergrößerten Raum: relation a²f_1=b²f_2 mit a²b² multiplizieren, über v⁴ dekodieren, verschiedene innere Zeilen, dann f_1=f_2=0 (wie Nacht IV). Daraus u_B≤m/2+2σ₁+ε; allein keine hinreichende Schranke.

### 3.2 Zusätzlich zwei lineare Slots (zyklischer F₈-Rahmen)

Wähle v in F₈ mit drei binär unabhängigen Koordinaten. Dann v⁸=v. Für rank-zwei A ist die Menge {0,a,b,a+b} ein binärer 2D-Unterraum von F₈. Ansatz

    X⁴+gX²+dX=0 auf dieser Menge, g=a²+ab+b²,

durch deren vier Wurzeln. Zweimaliges Quadrieren bzw. X⁸=X und unabhängige a,b ergibt g³+d²=0,g²d=1, daher gd=d⁴. Die vorherige Vier-Klassen-Brücke liefert zwei weitere Kandidaten N'_a=w₂(Σ g u R(p))ᵀ,N'_b analog, mit Ω-Abweichungen vom a/d,b/d-Lift jeweils Rang ≤σ₁. Die Y-Abweichung ist jetzt (sum g_s d_s u_s z_s/D_v). Kontrahiere die vorangegangene Nullsummengleichung mit w⁴=v⁴×v⁸ (orthogonal zu v; Paarung mit v² gleich D_v). Dadurch erhält man die Y-Abweichung =Σ u_s g_s(ts), wobei g_s(ts) der Zeilenkoeffizient aus §3.1 ist, NICHT der skalare Linepolynomkoeffizient. Wieder ein Block derselben Fehlermatrix E_flat, Rang≤ε.

Also bestehen auf einem Raum der Kodimension ≤4σ₁+2ε gleichzeitig ein Quadrat- und ein linearer Lift in C*(w₂⊗F^m), mit f=f' auf Ω (auf Y möglicherweise verschieden). Bei Straffheit gelten beide auf ganz U_B. Die gemeinsame Direktivität aller vier Slots ist hier NICHT behauptet.

## 4. Der genaue gemischte Rest: sieben Endpunktpole [H]

Sei u∈U_B^sq und f sein Quadrat-Lift. Definiere die drei Endpunktmomente

    M_c(v,u)=Σ_{t∈Ω} (u_t/(v·P_{t,c})) P_{t,c} R_t(P_{t,c})ᵀ.

Dann gilt (A⊗B unabhängig)

    **d T_v = {u∈U_B^sq: M_1(v,u)=M_2(v,u)=M_3(v,u)=0}.**  (EM)

Beweis: Für z=abf und Farbe p stimmt auf Y der Pfadbeitrag von z mit dem von b²f überein: falls p=0, beide null; sonst entweder b=0 (beide null) oder a=b (gleich). Auf Ω ist z+b²f=b(a+b)f=u/a. Daher ist der p-Pfadwert von z genau M_1. Symmetrisch liefert q die Differenz zu a²f, also M_2. Für p+q ist der Y-Beitrag von z null, da a,b nur bei p=q beide nichtnull sind, dann p+q=0. Auf Ω z=u/(a+b), also M_3. Folglich ist z eine Verfahrensrelation genau dann, wenn die drei Momente null sind. Wegen Unabhängigkeit der A⊗B-Faktoren ist der relationale Kern genau C* E, also z=C* N_z. Ferner Γ_B(a z)=Γ_B(b(a² f))=0 und Γ_B(b z)=Γ_B(a(b² f))=0, da N_a,N_b den v-Schnitt annihilieren. Brent erzwingt vᵀN_z=0, also z∈P_v. Die Umkehr folgt aus dem vorherigen zweiten Quadrat-Satz und der Eindeutigkeit: für f∈T_v sind N_a,N_b durch Γ_B(d² f)=D_v(e₀ y_bᵀ+e₁ y_aᵀ) genau die oben aus u=d f rekonstruierten Kandidaten. Damit u∈U_B^sq. Das ist eine exakte Beschreibung, kein hinreichender bloßer Relaxationsfilter.

Für straffes Verfahren ist in (EM) U_B^sq=U_B. Schreibe

    w_{P,c}(u)=Σ_{t:P_{t,c}=P} u_t R_t(P).

Dann M_c(v,u)=Σ_{P≠0} P w_{P,c}(u)ᵀ/(v·P). Der gemeinsame Kern über alle zulässigen v ist genau Fables Λ (alle w_{P,c}=0), da die sieben rationalen linearen Kehrwerte unterschiedliche Polhyperflächen haben: multipliziere mit deren Produkt und setze v an einem generischen Punkt jeweils einer einzelnen Hyperfläche, an dem die anderen nicht verschwinden. Für punktdirekte Farbspannräume ist der Kern schon für jedes einzelne zulässige v genau Λ, also dimΛ=s_v≥2k. Auch wenn die Punkte nicht direkt sind, besteht die Unverträglichkeit der Rahmen nun aus einem exakt definierten rationalen Pencilsystem.

## 5. Koppelung der Endpunktmomente an den ersten H-Raum [H]

Für u∈F_v gilt je Farbe nach Fanos Hamming-Lemma

    w_{P,c}(u)/(v·P) = x_{0,c}+X_c P.

Hier ist X_c:F³→F^m linear, die Konstante ist x_{0,c}. Sei h∈H_common (wie Bericht IV; G_h B_tᵀJ=A_t h_t auf Ω). Dann ist G_h angewendet auf den linken Ausdruck parallel zu P (weil jede beteiligte rechte Farbrichtung auf P h_t abgebildet wird). Also ist die affine Abbildung G_h x_{0,c}+G_h X_c P an allen sieben binären Punkten parallel zu P. Eine solche affine Abbildung ist eine Skalarmultiplikation ohne konstanten Anteil: an drei Basisvektoren schreibt man M e_i=z+λ_i e_i, an e_i+e_j erzwingt die dritte Koordinate z_k=0, dann λ_i=λ_j. Folglich

    G_h x_{0,c}=0,   G_h X_c=λ_c(h) I₃.

Die Konstanten liegen somit im Residualraum Z_H=∩_h ker G_h. Außerdem Σ_{t:P_c=P}h_t u_t = λ_c(h)(v·P). Die zweite Frobenius-Stufe annihiliert also H_common selbst, und der Normalen-Paarungsrang aus Bericht IV wird nochmals als λ_1+λ_2+λ_3 identifiziert (aus n_i=P_{1,j}P_{1,k}+P_{2,j}P_{2,k}+P_{3,j}P_{3,k} und den Fano-Kubikmomenten). Die neuen λ_c müssen jedoch nicht null sein.

**Ein weiterer linearer Dichtepreis.** Für eine minimale Gegenbreite zur Steigung α<5 gilt nach Fables Einsetzlemma, für jedes U′⊆X (Dimension j), Σ dim(D_c∩(F³⊗U′))≤(α−3)j+ε; bei straff ε=0 mit strikter Schranke für j>0. Denn die Pfadspanne V⊆∏D_c hat dort Kodimension ε−σ₃≤ε. Für einen Raum linearer Hamming-Relationen (x₀=0) einer Farbe, dessen Koeffizienten den Raum U′ erzeugen, hat D_c∩(F³⊗U′) mindestens 2j Dimensionen. Beweis: schreibe die Relationen als Φ:F³⊗E′→U′ mit Kern K, dimE′=b. Die sieben P⊗P spannen den 6-dimensionalen Raum symmetrischer Matrizen. Die entsprechende Auswertung hat Bildrang ≥6b−2 dimK=2j: im Kern liegen symmetrische Matrizen mit allen Zeilen in K, dessen nach E′-Koordinate gefilterte führende Zeilenräume der Ränge r_i≤3 höchstens r_i(r_i+1)/2≤2r_i symmetrische Koeffizientenmatrizen pro Slot zulassen. Das Argument setzt keine Punktdirektheit voraus.

Daraus j≤ε/(5−α). Insbesondere im straffen minimalen Gegenbeispiel verschwindet jeder lineare Hamming-Relationsraum. Somit ist die Konstantenabbildung auf dem bewegten Teil F_v/Λ injektiv in Z_H³, also dimF_v−dimΛ≤3 dim Z_H. Falls der gemeinsame G-Zeilenspann alles X erzeugt, gilt F_v=Λ. Das ist eine neue Verbindung zum ersten Rahmen; um den tatsächlichen Rand zu schließen, ist die verbleibende Restdimension Z_H wesentlich.

## 6. Kleine zusätzliche Normalisierung [H/N]

Straffe Verfahren (A⊗B unabhängig) können dieselben Ω-Termfaktoren behalten und trotzdem Y-Rechtsfaktoren vom Rang eins bekommen. Für jede Y-Klasse c ist ihre Pfadbasis eine Basis von D_{c'}×D_{c''} (Fable T4). Spalte jeden Y-Pfadwert in seine zwei reinen Komponenten; diese sind durch rank-one B-Faktoren mit unverändertem linken P cᵀ realisierbar, denn die beiden Farbabbildungen BᵀJv_{c'},BᵀJv_{c''} sind unabhängig. Wähle eine Basis aus den reinen Werten. Die Anzahl bleibt gleich. Die neuen Produkte sind unabhängig: bei Nullkombination sind die Ω-Koeffizienten durch die Klassenbasis null; die verbleibende Y-Pfadrelation hat gleiche Beiträge d_i∈D_i in den jeweils zwei Y-Klassen. Der gemischte Wert Σ ℓ₁ρ₂ᵀ ist d₁+d₂+d₃ (Y₁ liefert 0, Y₂ d₁+d₃, Y₃ d₂); wegen D₁⊕D₂⊕D₃=V₀ verschwinden alle d_i. Die Y-Pfadbasen geben dann alle Koeffizienten null. Ihre volle Pfadprojektion ist V, also hat der Kern im neuen Produktspann Dimension3m und ist genau der Zielscheibenraum. Daraus kann man die Ausgaben linear neu bestimmen. Der Prüfer normalize.py macht dies vollständig beim 79er, mit Brent-Check aller Koeffizienten. Jetzt sind beide Auffaltungen straff.

## 7. Prüfbefunde und Grenze [N/V]

| Verfahren | ε | u_B | dim N U_B | σ₁ | Quadrat-Lift dim | gemischter Kern dim |
|---|---:|---:|---:|---:|---:|---:|
| 79er, minimal | 0 | 2 | 6 | 0 | 2 | 2 |
| 121er, künstlich | 58 | 9 | 24 | 33 | 0 | 0 |
| 81er, aufgedoppelt | 4 | 4 | 8 | 2 | 2 | 2 |
| 86er, Nullsummengadget (Bericht IV) | 14 | 6 | 13 | 8 | 1 | 1 |

flat_check.py prüft UV=I, rank E_flat=ε, tatsächliche Rangformel der Ω-Bildräume, die exakt durch E_flat ausgedrückten Y-Abweichungen beider Lifte, Ω-Abweichungen, Quadrat-Lift und gemischten Test. Der Mischtest-Umkehr wird nur bei unabhängigen A⊗B-Faktoren behauptet. normalize.py und compare_negative.py sind zwei weitere Prüfprogramme. Letzteres prüft explizit einen 2-kanaligen Arrangementszeugen mit normalem Rang6, A-Rang5, obwohl alle nichtnulligen skalaren Träger A-Rang≥3 haben. Eine nur skalare Mindestträgerrangbedingung hebt sich somit nicht zu einer generellen 3u_B-Abschätzung. Der Zeuge ist kein Brent-Verfahren.

Bei der alten Arithmetikecke aus Bericht III ergibt der neue Normalenpreis u_B≤(|Ω|+ε)/3≤(125865+3048)/3=42971; ZR erzwingt u_B≥30624. Die neue notwendige Spanne ist also etwa [2,526k,3,544k], noch nicht widersprüchlich. Um V4 aus Bericht IV zur Körpertrennung zu bringen, wäre weiterhin eine Ranguntergrenze der vier Multiplikatoren beziehungsweise eine tatsächliche Konzentration des normierten Endpunktpencils nötig. Die neuen Lifte zeigen genau, an welchem gemischten Moment sie hängen.

**Nächster sinnvoller Hebel:** die Fehlerrangmatrix E_flat gemeinsam mit C- und B-Defekten betrachten; bei straff den normierten Endpunktpencil als eigenständige 7-Pole-Geometrie behandeln. Insbesondere könnte eine quantitative Verallgemeinerung des letzten Dichtepreises auf affine statt lineare Hamming-Relationen relevant sein. Keine neue unbedingte Steigung aus diesem Bericht.
