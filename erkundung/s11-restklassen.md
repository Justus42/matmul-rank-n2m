# Karte der Restklassen für ⟨3,2,m⟩ bei Länge ⌈(24m+2)/5⌉ (S11-03)

> **Hinweis vorab.** Diese Karte beweist nichts. Sie hat keinen Status und gehört nicht zum Ziel der Stufe 11 (Protokoll 0.13, Abschnitt 3, Stufe 11, Tor Punkt 6: Papierauftrag). Den Satz (K) nehme ich als **Annahme** im Wortlaut des Protokolls; ich beweise ihn nicht und prüfe ihn nicht. Wo „geschlossen“ steht, heißt das nur: Die Zahlen des Restfalls widersprechen (K) zusammen mit den unten genannten Ungleichungen. Den Status setzt nur der Orchestrator. Diese Datei ist keine Prüfung nach Abschnitt 5.

- Auftrag: S11-03, Stufe 11, Runde 1, Punkt 6 des Tors. Papierauftrag, ein Thread, keine Subagenten, kein Fremdmodell, kein Lean-Bau.
- Grundlage: `main` bei `c194805`.
- Gelesen: `CLAUDE.md`; `PROTOKOLL.md` Kopf, Abschnitte 1 bis 3 (Stufen 8 bis 11 ganz); `STATUS.md` (Stand, offene Punkte); `LOG.md` (letzte Einträge ab Stufe 10, Runde 2); `versuche/README.md` und die Dateiliste von `versuche/` (keine Datei zu Restklassen oder zu (K)); `lean/prosa/s8_familie_bauplan.md` Abschnitte 0 bis 2 (Glied 2 und 3 als Muster). Aus `lean/YangBounds/`: die Sätze `finrank_Kbar`, `rank_L_le_q`, `ineq_G`, `lemma_G`, `lemma_H`, `lemma_I`, `lemma_B`, `yang_n3_of_stronglyNormalized` und die Definitionen `SN1`, `SN2`, `L`, `H`, `N`, `Ssub` in `YangN3Teil3.lean`; `restfall_Ssub_add_two_le` in `K327Restfall.lean`; `kpp_dim_bound_alg` in `S8KppAnwendung.lean`, `kpp_dim_bound` in `S8KppDimBound.lean`; `scaled_basics_gen`, `spaces_gen`, `basics_Kprime_eq` in `FamBasics.lean`; `decomp_gen` in `FamBrent.lean`; `gm_cVec_eq`, `gm_theta_term_mem` in `FamGM.lean`; `frame_gen` in `FamFrame.lean`; `decomp_finrank_Kprime` in `K327Decomp.lean`; die Satzköpfe aller `Fam*.lean`.
- **Nicht gelesen:** den Bauplan der Stufe 11 (`lean/prosa/s11_familie3_bauplan.md`, entsteht gleichzeitig), alle Dateien unter `erkundung/astra-erweiterung/`, `erkundung/astra-erweiterung-3/` und `erkundung/gemini-frage/`, `erkundung/s10-01-lemma-ungleichung.md`, `archiv/`, `pruefvermerke/`. Aus der Prosa der Fremdmodelle ist keine Zahl übernommen; alle Zahlen unten kommen aus der Rechnung dieses Auftrags. Im Logbuch stand ohne Zahlen, dass eine Antwort für m = 8 einen Restfall offen lässt; das habe ich nicht benutzt.
- Eingeblendet waren der Index des Projektgedächtnisses und ungefragt zwei Einzeleinträge (`hk-verfahren-a10`, `lean-upper-3x2x6`). Benutzt habe ich daraus nichts.
- Hilfsrechnung: `erkundung/s11-03/restklassen.py` (Aufzählung aller ganzzahligen Restfälle für ein m) und `erkundung/s11-03/karte.py` (Gruppierung nach Restklasse, k = 0 bis 80), Ausgaben `erkundung/s11-03/ausgabe-restklassen-m2-40.txt` und `erkundung/s11-03/ausgabe-karte-k0-80.txt`. Reine Ganzzahlrechnung, Laufzeit unter einer Sekunde.

**Kennzeichen:** **[L]** ein Lean-Satz unter `lean/YangBounds/` trägt den Schritt für allgemeines m, r (Name dabei); **[H]** eigene Rechnung von Hand in diesem Auftrag, ungeprüft; **[P]** vom Programm ausgezählt, ungeprüft.

---

## 0. Ergebnis in Kürze

Die Karte (je Restklasse, Länge r = ⌈(24m+2)/5⌉, m = 5k + j):

