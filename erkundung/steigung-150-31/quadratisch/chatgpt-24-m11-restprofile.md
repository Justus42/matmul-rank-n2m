Außerhalb der Stufen, ungeprüft, kein Status.

# m=11, r=54: die drei Restprofile für (4,0,1,0,0,4,0)

## 0. Lesestand, Rahmen und Fehlerkontrolle

**übernommen (Quelle)** — Main beim Abruf: `87f96c227ac50aeef7ca4913247e01222a4d00e2`. Vollständig gelesen: `erkundung/sol-m11-zwei/herleitung.md` (im Folgenden SOL2) und danach `erkundung/sol-m11/herleitung.md` (SOL1). Gezielt benutzt: C14 §3, C15 B3, C19 §§2–3, C21 §§3–5, C10 §§1–2, C3 R1/R3, Astra-Lage drei (2)–(4c). C-Dateien sind relativ zu `erkundung/steigung-150-31/quadratisch/` bezeichnet. Die von dir ausgeschlossenen Dateien wurden nicht gelesen. Alle Rechnungen verwenden den einen in SOL2 festgelegten generischen Scherrahmen mit SC, FE, 2≠0. Keine Änderung des Repositories, keine Formalisierung.

**hergeleitet (Prosa)** — In den für diese Rechnung verwendeten Eingängen von SOL2 finde ich keinen Fehler. Insbesondere stimmen die Dimensionen dim K′=21, dim K″=34, dim Z=12, n=4, s=0 und die beiden Koszul-Sättigungen. Die Richtungsabschlüsse aus SOL2, „Rahmen und Richtungsabschlüsse“, werden unten nur unter der dort genannten Voraussetzung D_a(H)=0 benutzt. Der feste Zweig fällt vollständig, der bewegte Zweig t_λ=0 fällt für v₀∈J. Für die übrigen Zweige werden zusätzliche notwendige Gleichungen hergeleitet, kein vollständiger Ausschluss beansprucht.

**übernommen (Quelle)** — Bezeichnungen wie SOL2: P ist Projektion modulo K″, B(x)=P(b₀x), L=Fv₀=ker(B|K′), U=K′∩F^Ω, M=K″∩F^Ω, N=U⊕Z. Es gilt K′=S=JP₁, K″=K′+M, dim M/N=1. Ξ hat Kern K′⊕Z, Ξ(M)=L. Die Richtung μ stabilisiert M, m₀=a_μ hat auf B_* den Wert t_*. λ=(1,T) ist bezüglich z konstant und generisch, ℓ=a_λ, ζ=P(ℓη)≠0 für Ξ(η)=v₀, η∈M. B(E)=Fζ. Für ρ=1,2 gilt D_ℓ(H)=0, H_λ=H, D_ℓ(K′)=J. Die linearen Relationsräume auf H haben Dimension ρ; die quadratischen und kubischen Kerne der in SOL2 beschriebenen Präsentation werden von den linearen Relationen erzeugt. [SOL2, Rahmen und Richtungsabschlüsse; Positiver Projektionsrang; SOL1 (1)–(5); C15 B3.]

**übernommen (Quelle)** — Die Blockidentitäten (1),(2) von SOL1/SOL2 lauten für x∈K′ und y∈K″:

    Ξ(b₀x)=x−γ(x)v₀,
    P(c_λx)=γ(x)ζ, P(c_μx)=0,
    Ξ(y)=qv₀  ⇒  P(ℓy)=qζ.

Im bewegten Block gilt außerdem Ξ(b₀v₀)=v₀, c_λv₀∈M und L∩U=0. Die Rohgeometrie liefert μ′=α_d μ+β_d λ mit β_d≠0, den festen affinen Punkt P_* und auf B_*:

    b₀c_μ=α_d c_μ+β_d c_λ,
    c_μ=−β_d(ℓ−ℓ_*),
    b₀(ℓ−ℓ_*)=α_d(ℓ−ℓ_*)−c_λ.                 (SOL1 3–4)

[SOL1, Gemeinsame Blockrechnung; SOL2, Positiver Projektionsrang/Bewegte Rohnormale; C19 (19.1),(19.5),(19.6); C21 (21.5),(21.8).]

## 1. Feste Rohnormale, (1,1,1,1,ρ), ρ=1,2

### 1.1 Ein gemeinsames Quotientenlemma

