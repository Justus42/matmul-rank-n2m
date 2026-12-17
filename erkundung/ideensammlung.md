Außerhalb der Stufen, ungeprüft, kein Status.

# Ideensammlung: Ansätze für A₁₀, A₁₁, die Steigung fünf und die A₉-Reste

Diese Datei sammelt Ansätze, die in einem Lauf entstanden, aber dort nicht weiterverfolgt wurden. Sie wird ergänzt, nicht umgeschrieben. Nichts hier ist geprüft; jede Zeile nennt ihre Quelle. Pfade relativ zu `erkundung/char2-allgemein/claude/`, sofern nicht anders angegeben.

## 1. Aus dem globalen Starrheitssatz (ChatGPT, 10.12.2026)

**übernommen (Quelle)** — `chatgpt-a9-globaler-starrheitssatz.md` und eine Einschätzung von ChatGPT im Chat, die Justus kopiert hat (Formeln teilweise verloren, daher nur sinngemäß):
- **Globaler Rangverlust:** dim⟨z_L⟩ > dim⟨Tz_L⟩ erzwingt ker T ≠ 0. Die Unabhängigkeit der z_L kommt aus dem Paarraum und dem Quotienten E/V. Für größere m: eine quantitative Schranke dim ker T ≥ f(m, Defekt) suchen. Wächst der erzwungene Korang mit m, wäre das ein skalierender Hebel für die Steigung fünf.
- **Verbot von Geradenträgern (G5):** Kein Auswertungsvektor aus S liegt auf einer Geraden. Verallgemeinerung für A₁₀ und A₁₁: Die Relationsmatrix muss modulo der Geradengleichung vollen Spaltenrang behalten. Bei gemischten Relationen hängt das Verbot an gemeinsamen Linearfaktoren der vektorwertigen Kubik.
- **Singularität als Strukturzwang (G3):** Ein singulärer lokaler Operator hat bei diagonalisierbarer Begleitmatrix keine gemeinsame invariante Fahne mit N. Das gilt auch in höheren Blockdimensionen.
- **Brücke A₁₀/A₁₁ → A₉:** Die Restriktionsschranke aus `../chatgpt-a-familie-9-11.md` §7 führt bei δ_H = 0 auf einen A₉-Algorithmus der Länge 44 (vgl. Lagebild: „Brücke (38) zu A₉ nur bei δ_H = 0“). Hält der A₉-Ausschluss, folgt für jedes kurze Verfahren der A-Familie δ_H ≥ 1. Das ist eine Mischungsbedingung, keine Lösung. ChatGPT empfiehlt, diesen Punkt zuerst zu verfolgen.
- **ChatGPTs Prioritäten:** A₉ absichern; Starrheitssatz auf A₁₀, A₁₁ übertragen; quantitatives Korang-Lemma; Anschluss an den Rahmen der Steigung fünf; ⟨n,2,m⟩ allgemein zuletzt. Eine eigene Forschungslinie „Globale Operatorstarrheit“ statt kleinteiliger Fallarbeit.

**offen** — Vorsicht beim Übertragen: A₉ hat eine reine Frobenius-Relation. Bei A₁₀ und A₁₁ kommen gemischte Relationen und zusätzliche Eingabekanäle hinzu, die den Rangverlust ausgleichen können. G1/G2 nutzen, dass der gemischte symmetrische Tensor in Charakteristik 2 keine Diagonale hat; in Charakteristik ≠ 2 gilt das nicht.

## 2. Aus der Fable-Strategieanalyse (10.12.2026)

