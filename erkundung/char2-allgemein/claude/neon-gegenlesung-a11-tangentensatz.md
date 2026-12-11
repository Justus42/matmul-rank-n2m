Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung von `chatgpt-a11-operatorstarrheit.md` §§2–3 (Tangentensatz, globaler Widerspruch) durch Gemini 4 Neon (Gemini-App)

**übernommen (Quelle)** — Antwort von Gemini 4 Neon in der Gemini-App vom 11.12.2026, in zwei Schritten. Justus hat sie in den Begleitchat kopiert; sie ist unverändert. Angehängt war nur der Bericht. §0, §1 und die AF-Eingänge waren als gegeben vorausgesetzt.

---

## Schritt 1 (§2)

trägt

* κ ∉ F[X]_1 R_0: In Char 2 verschwindet die G*-Komponente von l_2 R_1 + l_1 R_2; wäre κ = g R_0, ergäbe l_2 R_1 + l_1 R_2 + g R_0 = 0 mit unabhängigen l_1, l_2 eine nichttriviale lineare Syzygie gegen AF (6).
* ν_L · κ = 0 auf aktivem L: Aus AF (13) folgt (l_2 F_1 + l_1 F_2) · h = 0 als binäre Polynomidentität in Char 2; wegen h = λ ν_L mit λ ≠ 0 folgt ν_L · κ = 0.
* Δ = κ × X^[2] auf L und Δ(P) = 0: Aus ν_L · κ = 0 und ν_L · X^[2] = (n_L · X)^2 = 0 identisch auf L folgt Δ|L ∈ F[L]_5 · ν_L (polynomiell bzw. über dem algebraischen Abschluss per §0, was die Ableitung entlang L auch über kleinem F wie F_4 rechtfertigt). Für zwei verschiedene aktive Geraden sind ν_1, ν_2 wegen ν_1 × ν_2 = (n_1 × n_2)^[2] ≠ 0 unabhängig, also Δ(P) = 0.
* Induziertes dΔ_P und Bild in (P^[2])^⊥: Wegen deg Δ = 5 ≡ 1 mod 2 und Δ(P) = 0 liefert Euler dΔ_P(P) = 0, also eine Abbildung auf A/FP. Aus Δ · X^[2] = 0 identisch und d(X^[2]) = 0 in Char 2 folgt im(dΔ_P) ⊂ (P^[2])^⊥.
* Identifikation v mod FP ↦ P × v: Der Kern ist FP und das Bild liegt in P^⊥; da das Standardskalarprodukt auch in Char 2 (selbst bei P · P = 0) nichtausgeartet ist, gilt dim P^⊥ = 2, also Isomorphie A/FP → P^⊥, die span(P,v) auf [n_L] abbildet. Wegen Δ|L ∈ F[L] · ν_L bildet dΔ_P diese Richtung nach F · ν_L ab.
* Rang 1 ausgeschlossen: Höchstens eine der ≥ 4 Tangentenrichtungen liegt im eindimensionalen Kern; die übrigen ≥ 3 fielen auf dieselbe Bildgerade, obwohl ihre [n_i^[2]] paarweise verschieden sind.
* Rang 2 ausgeschlossen: Eine Basis e_1, e_2 von P^⊥ liefert wegen dim (P^[2])^⊥ = 2 und (e_1 × e_2)^[2] ≠ 0 eine Basis e_1^[2], e_2^[2] von (P^[2])^⊥; darin gilt [M z] = [z^[2]] für ≥ 4 Punkte. Invarianz des Kreuzverhältnisses unter M und Quadrierung unter Frobenius geben c^2 = c, also c ∈ {0,1}, unmöglich für 4 verschiedene Punkte; auch die Alternative über M^(-1) ∘ Frob trägt (die Skalierung mit μ^(-1) funktioniert sogar direkt über F).
* Nicht perfekte Körper: Injektivität von [n] ↦ [n^[2]], Basiseigenschaft von e_1^[2], e_2^[2] sowie beide Rang-2-Argumente (algebraischer Abschluss existiert stets) benötigen nirgends Surjektivität von Frobenius.
* Nullstellenordnung ≥ 2: Für jede Komponente g(t) = Δ_k(P + t v) gilt auch in Char 2 genau g(0) = g'(0) = 0 ⇔ t^2 | g(t). Da P ≠ 0 ist, liegt P in mindestens einer affinen Karte X_i = 1, und die Ordnung ist kartenunabhängig.

## Schritt 2 (§3)

trägt

* Höchstens sechs Normalen pro dualer Gerade: Die Einschränkung ternärer Kubiken auf eine projektive Gerade faktorisiert über den vierdimensionalen Raum binärer Kubiken (Auswertungsrang höchstens 4); bei mindestens sieben Punkten darauf tragen die höchstens fünf übrigen Punkte höchstens 5 zum Rang bei, Gesamtrang höchstens 9 gegen Kubikrang 10.
* Höchstens eine Sechsergerade: Zwei verschiedene Sechsergeraden treffen sich in genau einem Punkt und enthalten daher mindestens elf der zwölf Normalen. Das Produkt ihrer beiden Linearformen mal F[X]_1 bildet einen dreidimensionalen Unterraum verschwindender Kubiken auf der Vereinigung (Rang dort höchstens 7); mit höchstens einem Außenpunkt ergibt sich Gesamtrang höchstens 8, Widerspruch.
* Mindestens sechs Geraden ohne Sechserpunkt: Da jeder Schnittpunkt zweier F-Geraden F-rational ist, entspricht ein k-facher Ω-Schnittpunkt dual einer F-Geraden mit k Normalen. Es gibt also keinen mindestens siebenfachen und höchstens einen sechsfachen Schnittpunkt; höchstens sechs der zwölf Ω-Geraden laufen durch ihn, mindestens sechs meiden ihn.
* Gewichtete Zählung: Auf einer solchen projektiven Geraden L schneidet jede der elf anderen Ω-Geraden in genau einem Punkt P, also Σ(μ_P − 1) = 11 mit 2 ≤ μ_P ≤ 5. A11-2 und A11-3 liefern für jede nicht identisch verschwindende Komponente von Δ|L mindestens Vielfachheit w_P = 1 (für μ_P = 2, 3) bzw. w_P = 2 (für μ_P = 4, 5). Wegen μ − 1 ≤ 2 w_P für alle μ ∈ {2, 3, 4, 5} folgt Σ w_P ≥ ceil(11/2) = 6.
* Verschwinden von Δ und Widerspruch: Jede Komponente von Δ|L ist eine binäre homogene Quintik, teilbar durch ein Produkt paarweise teilerfremder Linearfaktoren vom Grad mindestens 6, also identisch null als Polynom. Damit teilen mindestens sechs paarweise teilerfremde Geradengleichungen jede Komponente von Δ (Grad 5) im ZPE-Ring F[X], also Δ ≡ 0. Aus κ_i X_j^2 = κ_j X_i^2 folgt κ = g·X^[2] mit gekürztem g = p/q; dann teilt q alle X_i^2, ist also konstant, und Homogenität (Grad 3 gegen Grad 2, einschließlich κ = 0) erzwingt g ∈ F[X]_1 im Widerspruch zu κ ∉ F[X]_1 R_0.

Gesamturteil zu Satz A11-R1: trägt — unter den als gegeben vorausgesetzten Eingängen aus §0 und §1 schließen §2 und §3 den Rang-eins-Zweig lückenlos aus.
