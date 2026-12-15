Außerhalb der Stufen, ungeprüft, kein Status.

# ⟨5,2,5⟩ bei Länge 38: Kegelschnittbarriere für konstante Produktdualräume

## 0. Ergebnis zuerst

**hergeleitet.** Zwei der acht V-Profile fallen vollständig: **76 und 79**. Von den drei voll gesättigten V-Profilen bleibt allein **82**. Bei 75 und 78 fällt zusätzlich der Zweig Δ=0; bei 75 fällt nun auch der von Opus zu Recht offengehaltene stabile Zweig Δ=γ=1. Der wesentliche neue Schluss ist nicht eine Verschärfung der Zahlen in (STR5), sondern deren Anwendung auf den Annullator der zweidimensionalen linken Pencilebene eines aktiven Originalprodukts: Jeder konstante Raum, der sämtliche Originalproduktzeilen enthält, hat im vollen 5×5-Raum Dimension mindestens **13**. Das gilt auch für eine bloße konstante Hülle. Im Gleichheitsfall entstehen dreidimensionale Kegelschnitte als exakte Restriktionskerne.

**hergeleitet.** Vollständiger Rest *der hier benutzten Filter* (alle ρ=5, δ=0, D=0). υ=12+l−h, Δ+η₁+η₂=υ. Die Angabe `0–2` bei γ meint sämtliche ganzen Werte im Intervall. c=dim(P:A)−5. Die Zeilen für l=8 benutzen η₂=0, da dann P=𝒦 ist.

| ID | l | h | υ | Δ | γ | (η₁,η₂) | notwendige c-Grenze |
|---:|---:|---:|---:|---:|:---|:---|:---|
| 71 | 5 | 15 | 2 | 2 | 0–2 | (0,0) | c=0 |
| 75 | 6 | 17 | 1 | 1 | 0 | (0,0) | c=0 |
| 78 | 7 | 18 | 1 | 1 | 0–1 | (0,0) | c=0 |
| 80 | 8 | 18 | 2 | 0 | 0 | (2,0) | 0≤c≤2 |
| 80 | 8 | 18 | 2 | 1 | 0–1 | (1,0) | 0≤c≤1 |
| 80 | 8 | 18 | 2 | 2 | 0–2 | (0,0) | c=0 |
| 81 | 8 | 19 | 1 | 0 | 0 | (1,0) | 0≤c≤2 |
| 81 | 8 | 19 | 1 | 1 | 0–1 | (0,0) | 0≤c≤1 |
| 82 | 8 | 20 | 0 | 0 | 0 | (0,0) | 0≤c≤2; bei κ=2 sogar c=0 |

**hergeleitet.** Hier ist κ der generische Rang des Sterns modulo dem Bild des ersten Sterns (Definition §3.1), nicht eine Koszulkorangzahl. Für 75 und 78 muss R_z nichtkonstant sein. Bei 78, Δ=γ=1 ist der linke konstante Träger der Ausnahmefaser genau zweidimensional, und die konstante Dreierscheibe hat Produktdualrang 10. Bei 75, Δ=1, γ=0 hat die kleinste konstante Hülle exakt Dimension 13. Für alle drei verbleibenden Δ=0-Zweige (80, 81, 82) gilt die scharfe Punktklassenstruktur in §2.4: genau 26 statisch getragene Koordinaten und genau zwölf aktive Originalprodukte, deren gemischte Koeffizienten eine Quotientenbasis bilden. Die zwölf aktiven linken Pencilebenen sind paarweise verschieden, ebenso ihre rechten Ebenen.

**hergeleitet.** Von 23 alten numerischen Zuständen (ID, Δ, γ, η₁, η₂), nach der Kapazität η₂≤5(8−l) und der Opus-Reparatur gezählt, verbleiben 16. Das ist keine Klassifikation von Verfahren. Bei den übrigen elf T-Profilen des Vorberichts nehme ich keine Änderung der Liste vor; zusammen verbleiben damit 17 der vorher 19 Profile.

**offen.** R_K(⟨5,2,5⟩)≥39 ist weiterhin nicht bewiesen. Die Konduktorkette mit Kodimension eins wird nicht generell erzwungen; bei mehreren Restzweigen ist sogar c=0 zwingend. Für 82 und die anderen l=8-Zweige gelingt trotz der neuen Gleichheitsstruktur noch kein Widerspruch. Kein Lean-Lauf, keine Verfahrenssuche, kein Statuswechsel.

## 1. Lesestand und Beweiseingänge

