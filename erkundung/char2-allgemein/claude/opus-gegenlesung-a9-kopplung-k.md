Außerhalb der Stufen, ungeprüft, kein Status.

# A₉, ρ = 3: Gegenlesung von `chatgpt-a9-kopplung-k.md` (Kopplung über dasselbe k)

| Kontrollpunkt | Urteil | Korrektur oder Ergänzung |
|---|---|---|
| 1. KK1 | trägt, mit Ergänzung | Die Kontraktion ist richtig: ⟨ν_L,X^[2]⟩=n_L(X)² in Charakteristik 2, n_H(X)≠0. Bei drei aktiven H liegen beide Λ-Rahmenpaare in U. Die Paarzeilen sind bis auf Zeilenskalare Quintikauswertungen an fünf verschiedenen Punkten. Bei abhängigen Koeffizientennormalen genügt die kubische Unisolvenz. **Ergänzung:** Ist nach der Kontraktion kein H mehr aktiv oder war keiner aktiv, braucht der Schluss noch die Unabhängigkeit der Λ-Paarzeilen (RS §1.1) oder RS6. Der Text nennt das nicht. |
| 2. KK2 | trägt | Die Restriktion auf den A-Stern ist injektiv, der Kern am B-Stern hat Dimension höchstens eins. Beides folgt aus KK1. RE1 folgt aus RS1, auf Markierungen gilt F=(x+τ)/(τ+b₀). Lokaler Test: An A ist der Rang mindestens drei, wenn die Ziele nicht alle gleich sind. An B ist der Kern null bei nichtkonstanten Zielen. Daraus folgt k_X≠0. **Hinweis zur Schreibweise:** u_L für die Markierungsrichtung kollidiert mit den Paarzeilen u_L aus RS und mit dem Parameter u. |
| 3. KK3 und KK8 | trägt | dim(X_E∩V∞)≤2, also [a_H]∉E. β_H ist endlich, 0≠K₂(β_H)∈X_E∩V∞. Bei eigenem σ ist K₂(σ) dann auf P_σ,P_σ′ getragen und deshalb null. KK8: β_H∈r_A∩r_B={u}, und u ist eigener Parameter. BM1 ist richtig benutzt. Nötig ist nur je eine gemeinsame Kante an A und an B. |
| 4. KK4–KK6 | trägt, mit Präzisierung | KK4 ist die Alternative SE2 und stimmt. KK5 deckt sich mit GT §2: Bedingung „belegt“, Doppelpunkt, Nullbild am anderen Doppelpunkt. Neu und richtig ist d_σ≠0 ⟺ κ_{P_σ}≠0 am einfach belegten eigenen Block. Die Kontraktionen in KK6 bei v mit A^[2] und bei w mit B^[2] stimmen. **Präzisierung** zum letzten Satz von KK5: Die B-Geraden in S_v (Y′, Z′) haben E-Parameter u bzw. w, nicht v. KK benutzt sie nur, um die Richtung von k_B festzulegen, nie für eine Nullheit wie in KR5. Damit ist der Vorbehalt aus GT §2 eingehalten. |
| 5. KK7 | trägt | Die Fälle decken jede BM2-Belegung und jede Signatur aus D₈ ab, in allen drei Formen. Das sind „ein Zentrum voll“ (KK6, mit und ohne unbelegten eigenen Zweierblock) und „beide nicht voll“ (KK7: beide doppelt, ein Doppel an P_v oder P_w, kein Doppel). (3,6) hat immer ein volles Zentrum. Der Fall fällt ganz unter KK6, erster Absatz, und braucht keinen Satz über eine einzelne Λ-Richtung am eigenen Punkt. „Kein Doppel“ schließt mit einem und mit zwei nichtnulligen d ohne das allgemeine d=0. Gegenprobe durch Aufzählung, §6. |

**hergeleitet (Prosa)** — Gesamturteil: In KK1–KK8 finde ich keinen mathematischen Fehler. Unter den übernommenen Eingängen tragen die Schlüsse. Diese Eingänge sind SC/FE, EI, RS1–RS7, SE, TK3, TK5′, TC1–TC4 und BM1–BM3. Damit entfallen in K₂, K₃ und K₄−e(A) beide eigenen Paare {v,w} und {u,s}, jeweils für alle Belegungen, die BM2 zulässt. Neu von mir sind die Ergänzung zu KK1, der Schreibweisenhinweis zu KK2 und die Präzisierung zu KK5. Keine davon ändert ein Ergebnis. Die Aufzählung in §6 bestätigt die Fallaufteilung und die Strukturaussagen jedes Falls. Ein Regelwerk, das nur die Schlüsse aus KK benutzt, führt dabei jeden Zweig zum Widerspruch. **offen** — KK hängt an BM1–BM3, TK3 und TK5′. Ihre Gegenlesungen sind hier Eingang, nicht Gegenstand. Die Bemerkung zu (6,4,0) am Ende von KK1 habe ich nicht nachgerechnet (§1, letzter Absatz).

## 0. Lesestand, Offenlegung, Verbrauch

**übernommen (Quelle)** — Repo `Justus42/matmul-rank-n2m`, Zweig `main`, Commit `892ca12`. Gelesen habe ich nach der Leseliste des Auftrags `erkundung/char2-allgemein/claude/auftrag-opus-gegenlesung-a9-kopplung-k.md`, alle Pfade unter `erkundung/char2-allgemein/claude/`, außer `CLAUDE.md`:

| Kürzel | Datei | Umfang |
|---|---|---|
| — | `CLAUDE.md` | ganz |
| KK | `chatgpt-a9-kopplung-k.md` | ganz |
| BM | `chatgpt-a9-bc1-drei-formen.md` | ganz |
| OB | `opus-gegenlesung-a9-bc1-drei-formen.md` | §2, §4, Anhang A, dazu Kopftabelle und Gesamturteil |
| KR | `chatgpt-a9-k2-restmuster.md` | ganz |
| GT | `chatgpt-gegenlesung-a9-tk5-strich.md` | §2, dazu Kopftabelle und Gesamturteil |
| RS | `chatgpt-a9-r-hoechstens-sechs.md` | §1.1–§1.5 (RS1–RS7) |
| SE | `chatgpt-a9-sechs-drei-eins.md` | §0–§1.5 |

**hergeleitet (Prosa)** — Offenlegung: Über die Leseliste hinaus habe ich gesehen:

- die Kopftabelle und das Gesamturteil von OB und GT (je die ersten Zeilen, beim Aufsuchen der Abschnitte);
- in SE außer Notation und §1.3 auch §1.1, §1.2, §1.4 und §1.5;
- in RS beim Suchen nach den Marken einzelne Zeilen des Schlussabschnitts.

Keine Datei aus der Sperrliste ist geöffnet: kein `pruefung-*.md`, keine Übergabe, nicht `erkundung/lage-n2m.md`. Auch `PROTOKOLL.md`, `STATUS.md`, `LOG.md`, `versuche/` und `archiv/` sind nicht geöffnet. Prüfurteile oder Zwischenstände wurden mir nicht eingeblendet. Die Abschnittsangaben „SE2“, „SE3“, „SE5“ beziehen sich auf die Gleichungsmarken in SE.

**hergeleitet (Prosa)** — Verbrauch: kein Subagent, kein Fremdmodell, ein Rechenblock mit zwei Programmen. Gesamtlaufzeit gut zwei Minuten, Python 3.13 ohne Zusatzpakete. `bmcheck.py` ist unverändert aus OB Anhang A ausgeschnitten und dient als Bibliothek. Code in Anhang A, Rohausgabe in Anhang B.

## 1. Kontrollpunkt 1: KK1

**hergeleitet (Prosa)** — Kontraktion. Für jede Ω-Gerade ist die Paarzeile λ_L(a_L,b_L)⊗ν_L mit ν_L=n_L^[2]. In Charakteristik 2 gilt ⟨n^[2],X^[2]⟩=Σn_i²X_i²=(Σn_iX_i)²=n(X)². Die Kontraktion im letzten Faktor tötet also genau die Geraden durch X. Ein H meidet jeden Zweierblock, das ist Eingang aus SE, wie KK §0 sagt. Die Zentren A,B sind Zweierblöcke, also gilt n_H(X)≠0. Rechnerisch ist die Identität auf 20 000 Zufallspaaren über GF(2⁸) gegengeprobt (§6).

**hergeleitet (Prosa)** — Höchstens zwei aktive H. Die kontrahierte Relation lautet Σ_H c_Hλ_Hn_H(X)²(a_H,b_H)=0. Bei einem aktiven H folgt c_H=0, bei zweien wären die Rahmenpaare proportional. Proportionale Rahmenpaare spannen dieselbe Ebene, also wäre es dieselbe Gerade. Danach sind alle c_H null. **Ergänzung:** Dann ist c eine reine Λ-Relation, und erst die Unabhängigkeit der Λ-Paarzeilen (RS §1.1) gibt c=0, alternativ RS6. Dasselbe gilt, wenn von vornherein kein H aktiv ist. Dann ist die kontrahierte Relation leer, und der Satz „die entstandene Relation der Rahmenpaare ist unmöglich“ greift nicht. Der Schluss ist richtig, der Verweis fehlt.

**hergeleitet (Prosa)** — Drei aktive H, höchstens zwei Λ. RS6 verlangt mindestens fünf aktive Geraden, also genau fünf und beide Λ-Koeffizienten nichtnullig. Die kontrahierte Relation hat drei nichtnullige Koeffizienten bei paarweise nicht proportionalen Rahmenpaaren. Die drei H-Rahmenpaare spannen deshalb genau einen zweidimensionalen Raum U⊆F⁶. Projiziert man die volle Relation im ersten Faktor nach F⁶/U, verschwinden die H-Zeilen. Es bleibt Σ_{Λ}c_Lλ_L[(a_L,b_L)]⊗ν_L=0. Die beiden ν_L sind unabhängig: verschiedene Normalen, Frobeniusinjektivität. Also ist [(a_L,b_L)]=0 für beide. **Antwort auf die Frage des Auftrags:** Ja, beide Λ-Rahmenpaare liegen in U.

