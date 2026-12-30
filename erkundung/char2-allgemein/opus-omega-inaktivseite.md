Außerhalb der Stufen, ungeprüft, kein Status.

# (1, 1, 1) bei m = 14: die u = 1-Register gegen N6Ω und SLOT, und die Inaktivseite

Auftragsnummer: `opus-omega-inaktivseite` (Auftrag: `erkundung/char2-allgemein/auftrag-opus-omega-inaktivseite.md`). Lesestand: `main` bei 3c2b60d (Merge #2213). Programme und Referenzen: `erkundung/char2-allgemein/opus-omega-inaktivseite/`. Gescheiterte Ansätze: `versuche/V-OOI-omega-inaktivseite.md`.

Verbrauch: keine Subagenten, keine Fremdmodell-Anfragen. Rechenzeit: `run.sh` braucht etwa 40 Sekunden. Die Suchläufe nach Gegenmodellen dauerten je höchstens 5 Minuten.

Kennzeichnung: **[H]** hergeleitet (hier, ohne fremde Prüfung), **[N]** nachgerechnet (Programm im Ordner), **[Ü]** übernommen (mit Quelle), **[V]** vermutet. **[NΩ]** markiert Schlüsse, die am Bericht `opus-omega-normalenquotient.md` hängen. Dieser Bericht ist nicht gegengelesen. R₂(14) ist kein Eingang.

Kurznamen: NR = `chatgpt-f2-normalen-relationspreis.md` (Normalen-Bericht), GNR = `opus-gegenlesung-normalen-relationspreis.md` (meine Gegenlesung dazu), NΩ = `opus-omega-normalenquotient.md`, AGU = `antigravity-14-3-h6-u-eins-zwei.md`, AG2 = `antigravity-14-3-h6-u-eins-zwei-rest.md`, GAG = `opus-gegenlesung-h6-antigravity.md` (Gegenlesung von AGU und AG2), OBU = `opus-14-3-h6-budget.md`.

## 0. Ergebnistafel

| Nr. | Aussage | Belegart | Geltungsbereich |
|---|---|---|---|
| 1 | **Satz Σ (genaue Normalensumme).** Bei m = 14, β = 25 und Relationsdimension ρ′ gilt D_N = Σ_n ρ_n − 2 − 4ρ′. Dabei ist ρ_n die Dimension der Relationen zwischen den gesättigten reinen Rechten an den vier Punkten außerhalb ker n. Auf der Inaktivseite gilt genauso Σ_n d_n^in = 7j − 4b′_in + Σ_n r_n^in. | [H], an 400 Zufallsmodellen [N] | jede Lage; braucht keine Referenzeigenschaft |
| 2 | **Slotform als Relationszahl.** Aus Satz Σ folgt Σ_n d_n^in + 7v − 4s = Σ_n r_n^in − 2 − 4ρ′_in. N6Ω mit SLOT heißt also **Σ_n r_n^in ≤ 8 + 4ρ′_in**, in jeder Lage (j, s) gleich. | [H]; [NΩ] | (1, 1, 1), π′ = 2 |
| 3 | **Zuordnung der Registerzeilen.** Eine Maskenzeile trägt keine Inaktivdaten. Ihre Übersetzung hängt nur an ihrer ρ′-Klasse (mnew). Für ρ′ = 0 gibt es 113 zulässige Tupel (κ, dim ker T, j, b), für ρ′ = 1 bei AGU 317 und bei AG2 314. Die Schwelle τ = 7 − 7v + 4s für Σ d_n^in liegt überall zwischen 2 und 27. | [H], [N] (`register.py`) | AGU: 16 686 Masken in 27 Zeilenklassen; AG2: 14 274 Masken in 15 Zeilenklassen |
| 4 | **Entscheidung zu Punkt 1.** **Keine** Zeile der u = 1-Register fällt durch N6Ω und SLOT allein. Jede Zeile enthält das Tupel (j, s) = (14, 0) mit Schwelle 7, und die Schwelle ist nirgends ≤ 0. Ein Ausschluss braucht eine Inaktiv-Untergrenze Σ_n r_n^in ≥ 9 (bei ρ′_in = 0). | [H], [N]; [NΩ] | beide Register |
| 5 | **Punkt 2: keine Inaktiv-Untergrenze.** Drei Ansätze tragen nicht: Klein übertragen, Punktrelation, Zählung über Projektionen. Die Klein-Schranke erreicht τ in keinem der 113 + 317 Tupel. | [H], [N] | ρ′ = 0 und ρ′ = 1 |
| 6 | **Gegenmodell A.** 11 Inaktive, j = 14, b = 25, s = v = 0, ρ′ = 0, B^E direkt, K4, kein Nullwert, f₁ = 1, f₂ = 3, ker T = 0. Es hat **Σ d_n^in = 1** bei Schwelle 7 und besteht die Lockerung CΩ in **allen 828** Referenzlagen mit d_n ≤ i_n. Die Modelle B (j = 14, s = 1: Σ d^in = 4, Schwelle 11) und C (j = 13, s = 2: Σ d^in = 3, Schwelle 8) liegen ebenso darunter. | [N] | Inaktivseite bei u = 1, ρ′ = 0 |
| 7 | **Hängestelle.** Bei ρ′ = 0 hat die Inaktivseite allein keine Untergrenze, die mit N6Ω zusammen etwas schließt. Es fehlt die Brücke von den aktiven Masken zu den Inaktivdaten (wie OBU §7). Nach der Abbruchregel höre ich auf. | [H], [N] | Restregister nach AG2 (alle Zeilen ρ′ = 0) |
| 8 | **Nebenbefund zu ρ′ = 1.** In der Form von NR §4.1 (unter Lemma K, das nur bei u = 0 hergeleitet ist) erreicht die Klein-Schranke in 8 der ρ′ = 1-Tupel die Schwelle. Die Rechnung gibt NRs drei Fall-I-Werte (5, 8, 3) wieder. Für die Register ändert das nichts, weil AG2 alle ρ′ = 1-Zeilen schon anders ausschließt. | [H], [N], bedingt | ρ′ = 1, ρ′_in = 1 |
| 9 | **Punkt 3 (N0 für Y + Ω):** nicht begonnen, weil Punkt 2 nicht steht. | – | – |

## 1. Rahmen

**[Ü]** (AGU §2, AG2 §2, NR §§1–3, NΩ §1.) A = F₂³, X = F₂¹⁴, E = A⊗X, β = 25, dim V = 27, D = V/B ≅ F₂², π′ = 2. Beim Tupel u = 1 ist (u, dΩ, q) = (1, 1, 1), |Ω| = 18, und die Referenzbasis besteht aus einer Y- und einer Ω-Referenz. Die gesättigten Gruppen sind W′_{c,P} = {x : P⊗x ∈ B_c}. G′ = ⊕_{c,P} W′_{c,P} hat die Dimension β + ρ′. Die Summenabbildung s: G′ → X ist surjektiv mit Kern J′ der Dimension 11 + ρ′. Inaktive Ω_i haben linke Werte (p_i, q_i) auf der Geraden ℓ_i = ker n_i und Rechte a_i, b_i. Ihre drei reinen Pfade sind p_i⊗a_i, q_i⊗b_i, (p_i + q_i)⊗(a_i + b_i). X_in ist der Spann der inaktiven Rechten, j = dim X_in, v = 14 − j. G′_in ist die Summe der von Inaktiven erzeugten Gruppen, b′_in = dim G′_in, b_in = dim B_in^E = b′_in − ρ′_in, s = 25 − b_in. T bildet die Dreiecke der Inaktiven nach J′_in = J′ ∩ G′_in ab.

**[Ü]** (NR §3, §1.1.) W_n = (n⊗id)(B^E) = Σ_{c, n(P)=1} W′_{c,P}, d_n = dim X/W_n, D_N = Σ_n d_n. (SLOT): D_N ≥ Σ_n d_n^in + 7v − 4s.

**[Ü, NΩ]** (NΩ Satz N6Ω.) Bei (1, 1, 1), π′ = 2 gilt in der Normalen-Lockerung D_N ≤ 6, ohne Schranke an b_N.

**[Ü]** Die u = 1-Register: AGU `ref/t1_kmc_u1.txt` (16 686 Masken, ρ′-Klassen 0 und 1, κ₀ ≤ 11 bzw. ≤ 13) und AG2 `ref/t1p_kmc_u1.txt` (14 274 Masken, nur ρ′ = 0, κ₀ ≤ 11). Die 936 Masken bei θ = 2, n = 2 aus AGU sind dort die Zeilen mit mnew = 2 (nur ρ′ = 1). AG2 schließt sie aus. GAG §2 hat AG2 gegengelesen: Satz P trägt mit einer Präzisierung, die keine Zahl ändert, und Satz 3 trägt.

## 2. Satz Σ: die Normalensumme als Relationszahl

### 2.1 Aussage und Beweis [H]

Für eine Normale n sei G′^{(n)} = ⊕_{c, n(P)=1} W′_{c,P} (vier Punkte, alle Farben) und ρ_n = dim(J′ ∩ G′^{(n)}). Auf der Inaktivseite sei G′^{(n)}_in entsprechend und r_n^in = dim(J′_in ∩ G′^{(n)}_in).

**Satz Σ.**

    (Σ)     D_N = 7m − 4(β + ρ′) + Σ_n ρ_n,               bei m = 14, β = 25:  D_N = Σ_n ρ_n − 2 − 4ρ′,
    (Σin)   Σ_n d_n^in = 7j − 4b′_in + Σ_n r_n^in.

**Beweis.** W_n ist das Bild von G′^{(n)} unter s, also dim W_n = dim G′^{(n)} − ρ_n. Jeder Punkt P liegt an genau vier Normalen außerhalb ker n. Daher gilt Σ_n dim G′^{(n)} = 4 dim G′ = 4(β + ρ′). Summieren von d_n = m − dim W_n gibt (Σ).

Für (Σin) braucht man d_n^in = j − dim W_n^in mit W_n^in = Σ_{c, n(P)=1} W′^{in}_{c,P}. Nach (Nin) ist d_n^in die Dimension von X_in modulo dem Spann der Rechten der Inaktiven mit n_i ≠ n. Dieser Spann ist W_n^in. Eine Inaktive mit n_i ≠ n hat zwei ihrer drei Punkte außerhalb ker n, und ihre Rechten dort erzeugen a_i und b_i (NR §1.1). Umgekehrt hat eine Inaktive mit n_i = n alle drei Punkte in ker n und trägt nichts zu W_n^in bei. Der Rest geht wie bei (Σ), mit G′_in statt G′. ∎

**[H] Folgerung (Slotform).** Mit v = 14 − j und s = 25 − b′_in + ρ′_in gibt (Σin)

    Σ_n d_n^in + 7v − 4s = Σ_n r_n^in − 2 − 4ρ′_in.

Die Slotform Σ d_n^in + 7v − 4s ≤ 6 aus NΩ §5.1 heißt also **Σ_n r_n^in ≤ 8 + 4ρ′_in [NΩ]**. Die Lage (j, s) fällt dabei heraus. Die Schwelle für eine Inaktiv-Untergrenze ist für alle Zeilen dieselbe Relationszahl: 9 bei ρ′_in = 0, 13 bei ρ′_in = 1.

**[H] Bemerkung.** Satz Σ benutzt weder die Referenzen noch θ oder die Masken. Er zeigt, woher eine Untergrenze für D_N kommen muss: aus **Relationen der reinen Rechten, die eine ganze Gerade ker n meiden**. Ein Inaktiv-Dreieck liegt nie in G′^{(n)}, denn jede Gerade trifft ker n. Erst Summen von Dreiecken, deren Anteile auf ker n sich über lokale Codes aufheben, tragen zu r_n^in bei.

### 2.2 Nachrechnung [N]

`identity.py 1 400` prüft (Σin) an 400 zufälligen Inaktivmodellen (κ = 3 bis 11, zufällige lokale und freie Relationen, ohne Zulässigkeitsfilter). Ergebnis: 400 von 400 erfüllen die Identität. Die absichtlich verfälschte Fassung mit 3b statt 4b (`--false`) scheitert an allen 100 Proben.

## 3. Punkt 1: die Registerzeilen in (j, s, v, Σ d_n^in)

### 3.1 Herleitung der Zuordnung [H]

Eine Zeile der u = 1-Register ist eine Klasse (θ, δ, n, mnew) von Masken. Die Masken beschreiben die aktive Seite: Labeltyp, Punktkapazitäten, KMC und UC1. Sie enthalten **keine** Angabe über die Inaktiven. Das einzige, was eine Zeile über die Inaktivseite sagt, ist ihre ρ′-Klasse (Bit 0 von mnew: ρ′ = 0; Bit 1: ρ′ = 1) mit der zugehörigen Schranke κ₀max. Deshalb übersetze ich jede Zeile in die Menge der **zulässigen Inaktivtupel** ihrer ρ′-Klassen. Ein Tupel (κ, k₀, j, b′_in, ρ′_in) ist zulässig, wenn gilt:

1. κ ≤ κ₀max (ρ′ = 0: 11 nach AGU §3; ρ′ = 1: 13 nach AGU Satz 2, 12 nach AG2 Satz 3) [Ü];
2. j ≤ min(14, 2κ), b′_in ≤ β + ρ′ = 25 + ρ′, ρ′_in ∈ {0, ρ′};
3. Lemma S: b_in = b′_in − ρ′_in ≤ f_j (f_j ≤ 2j − 1 bis j = 11, f₁₂ ≤ 22, f₁₃ ≤ 24, f₁₄ ≤ 27; AG2 §2 zur Lesart b_in) [Ü];
4. dim J′_in = b′_in − j liegt zwischen rank T = κ − k₀ und dim J′ = 11 + ρ′ [H];
5. k₀ = dim ker T: 0 bei κ ≤ 8, höchstens 1 bei κ ≤ 13 (Satz D, Griesmer g(1, 9) = 9, g(2, 9) = 14) [Ü];
6. K4 mit direktem B^E: B_in^E ⊕ C_in ⊂ A⊗X_in, also b_in + κ ≤ 3j [H aus Ü];
7. b′_in = 3κ − Tot′ mit Tot′ ≥ k₀, also b′_in ≤ 3κ − k₀ [H];
8. ausgeschlossen bei ρ′ = 0: (j, b_in) = (13, 24) (AGU §3.3, Q_z) [Ü].

Für jedes zulässige Tupel gilt s = 25 − b_in, v = 14 − j und τ = 7 − 7v + 4s. Die Lage fällt durch N6Ω und SLOT genau dann, wenn Σ d_n^in ≥ τ. Mit nichts als Σ d_n^in ≥ 0 fällt eine Zeile genau dann, wenn τ ≤ 0 für alle ihre Tupel gilt.

### 3.2 Ergebnis [N]

`register.py` (`ref/register.txt`) liest die beiden Registerdateien und gibt je Zeilenklasse die Tupel und die kleinste Schwelle aus.

| Register | ρ′-Klasse | zulässige Tupel | j | τ min … max | kleinste Schwelle bei |
|---|---|---:|---|---|---|
| AGU, AG2 | ρ′ = 0 | 113 | 0 … 14 | 2 … 23 | (κ, j, b, s, v) = (7, 11, 21, 4, 3) |
| AGU | ρ′ = 1 (κ ≤ 13) | 317 | 0 … 14 | 2 … 27 | ebenso, ρ′_in = 0 |
| AG2 | ρ′ = 1 (κ ≤ 12) | 314 | 0 … 14 | 2 … 27 | ebenso |

Auszug der Schwellen bei ρ′ = 0 für die großen j (die kleinste für jedes Paar (j, s)):

| j | s | v | τ (Σ d_n^in ≥) | dasselbe als Σ_n r_n^in ≥ |
|---:|---:|---:|---:|---:|
| 14 | 0 | 0 | 7 | 9 |
| 14 | 1 | 0 | 11 | 9 |
| 13 | 2 | 1 | 8 | 9 |
| 12 | 3 | 2 | 5 | 9 |
| 11 | 4 | 3 | 2 | 9 |

**[H]+[N] Entscheidung.** Keine der 27 Zeilenklassen von AGU (16 686 Masken) und keine der 15 Zeilenklassen von AG2 (14 274 Masken) fällt durch N6Ω und SLOT allein. Das Tupel (j, s) = (14, 0) mit b = 25, κ = 11 ist in jeder ρ′ = 0-Zeile zulässig (AGU §6 nennt es selbst als Rest), seine Schwelle ist 7 > 0. Dasselbe sagt NΩ §5.2 über Lemma S. Hier ist es für jede Zeile einzeln gerechnet und durch Satz Σ auf eine Zahl gebracht: Eine Zeile fällt genau dann, wenn jedes ihrer Inaktivmodelle Σ_n r_n^in ≥ 9 + 4ρ′_in hat [NΩ].

**[Ü] Zu den ρ′ = 1-Zeilen.** Die Zeilen mit mnew = 2 (bei AGU 936 Masken bei θ = 2, n = 2 und 900 bei θ = 3, n = 2) und der ρ′ = 1-Anteil der Zeilen mit mnew = 3 sind nach AG2 §6 schon durch Satz 3, Satz P und KMC ausgeschlossen. GAG hat das gegengelesen. N6Ω und SLOT schließen sie ohne Inaktiv-Untergrenze ebenfalls nicht aus (Schwelle ≥ 2).

## 4. Punkt 2: Untergrenze für Σ d_n^in bei u = 1

Nach §3 bleiben alle Zeilen des Restregisters bei ρ′ = 0. Gesucht ist also eine Untergrenze Σ_n r_n^in ≥ 9, gleichbedeutend Σ d_n^in ≥ τ.

### 4.1 Ansatz 1: Klein übertragen [H], [N]

NR §4.1 schreibt K = ker(F₂^{2κ} → X_in) = K_loc + (Zusatz). Nach (Nin) ist Σ_n d_n^in = 2κ − Σ_n rank pr_{I_n} K. Ein Vektor eines lokalen Codes L_{c,P} sitzt auf Inaktiven mit P in ihrer Geraden und berührt höchstens drei Normalen. Ein Zusatzvektor berührt höchstens sieben. Allgemein gilt also

    Σ_n d_n^in ≥ 2κ − min(2κ, 3 Tot_loc + 7e),   Tot_loc = 3κ − b′_in − k₀,   e = 2κ − j − Tot_loc.

Bei u = 1 und ρ′ = 0 ist Tot′ = 3κ − b groß. Beim Tupel (11, 14, 25) etwa ist Tot′ = 8, und die Schranke ist 22 − 24 < 0. `register.py` prüft alle Tupel: Die Schranke erreicht τ in **keinem** der 113 (ρ′ = 0) und keinem der 317 (ρ′ = 1) Tupel.

In NR trug Klein, weil in Fall I bei u = 0 die Zusatzrelationen r_α nur in a-Koordinaten liegen und zusammen höchstens κ Normalenränge kosten (Lemma K, OGL). Mit dieser Form (`--lemma-k`) erreicht die Schranke τ in 8 Tupeln mit ρ′_in = 1. Die Rechnung gibt NRs Fall-I-Werte genau wieder: (κ, j, b′) = (8, 12, 23) ergibt 5, (8, 13, 24) ergibt 8, (9, 13, 25) ergibt 3. Das ist eine Positivprobe der Übertragung. Lemma K ist bei u = 1 aber nicht hergeleitet, und die ρ′ = 1-Zeilen sind ohnehin ausgeschlossen.

### 4.2 Ansatz 2: die Punktrelation [H]

Bei ρ′ = 1 gibt die reine Punktrelation Σ_P P⊗w_P = 0 (Farbe c_ρ) für jede Normale α das Element z_α = (α(P) w_P)_P ∈ J′. Es liegt in G′^{(α)}, also ist ρ_α ≥ 1 für alle sieben Normalen. Satz Σ zieht dafür aber −4ρ′ ab. Aus D_N = Σ_n ρ_n − 6 und Σ_n ρ_n ≥ 7 folgt nur D_N ≥ 1. Bei ρ′ = 0, also im ganzen Restregister nach AG2, gibt es keine Punktrelation. Der Kern von Klein und Graph fehlt dort: die Gleichheit in Klein, aus der alle a-Werte im Normalenquotienten verschwinden. Der Ansatz trägt nicht.

### 4.3 Ansatz 3: Zählung über Projektionen [H]

Beschränkt man J′_in auf die drei Punkte von ker n, so folgt r_n^in ≥ dim J′_in − Σ_{c, P ∈ ker n} dim W′^{in}_{c,P}. Ist J′_in das Bild von T und T injektiv, so folgt genauer r_n^in ≥ Σ_{c, P ∈ ker n} dim L_{c,P} − 2|I_n|. Denn eine Inaktive außerhalb I_n liegt in genau einer Zelle auf ker n, eine in I_n in dreien. Summiert über n ergibt das Σ_n r_n^in ≥ 3Tot′ − 2κ und mit (Σin) Σ d_n^in ≥ 7(κ − (b − j)) = 0. Die Schranke ist leer, sobald T den Raum J_in ausschöpft. Das ist bei (11, 14, 25) der Fall.

### 4.4 Gegenmodell und Hängestelle [N]

Nach drei Ansätzen ohne Fortschritt benenne ich die Hängestelle mit einem kleinen Gegenmodell (Abbruchregel des Auftrags).

**Modell A** (`ref/model-a.txt`, gefunden mit `climb.py 11 14 25 4 6000`):

    Geraden (p_i, q_i): (6,4) (4,1) (2,6) (3,6) (2,7) (3,1) (4,3) (2,5) (1,6) (2,3) (6,1)
    K ⊂ F₂²² (a_i = Bit 2i, b_i = Bit 2i+1): 3403776, 2099208, 131232, 1048577, 278544, 3075, 532480, 972
    X_in = F₂²²/K

`model.py` und `f2.cpp` rechnen nach (`ref/model-a.out`, `ref/f2-a.out`):
- κ = 11, j = 14, b = 25, also s = v = 0. Tot′ = 8, ker T = 0, B_c direkt in jeder Farbe (ρ′ = 0), B^E direkt (Dimension 25), b = (9, 8, 8), w = (9, 8, 8).
- K4: dim(B^E + C_in) = 25 + 11. Kein rechter Wert ist null.
- Lemma S bei j = 1, 2: f₁ = 1 und f₂ = 3, durch Aufzählen aller 2²⁵ Elemente von B^E. Bei j = 14 gilt b = 25 ≤ 27. Für 3 ≤ j ≤ 13 habe ich Lemma S nicht geprüft.
- d^in = (0, 0, 0, 0, 1, 0, 0), also **Σ d_n^in = 1**, und r^in = (0, 0, 0, 0, 1, 0, 2), Σ r_n^in = 3 ≤ 8. Die Schwelle ist 7.
- Wegen s = v = 0 ist d_n = d_n^in und D_N = 1. `relax.py` lässt den Abschluss CΩ aus NΩ (`oq.py`, unverändert) an **jeder** Referenzlage laufen, also an allen 7 Y-Punkten, 3 Nullfarben und 42 Ω-Rahmen mit d_n ≤ i_n. Das sind 828 Lagen, und **alle 828** haben ein stationäres Modell [NΩ].

**Modelle B und C** (`ref/model-b.txt`, `ref/model-c.txt`): Sie erfüllen dieselben Bedingungen.

| Modell | κ | j | b | s | v | Σ d^in | τ | Σ d^in + 7v − 4s |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| A | 11 | 14 | 25 | 0 | 0 | 1 | 7 | 1 |
| B | 10 | 14 | 24 | 1 | 0 | 4 | 11 | 0 |
| C | 10 | 13 | 23 | 2 | 1 | 3 | 8 | 2 |

**[H] Hängestelle.** Bei u = 1, ρ′ = 0 lässt die Inaktivseite unter allen Bedingungen, die Klein und Graph benutzen (lokale Codes, K4, f₁, Direktheit, ker T), Σ d_n^in = 1 zu. Das liegt weit unter jeder Schwelle. Eine Untergrenze, die zusammen mit N6Ω eine Zeile schließt, kann also nicht allein aus den Inaktivdaten kommen. Sie muss die Aktiven benutzen, also die Spannbedingung (G), K6, Satz P und die Masken, oder die Hebung direkt angreifen. Das ist dieselbe fehlende Brücke, die OBU §7 benennt („eine Formel, die dim U_C oder das Muster (k, v) mit j, s_* und dem Slotcode verbindet“). Satz Σ gibt dafür die Zielgröße an: Relationen der reinen Rechten, die eine ganze Gerade meiden.

**Was das Gegenmodell nicht zeigt.** Modell A ist kein Brent-Modell. Ob es sich mit sieben Aktiven, einer Y- und einer Ω-Referenz zu einer wirklichen 69er-Zerlegung ergänzen lässt, habe ich nicht geprüft. Es zeigt nur: N6Ω, SLOT und die genannten Inaktivbedingungen schließen es nicht aus.

## 5. Punkt 3

Nicht begonnen. Der Auftrag stellt Punkt 3 unter die Bedingung, dass 1 und 2 stehen. Punkt 2 steht nicht.

[V] Ein N0-Gegenstück hilft nur, wenn auf der Inaktivseite schon Gleichheit erzwungen ist, wie in NR §6 bei den Zeilen mit Klein- oder Graph-Gleichheit. Nach §4.4 gibt es diese Gleichheit bei u = 1, ρ′ = 0 nicht von selbst.

## 6. Gegenproben und Reproduktion [N]

`sh run.sh` im Ordner (POSIX, Python 3, g++). Das Skript schreibt nur in ein temporäres Verzeichnis und gibt 0 zurück, mit und ohne `PYTHONSAFEPATH` (beides ausgeführt). Laufzeit etwa 40 Sekunden.

| Schritt | Inhalt | Art |
|---|---|---|
| 1 | `register.py`, mit und ohne `--lemma-k`, byteweise gegen `ref/` | Hauptrechnung; NRs Fall-I-Werte 5, 8, 3 als Positivprobe |
| 2 | `identity.py 1 400`: (Σin) an 400 Zufallsmodellen | Probe der Herleitung |
| 3 | `model.py` für A, B, C | Gegenmodelle |
| 4 | `f2.cpp` für A, B, C: f₁ = 1, f₂ = 3 | Lemma S bei j = 1, 2 |
| 5 | `relax.py` für A: 828 von 828 Lagen bestehen CΩ | Lockerung [NΩ] |
| 6a | **verfälschte Bedingung:** Klein mit einem Rang je Abhängigkeit (`model.py --false-klein`) behauptet Σ d^in ≥ 14; Modell A verletzt das | Gegenprobe |
| 6b | **verfälschte Bedingung:** Identität mit 3b statt 4b; scheitert an 100 von 100 Proben | Gegenprobe |
| 6c | **verfälschte Daten:** d-Vektor von A auf D_N = 8 gehoben; CΩ besteht an keiner der 216 Lagen (wie N6Ω verlangt) | Gegenprobe |
| 6d | verfälschte Referenz (`sum_d_in=7`) wird von `cmp` erkannt | Gegenprobe |

`search.py` und `climb.py` haben die Modelle gefunden. `run.sh` führt sie nicht aus, die Saat steht in den Modelldateien.

## 7. Abhängigkeiten

- **Am NΩ-Bericht (nicht gegengelesen) hängen:** die Schwelle τ und damit §3.2 und die Entscheidung in Tafel Nr. 4 (Zahl 6 aus N6Ω), die Form Σ r_n^in ≤ 8 + 4ρ′_in und Schritt 5 und 6c (`oq.py`). **Nicht** daran hängen: Satz Σ, die Zuordnung der Tupel (§3.1 ohne τ), die drei Ansätze und die Inaktiveigenschaften der Modelle A, B, C.
- Aus NR (gegengelesen in GNR) übernommen: (Nin), SLOT, W_n = (n⊗id)(B^E).
- Aus AGU und AG2 (gegengelesen in GAG) übernommen: κ₀max, der Ausschluss von (j, b) = (13, 24) bei ρ′ = 0, der Ausschluss aller ρ′ = 1-Zeilen, die Registerdateien. Laut AGU und AG2 hängen diese an nicht gegengelesenen Vorberichten (ONB, OBU, OST, OHR, H6).
- Lemma S, K4, Satz D und Griesmer sind [Ü] wie in AGU §2.

## 8. Offenlegung

- Gelesen: `CLAUDE.md`, der Auftrag, `PROTOKOLL.md` (Kopf, §§5, 6, 11), `STATUS.md` (Kopf), NΩ ganz, NR ganz, AGU ganz, AG2 ganz, GAG §§0–2, die Köpfe der Ergebnistafeln von `antigravity-14-3-h6-rho-null.md`, `-n-eins.md`, `-endrest.md`, `-fuenf.md`, `-einbettung.md`, aus OBU die Stellen zu T3 und zur Hängestelle (§7), aus OST und `chatgpt-14-3-h6.md` die Definitionen von K4 und K6, `budget.py` (`options`), `feed_t1_p.py`, `run.sh` von AG2, `oq.py` und `omega111.py` aus dem NΩ-Ordner. `LOG.md` habe ich nicht gelesen, der Auftrag liegt außerhalb der Stufen.
- Die späteren Antigravity-Berichte (`rho-null`, `n-eins`, `endrest`, `fuenf`, `einbettung`) melden weitere Ausschlüsse im u = 1-Register. Der Auftrag nennt AGU und AG2 als Eingänge, deshalb gleiche ich nur diese ab. Weil keine Zeile durch N6Ω und SLOT fällt und Modell A nur die Inaktivseite betrifft, ändert ein kleineres Register nichts an den Aussagen hier.
- Projektgedächtnis: nichts geschrieben, nichts eingeblendet.
- Keine Fremdmodelle, keine Subagenten. Nichts hier ist geprüft. Alle Aussagen [H] und [N] sind behauptet, alle [V] vermutet.
