Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: Dots Normalenquotienten-Bericht (Relationspreis)

Auftrag: `erkundung/char2-allgemein/auftrag-opus-gegenlesung-normalen-relationspreis.md` (Auftragsnummer `opus-gegenlesung-normalen-relationspreis`). Gegenstand: `erkundung/char2-allgemein/chatgpt-f2-normalen-relationspreis.md` (im Folgenden NR) mit dem Prüferordner `chatgpt-f2-normalen-relationspreis/`. Lesestand `main` bei ecd8f45.

Kennzeichnung: **[H]** von Hand nachvollzogen, **[N]** nachgerechnet, **[Ü]** übernommen, **[V]** vermutet.

Kurznamen wie in NR: OST = `opus-14-3-h6-saettigt.md`, OFZ = `opus-14-3-h6-fall-zwei.md`, OGL = `opus-14-3-h6-gleichheit.md`, ORR = `opus-14-3-h6-rho-eins-rest.md`, OAX = `opus-14-3-h6-abgleich-x-drei.md`, AGU = `antigravity-14-3-h6-u-eins-zwei.md`.

## 0. Kurzfassung

| Punkt | Urteil |
|---|---|
| (a) §1.1 Satz N, (G), D_N gegen r_N | trägt mit Präzisierung |
| (b) §1.2 Kopplungskern, (C0) | trägt |
| (c) §2 Abschluss C, Monotonie, Vollständigkeit, N6, NL | trägt mit Präzisierung |
| (d) §3 (Nin), (SLOT), (ONE) | trägt |
| (e) §4 Übernahmen, (Klein), Graphlemma, §4.3 | trägt mit Präzisierung |
| (f) §5 Satz N0, Lockerung, Volltest | trägt; die Nullfarbenannahme ist rechnerisch entbehrlich (§2.6) |
| (g) §6 Tafel der vier Zeilen | trägt |
| (h) §7 Transfer m = 15 | trägt als Filter |
| (i) §8.1 Satz BM, Anschluss an OST §4.4 | trägt |
| (j) Prüferordner | Rückgabecode 0, 190 s, 11 von 11 Referenzen gleich. Gegenproben zeigen, was NR sagt (zwei kleine Einschränkungen, §2.10) |

Ich habe keine Stelle gefunden, an der die vier Ausschlüsse von §6 brechen. Sie gelten relativ zu den übernommenen Eingängen. Der schwächste Eingang ist weiter **OGL Lemma K**. Es ist nicht fremd gegengelesen, und alle vier Zeilen hängen daran (§2.5). Die Übernahmen aus meinen Berichten (OFZ, OGL, ORR, OST, OAX) sind richtig wiedergegeben.

## 1. Rahmen der Gegenlesung

Gelesen habe ich NR ganz, dazu den ganzen Prüferordner: alle Programme, `README.md`, `REPLAY.txt`, Referenzen. Von meinen Berichten habe ich OFZ und OST ganz gelesen, aus OAX die Tafel und §4, aus OGL die Lemma-E-Stellen. Die Zeilen des 82er-Registers habe ich mit `opus-14-3-h6-fall-zwei/ref/register.txt` abgeglichen. ORR Lemma G habe ich über OFZ (E2) nachgerechnet und nicht neu gelesen.

## 2. Teil 1: Urteile

### 2.1 (a) Satz N, gemeinsame Spannbedingung, D_N und r_N — trägt mit Präzisierung

**[H] Satz N (d_n ≤ i_n).** Ich habe den Beweis nachgerechnet.
- Die Kontraktion n⊗(X → X_n) ist mit Π verträglich. Der Kern der kontrahierten Pfadabbildung X_n⁴ → X_n³ ist genau τ(X_n).
- Paarprodukte gehen auf null: Bei n(p) = 0 verschwindet der linke Faktor, bei n(p) = 1 liegt w in W_n.
- Inaktive gehen auf null, und zwar das Produkt selbst, nicht nur modulo etwas. Die Begründung „zwei Punkte außerhalb ker n, deren Rechte a_i, b_i erzeugen“ stimmt.
- Für ein Aktives gibt (L) kontrahiert Π_n(Ω) = Σ t_k Π_n(Y_k). Die Y mit n(P_k) = 0 kontrahieren zu null. Also gilt Π_n(ℛ_n) ⊂ ⟨Π_n(Y_k) : n(P_k) = 1⟩ und damit dim ℛ_n ≤ d_n + i_n.
- Untere Schranke: Jedes Element von ℛ_n hat die Form (n(p), n(q)) ⊗ (x̄, ȳ). Kontrahiert man die zwei linken Koordinaten von τ(X_n), erhält man X_n² mit der Dimension 2d_n. Die rechten Faktoren einer Rang-eins-Basis spannen das. Also gilt dim ℛ_n ≥ 2d_n.

