Außerhalb der Stufen, ungeprüft, kein Status.

# x.3, Teil VII: Frobenius-Sättigung des Keilkerns und der ganze Sechserraum

Lesestand `e52e840fa3c0bb9b54a819d6925e6e12a38b6c75` (main, Merge #2202), erster Main-Commit mit dem Auftrag; Auftragsblob `43c0a6cc67e15f5f91710a2e7ffd59c768bd6fe5`. Nur lesend, Justus42/matmul-rank-n2m. Kein Rang R₂(14) als Eingang, keine Änderung am Repo.

## Tafel – Ergebnis zuerst

| Satz | Voraussetzungen | Geltungsbereich / Ergebnis | Offene Teile |
|---|---|---|---|
| **FS (Frobenius-Sättigung)**: Bei ausgeschöpftem symmetrischem Keilkern ist D_N^U≥2ell−l. | reines binäres U, S_U=ker Keil, voller Koeffizientenspann | [H] beliebige Breite und Kanäle; kurze Herleitung über generische Auswertung und Frobenius | ohne Sättigung nicht behauptet |
| **P2 (Doppelpunktpreis)**: maximal drei aktive Schlüssel bei zwei Punktkanälen | NKern VI, zwei Y, wenigstens fünf Aktive | [H/N] 162 markierte Paare von binären Referenzwerten, alle fallen; kein Originalbreitenregister | keine |
| **H6, h=6 vollständig geprüft** relativ zu Teil VI | PH, NKern, NK6, (IH_m) und übernommene Rahmensätze | [H/N] l=1 widerspricht FS (D_N≥7>6); l=2 widerspricht P2. Alle k₂, n, beide ρ′-Lagen | keine in h=6; Teil VI/VII noch gegenzulesen |
| **Exakte Koeffizientenidentität** h=c+4−r_F | universelles H_v, KW, C⊂N | [H] einheitlicher Rückschluss aus dem binären ausgerichteten Transporterraum; h=6,n=1 bereits dadurch unmöglich | keine unter diesen Voraussetzungen |
| Summenschnittpreis: a≤3k₂−rank Σ_n n⊗res_K₂ Z_n; genaue Normalenzerlegung | Farbdirektheit, gemeinsames U und T_hat | [H] alle Breiten; bei großem a fast alle Normalen auf K₂ null | a≤1 bzw.3 nicht aus diesen Eingängen allein hergeleitet |
| **Neue Fünferkerne bei großem a** | h=5,n=1,k₂=1/2; außerhalb der kleinen b_U-Fälle VI | [H/N] allgemeine DK-Aufzählung, neue exakte Normalenformel; k₂=2 nur noch δ=1, 20 Modelle, zwei davon fallen im gemeinsamen Abschluss (18 bleiben) | k₂=1 neue Kerne; exakter physischer Summenschnitt und gemeinsame Slot-/Farbwahl |
| Gegenproben | 79er und kleine pure Modelle | [N] Brent, PH/FS, Punktmasken, Lemma-S-Schnitte; a>f_B selbst bei echtem 79er | kein vollständiger 69er-Zeuge |

**Gesamt:** Die erste Zielstufe (a≤1 bzw.3 oder vollständiger großer-a-Ausschluss) steht nicht. Die zweite Zielstufe steht: h=6 fällt in allen Unterfällen, nicht durch eine neue große Faktorsuche, sondern über FS und einen kleinen gemeinsamen Punktquotienten. Damit bleibt nur h=5,n=1. Wegen der Abhängigkeit von Teil VI und dessen neuer geometrischer Eingänge ist dies ein Gegenlesekandidat, keine Statussetzung. h=5,k₂=0 wird nach der Auftragsreihenfolge nicht neu angegriffen.

[H] hergeleitet, [N] nachgerechnet, [Ü] übernommen, [V] vermutet.

## 1. Eingänge und Notation

[Ü] Teil VI vollständig als Ausgang, noch nicht fremd gegengelesen. Teil IV und Lemma K nach Antigravity, Teil V und DK nach Opus (opus-gegenlesung-x-drei-fuenf.md). Die dortigen Korrekturen sind wichtig: PR⁺ zeigt Gleichheit der α_P mit den Paarvergleichen e₁,e₂,e₃; Stufe D ist bei SR1 mit k=1 wesentlich; NK ist eine obere Normalenschranke, und ZK sowie DK §5 gelten nur mit den genannten Keil- und α-Bedingungen. Ich benutze keinen Schluss aus Opus' parallel laufendem k=1,r=2-Inzidenzauftrag.

A=F₂³, X=F₂¹⁴, E=A⊗X, hypothetischer R-Rang 69 mit τ(E)⊂R, Π(R)=V von Dimension 27. B=⊕_c B_c, β=25, B^E=Σ_c B_c⊂E direkt. Die 17 korrigierten Ω-Kreuzklassen e_i bilden zusammen mit B^E eine direkte Zerlegung E (Opus Satz 1′; zwei Y-Klassenbasis mit Labels 1,2). κ≤12, mindestens fünf aktive Ω. (IH_m) liefert Lemma S und die exakten kleinen Werte 6,11. F=F₂(z), dim_F M=4, universeller Transporter H_v, ℰ:X→A_F⊗_F M, generischer Rang 12. U=ℰ(X), K₂=ker ℰ, k₂≤2, u_U=14−k₂. Alle reinen Rechte sind ausgerichtet, deren gemeinsame Hülle ist X (VI §1; β>f_{13}).

N=Σ_P M_P, M_P={μ:P⊗μ∈U}, h=dim N und U=Σ_P P⊗M_P. L=Ann U⊂A*⊗N*, ell=3h−u_U. V_U=Σ_P(P∧A)⊗M_P, S_U=Σ_P P⊗P⊗M_P, b_U=dim S_U, T=Ann V_U, l=dim T und v=dim V_U=3h−l. Identifiziere Λ²A mit A* via der Volumenform. Defektdimension

    delta = dim ker(A⊗U→V_U)−b_U = 3u_U−3h+l−b_U ≥0.

Für Normalen f≠0 sei W_f^U=Σ_{P:f(P)=1}P⊗M_P, d_f^U=codim_U W_f^U, D_N^U=Σ d_f^U. Physisch W_f=(f⊗id)(B^E), Z_f=Ann W_f, d_f=dim Z_f, D_N=Σd_f. Dann d_f^U≤d_f≤f(P₁)+f(P₂), D_N≤6 (NK, mindestens fünf Aktive; f(P_i) als ganze Zahl).

[Ü/H] VI liefert h=5 oder6 im nichtbinären Zweig, l≤2, ell≥2l, und T wird von Rang-eins-Karten erzeugt. Wenn l=2 sind ihre Träger P,Q verschieden, beide außerhalb der Ebene der beiden Y-Punkte, P+Q=P₁+P₂, ihre Koeffizientenformen unabhängig. Bei l=1 liegt P ebenfalls außerhalb der Ebene. Bei h=6 gelten l∈{1,2}, a≥1+3k₂−l, wo a=dim(B^E∩A⊗K₂). Insbesondere für h=6,l=1 gilt a=3k₂ und

    b_U = 25−3k₂ = 3u_U−17,       delta=0.            (Sättigung)

Diese Gleichheit ist der neue Angriffspunkt: nicht nur die in VI betrachtete Rangschwelle 17. Der Fehler a≤f(K₂) wird nicht erneut gemacht.

## 2. Ansatz 1: Summenschnitt und die exakte Normalenbilanz

[H] Setze B_U^E=(id⊗ℰ)(B^E)⊂S_U, g=b_U−(25−a)≥0. Definiere e_f=dim res_{K₂}(Z_f). Der gemeinsame Normalenraum enthält alle Formen f⊗z, die B^E annullieren. Ihre Restriktionen auf A⊗K₂ annullieren den Summenschnitt. Daher

    a ≤ 3k₂−d_res,
    d_res = rank Σ_f f⊗res_{K₂}(Z_f).                 (SP7)

Dies ist eine gemeinsame Rangbedingung, nicht eine Summe unabhängiger Restringierungen. Exakt gilt außerdem:

    d_f = d_f^U + u_f + e_f,
    u_f=dim(f⊗id)(S_U)−dim(f⊗id)(B_U^E), 0≤u_f≤g.

Denn W_f hat Bild (f⊗id)B_U^E, sein Kern in K₂ ist W_f∩K₂ und e_f=k₂−dim(W_f∩K₂). Daraus folgt bei a=3k₂: alle Z_f liegen im sichtbaren ℰ*-Bild. Wenn gleichzeitig g=0, sind **alle Normalenräume exakt die aus den maximalen reinen Bildslots berechneten**. Bei a=3k₂−1 kann höchstens eine Normale eine nichtnullige Restriktion auf K₂ besitzen; diese hat Rang eins. Allgemein muss der Rang des Spanns aller f mit e_f>0 höchstens d_res betragen. Das kann man in die gemeinsame T_hat-Wahl einsetzen, ohne physische Rechte zu enumerieren.

[H/N] Die Schranke ist in der gewünschten Richtung, aber eine untere Schranke d_res≥2 bzw.3 folgt nicht aus Farbdirektheit und Normalenschnitten allein. Am tatsächlichen binären 79er liefert die volle ausgerichtete Auswertung K₂=⟨31235⟩ in der beigefügten Bitkonvention, a=1, f_B=Σ dim(B_c∩A⊗K₂)=0, D_N=0. Der Summenschnitt enthält also tatsächlich mehr als die getrennten Farbschnitte, auch bei einer vollständigen Faktorliste.

[N] Noch schärferes kleines **reines Gegenmodell**: X=F₂⁷, K₂=⟨64⟩, ℰ identifiziert die unteren sechs Bits mit A⊗F₂². Wähle die folgenden 13 reinen Gruppenvektoren, notiert (P,μ,ε,c), rechter Wert P⊗μ+ε·64, c=0,1,2:

    (1,1,0,1) (7,3,1,0) (5,2,1,1) (6,2,0,2) (5,3,0,2)
    (3,2,0,2) (3,3,1,1) (7,3,0,2) (4,1,1,0) (2,3,1,2)
    (4,2,0,1) (2,1,1,2) (1,1,1,2).

B_c wird von P⊗x der entsprechenden Farbe erzeugt. Rang der drei Gruppen 2,4,7, Summe direkt, gesättigte Punktrelationsränge 0,0,0, W=X. Alle sieben W_f=X, also alle Z_f=0 und T_hat normalenseitig leer. a=2, f_B=0. Die getrennten Schnitte haben in **sämtlichen** 29.211 echten rechten Unterräumen (einschließlich null; genaue Dimensionszahlen im Prüfer) Maxima für j=0,…,6: 0,1,3,4,6,8,10. Diese genügen sogar der analogen vollständigen Lemma-S-Bilanz mit kleinen Komplementen bei m=7 (f_j≤2j−1, bei Komplement 1 oder 2 um eins stärker). Das Modell ist **kein** 34er und keine H6-Faktorliste. Es erfüllt die reine Farb- und Normalenbuchführung, aber keine behauptete gemeinsame Ω-/Y-Kreuzbasis. Gerade diese fehlt für den Schluss a≤1. Es ist nicht zulässig, daraus einen Gegenbeweis zum H6-Ausschluss zu machen.

**Sogar m=14,h=5,k₂=2,β=25,a=4** ist in dieser reinen Buchführung möglich. `sumcut_full.py` kombiniert den ersten Siebener mit einem zweiten Siebener aus 12 reinen Gruppengliedern. Dessen rechte Bitkoordinaten sind (A voller Dreierblock, Zweierblock in ⟨e₁,e₂⟩, Punktblock e₃, Kernbit), die Gruppe (P,x,c) steht vollständig in der Referenz:

    (5,5,0) (4,96,0) (2,82,0) (3,67,2) (2,2,2) (3,88,2)
    (1,73,0) (7,7,0) (4,32,2) (3,24,1) (1,72,2) (4,100,1).

Die direkte Summe hat β_c=(7,6,12), alle 25 reinen Tensoren unabhängig, ρ′=0 und W=X. Rechtskern die zwei Kernbits, U hat fünf Koeffizientenslots (drei volle, eine Ebene, ein Punkt). Der generische F-Rang 12 ist mit drei unabhängigen vollen Koeffizienten und den letzten beiden Koeffizienten ε₀γ,ε₁γ möglich, denn die Ebene und der Punkt sind komplementär. a=4, f_B=0, die Normalendimensionen sind (1,1,2,2,0,0,0), also D_N=6 und d_f≤f(5)+f(6); die gemeinsame Restriktion in SP7 hat Rang eins. Die vollen Lemma-S-Schnitte werden durch zwei unabhängige Siebeneraufzählungen und die direkte Summen-Faltung kontrolliert: für T⊂X₁⊕X₂ liefert der Schnitt mit X₁ und das Bild in X₂ eine exakte Folge bzw. Inklusion der zugehörigen Farbschnitte, so dass f_B(T)≤f_B¹(T∩X₁)+f_B²(pr₂ T). Die Maxima für j=0,…,14 sind in der Referenz; alle 1…13 erfüllen die Schranke einschließlich der Komplementbreiten 1,2. Diese Toy-Modelle zeigen die fehlende Information in (SP7), nicht das Vorliegen des hypothetischen 69ers: insbesondere sind keine tatsächlichen Y-/Ω-Faktoren oder die globale KW-/K4-Kopplung behauptet. Ein Schluss auf a≤3 allein aus den reinen Farbräumen, dem Normalenrang, dem generischen Bildrang und Lemma S wäre also zu stark.

### Exakte Normalenformel

[H] Schreibe L_P=ev_P(L)⊂N*, l_P=dim L_P, s_L=dim Σ_P L_P. Dann m_P=h−l_P. Die sieben Fanoquadrate P⊗P besitzen genau ihre Gesamtsummenrelation. Somit

    b_U = 6h−Σ_P l_P+s_L.                           (Q7)

Für eine Normale f bilden die vier Außenpunkte eine affine Ebene, und zwischen ihnen gibt es genau die einzige Gesamtsummenrelation. Daher

    dim W_f^U = Σ_{P:f(P)=1} m_P − dim ∩_{P:f(P)=1} M_P.
    
Die vier Außenpunkte spannen A, also spannen ihre L_P den ganzen Koeffiziententräger von L; die Schnittdimension rechts ist h−s_L. Daraus

    d_f^U = −ell−s_L+Σ_{P:f(P)=1} l_P,
    D_N^U = 5ell−3s_L−4l+4delta.                    (N7)

Die zweite Gleichung folgt aus Σ_f Σ_{P:f(P)=1}l_P=4Σ_P l_P und Q7. Sie ist eine **exakte** Rechnung an U, nicht an drei unabhängigen Farben. Freie Koeffizientenrichtungen verschwinden automatisch in dieser Bilanz.

## 3. Ansatz 2: zwei allgemeine Preise für die 17 Keilspalten

### 3.1 Frobenius-Sättigungslemma FS

[H] **Satz FS.** Sei A=F₂³, U⊂A⊗N rein erzeugt mit vollem N wie oben, L=Ann U, T=Ann V_U. Es gelte S_U=ker(A⊗U→Λ²A⊗N). Dann ist

    s_L ≤ ell−l,
    D_N^U ≥ 2ell−l.                                  (FS)

*Herleitung.* Betrachte N*-wertige formale homogene Quadriken in drei Variablen t₁,t₂,t₃. Die Polynomabbildung vom Raum A*⊗A*⊗N* auf Grad 2 hat Kern gleich dem Bild der dualen Keilabbildung (in Charakteristik zwei die symmetrischen Offdiagonalpaare mit Null auf der Diagonalen). Aus der Sättigungsannahme folgt die Dualgleichung

    Ann(S_U) = A*⊗L + im(wedge*).

Für Z∈L, als lineare N*-wertige Form Z(t)=Σ_i t_i Z_i, sei Sq(Z)=Σ_i t_i² Z_i. Auf jedem binären P stimmt Sq(Z)(P)=Z(P) überein. Da Z(P) die M_P annulliert, annulliert die Diagonaltensor-Hebung von Sq(Z) den gesamten S_U. Nach der Dualgleichung ist Sq(Z) als formales Polynom eine Summe von Produkten linearer Formen mit Elementen von L:

    Sq(Z) ∈ A*·L.                                     (F)

Betrachte nun die Auswertung über **G=F₂(t₁,t₂,t₃)** (unabhängige Variablen). Der G-Spann W(t) aller Z(t), Z∈L, enthält W(t²) nach (F). Beide Dimensionen sind gleich: Quadrieren der Minoren einer linearen Koeffizientenmatrix lässt genau die nichtnulligen Minoren nichtnullig. Daher W(t²)=W(t). Wähle die eindeutige reduzierte Zeilenstufenbasis von W(t) (für Rang null trivial). Durch Quadrieren aller Einträge bleibt dieselbe Pivotstruktur mit Einsen und Nullen erhalten. Wegen W(t²)=W(t) muss diese reduzierte Basis nach dem Quadrieren dieselbe sein. Jeder ihrer Einträge r erfüllt r²=r; im Körper G liegen die einzigen Lösungen in F₂. Somit ist W(t) der G-Spann eines **konstanten binären** Unterraums. Seine Binärdimension ist genau s_L: Einerseits liegen alle Z(t) im Koeffiziententräger, andererseits impliziert Zugehörigkeit zu einem konstanten Unterraum per Koeffizientenvergleich, dass alle Z_i dort liegen.

Der generische Auswertungskern von L enthält sämtliche t×Z mit Z∈T_G. Denn für jede reine P⊗μ∈U ist Z(μ)∥P, also t×Z∈L_G, und die Auswertung bei t verschwindet. Diese l Richtungen sind unabhängig: wie in PH wähle Informationskoordinaten μ_j aus den M_P mit einer Basis Z_i von T, so dass Z_i(μ_j)=δ_ij P_j. Bei jeder μ_j zeigt t×P_j≠0 über G die Unabhängigkeit. Folglich hat die generische Auswertungsmatrix Rang höchstens ell−l. Dieser Rang ist s_L. Mit N7 bei delta=0 folgt D_N^U≥5ell−3(ell−l)−4l=2ell−l. ∎

**Wesentlich:** Für nicht ausgeschöpften Keilkern steht (F) nicht automatisch. Die Gegenprobe mit einem Rang-zwei-Annullator zeigt bereits s_L>ell−l bei delta>0. Ein Rang-drei-Annullator kann sogar D_N^U<2ell−l liefern. Es wird keine solche Verallgemeinerung behauptet.

### 3.2 Preis der inaktiven Keilrichtungen

[H] Sei

    V_in^max = Σ_{p,q unabhängig} (p∧q)⊗(M_p∩M_q).
    
Dies enthält alle projizierten inaktiven Ω-Keilspalten, da KV bei Label null dieselbe ν für beide Rechte verlangt. Dann gilt **ohne Sättigung**

    dim V_in^max ≤ 3h−2ell+l.                         (IP7)

Begründung: Für Z∈L und a∈A* annulliert a×Z jede der genannten Richtungen. Denn Z(μ) ist für μ∈M_p∩M_q orthogonal zu p und q, also parallel zu p×q. Deshalb ist A*×L im Annullator von V_in^max enthalten. Die Dimension dieses Kreuzspanns ist wenigstens 2ell−l:

Die Abbildung A*⊗L→Q₂ (formale Quadriken) hat Kern Dimension l, weil der Schnitt mit dem Bild der dualen Keilabbildung der Annullator T von V_U ist. Ihre Bilddimension ist 3ell−l. Die Projektion auf die gemischten Monome t_i t_j (i≠j) ist genau der Kreuzspann A*×L. Der Kern dieser Projektion auf dem Bild besteht aus reinen Quadraten Σ_i t_i² v_i. Deren lineare Entsprechung Σ_i t_i v_i gehört zu L, da jeder Wert auf P die M_P annulliert und U rein erzeugt ist. Daher beträgt seine Dimension höchstens ell. Das liefert (IP7). Unter Sättigung ist die Kreuzspanndimension sogar exakt 2ell−l.

Bei h=6,l=1 sind die 17 projizierten korrigierten Keilspalten nach VI NK6 unabhängig; V_U hat Rang 17. Die κ inaktiven unter ihnen müssen daher in V_in^max unabhängig sein. Somit κ≤11−2k₂. Zusammen mit den unten gerechneten Keilmasken (Kapazität höchstens acht) würde k₂=2 schon fallen und k₂=1 nur κ=9 erlauben. Die stärkere FS-Normalenschranke schließt aber den gesamten Ein-Punkt-Fall direkt.

[N] `planeprice.py`: vollständige Gegenprobe an allen 2.825 Unterräumen des sechs-dimensionalen A⊗F₂², davon 1.044 mit reiner Erzeugung und vollem Koeffizientenspann. N7, IP7 und FS unter Sättigung tragen in allen Fällen. Zusätzlich 1.600 fest gesäte reine Spannmodelle bis h=6, direkte Keil- und Normalenrangrechnung. Die Entfernung des l-Terms in IP7 wird durch ein Punktmodell erkannt. Die Sättigungsvoraussetzung wird an einer nichtgesättigten kleinen Form getestet.

**Statische Keilspalten (ergänzendes Werkzeug).** [H] Der Rangtest modulo V_in^max ist sogar ohne faktische Wahl von ν_b formulierbar, wenn man ihn über A*×L abliest. Setze für einen aktiven Schlüssel b=(p,q;t) den C-wertigen bekannten Keil

    W_b = q∧(ε₂N_b) + Σ_j t_j wedge(ℰ_E ψ(Y_j)).

Der korrigierte Keil ist (p∧q)⊗ν_b+W_b. Der zweite Summand ist wegen der sichtbaren Y-Keile labelbestimmt. Zu f∈A* bilde

    C_{b,f}= f(p) ε₁N_b + f(q) ε₀N_b + i_f(W_b) ∈ A⊗C.

Für jedes Z∈L gilt die exakte Paarungsformel

    ⟨wedge(ℰ_E e_b), f×Z⟩ = Z(C_{b,f}).

Denn die KV-Rechten p⊗ν_b+ε₀N_b, q⊗ν_b+ε₁N_b liegen in U, also kann die Paarung des ν-Summanden gegen f×Z durch die beiden bekannten Werte ersetzt werden. Die restliche Paarung ist die Kontraktion i_f. Somit hängen die Bilder der 17 Spalten gegen A*×L allein an den eingeschränkten dualen Zeilen L_C und der gemeinsamen Y-Labelwahl; die inaktiven Spalten haben dort nullen Bildwert. Das ist für zukünftige Mehrkanalrechnungen nützlich, auch falls die Sättigungsannahme nicht erfüllt ist. [N] `keilcolumns.py` kontrolliert die Identität unabhängig modulo der beiden KV-Rechten und die statischen Rangwerte auf den 74 Masken (70 Rang acht, vier Rang sieben vor Restriktion auf L_C). Diese Maximalränge allein waren noch kein Ausschluss.

### 3.3 Universalität des Keilquotienten

[H] Unabhängiger Kurzschluss. Sei G_K der binäre Koeffizientenspann der gewichteten Keile der beiden Y-Referenzen, n=dim₂G_K, r_F=dim_F FG_K. C=ε₀G_K+ε₁G_K⊂N, c=dim₂ C; VK/KW machen dies zum gemeinsamen Raum der binären Koeffizienten der skalierten Keile **aller** Produkte. Für jede binäre Linearform ζ auf N mit ζ(C)=0 ist

    x ↦ (id⊗ζ)ℰ(x) ∈ A

in jeder Farbkomponente jedes Produkts ausgerichtet: die Keile verschwinden. Diese Maps sind unabhängig, weil N der volle Koeffizientenspann von U ist. Sie liegen im binären ausgerichteten Transporterraum H_al. Nach Opus Satz Q (KM-Bericht §3.1) ist dessen F-Dimension 4−r_F; weil die Ausrichtungsbedingungen binär sind, hat der binäre Lösungsraum genau dieselbe Dimension. Also h−c≤4−r_F. Aus VI Keilwachstum und F N=M folgt die Gegenrichtung; somit exakt

    h=c+4−r_F.                                      (UQ7)

Für n=1 gilt c=2,r_F=1, also h=5. Für h=6,n=2 bleiben nur c=3,r_F=1 bzw. c=4,r_F=2 (Wachstumslemma VI). Diese exakte Identität ist kürzer als eine Fallunterscheidung nach getrennten und F-abhängigen Keilen. Sie braucht die **universelle** Auswertung, nicht einen beliebig gewählten Unterraum von H_v.

## 4. Ansatz 3: der Doppelpunktquotient (P2) und H6-Ende für h=6

[H] Wenn T zwei Punktkanäle hat, gelten nach VI NKern: zwei unabhängige Koeffizientenformen ζ,η mit Trägerpunkten P,Q; P₁,P₂ verschieden; P,Q außerhalb ihrer Ebene und P+Q=P₁+P₂. Wähle binäre GL₃-Koordinaten P₁=1, P₂=2, P=4, Q=7 (Bitnotation). Die zwei Nullfarben können durch Farbtausch als (0,0) oder (0,1) normiert werden. Projektion von X auf die beiden skalaren rechten Punktquotienten: in erster Komponente haben reine Rechte nur am Punkt 4 nichtnulligen Wert, in zweiter nur am Punkt 7. Dies ist ein gemeinsames Zweierbild, keine unabhängige Wahl je Ω.

Für jede der zwei Komponenten müssen die rechten Bitpaare der beiden Y-Referenzen nichtnullig sein. Begründung: eine Normale, die den Trägerpunkt und den jeweils anderen Y-Punkt tötet, wirkt nichtnullig auf den ersten Y-Punkt, und umgekehrt. Der Normalenquotient enthält genau die betreffende Punktkoordinate. Ohne einen nichtnulligen Y-Wert wäre die dortige Zielinklusion aus R1/Normalenlemma unmöglich.

Die maximalen reinen Pfade eines Punktquotienten sind die drei Farbwerte am Trägerpunkt. Deshalb können wir für den Test ohne Fehl-Ausschluss alle drei erlauben, auch wenn eine tatsächliche Farbe dort leer wäre. Für c∈{0,1}, vier nichtnullige Y-Rechtspaare (je 1,2,3 im Zweibitcode) und jeden der 42 geordneten Ω-Rahmen (p,q) mit den drei Labels t ist die notwendige Bedingung im Punktquotienten:

    Π(p,q;x,y) − t₁Π(Y₁) − t₂Π(Y₂) ∈ B_max,

mit B_max den drei vermutlich vorhandenen reinen Pfadrichtungen am Trägerpunkt. Ein wirklicher Ω-Schlüssel muss **gleichzeitig** in beiden Punktquotienten erlaubt sein. Höchstens zwei verschiedene Labels je Linksmatrix können tatsächlich aktiv sein; gleiche Label/Linksmatrix-Wiederholung ist nach K4/Linearität kein zusätzlicher unabhängiger Schlüssel (übernommene Kapazitätsschranke). 

[N] `pointmask.py` prüft sämtliche 2·3⁴=162 Lagen. Zwei getrennte Implementierungen: einmal Rangtest im Pfadraum, einmal Vergleich der drei Pfadkomponenten modulo des jeweiligen Trägerpunkts. Vollständige Kapazitätstafel:

| Nullfarben | Kap0 | Kap1 | Kap2 | Kap3 |
|---|---:|---:|---:|---:|
| gleich | 61 | 16 | 2 | 2 |
| verschieden | 69 | 11 | 1 | 0 |

Maximal drei aktive Schlüssel, H6 braucht mindestens fünf. Also l=2 unmöglich. Die absichtlich falsche Vereinigung statt Schnitt der beiden Masken lässt bis zu 24 Schlüssel zu und wird durch die Gegenprobe erkannt. Dieser Test braucht keine h6-Koeffizientenauflistung und keine Wahl der Inaktiven.

[H] **Gesamt h=6:** VI NK6 liefert l=1 oder2. Für l=2 greift P2. Für l=1 liegt Sättigung vor (§1) und ell=4+k₂. FS liefert D_N^U≥2(4+k₂)−1≥7, gegen D_N≤6. Also sind alle h=6-Fälle unter den Eingängen ausgeschlossen. Das enthält insbesondere die F-abhängigen und getrennten Zweikanäle bei n=2; n=1 fällt zusätzlich aus UQ7. Kein externer r/t-Inaktivregistertest, keine Annahme a≤f(K₂).

[V/H] Der ursprünglich angekündigte Angriff über 17 freie Keilspalten wird hier **strukturell** beendet: Gerade ihre Sättigung bei l=1 erzeugt die Frobenius-Preisgleichung. Die numerische VP6-Subsetsuche kann durch FS ersetzt werden. Die Vorstufe `keilpoint.py`/`keilfilter.py`/`keilsubset.py` zeigt, warum: Für n=2 (aus C=F-unabhängige Viererkoeffizienten oder F-abhängige Dreierkoeffizienten) verbleiben nach gemeinsamem Punktmasken-/KM-Test 74 markierte Masken, alle mit Kapazität acht; in allen bestehen bestimmte Teilmengen von fünf bis acht Aktiven die skalare VP-Rechnung (Kernbreite 13, χ=0 (die volle Punktrelation hat α mit A⊗α⊂U, daher ζ(α)=0), s_Q≥2r_Q−4). Dabei hat der Punktträger in allen bestehenden Lockerungen drei sichtbare reine Farben. Diese werden nicht als Faktormodelle bezeichnet. IP7 ist schon dort eine eigenständige Schranke; im Endschluss wird das schärfere FS benutzt. Die kleinen Vorstufentests bleiben zur Gegenprobe im Paket; eine aufwändige vollständige L_C-Heberaufzählung für h=6 wird durch FS überflüssig.

## 5. Der Fünferraum: große Summenschnitte, neue Strukturkerne

[H] Nach UQ7 h=5,n=1, C zwei Koeffizienten. ell=1+k₂, l≤1. Da b_U≥25−a, folgt

    b_U=27−3k₂+l−delta,   a≥−2+3k₂−l+delta.
    
Die alte Niedrigschnitt-Tafel VI §5.1 braucht eigentlich nur b_U≥24 (k₂=1) bzw. b_U≥22 (k₂=2), nicht die physische a-Schranke. Deshalb gelten ihre 54/5 Formen für jeden tatsächlichen Schnitt, der diese Ungleichungen erfüllt. Wenn a groß ist, können zusätzliche Kerne mit kleineren b_U auftreten. Die folgende Rechnung deckt **nur diese neuen Formen** ab, also die Lücke in der Klassifikation, nicht noch einmal den kleinen-a-Fall. Bei k₂=1, l=1 enthält L bereits den gesamten Punktblock, also b_U=25; neue Formen haben l=0. Bei k₂=2, N7 und D_N≤6 ergeben sich die engen allgemeinen Möglichkeiten:
- l=0: delta=0,s_L=3 oder delta=1,s_L=5 (delta≥2 unmöglich);
- l=1: bei zusätzlichen Formen delta≥1; delta≤2; bei delta=2 zwingend s_L=5.
Die Schranken benutzen h=5 und bei delta=0 das Frobeniuslemma. 

[N/H] **Endliche DK-Kompression für die neuen Formen:** `h5prepare.py` erzeugt alle L_C⊂(A⊗C)* der Dimension 2 bzw.3 und den linearen Hebungsspaltenraum G/I nach DK; Nullfarben (0,0)/(0,1), normale Keile 1,2. `h5.cpp` erzeugt jeden q-dimensionalen Unterraum von G/I für 0≤q≤3 per kanonischem RREF. d=2+q ist der nichtfreie Koeffizientenkern; 5−d freie Koordinaten bleiben ausgespart. Für jede Markierung mit b_U<24/22 und b_U≥25−3k₂: N7, d_f^U≤i_f für die vier Y-Ankerlagen, D_N^U≤6, reine Erzeugung, voller Koeffizientenspann, maximal verfügbare Ω-Schlüssel (mindestens fünf, höchstens zwei je Linksmatrix), beide Y, gemeinsamer Zielspann inklusive Klassenkoordinaten. Es werden nur zugelassene Bildraumkerne erzeugt, keine Profile und keine physischen Faktorlisten. Die freie Ergänzung ist in diesen Tests exakt neutral. Bei einem festen Ω-Schlüssel sind die Differenzen der möglichen Rechten rein ausgerichtete Inaktivprodukte; bei Y die reinen Paare. Deshalb reicht im Zielspanntest ein zulässiger Repräsentant jedes aktiven Schlüssels und Y plus die vollständigen reinen und inaktiven Möglichkeiten. 

[N] Zusätzlich prüft `pencil.py` den generischen F-Rang. Weil C die binäre Form ⟨ε₀γ,ε₁γ⟩ hat und genau eine F-Relation, muss die Beschränkung der ell Zeilen auf die drei F-Kernkoordinaten (generisches ε₀/ε₁-Verhältnis) Rang ell besitzen. Das ist eine polynomielle Minorprüfung, kein Spezialwerttest. Alle hier verbleibenden Kerne erfüllen diesen Filter, kein weiterer Ausschluss. 

| k₂ | l | delta | s_L | D_N^U | b_U | Zahl markierter neuer Kerne/Anker |
|---:|---:|---:|---:|---:|---:|---:|
|1|0|1|3|5|23|160|
|1|0|1|4|2|23|448|
|1|0|2|4|6|22|157|
|1|0|2|5|3|22|1714|
|2|0|1|5|4|20|8|
|2|1|1|3|6|21|2|
|2|1|1|4|3|21|10|

Gesamt 2.499 markierte Kern-/Ankerwahlen (2.479 bzw.20); die Zahlen sind nicht als gegenseitig nichtisomorphe Faktormodelle zu verstehen. Keine k₂=2,delta=0-Form mit b_U<22 und keine delta=2-Form überlebt diese notwendige Lockerung. Die vollständigen kleinen Normalformen sowie Maximal-Kapazitäten und Referenzzählungen stehen in `h5.txt`. `h5audit.py` prüft für jede aggregierte Klasse unabhängig den vollständigen lokalen Produkt-/Normalenrang eines Repräsentanten (Python statt C++).

### 5.1 Gemeinsames T_hat für die zwanzig neuen k₂=2-Kerne

[N] `h5joint.py` verwendet dieselbe gemeinsame Relationsabschlussroutine wie VI, aber nun mit den neuen minimalen d_f^U und für jedes tatsächliche a∈[25−b_U,6]. Für jede Normalensignatur werden die aus SP7 folgenden Beschränkungen mitgerechnet: g=b_U−25+a; e_f≥max(0,d_f−d_f^U−g); maximaler e_f und Rang der Normalen mit e_f>0 dürfen 6−a nicht überschreiten, bei 6−a≤1 zusätzlich höchstens eine gesamte nichtnullige Zusatzrestriktion. Das sind notwendige, nicht hinreichende Bedingungen. Der gemeinsame Kern-/Normalenabschluss fixiert zugleich die beiden Referenzrechte und erzwingt die Zielinklusion in **einem** Quotienten wie in VI. Die tatsächliche Farbverteilung B_c^U und der physische Summenschnitt werden weiter gelockert. 

| neue Form k₂=2 | Nullfarben | Modelle vor T_hat | danach bei irgendeinem zulässigen a und Bedarf ≥5 |
|---|---|---:|---:|
| l=0,delta=1,s_L=5,D_N^U=4,Kap8 | gleich | 8 | 8 |
| l=1,delta=1,s_L=4,D_N^U=3,Kap12 | gleich | 6 | 6 |
| l=1,delta=1,s_L=4,D_N^U=3,Kap12 | verschieden | 4 | 4 |
| l=1,delta=1,s_L=3,D_N^U=6,Kap10 | verschieden | 2 | **0** |

Die letzten beiden fallen für **alle** a=4,5,6 und jede erforderliche aktive Zahl 5…10. Für die anderen 18 werden stationäre Quotientenzeugen geliefert, keine vollständigen Faktormodelle. Sie bleiben auch für das jeweilige größtmögliche a in der Lockerung. Die genauen Normalformen stehen in `h5.txt` und `h5joint.txt` (je Bedarf und a das Maximum D_N und ein Zeuge). Bei der Viererunterklasse l=0 bleibt D_N≤4 und κ≥9; für die beiden l=1,s_L=4-Unterklassen D_N≤4/5, bei elf oder zwölf Aktiven sogar ≤3/4. Die früheren r/t-Schranken aus V (inklusive der Gegenlesungspräzisierungen) bleiben zu verwenden.

## 6. Exakter Rest und Grenze

| h,n,k₂,a,l | Stand relativ zu den Eingängen |
|---|---|
| h=6 (alle n,k₂,a,l) | ausgeschlossen durch FS/P2, keine neuen physischen Zeilen nötig |
| h=5,n=1,k₂=0,a=0,l=0 | 548 alte Einzeilenkerne VI; nach Auftragsreihenfolge nicht erneut gerechnet |
| h=5,n=1,k₂=1, a=0…3, l=0/1, b_U≥24 | alte 54 Bildformen und Dmax-Tafel, auch bei großem a soweit b_U≥24 |
| h=5,n=1,k₂=2, a=0…6, l=1, b_U≥22 | alte 5 Bildformen und Dmax-Tafel |
| h=5,n=1,k₂=1,a≥2,l=0, b_U=23 oder22 | neue DK-Klassen §5; a≥25−b_U; N7, SP7 und VP6; die tatsächliche Farb-/Summenschnittwahl fehlt |
| h=5,n=1,k₂=2,a≥4, b_U≤21 | nur delta=1 in der gerechneten Lockerung; 18 Kern-/Ankerformen §5.1, a≥25−b_U, keine delta2-Form. Die wirklichen Summenschnitt- und Farbkoordinaten fehlen. |

[H] Die Restbeschreibung schließt n≥2 ganz (h≥4+n und h6 fällt). Die neue Frage für a ist nicht mehr, ob mehrere bewegliche Keilkoeffizienten möglich sind. Nur der **einzige** Keilkoeffizient γ bleibt. Für ρ′=1 weiterhin k₂≥1, r≤12−κ+k und MPreis aus Teil V unter seinen Fall-II-Eingängen; Fall I ist nach Gegenlesung geschlossen. Die Fälle mit SR1 sind nach den in der Gegenlesung hervorgehobenen Stufe-D-Bedingungen geschlossen, nicht durch den neuen Frobeniusbeweis allein.

[V] Der nächste sinnvolle Schritt: Den tatsächlichen Summenschnitt aus den projizierten **farbgetrennten** reinen Slots rekonstruieren. SP7 liefert dazu eine sehr kleine duale Restriktion: für k₂=1,a≥2 höchstens eine verlorene Kreuzkoordinate, bei a=3 keine, und für k₂=2,a=5/6 ebenso. Die exakten Formeln für d_f^U und den Defekt delta ermöglichen schon bei der Wahl der Bildgruppen eine Normalenbilanz auf dem gemeinsamen Koeffizientenkern. Ein Test nur auf maximalem B_U (wie die aktuelle DK-Lockerung) kann die Farbeigentumsrechte nicht erzwingen. Diese neue Aufgabenbeschreibung ist kleiner als die alten Restregister und enthält keine Annahme a≤f(K₂).

**Lean-Priorität [V]:** FS ist reine lineare Algebra plus ein kurzes Frobenius-/Ranglemma für generische lineare Matrizen. Das Argument benutzt nur die eindeutige Gaußnormalform über dem Rationalfunktionenkörper, keinen algebraisch-geometrischen Zusatzsatz. P2 ist ein 162-Fälle-Zertifikat in F₂; IP7 und N7 sind kleine Tensoridentitäten. Diese Stücke sind breitenunabhängig und viel eher wiederverwendbar als eine vollständige Faktorliste.

## 7. Reproduktion

[N] ZIP mit eigener F₂-Rangrechnung, dem 79er-Datensatz aus VI (Brent 192 Koeffizientenvektoren neu geprüft), exakter C++17-DK-Suche und Python 3 (Standardbibliothek). Keine fremden Berichte, kein CLAUDE.md, keine Zeilenregister. Das komplette POSIX-`run.sh` wurde einmal am Stück mit `PYTHONSAFEPATH=1 taskset -c 0,1 sh run.sh` ausgeführt: **106,258 Sekunden Wandzeit**, Rückgabecode 0, sämtliche 14 Referenzdateien byteidentisch. Gegenproben: fehlende reine Erzeugung und weggelassener l-Term, fehlende Sättigung bei FS, falsche Vereinigung der Punktmasken, der 79er gegen direkte Abspaltung bzw. a≤f_B, reines width7/14-Modell gegen zu starke Summenschnittannahmen. Die Prüfungen und die deterministischen Referenzen stehen in `ref/`; `LAUF.txt` und `verification.txt` dokumentieren den kompletten Durchlauf. Keine Lean-Ausführung. SHA256SUMS umfasst die Paketdateien außer sich selbst.
