Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: die 14.8-Berichte zu (2,1,2), (2,1,3) und (1,2,u)

- **Auftrag:** opus-gegenlesung-14-8-zwei (`erkundung/char2-allgemein/auftrag-opus-gegenlesung-14-8-zwei.md`).
- **Lesestand:** Die Auftragsdatei kommt mit `768087e9136b5b21f4d212ae090f7d05f0d7c186` („Begleitchat: Dot-Bericht zum Restprofil ablegen, gebündelte Gegenlesung und Folgeauftrag“) ins Repo. Auf der Hauptlinie von `main` ist der erste Commit mit der Datei der Merge #2020, `b4c79357315765726aa53fe6898a9f2993041d0b`. Auf diesem Stand habe ich gelesen und gerechnet.
- **Gegenstand:**
  - **UZ** = `erkundung/char2-allgemein/chatgpt-14-8-u-zwei.md` mit Ordner `chatgpt-14-8-u-zwei/`;
  - **DE** = `erkundung/char2-allgemein/chatgpt-14-8-d-eins.md` mit Ordner `chatgpt-14-8-d-eins/`.
- **Eingang laut Auftrag:** meine Gegenlesung #2016 (`opus-gegenlesung-14-8-teil.md`, hier **T16**).
- **Abkürzungen:** D = `chatgpt-14-8-bueschel.md`, R = `chatgpt-14-8-rest.md`, Bl = `chatgpt-14-8-bloecke.md`, B = `chatgpt-bueschel-14-7.md`, GP = `erkundung/moonshots/3213-fanokern/gegenlesung-paarzahl.md`.
- **Programme und Ausgaben:** `erkundung/char2-allgemein/opus-gegenlesung-14-8-zwei/`. Die Programme sind eigener Code. Aus den Berichtsordnern übernehme ich nichts. Deren Programme laufen nur als Prüfer und um die Vergleichslisten zu erzeugen.
- **Kennzeichnung:**
  - *hergeleitet:* von mir Schritt für Schritt nachvollzogen oder neu hergeleitet;
  - *nachgerechnet:* von meinen Programmen oder den Programmen der Berichte ausgerechnet und von mir laufen gelassen;
  - *übernommen:* aus der genannten Datei, von mir nicht neu durchgesehen;
  - *vermutet:* nicht belegt.
- **Bedeutung der Urteile:** „trägt“ heißt, dass ich keinen Fehler gefunden habe. Es ist kein Status.

# Teil 1: Urteil

## 0. Urteile im Überblick

| Prüfpunkt | Gegenstand | Urteil | Art |
|---|---|---|---|
| 1 | UZ §1: K₁, K₀, Schranke (1), „immer Sechserraum“, 5 = c + t − 1 in (2) | **trägt** | hergeleitet |
| 2 | UZ §§3–5: ξ als polynomialer Koeffizientenvektor, Rohfehler, Bedingung (4), simultaner Fano-Label-Lift für (23,1,0) | **trägt mit Korrektur.** Eine Begründung in §3.2 ist falsch formuliert; die Aussage stimmt (K1) | hergeleitet; `joint2.cpp` und `simul.cpp` im Code durchgesehen; Prüfer nachgerechnet |
| 3 | UZ §6: quadratisches Modell mit gemeinsamem χ_t, universeller Produktraumtest | **trägt** | hergeleitet; Tafelerzeugung und Produktraumtest mit eigenem Register für c = 3 und c = 4 nachgerechnet |
| 4 | DE §§1–2: K₁ ohne C_Y = S_Y, (Y1) aus GP §3.4, (Y3) | **trägt** | hergeleitet; GP §3.4 übernommen, Anschluss an d = 2 hergeleitet |
| 5 | DE §§3–4: Y-Zielkerntest, (O18) | **trägt** | hergeleitet; lineares Register und Zielkerntest mit eigenem Programm nachgerechnet; (O18) für u = 3 mit eigenem Programm nachgerechnet; `full-output.cpp` im Code durchgesehen |
| 6 | DE §§5–7: (P18), Vollständigkeit von §5.2, Maskenkopplung, Y rein bei (1,2,3) | **trägt** | hergeleitet; `simcost.cpp` im Code durchgesehen; Bahnreduktion mit anderen Vertretern nachgerechnet |

**Gesamturteil.** In beiden Berichten habe ich keinen mathematischen Fehler gefunden. Eine Begründung ist zu ersetzen (K1); sie ändert kein Ergebnis. Unter den übernommenen Eingängen folgt:
- **(2,1,2)** fällt bei beiden Blockzahlen (24,0,1) und (23,1,0) (UZ §§3–5).
- **(2,1,3)** fällt im linearen Zweig (UZ §4) und im quadratischen Zweig (UZ §6).
- **(1,2,1)** und **(1,2,2)** fallen (DE §§2–6).
- **(1,2,3)** fällt im linearen Zweig (DE §4) und im quadratischen Zweig (DE §7 mit UZ §6).

Zusammen mit T16 bleiben von den 16 Hilfstupeln in 14.8 die vier Tupel (2,2,1), (2,2,2), (2,2,3), (2,2,4). Das ist mein Leseergebnis, kein Status.