**übernommen (Quelle: GitHub, main).** Fixierter erster Stand auf der First-Parent-Kette von main, der die Auftragsdatei enthält: [`6afa6232407f3c1beb994bc99585c3f8e3266bd0`](https://github.com/Justus42/matmul-rank-n2m/commit/6afa6232407f3c1beb994bc99585c3f8e3266bd0), Merge #1287. Der eigentliche Neuanlage-Commit auf dem eingemergten Zweig ist `5cfd93dd63a8c748f8bc215578b46e5d948f163e`. Der erste Elterncommit `0d2dd865de56f28b658e868192b0522d9ca81d07` ist Merge #1286 der Gegenlesung. Ich benutze den Merge-Stand, damit Auftrag und Gegenlesung gemeinsam vorliegen. Abruf 15.12.2026, ausschließlich lesend.

**übernommen (Quelle: Repo, am genannten Merge-Stand).** [Auftrag](https://github.com/Justus42/matmul-rank-n2m/blob/6afa6232407f3c1beb994bc99585c3f8e3266bd0/erkundung/n2n/auftrag-chatgpt-525-rest-v.md); [525-Werkzeuge](https://github.com/Justus42/matmul-rank-n2m/blob/6afa6232407f3c1beb994bc99585c3f8e3266bd0/erkundung/n2n/chatgpt-525-werkzeuge.md), insbesondere §§0–5; [Opus-Gegenlesung](https://github.com/Justus42/matmul-rank-n2m/blob/6afa6232407f3c1beb994bc99585c3f8e3266bd0/erkundung/n2n/opus-gegenlesung-525-werkzeuge.md), insbesondere §§1, 2.4, 3, 4; [4210-gesättigt](https://github.com/Justus42/matmul-rank-n2m/blob/6afa6232407f3c1beb994bc99585c3f8e3266bd0/erkundung/n2n/chatgpt-4210-gesaettigt.md); [4210-Schlupf null](https://github.com/Justus42/matmul-rank-n2m/blob/6afa6232407f3c1beb994bc99585c3f8e3266bd0/erkundung/n2n/chatgpt-4210-laenge63-schlupf0.md), §2 (KNF/K9); [4210-Länge 63](https://github.com/Justus42/matmul-rank-n2m/blob/6afa6232407f3c1beb994bc99585c3f8e3266bd0/erkundung/n2n/chatgpt-4210-laenge63.md), §§3.2–3.4; [525-Sternprofile](https://github.com/Justus42/matmul-rank-n2m/blob/6afa6232407f3c1beb994bc99585c3f8e3266bd0/erkundung/n2n/chatgpt-525-r38-sternprofile.md), §§1–2. Die alten Ausschlüsse und die von Opus geprüften Wurzel- und Punktklassenlemmata werden als Eingänge übernommen. Die externe Literatur wird hier nicht neu geprüft.

**übernommen (Quelle: 525-Werkzeuge §§1–3).** Erweiterung des Konstantenkörpers zum algebraisch abgeschlossenen k, F=k(z), X=Y=F⁵ mit konstanten Basen. Ursprüngliche Zeilen a_t(z)=A_t+z C_t, b_t(z)=B_t+z J_t, konstanter Ausgabekanal W:F³⁸→X⊗Y. Die Brent-Identitäten lauten W(ab)=W(ȧḃ)=0, W(ȧb)=I, W(aḃ)=−I; insbesondere W(CB)=I. Keine Division durch 2. (SN): die Produktabbildung auf nichtnullen einfachen Tensoren verschwindet nicht. Mit generischem Anker x₀, invertierbarem u=a(x₀), q_x=a(x)/u, A=q_X, B=b(Y), P=AB, Ŵ=W diag(u), 𝒦=ker Ŵ, gilt dim A=dim B=5, 1∈A, dim 𝒦=13, dim P=5+l, λ=8−l. L=P/B, f_i(y)=q_{x_i}b(y) mod B, i=1,…,4. Der erste Stern f₁ ist bei sämtlichen V-Profilen injektiv. H: Y⁶→L⁴ ist die alternierende Koszulaugmentation aus (H4), Rang h.

**übernommen (Quelle: 525-Werkzeuge §§2.1, 3.3–3.4; Gegenlesung §2.4).** R_z=span_F{a_t(z)⊗b_t(z)} ist intrinsisch und hat Dimension 5+l. H^∨=row(MŴ)≃R_z, D^∨=(A𝒦)^⊥, D^∨⊂AD^∨⊂H^∨, Δ=dim H^∨−dim D^∨, γ=dim AD^∨−dim D^∨. Die Defekte η₁,η₂ sind die Koränge der beiden Multiplikationspräsentationen, mit Δ+η₁+η₂=12+l−h. Bei Δ=0 ist H^∨ unter A stabil und R_z konstant. Bei Δ=γ=1 und l=6 ist bisher nur der nichtstabile Fall von H^∨ ausgeschlossen; genau diese von Opus reparierte Version ist der alte Eingang.

## 2. Ansatz I: Aktiver Kegelschnitt in einem konstanten Raum

### 2.1 Konstante Zweier- und Dreierscheiben, auch für Hüllen

**übernommen (Quelle: 525-Werkzeuge §3.1, Opus §§1.1–1.5).** Sei V eine konstante linke Scheibe, p=dim V≥2, und R' ein beliebiger konstanter Raum in (V⊗Y)*, der die eingeschränkten ursprünglichen Produktzeilen enthält. R' darf größer sein als deren rationaler Spann. l'=dim R'−5. Schreibe ℒ'=(R')^⊥. Dann spannen die Klassen g_t=C_t|_V⊗B_t mod R' den Quotienten (V⊗Y)*/R', nach W(CB)=I. Aktiv heißt g_t≠0. Aktive Indizes haben beide Pencils projektiv bewegt. Für generischen konstanten v∈V ergeben die Wurzelauswertungen p_t⊗d_t∈R'∩(v^⊥⊗Y*) mit d=dim span{d_t}, r₀=dim span{p_t⊗d_t}:

$$5(p-1)-l'=pd-\dim(R'\cap(V^*\otimes D_*')),\quad r_0\ge d,\quad r_0\le l',\quad d\le5.$$

**übernommen (Quelle: dieselbe, ROOT+, STR5).** Falls dim ℒ'>d, ist r₀≥d+1. Für p≥3 und dim ℒ'>0 gilt 5(p−1)−l'<(p−1)d. Die Dimension des Wurzelraums wird auf einer generischen Ankerwahl gemessen; (SN) garantiert, dass R' auf v⊗Y surjiziert, weshalb dim(R'∩(v^⊥⊗Y*))=l'. Für den Einsatz auf einer Hülle genügt, dass ihr Annullator im echten Produktkern liegt. Es wird keine neue Zerlegung aus einer Hülle konstruiert.

**hergeleitet.** Für p=2 gilt stets dim R'≥8: andernfalls l'≤2 und 5−l'≥3, während ROOT5 und r₀≥d die Schranke 5−l'≤d≤r₀≤l'≤2 liefern. Für p=3 gilt stets dim R'≥10: andernfalls l'≤4 und dim ℒ'=10−l'≥6. STR5 gibt d≥4, ROOT+ dann r₀≥5, gegen r₀≤l'≤4. Dies ist der Rangteil von Z3-525, jetzt ausdrücklich auch für beliebige konstante Oberräume. Zusammen:

$$\boxed{p=2:\ \dim R'\ge8;\qquad p=3:\ \dim R'\ge10.}\tag{C23}$$

### 2.2 Die neue Kegelschnittbarriere

**hergeleitet.** Sei jetzt p=4 oder 5 und R' ein konstanter Oberraum wie oben. Wenn R' schon der ganze Dualraum ist, ist die folgende Behauptung trivial. Andernfalls existiert wegen der Quotientenspannung durch g_t ein aktiver Index t. Setze S=span_k(A_t|_V,C_t|_V)⊂V_k*, T=span_k(B_t,J_t)⊂Y_k*. Beide haben Dimension zwei. Da R' konstant ist, enthält er die drei Koeffizienten des ursprünglichen polynomialen Produkts:

$$U_t=\operatorname{span}_k\{A_t|_V\otimes B_t,\ A_t|_V\otimes J_t+C_t|_V\otimes B_t,\ C_t|_V\otimes J_t\}\subset R'\cap(S\otimes Y^*).$$

**hergeleitet.** Diese drei Tensoren sind linear unabhängig, auch in Charakteristik zwei: in den jeweiligen Zweierbasen liegen sie auf den beiden verschiedenen Diagonalkoordinaten und der Summe der beiden anderen Koordinaten. Also dim U_t=3. Wähle die konstante Scheibe Z=S^⊥⊂V, Dimension p−2. Die Restriktion R'|_{Z⊗Y} ist ein konstanter Oberraum aller dort eingeschränkten Originalprodukte. Ihr Kern enthält U_t. Nach (C23) gilt folglich für p=4 beziehungsweise p=5:

$$\boxed{p=4:\ \dim R'\ge 8+3=11;\qquad p=5:\ \dim R'\ge 10+3=13.}\tag{CONE}
$$

**hergeleitet.** Hier wird STR5 nicht auf eine durch z variierende Scheibe angewendet. S wird aus den konstanten Koeffizienten *eines Originalpencils* gebildet. Auch werden die drei Koeffizienten nicht bloß im rationalen R_z vorausgesetzt: ihre Zugehörigkeit folgt genau aus der Konstanz des verwendeten R'. Der Beweis gilt somit auf einer konstanten Hülle, jedoch nicht auf einem beliebigen nichtkonstanten R_z. Die Wurzelargumente auf Z dürfen andere aktive Indizes benutzen; deren Existenz folgt erneut aus W(CB)=I auf der eingeschränkten Syzygie.

**hergeleitet.** Bei p=5, dim R'=13, ist für *jeden* aktiven Index t die Kerninklusion exakt. Mit S_t,T_t wie oben:

$$R'\cap(S_t\otimes Y^*)=U_t,\quad \dim R'|_{S_t^\perp\otimes Y}=10.\tag{CONE=}
$$

**hergeleitet.** Vertauschung der linken und rechten Rollen liefert ebenso R'∩(X*⊗T_t)=U_t und Rang 10 auf der rechten Dreierscheibe. Der vertauschte gemischte Koeffizient ist durch W(AJ)=−I abgesichert; das Vorzeichen ändert die Quotientenspannung nicht. (CONE=) impliziert also insbesondere, dass jeder in R' links auf S_t getragene Tensor auch rechts auf T_t getragen ist. Das ist eine exakte Schnittbedingung, keine Behauptung, alle aktiven S_t oder T_t seien gleich.

### 2.3 Anwendung auf die V-Zweige

**hergeleitet.** Bei Δ=0 ist R_z konstant, deshalb l+5≥13, also l≥8. Damit fallen die IDs 76 und 79 vollständig; bei 75 und 78 fällt Δ=0. Weiter: Bei 75, Δ=γ=1 kann H^∨ nicht stabil sein, da dann R_z konstant mit Dimension 11 wäre. Der nichtstabile Fall fällt bereits durch die reparierte G5-Aussage der Opus-Gegenlesung §2.4. Somit verbleibt bei 75 ausschließlich Δ=1, γ=0. Diese Reparatur ist jetzt geschlossen, ohne die von Opus beanstandete unzulässige Abkürzung.

**hergeleitet.** Im verbleibenden Zweig 75 ist D^∨ stabil. Der konstante gemeinsame Anteil R^c hat nach §3.4 des Vorberichts Dimension 10 und eine Originalproduktzeile r_t(z) ergänzt ihn zu R_z. Ihre drei Koeffizienten erzeugen zusammen mit R^c die kleinste konstante Hülle R^+. Daher dim R^+≤13; nach (CONE) besteht Gleichheit. Alle drei Koeffizienten sind unabhängig modulo R^c, also haben beide Pencils dieser Ergänzungszeile Rang zwei. Für diese Zeile ist ihr dreidimensionaler Koeffizientenraum ein Komplement zu R^c in R^+. Auf dem Annullator ihres linken Pencils hat R^+ Rang 10 und die Restriktion von R^c ist injektiv. Ich folgere daraus nicht, dass die Ergänzungszeile relativ zu R^+ aktiv sein muss (ihr gemischter Koeffizient könnte in R^+ liegen).

**hergeleitet.** Bei 78, Δ=γ=1, kann H^∨ ebenfalls nicht stabil sein. Die Ausnahmefaser aus §3.4 des Vorberichts hat einen konstanten linken Träger S von Dimension höchstens zwei; ihr Funktionalanteil hat Dimension mindestens zwei und verschwindet auf S^⊥. Ist dim S=1, so ist S^⊥ eine konstante Viererscheibe. Deren Produktdualrang ist höchstens dim R_z−2=10, gegen (CONE) für p=4. Also dim S=2. Die konstante Dreierscheibe hat Rang mindestens 10 nach (C23), höchstens 10 durch denselben Zweidimensionenverlust. Somit ist dieser Zweig an der exakten Restriktionsdimension 10 und einem zweidimensionalen Ausnahmeanteil angekommen. Auch bei 71, Δ=γ=2, liefert das übernommene SHELL5 eine konstante Dreierscheibe mit Rang genau 10; eine konstante Viererscheibe wäre wegen dim R_z=10 und (CONE) unmöglich. Dies liefert dort keinen vollständigen Ausschluss.

### 2.4 Gleichheitsstruktur im verbleibenden stabilen Fall l=8

**hergeleitet.** Es sei Δ=0, l=8; das umfasst 80/81/82 in ihrem jeweiligen Nullspaltzweig, auch wenn ein Multiplikationsdefekt vorliegt. Es gilt R_z=R^c mit Dimension 13, H^∨ ist A-stabil und zerfällt in Punktklassensummanden H_I^∨. Betrachte nur Klassen mit d_I=dim H_I^∨>0. Sie sind nach dem übernommenen Punktklassenlemma statisch links. Die zugehörigen R_I⊂R_z sind von der Form p_I⊗D_I' mit dim D_I'=d_I, wobei p_I eine feste linke Form ist; das folgt direkt aus (F5) auf der Klasse. Es gilt R_z=⊕_I R_I und Σ_I d_I=13.

**hergeleitet.** Auf einer solchen Klasse I ist der Rang der Projektion B|_I mindestens d_I: in (F5) ist c_x(t) für t∈I ein skalares Vielfaches von p_I(x), daher liegen die rechten Faktoren der zu H_I^∨ gehörigen Funktionale im Spann der b_t(z) der Klasse. Weil H_I^∨⊥B|_I, folgt |I|≥d_I+dim B|_I≥2d_I. Somit liegen mindestens 26 Koordinaten auf diesen statischen Klassen. Auf statischen linken Klassen ist jedes g_t=C_t⊗B_t mod R_z null, wie im Wurzelbeweis. Die g_t aller aktiven Indizes spannen den 12-dimensionalen Quotienten (X⊗Y)*/R_z, also gibt es mindestens zwölf aktive Indizes außerhalb der genannten Klassen. Mit r=38 ist beides exakt:

$$\boxed{|I|=2d_I,\quad \dim B|_I=d_I,\quad \sum_I |I|=26,\quad \#\{t:g_t\ne0\}=12.}\tag{STATIC38}
$$

**hergeleitet.** Es gibt keine übrige Koordinate: die zwölf aktiven Klassen g_t bilden eine Basis des Quotienten. Die rechten Zeilen auf Klasse I liegen in D_I' (über F), denn deren Spann hat exakt Dimension d_I und enthält D_I'. Ferner besitzt jeder aktive Index eine andere linke Pencilebene: hätten t,s dieselbe Ebene S, wäre nach (CONE=) U_t=U_s. Aus dieser Gleichheit folgt auch T_t=T_s, indem man die rechten Kontraktionen von U_t aufspannt. Damit lägen g_t,g_s beide im höchstens eindimensionalen Bild von S⊗T_t modulo R_z (Dimension vier minus drei), gegen die Basis-Eigenschaft. Rechts gilt dasselbe. Außerdem gilt für zwei verschiedene statische Punktklassen d_I+d_J≤3, indem man die konstante Dreierscheibe annihilierend zu ihren beiden linken Punktformen nimmt und (C23) auf die Restriktion anwendet. Es gibt mindestens zwei solcher Klassen (jede d_I≤5 und ihre Summe ist 13), daher d_I≤2 und höchstens eine Klasse mit d_I=2. Es bleiben entweder 13 Klassen der Dimension eins oder zwölf Klassen, davon eine der Dimension zwei. Dies sind starke zusätzliche notwendige Bedingungen für 82 sowie die Δ=0-Zweige von 80/81.

### 2.5 KNF/K9: Reichweite und der verbleibende Scheibenfall

**hergeleitet.** Im vollen V-Profil ist der Sternkern null, somit der Spann der generischen Sternkerne null. Das alte KNF/K9 kann auf dem vollen Raum keine positive freie Rückkehr liefern. Auf einer tatsächlichen konstanten Dreierscheibe von Rang 10 (wie in CONE=) ist der alte Wurzelbeweis dagegen nicht leer: l_Z=5, ρ_Z≥4 nach Z3-525. Bei ρ_Z=5 bleiben die Sternkerne null. Bei ρ_Z=4 sind sie generisch eindimensional; der gemeinsame Kern hat Dimension höchstens eins durch FR5. Wenn er Dimension eins hat, ist der Kernspann diese eine Gerade und die freie Rückkehr hat Dimension drei ≤5. Wenn der gemeinsame Kern null ist, sei Y_N der Spann der variablen generischen Kernlinien bei festem generischem Anker, a=dim Y_N, C_N der Spann der Sternbilder auf Y_N, c_N=dim C_N.

**hergeleitet.** Die Wurzelvektoren D_*' annihilieren alle generischen Sternkerne, also Y_N. Da die g_t den Quotienten spannen und alle modulo R' aus V*⊗D_*' kommen, ist die Produktauswertung auf V⊗Y_N injektiv (KNF-I). Folglich 3a≤5+c_N. Die beiden Ergänzungssterne haben auf Y_N generisch Rang a−1; ihre Bilder können nicht direkt sein, sonst wäre eine generische Linearkombination auf Y_N injektiv (der gemeinsame Kern ist null). Daher c_N≤2(a−1)−1. Mit a≥2 folgt a=2, c_N=1. Die freie Auswertung hat Dimension sechs und enthält wegen der Schnittgleichheit die ganze Ankerfaser der Dimension fünf. In diesem Fall gilt nach SV5 und STR5 zusätzlich d=3, denn δ_Z=1 und 5<2d≤2(4−1). ROOT5 und ROOT+ erzwingen dann r₀=4. Dies verfeinert KNF auf der Dreierscheibe, führt aber noch nicht zum Widerspruch. Der n=4-spezifische Schluss K9 darf nicht unmodifiziert auf p=3, m=5 übertragen werden.

**offen.** Ansatz I endet hier. Insbesondere fehlt noch eine Unmöglichkeitsklassifikation des 13-dimensionalen konstanten Raums mit zwölf aktiven, paarweise verschiedenen Pencilebenen und den exakten Schnitten (CONE=)/(STATIC38). Die freie Auswertung auf den kleinen Kernspannen der Dreierscheiben beweist allein weder die Unabhängigkeit dieser Spanne vom Anker noch einen Widerspruch zu den zwölf Pencils.

## 3. Ansatz II: Konduktorbilanz bei injektivem erstem Stern

### 3.1 Exakte Projektion des Koszulbilds und ein oberes Budget für c

**hergeleitet.** Setze E₀=(P:A), c=dim E₀−5, E_{i+1}=(E_i:A). Wegen 1∈A und AB=P gilt B⊂E₀⊂P und AE₀=P. Schreibe I=im f₁ (Dimension fünf), q=l−5, L=I⊕L/I und f_i=(S_i,C_i') für i=2,3,4, unter Identifikation Y≃I durch f₁. Die C_i' haben gemeinsamen Bildspann L/I. Sei κ der maximale Rang ihrer Linearkombinationen und t der Rang der Koszulaugmentation H_C der drei projizierten Sterne C_2',C_3',C_4' (Typ Y³→(L/I)³). Generische Wahl der zweiten Sternrichtung realisiert κ. Die bisherige Rechnung aus 525-Werkzeuge §2.3 liefert

$$\kappa\le q\le3\kappa,\qquad t\ge b_0:=2\kappa+\left\lceil(q-\kappa)/2\right\rceil.$$

**hergeleitet.** Projiziere das volle H auf die letzten drei Ausgabekomponenten. Die drei Sternkanten 12,13,14 spannen darin genau I³, während die übrigen drei Kanten modulo I³ exakt H_C liefern. Der Projektionsrang ist deshalb genau 15+t, nicht nur eine untere Schranke. Insbesondere t≤h−15. Die Multiplikationsabbildung Θ:L⁴→AP/P hat ker Θ von Dimension h+η₁ und enthält im H. Für e∈E₀/B gilt, dass die erste Koordinateneinbettung e↦(e,0,0,0) in ker Θ liegt. Damit ist

$$\boxed{c\le h+\eta_1-15-t.}\tag{C-STAR}$$

**hergeleitet.** Dies erfordert keine Sättigung. Bei η₁=0 und h=15+t folgt E₀=B exakt. Der Befund benutzt nur eine der vier notwendigen Einbettungen in ker Θ; daher ist c≤… eine Obergrenze, nicht eine allgemeine Gleichheitsformel.

**hergeleitet.** Falls q≥2 und κ=1, haben die drei C_i' einen gemeinsamen Funktionalfaktor: Eine lineare Familie von Rang höchstens eins hat entweder gemeinsame Bildgerade oder gemeinsames Funktional. Dies folgt durch Fixieren eines nichtnullen Rang-eins-Operators und Betrachten von Summen mit unabhängigem Bild- und Funktionalfaktor; deren Rang wäre zwei. Die gemeinsame Bildgerade ist wegen q≥2 ausgeschlossen. Schreibe dann C_i'=v_i⊗λ₀ und V₀:k³→L/I, e_i↦v_i (über F zu verstehen), Rang q. Die drei skalaren Kanteneingaben λ₀(y_ij) sind unabhängig wählbar. Der Kern des resultierenden alternierenden Dreieroperators besteht aus alternierenden 3×3-Matrizen mit Bild in ker V₀ (bis auf Transposition/Vorzeichen). Da dim ker V₀≤1 und jede nichtnulle alternierende Matrix Rang mindestens zwei hat, ist der Operator injektiv, also t=3. Das gilt auch in Charakteristik zwei mit Nulldiagonale. Insbesondere haben IDs 78, 80 und 81 genau κ=1, t=3. Für 82 bleiben κ=1,t=3 oder κ=2,t=5. Für 75 gilt κ=1,t=2 durch 2≤t≤h−15=2.

### 3.2 Peng–Wu auch ohne volle Sättigung: eine zweite Obergrenze

**übernommen (Quelle: 525-Werkzeuge §4.3, Form der Kreuzpaarung).** M₃=span{1,q₁,q₂}, 𝒩=𝒦^⊥, d_M=38−dim M₃𝒦 und z_M=dim(E₀:M₃). Die beiden Abbildungen E₀→(𝒦/E₀)² und 𝒩→(E₀^⊥/𝒩)² durch Multiplikation mit q₁,q₂ haben gekreuzt orthogonale Bilder: die Paarung verschwindet wegen q₁q₂=q₂q₁. Die Quotienten sind perfekt dual und haben Dimension 8−c. Die Kerne haben Dimension z_M bzw. d_M. Also

$$d_M+z_M\ge14+3c.$$

**hergeleitet.** Da der erste Stern injektiv ist, hat (E₀:M₃)∩B höchstens Dimension c (Bild in E₀/B unter f₁); außerhalb B stehen höchstens c weitere Dimensionen bereit. Also z_M≤2c und c≤d_M−14.

**hergeleitet.** Sei r₃₄ der Rang der Projektion des vollen H auf die Komponenten 3,4. Im Vorbericht wurde bei voller Sättigung die Gleichheit d_M=21+l−Δ−r₃₄ gewonnen. Für den hier nötigen oberen Bound ist volle Sättigung jedoch entbehrlich: modulo M₃P wird die Präsentation Θ auf die Komponenten 3,4 reduziert, daher dim(AP/M₃P)≤2l−r₃₄. Und dim(A𝒦/(AP+M₃𝒦))≤2(8−l), weil die Multiplikation von A⊗(𝒦/P) surjiziert und M₃-Anteile bereits verschwinden. Somit

$$\begin{aligned}
 d_M&=\dim D^\vee+\dim(A\mathcal K/M_3\mathcal K)\\
 &\le (5+l-\Delta)+(2l-r_{34})+2(8-l)\\
 &=21+l-\Delta-r_{34}.
\end{aligned}$$

**hergeleitet.** Im ersten Summanden der Quotientendimension wurde nur AP∩M₃𝒦⊃M₃P verwendet, keine Schnittgleichheit. In der Projektion auf die Komponenten 3 und 4 tragen die Kanten zu 1 und 2 unabhängig je I+im f₂ bei (Dimension 5+κ). Modulo dieses Bild kommt von der Kante 34 ein gestapelter Rang von mindestens ceil((q−κ)/2), da die beiden verbleibenden projizierten Bildräume zusammen den Quotienten der Dimension q−κ spannen. Daher r₃₄≥10+b₀, und insgesamt

$$\boxed{c\le 2+q-\Delta-b_0.}\tag{C-PW}$$

**hergeleitet.** Zusammen mit C-STAR ist dies exakt der im Anhang verwendete cmax. Es erzwingt c=0 bei 71, 75, 78 sowie bei 80 mit Δ=2; bei 82 und κ=2 ebenfalls c=0. Damit kann eine universelle Erweiterung B um genau eine Konduktorgerade in diesen Zweigen nicht stattfinden. Bei c=0 ist sogar E₁=(B:A)=0, denn schon q₁ auf B hat modulo B trivialen Kern. Bei den übrigen Zweigen bleiben c=0,1 oder teilweise 2 numerisch offen.

### 3.3 Was die Konduktorkette im Rest noch liefert

**übernommen (Quelle: 525-Werkzeuge §§4.2, 4.4).** Für c=1 liefert Produktwachstum (W5) bei dim E_{i+1}≥2 die Schranke dim E_i≥dim E_{i+1}+3. Daher dim E₁≤3 und dim E₂≤1. Außerdem E₂∩B=0: sonst wäre für nichtnulles b in diesem Schnitt A²b⊂E₀, dim Ab=5 und dim(Ab∩B)≥4, also dim A(Ab∩B)≥8>6=dim E₀. Die Schlussfolgerung benutzt W5 ausschließlich auf echten rechten Unterräumen von B.

**hergeleitet.** Bei c=1 ist E₀/B eine Gerade in I oder außerhalb I. Im ersten Fall liefert die Injektivität von f₁ höchstens einen eindimensionalen Rückkehrraum in B, im zweiten trivialen Rückkehrraum; außerhalb von B steht höchstens eine weitere Dimension bereit. Insbesondere dim E₁≤2 (stärker als die reine Wachstumsschranke). Dies reicht nicht zum Erzwingen eines nichtnullen E₂∩B. Für vier Sterne wird die Kompatibilitätsabbildung auf Vierertupeln nach L⁶ nicht mit der Koszulaugmentation H:Y⁶→L⁴ identifiziert. Der alte K63-Iterationsbeweis hat hier weder seinen Kerneingang δ=1 noch seine dreikomponentige Kompatibilitätsidentifikation.

**hergeleitet.** Eine zusätzliche direkte Normalform für ID 71 ist verfügbar: l=5, h=15, Δ=2, η₁=η₂=0, q=0. Wegen f₁ bijektiv nach L gilt P=B⊕q₁B. C-STAR folgt hier genauer aus der Injektivität der ersten Koordinateneinbettung unter Θ: ker Θ hat Dimension 15 und projiziert auf die letzten drei Komponenten mit Rang 15. Also ist Multiplikation mit q₁ auf P/B modulo P injektiv. Da dim AP=5+5l−h=15, folgt AP=B⊕q₁B⊕q₁²B. Für i=2,3,4 gibt es eindeutig Endomorphismen T_i,S_i von B mit q_i b=T_i b+q₁ S_i b. Multiplikation mit q_i und q_j kommutiert, und Vergleich der drei unabhängigen Potenzblöcke liefert für alle i,j

$$[T_i,T_j]=[S_i,S_j]=0,\qquad [T_i,S_j]+[S_i,T_j]=0.$$

**hergeleitet.** Folglich kommutieren die drei linearen Matrixpencils T_i+w S_i für jede formale Variable w. Gäbe es einen gemeinsamen Eigenvektor *aller sechs* T_i,S_i nach algebraischer Körpererweiterung, so läge Ab für dieses b in span{b,q₁b} der Dimension höchstens zwei, im Widerspruch zu (SN). Die hergeleiteten Kommutatorbedingungen besagen jedoch nicht, dass die sechs Endomorphismen paarweise kommutieren. Eine gleichzeitige Triangulierung der drei Pencils bei jedem w ist nicht dasselbe wie eine konstante gemeinsame Eigenlinie. Dies ist ein konkreter Anschluss für 71, kein Ausschluss des Profils.

**offen.** Ansatz II endet hier. C-PW und C-STAR liefern die vollständigen angegebenen numerischen Konduktorgrenzen, aber keinen weiteren leeren Profilzustand. Insbesondere ist die Annahme c=1 für alle restlichen gesättigten V-Fälle nicht nur unbegründet, sondern für 71, 75, 78 (jeweils im Restzweig) mit den notwendigen Bedingungen unvereinbar. Die mögliche Nichtexistenz dieser Zweige ist davon unabhängig.

## 4. Reproduzierbares Zählprogramm

**hergeleitet.** Python 3, keine externen Bibliotheken. Eingaben: die acht V-IDs der überprüften Vorliste mit deren alten Δ-Werten. Bei der alten Zustandszahl wird die Opus-Reparatur respektiert, d.h. ID 75 mit Δ=γ=1 wird zunächst mitgezählt. Kapazität η₂≤5(8−l) folgt aus der Definition der zweiten Multiplikationssurjektion. Weitere nichtnumerische Strukturbedingungen (Konstanz, Ausnahmefaser, STATIC38) werden im Programm nicht als selbständige boolesche Zweige gezählt. Das Programm zählt nur Profile, Defekte und projizierte Rangbudgets; es sucht keine Verfahren.

```python
from collections import Counter
from math import ceil
profiles = {i:(l,h) for i,l,h in [(71,5,15),(75,6,17),(76,6,18),(78,7,18),(79,7,19),(80,8,18),(81,8,19),(82,8,20)]}
old_d = {71:[2],75:[0,1],76:[0],78:[0,1],79:[0],80:[0,1,2],81:[0,1],82:[0]}
old=[]; new=[]
for i,(l,h) in profiles.items():
    v=12+l-h; q=l-5
    for D in old_d[i]:
        for a in range(v-D+1):
            b=v-D-a
            if b>5*(8-l): continue  # eta2 capacity
            for g in range(D+1):
                state=(i,D,g,a,b)
                old.append(state)
                if l<8 and D==0: continue  # CONE + KON
                if i==75 and D==g==1: continue # CONE + repaired G5
                for k in range(q+1):
                    if not k<=q<=3*k: continue
                    lo=2*k+ceil((q-k)/2)
                    for t in range(lo,min(h-15,3*q)+1):
                        # exact rank for common-functional cases
                        if q>=2 and k==1 and t!=3: continue
                        if q==0 and t!=0: continue
                        cmax=min(h+a-15-t,2+q-D-lo)
                        if cmax>=0: new.append((state,k,t,cmax))
print('Alt (Delta,gamma,eta1,eta2), Kapazitaet eta2:',len(old))
print('Restzustande (ohne k,t):',len(set(s for s,*_ in new)))
print('Ausgeschlossene IDs:', sorted(set(profiles)-{s[0] for s,*_ in new}))
for i,(l,h) in profiles.items():
    rows=[(s,k,t,c) for s,k,t,c in new if s[0]==i]
    print(i, 'Delta/gamma:', sorted({(s[1],s[2]) for s,*_ in rows}),
          'k/t/cmax je Delta:',[(D,sorted({(k,t,c) for s,k,t,c in rows if s[1]==D})) for D in sorted({s[1] for s,*_ in rows})])
```

**hergeleitet.** Unveränderte Rohausgabe des tatsächlichen Laufs:

```text
Alt (Delta,gamma,eta1,eta2), Kapazitaet eta2: 23
Restzustande (ohne k,t): 16
Ausgeschlossene IDs: [76, 79]
71 Delta/gamma: [(2, 0), (2, 1), (2, 2)] k/t/cmax je Delta: [(2, [(0, 0, 0)])]
75 Delta/gamma: [(1, 0)] k/t/cmax je Delta: [(1, [(1, 2, 0)])]
76 Delta/gamma: [] k/t/cmax je Delta: []
78 Delta/gamma: [(1, 0), (1, 1)] k/t/cmax je Delta: [(1, [(1, 3, 0)])]
79 Delta/gamma: [] k/t/cmax je Delta: []
80 Delta/gamma: [(0, 0), (1, 0), (1, 1), (2, 0), (2, 1), (2, 2)] k/t/cmax je Delta: [(0, [(1, 3, 2)]), (1, [(1, 3, 1)]), (2, [(1, 3, 0)])]
81 Delta/gamma: [(0, 0), (1, 0), (1, 1)] k/t/cmax je Delta: [(0, [(1, 3, 2)]), (1, [(1, 3, 1)])]
82 Delta/gamma: [(0, 0)] k/t/cmax je Delta: [(0, [(1, 3, 2), (2, 5, 0)])]
```

## 5. Prüfstellen für eine unabhängige Gegenlesung

**offen.** Vorrangig zu prüfen ist (CONE) samt seinen Reichweiten. Insbesondere:

1. (C23) für beliebige konstante Oberräume und Scheiben: Trägt ROOT+/STR5 auf der Hülle, wenn der Anker nicht im vollen ursprünglichen linken Raum generisch gewählt werden kann? Benötigt wird nur die im Wurzelbeweis bewiesene SN auf der jeweiligen festen Scheibe. Prüfe, dass W(CB)=I auf der eingeschränkten Syzygie weiterhin die Quotientenspannung liefert.
2. (CONE): Unabhängigkeit der drei Koeffiziententensoren eines aktiven Pencils, konstante Dimension p−2 des Annullators und die erneute Anwendbarkeit von C23 auf der eingeschränkten Hülle. Prüfe separat die rechte Version von CONE=, insbesondere die Rollenvertauschung der gemischten Brent-Identitäten in Charakteristik zwei.
3. IDs 75 und 78: Ist der Opus-Vorbehalt korrekt benutzt? Bei 75 wird der stabile H-Zweig erst durch CONE ausgeschlossen. Bei 78 mit Δ=γ=1 wird aus dem Ausnahmeanteil der Verlust mindestens zwei auf einer konstanten Scheibe gefolgert. Bei 75 ist die Ergänzungszeile nicht ohne Weiteres als aktiv relativ zur Hülle zu betrachten.
4. (STATIC38): rechter Bildrang jeder statisch getragenen Punktklasse mindestens d_I aus F5; Disjunktheit vom aktiven Indexsatz; exakte Zählung 26+12; Unabhängigkeit der g_t und Folgerung paarweise verschiedener linker und rechter Pencilebenen. Die Klasse R_I ist der zu H_I^∨ gehörige Funktionalraum, nicht von vornherein der ganze Spann sämtlicher Produktzeilen derselben Klasse. Die Gleichheit der rechten Spanne wird erst nach der Zählung gewonnen.
5. KNF auf der Dreierscheibe: gleichzeitige generische Wahlen, freier Produktkern auf dem Spann der Sternkerne, strikte Bildspannschranke bei zwei Ergänzungssternen und a=2,c_N=1. Keine Anwendung der vierdimensionalen K9-Spezialisierung auf die Dreierscheibe.
6. (C-STAR) und (C-PW): exakter Projektionsrang 15+t, die Injektion von E₀/B in den Ein-Koordinaten-Kern von Θ, die Quotientenabschätzung auch ohne Sättigung und das Kreuzpaarungsargument. Prüfe die Definition von κ (projizierter Sternrang) und t=3 für gemeinsamen Funktionalfaktor in Charakteristik zwei.
7. Restzählung: insbesondere η₂=0 bei l=8, Erhaltung aller noch offenen γ-Werte und c=0 in den vier genannten Restzweigen. Die Bedingungen in §3.3 für ID 71 sind nur notwendige Kommutatorrelationen, kein Satz über die gemeinsame Eigenlinie aller sechs Matrizen.

**offen.** Abbruchregel eingehalten: Ansatz I (konstanter Kegelschnitt, einschließlich KNF auf seinen Scheiben), Ansatz II (Konduktor- und Koszulbudgets). Zwei vollständige Profilausschlüsse, weitere Zweig- und Strukturrestriktionen; keine dritte Methode, keine Rechnersuche nach Verfahren. Keine Repo-Änderung, keine Kontaktaufnahme, keine Einreichung. Kein Statuswechsel.
