Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung Fable: FR, FE und FP im Zwei-v-Rahmen

**Lesestand:** `Justus42/matmul-rank-n2m`, `main`, Commit `d09708163f1230fe7cfc72ba5df9091867879799`.

## 0. Urteile

| Schritt | Urteil | Korrektur oder fehlender Satz |
|---|---|---|
| FR: Identifikation des Schnittes, auf den S zielt | trägt | Als Eingaberäume im selben konstanten Raum über zwei unabhängigen Transzendenten verstehen. |
| FR: S ⇒ 2t₀ ≤ N₀ | trägt | Ranginvarianz unter Körpererweiterung und Umbenennung; keine Spezialisierung erforderlich. |
| FR: t ≤ t₀ + a* | trägt | Injektion von T/T₀ in E/E₀. |
| FR: a* ≤ 2R | trägt | Voller gemeinsamer erster Fehler auf E, nicht bloß seine Ω-Restriktion. |
| FR: 2t ≤ N + 2R | trägt | Bedingt auf S; keine weitere mathematische Voraussetzung gegenüber der angegebenen Reduktion. |
| FR: RET-Variante 2t ≤ N + 3R − EE | trägt | RET-Kappe gilt mit vollen Fehlerbildern und dem maximalen Richtungsrang des gemeinsamen generischen Rahmens. |
| FR: Spezialisierung / Fassung 0 und ∞ | trägt mit Korrektur | Grenzräume von den neu berechneten Spezialfasern unterscheiden. Die Aussage für ein festes Paar ist hinreichend, nicht ohne Weiteres äquivalent zu S; §6 entsprechend abschwächen. |
| FE: konstante Normalen und Rekonstruktion der Lifts | trägt | Rohe, scherunabhängige Brent-Ausgabe und Projektion auf die jeweilige linke Ausgabekomponente verwenden. |
| FE: E(z) ∩ H(z′) = E(z) ∩ E(z′) = G₀ ⊗ K | trägt | Die Symbole bezeichnen hier die Eingabe-Urbildräume; Gleichheit mit Erweiterung von G₀, nicht nur mit F₀-rationalen Vektoren. |
| FP: (G1)/(G2) durch generische linke Zeile | trägt unter Zusatzvoraussetzung | Ob diese Wahl im bereits fixierten SC/FE-Rahmen zulässig ist, bleibt offen; kein stiller Rahmenwechsel. |
| FP: Pollemma für k = 1 | trägt | Residuenargument gültig; eine kürzere Begründigung folgt direkt aus den drei rohen B-Ausgaben, wie in ZV2 §2.3. |
| FP: Induktion, Teilbarkeit durch Dᵏ, Grad ≥ k−1 | trägt | Die Induktion gilt koordinatenweise; für den Gradschluss ist (G2) und die c-Injektivität nötig. |
| FP: Folgerungen (a)–(d), Vergleich mit ZV2 §2.3 | trägt | Konstantheit relativ zum Konstantenkörper präzisieren; keine Dimensionskappe allein aus dem Gradschluss. |

**hergeleitet (Prosa)** — Gesamturteil: Die beiden für S bereitgestellten Werkzeuge FE und FP und die bedingte Reduktion FR sind im angegebenen Rahmen tragfähig. Im Pollemma finde ich keine mathematische Lücke. Die einzige inhaltliche Korrektur außerhalb der expliziten Zusatzgenerizität betrifft die Bezeichnung der festen 0/∞-Fassung als äquivalent zu S. Für die generische FR-Implikation ist diese Spezialisierung entbehrlich. S selbst bleibt außerhalb dieses Auftrags.

## 1. Rahmen und Lesedisziplin

**übernommen (Quelle)** — Ich verwende Fable §1 sowie ZV (`chatgpt-zweiv.md`) §§1, 3 und ZV2 (`chatgpt-zweiv-2.md`) §2. Der Körper hat Charakteristik 2. Die Rohdaten sind konstant über F₀, F = F₀(z), q_z = q_raw + zp, C_i = A_i + zB_i, D = C₀, a_i = C_i/D, b_i = B_i/D und c_i = b_i + a_i b₀. Produkte und Divisionen der Zeilenvektoren sind koordinatenweise. SC liefert die nichtverschwindenden rationalen Nenner; auf Ω haben die linken Rohformen Rang zwei, auf Y sind a_i konstant und c_i = 0. Es gilt die c-Paar-Injektivität auf H, insbesondere die Injektivität jedes c_i für i = 1,2. Der Rahmen und seine Eingänge werden nicht erneut als Ganzes geprüft.