Übernommen, nicht neu durchgesehen:
- alles, was T16 als übernommen führt (Profildaten 14.8, (G1)–(G3), Fehlertripel, H₀, c ≤ 4, Lemma D, Lemma F, Θ-Injektivität, (H2), (H4), (K2), (K8), Satz I, Unabhängigkeit der 69 Produkte);
- aus D: j(ℒ) ≤ 1, j(U) = 0 bei u = 1, 2, j(U) ≤ 1 bei u = 3 (D §3, in T16 als Prüfpunkt 2 gegengelesen);
- C_Y = S_Y bei d_Ω = 2 und die binäre Punktblockzerlegung (R §5, Bl §1, GP §4), nur für UZ;
- GP §3.4 (dim W − dim M = dim Δ, dim M − dim U ≥ 3 dim Δ); GP stammt von mir, ich habe es hier nicht neu durchgesehen;
- dim S(ω)|_Y = 27 − u für den Auswertungsfilter in `simul.cpp` (T16, K2).

**Welche Tupel bei welchem Schritt hängen.** Diese Kette ist nur für den Fall angegeben, dass ein Eingang später fällt:
- UZ §1 (Sechserraum) trägt alle fünf Tupel; DE §1.1 wiederholt den Schluss ohne C_Y = S_Y.
- UZ §1.3 (Blockzahl aus C_Y = S_Y) trägt nur (2,1,2) und (2,1,3).
- UZ §§3–4 tragen (2,1,2) bei (24,0,1) und den linearen Zweig von (2,1,3).
- UZ §5 trägt (2,1,2) bei (23,1,0).
- UZ §6 trägt den quadratischen Zweig von (2,1,3) und (1,2,3).
- DE §§2–3 ((Y1), (Y3), Zielkern 24) tragen (1,2,1), (1,2,2) und über B* ≥ 24 auch DE §7.
- DE §4 (O18) trägt den linearen Zweig von (1,2,3) allein und ist Vorstufe für (1,2,1), (1,2,2).
- DE §§5–6 (P18 und Kopplung) tragen (1,2,1) und (1,2,2).

Die Prüfer beider Berichte geben ihre `ref.txt` zeichengleich wieder (§7). Die tragenden Zählungen habe ich mit eigenen Programmen und anderer Aufzählung nachgebaut. Sie stimmen.

## 1. Prüfpunkt 1: UZ §1

**Urteil: trägt** (hergeleitet).

1. **K₁ und die Division durch v × z.** W_G(z) ist homogen vom Grad zwei, mit Koeffizienten in K, und verschwindet für G ∈ H(v) an der Stelle v. Über F = F₂(s) ist die Division durch die Linearform v × z = v₀z₁ + v₁z₀ ein polynomialer Schritt. Der Quotient T hat Koeffizienten in K ⊗ F, denn die Quotientenabbildung modulo K³ ist linear und bildet W_G auf null ab. ℓ_t · T_t = 0 folgt aus ℓ_t · W_G,t = 0 durch Kürzen. Auf Y hat W_G,t den Faktor κ_t(z), weil ℓ_t = κ_t p_t. κ_t ist binär, v × z für nichtbinäres v nicht, beide sind teilerfremd. Also κ_t | T_t. (hergeleitet)
2. **Schranke (1).** Die Auswertung T ↦ T(v) landet nach der Rahmenskalierung in den ersten Fehlersyzygien von ℒ: Die Werte liegen in S³, weil die Rohwerte in K³ liegen. Auf Y gilt T_t(w) = b₀(t) T_t(v), also liegt jede Y-Komponente in ℒ. Ihr Kern ist {(v × z) k}: Eine lineare Vektorform mit Nullstelle v ist ein Vielfaches von v × z. κ_t | T_t erzwingt k_t = 0 auf Y. Die übrigen Bedingungen sind genau die Definition von K₀. Die konstante Auswertung von K₀ ist injektiv in Syz(U). Damit dim K₁ ≤ j(ℒ) + dim K₀ ≤ j(ℒ) + j(U). (hergeleitet; j-Werte aus D übernommen)
3. **„Immer Sechserraum“.** K₁ ≠ 0, weil c ≤ 4 < 5 = n.
   - Bei u = 2 ist dim K₁ = 1. Es bleibt zu zeigen, dass z₀T und z₁T einzeln im Bild des binären Operators W liegen. Für G ∈ H(v) ist W_G = (v₀z₁ + v₁z₀) T mit einem Skalar in F. Schreibe G = Σ_i f_i G_i mit binären G_i und über F₂ linear unabhängigen f_i ∈ F. Ein Koeffizientenvergleich in z₀T, z₁T über der F₂-Basis der f_i zeigt, dass beide binären Vektoren im Bild von W liegen. W bildet H(v) in die Gerade F · (v × z) T ab, mit Kern H₀ ⊗ F. Also 5 ≤ c + 1, damit c = 4. Hebungen G₀, G₁ mit W_G₀ = z₁T, W_G₁ = z₀T geben W(v₀G₀ + v₁G₁) = (v × z) T, also H(v) = H₀ + ⟨v₀G₀ + v₁G₁⟩. (hergeleitet)
   - Bei u = 3 und dim K₁ = 2 gibt (1) mit j(ℒ) ≤ 1 die Ungleichung dim K₀ ≥ 1, mit j(U) ≤ 1 also dim K₀ = 1. Es gilt P₁ K₀ ⊆ K₁: U_r besteht aus Relationen, die auf Y null sind, also ist k_Y = 0 und die Teilbarkeit auf Y trivial; ℓ_t · k_t = 0 überträgt sich auf z_i k_t. P₁ k ist zweidimensional, also gleich K₁. V = {G : W_G = k p_G} ist das Urbild von k P₂. Für G ∈ V ⊗ F gilt G ∈ H(v) genau dann, wenn p_G(v) = 0. Die Richtung „⇒“ folgt aus W_G(v) = 0 und k ≠ 0. Die Richtung „⇐“ folgt, weil W_G = k p_G durch v × z teilbar ist und der Quotient in K₁ ⊗ F liegt. Aus H(v) ⊆ V ⊗ F folgt dann (2): 5 = c + t − 1. (hergeleitet)
   - Der gemeinsame Linearfaktor bei t = 2: p_G = l · q_G mit fester Linearform l. Dann ist W_G = (k l) q_G, und k l ∈ K₁ spielt die Rolle von T im linearen Fall. Das ist genau die lineare Struktur mit T = l k. (hergeleitet)
   - Zur Zählung in `quad.cpp`: Von den 42 geordneten Paaren verschiedener Formen in P₂ haben 18 einen gemeinsamen Linearfaktor, 24 keinen. P₂ hat 168 geordnete Basen. (nachgerechnet, §7.4)

