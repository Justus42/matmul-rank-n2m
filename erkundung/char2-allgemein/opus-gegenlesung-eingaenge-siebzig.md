Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung der übrigen ungelesenen Eingänge der 70 (14.8-Kette, H6-Einbettung, H6-Fünf)

Auftrag: `opus-gegenlesung-eingaenge-siebzig` (`erkundung/char2-allgemein/auftrag-opus-gegenlesung-eingaenge-siebzig.md`). Lesestand: `main` bei `e70cf54`. Alle Pfade liegen unter `erkundung/char2-allgemein/`, wenn nichts anderes dasteht.

Kennzeichnung: **[H]** hergeleitet, also Schritt für Schritt selbst nachvollzogen; **[N]** nachgerechnet, durch einen Prüferlauf oder ein eigenes Skript in dieser Sitzung; **[Ü]** übernommen, mit Quelle und nicht neu hergeleitet; **[V]** vermutet. Als Urteile stehen nur „trägt“, „trägt mit Präzisierung“ und „trägt nicht“.

Abkürzungen wie in den Berichten:
- DV = `chatgpt-14-8-d-vier.md`, DVR = `chatgpt-14-8-d-vier-rest.md`, CX = `codex-14-8-schluss.md`, D = `chatgpt-14-8-bueschel.md`, DE = `chatgpt-14-8-d-eins.md`, UZ = `chatgpt-14-8-u-zwei.md`;
- GT = `opus-gegenlesung-14-8-teil.md`, GZ = `opus-gegenlesung-14-8-zwei.md`, AGL = `antigravity-gegenlesung-14-8-eingaenge.md`, OAV = `opus-gegenlesung-astra-vh-14-8.md`;
- EIN = `antigravity-14-3-h6-einbettung.md`, FÜNF = `antigravity-14-3-h6-fuenf.md`, OHS = `opus-14-3-h6-saettigt.md`, OBU = `opus-14-3-h6-budget.md`, ONB = `opus-14-3-h6-nichtbinaer.md`.

Bezeichnungen aus DV §1.1: K₀ ist der Raum der festen Syzygien ganz auf Ω, b = dim K₀. K₁ ist der lineare rohe Fehlerraum. j(U) ist die Zahl der linearen Syzygien von U. Neu eingeführt habe ich nur

```
K₁^Ω := {T ∈ K₁ : T_Y = 0}   (die Elemente von K₁, die ganz auf Ω liegen).
```

---

## Teil 1: Urteil

### 1.0 Urteilstafel