**hergeleitet (Prosa)** — Quintiklemma. Sei e₀=(a₀′,b₀′), e₁=(a₁′,b₁′) eine Basis von U. Für (a,b)=se₀+te₁ ist das Kreuzprodukt bilinear:

    a×b = s²n₀′ + st n₁′ + t²n₂′,  n₀′=a₀′×b₀′, n₁′=a₀′×b₁′+a₁′×b₀′, n₂′=a₁′×b₁′.

Die Normale n_L ist ein nichtnulliges Vielfaches davon. In Charakteristik 2 ist die Frobeniusabbildung additiv, also gilt (a×b)^[2]=s⁴N₀+s²t²N₁+t⁴N₂ mit N_j=n_j′^[2]. In der Basis e_i⊗N_j hat die Zeile die Koordinaten s⁵, s³t², st⁴, s⁴t, s²t³, t⁵. Das sind genau die sechs binären Quintikmonome, jedes einmal. Die Programmrechnung bestätigt die Identität ohne Abweichung über GF(4), GF(8) und GF(2⁸). Sind N₀,N₁,N₂ unabhängig, so sind die e_i⊗N_j unabhängig. Die Zeilen sind dann bis auf nichtnullige Skalare die Quintikauswertungen an den Punkten (s_L:t_L). Verschiedene Geraden geben verschiedene Punkte, denn gleiche Punkte gäben proportionale Rahmenpaare. Fünf Quintikauswertungen an verschiedenen Punkten sind unabhängig. Für jeden der fünf Punkte verschwindet das Produkt der Linearformen der anderen vier mal einer fünften Linearform, die den Punkt meidet, an den anderen vier, aber nicht an ihm. Die N_j sind genau dann unabhängig, wenn die n_j′ es sind, denn det(N)=det(n′)².

**hergeleitet (Prosa)** — Abhängige Koeffizientennormalen. Liegen n₀′,n₁′,n₂′ in einem Raum der Dimension höchstens zwei, so liegen alle fünf n_L darin. Dimension eins ist ausgeschlossen, sonst wären die Normalen gleich. Die fünf Normalen liegen dann auf einer dualen Geraden. Ternäre Kubiken, auf diese Gerade eingeschränkt, bilden einen Raum der Dimension vier. Die fünf Kubikauswertungen sind also abhängig, im Widerspruch zur kubischen Unisolvenz der zehn Normalen. **Antwort:** Ja, die Unisolvenz genügt für diesen Fall. Mehr braucht man nicht, denn die fünf Geraden gehören zu den zehn Ω-Geraden. Die Rechnung (§6) findet unter allen Stichproben mit abhängigen Zeilen nur Fälle mit konkurrenten Normalen. Zwei Kontrollen zeigen, dass der Test nicht leer ist. Sieben Punkte in U sind stets abhängig. Ohne Frobeniusquadrat, also mit ν=n, sind schon fünf Punkte fast immer abhängig. Dort entstehen nur vier verschiedene kubische Monome. Die Charakteristik 2 ist also wesentlich.

**hergeleitet (Prosa)** — KK1 trägt damit für jedes c∈R_Δ, unabhängig von der Außenform. Die Bemerkung zu (6,4,0), der Satz gelte dort „unmittelbar“ für höchstens drei aktive Defekte, kann ich mit der Leseliste nicht nachvollziehen. Sie braucht für jenes Tripel, dass jedes H die Zentren meidet, und eine Außengraphstruktur mit Zentren. Beides ist nur für (6,3,1) in SE hergeleitet. **offen** — „unmittelbar“ sollte dort „bei gleicher Außenstruktur“ heißen. KK nennt (6,4,0) am Ende selbst nur Kandidat.

## 2. Kontrollpunkt 2: KK2

**hergeleitet (Prosa)** — Restriktionsschranken. In allen drei Formen liegen die sechs Λ-Kanten an A oder an B: AB, drei A-Slots, zwei B-Slots. Liegt c im Kern der Restriktion auf den A-Stern (AB, A₁–A₃), so ist sein Λ-Träger in {B₁,B₂}. Das sind zwei Geraden durch B, also c=0 nach KK1. Der Kern der Restriktion auf den B-Stern (AB, B₁, B₂) hat Träger in {A₁,A₂,A₃}. Hätte er Dimension zwei, gäbe es darin ein c≠0 mit c_{A₁}=0. Dessen Träger wären zwei Geraden durch A, Widerspruch zu KK1. Also ist die A-Restriktion injektiv, und die B-Restriktion hat Rang mindestens r_Δ−1. Für den Büschelsatz („alle aktiven Λ durch ein Zentrum“) braucht man eine Relation auf höchstens zwei H. Die gibt RS (§1.2, dritter Punkt) mit h=1: Je zwei äußere Geraden tragen eine Relation. Nimmt man zwei H, ist c_E=0, also liegt sie in R_Δ. Trägt.

**hergeleitet (Prosa)** — RE1. Aus dem Rohpfad gilt Bz_L=(q_L,p_L+b₀q_L,b₀p_L) mit q_L=λa⊗ν, p_L=λb⊗ν (a₀=1). Mit RS1, Bv_L=(0,q_L,p_L), folgt B(z_L+b₀v_L)=(q_L,p_L,0) in Charakteristik 2. Für c∈R liegen Σc_Lv_L und Σc_L(z_L+b₀v_L) in ker B=Fk. Blockweise ergibt das RE1 mit d_c linear. Auf einer Markierung P=[τa+b] ist l_L(P)=1/(τ+b₀), also F=(x+τ)/(τ+b₀). Der Nenner ist nicht null, weil Blockpunkte affin sind. Am Zentrum X gilt n_H(X)z_{H,X}=s_Hk_X. Die H-Terme sind deshalb Vielfache von k_X, auch für k_X=0. z_E ist außerhalb E null. Trägt.

**hergeleitet (Prosa)** — Lokaler Test. Bei k_X=0 heißt RE1 am Zentrum: Σc′_L ℓ_L=0 und Σc′_Lτ_Lℓ_L=0. Dabei ist ℓ_L die Markierungsrichtung und c′_L ein nichtnulliges Vielfaches von c_L. An A spannen vier paarweise verschiedene Richtungen F², die erste Vektorzeile hat Rang zwei. Lägen beide Zeilen der zweiten Gleichung im Zeilenraum der ersten, gäbe es ein T∈End(F²) mit Tℓ_L=τ_Lℓ_L für alle vier L. T wäre also skalar und alle τ_L gleich. Der Rang ist deshalb mindestens drei, der lokale Lösungsraum höchstens eindimensional. Das widerspricht der Injektivität bei r_Δ≥2. An B haben drei paarweise verschiedene Richtungen eine eindimensionale Relation mit vollem Träger. Liegt auch (c′_Lτ_L) darauf, sind die τ_L gleich. Bei nichtkonstanten Zielen ist der lokale Kern also null. Dann hat der Kern der B-Restriktion Dimension r_Δ≥2, Widerspruch. **Antwort:** Ja, k_X≠0 folgt. Die Rechnung über GF(8) ist vollständig über alle Richtungs- und Zielwahlen: An A tritt Rang 2 genau bei konstanten Zielen auf, sonst Rang 3 oder 4. An B ist der Kern null genau bei nichtkonstanten Zielen. Zufallsdaten über GF(2⁸) mit Zeilenskalaren geben dasselbe.

**hergeleitet (Prosa)** — Schreibweise: KK schreibt „Σc_L u_L“ für die Markierungsrichtungen. In RS steht u_L für die Paarzeile, außerdem ist u ein Parameter. Ich empfehle ℓ_L oder η_L. Das ist kein inhaltlicher Fehler.

## 3. Kontrollpunkt 3: KK3 und KK8

**hergeleitet (Prosa)** — dim(X_E∩V∞)≤2. Sei Ẽ=ker n_E, also die Richtungsebene von E. Wähle f∈Ẽ mit e₀(f)=0 und g mit e₀(g)=1. Ein symmetrischer Tensor αg²+β(gf+fg)+γf² hat π₀-Bild αg+βf. Im Kern von π₀ liegt also nur F f². Jeder Blockvektor P²⊗g_P mit g_P⊥P^[2] wird vom Funktional ψ(S)=Σ_kS_{kk,k} annulliert, denn ψ(P²⊗g)=⟨g,P^[2]⟩. Auf f²⊗g ist ψ=⟨g,f^[2]⟩. Also gilt X_E∩V∞⊆f²⊗(f^[2])^⊥, Dimension höchstens zwei. Liegt [a_H] auf E, so gilt z_H=λa_H²⊗ν_H∈(Γ²(Ẽ)⊗F³)∩V=W_E=X_E. Dann folgt k∈X_E wegen A_n z_H=s_Hk, und D⁺⊆X_E∩V∞ wegen Blocktreue. Das widerspricht ρ=3. SE schließt dasselbe auf anderem Weg (DQ C18). **Antwort:** Ja, [a_H]∉E.