Satz N trägt ohne H-Auswertung und ohne θ, wie NR sagt. Er braucht nur τ(E) ⊂ P, also die Brent-Bedingung selbst.

**[H] (G).** Ξ annulliert B^E, denn n(P)·w̄ = 0 für w ∈ W_{c,P}. Ξ annulliert auch C_in: Bei n = n_i ist n(q_i) = 0, sonst liegt a_i in W_n. Die Spannaussage E = B^E + C_in + ⟨e_κ⟩ ist der ungesättigte Satz 1.

**Präzisierung:** NR §1.1 verweist dafür auf OST §4.3. OST beweist Satz 1 aber nur in der gesättigten Lage (κ₀ = 12, fünf Aktive). Für die vier Zeilen mit κ₀ = 8, 9, 10 ist der richtige Eingang OFZ (E8), also Satz 1 ohne Sättigung nach OGL §2, mit 17 − κ₀ Aktiven. Inhaltlich ändert sich nichts, der Beweis von OST §4.3 benutzt die Sättigung nicht.

**[H] D_N gegen r_N.** Es gilt r_N = rank(Ξ*) = dim Σ_n n⊗Z_n. Die Rang-eins-Tensoren n⊗z im Annullator von B^E sind genau die mit z ∈ Z_n. Der Unterschied zwischen D_N und r_N ist der Kern von (z_n) ↦ Σ n⊗z_n. Das ist richtig, und D_N = r_N gilt im Allgemeinen nicht. Das zeigt die Gegenprobe von §8 (D_N = 7, r_N = 6).

### 2.2 (b) Kopplungskern und (C0) — trägt

**[H]** T ist der Annullator des Bildes der Diagonalabbildung X → ⊕ X_n, also T^⊥ = Menge der gemeinsamen Projektionen. Die Blöcke Z_n ⊂ X* injizieren in J/T ≅ Bild(J → X*). Daher ist b_N die Dimension von Σ_n pr_n T in X*.

Der Schluss auf pr_n T ⊂ X_in^⊥ stimmt. Für ein Inaktives mit Normale n₀ und eine Relation Σ z_n = 0 gilt: z_n(a_i) = z_n(b_i) = 0 für n ≠ n₀, also auch z_{n₀}(a_i) = z_{n₀}(b_i) = 0. Das braucht nur, dass jedes Inaktive genau eine Normale hat. Sättigung, Punktdirektheit und eine Kernbeschreibung braucht es nicht, wie NR sagt.

### 2.3 (c) Abschluss C, Monotonie, Vollständigkeit, N6, NL — trägt mit Präzisierung

**[H] Kontrahierte (L) und Hebung.** Bei (a, b) ≠ (0, 0) sind genau zwei der drei Koeffizienten a, b, a + b gleich 1. Dann sind x̄, ȳ bestimmt, und die dritte Komponente von h muss null sein. Im Fall a = b = 0 verschwindet der Ausgabeterm b(x̄ + ȳ). Die Ausgabe ist also für jeden zulässigen Schlüssel eindeutig. Das entspricht `glue.lift` und `glue.psi`. Ich habe die Tabelle path/psi mit OST §4.2 für alle drei Nullfarben verglichen.

**[H] Monotonie und Exaktheit.** NR sagt in §2.1 nur „Ein wirklicher Relationsraum T_w muss T₀ enthalten“. Der Induktionsschritt sollte ausgeschrieben werden:
- Aus T_k ⊂ T_w folgt ℱ(T_w) ⊂ ℱ(T_k), also W(T_w) ⊂ W(T_k).
- Nach (G) gilt I(T_w) ⊂ W(T_w). Daraus folgt W(T_k)^⊥ ⊂ I(T_w)^⊥, also M_j W(T_k)^⊥ ⊂ T_w.
- Der kleinste Fixpunkt liegt also in jedem wirklichen T_w.
- Alle Abbruchtests sind monoton: Blockinjektivität, Fortsetzbarkeit der Y-Rechten und der Schlüsselrechten, voller Blockrang von W.