| j = m mod 5 | r | Restfälle (allgemein) | von (K) geschlossen | offen für alle großen k | alles geschlossen ab |
|---|---|---|---|---|---|
| 2 | 24k + 10 | 1 | 1 ab k = 1 | 0 | **m = 7** (k = 1) |
| 3 | 24k + 15 | 3 | 3 ab k = 2 | 0 | **m = 13** (k = 2); bei m = 8 bleiben 2 von 3 offen |
| 4 | 24k + 20 | 7 | 6 ab k = 3 | 1 | nie: ein Restfall bleibt offen (ab m = 19 nur noch dieser) |
| 0 | 24k + 1 | 13 | 10 ab k = 5 | 3 | nie: drei Restfälle bleiben offen (ab m = 25 nur noch diese) |
| 1 | 24k + 6 | 22 | 15 ab k = 6 | 7 | nie: sieben Restfälle bleiben offen (ab m = 31 nur noch diese) |

**Woran es in den offenen Fällen liegt** [H, P]: In jedem Restfall, der für große k offen bleibt, legen (★) und K′ ⊕ Θ(J³_0) ⊆ K″ die Dimension von K″ nicht fest; es bleiben ein oder zwei Werte über der unteren Schranke. Die Voraussetzung von (K), dim K″ = dim K′ + dim J³_0, ist dann nicht erzwungen. Im Teilfall dim K″ = dim K′ + dim J³_0 schließt (K) jeden dieser Restfälle für große k; die Teilfälle mit größerem dim K″ erreicht (K) in der Fassung des Protokolls nicht. In jedem Restfall, in dem dim K″ erzwungen ist, schließt (K) ab einem k (Schwellen in Abschnitt 3).

Gegenproben [H, P]: Für m = 3, 4, 5, 6 gibt es Verfahren der Länge ⌈(24m+2)/5⌉ (15, 20, 25, 30). Die Karte lässt dort in jeder dieser vier Längen Restfälle offen, liefert also keinen Widerspruch (Abschnitt 5).

---

## 1. Lage und Größen

### 1.1 Rahmen

Sei m ≥ 2 und r = ⌈(24m+2)/5⌉, also 5r = 24m + 2 + σ mit dem Überschuss σ ∈ {0, 1, 2, 3, 4}: σ = 3, 4, 0, 1, 2 für m ≡ 0, 1, 2, 3, 4 mod 5. In Zahlen [H]:

| j | m | r | σ | dim Q = r − 4m | dim K′ = r − 3m |
|---|---|---|---|---|---|
| 0 | 5k | 24k + 1 | 3 | 4k + 1 | 9k + 1 |
| 1 | 5k + 1 | 24k + 6 | 4 | 4k + 2 | 9k + 3 |
| 2 | 5k + 2 | 24k + 10 | 0 | 4k + 2 | 9k + 4 |
| 3 | 5k + 3 | 24k + 15 | 1 | 4k + 3 | 9k + 6 |
| 4 | 5k + 4 | 24k + 20 | 2 | 4k + 4 | 9k + 8 |

Über einem unendlichen Körper hat jedes Verfahren der Länge r keine Nullform: Streichen gäbe ein Verfahren der Länge r − 1, und `yang_n3_infinite` [L] verlangt 24m + 2 ≤ 5(r − 1) = 24m + σ − 3, also σ ≥ 5; das ist falsch [H]. Damit gibt `frame_gen` [L] ein Verfahren derselben Länge mit (SC), (SN2) und (FE). Die Restfälle unten beziehen sich auf ein solches Verfahren. (SN1) folgt aus (SC) (`scaled_basics_gen` [L]).

### 1.2 Die Größen

Wie in `lean/prosa/s8_familie_bauplan.md` 1.1. Für ein Verfahren mit (SC) und (SN2) schreibe ich

- q := dim Q (`Kbar`), ℓ := rk L, h := rk H, n := dim N, s := dim Ŝ (`Ssub`);
- dim f_0(N) = n und dim V_0 = s, denn φ_0 ist injektiv, φ_0(N) = f_0(N) und φ_0(Ŝ) = V_0 (`spaces_gen` [L]).

### 1.3 Yangs Ungleichungen

Die Restfälle sind alle ganzzahligen Tupel (ℓ, h, n, s), die diese Bedingungen erfüllen:

