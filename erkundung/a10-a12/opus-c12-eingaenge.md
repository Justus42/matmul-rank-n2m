Außerhalb der Stufen, ungeprüft, kein Status.

# C₁₂ über F₂: Gegenlesung der Rahmeneingänge und Nachbau der Grad-eins-Lifts von Nr. 2

Claude Code (Opus), Auftrag [`auftrag-opus-c12-eingaenge.md`](auftrag-opus-c12-eingaenge.md), Auftragsnummer `opus-c12-eingaenge`. Lesestand: `33b9cd899fc5bdd83d0e4129f67a47cf17f7f332`, der erste Commit auf `main` mit dem Auftrag. Gelesen auf `92628e8`. Programme und Ausgaben liegen in [`opus-c12-eingaenge/`](opus-c12-eingaenge/).

**Belegarten.** *übernommen*: an der genannten Fundstelle nachgeschlagen, dort nicht hergeleitet. *hergeleitet*: hier von Hand nachvollzogen oder neu hergeleitet. *nachgerechnet*: eigenes Programm. Meine eigenen Schlüsse sind höchstens **vermutet**. Einen Status setze ich nicht.

**Gelesen.** `CLAUDE.md`, der Auftrag, die vier Zieltexte (`chatgpt-c12-f2-e11-hebel.md`, `chatgpt-c12-restfaelle.md`, `chatgpt-c12-gemeinsamer-lift.md`, `chatgpt-c12-atomreste.md` §2), dazu als Quellen `gegenlesung-c12-nr2-nr7.md` (Fable), `codex-astra-e11-c12-f2.md` (Astra), `opus-moonshot-c12.md`, `chatgpt-c12-nr2-grad2.md`, Heliums `antigravity-gegenlesung-c12-lift-atome.md` (L1–L3, A2a, A2b) und die C₁₂-Einträge in `versuche/`. Von `STATUS.md` nur den Anfang, `PROTOKOLL.md` und `LOG.md` nicht: Der Auftrag liegt außerhalb der Stufen. Den Code von `projection.cpp`, `lift.cpp`, `trio.cpp`, `tl.cpp`, `tl_fast.cpp` und Fables `nr2_grad.py` habe ich für den Nachbau nicht benutzt. `nr2_grad.py` habe ich vorher gelesen, um Fables Frage zu verstehen; mein Modell ist anders aufgebaut. Aus dem Projektgedächtnis war nichts eingeblendet.

## Teil 1: Urteil

| Nr. | Gegenstand | Urteil |
|---|---|---|
| E1 | E₁₁-Hebel §3: formale Budgets bei (11, 20) | trägt mit Präzisierung |
| E2 | E₁₁-Hebel §3: formale Budgets bei (11, 21), kein Annullator in HP₂ | trägt |
| E3 | E₁₁-Hebel §5: H-Kerne bei (12, 23), kein Linearfaktor von Q, kein Annullator in S | trägt mit Präzisierung |
| R1 | Restfälle §1: Y-Atome (Paare, Dreier, Einzelstellen) | trägt |
| R2 | Restfälle §1: gemeinsamer Fehlerkern, Büschel, Grad 1–2 | trägt mit Präzisierung |
| R3 | Restfälle §2: Rang 3, zwei Ausnahmen, Q₄ ∝ EE′, Q = cQ_F + EL + B′R | trägt mit Präzisierung |
| N1 | Nachbau Einzelatom, Grad eins: Projektionsstufe für den Matrixraum ⟨160, 1⟩ | nachgebaut, gleiche Überlebende |
| N2 | Nachbau Einzelatom, Grad eins: exakter Lift | nicht nachgebaut (Abbruch, Grund in §B.4) |
| N3 | Nachbau Dreieratom, Grad eins | nicht begonnen |
| F | Fables Frage zu E₀ ≠ 0 | beantwortet für ⟨160, 1⟩: weder Normalenspalten noch binäre H-Kanäle, sondern der Büschelteil V ⊗ X′ |