## 2. Prüfpunkt 2: UZ §§3–5

**Urteil: trägt mit Korrektur K1** (hergeleitet; Code durchgesehen).

1. **ξ als Polynom.** Die vier 3 × 3-Minoren von Q₁ + z Q₀ geben einen polynomialen Kernvektor r(z). Die Kombination R(z) der Tafelzeilen hat bewegliche Spalten (P(z), z P(z)). Das prüft mein `o18.cpp` mit einer Assertion an jeder Tafel. Für eine Ω-Zeile ist g_t(z) linear in den η-Werten, also polynomial. B §2.1 gibt A_tᵀ g_t = ξ_t (z, 1). Die Koeffizienten von ξ liegen in U_r, weil ξ ∈ U_r ⊗ F gilt und U_r binär ist. (hergeleitet; Assertion x₀ = z ξ in `o18.cpp` nachgerechnet, an allen 1638 Tafeln)
2. **Rohfehler.** E_t sind die Koeffizienten von T_t = W_G₀,t / z₁ = W_G₁,t / z₀. Beide Quotienten sind gleich; `o18.cpp` prüft das mit einer Assertion. Für f ⊥ E_Y ist (f(E_t))_t ∈ K, weil T Koeffizienten in K³ hat. Auf Y ist dieser Vektor null, also liegt er in U_r. (hergeleitet)
   - Beim Dreier: Die Summe der drei Produkte ist die τ-Scheibe, ihr W ist null. Also T₁ + T₂ + T₃ = 0. Mit κ₃ = κ₁ + κ₂ folgt k₁ = k₂ = k₃. E_Y hat Rang zwei (k z₀, k z₁). Beim Einzelblock hat E_Y Rang eins. (hergeleitet)
   - Dass E_Y ≠ 0 bei u = 2 gilt, ist richtig, aber anders zu begründen (K1).
3. **Bedingung (4).** Nach Elimination der Zielrichtungen gilt Z C_Ωᵀ = 0 und Lᵀ = Nᵀ C_Ωᵀ. Jede Zeile von C_Ω gibt eine Kombination mit z-Anteil null und Normalenanteil gleich einer Zeile von L. Diese Zeilen spannen einen Raum der Dimension l = rank L. Das ist genau rank(n, z) − rank(z) ≥ l. Die Bedingung ist monoton: Mehr zugelassene Kandidaten können den Wert nur erhöhen. Daher ist das Aufzählen aller von höchstens u Gruppenschlüsseln erzeugten Räume vollständig. (hergeleitet)
4. **`joint2.cpp`.** Ich habe den Code durchgesehen:
   - zulässige Rechtsräume;
   - Normalendekodierung;
   - ξ mit beiden Assertionen;
   - Rohfehler mit beiden Quotienten;
   - Einzel- und Dreierblöcke (der dritte Dreierkoset ist die Summe, weil τ_{p,t} in Y_pure liegt);
   - Schlüssel (Z mod Q, ξ, f(E));
   - vollständige Aufzählung der Schlüsselräume der Dimension ≤ u.

   Das Überspringen von n ∉ im Lᵀ ist harmlos. Ergebnis: 62 → 0 bei (24,0,1), 62 → 1 bei (23,1,0), 62 → 0 bei u = 3 linear. (Code durchgesehen; Prüfer nachgerechnet)
5. **Simultaner Fano-Label-Lift für (23,1,0).** Die lokale Quotientenbildung ist eine Relaxation: Volle reine Pfadräume und kanonische Dreierpfade an den anderen Punkten werden herausgeteilt. Ein Ausschluss bleibt damit gültig.
   - Die Dreierverschiebungen (α,0,γ), (0,β,γ) mit t′ = t + α + β + γ folgen aus der Dreierformel. Ich habe sie hergeleitet: Zwei Dreier mit demselben Koset unterscheiden sich am Punkt um reine Produkte.
   - Der Rang 20 = l + 2 folgt aus (4) mit Schlüsselrang zwei.
   - Die Summe der Paarpreise muss genau 23 = P sein.
   - Der Schnitt des Labelraums I mit den gewählten Räumen muss null sein. Grund: Die einzige Relation der Fano-Quadriken ist die Summe aller sieben, sonst wären die 24 τ-Richtungen abhängig.

   In `simul.cpp` habe ich durchgesehen:
   - den F₄-Auswertungsfilter (übernommene Eingangsgröße: dim S(ω)|_Y = 27 − u);
   - die konservative Durchlassung von Schlüsselräumen der Dimension < 2 (kommt nicht vor);
   - dass die Referenzwahl alle drei Schlüsselpaare (1,2), (1,3), (2,3) durchläuft (nötig, weil nur zwei Schlüssel als Kandidaten belegt sein müssen);
   - die Dominanz (gleicher Preis, größere Maske, kleinerer Schnitt);
   - die Endbedingung Preis 23 und Schnitt {0}.

   Ergebnis: sechs Kombinationen am Punkt 6 mit je 314 Kandidaten, Schnittfolge 4, 17, 72, 12, 0. (hergeleitet; Code durchgesehen; Prüfer nachgerechnet)