**hergeleitet (Prosa)** — Der Multiplikator m₀ stabilisiert K″. In der Tat m₀K′⊆K″ nach Definition und m₀M⊆M nach dem Blockabschluss, und K″=K′+M. Daher induziert er einen Operator \bar m₀ auf F^r/K″. Dieser Operator ist diagonaliserbar über F: Der ursprüngliche diagonale Operator erfüllt das Polynom ∏_{t∈Wert(m₀)}(X−t) mit paarweise verschiedenen Linearfaktoren, also auch sein Quotient. Insbesondere

    ker(\bar m₀−t_* I) ∩ im(\bar m₀−t_* I)=0.       (24.1)

**hergeleitet (Prosa)** — Auf Fζ wirkt \bar m₀ als t_* nach SOL1 (1) und der Blockzerlegung (auch SOL2, Positiver Projektionsrang). Eine weitere Konsequenz gilt für beide Blockarten:

    L ∩ J = 0.                                      (24.2)

Denn wäre 0≠x∈L∩J, läge m₀x∈K′. Aus der Kommutativität der punktweisen Multiplikatoren folgt B(m₀x)=\bar m₀ B(x)=0. Somit m₀x∈L=Fx. Das ist ein affiner linearer Annullator auf einem Nichtnullvektor von J, im Widerspruch zu K35a. Die Richtung μ ist nichtnull. Hier genügt sogar K35a auf J; die stärkere Annullatorfreiheit auf K′ für ρ≤2 wird nicht benötigt. [SOL2, Rahmen und Richtungsabschlüsse; C4 K35a; SOL1, Quotienten und Kopplung.]

### 1.2 Prüfung des Hinweises und der nächste Abstieg

**übernommen (Quelle)** — Im festen Zweig gilt E=⟨p,m₀p⟩, B(p)≠0, L=F(m₀−t_*)p, p|Y≠0, v₀|Y≠0, D_{m₀}(H)=0, u_μ(H)=w_μ(H)=0, c_μψ(H)=0, u_λ|H=φp, H_e=C=ker φ. [SOL2, Feste Rohnormale und letzte Tabellenzeile.]

**hergeleitet (Prosa)** — Der Hinweis trägt exakt: p,m₀p∈K′=S und D_{m₀}(K′)=J, da D_{m₀}(H)=0 und beide Koszul-Sättigungen gelten. Also p∈J. Der zweite Abstieg ist nicht zulässig, und vor dem endgültigen Widerspruch liefert (24.2) sogar die gegenteilige notwendige Bedingung: m₀p∉J. Andernfalls wäre 0≠(m₀−t_*)p∈L∩J. Insbesondere p∉H_μ=H. Diese Feststellung verwendet nicht, dass m₀²p in K′ läge.

### 1.3 Ausschluss durch die Projektionsgerade

**hergeleitet (Prosa)** — Normiere v₀=(m₀−t_*)p; damit wird ζ wie in SOL1 (1) entsprechend normiert. Weil p∈J, gilt c_λp∈M nach T17 (mit der nullten Komponente), und wegen T17 auch

    P(c_λ m₀p)=P(m₀ c_λp)=0.

Die zweite Gleichheit benutzt m₀M⊆M. Folglich

    P(c_λv₀)=P(c_λ m₀p)−t_*P(c_λp)=0.               (24.3)

Diese Rechnung ist eine Anwendung der Minorenidentität auf p∈J, nicht auf den zunächst nur in K′ liegenden Vektor m₀p. [SOL1 (2), (5); Übergabe T17; C19 (19.1).]

**hergeleitet (Prosa)** — Aus (24.3) und SOL1 (2) folgt γ(v₀)=0, also Ξ(b₀v₀)=v₀. Da v₀∈L, ist b₀v₀∈K″. SOL1 (1) ergibt

    P(ℓ b₀ v₀)=ζ ≠0.                                 (24.4)

Andererseits gilt punktweise ℓ b₀ v₀=(m₀−t_*)ℓ b₀p. Die Quotientenprojektion darf hier mit m₀, aber nicht pauschal mit ℓ vertauscht werden. Damit

    ζ = P((m₀−t_*)ℓ b₀p)
      = (\bar m₀−t_* I)P(ℓ b₀p).

Dies liegt nach (24.1) nicht im t_*-Eigenraum, sofern es nicht null ist. ζ ist aber ein Nichtnullvektor genau dieses Eigenraums. Widerspruch.

**hergeleitet (Prosa)** — Die gesamte erste Tabellenzeile (feste Rohnormale), für ρ=1 und ρ=2, entfällt. Es wird weder m₀p∈J noch ein Y-Zeuge benötigt. Der neue Hebel ist die Diagonaliserbarkeit des auf dem Quotienten induzierten Operators, zusammen mit T17 auf dem durch den Richtungsabschluss gewonnenen Vektor p∈J.