Kurz: Die Rahmeneingänge, auf denen Nr. 2, Nr. 7 und Nr. 8 ruhen, haben in der Gegenlesung gehalten. Die beiden Budgets in §3 brauchen weniger, als der Text benutzt. Der unabhängige Nachbau von Nr. 2 Grad eins ist nur zur Hälfte gelungen. Die Projektionsstufe für den überlebenden Matrixraum stimmt mit `projection.cpp` überein. Den exakten Lift habe ich nicht nachbauen können. **Die beiden Ein-Programm-Stellen bleiben also bestehen.**

### A. Die Eingänge

Gemeinsame übernommene Daten (Astra §1, §2): m = 12, dim J = 12, dim S = 23, dim C = 37, S = JP₁, C = SP₁, dim H = 4, K35a. Bei k_H = 11 gibt es genau eine lineare Relation R von H ⊗ P₁ → HP₁, und K35a gibt rk R ≥ 2.

#### E1. (11, 20) — trägt mit Präzisierung

**Hergeleitet.** Die Rechnung geht ohne Astras Satz „die quadratischen J-Relationen werden von P₁T erzeugt“, den Dot dafür anführt. Man braucht nur Dimensionen:
- *Grad zwei.* dim H ⊗ P₂ = 24, dim HP₂ = 20, also hat der Kern Dimension 4. Er enthält P₁R, und das hat Dimension 3. Es gibt also genau eine weitere Quadrik Q.
- *Unabhängigkeit.* Aus AQ = BR mit A linear, A ≠ 0 folgt modulo A: B̄R̄ = 0. Da rk R ≥ 2, ist R̄ ≠ 0, also A | B und Q ∈ P₁R. Das widerspricht der Wahl von Q. Also ist P₂R + P₁Q direkt, Dimension 6 + 3 = 9.
- *Grad drei.* Der Kern von H ⊗ P₃ → HP₃ enthält diese 9 Dimensionen, also dim HP₃ ≤ 31.
- *Einschnürung.* Mit J = HP₁ + Kg ist S = HP₂ + gP₁ und C = JP₂ = HP₃ + gP₂. Aus 23 ≤ 20 + 3 und 37 ≤ 31 + 6 folgt jeweils Gleichheit: S = HP₂ ⊕ gP₁, C = HP₃ ⊕ gP₂, dim HP₃ = 31, Kern genau P₂R + P₁Q.

**Präzisierung.** Der Satz über die Erzeugung der quadratischen Relationen wird für E1 nicht gebraucht. Gebraucht werden dim S, dim C, S = JP₁, C = SP₁, k_H = 11, L = 20 und rk R ≥ 2. Damit hängt E1 an weniger Eingängen, als der Text nennt.

#### E2. (11, 21) — trägt

**Hergeleitet.** dim HP₂ = 21 lässt im Grad zwei nur den Kern P₁R (24 − 21 = 3). Aus 23 = dim(HP₂ + gP₁) ≤ 21 + 3 folgt dim(gP₁ ∩ HP₂) = 1, also genau eine Form D ≠ 0 mit Dg ∈ HP₂. Im Grad drei ist der Kern mindestens P₂R, also dim HP₃ ≤ 34. Weil gDP₁ ⊂ HP₃ liegt, hat C/HP₃ höchstens 6 − 3 = 3 Dimensionen. Aus 37 ≤ 34 + 3 folgt dim HP₃ = 34, Kern genau P₂R, und B ↦ gB induziert P₂/(DP₁) ≅ C/HP₃. Kein Nichtnullvektor in HP₂ hat einen linearen Annullator: EF = BR gibt modulo E wegen R̄ ≠ 0 den Schluss E | B, also F ∈ P₁R. Alle Schritte stimmen mit dem Text überein.

#### E3. (12, 23) — trägt mit Präzisierung

**Hergeleitet.** J = HP₁, S = HP₂, C = HP₃. Die Kerne haben die Dimensionen 24 − 23 = 1 und 40 − 37 = 3. Der kubische Kern enthält P₁Q, und das hat Dimension 3. Fables Nachweis des Nichtannullator-Lemmas für ganz S (U1) habe ich nachvollzogen.

