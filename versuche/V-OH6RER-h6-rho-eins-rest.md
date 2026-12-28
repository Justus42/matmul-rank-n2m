Außerhalb der Stufen, ungeprüft, kein Status.

# V-OH6RER: ρ′ = 1 bei u = 0 mit Gruppenrelation oder κ₀ ≤ 11 – Ansätze ohne Ergebnis

- **Ziel:** Bei u = 0 alle Lagen mit ρ′ = 1 schließen (κ₀ = 12 mit Gruppenrelation, κ₀ ≤ 11), auch ungesättigte.
  - Auftrag: `erkundung/char2-allgemein/auftrag-opus-14-3-h6-rho-eins-rest.md`.
  - Bericht und Programme: `erkundung/char2-allgemein/opus-14-3-h6-rho-eins-rest.md` und der gleichnamige Ordner. Dort steht, was getragen hat (Lemma Z, Lemma G, die Fallaufzählung) und das Restregister. Hier stehen nur die Ansätze, die nicht oder nur teilweise getragen haben.
- **Idee und Scheitern:**
  1. **Kapazität statt Budget.** Satz 2 aus `opus-14-3-h6-punktrelation-rest.md` braucht das Budget (B) mit Σ_c dim L_c = 24 − j, und das gilt nur bei Sättigung und ker T = 0. Ersatz: nur die Kapazitäten 2 dim U_{c,Q} ≤ n_{c,Q} (aus der Injektivität, Lemma L) mit Σ_Q n_{c,Q} = κ₀ ≤ 12.
     - Grund des Scheiterns: Bei W = 0, N = 12 bleiben Konfigurationen übrig, schon im ersten von 200 Teilen der Bahnenliste 4 194 (Beispiel U0 = 1,1,1,3,65,17,15; U1 = 1,5,15,9,1,15,1; U2 = 9,3,9,5,5,1,3 in der Maskenschreibweise von `csp.cpp`; Kosten 6 + 6, D* = 5). Die Kapazitäten erlauben in jeder Farbe sechs Dimensionen; im Beispiel sind es zusammen 17.
  2. **Eine einheitliche Gesamtschranke Σ_c dim L_c ≤ 14** (Lemma S, größter Wert über alle κ₀ ≤ 12 und k) für alle Lagen mit r = 0.
     - Grund des Scheiterns: Die ersten Stichproben (Teile 0/200) hatten keine Konfiguration, der volle Lauf hat 14 102, alle mit Gesamtkosten 13 oder 14. Eine Stichprobe der Bahnenliste sagt also nichts. Getragen hat erst die Aufteilung nach Fällen (κ₀, k, Fall, j) mit eigener Schranke Tot und Kapazität N = κ₀ (Bericht §6, §8). Übrig bleiben bei r = 0 genau die Fälle mit Gleichheit in Lemma S.
  3. **Spaltenkonfigurationen modulo V_r für r ≥ 1.** Lemma Z gibt Spalten nur modulo V_r. Suche mit W = V_r, Lemma T′, (R′) mit den Punkten von V_r als frei, Kapazität und Fallschranke (in Fall I mit e ≥ r).
     - Grund des teilweisen Scheiterns: Bei r = 1 fallen nur die Lagen mit k = 0, bei r = 2 nur κ₀ ≤ 5. Bei r = 1 hat schon die Bahn, in der alle Farbe-0-Spannräume gleich W sind, acht Konfigurationen (z. B. U1 = 3,3,3,255,255,51,51; U2 = 3,255,255,3,3,15,15, Gesamtkosten 12). Im Quotienten ist die Spalte eines Relationsmitglieds nur bis auf V_r bestimmt, und die Hebung kann in den Gruppen der Farben 1 und 2 Defektrichtungen tragen. Die Abstraktion verliert die Information aus den Klassen R_α mit α ∉ ker r̄.
  4. **Typbasierte Suche mit expliziten Typlisten** (`gensearch.cpp`, Tensorrang je Gruppe, zuerst alle U1, dann U2; danach verschränkt mit Gruppen- und Relationsschranken).
     - Grund des Scheiterns: zu langsam. N = 10 brauchte für ein Vierundsechzigstel der Bahnen 83 s, die verschränkte Fassung bei N = 8 41 Mio. Knoten und 147 s. Bogenkonsistenz half kaum. Abgelöst durch die Geradenform von Lemma T′ (Schnitt = bitweises UND der Masken) mit Vorwärtsprüfung (`csp.cpp`, N = 8 in 0,07 s). `gensearch.cpp` bleibt als zweite Umsetzung für die Gegenproben.
- **Was man daraus lernt:**
  - Ohne eine Schranke für Σ_c dim L_c geht es nicht, und eine Schranke über alle Fälle ist zu grob. Die Schranke muss nach κ₀, k, Fall und j getrennt werden.
  - Die offenen Fälle mit r = 0 haben alle dim B_in = f_j. Ein Satz über die Gleichheitsfälle von Lemma S würde sie vermutlich schließen.
  - Für r ≥ 1 braucht ein Ausschluss eine Aussage über das Urbild der Klassen R_α, α ∉ ker r̄: wo sie in J′ liegen (Slotwerte, J′ ∩ G′_in außerhalb von Im T) und welche Inaktiven sie berühren.
- **Wiedereinstieg:** (a) Gleichheit in Lemma S bei j = 10, 11, 12 untersuchen (Herleitung von f_j in `opus-14-3-kappa.md` und AGU §2). (b) Die Klasse R_{α₀} für ein α₀ ∉ ker r̄: in Fall I ein Element von K außerhalb von (L₀,0) + (0,L₁) + diag(L₂), in Fall II der Slotanteil von w an einem Punkt von V_r.
- **Runde und Datum:** außerhalb der Stufen, 27.12.2026.