## 2. Bewegte Rohnormale, (1,1,0,1,ρ)

**übernommen (Quelle)** — In dieser Zeile sind u_λ(H)=u_μ(H)=L, u_δ(H)=0 für eine zu μ unabhängige Richtung δ, E=⟨v₀,a_δv₀⟩ und B(a_δv₀)≠0. Schreibe d_δ=a_δ und u_μ|H=φv₀, H_e=C=ker φ. Ξ(b₀v₀)=v₀, c_λv₀∈M, L∩U=0. [SOL2, Bewegte Rohnormale, Verbleibende Zweige; SOL1 (3)–(8).]

### 2.1 Der Unterfall v₀∈J

**hergeleitet (Prosa)** — Dieser Unterfall entfällt unmittelbar durch (24.2). Er benötigt weder die Ableitung für δ noch die spezielle Geometrie des bewegten Blocks. Insbesondere muss δ eine Ausnahmerichtung sein: Wäre D_{d_δ}(H)=0, so läge v₀ wegen v₀,d_δv₀∈K′ im Raum D_{d_δ}(K′)=J. Nach der Richtungsanalyse in SOL2 gibt es höchstens eine solche Richtung für ρ=1 und höchstens zwei für ρ=2.

### 2.2 Der Unterfall v₀∉J: ein exakter zusätzlicher Kettenvektor

**hergeleitet (Prosa)** — Wähle h∈H mit φ(h)=1 und schreibe h=q_z ξ, a_i h=q_z η_i mit q_z=q−z p_β. Setze h^d=q_z \dot ξ, wobei der Punkt die Ableitung der Eingabekoeffizienten bezüglich z bedeutet. Für die ursprünglichen zwei festen Koordinatenrichtungen folgt aus den Taylorpolynomen aus SOL1 (6), durch Ableitung von R_i(z;ξ,η_i)=0,

    q_z \dot η_i − a_i h^d = u_i(h).

Erst danach wird mit μ bzw. δ kombiniert. Deshalb ist auch bei bewegten Richtungen gültig:

    d_δ h^d ∈ J,   m₀ h^d+v₀ ∈ J.                  (24.5)

Da v₀∉J, liegt h^d nicht in H. [SOL1 (6); C21 §3; SOL2, Richtungsabschlüsse.]

**hergeleitet (Prosa)** — Koszul-Sättigung auf H³ liefert aus h^d∈H_δ die Darstellung h^d=y+m₀k mit y∈H und k∈D_{d_δ}(H). Explizit kann in den formalen Koordinaten (1,d_δ,m₀) das Tripel (−d_δ h^d,h^d,0) als

    (d_δ h₁ + m₀ h₂, −h₁ + m₀ h₃, −h₂ − d_δ h₃)

mit h_i∈H geschrieben werden. Die dritte Komponente erzwingt d_δh₃∈H; setze k=h₃, y=−h₁. Die zweite Gleichung in (24.5) gibt deshalb

    0≠k ∈ D_{d_δ}(H),   m₀² k + v₀ ∈ J.             (24.6)

Da m₀k∈J und v₀∉J, liegt m₀²k zwar in K′, aber nicht in J. Auch m₀³k∉K′: Sonst folgte aus (24.6) m₀v₀∈K′, und B(m₀v₀)=0 würde einen Eigenvektor v₀ in K′ liefern. SOL2 verbietet einen solchen für ρ≤2. [SOL2, Rahmen und Richtungsabschlüsse; C14 §3.]

### 2.3 Bewegte Ableitung in der tatsächlichen Nullrichtung δ

**hergeleitet (Prosa)** — Schreibe δ′=a_d δ+b_d μ, mit a_d,b_d∈F. Die Rechnung von SOL1 (6), vor Anwendung der speziellen Bildinklusion (5), gilt auch für δ, weil u_δ(h)=0. Sie liefert

    2w_δ(h)+u_{δ′}(h)=−u_δ(h^d).

Hier ist u_δ auf H_δ definiert, und h^d∈H_δ nach (24.5). Es wird keine Bildinklusion u_δ(H_δ)⊆L angenommen. Da y∈H und k,d_δk∈H, gilt durch Ausmultiplizieren

    u_δ(m₀k)
       = u_μ(d_δk) + m₀u_δ(k) − d_δu_μ(k)
       = φ(d_δk)v₀ − φ(k)d_δv₀.

