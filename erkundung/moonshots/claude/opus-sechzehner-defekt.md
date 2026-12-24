Außerhalb der Stufen, ungeprüft, kein Status.

# Sechzehner-Satz, straffe Verfahren mit einem Defekt und einer einzigen Relation

**Auftragsnummer:** `opus-sechzehner-defekt` (`erkundung/moonshots/auftrag-opus-sechzehner-defekt.md`). **Autor:** Claude Code, eine Sitzung, keine Subagenten, keine Fremdmodelle. **Datum:** 24.12.2026. **Lesestand:** `main` bei `6f64be80f7ea40a1858ab238fa5d999e8519c888`. Grundlagen: `opus-sechzehner-schlupf.md` (im Folgenden „Schlupf“), `opus-sechzehner-keimpaare.md` („Keimpaare“), `fable-sechzehner-satz.md` („Fable“), `a10-a12/fable-beweisarchitektur.md` („Architektur“). Keine dieser Grundlagen ist gegengelesen.

## Tafel

**Alle drei Profile mit b = 1 fallen.** In keinem der drei Profile gibt es eine Konfiguration. Die Abbruchregel hat nicht gegriffen. Belegarten: *hergeleitet* (eigene Herleitung hier), *nachgerechnet* (Programm im Ordner `opus-sechzehner-defekt/`), *übernommen (Fundstelle)*. Nichts davon ist gegengelesen, nichts ist in Lean.

| Nr. | Ergebnis | Belegart | Geltung |
|---|---|---|---|
| 1 | **m = 13, Profil (10, 8, e = 1)(8, 8)(7, 7): ausgeschlossen.** Kein Raum B mit (B1)–(B4) existiert: 266 T-Listen, 2 408 448 T-Belegungen, 0 Überlebende. | hergeleitet (Lemma B, §§4–5), nachgerechnet (`bsuche.c`; getrennt geschrieben `braum.py` mit gleicher Ausgabe; zusätzlich ein zweiter Weg über `suche.py`, Nr. 6) | straff, binär, r = 5m − 1, unter (IH_m); Eingänge wie in Schlupf (§2) |
| 2 | **m = 14, Profil (11, 9, e = 1)(8, 8)(8, 8): ausgeschlossen.** 1 170 T-Listen, 26 656 768 T-Belegungen, 0 Überlebende. | hergeleitet (Lemma B), nachgerechnet (`bsuche.c`) | wie 1 |
| 3 | **m = 15, erstes Profil (12, 10, e = 1)(9, 9)(8, 8): ausgeschlossen.** 4 188 T-Listen, 201 244 672 T-Belegungen, 0 Überlebende. | hergeleitet (Lemma B), nachgerechnet (`bsuche.c`) | wie 1; die vier übrigen Profile bei m = 15 sind nicht berührt |
| 4 | **Lemma B.** Im Einrelationenfall enthält B = ker φ_{c′} ∩ ker φ_{c″} einen vierdimensionalen Raum ⟨T⟩ ⊕ {α_v}. Seine Zugehörigkeitsfunktionale sind durch wenige Bits bestimmt (η an zwei T-Punkten, ein Bit je T-Stelle, ein Bit je weiterer Stelle), und vier lokale Bedingungen (B1)–(B4) sind notwendig. Damit wird die Aufzählung endlich und klein. | hergeleitet | wie 1 |
| 5 | **Was bindet.** In keinem Profil erreicht ein Suchknoten die sechs Punkte mit w_P ≠ 0, die (B3) verlangt. Ohne das Rangbudget (B2) erreichen bei m = 13 genau 42 Knoten (B3), alle scheitern an (B1). (B2) und (B1) schließen also jedes für sich zusammen mit (B3). | nachgerechnet (Zählerstände, §6) | wie 1 |
| 6 | **Zweiter Weg bei m = 13.** Die vollständige Aufzählung aller Rahmen- und Kernkonfigurationen im universellen Modell (25 683 Rahmenkonfigurationen, 887 144 mit lokalen Kernen) endet überall am Profiltest: Der Defekt kommt nie zustande. | hergeleitet (universelles Modell, §7), nachgerechnet (`suche.py`) | wie 1, nur m = 13 |
| 7 | **Positivkontrolle.** Die vier bekannten binären Sparblöcke (zwei 79er, 84er, 89er) bestehen im universellen Modell alle Tests der Kette: Dimension gleich dem echten m, (T1), (T2), lokaler Test, Lemma S mit kleinstem Schlupf 0. | nachgerechnet (`kontrolle.py`) | die vier Verfahren |
| 8 | **Gegenproben.** Sechs absichtlich verfälschte Läufe (vier Filterstufen (B1)–(B4) in C, (B1) in Python, die Klassenformel des Modells) werden alle vom Referenzvergleich erkannt, obwohl die fünf verfälschten Suchläufe weiter „no space B exists“ melden. | nachgerechnet (`run.sh`) | die Programme dieses Ordners |