**hergeleitet (Prosa)** — β_H und Nullheit. R_H=H∩E≠[a_H] gibt einen eindeutigen endlichen β_H. h_H(β_H)=λ(β_Ha_H+b_H)²⊗ν_H liegt in W_E=X_E. A_nM=MA_n gibt 0≠K₂(β_H)∈X_E∩V∞. Sei nun β_H=σ ein eigener Parameter. Nach TK5′, Teil 1 ist M(σ) auf jedem nicht eigenen E-Block null. Diese Blöcke sind Einerblöcke mit den Wurzeln σ,σ′. K₂(σ) ist dann höchstens auf P_σ,P_σ′ getragen: K₂(σ)=P_σ²⊗g₁+P_σ′²⊗g₂. π₀ gibt P_σ⊗g₁+P_σ′⊗g₂=0. Zwei verschiedene affine Punkte sind unabhängig, also g₁=g₂=0 und K₂(σ)=0, Widerspruch. **Antwort:** Ja, das gilt für beide Paare des Auftrags, denn TK5′ ist für zwei beliebige eigene Parameter formuliert.

**hergeleitet (Prosa)** — KK8. Für R={u,s} hat eine gemeinsame A-Kante das Paar {p,a} mit p∈r_A={u,v} und a∉r_A. Also p=u und Ziel a=s. Für B gilt dasselbe, Ziel s. AB hat die Ziele w an A und v an B, und AB ist nicht gemeinsam. Für nichtkonstante Ziele genügt je eine gemeinsame Kante an A und an B. BM1 liefert sogar zwei an A und eine an B. Nach KK2 sind k_A,k_B≠0. Außerhalb E verschwindet K₂(β_H), also (β_H+u)(β_H+v)k_A=0 und (β_H+u)(β_H+w)k_B=0. Daraus folgt β_H∈{u,v}∩{u,w}={u}, da v≠w. u ist eigener Parameter, KK3 schließt das aus. Es gibt drei H, der Schluss ist also nicht leer. **Antwort:** Ja, BM1 ist richtig benutzt. Der Schluss ist kürzer, als die Frage vermuten lässt: Weder die u-Sperre noch KK4–KK7 werden gebraucht.

## 4. Kontrollpunkt 4: KK4–KK6

**hergeleitet (Prosa)** — KK4. Es gilt S_E=pr_E W von Dimension sechs und Q_E=X_E/S_E von Dimension zwei. κ ist nicht null, weil k∉W und pr_E auf V∞ injektiv ist. Ist κ_P≠0 an einem Block, so liegt P in K und wird von jedem H gemieden. RE1 an P gibt Σ_Λc_LF_{L,P}z_{L,P}=e_P(x)k_P, mit e_P=d_c+Σc_Hs_HF_{H,P}/n_H(P). Modulo S_P folgt e_P≡0. Die höchstens zwei Λ-Richtungen an P sind unabhängig, also verschwinden ihre Koeffizienten. Das gilt für jedes c∈R_Δ. Die Nullspalten folgen aus SE2. Liegt Q_E auf einem Block, oder ist κ nur an einem Block P nichtnullig und wird der andere Block Q von allen H gemieden, so ist η_H∈Fκ, also g_H=0 für alle H. Dann gilt dim R_Δ=t−0=3 nach RS (§1.2, zweiter Punkt). Der Zusatz zum gewöhnlichen Einerblock ist richtig: κ_P≠0 erzwingt P∈K. **Antwort:** Ja, Restklasse und Nullspalten tragen.

**hergeleitet (Prosa)** — KK5 gegen GT §2. Die Inklusion pr_EK₂(σ)∈D_σ+pr_ES_σ steht in GT §2 unter genau der Bedingung von KK5: Jeder eigene Zweierblock trägt eine Λ-Markierung. Eigene Einerblöcke dürfen vorkommen. Auch die Ergänzungen stehen in GT §2: Am σ-Doppelpunkt liegt D_σ in pr_ES_σ, am σ′-Doppelpunkt ist M(σ)=0. Neu in KK5 ist die Äquivalenz d_σ≠0 ⟺ κ_{P_σ}≠0 am einfach belegten eigenen Zweierblock. Begründung: z_{E,P} und ℓ bilden eine Basis, z_{E,P}∉Fℓ nach KR2. Schreibe k_P=αz_{E,P}+βℓ. Dann ist M(σ)k_P=α·h_E(σ)_P+βμℓ mit h_E(σ)_P∈D_σ∖0 und D_σ≠Fℓ. Also ist d_σ ein nichtnulliges Vielfaches von α, und κ_P=α[z_{E,P}]. Am eigenen Einerblock gilt dasselbe. Die Rückhebung K₂(σ)∈S_σ folgt aus der Injektivität von pr_E auf V∞. An A liegen höchstens zwei Geraden aus S_v, nämlich A-Ausnahmen vom Typ X oder Z (BM1). Ihre Richtungen an A sind verschieden, und M_A(v)=0, also verschwinden ihre Koeffizienten. **Antwort:** Ja, die Bildinklusion deckt sich mit GT §2.

**hergeleitet (Prosa)** — Präzisierung zu KK5, letzter Satz. GT §2 warnt vor S_β-Geraden mit E-Parameter ungleich β. In S_v liegen neben den A-Typen X, Z (E-Parameter v) auch die B-Typen Y′={w,t} mit E-Parameter u und Z′={u,t} mit E-Parameter w. KK verwendet diese B-Geraden an keiner Stelle für eine Nullheit wie in KR5. Aus K₂(v)=θw_L mit einer einzigen B-Geraden L folgt nur M_B(v)k_B=θw_{L,B}, also k_B∥L. Das braucht weder den Kern am anderen Ende noch eine Kompensation. Der Vorbehalt aus GT ist damit eingehalten. Der Satz „Eine E-Richtung mit neuem Zielparameter wird dabei nicht fälschlich als Außenkerndirektion behandelt“ sollte das ausdrücklich so sagen.

**hergeleitet (Prosa)** — KK6, erster Absatz (B voll, kein unbelegter eigener Zweierblock). Alle B-Ziele sind v, also enthält jedes B-Paar v, und S_v besteht nur aus A-Ausnahmen X, Z. Am anderen Ende eines B-Slots hat die Richtung das Eigenpolynom (x+v)(x+E-Parameter) und verschwindet bei v. Das gilt auch an C bzw. D, wo es eine gemeinsame Eigenbasis gibt. Die A-Slotrichtungen und die E-Anteile von S_v haben ν_L⊥A^[2]. Nach Kontraktion bleibt β·B+d_v n_E(A)²P_v=0. B liegt nicht auf E, also d_v=0. Mit KK5 folgt K₂(v)∈S_v, mit der Nullauswertung an A dann K₂(v)=0. Widerspruch. A voll geht symmetrisch bei w mit B^[2].

**hergeleitet (Prosa)** — KK6, zweiter Absatz (unbelegter eigener Zweierblock). Sechs transversale Punkte tragen sechs Markierungen. Ist ein eigener Zweierblock leer, muss der andere eigene Punkt doppelt belegt sein, und alle übrigen Punkte tragen genau eine Markierung. Bei B voll ist Y′ unmöglich, also ist der Doppelpunkt P_w=Y+X′ und P_v leer. Die Kontraktion bei v gibt ⟨g_B,A^[2]⟩=0. Dann liegt k_B in (B^[2])^⊥∩(A^[2])^⊥=F·ν_AB, ist also AB-Richtung oder null. X′ ist u-gesperrt, denn A ist wegen Y nicht voll. RE1 an B gibt c_G=0 für den gemeinsamen B-Slot. Die B-Restriktion hat dann Rang höchstens eins, aber r_Δ=3 verlangt Rang mindestens zwei. Bei A voll ist der Doppelpunkt P_v=X+Y′, und P_w ist leer. Es folgt k_A∈F·ν_AB oder k_A=0. Auf (AB,G₁,G₂), alle mit Ziel w, bleibt modulo F·ν_AB die eine Bedingung (x+w)·[Σc_Lα_Lz_{L,A}]=0. Die A-Restriktion hat also Rang höchstens zwei, gegen r_Δ=3. **Antwort:** Ja, die Kontraktion bei v und w in KK6 trägt.

## 5. Kontrollpunkt 5: KK7 und Vollständigkeit

**hergeleitet (Prosa)** — Beide Zentren nicht voll. Bei einem eigenen leeren Zweierblock wäre der andere Punkt doppelt, und es gäbe nur die zwei Ausnahmen dort. Bei X+Y′ ist A voll, bei Y+X′ ist B voll. Also hat dieser Fall keinen leeren eigenen Zweierblock, und KK5 gilt durchgehend. Die drei Unterfälle habe ich Schritt für Schritt nachvollzogen:

- **Beide doppelt.** S_v=⟨w_X,w_{Y′}⟩ und S_w=⟨w_Y,w_{X′}⟩. Die Nullauswertung an A bzw. B gibt k_B∥Y′ und k_A∥Y. Mit der u-Sperre und RE1 folgt c_AB=0, dann c_G=0. Eine Relation auf zwei H hätte höchstens vier aktive Geraden, gegen RS6.
- **Ein Doppel an P_v** (X+Y′). Die dritte Ausnahme ist die A-Ausnahme Y oder Z an P_w. P_w ist ein Zweierblock, genau ein gewöhnlicher transversaler Punkt Q ist leer, und S_w besteht nur aus der dritten Ausnahme.
  - Bei d_w≠0 sperrt KK4 die dritte Ausnahme, die u-Sperre sperrt X. Am A-Stern bleiben AB und G mit gleichem Ziel w und eine Quotientenzeile, also Rang höchstens eins bei r_Δ≥2.
  - Bei d_w=0 ist k_A parallel zur dritten Ausnahme. κ ist nur an Q nichtnullig, P_w wird gemieden, also r_Δ=3. Am A-Stern bleiben drei Koeffizienten mit einer Zeile, Rang höchstens zwei.