| Nr. | Bedingung | Herkunft |
|---|---|---|
| (Q) | q = r − 4m | `finrank_Kbar` [L] |
| (I1) | ℓ ≤ q | `rank_L_le_q` [L] |
| (I2) | 2m + h ≤ ℓ + 2q | `ineq_G` [L] |
| (I3) | ℓ + min(2, n) ≤ 2h | `lemma_I` [L] |
| (I4) | n + ℓ ≤ s + 2h | `lemma_H` [L] |
| (I5) | s ≠ 0 ⇒ s + 2 ≤ n | `restfall_Ssub_add_two_le` [L] |
| (R) | n + h = m | Rangsatz für H (`LinearMap.finrank_range_add_finrank_ker`, so in den Beweisen von `ineq_G` und `yang_n3_of_stronglyNormalized` benutzt) [L] |
| (S) | 0 ≤ s ≤ n | Ŝ ⊆ N nach der Definition von `Ssub` [L, Definition] |

`lemma_G` (ℓ ≤ 2h) folgt aus (I3) und ändert nichts. Andere Ungleichungen habe ich nicht benutzt. Ein „Restfall“ ist hier nur ein Zahlentupel, das diese Bedingungen erfüllt; ob es ein Verfahren mit diesen Werten gibt, sagt die Karte nicht.

### 1.4 Daraus dim K′, dim J³_0 und die Schranken für dim K″

- **dim K′ = r − 3m.** `decomp_finrank_Kprime` [L].
- **dim J³_0 = 2m − ℓ.** [H, aus Lean-Bausteinen] J³_0 ist der Kern von J³ → K^r, (j_0, j_1, j_2) ↦ j_0 + a_1j_1 + a_2j_2, mit dem Bild J + a_1J + a_2J. Dieses Bild enthält J; sein Bild in K^r/J ist {π(a_1j_1 + a_2j_2)} = {π(φ_1y_1 + φ_2y_2)} = Bild von L, weil unter (SC) a_i·φ_0(y) = φ_i(y) ist (`scaled_basics_gen`, in `FamBasics.lean` als `basics_phi_eq'` [L]) und L = (π∘φ_1, π∘φ_2) (Definition `L` [L]). Also dim(J + a_1J + a_2J) = m + ℓ (dim J = m nach `spaces_gen` [L]) und dim J³_0 = 3m − (m + ℓ) = 2m − ℓ. Lean hat davon nur den Fall ℓ = q: dann K′ = J + a_1J + a_2J (`basics_Kprime_eq` [L]) und dim J³_0 + dim K′ = 3m (`decomp_gen` [L]); das ist dieselbe Zahl, denn dim K′ = m + q.
- **Untere Schranke dim K″ ≥ dim K′ + dim J³_0 = r − m − ℓ.** [H, aus Lean-Bausteinen] Θ ist auf J³_0 injektiv und Θ(J³_0) ∩ K′ = 0 (`decomp_gen` [L]). Θ(J³_0) ⊆ K″: Auf J³_0 ist Θ(j) = c_1j_1 + c_2j_2 (`decomp_gen` [L]), c_i = a_0b_i − a_ib_0 (`gm_cVec_eq` [L]), und (a_0b_i − a_ib_0)·j ∈ K″ für j ∈ J (`decomp_gen`, letzter Teil [L]). Also K′ ⊕ Θ(J³_0) ⊆ K″. Die schwächere Schranke dim K″ ≥ r − dim K′ = 3m (`decomp_gen` [L]) folgt daraus wegen ℓ ≤ q und bringt nichts.
- **Obere Schranke (★) dim K″ ≤ 3·dim K′ + n − 3m = 3r − 12m + n.** `kpp_dim_bound_alg` [L] mit dim f_0(N) = n.
- Weiter dim K″ ≤ r; das greift in keinem Restfall [P].

Ich schreibe u := r − m − ℓ (untere Schranke) und o := 3r − 12m + n (obere Schranke). [H]: o − u = 2r + n + ℓ − 11m. Ist u > o, wäre der Restfall schon durch (★) ausgeschlossen; das kommt bei keinem m von 2 bis 40 vor [P].

### 1.5 Der Satz (K) als Annahme, und wann er einen Restfall schließt

Wortlaut des Protokolls (Abschnitt 3, Stufe 11): *Für jeden Körper K, alle m, r und jedes Verfahren der Länge r für ⟨3,2,m⟩ mit (SC) und (FE) gilt: Ist dim K″ = dim K′ + dim J³_0, so ist dim V_0 + 12m ≤ 4·dim K″.*

Daraus [H]:

- **Ist u = o** (dim K″ erzwungen, gleich dim K′ + dim J³_0), dann gilt die Voraussetzung von (K), und (K) gibt s + 12m ≤ 4u. Der Restfall ist **geschlossen**, wenn **s + 12m > 4u**, sonst bleibt er offen, obwohl (K) anwendbar ist.
- **Ist u < o**, ist die Voraussetzung von (K) nicht erzwungen. (K) schließt höchstens den Teilfall dim K″ = u (wieder genau dann, wenn s + 12m > 4u). Die Teilfälle dim K″ ∈ {u + 1, …, o} bleiben **offen**.