6. **Redaktionell:** UZ §1.3 nennt die Graphpaare „reinfarbig“. Ein Graphpaar verbindet zwei verschiedene Farben κ. Gemeint ist, dass sein Pfad einkanalig ist und eine reine τ-Richtung liefert.

## 3. Prüfpunkt 3: UZ §6

**Urteil: trägt** (hergeleitet; eigenes Register nachgerechnet).

1. **Modell.** Mit K₁ = P₁ k ist der Fehler jeder Ω-Stelle k_t p_G(z). Das Kreuzprodukt mit ℓ_t verlangt k_t ∥ N_t, also k_t = χ_t N_t mit binärem χ_t. Damit ist χ_t ein Skalar je Stelle, gemeinsam für alle sechs G. G ρ_t liegt im Bild von A_t. Die Lösungen von det(z, M z) = p sind bis auf Skalare λ I eindeutig, und M(p) = [[b, c′], [a, 0]] ist ein Schnitt. Das ergibt G_j B_tᵀ J₂ = A_t (λ_{t,j} I + χ_t M(p_j)). (hergeleitet)
2. **Spezialfarbe.** H(ω) = {G ∈ V ⊗ F₄ : p_G(ω) = 0}. Das folgt aus der Dimension, wie in Prüfpunkt 1. Eine Zeilenrelation von H(ω) ist eine Kombination Σ c_k t_k, deren Zeilen in jeder äußeren Komponente in H(ω) liegen. Das heißt: Die Kontraktion der beweglichen Spalten mit (p_j(ω))_j verschwindet. Genau so testen `quad.cpp` und mein `quadreg.cpp`. Eindeutigkeit bedeutet Rang drei der 4 × 3-Matrix, und die Relation muss Rang drei haben. (hergeleitet)
3. **Y rein im quadratischen Zweig.** W_G,Y = k_Y p_G mit k_Y = 0 (DE §1.2 bei u = 3, siehe Prüfpunkt 6). Also darf der Test Y′ = Y_pure verwenden. (hergeleitet)
4. **Produktraumtest.** S = Y_pure + Spann aller zulässigen Ω-Produkte, mit λ ∈ F₂⁶ und gemeinsamem χ ∈ {0, 1}. Notwendig sind: Alle 42 Zielrichtungen liegen in S, und mindestens ein zulässiges Produkt hat χ = 1. Gäbe es keins, wäre k = 0. Beides ist monoton in der Kandidatenmenge, der Test also eine notwendige Bedingung. (hergeleitet)
5. **Tafelerzeugung.** Dot hat search3/search4 nur mit eigenem Code (`quad.cpp`, `independent.cpp` auf denselben Fällen) geprüft. Ich habe die Erzeugung mit `quadreg.cpp` neu gebaut:
   - alle Q;
   - Preisfilter Σ_p max(2, rk Q(p)) ≤ 18, hergeleitet aus B* = 36 − Σ rk T(p) + rk Spann ≥ 24 und rk Spann ≤ 6;
   - eigene Bahnen unter GL₃ × GL_t;
   - Tiefensuche über die Konstantspalten modulo Q_col;
   - F₄-Test je Basis der beweglichen Formen;
   - Produktraumtest.

   Das Ergebnis stimmt in allen vergleichbaren Zahlen mit Dot überein (§7.4). Kein Fall besteht, auch nicht ohne F₄-Filter. Der größte erreichte Wert dim(S ∩ Zielraum) ist 38 von 42 bei c = 4 und 41 von 42 bei c = 3. (nachgerechnet)
6. **Kontrolle der Konvention.** Vertauscht man in M(p) die Rollen von z₀² und z₁², ergibt sich dieselbe Zählung (§7.4). Die Zuordnung der Slots ist damit für das Ergebnis unerheblich. (nachgerechnet)

## 4. Prüfpunkt 4: DE §§1–2

**Urteil: trägt** (hergeleitet; GP §3.4 übernommen).

1. **K₁ ohne C_Y = S_Y.** Die Herleitung in Prüfpunkt 1 benutzt C_Y = S_Y nirgends. Benutzt werden nur ℓ_t = κ_t p_t auf Y, die Teilerfremdheit von κ_t und v × z und b₀ f_Y ∈ S_Y. DE §1.1 gilt also wörtlich. (hergeleitet)
2. **(Y1).** Der Anschluss an GP §3.4:
   - Wegen C = S P₁ = HP₃ ist C_Y der Spaltenraum der gewichteten Pfadmatrix; auf Y sind die Zeilen proportional zu p_t ⊗ s(t). Damit dim M = dim C_Y = 28 − u.
   - Der Raum K der Pfadfunktionale hat Dimension 27 = Rang der Pfade, also dim U = dim S_Y = dim V_Y = 27 − u.
   - dim M − dim U = 1 < 3 erzwingt Δ = 0, damit W = M und Σ_p dim Z_p = 28 − u.
   - Der Kern von ⊕ Z_p → V_Y hat Dimension eins.

   (hergeleitet aus übernommenem GP §3.4)