**Benutzte Eingänge.** Wie in Schlupf: (IH_m) als Induktionsvoraussetzung, und zwar über Lemma S, S1 und S2 aus der Architektur. Übernommen sind:
- aus Schlupf: P2, P3 (die Profiltafel mit δ, b), P4 Teile 1–5 (§7) und Astras Zählung dim(V₀ ∩ F₂³ ⊗ W_c) = 3w_c − m − 1 (§5);
- aus der Architektur: das Wörterbuch, Satz 1′ mit (T2) und (T3), Lemma H und der Beweis von Lemma P (§4: x injektiv, höchstens ein w_P = 0);
- aus Fable und Keimpaare: Aussage E und die Typenliste (823 Typen, `opus-sechzehner-keimpaare/typen.py`).

**Nicht benutzt:** R₂(m) = 5m für m ≥ 10 und die Fallanalysen dahinter. Ebenso nicht Dots Flaggenpreis P3 (`char2-allgemein/chatgpt-sechzehner-flaggenpilot.md` §2), dazu §10.

---

**Schreibweise** wie in Schlupf und Architektur. Farben c ∈ {1, 2, 3}; ein **Rahmen** (P₁, P₂, P₃) ist ein geordnetes Tripel von Punkten einer Fano-Geraden mit P₃ = P₁ + P₂, P_c der linke Wert der Stelle in Farbe c; es gibt 42. Ω sind die Stellen mit linkem Rang zwei, |Ω| = m + 1 (straff). ρ_c(t) ist der rechte Wert der Stelle t in Farbe c, G_{P,c} der Spann der ρ_c(t) mit P_c(t) = P, W_c = Σ_P G_{P,c}, r_c, w_c, e_c wie in der Architektur §4. φ_c: F₂^Ω → ⊕_P G_{P,c} ist der Farbanteil von φ, K_{P,c} sein lokaler Kern am Punkt P, δ_c = dim ker φ_c = m + 1 − r_c − e_c, Λ = ⋂_c ker φ_c, b = dim Λ. ex_c := 3w_c − m − 1 − r_c ≥ 0 (Astras Zählung). Eine **Box** ist ein Paar (Farbe, Punkt) mit den Stellen dort.

## 1. Die Frage und die Antwort in Kürze

Schlupf hat gezeigt: Ein straffes binäres Verfahren der Länge 5m − 1 mit Defekt hat unter (IH_m) genau eine Defektfarbe c mit e_c = 1. Für m ≤ 15 bleiben sieben Profile, drei davon mit b = 1 (P3). In diesen drei ist die einzige Ω-Relation T punktdirekt, hat mindestens zehn Gruppen und trifft die Defektfarbe in genau drei Punkten (P4). Zählen trägt dort nicht mehr, nötig war eine Aufzählung.

Die Aufzählung über die Stellenmengen direkt (T, die übrigen Stellen, alle lokalen Kerne) ist bei m = 13 machbar (§7), bei m = 14 und 15 aber zu groß. Der Schlüssel ist ein kleinerer Suchraum: der Raum B der Stellenmengen, deren Gruppensummen in den beiden defektfreien Farben verschwinden. Er hat Dimension vier, enthält T und trägt in der Defektfarbe genau die Abhängigkeiten, die der Defekt erzwingt (Lemma B, §5). Jede Stelle hat ein Zugehörigkeitsfunktional auf B. Dieses ist an den T-Stellen durch einen Vektor η_P ∈ F₂³ je T-Punkt und ein Bit je Stelle bestimmt, an den übrigen Stellen durch ein Bit. Vier lokale Bedingungen (B1)–(B4) sind notwendig. Die Suche über diese Daten ist in allen drei Profilen leer (§6).

## 2. Eingänge im Einzelnen

- (IH_m): R₂(j) ≥ 5j für j < m, also κ(j) := 5j − R₂(j) ≤ 0, κ(1) = κ(2) = −1. Es geht nur über S1 und S2 (Architektur §3) und über Schlupf ein.
- **Schlupf P3** (übernommen): Die drei Profile mit b = 1 und ihre δ = (δ_c, δ_{c′}, δ_{c″}):