Die Umkehrung W(T₀) ⊂ I(T₀) im stationären Fall stimmt. Jeder zugelassene Schlüssel hat Rechte in T₀^⊥, die Y-Rechte eingeschlossen. Seine Ausgabe ist also Ξ eines Elements von A⊗T₀^⊥.

**[H] Oberraumsuche (`closure.sup_search`).** Sie durchläuft alle Oberräume des kleinsten Fixpunkts, indem sie Vektoren anfügt und nach reduzierter Stufenform entdoppelt. Wird ein Raum an einem monotonen Test verworfen, fehlen seine Oberräume nicht: Sie scheitern am selben Test. Akzeptiert wird bei b_N ≤ cap und dim W(T) = dim I(T). Das genügt, weil W(T) ⊂ I(T) immer gilt. Die GL(d_n)-Normierung je Block ist zulässig: Blockdiagonale Basiswechsel bilden T, die Schlüssel und die M_j verträglich ab.

**[H] Vollständigkeit des endlichen Tests.**
- Σ_n i_n = 4 + 4 = 8, weil jeder Punkt außerhalb von genau vier Kernen liegt.
- (P₁, P₂) = (1, 1) oder (1, 2) bis auf GL₃.
- Alle 9 Nullfarbenpaare, d_n ∈ [0, i_n], alle 126 Schlüssel, Wiederholungen erlaubt.
- Zählung der Signaturen mit D_N ≥ 7: bei gleichen Punkten 5 d-Tupel × 9 = 45 (36 + 9), bei verschiedenen 7 × 9 = 63 (54 + 9). Zusammen 108, wie NR sagt.

**[N] Eigene Nachrechnung N6.** Mit `closure.solve` über alle D_N = 7-Signaturen bei verschiedenen Punkten bestehen genau (1,1,1,0,1,1,2) und (1,1,2,0,1,1,1), je mit allen neun Nullfarbenpaaren. Das sind die 18 von NR §2.2. Mit `maxcore = 2` besteht keine (`ref/core2.txt`). `absolut.py` zeigt r_N ≤ 6 über W(0) ⊇ W(T_w). Das ist schlüssig, weil T = 0 die größte Schlüsselmenge erlaubt.

**NL [H]+[N].** Die Ebenenmaske in `small_tests.universal(plane=True)` lässt nur p, q < 4 zu, also ⟨1, 2⟩ ∖ 0. `ref/plane.txt` hat bei allen D_N ≥ 5 keinen Fund, ohne Kernschranke. Das trägt.

**Präzisierung:** Der Satz „r_N ≤ 6 für jede Lage“ in NR §2.2 ist richtig, wird aber in §6 nirgends benutzt. Benutzt wird nur D_N ≤ 6 bei b_N ≤ 2.

### 2.4 (d) (Nin), (SLOT), (ONE) — trägt

**[H] (Nin).** W_n^in ist der Spann von {a_i, b_i : n_i ≠ n}. Daraus folgt X_in/W_n^in ≅ F_{I_n}/pr_{I_n}K. Die gemeinsame Surjektivität X_in → ⊕_n X_in^{(n)} folgt aus F = ⊕_n F_{I_n}.

**[H] (SLOT).** W_n = (n⊗id)(B^E) stimmt. Mit einer Basis aus B_in^E und s reinen Punktpfaden tötet jeder Zusatzpfad in den vier Normalen mit n(P) = 1 höchstens eine Richtung. Die Schranke hängt nicht davon ab, ob die Werte der Zusatzpfade in X_in liegen. Damit ist die Sorge aus OFZ §4 erledigt („bei (8, 0, 3, I, 13) kann ein Slot in X_in liegen“): (SLOT) braucht die Slotlage nicht.

**[H] (ONE), Fall s = v = 1.**
- Eine Normale n mit n(P₁) = n(P₂) = 0 gibt es immer, auch bei P₁ ≠ P₂.
- Läge z in X_in, so bliebe die äußere Richtung in X_n übrig, denn alle W_n liegen dann in X_in. Das gäbe d_n ≥ 1 > i_n = 0.
- Also gilt z ∉ X_in. Das stimmt mit OFZ §4 überein (dort aus Lemma E).
- Bei n(P_*) = 0 ist W_n = W_n^in ⊂ X_in. Daraus folgt X_n = X_in/W_n^in ⊕ ⟨z⟩ und damit (ONE).

