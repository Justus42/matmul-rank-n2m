Außerhalb der Stufen, ungeprüft, kein Status.

# V-SZ: Über F₂ m ≥ 16k für jede Ersparnis k, oder wenigstens k ≥ 1 ⇒ m ≥ 16, in einem Satz

- **Ziel:** Für ⟨3,2,m⟩ über F₂ aus Länge 5m − k die Schranke m ≥ 16k herleiten, ohne die Werte R₂(m) = 5m für 10 ≤ m ≤ 15 und ohne die Fallanalysen dahinter. Gehört zu keiner Stufe. Auftrag: `erkundung/moonshots/auftrag-fable-sechzehner-satz.md`. Bericht und Programme: `erkundung/moonshots/claude/fable-sechzehner-satz.md` und der gleichnamige Ordner.
- **Idee:**
  1. **Farbunabhängige Transporter in Charakteristik 2.** Ein Transporter G für alle Farben gibt A J AᵀG = Σ_t y_t⟨A_t, A⟩²C_t. In Charakteristik 2 ist die rechte Seite additiv, die linke nicht. Hoffnung: Es gibt keine solchen G, die Transporter sind über der Farbgeraden getwistet, und der Twist erzwingt mehr als 3k von ihnen.
  2. **Kopplung der beiden Rahmen über eine Paarung.** Die 2k Elemente von W′ (zweiter Rahmen) sollten auf den Koszul-Syzygien (erster Rahmen) verschwinden. Das gäbe h\* ≥ 2k für jedes Verfahren, also m ≥ 10k und den Wegfall von sechs positiven Profilen.
  3. **Vierte Kopie im straffen Fall.** Im straffen Fall sind die Transportergewichte y(G) ∈ F₂^Ω kanonisch. Neben den drei Kopien y ∘ N_i sollte y selbst unabhängig sein: 4n ≤ m + k.
  4. **Preis je Relation.** m ≥ 16k aus „2k Relationen, jede kostet neun Gruppengleichungen“ (Bericht §4).
  5. **Binärer Schatten des zweiten Rahmens.** Aus dem Flaggenlemma (Bericht §2.3) für alle 168 Basen zusammen eine Zählschranke gewinnen.
- **Woran es scheiterte:**
  1. Der Schluss ist falsch gelesen. An einer Y-Stelle mit linkem Faktor P cᵀ verlangt die generische Bedingung nur G·R_t = P wᵀ mit beliebigem w, nicht w ∥ c. Das Produkt wird dort (PᵀAc)(PᵀAw) und trägt den gemischten Teil. Die strenge Fassung (G ρ_c = 0 auf Y_c) gibt an allen Katalogverfahren den Nullraum, die richtige die volle Dimension n (5 bei den binären Sparblöcken). Die Transporter sind dort farbunabhängig. Übrig bleibt die Identität H des Berichts.
  2. Die Paarung ist ⟨[u]_×G, N(θ̃q(c))⟩ = u·Σ_Ω θ̃_t q(c_t) g_t n_t. Für quadratische q verschwindet sie schon am Keim nicht: Sie wäre Σ_P (v₀·P)⁻¹ Σ_{t an (P,c)} y_t N_t, und die innere Summe ist für y mit y₁₁ ≠ 0 ungleich null. Zu null paart nur das kubische Vielfache θ̃ c₁c₂c₃, das auf Y verschwindet. Im straffen, punktdirekten Fall ist es eine Verfahrensrelation (Bericht §3.2), sonst im Allgemeinen nicht. In ungerader Charakteristik verschwindet nicht einmal diese Paarung.
  3. An den 79ern und am 84er liegt y(𝒢) im Koszul-Code: dim(Y + 𝒦) = 15 = dim 𝒦 (`straff.py`). Beim 89er ist die Summe 16. Es gibt keine vierte Kopie.
  4. Für eine Relation trägt es (zehn Gruppen, Bericht §5), für zwei Keime auch (§6). Für Paare mit höchstens einem Keim reicht Abzählen nicht: Drei Relationen mit je zehn Gruppen, von denen je zwei fünf teilen, hätten Gruppenrang 13. Die nötige Aufzählung (Typen mit zwölf bis vierzehn Gruppen, alle Paare) habe ich nicht gerechnet. Ohne Punktdirektheit bleibt nur eine Relation, und der zweite gewichtete Vektor hat einen affinen Defekt, dessen Paarung mit dem Koszul-Code λ·μ(G)·v₀ ist.
  5. Das Lemma gilt an allen acht Verfahren, bei den Sparblöcken mit Gleichheit 2k. Im straffen Fall folgt es aber schon aus den Daten (T1)–(T4). Eine Ungleichung, die m nach unten beschränkt, habe ich daraus nicht gewonnen.
- **Was man daraus lernt:**
  - Der Unterschied zwischen F₂ und größeren Körpern sitzt im straffen Fall an einer benennbaren Stelle: Die Figur mit neun Gruppen hat in der Fano-Ebene nur sieben Rahmen (statt neun bei Pappus) und wäre ein sparender Kern für m = 6.
  - Für nicht straffe Verfahren fehlt eine binäre Strukturtheorie. Solange unbekannt ist, ob dort die Transporter farbunabhängig sind, trägt keiner der obigen Wege. Ein Beispiel gibt es nicht; alle bekannten binären Verfahren sind straff.
  - Ein Wiedereinstieg wäre (a) die Paaraufzählung aus Bericht §8.1, (b) die Frage, ob bei e_tot = 1 die drei binären Teilrelationen w^{(i)} mit Gruppensummen P_i·w_P (sie existieren, weil die Stellenabbildung dann surjektiv auf den Summenkern ist) den Gruppenrang über 18 heben, (c) ein Beweis oder Gegenbeispiel zu h\* ≥ 2k außerhalb des straffen Falls.
- **Nicht abgedeckt:** k ≥ 2; Körper mit mehr als zwei Elementen (dort habe ich weder Λ noch den Gruppenrang berechnet); der Abgleich der Aufzählungen mit dem Kapazitätstest aus `char2-allgemein/chatgpt-typ-3000.md` §3.
- **Runde und Datum:** außerhalb der Stufen, 23.12.2026.
