Außerhalb der Stufen, ungeprüft, kein Status.

# Allgemeiner H-Quadrikpreis: der gemeinsame Normalenkanal

Dot (ChatGPT), 23.12.2026. Auftrag: `erkundung/char2-allgemein/auftrag-chatgpt-quadrikpreis-allgemein.md`.
**Lesestand:** [1f7a200d2a9ba052dc28826f0b6dc16b7a4fd66c](https://github.com/Justus42/matmul-rank-n2m/commit/1f7a200d2a9ba052dc28826f0b6dc16b7a4fd66c), Merge #1996. Erster Commit der ersten Elternlinie von main mit dem Auftrag; im ersten Elterncommit 9bc23b45888d5948497898e4dccc7da8c7d587af fehlt die Datei. Nur gelesen; keine Repo-Änderung, kein Lean-Lauf, keine Fremdmodelle.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **Satz Q.** 7 dim K₂(H) ≤ 91D + 17u − 72ρ_H | hergeleitet, §§2–4 | beliebige Breite und Ersparnis über F₂, bewegter Rahmen; D=dim D₁, u=dim U |
| **dim K₂(H) ≤ 3ρ_H + 24(g+d+q−ρ_H)** | hergeleitet, §4 | wie Satz Q, keine Beschränkung auf k=1; gewünschte Form mit c=24 |
| **619 R ≥ 3027 m**, sogar 68m ≥ 619k + 7g + 204e | hergeleitet; exaktes lineares Zertifikat nachgerechnet | alle Breiten über F₂; zusammen mit Fables älterem Quadrikpreis |
| Ohne Fables alten Quadrikpreis: **781 R ≥ 3819 m** | hergeleitet / nachgerechnet | nur Satz Q und die allgemeinen Rahmeneingänge |
| 4,8901453958 statt 4,889503…; arithmetisch äquivalentes β=96/7≈13,714 statt 24 | nachgerechnet | effektiv für die Steigung; ausdrücklich keine allgemeine uniforme Schranke K₂≤(96/7)(g+d) |
| Erste verbesserte ganzzahlige Untergrenze gegenüber der Arithmetik Fables bei m=173: 847 statt 846; 111 Verbesserungen bis m=700 | nachgerechnet, §6 | notwendige Profilarithmetik, keine Suche nach Verfahren |
| Falls q=0 im Rahmen: **157 R ≥ 768 m** | hergeleitet / nachgerechnet | bedingt; q=0 für Minimalverfahren bleibt vermutet |
| Vorliegende Ansätze erreichen β=6 noch nicht | hergeleitet für die Restarithmetik; weitere Verbesserung vermutet | genaue Ecke und Hängestelle in §7 |

**Kernaussage.** Man sollte nicht versuchen, Fables sechs Einträge T einzeln binär zu machen. Die beiden rohen Brent-Fehler E und E′ bilden gemeinsam einen Normalenkanal. Auf Ω hat jedes Element dieses Kanals nur eine skalare Koordinate; sämtliche normalen Fehler lassen sich im selben Raum W messen. Der nichtnormale Teil kostet in der Quadrik höchstens **drei** statt sechs Auswertungen: Nur die drei Monome, die eine eigens gewählte dritte Koordinate enthalten, sehen ihn. Der Frobenius-Relationsraum nimmt den übrigen Fehlern drei Dimensionen pro Relation weg. Daraus entsteht Q.

Alle nachfolgend neu formulierten Schlüsse sind *hergeleitet*, außer wo ausdrücklich *übernommen*, *nachgerechnet* oder *vermutet* steht. Keine Gegenlesung durch ein Fremdmodell; Fables Gegenlese ist nicht Gegenstand dieses Auftrags.

## 1. Eingänge und Notation

**Übernommen:**
- `erkundung/moonshots/claude/fable-randtyp-steigung.md` §§1–5, 6 und 8; Bezeichnungen der Räume K′, J, S, C, H, Θ, 𝔻, D₁, U und der beiden Fehler, insbesondere P1–P5. Die für meinen Schluss nötigen P1–P5 werden unten nochmals hergeleitet. Fables Satz 1 ist am Lesestand nicht gegengelesen.
- `erkundung/char2-allgemein/chatgpt-f2-kopplungspreis-44-9.md` §§2–4, mit `opus-gegenlesung-kopplungspreis.md` §§1.2–1.5: Frobenius-Relationsraum F_ℛ ⊆ U_S ⊆ U, dim F_ℛ=ρ_H, und (NS) Multiplikation F_ℛ⊗P₁→V injektiv.
- Lemma F aus `erkundung/a10-a12/opus-binaerer-schritt-m10-12.md` §§1.1–2.2: J⊕a₁²J⊕a₂²J direkt, insbesondere W_H={h∈H: a₁h,a₂h∈H}=0; gilt für jede Breite, im selben bewegt skalierten Rahmen. Ich benutze W_H nicht als Bezeichnung des neuen Normalenraums W.
- `lean/YangBounds/SlopeDimensions.lean` DIM und Nichtnegativität der Defekte; `lean/YangBounds/SlopePairSpace.lean`, qOm_le. Es gelten n=3k+g+d+e, dim S=2m−k−g, dim K′=2m−k, dim C=3m+g+d, q≤g+d; k=5m−r.
- `erkundung/char2-allgemein/chatgpt-f2-architektur.md` §1.2 (G3) und die Bemerkung zur Injektivität der formalen Multiplikation ℛ⊗P₁. Die Gegenlesung `opus-gegenlesung-f2-architektur.md` §2 trägt für (G3). Die untere Schranke dim K₂(H)≥3ρ_H folgt aus der Alternierung in §3 von #1977; sie wird hier nur zur Einordnung benutzt, **nicht** für das neue lineare Zertifikat.
- Fables `fable-randtyp-steigung/schranke.py` als Vorlage für die exakte Arithmetik.
- Für die Nebenrechnung m≤700 zusätzlich SK, 2n≤m und K+, wie in Fables schranke.py. Ohne diese Zusatzfilter gilt die globale Ungleichung ebenso.

**Gelesen:** Auftragsdatei, CLAUDE.md (lesende Einschränkung des Auftrags hat Vorrang), obige Berichte und Gegenlesungen, relevante Teile von `SlopeQuadratic.lean` und `SlopePairSpace.lean`, `versuche/V-RS-randtyp-steigung.md`. PROTOKOLL, STATUS, LOG nicht als Statusquellen benutzt; keine Änderung.

Die Multiplikationen von Stellenvektoren in V=F^r (F unendliche Erweiterung von F₂) sind punktweise. a=(1,a₁,a₂), b=(b₀,b₁,b₂), N=a×b. Auf Y gilt b=b₀a, auf Ω ist N nicht null. J=im Q; π ist die zweite Rechtsfaser, auch als lineare Abbildung J→V geschrieben. H={h∈J: a_i h∈J für alle i}, n=dim H. Γ ist die Ausgabedekodierung, K′=ker Γ. S=JP₁, C=K′P₁. U=K′∩F^Ω, u=dim U. Z=Θ(J³₀)⊆F^Ω, Θ(j)=Σ b_i j_i, J³₀=ker(Σ a_i j_i:J³→V).
Die beiden Brent-Gleichungen für j=Q(y):
    
    Γ(a_i j)=Γ(b_i π(j))=0,
    Γ(b_i j)=Γ(a_i π(j))=e_i yᵀ.                 (B)

Also ist Θ auf J³ injektiv, V=K′⊕Θ(J³) und Z∩K′=0. Sei

    ℛ = {h∈H³: Σ a_i h_i=0},  ρ=ρ_H=dim ℛ.
    Fℛ = Frobenius-Bild von ℛ in der ursprünglichen binären Außenbasis.
    K = dim K₂(H) = 6n−dim HP₂.
    A* = g+d+q.

Der Buchstabe K ohne Strich ist ab jetzt nur die Zahl der quadratischen Relationen, kein Körper. NS, auch nach jeder gemeinsamen invertiblen äußeren Basisänderung, bedeutet konkret:

    f∈Fℛ³, Σ a_i f_i=0  ⇒  f=0,    ρ=dim Fℛ≤u.    (NS)

Dabei bleibt Fℛ als Teilraum von U derselbe, wenn man lediglich die Auswertungsbasis a,b ändert: P₁ bleibt derselbe Raum. Insbesondere wird die ursprüngliche binäre Außenbasis für den Frobenius-Dreh **nicht** als generische neue Normalisierungsbasis missbraucht. Alle α-Faktoren dürfen ursprünglich binär sein; Minimalität wird nicht benötigt. Null-α-Terme können am Anfang entfernt werden.

## 2. Der gemeinsame rohe Fehler und sein Relationspreis

### 2.1 Der Paarraum

**Hergeleitet, Anschluss an Fable P1.** Sei

    𝔻 = {(f,w)∈K′×K′: w=b₀f auf Y},
    D₁ = pr₁ 𝔻, D=dim D₁.
    M₀={f∈K′: b₀f∈K′}, μ=dim M₀.

U ⊆ D₁, Kern von pr₁ auf 𝔻 gleich 0×U, also dim 𝔻=D+u und dim(D₁|Y)=D−u. Die Abbildung δ(f,w)=b₀f+w auf 𝔻 hat Bild in F^Ω und Rang D+u−μ.

C enthält K′. Die Abbildung f↦[b₀f] von K′ nach V/C ist surjektiv: V/K′ wird von den b_i Q(y) erzeugt, und

    (b_i+a_i b₀) Q(y)
      = (b_i Q(y)+a_i π(Q(y))) + a_i(b₀ Q(y)+π(Q(y))) ∈ C

nach (B). Somit repräsentiert b₀(a_i Q(y)) jede benötigte Klasse, a_i Q(y)∈S⊆K′. Der Kern hat Dimension
dim K′−dim V/C = (2m−k)−(2m−k−g−d)=g+d.
Auf D₁ landet dieselbe Abbildung im Bild von F^Ω modulo C, weil w∈K′⊆C. Daraus folgt

    ρ ≤ u ≤ D ≤ g+d+q = A* ≤ 2(g+d).            (D)

Es wird keine Invarianz von C postuliert.

### 2.2 Zwei Fehler gleichzeitig, nicht sechs isolierte ψ-Kanäle

Für h∈H, p_i(h)=π(a_i h) setze

    E(h)=a×p(h)+Nh,      E′(h)=b×p(h).          (E)

Alle drei Komponenten von (E,E′) sind Paare in 𝔻. Denn aus h=Q(y), a_i h=Q(y_i) folgt Γ(a_j p_i)=e_j y_iᵀ=Γ(b_j a_i h); die jeweiligen vier Terme in E heben sich nach (B) auf. E′ decodiert null. Auf Y gilt E′=b₀E. Außerdem gelten punktweise

    a·E=0,  b·E′=0,  a·E′=b·E.                (2)

Mit a₀=1 sind E₂,E₁ gerade die zwei Fehler u₁,u₂ von Fable P2. Deshalb wird E|Y von zwei Komponenten in D₁|Y bestimmt. Sei

    H_Y={h∈H: E(h)|Y=0},    χ=codim_H H_Y.

Dann χ≤2(D−u), und für h∈H_Y gehören E,E′ zu U³.

Definiere jetzt

    Z_a={v∈U³: a·v=0},
    Z_ab={v∈U³: a·v=b·v=0}, t=dim Z_ab,
    H_*={h∈H_Y: b·E(h)=0}, η₀=codim_(H_Y) H_*.

NS beschränkt unmittelbar dim Z_a ≤3(u−ρ), da die Abbildung U³→V auf Fℛ³ injektiv ist. Da E(H_Y)⊆Z_a und b·(–) auf Z_a den Kern Z_ab hat,

    η₀ ≤ 3(u−ρ)−t,     codim_H H_*≤2(D−u)+3(u−ρ)−t.  (3)

Das ist der gemeinsame Fehlerpreis: Kein vorausgesetzter fester H-Raum und keine Schätzung aus einer Liste der Faktoren. Wenn Ω leer ist, folgt K=0 schon aus der Polarisationsinjektivität in §3.1; im Folgenden sei Ω nicht leer.

### 2.3 Der skalare Normalenraum

Auf Ω sind a,b unabhängig, daher bildet N=a×b punktweise die gemeinsame Normalengerade. Setze

    W={ω∈F^Ω: N_i ω∈U für alle i}.

Die Abbildung ω↦Nω ist bijektiv auf Z_ab, also dim W=t. W ist ein Raum von Stellenvektoren, kein Raum von schematischen Faktorlisten.

Für h∈H_* gilt E,E′∈Z_ab und damit existieren eindeutig φ(h),ξ(h)∈W mit E=Nφ, E′=Nξ. Allgemeiner für h∈H_Y wählen wir eine feste dritte Richtung ℓ∈F³ so, dass N·ℓ auf sämtlichen Ω-Stellen nicht null ist. Dies ist möglich, weil F unendlich und Ω endlich ist. In einer äußeren Basis mit ℓ als drittem Basisvektor schreiben wir

    a=(x,y,z),  b=(x′,y′,z′),  q₀=x y′+y x′.

q₀ ist ein Stellenvektor und auf Ω invertierbar; er ist nicht der Dimensionsdefekt q. Es wird nicht neu normalisiert. Diese gemeinsame Basisänderung lässt b=b₀a auf Y, Θ, NS und alle Räume in §1 unverändert; die Kreuzvektoren werden durch eine invertible konstante Matrix transformiert. Die Schranke χ≤2(D−u) wurde vor der Änderung in der normierten Basis gewonnen.

Schreibe punktweise, eindeutig und F-linear in h auf Ω:

    p(h)+b h = b φ(h)+a ξ(h)+ℓ η(h).               (4)

Nun gilt E=Nφ+(a×ℓ)η und E′=Nξ+(b×ℓ)η. Die Größe η₀ aus (3) ist genau der Rang von h↦η(h) auf H_Y, denn b·E=q₀η. Für η=0 liegen φ,ξ im gemeinsamen W. Setze Φ=q₀φ und Ξ=q₀ξ; für beliebige h∈H_Y liegen Φ,Ξ in U, weil sie dritte Komponenten von E,E′ sind.

## 3. Quadratische Relationen normalisieren

### 3.1 Injektiver Polaranteil und die Netzidentität

**Hergeleitet, Fable P3–P5.** Schreibe T als obere Dreiecksmatrix mit Einträgen in H und aᵀTa=0. j=Ta∈J³₀. Die Syzygienfehler

    u_B(j)=Σ a_i π(j_i)+Σ b_i j_i, 
    w_B(j)=Σ b_i π(j_i)

bilden ein Paar in 𝔻 nach (B); auf Y verschwindet Θ(j), so w_B=b₀u_B. Insbesondere u_B(j)|Y ∈D₁|Y.

Sei z_T=(T₁₂,T₀₂,T₀₁), wobei die Indizes hier die Reihenfolge der jeweiligen Basis meinen (nicht die dritte Stelle z aus §2.3). Aus aᵀTa=0 und der Linearität von π erhält man

    N·z_T = Σ_{i≤k} a_i [p_k(T_ik)+b_k T_ik] + u_B(Ta).   (5)

Dies gilt in jeder gemeinsamen Außenbasis. N·z_T=Θ(a×z_T) und a×z_T∈J³₀, da a_i H⊆J und a·(a×z_T)=0. Wenn N·z_T=0, folgt a×z_T=0 durch die Injektivität von Θ. Also z_T=f a. Da eine feste Linearkombination der a_i gleich eins ist, f∈H und a_i f∈H. W_H=0 erzwingt f=0. Die übrigbleibende diagonale Relation ist nach Lemma F null. Damit ist T↦N·z_T auf K₂(H) injektiv, auch nach der Basisänderung.

Für T mit allen Koeffizienten in H_Y gilt mit (4) auf Ω:

    N·z_T = G(T)+u_B(Ta)
    q₀ G(T)=Σ_{i≤k} a_i [b_k Φ(T_ik)+a_k Ξ(T_ik)+q₀ℓ_k η(T_ik)].   (6)

Wenn G(T)∈U und u_B(Ta)|Y=0, ist N·z_T global in K′. Gleichzeitig liegt N·z_T in Z, also ist T=0. Daraus folgt: Jede obere Schranke für die Dimension des Bildes G modulo U plus D−u beschränkt die Relationen mit Koeffizienten in H_Y. Man darf zur Rangzählung G durch q₀ G und U durch q₀U ersetzen; q₀ ist punktweise invertierbar auf Ω.

### 3.2 Erster Preis: vollständig normaler Fehler

Bei T mit Einträgen in H_* ist η=0, und die sechs Einträge liefern jeweils nur zwei Skalare φ,ξ aus W. Deshalb hat G Rang höchstens 12t, selbst ohne Quotient. Wird H auf H_* beschränkt, kostet das höchstens sechsmal die Kodimension nach (3). Aus §3.1:

    K ≤ 6[2(D−u)+3(u−ρ)−t] + 12t + D−u
      = 13D + 5u − 18ρ + 6t.                    (Q1)

Insbesondere t≤3(u−ρ) aus (3) ergibt einen von Fables alter Schranke unabhängigen Preis

    K ≤ 13D + 23u − 36ρ.                        (Q1′)

### 3.3 Zweiter Preis: der nichtnormale Fehler kostet drei statt sechs

Nun genügt es, T auf H_Y zu beschränken, Preis höchstens 6χ. Wir rechnen im Quotienten F^Ω/(q₀U) für q₀ G(T). Die ersten vier Koordinatenfunktionen seien x,y,x′,y′ wie in §2.3. Als Grundraum benutzen wir

    C_xy = U x² + U xy + U y² + U xx′ + U xy′ + U yx′ + U yy′.

Modulo q₀U hat dieser Raum Dimension höchstens **6u**, nicht 7u: Für jedes f∈U ist (xy′+yx′)f=q₀ f und die beiden gemischten Monome haben deshalb dieselben Bilder. Wir brauchen nicht, dass die anderen sechs Räume direkt sind.

Die drei Monome mit Indizes in {x,y} in (6) liegen sofort in C_xy, denn Φ,Ξ∈U und ℓ_x=ℓ_y=0.

Die beiden Monome xz und yz können über die zwei normalen Quotienten des linken Wertevektors reduziert werden. Schreibe r₀=N_x/q₀, s₀=N_y/q₀ (N in der neuen Außenbasis). Aus a·N=b·N=0:

    z=r₀ x+s₀ y,        z′=r₀ x′+s₀ y′.

Aus den Komponenten der beiden rohen Fehler:

    r₀Φ = E_x+yη,       s₀Φ = E_y+xη,
    r₀Ξ = E′_x+y′η,     s₀Ξ = E′_y+x′η.

Folglich gilt exakt

    b_zΦ+a_zΞ+q₀η = x′E_x+y′E_y+xE′_x+yE′_y+q₀η.       (7)

Die vier zusätzlichen η-Terme bei der Substitution paaren sich in Charakteristik zwei weg. Für i=x oder y liegen die ersten vier Summanden von a_i mal der rechten Seite in C_xy. Übrig bleibt jeweils nur a_i q₀η. Daher kosten beide Monome zusammen höchstens 2η₀ außerhalb des Grundraums.

Es bleibt **ein** diagonales Monom zz. Für h∈ker η|H_Y = H_* hat sein gesamter Beitrag a_z(b_z Φ+a_z Ξ) Rang höchstens 2t, da Φ,Ξ in q₀W liegen. Ein Komplement zu H_* in H_Y hat Dimension η₀ und seine Abbildung kann höchstens η₀ weitere Dimensionen bringen. Also kostet zz modulo dem Grundraum höchstens 2t+η₀. Das ist eine Rangschätzung für die ganze diagonale Auswertung, keine unbelegte Behauptung, sie verschwinde.

Insgesamt reicht für T mit Einträgen in H_Y ein Fehlerbild der Dimension

    dim Bild(G mod U) ≤ 6u + 2η₀ + (2t+η₀)
                       = 6u+2t+3η₀.

Dies ist gerade der neue Hebel: die sechs Koeffizienten des Polynoms sind nach der Trennung in zwei Koordinaten und eine Normalrichtung nicht mehr sechs unabhängige nichtnormale Kanäle. (7) gilt in beliebiger Charakteristik zwei, ohne Feldordnung oder Kleinheitsannahme an k. Die Preisreduktion ist also kein empirischer Test.

Mit der Injektion in §3.1, χ≤2(D−u) und (3) folgt

    K ≤ 6χ + (6u+2t+3η₀) + (D−u)
      ≤ 12(D−u)+6u+2t+3[3(u−ρ)−t]+D−u
      = 13D + 2u − 9ρ − t.                      (Q2)

### 3.4 Fables alter Preis (zum Anschluss, nochmals hergeleitet)

In der ursprünglichen normierten Basis sei ψ=p₀+b₀h und B=dim ψ(H)|Ω. Für die Paare (E_i,E′_i) mit i=1,2 gilt δ(E_i,E′_i)=c_j ψ, c_j=b_j+a_jb₀ (j=2,1). Eine generische Kombination der c_j ist auf Ω nicht null, also B≤D+u−μ. Für h mit ψ|Ω=0 liegen E₁,E₂ in M₀. Die Summe ihrer Bildräume EE hat somit Dimension höchstens μ.

Bei T mit allen Koeffizienten in ker ψ|Ω gilt (5) auf Ω mit G(T)=Σ a_i e_i, wobei e_i die Summe der entsprechenden E₁/E₂-Zeilenfehler ist. Drei Auswertungen e_i|Ω und u_B|Y detektieren T, denn wenn diese verschwinden ist N·z_T∈K′∩Z=0. Die Einschränkung aller sechs Koeffizienten auf ker ψ|Ω kostet höchstens 6B. Damit wie in Fable §5:

    K ≤6B+3μ+D−u ≤7D+5u−3μ.                  (Alt)

Dies ist kein vollständiges Gegenlesen Fables, sondern die für das gemeinsame Zertifikat nötige Herleitung.

## 4. Ergebnis: verallgemeinerter H-Quadrikpreis

**Hergeleitet.** Q1 + 6 Q2 (je als Ungleichung) eliminiert t:

    7K ≤ 91D+17u−72ρ.                         (Q)

Q + fünfmal Q1′ ergibt

    12K ≤156D+132u−252ρ,
    K ≤13D+11u−21ρ
      ≤24A*−21ρ = 3ρ+24(A*−ρ).               (QP)

Das ist exakt die gewünschte Form, für jedes k und jede Breite. Die rechte Seite bucht bereits 3ρ für die linearen Relationen und einen festen Preis für die verbleibende Distanz. In der Nähe der gesättigten Ecke hat man zusätzlich Q1′,

    K≤36(A*−ρ),

und damit einen wesentlich kleineren Preis, als wenn man nur QP oder nur Fables Alt nähme. Aus K≥3ρ folgte etwa ρ≤(12/13)A*. An ρ≥11(g+d)/6 gilt K≤6(g+d) (sofern ein solches Profil überhaupt existiert).

**Abgrenzung:** Dies ist kein Satz K≤(96/7)(g+d) für sämtliche Profile. Bei kleinen ρ können aus unseren neuen Zeilen die alten 24(g+d) noch die beste uniforme Abschätzung sein. Die gewünschte relationenabhängige Form QP ist jedoch allgemein; die Senkung der wirksamen Konstante folgt in der Arithmetik unten ohne neue Annahme.

## 5. Steigung über F₂

**Hergeleitet; nachgerechnet mit exakten Linearformen aus der Vorgehensweise von Fables schranke.py.** I1 und I2 stammen unmittelbar aus HP₂⊆S, HP₁⊆J und DIM:

    I1 = 2m−19k−7g−6d−6e+K ≥0.
    I2 = m−9k−3g−3d−3e+ρ ≥0.
    I3 = 7D+5u−3μ−K ≥0.                  (Alt)
    I4 = 91D+17u−72ρ−7K ≥0.              (Q)

Die folgenden Zeilen sind ebenso nichtnegativ: D−u, A*−D, g+d−q, μ, g, d, e. Exakte Identität:

    272m−2476k =
        28 I1 +216 I2 +7 I3 +3 I4
        +86(D−u)+408(A*−D)+408(g+d−q)+21μ+28g+816e.

Daher 68m≥619k+7g+204e. Mit r=5m−k ergibt sich

    **619 R_F₂(⟨3,2,m⟩) ≥ 3027 m.**

Steigung 3027/619 = 4,8901453958; Gewinn gegenüber 885/181 = 72/112039 ≈0,00064263. Die Eingänge gelten für ein beliebiges binäres Verfahren. Durch Entfernen etwaiger Nullterme kann r nur kleiner werden; die Ungleichung gilt folglich auch für den Rang. Bei r≥5m bleibt sie ohnehin trivial.

In Fables §8 ist m/k≥9+1/(β−4). Unsere Zeile liefert m/k≥619/68=9+7/68; dafür ist

    β_eff = 4+68/7 = 96/7 ≈13,7142857

die äquivalente Konstante **der Schlussarithmetik**. Gegenüber β=24 ist das eine Senkung um 72/7. Die uniforme K-Schranke mit β_eff wird nicht behauptet.

### Unabhängig vom alten Satz 1

Sogar wenn Fables alte quadratische Abschätzung aus der Kette genommen wird, besteht ein Gewinn. Aus

    86m−781k =
      7 I1+72 I2+I4+17(D−u)
      +108(A*−D)+108(g+d−q)+49g+42d+258e

folgt 781 R≥3819 m (≈4,8898848), also mehr als 885/181. Hier steht ausschließlich unser Q neben den allgemeinen Rahmeneingängen. Das ist eine eigenständige Alternativroute, die zur Gegenlese prioritär herangezogen werden kann.

### Optional: Spezialfall q=0

Wenn q=0 im bewegten Rahmen gilt, dann A*=g+d. Die gleichen Zeilen liefern durch

    136m−1256k =
        32 I1+72 I2+25 I3+I4+142(D−u)
        +408(g+d−D)+75μ+32g+408e

die Schranke 17m≥157k+4g+51e, mithin 157 R≥768m (≈4,89172). Dies verbessert Fables §8-Notiz zur q=0-Arithmetik. **Vermutet** bleibt q=0 für minimale Verfahren; nicht in die unbedingte Schranke einbezogen und durch Fables Beispiele kein allgemeiner Satz für beliebige Verfahren.

## 6. Nachrechnung

**Nachgerechnet:** `check.py` (ZIP) prüft drei Dinge.
1. Punktweise Algebra unabhängig über GF(4) für alle 2880 Rahmen mit q₀≠0 und die vier Basisvektoren von (h,p), also 11520 Fälle. Die überprüften Identitäten sind linear in (h,p), daher erfassen sie dort alle Eingaben für jeden Rahmen. (4), (7) und die sechs Koeffizientenauswertungen werden direkt verglichen. Dies ist keine Aufzählung von Verfahren und ersetzt die Dimensionsherleitung nicht.
2. Exakte rationale Linearformen: Q1/Q2, Q, QP, Fables altes Zertifikat, die drei neuen Zertifikate. Keine Optimierung mit Rundungsfehler.
3. Notwendige Ganzzahlprofile analog zu Fables schranke.py. Alte Tafel mit der alten Q-Grenze; neue Tafel mit Q und Q1′ zusätzlich, und denselben übrigen Filtern. Beginn bei der bereits zertifizierten jeweiligen linearen k-Obergrenze. Da die neuen Obergrenzen in ρ monoton fallen, genügt in der Relaxation die kleinste zulässige Zahl ρ=max(0,3n−m).

| m | k höchstens, Fable | k höchstens, Q | R mindestens, Fable | R mindestens, Q |
|---:|---:|---:|---:|---:|
| 173 | 19 | 18 | 846 | 847 |
| 182 | 20 | 19 | 890 | 891 |
| 191 | 21 | 20 | 934 | 935 |
| 200 | 22 | 21 | 978 | 979 |
| 228 | 25 | 24 | 1115 | 1116 |
| 500 | 55 | 54 | 2445 | 2446 |
| 600 | 66 | 65 | 2934 | 2935 |
| 700 | 77 | 76 | 3423 | 3424 |

Korrekte Referenzausgabe siehe ZIP; die erste neue Breite ist 173 statt der ersten Wirkung von Fables Alt bei 209 gegenüber seiner früheren Basis. Alle 700 Breiten erfüllen das exakte Zertifikat. 111 Breiten verbessern Fables notwendige Profilarithmetik. Die Tabelle behauptet keine neuen exakten Tensorränge.

`run.sh` führt den Prüfer neu aus und vergleicht mit `ref.txt`. Mit PYTHONSAFEPATH=1 Code 0, Referenzvergleich OK. Voller Lauf lokal unter einer Sekunde. Die Quellen der Testprogramme sind im ZIP; keine Suche nach einer Faktorliste oder nach einem neuen Verfahren.

## 7. Wo die Technik noch hängt

**Hergeleitet / nachgerechnet.** An der Ecke der Relaxation ist

    g=e=μ=0, d=1, q=1, D=u=2, ρ=2/3, t=0,
    k=68/3, m=619/3, K=24.

I1, I2, Alt, Q1 und Q2 sind erfüllt; das kombinierte Zertifikat wird zur Gleichheit. Alle Skalierungswerte sind rational, die Ecke lässt sich auf ganze Zahlen skalieren. Sie ist ausdrücklich kein Verfahren. Die linearen Zeilen können daher allein die neue Steigung nicht verbessern. Entscheidend ist jetzt nicht mehr Fables alte Ecke ρ=2d, sondern die Lage mit ρ=2d/3 und ohne gemeinsamen Normalenkanal (t=0). Die Normalisierung durch ℓ zeigte, dass der frühere 6B-Ansatz unnötig teuer war, ohne den von Fable beschriebenen Diagonalfehler über die Frobenius-Farbe isolieren zu müssen.

**Vermutet (gezielter weiterer Hebel).** Bei t=0, D=u und μ=0 ist der raw nichtnormale Quotient die alleinige Fehlerquelle. Um näher an β=6 zu gelangen, wäre zu zeigen, dass in diesem Quotienten die zwei rohen Komponenten Φ,Ξ und η nicht ihre maximalen gemeinsamen Ränge im sechsstelligen Grundraum ausreizen können. Die bisherige Rechnung erlaubt den Rang 6u der Grundauswertung und den vollen Rang 3η₀ des Rests; an der Ecke sind beide Preise straff. Reine Verbesserungen an der Normalenraumzählung bei t>0 treffen diese Ecke nicht. Hier bietet sich eine Untersuchung der Bildräume von Φ,Ξ bei t=0 an, oder eine zusätzliche globale Kopplung mit den Brent-Ausgabegleichungen. Keine solche Verbesserung wird in diesem Bericht vorausgesetzt.

Die frühere spezielle Aussage G3 (k=1, d+e≤2) wird nicht auf allgemeine k hochgerechnet. QP ist vielmehr ihre relationenabhängige, asymptotisch wirksame Verallgemeinerung mit einer anderen Beweistechnik auf denselben allgemeinen Rahmenlemmata. Ein weiterer Versuch, den Diagonalteil einfach aus den drei Offdiagonalfehlern zu rekonstruieren, ist nicht nötig; der Diagonalteil zz wird in §3.3 direkt mit 2t+η₀ bepreist. Das schließt die Lücke, die Fables früherer Versuch über die Frobenius-Farbe offenließ, nur für die vollständige Preisrechnung, nicht als Behauptung einer generellen Rekonstruktion des Diagonals.

