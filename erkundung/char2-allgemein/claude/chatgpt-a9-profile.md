Außerhalb der Stufen, ungeprüft, kein Status.

# A₉ in Charakteristik 2: vollständige Spektralprofil-Aufzählung und Filter

**Gelesener Commit von main:** `bd25139b7ad4143c2be862a69f4690cc223c443c` (Justus42/matmul-rank-n2m).

**hergeleitet (Prosa)** — Beide vorgeschlagenen Filter tragen für A₉: Das Eigenwertbudget einschließlich der Einzelklassenschranke streicht 112 von 195 Zahlenprofilen, während der Produktrangfilter ohne zusätzliche Blockdaten keine weitere rein numerische Streichung ergibt. Es bleiben 83 Profile einschließlich des Referenzprofils; für fünf andere mit kleinstem maximalem Korang lassen sich Defektwurzeln, Partnerkapazitäten und die genaue Determinantenform eingrenzen, aber kein vollständiger Ausschluss oder eine Rückführung herleiten. **offen** — Die fehlenden Aussagen sind unten pro Profil angegeben; das Referenzprofil 10×(1,3)+1×(1,4) wird nicht neu angegriffen.

## 0. Lesestand, Notation

**übernommen (Quelle)** — Lesebasis am genannten Commit (Pfade relativ zur Repo-Wurzel; Kürzel für die Fundstellen):

- Auftrag: `erkundung/char2-allgemein/claude/auftrag-chatgpt-a9-profile.md`, ganz; `CLAUDE.md`, ganz.
- FA: `erkundung/chatgpt-forschungsanalyse-m9-11.md`, §§3–4.
- SÄ: `erkundung/char2-allgemein/claude/chatgpt-a9-saettigung.md`, §§0–3.
- OG: `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-saettigung.md`, Urteile und Korrekturen §§0–8.
- F: `erkundung/char2-allgemein/claude/fable-a9-interpolation.md`, §4 und unmittelbar anschließendes (F12) in §5 (für Teilfrage 2 erforderlich).
- T: `erkundung/char2-allgemein/claude/chatgpt-a9-typ3.md`, §2.1.
- DQ: `erkundung/char2-allgemein/chatgpt-a9-uomega7-defektgerade.md`, insbesondere C2–C7, C12–C16 und §4.

**übernommen (Quelle)** — Die Gegenlesung OG übernimmt die SC/FE-Eingänge von SÄ, nicht deren erneute Herleitung. Wir verwenden insbesondere dim V=17, dim W=9, π₀:V→W surjektiv, V∞=ker π₀, B=(π₀,π₀T,π₀N), D=ker B=Fk, k≠0; W=F³⊗F³, uΩ=dim U′=7. Die Blockzerlegung X_P=P²⊗G_P hat 1≤dim G_P≤2, P₀=1, G_P⊆(P^[2])⊥. T,N sind blocktreu. Die Begleitmatrix C auf V⊕V hat die Basis (z_s,β_s z_s) der 34 Y-Stellen. Es gilt für M(x)=x²I+xT+N, Eβ=ker M(β), Hβ=(im π₀M(β))⊥, δβ=dim Hβ, mβ=dim Eβ:

\[
\sum\delta_\beta=11,\qquad m_\beta\ge 3\delta_\beta,\qquad
\sum(m_\beta-3\delta_\beta)=1.
\]

Die Summen laufen über tatsächliche Y-Eigenwerte, also mβ>0. SÄ §0 übernimmt ferner (G2)–(G6), insbesondere die direkte Zerlegung (U′)⊥=⊕β{(βχ,χ):χ∈Hβ}. (SÄ §0, F Satz C, OG §§1,7.)

**hergeleitet (Prosa)** — Alle folgenden neuen Rechnungen sind konditional auf diesen Rahmen. Das Aufzählungsprogramm ist exakt ganzzahlig; keine Feldsuche, kein Lean. Die Dateien der Leseliste wurden zunächst zur Abschnittsbestimmung vollständig abgerufen; mathematisch benutzt werden nur die oben angegebenen Stellen. Keine gesperrte Datei geöffnet, keine Repository-Änderung. Automatisch eingeblendeter früherer Gesprächskontext ist vorhanden, aber kein zusätzlicher mathematischer Eingang. Die spezielle Lieferform des Auftrags hat Vorrang vor den allgemeinen Commit-/PR-Anweisungen in CLAUDE.md.