- **Ein Doppel an P_w.** Symmetrisch. Bei d_v≠0 liegt jede reine Relation auf dem A-Stern, das verbietet der Büschelsatz aus KK2. Bei d_v=0 folgt k_B∥E_B und c_AB=0, die B-Restriktion hat Rang höchstens eins bei r_Δ=3.

**hergeleitet (Prosa)** — Kein Doppel. Es gibt genau zwei Ausnahmen E_A∈{Y,Z} und E_B∈{Y′,Z′} an den beiden eigenen Zweierblöcken. Alle gewöhnlichen Punkte sind belegt. Der Spanntest bei v kontrahiert mit A^[2]. Die B-Slots mit Ziel v verschwinden bei v. Übrig bleiben B, das andere Ende von E_B und der E-Punkt Q_B von E_B, alle auf der Geraden E_B, dazu d_v n_E(A)²P_v. P_v liegt genau dann auf E_B, wenn P_v=Q_B ist. Sonst folgt d_v=0. Das ist ein Spanntest an einer einzigen Geraden, nicht der allgemeine Schluss d=0 aus KR4. Die Fälle:

- **beide d null:** κ=0, also k∈W, gegen RS2;
- **genau ein d nichtnullig:** κ sitzt nur an einem eigenen Zweierblock, der andere wird gemieden, also r_Δ=3. Die gesperrte Ausnahme lässt am A-Stern drei Koeffizienten mit einer Zeile (Rang ≤2<3) bzw. am B-Stern zwei mit einer Zeile (Rang ≤1<2);
- **beide d nichtnullig:** SE3 gibt alle g_H≠0, also r_Δ=2. Beide Ausnahmen sind gesperrt, am B-Stern bleibt Rang höchstens eins. Ein nichtnulliges c im Kern trägt nur auf den beiden gemeinsamen A-Slots, das verbietet KK1.

**Antwort:** Ja, beide Unterfälle schließen ohne das allgemeine d=0 aus KR4.

**hergeleitet (Prosa)** — (3,6). m(σ′)=6 heißt, dass alle sechs Kanten σ′ enthalten. Bei σ′=w sind alle A-Slots G oder X mit Ziel w, also ist A voll. Bei σ′=v ist ebenso B voll. (3,6) fällt deshalb nie unter KK7. Die Einzelausnahme X={u,w} an P_w (bei σ′=w) hat das Eigenpolynom (x+u)(x+w) auf E. M(w) annulliert sie also, und sie liegt nicht in S_w. In KK6 bei w ist S_w leer, denn A ist voll und Y′ enthält w. Die Kontraktion gibt d_w=0, also K₂(w)=0. Der Fall braucht keinen Satz über eine einzelne Λ-Richtung am eigenen Punkt. Der Hinweis aus OB §2 betrifft also eine Lage, die KK ohne Zusatzannahme abdeckt. Dasselbe gilt für die nicht natürliche Zuordnung in „kein Doppel“: Y an P_v oder Y′ an P_w enthält den eigenen Parameter. Dort geben beide Spanntests d=0. **Antwort:** Ja, die Belegungsfälle decken BM2 und D₈ ab, auch (3,6).

## 6. Rechenblock

**gerechnet (Programm)** — `kk1.py`, KK1 und KK2 über GF(2^m), m=2,3,8:

- **Quintiklemma.** Zufälliges zweidimensionales U, fünf verschiedene Rahmenpunkte mit paarweise verschiedenen Normalen. Bei GF(4) sind die Zeilen in 129 809 gültigen Stichproben unabhängig. Bei GF(8) sind sie in 84 677 Stichproben unabhängig, in 13 577 abhängig, und alle abhängigen haben konkurrente Normalen. Bei GF(2⁸) sind es 19 917 unabhängige und 83 abhängige Stichproben, alle konkurrent. Kein Fall „abhängig, nicht konkurrent“.
- **Kontrollen.** Sieben Punkte sind stets abhängig, meist ohne Konkurrenz. Ohne Frobeniusquadrat (ν=n) sind fünf Punkte fast immer abhängig ohne Konkurrenz. Der Test erkennt Abhängigkeit also, und das Quadrat ist der tragende Schritt.
- **Monomidentität und Kontraktionsidentität.** Je 20 000 Proben ohne Abweichung.
- **Lokaler Test KK2 über GF(8), vollständig.**
  - An A mit vier verschiedenen Richtungen: Rang 2 genau bei konstanten Zielen, sonst Rang 3 (63 504) oder 4 (451 584).
  - An B mit drei Richtungen: Kern 1 genau bei konstanten Zielen, sonst 0.
  - Über GF(2⁸) mit Zeilenskalaren wie erwartet.

**gerechnet (Programm)** — `kk7.py`, Abdeckung von KK6/KK7. Grundlage ist die Aufzählung der kanonischen TC1-Slotverteilungen aus OB Anhang A mit den häufigen Werten genau {v,w}, das sind 1552 Verteilungen. Für jede Form, jede Wahl der eigenen Blöcke (P_v,P_w je Einer- oder Zweierblock) und jede E-Belegung der sechs Λ-Geraden nach TK5′(2),(3) und BM2 wird gerechnet. Gemeinsame Geraden dürfen dabei allein an einem eigenen Zweierblock oder an einem gewöhnlichen Einerblock sitzen.

1. Der Fall nach KK wird bestimmt, und die Strukturaussagen des Falls werden kontrolliert: welche Ausnahmen, welcher Doppelpunkt, S_v, S_w, Zahl der leeren gewöhnlichen Punkte.
2. Ein abstraktes Regelwerk läuft über alle Zweige d_σ=0/≠0 und alle Lagen von κ. Es benutzt nur die Schlüsse aus KK: u-Sperre, KK4-Sperre, Spanntest, Rückhebung, Sternschranken aus KK2, KK1 und RS6.

| Fall | Bedingung | Signaturen | Konfigurationen K₂ / K₃ / K₄−e(A) |
|---|---|---|---|
| KK6a | ein Zentrum voll, kein leerer eigener Zweierblock | alle acht aus D₈ | 555 / 527 / 499 |
| KK6b | ein Zentrum voll, ein eigener Zweierblock leer | (4,6) | 12 / 10 / 8 |
| KK7a | beide nicht voll, beide doppelt | (4,4) | 24 / 16 / 12 |
| KK7b, Doppel an P_v | beide nicht voll | (3,5), (4,5) | 48 / 40 / 32 |
| KK7b, Doppel an P_w | beide nicht voll | (3,5), (4,5) | 24 / 20 / 16 |
| KK7c | beide nicht voll, kein Doppel | (4,4), (4,5), (5,5) | 96 / 96 / 96 |

Ergebnis:

- Keine Strukturaussage schlägt fehl.
- (3,6) liegt in allen Formen nur in KK6a (54 / 45 / 36).
- Das Regelwerk führt in allen drei Formen jeden Zweig jeder Konfiguration zum Widerspruch.
- Gegenprobe: Lässt man eine Regel weg, bleiben Zweige übrig. Ohne u-Sperre sind es 108 / 86 / 68 Konfigurationen, ohne KK4-Sperre 72 / 66 / 60, ohne Spanntest 77 / 74 / 71, ohne KK1 und Büschelsatz 96 / 84 / 76. Jede der vier Regeln wird also gebraucht, und das Regelwerk ist nicht leer.

**hergeleitet (Prosa)** — Reichweite der Rechnung. Sie ist kombinatorisch. Die algebraischen Schritte sind als Regeln kodiert, nicht nachgerechnet, und die Regeln sind gröber als KK: Statt einzelne Koeffizienten weiterzureichen, benutzt das Regelwerk nur obere Rangschranken der Sternrestriktionen. In KK7a schließt es deshalb über KK1 statt über RS6, was den Fall ebenfalls erledigt. Ob die Belegungen geometrisch realisierbar sind, wird nicht untersucht. Sie sind eine Obermenge der wirklichen Lagen.

## 7. Bilanz

**hergeleitet (Prosa)** — Alle acht Schritte KK1–KK8 tragen im übernommenen Rahmen:

- **KK1:** Es fehlt nur ein Verweis auf die Λ-Unabhängigkeit für den Fall ohne aktiven H.
- **KK2:** Die Schreibweise u_L sollte geändert werden.
- **KK5:** Der letzte Satz sollte sagen, dass die B-Geraden in S_v nur die Richtung von k_B festlegen.

Die Fallaufteilung ist vollständig, (3,6) eingeschlossen. KK8 schließt das Paar {u,s} mit KK2 und KK3 allein.

**offen** — Der Schluss bleibt konditional auf die Eingänge, insbesondere auf BM1–BM3, TK3, TK5′ und RS6. Ich setze die zugehörigen Gegenlesungen voraus, ohne sie nachzuvollziehen. Die Einmarkierungsfälle und (6,4,0) liegen außerhalb dieser Gegenlesung.

## Anhang A: Code

**gerechnet (Programm)** — Python 3.13, keine Zusatzpakete. `bmcheck.py` ist unverändert aus `opus-gegenlesung-a9-bc1-drei-formen.md`, Anhang A, ausgeschnitten (SHA-256 beginnt mit `b29c1992`) und liegt im selben Verzeichnis. Aufruf: `python3 kk1.py out_kk1.txt` und `python3 kk7.py`.

### `kk1.py`

