Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung von Dots Normalendirektheit bei Profil 14.3

Auftrag `auftrag-opus-gegenlesung-dot-143.md`. Lesestand: `6911ef0` (Merge von Pull Request #2074). Gegenstand ist `chatgpt-14-3-acht.md` (im Folgenden „Dot“) mit dem Ordner `chatgpt-14-3-acht/`. Meine eigenen Vorberichte heißen wie bisher „acht“ (`opus-14-3-acht.md`), „kappa“ (`opus-14-3-kappa.md`), „h3“ (`opus-14-3-h3.md`) und „theta“ (`opus-14-3-theta.md`). Alle Pfade liegen unter `erkundung/char2-allgemein/`.

Belegarten: *hergeleitet* heißt eigene Herleitung in diesem Text. *nachgerechnet* heißt mit dem Programm aus dem Anhang gerechnet (`gegen.py`, nur Standardbibliothek) oder mit Dots `run.sh`, das ich unverändert habe laufen lassen. *übernommen* heißt aus der genannten Datei, hier nicht neu abgesichert. *vermutet* heißt nicht belegt.

## Ergebnis in Kürze

- **Satz A trägt.** Alle drei Schritte stimmen: W ⊗ M ⊂ U folgt aus (1), der Schluss über die Abbildung (2) ist richtig, und die Dimensionszählung stimmt in Charakteristik 2. Zu präzisieren ist eine Stelle: Die Voraussetzung (A0) betrifft Σ dim M_{c,R} und nicht Σ u_c. Den Übergang leistet s_c = 0 (kappa §4.1, Punkt 4), und Dot nennt ihn.
- **Satz B trägt.** F_p ist unter A injektiv. In Farbe 1 kommt jeder Punkt q genau einmal vor, in Farbe 2 ebenso jeder Punkt p + q.
- **Die Eingänge stimmen mit meinen Berichten überein**, und O in Dot §4 ist genau meine Bilanz (O) aus acht §5. In §5 ist O die Summe der Spanndimensionen der tatsächlichen α. Diese Größe ist kleiner oder gleich, und der Schluss braucht nur sie.
- **§4 trägt.** Der Raum (4) hat die Dimension 2d_P − 1, für jedes d_P ≥ 1 und jede Hyperebene. Damit gilt O ≤ 14 < 16, und (Z), (N) und (O) sind bei H2 (b), β = (6, 9, 9), unter den Eingängen nicht zugleich erfüllbar. Das erklärt nachträglich meinen CP-SAT-Lauf in acht §6 (bestes gefundenes 14).
- **§5 trägt.** (6) und (7) stimmen, und in beiden Zeilen folgt x = y = 0. Der Schluss hängt nicht davon ab, auf welchen Π-Stellen die billigen Farben liegen. Das habe ich für alle Lagen nachgerechnet.
- **Was sich ergibt (vermutet):** Dieselbe Rechnung sollte ganz H2 (b) und alle Zeilen „billig / billig“ von H3b treffen, auch die bisher offenen Aufteilungen {7, 8, 9} und {7, 7, 10}. Ohne Hyperebenen genügt dort die kleinste Farbschranke 7. Auf H3a, H4 und H6 greifen A und B wohl nicht unmittelbar (§7).

## Tafel

| Nr. | Punkt | Urteil | Belegart | Stelle |
|---|---|---|---|---|
| 1a | Satz A: W ⊗ M ⊂ U aus (1) | trägt | hergeleitet, nachgerechnet | 1.1 |
| 1b | Satz A: Abbildung (2) | trägt | hergeleitet, nachgerechnet | 1.2 |
| 1c | Satz A: Dimensionszählung, S, W, δ in Charakteristik 2 | trägt; Präzisierung zu (A0) und s_c = 0 | hergeleitet, nachgerechnet | 1.3 |
| 2 | Satz B: F_p injektiv, jeder Punkt einmal | trägt | hergeleitet, nachgerechnet | 2 |
| 3 | Eingänge: s_c = 0, Hyperebenen, 16 und 17 Ω, Injektivität von α | stimmen mit acht, kappa, h3, theta überein | hergeleitet (Abgleich), Eingänge selbst übernommen | 3 |
| 3′ | O bei Dot gleich (O) aus acht | in §4 dieselbe Größe; in §5 eine kleinere, die genügt | hergeleitet | 3.5 |
| 4 | §4: dim (4) = 2d_P − 1 | trägt | hergeleitet, nachgerechnet (erschöpfend) | 4 |
| 5 | §5: (6), (7), x = y = 0 in beiden Zeilen | trägt, für jede Lage der billigen Farben | hergeleitet, nachgerechnet | 5 |
| 6 | Dots Prüfer | läuft durch; der H3b-Test ist eng | nachgerechnet | 6 |

Keine Lücke gefunden. Alle Urteile stehen unter den Eingängen, die Dot aus meinen Berichten übernimmt. Diese Eingänge sind ihrerseits ungeprüft.

## Teil 1: Urteil

### 1. Satz A

Bezeichnungen wie bei Dot: A = F₂³, M = F₂^a, S ⊂ A ⊗ A die unter Vertauschung invarianten Tensoren (dim 6), W = span{e_i ⊗ e_j + e_j ⊗ e_i : i < j} (dim 3), δ: S → A die Diagonale, R² = R ⊗ R. Die Farbkonvention ist die von Π: Ein Tripel (p, q, α) hat Farbe 0 an p, Farbe 1 an q und Farbe 2 an p + q.

#### 1.1 Folgt W ⊗ M ⊂ U aus (1)? Ja.

**Hergeleitet.** Ausmultiplizieren gibt (p + q) ⊗ (p + q) = p² + p ⊗ q + q ⊗ p + q², also p² + q² + (p + q)² = p ⊗ q + q ⊗ p, weil 2p² = 2q² = 0. Die Koordinaten von p ⊗ q + q ⊗ p nach der Basis e_i ⊗ e_j + e_j ⊗ e_i (i < j) sind p_i q_j + p_j q_i, also die Komponenten des Kreuzprodukts p × q. Dieses Kreuzprodukt annihiliert p und q und ist bei unabhängigen p, q nicht null. In F₂³ ist es also n(p, q). Mit ι(e₁*) = e₂ ⊗ e₃ + e₃ ⊗ e₂ (zyklisch) gilt (1).

Für ein Tripel mit α ∈ M_{0,p} ∩ M_{1,q} ∩ M_{2,p+q} liegt jeder der drei Summanden p² ⊗ α, q² ⊗ α, (p + q)² ⊗ α in einer der Hüllen (0, p), (1, q), (2, p + q). Also liegt ι(n(p, q)) ⊗ α in U. Die Abbildung ι ⊗ id ist linear und injektiv. Spannen die n(p, q) ⊗ α den Raum A* ⊗ M, so spannen ihre Bilder W ⊗ M, und dieses liegt in U.

Es kommt nur darauf an, dass ι eine injektive lineare Abbildung A* → W mit ι(n(p, q)) = p ⊗ q + q ⊗ p ist. Die Wahl der Basis spielt keine Rolle.

**Nachgerechnet** (`gegen.py`, T1): (1) für alle 42 geordneten Paare. T2: An 640 Zufallskonfigurationen (dim M_{c,R} ∈ {1, 2, 3}) mit vollem Normalenspann der zulässigen Tripel gilt W ⊗ M ⊂ U, die Diagonale hat Rang 12 und U = S ⊗ M.

#### 1.2 Ist der Schluss über (2) richtig? Ja.

**Hergeleitet.** Ein Nichtnull-Funktional auf A ⊗ M ist ein T ∈ Hom(M, A*) mit R ⊗ α ↦ (Tα)(R). Verschwindet es auf (δ ⊗ id)(U) = Σ_{c,R} R ⊗ M_{c,R} (δ(R²) = R), so gilt (Tα)(p) = 0 aus α ∈ M_{0,p} und (Tα)(q) = 0 aus α ∈ M_{1,q}. Gebraucht werden nur die Farben 0 und 1. Also liegt Tα in ⟨n(p, q)⟩, und n(p, q) ∧ Tα = 0. Die Abbildung n ⊗ α ↦ n ∧ Tα ist wohldefiniert und linear, denn (n, α) ↦ n ∧ Tα ist bilinear. Sie verschwindet auf einem Erzeugendensystem von A* ⊗ M und ist daher null. Für jedes α mit Tα ≠ 0 gibt es ein n außerhalb von ⟨Tα⟩, denn dim A* = 3 ≥ 2, und dann ist n ∧ Tα ≠ 0. Also T = 0.

**Nachgerechnet:** Dots Prüfer durchläuft zusätzlich alle 4095 Abbildungen T ≠ 0 (Ausgabe „nonzero T checked 4095“). Das ist für den Schluss nicht nötig.

#### 1.3 Stimmt die Dimensionszählung, auch in Charakteristik 2? Ja, mit einer Präzisierung.

**Hergeleitet.**
1. *W ⊂ S.* In Charakteristik 2 ist x ⊗ y + y ⊗ x zugleich alternierend und symmetrisch. Dots Hinweis ist richtig: W ist ein Teilraum des Raums der symmetrischen Tensoren, nicht des symmetrischen Quotienten. Dort wäre p ⊗ q + q ⊗ p null.
2. *δ ist linear, und δ(R²) = R.* Die Diagonale e_i ⊗ e_j ↦ [i = j] e_i ist auf A ⊗ A linear. Für R² gibt sie Σ_i R_i² e_i = R, weil R_i² = R_i über F₂. Über einem größeren Körper wäre R ↦ δ(R²) nicht linear. Der Schluss ist also an F₂ gebunden, und das genügt hier.
3. *ker(δ|_S) = W.* δ ist auf S surjektiv (δ(e_i²) = e_i), also hat der Kern die Dimension 3. W liegt im Kern und hat die Dimension 3.
4. *Zählung.* U ⊂ S ⊗ M (dim 6a). (δ ⊗ id)(U) = A ⊗ M nach 1.2, und U ∩ ker(δ ⊗ id) = U ∩ (W ⊗ M) = W ⊗ M nach 1.1. Also dim U = 3a + 3a = 6a, und U = S ⊗ M. Die Summenabbildung ⊕_{c,R} M_{c,R} → U, α ↦ R² ⊗ α, ist surjektiv. Ihr Definitionsraum hat nach (A0) höchstens die Dimension 6a. Also ist sie bijektiv, und es gilt (A1).

**Präzisierung (hergeleitet).** (A0) ist eine Schranke an Σ_{c,R} dim M_{c,R}, nicht an Σ_c u_c. Nach kappa §4.1, Punkt 3, gilt Σ_R dim M_{c,R} = u_c + s_c mit s_c = dim ∩_R M_{c,R}. Der Übergang braucht also s_c = 0 in jeder Farbe. Das gibt kappa §4.1, Punkt 4, für u_c ≤ 10: Die Normalen der Farbe c liegen in Σ_R R^⊥ ⊗ M_{c,R}, und dieser Raum hat höchstens die Dimension 2u_c − 9s_c. Aus 2u_c − 9s_c ≥ 12 und u_c ≤ 10 folgt s_c = 0. Dot nennt diesen Eingang in §1. Ohne ihn wären nur die drei Farben untereinander direkt, nicht die 21 Hüllen, und Satz B bräche: Eine Relation Σ_R R² ⊗ m = 0 mit m ∈ ∩_R M_{c,R} läge im Kern.

**Hergeleitet (Nebenfolge, für §7 gebraucht).** Die Schritte 1.1, 1.2 und 4 brauchen (A0) nicht. Aus dem Normalenspann allein folgt Σ_c U_c = S ⊗ M, also Σ_{c,R} dim M_{c,R} ≥ Σ_c u_c ≥ 6a. (A0) verlangt also genau den straffen Fall Σ_{c,R} dim M_{c,R} = 6a.

**Nachgerechnet** (T2b): An den 30 Bildern der beiden Modelle aus `opus-14-3-acht/` (`modell-888.txt`, `kappa-modell-888.txt`) unter zufälligen Elementen von GL(A) × GL(M) gilt: Summe 24, Normalenrang 12, Hüllenrang 24, also direkt. Nebenbeobachtung, auf die nichts gestützt ist: In 5626 zufälligen nichttrivialen Änderungen eines einzelnen M_{c,R} blieb der Normalenrang nie 12. Der Test der Direktheit läuft also nur auf zwei Bahnen. Der Satz ruht auf der Herleitung.

### 2. Satz B: Ist F_p injektiv? Ja.

**Hergeleitet.** Sei (α_q)_q mit Σ_q n(p, q) ⊗ α_q = 0. Mit ι ⊗ id und (1) folgt

  0 = p² ⊗ Σ_q α_q + Σ_q q² ⊗ α_q + Σ_q (p + q)² ⊗ α_q.

Der erste Block liegt in der Hülle (0, p), denn jedes α_q liegt in M_{0,p}. Im zweiten Block durchläuft q die sechs Punkte ungleich 0 und p, **jeder genau einmal**. Der Summand q² ⊗ α_q liegt in der Hülle (1, q). Im dritten Block ist q ↦ p + q eine Bijektion dieser sechs Punkte auf sich. Also kommt auch jeder Punkt der Farbe 2 genau einmal vor. Weil die Farben verschieden sind, liegen alle Summanden in paarweise verschiedenen Hüllen. Nach (A1) ist jeder Summand null, also q² ⊗ α_q = 0 und α_q = 0. Der Zielraum p^⊥ ⊗ M_{0,p} hat die Dimension 2 dim M_{0,p}. Für einen festen Punkt in Farbe 1 oder 2 geht es genauso: Die beiden anderen Farben durchlaufen dann ihre Punkte je einmal, und die Normale n(p, q) annihiliert alle drei Punkte der Geraden.

Satz B braucht nur die Direktheit, nicht den Normalenspann. Er gilt für beliebige Teilräume Z_{p,q} der Schnitte, insbesondere für die Räume aus Formel (Z) und für die Spanne der tatsächlichen α.

**Nachgerechnet** (T3): 1786 direkte Konfigurationen mit Summe 24, gewonnen durch Irrfahrten von den beiden Modellen aus unter Erhalt der Direktheit. Für jede Farbe, jeden Punkt, die vollen Schnitte und zufällige Teilräume davon ist F_p injektiv. Die größte Summe O der vollen Schnitte war 16 = 2 · 8. Gegenprobe: Ohne Direktheit war F_p in 2043 von 4000 Zufallskonfigurationen nicht injektiv. Die Voraussetzung ist also nötig.

### 3. Anschluss an meine Berichte

Alle Eingänge habe ich gegen meine Berichte abgeglichen (hergeleitet als Abgleich). Die Eingänge selbst bleiben übernommen und ungeprüft.

1. **s_c = 0 bei u_c ≤ 10:** kappa §4.1, Punkt 4. Die Rechnung steht in 1.3. Sie gilt farbweise und braucht keine volle Farbe. In H2 (b) gilt u = (8, 8, 8) (kappa §5.1–5.2), in beiden H3b-Zeilen ebenfalls (h3 §3.1). Also ist überall s_c = 0. Stimmt.
2. **Die zwei Hyperebenen an P und Q:** acht §2, Punkt 3, mit D₀ ∩ A ⊗ K = 0 und u₀ = 8 = β₀ + 2 aus kappa §5.2. Beide liegen in Farbe 0. M′_{P,0} ist eine echte Hyperebene von M_{P,0}, denn das Paketbild P ⊗ P ⊗ α₀ mit α₀ ∉ M′_{P,0} liegt wegen der Injektivität von Φ auf D₀ nicht im reinen Bild. Insbesondere ist d_P ≥ 1, ebenso d_Q ≥ 1. Dot benutzt beides in §4. Stimmt.
3. **Genau 16 Ω bei H2 (b):** acht E4 aus theta §2, Tafel, Zeile (0, 0, 1): 69 = 48 + 3 + 2 + 16. Die Zahl hängt nur an (u, d_Ω, q) und an π′, nicht an der Aufteilung von β. Stimmt.
4. **17 Ω bei H3b:** theta §2, Zeile (0, 1, 1), und kappa §2: 69 − 46 − 6 = 17. Stimmt.
5. **Injektivität von α (acht §3):** Sie braucht D₀ ∩ A ⊗ K = 0 und D_c ∩ A ⊗ K ⊂ A ⊗ ⟨k_c⟩ für c = 1, 2 mit k₁ ≠ k₂. Das Zweite folgt aus u_c = β_c + δ_c − dim(D_c ∩ A ⊗ K) = 9 + 1 − 2 und dem zweidimensionalen billigen Raum A′ ⊗ k_c, der darin liegt. Stimmt. Dot stützt (O) in §4 darauf.

#### 3.5 Ist O dieselbe Größe wie meine Bilanz (O)?

**Hergeleitet.**
- **In §4: ja.** Meine Bilanz ist Σ dim Z_{p,q} über die 42 geordneten Paare (p, q) vom Rang zwei, mit Z_{p,q} aus Formel (Z) (acht §§3, 5). Dot summiert über p und q ≠ 0, p, also über dieselben 42 Paare, und verwendet dieselben Z_{p,q}. Bedingung 1 von (Z) macht sie zu Teilräumen der Schnitte, und Satz B ist anwendbar. Die Hyperebenenbedingung folgt aus den Bedingungen 2 und 3 von (Z), siehe §4 unten.
- **In §5: eine andere, kleinere Größe.** Dort ist Z_{p,q} der Spann der tatsächlichen α an (p, q). Eine Formel (Z) gibt es bei H3b nicht. Der Schluss braucht nur #Ω(p, q) ≤ dim Z_{p,q} (Paarbasis und Injektivität) und Satz B für diese Z_{p,q}. Beides gilt.

### 4. §4: Hat (4) die Dimension 2d_P − 1? Ja.

**Hergeleitet.** Erst die Lage. Für p = P und q ∉ L liegt auch P + q nicht auf L, denn L ist eine Gerade durch P. Bedingung 2 von (Z) verlangt dann σ₀ = σ₁ = 0, also s₁ = s₂ = 0. Weil p ≠ Q, ist b = 0. Die Parität gibt a = 0, also α ∈ M′_{P,0} = H_P. Das gilt für jedes λ. Die λ verkleinern Z_{P,q} höchstens weiter. Für q ∈ {Q, P + Q} ist n(P, q) = n_L. Das Bild von F_P liegt also in

  P^⊥ ⊗ H_P + ⟨n_L⟩ ⊗ M_{0,P}.

Wegen n_L ∈ P^⊥ wähle eine Basis (n_L, n′) von P^⊥. Dann ist der Raum gleich ⟨n_L⟩ ⊗ M_{0,P} ⊕ ⟨n′⟩ ⊗ H_P, mit der Dimension d_P + (d_P − 1) = 2d_P − 1. Das ist Dots Zählung 2(d_P − 1) + d_P − (d_P − 1) mit dem Schnitt ⟨n_L⟩ ⊗ H_P. Ebenso an Q mit b. Summiert gilt O ≤ 2 Σ_p d_p − 2 ≤ 2 · 8 − 2 = 14 < 16.

**Nachgerechnet.**
- T4: erschöpfend für alle 7 Punkte P, alle 3 Geraden durch P (als n_L ∈ P^⊥), alle Teilräume M_{0,P} ⊂ F₂⁴ mit d ≥ 1 und alle Hyperebenen darin: 5040 Fälle, stets 2d − 1.
- T5: Auf den direkten Konfigurationen aus T3 habe ich alle Lagen (P, Q) mit d_P, d_Q ≥ 1 und alle Hyperebenenpaare durchlaufen, 45 610 Fälle. Gerechnet ist die K-freie Relaxation: Schnitt, dazu α ∈ H_P bzw. H_Q außerhalb von L. Stets gilt O ≤ 14, und 14 wird erreicht.
- Dots `run.sh` gibt für mein Referenzmodell O = 14 mit den Punktbeiträgen (3, 1, 4, 0, 0, 0, 6), gleich den Schranken. Für das Kopplungsmodell von kappa ohne Hyperebenen gibt es O = 16 = 2 · 8. Satz B allein reicht bei β = (6, 9, 9) also nicht, die Hyperebenen sind nötig.

**Einordnung (hergeleitet).** Das schließt die Hängestelle aus acht §6 unter den Eingängen. Mein CP-SAT-Lauf `--frei-k --ohne-d --max` fand dort als bestes 14 bei der LP-Schranke 43. Nach Dot ist 14 das Maximum, sobald (N) gilt. Mein gescheiterter Ansatz acht §8, Punkt 4 (Lemma S zählt nur Tripel), verfehlte genau diese Kopplung über einen festen Punkt.

### 5. §5: (6), (7) und x = y = 0

**Hergeleitet.**
- **(6):** E_c = D_c ∩ A ⊗ K ist der Kern von id ⊗ ℰ auf D_c, und U_c = (id ⊗ ℰ)(D_c) nach Definition (kappa E2). Mit dim D_c = β_c + δ_c (h3 E6, δ = (1, 2, 2)) gilt dim E_c = β_c + δ_c − u_c. Satz A erzwingt Σ u_c = 24, mit den Schranken u_c ≤ 8 also u_c = 8. Für β = (9, 8, 6) gilt dim E = (2, 2, 0), für (11, 6, 6) gilt (4, 0, 0). Stimmt. Diese Gleichheit liefert Satz A, nicht die Schrankentafel.
- **(7):** Bei α = 0 gilt ℰ(x) = p ⊗ 0 = 0, also x ∈ K, ebenso y. Die Komponenten von Π((p, q) ⊗ (x, y)) liegen in den D_c und in A ⊗ K, also in E_c. Stimmt.
- **β = (9, 8, 6):** E_{c₀} enthält A′₀ ⊗ k₀ (h3 E7) und hat die Dimension 2, also gilt Gleichheit. Ebenso E_d = A′₁ ⊗ k₁, und E der dritten Farbe ist 0. Aus ℓ ⊗ z ∈ A ⊗ ⟨k⟩ mit ℓ ≠ 0 folgt z ∈ ⟨k⟩. Die Rechte der dritten Farbe ist also 0. Die beiden anderen Rechten sind dann gleich, denn x + y + (x + y) = 0, und liegen in ⟨k₀⟩ ∩ ⟨k₁⟩ = 0 („anderes k“). Stimmt, für jede Lage der drei Farben auf den Π-Stellen.
- **β = (11, 6, 6):** Zwei Farben haben E = 0, ihre Rechten sind 0, und die dritte ist deren Summe, also auch 0. Hier braucht man k ≠ k′ nur für die Schranke u_{c₀} ≤ 8 (h3 §3.1), nicht für den Nullschritt. Dot sagt das richtig.
- **Abschluss:** Rechte zu derselben linken Matrix sind unabhängig (Paarbasis, h3 E4). Mit der Injektivität gilt #Ω(p, q) ≤ dim Z_{p,q}. Die 17 Ω geben O ≥ 17, Satz B gibt O ≤ 16. Stimmt.

**Nachgerechnet** (T6): für alle Lagen der Typen (billig, billig, null) und (doppelt, null, null) auf den drei Π-Stellen, alle Paare von Ebenen A′₀, A′₁ ⊂ A, alle k₀ ≠ k₁ in K = F₂² und alle 42 linken Matrizen. Das sind 74 088 Fälle, und stets ist (x, y) = (0, 0) die einzige Lösung.

### 6. Dots Prüfer

**Nachgerechnet.** `PYTHONSAFEPATH=1 sh chatgpt-14-3-acht/run.sh` läuft mit Rückgabecode 0 in 0,8 s, alle drei Referenzvergleiche stimmen. Die Dateien unter `chatgpt-14-3-acht/upstream/` sind byte-gleich mit denen in `opus-14-3-acht/`.

**Hergeleitet, zwei Anmerkungen.**
1. Der H3b-Test in `check.py` legt die Lage fest: billige Farben auf den Stellen 0 und 1 bzw. beide Kollisionen auf Stelle 0. In der zweiten Zeile setzt er y = 0 selbst. Er ist damit fast eine Wiederholung der Herleitung. T6 deckt alle Lagen ab.
2. Die 92 Platzierungen in Gegenprobe 2 laufen über ein einziges Modell. Dot sagt das selbst („Test der Schranke, nicht der mathematische Grund“). T5 deckt 45 610 Platzierungen auf 400 verschiedenen direkten Konfigurationen ab.

## Teil 2: Was sich ergibt (vermutet)

Höchstens drei Punkte, keine ausgeführten Beweise.

### 7.1 Vermutet: ganz H2 (b) und alle Zeilen „billig / billig“ von H3b fallen

Alle Schrankentripel dieser Zeilen summieren sich zu 24, und jedes u_c ist ≤ 10, also s_c = 0. Das sind kappa §5.1 mit {7, 8, 9}, {8, 8, 8}, {7, 7, 10} und h3 §3.1 mit (9, 7, 8), (8, 8, 8), (8, 7, 9), (6, 8, 10), (6, 9, 9), (7, 8, 9). Satz A gilt dann und erzwingt, dass jede Schranke erreicht wird. Damit ist D_c ∩ A ⊗ K in jeder Farbe genau der billige Raum bzw. null. Die Injektivität von α folgt wie in acht §3 (H2 (b)) bzw. wie in Dot §5 (Typ (2, 2, 0) oder (4, 0, 0)). Satz B in der Farbe mit der kleinsten Schranke gibt O ≤ 2 · min_c u_c. Nur (8, 8, 8) hat das Minimum 8. Alle anderen Tripel haben Minimum ≤ 7, also O ≤ 14. Das ist kleiner als 16 (H2 (b)) und als 17 (H3b), und zwar **ohne Hyperebenen**. Bei H3b reicht sogar (8, 8, 8), wie Dot zeigt. Bei H2 (b), (8, 8, 8), braucht man die Hyperebenen aus Dot §4.

Zu sichern wäre:
- die Vollständigkeit der beiden Schrankentafeln;
- die Lage der billigen Räume bei den anderen Aufteilungen von β. Bei H2 (b) gilt sie wie bei (6, 9, 9), denn u₀ = β₀ + 2 erzwingt D₀ ∩ A ⊗ K = 0.

### 7.2 Vermutet: Reichweite innerhalb von 14.3

Nach der Nebenfolge in 1.3 gilt bei θ = 1 stets Σ_{c,R} dim M_{c,R} ≥ 24. A und B greifen also genau in den *straffen* Zeilen mit Summe der Hüllenschranken 24. Dort gilt O ≤ 2 · min_c u_c ≤ 16. Fällt dann jede straffe Zeile mit mindestens 17 Ω oder mit min u_c ≤ 7, sobald α injektiv ist? Das vermute ich.

- **H3a und H4 (h = 4, 5, 6):** Die offenen Stellen sind κ_out ≥ 10, ε = 1 und die fehlende Einheit bei h = 5. Das sind Zählungen in L² ⊗ K_f² gegen ⟨2, 2, 10⟩ (h3 §§2, 4) und keine straffen Hüllenzeilen. Ich vermute keinen unmittelbaren Zugriff.
- **H5** (π′ = 3, (0, 1, 1) mit 17 Ω und (1, 1, 1) mit 18 Ω nach theta §2) und **H6** (π′ = 1, 2 mit 16 bis 19 Ω): Die Hüllentafeln dieser Zweige sind nicht aufgestellt (theta: „nicht übertragen“). Wo eine straffe Zeile mit α-Injektivität auftritt, fiele sie nach dem Kriterium oben, bei 17 oder mehr Ω ohne weitere Information. Das Werkzeug gehört deshalb an den Anfang, bevor man dort Register überträgt.

### 7.3 Vermutet: 13.3 und 15.3

A und B brauchen nur A = F₂³, die Diagonalform der Hüllen, den Normalenspann und (A0). Sie sind in a parametrisch. Bei θ = 1 ist ℰ vom Rang 12, also a = 4 bei 13.3 und bei 15.3. Dann gilt dasselbe Kriterium wie in 7.2.
- **13.3:** Dort ist ker ℰ eine Gerade. Die Kette ist dort schon geschlossen (übernommen aus kappa E8, ungeprüft). A und B böten für ihre straffen Zeilen einen unabhängigen kurzen Weg. Den Wert dafür sehe ich als Gegenprobe der Kette, nicht als neuen Schluss.
- **15.3:** Dort ist dim ker ℰ ≥ 3 (übernommen aus `opus-m15-f2-lage.md` über `opus-sechzehner-theta-karte.md`). Billige Kollisionen haben mehr Platz, und straffe Zeilen dürften häufiger sein. Der Nullschritt (7) muss dort aber neu durchgerechnet werden: Bei größerem K können die billigen Räume in zwei Farben dieselbe Kernlinie oder größere Kernräume tragen, und dann muss x = y = 0 nicht mehr folgen.

## 8. Gelesen, Offenlegung, Verbrauch

**Gelesen:**
- `CLAUDE.md` und der Auftrag.
- Aus `PROTOKOLL.md` die Überschriften, aus `STATUS.md` den Anfang. Beides kam als gekürzte Ausgabe eines einzigen Befehls; `LOG.md` habe ich nicht gelesen.
- `chatgpt-14-3-acht.md` ganz, dazu `chatgpt-14-3-acht/check.py` und `run.sh` ganz. Die Dateien unter `upstream/` habe ich byte-weise mit `opus-14-3-acht/` verglichen und `modell-888.txt` und `kappa-modell-888.txt` gelesen.
- `opus-14-3-acht.md`, `opus-14-3-kappa.md` und `opus-14-3-h3.md`, alle ganz.
- `opus-14-3-theta.md` bis einschließlich §3, Anfang.
- Aus `versuche/` nur die Dateiliste, mit Stichwortsuche nach 14.3, Normalen, Bilanz, Kopplung und Hebung. Treffer: `V-KP-LEAN-kopplungspreis.md` und `V-M17-kopplungszaehlung.md`, beide nur dem Namen nach. Ich habe keinen neuen Ansatz begonnen, sondern gegengelesen.
- Zur Einordnung von 15.3 eine Stichwortsuche in `erkundung/` (Zeilen aus `opus-sechzehner-theta-karte.md`, `opus-m15-f2-lage.md`, `fable-beweisarchitektur-m13.md`).

**Offenlegung:**
- Aus dem Projektgedächtnis war nichts eingeblendet, und ich habe nichts hineingeschrieben.
- Die Urteile über die Sätze A und B, §4 und §5 habe ich hergeleitet, bevor ich meine Gegenrechnung geschrieben habe.
- Dot übernimmt Eingänge aus meinen eigenen Berichten acht, kappa und h3. Bei Punkt 3 lese ich also mich selbst gegen. Das ist keine unabhängige Prüfung dieser Eingänge.
- Die erste Fassung von T2b hatte einen Zählfehler: Sie zählte unveränderte Konfigurationen als angenommene Schritte. Ich habe sie umgeschrieben, bevor ich ein Ergebnis daraus übernommen habe.
- `gegen.py` steht im Anhang, weil der Auftrag genau eine Datei verlangt.

**Verbrauch:** keine Subagenten, keine Fremdmodell-Anfragen. Rechenblöcke, jeder unter einer Minute:
- Dots `run.sh` (0,8 s);
- `gegen.py` mit den Saaten 1, 2 und 3, je 4 bis 16 s, auch in den Zwischenfassungen.

## Anhang: `gegen.py`

Aufruf aus der Wurzel des Repos, nach Speichern des Blocks als `gegen.py` in einem eigenen Ordner:

    python3 -I gegen.py 1 erkundung/char2-allgemein/opus-14-3-acht

Das erste Argument ist die Saat, das zweite der Ordner mit `modell-888.txt` und `kappa-modell-888.txt`. Nur Standardbibliothek. Ausgabe bei Saat 1 (Laufzeit 3,8 s):

```text
T1 identity (1) checked for 42 ordered pairs
T2 random configs with full normal span: 640 all have U=S(x)M (dim 24), W(x)M in U, full diagonal
T2b 30 GL images with span 12 and total 24: all direct; non-trivial single changes 5626 , span 12 kept in 0
T3 direct configurations (total 24): 1786 ; F_p injective everywhere; max O of admissible sets 16
T3 control: without directness F_p fails in 2043 of 4000 random configs
T5 relaxed hyperplane bound O<=14: 45610 placements on direct configurations; max seen 14
T4 dimension 2d-1 of (4) checked in 5040 cases
T6 H3b zero-alpha: all placements of the two row types, only (0,0) in 74088 tests
all checks passed
```

```python
#!/usr/bin/env python3
"""Independent re-check of Dot's Satz A, Satz B, the (4) dimension and the H3b zero-alpha step.
Standard library only. Tensors in A(x)A(x)M with A=F2^3, M=F2^4 as 36-bit ints."""
import random, itertools, sys
random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 1)
MODELDIR=sys.argv[2] if len(sys.argv)>2 else '.'
PTS=range(1,8)
def rank(vs):
    basis={}
    for v in vs:
        while v:
            h=v.bit_length()-1
            if h in basis: v^=basis[h]
            else: basis[h]=v; break
    return len(basis)
def par(x): return bin(x).count('1')&1
def t2(x,y,dy): # x in F2^a, y in F2^dy -> x(x)y
    r=0
    for i in range(x.bit_length()):
        if x>>i&1: r|=y<<(dy*i)
    return r
def T(p,q,a): return t2(t2(p,q,3),a,4)     # p(x)q(x)a, 36 bits
def nrm(p,q):
    c=[n for n in PTS if not par(n&p) and not par(n&q)]; assert len(c)==1; return c[0]
def NA(n,a): return t2(n,a,4)              # A*(x)M, 12 bits
def span(gens):
    s={0}
    for g in gens: s|={x^g for x in s}
    return s
SUBS=[]  # all subspaces of F2^4 as frozensets (with 0)
seen=set()
for k in range(0,5):
    for g in itertools.combinations(range(1,16),k):
        s=frozenset(span(g))
        if len(s)==1<<k and s not in seen: seen.add(s); SUBS.append(s)
assert len(SUBS)==1+15+35+15+1
def dim(s): return len(s).bit_length()-1
BYDIM={d:[s for s in SUBS if dim(s)==d] for d in range(5)}

# T1: identity (1): p(x)q+q(x)p = p^2+q^2+(p+q)^2, and it is the image of n(p,q) under one fixed linear iota
iota={1:T(2,4,1)^T(4,2,1),2:T(4,1,1)^T(1,4,1),4:T(1,2,1)^T(2,1,1)}  # e1*<->e2e3+e3e2 cyclic, alpha=1
def xorsum(xs):
    r=0
    for x in xs: r^=x
    return r
c=0
for p in PTS:
    for q in PTS:
        if p==q: continue
        lhs=T(p,q,1)^T(q,p,1); rhs=T(p,p,1)^T(q,q,1)^T(p^q,p^q,1)
        assert lhs==rhs==xorsum(iota[b] for b in (1,2,4) if nrm(p,q)&b); c+=1
print('T1 identity (1) checked for',c,'ordered pairs')

# helpers on configurations: Mc[c][R] = subspace (frozenset)
def basis_of(s):
    b=[];
    for v in sorted(s):
        if v and rank(b+[v])>len(b): b.append(v)
    return b
def hull_gens(Mc): return [T(R,R,a) for c in range(3) for R in PTS for a in basis_of(Mc[c][R])]
def admissible(Mc):
    return {(p,q):Mc[0][p]&Mc[1][q]&Mc[2][p^q] for p in PTS for q in PTS if p!=q}
def normal_rank(Z): return rank(NA(nrm(p,q),a) for (p,q),S in Z.items() for a in S)
def diag(x): # diagonal map S(x)M -> A(x)M : entry (i,i)
    return sum(((x>>(4*(3*i+i)))&15)<<(4*i) for i in range(3))
def total(Mc): return sum(dim(Mc[c][R]) for c in range(3) for R in PTS)

# T2: Satz A, first part, on random configurations of arbitrary size:
# normals of admissible triples span A*(x)M  ==>  U contains W(x)M and diag(U)=A(x)M, dim U=24.
W=[T(p,q,a)^T(q,p,a) for p in PTS for q in PTS if p<q for a in (1,2,4,8)]
assert rank(W)==12
hits=0
for trial in range(3000):
    Mc=[{R:random.choice(BYDIM[random.choice([1,2,2,3,3])]) for R in PTS} for c in range(3)]
    Z=admissible(Mc)
    if normal_rank(Z)<12: continue
    hits+=1
    U=hull_gens(Mc); r=rank(U)
    assert r==24 and rank(U+W)==r and rank([diag(x) for x in U])==12
    if total(Mc)<=24: assert r==total(Mc)  # direct
print('T2 random configs with full normal span:',hits,'all have U=S(x)M (dim 24), W(x)M in U, full diagonal')

# Seeds: the two models of opus-14-3-acht (lifted reference model and kappa coupling model), M-level only.
import json, os
SEEDS=[]
for f in ['modell-888.txt','kappa-modell-888.txt']:
    m=json.loads(open(os.path.join(MODELDIR,f)).read().split('MODELL ')[1].splitlines()[0])
    SEEDS.append([{R:frozenset(span(m['M'][c][R-1])) for R in PTS} for c in range(3)])
def gl(n):
    while True:
        cols=[random.randrange(1,1<<n) for _ in range(n)]
        if rank(cols)==n: return cols
def apply(cols,x): return xorsum(cols[i] for i in range(len(cols)) if x>>i&1)
def transform(Mc):
    gA=gl(3); gM=gl(4)  # GL(A) x GL(M); preserves admissibility, normal rank and directness
    return [{apply(gA,R):frozenset(apply(gM,a) for a in Mc[c][R]) for R in PTS} for c in range(3)]
def move(Mc):
    c=random.randrange(3); R,S=random.sample(list(PTS),2)
    N=[dict(x) for x in Mc]
    if random.random()<0.5 or dim(N[c][R])==0 or dim(N[c][S])==4:
        N[c][R]=random.choice(BYDIM[dim(N[c][R])])
    else: # shift one dimension from R to S inside colour c
        sub=[h for h in BYDIM[dim(N[c][R])-1] if h<=N[c][R]]
        sup=[h for h in BYDIM[dim(N[c][S])+1] if N[c][S]<=h]
        N[c][R]=random.choice(sub); N[c][S]=random.choice(sup)
    return N
# T2b: Satz A, directness, on the GL(A)xGL(M) images of the two seeds (total 24, normal span 12), and a
# side observation: random non-trivial single changes of one M_{c,R} (directness NOT enforced) never keep span 12.
startsA=0; tries=0; kept=0
for seed in SEEDS:
    for run in range(15):
        Mc=transform(seed)
        assert total(Mc)==24 and normal_rank(admissible(Mc))==12 and rank(hull_gens(Mc))==24
        startsA+=1
        for step in range(300):
            N=move(Mc)
            if N==Mc: continue
            tries+=1
            if normal_rank(admissible(N))==12:
                kept+=1; assert rank(hull_gens(N))==total(N)==24
print('T2b',startsA,'GL images with span 12 and total 24: all direct; non-trivial single changes',tries,', span 12 kept in',kept)

# T3: Satz B on direct configurations (walk keeping directness, normal span not required).
def Fp_ok(Mc,Z):
    for col in range(3):
        for x in PTS:
            gens=[]; cnt=0
            for p in PTS:
                for q in PTS:
                    if p==q: continue
                    if (p,q,p^q)[col]!=x: continue
                    b=basis_of(Z[p,q]); cnt+=len(b)
                    gens+=[NA(nrm(p,q),a) for a in b]
            if rank(gens)!=cnt: return False
            assert cnt<=2*dim(Mc[col][x])
    return True
visitedB=set(); Omax=0
for seed in SEEDS:
    for run in range(15):
        Mc=transform(seed)
        for step in range(300):
            N=move(Mc)
            if rank(hull_gens(N))==24:
                Mc=N
                Z=admissible(Mc)
                Z2={k:frozenset(span(random.sample(basis_of(v),random.randint(0,len(basis_of(v)))))) for k,v in Z.items()}
                assert Fp_ok(Mc,Z) and Fp_ok(Mc,Z2)
                O=sum(dim(v) for v in Z.values()); assert O<=16; Omax=max(Omax,O)
                visitedB.add(tuple(tuple(sorted(Mc[c][R])) for c in range(3) for R in PTS))
print('T3 direct configurations (total 24):',len(visitedB),'; F_p injective everywhere; max O of admissible sets',Omax)
neg=0
for trial in range(4000):
    Mc=[{R:random.choice(BYDIM[random.choice([1,2,3])]) for R in PTS} for c in range(3)]
    if not Fp_ok(Mc,admissible(Mc)): neg+=1
print('T3 control: without directness F_p fails in',neg,'of 4000 random configs')
assert neg>0

# T5: relaxed H2(b) bound with two hyperplanes in colour 0 on the direct configurations of T3
def relaxedO(Mc,P,Q,HP,HQ):
    Z=admissible(Mc); L={P,Q,P^Q}; O=0
    for (p,q),S in Z.items():
        if p==P and q not in L: S=S&HP
        if p==Q and q not in L: S=S&HQ
        O+=dim(S)
    return O
c5=0; mx=0
for key in list(visitedB)[:400]:
    Mc=[{R:frozenset(key[7*c+R-1]) for R in PTS} for c in range(3)]
    for P in PTS:
        for Q in PTS:
            if P==Q or dim(Mc[0][P])==0 or dim(Mc[0][Q])==0: continue
            for HP in [h for h in BYDIM[dim(Mc[0][P])-1] if h<=Mc[0][P]]:
                for HQ in [h for h in BYDIM[dim(Mc[0][Q])-1] if h<=Mc[0][Q]]:
                    o=relaxedO(Mc,P,Q,HP,HQ); assert o<=14; mx=max(mx,o); c5+=1
print('T5 relaxed hyperplane bound O<=14:',c5,'placements on direct configurations; max seen',mx)

# T4: dimension of (4): P^perp(x)H + <n_L>(x)M_P = 2d-1 for every P, line L through P, M_P of dim d>=1, hyperplane H
cnt=0
for P in PTS:
    perp=[n for n in PTS if not par(n&P)]
    for nL in perp:
        for d in range(1,5):
            for Ms in BYDIM[d]:
                for H in BYDIM[d-1]:
                    if not H<=Ms: continue
                    g=[NA(n,a) for n in perp for a in H]+[NA(nL,a) for a in Ms]
                    assert rank(g)==2*d-1; cnt+=1
print('T4 dimension 2d-1 of (4) checked in',cnt,'cases')

# T6: H3b zero-alpha step for every placement of the E-types over the three Pi-positions.
# Rights at alpha=0: z0=x, z1=y, z2=x+y in K=F2^2; E_c given as subspaces of A(x)K.
planes=[frozenset(span([a,b])) for a in PTS for b in PTS if a<b]
planes=list(set(planes))
def tens(S,k): return frozenset(t2(z,k,2) for z in S)
c6=0
for kinds in set(itertools.permutations(['cheap','cheap','zero'])) | set(itertools.permutations(['double','zero','zero'])):
    for k0 in (1,2,3):
        for k1 in (1,2,3):
            if k0==k1: continue
            for A0 in planes:
                for A1 in planes:
                    E=[]
                    ci=0
                    for kind in kinds:
                        if kind=='zero': E.append({0})
                        elif kind=='double': E.append({a^b for a in tens(A0,k0) for b in tens(A1,k1)})
                        else:
                            E.append(tens(A0 if ci==0 else A1, k0 if ci==0 else k1)); ci+=1
                    for p in PTS:
                        for q in PTS:
                            if p==q: continue
                            sol=[(x,y) for x in range(4) for y in range(4)
                                 if t2(p,x,2) in E[0] and t2(q,y,2) in E[1] and t2(p^q,x^y,2) in E[2]]
                            assert sol==[(0,0)]; c6+=1
print('T6 H3b zero-alpha: all placements of the two row types, only (0,0) in',c6,'tests')
print('all checks passed')
```