Dabei gehören m₀k und d_δm₀k=m₀(d_δk) zu J. Somit

    2w_δ(h) = φ(k)d_δv₀ − (b_d+φ(d_δk))v₀.          (24.7)

[Übergabe D2*/L4; SOL1 (6); C10 §1; C21 §3.]

**hergeleitet (Prosa)** — Der Vektor w_δ(h) kann nicht null sein. Andernfalls folgt aus D2* c_δψ(h)=0. Weil H_e=C=ker φ und φ(h)=1, gilt ψ(x)=φ(x)ψ(h) auf ganz H, also c_δψ(H)=0. Für jedes x∈D_{d_δ}(H) liefert die Produktidentität (C10 §1)

    ψ(d_δx)=d_δψ(x)−c_δx+u_δ(x)|Ω.

Nach Multiplikation mit c_δ und u_δ(H)=0 folgt c_δ²x=0, also c_δx=0. T7 auf dem Koszul-Tripel in Richtung δ liefert x=0, entgegen (24.6). Das Argument differenziert die Richtung δ nicht erneut und gilt unabhängig davon, ob δ konstant ist.

**hergeleitet (Prosa)** — D2* gibt w_δ(h)∈U. Wegen L∩U=0 und (24.7) ist also φ(k)≠0. Setze

    t_δ = (b_d+φ(d_δk))/φ(k),
    g_δ=(d_δ−t_δ)v₀=2w_δ(h)/φ(k).

Dann gelten die zusätzlichen notwendigen Bedingungen

    E∩U=Fg_δ,    B(g_δ)=B(d_δv₀)≠0,
    (d_δ−t_δ)v₀|Y=0,    q_Y=1,
    w_δ(x)=(φ(k)/2) φ(x)g_δ   für x∈H.              (24.8)

Die letzte Gleichung folgt aus w_δ=−c_δψ, da u_δ(H)=0. Die erste benutzt dim E=2 und v₀|Y≠0. Im Besonderen liegt der gesamte Y-Träger von v₀ auf einer d_δ-Niveaugeraden. Diese Niveaugerade darf nicht ohne weiteren Nachweis mit der durch P_* verlaufenden Geraden identifiziert werden.

**hergeleitet (Prosa)** — Eine weitere punktweise Bedingung folgt ohne Projektion. Für k aus (24.6) ergibt die ψ-Produktidentität

    c_δ k=(d_δ φ(k)−φ(d_δk))ψ(h)  auf Ω.

Zusammen mit (24.8) und D2* ergibt sich für s_δ=φ(d_δk)/φ(k):

    c_δ² k=−(φ(k)²/2)(d_δ−s_δ)(d_δ−t_δ)v₀.          (24.9)

Beide Seiten verschwinden auf Y. Dies ist eine neue Ketten-/Trägergleichung, keine Behauptung, dass c_δ²k in J läge.

### 2.4 Der Zeuge bei ρ=2

**übernommen (Quelle)** — Für ρ=2 gibt es genau eine quadratische Relation auf C. Wähle zwei formale lineare Relationen r₁,r₂ auf H und h_*∈H mit φ(h_*)=1 (hier ein Vektor, nicht der numerische Defekt h_*=0). Schreibe r₁=h_*f+R₁, r₂=h_*g+R₂ mit R_i∈C⊗P₁. f,g sind unabhängig, weil keine lineare Relation auf C existiert. Die Relation auf C ist 𝓡=gR₁−fR₂=g r₁−f r₂. Ihr Zeuge e_𝓡∈E erfüllt e_𝓡|Y≠0 und e_𝓡|Ω∈Z. [SOL2, Verbleibende Zweige; Q2/Q17 in C2 §1.]

**hergeleitet (Prosa)** — Allgemeine explizite Formel für diesen Zeugen, in formalen Koordinaten (X₀,X_γ,X_μ), mit p_γ=u_γ(h_*), p_μ=u_μ(h_*):

    e_𝓡 = (f(a)g_γ−g(a)f_γ)p_γ
          +(f(a)g_μ−g(a)f_μ)p_μ.                    (24.10)

Zur Rechnung: Für r=∑ X_i r_i mit r_i∈H und ∑ a_i r_i=0 gilt u(r)=−∑ u_i(r_i). Für eine Linearform F gilt

    u(F(a)r)=F(a)u(r)+∑ a_i u_F(r_i),

