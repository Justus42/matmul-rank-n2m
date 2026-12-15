Außerhalb der Stufen, ungeprüft, kein Status.

# Paket A9-3: zwölf Ausschlüsse für ⟨4,2,9⟩ bei Länge 56

## 0. Ergebnis und Reichweite

**hergeleitet (relativ zu den unten genannten Eingängen).** Alle zwölf Profile des Pakets A9-3 sind über jedem Körper ausgeschlossen. Sechs Profile fallen durch die gekoppelte Konduktorkette, drei durch den verschwindenden Quotienten-Koszulkern und (P5), drei durch die vollständige SL-Fallteilung. Auch der Randfall ρ=l=3 mit Paarverlust null fällt. Für die Ketten mit κ=2 sind die tatsächlich erzwungenen Dimensionen 10→8→6→4→2, 10→7→5→3 bzw. 10→6→4→2. Es ist nicht erforderlich, eine Kette über den letzten nichtnullen Schnitt mit B hinaus fortzusetzen.

**offen.** Dies schließt nur A9-3, nicht die übrigen 26 Profile der Ausgangsliste für m=9. Insbesondere wird R_K(⟨4,2,9⟩)≥57 hier noch nicht behauptet. Keine unabhängige Gegenlesung, keine Lean-Formalisierung, kein Statuswechsel.

## 1. Lesestand, Eingänge und Notation