**Präzisierung.** Der Text begründet „Q hat keinen linearen gemeinsamen Faktor“ mit „sonst würde K35a eine lineare H-Relation ergeben“. Genauer: Aus Q = ℓW mit linearem Vektor W folgt ℓ(a)·(W(a)·h) = 0. Hier ist W(a)·h ∈ J, und dieser Vektor ist nicht null, weil es bei k_H = 12 keine lineare H-Relation gibt. Das widerspricht K35a unmittelbar. Eine lineare Relation entsteht dabei nicht. Der Schluss ist richtig, nur anders zu lesen.

#### R1. Y-Atome — trägt

**Hergeleitet.**
- *Paarschnitte.* Seien G₁, G₂, G₃ die Farbbilder in V = E_P*. Modulo M (Summe der Paarschnitte) sind sie paarweise trivial geschnitten. Dann gilt Σ dim ≤ (3/2)·dim(V/M). Das Aufspannen von (V/M)² verlangt aber Σ dim ≥ 2·dim(V/M). Also ist V = M.
- *Zerlegung.* Modulo T = G₁ ∩ G₂ ∩ G₃ sind die Paarschnitte direkt, und jede Farbe ist T ⊕ (ihre zwei Paarkomplemente). Der Basiswechsel innerhalb einer Farbe ist binär, weil E_P, die G_c und ihre Schnitte über F₂ definiert sind. Er ist zulässig, weil die Terme derselben Farbe am selben Punkt denselben binären Linksfaktor haben.
- *Atombilanz.* Die Beiträge zu 2 dim S_P − |Y_P| sind 0 (Paar), 1 (Dreier) und 1 (Einzelstelle). Bei ℓ₀ = 1 gibt es genau ein Atom.
- *Richtung auf dem Dreier.* Die ℒ_Y-Richtung (b₂+b₃, b₁+b₃, b₁+b₂) ist das Kreuzprodukt von (1,1,1) und (b₁,b₂,b₃).
- *Büschel.* ℓ_c Q_c = ℓ_d Q_d mit teilerfremden ℓ_c, ℓ_d gibt Q_c = ℓ_d R. Beim Dreier gibt ℓ₁(Q₁+Q₃) + ℓ₂(Q₂+Q₃) = 0 die angegebene Gestalt.

Die Unterscheidbarkeit der drei b_c folgt aus b_c = ℓ_c(w)/ℓ_c(v): Verschiedene binäre Formen haben bei generischem v verschiedene Quotienten.

#### R2. Gemeinsamer Fehlerkern und Büschel — trägt mit Präzisierung

**Hergeleitet.**
- *Formel.* Die Formel b_d + b_e = det(v,w)·ℓ_c(v)/(ℓ₁ℓ₂ℓ₃)(v) stimmt. Der Fehler am Dreier ist an Platz c proportional zu ℓ_c(v). Die physische Normierung teilt durch λ_t ∝ ℓ_c(v). Danach ist er an den drei Plätzen gleich, wie behauptet. Also gilt H ⊆ (𝒟_rel)_K.
- *Generischer Kern.* Ein T mit den zusätzlichen q-Bedingungen gibt a × T(q) ∈ U³ mit a·(…) = 0. Bei eindimensionalem U ohne Annullator ist das Tripel null. Der generische Kern ist also H.
- *Büschelgröße.* Ein Atom gibt zwei Zeilen. Der generische Kern hat Dimension 4 = dim H, also ist dim 𝒟_rel ≤ 6. Modulo dem festen dreidimensionalen Kern bleiben höchstens drei Spalten. Die Minoren haben Grad ≤ 2. Generischer Büschelrang 1 hätte einen zweidimensionalen Kern modulo H₀ ergeben, also dim H = 5.

**Präzisierung.** „Höchstens drei Spalten“ steht im Text ohne Begründung. Sie folgt aus der Gleichheit von generischem Kern und H, wie oben. Dass der gemeinsame feste Kern genau dreidimensional ist, ist aus Dot, singuläre Projektion §4, **übernommen**; das habe ich nicht nachgerechnet.

#### R3. Rang 3 in Nr. 7 — trägt mit Präzisierung