```python
#!/usr/bin/env python3
"""KK1 quintic lemma and KK2 local coefficient test on random and
exhaustive data over GF(2^m) (characteristic 2).

Lemma (KK1): five frame pairs (a_L,b_L) in a 2-dim subspace U of F^6,
with pairwise distinct normals n_L = a_L x b_L, give pair rows
(a_L,b_L) (x) n_L^[2] in F^18 that are linearly independent, unless the
five normals lie in a 2-dim subspace (dual line).
"""
import itertools, random, sys


class GF:
    def __init__(self, m, poly):
        self.q = 1 << m
        self.exp = [0] * (2 * self.q)
        self.log = [0] * self.q
        x = 1
        for i in range(self.q - 1):
            self.exp[i] = x
            self.log[x] = i
            x <<= 1
            if x & self.q:
                x ^= poly
        for i in range(self.q - 1, 2 * self.q):
            self.exp[i] = self.exp[i - (self.q - 1)]

    def mul(self, a, b):
        if a == 0 or b == 0:
            return 0
        return self.exp[self.log[a] + self.log[b]]

    def inv(self, a):
        return self.exp[(self.q - 1) - self.log[a]]

    def pw(self, a, k):
        r = 1
        for _ in range(k):
            r = self.mul(r, a)
        return r

    def rank(self, rows):
        m = [list(r) for r in rows if any(r)]
        if not m:
            return 0
        rk, ncol = 0, len(m[0])
        for c in range(ncol):
            piv = next((i for i in range(rk, len(m)) if m[i][c]), None)
            if piv is None:
                continue
            m[rk], m[piv] = m[piv], m[rk]
            iv = self.inv(m[rk][c])
            m[rk] = [self.mul(iv, e) for e in m[rk]]
            for i in range(len(m)):
                if i != rk and m[i][c]:
                    f = m[i][c]
                    m[i] = [e ^ self.mul(f, p) for e, p in zip(m[i], m[rk])]
            rk += 1
        return rk


FIELDS = {2: GF(2, 0b111), 3: GF(3, 0b1011), 8: GF(8, 0x11D)}


def cross(F, a, b):
    # characteristic 2: no signs
    return [F.mul(a[1], b[2]) ^ F.mul(a[2], b[1]),
            F.mul(a[2], b[0]) ^ F.mul(a[0], b[2]),
            F.mul(a[0], b[1]) ^ F.mul(a[1], b[0])]


def sq(F, v):
    return [F.mul(x, x) for x in v]


def lin(F, s, x, t, y):
    return [F.mul(s, p) ^ F.mul(t, q) for p, q in zip(x, y)]


def tensor(F, x, y):
    return [F.mul(p, q) for p in x for q in y]


def proj_points(F):
    return [(1, t) for t in range(F.q)] + [(0, 1)]


def normal_class(F, n):
    # canonical projective representative
    i = next(k for k in range(3) if n[k])
    iv = F.inv(n[i])
    return tuple(F.mul(iv, x) for x in n)


def lemma_trial(F, rnd, npts, frob=True):
    """Random U; returns (status, info). status in
    'skip' | 'indep' | 'dep_concurrent' | 'dep_NOT_concurrent'."""
    a0, b0, a1, b1 = ([rnd.randrange(F.q) for _ in range(3)] for _ in range(4))
    e0, e1 = a0 + b0, a1 + b1
    if F.rank([e0, e1]) < 2:
        return 'skip', None
    pts = []
    seen = set()
    for (s, t) in proj_points(F):
        a, b = lin(F, s, a0, t, a1), lin(F, s, b0, t, b1)
        n = cross(F, a, b)
        if not any(n):
            continue                  # a,b dependent: not a line
        c = normal_class(F, n)
        if c in seen:
            continue                  # same line twice: excluded by hypothesis
        seen.add(c)
        pts.append((s, t, a, b, n))
    if len(pts) < npts:
        return 'skip', None
    pts = rnd.sample(pts, npts)
    rows = [tensor(F, a + b, sq(F, n) if frob else n) for (_, _, a, b, n) in pts]
    rk = F.rank(rows)
    if rk == npts:
        return 'indep', None
    nrk = F.rank([n for (*_, n) in pts])
    return ('dep_concurrent' if nrk <= 2 else 'dep_NOT_concurrent'), rk


def monomial_identity(F, rnd, trials):
    """Check row == (s e0 + t e1) (x) (s^4 N0 + s^2 t^2 N1 + t^4 N2)
    with N_j = (n_j')^[2], n0'=a0xb0, n1'=a0xb1+a1xb0, n2'=a1xb1."""
    bad = 0
    for _ in range(trials):
        a0, b0, a1, b1 = ([rnd.randrange(F.q) for _ in range(3)] for _ in range(4))
        n0 = cross(F, a0, b0)
        n1 = [x ^ y for x, y in zip(cross(F, a0, b1), cross(F, a1, b0))]
        n2 = cross(F, a1, b1)
        N = [sq(F, n0), sq(F, n1), sq(F, n2)]
        s, t = rnd.randrange(F.q), rnd.randrange(F.q)
        a, b = lin(F, s, a0, t, a1), lin(F, s, b0, t, b1)
        row = tensor(F, a + b, sq(F, cross(F, a, b)))
        coef = [F.pw(s, 4), F.mul(F.pw(s, 2), F.pw(t, 2)), F.pw(t, 4)]
        nu = [0, 0, 0]
        for c, Nj in zip(coef, N):
            nu = [x ^ F.mul(c, y) for x, y in zip(nu, Nj)]
        pred = tensor(F, lin(F, s, a0 + b0, t, a1 + b1), nu)
        bad += (row != pred)
    return bad


def local_test_A(F, dirs, taus):
    # rows of the local coefficient test at a degree-4 centre, k_X = 0
    # unknowns c_L (4); equations sum c_L d_L = 0, sum c_L tau_L d_L = 0
    rows = []
    for coord in range(2):
        rows.append([d[coord] for d in dirs])
        rows.append([F.mul(tau, d[coord]) for d, tau in zip(dirs, taus)])
    return F.rank(rows)


def main():
    rnd = random.Random(20261210)
    out = []

    def say(*a):
        s = ' '.join(str(x) for x in a)
        out.append(s)
        print(s)

    say('== KK1 quintic lemma: five frame pairs in a 2-dim U')
    for m, trials in ((2, 200000), (3, 100000), (8, 20000)):
        F = FIELDS[m]
        cnt = {}
        for _ in range(trials):
            st, _ = lemma_trial(F, rnd, 5)
            cnt[st] = cnt.get(st, 0) + 1
        say(f'GF(2^{m}), {trials} trials:', dict(sorted(cnt.items())))
    say('== control 1: seven points in U (GF(2^3)) must be dependent')
    F = FIELDS[3]
    cnt = {}
    for _ in range(20000):
        st, _ = lemma_trial(F, rnd, 7)
        cnt[st] = cnt.get(st, 0) + 1
    say('GF(2^3), 7 points:', dict(sorted(cnt.items())))
    say('== control 2: without Frobenius square (nu = n instead of n^[2])')
    for m in (3, 8):
        F = FIELDS[m]
        cnt = {}
        for _ in range(20000):
            st, _ = lemma_trial(F, rnd, 5, frob=False)
            cnt[st] = cnt.get(st, 0) + 1
        say(f'GF(2^{m}), 5 points, nu=n:', dict(sorted(cnt.items())))
    say('== monomial identity (six binary quintic monomials)')
    for m in (2, 3, 8):
        say(f'GF(2^{m}): mismatches in 20000 trials:', monomial_identity(FIELDS[m], rnd, 20000))
    say('== contraction identity <n^[2], X^[2]> = n(X)^2')
    F = FIELDS[8]
    bad = 0
    for _ in range(20000):
        n = [rnd.randrange(256) for _ in range(3)]
        X = [rnd.randrange(256) for _ in range(3)]
        lhs = 0
        for p, q in zip(sq(F, n), sq(F, X)):
            lhs ^= F.mul(p, q)
        nx = 0
        for p, q in zip(n, X):
            nx ^= F.mul(p, q)
        bad += lhs != F.mul(nx, nx)
    say('mismatches:', bad)

    say('== KK2 local test at A (four distinct directions), exhaustive GF(2^3)')
    F = FIELDS[3]
    P1 = proj_points(F)
    hist = {}
    for dset in itertools.combinations(P1, 4):
        for taus in itertools.product(range(F.q), repeat=4):
            const = len(set(taus)) == 1
            r = local_test_A(F, dset, taus)
            hist[(const, r)] = hist.get((const, r), 0) + 1
    say('(targets constant?, rank) ->', dict(sorted(hist.items())))
    say('== KK2 local test at B (three distinct directions), exhaustive GF(2^3)')
    hist = {}
    for dset in itertools.combinations(P1, 3):
        for taus in itertools.product(range(F.q), repeat=3):
            const = len(set(taus)) == 1
            rows = []
            for coord in range(2):
                rows.append([d[coord] for d in dset])
                rows.append([F.mul(tau, d[coord]) for d, tau in zip(dset, taus)])
            kern = 3 - F.rank(rows)
            hist[(const, kern)] = hist.get((const, kern), 0) + 1
    say('(targets constant?, kernel dim) ->', dict(sorted(hist.items())))
    say('== KK2 local test, random GF(2^8), with random nonzero row scalars')
    F = FIELDS[8]
    hist = {}
    for _ in range(20000):
        dirs = rnd.sample(proj_points(F), 4)
        lam = [rnd.randrange(1, 256) for _ in range(4)]
        dirs = [(F.mul(l, d[0]), F.mul(l, d[1])) for l, d in zip(lam, dirs)]
        if rnd.random() < 0.2:
            taus = [rnd.randrange(256)] * 4
        else:
            taus = [rnd.randrange(256) for _ in range(4)]
        const = len(set(taus)) == 1
        r = local_test_A(F, dirs, taus)
        hist[(const, r)] = hist.get((const, r), 0) + 1
    say('A: (targets constant?, rank) ->', dict(sorted(hist.items())))
    if len(sys.argv) > 1:
        with open(sys.argv[1], 'w') as fh:
            fh.write('\n'.join(out) + '\n')


if __name__ == '__main__':
    main()
```