3. **(Y2).** Die Arithmetik stimmt: P + C₃ = 23, C₃ + S₁ = 5 − u. GP §4 ist punktweise formuliert und gilt daher auch ohne die globale Gleichheit. (hergeleitet; GP §4 übernommen)
4. **(Y3).** Aus der Relation folgt Σ_p (p ⊗ p) λ_{p,G}(v) = 0 für jedes G. Die einzige Relation der sieben Fano-Quadriken ist die Summe, also sind alle λ_{p,G}(v) gleich. Fehlt ein Punkt, sind alle λ null. Wegen der Injektivität der generischen H-Auswertung (k_H = 14) verschwinden dann alle x_p. Mehr als diese Injektivität braucht der Schluss nicht. (hergeleitet)
5. **Paare rein ohne C_Y = S_Y.** Für ein Graphpaar liegt die τ-Richtung in zwei Rang-eins-Produkten mit derselben Linksmatrix. Daher sind ihre rechten Zeilen proportional zu einem y ∈ W_p*. Das braucht C_Y = S_Y nicht. Daraus folgt B* ≥ 23. (hergeleitet)

## 5. Prüfpunkt 5: DE §§3–4

**Urteil: trägt** (hergeleitet; nachgerechnet).

1. **Y-Zielkerntest.**
   - Der τ-Kern des wirklichen Y-Produktraums hat Dimension |Y| − dim V_Y = 24. Er liegt in Y_all ∩ τ(E). Ist dieser Schnitt in einem Modell genau 24-dimensional, so ist er gleich dem Kern.
   - Y_pure ∩ τ(E) = τ(B*) gilt wegen der Tensorstruktur: Ein reines Produkt am Punkt p hat rechte Zeilen in W_p*.
   - Beide Seiten 24 (`full-output.cpp` prüft das mit einer Assertion) ergeben die Gleichheit Y_all ∩ τ(E) = τ(B*), also B* ⊇ Kern, also B* ≥ 24 in diesem Modell.

   (hergeleitet)
2. **Nachrechnung.** Mein `linreg.cpp` baut das Register mit eigener Aufzählung, eigenem Brent-Test und eigenem Zielkerntest nach.
   - Mit Schranke 23 auf Dots sieben Vertretern: dieselben Zahlen wie Dot, 1495 Tafeln, 564 nach dem Brent-Test, 62 nach dem Zielkerntest. Dots beide Listen sind genau meine.
   - Nach dem Brent-Test hat der Zielkern Dimension 23 (502 Tafeln) oder 24 (62 Tafeln). Bei den 62 ist B* = 24; das prüft eine Assertion.
   - Die 62 sind genau die Endtafeln der Schranke 24 auf diesen Vertretern. Mit Schranke 24 über alle 651 Q sind es 1638 Schlüssel in vier Bahnen (§7.2).

   (nachgerechnet)
3. **(O18).** Mit a_t = s(P_t mod Y′) und d_t = n_t − M a_t gilt wie in (4): Jede Zeile von C_Ω gibt eine Kombination mit Schlüsselanteil null und a-Anteil gleich einer Zeile der vollen 18 × 18-Ausgabematrix. Diese hat Rang 18. Lᵀ verschwindet auf ker τ_Q; `full-output.cpp` prüft das mit einer Assertion, mein `o18.cpp` ebenso. Ich habe den Code von `full-output.cpp` durchgesehen: Elimination, s, r, M, Schlüssellayout (r: 216 Bit, ξ: 216–220, Fehler: 221–226, d: 227–244). (hergeleitet; Code durchgesehen)
4. **Eigene Nachrechnung für u = 3.** `o18.cpp` rechnet (O18) mit Y′ = Y_pure auf allen 1638 Tafeln der Schranke 24, mit eigener Kodierung des Schlüssels.
   - Keine Tafel besteht. Der beste Wert rank(a, z) − rank(z) über alle Schlüsselräume der Dimension ≤ 3 ist 14, 15 oder 16.
   - Schon ohne jede Schlüsselbedingung decken die Ω-Produkte zusammen mit Y_pure nur 15 oder 16 der 18 Zielrichtungen modulo Y_pure ab (Lauf `o18 0`).
   - Für u = 3 im linearen Zweig genügt also schon der Produktraumtest mit reinem Y. Das betrifft (2,1,3) und (1,2,3).

   (nachgerechnet)

## 6. Prüfpunkt 6: DE §§5–7

**Urteil: trägt** (hergeleitet; Code durchgesehen; nachgerechnet).

