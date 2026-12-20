Außerhalb der Stufen, ungeprüft, kein Status.

# Moonshot C₁₂ über F₂: ein einheitlicher Hebel?

**Autor:** Claude Code (Opus). **Auftrag:** [auftrag-opus-moonshot-c12.md](auftrag-opus-moonshot-c12.md), Auftragsnummer `opus-moonshot-c12`. **Lesestand:** [778c32f35349123a9eb69ea73a4ee76de157253a](https://github.com/Justus42/matmul-rank-n2m/commit/778c32f35349123a9eb69ea73a4ee76de157253a), der erste Commit auf `main` mit dem Auftrag.

**Belegarten.** *hergeleitet*: eigene Herleitung in diesem Text. *nachgerechnet*: eigenes Programm [lokal.py](opus-moonshot-c12/lokal.py), Ausgabe [lokal.log](opus-moonshot-c12/lokal.log). *übernommen*: aus den genannten Vorberichten, nicht von mir geprüft. Eine Kennzeichnung gilt bis zur nächsten.

## Kurzantwort

Kein Rest fällt vollständig. Nach zwei Ansätzen greift die Abbruchregel.

- **Ansatz 1, Fables Modell und Lemma D:** Das Modell passt nur auf die drei Reste mit (k_H, L) = (12, 23). Es gilt dort genau dann, wenn H über F₂ definiert ist. Lemma D liefert für C₁₂ nichts, was nicht schon bekannt ist (§2).
- **Ansatz 2, Astras binäre Wahl:** Dieser Ansatz trägt für alle drei Reste mit u = 2 und dim 𝒟 = 5. Er verallgemeinert Dots Rang-eins-Zerlegung des rohen Fehleroperators. Daraus folgt (hergeleitet, bedingt auf übernommene Eingänge):
  - Der Raum K_uw der h ∈ H mit u(h) = w(h) = 0 ist über F₂ definiert, in jedem Rest mit u = 2.
  - In den drei Fünferfällen gilt dim K_uw = 5 − r ≥ 2 mit r ∈ {1, 2, 3}.
  - Der Unterfall r = 1 heißt „H ist binär“. Er fällt in allen drei Resten.
  - Offen bleibt in jedem der drei Reste der Fall, dass H nicht über F₂ definiert ist (§3).
- **Kontrolle:** Das Lemma selbst ist nicht F₂-spezifisch, es gilt über F₄ genauso. F₂-spezifisch sind seine Eingänge (binäre W_P, also Fano-Zerfall und Lemma F) und der Schluss für (12, 23) (P_i² = P_i). Über F₂(z) als Grundkörper bricht das Lemma, weil der bewegte Parameter dann nicht transzendent über dem Definitionskörper ist (§4).

## Die Reste vorher und nachher

Heliums Übersichtstabelle ([antigravity-c12-reste.md](antigravity-c12-reste.md)) führt **acht** Zeilen mit „offen“, der Auftrag spricht von sieben. Ich führe alle acht auf. Die Spalte „vorher“ ist übernommen, die Spalte „nachher“ hergeleitet.

| Nr. | Rest | Lage vorher (Helium) | Lage nachher | Wodurch |
|---|---|---|---|---|
| 1 | (12,23), u=0, (d_Ω,q_Ω)=(1,1) | offen, eingeengt (Gerade L₀, Punkt p_DE) | unverändert | ℓ₀ = 2 > 0: keine binären W_P, also kein fester Raum 𝒟 (§3.6) |
| 2 | (12,23), u=1, (1,1) | offen, eingeengt | unverändert | ℓ₀ = 1 > 0, wie Nr. 1 |
| 3 | (12,23), u=2 | offen, dim 𝒟 = 5 | **eingeengt:** H nicht binär, r ∈ {2,3}; K_uw binär, dim 3 oder 2 | §3.1–3.4; Schluss für r = 1 mit Dot §5 |
| 4 | (11,21), u=2, ohne linearen Annullator, übrige Fälle | offen, dim 𝒟 = 5 | **eingeengt:** wie Nr. 3 | §3.1–3.4; Schluss für r = 1 mit Θ (Dot hatte nur Grad null von c) |
| 5 | (11,21), u=2, mit linearem Annullator D | offen, D binär | **leicht eingeengt:** K_uw binär | §3.2 (ii) gilt ohne dim 𝒟 = 5; die Schranke dim K_uw ≥ 2 nicht |
| 6 | (11,20), u=2 | offen, dim 𝒟 = 5 ohne Annullator von U | **eingeengt:** wie Nr. 3 (ohne Annullator von U); mit Annullator wie Nr. 5 | §3.1–3.4 |
| 7 | (11,20), u=1, (1,1) | offen | unverändert | ℓ₀ = 1 > 0 |
| 8 | (11,21), u=1, (1,1), f ∉ HP₂ | offen | unverändert | ℓ₀ = 1 > 0 |

## 1. Eingänge

**Übernommen.** Notation wie in [codex-astra-e11-c12-f2.md](codex-astra-e11-c12-f2.md) §1, [chatgpt-c12-f2-e11-hebel.md](chatgpt-c12-f2-e11-hebel.md) §1 und Helium §1: F bewegter Körper, dim H = 4, dim J = 12, dim S = 23, U = S ∩ F^Ω, u = dim U, ℓ₀ = d_Ω + q_Ω − u, Fehlertripel u(h) = a × p(h) + (a × b)h und w(h) = b × p(h), Θ(j) = b·j injektiv auf T, Z = Θ(T) mit Z ∩ S = 0. Benutzt werden:

- **(E1)** Bei u = 2 gilt ℓ₀ = 0, d_Ω = q_Ω = 1. Die rechten Räume W_P der sieben Fano-Punkte sind binär. Der Raum 𝒟 = {T : W → F³ : T(W_P) ⊆ FP} ist über F₂ definiert, 𝒟_F = 𝒟₂ ⊗ F (Dot §2 und §4).
- **(E2)** T ↦ a × T(q) bildet 𝒟_F nach U³ ab, mit Kern genau H (Dot §4, Helium §1).
- **(E3)** dim 𝒟 = 5 in Nr. 3 (Helium §5.4), Nr. 4 (Dot §4) und Nr. 6, wenn U keinen linearen Annullator hat (Helium §4.3).
- **(E4)** Rückzug (Astra-Nachtrag [codex-astra-e11-u2-luecke.md](codex-astra-e11-u2-luecke.md) §1): An jeder Stelle t ist der bewegte Fehler (sa+tb) × T(sq+tp) bis auf einen Stellenfaktor κ_t ≠ 0 und einen globalen Außenwechsel gleich G_T,t(B(s,t)). Dabei ist G_T,t(v) = A_t(v) × T(Q_t(v)) die rohe Form, B ein globaler innerer Wechsel und B(1,0) projektiv (1, ζ) mit ζ transzendent über F₂.
- **(E5)** u(h) = w(h) = 0 ergibt p(h) = b h auf Ω (Astra-Nachtrag §2, letzter Absatz). Für eine lineare H-Relation a·r = 0 folgt dann b·r = 0, Widerspruch zu Θ (Astra §3).

**Hergeleitet.** Für h ∈ H und T = T_h ist der s²-Koeffizient a × T_h(q) = 0. Der Koeffizient von st ist u(h), der von t² ist w(h). Für ein binäres T ∈ 𝒟₂ ist G_T,t eine binäre quadratische 3-Spalte in v = (s, t).

## 2. Ansatz 1: Fables Modell und Lemma D

**Übernommen (Fable §8).** Bei n = 4, h* = 0 und k_H = m ist jeder generische rechte Wert ein reiner Tensor ℓ_z ⊗ η_z. Das Verfahren wird dann eines für vier Kopien von ⟨3,2,3⟩ mit symmetrischen Stellen. Fable vermerkt, dass H dort nicht über F₂ definiert ist.

**Hergeleitet.**
- **Reichweite.** Das Modell braucht k_H = m = 12. Bei C₁₂ betrifft es also nur die drei (12,23)-Reste Nr. 1–3. Bei k_H = 11 ist Ŷ : X → F³ ⊗ H* nicht injektiv (Rang 11 < 12), und die rechten Werte sind keine reinen Tensoren in einem festen Zwölferraum. Für Nr. 4–8 gibt das Modell nichts.
- **Wann es binär wird.** Ist H über F₂ definiert und gilt u = w = 0 auf H, dann sind die rechten Zeilen an Ω in den zwölf H-Koordinaten b₀ ⊗ h und a₀ ⊗ h mit binärem h (Dot §5, übernommen). Das ist Fables Modell mit binären Daten. Genau in diesem Fall schließt Dots §5-Rechnung den Zweig (u = 0, 1 dort, u = 2 unten in §3.3). Fables Modell ist also kein zusätzlicher Hebel. Es ist der Fall r = 1 von Ansatz 2. Das Hindernis „H nicht binär“ ist dasselbe wie unten.
- **Lemma D.** Es gibt u ≥ 12 − k_H, also u ≥ 1 bei k_H = 11 und u ≥ 0 bei k_H = 12. Das ist für (11,20) in Astras Tabelle enthalten und für (11,21) von Dot gezeigt (u = 0 fällt). Der Erzeuger U₀(R) = R(X^[2]) ist Dots U_F, den Helium in Nr. 7 und 8 schon benutzt. Für Nr. 1–3 sagt Lemma D nichts.

Ergebnis: Ansatz 1 trägt für keinen Rest allein. Siehe [V-C12-moonshot-einheitlicher-hebel.md](../../versuche/V-C12-moonshot-einheitlicher-hebel.md).

## 3. Ansatz 2: der binäre Kern

### 3.1 Lemma B

**Hergeleitet, bedingt auf (E1)–(E4).** Es gelte dim 𝒟/H = 1. Dann gibt es e ∈ {0, 1, 2}, eine primitive binäre Vektorform V₀ vom Grad e (ihre Einträge sind durch Ω × {0,1,2} indiziert) und eine F₂-lineare Abbildung c : 𝒟₂ → F₂[s,t]_{2−e} mit

  G_T = c(T) · V₀  für alle T ∈ 𝒟₂.

Außerdem gilt:
- (i) H ∩ 𝒟₂ = ker c und H = {T ∈ 𝒟_F : c_F(T)(1, ζ) = 0}.
- (ii) K_uw := {h ∈ H : u(h) = w(h) = 0} = (ker c) ⊗ F. Insbesondere ist K_uw über F₂ definiert.
- (iii) Mit r = rk c gilt 1 ≤ r ≤ 3 − e und dim K_uw = 5 − r ≥ 2 + e.
- (iv) r = 1 gilt genau dann, wenn H über F₂ definiert ist, und dann ist K_uw = H.

*Beweis.*
1. Nach (E2) und (E4) hat die F-lineare Fortsetzung von T ↦ (G_T,t(1, ζ))_t den Kern H. Ihr Bild hat also F-Dimension 1. Die Stellenfaktoren κ_t und der globale Außenwechsel ändern daran nichts. Je zwei Spalten G_T und G_T′ mit T, T′ ∈ 𝒟₂ haben folglich bei (1, ζ) verschwindende 2×2-Minoren.
2. Diese Minoren sind binäre Formen vom Grad 4 in (s, t). Ist f eine binäre Form ≠ 0, so ist f(1, ζ) ≠ 0, weil ζ transzendent über F₂ ist. Also verschwinden die Minoren identisch, und alle G_T sind über F₂(s,t) proportional.
3. F₂[s,t] ist faktoriell. Jede Spalte G_T ≠ 0 ist ihr Inhalt mal ihr primitiver Teil. Proportionale primitive Spalten sind gleich, denn die einzige Einheit von F₂ ist 1. Das ergibt das gemeinsame V₀ vom Grad e und c(T) als Inhalt vom Grad 2 − e. Die Linearität von c folgt aus der Linearität von T ↦ G_T.
4. V₀(1, ζ) ≠ 0, sonst wären alle Einträge von V₀ nach Schritt 2 null. Daher gilt T ∈ H genau dann, wenn c(T)(1, ζ) = 0, und bei binärem T genau dann, wenn c(T) = 0. Das ist (i).
5. Für h ∈ H ist u(h) = w(h) = 0 gleichbedeutend damit, dass der bewegte Fehler identisch verschwindet (§1). Nach (E4) heißt das G_{T_h} ≡ 0. Mit T_h = Σ x_i T_i (x_i ∈ F, T_i eine binäre Basis von 𝒟₂) ist das c_F(T_h) = Σ x_i c(T_i) = 0. Das ist (ii).
6. r = 0 hieße 𝒟 = H, Widerspruch zu dim 𝒟/H = 1. Weiter ist r ≤ dim F₂[s,t]_{2−e} = 3 − e. Daraus folgt (iii).
7. Für (iv): Ist r = 1, so ist c(𝒟₂) = F₂ g mit g(1, ζ) ≠ 0, also H = (ker c) ⊗ F = K_uw. Ist umgekehrt H binär, so hat es eine Basis in 𝒟₂ ∩ H = ker c, also ist dim ker c = 4. ∎

**Hergeleitet (Zusatz ohne dim 𝒟 = 5).** Schritt 5 benutzt dim 𝒟/H nicht. K_uw ist also in **jedem** u = 2-Zweig binär, auch in Nr. 5 und im Annullatorfall von Nr. 6. Bei dim 𝒟/H = δ zeigt dieselbe Minorenrechnung mit (δ+1)-Minoren nur dim K_uw ≥ 4 − 2δ. Das ist bei δ ≥ 2 leer.

**Übernommen und eingeordnet.** Dot ([chatgpt-c12-f2-e11-hebel.md](chatgpt-c12-f2-e11-hebel.md) §4) hat für Nr. 4 bereits M = F(s,t)G(s,t)ᵀ, also G_T = c(T)·V₀, und den Ausschluss von e = 2. Neu sind hier (ii)–(iv), der Fall r = 1 bei e < 2 und die Übertragung auf Nr. 3 und Nr. 6. Astras Nachtrag (E.6) benutzt den Spezialfall „T binär und T ∈ H ⇒ G_T ≡ 0“.

### 3.2 Lokale Gestalt an Ω

**Nachgerechnet ([lokal.py](opus-moonshot-c12/lokal.py) (a), (b), (c)).** Für alle 42 geordneten binären Rang-zwei-Rahmen α und alle 64 binären 3×2-Matrizen M mit G(v) = (αv) × (Mv) gilt:
- (a) G ≡ 0 genau für M ∈ {0, α}. Über F₄ gilt dasselbe für alle 3780 Rahmen, mit M ∈ F₄·α.
- (b) G ∈ F₂[v]₂ · N_α (N_α die Normale) genau für M = αX mit X ∈ gl₂(F₂). Dann ist G = ω(v, Xv)·N_α mit ω(v, Xv) = X₂₁s² + (X₁₁+X₂₂)st + X₁₂t², und jede binäre Quadrik kommt vor.
- (c) Es gibt je Rahmen genau vier primitive lineare Spalten V(v) mit (αv)·V(v) ≡ 0. Jede tritt als primitiver Teil eines G auf. Das ist die duale Form von Dots „genau vier Rahmen“ im linearen Fall.

### 3.3 Der Fall r = 1 fällt in allen drei Resten

**Hergeleitet, bedingt auf (E5) und Dot §5.** Bei r = 1 ist H = K_uw binär (Lemma B (iv)). Also gilt u = w = 0 auf ganz H, und jedes binäre T ∈ H erfüllt G_T ≡ 0.
- **Nr. 4 und Nr. 6** (k_H = 11): Es gibt die lineare H-Relation a·r = 0 mit r ∈ H³, r ≠ 0. Nach (E5) ist b·r = 0 auf Ω, und auf Y gilt b·r = b₀(a·r) = 0. Das widerspricht der Injektivität von Θ auf T.
- **Nr. 3** (12,23): Dots Schluss in §5 („allgemeiner bei festem H und ℓ₀ = 0“, übernommen) braucht drei Dinge:
  - H binär mit zwölf unabhängigen Koordinatenformen auf W (k_H = 12, keine lineare Relation);
  - die Ω-Zeilen b₀ ⊗ h und a₀ ⊗ h aus G_T ≡ 0, nach (a) oben mit binärem Skalar je Stelle;
  - die Y-Zeilen in P ⊗ F₂⁴ (H ⊆ 𝒟) und den Pfadzerfall bei ℓ₀ = 0.
  
  Alles das liegt vor. Dot nimmt dort „𝒟_F = H“ als Zusatzannahme. Benutzt wird davon aber nur, dass H binär ist. Mit u = 2 ergibt die Rechnung dim(E_alt mod B) = 1 + u = 3, aber modulo B liefern die Ω-Pfade nur u = 2 Richtungen. Widerspruch.

### 3.4 Der Fall e = 0: Struktur, kein Abschluss

**Hergeleitet.** Sei e = 0. Dann ist V₀ konstant. Aus A_t(v)·V₀,t ≡ 0 folgt V₀,t = ε_t N_t mit ε_t ∈ {0, 1}.
- **Bild in der linken Ebene.** Nach (b) gilt an jeder Stelle mit ε_t = 1 für jedes T ∈ 𝒟₂, also durch Fortsetzung für jedes T ∈ 𝒟_F, M_t(T) = α_t X_t(T). Jede Abbildung aus 𝒟 schickt dort die rechten Zeilen in die linke Spaltenebene. An Stellen mit ε_t = 0 ist M_t(T) ∈ F·α_t.
- **Fehler auf H.** Mit dem inneren Wechsel B wird X′_t = ρ_t B⁻¹X_tB mit einem Stellenfaktor ρ_t. Für h ∈ H ist X′_t(T_h) obere Dreiecksmatrix, da T_h(q) = a h. Man erhält
  u(h) = Λ(h)·𝒱, w(h) = M(h)·𝒱, mit 𝒱_t = ρ_t ε_t (a_t × b_t).
  Dabei sind Λ, M : H → F **globale** Linearformen. Sie sind die Koeffizienten von st und t² in c_F(T_h)∘B. Ihr gemeinsamer Kern ist K_uw, ihr gemeinsamer Rang r − 1.
- **Ein binärer Punkt d.** Hat U keinen linearen Annullator (in Nr. 3, 4 und 6 vorausgesetzt), so spannen die drei Komponenten von 𝒱 ganz U auf. Sie haben genau eine konstante Abhängigkeit c ∈ F³. Aus c·N_t = 0 für alle t mit ε_t = 1 folgt:
  - Alle diese Stellen haben ihre rohe linke Gerade durch einen festen Punkt d.
  - Kommen dabei zwei verschiedene Normalen vor, ist d binär. Kommt nur eine vor, hätten die Komponenten Rang eins, Widerspruch.
  - Alle **drei** binären Geraden durch d kommen vor. Sonst trüge eine Kombination der Komponenten nur auf einer Geraden, und deren Gleichung wäre ein linearer Annullator.
  - U ist auf diesen Stellen getragen.
- **Abbruchstelle.** Jedes Element von U trägt auf genau zwei Geraden durch d (oder ist null). Es wird also von einem Produkt zweier Geradenformen annulliert. Ein Verbot quadratischer Annullatoren für U ⊆ S kenne ich nicht.

### 3.5 Abbruchstellen der Fälle r = 2, 3

**Hergeleitet.**
- **e = 1:** Es ist r = 2 und dim K_uw = 3. Lokal hat jede Stelle mit V₀,t ≠ 0 eine der vier Formen aus (c).
- **e = 0:** Es ist r ∈ {2, 3} und dim K_uw ∈ {3, 2}, mit der Struktur aus §3.4.
- **Teilversion von Dots §5.** In beiden Fällen projiziert man auf die Koordinatenformen von K_uw. Dann verlangt der Zählschluss nur dim B′ ≥ 6·dim K_uw − 2, also 16 bzw. 10. Der Y-Pfadraum B′ in Sym²(F₂³) ⊗ K_uw* ist ohne Einschränkung, denn die sieben PPᵀ spannen Sym² auf. Hier entsteht kein Widerspruch.
- **Θ-Schluss.** Er braucht Θ(r) = 0. Wegen a₀ = 1 gilt aber stets r = a × (0, h₂, h₁) ∈ a × H³ und Θ(r) = (a×b)₁h₂ + (a×b)₂h₁ ≠ 0. Die Fehlerformel ergibt nur die Gleichung Σ_i δ(h_i)_i = Θ(r) mit δ(h) = p(h) − bh. In Fall e = 0 hat sie die Gestalt ρ_t ε_t (ℓ_Λ·b_t + ℓ_M·a_t) = (a_t×b_t)₁h₂,t + (a_t×b_t)₂h₁,t mit konstanten ℓ_Λ, ℓ_M ∈ F³. Einen Widerspruch habe ich daraus nicht gewonnen.

### 3.6 Warum die übrigen Reste nicht erreicht werden

**Hergeleitet.** Lemma B braucht einen über F₂ definierten Raum 𝒟. Den liefert nur der punktweise binäre Pfadzerfall, und der braucht ℓ₀ = 0 und d_Ω = 1 (Dot §2, übernommen). In Nr. 1, 2, 7 und 8 ist ℓ₀ ≥ 1. Der erste Fehler hat dort einen Y-Anteil, und ein fester Raum 𝒟 ist nicht definiert. Für sie trägt keiner der beiden Ansätze.

## 4. Kontrolle: F₂-Spezifik

**Hergeleitet.**
- **Lemma B selbst** braucht nur zwei Dinge: 𝒟 ist über dem Definitionskörper k des Verfahrens erklärt, und ζ ist transzendent über k. Für k = F₄ geht der Beweis wörtlich durch (lokal (a) über F₄ nachgerechnet; Π₂ = ⟨1, ζ, ζ²⟩ ist auch über F₄ dreidimensional). Das Lemma ist also nicht F₂-spezifisch. Es schließt allein aber auch nichts aus.
- **Über F₂(z) als Grundkörper** bricht Schritt 2: Der bewegte Parameter liegt dann im Definitionskörper, und f(1, ζ) = 0 erzwingt nicht f ≡ 0. Das ist richtig so. Ein Argument, das diesen Schritt nicht braucht, wäre verdächtig.
- **F₂-spezifisch sind die Eingänge und die Schlüsse:**
  1. Binäre W_P und binäres 𝒟 (E1) kommen aus dem Zerfall nach den sieben Fano-Punkten. Der setzt binäre Y-Punkte voraus, also Lemma F (s = 0). Über F₄ gäbe es 21 Punkte und andere Budgets.
  2. Der Schluss für Nr. 3 in §3.3 benutzt Dots Diagonalargument mit P_i² = P_i auf Y. Über F₄ ist die Diagonale von PPᵀ nur semilinear.
  3. Der Punkt d in §3.4 ist binär, weil die Normalen N_t binär sind (42 Rahmen der Fano-Ebene).
  4. Der Θ-Schluss für Nr. 4 und 6 ist körperunabhängig. Er greift aber nur unter der Hypothese r = 1, und die lebt in (E1).
  
  Da kein Rest vollständig fällt, löst die Kontrolle keinen Verdacht aus.

## 5. Programme und Lauf

**Nachgerechnet.** [run.sh](opus-moonshot-c12/run.sh) startet `python3 -I lokal.py` (Python 3.10+, nur Standardbibliothek, Zeitgrenze 1700 s). Ausgabe in [lokal.log](opus-moonshot-c12/lokal.log), Laufzeit etwa 85 s (Python 3.13). Prüfungen:
- (a) G ≡ 0 ⇔ M ∈ k·α, über F₂ (42 Rahmen) und F₄ (3780 Rahmen);
- (b) G ∥ N ⇔ M = αX, mit der ω-Formel;
- (c) die vier primitiven linearen V je Rahmen.

Eine Positivkontrolle von Lemma B an einem echten Verfahren gibt es nicht, denn ein C₁₂-Verfahren ist nicht bekannt. Die globalen Schritte sind reine Algebra (§3.1).

## 6. Gelesen, Offenlegung, Verbrauch

**Gelesen.**
- Ganz: `CLAUDE.md` (eingeblendet), der Auftrag, `versuche/V-C12-resttest-direkt.md`, `V-C12-reste-gleichung-mod-d.md`, `V-E11-C12-pfadraeume.md`, `codex-astra-e11-c12-f2.md`, `antigravity-c12-reste.md`, `codex-astra-e11-u2-luecke.md`, `fable-beweisarchitektur.md` §§7–9.
- In Teilen: `chatgpt-c12-f2-e11-hebel.md` (§§1–5).
- Nicht gelesen: `PROTOKOLL.md`, `STATUS.md` und `LOG.md`. Der Auftrag liegt außerhalb der Stufen und nennt nur `CLAUDE.md` und `versuche/`. Ebenso nicht gelesen: `opus-c12-resttest.md` selbst (nur über die Versuchsnotiz) und `chatgpt-e11-f2-letzter-datensatz.md`.

**Offenlegung.** Aus dem Projektgedächtnis war nichts eingeblendet. Die Eingänge (E1)–(E5) und Dots §5 habe ich übernommen, nicht geprüft. Ein Irrweg ist in der Versuchsnotiz festgehalten: der Θ-Schluss über S + Z₄.

**Verbrauch.** Eine Claude-Code-Sitzung, keine Subagenten, keine Fremdmodell-Anfragen, kein Lean. Ein Rechenblock von etwa 85 s.

**Gescheiterte Ansätze.** [versuche/V-C12-moonshot-einheitlicher-hebel.md](../../versuche/V-C12-moonshot-einheitlicher-hebel.md).