Mit ℓ = 4k + λ, h = 2k + η, s = 3k + σ′ und r = 24k + c (c = 1, 6, 10, 15, 20 für j = 0, …, 4) wird die Bedingung s + 12m > 4u zu [H]

  **3k + σ′ + 4λ > 4c − 16j**, also 3k + σ′ + 4λ > 4, 8, 8, 12, 16 für j = 0, 1, 2, 3, 4,

und o − u = 2r + n + ℓ − 11m zu λ − η + (2, 2, 0, 0, 0) für j = (0, 1, 2, 3, 4).

---

## 2. Die Restfälle für allgemeines k

**Herleitung** [H]: Für n ≥ 2 ist min(2, n) = 2. Mit ℓ = 4k + λ und h = 2k + η werden (I1), (I2), (I3) zu Ungleichungen in λ und η ohne k:

| j | (I1) | (I2) | (I3) | erlaubte (λ, η) |
|---|---|---|---|---|
| 0 | λ ≤ 1 | η ≤ λ + 2 | 2η ≥ λ + 2 | (−2, 0), (−1, 1), (0, 1), (0, 2), (1, 2), (1, 3) |
| 1 | λ ≤ 2 | η ≤ λ + 2 | 2η ≥ λ + 2 | (−2, 0), (−1, 1), (0, 1), (0, 2), (1, 2), (1, 3), (2, 2), (2, 3), (2, 4) |
| 2 | λ ≤ 2 | η ≤ λ | 2η ≥ λ + 2 | (2, 2) |
| 3 | λ ≤ 3 | η ≤ λ | 2η ≥ λ + 2 | (2, 2), (3, 3) |
| 4 | λ ≤ 4 | η ≤ λ | 2η ≥ λ + 2 | (2, 2), (3, 3), (4, 3), (4, 4) |

(Rechnung für j = 3 als Beispiel: (I2) ist 2(5k+3) + 2k + η ≤ 4k + λ + 2(4k+3), also η ≤ λ; (I3) ist 4k + λ + 2 ≤ 4k + 2η; mit λ ≤ 3 bleiben λ = 2, η = 2 und λ = 3, η = 3.) Dann n = m − h, und s läuft nach (I4), (I5), (S) von max(0, m − 3h + ℓ) bis n − 2 (für s ≥ 1). Die Tafeln in Abschnitt 3 sind so entstanden. Das Programm hat für k = 0 bis 80 dieselben Fälle gefunden (und für m bis 199 nachgesehen, dass weder u > o noch o > r vorkommt), ab k ≥ 3 (j = 0), k ≥ 3 (j = 1), k ≥ 1 (j = 2, 3) und k ≥ 2 (j = 4) genau diese und keine anderen [P, `ausgabe-karte-k0-80.txt`]. Für kleinere k fehlen Fälle mit negativem s oder kommen Fälle mit n ≤ 1 dazu; die stehen in Abschnitt 4.

---

## 3. Die Karte je Restklasse

In jeder Tafel: Spalten wie bestellt, dazu die Bedingung aus 1.5 und ab welchem k (K) den Restfall schließt. „u = o“ heißt, dim K″ ist erzwungen. Alle Einträge [H], an k = 0 bis 80 vom Programm bestätigt [P].

### 3.1 m ≡ 2 mod 5 (m = 5k + 2, r = 24k + 10)

| rk L | rk H | dim N | dim V_0 | dim K′ | dim J³_0 | dim K″ | (K): dim V_0 + 12m > 4 dim K″? | geschlossen |
|---|---|---|---|---|---|---|---|---|
| 4k + 2 | 2k + 2 | 3k | 3k − 2 | 9k + 4 | 6k + 2 | = 15k + 6 | 63k + 22 > 60k + 24 ⇔ k ≥ 1 | ab k = 1 |

Das ist der Restfall aus Glied 2 von `lean/prosa/s8_familie_bauplan.md`; die Zahlen stimmen mit dessen Zahlentafel überein. **Geschlossen ab m = 7.** Für m = 2 (k = 0) siehe Abschnitt 4.

### 3.2 m ≡ 3 mod 5 (m = 5k + 3, r = 24k + 15)