1. **(P18).** Am Punkt p projiziert man in den Quotienten nach allen anderen vollen Y-Punktspannen. Wegen (Y3) verliert der wirkliche Z_p dort mindestens eine Dimension. Daher dim span{(v_{p,t}, z_t)} ≤ h_p − 1 + u. h_p ≥ 1 folgt ebenfalls aus (Y3). Der Preis c_p = max(1, dim S_p − u + 1) und Pbudget (Σ c_p ≤ 28 − u, 23 + Σ max(0, c_p − dim L_p) ≤ 28 − u) folgen aus Σ h_p = 28 − u, Σ k_p = 23 und k_p ≤ dim L_p. (hergeleitet)
2. **Vollständigkeit von §5.2.** In `simcost.cpp` habe ich durchgesehen:
   - Die Zwangsschlüssel sind gültig, weil (O18) monoton ist.
   - Die Breitensuche über Teilräume, die den Zwangsspann enthalten, liefert die minimale Dimension.
   - Die Obergrenze cap = min(dim L_p + 4, 28 − u − Untergrenze + cost_p + u − 1) ist aus Pbudget gerechtfertigt.
   - Je Maske wird der kleinste Preis behalten. Das genügt, weil ein Zustand nur über Preis und Maske weiterwirkt.

   (hergeleitet; Code durchgesehen)
3. **Maskenkopplung.** Die wirkliche Ω-Menge liegt in jeder der sieben lokalen Masken, also im Schnitt.
   - Der Schnitt muss (O18) weiter erfüllen.
   - Abbruch mit den Mindestkosten der offenen Punkte ist zulässig.
   - Die Dominanz (gleiche Maske, nicht kleinere Gesamt- und Überkosten) ist korrekt.
   - Ein leerer Endstand schließt aus.

   Referenzwerte: 8226 mit u = 1 MIN 28, mit u = 2 MIN 21 → 0; 8224 mit MIN 31 / 24 → 0; 16544 mit u = 1 96, 451, 706, 0 und mit u = 2 167, 6564, 163539, 966802, 362112, 72, 0; 65699 mit u = 2 dreimal MIN 34. (hergeleitet; Prüfer nachgerechnet)
4. **Reduktion auf vier Vertreter.** Der Test ist unter GL₃ × GL₂ invariant definiert (alle Schlüssel, alle Teilräume). Die 62 Tafeln liegen in vier Bahnen mit 48, 12, 1 und 1 Tafeln auf den Vertreter-Q. Die Bahngrößen 1008, 252, 252, 126 habe ich mit eigener Wirkung nachgerechnet.

   Zur Kontrolle habe ich Dots `simcost.cpp` auf anderen Bahnvertretern laufen lassen: jeweils dem größten statt dem kleinsten Schlüssel, (211, 1024, 65731, 8288) und (8336, 9218, 65666, 16480). Die Mindestkosten und Schnittfolgen sind dieselben, die POINT-Zahlen nur permutiert, die Zusammenfassung wieder „4 0 0 0“. (hergeleitet; nachgerechnet)
5. **(1,2,3): Y rein.** Bei u = 3 ist ℓ₀ = D − u = 0, also ℒ = U, und die Y-Komponenten der Auswertung T(v) verschwinden. Mit T_t = κ_t k′_t auf Y verschwinden beide Koeffizienten.
   - Linear: W_G₀,Y = W_G₁,Y = 0. Quadratisch: W_G,Y = k_Y p_G = 0.
   - Daraus folgt G ρ_t ∥ p_t für alle G ∈ V, also liegen alle Y-Produkte in Y_pure.
   - Dann liegt der ganze 24-dimensionale Y-Zielkern in τ(B*), also B* ≥ 24.
   - UZ §6 gilt danach unverändert; der eigene Nachbau (Prüfpunkt 3) deckt das ab.

   (hergeleitet)

## 7. Prüfer und eigene Rechnungen

### 7.1 Prüfer der Berichte (nachgerechnet)
- UZ: `sh run.sh`, Rückgabe 0, „Referenzvergleich: identisch“, 59 s.
- DE: `sh run.sh`, Rückgabe 0, „Referenzvergleich identisch, beide Restlisten leer.“, 178 s.

### 7.2 Lineares Register (`linreg.cpp`, nachgerechnet)
- Alle 651 vierdimensionalen Q ⊂ F₂^(3×2); 630 davon haben eine eindeutige F₄-Relationsgerade bei (1, ω).
- **Schranke 24:**
  - 136 317 684 Suchknoten; 6615 Tafeln mit B* ≥ 24 (24: 6594, 26: 21) und Relation vom Rang drei.
  - Brent-Test mit allen Y-Produkten: 1638. Zielkern 24 bei allen 1638.
  - Auf Dots sieben Vertretern: 129/60, 0/0, 0/0, 13/1, 9/1, 0/0, 0/0, zusammen 151 Tafeln und 62 nach dem Brent-Test, 62 nach dem Zielkerntest.
  - Beide Mengen sind unter GL₃ × GL₂ abgeschlossen, mit vier Bahnen der Größen 126, 252, 252, 1008.
  - Dots Listen `product-rest.txt` (UZ) und `full-output-rest.txt` (DE) sind genau meine Mengen, eingeschränkt auf die Vertreter.
- **Schranke 23, nur die sieben Vertreter-Q:**
  - 4 063 900 Suchknoten. 1495 Tafeln (B* 23: 1344, 24: 150, 26: 1), je Vertreter 1095, 0, 14, 197, 164, 0, 25.
  - Brent-Test: 564 (460, 0, 0, 53, 47, 0, 4). Zielkern nach Brent: 23 bei 502, 24 bei 62.
  - Endtafeln: 62, gleich den Endtafeln der Schranke 24 auf diesen Q.
  - Dots `product-rest.txt` (DE, 564) und `full-output-rest.txt` (62) sind genau meine Mengen.
  - Ein Lauf der Schranke 23 über alle Q war nach elf Minuten noch nicht fertig. Ich habe ihn abgebrochen, um den Rechenblock einzuhalten; er wird für das Urteil nicht gebraucht.