| Nr. | Abschnitt | Urteil | Belegart |
|---|---|---|---|
| A1 | DV §1.1, Definitionen, Schranken b ≤ j(U), dim K₁ ≤ j(ℒ)+b, Tafel | trägt | [H], [Ü] D §3.3 für j(U) |
| **A2** | **DV §1.1, letzter Satz:** „für u=4 … effektiv K₁=P₁(z)K₀: … impliziert T_Y=0, dann beide Koeffizienten in K₀“ | **trägt nicht** | [H] (§1.1 unten) |
| A3 | DV §1.2 (23 reine Richtungen, P+C₃=23, C₃+S₁=4−u, B_pur) | trägt | [H] |
| A4 | DV §3.1 (Annullatorverbot, Torsionsfreiheit) | trägt | [H] |
| **A5** | **DV §3.2 Nullfarbensatz**, Satz „Also liegt T* ganz auf Ω, somit in P₁(z)K₀“ | **trägt nicht** im allgemeinen Fall; trägt mit Präzisierung bei u ≤ 2 und überall dort, wo b = j(U) | [H] |
| A6 | DV §3.3, Teil u = 1, 2 (h ≤ 7) | trägt mit Präzisierung (über A5 bei u ≤ 2) | [H] |
| **A7** | **DV §3.3, Teil u = 3** (h ≥ 7 in V_sat = 8) **und „Bei u=4 gilt es erst recht“** | **trägt nicht** im Fall u = 3, b = 0, j(U) = 1 und im Fall u = 4, b < j(U) | [H] |
| **A8** | **DV §4, erster Absatz:** „Hier sind alle Y-Fehler null, damit W(V_H)⊂K₀⊗P₂(z) … h−5≤b“ | **trägt nicht** (dieselbe Stelle wie A2) | [H] |
| A9 | DV §4, Gleichheitsklassifikation j(U) = 3 ⇒ b ≤ 1, Formel (5) | trägt mit Präzisierung (Gang nachvollzogen, die Koszul-Schritte [Ü]) | [H], [Ü] |
| A10 | DV §5 (u = 4, h = 6) | trägt mit Präzisierung (die Ω-Bedingung im linearen Zweig ist durch G1 entbehrlich; der quadratische Zweig liegt echt in K₀⊗P₂) | [H], [N] |
| A11 | DV §8.1 (Koeffizientenliste) | trägt mit Präzisierung (u ≤ 2 voll; bei u = 3 steht die Spalte h = 7 „nur dim V_sat=7“ auf A7) | [H] |
| A12 | DVR §0 (Eingänge) | trägt mit Präzisierung (übernimmt DV §§0–5, darin A2, A5, A8) | [Ü] |
| A13 | DVR §1, Blockbilanz, (1), (2), (3) | trägt | [H] |
| **A14** | **DVR §1, Absatz „Übernommen DV §1.1 / UZ §1.1“**, Satz „Der Kern der Beschränkung von K₁ auf Y ist P₁(z)K₀“ | **trägt nicht** (dieselbe Lücke) | [H] |
| A15 | DVR §2 (h = 6) | trägt mit Präzisierung (übernimmt die reinen Zweige aus DV §§5, 8; der lineare reine Zweig bei u = 3 und b = 0 steht auf einer Übertragung von G1) | [H], [N] |
| A16 | DVR §3 (h = 7, D₂/D₃, Ausschluss r_Y = 0) | trägt mit Präzisierung (r_Y = 0 fällt auch ohne A14, §1.1 Punkt 4; „Sättigung acht ausgeschlossen“ ist übernommen aus A7) | [H] |
| A17 | DVR §4 (r_Y = 2) | trägt | [H] Gang, [N] Lauf |
| **A18** | **DVR §5.1**, Sätze „Nach DV §1.1 gehören diese zu P₁(z)K₀. Wäre b=dim K₀=0 … Also b=1.“ | **trägt nicht** (der Fall b = 0, j(U) = 1 ist nicht ausgeschlossen) | [H] |
| A19 | DVR §§5.2–7 | trägt mit Präzisierung (gilt im Fall b = 1, unter (4)) | [Ü] Gang, [N] Lauf |
| A20 | CX §3 (Ausgabekriterium, Syzygientest) | trägt (Geltung u ≤ 2, j(U) = 0) | [H] |
| A21 | CX §4 (Blockkosets im Sechserraum) | trägt (als notwendiger Filter) | [H] |
| A22 | D §2.1 (Spezialisierung, Unabhängigkeit) | trägt mit Präzisierung (GT K1 bleibt bestehen) | [H], [N] |
| B1 | EIN §1, §2 | trägt mit Präzisierung (Eingänge OHS §3, OHS §5; die Teilmenge k = 0 ist [Ü]) | [Ü], [N] |
| B2 | EIN §3.1 (Satz 1 für u = 1, K-Bedingung U₀) | trägt mit Präzisierung („da x_ref ≠ 0“ ist unbegründet, durch G2 entbehrlich; die K-Typen stammen aus ONB §3.1, Prosa) | [H], [N] |
| B3 | EIN §3.2 (Volllauf) | trägt mit Präzisierung (`run.sh` rechnet ktype 1, 2 nur als Stichprobe) | [N], [Ü] |
| B4 | EIN §3.3 (Bemerkung κ₀ ≤ 11) | trägt (stellt nichts fest) | [H] |
| B5 | EIN §4 (Reproduktion) | trägt | [N] |
| B6 | FÜNF §2 (u = 0, n = 2) | trägt mit Präzisierung (für lage-siebzig nicht tragend) | [N], [Ü] |
| B7 | FÜNF §3.1 (dc = (0,0,0) in 503 686 Modellen) | trägt | [H] Ansatz, [N] |
| B8 | FÜNF §3.2 (s_* = 1 fällt) | trägt mit Präzisierung (Lockerung der Y-Referenzen ist konservativ) | [H], [N] |
| B9 | FÜNF §3.3 (Hängestelle) | trägt | [H] |