| rk L | rk H | dim N | dim V_0 | dim K′ | dim J³_0 | dim K″ | (K): dim V_0 + 12m > 4 dim K″? | geschlossen |
|---|---|---|---|---|---|---|---|---|
| 4k + 2 | 2k + 2 | 3k + 1 | 3k − 1 | 9k + 6 | 6k + 4 | = 15k + 10 | 63k + 35 > 60k + 40 ⇔ k ≥ 2 | ab k = 2 |
| 4k + 3 | 2k + 3 | 3k | 3k − 3 | 9k + 6 | 6k + 3 | = 15k + 9 | 63k + 33 > 60k + 36 ⇔ k ≥ 2 | ab k = 2 |
| 4k + 3 | 2k + 3 | 3k | 3k − 2 | 9k + 6 | 6k + 3 | = 15k + 9 | 63k + 34 > 60k + 36 ⇔ k ≥ 1 | ab k = 1 |

In allen drei Fällen ist dim K″ erzwungen (o − u = λ − η = 0). **Alle drei geschlossen ab k = 2, also ab m = 13.** Das ist die Lage, die das Ziel der Stufe 11 voraussetzt; die Karte prüft sie nicht.

Für **k = 1 (m = 8, r = 39)** bleiben zwei Restfälle offen, obwohl (K) anwendbar ist:

- (rk L, rk H, dim N, dim V_0) = (6, 4, 4, 2), dim K″ = 25: (K) verlangt 2 + 96 ≤ 100, das gilt; kein Widerspruch.
- (7, 5, 3, 0), dim K″ = 24: (K) verlangt 0 + 96 ≤ 96, das gilt (Gleichheit); kein Widerspruch.

Der dritte, (7, 5, 3, 1), ist auch für m = 8 geschlossen (97 > 96).

### 3.3 m ≡ 4 mod 5 (m = 5k + 4, r = 24k + 20)

dim K′ = 9k + 8, dim J³_0 = 6k + 8 − λ, u = 15k + 16 − λ.

| rk L | rk H | dim N | dim V_0 | dim J³_0 | dim K″ | (K): 3k + σ′ + 4λ > 16? | geschlossen |
|---|---|---|---|---|---|---|---|
| 4k + 2 | 2k + 2 | 3k + 2 | 3k | 6k + 6 | = 15k + 14 | 3k > 8 | ab k = 3 |
| 4k + 3 | 2k + 3 | 3k + 1 | 3k − 2 | 6k + 5 | = 15k + 13 | 3k > 6 | ab k = 3 |
| 4k + 3 | 2k + 3 | 3k + 1 | 3k − 1 | 6k + 5 | = 15k + 13 | 3k > 5 | ab k = 2 |
| **4k + 4** | **2k + 3** | **3k + 1** | **3k − 1** | 6k + 4 | **15k + 12 oder 15k + 13** | 3k > 1 (nur Teilfall 15k + 12) | **offen** |
| 4k + 4 | 2k + 4 | 3k | 3k − 4 | 6k + 4 | = 15k + 12 | 3k > 4 | ab k = 2 |
| 4k + 4 | 2k + 4 | 3k | 3k − 3 | 6k + 4 | = 15k + 12 | 3k > 3 | ab k = 2 |
| 4k + 4 | 2k + 4 | 3k | 3k − 2 | 6k + 4 | = 15k + 12 | 3k > 2 | ab k = 1 |

**Offen bleibt für alle k** der Restfall rk L = dim Q = 4k + 4, rk H = 2k + 3, dim N = 3k + 1, dim V_0 = 3k − 1: (★) gibt dim K″ ≤ 15k + 13, die untere Schranke 15k + 12. Im Teilfall dim K″ = 15k + 12 schließt (K) ab k = 1; im Teilfall dim K″ = 15k + 13 ist die Voraussetzung von (K) verletzt. **Ab m = 19 (k = 3) ist dieser der einzige offene Restfall.** Für m = 9 und m = 14 siehe Abschnitt 4.

### 3.4 m ≡ 0 mod 5 (m = 5k, r = 24k + 1)

dim K′ = 9k + 1, dim J³_0 = 6k − λ, u = 15k + 1 − λ.

