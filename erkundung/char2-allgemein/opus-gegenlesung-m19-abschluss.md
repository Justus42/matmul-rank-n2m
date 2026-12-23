Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: R_F₂(⟨3,2,19⟩) = 94 über Kopplungspreis und Quadrikbildraum

- **Autor:** Claude Code (Opus).
- **Auftrag:** `erkundung/char2-allgemein/auftrag-opus-gegenlesung-m19-abschluss.md`, Auftragsnummer `opus-gegenlesung-m19-abschluss`.
- **Lesestand:** Der erste Commit auf `main` mit dem Auftrag ist `757b4739a71808ab77b522b30073cd74039dd195`. Gearbeitet habe ich an `640be3b` (Merge von #1980). `git diff 757b473 640be3b` ist leer.
- **Gegenstand:** `chatgpt-m19-f2-kopplungspreis-abschluss.md` (Dot) mit dem Ordner `chatgpt-m19-f2-kopplungspreis-abschluss/` (`image.cpp`, `profiles.py`, `run.sh`), dazu `begleitchat-lauf-m19-kopplungspreis-abschluss.txt`.
- **Programme und Ausgaben:** `opus-gegenlesung-m19-abschluss/`.
  - `check.rs` ist mein Nachbau des endlichen Tests, in Rust, ohne Dots Code.
  - `profile_budget.py` ist die Profilarithmetik aus den einzelnen Budgetungleichungen.
  - `fenster.py` gehört zu Teil 2.
  - `compare.py` vergleicht Dots Tafel mit meiner.
  - `run.sh` rechnet alles neu, auch Dots Programme, und vergleicht mit den abgelegten `ausgabe-*.txt`. Laufzeit etwa 40 s auf vier Kernen.
- **Verbrauch:** drei Rechenblöcke, jeder unter fünf Minuten. Keine Subagenten, keine Fremdmodell-Anfragen, kein Lean-Lauf.
- **Gelesen:**
  - `CLAUDE.md`, der Auftrag, die Liste unter `versuche/`. Einschlägig ist dort nichts; `V-M17-kopplungszaehlung.md` betrifft eine andere Kopplung.
  - Der Gegenstand vollständig, Dots Programme vollständig.
  - `chatgpt-m19-f2.md` ganz, `chatgpt-m19-zwei-profile.md` ganz, `chatgpt-f2-kopplungspreis-44-9.md` §§1, 4, 5 und `opus-gegenlesung-kopplungspreis.md` ganz.
  - `moonshots/3213-fanokern/chatgpt-3213-modulprofil-13-5-ausschluss.md` ganz, `moonshots/3213-fanokern/opus-gegenlesung-binaerer-abstieg.md` ganz.
  - Für die Obergrenze: `lean/MatMulRank/ChallengePappus.lean`, Kopf und `upper_floor16`, sowie die Zeile B-043 in `pruefvermerke/README.md`. Für Teil 2: die F₂-Zeilen in `erkundung/stand.yml`.
- **Kennzeichnung:**
  - *hergeleitet*: von mir hergeleitet oder Schritt für Schritt nachvollzogen;
  - *nachgerechnet*: von meinen Programmen gerechnet;
  - *übernommen*: aus der genannten Quelle gelesen, nicht neu bewiesen;
  - *vermutet*.
  - „Trägt“ heißt: Ich habe keinen Fehler gefunden. Das ist kein Status.

# Teil 1: Urteil

## 0. Urteil je Prüfpunkt

| Prüfpunkt | Urteil | Kern |
|---|---|---|
| **1.** §1, Reduktion auf (2,0,0,0,3,6) | **trägt** | Aus d > 0 ⇒ m ≥ 9k + 2 und d = 0 ⇒ 2m ≥ 19k + 7g + 6e folgt bei r ≤ 93 genau das eine Profil. Ich habe das auch aus den einzelnen Budgetungleichungen des Kopplungspreises nachgerechnet, nicht nur aus den zwei Zusammenfassungen. |
| **2.** §2.1, Dimensionsanschluss bei n = 6 | **trägt** | Kubischer Kern der Dimension 3, Unabhängigkeit der Kreuzkubiken, \|Ω\| = 21 und direkte Punktkerne sind nachvollzogen. Die Kreuzkubik-Bedingung (gemischter Rang drei) trägt das Ergebnis gar nicht: Ohne sie bleibt das Maximum ebenfalls 20. |
| **3.** §2.2, Übertrag des binären Abstiegs | **trägt** | Kein Schritt hängt an n = 4. Die Punktkernbedingung in der Form mit binären simultanen Kernen K_P ergibt genau die Mengen W_P und W₀, die der Bildraumtest benutzt. |
| **4.** §3, Bildreduktion und Aufzählung | **trägt** | Rang = Bildrang + 3(6 − j) ist hergeleitet und in allen 12.768.084 Fällen des vollen Modells nachgerechnet. Die Aufzählung ist vollständig; ich habe sie mit einem anderen Verfahren nachgebaut und dieselben 1.372.947 Bildräume gefunden. |
| **5.** §4, Test und unabhängiger Nachbau | **trägt mit Korrektur (formal)** | Dots Programme laufen und geben genau die Tafel aus §4. `run.sh` scheitert aber im Repo, weil `image.out` und `profiles.out` fehlen. Mein Nachbau bestätigt alle Zahlen und Histogramme. Ein zweiter Lauf ohne Bildreduktion, über das volle Sechsermodell, gibt ebenfalls höchstens Rang 20. |
| **Gesamturteil** | **trägt** | Unter den übernommenen Eingängen (Kopplungspreis mit (K+), Null-Defekt-Satz, Rahmenlemmata aus m19 §1, binärer Abstieg aus 13.5) gilt R_F₂(⟨3,2,19⟩) ≥ 94. Zusammen mit B-043 `upper_floor16`, geprüft und über jedem Körper, folgt R_F₂(⟨3,2,19⟩) = 94. Exakte Ränge kleinerer Breite werden nicht benutzt. |

## 1. Einzelbefunde

### 1.1 Prüfpunkt 1: Reduktion auf das straffe Profil (trägt)

**Übernommen** (`chatgpt-f2-kopplungspreis-44-9.md` §§1, 4, 5, gegengelesen in #1977):
- n = 3k + g + d + e, h* = m − 8k − 2g − 3d − 3e (mit s = 0), dim S = 2m − k − g;
- q ≤ g + d, 0 ≤ dΩ ≤ d, u_S + ν ≤ d + q, ρ_H ≤ u_S, ρ_H ≥ 3n − m;
- (K+): bei g = 0 und ρ_H > 0 gilt ρ_H < dΩ + q;
- der Null-Defekt-Satz: bei d = 0 gilt 6n ≤ dim S.

**Hergeleitet.** Die beiden Zusammenfassungen folgen daraus so:
- d > 0, g = 0, ρ_H > 0: 3n − m ≤ ρ_H ≤ 2d − 1, also m ≥ 9k + d + 3e + 1 ≥ 9k + 2.
- d > 0, ρ_H = 0: m ≥ 3n ≥ 9k + 3.
- d > 0, g > 0: (K) gibt m ≥ 9k + 3.
- d = 0: 6(3k + g + e) ≤ 2m − k − g, also 2m ≥ 19k + 7g + 6e.

Bei m = 19 und r ≤ 93 ist k ≥ 2. Der Fall d > 0 verlangt 19 ≥ 20, der Fall d = 0 verlangt 38 ≥ 38 + 7g + 6e und damit k = 2 und g = e = 0. Daraus folgen n = 6, h* = 3 und dim S = 36.

**Nachgerechnet** (`profile_budget.py`). Das Programm benutzt nicht Dots zwei Zusammenfassungen. Es zählt alle Werte von (r, g, d, e, q, dΩ, u_S, ρ_H) mit den Einzelungleichungen oben aus. Bei r ≤ 93 bleibt genau (k, g, d, e, h*, n, dim S) = (2, 0, 0, 0, 3, 6, 36). Bei r = 94 (k = 1) bleiben 25 Profilzeilen, wie es sein muss. Dots `profiles.py` gibt dasselbe Profil.

**Anmerkung (hergeleitet).** Minimalität wird nicht gebraucht. Jedes binäre Verfahren mit r ≤ 93 fällt unter dieselbe Rechnung (vgl. #1977, 1.1). Dots Satz „an keiner Stelle R_F₂(⟨3,2,j⟩) = 5j für j < 19 benutzt“ trifft auf die von mir gelesenen Eingänge zu (übernommen für die Rahmenlemmata selbst).

### 1.2 Prüfpunkt 2: Dimensionsanschluss bei n = 6 (trägt)

**Hergeleitet aus übernommenen Eingängen.** Die Eingänge stammen aus m19 §1, `chatgpt-restprofile-9-11.md` §0 und der Tafel in `opus-gegenlesung-binaerer-abstieg.md`, Punkt 1. Dort steht, wo in Lean sie liegen.

1. **J = HP₁ ⊕ Fτ.**
   - HP₂ ⊆ S, und quadratic_budget_two gibt dim HP₂ ≥ 6n = 36 = dim S. Also HP₂ = S, und die formale Auswertung H ⊗ P₂ → S ist injektiv.
   - Ist eine formale lineare Relation L(a) = 0, so ist auch X₀L(a) = 0, also L = 0. Damit gilt dim HP₁ = 18.
   - dim J = m = 19, also J = HP₁ ⊕ Fτ.
   - Q_i mit Q_i(a) = a_iτ ist eindeutig, weil a_iτ ∈ P₁J = S.
2. **Kubischer Kern.**
   - C = SP₁ = HP₃ hat Dimension 3m + g + d = 57. Das ist übernommen.
   - dim (H ⊗ P₃) = 60, also hat der Kern Dimension 3.
   - Der Neun-Monom-Teil Σ_i X_i² L_i(X) wertet zu Σ a_i² L_i(a) aus, mit L_i(a) ∈ HP₁ ⊆ J. Lemma F (J ⊕ a₁²J ⊕ a₂²J direkt) und die injektive lineare Auswertung geben L_i = 0.
   - Also ist der X₀X₁X₂-Koeffizient auf dem Kern injektiv.
3. **Unabhängigkeit der Kreuzkubiken.** Dots Argument trägt.
   - Ein Bivektor ≠ 0 in drei Dimensionen ist zerlegbar, U ∧ V.
   - U, V sind teilerfremd, also gilt Q_U = UT und Q_V = VT.
   - Nach Auswertung ist U(a)(τ − T(a)) = 0.
   - Multiplikation mit U(a) ist auf J injektiv: Aus U(a)f = 0 folgt U(a)²f = Σ U_i² a_i² f = 0, und Lemma F gibt f = 0.
   - Also wäre τ ∈ HP₁, ein Widerspruch.
4. **|Ω| = 21.**
   - dim J³₀ = 3m − dim S = 21.
   - Θ ist auf J³₀ injektiv mit Bild in F^Ω, also |Ω| ≥ 21.
   - Aus F^Ω ⊆ C und S ∩ F^Ω = 0 folgt |Ω| ≤ 57 − 36 = 21.
   - Damit gelten F^Ω = Θ(J³₀) und C|_Y = S|_Y (Dimension 36), und |Y| = 72.
5. **Direkte Punktkerne.**
   - Ist Σ_P h_P = 0 mit h_P ∈ H_P⁰, so ist das Tupel (h_P) komponentenweise im Paritätsraum. Es gibt also ein Φ ∈ H ⊗ P₂ mit Φ(P) = h_P.
   - An t ∈ Y_P ist a^bin(t) = μ_t P, also Φ(a)(t) = μ_t² h_P(t) = 0.
   - Damit liegt Φ(a) in S ∩ F^Ω = 0, und die Injektivität gibt Φ = 0.
   - Der Schluss braucht weder Σ dim H_P⁰ = 6 noch Binarität der H_P⁰. Dot behauptet beides nicht.

**Nachgerechnet** (`check.rs`, Abschnitt `[mixed]`). Für alle 2¹⁸ Vektorquadriken ist der X₀X₁X₂-Koeffizient des formalen Kubiks X × Q(X), durch Polynommultiplikation gerechnet, gleich Σ_P P × Q(P). Unter den zehn kubischen Monomen hat nur X₀X₁X₂ eine ungerade Fano-Auswertungssumme. Die Gauge-Quadriken X·ℓ haben formal X × Xℓ = 0.

**Befund zur Tragweite (nachgerechnet, Teil B).** Lässt man die Bedingung „gemischter Rang drei“ fort, so erreichen auch die übrigen 1.215.732 Multimengen höchstens Rang 20. Die Histogramme stehen in `ausgabe-check.txt`. Das Ergebnis hängt also nur an |Ω| = 21, an der Direktheit und an den Linien- und Parallelitätsbedingungen. Schritte 2 und 3 sind richtig, für den Ausschluss aber entbehrlich.

### 1.3 Prüfpunkt 3: Übertrag des binären Abstiegs (trägt)

**Hergeleitet.** Ich bin die Punkte 2 und 3 meiner früheren Gegenlesung (`opus-gegenlesung-binaerer-abstieg.md`) mit n = 6 erneut durchgegangen. Benutzt werden nur:
- beide Originalfaktoren binär (für ein F₂-Verfahren gegeben);
- d = 0 mit `zero_d_brentU`, `zero_d_brentQ` und ψ = 0, also π(h) = b₀h auf Ω;
- u = dim(S ∩ F^Ω) = 0;
- die injektive quadratische H-Auswertung mit S = HP₂;
- Θ injektiv auf J³₀.

Alle fünf gelten hier (1.2). Die Zahl n tritt nur als Dimension von 𝓜 und des Lösungsraums von (1) auf: 𝓜 ⊗ F ≅ H hat Dimension 6, (1) hat Dimension 19, die Eichungen haben Dimension 18. Der Quotient hat also schon über F₂ Dimension eins. Ein binärer Vertreter außerhalb der Eichung verliert nichts, weil danach nur τ ∉ HP₁ benutzt wird.

**Punktkernbedingung (hergeleitet).** Es sei K_P = {B ∈ 𝓜 : ρ_t(B) = 0 für alle t ∈ Y_P}.
- K_P ⊗ F ⊆ H_P⁰. Wegen 1.2, Schritt 5, summieren die K_P direkt; Unabhängigkeit binärer Vektoren ist über F₂ und über F dasselbe.
- Kreuzt man die Y-Zeile von (1) mit P, folgt Σ_ν ρ_t(B_ν)(X)·(P × Q_ν(P)) = 0 für t ∈ Y_P. Für jede Koordinate c heißt das: Σ_ν (P × Q_ν(P))_c B_ν ∈ K_P.
- In einer Basis angepasst an ⊕K_P ⊕ Komplement folgt:
  - Q_ν liegt in W_P, wenn ν zum Block K_P gehört;
  - Q_ν liegt in W₀, wenn ν zum Komplement gehört.
- Das ist genau die Form, die der Bildraumtest benutzt: Jede Koordinate liegt in einem W_P oder in W₀.
- Ist Y_P leer, so ist K_P = 𝓜. Die Direktheit erzwingt dann K_{P′} = 0 für alle P′ ≠ P. Auch das ist im Test enthalten (Bild in W_P, j ≤ 3).
- Eine Mindestzahl der Kerndimensionen wird nicht gebraucht. Die Aufzählung deckt Σ dim K_P = 0 bis 6 ab.

**Ω-Zeilen (hergeleitet aus der früheren Gegenlesung, Punkt 4).**
- An jeder Ω-Stelle liegt das binäre η_t im zulässigen Raum ihrer Fano-Geraden, wegen der ersten Zeile von (1).
- Die tatsächliche Zeile ist ein Nichtnullvielfaches von (N ⊗ η_t ; bℓ(a) + bil(Q^η)(b,a)).
- Die 18 Koszul-Syzygien (3n − s = 18) und die drei τ-Lifts spannen J³₀ auf. Θ ist injektiv, also wird Rang 21 verlangt.

### 1.4 Prüfpunkt 4: Bildreduktion und Vollständigkeit (trägt)

**Hergeleitet (Rangformel).** Wähle eine Basis von 𝓜, in der die letzten 6 − j Koordinaten Quadriken in der Eichung haben. Ihr kanonischer Vertreter ist dann 0, denn die Vertreterabbildung ist linear.
- Der Basiswechsel wirkt auf die ersten 18 Spalten invertierbar.
- Auf jeder Geraden ist der zulässige η-Raum das Produkt aus dem zulässigen Raum des Bildmodells und F₂^{6−j}.
- Die Zeilen (0, N ⊗ e_k ; 0) über alle sieben Normalen spannen die 3(6 − j) neuen Spalten auf. Sie sind spaltendisjunkt zum Bildmodell.
- Also gilt Rang = Bildrang + 3(6 − j).
- Der Rang hängt nicht von der Eichung ab: Ein Wechsel des Vertreters ändert φ um eine in N lineare Funktion, also um eine globale Spaltenoperation. Nachgerechnet: Für die drei Gauge-Quadriken ist φ auf allen Geraden linear in N.

**Hergeleitet (Vollständigkeit).** Nach 1.3 ist das Bild B = Σ_ν F₂Q_ν mit jedem Q_ν ∈ W_P oder W₀. Also gilt B = Σ_P (B ∩ W_P). Weiter ist ε: A/W₀ → ⊕_P P^⊥ ein Isomorphismus.
- **W₀ ⊄ B:** π(B) = ⊕_P π(B ∩ W_P), und B ∩ W₀ = 0. Daraus folgt B = ⊕_P U_P mit U_P ⊆ W_P und U_P ∩ W₀ = 0. In W_P (Dimension 3) gibt es 1, 6 und 4 solche Unterräume der Dimension 0, 1 und 2.
- **W₀ ⊆ B:** B = W₀ ⊕ (Urbild eines Unterraums von ⊕ P^⊥ mit lokalen Stücken). Je Punkt gibt es 1, 3 und 1 Wahlen.
- Gemischte Unterräume über mehrere Punkte gibt es nicht, weil die ε-Träger disjunkt sind.
- Dots 1-6-4 und 1-3-1 stimmen also. Die Anzahlen sind die Koeffizienten von (1 + 6x + 4x²)⁷ und x(1 + 3x + x²)⁷.

**Nachgerechnet** (`check.rs`, `[W]` und `[A]`).
- A hat 2¹⁵ Klassen. W₀ hat Dimension 1. Jedes W_P hat Dimension 3, und ε_P bildet W_P auf P^⊥ ab. ε: A → ⊕P^⊥ ist surjektiv mit Kern W₀. Die Vereinigung U der W_P hat 44 Klassen.
- Andere Aufzählung als Dot: Ich bilde alle Summen beliebiger Unterräume der sieben W_P (je 16, auch solche mit W₀) mit Dimension ≤ 6 und entdopple über die reduzierte Stufenform. Das sind 13.478.460 Kombinationen und 1.372.947 verschiedene Bildräume. Jede Zeile stimmt mit der Erzeugendenfunktion überein.

### 1.5 Prüfpunkt 5: Test und unabhängiger Nachbau (trägt mit Korrektur, formal)

**Nachgerechnet, Dots Lauf.** `image.cpp` (g++ -O3, C++17) gibt genau die Tafel aus §4 aus: 1.372.947 Bildräume, 1.325.212 mit gemischtem Rang drei, Maxima 8, 12, 16, 20 und 12, 16, 20. `profiles.py` gibt das Profil (2, 0, 0, 0, 3, 6, 36).

**Korrektur (formal).** `chatgpt-m19-f2-kopplungspreis-abschluss/run.sh` vergleicht mit `image.out` und `profiles.out`. Beide Dateien liegen nicht im Repo, also endet der Lauf mit `diff: image.out: No such file or directory` und Rückgabecode 2. Der Begleitchat hatte sie offenbar aus dem ZIP („All reference outputs match“). Abhilfe: beide Dateien ablegen. Ihr Inhalt ist `ausgabe-dot_image.txt` bzw. `ausgabe-dot_profiles.txt` in meinem Ordner. An der Mathematik ändert das nichts.

**Nachgerechnet, mein Nachbau** (`check.rs`, Rust, ohne Dots Code). Was anders ist als bei Dot:
- **Darstellung:** volle 18-Bit-Koeffizientenvektoren. Die Eichung X·ℓ wird über eine reduzierte Stufenform herausgeteilt, nicht durch Streichen von Monomen. Mein W₀-Vertreter ist ein anderer Bitvektor als Dots.
- **Zulässigkeit auf der Geraden:** alle vier Koeffizienten des formalen Kubiks (sa + tb) × Q(sa + tb) müssen verschwinden. ℓ wird nicht aus einer festen Koordinate abgelesen. Zulässigkeit und φ = bℓ(a) + bil(Q)(b,a) sind für alle sechs geordneten Basen jeder Geraden gleich (86.016 Paare geprüft). Dabei gelten Q(a) ∈ {0, a} und der st-Koeffizient aℓ(b) + bℓ(a).
- **Gemischter Koeffizient:** aus der Polynommultiplikation (1.2).
- **Teil A:** die Bildraumaufzählung aus 1.4 mit dem Bildmodell (alle 2^j − 1 Zeilen η auf allen Geraden). Ergebnis: in allen 13 Zeilen dieselben Anzahlen, dieselben Anzahlen mit gemischtem Rang drei und dieselben vollen Rang-Histogramme wie Dots Lauf (`compare.py`). Maximaler Sechserrang über die Formel: 20.
- **Teil B, ohne Bildreduktion:** alle Multimengen von sechs Klassen aus U, 13.983.816 Stück. Das ist das volle Sechsermodell mit 21 Spalten und allen 63 Zeilen η auf allen sieben Geraden. Die Reihenfolge der Koordinaten ist eine bloße Permutation von H.
  - Mit gemischtem Rang drei: 12.768.084 Fälle. Histogramm 15: 61.376, 16: 1.091.006, 17: 3.820.040, 18: 3.357.550, 19: 2.845.752, 20: 1.592.360.
  - In jedem dieser Fälle gilt Rang = Bildrang + 3(6 − j), mit dem Bildrang aus Teil A.
  - Ohne den Filter ist das Maximum ebenfalls 20.

Rang 21 kommt nirgends vor. Damit ist die endliche Aussage doppelt belegt: über die Bildreduktion und direkt.

**Gesamt (hergeleitet).** Die tatsächlichen 21 Ω-Zeilen liegen bis auf Skalare in der Zeilenmenge des Tests. Diese hat Rang ≤ 20 < 21, ein Widerspruch zur Injektivität von Θ. Mit 1.1 fällt jede Länge ≤ 93, und `upper_floor16` (B-043, geprüft, jeder Körper) gibt R ≤ 94.

**Worauf das Urteil steht (übernommen, nicht neu geprüft):**
- Kopplungspreis (K) und (K+) mit ihren Lean- und Prosa-Eingängen nach #1977, 1.5;
- der Null-Defekt-Satz 6n ≤ dim S (`six_n_le_S`, `paket-lemma-f`, Erkundung);
- Lemma F (`paket-lemma-f`);
- die Rahmenlemmata aus m19 §1: Θ injektiv, F^Ω ⊆ C, S ∩ L₀ = 0, beide Fehlerfreiheiten, dim C = 3m + g + d. Die Lean-Fundstellen stehen in `opus-gegenlesung-binaerer-abstieg.md`, Punkt 1.
- Für eine Lean-Fassung bleibt die dort genannte Präzisierung: Das Rahmenprädikat muss auch den rechten Faktor β binär festhalten.

# Teil 2: Was sich ergibt

Alle drei Punkte sind **vermutet**. Die Rechnungen, auf die sie sich stützen, sind nachgerechnet.

1. **Mit der heutigen binären Obergrenze gibt dieselbe Kette außer m = 19 keine neue Breite.**
   - Die Kette liefert einen exakten Rang, wenn ⌊(m − 2)/9⌋ ≤ u(m) gilt (d > 0 fällt) und höchstens die Stufe k = u(m) + 1 mit d = 0 übrig bleibt. Diese Stufe muss dann ein endlicher Test schließen. Mit u(m) = ⌊m/16⌋ aus `upper_floor16` gilt (`fenster.py`):
     - m ≤ 9: 5m folgt schon aus (B);
     - m = 16, 17, 18: 79, 84, 89 folgen allein aus (B), ohne Profiltest. Das wäre ein kürzerer Weg zu den bekannten Werten;
     - m = 10: Es bleibt k = 1, d = g = e = 0, n = 3, aber mit dim S − 6n = 1. Die Quadriklage ist dort nicht straff; das passt zu A₁₀, das anders erledigt ist;
     - m = 19: der einzige straffe Fall, dim S = 6n.
   - Für m ≥ 20 ist ⌊(m − 2)/9⌋ > ⌊m/16⌋. Hergeleitet: für m ≥ 26 aus (m − 11)/9 ≥ m/16, für 20 ≤ m ≤ 25 nachgezählt. Schon bei m = 20 bleiben der d = 1-Randtyp (g = e = 0, ρ_H = 1, h* = 1) und ein d = 0-Profil mit dim S − 6n = 2.
   - Weitere Breiten erreicht die Kette nur mit einer besseren binären Obergrenze oder einem Preis für den d > 0-Randtyp. Der straffe Fall 2m = 19k tritt sonst erst wieder bei m = 38, 57, … auf.
2. **Der Bildrang scheint der Schranke 4j − 4 zu folgen.**
   - Die Maxima des Bildmodells sind 8, 12, 16, 20 für j = 3, 4, 5, 6, mit und ohne W₀. Daraus folgt im Sechsermodell Rang ≤ j + 14 ≤ 20.
   - Dazu kommt: Die Kreuzkubik-Bedingung wird für den Ausschluss nicht gebraucht (1.2).
   - Ein Handbeweis von „Bildrang ≤ 4j − 4“ aus den Parallelitäts- und Linienbedingungen würde den endlichen Test ersetzen. Er könnte auch zeigen, ob dasselbe Defizit bei anderen straffen Lagen (n Koordinaten, |Ω| = 3n + 3) auftritt.
3. **Für Lean ist ein Zertifikat je Bahn kürzer als eine Aufzählung.**
   - Alles im Test ist GL₃(F₂)-äquivariant: Eichung, Geraden, W_P, Zeilen. Unter den 168 Kollineationen bleiben grob 1,37 Mio./168 ≈ 8.000 Bahnen von Bildräumen.
   - Rang < 3j + 3 bezeugt ein einziger Nichtnullvektor c ∈ F₂^{3j+3}, der auf jeder Geraden den zulässigen Zeilenraum annulliert. Je Bahn ist das eine kleine lineare Prüfung, die `decide` tragen sollte.
   - Davor stehen der Kopplungspreis, die d = 0-Schranke und der Abstieg mit dem um β erweiterten Rahmenprädikat.

Außerhalb der Stufen, ungeprüft, kein Status.