**übernommen (Quelle)** — J = im q_z, H = J₁, W = J₂, E = ker(ψ|_H), T = E ∩ W, E₀ = E ∩ ker u₁ ∩ ker u₂. Die Fehler u_i sind die vollen Fehler. N = dim E, N₀ = dim E₀, t = dim T, a* = N − N₀. Der konstante Raum G₀ und seine Karte φ liefern q_z(G₀ ⊗ F) = E₀. Die konstante Beschreibung der ersten Lifts ist ZV §3.1 und RET §2.1.

**hergeleitet (Prosa)** — Zur Vermeidung eines Notationswechsels schreibe ich im Folgenden für jeden Ausgaberaum X(s) den Eingaberaum als 𝓧(s) = q_s⁻¹(X(s)). Insbesondere T₀ im Ausgaberaum bedeutet E₀ ∩ W = E₀ ∩ T, und im Zweischervergleich ist 𝓣₀(s) = G₀ ⊗ F₀(s) ∩ 𝓦(s) gemeint. t₀ ist seine Dimension, die wegen der Injektivität von q_s mit der Ausgabedimension übereinstimmt. So sind alle Schnitte im selben K^m gebildet, nicht zwischen unterschiedlich bewegten Bildern im Summandenraum.

## 2. FR (§3.5): bedingte Reduktion

### 2.1 Der von S ausgeschlossene Schnitt und die Dimensionszählung

**hergeleitet (Prosa)** — Für ξ ∈ G₀ ⊗ F gilt q_z ξ ∈ E₀ ⊆ H. Daher ist q_z ξ ∈ W genau dann, wenn die ersten Multiplikate a_i q_z ξ in H liegen, also genau dann, wenn alle zweiten Multiplikate a_i a_j q_z ξ in J liegen (i,j ∈ {1,2}). Die ersten Multiplikate liegen bereits in J; es fehlt hier keine erste Liftbedingung. Die zweite Liftbedingung ist auf Ω gleich

\[
q_z\zeta_{ij}|_\Omega=\frac{C_i(z)C_j(z)}{D(z)}\phi(\xi),
\]

und auf Y gleich \(q_z\zeta_{ij}|_Y=a_i a_j(q_{\rm raw}+zp)\xi|_Y\). Dies sind exakt die in Fable §6 ausgeschriebenen Bedingungen. S wird hier ausschließlich als Ausschluss eines nichtnulligen gemeinsamen Eingangs in 𝓣₀(z) und 𝓣₀(z′) gelesen; seine Gültigkeit wird nicht untersucht.

**hergeleitet (Prosa)** — Setze K = F₀(z,z′), wobei z und z′ algebraisch unabhängig über F₀ sind. Die Definition von 𝓣₀(s) verwendet für s = z und s = z′ dieselben konstanten Rohdaten. Die Umbenennung F₀(z) → F₀(z′), z ↦ z′, bildet das jeweilige lineare Gleichungssystem einschließlich seiner Liftbedingungen ineinander ab. Seine Kern-, Bild- und Projektionsdimensionen bleiben erhalten. Anschließende Skalarerweiterung nach K erhält diese Dimensionen ebenfalls. Damit haben beide erweiterten Räume in G₀ ⊗ K Dimension t₀, ohne dass man Eingaben als konstant annehmen muss. Es gilt

