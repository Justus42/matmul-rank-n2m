Außerhalb der Stufen, ungeprüft, kein Status.

# H6 bei 14.3: spaltenfreier Codewort-Inzidenztest für k = 1, r = 2

Auftrag: `erkundung/char2-allgemein/auftrag-opus-14-3-h6-codewort-inzidenz.md` (Auftragsnummer `opus-14-3-h6-codewort-inzidenz`). Programme und Referenzen: `erkundung/char2-allgemein/opus-14-3-h6-codewort-inzidenz/`. Gescheiterte Ansätze: `versuche/V-OH6CI-h6-codewort-inzidenz.md`. Lesestand `main` bei e52e840 (Merge #2202).

Kennzeichnung: **[H]** hergeleitet, **[N]** nachgerechnet (mit Programm), **[Ü]** übernommen (mit Quelle), **[V]** vermutet. Eingänge sind (IH₁₄) und die Berichte zu 14.3. R₂(14) ist kein Eingang. Jeder Ausschluss gilt relativ zu den Eingängen in §2.

Kurznamen (alle unter `erkundung/char2-allgemein/`): ORR = `opus-14-3-h6-rho-eins-rest.md`, OPR = `opus-14-3-h6-punktrelation.md`, OFZ = `opus-14-3-h6-fall-zwei.md`, OHS = `opus-14-3-h6-saettigt.md`, V = `chatgpt-f2-x-drei-fuenf.md` (Teil V), DK = `chatgpt-f2-dualer-defektkern.md`, GV = meine Gegenlesung `opus-gegenlesung-x-drei-fuenf.md`.

## 0. Ergebnistafel

Gegenstand sind die 13 offenen Zeilen (κ₀, k, r, Fall, j) mit k = 1, r = 2 aus dem Register von OFZ §6 (`opus-14-3-h6-fall-zwei/ref/register.txt`). Alle liegen in Fall II.

| Zeile | Tot (e = 0) | Ergebnis des Tests | Art |
|---|---:|---|---|
| (9, 1, 2, II, 9) | 10 | **fällt.** Nur t = 2 ist möglich; 6 Trägerklassen erfüllen das Budget, keine besteht Farbe-0-Abdeckung und SP-Parität zusammen | [H], [N] |
| (9, 1, 2, II, 10) bis (9, 1, 2, II, 14) | 9 bis 5 | **fallen.** Jeder Träger mit rohem K4 kostet mindestens 10 | [H], [N] |
| (10, 1, 2, II, 12), (10, 1, 2, II, 13), (10, 1, 2, II, 14) | 9, 8, 7 | **fallen**, ebenso | [H], [N] |
| (11, 1, 2, II, 14) | 9 | **fällt**, ebenso | [H], [N] |
| (10, 1, 2, II, 11) | 10 | **bleibt** mit t = 2, e = 0: 8 Klassen | [N] |
| (11, 1, 2, II, 12) | 11 | **bleibt** mit t = 2, e = 0: 70 Klassen | [N] |
| (11, 1, 2, II, 13) | 10 | **bleibt** mit t = 2, e = 0: 34 Klassen | [N] |
| t = 1 in allen 13 Zeilen | | **fällt** (e ≥ 1 senkt Tot unter 10) | [H], [N] |
| MPreis mit den M-Zeilen gegen NK (§5) | | schließt keine weitere Zeile. Er erzwingt D_N ≥ 5 (Δ_M = 12), D_N ≥ 6 (Δ_M = 13) oder D_N ≥ 4 (Δ_M = 11). Bei Δ_M = 13 bleiben nur verschiedene Y-Punkte mit D_N = 6 und Gleichheit in MPreis und NK | [H], [N] |
| Pilotrest (11, 1, 2) aus DK §5 | | liegt in j ∈ {12, 13}. In der Pilot-Unterklasse (D_N ≤ 5) fallen dort die 34 Klassen mit Δ_M = 13. Es bleiben 36 Klassen bei j = 12 und 34 bei j = 13, alle mit Gleichheit D_N = 5 (bzw. D_N ∈ {4, 5} bei den 2 Klassen mit Δ_M = 11) | [H], [N] |

**Trägerbefund** [N]: Ein Wort M ∈ ker T_in vom Gewicht 9 bis 11, dessen Träger alle Bedingungen von §2 erfüllt (ohne die Zeilenbedingungen), gibt es in genau 17 808 Lagen, in 132 Klassen unter GL₃(F₂) bei fester Farbe, in 26 Klassen unter GL₃(F₂) × S₃. Jede dieser Lagen kostet Σ_c n_c ∈ {10, 11}, trifft genau sechs der sieben Fano-Geraden, und in genau einer Farbe ist die Punktmenge des Trägers die nicht getroffene Gerade. Ohne K4 gibt es Träger mit Kosten 6 und 9. Die Zahlen 168, 2 268, 15 372 und 1, 4, 21 stimmen mit OHS §3.2 überein, obwohl ich die dortigen Filter „sechs Geraden“ und n_c ≥ 3 nicht benutze. Sie folgen hier aus K4.

**Kurz:** Der Test schließt 10 der 13 offenen k = 1-Zeilen bei r = 2. Ganz geschlossen ist κ₀ = 9. Offen bleiben (10, 1, 2, II, 11), (11, 1, 2, II, 12) und (11, 1, 2, II, 13), jeweils nur mit t = 2 und e = 0. Die Abbruchregel greift nicht: Das Kriterium trägt. Für die drei Restzeilen benenne ich die Hängestelle in §6.

## 1. Rahmen

**[Ü]** (ORR §2, V §1–2.) A = F₂³, Punkte sind die sieben Vektoren ≠ 0. Jedes der κ₀ = κ Inaktiven i hat eine orientierte Gerade (p_i, q_i, r_i = p_i + q_i) und die Werte a_i in (0, p_i), b_i in (1, q_i), a_i + b_i in (2, r_i). Es gibt 42 solche **Typen** (p, q). L_{c,P} ist der Relationscode der Werte in der Gruppe (c, P), T_in: F₂^κ → J′, k = dim ker T_in = L₀ ∩ L₁ ∩ L₂. H6: m = 14, u = 0, ρ′ = 1, β = 25, #Ω = 17, die Punktrelation liegt in Farbe 0. Lemma Z liefert r und W = V_r, Fall II heißt w ∉ G′_in, M₀ = {P : w_P ∉ W^in_{0,P}} ⊂ W ∖ 0 ist nicht leer, t = dim span M₀.

Hier: k = 1, r = 2, also ker T_in = ⟨M⟩, W ist eine Gerade (drei Punkte), t ∈ {1, 2}. Aus r ≤ 12 − κ + k (ORR Lemma Z (3)) folgt κ ≤ 11, aus Satz D κ ≥ 9.

## 2. Herleitung der Bedingungen

Für einen Träger schreibe ich w = wt(M), n_c = Zahl der Punkte P mit (c, P) ∩ supp M ≠ ∅, Kosten = n₀ + n₁ + n₂.

**(C1) Gewicht.** [Ü] Satz D (H5, ORR (E4′)): 9 ≤ w. Mit supp M ⊂ Inaktive: w ≤ κ.

**(C2) Gruppenschnitte.** [Ü/H] Kein Inaktivwert ist null (OHS §3.1, aus K4). M ∈ L₀ ∩ L₁ ∩ L₂ heißt: In jeder Gruppe ist die Summe der Werte auf supp M null. Ein einzelnes Element hätte Wert null. Also trifft supp M jede der 21 Gruppen in 0 oder mindestens 2 Elementen.

**(C3) Zwei Geraden.** [Ü] OPR Lemma L: Unter K4 ist D_{c,Q} auf (A/Q)⊗L_{c,Q} injektiv; der Beweis braucht nur Λ ∈ A⊗K, also keine Sättigung (OPR §5.3, ORR (E1′)). [H] Auf (A/Q)⊗⟨M|_{(c,Q)}⟩ ist D(a, b) gleich aM auf C₁, bM auf C₂, (a + b)M auf C₃ (C_ℓ = Mitglieder auf der ℓ-ten Geraden durch Q). Für (a, b) ≠ 0 ist das genau dann nicht null, wenn M auf mindestens zwei der C_ℓ nicht verschwindet. Also liegt supp M in jeder getroffenen Gruppe auf mindestens zwei Geraden durch den Gruppenpunkt. [N] (C3) folgt in allen Lagen schon aus (C5): Der Lauf ohne (C3) gibt dieselben 17 808 Lagen (`ref/support-bounds.txt`).

**(C4) Budget.** [H] Für jede getroffene Gruppe ist M|_{(c,P)} ein Wort ≠ 0 von L_{c,P}. Wörter in verschiedenen Gruppen einer Farbe haben disjunkte Träger, sind also unabhängig. Daher n_c ≤ dim L_c und Kosten ≤ Σ_c dim L_c. [Ü] ORR Lemma G (1), (2) in Fall II: Σ_c dim L_c = 2κ − j + k − e =: Tot und b′_in = j + κ − k + e ≤ f_j (Lemma S, f_j = 2j − 1 für j ≤ 11, f₁₂ = 22, f₁₃ = 24, f₁₄ = 27). [Ü] V §6 (MPreis, in GV §2.6 nachgerechnet): e ≥ r − t = 2 − t. Der Test läuft über alle (t, e) mit diesen beiden Bedingungen.

**(C5) Roher K4 auf den M-Zeilen.** [H] Sei I = supp M (als Mehrfachmenge von Typen), F = F₂^{2w} mit Basis a_i, b_i, K_M ⊂ F der Spann der 21 Gruppenwörter (Σ_{i∈(0,P)∩I} a_i, Σ_{i∈(1,Q)∩I} b_i, Σ_{i∈(2,R)∩I} (a_i + b_i)). Verlangt wird: Die w Kreuztensoren q_i⊗a_i sind in A⊗F modulo A⊗K_M und den reinen Tensoren p_i⊗a_i, q_i⊗b_i, r_i⊗(a_i + b_i) unabhängig. *Notwendig:* Die wirklichen Rechten von I sind das Bild von F unter einer linearen Abbildung, deren Kern K_M enthält (die Gruppenwörter sind Relationen). Eine Abhängigkeit im Formalraum geht unter A⊗(·) auf eine Abhängigkeit der Kreuzklassen modulo B_in; die reinen Tensoren von I sind Teil von B_in. Das ist der „rohe K4“ von OHS §3.2 und V §3 Stufe C, nur mit den M-Zeilen. Die Inaktiven außerhalb von I braucht der Test nicht.

**(C6) Farbe-0-Abdeckung und Lage der Inaktiven außerhalb des Trägers.** [Ü] V §2 Satz PR⁺: alle sieben w_P ≠ 0. ORR Lemma Z (4) und die Definition von M₀: Für P ∉ M₀ gilt w_P ∈ W^in_{0,P}. [H] Also hat jede Gruppe (0, P) mit P ∉ M₀ ein Inaktives. Höchstens κ − w Inaktive liegen außerhalb von I, jedes in genau einer Farbe-0-Gruppe. Bedingung: Es gibt eine Gerade W und M₀ ⊂ W ∖ 0 mit dim span M₀ = t, so dass höchstens κ − w Punkte P ∉ M₀ keinen Farbe-0-Punkt von I tragen.

**(C7) SP-Parität.** [Ü] V §2.1 Satz SP (GV §2.2): Mit λ_i = h(ν_i) gilt Σ_{i∈(0,P)} λ_i s_i = 1 für alle P ∉ M₀. Die Inaktivausrichtung gibt ℰ(a_i) = p_i⊗ν_i, ℰ(b_i) = q_i⊗ν_i (KV). [H] Dann ist ℰ(a_i + b_i) = r_i⊗ν_i, und jedes Gruppenwort von M gibt Σ_{i∈(c,P)∩I} ν_i = 0, also Σ_{i∈(c,P)∩I} λ_i = 0. Das ist dieselbe Bedingung wie die „21 Syndrombits“ von V §3 Stufe D. Bedingung: Es gibt λ ∈ F₂^I, gerade auf jeder getroffenen Gruppe, so dass jede Gruppe (0, P) mit P ∉ M₀, in der kein Inaktives außerhalb von I liegt, ein Element mit λ_i = 1 hat. Die Inaktiven außerhalb von I, die (C6) nicht verbraucht, dürfen dafür beliebige weitere Farbe-0-Gruppen besetzen. Die s_i sind frei wählbar, weil keine Spalte in den Test eingeht.

Keine der Bedingungen hängt von m, j oder den Rechten ab, außer über Tot. Nicht benutzt sind: Spalten v_i, v′_i und Lemma T′, die Rohrelationen r_η, AGU §2 (sechs Geraden), n_c ≥ 3, Sättigung.

## 3. Die Aufzählung

**[N] Verfahren** (`src/support.cpp`). Statt Typ für Typ wird zuerst das Tripel der Punktmengen (S₀, S₁, S₂) mit |S_c| ≥ 2 und Σ|S_c| ≤ 11 bis auf die Gruppe aufgezählt (kleinster Code der Bahn). Je Vertreter laufen alle Mehrfachmengen vom Gewicht 9 bis 11 aus den Typen mit p ∈ S₀, q ∈ S₁, r ∈ S₂, die jeden Punkt von S_c mindestens zweimal treffen (Vorwärtsschranke: fehlende Treffer je Farbe ≤ Restgewicht). Am Blatt (C2), (C3), (C5) exakt, dann die Kanonisierung der Mehrfachmenge unter der Gruppe (168 bzw. 1 008 Elemente). Weil jede Lage genau ein Punktmengentripel hat, ist das vollständig. **Selbstprobe:** Summe der Bahnlängen der Klassen = Σ über die Vertreter (Bahnlänge des Tripels × Treffer). Beide sind 17 808; bei Abweichung bricht das Programm mit Fehler ab.

| Lauf | Tripelvertreter | Blätter | K4 | Klassen | Lagen |
|---|---:|---:|---:|---:|---:|
| GL₃, Kosten ≤ 11 | 7 569 | 11 996 | 1 554 | 132 | 17 808 |
| GL₃ × S₃, Kosten ≤ 11 | 1 420 | 4 117 | 463 | 26 (1, 4, 21 für w = 9, 10, 11) | 17 808 |
| GL₃, Kosten ≤ 9 | 2 925 | 1 226 | 0 | 0 | 0 |
| GL₃, ohne (C3) | 7 569 | 190 539 | 1 554 | 132 | 17 808 |
| GL₃, ohne (C5), verfälscht | 7 569 | 11 996 | – | 1 619 | 260 484 |

Ein Lauf mit Kosten ≤ 12 gibt dieselben 132 Klassen; bei w ≤ 11 gibt es keinen K4-Träger mit Kosten 12.

**[N] Struktur der 132 Klassen** (`ref/rows.txt`, Kopf): Kosten 10 (78 Klassen) oder 11 (54). Jede trifft genau sechs Geraden. In jeder ist genau eine Farbe c* mit Punktmenge = die fehlende Gerade L*. Δ_M (§5) ist 11 (3 Klassen), 12 (78) oder 13 (51).

**[H] Folgerung für die Zeilen.** Jeder Träger kostet mindestens 10. Mit (C4) fallen alle (t, e) mit Tot ≤ 9. Das sind alle Zeilen außer (9, II, 9), (10, II, 11), (11, II, 12), (11, II, 13), und dort alle Paare außer t = 2, e = 0 (Tafel `ref/rows.txt`). Bei t = 1 ist e ≥ 1, und Lemma G (2) lässt dann nur Tot ≤ 9 zu.

## 4. Die vier Zeilen mit Tot ≥ 10

**[N]** `src/rows.py` prüft (C1), (C4), (C6), (C7) für jede Klasse, jede Gerade W und jedes M₀.

| Zeile | Budget (C1), (C4) | nach (C6), (C7) | ohne (C7) | ohne (C6) |
|---|---:|---:|---:|---:|
| (9, 1, 2, II, 9), t = 2, e = 0, Tot = 10 | 6 | **0** | 2 | 6 |
| (10, 1, 2, II, 11), t = 2, e = 0, Tot = 10 | 18 | 8 | 8 | 18 |
| (11, 1, 2, II, 12), t = 2, e = 0, Tot = 11 | 132 | 70 | 70 | 132 |
| (11, 1, 2, II, 13), t = 2, e = 0, Tot = 10 | 78 | 34 | 34 | 78 |

**[H] (9, 1, 2, II, 9).** Hier ist w = κ = 9, es gibt kein Inaktives außerhalb des Trägers. (C6) verlangt, dass die Farbe-0-Punkte von M alle Punkte außer M₀ enthalten. Zwei der sechs Klassen schaffen das. Für sie verlangt (C7) ein λ, das auf jeder Gruppe gerade ist und in jeder Farbe-0-Gruppe außerhalb von M₀ eine Eins hat. Das gibt es nicht. Die Zeile fällt also an der Kopplung von PR⁺ (alle sieben w_P ≠ 0) mit der SP-Parität, nicht am Budget.

**[N] Struktur der Überlebenden** (112 Paare Zeile × Klasse, `ref/rows.txt`):
- Immer t = 2, e = 0, j = κ oder κ + 1 bzw. κ + 2 wie in der Tafel.
- In 100 der 112 Paare ist W zwingend gleich der fehlenden Geraden L*, und die Farbe c* mit Punktmenge L* ist 1 oder 2. Dann trägt Farbe 0 vier Punkte außerhalb von W oder drei davon, M₀ = W ∖ 0 (|M₀| = 3) oder |M₀| = 2.
- Die übrigen 12 Paare (alle Gewicht 9) lassen mehrere W zu, darunter 4 mit c* = 0 (Farbe-0-Punktmenge = L*, die Abdeckung kommt dann von den Inaktiven außerhalb).
- Gewichte: (10, II, 11): w = 9 (4), w = 10 (4). (11, II, 12): w = 9 (6), 10 (12), 11 (52). (11, II, 13): w = 9 (6), 10 (8), 11 (20).

## 5. MPreis und NK auf den Überlebenden

**[H] MPreis mit den M-Zeilen.** V §6 schätzt Σ_n rk pr_n K über einen induzierten Teil K* und Zusatzrichtungen ab. Ich nehme für K* die Gruppenwörter von M (K*_loc = (C₀, 0) + (0, C₁) + diag C₂, C_c = ⊕_P ⟨M|_{(c,P)}⟩).
- dim K*_loc = Kosten − 1, denn C₀ ∩ C₁ ∩ C₂ ⊂ ker T_in = ⟨M⟩ enthält M.
- dim K_loc = Tot − k = Tot − 1 (ORR Lemma G (1), V §2.1). Also fehlen Tot − Kosten lokale Richtungen, jede trifft höchstens drei Normalen, dazu e nichtlokale mit höchstens sieben.
- Mit R_M = Σ_n rk pr_n(K*_M) folgt Σ d_n^in ≥ 2κ − 3Tot − 7e + Δ_M, Δ_M := 3·Kosten − R_M. Das ist V's Ungleichung mit D_col = Kosten (der Abzug k′ = 1 = k ist berücksichtigt) und ohne Rohrelationsteil (r − t = 0 bei t = 2).
- Einsetzen in (MB) wie in V §6: D_N ≥ 7m − 4β − 7k + Δ_M + 4 − 2^{3−t} = Δ_M − 7 bei t = 2.

[H] R_M per Gerade: Für die Mitglieder auf einer Geraden L spannen die projizierten Gruppenwörter einen Raum der Dimension (Zahl der getroffenen (c, P) mit P ∈ L) − (Zahl der Zusammenhangskomponenten des Graphen dieser Gruppen, verbunden über gemeinsame Mitglieder). `rows.py` rechnet den Rang direkt aus.

**[Ü] NK** (V §5, GV §2.5): Bei mindestens fünf aktiven Ω gilt D_N ≤ 5 bei gleichen, D_N ≤ 6 bei verschiedenen Y-Punkten. Hier sind 17 − κ ∈ {6, 7} aktiv. NK hängt an K(A, B) für m ≤ 14 und an der Abschlussroutine C aus NR.

**[N] Ergebnis.**

| Zeile | Δ_M = 11 (D_N ≥ 4) | Δ_M = 12 (D_N ≥ 5) | Δ_M = 13 (D_N ≥ 6) |
|---|---:|---:|---:|
| (10, 1, 2, II, 11) | 0 | 8 | 0 |
| (11, 1, 2, II, 12) | 2 | 34 | 34 |
| (11, 1, 2, II, 13) | 0 | 34 | 0 |

- Kein Paar verletzt NK. MPreis und NK schließen also keine weitere Zeile.
- [H] Bei Δ_M = 13 sind gleiche Y-Punkte ausgeschlossen (6 > 5). Bei verschiedenen Y-Punkten gilt dann D_N = 6 mit Gleichheit in NK, in (MB) und in jeder Abschätzung der Zusatzrichtungen. Insbesondere hat jede der Tot − Kosten = 0 bzw. e = 0 Zusatzrichtungen keinen Spielraum: Bei (11, II, 12) und Kosten 11 ist K_loc = K*_M, also L_{c,P} = ⟨M|_{(c,P)}⟩ in jeder getroffenen Gruppe und L_{c,P} = 0 sonst.
- Bei Δ_M = 12 ist D_N = 5 bei gleichen Y-Punkten erzwungen (Gleichheit), bei verschiedenen D_N ∈ {5, 6}.
- Der inverse Slottest (V §6.1) setzt Gleichheit in beiden Rangabschätzungen voraus. Er wäre in den Gleichheitslagen anwendbar, braucht aber die Normalensignatur d_n und d_n^in je Normale. Das habe ich nicht gerechnet.

**[H] Pilotrest (11, 1, 2) aus DK §5.** Der Pilot hat ein Punktfunktional, das alle Inaktiven tötet, also j ≤ 13. Mit OFZ sind das die Zeilen (11, 1, 2, II, 12) und (11, 1, 2, II, 13). In der Pilot-Unterklasse (gleiche Nullfarben, t_U = 3) ist D_N ≤ 5 (DK `pointjoin.txt`). Damit fallen dort die 34 Klassen mit Δ_M = 13. Es bleiben bei j = 12 die 36 Klassen mit Δ_M ≤ 12, bei j = 13 alle 34, jeweils mit D_N = 5 (bei Δ_M = 12 mit Gleichheit in MPreis). Der Pilot verlangt d = (1, 1, 1, 0, 0, 0, 2). Ob die Gleichheit in (MB) mit diesem d verträglich ist, habe ich nicht geprüft (§6).

**[H] Einordnung in V §7.** Dort heißt es „κ = 9, 10 bzw. k = 1 bleiben als Klasse offen“. Für k = 1, r = 2 ist jetzt κ = 9 ganz geschlossen, κ = 10 bis auf j = 11, κ = 11 bis auf j = 12, 13. Die k = 0-Reste von V §7 (κ = 7 bis 10) berührt der Test nicht: Ohne M gibt es keinen Hebel.

## 6. Hängestelle und nächster Schritt

**Hängestelle.** In den drei Restzeilen ist der spaltenfreie Test erschöpft: Jede überlebende Lage hat Kosten 10 oder 11, also Tot − Kosten ∈ {0, 1}, und MPreis liegt höchstens eins unter NK. Was fehlt, ist die Kopplung des Trägers von M mit den Spalten aus Lemma Z modulo W.
- Bei r = 2 und W = L* (100 der 112 Paare zwingend) liegen die Farbe-c*-Punkte von M ganz in W. Dort sind die Spalten v_i ∈ A/W in den Gruppen (c*, P), P ∈ W, frei von der Punktrelation, in den übrigen Gruppen aber an die SP-Gleichungen gebunden.
- Der gemeinsame Code jeder Gruppe muss ⟨Spaltenwort, M|⟩ enthalten. Bei Tot − Kosten = 0 heißt das: Jedes nichtnullige Spaltenwort einer getroffenen Gruppe ist gleich M| dort, und in jeder nicht getroffenen Gruppe ist die Spalte null. Das ist eine sehr starke Bedingung. Ob die Lage dann noch (DI′) aus ORR Satz 4 erfüllt, ist eine kleine endliche Rechnung auf den 112 Paaren.

**[V] Nächster Schritt.** Für jedes der 112 Paare die Spalten v_i, v′_i, s_i ∈ F₂ (bei r = 2 ein Bit je Inaktivem) mit den lokalen Codes ⟨M|⟩ bzw. einer Zusatzrichtung (Tot − Kosten ≤ 1) aufzählen. Geprüft würden dann Lemma T′, SP mit den wirklichen s_i, K4 mit Spalten- und M-Zeilen zusammen und die Rohrelation r_η für die Normale von W. Ich vermute, dass das bei Kosten 11 in (11, II, 12) und bei Kosten 10 in (10, II, 11) und (11, II, 13) (dort Tot = Kosten) alle Lagen schließt. Gerechnet habe ich das nicht: Die Inaktiven außerhalb des Trägers (bis zu zwei) und die Mehrfachtypen machen daraus eine eigene Aufzählung, über den Auftrag hinaus.

## 7. Grenzen

- **Eingänge:** Satz D, das Nullwertverbot, OPR Lemma L, ORR Lemma G und Lemma Z, Lemma S mit den Werten f_j, PR⁺, SP mit der Inaktivausrichtung (KV), e ≥ r − t aus MPreis, NK, die Registerzeilen von OFZ §6. PR⁺, SP, MPreis und NK sind in GV gegengelesen, die übrigen in ihren eigenen Gegenlesungen oder gar nicht (ORR nennt sie „nicht gegengelesen“).
- **Kein Beweis von Hand** für die Trägeraufzählung. Die Vollständigkeit hängt an der Bahnenreduktion über die Punktmengentripel (§3) und an der Selbstprobe der Bahnlängen.
- **Spaltenfrei:** Spalten, Lemma T′ und die Rohrelationen gehen nicht ein. Der Test ist eine Lockerung; überlebende Lagen sind keine Inaktivmodelle.
- **Nicht gerechnet:** der inverse Slottest, die Normalensignaturen, r = 3, k = 0.

## 8. Reproduktion und Gegenproben

**[N]** `sh run.sh` im Programmordner (POSIX sh, g++ mit C++17, python3 nur Standardbibliothek, Aufruf mit `-I`). Geschrieben wird nur in ein Verzeichnis von `mktemp -d`. Rückgabecode 0, 49 s Wandzeit auf einem Kern. Er prüft:

1. `support-k4.txt`, `support-k4-s3.txt`: die Aufzählung, mit eingebauter Bahnlängenprobe.
2. `support-bounds.txt`: Kosten ≤ 9 gibt null Lagen; ohne (C3) dieselben 17 808 Lagen.
3. **Verfälschte Bedingung (K4 weggelassen):** `support-nok4.txt` mit 1 619 Klassen, darunter Kosten 6 und 9. `rows-nok4.txt`: Dann hätten auch (10, II, 11) mit e = 1 und (10, II, 12) mit Tot = 9 Überlebende (je 32). Der Ausschluss dieser Zeilen kommt also aus K4.
4. **Zweite Umsetzung von K4:** `k4check.py` prüft K4 anders: über Unbekannte x_{c,P} ∈ A je Gruppe, die Gleichungen n_i(x₀) = n_i(x₁) = n_i(x₂) und den κ-Koeffizienten im Quotienten (A⊗⟨a_i, b_i⟩)/⟨reine Tensoren⟩, ohne Gauß im großen Formalraum. Auf allen 1 619 Klassen ohne K4 wählt es genau die 132 Klassen von `support.cpp` aus.
5. **Verfälschte Bedingungen in der Zeilenprüfung:** `rows-noSP.txt` (ohne (C7)): (9, II, 9) hätte 2 Überlebende. `rows-nocover.txt` (ohne (C6)): alle Budgetkandidaten überleben.
6. `SHA256SUMS` über Quellen, Referenzen und `run.sh`. Eine absichtlich verfälschte Referenz (Überlebendenzahl in `ref/rows.txt` um eins geändert) wird abgelehnt (Rückgabecode 1).

## 9. Offenlegung und Verbrauch

- Gelesen: `CLAUDE.md`, der Auftrag, Kopf von `PROTOKOLL.md`, Kopf von `STATUS.md` und das Ende von `LOG.md`, GV ganz, V ganz, DK §5, ORR ganz, OPR §§1–5, aus OFZ §§5.3, 6, 7 mit `ref/register.txt`, aus OHS §3, `versuche/README.md`, `versuche/V-OH6ST-h6-saettigt.md`, `versuche/V-OH6RER-h6-rho-eins-rest.md`, `versuche/V-OH6FZ-h6-fall-zwei.md`.
- Keine Subagenten, keine Fremdmodelle.
- Rechenzeit: unter zehn Minuten insgesamt; ein erster Suchansatz wurde nach etwa zwei Minuten abgebrochen (`versuche/`). Jeder Block unter 30 Minuten.
- Projektgedächtnis: nichts geschrieben. Eingeblendet wurde mir nichts dergleichen.