### `kk7.py`

```python
#!/usr/bin/env python3
"""Coverage of the case split KK6/KK7 (pair R={v,w}) in
chatgpt-a9-kopplung-k.md, on top of the slot enumeration of bmcheck.py
(opus-gegenlesung-a9-bc1-drei-formen.md, Anhang A).

For every canonical TC1 slot distribution with frequent values exactly
{v,w}, every form, every choice of own E blocks (P_v, P_w one- or
two-dimensional) and every E placement of the six Lambda lines allowed by
TK5'(2),(3)/BM2 (common lines may sit alone on an own two-block or on a
non-own one-block), the script
  1. assigns the case of the file (KK6a, KK6b, KK7a, KK7b, KK7c) and checks
     the structural claims stated for that case;
  2. runs an abstract rule engine that uses only the rules KK1-KK7 state
     (u-lock, KK4 lock, contraction span test, lift, star restriction
     bounds, RS6) over all branches d_sigma = 0 / != 0 and all kappa
     supports, and reports any branch without contradiction.
Combinatorics only; the algebraic steps themselves are the prose."""
import itertools, sys
sys.path.insert(0, '.')
import bmcheck as M

EDGES = M.EDGES
ASTAR = ['AB', 'A1', 'A2', 'A3']
BSTAR = ['AB', 'B1', 'B2']
ASLOT = ['A1', 'A2', 'A3']
BSLOT = ['B1', 'B2']


def slot_type(P, e):
    if e == 'AB':
        return 'AB'
    if e in ASLOT:
        p, a = P[e]['Y'], P[e]['A']
        return {('v', True): 'G', ('u', True): 'X', ('v', False): 'Y', ('u', False): 'Z'}[(p, a == 'w')]
    q, b = P[e]['Y'], P[e]['B']
    return {('w', True): "G'", ('u', True): "X'", ('w', False): "Y'", ('u', False): "Z'"}[(q, b == 'v')]


def target(P, e, X):
    return P[e][X]


def placements(form, P, dv, dw):
    """All maps line -> 'Pv' | 'Pw' | 'O' (non-own one-block)."""
    R = frozenset({'v', 'w'})
    cap = {'Pv': 2 if dv == 2 else 0, 'Pw': 2 if dw == 2 else 0}
    n1 = 8 - dv - dw
    res = []
    for locs in itertools.product(['Pv', 'Pw', 'O'], repeat=6):
        a = dict(zip(EDGES, locs))
        ok = True
        for e in EDGES:
            if M.outer_pair(P, e) != R and a[e] == 'O':
                ok = False; break           # TK5'(2): exception on an own point
        if not ok:
            continue
        if sum(1 for e in EDGES if a[e] == 'O') > n1:
            continue
        for s, sig, oth in (('Pv', 'v', 'w'), ('Pw', 'w', 'v')):
            grp = [e for e in EDGES if a[e] == s]
            if len(grp) > cap[s]:
                ok = False; break
            if len(grp) == 2:
                p1, p2 = M.outer_pair(P, grp[0]), M.outer_pair(P, grp[1])
                if p1 == R or p2 == R:
                    ok = False; break       # common line not in a double group
                if p1 == p2 or not (oth in p1 and oth in p2) or sig in p1 or sig in p2:
                    ok = False; break       # TK5'(3)
                if M.outer_nodes(form, grp[0]) & M.outer_nodes(form, grp[1]):
                    ok = False; break       # lines through a common outer node
        if ok:
            res.append(a)
    return res


def analyse(form, P, dv, dw, a):
    R = frozenset({'v', 'w'})
    exc = [e for e in EDGES if M.outer_pair(P, e) != R]
    T = {e: slot_type(P, e) for e in EDGES}
    fullA = all(target(P, e, 'A') == 'w' for e in ASTAR)
    fullB = all(target(P, e, 'B') == 'v' for e in BSTAR)
    occ = {s: [e for e in EDGES if a[e] == s] for s in ('Pv', 'Pw')}
    dims = {'Pv': dv, 'Pw': dw}
    unocc = [s for s in ('Pv', 'Pw') if dims[s] == 2 and not occ[s]]
    double = [s for s in ('Pv', 'Pw') if len(occ[s]) == 2]
    n1 = 8 - dv - dw
    free_O = n1 - sum(1 for e in EDGES if a[e] == 'O')
    Sv = [e for e in EDGES if 'v' not in M.outer_pair(P, e)]
    Sw = [e for e in EDGES if 'w' not in M.outer_pair(P, e)]
    claims = []

    def claim(cond, text):
        if not cond:
            claims.append(text)

    # ---- case assignment and structural claims of the file
    if fullA or fullB:
        if not unocc:
            case = 'KK6a'
            if fullB:
                claim(all(e in ASLOT for e in Sv), 'B full: S_v only A-slots')
                claim(all(T[e] in ('X', 'Z') for e in Sv), 'B full: S_v only X/Z')
                claim(len(occ['Pv']) < 2, 'B full: P_v not double')
            if fullA:
                claim(all(e in BSLOT for e in Sw), 'A full: S_w only B-slots')
                claim(len(occ['Pw']) < 2, 'A full: P_w not double')
        else:
            case = 'KK6b'
            claim(fullA != fullB, 'unoccupied: exactly one centre full')
            claim(len(unocc) == 1, 'one unoccupied own two-block')
            if fullB:
                claim(unocc == ['Pv'], 'B full: P_v unoccupied')
                claim(sorted(T[e] for e in occ['Pw']) == ["X'", 'Y'], 'B full: P_w = Y+X\'')
                claim(sorted(T[e] for e in exc) == ["X'", 'Y'], 'B full: exactly Y, X\'')
            if fullA:
                claim(unocc == ['Pw'], 'A full: P_w unoccupied')
                claim(sorted(T[e] for e in occ['Pv']) == ['X', "Y'"], 'A full: P_v = X+Y\'')
                claim(sorted(T[e] for e in exc) == ['X', "Y'"], 'A full: exactly X, Y\'')
    else:
        claim(not unocc, 'both non-full: no unoccupied own two-block')
        if len(double) == 2:
            case = 'KK7a'
            claim(sorted(T[e] for e in exc) == ['X', "X'", 'Y', "Y'"], 'both double: X,Y,X\',Y\'')
            claim(sorted(T[e] for e in Sv) == ['X', "Y'"], 'S_v = X,Y\'')
            claim(sorted(T[e] for e in Sw) == ["X'", 'Y'], 'S_w = Y,X\'')
        elif len(double) == 1:
            s = double[0]
            o = 'Pw' if s == 'Pv' else 'Pv'
            case = 'KK7b-' + s
            claim(dims[o] == 2, 'other own point is a two-block')
            claim(len(occ[o]) == 1 and occ[o][0] in exc, 'other own point: one exception')
            claim(len(exc) == 3, 'three exceptions')
            claim(free_O == 1, 'exactly one unoccupied ordinary transversal point Q')
            if s == 'Pv':
                claim(sorted(T[e] for e in occ['Pv']) == ['X', "Y'"], 'P_v = X+Y\'')
                claim(T[occ['Pw'][0]] in ('Y', 'Z'), 'extra exception A-Y/Z at P_w')
                claim(Sw == occ['Pw'], 'S_w = extra A exception')
                claim(set(T[e] for e in Sv) <= {'X', "Y'", 'Z'}, 'S_v in X,Y\',Z')
            else:
                claim(sorted(T[e] for e in occ['Pw']) == ["X'", 'Y'], 'P_w = Y+X\'')
                claim(T[occ['Pv'][0]] in ("Y'", "Z'"), 'extra exception B-Y\'/Z\' at P_v')
                claim(Sv == occ['Pv'], 'S_v = extra B exception')
        else:
            case = 'KK7c'
            claim(len(exc) == 2, 'two exceptions')
            claim([T[e] for e in exc if e in ASLOT] in (['Y'], ['Z'])
                  and [T[e] for e in exc if e in BSLOT] in (["Y'"], ["Z'"]),
                  'exceptions: one A-Y/Z and one B-Y\'/Z\'')
            claim(dv == 2 and dw == 2 and len(occ['Pv']) == 1 and len(occ['Pw']) == 1,
                  'both own points single two-blocks')
            claim(free_O == 0, 'all ordinary transversal points occupied')
    return case, claims, dict(fullA=fullA, fullB=fullB, occ=occ, dims=dims, unocc=unocc,
                              double=double, free_O=free_O, Sv=Sv, Sw=Sw, T=T, exc=exc)


def engine(form, P, a, info, use=frozenset({'ulock', 'kk4', 'contract', 'lift', 'star', 'kk1', 'rs6'})):
    """Return list of surviving branches (empty = every branch contradicts)."""
    T, occ, dims = info['T'], info['occ'], info['dims']
    fullA, fullB = info['fullA'], info['fullB']
    own_single = [s for s in ('Pv', 'Pw') if s not in info['double'] and s not in info['unocc']]
    survivors = []
    nO = info['free_O']
    for dbits in itertools.product([0, 1], repeat=len(own_single)):
        d = dict(zip(own_single, dbits))
        for kO in range(0, min(2, nO) + 1):        # number of unoccupied ordinary points with kappa != 0
            if info['unocc']:
                if any(d.values()) or kO:
                    continue                        # Q_E sits entirely on the unoccupied block
                r = 3
            else:
                qblocks = len(own_single) + nO
                assert qblocks == 2, (qblocks, own_single, nO)
                nz = sum(d.values()) + kO
                if nz == 0:
                    continue                        # kappa != 0 (k not in W)
                if nz == 2:
                    r = 2                           # SE3: all g_H != 0
                else:
                    others = [s for s in own_single if not d[s]]
                    # the other Q-block has kappa 0; r=3 iff it is avoided by all H
                    if others and dims[others[0]] == 2:
                        r = 3
                    else:
                        r = 2                       # lower bound only
            zero = set()
            kdir = {'A': None, 'B': None}
            contra = []
            ok_branch = True
            # contraction span test (KK6/KK7): needs the image inclusion KK5
            if not info['unocc'] and 'contract' in use:
                for s, sig, Xc, oslots, oX in (('Pv', 'v', 'A', BSLOT, 'B'), ('Pw', 'w', 'B', ASLOT, 'A')):
                    if s not in d:
                        continue
                    contrib = [e for e in oslots if target(P, e, oX) != sig]
                    forced0 = (len(contrib) == 0) or (len(contrib) == 1 and a[contrib[0]] != s)
                    if forced0 and d[s]:
                        ok_branch = False
            if not ok_branch:
                continue
            # u-lock
            if (not fullA or not fullB) and 'ulock' in use:
                zero |= {e for e in EDGES if T[e] in ('X', 'Z', "X'", "Z'")}
            # KK4 lock
            if 'kk4' in use:
                for s in own_single:
                    if d[s] and dims[s] == 2:
                        zero |= set(occ[s])
            # lift (KK5) at v and w
            if not info['unocc'] and 'lift' in use:
                for s, sig, Sx, dieX, keepX in (('Pv', 'v', info['Sv'], 'A', 'B'),
                                                 ('Pw', 'w', info['Sw'], 'B', 'A')):
                    if s in d and d[s]:
                        continue
                    die = [e for e in Sx if dieX in M.FORMS[form][e]]
                    assert len(die) <= 2
                    keep = [e for e in Sx if e not in die]
                    if not keep:
                        contra.append(f'K2({sig})=0')
                    elif len(keep) == 1 and keepX in M.FORMS[form][keep[0]]:
                        kdir[keepX] = keep[0]
            # unoccupied own two-block: contraction gives k on AB or zero
            if info['unocc'] and 'contract' in use:
                if fullB and info['unocc'] == ['Pv']:
                    kdir['B'] = 'AB'
                if fullA and info['unocc'] == ['Pw']:
                    kdir['A'] = 'AB'
            # star restriction bounds (KK2)
            def star_ub(Xc, star):
                N = [e for e in star if e not in zero]
                L = kdir[Xc]
                if L is not None:
                    c = 1 if [e for e in N if e != L] else 0
                else:
                    c = 1 if len(N) >= 2 else 0
                return len(N) - c, N
            if 'star' in use:
                ubA, NA = star_ub('A', ASTAR)
                ubB, NB = star_ub('B', BSTAR)
                if ubA < r:
                    contra.append(f'A-star rank<={ubA}<r={r}')
                if ubB < r - 1:
                    contra.append(f'B-star rank<={ubB}<r-1={r-1}')
                if 'kk1' in use and ubB < r:
                    rest = [e for e in ASLOT if e not in zero]
                    if len(rest) <= 2:
                        contra.append('B-kernel on <=2 A-slots (KK1)')
            nzL = [e for e in EDGES if e not in zero]
            if 'kk1' in use:
                if all(e in ASTAR for e in nzL):
                    contra.append('all Lambda through A (KK2 pencil)')
                if all(e in BSTAR for e in nzL):
                    contra.append('all Lambda through B (KK2 pencil)')
            if 'rs6' in use and len(nzL) <= 2:
                contra.append('RS6')
            if not contra:
                survivors.append(dict(d=d, kO=kO, r=r, zero=sorted(zero), kdir=kdir))
    return survivors


def main():
    newpool = ['n1', 'n2', 'n3', 'n4', 'n5']
    Aopts = [(p, t) for p in ('u', 'v') for t in ['w'] + newpool]
    Bopts = [(q, t) for q in ('u', 'w') for t in ['v'] + newpool]
    seen = set(); dists = []
    for combo in itertools.product(Aopts, Aopts, Aopts, Bopts, Bopts):
        slots = dict(zip(['A1', 'A2', 'A3', 'B1', 'B2'], combo))
        ren, nxt, out = {}, 0, {}
        for e in ['A1', 'A2', 'A3', 'B1', 'B2']:
            p, t = slots[e]
            if t.startswith('n'):
                if t not in ren:
                    ren[t] = newpool[nxt]; nxt += 1
                t = ren[t]
            out[e] = (p, t)
        c = tuple(sorted(out.items()))
        if c in seen:
            continue
        seen.add(c)
        P = M.params(dict(c)); m = M.freq(P)
        hot = sorted(t for t in m if m[t] >= 3)
        if hot != ['v', 'w']:
            continue
        dists.append((dict(c), P, (m['v'], m['w'])))
    print('canonical distributions with frequent values exactly {v,w}:', len(dists))
    variants = {
        'all rules': None,
        'without u-lock': {'kk4', 'contract', 'lift', 'star', 'kk1', 'rs6'},
        'without KK4 lock': {'ulock', 'contract', 'lift', 'star', 'kk1', 'rs6'},
        'without contraction test': {'ulock', 'kk4', 'lift', 'star', 'kk1', 'rs6'},
        'without KK1/pencil': {'ulock', 'kk4', 'contract', 'lift', 'star', 'rs6'},
    }
    for form in M.FORMS:
        cases = {}; sigs = {}; bad = []; surv = {k: 0 for k in variants}; nconf = 0
        sig_seen = set(); sig36 = {}
        example_surv = {}
        for slots, P, mvw in dists:
            sig = tuple(sorted(mvw))
            for dv, dw in itertools.product((1, 2), repeat=2):
                for a in placements(form, P, dv, dw):
                    nconf += 1
                    sig_seen.add(sig)
                    case, claims, info = analyse(form, P, dv, dw, a)
                    cases[case] = cases.get(case, 0) + 1
                    sigs.setdefault(case, set()).add(sig)
                    if sig == (3, 6):
                        sig36[case] = sig36.get(case, 0) + 1
                    if claims:
                        bad.append((slots, dv, dw, a, case, claims))
                    for name, use in variants.items():
                        s = engine(form, P, a, info) if use is None else engine(form, P, a, info, frozenset(use))
                        if s:
                            surv[name] += 1
                            if name not in example_surv:
                                example_surv[name] = (slots, dv, dw, a, case, s[0])
        print(f'== {form}: configurations {nconf}, signatures {sorted(sig_seen)}')
        for c in sorted(cases):
            print(f'   {c}: {cases[c]} configurations, signatures {sorted(sigs[c])}')
        print(f'   (3,6) by case: {sig36}')
        print(f'   failed structural claims: {len(bad)}')
        for b in bad[:5]:
            print('     ', b)
        for name in variants:
            print(f'   engine [{name}]: configurations with a surviving branch: {surv[name]}')
            if name in example_surv and name != 'all rules':
                sl, dv, dw, a, case, br = example_surv[name]
                print(f'      e.g. {case}, dims=({dv},{dw}), slots={sl}, E-placement={a}, branch={br}')
            elif name in example_surv:
                print('      SURVIVOR', example_surv[name])


if __name__ == '__main__':
    main()
```