| m | Profil (r, w, e), Defektfarbe c zuerst, dann c′, c″ | δ | ex = (ex_c, ex_{c′}, ex_{c″}) |
|---|---|---|---|
| 13 | (10, 8, 1) (8, 8, 0) (7, 7, 0) | (3, 6, 7) | (0, 2, 0) |
| 14 | (11, 9, 1) (8, 8, 0) (8, 8, 0) | (3, 7, 7) | (1, 1, 1) |
| 15 | (12, 10, 1) (9, 9, 0) (8, 8, 0) | (3, 7, 8) | (2, 2, 0) |

  Die Spalte ex ist hier aus ex_a = 3w_a − m − 1 − r_a gerechnet (hergeleitet, `tlisten.py`).
- **Schlupf P4** (übernommen; dort hergeleitet, nicht gegengelesen):
  1. φ ist surjektiv auf den Summenkern K_Σ; jede Abhängigkeit der rechten Werte ist Summe lokaler.
  2. In der Defektfarbe ist δ_c = 3. T trifft dort genau drei Punkte, die **T-Punkte**. An jedem ist K_{P,c} = ⟨τ_P⟩ mit τ_P der Gruppe von T dort; an den vier anderen Punkten ist K_{P,c} = 0.
  3. T ist punktdirekt und erfüllt (G), (L), (S) und Fables Aussage E.
  4. Der Defekt ist w_P = x(P) + x₀ mit x₀ ≠ 0.
  5. Für jedes v ∈ F₂³ gibt es eine Stellenmenge mit Gruppensummen (v·P) w_P in der Defektfarbe und null in den beiden anderen.
- **Lemma H und der Beweis von Lemma P** (Architektur §4, übernommen): Der Defekt ist affin, w_P = x(P) + x₀, mit injektivem x, und höchstens ein w_P verschwindet. Mit x₀ ≠ 0 heißt das: **w_P ≠ 0 an sechs (Aff3) oder sieben (Aff4) Punkten.** Der Beweis von Lemma P benutzt S2, also (IH_m).
- **(T2) und (T3)** (Satz 1′ der Architektur, übernommen): Die m + 1 Klassen der Ω-Stellen sind modulo V₀ unabhängig. Jeder einzelne rechte Wert ist ≠ 0.
- **Aussage E und Typenliste** (Fable §5 und Keimpaare Nr. 1, übernommen): T hat nach Verschmelzen der Zwillinge einen Typ aus der Liste der 823 Typen von `opus-sechzehner-keimpaare/typen.py`. Das sind Rahmenmengen mit (G), (L), mindestens zehn Gruppen und max(9, γ − 1) ≤ |F| ≤ 14, bis auf Kollineationen und Farbvertauschungen.

## 3. Lokale Folgen von (T2)

**Hergeleitet (lokaler Test).** Für eine Stelle t mit P = P_a(t) ist ihre Klasse [t] = [P_b(t) ⊗ ρ_a(t)] für jede Farbe b ≠ a (Astras Zählung). Die beiden Wahlen unterscheiden sich um P ⊗ ρ_a(t) ∈ P ⊗ G_{P,a} ⊆ D_a ⊆ V₀. Wäre eine nichtleere Summe solcher Tensoren der Stellen einer Box in P ⊗ G_{P,a}, so läge sie in V₀, im Widerspruch zu (T2). Also: **Die Bilder der Stellen einer Box sind in (F₂³/P) ⊗ G_{P,a} unabhängig**, und n_P ≤ 2 dim G_{P,a}, also dim K_{P,a} ≤ ⌊n_P/2⌋. Das gilt in jeder Farbe. Benutzt wird es nur im zweiten Weg (§7, `lokal.py`).

## 4. Die Defektfarbe

Durchweg sei c die Defektfarbe. Wegen dim K_{P,c} = 1 an den T-Punkten und 0 sonst ist Σ_P dim G_{P,c} = |Ω| − 3 = m − 2, und es gilt w_c = m − 5 in allen drei Profilen (8, 9, 10).

**Hergeleitet (Abhängigkeitsraum).** Es sei Dep der Kern der Summation ⊕_P G_{P,c} → W_c. Dann ist dim Dep = (m − 2) − w_c = 3. Die drei Familien ((v·P) w_P)_P, v ∈ F₂³, liegen in Dep, denn die vier Punkte mit v·P = 1 summieren zu null. Sie sind unabhängig: Für v ≠ 0 trifft {P : v·P = 1} einen Punkt mit w_P ≠ 0, da w_P ≠ 0 an mindestens sechs Punkten. Also **Dep = {((v·P) w_P)_P : v ∈ F₂³}**.