**übernommen (Quelle)** — `fable-a9-strategie.md`:
- **Kanonische Quartik κ(n) = A_n τ(n)** mit τ(n) = ι(n) ⊗ n^[2]. κ(n) liegt für jedes n in V_∞. Wo A_{n_L} l_L ∈ F·k₁ gilt, ist φ∘κ eine Quartik durch alle Ω-Normalen, also dim span κ ≤ 6 statt 8. Das ist eine Bedingung allein an die Blockdaten. Kandidat für A₁₀ und A₁₁ mit 11 bzw. 12 Normalen: dort ändert sich die Quartikzählung.
- **Gale-/Cayley–Bacharach-Form:** V_∞ als Raum linearer Abhängigkeiten der Tensoren P ⊗ g. Die H wirken nur als Division der Gewichte durch n_H(P). Paarfolge: Kubikabhängigkeit der Blockpunkte mit dem Knoten H ∩ H′. Vermutete Betti-Zahlen des Blockmoduls: eine Quadrik, zehn Kubiken, acht Quartik-Syzygien.
- **Kodimensionsleiter:** die Häufigkeit von Rangschichten über zwei Körpern messen statt nach Rang null zu suchen. Das gibt echte Kodimensionen.
- **Methodische Warnung:** Endkörperstichproben mit „nie Rang null“ sagen bei überbestimmten Systemen nichts. Einparametrige symbolische Familien sehen nur Orte der Kodimension ≤ 1. Unerklärte Rangabfälle in Stichproben sind Signale für verborgene Identitäten.
- **Diagnose:** Bisherige Werkzeuge lokalisieren an einer Parameterstelle. Globale Abbildungen der Normalen (Grad, Fasern, Basisort) wurden nie benutzt.

## 3. Aus der Gemini-Literatursuche (10.12.2026)

**übernommen (Quelle)** — `../../literatur/gemini-deepresearch-a9-kern.pdf`, Quellen nur stichprobenhaft bestätigt:
- **Fasern rationaler Abbildungen:** Cayley–Bacharach auf Graßmannschen (Bastianelli–Picoco, arXiv:2208.00990, bestätigt). Fasergrad über Syzygien und Eliminationsmatrizen, charakteristikfrei (Chardin–Hassanzadeh–Simis, Busé–Chardin).
- **Gruppen B und C als Momentenprobleme:** positivitätsfreie flache Fortsetzung (Laurent–Mourrain 2009); matrixwertige Fassung (Kimsey–Trachana 2022) für zweidimensionale Blöcke.
- **Loewner-Interpolation entlang von Büscheln** n(s) = n_{H_i} + s n_{H_j}, charakteristikfrei (Antoulas–Ball–Kang–Willems 1990).
- **Charakteristik-2-Geometrie:** Nukleus-Ebene der Veronese-Fläche (Alnajjarine–Lavrauw); die Spur faktorisiert über Γ²/π_𝒩. Gale-Dualität (Eisenbud–Popescu) und quadratische Hülle von Codes (Randriambololona).
- **Barrieren:** Grenzrang- und Flattening-Methoden kommen prinzipiell nicht an 5m heran (R̲(⟨2,3,3⟩) = 14). Endliche Geometrie in Charakteristik 2 braucht 𝔽_{2^h} und trägt nicht über beliebige Körper. Alexander–Hirschowitz versagt in Charakteristik 2.
- **Literaturstand:** m = 9 ist mit 44 ≤ R ≤ 45 der kleinste offene Fall. Tsyganov et al. (arXiv:2609.22054, bestätigt) haben ein Lemma zu gemeinsamen invarianten Unterräumen zweier Diagonaloperatoren im Gleichheitsfall, ein mögliches lineares Vorbild für die Steigung fünf.

## 4. Aus „Globale Operatorstarrheit II“ (ChatGPT, 10.12.2026)