## 1. Filter E: Eigenwertbudget für A₉

**hergeleitet (Prosa)** — Für Ω-Lifts gilt Bv_L=(0,q_L,p_L), Bẑ_L=(q_L,p_L,0). Setze Kβ=span{βv_L+ẑ_L}+D. Die Abbildung (q,p)↦(q,βq+p,βp) ist injektiv; also dim Kβ=8 und dim Kβ/D=7. Aus

\[
\pi_0M(\beta)(\beta v_L+\hat z_L)=\beta^2q_L+\beta(\beta q_L+p_L)+\beta p_L=0
\]

folgt M(β)Kβ⊆V∞. **Charakteristik 2:** Hier werden die beiden gleichen Summanden jeweils zu null; auch das Pluszeichen in M und in den B-Lifts ist die Char-2-Konvention. Für D ist die Aussage unmittelbar aus Bk=0. Dies ist F (F7)–(F8), eigens für y=1.

**hergeleitet (Prosa)** — dim im M=17−mβ und dim π₀ im M=9−δβ, somit dim(im M∩V∞)=8−mβ+δβ. Folglich dim(Kβ∩Eβ)≥mβ−δβ. Für eβ=dim(D∩Eβ) ist die Abbildung Kβ∩Eβ→Kβ/D vom Rang höchstens sieben und hat Kern D∩Eβ. Damit

\[
 m_\beta-\delta_\beta\le 7+e_\beta,\qquad 0\le e_\beta\le1. \tag{E1}
\]

Die Begleitmatrix ist in Char 2 C(v,w)=(w,Nv+Tw); ihre β-Eigenvektoren sind genau (v,βv) mit v∈Eβ. Für v∈D∩Eβ liegen diese in D⊕D. Verschiedene Eigenwerte liefern direkt summierende Räume (keine zusätzliche Charakteristikannahme). Deshalb Σeβ≤2. Mit εβ=mβ−3δβ erhält man

\[
 b_\beta:=\max(0,2\delta_\beta+\varepsilon_\beta-7)
 \le e_\beta\le1,\qquad \sum b_\beta\le2. \tag{E2}
\]

**hergeleitet (Prosa)** — E2 ist der Filter aus FA §4.1, ergänzt um die für dim D=1 wesentliche lokale Schranke. Ein gesättigter Korang δ≥5 oder ein Schlupfträger δ≥4 ist ausgeschlossen. Eine gesättigte Vierer-Korangklasse (4,12) erzwingt eβ=1. Sind zwei solche Klassen vorhanden, müssen beide verschiedene Wurzeln von K₂(x,1)=M(x)k sein. Subtraktion der beiden Nullgleichungen ergibt Tk=(β+γ)k und Nk=βγk (hier Char 2); also ρ=dim⟨k,Tk,Nk⟩=1. Die Summenschranke Σb≤2 streicht nach der lokalen Schranke kein weiteres Profil, weil drei gesättigte Vierer-Koränge bereits Σδ≥12 verlangen würden. Die Aussage mit zwei Wurzeln ist eine zusätzliche notwendige Typbedingung, kein Ausschluss des Profils.

## 2. Filter P: Produktrang

**hergeleitet (Prosa)** — Für jede Klasse β, nicht nur δ=1, definiere ℓ_s∈Hβ* durch ℓ_s(χ)=χ(βq_s+p_s), s∈Yβ. Aus der Brent-Identität (G4) in SÄ/OG folgt für u∈F³ und χ∈Hβ

\[
 u\otimes\chi=\sum_{s\in Y_\beta}P_s(u)\ell_s(\chi)\Gamma_s. \tag{P1}
\]

In der Einschränkung X↦X(1,β)ᵀ verschwinden die übrigen Y-Klassen und Ω durch (G1); u ist beliebig. **Charakteristik 2:** Das annihilierende Funktional ist (βχ,χ); die Formel βq+p=P⊗T_Ph für z_s=P²⊗h benutzt β+β=0 (S3). Der folgende Rangbeweis selbst ist charakteristikfrei.

Linear fortgesetzt ist (P1) eine Faktorisierung der Inklusion F³⊗Hβ→Ausgaberaum durch die mβ Zeilen P_s⊗ℓ_s. Deren Gesamtrang ist 3δβ. Für I⊆Yβ setze r_P(I)=dim span{P_s:s∈I}, r_ℓ(I)=dim span{ℓ_s:s∈I}. Das Teilsystem hat Rang höchstens r_P(I)r_ℓ(I), die restlichen Zeilen tragen höchstens mβ−|I| bei. Daher