**Hergeleitet (Zerlegung).** Wähle G′_P mit G_{P,c} = ⟨w_P⟩ ⊕ G′_P (G′_P = G_{P,c}, falls w_P = 0), und sei W_w = Spann der w_P (Dimension 3 bei Aff3, 4 bei Aff4). Eine lineare Relation zwischen den G′_P und W_w ist ein Element von Dep mit G′-Anteilen null. Daraus folgt W_c = W_w ⊕ ⊕_P G′_P. Die Dimensionen stimmen: (m − 2) − 6 + 3 = (m − 2) − 7 + 4 = w_c. Damit gilt

  F₂³ ⊗ W_c / D_c ≅ ⊕_P (F₂³/P) ⊗ G′_P ⊕ Q_w,

wobei Q_w = F₂³ ⊗ W_w / Spann{P ⊗ w_P}, mit Dimension 9 − 5 = 4 bzw. 12 − 6 = 6.

**Hergeleitet (Kappen, Bedingung (B4)).** Es sei N = (V₀ ∩ F₂³ ⊗ W_c)/D_c. Nach Astras Zählung ist dim N = 3w_c − m − 1 − r_c = ex_c. Wegen E = V₀ + F₂³ ⊗ W_c und (T2) bilden die Vertreter P_b(t) ⊗ ρ_c(t) der m + 1 Klassen zusammen mit N ein Erzeugendensystem von F₂³ ⊗ W_c / D_c. Projiziert man auf A = ⊕_P A_P mit A_P = (F₂³/P) ⊗ G′_P, so fallen die Stellen am Punkt P nach A_P. A/π(N) wird von den Bildern der Stellen erzeugt, und es ist dim A/π(N) ≥ dim A − ex_c. Daraus folgt

  **Σ_P (2 dim G′_P − n_P)⁺ ≤ ex_c.**

Mit dim G′_P = n_P − 1 (Punkt außerhalb T, w_P ≠ 0) bzw. n_P − 2 (T-Punkt, w_P ≠ 0) ergibt das

  **(B4)  Σ_{P ∉ T} (n_P − 2)⁺ + Σ_{P ∈ T} (n_P − 4)⁺ ≤ ex_c.**

Ist w_P = 0, gilt dort sogar mehr (n_P bzw. n_P − 2 statt n_P − 2 bzw. n_P − 4). Die schwächere Form genügt.

## 5. Der Raum B

**Hergeleitet (Lemma B).** Es sei B = ker φ_{c′} ∩ ker φ_{c″}, also die Menge der Stellenmengen, deren Gruppensummen in den Farben c′ und c″ verschwinden.

1. **Dimension.** Für x ∈ B liegt φ(x) = (φ_c(x), 0, 0) im Summenkern, also φ_c(x) ∈ Dep. Umgekehrt liegt (u, 0, 0) für u ∈ Dep in K_Σ, und nach P4.1 gibt es ein x mit φ(x) = (u, 0, 0). Der Kern von φ_c auf B ist Λ = ⟨T⟩. Also gilt φ_c(B) = Dep und **dim B = 4**. Für die Suche genügt der Teilraum B′ = ⟨T, α_{e₁}, α_{e₂}, α_{e₃}⟩ mit φ_c(α_v) = ((v·P) w_P)_P (P4.5) und α_v linear in v.
2. **Zugehörigkeit.** Wähle an jedem Punkt eine Stellenmenge β_P der Box (P, c) mit Summe w_P. Dann gilt α_v ∩ (P, c) = (v·P) β_P + ε_P(v) τ_P mit einem linearen ε_P(v) = η_P · v an den T-Punkten; an den anderen Punkten ist K_{P,c} = 0, also gilt dort Gleichheit ohne Zusatz. Für x = sT + α_v und eine Stelle t gilt [t ∈ x] = f_t(s, v) mit
   - T-Stelle am T-Punkt P: f_t = (1, η_P + b_t P), b_t = [t ∈ β_P];
   - jede andere Stelle am Punkt P: f_t = (0, σ_t P), σ_t = [t ∈ β_P].
