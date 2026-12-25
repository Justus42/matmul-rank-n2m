Außerhalb der Stufen, ungeprüft, kein Status.

# Profil 14.3, H2 (b) bei (8, 8, 8): Hebung über K und die Ω-Bilanz

Auftrag `auftrag-opus-14-3-acht.md`. Lesestand: `1d6e6da` (Merge von Pull Request #2060). Grundlage sind `opus-14-3-kappa.md` (im Folgenden „kappa“) und `opus-14-3-h3.md` („h3“), davor `opus-14-3-theta.md` und `opus-14-3-theta-zwei.md`.

Belegarten: *hergeleitet* heißt eigene Herleitung in diesem Text. *nachgerechnet* heißt mit einem Programm aus `opus-14-3-acht/` gerechnet; `run.sh` dort wiederholt die Rechnungen, auf denen eine Aussage ruht. *übernommen* heißt aus der genannten Datei, hier nicht neu abgesichert. *vermutet* heißt nicht belegt.

## Ergebnis in Kürze

- **Fehlende Bedingung gefunden.** Die Kopplungsmodelle bei (8, 8, 8) lassen sich über K = ker ℰ heben (§2), mit allen Eigenschaften der Zeile H2 (b). Die gehobenen Modelle setzen sich aber nicht zu einem Verfahren fort: Die Rang-eins-Elemente von R = Π⁻¹(V) spannen nur **65 von 69** Dimensionen. Es fehlt genau τ(A ⊗ K)/τ(3 ⊗ K), also ein Teil, den ℰ nicht sieht (§4). Der Grund ist die **Ω-Bilanz** (O): Ein Verfahren hat 16 Ω mit unabhängigen Rechten je linker Matrix, also muss Σ_{(p,q)} dim Z_{p,q} ≥ 16 gelten. Die gehobenen Modelle haben 13 oder 14 (§5). Die Räume Z_{p,q} sind durch eine explizite Formel (Z) aus den Modelldaten bestimmt (§3).
- **Schärfere Form** (§7, vermutet): Die vier Normalenrelationen unter den 16 Ω müssen über K vier unabhängige Klassen in τ(A ⊗ K)/τ(3 ⊗ K) tragen. Hergeleitet ist der Rahmen: Die Hebungen der Relationen im Quotienten nach K müssen R_K auffüllen.
- **Keine Zeile entschieden.** Mit (O) im Modell hat weder CaDiCaL noch CP-SAT in Läufen bis 1700 s eine Antwort gefunden, auch mit Symmetriebrechung, Fallteilung, Lemma S und LP-Schranken (§6). Ohne die Normalenbedingung ist (O) sofort erfüllbar; mit ihr findet der Löser Modelle bis 14.
- **Hängestelle:** die Erfüllbarkeit von (Z), (D), (N) und (O) bei (8, 8, 8) in H2 (b). Schon die Relaxation auf die M-Ebene mit der Hyperebenenbedingung blieb offen. Das Modell von kappa fällt unter dieser Bedingung von 16 auf 14 (§6).
- **H3b, β = (9, 8, 6) und (11, 6, 6):** nicht bearbeitet. Was sich überträgt und was fehlt, steht in §8, Punkt 5.

## Tafel

| Punkt | Aussage | Belegart | Eingänge | Stelle |
|---|---|---|---|---|
| Hebung | Jedes V der Zeile H2 (b) bei β = (6, 9, 9) ist durch (M_{R,c}, M′_{P,0}, M′_{Q,0}, λ) bestimmt; W_{R,c} ist Graph von λ_{R,c}, V/B = {a + b + s₁ + s₂ = 0} | hergeleitet | E1, E3 | 2 |
| Hebung | Die Kopplung von kappa lässt sich bei (8, 8, 8) heben, mit dim V = 27, β = (6, 9, 9), u = (8, 8, 8), f(K) = 3, f₁ = 1, Normalenrang 12 | nachgerechnet (`hebung.py`, `pruefe_hebung.py`) | E1–E3, E6 | 2 |
| Formel (Z) | realisierbare Ω: drei Mitgliedschaften, σ-Bedingung, Parität; aktive Ω liegen auf L; α ist injektiv auf den Rechten | hergeleitet, an jedem Modell gegen die direkte Kernrechnung nachgerechnet | E1, E3 | 3 |
| Fortsetzung | Alle gerechneten gehobenen Modelle (vier in `run.sh` Block 3, eines in Block 5, zwölf in der Erkundung): Rang-eins-Spann 65 < 69. In den Modellen aus `run.sh` fehlt genau τ(A ⊗ K)/τ(3 ⊗ K) | nachgerechnet | E1–E3 | 4 |
| Ω-Bilanz (O) | Σ_{(p,q)} dim Z_{p,q} ≥ 16 ist notwendig; die Modelle haben 13 oder 14 | hergeleitet; nachgerechnet | E4, E5 | 5 |
| Hyperebene | Kopplungsmodell von kappa: 16 auf der M-Ebene, höchstens 14 mit der Hyperebenenbedingung | nachgerechnet (`kappa_hyperebene.py`) | E3 | 6 |
| H2 (b), β = (6, 9, 9) | **offen**: (Z) + (D) + (N) + (O) weder als erfüllbar noch als unerfüllbar erkannt | – | – | 6 |
| Relationen | Rahmen: Hebungen der Relationen im Quotienten nach K füllen R_K auf. Genaue Form: vier Normalenrelationen der 16 Ω mit unabhängigen K-Klassen in τ(A ⊗ K)/τ(3 ⊗ K) | Rahmen hergeleitet; genaue Form vermutet | E2–E5 | 7 |
| H3b, (9, 8, 6), (11, 6, 6) | **offen**, nicht bearbeitet; die Bilanz hieße dort ≥ 17, die Injektivität fehlt | – | – | 8 |

## 1. Eingänge

Jede Aussage steht unter diesen Eingängen. R₂(14) ist kein Eingang.

- **E0 (IH_14)** wie in kappa §1: R₂(j) ≥ 5j für 3 ≤ j < 14, R(⟨3,2,1⟩) = 6, R(⟨3,2,2⟩) = 11.
- **E1 Gerüst** (übernommen, kappa E1): r = 69, dim V = 27, Paarbasis, Pakettheorie aus D3, ℰ: X → A ⊗ M binär und surjektiv vom Rang 12, K = ker ℰ eine Ebene. Für jedes Ω gilt ℰ(ρ_c) = ℓ_c ⊗ α_ω mit demselben α_ω in allen drei Farben. Reine Pfade P ⊗ r erfüllen ℰ(r) ∈ P ⊗ M.
- **E2 Normalenpreis** (übernommen, kappa E2): Die Normalen (p ∧ q) ⊗ α_ω der Ω spannen A* ⊗ M (Rang 12); U_c = (id ⊗ ℰ)(D_c) = Σ_R R ⊗ R ⊗ M_{R,c}.
- **E3 Zeile H2 (b)** (übernommen, kappa §5 und `opus-14-3-theta-zwei.md` §4, Ansatz 3): π′ = 3, (u, d_Ω, q_Ω) = (0, 0, 1), ein Paket am Punkt P, Z_Q (Nullfarbe 2) und Z_R (Nullfarbe 1) am selben Punkt Q = R ≠ P. Farben 1 und 2 billig kollinear mit k₁ ≠ k₂, K = ⟨k₁, k₂⟩. β = (6, 9, 9), δ = (2, 1, 1), u = (8, 8, 8), Φ(V) = U₀ ⊕ U₁ ⊕ U₂, D₀ ∩ A ⊗ K = 0, U_c = (id ⊗ ℰ)(B_c) und B_c ∩ A ⊗ K = ⟨(P + Q) ⊗ k_c⟩ für c = 1, 2. V ∩ (A ⊗ K)³ wird von ((P+Q) ⊗ k₁)₁, ((P+Q) ⊗ k₂)₂, (0, P ⊗ k₁, P ⊗ k₂) und (0, Q ⊗ k₁, Q ⊗ k₂) aufgespannt, f(K) = 3.
- **E4 Produktzahlen** (übernommen, `opus-14-3-theta.md` §2, Tafel, Zeile (0,0,1)): Im Zweig (0, 0, 1) hat ein Verfahren genau 16 Ω und 53 Y (2β = 48 Paarglieder, drei Paket-Y, Z_Q, Z_R).
- **E5 Paarbasis** (übernommen, kappa E9): Die 69 Produkte bilden eine Basis von R = Π⁻¹(V).
- **E6 Lemma S** (übernommen, kappa E6): f(U) ≤ r − 3j − R(14 − j) für dim U = j; mit E0 ist f₁ = 1.

Bezeichnungen wie in kappa: A = F₂³ mit den Punkten 1, …, 7 als Bitmasken, X = F₂¹⁴, M = F₂⁴, Π((p, q) ⊗ (x, y)) = (p ⊗ x, q ⊗ y, (p + q) ⊗ (x + y)). Ich setze P = 1, Q = 2, also P + Q = 3, und L = {1, 2, 3} für die Gerade durch P und Q.

## 2. Hebung der Kopplungsmodelle über K

Das Kopplungsmodell von kappa sieht nur die ℰ-Bilder. Ein Verfahren braucht aber V selbst. Dieser Abschnitt beschreibt alle V, die zu den Eingängen passen, durch endlich viele Daten.

**Hergeleitet aus E1, E3.** Wähle ein Komplement X′ von K in X. Da ℰ surjektiv ist und dim X = 14 = 2 + 12, bildet ℰ das Komplement X′ isomorph auf A ⊗ M ab. Schreibe x = κ + ξ mit κ ∈ K und ξ = ℰ(x) ∈ A ⊗ M.

1. *Reine Rechte.* Für einen reinen Pfad R ⊗ r gilt ℰ(r) ∈ R ⊗ M (E1). Also liegt W_{R,c} in K ⊕ R ⊗ M.
2. *Graphform.* Der Kern der Projektion W_{R,c} → R ⊗ M ist W_{R,c} ∩ K. Wegen D₀ ∩ A ⊗ K = 0 ist er in Farbe 0 null. Wegen B_c ∩ A ⊗ K = ⟨3 ⊗ k_c⟩ ist er in den Farben 1, 2 null, außer W_{3,1} ∩ K = ⟨k₁⟩ und W_{3,2} ∩ K = ⟨k₂⟩. Also ist W_{R,c} der Graph einer linearen Abbildung λ_{R,c}: M_{R,c} → K, an der Stelle (3, c) mit c = 1, 2 zusätzlich mit k_c:
   W_{R,c} = {λ_{R,c}(α) + T_{R,c} + R ⊗ α : α ∈ M_{R,c}}, T_{3,1} = ⟨k₁⟩, T_{3,2} = ⟨k₂⟩, sonst T = 0.
3. *Farbe 0 an P und Q.* D₀ = B₀ ⊕ ⟨P ⊗ r₀, Q ⊗ z₀⟩ (δ₀ = 2, Rechte r₀ des Pakets, z₀ von Z_Q, Z_R). Weil u₀ = 8 = β₀ + 2, ist das ℰ-Bild der reinen Rechten an P eine Hyperebene M′_{P,0} von M_{P,0}, ebenso an Q. Die Abbildung λ_{P,0} setzt sich durch den K-Anteil von r₀ zu λ̂_{P,0} auf ganz M_{P,0} fort, ebenso an Q mit z₀.
4. *Defektklassen.* Mit den Vektoren aus E3 ist V = B ⊕ ⟨g₁, g₂, g₃⟩ mit g₁ = (P ⊗ r₀, 0, P ⊗ k₂), g₂ = (P ⊗ r₀, P ⊗ k₁, 0), g₃ = (Q ⊗ z₀, Q ⊗ k₁, 0). Ordne einem Element von D₀ × D₁ × D₂ seine Klasse (a, b, s₁, s₂) zu: a, b sind die Koeffizienten von P ⊗ r₀ und Q ⊗ z₀ in D₀/B₀; s₁ ist die Klasse in D₁/B₁ = ⟨P ⊗ k₁⟩ (es gilt Q ⊗ k₁ ≡ P ⊗ k₁, da 3 ⊗ k₁ ∈ B₁); s₂ ebenso in Farbe 2. Die Klassen von g₁, g₂, g₃ sind (1,0,0,1), (1,0,1,0), (0,1,1,0). Also gilt **V/B = {a + b + s₁ + s₂ = 0}**.

Ein *gehobenes Modell* sind die Daten (M_{R,c}, M′_{P,0}, M′_{Q,0}, λ) mit Σ_R dim M_{R,c} ≤ 8 für jede Farbe. Dazu kommt die Bedingung (D): Nach Lemma S mit f₁ = 1 (E6) haben zwei reine Rechte verschiedener Farben am selben Punkt nie denselben Wert. `raum.py` baut aus einem gehobenen Modell den Raum V nach Punkt 4 und rechnet alles Weitere direkt in F₂.

**Nachgerechnet (`hebung.py 8 8 8`, `pruefe_hebung.py`).** Das gehobene Modell ist erfüllbar (CaDiCaL 1.5.3, 48 s). Für das gefundene Modell rechnet `pruefe_hebung.py` in der Standardbibliothek direkt aus V nach: dim V = 27, β = (6, 9, 9), dim D_c = (8, 10, 10), u = (8, 8, 8), D_c ∩ A ⊗ K von den Dimensionen (0, 2, 2), f(K) = 3, f(⟨x⟩) ≤ 1 für alle 16 383 Vektoren x ≠ 0 (Lemma S mit j = 1), Normalenrang 12. Die Kopplungslösung von kappa lässt sich also über K heben, mit allen Eigenschaften aus E3.

## 3. Welche Ω ein gehobenes Modell zulässt

**Hergeleitet.** Sei (p, q) ⊗ (x, y) ein Ω, also p, q linear unabhängig, mit Pfad in V. Nach E1 gibt es ein gemeinsames α. Farbe 0 gibt x = λ̂_{p,0}(α) + p ⊗ α mit α ∈ M_{p,0}. Farbe 1 gibt y = λ_{q,1}(α) + ε k₁ + q ⊗ α mit α ∈ M_{q,1}, wobei ε = 1 nur für q ∈ {P, Q, 3} möglich ist. Farbe 2 verlangt x + y = λ_{p+q,2}(α) + ε′ k₂ + (p + q) ⊗ α mit α ∈ M_{p+q,2}, ε′ = 1 nur für p + q ∈ {P, Q, 3}. Mit

  σ(α) = λ̂_{p,0}(α) + λ_{q,1}(α) + λ_{p+q,2}(α) = σ₀ k₁ + σ₁ k₂

folgt σ₀ = ε, σ₁ = ε′. Die Klasse des Pfades ist (a, b, s₁, s₂) mit a = [p = P und α ∉ M′_{P,0}], b = [p = Q und α ∉ M′_{Q,0}], s₁ = σ₀ für q ∈ {P, Q} und s₁ = 0 sonst, s₂ ebenso mit σ₁ und p + q. Ergebnis, die **Formel (Z)**: Das Ω mit linker Matrix (p, q) und Wert α ist genau dann realisierbar, wenn

1. α ∈ M_{p,0} ∩ M_{q,1} ∩ M_{p+q,2};
2. σ₀ = 0 für q ∉ {P, Q, 3} und σ₁ = 0 für p + q ∉ {P, Q, 3};
3. a + b + s₁ + s₂ = 0.

Alle drei Bedingungen sind linear in α. Die Menge Z_{p,q} der realisierbaren α ist also ein Teilraum.

**Hergeleitet, Injektivität.** Die Abbildung von {(x, y) : (p, q) ⊗ (x, y) ∈ R} nach α ist injektiv. Bei α = 0 liegen x und y in K. Dann liegt p ⊗ x in D₀ ∩ A ⊗ K = 0, also x = 0. Weiter liegen q ⊗ y und (p + q) ⊗ y in D₁ ∩ A ⊗ K ⊆ A ⊗ ⟨k₁⟩ bzw. D₂ ∩ A ⊗ K ⊆ A ⊗ ⟨k₂⟩, also y ∈ ⟨k₁⟩ ∩ ⟨k₂⟩ = 0. Damit ist dim Z_{p,q} die Zahl der unabhängigen Rechten zur linken Matrix (p, q).

**Folgerung (hergeleitet).** Aktive Ω (Klasse ≠ 0) liegen auf L: a = 1 verlangt p = P, s₁ = 1 verlangt q ∈ {P, Q}, s₂ = 1 verlangt p + q ∈ {P, Q}, und wegen der Parität sind mindestens zwei davon 1. Auf jeder anderen Geraden gilt σ = 0, außer auf den beiden Geraden durch 3, wenn 3 die Farbe 1 oder 2 trägt; dort ist eine Koordinate von σ frei.

**Nachgerechnet.** `pruefe_hebung.py` vergleicht für jedes Modell die Menge der (p, q, α) aus der Formel mit der direkten Rechnung: Kern der Pfadabbildung (x, y) ↦ Π((p, q) ⊗ (x, y)) modulo V für alle 63 linken Matrizen. Beide stimmen überein. Die direkte Rechnung bestätigt dabei auch die Form x = κ + p ⊗ α mit α ≠ 0.

## 4. Die Modelle setzen sich nicht fort

**Nachgerechnet (`pruefe_hebung.py`).** Für das gehobene Modell aus §2 spannen die Rang-eins-Elemente von R nur **65 von 69** Dimensionen auf. Im Einzelnen:

- Die Rang-eins-Elemente mit linker Matrix vom Rang eins (Y-Typ) spannen R_Y mit dim R_Y = 53.
- Die Ω-Typen tragen Σ_{(p,q)} dim Z_{p,q} = 14 Richtungen bei, dim R_Ω = 14, und R_Y ∩ R_Ω = 2.
- Die vier fehlenden Dimensionen liegen in τ(A ⊗ K): Der Spann trifft τ(A ⊗ K) nur in τ(3 ⊗ K), und Spann + τ(A ⊗ K) = R (Prüfung (8)). Es fehlt also genau τ(A ⊗ K)/τ(3 ⊗ K).

Kein Verfahren der Länge 69 enthält dieses V. Die fehlenden Richtungen liegen im Kern von id ⊗ ℰ, also unsichtbar für das Kopplungsmodell. Das ist die Information, die nach kappa §5.2 nicht über ℰ läuft.

**Nachgerechnet (`hebung.py 8 8 8 --anzahl=4`, `pruefe_hebung.py`, `run.sh` Block 3).** Vier gehobene Modelle mit paarweise verschiedenen (M, H), das erste davon das Referenzmodell, bestehen alle Prüfungen aus §2. Alle vier haben den Rang-eins-Spann 65 und Σ dim Z ∈ {13, 14}. In allen vieren trifft der Spann τ(A ⊗ K) genau in τ(3 ⊗ K) (Dimension 2), und Spann + τ(A ⊗ K) = R. In der Erkundung hatten zwölf weitere Modelle (zufällige Annahmen an λ, nicht beigelegt) ebenfalls den Spann 65.

## 5. Die fehlende Bedingung: die Ω-Bilanz

**Hergeleitet aus E4, E5 und §3.** Ein Verfahren hat 16 Ω-Produkte (E4), und alle 69 Produkte sind linear unabhängig (E5). Ω-Produkte mit derselben linken Matrix (p, q) haben also unabhängige Rechte. Nach §3 ist ihre Zahl höchstens dim Z_{p,q}. Daraus folgt die **Ω-Bilanz**

  (O)  Σ_{(p,q)} dim Z_{p,q} ≥ 16,

summiert über die 42 linken Matrizen vom Rang zwei. (O) ist eine Bedingung an V, die die K-Anteile λ enthält: Über σ und die Parität hängt Z_{p,q} von λ ab, nicht nur von den M_{R,c}.

**Nachgerechnet.** Die Modelle aus §4 haben Σ dim Z = 13 oder 14 und verletzen (O). Das Kopplungsmodell von kappa (ohne K) erreicht auf der M-Ebene 16 (`../opus-14-3-kappa/`, Modell aus `kopplung.py ohne 8 8 8 --fix`, 21 zulässige Tripel). Die Hebung kostet in diesen Modellen also zwei Richtungen.

**Einordnung.** In den Modellen aus §4 ist dim R_Y = 53, genau die Zahl der Y-Produkte aus E4. Dort sind die Y-Richtungen also schon voll ausgeschöpft. Die Ω-Produkte müssen dann 16 Richtungen außerhalb von R_Y bringen. Die Modelle haben 14 Ω-Richtungen, davon 12 außerhalb von R_Y. (O) ist die schwächste Form dieser Forderung, weil sie nur die Ω-Richtungen zählt und nicht, ob sie zusammen mit R_Y ganz R aufspannen. Eine schärfere Form steht in §7.

## 6. Rechnung mit der Ω-Bilanz

`hebung.py` nimmt (O) mit der Option `--omega=16` auf. Gezählt wird über führende Bits: Ein Teilraum der Dimension d hat Elemente mit genau d verschiedenen führenden Bits. Die Variable eines Ω ist nur eine Implikation in Richtung „realisierbar“. Deshalb kann die Zählung keine Dimension erfinden. `cpsat_hebung.py` stellt dasselbe Modell an OR-tools CP-SAT. Die Schranken Σ dim M_{R,c} ≤ 8 und (O) gehen dort als lineare Nebenbedingungen ein statt als Zählerklauseln.

**Nachgerechnet, Kontrollen.**
- Ohne (N) ist (O) sofort erfüllbar (`--omega=16 --ohne-n`, unter 1 s, `run.sh` Block 4). Das Modell hat Σ dim Z = 16, aber Normalenrang 6, und `pruefe_hebung.py` lehnt es ab. Die Spannung liegt also zwischen (O) und (N).
- Mit (N) und der schwächeren Forderung Σ dim Z ≥ 14 findet der Löser schnell Modelle: CaDiCaL im Fall (1, 1, 0) der Normalform in 14 s, CP-SAT mit `--norm --norm-gl` in 28 s, CP-SAT im Fall (1, 1, 0) in `run.sh` Block 5. Sie bestehen die Prüfung, Spann 65.
- **Hyperebenenbedingung auf der M-Ebene (`kappa_hyperebene.py`, `run.sh` Block 2b).** Das Kopplungsmodell von kappa hat auf der M-Ebene Σ dim Z = 16. Der K-freie Teil von (Z) besagt: α ∉ M′_{P,0} ist bei p = P nur für q ∈ {Q, 3} zulässig, ebenso an Q. Damit fällt dieses Modell für jede Wahl von (P, Q) und der beiden Hyperebenen auf höchstens 14. Schon der K-freie Teil der Hebung kostet hier also zwei Richtungen.

**Nicht entschieden.** Ob (Z), (D), (N) und (O) zusammen bei (8, 8, 8) erfüllbar sind, hat keiner dieser Läufe entschieden:

| Lauf | Modell | Löser, Zeit | Ergebnis |
|---|---|---|---|
| `hebung.py 8 8 8 --omega=16` | gehoben | CaDiCaL 1.5.3, 1700 s | keine Antwort |
| dazu `--norm` | gehoben, λ_{R,0} = 0 für R = 1, 2, 4 | CaDiCaL, nach 6 min abgebrochen | keine Antwort |
| dazu `--norm --norm-gl` | gehoben, beide Symmetriebrechungen | CaDiCaL, nach etwa 23 min abgebrochen | keine Antwort |
| Fälle (1,1,0), (1,1,1) von `--gl-fall` | gehoben, einzelne Normalformfälle | CaDiCaL, je 16 min, abgebrochen | keine Antwort |
| Fall (1,1,0) | gehoben | CaDiCaL 1.9.5, 9 min, abgebrochen | keine Antwort |
| `cpsat_hebung.py --omega=16 --norm --norm-gl` | gehoben | CP-SAT, 4 Threads, 1600 s | UNKNOWN |
| dazu `--lemma-s --lp` | gehoben, mit Lemma S (kappa §5.2) und LP-Schranken | CP-SAT, 2 Threads, 1600 s | UNKNOWN |
| `--omega=15` | gehoben | CaDiCaL 2,5 min bzw. Fall (1,1,0) 100 s, abgebrochen | keine Antwort |
| `--frei-k --ohne-d --omega=16` | M-Ebene mit Hyperebenenbedingung, ohne λ | CaDiCaL 11 min, abgebrochen; CP-SAT 1500 s, auch mit `--lemma-s` | keine Antwort / UNKNOWN |
| `--frei-k --ohne-d --max` | M-Ebene, Σ dim Z maximieren | CP-SAT, 2 Threads, 600 s | bestes gefundenes 14, Schranke 43 |

Die Symmetriebrechungen verlieren keine Lösung (§7, Symmetrien). Die Fälle von `--gl-fall` überdecken zusammen `--norm-gl`.

**Beobachtung zu (D), nachgerechnet.** (D) vergleicht nur reine Rechte. Lemma S mit j = 1 verbietet mehr. Im Kontrollmodell ohne (N) liegt für x = k₁ + Q ⊗ f₀ = z₀ neben dem reinen (0, Q ⊗ x, 0) auch (Q ⊗ z₀, 0, Q ⊗ x) in V. Das ist g₃ plus (0, Q ⊗ k₁, Q ⊗ k₂) plus ein reiner Vektor der Farbe 2. Also ist f(⟨x⟩) = 2. Für einen Unerfüllbarkeitsschluss schadet eine zu schwache Bedingung nicht. Jedes Modell prüft `pruefe_hebung.py` ohnehin direkt an allen 16 383 Vektoren.

**Ergebnis dieses Abschnitts.** Die Bilanz (O) ist eine notwendige Bedingung, die alle gerechneten Modelle verletzen. Ob sie mit (N) zusammen erfüllbar ist, bleibt offen. Damit ist keine der drei Zeilen entschieden.

## 7. Was ein Verfahren zusätzlich bräuchte

**Hergeleitet aus E2–E5.** Die Ω-Bilanz zählt nur Richtungen. Was ein Verfahren darüber hinaus braucht, sieht man im Quotienten nach K. Sei R_K = R ∩ A² ⊗ K², dim R_K = 6 + f(K) = 9 (τ(A ⊗ K) und ein Schnitt über V ∩ (A ⊗ K)³). Sei R̄ der Produktraum nach Quotientieren der Rechten mit K, dim R̄ = 24 + 36 = 60.

1. *Produkte über K.* Ein Produkt mit beiden Rechten in K liegt in R_K. Ein Ω tut das nach §3 nie. Sei k die Zahl dieser Produkte. Liegen etwa die reinen Pfade (3 ⊗ k₁)₁ und (3 ⊗ k₂)₂ in der reinen Basis, so gehören ihre vier Paarglieder dazu, etwa (0, 3) ⊗ (k₁, k₁) und (3, 3) ⊗ (0, k₁) mit der Differenz τ(3 ⊗ k₁). Dazu kommt das Paket-Y mit Nullfarbe 0, Rechte (k₁ + k₂, k₁).
2. *Relationen im Quotienten.* Die übrigen 69 − k Produkte spannen R̄ auf. Sie haben also 9 − k unabhängige Relationen. Jede Relation T hebt sich zu einem Element z_T von R_K, der Summe der beteiligten Produkte. Die z_T bilden zusammen mit den k Produkten über K eine Basis von R_K.
3. *Ω-Anteil.* Die Normalenabbildung tötet alle Y- und Paarprodukte (E2). Der Ω-Anteil jeder Relation ist deshalb eine Relation Σ_{t ∈ T} n_t ⊗ α_t = 0 unter den Normalen der 16 Ω. Weil diese den Rang 12 haben, gibt es davon genau 4.

**Nachgerechnet** (`pruefe_hebung.py`, Prüfung (8)): In allen gerechneten Modellen trifft der Rang-eins-Spann τ(A ⊗ K) nur in τ(3 ⊗ K). Für ein Verfahren mit einem solchen V müssten die z_T also τ(A ⊗ K) modulo τ(3 ⊗ K) erzeugen, vier Dimensionen.

**Vermutet.** Die genaue Bedingung lautet: Die Hebungen der vier Normalenrelationen der 16 Ω tragen vier unabhängige Klassen in τ(A ⊗ K)/τ(3 ⊗ K). Dafür fehlt mir zweierlei. Erstens: Die Relationen, deren Ω-Anteil leer ist, liefern nichts Neues. Das wäre etwa gezeigt, wenn die projizierten Y-Produkte in R̄ unabhängig sind; in Modellen der Erkundung war dim R̄_Y = 48 (Rechnung nicht beigelegt), allgemein habe ich es nicht gezeigt. Zweitens: Der Y-Anteil einer Hebung trifft τ(A ⊗ K) nur in τ(3 ⊗ K). Der K-Anteil einer Klasse hängt über x = λ̂_{p,0}(α) + p ⊗ α und y = λ_{q,1}(α) + ε k₁ + q ⊗ α von den λ ab, ebenso über den Y-Anteil. Eine Kodierung dieser Bedingung habe ich nicht gebaut.

**Symmetrien der Modelle (hergeleitet).** Die folgenden Operationen führen gehobene Modelle in gehobene Modelle über und erhalten jede Bedingung aus §§2–5:

- GL(M), auf X = K ⊕ A ⊗ M als id ⊕ (id ⊗ g);
- die Wahl des Komplements, x ↦ x + φ(ξ) mit φ: A ⊗ M → K, also λ_{R,c}(α) ↦ λ_{R,c}(α) + φ(R ⊗ α). Dabei ändert sich σ nicht, denn φ(p ⊗ α) + φ(q ⊗ α) + φ((p + q) ⊗ α) = 0;
- die Vertauschung P ↔ Q (ein Element von GL(A), das 3 festhält; r₀ ↔ z₀);
- die Vertauschung der Farben 1 ↔ 2 mit k₁ ↔ k₂ (an Paaren (p, q) ↦ (p, p + q), (x, y) ↦ (x, x + y)).

`hebung.py` bricht die ersten beiden, ohne Lösungen zu verlieren (Optionen `--norm`, `--norm-gl`): λ_{R,0} = 0 für R = 1, 2, 4, und (M_{P,0}, M_{Q,0}) in der Normalform eines Paars von Teilräumen.

**Die gefundenen Modelle bis auf Symmetrie (nachgerechnet, Erkundung).** Die vier Modelle aus `run.sh` Block 3 haben dasselbe Dimensionsprofil (dim M_{R,c}) = (2,1,2,0,0,0,3 | 0,2,1,2,0,3,0 | 2,0,1,1,3,0,1). Sie unterscheiden sich nur in einzelnen Teilräumen und in λ. Ein CP-SAT-Modell der Erkundung (`--omega=14 --norm --norm-gl`) hat ein anderes Profil. Gemeinsam ist diesen fünf: dim M_{P,0} = 2 und dim M_{Q,0} = 1, Σ dim Z ∈ {13, 14}, Normalenrang 12, Spann 65, und es fehlt genau τ(A ⊗ K)/τ(3 ⊗ K). Realisierbare Ω gibt es in allen fünf auf L und auf allen anderen Geraden außer {2, 4, 6}. Eine vollständige Klassifikation der Bahnen habe ich nicht gerechnet.

## 8. Gescheiterte Ansätze

In diesem Auftrag liefere ich genau eine Datei. Die gescheiterten Ansätze stehen deshalb hier und nicht in `versuche/`.

1. **Unerfüllbarkeit von (O) und (N) mit CDCL.** Siehe §6, Tafel: CaDiCaL ohne und mit Symmetriebrechung, Würfel nach der Normalform von (M_{P,0}, M_{Q,0}), zweite CaDiCaL-Fassung. Woran es scheiterte: Keine Antwort in 1700 s. Vermutlich muss der Beweis zählen (Σ dim Z ≤ 15), und das kann Klausellernen schlecht. Lehre: Bei Zählschranken über Teilraumdimensionen trägt die führende-Bits-Kodierung als Erfüllbarkeitstest, nicht als Unerfüllbarkeitsbeweis.
2. **CP-SAT mit linearen Schranken.** Dasselbe Modell mit nativen Zählern, dazu Lemma S auf ℰ-Urbildern und die redundanten Schranken „Pivots von Z_{p,q} ≤ dim M an jeder der drei Stellen“. Woran es scheiterte: UNKNOWN nach 1600 s. Die LP-Schranke bleibt beim Maximieren bei 43 stehen und ist damit weit über 16. Lehre: Die LP-Relaxation sieht die Kopplung über gemeinsame α nicht.
3. **Relaxation auf die M-Ebene mit Hyperebenenbedingung.** Gehofft war, dass schon die K-freie Bedingung (O) verletzt. Für das Modell von kappa trifft das zu (16 → 14). Allgemein blieb die Frage offen (§6). Lehre: Die Hyperebenenbedingung ist stark und billig. Sie sollte zuerst gezeigt werden, wenn jemand die Bilanz von Hand angeht.
4. **Handschranke über Lemma S.** Nach kappa §5.2 (S) liegt jedes α in höchstens sechs Stellen (c, R). Dann gibt es höchstens 4 linke Matrizen mit α ∈ Z_{p,q}; das Maximum liegt bei der Verteilung (2, 2, 2) über die Farben. Woran es scheiterte: Das begrenzt nur die Zahl der Tripel und nicht die Summe der Dimensionen unter 16.
5. **Übertragung auf H3b.** Dort hat ein Verfahren 17 Ω (`opus-14-3-theta.md` §2). Die Bilanz hieße Σ dim Z ≥ 17. Woran es scheiterte: Die Injektivität aus §3 benutzt D₀ ∩ A ⊗ K = 0 und die Lage von K in den Farben 1, 2 aus H2 (b). In den H3b-Zeilen ist ein Ω mit beiden Rechten in K nicht ausgeschlossen, also zählt dim Z nicht jedes Ω. Eine Hebung wie in §2 bräuchte die Defektstruktur von π′ = 4 mit zwei Paketen. Die habe ich nicht aufgestellt.

## 9. Reproduktion

Ordner `opus-14-3-acht/`. Programmcode englisch, Ausgaben teils deutsch.

- `gf2.py`, `raum.py` (Standardbibliothek): Lineare Algebra über F₂; Aufbau von V aus einem gehobenen Modell nach §2, Punkt 4; Rang-eins-Spann über alle 63 linken Matrizen.
- `hebung.py` (python-sat): das gehobene Modell mit (B), (D), (Z), (N) und den Optionen `--omega`, `--ohne-n`, `--frei-k`, `--ohne-d`, `--lemma-s`, `--norm`, `--norm-gl`, `--gl-fall`, `--anzahl`, `--falsch=paritaet`.
- `cpsat_hebung.py` (python-sat und ortools): dasselbe Modell für CP-SAT, mit nativen Zählern; Optionen `--lp`, `--max`.
- `pruefe_hebung.py` (Standardbibliothek): die unabhängige Prüfung (1)–(8) eines Modells direkt aus V, mit den Gegenproben `--falsche-formel` und `--erwarte-voll`.
- `kappa_hyperebene.py` (Standardbibliothek): die Hyperebenenbedingung am Modell von kappa.
- `modell-888.txt`, `kappa-modell-888.txt` und die Referenzdateien `*-referenz.txt`.

`run.sh` (POSIX sh, Exit-Code 0 nur bei Erfolg, auch mit `PYTHONSAFEPATH=1`) prüft:

- Block 1: das Referenzmodell, Spann 65 < 69, die fehlenden Richtungen in τ(A ⊗ K). Gegenproben: Eine umgedrehte Parität in (Z) und ein verändertes λ werden erkannt (Standardbibliothek, unter 1 s).
- Block 2: ein neu gerechnetes gehobenes Modell, zeichengleich mit der Referenz, und seine Prüfung.
- Block 2b: das Modell von kappa (`../opus-14-3-kappa/kopplung.py ohne 8 8 8 --fix`, unverändert aufgerufen, zeichengleich) und die Hyperebenenbedingung, 16 → 14.
- Block 3: vier gehobene Modelle, alle mit Spann 65 und Spann + τ(A ⊗ K) = R, Ausgabe zeichengleich.
- Block 4: die Kontrolle ohne (N). (O) ist erfüllbar, das Modell wird am Normalenrang abgelehnt.
- Block 5: Mit (N) und Σ dim Z ≥ 14 findet CP-SAT ein Modell, das die Prüfung besteht.

Fehlen python-sat oder ortools, legt `run.sh` ein venv unter `$TMPDIR` an. Dort installiert es python-sat 1.9.dev27 und ortools 9.15.6755 mit pip, ohne geerbtes `PIP_TARGET`, und ruft dessen `bin/python` auf. Ein Gesamtlauf mit frischem venv dauerte 143 s. Die Läufe aus der Tafel in §6 sind nicht in `run.sh`, weil sie ohne Ergebnis endeten.

## 10. Gelesen, Offenlegung, Verbrauch

**Gelesen:** `CLAUDE.md`, `auftrag-opus-14-3-acht.md`, `opus-14-3-kappa.md` (ganz) mit `opus-14-3-kappa/kopplung.py`, `pruefe_modell.py`, `run.sh`, `kontrollen-referenz.txt`; `opus-14-3-h3.md` (§§0–3); `opus-14-3-theta.md` (§§1–2 und die Hängestellen); `opus-14-3-theta-zwei.md` (§§1–4); `erkundung/moonshots/3213-fanokern/fable-beweisarchitektur-m13.md`, `chatgpt-13-3-pi-drei.md`, `chatgpt-13-3-pi-vier.md` (§§1–3), `opus-13-3-pi-drei-quotient.md`; aus `versuche/` die Datei `README.md`, `V-O133-gleichheitsfaelle-sat.md`, `V-M17-kopplungszaehlung.md`, `V-VH-ersparnis-eins.md`.

**Offenlegung.** Die Arbeit lief über zwei Kontextabschnitte. Die Herleitungen in §§2–3 und §7 habe ich im zweiten Abschnitt neu aufgeschrieben und gegen die Programme gehalten. Zwei Aussagen aus dem ersten Abschnitt habe ich abgeschwächt. Dass dim R_Y ≤ 53 allgemein gilt, ist nur für die gerechneten Modelle belegt, und (O) braucht es nicht. Die genaue Form der Bedingung in §7 steht als vermutet. Das Kopplungsmodell von kappa habe ich als Eingang der Rechnung in §6 nicht verändert, nur sein Modell gelesen. Aus dem Projektgedächtnis war nichts eingeblendet, und ich habe nichts hineingeschrieben. `PROTOKOLL.md`, `STATUS.md` und `LOG.md` habe ich nach meinen Aufzeichnungen nicht gelesen; der Auftrag nannte `CLAUDE.md` und die Auftragsdatei. Für die Rechnungen habe ich `python-sat` 1.9.dev27 und `ortools` 9.15.6755 mit pip in ein venv installiert.

**Verbrauch:** keine Subagenten, keine Fremdmodell-Anfragen. Rechenblöcke, jeder unter 30 Minuten, teils parallel auf vier Kernen:
- Hebung, Prüfungen und Analysen der Modelle: je Sekunden bis 2 Minuten; zwölf Modelle der Erkundung zusammen wenige Minuten;
- die Läufe aus der Tafel in §6: CaDiCaL bis 1700 s, CP-SAT 1600 s, 1600 s, 1500 s, 1500 s und 600 s, die übrigen abgebrochen nach 2 bis 23 Minuten;
- Kontrollen zu Σ dim Z ≥ 14 und `kappa_hyperebene.py`: Sekunden;
- drei Gesamtläufe von `run.sh`: Der erste brach ab, weil `pruefe_hebung.py` unter `PYTHONSAFEPATH` seinen Ordner nicht fand (danach behoben); der zweite dauerte 135 s ohne Block 5, der dritte 143 s.