\[
 |I|\le r_P(I)r_\ell(I)+\varepsilon_\beta. \tag{P2}
\]

Bei Sättigung sind die 3δβ Zeilen eine Basis; keine ist null. Insbesondere liegen auf jedem Punkt höchstens δβ+εβ, auf jeder Geraden höchstens 2δβ+εβ Stellen der Klasse (die Geradenschranke stimmt mit F11 überein). Bei mehreren Stellen am selben P gilt zusätzlich die lokale Schranke r_ℓ(I)≤dim G_P, da ℓ_s aus χ↦χ(P⊗T_Ph_s) entsteht. Die gesättigte Dreierklasse muss aus drei nichtkollinearen Punkten bestehen, wie S1–S3. Für δβ=0 ist der einzige mögliche Fall mβ=1, und P2 ist leer bis auf |I|≤1.

**hergeleitet (Prosa)** — Kein weiterer *reiner Zahlenfilter* folgt aus P2 mit den allein im Profil gespeicherten Angaben. Zur Kontrolle der Reichweite: Alle E-überlebenden Klassen haben höchstens zwölf Stellen. Man kann ihre 34 Plätze in Klassenreihenfolge auf zwei Reihen zu je 17 Plätzen verteilen; die Plätze i und i+17 gehören verschiedenen Klassen. Weise jedem solchen Paar einen verschiedenen Punkt P in allgemeiner Lage (keine drei kollinear) zu. Für jede positive δ-Klasse verteile die 3δ Pflichtplätze auf δ Dreiergruppen und weise den ℓ_s gruppenweise denselben Standardbasisvektor von F^δ zu; der eventuelle Schlupfplatz ist zusätzlich frei. Jede Dreiergruppe hat unabhängige P, also hat das abstrakte Produktsystem Rang 3δ. P2 ist erfüllt, auch bei höchstens zwei Stellen verschiedener Klassen pro Block. Dies ist über einem unendlichen Körper der Charakteristik 2 möglich; die Zahltypen-Aufzählung ist körperunabhängig und enthält keine Schranke an |F|.

**offen** — Diese Kontrolle ist ausdrücklich *kein* SC/FE-Modell: Sie realisiert weder ein gemeinsames Hβ⊆W*, noch konkrete h_s, T,N, D oder die Ω-Gleichungen. Sie zeigt lediglich, weshalb P2 mit frei gelassenen geometrischen Rängen nicht allein eine Multimenge von Paaren streicht. Weitere Ausschlüsse durch P2 brauchen zusätzliche geometrische Information, insbesondere über die gemeinsamen Korangräume und die lokalen Auswertungsränge. Die Tabelle markiert daher E-überlebende Typen als „übrig“, nicht als realisierbar.

## 3. Vollständigkeit der Aufzählung

**hergeleitet (Prosa)** — Genau eine Klasse trägt ε=1. Schreibe ihr Paar als (a,3a+1), a∈{0,…,11}. Alle übrigen Klassen haben Paare (d,3d), d≥1; eine gesättigte Nullklasse wäre keine tatsächliche Y-Klasse. Die übrigen d bilden eine gewöhnliche Partition p von 11−a. Umgekehrt erzeugt jedes (a;p) genau ein Profil mit den verlangten Summen; der Schlupfträger ist eindeutig, also keine Doppelerfassung. Insgesamt Σ_{n=0}^{11} p(n)=195. E2 lässt genau a≤3 und alle Teile d≤4 übrig. Es bleibt bei 83 Profilen, davon eines das Referenzprofil. 112 werden gestrichen (29+19+12+7 wegen eines gesättigten Korangs ≥5 bei a≤3, und 45 wegen a≥4). Die vollständige Tabelle einschließlich jedes einzelnen Profils steht im Anhang; sie ist gleichzeitig die Ausgabe der Aufzählung.

## 4. Teilfrage 2: fünf kleinste weitere Profile

**hergeleitet (Prosa)** — Da 83>20, greift die Abbruchregel. Unter Ausschluss des bereits bearbeiteten Referenzprofils gibt es genau ein weiteres Profil mit maximalem Korang 1; danach mehrere mit maximalem Korang 2. Für den Gleichstand wähle ich vier Typen, die alle drei möglichen Schlupfträger bei Maximal-Korang 2 und einmal zwei gesättigte Doppel-Koränge abdecken. Die übrigen 77 Profile werden nicht weiter untersucht. Die folgenden Werkzeuge werden nur auf diese fünf angewendet.