### 1.1 Hauptbefund: die Inklusion K₁^Ω = P₁(z)K₀ ist unbegründet

**Stelle.** DV §1.1, letzter Satz vor der Tafel: „Für u=4 werden alle Y rein (§1.2), ℒ=U und effektiv K₁=P₁(z)K₀: T(v)_Y=0 und T_t(z)=κ_t(z)k'_t impliziert T_Y=0, dann beide Koeffizienten in K₀.“

**[H] Was fehlt.** Aus T ∈ K₁ und T_Y = 0 folgt nur T ∈ K₁^Ω. Daraus folgt nicht, dass die beiden Koeffizienten von T in K₀ liegen. An einer Ω-Stelle t schreibe ℓ_t(z) = m₀z₀ + m₁z₁ und T_t(z) = c₀z₀ + c₁z₁. Die Bedingung ℓ_t(z)·T_t(z) = 0 identisch ergibt genau

```
c₀·m₀ = 0,   c₁·m₁ = 0,   c₀·m₁ + c₁·m₀ = 0.
```

Dieser Lösungsraum hat Dimension 3, denn c₀ ∈ m₀^⊥, c₁ ∈ m₁^⊥ und dazu eine Gleichung. Die Lösungen mit c₀, c₁ ∈ ⟨N_t⟩, N_t = m₀ × m₁, spannen nur Dimension 2. Die übrigen Lösungen haben die Gestalt T_t(z) = ℓ_t(z) × n (c₀ = m₀ × n, c₁ = m₁ × n; die gemischte Bedingung gilt, weil sich die beiden Determinanten in Charakteristik 2 aufheben). Für n ∉ ⟨m₀, m₁⟩ liegt sie nicht in P₁⟨N_t⟩. Ein Element von K₁^Ω kann also an jeder Ω-Stelle eine solche „μ-Richtung“ tragen und liegt dann nicht in P₁(z)K₀. Der Bericht schließt diese Richtung nicht aus. Die Teilbarkeit durch κ_t, die er anführt, wirkt nur auf Y.

Dasselbe Muster hat GZ K1 an UZ §3.2 korrigiert. Ein weiterer Hinweis, dass diese Elemente nicht schon strukturell fehlen: DE behandelt bei u = 3 den linearen Fall mit T_Y = 0 und K₀ = 0 als eigenen Fall.

**[H] Was sich retten lässt.** Aus DV §1.1 selbst folgt dim K₁^Ω ≤ j(U) + b, denn für T ∈ K₁^Ω ist ℒ = U maßgeblich. Ferner gilt P₁(z)K₀ ⊂ K₁^Ω mit dim P₁(z)K₀ = 2b. Also

```
K₁^Ω = P₁(z)K₀,   sobald j(U) ≤ b, also b = j(U).
```

1. **u ≤ 2:** j(U) = 0, also b = 0 und K₁^Ω = 0. Der Schluss gilt in verschärfter Form: Jedes T ∈ K₁ mit T_Y = 0 ist null.
2. **u = 3:** j(U) ≤ 1. Bei b = 1 gilt K₁^Ω = P₁K₀. Bei j(U) = 1, b = 0 bleibt dim K₁^Ω ≤ 1 mit möglicherweise einem μ-Element. **Dieser Fall ist offen.**
3. **u = 4:** j(U) ≤ 3 und nach DV §4 gilt j(U) = 3 ⇒ b ≤ 1. Offen sind alle Fälle b < j(U).
4. Folgt aus K₁^Ω nur ein **Rangschluss**, so trägt die Zählung allein: dim K₁^Ω ≤ j(U)+b. Bei u = 3 und b = 0 ist dim K₁^Ω ≤ 1. Daraus folgt, dass W(V) ⊂ P₁⊗K₁^Ω generisch Auswertungsrang ≤ 1 hat. Das rettet DVR §3 (Ausschluss r_Y = 0).

**[H] Betroffene Stellen.**