**Hergeleitet.**
- *Budget.* dim(HP₂)_Y = 20 − 1 = 19, weil HP₂ ∩ K^Ω = U = ⟨U_F⟩. Also Σ dim D_P = 19 + s. Bei Rang 3 ist Σ dim A_P = 21, und das Gesamtdefizit ist 2 − s.
- *Kubikfilter.* M Q + B R ist formal nicht null: Aus MQ = BR folgt modulo M wegen R̄ ≠ 0 der Schluss M | B, also Q ∈ P₁R. Die Spalte verschwindet an allen Fano-Punkten. Sie liegt also im Spann der zwölf Produkte aus Fano-Kubik und H-Basisvektor, und diese werten nach Astra §2 injektiv aus (Vielfache der zwölf Normalenspalten). Bei null oder einer Ausnahme hat M mindestens zwei Freiheitsgrade vor einer Paritätsbedingung. Also gibt es genau zwei Ausnahmen, und es gilt s = 0.
- *Restriktionen auf F₀.* Die Summe der Werte einer binären Quadrik über alle sieben Punkte ist null. Nur die beiden Ausnahmen tragen bei, ihre Werte sind also gleich. Sie sind nicht null: Sonst kostete jede Ausnahme eins in a_P, und die Injektion F₀ → ⊕ A_P/D_P eine dritte Einheit, bei einem Budget von zwei.
- *Q₄.* Quadriken werten auf den sieben Punkten injektiv aus (Rang 6, einzige Relation die Gesamtsumme). Also ist Q₄ = c(X+Y)(X+Y+Z). Die Werte an e₁, e₂ und den fünf übrigen Punkten habe ich einzeln geprüft.
- *E | Q₄.* Aus E𝓕₄ = AQ₄ mit A ∦ E folgt E | Q₄. Auf beiden Nullgeraden liegt keine Ausnahme.
- *Modulo E.* Die Kubiken R̄ ∧ Q̄ verschwinden an den drei binären Punkten der Geraden, weil dort Q(P) ∈ K R(P) gilt. Sie sind also konstante Vielfache von xy(x+y). Für Q_F = (X², Y², Z², 0) ist die Konstante nicht null; mit E = X+Y gilt etwa X̄Z̄² + Z̄X̄² ≠ 0. Aus D̄′v = Āw folgt D̄′ = cĀ. Bei c = 0 wäre w = 0, also Q̄ ∥ R̄, dann Q = L′R + E𝒜. Mit K35a folgt 𝒜(a)·h = 0, also 𝒜 ∥ R und Q ∈ P₁R. Das ist ein Widerspruch. Also ist c ≠ 0, und R̄ ∧ (Q̄ − cQ̄_F) = 0 gibt mit primitivem R̄ die Form Q = cQ_F + EL + B′R.

**Präzisierung.** Der Satz über das „transversale Residuum“ ist knapp und lässt die Lage von R̄ auf der Geraden offen (bei E = X+Y gilt R̄ = (x̄, x̄, z̄, 0), also zwei gleiche Komponenten). Die Wedge-Rechnung geht komponentenweise durch. Der Fall c = 0 wird im Text nicht eigens behandelt; er fällt wie oben, nach dem Muster von §4.2.

### B. Nachbau von Nr. 2, Grad eins

#### B.1 Modell, von Hand hergeleitet

Koordinaten: V = F₂³ (außen); Λ = F₂⁵ mit ker M in den Koordinaten 0–2 und den Büschelkoeffizienten x, y in den Koordinaten 3 und 4; H₀ = ⟨x, y⟩^⊥. Der rechte Raum ist X = {Σ v_l ⊗ e_l : Σ M(e_l) v_l = 0}, mit dim X = 12.

**Hergeleitet.**
- *Ω-Normalform.* Für einen binären Rahmen (α, β) und rechte Zeilen (q, p) verlangen die drei binären H₀-Abbildungen T_j(q) = c_j α und T_j(p) = c_j β. Das Büschel T(v) = tT_x + sT_y verlangt (sα+tβ) × T(v)(sq+tp) ≡ 0. Koeffizientenvergleich in s³, t³, s²t, st² ergibt q_y = c₁α, p_x = c₂β und q_x + p_y = c₁β + c₂α. Das ist genau
  q = α ⊗ η + d ⊗ x,  p = β ⊗ η + d ⊗ y  (η ∈ Λ, d ∈ V),
  mit X-Bedingung M(η)α = M(x)d, M(η)β = M(y)d. Die Form ist vollständig, nicht nur hinreichend. Das bestätigt Helium L1.