### 4.1 Übertragbare Teile der vorhandenen Resultate

**übernommen (Quelle)** — T (T8)/(T9) und DQ C16/§4: Jede gemeinsame Nullstelle β von K₂(x,1)=M(x)k ist ein tatsächlicher Eigenwert und jeder P∈K=supp k trägt mindestens eine β-Stelle; mβ≥|K|. Bei ρ=1 gibt es zwei verschiedene Wurzeln, |K|≥3 und |K|≤4 impliziert Kollinearität. Bei ρ=2 gibt es genau eine Wurzel und |K|≥5, K nichtkollinear (DQ §4 schließt die anderen Zweige aus). Bei ρ=3 gibt es keine. Für eine gesättigte Dreierklasse ist eβ=0: π₀z_s=P_s⊗h_s sind unabhängig (S20/OG §7). Eine Singletonklasse hat ebenfalls eβ=0 (π₀z_s≠0). Die Wurzeln können daher nur in anderen Klassen liegen.

**hergeleitet (Prosa)** — Für ein Profil mit n gesättigten Dreierklassen und R=34−3n restlichen Stellen lässt sich S15–S18 zählen, ohne die restlichen Klassen als Dreiecke zu behandeln. Sei Rang X₀=2, Q der gemeinsame Nullpunkt von g₁,g₂. Eine gute Dreierklasse besitzt außerhalb Q nur gemeinsame linke Zeilen (S4); die anderen b Klassen besitzen dort mindestens eine Typ-III-Stelle. S15 gilt für jede gute Dreierklasse einzeln und fordert g_γ(P)=0 am Partnerwert γ≠β. Gute Klassen können sich außerhalb Q nicht gegenseitig als Partner dienen. Jede nichtgute Dreierklasse bietet höchstens zwei Partnerplätze. Für eine andere Klasse beträgt die Kapazität höchstens ihre Stellenzahl: bei lokaler Multiplizität eins legt die gemeinsame linke Zeile den Partner eindeutig fest, bei Multiplizität zwei gibt es höchstens zwei andere Stellen am Block (OG §6). Somit

\[
 3(n-b)-4\le 2b+R,\quad
 b\ge\max(0,\lceil(6n-38)/5\rceil). \tag{A1}
\]

Fehlt Q als Y-Punkt, ist stattdessen b≥max(0,⌈(6n−34)/5⌉). Bei Rang X₀=1 benutze den gemeinsamen Nullort Q₀ (eine Gerade) und OG §7: jede gute Dreierklasse hat mindestens einen Punkt außerhalb Q₀ und braucht dort einen Partnerwert β₀=c/d, falls g₁=cg,g₂=dg, d≠0. Pro Partnerstelle höchstens ein Ursprung; falls d=0 gibt es keine gute Klasse. Mit Mmax=max mβ folgt in jedem Fall b≥max(0,n−Mmax). Dies ist nur eine grobe Kapazitätsschranke. Jeweils mindestens ⌈b/4⌉ nichtkommutierende Zweierblöcke außerhalb des gemeinsamen Nullorts; an diesen ist Υ_P|G_P nichtskalar (S18). **Charakteristik 2:** Die übernommenen lokalen S4–S15 beruhen auf S3, der Frobeniuskubik S9–S10 und der Partnerform γ=β+t; die Kapazitätsrechnung selbst nicht. Beim Anwenden von S7 gilt die von OG geforderte Normierung a_{L,0}=1; bei Typ II werden nur linke gemeinsame Zeilen benutzt.

**hergeleitet (Prosa)** — Auch die Determinantenrechnung aus S20 verallgemeinert sich *innerhalb A₉* ohne einen neuen Angriff auf das Referenzprofil. Wähle sieben Ω-Paare als Basis von U′ und benutze in V∞ die Basis (v₁,…,v₇,k). Setze Ψ_j(x)=M(x)(xv_j+ẑ_j), Dmat(x)=[Ψ₁,…,Ψ₇,K₂(x,1)]. Die Spaltengrade sind (3,…,3,2) mit Leitkoeffizientenmatrix I. Also det Dmat monisch vom Grad 23. F9 und die Gleichheit der Korangsumme mit dim(F¹⁸/U′)=11 erzwingen für jede Klasse Gleichheit in F9; die Klassenbilder modulo U′ summieren sich direkt. Wegen Bz_s=ιβ(q_s,p_s) gilt Kβ∩Eβ genau als Urbild von Πβ∩U′ unter Eβ→Πβ. Der Kern ist D∩Eβ. Daraus folgen