| rk L | rk H | dim N | dim V_0 | dim J³_0 | dim K″ | (K): 3k + σ′ + 4λ > 4? | geschlossen |
|---|---|---|---|---|---|---|---|
| 4k − 2 | 2k | 3k | 3k − 2 | 6k + 2 | = 15k + 3 | 3k > 14 | ab k = 5 |
| 4k − 1 | 2k + 1 | 3k − 1 | 3k − 4 | 6k + 1 | = 15k + 2 | 3k > 12 | ab k = 5 |
| 4k − 1 | 2k + 1 | 3k − 1 | 3k − 3 | 6k + 1 | = 15k + 2 | 3k > 11 | ab k = 4 |
| **4k** | **2k + 1** | **3k − 1** | **3k − 3** | 6k | **15k + 1 oder 15k + 2** | 3k > 7 (nur Teilfall 15k + 1) | **offen** |
| 4k | 2k + 2 | 3k − 2 | 3k − 6 | 6k | = 15k + 1 | 3k > 10 | ab k = 4 |
| 4k | 2k + 2 | 3k − 2 | 3k − 5 | 6k | = 15k + 1 | 3k > 9 | ab k = 4 |
| 4k | 2k + 2 | 3k − 2 | 3k − 4 | 6k | = 15k + 1 | 3k > 8 | ab k = 3 |
| **4k + 1** | **2k + 2** | **3k − 2** | **3k − 5** | 6k − 1 | **15k oder 15k + 1** | 3k > 5 (nur Teilfall 15k) | **offen** |
| **4k + 1** | **2k + 2** | **3k − 2** | **3k − 4** | 6k − 1 | **15k oder 15k + 1** | 3k > 4 (nur Teilfall 15k) | **offen** |
| 4k + 1 | 2k + 3 | 3k − 3 | 3k − 8 | 6k − 1 | = 15k | 3k > 8 | ab k = 3 |
| 4k + 1 | 2k + 3 | 3k − 3 | 3k − 7 | 6k − 1 | = 15k | 3k > 7 | ab k = 3 |
| 4k + 1 | 2k + 3 | 3k − 3 | 3k − 6 | 6k − 1 | = 15k | 3k > 6 | ab k = 3 |
| 4k + 1 | 2k + 3 | 3k − 3 | 3k − 5 | 6k − 1 | = 15k | 3k > 5 | ab k = 2 |

**Offen bleiben für alle k drei Restfälle** (fett), jeweils weil dim K″ zwischen zwei Werten liegen kann. **Ab m = 25 (k = 5) sind nur noch diese drei offen.** Für m = 5 bis 20 siehe Abschnitt 4.

### 3.5 m ≡ 1 mod 5 (m = 5k + 1, r = 24k + 6)

dim K′ = 9k + 3, dim J³_0 = 6k + 2 − λ, u = 15k + 5 − λ, o − u = 2 + λ − η.

| rk L | rk H | dim N | dim V_0 | dim J³_0 | dim K″ | (K): 3k + σ′ + 4λ > 8? | geschlossen |
|---|---|---|---|---|---|---|---|
| 4k − 2 | 2k | 3k + 1 | 3k − 1 | 6k + 4 | = 15k + 7 | 3k > 17 | ab k = 6 |
| 4k − 1 | 2k + 1 | 3k | 3k − 3 | 6k + 3 | = 15k + 6 | 3k > 15 | ab k = 6 |
| 4k − 1 | 2k + 1 | 3k | 3k − 2 | 6k + 3 | = 15k + 6 | 3k > 14 | ab k = 5 |
| **4k** | **2k + 1** | **3k** | **3k − 2** | 6k + 2 | **15k + 5 bis 15k + 6** | 3k > 10 (Teilfall u) | **offen** |
| 4k | 2k + 2 | 3k − 1 | 3k − 5 | 6k + 2 | = 15k + 5 | 3k > 13 | ab k = 5 |
| 4k | 2k + 2 | 3k − 1 | 3k − 4 | 6k + 2 | = 15k + 5 | 3k > 12 | ab k = 5 |
| 4k | 2k + 2 | 3k − 1 | 3k − 3 | 6k + 2 | = 15k + 5 | 3k > 11 | ab k = 4 |
| **4k + 1** | **2k + 2** | **3k − 1** | **3k − 4** | 6k + 1 | **15k + 4 bis 15k + 5** | 3k > 8 (Teilfall u) | **offen** |
| **4k + 1** | **2k + 2** | **3k − 1** | **3k − 3** | 6k + 1 | **15k + 4 bis 15k + 5** | 3k > 7 (Teilfall u) | **offen** |
| 4k + 1 | 2k + 3 | 3k − 2 | 3k − 7 | 6k + 1 | = 15k + 4 | 3k > 11 | ab k = 4 |
| 4k + 1 | 2k + 3 | 3k − 2 | 3k − 6 | 6k + 1 | = 15k + 4 | 3k > 10 | ab k = 4 |
| 4k + 1 | 2k + 3 | 3k − 2 | 3k − 5 | 6k + 1 | = 15k + 4 | 3k > 9 | ab k = 4 |
| 4k + 1 | 2k + 3 | 3k − 2 | 3k − 4 | 6k + 1 | = 15k + 4 | 3k > 8 | ab k = 3 |
| **4k + 2** | **2k + 2** | **3k − 1** | **3k − 3** | 6k | **15k + 3 bis 15k + 5** | 3k > 3 (Teilfall u) | **offen** |
| **4k + 2** | **2k + 3** | **3k − 2** | **3k − 6** | 6k | **15k + 3 bis 15k + 4** | 3k > 6 (Teilfall u) | **offen** |
| **4k + 2** | **2k + 3** | **3k − 2** | **3k − 5** | 6k | **15k + 3 bis 15k + 4** | 3k > 5 (Teilfall u) | **offen** |
| **4k + 2** | **2k + 3** | **3k − 2** | **3k − 4** | 6k | **15k + 3 bis 15k + 4** | 3k > 4 (Teilfall u) | **offen** |
| 4k + 2 | 2k + 4 | 3k − 3 | 3k − 9 | 6k | = 15k + 3 | 3k > 9 | ab k = 4 |
| 4k + 2 | 2k + 4 | 3k − 3 | 3k − 8 | 6k | = 15k + 3 | 3k > 8 | ab k = 3 |
| 4k + 2 | 2k + 4 | 3k − 3 | 3k − 7 | 6k | = 15k + 3 | 3k > 7 | ab k = 3 |
| 4k + 2 | 2k + 4 | 3k − 3 | 3k − 6 | 6k | = 15k + 3 | 3k > 6 | ab k = 3 |
| 4k + 2 | 2k + 4 | 3k − 3 | 3k − 5 | 6k | = 15k + 3 | 3k > 5 | ab k = 2 |