\[
2t_0-\dim_K\bigl(\mathcal T_0(z)_K\cap\mathcal T_0(z')_K\bigr)
=\dim_K\bigl(\mathcal T_0(z)_K+\mathcal T_0(z')_K\bigr)\le N_0.
\]

Unter S verschwindet genau der abgezogene Term. Somit 2t₀ ≤ N₀. **Urteil: trägt.** Diese Zeile ist Dimensionsarithmetik über ganzen Zahlen; sie benutzt nicht 2 ≠ 0 im Körper. Sie benutzt Charakteristik 2 nur über die vorausgesetzte Beschreibung von E₀ und S. FE und FP sind für die Zählung selbst nicht zusätzlich nötig.

### 2.2 Übergang von T₀ zu T und die zwei Fehlerkappen

**hergeleitet (Prosa)** — Die natürliche Abbildung T → E/E₀ hat Kern T ∩ E₀ = T₀. Daher t − t₀ ≤ dim(E/E₀) = a*. Es ist weder T ⊆ E₀ vorausgesetzt noch ein Fehlerbudget zweimal verbraucht. Zusammen mit 2t₀ ≤ N₀ folgt

\[
2t\le 2t_0+2a_*\le N_0+2a_*=N+a_*.
\]

**hergeleitet (Prosa)** — Schreibe r_i = rk(u_i|_E) und U_i = u_i(E). Der gemeinsame volle Fehler U: E → U₁ ⊕ U₂, h ↦ (u₁(h),u₂(h)), hat Kern E₀, also Rang a*. Daraus folgen a* ≤ r₁+r₂ und r₁+r₂ ≤ 2R, da R der maximale Richtungsrang auf E im guten generischen Rahmen ist. Damit erhält FR unter S tatsächlich 2t ≤ N + 2R. Diese Dimensionsargumente sind nicht auf Charakteristik 2 beschränkt.

**hergeleitet (Prosa)** — Kontrolle der übernommenen RET-Kappe: EE = dim(U₁+U₂), also d_I := dim(U₁∩U₂) = r₁+r₂−EE. Für eine Richtung λ ≠ 0 mit rk(u₁+λu₂) ≤ R hat die Abbildung

\[
\ker(u_1+\lambda u_2)/E_0\longrightarrow U_1\cap U_2,\qquad [h]\longmapsto u_1(h)
\]

trivialen Kern: u₁(h)=0 und die Richtungsrelation geben auch u₂(h)=0. Die Zielzugehörigkeit folgt aus u₁(h)=−λu₂(h). Rang und Dimension geben daher a*−rk(u₁+λu₂) ≤ d_I und somit a* ≤ R+r₁+r₂−EE. Eine generische Richtung kann nötigenfalls nach rein transzendenter Erweiterung gewählt werden; dabei müssen E und die beiden Fehlerkarten dieselben bleiben. Diese Kontrolle der Kappe erfordert keine neue Annahme gegenüber dem maximalen Richtungsrang, wie er in ZV §3.2 benutzt wird. Sie bleibt auch in Charakteristik 2 gültig (Minus gleich Plus).

**hergeleitet (Prosa)** — Einsetzen liefert

\[
2t\le N+a_*\le N+R+r_1+r_2-EE\le N+3R-EE.
\]

**Urteil: beide Varianten tragen, bedingt auf S.** R und EE müssen auf den vollen Fehlerkarten des selben Rahmens erhoben sein; die Ω-Ränge alleine liefern diese Argumentation nicht. Die LP-Verwertung ist nach Auftragsgrenze nicht Gegenstand dieser Gegenlesung.

### 2.3 Spezialisierung: Präzisierung der hinreichenden 0/∞-Fassung

**hergeleitet (Prosa)** — Der generische Schnitt in §2.1 ist der sichere Gegenstand. Fixiert man ein Paar Spezialwerte, muss zwischen den Grenzräumen der generischen t₀-dimensionalen Familien und den dort direkt aus den Gleichungen neu gebildeten Lösungsräumen unterschieden werden. Letztere können bei Rangabfall größer sein; bei einem Pol ist zuerst eine reguläre Beschreibung oder ein Grenzraum erforderlich. Für zwei Grenzräume der Familien gleicher Dimension t₀ ist die Schnittdimension oberhalbstetig (Rang der zusammengefügten Basismatrizen kann bei Spezialisierung nur fallen). Ein Nullschnitt eines solchen Paars genügt daher für S. Ein Nullschnitt zweier wohldefinierter Spezialfasern, welche die Grenzräume enthalten, genügt ebenfalls.

**hergeleitet (Prosa)** — Die in Fable §3.5 angegebenen Bedingungen bei 0 und ∞ sind die erwarteten zweiten Liftbedingungen, sofern die Nenner auf Ω an den betreffenden Werten nicht verschwinden. Bei ∞ ist nach Reskalierung durch z der Grenzwert zu bilden: q_z/z → p, C_i/z → B_i und D/z → B₀. Auf Y bleibt a_i konstant. Die beiden Endpunktbedingungen folgen deshalb aus den regulären Liftgleichungen in den jeweiligen Scherkoordinaten, wenn die erforderliche Nenner- und Rahmenzulässigkeit vorliegt. Für die Schnittentscheidung genügt dann die Fassung „kein gemeinsamer nichtnulliger Eingang bei 0 und ∞“.

**offen** — Die stärkere Formulierung in Fable §6, wonach diese Fassung ohne Scherparameter zu S äquivalent sei, ist für ein fest vorgegebenes Endpunktpaar nicht aus Oberhalbstetigkeit ableitbar. Selbst generisch disjunkte Familien können an einem besonderen Paar einen Schnitt haben. Für eine Äquivalenz müsste zusätzlich gezeigt werden, dass ein generisch zulässiges Paar (gegebenenfalls nach Konstantenerweiterung) durch einen zulässigen GL₂-Wechsel der Rohdaten mitsamt rechten Eingaben auf 0 und ∞ gebracht werden kann, dass G₀ und die Liftfamilien entsprechend transportiert werden und dass die Endpunktbedingungen tatsächlich die relevanten Fasern beschreiben. Dies ist in den gelesenen Teilen nicht abgesichert. Über einem endlichen F₀ wäre zudem die Existenz eines passenden F₀-rationalen Paars nicht automatisch. **Korrektur:** In §6 „Äquivalent ist …“ durch „Unter den Zusatzannahmen aus §3.5 hinreichend ist …“ ersetzen. Kein Einfluss auf die generische FR-Zeile. Ich verfolge den fehlenden Spezialtransport nicht weiter.

## 3. FE (§3.3): Schnitt mit einem zweiten H-Raum

### 3.1 Rohe Ausgabe und konstante Normalen

**übernommen (Quelle)** — Fable §1 verwendet die konstante rohe Brent-Ausgabe W_out mit

\[
W_{\rm out}(A_i p\xi)=W_{\rm out}(B_i q_{\rm raw}\xi)=e_i\otimes\xi,
\quad W_{\rm out}(A_i q_{\rm raw}\xi)=W_{\rm out}(B_i p\xi)=0.
\tag{FB}
\]

Damit ist \(W_{\rm out}(B_i q_s\xi)=e_i\otimes\xi\) an jedem endlichen Scherwert s, auch wenn dort D einzelne Nullstellen hat. Die Projektion auf die i-te linke Komponente liefert eine scherunabhängige Linksinverse Λ_q von q_s. Entsprechend liefert die A-Ausgabe eine Linksinverse von p. Für die Rechnung muss W_out die rohe konstante Ausgabe sein, nicht Γ am jeweils anderen Scherwert.

**hergeleitet (Prosa)** — Für h = q_s η ∈ H(s) mit ersten Lifts q_s ζ_i = a_i(s)h, ζ₀ = η, gilt mit n_ki = A_i B_k − A_k B_i:

\[
B_k a_i(s)h-B_i a_k(s)h=n_{ki}(h/D(s)).
\]

Auf Y verschwindet diese Zeile, weil die Rohformen dort proportional sind. Anwendung von FB liefert

\[
W_{\rm out}(n_{ki}\chi)=e_k\otimes\zeta_i-e_i\otimes\zeta_k,
\qquad \chi=(h/D(s))|_\Omega
\]

(mit Nullfortsetzung außerhalb Ω). In Charakteristik 2 wird daraus das Pluszeichen in FN. Für (k,i)=(0,i) rekonstruiert die 0-te Komponente ζ_i und die i-te Komponente η (bei ungerader Charakteristik mit Vorzeichen). Die Abbildungen von χ auf die Eingaben sind tatsächlich konstant. **Urteil: FN und die für FE benötigte Rekonstruktion tragen.**

### 3.2 Die vier Schritte von FE

**hergeleitet (Prosa)** — Sei K eine gemeinsame Erweiterung des Konstantenkörpers, s ≠ s′ in K, an beiden Werten sei der Rahmen regulär (insbesondere D auf der benötigten Domäne nicht null). Sei η ∈ 𝓔(s) ∩ 𝓗(s′). Für den generischen Zweischervergleich sind s=z und s′=z′. Die Rechnung benötigt keine zusätzliche Generizität (G1)/(G2).

**hergeleitet (Prosa)** — (1) Aus ψ_s(q_s η)=0 folgt auf Ω

\[
0=D(s)p\eta+B_0(q_{\rm raw}+sp)\eta
 = A_0 p\eta+B_0 q_{\rm raw}\eta.
\]

Hier verschwindet der doppelte Scherterm ausdrücklich wegen Charakteristik 2. Da (A₀,B₀) an jeder Ω-Stelle nicht gleichzeitig null ist, folgt koordinatenweise ein eindeutiges φ mit pη=B₀φ und q_rawη=A₀φ. Die φ-Karte ist schon über F₀ definiert (je Koordinate durch einen der beiden nichtnulligen konstanten Nenner). Es ist kein zusätzliches B₀ ≠ 0 nötig. Insbesondere q_sη/D(s) = q_s′η/D(s′) = φ auf Ω. Der Wert φ kann in K liegen und braucht nicht über F₀ rational zu sein.

**hergeleitet (Prosa)** — (2) Die ersten Lifts existieren an beiden Werten, denn E(s) ⊆ H(s), und η liegt im Eingabe-Urbild von H(s′). FN liefert an beiden Werten aus derselben Karte φ dieselbe rohe Ausgabe

\[
W_{\rm out}(n_{0i}\phi)=e_0\otimes\zeta_i(s)+e_i\otimes\eta
=e_0\otimes\zeta_i(s')+e_i\otimes\eta.
\]

Daraus folgt ζ_i(s)=ζ_i(s′)=ζ_i. Dies ist eine Gleichheit von Eingaben, nicht von bewegten Summandenraumvektoren. Der Schritt verwendet die konstante rohe Ausgabe; ein Vergleich von Γ(s) und Γ(s′) ohne Skalierungsbereinigung wäre nicht zulässig.

**hergeleitet (Prosa)** — (3) Auf Ω lauten die zwei Liftgleichungen

\[
q_{\rm raw}\zeta_i+s p\zeta_i=(A_i+sB_i)\phi,\qquad
q_{\rm raw}\zeta_i+s' p\zeta_i=(A_i+s'B_i)\phi.
\]

Subtraktion und Division durch s−s′ ≠ 0 ergeben pζ_i=B_iφ und anschließend q_rawζ_i=A_iφ. Auf Y ist a_i unabhängig vom Scherwert, also ergibt derselbe Vergleich pζ_i=a_i pη und q_rawζ_i=a_i q_rawη. Dieser Vergleich ist in jeder Charakteristik möglich; die vorherige Identifikation von φ ist hier in der Charakteristik-2-Konvention geführt.

**hergeleitet (Prosa)** — (4) Dies ist exakt das konstante lineare System für G₀ aus ZV §3.1 und RET §2.1, einschließlich beider roher Y-Bedingungen. Zur Kontrolle der Rückrichtung: Eine Lösung dieses Systems liefert q_sη∈H(s), ψ_s(q_sη)=0 und auf Ω

\[
u_i(q_s\eta)=(B_i+a_i B_0+c_iD)\phi=0.
\]

Denn c_iD=B_i+a_iB₀; das Doppelte verschwindet in Charakteristik 2. Auf Y verschwindet u_i aufgrund pζ_i=a_i pη und c_i=0. Das gesamte System ist konstant und linear in η, φ, ζ₁, ζ₂. Sein Lösungsraum und dessen Projektion auf η kommutieren mit Skalarerweiterung. Daher gehört η zu G₀ ⊗ K. Umgekehrt erfüllt jedes Element von G₀ ⊗ K dieses System und liegt in beiden E-Räumen, insbesondere auch in beiden H-Räumen.

**hergeleitet (Prosa)** — Somit gilt exakt

\[
\boxed{\mathcal E(s)\cap\mathcal H(s')=\mathcal E(s)\cap\mathcal E(s')=G_0\otimes_{F_0}K.}
\]

**Urteil: FE trägt.** Die Formulierung „ist konstant“ am Ende von Fable §3.3 bedeutet Zugehörigkeit zu einem konstant definierten Unterraum, nicht dass ein beliebiger rational bewegter Eingabevektor selbst Koeffizienten in F₀ haben muss. Die Raumdimensionen über K sind im generischen Vergleich N,n,N₀. Die beiden Folgerungen 2N−N₀≤m und N+n−N₀≤m folgen daher aus der Dimensionsformel. Für beliebige spezielle Scherwerte sind stattdessen die jeweiligen Spezialfaserdimensionen zu verwenden.

**offen** — FE allein sagt nichts über den Schnitt der beiden H-Räume außerhalb E und entscheidet S nicht. Die Bemerkung über ungerade Charakteristik in Fable §3.3 wird hier nicht als eigener Satz abgenommen: Dazu wären die konsistenten vorzeichenbehafteten Roh- und Fehlerkonventionen festzulegen. Für den verlangten Charakteristik-2-Rahmen gibt es keine solche Restlücke.

## 4. FP (§3.4): Pollemma und Gradschranke

### 4.1 Reichweite der Zusatzannahmen

**hergeleitet (Prosa)** — Die Generizitätsbehauptung in Fable ist als Aussage über die Wahl einer ersten linken Zeile richtig. Für eine generische Linearform ℓ auf den drei linken Zeilen sind ℓA und ℓB an jeder Ω-Stelle unabhängige Linearformen. Insbesondere ist ℓB nicht das Nullpolynom. Gleiche rationale Polstellen zweier Ω-Stellen würden die Polynomidentität (ℓA)(ℓB′)=(ℓA′)(ℓB) erzwingen. Weil die beiden linearen Faktoren ℓA und ℓB teilerfremd sind, muss ℓA′=λℓA und ℓB′=λℓB mit demselben konstanten λ≠0 gelten. Umgekehrt haben proportional gleiche Rohformen denselben Pol. Bei endlich vielen Stellen vermeidet eine generische Wahl alle nichtidentisch verschwindenden Gleichungen und die Nullstellen der ℓB. Dies ist genau ZV2 §2.3. Es ist kein Charakteristik-2-spezifisches Faktorisierungsargument.

**offen** — Für die Anwendung in einem schon fixierten Rahmen fehlt gegebenenfalls der Satz: Die erste linke Zeile kann innerhalb des zulässigen SC/FE-Rahmens gleichzeitig so gewählt werden, dass (G1), (G2) und alle für die weiteren Dimensionsbudgets benötigten guten Richtungsbedingungen gelten. Eine Konstantenerweiterung allein legitimiert nicht das Zusammenführen von Profildimensionen unterschiedlich gewählter Zeilen. Fable und ZV2 kennzeichnen diese Einschränkung korrekt. FP selbst wird daher nur unter (G1)/(G2) beurteilt; keine Lücke innerhalb seiner Aussage.

### 4.2 Basisfall k = 1

**hergeleitet (Prosa)** — Sei F₁ eine Konstantenerweiterung von F₀, z weiterhin eine Transzendente über F₁, η ∈ F₁[z]^m und h=q_zη∈H. Die rohen Brent-Identitäten geben die konstante Linksinverse Λ_q aus §3.1. Die eindeutige Eingabe des i-ten Lifts ist deshalb ζ_i=Λ_q(a_i h). Auf Y ist a_i konstant, auf Ω hat es höchstens einen einfachen Pol pro Koordinate. Nach (G2) liegen alle diese möglichen endlichen Pole in F₀, bei z*=A₀(ω)/B₀(ω) (Charakteristik 2). Die ζ_i haben folglich höchstens einfache endliche Pole aus dieser Menge; ein Pol bei ∞ ist für Polynomialität unerheblich.

**hergeleitet (Prosa)** — Sei Ω* die Polgruppe eines solchen z*. Mit ρ_i=Res_{z=z*} ζ_i liefert die Liftgleichung

\[
q_{z^*}\rho_i=\left[\frac{C_i(z^*)}{B_0}h(z^*)\right]_{\Omega^*},
\]

wobei die eckige Klammer Nullfortsetzung bedeutet. Da q_z selbst polynomial ist, enthält sein Residuum keinen zusätzlichen p-Term: Der lineare Faktor (z−z*)p multipliziert höchstens einen einfachen Pol und ist dann regulär. Die rohe Linksinverse von q_{z*} ist auch bei Nullstellen von D gültig. Somit ist dieser Schritt nicht von einer unerlaubten Spezialisierung der normierten Ausgabe Γ abhängig.

**hergeleitet (Prosa)** — Nach (G1) seien die Rohformen auf Ω* gleich λ_ω(Ā,B̄) mit λ_ω≠0. Dann C_i(ω,z*)=λ_ω C̄_i, wobei C̄₀=0 und mindestens eines von C̄₁,C̄₂ nicht null ist. Dies folgt aus dem Roh-Rang zwei. Aus den zwei Residuenformeln erhält Fable q_{z*}(C̄₂ρ₁−C̄₁ρ₂)=0. Die Injektivität von q_{z*} und (C̄₁,C̄₂)≠(0,0) geben ρ_i=C̄_i ρ̄ für eine Eingabe ρ̄, mit g=q_{z*}ρ̄ auf Ω* getragen.

**hergeleitet (Prosa)** — Der nächste Schritt ist gültig: Auf dem Träger von g sind C_k(z*)g=C̄_k λg und B_kg=B̄_k λg. Wegen FB gilt

\[
W_{\rm out}(C_k(z^*)q_{z^*}\bar\rho)
=z^*(e_k\otimes\bar\rho+e_k\otimes\bar\rho)=0.
\]

Hier wird Charakteristik 2 ausdrücklich benutzt. Wähle k mit C̄_k≠0. Dann W_out(λg)=0 und folglich W_out(B_jg)=0 für alle j. Andererseits ist W_out(B_jq_{z*}ρ̄)=e_j⊗ρ̄. Also ρ̄=0 und beide Residuen verschwinden. Dass λ nur auf Ω* definiert ist, schadet nicht, weil g außerhalb Ω* null ist. Auch z*=0 ist zulässig: Die Nullausgabe gilt dann unmittelbar.

**hergeleitet (Prosa)** — Kürzere Fassung des gleichen Widerspruchs (ZV2 §2.3): Für jedes Residuum einzeln ist g_i=q_{z*}ρ_i auf Ω* getragen. Die drei B-Ausgaben von g_i sind proportional zu W_out(λg_i), denn B_jg_i=B̄_jλg_i. Die drei rohen Brent-Ausgaben sind aber e_j⊗ρ_i und für ρ_i≠0 linear unabhängig. Das ist unmöglich. Daher ρ_i=0. Diese Variante braucht weder die Paarrekonstruktion von ρ̄ noch die spezielle Nullausgabe W_out(C_k q_{z*}ρ̄)=0. Innerhalb des bereits vorausgesetzten rohen Brent-Rahmens ist die Residuenobstruktion selbst charakteristikunabhängig. Nur die Form der Scherung und das Vorzeichen der Polstelle sind an die Konvention anzupassen.

**hergeleitet (Prosa)** — Da alle möglichen endlichen Pole einfach und alle Residuen null sind, sind die Lifts ζ_i polynomial. Ihre Bilder q_zζ_i=a_i h sind ebenfalls polynomial. Für jede ω∈Ω gibt es mindestens ein i∈{1,2} mit C_i(ω,z_ω)≠0, weil C₀(ω,z_ω)=0 und A(ω),B(ω) unabhängig sind. Daher sind D(ω,z) und dieses C_i(ω,z) teilerfremd. Aus der Polynomialität von C_i h_ω/D folgt D(ω,z)|h_ω. **Urteil: der vollständige Basisfall trägt.**

### 4.3 Induktionsschritt und Grad

**hergeleitet (Prosa)** — Sei k≥2 und die Aussage für k−1 verfügbar. Aus h∈J_k folgt h∈J₁ und a_i h∈J_{k−1}. Der Basisfall liefert polynomiale Eingaben ζ_i für a_i h; nun liefert der Induktionsansatz für jede Ω-Stelle D^{k−1}|(a_i h)_ω. Wähle an dieser Stelle wieder ein i mit C_i(z_ω)≠0. Dann folgt D^k|C_i h_ω und wegen der Teilerfremdheit D^k|h_ω. Alle weiteren Lifts entlang der definierenden Kette werden auf gleiche Weise durch sukzessive Anwendung des Basisfalls polynomial. Es wird nicht angenommen, dass a_i h selbst in E oder E₀ liegt.

**hergeleitet (Prosa)** — Sei h≠0 und d=deg η. Die Koordinaten von q_zη haben Grad höchstens d+1, während D(ω,z) nach (G2) Grad eins hat. Falls d<k−1, erzwingt die Teilbarkeit durch D(ω,z)^k das Verschwinden von h auf ganz Ω. Auf Y ist c_i=0, also c_i h=0 auf allen Stellen. Weil h∈H und die c-Injektivität auch über der Konstantenerweiterung gilt (Ranginvarianz), folgt h=0, ein Widerspruch. Somit d≥k−1. Der Induktions- und Gradschluss selbst ist charakteristikunabhängig; die vorausgesetzten Rahmenidentitäten und Polstellenkonventionen bleiben diejenigen des Auftrags. **Urteil: Induktion und Gradschranke tragen.**

### 4.4 Folgerungen und Abgleich mit ZV2 §2.3

**hergeleitet (Prosa)** — (a) Für k=2 fordert FP bei jedem nichtnulligen Eingang in W einen Polynomgrad mindestens eins. Also gibt es keine nichtnullige konstante Eingabe in W. Das umfasst insbesondere die Aussage in ZV2 §2.3 für konstante ξ∈G₀. Der dortige direkte Nachweis setzt q_zξ=Dφ(ξ) auf Ω voraus und untersucht a_i²q_zξ mit möglichem einfachem Pol. Hier dagegen wird zunächst für beliebige polynomiale H-Eingaben das erste Pollemma gezeigt und dann auf die ersten Lifts iteriert. Die Residuenobstruktion ist in beiden Argumenten dieselbe; FP ist die weiterreichende Form unter denselben Zusatzannahmen.

**hergeleitet (Prosa)** — (b) Sei η konstant und q_zη∈H. Aus k=1 und deg(q_zη)≤1 folgt auf Ω h_ω=D(ω,z)φ_ω mit konstantem φ_ω, also ψ(h)=0 durch Koeffizientenvergleich. Auf Ω ist a_i h=C_iφ vom Grad höchstens eins; auf Y ist es ebenfalls vom Grad höchstens eins. Die konstante Linksinverse Λ_q zeigt, dass ζ_i=ζ_i^{(0)}+zζ_i^{(1)} Grad höchstens eins hat. Der z²-Koeffizient in q_zζ_i=a_i h ist pζ_i^{(1)}=0. Die Injektivität von p erzwingt ζ_i^{(1)}=0. Die Lifts sind also konstant, und der Koeffizientenvergleich auf Ω und Y ergibt das konstante System aus §3.2, mithin η∈G₀. Die Umkehrung liefert die Beschreibung von G₀. **Urteil: genau die konstanten H-Eingaben sind G₀**, relativ zum gewählten Konstantenkörper (nach Erweiterung F₁ entsprechend G₀⊗F₁).

**hergeleitet (Prosa)** — (c) Die Rechnung bleibt gültig für F₁=F₀(z′), sofern z über F₁ transzendent bleibt. In dieser Anwendung bedeutet „konstant“ unabhängig von z, nicht unabhängig von z′. (d) Eine Mindestgradschranke für einzelne Polynomeingaben ist keine Dimensionskappe für einen rationalen Unterraum. Insbesondere kann man aus dem Fehlen konstanter Eingaben nicht auf die Disjunktheit zweier generischer Fasern schließen. Fable macht diesen Unterschied richtig. Die Hasse-Folgerungen von ZV2 §2.3 werden durch FP nicht zu einer uniformen Dimensionskappe aufgewertet.

**hergeleitet (Prosa)** — Zusammengefasst benutzen die kontrollierten Argumente Charakteristik 2 explizit bei der Plus-Konvention für FN und den Normalen, der scherunabhängigen ψ-Gleichung und der Fehlernullheit in FE, der Schreibweise der Polstelle sowie Fables Nullausgabe W_out(C_k q_z·)=0 im Residuenargument. Dagegen sind die rohen B-Ausgaben und ihre Proportionalitätsobstruktion, die Faktorisierung für (G1), die Iteration und Gradschranke sowie die Dimensionsarithmetik von FR keine spezifischen Charakteristik-2-Schritte. Damit ist die verlangte Gegenlesung im angegebenen Rahmen beendet.

## 5. Lesestand, Abgrenzung, Weitergabe

**übernommen (Quelle)** — Am festgehaltenen Commit gelesen (Dateipfade relativ zur Repo-Wurzel; Blob-SHAs als zusätzliche Identifikation):

- `erkundung/char2-allgemein/auftrag-chatgpt-gegenlesung-fable-zweiv.md` — vollständig; `de81c9a5b77dd3aebe8831d41d18956340051f92`.
- `CLAUDE.md` — vollständig; `a50ce44b9114b81d01f26ba003c4298376d18aed`.
- `erkundung/char2-allgemein/claude/fable-zweiv.md` — §§1–3 und 6 (Zeilen 21–117, 185–198); `cf74c7496345d6b89c5c98faf5da5c9c9e0f08d5`.
- `erkundung/char2-allgemein/chatgpt-zweiv.md` — §§1, 3 (Zeilen 21–38, 72–131); `5a02c9dbc5c2437ba20363ec159bbcc2be30cecc`.
- `erkundung/char2-allgemein/chatgpt-zweiv-2.md` — §2 (Zeilen 37–104); `4653227e838166ec7a63d613104bf6731e69c702`.
- `erkundung/char2-allgemein/chatgpt-diagonalkern-2.md` — einschlägige Stellen aus §2, insbesondere §2.1, zur konstanten Beschreibung; `b6e601de27077ed8a4542b0765b27a37b2eb5695`. Die RET-Kappe wurde anhand von ZV §3.2 zusätzlich direkt kontrolliert, nicht als neues Resultat eingeführt.

**offen** — Nicht bearbeitet: S selbst, FK als Ansatz zu S, FG als Ansatz zu S, δ_T-Kappen, LP-Verwertung, numerische Profile, Lean. Keine verbotenen Dateien geöffnet. Keine Rechnungen oder Programme ausgeführt. Keine Änderung im Repository. Die Übergabe erfolgt als einzelne Markdown-Datei; die Ablage durch Justus bleibt wie im Auftrag vorgesehen. Mir wurde allgemeiner Projektkontext aus früheren Sitzungen angezeigt; die obigen Urteile stützen sich ausschließlich auf die angegebenen Lesequellen und die dargestellten linearen Kontrollen, nicht auf externe Statusangaben.

**hergeleitet (Prosa)** — Empfehlung für den Orchestrator: FR in generischer Fassung und FE unverändert weiterverwenden; FP mit sichtbar mitgeführten (G1)/(G2) verwenden. In §6 nur die Äquivalenzbehauptung der festen Endpunktfassung abschwächen. Die offene Arbeit an S wird damit weder vorweggenommen noch durch eine angebliche Konsequenz von FP ersetzt.