- *Einzelatom.* Für ein Einzelatom bei P mit beliebiger Farbe ℓ ist A(v) = ℓ(v)P. Dieselbe Rechnung gibt q = P ⊗ τ + d ⊗ x und p = P ⊗ υ + d ⊗ y mit unabhängigen τ, υ, **für jede Farbe**. Die Farbe wirkt erst auf das Produkt.
- *Gute Paare.* Ein gutes Paar bei P mit den Farben c, d und der Zeile R = P ⊗ λ (λ ∈ N_P = {λ : M(λ)P = 0}) besteht aus zwei Produkten. Das eine hat reinen Pfad P⊗P⊗λ im Kanal k(c,d) und vierten Wert P⊗P⊗λ. Das andere hat denselben Pfad und vierten Wert 0. Die 21 Paare spannen also (B₁ × B₂ × B₃) × B auf, mit B_k = Σ_P P⊗P⊗Λ_{P,k}. Die Λ_{P,k} liegen in N_P und sind je Punkt direkt. Ihre Dimensionen summieren sich zu 21, und ∩_P Λ_P = 0. Die einzige Relation ist Σ_P P⊗P = 0.
- *Signatur.* Die Signatur ist linear im Produkt. Sie ist der Kreuzproduktvektor des antisymmetrischen Teils der x-Scheibe von Π₁ und der y-Scheibe von Π₂. Auf reinen Vektoren verschwindet sie.
- *Exakter Test.* Für feste Punktdaten, Atom s und Referenz r existiert ein Verfahren genau dann, wenn die verträglichen Produkte (Π_k(w) − iΠ_k(s) − jΠ_k(r) ∈ B_k für k = 1, 2, 3) korrigierte vierte Werte haben, die (V⊗X)/B aufspannen. Das ist der Äquivalenztest aus `chatgpt-c12-gemeinsamer-lift.md` §3. Ich habe ihn aus dem Modell neu hergeleitet, mit dem Raum der 21 Paare wie oben.

**Übernommen.** Grad eins, ein Einzelatom, die Signaturbijektion (Helium L1) und die Konvention der Zielscheiben (a⊗p = b⊗q, Astra §7).

#### B.2 Projektionsstufe — nachgerechnet, gleiche Überlebende

[`modell.py`](opus-c12-eingaenge/modell.py) baut die Ω-Bank für (M(x), M(y)) = (1, 161) direkt aus den Bedingungen: 342 inaktive Produkte, wie im Bericht, und 168 aktive in 21 Rahmentypen zu je acht Hebungen. Der Bericht nennt nur neun aktive Typen, weil er schon auf Signaturen der Form (n, 0) eingeschränkt hat; genau diese neun sind unter meinen 21. Pure = ⊕_P P⊗P⊗N_P hat Dimension 22, wie Helium L3 angibt. Die Signaturformel und die Lage aller Produkte in (V⊗X)⁴ werden geprüft.

[`stufe1.py`](opus-c12-eingaenge/stufe1.py) ist eine notwendige Prüfung ohne Y-Daten. Jedes B_k und B liegt in Pure. Also muss jedes verträgliche Produkt Δ_k ∈ Pure erfüllen, und die korrigierten vierten Werte müssen modulo Pure Rang 14 = 36 − 22 erreichen. Ich lasse **alle drei Atomfarben, alle sieben Atompunkte, alle d mit P × d ≠ 0 und alle sechs geordneten Koeffizientenpaare aus {1, 160, 161}** laufen, ohne die Normierungen der Berichte.

| (M(x), M(y)) | Rang modulo Pure: Klassen (s, r) | Überlebende | Signaturebene |
|---|---|---:|---|
| (1, 161), (160, 161) | 11: 72, 12: 120, 13: 120, 14: 36 | 36 | zweite Komponente null |
| (161, 1), (1, 160), (160, 1), (161, 160) | ebenso | 36 | durch den inneren Wechsel transformiert |