3. **Normierung.** β_P ↦ β_P + τ_P vertauscht alle b_t an P und ersetzt η_P durch η_P + P. Die Funktionale bleiben dieselben. α_v ↦ α_v + (λ·v) T verschiebt alle η_P um λ. Also o. E.: b_t = 0 an der ersten T-Stelle jedes T-Punkts und η = 0 am ersten T-Punkt. Es bleiben η an zwei T-Punkten (64 Wahlen) und ein Bit je weiterer T-Stelle.
4. **Notwendige Bedingungen.** Für jede Box (Q, a), a ∈ {c′, c″}, liegt das Bild von B′ in F₂^{Box} im lokalen Kern K_{Q,a}, denn x ∈ ker φ_a. K_{Q,a} enthält keinen Vektor vom Gewicht eins, denn ein einzelner rechter Wert ist ≠ 0 (T3). Einen Vektor vom Gewicht eins im Bild gibt es genau dann, wenn ein Funktional f_t außerhalb des Spanns der übrigen Funktionale der Box liegt (eine **Koschleife**). Es folgen:
   - **(B1)** Keine Box der Farben c′, c″ hat eine Koschleife.
   - **(B2)** Σ_Q rang{f_t : t ∈ (Q, a)} ≤ Σ_Q dim K_{Q,a} = δ_a für a = c′, c″.
   - **(B3)** w_P ≠ 0 an mindestens sechs Punkten (§2). Das erzwingt β_P ∉ {∅, τ_P}. An einem T-Punkt heißt das: ein b_t = 1 oder eine Stelle mit σ = 1 dort. An einem anderen Punkt heißt es: eine Stelle mit σ = 1 dort.
   - **(B4)** wie in §4.
5. **Reduktion.** Stellen mit f_t = 0 (Nicht-T-Stellen mit σ_t = 0) gehen in (B1)–(B3) nicht ein. In (B4) machen sie die Bedingung nur schärfer. Es genügt also, über die Multimengen S₁ der Rahmen der Stellen mit σ = 1 zu suchen, mit |S₁| ≤ s = m + 1 − |T|. Gibt es kein (T, Belegung, S₁) mit (B1)–(B4), dann gibt es keine Konfiguration.
6. **T-Listen.** Nach (B3) braucht es mindestens drei Punkte außerhalb T mit einer Stelle mit σ = 1. Also ist s ≥ 3, d. h. |T| ≤ m − 2. Eine T-Liste besteht aus:
   - einem Typ F der Keimpaare-Liste mit |F| ≤ m − 2 und einer Farbe mit genau drei Punkten (der Defektfarbe);
   - einer Reihenfolge der beiden anderen Farben;
   - Zwillingsvielfachheiten (jeder Rahmen von F mindestens einmal, |T| ≤ m − 2).

   Da die Bedingungen unter GL₃(F₂) invariant sind und alle Rollen der Farben durchlaufen werden, genügen die Typvertreter.

## 6. Die Aufzählung

**Nachgerechnet (`tlisten.py`, `bsuche.c`).** Für jede T-Liste werden alle normierten Belegungen der T-Stellen aufgezählt. Das ist eine Tiefensuche über die b-Bits mit Schnitt am Rangbudget, das beim Hinzufügen nur wächst. Danach folgt eine Tiefensuche über S₁ mit (B1)–(B4). Geschnitten wird, wenn ein Rangbudget überschritten ist, wenn mehr Boxen mit Koschleife offen sind als Stellen übrig, oder wenn für (B3) mehr Punkte fehlen als Stellen übrig sind. Gezählt werden alle Belegungen, die nach dem Test der T-Stellen allein bleiben, alle Suchknoten, die Knoten mit (B1) am Ende, die Knoten mit (B3) und die Überlebenden.

| m | T-Listen | T-Belegungen | nach T-Test | Suchknoten | Knoten mit (B1) | Knoten mit (B3) | Überlebende |
|---|---:|---:|---:|---:|---:|---:|---:|
| 13 | 266 | 2 408 448 | 49 152 | 157 472 | 798 | 0 | 0 |
| 14 | 1 170 | 26 656 768 | 1 053 270 | 5 744 420 | 33 178 | 0 | 0 |
| 15 | 4 188 | 201 244 672 | 9 183 185 | 97 152 400 | 682 254 | 0 | 0 |

T-Listen nach Typ:
- m = 13: 10.9.1: 220; 11.10.1: 22; 11.10.2: 22; 11.11.1: 2.
- m = 14: 10.9.1: 880; 11.10.1: 132; 11.10.2: 132; 11.11.1: 24; 11.12.1: 2.
- m = 15: 10.9.1: 2 860; 11.10.1: 572; 11.10.2: 572; 11.11.1: 156; 11.12.1: 26; 14.13.49: 2.

Die übrigen Typen haben entweder mehr als m − 2 Rahmen oder keine Farbe mit genau drei Punkten. Laufzeit: unter 1 s, 12 s und etwa 4 min.