### 2.5 (e) Übernahmen, (Klein), Graphlemma — trägt mit Präzisierung

**[Ü/H] Übernahmen aus meinen Berichten.** Alle richtig wiedergegeben:
- K_loc = (L₀, 0) + (0, L₁) + diag L₂ mit dim K_loc = Tot bei k = 0 (OST §3.1, OFZ §3.3).
- K = K_loc ⊕ ⟨(r_α, 0)⟩ bei e = r: OFZ (E4), OGL Lemma K.
- e = r in den vier Zeilen: drei Zeilen über slackS = 0 und Lemma E, (8, 0, 3, I, 13) über Tot ≥ 0. Wörtlich wie OFZ §3.3.
- K4 modulo B_in^E: OFZ (E7). Hilfssatz 2: OFZ (E5).
- β_in = 3κ − Tot − 1 folgt aus ORR Lemma G: dim B_in = j + κ − k + e − 1 und Tot = 2κ − j + k − e. Nachgerechnet, unabhängig von k.

**[H] (Klein).** Die lokalen Basiswörter in L_{c,P} sitzen auf Inaktiven mit P auf ihrer Geraden, also auf höchstens drei Normalen. Die (r_α, 0) liegen nur in a-Koordinaten, also gilt Σ_n rk pr_{I_n} ⟨r_α⟩ ≤ Σ |I_n| = κ. Die Schranke Σ d_n^in ≥ κ − 3 Tot stimmt.

Gleichheitsfall: Gleichheit verlangt, dass die r_α-Projektion in jeder Normale den ganzen a-Teil von I_n erzeugt. Dann verschwinden alle a_i in X_in^{(n)}, für i ∉ I_n ohnehin. Das stimmt.

**[H] Graphlemma §4.2.** Ich habe jeden Schritt nachvollzogen.
- Komponenten von l ∈ L₁ ∩ L₂ bleiben in L₁ ∩ L₂, weil eine Gruppe ganz in einer Komponente liegt. Aus (l′, l′) + (0, l′) folgt (l′, 0) ∈ K_loc.
- Hat eine Komponente nur einen q-Punkt oder nur einen r-Punkt, widerspricht das K4. Die Identität q_i⊗a_i ≡ r_i⊗a_i modulo B_in^E kommt von p_i⊗a_i ∈ B₀.
- Zwei Komponenten bräuchten mindestens 8 Gruppen, also Tot ≥ 8. Bei Tot ≤ 5 gibt es also genau eine, mit g ∈ {4, 5}.
- Jede Adresse (Q, R) legt die Gerade, also die Normale, fest. Die Projektionen von l|_Q und l|_R auf I_n liegen im Spann der Adressenindikatoren mit Normale n. Die Summe über n ist höchstens die Zahl der Adressen, also 2·2 = 4 oder 2·3 = 6.
- Die übrigen Basiswörter tragen je höchstens 3, die aus L₀ nichts. Das gibt Σ ≤ 7 und (Graph) Σ d_n^in ≥ κ − 7.
- Der Weg über die b-Koordinaten stimmt: Die (r_α, 0) und L₀ haben keinen b-Anteil, also ist X_in^{(n)} modulo den a-Bildern gleich F^b_{I_n}/pr^b(L₁ + L₂).

**[H] §4.3.** α ↦ r_α ist linear. Nach Lemma K (3) hat die Klassenabbildung A* → K/K_loc den Rang r = 2, also einen Kern α₀ ≠ 0. Die Zerlegung r_{α₀} = l₀ + l mit l ∈ L₁ ∩ L₂ stimmt. Ist l = 0, so ist w_P = 0 an den vier Punkten mit α₀(P) = 1. Dann bleiben höchstens drei Punkte mit w_P ≠ 0, gegen Hilfssatz 2.

**Präzisierung (Abhängigkeit von Lemma K).**
- Zeilen 1 bis 3 brauchen die Inklusion K ⊂ K_loc + ⟨(r_α, 0)⟩, also die Gleichheit in Lemma K bei e = r.
- Zeile 4 braucht zusätzlich Lemma K (1) und (3) für §4.3.

Lemma K ist nicht fremd gegengelesen (OFZ §8). NR legt das offen. Eine Fremdgegenlesung von OGL §7 ist damit die eine Lücke, an der alle vier Zeilen hängen. Kleiner Punkt: „die übrigen Tot − g Basisrichtungen“ in NR §4.2 schließt die Richtungen aus L₀ ein. Die Rechnung ist richtig, der Satz „L₀ trägt keinen b-Koordinatenrang“ sagt das nur kurz.