weil π(F(a)r_i)=F(a)π(r_i)−c_F r_i+u_F(r_i) und ∑ a_i r_i=0. Für r₁,g ist dies −g(a)(f_γp_γ+f_μp_μ)+f(a)(g_γp_γ+g_μp_μ), für r₂,f das Negative davon. Die symmetrische Zeilenkontraktion von 𝓡 ist j_i=(g(a)r_{1,i}−f(a)r_{2,i})/2; die sonstigen Terme verschwinden wegen der beiden linearen Relationen. Damit folgt (24.10) mit dem Vorzeichen für 𝓡=g r₁−f r₂ und e_𝓡=u(j(𝓡)). Keine Konstanz der Koeffizienten f,g in z wird benutzt. [Q17, C2 §1; Übergabe §2.2, D2*.]

**hergeleitet (Prosa)** — In der vorliegenden Zeile wähle γ=δ. Dann p_δ=0, p_μ=v₀. Mit f=f₀ X₀+f_δ X_δ+f_μ X_μ und analog g ergibt (24.10)

    e_𝓡=(A+D d_δ)v₀,
    A=f₀g_μ−g₀f_μ,  D=f_δg_μ−g_δ f_μ.              (24.11)

Im letzten Ausdruck g_δ ist der Koeffizient der Form g gemeint, nicht der in (24.8) definierte Vektor; äquivalent D=f_δ·[X_μ]g−[X_δ]g·f_μ. Insbesondere A+D t_δ≠0 wegen e_𝓡|Y≠0.

**hergeleitet (Prosa)** — Auch die Ausnahmebreite ist jetzt bestimmt: dim D_{d_δ}(H)=1 für beide Werte von ρ. Für ρ=1 ist dies bereits die lineare Relationsdimension. Für ρ=2 würde eine Dimension zwei zwei unabhängige lineare Relationen allein in X₀,X_δ liefern (aus x,d_δx∈H). Diese bildeten die Basis r₁,r₂, also wären f_μ=g_μ=0. Dann wäre e_𝓡=0 in (24.11), Widerspruch. Zusammen mit (24.6) bleibt exakt eine Dimension. Somit ist k bis auf Skalar der einzige Nichtnullvektor im gerichteten Abschluss; (24.7) fixiert für das gewählte h und dessen Ableitung seinen φ-Wert.

**hergeleitet (Prosa)** — Für ρ=2 bilden g_δ aus (24.8) und e_𝓡 eine Basis von E, weil erstgenannter Vektor auf Ω getragen ist und letzterer nicht auf Y verschwindet. Daher E|Ω⊆N, insbesondere v₀|Ω∈N. Schreibe δ=d_λ λ+d_μ μ, d_λ≠0, und d_* = d_λℓ_*+d_μt_* = a_δ(P_*). Auf B_* ist d_δ−d_* = d_λ(ℓ−ℓ_*). Mit (SOL1 4) ergibt sich auf B_*:

    b₀g_δ = α_d g_δ +(d_*−t_δ)(b₀−α_d)v₀
             − d_λ c_λv₀.

Nach Nullfortsetzung aller Ω-Einschränkungen gilt daher

    0≠B(g_δ)=(d_*−t_δ) P(b₀(v₀|Ω)).                (24.12)

Denn g_δ∈U, c_λv₀∈M, v₀|Ω∈N⊆M, und außerhalb B_* stabilisieren b₀ und die Faserfunktionen die Räume M_B=N_B. Insbesondere t_δ≠d_* und b₀(v₀|Ω)∉M. Die Einschränkung v₀|Ω ist im Allgemeinen nicht Element von K′; genau deshalb ist dies mit B(v₀)=0 zunächst verträglich.

**offen** — Für ρ=1 bleibt (24.5)–(24.9) mit dem einzigen speziellen Abschluss, für ρ=2 zusätzlich (24.11),(24.12). Der verbleibende Unterfall ist v₀∉J, dim D_{d_δ}(H)=1, q_Y=1 und w_δ(H)≠0. Eine hinreichende noch fehlende Aussage wäre, dass m₀²k+v₀∈J für k aus (24.6) mit φ(k)≠0 nicht mit v₀∈L und (24.7)–(24.9) verträglich ist. Für ρ=2 genügte auch b₀(v₀|Ω)∈M oder t_δ=d_* unter den dortigen Zusatzbedingungen. Beides folgt nicht aus der bloßen Nullrichtung oder der Rohgeradengeometrie. Insbesondere liefert c_δψ=0 nur die Nullheit des gerichteten Abschlusses, nicht automatisch eine spezielle Lage des affinen Y-Trägers; in der eigentlichen Restkonfiguration ist c_δψ sogar nichtnull. Kein allgemeiner Ausschluss dieser speziellen Richtung hergeleitet.