**übernommen (Quelle)** — `char2-allgemein/claude/chatgpt-globale-operatorstarrheit.md`, ungeprüft:
- **u ≥ ⌈2(m+1)/3⌉ direkt aus der Quotientenbasis (Q2):** für A₉ zwei Zeilen statt Spektralbudget. Im Begleitchat nachgerechnet; Kandidat für den kritischen Pfad im Lean-Bauplan.
- **Quotientenoperator L_U mit Intertwiner F_sl K′ = (I_A ⊗ L_U) F_sl (Q7):** Spektralbudget als Dimensionszerlegung, charakteristikfrei.
- **Mischrang-Quantisierung (Q11):** h·s_G ≤ δ_G ≤ h·s_G + ε − h·d_G. Anwendung A₁₁, u = 8: δ_G = 3 (A11-Q). Anwendung A₁₀, L = 17, u = 8 nach A₉-Endsatz: U′ ∩ G² = 0 (A10-Q), |supp k| ≥ 3.
- **Geradenträgerformel (Q12):** S_η ≅ lineare Syzygien von R_form mod η. Für A₁₀ mit L = 18 höchstens drei schlechte Geraden (Teiler von κ).
- **Skalierungsziel (Q14):** Im saturierten Rahmen r ≥ n(n+5)/(n+2)·m + n/(n+2)·dim D. Für 5m bei n = 3 bräuchte man dim D ≥ m/3. Präzise Zielgröße für die Steigung fünf, noch keine Schranke.
- **Vorgeschlagener nächster Angriff:** A₁₁, L = 17, u = 8 (Schlupf null): Q4 als 12×12-Test, lokale direkte Zerlegung Q9, A11-Q zusammen.

## 5. Aus „Globale Operatorstarrheit III“ (ChatGPT, 10.12.2026)

- **offen** — Der Tangentensatz A11-3 (Differential der globalen Quintik Δ = κ × X^[2] verschwindet an mindestens vierfachen Punkten) als Hebel für A₁₀ mit L = 17, falls dort ebenfalls eine reine Kubik κ aus einer linearen Ergänzungssyzygie entsteht.
- **offen** — Für den Rang-zwei-Typ von A₁₁ (u = 8): eine globale Kopplung beider Quotienten auf der Determinantenkurve det ℓ; Testfall det ℓ irreduzibel (A11-7).

## 6. Green 69 und Pappus (Dot, 16.12.2026)

**übernommen (Quelle):** Palomar PALOMAR-2026-12-16-000042, A. Gruder, „An AI-assisted Lean formalization of Ben Green's Problem 69“. Aussage: Liegen in einer endlichen Punktmenge der reellen Ebene viele Punktpaare mit einem dritten Punkt auf einer Geraden und trägt keine Gerade zu viele Punkte, so liegt ein fester Anteil der Punkte auf einer kubischen Kurve. Dot schlägt vor zu testen, ob sparsame Verfahren genug solche Dreiergeraden erzwingen; das wäre ein Übergang von lokal zu global wie bei Pappus.

**Einschätzung des Begleitchats (offen, kein Auftrag):** Drei Hürden.
1. Der Satz gilt nur über ℝ. Über endlichen Körpern ist er falsch, unsere Sätze sollen aber über jedem Körper gelten.
2. Er ist ein Struktursatz über Extremfälle, er verbessert keine Schranke.
3. Der Zwischenschritt „sparsam ⟹ viele Dreiergeraden“ ist selbst offen.

Wiederaufnahme nur auf Entscheidung von Justus. Zur selben Durchsicht gehörte arXiv:2608.30238 (Morse, Boolesche Komplexität der Polynommultiplikation über 𝔽₂). Er betrifft keinen Tensorrang.

## 17.12.2026: Pappus-Konstruktion, Ideen aus MMC Issue #7 (Dot)

Quelle: Dots Durchsicht von MMC (`solven-eu/matmulcatalog`), Issue #7 (Beitrag „Adriano“) und `research/hopcroft-kerr-2np/`. Nicht nachgesehen vom Begleitchat.
- **Virtuelle Zeile:** In #7 ermöglicht eine Zwischenzeile aus schon berechneten Ausdrücken mit zwölf wiederverwendbaren Produkten eine Ergänzung, die mit neun beweisbar unmöglich war. Für Pappus prüfen: Liefern bei einem festgefahrenen Kopplungsblock vorhandene Produkte eine zusätzliche Zwischenzeile, statt weiterer Rang-eins-Terme?
- **Unimodulare Fenster:** Prüfen, ob Nenner in einem Pappus-Block nur aus der Wahl des Rücklösefensters stammen. Ein Fenster mit Determinante ±1 könnte sie vermeiden. Das betrifft Körperabdeckung und Leaps-Format, nicht die Schranke selbst.
- **Keine Konkurrenz zu B-043:** „Solved“ heißt bei MMC, dass die Hopcroft–Kerr-Obergrenze mit ganzzahligen Schemata erreicht ist. Bei ⟨2,3,16⟩ sind das 80, bei uns 79.