### 2.6 (f) Satz N0 und seine Lockerung — trägt; Nullfarbenannahme entbehrlich

**[H] Lockerung.** Bei n(P_*) = 0 ist π_n(X_in) = U_n und die z-Koordinate von π_n(X_in) null. Daraus folgt:
- Der z-Anteil von (id⊗π_n)(B_c) ist genau [c = c_*] P_*⊗z.
- Der U-Anteil liegt in L_n⊗U_n, für die Nullfarbe unter der Annahme sogar in 0.

Die Unabhängigkeit der U_n über n folgt aus der Surjektivität in (Nin). Die z-Bits einer Rechten sind auf den drei Slotnormalen dieselben. Der Rang D_N − 1 ist richtig: Die z-Bits von Ξ(p⊗z) sind (n₁(p), n₂(p), n₃(p)) mit n₃ = n₁ + n₂. Das Ersetzen durch größere Räume ist also zulässig, und jede wirkliche Lage besteht die Lockerung.

**[H] Volltest.** In `small_tests.pure_test` und `pure_ref.main` laufen:
- d_n zwischen [n(P_*) = 0] und i_n mit Summe 5 oder 6;
- alle sieben P_*, beide Ankertypen, alle Nullfarben und Slotfarben.

Je 756 Signaturen, wie NR sagt. Für D_N ≥ 7 greift N6, denn b_N ≤ m − j = 1.

**Zwei Abweichungen vom Text, beide unschädlich:**
- `pureglue.py` prüft in den Farben 1 und 2 auf dem U-Teil nichts, also mit dem noch größeren Raum A⊗U_n statt L_n⊗U_n. Es lockert stärker, als §5 sagt, und schließt trotzdem aus.
- `pure_ref.py` prüft L_n⊗U_n wie im Text.

**[N] Eigene Zusatzrechnung.** Die Skripte stehen in §5.
1. Relationsfarbe 1 oder 2 statt 0: `pureglue.solve(..., zero=2)` und `zero=4` geben je 0 von 756 bei Summe 5 und 6. N0 hängt also nicht an der Farbsymmetrie, mit der die Relationsfarbe auf 0 gelegt wird.
2. **Ohne Nullfarbenannahme:** `pureglue.solve(..., zero=0)` gibt 0 von 1 512. Eine Abwandlung von `pure_ref.py` gibt ebenfalls 0 von 1 512. In ihr gilt für alle drei Farben auf dem U-Teil die Lockerung L_n⊗U_n, auf dem z-Teil bleibt alles exakt. Laufzeit etwa 85 s.

Damit gilt in der Lockerung: **Bei v = s = 1 und b_N ≤ 2 ist Σ d_n^in ≤ 1**, ohne dass die a-Werte verschwinden. Ausgeschlossen wird allein durch die exakte z-Koordinate der vollen Tensorgleichungen zusammen mit dem Spannrang. Folgen für §6:
- Die Gleichheitsschlüsse in §4.1 und §4.2 sind für die Zeilen 3 und 4 entbehrlich.
- Zeile 3 braucht nur (Klein) mit Σ d_in ≥ 3 > 1.
- Zeile 4 braucht nur (Graph) mit Σ d_in ≥ 3 > 1, und dafür §4.3.

Die Ausschlüsse werden dadurch nicht stärker. Sie hängen aber an weniger Schritten. Das ist auch die bessere Lean-Reihenfolge.

Zur Kontrolle: `glue.solve` (nur kontrahiert, z-Bits gemeinsam) lässt beim Modell aus §4.4 noch 81 Lagen zu. Die Exklusion kommt also wirklich aus der vollen z-Gleichung und nicht aus einem Programmfehler, der alles verwirft. Der Test kann bestehen (§2.10).

### 2.7 (g) Tafel der vier Zeilen — trägt

**[H]** Ich habe jede Zelle gegen OFZ §3.2, §3.3 und das Register abgeglichen, mit β = 25, m = 14:

| Zeile | Tot | e | β_in = 3κ − Tot − 1 | s = 25 − β_in | v = 14 − j | Schluss |
|---|---:|---:|---:|---:|---:|---|
| (8,0,3,I,12) | 1 | 3 | 22 | 3 | 2 | Klein ≥ 5; SLOT: D_N ≥ 5 + 14 − 12 = 7; C0: b_N ≤ 2, N6: D_N ≤ 6. Widerspruch. |
| (8,0,3,I,13) | 0 | 3 | 23 | 2 | 1 | Klein ≥ 8; SLOT: D_N ≥ 8 + 7 − 8 = 7; b_N ≤ 1, N6. Widerspruch. |
| (9,0,3,I,13) | 2 | 3 | 24 | 1 | 1 | Klein ≥ 3; ONE: D_N = Σ d_in + 3; N0 (auch ohne Nullfarbenannahme, §2.6): Σ d_in ≤ 1. Widerspruch. |
| (10,0,2,I,13) | 5 | 2 | 24 | 1 | 1 | §4.3 gibt l; Graph ≥ 3; wie oben. Widerspruch. |

Die Werte stimmen mit dem Register überein. In den Zeilen 1 und 2 braucht der Schluss weder ONE noch N0, wie NR sagt.

Die Stichprobenangaben stimmen mit `ref/models.txt` überein: Σ d_in ∈ {5, 6} bei κ = 9 (32 und 199 Modelle), Σ d_in ∈ {4, 5} bei κ = 10 (2 und 75). Ebenso die Zahlen 128 037 857, 25 204 969, 48 334 und 40 600/860 Kernstunden mit OAX §1 und §4.

### 2.8 (h) Transfer auf m = 15 — trägt als Filter

**[H] (m15N).**
- Aus β = Σ dim C_p − dim ∩C_p folgt dim ℒ = 35 − β − s − (5 − s) = 30 − β = 3. Die einzige Relation der sieben p⊗p ist ihre Summe.
- Die vier Punkte mit n(p) = 1 spannen A und haben die Summe 0. Daher entspricht Z_n genau den Elementen von ℒ, die auf ker n ∖ 0 verschwinden.
- Die Bedingung, dass der Schnitt von sechs R_q null ist, ist notwendig, denn ein Nichtnullwort hätte sonst nur an einem Punkt einen Wert.

**[N]** Die Tafel in §7.2 ist in sich stimmig: 82 824 + 515 550 + 4 776 828 = 5 375 202 und 648 578 + 4 523 743 + 9 510 459 = 14 682 780. Außerdem gilt 5 292 378 + 82 824 = 5 375 202 nach `ref/m15code.txt`.

**Bewertung:** Ein Filter auf abstrakten Kernsignaturen, kein Ausschluss. Er hängt an X3-IV (nicht fremd gegengelesen): Ausrichtung der reinen Pfade, ℰ als Isomorphie, die gemeinsame Ebene L der Aktiven und beider Y-Punkte, genau zwei Y-Referenzen. NR sagt das selbst. Zwei Punkte zur Grenze:
- NL braucht nur die Ebenenlage, nicht die Ausrichtung.
- Die Zahlen 36 und 54 bestehender d-Vektoren sagen nichts über tatsächliche C_p-Wahlen.

### 2.9 (i) Satz BM und Anschluss an OST §4.4 — trägt

**[H]** Ein k-Minor ist ein Polynom vom Grad ≤ k in u. Seine multilineare Reduktion hat nur Monome mit |S| ≤ k. Verschwindet er an allen Indikatoren mit |I| ≤ k, so sind nach Möbius-Inversion alle Koeffizienten null. Die Schärfe an diag(x₁, …, x_k) stimmt.

Zum Anschluss: Im Bildtest von OST §4.4 ist die Spaltenmatrix (f_κ(u) mod M_I)_{κ∈I} linear in einer Basis des Bildes. „Rang = dim Q/M_I“ ist also genau BM mit M₀ = 0. Ein Fund bei kleinem Gewicht ist ein echter Fund, und kein Fund bei kleinem Gewicht heißt kein Fund überhaupt. Die Zählungen 2 325, 12 951, 55 455 und 1 271 626 habe ich nachgerechnet (Σ_{i≤j} C(24, i)).

### 2.10 (j) Prüferordner

**[N] Lauf:** `PYTHONSAFEPATH=1 sh run.sh` in `chatgpt-f2-normalen-relationspreis/`, Python 3.13.18, g++ 13.3.0, ohne CPU-Bindung.
- Rückgabecode 0, **190 s** Wandzeit (NR: 143 s auf zwei gebundenen Kernen).
- Alle **11 Referenzvergleiche identisch**.
- `sha256sum -c SHA256SUMS` und `sha256sum -c INPUT.sha256`: alle OK.