\[
 \dim(K_\beta\cap E_\beta)=m_\beta-\delta_\beta,
 \quad \dim\Pi_\beta=m_\beta-e_\beta,
 \quad \dim(\Pi_\beta\cap U')=m_\beta-\delta_\beta-e_\beta. \tag{A2}
\]

Der Korang von Dmat(β) ist daher 2δβ+εβ (auch für δ=0). Jeder solche Korang liefert mindestens dieselbe Nullstellenordnung der Determinante; ihre Summe ist 2·11+1=23. Folglich exakt

\[
 \det\mathrm{Dmat}(x)= (x+\beta_*)\prod_{\beta}(x+\beta)^{2\delta_\beta},
 \qquad(\det\mathrm{Dmat})'=\prod_\beta(x+\beta)^{2\delta_\beta}. \tag{A3}
\]

**Charakteristik 2:** Bei der Ableitung verschwinden alle Ableitungen der geraden Potenzen; x−β=x+β. Das ist eine allgemeine Form von S20, keine Beschränkung auf Dreierklassen. F12 verlangt zusätzlich für jede der drei unabhängigen Ω-Paarrelationen die entsprechende Relation der Ψ_L modulo den linearen Vielfachen von K₂; die Determinante allein erfasst diese blockweisen Bedingungen nicht. Insbesondere A3 ist mit allen 83 Zahlenprofilen verträglich und erzwingt weder a>0 noch ausschließlich δ=1.

### 4.2 Konkrete fünf Profile

**hergeleitet (Prosa)** — Tabelle: (a;p) wie §3, n=Anzahl der (1,3)-Klassen. In der Spalte b stehen die unteren Schranken für Rang X₀=2 (Q als Y-Punkt / kein Q als Y-Punkt) und nach dem Semikolon für Rang X₀=1. „Wurzelklassen“ sind die einzigen möglichen Orte einer gemeinsamen Nullstelle von K₂. Die Angaben sind notwendige Bedingungen, keine Existenzbehauptungen.

| Profil | n; R | Wurzelklassen und ρ nach T8/T9 | b nach A1 | Koränge Dmat an β |
|---|---:|---|---|---|
| I: (0;1^11) | 11; 1 | keine; nur ρ=3 | 6 / 7; 8 | 11×2, 1×1 |
| II: (0;2,1^9) | 9; 7 | (2,6); ρ=2 oder 3 | 4 / 4; 3 | 9×2, 1×4, 1×1 |
| III: (1;2,1^8) | 8; 10 | (2,6) oder (1,4); ρ=1,2,3; bei ρ=2 nur (2,6) | 2 / 3; 2 | 8×2, 1×4, 1×3 |
| IV: (2;1^9) | 9; 7 | (2,7); ρ=2 oder 3 | 4 / 4; 2 | 9×2, 1×5 |
| V: (0;2²,1^7) | 7; 13 | eine oder beide (2,6); ρ=1,2,3 | 1 / 2; 1 | 7×2, 2×4, 1×1 |

**hergeleitet (Prosa)** — Bei III mit ρ=1 müssen beide Wurzeln in den beiden Nichtdreierklassen liegen; dann 3≤|K|≤4 und K ist kollinear. Bei V mit ρ=1 liegen beide Wurzeln in den beiden Sechserklassen; |K|≤6. Für II, III, IV und V mit ρ=2 liegt die einzige Wurzel in einer Sechser- oder Siebenerklasse und 5≤|K|≤mβ. Für alle ρ=3-Zweige gilt |K|≥5 und K nichtkollinear, eβ=0 für alle β; jede defekte Gerade ist regulär und unmarkiert, trägt also keinen Zweierblock (DQ C13/C18). In Profil I braucht man damit zwar mindestens zwei nichtkommutierende Zweierblöcke außerhalb des gemeinsamen Nullorts, doch das widerspricht nicht der allgemeinen Blockkapazität (höchstens acht Zweierblöcke).

### 4.3 Genau fehlende Aussagen

**offen — I.** Die Singletonklasse β₀ hat Hβ₀=0 und nach A2 ihr nichtnulliges Paar (P⊗h, P⊗(β₀I+T_P)h) vollständig in U′; zugleich ist Dmat(β₀) von Korang eins, und K₂(β₀,1)≠0. Es fehlt eine *Singleton-Ausschlussaussage*: Ein solches einfaches Eigenpaar in U′ ist mit den zehn kubisch unisolventen Ω-Rahmen und den blockweisen F12-Relationen bei ρ=3 unvereinbar. Äquivalent als hinreichender Hebel: Im vorhandenen Rahmen mit ρ=3 kann eine einfache Nullstelle von det Dmat nicht δ=0 haben. Weder Satz C (F11 erlaubt m=1,δ=0) noch P2 (hier H=0) liefert dies; S1–S18 betreffen Dreierklassen und ergeben nur die oben gezählten nichtkommutierenden Blöcke.

**offen — II.** Eine Singleton-Ausschlussaussage auch für ρ=2 (mit Wurzel in der Sechserklasse) würde II mit erledigen. Alternativ fehlt ein Ausschluss der gesättigten Sechserklasse: ihr sechszeiliges Produktsystem auf F³⊗Hβ, dim Hβ=2, ist invertierbar, ihre Πβ∩U′ hat Dimension 4−eβ, eβ∈{0,1}; bei eβ=1 muss K an 5 oder 6 ihrer Punkte liegen. Gesucht ist ein Widerspruch dieser Basis- und Trägerbedingungen mit F12 und der gemeinsamen Ω-Kubik, nicht lediglich eine Verschärfung der maximalen Zahl kollinearer Stellen. S2 liefert keine Dreiecks-Dualbasis für sechs Formen auf einem Produktraum mit dim Hβ=2.

**offen — III.** Es fehlt dieselbe Sechserklassen-Ausschlussaussage unter dem zusätzlichen Viererklassen-Szenario S19 (eine freie Ausgaberichtung). Insbesondere im ρ=1-Zweig müssen beide Klassen den gesamten kollinearen K gemeinsam tragen. Nötig wäre entweder der Ausschluss einer solchen gemeinsamen Trägerkonfiguration mit den S19-Ausgabeformen oder ein allgemeinerer Ausschluss des gesättigten Korangs zwei; selbst ein Ausschluss nur des ρ=1-Zweigs würde ρ=2,3 offen lassen. T9 gestattet diese Größen, P2 lässt in der Sechserklasse bis zu vier Stellen auf einer Geraden zu. S15–S18 liefern hier nur die Partneruntergrenzen, nicht die Ausschlussaussage.

**offen — IV.** Hier gibt es keine gesättigte Sechserklasse und keinen Singleton. Es fehlt ein Ausschluss des *einmal ungesättigten Korangs zwei*: sieben Formen mit Gesamtrang sechs, jede Teilmenge erfüllt P2 mit ε=1. Analog S19 sei C:F³⊗Hβ→F⁷ die injektive Eingabematrix und R₀ die Inklusion; dann gilt J=R₀C⁻+Δ⊗α mit α die Bildhyperfläche von C annihilierend. Diese Normalform ist notwendig, aber keine Kopplung an F12; Πβ∩U′ hat Dimension 5−eβ. Bei ρ=2 trägt diese Klasse ganz K mit mindestens fünf Punkten, bei ρ=3 kein gemeinsamer Defekt-Eigenvektor. Es fehlt der Widerspruch zwischen dieser Rang-sechs-mit-einer-Zusatzrichtung-Normalform, den Ω-Rahmen und F12 für beide Defektränge. S19 selbst behandelt nur die Dimensionen 3 und 4, nicht 6 und 7; die angegebene Übertragung ist bloß lineare Algebra.

**offen — V.** Hier würde entweder ein Singleton-Ausschluss für alle drei möglichen ρ oder ein allgemeiner Ausschluss des gesättigten Korangs zwei genügen. Ein profilspezifischer Hebel wäre der Nachweis, dass zwei gesättigte Sechserklassen, jede mit einer Basis aus sechs Produktformen und dim(Πβ∩U′)=4−eβ, mit den drei Ω-Relationen (F12) nicht koexistieren können; im ρ=1-Zweig müssen beide zudem ganz K tragen. Das Eigenwertbudget lässt zwei Defektwurzeln zu, und P2 prüft nur je eine Klasse. Gerade die gemeinsame Kopplung der beiden Hβ und der beiden Produktbasen fehlt in S1–S20.

**hergeleitet (Prosa)** — Diese fehlenden Aussagen sind hinreichende Arbeitsziele, keine Behauptung, dass sie jeweils wahr sind oder dass jede denkbare Kombination vorhandener Werkzeuge erfolglos bleiben muss. Die Rechnungen reduzieren keines der fünf Profile auf das Referenzprofil. Insbesondere darf ein Korang zwei nicht einfach durch zwei Koränge eins ersetzt werden: β wäre derselbe Eigenwert und seine lokalen Linksnullräume und Ausgabespalten würden dabei verändert. Die Abbruchregel verlangt hier die Übergabe, nicht die Entwicklung eines neuen vollständigen Sechser-/Siebenerklassen-Angriffs.

## 5. Bilanz und Abbruch

**hergeleitet (Prosa)** — Filter E trägt mit der zusätzlichen Einzelklassenschranke; P trägt als geometrischer Filter, ist in einer reinen Profilaufzählung aber nicht weiter ausschließend. Die Liste ist vollständig für die verlangten Summenbedingungen. Die 83 übrig gebliebenen Profile sind nicht als möglich zertifiziert. Fünf weitere Profile wurden nach der Rangpriorität bearbeitet, die übrigen 77 und das bekannte Referenzprofil nicht. Keine Aussage zu A₁₀ oder A₁₁, keine Statusänderung. Gegenlesung insbesondere zu E1/E2, zum Gleichheitsargument A2, zur erweiterten Partnerkapazität A1 und zur Aufzählung erbeten.

## Anhang: Programm und vollständige Ausgabe (Profilliste)

**hergeleitet (Prosa)** — Notation in der Tabelle: Jede durch Semikolon getrennte Partition p ist ein einzelnes Profil (a;p); `4² 3` bedeutet zwei Teile 4 und einen Teil 3, also zwei Paare (4,12) und ein Paar (3,9), zusätzlich zum Schlupfpaar (a,3a+1). ∅ ist die leere Partition. Jede Tabellenzeile hat einen einheitlichen Filterbefund und eine gemeinsame Fundstelle. „E lokal“ bezeichnet E1/E2, „P offen“ bedeutet fehlende konkrete geometrische Ränge, nicht ein positives Realisierbarkeitsurteil. Der Referenztyp ist (1;1^10).

```python
from collections import Counter

def parts(n, hi=11):
    if n == 0:
        yield ()
    else:
        for d in range(min(n, hi), 0, -1):
            for p in parts(n-d, d):
                yield (d,) + p

def fmt(p):
    return ' '.join(str(d) + (f'^{c}' if c > 1 else '')
                    for d,c in sorted(Counter(p).items(), reverse=True)) or '∅'

total = keep = 0
for a in range(12):
    groups = {True: [], False: []}
    for p in parts(11-a):
        profile = [(a, 3*a+1)] + [(d, 3*d) for d in p]
        assert sum(d for d,m in profile) == 11
        assert sum(m for d,m in profile) == 34
        b = [max(0, m-d-7) for d,m in profile]
        ok = max(b) <= 1 and sum(b) <= 2
        assert ok == (a <= 3 and all(d <= 4 for d in p))
        groups[ok].append(fmt(p))
        total += 1
        keep += int(ok)
    for ok in (True, False):
        if groups[ok]:
            filt = 'E passiert; P offen' if ok else 'E lokal'
            result = 'übrig' if ok else 'ausgeschlossen'
            ref = 'E2, P2' if ok else 'E1–E2'
            print(f'| {a}; ' + '; '.join(groups[ok]) +
                  f' | {filt} | {result} ({len(groups[ok])}) | {ref} |')
print(f'Gesamt={total}, übrig={keep}, ausgeschlossen={total-keep}')
```

**Ausgabe (Python 3, exakt, keine Feldarithmetik):**

| Profil: a; p (je Semikolon eine Partition bei gleichem a) | Filter | Ergebnis (Anzahl) | Fundstelle |
|---|---|---|---|
| 0; 4^2 3; 4^2 2 1; 4^2 1^3; 4 3^2 1; 4 3 2^2; 4 3 2 1^2; 4 3 1^4; 4 2^3 1; 4 2^2 1^3; 4 2 1^5; 4 1^7; 3^3 2; 3^3 1^2; 3^2 2^2 1; 3^2 2 1^3; 3^2 1^5; 3 2^4; 3 2^3 1^2; 3 2^2 1^4; 3 2 1^6; 3 1^8; 2^5 1; 2^4 1^3; 2^3 1^5; 2^2 1^7; 2 1^9; 1^11 | E passiert; P offen | übrig (27) | E2, P2 |
| 0; 11; 10 1; 9 2; 9 1^2; 8 3; 8 2 1; 8 1^3; 7 4; 7 3 1; 7 2^2; 7 2 1^2; 7 1^4; 6 5; 6 4 1; 6 3 2; 6 3 1^2; 6 2^2 1; 6 2 1^3; 6 1^5; 5^2 1; 5 4 2; 5 4 1^2; 5 3^2; 5 3 2 1; 5 3 1^3; 5 2^3; 5 2^2 1^2; 5 2 1^4; 5 1^6 | E lokal | ausgeschlossen (29) | E1–E2 |
| 1; 4^2 2; 4^2 1^2; 4 3^2; 4 3 2 1; 4 3 1^3; 4 2^3; 4 2^2 1^2; 4 2 1^4; 4 1^6; 3^3 1; 3^2 2^2; 3^2 2 1^2; 3^2 1^4; 3 2^3 1; 3 2^2 1^3; 3 2 1^5; 3 1^7; 2^5; 2^4 1^2; 2^3 1^4; 2^2 1^6; 2 1^8; 1^10 | E passiert; P offen | übrig (23) | E2, P2 |
| 1; 10; 9 1; 8 2; 8 1^2; 7 3; 7 2 1; 7 1^3; 6 4; 6 3 1; 6 2^2; 6 2 1^2; 6 1^4; 5^2; 5 4 1; 5 3 2; 5 3 1^2; 5 2^2 1; 5 2 1^3; 5 1^5 | E lokal | ausgeschlossen (19) | E1–E2 |
| 2; 4^2 1; 4 3 2; 4 3 1^2; 4 2^2 1; 4 2 1^3; 4 1^5; 3^3; 3^2 2 1; 3^2 1^3; 3 2^3; 3 2^2 1^2; 3 2 1^4; 3 1^6; 2^4 1; 2^3 1^3; 2^2 1^5; 2 1^7; 1^9 | E passiert; P offen | übrig (18) | E2, P2 |
| 2; 9; 8 1; 7 2; 7 1^2; 6 3; 6 2 1; 6 1^3; 5 4; 5 3 1; 5 2^2; 5 2 1^2; 5 1^4 | E lokal | ausgeschlossen (12) | E1–E2 |
| 3; 4^2; 4 3 1; 4 2^2; 4 2 1^2; 4 1^4; 3^2 2; 3^2 1^2; 3 2^2 1; 3 2 1^3; 3 1^5; 2^4; 2^3 1^2; 2^2 1^4; 2 1^6; 1^8 | E passiert; P offen | übrig (15) | E2, P2 |
| 3; 8; 7 1; 6 2; 6 1^2; 5 3; 5 2 1; 5 1^3 | E lokal | ausgeschlossen (7) | E1–E2 |
| 4; 7; 6 1; 5 2; 5 1^2; 4 3; 4 2 1; 4 1^3; 3^2 1; 3 2^2; 3 2 1^2; 3 1^4; 2^3 1; 2^2 1^3; 2 1^5; 1^7 | E lokal | ausgeschlossen (15) | E1–E2 |
| 5; 6; 5 1; 4 2; 4 1^2; 3^2; 3 2 1; 3 1^3; 2^3; 2^2 1^2; 2 1^4; 1^6 | E lokal | ausgeschlossen (11) | E1–E2 |
| 6; 5; 4 1; 3 2; 3 1^2; 2^2 1; 2 1^3; 1^5 | E lokal | ausgeschlossen (7) | E1–E2 |
| 7; 4; 3 1; 2^2; 2 1^2; 1^4 | E lokal | ausgeschlossen (5) | E1–E2 |
| 8; 3; 2 1; 1^3 | E lokal | ausgeschlossen (3) | E1–E2 |
| 9; 2; 1^2 | E lokal | ausgeschlossen (2) | E1–E2 |
| 10; 1 | E lokal | ausgeschlossen (1) | E1–E2 |
| 11; ∅ | E lokal | ausgeschlossen (1) | E1–E2 |

Gesamt=195, übrig=83, ausgeschlossen=112