**Offen bleiben für alle k sieben Restfälle** (fett). In einem davon (rk L = 4k + 2, rk H = 2k + 2) kann dim K″ drei Werte annehmen. **Ab m = 31 (k = 6) sind nur noch diese sieben offen.** Für m = 6 bis 26 siehe Abschnitt 4.

---

## 4. Kleine m

Die vollständige Liste für m = 2 bis 40 steht in `erkundung/s11-03/ausgabe-restklassen-m2-40.txt` [P]; dort heißt „K“ geschlossen, „open-K-no“ offen bei erzwungenem dim K″ (die Ungleichung von (K) gilt), „open-sub“ offen bei nicht erzwungenem dim K″ (Teilfall u von (K) geschlossen), „open“ offen bei nicht erzwungenem dim K″ (auch Teilfall u nicht geschlossen). Zusammengefasst:

| m | r | Restfälle | geschlossen | offen |
|---|---|---|---|---|
| 2 | 10 | 2 | 0 | 2 |
| 3 | 15 | 3 | 0 | 3 |
| 4 | 20 | 4 | 0 | 4 |
| 5 | 25 | 6 | 0 | 6 |
| 6 | 30 | 10 | 0 | 10 |
| 7 | 34 | 1 | 1 | 0 |
| 8 | 39 | 3 | 1 | 2 |
| 9 | 44 | 6 | 1 | 5 |
| 10 | 49 | 11 | 1 | 10 |
| 11 | 54 | 18 | 1 | 17 |
| 12 | 58 | 1 | 1 | 0 |
| 13 | 63 | 3 | 3 | 0 |
| 14 | 68 | 7 | 4 | 3 |
| 15 | 73 | 13 | 5 | 8 |
| 16 | 78 | 22 | 5 | 17 |
| 17 | 82 | 1 | 1 | 0 |
| 18 | 87 | 3 | 3 | 0 |
| 19 | 92 | 7 | 6 | 1 |
| 20 | 97 | 13 | 8 | 5 |
| 21 | 102 | 22 | 10 | 12 |
| 22 | 106 | 1 | 1 | 0 |
| 23 | 111 | 3 | 3 | 0 |
| 24 | 116 | 7 | 6 | 1 |
| 25 | 121 | 13 | 10 | 3 |
| 26 | 126 | 22 | 13 | 9 |
| 31 | 150 | 22 | 15 | 7 |

Besonderheiten kleiner m [P, H]:

- **m = 2** (r = 10): zwei Restfälle, (1, 1, 1, 0) mit dim K″ = 7 und (2, 2, 0, 0) mit dim K″ = 6; (K) gibt keinen Widerspruch (24 ≤ 28, 24 ≤ 24). Yangs Formel gilt erst ab m = 3 (Protokoll Abschnitt 2).
- **m = 3, 4, 5, 6:** kein Restfall geschlossen (Gegenprobe, Abschnitt 5).
- **m = 9** (k = 1): von 6 Restfällen ist nur (8, 6, 3, 1) geschlossen; offen bleiben (6, 4, 5, 3), (7, 5, 4, 1), (7, 5, 4, 2) und (8, 6, 3, 0) mit erzwungenem dim K″ und (8, 5, 4, 2) mit dim K″ ∈ {27, 28}.
- **m = 14** (k = 2): offen bleiben (10, 6, 8, 6), (11, 7, 7, 4) mit erzwungenem dim K″ und der allgemeine offene Fall (12, 7, 7, 5).
- In den Klassen 0 und 1 tauchen für k = 1 Fälle mit n ≤ 1 (min(2, n) = n in (I3)) und für k ≤ 2 Fälle mit s = 0 auf, die in Abschnitt 3 nicht vorkommen (etwa (5, 5, 0, 0) für m = 5 oder (6, 6, 0, 0) für m = 6); alle sind offen.