**Eingangsdateien:** `input/models_*.txt` unterscheiden sich von meinen `opus-14-3-h6-fall-zwei/ref/models_*.txt` je um einen zusätzlichen Zeilenumbruch am Dateiende, sonst byteweise gleich. „Unverändert“ (README) stimmt also inhaltlich, nicht byteweise. Der Leser ist zeilenbasiert, das ist unschädlich. Die vier universellen Ausschlüsse benutzen die Dateien nicht.

**Gegenproben:**
- §8, allgemeiner Zeuge: `probes.general_witness` baut T^⊥ explizit, wählt Y-Rechte als Fortsetzungen und prüft für jeden der 126 Schlüssel alle Paare wirklicher projizierter Rechten. Ergebnis wie in NR §8: 8 Schlüssel, Rang des Ausgabebildes und des Zielbildes je 6, b_N = 3. Das zeigt, dass die Lockerung ohne Kernschranke bei D_N = 7 besteht. N6 braucht die Kernschranke also wirklich.
- §4.4, Inaktivmodell mit Σ d_in = 3: `random_low.check` prüft dim X_in = 13, keine Nullwerte, die lokalen Codes, genau eine Punktrelation in Farbe 0, Direktheit (Rang 24), K4 (Rang 33), paarweise Gruppenunabhängigkeit (f₁) und Hilfssatz 2. `normal.local` gibt (0,1,0,0,1,1,0). Das Modell erfüllt die Kriterien von OFZ §3.3 für (9, 0, 3, I, 13). Es ist ein Gleichheitsfall von (Klein): Die nur kontrahierte Prüfung lässt es zu, N0 nicht. Das zeigt, was NR sagt.
- Zwei Einschränkungen: Die Zahl 81 und die Null bei „with pure zero“ beziehen sich nur auf verschiedene Ankerpunkte (`combinations`), und der N0-Teil der Probe läuft nur mit Slotfarbe 0 (Standardwert). Der universelle Test in `small_tests.py` deckt alle Fälle ab. Am Ergebnis ändert das nichts, die Beschreibung „(Slot, Anker, Nullfarben)-Lagen“ in NR §4.4 ist aber zu weit.
- BM: 1 002 Zufallsvergleiche und die Diagonalschärfe laufen wie beschrieben.

## 3. Teil 2: Was sich ergibt (vermutet)

1. **[V] Ein-Slot-Satz ohne Nullfarbe.** Nach §2.6 gilt in der Lockerung allgemein: Ist v = s = 1 und b_N ≤ 2, so ist Σ d_n^in ≤ 1. Den Ausschluss trägt allein die z-Koordinate, also die Brent-Gleichung modulo X_in auf der Breite eins, zusammen mit dem Spannrang D_N − 1. Ich vermute, dass das einen kurzen Handbeweis hat. Dann wären §4.1 (Gleichheitsteil), §4.2 (Gleichheitsteil) und der ganze 1 512er-Volltest in Lean durch ein kleines Lemma ersetzbar.
2. **[V] Fall II: zuerst die Zeilen mit j = 13 und s = 2.** Eine grobe Rechnung (SLOT, ein Klein-Analogon mit K = K_loc bei e = e_min, N6) schließt keine der 78 Fall-II-Zeilen aus. Das bestätigt die Geltungsgrenze in NR §6. Nächstes Ziel wären die drei Zeilen mit j = 13, v = 1, s = 2: (10, 0, 2, II, 13), (11, 1, 1, II, 13) und (11, 1, 2, II, 13). Dort liegt nach dem Argument von (ONE) ein Slot außerhalb von X_in. Der z-Teil ist derselbe wie in N0. Der zweite Slot koppelt nur die U-Teile. Mein Vorschlag: den exakten z-Test von N0 mit dem Abschluss C auf den U-Teilen verbinden, mit b_N ≤ 1 nach C0. Das ist eine endliche Rechnung ohne Inaktivregister. Ob die U-Kopplung den Test aufweicht, weiß ich nicht.
3. **[V] θ ≥ 2 und j ≤ 11.** Bei m − j ≥ 3 gibt N6 nur D_N ≤ 7, und die Lockerung besteht dort (Zeuge §8 mit b_N = 3). Ein zusätzlicher Preis muss also aus der Lage der Kopplung kommen. C0 sagt mehr, als NR nutzt: Jedes pr_n T liegt einzeln in X_in^⊥, nicht nur die Summe. Zusammen mit der Formel (Nin) könnte das die 18 Signaturen mit D_N = 7 auch bei b_N = 3 einschränken. Gerechnet habe ich das nicht.