Bei (1, 161) haben alle 36 Überlebenden die Atomfarbe (1, 0), den Atompunkt in {3, 5, 7}, d ∈ {1, P+1} und eine Referenz aus den neun (n, 0)-Typen. Das ist nach Normierung genau die Liste aus `chatgpt-c12-gemeinsamer-lift.md` §2 („Einzelpunkt d₀+2, Rest d₀“, neun Typen). Die Projektionsstufe für diesen Matrixraum ist damit unabhängig wiedergefunden.

**Grenze.** Den Matrixraum ⟨160, 1⟩ habe ich aus `projection.cpp` übernommen. Die Aufzählung aller Räume M (65 Vertreter, 951 Koeffizientenpaare) habe ich nicht nachgebaut. Für jeden anderen Raum ruht der Ausschluss weiter allein auf `projection.cpp`.

#### B.3 Fables Frage zu E₀ ≠ 0 — für ⟨160, 1⟩ beantwortet

**Nachgerechnet ([`fable_frage.py`](opus-c12-eingaenge/fable_frage.py), [`fable_frage.txt`](opus-c12-eingaenge/fable_frage.txt)).** Ich zerlege den Quotienten (V⊗X)/Pure (Dimension 14) in zwei Teile. Der K₃-Teil ist der antisymmetrische Teil der ker-M-Scheiben, (V⊗V/Sym) ⊗ K₃, mit 9 Dimensionen; das sind die binären Normalenspalten (α×β) ⊗ η_K. Der Rest ist V ⊗ X′ modulo den reinen x- und (x+y)-Vektoren, mit 5 Dimensionen. In der Normierung der Berichte (Farbe (1, 0), (1, 161)):

| Signaturebene | K₃-Teil | Rest | gesamt | Klassen (s, r) |
|---|---:|---:|---:|---:|
| E = 0 | 9/9 | 5/5 | 14/14 | 36 |
| E ≠ 0 | 9/9 | 3/5 | 12/14 | 48 |
| E ≠ 0 | 9/9 | 4/5 | 13/14 | 24 |

**Antwort (für diesen Matrixraum).** Die Paare mit E ≠ 0 fallen **weder** an einer konstanten Spaltenrelation der Normalen **noch** am Budget der binären H-Kanäle. Der K₃-Teil ist immer voll. Sie fallen im Büschelteil V ⊗ X′, der die bewegliche H-Richtung trägt: Dort fehlen ein oder zwei Dimensionen. Das ist der Rangtest der Projektion, nicht ein lokaler Filter. Fables Zählung (54 von 60 Paaren mit E₀ ≠ 0) bezieht sich auf das lokale Modell ohne M; in meinem Modell entspricht E der zweiten Signaturkomponente. Die anderen beiden Atomfarben geben bei (1, 161) nur E ≠ 0 und fallen alle (Rest höchstens 4/5). Das ist die zu erwartende Wirkung der Farbnormierung.

#### B.4 Exakter Lift — Abbruch

[`nachbau_lift.py`](opus-c12-eingaenge/nachbau_lift.py) setzt den exakten Test aus B.1 um. Es weist die Punktdaten Punkt für Punkt zu. Die Schranke ist sicher: Unentschiedene Punkte erhalten N_P in jedem Kanal und in B.

**Nachgerechnet ([`lift_messung.txt`](opus-c12-eingaenge/lift_messung.txt)).** Je Punkt gibt es 339 Kanalzerlegungen (dim N_P = 3) bzw. 18 349 (dim N_P = 4), mit Defizit. Die Schranke schneidet erst ab dem vierten Punkt. Nach 60 Sekunden waren rund 250 000 Knoten auf Tiefe vier besucht, keiner bestand. Hochgerechnet sind es etwa 339 · 42 · 113 · 18 349 ≈ 3·10¹⁰ Knoten je Klasse, und dazu kommen die Varianten von τ, υ und der Hebung der Referenz. Das passt nicht in die Abbruchregel. Eine Suche über kleine Treffermengen hilft auch nicht: Jedes Funktional auf dem Vierzehnerquotienten wird von mindestens 16 Produkten getroffen. Einen eigenen, anders gebauten Lift habe ich deshalb nicht fertig. Den Dreieratom-Fall habe ich nicht begonnen.