## 3. Bewegte Rohnormale, (1,1,1,1,ρ)

**übernommen (Quelle)** — In dieser Zeile E=⟨p,v₀⟩, B(p)=bζ≠0, u_λ|H=φp, u_μ|H=φv₀ und L∩U=0. Die dritte Koszul-Familie und (1)–(2) liefern die Kopplung aus SOL2:

    (m₀−σ)p=(ℓ+τ₀)v₀,   σ=t_*−1/b.                 (24.13)

Es gilt σ≠t_*. C=H_e=ker φ. [SOL2, Bewegte Rohnormale und mittlere Tabellenzeile; SOL1 (1)–(8).]

### 3.1 Zwei ausgeschlossene Zugehörigkeiten

**hergeleitet (Prosa)** — Aus (24.2) folgt v₀∉J. Auch p∉J: Wäre p∈J, dann m₀p∈K′, und (24.13) lieferte ℓv₀∈K′. Wegen des generischen Richtungsabschlusses läge v₀ in D_ℓ(K′)=J, Widerspruch. Insbesondere ist der in §1 erfolgreiche Abstieg in diesem Zweig nicht direkt verfügbar.

**hergeleitet (Prosa)** — Noch genauer gilt: E∩J hat Dimension höchstens eins; falls es nicht null ist, wird es durch p+kv₀ für einen Skalar k erzeugt. Denn v₀∉J. Aus m₀(p+kv₀)∈K′ und (24.13) folgt (ℓ+k m₀)v₀∈K′. Die Richtung λ+kμ ist deshalb eine der höchstens zwei speziellen Richtungen (bei ρ=1 höchstens eine). Dies benutzt nicht, dass μ selbst ein generischer Richtungsparameter wäre. Auch m₀v₀∉K′, denn B(m₀v₀)=0 würde den nach SOL2 unmöglichen Eigenvektor v₀∈K′ liefern. [SOL2, Rahmen und Richtungsabschlüsse, Verbleibende Zweige.]

### 3.2 Gemeinsame Ableitung und die Stelle der gekoppelten linearen Formen

**hergeleitet (Prosa)** — Für h∈H mit φ(h)=1 ergibt dieselbe Ableitung wie (24.5)

    ℓ h^d+p ∈ J,    m₀ h^d+v₀ ∈ J.

Es gilt h^d∈J\H, da v₀∉J. Also existieren j_λ,j_μ∈J mit p=j_λ−ℓ h^d und v₀=j_μ−m₀h^d. Einsetzen in (24.13) ergibt die exakte Relation

    (m₀−σ)j_λ − (ℓ+τ₀)j_μ
             +(σℓ+τ₀m₀) h^d =0.                 (24.14)

Diese liegt auf der Stufe der linearen Produkte von J und muss in die Koszul-Sättigung aus e=0 passen. Sie ist nicht gleichbedeutend mit p oder v₀ in J.

**hergeleitet (Prosa)** — Setze in formalen Koordinaten D=X_μ−σX₀, F_L=X_λ+τ₀X₀. Die beiden Linearformen haben den affinen Schnittpunkt P_c=(1,−τ₀,σ) in diesen Koordinaten. Dieser liegt nicht auf der durch m₀=t_* beschriebenen Ausnahmegeraden. Für formale Vertreter Q_p,Q_v von p,v₀ im Raum (H⊗P₂)⊕(G⊗P₁) der SOL2-Präsentation, dim G=ρ−1, ergibt (24.13) eine kubische Relation

    D Q_p − F_L Q_v = ∑_{i=1}^ρ A_i r_i,             (24.15)

mit A_i∈P₂ und linearen Relationsvektoren r_i auf H, ohne G-Komponente rechts. [SOL2, Rahmen und Richtungsabschlüsse.]

**hergeleitet (Prosa)** — Falls die vierkomponentigen Spalten r_i(P_c) unabhängig sind, folgt A_i(P_c)=0 aus Auswertung von (24.15). Das homogene Ideal des affinen projektiven Punktes P_c ist (D,F_L), also A_i=D U_i+F_L V_i mit U_i,V_i∈P₁. Damit

    D (Q_p−∑ U_i r_i)=F_L (Q_v+∑ V_i r_i).