## 4. Grenzen

- Ich habe die übernommenen Rahmeneingänge nicht neu nachvollzogen: OST Satz 1 in der Fassung OFZ (E8), ORR Lemma G, OGL Lemma E und Lemma K, AGU Hilfssätze 1 und 2, K4, die Farbsymmetrie. Lemma K ist mein eigener Vorbericht und fremd nicht gegengelesen.
- Die Programme habe ich gelesen und laufen lassen. Eine eigene dritte Umsetzung des Abschlusses C habe ich nicht geschrieben. Für N0 habe ich nur die zwei vorhandenen Umsetzungen abgewandelt (§2.6).
- §7 (m = 15) hängt an X3-IV, das ich nicht gelesen habe.

## 5. Reproduktion der Zusatzrechnungen

Die Skripte liegen nicht im Repo. Sie sind hier vollständig angegeben. Aufruf aus einem leeren Ordner, `D` ist der Prüferordner `erkundung/char2-allgemein/chatgpt-f2-normalen-relationspreis`.

`n0_colours.py`, Aufruf `python3 -I -B n0_colours.py $D Z` mit Z ∈ {0, 1, 2, 4}. Ergebnis je `[(5, 756, 0), (6, 756, 0)]`, je etwa 8 s.

```python
import sys
sys.path.insert(0, sys.argv[1])
from itertools import product
from collections import Counter
import pureglue as pure
zero = int(sys.argv[2])
H = Counter(); C = Counter()
for P, Q in [(1, 1), (1, 2)]:
    for Z in pure.P:
        lo = [int(not pure.dot(n, Z)) for n in pure.P]
        hi = [pure.dot(n, P) + pure.dot(n, Q) for n in pure.P]
        for d in product(*(range(l, h + 1) for l, h in zip(lo, hi))):
            if sum(d) not in (5, 6):
                continue
            for c1, c2, slotc in product(range(3), repeat=3):
                H[sum(d), 'all'] += 1
                if pure.solve(d, Z, P, Q, c1, c2, stats=C, slotc=slotc, zero=zero)[0]:
                    H[sum(d), 'pass'] += 1
print('zero', zero, [(s, H[s, 'all'], H[s, 'pass']) for s in (5, 6)])
```

Abwandlung von `pure_ref.py` (Kopie in den Arbeitsordner, dann ausführen): Ersetze die drei Zeilen

```
      elif c==0:
       if z:okay=False;break
      elif parity(n,z):okay=False;break
```

durch `      elif parity(n,z):okay=False;break`. Dann gilt für alle Farben auf dem U-Teil die Bedingung L_n⊗U_n, auf dem z-Teil bleibt alles exakt. Ausgabe `independent pure [(5, 756, 0), (6, 756, 0)]`, etwa 85 s.

N6-Liste: `closure.solve(d, 1, 2, c1, c2, Counter())` über alle d mit d_n ≤ i_n, Σ d = 7 und alle (c1, c2). Es bestehen genau (1,1,1,0,1,1,2) und (1,1,2,0,1,1,1), je neunmal.

## 6. Offenlegung und Verbrauch

- Gelesen: `CLAUDE.md`, der Auftrag, NR ganz, der Prüferordner ganz, OFZ und OST ganz, aus OAX die Tafel, §3 (Auszüge) und §4, aus OGL die Lemma-E-Stellen, das Register `opus-14-3-h6-fall-zwei/ref/register.txt`. Von `STATUS.md` nur den Kopf. `PROTOKOLL.md` und `LOG.md` habe ich nicht gelesen, der Auftrag liegt außerhalb der Stufen. `versuche/` habe ich nicht gelesen. Ich habe keinen neuen Ansatz begonnen, nur gegengelesen.
- Projektgedächtnis: nichts geschrieben, nichts eingeblendet.
- Keine Subagenten, keine Fremdmodelle.
- Rechenzeit: `run.sh` einmal (190 s), Zusatzrechnungen etwa 2 Minuten, dazu Hilfsrechnungen unter einer Minute. Jeder Rechenblock unter 30 Minuten.