## Anhang B: Rohausgabe

### `python3 kk1.py out_kk1.txt` (Laufzeit 88 s)

```
== KK1 quintic lemma: five frame pairs in a 2-dim U
GF(2^2), 200000 trials: {'indep': 129809, 'skip': 70191}
GF(2^3), 100000 trials: {'dep_concurrent': 13577, 'indep': 84677, 'skip': 1746}
GF(2^8), 20000 trials: {'dep_concurrent': 83, 'indep': 19917}
== control 1: seven points in U (GF(2^3)) must be dependent
GF(2^3), 7 points: {'dep_NOT_concurrent': 16955, 'dep_concurrent': 2659, 'skip': 386}
== control 2: without Frobenius square (nu = n instead of n^[2])
GF(2^3), 5 points, nu=n: {'dep_NOT_concurrent': 17028, 'dep_concurrent': 2631, 'skip': 341}
GF(2^8), 5 points, nu=n: {'dep_NOT_concurrent': 19927, 'dep_concurrent': 73}
== monomial identity (six binary quintic monomials)
GF(2^2): mismatches in 20000 trials: 0
GF(2^3): mismatches in 20000 trials: 0
GF(2^8): mismatches in 20000 trials: 0
== contraction identity <n^[2], X^[2]> = n(X)^2
mismatches: 0
== KK2 local test at A (four distinct directions), exhaustive GF(2^3)
(targets constant?, rank) -> {(False, 3): 63504, (False, 4): 451584, (True, 2): 1008}
== KK2 local test at B (three distinct directions), exhaustive GF(2^3)
(targets constant?, kernel dim) -> {(False, 0): 42336, (True, 1): 672}
== KK2 local test, random GF(2^8), with random nonzero row scalars
A: (targets constant?, rank) -> {(False, 3): 59, (False, 4): 15899, (True, 2): 4042}
```

### `python3 kk7.py` (Laufzeit 47 s)