Die beiden Linearformen sind teilerfremd. Division komponentenweise liefert einen gemeinsamen Vertreter R∈(H⊗P₁)⊕G mit Q_p−∑U_i r_i=F_L R und Q_v+∑V_i r_i=D R. Nach Auswertung:

    p=(ℓ+τ₀)j,   v₀=(m₀−σ)j,   0≠j∈J.            (24.16)

Dann ist 0≠B(j) ein σ-Eigenvektor von \bar m₀: B(j)≠0 nach (24.2), und (\bar m₀−σ I)B(j)=B(v₀)=0. Dieser Eigenwert ist vom t_*-Eigenwert ζ verschieden. Das ist kein Widerspruch, weil ℓ nicht als Operator auf F^r/K″ vorausgesetzt werden darf. Die Alternative zum gemeinsamen Lift (24.16) ist ein tatsächlicher Rangabfall der linearen Relationsspalten am Punkt P_c; die Unabhängigkeit modulo jeder einzelnen Linearform aus SOL2 verbietet einen solchen Rangabfall an einem Punkt nicht.

### 3.3 Der Zeuge bei ρ=2 liefert eine Nichtinzidenz

**hergeleitet (Prosa)** — Benutze (24.10) mit γ=λ. Schreibe f=f₀X₀+f_λX_λ+f_μX_μ, g analog, und definiere die drei 2×2-Minoren

    A = f₀g_λ−g₀f_λ,
    B_f = f₀g_μ−g₀f_μ,
    D_f = f_λg_μ−f_μg_λ.

Dann lautet (24.10), vor Benutzung der Kopplung,

    e_𝓡 = (A−D_f m₀)p + (B_f+D_f ℓ)v₀.

Mit m₀p=σp+(ℓ+τ₀)v₀ folgt

    e_𝓡=(A−D_f σ)p + (B_f−D_f τ₀)v₀.               (24.17)

Die beiden Koeffizienten sind zugleich f(P_c)g_λ−g(P_c)f_λ und f(P_c)g_μ−g(P_c)f_μ. Q17 verlangt, dass mindestens einer nichtnull ist (genauer, die angegebene Linearkombination hat nichtnulligen Y-Wert und Ω-Wert in Z). Damit

    (f(P_c),g(P_c)) ≠ (0,0).                          (24.18)

Bei D_f≠0 ist die Nichtnullheit von e_𝓡 als globalem Vektor sogar äquivalent zu (24.18). Bei D_f=0 sind A,B_f nicht beide null, weil f,g unabhängig sind; auch dann gilt (24.18). Dies ist eine neue Inzidenzbedingung für die beiden linearen Relationsbilder im eindimensionalen Quotienten H/C, nicht die Behauptung, dass r₁(P_c),r₂(P_c) unabhängig seien. [SOL2, Verbleibende Zweige; Q2/Q17.]

**hergeleitet (Prosa)** — Falls q_Y=1, ist E∩U eine Gerade. Weil v₀|Y≠0, gibt es genau einen Skalar k_Y mit g_Y:=p−k_Y v₀∈U. Wegen B(g_Y)=bζ≠0 ist g_Y nichtnull. Aus (24.13) folgt auf Y die Trägergleichung

    [k_Y(m₀−σ)−(ℓ+τ₀)] v₀|Y=0.                    (24.19)

Sie legt die Y-Lage auf eine affine Gerade durch P_c fest, ohne die Lage auf B_* zu bestimmen. Bei ρ=2 bilden g_Y und e_𝓡 eine Basis von E und E|Ω⊆N; außerdem ergibt (24.17) den zusätzlichen Nichtnulltest k_Y(A−D_fσ)+B_f−D_fτ₀≠0. Für q_Y=2 ist E∩U=0; der einzelne Zeuge (24.17) genügt dann nicht für E|Ω⊆N. q_Y=0 ist wegen v₀|Y≠0 ausgeschlossen. [SOL2, Bewegte Rohnormale; Q17-Zeuge.]

**offen** — In dieser Zeile bleiben p,v₀∉J und die Gleichungen (24.13)–(24.15) erhalten. Für ρ=2 muss zusätzlich (24.17) mit e_𝓡|Y≠0, e_𝓡|Ω∈Z und (24.18) gelten. Eine hinreichende fehlende Aussage wäre p∈J (oder v₀∈J) aus der Kopplung und den beiden gemeinsamen Eingabeabschlüssen; das würde §3.1 sofort widersprechen. Eine weniger pauschale Angriffsstelle ist die Alternative (24.15): entweder verbietet man den Rangabfall am Punkt P_c und danach den Lift (24.16), oder man zeigt, dass auch ein solcher Rangabfall mit (24.17) und Q17 unvereinbar ist. Keine dieser beiden Alternativen ist hier vollständig ausgeschlossen. Insbesondere darf der Quotientenoperatortrick aus §1 nicht mit der zusätzlichen ℓ-Multiplikation in (24.13) wiederholt werden, da ℓK″ nicht in K″ liegt.