**Nachgerechnet (Gegenrechnung, `braum.py`).** Eine zweite, getrennt geschriebene Fassung derselben Suche in Python liest dieselben T-Listen. Bei m = 13 liefert sie zeichengleich dieselbe Ausgabe wie `bsuche.c`, alle Zählerstände eingeschlossen (100 s). Bei m = 14 habe ich sie nicht zu Ende laufen lassen: Die geschätzte Laufzeit liegt bei über einer Stunde. Vor dem Einbau des (B3)-Schnitts hatten beide Fassungen bei m = 13 ebenfalls übereingestimmt (601 518 Knoten); m = 14 war damals in C allein gerechnet (15 276 410 Knoten, 0 Überlebende).

**Nachgerechnet (was bindet).** In keinem Profil erreicht ein Knoten sechs Punkte mit w_P ≠ 0. Bei m = 13 habe ich einzelne Bedingungen gelockert, mit diesen Ergebnissen:
- Ohne (B2) (Budgets 20, 20) erreichen 42 Knoten (B3). Alle haben eine Koschleife, scheitern also an (B1).
- Mit ex_c = 9 statt 0 bleibt (B3) unerreicht.
- Ohne (B2) und mit ex_c = 9 erreichen wieder 42 Knoten (B3), alle scheitern an (B1).
- Ohne (B1) (Mutante `coloop-off`) bleibt (B3) unerreicht, ebenso ohne (B1) und mit ex_c = 9.

Mit dem Rangbudget (B2) werden die sechs Defektpunkte also auch ohne (B1) und mit gelockertem (B4) nicht erreicht. Ohne (B2) schließt (B1). Diese Lockerungen sind nicht Teil von `run.sh`. Sie entstehen durch Ändern der ersten Eingabezeile.

**Hergeleitet (Schluss).** Nach Lemma B und der Reduktion in §5 hat ein straffes binäres Verfahren der Länge 5m − 1 in einem der drei Profile ein (T, Belegung, S₁) mit (B1)–(B4). Die Aufzählung findet keines. **Also gibt es in den drei Profilen mit b = 1 kein solches Verfahren.** Mit Schlupf P3 bleiben für straffe Verfahren mit Defekt bei m ≤ 15 nur die vier übrigen Profile bei m = 15. Die gehören zu Dots Auftrag.

## 7. Zweiter Weg bei m = 13: das universelle Modell

**Hergeleitet (universelles Modell).** Nach P4.1 ist jede Abhängigkeit der rechten Werte Summe lokaler. Der rechte Raum ist also X ≅ F₂^{2Ω}/L. Dabei hat jede Stelle zwei formale rechte Werte ρ₁, ρ₂, mit ρ₃ = ρ₁ + ρ₂, und L wird von den lokalen Abhängigkeiten Σ_{t∈k} ρ_a(t), k ∈ K_{P,a}, erzeugt. Rahmen und lokale Kerne bestimmen also alle Invarianten. Es ist rang L = Σ_c δ_c − b, also dim X = m genau dann, wenn b = 1.

**Nachgerechnet (`suche.py`, 240 s).** Bei m = 13 habe ich alle Konfigurationen aufgezählt:
- T wie in §5;
- s = m + 1 − |T| weitere Stellen mit beliebigen Rahmen, gefiltert durch (B4), mindestens drei besetzte Punkte außerhalb T und höchstens ex_a Punkte mit ungerader Stellenzahl in den Farben ohne Defekt (aus dem lokalen Test, §3);
- alle lokalen Kerne der Farben c′, c″: T-Gruppe enthalten, kein Vektor vom Gewicht eins, lokaler Test bestanden, Summe δ_a.

Jede Konfiguration läuft durch die Kette b = 1, dim X = m, induzierte lokale Kerne gleich den vorgegebenen, (T3), Profil, (T1), (T2), Lemma S.

| Stufe | Anzahl |
|---|---:|
| Typwahlen (Typ, Defektfarbe, Reihenfolge) | 10 über 4 Typen |
| Rahmenkonfigurationen nach den Filtern | 25 683 |
| nach dem lokalen Test in der Defektfarbe | 25 683 |
| Konfigurationen mit lokalen Kernen | 887 144 |
| enden am Profiltest | 887 144 (10.9.1: 873 192; 11.10.1: 6 016; 11.10.2: 7 936) |
| überleben | 0 |