## 17.12.2026: Methodentransfer, Vorschläge der Gemini-App

Quelle: Gespräch von Justus mit der Gemini-App, im Begleitchat eingefügt. Keine Literatur nachgesehen.

- **offen (Kandidat)** — **Nicht-kommutativer Rang und shrunk subspaces** für p ≥ 3: Ab p = 3 fehlt eine Normalform wie die Kronecker-Klassifikation der Büschel bei p = 2. Genau dort hängen der Schwellenrand von B+ (Restprofil (0, 0, d, 0) mit s = 0) und die Fenster von Δ = 1 bei ⟨3,3,m⟩. Shrunk subspaces beschreiben strukturellen Rangverlust ohne Koordinaten und ohne Annahme an die Charakteristik. Fables Kanalzerlegung geht schon in diese Richtung. Mögliche enge Probe: Erzwingt (0, 0, d, 0) einen shrunk subspace, und widerspricht der (SN)?
- **offen (Schnelltest)** — **SDP und Flag-Algebren gegen die LP-Decke** von Strang 1.1: Rationale SDP-Zertifikate wären gut in Lean prüfbar. Ein SDP hilft aber nur, wenn die Decke an der Relaxierung liegt. Billiger Test vorab: Ist das LP-Optimum ein Gemisch ganzzahlig realisierbarer Profile? Dann hilft kein SDP. Strang 1.1 hat gerade keinen Vorrang.
- **nicht verfolgt** — **Matroide und Galois-Geometrie** für eine Trennung über 𝔽₂: Dass Pappus mehr als zwei Körperelemente braucht, ist trivial. Eine untere Schranke über 𝔽₂ müsste alle Zerlegungen ausschließen, Darstellbarkeit von Matroiden sagt nur etwas über unsere Konstruktionsklasse.
- **nicht verfolgt** — **Slice-Rank, Polynommethode, MRD-Codes:** Der Slice-Rank des Matrixmultiplikationstensors ist voll und gibt keine untere Schranke für den Rang. MRD-Codes wären eher für Konstruktionen; die Steigung über endlichen Körpern ist geparkt.

## 17.12.2026: Obere Schranken für p ≥ 3 nach dem Pappus-Prinzip (Begleitchat, zurückgestellt bis nach Stufe 17)

Quelle: früherer Begleitchat, Einschätzung im Chat, damals nicht hier eingetragen (Nachtrag).
- **offen** — Lassen sich Pappus-artige Blöcke wie bei ⟨3,2,m⟩ auch für p ≥ 3 oder n ≥ 4 bauen, unter den bekannten Obergrenzen?
- **Gegenprobe:** ⟨4,2,m⟩ einfach aus ⟨3,2,m⟩-Verfahren plus einer Zeile ergibt etwa 7m − ⌊m/16⌋. Das ist schlechter als der Stand: 6,5m aus ⟨4,2,4⟩ = 26, und 6,4m aus ⟨4,2,5⟩ ≤ 32 (bei 2 ≠ 0). Es bräuchte also eine wirklich neue Konstruktion.
- **Stand 17.12.:** Erst Benchmark der Katalogwerte (`erkundung/format-npm/auftrag-chatgpt-benchmark-obergrenzen.md`), danach möglicherweise eine offene Erkundung durch Fable.

## Vor-Scan 17.12.2026 (Opus)

Sichtung aller 38 Punkte: `erkundung/opus-vorscan-ideensammlung.md` (Pull Request 1504). Die drei Empfehlungen:
1. Shrunk subspaces am Schwellenrand (B+);
2. Gegenlesung von Q12 und Q13 (Bündel A);
3. Lesecheck des Tangentensatzes A11-3 für A₁₀ (Bündel A).

Viele Ideen aus §§1–4 sind durch das Ende der Steigung fünf (B-043) überholt.
