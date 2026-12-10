Außerhalb der Stufen, ungeprüft, kein Status.

# A₉: Brücke vom Lean-Profil zum geometrischen Rahmen

**übernommen (Quelle)** — `Justus42/matmul-rank-n2m`, `main`, Commit [`f149164ba74980e2433a3e62ba3a2684fcac4045`](https://github.com/Justus42/matmul-rank-n2m/commit/f149164ba74980e2433a3e62ba3a2684fcac4045). Auftrag vollständig; `CLAUDE.md`, Inventur vollständig, `chatgpt-a9-uomega7-defektgerade.md` §§1–2 (DQ), `chatgpt-a-familie-9-11.md` §§0,2,3 (AF), `paket-11/NineShortAnyChar.lean` und benötigte Satzköpfe/Definitionen im Hauptbaum. Keine gesperrten Dateien geöffnet, kein Lean-Lauf, keine Repo-Änderung. Vorherige Gesprächsinformationen waren eingeblendet; die Ableitung unten stützt sich auf die genannte Lesebasis. `L` = `lean/YangBounds/`, `E` = `erkundung/steigung-150-31/lean/`; Dateinamen in Tabellen ohne Endung `.lean`. Alle Zeilen am obigen Commit. F = k₀(z) (k₀ Grundkörper, nicht Defektvektor k); ab dem Frobenius-Schritt Charakteristik 2.

## 1. Wörterbuch

**übernommen (Quelle)** / **hergeleitet (Prosa)** — „Brücke“ heißt eine hier angegebene Konstruktion aus vorhandenen Lean-Objekten, nicht ein vorhandener gleichlautender Lean-Satz. Produkte der a-, b-, p-, q-Koordinaten sind punktweise. Indizes der Stellen t laufen über 44 Summanden.

| Prosaobjekt | Lean-Gegenstück, Fundstelle und genaue Beziehung |
|---|---|
| 𝒱, dim 17 | Kein eigener geometrischer Raum; kanonisch dual zu `Kprime M = S` (`L/S4BedingterAusschluss:274`, `L/SlopeSixteen:727 S_eq_Kprime`); Zeilenraum der a⊗q-Matrix, §2.3 unten. |
| V∞, dim 8 | Kein eigener Kopf; falls wie in DQ (C5) der Raum ker π₀ gemeint ist: Annihilator von J in 𝒱; `L/FamBasics:246 spaces_gen` für dim J=9. Bezeichnung V∞ in DQ §§1–2 nicht ausdrücklich definiert. |
| X_P | Dual des Y-Fasersummanden von K′\|Y; `L/K327Fibers:231 fiber_decomposition`, `L/R328Fasern:108 fibers_YO`; geometrische Einbettung siehe §2.4. |
| G_P | Keins als eigener Raum; eindeutig über X_P=P²⊗G_P definiert, G_P⊆(P^[2])^⊥, dim 1 oder 2. |
| n_L | Keins als Normalenobjekt; Kreuzprodukt a×b der Spalten aus `L/S4BedingterAusschluss:256 aVec`, `:259 bVec`; Komponenten (ω₁₂,−c₂,c₁), `L/FamDefs:51 omega12`, `L/S4BedingterAusschluss:359 cVec`. |
| ν_L | Keins identifiziert; dieses Symbol wird in den zugelassenen Prosaabschnitten nicht eindeutig definiert. Nicht mit Lean `nu` (Rang eines Y-Fehlers) oder `split_operators` ν gleichsetzen. |
| Ω-Stelle z_L | Kein eigener geometrischer Vektor; Zeile a⊗q aus `L/S4BedingterAusschluss:256 aVec`, `:265 qVec`, `L/FamBrent:51 brent_groups_gen`; unter der H-Basis λa²⊗n^[2]. |
| h_L(x) | Kein eigener Kopf, genaue Symboldefinition fehlt in der Lesebasis; sofern der Rohpfad aus AF (19) gemeint ist: (xa+b)⊗(xq−p), in Char 2 λ(xa+b)²⊗n^[2]; nicht `Q` selbst. |
| T | Dual der auf W=K′\|Y eingeschränkten τ aus `L/K327Operators:88 split_operators`, über die Zeilenevaluation transportiert. |
| N | Dual der dortigen ν; nicht die Lean-Größe `YangN3Teil3.N` und nicht die Normale. |
| M(x)=x²I+xT+N | Kein eigener Kopf; aus `split_operators` und den dualen Zeilen in Char 2; in beliebiger Charakteristik x²I−xT+N. |
| B | Keins; B=(π₀,π₀T,π₀N) aus AF (18)–(20), DQ (C3)–(C5). Nicht `L/SlopeErrorSpace:49 B` (projizierte Multiplikation). |
| k | Keins; Wahl eines Nichtnullgenerators von ker B erst bei dim ker B=1. |
| D⁺ | Keins; span(k,Tk,Nk) nach Definition; seine Dimension ist nicht in DQ §§1–2 hergeleitet. |
| K | Keins; Blockträger {P: pr_P k≠0}, falls dies mit K gemeint ist; kein eigener Satz zur Trägergröße. |
| A_n | Kein eigener Kopf; duale a-Multiplikation A_i auf 𝒱, A_n=Σn_i A_i. Blockform A_n\|X_P=n(P)I aus `fiber_decomposition`. |
| π₀ | Kein eigener Kopf; Kontraktion im ersten Faktor auf 𝒱, dual zur Einbettung J⊆S (über Q); `L/SlopeFrame:98 moving_frame_coordinates`. Nicht Lean π=π_J:J→F^44. |
| u_Ω | Keins als diese Ranggröße; Rang der zehn gepaarten Zeilen (q_ω,−p_ω), DQ (C4)–(C5), aus `pVec`/`qVec` (`L/S4BedingterAusschluss:262,265`). |

**Namensfallen.** Lean `SlopeDimensions:32 ρ` = dim J30 = 10, nicht ρ=10−u_Ω=3 der Paarrelationen. Lean `R328Defs:50 Dsp` ist der Brent-Paarraum (im A₉-Profil Dimension 0 nach `R328D:80 d1`), nicht D=ker B; auch `DH`, `DE`, `DEprime`, `D0` sind Diagonalkerne, nicht ker B. Der in AF §2.4 mit D bezeichnete 27-dimensionale Diagonalraum ist ebenfalls ein anderes Objekt. Lean V steht in diesen Dateien meist für F^44, nicht 𝒱⊆F^27. Lean `V0` ist null (s=0), nicht V∞. Lean `M` ist ein bewegter Algorithmus, kein quadratisches Matrixpolynom. AF (23) ist die Begleitmatrix, nicht die in der Inventur vermutete Brent-Blockformel. AF §3.3 verwendet außerdem an einer Stelle D=0 im Sinn des Brent-Paarraums, nicht als Nichtinzidenzraum.

## 2. Kurze Herleitungen aus Satzköpfen

### 2.1 Profil, Ausgabekern, Ω und Fehler

**übernommen (Quelle)** — `E/paket-11/NineShortAnyChar:42 nine_short_profile_any`: MV (`Moves`)+SC+FE für m=9,r=44 ⇒ (v,g,d,e,hStar,n,s)=(3,0,0,0,1,3,0). `:61` liefert den bewegten Rahmen aus SC/FE des Ausgangsalgorithmus; `:72,106` formulieren die bedingte Reduktion über `NoCaseA`. SC/FE und ihre Herstellung: `L/K327Defs:55,80`, `L/R328Frame:216 frame_b0` (unendlicher Körper, keine Nullformen), `L/SlopeFiberK52:66 moving_fiberProp`. Keine dieser Aussagen braucht 2≠0. K39a/b und P11 sind in der Inventur lokalisiert.

**hergeleitet (Prosa)** — `YangN3Teil3:190 G3_finrank_ker_W`, `K327Defs:228 Kprime_eq_ker_W`, `SlopeSixteen:727` geben dim K′=44−27=17 und S=K′. `FamBasics:246` gibt dim J=9. `SlopeDimensions:32,35,38,44,47` ergeben dim H=3, V₀=0, dim J30=10, dim C=dim K″=3·17−27+3=27. Aus `Fam3K1:52 k1` und `FamBrent:124 decomp_gen` folgen C=K′⊕Z und IsAModule C; Z=Θ(J30), dim Z=10. `SlopeFiberK52:277 usp_le_g` ergibt U=0. `Fam3K2:39 k2` und `Fam3K3:123 k3` liefern 34≤|Y|≤34; SC (`FamBasics:33`) ⇒ |Ω|=10. Mit `R328Raeume:41 Z_le_KOn_Om` ist Z=F^Ω. Damit ist der erste Teil von AF (2) angeschlossen, ohne K52.

**hergeleitet (Prosa)** — `SlopeFiberK52:159 zero_d_brentU` und `SlopeHasse:480 zero_d_brentQ` geben u=w=0. `SlopeBrentFixed:377 directional_factor`, `:431 directionalF_restrict` geben Fl=0; `R328D:188 d2` ⇒ c_λ(π_N h+b₀h)=0. Da auf Ω wenigstens eines c₁,c₂≠0 ist, gilt dort π(h)=−b₀h. Die erste Komponente von Fl (`R328Defs:80`) gibt π(a_i h)=a_iπ(h)−c_i h. Auf Ω ist das −b_i h, auf Y a_iπ(h). Genau AF (3). Wähle eine Richtung λ mit c_λ auf ganz Ω ungleich null (F unendlich, endlich viele verbotene Richtungen). `SlopeFiberK52:202 zero_brent_quadratic_budgets` ⇒ bE=0, EE=0, qY=0. Also HE=H. Diese Schritte sind charakteristikfrei.

### 2.2 Frobenius-Normalform und zehn Normalen (Char 2)

**hergeleitet (Prosa)** — (i) **Eine quadratische Relation, keine lineare.** `SlopeSixteen:605 kernel_count_K2`, `:129 eta` geben dim K2≤hStar+3bE+3η−s=1, weil EE=0 ⇒ η=0. K2 ist jetzt der ganze quadratische H-Auswertungskern (`SlopeQuadratic:116–122`), Ausgangsdimension 6·3=18; `SlopeFiberK52:218 HP2_le_S` ⇒ Bilddimension ≤17. Also genau ein Kern und dim HP2=17. Wäre eine nichtnullige formale lineare H-Relation vorhanden, lieferten ihre drei Multiplikationen mit X₀,X₁,X₂ drei unabhängige quadratische Relationen (Polynomring torsionsfrei, H-Koeffizienten als freier Modul). Widerspruch. Somit dim HP1=9 und J=HP1. Mit Q als Koordinatenisomorphismus (`SlopeFrame:98`) ergibt sich AF (10) ohne Ergänzungskoordinaten, in der Basis a_i h_l von J: q=a⊗h, p=−b⊗h auf Ω und p=a⊗g auf Y. Hier ist g_l=π(h_l) auf Y.

**hergeleitet (Prosa)** — (ii) **Diagonalform.** Setze K2E=K2 in der Tupeldarstellung (`SlopeSixteen:135 K2E`, `:602 finrank_K2_eq`; HE=H). `SlopeSixteenCharTwoClose:356 witness_kernel_diag` ist anwendbar: MV+SC+2=0, Zeilenfehler `rowErr` null (alle gerichteten Fehler null), Y-Teil von brentU null. Daher ist die einzige Relation rein diagonal, mit einem nichtnulligen Tripel f=(f₀,f₁,f₂)∈H³ und Σa_i² f_i=0. Das Tripel j_i=a_i f_i liegt in J30 (`K327Defs:175 mem_J30`). `SlopeBrentFixed:313 brentQ_apply` und AF (3) geben auf Ω Σb_i² f_i=0; `:309 brentU_apply` gibt auf Y Σa_i²π(f_i)=0 (Θj=0 auf Y). Weil a,b auf Ω unabhängig sind, sind auch ihre koordinatenweisen Quadrate unabhängig. Dort gilt f(ω)=λ_ω n_ω^[2] mit n=a×b; λ darf zunächst null sein.

**hergeleitet (Prosa)** — (iii) **Die drei f_i bilden eine Basis — nicht bloß eine Annahme aus AF §0.** Für eine beliebige Basis h_l von H existieren neun unabhängige Koszul-Syzygien: je h_l und Paar i<j das Tripel mit Komponenten a_j h_l und −a_i h_l. Unabhängigkeit folgt aus der eben gezeigten Basis a_i h_l von J. `FamBrent:124` gibt Injektivität von Θ, `K327Defs:184` seine Auswertung. Auf Ω sind die neun Θ-Spalten bis auf Vorzeichen/Permutation n_i h_l; auf Y null. Falls Σd_i f_i=0 für d≠0, wähle in einer Körpererweiterung e_i mit e_i²=d_i. Dann λ_ω(e·n_ω)²=0 für alle ω. Für jedes f_j folgt (e·n_ω)f_j(ω)=0, auch bei λ_ω=0. Wähle f_j≠0. Ausgedrückt in der beliebigen H-Basis ist dies eine nichttriviale Relation der neun Θ-Spalten über der Erweiterung (Koeffiziententensor e⊗[f_j]≠0). Unmöglich, denn Matrizenrang bleibt bei Körpererweiterung erhalten. Kein Übergang des Algorithmus oder neuer Profilfilter über der Erweiterung erforderlich. Also f₀,f₁,f₂ unabhängig; wähle sie nun als h-Basis.

**hergeleitet (Prosa)** — (iv) **Kubische Unisolvenz.** Die neun Koszul-Tripel und j=(a_i h_i)_i sind unabhängig: in den formalen J-Koordinaten sind die ersteren alternierend in den beiden a-Indizes, das letzte hat nichtnullige Diagonale. Sie bilden wegen dim J30=10 eine Basis. Die zehnte Θ-Spalte ist Σb_i a_i h_i=λ Σb_i a_i n_i²=λ n₀n₁n₂ (Expansion des Kreuzprodukts in Char 2, AF (15)); die anderen neun sind λ n_i n_l². Das sind sämtliche zehn kubischen Monome. Θ:J30→F^Ω ist bijektiv aus §2.1. Also sind alle λ_ω≠0, und die zehn projektiven Normalen kubisch unisolvent und verschieden. Dies ist die gesuchte Brücke, **nicht** `degree_three_independent` (dessen Hypothese h∈V₀≠0 hier nicht erfüllt ist). Kein Bedarf an einer weiteren globalen Unisolvenzannahme.

### 2.3 Der 17-dimensionale Zeilenraum und die Operatoren

**hergeleitet (Prosa)** — Setze Zmat,Lmat,Nmat mit Zeilen z=a⊗q, l=b⊗q−a⊗p, n^row=−b⊗p wie AF (18). Nach `FamBrent:51 brent_groups_gen` liegen ihre Spalten in K′; wegen S=K′ ist col Zmat=K′. Daher sind alle Relationen der z-Zeilen auch Relationen der l- und n^row-Zeilen. Die drei Zeilentypen liegen in demselben Raum 𝒱: dem Annihilator des in Eingabekoordinaten zurückgezogenen J30, denn dessen Definition und u=w=0 geben genau AF (11). Die z-Zeilen spannen diesen Annihilator (beide Dimension 17). Es gibt eindeutige T,N auf 𝒱 mit Tz=l, Nz=n^row. Durch Auswertung an den z-Zeilen ist 𝒱*≅K′. Dies erklärt die Dualität, ohne 𝒱 mit K′ gleichzusetzen.

**hergeleitet (Prosa)** — In der H-Basis von §2.2 ist auf allen Stellen z=a²⊗h symmetrisch invariant in den ersten zwei Faktoren, und Σa_i² h_i=0. Somit 𝒱⊆ker tr in Γ²F³⊗F³, tr die Summe der drei diagonalen Koordinaten mit übereinstimmendem drittem Index. Der Raum Γ² (invariante symmetrische Tensoren, nicht der Quotient Sym² in Char 2) hat Dimension 6; tr ist nichtnull. Der Kern hat Dimension 17 und ist genau 𝒱. Damit DQ (C7) für den Gesamtraum. Auf Ω liefert (19) jetzt den Rohpfad λ(sa+tb)²⊗n^[2] und die drei Koeffizienten z,l,n^row aus DQ §2. Die Unabhängigkeit dieser Koeffizienten folgt aus a,b unabhängig und λ≠0. Dieser formale Parameter ist vom Scherparameter des bewegten Rahmens zu unterscheiden.

### 2.4 Y-Blöcke und Begleitmatrix (AF (23))

**hergeleitet (Prosa)** — U=0 ⇒ Restriktion K′→W=K′|Y injektiv. C=K′⊕F^Ω und a-Invarianz von C ⇒ W a-invariant. `FamBrent:124` gibt C+b₀K′=F^44. Auf Y also W+βW=F^Y, β=b₀|Y. Da dim W=17, |Y|=34, ist dies eine direkte Summe, β:W→βW injektiv. `K327Fibers:231 fiber_decomposition` auf W liefert W=⊕ W_P; auch βW zerfällt nach diesen Fasern. Es folgt |Y_P|=2 dim W_P. Dual über Zeilenevaluation: 𝒱=⊕ X_P, X_P=span(z_t:t∈Y_P), dim X_P=dim W_P. Auf Y gilt z=P²⊗h und h⊥P^[2]; daher X_P=P²⊗G_P für G_P⊆(P^[2])^⊥, nichtnullig, dim≤2. FE (`R328Fasern:108`) trennt die Ω- und Y-Fasern; sie verbietet aber nicht, dass eine Y-Stelle auf derselben geometrischen Rohgeraden liegt.

**hergeleitet (Prosa)** — Auf Y gilt β²z=βl−n^row (AF (22)). Für jede lineare Funktion auf 𝒱 liefert diese Identität auf W genau die eindeutige Zerlegung β²f=βτf−νf. `K327Operators:88 split_operators` ist anwendbar (W auf Y, Spannbedingung, |Y|=2 dim W) und liefert τ,ν. Weil a_i-Multiplikation mit β kommutiert, bleiben die Fasersummanden unter τ,ν erhalten (Eindeutigkeit der Zerlegung). Ihre Duale sind T,N aus §2.3; also T,N erhalten X_P. Die Paare (z_t,β_t z_t) bilden je Faser eine Basis von X_P², dual zur direkten Summe W_P⊕βW_P. Sie sind Eigenvektoren von [[0,I],[-N_P,T_P]] zu β_t. Damit folgen (22), (23), einschließlich Diagonalisierbarkeit, aus der Lean-Operatorvorlage und dem Zeilenabgleich. Keine Forderung nach paarweise verschiedenen Eigenwerten.

### 2.5 Herkunft der Defektgleichung

**hergeleitet (Prosa)** — π_i sei Kontraktion des ersten Faktors mit dem i-ten Koordinatenfunktional auf 𝒱⊆F³⊗F^9. Für P₀=1 ist π_i=P_iπ₀ auf X_P. Setze A_i=Σ_P P_i pr_P. Dann A₀=I, π_i=π₀A_i, und A_i kommutiert mit T,N, weil diese die Blöcke erhalten. Definiere Bv=(π₀v,π₀Tv,π₀Nv), D=ker B. Für jede Stelle liefern §2.3 und die Blockkommutationen

```
BA_i z = (a_i q, b_i q−a_i p, −b_i p),
Bz     = (q, b₀q−p, −b₀p).
```

Für eine Ω-Stelle L gilt n_L(a)=n_L(b)=0. Linear kombinieren ergibt **BA_n z_L=0**, also **A_n z_L∈D**. Das ist exakt DQ (C6), nun mit den angeschlossenen Lean-Eingängen. Es gilt für jedes u_Ω, ohne Annahme dim D=1. In Blockkoordinaten: pr_P A_n z_L=n(P)pr_P z_L. Ist D eindimensional und k≠0 sein Generator, existiert genau ein s_L∈F mit A_n z_L=s_L k. Für eine in späterer Prosa mit H bezeichnete Rohgerade ist dies A_n z_H=s_H k. Der Skalar darf null sein. Weder das alte K52 noch eine zusätzliche Defektannahme steckt in dieser linearen Identität; die Eindimensionalität ist eine gesonderte Spezialisierung.

**hergeleitet (Prosa)** — Subtrahiere a_i Bz von BA_i z: B(A_i−a_iI)z=(0,c_iq,−c_ip). Links liegt der Eingang in ker π₀. Auf Ω ist ein c_i≠0; deshalb liegt jede gepaarte Ω-Zeile (mit Nullkomponente) in B(ker π₀). Die q-Zeilen spannen F^9 (`FamBasics:246` / `Fam3K3:54 jL_injective`), q=π₀z; also π₀ surjektiv und dim ker π₀=8. D⊆ker π₀, somit u_Ω≤8−dim D. Dies ist DQ (C5). In der Paarrelationsnotation R=ker(F^Ω→F^9×F^9), e_ω↦(q_ω,−p_ω), ist dim R=10−u_Ω.

## 3. Reichweite und echte Restlücke

**übernommen (Quelle)** — DQ §2 (C8)–(C11) schließt mit seiner Markierungs- und Quartikrechnung den Fall D=0 aus. Seine benötigten Rahmenannahmen (C7, Blöcke, drei Rohpfadkoeffizienten, zehn kubisch unisolvente Normalen) sind nun in §§2.1–2.4 angeschlossen. Die Zählung selbst wird hier gemäß Abbruchregel nur übernommen, nicht erneut geprüft. Damit gilt *unter diesem Eingang* D≠0 und u_Ω≤7. Wenn zusätzlich u_Ω=7 gilt, ergibt (C5) zwingend dim D=1, dim R=3; dann folgt die skalare Defektgleichung wie in §2.5. Ohne DQ-Zählung allein liefert Lean nur die obige Ungleichung und die Inklusion in ker B.

**offen** — Die Lesebasis enthält keinen Ausschluss von u_Ω≤6; dieser ist für den Übergang von ganz NoCaseA auf den Spezialzweig u_Ω=7 erforderlich. Auch dim D⁺=3, weitere Aussagen über K und die späteren DQ-/FL-/EI-/Paarrelationen sind nicht aus den hier gelesenen Satzköpfen hergeleitet. Für ν_L und h_L(x) fehlt die exakte spätere Definition in der zugelassenen Prosa; die oben zugeordneten Rohpfadformeln ersetzen keinen solchen Notationsabgleich. Nicht automatisch aus dem Vorhandensein der Satzköpfe einen Lean-Satz für den geometrischen Rahmen oder NoCaseA machen.

**hergeleitet (Prosa)** — Ergebnis: Die Brücke vom Profil bis zum Frobenius-Zeilenraum, zur Kubikunisolvenz und zur *vektorwertigen* Defektgleichung ist in kurzen Schritten ausschreibbar. Für den *skalaren* Defektzweig ist die verbleibende Trennung präzise: DQ §2 liefert konditional D≠0, u_Ω=7 muss separat feststehen. Der größte Nutzen für eine spätere Formalisierung liegt in der expliziten Dualisierung K′↔𝒱* und dem Schritt §2.2(iii)–(iv), nicht in einem erneuten Beweis des Profilfilters. Der Auftrag endet hier; keine Bearbeitung der späteren Restfälle und keine Statusvergabe.