Alle enden am Profiltest, und zwar weil die Defektfarbe im Modell keinen Defekt hat. In einer Stichprobe von 5 % (51 408 Konfigurationen, Hilfsrechnung, nicht im Ordner) ist dim B ∈ {1, 2} statt 4. Das passt zu Lemma B. Für m = 14 und 15 ist dieser Weg zu teuer: Schon die Rahmenzählung ergibt bei m = 14 939 648 Rahmenkonfigurationen (180 s), und bei m = 15 habe ich sie abgebrochen.

## 8. Kontrollen

**Positivkontrolle (`kontrolle.py`).** Für die vier Sparblöcke aus `steigung-fuenf/pappus/` (zwei 79er, 84er, 89er) liest das Programm die Ω-Stellen, berechnet die echten lokalen Kerne und baut daraus allein das universelle Modell. Ergebnis:
- Die universelle Dimension ist gleich dem echten m (16, 16, 17, 18): Alle Abhängigkeiten sind lokal.
- Die Profile sind (11, 11, 0)(11, 11, 0)(9, 9, 0), (11, 11, 0)(10, 10, 0)(10, 10, 0), (12, 12, 0)(11, 11, 0)(10, 10, 0) und (13, 13, 0)(11, 11, 0)(11, 11, 0).
- (T1), (T2), (T3) und der lokale Test gelten an jeder Box.
- Lemma S hat in allen vier Fällen den kleinsten Schlupf 0.

Diese Verfahren sind punktdirekt und haben b = 2. Sie prüfen also die Bausteine (Modell, lokaler Test, Kette), nicht Lemma B selbst. Ein binäres Verfahren mit Defekt ist mir nicht bekannt.

**Gegenproben (`run.sh`).** Jede Mutation verfälscht eine Filterstufe. Der Vergleich mit dem Referenzabschnitt muss sie erkennen.

| Mutation | Programm | Stufe | erste Abweichung | Meldung des Mutanten |
|---|---|---|---|---|
| coloop-off | `bsuche.c` | (B1) | Zeile 2 (Knotenzahl) | weiter „no space B exists“ |
| budget+1 | `bsuche.c` | (B2) | Zeile 2 (Knotenzahl) | weiter „no space B exists“ |
| w5 | `bsuche.c` | (B3), fünf Punkte statt sechs | Zeile 2 (Knotenzahl) | weiter „no space B exists“ |
| excess+1 | `bsuche.c` | (B4) | Zeile 2 (Knotenzahl) | weiter „no space B exists“ |
| coloop-off | `braum.py` | (B1) | Zeile 2 (Knotenzahl) | weiter „no space B exists“ |
| class-wrong | `kontrolle.py` | Klassenformel des Modells (ℓ₁ ⊗ ρ₁ statt ℓ_b ⊗ ρ_a) | Zeile 3 ((T2)-Rang 31 statt 48) | „CHECK FAILED“ |

Die Mutanten drucken die unverfälschte Kopfzeile. Erkannt werden sie also an den Zählerständen. Dass fünf der sechs Mutanten das Endurteil nicht ändern, ist der Grund für den Vergleich über Zählerstände.

## 9. Grenzen und Prüfstellen

1. **Die Last liegt auf den Übernahmen.** P4 (Surjektivität, lokale Kerne der Defektfarbe, P4.5), Lemma H mit dem Beweis von Lemma P (injektives x, höchstens ein w_P = 0), Aussage E und die Vollständigkeit der Typenliste habe ich weder nachgerechnet noch gegengelesen. Fällt eines davon, fällt der Schluss in §6.
2. **Lemma B, Teil 2.** Die Linearität von ε_P(v) braucht, dass α_v linear in v gewählt ist; das ist es nach Definition. Die Normierung in Teil 3 ist eine Umparametrisierung derselben Funktionale, keine Einschränkung.
3. **(B4)** braucht dim N = ex_c, also Astras Zählung, und die Zerlegung W_c = W_w ⊕ ⊕ G′_P. Ein Prüfer sollte die Projektion auf A in §4 nachrechnen.
4. **Reduktion auf S₁.** (B1)–(B3) hängen nur an Stellen mit f_t ≠ 0, (B4) ist monoton. Stellen mit σ = 0 weglassen ist also zulässig. Ihre Rahmen sind beliebig und gehen nicht ein.
5. **Symmetrie.** Die T-Listen laufen über Typvertreter unter GL₃(F₂) × S₃ und über alle drei Defektfarben und beide Reihenfolgen der beiden anderen Farben. Die Bedingungen benutzen Punkte als Vektoren in F₂³ und sind unter GL₃(F₂) invariant.
6. **Zwei Fassungen, ein Autor.** `bsuche.c` und `braum.py` stimmen bei m = 13 zeichengleich überein, sind aber von derselben Sitzung geschrieben. Für m = 14 und m = 15 gibt es nur die C-Fassung.

