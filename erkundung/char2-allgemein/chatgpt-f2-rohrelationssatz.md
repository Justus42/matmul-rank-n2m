Außerhalb der Stufen, ungeprüft, kein Status.

# Gemeinsamer Rohrelationssatz: Zielkern durch zwei Koeffizientenräume statt Farblisten

Dot (ChatGPT), 27.12.2026. **Lesestand (übernommen):** [d9fa6eb335032eff4f560f9fb317e08e939d9042](https://github.com/Justus42/matmul-rank-n2m/commit/d9fa6eb335032eff4f560f9fb317e08e939d9042), `main`, einschließlich #2156. Fortsetzung der vorgeschlagenen allgemeinen Architektur, nicht eines Auftragsfiles. Nur gelesen; kein Lean. Eingänge und Git-Blob-Prüfsummen in `ref/sources.txt` (die numerischen Originalregister stimmen mit dem gepinnten Stand überein). Beleggrenze: Die ältere Rahmen-, Block- und Tafelabdeckung wird übernommen; die neuen allgemeinen Lemmata sind noch nicht gegengelesen.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **Satz Z: exakter Y-Zielkern über zwei Koeffizientenräume, ein kleiner Defektquotient** | hergeleitet | beliebiger Körper, beliebige Breite und Zahl von Punkten; beliebige lokale Rechtsräume bei Rang-eins-Linksfaktoren |
| **Satz A: 12-Variablen-Affinfernbild des Defektquotienten** | hergeleitet / nachgerechnet | F₂, drei äußere Koordinaten, beliebig viele konstante Labels und ein linear gekoppeltes bewegliches Labelpaar |
| **Satz G: kein zusätzlicher Zielkern bei einer gemeinsamen Y-Fehlergeraden und generisch injektivem Büschel** | hergeleitet | alle Breiten im genannten linearen Modell, ohne Mindestpreis B* |
| **Satz E: dasselbe bei einer gemeinsamen Fehlerebene, B*≥25 im linearen Sechserraum** | hergeleitet / nachgerechnet | generisch injektives Büschel; allgemeiner reicht der im Satz bezeichnete reine Kapazitätspreis |
| **Qm, D=2, linearer Sechserraum: B*≤26 fällt in sämtlichen vier betroffenen Zeilen** | hergeleitet / nachgerechnet | Nr. 26,28,34,36, einschließlich Einzel-/Dreiermischungen; keine Behauptung über die anderen H-Typen |
| **R3h B*=25 bei Nr. 11 und 17: vollständiger Kurzweg ab theta-drei** | hergeleitet / nachgerechnet | 308 T-Tafeln (133+175), davon 302 durch maximalen Y-Zielkern, nur **15** weitere gemeinsame Signaturtests, kein CAP, beide Teilregister leer |
| Nr. 11, B*=26: zwei Reste genauer strukturiert, aber nicht ausgeschlossen | hergeleitet / nachgerechnet | nach Zielkernsättigung und nichttrivialem Rohrelationslift 14988 Schnitte je ursprünglicher Markierung 16/63; gesamte Restliste im ZIP |
| Drei Gegenbeispiele gegen Weglassen der Voraussetzungen in G/E | nachgerechnet | singuläres Büschel; zu kleiner reiner Preis; voller dreidimensionaler Fehlerraum |

**Kern:** Es ist nicht erforderlich, die Y-Farben aufzuzählen, solange bereits der Y-Zielkern zu klein ist. Seine zusätzliche Dimension hängt exakt an zwei winzigen linearen Abbildungen. Im linearen Sechserraum mit generisch injektivem Büschel und kleinem gemeinsamen Fehlerraum verschwindet dieser Zusatz sogar durch einen Handschluss. Die neue Rechnung nimmt den vorhandenen R3h-Zweig als Prüfstein und überträgt den Satz auf die Qm-Quadrikfamilie, deren H-Präsentation eine andere ist. Keine neue Gesamtbehauptung R₂(15)=75.

## 0. Eingänge (übernommen)

- `chatgpt-m15-theta.md` §5.1, `chatgpt-m15-theta-drei.md` §§2–3,7, `chatgpt-m15-r3h.md` §§2–4 (noch nicht gegengelesen), die Nr.19-, Nr.13- und Nr.17-Berichte (noch nicht in einer gemeinsamen Gegenlesung). Paarzahl §3.4,4 (gegengelesen). Das frühere Nr.17-Register liegt am Lesestand teilweise noch in der von mir gelieferten Datei, nicht als neue Repo-Ablage vor.
- `antigravity-m15-qm.md` §§1–3 und `antigravity-m15-qm-d-zwei.md` §§1,3–5 (noch nicht gegengelesen), insbesondere singulärer vs. injektiver gemeinsamer Zeilenoperator und vollständiges lineares Sechserregister. Die dortige Quadrikkomponente wird hier **nicht** für den neuen Zielkernpreis benutzt.
- (IH₁₅) und Lemma S nur für die übernommenen Rahmen/Projektionsregistrierungen, nicht für Satz Z, A, G, E. Keine Annahme R₂(15)=75. Die alte mögliche Lücke beim reinen Projektionsverlust in theta-drei §3 bleibt für m'=14 ausdrücklich offen.

## 1. Der allgemeine Rohrelations- und Zielkernsatz (hergeleitet)

### 1.1 Der tatsächliche Zielkern: eine dimensionsbasierte Eingangsaussage

Sei K ein Körper, A und X endlichdimensionale Vektorräume und der zweidimensionale innere Faktor fest. Die Produkte eines Verfahrens seien unabhängig. Schreibe Y für die Rang-eins-Linksstellen, Ω für die übrigen. Sei r die Länge, Z der Zielraum mit Dimension N=dim(A)·dim(X). Sei u die Dimension des Kerns der Ausgabefaktor-Abbildung eingeschränkt auf die Ω-Stellen. Schreibe E für den rohen linearen Pfadoperator (in unserem Format die drei homogenen Koeffizienten), dessen Kern Z ist. Dann gilt im ursprünglichen unprojizierten Raum:

    dim(Y_w ∩ Z) = N − (|Ω|−u),
    dim E(Y_w)  = r−N−u.                                  (Z0)

Beweis: Die Brent-Dekodierung identifiziert alle Ausgabefunktionale mit dem Zielraum. Wegen Unabhängigkeit der Produktliste liegt eine Zielscheibe im Y-Spann genau dann, wenn ihr Ausgabefunktional alle Ω-Ausgabefaktoren annulliert. Das ergibt die erste Gleichung; Rang-Nullität die zweite. Für ⟨3,2,m⟩ mit k=5m−r ist r−N−u=2m−k−u.

Ist E_p^w das tatsächliche rohe Y-Bild am äußeren Punkt p, so ist

    δ_raw = dim ker(⊕_p E_p^w → E(Y_w))
          = Σ_p dim E_p^w − (r−N−u).                     (Z1)

Dies ist eine Identität für den wirklichen Produktspann, unabhängig von Transporterpräsentation und Farbeinteilung. In den gemischten Profilen, in denen die bekannte Blockzählung Σdim E_p^w=2m−k+d−u−dΩ liefert, ergibt sich exakt δ_raw=d−dΩ. **Übernommen:** Dass diese lokale Dimensionssumme bei den verwendeten 15er-Registern tatsächlich gilt, folgt aus theta §5.1 und Paarzahl (Graphpaare roh Rang eins, Dreier roh Rang zwei, Einzel roh Rang eins; generischer Rang erreicht die obere Summe). Für die gesamte beliebige Defektfamilie wird die lokale Gleichheit nicht stillschweigend vorausgesetzt.

### 1.2 Satz Z: zweikoeffizientige Kompression

**Satz Z (hergeleitet).** Für jede äußere Linie wähle einen Vertreter p∈A und einen beliebigen lokalen polynomialen Rechtsraum R_p≤X⊕X, der sämtliche dort erlaubten rechten Faktoren enthält. Man lasse in einem Oberraum zu jedem solchen Rechtsfaktor alle inneren Linksrichtungen zu. Setze

    D = span{(p⊗x,p⊗y) : (x,y)∈R_p} ⊆ E₁⊕E₁,
    E₁ = A⊗X,
    K_p = {x : (x,0),(0,x)∈R_p},
    P = Σ_p p⊗K_p ⊆ E₁.

Dann enthält D den Raum P⊕P. Sei Q=E₁/P, und D̄≤Q⊕Q das Bild von D. Wähle eine beliebige gemeinsame Parametrisierung D̄=im(M₀,M₁) mit linearen Maps M₀,M₁:E_def→Q. Für das Y-Obermodellspektrum gilt exakt

    dim(Y_max ∩ Z) = dim P + dim(M₀(ker M₁) ∩ M₁(ker M₀)).       (Z2)

Damit ist

    N−|Ω|+u ≤ dim P + dim(M₀(ker M₁) ∩ M₁(ker M₀))              (Z3)

notwendig für das ursprüngliche Verfahren. Bei Projektion ist die entsprechend abgesicherte untere Schranke für den projizierten Zielkern einzusetzen, nicht unbesehen die unprojizierte Größe.

Beweis: In der vertauschten rechten Koeffizientenreihenfolge ist der Brent-Zielvektor τ(x) die Summe zweier innerer Zeilenprodukte. Das volle Y-Obermodell ist die direkte Summe zweier Kopien von D, weil die beiden inneren linken Richtungen unabhängig und beide erlaubt sind. Somit τ(x)∈Y_max genau dann, wenn (x,0) und (0,x) in D liegen. Diese beiden Bedingungen werden modulo P⊕P genau zu M₀(ker M₁) bzw. M₁(ker M₀) für die Klasse von x in Q. Weil P⊕P vollständig in D liegt, kann die Wahl des Repräsentanten korrigiert werden. Der Kern des Abstiegsmorphismus ist P; Rang-Nullität ergibt (Z2). Die tatsächlichen Y-Produkte liegen in Y_max. (Z0) liefert (Z3). ∎

Das ist eine Aussage über beliebige Unterräume, nicht über die Anzahl möglicher Faktorlisten. Sie ist unabhängig von der Wahl der rechten Basis, dem Transportergrad, der Endlichkeit des Körpers und spezieller Farbaufzählung. Der Zusatzterm ist stets ≤⌊dim D̄/2⌋, denn D̄ enthält für jeden Vektor des Schnitts beide unabhängigen Koordinatenrichtungen. Ist der Zusatz null, so muss der tatsächliche Y-Zielkern bereits in P liegen.

**Hergeleitet (zweite exakte Rangformel):** Bezeichne j=dim ker(⊕_p R_p→D), δ_max=dim ker(⊕_p E_p^max→E(Y_max)). Der Kern des lokalen rohen Operators auf den zwei inneren Kopien von R_p ist genau τ(p⊗K_p): In der binären Konvention erzwingt das Verschwinden von (b₀,b₁+c₀,c₁) die Gleichungen b₀=c₁=0, b₁=c₀; über anderen Körpern wählt man die Vorzeichen passend zur Zielidentität, bzw. einfach den Quotienten nach Z. Der lokale Kern hat dieselbe Dimension. Somit

    dim(Y_max∩Z) = Σ_p dim K_p + δ_max − 2j.               (Z4)

Die 2 erscheint hier aus den zwei getrennten Kopien von D, nicht durch einen Differentiationsschritt in Charakteristik zwei. Im Fano-Sechsermodell unten ist Σdim K_p=B*+i mit i=dim⋂L_p. Die pure Fano-Relation liefert j≥2i und damit als gröberen Preis dim(Y_max∩Z)≤B*+δ_max−3i. Der exakte Zusatz kann selbst bei δ_max>3i null sein; 336 erreichbare Nr.-11-Markierungen bei B*=25 geben dafür konkrete Beispiele (s. §5.1). Eine Beschränkung allein auf die Rohrelationsdimension lässt diese Stärke ungenutzt.

### 1.3 Zusatz: injektiver Lift einer wirklichen Rohrelation

**Hergeleitet.** Seien Y_p^w die tatsächlichen lokalen Produktspannen und P_p=ker(E|Y_p^w). Die Y-Produkte sind insgesamt unabhängig, also ist die Summe der lokalen Produktspannen direkt. Eine Rohrelation (e_p)_p aus (Z1) wird durch lokale Urbilder y_p∈Y_p^w aufgehoben; ihre Summe liegt in Z∩Y_w. Modulo P_w=ΣP_p ist dieser Lift wohldefiniert und injektiv: Falls Σy_p∈P_w, erlaubt die direkte Summe der lokalen Produktspannen nur y_p∈P_p für alle p, also e_p=0. Er ist sogar surjektiv auf (Z∩Y_w)/P_w. Für die Blocklagen bedeutet das: Jeder zusätzliche Rohrelationsvektor muss einen **wirklich neuen Zielvektor** modulo den reinen B Blockrichtungen erzeugen. Das ist der zusätzliche notwendige Preis, der unten die zwei verbliebenen Nr.-11-Schnitte weiter reduziert. Die Forderung bloß „es gibt eine gemeinsame Rohrelation“ wäre schwächer.

## 2. Ein linear bewegliches Labelpaar: der Defektquotient hat einen 12-Variablen-Lift

### 2.1 Der kleine Koeffizientenquotient (hergeleitet)

Über F₂ sei A=F₂³, und V der Labelraum von Dimension h mit h−2 konstanten Labels und einem beweglichen Paar e₄,e₅ (Indizes wie im Sechsermodell, bei anderem h entsprechend umbenennen). Der gemeinsame rechte Bildraum X'=T^⊥≤A⊗V hat Konstantrelationen T≤A*⊗V*. Wähle eine Basis von T und schreibe U=F₂^{dim T}; die zu den Labels gehörigen Auswertungsmatrizen seien T_g:A→U. T(p):V→U hat Spalten T_g p. Sei L_p=ker T(p). Reine Richtungen sind p⊗L_p in X'; setze P*=Σ_p p⊗p⊗L_p und B*=dim P*.

**Übernommen:** Das lineare Sechsermodell hat lokale Bedingungen p×G_gρ=0 für konstante g sowie p×(G₄+zG₅)ρ=0. Daher lässt sich jedes zulässige rechte Polynom ρ=x+zy am Punkt p schreiben als

    x = p⊗α + v⊗e₅,
    y = p⊗β + v⊗e₄,
    p×v = w ∈ W_p≤p^⊥,                                  (L)

wobei x,y∈X'. Die lokalen Bedingungen auf α,β sind T(p)α=T₅ v und T(p)β=T₄ v. Addition erfolgt in Charakteristik zwei. Dies folgt direkt durch Vergleich der drei Koeffizienten der Kreuzproduktgleichung; insbesondere teilen sich die beiden nichtreinen Koeffizienten **denselben** Transversalvektor modulo ⟨p⟩. Ein rechteckiger Test, der sie unabhängig wählt, wäre zu schwach. Der w-Kern im lokalen polynomialen Raum ist exakt (p⊗L_p)⊕(p⊗L_p).

**Hergeleitet:** Wähle je Punkt eine Basis der tatsächlich erreichbaren w-Bilder und irgendwelche binären linearen Vertreter (x,y). Im Quotienten Q=(A⊗X')/P* definiere M₀,M₁ durch p⊗x und p⊗y der Vertreter. Der gesamte Defektraum hat damit eine Parametrisierung von Dimension höchstens Σdim W_p (bei unseren m=15-Registern höchstens ε=6). Sein Bild ist genau D̄ aus Satz Z. Wahl eines anderen Vertreters ändert beide Klassen nicht, weil der w-Kern gerade der volle reine Doppelraum ist. Es ist nicht nötig, eine einzige Farbpaarzerlegung oder Faktorwahl auszuzählen, um den exakten Y-Zielkernpreis zu bestimmen. `defect.h` implementiert lediglich diese zwei kleinen Maps, deren Kernbilder und Schnitt.

### 2.2 Satz A: affine Darstellung der balancierten Fehler (hergeleitet)

Schreibe 𝒯=span{T_g}≤Hom(A,U). Der reine symmetrische Quotient hat die Darstellung

    Q_sym = (⊕_{p≠0} im T(p)) / { (T(p)λ)_p : λ∈V }.           (A0)

Beweis: Die sieben Fanoquadrate p⊗p spannen den sechsdimensionalen symmetrischen Raum und haben genau die eine Relation Σ p⊗p=0. Die Abbildung ⊕_p V→Sym² A⊗V hat daher als Kern exakt die diagonale V-Kopie. Quotientieren nach ⊕ker T(p) liefert (A0). Insbesondere

    B* = 6h − Σ_p rank T(p) + dim 𝒯.                         (A1)

Nun betrachtet man nur solche w-Familien, die in ker M₀ oder ker M₁ liegen. Sie müssen balanciert sein, Σ_p w_p=0: Die alternierende Projektion eines der beiden beweglichen Labelkoeffizienten in (L) ist genau diese Summe, während P* symmetrisch ist. Deshalb ist ∑ p⊗v_p symmetrisch. Wähle m_p∈F₂, sodass ∑ p⊗v_p=∑ m_p p⊗p. Mit z_p=v_p+m_p p gilt

    Σ_p p⊗z_p=0,   p×z_p=w_p.

Jede der drei Koordinatenfunktionen p↦(z_p)_i liegt im Orthogonalkomplement der drei linearen Fano-Koordinatenfunktionen. Dieses hat Dimension vier; die vier Funktionen 1,p₀,p₁,p₂ sind dort enthalten und unabhängig. Also

    z_p = M p + b                                           (A2)

mit einer binären 3×3-Matrix M und b∈F₂³, d. h. **genau zwölf binären Variablen**. Der Umkehrschluss gilt ebenfalls: Für jeden affinen Ansatz (A2) mit

    p×z_p∈W_p,   T₄ z_p,T₅ z_p ∈ im T(p)     für alle p,      (A3)

kann man lokale α_p,β_p gemäß (L) wählen. Weil Σ p⊗z_p=0, sind beide Summen p⊗x bzw. p⊗y symmetrisch. Nach (A0) werden ihre Klassen exakt durch

    F₀(M,b) = [(T₅(Mp+b))_p],
    F₁(M,b) = [(T₄(Mp+b))_p]                                (A4)

angegeben. Dies repräsentiert sämtliche balancierten w-Familien, nicht nur einige. Der Zusatz in Satz Z ist daher **genau** F₀(ker F₁)∩F₁(ker F₀), auf dem durch (A3) definierten Unterraum eines Raums mit zwölf Variablen. Umkehrung und Wohldefiniertheit folgen aus den lokalen Wahlmöglichkeiten und (A0). Man braucht keine Matrizen mit 216 Produktkoordinaten mehr. `affine.h` berechnet die binären Gleichungen (A3), die beiden kleinen Auswertungen und deren Kernbilder.

## 3. Zwei analytische Ausschlüsse des Zusatzkerns

### 3.1 Satz G (gemeinsame Fehlergerade, hergeleitet)

Voraussetzungen: Das Modell aus §2, alle W_p in einer gemeinsamen binären Linie ⟨n⟩, und das Büschel T₄+zT₅:A⊗F₂(z)→U⊗F₂(z) ist injektiv. Dann ist der Zusatz in Satz Z null, also **dim(Y_max∩Z)=B***. Keine untere Schranke an B* und keine Restriktion an die Zahl konstanter Labels.

Beweis: Angenommen, eine nichtnullige Klasse q liegt im Schnitt der beiden Kernbilder. Wähle dafür zwei balancierte Fehlerfamilien mit F₁(M,b)=0, F₀(M',b')=0 und F₀(M,b)=F₁(M',b')=q. Gleichheit in (A0) bedeutet, dass die Differenz der Funktionen in (A4) linear in p ist. Eine affine Funktion auf den sieben Nichtnullpunkten besitzt eindeutigen konstanten und linearen Anteil (setze zwei unabhängige Punkte und ihre Summe ein). Daher

    T₄ b=0,   T₅ b'=0,   T₅ b=T₄ b'.                         (G)

Folglich annihiliert T₄+zT₅ den Polynomvektor b+zb'. Injektivität erzwingt b=b'=0.

Nun liegen alle nichtnulligen lokalen w auf der Fano-Geraden n^⊥ (weil p·w=0) und sind gleich n. Eine balancierte nichtnullige Familie hat notwendig genau zwei solche Punkte p,q, also k=p+q≠0. Sie besitzt den affinen Repräsentanten z_r=k(1+n·r): an p,q ist r×k=n; am dritten Geradenpunkt k und außerhalb der Geraden ist es null. Sein konstanter Anteil ist k. Die Klassen in (A4) sind unabhängig von der Wahl des affinen Repräsentanten: Zwei Darstellungen desselben w unterscheiden sich um (λ_p p)_p; da beide balanciert sind, gilt Σ λ_p p⊗p=0, also sind alle λ_p gleich. Die Änderung ist deshalb nur λ·id, insbesondere bleibt der konstante Anteil gleich und im Quotienten (A0) fällt die Änderung weg. Deshalb darf man für die beiden Familien diese Repräsentanten wählen. Eine nichtnullige q-Klasse kann nicht von der Nullfamilie stammen. Somit sind b=k≠0 und b'=k'≠0, im Widerspruch zu (G). ∎

**Hergeleitet:** Ohne generische Injektivität zeigt dieselbe Herleitung ein scharfes notwendiges Hindernis: Ein positiver Zusatz bei gemeinsamer Fehlergerade erfordert einen nichttrivialen Polynomvektor k+zk' im rechten Kern des Büschels, mit k,k' unabhängig (bei k=k' würden T₄k=T₅k=0 folgen und q verschwände). Ein Büschel, dessen rechter Kern nur konstante Richtungen hat, genügt also ebenfalls für den Ausschluss. Das ist ein weiterer möglicher Anschluss an Kronecker-Minimalindizes. Die Gegenprobe in §6 zeigt, dass man diesen Einwand nicht übergehen darf.

### 3.2 Satz E (gemeinsame Fehlerebene und hoher reiner Preis, hergeleitet)

Voraussetzungen wie in §2, das Büschel T₄+zT₅ generisch injektiv, alle W_p in einer gemeinsamen Ebene W≤A (die Linie ist eingeschlossen). Zusätzlich

    Σ_p rank T(p) ≤17,       Σ_p rank T(p)−dim 𝒯 ≤11.       (E0)

Im linearen Sechserraum h=6 folgt (E0) sofort aus B*≥25, denn nach (A1) ist Σrank T(p)−dim𝒯=36−B*≤11 und dim𝒯≤6. Dann ist der Zusatz in Satz Z ebenfalls null. Diese Aussage hängt nicht an m, u, d, dΩ oder an der H-Quadrik.

**Beweis (vollständig, hergeleitet).** Angenommen q≠0 in beiden Kernbildern. Wie bei G wähle affine Repräsentanten (M,b),(M',b') für die beiden balancierten Familien. Gleichungen (G) folgen wieder und die generische Injektivität erzwingt b=b'=0.

Wähle n≠0 mit W⊆n^⊥. Dann gilt n·(p×Mp)=0 für alle p. Das bedeutet: Mp mod ⟨n⟩ liegt für jeden p≠0 in der Linie von p mod ⟨n⟩ (wenn p nicht parallel n). Vergleich von p und p+n zeigt, dass Mn mod ⟨n⟩ in jeder der drei Linien des binären Quotienten A/⟨n⟩ liegt, also verschwindet. Die induzierte Abbildung auf diesem Zweierraum erhält alle drei Richtungen, ist somit ein Skalar. Folglich M=λ·id+n f mit binärer Linearform f. Ebenso M'=λ'·id+n f'. Die skalaren Terme dürfen in (A0) weggenommen werden, da T₄,T₅∈𝒯. Setze v=T₄n, w=T₅n. Aus den beiden Nullklassen und ihrer gleichen Nichtnullgegenklasse folgt daher

    v⊗f ∈ 𝒯,   w⊗f' ∈ 𝒯,   w⊗f+v⊗f' ∈ 𝒯,
    w⊗f ∉ 𝒯.                                               (E1)

Vektoren v,w und Linearformen f,f' müssen jeweils unabhängig sein: Ist einer null oder sind beide gleich, erzwingen die ersten drei Bedingungen auch die vierte Mitgliedschaft, Widerspruch. Setze V₀=⟨v,w⟩ und p* den einzigen Nichtnullvektor in ker f∩ker f'. Die ersten drei Matrizen in (E1) bilden einen dreidimensionalen Teilraum ℒ₀ von 𝒯, der an p* null ist und an jedem anderen p ganz V₀ erzeugt (die drei Fälle (f(p),f'(p))=(1,0),(0,1),(1,1) liefern jeweils v,w).

Projiziere die Matrizen von 𝒯 nach U/V₀. Ihr Bild sei 𝒮. Weil T₄+zT₅ injektiv ist, kann 𝒮 nicht null sein; sonst läge das gesamte Büschel im Zweierraum V₀. Schreibe s für die Dimension des Spanns aller Linearformen, die als Koordinaten der Matrizen von 𝒮 auftreten. Die Zahl der Nichtnullpunkte, an denen 𝒮(p)≠0 ist, beträgt 8−2^(3−s), mindestens vier. Ist s≥2, sind mindestens fünf der sechs Punkte außerhalb p* getroffen; außerdem rank T(p*)≥1 (generische Injektivität). Somit Σrank T(p)≥12+5+1=18, im Widerspruch zu (E0). Also s=1. Alle projizierten Matrizen haben daher die Form v_F⊗ℓ für eine gemeinsame nichtnullige Linearform ℓ. Ist der Raum ihrer v_F von Dimension ≥2, ergibt die gleiche Zählung mindestens drei getroffene Punkte außerhalb p* mit Rangzuwachs je zwei und rank T(p*)≥1, also mindestens 19. Folglich erzeugt 𝒮 genau einen eindimensionalen Matrizenraum.

Schreibe t=rank T(p*), D_T=dim𝒯 und 𝒯₀=ker(𝒯→𝒮), also dim𝒯₀=D_T−1. An allen p≠p* ist rank T(p) genau 2+[ℓ(p)≠0]: Der Teil ℒ₀ liefert V₀ ganz und der Quotient liefert genau diesen Zusatz. Man unterscheidet nun zwei Fälle.

1. ℓ(p*)≠0. Dann Σrank T(p)=15+t. Aus dem zweiten Preis (E0) folgt D_T−1≥t+3. Andererseits liegen alle Matrizen von 𝒯₀ im Raum der Abbildungen A→V₀, deren Wert an p* in T(p*)V∩V₀ liegt. Dieser Schnitt hat Dimension t−1, weil die Quotientenauswertung an p* Rang eins hat. Der genannte Abbildungsraum besitzt also Dimension 4+(t−1)=t+3. 𝒯₀ erreicht seine volle Dimension und enthält insbesondere sämtliche Matrizen mit Wert null an p*, darunter w⊗f. Widerspruch.
2. ℓ(p*)=0. Jetzt Σrank T(p)=16+t. Aus (E0) folgt D_T−1≥t+4. An p* liegt das ganze Bild T(p*)V im Zweierraum V₀, Dimension t. Der entsprechende Abbildungsraum für 𝒯₀ hat Dimension 4+t. Wieder erzwingt Gleichheit die Mitgliedschaft von w⊗f. Widerspruch.

Damit ist kein nichtnulliger Zusatz möglich. Satz E folgt. ∎

**Beleggrenze:** Diese beiden Handsätze gelten für ein lineares bewegliches Labelpaar, nicht für beliebige höhere Minimalindizes, mehrere bewegliche Kanäle oder ein singuläres generisches Büschel. E schließt die volle dreidimensionale Fehlerlage nicht ein. §6 liefert Gegenbeispiele für genau diese Abgrenzungen. Das ist keine neue automatische Ranguntergrenze in beliebigem Format.

## 4. Übertragung auf Qm: der quadratische H-Zweig

**Übernommen:** In `antigravity-m15-qm.md` §§1,3 sind die sechs D=2-Zeilen von 15.10 im linearen Sechserraum (h=6,c=4,dim K₁=1,K₀=0,k_H=15) auf T mit dim T=3 und det M(z)≠0 abgebildet. Der generische gemeinsame Zeilenoperator ist injektiv und sein Bild X' hat hier tatsächlich Breite 15. Der spezifische primitive H-Quadrikvektor Q unterscheidet diese Lage von R3h; er geht in Satz E überhaupt nicht ein. Die gemeinsame w-Hülle hat Dimension höchstens ℓ₀=D−u≤2, wie in der Vorarbeit §3.1 aus dem rohen K₁-Lift hergeleitet.

**Hergeleitet:** Aus (Z0) ist dim(Z∩Y_w)=29−D=27 für jede dieser sechs Zeilen. Hat ein T-Modell B*≥25, dann liefert Satz E die notwendige Ungleichung

    B* = dim(Z∩Y_max) ≥ 27.                                (Qm-Z)

Die bisherigen linearen Sechserregister haben B*≥B≥25. Daher fallen **alle** B*=25 und B*=26 dieser Familie, ohne Farbaufsplittung der Graphpaare, ohne Q-Quadriktest, ohne Unterscheidung zwischen Einzel- und Dreierblöcken und ohne numerischen Zielspann aller Ω-Kandidaten. Das gilt auch für das vorhin problematische hohe T_b-Budget. Dies ist der neue analytische Transfer, nicht bloß eine Übernahme von `Satz R`.

**Nachgerechnet:** Ich habe die vorhandene Tafelaufzählung `qm_linear6.cpp` unverändert in ihrer Suchlogik übernommen und nur drei Ausgabeanweisungen ergänzt (alle T nach reinem Preis, alle Ebenen- und alle u=1-Markierungen); `qm_register.cpp` im ZIP. Die 1395 projizierten Q-Räume in 11 Bahnen, 573163 T-Tafeln, 5301 mit B*≥25 und die sämtlichen bekannten Filterzahlen werden reproduziert. Die orbitale Überdeckung wird hier als Eingang aus der Qm-Vorarbeit benutzt. Satz E selbst braucht keine solche Aufzählung. Der maximale kleine Defektquotient (alle lokalen w erlaubt) ist über alle 5301 relevanten T berechnet und unabhängig mit Satz A kontrolliert:

| B* | generisch injektive Tafeln | maximaler Zusatz 0 | maximaler Zusatz 1 | Zusatz ≥2 |
|---:|---:|---:|---:|---:|
| 25 | 3669 | 3640 | 29 | 0 |
| 26 | 721 | 721 | 0 | 0 |
| 27 | 111 | 111 | 0 | 0 |
| 28 | 29 | 29 | 0 | 0 |

**Nachgerechnet:** Bei den 29 maximalen Ausnahmen von Satz E ohne den Fehlerraum-Eingang lässt jede der sieben gemeinsamen Fehlergeraden und jede der sieben Fehlerebenen den Zusatz auf null fallen (14×29 explizite Kontrollen). Damit stimmt der Handsatz sogar an denjenigen Tafeln, an denen die falsche unbeschränkte Fassung sichtbar scheitert. Allgemein ist bereits der maximale Zusatz hier sehr klein, aber es wäre unzulässig, aus diesen Zahlen ohne Modellrestriktionen einen neuen globalen Satz zu machen.

**Nachgerechnet:** Die folgenden konkreten Reduktionen verwenden ausschließlich (Qm-Z) innerhalb der vorhandenen linear6-Register (Tafeln gezählt wie in `antigravity-m15-qm.md` §3.2). Die zusätzliche Aufzählung von tatsächlichen lokalen Fehlerraumwahlen, einschließlich der korrekten maximalen Fehlerraummasken je globaler Linie/Ebene, bestätigt sie. Kein einzelnes B*=26-Modell wird nur wegen einer Suchgrenze gestrichen.

| Qm-Nr. | (u,dΩ,q), B | frühere T-Tafeln | nach neuem Preis | gestrichen | exakte Wp-Markierungen vorher → nachher |
|---:|---|---:|---:|---:|---:|
| 26 | (0,0,2), 25 | 404 | **82** | 322 | 18939 → 2102 |
| 28 | (0,1,1), 26 | 114 | **82** | 32 | 2469 → 2001 |
| 34 | (1,0,2), 25 | 127 | **5** | 122 | 879 → 57 |
| 36 | (1,1,1), 26 | 17 | **5** | 12 | 111 → 57 |
| 30,38 | B=27 | hier ohnehin B*≥27 | unverändert durch diesen Preis | – | – |

Für die Wp-Markierungen gilt das übernommene Punktbudget Σdim Wp≤ε; eine gemeinsame Linie/Ebene wird aus dem bestehenden u=1/u=0-Filter festgehalten. Bei u=1 bleibt (n,u₀,u₁) mit im Register. Bei u=0 werden die möglichen Ebenen über die ursprüngliche plMask aufgezählt. Es sind notwendige Oberraummarkierungen und keine vollständigen Verfahren. Die genaue Restliste `ref/qmprice.txt` ist im ZIP enthalten. Insbesondere beseitigt dieser Handsatz schärfer als die früheren `Satz R`-Preise bei D=2 auch die bisherigen Fälle mit vielen Dreierblöcken, sofern B*≤26.

**Hergeleitet, Anschluss ohne neues vollständiges Register:** Für das ausdrücklich als Vergleichsziel gedachte Qm-Gegenstück von R3h Nr. 17, **Nr. 43 (2,1,2), D=3, ℓ₀=1**, ist dim(Z∩Y_w)=26. Sollte der lineare Sechserraum mit generisch injektivem Büschel vorliegen, folgt aus G zwingend B*≥26. Dasselbe notwendige Ergebnis gilt aus E für Nr. 37 (1,1,2), D=3, ℓ₀=2, B≥25, im gleichen Modell. Für diese D=3-Zeilen gibt es noch kein vollständiges Mehrkanalregister (Qm-Vorarbeit §0). Ich behaupte deshalb nur die analytische Eliminierung des **linearen Sechser-Teilzweigs B*=25**, nicht die Eliminierung aller Nr. 43/37. Qm Nr. 29 mit ℓ₀=3 fällt nicht unter den Fehlerebenensatz. Für alle übrigen höheren H-/Mehrkanallagen bleibt Satz Z selbst uneingeschränkt verfügbar, jedoch muss der passende Defektquotient erneut bestimmt werden.

## 5. Prüfstein R3h und Nr. 11

### 5.1 Der B*=25-Zweig fällt jetzt wesentlich früher (hergeleitet / nachgerechnet)

Für Nr. 11 und Nr. 17 gilt aus (Z0) im unprojizierten Bild dim(Z∩Y_w)=26. Satz Z gilt auch hier, obwohl das Büschel generisch nicht injektiv ist. Die analytischen Sätze G/E dürfen deshalb nicht durch bloßen Austausch eines Quadriknamens verwendet werden. Stattdessen wird Satz A mit exakt zwölf binären Variablen benutzt; zunächst sogar mit **maximal möglichen w-Bildern an allen Punkten**, ohne Wp-Budget und ohne Festlegung von Ω-Signaturen.

**Nachgerechnet:** In den späten R3h-Registern von Nr. 11 (1896 Markierungen, 78 verschiedene T) und Nr. 17 (112 Markierungen, 40 verschiedene T) ist der maximale Zusatz des 25er-Potentialraums auf sämtlichen 118 Tafeln null. Damit ist der Y-Zielkern höchstens 25, benötigt werden 26. Alle diese Markierungen fallen bereits durch die Dimensionsprüfung. Insbesondere erübrigen sich für Nr. 17 B*=25 die früheren 693576 Signaturtests und für Nr. 11 B*=25 die bisher noch offenen 648 erreichbaren Markierungen. **Das ist ein Ersatz des späten Ausschlusswegs, keine zusätzliche Annahme aus diesem Weg.** Der direkte 216-Koordinaten-Rangtest, die Defektquotientenrechnung und die affine Darstellung stimmen auf sämtlichen als erreichbar gelesenen Modellen überein. Für Nr.11 zeigen die Fälle mit δ_max=5 oder I=0 gerade, warum der exakte Zusatz stärker ist als allein δ_max−3dim I.

Noch besser: Man kann vor das R3h-Grundregister zurückgehen, zu den ursprünglichen `theta-drei/ref/rank15/mixed1-rest.txt`, `mixed2-rest.txt`. Dabei sind sämtliche relativen Eingänge und alten F₄/F₈-Merkmalsmasken beibehalten, aber es wird weder eine spätere Wp-Liste noch ein späteres R3h-Farberegister als Eingang benötigt.

| Originalregister, B*=25 | T-Tafeln | maximaler Zusatz null | maximaler Zusatz eins | alte Merkmalsmarkierungen der drei Resttafeln |
|---|---:|---:|---:|---:|
| mixed1, u=1 (Nr. 11) | 133 | **130** | 3 | 3 |
| mixed2, u=2 (Nr. 17) | 175 | **172** | 3 | 45 |

Die drei Ausnahmen sind in beiden Fällen dieselben T=(4241,8354,67584), (8210,97,67584), (8338,8289,67584). Die maximalen Zusatzräume sind bei ihnen tatsächlich nichtnullig; eine Behauptung, dass alle R3h-Tafeln immer B*=dim(Y_max∩Z) erfüllen, wäre falsch. Bei Nr. 11 bleiben je T drei Fehlerebenen nach maximaler Einschränkung auf W, bei Nr. 17 eine Fehlergerade (Maske 3). `oldrestrict.cpp` hält diese Fälle ausdrücklich fest.

**Hergeleitet (kurzer Anschluss der drei Resttafeln):** Aus dem übernommenen polynomialen R3h-Relationslift (§2 des Grundberichts) stehen die möglichen ganzen Werte Δξ als binäre Polynome fest. Enumeriert werden die höchstens u-dimensionalen von tatsächlich erreichbaren polynomialen Werten erzeugten Räume S. Ihre Projektionen nach F₄/F₈ müssen in einer ursprünglichen Merkmalsmaske liegen und beide Nichtnullinformation tragen (übernommene Spezialfarbbedingung, dieselbe wie in `m15r3h/src/test.cpp`). Für jede S-Wahl und jeden gemeinsamen W-Raum werden alle lokalen Teilräume Wp≤W∩p^⊥ mit tatsächlich erreichbaren w-Bildern und Σdim Wp≤ε erzeugt. Nach Satz A müssen sie den Y-Zielkernpreis 26 erreichen. Nur dort wird der bekannte gemeinsame rohe Signaturtest über `(E mod E(Y_max), Δξ)` ausgeführt, Gerade oder Ebene mit exaktem Merkmalsraum S auf den polynomialen Koordinaten. Die Produkte aller Y-Farben sind vollständig gelockert. Kein H4-Slotmodell, kein zusätzlicher Farblift, kein späteres R3h-Register wird eingesetzt.

**Nachgerechnet (`tiny.cpp`):** Alle drei Tafeln haben nach den alten Projektionen genau eine mögliche S-Markierung (je u). Für Nr. 11 entstehen je T 44 Wp-Wahlen, davon 4 mit Zielkernpreis 26; für Nr. 17 je T 16 Wp-Wahlen, davon 1 mit Zielkernpreis 26. Alle 12 bzw. 3 verbleibenden gemeinsamen Signaturtests sind negativ. Es gibt keinen Abbruch und keinen CAP. So fallen die gesamten beiden früheren B*=25-Register **ab theta-drei mit nur 15 gekoppelten Signaturtests**. Die mathematische Reduktion geht damit um eine ganze Registerebene zurück. Dieser kurze Weg kann unabhängig gegengelesen und in Lean wesentlich kleiner gefasst werden.

### 5.2 Die 14er Projektion (hergeleitet / nachgerechnet)

In den bestehenden projizierten R3h-Registern m'=14, B*=24 hat jede der 61 bzw. 62 unterschiedlichen maximalen T-Tafeln Zusatz null. Der projizierte Zielkern hat damit höchstens Dimension 24. Vor Projektion ist er 26-dimensional. Die Projektion auf Breite 14 muss folglich mindestens zwei Zielrichtungen im Y-Zielkern verlieren. Dies betrifft **Zielrichtungen**, nicht die rohen Pfadvektoren, und darf nicht aus f₁≤1 als Widerspruch gefolgert werden. Insbesondere muss auch mindestens eine reine Blockrichtung verloren gehen, da B=25 und das gesamte projizierte reine Potential nur Dimension 24 hat. Unter der übernommenen stärkeren Ein-Verlust-Behauptung ist der projizierte reine Blockspann exakt das Potential und der zusätzliche Y-Zielvektor verliert seine Unabhängigkeit modulo diesem Spann. Das ist eine Sättigungsaussage, keine Schließung der früheren Projektionslücke. Ohne jene Behauptung bleibt die genaue Drei-Verlust-Lage aus Nr.17 §4.3 bestehen. Keinen 14er-Rest von Nr. 11 streiche ich durch Satz Z allein (die sichere projizierte Untergrenze ist 23, nicht 26).

### 5.3 Nr. 11 B*=26, zwei Restmarkierungen (hergeleitet / nachgerechnet)

Bei T=(81,1024,16544), B*=26, ist der maximale Zusatz null. Da dim(Z∩Y_w)=26, muss der Y-Zielkern **das ganze 26-dimensionale reine Potential** erreichen. Tabelle: 108 Markierungen, davon 100 unerreichbar; im letzten Bericht bereits sechs weitere ausgeschlossen; die beiden Restmarkierungen 16,63 haben jeweils Σdim Wp=3, ε=4. Der Schritt betrachtet nur diese zwei Zeilen. Der vorherige Bericht hatte bei ihnen eine Suchgrenze.

**Hergeleitet:** Nun lässt sich Satz Z auch mit den tatsächlich fehlenden beiden lokalen reinen Dimensionen benutzen. Wie im Nr.17-Bericht §1.1 wird der reine Teilraum L'_p mit Σdim L'_p=25 und ⋂L'_p=0 gewählt. Je Ausnahmeblock genügt eine polynomiale Klasse modulo (p⊗L'_p)⊗P₁: Beim geraden Dreier unterscheiden sich alle drei rechten Polynome um Linearvielfache seiner reinen Blockrichtung. Die e_p Klassen sind modulo dem reinen Doppelraum unabhängig, da der generische lokale Rang dim L'_p+e_p sein muss. Es gilt e_p≥dim Wp, Σ e_p=4. Alle e_p-dimensionalen Räume mit korrektem w-Bild werden vollständig enumeriert. Dann darf man bei Σdim Wp=3 keinen weiteren lokalen reinen Zielvektor außerhalb L'_p haben: Der w-Kern in der erlaubten polynomialen Hülle modulo dem reinen Doppelraum hat Gesamtdimension 4−3=1. Ein zusätzlicher lokaler Zielvektor würde sowohl (x,0) als auch (0,x) für dieselbe nichtreine Labelrichtung erfordern, also zwei unabhängige Klassen im w-Kern. In `lift11.cpp` wird dies zusätzlich durch direkte Eliminierung geprüft.

Folglich ist die Summe der lokalen tatsächlichen Zielkerne genau B=25 und für die eine wirkliche Rohrelation gilt der injektive Lift aus §1.3. In jedem Schnittmodell wird nun verlangt, dass der gemeinsame rohe Relationsvektor auf den gewöhnlichen Punkten die direkten Farben erlaubt und tatsächlich in der fehlenden Zielklasse modulo B endet. Er wird **nicht** danach bewertet, ob er eine Nullrelation im vergrößerten Y-Raum ist. Durch die neue Zielkernsättigung und den nichttrivialen Lift werden ganze Schnittfamilien ohne den großen gemeinsamen Farbtest verworfen.

**Nachgerechnet:** Der Test `cut11.cpp` zählt sämtliche örtlichen Fehldimensionen und Ausnahmezahlen, führt den exakten generischen Rangtest aus und verlangt einen Y-Zielkern der Dimension 26. Der Signaturtest mit vollen Y-Farbhüllen folgt nur auf den Überlebenden. Danach rekonstruiert `lift11.cpp` die vollen lokalen Rohbilder samt Produkturhebern, ihre gemeinsamen Relationen und den Lift modulo B; jede Nichtnullklasse wird an allen gewöhnlichen Punkten zugleich kontrolliert. Wichtig: Gleiche vergrößerte Y-Produktbasen werden **nicht** als gleiche Schnitte für den späteren Lifttest identifiziert, da ihre L'_p verschieden sein können. Die Zählung unterscheidet folglich Schnittmodelle von verschiedenen Y-Schlüsseln.

| je ursprünglicher Markierung 16 bzw. 63 | Zahl |
|---|---:|
| reine Teilraum- und Ausnahmezahlwahlen | 26572 |
| nach lokalen/globalen Rangbedingungen | 61116 |
| nach Zielkernsättigung | 18384 |
| verschiedene vergrößerte Y-Basisschlüssel darunter | 18201 |
| nach notwendigem Signaturtest (alle Schnitte) | 18384 |
| davon mit nichtnulligem Lift und kompatiblen gewöhnlichen Farben | **14988** |

**Nachgerechnet:** In sämtlichen 36768 Sättigungsmodellen hat der gemeinsame rohe Relationsraum exakt Dimension eins und liefert genau eine nichtnullige Zielklasse modulo B. 6792 der Schnitte haben dennoch keine kompatible direkte Farbwahl an allen gewöhnlichen Punkten (3396 je Markierung); sie fallen. 29976 bleiben als gelockerte Modelle, alle mit den vollständig numerisch bezeichneten L'_p, e_p und polynomialen Vertretern in `ref/lift11.txt`. Kein CAP in diesen beiden neuen Rechnungen. Die beiden ursprünglichen Zeilen sind weiterhin nicht vollständig ausgeschlossen; positiv heißt hier ausschließlich notwendig-kompatibel. Die neue Hängestelle ist die gemeinsame wirkliche Farbwahl und Ω-Dekodierung auf diesen **eindeutig markierten** Rohrelationen, nicht mehr die Suche einer unbekannten Relation im fünf-dimensionalen Oberkern. Die 97 erreichbaren m'=14-Markierungen von Nr. 11 bleiben ausdrücklich offen.

## 6. Gegenproben und Geltungsgrenzen (nachgerechnet)

Die drei folgenden Daten sind T-Tafeln (keine Verfahren, keine Behauptung von niedrigen Tensorrängen). Sie widerlegen absichtlich falsche Verstärkungen der neuen Sätze. Die jeweilige gemeinsame W-Maske kodiert eine Teilmenge von F₂³ einschließlich null. `controls.cpp` prüft die exakten Defektquotienten; `independent.py` rekonstruiert die polynomialen lokalen Räume unabhängig durch vier GF(16)-Auswertungen und rechnet den 216-Koordinaten-Produktraum und den 162-Koordinaten-Rohraum direkt aus. Zusätzlich enumeriert es alle 4096 affinen M,b statt das C++-Gleichungssystem zu übernehmen. Die drei Methoden stimmen bei allen acht Tests exakt überein.

| T (Bitkodierung) | W | B* | dim(Z∩Y_max) | Welche zu starke Aussage scheitert? |
|---|---:|---:|---:|---|
| (1056) | 17 (Linie) | 32 | 33 | Satz G ohne Büschelinjektivität |
| (131345,1188,67584) | 85 (Ebene) | 22 | 23 | Satz E ohne hohen reinen Preis, obwohl Determinante ≠0 |
| (4192,1088,65536) | 255 (voll) | 25 | 26 | Satz E ohne Beschränkung auf eine gemeinsame Ebene, obwohl Determinante ≠0 |
| (4192,1088,65536) | 85 (Ebene) | 25 | 25 | Positivkontrolle der wiederhergestellten Voraussetzung |

Bei den beiden generisch injektiven Beispielen wird die Nichtnulligkeit der Determinante mit einem separaten polynomialen Determinantenprüfer kontrolliert (die Polynommasks sind 9 bzw. 2). Die Gegenbeispiele sind besonders wichtig: Weder die Sättigung des Zielkerns noch die Beschränkung auf gemeinsame Fehlerebenen sind eine empirische Allgemeingültigkeit. Ein allgemeiner Satz ohne diese Bedingungen wäre falsch. Die 64-Bit-Feldirreduzibilität des optionalen Rangtests wird ebenfalls unabhängig kontrolliert.

## 7. Was sich ergibt (hergeleitet / vermutet)

**Hergeleitet:** Als allgemeine Beweisarchitektur würde ich die folgenden Bausteine trennen:

1. `target_kernel_dim`: (Z0), tatsächlicher Y-Zielkern allein aus der Unabhängigkeit und der Ω-Ausgaberelation. `raw_relation_lift`: (Z1) und §1.3, tatsächliche globale Rohrelationen und deren injektiver Lift modulo den lokalen Zielkernen. Beides abstrakte Dimensionssätze für beliebige Breiten.
2. `two_coefficient_target`: Satz Z als allgemeines lineares Lemma über zwei Maps, eine gemeinsame Unterraumparametrisierung und deren Kernbilder. `defect_quotient` in der jeweiligen polynomiellen H-Präsentation. Dies ist die gemeinsame Schnittstelle für mehrere bewegliche Kanäle; es erfordert keine speziellen Faktorlistendateien.
3. `fano_affine_balanced` und `line_plane_no_extra`: Satz A und G/E. Die einzige feste kleine Kombinatorik ist die Fanoquadrikrelation und die Tatsache, dass das Orthogonalkomplement des linearen Fano-Evaluationsraums genau aus affinen Funktionen besteht. Danach nur lineare Algebra über F₂, Dimensionszählung und generische Injektivität. Das lässt sich in Lean wesentlich natürlicher fassen als 3×7 unabhängige Farbauswahlen. Für generisch singuläre Tafeln kann dieselbe abstrakte affine Prüfung durch ein kleines 12-Variablen-Zertifikat entschieden werden. 15 Signaturtests in §5.1 bleiben echte endliche Tests, nicht ein „decide“ über die ursprüngliche große Faktorenliste.

**Vermutet (Priorität 1):** Die stärkste Wiederverwendung ist die Ausarbeitung eines analogen Defektquotienten für mehrere linear oder quadratisch bewegliche Kanäle (R3h D=4 und Qm mit h≥7). Satz Z bleibt exakt; entscheidend wird, den w-Kern und die gemeinsamen Koeffizientenräume so zu beschreiben, dass der Zusatz klein bleibt. Das ist ein klarer, dimensionsbasierter Forschungsauftrag und nicht bloß eine weitere Fallaufzählung. Ein vollständiger Ausschluss dieser Mehrkanalräume wäre ein tatsächlicher Fortschritt in Richtung allgemeiner kleiner Defekttheorie.

**Vermutet (Priorität 2):** Bei den zwei Nr.-11-Resten mit B*=26 kann der eindeutige nichttriviale Rohrelationslift nun als zusätzliche Koordinate im **gemeinsamen** Farb-Signaturtest verwendet werden. Der neue Zielkernsatz ist bereits ausgeschöpft (Z_Y muss das Potential ganz treffen); weitere lose Dimensionsgrenzen sind dort voraussichtlich nutzlos. Zuerst eine allgemeine Zertifikatsform für die tatsächliche Farbkomplementwahl schaffen, statt weitere 29976 Oberraummodelle einzeln zu verfolgen. Die konkrete Restliste ist beigelegt, damit dieser Vorschlag überprüfbar bleibt.

**Vermutet (Priorität 3):** Der Sechzehner-Satz ist mit diesen Mitteln noch nicht erreicht. Die neue Zielkernstruktur könnte aber die Gleichheitsfälle in Fables Rang-eins-Netz und Submodularität stärker koppeln: Wenn ein kleiner reiner Potentialraum den ganzen Y-Zielkern aufnehmen muss, lassen sich gesättigte Quotienten zuerst am Zielkern statt an Faktorlisten suchen. Ein Beweis, dass solche Quotientenschnitte Ersparnis erhalten oder einen echten kleineren Kern abspalten, fehlt. Keine Schlussfolgerung m≥16k allein aus Z/A/G/E.

## 8. Reproduktion

**Nachgerechnet:** Die Originalregister wurden per Git-Blob-SHA am gepinnten Lesestand und auf den lokalen Kopien identisch geprüft. Der Qm-Tafelgenerator ist mit Herkunft angegeben; nur Ausgaben ergänzt, keine Filterlogik geändert. Der ZIP enthält eigene Programme, die übernommene numerische Registergenerierung, Zahlenregister, Referenzen, Quellenprüfsummen und POSIX-`run.sh`. Keine fremden Berichte oder `CLAUDE.md`, keine Repo-Änderung. `run.sh` prüft auch die absichtlich falschen Verstärkungen, den genauen Status der Restmodelle sowie die Abdeckung der ursprünglichen T-Register. Alle neuen Aussagen stehen noch zur Gegenlesung.

**Nachgerechnet:** Voller Nachlauf am Stück mit zwei CPU-Kernen (`taskset -c 0,1`), `PYTHONSAFEPATH=1 sh run.sh`, **83 Sekunden**, Rückgabecode 0. Alle Eingangs-, Programm- und Referenzvergleiche identisch. Kein Lean-Lauf. Die vollständige neue Schnitt-Restliste Nr.11 B*=26 ist in `ref/lift11.txt` enthalten; sie ist ausdrücklich kein Rangzeugnis.