### 7.3 Ausgabelift für u = 3 (`o18.cpp`, nachgerechnet)
- Alle 1638 Tafeln, Y′ = Y_pure, voller Schlüssel (r, d, ξ, E): 0 bestehen. Bester Wert 14 (252 Tafeln), 15 (1260), 16 (126). Normalenrang l = 17 (1260) oder 18 (378).
- Nur r als Schlüssel (`o18 0`): dieselben Werte. Ohne Schlüsselbeschränkung 15 (1260) oder 16 (378), stets < 18.
- Auf Dots 62 Tafeln: 0 bestehen, Bestwerte 14: 1, 15: 60, 16: 1.

### 7.4 Quadratisches Register (`quadreg.cpp`, nachgerechnet)

| | c = 4 (t = 2) | c = 3 (t = 3) | Dot |
|---|---:|---:|---|
| Q-Räume / Preis ≤ 18 | 651 / 651 | 3 309 747 / 1 720 243 | q3: 3 309 747 / 1 720 243 |
| Bahnen unter GL₃ × GL_t | 7 | 145 | 7 bzw. 145 |
| Tafeln (Ränge ≥ 2, B* ≥ 24) | 213 | 294 | – |
| davon mit F₄-zulässiger Basis | 151 | 227 | Modelle 151 bzw. 227 |
| Basen der beweglichen Formen | 24 | 168 | 24 bzw. 168 |
| Fälle mit F₄-Bedingung | 2028 | 28 512 | 2028 bzw. 28 512 |
| davon aktiv (ein χ = 1) | 1026 | 18 528 | 1026 bzw. 18 528 |
| Produktraumtest bestanden, F₄-Fälle | 0 | 0 | 0 bzw. 0 |
| Produktraumtest bestanden, alle Fälle | 0 | 0 | – |
| größtes dim(S ∩ Zielraum), aktiv | 38 | 41 | – |

Dots Spalte „TARGET“ zählt Zielbasisvektoren in S. Diese Zahl hängt von der gewählten X-Basis ab und ist mit meiner nicht vergleichbar. Ich zähle die basisunabhängige Größe dim(S ∩ Zielraum); vergleichbar ist nur der Wert 42. Die Kontrolle mit vertauschten Rollen von z₀² und z₁² (`quadreg 2 1`) ergibt dieselben Zahlen.

### 7.5 Bahnvertreter der Punktkopplung (nachgerechnet)
Dots `orbits.py` mit `max` statt `min` gibt die Vertreter (211, 1024, 65731, 8288), (8336, 9218, 65666, 16480), (147, 1088, 65699, 131072), (81, 1024, 8226, 131072). Dots `simcost.cpp` darauf: summary 4 0 0 0, leere Restliste, 134 s. Die Schnittfolgen sind dieselben wie in DE `ref.txt`: 3, 13, 11, 1, 1, 0 für die Bahn der Größe 1008; 96, 451, 706, 0 und 167, 6564, 163539, 966802, 362112, 72, 0 für die Bahn der Größe 252 mit zwölf Tafeln.

## 8. Korrekturen

| Nr. | Stelle | Art | Inhalt |
|---|---|---|---|
| K1 | UZ §3.2 | Begründung | „Wenn u = 2, darf E_Y nicht null sein; sonst läge T in P₁ K₀“ ist so nicht richtig: T mit T_Y = 0 liegt nicht automatisch in P₁ K₀. Richtig ist: Aus T_Y = 0 folgt T(v)_Y = 0, also liegt T(v) in Syz(U). Wegen j(U) = 0 bei u = 2 ist T(v) = 0. Also liegt T im Auswertungskern (v × z)(K₀ ⊗ F) = 0, im Widerspruch zu T ≠ 0. |

K1 ändert kein Ergebnis. Kein Tupel wird wieder offen.

Redaktionell ohne mathematisches Gewicht: „reinfarbige Graphpaare“ in UZ §1.3 (siehe §2.6).

# Teil 2: Was sich ergibt (vermutet)

1. **Reines Y ist der billigste Hebel, und bei (2,2,4) ist Y vermutlich rein (vermutet).**
   - Bei u = 3 fällt der lineare Zweig schon am Produktraumtest mit Y_pure, mit zwei bis drei Zielrichtungen Abstand (§7.3). Der quadratische fällt am selben Test.
   - Der Schluss von DE §1.2 braucht nur ℓ₀ = D − u = 0. Bei (2,2,4) ist D = 4 = u, also ℒ = U. Ich erwarte, dass Y dort ebenso rein ist, falls K₁ dort analog definiert und durch j(ℒ) + j(U) beschränkt werden kann.
   - Dann wäre der universelle Produktraumtest mit Y_pure das erste Werkzeug für (2,2,4), vor jedem Schlüssel- oder Kostenlift. Die Normalenzahl 19 statt 18 spielt dafür keine Rolle; es kommt nur auf die 42 Zielrichtungen an.