```
canonical distributions with frequent values exactly {v,w}: 1552
== K2: configurations 759, signatures [(3, 5), (3, 6), (4, 4), (4, 5), (4, 6), (5, 5), (5, 6), (6, 6)]
   KK6a: 555 configurations, signatures [(3, 5), (3, 6), (4, 4), (4, 5), (4, 6), (5, 5), (5, 6), (6, 6)]
   KK6b: 12 configurations, signatures [(4, 6)]
   KK7a: 24 configurations, signatures [(4, 4)]
   KK7b-Pv: 48 configurations, signatures [(3, 5), (4, 5)]
   KK7b-Pw: 24 configurations, signatures [(3, 5), (4, 5)]
   KK7c: 96 configurations, signatures [(4, 4), (4, 5), (5, 5)]
   (3,6) by case: {'KK6a': 54}
   failed structural claims: 0
   engine [all rules]: configurations with a surviving branch: 0
   engine [without u-lock]: configurations with a surviving branch: 108
      e.g. KK7b-Pv, dims=(2,2), slots={'A1': ('u', 'w'), 'A2': ('u', 'n1'), 'A3': ('v', 'w'), 'B1': ('w', 'v'), 'B2': ('w', 'n1')}, E-placement={'AB': 'O', 'A1': 'Pv', 'A2': 'Pw', 'A3': 'O', 'B1': 'O', 'B2': 'Pv'}, branch={'d': {'Pw': 0}, 'kO': 1, 'r': 3, 'zero': [], 'kdir': {'A': 'A2', 'B': 'B2'}}
   engine [without KK4 lock]: configurations with a surviving branch: 72
      e.g. KK7b-Pv, dims=(2,2), slots={'A1': ('u', 'w'), 'A2': ('v', 'w'), 'A3': ('v', 'n1'), 'B1': ('w', 'v'), 'B2': ('w', 'n1')}, E-placement={'AB': 'O', 'A1': 'Pv', 'A2': 'O', 'A3': 'Pw', 'B1': 'O', 'B2': 'Pv'}, branch={'d': {'Pw': 1}, 'kO': 0, 'r': 2, 'zero': ['A1'], 'kdir': {'A': None, 'B': 'B2'}}
   engine [without contraction test]: configurations with a surviving branch: 77
      e.g. KK6a, dims=(1,2), slots={'A1': ('u', 'w'), 'A2': ('v', 'w'), 'A3': ('v', 'w'), 'B1': ('w', 'v'), 'B2': ('w', 'v')}, E-placement={'AB': 'O', 'A1': 'Pw', 'A2': 'O', 'A3': 'O', 'B1': 'O', 'B2': 'O'}, branch={'d': {'Pv': 1, 'Pw': 1}, 'kO': 0, 'r': 2, 'zero': ['A1'], 'kdir': {'A': None, 'B': None}}
   engine [without KK1/pencil]: configurations with a surviving branch: 96
      e.g. KK7a, dims=(2,2), slots={'A1': ('u', 'w'), 'A2': ('v', 'w'), 'A3': ('v', 'n1'), 'B1': ('u', 'v'), 'B2': ('w', 'n1')}, E-placement={'AB': 'O', 'A1': 'Pv', 'A2': 'O', 'A3': 'Pw', 'B1': 'Pw', 'B2': 'Pv'}, branch={'d': {}, 'kO': 1, 'r': 2, 'zero': ['A1', 'B1'], 'kdir': {'A': 'A3', 'B': 'B2'}}
== K3: configurations 709, signatures [(3, 5), (3, 6), (4, 4), (4, 5), (4, 6), (5, 5), (5, 6), (6, 6)]
   KK6a: 527 configurations, signatures [(3, 5), (3, 6), (4, 4), (4, 5), (4, 6), (5, 5), (5, 6), (6, 6)]
   KK6b: 10 configurations, signatures [(4, 6)]
   KK7a: 16 configurations, signatures [(4, 4)]
   KK7b-Pv: 40 configurations, signatures [(3, 5), (4, 5)]
   KK7b-Pw: 20 configurations, signatures [(3, 5), (4, 5)]
   KK7c: 96 configurations, signatures [(4, 4), (4, 5), (5, 5)]
   (3,6) by case: {'KK6a': 45}
   failed structural claims: 0
   engine [all rules]: configurations with a surviving branch: 0
   engine [without u-lock]: configurations with a surviving branch: 86
      e.g. KK7b-Pv, dims=(2,2), slots={'A1': ('u', 'w'), 'A2': ('u', 'n1'), 'A3': ('v', 'w'), 'B1': ('w', 'v'), 'B2': ('w', 'n1')}, E-placement={'AB': 'O', 'A1': 'Pv', 'A2': 'Pw', 'A3': 'O', 'B1': 'O', 'B2': 'Pv'}, branch={'d': {'Pw': 0}, 'kO': 1, 'r': 3, 'zero': [], 'kdir': {'A': 'A2', 'B': 'B2'}}
   engine [without KK4 lock]: configurations with a surviving branch: 66
      e.g. KK7b-Pv, dims=(2,2), slots={'A1': ('u', 'w'), 'A2': ('v', 'w'), 'A3': ('v', 'n1'), 'B1': ('w', 'v'), 'B2': ('w', 'n1')}, E-placement={'AB': 'O', 'A1': 'Pv', 'A2': 'O', 'A3': 'Pw', 'B1': 'O', 'B2': 'Pv'}, branch={'d': {'Pw': 1}, 'kO': 0, 'r': 2, 'zero': ['A1'], 'kdir': {'A': None, 'B': 'B2'}}
   engine [without contraction test]: configurations with a surviving branch: 74
      e.g. KK6a, dims=(1,2), slots={'A1': ('u', 'w'), 'A2': ('v', 'w'), 'A3': ('v', 'w'), 'B1': ('w', 'v'), 'B2': ('w', 'v')}, E-placement={'AB': 'O', 'A1': 'Pw', 'A2': 'O', 'A3': 'O', 'B1': 'O', 'B2': 'O'}, branch={'d': {'Pv': 1, 'Pw': 1}, 'kO': 0, 'r': 2, 'zero': ['A1'], 'kdir': {'A': None, 'B': None}}
   engine [without KK1/pencil]: configurations with a surviving branch: 84
      e.g. KK7a, dims=(2,2), slots={'A1': ('u', 'w'), 'A2': ('v', 'w'), 'A3': ('v', 'n1'), 'B1': ('u', 'v'), 'B2': ('w', 'n1')}, E-placement={'AB': 'O', 'A1': 'Pv', 'A2': 'O', 'A3': 'Pw', 'B1': 'Pw', 'B2': 'Pv'}, branch={'d': {}, 'kO': 1, 'r': 2, 'zero': ['A1', 'B1'], 'kdir': {'A': 'A3', 'B': 'B2'}}
== K4eA: configurations 663, signatures [(3, 5), (3, 6), (4, 4), (4, 5), (4, 6), (5, 5), (5, 6), (6, 6)]
   KK6a: 499 configurations, signatures [(3, 5), (3, 6), (4, 4), (4, 5), (4, 6), (5, 5), (5, 6), (6, 6)]
   KK6b: 8 configurations, signatures [(4, 6)]
   KK7a: 12 configurations, signatures [(4, 4)]
   KK7b-Pv: 32 configurations, signatures [(3, 5), (4, 5)]
   KK7b-Pw: 16 configurations, signatures [(3, 5), (4, 5)]
   KK7c: 96 configurations, signatures [(4, 4), (4, 5), (5, 5)]
   (3,6) by case: {'KK6a': 36}
   failed structural claims: 0
   engine [all rules]: configurations with a surviving branch: 0
   engine [without u-lock]: configurations with a surviving branch: 68
      e.g. KK7b-Pv, dims=(2,2), slots={'A1': ('u', 'w'), 'A2': ('u', 'n1'), 'A3': ('v', 'w'), 'B1': ('w', 'v'), 'B2': ('w', 'n1')}, E-placement={'AB': 'O', 'A1': 'Pv', 'A2': 'Pw', 'A3': 'O', 'B1': 'O', 'B2': 'Pv'}, branch={'d': {'Pw': 0}, 'kO': 1, 'r': 3, 'zero': [], 'kdir': {'A': 'A2', 'B': 'B2'}}
   engine [without KK4 lock]: configurations with a surviving branch: 60
      e.g. KK7b-Pv, dims=(2,2), slots={'A1': ('u', 'w'), 'A2': ('v', 'w'), 'A3': ('v', 'n1'), 'B1': ('w', 'v'), 'B2': ('w', 'n1')}, E-placement={'AB': 'O', 'A1': 'Pv', 'A2': 'O', 'A3': 'Pw', 'B1': 'O', 'B2': 'Pv'}, branch={'d': {'Pw': 1}, 'kO': 0, 'r': 2, 'zero': ['A1'], 'kdir': {'A': None, 'B': 'B2'}}
   engine [without contraction test]: configurations with a surviving branch: 71
      e.g. KK6a, dims=(1,2), slots={'A1': ('u', 'w'), 'A2': ('v', 'w'), 'A3': ('v', 'w'), 'B1': ('w', 'v'), 'B2': ('w', 'v')}, E-placement={'AB': 'O', 'A1': 'Pw', 'A2': 'O', 'A3': 'O', 'B1': 'O', 'B2': 'O'}, branch={'d': {'Pv': 1, 'Pw': 1}, 'kO': 0, 'r': 2, 'zero': ['A1'], 'kdir': {'A': None, 'B': None}}
   engine [without KK1/pencil]: configurations with a surviving branch: 76
      e.g. KK7a, dims=(2,2), slots={'A1': ('u', 'w'), 'A2': ('v', 'w'), 'A3': ('v', 'n1'), 'B1': ('u', 'v'), 'B2': ('w', 'n1')}, E-placement={'AB': 'O', 'A1': 'Pv', 'A2': 'O', 'A3': 'Pw', 'B1': 'Pw', 'B2': 'Pv'}, branch={'d': {}, 'kO': 1, 'r': 2, 'zero': ['A1', 'B1'], 'kdir': {'A': 'A3', 'B': 'B2'}}
```