## 4. Status und Quellen

**hergeleitet (Prosa)** — Der feste Block mit t_λ=1 entfällt für beide Werte von ρ. Das ist unabhängig vom Zeugen e_𝓡 und unabhängig von einer Zugehörigkeit m₀p zu J. Allgemein gilt für die positiven Blockprofile L∩J=0. Damit entfällt im bewegten Block t_λ=0 der Unterfall v₀∈J. Im verbleibenden speziellen Richtungszweig sind der gerichtete Abschluss eindimensional, der zweite Fehler in Nullrichtung nichtnull und q_Y=1. In der dritten Zeile sind p,v₀∉J; die beiden linear gekoppelten Fehler liefern die Punkt- und Zeugenbedingungen (24.15)–(24.19).

**offen** — Die beiden bewegten Tabellenzeilen bleiben allgemein offen. Die während der Bearbeitung erwogene Identifikation einer c_δ-Nullstelle mit der Niveaugeraden durch P_* ist unzulässig; aus c_δ=0 folgt auf B_* nur die entsprechende gemeinsame b₀-Lage mittels SOL1 (3), nicht diese Inzidenz. Keiner der obigen Ausschlüsse benutzt diese Identifikation. Es wurde kein numerisches Verfahren konstruiert und keine Aussage über die vollständige Realisierbarkeit der Restprofile gemacht. Die neuen Prosarechnungen, insbesondere (24.1)–(24.4), (24.7), (24.10) und (24.12), sind zur unabhängigen Gegenlesung vorgesehen.

**übernommen (Quelle)** — Quellen am in §0 genannten Main-Commit: `erkundung/sol-m11-zwei/herleitung.md`, vollständig, insbesondere Rahmen und Richtungsabschlüsse, Positiver Projektionsrang, Feste/Bewegte Rohnormale, Verbleibende Zweige; `erkundung/sol-m11/herleitung.md`, vollständig, insbesondere Gemeinsame Blockrechnung (1)–(8); `erkundung/steigung-150-31/uebergabe-chatgpt.md`, T7,T17,D2*,L1–L4 (in den genannten Herleitungen verwendet); `erkundung/astra-lage-3/antwort.md`, (2)–(4c); C14 §3, C15 B3, C19 §§2–3, C21 §§3–5, C10 §§1–2, C3 R1/R3, C4 K35a und C2 Q2/Q17 (Quellen der jeweils ausdrücklich bezeichneten Bausteine). Keine Datei aus den ausgeschlossenen Kategorien als Quelle benutzt.

| Marke | Zeile (Reihenfolge des Auftrags) | ρ | Ergebnis bzw. kleinste noch fehlende Aussage |
|---|---|---|---|
| **hergeleitet (Prosa)** | Fest, (1,1,1,1,ρ) | 1,2 | Ausgeschlossen durch (24.3),(24.4) und die disjunkten Eigen-/Bildräume (24.1). |
| **hergeleitet (Prosa)** | Bewegt, (1,1,0,1,ρ), v₀∈J | 1,2 | Ausgeschlossen durch L∩J=0, (24.2). |
| **offen** | Bewegt, (1,1,0,1,ρ), v₀∉J | 1 | Einzige spezielle δ-Kette mit (24.6)–(24.9), q_Y=1; ihre Verträglichkeit mit v₀∈L fehlt auszuschließen. |
| **offen** | Bewegt, (1,1,0,1,ρ), v₀∉J | 2 | Dieselbe Kette, außerdem (24.11),(24.12); es genügte t_δ=d_* oder b₀(v₀|Ω)∈M. |
| **offen** | Bewegt, (1,1,1,1,ρ) | 1 | p,v₀∉J; Kopplung (24.13) und Lift-/Rangabfallalternative (24.15)–(24.16) unverträglich machen. |
| **offen** | Bewegt, (1,1,1,1,ρ) | 2 | Zusätzlich Zeuge (24.17), Nichtinzidenz (24.18), bei q_Y=1 auch (24.19). Es fehlt ein Ausschluss beider Alternativen von (24.15) unter diesen Zusatzbedingungen. |