2. **Für (2,2,1)–(2,2,3) trägt die (2,1)-Seite der Y-Bilanz, aber das Register muss neu werden (vermutet).**
   - d_Ω = 2 gibt C_Y = S_Y und damit die Blockbilanz und die reine Hülle Σ_p p ⊗ W_p* wie in UZ §1.3. Der Y-Zielkerntest (DE §3) und der Fano-Label-Lift (UZ §5) sollten deshalb übertragbar sein.
   - Neu sind c ≤ 2 und ein beweglicher Teil mit mindestens drei, eher vier Richtungen. Q lebt dann in F₂^(3×4). Eine flache Aufzählung wie hier für c = 3 (3,3 · 10⁶ Räume) wird dort zu groß (etwa 1,4 · 10¹⁰ vierdimensionale Räume).
   - Ich erwarte, dass die Bahnzerlegung unter GL₃ × GL_t zusammen mit dem Punktpreisfilter Σ_p max(2, rk Q(p)) ≤ 18 als erzeugende Aufzählung (Bahn für Bahn, nicht Raum für Raum) das Register in Reichweite hält.
3. **Die Kopplung über eine quer liegende Relation lohnt sich dort, wo die Y-Bilanz eine Einheit verliert (vermutet).** (Y3) und (P18) wirken in DE, weil Σ dim Z_p = dim V_Y + 1 ist. Bei (2,2,u) ist mit C_Y = S_Y zunächst keine solche Einheit zu erwarten. Der Punktkostentest wäre dort nur nötig, wenn Produktraumtest und Ausgabelift nicht reichen. In dieser Reihenfolge würde ich die Werkzeuge einsetzen:
   1. K₁ und c für D = 4 neu bestimmen;
   2. Produktraumtest mit reinem Y, wo u = D;
   3. Ausgabelift mit 19 Zeilen;
   4. erst dann Punktkopplung.

# Anhang

## A. Programme und Rechenblöcke

Ordner `erkundung/char2-allgemein/opus-gegenlesung-14-8-zwei/`, eigener Code:
- `gf2.h`: F₂- und F₄-Hilfen (Vektoren, Stufenform, Kern, Rang, Kreuzprodukt).
- `model.h`: ein linearer oder quadratischer Sechserraum aus vier Tafelzeilen. Es enthält X, die zulässigen Rechtsräume des linearen Modells, Produkte, Ziele, Pfade und B* direkt.
- `linreg.cpp`: lineares Register für Schranke 24 oder 23. Es durchläuft alle 651 Q mit Tiefensuche über die Konstantspalten und rechnet F₄-Relation, B* (Formel gegen direkte Rechnung mit Assertion), Brent-Test, Zielkerntest, Bahnen unter GL₃ × GL₂ und den Abgleich mit Dots Listen. Es schreibt `lin-final-<Schranke>.txt`. Mit negativer Schranke (`linreg -23`) rechnet es nur auf den sieben Vertreter-Q und ohne Bahnschritt.
- `o18.cpp`: Ausgabelift (O18) für u = 3 mit Y′ = Y_pure. ξ aus den Minoren, Rohfehler und Normalen werden mit Assertionen geprüft. Der optionale Parameter wählt die Schlüsselteile (Diagnose).
- `quadreg.cpp`: quadratisches Register für t = 2 oder 3: alle Q, Preisfilter, Bahnen, Tiefensuche, F₄-Test je Basis, Produktraumtest mit gemeinsamem χ.
- `run.sh`: erzeugt Dots Vergleichslisten mit dessen `search.py`, `check.cpp`, `full-output.cpp`, `q3.cpp` in einem temporären Verzeichnis und lässt dann alle eigenen Programme laufen. Die Ausgabe geht nach `ausgabe.txt`.
- `ausgabe.txt`: Ausgabe von `run.sh`.

Rechenblöcke, je unter 30 Minuten:
1. Die beiden Prüfer der Berichte: UZ 59 s, DE 178 s.
2. `linreg 24` (3 min 47 s).
3. `linreg 24` erneut mit Dateiausgabe, `o18` auf allen Tafeln, `quadreg 2` und `quadreg 3`, Dots `simcost` auf den anderen Vertretern, `linreg 23` auf den Vertretern; teils parallel. Der Lauf `linreg 23` über alle Q wurde in diesem Block abgebrochen (§7.2).
4. Der vollständige Lauf von `run.sh` für `ausgabe.txt` (7 min 56 s).

## B. Gelesen

- `CLAUDE.md`, die Auftragsdatei; UZ und DE ganz; T16 ganz.
- D §§3–5; B §§2.1–2.3; GP §§1–4.
- Programme: aus UZ `linear/search.py`, `check.cpp`, `joint2.cpp`, `simul.cpp`, `quad/q3.cpp`, `search3.py`, `search4.py`, `quad.cpp`; aus DE `linear/full-output.cpp`, `simcost.cpp`, `orbits.py`, `quad/independent.cpp`. Die übrigen Dateien der DE-Ordner habe ich mit denen aus UZ verglichen. `linear/search.py` unterscheidet sich nur in der Schranke 23 statt 24; `check.cpp` und alle Dateien unter `quad/` außer `independent.cpp` sind gleich.
- `versuche/`: die Liste, und `V-M1415-moonshot-restprofile.md` auf 14.8 durchsucht; nichts betrifft die Ansätze hier.

## C. Verbrauch und Offenlegung

- Vier Rechenblöcke. Keine Subagenten, keine Fremdmodelle, kein Lean-Lauf.
- Aus dem Projektgedächtnis wurde mir nichts eingeblendet.
