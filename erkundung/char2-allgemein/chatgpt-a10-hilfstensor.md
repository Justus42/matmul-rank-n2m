Außerhalb der Stufen, ungeprüft, kein Status.

# A₁₀: Hilfstensoren, kubische Sättigung und punktförmiger Quotient

Gesamtbericht zur Übergabe an Claude — 15. Dezember 2026

## 0. Ergebnis und Prüfauftrag

Kein Ausschluss von A₁₀, keine neue Ranguntergrenze, kein nachgewiesener Mehrwert der arithmetischen Tensorgeometrie. Die aussichtsreichste algebraische Konsequenz ist die vollständige Sättigung des kubischen Relationsbudgets: zwei gemischte quadratische Relationen erzeugen alle sechs kubischen Relationen; der reine H-Kern ist eindimensional und der Ergänzungsquotient wird durch einen projektiven Punkt beschrieben. Die Neuheit gegenüber den älteren A₁₀-Arbeiten ist nicht geprüft. Bitte insbesondere mit der Z7-Kern-/Chart-Landkarte abgleichen, bevor weitere Arbeit beauftragt wird.

Lesestand: `cc2afa13056822491e53839ae65bab0267dcf5cb` (fixierter Stand des Ausgangsangriffs, nicht als aktueller HEAD behauptet). Im Folgeangriff wurde insbesondere [chatgpt-restprofile-9-11.md](https://github.com/Justus42/matmul-rank-n2m/blob/cc2afa13056822491e53839ae65bab0267dcf5cb/erkundung/char2-allgemein/chatgpt-restprofile-9-11.md), §§0–2, erneut gelesen. Keine Repo-Änderung, kein Lean-Lauf, keine numerische Suche. Alle nachfolgenden Aussagen sind bedingte Prosaherleitungen im hypothetischen A₁₀-Profil, keine abgenommenen Sätze.

## 1. Ausgangslage und Notation

Charakteristik null; bewegter Rahmen F wie in der Quelle. Hypothetische Zerlegung von ⟨3,2,10⟩ mit r=49. Profil (v,g,d,e,h*,n,s)=(3,0,0,0,2,3,0). V=F^49; J=im Q, H={h∈J:a₁h,a₂h∈J}; W=0. a=(1,a₁,a₂), b=(b₀,b₁,b₂), c_i=b_i−a_i b₀; Produkte koordinatenweise. P_j bezeichnet ausgewertete homogene Formen vom Grad j. Zur Unterscheidung sei 𝒫_j der formale Polynomraum. S=JP₁, C=K′P₁, K′=ker Γ. Θ(j)=Σ b_i j_i auf J³₀=ker[(j_i)↦Σa_i j_i].

Übernommen aus der Quelle: dim J=10, dim H=3, dim HP₁=9, dim HP₂=18 (char≠2), dim S=19, dim C=30, dim J³₀=11. Θ ist auf J³₀ injektiv; sein Bild ist F^Ω mit |Ω|=11. Δ(H³) hat Dimension 9. K35a: für jeden Nichtnullvektor f∈J sind f, a₁f, a₂f unabhängig. Die Präsentationen S=HP₂+zP₁ und C=HP₃+zP₂ gelten mit J=HP₁⊕Fz. Diese Voraussetzungen sind nicht hier neu bewiesen.

## 2. Negativer Angriff I: paarweiser Hilfstensor

Für T=Σ_s a_s⊗b_s⊗c_s (hier Faktoren der ursprünglichen Rangzerlegung, nicht die Rahmenkoordinaten) bilde

X=Σ_{s,t}(a_s∧a_t)⊗(b_s∧b_t)⊗(c_s⊙c_t).

Die Diagonalterme verschwinden, die vertauschten Terme stimmen überein. Daher R(X)≤binom(r,2). X ist zugleich eine lokale lineare Projektion von T⊗T. Für das geometrische Funktional H_geo des Ausgangsberichts, mit W_geo als halbem Umfang, gilt durch Monotonie und Additivität H_geo(X)≤2H_geo(T). Der Ausgangsbericht liefert exp(H_geo(T)/W_geo)≤3m aus der Drahtzerlegung des Matrixmultiplikationstensors. Somit exp(H_geo(X)/W_geo)≤9m². Bei m=10 sind das 900 gegenüber dem Paarbudget 1176 für r=49. Bei m=16 beträgt das Paarbudget für r=79 genau 3081. Keine Koeffizientenprüfung des 79ers in diesem Folgeangriff. Diese Barriere betrifft die konkrete Konstruktion und das konkrete Funktional, nicht sämtliche denkbaren Hilfstensoren.

## 3. Negativer Angriff II: gerichteter Fehlertensor

u_i(h)=π(a_i h)−a_iπ(h)+c_i h, w_i(h)=b₀π(a_i h)−b_iπ(h). Vorgeschlagen war E=Σ_{i=1,2}(e_i⊗u_i+e_{i+2}⊗w_i), auf gemeinsamem Definitionsraum H, sowie u₁⊗w₂−u₂⊗w₁.

Die Profilabschätzungen ε≤g+2d und ν+σ≤g+2d sowie der Null-Defekt-Satz P11 (mit FE) erzwingen bei g=d=0 das Verschwinden aller gerichteten und Brent-Fehler. Also E=0 und auch der quadratische Kopplungszeuge ist null. Kein Widerspruch. Der frühere Vorschlag, Fehlergrößen in A₁₀ zu messen, war damit ungeeignet; zu messen ist die durch ihr Verschwinden erzwungene Struktur.

## 4. Normalentensor

Setze n=a×b und wähle eine Basis h₁,h₂,h₃ von H. Auf Ω definiere

N=Σ_{ω∈Ω} e_ω⊗n(ω)⊗(h₁(ω),h₂(ω),h₃(ω)).

Die neun Spalten n_i h_j sind unabhängig: die entsprechende Abbildung ist bis auf Vorzeichen und Permutation Θ∘Δ auf H³, injektiv wegen W=0. Daher 9≤R(N)≤11. N ist eine lokale Projektion von D₁₁; ein monotones geometrisches Funktional kann für N allein keinen Wert oberhalb des Budgets 11 liefern. Der Flattening-Wert 9 ist bei geeigneter degenerierter bzw. Grenzplatzierung erreichbar, nicht als Wert jeder Platzierung behauptet.

Erweiterung N₂=Σ e_ω⊗n(ω)⊗h(ω)⊗a(ω). Punktweise n·a=n·b=0. Für diesen vierfaktoriellen Tensor wurde kein geometrisches Funktional ausgewertet; die nachfolgenden Schritte sind klassische Algebra. Die erste Orthogonalität ist bereits in der Koszul-Struktur enthalten.

## 5. Kubische Sättigung (hergeleitet)

Wähle z mit J=HP₁⊕Fz. Betrachte die formalen Präsentationen

E₂=(H⊗𝒫₂)⊕𝒫₁ z → S,
E₃=(H⊗𝒫₃)⊕𝒫₂ z → C.

Ihre Dimensionen sind 21 bzw. 36, die Kerndimensionen 2 bzw. 6. Wähle eine Basis R₁,R₂ des ersten Kerns mit R_α=Σ_j h_j Q_{αj}+zL_α. Die L_α sind unabhängig, weil die reine H-Auswertung in Grad 2 injektiv ist.

**Lemma:** Die sechs Produkte X_i R_α sind formal unabhängig in E₃.

Beweis: Eine Abhängigkeit M₁R₁+M₂R₂=0 mit linearen M_i impliziert M₁L₁+M₂L₂=0. Teilerfremdheit liefert M₁=λL₂, M₂=−λL₁. Für eine nichttriviale Abhängigkeit ist λ≠0. Dann L₂Q_{1j}=L₁Q_{2j}, also Q_{1j}=L₁P_j und Q_{2j}=L₂P_j mit linearen P_j. Somit R_α=L_α(z+Σ h_jP_j). Der ausgewertete Klammervektor f liegt in J und ist nicht null, da z außerhalb HP₁ liegt. Aus L₁(a)f=0 folgt ein Widerspruch zu K35a. □

Folglich ker(E₃→C)=𝒫₁ span(R₁,R₂), da beide Räume Dimension sechs haben. Jede zusätzliche kubische Relation außerhalb dieses Raums schließt das Profil aus.

## 6. Reiner kubischer Kern und Punktquotient (hergeleitet)

Die Projektion des kubischen Kerns auf die z-Komponente hat Bild L₁𝒫₁+L₂𝒫₁ von Dimension fünf (Schnitt F L₁L₂). Ihr Kern ist genau die Gerade der nichtverschwindenden formalen Relation

R_* = L₂R₁−L₁R₂ = Σ_j h_j (L₂Q_{1j}−L₁Q_{2j}).

Daher dim ker(H⊗𝒫₃→V)=1 und dim HP₃=29. Ferner dim C/HP₃=1. Die Abbildung 𝒫₂→C/HP₃, Q↦[zQ(a)], hat exakt den Kern L₁𝒫₁+L₂𝒫₁. Dieser ist das Grad-2-Stück des Ideals des projektiven Punkts P_*={L₁=L₂=0}. Nach Wahl eines Repräsentanten p von P_* und einer Linearform M mit M(p)=1 gilt

[zQ(a)]=Q(p)[zM(a)²].

Der letzte Quotientenvektor ist nicht null. In Koordinaten L₁=X₁,L₂=X₂ und M=X₀ ist C=HP₃⊕F(zX₀²), wobei X₀ hier die gewechselte Linearform meint, nicht zwingend die ursprüngliche konstante Rahmenkoordinate. Analog S/HP₂ ist eindimensional und [zL(a)]=L(p)[zM(a)]. Die letzte Grad-1-Formulierung ist eine unmittelbare Ergänzung bei der Berichtserstellung. Die Aussage ist über Auswertungsquotienten, nicht über punktweisen Träger von z; insbesondere ist keine entsprechende B-Auswertung automatisch zulässig.

## 7. Explizite Rückkehrformel (hergeleitet, besonders gegenlesen)

Schreibe Q_{αj}=Σ_i X_i P_{αji} und L_α=Σ_i ℓ_{αi}X_i. Dann ist j_{αi}=Σ_j h_j P_{αji}(a)+ℓ_{αi}z ein Element j_α∈J³₀. Auf Ω gilt wegen ψ|H=0 und u_i=0:

π(h)=−b₀h, π(a_i h)=−b_i h.

Damit π(hP(a))=−hP(b) für lineares P. Achtung: Zur Umformung von Θ(j_α) benötigt man die symmetrische Wahl der P_{αji}, sodass Σ_i b_i P_{αji}(a)=Σ_i a_i P_{αji}(b). Diese Wahl ist in Charakteristik null stets möglich (symmetrische Koeffizientenmatrix der Quadrik). Die frühere Chatfassung ließ diese Voraussetzung unerwähnt; für eine beliebige Darstellung kann ein Koszul-Term auftreten.

Außerdem ist der erste Brent-Fehler auf J³₀ null, also Σ_i a_iπ(j_{αi})=0 (Vorzeichenkonvention unerheblich bei Null). Einsetzen ergibt auf Ω

Σ_{i,j} a_i h_j P_{αji}(b)=π(z)L_α(a).

Mit der symmetrischen Wahl folgt

Θ(j_α)=π(z)L_α(a)+zL_α(b) auf Ω.

Die beiden j_α sind modulo Δ(H³) unabhängig: ihre z-Komponenten sind die unabhängigen Koeffizientenvektoren der L_α, während Δ(H³) in (HP₁)³ liegt. Daher bilden die beiden Θ-Bilder zusammen mit dem neundimensionalen Koszul-Bild eine Basis von F^Ω. Bei beliebiger Zerlegung der Quadriken gilt die Formel zumindest modulo dem Koszul-Bild. Bitte die genaue Brent-Fehlerdefinition und den globalen Null-Fehler-Satz in der Primärquelle nochmals prüfen; diese wurden hier aus der Restprofil-Zusammenfassung übernommen.

## 8. Offene Brücke und Abbruch

Die B-Orthogonalität n·b=0 und die Rückkehrformel liefern bisher keine siebte kubische Relation. Insbesondere wäre es unzulässig, aus dem A-Punktquotienten ohne Beweis eine B-Punktkonzentration zu folgern. Die beiden zusätzlichen Rückkehrvektoren sind bereits unabhängig; ihre gemeinsame Darstellung allein erzeugt keine dritte Dimension.

Empfehlung an Claude: (1) Gegenlesung §§5–7, insbesondere symmetrische Darstellung und Null-Brent-Identität; (2) Neuheitsabgleich mit Z7-Kern, P_* und den vorhandenen Sondergeraden-/Chart-Angriffen; (3) nur bei einer tatsächlich neuen Kopplung weiterarbeiten, die eine zusätzliche Relation in E₃ außerhalb 𝒫₁ span(R₁,R₂) erzwingt. Keine erneute allgemeine Funktionalsuche ohne konkrete neue Struktur. Die Angriffserie wird hier ohne Ranggewinn beendet.