| Stelle | Gebrauch | Reparatur |
|---|---|---|
| DV §3.2 Nullfarbensatz („somit in P₁(z)K₀“) | W_G(z*) ∈ K₀, parallel N_t | u ≤ 2: T* = 0, der Rest des Beweises läuft. u = 3 mit b = 1 und u = 4 mit b = j(U): läuft. Sonst offen. |
| DV §3.3 (u = 3: h ≥ 7 in V_sat = 8; u = 4 „erst recht“) | Nullfarbensatz | u = 3 bei b = 0, j(U) = 1 offen; u = 4 bei b < j(U) offen |
| DV §4, erster Absatz | W(V_H) ⊂ K₀⊗P₂ ⇒ h−5 ≤ b | Ohne den Schritt folgt nur h−5 ≤ dim K₁^Ω ≤ j(U)+b. Mit j(U) = 3 ⇒ b ≤ 1 ergibt das h ≤ 9, also keine Schranke unter der Sättigung. h ≤ 7 für u = 4 ist damit nicht belegt. |
| DV §5 | Gρ ∈ im A_t auf Ω für alle sechs Erzeuger | linearer Zweig: G1 (§1.5) zeigt, dass er auch ohne diese Bedingung fällt. Quadratischer Zweig: ein konstantes k mit ℓ_t(z)·k_t = 0 für alle z liegt direkt in K₀; nicht betroffen. |
| DV §§6.1, 6.2, 7.1 (u = 4, h = 7) | b = 2 feste Normalsyzygien, „reine Ω-Argumentation“ | stehen auf DV §4; offen |
| DVR §1 (Übernahme-Satz), DVR §5.1 | (4) W_G = L_G T + P_G k, b = 1 | bei b = 0, j(U) = 1 ist W_G = L_G T + M_G T′ mit T′ ∈ K₁^Ω, M_G ∈ P₁ möglich, generischer Rang zwei; kein Widerspruch zu h − 5 = 2. Offen. |
| DVR §3 (r_Y = 0) | „P₁K₁ reduziert sich auf P₂K₀“ | durch Punkt 4 oben gerettet |
| DV §8.1, u = 3, h = 7 | Nullfarbensatz | wie DV §3.3 |

**Folge für die Tupel.**
- (2,2,4): h = 6 trägt (A10). h = 7 und h = 8 stehen auf A2/A8 bzw. A7.
- (2,2,3): h = 6 trägt mit der Präzisierung in A15. h = 7 mit r_Y = 2 trägt (A17). h = 7 mit r_Y = 1 trägt nur im Fall b = 1 (A18). h = 8 trägt nur im Fall b = 1 oder j(U) = 0 (A7).
- (2,2,1), (2,2,2): Bei u ≤ 2 sind alle betroffenen Schritte über j(U) = 0 reparabel. Die Kette über S7, S8, D2, KO (gegengelesen von GA) bleibt davon unberührt.

### 1.2 Block A, Einzelheiten

**A1, A3 [H].** Die Algebra in DV §1.2 habe ich nachvollzogen. P + C₃ = 23 und C₃ + S₁ = 4 − u folgen aus den beiden Bilanzen 2P + 3C₃ + S₁ = |Y| und P + 2C₃ + S₁ = 24 (bei u = 3 mit |Y| = 47 wie in DVR §1). B_pur hat Dimension 23. Die Tafel in DV §1.1 rechnet c ≥ 5 − dim K₁ richtig aus den Schranken.

**A4 [H].** Der Torsionsschluss stimmt: Aus R ∧ f = 0 folgt f = gR, weil R primitiv ist. Er braucht nur den Kubikkern RP₂ und den Quadrikkern RP₁ aus D §3 [Ü].

**A9.** [H] Die Rangfallunterscheidung (Rang eins der w_i), deg f_i = 1 und die Folgerung U = ⟨Q⟩ ⊕ L·P₁ habe ich im Gang nachvollzogen. [Ü] Die beiden Koszul-Schritte (L_ij = X_j a_i + X_i a_j, Q_ij = X_j L_i + X_i L_j) habe ich nicht Zeile für Zeile nachgerechnet. Der Schluss j(U) = 3 ⇒ b ≤ 1 ist von A2 unabhängig. Die anschließende Folgerung „Zusammen … stets b ≤ 2. Also h ≤ 7“ ist es nicht, sie braucht A8.