**übernommen (GitHub).** Lesestand: [`d512397a3e83376e9b2fb597ffdb96ec5ddb8bd6`](https://github.com/Justus42/matmul-rank-n2m/commit/d512397a3e83376e9b2fb597ffdb96ec5ddb8bd6), der abgerufene main-Kopf. Alle nachstehenden Pfade relativ zu `erkundung/n2n/` an diesem Commit. Nur Lesezugriffe.

**übernommen (Quellen):**

- `auftrag-chatgpt-4m-pakete.md`; `opus-restlisten-4m-klein.md` §§1–2, 4.2; `opus-restlisten-4m-klein-programme/tabellen.md` (m=9) und `ausgabe.txt` (Auszüge für die Zustände). Die 12 Profile sind exakt A9-3, keine neue Vollständigkeitszählung.
- `chatgpt-familie-4m-einheitlich.md` §§2–3, insbesondere ZB, P5, SB, Lemma 2 und PZ+; Gegenlesestatus aus der Restlisten-Datei übernommen.
- `chatgpt-4212-rest.md` §4 mit `opus-gegenlesung-4212.md` §3 (Urteil trägt); `chatgpt-4213-rest.md` §4 und `chatgpt-4214-rest.md` §2 mit `opus-gegenlesung-4213-4214.md` (Urteil trägt). Diese liefern die m-freien Fassungen von KL, R3, SAT, DM, PW, KQ, W2, K7 und SL. Rest6 (`chatgpt-4210-rest6-kopplung.md`) wird über diese Berichte und ihre Gegenlesungen benutzt; keine eigenständige erneute Gegenlesung aller Ursprungstexte. 4211, VZ und die δ=2-Bildebene werden nicht benötigt.
- Untergrenze 6m+2 für m≥6 (`n4_rank_ge_six`, laut Auftrag und Restlisten §1.1); (QS) d₀>0 ⇒ d₀+9≤m, somit d₀=0 bei m=9. (HK) ist in der Restliste berücksichtigt; der folgende Ausschluss nutzt d₀=0 nicht zusätzlich. Die ursprüngliche Normalform und SN/B4 werden in ihrer gegengelesenen Reichweite übernommen.

**übernommen (Normalform wie 4212 und 4214).** Angenommen eine Zerlegung mit r=56 über K. Durch die untere Schranke ist sie minimal. Nach Erweiterung zum algebraischen Abschluss k und Übergang zu F=k(z) gilt die Normalform mit X=F⁴, Y=F⁹. Die Erweiterung dient nur dem Ausschluss: eine Zerlegung über K ergäbe eine über F. Generische Wahlen erfolgen über dem unendlichen F (bzw. bei konstanter Scheibenwahl über k). Die Pencils a,b erfüllen B4. Normiere mit generischer Einheitsrichtung x₀: q_x=a(x)/a(x₀), A=q_X, B=b(Y), P=AB. Setze 𝒦=ker Ŵ, 𝒩=𝒦^⊥. Produkte von Räumen bedeuten lineare Spanne der komponentenweisen Produkte in F^56. Es gilt

- 1∈A, dim A=4, dim B=9, dim P=9+l, dim 𝒦=20, dim 𝒩=36;
- B⊂P⊂𝒦; SN: für 0≠a∈A und 0≠b∈B ist ab≠0. SN wird niemals auf einen erweiterten Konduktor übertragen.
- D={y:Ab(y)⊂B}, s=dim D, U=Y/D, k_U=9−s, V=X/Fx₀, L=P/B. Die Sterne f_x:U→L, [y]↦q_xb(y) mod B, haben gemeinsamen Kern null; ihre Bilder spannen L. Generischer Rang ρ, Kerndimension j=k_U−ρ, δ=dim f(V,ker f_x).
- Für eine Basis der Richtungen x₁,x₂,x₃ schreibe f_i=f_{x_i}, I_i=im f_i, q_i=q_{x_i}. Die Koszulabbildung H:U³→L³ hat Rang h und lautet

  H(v₁,v₂,v₃)=(f₂v₁+f₃v₂,−f₁v₁+f₃v₃,−f₁v₂−f₂v₃).

- G_i:D→U ist die Rückkehr modulo D: b(E_y x_i)=q_i b(y), G_i(y)=[E_y x_i]. Kommutativität gibt f_iG_j=f_jG_i; folglich (G₃,−G₂,G₁)(y)∈ker H. Der Rückkehrspannraum U_* = Σ_i G_i(D) hat Dimension p_* = dim Ab(D)−s. Nach P5 gilt p_*≥5 für s≥2 (Familie §2, 4212 §4.1 samt Gegenlesung). Die G_i sind echte Rückkehrabbildungen, keine frei gewählten Modellparameter.

## 2. Zustände: vollständige Sättigung für alle zwölf Profile

**übernommen (Familie §3).** Schreibe λ=11−l, υ=l+6−h, D^∨=(A𝒦)^⊥, H^∨=row(M Ŵ), wobei M die normalisierte Produktauswertung ist. Dann D^∨⊂AD^∨⊂H^∨, dim H^∨=9+l. Mit Δ=dim H^∨−dim D^∨, γ=dim AD^∨−dim D^∨ und η₁,η₂ den beiden nichtnegativen Budgetdefekten gilt

    Δ+η₁+η₂=υ,  0≤γ≤Δ.                         (SB)

Für die nach Lemma 2 gewählte konstante Zweierscheibe gilt

    q+ε≥5,  0≤l−q≤4ρ−18+4ε,  q≤ρ,
    0≤ε≤Δ−γ≤υ.                                  (PZ+9)

Bei Δ≤1 kann die Scheibe mit ε=0 gewählt werden. q bezeichnet hier den Scheibensternrang, nicht q₀=l−ρ.

**hergeleitet.** Für jedes Profil ist υ=2, δ=1, s≥2. Die Tabelle unten zeigt stets l>5ρ−18. Wäre Δ≤1, gäbe die ε=0-Scheibe l≤5ρ−18, Widerspruch. Somit Δ=2, η₁=η₂=0 für alle zwölf. Wichtig: γ=0 ist nicht generell erzwungen. Bei ρ=5 ist γ=1 zulässig, ebenso bei (4,6,10,1,3). Beide Sättigungen folgen allein aus Δ=υ. Die Konduktoren brauchen keinen stärkeren Schluss über γ.

**hergeleitet.** ZB liefert q₀≤2t und h≥2ρ+1+t; die zusätzlichen Bedingungen aus ZB sind mit den unten aufgeführten eindeutigen t-Werten verträglich. Die Scheibenmöglichkeiten sind aus PZ+9 bestimmt; sie sind notwendige Zahlbedingungen für die gewählte Scheibe, keine Existenzbehauptung und keine Klassifikation aller Scheiben. Die γ-Werte stimmen mit der Opus-Ausgabe überein. Notation `ε: q-Liste`; bei γ=1 ist nur ε=1 möglich. Bei γ=0 sind alle in der Spalte aufgeführten ε-Werte zahlenseitig zulässig.

| Nr. | (ρ,l,h,δ,s) | k_U,j | t | λ | κ=3ρ−h | Δ; γ | ε: q | Werkzeug, Ergebnis |
|---|---|---|---:|---:|---:|---|---|---|
| 1 | (3,3,7,1,4) | 5,2 | 0 | 8 | 2 | 2; 0 | 2: 3 | KL/Kette/K7; fällt |
| 2 | (3,4,8,1,4) | 5,2 | 1 | 7 | 1 | 2; 0 | 2: 3 | KL/KQ/W2; fällt |
| 3 | (4,6,10,1,3) | 6,2 | 1 | 5 | 2 | 2; 0,1 | 1: 4; 2: 3,4 | KL/Kette/K7/Koordinate; fällt |
| 4 | (4,7,11,1,3) | 6,2 | 2 | 4 | 1 | 2; 0 | 2: 3,4 | KL/KQ/W2; fällt |
| 5 | (5,9,13,1,2) | 7,2 | 2 | 2 | 2 | 2; 0,1 | 1: 4,5; 2: 3,4,5 | KL/Kette/K7; fällt |
| 6 | (5,10,14,1,2) | 7,2 | 3 | 1 | 1 | 2; 0,1 | 1: 4,5; 2: 3,4,5 | KL/KQ/W2; fällt |
| 7 | (3,5,9,1,4) | 5,2 | 2 | 6 | 0 | 2; 0 | 2: 3 | KL/H′/P5; fällt |
| 8 | (4,8,12,1,3) | 6,2 | 3 | 3 | 0 | 2; 0 | 2: 3,4 | KL/H′/P5; fällt |
| 9 | (5,11,15,1,2) | 7,2 | 4 | 0 | 0 | 2; 0,1 | 1: 5; 2: 3,4,5 | KL/H′/P5; fällt |
| 10 | (4,7,11,1,4) | 5,1 | 2 | 4 | 1 | 2; 0 | 2: 3,4 | SL: KQ/W2 oder P5; fällt |
| 11 | (5,10,14,1,3) | 6,1 | 3 | 1 | 1 | 2; 0,1 | 1: 4,5; 2: 3,4,5 | SL: KQ/W2 oder P5; fällt |
| 12 | (5,11,15,1,3) | 6,1 | 4 | 0 | 0 | 2; 0,1 | 1: 5; 2: 3,4,5 | SL: P5 in beiden Zweigen; fällt |

**hergeleitet (SAT).** Mit Θ:L³→AP/P, (v_i)↦Σ_i q_i ṽ_i mod P, sind die Kommutationsrelationen im Kern. Aus η₁=η₂=0 folgt exakt

    ker Θ=im H,
    A⊗(𝒦/P) ≅ A𝒦/AP.                            (SAT)

Die zweite Isomorphie ist die natürliche Multiplikation. Kontrollzahlen: dim AP/P=3l−h=2l−4, dim A𝒦/AP=4(11−l), dim D^∨=7+l, dim A𝒦=49−l. Tatsächlich (9+l)+(2l−4)+4(11−l)=49−l. Das gilt auch für λ=0, dann ist der zweite Quotient null.

## 3. Gemeinsame Bildgerade für j=2 (Nr. 1–9)

**übernommen (KL, 4212 §4.1 und 4214 §2.2, gegengelesen).** Identifiziere U mit dem injektiven Bild in V*⊗L. Bei δ=1 und j=2 gilt für generisches x: ker f_x=x^⊥⊗C_x, mit einer Bildgeraden C_x. Sei C′ der Spann dieser Geraden, Dimension c′. Generische Auswertung auf U∩(V*⊗C′) ist surjektiv nach C′: Wähle eine endliche Basis aus den Geraden und eine Richtung, an der jede der zugehörigen Kernflächen eine nichtverschwindende Auswertung hat. Der Kern hat Dimension zwei. Der Raum hat somit Dimension c′+2, enthält aber 2c′ unabhängige Dimensionen. Also c′≤2. Wäre c′=2, müsste der Raum die direkte Summe zweier fester Kernflächen mit unabhängigen Bildgeraden sein. Projektion eines weiteren generischen Kerns auf einen nichtnullen Summanden würde zwei verschiedene Hyperebenen in V* gleichsetzen. Somit c′=1. Schreibe C für die feste Gerade und U_C=V*⊗C⊂U, dim U_C=3. Dieser Schluss benötigt weder ρ≥4 noch eine positive Dimension von L/im f_x.

**hergeleitet.** Für generisches x ist f_x^{-1}(C)=U_C. Daher sind die Quotientensterne f′_x:U′=U/U_C→L′=L/C generisch injektiv, dim U′=ρ−1, dim L′=l−1. Auf U_C³ erzeugt H ganz C³ (die drei Richtungsfunktionale sind eine Basis von U_C*). Der Quotienten-Koszulrang ist h−3, also

    dim ker H′=3(ρ−1)−(h−3)=κ.

Die Bilder der Quotientensterne spannen L′. Für generische Richtungen sei d_pair=rk(f′₂ mod I′₁) und τ der Rang der gestapelten Abbildungen f′₂,f′₃ modulo I′₁. Die beiden generischen Paarverluste sind gleich. Daher l−ρ≤2d_pair. In einem Kerntupel von H′ liegt die dritte Komponente im Kern des gestapelten Operators und bestimmt die ersten beiden (Injektivität von f′₁). Folglich

    ceil((l−ρ)/2)≤d_pair≤τ≤h−3−2(ρ−1)=l−2ρ+3.    (R3)

**hergeleitet (Nr. 7–9).** Hier ist κ=0, im Einzelnen: (dim U′,rk H′)=(2,6),(3,9),(4,12). Das projizierte Rückkehrtupel liegt in ker H′=0. Also U_*⊂U_C, p_*≤3<5, im Widerspruch zu P5 (s=4,3,2). Alle drei ausgeschlossen. Keine Sättigung des Paarverlustes unterstellt; R3 ist in diesen Fällen nicht scharf. Kein zweiter Ansatz nötig.

## 4. Konduktoren für die sechs Kettenprofile (und die SL-Geradenfälle)

### 4.1 Exakte Dreiebenenbilanz und Anfangsdimensionen

**hergeleitet (m-Transfer der gegengelesenen 4212 §4.2).** Für Nr. 1–6 sind die beiden äußeren Grenzen von R3 gleich. Mit M₃=span{1,q₁,q₂} folgt dim(I₁+I₂)=ρ+d_pair. Aus SAT:

    M₃𝒦∩AP=M₃P,
    dim((M₃𝒦+AP)/AP)=3λ,
    AP/M₃P ≅ L/(I₁+I₂).

Für den ersten Schnitt ist die Tensorursprungsklasse in M₃⊗(𝒦/P) null, weil die Multiplikation injektiv ist. Im letzten Quotienten werden die ersten beiden Komponenten der Präsentation L³/im H getötet, die dritte Projektion von im H ist I₁+I₂. Der Verlust gegenüber A𝒦 ist somit λ+l−ρ−d_pair. Mit (J:M)={t:Mt⊂J} folgt dual

    d_M:=dim(𝒩:M₃)=dim D^∨+λ+l−ρ−d_pair
                      =18+l−ρ−d_pair=15+ρ.       (DM9)

**hergeleitet.** Setze E₀=(P:A), c=dim E₀−9. Es gilt B⊂E₀⊂P. Weil C³⊂im H=ker Θ, liegt jeder Lift von C in E₀, also c≥1. Setze z_M=dim(E₀:M₃). Die Räume J=𝒦/E₀ und J′=E₀^⊥/𝒩 sind perfekt gepaart, Dimension 11−c. Die Abbildungen t↦(q₁t,q₂t) mod E₀ von E₀ nach J² und n↦(q₁n,q₂n) mod 𝒩 von 𝒩 nach (J′)² sind wohldefiniert, weil M₃E₀⊂P⊂𝒦. Ihre Bilder sind für die Kreuzpaarung orthogonal, da ⟨q₁t,q₂n⟩−⟨q₂t,q₁n⟩=0. Die Kreuzpaarung ist auch in Charakteristik 2 perfekt. Die Rangsumme ist höchstens 2(11−c). Mit den beiden Kerndimensionen ergibt sich

    d_M+z_M≥36+(9+c)−2(11−c)=23+3c.             (PW9)

Für generisches x sei Z_x={t∈E₀:q_xt∈E₀}. Das Urbild von E₀/B im Stern auf B hat Dimension höchstens 9−ρ+c. Daher

    z_M≤dim Z_x≤9−ρ+2c.                         (UP9)

DM9/PW9/UP9 geben 23+3c≤(15+ρ)+(9−ρ+2c)=24+2c, somit c=1; alle Ungleichungen sind Gleichheiten. E₀/B=C, dim E₀=10. Für generische Paare ist Z_x∩Z_w=(E₀:M₃) von Dimension 11−ρ, gleich der Dimension der Einzelräume. Fixiere generisches x mit dichter offener Menge zulässiger w; Linearität in w ergibt Z_x=E₁:=(E₀:A). Also

    dim E₁=n=11−ρ,  dim(E₁∩B)=n−1.

Denn E₀/B=C⊂I_x, und die Schnittdimension auf B ist 9−ρ+1. Somit E₀=B+E₁. Der Schnitt E₁∩B ist das Urbild von U_C in B, und E₀/E₁→P/E₀ durch Multiplikation mit q_i identifiziert sich mit f′_i. Hier ist n−1=s+dim U_C, sowohl bei j=2 (dim U_C=3) als auch im späteren SL-Geradenfall (dim U_C=2). Kein SN auf E₀ benutzt.

**hergeleitet (Zahlen).** Die Tabelle enthält zusätzlich die Geradenzweige von Nr. 10–11, deren Legitimation in §6 erfolgt.

| Nr. | l−ρ | d_pair=τ | d_M | z_M | dim E₀ | dim E₁ | dim(E₁∩B) | κ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 0 | 0 | 18 | 8 | 10 | 8 | 7 | 2 |
| 2 | 1 | 1 | 18 | 8 | 10 | 8 | 7 | 1 |
| 3 | 2 | 1 | 19 | 7 | 10 | 7 | 6 | 2 |
| 4 | 3 | 2 | 19 | 7 | 10 | 7 | 6 | 1 |
| 5 | 4 | 2 | 20 | 6 | 10 | 6 | 5 | 2 |
| 6 | 5 | 3 | 20 | 6 | 10 | 6 | 5 | 1 |
| 10, c′=1 | 3 | 2 | 19 | 7 | 10 | 7 | 6 | 1 |
| 11, c′=1 | 5 | 3 | 20 | 6 | 10 | 6 | 5 | 1 |

**hergeleitet (Randfall Nr. 1).** U′ und L′ haben beide Dimension 2; jeder generische Quotientenstern ist ein Isomorphismus. Folglich ist der Paarverlust null, ebenso τ. Die Kerndimension von H′ ist 2, nicht 0: rk H′=7−3=4 auf U′³ von Dimension 6. Im DM9-Schritt ist I₁+I₂=L (Dimension 3), also AP/M₃P=0. Konkret dim P=12, dim AP=14 (3l−h=2), dim A𝒦=46, dim M₃𝒦=14+3·8=38, d_M=56−38=18. Die PW-Rechnung bleibt unverändert. Kein Schritt teilt durch d_pair oder verlangt l>ρ.

### 4.2 KQ und W2, einschließlich der kurzen Ketten

**übernommen und nachvollzogen (4212 §4.3; 4214 §2.5).** Setze E_{−1}=P und E_{i+1}=(E_i:A) für i≥0. Die Räume sind absteigend (1∈A), AE_{i+1}⊂E_i, AE₀=P. Setze V_i=E_{i−1}/E_i für i≥1. Multiplikation liefert g_{j,i}:V_i→V_{i−1} mit gemeinsamem Kern null; ihre Bilder spannen AE_{i−1}/E_{i−1}. Die Abbildung t↦(q_jt mod E_i)_j auf E_i hat Kern E_{i+1}. Wegen Kommutativität erfüllt ihr Bild g_{j,i}G_k=g_{k,i}G_j. Für den Lösungsraum S_i folgt

    dim E_i−dim E_{i+1}≤dim S_i.                 (KQ)

Ist eine Richtungsabbildung injektiv, bestimmt die entsprechende Komponente eines Lösungstupels die beiden anderen, also dim S_i≤dim V_i. Für i=1 identifizieren sich die Abbildungen mit f′_j; dim S₁=κ (Umordnung des Koszultupels).

**übernommen (W, Rest6 über 4212/4214).** Für 0≠B′⊂B gilt dim AB′≥dim B′+3 (Induktion via Koordinaten-Hyperebene, SN im eindimensionalen Ausgangsfall). Da B in E₀ Kodimension eins hat, folgt für d=dim E_{i+1}≥2:

    dim E_i≥dim A(E_{i+1}∩B)≥d+2.              (W2)

Bei Gleichheit ist dim(E_{i+1}∩B)=d−1 und AE_{i+1}=E_i. W2 wird nur bei d≥2 angewandt und W nur auf Schnitte mit B, nicht auf den gesamten E_i.

**hergeleitet (κ=1: Nr. 2,4,6).** KQ gibt dim E₂≥n−1; diese Untergrenze ist mindestens 5, also darf W2 benutzt werden. Für Nr. 2 wäre dim E₂≥7 und ≤6; für Nr. 4 ≥6 und ≤5; für Nr. 6 ≥5 und ≤4. Widerspruch in jedem Fall. Die gleichen Zahlen gelten für Nr. 10 und 11 im Geradenzweig.

**hergeleitet (κ=2: Nr. 1,3,5).** KQ liefert dim E₂≥n−2≥4. W2 erzwingt Gleichheit, dim(E₂∩B)=n−3 und AE₂=E₁. Nun V₂ zweidimensional. Der Spann der Bilder von g_{j,2} hat Dimension mindestens zwei: dim A(E₁∩B)≥(n−1)+3=n+2 und dim E₁=n. Ein linearer Raum von Abbildungen eines zweidimensionalen Raums mit ausschließlich Rang ≤1 hat gemeinsame Bildgerade oder gemeinsamen nichtnullen Kernvektor. Beweis: Zwei Rang-eins-Tensoren, deren beide Faktoren jeweils unabhängig sind, hätten eine Summe vom Rang zwei; Vergleich mit einem festen nichtnullen Tensor liefert die Alternative. Sie widerspricht hier dem gemeinsamen Kern null und dem mindestens zweidimensionalen Bildspann. Also gibt es eine injektive Richtung; KQ liefert dim E₃≥n−4≥2. W2 erzwingt Gleichheit, AE₃=E₂, dim(E₃∩B)=n−5.

Für Nr. 1 allein ist ein weiterer Schritt nötig: V₃ ist zweidimensional und die Bilder spannen AE₂/E₂=E₁/E₂, Dimension 2. Dieselbe Rang-eins-Alternative gibt eine injektive Richtung. KQ liefert dim E₄≥2, W2 dim E₄≤2. Somit dim E₄=2 und dim(E₄∩B)=1. Kein zusätzlicher Schritt für Nr. 3 oder Nr. 5 nötig.

| Nr. | E₀ | E₁ | E₂ | E₃ | E₄ | Endschnitt mit B |
|---|---:|---:|---:|---:|---:|---|
| 1 | 10 | 8 | 6 | 4 | 2 | dim(E₄∩B)=1 |
| 3 | 10 | 7 | 5 | 3 | – | dim(E₃∩B)=2 |
| 5 | 10 | 6 | 4 | 2 | – | dim(E₃∩B)=1 |

Alle eingetragenen Dimensionen sind erzwungen, nicht extrapoliert. Insbesondere ist der letzte Gebrauch von W2 bei Nr. 1 und 5 jeweils genau der zulässige Grenzfall d=2.

### 4.3 K7 und Endwidersprüche

**übernommen (K7, 4212 §4.3, 4214 §2.6, jeweils gegengelesen).** Wenn B⊂E₀, dim E₀/B=1 und 0≠b∈B mit A²b⊂E₀, dann dim A²b≥7. Der externe Eingang ist der lineare Kneser-Satz für die gespaltene Koordinatenalgebra (Mirandola–Zémor, [arXiv:1501.06419v2](https://arxiv.org/abs/1501.06419v2), Thm. 3.3; hier aus den Vorarbeiten übernommen, nicht extern neu geprüft).

**hergeleitet (Reichweite von K7 nachvollzogen).** Beschränke auf den Träger S von b. SN liefert dim A|_S=4. Wäre T=(A|_S)² von Dimension ≤6, hätte sein Stabilisator nach Kneser Dimension ≥2. Seine Koordinatenblöcke zerlegen T direkt in T_I=(A|_I)² mit skalarem blockinternem Stabilisator. Kneser auf I liefert dim T_I≥2 dim A|_I−1, also dim A|_I≤3. Falls dim T_I≥2, trifft bT_I⊂E₀ den Raum B nichttrivial; eine nichtnullte Richtung aus A, die auf I verschwindet, annulliert den gefundenen Vektor aus B, gegen SN. Also hat jeder Block Dimension eins, auch dim A|_I=1. Zwei Blöcke zusammen liefern einen zweidimensionalen Teilraum von E₀, der B nichttrivial trifft; der Restriktionsrang von A auf ihrer Vereinigung ist ≤2, erneut Widerspruch zu SN. Also K7. Die Argumentation setzt weder positive Paarverluste noch einen Wert von m voraus.

**hergeleitet (Nr. 1).** Wähle 0≠b∈E₄∩B. A²b⊂AE₃⊂E₂⊂E₀. Damit 7≤dim A²b≤dim E₂=6, Widerspruch. Gerade der Randfall d_pair=0 fällt.

**hergeleitet (Nr. 3).** Für jedes 0≠b∈E₃∩B gilt A²b⊂AE₂⊂E₁⊂E₀. K7 liefert dim A²b≥7=dim E₁, also A²b=E₁. Wähle eine Koordinate, an der E₁ nicht identisch verschwindet. Im zweidimensionalen E₃∩B gibt es ein nichtnulles b, das dort verschwindet. Dann verschwindet auch A²b dort, gegen die Gleichheit mit E₁. Widerspruch.

**hergeleitet (Nr. 5).** Wähle 0≠b∈E₃∩B. A²b⊂E₁, daher 7≤dim A²b≤6, Widerspruch.

Alle sechs Kettenprofile sind ausgeschlossen. Ein Konduktoransatz je Profil, kein zweiter Versuch erforderlich.

## 5. Separater Hinweis zur Reichweite von P5

**übernommen (Familie §2, 4212 §4.1).** P5 lautet p_*≥5 für s≥2 und ist unabhängig von m und d₀. Es wird nur auf den echten Rückkehrspannraum U_* angewandt. Insbesondere wird aus dem inneren Kern d₀=0 nicht etwa eine Injektivität der Abbildung D→U³ gefolgert. Die direkten κ=0-Ausschlüsse in §3 und die folgenden SL-Ausschlüsse benötigen lediglich die dimensionsmäßige Inklusion U_*⊂U_C.

## 6. SL: vollständige Behandlung der drei j=1-Profile

**übernommen (SL, 4212 §4.4 und Opus-Gegenlesung §3).** Bei δ=1,j=1 ist der generische Kern ein reiner Tensor φ_x⊗c_x im Sternraum U⊂V*⊗L. Setze C′=span{c_x}, c′=dim C′, und U_C=span{ker f_x:x generisch}. Generische Auswertung ist auf U_C surjektiv nach C′ (endlich viele unabhängige c_x wählen und generische Auswertung auf ihren jeweiligen φ_x), mit eindimensionalem Kern. Somit dim U_C=c′+1. Gleiches gilt für U∩(V*⊗C′), also ist dieser Raum gleich U_C. Der irreduzible Abschluss der Familie der generischen Kernlinien folgt aus ihrer rationalen Parametrisierung durch Minoren. Wähle eine Basis aus c′+1 ihrer reinen Tensoren. Ein weiterer generischer solcher Tensor hat in dieser Basis alle Koeffizienten nichtnull. Seine Rang-eins-Eigenschaft und die Sylvester-Rangungleichung zeigen, dass der Spann der ersten Faktoren Dimension höchstens zwei hat: Die Matrix der zweiten Faktoren hat Rang c′, die mittlere Diagonalmatrix vollen Rang c′+1. Die erste Dimension ist nicht eins (ein festes nichtnulles Funktional kann nicht an jeder generischen Richtung verschwinden), also genau zwei. Insbesondere gibt es w₀≠0 in V mit f_{w₀}(U_C)=0. Die Quotientensterne U/U_C→L/C′ sind generisch injektiv, denn f_x(U_C)=C′ und ker f_x⊂U_C.

**hergeleitet.** Die Quotienteneingabedimension ist ρ−c′. Die zwei weiteren Sternbilder modulo dem ersten spannen l−ρ Dimensionen. Daher l−ρ≤2(ρ−c′). Konkret:

| Nr. | ρ,l | l−ρ | Schranke | mögliche c′ |
|---|---|---:|---|---|
| 10 | 4,7 | 3 | 3≤2(4−c′) | 1,2 |
| 11 | 5,10 | 5 | 5≤2(5−c′) | 1,2 |
| 12 | 5,11 | 6 | 6≤2(5−c′) | 1,2 |

Kein c′≥3 möglich. Das Symbol c′ ist die Dimension der SL-Bildhülle, nicht die Konduktorkodimension c.

### 6.1 Geradenzweig c′=1

**hergeleitet.** Hier dim U_C=2, und U_C ist der volle Raum auf dem zweidimensionalen Spann der ersten Faktoren mit Werten in C=C′. Wähle eine Basis der Richtungen mit x₃=w₀, so dass f₁,f₂ auf U_C unabhängige skalare Funktionale sind und f₃ dort null ist. Dann erzeugt H|_{U_C³}=(f₂v₁,−f₁v₁,−f₁v₂−f₂v₃) ganz C³. Diese Rangbehauptung ist basisunabhängig, daher darf für DM/R3 wieder eine generische Basis gewählt werden. Es gilt wie in §3: dim U′=ρ−1, rk H′=h−3, dim ker H′=κ. Ferner f_x^{-1}(C)=U_C für generisches x.

- **hergeleitet Nr. 10:** dim U′=3, rk H′=8, κ=1. R3: ceil(3/2)=2=h−2ρ−1, also d_pair=τ=2. Beide Sättigungen gelten nach §2. DM9=19, PW9 erzwingt c=1, E₀=10, E₁=7, dim(E₁∩B)=6. KQ gibt dim E₂≥6, W2 ≤5. Widerspruch.
- **hergeleitet Nr. 11:** dim U′=4, rk H′=11, κ=1. R3: ceil(5/2)=3=h−2ρ−1, also d_pair=τ=3. DM9=20, c=1, E₀=10, E₁=6, dim(E₁∩B)=5. KQ gibt dim E₂≥5, W2 ≤4. Widerspruch.
- **hergeleitet Nr. 12:** dim U′=4, rk H′=12, κ=0. Das Rückkehrtupel liegt modulo U_C im Nullkern. Somit p_*≤dim U_C=2<5 (s=3). Widerspruch. Kein Paarverlust-Gleichheitsschluss nötig.

### 6.2 Zweidimensionale Bildhülle c′=2

**hergeleitet.** Jetzt dim U_C=3; U′ hat Dimension ρ−2, L′ Dimension l−2. In einer generischen Richtungsbasis sind f′_i injektiv, die Bilder spannen L′. Der gestapelte Operator T=(f′₂ mod I′₁,f′₃ mod I′₁) hat Rang mindestens ceil((l−ρ)/2), da die Summe der beiden Bildräume den Quotienten L′/I′₁ erzeugt und die generischen Paarverluste gleich sind. In allen drei Fällen erreicht diese untere Schranke die Eingabedimension:

| Nr. | dim U′ | dim L′ | ceil((l−ρ)/2) | rk T | dim ker H′ |
|---|---:|---:|---:|---:|---:|
| 10 | 2 | 5 | 2 | 2 | 0 |
| 11 | 3 | 8 | 3 | 3 | 0 |
| 12 | 3 | 9 | 3 | 3 | 0 |

Ein Kerntupel von H′ hat nach der zweiten und dritten Gleichung modulo I′₁ seine dritte Komponente in ker T=0. Die Injektivität von f′₁ erzwingt dann das Verschwinden der ersten beiden. Dies gilt auch bei Eingabedimension zwei; es wird kein größerer Rangblock vorausgesetzt. Es braucht hier insbesondere keine Annahme C′³⊂im H. Aus der Rückkehrkopplung folgt U_*⊂U_C und p_*≤3<5, da s=4,3,3. Widerspruch für alle drei. Beide SL-Zweige sind damit erledigt. Dies ist keine Anwendung der δ=2-Bildebene (die gehört zu A9-4).

## 7. Prüfpflicht, Abbruch und Übergabe

**hergeleitet.** Ergebnisbilanz: 6 Kette, 3 KL/P5, 3 SL (beide Zweige), insgesamt 12/12. Kein Profil ohne Ausschluss. Die SL-Zweige sind eine erschöpfende Fallteilung desselben Ansatzes, keine zusätzlichen Suchversuche. Alle Anwendungen sind charakteristikfrei: lineare Rangargumente, Kommutativität, perfekte Kreuzpaarung auch in Charakteristik 2, Kneser in der gespaltenen Koordinatenalgebra. Der Übergang zum algebraischen Abschluss und F=k(z) ist ein Ausschlussargument, keine Rückspezialisierung eines neuen Verfahrens.

**offen (gezielte Gegenlesung):**

1. §2: Δ=2 aus l>5ρ−18 und Lemma 2; insbesondere sind γ=1 und ε=1 nicht unzulässig erklärt worden. Die Sättigung reicht für DM9.
2. §§3–4: d_pair=0 und t=0 in Nr. 1: KL und die beiden SAT-Isomorphismen bleiben gültig; DM9 liefert 18. KQ startet trotzdem mit κ=2, und die letzte W2-Anwendung hat d=2. Der K7-Endraum ist E₂ (nicht E₁).
3. §4: Die Ketten für n=6 und n=7 müssen bereits bei E₃ stoppen; insbesondere wird für n=7 der Koordinatenwiderspruch mit einem zweidimensionalen Eingabeschnitt benötigt.
4. §6: c′=2 mit Quotienteneingabedimension 2 bei Nr. 10; die gestapelte Abbildung ist trotzdem injektiv. Der Geradenzweig verwendet das volle Bild C³ von H auf U_C³, obwohl U_C nur Dimension zwei hat.
5. Eingänge, nicht neu bewiesen: Normalform, SN/B4, P5, Lemma 2, lineares Kneser und Vollständigkeit der Paketliste. Die Ursprungstexte wurden nicht sämtlich vollständig neu gelesen; die hier verwendeten m-freien Teile sind durch die genannten Gegenlesungen gedeckt. Eine unabhängige Gegenlesung dieses Transfers bleibt erforderlich.

**hergeleitet (Abbruch).** Der Auftrag ist nach dem ersten Ausschlussansatz je Profil beendet. Keine anderen Pakete bearbeitet. Keine neue globale Rangschranke ausgegeben. Kein Rechenprogramm nötig; alle Tabellen sind kleine ganzzahlige Einsetzungen (zusätzliche Zahlenkontrolle im Arbeitskontext). Keine Repo-Änderung, keine Kontaktaufnahme, keine Einreichung.