## 10. Was nicht trug, und was nicht gebraucht wurde

- **Direkte Aufzählung (§7) für m ≥ 14.** Die Rahmenkonfigurationen allein sind bei m = 14 schon 939 648, die Kernwahlen ein Vielfaches davon. Bei m = 15 habe ich die Rahmenzählung abgebrochen. Die geschätzte Laufzeit lag weit über dem Rechenblock. Das ist kein mathematisches Scheitern, sondern der Grund für den Weg über B. Ein Eintrag unter `versuche/` ist deshalb nicht angelegt (der Auftrag erlaubt eine Datei und den Ordner).
- **Dots Flaggenpreis P3** (`chatgpt-sechzehner-flaggenpilot.md` §2). Den habe ich gelesen, aber nicht eingesetzt: Die Suche über B schließt alle drei Profile ohne ihn. Ob P3 hier zusätzlich greift, habe ich nicht untersucht.
- **Handbeweis für (B3).** Dass nie sechs Defektpunkte erreicht werden, legt einen kurzen Handbeweis aus (B2) nahe. Ich habe keinen gesucht. Die Aussage ist nur nachgerechnet.

## 11. Programme

Ordner `opus-sechzehner-defekt/`, Python-Standardbibliothek und ein C-Übersetzer. `sh run.sh` macht Folgendes:
- übersetzt `bsuche.c`;
- erzeugt die T-Listen;
- ruft `kontrolle.py`, `bsuche` für m = 13, 14, 15, `braum.py` für m = 13 und `suche.py 13` auf;
- vergleicht die Ausgabe mit `referenz.txt` und führt die sechs Gegenproben aus.

Rückgabecode 0, auch mit `PYTHONSAFEPATH=1` (so ausgeführt). Gesamtdauer 674 s (ein Lauf mit `PYTHONSAFEPATH=1`). Gebraucht werden `../opus-sechzehner-keimpaare/typen.py` (Typenliste) und `../../../steigung-fuenf/pappus/` (die vier Verfahren). Keine fremden Dateien sind geändert.

- `modell.py`: F₂-Algebra, die 42 Rahmen, das universelle Modell (§7), Mutation `class-wrong`.
- `lokal.py`: lokaler Test und lokale Kernwahlen (§3).
- `pruefung.py`: die Testkette (§7).
- `kontrolle.py`: Positivkontrolle (§8).
- `suche.py`: zweiter Weg bei m = 13 (§7).
- `tlisten.py`: die Profile und die T-Listen (§5, Teil 6), Eingabe für die B-Suche.
- `bsuche.c`: die B-Suche (§6), Mutationen `coloop-off`, `budget+1`, `w5`, `excess+1`.
- `braum.py`: dieselbe Suche in Python (§6), Mutation `coloop-off`.
- `referenz.txt`, `run.sh`.

## 12. Lean-Tauglichkeit, Verbrauch, Offenlegung

**Lean-Tauglichkeit (Einschätzung, nicht erprobt).**
- Der endliche Teil ist überschaubar: 4 188 T-Listen bei m = 15 mit je höchstens 64 · 2¹⁰ Belegungen und einer Tiefensuche über höchstens sechs weitere Rahmen. Teuer wäre ein Zertifikat für m = 15 mit rund 10⁸ Knoten.
- Billiger wäre ein Handbeweis für „sechs Defektpunkte sind mit (B2) unerreichbar“ (§10).
- Lemma B selbst ist lineare Algebra über F₂ und lokal.

**Verbrauch.** Eine Sitzung, keine Subagenten, keine Fremdmodell-Anfragen. Die längsten Einzelläufe waren `suche.py 13` (240 s) und `bsuche` m = 15 (etwa 4 min); kein Rechenblock über 30 Minuten.

**Offenlegung.** Aus dem Projektgedächtnis ist mir nichts eingeblendet worden, das Prüfurteile oder Zwischenstände enthielt. Gelesen habe ich `CLAUDE.md`, den Auftrag, `versuche/V-SZ-sechzehner-satz.md`, `versuche/V-SS-sechzehner-schlupf.md`, die vier oben genannten Grundlagen, `chatgpt-sechzehner-flaggenpilot.md` §2 und die Programme in `opus-sechzehner-keimpaare/` und `opus-sechzehner-schlupf/`.