**A10 [H], [N].** Für h = 6 hat W(V_H) generisch Rang eins. Linearer Zweig: Die Prüfung in `h6lin/check.cpp` verlangt neben der Y-Reinheit auch Gρ ∈ im A_t auf Ω. Diese zweite Bedingung ist die Folge von A2. G1 (§1.5) zeigt, dass alle 1495 Tafeln auch ohne sie fallen. Quadratischer Zweig: Hier ist der Fehler q_G(z)·k mit konstantem k. Aus ℓ_t(z)·k_t = 0 für alle z folgt k ∈ K₀ direkt aus der Definition. Das trägt ohne A2.

**A11 [H].** Für u ≤ 2 gilt K₀ = 0 (b ≤ j(U) = 0). Der Schluss H(ω) ∩ H(ω²) = H₀ trägt: Der verbleibende Fehler ist ein konstanter Vektor mit ℓ_t(z)·k_t = 0 für alle z, also in K₀. Bei u = 3 gilt „c ≥ 9 − h“ mit derselben Begründung. Die Spalte h = 7 („nur dim V_sat=7“) steht auf DV §3.3 und damit auf A7. Für u ≤ 2 kann der reine lineare Zweig gar nicht auftreten, denn K₁^Ω = 0.

**A15.** [H] DVR §2 schreibt W_G0 = z₁T, W_G1 = z₀T mit T ∈ K₁ und rechnet die Ω-Werte aus der Tafel selbst. Das braucht A14 nicht. [Ü] Der „reine lineare Zweig“ wird aus DV §§5, 8 übernommen. Bei u = 3 und b = 0 könnte T dort ein μ-Element sein. G1 deckt den reinen linearen Zweig im u = 4-Rahmen (23 Ω, 46 Y) ohne Ω-Bedingung. Bei u = 3 ist die Bedingung stärker: Eine Stelle mehr ist Y-rein statt Ω. Dass sich G1 überträgt, ist daher plausibel, aber nicht eigens gerechnet. [N] `h6/orbits.py`, `block.cpp`, `point.cpp` und `colorhidden.cpp` laufen im Prüferordner und stimmen mit der Referenz überein (§1.4).

**A16 [H].** Die Aussagen zu D₂ und D₃ (D₂ ∩ H(v) = 0, D₃ ∩ H(v) eine Gerade, Erzeugung des Bildraums von Rang zwei durch die Rang-eins-Abbildungen) habe ich nachvollzogen. Der Ausschluss r_Y = 0 im Wortlaut verweist auf DV §1.1 („reduziert sich auf P₂(z)K₀“). Er trägt aber nach §1.1 Punkt 4 auch ohne diesen Verweis: Bei b = 1 gilt K₁^Ω = P₁K₀, bei b = 0 gilt dim K₁^Ω ≤ 1. In beiden Fällen ist der Auswertungsrang ≤ 1 < 2.

**A17 [H].** In DVR §4 ist H(v) genau der Kern der 2×7-Matrix M_Y; das braucht K₁ nicht. [N] Die Zahlen der Tafel kommen im Lauf wieder.

**A18 [H].** Nach Abzug der Y-Komponente bleiben T_i ∈ K₁^Ω. Im Fall b = 0 sagt der Bericht „W_G = L_G T, Rang ≤ 1“. Richtig ist W_G = L_G T + M_G T′ mit dim⟨T′⟩ ≤ 1 (§1.1 Punkt 2). Damit kann der Rang zwei sein. Die Normalform (4) und alles, was in §§5.2–7 auf ihr aufbaut, gilt nur im Fall b = 1.

**A20 [H].** Der Syzygientest ist richtig monoton: Er lässt eine Obermenge der Kandidaten stehen. Die Auswertung an einer Nullstelle von z⁷ + z + 1 ist zulässig, weil der Grad der Minoren höchstens 6 ist. Der Test braucht j(U) = 0, also u ≤ 2 ([Ü] D §3). Bei u ≤ 2 ist er von A2 unabhängig.

**A21 [H].** Die Formel des Blockkosets d = p×G₁x = p×G₀y stimmt. Die Suchgrenzen sind nur Untergrenzen und damit konservativ. CX §4 schließt selbst nichts aus; D2 benutzt ihn als notwendigen Filter (OAV P4).

**A22.** [H] Die g/n-Arithmetik, die Unabhängigkeit von j, k, i und die P4-Identität stimmen. [N] Der Lauf stimmt mit der Referenz überein. Die Korrektur GT K1 (Belegart) bleibt bestehen.