---

## 5. Gegenproben

1. **Längen mit Verfahren.** Für m = 3, 4, 5, 6 ist ⌈(24m+2)/5⌉ = 15, 20, 25, 30 die Länge der Formel von Hopcroft und Kerr ⌈(3·3m + max(3, m))/2⌉ = 15, 20, 25, 30 (Protokoll Abschnitt 2; für m = 5, 6 liegen Verfahren unter `verfahren/`). Dort gibt es also Verfahren, und eine Karte, die alle Restfälle schließt, wäre falsch. Die Karte schließt bei m = 3, 4, 5, 6 **keinen** Restfall [P]. Das ist kein Beweis, dass die Rechnung stimmt, nur dass sie an dieser Stelle keinen Widerspruch erzeugt.
2. **k = 0 der Stufe 11** (m = 3, Länge 15): alle drei Restfälle offen, (2, 2, 1, 0) mit dim K″ = 10 (36 ≤ 40), (3, 2, 1, 0) mit dim K″ ∈ {9, 10} (36 ≤ 36 im Teilfall 9) und (3, 3, 0, 0) mit dim K″ = 9 (36 ≤ 36) [P].
3. **Familie ⟨3,2,5k+2⟩.** Die Zahlen in 3.1 stimmen für jedes k mit der Zahlentafel in `lean/prosa/s8_familie_bauplan.md` 1.1 überein (rk L = 4k + 2, rk H = 2k + 2, dim N = 3k, dim V_0 = 3k − 2, dim K′ = 9k + 4, dim J³_0 = 6k + 2, dim K″ = 15k + 6) [H]. Für m = 7 schließt die Karte, wie es zu B-035 passt.

---

## 6. Grenzen dieser Karte

- **Nur die Ungleichungen aus 1.3.** Weitere Bedingungen, die ein echtes Verfahren erfüllt (etwa aus der Faserzählung von Satz G, aus (FE) oder aus Lemma B für andere Unterräume als Ŝ), habe ich nicht benutzt. Sie könnten Restfälle ausschließen, die hier offen stehen. „Offen“ heißt nur: (★), K′ ⊕ Θ(J³_0) ⊆ K″ und (K) reichen für diese Zahlen nicht.
- **(K) ist Annahme.** Ist (K) falsch oder anders formuliert als im Protokoll, gilt die Spalte „geschlossen“ nicht. Weicht der Lean-Wortlaut im Bauplan der Stufe 11 von der Fassung des Protokolls ab, ist die Karte neu zu rechnen; das Programm braucht dafür nur die Bedingung in `judge`.
- **Schritte ohne Lean-Satz** (alle [H], ungeprüft): dim J³_0 = 2m − ℓ für ℓ < q; die Zusammensetzung K′ ⊕ Θ(J³_0) ⊆ K″ und daraus die untere Schranke; der Ausschluss von Nullformen bei Länge ⌈(24m+2)/5⌉ (Zahlenrechnung zu `yang_n3_infinite`); die Umformungen in 1.5 und die Fallaufzählung in Abschnitt 2. Das Programm bestätigt die Aufzählung, nicht die Lean-Seite.
- Die Karte sagt nichts über ⟨3,2,m⟩ bei anderen Längen und nichts über n ≥ 4.

---

## 7. Dateien und Verbrauch

- `erkundung/s11-restklassen.md` (diese Datei)
- `erkundung/s11-03/restklassen.py`, `erkundung/s11-03/karte.py` (Python 3, nur Standardbibliothek)
- `erkundung/s11-03/ausgabe-restklassen-m2-40.txt` (Aufruf `python3 erkundung/s11-03/restklassen.py 40`)
- `erkundung/s11-03/ausgabe-karte-k0-80.txt` (Aufruf `python3 erkundung/s11-03/karte.py 80`)
- Keine Subagenten, kein Fremdmodell, ein Rechenblock unter einer Sekunde. Beginn und Ende stehen in den Git-Zeitstempeln des Zweigs.