**Ergebnis für die Abdeckung.** Grad eins in Nr. 2 ruht weiter auf `lift.cpp` (Einzelatom) und `tl_fast.cpp` (Dreieratom), dazu auf `projection.cpp` und `trio.cpp` für alle Matrixräume außer dem einen nachgerechneten. Neu ist nur die unabhängige Bestätigung der Projektionsstufe für ⟨160, 1⟩ beim Einzelatom. Der gescheiterte Ansatz steht in [`versuche/V-C12-nr2-grad1-punktlift.md`](../../versuche/V-C12-nr2-grad1-punktlift.md).

## Teil 2: Was sich ergibt (vermutet)

1. **Die Budgets in §3 sind reine Dimensionsschranken (vermutet).** E1 und E2 brauchen nur dim S = 23, dim C = 37, S = JP₁, C = SP₁, k_H, L und rk R ≥ 2. Der Erzeugungssatz für die quadratischen Relationen fällt weg. Damit wären die Eingänge von Nr. 7 und Nr. 8 aus Astra §1 ein kleiner Lean-Gegenstand: Kerne von Multiplikationsabbildungen auf Polynomräumen kleinen Grades in drei Variablen. Nächste Frage: Gilt dasselbe für „Unabhängigkeit der zwölf Normalenspalten“, die R3 im Kubikfilter benutzt?
2. **Der Lift zerfällt in einen ⟨3,2,3⟩-Teil und einen Büschelteil (vermutet).** Im Quotienten nach Pure ist der K₃-Teil V ⊗ K₃ genau die Bedingung, dass die Normalenspalten (α×β) ⊗ η_K aufspannen, und jedes beteiligte Produkt verlangt η_K in Λ_{α,1}, Λ_{β,2}, Λ_{α+β,3}. Das ist Fables Modell aus ⟨3,2,3⟩-Kopien. Nach B.3 entscheidet aber der fünfdimensionale Büschelteil. Ein Nachbau, der zuerst nur die Punktdaten in den Richtungen x und x+y festlegt (an den Punkten 1, 2, 4, 6) und den K₃-Teil danach linear löst, könnte die 3·10¹⁰ Knoten vermeiden. Nächste Frage: Wie viele Belegungen von x und x+y an diesen vier Punkten bestehen den Büschelteil?
3. **E ≠ 0 lässt sich vielleicht von Hand schließen (vermutet).** Für ⟨160, 1⟩ fehlen bei E ≠ 0 immer eine oder zwei Richtungen in V ⊗ X′. Gilt das für jeden Matrixraum, dann ließe sich E = 0, also d = β auf allen aktiven Stellen, vor jeder Aufzählung zeigen. Das verkleinerte die Bank von 168 auf 72 aktive Produkte. Nächste Frage: Ist die fehlende Richtung stets ein Vielfaches von d₀ ⊗ D, also der Wert, den nur Typen mit β × d = 0 erreichen?

## Nachrechnung und Verbrauch

`bash opus-c12-eingaenge/run.sh` (Python 3, Standardbibliothek) vergleicht die Ausgaben von `modell.py`, `stufe1.py` und `fable_frage.py` mit den abgelegten Dateien. Danach misst es den Lift 60 Sekunden lang.

Rechenblöcke (acht, der längste zwei Minuten):
1. `modell.py`, Bank und Probe;
2. `stufe1.py`, alle Koeffizientenpaare;
3. erster Liftlauf (Wurzel ohne gültige Referenz, nur Probe);
4. Liftlauf für eine überlebende Klasse, nach 120 s gestoppt;
5. Erkundung der Δ-Muster und der kleinsten Treffermengen (nicht abgelegt, Ergebnis in B.4);
6. Tiefenmessung des Lifts, 60 s;
7. `fable_frage.py`;
8. Erzeugen der abgelegten Ausgaben, mit erneuter Messung.

Keine Subagenten, keine Fremdmodell-Anfragen, kein Lean.