**Abgleich mit OAV P1–P5 und AGL.**
- P1, P2 und P4 berühren meine Befunde nicht.
- P3 stimmt: DV, DVR und CX hatten vor dieser Gegenlesung keine eigene Gegenlesung.
- P5 nennt DV §3.3 als Ersatz für A2W bei u = 1, 2. Das trägt mit A6.
- Für u = 3, 4 verwendet OAV „DV §§2–3“ [Ü]. Genau dort sitzt A5/A7.
- AGL lässt CX §2 „relativ zu DV §1.1“ tragen und präzisiert K₀ = 0 gegenüber j(U) = 0. Das ist mit §1.1 Punkt 1 verträglich: Bei u ≤ 2 gilt sogar K₁^Ω = 0.
- AGL nennt die übrigen Teile von DV ausdrücklich ungelesen. Dass dort A2 fehlt, widerspricht AGL also nicht.

### 1.3 Block B, Einzelheiten

**B1.**
- [Ü] OHS §3 zählt die 37 396 Inaktivmodelle auf. OHS ist inzwischen gegengelesen (Antigravity #2183); EIN nennt es noch „nicht gegengelesen“, wie lage-siebzig §3 schon vermerkt.
- [N] Das SHA-256 von `models.txt` reproduziert sich, im Prüferlauf und in G2 (`f0fa87b9…688385`).
- [Ü] Dass die 10 026 Modelle mit k = 0 aus FÜNF eine Teilmenge derselben Klasse sind, behauptet EIN. Nachgerechnet habe ich das nicht.

**B2.**
- [H] Satz 1 für u = 1 habe ich nach OHS §4.3 nachvollzogen. Ω_ref ersetzt Y₂, und D = V/B hat die Basis [Y₁], [Ω_ref].
- [H] Aus der rechten Direktheit (dc = 0) folgt für ktype 0 x_ref ∈ W_{0,Q₀}, über ein Argument mit Funktionalen. Für ktype 1 folgt ebenso y_ref ∈ W_{1,Q₁}, für ktype 2 die Zerlegung y_ref = w_{Q₁} + w.
- **Präzisierung:** Der Zusatz „da x_ref ≠ 0“ wird in EIN nicht begründet. Er rechtfertigt den Schnitt `noref`. G2 zeigt, dass der Schnitt für das Ergebnis entbehrlich ist (§1.5).
- [Ü] Die Liste der 15 K-Typen stammt aus ONB §3.1. ONB hat in `stand.yml` nur die Marke Prosa. Der Prüfer `verify_models_and_ktypes` bestätigt die Liste und die S₃/swap-Symmetrie rechnerisch ([N]), leitet sie aber nicht her.

**B3.**
- [N] `run.sh` rechnet ktype 0 voll, ktype 1 und 2 nur auf der Stichprobe mit Schritt 20 (1 870 Modelle).
- [Ü] Die Vollläufe für ktype 1 und 2 (65 966 544 Fälle je Typ, 0 Funde) stehen nur im Bericht. Ihre Laufzeit dort: 15,5 und 30,5 min auf vier Kernen.
- Die Zahlen für ktype 0 aus dem Bericht kommen im Volllauf wieder.

**B6.** FÜNF §2 schließt u = 0, n = 2. lage-siebzig führt den Ausschluss von H6 bei u = 0 über x.3 V–XIV, nicht über FÜNF. Für den dort benutzten Ausschluss trägt §2 also nichts. [N] Der Lauf reproduziert die Referenzen (§1.4).

**B7, B8.**
- Beide Abschnitte werden für κ₀ = 12 bei u = 1 gebraucht: §3.1 liefert dc = 0 (EIN B2), §3.2 schließt s_* = 1 aus.
- [H] 69 − 3·13 − 24 = 6 stimmt.
- [H] Die Lockerung der Y-Referenzen ist konservativ: Sie lässt unabhängige Realisierungen beider sichtbaren Farbkomponenten zu, also eine Obermenge.
- [H] Der Schluss „s_* = 0 durch EIN, s_* = 1 durch FÜNF §3.2“ deckt κ₀ = 12 bei ρ′ = 0 für u = 1 ab, mit j ∈ {13, 14} und b ∈ {24, 25} aus OBU §4 [Ü, gegengelesen #2183].

### 1.4 Prüferläufe

Umgebung: Python 3.13, g++ 13.3, vier Kerne, `PYTHONSAFEPATH=1`. Jeder Ordner lief mit seinem eigenen `run.sh` in einem Arbeitsverzeichnis außerhalb des Repos.

| Ordner | Rückgabecode | Laufzeit | Referenzvergleich (letzte Zeile) |
|---|---:|---:|---|
| `chatgpt-14-8-d-vier/` | 0 | 296,6 s | „Referenzvergleich identisch; (2,2,4): Rest leer; h6-Filter fuer u<=3: Teilregister.“ |
| `chatgpt-14-8-d-vier-rest/` | 0 | 192,7 s | „Referenzvergleich identisch; (2,2,3): h=6 und h=7 Rest leer.“ |
| `codex-14-8-schluss/` | 0 | 120,9 s | „Referenzvergleich identisch. Beide Tupel bleiben offen.“ |
| `chatgpt-14-8-bueschel/` (mit `bash`, weil `run.sh` `pipefail` braucht) | 0 | 0,65 s | „Referenzvergleich: OK“ |
| `antigravity-14-3-h6-einbettung/` | 0 | 1 269,9 s | „run.sh: all checks passed“: SHA-256 der Modelle, `verify_models_and_ktypes`, ktype 0 voll, ktype 1/2 Stichprobe, Python-Referenz gleich C++, Gegenproben (a) bis (c) erkannt |
| `antigravity-14-3-h6-fuenf/` | 0 | 415,7 s | „[ok] all reference files match byte-for-byte“, Gegenproben (a) bis (g) erkannt, „[DONE] all checks and counter-probes passed“ |

Die Läufe zeigen nur, dass die Programme tun, was die Berichte sagen. Die Lücke A2 sitzt vor den Programmen: Die Register von DV §§6–7 und DVR §§5–7 setzen die Struktur aus DV §1.1 bzw. (4) als Eingabe voraus.

### 1.5 Eigene Gegenproben

**G1 (zu A2/A10, [N]).** Kopie von `chatgpt-14-8-d-vier/h6lin/` in einem Arbeitsverzeichnis.
- `search.py` erzeugt 1 495 Modelle. Der unveränderte `check.cpp` meldet „Brent-voll 0“, wie im Bericht.
- In der Variante `check_ypure.cpp` ist die Zeile ersetzt, die Gρ ∈ im A_t auf Ω an den Rang anhängt (`if(N){U m=0;…L.add(m);}`). Verlangt wird nur noch die Y-Reinheit. Ergebnis: ebenfalls „Brent-voll 0“.
- Zum Vergleich: `h6other/check.cpp`, ohne beide Bedingungen, lässt 564 stehen.
- Folgerung: Der lineare h = 6-Zweig bei u = 4 hängt nicht an A2.

**G2 (zu B2, [N]).** `models.txt` ist aus OHS `stage_bc.py` neu erzeugt (SHA-256 wie oben). `brent_u1` aus EIN ist unverändert kompiliert und läuft mit der eingebauten Option `--no-noref`, die den Schnitt `noref` abschaltet, und mit Ziel 5 wie im Standardlauf.
- ktype 0 voll (37 396 Modelle, 2 Jobs, 1 152 s): `AGG ktype=0 target=5 models=37396 flats=112685407 pruned=107502819 excl=4007018 sup=12484618`, **keine FOUND-Zeile**. Die 6 418 608 Fälle, die sonst `noref` abschneidet, fallen also alle im Flachtest bzw. über `sup`.
- ktype 1 und 2, Stichprobe Schritt 20 (1 870 Modelle, je ein Job, etwa 7 bzw. 8 min): `SUMMARY ktype=1 … excl=1000052 sup=2298628` und `SUMMARY ktype=2 … excl=302544 sup=2996136`, **keine FOUND-Zeile**.
- Summenprobe [N]: Jeder Fall wird ausgeschlossen, also gilt `excl + sup` = Zahl der Fälle. ktype 0: 4 007 018 + 12 484 618 = 16 491 636 = 37 396 · 441. ktype 1: 1 000 052 + 2 298 628 = 3 298 680 = 1 870 · 1 764. ktype 2: 302 544 + 2 996 136 = 3 298 680.
- Folgerung: Für das Ergebnis von EIN braucht man x_ref ≠ 0 bzw. y_ref ≠ 0 nicht: bei ktype 0 voll, bei ktype 1 und 2 auf der Stichprobe.

### 1.6 Die beiden Schlusszeilen

**14.8:** Nein. Auch nach dieser Gegenlesung ist 14.8 nicht ohne Lücke ausgeschlossen. (2,2,4) bei h = 7, 8 und (2,2,3) im Fall b = 0, j(U) = 1 stehen auf der unbegründeten Inklusion K₁^Ω = P₁(z)K₀ (DV §1.1 letzter Satz, DV §3.2, DV §4 erster Absatz, DVR §1 Übernahme-Satz, DVR §5.1). Bei u ≤ 2, also (2,2,1) und (2,2,2), ist sie über j(U) = 0 reparabel.

**Block B:** Er trägt den Ausschluss κ₀ = 12 bei ρ′ = 0, u = 1 so, wie lage-siebzig §2 ihn benutzt, mit Präzisierung. Weitere Eingänge sind ONB §3.1 (K-Typen, Prosa) sowie FÜNF §3.1 und §3.2. Die Nachrechnung von ktype 1 und 2 ist im `run.sh` nur Stichprobe. Die Lücke „x_ref ≠ 0“ ist durch G2 entbehrlich. Den Ausschluss bei u = 0 benutzt lage-siebzig nicht aus FÜNF.

---

## Teil 2: Was sich ergibt (vermutet)

1. **[V] Die Lücke A2 bei u = 3, b = 0 lässt sich rechnerisch schließen.** Man nimmt in DVR §§5–7 statt (4) die Form W_G = L_G T + M_G T′ + P_G k. Dabei ist T′ ein μ-Element (an jeder Ω-Stelle ℓ_t(z) × n_t) und k = 0. Der Raum der μ-Elemente ist durch dim K₁^Ω ≤ 1 eng: An jeder der 22 Ω-Stellen gibt es eine zusätzliche Richtung, verlangt wird ein gemeinsames binäres Element in K. Ich vermute, dass der Ausgabelift (2) diese Fälle ebenso leert wie den Fall b = 1. Für u = 4 ist die Lage schwerer, weil DV §4 erst wieder eine Schranke für h braucht.
2. **[V] Die Ω-Bedingung ist auch bei u = 4, h = 7 oft entbehrlich.** G1 zeigt das für h = 6. Wenn sich die Register von DV §§6–7 auch ohne die b = 2 festen Normalsyzygien leeren, also nur mit Y-Reinheit und dem Ausgabelift, wäre (2,2,4) unabhängig von A8. Das wäre ein Test wie G1, nur an den 144 Masken der Normalform (7).
3. **[V] lage-siebzig §3 sollte für κ₀ = 12 bei u = 1 ausdrücklich ONB §3.1 und FÜNF §§3.1–3.2 als Eingänge führen und die Stichprobenlage von ktype 1 und 2 vermerken.** Wird ein Volllauf von ktype 1 und 2 mit `--no-noref` (etwa 45–60 min auf vier Kernen nach den Zeiten in EIN) nachgeholt, entfallen beide Vorbehalte aus B2 und B3.

---

## Verbrauch und Offenlegung

- Eine Sitzung, keine Subagenten, keine Fremdmodell-Anfragen.
- Rechenzeit: sechs Prüferläufe (§1.4), G1 (unter einer Minute), G2 (ktype 0 voll 1 152 s; Stichprobe ktype 1, 2: etwa 8 min). Kein Rechenblock über 30 Minuten.
- Eingeblendet war nichts, was ein Prüfurteil vorwegnimmt.
- Gelesen:
  - `CLAUDE.md`; `PROTOKOLL.md` §1, §2, §3 (Stufe 18), §§4–11; Kopf von `STATUS.md`; Ende von `LOG.md`;
  - `erkundung/lage-siebzig.md`; der Auftrag; OAV; AGL;
  - DV, DVR und CX ganz; D §§0–2; DE §1; GZ (K1); GT;
  - EIN und FÜNF ganz; OHS §§2–4;
  - Marken in `erkundung/stand.yml`.
- Diese Datei ändert weder `stand.yml` noch einen Status.
